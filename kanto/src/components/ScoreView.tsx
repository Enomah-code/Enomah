import abcjs from 'abcjs';
import { useEffect, useRef } from 'react';

interface Props {
  abc: string;
  onRendered: (tune: abcjs.TuneObject) => void;
  /** Clic sur une note : positions de l'élément dans le texte ABC, et déplacement vertical (glisser). */
  onNoteClick?: (startChar: number, endChar: number, dragSteps: number) => void;
  /** Zone du texte ABC à surligner (note sélectionnée). */
  highlight?: [number, number] | null;
}

/** Affiche la partition (SVG), permet de cliquer et de glisser les notes. */
export function ScoreView({ abc, onRendered, onNoteClick, highlight }: Props) {
  const ref = useRef<HTMLDivElement>(null);
  const tuneRef = useRef<abcjs.TuneObject | null>(null);
  const cb = useRef(onRendered);
  const click = useRef(onNoteClick);
  cb.current = onRendered;
  click.current = onNoteClick;

  useEffect(() => {
    if (!ref.current) return;
    const narrow = window.innerWidth < 640;
    const tunes = abcjs.renderAbc(ref.current, abc, {
      add_classes: true,
      responsive: 'resize',
      staffwidth: narrow ? 520 : 820,
      wrap: { minSpacing: 1.6, maxSpacing: 2.6, preferredMeasuresPerLine: narrow ? 2 : 4 },
      paddingtop: 10,
      paddingbottom: 10,
      paddingleft: 10,
      paddingright: 10,
      dragging: true,
      selectTypes: ['note'],
      selectionColor: '#b5462f',
      dragColor: '#2f7d55',
      clickListener: (abcElem, _tune, _classes, _analysis, drag) => {
        const el = abcElem as unknown as { startChar: number; endChar: number };
        click.current?.(el.startChar, el.endChar, drag?.step ?? 0);
      },
      format: {
        titlefont: 'Georgia 22',
        vocalfont: 'Helvetica 12',
        annotationfont: 'Helvetica 12',
        gchordfont: 'Helvetica 13 bold',
        tempofont: 'Helvetica 12',
        voicefont: 'Helvetica 11',
      },
    });
    if (tunes[0]) {
      tuneRef.current = tunes[0];
      cb.current(tunes[0]);
    }
  }, [abc]);

  // Surligne la note sélectionnée après chaque rendu.
  useEffect(() => {
    const engraver = (tuneRef.current as unknown as { engraver?: { rangeHighlight: (a: number, b: number) => void } })?.engraver;
    if (engraver && highlight) engraver.rangeHighlight(highlight[0], highlight[1]);
  }, [abc, highlight]);

  return <div className="score" ref={ref} aria-label="Partition : touchez une note pour la modifier" />;
}
