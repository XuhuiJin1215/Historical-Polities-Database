"""S18 — Stage 2.4 G01: English alternative names (alt_name_en) for Sinosphere rulers, converted from their Chinese
alternative names (alt_name_zh) by notes/scripts/alt_names_en.py, following English Wikipedia's patterns:
'Emperor Taizong of Tang', 'Emperor Wu of Song' (dynasty as named in Chinese), 'Duke Huan of Qi', 'Hongwu Emperor' (Ming and Qing era names), 'Taejo of Joseon' (Korean
readings, Revised Romanization), 'Prince of Kuaiji' (demoted emperors). Rows whose Chinese alternative is a personal
name or a bare title are skipped. Reviewed list: notes/review/G01-alt-names-en.csv (a row marked 'no' in its
decision column is not applied).

Run from the repo root:  python changes/S18_G01_alt_names_en.py   then  python scripts/validate.py
"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S18')

# Chinese era-name form (Xuhui, S18): 明成祖-永乐 -> 明成祖（永乐）; Nurhaci and Hong Taiji's temple names were conferred under the Qing
FIX = {'金太祖': '清太祖', '金太宗': '清太宗'}
import re
for r in list(d.t['rulers']):
    m = re.fullmatch(r'([\u4e00-\u9fff]+[宗祖帝])-([\u4e00-\u9fff]{2})', r['alt_name_zh'])   # Ming, Qing, Korean Empire, Nguyễn
    if m:
        temple, era = m.groups()
        d.rename_ruler(r['ruler_id'], alt_name_zh=f'{FIX.get(temple, temple)}（{era}）',
                       reason='temple name（era name） form (standards v1.8, schema v1.4)')
review = os.path.join('..', 'notes', 'review', 'G01-alt-names-en.csv')
n = 0
for r in csv.DictReader(open(review, encoding='utf-8-sig')):
    en = r['alt_name_en_proposed'].strip()
    if not en or r['decision'].strip().lower() == 'no':
        continue
    d.rename_ruler(r['ruler_id'], alt_name_en=en,
                   reason=f'English form of {r["alt_name_zh"]} ({r["rule"]}; English Wikipedia naming pattern)')
    n += 1
print(n, 'alternative names set')
d.save()
