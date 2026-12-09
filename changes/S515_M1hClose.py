"""S515 - Stage M1h close: S514 close sample read cold (0 clear of 100); S514 D1-D4 answers (Xuhui: all a) and the sample's fixes.
  D3  Taninganway: phase name P01608-06 in the ruler-row form 丹宁昂威 (S514 D3 a; D1, D2 a = no change)
  C1  clear fault beside the sample: P00142-08 note_en "the Carians" -> "Carus and his sons"
  F1  S512 misfire 埃米尔国库 -> 酋长国库 corrected (埃米尔的国库)     F2  Salghurids 撒鲁尔王朝 (wiki titles and P00531 span)
  F3  R015903 slash year in full, 迪拉伊插曲     F4  P02275 "senior kingdom" 居首的王国
  F5  Tahmasp I/II one form 塔赫马斯普 (ruler rows R014869, R014877)    F6  P00314-01 ratings: 檀提杜伽, 黑天一世 (ruler rows)
  F7  Alodia 阿勒底亚 (was 阿勒瓦; English "Alodian")
Each change is logged with the old text. Cell values in S515_M1hClose_fixes.py (built by notes/scripts/s515_files/build15.py).
Run from the repo root:  python changes/S515_M1hClose.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data, _name
from validate import row_key
import S515_M1hClose_fixes as H

SES = 'S515'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'D3': 'Taninganway one form 丹宁昂威 (S514 D3)', 'C1': 'clear fault from the S515 close-sample read',
       'F1': 'S512 rule misfire corrected (S515 sample)', 'F2': 'Salghurid one form 撒鲁尔王朝 (S515 sample)',
       'F3': 'S510 D3 year form / one form (S515 sample)', 'F4': 'wording (S515 sample)',
       'F5': 'Tahmasp one form 塔赫马斯普 (S515 sample)', 'F6': 'ruler-row forms 檀提杜伽, 黑天一世 (S515 sample)',
       'F7': 'Alodia one form 阿勒底亚 (S515 sample)'}
def why(cls):
    return 'M1h close: ' + ' + '.join(WHY[c] for c in dict.fromkeys(cls.split('+'))) + ' (S515)'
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
