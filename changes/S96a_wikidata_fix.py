"""S96a — after Xuhui's fetch_wikidata.py run for S96 (28 stored, 1 to check). APPLIED 2026-11-09.

To check: Balhae (P00298) was not found, because enwiki has renamed the article "Parhae" (the McCune–Reischauer form, as with
Paekche and Kaya in S92a). Its `enwiki` is set to "Parhae"; the stored name stays Balhae (Revised Romanisation, family rule S92b),
with Parhae already recorded as an alternative name (S96). Xuhui re-runs fetch_wikidata.py for this one polity.
The places whose point came from a modern place (`approx`, or an item without coordinates) get bilingual notes saying so, as in
S87b/S89a/S93a/S94a and S96 section 0.

Run from the repo root:  python changes/S96a_wikidata_fix.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S96')
d.set_polity('P00298', enwiki='Parhae', source='enwiki')

APPROX = 'point of a modern place (fetch status approx, or an item without coordinates)'
for pid_, en, zh in [
        ('place.nagaoka_kyo', 'Kanmu\'s capital 784–794; the point is that of Mukō (approximate).', '桓武天皇之都（784—794年）；坐标取今向日市（近似）。'),
        ('place.beshbalik', 'Tang Beiting; the summer capital of Qocho; the point is that of Jimsar County (approximate).', '唐北庭；高昌回鹘之夏都；坐标取今吉木萨尔县（近似）。'),
        ('place.dongmoshan', 'Balhae\'s first capital (the "Old State", 698–742), near modern Dunhua; site debated. The Wikidata item (Aodong fort) has no coordinates, so the point is that of Dunhua (approximate).', '渤海最初都城（“旧国”，698—742年），在今敦化附近；遗址有争议。维基数据条目（敖东城）无坐标，故取今敦化（近似）。'),
        ('place.junggyeong', 'Balhae\'s Central Capital (742–755), the Xigucheng site; the point is that of Helong (approximate).', '渤海中京（742—755年），即西古城遗址；坐标取今和龙（近似）。'),
        ('place.donggyeong', 'Balhae\'s Eastern Capital (785–794), the Baliancheng site; the point is that of Hunchun (approximate).', '渤海东京（785—794年），即八连城遗址；坐标取今珲春（近似）。'),
        ('place.xiangzhou', 'Tang Xiangzhou ("Yecheng" in the An–Shi sources), An Qingxu\'s capital 757–759; the point is that of Anyang (approximate).', '唐相州（安史史料称邺城），安庆绪之都（757—759年）；坐标取今安阳（近似）。'),
        ('place.lhasa', 'Rasa, the Tibetan royal seat; the point is that of modern Lhasa (approximate).', '逻些，吐蕃王都；坐标取今拉萨（近似）。'),
        ('place.yongcheonbu', 'Balhae\'s Upper Capital (Sanggyeong Yongcheonbu); the point is that of Ning\'an (approximate; the site lies south-west of the city).', '渤海上京龙泉府；坐标取今宁安（近似；遗址在城西南）。'),
        ('place.shazhou', 'Tang Shazhou, the seat of the Guiyi Circuit; the point is that of modern Dunhuang (approximate).', '唐沙州，归义军治所；坐标取今敦煌（近似）。'),
        ('place.ganzhou', 'Tang Ganzhou, the Ganzhou Uyghur capital; the point is that of modern Zhangye (approximate).', '唐甘州，甘州回鹘王庭；坐标取今张掖（近似）。'),
        ('place.luoyang_luoyang', 'The Sui–Tang city of Luoyang; the point is that of modern Luoyang (approximate).', '隋唐洛阳城；坐标取今洛阳（近似）。'),
        ('place.youzhou', 'Tang Youzhou (Fanyang), under modern Beijing; the point is that of Beijing (approximate).', '唐幽州（范阳），在今北京城下；坐标取今北京（近似）。'),
        ('place.yangjumie', 'Yangjumie, the Nanzhao capital from 779 (Dali old town); the point is that of Dali City (approximate).', '羊苴咩城，南诏779年后之都（今大理古城）；坐标取今大理市（近似）。')]:
    d.set_term('places', pid_, note_en=en, note_zh=zh, source='enwiki', reason=APPROX)
d.save()
