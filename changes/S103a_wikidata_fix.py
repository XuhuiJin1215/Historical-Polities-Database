"""S103a — after Xuhui's fetch_wikidata.py run for S103 (18 stored, 5 to check). APPLIED 2026-11-10.

- Gojoseon (P01446) not found: enwiki has renamed the article "Old Chosŏn" (McCune–Reischauer, as Parhae, Paekche and Kaya); `enwiki`
  set to that title; the stored name stays Gojoseon (Revised Romanisation, S92b), with Old Chosŏn already an alternative name (S103).
- eth.wa, place.liangzhu, place.dian not found: re-requested through their zhwiki titles, with a modern place as fallback.
- place.dongou, place.buyeo (approx: points of Wenzhou and Jilin City): notes say so, as in S96a.
- place.xiangping (conflict): its coordinates were already set; nothing to change.
Xuhui re-runs fetch_wikidata.py for the remaining requests.

Run from the repo root:  python changes/S103a_wikidata_fix.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S103')
d.set_polity('P01446', enwiki='Old Chosŏn', source='enwiki')
for tab, tid, req in [('ethnic_groups', 'eth.wa', 'zh:倭人 || Wa (Japan)'),
                      ('places', 'place.liangzhu', 'zh:良渚古城遗址 || ~Yuhang District'),
                      ('places', 'place.dian', 'zh:石寨山古墓群 || ~Kunming')]:
    d.request_wikidata(tab, tid, req)
APPROX = 'point of a modern place (fetch status approx)'
for pid_, en, zh in [
        ('place.dongou', "The capital that gave the kingdom its common name; the point is that of modern Wenzhou (approximate).", '国以都名；坐标取今温州（近似）。'),
        ('place.buyeo', 'The early royal seat near Jilin City (Dongtuanshan and Longtanshan); location disputed; the point is that of Jilin City (approximate).',
         '早期王城，在今吉林市附近（东团山、龙潭山）；地望有争议；坐标取今吉林市（近似）。')]:
    d.set_term('places', pid_, note_en=en, note_zh=zh, source='enwiki', reason=APPROX)
d.save()
