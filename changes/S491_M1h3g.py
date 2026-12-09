"""S491 - Stage M1h-3g: h3 continues with the attributes. Full read of the Chinese notes of polity_attributes, unread distinct
cells 1-2,402 of 4,667 (English beside Chinese, row order; rows 9,611-13,955 of 17,540, P01222-P01917), under S491 D1-D5
(all option a). The rest (from P01918, row 13,956) goes to S491.

  FR  full read of a cell: modern Chinese, meaning as the English (N1-N5): possessive 之 -> 的 with the protected forms,
      bare classical verbs and 为X所V written out, dropped facts restored, additions not in the English removed.
  RP  read cell changed only by the rule pass (之 -> 的 etc.); read as a diff, still a read cell.
A repeated cell is read once and carried to every row with the same English and Chinese. Unread cells are left untouched.
Each change is logged with the old text.
Run from the repo root:  python changes/S491_M1h3g.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S491_M1h3g_fixes as H

SES = 'S491'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'FR': 'attribute note read EN beside ZH: modern Chinese, meaning as the English (N1-N5; S491 D3)',
       'RP': 'attribute note read; rule pass only (之 -> 的 etc.; S491 D2)',
       'SF': 'unused'}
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
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-3g: {why}', '')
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
