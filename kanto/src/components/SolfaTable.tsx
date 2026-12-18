import { solfaTable } from '../music/solfaTable';
import type { Score } from '../music/types';

const NAMES = { S: 'Soprano', A: 'Alto', T: 'Ténor', B: 'Basse' } as const;

/** Partition en tonic sol-fa, mesure par mesure, toutes les voix alignées. */
export function SolfaTable({ score }: { score: Score }) {
  const rows = solfaTable(score);
  const measures = rows[0]?.measures.length ?? 0;
  const perLine = 4;
  const lines = Math.ceil(measures / perLine);
  return (
    <div className="solfa">
      {Array.from({ length: lines }, (_, l) => (
        <table key={l} className="solfa-system">
          <tbody>
            {rows.map((r) => (
              <tr key={r.voice}>
                <th scope="row" title={NAMES[r.voice]}>
                  {rows.length > 1 ? r.voice : ''}
                </th>
                {r.measures.slice(l * perLine, (l + 1) * perLine).map((m, i) => (
                  <td key={i}>
                    <span className="bar">|</span> {m}
                  </td>
                ))}
                {l === lines - 1 && <td className="end">‖</td>}
              </tr>
            ))}
          </tbody>
        </table>
      ))}
    </div>
  );
}
