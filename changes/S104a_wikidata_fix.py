"""S104a — after Xuhui's fetch_wikidata.py run for S104 (7 stored, 1 to check). APPLIED 2026-11-10.

- eth.huaiyi: "Huaiyi" is a disambiguation page on enwiki and "Huaiyi people" redirects to Dongyi; re-requested through the zhwiki title
  淮夷 (Q11152653 there), with Dongyi as fallback.
- place.shu_lujiang (approx): the point stored from "Lujiang County" (31.8808, 117.2591) is that of Hefei, about 70 km north; corrected to
  the county seat as given in enwiki (31.2556, 117.2878).
- place.shu_lujiang, place.liqiu, place.ju_beihai, place.ji_tianshui (approx): the notes now say the point is that of the modern town,
  as in S96a and S103a.
Xuhui re-runs fetch_wikidata.py for the Huaiyi request.

Run from the repo root:  python changes/S104a_wikidata_fix.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S104')
d.request_wikidata('ethnic_groups', 'eth.huaiyi', 'zh:淮夷 || Dongyi')
APPROX = 'point of a modern place (fetch status approx)'
d.set_term('places', 'place.shu_lujiang', lat='31.2556', lon='117.2878', source='enwiki',
           note_en='Seat of the Lujiang commandery in the Han; the old city lay near modern Lujiang; the point is that of the Lujiang county seat (approximate).',
           note_zh='汉庐江郡治；故城在今庐江县附近；坐标取今庐江县城（近似）。',
           reason=APPROX + '; the fetched point (31.8808, 117.2591) was that of Hefei')
for pid_, en, zh in [
        ('place.liqiu', 'A township of Ruo county in the Nan commandery, north-west of modern Yicheng; the point is that of Yicheng (approximate).', '南郡邔县黎丘乡，在今宜城西北；坐标取今宜城（近似）。'),
        ('place.ju_beihai', 'County seat in the Beihai commandery, south of modern Shouguang; the point is that of Shouguang (approximate).', '北海郡剧县，在今寿光南；坐标取今寿光（近似）。'),
        ('place.ji_tianshui', 'Ji county of the Tianshui commandery, east of modern Gangu; the point is that of Gangu (approximate).', '天水郡冀县，在今甘谷东；坐标取今甘谷（近似）。')]:
    d.set_term('places', pid_, note_en=en, note_zh=zh, source='enwiki', reason=APPROX)
d.save()
