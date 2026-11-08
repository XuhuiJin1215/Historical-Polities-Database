"""S12 — Stage 2.2, decided-rule cases, part A: the two cases already settled in the standards (§3.4).

1. Grand Duchy of Tuscany: 1569–1801 and 1814–1860 become one polity with two spans (standards §3.3: Ferdinand III himself
   returned; same title; absolutist order reinstated; 13-year gap).
2. Qi: split at 386 BCE (standards §3.4, decided S04): Jiang Qi 姜齐 −1046…−386 and Tian Qi 田齐 −386…−221, one lineage.
   Rulers (decided S12 with Xuhui): Duke Kang ends −386; Tian He is recorded as effective leader of Jiang Qi −404…−386
   (clan head and de facto ruler under Duke Kang) and as the first monarch of Tian Qi −386…−384; Tian Yan starts −383.

Run from the repo root:  python changes/S12_global_cases.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S12')

# ---- 1. Tuscany ------------------------------------------------------------------------------------------
d.merge('P00805', 'P00944',
        reason_en='Restoration continues the polity (standards §3.3): Ferdinand III returned in 1814 with the same title '
                  'and the prior order; gap 1801–1814.',
        reason_zh='复辟延续原政权（标准 §3.3）：1814年斐迪南三世本人复位，称号与原有体制不变；中断1801–1814年。',
        source='enwiki')

# ---- 2. Qi -----------------------------------------------------------------------------------------------
d.set_polity('P00045', name_en='Jiang Qi', name_zh='姜齐', source='enwiki;zhwiki')
tian = d.split('P00045', -386,
               new={'name_en': 'Tian Qi', 'name_zh': '田齐', 'qualifier_en': 'state', 'qualifier_zh': '诸侯国',
                    'founder_en': 'Tian He', 'founder_zh': '田和'},
               rulers_to_old=['R000743'],          # Tian He's row (−404…) stays with Jiang Qi, as effective leader
               reason_en='Usurpation by the Tian clan (田氏代齐): in 386 BCE King An of Zhou recognised Tian He as ruler of '
                         'Qi, ending Jiang rule (standards §3.4, R2).',
               reason_zh='田氏代齐：前386年周安王册命田和为诸侯，姜姓统治结束（标准 §3.4，R2）。',
               source='enwiki;zhwiki')
d.set_ruler('R000742', end=-386, source='enwiki',
            reason='Duke Kang deposed and exiled in 386 BCE (died 379 BCE); clipped to the end of Jiang Qi (A.7)')
d.add_term('titles', id='title.head_of_tian_clan', en='Head of the Tian clan', zh='田氏宗主', gender='n', source='enwiki')
d.set_ruler('R000743', role='effective_ruler', title_id='title.head_of_tian_clan', start=-404, end=-386, source='enwiki',
            reason='Tian He headed the Tian clan from 404 BCE and ruled Qi in fact under Duke Kang (A.3, effective leader)')
d.add_ruler(tian, role='monarch', title_id='title.marquis', name_en='Tian He', name_zh='田和（齐太公）', start=-386, end=-384,
            source='enwiki', reason='Duke Tai of Tian Qi',
            note_en='Recognised as ruler of Qi by King An of Zhou in 386 BCE', note_zh='前386年获周安王册命为齐侯')
d.set_ruler('R000744', start=-383, source='enwiki', reason='Tian Yan reigned 383–375 BCE, after Duke Tai died in 384 BCE')
lin = d.add_lineage('Qi', '齐', ['P00045', tian], source='enwiki',
                    note_en='Zhou state of Qi under the Jiang (−1046…−386) and Tian (−386…−221) houses',
                    note_zh='周代齐国：姜齐（前1046—前386）与田齐（前386—前221）')
d.add_name('P00045', 'alternative', 'Qi', '齐', start=-1046, end=-386, source='enwiki')
d.add_name(tian, 'alternative', 'Qi', '齐', start=-386, end=-221, source='enwiki')

d.save()
