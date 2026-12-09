"""S487 - Stage M1h-3c: h3 continues with the attributes. Full read of the Chinese notes of polity_attributes, cells 1-2,229 of
11,136 distinct (English beside Chinese, row order; rows 1-3,625 of 17,540), under S487 D1-D8 (all option a). The rest goes to S488.

  FR  full read of a cell: modern Chinese, meaning as the English (N1-N5): possessive 之 -> 的 with the protected forms,
      bare classical verbs and 为X所V written out, dropped facts restored, additions not in the English removed.
  RP  read cell changed only by the rule pass (之 -> 的, 卒, 然, 奔 ...); read as a diff, still a read cell.
  SF  four faults found by the S486 blind sample (relations 2, administrations 2).
A repeated cell is read once and carried to every row with the same English and Chinese. Unread cells are left untouched.
Each change is logged with the old text.
Run from the repo root:  python changes/S487_M1h3c.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S487_M1h3c_fixes as H

SES = 'S487'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'FR': 'attribute note read EN beside ZH: modern Chinese, meaning as the English (N1-N5; S487 D4)',
       'RP': 'attribute note read; rule pass only (之 -> 的 etc.; S487 D3)',
       'SF': 'fault found by the S486 blind sample (S487 D2)'}
NAT = {'relations': ('from_id', 'to_id', 'type', 'start'), 'administrations': ('admin_id',),
       'polity_attributes': ('polity_id', 'attribute', 'value_id', 'role', 'start')}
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
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-3c: {why}', '')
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
