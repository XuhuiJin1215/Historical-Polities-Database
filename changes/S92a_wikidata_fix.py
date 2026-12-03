"""S92a — follow-up to Xuhui's fetch_wikidata.py run after S92 (2026-11-09).
16 items stored; 2 not found because enwiki has renamed the articles:
  P00143 Baekje            'Baekje'           -> 'Paekche' (the article title; 'Baekje' redirects)
  P01396 Gaya Confederacy  'Gaya confederacy' -> 'Kaya confederacy' (the article title; 'Gaya confederacy' redirects)
The next fetch run fills their QIDs from the new titles. The stored names stay "Baekje" and "Gaya Confederacy"
(the forms used across the data and in the Revised Romanisation of the other Korean polities).
Run from the repo root:  python changes/S92a_wikidata_fix.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S92a')
d.set_polity('P00143', enwiki='Paekche', source='enwiki')
d.set_polity('P01396', enwiki='Kaya confederacy', source='enwiki')
d.save()
