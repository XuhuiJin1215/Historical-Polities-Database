"""S513 - Stage M1h close C3: the web checks (S511 WEB groups, post-June-2026 lists, S512 carried items) and the English pass.
  W   name forms settled on the web: Takkolam 塔科拉姆, Kertanagara 克塔纳伽拉, Akhenaten 阿肯那顿, Toungoo kings 阿那毕隆 / 他隆 / 明耶觉廷,
      Binnya Ran II 频耶兰二世, Mokrani 莫克拉尼, Seiyun 赛文, Tamiang 塔米昂 (Tamiang cells only), Gregory the Patrician 显贵格列高利
  HU  Hungarian names in the MFA / Xinhua form: 毛焦尔·彼得, 舒尤克·道马什, 欧尔班·维克多
  IR  Iran 2026: the US blockade lifted under the interim deal of 18 June 2026
  TR  h3: the S510 treaty list in 《》 in note cells outside rulers (names and 华沙条约组织 left alone)
  E1  measures: stray quote after a Cliopatria year range     E2  measures: enwiki "Demographics" -> "Demographics of <country>"
  E3  spans: "is X" -> "is recorded separately as the X"       E4  spans: the foreign-records rule named (standards v1.42)
  E5  spans: "(noted)" -> "noted, not used for the span"       E6  rulers: leading enwiki titles move to the source note (S508 rule)
  E7  rulers: single cells (repeated clause, truncated dates)
Each change is logged with the old text. Cell values in S513_M1hClose_fixes.py (built by notes/scripts/s513_files/build13.py).
Run from the repo root:  python changes/S513_M1hClose.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data, _name
from validate import row_key
import S513_M1hClose_fixes as H

SES = 'S513'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'W': 'name form checked on the web', 'HU': 'Hungarian name in the MFA/Xinhua form', 'IR': 'post-June-2026 check (blockade lifted 18 June 2026)',
       'TR': 'treaty title in 《》 (S510 D3, h3)', 'E1': 'stray quote', 'E2': 'enwiki title in full', 'E3': 'English wording (recorded separately)',
       'E4': 'the foreign-records rule named', 'E5': 'English wording (noted)', 'E6': 'article title to the source note (S508 rule)', 'E7': 'English pass single cell'}
def why(cls):
    return 'M1h close: ' + ' + '.join(WHY[c] for c in dict.fromkeys(cls.split('+'))) + ' (S513)'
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
