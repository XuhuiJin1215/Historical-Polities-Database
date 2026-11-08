"""S49a — retrospective (G01, Xuhui): Wu and Yue start at their first recorded rulers.

Decided by Xuhui during S49 (review of D2) for consistency across polities: where the time before the first attested ruler
is known only from royal genealogy or legend that the references do not treat as historical, the polity starts with the
first attested ruler, and the span note records the traditional (nominal) start. Standards v1.16, I4 case note (S49).
This reverses S14 decision 2 (Wu and Yue kept their traditional starts, century precision, disputed).

Run from the repo root:  python changes/S49a_legendary_starts.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S49a')
W = 'enwiki'

# Wu: Shoumeng (585 BCE) is the first ruler recorded in the Spring and Autumn Annals and the Shiji tables;
# the line back to Taibo (12th–11th century BCE) is genealogy and founding legend.
d.set_span('P00039', 1, start=-585, start_precision='', certainty='', source=W, drop_phases=True,
           note_en='Wu enters the record with Shoumeng, who took the title of king (585 BCE). Traditional (nominal) start: '
                   'Taibo, uncle of King Wen of Zhou, is said to have founded Gouwu in the 12th–11th century BCE; the line from '
                   'Taibo to Shoumeng is known only from the Shiji genealogy (I4 case note S49). Ends 473 BCE: conquered by Yue.',
           note_zh='吴自寿梦称王（前585年）始见记载。传统（名义）起始：相传周文王之伯父泰伯于前12—前11世纪建句吴；自泰伯至寿梦之世系仅见于《史记》（I4案例S49）。'
                   '前473年终：为越所灭。')
# Yue: Yunchang (late 6th century BCE) is the first recorded king; descent from the Xia (Wuyu) is legend.
d.set_span('P00038', 1, start=-538, start_precision='circa', source=W, drop_phases=True,
           note_en='Yue enters the record with Yunchang (late 6th century BCE), father of Goujian. Traditional (nominal) start: '
                   'Wuyu, a descendant of Yu of Xia, is said to have been enfeoffed at Kuaiji (c. 1100 BCE or earlier); the earlier '
                   'line is legend (I4 case note S49). Conquest by Chu dated 306 BCE (Yang Kuan) or 334/333 BCE (Shiji).',
           note_zh='越自允常（前6世纪末，勾践之父）始见记载。传统（名义）起始：相传夏禹后裔无余受封于会稽（约前1100年或更早）；其前世系属传说（I4案例S49）。'
                   '为楚所灭的年代有前306年（杨宽）与前334/333年（《史记》）两说。')
for pid, name, zh in (('P00039', 'Shoumeng', '寿梦'), ('P00038', 'Yunchang', '允常')):
    d.set_polity(pid, founder_en=name, founder_zh=zh, source=W)
for ph, en, zh in ((d.phases('P00039')[0]['phase_id'], 'Rise under Shoumeng and His Sons', '寿梦父子之崛起'),
                   (d.phases('P00038')[0]['phase_id'], 'Rise under Yunchang and Goujian Apex', '允常崛起与勾践鼎盛')):
    d.set_phase(ph, name_en=en, name_zh=zh, source=W, reason='first phase after the start moved to the first recorded ruler')
d.save()
