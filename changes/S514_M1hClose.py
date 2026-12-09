"""S514 - Stage M1h close C4: S513 D1-D8 applied as decided (Xuhui: all a).
  D1  every monarch named Ferdinand 斐迪南 (S512's Castile 费尔南多 reverted); modern Fernandos, Fernando Póo, San Fernando, Marcos untouched
  D2  Jayanagara 贾亚那伽拉, Rajarata 拉贾拉塔, Kuntala (Deccan) 昆塔拉, Kyang 基扬 (not 景栋), Pulau Guntung 贡东 (not 关丹),
      Pindale 彬德莱, Sanay 色内, Mahadhammaraza Dipadi 摩诃达马亚扎迪勃底
  D3  Binnya Ran I 频耶兰一世             D4  S509 ZH-only source facts added to the English (and three Chinese gaps)
  D5  Shilluk old-list years in both languages (R014712-R014726)
  D6  cross-polity variants kept (no change)   D7  Kövér rechecked: 克韦尔·拉斯洛 (Xinhua 2024, zhwiki)   D8  wider treaty list at M1i (no change)
Each change is logged with the old text. Cell values in S514_M1hClose_fixes.py (built by notes/scripts/s514_files/build14.py).
Run from the repo root:  python changes/S514_M1hClose.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data, _name
from validate import row_key
import S514_M1hClose_fixes as H

SES = 'S514'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'D1': 'one form 斐迪南 for monarchs named Ferdinand (S513 D1)', 'D2': 'name form settled (S513 D2)', 'D3': 'Binnya Ran I 频耶兰一世 (S513 D3)',
       'D4': 'S509 ZH-only fact added to the English (S513 D4)', 'D5': 'Shilluk old-list years in both languages (S513 D5)', 'D7': 'Kövér in the Xinhua form (S513 D7)'}
def why(cls):
    return 'M1h close: ' + ' + '.join(WHY[c] for c in dict.fromkeys(cls.split('+'))) + ' (S514)'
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
