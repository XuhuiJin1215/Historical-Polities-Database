"""S517 - Stage M1i I2: S516 decisions (Xuhui: D3 b, D1, D2, D4, D5 a).
  P   measures notes: sub-million population figures 约0.x百万 -> 万 / 人 by the site formatter's rule (S516 D2 a);
      a value with more than three significant digits or under 10,000 people is written in full (396,149人, 3,000人)
  A   measures and crosswalk area notes: 0.x万(平方公里) -> N平方公里 (S516 D2 a)
  B   Barth 1857 values for R005426 / R005437 from the enwiki comparative table (S516 D1 a)
  S   "search extracts" in the two displayed cells R033329 and P02396-01 (S516 D5 a)
  E   R033329 trailing name fragment made a sentence
  T   英国—外约旦协定 unbracketed (descriptive treaty, standards 2b; S516 §3)
Each change is logged with the old text. Cell values in S517_M1iI2_fixes.py (built by notes/scripts/s517_files/build17.py).
Run from the repo root:  python changes/S517_M1iI2.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data, _name
from validate import row_key
import S517_M1iI2_fixes as H

SES = 'S517'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'P': 'small population in 万/人 (S516 D2)', 'A': 'small area in 平方公里 (S516 D2)', 'B': 'Barth 1857 values (S516 D1)',
       'S': 'search-extracts wording (S516 D5)', 'E': 'single item', 'T': 'descriptive treaty unbracketed (S516 §3)'}
def why(cls):
    return 'M1i I2: ' + ' + '.join(WHY[c] for c in dict.fromkeys(cls.split('+'))) + ' (S517)'
d = Data('.', session=SES)
index = collections.defaultdict(list); built = set()
def lookup(path, key):
    t = _name(path)
    if t not in built:
        for r in d.t[t]:
            index[(t, '|'.join(row_key(path, r)))].append(r)
        built.add(t)
    return index[(t, key)]
stats = collections.Counter(); diff = []
for path, k, col, old, new, cls, grp in H.CELLS:
    t = _name(path)
    rs = [r for r in lookup(path, k) if r[col] == old]
    if len(rs) != 1:
        raise SystemExit(f'{path} {k} {col}: {len(rs)} rows hold {old!r}')
    rs[0][col] = new
    d._touch(t)
    d._note('set_text', k, f'{path} {col} was: {old or "∅"}. {why(cls)}', '')
    for c in dict.fromkeys(cls.split('+')):
        stats[(t, c)] += 1
    diff.append({'class': cls, 'group': grp, 'table': path, 'id': k, 'column': col, 'old': old, 'new': new})
print(f'{SES}: {len(diff)} cell changes in {len({(x["table"], x["id"]) for x in diff})} rows')
for (t, c), v in sorted(stats.items()):
    print(f'  {t:<22} {c:<4} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'group', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
