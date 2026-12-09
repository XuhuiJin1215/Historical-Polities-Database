"""S485 - Stage M1h-2za, second part: the closing blind sample of Military rows 6,353-7,948 (seed 486; drawn and
judged after the apply of S485_M1h2za.py, Xuhui's D3 note; 100 distinct cells, 0 clear, 3 stricter: 3 %, not tripped)
and the list of its stricter form across Military (S482 D14b-3). Runs after S485_M1h2za.py.

  CS  stricter faults of the closing sample (P02097-05 守御法国边境; P02097-06, P02374-05 X之战属治理) fixed;
      zh_fixed in notes/review/S485-close-sample.csv.
  CL  the X之战属/计入治理 template form in the other Military cells (P00333-14, P00893-05, P01046-07, P01227-03)
      -> X的战争 / X之间的战争; the battle name 蒙特穆尔洛之战 (P00788-01) kept.
English, grades and facts unchanged. Each change is logged with the old text.
Run from the repo root:  python changes/S485_M1h2za_close.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S485_M1h2za_close_fixes as H

SES = 'S485'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'CS': 'stricter fault of the S485 closing blind sample of Military rows 6,353-7,948 fixed (S485-close-sample.csv; N1-N3; S485 D3)',
       'CL': 'form list across Military from the S485 closing sample: X之战属/计入治理 -> X的战争 (N1-N3; S482 D14b-3; S485 D3)',
       'SB': 'fault of the S485 blind sample of Military rows 4,751-6,352 fixed (S485-blind-sample.csv; N1-N3; S485 D2, D3)',
       'SL': 'form list in closed Military rows: 须更甚 -> 要求更高 and the sample\'s stricter forms (N1-N3; S484 D14; S485 D3, D4)',
       'FR': 'Military justification read EN beside ZH, rows 6,353-7,948 (first read; S483 rule draft read as part of it): modern Chinese, meaning as the English (N1-N3; S482 D14b-2; S485 D5)'}
NAT = {'ratings': ('scope_id',)}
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
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-2za: {why}', '')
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
