"""S483 - Stage M1h-2y: blind sample of the Military justifications first read in S482 (rows 2,501-3,500), the rule
draft of the catalogued forms over rows 3,501-7,948 read as one-line diffs, then the first full read of rows
3,501-4,750 (P00857-06 to P01175-08), under S482 D14 b (proposal D1-D10 approved, Xuhui "All approved.").
Runs after S482_M1h2x.py.

  SB  faults of the blind sample (seed 483; 100 distinct cells of rows 2,501-3,500; 0 clear, 3 stricter) fixed and
      carried to every row with the same English and Chinese (D2, D3); zh_fixed in notes/review/S483-blind-sample.csv.
  SL  the stricter sample form X之首 fixed by list across rows 1-3,500 (D14b-3): X之首 -> 称雄X (14 cells; one
      "sacked" given as 攻破 in the same cell -> 洗劫).
  RD  rule draft over rows 4,751-7,948 (D4, D14b-1), every draft read as a one-line diff: 于治理中判读 -> 计入治理;
      在阶段末/初 -> 发生在阶段末/初; 阶段之末 -> 阶段末; 于本阶段/境内/境外 -> 在…; 据其地 -> 占据其领土; the
      守土 family -> 自保 (守住防线 for "a defence held"); 于 + place -> 在; 失X于Y -> X被Y夺去; X之首 -> 称雄X;
      公司 -> 东印度公司 (or the company named in the English); bare 逐/征/据/抗/杀/围/掠/赖/破/胜于 written out.
  FR  first full read of rows 3,501-4,750, English beside Chinese, after the draft (D5, D14b-2): meaning, names
      and what the rules missed (P00917-09 "driven from" given as 逐出, P01022-07 "lost Pavón" given as 击败帕翁,
      P00949-01 "the Spanish expedition", P01037-05 the Pacific colonies narrowed to 菲律宾, P01829-01 "sacked" as 破).
A repeated cell is read once and carried to every row with the same English and Chinese.
English, names, grades and facts unchanged. Each change is logged with the old text.
Run from the repo root:  python changes/S483_M1h2y.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S483_M1h2y_fixes as H

SES = 'S483'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'SB': 'fault of the S483 blind sample of Military rows 2,501-3,500 fixed (S483-blind-sample.csv; N1-N3; S483 D2, D3)',
       'SL': 'stricter sample form X之首 fixed by list across Military rows 1-3,500 (N1; S482 D14b-3; S483 D3)',
       'RD': 'Military justification, rule draft of the catalogued forms read as a one-line diff, rows 4,751-7,948 (N1-N3; S482 D14b-1; S483 D4)',
       'FR': 'Military justification read EN beside ZH, rows 3,501-4,750 (first read, after the rule draft): modern Chinese, meaning as the English (N1-N3; S482 D14b-2; S483 D5)'}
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
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-2y: {why}', '')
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
