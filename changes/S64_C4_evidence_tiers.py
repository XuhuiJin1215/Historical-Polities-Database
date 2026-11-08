"""S64 — Stage 2.14 close, batch C4: evidence tiers and traditional starts (proposed).

Gives the I4 evidence tier a testable rule (proposed standards v1.24: the midpoint test) and applies it to the
oral-tradition kingdoms listed for review in S35, S36, S39, S40, S56, S58 and S59, to the pre-1438 Inca state, to the
B-tier polities in Asia, and to five clear cases found in a sweep of Africa, the Americas and Oceania before 1800.
Checks the v1.16 traditional starts (Bunyoro, Lydia, Buganda, Bono, Manipur) and settles the disputed items
(Zamfara, Mutapa, Ife, Kuba). One switch per decision, set to the recommendation.
Facts checked against English Wikipedia (November 2026): see notes/sessions/2026-11-07-S64-C4-evidence-tiers.md.
The standards amendment (v1.24) is in the session report and is written into docs/standards.md only on approval.

Run from the repo root:  python changes/S64_C4_evidence_tiers.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S64) -------------------------------------------------------------------------------------------
RULE = 'midpoint'      # D1: 'midpoint' = tier A if a contemporary written record names the polity or its ruler within the
                       #     first half of its years, otherwise B (C unchanged); 'start' = A only if the first such record
                       #     falls within a century of the start; 'none' = no tier changes, no tier notes
SWEEP = 'clear'        # D3: 'clear' = also apply the rule to the five clear cases of the sweep (Sosso, Purépecha, Lozi,
                       #     Kénédougou, Geledi); 'none'
ASIA = 'apply'         # D4: 'apply' = Kozhikode and Kenesary's khanate B -> A (contemporary records from their start);
                       #     'none' = Asian B tiers left as they are
LYDIA = -680           # D5: -680 = start at Gyges (Assyrian annals), Heraclid start a "Traditional (nominal) start" label;
                       #     'keep' = c. 1200 BCE (century, disputed)
BONO = 1450            # D6: 1450 = start at the first rulers with a narrative tradition (Ameyaw, Obunumankoma);
                       #     1300 = archaeological urban phase (14th century); 'keep' = 11th century
BUNYORO = 'century'    # D7: 'century' = traditional start kept (I4 v1.16 clause 1), dated "16th century" as in enwiki;
                       #     1710 = start at Olimi III (strict clause 2); 'keep' = c. 1550
BUGANDA = 'add'        # D8: 'add' = traditional start kept and Kato Kintu and Chwa I entered (enwiki list); 'none'
MUTAPA = 1884          # D9: 1884 = Portuguese conquest of Chidima (enwiki infobox), Chioko's resistance a note (as Bunyoro);
                       #     1902 = death of Chioko; 'keep' = 1888

d = Data('.', session='S64')
W = 'enwiki'

# ---- D1–D4 evidence: first contemporary written record naming the polity or its ruler -----------------------------------
# pid: (year or None, text_en, text_zh). None = no contemporary written record.
LIST = {
    # G05 (S35, S36)
    'P00594': (1894, "1894 (Count von Götzen's expedition, the first European visit)", '1894年（冯·格岑伯爵考察队，欧洲人首访）'),
    'P00627': (1862, '1862 (Speke and Grant at the court of Mutesa I; Arab traders had arrived in the 1840s)',
               '1862年（斯皮克与格兰特抵穆特萨一世宫廷；阿拉伯商人1840年代已至）'),
    'P00595': (1593, 'late 16th–17th century (Ethiopian and Jesuit records, ed. Beckingham and Huntingford 1954)',
               '16世纪末至17世纪（埃塞俄比亚与耶稣会文献，贝金厄姆与亨廷福德1954年编）'),
    'P00752': (1750, '18th century (first European reports; Turco-Egyptian expeditions from 1839)',
               '18世纪（欧洲人最早记述；1839年起土耳其-埃及远征）'),
    'P00592': (None, 'Portuguese reports of the 16th century describe the Benadir towns but do not name the sultanate',
               '16世纪葡萄牙记载述及贝纳迪尔诸城，未及该苏丹国之名'),
    'P00849': (1840, '19th century (European reports of the Benadir hinterland)', '19世纪（欧洲人关于贝纳迪尔内陆之记述）'),
    'P00850': (1858, '1858 (Burton and Speke at Lake Tanganyika; Stanley and Livingstone at Usige, 1871)',
               '1858年（伯顿与斯皮克至坦噶尼喀湖；1871年斯坦利与利文斯敦至乌西盖）'),
    'P00799': (1862, '1862 (Speke and Grant at the court of Kamurasi)', '1862年（斯皮克与格兰特抵卡穆拉西宫廷）'),
    # G06 (S39, S40)
    'P00440': (1493, "the 1490s (al-Maghili's letters to Muhammad Rumfa; Leo Africanus, 1526)",
               '1490年代（马吉利致穆罕默德·伦法书信；利奥·阿非利加努斯，1526年）'),
    'P00451': (1526, '1526 (Leo Africanus, "Zegzeg"); the Chronicle of Zaria was compiled in the 20th century from oral tradition',
               '1526年（利奥·阿非利加努斯，「泽格泽格」）；《扎里亚编年史》系20世纪据口传编成'),
    'P00474': (1905, 'the 1900s (British reports; Northcote Thomas, 1911); the Igbo-Ukwu finds (9th–10th century) attest the ritual centre',
               '1900年代（英国记载；诺斯科特·托马斯，1911年）；伊博-乌库出土物（9—10世纪）证其宗教中心'),
    'P00503': (None, 'known from archaeology (Ife sculpture, 12th–15th century) and oral tradition',
               '据考古（伊费雕塑，12—15世纪）与口传可知'),
    'P00505': (1629, '1629 ("Bonnoe" on a Dutch map)', '1629年（荷兰地图上之「Bonnoe」）'),
    'P00684': (1902, '1902 (German arrival at Foumban; Njoya\'s history in the Bamum script, c. 1900s)',
               '1902年（德人抵丰班；恩乔亚以巴穆姆文字所撰史书，约1900年代）'),
    'P00825': (1884, "1884 (Wissmann's visit, 1884–1885)", '1884年（维斯曼来访，1884—1885年）'),
    'P00760': (1850, '19th century (Portuguese and British travellers)', '19世纪（葡萄牙与英国旅行者）'),
    'P00758': (1806, "1806 (the Portuguese pombeiros' journey; the court offices are attested only from the early 19th century)",
               '1806年（葡萄牙庞贝罗商队之行；宫廷官职仅自19世纪初可证）'),
    'P00811': (1874, "1874 (Cameron at the court of Kasongo Kalombo; Swahili traders from the 1860s)",
               '1874年（卡梅伦抵卡松戈·卡隆博宫廷；斯瓦希里商人1860年代已至）'),
    'P00704': (1608, "1608 (Portuguese reports of Kalonga Muzura's alliance; Bocarro, 1616)", '1608年（葡萄牙关于卡隆加穆祖拉结盟之记载；博卡罗，1616年）'),
    'P00610': (1500, 'the 15th–16th centuries (Portuguese coastal trade; the French at Saint-Louis from 1659)',
               '15—16世纪（葡萄牙沿海贸易；1659年起法国据圣路易）'),
    'P00754': (1594, '16th century (Portuguese reports; Almada, 1594)', '16世纪（葡萄牙记载；阿尔马达，1594年）'),
    'P00717': (1553, '1553 (first direct Portuguese contact; on Portuguese maps from 1570)', '1553年（与葡萄牙人首次直接接触；1570年起见于葡萄牙地图）'),
    'P00759': (1526, '1526 (Leo Africanus describes the kingdom of "Medra"; the name is on Fra Mauro\'s map of 1459)',
               '1526年（利奥·阿非利加努斯记「梅德拉」王国；其名已见于1459年弗拉·毛罗地图）'),
    'P00764': (1594, '16th century (Portuguese reports of the Sierra Leone estuary; Almada, 1594)', '16世纪（葡萄牙关于塞拉利昂河口之记载；阿尔马达，1594年）'),
    'P00790': (1594, '16th century (Portuguese reports of the "Farim Cabo"; Almada, 1594)', '16世纪（葡萄牙关于「卡布法林」之记载；阿尔马达，1594年）'),
    'P00613': (1526, '1526 (Leo Africanus, "Zanfara")', '1526年（利奥·阿非利加努斯，「赞法拉」）'),
    'P00711': (1512, "1512 (António Fernandes' journeys, 1511–1516)", '1512年（安东尼奥·费尔南德斯之行，1511—1516年）'),
    # Americas (S58): the Cusco state before the Spanish
    'P00715': (1527, '1527 (Pizarro\'s expedition at Tumbes); the chronicles of the reigns were written after the conquest from Inca tradition',
               '1527年（皮萨罗远征队至通贝斯）；诸王事迹之编年史均系征服后据印加传统写成'),
    # Asia: B tiers re-checked
    'P01391': (1560, 'the 16th century (Burmese records of the conquest by Bayinnaung, 1560; Ahom chronicles); the court chronicle survives in an 18th–19th-century reconstruction',
               '16世纪（缅甸关于莽应龙1560年征服之记载；阿洪编年史）；宫廷编年史存18—19世纪重建本'),
}
ASIA_A = {
    'P01385': (1342, "1342 (Ibn Battuta's account of the Samuri of Calicut)", '1342年（伊本·白图泰记卡利卡特之萨穆里）'),
    'P01369': (1841, '1841 (Russian official correspondence)', '1841年（俄国官方文书）'),
}
SWEEP_LIST = {
    'P00554': (None, 'known from the Sundiata epic and from Ibn Khaldun (c. 1393), both later', '据《松迪亚塔史诗》与伊本·赫勒敦（约1393年）可知，皆为后世'),
    'P00623': (1521, '1521 (Spanish contact, 1521–1522); the Relación de Michoacán (c. 1540) records the tradition',
               '1521年（与西班牙人接触，1521—1522年）；《米却肯纪事》（约1540年）载其传统'),
    'P00842': (1853, "1853 (Livingstone's visit)", '1853年（利文斯敦来访）'),
    'P00841': (1888, "1888 (Binger's visit)", '1888年（班热来访）'),
    'P00853': (1843, 'the 1840s (European reports: Christopher 1843, Guillain 1847)', '1840年代（欧洲记载：克里斯托弗1843年，吉兰1847年）'),
}


def half_year(pid):
    """Year by which half of the polity's years (counted over its spans) have passed."""
    sp = [(int(s['start']), d._end(s['end'])) for s in d.spans(pid)]
    total = sum(b - a for a, b in sp)
    left = total / 2
    for a, b in sp:
        if b - a >= left:
            return a + left
        left -= b - a
    return sp[-1][1]


def tier_for(pid, F):
    if RULE == 'midpoint':
        return 'A' if F is not None and F <= half_year(pid) else 'B'
    start = int(d.spans(pid)[0]['start'])
    return 'A' if F is not None and F - start <= 100 else 'B'


def append_note(pid, en, zh):
    s = d.spans(pid)[0]
    new_en = (s['note_en'].rstrip() + ('' if s['note_en'].rstrip().endswith('.') else '.') + ' ' + en) if s['note_en'] else en
    new_zh = (s['note_zh'].rstrip() + ('' if s['note_zh'].rstrip().endswith('。') else '。') + zh) if s['note_zh'] else zh
    d.set_span(pid, 1, source=W, note_en=new_en, note_zh=new_zh)


def evidence(pid, F, en, zh):
    t = tier_for(pid, F)
    if d.polity(pid)['evidence_tier'] != t:
        d.set_polity(pid, evidence_tier=t, source=W)
    rule = 'I4 v1.24'
    if F is None:
        append_note(pid, f'Evidence tier {t} ({rule}): no contemporary written record; {en}.',
                    f'证据等级{t}（{rule}）：无同时代文字记载；{zh}。')
    else:
        append_note(pid, f'Evidence tier {t} ({rule}): first contemporary record {en}.',
                    f'证据等级{t}（{rule}）：最早同时代记载为{zh}。')
    return t


# ---- D5 Lydia ---------------------------------------------------------------------------------------------------------
LYD = 'P00031'
if LYDIA != 'keep':
    d.set_span(LYD, 1, start=LYDIA, start_precision='circa', certainty='', source=W, drop_phases=True,
               note_en='Lydia enters the record with Gyges, founder of the Mermnad dynasty, named as Gugu of Luddi in the annals of '
                       'Ashurbanipal (c. 680 BCE; Herodotus tells how he took the throne from Candaules). Traditional (nominal) start: '
                       'c. 1185 BCE — Herodotus gives the Heraclid dynasty 22 generations and 505 years before Gyges, preceded by the '
                       'Maeonian kings Manes and Atys; the first two dynasties are legendary and the later Heraclids at most '
                       'semi-legendary (I4 v1.16, clause 2). Ends 546 BCE: Cyrus II took Sardis and Croesus.',
               note_zh='吕底亚自美尔姆纳德王朝开创者巨吉斯始见记载，亚述巴尼拔年鉴称之为「卢迪之古古」（约前680年；希罗多德记其自坎道列斯手中夺位）。'
                       '传统（名义）起始：约前1185年——希罗多德称巨吉斯之前赫拉克勒斯王朝传22代、历505年，其前尚有迈奥尼亚王马奈斯与阿提斯；'
                       '前两朝属传说，赫拉克勒斯王朝后期诸王至多半属传说（I4 v1.16第2款）。前546年终：居鲁士二世攻取萨第斯，俘克罗伊斯。')
    d.set_polity(LYD, founder_en='Gyges', founder_zh='巨吉斯', source=W)
    d.set_phase(d.phases(LYD)[0]['phase_id'], name_en='Mermnad Rise and Imperial Apex', name_zh='美尔姆纳德王朝之兴起与鼎盛',
                source=W, reason='first phase after the start moved to Gyges (S64 D5)')

# ---- D6 Bono ----------------------------------------------------------------------------------------------------------
BON = 'P00505'
BONO_TAIL_EN = ('Conquered by the Asante under Opoku Ware I (1722–1723); the royal line was re-established at Techiman under '
                'Asante rule (c. 1740).')
BONO_TAIL_ZH = '1722—1723年为阿散蒂奥波库·瓦雷一世所灭；王系后于阿散蒂治下在泰基曼重建（约1740年）。'
if BONO == 1450:
    d.set_span(BON, 1, start=1450, start_precision='circa', certainty='disputed', source=W, drop_phases=True,
               note_en='First Akan state, centred on Bono Manso. Counted from c. 1450, the earliest rulers with a narrative tradition '
                       '(Ameyaw and Obunumankoma led its expansion in the latter half of the 15th century); the king lists before '
                       'them (Meyerowitz, from 1295) are unreliable (I4 v1.16, clause 2). Traditional (nominal) start: 11th century '
                       '(Nana Asaman led the Bono from Amowi to Yefri and Bono Manso; the town was settled c. 1000 and had become a '
                       'commercial and ritual centre by the 14th–15th centuries). ' + BONO_TAIL_EN,
               note_zh='首个阿坎国家，以博诺曼索为中心。自约1450年起算，即有叙事传统之最早君主（阿梅亚与奥布努曼科马于15世纪下半叶领导扩张）；'
                       '其前王表（迈耶罗维茨，自1295年）不可靠（I4 v1.16第2款）。传统（名义）起始：11世纪（纳纳·阿萨曼率博诺人自阿莫维迁至耶弗里'
                       '与博诺曼索；该城约1000年有人定居，至14—15世纪成为商业与宗教中心）。' + BONO_TAIL_ZH)
    d.set_polity(BON, founder_en='Obunumankoma', founder_zh='奥布努曼科马', source=W)
    d.set_phase(d.phases(BON)[0]['phase_id'], name_en='Expansion and Commercial Apex of Bonoman', name_zh='博诺曼之扩张与商业鼎盛',
                source=W, reason='first phase after the start moved to c. 1450 (S64 D6)')
elif BONO == 1300:
    d.set_span(BON, 1, start=1300, start_precision='century', certainty='disputed', source=W,
               note_en='First Akan state, centred on Bono Manso. Counted from the 14th century, when archaeology shows Bono Manso as a '
                       'commercial and ritual centre (I4 v1.16, clause 1: other evidence); the king lists (Meyerowitz, from 1295) are '
                       'unreliable. Traditional (nominal) start: 11th century (Nana Asaman; the town was settled c. 1000). ' + BONO_TAIL_EN,
               note_zh='首个阿坎国家，以博诺曼索为中心。自14世纪起算，其时考古显示博诺曼索已为商业与宗教中心（I4 v1.16第1款：其他证据）；'
                       '王表（迈耶罗维茨，自1295年）不可靠。传统（名义）起始：11世纪（纳纳·阿萨曼；该城约1000年有人定居）。' + BONO_TAIL_ZH)

# ---- D7 Bunyoro -------------------------------------------------------------------------------------------------------
BUN = 'P00799'
if BUNYORO == 'century':
    d.set_span(BUN, 1, start=1500, start_precision='century', source=W)
elif BUNYORO == 1710:
    d.set_span(BUN, 1, start=1710, start_precision='circa', certainty='disputed', source=W, drop_phases=True,
               note_en='Kingdom of the Babiito dynasty, counted from Olimi III (c. 1710), the first omukama with dated events '
                       '(I4 v1.16, clause 2). Traditional (nominal) start: 16th century (Rukidi Mpuuga; the kings before Olimi III '
                       'are known from the genealogy). Conquered in the British campaigns from 1894 (Kabalega fought on until 1899). '
                       'Nominally continued until 1967: the omukama reigned within the Uganda Protectorate and Uganda until the '
                       'kingdoms were abolished (restored as a cultural institution, 1993)',
               note_zh='比托王朝之王国，自奥利米三世（约1710年）起算，即首位有纪年事迹之奥穆卡马（I4 v1.16第2款）。传统（名义）起始：16世纪'
                       '（鲁基迪·姆普加；奥利米三世以前诸王见于世系）。1894年起英国征讨而亡（卡巴雷加抗战至1899年）。名义上延续至1967年：'
                       '奥穆卡马于乌干达保护国及乌干达境内在位，至诸王国被废（1993年复为文化机构）')
    d.set_polity(BUN, founder_en='Olimi III', founder_zh='奥利米三世', source=W)

# ---- D8 Buganda -------------------------------------------------------------------------------------------------------
BUG = 'P00627'
if BUGANDA == 'add':
    for name, zh, a, b, ne, nz in (
            ('Kato Kintu', '卡托·金图', 1310, 1334,
             'First kabaka in Buganda tradition; took the name of Kintu, the first man of Ganda myth', '布干达传说之首任卡巴卡；取干达神话中第一人金图之名'),
            ('Chwa I', '乔瓦一世', 1334, 1374, 'Second kabaka in Buganda tradition', '布干达传说之第二任卡巴卡')):
        d.add_ruler(BUG, role='monarch', title_id='title.kabaka', name_en=name, name_zh=zh, start=a, end=b, source=W,
                    start_precision='circa', end_precision='circa', certainty='disputed', note_en=ne, note_zh=nz,
                    reason='traditional start kept under I4 v1.16 clause 1, so the founder and his son are entered (S64 D8)')

# ---- D9 Mutapa --------------------------------------------------------------------------------------------------------
MUT = 'P00711'
MUT_HEAD_EN = ('Founded by Nyatsimba Mutota (c. 1430). Portuguese vassal 1629–c. 1663 (Mavura installed with Portuguese help; the treaty '
               'concessions were never carried out, so nominal, I1) and again from 1694. Fragmented in the civil war of 1759–1760; the '
               'dynasty survived in Chidima (no rulers known 1759–1803).')
MUT_HEAD_ZH = ('尼亚茨姆巴·穆托塔所建（约1430年）。1629—约1663年为葡萄牙附庸（马武拉借葡人之助即位；条约让与从未施行，属名义，I1），1694年后复然。'
               '1759—1760年内战中分裂；王朝存于奇迪马（1759—1803年王名不详）。')
dzuda = next(r['ruler_id'] for r in d.rulers(MUT) if r['name_en'] == 'Dzuda')
chioko = next(r['ruler_id'] for r in d.rulers(MUT) if r['name_en'] == 'Chioko Dambamupute')
if MUTAPA == 1884:
    d.set_ruler(dzuda, end=1884, source=W, reason='last mwenemutapa before the Portuguese conquest of Chidima (enwiki infobox)')
    d.delete_ruler(chioko, source=W, reason='led the resistance after the conquest of 1884 (named in the span note, as Kabalega for Bunyoro)')
    d.set_span(MUT, 1, end=1884, end_precision='', certainty='', source=W,
               note_en=MUT_HEAD_EN + ' Ends 1884: the Portuguese conquered Chidima (enwiki infobox; last mwenemutapa Dzuda). Resistance '
                       'under Chioko Dambamupute continued until his death in 1902 (some sources: 1917), like Kabalega\'s after the fall '
                       'of Bunyoro (C4).',
               note_zh=MUT_HEAD_ZH + '1884年终：葡萄牙征服奇迪马（英文维基信息框；末代姆韦内穆塔帕祖达）。奇奥科·丹巴穆普特率众抵抗至其1902年去世'
                       '（一说1917年），如布尼奥罗亡后卡巴雷加之抗战（C4）。')
elif MUTAPA == 1902:
    d.set_ruler(dzuda, end=1884, source=W, reason='enwiki infobox: Dzuda to 1884')
    d.set_ruler(chioko, end=1902, source=W, reason='enwiki infobox: Chioko 1890s–1902')
    d.set_span(MUT, 1, end=1902, end_precision='', certainty='disputed', source=W,
               note_en=MUT_HEAD_EN + ' The Portuguese conquered Chidima in 1884; ends 1902 with the death of Chioko Dambamupute, whose '
                       'coalition fought on (enwiki infobox; some sources: 1917).',
               note_zh=MUT_HEAD_ZH + '1884年葡萄牙征服奇迪马；1902年奇奥科·丹巴穆普特去世而终，其联盟此前仍在抵抗（英文维基信息框；一说1917年）。')

# ---- D10 disputed items: Zamfara, Kuba, Luba (Ife: no change, Stage 7) --------------------------------------------------
ZAM = 'P00613'
s = d.spans(ZAM)[0]
old = 'Whether Anka was independent of Sokoto after c. 1805 (I5) is unresolved'
if old in s['note_en']:
    d.set_span(ZAM, 1, source=W,
               note_en=s['note_en'].replace(old, 'Kept to 1903 under the Rus model (S30): whether or not Anka owed tribute to Sokoto after '
                                                 'c. 1805, the sarkin Zamfara kept his own house and administration (C4)'),
               note_zh=s['note_zh'].replace('约1805年后安卡是否独立于索科托（I5）尚未定',
                                            '依罗斯模式（S30）保留至1903年：约1805年后安卡无论是否向索科托纳贡，扎姆法拉王仍保有本家族与行政（C4）'))
KUB = 'P00825'
append_note(KUB, 'The exact date of Congo Free State control is not settled; c. 1900 is kept (C4), and the line of nyim continued under '
                 'colonial rule (Kwete Peshanga Kena, 1902–1916).',
            '刚果自由邦确立控制之确切年代未定；保留约1900年（C4），尼姆世系于殖民统治下延续（奎特·佩尚加·凯纳，1902—1916年）。')
d.set_span(KUB, 1, certainty='disputed', source=W)
LUB = 'P00811'
append_note(LUB, 'The founding by Kongolo and Kalala Ilunga is treated as myth by Reefe and as history by Congolese historians '
                 '(kept under I4 v1.16, clause 1; disputed).',
            '孔戈洛与卡拉拉·伊伦加建国之说，里夫视为神话，刚果史家视为史实（依I4 v1.16第1款保留；有争议）。')
d.set_span(LUB, 1, certainty='disputed', source=W)
MAN = 'P01391'
append_note(MAN, 'Traditional (nominal) start: 33 CE (Pakhangba, first king of the Cheitharol Kumbaba); the chronicle is regular '
                 'from Kyamba (1467–1508).',
            '传统（名义）起始：33年（《王室编年史》首王帕坎巴）；该编年史自基扬巴（1467—1508年）起记载有序。')

# ---- D1–D4 apply ------------------------------------------------------------------------------------------------------
result = {}
if RULE != 'none':
    for pid, (F, en, zh) in LIST.items():
        result[pid] = evidence(pid, F, en, zh)
    if ASIA == 'apply':
        for pid, (F, en, zh) in ASIA_A.items():
            result[pid] = evidence(pid, F, en, zh)
    if SWEEP == 'clear':
        for pid, (F, en, zh) in SWEEP_LIST.items():
            result[pid] = evidence(pid, F, en, zh)

d.save()
from collections import Counter
print('S64 done; tiers:', dict(Counter(p['evidence_tier'] for p in d.t['polities'])), 'rulers:', len(d.t['rulers']),
      'phases:', len(d.t['phases']))
for pid, t in result.items():
    print(f'  {pid} {d.label(pid)}: {t}  (half-year {half_year(pid):.0f})')
