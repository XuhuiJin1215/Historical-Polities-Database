"""S112a — after Xuhui's fetch_wikidata.py run for S112 (3 stored, 1 to check). APPLIED 2026-11-10.

- place.rongzhou: the requested title "Rong County" is a disambiguation page (Rong County in Guangxi and in Sichuan). Re-requested through the
  article title "Rong County, Guangxi" (Q1341965, checked on enwiki 2026-11-10).
- Langzhou (Changde, Q416544), Fuzhou (Jiangxi) (Q363391, the Jiangxi city, as intended) and Gaozhou (Q1209135) were stored correctly.
Xuhui re-runs fetch_wikidata.py for the one place request.

Run from the repo root:  python changes/S112a_wikidata_fix.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S112')
d.request_wikidata('places', 'place.rongzhou', 'Rong County, Guangxi')
d.save()
