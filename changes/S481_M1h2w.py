"""S481 - Stage M1h-2w: blind sample of the Military justifications re-read in S480 (rows 1-1,250), then the full
re-read of the Military justifications, rows 1,251-2,500 (P00327-04 to P00620-01), at the S480 standard (proposal D1-D9
approved, Xuhui "All approved."). Runs after S480_M1h2v.py.

  SB  faults of the blind sample (seed 481; 100 distinct cells of rows 1-1,250; 0 clear, 3 stricter) fixed and carried
      to every row with the same English and Chinese (D2, D3); zh_fixed in notes/review/S481-blind-sample.csv.
  RR  Military justifications of rows 1,251-2,500 re-read in full, English beside Chinese (D4, D6): bare classical
      verbs in full, 于 + place -> 在, X之战 for "war with X" -> 与X交战, truncated dynasty names completed, the
      "held its own" template in the one form 自保, noun fragments given their verb, meaning faults fixed to the
      English (N1-N3); a repeated cell read once and carried to every row with the same English and Chinese.
English, names, grades and facts unchanged. Each change is logged with the old text.
Run from the repo root:  python changes/S481_M1h2w.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S481_M1h2w_fixes as H

SES = 'S481'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'SB': 'fault of the S481 blind sample of the re-read Military rows 1-1,250 fixed (S481-blind-sample.csv; N1-N3; S481 D2, D3)',
       'RR': 'Military justification re-read in full EN beside ZH, rows 1,251-2,500: modern Chinese, meaning as the English (N1-N3; S481 D4, D6)'}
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
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-2w: {why}', '')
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
