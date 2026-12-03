"""S114a — after Xuhui's fetch_wikidata.py run for S114 (7 stored, 3 to check). APPLIED 2026-11-10.

- place.qishui: the requested title "Xishui County" redirects to the disambiguation page "Xishui" (there is also a Xishui County in Guizhou);
  fetch_wikidata.py does not follow redirects. Re-requested through the article title "Xishui County, Hubei" (Q44026, county in Huanggang, Hubei;
  checked on enwiki and Wikidata 2026-11-10).
- place.hanyang: "Hanyang District" redirects to "Hanyang, Wuhan"; re-requested through that title (Q1205133, Hanyang District, Wuhan).
- place.amnok: the "not_found" line was the superseded S113 request row ("Linjiang, Jilin") reported again; the place keeps Q594843 from the
  S113a re-request. No change.
- Stored correctly: Chen Han (P01525, Q6669561), Wu (P01527, "Zhang Shicheng's state" -> Q12031755, labelled 大周 (張士誠) "Kingdom of Dazhou"),
  Ming Xia (P01528, Q3503437), Jiujiang (Q216077), Bozhou (Q360769, the Anhui city), Gaoyou (Q1253949), Suzhou (Q42622, the Jiangsu city).
Xuhui re-runs fetch_wikidata.py for the two place requests.

Run from the repo root:  python changes/S114a_wikidata_fix.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S114')
d.request_wikidata('places', 'place.qishui', 'Xishui County, Hubei')
d.request_wikidata('places', 'place.hanyang', 'Hanyang, Wuhan')
d.save()
