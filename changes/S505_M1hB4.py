"""S505 - Stage M1h-B4 (h3 close), hit lists on the seven h3 tables (S504 D1-D9 all a; Xuhui, 2026-12-08).
  ZT   政体 -> 政权 where the word means polity (the government-type sense stays: 阶段依政体划分, 民主政体, 政体改为 ...; D3 a)
  JZ   此记载仅据 -> 本记录仅据 (spans, S503 D3)
  DEC  16世纪70年代 -> 1570年代 (D4 a)
  INV  属授封/属授职/（授封）/（授职） -> 属册封/（册封） (D5 a)
  EMI  埃米尔国 -> 酋长国 (D6 a; A0371 keeps 埃米尔国, three types in one list)
  ONE  one forms (D7): 《伊朗百科全书》, 《大英百科全书》, 白益, 安格斯图拉, 无户口数据, 英文维基“X”
  KG   国王运动 for the Kingitanga reading (S497, S499 lists)    AL  阿莱格雷蒂 (S503)
  HY   stored hyphen names written with - (D7)                    FLG WorldStatesmen date ranges with an em dash (V53)
  OPT  option codes "(b: ...)" and "under b" -> "on another reading" / 依另说 (S497 D5, D7)
  SC   single cells from m1h-lists.md (S491, S496-S499, S503) and the V53 form fixes (D2 a)
  HF   hand fixes after a rule (政体 kept or doubled)
Each change is logged with the old text. Cell values in S505_M1hB4_fixes.py (built by notes/scripts/s505_files/build.py).
Run from the repo root:  python changes/S505_M1hB4.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S505_M1hB4_fixes as H

SES = 'S505'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
KEYC = {'spans': ('polity_id', 'span_no'), 'polity_attributes': ('polity_id', 'attribute', 'value_id', 'role', 'start'),
        'relations': ('from_id', 'to_id', 'type', 'start'), 'measures': ('scope_id',), 'exclusions': ('exclusion_id',),
        'flags': ('polity_id', 'start'), 'administrations': ('admin_id',)}
WHY = {'ZT': '政体 -> 政权 (polity sense; S504 D3 a)', 'JZ': '此记载 -> 本记录 (S503 D3)', 'DEC': 'decade form 1570年代 (S504 D4 a)',
       'INV': 'investiture 册封 (S504 D5 a)', 'EMI': '埃米尔国 -> 酋长国 (S504 D6 a)', 'ONE': 'one form (S504 D7 a)',
       'KG': '国王运动 one form (S497)', 'AL': '阿莱格雷蒂 (S503)', 'HY': 'stored hyphen name (S504 D7 a)', 'FLG': 'date range form (V53)',
       'OPT': 'option code -> on another reading (S497 D5)', 'SC': 'single cell from m1h-lists / V53 form (S504 D2, D7)', 'HF': 'hand fix after the rule'}
def why(cls):
    return 'M1h-B4: ' + ' + '.join(WHY[c] for c in cls.split('+')) + ' (S505)'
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
    print(f'  {t:<18} {c:<4} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
