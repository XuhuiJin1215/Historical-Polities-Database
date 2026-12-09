"""S479 - Stage M1h-2u: blind sample of the Military justifications read in S478 (rows 1-1,250), then the full
read of the Military justifications, rows 1,251-2,500 (P00327-04 to P00620-01) (proposal D1-D8 approved, Xuhui "Approved.").

  SB  faults of the blind sample (seed 479; 100 distinct cells of rows 1-1,250; 0 clear, 10 stricter) fixed and
      carried to every row with the same English and Chinese (D1); zh_fixed in notes/review/S479-blind-sample.csv.
  MR  Military justifications read in full, English beside Chinese, in row order (D3, D4): bare classical verbs in
      full (失/据/抗/逐/得/夺/征/平/侵), 失X于Y -> X被Y夺去, 胜于X -> 在X获胜, possessive 之 -> 的, classical
      constructions (方/赖/尽有/入寇) in modern form, dropped facts restored and meaning faults fixed to the English
      (N1-N3); a repeated cell read once and carried to every row with the same English and Chinese.
English, grades and facts unchanged. Each change is logged with the old text.
Run from the repo root:  python changes/S479_M1h2u.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S479_M1h2u_fixes as H

SES = 'S479'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'SB': 'fault of the S479 blind sample of Military rows 1-1,250 fixed (S479-blind-sample.csv; N1-N3; S479 D1)',
       'MR': 'Military justification read in full EN beside ZH, rows 1,251-2,500: modern Chinese, meaning as the English (N1-N3; S479 D3, D4)'}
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
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-2u: {why}', '')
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
