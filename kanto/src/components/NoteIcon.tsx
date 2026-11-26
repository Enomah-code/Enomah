// Petites icônes de valeurs de notes, dessinées en SVG (pas de police musicale nécessaire).
export type IconKind = 'whole' | 'half' | 'quarter' | 'eighth' | 'sixteenth' | 'rest' | 'dot' | 'tie';

export function NoteIcon({ kind }: { kind: IconKind }) {
  const common = { width: 22, height: 26, viewBox: '0 0 22 26', 'aria-hidden': true } as const;
  if (kind === 'dot') {
    return (
      <svg {...common}>
        <ellipse cx="8" cy="19" rx="5" ry="3.6" transform="rotate(-20 8 19)" fill="currentColor" />
        <rect x="12.2" y="2" width="1.6" height="17" fill="currentColor" />
        <circle cx="18" cy="19" r="2" fill="currentColor" />
      </svg>
    );
  }
  if (kind === 'tie') {
    return (
      <svg {...common}>
        <path d="M2 14 Q11 24 20 14" stroke="currentColor" strokeWidth="2" fill="none" strokeLinecap="round" />
      </svg>
    );
  }
  if (kind === 'rest') {
    return (
      <svg {...common}>
        <path d="M8 3 L14 10 L9 15 L14 21 Q8 19 9 24 Q4 19 10 18 L6 13 L10 9 Z" fill="currentColor" />
      </svg>
    );
  }
  const hollow = kind === 'whole' || kind === 'half';
  const stem = kind !== 'whole';
  const flags = kind === 'eighth' ? 1 : kind === 'sixteenth' ? 2 : 0;
  return (
    <svg {...common}>
      <ellipse
        cx="8"
        cy="19"
        rx="5"
        ry="3.6"
        transform="rotate(-20 8 19)"
        fill={hollow ? 'none' : 'currentColor'}
        stroke="currentColor"
        strokeWidth={hollow ? 1.8 : 0}
      />
      {stem && <rect x="12.2" y="2" width="1.6" height="17" fill="currentColor" />}
      {Array.from({ length: flags }, (_, i) => (
        <path key={i} d={`M13 ${2 + i * 5} q6 3 5 9 q-1 -4 -5 -5 z`} fill="currentColor" />
      ))}
    </svg>
  );
}
