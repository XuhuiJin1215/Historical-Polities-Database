"""S105a — after Xuhui's fetch_wikidata.py run for S105 (11 stored, 1 to check). APPLIED 2026-11-10.

- place.lingzhi: "Qian'an" is a disambiguation page on enwiki; re-requested as "~Qian'an, Hebei" (Q1016726; enwiki point 39.999, 118.701).
- Checked against the enwiki coordinates: the approximate points for Chifeng (42.255, 118.8825), Tanchang County (34.0423, 104.3962) and
  Jiuzhaigou County (33.2524, 104.2413) lie within about 1 km of the county seats given in enwiki; their notes already say "approximate".
  P01463's QID Q1195649 is the item of the enwiki article "Duan tribe".
Xuhui re-runs fetch_wikidata.py for the Lingzhi request.

Run from the repo root:  python changes/S105a_wikidata_fix.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S105')
d.request_wikidata('places', 'place.lingzhi', "~Qian'an, Hebei")
d.save()
