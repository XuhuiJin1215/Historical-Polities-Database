"""S478 - Stage M1h-2t: blind samples of Social welfare, Culture and Technology, then the full read of the
Military justifications, rows 1-1,250 (P00001-01 to P00327-01) (proposal D1-D11 approved, Xuhui "OK.").

  SB  faults of the blind samples (seed 478; 100 cells each, rows of earlier samples excluded) fixed: Social welfare 4
      (1 clear, 3 stricter), Culture 5 (1 clear, 4 stricter), Technology 3 (stricter); a fixed template carried to
      every row with the same English and Chinese (D1); zh_fixed in notes/review/S478-blind-samples.csv.
  MR  Military justifications read in full, English beside Chinese, in row order (D3, D5): bare classical verbs in
      full (失/据/杀/俘/拒/逐X出/胜于/赖), possessive 之 -> 的, classical constructions in modern form, dropped facts
      restored and meaning faults fixed to the English (N1-N3); a repeated cell read once and carried to every row
      with the same English and Chinese.
English, names, grades and facts unchanged. Each change is logged with the old text.
Run from the repo root:  python changes/S478_M1h2t.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S478_M1h2t_fixes as H

SES = 'S478'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'SB': 'fault of the S478 blind sample fixed (S478-blind-samples.csv; N1-N4; S478 D1)',
       'MR': 'Military justification read in full EN beside ZH: modern Chinese, meaning as the English (N1-N3; S478 D3, D5)'}
NAT = {'flags': ('polity_id', 'start'), 'administrations': ('admin_id',), 'relations': ('from_id', 'to_id', 'type', 'start'),
       'polity_attributes': ('polity_id', 'attribute', 'value_id', 'role', 'start'), 'measures': ('scope_id',),
       'exclusions': ('exclusion_id',), 'spans': ('polity_id', 'span_no'), 'events': ('event_id',), 'ratings': ('scope_id',)}
d = Data('.', session=SES)
index = {}
for path in sorted({c[0] for c in H.CELLS}):
    name = path[5:-4]
    index[path] = {'|'.join(r[c] for c in NAT[name]): r for r in d.t[name]}
stats = collections.Counter(); diff = []
for path, k, col, old, new, cls in H.CELLS:
    r = index[path].get(k)
    if r is None:
        raise SystemExit(f'{path} {k}: no such row')
    if r[col] != old:
        raise SystemExit(f'{path} {k} {col}: is {r[col]!r}, expected {old!r}')
    r[col] = new
    d._touch(path[5:-4])
    why = '; '.join(WHY[c] for c in cls.split('+'))
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-2t: {why}', '')
    for c in cls.split('+'):
        stats[(path, col, c)] += 1
    diff.append({'class': cls, 'table': path, 'id': k, 'column': col, 'old': old, 'new': new})
print(f'{SES}: {len(diff)} changes')
for (p, l, k), v in sorted(stats.items()):
    print(f'  {p:<30} {l:<14} {k:<4} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
