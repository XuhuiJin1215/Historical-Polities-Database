"""S136 — S3-G02-G1a: Java 1475–1749 — the first part of the Southeast Asia gap-filling batch G1.
PROPOSED 2026-11-12. Report notes/sessions/2026-11-12-S136-G02-G1a.md. Template: changes/S135_G02_B7.py.

G1 (S128 plan: Java, Bali, Maluku and Sulawesi 1475–1910; 7 polities, 13 adds, 9 groups to test) is split for size (S88 rule:
about 40 phases and 250 ruler rows per batch): G1a Java (this script), G1b Bali (Gelgel–Klungkung, Karangasem, Buleleng,
Mengwi; the other Balinese kingdoms and Selaparang tested; the 1841–1843 contracts under R7), G1c Maluku and Sulawesi
(Ternate, Tidore; Gowa, Bone, Wajo, Luwu, Jailolo, Bacan; Soppeng and the Mandar league, Siau, Bima, Buton tested).

Polities (5): Demak P00741, Cirebon P00743, Kalinyamat P00784, Banten P00800, Mataram P00810.
Adds (S128 plan, R1 b: negeri tested singly): Pajang (C085), Surabaya (C084), Blambangan (C081, D5).
Records: Sumedang Larang (C086) i4; Giri, Pasuruan and Tuban (found in the batch, not in the S128 screen) defer;
the later Blambangan kingdom defer (D5 a).

Switches (recommendation first; see the report):
  D1 Demak's start:
      'a' 1478: Demak stopped its tribute to Majapahit when Girindrawardhana of Daha took Trowulan (1478) and declared its
          independence (enwiki infobox: vassal of Majapahit 1475–1478); nominal start 1475 (Raden Patah's foundation).
    | 'b' 1475 (legacy): from Raden Patah's foundation, the vassal years inside the span.
  D2 Pajang's start (Demak ends 1554 in both, Arya Penangsang killed):
      'a' c. 1554: Hadiwijaya (Jaka Tingkir), adipati of Pajang, defeated and killed Arya Penangsang and took the Demak
          regalia to Pajang, ruling as Demak's successor (enwiki "Joko Tingkir": reigned 1549–1582; "Kingdom of Pajang":
          Adiwijaya seized the throne of Demak after defeating Penangsang); the sultan's title from Giri in 1581 is a phase event.
    | 'b' 1568 (enwiki "Kingdom of Pajang" infobox, which calls 1548–1568 an interregnum): 1554–1568 belongs to no polity.
  D3 Cirebon's end (legacy 1613: Mataram's vassal):
      'a' 1677: Cirebon kept its own house and acted for itself (the war with Banten in 1650) under Mataram's overlordship
          from 1613 (I5 holds: a phase and a vassal_of row); Amangkurat I executed Panembahan Girilaya and held his sons
          hostage (1662), and Sultan Ageng Tirtayasa of Banten crowned two of them separately (1677), splitting the realm
          into Kasepuhan and Kanoman (enwiki infobox: end 1677; Cliopatria to 1676).
    | 'b' 1613 (legacy): Cirebon fails I5 V3 as Mataram's vassal from 1613, fighting its wars (Sumedang 1618–1619, Banten 1650).
  D4 Mataram's end (R7, standards v1.42):
      'a' 1749 (the reading R7 lists): Pakubuwono II ceded the sovereignty of the realm to the VOC on his deathbed
          (December 1749); the VOC's backing of Pakubuwana I, a prince of the house, against Amangkurat III (1704–1705) is
          investiture (the S134/S135 reading: backing one heir of the house).
    | 'b' 1705: the VOC chose the ruler (Pakubuwana I over the reigning Amangkurat III; R7: "the VOC's choice of the ruler
          fails V1") and the treaty of 1705 gave it a garrison in the kraton and the right to build forts anywhere in Java.
  D5 Blambangan (S128 C081):
      'a' add c. 1513–1597: the Hindu kingdom of the eastern salient, from Menak Pentor, the king Tomé Pires's informants
          named (fl. 1513), to the conquest by Pasuruan in which the royal family was killed (Babad Gumi 1598; Dutch report
          of 1601); a tributary of Gelgel in the 16th century (I5 holds); the later kingdom of Tawangalun (1633–1639,
          1659–1697) and the Balinese-dependent Blambangan to the VOC conquest (1767–1768) recorded defer.
    | 'b' recorded defer as a whole, to the region close.

Run from the repo root:  python changes/S136_G02_G1a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S136_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
d = Data('.', session='S136')
DATE = '2026-11-12'
W = 'enwiki'
DEM, CIR, KAL, BAN, MAT = 'P00741', 'P00743', 'P00784', 'P00800', 'P00810'
MAJ, SUNDA, PORT, VOC, ACEH, JOHOR = 'P00616', 'P00289', 'P00528', 'P00812', 'P00755', 'P00785'
SEA = 'reg.southeast_asia'

# ------------------------------------------------------------------ sources
for args in [
        ('britannica_mataram', 'Encyclopaedia Britannica, "Mataram" (historical kingdom, Indonesia)', 'https://www.britannica.com/place/Mataram-historical-kingdom-Indonesia', DATE,
         'Read through search extracts: a large kingdom in Java dated c. 1576–1755; originally a vassal of Pajang, it became powerful under Senapati, who defeated Pajang and became its first king; under Sultan Agung (from 1613) it expanded to include most of Java'),
        ('britannica_java_islam', 'Encyclopaedia Britannica, "Indonesia: Muslims in Java"', 'https://www.britannica.com/place/Indonesia/Muslims-in-Java', DATE,
         'Read through a search extract: the coastal rulers of the Islamic sultanate of Demak sought in the first half of the 16th century to rule a great Javanese kingdom; when Demak expanded inland its armies were halted in the mid-16th century by the kingdom of Pajang, and some years later Mataram came to the fore'),
        ('sluglett2012', 'Peter Sluglett, "Islam in Southeast Asia", Middle East Institute, NUS, Insight No. 55 (1 March 2012)', 'https://mei.nus.edu.sg/wp-content/uploads/2012/03/Download-Insight-55-Sluglett-HERE2.pdf', DATE,
         'Read through a search extract: the origins of the sultanate of Demak (1511–50) are obscure; much of its power was dissipated when Trenggana was killed in a jihad against the Hindu state of Pasuruan in 1546; Senapati\'s career cannot be precisely reconstructed from the chronicles'),
        ('jss_demak2016', 'Journal of Social Studies (Universitas Negeri Yogyakarta), September 2016, article on the Demak sultanate (DOAJ)', 'https://doaj.org/article/fdd5391a6ff042f4a5ccdccccdaa0412', DATE,
         'Read through a search extract: Kasultanan Demak, the first Islamic sultanate in Java, founded by Raden Patah in 1478, previously a vassal duchy of Majapahit')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')
T_B = ('Evidence tier B (I4 v1.24): no contemporary record in the first half; ', '证据等级B（I4 v1.24）：前半期无同时代记载；')
R1N = ('Negeri tested singly (standards v1.42 R1 b): ', '“国”（negeri）逐一检验（标准v1.42 R1 b）：')

# ------------------------------------------------------------------ 1. polities: enwiki titles, founders
for pid, title, src in [(DEM, 'Demak Sultanate', 'enwiki;jss_demak2016'), (CIR, 'Sultanate of Cirebon', W), (KAL, 'Kalinyamat Sultanate', W),
                        (BAN, 'Banten Sultanate', W), (MAT, 'Mataram Sultanate', 'enwiki;britannica_mataram')]:
    d.set_polity(pid, enwiki=title, source=src)
d.set_polity(DEM, founder_zh='拉登·帕塔', source=W)
d.set_polity(KAL, founder_en='Ratu Kalinyamat (Ratna Kencana)', founder_zh='卡利尼亚马特女王（拉特娜·坚卡娜）', source=W)
d.set_polity(MAT, founder_en='Senapati (Sutawijaya)', founder_zh='森纳帕蒂（苏塔维查亚）', source='enwiki;britannica_mataram')

# ------------------------------------------------------------------ 2. adds (S128 screening)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='IDN', region=SEA):
    pid = d.add_polity(fields={'region_id': region, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

PAJ_START = 1554 if SW['D2'] == 'a' else 1568
PAJ_NOTE = (('Counted from c. 1554, when Hadiwijaya (Jaka Tingkir), adipati of Pajang and son-in-law of Trenggana, had Arya Penangsang of Jipang killed and took the regalia of Demak to Pajang, ruling the interior as Demak\'s successor (enwiki "Joko Tingkir": reigned 1549–1582; S136 D2 a); the infobox of "Kingdom of Pajang" dates it from 1568 and calls 1548–1568 an interregnum. '
             if SW['D2'] == 'a' else
             'Counted from 1568 (enwiki "Kingdom of Pajang" infobox; S136 D2 b), the infobox treating 1548–1568 as an interregnum after Trenggana\'s death; Hadiwijaya had defeated Arya Penangsang about 1554. '),
            ('自约1554年起算：其时巴章之主（adipati）、特伦加纳之婿哈迪维查亚（贾卡·廷吉尔）使人杀吉邦之阿里亚·佩南桑，迁淡目王器于巴章，以淡目继承者之身份统治内陆（英文维基“贾卡·廷吉尔”：在位1549—1582年；S136 D2 a）；“巴章王国”信息框自1568年起算，并称1548—1568年为空位期。'
             if SW['D2'] == 'a' else
             '自1568年起算（英文维基“巴章王国”信息框；S136 D2 b），该信息框以特伦加纳卒后之1548—1568年为空位期；哈迪维查亚约于1554年击败阿里亚·佩南桑。'))
PAJ = newp('pajang', tier='B', fields={'name_en': 'Kingdom of Pajang', 'name_zh': '巴章王国', 'enwiki': 'Kingdom of Pajang', 'founder_en': 'Hadiwijaya (Jaka Tingkir)', 'founder_zh': '哈迪维查亚（贾卡·廷吉尔）'},
    spans=[{'start': PAJ_START, 'end': 1586, 'start_precision': 'circa' if SW['D2'] == 'a' else '', 'certainty': 'probable', 'source': 'enwiki;britannica_java_islam',
            'note_en': 'S3-G02-G1a (S136): the interior kingdom of central Java at Pajang (near Surakarta) that succeeded Demak. ' + R1N[0] + PAJ_NOTE[0] + 'Pajang halted Demak\'s inland expansion (Britannica), took Blora and Kediri, and in 1581 the princes of eastern Java, convened at Giri by Sunan Prapen, acknowledged Hadiwijaya as sultan. After his death (1582) Arya Pangiri of Demak took the throne; Prince Benawa, the heir, and Senapati of Mataram defeated him, and Benawa submitted Pajang to Mataram (1586). ' + T_B[0] + 'the kingdom is known from the Javanese chronicles (Babad Tanah Jawi) and the Giri tradition; the first European records of central Java (Dutch, from 1596) fall after its end.',
            'note_zh': 'S3-G02-G1a（S136）：中爪哇内陆以巴章（近梭罗）为中心、继淡目而起之王国。' + R1N[1] + PAJ_NOTE[1] + '巴章遏止淡目之内陆扩张（大英百科），取布洛拉与谏义里；1581年东爪哇诸侯应苏南·普拉彭之召会于吉利，尊哈迪维查亚为苏丹。其卒（1582年）后淡目之阿里亚·庞吉里夺位；继承人贝纳瓦王子与马打兰之森纳帕蒂败之，贝纳瓦以巴章降于马打兰（1586年）。' + T_B[1] + '该国见于爪哇编年史（《爪哇国史》）与吉利传说；中爪哇之最早欧洲记载（荷兰，1596年起）在其亡后。'}],
    phases=[P(PAJ_START, 1583, 'Hadiwijaya (Jaka Tingkir)', '哈迪维查亚（贾卡·廷吉尔）',
              'From Hadiwijaya\'s rule at Pajang (' + ('c. 1554' if SW['D2'] == 'a' else '1568') + '): the regalia of Demak at Pajang, the fief of Mataram given to Ki Ageng Pamanahan, the conquest of Kediri and the recognition as sultan at Giri (1581), until Arya Pangiri took the throne (1583).',
              '自哈迪维查亚统治巴章（' + ('约1554年' if SW['D2'] == 'a' else '1568年') + '）起：淡目王器移至巴章，以马打兰封予基·阿根·帕马纳汉，征服谏义里，于吉利受尊为苏丹（1581年），至阿里亚·庞吉里夺位（1583年）止。'),
            P(1583, 1586, 'Arya Pangiri and Benawa', '阿里亚·庞吉里与贝纳瓦',
              'Short phase: a change of house (R2, an internal takeover; Ph2 b). From Arya Pangiri of Demak\'s seizure of the throne (1583): Benawa and Senapati\'s war against him, until Benawa submitted Pajang to Mataram (1586).',
              '短阶段：王室更替（R2，内部夺位；Ph2 b）。自淡目之阿里亚·庞吉里夺位（1583年）起：贝纳瓦与森纳帕蒂共讨之，至贝纳瓦以巴章降于马打兰（1586年）止。')],
    src='enwiki;britannica_java_islam', reason='S3-G02-G1a (S136): S128 C085 add (R1 b)')

SBY = newp('surabaya', tier='B', fields={'name_en': 'Duchy of Surabaya', 'name_zh': '泗水公国', 'enwiki': 'Duchy of Surabaya', 'founder_en': '', 'founder_zh': ''},
    spans=[{'start': 1546, 'end': 1625, 'certainty': 'probable', 'source': W,
            'note_en': 'S3-G02-G1a (S136): the principality (kadipaten) of the dukes of Surabaya on the Brantas delta. ' + R1N[0] + 'counted from 1546: a Majapahit dependant with a Muslim lord in Pires\'s time (1513) that submitted to Demak in 1530, it became independent at Trenggana\'s death (1546). It stopped Pajang\'s eastward advance at Japan (Mojokerto, 1589), led the alliance of the east Javanese principalities (Tuban, Kediri, Pasuruan, Lasem, Madura), held Gresik and Sedayu and was overlord of Sukadana and Banjarmasin; the Dutch described it in 1620 as rich and powerful, with a field army of 30,000. Sultan Agung of Mataram defeated its allies (1614–1620) and starved the city into surrender (1625). The dukes\' chronology before Jayalengkara is not dated. ' + T_B[0] + 'the Dutch reports from Gresik (1602–1615) fall in the second half (midpoint 1585); the Portuguese report of 1513 is before the span.',
            'note_zh': 'S3-G02-G1a（S136）：布兰塔斯河三角洲泗水诸公（adipati）之公国。' + R1N[1] + '自1546年起算：皮雷斯时（1513年）为满者伯夷属地而其主已奉伊斯兰教，1530年降于淡目，特伦加纳卒（1546年）而独立。1589年于惹班（今莫佐克托）阻巴章东进，领导东爪哇诸国之盟（厨闽、谏义里、岩望、拉森、马都拉），据锦石与塞达尤，为苏卡达纳与马辰之宗主；荷兰人1620年称其富强，野战军三万。马打兰苏丹阿贡先败其盟邦（1614—1620年），后围城使之饥困而降（1625年）。贾亚冷卡拉以前诸公无确年。' + T_B[1] + '锦石之荷兰报告（1602—1615年）在后半期（中点1585年）；1513年葡萄牙记载在时段之前。'}],
    phases=[P(1546, 1625, 'The dukes of Surabaya', '泗水诸公',
              'The whole span (79 years; one phase, the reigns before Jayalengkara being undated): independence at Trenggana\'s death (1546), the stand against Pajang (1589), the eastern alliance and the VOC post at Gresik (1602–1615), until Mataram\'s conquest (1625).',
              '全时段（79年；贾亚冷卡拉以前诸公无确年，故为一阶段）：特伦加纳卒而独立（1546年），抗巴章（1589年），东方之盟与锦石之荷兰东印度公司商馆（1602—1615年），至马打兰征服（1625年）止。')],
    src=W, reason='S3-G02-G1a (S136): S128 C084 add (R1 b)')

BLA = None
BLA_NOTE = ('the Hindu kingdom of the eastern salient of Java, with its port and seat at Panarukan, the last Hindu-Buddhist state of Java after Majapahit. ' + R1N[0] + 'counted from Menak Pentor, the "heathen" king whom Tomé Pires\'s informants (1512–1515) called the most powerful east of Surabaya; the earlier Mas Sembar and Bima Koncar are genealogy only (v1.16). It was a tributary and buffer of Gelgel in Bali in the 16th century (I5 holds: its own kings), fought Pasuruan for Panarukan, and fell when Pasuruan took Blambangan and killed the royal family (Babad Gumi: 1598; a Dutch report of early 1601: "some years ago"); a Gelgel relief force was being gathered in February 1597. The later kingdom of Tawangalun (1633–1639 and after Mataram\'s withdrawal 1659–1697) and the Blambangan of the Balinese overlords to the VOC conquest (1767–1768) are recorded separately (defer).',
            '爪哇东角之印度教王国，港口与王都在帕纳鲁坎，为满者伯夷之后爪哇最后之印度教—佛教国家。' + R1N[1] + '自梅纳克·彭托尔起算，皮雷斯之报告人（1512—1515年）称其为泗水以东最强之“异教”王；此前之马斯·森巴尔、比马·孔查尔仅见于王系（v1.16）。16世纪为巴厘格尔格尔之朝贡国与屏障（合于I5：自有君主），与岩望争帕纳鲁坎，及岩望取布兰邦安、尽杀王族而亡（《大地史》：1598年；1601年初荷兰报告：“数年前”）；1597年2月格尔格尔方集兵往援。其后陶旺阿伦之王国（1633—1639年，及马打兰撤兵后之1659—1697年）与巴厘宗主下之布兰邦安至荷兰东印度公司征服（1767—1768年）另行记录（暂缓）。')
if SW['D5'] == 'a':
    BLA = newp('blambangan', fields={'name_en': 'Blambangan Kingdom', 'name_zh': '布兰邦安王国', 'enwiki': 'Blambangan Kingdom', 'founder_en': 'Menak Pentor', 'founder_zh': '梅纳克·彭托尔'},
        spans=[{'start': 1513, 'end': 1597, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;cliopatria',
                'note_en': 'S3-G02-G1a (S136) D5 a: ' + BLA_NOTE[0] + ' Cliopatria draws "Blambangan Kingdom" 1519–1743 without the break. ' + T_A[0] + 'Tomé Pires\'s Suma Oriental (1512–1515), at the start; no independent reference could be read, so certainty probable.',
                'note_zh': 'S3-G02-G1a（S136）D5 a：' + BLA_NOTE[1] + 'Cliopatria绘“布兰邦安王国”1519—1743年，未分段。' + T_A[1] + '皮雷斯《东方志》（1512—1515年），在起点；未能读到独立资料，故确定性为probable。'}],
        phases=[P(1513, 1597, 'Menak Pentor and his successors', '梅纳克·彭托尔及其继承者',
                  'The whole span (84 years; one phase, the reigns being known only from floruit years): Menak Pentor (fl. 1513), Gelgel\'s overlordship under Dalem Baturenggong, the wars with Pasuruan over Panarukan and Santaguna (fl. c. 1575), until the conquest by Pasuruan (1597).',
                  '全时段（84年；诸王仅有在位见证之年，故为一阶段）：梅纳克·彭托尔（1513年在位），巴图仁贡时格尔格尔之宗主权，与岩望争帕纳鲁坎之战与桑塔古纳（约1575年在位），至岩望征服（1597年）止。')],
        src='enwiki;cliopatria', reason='S3-G02-G1a (S136) D5 a: S128 C081 add (R1 b)')
NEWP = (PAJ, SBY) + ((BLA,) if BLA else ())

# ------------------------------------------------------------------ 3. names
NAMES = [
    (DEM, 'alternative', 'Demak Bintara', '淡目宾塔拉', '', '', 'Name after the seat (Bintara, earlier Glagah Wangi)', '以王都宾塔拉（原名格拉加旺伊）称之'),
    (CIR, 'alternative', 'Caruban', '查鲁班', '', '', 'Older name of the town and realm (Sundanese "mixture"); Cheroboam in Tomé Pires', '城与国之旧称（巽他语“混合”）；皮雷斯作Cheroboam'),
    (KAL, 'alternative', 'Jepara', '哲帕拉', '', '', 'Name after its port; Japara in Portuguese and Dutch sources ("Rainha de Japara")', '以其港口称之；葡萄牙、荷兰文献作Japara（“哲帕拉女王”）'),
    (BAN, 'alternative', 'Bantam', '万丹（英称）', '', '', 'Contemporary English name of the city and kingdom', '城与国之当时英文名'),
    (MAT, 'historiographic', 'Mataram Islam', '伊斯兰马打兰', '', '', 'Name in Indonesian historiography, to tell it from the Hindu-Buddhist Mataram (P00306)', '印尼史学之称，以别于印度教—佛教之马打兰（P00306）'),
    (MAT, 'alternative', 'Tanah Jawi', '爪哇之地', '', '', 'The realm\'s own name ("land of Java"); Mataram is the name of its heartland', '本国自称（“爪哇之地”）；马打兰为其腹地之名'),
    (PAJ, 'alternative', 'Pajang Sultanate', '巴章苏丹国', '', '', 'Name after the sultan\'s title acknowledged at Giri (1581)', '以1581年于吉利受尊之苏丹称号称之'),
    (SBY, 'alternative', 'Kadipaten Surabaya', '泗水公国（印尼语）', '', '', 'Indonesian and Javanese name; Curubaya in Tomé Pires', '印尼语与爪哇语名；皮雷斯作Curubaya'),
]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 4. spans
DEM_START = 1478 if SW['D1'] == 'a' else 1475
d.set_span(DEM, 1, start=DEM_START, certainty='probable', source='enwiki;jss_demak2016;sluglett2012', drop_phases=True,
           note_en=(('Counted from 1478, when Demak, a Majapahit port fief under Raden Patah, stopped its tribute after Girindrawardhana of Daha took Trowulan and declared its independence (enwiki infobox: vassal of Majapahit 1475–1478; the Journal of Social Studies 2016: founded by Raden Patah in 1478; S136 D1 a); nominal start: 1475 (the traditional foundation by Raden Patah). '
                     if SW['D1'] == 'a' else
                     'Counted from 1475, Raden Patah\'s traditional foundation (S136 D1 b; legacy); a Majapahit port fief until it stopped its tribute in 1478 (enwiki infobox). ')
                    + 'Demak led the north-coast ports, held Jambi and Palembang, defeated Daha (c. 1518), sent fleets against Portuguese Malacca (1513, 1521), took Banten and Sunda Kelapa (1527) and Tuban; Trenggana was killed attacking Pasuruan (1546; Sluglett: "much of the power of Demak was dissipated"). In the succession war Arya Penangsang of Jipang killed Sunan Prawata (1549) and was killed by Hadiwijaya\'s men (1554; enwiki "Arya Penangsang"); Pajang then took the regalia, and Demak continued as a dependent adipati seat (Arya Pangiri). The current Demak article\'s infobox gives 1568 for Penangsang\'s end; Truhart\'s list (enwiki "List of monarchs of Java") follows the Portuguese names (Pate Rodim). ' + T_A[0] + 'Tomé Pires\'s Suma Oriental (1512–1515), within the first half.'),
           note_zh=(('自1478年起算：其时满者伯夷之港口封邑淡目在拉登·帕塔治下，于达哈之吉林德拉瓦尔达纳攻陷特罗武兰后停止纳贡，宣布独立（英文维基信息框：1475—1478年为满者伯夷属国；《社会研究学刊》2016年：拉登·帕塔于1478年建国；S136 D1 a）；名义起始：1475年（传统所记拉登·帕塔建国）。'
                     if SW['D1'] == 'a' else
                     '自1475年拉登·帕塔传统建国起算（S136 D1 b；旧数据）；至1478年停止纳贡前为满者伯夷之港口封邑（英文维基信息框）。')
                    + '淡目为北岸诸港之首，据占碑与巨港，约1518年败达哈，遣舰队攻葡属马六甲（1513、1521年），1527年取万丹与巽他格拉巴，并取厨闽；特伦加纳攻岩望阵亡（1546年；斯鲁格利特：“淡目之力大半耗散”）。继承之争中吉邦之阿里亚·佩南桑杀苏南·普拉瓦塔（1549年），后为哈迪维查亚之人所杀（1554年；英文维基“阿里亚·佩南桑”）；巴章遂取王器，淡目降为附属之公座（阿里亚·庞吉里）。现淡目条信息框以1568年为佩南桑之终；特鲁哈特名录（英文维基“爪哇君主列表”）从葡萄牙所记之名（Pate Rodim）。' + T_A[1] + '皮雷斯《东方志》（1512—1515年），在前半期。'))
CIR_END = 1677 if SW['D3'] == 'a' else 1613
d.set_span(CIR, 1, end=CIR_END, certainty='probable', source=W, drop_phases=True,
           note_en='Counted from 1479, when Sharif Hidayatullah (Sunan Gunungjati) succeeded his uncle Prince Cakrabuana; on 2 April 1482 he refused tribute to Pajajaran, proclaiming Cirebon\'s independence (chronogram), and by Pires\'s time (1512–1515) Cirebon was a Muslim state outside Sunda. Nominal start: 1447 (Cakrabuana\'s court at Pakungwati; the dates of 1445–1447 come from the Carita Purwaka Caruban Nagari, a chronicle of 1720). With Demak it took Banten and Sunda Kelapa (1527) and held Banten as a province until 1552. '
                   + ('From c. 1613 Cirebon was Mataram\'s ally and vassal (enwiki infobox: vassal of Mataram 1613–1705) but kept its own house and acted for itself (its fleet fought Banten off Tanara in 1650; I5 holds; S136 D3 a). Amangkurat I executed Panembahan Girilaya at Plered (1662 in Truhart\'s list) and held his sons hostage while Prince Wangsakerta ran the court; Sultan Ageng Tirtayasa of Banten freed the two elder princes in the Trunajaya war and crowned them separately as Sultan Sepuh and Sultan Anom (1677), dividing the realm into Kasepuhan and Kanoman; the VOC took Cirebon under its protection in 1681. Cliopatria draws "Sultanate of Cirebon" 1482–1676. '
                      if SW['D3'] == 'a' else
                      'Ends in 1613, when Cirebon became Mataram\'s vassal and fought its wars (Sumedang 1618–1619, Banten 1650): I5 V3 fails (S136 D3 b; legacy). The house continued under Mataram\'s overlordship until Banten crowned two princes separately (1677) and the VOC took Cirebon under its protection (1681). ')
                   + T_A[0] + 'Tomé Pires\'s Suma Oriental (1512–1515), within the first half.',
           note_zh='自1479年谢里夫·希达亚图拉（苏南·古农贾迪）继其舅查克拉布阿纳王子起算；1482年4月2日其拒向帕查查兰纳贡，宣布井里汶独立（纪年隐语），皮雷斯时（1512—1515年）井里汶已为巽他之外之穆斯林国家。名义起始：1447年（查克拉布阿纳于帕孔瓦蒂设朝；1445—1447年之年代出自1720年之编年史《查鲁班纪》）。与淡目共取万丹与巽他格拉巴（1527年），至1552年以万丹为其一省。'
                   + ('约1613年起井里汶为马打兰之盟邦与藩属（英文维基信息框：1613—1705年为马打兰藩属），然保有本家王室，自主行事（1650年其舰队于塔纳拉外海与万丹交战；合于I5；S136 D3 a）。阿芒库拉特一世于普雷雷德处死吉利拉亚（特鲁哈特名录作1662年），扣其诸子为质，由旺萨克尔塔王子主持朝政；特鲁纳查亚之乱中万丹之阿根·提尔塔亚萨苏丹救出二长子，分立为苏丹·塞普与苏丹·阿农（1677年），国分为卡塞普汉与卡诺曼；1681年荷兰东印度公司纳井里汶于其保护之下。Cliopatria绘“井里汶苏丹国”1482—1676年。'
                      if SW['D3'] == 'a' else
                      '以1613年井里汶为马打兰藩属、为其征战（苏美丹1618—1619年，万丹1650年）而止：不合I5 V3（S136 D3 b；旧数据）。本家王室在马打兰宗主下延续，至万丹分立二王子（1677年）、荷兰东印度公司纳其于保护之下（1681年）。')
                   + T_A[1] + '皮雷斯《东方志》（1512—1515年），在前半期。')
d.set_span(KAL, 1, certainty='probable', source=W,
           note_en='A duchy (kadipaten) of Demak from 1527 under Ratu Kalinyamat (Ratna Kencana), daughter of Trenggana, and her husband Sultan Hadlirin; after Arya Penangsang killed Sunan Prawata (1549) and then Hadlirin, she declared Kalinyamat, Jepara and their lands a separate kingdom (1549). Jepara sent fleets against Portuguese Malacca (1551, 1574) and to Hitu in Ambon (1565); the Portuguese called her "Rainha de Japara, senhora poderosa e rica". After her death (1579) Arya Jepara ruled until Senapati of Mataram took Jepara (1599; enwiki infobox). ' + T_A[0] + 'the Portuguese accounts of the siege of Malacca of 1551 (Diogo do Couto), within the first half.',
           note_zh='1527年起为淡目之公国，由特伦加纳之女卡利尼亚马特女王（拉特娜·坚卡娜）与其夫哈德利林苏丹治理；阿里亚·佩南桑杀苏南·普拉瓦塔（1549年）及哈德利林后，女王宣布卡利尼亚马特、哲帕拉及其属地另立为国（1549年）。哲帕拉遣舰队攻葡属马六甲（1551、1574年），并援安汶之希图（1565年）；葡萄牙人称之为“哲帕拉女王，富强之主”。其卒（1579年）后阿里亚·哲帕拉在位，至马打兰之森纳帕蒂取哲帕拉（1599年；英文维基信息框）。' + T_A[1] + '葡萄牙人对1551年马六甲之围之记述（迪奥戈·多·科托），在前半期。')
d.set_span(BAN, 1, certainty='probable', source=W,
           note_en='Counted from 1552, when Maulana Hasanuddin, son of Sunan Gunungjati, ruled Banten in his own right (enwiki infobox: independence from Cirebon; 1527–1552 a province of Cirebon and client of Demak). Nominal start: 1527 (the conquest of Banten and Sunda Kelapa). Banten took Pakuan Pajajaran (1579), the pepper lands of Lampung, and became an emporium of the pepper trade; the Dutch (1596) and English (1602) set up posts, and Jayakarta was lost to the VOC (1619). Ends in 1683: in the civil war between Sultan Ageng Tirtayasa and his son Sultan Haji, the VOC rescued Haji (1682) and Ageng surrendered (March 1683); the treaty of 17 April 1684 gave the VOC the pepper monopoly, the expulsion of other Europeans and a garrison (R7, standards v1.42, as read in Stage 2). The peace of 1639 with Batavia (passes for Banten\'s ships, no trade with Maluku) restricted trade but left Banten its foreign relations (England, Denmark, Mecca). Nominally continued to 1813. ' + T_A[0] + 'the Portuguese and Dutch reports (Cornelis de Houtman, 1596), within the first half.',
           note_zh='自1552年起算：其时苏南·古农贾迪之子马乌拉纳·哈桑丁以己名统治万丹（英文维基信息框：脱离井里汶独立；1527—1552年为井里汶之省、淡目之附庸）。名义起始：1527年（取万丹与巽他格拉巴）。万丹取帕坤帕查查兰（1579年）与楠榜胡椒产地，成为胡椒贸易之大港；荷兰（1596年）与英国（1602年）设商馆，查亚卡尔塔为荷兰东印度公司所夺（1619年）。止于1683年：阿根·提尔塔亚萨苏丹与其子哈吉苏丹内战中，荷兰东印度公司救出哈吉（1682年），阿根投降（1683年3月）；1684年4月17日条约给予公司胡椒专营权、逐其他欧洲人及驻军权（R7，标准v1.42，同第二阶段之读法）。1639年与巴达维亚之和约（万丹船只须领通行证，不得与马鲁古贸易）限制贸易，而未夺其对外关系（英国、丹麦、麦加）。名义上延续至1813年。' + T_A[1] + '葡萄牙与荷兰之报告（科内利斯·德·豪特曼，1596年），在前半期。')
MAT_END = 1749 if SW['D4'] == 'a' else 1705
d.set_span(MAT, 1, end=MAT_END, certainty='probable', source='enwiki;britannica_mataram', drop_phases=True,
           note_en='Counted from c. 1584, when Senapati (Sutawijaya) succeeded his father Ki Ageng Pamanahan, holder of the land of Mataram as a fief of Pajang (from 1556 in Truhart\'s list), and began to free it from Pajang\'s control (enwiki infobox); Pajang submitted in 1586 (Britannica dates Mataram c. 1576–1755). Sultan Agung conquered eastern Java and Madura (Surabaya 1625) and besieged Batavia (1628–1629); after the Trunajaya rebellion (1677) the VOC restored Amangkurat II, and VOC-backed princes won the three Javanese wars of succession. '
                   + ('Ends in December 1749, when Pakubuwono II on his deathbed ceded the sovereignty of the realm to the VOC (R7, standards v1.42, as read in Stage 2; S136 D4 a); the VOC\'s backing of Pakubuwana I, a prince of the house, against Amangkurat III (1704–1705) is investiture (the S134/S135 reading of backing one heir of the house). The VOC divided the realm into Surakarta and Yogyakarta at Giyanti (1755). '
                      if SW['D4'] == 'a' else
                      'Ends in 1705, when the VOC installed Pakubuwana I over the reigning Amangkurat III (R7: "the VOC\'s choice of the ruler fails V1"; S136 D4 b) and the treaty of 1705 gave it a garrison in the kraton at Kartasura and the right to build forts anywhere in Java; Pakubuwono II ceded sovereignty in 1749 and the VOC divided the realm at Giyanti (1755). ')
                   + T_A[0] + 'the VOC records from the alliance against Surabaya (1613), within the first half.',
           note_zh='自约1584年起算：其时森纳帕蒂（苏塔维查亚）继其父基·阿根·帕马纳汉——以马打兰之地为巴章封地者（特鲁哈特名录作1556年起）——始脱巴章之控制（英文维基信息框）；1586年巴章降（大英百科以马打兰为约1576—1755年）。阿贡苏丹征服东爪哇与马都拉（1625年取泗水），围巴达维亚（1628—1629年）；特鲁纳查亚之乱（1677年）后荷兰东印度公司扶立阿芒库拉特二世，公司所支持之王子赢得三次爪哇王位继承战争。'
                   + ('止于1749年12月：帕库布沃诺二世临终将国之主权让予荷兰东印度公司（R7，标准v1.42，同第二阶段之读法；S136 D4 a）；公司支持本家王子帕库布沃诺一世以对抗阿芒库拉特三世（1704—1705年）属册封（同S134/S135支持本家继承人之读法）。1755年公司于吉扬提分其国为梭罗与日惹。'
                      if SW['D4'] == 'a' else
                      '止于1705年：荷兰东印度公司立帕库布沃诺一世以代在位之阿芒库拉特三世（R7：“公司择立君主即不合V1”；S136 D4 b），1705年条约给予公司于卡尔塔苏拉王宫驻军及在爪哇任意筑堡之权；1749年帕库布沃诺二世让出主权，1755年公司于吉扬提分其国。')
                   + T_A[1] + '荷兰东印度公司自共抗泗水之盟（1613年）起之记载，在前半期。')

# ------------------------------------------------------------------ 5. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
for pid in NEWP:
    PH[pid] = [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]

rp(DEM, [P(DEM_START, 1518, 'Raden Patah', '拉登·帕塔',
           ('From Demak\'s independence from Majapahit (1478)' if SW['D1'] == 'a' else 'From Raden Patah\'s foundation of Demak (1475)') + ': the Grand Mosque and the Wali Songo, the hegemony over the north-coast ports, Jambi and Palembang, the first expedition against Portuguese Malacca (1513) and the war with Daha, until Raden Patah\'s death (1518).',
           ('自淡目脱离满者伯夷独立（1478年）起' if SW['D1'] == 'a' else '自拉登·帕塔建淡目（1475年）起') + '：大清真寺与九贤，称霸北岸诸港及占碑、巨港，首征葡属马六甲（1513年）与对达哈之战，至拉登·帕塔卒（1518年）止。'),
         P(1518, 1546, 'Pati Unus and Trenggana', '帕蒂·尤努斯与特伦加纳',
           'From Pati Unus\'s accession (1518): the second expedition against Malacca (1521), Trenggana\'s conquests of Banten, Sunda Kelapa and Tuban (1527) and the campaigns into eastern Java, until his death before Pasuruan (1546).',
           '自帕蒂·尤努斯即位（1518年）起：再征马六甲（1521年），特伦加纳取万丹、巽他格拉巴与厨闽（1527年）并征东爪哇，至其阵亡于岩望城下（1546年）止。'),
         P(1546, 1554, 'Sunan Prawata and Arya Penangsang', '苏南·普拉瓦塔与阿里亚·佩南桑',
           'Short phase: the succession war after Trenggana\'s death, with its own character (the vassals breaking away). From Trenggana\'s death (1546): Sunan Prawata, his murder by Arya Penangsang (1549), the secession of Kalinyamat, until Penangsang was killed (1554).',
           '短阶段：特伦加纳卒后之继承之争，自成一期（诸藩离去）。自特伦加纳卒（1546年）起：苏南·普拉瓦塔，其为阿里亚·佩南桑所杀（1549年），卡利尼亚马特自立，至佩南桑被杀（1554年）止。')],
   'enwiki;jss_demak2016;sluglett2012')

CIR_PH = [P(1479, 1527, 'Sunan Gunungjati at Pakungwati', '帕孔瓦蒂之苏南·古农贾迪',
            'From Sunan Gunungjati\'s accession (1479): the refusal of tribute to Pajajaran (1482), the Islamisation of the hinterland and the trade of the port, until the conquest of Banten and Sunda Kelapa (1527).',
            '自苏南·古农贾迪即位（1479年）起：拒向帕查查兰纳贡（1482年），内地伊斯兰化与港口贸易，至取万丹与巽他格拉巴（1527年）止。'),
          P(1527, 1568, 'Gunungjati and the western conquests', '古农贾迪与西方征服',
            'From the conquest of Banten and Sunda Kelapa with Demak (1527): Banten held as a province until 1552, the spread of Islam into Kuningan, Majalengka and Galuh, until Gunungjati\'s death (1568).',
            '自与淡目共取万丹与巽他格拉巴（1527年）起：至1552年以万丹为省，伊斯兰教传入库宁安、马查楞卡与加卢，至古农贾迪卒（1568年）止。'),
          P(1568, 1613, 'Fatahillah and Panembahan Ratu', '法塔希拉与帕内姆巴汉·拉图',
            'From Fatahillah\'s accession (1568): the regency of the general, Panembahan Ratu\'s long reign as a centre of Islamic learning, Mataram\'s rise (Senapati\'s claim of 1595)' + (', until Cirebon became Mataram\'s vassal (c. 1613).' if SW['D3'] == 'a' else ', until Cirebon became Mataram\'s vassal (1613).'),
            '自法塔希拉即位（1568年）起：将军摄政，帕内姆巴汉·拉图长期在位，为伊斯兰学术中心，马打兰兴起（1595年森纳帕蒂之主张），至井里汶为马打兰藩属（约1613年）止。')]
if SW['D3'] == 'a':
    CIR_PH += [P(1613, 1649, 'Panembahan Ratu under Mataram', '马打兰宗主下之帕内姆巴汉·拉图',
                 'From Cirebon\'s submission as Mataram\'s ally and vassal (c. 1613): the campaigns against Sumedang and Ciamis for Sultan Agung (1618–1619) and Mataram\'s siege of Batavia, until Panembahan Ratu\'s death (1649).',
                 '自井里汶以盟邦与藩属附于马打兰（约1613年）起：为阿贡苏丹征苏美丹与恰米斯（1618—1619年），马打兰围巴达维亚，至帕内姆巴汉·拉图卒（1649年）止。'),
               P(1649, 1677, 'Girilaya and the hostage years', '吉利拉亚与人质时期',
                 'From Panembahan Girilaya\'s accession (1649): the naval defeat by Banten off Tanara (1650), his execution at Plered (1662) and the regency of Wangsakerta while his brothers were Mataram\'s hostages, until Banten crowned two sultans (1677).',
                 '自吉利拉亚即位（1649年）起：塔纳拉外海为万丹所败（1650年），其于普雷雷德被处死（1662年），二兄为马打兰人质时旺萨克尔塔摄政，至万丹分立二苏丹（1677年）止。')]
rp(CIR, CIR_PH)

rp(KAL, [P(1549, 1579, 'Ratu Kalinyamat', '卡利尼亚马特女王',
           'From the queen\'s declaration of independence from Demak (1549): the alliance with Hadiwijaya against Arya Penangsang, the fleets against Portuguese Malacca (1551, 1574) and the aid to Hitu (1565), until her death (1579).',
           '自女王宣布脱离淡目独立（1549年）起：与哈迪维查亚共抗阿里亚·佩南桑，遣舰队攻葡属马六甲（1551、1574年），援希图（1565年），至其卒（1579年）止。'),
         P(1579, 1599, 'Arya Jepara', '阿里亚·哲帕拉',
           'From Arya Jepara\'s accession (1579): the port\'s trade under a lesser ruler and Mataram\'s rise, until Senapati took Jepara (1599).',
           '自阿里亚·哲帕拉即位（1579年）起：港口贸易延续，君主势弱，马打兰兴起，至森纳帕蒂取哲帕拉（1599年）止。')])

rp(BAN, [P(1552, 1580, 'Hasanuddin and Maulana Yusuf', '哈桑丁与马乌拉纳·尤素福',
           'From Hasanuddin\'s rule in his own right (1552): the pepper lands of Lampung, the Great Mosque and the conquest of Pakuan Pajajaran under Maulana Yusuf (1579), until Yusuf\'s death (1580).',
           '自哈桑丁以己名统治（1552年）起：楠榜胡椒产地，大清真寺，马乌拉纳·尤素福时取帕坤帕查查兰（1579年），至尤素福卒（1580年）止。'),
         P(1580, 1619, 'Maulana Muhammad and the regency', '马乌拉纳·穆罕默德与摄政时期',
           'From Maulana Muhammad\'s accession as a child (1580): his death before Palembang (1596), the infant Abu al-Mafakhir under regents, the arrival of the Dutch (1596) and English (1602), the civil war of 1602–1609 and Ranamanggala\'s regency, until the fall of Jayakarta (1619).',
           '自马乌拉纳·穆罕默德幼年即位（1580年）起：其阵亡于巨港城下（1596年），幼主阿布·马法希尔由摄政辅政，荷兰（1596年）与英国（1602年）人至，1602—1609年内战与拉纳芒加拉摄政，至查亚卡尔塔陷落（1619年）止。'),
         P(1619, 1651, 'Abu al-Mafakhir and Batavia', '阿布·马法希尔与巴达维亚',
           'From the fall of Jayakarta to the VOC (1619): Mataram\'s threat, the sugar plantations, the sultan\'s title from Mecca (1638), the peace with Batavia (1639) and the victory over Cirebon off Tanara (1650), until Abu al-Mafakhir\'s death (1651).',
           '自查亚卡尔塔陷于荷兰东印度公司（1619年）起：马打兰之威胁，甘蔗种植园，自麦加获苏丹称号（1638年），与巴达维亚媾和（1639年），塔纳拉外海败井里汶（1650年），至阿布·马法希尔卒（1651年）止。'),
         P(1651, 1683, 'Sultan Ageng Tirtayasa', '阿根·提尔塔亚萨苏丹',
           'From Sultan Ageng Tirtayasa\'s accession (1651): the war with Batavia (1656–1659), the irrigation works from Tanara to Anyer, the trade with England and Denmark, until the civil war with Sultan Haji and the VOC intervention (1682–1683).',
           '自阿根·提尔塔亚萨苏丹即位（1651年）起：与巴达维亚之战（1656—1659年），塔纳拉至安耶尔之水利工程，与英国、丹麦之贸易，至与哈吉苏丹之内战及荷兰东印度公司干预（1682—1683年）止。')])

MAT_PH = [P(1584, 1613, 'Senapati and Anyakrawati', '森纳帕蒂与阿尼亚克拉瓦蒂',
            'From Senapati\'s break with Pajang (c. 1584): the submission of Pajang (1586) and Demak (1588), the conquests of Madiun and Kediri (1590–1591), the claims over Cirebon and Galuh (1595), Anyakrawati\'s wars with Surabaya, until his death (1613).',
            '自森纳帕蒂与巴章决裂（约1584年）起：巴章（1586年）与淡目（1588年）归降，征服马迪运与谏义里（1590—1591年），对井里汶与加卢之主张（1595年），阿尼亚克拉瓦蒂与泗水之战，至其卒（1613年）止。'),
          P(1613, 1646, 'Sultan Agung', '阿贡苏丹',
            'From Sultan Agung\'s accession (1613): the conquest of Surabaya and its allies (1614–1625), Madura (1624), the sieges of Batavia (1628–1629), the Javanese calendar (1633), the sultan\'s title from Mecca (1641), until his death (1646).',
            '自阿贡苏丹即位（1613年）起：征服泗水及其盟邦（1614—1625年）与马都拉（1624年），围巴达维亚（1628—1629年），定爪哇历（1633年），自麦加获苏丹称号（1641年），至其卒（1646年）止。'),
          P(1646, 1677, 'Amangkurat I', '阿芒库拉特一世',
            'From Amangkurat I\'s accession (1646): the peace with the VOC (1646), the brick palace at Plered, the closing of the ports and the killing of the ulama and of Cirebon\'s ruler, until the Trunajaya rebellion took Plered (1677).',
            '自阿芒库拉特一世即位（1646年）起：与荷兰东印度公司媾和（1646年），普雷雷德砖宫，封闭港口，屠杀乌里玛与处死井里汶之主，至特鲁纳查亚之乱攻陷普雷雷德（1677年）止。'),
          P(1677, 1703, 'Amangkurat II at Kartasura', '卡尔塔苏拉之阿芒库拉特二世',
            'From Amangkurat II\'s accession in flight (1677): the VOC war against Trunajaya (1678–1679), Semarang and the Priangan ceded, the new capital at Kartasura (1680), the death of Captain Tack (1686) and Surapati in Pasuruan, until his death (1703).',
            '自阿芒库拉特二世流亡中即位（1677年）起：荷兰东印度公司讨特鲁纳查亚之战（1678—1679年），割三宝垄与勃良安，迁都卡尔塔苏拉（1680年），塔克上尉被杀（1686年）与岩望之苏拉帕蒂，至其卒（1703年）止。')]
if SW['D4'] == 'a':
    MAT_PH += [P(1703, 1726, 'The wars of succession', '王位继承战争',
                 'From Amangkurat III\'s accession (1703): the First Javanese War of Succession and the VOC treaty of 1705, Pakubuwana I, the rebellion of the Surabaya regents (1717–1718) and the Second War of Succession (1719–1723), until Amangkurat IV\'s death (1726).',
                 '自阿芒库拉特三世即位（1703年）起：第一次爪哇王位继承战争与1705年荷兰东印度公司条约，帕库布沃诺一世，泗水诸摄政之乱（1717—1718年）与第二次王位继承战争（1719—1723年），至阿芒库拉特四世卒（1726年）止。'),
               P(1726, 1749, 'Pakubuwono II', '帕库布沃诺二世',
                 'From Pakubuwono II\'s accession (1726): the court intrigues, the Chinese War (1740–1743) and the fall of Kartasura to Sunan Kuning (1742), the cession of the north coast (1743), the move to Surakarta (1745) and the Third War of Succession, until the cession of sovereignty to the VOC (1749).',
                 '自帕库布沃诺二世即位（1726年）起：宫廷倾轧，华人战争（1740—1743年）与卡尔塔苏拉陷于黄巾王（1742年），割北岸（1743年），迁都梭罗（1745年）与第三次王位继承战争，至将主权让予荷兰东印度公司（1749年）止。')]
else:
    MAT_PH += [P(1703, 1705, 'Amangkurat III', '阿芒库拉特三世',
                 'Short phase: the last reign before the VOC chose the ruler (mandatory end). From Amangkurat III\'s accession (1703): Pakubuwana I proclaimed at Semarang with VOC support (1704), until the VOC took Kartasura for him (1705).',
                 '短阶段：荷兰东印度公司择立君主前之末代在位（终点为强制界线）。自阿芒库拉特三世即位（1703年）起：帕库布沃诺一世在公司支持下于三宝垄称王（1704年），至公司为其取卡尔塔苏拉（1705年）止。')]
rp(MAT, MAT_PH, 'enwiki;britannica_mataram')

# ------------------------------------------------------------------ 6. RULERS (enwiki "Demak Sultanate", "Sultanate of Cirebon", "Kalinyamat Sultanate",
#     "Banten Sultanate" (list of sultans), "Mataram Sultanate", "List of monarchs of Java" (Truhart's lists), "Arya Penangsang",
#     "Joko Tingkir", "Kingdom of Pajang", "Duchy of Surabaya", "Blambangan Kingdom"; about 40 minutes)
def R(rid, src=W, **f):
    d.set_ruler(rid, source=src, **f)
def add(pid, en, zh, s='', e='', title='title.king', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    f = dict(start_precision=sp, end_precision=ep, certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh)
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), source=src,
                       **{k: v for k, v in f.items() if v != ''})
LJV = ('enwiki "List of monarchs of Java" (after Truhart)', '英文维基“爪哇君主列表”（据特鲁哈特）')
# --- Demak
R('R014596', start=DEM_START, certainty='disputed', name_zh='拉登·帕塔', alt_name_en='Jin Bun', alt_name_zh='靳文',
  note_en=('Reigned 1475–1518 in the Demak article (tradition); clipped to the span (1478) under D1 a. ' if SW['D1'] == 'a' else 'Reigned 1475–1518 in the Demak article (tradition). ')
          + 'Truhart\'s list gives the Portuguese names instead: Pate Rodim I (late 15th century–1504?) and Pate Rodim II (Trenggana, c. 1504–1518), so disputed',
  note_zh=('淡目条作1475—1518年在位（传统）；D1 a下截至时段起点（1478年）。' if SW['D1'] == 'a' else '淡目条作1475—1518年在位（传统）。')
          + '特鲁哈特名录则从葡萄牙所记之名：Pate Rodim一世（15世纪末—1504年？）与Pate Rodim二世（特伦加纳，约1504—1518年），故有争议')
R('R014597', certainty='probable', note_en='Adipati of Jepara, Raden Patah\'s brother-in-law; "Pate Unus" in Tomé Pires; killed in the expedition against Malacca (1521)', note_zh='哲帕拉之主，拉登·帕塔之姻亲；皮雷斯作“Pate Unus”；1521年征马六甲阵亡')
R('R014598', src='enwiki;sluglett2012', certainty='probable', note_en='Reigned 1521–1546 (the article; Ricklefs: also c. 1505–1518 before Pati Unus); crowned by Sunan Gunungjati; killed before Pasuruan in 1546 (Sluglett)', note_zh='1521—1546年在位（本条；里克莱夫斯：帕蒂·尤努斯之前亦约1505—1518年在位）；由苏南·古农贾迪加冕；1546年阵亡于岩望城下（斯鲁格利特）')
R('R014599', certainty='probable', note_en='Prince Mukmin, son of Trenggana; 1546–1549 (1547 in the Pajang article), killed by Arya Penangsang\'s assassin', note_zh='特伦加纳之子穆克敏王子；1546—1549年（巴章条作1547年），为阿里亚·佩南桑所遣刺客所杀')
R('R014600', certainty='disputed', note_en='Adipati of Jipang; 1549–1554 (enwiki "Arya Penangsang"); the Demak article\'s infobox gives 1549–1568', note_zh='吉邦之主；1549—1554年（英文维基“阿里亚·佩南桑”）；淡目条信息框作1549—1568年')
# --- Cirebon
R('R014624', certainty='probable', note_en='Sharif Hidayatullah, nephew and son-in-law of Prince Cakrabuana, from 1479; died 1568 (the article; Truhart\'s list: 1527–1570, identifying him with Fatahillah)', note_zh='谢里夫·希达亚图拉，查克拉布阿纳王子之甥与婿，1479年起；卒于1568年（本条；特鲁哈特名录作1527—1570年，以其与法塔希拉为一人）')
R('R014625', certainty='probable', alt_name_en='Fadilah Khan', alt_name_zh='法迪拉汗', note_en='Gunungjati\'s general, who took the throne for want of a worthy heir (1568–1570)', note_zh='古农贾迪之将，因无合适继承人而即位（1568—1570年）')
R('R014626', end=1649 if SW['D3'] == 'a' else 1613, certainty='probable', note_en=('Pangeran Mas, great-grandson of Gunungjati, 1570–1649 (the article; Truhart: c. 1570–1650)' + ('' if SW['D3'] == 'a' else '; clipped to the span (1613) under D3 b')),
  note_zh='古农贾迪之曾孙马斯王子，1570—1649年（本条；特鲁哈特：约1570—1650年）' + ('' if SW['D3'] == 'a' else '；D3 b下截至时段终点（1613年）'))
if SW['D3'] == 'a':
    add(CIR, 'Panembahan Girilaya', '帕内姆巴汉·吉利拉亚', 1649, 1662, title='title.panembahan', cert='disputed', alt_en='Panembahan Ratu II; Adiningkusuma', alt_zh='帕内姆巴汉·拉图二世；阿迪宁库苏马',
        nen='Grandson of Panembahan Ratu; executed at Plered on Amangkurat I\'s order (1662 in Truhart\'s list; the Cirebon infobox gives his reign to 1677)', nzh='帕内姆巴汉·拉图之孙；奉阿芒库拉特一世之命于普雷雷德被处死（特鲁哈特名录作1662年；井里汶条信息框其在位至1677年）')
    add(CIR, 'Wangsakerta', '旺萨克尔塔', 1662, 1677, title='title.prince', role='regent', cert='probable', alt_en='Panembahan Tohpati', alt_zh='帕内姆巴汉·托帕蒂',
        nen='Youngest son of Girilaya, who ran the court while his elder brothers were Mataram\'s hostages, until Banten crowned them (1677)', nzh='吉利拉亚之幼子，其兄为马打兰人质时主持朝政，至万丹为其兄加冕（1677年）')
# --- Kalinyamat
R('R015301', title_id='title.queen', certainty='probable', alt_name_en='Ratu Kalinyamat', alt_name_zh='卡利尼亚马特女王', note_en='Daughter of Trenggana; duchess with Sultan Hadlirin from 1527, sovereign from 1549 until her death (1579)', note_zh='特伦加纳之女；1527年起与哈德利林苏丹同为公国之主，1549年起为独立君主至卒（1579年）')
R('R015302', certainty='probable', note_en='Pangeran Arya Jepara, 1579–1599 (enwiki infobox), until Mataram took Jepara', note_zh='阿里亚·哲帕拉王子，1579—1599年（英文维基信息框），至马打兰取哲帕拉')
# --- Banten
LBN = ('list (enwiki "Banten Sultanate", list of sultans)', '名录（英文维基“万丹苏丹国”苏丹列表）')
for rid in ('R015500', 'R015504'):
    R(rid, certainty='probable', note_en=LBN[0], note_zh=LBN[1])
R('R015501', end=1580, certainty='disputed', note_en=LBN[0] + ': 1570–1585 in the list; the text has him die in 1580, when his nine-year-old son succeeded, followed here', note_zh=LBN[1] + '：名录作1570—1585年；正文谓其卒于1580年，九岁之子继位，此从正文')
R('R015502', start=1580, certainty='disputed', note_en=LBN[0] + ': 1585–1596 in the list; acceded aged nine in 1580 and killed before Palembang aged 25 (1596) in the text, followed here', note_zh=LBN[1] + '：名录作1585—1596年；正文谓其1580年九岁即位，1596年二十五岁阵亡于巨港城下，此从正文')
R('R015503', certainty='probable', note_en=LBN[0] + '; an infant at his accession, under regents until 1624; the sultan\'s title from Mecca (1638)', note_zh=LBN[1] + '；即位时尚在襁褓，至1624年由摄政辅政；1638年自麦加获苏丹称号')
R('R015505', certainty='probable', note_en=LBN[0] + '; surrendered to Sultan Haji and the VOC in March 1683, died a prisoner in Batavia (1692)', note_zh=LBN[1] + '；1683年3月降于哈吉苏丹与荷兰东印度公司，1692年卒于巴达维亚囚中')
R('R015506', certainty='probable', note_en=LBN[0] + ': reigned 1683–1687 as the VOC\'s client after the treaty of 1684; clipped to the span (1683); co-sovereign with his father before the civil war (1682)', note_zh=LBN[1] + '：1684年条约后以荷兰东印度公司附庸在位（1683—1687年）；截至时段终点（1683年）；内战（1682年）前与其父共治')
add(BAN, 'Ranamanggala', '拉纳芒加拉', 1609, 1624, title='title.regent', role='regent', cert='probable',
    nen='A nayaka noble who became regent for the young Abu al-Mafakhir after the civil war of 1602–1609 and restored royal control of trade (the article; 1608 in some accounts)', nzh='纳亚卡贵族，1602—1609年内战后为幼主阿布·马法希尔摄政，恢复王室对贸易之控制（本条；或作1608年）')
# --- Mataram
LMT = ('enwiki "Mataram Sultanate" and Truhart\'s list', '英文维基“马打兰苏丹国”与特鲁哈特名录')
R('R015593', src='enwiki;britannica_mataram', start=1584, start_precision='circa', certainty='probable', alt_name_en='Sutawijaya', alt_name_zh='苏塔维查亚', name_zh='森纳帕蒂',
  note_en='Succeeded his father Pamanahan about 1584 (the article; Truhart: 1579; infobox 1586–1601, from Pajang\'s submission); died 1601', note_zh='约1584年继其父帕马纳汉（本条；特鲁哈特：1579年；信息框作1586—1601年，自巴章归降起）；卒于1601年')
R('R015594', certainty='probable', alt_name_en='Panembahan Seda ing Krapyak', alt_name_zh='克拉帕亚克殁王', note_en=LMT[0] + '; killed hunting in the Krapyak forest (1613)', note_zh=LMT[1] + '；1613年于克拉帕亚克林中狩猎而殁')
R('R015595', end=1646, certainty='probable', note_en=LMT[0] + ': 1613–1646 (died in the spring of 1646; the infobox has 1645); Panembahan ing Alaga, Sultan from 1641; his brother Adipati Martapura was enthroned for a day in 1613', note_zh=LMT[1] + '：1613—1646年（卒于1646年春；信息框作1645年）；称帕内姆巴汉·英·阿拉加，1641年起称苏丹；其兄马尔塔普拉公于1613年即位一日')
R('R015596', certainty='probable', note_en=LMT[0] + '; died at Tegalarum in flight from Trunajaya (1677)', note_zh=LMT[1] + '；1677年逃避特鲁纳查亚途中卒于特加拉伦')
R('R015597', certainty='probable', note_en=LMT[0] + '; restored by the VOC, crowned in 1680; Prince Puger (Susuhunan ing Alaga) held the ruined Plered court until 1681', note_zh=LMT[1] + '；为荷兰东印度公司所扶立，1680年加冕；普格尔王子（苏苏胡南·英·阿拉加）据普雷雷德残宫至1681年')
R('R015598', certainty='probable', note_en=LMT[0] + ': lost Kartasura to Pakubuwana I and the VOC (1705), surrendered 1708 and was exiled to Ceylon (Truhart: 1703–1708)', note_zh=LMT[1] + '：1705年失卡尔塔苏拉于帕库布沃诺一世与荷兰东印度公司，1708年投降，流放锡兰（特鲁哈特：1703—1708年）')
if SW['D4'] == 'a':
    R('R015599', start=1704, certainty='probable', note_en=LMT[0] + ': Prince Puger, proclaimed at Semarang with VOC support in June 1704 (Truhart: 1704–1719); held Kartasura from 1705', note_zh=LMT[1] + '：普格尔王子，1704年6月在荷兰东印度公司支持下于三宝垄称王（特鲁哈特：1704—1719年）；1705年起据卡尔塔苏拉')
    R('R015600', certainty='probable', note_en=LMT[0] + '; his brothers Blitar and Purbaya contested the throne (1719–1723)', note_zh=LMT[1] + '；其弟布利塔尔与普尔巴亚争位（1719—1723年）')
    R('R015601', certainty='probable', note_en=LMT[0] + ': 1726–1749, driven from Kartasura by Sunan Kuning (June–December 1742), Surakarta from 1745; ceded sovereignty to the VOC on his deathbed (December 1749)', note_zh=LMT[1] + '：1726—1749年，1742年6—12月为黄巾王逐出卡尔塔苏拉，1745年起都梭罗；临终将主权让予荷兰东印度公司（1749年12月）')
    R('R015602', role='rival_claimant', certainty='probable', alt_name_en='Sunan Kuning; Raden Mas Garendi', alt_name_zh='黄巾王；拉登·马斯·加伦迪',
      note_en='Grandson of Amangkurat III, raised as king by the Chinese and Javanese rebels (April 1742); held Kartasura from 30 June 1742 until Cakraningrat IV took it (December 1742); surrendered 1743', note_zh='阿芒库拉特三世之孙，1742年4月为华人与爪哇叛军拥立为王；1742年6月30日据卡尔塔苏拉，至12月为卡克拉宁格拉特四世所取；1743年投降')
else:
    R('R015599', start=1704, end=1705, certainty='probable', note_en=LMT[0] + ': proclaimed at Semarang with VOC support (June 1704), reigned to 1719; clipped to the span (1705) under D4 b, the polity ending when the VOC took Kartasura for him', note_zh=LMT[1] + '：1704年6月在荷兰东印度公司支持下于三宝垄称王，在位至1719年；D4 b下截至时段终点（1705年），公司为其取卡尔塔苏拉时政权告终')
    for rid in ('R015600', 'R015601', 'R015602'):
        d.delete_ruler(rid, reason='after the end of the polity under S136 D4 b (1705); the later kings held Mataram under the VOC (I2/I5 V1)', source=W)
# --- Pajang, Surabaya, Blambangan (adds)
add(PAJ, 'Hadiwijaya', '哈迪维查亚', PAJ_START, 1582, title='title.sultan', sp='circa' if SW['D2'] == 'a' else '', cert='probable', alt_en='Jaka Tingkir; Mas Karebet', alt_zh='贾卡·廷吉尔；马斯·卡雷贝特',
    nen='Adipati of Pajang and son-in-law of Trenggana; ruled from Penangsang\'s death (enwiki "Joko Tingkir": 1549–1582; "Kingdom of Pajang": 1568–1583); sultan\'s title acknowledged at Giri (1581)', nzh='巴章之主、特伦加纳之婿；自佩南桑死后统治（英文维基“贾卡·廷吉尔”：1549—1582年；“巴章王国”：1568—1583年）；1581年于吉利受尊为苏丹')
add(PAJ, 'Arya Pangiri', '阿里亚·庞吉里', 1583, 1586, title='title.sultan', cert='probable',
    nen='Son of Sunan Prawata, adipati of Demak, who ousted Prince Benawa (enwiki "Kingdom of Pajang": 1583–1586)', nzh='苏南·普拉瓦塔之子、淡目之主，逐贝纳瓦王子（英文维基“巴章王国”：1583—1586年）')
add(PAJ, 'Benawa', '贝纳瓦', 1586, 1586, title='title.prince', cert='probable', alt_en='Prabuwijaya', alt_zh='普拉布维查亚',
    nen='Son of Hadiwijaya; regained Pajang with Senapati\'s help and submitted it to Mataram (1586); Truhart lists him as ruler of Pajang 1588–1589 under Mataram', nzh='哈迪维查亚之子；借森纳帕蒂之助复取巴章并以之降于马打兰（1586年）；特鲁哈特列其为马打兰治下之巴章之主（1588—1589年）')
add(SBY, 'Jayalengkara', '贾亚冷卡拉', '', 1625, title='title.duke', sp='unknown', cert='probable', alt_en='Raden Jayalengkara', alt_zh='拉登·贾亚冷卡拉',
    nen='The last duke (adipati), aged and blind at the fall of Surabaya (1625), kept as Agung\'s vassal and died soon after (1630 in Truhart\'s list); the earlier dukes (Pangeran Lena, Wanakrama, Panembahan Rama …) are undated (A.2)', nzh='末代公（adipati），泗水陷落（1625年）时年老失明，留为阿贡之藩臣，不久即卒（特鲁哈特名录作1630年）；此前诸公（列纳王子、瓦纳克拉马、帕内姆巴汉·拉玛……）无确年（A.2）')
if BLA:
    add(BLA, 'Menak Pentor', '梅纳克·彭托尔', 1513, '', title='title.king', sp='floruit', ep='unknown', cert='probable',
        nen=LJV[0] + ': fl. 1513, the "heathen" king of Blambangan in Tomé Pires\'s Suma Oriental', nzh=LJV[1] + '：1513年在位，皮雷斯《东方志》所记布兰邦安之“异教”王')
    add(BLA, 'Santaguna', '桑塔古纳', 1575, '', title='title.king', sp='floruit', ep='unknown', cert='probable',
        nen=LJV[0] + ': fl. c. 1575; the kings of 1588 and to 1597 are unnamed in the sources', nzh=LJV[1] + '：约1575年在位；1588年及至1597年之王史料未载其名')

# ------------------------------------------------------------------ 7. attributes (§7)
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
term('place.karta', 'Karta', '卡尔塔', 'Bantul', '班图尔', 'IDN', 'Karta Palace', 'Sultan Agung\'s capital (1613–1646)', '阿贡苏丹之都城（1613—1646年）')
term('place.plered', 'Plered', '普雷雷德', 'Plered, Bantul', '普雷雷德（班图尔）', 'IDN', 'Plered', 'Capital of Amangkurat I (1646–1677)', '阿芒库拉特一世之都城（1646—1677年）')
term('place.kartasura', 'Kartasura', '卡尔塔苏拉', 'Kartasura', '卡尔塔苏拉', 'IDN', 'Kartasura', 'Capital of Mataram 1680–1745', '1680—1745年马打兰之都城')
term('place.surakarta', 'Surakarta', '梭罗', 'Surakarta', '梭罗', 'IDN', 'Surakarta', 'Capital of Mataram from 1745', '1745年起马打兰之都城')
term('place.pajang', 'Pajang', '巴章', 'Pajang, Surakarta', '巴章（梭罗）', 'IDN', '', 'Seat of the kingdom of Pajang (point of the palace site, enwiki "Kingdom of Pajang")', '巴章王国之王都（王宫遗址坐标，英文维基“巴章王国”）', '-7.5742', '110.7856')
term('place.surabaya', 'Surabaya', '泗水', 'Surabaya', '泗水', 'IDN', 'Surabaya', 'Seat of the dukes of Surabaya', '泗水诸公之驻地')
term('place.panarukan', 'Panarukan', '帕纳鲁坎', 'Panarukan, Situbondo', '帕纳鲁坎（锡度文罗）', 'IDN', 'Panarukan', 'Port and seat of Blambangan in the 16th century', '16世纪布兰邦安之港口与王都')
for pid_, req in [('place.demak', 'Demak, Demak'), ('place.cirebon', 'Cirebon'), ('place.jepara', 'Jepara'), ('place.old_banten', 'Old Banten'), ('place.kotagede', 'Kotagede')]:
    if not next(t for t in d.t['vocab/places'] if t['id'] == pid_)['wikidata']:
        d.request_wikidata('places', pid_, req)
d.add_term('titles', id='title.adipati', en='Adipati', zh='公（阿迪帕蒂）', gender='m', note_en='Javanese ruler of a principality (kadipaten), usually rendered duke', note_zh='爪哇公国（kadipaten）之主，通译为公', source=W)
for rid in [r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] == SBY]:
    d.set_ruler(rid, title_id='title.adipati', source=W)

OLD = (DEM, CIR, KAL, BAN, MAT)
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
SULT = ('A sultan (or panembahan) ruling the port and its hinterland through adipati and court officials, with the ulama as advisers', '苏丹（或帕内姆巴汉）经由诸公与朝臣统治港口及其腹地，以乌里玛为顾问')
ISL = ('rel.sunni_islam', 'official')
for pid, cap, eth, langs, rel_note in [
        (DEM, 'place.demak', 'eth.javanese', [('lang.javanese', 'official', 'true')], ('Shafi\'i Sunni Islam of the Wali Songo; the Grand Mosque of Demak', '九贤之沙斐仪派逊尼伊斯兰教；淡目大清真寺')),
        (CIR, 'place.cirebon', 'eth.javanese', [('lang.javanese', 'official', 'true'), ('lang.sundanese', 'major', 'false')], ('A centre of Islamic learning (the Gunung Jati tradition)', '伊斯兰学术中心（古农贾迪传统）')),
        (KAL, 'place.jepara', 'eth.javanese', [('lang.javanese', 'official', 'true')], ('', '')),
        (BAN, 'place.old_banten', 'eth.bantenese', [('lang.javanese', 'official', 'true'), ('lang.sundanese', 'major', 'false')], ('The sultan\'s title from the Sharif of Mecca (1638); the Great Mosque of Banten', '1638年自麦加谢里夫获苏丹称号；万丹大清真寺'))]:
    s_, e_ = span_of(pid)
    att(pid, 'government_type', 'gov.mon', '', s_, e_, 'true', *SULT, 'probable')
    att(pid, 'capital', cap, 'seat', s_, e_, 'true')
    att(pid, 'ethnic_group', eth, 'ruling', s_, e_, 'true', *(('Bantenese (Banten Javanese) court over a Sundanese population', '万丹（万丹爪哇）宫廷统治巽他人口') if pid == BAN else ('', '')))
    for lg, role, prim in langs:
        att(pid, 'language', lg, role, s_, e_, prim, *(('Banten Javanese at court; Malay in trade', '宫廷用万丹爪哇语；贸易用马来语') if (pid == BAN and lg == 'lang.javanese') else ('', '')))
    att(pid, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
    att(pid, 'religion', *ISL, s_, e_, 'true', *rel_note, 'probable')
# Mataram
s_, e_ = span_of(MAT)
att(MAT, 'government_type', 'gov.mon', '', 1584, 1613, 'true', 'A panembahan ruling the interior through appanage holders and conquered adipati', '帕内姆巴汉经由封地持有者与被征服之诸公统治内陆', 'probable')
att(MAT, 'government_type', 'gov.mon.absolute', '', 1613, e_, 'false', 'Sultan Agung\'s and Amangkurat I\'s autocratic rule: regents appointed and executed at will, the ports closed (1650s)', '阿贡苏丹与阿芒库拉特一世之专制统治：摄政任免生杀由己，封闭港口（1650年代）', 'probable')
for cap, a, b, prim, nen, nzh in [('place.kotagede', 1584, 1613, 'true', '', ''), ('place.karta', 1613, 1646, 'false', '', ''), ('place.plered', 1646, 1677, 'false', 'The red-brick palace of Amangkurat I (to 1677; Puger held its ruins to 1681)', '阿芒库拉特一世之红砖宫（至1677年；普格尔据其废墟至1681年）'),
                                  ('place.kartasura', 1680, min(1745, e_), 'false', '', ''), ('place.surakarta', 1745, e_, 'false', '', '')]:
    if a <= e_:
        att(MAT, 'capital', cap, 'seat', a, b, prim, nen, nzh)
att(MAT, 'ethnic_group', 'eth.javanese', 'ruling', s_, e_, 'true')
att(MAT, 'language', 'lang.javanese', 'official', s_, e_, 'true', 'Court Javanese (krama); the Javanese calendar from 1633', '宫廷爪哇语（敬语）；1633年起用爪哇历')
att(MAT, 'language', 'lang.sundanese', 'minor', 1620, e_, 'false', 'The Priangan, held from 1620 (ceded to the VOC in 1677–1705)', '1620年起所据之勃良安（1677—1705年割予荷兰东印度公司）', 'probable')
att(MAT, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
att(MAT, 'religion', *ISL, s_, e_, 'true', 'Sunni Islam blended with Javanese court tradition; the sultan\'s title from Mecca (1641)', '逊尼伊斯兰教融合爪哇宫廷传统；1641年自麦加获苏丹称号', 'probable')
# adds
s_, e_ = span_of(PAJ)
att(PAJ, 'government_type', 'gov.mon', '', s_, e_, 'true', *SULT, 'probable')
att(PAJ, 'capital', 'place.pajang', 'seat', s_, e_, 'true')
att(SBY, 'government_type', 'gov.mon', '', 1546, 1625, 'true', 'A duke (adipati) ruling the port and leading an alliance of east Javanese principalities', '公（adipati）统治港口并领导东爪哇诸国之盟', 'probable')
att(SBY, 'capital', 'place.surabaya', 'seat', 1546, 1625, 'true')
for pid in (PAJ, SBY):
    s_, e_ = span_of(pid)
    att(pid, 'ethnic_group', 'eth.javanese', 'ruling', s_, e_, 'true')
    att(pid, 'language', 'lang.javanese', 'official', s_, e_, 'true', *(('A centre of Old Javanese literature in the Islamic period (de Graaf, cited in enwiki)', '伊斯兰时期古爪哇文学之中心（德·赫拉夫，英文维基所引）') if pid == SBY else ('', '')))
    att(pid, 'religion', *ISL, s_, e_, 'true', '', '', 'probable')
if BLA:
    att(BLA, 'government_type', 'gov.mon', '', 1513, 1597, 'true', 'A Hindu king ruling the eastern salient from the port of Panarukan', '印度教国王自帕纳鲁坎港统治东角', 'probable')
    att(BLA, 'capital', 'place.panarukan', 'seat', 1513, 1597, 'true', 'Panarukan the commercial and political centre in Pires\'s time', '皮雷斯时帕纳鲁坎为商业与政治中心', 'probable')
    att(BLA, 'ethnic_group', 'eth.javanese', 'ruling', 1513, 1597, 'true', 'Eastern Javanese (ancestors of the Osing)', '东爪哇人（奥辛人之先）', 'probable')
    att(BLA, 'language', 'lang.javanese', 'official', 1513, 1597, 'true', '', '', 'probable')
    att(BLA, 'religion', 'rel.hinduism', 'official', 1513, 1597, 'true', 'Shaivite Hinduism of the Majapahit tradition, shared with Bali', '满者伯夷传统之湿婆派印度教，与巴厘同', 'probable')

# ------------------------------------------------------------------ 8. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    pe_ = int(ph['end']) if ph['end'] else 2026
    assert int(ph['start']) <= int(ay) <= pe_ and int(ph['start']) <= int(py) <= pe_, (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
def rows(pid, spec):
    for sid in PH[pid]:
        ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
        M(sid, *spec[int(ph['start'])])
G = ('gis', 'cliopatria', 'probable')
GD = ('gis', 'cliopatria', 'disputed')
EA = ('estimate', 'enwiki', 'disputed')
EST = ('estimate', 'enwiki', 'probable')
POPD = ('Population: estimate; no published figure, below the 3 M threshold (D).', '人口：估计值；无已刊估计，低于300万门槛（D）。')
def n(a_en, a_zh, pop=POPD):
    return (a_en + ' ' + pop[0], a_zh + pop[1])
CL = lambda nm, y, v, extra='', extra_zh='', pop=POPD: n(f'Area: Cliopatria\'s {nm} ({y}), {v} thousand km².' + (' ' + extra if extra else ''), f'面积：Cliopatria之{nm}（{y}），{float(v):g}千平方公里。' + extra_zh, pop)
VASS = ('Vassal ports and Sumatran dependencies (Jambi, Palembang) are not counted (§7b).', '藩属港口与苏门答腊属地（占碑、巨港）不计（§7b）。')
rows(DEM, {DEM_START: (7.452, 1500, *G, 0.4, 1500, *EA, *CL('Demak Sultanate', '1475–1518', '7.452', *VASS)),
           1518: (45.552, 1530, *G, 1.0, 1530, *EA, *CL('Demak Sultanate', '1519–1546', '45.552', *VASS)),
           1546: (45.552, 1550, *GD, 1.0, 1550, *EA, *CL('Demak Sultanate', '1547–1551', '45.552', 'Kalinyamat and the eastern ports broke away during the succession war, which the polygon does not show, so disputed.', '继承之争中卡利尼亚马特与东部诸港离去，多边形未反映，故标争议。'))})
CIRN = lambda y, v, x='', xz='': CL('Sultanate of Cirebon', y, v, x, xz)
CIRSPEC = {1479: (7.967, 1500, *G, 0.1, 1500, *EA, *CIRN('1482–1578', '7.967')),
           1527: (7.967, 1540, *G, 0.1, 1540, *EA, *CIRN('1482–1578', '7.967', 'Banten, held as a province to 1552, is a separate polity from 1552 and is not added.', '万丹至1552年为其省，1552年起为独立政权，不计入。')),
           1568: (30.572, 1600, *G, 0.3, 1600, *EA, *CIRN('1579–1618', '30.572')),
           1613: (30.427, 1630, *G, 0.3, 1630, *EA, *CIRN('1619–1672', '30.427')),
           1649: (30.427, 1660, *G, 0.3, 1660, *EA, *CIRN('1619–1672', '30.427'))}
rows(CIR, CIRSPEC)
rows(KAL, {1549: (5, 1560, *EA, 0.15, 1560, *EA, *n('Area: estimate; Kalinyamat, Jepara and the Muria peninsula (Jepara regency is 1.0 thousand km²; Pati and Kudus are uncertain). Not in Cliopatria.', '面积：估计值；卡利尼亚马特、哲帕拉与穆里亚半岛（今哲帕拉县1000平方公里；帕蒂、古突士归属不明）。Cliopatria无此实体。')),
           1579: (5, 1590, *EA, 0.15, 1590, *EA, *n('Area: estimate, as above.', '面积：估计值，同上。'))})
BANN = lambda y, v, x='', xz='', pop=POPD: CL('Sultanate of Banten', y, v, x, xz, pop)
LAMP = ('Includes the Lampung pepper lands across the Sunda Strait.', '含巽他海峡对岸之楠榜胡椒产地。')
POPB = ('Population: estimate (191,000 in the infobox\'s estimate of 1696), below the 3 M threshold (D).', '人口：估计值（信息框1696年估计为19.1万），低于300万门槛（D）。')
rows(BAN, {1552: (62.964, 1560, *G, 0.2, 1560, *EA, *BANN('1556–1571', '62.964', *LAMP)),
           1580: (84.855, 1600, *G, 0.25, 1600, *EA, *BANN('1572–1618', '84.855', *LAMP)),
           1619: (82.706, 1640, *G, 0.25, 1640, *EA, *BANN('1619–1676', '82.706', *LAMP)),
           1651: (82.706, 1670, *G, 0.2, 1670, *EA, *BANN('1619–1676', '82.706', *LAMP, pop=POPB))})
MATN = lambda y, v, x='', xz='', pop=POPD: CL('Mataram Sultanate', y, v, x, xz, pop)
POPM = ('Population: estimate (central and eastern Java and Madura, perhaps 2–3 million), near the 3 M threshold, so disputed (D).', '人口：估计值（中、东爪哇与马都拉，或200—300万），接近300万门槛，故标争议（D）。')
AGU = ('Agung\'s realm (central and eastern Java with Madura and the Priangan) may have been larger than the polygon, near the 100 thousand km² line, so disputed.', '阿贡之疆域（中、东爪哇及马都拉、勃良安）或大于多边形，接近10万平方公里线，故标争议。')
MSPEC = {1584: (45.323, 1600, *G, 1.0, 1600, *EA, *MATN('1588–1618', '45.323')),
         1613: (65.741, 1635, *GD, 2.0, 1635, *EA, *MATN('1626–1676', '65.741', *AGU, pop=POPM)),
         1646: (65.741, 1660, *GD, 2.0, 1660, *EA, *MATN('1626–1676', '65.741', *AGU, pop=POPM)),
         1677: (54.65, 1690, *G, 1.8, 1690, *EA, *MATN('1683–1705', '54.65', 'Semarang, the Priangan and Cirebon passed to the VOC in 1677–1681.', '1677—1681年三宝垄、勃良安与井里汶归荷兰东印度公司。')),
         1703: (54.65, 1704 if SW['D4'] == 'b' else 1715, *G, 1.8, 1704 if SW['D4'] == 'b' else 1715, *EA, *(MATN('1706–1740', '54.65') if SW['D4'] == 'a' else MATN('1683–1705', '54.65'))),
         1726: (54.65, 1740, *G, 1.8, 1740, *EA, *MATN('1741–1743', '54.65', 'The cession of the north coast (1743) is not shown in Cliopatria; D either way.', '1743年割北岸，Cliopatria未反映；无论如何为D。'))}
rows(MAT, MSPEC)
rows(PAJ, {PAJ_START: (45.552, 1575, *G, 0.8, 1575, *EA, *CL('Kingdom of Pajana', '1572–1578', '45.552', 'Its Wikipedia link points to an unrelated article; the polygon is Demak\'s former interior.', '其维基链接误指他条；多边形为淡目旧内陆。')),
           1583: (45.323, 1585, *G, 0.8, 1585, *EA, *CL('Kingdom of Pajana', '1582–1587', '45.323'))})
rows(SBY, {1546: (11, 1600, *EA, 0.45, 1600, *EA, *n('Area: estimate; Surabaya, Gresik and Sedayu on the Brantas delta (about 11 thousand km²); its allies and Bornean dependants are not counted (§7b). Not in Cliopatria.', '面积：估计值；布兰塔斯三角洲之泗水、锦石与塞达尤（约1.1万平方公里）；盟邦与婆罗洲属地不计（§7b）。Cliopatria无此实体。'))})
if BLA:
    rows(BLA, {1513: (27.732, 1550, *G, 0.2, 1550, *EA, *CL('Blambangan Kingdom', '1519–1618', '27.732'))})
for pid in OLD:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase has a measures row (§7b D9); the polity peak is the maximum over the phases', source=W)

# ------------------------------------------------------------------ 9. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    links = [l for l in links if l[0]]
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
EV = {}
EV['dem1478'] = ev('Demak\'s independence from Majapahit', '淡目脱离满者伯夷独立', 'evt.independence', 1478, 1478, [(DEM, 'party', 'start' if SW['D1'] == 'a' else ''), (MAJ, 'affected', '')],
   'After Girindrawardhana of Daha took Trowulan and Kertabhumi was killed (1478), Demak decided it no longer owed tribute to the Majapahit court and declared its independence (enwiki "Demak Sultanate"; the Islamic kingdom proclaimed under a chronogram of 1481).',
   '达哈之吉林德拉瓦尔达纳攻陷特罗武兰、杀克尔塔布米（1478年）后，淡目自认不再向满者伯夷朝廷纳贡，宣布独立（英文维基“淡目苏丹国”；以1481年之纪年隐语宣告伊斯兰王国）。', src='enwiki;jss_demak2016')
d.link_event('E01169', DEM, 'party', '', source=W)
d.link_event('E01170', DEM, 'party', '', source=W)
d.link_event('E01171', DEM, 'party', '', source=W)
d.link_event('E01171', CIR, 'party', 'phase', source=W)
d.link_event('E01172', BAN, 'party', '', source=W)
EV['mal1513'] = ev('Javanese expeditions against Portuguese Malacca (1513, 1521)', '爪哇远征葡属马六甲（1513、1521年）', 'evt.war', 1513, 1521, [(DEM, 'party', ''), (PORT, 'affected', '')],
   'Pati Unus of Jepara led fleets of about 100 ships (1513) and 375 ships (1521) from the Javanese coastal cities against Portuguese Malacca; both were repelled, the losses crippled the Javanese ports, and Pati Unus was killed in 1521 (enwiki "Demak Sultanate").',
   '哲帕拉之帕蒂·尤努斯率爪哇沿海诸城约百艘（1513年）与375艘（1521年）战船攻葡属马六甲；两役皆败，损失重创爪哇诸港，帕蒂·尤努斯1521年阵亡（英文维基“淡目苏丹国”）。')
EV['tre1546'] = ev('Death of Trenggana at Pasuruan', '特伦加纳阵亡于岩望', 'evt.siege', 1546, 1546, [(DEM, 'affected', 'phase'), (SBY, 'party', 'start')],
   'Sultan Trenggana was killed while besieging the Hindu principality of Pasuruan (by tradition stabbed by a young duke of Surabaya); the succession war that followed broke Demak\'s power, and Surabaya and other ports became independent (enwiki "Demak Sultanate", "Duchy of Surabaya"; Sluglett 2012).',
   '特伦加纳苏丹围攻印度教之岩望时阵亡（相传为年幼之泗水公以短剑刺杀）；其后之继承之争瓦解淡目之势，泗水等港口独立（英文维基“淡目苏丹国”“泗水公国”；斯鲁格利特2012年）。', src='enwiki;sluglett2012')
EV['kal1549'] = ev('Kalinyamat\'s secession from Demak', '卡利尼亚马特脱离淡目', 'evt.independence', 1549, 1549, [(KAL, 'party', 'start'), (DEM, 'affected', '')],
   'After Arya Penangsang killed Sunan Prawata and then her husband Sultan Hadlirin, Ratu Kalinyamat declared Kalinyamat, Jepara and other lands a kingdom separate from Demak and urged Hadiwijaya of Pajang to avenge them (enwiki "Kalinyamat Sultanate").',
   '阿里亚·佩南桑杀苏南·普拉瓦塔及其夫哈德利林苏丹后，卡利尼亚马特女王宣布卡利尼亚马特、哲帕拉等地脱离淡目另立为国，并促巴章之哈迪维查亚复仇（英文维基“卡利尼亚马特苏丹国”）。')
EV['pen1554'] = ev('Death of Arya Penangsang', '阿里亚·佩南桑之死', 'evt.succession', 1554, 1554, [(DEM, 'affected', 'end')] + ([(PAJ, 'party', 'start')] if SW['D2'] == 'a' else []),
   'A coalition of Demak\'s vassals led by Hadiwijaya of Pajang, with Ratu Kalinyamat\'s support, defeated Arya Penangsang of Jipang; Ki Ageng Pamanahan and Sutawijaya killed him and received the land of Mataram as their reward, and Hadiwijaya moved Demak\'s regalia to Pajang (enwiki "Arya Penangsang": 1554; the Demak article\'s infobox: 1568).',
   '巴章之哈迪维查亚率淡目诸藩之盟，得卡利尼亚马特女王之助，击败吉邦之阿里亚·佩南桑；基·阿根·帕马纳汉与苏塔维查亚杀之，受马打兰之地为赏，哈迪维查亚迁淡目王器于巴章（英文维基“阿里亚·佩南桑”：1554年；淡目条信息框：1568年）。', certainty='disputed')
EV['mal1551'] = ev('Siege of Malacca (1551)', '马六甲之围（1551年）', 'evt.siege', 1551, 1551, [(KAL, 'party', ''), (JOHOR, 'party', ''), (PORT, 'affected', '')],
   'At Johor\'s request Ratu Kalinyamat sent 4,000 soldiers in 40 ships, who joined a Malay fleet of up to 200 vessels against Portuguese Malacca; the Portuguese repelled them and the Jepara troops lost about 2,000 men (enwiki "Kalinyamat Sultanate", dated 1550; the siege is 1551 in the Portuguese records).',
   '应柔佛之请，卡利尼亚马特女王遣兵四千、船四十艘，会同多达二百艘之马来船队攻葡属马六甲；为葡人所败，哲帕拉军约损二千人（英文维基“卡利尼亚马特苏丹国”作1550年；葡萄牙记载为1551年）。')
EV['mal1574'] = ev('Jepara siege of Malacca (1574)', '哲帕拉围马六甲（1574年）', 'evt.siege', 1574, 1574, [(KAL, 'party', ''), (PORT, 'affected', '')],
   'At Aceh\'s request the queen sent 300 ships and 15,000 men under Ki Demat, who reached Malacca in October 1574 after the Acehnese had withdrawn, bombarded the fort and landed; the Portuguese burned some 30 ships and captured the supply ships, and about a third of the force returned (enwiki "Kalinyamat Sultanate").',
   '应亚齐之请，女王遣船三百、兵一万五千，由基·德马特率领，1574年10月抵马六甲时亚齐军已退，遂炮击城堡并登陆；葡人焚其约三十艘船、截其补给船，生还者约三分之一（英文维基“卡利尼亚马特苏丹国”）。')
EV['ban1552'] = ev('Banten\'s independence from Cirebon', '万丹脱离井里汶独立', 'evt.independence', 1552, 1552, [(BAN, 'party', 'start'), (CIR, 'affected', '')],
   'Maulana Hasanuddin, held Banten as a province of Cirebon since 1527, ruled it as an independent sultanate (enwiki "Banten Sultanate" infobox: independence from Cirebon, 1552).',
   '自1527年以万丹为井里汶之省之马乌拉纳·哈桑丁，自此以独立苏丹国统治之（英文维基“万丹苏丹国”信息框：1552年脱离井里汶独立）。')
EV['plb1596'] = ev('Banten\'s siege of Palembang', '万丹围巨港', 'evt.siege', 1596, 1596, [(BAN, 'party', '')],
   'Maulana Muhammad led a fleet and an army through southern Sumatra against Palembang; when victory seemed near he was killed by a cannonball on the Musi river, and the expedition returned (enwiki "Banten Sultanate"). Palembang is treated in B8.',
   '马乌拉纳·穆罕默德率舰队并陆军经南苏门答腊攻巨港；胜利在望时于穆西河上中炮身亡，远征军遂还（英文维基“万丹苏丹国”）。巨港于B8处理。')
EV['jay1619'] = ev('Fall of Jayakarta', '查亚卡尔塔陷落', 'evt.invasion', 1619, 1619, [(BAN, 'affected', 'phase'), (VOC, 'party', '')],
   'After the conflict over the pepper trade, the VOC under Jan Pieterszoon Coen took the port of Jayakarta from Banten and founded Batavia on its ruins, a rival that later drew Banten\'s trade away (enwiki "Banten Sultanate", "Fall of Jayakarta").',
   '因胡椒贸易之冲突，扬·彼得斯佐恩·科恩所率荷兰东印度公司自万丹夺查亚卡尔塔港，于其废墟上建巴达维亚，后夺万丹之贸易（英文维基“万丹苏丹国”“查亚卡尔塔陷落”）。')
EV['ban1656'] = ev('Banten–Batavia war (1656–1659)', '万丹—巴达维亚战争（1656—1659年）', 'evt.war', 1656, 1659, [(BAN, 'party', ''), (VOC, 'party', '')],
   'Under a renewed Batavian blockade Banten waged a guerrilla war at sea and on land, sending fireships against Dutch ships and raiding the farmlands around Batavia; Chinese merchants and Jambi brokered the peace of 1659 (enwiki "Banten Sultanate").',
   '巴达维亚再度封锁时，万丹于海陆行游击之战，以火船攻荷兰船只，袭巴达维亚周边农田；华商与占碑斡旋，1659年媾和（英文维基“万丹苏丹国”）。')
EV['ban1682'] = ev('Banten civil war (1682–1683)', '万丹内战（1682—1683年）', 'evt.civil_war', 1682, 1683, [(BAN, 'affected', 'end'), (VOC, 'party', '')],
   'Sultan Ageng Tirtayasa stormed the palace to take power back from his son Sultan Haji, who called in the VOC; a Dutch fleet freed Haji, Ageng withdrew to Tirtayasa and surrendered in March 1683; the treaty of 1684 gave the VOC the pepper monopoly, the expulsion of other Europeans and a garrison (Fort Speelwijk) (enwiki "Banten Sultanate").',
   '阿根·提尔塔亚萨苏丹攻入王宫欲自其子哈吉苏丹手中收回权力，哈吉求援于荷兰东印度公司；荷兰舰队救出哈吉，阿根退守提尔塔亚萨，1683年3月投降；1684年条约给予公司胡椒专营、逐其他欧洲人及驻军（斯佩尔韦克堡）（英文维基“万丹苏丹国”）。')
EV['tan1650'] = ev('Pagarage war (Battle of Tanara)', '帕加拉格战争（塔纳拉海战）', 'evt.battle', 1650, 1650, [(BAN, 'party', ''), (MAT, 'party', '')] + ([(CIR, 'party', '')] if SW['D3'] == 'a' else []),
   'When Banten refused Mataram\'s demand for submission, Mataram sent a fleet of 60 ships with troops from Cirebon to invade Banten; the Bantenese navy defeated it off Tanara (enwiki "Banten Sultanate", "Sultanate of Cirebon").',
   '万丹拒马打兰臣服之要求，马打兰遣井里汶兵船六十艘入侵万丹；万丹水军于塔纳拉外海败之（英文维基“万丹苏丹国”“井里汶苏丹国”）。')
EV['mat1584'] = ev('Mataram\'s break with Pajang', '马打兰脱离巴章', 'evt.independence', 1584, 1584, [(MAT, 'party', 'start'), (PAJ, 'affected', '')],
   'Senapati (Sutawijaya), who succeeded his father Ki Ageng Pamanahan about 1584, began to free Mataram from Pajang\'s control while Arya Pangiri and Prince Benawa fought over Pajang\'s throne (enwiki "Mataram Sultanate"; Britannica: Mataram originally a vassal of Pajang).',
   '约1584年继其父基·阿根·帕马纳汉之森纳帕蒂（苏塔维查亚），趁阿里亚·庞吉里与贝纳瓦王子争巴章王位之际，始脱巴章之控制（英文维基“马打兰苏丹国”；大英百科：马打兰原为巴章藩属）。', src='enwiki;britannica_mataram', start_precision='circa')
EV['paj1586'] = ev('Pajang\'s submission to Mataram', '巴章归降马打兰', 'evt.annexation', 1586, 1586, [(PAJ, 'affected', 'end'), (MAT, 'party', '')],
   'Pajang was attacked by Prince Benawa from Jipang and by Senapati from Mataram; after Arya Pangiri\'s defeat Benawa did not dare oppose Senapati and submitted Pajang to Mataram\'s rule (enwiki "Mataram Sultanate", "Kingdom of Pajang").',
   '贝纳瓦王子自吉邦、森纳帕蒂自马打兰两路攻巴章；阿里亚·庞吉里败后贝纳瓦不敢抗森纳帕蒂，以巴章归马打兰（英文维基“马打兰苏丹国”“巴章王国”）。', src='enwiki;britannica_mataram')
EV['gir1581'] = ev('Recognition of Hadiwijaya as sultan at Giri', '哈迪维查亚于吉利受尊为苏丹', 'evt.congress', 1581, 1581, [(PAJ, 'party', '')],
   'At Sunan Prapen\'s suggestion the princes of eastern Java were convened at Giri and acknowledged the king of Pajang as sultan (de Graaf; enwiki "Kingdom of Pajang" and the Giri tradition).',
   '应苏南·普拉彭之议，东爪哇诸侯会于吉利，尊巴章王为苏丹（德·赫拉夫；英文维基“巴章王国”与吉利传说）。', start_precision='circa')
EV['jep1599'] = ev('Mataram conquest of Jepara', '马打兰取哲帕拉', 'evt.invasion', 1599, 1599, [(KAL, 'affected', 'end'), (MAT, 'party', '')],
   'Senapati of Mataram took Jepara, ending the kingdom of Kalinyamat after a decline following Ratu Kalinyamat\'s death (enwiki "Kalinyamat Sultanate" infobox, 1599).',
   '马打兰之森纳帕蒂取哲帕拉，卡利尼亚马特女王卒后衰落之卡利尼亚马特王国遂亡（英文维基“卡利尼亚马特苏丹国”信息框，1599年）。', certainty='probable')
EV['sby1625'] = ev('Mataram conquest of Surabaya', '马打兰征服泗水', 'evt.war', 1614, 1625, [(SBY, 'affected', 'end'), (MAT, 'party', '')],
   'Sultan Agung attacked Surabaya\'s allies (Wirasaba 1614), defeated the allied counter-attack at Siwalan (January 1616), took Lasem, Pasuruan and Tuban (1616–1619), Madura (1624), and starved Surabaya into surrender by damming and spoiling the Brantas (1625); Jayalengkara stayed as a vassal (enwiki "Mataram conquest of Surabaya").',
   '阿贡苏丹先攻泗水之盟邦（1614年维拉萨巴），1616年1月于锡瓦兰败联军反攻，取拉森、岩望与厨闽（1616—1619年）及马都拉（1624年），截断并污染布兰塔斯河水，泗水饥困而降（1625年）；贾亚冷卡拉留为藩臣（英文维基“马打兰征服泗水”）。')
EV['bat1628'] = ev('Siege of Batavia (1628–1629)', '巴达维亚之围（1628—1629年）', 'evt.siege', 1628, 1629, [(MAT, 'party', ''), (VOC, 'affected', '')],
   'Sultan Agung besieged Batavia twice to remove the VOC and open the way to Banten; the Dutch burned his rice barns and supply ships along the coast, and the armies withdrew starving (enwiki "Mataram Sultanate", "Siege of Batavia").',
   '阿贡苏丹两度围巴达维亚，欲逐荷兰东印度公司并打通往万丹之路；荷兰人焚其沿岸粮仓与运粮船，围军饥困而退（英文维基“马打兰苏丹国”“巴达维亚之围”）。')
EV['tru1674'] = ev('Trunajaya rebellion', '特鲁纳查亚之乱', 'evt.revolt', 1674, 1680, [(MAT, 'affected', 'phase'), (VOC, 'party', '')],
   'Raden Trunajaya of Madura, with Makassarese fighters under Karaeng Galesong and the secret backing of the crown prince, rose against Amangkurat I and took the court at Plered (mid-1677); the king died in flight, and the VOC restored Amangkurat II, defeating Trunajaya at Kediri (1678) and capturing him (1679) (enwiki "Mataram Sultanate", "Trunajaya rebellion").',
   '马都拉之拉登·特鲁纳查亚得卡拉昂·加勒松所率望加锡战士及太子之暗助，起兵反阿芒库拉特一世，1677年中攻陷普雷雷德王宫；国王出奔途中卒，荷兰东印度公司扶立阿芒库拉特二世，1678年于谏义里败特鲁纳查亚，1679年擒之（英文维基“马打兰苏丹国”“特鲁纳查亚之乱”）。')
EV['cir1662'] = ev('Execution of Panembahan Girilaya', '吉利拉亚被处死', 'evt.assassination', 1662, 1662, [(CIR, 'affected', ''), (MAT, 'party', '')],
   'Amangkurat I summoned his son-in-law Panembahan Girilaya of Cirebon to Plered and had him executed, keeping his sons Mertawijaya and Kertawijaya as hostages (enwiki "Sultanate of Cirebon"; 1662 in Truhart\'s list, other accounts give the mid-1660s).',
   '阿芒库拉特一世召其婿井里汶之吉利拉亚至普雷雷德而处死之，扣其子默尔塔维查亚与克尔塔维查亚为质（英文维基“井里汶苏丹国”；特鲁哈特名录作1662年，他说作1660年代中）。', certainty='disputed') if SW['D3'] == 'a' else None
EV['cir1677'] = ev('Partition of Cirebon', '井里汶之分立', 'evt.partition', 1677, 1677, ([(CIR, 'affected', 'end')] if SW['D3'] == 'a' else []) + [(BAN, 'party', '')],
   'Sultan Ageng Tirtayasa of Banten freed the two hostage princes during the Trunajaya war and crowned them separately, Mertawijaya as Sultan Sepuh (Kasepuhan) and Kertawijaya as Sultan Anom (Kanoman), with Wangsakerta as Panembahan Cirebon, dividing the sultanate; the VOC took Cirebon under its protection in 1681 (enwiki "Sultanate of Cirebon").',
   '特鲁纳查亚之乱中万丹之阿根·提尔塔亚萨苏丹救出二质子，分别加冕：默尔塔维查亚为苏丹·塞普（卡塞普汉），克尔塔维查亚为苏丹·阿农（卡诺曼），旺萨克尔塔为井里汶帕内姆巴汉，苏丹国遂分；1681年荷兰东印度公司纳井里汶于其保护之下（英文维基“井里汶苏丹国”）。')
EV['jws1704'] = ev('First Javanese War of Succession', '第一次爪哇王位继承战争', 'evt.civil_war', 1704, 1708, [(MAT, 'affected', '' if SW['D4'] == 'a' else 'end'), (VOC, 'party', '')],
   'The VOC backed Prince Puger (Pakubuwana I) against his nephew Amangkurat III; their forces took Kartasura (August 1705), crushed Surapati at Bangil (1706), and Amangkurat III surrendered (1708) and was exiled to Ceylon; by the treaty of 1705 the VOC gained Semarang as headquarters, a garrison in the kraton, the right to build forts anywhere in Java and monopolies (enwiki "Mataram Sultanate").',
   '荷兰东印度公司支持普格尔王子（帕库布沃诺一世）对抗其侄阿芒库拉特三世；其军1705年8月取卡尔塔苏拉，1706年于班吉尔歼苏拉帕蒂，阿芒库拉特三世1708年投降，流放锡兰；依1705年条约公司以三宝垄为总部，于王宫驻军，可在爪哇任意筑堡，并获专营权（英文维基“马打兰苏丹国”）。')
if SW['D4'] == 'a':
    EV['jws1719'] = ev('Second Javanese War of Succession', '第二次爪哇王位继承战争', 'evt.civil_war', 1719, 1723, [(MAT, 'affected', ''), (VOC, 'party', '')],
       'On Pakubuwana I\'s death his sons Blitar and Purbaya attacked the kraton and Arya Mataram proclaimed himself king at Jepara; with VOC help Amangkurat IV defeated them, and the last rebels surrendered in 1723 (enwiki "Mataram Sultanate").',
       '帕库布沃诺一世卒，其子布利塔尔与普尔巴亚攻王宫，阿里亚·马打兰于哲帕拉称王；阿芒库拉特四世借荷兰东印度公司之助败之，余众1723年投降（英文维基“马打兰苏丹国”）。')
    EV['chw1740'] = ev('Chinese War (1740–1743)', '华人战争（1740—1743年）', 'evt.war', 1740, 1743, [(MAT, 'affected', ''), (VOC, 'party', '')],
       'After the Batavia massacre (October 1740) Chinese rebels moved into central Java; Pakubuwono II joined them, then changed sides; the rebels raised Sunan Kuning and took Kartasura (30 June 1742) until Cakraningrat IV of Madura recaptured it; in the settlement of 1743 the king ceded the north coast to the VOC (enwiki "Mataram Sultanate").',
       '巴达维亚屠杀（1740年10月）后华人起义军入中爪哇；帕库布沃诺二世先附之，后倒戈；起义军拥立黄巾王，1742年6月30日陷卡尔塔苏拉，后为马都拉之卡克拉宁格拉特四世收复；1743年之议和中国王割北岸予荷兰东印度公司（英文维基“马打兰苏丹国”）。')
    EV['ces1749'] = ev('Cession of Mataram to the VOC', '马打兰主权让予荷兰东印度公司', 'evt.treaty', 1749, 1749, [(MAT, 'affected', 'end'), (VOC, 'party', '')],
       'On his deathbed in December 1749 Pakubuwono II ceded the sovereignty of Mataram to the VOC, during the Third Javanese War of Succession; the VOC installed Pakubuwono III and divided the realm with Mangkubumi at Giyanti (1755) (enwiki "Mataram Sultanate").',
       '1749年12月第三次爪哇王位继承战争中，帕库布沃诺二世临终将马打兰主权让予荷兰东印度公司；公司立帕库布沃诺三世，1755年于吉扬提与曼库布米分其国（英文维基“马打兰苏丹国”）。', src='enwiki;britannica_mataram')
if BLA:
    EV['bla1597'] = ev('Pasuruan conquest of Blambangan', '岩望征服布兰邦安', 'evt.invasion', 1597, 1597, [(BLA, 'affected', 'end')],
       'Pasuruan, allied with Surabaya, took Blambangan and exterminated its royal family; a Gelgel relief force was being gathered when the Dutch visited Bali in February 1597, and a Dutch report of early 1601 says the conquest happened "some years ago" (Babad Gumi: 1520 Śaka, 1598) (enwiki "Blambangan Kingdom"). Pasuruan is recorded defer in this batch.',
       '与泗水结盟之岩望取布兰邦安，尽杀其王族；1597年2月荷兰人访巴厘时格尔格尔正集兵往援，1601年初荷兰报告称其事在“数年前”（《大地史》：塞迦历1520年，即1598年）（英文维基“布兰邦安王国”）。岩望于本批记为暂缓。', certainty='probable')

# ------------------------------------------------------------------ 10. relations
def rel(a, b, t, **kw):
    if a and b:
        d.add_relation(a, b, t, **kw)
rel(DEM, PAJ, 'succeeded_by', start=1554, certainty='probable', source='enwiki;britannica_java_islam', note_en='Hadiwijaya moved the regalia of Demak to Pajang after Arya Penangsang\'s death; Demak became a dependent seat', note_zh='阿里亚·佩南桑死后哈迪维查亚迁淡目王器于巴章；淡目降为附属之公座')
rel(SBY, DEM, 'split_from', start=1546, certainty='probable', source=W, note_en='Independent at Trenggana\'s death (1546), after submitting to Demak in 1530', note_zh='1530年降于淡目，特伦加纳卒（1546年）而独立')
rel(SBY, MAT, 'merged_into', start=1625, certainty='certain', source=W, note_en='Surrendered to Sultan Agung (1625); Jayalengkara kept as a vassal until his death', note_zh='1625年降于阿贡苏丹；贾亚冷卡拉留为藩臣至卒')
rel(MAT, PAJ, 'split_from', start=1584, certainty='probable', source='enwiki;britannica_mataram', note_en='Senapati freed the fief of Mataram from Pajang (c. 1584)', note_zh='森纳帕蒂使马打兰封地脱离巴章（约1584年）')
rel(PAJ, MAT, 'merged_into', start=1586, certainty='probable', source='enwiki;britannica_mataram', note_en='Prince Benawa submitted Pajang to Mataram (1586)', note_zh='贝纳瓦王子以巴章归马打兰（1586年）')
rel(KAL, MAT, 'merged_into', start=1599, certainty='probable', source=W, note_en='Senapati took Jepara (1599)', note_zh='森纳帕蒂取哲帕拉（1599年）')
rel(BAN, CIR, 'split_from', start=1552, certainty='probable', source=W, note_en='Hasanuddin ruled Banten in his own right from 1552 (a province of Cirebon 1527–1552)', note_zh='1552年起哈桑丁以己名统治万丹（1527—1552年为井里汶之省）')
if SW['D3'] == 'a':
    rel(CIR, MAT, 'vassal_of', start=1613, end=1677, certainty='probable', source=W, note_en='Mataram\'s ally and vassal (enwiki infobox from 1613); its own house and external action kept (I5 holds)', note_zh='马打兰之盟邦与藩属（英文维基信息框自1613年）；保有本家王室与对外行动（合于I5）')

# ------------------------------------------------------------------ 11. exclusions (S128 screen: records of G1a; new candidates)
def X(**kw):
    return d.add_exclusion(region_id=SEA, **kw)
X(name_en='Sumedang Larang', name_zh='苏美丹拉朗', start=1585, end=1620, outcome='i4', related_polity_id=CIR, source=W,
  reason_en='The Sundanese kingdom of Sumedang in the Parahyangan, a part of Sunda and Galuh and later of Cirebon; under Prabu Geusan Ulun, heir of the Pajajaran regalia (1578), it declared itself sovereign from Cirebon (1585) and joined Mataram as a regency (1620; Cirebon defeated it for Mataram in 1618–1619). The independent years rest on the Babad Sumedang alone; no contemporary record of them is known before the VOC reports of its rebellions as a Mataram regency (1631–1636) (S128 C086)',
  reason_zh='勃良安之巽他王国苏美丹，先后为巽他、加卢及井里汶之一部；继承帕查查兰王器（1578年）之格乌桑·乌伦王时宣布脱离井里汶自主（1585年），1620年以摄政领附于马打兰（1618—1619年井里汶为马打兰击败之）。其独立诸年仅据《苏美丹纪》；在荷兰东印度公司记其以马打兰摄政领身份反叛（1631—1636年）以前无同时代记载（S128 C086）')
for nm, zh, s, e, rp_, en_r, zh_r in [
        ('Giri', '吉利', 1485, 1680, DEM, 'The priest-kings (sunan, panembahan) of Giri near Gresik, from Sunan Giri (Prabu Satmata, 1485) to the conquest by Mataram and the VOC (1680), who held their own lands and arbitrated among the Javanese princes (the recognition of Pajang\'s sultan, 1581). Found in enwiki\'s "List of monarchs of Java" (Truhart), not in the S128 screen: to be screened at the region close (I1 and I5 against Demak, Surabaya and Mataram)',
         '格雷西克附近吉利之祭司王（苏南、帕内姆巴汉），自苏南·吉利（普拉布·萨特马塔，1485年）至为马打兰与荷兰东印度公司所征服（1680年），自有其地，为爪哇诸侯仲裁（1581年尊巴章王为苏丹）。见于英文维基“爪哇君主列表”（特鲁哈特），不在S128筛选之列：留待区域收尾筛选（对淡目、泗水、马打兰检验I1与I5）'),
        ('Pasuruan', '岩望', 1513, 1617, SBY, 'The Hindu, later Muslim, principality of Pasuruan in eastern Java (Menak Sepetak fl. 1513), which killed Trenggana\'s campaign (1546), conquered Blambangan (1597) and fell to Mataram (1616 or 1617); Surapati\'s Pasuruan (1686–1707) is another regime. Found in enwiki\'s "List of monarchs of Java", not in the S128 screen: to be screened at the region close',
         '东爪哇岩望之印度教、后改宗伊斯兰之公国（梅纳克·塞佩塔克1513年在位），挫特伦加纳之征（1546年），征服布兰邦安（1597年），1616或1617年为马打兰所取；苏拉帕蒂之岩望（1686—1707年）为另一政权。见于英文维基“爪哇君主列表”，不在S128筛选之列：留待区域收尾筛选'),
        ('Tuban', '厨闽', 1478, 1619, DEM, 'The old Majapahit port of Tuban under its own adipati line (Arya Wilatikta, fl. 1513), taken by Demak about 1527, a member of Surabaya\'s alliance and conquered by Mataram (1619). Found in enwiki\'s "List of monarchs of Java", not in the S128 screen: to be screened at the region close (its independent years before 1527 and after 1546)',
         '满者伯夷旧港厨闽，由本地诸公世系治理（阿里亚·维拉提克塔，1513年在位），约1527年为淡目所取，后为泗水之盟成员，1619年为马打兰所征服。见于英文维基“爪哇君主列表”，不在S128筛选之列：留待区域收尾筛选（1527年前与1546年后之独立诸年）')]:
    X(name_en=nm, name_zh=zh, start=s, end=e, start_precision='circa', outcome='defer', related_polity_id=rp_, source=W, reason_en=en_r, reason_zh=zh_r)
if SW['D5'] == 'a':
    X(name_en='Blambangan (Tawangalun\'s kingdom and after)', name_zh='布兰邦安（陶旺阿伦之王国及其后）', start=1633, end=1768, outcome='defer', related_polity_id=BLA, source=W,
      reason_en='S136 D5 a: the later Blambangan of Mas Karian (?–1632), Tawangalun I (1633–1639), Mataram\'s conquest (1639), Tawangalun II at Macan Putih (1645 or after Mataram\'s withdrawal in 1659 to 1691), the succession wars and Buleleng\'s expedition (1697), and the princes under Balinese (Mengwi) overlordship to the VOC conquest (1767–1768). Another house than the first kingdom (a gap of over 25 years, §3.3); its independent years and V1 under the Balinese overlords need the VOC records (Margana 2007): deferred to the region close, after the Balinese kingdoms (G1b)',
      reason_zh='S136 D5 a：后期布兰邦安：马斯·卡里安（？—1632年），陶旺阿伦一世（1633—1639年），马打兰征服（1639年），马坎普提之陶旺阿伦二世（1645年或马打兰1659年撤兵后至1691年），继承之争与布莱伦远征（1697年），及巴厘（门格维）宗主下之诸王至荷兰东印度公司征服（1767—1768年）。与前期王国非同一王室（间隔逾25年，§3.3）；其独立诸年及巴厘宗主下之V1须据荷兰东印度公司档案（马尔加纳2007年）：留待区域收尾，在巴厘诸国（G1b）之后')
else:
    X(name_en='Blambangan Kingdom', name_zh='布兰邦安王国', start=1513, end=1768, start_precision='circa', outcome='defer', source=W,
      reason_en='S136 D5 b: the Hindu kingdom of the eastern salient, from Menak Pentor (fl. 1513) to the VOC conquest (1767–1768), with a break at the conquest by Pasuruan (1597) and later periods under Mataram and Balinese overlords; deferred as a whole to the region close (S128 C081)',
      reason_zh='S136 D5 b：爪哇东角之印度教王国，自梅纳克·彭托尔（1513年在位）至荷兰东印度公司征服（1767—1768年），中经岩望征服（1597年）之断裂及马打兰、巴厘宗主下之后期；整体留待区域收尾（S128 C081）')

# ------------------------------------------------------------------ 12. flags (§7c, strict): none attested
# The infobox images of "Banten Sultanate" (Flag of the Sultanate of Banten.svg) and "Mataram Sultanate" (Flag of the Mataram
# Sultanate.svg) are modern drawings without a dated source (infobox images are not evidence, §7c); the Cirebon banner in the
# Tropenmuseum (Macan Ali calligraphy) is an undated object, later than 1677. No rows.

# ------------------------------------------------------------------ 13. Cliopatria crosswalk (§2a)
XW = [(DEM, 'Demak Sultanate', 'same', 'Q49322', 'Snapshots 1475–1551 (ours to 1554)', '快照为1475—1551年（本库至1554年）'),
      (CIR, 'Sultanate of Cirebon', 'same', 'Q2077648', 'Snapshots 1482–1676 (ours from 1479)', '快照为1482—1676年（本库自1479年）'),
      (BAN, 'Sultanate of Banten', 'same', 'Q734867', 'Snapshots 1529–1808 (ours 1552–1683; the rest is the VOC client state, I2)', '快照为1529—1808年（本库1552—1683年；其余为荷兰东印度公司附庸，I2）'),
      (MAT, 'Mataram Sultanate', 'same', 'Q402145', 'Snapshots 1588–1743 (no snapshot 1677–1682)', '快照为1588—1743年（1677—1682年无快照）'),
      (PAJ, 'Kingdom of Pajana', 'same', 'Q2390716', 'Snapshots 1572–1587; Cliopatria\'s Wikipedia link points to "Lontara script" by mistake', '快照为1572—1587年；Cliopatria之维基链接误指“龙塔拉文字”')]
if BLA:
    XW.append((BLA, 'Blambangan Kingdom', 'part', 'Q287996', 'Snapshots 1519–1743; ours is the first kingdom to 1597 (the later kingdom recorded defer)', '快照为1519—1743年；本库为至1597年之前期王国（后期王国记为暂缓）'))
for pid, name, rel_, qid, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel_, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 14. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state),
#     #18 Benin 1440–1600 (a regional power), #4 Joseon 1392–1592; Ayutthaya and Konbaung (S134–S135) for the region.
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
TECH = g('C', 'Wet-rice farming, timber mosques and teak shipbuilding: the ordinary technology of the Javanese states.', '水稻农业、木构清真寺与柚木造船：爪哇诸国之通行技术。')
TECHG = g('B', 'Bronze cannon, firearms and fortified ports; Javanese junks among the largest ships of the region.', '铜炮、火器与设防港口；爪哇大帆船为区域最大船只之列。')
SOC = g('C', 'Pesantren schooling and royal charity; bondage and corvée; no relief beyond the ordinary.', '寄宿经学院教育与王室施舍；依附民与徭役；赈济未逾常例。')
SOCL = g('C', L + 'customary obligations under the adipati.', LZ + '诸公之下之习惯义务。')
def CC(econ, mil, cult, gov, tech=TECH, soc=SOC):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def LL(econ, mil, cult, gov, tech=TECH):
    return CC(econ, mil, cult, gov, tech=tech, soc=SOCL)
RAT_ = {}
RAT_[DEM] = {DEM_START: CC(g('B', 'Rice exports to Malacca; the most populous port of Java (Pires).', '向马六甲输出稻米；爪哇人口最多之港（皮雷斯）。'), g('B', 'Hegemony over the north-coast ports; war with Daha.', '称霸北岸诸港；与达哈交战。'),
                           g('B', 'The Grand Mosque of Demak and the Wali Songo: the first Islamic state of Java.', '淡目大清真寺与九贤：爪哇首个伊斯兰国家。'), g('B', 'Ulama as qadi and mufti beside the ruler.', '乌里玛任法官与穆夫提辅佐君主。'), tech=TECHG),
             1518: CC(g('B', 'Trade from Malacca to Maluku, though the fleet losses of 1513–1521 hurt it.', '贸易自马六甲至马鲁古，然1513—1521年舰队损失重创之。'), g('B', 'Took Banten, Sunda Kelapa and Tuban; failed at Malacca and Pasuruan.', '取万丹、巽他格拉巴与厨闽；败于马六甲与岩望。'),
                      g('B', 'The spread of Islam under the Wali Songo.', '九贤传播伊斯兰教。'), g('C', 'Rule through vassal adipati and marriage ties.', '经由藩属诸公与姻亲统治。'), tech=TECHG),
             1546: CC(g('C', 'Trade disrupted by the succession war.', '贸易为继承之争所阻。'), g('D', 'Civil war; vassals broke away.', '内战；诸藩离去。'),
                      g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'Rulers murdered in turn; the realm fell apart.', '君主相继被弑；国土瓦解。'))}
RAT_[CIR] = {1479: CC(g('B', 'A thriving port with Arab, Chinese and Javanese traders.', '阿拉伯、华人与爪哇商人云集之繁荣港口。'), g('C', 'Threw off Sunda\'s overlordship without great wars.', '无大战而摆脱巽他宗主权。'),
                      g('B', 'Gunungjati\'s court a centre of Islamic preaching in West Java.', '古农贾迪之朝廷为西爪哇传教中心。'), g('C', 'A port kingdom under a saint-king.', '圣徒君主治下之港口王国。')),
             1527: CC(g('B', 'The port and the trade of Banten in its hands.', '掌港口与万丹之贸易。'), g('B', 'Took Banten and Sunda Kelapa with Demak; defeated the Portuguese fleet.', '与淡目共取万丹与巽他格拉巴；败葡萄牙舰队。'),
                      g('B', 'Islam spread inland to Kuningan, Majalengka and Galuh.', '伊斯兰教传入库宁安、马查楞卡与加卢。'), g('C', 'A dynasty ruling Cirebon and Banten.', '兼治井里汶与万丹之王朝。')),
             1568: CC(g('C', 'A regional port in Banten\'s and Mataram\'s shadow.', '处万丹与马打兰阴影下之区域港口。'), g('C', 'Few wars under a scholarly king.', '学者君主治下战事甚少。'),
                      g('B', 'A centre of Islamic learning that influenced early Mataram.', '影响早期马打兰之伊斯兰学术中心。'), g('C', 'Long, quiet reign.', '长期平静之治。'))}
if SW['D3'] == 'a':
    RAT_[CIR][1613] = CC(g('C', 'Regional port trade.', '区域港口贸易。'), g('C', 'Fought Sumedang and Ciamis for Mataram.', '为马打兰征苏美丹与恰米斯。'),
                         g('B', 'Islamic learning; Cirebonese batik and court arts.', '伊斯兰学术；井里汶蜡染与宫廷艺术。'), g('C', 'An old king under Mataram\'s overlordship.', '马打兰宗主下之老王。'))
    RAT_[CIR][1649] = CC(g('C', 'Trade squeezed between Banten and Mataram.', '贸易夹于万丹与马打兰之间。'), g('D', 'Fleet destroyed off Tanara (1650).', '塔纳拉外海舰队覆没（1650年）。'),
                         g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'Ruler executed by the overlord; heirs held hostage.', '君主为宗主所杀；继承人被扣为质。'))
RAT_[KAL] = {1549: CC(g('B', 'Jepara\'s port and teak shipbuilding.', '哲帕拉港与柚木造船。'), g('B', 'Fleets of 40 and 300 ships against Portuguese Malacca.', '以四十艘与三百艘船攻葡属马六甲。'),
                      g('C', 'The queen\'s mosque and tomb at Mantingan.', '女王于曼廷安之清真寺与陵墓。'), g('B', 'A queen who held Jepara through civil war and kept allies.', '历内战而保哲帕拉、维系盟友之女王。'), tech=TECHG),
             1579: LL(g('C', 'Port trade continued.', '港口贸易延续。'), g('C', 'No great wars until Mataram took Jepara.', '马打兰取哲帕拉前无大战。'),
                      g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A lesser successor.', '较弱之继承者。'))}
RAT_[BAN] = {1552: CC(g('B', 'Pepper from Lampung and the Sunda Strait trade.', '楠榜胡椒与巽他海峡贸易。'), g('B', 'Took Pakuan Pajajaran (1579), ending the Sunda kingdom.', '取帕坤帕查查兰（1579年），终结巽他王国。'),
                      g('B', 'The Great Mosque of Banten and Islamisation of West Java.', '万丹大清真寺与西爪哇伊斯兰化。'), g('B', 'Co-rule of father and son; orderly successions.', '父子共治；继承有序。'), tech=TECHG),
             1580: CC(g('A', 'A leading pepper emporium of Asia, visited by the Dutch and English.', '亚洲首要胡椒商埠，荷英商人纷至。'), g('C', 'Failed before Palembang (1596); civil war 1602–1609.', '败于巨港（1596年）；1602—1609年内战。'),
                      g('B', 'A cosmopolitan port city with Chinese, Gujarati and European quarters.', '华人、古吉拉特与欧洲人杂居之国际港城。'), g('C', 'Minorities and regencies; factional civil war.', '幼主与摄政；派系内战。'), tech=TECHG),
             1619: CC(g('B', 'Pepper and the first large sugar plantations of Java.', '胡椒与爪哇首批大型甘蔗种植园。'), g('B', 'Held off Batavia; defeated Cirebon at Tanara (1650).', '抗衡巴达维亚；塔纳拉败井里汶（1650年）。'),
                      g('B', 'The sultan\'s title from Mecca (1638), the first in Java.', '自麦加获苏丹称号（1638年），爪哇首例。'), g('B', 'Wide diplomacy from Aceh to Coromandel.', '自亚齐至科罗曼德尔之广泛外交。'), tech=TECHG),
             1651: CC(g('A', 'Free trade with England and Denmark; canals and new rice lands from Tanara to Anyer.', '与英、丹自由贸易；塔纳拉至安耶尔之运河与新稻田。'), g('B', 'A sea and land war against Batavia (1656–1659).', '对巴达维亚之海陆战争（1656—1659年）。'),
                      g('B', 'The last flowering of Banten\'s court and mosque culture.', '万丹宫廷与清真寺文化之最后繁荣。'), g('B', 'Ageng\'s strong rule until his son turned to the VOC.', '阿根统治强固，至其子投靠公司。'),
                      tech=g('B', 'Large irrigation works; muskets and cannon bought from Europe.', '大型水利工程；购自欧洲之火枪与火炮。'))}
RAT_[MAT] = {1584: CC(g('C', 'An inland rice kingdom.', '内陆稻作王国。'), g('B', 'Took Pajang, Demak, Madiun and Kediri.', '取巴章、淡目、马迪运与谏义里。'),
                      g('C', 'Kotagede and its royal mosque.', '科塔格德及其王家清真寺。'), g('C', 'A new dynasty building its realm by conquest.', '以征服立国之新王朝。')),
             1613: CC(g('B', 'Rice surpluses and tribute from the conquered ports.', '稻米余粮与被征服港口之贡赋。'), g('A', 'Conquered Surabaya, Madura and most of Java; besieged Batavia.', '征服泗水、马都拉与爪哇大部；围巴达维亚。'),
                      g('B', 'The Javanese calendar (1633) and the Imogiri royal tombs.', '爪哇历（1633年）与伊莫吉里王陵。'), g('B', 'Agung\'s autocratic but effective rule over Java.', '阿贡对爪哇专制而有效之统治。'), tech=TECHG),
             1646: CC(g('D', 'Ports closed and ships destroyed; the coastal economy ruined.', '封港毁船；沿海经济凋敝。'), g('C', 'Peace with the VOC; no great campaigns.', '与公司媾和；无大征伐。'),
                      g('C', 'The brick palace at Plered.', '普雷雷德砖宫。'), g('D', 'Massacres of ulama and nobles; rebellion followed.', '屠杀乌里玛与贵族；继之以叛乱。')),
             1677: CC(g('C', 'Lands and revenues ceded to the VOC for its help.', '为酬公司之助割地让利。'), g('C', 'Restored by VOC arms; Surapati defied the king.', '依公司兵力复国；苏拉帕蒂抗命。'),
                      g('C', 'The new court at Kartasura.', '卡尔塔苏拉新宫。'), g('C', 'A king dependent on the VOC, intriguing against it.', '依赖公司而暗中掣肘之君主。'))}
if SW['D4'] == 'a':
    RAT_[MAT][1703] = CC(g('D', 'Tribute of rice, timber and coffee to the VOC.', '向公司进贡稻米、木材与咖啡。'), g('D', 'Wars of succession fought by VOC arms.', '王位继承战争仰仗公司兵力。'),
                         g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'Kings installed with VOC help; repeated revolts.', '君主借公司扶立；叛乱屡起。'))
    RAT_[MAT][1726] = CC(g('D', 'The north coast ceded (1743).', '割北岸（1743年）。'), g('D', 'The capital lost to rebels (1742).', '都城陷于叛军（1742年）。'),
                         g('C', 'The new court at Surakarta (1745).', '梭罗新宫（1745年）。'), g('D', 'Court intrigue and dependence, ending in the cession of sovereignty.', '宫廷倾轧与依附，终于让出主权。'))
else:
    RAT_[MAT][1703] = CC(g('D', 'Tribute and monopolies demanded by the VOC.', '公司索取贡赋与专营权。'), g('D', 'Lost the capital to the VOC and Pakubuwana I.', '都城失于公司与帕库布沃诺一世。'),
                         g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'A king displaced by a VOC-backed uncle.', '为公司所扶之叔父所取代之君主。'))
RAT_[PAJ] = {PAJ_START: LL(g('C', L + 'an inland rice kingdom.', LZ + '内陆稻作王国。'), g('B', 'Halted Demak\'s inland drive; took Kediri.', '遏止淡目内陆扩张；取谏义里。'),
                           g('C', L + 'chronicle tradition only.', LZ + '仅有编年史传统。'), g('B', 'Acknowledged as sultan by the east Javanese princes (1581).', '受东爪哇诸侯尊为苏丹（1581年）。')),
             1583: LL(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'Lost to Benawa and Mataram.', '败于贝纳瓦与马打兰。'),
                      g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'A usurper overthrown within three years.', '三年内即被推翻之篡位者。'))}
RAT_[SBY] = {1546: LL(g('B', 'The leading port of eastern Java on the Malacca–Maluku route.', '马六甲—马鲁古航路上东爪哇首要港口。'), g('B', 'Led the eastern alliance; held Mataram off for decades.', '领导东方之盟；数十年抵御马打兰。'),
                      g('B', 'A court of Old Javanese literature (de Graaf).', '古爪哇文学之宫廷（德·赫拉夫）。'), g('C', L + 'dukes known by name only.', LZ + '诸公仅知其名。'), tech=TECHG)}
if BLA:
    RAT_[BLA] = {1513: LL(g('C', L + 'the port of Panarukan.', LZ + '帕纳鲁坎港。'), g('C', 'Held Pasuruan off until 1597.', '至1597年抵御岩望。'),
                          g('C', L + 'the last Hindu court of Java.', LZ + '爪哇最后之印度教宫廷。'), g('C', 'A Hindu kingdom under Gelgel\'s overlordship.', '格尔格尔宗主下之印度教王国。'))}

RSRC = {DEM: 'enwiki;sluglett2012', CIR: W, KAL: W, BAN: W, MAT: 'enwiki;britannica_mataram', PAJ: 'enwiki;britannica_java_islam', SBY: W}
if BLA: RSRC[BLA] = 'enwiki;cliopatria'
ALL = OLD + NEWP
for pid in ALL:
    for sid in PH[pid]:
        ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
        gr = RAT_[pid][int(ph['start'])]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source=W)

d.save()
print('S136: switches', SW, 'new', NEW, 'phases', {k: len(v) for k, v in PH.items()})
