"""S107a — after Xuhui's fetch_wikidata.py run for S107 (22 stored, 3 to check). APPLIED 2026-11-10.

- Polity QIDs: all 13 enwiki titles set in S107 are biographies of the founders (Xue Ju, Liang Shidu, Dou Jiande, Wang Shichong,
  Lin Shihong, Li Zitong, Gao Kaidao, Xiao Xian, Liu Wuzhou, Shen Faxing, Liu Heita, Guo Zihe, Xu Yuanlang), so the fetch stored
  person items (e.g. Q1133757 "Chinese rebel leader"). Wikidata has no item for any of these states (searched 2026-11-10: wbsearchentities
  in English and Chinese; no zhwiki articles such as 夏 (窦建德) exist). As for Yanqi in S106a, the QID and the enwiki title are cleared
  (otherwise fetch_wikidata.py would store the person again). The biographies remain cited as enwiki in the span notes and sources.
  The Cliopatria crosswalk of Yan (Gao Kaidao) keeps Cliopatria's own wikidata value (Q712564), as recorded there.
- Places not found: the requested titles are redirects, which the fetch does not follow. Re-requested through the article titles:
  place.mingzhou "~Yongnian, Handan" (Q1332278), place.yuyang_sui "~Jizhou, Tianjin" (Q1205847), place.yanzhou_lu "~Yanzhou, Jining" (Q246791).
- place.jincheng_lanzhou already existed (S94); S107 reused it, so S107 added 12 places, not 13 (report corrected).
Xuhui re-runs fetch_wikidata.py for the three place requests.

Run from the repo root:  python changes/S107a_wikidata_fix.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S107')
for pid in ('P01480', 'P01481', 'P01482', 'P01483', 'P01484', 'P01485', 'P01486', 'P01487', 'P01488', 'P01490', 'P01491', 'P01492', 'P01493'):
    d.set_polity(pid, wikidata='', enwiki='', source='enwiki')
d.request_wikidata('places', 'place.mingzhou', '~Yongnian, Handan')
d.request_wikidata('places', 'place.yuyang_sui', '~Jizhou, Tianjin')
d.request_wikidata('places', 'place.yanzhou_lu', '~Yanzhou, Jining')
d.save()
