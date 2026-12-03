"""S90a — Military grades of four S90 phases lowered from A to B (Xuhui, 2026-11-09; report notes/sessions/2026-11-09-S90a-military-grades.md).

Yardstick (Xuhui): among the pre-Qin phases graded under rubric v2, Military A belongs to Western Zhou (1046–977), Jin's hegemony
(636–497), Qin and Wei 403–369 (Wu Qi; about half a century as the leading army, comparable with Jin). A single great campaign whose
gains were lost, or a regional victory, is B, as Tian Qi (Guiling, Maling) is B.
Run from the repo root:  python changes/S90a_military_grades.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S90a')
d.add_source('chiculture', 'Hong Kong Chinese Culture (中華文化), "China Five Thousand Years": the Five Hegemons of the Spring and Autumn period',
             'https://chiculture.org.hk/en/china-five-thousand-years/4069', '2026-11-09',
             'Independent check of Goujian\'s conquest of Wu (473 BCE), the Shuzhou alliance and the dispute whether Helü and Goujian count as hegemons')
for sid, en, zh, src in [
        ('P00038-05', 'Won at Zuili and, after defeat at Fujiao, conquered Wu (473 BCE); a regional power, not the leading army of its age.',
         '槜李获胜，夫椒败后终灭吴（前473年）；属区域强国，非当世最强之军。', 'enwiki;chiculture'),
        ('P00039-04', 'Took the Chu capital after Boju (506 BCE) but was driven out by Qin and Chu within a year.',
         '柏举之战后攻入楚都（前506年），一年内为秦、楚逐出。', 'enwiki;chiculture'),
        ('P00048-09', 'Yue Yi\'s allies took over seventy Qi cities (284 BCE), all lost to Tian Dan by 279 BCE.',
         '乐毅率诸国下齐七十余城（前284年），前279年尽为田单所复。', 'enwiki;zhwiki;shiji34_ws'),
        ('P00095-07', 'Nomad dress and mounted archery (307 BCE) built the first large cavalry of the central states; Zhongshan conquered.',
         '胡服骑射（前307年）建中原首支大规模骑兵；攻灭中山。', 'enwiki;zhwiki')]:
    assert len(en.split()) <= 25 and len(zh) <= 50
    cur = next(r for r in d.t['ratings'] if r['scope_id'] == sid)        # set_rating needs every qualitative grade: keep the others
    keep = {f'{k}{x}': cur[f'{k}{x}'] for k in ('econ', 'cult', 'tech', 'gov', 'soc') for x in ('', '_why_en', '_why_zh')}
    d.set_rating(sid, source=src, rated_on='2026-11-09', mil='B', mil_why_en=en, mil_why_zh=zh, **keep)
d.save()
