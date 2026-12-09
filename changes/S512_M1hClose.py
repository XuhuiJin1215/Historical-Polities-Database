"""S512 - Stage M1h close C2, the apply: S511 decisions D1-D12 (all a; Xuhui, 2026-12-08) and the S510 hit lists (S510 D2, D3 a).
  D1  persons, one form (inventory ONE/CELL rows, not WEB)    D2  places, peoples, terms         D3  polity names (Ghaznavids 伽色尼,
  Gandhara 犍陀罗, Kosala 拘萨罗, Parthia 安息 for the state, Salghurids 撒鲁尔, Lamuri 南浡里, Saba 示巴)   D4  popes (notes take the row form)
  D5  Ferdinand III/IV by realm    D6  Hungarian names family first    D7  Ethiopian titles with ·, compound adjectives and titles with -
  D8  same-person variants (row form into the notes)    D9  的 in names (polities, exclusions, alternative names)
  D12 maintenance clauses, 为…所, single-cell checks    S510D2 第一个任期/第二个任期    S510D3 treaties in 《》 (rulers), full second years,
  转引自条目, 为临时总统/总督, 中文维基“X”, party names with -, 《》 -> “” for an article title, singles.
Each change is logged with the old text. Cell values in S512_M1hClose_fixes.py (built by notes/scripts/s512_files/build.py).
Run from the repo root:  python changes/S512_M1hClose.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data, _name
from validate import row_key
import S512_M1hClose_fixes as H

SES = 'S512'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'D1': 'persons, one form (S511 D1 a)', 'D2': 'places, peoples and terms, one form (S511 D2 a)', 'D3': 'polity name (S511 D3 a)',
       'D3.1': 'Ghaznavids 伽色尼 (S511 D3.1 a)', 'D3.4': 'Parthia: the state 安息 (S511 D3.4 a)', 'D3.7': 'Saba 示巴 (S511 D3.7 a)',
       'D4': 'popes: the row form (S511 D4 a)', 'D5': 'Ferdinand by realm (S511 D5 a)', 'D6': 'Hungarian name order (S511 D6 a)',
       'D7': 'titles with ·, compounds with - (S511 D7 a)', 'D8': 'same-person variant, the row form (S511 D8 a)', 'D9': '的 in names (S511 D9 a)',
       'D12': 'S511 D12 a hit item', 'S510D2': 'first/second term (S510 D2 a)', 'S510D3': 'S510 form point (S510 D3 a)'}
def why(cls):
    return 'M1h close: ' + ' + '.join(WHY[c] for c in dict.fromkeys(cls.split('+'))) + ' (S512)'
d = Data('.', session=SES)
index = collections.defaultdict(list)
for path in d.t:
    pass
def rows_for(path, key):
    t = _name(path)
    if (t, key) not in index:
        for r in d.t[t]:
            index[(t, '|'.join(row_key(path, r)))].append(r)
        index[(t, key)]  # touch
    return index[(t, key)]
# build the index once per table
built = set()
def lookup(path, key):
    t = _name(path)
    if t not in built:
        for r in d.t[t]:
            index[(t, '|'.join(row_key(path, r)))].append(r)
        built.add(t)
    return index[(t, key)]
stats = collections.Counter(); diff = []
for path, k, col, old, new, cls, keys in H.CELLS:
    t = _name(path)
    rs = [r for r in lookup(path, k) if r[col] == old]
    if len(rs) != 1:
        if len(rs) > 1 and all(r is rs[0] for r in rs):
            pass
        else:
            raise SystemExit(f'{path} {k} {col}: {len(rs)} rows hold {old!r}')
    r = rs[0]
    r[col] = new
    d._touch(t)
    d._note('set_text', k, f'{path} {col} was: {old or "∅"}. {why(cls)}', '')
    for c in dict.fromkeys(cls.split('+')):
        stats[(t, c)] += 1
    diff.append({'class': cls, 'group': keys, 'table': path, 'id': k, 'column': col, 'old': old, 'new': new})
# D9: the old labels of four polities renamed to name | qualifier go to polity_names (historiographic)
for pid, en, zh in H.OLD_LABELS:
    d.add_name(pid, 'historiographic', en, zh, source='enwiki', note_en='The earlier label of this record', note_zh='本记录此前的名称')
    stats[('polity_names', 'D9 add')] += 1
print(f'{SES}: {len(diff)} cell changes in {len({(x["table"], x["id"]) for x in diff})} rows; {len(H.OLD_LABELS)} name rows added')
for (t, c), v in sorted(stats.items()):
    print(f'  {t:<22} {c:<7} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'group', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
