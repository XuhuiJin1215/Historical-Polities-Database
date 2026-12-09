"""S482 - Stage M1h-2x: blind sample of the Military justifications re-read in S481 (rows 1,251-2,500), then the first
read of the Military justifications from row 2,501 to row 3,500 (P00620-02 to P00857-05), at the S480/S481 standard
(proposal D1-D9 approved, Xuhui "All approved."). Runs after S481_M1h2w.py.

  SB  faults of the blind sample (seed 482; 100 distinct cells of rows 1,251-2,500; 0 clear, 6 stricter) fixed and
      carried to every row with the same English and Chinese (D2, D3); zh_fixed in notes/review/S482-blind-sample.csv.
  FR  Military justifications of rows 2,501-3,500 read for the first time, English beside Chinese (D4, D5): bare
      classical verbs in full (失/据/逐/征/抗/杀/于), 于 + place -> 在, 失X于Y -> X被Y夺去, X之战 for "war with X" ->
      与X交战, the "held its own" family (守土, 守土自保, 守土而已, 守土有余) -> 自保, "a defence held" -> 守住防线,
      "read under Governance" -> 计入治理, "came at the end" -> 发生在阶段末, "first in X" -> 称雄X, noun fragments
      given their verb, 公司 -> 东印度公司, meaning faults fixed to the English (N1-N3); a repeated cell read once and
      carried to every row with the same English and Chinese (two such rows lie after row 3,500).
English, names, grades and facts unchanged. Each change is logged with the old text.
Run from the repo root:  python changes/S482_M1h2x.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S482_M1h2x_fixes as H

SES = 'S482'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'SB': 'fault of the S482 blind sample of the re-read Military rows 1,251-2,500 fixed (S482-blind-sample.csv; N1-N3; S482 D2, D3)',
       'FR': 'Military justification read EN beside ZH, rows 2,501-3,500 (first read): modern Chinese, meaning as the English (N1-N3; S482 D4, D5)'}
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
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-2x: {why}', '')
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
