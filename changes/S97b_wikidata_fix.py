"""S97b — after Xuhui's fetch_wikidata.py run for S97/S97a (36 stored, 2 to check). PROPOSED 2026-11-09.

To check:
- Later Baekje (P00363): not found, because enwiki has renamed the article "Later Paekche" (the McCune–Reischauer form, as with
  Paekche, Kaya and Parhae in S92a/S96a). `enwiki` is set to "Later Paekche"; the stored name stays Later Baekje (Revised
  Romanisation, family rule S92b), and "Later Paekche" is added as an alternative name.
- Qingyuan (P00416): not found, because the enwiki article is "Qingyuan Prefecture" (the polity's own label); "Qingyuan Circuit"
  is only a redirect. `enwiki` is set to "Qingyuan Prefecture".
The three places whose point came from a modern place (fetch status `approx`) get bilingual notes saying so, as in S96a.

Run from the repo root:  python changes/S97b_wikidata_fix.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S97b')
d.set_polity('P00363', enwiki='Later Paekche', source='enwiki')
d.add_name('P00363', 'alternative', 'Later Paekche', '后百济', source='enwiki',
           note_en='McCune–Reischauer form; the enwiki article title', note_zh='马科恩–赖肖尔式拼写；英文维基条目名')
d.set_polity('P00416', enwiki='Qingyuan Prefecture', source='enwiki')

APPROX = 'point of a modern place (fetch status approx)'
for pid_, en, zh in [
        ('place.mujinju', 'Silla provincial seat seized by Gyeon Hwon (892); his base until 900. The point is that of modern Gwangju (approximate).',
         '甄萱所取之新罗州治（892年）；900年以前为其根据地。坐标取今光州（近似）。'),
        ('place.cheorwon', 'Gung Ye\'s capital 905–918 (the Cheorwon castle site, now in the Demilitarised Zone); the point is that of Cheorwon County (approximate).',
         '弓裔之都（905—918年；铁原城遗址，今在非军事区内）；坐标取今铁原郡（近似）。'),
        ('place.gaegyeong', 'Songak, later Gaegyeong, the Goryeo capital; the point is that of modern Kaesong (approximate).',
         '松岳，后称开京，高丽之都；坐标取今开城（近似）。')]:
    d.set_term('places', pid_, note_en=en, note_zh=zh, source='enwiki', reason=APPROX)
d.save()
