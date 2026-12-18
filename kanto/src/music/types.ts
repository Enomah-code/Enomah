// Types partagés du moteur musical.
// Unité de temps de la partition : le « tick » = une double croche (1/16).

export const TICKS_PER_QUARTER = 4;

/** Une mesure de l'analyse de hauteur (toutes les 10 ms environ). */
export interface PitchFrame {
  /** Temps en secondes (centre de la fenêtre d'analyse). */
  t: number;
  /** Hauteur en demi-tons MIDI (non arrondie), ou null si silence / bruit. */
  midi: number | null;
  /** Volume (RMS) de la fenêtre. */
  rms: number;
}

/** Note détectée dans l'enregistrement, avant mise en rythme. */
export interface RawNote {
  /** Début en secondes. */
  start: number;
  /** Fin en secondes. */
  end: number;
  /** Hauteur MIDI entière (60 = do central). */
  midi: number;
  /** Hauteur exacte mesurée (non arrondie), utile pour corriger vers la gamme. */
  exact?: number;
}

export type MeterId = '2/4' | '3/4' | '4/4' | '6/8' | '2/2' | '3/8' | '9/8' | '12/8';

/** Note ou silence de la partition. */
export interface Note {
  /** Hauteur MIDI, ou null pour un silence. */
  pitch: number | null;
  /** Début en ticks depuis le début du morceau. */
  start: number;
  /** Durée en ticks. */
  dur: number;
  /** Vrai si la note est liée à la suivante (même hauteur). */
  tieNext?: boolean;
}

export type Mode = 'major' | 'minor';

export interface Key {
  /** Classe de hauteur de la tonique (0 = do, 1 = do#, … 11 = si). */
  tonic: number;
  mode: Mode;
}

export interface ChordSlot {
  start: number;
  dur: number;
  /** Nom de l'accord (ex. « G », « Em », « D7 »), null si silence. */
  name: string | null;
}

export type VoiceId = 'S' | 'A' | 'T' | 'B';

export interface Score {
  title: string;
  tempo: number;
  meter: MeterId;
  key: Key;
  /** Voix présentes : S toujours, A/T/B après harmonisation. */
  voices: Partial<Record<VoiceId, Note[]>> & { S: Note[] };
  chords?: ChordSlot[];
  /** Paroles telles que tapées par l'utilisateur. */
  lyrics: string;
}
