"""S507 - Stage M1h-B5.1: S506 fix list, rulers rule pass, ruler damage repairs, compound-name hyphens (S506 D1-D8 all a; Xuhui, 2026-12-08).
  FXF1 Crown of Castile named as 卡斯蒂利亚联合王国 (20 administrations; S506 #48)      FXF2 glued / other-language wiki titles in “” (S506 #76)
  FXF3 label 约一年无实际领土 (spans, administrations)                                FXF4 / F4H  依另说，则作为…年的政权收录 (exclusions; 2 + 5 by hand)
  FXF5 列入外部统治下的领地 for 列入（管辖区） (spans)                               FXS  single cells from the S506 read
  ZT DEC INV EMI ONE FLG F2   the S505 h3 one forms on rulers note_zh / source_note_zh (S506 D5 a; 政体 kept in five type-sense cells)
  DM   ruler notes damaged by S450 (empty "X: ;" citations) and S445/S447 (lost quotes, lost polity names), restored from the log
  HY   compound names of one person, house, place or polity written with - (S506 D6 a; list in notes/scripts/s507_files/hylist.py)
Each change is logged with the old text. Cell values in S507_M1hB5_fixes.py (built by notes/scripts/s507_files/build.py).
Run from the repo root:  python changes/S507_M1hB5.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S507_M1hB5_fixes as H

SES = 'S507'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
KEYC = {'spans': ('polity_id', 'span_no'), 'polity_attributes': ('polity_id', 'attribute', 'value_id', 'role', 'start'),
        'relations': ('from_id', 'to_id', 'type', 'start'), 'measures': ('scope_id',), 'exclusions': ('exclusion_id',),
        'flags': ('polity_id', 'start'), 'administrations': ('admin_id',), 'rulers': ('ruler_id',)}
WHY = {'FXF1': 'Crown of Castile as 卡斯蒂利亚联合王国 (S506 #48, D2 a)', 'FXF2': 'wiki titles in “” (S506 #76, D2 a)',
       'FXF3': 'label 约一年无实际领土 (S506 D2 a)', 'FXF4': '依另说 form for "would be added" (S506 D2 a)', 'F4H': '依另说 form for "would be added", by hand (S506 D2 a)',
       'FXF5': '列入外部统治下的领地 (S506 D2 a)', 'FXS': 'single cell from the S506 read (D2 a)',
       'ZT': '政体 -> 政权 (polity sense; S506 D5 a)', 'DEC': 'decade form 1570年代 (S506 D5 a)', 'INV': 'investiture 册封 (S506 D5 a)',
       'EMI': '埃米尔国 -> 酋长国 (S506 D5 a)', 'ONE': 'one form (S506 D5 a)', 'FLG': 'date range form (S506 D5 a)', 'F2': 'glued wiki titles in “” (S506 D5 a)',
       'DM': 'damage repair, text restored from the log (S450 empty citations; S445/S447 losses; S506 D5 a)',
       'HY': 'compound name with - (S506 D6 a)'}
def why(cls):
    return 'M1h-B5: ' + ' + '.join(WHY[c] for c in cls.split('+')) + ' (S507)'
d = Data('.', session=SES)
index = {}
for t in KEYC:
    index[t] = {'|'.join(r[c] for c in KEYC[t]): r for r in d.t[t]}
    assert len(index[t]) == len(d.t[t]), t
stats = collections.Counter(); diff = []
for t, k, col, old, new, cls in H.CELLS:
    r = index[t].get(k)
    if r is None:
        raise SystemExit(f'{t} {k}: no such row')
    if r[col] != old:
        raise SystemExit(f'{t} {k} {col}: is {r[col]!r}, expected {old!r}')
    r[col] = new
    d._touch(t)
    d._note('set_text', k, f'data/{t}.csv {col} was: {old or "∅"}. {why(cls)}', '')
    for c in cls.split('+'):
        stats[(t, c)] += 1
    diff.append({'class': cls, 'table': f'data/{t}.csv', 'id': k, 'column': col, 'old': old, 'new': new})
print(f'{SES}: {len(diff)} changes in {len({(x["table"], x["id"]) for x in diff})} rows')
for (t, c), v in sorted(stats.items()):
    print(f'  {t:<18} {c:<5} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
