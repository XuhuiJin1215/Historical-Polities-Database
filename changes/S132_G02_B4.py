"""S132 — S3-G02-B4: Vietnam from Âu Lạc to the Nguyễn — the fourth Southeast Asia batch.
PROPOSED 2026-11-11. Report notes/sessions/2026-11-11-S132-G02-B4.md. Template: changes/S131_G02_B3.py.

Polities (11): Early Lý dynasty P00241, Ngô dynasty P00412, Đinh dynasty P00431, Anterior Lê dynasty P00435, Lý dynasty P00447,
Trần dynasty P00572, Hồ dynasty P00691, Lê dynasty P00708, Mạc dynasty P00783, Tây Sơn dynasty P00898, Nguyễn dynasty P00917
(with the Nguyễn lords' Đàng Trong as its earlier span, standards v1.42 R6).
Adds (S128 plan): Âu Lạc, the Trưng sisters' kingdom, Tĩnh Hải quân (Khúc and Dương); tested: Principality of Hà Tiên (D5), Phùng Hưng (D6).
Records: Văn Lang / Hồng Bàng kings (i4), Sip Song Chau Tai (i5_v1); the Trịnh lords as effective_ruler rows in the Lê dynasty (S128 C115).
Section 0 enters the coordinates that the S131 fetch could not find (Myinsaing, Pyinsa).

Switches (recommendation first; see the report):
  D1 Starts of the two rebel kingdoms (I3: a proclaimed state counts from the first year it holds territory):
      'a' Lê from 1424 (Lê Lợi, Bình Định vương since 1418, takes and holds Nghệ An in 1424–1425; Britannica "Le Loi"), nominal start
          1418; Tây Sơn from 1776 (Nguyễn Nhạc styles himself Tây Sơn vương, March 1776, holding Quy Nhơn since 1773); the imperial
          titles of 1428 and 1778 are phases (v1.19).
    | 'b' the conventional dates: Lê from 1428 (Lê Lợi enthroned), Tây Sơn from 1778 (Thái Đức emperor).
  D2 Tĩnh Hải quân (S128 C034): the Khúc (905–930) and, after the Southern Han occupation (930–931), Dương Đình Nghệ and Kiều Công Tiễn
     (931–938):
      'a' one polity with two spans: the autonomous circuit continues across its holders and the short occupation, as Lulong (gap
          894–897) and Chengde (gap 818–821) do (S97, S108).
    | 'b' two polities: Tĩnh Hải quân (Khúc) 905–930 and Tĩnh Hải quân (Dương) 931–938, linked by restoration_of (§3.3 criterion 1:
          Dương Đình Nghệ is the Khúc's general, not their heir).
  D3 Later Trần (S128 C069), the Trần princes Giản Định and Trùng Quang in Nghệ An and Thuận Hóa, 1407–1413:
      'a' a second span of the Trần dynasty (§3.3: same house, same title Đại Việt, the Trần order restored, a gap of 7 years, and
          historiography calls it "the continuous line of the Trần dynasty").
    | 'b' a polity of its own (Later Trần dynasty), restoration_of Trần.
  D4 The Nguyễn spans (R6 b, standards v1.42 case text "the 1777–1780 interruption is a §3.3 gap"):
      'a' Nguyễn Ánh retook Gia Định late in 1777 (EBSCO "Vietnamese Civil Wars"; enwiki "Nguyễn lords": Gia Định a capital in 1777),
          so the interruption is under a year and no gap (§3.3a); the span runs c. 1600–1785 and, after Nguyễn Ánh's exile in Bangkok
          (January 1785 – 1787: no territory held, a government in exile, §3.3a), 1787–1883. Standards v1.43 corrects the R6 case text
          (notes/scripts/s132_apply_v143.py).
    | 'b' the case text as written: spans c. 1600–1777, 1780–1785 and 1787–1883.
  D5 Principality of Hà Tiên (S128 C117), Mạc Cửu's Chinese principality on the Gulf of Siam:
      'a' added, 1708–1771: a vassal of the Nguyễn lords that kept its own succession (Mạc Thiên Tứ, 1736), army and external action
          (wars with Cambodia 1739 and Siam 1767–1771; I5 V1–V3); ends with Taksin's capture of Hà Tiên (1771).
    | 'b' recorded i5_v1: a Nguyễn frontier command (trấn) whose heads the lords appointed.
  D6 Phùng Hưng (S128 C036), tested under the S114 D4 rule:
      'a' recorded i3: the Tang records give only the rising of 791 at the Annan protectorate seat, suppressed the same year, and the
          traditions disagree on its years (766–791, 779–791, or 791 with a reign "of 11 years").
    | 'b' added, 779–791 (Toàn thư tradition), tier B.

Run from the repo root:  python changes/S132_G02_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S132_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')}
d = Data('.', session='S132')
DATE = '2026-11-11'
W = 'enwiki'
ED, NGO, DINH, ALE, LY, TRAN, HO, LE, MAC, TS, NG = ('P00241', 'P00412', 'P00431', 'P00435', 'P00447', 'P00572', 'P00691', 'P00708',
                                                    'P00783', 'P00898', 'P00917')
CHAMPA, KHMER, NANYUE, EHAN, LIANG, SUI, TANG, SHAN = 'P00153', 'P00327', 'P00122', 'P00147', 'P00233', 'P00262', 'P00266', 'P00391'
NSONG, YUAN, MING, QING, AYU, RATT = 'P00426', 'P00603', 'P00664', 'P00831', 'P00655', 'P00899'
SEA = 'reg.southeast_asia'

# ------------------------------------------------------------------ 0. S131 fetch follow-up: coordinates entered by hand (W5)
d.set_term('places', 'place.myinsaing', source='enwiki', lat='21.6', lon='96.2',
           note_en='Point from enwiki "Myinsaing" (21°36′N 96°12′E, taken from the Nan Oo Pagoda in the old town)',
           note_zh='坐标据英文维基“敏象”（北纬21°36′、东经96°12′，取自旧城之南乌塔）',
           reason='S131 fetch found no coordinates: enwiki "Myinsaing"')
d.set_term('places', 'place.pyinsa', source='enwiki', lat='20.63', lon='93.22',
           note_en='Point approximate: enwiki gives no coordinates, only "north of Mrauk U" on the Lemro side; placed between Mrauk U and Waithali',
           note_zh='坐标为近似值：英文维基无坐标，仅称在妙乌以北勒茂河一侧；置于妙乌与韦沙里之间',
           reason='S131 fetch found no coordinates: point marked approximate')

# ------------------------------------------------------------------ sources
for args in [
        ('britannica_le_loi', 'Encyclopaedia Britannica, "Le Loi"', 'https://www.britannica.com/biography/Le-Loi', DATE,
         'Read through a search extract: Binh Dinh Vuong; took the centre of Nghe An in 1424–25, then Hanoi the following year; emperor 1428'),
        ('britannica_later_le', 'Encyclopaedia Britannica, "Later Le dynasty"', 'https://www.britannica.com/topic/Later-Le-dynasty', DATE,
         'Read through a search extract: 1428–1788, the greatest and longest-lasting dynasty of traditional Vietnam; Earlier Le 980–1009'),
        ('britannica_trung', 'Encyclopaedia Britannica, "Trung Sisters"', 'https://www.britannica.com/topic/Trung-Sisters', DATE,
         'Read through a search extract: fl. AD 39–43; at Me Linh they proclaimed themselves queens of an independent state (of unknown name) from southern China to Hue'),
        ('britannica_ngo_quyen', 'Encyclopaedia Britannica, "Ngo Quyen"', 'https://www.britannica.com/biography/Ngo-Quyen', DATE,
         'Read through a search extract: expelled the Chinese in 939; Duong Tam Kha usurped after 944; joint rule of the two sons until the collapse of the Ngo'),
        ('britannica_khuc', 'Encyclopaedia Britannica, "Khuc Thua Du"', 'https://www.britannica.com/biography/Khuc-Thua-Du', DATE,
         'Read through a search extract: ruler 906–907 after a successful rebellion in 906 against the Chinese governor of the Red River delta'),
        ('britannica_vn_chinese', 'Encyclopaedia Britannica, "Vietnam: Vietnam under Chinese rule"', 'https://www.britannica.com/place/Vietnam/Vietnam-under-Chinese-rule', DATE,
         'Read through a search extract: uprisings after the Tang decline led in 939 to the restoration of independence; Ngo Quyen the first head'),
        ('ebsco_vn_civil_wars', 'EBSCO Research Starters (Salem Press), "Vietnamese Civil Wars" (1771–1802)', 'https://www.ebsco.com/research-starters/history/vietnamese-civil-wars', DATE,
         'Read through a search extract: Nguyen Nhac king of Tay Son by March 1776; Nguyen Phuc Anh retook Gia Dinh when the Tay Son left late in 1777; fled to Siam 1783; after 19 January 1785 fled to Bangkok; took Gia Dinh 1 September 1788'),
        ('ebsco_ngo_quyen', 'EBSCO Research Starters (Salem Press), "Reign of Ngo Quyen" (939–944)', 'https://www.ebsco.com/research-starters/history/reign-ngo-quyen', DATE,
         'Read through a search extract: Duong Dien Nghe governed in his own right, nominally recognised as military governor; assassinated March 937; Ngo Quyen king in 939'),
        ('vnlaw_10c', 'Vietnam Law Magazine, "The state and law of Vietnam in the 10th century"', 'https://vietnamlawmagazine.vn/the-state-and-law-of-vietnam-in-the-10th-century-4512.html', DATE,
         'Read through a search extract: Khuc family 905–930, Southern Han invasion 930, Duong Dinh Nghe regained power in 931 as Tiet Do Su; Duong family 931–937'),
        ('vnlaw_tayson', 'Vietnam Law Magazine, "The state and law under the Tay Son dynasty (1776–1802)"', 'https://vietnamlawmagazine.vn/the-state-and-law-under-the-tay-son-dynasty-1776-1802-4509.html', DATE,
         'Read through a search extract: from March 1776 Nguyen Nhac proclaimed himself Tay Son Vuong, built the Do Ban citadel and cast a royal seal; emperor Thai Duc early 1778; central emperor at Quy Nhon from 1786'),
        ('loc_vietnam', 'Library of Congress, Federal Research Division, Vietnam: A Country Study (1987), "The Tay Son Rebellion"', 'https://countrystudies.us/vietnam/13.htm', DATE,
         'Read through a search extract: Nguyen Nhac seized Qui Nhon in 1773, the Tay Son capital; Gia Dinh changed hands until 1783, when Nguyen Anh took refuge on Phu Quoc'),
        ('houhanshu86_ws', 'Fan Ye, Hou Hanshu (后汉书), ch. 86, 南蛮西南夷列传, read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/後漢書/卷86', DATE,
         'Read: Jianwu 16 (40), the Jiaozhi woman Zheng Ce and her sister Zheng Er rebelled; daughter of the Luo general of Miling; next year (43), fourth month, Ma Yuan beheaded them'),
        ('mingshi321_ws', 'Zhang Tingyu et al., Ming shi (明史), ch. 321, Foreign states 2: Annan (外國二·安南), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/明史/卷321', DATE,
         'Read (extracts): Gian Dinh made Taishang huang and Tran Quy Khoang emperor with the era Trung Quang; Quy Khoang taken in the Kim Lang mountains; Le Loi\'s rising in Thanh Hoa')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')
T_B = ('Evidence tier B (I4 v1.24): ', '证据等级B（I4 v1.24）：')

# ------------------------------------------------------------------ 1. polities: enwiki titles, founders
for pid, title, src in [(ED, 'Early Lý dynasty', W), (NGO, 'Ngô dynasty', 'enwiki;britannica_ngo_quyen'), (DINH, 'Đinh dynasty', W),
                        (ALE, 'Anterior Lê dynasty', 'enwiki;britannica_later_le'), (LY, 'Lý dynasty', W), (TRAN, 'Trần dynasty', W),
                        (HO, 'Hồ dynasty', W), (LE, 'Lê dynasty', 'enwiki;britannica_later_le'), (MAC, 'Mạc dynasty', W),
                        (TS, 'Tây Sơn dynasty', 'enwiki;vnlaw_tayson'), (NG, 'Nguyễn dynasty', 'enwiki;ebsco_vn_civil_wars')]:
    d.set_polity(pid, enwiki=title, source=src)
d.set_polity(NG, founder_en='Nguyễn Hoàng', founder_zh='阮潢', source='enwiki;ebsco_vn_civil_wars')

# ------------------------------------------------------------------ 2. adds (S128 screening)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='VNM'):
    pid = d.add_polity(fields={'region_id': SEA, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

AUL = newp('aulac', tier='B', fields={'name_en': 'Âu Lạc', 'name_zh': '瓯雒', 'enwiki': 'Âu Lạc', 'founder_en': 'An Dương Vương', 'founder_zh': '安阳王'},
    spans=[{'start': -257, 'end': -179, 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki',
            'note_en': 'S3-G02-B4 (S132): the kingdom of Thục Phán (An Dương Vương), who united the Âu Việt and Lạc Việt and built the citadel of Cổ Loa in the Red River delta; conquered by Zhao Tuo of Nanyue (179 BCE in the Đại Việt sử ký toàn thư). Other traditions give 257–208 or 208–179 BCE (enwiki "Âu Lạc"). The founder is a narrative tradition about a possibly historical ruler (I4 v1.16), supported by the 3rd-century BCE ramparts of Cổ Loa, so the traditional start is kept as circa and disputed. ' + T_B[0] + 'no contemporary record: the Shiji mentions only that Zhao Tuo bribed and menaced the "Luo" into submission after 180 BCE; King An Dương appears first in the Jiaozhou waiyu ji (4th century, quoted in the Shuijing zhu) and in the Vietnamese chronicles.',
            'note_zh': 'S3-G02-B4（S132）：蜀泮（安阳王）之国，合瓯越与雒越，筑古螺城于红河三角洲；为南越赵佗所灭（《大越史记全书》作前179年）。另有前257—前208年、前208—前179年之说（英文维基“瓯雒”）。开国者为关于可能真实之君主之叙事传统（I4 v1.16），有前3世纪之古螺城垣为佐证，故传统起始年保留为“约”并标争议。' + T_B[1] + '无同时代记载：《史记》仅言前180年后赵佗以兵威财物役属“骆”；安阳王首见于《交州外域记》（4世纪，《水经注》所引）及越南史书。'}],
    phases=[P(-257, -179, 'Kingdom of An Dương Vương', '安阳王之国',
              'Long phase: no datable turning point. From the conquest of Văn Lang by Thục Phán (c. 257 BCE): the Cổ Loa citadel with its three ramparts and the crossbow army of the legend, until Nanyue\'s conquest (179 BCE).',
              '长阶段：无可确定年份之转折点。自蜀泮灭文郎（约前257年）起：三重城垣之古螺城与传说中之神弩军，至南越征服（前179年）止。')],
    src=W, reason='S3-G02-B4 (S132): S128 C002 add (tier B, traditional start kept under I4 v1.16)')

TRU = newp('trung', fields={'name_en': 'Trưng sisters\' kingdom', 'name_zh': '征氏姐妹王国', 'enwiki': 'Trưng sisters', 'founder_en': 'Trưng Trắc', 'founder_zh': '征侧'},
    spans=[{'start': 40, 'end': 43, 'certainty': 'certain', 'source': 'enwiki;houhanshu86_ws;houhanshu1_ws;britannica_trung',
            'note_en': 'S3-G02-B4 (S132): the state proclaimed by Trưng Trắc and her sister Trưng Nhị after their rising against the Han in the second month of Jianwu 16 (40): Jiuzhen, Rinan and Hepu joined, 65 towns were taken and Trưng Trắc "set herself up as queen" (Hou Hanshu ch. 86), with her court at Mê Linh; Britannica: "an independent state (of unknown name) extending from southern China to the present site of Hue". Ends with Ma Yuan\'s victory and the beheading of the sisters (fourth month of 43). ' + T_A[0] + 'the Han court\'s record of the rising and of Ma Yuan\'s campaign in the annals of Emperor Guangwu (Hou Hanshu ch. 1b, from the Dongguan Hanji compiled from the reign\'s own records), within the polity\'s years.',
            'note_zh': 'S3-G02-B4（S132）：征侧与其妹征贰于建武十六年（40年）二月起兵反汉后所建之国：九真、日南、合浦响应，凡略六十五城，征侧“自立为王”（《后汉书》卷86），都麊泠；大英百科：“一个（名称不详之）独立国家，自华南延至今顺化”。以马援破交阯、斩二征（43年四月）而终。' + T_A[1] + '汉廷于光武帝纪所载之起事与马援出征（《后汉书》卷1下，本于据当朝记录所修之《东观汉记》），在政权存续期内。'}],
    phases=[P(40, 43, 'Reign of the Trưng sisters', '二征之治',
              'From the rising of the second month of 40: Queen Trưng Trắc\'s court at Mê Linh over the 65 towns of Jiaozhi, Jiuzhen, Rinan and Hepu, until Ma Yuan\'s reconquest (42–43).',
              '自40年二月起兵起：征王都麊泠，领交阯、九真、日南、合浦六十五城，至马援再征服（42—43年）止。')],
    src='enwiki;houhanshu86_ws;britannica_trung', reason='S3-G02-B4 (S132): S128 C003 add')

TH_NOTE1 = ('S3-G02-B4 (S132): the Tang circuit of Annan (Tĩnh Hải quân, 静海军) taken over by Khúc Thừa Dụ, a notable of Hồng Châu, who seized the protectorate seat at Đại La in 905 and was confirmed as jiedushi and chancellor by the Tang court (first month of 906); his son Khúc Hạo (907–917) and grandson Khúc Thừa Mỹ (917–930) held it with their own army and revenue under nominal Later Liang and Southern Han appointment, the court no longer able to appoint or remove them (I1, the S114 D4 rule). The Tang circuits filter (I6, 875–907) does not reach it: the Khúc held the circuit for 25 years, a region of its own beyond the canonical list, and after 907 it is tested singly. Ends when the Southern Han army took Đại La and carried off Khúc Thừa Mỹ (seventh month of 930). ' + T_A[0] + 'the Tang court\'s appointment of 906 (Xin Tangshu and Zizhi tongjian, from the court records).',
            'S3-G02-B4（S132）：唐安南（静海军）为洪州豪族曲承裕所据：905年取大罗都护府，翌年正月唐廷授以节度使、同平章事；其子曲颢（907—917年）、孙曲承美（917—930年）以本镇兵马财赋自守，名义上受后梁、南汉之命，朝廷已不能任免（I1，S114 D4规则）。唐藩镇筛选（I6，875—907年）不及于此：曲氏据镇二十五年，为典籍名录以外之自有一方，907年后单独检验。南汉军取大罗、执曲承美（930年七月）而止。' + T_A[1] + '906年唐廷之任命（《新唐书》《资治通鉴》，本于朝廷记录）。')
TH_NOTE2 = ('After a gap (930–931: Southern Han occupation under Li Jin), Dương Đình Nghệ, a general of the Khúc from Ái Châu, took Đại La with 3,000 men and expelled the Southern Han governors (931; Vietnam Law Magazine: "regained power from the Nam Han, and proclaimed himself Tiet Do Su"); he governed in his own right under nominal Southern Han recognition (EBSCO) until his assassination by his officer Kiều Công Tiễn (March 937). Kiều Công Tiễn called in the Southern Han and was killed by Ngô Quyền (938), who destroyed the Southern Han fleet at the Bạch Đằng and founded the Ngô kingdom (939). The circuit continues across its holders and the short occupation, as Lulong (gap 894–897) and Chengde (gap 818–821) do (S132 D2 a).',
            '经中断（930—931年：南汉李进占领）后，曲氏部将、爱州人杨廷艺以三千人取大罗，逐南汉官吏（931年；《越南法律》杂志：“自南汉手中夺回政权，自称节度使”）；名义受南汉承认而自行其政（EBSCO），至937年三月为部将矫公羡所弑。矫公羡引南汉兵，为吴权所杀（938年），吴权于白藤江破南汉水军，建吴国（939年）。藩镇之统跨越诸主与短期占领而延续，同卢龙（894—897年中断）、成德（818—821年中断）之例（S132 D2 a）。')
TH_PH = [P(905, 930, 'Khúc family', '曲氏',
           'From Khúc Thừa Dụ\'s seizure of the protectorate seat (905): three generations of hereditary jiedushi with Khúc Hạo\'s reforms of taxes and districts (Toàn thư), until the Southern Han invasion (930).',
           '自曲承裕取都护府（905年）起：三代世袭节度使，曲颢整顿赋税与州县（《全书》），至南汉入侵（930年）止。')]
TH_PH2 = [P(931, 937, 'Dương Đình Nghệ', '杨廷艺',
            'Short phase: a span after a gap (Ph2 c) or a new house (Ph2 b). From Dương Đình Nghệ\'s capture of Đại La (931): the circuit restored under his rule as jiedushi, until his assassination (937).',
            '短阶段：中断后之时段（Ph2 c）或新统治家族（Ph2 b）。自杨廷艺取大罗（931年）起：其以节度使治镇，至遇弑（937年）止。'),
          P(937, 938, 'Kiều Công Tiễn', '矫公羡',
            'Short phase: a change of ruling house (Ph2 b). From Kiều Công Tiễn\'s murder of Dương Đình Nghệ (937), until his death at the hands of Ngô Quyền (938).',
            '短阶段：统治家族更替（Ph2 b）。自矫公羡弑杨廷艺（937年）起，至为吴权所杀（938年）止。')]
if SW['D2'] == 'a':
    THQ = newp('tinhhai', fields={'name_en': 'Tĩnh Hải quân', 'name_zh': '静海军', 'enwiki': 'Tĩnh Hải quân', 'founder_en': 'Khúc Thừa Dụ', 'founder_zh': '曲承裕'},
        spans=[{'start': 905, 'end': 930, 'certainty': 'probable', 'source': 'enwiki;britannica_khuc;vnlaw_10c', 'note_en': TH_NOTE1[0], 'note_zh': TH_NOTE1[1]},
               {'start': 931, 'end': 938, 'certainty': 'probable', 'source': 'enwiki;vnlaw_10c;ebsco_ngo_quyen', 'note_en': TH_NOTE2[0], 'note_zh': TH_NOTE2[1]}],
        phases=TH_PH + TH_PH2, src='enwiki;britannica_khuc;vnlaw_10c', reason='S3-G02-B4 (S132) D2 a: S128 C034 add, one polity with a gap')
    THD = None
else:
    THQ = newp('tinhhai', fields={'name_en': 'Tĩnh Hải quân', 'name_zh': '静海军', 'qualifier_en': 'Khúc', 'qualifier_zh': '曲氏', 'enwiki': 'Tĩnh Hải quân', 'founder_en': 'Khúc Thừa Dụ', 'founder_zh': '曲承裕'},
        spans=[{'start': 905, 'end': 930, 'certainty': 'probable', 'source': 'enwiki;britannica_khuc;vnlaw_10c', 'note_en': TH_NOTE1[0], 'note_zh': TH_NOTE1[1]}],
        phases=TH_PH, src='enwiki;britannica_khuc;vnlaw_10c', reason='S3-G02-B4 (S132) D2 b: S128 C034 add, the Khúc period')
    THD = newp('tinhhai_duong', fields={'name_en': 'Tĩnh Hải quân', 'name_zh': '静海军', 'qualifier_en': 'Dương', 'qualifier_zh': '杨氏', 'founder_en': 'Dương Đình Nghệ', 'founder_zh': '杨廷艺'},
        spans=[{'start': 931, 'end': 938, 'certainty': 'probable', 'source': 'enwiki;vnlaw_10c;ebsco_ngo_quyen',
                'note_en': 'S3-G02-B4 (S132) D2 b: a new polity under §3.3 criterion 1 (Dương Đình Nghệ is the Khúc\'s general, not their heir). After the Southern Han occupation (930–931), Dương Đình Nghệ of Ái Châu took Đại La with 3,000 men and expelled the Southern Han governors (931; Vietnam Law Magazine), governed in his own right under nominal Southern Han recognition (EBSCO) and was assassinated by his officer Kiều Công Tiễn (March 937), who was killed by Ngô Quyền (938). ' + T_A[0] + 'the Southern Han records of his expulsion of their governors (931).',
                'note_zh': 'S3-G02-B4（S132）D2 b：依§3.3第1条另为一政权（杨廷艺为曲氏部将而非其继承人）。爱州人杨廷艺以三千人取大罗，逐南汉官吏（931年），名义受南汉承认而自行其政，至937年三月为部将矫公羡所弑；矫公羡为吴权所杀（938年）。' + T_A[1] + '南汉所记其逐南汉官吏之事（931年）。'}],
        phases=TH_PH2, src='enwiki;vnlaw_10c;ebsco_ngo_quyen', reason='S3-G02-B4 (S132) D2 b: the Dương period as its own polity')

if SW['D5'] == 'a':
    HAT = newp('hatien', codes='VNM;KHM', fields={'name_en': 'Principality of Hà Tiên', 'name_zh': '河仙镇', 'enwiki': 'Principality of Hà Tiên', 'founder_en': 'Mạc Cửu', 'founder_zh': '鄚玖'},
        spans=[{'start': 1708, 'end': 1771, 'certainty': 'probable', 'source': 'enwiki;loc_vietnam',
                'note_en': 'S3-G02-B4 (S132) D5 a: the port principality of the Cantonese Ming loyalist Mạc Cửu at Hà Tiên (Banteay Meas) on the Gulf of Siam, at first under Cambodia; after a Siamese raid he placed himself under the Nguyễn lords (1707–1708; enwiki 1707), who made him a commander (tổng binh) and confirmed his son Mạc Thiên Tứ (1736). Hà Tiên kept its own succession, army and external action (it defeated a Cambodian invasion in 1739, set up Outey II in Cambodia in 1758, sheltered the Ayutthaya princes and fought Taksin, 1767–1771), so it passes I5 V1–V3 as a vassal. Ends when Taksin\'s army devastated Hà Tiên (1771) and Mạc Thiên Tứ fled to Trấn Giang. Nominally continued until 1832: Mạc Thiên Tứ returned under the Nguyễn until 1777, and his successors (from 1789) were appointed by Siam or the Nguyễn (I5 V1) until the annexation of 1832. ' + T_A[0] + 'the Nguyễn appointment of Mạc Cửu (1708) and his own inscriptions and the Qing and Japanese trade records of the port.',
                'note_zh': 'S3-G02-B4（S132）D5 a：粤籍明遗民鄚玖于暹罗湾河仙（班迭密）所建港口公国，初属柬埔寨；暹罗来袭后归附阮主（1707—1708年；英文维基作1707年），阮主授以总兵，并承认其子鄚天赐（1736年）。河仙自主继承、自有军队并自主对外（1739年败柬埔寨入侵，1758年立柬埔寨匿螉润，收留阿瑜陀耶王子并与郑信交战，1767—1771年），故作为藩属合于I5 V1—V3。郑信军荡平河仙（1771年），鄚天赐走镇江而止。名义上延续至1832年：鄚天赐在阮主下复归至1777年，其后继者（1789年起）由暹罗或阮朝任命（I5 V1），至1832年并入。' + T_A[1] + '阮主任命鄚玖（1708年）及其本人碑刻、清朝与日本所记之港口贸易。'}],
        phases=[P(1708, 1736, 'Mạc Cửu', '鄚玖',
                  'From Mạc Cửu\'s submission to the Nguyễn lords (1708): the Chinese port at Hà Tiên with its casino, mint and trade to Japan and Batavia.',
                  '自鄚玖归附阮主（1708年）起：河仙之华人港口，设赌场、铸钱，贸易远至日本与巴达维亚。'),
                P(1736, 1771, 'Mạc Thiên Tứ', '鄚天赐',
                  'From Mạc Thiên Tứ\'s succession (1736): the Chiêu Anh Các literary society, the wars with Cambodia and Siam, until Taksin\'s capture of Hà Tiên (1771).',
                  '自鄚天赐继位（1736年）起：招英阁诗社，与柬埔寨、暹罗之战，至郑信取河仙（1771年）止。')],
        src='enwiki;loc_vietnam', reason='S3-G02-B4 (S132) D5 a: S128 C117 tested, passes I5 V1–V3')
else:
    HAT = None

if SW['D6'] == 'b':
    PHU = newp('phung', tier='B', fields={'name_en': 'Annan', 'name_zh': '安南', 'qualifier_en': 'Phùng Hưng', 'qualifier_zh': '冯兴', 'enwiki': 'Phùng Hưng', 'founder_en': 'Phùng Hưng', 'founder_zh': '冯兴'},
        spans=[{'start': 779, 'end': 791, 'start_precision': 'circa', 'certainty': 'disputed', 'source': W,
                'note_en': 'S3-G02-B4 (S132) D6 b: Phùng Hưng of Đường Lâm, who rose in the Đại Lịch era and held the Annan protectorate seat at Tống Bình after the death of the governor Cao Chính Bình; his son Phùng An submitted to the Tang governor Zhao Chang (791). The years follow the Toàn thư tradition; the Tang records name only Du Yinghan\'s rising of 791. ' + T_B[0] + 'the Tang histories do not name Phùng Hưng; he is known from the Vietnamese chronicles.',
                'note_zh': 'S3-G02-B4（S132）D6 b：唐林人冯兴，大历间起兵，都护高正平死后据宋平都护府；其子冯安降唐都护赵昌（791年）。年代据《全书》传统；唐代史籍仅载791年杜英翰之乱。' + T_B[1] + '唐史不载冯兴，见于越南史书。'}],
        phases=[P(779, 791, 'Phùng Hưng at Tống Bình', '冯兴据宋平',
                  'Whole polity: from Phùng Hưng\'s rising, until Phùng An\'s submission to the Tang (791).', '全时段：自冯兴起兵，至冯安降唐（791年）止。')],
        src=W, reason='S3-G02-B4 (S132) D6 b: S128 C036 added')
else:
    PHU = None

# ------------------------------------------------------------------ 3. names
NAMES = [
    (ED, 'official', 'Vạn Xuân', '万春', 544, 602, 'State name proclaimed by Lý Bí (544), "Myriad Spring"', '李贲所建国号（544年），意为“万春”'),
    (NGO, 'official', 'Tĩnh Hải quân', '静海军', 939, 965, 'The circuit name kept under the Ngô kings (enwiki "officially Tĩnh Hải quân")', '吴王时仍沿用之镇名（英文维基：“正式名称为静海军”）'),
    (DINH, 'official', 'Đại Cồ Việt', '大瞿越', 968, 980, 'State name adopted by Đinh Bộ Lĩnh (968)', '丁部领所定国号（968年）'),
    (ALE, 'official', 'Đại Cồ Việt', '大瞿越', 980, 1009, 'State name', '国号'),
    (TRAN, 'official', 'Đại Việt', '大越', 1225, 1400, 'State name', '国号'),
    (TRAN, 'official', 'Đại Việt', '大越', 1407, 1413, 'State name kept by the Later Trần emperors', '后陈二帝沿用之国号'),
    (TRAN, 'alternative', 'Annan', '安南', '', '', 'Name in the Song, Yuan and Ming records (the "Kingdom of Annan")', '宋、元、明史籍之称（“安南国”）'),
    (LY, 'alternative', 'Annan', '安南', '', '', 'Name in the Song records (the Song invested Lý Anh Tông as "King of Annan" in 1164)', '宋代史籍之称（1164年宋封李英宗为“安南国王”）'),
    (HO, 'official', 'Đại Ngu', '大虞', 1400, 1407, 'State name adopted by Hồ Quý Ly (1400)', '胡季犛所定国号（1400年）'),
    (LE, 'official', 'Đại Việt', '大越', 1428, 1527, 'State name', '国号'),
    (LE, 'official', 'Đại Việt', '大越', 1533, 1789, 'State name of the Revival Lê', '黎中兴之国号'),
    (MAC, 'official', 'Đại Việt', '大越', 1527, 1677, 'State name', '国号'),
    (MAC, 'alternative', 'Annan Commandery', '安南都统使司', 1540, 1592, 'The Ming downgraded Annan to a "commandery" (都统使司) at Mạc Đăng Dung\'s submission (1540–1541)', '莫登庸降明（1540—1541年）后明降安南为都统使司'),
    (TS, 'official', 'Đại Việt', '大越', 1778, 1802, 'State name', '国号'),
    (NG, 'official', 'Đại Việt', '大越', 1600, 1785, 'The lords ruled their realm as part of Đại Việt under the Lê emperors, whose era names they used; Nguyễn Phúc Chu\'s seal of 1709 reads 大越國阮主永鎮之寶 ("seal of the Nguyễn lord of the state of Đại Việt, guarding for ever")', '阮主奉黎帝年号，以其地为大越之一部；阮福淍1709年所铸印文为“大越國阮主永鎮之寶”'),
    (NG, 'official', 'Đại Việt', '大越', 1787, 1804, 'Kept by Nguyễn Ánh and, as emperor, until the Qing granted the name Việt Nam (1804)', '阮映沿用，称帝后至清廷赐名“越南”（1804年）'),
    (NG, 'historiographic', 'Đàng Trong', '塘中', 1600, 1777, 'The southern realm of the Nguyễn lords ("Inner Realm"), as against the Trịnh\'s Đàng Ngoài', '阮主之南方疆域（“内路”），与郑主之塘外相对'),
    (NG, 'alternative', 'Quảng Nam Quốc', '广南国', 1600, 1777, 'Name of the lords\' realm in their diplomacy, e.g. the letters to the Tokugawa (Kingdom of Quảng Nam)', '阮主外交（如致德川幕府国书）中之国名（广南国）'),
    (NG, 'alternative', 'Cochinchina', '交趾支那', 1600, 1777, 'European name of the lords\' realm (Portuguese Cochinchina)', '欧洲人对阮主疆域之称呼（葡语交趾支那）'),
    (NG, 'historiographic', 'Nguyễn lords', '阮主', 1600, 1785, 'The house as lords (chúa) and from 1744 kings (vương), before the imperial title', '称帝以前作为“主”（1744年起称“王”）之阮氏'),
    (NG, 'historiographic', 'Nguyễn lords', '阮主', 1787, 1802, 'Nguyễn Ánh as Nguyễn vương, before the imperial title', '称帝以前之阮王阮映'),
    (NG, 'historiographic', 'Nguyễn dynasty', '阮朝', 1802, 1883, 'The conventional dynasty, from Gia Long\'s enthronement; the label covers the whole polity from c. 1600 (R6)', '通称之阮朝，自嘉隆帝即位起；本标签涵盖自约1600年起之整个政权（R6）'),
]
if HAT:
    NAMES.append((HAT, 'alternative', 'Bantaimas', '本底', '', '', 'European and Chinese forms of Banteay Meas (Ponthiamas, Bendi, Gangkou)', '班迭密之欧洲与汉文译名（Ponthiamas、本底、港口）'))
if THQ:
    NAMES.append((THQ, 'alternative', 'Jinghai Circuit', '静海军节度', '', '', 'English form of the circuit\'s name; the Tang protectorate was Annan', '镇名之英译；唐代都护府名安南'))
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 4. spans
d.set_span(ED, 1, source='enwiki;britannica_vn_chinese',
           note_en='From Lý Bí\'s proclamation as Emperor of Nam Việt with the state name Vạn Xuân (first month of 544, after expelling the Liang governor Xiao Zi in 541) to the surrender of Lý Phật Tử to the Sui general Liu Fang (602). The Liang under Chen Baxian took Long Biên in 545–546, but Lý Bí, then Triệu Quang Phục from the Dạ Trạch marsh, kept the war and territory going and retook the capital in 550 (losing the capital while holding territory is not a gap, §3.3a); the Chen dynasty kept nominal governors in Jiaozhou. ' + T_A[0] + 'the Liang court\'s record of Li Ben\'s rising and proclamation (Liang shu ch. 3, from the court annals), within the first half.',
           note_zh='自李贲称南越帝、建国号万春（544年正月，此前于541年逐梁刺史萧谘）至李佛子降隋将刘方（602年）。梁将陈霸先于545—546年取龙编，然李贲及其后赵光复自夜泽坚持作战、保有土地，并于550年收复都城（失都城而仍保有土地不构成中断，§3.3a）；陈朝于交州仅置名义刺史。' + T_A[1] + '梁廷所记李贲起兵称帝（《梁书》卷3，本于朝廷起居），在前半期。')
d.set_span(NGO, 1, source='enwiki;britannica_ngo_quyen;britannica_vn_chinese',
           note_en='From Ngô Quyền\'s proclamation as king at Cổ Loa (939), after his victory over the Southern Han fleet at the Bạch Đằng (938), to the death of Ngô Xương Văn (965); the Ngô heirs then held only a district or two among the Twelve Warlords (X0285) until Đinh Bộ Lĩnh\'s unification (968). A separate polity from Tĩnh Hải quân (R2 internal: historiography treats the Ngô as the first independent dynasty, Britannica "the restoration of Vietnamese independence" in 939). Dương Tam Kha\'s usurpation (944–950) is a phase. ' + T_A[0] + 'the Southern Han and Song records of the Ngô kings (Xin Wudai shi ch. 65), within the first half.',
           note_zh='自吴权于白藤江破南汉水军（938年）后称王于古螺（939年）至吴昌文死（965年）；吴氏后人其后仅于十二使君中据一二州县（X0285），至丁部领统一（968年）。与静海军各为一政权（R2内部更替：史学以吴朝为首个独立王朝，大英百科称939年“恢复越南独立”）。杨三哥篡位（944—950年）为一阶段。' + T_A[1] + '南汉与宋代所记吴王事（《新五代史》卷65），在前半期。')
d.set_span(DINH, 1, source=W,
           note_en='From Đinh Bộ Lĩnh\'s defeat of the Twelve Warlords and proclamation as emperor of Đại Cồ Việt at Hoa Lư (968) to the abdication of Đinh Toàn in favour of Lê Hoàn (980); the Song invested Đinh Bộ Lĩnh as King of Jiaozhi Commandery (973) and Annan (975). ' + T_A[0] + 'the Song records of the investiture (Song shi ch. 488), within the first half.',
           note_zh='自丁部领平十二使君、于华闾称大瞿越皇帝（968年）至丁璿禅位于黎桓（980年）；宋封丁部领为交趾郡王（973年）、安南（975年）。' + T_A[1] + '宋所记册封（《宋史》卷488），在前半期。')
d.set_span(ALE, 1, source='enwiki;britannica_later_le',
           note_en='From the enthronement of the commander Lê Hoàn in place of the child Đinh Toàn (980), on the eve of the Song invasion that he defeated (981), to the death of Lê Long Đĩnh and the accession of Lý Công Uẩn (1009). R2 internal takeover, a separate polity because historiography treats the Anterior Lê as a dynasty of its own (standards §3.1 example). ' + T_A[0] + 'the Song records of the war of 981 and of Lê Hoàn\'s investiture (993), within the first half.',
           note_zh='自将军黎桓代幼主丁璿即位（980年）、旋于981年击败宋军，至黎龙铤死、李公蕴即位（1009年）。R2内部更替，因史学视前黎为独立王朝而另为一政权（标准§3.1示例）。' + T_A[1] + '宋所记981年之战与黎桓受封（993年），在前半期。')
d.set_span(LY, 1, source=W,
           note_en='From the accession of the palace commander Lý Công Uẩn after the death of Lê Long Đĩnh (late 1009) to the abdication of the empress Lý Chiêu Hoàng in favour of her husband Trần Cảnh (1225), arranged by Trần Thủ Độ. ' + T_A[0] + 'the Song records of Lý Công Uẩn (Song shi ch. 488) and the Lý inscriptions, within the first half.',
           note_zh='自殿前指挥使李公蕴于黎龙铤死后即位（1009年末）至女帝李昭皇在陈守度安排下禅位于其夫陈煚（1225年）。' + T_A[1] + '宋所记李公蕴事（《宋史》卷488）及李朝碑刻，在前半期。')
d.set_span(TRAN, 1, source=W,
           note_en='From Lý Chiêu Hoàng\'s abdication in favour of Trần Cảnh (1225) to the abdication of the child emperor Trần Thiếu Đế in favour of his grandfather Hồ Quý Ly (1400). The Trần defeated the Mongol invasions of 1258, 1285 and 1287–1288. ' + T_A[0] + 'the Song and Yuan records and the Trần court\'s own inscriptions, within the first half.',
           note_zh='自李昭皇禅位于陈煚（1225年）至幼帝陈少帝禅位于其外祖胡季犛（1400年）。陈朝三败蒙古入侵（1258、1285、1287—1288年）。' + T_A[1] + '宋元史籍及陈朝碑刻，在前半期。')
d.set_span(HO, 1, source=W,
           note_en='From Hồ Quý Ly\'s seizure of the throne and the new state name Đại Ngu (1400) to the Ming conquest, the capture of Hồ Quý Ly and Hồ Hán Thương (sixth month of 1407) and the annexation of the country as the province of Jiaozhi. ' + T_A[0] + 'the Ming records of the Hồ embassies (Ming shi ch. 321), within the polity\'s years.',
           note_zh='自胡季犛篡位、改国号大虞（1400年）至明军征服、执胡季犛与胡汉苍（1407年六月），以其地为交阯布政司。' + T_A[1] + '明所记胡氏遣使（《明史》卷321），在政权存续期内。')
LE_START = 1424 if SW['D1'] == 'a' else 1428
d.set_span(LE, 1, start=LE_START, start_precision='', source='enwiki;britannica_le_loi;britannica_later_le',
           note_en=(('From Lê Lợi\'s capture of Nghệ An (1424–1425; Britannica: "took that centre in 1424–25, then captured Hanoi the following year"), the first territory his Lam Sơn regime held and governed, after six years of guerrilla war (S132 D1 a, I3 case note); he took the Red River delta in 1426–1427, made the Ming withdraw by the oath of Đông Quan (December 1427) and was enthroned as emperor in 1428 (an elevation, v1.19). Nominal start: 1418 (Lê Lợi proclaimed himself Bình Định vương at Lam Sơn on 7 February 1418 without holding territory for long; I3 case note). '
                     if SW['D1'] == 'a' else
                     'From Lê Lợi\'s enthronement as emperor (1428), after the Lam Sơn uprising (1418–1427) and the Ming withdrawal by the oath of Đông Quan (December 1427) (S132 D1 b, the conventional date). ')
                    + 'Ends with Mạc Đăng Dung\'s usurpation (1527). ' + T_A[0] + 'the Ming records of Lê Lợi\'s rising and of the negotiations (Ming shi ch. 321, Ming shilu), within the first half.'),
           note_zh=(('自黎利取乂安（1424—1425年；大英百科：“1424—25年取该地，翌年取河内”）起，此为其蓝山政权首次据有并治理之土地，此前已游击作战六年（S132 D1 a，I3案例说明）；1426—1427年取红河三角洲，以东关盟约（1427年12月）使明军撤出，1428年即帝位（尊号提升，v1.19）。名义起始：1418年（黎利于1418年2月7日在蓝山自称平定王，未能长期保有土地；I3案例说明）。'
                     if SW['D1'] == 'a' else
                     '自黎利即帝位（1428年），此前有蓝山起义（1418—1427年）与东关盟约后明军撤出（1427年12月）（S132 D1 b，通行年代）。')
                    + '以莫登庸篡位（1527年）而止。' + T_A[1] + '明所记黎利起兵与和议（《明史》卷321、《明实录》），在前半期。'))
d.set_span(LE, 2, source='enwiki;britannica_later_le',
           note_en='After a gap (1527–1533: Mạc Đăng Dung usurped the throne), Revival Lê: Lê Ninh (Lê Trang Tông), son of Lê Chiêu Tông, enthroned by Nguyễn Kim in the border district of Sầm Châu given by Lan Xang (1533), with its own army and court; Thanh Hóa and Nghệ An were taken from the Mạc by 1543 and Thăng Long in 1592 (§3.3: the legal heir of the same house). From 1545 the Trịnh lords held effective power (effective_ruler rows; gov.mon.dual). Ends when Lê Chiêu Thống fled to the Qing (1789) after Quang Trung\'s victory at Ngọc Hồi–Đống Đa; nominally continued until 1793 (his death in Beijing).',
           note_zh='经中断（1527—1533年：莫登庸篡位）后，为黎中兴：阮淦于南掌所予之岑州边地立黎昭宗之子黎宁（黎庄宗，1533年），自有军队与朝廷；1543年前自莫氏手中取清化、乂安，1592年取昇龙（§3.3：同一王室之合法继承人）。1545年起郑主掌实权（effective_ruler行；gov.mon.dual）。光中帝于玉回—栋多获胜后黎愍帝逃奔清朝（1789年）而止；名义上延续至1793年（其卒于北京）。')
d.set_span(MAC, 1, source=W, certainty='probable',
           note_en='From Mạc Đăng Dung\'s usurpation of the Lê throne (1527) to the Trịnh conquest of Cao Bằng (1677). Mạc Đăng Dung submitted to the Ming at the Nam Quan pass (1540–1541): the Ming downgraded Annan to a commandery with him as commander (都统使), a nominal tributary status that left the Mạc their own army, revenue and succession (I1). The Mạc lost Thăng Long in 1592 and ruled Cao Bằng under Ming and Qing protection until 1677 (§3.3a: territory held without a gap); they gave up the imperial title to the Lê court in 1627 and took it again later. ' + T_A[0] + 'the Ming records of the usurpation and submission (Ming shi ch. 321), within the first half.',
           note_zh='自莫登庸篡黎（1527年）至郑主取高平（1677年）。莫登庸于镇南关降明（1540—1541年）：明降安南为都统使司，以其为都统使，仅为名义上之朝贡地位，莫氏仍自有军队、财赋与继承（I1）。莫氏1592年失昇龙，后在明清庇护下据高平至1677年（§3.3a：保有土地，无中断）；1627年向黎廷放弃帝号，后又复称。' + T_A[1] + '明所记篡位与投降（《明史》卷321），在前半期。')
TS_START = 1776 if SW['D1'] == 'a' else 1778
d.set_span(TS, 1, start=TS_START, source='enwiki;vnlaw_tayson;ebsco_vn_civil_wars;loc_vietnam',
           note_en=(('From Nguyễn Nhạc\'s proclamation as Tây Sơn vương (March 1776), with a royal seal and the Đồ Bàn citadel, holding Quy Nhơn since 1773 (Library of Congress; Vietnam Law Magazine; S132 D1 a, I3); emperor Thái Đức in 1778 (an elevation, v1.19). Nominal start: 1771 (the rising at Tây Sơn). '
                     if SW['D1'] == 'a' else
                     'From Nguyễn Nhạc\'s proclamation as emperor Thái Đức at Quy Nhơn (1778) (S132 D1 b, the conventional date); he had styled himself Tây Sơn vương in 1776 and held Quy Nhơn since 1773. ')
                    + 'From 1787 the three brothers divided the realm (Nhạc as central emperor at Quy Nhơn, Huệ in the north as Quang Trung from 1788, Lữ in Gia Định); one polity, as they shared the house and the state. Ends with Nguyễn Ánh\'s capture of Thăng Long and of Cảnh Thịnh (1802). ' + T_A[0] + 'the Qing records of the Tây Sơn (Qing recognition of Quang Trung, 1789), within the first half.'),
           note_zh=(('自阮岳称西山王（1776年3月）、铸王印、筑阇槃城起，其自1773年据归仁（美国国会图书馆；《越南法律》杂志；S132 D1 a，I3）；1778年称泰德帝（尊号提升，v1.19）。名义起始：1771年（西山起兵）。'
                     if SW['D1'] == 'a' else
                     '自阮岳于归仁称泰德帝（1778年）起（S132 D1 b，通行年代）；其1776年已称西山王，自1773年据归仁。')
                    + '1787年起三兄弟分治（阮岳为中央皇帝居归仁，阮惠1788年起以光中帝治北方，阮侣据嘉定）；同一王室与国家，计为一个政权。以阮映取昇龙、执景盛帝（1802年）而终。' + T_A[1] + '清朝所记西山事（1789年清廷承认光中帝），在前半期。'))
# Nguyễn (R6 b; D4)
NG1 = ('S3-G02-B4 (S132), standards v1.42 R6 b: the Nguyễn lords\' realm (Đàng Trong) as the earlier span of the Nguyễn polity. Nguyễn Hoàng, governor of Thuận Hóa from 1558, returned from the north in 1600, refused to recognise Lê Kính Tông, took the title Hữu vương and ruled the south on his own (I1; the house held its own administration, army and revenue under nominal Lê suzerainty); open war with the Trịnh from 1627. '
       + ('The lords Nguyễn Phúc Thuần and Nguyễn Phúc Dương were killed by the Tây Sơn in 1777, but their nephew Nguyễn Ánh retook Gia Định when the Tây Sơn army left late in 1777 (EBSCO; enwiki "Nguyễn lords": Gia Định a capital in 1777), governed as regent (đại nguyên súy) and took the title Nguyễn vương in 1780: the interruption is under a year and not a gap (§3.3a; S132 D4 a, standards v1.43). The span ends with his defeat at Rạch Gầm–Xoài Mút (19 January 1785) and his flight to Bangkok. '
          if SW['D4'] == 'a' else
          'The span ends with the Tây Sơn capture of Gia Định and the death of the lords Nguyễn Phúc Thuần and Nguyễn Phúc Dương (1777) (S132 D4 b, the R6 case text). '),
       'S3-G02-B4（S132），标准v1.42 R6 b：阮主之疆域（塘中）作为阮朝政权之早期时段。阮潢自1558年镇守顺化，1600年自北方返回，不认黎敬宗，自称右王，独治南方（I1；阮氏在名义上奉黎之下自有行政、军队与财赋）；1627年起与郑氏公开交战。'
       + ('阮主阮福淳、阮福旸于1777年为西山所杀，然其侄阮映于西山军1777年末撤离时收复嘉定（EBSCO；英文维基“阮主”：1777年嘉定为都城），以大元帅摄国政，1780年称阮王：中断不足一年，不构成中断（§3.3a；S132 D4 a，标准v1.43）。本时段以其败于𤅶涔—吹蛑（1785年1月19日）、逃往曼谷而止。'
          if SW['D4'] == 'a' else
          '本时段以西山取嘉定、阮主阮福淳与阮福旸死（1777年）而止（S132 D4 b，R6案例原文）。'))
d.set_span(NG, 1, start=1600, start_precision='circa', source='enwiki;ebsco_vn_civil_wars;loc_vietnam',
           note_en=NG1[0] + 'Label: the conventional "Nguyễn dynasty" / 阮朝（大南） covers the whole polity, the latest official name standing for it as no name covers two-thirds of its years (§8 rule 2); the official names by period are Đại Việt (the lords, under the Lê, to 1804), Việt Nam (1804–1839) and Đại Nam (1839–1883). Nominal start: 1558 (Nguyễn Hoàng\'s appointment to Thuận Hóa as a Lê governor). ' + T_A[0] + 'the lords\' letters to the Tokugawa shogunate (from 1601) and the Dutch and Portuguese records, within the first half.',
           note_zh=NG1[1] + '标签：通称“阮朝”/阮朝（大南）涵盖整个政权，因无一名称覆盖其三分之二年份，以最后之正式国号代表（§8第2条）；各期正式国号为大越（阮主奉黎，至1804年）、越南（1804—1839年）、大南（1839—1883年）。名义起始：1558年（阮潢以黎朝镇守受命顺化）。' + T_A[1] + '阮主致德川幕府之国书（1601年起）及荷兰、葡萄牙记载，在前半期。')
NG_LATER = ('Nguyễn Ánh returned from Bangkok (mid-1787), took Long Xuyên and retook Gia Định (1 September 1788), and with French officers and a modern fleet defeated the Tây Sơn; he proclaimed himself emperor Gia Long at Phú Xuân (1802), an elevation without a new state form (v1.19, R6), and adopted the name Việt Nam (1804) and Đại Nam (1839). Ends with the Harmand Treaty (25 August 1883), which made Annam and Tonkin French protectorates (R7: foreign relations and a binding resident, I2 T1/T2); nominally continued until 1945 under the French protectorate (Bảo Đại abdicated 25 August 1945). Cochinchina was ceded in 1862 and 1874.',
            '阮映自曼谷返回（1787年中），取龙川，收复嘉定（1788年9月1日），借法国军官与新式水军击败西山；1802年于富春称嘉隆帝，为无新国家形式之尊号提升（v1.19，R6），1804年定国号越南，1839年改大南。以《癸未和约》（1883年8月25日）使安南、东京成为法国保护国而止（R7：对外关系与具约束力之驻扎官，I2 T1/T2）；名义上在法国保护下延续至1945年（保大帝1945年8月25日退位）。南圻于1862、1874年割让。')
if SW['D4'] == 'b':
    d.add_gap(NG, last_year=1777, resume_year=1780, source='enwiki;ebsco_vn_civil_wars', reason_en='S132 D4 b: the R6 case text',
              note_en='After a gap (1777–1780: the Tây Sơn conquest of Gia Định and the death of the lords; R6 case text), Nguyễn Ánh, nephew of Nguyễn Phúc Thuần, proclaimed himself Nguyễn vương at Gia Định (1780) and held the Mekong delta until his defeat at Rạch Gầm–Xoài Mút (19 January 1785) and his flight to Bangkok.',
              note_zh='经中断（1777—1780年：西山取嘉定、阮主遇害；R6案例原文）后，阮福淳之侄阮映于嘉定自称阮王（1780年），据湄公河三角洲，至败于𤅶涔—吹蛑（1785年1月19日）、逃往曼谷而止。')
d.add_gap(NG, last_year=1785, resume_year=1787, source='enwiki;ebsco_vn_civil_wars;loc_vietnam',
          reason_en='S132: Nguyễn Ánh in exile at Bangkok, January 1785 – 1787 (§3.3a)',
          note_en='After a gap (1785–1787: Nguyễn Ánh in exile at Bangkok, holding no territory; a government in exile does not continue the span, §3.3a), ' + NG_LATER[0],
          note_zh='经中断（1785—1787年：阮映流亡曼谷，未保有土地；流亡政府不延续时段，§3.3a）后，' + NG_LATER[1])

# Later Trần (D3)
LT_NOTE = ('the Trần princes\' resistance to the Ming: Trần Ngỗi, son of Trần Nghệ Tông, proclaimed himself emperor Giản Định (tenth month of 1407) and held Nghệ An and Hóa Châu; Trần Quý Khoáng, a grandson of Nghệ Tông, was made emperor Trùng Quang (1409) and held Nghệ An and Thuận Hóa with his own court until his forces were broken at the end of 1413 (captured 30 March 1414; Ming shi ch. 321).',
           '陈朝宗室抗明：陈艺宗之子陈頠自称简定帝（1407年十月），据乂安、化州；艺宗之孙陈季扩立为重光帝（1409年），据乂安、顺化，自有朝廷，至1413年末兵败（1414年3月30日被执；《明史》卷321）。')
if SW['D3'] == 'a':
    d.add_span(TRAN, start=1407, end=1413, certainty='probable', source='enwiki;mingshi321_ws',
               note_en='After a gap (1400–1407: the Hồ usurpation and the Ming conquest), ' + LT_NOTE[0] + ' A second span of the Trần (S132 D3 a, §3.3): the same house returns with the same title Đại Việt and the Trần order, after 7 years, and enwiki calls it "the continuous line of the Tran dynasty".',
               note_zh='经中断（1400—1407年：胡氏篡位与明朝征服）后，' + LT_NOTE[1] + '为陈朝之第二时段（S132 D3 a，§3.3）：同一王室以同一国号大越复立陈朝旧制，间隔7年，英文维基称之为“陈朝之延续”。',
               phase={'name_en': 'Later Trần', 'name_zh': '后陈',
                      'note_en': 'From Giản Định\'s proclamation (1407): two Trần emperors holding Nghệ An and Thuận Hóa against the Ming, until the fall of Trùng Quang (1413).',
                      'note_zh': '自简定帝称帝（1407年）起：陈朝二帝据乂安、顺化抗明，至重光帝败亡（1413年）止。'})
    LTR = None
else:
    LTR = newp('later_tran', fields={'name_en': 'Later Trần dynasty', 'name_zh': '后陈朝', 'enwiki': 'Later Trần dynasty', 'founder_en': 'Trần Ngỗi', 'founder_zh': '陈頠'},
        spans=[{'start': 1407, 'end': 1413, 'certainty': 'probable', 'source': 'enwiki;mingshi321_ws',
                'note_en': 'S3-G02-B4 (S132) D3 b: ' + LT_NOTE[0] + ' A polity of its own, restoration_of the Trần. ' + T_A[0] + 'the Ming records of the war (Ming shi ch. 321), within the polity\'s years.',
                'note_zh': 'S3-G02-B4（S132）D3 b：' + LT_NOTE[1] + '另为一政权，restoration_of陈朝。' + T_A[1] + '明所记战事（《明史》卷321），在政权存续期内。'}],
        phases=[P(1407, 1413, 'Later Trần', '后陈',
                  'Whole polity: from Giản Định\'s proclamation (1407), until the fall of Trùng Quang (1413).', '全时段：自简定帝称帝（1407年）起，至重光帝败亡（1413年）止。')],
        src='enwiki;mingshi321_ws', reason='S3-G02-B4 (S132) D3 b: Later Trần as its own polity')

# ------------------------------------------------------------------ 5. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

rp(ED, [P(544, 548, 'Reign of Lý Nam Đế', '李南帝之治',
          'Short phase: ends at a change of ruling house (Ph2 b). From Lý Bí\'s proclamation of Vạn Xuân (544): the Liang counter-offensive under Chen Baxian (545–546) and his death (548).',
          '短阶段：止于统治家族更替（Ph2 b）。自李贲建万春（544年）起：陈霸先所率梁军反攻（545—546年），至其死（548年）止。'),
        P(548, 571, 'Triệu Việt Vương', '赵越王',
          'From Triệu Quang Phục\'s succession to the command (548): the guerrilla war from the Dạ Trạch marsh, the recovery of Long Biên (550) and the rivalry with Lý Thiên Bảo\'s line.',
          '自赵光复承其兵权（548年）起：自夜泽游击，收复龙编（550年），与李天宝一系相争。'),
        P(571, 602, 'Reign of Hậu Lý Nam Đế', '后李南帝之治',
          'From Lý Phật Tử\'s overthrow of Triệu Quang Phục (571), until his surrender to the Sui general Liu Fang (602).',
          '自李佛子推翻赵光复（571年）起，至其降隋将刘方（602年）止。')], 'enwiki;britannica_vn_chinese')
rp(NGO, [P(939, 944, 'Reign of Ngô Quyền', '吴权之治',
           'Short phase: ends at a change of ruling house (Ph2 b). From Ngô Quyền\'s proclamation as king at Cổ Loa (939), with a court of officials on the Chinese model, until his death (944).',
           '短阶段：止于统治家族更替（Ph2 b）。自吴权称王于古螺（939年），仿中国之制设百官，至其死（944年）止。'),
         P(944, 950, 'Usurpation of Dương Tam Kha', '杨三哥篡位',
           'Short phase: a change of ruling house (Ph2 b). From Dương Tam Kha\'s seizure of the throne as regent for Ngô Xương Ngập (944), until Ngô Xương Văn deposed him (950).',
           '短阶段：统治家族更替（Ph2 b）。自杨三哥以辅政夺吴昌岌之位（944年）起，至吴昌文废之（950年）止。'),
         P(950, 965, 'Later Ngô kings', '后吴王',
           'From the restoration of the Ngô under the brothers Ngô Xương Văn and Ngô Xương Ngập (950–951): a weakening kingdom facing local warlords, until the death of Ngô Xương Văn (965).',
           '自吴昌文、吴昌岌兄弟复吴（950—951年）起：王权日衰，地方豪强并起，至吴昌文死（965年）止。')], 'enwiki;britannica_ngo_quyen')
rp(DINH, [P(968, 980, 'Đại Cồ Việt under the Đinh', '丁朝大瞿越',
            'Whole polity: from Đinh Bộ Lĩnh\'s unification and imperial title (968): the capital at Hoa Lư, the Buddhist hierarchy (971) and the Song investiture, until Lê Hoàn\'s accession (980).',
            '全时段：自丁部领统一称帝（968年）起：都华闾，设佛教僧官（971年），受宋册封，至黎桓即位（980年）止。')])
rp(ALE, [P(980, 1009, 'Đại Cồ Việt under the Anterior Lê', '前黎朝大瞿越',
           'Whole polity: from Lê Hoàn\'s accession (980): the defeat of the Song at the Bạch Đằng (981), the sack of the Cham capital (982) and the succession war after his death (1005), until Lê Long Đĩnh\'s death (1009).',
           '全时段：自黎桓即位（980年）起：白藤江败宋（981年），破占婆都城（982年），其死后诸子争位（1005年），至黎龙铤死（1009年）止。')], 'enwiki;britannica_later_le')
rp(LY, [P(1009, 1054, 'Early Lý and the move to Thăng Long', '李初与迁都昇龙',
          'From Lý Công Uẩn\'s accession (1009): the move of the capital to Thăng Long (1010), the edict of 1010 and the campaigns against Champa (1044).',
          '自李公蕴即位（1009年）起：迁都昇龙（1010年），颁迁都诏，征占婆（1044年）。'),
        P(1054, 1128, 'Đại Việt under Thánh Tông and Nhân Tông', '圣宗、仁宗之大越',
          'From Lý Thánh Tông\'s accession and the state name Đại Việt (1054): the Temple of Literature (1070), the first examination (1075), the war with the Song (1075–1077) and the gains from Champa (1069).',
          '自李圣宗即位、改国号大越（1054年）起：文庙（1070年），首次科举（1075年），宋越战争（1075—1077年），得占婆之地（1069年）。'),
        P(1128, 1175, 'Thần Tông and Anh Tông', '神宗、英宗',
          'From Lý Thần Tông\'s accession (1128): the regency of Đỗ Anh Vũ and the Song investiture of the King of Annan (1164).',
          '自李神宗即位（1128年）起：杜英武辅政，宋封安南国王（1164年）。'),
        P(1175, 1225, 'Late Lý', '李末',
          'From Lý Cao Tông\'s accession (1175): risings and the civil war of 1209–1213, the rise of the Trần family, until Lý Chiêu Hoàng\'s abdication (1225).',
          '自李高宗即位（1175年）起：民变与1209—1213年之内战，陈氏崛起，至李昭皇禅位（1225年）止。')])
rp(TRAN, [P(1225, 1258, 'Reign of Trần Thái Tông', '陈太宗之治',
            'From Trần Cảnh\'s accession (1225): Trần Thủ Độ\'s regency, the land and examination reforms and the first Mongol invasion (1258).',
            '自陈煚即位（1225年）起：陈守度辅政，田制与科举改革，第一次蒙古入侵（1258年）。'),
          P(1258, 1293, 'The Mongol wars', '抗元战争',
            'From Trần Thánh Tông\'s accession (1258): the retired-emperor system and the defeat of the Yuan invasions of 1285 and 1287–1288 (Battle of Bạch Đằng, 1288) under Trần Hưng Đạo.',
            '自陈圣宗即位（1258年）起：太上皇制度，陈兴道率军击败1285年与1287—1288年之元军入侵（1288年白藤江之战）。'),
          P(1293, 1341, 'Anh Tông to Hiến Tông', '英宗至宪宗',
            'From Trần Anh Tông\'s accession (1293): the provinces of Ô and Lý gained by marriage from Champa (1306), Chữ Nôm literature and the Trúc Lâm Zen school.',
            '自陈英宗即位（1293年）起：以婚姻得占婆乌、里二州（1306年），字喃文学与竹林禅派。'),
          P(1341, 1369, 'Reign of Trần Dụ Tông', '陈裕宗之治',
            'From Trần Dụ Tông\'s accession (1341): famines, risings and the court\'s decline described by Chu Văn An, until his death (1369).',
            '自陈裕宗即位（1341年）起：饥荒、民变，朱文安所陈之朝政废弛，至其死（1369年）止。'),
          P(1369, 1370, 'Usurpation of Dương Nhật Lễ', '杨日礼篡位',
            'Short phase: a change of ruling house (Ph2 b). From the enthronement of Dương Nhật Lễ, an adopted son outside the Trần house (1369), until the Trần princes deposed him (1370).',
            '短阶段：统治家族更替（Ph2 b）。自陈氏以外之养子杨日礼即位（1369年）起，至陈氏宗室废之（1370年）止。'),
          P(1370, 1400, 'Late Trần and Hồ Quý Ly', '陈末与胡季犛',
            'From Trần Nghệ Tông\'s restoration (1370): Chế Bồng Nga\'s sacks of Thăng Long (1371, 1377–1378), Hồ Quý Ly\'s reforms and ascendancy, until the abdication of Trần Thiếu Đế (1400).',
            '自陈艺宗复位（1370年）起：制蓬峨屡破昇龙（1371、1377—1378年），胡季犛改革与专政，至陈少帝禅位（1400年）止。')]
   + ([P(1407, 1413, 'Later Trần', '后陈',
         'Short phase: a span after a gap (Ph2 c). From Giản Định\'s proclamation (1407): two Trần emperors holding Nghệ An and Thuận Hóa against the Ming, until the fall of Trùng Quang (1413).',
         '短阶段：中断后之时段（Ph2 c）。自简定帝称帝（1407年）起：陈朝二帝据乂安、顺化抗明，至重光帝败亡（1413年）止。')] if SW['D3'] == 'a' else []))
rp(HO, [P(1400, 1407, 'Đại Ngu', '大虞',
          'Whole polity: from Hồ Quý Ly\'s seizure of the throne (1400): the new capital at Tây Đô, paper money, land limits and Nôm as a written language, until the Ming conquest (1407).',
          '全时段：自胡季犛篡位（1400年）起：新都西都，发行纸币，限田，以字喃为书面语，至明朝征服（1407年）止。')])
LE_PH = []
if SW['D1'] == 'a':
    LE_PH.append(P(1424, 1428, 'Lam Sơn kingdom', '蓝山政权',
                   'Short phase: the war of liberation, a period of its own (Ph5 v1.37). From the capture of Nghệ An (1424–1425): Lê Lợi as Bình Định vương with the nominal emperor Trần Cảo (1426–1428), the battles of Tốt Động–Chúc Động (1426) and Chi Lăng–Xương Giang (1427) and the oath of Đông Quan.',
                   '短阶段：解放战争，自成一期（Ph5 v1.37）。自取乂安（1424—1425年）起：黎利以平定王居其上，另立名义皇帝陈暠（1426—1428年），崒洞—祝洞之战（1426年），支棱—昌江之战（1427年），东关盟约。'))
LE_PH += [P(1428, 1460, 'Early Lê to Lê Nghi Dân', '黎初至黎宜民',
            'From Lê Lợi\'s enthronement as Lê Thái Tổ (1428): the new administration, Nguyễn Trãi and the regencies for the child emperors, until Lê Nghi Dân\'s coup (1459–1460).',
            '自黎利即位为黎太祖（1428年）起：新官制，阮廌，幼帝之辅政，至黎宜民政变（1459—1460年）止。'),
          P(1460, 1497, 'Reign of Lê Thánh Tông', '黎圣宗之治',
            'From Lê Thánh Tông\'s accession (1460): the Hồng Đức era, its code of laws and land registers, the conquest of Vijaya (1471) and the campaign against Lan Xang (1479).',
            '自黎圣宗即位（1460年）起：洪德年间，洪德律与田簿，取毗阇耶（1471年），征南掌（1479年）。'),
          P(1497, 1527, 'Late Early Lê', '黎初后期',
            'From Lê Hiến Tông\'s accession (1497): the rule of Uy Mục and Tương Dực, Trần Cảo\'s rising (1516) and the rise of Mạc Đăng Dung, until his usurpation (1527).',
            '自黎宪宗即位（1497年）起：威穆、襄翼之治，陈暠起事（1516年），莫登庸崛起，至其篡位（1527年）止。'),
          P(1533, 1592, 'Revival Lê and the Lê–Mạc war', '黎中兴与黎莫战争',
            'From Lê Trang Tông\'s enthronement by Nguyễn Kim (1533): the southern court in Thanh Hóa, the Trịnh regency from 1545, until the capture of Thăng Long (1592).',
            '自阮淦立黎庄宗（1533年）起：清化之南朝，1545年起郑氏辅政，至取昇龙（1592年）止。'),
          P(1592, 1672, 'Restoration at Thăng Long', '还都昇龙',
            'From the Trịnh capture of Thăng Long (1592): the Lê court restored at the capital under the Trịnh lords and the Trịnh–Nguyễn war (1627–1672).',
            '自郑氏取昇龙（1592年）起：黎廷在郑主下还都，郑阮之战（1627—1672年）。'),
          P(1672, 1786, 'Trịnh peace', '郑主治下之和平',
            'From the truce with the Nguyễn at the Gianh river (1672): Đàng Ngoài under the Trịnh lords, the peasant risings of the 1740s and the Trịnh occupation of Phú Xuân (1775), until the Tây Sơn took Thăng Long (1786).',
            '自与阮氏于灵江议和（1672年）起：郑主治下之塘外，1740年代民变，郑军据富春（1775年），至西山取昇龙（1786年）止。'),
          P(1786, 1789, 'Lê Chiêu Thống', '黎愍帝',
            'Short phase: ends the polity. From the Tây Sơn capture of Thăng Long and the fall of the Trịnh (1786): Lê Chiêu Thống\'s reign, the Qing intervention (1788) and Quang Trung\'s victory (1789).',
            '短阶段：政权终结。自西山取昇龙、郑氏倒台（1786年）起：黎愍帝之治，清军干预（1788年），光中帝获胜（1789年）。')]
rp(LE, LE_PH, 'enwiki;britannica_later_le')
rp(MAC, [P(1527, 1540, 'Mạc in Thăng Long', '莫氏据昇龙',
           'From Mạc Đăng Dung\'s usurpation (1527): the whole of Đại Việt under the Mạc until the Revival Lê took the south and the Ming threatened war.',
           '自莫登庸篡位（1527年）起：全大越归莫，至黎中兴据南方、明朝兴兵威胁止。'),
         P(1540, 1592, 'Northern dynasty', '北朝',
           'From Mạc Đăng Dung\'s submission to the Ming (1540–1541): the Ming commandery status, the war with the Revival Lê, until the loss of Thăng Long (1592).',
           '自莫登庸降明（1540—1541年）起：明都统使司之地位，与黎中兴交战，至失昇龙（1592年）止。'),
         P(1592, 1677, 'Mạc of Cao Bằng', '高平莫氏',
           'From the loss of Thăng Long (1592): the Mạc in Cao Bằng under Ming and then Qing protection, until the Trịnh conquest (1677).',
           '自失昇龙（1592年）起：莫氏据高平，受明、清庇护，至郑主攻取（1677年）止。')])
TS_PH = []
if SW['D1'] == 'a':
    TS_PH.append(P(1776, 1788, 'Thái Đức', '泰德',
                   'From Nguyễn Nhạc\'s proclamation as Tây Sơn vương (1776) and emperor Thái Đức (1778): the conquest of the Nguyễn south, the victory over Siam (1785) and the overthrow of the Trịnh (1786).',
                   '自阮岳称西山王（1776年）、称泰德帝（1778年）起：征服阮氏南方，败暹罗（1785年），推翻郑氏（1786年）。'))
else:
    TS_PH.append(P(1778, 1788, 'Thái Đức', '泰德',
                   'From Nguyễn Nhạc\'s proclamation as emperor Thái Đức (1778): the conquest of the Nguyễn south, the victory over Siam (1785) and the overthrow of the Trịnh (1786).',
                   '自阮岳称泰德帝（1778年）起：征服阮氏南方，败暹罗（1785年），推翻郑氏（1786年）。'))
TS_PH.append(P(1788, 1802, 'Quang Trung and Cảnh Thịnh', '光中与景盛',
               'From Nguyễn Huệ\'s proclamation as emperor Quang Trung (1788): the defeat of the Qing at Ngọc Hồi–Đống Đa (1789), Chữ Nôm as the written language of state, the minority of Cảnh Thịnh and the war with Nguyễn Ánh, until the fall of Thăng Long (1802).',
               '自阮惠称光中帝（1788年）起：玉回—栋多败清（1789年），以字喃为官方书面语，景盛帝幼冲，与阮映交战，至昇龙陷落（1802年）止。'))
rp(TS, TS_PH, 'enwiki;vnlaw_tayson')
NG_PH = [P(1600, 1627, 'Early Đàng Trong', '塘中初期',
           'From Nguyễn Hoàng\'s return to Thuận Hóa (1600): the lords\' rule from Dinh Cát, trade at Hội An and the break with the Trịnh, until the war of 1627.',
           '自阮潢返顺化（1600年）起：阮主治于营葛，会安通商，与郑氏决裂，至1627年之战止。'),
         P(1627, 1672, 'Đàng Trong in the Trịnh–Nguyễn war', '郑阮之战中之塘中',
           'From the outbreak of war with the Trịnh (1627): the walls of Đồng Hới, seven campaigns and Western cannon, until the truce at the Gianh river (1672).',
           '自与郑氏开战（1627年）起：洞海垒，七次战役，西洋火炮，至灵江议和（1672年）止。'),
         P(1672, 1744, 'Đàng Trong\'s southward expansion', '塘中之南进',
           'From the truce (1672): the settlement of Gia Định (1698), the absorption of Panduranga (1693) and the vassal principality of Hà Tiên.',
           '自议和（1672年）起：开拓嘉定（1698年），并宾童龙（1693年），以河仙为藩属。'),
         P(1744, 1774, 'Đàng Trong under the Nguyễn vương', '阮王治下之塘中',
           'From Nguyễn Phúc Khoát\'s title Võ vương and the new court order (1744): the Mekong delta to the Gulf of Siam, until the Trịnh invasion from the north (1774).',
           '自阮福阔称武王、更定朝仪（1744年）起：领有湄公河三角洲至暹罗湾，至郑军自北来侵（1774年）止。')]
if SW['D4'] == 'a':
    NG_PH.append(P(1774, 1785, 'Tây Sơn war and Nguyễn Ánh\'s regency', '西山之战与阮映摄政',
                   'From the Trịnh capture of Phú Xuân (1774–1775): the lords driven to Gia Định and killed by the Tây Sơn (1777), Nguyễn Ánh\'s regency and title Nguyễn vương (1780), until his defeat at Rạch Gầm–Xoài Mút (1785).',
                   '自郑军取富春（1774—1775年）起：阮主退守嘉定，为西山所杀（1777年），阮映摄政并称阮王（1780年），至𤅶涔—吹蛑之败（1785年）止。'))
else:
    NG_PH.append(P(1774, 1777, 'End of Đàng Trong', '塘中之终',
                   'Short phase: ends the span. From the Trịnh capture of Phú Xuân (1774–1775): the lords driven to Gia Định and killed by the Tây Sơn (1777).',
                   '短阶段：时段终结。自郑军取富春（1774—1775年）起：阮主退守嘉定，为西山所杀（1777年）。'))
    NG_PH.append(P(1780, 1785, 'Nguyễn vương at Gia Định', '嘉定阮王',
                   'Short phase: a span after a gap (Ph2 c). From Nguyễn Ánh\'s title Nguyễn vương (1780), until his defeat at Rạch Gầm–Xoài Mút (1785).',
                   '短阶段：中断后之时段（Ph2 c）。自阮映称阮王（1780年）起，至𤅶涔—吹蛑之败（1785年）止。'))
NG_PH += [P(1787, 1802, 'Nguyễn Ánh\'s reconquest from Gia Định', '阮映自嘉定光复',
            'From Nguyễn Ánh\'s return from Siam (1787): Gia Định retaken (1788), French officers, a new fleet and the citadel of Saigon, the war with the Tây Sơn, until the proclamation of Gia Long (1802).',
            '自阮映自暹罗返回（1787年）起：收复嘉定（1788年），法国军官、新式水军与嘉定城，与西山作战，至称嘉隆帝（1802年）止。'),
          P(1802, 1820, 'Việt Nam under Gia Long', '嘉隆帝之越南',
            'From Gia Long\'s enthronement (1802): a unified Việt Nam ruled from Phú Xuân (Huế), the Gia Long code (1815) and the protectorate over Cambodia.',
            '自嘉隆帝即位（1802年）起：自富春（顺化）统治统一之越南，《嘉隆律》（1815年），保护柬埔寨。'),
          P(1820, 1858, 'Minh Mạng to Tự Đức', '明命至嗣德',
            'From Minh Mạng\'s accession (1820): centralisation, the six ministries, the annexation of Cambodia (1834–1841) and the name Đại Nam (1839), until the French attack on Đà Nẵng (1858).',
            '自明命帝即位（1820年）起：中央集权，六部，并吞柬埔寨（1834—1841年），改国号大南（1839年），至法军攻沱㶞（1858年）止。'),
          P(1858, 1883, 'French conquest of Cochinchina', '法国征服南圻',
            'From the Franco-Spanish attack on Đà Nẵng (1858): the cession of Cochinchina (1862, 1874), Tự Đức\'s later reign and the Tonkin campaign, until the Harmand Treaty (1883).',
            '自法西联军攻沱㶞（1858年）起：割让南圻（1862、1874年），嗣德后期，东京之役，至《癸未和约》（1883年）止。')]
rp(NG, NG_PH, 'enwiki;ebsco_vn_civil_wars')

NEWP = tuple(x for x in (AUL, TRU, THQ, THD, HAT, PHU, LTR) if x)
for pid in NEWP:
    PH[pid] = [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OLD = (ED, NGO, DINH, ALE, LY, TRAN, HO, LE, MAC, TS, NG)
ALL = OLD + NEWP

# ------------------------------------------------------------------ 6. RULERS (enwiki "List of monarchs of Vietnam" with its era and personal names; the polity and ruler
#     articles; Hou Hanshu ch. 86 and Ming shi ch. 321 for the Trưng and the Later Trần; Britannica for Lê Lợi and Ngô Quyền; about 80 minutes)
def R(rid, src=W, **f):
    d.set_ruler(rid, source=src, **f)
def add(pid, en, zh, s='', e='', title='title.king_wang', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    f = dict(start_precision=sp, end_precision=ep, certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh)
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), source=src,
                       **{k: v for k, v in f.items() if v != ''})
def drop(rid, why, src=W):
    d.delete_ruler(rid, reason=why, source=src)
def ren(rid, why, **f):
    d.rename_ruler(rid, reason=why, source=W, **f)

# --- Âu Lạc, Trưng sisters
add(AUL, 'Thục Phán', '蜀泮', -257, -179, sp='circa', cert='disputed', alt_en='An Dương Vương', alt_zh='安阳王',
    nen='Conquered Văn Lang c. 257 BCE and built Cổ Loa; defeated by Zhao Tuo and killed himself (179 BCE, Toàn thư); the other traditions put his reign in 257–208 or 208–179 BCE', nzh='约前257年灭文郎，筑古螺；为赵佗所败而自尽（前179年，《全书》）；另说在位于前257—前208年或前208—前179年')
add(TRU, 'Trưng Trắc', '征侧', 40, 43, title='title.queen', cert='certain', alt_en='Trưng Nữ Vương', alt_zh='征女王', src='enwiki;houhanshu86_ws',
    nen='Daughter of the Lạc general of Mê Linh; "set herself up as queen" (Hou Hanshu ch. 86); beheaded by Ma Yuan (43; Vietnamese tradition: drowned herself)', nzh='麊泠雒将之女；“自立为王”（《后汉书》卷86）；为马援所斩（43年；越南传说投江自尽）')
add(TRU, 'Trưng Nhị', '征贰', 40, 43, title='title.queen', cert='probable', src='enwiki;houhanshu86_ws;britannica_trung',
    nen='Younger sister and co-leader of Trưng Trắc; Britannica: the sisters "jointly proclaimed themselves queens"', nzh='征侧之妹，共同起兵；大英百科：二人“共同自立为王”')

# --- Early Lý (enwiki list: Lý Bí 544–548, Triệu Quang Phục 548–571, Lý Thiên Bảo 549–555, Lý Phật Tử 571–603)
R('R004535', certainty='probable', note_en='Expelled the Liang governor Xiao Zi (541) and proclaimed himself Emperor of Nam Việt with the state name Vạn Xuân (first month of 544); defeated by Chen Baxian (545), died in the hills of Khuất Lão (548). Personal name also Lý Bôn', note_zh='逐梁刺史萧谘（541年），544年正月称南越帝，建国号万春；为陈霸先所败（545年），548年卒于屈獠山中。名又作李贲（Lý Bôn）', reason='checked; note')
R('R004536', title_id='title.king_wang', certainty='probable', note_en='Lý Bí\'s general; carried on the war from the Dạ Trạch marsh, took the title Triệu Việt Vương and retook Long Biên (550); overthrown by Lý Phật Tử (571)', note_zh='李贲部将；据夜泽续战，称赵越王，收复龙编（550年）；为李佛子所推翻（571年）', reason='title emperor -> king (Triệu Việt Vương)')
R('R004537', role='rival_claimant', title_id='title.king_wang', certainty='disputed', note_en='Lý Bí\'s brother, styled Đào Lang Vương in the hills of Dã Năng on the Lao border, a rival line to Triệu Quang Phục (549–555)', note_zh='李贲之兄，于寮境野能称桃郎王，与赵光复对立之一系（549—555年）', reason='monarch -> rival claimant (a separate line in the hills)')
R('R004538', certainty='probable', note_en='Lý Thiên Bảo\'s kinsman; took the whole realm from Triệu Quang Phục (571), styled Hậu Lý Nam Đế; surrendered to the Sui general Liu Fang (602; enwiki list 603)', note_zh='李天宝之族人；571年自赵光复手中夺取全境，称后李南帝；602年降隋将刘方（英文维基列表作603年）', reason='checked; note')

# --- Tĩnh Hải quân (enwiki list "Tĩnh Hải quân (866–938)"; Khúc Thừa Dụ, Dương Đình Nghệ articles)
TQ2 = THQ if SW['D2'] == 'a' else THD
add(THQ, 'Khúc Thừa Dụ', '曲承裕', 905, 907, title='title.jiedushi', cert='probable', alt_en='Khúc Tiên Chủ', alt_zh='曲先主', src='enwiki;britannica_khuc',
    nen='Seized the protectorate seat (905); confirmed as jiedushi and chancellor by the Tang (first month of 906); died seventh month of 907. The Toàn thư makes his son Khúc Hạo the first jiedushi', nzh='据都护府（905年）；906年正月唐授节度使、同平章事；907年七月卒。《全书》以其子曲颢为首任节度使')
add(THQ, 'Khúc Hạo', '曲颢', 907, 917, title='title.jiedushi', cert='probable', alt_en='Khúc Trung Chủ', alt_zh='曲中主', nen='Son of Khúc Thừa Dụ; reformed the districts and taxes (Toàn thư)', nzh='曲承裕之子；整顿州县赋税（《全书》）')
add(THQ, 'Khúc Thừa Mỹ', '曲承美', 917, 930, title='title.jiedushi', cert='probable', alt_en='Khúc Hậu Chủ', alt_zh='曲后主', nen='Son of Khúc Hạo; accepted a Later Liang appointment; captured by the Southern Han general Li Shouyong and taken to Guangzhou (930)', nzh='曲颢之子；受后梁之命；930年为南汉将李守鄘所执，送广州')
add(TQ2, 'Dương Đình Nghệ', '杨廷艺', 931, 937, title='title.jiedushi', cert='probable', src='enwiki;vnlaw_10c;ebsco_ngo_quyen',
    nen='General of the Khúc from Ái Châu; expelled the Southern Han governors (931) and styled himself jiedushi; assassinated by Kiều Công Tiễn (March 937)', nzh='曲氏部将，爱州人；逐南汉官吏（931年），自称节度使；937年三月为矫公羡所弑')
add(TQ2, 'Kiều Công Tiễn', '矫公羡', 937, 938, title='title.jiedushi', cert='probable', nen='Murdered Dương Đình Nghệ and took the post; called in the Southern Han; killed by Ngô Quyền (938)', nzh='弑杨廷艺而代之；引南汉兵；为吴权所杀（938年）')

# --- Ngô (enwiki list; Britannica "Ngo Quyen")
R('R007101', certainty='certain', src='enwiki;britannica_ngo_quyen', note_en='Victor of the Bạch Đằng (938); proclaimed king at Cổ Loa (939); died 944', note_zh='白藤江之胜者（938年）；939年于古螺称王；944年卒', reason='checked')
R('R007102', certainty='certain', src='enwiki;britannica_ngo_quyen', note_en='Son of Dương Đình Nghệ and brother-in-law of Ngô Quyền; usurped the throne as regent for Ngô Xương Ngập (944); deposed by Ngô Xương Văn (950)', note_zh='杨廷艺之子，吴权之内兄；以辅政篡吴昌岌之位（944年）；为吴昌文所废（950年）', reason='checked')
R('R007103', start='951', alt_name_en='Thiên Sách Vương', alt_name_zh='天策王', certainty='certain', src='enwiki;britannica_ngo_quyen',
  note_en='Eldest son of Ngô Quyền; co-ruler with his brother as Hậu Ngô Vương (951–954)', note_zh='吴权长子；与其弟同为后吴王共治（951—954年）', reason='alternative names corrected (the legacy row had his brother\'s title); start 950 -> 951')
R('R007104', alt_name_en='Nam Tấn Vương', alt_name_zh='南晋王', certainty='certain', src='enwiki;britannica_ngo_quyen',
  note_en='Second son of Ngô Quyền; deposed Dương Tam Kha (950); killed in a campaign against local strongmen (965)', note_zh='吴权次子；废杨三哥（950年）；征讨地方豪强时战死（965年）', reason='alternative names corrected (the legacy row had his brother\'s title)')

# --- Đinh, Anterior Lê
R('R007324', certainty='certain', note_en='Defeated the Twelve Warlords and proclaimed himself emperor (968), with the era Thái Bình (970); assassinated with his eldest son by Đỗ Thích (979). Also named Đinh Hoàn', note_zh='平十二使君，968年称帝，970年建元太平；979年与长子同为杜释所弑。又名丁环', reason='checked')
R('R007325', certainty='certain', note_en='Child emperor (aged 6); abdicated to Lê Hoàn (980)', note_zh='六岁幼帝；980年禅位于黎桓', reason='checked')
R('R007379', certainty='certain', src='enwiki;britannica_later_le', note_en='Commander-in-chief enthroned in place of Đinh Toàn (980); defeated the Song (981) and sacked the Cham capital (982); invested by the Song as King of Jiaozhi (993); eras Thiên Phúc, Hưng Thống, Ứng Thiên', note_zh='以十道将军代丁璿即位（980年）；败宋（981年），破占婆都城（982年）；993年受宋封交趾郡王；年号天福、兴统、应天', reason='checked')
R('R007380', certainty='certain', note_en='Reigned three days (1005) before his brother Lê Long Đĩnh killed him', note_zh='在位三日（1005年），为其弟黎龙铤所弑', reason='checked')
R('R007381', certainty='certain', note_en='1005–1009; era Cảnh Thụy (1008–1009)', note_zh='1005—1009年；年号景瑞（1008—1009年）', reason='checked')

# --- Lý (enwiki list: the reign years follow the accessions; the list's first years follow the new eras)
for rid, en, zh in [('R007572', 'Acceded late in 1009 (enwiki list 1010, from the era Thuận Thiên); moved the capital to Thăng Long (1010)', '1009年末即位（英文维基列表据顺天年号作1010年）；1010年迁都昇龙'),
                    ('R007573', '1028–1054; eras Thiên Thành to Sùng Hưng Đại Bảo', '1028—1054年；年号天成至崇兴大宝'),
                    ('R007574', '1054–1072; renamed the state Đại Việt (1054)', '1054—1072年；1054年改国号大越'),
                    ('R007576', '1128–1138', '1128—1138年'), ('R007577', '1138–1175', '1138—1175年'),
                    ('R007579', '1210/1211–1224; abdicated to his daughter and became a monk', '1210/1211—1224年；禅位于其女，出家'),
                    ('R009427', '1225–1258; abdicated to his son and became retired emperor (thái thượng hoàng)', '1225—1258年；禅位于子，为太上皇')]:
    R(rid, certainty='certain', note_en=en, note_zh=zh, reason='checked against the enwiki list')
R('R007575', end='1127', certainty='certain', note_en='1072–1127; the war with the Song (1075–1077) under Lý Thường Kiệt', note_zh='1072—1127年；李常杰领导之宋越战争（1075—1077年）', reason='end 1128 -> 1127 (died 1127; enwiki list)')
R('R007578', certainty='certain', note_en='Acceded 1175 (enwiki list 1176, from the era Trinh Phù); personal name Lý Long Trát or Lý Long Cán', note_zh='1175年即位（英文维基列表据贞符年号作1176年）；名李龙𣉙，又作李龙翰', reason='checked')
R('R007580', title_id='title.empress_nvhuang', certainty='certain', note_en='The only empress regnant of Vietnam (aged 6–7); abdicated to her husband Trần Cảnh (1225)', note_zh='越南唯一之女帝（六七岁）；1225年禅位于其夫陈煚', reason='title emperor -> empress regnant')
add(LY, 'Lý Thẩm', '李忱', 1209, 1209, role='rival_claimant', title='title.emperor', cert='probable', nen='A prince set up as emperor by rebels during the civil war of 1209; enwiki list: "not considered as official emperors"', nzh='1209年内战中为乱军所立之宗室；英文维基列表：“不视为正式皇帝”')
add(LY, 'Lý Nguyên Vương', '李元王', 1214, 1216, role='rival_claimant', title='title.king_wang', cert='probable', nen='A prince set up by the court\'s opponents while Huệ Tông was under Trần protection (1214–1216); era Càn Ninh', nzh='惠宗受陈氏挟持时为反对派所立之宗室（1214—1216年）；年号乾宁')

# --- Trần (enwiki list)
for rid, en, zh in [('R009428', '1258–1278; retired emperor during the Mongol wars', '1258—1278年；抗元战争时为太上皇'),
                    ('R009429', 'Acceded 1278 (enwiki list 1279, from the era Thiệu Bảo); led the war of 1285–1288; founder of the Trúc Lâm Zen school', '1278年即位（英文维基列表据绍宝年号作1279年）；领导1285—1288年之战；竹林禅派开山'),
                    ('R009430', '1293–1314', '1293—1314年'), ('R009431', '1314–1329', '1314—1329年'), ('R009432', '1329–1341', '1329—1341年'),
                    ('R009433', '1341–1369', '1341—1369年'), ('R009435', '1370–1372; restored the Trần line', '1370—1372年；恢复陈朝正统'),
                    ('R009436', '1372–1377; killed in the attack on Vijaya', '1372—1377年；攻毗阇耶时战死'), ('R009437', '1377–1388; deposed by Nghệ Tông and Hồ Quý Ly', '1377—1388年；为艺宗与胡季犛所废'),
                    ('R009438', '1388–1398; forced to abdicate by Hồ Quý Ly', '1388—1398年；为胡季犛逼令禅位'), ('R009439', '1398–1400; Hồ Quý Ly\'s grandson, deposed by him (1400); personal name also written 陳𭴣', '1398—1400年；胡季犛之外孙，为其所废（1400年）；名又作陳𭴣')]:
    R(rid, certainty='certain', note_en=en, note_zh=zh, reason='checked against the enwiki list')
R('R009434', certainty='certain', note_en='Adopted son of a Trần prince, not of the Trần blood (enwiki list: Hôn Đức Công, era Đại Định); deposed and killed by the Trần princes (1370)', note_zh='陈氏宗室之养子，非陈氏血统（英文维基列表：昏德公，年号大定）；为陈氏宗室所废杀（1370年）', reason='checked; a change of house (phase)')
LTP = TRAN if SW['D3'] == 'a' else LTR
add(LTP, 'Trần Ngỗi', '陈頠', 1407, 1409, title='title.emperor', cert='certain', alt_en='Giản Định Đế', alt_zh='简定帝', src='enwiki;mingshi321_ws',
    nen='Son of Trần Nghệ Tông; proclaimed himself emperor with the era Hưng Khánh (tenth month of 1407); made retired emperor in favour of Trùng Quang (1409), captured and executed by the Ming (1409–1410)', nzh='陈艺宗之子；1407年十月称帝，年号兴庆；1409年让位于重光帝为太上皇，为明军所执杀（1409—1410年）')
add(LTP, 'Trần Quý Khoáng', '陈季扩', 1409, 1413, title='title.emperor', cert='certain', alt_en='Trùng Quang Đế', alt_zh='重光帝', src='enwiki;mingshi321_ws',
    nen='Grandson of Trần Nghệ Tông; emperor with the era Trùng Quang (1409); broken at the end of 1413, captured on 30 March 1414 and executed', nzh='陈艺宗之孙；1409年称帝，年号重光；1413年末兵败，1414年3月30日被执，旋被杀')

# --- Hồ
R('R013908', end='1400', certainty='certain', note_en='Seized the throne (1400) with the era Thánh Nguyên; abdicated to his son at the end of 1400 and ruled on as retired emperor; captured by the Ming (1407)', note_zh='1400年篡位，年号圣元；同年末禅位于其子，以太上皇执政；1407年为明军所执', reason='checked (reigned 1400)')
R('R013909', end='1407', certainty='certain', note_en='1401–1407; eras Thiệu Thành and Khai Đại; captured by the Ming (sixth month of 1407)', note_zh='1401—1407年；年号绍成、开大；1407年六月为明军所执', reason='end 1406 -> 1407 (enwiki list)')

# --- Lê (enwiki list, early period and warlord period; personal names corrected from the list)
LL = ('Proclaimed himself Bình Định vương at Lam Sơn (7 February 1418); ', '1418年2月7日于蓝山自称平定王；')
if SW['D1'] == 'a':
    add(LE, 'Lê Lợi', '黎利', 1424, 1428, cert='certain', alt_en='Bình Định Vương', alt_zh='平定王', src='enwiki;britannica_le_loi',
        nen=LL[0] + 'ruler of the Lam Sơn kingdom from the capture of Nghệ An (1424) until his enthronement as emperor (1428)', nzh=LL[1] + '自取乂安（1424年）至即帝位（1428年）为蓝山政权之主')
    add(LE, 'Trần Cảo', '陈暠', 1426, 1428, title='title.emperor', cert='probable', alt_en='Thiên Khánh Đế', alt_zh='天庆帝',
        nen='A nominal emperor of the Trần name set up by Lê Lợi for the negotiations with the Ming (era Thiên Khánh); removed in 1428. The enwiki list: "a puppet emperor established by Lê Lợi"', nzh='黎利为与明议和所立之陈氏名义皇帝（年号天庆）；1428年被除。英文维基列表：“黎利所立之傀儡皇帝”')
R('R014033', certainty='certain', src='enwiki;britannica_le_loi', note_en=('Emperor from 1428 (era Thuận Thiên). ' if SW['D1'] == 'a' else LL[0] + 'emperor from 1428 (era Thuận Thiên). ') + 'Died 5 October 1433',
  note_zh=('1428年起为皇帝（年号顺天）。' if SW['D1'] == 'a' else LL[1] + '1428年起为皇帝（年号顺天）。') + '1433年10月5日卒', reason='checked')
for rid, en, zh in [('R014034', '1433–1442', '1433—1442年'), ('R014035', '1442–1459; killed in Lê Nghi Dân\'s coup', '1442—1459年；死于黎宜民政变'),
                    ('R014037', '1460–1497; personal name also Lê Hạo (黎灏); eras Quang Thuận and Hồng Đức', '1460—1497年；名又作黎灏；年号光顺、洪德'),
                    ('R014038', '1497–1504', '1497—1504年'), ('R014040', '1505–1509; deposed and killed by Lê Oanh', '1505—1509年；为黎瀠所废杀'),
                    ('R014042', '1516–1522; fled the capital to escape Mạc Đăng Dung (1522)', '1516—1522年；1522年出奔以避莫登庸'), ('R014043', '1522–1527; deposed by Mạc Đăng Dung', '1522—1527年；为莫登庸所废'),
                    ('R014044', 'Enthroned by Nguyễn Kim in Sầm Châu (1533); died 9 March 1548', '1533年阮淦立于岑州；1548年3月9日卒'), ('R014045', '1548–1556', '1548—1556年'),
                    ('R014046', '1556–1573', '1556—1573年'), ('R014047', '1573–1599', '1573—1599年'), ('R014048', '1599/1600–1619; executed by Trịnh Tùng', '1599/1600—1619年；为郑松所杀'),
                    ('R014049', 'First reign 1619–1643', '首次在位1619—1643年'), ('R014050', '1643–1649', '1643—1649年'), ('R014051', 'Second reign 1649–1662', '再次在位1649—1662年'),
                    ('R014052', '1662/1663–1671', '1662/1663—1671年'), ('R014054', '1675/1676–1705', '1675/1676—1705年'), ('R014055', '1705–1729', '1705—1729年'),
                    ('R014056', '1729–1732; deposed by Trịnh Giang', '1729—1732年；为郑杠所废'), ('R014057', '1732–1735', '1732—1735年'), ('R023520', '1735–1740', '1735—1740年')]:
    R(rid, certainty='certain', note_en=en, note_zh=zh, reason='checked against the enwiki list')
R('R014036', alt_name_en='Lệ Đức Hầu', alt_name_zh='厉德侯', certainty='certain', note_en='Seized the throne in a coup (1459) and was deposed by the court (1460); posthumously demoted to marquis', note_zh='1459年政变篡位，1460年为朝臣所废；死后贬为侯', reason='alternative name per the enwiki list')
R('R014039', end='1504', certainty='certain', note_en='Reigned some months in 1504', note_zh='1504年在位数月', reason='end 1505 -> 1504 (enwiki list)')
R('R014041', alt_name_en='Lê Tương Dực', alt_name_zh='黎襄翼', certainty='certain', note_en='Overthrew Uy Mục (late 1509; enwiki list 1510); killed by Trịnh Duy Sản (1516); personal name 黎瀠', note_zh='1509年末推翻威穆（英文维基列表作1510年）；1516年为郑惟㦃所杀；名黎瀠', reason='alternative name per the enwiki list')
for en, zh, s, e, nen, nzh in [('Lê Quang Trị', '黎光治', 1516, 1516, 'Set up and killed by the generals in 1516', '1516年为诸将所立旋被杀'),
                                ('Lê Bảng', '黎榜', 1518, 1519, 'Set up by Trịnh Tuy against Chiêu Tông (era Đại Đức)', '郑绥所立以抗昭宗（年号大德）'),
                                ('Lê Do', '黎槱', 1519, 1519, 'Set up by Trịnh Tuy after Lê Bảng (era Thiên Hiến)', '郑绥继黎榜所立（年号天宪）')]:
    add(LE, en, zh, s, e, title='title.emperor', role='rival_claimant', cert='probable', nen=nen + '; enwiki list: "not considered as official emperors"', nzh=nzh + '；英文维基列表：“不视为正式皇帝”')
ren('R014053', 'personal name per the enwiki list (legacy 黎维祫 is Lê Hy Tông\'s)', name_en='Lê Duy Cối', name_zh='黎维禬')
R('R014053', certainty='certain', note_en='1671/1672–1675', note_zh='1671/1672—1675年', reason='checked')
ren('R014058', 'personal name per the enwiki list (legacy "Lê Duy Mật" was a rebel prince of the same years)', name_en='Lê Duy Diêu', name_zh='黎维祧')
R('R014058', certainty='certain', note_en='1740–1786; era Cảnh Hưng. Not the rebel prince Lê Duy Mật (1738–1770)', note_zh='1740—1786年；年号景兴。非叛乱之宗室黎维樒（1738—1770年）', reason='checked')
ren('R014059', 'alternative name per the enwiki list', alt_name_en='Lê Chiêu Thống', alt_name_zh='黎昭统')
R('R014059', certainty='certain', note_en='Acceded on Hiển Tông\'s death (1786; enwiki list 1787, from the era); fled to the Qing (1789) and died in Beijing (1793); posthumous name Mẫn Đế', note_zh='显宗卒后即位（1786年；英文维基列表据年号作1787年）；1789年奔清，1793年卒于北京；谥愍帝', reason='checked')
# effective rulers (title rule v1.10: the Trịnh never took the throne; enwiki list "Trịnh lords (1545–1787)")
add(LE, 'Nguyễn Kim', '阮淦', 1533, 1545, role='effective_ruler', title='title.lord_zhu', cert='certain', nen='Enthroned Lê Trang Tông (1533) and led the restoration until he was poisoned by a Mạc officer (1545)', nzh='立黎庄宗（1533年），主持中兴，1545年为莫氏降将毒杀')
TR = [('Trịnh Kiểm', '郑检', 1545, 1570, 'title.lord_zhu', 'Son-in-law of Nguyễn Kim'), ('Trịnh Tùng', '郑松', 1570, 1623, 'title.king_wang', 'Bình An Vương; took Thăng Long (1592)'),
      ('Trịnh Tráng', '郑梉', 1623, 1657, 'title.king_wang', 'Thanh Đô Vương; began the war with the Nguyễn (1627)'), ('Trịnh Tạc', '郑柞', 1657, 1682, 'title.king_wang', 'Tây Định Vương; truce with the Nguyễn (1672), took Cao Bằng (1677)'),
      ('Trịnh Căn', '郑根', 1682, 1709, 'title.king_wang', 'Định Nam Vương'), ('Trịnh Cương', '郑棡', 1709, 1729, 'title.king_wang', 'An Đô Vương'), ('Trịnh Giang', '郑杠', 1729, 1740, 'title.king_wang', 'Uy Nam Vương'),
      ('Trịnh Doanh', '郑楹', 1740, 1767, 'title.king_wang', 'Minh Đô Vương'), ('Trịnh Sâm', '郑森', 1767, 1782, 'title.king_wang', 'Tĩnh Đô Vương; took Phú Xuân (1775)'),
      ('Trịnh Cán', '郑檊', 1782, 1782, 'title.king_wang', 'Điện Đô Vương; two months'), ('Trịnh Khải', '郑楷', 1782, 1786, 'title.king_wang', 'Đoan Nam Vương; killed himself when the Tây Sơn took Thăng Long'),
      ('Trịnh Bồng', '郑槰', 1786, 1787, 'title.king_wang', 'Án Đô Vương; expelled by the Tây Sơn')]
TRZ = {'Son-in-law of Nguyễn Kim': '阮淦之婿', 'Bình An Vương; took Thăng Long (1592)': '平安王；取昇龙（1592年）', 'Thanh Đô Vương; began the war with the Nguyễn (1627)': '清都王；与阮氏开战（1627年）',
       'Tây Định Vương; truce with the Nguyễn (1672), took Cao Bằng (1677)': '西定王；与阮氏议和（1672年），取高平（1677年）', 'Định Nam Vương': '定南王', 'An Đô Vương': '安都王', 'Uy Nam Vương': '威南王',
       'Minh Đô Vương': '明都王', 'Tĩnh Đô Vương; took Phú Xuân (1775)': '靖都王；取富春（1775年）', 'Điện Đô Vương; two months': '奠都王；在位两月',
       'Đoan Nam Vương; killed himself when the Tây Sơn took Thăng Long': '端南王；西山取昇龙时自尽', 'Án Đô Vương; expelled by the Tây Sơn': '晏都王；为西山所逐'}
for en, zh, s, e, t, nen in TR:
    add(LE, en, zh, s, e, role='effective_ruler', title=t, cert='certain', nen='Trịnh lord (chúa Trịnh), ruling in the Lê emperor\'s name: ' + nen, nzh='郑主，以黎帝之名执政：' + TRZ[nen])

# --- Mạc (enwiki list and its note on the Cao Bằng line)
for rid, en, zh in [('R015293', 'Usurped the throne (1527) and abdicated to his son (1529), ruling on as retired emperor; submitted to the Ming at the Nam Quan pass (1540)', '1527年篡位，1529年禅位于子，以太上皇执政；1540年于镇南关降明'),
                    ('R015294', '1530–1540', '1530—1540年'), ('R015295', '1541–1546', '1541—1546年'),
                    ('R015298', '1562–1592; captured and executed by the Trịnh after the fall of Thăng Long (1592)', '1562—1592年；昇龙陷落后为郑氏所执杀（1592年）'),
                    ('R023522', 'Led the Mạc in Cao Bằng (1593–1625), era Càn Thống; killed by the Trịnh (1625)', '领高平莫氏（1593—1625年），年号乾统；为郑氏所杀（1625年）'),
                    ('R023524', '1638–1677; also called Mạc Kính Hoàn; fled to the Qing when the Trịnh took Cao Bằng (1677)', '1638—1677年；又名莫敬完；郑氏取高平时奔清（1677年）')]:
    R(rid, certainty='certain', note_en=en, note_zh=zh, reason='checked against the enwiki list')
R('R015296', role='rival_claimant', certainty='certain', note_en='Brother of Mạc Phúc Hải; claimed the throne (1546–1547) and fled to the Ming; enwiki: "Mạc dynasty never considered him as official emperor"', note_zh='莫福海之弟；争位（1546—1547年），奔明；英文维基：“莫朝从未视其为正式皇帝”', reason='monarch -> rival claimant (enwiki list)')
R('R015297', start='1546', certainty='certain', note_en='1546–1561, a child under the regency of his uncle Mạc Kính Điển; eras Vĩnh Định, Cảnh Lịch, Quang Bảo', note_zh='1546—1561年，幼主由叔父莫敬典辅政；年号永定、景历、光宝', reason='start 1547 -> 1546 (enwiki list)')
R('R015299', end='1592', certainty='certain', note_en='Proclaimed at the fall of Thăng Long (1592, era Vũ An); captured the same year', note_zh='昇龙陷落时称帝（1592年，年号武安）；同年被执', reason='end 1593 -> 1592')
R('R023521', certainty='probable', note_en='Proclaimed emperor in Hải Dương (1592); killed by the Trịnh (1593)', note_zh='1592年于海阳称帝；1593年为郑氏所杀', reason='checked')
R('R023523', start='1623', certainty='probable', note_en='Proclaimed in Cao Bằng (1623) beside Mạc Kính Cung; accepted a Lê title (1627); died 1638', note_zh='1623年于高平称帝，与莫敬恭并立；1627年受黎朝封号；1638年卒', reason='start 1625 -> 1623 (enwiki list)')

# --- Tây Sơn (enwiki list; Nguyễn Nhạc article; Vietnam Law Magazine)
if SW['D1'] == 'a':
    add(TS, 'Nguyễn Nhạc', '阮岳', 1776, 1778, cert='certain', alt_en='Tây Sơn Vương', alt_zh='西山王', src='enwiki;vnlaw_tayson;ebsco_vn_civil_wars',
        nen='Leader of the rising of 1771; took Quy Nhơn (1773) and proclaimed himself Tây Sơn vương (March 1776)', nzh='1771年起兵之首领；1773年取归仁，1776年3月自称西山王')
R('R016626', end='1793', certainty='certain', src='enwiki;vnlaw_tayson', note_en='Emperor Thái Đức from 1778; from 1787/1788 central emperor (Trung ương hoàng đế) ruling only the centre from Quy Nhơn, while Nguyễn Huệ ruled the north and Nguyễn Lữ (Đông Định vương) Gia Định; died December 1793',
  note_zh='1778年起为泰德帝；1787/1788年起为中央皇帝，仅自归仁统治中部，阮惠治北方，阮侣（东定王）据嘉定；1793年12月卒', reason='end 1788 -> 1793 (central emperor until his death)')
R('R016627', certainty='certain', note_en='Proclaimed emperor Quang Trung (December 1788); defeated the Qing at Ngọc Hồi–Đống Đa (1789); died 16 September 1792', note_zh='1788年12月称光中帝；1789年玉回—栋多败清；1792年9月16日卒', reason='checked')
R('R016628', certainty='certain', note_en='1792–1802, eras Cảnh Thịnh and Bảo Hưng (1801); captured by Nguyễn Ánh at Thăng Long (1802)', note_zh='1792—1802年，年号景盛、宝兴（1801年）；1802年于昇龙为阮映所执', reason='checked')

# --- Nguyễn (the lords per the enwiki list "Cochinchina – Nguyễn lords"; the emperors per the list, personal names corrected)
LORDS = [('Nguyễn Hoàng', '阮潢', 1600, 1613, 'Chúa Tiên', '主仙', 'Governor of Thuận Hóa from 1558; ruled on his own from his return in 1600, title Hữu vương'),
         ('Nguyễn Phúc Nguyên', '阮福源', 1613, 1635, 'Chúa Sãi', '主仕', 'Stopped the tribute to the Trịnh and began the war (1627)'),
         ('Nguyễn Phúc Lan', '阮福澜', 1635, 1648, 'Chúa Thượng', '主上', ''), ('Nguyễn Phúc Tần', '阮福濒', 1648, 1687, 'Chúa Hiền', '主贤', 'Ended the war with the truce of 1672'),
         ('Nguyễn Phúc Thái', '阮福溙', 1687, 1691, 'Chúa Nghĩa', '主义', 'Moved the seat to Phú Xuân (1687)'), ('Nguyễn Phúc Chu', '阮福淍', 1691, 1725, 'Chúa Minh', '主明', 'Organised Gia Định (1698) and absorbed Panduranga'),
         ('Nguyễn Phúc Trú', '阮福澍', 1725, 1738, 'Chúa Ninh', '主宁', ''), ('Nguyễn Phúc Khoát', '阮福阔', 1738, 1765, 'Võ Vương', '武王', 'Took the title vương (1744) and remade the court on the royal model'),
         ('Nguyễn Phúc Thuần', '阮福淳', 1765, 1777, 'Định Vương', '定王', 'Driven from Phú Xuân by the Trịnh (1775) and killed by the Tây Sơn at Long Xuyên (1777)')]
LZH = {'Governor of Thuận Hóa from 1558; ruled on his own from his return in 1600, title Hữu vương': '1558年起镇守顺化；1600年返回后自行其政，称右王',
       'Stopped the tribute to the Trịnh and began the war (1627)': '停止向郑氏输贡，开启战端（1627年）', 'Ended the war with the truce of 1672': '以1672年之议和结束战争',
       'Moved the seat to Phú Xuân (1687)': '移治富春（1687年）', 'Organised Gia Định (1698) and absorbed Panduranga': '设嘉定府（1698年），并宾童龙',
       'Took the title vương (1744) and remade the court on the royal model': '称王（1744年），依王制更定朝仪',
       'Driven from Phú Xuân by the Trịnh (1775) and killed by the Tây Sơn at Long Xuyên (1777)': '为郑军逐出富春（1775年），为西山杀于龙川（1777年）'}
for en, zh, s, e, ae, az, nen in LORDS:
    t = 'title.king_wang' if en == 'Nguyễn Phúc Khoát' else 'title.lord_zhu'
    add(NG, en, zh, s, e, title=t, cert='certain', alt_en=ae, alt_zh=az, nen=('Nguyễn lord (chúa Nguyễn). ' + nen).strip(), nzh=('阮主。' + LZH.get(nen, '')).strip())
add(NG, 'Nguyễn Phúc Dương', '阮福旸', 1776, 1777, role='rival_claimant', cert='probable', alt_en='Tân Chính Vương', alt_zh='新政王',
    nen='Grandson of Nguyễn Phúc Khoát; set up as Tân Chính Vương by the Tây Sơn (1776) and killed with Nguyễn Phúc Thuần (1777)', nzh='阮福阔之孙；1776年为西山立为新政王，1777年与阮福淳同遇害')
if SW['D4'] == 'a':
    add(NG, 'Nguyễn Phúc Ánh', '阮福映', 1777, 1780, title='title.regent', role='regent', cert='probable', src='enwiki;ebsco_vn_civil_wars',
        nen='Nephew of Nguyễn Phúc Thuần; retook Gia Định late in 1777 and governed as đại nguyên súy nhiếp quốc chính (regent of the state) until his title Nguyễn vương (1780)', nzh='阮福淳之侄；1777年末收复嘉定，以大元帅摄国政，至1780年称阮王')
add(NG, 'Nguyễn Phúc Ánh', '阮福映', 1780, 1802, cert='certain', alt_en='Nguyễn Vương', alt_zh='阮王', src='enwiki;ebsco_vn_civil_wars',
    nen='Proclaimed himself Nguyễn vương (1780); in exile in Siam 1784–1787; retook Gia Định (1788) and defeated the Tây Sơn', nzh='1780年自称阮王；1784—1787年流亡暹罗；1788年收复嘉定，击败西山')
R('R016763', end='1820', certainty='certain', note_en='Emperor Gia Long from 1802 (temple name Thế Tổ); died 3 February 1820', note_zh='1802年起为嘉隆帝（庙号世祖）；1820年2月3日卒', reason='end 1819 -> 1820 (enwiki list)')
ren('R016764', 'personal name per the enwiki list (born Nguyễn Phúc Kiểu 阮福晈)', name_en='Nguyễn Phúc Đảm', name_zh='阮福膽')
R('R016764', end='1841', certainty='certain', note_en='Emperor Minh Mạng 1820–1841 (temple name Thánh Tổ); born Nguyễn Phúc Kiểu (阮福晈)', note_zh='明命帝1820—1841年（庙号圣祖）；初名阮福晈', reason='end 1840 -> 1841 (enwiki list)')
ren('R016765', 'personal name per the enwiki list (born Nguyễn Phúc Dung 阮福暶)', name_en='Nguyễn Phúc Miên Tông', name_zh='阮福绵宗')
R('R016765', certainty='certain', note_en='Emperor Thiệu Trị 1841–1847 (temple name Hiến Tổ); born Nguyễn Phúc Dung (阮福暶)', note_zh='绍治帝1841—1847年（庙号宪祖）；初名阮福暶', reason='checked')
ren('R016766', 'personal name per the enwiki list (also Nguyễn Phúc Thì 阮福时)', name_en='Nguyễn Phúc Hồng Nhậm', name_zh='阮福洪任')
R('R016766', start='1847', certainty='certain', note_en='Emperor Tự Đức 1847–1883 (temple name Dực Tông); also named Nguyễn Phúc Thì (阮福时); ceded Cochinchina (1862, 1874); died 19 July 1883', note_zh='嗣德帝1847—1883年（庙号翼宗）；又名阮福时；割让南圻（1862、1874年）；1883年7月19日卒', reason='start 1848 -> 1847 (enwiki list)')
ren('R016767', 'alternative name per the enwiki list (era name)', alt_name_en='Emperor Dục Đức', alt_name_zh='阮恭宗（育德）')
R('R016767', certainty='certain', note_en='Reigned three days (July 1883) before being deposed by the regents', note_zh='在位三日（1883年7月），为辅政大臣所废', reason='checked')
ren('R016768', 'personal name per the enwiki list (also Nguyễn Phúc Thăng 阮福昇)', name_en='Nguyễn Phúc Hồng Dật', name_zh='阮福洪佚')
R('R016768', certainty='certain', note_en='Emperor Hiệp Hòa (July–November 1883); accepted the Harmand Treaty (25 August 1883), with which the polity ends; deposed and killed by the regents', note_zh='协和帝（1883年7月—11月）；接受《癸未和约》（1883年8月25日），政权于此终结；为辅政大臣废杀', reason='checked')

# --- Hà Tiên, Phùng Hưng
if HAT:
    add(HAT, 'Mạc Cửu', '鄚玖', 1708, 1735, title='title.lord_lingzhu', cert='certain', src='enwiki;loc_vietnam', nen='Cantonese Ming loyalist; Nguyễn commander (tổng binh) of Hà Tiên from 1708; died 1735 (enwiki: 1736)', nzh='粤籍明遗民；1708年起为阮主之河仙总兵；1735年卒（英文维基作1736年）')
    add(HAT, 'Mạc Thiên Tứ', '鄚天赐', 1736, 1771, title='title.lord_lingzhu', cert='certain', src='enwiki;loc_vietnam', alt_en='Mo Shilin', alt_zh='鄚士麟',
        nen='Son of Mạc Cửu; confirmed by the Nguyễn (1736); fled to Trấn Giang when Taksin took Hà Tiên (1771); returned 1773–1777; died in Siam (1780)', nzh='鄚玖之子；1736年受阮主承认；1771年郑信取河仙时走镇江；1773—1777年复归；1780年卒于暹罗')
if PHU:
    add(PHU, 'Phùng Hưng', '冯兴', 779, 791, title='title.lord_zhu', sp='circa', cert='disputed', alt_en='Bố Cái Đại Vương', alt_zh='布盖大王', nen='Posthumous title given by his son', nzh='其子所上之尊号')
    add(PHU, 'Phùng An', '冯安', 791, 791, title='title.lord_zhu', cert='disputed', nen='Submitted to the Tang governor Zhao Chang (791)', nzh='降唐都护赵昌（791年）')

# V14: an English alternative name needs a Chinese one
for r in [x for x in d.t['rulers'] if x['polity_id'] in ALL and x['alt_name_en'] and not x['alt_name_zh']]:
    d.rename_ruler(r['ruler_id'], alt_name_zh=r['name_zh'], reason='alt_name_zh from name_zh (V14)', source=W)

# ------------------------------------------------------------------ 7. attributes (§7)
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
APX = ('Point approximate', '坐标为近似值')
term('place.me_linh', 'Mê Linh', '麊泠', 'Mê Linh district, Hanoi', '河内麊泠县', 'VNM', 'Mê Linh district', 'Seat of the Trưng sisters', '二征之都', '21.1846', '105.7191')
term('place.dai_la', 'Đại La', '大罗', 'Hanoi', '河内', 'VNM', 'Đại La', 'Citadel of the Annan protectorate, later Thăng Long', '安南都护府城，后为昇龙', '21.0283', '105.8542')
term('place.cao_bang', 'Cao Bằng', '高平', 'Cao Bằng', '高平', 'VNM', 'Cao Bằng (city)', 'Seat of the Mạc 1592–1677', '1592—1677年莫氏驻地', '22.6667', '106.2583')
term('place.dinh_cat', 'Dinh Cát', '营葛', 'Ái Tử, Quảng Trị', '广治爱子', 'VNM', '', APX[0] + ': seat of the Nguyễn lords 1600–1626, near Ái Tử (Quảng Trị)', APX[1] + '：1600—1626年阮主驻地，近爱子（广治）', '16.77', '107.16')
term('place.phuoc_yen', 'Phước Yên', '福安', 'Quảng Điền, Huế', '顺化广田', 'VNM', '', APX[0] + ': seat of the Nguyễn lords 1626–1636', APX[1] + '：1626—1636年阮主驻地', '16.57', '107.52')
term('place.kim_long', 'Kim Long', '金龙', 'Kim Long, Huế', '顺化金龙', 'VNM', '', APX[0] + ': seat of the Nguyễn lords 1636–1687, west of Phú Xuân', APX[1] + '：1636—1687年阮主驻地，在富春之西', '16.46', '107.56')
if HAT:
    term('place.ha_tien', 'Hà Tiên', '河仙', 'Hà Tiên', '河仙', 'VNM', 'Hà Tiên (city)', 'Seat of the Mạc principality', '鄚氏公国驻地', '10.3833', '104.4833')
for pid_, req in [('place.co_loa', 'Citadel of Cổ Loa'), ('place.hoa_lu', 'Hoa Lư Ancient Capital'), ('place.thang_long', 'Imperial Citadel of Thăng Long'),
                  ('place.tay_o', 'Citadel of the Hồ Dynasty'), ('place.phu_xuan', 'Phú Xuân'), ('place.quy_nhon', 'Quy Nhơn'), ('place.long_bien', 'Long Biên')]:
    if not next(t for t in d.t['vocab/places'] if t['id'] == pid_)['wikidata']:
        d.request_wikidata('places', pid_, req)

for pid in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy row replaced by dated rows checked in the batch (§7)', source=W)

def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src=W, sp='', ep=''):
    spans_ = sorted(((int(x['start']), int(x['end'])) for x in d.spans(pid)))
    pieces = [(max(s, a), min(e, b)) for a, b in spans_ if not (e < a or s > b)]
    for k, (s1, e1) in enumerate(pieces):
        kw = {kk: v for kk, v in dict(certainty=cert, note_en=nen if k == 0 else '', note_zh=nzh if k == 0 else '',
                                      start_precision=sp if s1 == s else '', end_precision=ep if e1 == e else '').items() if v}
        d.add_attribute(pid, attr, val, role, start=s1, end=e1, is_primary=primary if k == 0 else 'false', source=src, **kw)
def span_of(pid):
    sp_ = sorted(d.spans(pid), key=lambda x: int(x['start']))
    return int(sp_[0]['start']), int(sp_[-1]['end'])
VIET = ('eth.vietnamese', 'ruling')
LIT = ('Literary Chinese the written language of the court and administration', '文言文为朝廷与行政之书面语')
SPK = ('Vietnamese the spoken language of the court and the people', '越南语为朝廷与民间之口语')
ABS = ('An emperor ruling through a bureaucracy of civil and military officials on the Chinese model', '皇帝依中国之制经文武百官施治')
def viet_core(pid, s, e, gov, gnote, cap_rows, rel=None, lit=True):
    att(pid, 'government_type', gov, '', s, e, 'true', *gnote, 'probable')
    for cap, cs, ce, cnote in cap_rows:
        att(pid, 'capital', cap, 'seat', cs, ce, 'true' if cs == s else 'false', *(cnote or ('', '')))
    att(pid, 'ethnic_group', *VIET, s, e, 'true')
    if lit:
        att(pid, 'language', 'lang.literary_chinese', 'official', s, e, 'true', *LIT)
    att(pid, 'language', 'lang.vietnamese', 'predominant', s, e, 'false' if lit else 'true', *SPK)
    if rel:
        seen = set()
        for val, role, rs, re_, rnote, rc in rel:
            a = 'religion' if val.startswith('rel.') else 'ideology'
            att(pid, a, val, role, rs, re_, 'false' if a in seen else 'true', *rnote, rc)
            seen.add(a)

MAHA = ('rel.mahayana_buddhism', 'official')
# Âu Lạc, Trưng
att(AUL, 'government_type', 'gov.mon', '', -257, -179, 'true', 'A king over the Lạc lords of the delta (tradition)', '统御三角洲雒将之王（传说）', 'disputed')
att(AUL, 'capital', 'place.co_loa', 'seat', -257, -179, 'true', 'The spiral citadel of Cổ Loa', '螺旋形之古螺城')
att(AUL, 'ethnic_group', 'eth.vietnamese', 'ruling', -257, -179, 'true', 'The Lạc Việt and Âu Việt, ancestors of the Vietnamese (ethnonym of the period not in the vocabulary)', '雒越与瓯越，越南人之先民（该时期族称不在词表中）', 'probable')
att(TRU, 'government_type', 'gov.mon', '', 40, 43, 'true', 'A queen over the Lạc lords of the delta', '统御三角洲雒将之女王', 'probable')
att(TRU, 'capital', 'place.me_linh', 'seat', 40, 43, 'true')
att(TRU, 'ethnic_group', 'eth.vietnamese', 'ruling', 40, 43, 'true', 'The Lạc Việt (Luoyue) of Jiaozhi', '交阯之雒越', 'probable')
# Early Lý
viet_core(ED, 544, 602, 'gov.mon', ('A self-proclaimed emperor with a court of civil and military officials (Lý Bí, 544)', '自立之皇帝，设文武百官（李贲，544年）'),
          [('place.long_bien', 544, 602, ('Long Biên; the later rulers fought from the Dạ Trạch marsh and Ô Diên', '龙编；其后诸主据夜泽、乌鸢作战'))],
          [(*MAHA, 544, 602, ('Lý Bí founded the Khai Quốc pagoda', '李贲建开国寺'), 'probable')])
# Tĩnh Hải quân
for pid in (THQ, THD):
    if pid:
        a_, b_ = span_of(pid)
        viet_core(pid, a_, b_, 'gov.mon.absolute', ('A Tang circuit ruled by a hereditary or self-made jiedushi whom the court could not remove (as the Tang circuits, S108 D5)', '由朝廷不能罢免之世袭或自立节度使统治之唐代藩镇（同唐藩镇，S108 D5）'),
                  [('place.dai_la', a_, b_, ('Đại La, the protectorate citadel', '大罗，都护府城'))], [(*MAHA, a_, b_, ('', ''), 'probable')])
# Ngô, Đinh, Anterior Lê
viet_core(NGO, 939, 965, 'gov.mon', ('A king with a court of officials on the Chinese model (939)', '仿中国之制设百官之王（939年）'),
          [('place.co_loa', 939, 944, ('Cổ Loa, chosen by Ngô Quyền', '吴权所择之古螺')), ('place.dai_la', 944, 965, ('Đại La under the later kings (probable)', '后诸王居大罗（可能）'))],
          [(*MAHA, 939, 965, ('', ''), 'probable')])
viet_core(DINH, 968, 980, 'gov.mon.absolute', ABS, [('place.hoa_lu', 968, 980, None)],
          [(*MAHA, 968, 980, ('Buddhist monks as officials; the hierarchy of 971 under Ngô Chân Lưu', '以僧为官；971年以吴真流为僧统'), 'certain')])
viet_core(ALE, 980, 1009, 'gov.mon.absolute', ABS, [('place.hoa_lu', 980, 1009, None)], [(*MAHA, 980, 1009, ('', ''), 'certain')])
# Lý, Trần
viet_core(LY, 1009, 1225, 'gov.mon.absolute', ABS, [('place.hoa_lu', 1009, 1010, None), ('place.thang_long', 1010, 1225, ('Thăng Long from the edict of 1010', '1010年迁都诏后为昇龙'))],
          [(*MAHA, 1009, 1225, ('Buddhism patronised by the court; Confucian learning from 1070', '朝廷崇佛；1070年起儒学兴'), 'certain'),
           ('ideo.confucianism', 'official', 1075, 1225, ('The Temple of Literature (1070) and the examinations from 1075', '文庙（1070年）与1075年起之科举'), 'probable')])
ts_, te_ = span_of(TRAN)
viet_core(TRAN, ts_, te_, 'gov.mon.absolute', ('An emperor sharing power with a retired emperor (thái thượng hoàng) and the Trần princes, with a bureaucracy recruited by examination', '皇帝与太上皇及陈氏宗室共掌大权，官僚由科举选拔'),
          [('place.thang_long', 1225, 1400, ('Thăng Long; Thiên Trường the seat of the retired emperors', '昇龙；天长为太上皇所居'))],
          [(*MAHA, ts_, te_, ('The Trúc Lâm Zen school founded by Trần Nhân Tông', '陈仁宗所创竹林禅派'), 'certain'),
           ('ideo.confucianism', 'official', 1225, 1400, ('Examinations and Confucian officials', '科举与儒臣'), 'probable')])
if LTR:
    viet_core(LTR, 1407, 1413, 'gov.mon', ('Two Trần emperors with a court in the field', '陈朝二帝，行在设朝'), [], [(*MAHA, 1407, 1413, ('', ''), 'probable')])
# Hồ
viet_core(HO, 1400, 1407, 'gov.mon.absolute', ('Hồ Quý Ly\'s reforming autocracy: land limits, paper money, a new examination system', '胡季犛之改革专制：限田、纸币、新科举'),
          [('place.tay_o', 1400, 1407, ('Tây Đô (Thanh Hóa), the citadel built in 1397', '西都（清化），1397年所筑'))],
          [('ideo.confucianism', 'official', 1400, 1407, ('Neo-Confucian learning promoted against the Buddhist establishment', '提倡理学以抑佛教'), 'probable'), ('rel.mahayana_buddhism', 'major', 1400, 1407, ('', ''), 'probable')])
att(HO, 'language', 'lang.vietnamese', 'official', 1400, 1407, 'false', 'Hồ Quý Ly used Chữ Nôm in edicts and translated the classics', '胡季犛以字喃颁诏、译经', 'probable')
# Lê
ls_, le_ = span_of(LE)
if SW['D1'] == 'a':
    att(LE, 'government_type', 'gov.mon', '', 1424, 1428, 'true', 'Lê Lợi as Bình Định vương over a liberated territory, with a nominal Trần emperor', '黎利以平定王统治已光复之地，另立陈氏名义皇帝', 'probable')
att(LE, 'government_type', 'gov.mon.absolute', '', 1428, 1527, 'true' if SW['D1'] == 'b' else 'false', *ABS, 'certain')
att(LE, 'government_type', 'gov.mon.dual', '', 1533, 1786, 'false', 'Lê emperors reigning while the Nguyễn Kim and then the Trịnh lords ruled as effective rulers (shogunate type)', '黎帝在位，阮淦及郑主实际执政（幕府型）', 'certain')
att(LE, 'government_type', 'gov.mon', '', 1786, 1789, 'false', 'After the fall of the Trịnh: an emperor dependent on the Tây Sơn and then on the Qing army', '郑氏倒台后：先后依附西山与清军之皇帝', 'probable')
if SW['D1'] == 'a':
    att(LE, 'capital', 'place.tay_o', 'seat', 1424, 1428, 'true', 'Lê Lợi\'s camps in Thanh Hóa and Nghệ An; the siege lines before Đông Quan (1426–1427)', '黎利驻营于清化、乂安；1426—1427年围东关', 'probable')
att(LE, 'capital', 'place.ong_kinh', 'seat', 1428, 1527, 'true' if SW['D1'] == 'b' else 'false', 'Đông Kinh (Thăng Long)', '东京（昇龙）')
att(LE, 'capital', 'place.tay_o', 'seat', 1533, 1592, 'false', 'The court in Thanh Hóa (Tây Kinh, Vạn Lại)', '朝廷在清化（西京、万赖）', 'probable')
att(LE, 'capital', 'place.ong_kinh', 'seat', 1593, 1789, 'false', 'Đông Kinh (Thăng Long)', '东京（昇龙）')
att(LE, 'ethnic_group', *VIET, ls_, le_, 'true')
att(LE, 'language', 'lang.literary_chinese', 'official', ls_, le_, 'true', *LIT)
att(LE, 'language', 'lang.vietnamese', 'predominant', ls_, le_, 'false', *SPK)
att(LE, 'ideology', 'ideo.confucianism', 'official', 1428, le_, 'true', 'Neo-Confucian state orthodoxy from Lê Thái Tổ; the Hồng Đức code', '黎太祖起奉理学为国家正统；洪德律', 'certain')
att(LE, 'religion', 'rel.mahayana_buddhism', 'major', ls_, le_, 'true', 'Buddhism popular but no longer the court\'s religion', '佛教盛行于民间，不复为朝廷宗教', 'probable')
# Mạc
viet_core(MAC, 1527, 1677, 'gov.mon.absolute', ABS, [('place.ong_kinh', 1527, 1592, ('Đông Kinh (Thăng Long)', '东京（昇龙）')), ('place.cao_bang', 1592, 1677, None)],
          [('ideo.confucianism', 'official', 1527, 1677, ('The examinations held regularly under the Mạc', '莫朝定期开科'), 'certain'), ('rel.mahayana_buddhism', 'major', 1527, 1677, ('', ''), 'probable')])
# Tây Sơn
tss, tse = span_of(TS)
viet_core(TS, tss, tse, 'gov.mon.absolute', ('Rule by decree of the Tây Sơn brothers (enwiki infobox), divided among them from 1787', '西山兄弟以诏令施治（英文维基信息框），1787年起三分'),
          [('place.quy_nhon', tss, 1788, ('Quy Nhơn (Hoàng Đế citadel, Đồ Bàn)', '归仁（皇帝城，阇槃）')), ('place.phu_xuan', 1788, 1802, ('Phú Xuân, Quang Trung\'s seat; Nhạc kept Quy Nhơn until 1793', '富春，光中帝驻地；阮岳据归仁至1793年'))],
          [('ideo.confucianism', 'official', tss, tse, ('', ''), 'probable'), ('rel.mahayana_buddhism', 'major', tss, tse, ('', ''), 'probable')])
att(TS, 'language', 'lang.vietnamese', 'official', 1788, 1802, 'false', 'Quang Trung made Chữ Nôm the language of edicts and examinations', '光中帝以字喃为诏令与科举用文', 'probable')
# Nguyễn
ns_, ne_ = span_of(NG)
att(NG, 'government_type', 'gov.mon', '', 1600, 1802, 'true', 'Hereditary lords (chúa) ruling in their own right under nominal Lê sovereignty (R6); vương from 1744', '世袭之主在名义上奉黎而自行其政（R6）；1744年起称王', 'certain')
att(NG, 'government_type', 'gov.mon.absolute', '', 1802, 1883, 'false', 'An emperor ruling through the six ministries and a Confucian bureaucracy (Minh Mạng\'s centralisation)', '皇帝经六部与儒家官僚施治（明命帝之中央集权）', 'certain')
for cap, cs, ce, cn in [('place.dinh_cat', 1600, 1626, None), ('place.phuoc_yen', 1626, 1636, None), ('place.kim_long', 1636, 1687, None),
                        ('place.phu_xuan', 1687, 1775, ('Phú Xuân (Bác Vọng 1712–1738)', '富春（1712—1738年为博望）')),
                        ('place.saigon', 1775, 1785, ('Gia Định after the fall of Phú Xuân (Hội An 1775–1777)', '富春陷落后之嘉定（1775—1777年会安）')),
                        ('place.saigon', 1787, 1802, ('Gia Định (Saigon), with the citadel of 1790', '嘉定（西贡），1790年筑城')), ('place.phu_xuan', 1802, 1883, ('Phú Xuân (Huế)', '富春（顺化）'))]:
    if cs >= 1777 and cs < 1787 and SW['D4'] == 'b':
        cs = 1780
    att(NG, 'capital', cap, 'seat', cs, ce, 'true' if cs == 1600 else 'false', *(cn or ('', '')))
att(NG, 'ethnic_group', *VIET, ns_, ne_, 'true')
att(NG, 'language', 'lang.literary_chinese', 'official', ns_, ne_, 'true', *LIT)
att(NG, 'language', 'lang.vietnamese', 'predominant', ns_, ne_, 'false', *SPK)
att(NG, 'religion', 'rel.mahayana_buddhism', 'official', 1600, 1802, 'true', 'The lords patronised Buddhism (Thiên Mụ pagoda; Nguyễn Phúc Chu a lay Buddhist)', '阮主崇佛（天姥寺；阮福淍为在家居士）', 'probable')
att(NG, 'ideology', 'ideo.confucianism', 'official', 1802, 1883, 'true', 'Confucian orthodoxy of the Gia Long and Minh Mạng courts', '嘉隆、明命朝之儒家正统', 'certain')
att(NG, 'religion', 'rel.mahayana_buddhism', 'major', 1802, 1883, 'false', '', '', 'probable')
att(NG, 'ethnic_group', 'eth.cham', 'minor', 1693, 1883, 'false', 'Cham of Panduranga, absorbed in 1693', '1693年并入之宾童龙占人', 'probable')
att(NG, 'ethnic_group', 'eth.khmer', 'minor', 1757, 1883, 'false', 'Khmer of the Mekong delta (Kampuchea Krom)', '湄公河三角洲之高棉人（下高棉）', 'probable')
# Hà Tiên, Phùng Hưng
if HAT:
    att(HAT, 'government_type', 'gov.mon', '', 1708, 1771, 'true', 'A hereditary Chinese commander-prince under Nguyễn suzerainty', '阮主宗主下之世袭华人总兵公国', 'probable')
    att(HAT, 'capital', 'place.ha_tien', 'seat', 1708, 1771, 'true')
    att(HAT, 'ethnic_group', 'eth.han', 'ruling', 1708, 1771, 'true', 'The Cantonese Mạc house and Chinese settlers', '粤籍鄚氏与华人移民')
    att(HAT, 'language', 'lang.literary_chinese', 'official', 1708, 1771, 'true', 'The Chiêu Anh Các poems and the principality\'s records', '招英阁诗与公国文书')
if PHU:
    att(PHU, 'government_type', 'gov.mon', '', 779, 791, 'true', 'A local chief holding the protectorate seat', '据都护府之地方首领', 'disputed')
    att(PHU, 'ethnic_group', *VIET, 779, 791, 'true')

# ------------------------------------------------------------------ 8. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    pe_ = int(ph['end']) if ph['end'] else 2026
    assert int(ph['start']) <= int(ay) <= pe_ and int(ph['start']) <= int(py) <= pe_, (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
def rows(pid, spec):
    """spec: {phase start year: row}; every phase of the polity needs a row."""
    for sid in PH[pid]:
        ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
        M(sid, *spec[int(ph['start'])])
G = ('gis', 'cliopatria', 'probable')
GD = ('gis', 'cliopatria', 'disputed')
EA = ('estimate', 'enwiki', 'disputed')
EST = ('estimate', 'enwiki', 'probable')
POPD = ('Population: estimate; no published figure, below the 3 M threshold (D).', '人口：估计值；无已刊估计，低于300万门槛（D）。')
VPOP = ('Population: estimate from the order of magnitude of the Red River and Mã river lowlands (the Ming counted about 3.1 million in 1407; Han Jiaozhi, Jiuzhen and Rinan about 1 million in 2 CE); every value of this period is below the 3 M threshold, but the 14th-century figures are near it (disputed).',
        '人口：按红河与马江平原之量级估计（明1407年计约310万；汉元始二年交阯、九真、日南约100万）；此期各值均低于300万门槛，惟14世纪之值接近门槛（有争议）。')
VPOPC = ('Population: estimate. The Ming counted about 3.1 million people in Jiaozhi in 1407 (households and persons are mixed in the sources); later Lê, Trịnh and Nguyễn figures rest on registers of taxable men (Li Tana; Taylor), so values above 3 M are estimates with disputed certainty.',
         '人口：估计值。明1407年计交阯约310万人（史料中户口混用）；后黎、郑主与阮朝之数据基于丁簿（李塔娜；泰勒），故300万以上之值皆为估计，标有争议。')
def n(a_en, a_zh, pop=POPD):
    return (a_en + ' ' + pop[0], a_zh + pop[1])
CLIO_NGO = ('Cliopatria draws one Vietnamese state for the Ngô to the Hồ (entity "Ngô Dynasty", 947–1406)', 'Cliopatria将吴朝至胡朝绘为一个越南国家（实体“Ngô Dynasty”，947—1406年）')

rows(AUL, {-257: (140.8, -250, *GD, 0.4, -250, *EA, *n('Area: Cliopatria\'s Âu Lạc (−256 to −207), which reaches into southern Guangxi; the extent of a kingdom known from tradition is uncertain.', '面积：Cliopatria之瓯雒（前256—前207年），延至广西南部；以传说所知之王国，疆域不确。'))})
rows(TRU, {40: (99.7, 43, *GD, 1.06, 40, 'derived', 'enwiki', 'probable',
                'Area: Cliopatria\'s "Trưng sisters" (43–50), the Red River delta to the Huế region; 99.7 thousand km², which grades as 100 thousand (C, D14), at a threshold, so disputed. Population: derived from the Han census of 2 CE (Han shu ch. 28: Jiaozhi 746,237, Jiuzhen 166,013, Rinan 69,485, Hepu 78,980 persons; 1.06 million), the four commanderies that joined the rising (D).',
                '面积：Cliopatria之“二征”（43—50年），自红河三角洲至顺化一带；9.97万平方公里，按整千计为10万（C，D14），恰在门槛，故标争议。人口：据汉元始二年户口（《汉书》卷28：交阯746,237、九真166,013、日南69,485、合浦78,980人；共106万）推算，即响应起事之四郡（D）。')})
EDN = n('Area: Cliopatria\'s Early Lý dynasty (546–601).', '面积：Cliopatria之前李朝（546—601年）。')
rows(ED, {544: (92.4, 546, *G, 0.8, 546, *EST, *EDN), 548: (92.4, 550, *G, 0.8, 550, *EST, *EDN), 571: (90.3, 592, *G, 0.8, 592, *EST, *EDN)})
THN = n('Area: estimate; no map (Cliopatria starts the Vietnamese state in 947). The circuit of Annan, as the Ngô realm (Cliopatria 62.2 thousand km² in 947).', '面积：估计值；无地图（Cliopatria之越南国家始于947年）。安南镇之地，与吴朝疆域相当（Cliopatria 947年6.22万平方公里）。')
for pid in (THQ, THD):
    if pid:
        rows(pid, {905: (60, 920, *EA, 0.9, 920, *EST, *THN), 931: (60, 935, *EA, 0.9, 935, *EST, *THN), 937: (60, 937, *EA, 0.9, 937, *EST, *THN)})
NGN = n('Area: ' + CLIO_NGO[0] + ', 62.2 thousand km² in 947–969.', '面积：' + CLIO_NGO[1] + '，947—969年6.22万平方公里。')
rows(NGO, {939: (62.2, 940, 'derived', 'cliopatria', 'probable', 1.0, 940, *EST, *NGN), 944: (62.2, 947, *G, 1.0, 947, *EST, *NGN), 950: (62.2, 955, *G, 1.0, 955, *EST, *NGN)})
DN = n('Area: ' + CLIO_NGO[0] + ', 135.6 thousand km² in 970–1055 (to the Hoành Sơn).', '面积：' + CLIO_NGO[1] + '，970—1055年13.56万平方公里（至横山）。', VPOP)
rows(DINH, {968: (135.6, 970, *G, 1.0, 970, *EA, *DN)})
rows(ALE, {980: (135.6, 1000, *G, 1.2, 1000, *EA, *DN)})
rows(LY, {1009: (135.6, 1020, *G, 1.6, 1020, *EA, *DN),
          1054: (140.7, 1080, *G, 2.0, 1080, *EA, *n('Area: ' + CLIO_NGO[0] + ', 140.7 thousand km² in 1072–1187 (with the districts taken from Champa in 1069).', '面积：' + CLIO_NGO[1] + '，1072—1187年14.07万平方公里（含1069年得自占婆之州）。', VPOP)),
          1128: (140.7, 1150, *G, 2.2, 1150, *EA, *n('Area: ' + CLIO_NGO[0] + ', 1072–1187.', '面积：' + CLIO_NGO[1] + '，1072—1187年。', VPOP)),
          1175: (141.0, 1210, *G, 2.4, 1210, *EA, *n('Area: ' + CLIO_NGO[0] + ', 1206–1219.', '面积：' + CLIO_NGO[1] + '，1206—1219年。', VPOP))})
TRN = lambda y, v: n('Area: ' + CLIO_NGO[0] + f', {v} thousand km² ({y}).', '面积：' + CLIO_NGO[1] + f'，{v}万平方公里（{y}）。'.replace(f'{v}万', f'{float(v)/10:g}万'), VPOP)
TR_SPEC = {1225: (140.5, 1238, *G, 2.5, 1238, *EA, *TRN('1236–1240', '140.5')), 1258: (140.4, 1280, *G, 2.7, 1280, *EA, *TRN('1279–1293', '140.4')),
           1293: (152.3, 1320, *G, 2.9, 1320, *EA, *TRN('1314–1362, with Ô and Lý from Champa', '152.3')), 1341: (152.3, 1350, *G, 2.9, 1350, *EA, *TRN('1314–1362', '152.3')),
           1369: (133.4, 1369, *G, 2.8, 1369, *EA, *TRN('1363–1374', '133.4')), 1370: (134.3, 1380, *G, 2.9, 1380, *EA, *TRN('1375–1384', '134.3')),
           1407: (40, 1410, *EA, 0.8, 1410, *EST, *n('Area: estimate; no map. Nghệ An, Hóa Châu and Thuận Hóa, held against the Ming.', '面积：估计值；无地图。乂安、化州与顺化，据以抗明。'))}
rows(TRAN, {k: v for k, v in TR_SPEC.items() if k != 1407 or SW['D3'] == 'a'})
if LTR:
    rows(LTR, {1407: TR_SPEC[1407]})
rows(HO, {1400: (133.4, 1402, *G, 2.9, 1402, *EA, *TRN('1385–1406', '133.4'))})
LEN = lambda y, v, pop=VPOPC: n(f'Area: Cliopatria\'s Lê Dynasty ({y}), {v} thousand km².', f'面积：Cliopatria之后黎朝（{y}），{float(v)/10:g}万平方公里。', pop)
TRI = lambda y, v: n(f'Area: Cliopatria\'s "Trịnh lords" ({y}), the Lê realm north of the Gianh river under the Trịnh, {v} thousand km².', f'面积：Cliopatria之“郑主”（{y}），郑主治下灵江以北之黎朝疆域，{float(v)/10:g}万平方公里。', VPOPC)
LE_SPEC = {1424: (50, 1425, *EA, 1.2, 1425, *EST, *n('Area: estimate; no map. Thanh Hóa, Nghệ An, Tân Bình and Thuận Hóa, held by the Lam Sơn army from 1425.', '面积：估计值；无地图。清化、乂安、新平与顺化，1425年起为蓝山军所据。')),
           1428: (151.7, 1440, *G, 3.2, 1440, *EA, *LEN('1429–1474', '151.7')), 1460: (190.5, 1480, *G, 4.0, 1480, *EA, *LEN('1475–1528, with Vijaya from 1471', '190.5')),
           1497: (190.5, 1500, *G, 4.3, 1500, *EA, *LEN('1475–1528', '190.5')), 1533: (135.4, 1550, *GD, 2.0, 1550, *EA, *LEN('1540–1571; the southern court held Thanh Hóa and Nghệ An, and the share of the south under Nguyễn Hoàng is counted to it', '135.4', POPD)),
           1592: (103.1, 1600, *G, 4.0, 1600, *EA, *TRI('1595–1644', '103.1')), 1672: (113.4, 1710, *G, 5.0, 1710, *EA, *TRI('1709–1712', '113.4')),
           1786: (113.3, 1786, *G, 5.0, 1786, *EA, *TRI('1783–1787', '113.3'))}
rows(LE, LE_SPEC)
MCN = lambda y, v, pop=VPOPC: n(f'Area: Cliopatria\'s "Đại Việt" (the Mạc, {y}), {v} thousand km².', f'面积：Cliopatria之“大越”（莫氏，{y}），{float(v)/10:g}万平方公里。', pop)
rows(MAC, {1527: (190.6, 1530, *G, 4.0, 1530, *EA, *MCN('1529–1533', '190.6')), 1540: (67.9, 1550, *G, 2.0, 1550, *EA, *MCN('1540–1594', '67.9', POPD)),
           1592: (13.8, 1660, *G, 0.1, 1660, *EST, *MCN('1653–1682, Cao Bằng', '13.8', POPD))})
TSN = lambda y, v, pop: n(f'Area: Cliopatria\'s Tây Sơn dynasty ({y}), {v} thousand km².', f'面积：Cliopatria之西山朝（{y}），{float(v)/10:g}万平方公里。', pop)
rows(TS, {TS_START: (102.1, 1780, *G, 1.5, 1780, *EST, *TSN('1778–1787', '102.1', POPD)), 1788: (213.9, 1792, *G, 6.0, 1792, *EA, *TSN('1792–1793', '213.9', VPOPC))})
NLN = lambda y, v, c=G: n(f'Area: Cliopatria\'s Nguyễn lords ({y}), {v} thousand km².', f'面积：Cliopatria之阮主（{y}），{float(v)/10:g}万平方公里。')
NDN = lambda y, v: n(f'Area: Cliopatria\'s Nguyễn dynasty ({y}), {v} thousand km².', f'面积：Cliopatria之阮朝（{y}），{float(v)/10:g}万平方公里。', VPOPC)
NG_SPEC = {1600: (89.9, 1610, *G, 0.8, 1610, *EST, *NLN('1572–1652', '89.9')), 1627: (100.6, 1655, *GD, 1.0, 1655, *EST, *NLN('1653–1658, the Trịnh–Nguyễn front north of the Gianh; within 10% of the threshold', '100.6')),
           1672: (98.0, 1705, *G, 1.5, 1705, *EST, *NLN('1702–1708', '98.0')), 1744: (102.1, 1760, *G, 2.0, 1760, *EST, *NLN('1757–1774', '102.1')),
           1774: (102.1, 1774, *G, 2.0, 1774, *EST, *NLN('1757–1774', '102.1')),
           1780: (40, 1782, *EA, 0.6, 1782, *EST, *n('Area: estimate; no map (Cliopatria draws the Nguyễn only from 1791). Gia Định and the Mekong delta.', '面积：估计值；无地图（Cliopatria自1791年始绘阮氏）。嘉定与湄公河三角洲。')),
           1787: (36.0, 1799, *G, 1.0, 1799, *EST, *n('Area: Cliopatria\'s Nguyễn dynasty (1799), Gia Định to Quy Nhơn; 8.4 in 1791.', '面积：Cliopatria之阮朝（1799年），自嘉定至归仁；1791年0.84万。')),
           1802: (296.7, 1810, *G, 7.0, 1810, *EA, *NDN('1803–1833', '296.7')), 1820: (300.6, 1840, *G, 8.0, 1840, *EA, *NDN('1834–1858; Cambodia, annexed 1834–1841, is not drawn', '300.6')),
           1858: (300.6, 1858, *G, 9.0, 1880, *EA, *NDN('1834–1858; 234.2 after the cession of Cochinchina (1862–1867)', '300.6'))}
rows(NG, NG_SPEC)
if HAT:
    rows(HAT, {1708: (15, 1720, *EA, 0.05, 1720, *EST, *n('Area: estimate; no map. The coast from Kampot to Rạch Giá and Cà Mau.', '面积：估计值；无地图。自贡布至迪石、金瓯之沿海。')),
               1736: (20, 1760, *EA, 0.08, 1760, *EST, *n('Area: estimate; no map. The coast from Kampot to Cà Mau with the islands.', '面积：估计值；无地图。自贡布至金瓯之沿海及诸岛。'))})
if PHU:
    rows(PHU, {779: (20, 785, *EA, 0.3, 785, *EST, *n('Area: estimate; the protectorate seat and its delta districts.', '面积：估计值；都护府及三角洲诸州。'))})
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase has a measures row (§7b D9); the polity peak is the maximum over the phases', source=W)

# ------------------------------------------------------------------ 9. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    links = [l for l in links if l[0]]
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
EV = {}
MONGOL = 'P00561'; FR2 = 'P01008'; FR3 = 'P01033'; THON = 'P00891'
# existing events (S129 and earlier): link this batch's polities
for eid, pid, role, marks in [('E00151', AUL, 'affected', 'end'), ('E00589', HO, 'affected', 'end'), ('E01132', ALE, 'party', ''),
                              ('E01133', LY, 'party', ''), ('E01134', LY, 'party', ''), ('E01142', LE, 'party', ''),
                              ('E01145', NG, 'party', ''), ('E01147', NG, 'party', ''), ('E01149', NG, 'party', ''), ('E01150', NG, 'party', '')]:
    d.link_event(eid, pid, role, marks, source=W)
EV['40'] = ev('Trưng sisters\' rebellion', '二征起义', 'evt.revolt', 40, 40, [(TRU, 'party', 'start'), (EHAN, 'affected', '')],
   'In the second month of 40 the Trưng sisters rose against the Han governor Su Ding; Jiuzhen, Rinan and Hepu joined and 65 towns fell (Hou Hanshu ch. 86).',
   '40年二月二征起兵反汉太守苏定，九真、日南、合浦响应，下六十五城（《后汉书》卷86）。', src='enwiki;houhanshu86_ws')
EV['42'] = ev('Ma Yuan\'s campaign in Jiaozhi', '马援征交阯', 'evt.invasion', 42, 43, [(EHAN, 'party', ''), (TRU, 'affected', 'end')],
   'The Han general Ma Yuan defeated the sisters at Lãng Bạc (42) and beheaded them in the fourth month of 43, ending the kingdom (Hou Hanshu ch. 86; enwiki "Trưng sisters\' rebellion").',
   '汉将马援败二征于浪泊（42年），43年四月斩之，其国遂亡（《后汉书》卷86；英文维基“二征起义”）。', src='enwiki;houhanshu86_ws')
EV['544'] = ev('Lý Bí\'s rising', '李贲起义', 'evt.revolt', 541, 544, [(ED, 'party', 'start'), (LIANG, 'affected', '')],
   'Lý Bí drove out the Liang governor Xiao Zi (541), repelled Liang and Champa attacks and proclaimed the kingdom of Vạn Xuân (544) (enwiki "Early Lý dynasty").',
   '李贲逐梁刺史萧谘（541年），击退梁与林邑之攻，建万春国（544年）（英文维基“前李朝”）。')
EV['545'] = ev('Liang reconquest of Jiaozhou', '梁收复交州', 'evt.invasion', 545, 546, [(LIANG, 'party', ''), (ED, 'affected', '')],
   'Chen Baxian defeated Lý Bí at Chu Diên and took Long Biên (545–546); the war went on from the hills and the Dạ Trạch marsh (enwiki "Early Lý dynasty").',
   '陈霸先败李贲于朱鸢，取龙编（545—546年）；战事转入山区与夜泽（英文维基“前李朝”）。')
EV['602'] = ev('Sui conquest of Vạn Xuân', '隋平万春', 'evt.invasion', 602, 602, [(SUI, 'party', ''), (ED, 'affected', 'end')],
   'The Sui general Liu Fang marched on Lý Phật Tử, who surrendered and was sent to Chang\'an (602); Jiaozhou was restored as a Sui province (enwiki "Early Lý dynasty").',
   '隋将刘方进讨李佛子，佛子降，送长安（602年）；交州复为隋土（英文维基“前李朝”）。')
EV['905'] = ev('Khúc Thừa Dụ\'s seizure of Annan', '曲承裕据安南', 'evt.revolt', 905, 906, [(THQ, 'party', 'start'), (TANG, 'affected', '')],
   'Khúc Thừa Dụ seized the protectorate seat at Đại La (905); the Tang court confirmed him as jiedushi of Tĩnh Hải quân (first month of 906) (enwiki "Khúc Thừa Dụ"; Britannica).',
   '曲承裕据大罗都护府（905年）；906年正月唐廷授以静海军节度使（英文维基“曲承裕”；大英百科）。', src='enwiki;britannica_khuc')
EV['930'] = ev('Southern Han invasion of Tĩnh Hải quân', '南汉攻静海军', 'evt.invasion', 930, 930, [(SHAN, 'party', ''), (THQ, 'affected', 'end' if SW['D2'] == 'b' else '')],
   'The Southern Han king Liu Yan sent Li Shouyong and Liang Kezhen to take Đại La and carry off Khúc Thừa Mỹ (seventh month of 930) (enwiki "Dương Đình Nghệ"; Vietnam Law Magazine).',
   '南汉刘龑遣李守鄘、梁克贞取大罗，执曲承美（930年七月）（英文维基“杨廷艺”；《越南法律》杂志）。', src='enwiki;vnlaw_10c')
EV['931'] = ev('Dương Đình Nghệ\'s recapture of Đại La', '杨廷艺收复大罗', 'evt.revolt', 931, 931, [(THD or THQ, 'party', 'start'), (SHAN, 'affected', '')],
   'Dương Đình Nghệ marched from Ái Châu with 3,000 men, took Đại La and expelled the Southern Han governors (931) (enwiki "Dương Đình Nghệ"; Vietnam Law Magazine).',
   '杨廷艺率三千人自爱州出兵，取大罗，逐南汉官吏（931年）（英文维基“杨廷艺”；《越南法律》杂志）。', src='enwiki;vnlaw_10c')
EV['938'] = ev('Battle of Bạch Đằng (938)', '白藤江之战（938年）', 'evt.battle', 938, 938, [(THD or THQ, 'party', 'end'), (SHAN, 'party', '')],
   'Ngô Quyền, having killed Kiều Công Tiễn, destroyed the Southern Han fleet of Liu Hongcao with stakes planted in the river bed; he proclaimed himself king the next year (enwiki; Britannica "Ngo Quyen").',
   '吴权杀矫公羡后，以河床木桩破南汉刘弘操之水军；翌年称王（英文维基；大英百科“吴权”）。', src='enwiki;britannica_ngo_quyen')
EV['944'] = ev('Dương Tam Kha\'s usurpation', '杨三哥篡位', 'evt.coup', 944, 944, [(NGO, 'party', 'phase')],
   'On Ngô Quyền\'s death Dương Tam Kha, regent for Ngô Xương Ngập, took the throne himself; Ngô Xương Văn deposed him in 950 (enwiki "Dương Tam Kha"; Britannica).',
   '吴权死，辅政杨三哥夺吴昌岌之位自立；950年为吴昌文所废（英文维基“杨三哥”；大英百科）。', src='enwiki;britannica_ngo_quyen')
EV['979'] = ev('Assassination of Đinh Tiên Hoàng', '丁先皇遇弑', 'evt.assassination', 979, 979, [(DINH, 'affected', '')],
   'The official Đỗ Thích killed Đinh Bộ Lĩnh and his heir Đinh Liễn (979); the child Đinh Toàn succeeded under the commander Lê Hoàn (enwiki "Đinh dynasty").',
   '杜释弑丁部领及太子丁琏（979年）；幼主丁璿继位，十道将军黎桓辅之（英文维基“丁朝”）。')
EV['981'] = ev('Song–Đại Cồ Việt war (981)', '宋越战争（981年）', 'evt.war', 980, 981, [(ALE, 'party', ''), (NSONG, 'party', '')],
   'The Song invaded to restore the Đinh; Lê Hoàn defeated their land and river forces at Chi Lăng and the Bạch Đằng (981) and later accepted investiture (enwiki "Song–Đại Cồ Việt war").',
   '宋出兵欲复丁氏；黎桓于支棱、白藤江大败宋水陆军（981年），后受宋册封（英文维基“宋越战争”）。')
EV['1075'] = ev('Song–Đại Việt war', '宋越熙宁战争', 'evt.war', 1075, 1077, [(LY, 'party', ''), (NSONG, 'party', '')],
   'Lý Thường Kiệt struck first at Qinzhou, Lianzhou and Yongzhou (1075–1076) and held the Song invasion at the Như Nguyệt river (1077) (enwiki "Song–Đại Việt war").',
   '李常杰先攻钦、廉、邕三州（1075—1076年），于如月江阻宋军（1077年）（英文维基“宋越熙宁战争”）。')
EV['1209'] = ev('Late Lý civil war', '李末内乱', 'evt.civil_war', 1209, 1213, [(LY, 'affected', '')],
   'Quách Bốc\'s rising took the capital (1209); rival princes were set up and the Trần family of Hải Ấp became the court\'s protectors (enwiki "Lý dynasty").',
   '郭卜起兵陷京城（1209年）；诸王相立，海邑陈氏成为朝廷护卫（英文维基“李朝”）。')
EV['1225'] = ev('Abdication of Lý Chiêu Hoàng', '李昭皇禅位', 'evt.succession', 1225, 1225, [(LY, 'affected', 'end'), (TRAN, 'party', 'start')],
   'Trần Thủ Độ arranged the marriage of the child empress to his nephew Trần Cảnh and her abdication in his favour, founding the Trần dynasty (enwiki "Lý dynasty", "Trần dynasty").',
   '陈守度安排幼女帝嫁其侄陈煚并禅位于他，陈朝遂立（英文维基“李朝”“陈朝”）。')
EV['1258'] = ev('First Mongol invasion of Đại Việt', '蒙古第一次入侵大越', 'evt.invasion', 1258, 1258, [(MONGOL, 'party', ''), (TRAN, 'affected', 'phase')],
   'Uriyangkhadai\'s army took Thăng Long and withdrew after the battle of Đông Bộ Đầu; Trần Thái Tông abdicated to Thánh Tông the same year (enwiki "First Mongol invasion of Đại Việt").',
   '兀良合台率军取昇龙，东步头之战后撤退；同年陈太宗禅位于圣宗（英文维基“蒙古第一次入侵越南”）。')
EV['1285'] = ev('Yuan invasions of Đại Việt', '元朝入侵大越', 'evt.invasion', 1285, 1288, [(YUAN, 'party', ''), (TRAN, 'party', '')],
   'Toghan\'s armies twice took Thăng Long (1285, 1287–1288); Trần Hưng Đạo destroyed the Yuan fleet at the Bạch Đằng (April 1288) (enwiki "Second Mongol invasion of Đại Việt", "Battle of Bạch Đằng (1288)").',
   '脱欢两度攻陷昇龙（1285年、1287—1288年）；陈兴道于白藤江全歼元水军（1288年4月）（英文维基）。')
EV['1371'] = ev('Cham sack of Thăng Long', '占婆破昇龙', 'evt.invasion', 1371, 1371, [(CHAMPA, 'party', ''), (TRAN, 'affected', '')],
   'Chế Bồng Nga\'s fleet sailed up the Red River and sacked Thăng Long (1371), again in 1377–1378 after Trần Duệ Tông died at Vijaya (enwiki "Chế Bồng Nga").',
   '制蓬峨水军溯红河而上，攻破昇龙（1371年），陈睿宗死于毗阇耶后又于1377—1378年再破之（英文维基“制蓬峨”）。')
EV['1400'] = ev('Hồ Quý Ly\'s usurpation', '胡季犛篡位', 'evt.coup', 1400, 1400, [(TRAN, 'affected', 'end'), (HO, 'party', 'start')],
   'Hồ Quý Ly forced his grandson Trần Thiếu Đế to abdicate, took the throne and renamed the state Đại Ngu (1400) (enwiki "Hồ dynasty").',
   '胡季犛逼其外孙陈少帝禅位，自立，改国号大虞（1400年）（英文维基“胡朝”）。')
EV['1413'] = ev('Ming suppression of the Later Trần', '明平后陈', 'evt.invasion', 1409, 1414, [(MING, 'party', ''), (LTP, 'affected', 'end')],
   'Zhang Fu defeated Giản Định (1409) and pursued Trùng Quang through Nghệ An and Thuận Hóa until his capture (30 March 1414) (enwiki "Later Trần dynasty"; Ming shi ch. 321).',
   '张辅败简定（1409年），追重光帝于乂安、顺化，1414年3月30日执之（英文维基“后陈朝”；《明史》卷321）。', src='enwiki;mingshi321_ws')
EV['1418'] = ev('Lam Sơn uprising', '蓝山起义', 'evt.revolt', 1418, 1427 if SW['D1'] == 'a' else 1428, [(LE, 'party', 'start'), (MING, 'affected', '')],
   'Lê Lợi rose at Lam Sơn (February 1418), took Nghệ An (1424–1425), the south and the Red River delta, and made the Ming withdraw by the oath of Đông Quan (December 1427) (enwiki "Lam Sơn uprising"; Britannica "Le Loi").',
   '黎利于蓝山起兵（1418年2月），取乂安（1424—1425年）、南方与红河三角洲，以东关盟约（1427年12月）使明军撤出（英文维基“蓝山起义”；大英百科“黎利”）。', src='enwiki;britannica_le_loi')
EV['1427'] = ev('Battle of Chi Lăng–Xương Giang', '支棱—昌江之战', 'evt.battle', 1427, 1427, [(LE if SW['D1'] == 'a' else None, 'party', ''), (MING, 'party', '')],
   'The Lam Sơn army destroyed Liu Sheng\'s relief army at Chi Lăng and Xương Giang (October–November 1427), forcing Wang Tong to negotiate (enwiki "Battle of Chi Lăng–Xương Giang").',
   '蓝山军于支棱、昌江歼灭柳升援军（1427年10—11月），迫王通议和（英文维基）。')
EV['1527'] = ev('Mạc Đăng Dung\'s usurpation', '莫登庸篡位', 'evt.coup', 1527, 1527, [(LE, 'affected', 'end'), (MAC, 'party', 'start')],
   'The general Mạc Đăng Dung forced Lê Cung Hoàng to abdicate and founded the Mạc dynasty (1527) (enwiki "Mạc dynasty").',
   '莫登庸逼黎恭皇禅位，建莫朝（1527年）（英文维基“莫朝”）。')
EV['1533'] = ev('Restoration of the Lê', '黎朝中兴', 'evt.restoration', 1533, 1533, [(LE, 'party', 'start')],
   'Nguyễn Kim enthroned Lê Ninh (Lê Trang Tông) in Sầm Châu and began the war against the Mạc (enwiki "Lê–Mạc War", "Lê Trang Tông").',
   '阮淦于岑州立黎宁（黎庄宗），开始讨莫（英文维基“黎莫战争”“黎庄宗”）。', src='enwiki;britannica_later_le')
EV['1540'] = ev('Mạc submission to the Ming', '莫登庸降明', 'evt.treaty', 1540, 1541, [(MAC, 'party', 'phase'), (MING, 'party', '')],
   'Facing a Ming army, Mạc Đăng Dung submitted at the Nam Quan pass, ceded border districts and accepted Annan\'s downgrading to a commandery (都统使司) (enwiki "Mạc Đăng Dung", "Lê–Mạc War").',
   '面对明军，莫登庸于镇南关投降，割边地，接受安南降为都统使司（英文维基“莫登庸”“黎莫战争”）。')
EV['1592'] = ev('Trịnh capture of Thăng Long', '郑氏取昇龙', 'evt.invasion', 1592, 1592, [(LE, 'party', 'phase'), (MAC, 'affected', 'phase')],
   'Trịnh Tùng took Thăng Long and captured Mạc Mậu Hợp (1592); the Lê court returned to the capital and the Mạc withdrew to Cao Bằng (enwiki "Lê–Mạc War").',
   '郑松取昇龙，执莫茂洽（1592年）；黎廷还都，莫氏退据高平（英文维基“黎莫战争”）。')
EV['1627'] = ev('Trịnh–Nguyễn War', '郑阮之战', 'evt.war', 1627, 1672, [(LE, 'party', ''), (NG, 'party', 'phase')],
   'Seven campaigns between the Trịnh and the Nguyễn across the Gianh river and the walls of Đồng Hới, ended by the truce of 1672 (enwiki "Trịnh–Nguyễn War").',
   '郑阮二氏隔灵江及洞海垒七次交战，1672年议和而止（英文维基“郑阮之战”）。')
EV['1677'] = ev('Trịnh conquest of Cao Bằng', '郑氏取高平', 'evt.invasion', 1677, 1677, [(LE, 'party', ''), (MAC, 'affected', 'end')],
   'Trịnh Tạc\'s army took Cao Bằng and Mạc Kính Vũ fled to the Qing (1677), ending the Mạc (enwiki "Mạc dynasty").',
   '郑柞军取高平，莫敬宇奔清（1677年），莫氏遂亡（英文维基“莫朝”）。')
EV['1771'] = ev('Tây Sơn uprising', '西山起义', 'evt.revolt', 1771, TS_START, [(TS, 'party', 'start'), (NG, 'affected', '')],
   'The brothers Nguyễn Nhạc, Nguyễn Huệ and Nguyễn Lữ rose at Tây Sơn against the regent Trương Phúc Loan (1771) and took Quy Nhơn (1773) (enwiki "Tây Sơn rebellion"; Library of Congress).',
   '阮岳、阮惠、阮侣三兄弟于西山起兵反权臣张福峦（1771年），取归仁（1773年）（英文维基“西山起义”；美国国会图书馆）。', src='enwiki;loc_vietnam')
EV['1774'] = ev('Trịnh invasion of Đàng Trong', '郑军南侵塘中', 'evt.invasion', 1774, 1775, [(LE, 'party', ''), (NG, 'affected', 'phase')],
   'Hoàng Ngũ Phúc led the Trịnh army across the Gianh and took Phú Xuân (early 1775); the lord Nguyễn Phúc Thuần fled south to Quảng Nam and Gia Định (enwiki "Nguyễn lords").',
   '黄五福率郑军越灵江，取富春（1775年初）；阮福淳南逃广南、嘉定（英文维基“阮主”）。')
EV['1785'] = ev('Battle of Rạch Gầm–Xoài Mút', '𤅶涔—吹蛑之战', 'evt.battle', 1785, 1785, [(TS, 'party', ''), (NG, 'affected', 'end'), (RATT, 'affected', '')],
   'Nguyễn Huệ ambushed the Siamese fleet brought by Nguyễn Ánh on the Mekong (19 January 1785); Nguyễn Ánh fled to Bangkok (EBSCO; enwiki).',
   '阮惠于湄公河伏击阮映所引暹罗水军（1785年1月19日）；阮映逃往曼谷（EBSCO；英文维基）。', src='enwiki;ebsco_vn_civil_wars')
EV['1786'] = ev('Tây Sơn capture of Thăng Long', '西山取昇龙', 'evt.invasion', 1786, 1786, [(TS, 'party', ''), (LE, 'affected', 'phase')],
   'Nguyễn Huệ took Phú Xuân and marched north "to support the Lê and destroy the Trịnh", taking Thăng Long (July 1786); Trịnh Khải killed himself (enwiki "Nguyễn Nhạc").',
   '阮惠取富春，以“扶黎灭郑”北上，取昇龙（1786年7月）；郑楷自尽（英文维基“阮岳”）。')
EV['1789'] = ev('Battle of Ngọc Hồi–Đống Đa', '玉回—栋多之战', 'evt.battle', 1788, 1789, [(TS, 'party', ''), (QING, 'party', ''), (LE, 'affected', 'end')],
   'A Qing army under Sun Shiyi restored Lê Chiêu Thống at Thăng Long (November 1788); Quang Trung routed it at Ngọc Hồi and Đống Đa (30 January 1789) and Chiêu Thống fled to China (enwiki; EBSCO).',
   '孙士毅率清军复立黎愍帝于昇龙（1788年11月）；光中帝于玉回、栋多大破之（1789年1月30日），愍帝奔中国（英文维基；EBSCO）。', src='enwiki;ebsco_vn_civil_wars')
EV['1787'] = ev('Nguyễn Ánh\'s return from Siam', '阮映自暹罗返国', 'evt.restoration', 1787, 1788, [(NG, 'party', 'start')],
   'Nguyễn Ánh left Bangkok (1787), took Long Xuyên and retook Gia Định on 1 September 1788, ejecting Nguyễn Lữ (EBSCO; enwiki "Gia Long").',
   '阮映离开曼谷（1787年），取龙川，1788年9月1日收复嘉定，逐阮侣（EBSCO；英文维基“嘉隆帝”）。', src='enwiki;ebsco_vn_civil_wars')
EV['1802'] = ev('Nguyễn conquest of the Tây Sơn', '阮映灭西山', 'evt.invasion', 1801, 1802, [(NG, 'party', 'phase'), (TS, 'affected', 'end')],
   'Nguyễn Ánh took Phú Xuân (June 1801), proclaimed himself emperor Gia Long (1802) and took Thăng Long and Cảnh Thịnh (July 1802) (EBSCO; enwiki "Gia Long").',
   '阮映取富春（1801年6月），称嘉隆帝（1802年），取昇龙、执景盛帝（1802年7月）（EBSCO；英文维基“嘉隆帝”）。', src='enwiki;ebsco_vn_civil_wars')
EV['1858'] = ev('Cochinchina campaign', '交趾支那战役', 'evt.war', 1858, 1862, [(FR2, 'party', ''), (NG, 'affected', 'phase')],
   'A Franco-Spanish expedition attacked Đà Nẵng (September 1858) and took Saigon (1859); by the Treaty of Saigon (1862) the Nguyễn ceded three eastern provinces of Cochinchina (enwiki "Cochinchina campaign").',
   '法西联军攻沱㶞（1858年9月），取西贡（1859年）；依《壬戌条约》（1862年）阮朝割南圻东三省（英文维基“交趾支那战役”）。')
EV['1883'] = ev('Harmand Treaty', '癸未和约', 'evt.treaty', 1883, 1883, [(FR3, 'party', ''), (NG, 'party', 'end')],
   'After the French took the Thuận An forts, the court of Hiệp Hòa signed the Harmand Treaty (25 August 1883), accepting a French protectorate over Annam and Tonkin (enwiki "Treaty of Huế (1883)").',
   '法军取顺安炮台后，协和帝朝廷签《癸未和约》（1883年8月25日），接受法国对安南、东京之保护（英文维基“顺化条约（1883年）”）。')
EV['1744'] = ev('Nguyễn Phúc Khoát\'s royal title', '阮福阔称王', 'evt.reform', 1744, 1744, [(NG, 'party', 'phase')],
   'Nguyễn Phúc Khoát took the title Võ vương, cast a royal seal and remade the court, dress and offices on the royal model, ending the lords\' status as Lê governors in all but name (enwiki "Nguyễn lords").',
   '阮福阔称武王，铸王印，依王制更定朝仪、服制与官制，阮主除名义外已不复为黎朝镇守（英文维基“阮主”）。')
if HAT:
    EV['1771h'] = ev('Siamese capture of Hà Tiên', '暹罗取河仙', 'evt.invasion', 1771, 1771, [(THON, 'party', ''), (HAT, 'affected', 'end')],
       'Taksin\'s army and fleet devastated Hà Tiên (1771) after Mạc Thiên Tứ had sheltered the Ayutthaya princes; Mạc Thiên Tứ fled to Trấn Giang (enwiki "Principality of Hà Tiên").',
       '郑信水陆军荡平河仙（1771年），因鄚天赐收留阿瑜陀耶王子；鄚天赐走镇江（英文维基“河仙镇”）。')

# ------------------------------------------------------------------ 10. relations
def rel(a, b, t, **kw):
    if a and b:
        d.add_relation(a, b, t, **kw)
d.delete_relation(TS, NG, 'succeeded_by', reason='V18: the Nguyễn polity starts in 1600 (R6), before the Tây Sơn; replaced by merged_into 1802', source=W)
rel(TS, NG, 'merged_into', start=1802, certainty='certain', source='enwiki;ebsco_vn_civil_wars', note_en='Nguyễn Ánh\'s conquest of the Tây Sơn (1801–1802)', note_zh='阮映灭西山（1801—1802年）')
rel(AUL, NANYUE, 'merged_into', start=-179, certainty='probable', source=W, note_en='Zhao Tuo\'s conquest (179 BCE in the Toàn thư)', note_zh='赵佗征服（《全书》作前179年）')
rel(TRU, EHAN, 'merged_into', start=43, certainty='certain', source='enwiki;houhanshu86_ws', note_en='Ma Yuan\'s reconquest (43)', note_zh='马援再征服（43年）')
rel(ED, SUI, 'merged_into', start=602, certainty='certain', source=W, note_en='Liu Fang\'s campaign (602)', note_zh='刘方之役（602年）')
rel(THD or THQ, NGO, 'succeeded_by', certainty='certain', source='enwiki;britannica_ngo_quyen', note_en='Ngô Quyền, Dương Đình Nghệ\'s general and son-in-law, killed Kiều Công Tiễn and made himself king (938–939)', note_zh='杨廷艺之部将兼女婿吴权杀矫公羡，自立为王（938—939年）')
if THD:
    rel(THD, THQ, 'restoration_of', certainty='probable', source='enwiki;vnlaw_10c', note_en='Dương Đình Nghệ restored the autonomous circuit after the Southern Han occupation (931); a new polity under §3.3 criterion 1 (S132 D2 b)', note_zh='杨廷艺于南汉占领后恢复自治之镇（931年）；依§3.3第1条另为一政权（S132 D2 b）')
rel(HO, MING, 'merged_into', start=1407, certainty='certain', source='enwiki;mingshi321_ws', note_en='Annexed as the province of Jiaozhi (1407)', note_zh='并为交阯布政司（1407年）')
if LTR:
    rel(LTR, TRAN, 'restoration_of', certainty='probable', source='enwiki;mingshi321_ws', note_en='Trần princes restored the dynasty against the Ming (S132 D3 b)', note_zh='陈氏宗室抗明复国（S132 D3 b）')
rel(MAC, MING, 'vassal_of', start=1541, end=1644, certainty='certain', source=W, note_en='Annan downgraded to a commandery with the Mạc as commanders (都统使); nominal suzerainty, the Mạc kept army, revenue and succession', note_zh='安南降为都统使司，莫氏为都统使；名义宗主，莫氏仍自有军队、财赋与继承')
rel(NG, LE, 'vassal_of', start=1600, end=1777, certainty='probable', source='enwiki;ebsco_vn_civil_wars', note_en='The Nguyễn lords recognised the Lê emperors and used their era names while ruling on their own (R6)', note_zh='阮主奉黎帝、用其年号而自行其政（R6）')
if HAT:
    rel(HAT, NG, 'vassal_of', start=1708, end=1771, certainty='certain', source=W, note_en='Mạc Cửu\'s submission (1708); the lords confirmed his son (1736)', note_zh='鄚玖归附（1708年）；阮主承认其子（1736年）')
if PHU:
    rel(PHU, TANG, 'split_from', start=779, certainty='disputed', source=W, note_en='Phùng Hưng held the Annan protectorate seat (tradition)', note_zh='冯兴据安南都护府（传说）')

# ------------------------------------------------------------------ 11. exclusions (S128 screen: records of B4)
def X(**kw):
    return d.add_exclusion(region_id=SEA, **kw)
X(name_en='Văn Lang (Hồng Bàng kings)', name_zh='文郎（鸿庞氏）', start=-2879, end=-258, outcome='i4', related_polity_id=AUL, source=W,
  reason_en='The kingdom of the eighteen Hùng kings over 2,600 years, known only from the 15th-century Đại Việt sử ký toàn thư and earlier legend; enwiki calls the period legendary, and the Đông Sơn culture shows no single polity (S128 C001, recorded in S132)',
  reason_zh='十八代雄王历二千六百年之国，仅见于15世纪《大越史记全书》及更早之传说；英文维基称之为传说时期，东山文化亦未显示单一政权（S128 C001，S132记录）')
X(name_en='Sip Song Chau Tai', name_zh='泰族十二州', start=1600, end=1954, start_precision='century', outcome='i5_v1', related_polity_id=LE, source=W,
  reason_en='Tai Dam, Tai Dón and Tai Daeng chiefdoms of north-west Vietnam under Vietnamese and later French appointment; an autonomous part of the Tonkin protectorate from 1889 and the French Union\'s Tai Federation 1948–1954, never independent (S128 C119, recorded in S132)',
  reason_zh='越南西北黑泰、白泰、红泰诸土司，受越南及后来法国任命；1889年起为东京保护国之自治部分，1948—1954年为法兰西联邦之泰族联邦，从未独立（S128 C119，S132记录）')
if SW['D6'] == 'a':
    X(name_en='Phùng Hưng', name_zh='冯兴', start=791, end=791, outcome='i3', related_polity_id=TANG, source=W,
      reason_en='S132 D6 a: the Tang histories record only the rising of 791 at the Annan protectorate seat (led, in their account, by Du Yinghan), suppressed the same year by Zhao Chang; the Vietnamese traditions disagree on its length (766–791, 779–791, or a reign "of 11 years" from 791) and no territory held for about a year can be dated (S128 C036, S114 D4 rule)',
      reason_zh='S132 D6 a：唐史仅载791年安南都护府之乱（其记为杜英翰所领），同年为赵昌平定；越南传说于其时长各异（766—791年、779—791年或自791年“在位十一年”），无法确定其保有土地约一年（S128 C036，S114 D4规则）')
if SW['D5'] == 'b':
    X(name_en='Principality of Hà Tiên', name_zh='河仙镇', start=1708, end=1832, outcome='i5_v1', related_polity_id=NG, source=W,
      reason_en='S132 D5 b: Mạc Cửu\'s Hà Tiên was a Nguyễn frontier command (trấn) whose heads the lords appointed as commanders (tổng binh), later a Siamese and Nguyễn dependency; annexed 1832 (S128 C117)',
      reason_zh='S132 D5 b：鄚玖之河仙为阮主边镇，其首领由阮主授为总兵，后为暹罗与阮朝之附庸；1832年并入（S128 C117）')

# ------------------------------------------------------------------ 12. flags (§7c, strict): none attested (rows in notes/review/S3-G02-flag-check.csv)

# ------------------------------------------------------------------ 13. Cliopatria crosswalk (§2a)
XW = [(AUL, 'Âu Lạc', 'same', 'Q867227', 'Snapshots −256 to −207', '快照为前256—前207年'),
      (TRU, 'Trưng sisters', 'same', 'Q1207428', 'Snapshot 43–50 (after the polity\'s end)', '快照为43—50年（在政权终结之后）'),
      (ED, 'Early Lý Dynasty', 'same', 'Q2441129', 'Snapshots 546–601', '快照为546—601年'),
      (NGO, 'Ngô Dynasty', 'part', 'Q703919', 'Cliopatria\'s "Ngô Dynasty" draws the Vietnamese state of 947–1406 (Ngô to Hồ) as one entity (S128 date_check +441)', 'Cliopatria之“Ngô Dynasty”将947—1406年之越南国家（吴至胡）绘为一个实体（S128 date_check +441）'),
      (DINH, 'Ngô Dynasty', 'part', 'Q703919', 'Inside Cliopatria\'s "Ngô Dynasty" (947–1406)', '在Cliopatria之“Ngô Dynasty”（947—1406年）内'),
      (ALE, 'Ngô Dynasty', 'part', 'Q703919', 'Inside Cliopatria\'s "Ngô Dynasty" (947–1406)', '在Cliopatria之“Ngô Dynasty”（947—1406年）内'),
      (LY, 'Ngô Dynasty', 'part', 'Q703919', 'Inside Cliopatria\'s "Ngô Dynasty" (947–1406)', '在Cliopatria之“Ngô Dynasty”（947—1406年）内'),
      (TRAN, 'Ngô Dynasty', 'part', 'Q703919', 'Inside Cliopatria\'s "Ngô Dynasty" (947–1406)', '在Cliopatria之“Ngô Dynasty”（947—1406年）内'),
      (HO, 'Ngô Dynasty', 'part', 'Q703919', 'Inside Cliopatria\'s "Ngô Dynasty" (947–1406)', '在Cliopatria之“Ngô Dynasty”（947—1406年）内'),
      (LE, 'Lê Dynasty', 'same', 'Q10800789', 'Snapshots 1429–1571', '快照为1429—1571年'),
      (LE, 'Trịnh lords', 'contains', 'Q2267508', 'Cliopatria draws the Lê realm under the Trịnh as "Trịnh lords" (1572–1787); here effective_ruler rows of the Lê dynasty (S128 C115)', 'Cliopatria将郑主治下之黎朝绘为“郑主”（1572—1787年）；此处作后黎朝之effective_ruler行（S128 C115）'),
      (MAC, 'Đại Việt', 'same', 'Q1317991', 'Snapshots 1529–1833 matched to the Mạc (Wikidata of the Mạc dynasty); the shapes after 1677 are not the Mạc\'s (S128 C116)', '快照1529—1833年对应莫朝（Wikidata为莫朝）；1677年后之形状非莫氏（S128 C116）'),
      (TS, 'Tây Sơn dynasty', 'same', 'Q1034173', 'Snapshots 1775–1802', '快照为1775—1802年'),
      (NG, 'Nguyễn lords', 'contains', 'Q2301908', 'Cliopatria\'s Nguyễn lords (1572–1775) are the earlier span of the Nguyễn polity (R6)', 'Cliopatria之阮主（1572—1775年）为阮朝政权之早期时段（R6）'),
      (NG, 'Nguyễn dynasty', 'contains', 'Q6500483', 'Cliopatria\'s Nguyễn dynasty (1791–1884) is the later span', 'Cliopatria之阮朝（1791—1884年）为后期时段')]
for pid, name, rel_, qid, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel_, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 14. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #4 Joseon 1392–1592,
#     #5 Kamakura (the Mongol invasions repelled), #6 Western Qin (typical small state), #18 Benin 1440–1600; Champa and Angkor (S129) for the region.
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
TECH = g('C', 'Wet-rice farming, bronze and iron: the ordinary technology of the region.', '水稻、青铜与铁器：本地区通行技术。')
TECHV = g('C', 'Chinese-style crafts and administration technology; nothing beyond its neighbours.', '中国式工艺与行政技术；未超越邻邦。')
SOC0 = g('C', L + 'no evidence of welfare beyond ordinary village life.', LZ + '除一般村落生活外无民生记载。')
SOCV = g('C', 'Village communes with granaries; no state relief beyond the ordinary.', '村社设仓；国家赈济未逾常例。')
def CC(econ, mil, cult, gov, tech=TECHV, soc=SOCV):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
GOVL = g('C', L + 'a court known only from the chronicles.', LZ + '朝廷仅见于史书。')
RAT = {}
RAT[AUL] = {-257: CC(g('C', L + 'Đông Sơn rice farming and bronze drums.', LZ + '东山文化之稻作与铜鼓。'), g('C', L + 'the crossbow army of the legend; conquered by Nanyue.', LZ + '传说之神弩军；为南越所灭。'),
                    g('C', 'The Cổ Loa citadel with three ramparts.', '三重城垣之古螺城。'), GOVL, tech=TECH, soc=SOC0)}
RAT[TRU] = {40: CC(g('C', L + 'rice and river trade of the delta.', LZ + '三角洲稻作与河运贸易。'), g('C', 'Took 65 towns but fell to Ma Yuan within three years.', '下六十五城，三年内为马援所灭。'),
                   g('C', L + 'remembered in later legend and cult.', LZ + '见于后世传说与祠祀。'), g('C', L + 'a queen over the Lạc lords; taxes abolished (tradition).', LZ + '女王统御雒将；传说罢除赋税。'), tech=TECH, soc=SOC0)}
RAT[ED] = {544: CC(g('C', L + 'the delta economy under war.', LZ + '战时之三角洲经济。'), g('C', 'Repelled Liang and Lâm Ấp, then beaten by Chen Baxian (545).', '击退梁与林邑，后为陈霸先所败（545年）。'),
                   g('C', 'The Khai Quốc pagoda (later Trấn Quốc).', '开国寺（后之镇国寺）。'), g('C', 'An imperial title and a court of officials on the Chinese model.', '称帝，仿中国之制设百官。')),
           548: CC(g('C', L + 'guerrilla economy of the marsh.', LZ + '夜泽之游击经济。'), g('C', 'Guerrilla war from the Dạ Trạch marsh; Long Biên retaken (550).', '自夜泽游击；收复龙编（550年）。'),
                   g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', L + 'a divided realm with a rival line in the hills.', LZ + '国土分裂，山中另有对立一系。')),
           571: CC(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'Surrendered to the Sui without battle (602).', '不战而降隋（602年）。'),
                   g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', L + 'a court at Ô Diên under nominal Chen and Sui authority.', LZ + '都乌鸢，名义上奉陈、隋。'))}
THR = {905: CC(g('C', 'Khúc Hạo\'s fair taxes and lighter corvée (Toàn thư).', '曲颢均赋税、宽徭役（《全书》）。'), g('C', L + 'held the circuit until the Southern Han invasion.', LZ + '守镇至南汉入侵。'),
               g('C', L + 'little recorded.', LZ + '记载甚少。'), g('B', 'Khúc Hạo reorganised districts and registers on his own authority.', '曲颢自主整编州县与户籍。')),
       931: CC(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('B', 'Expelled the Southern Han garrison with a small army (931).', '以少数兵力逐南汉驻军（931年）。'),
               g('C', L + 'little recorded.', LZ + '记载甚少。'), GOVL),
       937: CC(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'Called in the Southern Han against his rivals.', '引南汉以抗政敌。'),
               g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'A usurper who murdered his lord.', '弑主自立之篡位者。'))}
RAT[THQ] = THR if SW['D2'] == 'a' else {905: THR[905]}
if THD:
    RAT[THD] = {931: THR[931], 937: THR[937]}
RAT[NGO] = {939: CC(g('C', L + 'the delta economy after independence.', LZ + '独立后之三角洲经济。'), g('C', 'The army that won the Bạch Đằng; no war in these years.', '白藤江之胜军；此期无战事。'),
                    g('C', 'Cổ Loa chosen as capital to recall Âu Lạc.', '择古螺为都以承瓯雒。'), g('C', 'A royal court with officials and ritual on the Chinese model.', '仿中国之制设官定仪之王廷。')),
            944: CC(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', L + 'risings in the provinces.', LZ + '各地叛乱。'), g('C', L + 'little recorded.', LZ + '记载甚少。'),
                    g('D', 'A regent\'s usurpation of the throne.', '辅政篡位。')),
            950: CC(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'Unable to subdue the local strongmen; the king died in battle (965).', '不能平地方豪强；王战死（965年）。'),
                    g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'Two kings sharing a weakening throne amid local warlords.', '二王共治，王权衰弱，豪强并起。'))}
RAT[DINH] = {968: CC(g('C', 'First coinage (Thái Bình hưng bảo).', '首铸钱币（太平兴宝）。'), g('B', 'Defeated the Twelve Warlords and reunified the delta.', '平十二使君，统一三角洲。'),
                     g('C', 'Buddhist hierarchy and monk-officials (971).', '设僧统与僧官（971年）。'), g('B', 'An imperial state with ten army circuits and harsh law.', '设十道军之帝国，刑法严峻。'))}
RAT[ALE] = {980: CC(g('C', 'Ploughing ceremonies and canals in the south (Toàn thư).', '藉田之礼与南方开渠（《全书》）。'), g('A', 'Routed the Song invasion (981) and sacked the Cham capital Indrapura (982).', '大败宋军（981年），破占婆都城因陀罗补罗（982年）。'),
                    g('C', 'Monk-diplomats such as Đỗ Pháp Thuận.', '杜法顺等僧人兼任外交。'), g('C', 'Princes as provincial governors; a disputed succession (1005).', '诸王分镇各地；1005年诸子争位。'))}
RAT[LY] = {1009: CC(g('B', 'Coinage, land reclamation and dikes around Thăng Long.', '铸钱、垦田与昇龙周边筑堤。'), g('B', 'Campaigns against Champa (1044) and the northern hill chiefs.', '征占婆（1044年）与北方山区酋长。'),
                    g('B', 'Buddhist temples and the Thăng Long edict of 1010.', '佛寺与1010年迁都诏。'), g('B', 'A centralised court and the Hình thư code (1042).', '中央集权之朝廷与《刑书》（1042年）。')),
           1054: CC(g('B', 'Agricultural growth, dikes and trade with the Song.', '农业增长、筑堤与对宋贸易。'), g('A', 'Lý Thường Kiệt struck Song China and held its invasion (1075–1077); Champa ceded three provinces (1069).', '李常杰攻宋并阻其入侵（1075—1077年）；占婆割三州（1069年）。'),
                    g('A', 'Temple of Literature (1070), the national academy (1076) and the One Pillar Pagoda.', '文庙（1070年）、国子监（1076年）与独柱寺。'), g('A', 'Civil examinations from 1075 and a bureaucracy recruited by merit.', '1075年起科举取士，以才选官。'), tech=g('B', 'River dikes of the Red River delta (Cơ Xá dike, 1108).', '红河三角洲河堤（1108年机舍堤）。')),
           1128: CC(g('B', 'Prosperous delta agriculture.', '三角洲农业繁荣。'), g('C', 'Defensive wars with Champa and the Khmer.', '与占婆、高棉之防御战。'),
                    g('B', 'Buddhist patronage and the Song investiture of the King of Annan (1164).', '崇佛；宋封安南国王（1164年）。'), g('B', 'Stable regencies under Đỗ Anh Vũ and Tô Hiến Thành.', '杜英武、苏宪诚辅政，朝局稳定。')),
           1175: CC(g('C', 'Famines and court extravagance (Toàn thư).', '饥荒与宫廷奢靡（《全书》）。'), g('D', 'Civil war: rebels took the capital (1209).', '内战：乱军陷京城（1209年）。'),
                    g('B', 'Buddhist culture continued.', '佛教文化延续。'), g('D', 'Factional strife and a court dependent on the Trần family.', '党争；朝廷依附陈氏。'))}
TRR = {1225: CC(g('B', 'Land reclamation and new dikes (đê quai vạc, 1248).', '垦田与新堤（1248年鼎耳堤）。'), g('B', 'Withstood the first Mongol invasion (1258).', '抵御第一次蒙古入侵（1258年）。'),
                g('B', 'The first national history, Đại Việt sử ký (1272, begun in this reign).', '首部国史《大越史记》（1272年，始修于此期）。'), g('B', 'Trần Thủ Độ\'s reforms of the land registers and examinations.', '陈守度改革田簿与科举。')),
       1258: CC(g('B', 'Recovery after the Mongol wars; trade at Vân Đồn.', '抗元战后之恢复；云屯贸易。'), g('A', 'Defeated the Yuan invasions of 1285 and 1287–1288 at the Bạch Đằng.', '击败1285与1287—1288年元军入侵，白藤江之战。'),
                g('A', 'Trần Hưng Đạo\'s writings and the Trúc Lâm Zen school.', '陈兴道之《檄将士文》与竹林禅派。'), g('A', 'Retired-emperor system and a cohesive princely elite (Diên Hồng conference, 1284).', '太上皇制度与团结之宗室（1284年延洪会议）。'), tech=g('B', 'River warfare with staked channels and fire weapons.', '以木桩布阵之河战与火器。')),
       1293: CC(g('B', 'Trade and the gains of Ô and Lý (1306).', '贸易与得乌、里二州（1306年）。'), g('B', 'Campaigns in Champa and Laos.', '征占婆与哀牢。'),
                g('A', 'Chữ Nôm poetry and the Trúc Lâm school at its height.', '字喃诗歌与竹林禅派之鼎盛。'), g('B', 'Examination bureaucracy under princely leadership.', '宗室主导下之科举官僚。')),
       1341: CC(g('C', 'Famines and peasant risings (Toàn thư).', '饥荒与农民起事（《全书》）。'), g('C', 'Lost ground to Champa.', '对占婆失地。'),
                g('B', 'Chu Văn An and Confucian scholarship.', '朱文安与儒学。'), g('D', 'Misrule of Dụ Tông; Chu Văn An\'s memorial ignored.', '裕宗失政；朱文安上疏不纳。')),
       1369: CC(g('C', 'Famine years continued.', '饥荒延续。'), g('C', L + 'no wars recorded.', LZ + '无战事记载。'), g('C', L + 'a short usurpation.', LZ + '短暂篡位。'), g('D', 'A usurper outside the Trần house.', '陈氏以外之篡位者。')),
       1370: CC(g('C', 'War damage from the Cham raids.', '占婆入侵之战祸。'), g('D', 'Thăng Long sacked by Chế Bồng Nga (1371, 1377–1378).', '昇龙为制蓬峨所破（1371、1377—1378年）。'),
                g('B', 'Confucian scholarship and Nôm writing.', '儒学与字喃著述。'), g('C', 'Hồ Quý Ly\'s reforms within a weakened court.', '朝廷衰弱中之胡季犛改革。')),
       1407: CC(g('D', 'Wartime economy in two provinces.', '两省之战时经济。'), g('C', 'Won at Bô Cô (1408) before defeat by Zhang Fu.', '布姑之胜（1408年），后为张辅所败。'),
                g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', L + 'a court in the field.', LZ + '行在之朝廷。'))}
RAT[TRAN] = {k: v for k, v in TRR.items() if k != 1407 or SW['D3'] == 'a'}
if LTR:
    RAT[LTR] = {1407: TRR[1407]}
RAT[HO] = {1400: CC(g('B', 'Paper money (1396) and limits on landholding.', '发行纸币（1396年），限制占田。'), g('D', 'Conquered by the Ming within a year (1406–1407).', '一年内为明所灭（1406—1407年）。'),
                    g('B', 'Nôm promoted for edicts and translations of the classics.', '以字喃颁诏、译经。'), g('B', 'Far-reaching reforms: census, land limits, examinations.', '深远改革：户籍、限田、科举。'),
                    tech=g('B', 'Hồ Nguyên Trừng\'s firearms and the stone citadel of Tây Đô (World Heritage).', '胡元澄之火器与西都石城（世界遗产）。'))}
LER = {1424: CC(g('C', 'War economy of the liberated provinces.', '光复诸省之战时经济。'), g('A', 'Destroyed the Ming armies at Tốt Động (1426) and Chi Lăng (1427).', '崒洞（1426年）、支棱（1427年）大破明军。'),
                g('C', 'Nguyễn Trãi\'s letters to the Ming generals.', '阮廌致明将书。'), g('C', 'A rebel kingdom with a nominal Trần emperor.', '另立陈氏名义皇帝之起义政权。')),
       1428: CC(g('B', 'Land redistribution (quân điền) and recovery after the war.', '均田与战后恢复。'), g('B', 'A large standing army, partly demobilised to farm.', '大规模常备军，部分寓兵于农。'),
                g('A', 'Nguyễn Trãi\'s Bình Ngô đại cáo (1428), a national declaration.', '阮廌《平吴大诰》（1428年）。'), g('B', 'New central offices; regencies for child emperors.', '新设中央官署；幼帝辅政。'), soc=g('B', 'Equal-field allotments of communal land.', '公田均分之均田制。')),
       1460: CC(g('A', 'Hồng Đức land registers, dikes and settlement in the south.', '洪德田簿、筑堤与南方垦殖。'), g('A', 'Conquered Vijaya (1471) and invaded Lan Xang (1479).', '取毗阇耶（1471年），征南掌（1479年）。'),
                g('A', 'The Tao Đàn poets and the Đại Việt sử ký toàn thư (1479).', '骚坛诗社与《大越史记全书》（1479年）。'), g('A', 'The Hồng Đức code and a nationwide examination bureaucracy.', '《洪德律》与全国科举官僚。'),
                tech=g('B', 'Firearms and mapping (Hồng Đức atlas).', '火器与舆图（洪德版图）。'), soc=g('B', 'The code protected women\'s property rights.', '律法保护妇女财产权。')),
       1497: CC(g('C', 'Court extravagance and building (Cửu Trùng palace).', '宫廷奢靡与营造（九重台）。'), g('C', 'Internal wars against risings.', '平定内乱。'),
                g('B', 'Literature of the Lê court continued.', '黎朝宫廷文学延续。'), g('D', 'Tyrannical emperors and court coups (1509, 1516).', '暴君与宫廷政变（1509、1516年）。')),
       1533: CC(g('C', 'Thanh Hóa and Nghệ An at war.', '清化、乂安处于战时。'), g('B', 'Reconquered the south and held the Mạc for sixty years.', '收复南方，与莫氏相持六十年。'),
                g('C', L + 'a court in the field.', LZ + '行在之朝廷。'), g('C', 'Dual rule by Nguyễn Kim and the Trịnh under the Lê.', '阮淦及郑氏于黎帝下二元统治。'), soc=g('C', 'War levies on the southern provinces.', '南方诸省之兵役征发。')),
       1592: CC(g('B', 'Trade at Phố Hiến with the Dutch, English and Chinese.', '与荷兰、英国、华商于宪庯贸易。'), g('B', 'Large armies with Western cannon in the Trịnh–Nguyễn war.', '郑阮之战中大军配西洋火炮。'),
                g('B', 'Confucian scholarship and Christian missions (Alexandre de Rhodes).', '儒学与基督教传教（罗历山）。'), g('B', 'The Trịnh\'s parallel administration (phủ chúa) under the Lê.', '黎帝下郑府之平行行政。'), tech=g('B', 'European cannon and shipbuilding adopted.', '采用欧洲火炮与造船。')),
       1672: CC(g('B', 'Commerce, crafts and mining in the north.', '北方之商业、手工业与采矿。'), g('C', 'Peace with the Nguyễn; risings put down in the 1740s.', '与阮氏和平；平1740年代民变。'),
                g('B', 'Lê Quý Đôn\'s encyclopaedic works.', '黎贵惇之百科著述。'), g('C', 'Trịnh rule growing corrupt; land concentration.', '郑氏渐腐；土地兼并。'), soc=g('D', 'Famines and peasant risings of the 1730s–1760s.', '1730—1760年代之饥荒与农民起事。')),
       1786: CC(g('D', 'War and famine in the north.', '北方战乱饥荒。'), g('D', 'Dependent on Tây Sơn and then Qing armies.', '先后依附西山与清军。'),
                g('C', 'Court culture continued.', '宫廷文化延续。'), g('D', 'An emperor without power, who fled to China (1789).', '无实权之皇帝，奔中国（1789年）。'))}
RAT[LE] = {k: v for k, v in LER.items() if k != 1424 or SW['D1'] == 'a'}
RAT[MAC] = {1527: CC(g('B', 'Maritime trade and Mạc ceramics.', '海上贸易与莫朝陶瓷。'), g('C', 'Held the north against the Lê loyalists.', '据北方以抗黎朝勤王军。'),
                     g('B', 'Regular examinations every three years.', '三年一开科。'), g('B', 'A working bureaucracy kept from the Lê.', '沿用黎朝之有效官僚。')),
           1540: CC(g('B', 'Commerce and crafts of the delta.', '三角洲之商业与手工业。'), g('C', 'Long war with the Revival Lê.', '与黎中兴长期交战。'),
                    g('B', 'Examinations and scholars such as Nguyễn Bỉnh Khiêm.', '科举与阮秉谦等学者。'), g('C', 'A Ming tributary commandery; court regencies.', '明之朝贡都统使司；宫廷辅政。')),
           1592: CC(g('D', 'A mountain province.', '山区一省。'), g('D', 'Survived only under Ming and Qing protection.', '仅赖明清庇护而存。'),
                    g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A remnant court in Cao Bằng.', '高平之残余朝廷。'))}
RAT[TS] = {TS_START: CC(g('C', 'Taxes cut and lands redistributed in the conquered south.', '所征服南方减税并重分土地。'), g('A', 'Defeated the Nguyễn, the Siamese (1785) and the Trịnh (1786).', '败阮氏、暹罗（1785年）与郑氏（1786年）。'),
                        g('C', L + 'a peasant court at Quy Nhơn.', LZ + '归仁之农民朝廷。'), g('C', 'Rule by decree of three brothers.', '三兄弟以诏令施治。')),
           1788: CC(g('C', 'Reforms of land and trade under Quang Trung.', '光中帝之田制与贸易改革。'), g('A', 'Routed the Qing at Ngọc Hồi–Đống Đa (1789).', '玉回—栋多大败清军（1789年）。'),
                    g('B', 'Chữ Nôm made the language of state and examinations.', '以字喃为官方与科举用文。'), g('C', 'A realm divided among the brothers; a child emperor after 1792.', '兄弟分治；1792年后幼帝。'))}
NGR = {1600: CC(g('B', 'Hội An as a port for Chinese, Japanese and European trade.', '会安为华人、日本与欧洲之贸易港。'), g('C', L + 'border clashes only.', LZ + '仅有边境冲突。'),
                g('C', 'Buddhist patronage (Thiên Mụ pagoda, 1601).', '崇佛（天姥寺，1601年）。'), g('C', 'A governor\'s administration turned into a lordship.', '镇守之衙门转为主府。')),
       1627: CC(g('B', 'Foreign trade financing the war.', '以外贸资助战争。'), g('A', 'Held off the larger Trịnh armies for 45 years behind the Đồng Hới walls.', '据洞海垒以少抗多四十五年。'),
                g('C', 'Missionary activity and Buddhist culture.', '传教活动与佛教文化。'), g('B', 'A militarised administration on its own laws and registers.', '自有法度与户籍之军事化行政。'), tech=g('B', 'A cannon foundry at Phường Đúc with Portuguese help.', '借葡萄牙之助设铸炮坊于坊铸。')),
       1672: CC(g('B', 'Settlement of the Mekong delta and its rice.', '开拓湄公河三角洲稻作。'), g('B', 'Expansion into Panduranga and the Khmer delta.', '扩张至宾童龙与高棉三角洲。'),
                g('B', 'Buddhist revival under Nguyễn Phúc Chu.', '阮福淍时之佛教复兴。'), g('B', 'Organised provinces (Gia Định, 1698) and registers.', '设省府（嘉定府，1698年），编户籍。')),
       1744: CC(g('B', 'The delta rice trade with China.', '三角洲对华稻米贸易。'), g('B', 'Reached the Gulf of Siam.', '疆域达暹罗湾。'),
                g('B', 'A royal court on the Chinese model at Phú Xuân.', '富春仿中国之制之王廷。'), g('C', 'Heavy taxes under the regent Trương Phúc Loan.', '权臣张福峦当政，赋税繁重。')),
       1774: CC(g('D', 'War devastation and loss of the north.', '战乱荒芜，失北方。'), g('D', 'Driven from Phú Xuân and Gia Định.', '逐出富春与嘉定。'), g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'Lords killed; a teenage heir in the delta.', '阮主遇害；三角洲之少年继承人。')),
       1780: CC(g('D', 'The delta contested by the Tây Sơn.', '三角洲为西山所争。'), g('D', 'Defeated at Rạch Gầm–Xoài Mút (1785).', '败于𤅶涔—吹蛑（1785年）。'), g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'A refugee court relying on Siam.', '依赖暹罗之流亡朝廷。')),
       1787: CC(g('B', 'Gia Định\'s rice exports funded the war.', '嘉定稻米出口资助战争。'), g('A', 'Built a modern fleet and defeated the Tây Sơn (1792–1802).', '建新式水军，击败西山（1792—1802年）。'),
                g('C', 'A war court at Gia Định.', '嘉定之战时朝廷。'), g('B', 'Efficient administration of Gia Định.', '嘉定之有效行政。'), tech=g('B', 'Vauban-style citadel of Saigon (1790) and European ships.', '沃邦式嘉定城（1790年）与欧式船舰。')),
       1802: CC(g('B', 'Roads, the Mandarin Road and granaries.', '修路、官道与粮仓。'), g('B', 'Protectorate over Cambodia.', '保护柬埔寨。'),
                g('B', 'The Huế citadel and court culture.', '顺化京城与宫廷文化。'), g('A', 'The Gia Long code (1815) and a unified administration.', '《嘉隆律》（1815年）与统一行政。')),
       1820: CC(g('B', 'Agricultural colonisation and state monopolies.', '农业垦殖与国家专卖。'), g('B', 'Annexed Cambodia (1834–1841), fought Siam.', '并吞柬埔寨（1834—1841年），与暹罗交战。'),
                g('A', 'Nguyễn Du\'s Tale of Kiều and the Huế monuments (World Heritage).', '阮攸《金云翘传》与顺化建筑群（世界遗产）。'), g('A', 'Minh Mạng\'s centralisation: six ministries and 31 provinces.', '明命帝中央集权：六部与三十一省。')),
       1858: CC(g('C', 'Loss of the rice-rich south.', '失去富庶之南方。'), g('D', 'Defeated by France; Cochinchina ceded (1862, 1874).', '败于法国；割南圻（1862、1874年）。'),
                g('B', 'Court scholarship under Tự Đức.', '嗣德帝时之宫廷学术。'), g('C', 'A conservative court resisting reform.', '拒绝改革之保守朝廷。'))}
RAT[NG] = {k: v for k, v in NGR.items() if k != 1780 or SW['D4'] == 'b'}
if HAT:
    RAT[HAT] = {1708: CC(g('B', 'A free port with a mint and trade to Japan and Batavia.', '设铸钱之自由港，贸易远至日本与巴达维亚。'), g('C', L + 'local defence.', LZ + '地方防御。'),
                         g('C', L + 'a Chinese settler town.', LZ + '华人移民城镇。'), g('C', 'A hereditary commander under the Nguyễn.', '阮主下之世袭总兵。')),
                1736: CC(g('B', 'Trade and the opening of the coast to Cà Mau.', '贸易与开拓至金瓯之沿海。'), g('C', 'Defeated Cambodia (1739) but fell to Taksin (1771).', '败柬埔寨（1739年），后为郑信所破（1771年）。'),
                         g('B', 'The Chiêu Anh Các literary society and its poems.', '招英阁诗社及其诗作。'), g('C', 'A hereditary commander under the Nguyễn.', '阮主下之世袭总兵。'))}
if PHU:
    RAT[PHU] = {779: CC(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', L + 'a rising against the Tang.', LZ + '反唐起事。'), g('C', L + 'later cult as Bố Cái Đại Vương.', LZ + '后世祀为布盖大王。'), GOVL)}

RSRC = {AUL: 'enwiki', TRU: 'enwiki;houhanshu86_ws;britannica_trung', ED: 'enwiki;britannica_vn_chinese', NGO: 'enwiki;britannica_ngo_quyen', DINH: 'enwiki',
        ALE: 'enwiki;britannica_later_le', LY: 'enwiki', TRAN: 'enwiki', HO: 'enwiki', LE: 'enwiki;britannica_le_loi;britannica_later_le', MAC: 'enwiki',
        TS: 'enwiki;vnlaw_tayson;ebsco_vn_civil_wars', NG: 'enwiki;ebsco_vn_civil_wars'}
for k in (THQ, THD):
    if k: RSRC[k] = 'enwiki;vnlaw_10c;britannica_khuc'
if HAT: RSRC[HAT] = 'enwiki;loc_vietnam'
if PHU: RSRC[PHU] = 'enwiki'
if LTR: RSRC[LTR] = 'enwiki;mingshi321_ws'
for pid in ALL:
    ids = PH[pid]
    for sid in ids:
        ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
        gr = RAT[pid][int(ph['start'])]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
    assert len(ids) == len(RAT[pid]), (pid, len(ids), len(RAT[pid]))
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source=W)

d.save()
print('S132: switches', SW, 'new', NEW, 'phases', PH)
