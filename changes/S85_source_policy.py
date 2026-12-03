"""S85 — standards v1.34 §10 source policy (Xuhui approved 2026-11-08: "we certainly want to make our effort worth it").

Wikipedia stays the finding aid; decisive facts need an independent source (or a note that none could be read); cross-checks
with Cliopatria, Seshat and zhwiki in every batch; check V44. No data facts change. This script adds the independent
references the batches will cite most often.

Run from the repo root:  python changes/S85_source_policy.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S85')
d.add_source('seshat', 'Seshat: Global History Databank (Turchin et al., Cliodynamics 6(1), 2015, 77–107), data browser and '
             'releases (Equinox-2020, Polaris2025); CC BY-NC-SA: values checked and cited, not copied wholesale',
             'https://seshat-db.com/', '2026-11-08', 'Independent reference (standards v1.34 §10 S1, S6)')
d.add_source('taagepera1997', 'Rein Taagepera, "Expansion and Contraction Patterns of Large Polities: Context for Russia", '
             'International Studies Quarterly 41(3), 1997, 475–504', '', '2026-11-08', 'Area series of large polities')
d.add_source('iranica', 'Encyclopaedia Iranica (online edition)', 'https://www.iranicaonline.org/', '2026-11-08', '')
d.add_source('ctext', 'Chinese Text Project (中国哲学书电子化计划): the standard histories and other pre-modern texts',
             'https://ctext.org/', '2026-11-08', 'Primary and standard sources for Chinese polities')
d.save()
