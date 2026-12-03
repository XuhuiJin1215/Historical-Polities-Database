"""S92b — Korean romanisation kept in one family (Xuhui, 2026-11-09).
Standards §8 (v1.25): enwiki word order with families kept consistent. The Korean polities use Revised Romanisation
(Goguryeo, Silla, Goryeo, Joseon); enwiki has moved a few articles to McCune–Reischauer (Paekche, Kaya confederacy), which is
followed only in the `enwiki` link field (S92a). Here:
  - P00143 Baekje: alternative name "Paekche" (McCune–Reischauer; the enwiki title)
  - P01396 Gaya Confederacy: alternative name "Kaya" (McCune–Reischauer; the enwiki title "Kaya confederacy")
  - P00127 Wiman Chosŏn -> "Wiman Joseon" (Revised Romanisation, as Joseon P00681), with "Wiman Chosŏn" as an alternative name;
    its official-name row "Chosŏn" -> "Joseon"; the Canghai event note follows. The enwiki link stays "Wiman Chosŏn" (the article title).
Run from the repo root:  python changes/S92b_korean_names.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S92b')
WHY = 'Revised Romanisation kept for all Korean polities (§8 v1.25 family rule; Xuhui, S92b)'
d.add_name('P00143', 'alternative', 'Paekche', '百济', source='enwiki', note_en='McCune–Reischauer form; the title of the enwiki article', note_zh='马科恩-赖肖尔式拼写；英文维基条目标题')
d.add_name('P01396', 'alternative', 'Kaya', '伽倻', source='enwiki', note_en='McCune–Reischauer form; the enwiki article is "Kaya confederacy"', note_zh='马科恩-赖肖尔式拼写；英文维基条目为“Kaya confederacy”')
d.set_polity('P00127', name_en='Wiman Joseon', source='enwiki')
d.add_name('P00127', 'alternative', 'Wiman Chosŏn', '卫满朝鲜', source='enwiki', note_en='McCune–Reischauer form; the title of the enwiki article', note_zh='马科恩-赖肖尔式拼写；英文维基条目标题')
row = next(r for r in d.t['polity_names'] if r['polity_id'] == 'P00127' and r['name_type'] == 'official' and r['name_en'] == 'Chosŏn')
row['name_en'] = 'Joseon'
d._touch('polity_names')
d._note('set_name', 'P00127', f'official: name_en Chosŏn -> Joseon ({WHY})', 'enwiki')
d.set_event('E00163', note_en=d.event('E00163')['note_en'].replace('Wiman Chosŏn', 'Wiman Joseon'), source='enwiki', reason=WHY)
d.save()
