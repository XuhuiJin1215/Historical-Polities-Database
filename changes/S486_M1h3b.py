"""S486 - Stage M1h-3b: h3 begins. Full read of the Chinese notes of relations (2,143 distinct cells), flags (761) and
administrations (942), English beside Chinese, under S485 D2a-D8a (proposal D1-D8 approved). Runs after S485_M1h2za.py.

  FR  full read of every distinct cell; meaning as the English, modern written Chinese (N1-N5): possessive 之 -> 的,
      bare classical verbs and 为X所V written out, dropped facts restored, additions not in the English removed,
      names and title marks 《》 checked, dynasty and treaty forms made uniform.
  RP  rule pass on residual free-之 and 为X所 cells (the S477 rules and artifact guards).
  GL  flags: 维基共享 -> 维基共享资源 (global form).
A repeated cell is read once and carried to every row with the same English and Chinese. English and keys unchanged.
Each change is logged with the old text.
Run from the repo root:  python changes/S486_M1h3b.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S486_M1h3b_fixes as H

SES = 'S486'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'FR': 'note read EN beside ZH (first h3 read): modern Chinese, meaning as the English (N1-N5; S485 D2a)',
       'RP': 'rule pass on residual free-之 / 为X所 cell (S477 rules, artifact guard; S485 D2a)',
       'GL': 'flags: 维基共享 -> 维基共享资源 (global form; S485 D2a)'}
NAT = {'relations': ('from_id', 'to_id', 'type', 'start'), 'flags': ('polity_id', 'start'), 'administrations': ('admin_id',)}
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
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-3b: {why}', '')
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
