"""S485 - Stage M1h-2za: blind sample of the Military justifications first read in S484 (rows 4,751-6,352), the
须更甚 list, then the first full read of rows 6,353-7,948 (P01831-01 to P02478-02), the last Military block, under
S482 D14 b (proposal D1-D10 approved; D3 with Xuhui's note: the closing sample of the new block in this session).
Runs after S484_M1h2z.py.

  SB  faults of the blind sample (seed 485; 100 distinct cells of rows 4,751-6,352; 1 clear, 3 stricter) fixed and
      carried to every row with the same English and Chinese (D2, D3); zh_fixed in notes/review/S485-blind-sample.csv.
  SL  form list in closed Military rows: 须更甚 -> 要求更高 in P00297-14, P00721-04, P00788-11, P00793-12 (S484 D14 a;
      S485 D4); the sample's stricter forms 随X败 (P00659-15) and 不克 (P01466-01) (D3, D14b-3).
  FR  first full read of rows 6,353-7,948, English beside Chinese, the 282 cells of the S483 rule draft read as part
      of it (D5, D14b-2): meaning, names and what the draft missed (P01949-03 Medina dropped; P02213-05 "army lost in
      Poland" as taken by Poland; P02246-01 "lost to Granada" as the fleet taken; P02345-03 "nearly won" as a win;
      P02444-01 central Mexico as 中美洲; P02196-03 Murad II dropped; "sacked" as 毁/击破/攻破/劫掠 -> 洗劫; 与X之战,
      亡于, 拒X而保Y, 不克, 末年 written out; "a region out of contact" in the S480 form 所在地区与外界隔绝).
A repeated cell is read once and carried to every row with the same English and Chinese.
English, grades and facts unchanged. Each change is logged with the old text.
Run from the repo root:  python changes/S485_M1h2za.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S485_M1h2za_fixes as H

SES = 'S485'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'SB': 'fault of the S485 blind sample of Military rows 4,751-6,352 fixed (S485-blind-sample.csv; N1-N3; S485 D2, D3)',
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
