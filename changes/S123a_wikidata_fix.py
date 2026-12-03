"""S123a — after Xuhui's fetch of the S123 requests (2026-11-11): one place request came back 'not_found'. On English Wikipedia "Kakegawa" is a
redirect to "Kakegawa, Shizuoka" (Q823988), which fetch_wikidata.py does not follow. place.kakegawa is requested again under the article title
(the modern city, as for the other castle towns). The old row is marked 'superseded'. The four clan QIDs stored on the S123 polities (Later Hōjō
Q431928, Imagawa Q1764434, Takeda Q1210114, Echigo (Nagao–Uesugi) Q1150058 "Uesugi clan") were checked and kept. No data in repo/data changes.
Run from the repo root:  python changes/S123a_wikidata_fix.py   then Xuhui runs  py scripts/fetch_wikidata.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
d = Data('.', session='S123a')
d.request_wikidata('places', 'place.kakegawa', 'Kakegawa, Shizuoka')
d.save()
print('S123a: 1 place request filed again')
