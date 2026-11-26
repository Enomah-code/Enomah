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
};

export function meterInfo(id: MeterId): MeterInfo {
  return METERS[id];
}

export const METER_IDS: MeterId[] = ['2/4', '3/4', '4/4', '6/8'];

/** Durée d'un tick en secondes pour un tempo donné (tempo exprimé en temps / minute). */
export function tickSeconds(tempo: number, meter: MeterId): number {
  return 60 / tempo / meterInfo(meter).beatTicks;
}
