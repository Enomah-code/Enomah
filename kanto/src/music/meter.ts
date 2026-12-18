import type { MeterId } from './types';

export interface MeterInfo {
  id: MeterId;
  /** Ticks (doubles croches) par mesure. */
  measureTicks: number;
  /** Ticks par temps (le temps est celui du métronome). */
  beatTicks: number;
  /** Nombre de temps (clics du métronome) par mesure. */
  beatsPerMeasure: number;
  /** Notation ABC du tempo, ex. « 1/4 » ou « 3/8 ». */
  abcBeat: string;
}

const METERS: Record<MeterId, MeterInfo> = {
  '2/4': { id: '2/4', measureTicks: 8, beatTicks: 4, beatsPerMeasure: 2, abcBeat: '1/4' },
  '3/4': { id: '3/4', measureTicks: 12, beatTicks: 4, beatsPerMeasure: 3, abcBeat: '1/4' },
  '4/4': { id: '4/4', measureTicks: 16, beatTicks: 4, beatsPerMeasure: 4, abcBeat: '1/4' },
  '6/8': { id: '6/8', measureTicks: 12, beatTicks: 6, beatsPerMeasure: 2, abcBeat: '3/8' },
  '2/2': { id: '2/2', measureTicks: 16, beatTicks: 8, beatsPerMeasure: 2, abcBeat: '1/2' },
  '3/8': { id: '3/8', measureTicks: 6, beatTicks: 6, beatsPerMeasure: 1, abcBeat: '3/8' },
  '9/8': { id: '9/8', measureTicks: 18, beatTicks: 6, beatsPerMeasure: 3, abcBeat: '3/8' },
  '12/8': { id: '12/8', measureTicks: 24, beatTicks: 6, beatsPerMeasure: 4, abcBeat: '3/8' },
};

/** Le temps est-il une noire pointée (mesures composées) ? */
export function isCompound(id: MeterId): boolean {
  return METERS[id].beatTicks === 6;
}

/** Valeur du temps en noires (1 = noire, 1,5 = noire pointée, 2 = blanche). */
export function beatInQuarters(id: MeterId): number {
  return METERS[id].beatTicks / 4;
}

export function meterInfo(id: MeterId): MeterInfo {
  return METERS[id];
}

/** Mesures proposées à l'enregistrement. */
export const METER_IDS: MeterId[] = ['2/4', '3/4', '4/4', '6/8'];
/** Toutes les mesures prises en charge. */
export const ALL_METER_IDS: MeterId[] = ['2/4', '3/4', '4/4', '2/2', '3/8', '6/8', '9/8', '12/8'];

/** Durée d'un tick en secondes pour un tempo donné (tempo exprimé en temps / minute). */
export function tickSeconds(tempo: number, meter: MeterId): number {
  return 60 / tempo / meterInfo(meter).beatTicks;
}
