"""S138b — nominal start and end years restated in the standard form (standards v1.44; the S100 practice).
PROPOSED 2026-11-13. Report notes/sessions/2026-11-13-S138b-nominal-labels.md.

Every span note whose nominal-year wording departs from the form ("Nominal start: YEAR (what)." / "名义起始：YEAR年（……）。",
"Nominal end: YEAR (what)." / "名义终止：YEAR年（……）。", "Traditional (nominal) start: YEAR (what)." / "传统（名义）起始：……")
is rewritten: first the hand-written replacements below (the irregular sentences of G01 and G02), then
scripts/nominal_labels.normalise for the regular older wordings ("Nominal start 901 (…)", "Nominally continued until YEAR …",
名义终结/名义终年, 名义上延续至YEAR年 …). No date, span or fact changes; only the wording of span notes.

Switch:
  D1 scope: 'a' the regions already in Stage 3 (G01 East Asia, G02 Southeast Asia): every V46 warning there is cleared
            | 'b' also the regular wordings in all other regions now (their irregular sentences stay for their Stage 3 batches).
Run from the repo root after notes/scripts/s138b_apply_v144.py (which adds V46):  python changes/S138b_nominal_labels.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
import nominal_labels as N

D1 = os.environ.get('S138b_D1', 'a')
assert D1 in 'ab', D1
d = Data('.', session='S138b')
STAGE3 = {'reg.east_asia', 'reg.southeast_asia'}

# ------------------------------------------------------------------ hand-written replacements (original text -> standard form)
M = {
 ('P00096', '2'): [("16): nominal start 209 BCE (I3 case note).", "16). Nominal start: 209 BCE (I3 case note)."),
                   ("（《史记》卷十六）：名义起始前209年（I3案例）。", "（《史记》卷十六）。名义起始：前209年（I3案例）。")],
 ('P00175', '1'): [("Nominally continued until the Siamese invasion of 1821; the restored sultanate of 1842–1909 is left to B10.",
                    "Nominal end: 1821 (the Siamese invasion; the restored sultanate of 1842–1909 is left to B10)."),
                   ("名义上延续至1821年暹罗入侵；1842—1909年复立之苏丹国留待B10。", "名义终止：1821年（暹罗入侵；1842—1909年复立之苏丹国留待B10）。")],
 ('P00243', '1'): [("Nominal continuation to 580: Gao Shaoyi, a Qi prince, styled himself emperor under the protection of the Turkic khagan Taspar until the Turks handed him over (580); he held no territory of his own.",
                    "Nominal end: 580 (Gao Shaoyi, a Qi prince, styled himself emperor under the protection of the Turkic khagan Taspar until the Turks handed him over; he held no territory of his own)."),
                   ("名义延续至580年：北齐宗室高绍义依突厥佗钵可汗称帝，至580年被交出；其无自有领土。", "名义终止：580年（北齐宗室高绍义依突厥佗钵可汗称帝，至是年被交出；其无自有领土）。")],
 ('P00327', '2'): [("Nominally continued under the French protectorate until 1953", "Nominal end: 1953 (independence from the French protectorate)."),
                   ("名义上在法国保护下延续至1953年", "名义终止：1953年（脱离法国保护而独立）。")],
 ('P00411', '2'): [("Nominally continued: the Duan served the Mongols as Maharajas of Dali until the Ming conquest (1382; I2).",
                    "Nominal end: 1382 (the Ming conquest of Yunnan; until then the Duan served the Mongols as Maharajas of Dali: I2)."),
                   ("名义延续：段氏为蒙古之大理总管（摩诃罗嵯），至明军平滇（1382年；I2）。", "名义终止：1382年（明军平滇；此前段氏为蒙古之大理总管（摩诃罗嵯）：I2）。")],
 ('P00665', '1'): [("Nominally continued under British protection (a Resident from 1906) until independence in 1984 (Brunei Darussalam, a separate polity)",
                    "Nominal end: 1984 (independence from British protection, with a Resident from 1906; Brunei Darussalam is a separate polity)."),
                   ("名义上在英国保护下延续（1906年起设驻扎官），至1984年独立（文莱达鲁萨兰国，另列）", "名义终止：1984年（脱离英国保护而独立，1906年起设驻扎官；文莱达鲁萨兰国另列）。")],
 ('P00785', '1'): [("Nominally continued until 1824 (the Anglo-Dutch Treaty divided Johor and Riau-Lingga); the Dutch left Riau in 1787 and returned in 1818.",
                    "Nominal end: 1824 (the Anglo-Dutch Treaty divided Johor and Riau-Lingga; the Dutch had left Riau in 1787 and returned in 1818)."),
                   ("名义上延续至1824年（英荷条约分柔佛与廖内—林加）；荷兰人1787年撤离廖内，1818年复至。", "名义终止：1824年（英荷条约分柔佛与廖内—林加；荷兰人1787年撤离廖内，1818年复至）。")],
 ('P00917', '2'): [("; nominally continued until 1945 under the French protectorate (Bảo Đại abdicated 25 August 1945).",
                    ". Nominal end: 1945 (Bảo Đại abdicated on 25 August 1945; the French protectorate until then)."),
                   ("；名义上在法国保护下延续至1945年（保大帝1945年8月25日退位）。", "。名义终止：1945年（保大帝1945年8月25日退位；此前在法国保护下）。")],
 ('P01448', '1'): [("Nominal end: 27 BCE, when the Zangke governor Chen Li killed King Xing.", "Nominal end: 27 BCE (the Zangke governor Chen Li killed King Xing)."),
                   ("名义终结：前27年牂柯太守陈立斩夜郎王兴。", "名义终止：前27年（牂柯太守陈立斩夜郎王兴）。")],
 ('P01469', '1'): [("Northern Zhou had made the land Dengzhou by 557 (nominally continued under Western Wei protection until then).",
                    "Northern Zhou had made the land Dengzhou by 557. Nominal end: 557 (Dengzhou set up; under Western Wei protection until then)."),
                   ("至557年北周已以其地为邓州（其间在西魏保护下名义延续）而止。", "至557年北周已以其地为邓州而止。名义终止：557年（置邓州；此前在西魏保护下）。")],
 ('P01470', '2'): [("Yueju's son Qubin fled to Eastern Wei, which named him King of Gaoche (nominal end).",
                    "Yueju's son Qubin fled to Eastern Wei, which named him King of Gaoche. Nominal end: c. 541 (the title held in exile at the Eastern Wei court)."),
                   ("越居子去宾奔东魏，受封高车王（名义上之终结）。", "越居子去宾奔东魏，受封高车王。名义终止：约541年（流亡东魏朝廷之封号）。")],
 ('P01474', '2'): [("Nominally continued until the late 8th century: Tang sent Helibushibi back as king (650), and from 658 the Bai kings ruled as Tang area commanders under the protectorate.",
                    "Nominal end: 8th century (Tang sent Helibushibi back as king in 650, and from 658 the Bai kings ruled as Tang area commanders under the protectorate until its fall late in the century)."),
                   ("名义上延续至八世纪末：650年唐遣诃黎布失毕归国复为王，658年起白氏诸王为安西都护府下之龟兹都督。", "名义终止：8世纪（650年唐遣诃黎布失毕归国复为王，658年起白氏诸王为安西都护府下之龟兹都督，至八世纪末都护府陷落）。")],
 ('P01475', '2'): [("Nominally continued: its people were scattered by the Gaoche (c. 492) and Sui set up a Shanshan commandery (609).",
                    "Nominal end: c. 492 (its people scattered by the Gaoche; Sui later set up a Shanshan commandery, 609)."),
                   ("名义上延续：约492年其民为高车所散，609年隋置鄯善郡。", "名义终止：约492年（其民为高车所散；609年隋置鄯善郡）。")],
 ('P01476', '1'): [("Nominally continued under Tang: kings of the Pei house were invested as kings of Shule (728) until the protectorate fell (c. 790).",
                    "Nominal end: c. 790 (the fall of the Tang protectorate; kings of the Pei house were invested as kings of Shule under Tang, 728)."),
                   ("名义上在唐治下延续：裴氏诸王受册为疏勒王（728年），至安西陷落（约790年）。", "名义终止：约790年（安西陷落；裴氏诸王在唐治下受册为疏勒王，728年）。")],
 ('P01478', '1'): [("Nominally continued until c. 790 under Tang-invested Long kings.", "Nominal end: c. 790 (the fall of the Tang protectorate; Long kings invested by Tang until then)."),
                   ("名义上由唐所册龙氏诸王延续至约790年。", "名义终止：约790年（安西陷落；此前为唐所册之龙氏诸王）。")],
 ('P01488', '1'): [("his first title, Administrator, was a governor's (nominal start 617, second month).", "his first title, Administrator, was a governor's. Nominal start: 617 (his rising, second month)."),
                   ("其初号太守，属地方官（名义起始617年二月）。", "其初号太守，属地方官。名义起始：617年（二月起兵）。")],
 ('P01531', '1'): [("Nominal start used by enwiki: 997 (Gusiluo's birth).", "Nominal start: 997 (enwiki's date, Gusiluo's birth)."),
                   ("英文维基之名义起始：997年（唃厮啰生年）。", "名义起始：997年（英文维基所用，唃厮啰生年）。")],
 ('P01547', '1'): [("came under the Zasagt khan and the Dzungars (nominal end 1691: Erinchin \"disappeared from the records\"; the Khotogoid became a banner of the Zasagt aimag).",
                    "came under the Zasagt khan and the Dzungars. Nominal end: 1691 (Erinchin \"disappeared from the records\"; the Khotogoid became a banner of the Zasagt aimag)."),
                   ("和托辉特归扎萨克图汗与准噶尔（名义终止1691年：额璘沁“自记载中消失”；和托辉特后为扎萨克图汗部之一旗）。", "和托辉特归扎萨克图汗与准噶尔。名义终止：1691年（额璘沁“自记载中消失”；和托辉特后为扎萨克图汗部之一旗）。")],
 ('P01572', '1'): [("(Sekai daihyakka); nominal start 1180s (the Takeda shugo of Kai).", "(Sekai daihyakka). Nominal start: 1180s (the Takeda shugo of Kai)."),
                   ("（《世界大百科事典》）；名义起始1180年代（武田氏任甲斐守护）。", "（《世界大百科事典》）。名义起始：1180年代（武田氏任甲斐守护）。")],
 ('P01593', '1'): [("\"the actual beginning is placed at around 750 AD\"; traditional (nominal) start 662 (Jinakalamali), with proposals from the 7th century to the 12th.",
                    "\"the actual beginning is placed at around 750 AD\". Traditional (nominal) start: 662 (Jinakalamali; scholars propose dates from the 7th century to the 12th)."),
                   ("英文维基“实际起始约在公元750年”；传统（名义）起始662年（《胜者时鬘论》），学者所推自7世纪至12世纪不等。", "英文维基“实际起始约在公元750年”。传统（名义）起始：662年（《胜者时鬘论》；学者所推自7世纪至12世纪不等）。")],
 ('P01605', '1'): [("; nominally continued as a Ming commission until the Burmese siege of 1606 and as a Burmese tributary until 1888.",
                    ". Nominal end: 1888 (a Ming commission until the Burmese siege of 1606, then a Burmese tributary)."),
                   ("；名义上作为明之宣慰司延续至1606年缅围木邦，作为缅甸朝贡邦延续至1888年。", "。名义终止：1888年（为明之宣慰司至1606年缅围木邦，其后为缅甸朝贡邦）。")],
}

pol = {r['polity_id']: r for r in d.t['polities']}
n_hand = n_auto = 0
for sp in d.t['spans']:
    pid, no = sp['polity_id'], sp['span_no']
    reg = pol[pid]['region_id']
    if reg not in STAGE3 and D1 == 'a':
        continue
    en, zh = sp['note_en'], sp['note_zh']
    for old, new in M.get((pid, no), []):
        tgt = 'zh' if any('\u4e00' <= c <= '\u9fff' for c in old) else 'en'
        if tgt == 'en':
            assert en.count(old) == 1, (pid, no, old[:60]); en = en.replace(old, new)
        else:
            assert zh.count(old) == 1, (pid, no, old[:30]); zh = zh.replace(old, new)
    hand = (en, zh) != (sp['note_en'], sp['note_zh'])
    en2, zh2 = N.normalise(en, zh)
    en2 = en2.replace('; Nominal start: ', '. Nominal start: ')
    if (en2, zh2) == (sp['note_en'], sp['note_zh']):
        continue
    if reg in STAGE3:
        assert not N.check(en2, zh2), (pid, no, N.check(en2, zh2))
    d.set_span(pid, int(no), source=sp['source'], note_en=en2, note_zh=zh2)
    n_hand += hand; n_auto += (not hand)

d.save()
print('S138b: D1', D1, '| spans restated:', n_hand + n_auto, f'({n_hand} with hand-written replacements, {n_auto} by the normaliser)')
