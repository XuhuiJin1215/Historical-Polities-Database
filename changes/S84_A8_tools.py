"""S84 — Stage 3 A8 applied: schema v1.11 and the Stage 3 tools (Xuhui approved S83 on 2026-11-08: one region at a time,
completely, in an order chosen region by region (East Asia first); D2–D11 as recommended: Stage 2 two-step approval with a
focused review, batches of about 30–40 phases, fixed work order, Stage 3 review sheets, translation in the batch,
`fetch_wikidata.py` run by Xuhui after each batch, screening at each region's start, pilot S3-G01-B1).

What this script changes (validate.py, edit_ops.py, build.py, review_sheet.py and the new fetch_wikidata.py change with it):
  1. data/polities.csv gains `wikidata` and `enwiki` (empty; filled in the batches: the batch sets `enwiki`, the script
     fetches `wikidata`).
  2. Live test for Xuhui's first run of fetch_wikidata.py: the Kingdom of England (P00487, the events and flags pilot) gets
     its enwiki title, and London and Winchester are requested (QIDs and coordinates).

Run from the repo root:  python changes/S84_A8_tools.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S84')
d._touch('polities')                      # rewrites polities.csv with the two new columns (schema v1.11)
d._note('add_column', 'data/polities.csv', 'wikidata, enwiki (schema v1.11; S83 D7)')
d.set_polity('P00487', source='enwiki', enwiki='Kingdom of England')
d.request_wikidata('places', 'place.london', 'London')
d.request_wikidata('places', 'place.winchester', 'Winchester')
d.save()
