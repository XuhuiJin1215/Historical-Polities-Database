"""S22 — Stage 2.5 G02: English alternative names (alt_name_en) for Vietnamese rulers.

The Chinese alternative names (alt_name_zh: temple, posthumous, era names and titles) are rendered in their
Sino-Vietnamese reading with Vietnamese diacritics, in the form English Wikipedia uses: 'Lý Thái Tổ' (dynasty first,
no "of"), 'Đinh Tiên Hoàng', 'Tiền Ngô Vương'; era names as 'Emperor Gia Long'. This parallels the Korean rule of S18
(own-language reading, not Chinese pinyin). Reviewed list: notes/review/G02-alt-names-en.csv (a row marked 'no' in its
decision column is not applied).

Run from the repo root:  python changes/S22_G02_alt_names_vi.py   then  python scripts/validate.py
"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S22')
review = os.path.join('..', 'notes', 'review', 'G02-alt-names-en.csv')
n = 0
for r in csv.DictReader(open(review, encoding='utf-8-sig')):
    en = r['alt_name_en_proposed'].strip()
    if not en or r['decision'].strip().lower() == 'no':
        continue
    d.rename_ruler(r['ruler_id'], alt_name_en=en,
                   reason=f'Sino-Vietnamese reading of {r["alt_name_zh"]} ({r["rule"]}; English Wikipedia naming pattern)')
    n += 1
print(n, 'alternative names set')
d.save()
