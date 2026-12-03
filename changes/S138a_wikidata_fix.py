"""S138a — Wikidata follow-up to S138 (G1c): the three Balinese royal towns.
Xuhui's fetch_wikidata.py run after S138 (2026-11-13): Denpasar (Q11506) and Mataram (Q14126) stored; 'Tabanan (town)',
'Gianyar (town)' and 'Bangli (town)' not found. English Wikipedia has no article on these towns ("Tabanan", "Gianyar" and
"Bangli" redirect to the regencies, Q11505, Q11496, Q11491), and fetch_wikidata.py reads only enwiki and zhwiki titles.
The towns' items and points are taken from Indonesian Wikipedia (MediaWiki API, 2026-11-13): "Tabanan, Tabanan" (Kecamatan
Tabanan, the regency seat) Q13097588; "Gianyar, Gianyar" (capital of the regency) Q4250672; "Bangli, Bangli" (capital of
the regency) Q4200392. The requests are closed as `manual`, as in S87c.
Run from the repo root (notes/ beside repo/):  python changes/S138a_wikidata_fix.py   then  python scripts/validate.py
"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S138a')
SRC = 'idwiki'
FIX = {'place.tabanan': ('Q13097588', '-8.5413', '115.12522', 'Tabanan, Tabanan'),
       'place.gianyar': ('Q4250672', '-8.549131', '115.32508', 'Gianyar, Gianyar'),
       'place.bangli': ('Q4200392', '-8.4542', '115.3544', 'Bangli, Bangli')}
for pid, (q, lat, lon, title) in FIX.items():
    d.set_term('places', pid, source=SRC, reason=f'S138a: no enwiki article on the town; item and point from idwiki "{title}"',
               wikidata=q, lat=lat, lon=lon)
d.save()

p = os.path.join('..', 'notes', 'fetch', 'wikidata-requests.csv')
raw = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
rows = list(csv.DictReader(open(p, encoding='utf-8', newline='')))
cols = list(rows[0].keys())
n = 0
for r in rows:
    if r['table'] == 'places' and r['id'] in FIX and r['session'] == 'S138' and r['status'] == 'not_found':
        r['status'] = 'manual'
        r['note'] = f'S138a: no enwiki article on the town (the title redirects to the regency); item {FIX[r["id"]][0]} and point from idwiki "{FIX[r["id"]][3]}"'
        n += 1
with open(p, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols, lineterminator=nl); w.writeheader(); w.writerows(rows)
print('S138a: 3 places set;', n, 'requests closed as manual')
