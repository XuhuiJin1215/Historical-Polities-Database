"""S212a — fixes after fetch_media.py (2026-11-18): the Georgian 1918 flag file was renamed on Commons; the current Oman flag file is under
OGL-om 1.0, not a free licence (V38, standards §7c), so the 2004 row is removed (the 1970–1995 row stays). Run from the repo root."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
d = Data('.', session='S212a')
d.set_flag('P01072', '1918', source='enwiki', reason='renamed on Commons (fetch_media.py, 2026-11-18)',
           commons_file='Flag of Georgia (1918–1921, 1-2).svg')
d.delete_flag('P01015', '2004', reason='Commons "Flag of Oman.svg" is under OGL-om 1.0, not a free licence (V38, §7c); no free file for the 2004 flag checked',
              source='enwiki')
d.save()
