"""S120a — after Xuhui's fetch of the S120 requests (2026-11-11): two place requests came back 'not_found'. On English Wikipedia "Kuqa" redirects
to the ancient kingdom (Kucha), and "Shaxian District" is a redirect that fetch_wikidata.py does not follow. Both are requested again under their
article titles: place.kuqa -> "Kuqa, Xinjiang" (Q1023116, the modern city, as place.kucha), place.shaxian -> "~Shaxian, Sanming" (coordinates only).
The old rows are marked 'superseded'. No data in repo/data changes.
Run from the repo root:  python changes/S120a_wikidata_fix.py   then Xuhui runs  py scripts/fetch_wikidata.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
d = Data('.', session='S120a')
d.request_wikidata('places', 'place.kuqa', 'Kuqa, Xinjiang')
d.request_wikidata('places', 'place.shaxian', '~Shaxian, Sanming')
d.save()
print('S120a: 2 place requests filed again')
