"""S98a — after Xuhui's fetch_wikidata.py run for S98 (24 stored, 2 to check). APPLIED 2026-11-09.

To check:
- place.huining: no item linked to the zhwiki title. The point is entered by hand from enwiki "Huiningfu" (the Jin Shangjing
  site, about 2 km from central Acheng); request closed `manual`.
- place.onon_river: enwiki's article is "Onon (river)", not "Onon River". A river has no single point, so the point is entered
  by hand from enwiki "Onon, Khentii" (the town on the upper Onon, in the Mongol homeland); request closed `manual`.
The four places whose point came from a modern place (fetch status `approx`) get bilingual notes saying so.

Run from the repo root:  python changes/S98a_wikidata_fix.py   then  python scripts/validate.py
"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S98a')
MANUAL = 'fetch run: no usable item; point entered by hand (enwiki coordinates)'
d.set_term('places', 'place.huining', lat='45.501', lon='126.974', source='enwiki', reason=MANUAL,
           note_en='The first Jin capital (Shangjing Huining); the point is that of the excavated site at Acheng, Harbin (enwiki "Huiningfu").',
           note_zh='金初都城上京会宁府；坐标取哈尔滨阿城之遗址（英文维基“会宁府”）。')
d.set_term('places', 'place.onon_river', lat='48.6167', lon='110.6056', source='enwiki', reason=MANUAL,
           note_en='The pastures of the upper Onon, the Mongol homeland; the point is that of the town of Onon (Binder), Khentii (enwiki "Onon, Khentii"), approximate.',
           note_zh='斡难河上游牧地，蒙古人之故乡；坐标取肯特省斡难（宾德尔）镇（英文维基），近似。')
APPROX = 'point of a modern place (fetch status approx)'
for pid_, en, zh in [
        ('place.shangjing', 'The Liao Supreme Capital (Shangjing Linhuang); the point is that of Bairin Left Banner (approximate).', '辽上京临潢府；坐标取今巴林左旗（近似）。'),
        ('place.zhongjing_liao', 'The Liao Central Capital (Dadingfu, from 1007), not Eastern Liao\'s Zhongjing at Kaiyuan; the point is that of Ningcheng County (approximate).',
         '辽中京大定府（1007年起），非东辽开原之中京；坐标取今宁城县（近似）。'),
        ('place.nanjing_tumen', 'Eastern Xia\'s Nanjing, the Chengzishan mountain fortress; the point is that of modern Yanji (approximate).', '东夏南京，城子山山城；坐标取今延吉（近似）。'),
        ('place.hanseong', 'Hanyang (Hanseong), the Joseon capital and a Goryeo secondary seat; the point is that of modern Seoul (approximate).', '汉阳（汉城），朝鲜之都、高丽陪都；坐标取今首尔（近似）。')]:
    d.set_term('places', pid_, note_en=en, note_zh=zh, source='enwiki', reason=APPROX)
d.save()

path = os.path.join('..', 'notes', 'fetch', 'wikidata-requests.csv')
with open(path, encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f))
for r in rows:
    if r['table'] == 'places' and r['session'] == 'S98' and r['id'] in ('place.huining', 'place.onon_river') and r['status'] == 'not_found':
        r['status'], r['note'] = 'manual', 'S98a: no usable item; point entered by hand (see the place note)'
with open(path, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['table', 'id', 'enwiki', 'session', 'status', 'note'], lineterminator='\n')
    w.writeheader(); w.writerows(rows)
