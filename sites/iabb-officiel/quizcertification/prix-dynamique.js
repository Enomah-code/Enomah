/* Prix piloté par le cockpit, pour les pages du tunnel.
 *
 * À poser en bas de la page de vente :  <script src="prix-dynamique.js" defer></script>
 * Pour un autre projet du cockpit :      <script src="prix-dynamique.js" data-projet="identifiant-du-projet" defer></script>
 * Les éléments à mettre à jour portent un attribut :
 *   data-emk-prix         → « 4 999 »            (prix de vente)
 *   data-emk-prix-barre   → « 35 000 F CFA »     (masqué si le cockpit met 0)
 *   data-emk-prix-euro    → « ~7,60 € »
 *   data-emk-prix-cad     → « ~10,50 CAD »   data-emk-prix-usd → « ~8,50 $ »
 * window.EMK_PRIX donne le prix en nombre (pour la valeur envoyée au Pixel).
 *
 * Sans réponse du serveur en 8 secondes, la page garde le prix écrit dans son HTML :
 * elle n'est jamais bloquée et n'affiche jamais de case vide.
 */
(function () {
  var API = 'https://script.google.com/macros/s/AKfycbwURk44B53PNSlj850wxAcoSQGBsWQ73cxjQPuuOYqJi9B4N2PEFeI3Gwg96aZbq1ze/exec?action=config';
  // Projet visé : <script src="prix-dynamique.js" data-projet="mon-projet" defer>. Sans cet attribut : AI Business Building.
  var moi = document.currentScript, PROJET = ((moi && moi.getAttribute('data-projet')) || '').toLowerCase().replace(/[^a-z0-9-]/g, '');
  if (PROJET) API += '&projet=' + PROJET;
  var CLE = 'emk_prix' + (PROJET ? '_' + PROJET : ''), DUREE = 10 * 60 * 1000;

  function texte(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' '); }
  function valide(c) { return c && Number(c.prix) === Math.floor(Number(c.prix)) && c.prix >= 500 && c.prix <= 500000; }
  function appliquer(c) {
    if (!valide(c)) return;
    window.EMK_PRIX = Number(c.prix);
    var i, els = document.querySelectorAll('[data-emk-prix]');
    for (i = 0; i < els.length; i++) els[i].textContent = texte(c.prix);
    els = document.querySelectorAll('[data-emk-prix-barre]');
    for (i = 0; i < els.length; i++) { els[i].hidden = !(c.prixBarre > c.prix); if (c.prixBarre > c.prix) els[i].textContent = texte(c.prixBarre) + ' F CFA'; }
    els = document.querySelectorAll('[data-emk-prix-euro]');
    for (i = 0; i < els.length; i++) if (c.euro) els[i].textContent = '~' + c.euro + ' €';
    var demi = function (v) { return (Math.round(v * 2) / 2).toFixed(2).replace('.', ','); };   // arrondi aux 50 centimes
    els = document.querySelectorAll('[data-emk-prix-cad]');
    for (i = 0; i < els.length; i++) els[i].textContent = '~' + demi(c.prix / 476) + ' CAD';
    els = document.querySelectorAll('[data-emk-prix-usd]');
    for (i = 0; i < els.length; i++) els[i].textContent = '~' + demi(c.prix / 588) + ' $';
  }

  var garde = null;
  try { garde = JSON.parse(localStorage.getItem(CLE) || 'null'); } catch (e) {}
  if (garde && garde.c && Date.now() - garde.t < 24 * 3600 * 1000) appliquer(garde.c);   // visiteur venu dans les 24 h : prix gardé (un ancien prix n'est plus réaffiché)
  if (garde && Date.now() - garde.t < DUREE) return;              // encore frais : pas d'appel

  var ctl = window.AbortController ? new AbortController() : null;
  var minuterie = setTimeout(function () { if (ctl) ctl.abort(); }, 8000);
  fetch(API, ctl ? { signal: ctl.signal } : {}).then(function (r) { return r.json(); }).then(function (c) {
    clearTimeout(minuterie);
    if (!valide(c)) return;
    appliquer(c);
    try { localStorage.setItem(CLE, JSON.stringify({ t: Date.now(), c: { prix: c.prix, prixBarre: c.prixBarre, euro: c.euro } })); } catch (e) {}
  }).catch(function () {});
})();
