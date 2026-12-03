"""S75 — Stage 3 A4 applied: standards v1.30 (Xuhui approved S74 D1–D7, 2026-11-08, with TWN added "for geographical
purposes"; map source decided: the site stays non-commercial, Cliopatria is the main source, others are references).

What this script changes (the standards, schema and validator change with it):
  1. vocab/countries.csv: TWN (Taiwan / 台湾), a geographic code like XKX, PSE and ESH; codes describe present-day geography,
     not sovereignty (S74 D5).
  2. data/sources.csv: Natural Earth 1:10m Admin 0 Countries (public domain), used with Cliopatria for code candidates (S74 D6).
  3. Polities whose core is Taiwan (the S74 D5 consequence; everything else is coded in the regional batches, D7):
     Republic of China 1949– (P01139) CHN -> TWN; Kingdom of Tungning (P00826) CHN -> TWN.
  4. Places in Taiwan: Taipei and Anping (Tainan) -> country TWN.
  5. Vocabulary errors found by the new check V31 (core code vs capitals): Pristina's country SRB -> XKX (Kosovo's capital;
     Kosovo is coded XKX); the Kingdom of Libya, the Libyan Arab Jamahiriya and the State of Libya pointed at Tripoli in Lebanon
     (place.tripoli, LBN) -> place.tripoli_libya. The other V31 warnings (Samo's Empire, Mapungubwe, Mali Empire, Mihrabanid
     dynasty) are core-order questions for their batches.

Run from the repo root:  python changes/S75_A4_codes.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S75')

# 1–2
d.add_term('countries', id='TWN', en='Taiwan', zh='台湾', is_current='true',
           note_en='ISO 3166-1 code, used as a geographic unit like XKX, PSE and ESH (standards v1.30 §8, S74 D5): present-day codes '
                   'describe geography, not a view on sovereignty.',
           note_zh='ISO 3166-1代码，与XKX、PSE、ESH同作地理单元使用（标准 v1.30 §8，S74 D5）：今国代码表示今日地理范围，不表示对主权的立场。',
           source='enwiki')
d.add_source('naturalearth', 'Natural Earth, 1:10m Cultural Vectors, Admin 0 – Countries (public domain), via github.com/nvkelso/natural-earth-vector',
             'https://www.naturalearthdata.com/', '2026-11-08')

# 3
d.set_polity('P01139', present_day_codes='TWN', source='enwiki')
d.set_polity('P00826', present_day_codes='TWN', source='enwiki')

# 4
for pl in ('place.taipei', 'place.anping'):
    d.set_term('places', pl, country='TWN', source='enwiki', reason='Taiwan code added (S74 D5)')

# 5
d.set_term('places', 'place.pristina', country='XKX', source='enwiki', reason='capital of Kosovo, coded XKX (V31)')
for pid in ('P01143', 'P01222', 'P01356'):
    r = d._attr_row(pid, 'capital', 'place.tripoli', 'symbolic', '')
    d.set_attribute(pid, 'capital', 'place.tripoli', 'symbolic', '', value_id='place.tripoli_libya', source='enwiki',
                    reason='Tripoli, Libya, not Tripoli, Lebanon (V31)')

d.save()
