"""S125a — after Xuhui's fetch of the S125 requests (2026-11-11): five place requests came back 'not_found' because fetch_wikidata.py does
not follow English Wikipedia redirects. The article titles are "Takatsuki" (Q335423), "Shijōnawate" (Q742160), "Yonezawa, Yamagata" (Q734378),
"Kimitsu" (Q637928) and "Minamibōsō" (Q873521); the four castles are requested again as approximate points under those titles, Yonezawa as the
place itself. The old rows are marked 'superseded' by request_wikidata.

The Kaga ikki (P01579) received Q947533 from "Ikkō-ikki". That item is the whole movement of Jōdo Shinshū leagues (Kaga, Nagashima, Mikawa,
Echizen, Ishiyama), not the Kaga domain; unlike the clan items kept in S123a and S124a it describes a different subject, not a longer-lived form
of the same one. Its wikidata and enwiki are cleared (as the person QIDs in S107a), so the fetch does not store it again. enwiki has no article on
the Kaga domain itself ("Kaga Rebellion", Q10950916, is the 1488 rising).
The other fetched values are in order: the clan QIDs of Miyoshi Q2975329, Date Q1151061, Satomi Q2975367; Jōdo Shinshū Q912221; Kanazawa Q191130
and Aizuwakamatsu Q237699 (the modern cities, as Ōita in S124); five approximate points.
Run from the repo root:  python changes/S125a_wikidata_fix.py   then Xuhui runs  py scripts/fetch_wikidata.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
d = Data('.', session='S125a')
for pid, title in (('place.akutagawa', '~Takatsuki'), ('place.iimori', '~Shijōnawate'), ('place.yonezawa', 'Yonezawa, Yamagata'),
                   ('place.kururi', '~Kimitsu'), ('place.okamoto_awa', '~Minamibōsō')):
    d.request_wikidata('places', pid, title)
d.set_polity('P01579', source='enwiki;jawiki', enwiki='', wikidata='')
d.save()
print('S125a: 5 place requests filed again; P01579 wikidata and enwiki cleared')
