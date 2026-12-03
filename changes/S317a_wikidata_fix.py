"""S317a: correction after Xuhui's fetch_wikidata.py run for S317 (2026-11-29).
The Sultanate of Rey Bouba (P02333) keeps `enwiki` "Sultanate of Rey Bouba", but that article is not linked to a Wikidata item, so the script found
none. The sultanate's own item is Q41128573 ("Rey Bouba", "Lamidat (Sultanate) of Rey Bouba", instance of a lamidate; Catalan sitelink only);
Q25390594 (frwiki "Lamidat de Rey-Bouba") is the palace complex (a monument), Q7319397 the "Palace of Rey Bouba", Q23013122 the town (already
on place.rey_bouba). Set by hand: wikidata Q41128573 (checked through the Wikidata API, 2026-11-29).
Run from the repo root:  python changes/S317a_wikidata_fix.py   then  python scripts/validate.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
d = Data('.', session='S317a')
assert d.polity('P02333')['name_en'] == 'Sultanate of Rey Bouba' and not d.polity('P02333')['wikidata']
d.set_polity('P02333', source='enwiki', wikidata='Q41128573')
d.save()
