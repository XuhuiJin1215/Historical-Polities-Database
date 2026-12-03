"""S113a — after Xuhui's fetch_wikidata.py run for S113 (3 stored, 1 to check). APPLIED 2026-11-10.

- place.amnok: the requested title "Linjiang, Jilin" is a redirect, which fetch_wikidata.py does not follow. Re-requested through the article
  title "Linjiang" (the county-level city in Baishan, Jilin; Q594843, not a disambiguation page; checked on enwiki 2026-11-10).
- Jeongan (P01518, "Chŏngan" -> Q707128, labelled 定安国 "Jeong-an kingdom"), Xingliao (P01521, Q904766) and Jindo County (Q50325) were stored
  correctly.
Xuhui re-runs fetch_wikidata.py for the one place request.

Run from the repo root:  python changes/S113a_wikidata_fix.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S113')
d.request_wikidata('places', 'place.amnok', 'Linjiang')
d.save()
