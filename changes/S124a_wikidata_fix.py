"""S124a — after Xuhui's fetch of the S124 requests (2026-11-11): two place requests came back 'not_found'. On English Wikipedia
"Yamaguchi, Yamaguchi" is a redirect to "Yamaguchi (city)" (Q207876) and "Akitakata, Hiroshima" a redirect to "Akitakata" (Q419392), which
fetch_wikidata.py does not follow. place.yamaguchi is requested again under the article title; place.yoshida_koriyama (Kōriyama Castle at Yoshida,
the point that of the modern city) again as an approximate request under "~Akitakata". The old rows are marked 'superseded'. The four clan QIDs
stored on the S124 polities (Ōuchi Q1348909, Amago Q2575609, Mōri Q914637, Ōtomo Q1096662) come from the clan articles and are kept, as in S123a;
"~Yasugi, Shimane" (approx) and "Ōita (city)" (Q199609) are in order. No data in repo/data changes.
Run from the repo root:  python changes/S124a_wikidata_fix.py   then Xuhui runs  py scripts/fetch_wikidata.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
d = Data('.', session='S124a')
d.request_wikidata('places', 'place.yamaguchi', 'Yamaguchi (city)')
d.request_wikidata('places', 'place.yoshida_koriyama', '~Akitakata')
d.save()
print('S124a: 2 place requests filed again')
