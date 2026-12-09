"""S518 - Stage M1i I3: S517 decisions (Xuhui: D1-D8 all a).
  U   Chinese unit forms in notes written as the site writes them (S517 D2 a): 约1.2百万 -> 约120万, 120百万 -> 1.2亿,
      93.3千平方公里 -> 9.33万平方公里, under 10,000 km² in full (3.9千平方公里 -> 3,900平方公里); measures, crosswalk,
      exclusions and spans notes
  N   English population figures under one million in full in measures notes (S517 D3 a): about 0.003 million -> about 3,000
  R   ruler role rival_claimant: 对立君主 -> 争位者 (S517 D1 a; fits a throne and an office)
  L   Benedictow's dispute named in the Milan, Bohemia and Poland Social welfare lines, grades kept C (S517 D4 a)
  W   label-screen wording: three Culture S lines name their reach, two B lines drop "regional"; grades unchanged (S517 D8 a)
Each change is logged with the old text. Cell values in S518_M1iI3_fixes.py (built by notes/scripts/s518_files/build18.py).
Run from the repo root:  python changes/S518_M1iI3.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data, _name
from validate import row_key
import S518_M1iI3_fixes as H

SES = 'S518'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'U': 'Chinese unit forms as on the site (S517 D2)', 'N': 'English figures under a million in full (S517 D3)',
       'R': 'rival claimant 争位者 (S517 D1)', 'L': "Benedictow's dispute named, grade kept (S517 D4)",
       'W': 'label-screen wording, grade unchanged (S517 D8)'}
def why(cls):
    return 'M1i I3: ' + ' + '.join(WHY[c] for c in dict.fromkeys(cls.split('+'))) + ' (S518)'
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
