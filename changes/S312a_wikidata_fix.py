"""S312a: corrections after Xuhui's fetch_wikidata.py run for S312 (2026-11-29).
1. Okrika (P02301), Creek Town (P02304) and Hadejia under Buhari (P02306) had `enwiki` set to articles about something else (the town of
   Okrika, "Timeline of Old Calabar history", the town of Hadejia), so the script stored those items' QIDs. These polities have no article of
   their own: `enwiki` and `wikidata` are cleared (as for the other 392 polities without an article).
2. place.elem_kalabari ('~Degema' is a disambiguation) and place.creek_town ('~Creek Town, Odukpani' does not exist): new coordinate-only
   requests '~Degema, Nigeria' and '~Odukpani' (titles checked: articles, no redirect).
Run from the repo root:  python changes/S312a_wikidata_fix.py   then  python scripts/fetch_wikidata.py   and  python scripts/validate.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
d = Data('.', session='S312a')
for pid in ('P02301', 'P02304', 'P02306'):
    d.set_polity(pid, source='enwiki', enwiki='', wikidata='')
d.request_wikidata('places', 'place.elem_kalabari', '~Degema, Nigeria')
d.request_wikidata('places', 'place.creek_town', '~Odukpani')
d.save()
