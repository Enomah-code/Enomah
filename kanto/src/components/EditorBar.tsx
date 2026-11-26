import { frenchName, referenceDoh, solfa } from '../music/theory';
import type { Score, VoiceId } from '../music/types';
import type { Selection } from '../music/edit';
import { meterInfo } from '../music/meter';
import { NoteIcon, type IconKind } from './NoteIcon';

const VOICE_NAMES: Record<VoiceId, string> = { S: 'Soprano', A: 'Alto', T: 'Ténor', B: 'Basse' };

export type EditAction =
  | { type: 'semitone'; delta: number }
  | { type: 'octave'; delta: number }
  | { type: 'duration'; ticks: number }
  | { type: 'dot' }
  | { type: 'rest' }
  | { type: 'tie' }
  | { type: 'letter'; letter: string }
  | { type: 'move'; delta: number }
  | { type: 'undo' }
  | { type: 'redo' }
  | { type: 'addMeasure' }
  | { type: 'removeMeasure' }
  | { type: 'deselect' };

const DURATIONS: { ticks: number; icon: IconKind; label: string; key: string }[] = [
  { ticks: 1, icon: 'sixteenth', label: 'Double croche', key: '3' },
  { ticks: 2, icon: 'eighth', label: 'Croche', key: '4' },
  { ticks: 4, icon: 'quarter', label: 'Noire', key: '5' },
  { ticks: 8, icon: 'half', label: 'Blanche', key: '6' },
  { ticks: 16, icon: 'whole', label: 'Ronde', key: '7' },
];

interface Props {
  score: Score;
  selection: Selection | null;
  canUndo: boolean;
  canRedo: boolean;
  onAction: (a: EditAction) => void;
}

/** Barre d'édition, inspirée de la palette de saisie de MuseScore. */
export function EditorBar({ score, selection, canUndo, canRedo, onAction }: Props) {
  const notes = selection ? score.voices[selection.voice] : undefined;
  const note = notes && selection ? notes[selection.index] : undefined;
  const mi = meterInfo(score.meter);
  let info = 'Touchez une note de la partition pour la modifier.';
  if (note && selection && notes) {
    const measure = Math.floor(note.start / mi.measureTicks) + 1;
    if (note.pitch == null) info = `${VOICE_NAMES[selection.voice]} · mesure ${measure} · silence (tapez une lettre A à G pour y mettre une note)`;
    else {
      const doh = referenceDoh(notes.filter((n) => n.pitch != null).map((n) => n.pitch as number), score.key);
      info = `${VOICE_NAMES[selection.voice]} · mesure ${measure} · ${frenchName(note.pitch, score.key)} · sol-fa ${solfa(note.pitch, score.key, doh)}`;
    }
  }
  const disabled = !note;
  const btn = (label: string, action: EditAction, content: React.ReactNode, extra = '', off = disabled) => (
    <button type="button" className={'tool ' + extra} title={label} aria-label={label} disabled={off} onClick={() => onAction(action)}>
      {content}
    </button>
  );

  return (
    <div className={'editor' + (note ? ' active' : '')} role="toolbar" aria-label="Édition de la partition">
      <p className="editor-info" aria-live="polite">
        {info}
      </p>
      <div className="tools">
        <div className="group">
          {btn('Note précédente (←)', { type: 'move', delta: -1 }, '◀')}
          {btn('Note suivante (→)', { type: 'move', delta: 1 }, '▶')}
        </div>
        <div className="group">
          {btn('Demi-ton plus haut (↑)', { type: 'semitone', delta: 1 }, '♯ ↑')}
          {btn('Demi-ton plus bas (↓)', { type: 'semitone', delta: -1 }, '♭ ↓')}
          {btn('Octave au-dessus (Ctrl + ↑)', { type: 'octave', delta: 1 }, '8va')}
          {btn('Octave en dessous (Ctrl + ↓)', { type: 'octave', delta: -1 }, '8vb')}
        </div>
        <div className="group">
          {DURATIONS.map((d) =>
            btn(`${d.label} (${d.key})`, { type: 'duration', ticks: d.ticks }, <NoteIcon kind={d.icon} />, note && note.dur === d.ticks ? 'on' : ''),
          )}
          {btn('Pointée (.)', { type: 'dot' }, <NoteIcon kind="dot" />)}
          {btn('Liaison avec la note suivante (+)', { type: 'tie' }, <NoteIcon kind="tie" />, note?.tieNext ? 'on' : '')}
          {btn('Silence (0 ou Suppr)', { type: 'rest' }, <NoteIcon kind="rest" />)}
        </div>
        <div className="group letters">
          {['C', 'D', 'E', 'F', 'G', 'A', 'B'].map((l, i) =>
            btn(`Note ${['do', 'ré', 'mi', 'fa', 'sol', 'la', 'si'][i]} (${l})`, { type: 'letter', letter: l }, ['do', 'ré', 'mi', 'fa', 'sol', 'la', 'si'][i]),
          )}
        </div>
        <div className="group">
          {btn('Annuler (Ctrl + Z)', { type: 'undo' }, '↶ Annuler', '', !canUndo)}
          {btn('Rétablir (Ctrl + Y)', { type: 'redo' }, '↷ Rétablir', '', !canRedo)}
          {btn('Ajouter une mesure à la fin', { type: 'addMeasure' }, '+ Mesure', '', false)}
          {btn('Retirer la dernière mesure', { type: 'removeMeasure' }, '− Mesure', '', false)}
        </div>
      </div>
      <p className="hint keys">
        Clavier : ↑ ↓ demi-ton · Ctrl + ↑ ↓ octave · ← → note voisine · A à G hauteur · 3 à 7 durée · . pointée · + liaison · 0
        silence · Ctrl + Z annuler. Vous pouvez aussi glisser une note vers le haut ou le bas.
      </p>
    </div>
  );
}
