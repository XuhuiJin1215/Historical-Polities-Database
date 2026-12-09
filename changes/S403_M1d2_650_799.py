"""S403 — Stage M1d-2: re-grade of the phases with their mid-year from 650 up to, not including, 800 (ladder era E04,
second session) under rubric v4.1.

Scope (roadmap Stage M1, M1d; S401 D0-D4 a). 229 phases have their mid-year from 650 to 799: two are already on 4.1
(Monte Albán 500-800 from S400, Late Moche 600-800 from S402) and one is anchor 2 (Tang 705-755), read as a rung but not
touched (S401 D3 a); 226 rows are rewritten. First set, all six dimensions read: 94 phases (S401 list), nine of them
ladder rungs (Umayyads 692-724, Srivijaya, Tibet 755-797, Francia 751-800 and 613-687, Silla 668-780, Nara Japan,
Mutal, Mercia under Offa). The other 132 follow by rule. Every touched row records rubric 4.1 and a note naming the
session, the Governance tests and the G8.3 result, each changed or re-worded cell with its decision and reason, and the
source keys (Xuhui's standing instruction, S379).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S403-M1d2-650-799.md):
  D1  Military, the A test: A kept for Tang 649-690, the Sufyanids, the Abbasids (2), Tibet (650-699, 755-797), the
      Rashidun under Uthman, Francia 751-800 (D7) and the Rashtrakutas 780-814; S kept for the Umayyads 692-724;
      A->B for first among neighbours, one victory or one of several rivals (Kaan, Silla (2), the Second Turks, the
      Uyghurs, Türgesh, Khazars, Byzantium (2), Makuria, Kusaila, the Kahina, the Pippinids, Mercia, Northumbria,
      Aquitaine, the Picts (2), the Rashtrakutas 753-780); B->C for one victory or a defence (Maya cities, Valabhi,
      the Later Guptas, the Karkotas (2), Yasovarman, the Shailodbhavas, Makuria 747-835); Copán D->C.
  D2  Economy: A kept for Tang 649-690, Wu Zhou, the Umayyads (4), the Abbasids 750-786, Srivijaya; S kept for Harun;
      Tang 763-835 B->A (G1 at every grade: the salt revenue and Yangzhou); Samarkand A->B (one city); B->C where no
      fact is above the ordinary (Maya cities, Chach (2), Makuria (2), the Indian kingdoms, Northumbria, the Second
      Turks and Uyghurs); the Welsh kingdoms and the Picts D->C (G5); Mercia A->C (the ladder: a received coinage).
  D3  Culture: A kept for Tang (2), Wu Zhou, the Umayyads 692-724, the Rashidun under Uthman, the Abbasids (2),
      Mataram and Northumbria 685-758; A->B for one monument group, court or scholar, or a regional centre (Maya (5),
      Silla, Japan, Tibet, Bilge, the Indian kingdoms (6), Hisham, the Visigoths, Dál Riata, Northumbria 655-685,
      Francia 751-800, Srivijaya); B->C for stock lines, received forms, hosted institutions and laws counted under
      Governance (G3.1).
  D4  Technology: no A in these years; A->B for Byzantium 610-695 (Greek fire, one invention), Silla 668-780 and the
      Abbasids (2: paper received, the Baghdad mill after 786 or the observatories after 809); Coba A->C (the whole
      toolkit weighed); B->C for monuments counted under Culture, military works and received or inherited techniques.
  D5  Governance, first set: every line in the five-test form, grade by G8.3.
  D6  Social welfare: Nara Japan C->D (G9.2: the smallpox of 735-737, a quarter to a third of the people; b: C);
      Harun A->B (one foundation); the Kahina D->C.
  D7  Francia 751-800 (an open rung): Economy B (the denier and the pound of 240 pence, the B row's monetary
      innovation) and Military A (with the Abbasids and Tibet) kept, one grade above the ladder each | b: the ladder.
  D8  Mutal (G4.6, S401 D4 a): the phase of 682-869 split at 810 (building stopped, Stela 24, the drought of about
      810, no monument until 869) | b: no split.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (132 phases): Governance on the five tests where not C, C lines marked; Social welfare D on
      repression or a small death toll -> C; rows record rubric 4.1.
  D11 Versions and what waits (documents only): the rung cells that differ from the ladder are listed for the close.
Run from the repo root:  python changes/S403_M1d2_650_799.py   then  python scripts/validate.py
"""

import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S403'
PART = 'M1d-2'
RUBRIC = '4.1'
TODAY = '2026-12-03'
DRY = '--dry' in sys.argv
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
DN = {'econ': ('Econ', '经济'), 'mil': ('Mil', '军事'), 'cult': ('Cult', '文化'), 'tech': ('Tech', '科技'),
      'gov': ('Gov', '治理'), 'soc': ('Soc', '民生')}
ZT = {'O': '秩', 'A': '行', 'L': '法', 'S': '更', 'I': '整'}
TESTS = re.compile(r'Order|Administration|Succession|Integration|Law:|[Tt]ests|no test|in name only')

# ---------------------------------------------------------------- reasons
RS = {
 'cmp': ('A test met; the line names the comparison (G7).', 'A的检验通过；理由写明比较对象（G7）。'),
 'stest': ('the S test met: reach across civilisations or continents and a lasting effect; the line names the reach (G1).',
           'S的检验通过：影响跨越文明或大洲且持久；理由写明其范围（G1）。'),
 'sdown': ('the S test not met: the gains did not last and the eastern wars ended in payments; A by the A test (G1).',
           'S的检验未通过：所得未能持久，东方战事以纳款告终；依A的检验为A（G1）。'),
 'origin': ('origin credit counts the later influence of what was created in the phase (G3); Islam formed a cross-civilisational sphere: the S test met.',
            '起源归属计其后世影响（G3）；伊斯兰教形成跨文明文化圈：S的检验通过。'),
 'reg': ('regional yardstick re-worded to the world frame (G1).', '区域标尺改写为世界参照（G1）。'),
 'peer': ('first among its neighbours or one of several rivals, not level with the leaders of its years (A test, 2).',
          '称雄邻近或与数强并立，未及当世领先者（A的检验第2项）。'),
 'one': ('rests on one city, route, scholar, court, monument group or work: breadth not met (A test, 3).',
         '仅凭一城、一路、一位学者、一廷、一组建筑或一项工程：广度未达（A的检验第3项）。'),
 'most': ('graded as it stood for most of its years; the height came briefly or at the end (G4.1).',
          '按多数年份之状况评定；高峰短暂或在末期（G4.1）。'),
 'g42': ('an achievement is credited to the phase in which it was made, not to a later or earlier one (G4.2).',
         '成就计入其完成之阶段，不计入前后阶段（G4.2）。'),
 'g3': ('an institution it hosted or a predecessor\'s work is not credited to it (G3).', '所寄托之机构或前朝之成就不计入（G3）。'),
 'lab': ("label or stock line replaced by the phase's own fact (G10).", '以本阶段事实替换标签或套语（G10）。'),
 'g31': ('one fact, one dimension: a building, military arm, conquest, coinage or institution is credited where it belongs (G3.1).',
         '一事一维：建筑、兵种、征服、铸币或制度各归其所属维度（G3.1）。'),
 'adopt': ('a technique received from elsewhere or inherited and in ordinary use is C (G3.1, §4.4).',
           '得自他处或承自前朝而属通行之技术为C（G3.1、§4.4）。'),
 'row': ('read against the row as written; no fact carries the higher grade.', '依该档原文判读；无事实支持较高等级。'),
 'rowup': ('read against the row as written: the facts meet the higher row.', '依该档原文判读：事实合乎较高之档。'),
 'g1all': ("re-read against the world of the phase's years, not against its own better years (G1, at every grade).",
           '以本阶段年代之世界为参照重读，不以本朝盛时为参照（G1，各等级皆然）。'),
 'lead': ("a region out of contact: B goes to the region's leader, the others are read on their own facts (G1).",
          '互不相通之区域：B归该区域之首，余者依自身事实（G1）。'),
 'world': ('the whole toolkit is weighed in one world frame: no iron, wheeled transport or working script (G1, regions out of contact).',
           '在同一世界参照下衡量整体技术：无铁器、轮式运输与成熟文字（G1，互不相通区域）。'),
 'def': ('without evidence pointing up or down the grade is C (G5); no fact carries D.', '无证据指向高低者为C（G5）；无事实支持D。'),
 'liv': ('B needs a livelihood fact of most of the phase (G9.3); none above the ordinary.', '评B须有贯穿多数年份之生计事实（G9.3）；未见高于一般者。'),
 'livd': ('D needs chronic famine, deaths of about a tenth or bondage of a large part of the people (G9, G9.1, G9.2); not shown.',
          '评D须长期饥荒、约十分之一人口死亡或大部分人口处于人身依附（G9、G9.1、G9.2）；未见。'),
 'rep': ('repression is not graded as such; D needs famine, deaths of about a tenth or bondage of a large part (G9).',
         '镇压本身不计入民生；评D须饥荒、约十分之一人口死亡或大部分人口依附（G9）。'),
 'plague': ('deaths of about a tenth or more of the people inside its territory in the phase are D (G9.2).',
            '本阶段境内死亡约十分之一以上人口者为D（G9.2）。'),
 'split': ('new phase or phase re-cut by the G4.6 split of Moche at 600 (D7 a).', 'G4.6于600年拆分莫切所生之新阶段或改界之阶段（D7 a）。'),
 'tests': ('read on the five tests (G8.3).', '依五项检验判读（G8.3）。'),
}

RUNGS = set()                           # no E04 rung falls in this half
ANCHORS = set()
NAMEONLY = set()

TK = ': the ordinary toolkit of its age.'
TKZ = '，为当世通行技术。'
NOEV = ('Limited evidence; nothing places it above or below the ordinary.', '证据有限；无从判其高于或低于一般。')
NOEVT = ('Limited evidence; the ordinary toolkit of its age.', '证据有限；当世通行技术。')
ORD = ('Ordinary for the period.', '同期一般水平。')
NOADV = ('The ordinary toolkit of its age; no advance recorded.', '当世通行技术；未见创新记录。')
HELD = ('Held its own; no campaign of note recorded.', '守土而已；未见重大战事记载。')
AGR = ('An ordinary agrarian economy with local exchange.', '一般农业经济，有地方交换。')
STEPT = ('Horse, bow and felt tent' + TK, '马、弓与毡帐' + TKZ)
CULC = ('Churches or temples and letters in the common forms of its age; no work of note.', '教堂或神庙与文字循当世通行之式；无著名作品。')
SUIT = ('Chinese crafts, iron and walled cities' + TK, '中原工艺、铁器与城郭' + TKZ)
RULES = {
 ('cult', 'Ordinary output in the regional tradition.'): CULC,
 ('cult', 'Limited evidence; ordinary for its region and time.'): NOEV,
 ('cult', 'Ordinary for its region and time.'): ('Letters, churches or graves in the common forms of its age; no work of note.', '文字、教堂或墓葬循当世通行之式；无著名作品。'),
 ('mil', 'Ordinary for its region and time.'): HELD,
 ('mil', 'Ordinary for the region and period.'): HELD,
 ('econ', 'Ordinary for its region and time.'): AGR,
 ('econ', 'Ordinary for the region and time.'): AGR,
 ('econ', 'Limited evidence; ordinary for its region and time.'): NOEV,
 ('tech', 'The standard technology of steppe peoples in its time.'): STEPT,
 ('tech', 'Mounted archery and felt-tent pastoralism of the steppe.'): STEPT,
 ('tech', 'The standard technology of Sui China.'): SUIT,
 ('tech', 'Standard brick and stone temple building of the region.'): ('Brick and stone temple building' + TK, '砖石神庙营建' + TKZ),
 ('tech', 'Brick temple architecture standard in the region.'): ('Brick temple building' + TK, '砖构神庙' + TKZ),
 ('tech', 'Wet-rice farming, iron and brick building: the ordinary technology of mainland Southeast Asia.'): ('Wet-rice farming, iron and brick building' + TK, '水稻农耕、铁器与砖构' + TKZ),
 ('tech', 'Wet-rice farming, iron and boats: the ordinary technology of island Southeast Asia.'): ('Wet-rice farming, iron and boats' + TK, '水稻农耕、铁器与舟船' + TKZ),
 ('tech', 'Standard arms, forts and stepwells of western India.'): ('Arms, forts and stepwells' + TK, '兵器、城堡与阶梯井' + TKZ),
 ('soc', 'Ordinary for the late antique Near East.'): ORD,
 ('soc', 'Limited evidence; ordinary for steppe peoples.'): NOEV,
 ('soc', 'Limited evidence; ordinary for its region and time.'): NOEV,
 ('soc', 'Ordinary for its region and time.'): ORD,
 ('cult', 'Limited evidence; ordinary for steppe peoples.'): NOEV,
 ('econ', 'Limited evidence; agrarian kingdom with trade to China and Southeast Asia.'): ('Limited evidence; an agrarian kingdom trading with China and the lands to its east.', '证据有限；农业王国，与中国及其东方诸地通商。'),
 ('econ', 'Steppe herding; trade with Sui under tribute.'): ('Herding, with trade with Sui under tribute: an ordinary pastoral economy.', '畜牧，并以朝贡与隋通商：一般游牧经济。'),
 ('econ', 'Steppe herding with Sui gifts and border trade.'): ('Herding with Sui gifts and border trade: an ordinary pastoral economy.', '畜牧，兼得隋之赐予与边市：一般游牧经济。'),
 ('econ', 'Limited evidence; herding of the eastern steppe.'): ('Limited evidence; herding on the grasslands north of the Tianshan.', '证据有限；天山以北草原之畜牧。'),
}

YARD = re.compile(r'^(Ordinary|ordinary|The usual technology|The standard technology|standard technology|the standard technology|Standard technology)\b[^;:]*$')
WIDE = re.compile(r'for its region|of its region|in its region|region and time|time and region|for the region|region and period|standard (in|for) |\bfor (Egypt|China|India|Europe|Africa)\b|Near East|technology of the region|for Greek (states|cities)|regional tradition|steppe people|Hellenistic Pontus|Pontic Greeks|Southeast Asia|Sixteen Kingdoms|steppe peoples|north-west China|Indianised ports|of the coast|regional powers|Longxi region'
                  r"|East Asia's centre|Successor kingdoms|regional importance|Latin West|Latin Europe|Islamic world|Byzantine sphere|steppe|Maghrib|Deccan|Mesoamerica|Andean"
                  r'|of the (Indianised|Malay|Tang|Song) (world|sphere|states)|Sui China|of the region|western India', re.I)
MISS = []


def reword(dim, en):
    """D8: a C line that is only a regional yardstick becomes the world-frame default line."""
    if (dim, en) in RULES:
        return RULES[(dim, en)]
    if not WIDE.search(en):
        return None
    body = en[len('Limited evidence; '):] if en.startswith('Limited evidence; ') else en
    if not YARD.match(body):
        MISS.append((dim, en)); return None
    if en.startswith('Limited evidence; '):
        return NOEVT if dim == 'tech' else NOEV
    return NOADV if dim == 'tech' else ORD



GOVC = {
 'Ordinary for its time.': ('All five tests ordinary: no strength or failure is recorded.', '五项皆属一般：未见突出之处或失败之记载。'),
 'Limited evidence; ordinary for the region and time.': ('Limited evidence; no test can be read (G5): known from its neighbours\' records and coins.', '证据有限；五项无从判读（G5）：仅见于邻国记载与钱币。'),
 'Limited evidence; ordinary for its region.': ("Limited evidence; no test can be read (G5): known only from its neighbours' records.", '证据有限；五项无从判读（G5）：仅见于邻国记载。'),
}

FIRST = {}
def P(sid, tests, gov_en, gov_zh, cells=None, srcs=()):
    assert sid not in FIRST, sid
    FIRST[sid] = (tests, gov_en, gov_zh, cells or {}, srcs)
REST = {}
def Q(sid, tests, gov_en, gov_zh, cells=None):
    assert sid not in REST, sid
    REST[sid] = (tests, gov_en, gov_zh, cells or {}, ())
AUTO = ('', '', '')
MAYC = ('Stelae and glyphic texts in the common Classic Maya forms; no work of its own beyond them.', '石碑与象形铭文循古典玛雅通行之式；别无自身之作。')
MAYT = ('Corbel-vault masonry and the Long Count, shared by all Maya cities; no metal tools or draught animals.', '叠涩拱石构与长纪历为玛雅诸城所共有；无金属工具与役畜。')
SAYL = ('Flood irrigation and dams as elsewhere in South Arabia; no work of its own recorded in these years.', '洪水灌溉与堤坝同于南阿拉伯各地；此期未见自身之工程。')
SAYC = ('Temples and inscriptions in the common South Arabian forms; no work of its own is named.', '神庙与铭文循南阿拉伯通行之式；未见自身之作。')
SASTC = ('Qanats and the Khuzestan weirs were older works and heavy cavalry is Military; no technique of the phase recorded.', '坎儿井与胡齐斯坦堰坝皆前代所成，重骑兵属军事；本期未见新技术。')
SASTZ = SASTC[1]
MAYA = {'cult': ('C', *MAYC, 'D3', 'lab'), 'tech': ('C', *MAYT, 'D4', 'lab')}


# ---------------------------------------------------------------- S403 additions
RS.update({
 'split': ('phase re-cut or new phase from the G4.6 split of Mutal at 810 (D8 a).', 'G4.6于810年拆分穆塔尔所生之新阶段或改界之阶段（D8 a）。'),
 'ladE': ("re-read against the ladder's E04 rung: below the era's leaders in this dimension (G1, rubric §6).", '对照E04阶梯重读：此维度不及当世领先者（G1、§6）。'),
 'rungup': ('an open rung moved one grade above the ladder, with the reason in the line (S393 D8; D7 a).', '开放阶梯可调一级，理由见本行（S393 D8；D7 a）。'),
 'law': ('a law code is Governance (Law); it counts in Culture only where taken up beyond the polity (G3.1).', '法典计入治理（法令）；唯为他邦所采用者方计入文化（G3.1）。'),
 'vass': ('vassal courts lie outside its own territory and do not count in the tests (G8.1).', '属邦之廷不在自有领土之内，不计入各项检验（G8.1）。'),
})
SOURCES = [
 ('farris_smallpox_735', 'W. W. Farris, Population, Disease, and Land in Early Japan, 645-900 (Harvard, 1985), pp. 51-59; with enwiki "735-737 Japanese smallpox epidemic" (read through search extracts, S403)',
  'https://en.wikipedia.org/wiki/735%E2%80%93737_Japanese_smallpox_epidemic',
  'The epidemic reached Dazaifu about August 735 and Nara by 737; from fiscal reports Farris estimates adult mortality of 25-35 per cent; a tax exemption was extended to all Japan by August 737. Source for S403 D6 (Nara Japan, Social welfare D by G9.2).'),
 ('tikal_810', 'enwiki "Tikal" and "Classic Maya collapse"; National Geographic, "The Maya collapse"; Penn Museum, Expedition, "Time beyond kings" (read through search extracts, S403)',
  'https://en.wikipedia.org/wiki/Tikal',
  "Tikal's population grew from about 700 to 830 and then fell sharply; building stopped about 810, leaving a temple unfinished and stelae uncarved; a severe drought of about ten years fell around 810; no dated monument followed Stela 24 (810) until Stela 11 (869), the last. Source for S403 D8 (the split of Mutal at 810)."),
 ('carolingian_denier', 'Encyclopaedia Britannica, "Charlemagne and the Carolingian coinages"; enwiki "Carolingian monetary system" and "French denier" (read through search extracts, S403)',
  'https://www.britannica.com/money/coin/Charlemagne-and-the-Carolingian-coinages',
  "Pippin III replaced gold by silver about 755 with the denier, the basis of all medieval coinage; Charlemagne's reform of about 793/794 set the pound of 240 pence (12 pence to the shilling, 20 shillings to the pound), adopted by Offa of Mercia and in use in England until 1971. Source for S403 D2, D7 (Francia 751-800 Economy B; Mercia Economy C)."),
 ('tang_salt_revenue', 'enwiki "Liu Yan (Tang dynasty)", "Salt Commission" and "Two-tax system"; Encyclopedia.com, "Tang dynasty: double tax system" (read through search extracts, S403)',
  'https://en.wikipedia.org/wiki/Liu_Yan_(Tang_dynasty)',
  'The Salt and Iron Commission (758) and Liu Yan\'s monopoly provided more than half of the cash revenue by 780; the two-tax system of Yang Yan (780) taxed land and households twice a year and lasted to the sixteenth century. Source for S403 D2 (Tang 763-835 Economy A).'),
 ('rashtrakuta_north_800', 'enwiki "Dhruva Dharavarsha", "Govinda III" and "Tripartite Struggle" (read through search extracts, S403)',
  'https://en.wikipedia.org/wiki/Tripartite_Struggle',
  'Dhruva beat the Pratihara Vatsaraja and the Pala Dharmapala in the Ganges-Yamuna doab (c. 786) and campaigned to Kanchi (785); Govinda III beat Nagabhata II, occupied Kannauj and was acknowledged by Chakrayudha and Dharmapala (c. 800), his elephants said to have drunk from Himalayan streams. Source for S403 D1 (the Rashtrakutas 780-814 Military A).'),
]
RUNGS = {'P00286-02', 'P00290-01', 'P00265-07', 'P00225-08', 'P00225-06', 'P00139-03', 'P00303-01', 'P00151-05', 'P00237-06'}
ANCHORS = {'P00266-05'}
RULES.update({
 ('soc', 'Ordinary for medieval Iran.'): ORD,
 ('soc', 'Ordinary for medieval Arabia.'): ORD,
 ('tech', 'Standard techniques of the region.'): NOADV,
 ('tech', 'Brick temple architecture and reservoirs standard for the region.'): ('Brick temples and reservoirs' + TK, '砖构神庙与水库' + TKZ),
 ('soc', 'Limited evidence; ordinary for steppe peoples.'): NOEV,
 ('cult', 'Limited evidence; ordinary for steppe peoples.'): NOEV,
})
WIDE = re.compile(WIDE.pattern + r'|medieval (Iran|Arabia)|Tang sphere', re.I)
GOVC['Limited evidence; ordinary for its region and time.'] = ("Limited evidence; no test can be read (G5): known from Frankish annals only.", '证据有限；五项无从判读（G5）：仅见于法兰克编年史。')
RULES.update({
 ('econ', 'Tribute and steppe trade.'): ('Tribute from subject peoples and trade across the grasslands: an ordinary pastoral economy.', '向属部索贡，兼营草原贸易：一般游牧经济。'),
 ('tech', 'Steppe herding and hunting with some millet farming.'): ('Herding and hunting with some millet farming' + TK, '畜牧狩猎兼种少量粟' + TKZ),
 ('econ', 'Irrigated oasis trade with the steppe.'): ('Irrigated oasis farming and trade with the herders of the north.', '绿洲灌溉农耕，与北方牧人通商。'),
})

# ================================================================ FIRST SET (94 phases; anchor 2 left, S401 D3 a)
MAYG = ('Limited evidence; no test can be read (G5): its court is known only from royal inscriptions.', '证据有限；五项无从判读（G5）：本廷仅见于王室铭文。')
MAYS = ('C', 'Limited evidence; nothing is recorded of livelihoods beyond the farming of the lowlands.', '证据有限；低地农耕之外，生计无记载。', 'D9', 'lab')
MT = ('C', *MAYT, 'D4', 'lab'); MC = ('C', *MAYC, 'D3', 'lab')
def M(sid, cells=None, tests='0 0 0 0 0', g=MAYG):
    c = {'tech': MT}; c.update(cells or {})
    P(sid, tests, g[0], g[1], c)
# ---- Mesoamerica (a region out of contact: Kaan leads to 695, Mutal after)
P('P00151-05', '0 0 0 0 0',
  'Tests ordinary on balance: Waka, Yaxha and Naranjo were beaten rivals or vassals outside its territory (G8.1); no test reads strong.',
  '五项大体一般：瓦卡、亚克夏与纳兰霍为败敌或属邦，不在自有领土内（G8.1）；无一项为强。', {
  'econ': ('C', 'Reservoirs and raised fields fed a city of perhaps 60,000, on stone tools without metal or draught animals.', '水库与台田养活约六万人之城，然仅有石器，无金属与役畜。', 'D2', 'ladE'),
  'mil': ('B', 'Beat Calakmul (695) and took Waka (743) and Yaxha (744): first of the Maya lowlands, a region out of contact.', '败卡拉克穆尔（695年），取瓦卡（743年）与亚克夏（744年）：玛雅低地之首，区域互不相通。', 'D9', 'lead'),
  'cult': ('B', 'Temples I-VI and the twin-pyramid groups: the largest Maya building of its century, no reach beyond the lowlands.', '一至六号神庙与双金字塔建筑群：本世纪玛雅最大之营建，影响未出低地。', 'D9', 'lead'),
  'tech': MT, 'soc': MAYS}, srcs=('tikal_810',))
P('P00196-06', '0 0 0 0 0',
  'Tests ordinary on balance: Dos Pilas, Naranjo and Waka were vassal courts outside its territory (G8.1); no test of its own court can be read.',
  '五项大体一般：多斯皮拉斯、纳兰霍与瓦卡为属邦之廷，不在自有领土之内（G8.1）；本廷五项无从判读。', {
  'econ': ('B', 'Tribute from vassal courts from Dos Pilas to Naranjo until 695: the richest Maya kingdom, in a region that held no world leader.', '至695年，多斯皮拉斯至纳兰霍诸属邦纳贡：玛雅最富之国，所在区域无世界领先者。', 'D9', 'lead'),
  'mil': ('B', 'Took Tikal (657) and ruled through vassals until Tikal beat it (695): first of the Maya lowlands, a region out of contact.', '破蒂卡尔（657年），以属邦称霸，至695年败于蒂卡尔：玛雅低地之首，区域互不相通。', 'D1', 'lead'),
  'cult': ('B', "Calakmul's great pyramids and the codex-style vases of its court: first of the Maya lowlands until 695, no wider reach.", '卡拉克穆尔之大金字塔与宫廷抄本风格陶瓶：695年前玛雅低地之首，影响未及更远。', 'D9', 'lead'),
  'tech': MT, 'soc': MAYS})
M('P02433-03', {'soc': MAYS})
M('P02434-03', {'mil': ('B', "K'ak' Tiliw Chan Chaak took Ucanal, Yaxha and other neighbours (693-712): hegemony among its neighbours.", '卡克·提利乌·昌·查克攻取乌卡纳尔、亚克夏等邻邦（693—712年）：称雄邻近。', 'D9', 'peer'), 'cult': MC})
M('P02435-01', {'mil': ('B', "As Kaan's ally beat Tikal (679) and killed its king: hegemony among its neighbours on the Pasión.", '为卡安盟邦，败蒂卡尔并杀其王（679年）：称雄帕西翁河邻近。', 'D9', 'peer'), 'cult': MC})
M('P02435-02', {'mil': ('B', 'Took Seibal (735) and the Pasión towns: hegemony among its neighbours until its fall (761).', '取塞巴尔（735年）与帕西翁河诸城：称雄邻近，至761年覆亡。', 'D9', 'peer'), 'cult': MC})
M('P02436-02', {
  'mil': ('B', 'Shield Jaguar III and Bird Jaguar IV took captives along the middle Usumacinta: hegemony among its neighbours.', '盾豹三世与鸟豹四世于乌苏马辛塔河中游屡获俘虏：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', 'The carved lintels of Structure 23 (Shield Jaguar and Lady Xoc): one monument group, famous, no reach beyond the Maya.', '二十三号建筑之雕刻门楣（盾豹与肖克夫人）：一组名作，影响未出玛雅。', 'D3', 'one')},
  tests='0 + 0 0 0', g=('Administration: sajal lords held its outlying towns for the king; the other tests ordinary: one strong test.', '行政：萨哈尔领主为王镇守外围城镇；余项一般：仅一项为强。'))
M('P02436-03', {'mil': ('C', 'Captured the Piedras Negras king only at the end (808); held its own before that.', '仅于末年（808年）俘彼德拉斯内格拉斯之王；此前守土而已。', 'D1', 'most'), 'cult': MC})
M('P02437-02', {'mil': ('C', 'Beat Palenque once (628); no lasting hegemony is recorded in its 126 years.', '一败帕伦克（628年）；百余年间未见持久之霸权。', 'D1', 'most'), 'cult': MC})
M('P02437-03', {'cult': ('B', 'Throne 1 and the accession stelae, whose sequence let Proskouriakoff read Maya history: one monument group.', '一号王座与即位石碑（普罗斯库里亚科夫据之解读玛雅史）：一组作品。', 'D3', 'one')})
M('P02438-02', {
  'econ': ('C', "Aqueducts fed a rich court on a narrow plain; the region's B goes to Kaan.", '渡槽供养富庶之廷，地狭平原；区域之B归卡安。', 'D2', 'lead'),
  'cult': ('B', "Pakal's tomb in the Temple of the Inscriptions and the Cross Group texts: one court's works, famous, no wider reach.", '铭文神庙中之帕卡尔墓与十字建筑群铭文：一廷之作，名著而影响未广。', 'D9', 'one'),
  'tech': ('C', 'The Otulum aqueduct and corbelled palaces, without metal tools, wheels or draught animals.', '奥图卢姆渡槽与叠涩宫殿，然无金属工具、车轮与役畜。', 'D4', 'world')})
M('P02438-03', {'cult': MC})
M('P02439-02', {
  'mil': ('B', "Captured K'an Joy Chitam II of Palenque (711) and held the Ocosingo valley: hegemony among its neighbours.", '俘帕伦克王坎·霍伊·奇塔姆二世（711年），称霸奥科辛戈河谷：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', 'The terraced acropolis and its sculptures of bound captives in the round: one city\'s works, no wider reach.', '阶梯卫城及其圆雕缚俘像：一城之作，影响未广。', 'D9', 'one')})
M('P02440-02', {'cult': ('B', "The stelae and ballcourt of Waxaklajuun Ub'aah K'awiil (18 Rabbit): one king's works, no wider reach.", '十八兔王之圆雕石碑与球场：一王之作，影响未广。', 'D3', 'one')},
  g=('Tests ordinary on balance: Quiriguá was a vassal court outside its own territory (G8.1); no test of its own court can be read.', '五项大体一般：基里瓜为属邦，不在自有领土之内（G8.1）；本廷五项无从判读。'))
M('P02440-03', {
  'mil': ('C', 'The beheading of its king by Quiriguá (738) opens the phase; afterwards it held its valley.', '738年其王为基里瓜所斩，为本阶段之始；此后守住河谷。', 'D1', 'row'),
  'cult': ('B', 'The Hieroglyphic Stairway, the longest Maya text, and Altar Q: one city\'s works, no wider reach.', '象形文字阶梯（最长之玛雅铭文）与Q号祭坛：一城之作，影响未广。', 'D3', 'one')})
M('P02441-01', {
  'econ': ('C', "Jade and obsidian passed along the Motagua: one route, and the region's B goes to its leader.", '玉石与黑曜石经莫塔瓜河转运：仅一路，区域之B归其首。', 'D2', 'lead'),
  'mil': ('C', "Its one victory, the capture of Copán's king (738), opens the phase; no later campaign is recorded.", '其唯一之胜（738年俘科潘王）为本阶段之始；此后未见战事。', 'D1', 'most'),
  'cult': ('B', 'Stela E, the tallest Maya stela, and the carved zoomorphs: one city\'s works, no wider reach.', 'E号石碑（玛雅最高之碑）与兽形雕石：一城之作，影响未广。', 'D3', 'one')})
M('P02442-02', {
  'econ': ('C', "Lakes, fields and causeway traffic fed a large city; the region's B goes to its leader.", '湖泊、农田与白道交通养活大城；区域之B归其首。', 'D2', 'lead'),
  'cult': MC,
  'tech': ('C', 'Sacbe 1 ran 100 km to Yaxuná, built without metal tools, wheels or draught animals: the whole toolkit weighed.', '一号白道长百公里通亚苏纳，然无金属工具、车轮与役畜：通盘衡量。', 'D4', 'world')},
  g=('Tests ordinary on balance: Yaxuná, joined by Sacbe 1, was a subject town; no test of the court at Coba reads strong.', '五项大体一般：以一号白道相连之亚苏纳为附属城镇；科巴本廷无一项可判为强。'))
# ---- Central Asia
P('P00288-02', '0 0 0 0 0', 'Tests ordinary on balance: kings at Kabul with Tang titles (745) who laid a tax on the Arabs; no test reads strong.', '五项大体一般：喀布尔诸王受唐封号（745年），向阿拉伯人征税；无一项可判为强。', {
  'mil': ('B', 'Fromo Kesaro beat the Arabs of Zabulistan and made them pay tribute: hegemony among its neighbours.', '弗罗莫·凯萨罗败扎布利斯坦之阿拉伯人并令其纳贡：称雄邻近。', 'D9', 'peer'),
  'cult': ('C', 'The Gardez Ganesha and Buddhist and Hindu shrines in the common Indian forms: one sculpture of note.', '加德兹象头神像及佛教、印度教神祠循印度通行之式：仅一像著名。', 'D3', 'one')})
P('P00299-05', '0 0 0 0 0', "Tests ordinary on balance: Suluk held the On Oq tribes by his person; his murder (738) ends the phase.", '五项大体一般：苏禄以个人威望统摄十姓部落；其被弑（738年）为本阶段之终。', {
  'mil': ('B', 'Beat the Umayyads on the Day of Thirst (724) and at the Defile (731), then lost at Kharistan (737): one of several rivals.', '渴日之战（724年）与山口之战（731年）败倭马亚军，后败于哈里斯坦（737年）：数强之一。', 'D1', 'peer')})
P('P01778-02', '0 0 0 0 0', 'Tests ordinary on balance: kings raised by the chiefs and people, under Tang titles; no test reads strong.', '五项大体一般：国王由贵族与民众推立，受唐封号；无一项可判为强。', {
  'econ': ('B', "Its merchants led the Sogdian trade from Byzantium to China: one city and its network, below Chang'an and Constantinople.", '其商人主导自拜占庭至中国之粟特贸易：一城及其商网，逊于长安与君士坦丁堡。', 'D2', 'one'),
  'cult': ('B', "The Afrasiab ambassadors' murals and Sogdian letters used along the trade routes: known well beyond its neighbours.", '阿夫拉西阿卜使节壁画与沿商路通行之粟特文书信：声闻远逾邻境。', 'D9', 'lab')})
P('P01779-01', '0 0 0 0 0', 'Tests ordinary on balance: kings beside a court of landowning dehqans; no test reads strong.', '五项大体一般：国王与地主贵族（德赫干）共治；无一项可判为强。', {
  'econ': ('B', 'The Bukhar Khuda silver drachms, struck on Sasanian models and copied for centuries, and the caravan trade.', '布哈拉胡达银币仿萨珊式样，沿铸数百年，兼营商队贸易。', 'D9', 'lab'),
  'mil': ('C', 'Limited evidence; under Turkic overlords, no campaign of its own recorded.', '证据有限；臣属突厥，未见自身之战事。', 'D9', 'lab')})
P('P01780-01', '0 0 0 0 0', 'Tests ordinary on balance: Turkic tudun kings under Tang titles; no test reads strong.', '五项大体一般：突厥吐屯为王，受唐封号；无一项可判为强。', {
  'econ': ('C', 'Limited evidence; the Tashkent oasis on the road to the grasslands, with its own coins; no trade figure of its own.', '证据有限；塔什干绿洲当通往草原之路，自铸钱币；无自身之贸易记载。', 'D2', 'row')})
P('P01780-02', '0 0 0 0 0', 'Tests ordinary on balance: kings invested by Tang until the last was executed (750); no test reads strong.', '五项大体一般：诸王受唐册封，至末王被杀（750年）；无一项可判为强。', {
  'econ': ('C', 'Limited evidence; the Tashkent oasis traded with Sogdia and the north; no trade figure of its own.', '证据有限；塔什干绿洲与粟特及北方通商；无自身之贸易记载。', 'D2', 'row')})
P('P01784-02', '- 0 0 0 -', 'Order and Integration weak: Turkic lords held parts of the valley and the kingdom was divided between rival kings (726).', '秩序与整合为弱：突厥诸酋据河谷之部，王国分属对立诸王（726年）。')

# ---- East Asia
P('P00139-03', '+ + 0 0 +',
  'Order: peace after 676; Administration: nine provinces, five secondary capitals and village registers; Integration: Baekje and Goguryeo men in the nine banners.',
  '秩序：676年后境内承平；行政：九州五小京与村落帐籍；整合：百济、高句丽人编入九誓幢。', {
  'econ': ('B', "Gyeongju's markets and the sea trade with Tang and Japan: a rich centre, below Chang'an.", '庆州之市与对唐、日之海上贸易：富庶之中心，逊于长安。', 'D9', 'lab'),
  'mil': ('B', 'Drove Tang from the peninsula at Maesoseong (675) and Gibeolpo (676), while Tang fought Tibet: hegemony among its neighbours.', '买肖城（675年）与伎伐浦（676年）逐唐出半岛，时唐方与吐蕃交战：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', 'Seokguram, Bulguksa and the thought of Wonhyo and Uisang: a centre of Buddhist art whose reach stayed within Korea and Japan.', '石窟庵、佛国寺与元晓、义湘之佛学：佛教艺术中心，影响限于朝鲜与日本。', 'D3', 'peer'),
  'tech': ('B', 'The Mugujeonggwang Dharani (by 751), among the oldest woodblock prints, and the Divine Bell (771): early mastery, no lasting lead.', '无垢净光陀罗尼经（751年前）为最早印本之一，及圣德大王神钟（771年）：早期掌握，无持久领先。', 'D4', 'one'),
  'soc': ('B', 'Jeongjeon fields allotted to adult commoners (722), and village registers recording land and livestock.', '丁田授予丁男（722年），村落帐籍载田地与牲畜。', 'D9', 'lab')})
P('P00139-09', '0 + 0 0 0', "Administration: Muyeol's revision of the codes (654) and Tang-style offices; the other tests ordinary: one strong test.", '行政：武烈王修订律令（654年），仿唐设官；余项一般：仅一项为强。', {
  'mil': ('B', 'With Tang armies destroyed Baekje (660) and Goguryeo (668): hegemony among its neighbours with a patron\'s help.', '借唐军灭百济（660年）与高句丽（668年）：借助宗主而称雄邻近。', 'D1', 'peer')})
P('P00160-07', '0 + 0 0 0', 'Administration: the Taika edicts and the first national register (670); Succession ordinary: the Isshi coup (645) opens the phase.', '行政：大化改新诏令与首部全国户籍（670年）；更替一般：乙巳之变（645年）为本阶段之始。', {
  'cult': ('C', 'Temples and Chinese learning received through Korea and used at court as others used them.', '寺院与汉学经朝鲜传入，朝廷沿用如常。', 'D3', 'adopt'),
  'tech': ('C', 'The Korean-style mountain forts built after Baekgang are Military; their techniques came from Baekje.', '白村江后所筑朝鲜式山城属军事；其技术得自百济。', 'D4', 'g31')})
P('P00160-08', '+ + + 0 0', 'Order: peace after the Jinshin War; Administration: the census of 690; Law: the Asuka Kiyomihara code (689).', '秩序：壬申之乱后承平；行政：690年户籍；法令：飞鸟净御原令（689年）。', {
  'cult': ('C', 'Hakuhō temples and the order for national histories (681) in received Chinese forms; the histories came after 701.', '白凤寺院与修国史之令（681年）循汉式；国史成于701年后。', 'D3', 'adopt'),
  'tech': ('C', 'Fujiwara-kyō, the first grid-planned capital, copied the Chinese plan: a received technique.', '藤原京为首座棋盘式都城，仿中国之制：承受之技术。', 'D4', 'adopt')})
P('P00265-05', '0 + + 0 +', "Administration: Gar Tongtsen's tax registers (653) and census (654); Law: the code of 655; Integration: Tuyuhun and Zhangzhung held.", '行政：噶尔·东赞之税册（653年）与户口清查（654年）；法令：655年律；整合：据有吐谷浑与象雄。', {
  'mil': ('A', 'Routed Tang at the Dafei River (670) and Qinghai (678) and held the Tarim garrisons to 692: with Tang and the Umayyads a first power.', '大非川（670年）与青海（678年）大败唐军，据安西四镇至692年：与唐、倭马亚并为一流强权。', 'D1', 'cmp')})
P('P00265-07', '0 + 0 0 +', 'Administration: a council of great ministers and military districts with registers; Integration: Hexi and Dunhuang under Tibetan officials (786).', '行政：大论会议与军政区之户籍；整合：河西与敦煌由吐蕃官吏治理（786年）。', {
  'econ': ('B', "Tang's silk payments after 763 and the taxes of the Hexi oasis towns: clearly above the ordinary, below Tang and Baghdad.", '763年后唐之岁绢与河西绿洲诸城之赋：明显高于一般，逊于唐与巴格达。', 'D9', 'lab'),
  'mil': ('A', "Took Chang'an (763), Dunhuang (786) and Beshbalik (790): with the Abbasids the first power of Asia in these years.", '陷长安（763年）、敦煌（786年）与北庭（790年）：与阿拔斯同为此期亚洲一流强权。', 'D1', 'cmp'),
  'cult': ('B', 'Samye (779) and the state translation of the Buddhist canon: received forms made Tibetan, their reach still within the plateau.', '桑耶寺（779年）与国家译经：所受之法化为藏地之学，影响尚限于高原。', 'D3', 'peer')})
P('P00266-02', '+ + + 0 +', 'Order: internal peace; Administration: registers and the three departments; Law: the Yonghui code (651) and its commentary; Integration: prefectures from Liaodong to Gansu.', '秩序：境内承平；行政：户籍与三省；法令：永徽律（651年）及其疏议；整合：辽东至甘肃州县一体。', {
  'econ': ('A', "Chang'an and Luoyang, the largest cities of their day, and the Silk Road under the protectorates: with the caliphate the leading economies.", '长安、洛阳为当世最大之城，丝路处都护府下：与哈里发国并为领先经济。', 'D9', 'cmp'),
  'mil': ('A', 'Conquered the Western Turks (657), Baekje (660) and Goguryeo (668): with the caliphate the first powers of the world.', '灭西突厥（657年）、百济（660年）与高句丽（668年）：与哈里发国并为当世一流强权。', 'D9', 'cmp'),
  'cult': ('A', 'The Five Classics and Tang Code commentaries (653), taken up in Silla and Japan: with Constantinople a world centre.', '《五经正义》与《唐律疏议》（653年）为新罗、日本所用：与君士坦丁堡并为世界文化中心。', 'D9', 'cmp'),
  'tech': ('B', "Li Chunfeng's Linde calendar (665) and fine silk and ceramics: clearly ahead of the ordinary, no new lasting advantage.", '李淳风麟德历（665年）与精良丝瓷：明显领先一般，然无新之持久优势。', 'D9', 'lab'),
  'soc': ('B', 'Ever-normal and charity granaries gave relief in famine years; registered households grew from 3.8 to over 6 million.', '常平仓与义仓于荒年赈济；在籍户由380万增至600余万。', 'D9', 'lab')})
P('P00266-03', '- + 0 0 -', "Administration: the salt commission and two-tax system (780); Order and Integration weak: Zhu Ci took Chang'an (783), Hebei governors ruled hereditarily.", '行政：盐铁使与两税法（780年）；秩序与整合为弱：朱泚陷长安（783年），河北藩镇世袭。', {
  'econ': ('A', 'The salt monopoly gave over half the cash revenue by 780 and Yangzhou boomed on the canal: with Abbasid Iraq the largest economies.', '盐利至780年占钱币收入之半，扬州因运河而兴：与阿拔斯伊拉克并为当世最大经济体。', 'D2', 'g1all'),
  'cult': ('A', "Han Yu's guwen prose and Bai Juyi's poems, read in Silla and Japan in his lifetime: with Baghdad a world centre.", '韩愈古文与白居易诗，生前即传诵于新罗与日本：与巴格达并为世界文化中心。', 'D9', 'cmp'),
  'tech': ('B', 'Woodblock printing spread to calendars and texts in Sichuan and the lower Yangtze (banned 835): early use of a new technique.', '雕版印刷推及四川与江淮之历书与文本（835年禁）：新技术之早期应用。', 'D9', 'lab')}, srcs=('tang_salt_revenue',))
P('P00294-04', '0 0 0 0 0', "Tests ordinary on balance: Ilterish and Qapaghan rebuilt the twelve tribes with Tonyukuk as counsellor; Qapaghan's murder (716) ends the phase.", '五项大体一般：骨咄禄与默啜以暾欲谷为谋主重建十二部；默啜被杀（716年）为本阶段之终。', {
  'mil': ('B', 'Retook Mongolia, raided Hebei and beat the Kyrgyz (710) and Türgesh (711): hegemony among its neighbours, short of Tang and the caliphate.', '收复漠北，寇河北，破黠戛斯（710年）与突骑施（711年）：称雄邻近，不及唐与哈里发国。', 'D1', 'peer')})
P('P00294-05', '+ 0 0 0 0', 'Order: peace under Bilge, Kül Tegin and Tonyukuk; the other tests ordinary: one strong test.', '秩序：毗伽、阙特勤与暾欲谷共治而安；余项一般：仅一项为强。', {
  'econ': ('C', 'Herding, with the silk-for-horses trade with Tang (727): an ordinary pastoral economy.', '畜牧，兼与唐绢马互市（727年）：一般游牧经济。', 'D2', 'row'),
  'mil': ('B', 'Beat the Tang and Basmyl attack (720) and held Mongolia: hegemony among its neighbours.', '击退唐与拔悉密之攻（720年），保有漠北：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', 'The Orkhon inscriptions of Kül Tegin (732) and Bilge (735), the first Turkic literature: one monument group, no wider reach then.', '阙特勤碑（732年）与毗伽可汗碑（735年），突厥最早之文学：一组碑铭，当时影响未广。', 'D3', 'one')})
P('P00303-01', '0 + + 0 0', 'Administration: provincial governors and six-yearly registers; Law: the Taihō (701) and Yōrō codes; Order ordinary: the risings of 740 and 764 put down.', '行政：国司与六年一造户籍；法令：大宝（701年）与养老律令；秩序一般：740年与764年之乱旋平。', {
  'cult': ('B', "The Kojiki (712), Nihon Shoki (720), Man'yōshū and Tōdai-ji: distinctive and famous, not taken up abroad.", '《古事记》（712年）、《日本书纪》（720年）、《万叶集》与东大寺：独特而著名，未为外邦所用。', 'D3', 'peer'),
  'tech': ('B', 'The Great Buddha of Tōdai-ji (752), about 500 tonnes of cast bronze: one work, no lasting advantage.', '东大寺大佛（752年），铸铜约五百吨：仅一项工程，无持久优势。', 'D9', 'one'),
  'soc': ('D', 'The smallpox of 735-737 killed a quarter to a third of the people (Farris); taxes were remitted across Japan.', '735—737年天花致四分之一至三分之一人口死亡（法里斯）；全国免租。', 'D6', 'plague')}, srcs=('farris_smallpox_735',))
P('P00308-01', '0 0 0 0 +', 'Integration: the Nine Clans held under the Yaglakar khagans and Ordu-Baliq built (757); the other tests ordinary: one strong test.', '整合：九姓统于药罗葛可汗，筑斡耳朵八里（757年）；余项一般：仅一项为强。', {
  'econ': ('C', 'Herding, with the horse-for-silk trade with Tang from 758: an ordinary pastoral economy.', '畜牧，758年起与唐以马易绢：一般游牧经济。', 'D2', 'row'),
  'mil': ('B', "Overthrew the Türks (744) and with Tang retook Chang'an and Luoyang (757): hegemony among its neighbours.", '灭突厥（744年），助唐收复两京（757年）：称雄邻近。', 'D1', 'peer')})
P('P01363-01', '+ + - 0 0', 'Order: internal peace; Administration: registers of 37 million and palace examinations; Law weak: the informers and torture courts of Lai Junchen (690-697).', '秩序：境内安定；行政：在籍3700万口，殿试；法令为弱：来俊臣等告密酷狱（690—697年）。', {
  'econ': ('A', 'Registers rose to 37 million (705) and Luoyang grew as the Divine Capital: with the caliphate the largest economies of the age.', '在籍增至3700万口（705年），神都洛阳兴盛：与哈里发国并为当世最大经济体。', 'D9', 'cmp'),
  'cult': ('A', "Fazang's Huayan school and Yijing's translations under Wu, taken up in Silla and Japan: with Damascus and Constantinople a world centre.", '武后时法藏华严宗与义净译经，为新罗、日本所承：与大马士革、君士坦丁堡并为世界中心。', 'D9', 'cmp'),
  'tech': ('C', 'Tang silk, ceramics and astronomy carried on: inherited techniques, nothing new in these fifteen years.', '沿用唐之丝、瓷与天文：承袭之技术，十五年间无新创。', 'D4', 'adopt'),
  'soc': ('B', 'The ever-normal and charity granaries kept working; vagrancy grew after the Khitan war (696-697).', '常平仓与义仓照常运作；契丹之役（696—697年）后流民增多。', 'D9', 'lab')})
# ---- East Europe
P('P00280-01', '0 0 0 0 0', 'Tests ordinary on balance: a khagan with tuduns over subject peoples; no test reads strong.', '五项大体一般：可汗遣吐屯监临属部；无一项可判为强。', {
  'mil': ('B', "Beat the Arabs at Balanjar (652) and Ardabil (730), then submitted to Marwan's invasion (737): one of several rivals.", '败阿拉伯人于巴兰贾尔（652年）与阿尔达比勒（730年），后屈于马尔万（737年）：数强之一。', 'D1', 'peer')})
P('P00280-02', '0 0 + 0 0', 'Law: seven judges at Atil for Jews, Christians, Muslims and pagans; the other tests ordinary: one strong test.', '法令：阿的尔设七法官分理犹太、基督、穆斯林与多神教徒；余项一般：仅一项为强。', {
  'econ': ('B', 'A tenth levied at Atil on the Volga trade between the caliphate and the north: a rich trade centre.', '于阿的尔对哈里发国与北方之伏尔加贸易抽十一之税：富庶之商贸中心。', 'D9', 'lab'),
  'mil': ('B', 'Held the Volga and Don and took tribute from the Volga Bulgars and Slavs: hegemony among its neighbours.', '据伏尔加与顿河，向伏尔加保加尔与斯拉夫诸部索贡：称雄邻近。', 'D9', 'peer'),
  'cult': ('C', "The rulers' conversion to Judaism took up a received faith; no work of their own survives.", '统治者改宗犹太教系承受外来信仰；无自身之作传世。', 'D3', 'adopt')})
# ---- North Africa
P('P00261-02', *AUTO, cells={
  'mil': ('B', 'Killed Uqba ibn Nafi at Tahudha (682/683) and held Kairouan for five years: one victory and its fruits.', '于塔胡达杀乌克巴（682/683年），据凯鲁万五年：一胜及其所得。', 'D1', 'one')})
P('P00283-06', '0 0 0 0 +', 'Integration: Nobatia joined to Makuria under one king, with an eparch in the north; the other tests ordinary.', '整合：诺巴提亚并入马库里亚，北境设总督；余项一般。', {
  'econ': ('C', 'The baqt (652) traded slaves for Egyptian grain and cloth: a treaty payment, not wealth above the ordinary.', '巴克特条约（652年）以奴隶换埃及粮布：条约之贡纳，非富庶之证。', 'D2', 'row'),
  'mil': ('B', 'Beat the Arab armies at Dongola (642, 652) and won the baqt: the firmest defence against the caliphate, no conquest.', '于栋古拉两败阿拉伯军（642、652年），订巴克特：抗哈里发最坚，然无征服。', 'D1', 'peer'),
  'cult': ('B', 'The Faras cathedral (707) and its paintings and the Ghazali monastery: a Christian art known beyond its neighbours, within Nubia.', '法拉斯大教堂（707年）及其壁画与加扎里修道院：基督教艺术声闻邻境，限于努比亚。', 'D9', 'lab'),
  'tech': ('C', 'Its archers and fortified towns are Military; Nile farming and ironworking were the ordinary toolkit.', '弓手与城防属军事；尼罗河农耕与冶铁为通行技术。', 'D4', 'g31')})
P('P00283-07', '0 0 0 - 0', 'Succession weak: strife among the heirs after Zacharias; the other tests ordinary.', '更替为弱：扎卡里亚斯身后诸嗣相争；余项一般。', {
  'econ': ('C', 'Lower Nubian farming and the baqt exchange: an ordinary agrarian economy.', '下努比亚之农耕与巴克特交换：一般农业经济。', 'D2', 'row'),
  'mil': ('C', "Kyriakos' march on Fustat (c. 747) opens the phase; no later campaign of note.", '基里亚科斯进军福斯塔特（约747年）为本阶段之始；此后无重大战事。', 'D1', 'most'),
  'cult': ('B', 'The Faras paintings continued and the first Old Nubian texts were written: a Christian art known within Nubia.', '法拉斯壁画续作，古努比亚文始见于书：基督教艺术，限于努比亚。', 'D9', 'lab')})
P('P02234-02', *AUTO, cells={
  'mil': ('B', 'Beat Hassan ibn al-Numan on the Meskiana (698) and drove him to Tripolitania: one victory, lost within five years.', '于梅斯基亚纳河败哈桑（698年），逐之至的黎波里塔尼亚：一胜，五年内即失。', 'D1', 'one'),
  'soc': ('C', 'Her scorched-earth policy turned the townspeople against her; no famine or death toll of about a tenth is recorded.', '其焦土之策使城民离心；未见饥荒或约十分之一人口死亡之记载。', 'D6', 'livd')})

# ---- South Asia
TEMC = ('C', 'The rock-cut and stone temples are counted under Culture; no technique of its own recorded.', '石凿与石构神庙计入文化；未见自身之技术。', 'D4', 'g31')
DEC = ('C', 'Farming of the plateau with the Konkan ports: no wealth figure above the ordinary.', '高原农耕兼孔坎港口：无高于一般之财富记载。', 'D2', 'row')
P('P00163-08', '0 0 0 0 0', 'Tests ordinary on balance: a stable court at Kanchi (Xuanzang) and land granted by charter; no test reads strong.', '五项大体一般：建志之廷安定（玄奘），以铜版赐地；无一项可判为强。', {
  'econ': ('B', 'Mamallapuram and Nagapattinam traded across the Bay of Bengal, and embassies went to Tang (720): a rich trade centre.', '摩诃巴利补罗与那格帕蒂南跨孟加拉湾通商，遣使于唐（720年）：富庶之商贸中心。', 'D9', 'lab'),
  'mil': ('B', 'Took Vatapi (642) and restored Manavamma in Lanka with its fleet: hegemony among its neighbours.', '破伐陀毗（642年），以舟师助摩那跋摩复位于锡兰：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', 'The rathas and Descent of the Ganges at Mamallapuram, the Shore Temple and Kailasanatha: models for south Indian temples.', '摩诃巴利补罗之石车与恒河降凡浮雕、海岸神庙与凯拉萨纳塔神庙：南印度神庙之范式。', 'D3', 'peer'),
  'tech': TEMC})
P('P00163-09', '0 0 0 0 0', 'Tests ordinary on balance: a collateral line chosen by the court (731) and feudatories in the provinces; no test reads strong.', '五项大体一般：朝臣拥立旁支（731年），诸州有藩属；无一项可判为强。', {
  'econ': ('C', 'Temple lands and the trade of Tondaimandalam, with no wealth figure above the ordinary.', '东达伊曼达拉姆之寺田与商贸，无高于一般之财富记载。', 'D2', 'row'),
  'cult': ('B', 'The Vaikuntha Perumal temple and the Vaishnava hymns of the Alvars: a distinctive form known within south India.', '毗昆塔·佩鲁马尔神庙与阿尔瓦尔诸圣之毗湿奴颂歌：独特之形式，影响限于南印度。', 'D9', 'lab'),
  'tech': TEMC})
P('P00213-07', '0 + + 0 0', "Administration and Law: royal edicts fixing village dues and officials' duties; envoys to Tang (647, 651).", '行政与法令：王敕规定村落赋役与官员职责；遣使于唐（647、651年）。', {
  'econ': ('C', 'The Tibet-India road through the valley: one route, with no wealth figure of its own.', '经谷地之藏印商道：仅一路，无自身之财富记载。', 'D2', 'one'),
  'cult': ('C', "Jayadeva II's Pashupati inscription and the shrines follow the common Indian forms; no work of note beyond them.", '贾亚德瓦二世之帕舒帕蒂铭文与诸神祠循印度通行之式；别无名作。', 'D3', 'row'),
  'soc': ('B', 'Royal endowments kept the stone water spouts (hiti) running for the towns through most of the phase.', '王室捐资维持城镇之石砌水口（希蒂），贯穿本阶段多数年份。', 'D9', 'lab')})
P('P00220-05', '0 + 0 0 0', 'Administration: a chancery issuing land grants on copper plates; the other tests ordinary: one strong test.', '行政：设文书房以铜版颁赐土地；余项一般：仅一项为强。', {
  'econ': ('B', "Valabhi's port on the Gulf of Khambhat, a great city in Yijing's account: a rich trade centre.", '瓦拉比港临坎贝湾，义净称其为大都会：富庶之商贸中心。', 'D9', 'lab'),
  'mil': ('C', 'Defended the coast against Arab raids: held its own, no conquest.', '御阿拉伯人之海岸侵袭：守土而已，无征服。', 'D1', 'row'),
  'cult': ('B', 'Its monasteries, compared with Nalanda by Yijing: a centre of learning within India.', '义净以其寺院比于那烂陀：印度境内之学术中心。', 'D3', 'one')})
P('P00228-07', '0 0 0 0 0', 'Tests ordinary on balance: Adityasena took imperial titles after Harsha; no test reads strong.', '五项大体一般：哈沙身后阿迪蒂亚塞纳称帝号；无一项可判为强。', {
  'econ': ('C', "Adityasena's tanks and the Mandar hill temples: one king's works, no wealth figure above the ordinary.", '阿迪蒂亚塞纳之池塘与曼达尔山神庙：一王之功，无高于一般之财富记载。', 'D2', 'lab'),
  'mil': ('C', "Adityasena's claimed conquests, then defeat by the Chalukyas (c. 696): no lasting hegemony.", '阿迪蒂亚塞纳自称征伐，后败于遮娄其（约696年）：无持久霸权。', 'D1', 'row'),
  'cult': ('C', 'Nalanda was hosted, not made, by the kingdom; the Aphsad inscription follows the common forms.', '那烂陀为其所寄托而非所创；阿弗萨德铭文循通行之式。', 'D3', 'g3')})
P('P00240-03', '0 0 0 0 0', 'Tests ordinary on balance: provinces under feudatories (samantas) and grants by charter; no test reads strong.', '五项大体一般：诸州委于藩属，以铜版赐地；无一项可判为强。', {
  'econ': ('C', 'Farming of the plateau with the Konkan and Gujarat ports: no wealth figure above the ordinary.', '高原农耕兼孔坎与古吉拉特港口：无高于一般之财富记载。', 'D2', 'row'),
  'mil': ('B', 'Vikramaditya II took Kanchi (c. 740) and the Lata branch beat the Arabs at Navsari (739): hegemony among its neighbours.', '超日王二世取建志（约740年），拉塔支系于瑙萨里败阿拉伯人（739年）：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', 'The Pattadakal temples, the Virupaksha among them (c. 740): one temple group, a model within south India.', '帕塔达卡尔神庙群（含维鲁帕克沙，约740年）：一组神庙，为南印度之范式。', 'D3', 'one'),
  'tech': TEMC})
P('P00269-01', *AUTO, cells={
  'cult': ('C', "Royal Buddhist patronage known from one traveller's account (Yijing); no work of its own survives.", '王室奉佛仅见于一位旅行者之记载（义净）；无自身之作传世。', 'D3', 'one')})
P('P00271-04', '0 0 0 0 0', 'Tests ordinary on balance: agrahara grants and ministers, envoys to Tang; no test reads strong.', '五项大体一般：婆罗门村赐地与诸大臣，遣使于唐；无一项可判为强。', {
  'econ': ('C', 'Coins in the received Kidarite pattern and trade with its neighbours: an ordinary valley economy.', '钱币沿寄多罗旧式，与邻邦通商：一般河谷经济。', 'D2', 'adopt'),
  'mil': ('C', 'Held the Punjab dependencies and resisted Arab advances: held its own.', '保有旁遮普属地，抵御阿拉伯人：守土而已。', 'D1', 'row'),
  'cult': ('B', 'The Nilamata Purana and the classical Kashmiri style of sculpture: distinctive forms known within its neighbourhood.', '《尼拉玛塔往世书》与古典克什米尔雕刻风格：独特之形式，影响限于邻近。', 'D9', 'lab')})
P('P00271-06', '0 0 - - 0', "Law and Succession weak: Jayapida's exactions from the Brahmins and the struggles of Lalitaditya's sons.", '法令与更替为弱：查亚皮达对婆罗门之苛敛与穆克塔皮达诸子之争。', {
  'mil': ('C', "Jayapida's campaigns are known only from Kalhana's late and inflated account: no hegemony shown.", '查亚皮达之征伐仅见于卡尔哈纳晚出而夸大之记载：未见霸权。', 'D1', 'row'),
  'cult': ('B', "Udbhata's and Vamana's poetics and the Kuttanimata at Jayapida's court: a centre of Sanskrit learning within India.", '查亚皮达朝之乌德巴塔、瓦玛纳诗学与《鸨母诫》：印度境内之梵文学术中心。', 'D3', 'peer')})
P('P00312-04', '+ 0 0 0 0', 'Order: Gopala ended the anarchy (matsyanyaya) in Bengal; the other tests ordinary on thin evidence: one strong test.', '秩序：瞿波罗终结孟加拉之“鱼法”乱局；余项证据稀少，属一般：仅一项为强。', {
  'econ': ('C', 'Farming and river trade of the Bengal delta; no wealth figure for these years.', '孟加拉三角洲之农耕与河运；此期无财富记载。', 'D2', 'lab'),
  'cult': ('C', 'Odantapuri is ascribed to Gopala only by later tradition; no work of these years is attested.', '欧丹多富梨寺仅由后世传说归于瞿波罗；此期无可证之作。', 'D3', 'row')})
P('P00314-01', *AUTO, cells={
  'econ': DEC,
  'mil': ('B', 'Dantidurga and Krishna I overthrew the Chalukyas (753) and took Karnataka and the Konkan: hegemony among its neighbours.', '丹蒂杜尔加与克里希纳一世推翻遮娄其（753年），取卡纳塔克与孔坎：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', 'The Kailasa temple at Ellora, cut from one rock under Krishna I: one monument, the greatest of its kind.', '克里希纳一世时于埃洛拉整石凿成凯拉萨神庙：一座建筑，同类之冠。', 'D3', 'one'),
  'tech': ('C', 'The Kailasa temple is counted under Culture; rock-cutting was received from earlier caves.', '凯拉萨神庙计入文化；石凿之法承自前代石窟。', 'D4', 'g31')})
P('P00314-04', '0 0 0 0 +', 'Integration: Lata held by a branch under Indra and the Ganga country under governors; Succession ordinary: Govinda III beat his brother Stambha.', '整合：拉塔由因陀罗一支镇守，恒伽国置官；更替一般：牛主三世败其兄斯坦巴。', {
  'econ': ('C', 'Tribute and plunder from the north and the Tamil country are Military; no lasting revenue of its own is named.', '取自北方与泰米尔之贡赋与掳掠属军事；未见自身持久之财源。', 'D2', 'g31'),
  'mil': ('A', 'Dhruva beat the Pratiharas and Palas (c. 786) and Govinda III reached the Himalaya (800): with the Abbasids and Franks a first power.', '陀鲁婆败普腊蒂哈腊与波罗（约786年），牛主三世兵至喜马拉雅（800年）：与阿拔斯、法兰克并列。', 'D1', 'cmp'),
  'cult': ('C', 'Limited evidence; the Ellora temples of these years carried on older work.', '证据有限；此期埃洛拉神庙承续旧作。', 'D3', 'g42')}, srcs=('rashtrakuta_north_800',))
P('P01370-06', *AUTO, cells={
  'econ': ('B', 'The pearl fishery of the Gulf of Mannar and the port of Korkai: a rich trade centre.', '马纳尔湾采珠与科尔凯港：富庶之商贸中心。', 'D9', 'lab'),
  'mil': ('B', "Beat the Pallavas and took the south of Kirtivarman II's realm: hegemony among its neighbours.", '败帕拉瓦，夺吉尔蒂跋摩二世之南境：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', "Sambandar's Tamil Shaiva hymns and the rock-cut cave temples: a distinctive form known within south India.", '桑班达尔之泰米尔湿婆颂歌与石窟神庙：独特之形式，影响限于南印度。', 'D9', 'lab')})
P('P01687-01', '0 0 0 0 0', 'Tests ordinary on balance: a large kingdom on the Ganges with envoys to Tang (731); no test reads strong.', '五项大体一般：恒河流域大国，遣使于唐（731年）；无一项可判为强。', {
  'econ': ('C', 'Limited evidence; Gangetic farming, the coins only possibly its own.', '证据有限；恒河农耕，钱币归属未定。', 'D2', 'row'),
  'mil': ('C', 'The conquests sung in the Gaudavaho, then defeat by Lalitaditya: no lasting hegemony.', '《高达征服记》所颂之征伐，后败于穆克塔皮达：无持久霸权。', 'D1', 'row'),
  'cult': ('B', "Bhavabhuti's plays and Vakpati's Gaudavaho at one court: famous, read within India.", '一廷之中有薄婆菩提之剧与筏格波提之《高达征服记》：著名，影响限于印度。', 'D3', 'one')})
P('P01698-01', *AUTO, cells={
  'econ': ('C', "Coastal trade in cowries and pearls, known from one traveller's account (Xuanzang).", '贝币与珍珠之沿海贸易，仅见于一位旅行者之记载（玄奘）。', 'D2', 'one'),
  'mil': ('C', "Xuanzang's strong cities and brave soldiers: a traveller's impression, no campaign recorded.", '玄奘称其城坚兵勇：旅人之印象，未见战事记载。', 'D1', 'row'),
  'cult': ('B', 'The Parasurameswara temple at Bhubaneswar (c. 650), the first of the Kalinga temple style.', '布巴内斯瓦尔之帕拉苏拉梅斯瓦拉神庙（约650年），羯陵伽神庙风格之始。', 'D9', 'lab')})

# ---- South Europe
P('P00176-11', '0 + 0 0 0', 'Administration: the themes, soldiers paid in land, and Greek the language of government; the other tests ordinary: one strong test.', '行政：军区制，以土地养兵，希腊语为官方语言；余项一般：仅一项为强。', {
  'econ': ('B', 'Constantinople and the solidus kept their place though Egypt and Syria were lost: clearly above the ordinary of the age.', '虽失埃及与叙利亚，君士坦丁堡与索利都斯仍居要位：明显高于当世一般。', 'D9', 'g1all'),
  'mil': ('B', 'Heraclius beat Persia (627), but Syria, Egypt and Africa fell to the Arabs; the capital held (674-678).', '希拉克略破波斯（627年），然叙利亚、埃及与北非相继失于阿拉伯人；都城得保（674—678年）。', 'D1', 'most'),
  'cult': ('B', 'The poems of George of Pisidia and the theology of Maximus the Confessor: read within Christendom.', '皮西迪亚的乔治之诗与认信者马克西穆斯之神学：流传于基督教世界之内。', 'D9', 'lab'),
  'tech': ('B', 'Greek fire (c. 672) gave a naval advantage for centuries: one invention, breadth not met for A.', '希腊火（约672年）赋予数百年之海战优势：仅一项发明，未达A之广度。', 'D4', 'one'),
  'soc': ('C', 'War, recurring plague and the loss of the eastern cities; no death toll of about a tenth is recorded.', '战乱、瘟疫复发与东方诸城之失；未见约十分之一人口死亡之记载。', 'D9', 'livd')})
P('P00176-13', '0 + + 0 0', "Administration: the themes and Leo III's higher hearth tax (732); Law: the Ecloga (741); Order ordinary: the civil war of Artabasdos (741-743).", '行政：军区与加征户税（732年）；法令：《法律选编》（741年）；秩序一般：741—743年内战。', {
  'mil': ('B', 'Beat the siege of 717-718 and the Bulgars at Anchialus (763), but lost Ravenna (751): held the Arabs at the Taurus, no wider dominance.', '解717—718年之围，败保加尔人（763年），失拉文纳（751年）：拒阿拉伯人于托罗斯而已。', 'D1', 'peer'),
  'cult': ('B', 'Iconoclasm and the Second Council of Nicaea (787), whose ruling on images became Orthodox doctrine.', '圣像破坏运动与第二次尼西亚公会议（787年），其圣像之裁定成为东正教教义。', 'D9', 'lab'),
  'tech': ('C', "Greek fire was the previous phase's invention and the aqueduct of Valens was repaired (766): no technique of its own.", '希腊火为前一阶段之发明，瓦伦斯渡槽仅系修复（766年）：无自身之技术。', 'D4', 'g42'),
  'soc': ('C', 'Iconoclast persecution is not graded; the plague of 747 emptied much of the capital, with no empire-wide share recorded.', '圣像破坏者之迫害不计入；747年瘟疫使都城大量减员，未见全国比例。', 'D9', 'rep')})
P('P00207-10', '0 0 + 0 +', "Law: the Liber Iudiciorum (654), one law for Goths and Romans; Integration: both peoples under it; Order ordinary: Chindasuinth's purge of the nobles.", '法令：《审判书》（654年）使哥特与罗马人同法；整合：二族同受一法；秩序一般：钦达苏伊恩斯清洗贵族。', {
  'cult': ('B', "Braulio and Eugenius of Toledo carried on Isidore's learning; the law code is counted under Governance.", '布劳利奥与托莱多的欧根尼乌斯承伊西多尔之学；法典计入治理。', 'D3', 'law'),
  'soc': ('C', 'The purge of the nobles is not graded; no famine or death toll of about a tenth is recorded.', '清洗贵族不计入民生；未见饥荒或约十分之一人口死亡之记载。', 'D9', 'rep')})
P('P00207-11', '0 0 + - 0', 'Law: the councils of Toledo and the military laws of Wamba; Succession weak: Wamba deposed by a trick (680) and the throne disputed in 710.', '法令：托莱多诸会议与瓦姆巴之兵役法；更替为弱：瓦姆巴遭诈废（680年），710年王位之争。')
P('P00257-02', '0 0 + 0 0', 'Law: the Edict of Rothari (643), the first written Lombard law; Integration ordinary: Spoleto and Benevento kept their own dukes.', '法令：《罗塔里敕令》（643年），伦巴第首部成文法；整合一般：斯波莱托与贝内文托自有公爵。', {
  'mil': ('B', 'Rothari took Liguria (643) and Grimoald beat the allies of Constans II (663): hegemony among its neighbours.', '罗塔里取利古里亚（643年），格里莫阿尔德败君士坦斯二世之盟军（663年）：称雄邻近。', 'D9', 'peer'),
  'cult': ('C', 'The Edict of Rothari is counted under Governance; churches and metalwork in the common forms of its age.', '《罗塔里敕令》计入治理；教堂与金工循当世通行之式。', 'D3', 'law'),
  'soc': ('C', 'Lombards and Romans lived under their own laws; no famine or relief is recorded.', '伦巴第人与罗马人各依其法；未见饥荒或赈济之记载。', 'D9', 'lab')})
# ---- Southeast Asia
P('P00197-04', *AUTO, cells={
  'econ': ('B', 'Gold and silver coins and the India-China road along the Irrawaddy (Man shu): a rich trade centre.', '金银钱币与沿伊洛瓦底江之印中商道（《蛮书》）：富庶之商贸中心。', 'D9', 'lab'),
  'tech': ('C', 'The era of 638, later the Burmese calendar, is chronology counted under Culture; its astronomy came from India.', '638年纪元（后为缅历）属纪年，计入文化；其天文得自印度。', 'D4', 'g31')})
P('P00290-01', '0 + 0 0 +', 'Administration: officials from princes to scribes bound by the Telaga Batu oath; Integration: Malayu, Bangka and Kedah held across the strait for a century.', '行政：特拉加巴图誓文约束自王子至书吏之官员；整合：跨海峡据有末罗瑜、邦加与吉打达百年。', {
  'econ': ('A', 'Held both ends of the Malacca Strait, chokepoint of the caliphate-Tang trade: a hub level with Guangzhou and Basra.', '扼马六甲海峡两端，哈里发国与唐贸易之咽喉：与广州、巴士拉并为枢纽。', 'D9', 'cmp'),
  'mil': ('B', 'A fleet that took Malayu, Bangka and Kedah (682-686): hegemony among its neighbours.', '舰队取末罗瑜、邦加与吉打（682—686年）：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', 'A thousand monks at the capital, where Yijing studied Sanskrit (671-695): a centre of Buddhist learning in maritime Asia.', '都城千僧，义净于此习梵文（671—695年）：海上亚洲之佛学中心。', 'D3', 'one'),
  'tech': ('C', "Large lashed-lug ships inherited from the archipelago's older seafaring; the fleet is counted under Military.", '大型缝合船承自群岛旧有之航海；舰队计入军事。', 'D4', 'adopt'),
  'soc': ('C', 'The Talang Tuwo park (684), founded "for the welfare of all beings": one foundation, no wider provision.', '塔朗图沃园（684年）“为众生之福”而建：一处设施，别无更广之保障。', 'D9', 'one')})
P('P00306-05', *AUTO, cells={
  'econ': ('B', 'Wet-rice fields of the Kedu and Kewu plains supported temple estates (sima) on a large scale.', '克杜与克武平原之水田供养大规模之寺产（西玛）。', 'D9', 'lab'),
  'mil': ('B', 'Sailendra kings held power over Srivijaya (Ligor, 775) and raided Champa (774, 787): hegemony among its neighbours.', '夏连特拉诸王势及室利佛逝（洛坤碑，775年），寇占婆（774、787年）：称雄邻近。', 'D9', 'peer'),
  'cult': ('A', 'Borobudur, Kalasan and Sewu, the greatest Buddhist monuments of the age, and Sailendra art carried to Srivijaya: with Tang a Buddhist centre.', '婆罗浮屠、卡拉山与塞乌，当世最大之佛教建筑，夏连特拉艺术传至室利佛逝：与唐并为佛教中心。', 'D9', 'cmp'),
  'tech': ('C', 'The stone temples are counted under Culture; mortarless andesite masonry followed Indian models.', '石构神庙计入文化；无灰浆之安山岩砌筑仿印度之式。', 'D4', 'g31')})
# ---- West Asia
ISLT = ('C', 'Qanats, dams and crafts of the conquered empires carried on: received techniques; paper came after 751.', '沿用所征服诸帝国之坎儿井、堤坝与工艺：承受之技术；造纸术751年后方传入。', 'D4', 'adopt')
P('P00273-03', '- 0 0 - -', "Order, Succession and Integration weak: the Camel (656), Siffin (657) and Nahrawan (658); Syria under Mu'awiya and Egypt lost (658).", '秩序、更替与整合皆弱：骆驼、隋芬与奈赫赖万诸战（656—658年）；叙利亚、埃及相继脱离。', {
  'econ': ('B', 'Iraq, Egypt and Syria still yielded the revenues of a great empire, split between two caliphs.', '伊拉克、埃及与叙利亚仍出大帝国之赋，然为二哈里发所分。', 'D9', 'g1all'),
  'cult': ('B', 'The split of the Shia and the Kharijites, divisions that shaped Islam for good.', '什叶派与哈瓦利吉派之分裂，永久塑造伊斯兰教。', 'D9', 'lab'),
  'tech': ISLT})
P('P00273-08', '0 + 0 0 0', "Administration: the diwan stipend registers and the Qur'an codex sent to the garrison cities; Order ordinary until the revolt that killed him (656).", '行政：迪万俸册，并将《古兰经》定本颁至诸军镇；秩序一般，至656年之叛弑。', {
  'mil': ('A', 'Took Fars and Khurasan and beat the Byzantine navy at the Masts (654): with Byzantium and Tang a first power.', '取法尔斯与呼罗珊，桅杆之战（654年）败拜占庭海军：与拜占庭、唐并为一流强权。', 'D9', 'cmp'),
  'cult': ('A', "The Uthmanic codex (c. 650), the text of the Qur'an read by all Muslims since: with Constantinople and Chang'an a world centre.", '奥斯曼定本《古兰经》（约650年）为此后穆斯林通用之经本：与君士坦丁堡、长安并为世界中心。', 'D9', 'cmp'),
  'tech': ISLT,
  'soc': ('B', "Annual stipends ('ata) from the diwan to the Arab settlers of Basra, Kufa and Fustat.", '迪万每年发俸予巴士拉、库法与福斯塔特之阿拉伯定居者。', 'D9', 'lab')})
P('P00286-01', '+ + 0 0 +', "Order: peace after 661; Administration: Greek and Persian diwans and Ziyad's governorship of Iraq and the east; Integration: Syria, Iraq and Egypt held.", '秩序：661年后安定；行政：希腊、波斯语迪万，齐亚德总督东方；整合：据有叙利亚、伊拉克与埃及。', {
  'econ': ('A', 'The revenues of Iraq, Syria and Egypt under one treasury at Damascus: with Tang and Byzantium the leading economies.', '伊拉克、叙利亚与埃及之赋汇于大马士革一库：与唐、拜占庭并为领先经济。', 'D9', 'cmp'),
  'mil': ('A', 'Took Ifriqiya (670) and Khurasan and besieged Constantinople (674-678): with Tang the first powers of the world.', '取伊弗里基叶（670年）与呼罗珊，围君士坦丁堡（674—678年）：与唐并为当世一流强权。', 'D9', 'cmp'),
  'cult': ('B', 'Greek and Persian learning kept at Damascus beside Arabic poetry: known within the caliphate.', '大马士革兼存希腊、波斯之学与阿拉伯诗歌：影响限于哈里发国。', 'D9', 'lab'),
  'tech': ISLT,
  'soc': ('B', "Stipends ('ata) from the diwans of Basra and Kufa under Ziyad, and pay for the garrison towns.", '齐亚德时巴士拉与库法迪万之俸，军镇之饷。', 'D9', 'lab')})
P('P00286-02', '+ + 0 + +', "Order: peace after Ibn al-Ash'ath's revolt (703); Administration: Arabic diwans (697); Succession: four orderly transfers; Integration: Spain to Sindh under governors.", '秩序：703年平乱后安定；行政：迪万改用阿拉伯文（697年）；更替：四次交接平稳；整合：西班牙至信德', {
  'econ': ('A', "Abd al-Malik's dinar and dirham (696-698) became the money of the caliphate from Spain to Sindh: with Tang the leading economies.", '阿卜杜勒-马利克之第纳尔与迪尔汗（696—698年）通行西班牙至信德：与唐并为领先经济。', 'D9', 'cmp'),
  'mil': ('S', 'Conquered Spain (711), Sindh (712) and Transoxiana: an empire across three continents whose conquests lasted for centuries.', '征服西班牙（711年）、信德（712年）与河中：横跨三洲之帝国，所获之地延续数百年。', 'D9', 'stest'),
  'cult': ('A', 'The Dome of the Rock, the Damascus mosque and Arabic as the language of rule from Spain to Sindh: with Tang a world centre.', '圆顶清真寺、大马士革清真寺，阿拉伯语通行西班牙至信德之官府：与唐并为世界中心。', 'D9', 'cmp'),
  'tech': ISLT,
  'soc': ('B', 'Stipends from the diwans to the Arab soldiers and their families; non-Arab converts long left out.', '迪万发俸予阿拉伯兵士及其家属；非阿拉伯改宗者长期被排除。', 'D9', 'lab')})
P('P00286-03', '+ + 0 0 0', "Order: peace until the Berber revolt and Zayd's rising (740); Administration: fiscal surveys and Arabic chanceries.", '秩序：至740年柏柏尔大起义与宰德起事前安定；行政：赋税清丈与阿拉伯语文书机构。', {
  'econ': ('A', 'The Mediterranean and Indian Ocean trade under one treasury and coinage: with Tang the leading economies.', '地中海与印度洋贸易同归一库一币：与唐并为领先经济。', 'D9', 'cmp'),
  'cult': ('B', "The desert palaces (Qusayr Amra, Khirbat al-Mafjar) and Abd al-Hamid's chancery prose: one court's works, read within the caliphate.", '沙漠宫殿（库赛尔·阿姆拉、马夫贾尔）与阿卜杜勒-哈米德之公文散文：一廷之作，影响限于哈里发国。', 'D3', 'one'),
  'tech': ISLT,
  'soc': ('B', 'The diwan stipends still reached the Arab soldiers and their families through most of the reign.', '迪万俸给于本朝多数年份仍及阿拉伯兵士及其家属。', 'D9', 'lab')})
P('P00286-04', '- 0 0 - -', "Order, Succession and Integration weak: Ibn al-Zubayr's rival caliphate, three Umayyad caliphs in two years, Iraq and the Hejaz lost for a time.", '秩序、更替与整合皆弱：伊本·祖拜尔另立哈里发，两年三易其主，伊拉克与汉志一度失守。', {
  'econ': ('B', 'Syria and Egypt paid their revenues to Damascus while Iraq was lost: still above the ordinary of the age.', '叙利亚与埃及赋入大马士革，伊拉克一度失守：仍高于当世一般。', 'D9', 'g1all'),
  'cult': ('B', 'The poets al-Akhtal, Jarir and al-Farazdaq and the first Shia and Kharijite communities.', '诗人艾赫塔勒、哲里尔与法拉兹达格，及最早之什叶派与哈瓦利吉派团体。', 'D9', 'lab'),
  'tech': ISLT})
P('P00286-05', '- 0 0 - -', 'Order, Succession and Integration weak: four caliphs in six years, the Syrian tribes at war and Khurasan lost to the Abbasid revolt.', '秩序、更替与整合皆弱：六年四易哈里发，叙利亚诸部相攻，呼罗珊失于阿拔斯革命。', {
  'econ': ('B', "The caliphate's provinces still paid into one treasury while the revolt spread: above the ordinary of the age.", '叛乱蔓延之际诸省仍纳赋于一库：高于当世一般。', 'D9', 'g1all'),
  'tech': ISLT})
P('P00313-05', '+ + 0 0 +', "Order: the revolts of 762 and of al-Muqanna' put down; Administration: the vizierate, diwans and post; Integration: Iraq, Iran, Syria and Egypt held.", '秩序：762年与穆盖奈尔之乱皆平；行政：维齐尔、迪万与驿传；整合：据有伊拉克、伊朗、叙利亚与埃及。', {
  'econ': ('A', 'Baghdad, founded in 762, on the routes from the Atlantic to China: with Tang the leading economies.', '762年所建之巴格达居大西洋至中国诸路之中：与唐并为领先经济。', 'D9', 'cmp'),
  'mil': ('A', 'Beat Tang at Talas (751) and held the Byzantine frontier: with Tang and Byzantium a first power.', '怛罗斯之战败唐（751年），据守拜占庭边境：与唐、拜占庭并为一流强权。', 'D9', 'cmp'),
  'cult': ('A', "Baghdad's first translations from Persian, Sanskrit and Greek (Ibn al-Muqaffa', the Sindhind): with Chang'an a world centre.", '巴格达始译波斯、梵文与希腊典籍（伊本·穆格法、《信德罕德》）：与长安并为世界中心。', 'D9', 'cmp'),
  'tech': ('B', "Paper reached Samarkand after 751 and al-Fazari compiled tables (c. 770): early mastery; the Baghdad mill came after 786.", '751年后造纸传至撒马尔罕，法扎里编天文表（约770年）：早期掌握；巴格达纸坊建于786年之后。', 'D4', 'g42'),
  'soc': ('B', 'Stipends to the army and the first waqf endowments, with heavy taxation of the Sawad.', '军饷与最早之瓦合甫捐赠，萨瓦德赋税繁重。', 'D9', 'lab')})
P('P00313-06', '0 + + 0 0', "Administration: the Barmakid vizierate and diwans; Law: Abu Yusuf's Kitab al-Kharaj and the chief qadi; Order ordinary: risings in Syria and Khurasan (806).", '行政：巴尔马克家族之维齐尔与迪万；法令：《田赋书》与大法官之设；秩序一般：叙利亚与呼罗珊之乱。', {
  'econ': ('S', 'Baghdad the largest market of western Eurasia; its dirhams reached the Baltic and its ships Guangzhou: terms of trade for several civilisations.', '巴格达为欧亚西部最大市场，其迪尔汗远及波罗的海，其船舶至广州：主导多个文明之贸易。', 'D9', 'stest'),
  'mil': ('A', 'Took Heraclea (806) and made Nikephoros I pay tribute: with Tibet and the Franks a first power.', '取赫拉克利亚（806年），迫尼基弗鲁斯一世纳贡：与吐蕃、法兰克并为一流强权。', 'D9', 'cmp'),
  'cult': ('A', "The law schools of Abu Yusuf and al-Shaybani and the first translations at Baghdad: with Chang'an a world centre.", '阿布·优素福与沙伊巴尼之法学派及巴格达初期之译经：与长安并为世界中心。', 'D9', 'cmp'),
  'tech': ('B', "The first paper mill outside China at Baghdad (794-795), a technique received from China; the observatories came under al-Ma'mun.", '巴格达建中国以外首座造纸坊（794—795年），技术得自中国；天文台建于马蒙时。', 'D4', 'g42'),
  'soc': ('B', 'The bimaristan of Baghdad, the first hospital of its kind in Islam, and waqf endowments: one foundation.', '巴格达医院（伊斯兰首座此类医院）与瓦合甫捐赠：一处设施。', 'D6', 'one')})

# ---- Western Europe
WELG = ('Limited evidence; no test can be read (G5): rulers known mainly from genealogies; no disorder recorded.', '证据有限；五项无从判读（G5）：统治者多仅见于谱系；未见动乱记载。')
DEFW = ('C', 'Limited evidence; herding and farming in the hills, with no sign of breakdown.', '证据有限；山地畜牧与农耕，未见崩坏之迹。', 'D2', 'def')
DEFP = ('C', 'Limited evidence; cattle farming in the north, with no sign of breakdown.', '证据有限；北方养牛农耕，未见崩坏之迹。', 'D2', 'def')
for _sid in ('P00209-04', 'P00215-11', 'P02073-01', 'P02074-01', 'P02075-03'):
    P(_sid, '0 0 0 0 0', *WELG, {'econ': DEFW})
P('P00209-05', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): the Pillar of Eliseg records land won back from the English.', '证据有限；五项无从判读（G5）：埃利塞格柱记载自英格兰人收复之地。', {'econ': DEFW})
P('P00215-12', '0 0 0 - 0', 'Succession weak: Cynan and Hywel fought over the kingdom (813-816); the other tests ordinary.', '更替为弱：基南与赫威尔争国（813—816年）；余项一般。', {'econ': DEFW})
P('P00217-02', '0 0 + 0 0', "Law: the codes of Æthelberht, Hlothhere and Eadric, and Wihtred; Order ordinary: Cædwalla's invasions (686-694).", '法令：埃塞尔伯特、赫洛西尔与埃德里克、威特雷德诸法典；秩序一般：卡德瓦拉之入侵（686—694年）。', {
  'econ': ('B', 'Canterbury, Fordwich and the trade with Francia, and the first English gold and silver coins: the richest English kingdom.', '坎特伯雷、福德威奇与法兰克之贸易，英格兰最早之金银币：英格兰诸国最富。', 'D9', 'lab'),
  'cult': ('B', "Theodore and Hadrian's school at Canterbury, where Aldhelm studied: a centre of learning in Britain; the laws are Governance.", '西奥多与哈德良之坎特伯雷学校，阿尔德赫姆曾就学：不列颠之学术中心；法典计入治理。', 'D9', 'law')})
P('P00225-06', '0 0 + - 0', 'Law: the Edict of Paris (614); Succession weak: child kings and the wars of the mayors (673-687).', '法令：《巴黎敕令》（614年）；更替为弱：幼主在位，宫相相攻（673—687年）。', {
  'cult': ('B', "Luxeuil and the Irish-founded monasteries and Dagobert's Saint-Denis: a centre of monastic learning in western Europe.", '吕克瑟伊等爱尔兰人所建修院与达戈贝尔特之圣德尼：西欧之修院学术中心。', 'D9', 'lab')})
P('P00225-07', '0 0 0 - +', 'Succession weak: Plectrude and Charles Martel fought for the mayoralty (715-718); Integration: Aquitaine, Alamannia and Frisia brought under the mayors.', '更替为弱：普莱克特鲁德与查理·马特争位（715—718年）；整合：阿基坦、阿勒曼尼亚、弗里西亚归附。', {
  'mil': ('B', 'Beat the Umayyad raid at Tours (732) and subdued Frisia, Alamannia and Provence: the first power of western Europe, below the caliphate.', '图尔之战（732年）挫倭马亚之袭，平弗里西亚、阿勒曼尼亚与普罗旺斯：西欧首强，逊于哈里发国。', 'D1', 'peer')})
P('P00225-08', '+ 0 + 0 0', 'Order: peace inside after Aquitaine (768); Law: the capitularies and the Admonitio generalis (789); counts without census or land tax.', '秩序：768年平阿基坦后境内安定；法令：诸敕令与《普遍训诫》（789年）；伯爵治地，然无户籍与田赋。', {
  'econ': ('B', "Pepin's denier (755) and Charlemagne's pound of 240 pence (793/794), the money of account of Europe for a thousand years.", '丕平之德尼尔（755年）与查理曼一磅二百四十便士之制（793/794年），为欧洲千年记账货币。', 'D7', 'rungup'),
  'mil': ('A', 'Took Lombardy (774), Bavaria (788) and the Avar Ring (796) and fought the Saxons yearly: with the Abbasids and Tibet a first power.', '取伦巴第（774年）、巴伐利亚（788年）与阿瓦尔指环营（796年），连征萨克森：与阿拔斯、吐蕃并列', 'D7', 'rungup'),
  'cult': ('B', 'The palace school, Alcuin and Caroline minuscule from the 780s: their spread across Europe came after 800.', '宫廷学校、阿尔昆与加洛林小写体始于780年代：其传遍欧洲在800年之后。', 'D3', 'most'),
  'tech': ('C', 'Caroline minuscule is a script and the Aachen chapel a building, both Culture: no technique of its own.', '加洛林小写体为文字，亚琛礼拜堂为建筑，皆属文化：无自身之技术。', 'D4', 'g31'),
  'soc': ('C', 'Famine decrees fixing grain prices (794); serfdom spreading on the estates; no lasting relief.', '限定粮价之饥荒敕令（794年）；庄园农奴制扩展；无持久之赈济。', 'D9', 'lab')}, srcs=('carolingian_denier',))
P('P00230-05', '0 0 0 - 0', 'Succession weak: the Cenél nGabráin and Cenél Loairn contested the kingship and kings were often killed.', '更替为弱：加布兰氏与洛恩氏争王位，诸王多遭杀害。', {
  'cult': ('B', 'Iona under Adomnán: the Life of Columba and the Law of the Innocents (697): one monastery, read across Ireland and Britain.', '阿多姆南时之艾奥纳：《科伦巴传》与《无辜者法》（697年）：一座修院，传读于爱尔兰与不列颠。', 'D3', 'one')})
P('P00237-06', '0 + 0 0 +', 'Administration: charters and the common burdens of bridge-work, fort-work and army service; Integration: Kent, Sussex and East Anglia ruled from Mercia.', '行政：特许状与修桥、筑堡、从军三项公役；整合：肯特、苏塞克斯与东盎格利亚归麦西亚统治。', {
  'econ': ('C', "Offa's broad penny followed Pepin's denier and London traded through Mercia: a received coinage in a farming kingdom.", '奥法之宽便士仿丕平之德尼尔，伦敦经麦西亚通商：承受之币制，农业王国。', 'D2', 'adopt'),
  'mil': ('B', "Overlord of the southern English kingdoms, with Offa's Dyke on the Welsh border: a power of one island.", '南英格兰诸国之霸主，奥法堤守威尔士边界：一岛之强。', 'D1', 'peer'),
  'cult': ('C', 'The Lichfield archbishopric (787) and the Brixworth church: Latin church forms of its age, no work of note.', '利奇菲尔德大主教区（787年）与布里克斯沃思教堂：循当世拉丁教会之式，无著名作品。', 'D3', 'row'),
  'tech': ('C', "Offa's Dyke is a military work; no technique of its own recorded.", '奥法堤为军事工程；未见自身之技术。', 'D4', 'g31')}, srcs=('carolingian_denier',))
P('P00242-06', '0 0 0 0 0', 'Tests ordinary on balance: Oswiu and Ecgfrith ruled Bernicia and Deira with bishops at York and Lindisfarne; no test reads strong.', '五项大体一般：奥斯威与埃格弗里斯统伯尼西亚与德伊勒，约克与林迪斯法恩设主教；无一项可判为强。', {
  'mil': ('B', 'Won at the Winwaed (655), ruled Mercia for three years and held the Picts until Nechtansmere (685): a power of one island.', '温沃德之战胜（655年），统麦西亚三年，制皮克特人至内克坦斯米尔（685年）：一岛之强。', 'D1', 'peer'),
  'cult': ('B', "The Synod of Whitby (664) and Wearmouth-Jarrow founded (674, 681); Bede's work belongs to the next phase.", '惠特比宗教会议（664年），韦尔茅斯-贾罗修院创立（674、681年）；比德之作属下一阶段。', 'D3', 'g42')})
P('P00242-07', '0 0 0 0 0', 'Tests ordinary on balance: Osred murdered (716) and kings deposed into monasteries, the kingdom held; no test reads strong.', '五项大体一般：奥斯雷德被杀（716年），诸王或遭废入修院，然国家未裂；无一项可判为强。', {
  'econ': ('C', 'Silver sceattas common to the North Sea coasts: an ordinary farming kingdom.', '北海沿岸通行之银斯基特币：一般农业王国。', 'D2', 'row'),
  'cult': ('A', "Bede's History and AD dating, taken up across western Europe, and the Lindisfarne Gospels: with Rome the West's first centre of learning.", '比德之《英吉利教会史》及公元纪年为西欧所用，并《林迪斯法恩福音书》：与罗马并为西方首要学术中心。', 'D9', 'cmp')})
P('P02065-01', *AUTO, cells={
  'mil': ('B', 'Beat the Umayyads at Toulouse (721), their first great defeat in Gaul, then lost on the Garonne (732): one victory.', '图卢兹之战败倭马亚（721年），其在高卢首次大败，后败于加龙河（732年）：一胜而已。', 'D1', 'one')})
P('P02076-02', *AUTO, cells={'econ': DEFP, 'mil': ('D', 'The southern Picts paid tribute to Northumbria until Nechtansmere (685): survived under a patron.', '南部皮克特人向诺森布里亚纳贡，至内克坦斯米尔（685年）：依附而存。', 'D9', 'lab')})
P('P02076-03', *AUTO, cells={
  'mil': ('B', "Destroyed Ecgfrith's army at Nechtansmere (685) and freed Pictland: one victory and its fruits.", '内克坦斯米尔（685年）歼埃格弗里斯之军，使皮克特独立：一胜及其所得。', 'D1', 'one')})
P('P02076-04', '0 0 0 0 +', 'Integration: Óengus held Dál Riata after 741; the other tests ordinary: one strong test.', '整合：741年后恩古斯据有达尔里阿达；余项一般：仅一项为强。', {
  'mil': ('B', 'Óengus conquered Dál Riata (741) and fought Strathclyde and Northumbria: hegemony among its neighbours.', '恩古斯征服达尔里阿达（741年），战斯特拉斯克莱德与诺森布里亚：称雄邻近。', 'D1', 'peer')})

# ================================================================ THE REST, BY RULE (Governance cells other than C)
Q('P00299-03', '- 0 0 - -', 'Order, Succession and Integration weak: the Yellow and Black factions raised rival khagans until the Karluks took Suyab (766).', '秩序、更替与整合皆弱：黄、黑二姓各立可汗，至葛逻禄取碎叶（766年）。')
Q('P00143-07', '- - 0 - -', 'Order, Administration, Succession and Integration weak: Boksin killed Dochim and was killed by Buyeo Pung, at war with Tang and Silla.', '秩序、行政、更替与整合皆弱：鬼室福信杀道琛，又为扶余丰所杀，与唐、新罗交战。')
Q('P00294-06', '- 0 0 - -', 'Order, Succession and Integration weak: khagans murdered in turn, a usurper (741), and the Basmyls, Uyghurs and Karluks rising.', '秩序、更替与整合皆弱：可汗相继被弑，篡位者（741年），拔悉密、回纥与葛逻禄并起。')
Q('P00298-05', '+ + 0 0 0', 'Order: a reign of 56 years without revolt; Administration: three departments, six ministries and five capitals; the other tests ordinary.', '秩序：在位五十六年无叛；行政：三省六部与五京；余项一般。')
Q('P00307-04', '0 0 0 0 +', 'Integration: the Six Zhao united under Piluoge (738); the other tests ordinary: one strong test.', '整合：皮逻阁统一六诏（738年）；余项一般：仅一项为强。')
Q('P00308-04', '0 0 + - 0', "Law: Tun Bagha's new laws (780); Succession weak: Tun Bagha killed Bögü (779) and was himself murdered (789).", '法令：顿莫贺之新法（780年）；更替为弱：顿莫贺弑牟羽（779年），后亦被弑（789年）。')
Q('P00315-01', '- - 0 - -', 'Order, Administration, Succession and Integration weak: An Lushan, An Qingxu and Shi Siming were each killed by a son or rival.', '秩序、行政、更替与整合皆弱：安禄山、安庆绪、史思明皆为子或部将所杀。')
Q('P00366-02', '- 0 0 - 0', 'Order and Succession weak: governors killed by their officers (768, 772) and Zhu Tao ousted his brother.', '秩序与更替为弱：节度使为部将所杀（768、772年），朱滔逐其兄。')
Q('P01505-01', '- 0 0 - 0', 'Order and Succession weak: two governors expelled by their own troops and a mutiny (795).', '秩序与更替为弱：两任节度使为本军所逐，795年兵变。')
Q('P00176-12', '- 0 0 - 0', 'Order and Succession weak: seven emperors in 22 years, deposed and mutilated in coups.', '秩序与更替为弱：二十二年七易皇帝，皆以政变废黜残害。')
Q('P00207-12', '- - 0 - -', 'Order, Administration, Succession and Integration weak: rival kings in a realm falling to the Umayyads.', '秩序、行政、更替与整合皆弱：对立诸王，国土为倭马亚所吞。')
Q('P00257-08', '0 0 + 0 +', "Law: Liutprand's 153 laws (713-735); Integration: Spoleto and Benevento brought under the king (739-742).", '法令：利乌特普兰德153条法令（713—735年）；整合：斯波莱托、贝内文托归王（739—742年）')
Q('P00260-08', '0 0 0 - 0', 'Succession weak: the usurper Audelais (732) and dukes imposed by Liutprand; the other tests ordinary.', '更替为弱：篡位者奥德莱斯（732年）与利乌特普兰德所立之公爵；余项一般。')
Q('P00260-11', '0 0 + 0 0', "Law: Arechis' princely capitularies; the other tests ordinary: one strong test.", '法令：阿雷基斯之亲王法令；余项一般：仅一项为强。')
Q('P00297-05', '- 0 0 - 0', 'Order and Succession weak: the doge killed (737) and annual military governors amid civil strife.', '秩序与更替为弱：总督被杀（737年），内乱中岁易军事长官。')
Q('P01584-01', '+ 0 0 0 0', 'Order: Queen Shima\'s strict rule, "nothing dropped on the road was picked up" (Xin Tangshu); the other tests ordinary.', '秩序：悉莫女王治严，“道不拾遗”（《新唐书》）；余项一般。')
Q('P00271-05', '0 + 0 0 0', 'Administration: new high offices and the capital Parihasapura (Kalhana); the other tests ordinary: one strong test.', '行政：新设诸要职，建都帕里哈萨普拉（卡尔哈纳）；余项一般：仅一项为强。')
Q('P00275-02', '0 + 0 0 0', 'Administration: four provinces under governors (Chachnama); the other tests ordinary: one strong test.', '行政：四省置总督（《查赫史》）；余项一般：仅一项为强。')
Q('P01699-01', '0 + 0 0 0', 'Administration: mandalas and vishayas named in the grants, and an era of its own; the other tests ordinary.', '行政：赐地铭文载曼荼罗与毗沙耶诸级，自有纪年；余项一般。')
Q('P00235-02', '0 + + 0 0', "Administration: shires and ealdormen; Law: Ine's code (c. 694); the other tests ordinary.", '行政：郡与郡长；法令：伊尼法典（约694年）；余项一般。')
Q('P00217-04', '- 0 0 0 0', 'Order weak: a revolt kingship that drove out the archbishop, overrun in two years; the other tests untested.', '秩序为弱：叛乱所立之王，逐大主教，两年即覆；余项未经检验。')
Q('P00259-03', '- 0 0 0 0', 'Order weak: a revolt kingship put down by Coenwulf; the other tests untested.', '秩序为弱：叛乱所立之王，为科恩伍尔夫所平；余项未经检验。')
REST_CELLS = {
 'P01502-01': {'soc': ('C', "Severe rule silenced the streets and dissenters' families were killed: repression; no famine or death toll of about a tenth.", '严刑使道路以目，异议者族诛：属镇压；未见饥荒或约十分之一人口死亡。', 'D10', 'rep')},
 'P01505-01': {'soc': ('C', 'Mutineers killed and plundered thousands (795): far below a tenth of 1.5 million; no famine recorded.', '乱兵杀掠数千人（795年）：远低于一百五十万人之十分之一；未见饥荒。', 'D10', 'livd')},
}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())

# ================================================================ APPLY
for sid, cit, url, note in SOURCES:
    d.add_source(sid, cit, url, TODAY, note)


def rule(tests, sid=''):
    t = tests.split(); tot = sum({'+': 1, '0': 0, '-': -1}[c] for c in t); weak = t.count('-')
    if sid in NAMEONLY: return 'D', tot
    if tot >= 4 and weak == 0: return 'A', tot
    if tot >= 2 and t[0] != '-': return 'B', tot
    if t[0] == '-' and tot <= -2: return 'D', tot
    return 'C', tot


# ---------------- D8 Mutal: split at 810 (G4.6; S401 D4 a)
MU_SRC = 'enwiki;tikal_810'
d.set_phase('P00151-05', source=MU_SRC, reason='G4.6 split at 810 (S403 D8 a)', end=810,
            note_en="From Jasaw Chan K'awiil I (682): the victory over Calakmul (695), the great temples and Yik'in Chan K'awiil's conquests (743-744), until Stela 24 (810), after which building stopped and no monument was raised until 869.",
            note_zh='自哈萨乌·昌·卡维尔一世（682年）起：胜卡拉克穆尔（695年），诸大神庙，伊金·昌·卡维尔之征服（743—744年），至24号石碑（810年）止；此后营建中辍，至869年无纪念碑。')
row = {c: '' for c in d.cols['phases']}
row.update({'phase_id': d.next_phase_id('P00151'), 'polity_id': 'P00151', 'start': '810', 'end': '869',
            'name_en': 'The hiatus and the end of the dynasty', 'name_zh': '纪念碑中断与王朝之终',
            'note_en': 'From the end of building after Stela 24 (810) and the drought of about 810: the hiatus without monuments and the falling population after about 830, until Stela 11 of Jasaw Chan K\'awiil II (869), the last monument.',
            'note_zh': '自24号石碑（810年）后营建中辍与约810年之旱灾起：无纪念碑之断碑期，约830年后人口锐减，至哈萨乌·昌·卡维尔二世之11号石碑（869年），最后之纪念碑止。'})
d.t['phases'].append(row); d._touch('phases')
d._note('add_phase', row['phase_id'], f'{d.label("P00151")}: 810–869 The hiatus and the end of the dynasty (G4.6 split, {SES})', MU_SRC)
MU_NEW = row['phase_id']
d.set_measure(MU_NEW, source=MU_SRC, reason='new phase (S403 D8 a)',
    area_kkm2='15', area_year='810', area_method='estimate', area_source='tikal_810', area_certainty='disputed',
    population_m='0.4', population_year='830', population_method='estimate', population_source='tikal_810', population_certainty='disputed',
    note_en='Area: about 15 thousand km² (the kingdom after its eighth-century conquests were lost; rough estimate). Population: about 0.4 million at its peak about 830, before the sharp fall (enwiki Tikal; rough estimate). V29: checked against P02055-01 (another polity with the same rough figures).',
    note_zh='面积：约15千平方公里（八世纪所征服之地丧失后之王国；粗略估计）。人口：约830年高峰时约0.4百万，此后锐减（英文维基“蒂卡尔”；粗略估计）。V29：已与P02055-01核对（另一政体之同一粗略估计）。')

# This part of E04 = phases with their mid-year from 650 up to, not including, 800 (Mutal by its old years)
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
MID = {'P00151-05': (682 + 869) / 2}   # the split phase keeps its place in the scope
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and p['phase_id'] != MU_NEW and 650 <= MID.get(p['phase_id'], (int(p['start']) + int(p['end'])) / 2) < 800
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1'))
assert len(SCOPE) == 226, len(SCOPE)
assert len(FIRST) == 94, len(FIRST)
FS = {r['phase_id'] for r in __import__('csv').DictReader(open(os.path.join('..', 'notes', 'review', 'S401-M1d-first-set.csv'), encoding='utf-8-sig')) if r['first_set'] == 'True'}
assert set(FIRST) == (FS & set(SCOPE)), (sorted(set(FIRST) - FS), sorted((FS & set(SCOPE)) - set(FIRST)))
assert RUNGS <= set(FIRST)
assert not (set(FIRST) & set(REST))
assert (set(FIRST) | set(REST)) <= set(SCOPE), sorted((set(FIRST) | set(REST)) - set(SCOPE))
ratings = {r['scope_id']: dict(r) for r in d.t['ratings']}
log = []
for sid in SCOPE:
    first = sid in FIRST
    tests, gov_en, gov_zh, cells, srcs = FIRST[sid] if first else REST.get(sid, ('', '', '', {}, ()))
    old = ratings[sid]
    assert old['rubric_version'] not in ('4.0', '4.1'), (sid, 'already on', old['rubric_version'])
    f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    en_parts = [f'{SES} {PART} (rubric {RUBRIC}): ' + ('first set, all six dimensions read against the E04 rungs (Tang 705-755, the Umayyads 692-724, Byzantium 963-1025, Srivijaya, Tibet, Francia, Silla, Japan, Mutal, Mercia).' if first else
                'read by rule (no A or S, outside the top 30, no label fault): Governance on the five tests, wording to the world frame; other cells kept.')]
    zh_parts = [f'{SES} {PART}（评分标准{RUBRIC}）：' + ('第一组，六项维度均对照E04阶梯判读。' if first else
                '按规则处理（无A、S，不在前三十，无标签问题）：治理依五项检验，措辞改为世界参照；余项维持。')]
    if sid in RUNGS:
        en_parts.append('Ladder rung of E04: a cell that differs from the ladder is listed for the M1d close (D11).'); zh_parts.append('E04阶梯之一级：与阶梯不同之格列入M1d收尾（D11）。')
    if sid == 'P00151-05':
        en_parts.append('Phase re-cut to 682-810 by the G4.6 split at 810 (D8 a).'); zh_parts.append('依G4.6于810年拆分，本阶段改为682—810年（D8 a）。')
    done = set()
    for dim, (grade, l_en, l_zh, dn, rkey) in cells.items():
        r_en, r_zh = RS[rkey]
        a = old[dim]
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = grade, l_en, l_zh
        g_en, g_zh = DN[dim]
        if a != grade:
            en_parts.append(f'Changed {g_en} {a}->{grade} ({dn} a): {r_en}')
            zh_parts.append(f'改{g_zh}{a}->{grade}（{dn} a）：{r_zh}')
        else:
            assert old[f'{dim}_why_en'] != l_en, (sid, dim, 'line unchanged')
            en_parts.append(f'{g_en} {grade} kept, line re-worded ({dn} a): {r_en}')
            zh_parts.append(f'{g_zh}{grade}维持，理由改写（{dn} a）：{r_zh}')
        log.append((sid, dim, a, grade, dn, 'first' if first else 'rest'))
        done.add(dim)
    for dim in DIMS:
        if dim in done or dim == 'gov':
            continue
        new_line = reword(dim, old[f'{dim}_why_en']) if old[dim] == 'C' else None
        if old[dim] != 'C' and WIDE.search(old[f'{dim}_why_en']):
            MISS.append(('non-C ' + sid + ' ' + dim, old[f'{dim}_why_en']))
        if new_line:
            n_en, n_zh = new_line
            f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = n_en, n_zh
            en_parts.append(f'{DN[dim][0]} C kept, line re-worded (D9 a): {RS["reg"][0]}')
            zh_parts.append(f'{DN[dim][1]}C维持，理由改写（D9 a）：{RS["reg"][1]}')
            log.append((sid, dim, 'C', 'C', 'D9', 'rule'))
    a = old['gov']
    dn = 'D5' if first else 'D10'
    if tests:
        grade, tot = rule(tests, sid)
        f['gov'], f['gov_why_en'], f['gov_why_zh'] = grade, gov_en, gov_zh
    elif TESTS.search(old['gov_why_en']):
        grade, tot, tests = a, None, ''
    else:
        if a != 'C':
            MISS.append(('gov needs tests ' + sid, a + ' ' + old['gov_why_en'])); grade = a
        tests, grade, tot = '0 0 0 0 0', 'C', 0
        o_en, o_zh = old['gov_why_en'], old['gov_why_zh']
        if o_en in GOVC:
            f['gov_why_en'], f['gov_why_zh'] = GOVC[o_en]
        elif o_en.startswith('Limited evidence; '):
            f['gov_why_en'] = 'Limited evidence; no test can be read (G5): ' + o_en[len('Limited evidence; '):]
            f['gov_why_zh'] = '证据有限；五项无从判读（G5）：' + o_zh.split('；', 1)[1]
        else:
            f['gov_why_en'] = 'Tests ordinary on balance: ' + o_en
            f['gov_why_zh'] = '五项大体一般：' + o_zh
    if tests:
        t = tests.split()
        en_parts.append('Governance tests ' + ' '.join(f'{k}{v}' for k, v in zip('OALSI', t)) +
                        f' (+ strong, 0 ordinary, - weak; total {tot:+d}) -> {grade} by G8.3.'.replace('total +0', 'total 0'))
        zh_parts.append('治理五项 ' + ' '.join(f'{ZT[k]}{v}' for k, v in zip('OALSI', t)) + f'（+强、0一般、-弱；合计{tot:+d}），按G8.3为{grade}。'.replace('合计+0', '合计0'))
        if a != grade:
            en_parts.append(f'Changed Gov {a}->{grade} ({dn} a): {RS["tests"][0]}')
            zh_parts.append(f'改治理{a}->{grade}（{dn} a）：{RS["tests"][1]}')
        else:
            en_parts.append(f'Gov {grade} kept, line in the five-test form ({dn} a, G7).')
            zh_parts.append(f'治理{grade}维持，理由改为五项检验式（{dn} a，G7）。')
        log.append((sid, 'gov', a, grade, dn, 'first' if first else 'rest'))
    src = 'enwiki' + ''.join(';' + s for s in srcs)
    en_parts.append(f'Source: {src}.'); zh_parts.append(f'来源：{src}。')
    for dim in DIMS:
        if len(f[f'{dim}_why_en'].split()) > 25 or len(f[f'{dim}_why_zh']) > 50:
            MISS.append(('LEN ' + sid + ' ' + dim, f"{len(f[f'{dim}_why_en'].split())}w {len(f[f'{dim}_why_zh'])}c {f[f'{dim}_why_en']} | {f[f'{dim}_why_zh']}"))
        assert f[f'{dim}_why_en'] and f[f'{dim}_why_zh'], (sid, dim)
    note_en, note_zh = ' '.join(en_parts), ''.join(zh_parts)
    if old['note_en']: note_en = old['note_en'] + ' ' + note_en
    if old['note_zh']: note_zh = old['note_zh'] + note_zh
    f['note_en'], f['note_zh'] = note_en, note_zh
    if DRY:
        continue
    d.set_rating(sid, source=src, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    for q in ('dur', 'area', 'pop'):
        assert new[q] == old[q] or (sid == 'P00151-05' and q == 'dur'), (sid, q, old[q], new[q])

# ---------------- the new Mutal phase (D8 a)
MU_CELLS = {
 'econ': ('C', 'Limited evidence; the farms of a shrinking city, with no sign of wealth above the ordinary.', '证据有限；渐衰之城之农耕，无高于一般之财富迹象。'),
 'mil': ('C', 'No campaign is recorded after 810; the conquered towns were lost.', '810年后未见战事记载；所征服之城镇丧失。'),
 'cult': ('C', 'No monument between Stela 24 (810) and Stela 11 (869), the last.', '24号石碑（810年）至最后之11号石碑（869年）间无纪念碑。'),
 'tech': ('C', *MAYT),
 'gov': ('C', 'Limited evidence; no test can be read (G5): no royal text between 810 and 869.', '证据有限；五项无从判读（G5）：810至869年无王室铭文。'),
 'soc': ('C', 'Limited evidence; a drought of about 810 and a falling population, with no death toll recorded.', '证据有限；约810年之旱灾与人口下降，无死亡数字记载。'),
}
if not DRY:
    f = {}
    for dim, (g, e, z) in MU_CELLS.items():
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = g, e, z
        assert len(e.split()) <= 25 and len(z) <= 50, (dim, e, z)
    f['note_en'] = (f'{SES} {PART} (rubric {RUBRIC}): new phase from the G4.6 split of Mutal at 810 (D8 a); '
                    'all six dimensions read. Governance tests O0 A0 L0 S0 I0 (total 0) -> C by G8.3 (G5). Source: enwiki;tikal_810.')
    f['note_zh'] = (f'{SES} {PART}（评分标准{RUBRIC}）：依G4.6于810年拆分穆塔尔所生之新阶段（D8 a）；六项维度均判读。'
                    '治理五项 秩0 行0 法0 更0 整0（合计0），按G8.3为C（G5）。来源：enwiki;tikal_810。')
    d.set_rating(MU_NEW, source='enwiki;tikal_810', rubric_version=RUBRIC, prompt_version='rating-v1',
                 method='ai_assisted', rated_on=TODAY, **f)
    for dim in DIMS:
        log.append((MU_NEW, dim, '', MU_CELLS[dim][0], 'D8', 'new'))

if MISS:
    print('MISSES:'); [print('  ', *m) for m in MISS]
    if not DRY:
        raise SystemExit('fix the misses first')
ch = [x for x in log if x[2] != x[3] and x[4] != 'D8']
print(f'{SES}: {len(SCOPE)} rows rewritten (+1 new phase); {len(log)} cells re-read or re-worded; {len(ch)} grade changes')
for sid, dim, a, b, dn, kind in ch:
    print(f'  {sid} {dim}: {a} -> {b}  ({dn}, {kind})')
if not DRY:
    d.save()
