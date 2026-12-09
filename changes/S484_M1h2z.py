"""S484 - Stage M1h-2z: blind sample of the Military justifications first read in S483 (rows 3,501-4,750), then the
first full read of rows 4,751-6,352 (P01175-09 to P01830-04), under S482 D14 b (proposal D1-D10 approved, Xuhui
"Approved."). Runs after S483_M1h2y.py.

  SB  fault of the blind sample (seed 484; 100 distinct cells of rows 3,501-4,750; 0 clear, 1 stricter) fixed and
      carried to every row with the same English and Chinese (D2, D3); zh_fixed in notes/review/S484-blind-sample.csv.
  FR  first full read of rows 4,751-6,352, English beside Chinese, the 285 cells of the S483 rule draft read as part
      of it (D4, D14b-2): meaning, names and what the draft missed (P01470-02 "then beaten until dispersed" given as
      the victor's repeated wins; P01440-01 至今归仁 read as "until now"; P01789-01 Urus Khan given as 兀鲁思 "ulus";
      P01235-04 半岛的盾 rule artifact; "sacked" as 攻破/击破 -> 洗劫; classical 寇/拒/役属/控弦/相攻/失X written out).
A repeated cell is read once and carried to every row with the same English and Chinese.
English, grades and facts unchanged. Each change is logged with the old text.
Run from the repo root:  python changes/S484_M1h2z.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S484_M1h2z_fixes as H

SES = 'S484'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'SB': 'fault of the S484 blind sample of Military rows 3,501-4,750 fixed (S484-blind-sample.csv; N1-N3; S484 D2, D3)',
       'FR': 'Military justification read EN beside ZH, rows 4,751-6,352 (first read; S483 rule draft read as part of it): modern Chinese, meaning as the English (N1-N3; S482 D14b-2; S484 D4)'}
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
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-2z: {why}', '')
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
