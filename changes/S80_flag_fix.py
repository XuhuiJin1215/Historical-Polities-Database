"""S80 — follow-up to Xuhui's first live run of scripts/fetch_media.py (2026-11-08).

The run reached Commons: `Flag of England.svg` and `Royal Banner of England.svg` were found (both public domain) and
downloaded; `Royal Banner of England (1340-1367).svg` does not exist. Commons files the banners of the royal arms as
"Royal Standard of England (…)"; the 1340 quartered banner is `Royal Standard of England (1340—1395, 1399—1406).svg`
(1000 × 650, in Category:SVG historical royal standards of the United Kingdom; the name has em dashes). The row's file
name is corrected; Xuhui runs fetch_media.py once more to record it.

Run from the repo root:  python changes/S80_flag_fix.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S80')
d.set_flag('P00487', 1340, commons_file='Royal Standard of England (1340—1395, 1399—1406).svg', source='enwiki',
           reason='file name of S79 not found on Commons (fetch_media.py, first live run); the banner of the quartered arms is '
                  'filed under "Royal Standard of England"')
d.save()
