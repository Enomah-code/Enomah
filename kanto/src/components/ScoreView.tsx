import abcjs from 'abcjs';
import { useEffect, useRef } from 'react';

interface Props {
  abc: string;
  onRendered: (tune: abcjs.TuneObject) => void;
}

/** Affiche la partition (SVG) et renvoie l'objet utilisé ensuite pour la lecture. */
export function ScoreView({ abc, onRendered }: Props) {
  const ref = useRef<HTMLDivElement>(null);
  const cb = useRef(onRendered);
  cb.current = onRendered;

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
      format: {
        titlefont: 'Georgia 22',
        vocalfont: 'Helvetica 12',
        annotationfont: 'Helvetica 12',
        gchordfont: 'Helvetica 13 bold',
        tempofont: 'Helvetica 12',
        voicefont: 'Helvetica 11',
      },
    });
    if (tunes[0]) cb.current(tunes[0]);
  }, [abc]);

  return <div className="score" ref={ref} aria-label="Partition" />;
}
