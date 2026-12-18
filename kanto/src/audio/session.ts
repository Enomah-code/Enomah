// Sortie du son sur téléphone.
// Quand le micro est ouvert, le téléphone passe en mode « appel » : le son sort par le petit
// haut-parleur de l'oreille. On repasse en mode « lecture » (grand haut-parleur) dès que le micro
// est fermé, et avant chaque écoute.

type AudioSessionType = 'auto' | 'playback' | 'transient' | 'transient-solo' | 'ambient' | 'play-and-record';

function session(): { type: AudioSessionType } | undefined {
  return (navigator as unknown as { audioSession?: { type: AudioSessionType } }).audioSession;
}

/** Avant d'enregistrer : micro + son. */
export function audioForRecording(): void {
  const s = session();
  if (s) s.type = 'play-and-record';
}

/** Pour écouter : grand haut-parleur (ou écouteurs s'ils sont branchés). */
export function audioForPlayback(): void {
  const s = session();
  if (s) s.type = 'playback';
}
