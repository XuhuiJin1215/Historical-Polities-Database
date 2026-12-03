"""S106a — after Xuhui's fetch_wikidata.py run for S106 (12 stored, 1 to check). APPLIED 2026-11-10.

- place.kucha: enwiki "Kuqa" redirects to the article on the Kucha kingdom, so no item was stored; re-requested through the city's
  own article "Kuqa, Xinjiang" (Q1023116; enwiki point 41.7167, 82.9667).
- P01477 Yanqi: "Karasahr" gave Q1156662, the item of the modern town ("town in Xinjiang, China"), not of the kingdom. Wikidata has no
  item for the Yanqi kingdom, so the QID and the enwiki title are cleared (otherwise fetch_wikidata.py would store the town again).
- P01472 Shache: Wikidata has an item for the Yarkand kingdom, Q11619072 (莎车国, zhwiki and jawiki only, no enwiki article); set by hand
  after checking its label and sitelinks.
- Checked against the enwiki coordinates: the approximate points for Hotan, Ruoqiang County, Yanqi Hui Autonomous County and Yarkant
  County lie within about 3 km of the points in enwiki; their notes already say "approximate". The polity QIDs for Khotan (Q914898),
  Kucha (Q1328546), Shanshan (Q1057551, "Loulan Kingdom") and Shule (Q11578892) are items of the kingdoms.
Xuhui re-runs fetch_wikidata.py for the Kuqa request.

Run from the repo root:  python changes/S106a_wikidata_fix.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S106')
d.request_wikidata('places', 'place.kucha', 'Kuqa, Xinjiang')
d.set_polity('P01477', wikidata='', enwiki='', source='enwiki')
d.set_polity('P01472', wikidata='Q11619072', source='zhwiki')
d.save()
