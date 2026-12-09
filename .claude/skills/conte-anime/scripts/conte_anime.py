"""Transforme un conte illustré en vidéo narrée et animée, sans GPU.

Entrée : un fichier JSON (pages, phrases, caméra, effets, sons) + les illustrations.
Sortie : une vidéo verticale 1080x1920 (TikTok, Reels, Shorts) avec
  - narration en français (Piper, voix locale sur processeur) ;
  - animation 2,5D de chaque page : profondeur estimée (Depth Anything V2, ONNX)
    pour faire glisser le premier plan plus que le fond, zoom et panoramique ;
  - effets légers (lueur de lampe, branches qui ondulent, tremblement, coupure
    de courant, passage du jour à la nuit) ;
  - sous-titres synchronisés, titres, fondus enchaînés ;
  - ambiance sonore synthétisée (grillons, oiseaux, vent, « clac », grattements,
    ronflement) et berceuse de Brahms en boîte à musique, avec voix prioritaire.

Usage : python conte_anime.py leo.json sortie.mp4
"""
import hashlib
import json
import os
import subprocess
import sys
import wave
from multiprocessing import Pool

import cv2
import numpy as np
import onnxruntime as ort
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.signal import butter, resample_poly, sosfilt

CFG_PATH, OUT = sys.argv[1], sys.argv[2]
BASE = os.path.dirname(os.path.abspath(CFG_PATH))
CFG = json.load(open(CFG_PATH, encoding="utf-8"))
WORK = os.path.join(BASE, "build")
os.makedirs(WORK, exist_ok=True)

FPS = 25
SW, SH = 1350, 1800          # taille de travail des illustrations (3:4)
OW, OH = 1080, 1920          # vidéo verticale
FW, FH = 1080, 1440          # illustration animée dans la vidéo
FY = 150                     # position verticale de l'illustration
CAP_Y0, CAP_Y1 = FY + FH + 20, OH - 40
XFADE = 0.7
PRE, GAP, POST = 0.9, 0.45, 1.0
SR = 48000
CACHE = os.path.join(os.path.expanduser("~"), ".cache", "conte-anime")
HF = "https://huggingface.co"
ASSETS = {
    "depth.onnx": f"{HF}/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx",
    "fr_FR-siwis-medium.onnx": f"{HF}/rhasspy/piper-voices/resolve/main/fr/fr_FR/siwis/medium/fr_FR-siwis-medium.onnx",
    "fr_FR-siwis-medium.onnx.json": f"{HF}/rhasspy/piper-voices/resolve/main/fr/fr_FR/siwis/medium/fr_FR-siwis-medium.onnx.json",
    "Andika-Bold.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/andika/Andika-Bold.ttf",
}


def asset(name):
    """Chemin d'un modèle ou de la police, téléchargé une fois dans ~/.cache/conte-anime."""
    import urllib.request
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, name)
    if not os.path.exists(path):
        print("téléchargement :", name)
        urllib.request.urlretrieve(ASSETS[name], path + ".part")
        os.replace(path + ".part", path)
    return path


FONT = asset("Andika-Bold.ttf")


# ---------------------------------------------------------------- narration
def tts_all():
    """Synthétise chaque phrase (cache par contenu) et renvoie les durées."""
    vcfg = CFG.get("voice", {})
    engine = vcfg.get("engine", "piper")
    if engine == "piper":
        from piper import PiperVoice, SynthesisConfig
        asset("fr_FR-siwis-medium.onnx.json")
        voice = PiperVoice.load(asset("fr_FR-siwis-medium.onnx"))
        syn = SynthesisConfig(length_scale=vcfg.get("length_scale", 1.08), noise_scale=0.6, noise_w_scale=0.8)
    for page in CFG["pages"]:
        for s in page["sentences"]:
            say = s.get("say", s["text"])
            key = hashlib.md5(f"{vcfg}|{say}".encode()).hexdigest()[:12]
            path = os.path.join(WORK, f"tts_{key}.wav")
            if not os.path.exists(path):
                if engine == "piper":
                    with wave.open(path, "wb") as wf:
                        voice.synthesize_wav(say, wf, syn_config=syn)
                else:  # VoiceStudio lancé sur le PC (API compatible OpenAI)
                    import urllib.request
                    body = json.dumps({"model": vcfg.get("model", "tts-1"), "voice": vcfg["voice_id"],
                                       "input": say, "response_format": "wav"}).encode()
                    req = urllib.request.Request(vcfg.get("url", "http://localhost:3900") + "/v1/audio/speech",
                                                 data=body, headers={"Content-Type": "application/json"})
                    with urllib.request.urlopen(req, timeout=600) as r, open(path, "wb") as fo:
                        fo.write(r.read())
            with wave.open(path) as wf:
                s["_wav"], s["_dur"], s["_sr"] = path, wf.getnframes() / wf.getframerate(), wf.getframerate()


def build_timeline():
    """Place les phrases dans chaque page et les pages dans la vidéo."""
    t_global = 0.0
    for i, page in enumerate(CFG["pages"]):
        t = page.get("pre", PRE)
        for s in page["sentences"]:
            s["_t0"] = t
            t += s["_dur"]
            s["_t1"] = t
            t += GAP + s.get("pause_after", 0.0)
        page["_dur"] = t - GAP + page.get("post", POST)
        page["_start"] = t_global
        t_global += page["_dur"] - XFADE
    return t_global + XFADE


def anchor(page, a):
    """Convertit une ancre {"s": i, "edge": "start|end", "dt": x} ou {"f": 0..1} en secondes."""
    if a is None:
        return None
    if "s" in a:
        s = page["sentences"][a["s"]]
        t = s["_t1"] if a.get("edge") == "end" else s["_t0"]
    else:
        t = a.get("f", 0.0) * page["_dur"]
    return t + a.get("dt", 0.0)


# ---------------------------------------------------------------- profondeur
def load_image(name):
    im = Image.open(os.path.join(BASE, CFG["images_dir"], name)).convert("RGB")
    w, h = im.size
    scale = max(SW / w, SH / h)
    im = im.resize((round(w * scale), round(h * scale)), Image.LANCZOS)
    x0, y0 = (im.width - SW) // 2, (im.height - SH) // 2
    return np.asarray(im.crop((x0, y0, x0 + SW, y0 + SH))).astype(np.float32)


def depth_map(name, img):
    path = os.path.join(WORK, f"depth_{name}.npy")
    if os.path.exists(path):
        return np.load(path)
    sess = ort.InferenceSession(asset("depth.onnx"), providers=["CPUExecutionProvider"])
    x = cv2.resize(img, (518, 518), interpolation=cv2.INTER_AREA) / 255.0
    x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    x = x.transpose(2, 0, 1)[None].astype(np.float32)
    d = sess.run(None, {sess.get_inputs()[0].name: x})[0].squeeze()
    d = cv2.resize(d, (SW, SH), interpolation=cv2.INTER_CUBIC)
    lo, hi = np.percentile(d, 2), np.percentile(d, 98)
    d = np.clip((d - lo) / (hi - lo + 1e-6), 0, 1)          # 1 = proche
    d = cv2.GaussianBlur(d, (0, 0), 7).astype(np.float32)
    np.save(path, d)
    return d


# ---------------------------------------------------------------- textes
def text_layer(text, size, color, width, align_center=True, stroke=5):
    font = ImageFont.truetype(FONT, size)
    words, lines, cur = text.split(), [], ""
    dummy = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    for w in words:
        test = (cur + " " + w).strip()
        if dummy.textlength(test, font=font) <= width:
            cur = test
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    lh = int(size * 1.22)
    img = Image.new("RGBA", (OW, lh * len(lines) + 2 * stroke + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for k, line in enumerate(lines):
        tw = d.textlength(line, font=font)
        x = (OW - tw) / 2 if align_center else 60
        d.text((x, stroke + k * lh), line, font=font, fill=color, stroke_width=stroke, stroke_fill=(10, 12, 30, 255))
    return np.asarray(img).astype(np.float32) / 255.0


def title_layer(text):
    lines = text.split("\n")
    layers = [text_layer(l, 84, (255, 214, 102, 255), 1000, stroke=7) for l in lines]
    h = sum(l.shape[0] for l in layers)
    out = np.zeros((h, OW, 4), np.float32)
    y = 0
    for l in layers:
        out[y:y + l.shape[0]] = l
        y += l.shape[0]
    return out


def paste(frame, layer, y, alpha=1.0):
    h = min(layer.shape[0], frame.shape[0] - y)
    a = layer[:h, :, 3:4] * alpha
    frame[y:y + h] = frame[y:y + h] * (1 - a) + layer[:h, :, :3] * 255 * a


# ---------------------------------------------------------------- rendu d'une page
def smooth(u):
    u = np.clip(u, 0, 1)
    return u * u * (3 - 2 * u)


def cam_at(cam, u):
    for (u0, *a), (u1, *b) in zip(cam, cam[1:]):
        if u <= u1:
            k = smooth((u - u0) / max(u1 - u0, 1e-6))
            return [x + (y - x) * k for x, y in zip(a, b)]
    return cam[-1][1:]


def render_page(idx):
    if "_dur" not in CFG["pages"][0]:   # Windows (spawn) : le processus repart de zéro
        tts_all()
        build_timeline()
    page = CFG["pages"][idx]
    out_path = os.path.join(WORK, f"page_{idx:02d}.mp4")
    img = load_image(page["image"])
    depth = depth_map(page["image"], img)
    n = int(round(page["_dur"] * FPS))
    cam = page["cam"]
    # Parallaxe opposée au mouvement de caméra, pour la sensation de profondeur.
    (_, x0, y0, _), (_, x1, y1, _) = cam[0], cam[-1]
    vx, vy = x1 - x0, y1 - y0
    norm = max(np.hypot(vx, vy), 1e-6)
    par = page.get("parallax", 26.0)
    pdx, pdy = -vx / norm * par, -vy / norm * par
    if norm < 30:
        pdx, pdy = par, 0.0

    U, V = np.meshgrid(np.arange(FW, dtype=np.float32), np.arange(FH, dtype=np.float32))
    U, V = (U - FW / 2) / FW, (V - FH / 2) / FH
    rr = 28  # coins arrondis de l'illustration
    mask = np.zeros((FH, FW), np.uint8)
    cv2.rectangle(mask, (rr, 0), (FW - rr, FH), 255, -1)
    cv2.rectangle(mask, (0, rr), (FW, FH - rr), 255, -1)
    for cx, cy in [(rr, rr), (FW - rr, rr), (rr, FH - rr), (FW - rr, FH - rr)]:
        cv2.circle(mask, (cx, cy), rr, 255, -1)
    mask = (cv2.GaussianBlur(mask, (0, 0), 1.2).astype(np.float32) / 255)[..., None]

    effects = page.get("effects", [])
    for e in effects:
        for k in ("at", "from", "to"):
            if k in e:
                e["_" + k] = anchor(page, e[k])
    shown = [s for s in page["sentences"] if s.get("caption", True)]
    caps = []
    for j, s in enumerate(shown):   # chaque sous-titre s'efface avant l'arrivée du suivant
        end = shown[j + 1]["_t0"] - 0.12 if j + 1 < len(shown) else min(s["_t1"] + 0.8, page["_dur"] - 0.3)
        caps.append((s["_t0"], end, text_layer(s["text"], 52, (255, 255, 255, 255), 960)))
    title = title_layer(page["overlay_title"]) if page.get("overlay_title") else None
    series = text_layer(CFG.get("series", ""), 34, (235, 225, 255, 230), 1000, stroke=3)
    rng = np.random.default_rng(idx)
    shake_keys = rng.normal(size=(int(page["_dur"] * 6) + 4, 2))

    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}",
         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "medium",
         "-pix_fmt", "yuv420p", out_path], stdin=subprocess.PIPE)

    for f in range(n):
        t = f / FPS
        u = t / page["_dur"]
        cx, cy, z = cam_at(cam, u)
        # tremblement
        for e in effects:
            if e["type"] == "shake" and e["_from"] <= t <= e["_to"]:
                p = t * 6
                i0 = int(p)
                fr = p - i0
                j = shake_keys[i0] * (1 - fr) + shake_keys[i0 + 1] * fr
                cx += j[0] * e["amp"]
                cy += j[1] * e["amp"]
        bx = (cx + U * (SW / z)).astype(np.float32)
        by = (cy + V * (SH / z)).astype(np.float32)
        d = cv2.remap(depth, bx, by, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) - 0.5
        k = (u - 0.5) * 2
        mx = bx - d * pdx * k + (bx - cx) * d * 0.035 * u
        my = by - d * pdy * k + (by - cy) * d * 0.035 * u
        for e in effects:
            if e["type"] == "sway":
                x0b, y0b, x1b, y1b = e["box"]
                m = (np.clip((mx - x0b) / 60, 0, 1) * np.clip((x1b - mx) / 60, 0, 1) *
                     np.clip((my - y0b) / 60, 0, 1) * np.clip((y1b - my) / 60, 0, 1))
                mx = mx - e["amp"] * np.sin(2 * np.pi * e["freq"] * t + my * 0.006) * m
        fr_img = cv2.remap(img, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR,
                           borderMode=cv2.BORDER_REFLECT)
        for e in effects:
            if e["type"] == "glow":
                g = np.exp(-((mx - e["x"]) ** 2 + (my - e["y"]) ** 2) / (2 * e["r"] ** 2))
                flick = 1 + 0.08 * np.sin(t * 13.7) + 0.05 * np.sin(t * 7.3)
                fr_img += (g * e["strength"] * flick)[..., None] * np.array([255, 190, 110], np.float32) * 0.6
            elif e["type"] == "darken" and t >= e["_at"]:
                dt = t - e["_at"]
                if e.get("flash") and dt < 0.12:
                    fr_img *= 1.45
                else:
                    a = e["amount"] * smooth(dt / 0.35)
                    fr_img *= (1 - a * np.array([1.0, 0.95, 0.75], np.float32))
            elif e["type"] == "night" and t >= e["_at"]:
                a = e["amount"] * smooth((t - e["_at"]) / 1.4)
                fr_img = fr_img * (1 - a) + fr_img * np.array([0.38, 0.45, 0.85], np.float32) * a
        fr_img = np.clip(fr_img, 0, 255)

        # Fond flou (même image, agrandie et assombrie) + illustration aux coins arrondis.
        small = cv2.resize(fr_img, (90, 120), interpolation=cv2.INTER_AREA)
        bg = cv2.resize(small, (1440, 1920), interpolation=cv2.INTER_LINEAR)[:, 180:1260]
        frame = cv2.GaussianBlur(bg, (0, 0), 6) * 0.42
        frame[FY:FY + FH] = frame[FY:FY + FH] * (1 - mask) + fr_img * mask
        paste(frame, series, 55, 0.9)
        if title is not None:
            a = smooth(t / 0.8) * smooth((page["_dur"] - t) / 0.6)
            grad = np.linspace(0.65, 0, 360, dtype=np.float32)[:, None, None]
            frame[FY:FY + 360] *= (1 - grad * a)
            paste(frame, title, FY + 50, a)
        for t0, t1, layer in caps:
            if t0 - 0.1 <= t <= t1:
                a = smooth((t - t0 + 0.1) / 0.15) * smooth((t1 - t) / 0.15)
                yc = CAP_Y0 + max(0, (CAP_Y1 - CAP_Y0 - layer.shape[0]) // 2)
                paste(frame, layer, yc, a)
        ff.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close()
    ff.wait()
    return out_path


# ---------------------------------------------------------------- sons
def band(x, lo, hi):
    return sosfilt(butter(4, [lo, hi], btype="band", fs=SR, output="sos"), x)


def sfx(kind, dur=None, seed=0):
    r = np.random.default_rng(seed)
    if kind == "clac":
        n = int(0.25 * SR)
        k = np.arange(n) / SR
        x = r.normal(size=n) * np.exp(-k / 0.004) * 0.8 + np.sin(2 * np.pi * 2100 * k) * np.exp(-k / 0.012)
        return band(x, 300, 9000)
    if kind == "fan_down":
        n = int(2.2 * SR)
        k = np.arange(n) / SR
        f = 110 * np.exp(-k / 0.9)
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = (np.sin(ph) + 0.4 * np.sin(2 * ph)) * np.exp(-k / 0.8) * 0.5
        return x + band(r.normal(size=n), 200, 1200) * np.exp(-k / 0.5) * 0.15
    if kind == "scratch":
        out = np.zeros(int(1.3 * SR))
        for i in range(3):
            n = int(0.24 * SR)
            k = np.arange(n) / SR
            env = np.sin(np.pi * k / k[-1]) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 38 * k)))
            s0 = int(i * 0.38 * SR)
            out[s0:s0 + n] += band(r.normal(size=n), 1400, 5200) * env
        return out
    if kind == "snore":
        d = dur or 2.5
        n = int(d * SR)
        k = np.arange(n) / SR
        cyc = np.clip(np.sin(2 * np.pi * k / 1.25), 0, 1) ** 1.5
        rumble = band(r.normal(size=n), 70, 380) * (1 + 0.6 * np.sin(2 * np.pi * 32 * k))
        fade = np.minimum(1, np.minimum(k / 0.2, (d - k) / 0.3))
        return rumble * cyc * fade * 1.4
    if kind == "wind":
        d = dur or 4.0
        n = int(d * SR)
        b = np.cumsum(r.normal(size=n))
        b -= np.convolve(b, np.ones(2400) / 2400, mode="same")
        b /= np.abs(b).max() + 1e-9
        keys = r.uniform(0.25, 1.0, int(d * 0.7) + 3)
        pos = np.arange(n) / SR * 0.7
        i0 = pos.astype(int)
        fr = pos - i0
        env = keys[i0] * (1 - fr) + keys[i0 + 1] * fr
        return band(b, 120, 750) * env
    if kind in ("crickets", "crickets_in"):
        d = dur or 4.0
        n = int(d * SR)
        k = np.arange(n) / SR
        out = np.zeros(n)
        for f0, rate, pan in [(4600, 1.7, 0), (5200, 2.3, 1)]:
            gate = (np.sin(2 * np.pi * rate * k + pan) > 0.55).astype(float)
            pulses = (np.sin(2 * np.pi * 28 * k) > 0).astype(float)
            out += np.sin(2 * np.pi * f0 * k) * gate * pulses
        return band(out, 3500, 7000) * 0.5
    if kind == "birds":
        d = dur or 4.0
        n = int(d * SR)
        out = np.zeros(n)
        t = 0.2
        while t < d - 0.4:
            m = int(0.12 * SR)
            k = np.arange(m) / SR
            f = 2600 + 1600 * np.sin(np.pi * k / k[-1]) * r.uniform(0.6, 1.2)
            tw = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * k / k[-1]) ** 2
            s0 = int(t * SR)
            out[s0:s0 + m] += tw
            t += r.uniform(0.15, 0.9)
        return out * 0.5
    raise ValueError(kind)


def lullaby(total):
    """Berceuse de Brahms (domaine public), timbre de boîte à musique, en boucle."""
    C4 = 261.63
    def f(semi):
        return C4 * 2 ** (semi / 12) * 2      # une octave au-dessus (boîte à musique)
    E, G, C5, B, A, D, F, Cl = 4, 7, 12, 11, 9, 2, 5, 0
    mel = [(E, .5), (E, .5), (G, 2), (E, .5), (E, .5), (G, 2), (E, .5), (G, .5), (C5, 1), (B, 1.5), (A, .5), (A, 1), (G, 1),
           (D, .5), (E, .5), (F, 1), (D, 1), (D, .5), (E, .5), (F, 2), (D, .5), (F, .5), (B, .5), (A, .5), (G, 1), (B, 1), (C5, 2),
           (Cl, .5), (Cl, .5), (C5, 2), (A, .5), (F, .5), (G, 2), (E, .5), (Cl, .5), (F, 1), (G, 1), (A, 1), (G, 2),
           (Cl, .5), (Cl, .5), (C5, 2), (A, .5), (F, .5), (G, 2), (E, .5), (Cl, .5), (F, 1), (E, 1), (D, 1), (Cl, 3)]
    beat = 60 / 64
    n = int(total * SR)
    out = np.zeros(n + SR * 3)
    t = 0.5
    while t < total:
        for semi, dur in mel:
            if t >= total:
                break
            m = int(2.2 * SR)
            k = np.arange(m) / SR
            fr = f(semi)
            note = (np.sin(2 * np.pi * fr * k) + 0.35 * np.sin(2 * np.pi * 2 * fr * k) * np.exp(-k * 3)
                    + 0.12 * np.sin(2 * np.pi * 4.07 * fr * k) * np.exp(-k * 6))
            note *= np.exp(-k * 2.2) * np.minimum(1, k / 0.004)
            s0 = int(t * SR)
            out[s0:s0 + m] += note
            t += dur * beat
        t += 2 * beat
    return out[:n] * 0.35


def build_audio(total):
    n = int(total * SR) + SR
    voice = np.zeros(n)
    fx = np.zeros(n)
    amb = np.zeros(n)
    boost = np.zeros(n)
    for pi, page in enumerate(CFG["pages"]):
        p0 = page["_start"]
        for s in page["sentences"]:
            with wave.open(s["_wav"]) as wf:
                x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float64) / 32768
            g = np.gcd(SR, s["_sr"])
            x = resample_poly(x, SR // g, s["_sr"] // g)
            i0 = int((p0 + s["_t0"]) * SR)
            voice[i0:i0 + len(x)] += x[: n - i0]
        # ambiance de fond de la page
        a_end = anchor(page, page.get("ambience_until")) or page["_dur"]
        if page.get("ambience"):
            kind = page["ambience"]
            x = sfx(kind, dur=a_end + 0.3, seed=pi)
            gain = {"crickets": 0.10, "birds": 0.16}[kind]
            k = np.arange(len(x)) / SR
            fade = np.minimum(1, np.minimum(k / 0.5, (len(x) / SR - k) / 0.5))
            i0 = int(p0 * SR)
            amb[i0:i0 + len(x)] += (x * fade * gain)[: n - i0]
        if page.get("music_boost"):
            boost[int(p0 * SR):int((p0 + page["_dur"]) * SR)] = 1
        for e in page.get("sfx", []):
            kind = e["sfx"]
            if "from" in e:
                t0, t1 = e["from"] * page["_dur"], e["to"] * page["_dur"]
                x = sfx(kind, dur=t1 - t0, seed=pi + 7)
                k = np.arange(len(x)) / SR
                x = x * np.minimum(1, np.minimum(k / 0.8, (len(x) / SR - k) / 0.8))
            else:
                t0 = anchor(page, e["at"])
                x = sfx(kind, dur=e.get("dur"), seed=pi + 11)
                if kind == "crickets_in":
                    x = sfx("crickets", dur=page["_dur"] - t0, seed=pi)
                    k = np.arange(len(x)) / SR
                    x = x * np.minimum(1, k / 1.5) * 0.10 / 0.55
            gain = e.get("gain", 1.0) * {"clac": 0.9, "fan_down": 0.5, "scratch": 0.55, "snore": 0.5,
                                         "wind": 0.28, "crickets_in": 0.55}.get(kind, 0.4)
            i0 = int((p0 + t0) * SR)
            fx[i0:i0 + len(x)] += (x * gain)[: max(0, n - i0)]
    voice /= np.abs(voice).max() / 0.8
    # Musique : discrète sous la voix, plus présente dans les silences et à la fin.
    music = lullaby(n / SR)
    music = np.pad(music, (0, max(0, n - len(music))))[:n]
    env = np.convolve(np.abs(voice), np.ones(int(0.25 * SR)) / (0.25 * SR), mode="same")
    talk = np.clip(env / (env.max() * 0.15), 0, 1)
    talk = np.convolve(talk, np.ones(int(0.4 * SR)) / (0.4 * SR), mode="same")
    boost = np.convolve(boost, np.ones(int(1.5 * SR)) / (1.5 * SR), mode="same")
    mgain = 0.10 + 0.16 * (1 - talk) + 0.12 * boost
    t = np.arange(n) / SR
    fade = np.minimum(1, np.minimum(t / 1.0, (total - t) / 2.5).clip(0))
    mix = (voice + fx + amb + music * mgain) * fade
    stereo = np.stack([mix, mix], 1)
    stereo /= np.abs(stereo).max() / 0.92
    path = os.path.join(WORK, "audio.wav")
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((stereo[: int(total * SR)] * 32767).astype(np.int16).tobytes())
    return path


# ---------------------------------------------------------------- assemblage
def main():
    tts_all()
    total = build_timeline()
    print(f"durée totale : {total:.1f} s, {len(CFG['pages'])} pages")
    for p in CFG["pages"]:          # profondeurs calculées une fois, avant le rendu parallèle
        depth_map(p["image"], load_image(p["image"]))
    with Pool(min(4, os.cpu_count() or 2)) as pool:
        clips = pool.map(render_page, range(len(CFG["pages"])))
    audio = build_audio(total)
    inputs = sum([["-i", c] for c in clips], [])
    chain, last, off = [], "[0:v]", 0.0
    for i in range(1, len(clips)):
        off += CFG["pages"][i - 1]["_dur"] - XFADE
        tag = f"[v{i}]"
        chain.append(f"{last}[{i}:v]xfade=transition=fade:duration={XFADE}:offset={off:.3f}{tag}")
        last = tag
    vmap = ["-filter_complex", ";".join(chain), "-map", last] if chain else ["-map", "0:v"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-i", audio,
                    *vmap, "-map", f"{len(clips)}:a",
                    "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", "-shortest", OUT], check=True)
    print("vidéo :", OUT)


if __name__ == "__main__":
    main()
