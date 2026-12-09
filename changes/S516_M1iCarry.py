"""S516 - Stage M1i I1: carry lists from the M1h close (S515 D1-D4 all a, Xuhui).
  TF  treaty one forms (established Chinese forms: 卡尔洛维茨条约, 比利牛斯条约, 尼斯塔德条约, 吕内维尔和约, 库楚克开纳吉和约,
      托尔德西利亚斯条约, 坎波福米奥条约, 布列斯特-立陶夫斯克和约, 帕萨罗维茨条约, 奈梅亨条约, 明斯特和约, 罗卡—朗西曼条约; dash forms)
  T   named treaties in 《》 in Chinese text (S513 D8; whitelist notes/scripts/s516_files/treaties.txt; not in event names, standards 2b;
      descriptive A—B treaties between polities left plain)
  Y   CE short slash years in full (S515 D2: 1287/88 -> 1287/1288; descending BCE archon pairs kept)
  W   measures: "search extracts" wording reworded in both languages (S515 D3)
  E   single items: R014382, R015162, R007896, R006528, R005005 (S514 §2), R028452 (S515 §3)
Each change is logged with the old text. Cell values in S516_M1iCarry_fixes.py (built by notes/scripts/s516_files/build16.py).
Run from the repo root:  python changes/S516_M1iCarry.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data, _name
from validate import row_key
import S516_M1iCarry_fixes as H

SES = 'S516'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'TF': 'treaty one form (S513 D8)', 'T': 'named treaty in 《》 (S513 D8)', 'Y': 'slash year in full (S515 D2)',
       'W': 'search-extracts wording (S515 D3)', 'E': 'single carried item (S514/S515)'}
def why(cls):
    return 'M1i I1: ' + ' + '.join(WHY[c] for c in dict.fromkeys(cls.split('+'))) + ' (S516)'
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
