"""S406 — Stage M1d-5: re-grade of the phases with their mid-year from 1000 up to, not including, 1075 (ladder era
E05, first session) under rubric v4.1.

Scope (roadmap Stage M1, M1d; S401 D0-D4 a). 230 phases have their mid-year from 1000 to 1074, none on 4.x; anchor 3
(Northern Song 997-1100) is left for the M1d close (S401 D3), so 229 rows are rewritten. First set, all six dimensions
read: 44 phases (S401 list), two of them ladder rungs (the Cholas 985-1044, Ghana 990-1076). The other 185 follow by
rule. Every touched row records rubric 4.1 and a note naming the session, the Governance tests and the G8.3 result,
each changed or re-worded cell with its decision and reason, and the source keys (Xuhui's standing instruction, S379).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S406-M1d5-1000-1074.md):
  D1  Military, the A test: A kept for the Ghaznavids 998-1040, Liao under Shengzong, the Cholas 985-1044 (rung) and the
      Seljuks 1055-1072; A->B for first among neighbours (Poland, the Cholas 1044-1070, the Kalachuris, Cnut, the
      Almoravids, Robert Guiscard).
  D2  Economy: A kept with a named comparison (the Cholas (2), Srivijaya 990-1025, Byzantium 1025-1059); the Fatimids
      1021-1074 B->A; A->B for the Ghaznavids (booty), Cambodia (ladder), England 1042-1066 and the Almoravids.
  D3  Culture: A kept for the Cholas 985-1044, the Ghaznavids, the Palas, Byzantium 1025-1059 and the Fatimids
      1021-1074; A->B (12) for one court, monument group or work, or forms read within their own land (Japan among
      them); received forms to C.
  D4  Technology: the Cholas 985-1044 A->B (ladder); B->C for buildings, military arms and received techniques.
  D5  Governance, first set: every line in the five-test form, grade by G8.3.
  D6  Social welfare: B needs a livelihood fact (G9.3); the Fatimids 1021-1074 D kept (the famine of 1065-1072).
  D7  The rungs: the Cholas 985-1044 to the ladder (A A A B A B); Ghana 990-1076 to the ladder (B B C C B C).
  D8  Long phases: no split; a "Long phase:" note for Sicán 900-1100.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (185 phases): Governance on the five tests where not C; Social welfare D without famine or a
      death toll of about a tenth -> C; Economy D without a breakdown -> C; Technology B on buildings, arms or received
      techniques -> C; rows record rubric 4.1.
  D11 Versions and what waits (documents only).
Run from the repo root:  python changes/S406_M1d5_1000_1074.py   then  python scripts/validate.py
"""

import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S406'
PART = 'M1d-5'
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
# ---------------------------------------------------------------- S404 additions
RS.update({
 'long': ('no datable turning point inside the phase: kept whole with its "Long phase:" note and graded on most of its years (G4.6; D8 a).',
          '阶段内无可定年之转折：保留原阶段并附“长阶段：”备注，按多数年份评定（G4.6；D8 a）。'),
 'ladE': ("read against the ladder's E04 rungs: below the era's leaders in this dimension (G1, rubric §6).", '对照E04阶梯重读：此维度不及当世领先者（G1、§6）。'),
 'rung': ("an open rung read to the ladder's grade (S393 D8; D7 a).", '开放阶梯按阶梯等级判读（S393 D8；D7 a）。'),
 'law': ('a law code is Governance (Law); it counts in Culture only where taken up beyond the polity (G3.1).', '法典计入治理（法令）；唯为他邦所采用者方计入文化（G3.1）。'),
 'vass': ('vassal courts lie outside its own territory and do not count in the tests (G8.1).', '属邦之廷不在自有领土之内，不计入各项检验（G8.1）。'),
 'attr': ('credited to the polity where the work was made, not to a related dynasty or a founder from outside (G3).', '归于成就所在之政权，不归于同宗王朝或外来之创建者（G3）。'),
})
SOURCES = [
 ('theodora_reserve', 'enwiki "Theodora (wife of Theophilos)" and "Theophilos (emperor)" (read through search extracts, S404)',
  'https://en.wikipedia.org/wiki/Theodora_(wife_of_Theophilos)',
  'Regent 842-856: by 856 the empire had the upper hand over Bulgaria and the Abbasids and the Peloponnese Slavs paid tribute, all without decreasing the imperial gold reserve; most of Sicily lost and Crete not retaken. Source for S404 D2 (Byzantium 820-867 Economy A).'),
 ('tang_late_trade', 'Encyclopaedia Britannica, "China: Population movements" (the late Tang); enwiki "Salt Commission" (read through search extracts, S404)',
  'https://www.britannica.com/place/China/Population-movements',
  'The 8th and 9th centuries a period of growth: from 763 to the mid-9th century grain shipped north from the lower Yangzi and Huai as tax; the state taxed commerce, transit and sales; the great salt dealers, tea merchants and city bankers; Arab trading communities at Yangzhou and Guangzhou; salt over half the revenue by 779. Source for S404 D2 (Tang 835-875 Economy A).'),
 ('preslav_cyrillic', 'enwiki "Preslav Literary School", "Early Cyrillic alphabet" and "Old Church Slavonic" (read through search extracts, S404)',
  'https://en.wikipedia.org/wiki/Preslav_Literary_School',
  'The school, founded by Boris I in 886 and moved to Preslav by Simeon in 893, developed the Cyrillic script, which superseded Glagolitic as official in Bulgaria in 893; Old Church Slavonic spread to Croatia, Serbia, Bohemia, Lesser Poland and the principalities of Rus\'. Source for S404 D3 (Bulgaria under Simeon Culture A).'),
]
RUNGS = {'P00314-02'}
ANCHORS = {'P00313-02'}
LONGNOTE = {
 'P01593-01': ('Long phase: the kings of Haripuñjaya are known from chronicles written centuries later, with no datable turning point between the foundation and the Khmer wars of about 1000. ',
               '长阶段：哈里奔猜诸王仅见于数百年后所撰之编年史，自建国至约1000年之高棉战争间无可定年之转折。'),
 'P02410-01': ('Long phase: the expansion and the decline of Wari are dated by radiocarbon only, with no datable turning point inside the four centuries. ',
               '长阶段：瓦里之扩张与衰落仅以放射性碳测年，四百年间无可定年之转折。'),
 'P02411-01': ('Long phase: the growth and the decline of Tiwanaku are dated by radiocarbon only, with no datable turning point inside the four centuries. ',
               '长阶段：蒂瓦纳库之兴衰仅以放射性碳测年，四百年间无可定年之转折。'),
}
RULES.update({
 ('tech', 'The usual technology of its region and time.'): NOADV,
 ('tech', 'The usual technology of its region.'): NOADV,
 ('tech', 'The standard technology of the region.'): NOADV,
 ('soc', 'Limited evidence; ordinary for the region.'): NOEV,
 ('soc', 'Limited evidence; ordinary for its region.'): NOEV,
 ('soc', 'Ordinary for the region and period.'): ORD,
 ('cult', 'Limited evidence; ordinary for its region.'): NOEV,
 ('econ', 'Limited evidence; ordinary for its region.'): NOEV,
 ('mil', 'Limited evidence; ordinary for its region.'): ('Limited evidence; no campaign of its own recorded.', '证据有限；未见自身之战事记载。'),
 ('econ', 'Limited evidence; ordinary for its region and time.'): NOEV,
 ('mil', 'Limited evidence; ordinary for its region and time.'): ('Limited evidence; no campaign of its own recorded.', '证据有限；未见自身之战事记载。'),
})
GOVC['Limited evidence; ordinary for its region and time.'] = ("Limited evidence; no test can be read (G5): known from its neighbours' annals only.", '证据有限；五项无从判读（G5）：仅见于邻国编年史。')
GOVC['Limited evidence; ordinary for its region.'] = ("Limited evidence; no test can be read (G5): known from Chinese records only.", '证据有限；五项无从判读（G5）：仅见于汉文记载。')

# ---------------------------------------------------------------- S405 additions
RS.update({
 'long': ('no datable turning point inside the phase: kept whole with its "Long phase:" note and graded on most of its years (G4.6; D8 a).',
          '阶段内无可定年之转折：保留原阶段并附“长阶段：”备注，按多数年份评定（G4.6；D8 a）。'),
 'rung': ("an open rung read to the ladder's grade (S393 D8; D7 a).", '开放阶梯按阶梯等级判读（S393 D8；D7 a）。'),
 'famine': ('chronic famine from the low Niles of 963-968 is D in Social welfare (G9.3) and a breakdown in Economy (§4.1 D).',
            '963至968年尼罗河低水所致之长期饥荒：民生为D（G9.3），经济为崩坏（§4.1 D）。'),
})
SOURCES = [
 ('samanid_dirhams', 'R. K. Kovalev, "Dirham mint output of Samanid Samarqand and its connection to the beginnings of trade with northern Europe (10th century)", Histoire & mesure 17 (2002); D. Adamczyk, "Crafts, coins, trade 900-1300" (Routledge); National Museums Scotland, "Storr Rock Viking hoard" (read through search extracts, S405)',
  'https://core.ac.uk/download/224246464.pdf',
  'More than 75 per cent of the dirham hoards of northern Europe were buried in the tenth century, overwhelmingly of Samanid dirhams; Noonan estimated some 125 million Samanid dirhams imported in that century; Samarqand minted most intensely from the 910s to the mid-920s, and output fell sharply after the 940s. Source for S405 D2 (the Samanids 900-943 Economy A; 943-976 B).'),
 ('ibn_killis_diwans', 'enwiki "Ya\'qub ibn Killis" and "Vizier (Fatimid Caliphate)"; Encyclopedia.com, "Fatimid dynasty" (read through search extracts, S405)',
  'https://en.wikipedia.org/wiki/Ya%27qub_ibn_Killis',
  'After the conquest of 969 Ibn Killis was put in charge of the economy and regularised the state finances; vizier from about 979 to 991; he set up a centralised revenue collection and administration through diwans that lasted through the rest of Fatimid rule. Source for S405 D7 (the Fatimid rung 969-1021, Governance: Administration strong).'),
 ('hungarian_raids', 'enwiki "Hungarian invasions of Europe" and "Hungarian conquest of the Carpathian Basin" (read through search extracts, S405)',
  'https://en.wikipedia.org/wiki/Hungarian_invasions_of_Europe',
  'Between 899 and 970 some 47 campaigns are counted (38 to the west, 9 to the east), 8 unsuccessful (901, 913, 933, 943, 948, 951, 955, 970); European rulers paid tribute to the Hungarians and hired Hungarian warriors; Pressburg (907) secured the Carpathian Basin; the western raids ended at Lechfeld (955). Source for S405 D1 (Hungary 895-955 Military A).'),
 ('egypt_famine_963', 'enwiki "Fatimid conquest of Egypt" and "List of famines"; Cambridge, Daftary, "The Isma\'ilis" ch. on the Fatimid conquest (read through search extracts, S405)',
  'https://en.wikipedia.org/wiki/Fatimid_conquest_of_Egypt',
  'By the 960s the Ikhshidid regime faced foreign raids and a severe famine (963-968), compounded by the death of Kafur in 968 and infighting in Fustat; the country "had suffered heavily from famines" before Jawhar entered Fustat on 1 July 969. Source for S405 D2, D6 (the Ikhshidids 966-969 Economy and Social welfare D).'),
 ('dong_yuan_southern', 'enwiki "Dong Yuan"; Encyclopaedia Britannica, "Mansions in the Mountains"; The Metropolitan Museum of Art, "Riverbank", attributed to Dong Yuan (read through search extracts, S405)',
  'https://en.wikipedia.org/wiki/Dong_Yuan',
  'Dong Yuan (active 930s-960s), an official of the Southern Tang court at Nanjing, founded with his pupil Juran the southern (Jiangnan) style of landscape painting, whose manner became the standard of Chinese brush painting for the next nine centuries. Source for S405 D3 (Southern Tang 937-958 Culture A).'),
 ('hakam_library', 'Encyclopaedia Britannica, "al-Hakam II" and "Mosque-Cathedral of Córdoba"; enwiki "Al-Hakam II" and "Al-Zahrawi" (read through search extracts, S405)',
  'https://www.britannica.com/biography/al-Hakam-II',
  "Al-Hakam II (961-976) gathered a library reported at 400,000 catalogued volumes (the catalogue alone 44 volumes), founded 27 free schools in Córdoba and drew scholars from the east; the surgeon al-Zahrawi was active at his court; Madinat al-Zahra was built up under him. Source for S405 D3, D4 (Córdoba 929-976 Culture A, Technology B)."),
]
RUNGS = {'P00176-17', 'P00385-06'}
ANCHORS = set()
RUNGTXT = ('first set, all six dimensions read against the E04 rungs (Tang 705-755, the Abbasids 809-861, Byzantium 963-1025, '
           'the Fatimids 969-1021, the Rashtrakutas 814-939, Francia, Mutal).')
LONGSET = {'P02443-01'}       # S401 D4 split candidate (Chichen Itza 869-1100), kept whole (D8 a)
LONGNOTE = {
 'P01591-01': ('Long phase: the Pyinsa kings are known only from Arakanese chronicles written centuries later, with no datable turning point inside the period. ',
               '长阶段：宾萨诸王仅见于数百年后所撰之若开编年史，期间无可定年之转折。'),
}
RULES.update({
 ('tech', 'The standard technology of its region and time.'): NOADV,
 ('cult', 'Ordinary output in the Arabic-Islamic tradition.'): CULC,
 ('soc', 'Ordinary for the medieval Near East.'): ORD,
 ('soc', 'Ordinary for the medieval Caucasus.'): ORD,
 ('cult', 'Churches and monasteries in the regional style.'): CULC,
 ('econ', "Gorgan's trade with the steppe and Tabaristan's produce."): ("Gorgan's caravan trade with the herders of the north and Tabaristan's farm produce.", '戈尔甘与北方牧人之商队贸易及塔巴里斯坦之农产。'),
 ('tech', 'Mounted archery of the steppe with oasis crafts.'): ('Mounted archery and oasis crafts' + TK, '骑射与绿洲工艺' + TKZ),
})
WIDE = re.compile(WIDE.pattern + r'|medieval Caucasus|regional style|Arabic-Islamic tradition', re.I)


# ---------------------------------------------------------------- S406 additions
RS.update({
 'long': ('no datable turning point inside the phase: kept whole with its "Long phase:" note and graded on most of its years (G4.6; D8 a).',
          '阶段内无可定年之转折：保留原阶段并附“长阶段：”备注，按多数年份评定（G4.6；D8 a）。'),
 'rung': ("a rung read to the ladder's grade (S393 D8; D7 a).", '阶梯之一级按阶梯等级判读（S393 D8；D7 a）。'),
 'local': ('forms read within their own land, not taken up by other peoples across a macro-region (A test, 2; §4.3 A).',
           '其文化形式影响限于本土，未为一大区域内其他民族所接受（A的检验第2项；§4.3 A）。'),
 'shidda': ('deaths from the famine and plague of 1065-1072 reached about a tenth or more of the people (G9.2); a breakdown inside the phase.',
            '1065至1072年饥荒与瘟疫致死约十分之一以上人口（G9.2）；本阶段内之崩坏。'),
 'booty': ('booty is not productivity or trade (§4.1); the A test is not met.', '掳掠所得非生产或贸易（§4.1）；未达A的检验。'),
 'raise': ("re-read against the world of the phase's years: it stood with the leaders for most of them (G1, at every grade; G4.1).",
           '以本阶段年代之世界重读：多数年份与领先者并列（G1，各等级皆然；G4.1）。'),
 'ladE5': ("read against the ladder's E05 rungs: below the era's leaders in this dimension (G1, rubric §6).", '对照E05阶梯重读：此维度不及当世领先者（G1、§6）。'),
})
SOURCES = [
 ('ennayiram_college', 'Rajendra I\'s Ennayiram inscription (c. 1023-1025) and Virarajendra\'s Tirumukkudal inscription (1069), after S. R. Balasubrahmanyam, Middle Chola Temples (1975), and Epigraphia Indica 21 no. 38 (read through search extracts, S406)',
  'https://www.wisdomlib.org/hinduism/book/middle-chola-temples/d/doc211923.html',
  'The Ennayiram record of Rajendra I sets out a Vedic college maintained by the village assembly with 340 students and its teachers and subjects; the Tirumukkudal record of Virarajendra (1069) endows a college with a hostel and a hospital. Source for S406 D6, D7 (the Cholas 985-1044 Social welfare B; 1044-1070 C: the hospital came at the end).'),
 ('mustansirite_hardship', 'enwiki "Mustansirite Hardship" and "Al-Mustansir Billah"; M. N. Siddiqi, "The Mustansirid crisis: a case of pandemics in Fatimid Egypt", Arab Journal for the Humanities (Kuwait) (read through search extracts, S406)',
  'https://en.wikipedia.org/wiki/Mustansirite_Hardship',
  'Low Niles from 1064, the Turkish-Sudanese regimental war from 1066 and a siege of Cairo brought a seven-year famine with plague (1064-1071); Fustat and other towns lost most of their people, and Ibn Iyas wrote that a third of Egypt perished (a modern estimate counts some 40,000 starved). Competent viziers (al-Jarjara\'i, al-Yazuri) ran the state in the first two decades of al-Mustansir. Source for S406 D2, D5, D6 (the Fatimids 1021-1074).'),
 ('fatimid_dawa_1050s', 'enwiki "Al-Mu\'ayyad fi\'l-Din al-Shirazi" and "Al-Mustansir Billah"; Institute of Ismaili Studies, "The mediaeval Ismailis of the Iranian lands" and "Sayyida Hurra" (read through search extracts, S406)',
  'https://en.wikipedia.org/wiki/Al-Mu%27ayyad_fi%27l-Din_al-Shirazi',
  'Al-Mu\'ayyad, chief missionary from about 1058 to 1078, trained da\'is at Cairo; Nasir-i Khusraw (in Cairo 1047) carried the mission to Khurasan and Badakhshan in Persian; the Sulayhids ruled Yemen for the Fatimid imam from 1047; Indian converts carried the faith to India. Source for S406 D3 (the Fatimids 1021-1074 Culture A).'),
 ('bakri_ghana', 'al-Bakri, Kitab al-masalik wa-l-mamalik (1068), in J. F. P. Hopkins and N. Levtzion, Corpus of Early Arabic Sources for West African History (Cambridge, 1981), pp. 78-87; Boston University African Studies Center, "Kingdom of Ghana" (read through search extracts, S406)',
  'https://jjcweb.jjay.cuny.edu/history/worldspring09/paperdemo/albakri.html',
  'The king levied one dinar on every donkey-load of salt brought in and two on every load sent out, and kept the gold nuggets; his interpreters, treasurer and most ministers were Muslims; he heard grievances against officials with the governor of the city before him; succession passed to his sister\'s son. Source for S406 D7 (the Ghana rung 990-1076).'),
 ('atisha_tibet_1042', 'The Metropolitan Museum of Art, "Tibet and India: Buddhist Traditions and Transformations" (2014) and "Portrait of the Indian monk Atisha"; enwiki "Atiśa" (read through search extracts, S406)',
  'https://www.metmuseum.org/toah/works-of-art/1993.479',
  'Atisha, abbot at Vikramashila in the Pala kingdom, travelled to western Tibet in 1042 at the invitation of the kings of Guge and taught in western and central Tibet; his pupil Dromtonpa founded the Kadampa school, and the north Indian Buddhist art of the 11th and 12th centuries was carried to Tibet. Source for S406 D3 (the Palas 977-1072 Culture A).'),
 ('biruni_nandana', 'A. C. Sparavigna, "The science of al-Biruni" (arXiv 1312.7288, 2013); MacTutor, "Al-Biruni" (read through search extracts, S406)',
  'https://arxiv.org/pdf/1312.7288',
  'Al-Biruni moved to Ghazni after the Ghaznavid conquest of Khwarazm (1017), travelled in India and measured the radius of the Earth from the dip of the horizon seen from a hill by the fort of Nandana, with a result close to the modern value; his works were dedicated to Mahmud and Mas\'ud. Source for S406 D4 (the Ghaznavids 998-1040 Technology B).'),
 ('cnut_geld_1018', 'Encyclopedia.com, "Cnut"; R. North, "From worse to better: the reign of Cnut the Great" (School of Advanced Study, 2016); enwiki "Cnut" (read through search extracts, S406)',
  'https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/cnut',
  'In 1018 Cnut raised £72,000 from the whole of England and £10,500 from London to pay off his fleet, and kept the regular annual geld; his law codes, drafted by Wulfstan on Edgar\'s, carried Anglo-Saxon law into the Norman period. Source for S406 D1, D2, D5 (England under Cnut).'),
 ('suryavarman_oath', 'enwiki "Suryavarman I"; Cambodianess, "A 1,000-year-old oath to a king of Angkor"; M. Vickery, "The reign of Suryavarman I and royal factionalism at Angkor", JSEAS 16 (1985) (read through search extracts, S406)',
  'https://en.wikipedia.org/wiki/Suryavarman_I',
  'Suryavarman I took the throne after a long war (c. 1002-1010), had some 4,000 officials swear an oath of allegiance at the royal palace (inscription K. 292, 1011), extended rule west to Lopburi and the Menam basin, and began the West Baray, 8 by 2.1 km. Source for S406 D2, D5 (Cambodia 1006-1080).'),
]
RUNGS = {'P00342-07', 'P00166-04'}
ANCHORS = {'P00426-02'}               # anchor 3, Northern Song 997-1100: left for the M1d close (S401 D3)
RUNGTXT = ('first set, all six dimensions read against the E05 rungs (Northern Song 997-1100, the Cholas 985-1044, '
           'the Fatimids 969-1021, the Seljuks 1072-1092, Ghana 990-1076) and the E04 rung of Byzantium 963-1025.')
LONGSET = set()
LONGNOTE = {
 'P02413-01': ('Long phase: Middle Sicán is dated by radiocarbon and archaeology only, with no datable turning point between the florescence of about 900 and the burning of Batán Grande. ',
               '长阶段：中期西坎仅凭放射性碳测年与考古断代，自约900年之兴盛至巴坦格兰德焚毁之间无可定年之转折。'),
}
RULES.update({
 ('soc', 'Ordinary for the region and era.'): ORD,
 ('tech', 'Medieval Islamic farming, irrigation and building of the period.'): ('Irrigated farming and brick and stone building' + TK, '灌溉农耕与砖石营建' + TKZ),
 ('tech', 'Medieval Maghrebi farming, irrigation and building.'): ('Irrigated farming and stone building' + TK, '灌溉农耕与石构营建' + TKZ),
 ('tech', 'The usual technology of medieval Western Europe.'): NOADV,
 ('tech', 'Standard arms, building and irrigation of the region.'): ('Arms, building and irrigation' + TK, '兵器、营建与灌溉' + TKZ),
 ('cult', 'Islamic learning in the regional style.'): ('Islamic learning in the common forms of its age; no work of note.', '伊斯兰学问循当世通行之式；无著名作品。'),
 ('tech', 'Limited evidence; temple masonry within the regional norm.'): ('Limited evidence; temple masonry' + TK, '证据有限；神庙石构' + TKZ),
 ('tech', 'Standard Sahelian iron, cavalry and earthen building of the period.'): ('Iron, horses and earthen building' + TK, '铁器、马匹与夯土营建' + TKZ),
 ('tech', 'Nile valley farming, iron and copper working of the period.'): ('Nile farming and iron and copper working' + TK, '尼罗河农耕与铁、铜加工' + TKZ),
})
WIDE = re.compile(WIDE.pattern + r'|region and era|Western Europe|regional norm', re.I)

# ================================================================ FIRST SET (44 phases)
TEMPLE5 = ('C', 'Stone temples are counted under Culture (G3.1): the ordinary toolkit of its age.', '石构神庙计入文化（G3.1）：当世通行技术。', 'D4', 'g31')
SOCNO = ('C', 'Limited evidence; no livelihood fact above or below the ordinary is recorded.', '证据有限；未见高于或低于一般之生计记载。', 'D6', 'liv')

# ---- Central Asia
P('P01367-01', '0 0 + 0 0', "Law: Ibrahim's justice and market rules at Samarkand; the other tests ordinary: one strong test.",
  '法令：易卜拉欣于撒马尔罕秉公执法、整饬市场；余项一般：仅一项为强。', {
  'econ': ('B', 'Samarkand and Bukhara minted silver and traded paper and textiles along the caravan routes: a rich regional trade centre.', '撒马尔罕与布哈拉铸银币，沿商路贩运纸与织物：区域富庶商贸中心。', 'D2', 'lab'),
  'cult': ('C', "Ibrahim's madrasa is one foundation; the Kutadgu Bilig was written for the eastern khans (G3).", '易卜拉欣之经学院为一处捐建；《福乐智慧》为东部可汗而作（G3）。', 'D3', 'attr'),
  'soc': ('B', "Ibrahim's endowed hospital and madrasa at Samarkand (1066): one ruler's foundation, B at most.", '易卜拉欣于撒马尔罕捐建医院与经学院（1066年）：一君之设施，至多B。', 'D6', 'lab')})
P('P00336-03', '0 0 0 0 0', 'Tests ordinary on balance: a senior and a junior khan shared the realm and their branches contested the appanages.',
  '五项大体一般：大汗与副汗分治，两支争夺封地。', {
  'econ': ('B', 'The caravan towns of Transoxiana and Kashgar, with their own dirhams in many mints: a rich regional trade centre.', '河中与喀什噶尔之商队城镇，诸多铸币所自铸迪拉姆：区域富庶商贸中心。', 'D2', 'lab'),
  'cult': ('B', 'Islam carried to Khotan and the Tarim after 1006; the great Turkic works came after 1042 (G4.2).', '1006年后伊斯兰教传入于阗与塔里木；突厥文名著出于1042年之后（G4.2）。', 'D3', 'g42')})
P('P01782-03', '0 0 0 0 0', "Tests ordinary on balance: a court and viziers at Gurganj; Ma'mun II's murder by his army (1017) ended the phase.",
  '五项大体一般：古尔甘奇之朝廷与维齐尔；马蒙二世为军队所弑（1017年）终结本阶段。', {
  'econ': ('B', 'Gurganj grew rich on the caravan trade with the herders of the north and with Rus.', '古尔甘奇以与北方牧人及罗斯之商队贸易致富。', 'D2', 'reg'),
  'cult': ('B', "Avicenna, al-Biruni and al-Masihi at the Gurganj court: one court (A test, 3).", '伊本·西那、比鲁尼与麦西希同在古尔甘奇宫廷：一廷而已（A的检验第3项）。', 'D3', 'one'),
  'tech': ('B', "Al-Biruni's and Abu Nasr Mansur's observations and trigonometry at Gurganj: science without a lasting lead (§4.4).", '比鲁尼与阿布·纳斯尔·曼苏尔于古尔甘奇之观测与三角学：科学而无持久优势（§4.4）。', 'D4', 'g31')})
P('P00433-05', '0 + 0 0 +', "Administration: Persian diwans under Maymandi; Integration: Khorasan, Khwarazm and the Punjab under appointed governors; the Seljuks took Khorasan only at the end.",
  '行政：迈曼迪主持波斯式诸迪万；整合：呼罗珊、花剌子模与旁遮普由委任总督治理；塞尔柱末年方取呼罗珊。', {
  'econ': ('B', 'Ghazna enriched by the plunder of Indian temples and Khorasan taxed: wealth by booty, not trade or production.', '掠夺印度神庙使加兹尼致富，兼征呼罗珊之税：财富出于掳掠，非贸易或生产。', 'D2', 'booty'),
  'mil': ('A', 'Seventeen Indian campaigns and rule from Ray to the Ganges plain: with Byzantium and Liao a first power of its years.', '十七次远征印度，统辖自雷伊至恒河平原：与拜占庭、辽并为当世一流强国。', 'D1', 'cmp'),
  'cult': ('A', "Firdawsi's Shahnameh, later read from Anatolia to India, al-Biruni's India and Unsuri's court: with Cairo and Constantinople a centre.", '菲尔多西《列王纪》后传诵于安纳托利亚至印度，兼《印度志》与温苏里：与开罗、君士坦丁堡并为中心。', 'D3', 'cmp'),
  'tech': ('B', "Al-Biruni measured the Earth's radius from a hill by Nandana and wrote the Mas'udic Canon: science without a lasting lead.", '比鲁尼于南达纳附近山上测地球半径，著《马苏德天文典》：科学而无持久优势。', 'D4', 'g31')}, srcs=('biruni_nandana',))
# ---- Central Europe
P('P00338-09', '0 0 0 - 0', "Succession weak: Henry IV deposed by his son (1105); the Saxon war and anti-kings (1073-1088) took a third of the phase: Order ordinary.",
  '更替为弱：亨利四世为其子所废（1105年）；萨克森战争与对立国王占本阶段三分之一，秩序一般。', {
  'econ': ('B', 'Goslar silver and the towns of Lombardy and the Rhine, below Song and Cairo in wealth and trade.', '戈斯拉尔银矿与伦巴第、莱茵诸城，财富与贸易逊于宋与开罗。', 'D2', 'ladE5'),
  'cult': ('B', 'Speyer Cathedral, the largest Romanesque church, and the imperial abbeys, not taken up beyond its own faith (A test, 2).', '施派尔主教座堂，最大之罗马式教堂，兼帝国诸修道院，影响未出其信仰之域（A的检验第2项）。', 'D3', 'local')})
P('P00430-02', '0 + 0 - 0', "Administration: castellanies and a paid retinue of some 3,900 men; Succession weak: Mieszko II's brothers drove him out (1031).",
  '行政：堡区制度与约三千九百人之常备扈从；更替为弱：梅什科二世为诸弟所逐（1031年）。', {
  'mil': ('B', "Bolesław held off Henry II (1002-1018) and took Kiev (1018): hegemony among its neighbours.", '波列斯瓦夫抵御亨利二世（1002—1018年），攻占基辅（1018年）：称雄邻近。', 'D1', 'peer'),
  'cult': ('C', 'Latin Christianity received; the archbishopric of Gniezno (1000) is a church institution, and no work of its own is named.', '接受拉丁基督教；格涅兹诺大主教区（1000年）属教会制度，未见自身之作。', 'D3', 'adopt'),
  'soc': ('C', 'No livelihood fact recorded; the pagan rising of 1037-1038 came at the end (G4.1).', '未见生计事实记载；1037—1038年之异教起事在阶段末（G4.1）。', 'D6', 'most')})
# ---- East Asia
P('P01531-01', '0 0 0 - -', 'Succession and Integration weak: the regents Li Lichen and Zongge made and moved the boy tsenpo, and the tribes did not adhere.',
  '更替与整合为弱：摄政李立遵与宗哥拥立并挟持幼主，诸部不附。', {
  'mil': ('C', 'One defeat by Cao Wei at the Sandu valley (1014), not repeated overrunning (§4.2 D).', '于三都谷一败于曹玮（1014年），非屡遭侵夺（§4.2 D）。', 'D1', 'def'),
  'cult': ('C', 'Limited evidence; no work of its own recorded.', '证据有限；未见自身之作。', 'D3', 'def'),
  'soc': SOCNO})
P('P00390-03', '0 + 0 0 0', "Administration: the dual chancelleries and household registers; Yelü Chongyuan's rising (1063) put down: one strong test.",
  '行政：南北面官与户籍；耶律重元之乱（1063年）平定：仅一项为强。', {
  'econ': ('B', 'The Song payments raised in 1042 and the frontier markets: a named lasting revenue beside farming and herding.', '1042年增加之宋岁币与边境榷场：农牧之外具名而持久之财源。', 'D2', 'lab'),
  'cult': ('B', 'The Khitan Tripitaka printed (c. 1031-1068) and the Yingxian timber pagoda (1056): known within East Asia.', '《契丹藏》刊印（约1031—1068年）与应县木塔（1056年）：影响及于东亚。', 'D3', 'local'),
  'tech': ('C', 'The Yingxian pagoda is a building, counted under Culture (G3.1); bracketing and printing were received: the ordinary toolkit.', '应县木塔属建筑，计入文化（G3.1）；斗拱与刻印承自前代：当世通行技术。', 'D4', 'g31')})
P('P00340-05', '0 0 0 0 0', "Limited evidence; no test can be read (G5): its rulers are known from Song envoys' reports and colophons.",
  '证据有限；五项无从判读（G5）：统治者仅见于宋使报告与题记。', {
  'econ': ('B', "Irrigated oasis farming and caravan trade that Wang Yande found rich (981-984): a rich regional trade centre.", '王延德所见之绿洲灌溉与商队贸易（981—984年）：区域富庶商贸中心。', 'D2', 'lab'),
  'cult': ('B', 'The Bezeklik murals and Old Uyghur Buddhist translations: a regional centre; the script itself was older (G4.2).', '柏孜克里克壁画与回鹘文佛经翻译：区域中心；回鹘文字本身更早（G4.2）。', 'D3', 'local'),
  'soc': ('B', "Wang Yande saw no destitute, the poor fed by the public: one traveller's report, B at most.", '王延德称其无贫民，贫者由公家供养：一位旅行者之记载，至多B。', 'D6', 'lab')})
P('P00303-06', '0 0 0 + 0', "Succession: regents' transfers by rule for a century; the Tadatsune revolt (1028-1031) and the Former Nine Years' War (1051-1062) left Order ordinary.",
  '更替：摄关百年依例相承；平忠常之乱与前九年之役（1051—1062年），秩序一般。', {
  'cult': ('B', 'The Tale of Genji, the Pillow Book and kana letters, read within Japan in these years: forms not taken up abroad.', '《源氏物语》《枕草子》与假名文学，此期影响限于日本：未为他族所接受。', 'D3', 'local')})
P('P00392-06', '0 + 0 - 0', "Administration: twelve provinces (mok) under appointed governors (983); Succession weak: Kang Jo deposed and killed Mokjong (1009).",
  '行政：置十二牧，委派守官（983年）；更替为弱：康兆废弑穆宗（1009年）。', {
  'cult': ('B', 'The first Tripitaka carving (from 1011) and Buddhist art known within East Asia; the National Academy is an institution.', '初雕大藏经（1011年起）与佛教艺术，影响及于东亚；国子监属制度。', 'D3', 'g31'),
  'tech': ('C', 'The woodblock printing of the Tripitaka used a technique received from Song (the canon came in 991).', '大藏经雕版所用乃得自宋之技术（宋版藏经991年传入）。', 'D4', 'adopt'),
  'soc': ('B', 'Relief granaries (uichang, 986) and ever-normal granaries (993) held through the phase.', '义仓（986年）与常平仓（993年）贯穿本阶段。', 'D6', 'lab')})
P('P00390-07', '+ + + 0 0', "Order: no revolt until Da Yanlin's rising (1029); Administration: examinations (988); Law: Khitan and Han tried under shared laws (994).",
  '秩序：大延琳起事（1029年）前无叛；行政：开科（988年）；法令：契丹与汉人同罪同法（994年）。', {
  'mil': ('A', 'Beat Song and imposed the Chanyuan payments (1005), the Gwiju defeat (1019) aside: with Byzantium and the Ghaznavids a first power.', '败宋而订澶渊之盟（1005年），龟州之败（1019年）不计：与拜占庭、伽色尼并为一流。', 'D1', 'cmp')})
# ---- Eastern Europe
P('P00358-06', '0 0 + - 0', "Law: the Russkaya Pravda, the first written code of Rus'; Succession weak: Vladimir's sons fought for Kiev (1015-1019, 1024-1036).",
  '法令：《罗斯法典》，首部成文法；更替为弱：弗拉基米尔诸子两度争基辅（1015—1036年）。', {
  'econ': ('B', "Kiev's markets, the Dnieper trade to Constantinople and growing towns: a rich regional trade centre.", '基辅诸市场、第聂伯河通君士坦丁堡之贸易与新兴城镇：区域富庶商贸中心。', 'D2', 'lab'),
  'cult': ('B', "St Sophia of Kiev by Byzantine masters and Hilarion's Sermon on Law and Grace: Christianity received, not given (G3).", '拜占庭工匠所建基辅圣索菲亚与伊拉里昂《律法与恩典讲道》：基督教为受而非授（G3）。', 'D3', 'adopt')})
# ---- North Africa
P('P00455-01', '0 0 0 0 0', 'Tests ordinary on balance: an emirate split from the Zirids (1015) and governed from the Qal\'a by one house.',
  '五项大体一般：自齐里德分立之埃米尔国（1015年），一家族自卡拉堡治理。', {
  'econ': ('B', "The Qal'a on the caravan routes, its trade growing as Kairouan fell to the Hilalians.", '卡拉堡居商路之上，凯鲁万陷于希拉勒部后其贸易日盛。', 'D2', 'lab'),
  'cult': ('B', "The Qal'a of the Banu Hammad and its minaret: one monument group (A test, 3).", '哈马德之卡拉堡及其宣礼塔：一组建筑（A的检验第3项）。', 'D3', 'one')})
P('P00385-07', '0 + 0 0 0', "Administration: diwans under al-Jarjara'i and al-Yazuri; the regiments' war (1066-1073) came at the end, so Order ordinary on balance (G4.1).",
  '行政：贾尔贾拉伊与亚祖里主持诸迪万；诸军之战（1066—1073年）在末期，秩序一般（G4.1）。', {
  'econ': ('A', "Cairo's trade linking the Mediterranean and India, the Geniza merchants and the dinar: with Song and Constantinople, until 1064.", '开罗贸易连通地中海与印度，兼杰尼扎商人与第纳尔：与宋、君士坦丁堡并列，至1064年。', 'D2', 'raise'),
  'cult': ('A', "Al-Mu'ayyad's da'wa won Yemen, Badakhshan and Gujarat converts, with al-Azhar: with Baghdad and Constantinople a centre.", '穆阿亚德之宣教赢得也门、巴达赫尚与古吉拉特信众，兼爱资哈尔：与巴格达、君士坦丁堡并为中心。', 'D3', 'cmp'),
  'tech': ('C', 'Nile irrigation, glass, textiles and paper received from earlier Egypt; Ibn al-Haytham belongs to the previous phase (G4.2).', '尼罗河灌溉、玻璃、纺织与造纸承自前代；伊本·海赛姆属前一阶段（G4.2）。', 'D4', 'adopt'),
  'soc': ('D', 'Famine and plague of 1064-1071: Fustat lost most of its people, and Ibn Iyas wrote a third of Egypt.', '1064至1071年饥荒与瘟疫：福斯塔特人口大半死亡，伊本·伊亚斯称埃及死者三分之一。', 'D6', 'shidda')},
  srcs=('mustansirite_hardship', 'fatimid_dawa_1050s'))
P('P00478-01', '0 0 + 0 +', "Law: Maliki law enforced and uncanonical taxes abolished; Integration: Morocco under one administration for the first time; Abu Bakr's handover (1071) peaceful.",
  '法令：推行马立克法，废除非教法之税；整合：摩洛哥首度统于一治；阿布·伯克尔和平移交（1071年）。', {
  'econ': ('B', 'Sijilmasa gold struck into dinars and the Saharan trade: below Cairo and Constantinople in wealth.', '西吉尔马萨黄金铸为第纳尔，兼撒哈拉贸易：财富逊于开罗与君士坦丁堡。', 'D2', 'ladE5'),
  'mil': ('B', 'Conquered Morocco and the lands west to Algiers (1082); Sagrajas came at the end (1086): first among its neighbours.', '征服摩洛哥及西至阿尔及尔之地（1082年）；萨格拉哈斯之役在末年（1086年）：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', 'Marrakesh founded (1070) and Maliki law taught from Sijilmasa to Algiers: one city and a received school.', '建马拉喀什（1070年），马立克学派传于西吉尔马萨至阿尔及尔：一城与既有之学派。', 'D3', 'lab')})
P('P00283-09', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): two centuries of peace with Egypt, but no record of its offices or successions.',
  '证据有限；五项无从判读（G5）：与埃及和平二百年，然官制与继位无记载。', {
  'econ': ('C', 'Trade with Fatimid Egypt under the baqt: an ordinary agrarian economy along the Nile.', '依“巴克特”与法蒂玛埃及通商：尼罗河沿岸之一般农业经济。', 'D2', 'row'),
  'cult': ('B', 'Old Nubian letters, the Faras murals and Banganarti, read within Nubia (A test, 2).', '古努比亚文、法拉斯壁画与班加纳尔蒂，影响限于努比亚（A的检验第2项）。', 'D3', 'local'),
  'soc': ('C', '"Peace and prosperity" is not a livelihood fact (G9.3); none is recorded.', '“和平富庶”非生计事实（G9.3）；未见相关记载。', 'D6', 'liv')})
# ---- Northern Europe
P('P00401-04', '0 - + 0 0', 'Law: the Althing, the Fifth Court (c. 1005) and the tithe law (1097); Administration weak: no executive to enforce judgements.',
  '法令：阿尔庭、第五法庭（约1005年）与什一税法（1097年）；行政为弱：无执行判决之官。', {
  'econ': ('C', 'Farming and homespun cloth as currency, with no breakdown recorded.', '农耕，以土布为通货，未见崩坏记载。', 'D2', 'def'),
  'mil': ('C', 'No army, but never overrun: the island was not attacked (§4.2 D).', '无军队，然未遭侵夺：本岛未受攻击（§4.2 D）。', 'D1', 'def')})
# ---- South Asia
P('P00415-06', '0 0 0 0 0', "Limited evidence; no test can be read (G5): hereditary kings with feudatory chiefs (samantas).",
  '证据有限；五项无从判读（G5）：世袭国王与封臣首领（萨曼塔）。', {
  'econ': ('B', 'The Bhojpur reservoir and the Malwa trade: intensive farming with dense towns.', '博杰布尔水库与摩腊婆之贸易：集约农业与密集城镇。', 'D2', 'lab'),
  'cult': ('B', "Bhoja's treatises on grammar and poetics and the Bhojshala: one scholar-king's court (A test, 3).", '博贾之文法与诗学论著及博贾学堂：一位学者国王之廷（A的检验第3项）。', 'D3', 'one'),
  'tech': ('B', "The Samarangana Sutradhara on building and machines: a treatise of more than local importance.", '《建筑论》论营建与机械：影响超出本地之论著。', 'D4', 'g31')})
P('P00291-05', '0 0 0 0 0', "Limited evidence; no test can be read (G5): a court with governors from the royal house, known from grants.",
  '证据有限；五项无从判读（G5）：王族出任总督之朝廷，仅见于赐地铭文。', {
  'mil': ('B', 'Lakshmikarna campaigned from Bengal to Gujarat and shared the taking of Malwa (c. 1055): first among its neighbours.', '拉克什米卡尔纳征战自孟加拉至古吉拉特，参与攻取摩腊婆（约1055年）：称雄邻近。', 'D1', 'peer')})
P('P00357-03', '0 0 0 0 0', "Limited evidence; no test can be read (G5): hereditary kings known from land grants.", '证据有限；五项无从判读（G5）：世袭国王，仅见于赐地铭文。', {
  'econ': ('C', 'Coastal Odisha and Kosala under one house, with temple estates: an ordinary agrarian economy.', '沿海奥里萨与憍萨罗同属一家，兼神庙地产：一般农业经济。', 'D2', 'row'),
  'cult': ('B', 'The Lingaraja and Brahmesvara temples, the mature Kalinga style: one monument group (A test, 3).', '林伽罗阇与梵天自在天神庙，成熟之羯陵伽式：一组建筑（A的检验第3项）。', 'D3', 'one')})
P('P01374-04', '0 0 0 0 0', "Limited evidence; no test can be read (G5): hereditary kings with feudatory chiefs (samantas).",
  '证据有限；五项无从判读（G5）：世袭国王与封臣首领（萨曼塔）。', {
  'cult': ('B', 'Modhera, the Rani ki Vav and the Dilwara temples, read within Gujarat and Rajasthan (A test, 2).', '莫德拉、王后阶梯井与迪尔瓦拉诸庙，影响限于古吉拉特与拉贾斯坦（A的检验第2项）。', 'D3', 'local'),
  'tech': TEMPLE5})
P('P00424-05', '0 0 0 0 0', "Tests ordinary on balance: a court at Kalyani with feudatory houses (Hoysalas, Yadavas, Kakatiyas) holding their own lands.",
  '五项大体一般：卡利亚尼之朝廷，封臣家族（曷萨拉、雅达瓦、卡卡提亚）各据其地。', {
  'econ': ('B', 'The Ayyavole Five Hundred and other merchant guilds trading from Kalyani and the temple towns.', '“艾瓦洛五百”等商人行会自卡利亚尼与神庙城镇经商。', 'D2', 'reg'),
  'tech': TEMPLE5,
  'soc': ('B', 'Inscriptions record endowed schools (ghatikas) and mathas, as at Balligave: schooling beyond the court.', '铭文记载捐建之学堂与寺院学舍，如巴利加韦：教育及于宫廷之外。', 'D6', 'lab')})
P('P00342-08', '0 + 0 0 +', "Administration: the revenue department and its surveys; Integration: Pandya, Chera and Vengi under Chola princes; Koppam (1054) passed by rule.",
  '行政：税务部门及其丈量；整合：潘地亚、哲罗与文吉由王子统辖；科帕姆之役（1054年）后依例相承。', {
  'econ': ('A', 'Guild trade across the Bay of Bengal and to Song China kept: with Song and Cairo a leading economy.', '行会贸易遍及孟加拉湾并通宋：与宋、开罗并为领先经济。', 'D2', 'cmp'),
  'mil': ('B', 'Won at Koppam (1054) and Kudal Sangamam (1062) against the Chalukyas, but Lanka slipped away: first among its neighbours.', '于科帕姆（1054年）与库达尔桑加马姆（1062年）败遮娄其，然锡兰渐失：称雄邻近。', 'D1', 'peer'),
  'tech': ('C', 'Tanks and temple building continued received works: the ordinary toolkit of its age (G3.1).', '水塘与神庙营建沿袭前代：当世通行技术（G3.1）。', 'D4', 'adopt'),
  'soc': ('C', "The Tirumukkudal college, hostel and hospital date from 1069, at the phase's end (G4.1).", '蒂鲁穆库达尔之学院、宿舍与医院始于1069年，在阶段末（G4.1）。', 'D6', 'most')},
  srcs=('ennayiram_college',))
P('P00424-04', '0 0 0 0 0', "Limited evidence; no test can be read (G5): hereditary kings known from royal grants.", '证据有限；五项无从判读（G5）：世袭国王，仅见于王室赐地。', {
  'econ': ('B', 'The Rashtrakuta heartland with the Ayyavole Five Hundred merchant guild trading from its towns.', '承罗湿陀罗拘陀故地，“艾瓦洛五百”商人行会自其城镇经商。', 'D2', 'lab'),
  'tech': TEMPLE5})
P('P00312-07', '0 0 0 0 0', "Tests ordinary on balance: Mahipala won back Bengal and Bihar from the samantas; the Kaivarta revolt came after 1070.",
  '五项大体一般：摩酰波罗自诸萨曼塔收复孟加拉与比哈尔；凯瓦尔塔之乱在1070年后。', {
  'econ': ('C', 'Bengal and Bihar farmed under cowrie and debased silver currency: an ordinary agrarian economy.', '孟加拉与比哈尔以贝币与成色低劣之银币为通货：一般农业经济。', 'D2', 'row'),
  'mil': ('C', "Recovered its own lands, but Rajendra's army reached the Ganges (1021) and the Kalachuris raided: held its own.", '收复故土，然拉金德拉之军抵恒河（1021年），迦拉丘里屡侵：自保而已。', 'D1', 'row'),
  'cult': ('A', 'Vikramashila taught Tibet: Atisha went in 1042 and Pala art shaped Tibet and Nepal: with Song and Cairo a centre.', '超戒寺为吐蕃所宗：阿底峡1042年入藏，波罗艺术影响吐蕃与尼泊尔：与宋、开罗并为中心。', 'D3', 'cmp')},
  srcs=('atisha_tibet_1042',))
P('P00342-07', '+ + 0 + +', "Order: internal peace under Rajaraja and Rajendra; Administration: the land survey (1001); Succession: co-regents named; Integration: Lanka and Pandya held.",
  '秩序：二王时境内安宁；行政：土地丈量（1001年）；更替：预立共治者；整合：据锡兰与潘地亚。', {
  'econ': ('A', 'Guild trade and embassies to Song (1015, 1033) across the Bay of Bengal: with Song and Cairo a leading economy.', '跨孟加拉湾之行会贸易与遣使宋朝（1015、1033年）：与宋、开罗并为领先经济。', 'D2', 'cmp'),
  'mil': ('A', 'Took Lanka and the Maldives, reached the Ganges and raided Srivijaya (1025): with Song and Byzantium a first power.', '取锡兰与马尔代夫，兵抵恒河，袭室利佛逝（1025年）：与宋、拜占庭并为一流。', 'D1', 'cmp'),
  'cult': ('A', 'The Brihadisvara temple (1010) and Chola bronzes, a style carried to Lanka and the ports: with Song and Cairo a centre.', '布里哈迪斯瓦拉神庙（1010年）与朱罗铜像，其式传至锡兰及诸港：与宋、开罗并为中心。', 'D3', 'cmp'),
  'tech': ('B', 'The great tanks of Gangaikondacholapuram and lost-wax casting: strong but not the frontier; the vimana is Culture.', '恒河征服者朱罗城之大水塘与失蜡铸造：精良而非前沿；神殿高塔属文化。', 'D4', 'rung'),
  'soc': ('B', 'The Ennayiram college endowed for 340 students: schooling beside temple feeding, B on one foundation.', '恩奈依拉姆学院捐养三百四十名学生：兼神庙施食，一项设施评B。', 'D6', 'rung')},
  srcs=('ennayiram_college',))
P('P00268-04', '0 0 0 0 0', "Limited evidence; no test can be read (G5): hereditary kings known from royal grants, under Chola protection.",
  '证据有限；五项无从判读（G5）：世袭国王，仅见于王室赐地，受朱罗保护。', {
  'econ': ('C', 'Delta rice farming and ports trading overseas: an ordinary agrarian economy.', '三角洲稻作与海外通商之港口：一般农业经济。', 'D2', 'row')})
# ---- Southern Europe
P('P00449-01', '0 0 0 0 0', 'Tests ordinary on balance: Mujahid ruled Dénia and the Balearics with a small court for thirty-five years.',
  '五项大体一般：穆贾希德以小朝廷统治德尼亚与巴利阿里三十五年。', {
  'econ': ('B', "Dénia's fleet traded with Egypt and North Africa and took corsair prizes: a rich port, one city.", '德尼亚之舰队与埃及、北非通商，兼行海上劫掠：一城之富港。', 'D2', 'lab'),
  'cult': ('B', "Abu Amr al-Dani's Quran readings and the scholars of Mujahid's court: one court (A test, 3).", '达尼之古兰经诵读学与穆贾希德廷下诸学者：一廷而已（A的检验第3项）。', 'D3', 'one')})
P('P00176-18', '0 + + - 0', "Administration: the salaried offices and land tax of Constantinople; Law: the law school (1047); Succession weak: Michael V deposed (1042), Isaac's coup (1057).",
  '行政：俸禄官职与田赋；法令：法学院（1047年）；更替为弱：米海尔五世被废，伊萨克政变。', {
  'econ': ('A', 'Constantinople, the largest Christian city, and the solidus held until the 1040s: with Song and Cairo a leading economy.', '君士坦丁堡为最大之基督教城市，索利都斯至1040年代未贬：与宋、开罗并为领先经济。', 'D2', 'cmp'),
  'cult': ('A', 'Psellos, the law school (1047) and the mosaics carried to Kiev by its masters: with Song and Cairo a centre.', '普塞洛斯、法学院（1047年）及其工匠传至基辅之镶嵌画：与宋、开罗并为中心。', 'D3', 'cmp'),
  'tech': ('C', 'Received crafts and arms; no new technique of the phase recorded (G3.1).', '承自前代之工艺与兵器；未见本期新技术（G3.1）。', 'D4', 'adopt'),
  'soc': ('C', 'Prosperous cities and the schism of 1054 are not livelihood facts (G9.3).', '城市富庶与1054年教会分裂皆非生计事实（G9.3）。', 'D6', 'liv')})
P('P02136-03', '- 0 0 0 0', "Order weak: baronial revolts in 1064, 1067, 1072 and 1078-1080 against the duke.",
  '秩序为弱：1064、1067、1072及1078—1080年诸男爵反叛公爵。', {
  'mil': ('B', 'Took Bari (1071) and Salerno, beat Byzantium at Dyrrhachium (1081) and sacked Rome (1084): first among its neighbours.', '取巴里（1071年）与萨勒诺，于都拉基乌姆败拜占庭（1081年），洗劫罗马（1084年）：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', "Salerno cathedral (1080s) and the duke's patronage; the medical school was older (G3).", '萨勒诺主教座堂（1080年代）与公爵之赞助；医学院早已有之（G3）。', 'D3', 'g3')})
P('P00346-02', '0 0 0 0 0', "Tests ordinary on balance: Guaimar IV held Capua, Amalfi and Sorrento (1038-1047); his murder (1052) ended the phase.",
  '五项大体一般：瓜伊马尔四世据卡普阿、阿马尔菲与索伦托十年；其遇刺（1052年）终结本阶段。', {
  'cult': ('C', 'Lombard letters and churches in the common forms; the medical school is counted under Technology (G3.1).', '伦巴第文字与教堂循通行之式；医学院计入科技（G3.1）。', 'D3', 'g31'),
  'tech': ('B', "Garipontus's Passionarius (c. 1040) and the Salerno school's medicine: an improvement of more than local importance.", '加里蓬图斯《病理集》（约1040年）与萨勒诺医学：影响超出本地之改进。', 'D4', 'g31')})
# ---- Southeast Asia
P('P00327-10', '0 + 0 0 +', 'Administration: the oath of some 4,000 officials (1011) and land records in inscriptions; Integration: Lopburi and the Menam basin held.',
  '行政：约四千官员宣誓效忠（1011年），铭文载有地籍；整合：据华富里与湄南河流域。', {
  'econ': ('B', 'Angkor, among the largest pre-industrial urban complexes, on irrigated rice: little trade beyond the region (ladder).', '吴哥为最大之前工业城市群之一，以灌溉稻作为本：区域外贸易甚少（阶梯）。', 'D2', 'ladE5')},
  srcs=('suryavarman_oath',))
P('P00457-01', '0 0 0 0 +', "Integration: East Java reunited after a decade of campaigns (1029-1037); the partition at Airlangga's abdication opened the next phase.",
  '整合：十年征战（1029—1037年）后重统东爪哇；艾尔朗加退位时之分国为下一阶段之始。', {
  'econ': ('B', 'Trade restored through the Brantas port of Hujung Galuh: a rich regional trade centre.', '经布兰塔斯河之胡戎加卢港恢复贸易：区域富庶商贸中心。', 'D2', 'g31'),
  'tech': ('C', 'The Kamalagyan dyke (1037) on the Brantas: the ordinary water works of rice lands.', '布兰塔斯河之卡马拉甘堤（1037年）：稻作区之一般水利。', 'D4', 'adopt')})
P('P00290-06', '0 0 0 0 0', 'Tests ordinary on balance: a mandala king over the ports of the strait, with no revolt or split recorded.',
  '五项大体一般：曼荼罗之王统海峡诸港，未见叛乱或分裂记载。', {
  'econ': ('A', 'The Malacca strait trade between India and Song, with a vihara endowed at Nagapattinam: with the Cholas and Song a hub.', '马六甲海峡连通印度与宋之贸易，并于纳加帕蒂南捐建佛寺：与朱罗、宋并为枢纽。', 'D2', 'cmp'),
  'tech': ('C', 'Seafaring and ships of the strait were the ordinary toolkit of its age.', '海峡之航海与船舶为当世通行技术。', 'D4', 'adopt')})
# ---- West Africa (rung)
P('P00166-04', '0 + 0 0 +', "Administration: a treasurer, interpreters, ministers and duties on salt (al-Bakri); Integration: Awdaghust governed for six decades (990-1054).",
  '行政：司库、通事、诸大臣与盐税（巴克里所记）；整合：治奥达戈斯特六十余年（990—1054年）。', {
  'econ': ('B', 'A dinar on each load of salt in, two out, and the royal gold nuggets: first of a region in thin contact.', '盐每驮入境征一第纳尔、出境二第纳尔，金块归王：联系稀疏区域之首。', 'D2', 'rung'),
  'mil': ('B', "Took and held Awdaghust (990-1054) with a large army (al-Bakri): first among its neighbours.", '取并据奥达戈斯特（990—1054年），拥大军（巴克里所记）：称雄邻近。', 'D1', 'rung')},
  srcs=('bakri_ghana',))
# ---- West Asia
P('P00359-03', '- 0 0 - -', 'Order, Succession and Integration weak: Smbat III and Ashot IV divided the kingdom and fought; Ani willed to Byzantium.',
  '秩序、更替与整合皆弱：斯姆巴特三世与阿绍特四世分国相争；阿尼遗赠拜占庭。', {
  'econ': ('B', 'Ani, a large walled city on the caravan route between Trebizond and Iran: one city.', '阿尼为特拉布宗与伊朗间商路上之大城：一城而已。', 'D2', 'lab')})
P('P00471-05', '0 + 0 0 +', "Administration: Nizam al-Mulk's diwans from 1064 and the iqta; Integration: Iran and Iraq under one sultan; Qutalmish's revolt (1064) settled.",
  '行政：尼扎姆·穆勒克之诸迪万与伊克塔；整合：伊朗与伊拉克统于一苏丹；库塔尔米什之叛平定。', {
  'econ': ('B', 'Nishapur, Ray, Isfahan and Baghdad under one sultan, below Song and Cairo in trade (ladder).', '内沙布尔、雷伊、伊斯法罕与巴格达统于一苏丹，贸易逊于宋与开罗（阶梯）。', 'D2', 'ladE5'),
  'mil': ('A', 'Took Baghdad (1055) and Ani (1064) and captured the emperor at Manzikert (1071): with Song and Byzantium a first power.', '取巴格达（1055年）与阿尼（1064年），于曼齐克特俘皇帝（1071年）：与宋、拜占庭并为一流。', 'D1', 'cmp')})
# ---- Western Europe
P('P01428-01', '+ + + 0 0', "Order: no revolt in England after 1017; Administration: the geld assessed by hides, shires and mints; Law: Cnut's codes drafted by Wulfstan.",
  '秩序：1017年后英格兰无叛；行政：按海德征收丹麦金，郡与铸币所；法令：伍尔夫斯坦起草之克努特法典。', {
  'econ': ('B', 'A geld of £72,000 and £10,500 from London (1018), with North Sea trade: below Song and Cairo.', '1018年征丹麦金七万二千镑，另伦敦一万零五百镑，兼北海贸易：逊于宋与开罗。', 'D2', 'ladE5'),
  'mil': ('B', 'Ruled England, Denmark and Norway by fleet: hegemony around the North Sea, not with the leaders.', '以舰队统英格兰、丹麦与挪威：称雄北海周边，未及领先者。', 'D1', 'peer'),
  'cult': ('C', "Cnut's codes are Governance (G3.1); church gifts in the common forms, no work of its own of note.", '克努特法典属治理（G3.1）；捐赠教会循通行之式，无著名之作。', 'D3', 'law')},
  srcs=('cnut_geld_1018',))
P('P02091-01', '0 0 0 0 0', 'Tests ordinary on balance: the dukes rebuilt a demesne reduced by grants; no war against them recorded.',
  '五项大体一般：诸公爵重建因封赐而缩减之领地；未见反叛之战。', {
  'cult': ('B', 'Romanesque churches in the duchy; Cluny was an exempt abbey under the pope, not the duke\'s (G3).', '公国境内之罗马式教堂；克吕尼为直属教宗之豁免修道院，非公爵所有（G3）。', 'D3', 'g3')})
P('P02083-03', '0 + + 0 +', "Administration: vicomtes collecting ducal revenue; Law: the Truce of God enforced (1047); Integration: ducal castles and Maine (1063); Order ordinary: minority wars.",
  '行政：子爵征收岁入；法令：行上帝休战令（1047年）；整合：控制城堡，取曼恩；秩序一般：幼主时战乱。', {
  'cult': ('B', 'The abbeys of Caen and Bec (Lanfranc, Anselm) and Norman Romanesque, carried to England and Italy only (A test, 2).', '卡昂与贝克修道院（兰弗朗、安瑟伦）及诺曼罗马式，仅传至英格兰与意大利（A的检验第2项）。', 'D3', 'local'),
  'tech': ('C', 'Motte-and-bailey castles and mounted knights are Military (G3.1): the ordinary toolkit of its age.', '土丘城堡与骑士属军事（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00235-06', '0 + + 0 0', "Administration: writs, shires, hundreds and the geld; Law: shire and hundred courts; Order ordinary: Godwin's exile (1051-1052) and the Northumbrian revolt (1065).",
  '行政：令状、郡、百户区与丹麦金；法令：郡与百户区法庭；秩序一般：戈德温流亡与诺森布里亚之叛。', {
  'econ': ('B', "A silver coinage recoined every few years and London's port: below Song and Cairo (A test, 2).", '每数年重铸之银币与伦敦港：逊于宋与开罗（A的检验第2项）。', 'D2', 'ladE5')})
P('P00214-04', '0 0 0 0 0', 'All five tests ordinary: a shrinking kingship under Norman pressure; no civil war recorded inside Gwent.',
  '五项皆属一般：诺曼压迫下日蹙之王权；格温特境内未见内战。', {
  'econ': ('C', 'Limited evidence; pastoral and subsistence farming, with no breakdown recorded before the conquest.', '证据有限；畜牧与自给农耕，征服前未见崩坏记载。', 'D2', 'def'),
  'mil': ('D', 'Overrun by William FitzOsbern and his Normans within the phase.', '本阶段内为威廉·菲茨奥斯本及其诺曼人所侵夺。', 'D1', 'row')})
P('P00209-07', '- 0 0 - 0', 'Order and Succession weak: Powys passed by force among outside kings of Gwynedd and Deheubarth.',
  '秩序与更替为弱：波伊斯为圭内斯与德赫巴斯之外来君主以武力相夺。', {
  'econ': ('C', 'Limited evidence; pastoral and subsistence farming, with no breakdown recorded.', '证据有限；畜牧与自给农耕，未见崩坏记载。', 'D2', 'def')})

# ================================================================ THE REST, BY RULE (Governance cells other than C, and a few lines)
Q('P00367-07', '0 + + - +', "Administration: royal counties under ispáns; Law: the laws of Stephen and Ladislaus; Integration: Transylvania held; Succession weak: the wars of 1038-1046 and 1060-1077.",
  '行政：伊什潘治理之王室州；法令：斯蒂芬与拉迪斯劳斯之法；整合：据特兰西瓦尼亚；更替为弱：两度争位战。')
Q('P00472-05', '0 + 0 0 0', "Administration: Tangut and Song-style offices and the Tangut script in official use; the other tests ordinary: one strong test.",
  '行政：党项与宋式官制，西夏文用于官文书；余项一般：仅一项为强。')
Q('P01521-01', '- 0 0 0 -', 'Order and Integration weak: its own garrisons refused it, and an officer opened the gates of Liaoyang within a year.',
  '秩序与整合为弱：本部戍兵拒之，一年内即有将领开辽阳城门。')
Q('P00091-06', '- 0 0 - -', 'Order, Succession and Integration weak: eight rulers in forty-one years and chiefs changing sides under Chola raids.',
  '秩序、更替与整合皆弱：四十一年八主，诸首领于朱罗袭扰中反复易帜。')
Q('P00300-03', '0 0 0 0 0', "Tests ordinary on balance: the war among Bir Dev's sons ended the kingdom (G8.1: the boundary, not a test inside it).",
  '五项大体一般：比尔·德夫诸子之战终结王国（G8.1：属阶段边界，非阶段内检验）。')
Q('P00091-17', '- - 0 0 -', 'Order, Administration and Integration weak: a mercenary revolt drove Mahinda V south, taxes went uncollected and Rajarata fell to the Cholas.',
  '秩序、行政与整合皆弱：雇佣兵叛乱迫马欣达五世南逃，赋税不收，罗阇罗陀陷于朱罗。')
Q('P00333-06', '0 0 0 0 0', 'Tests ordinary on balance: Sancho III ruled Castile and the Pyrenean counties as a family hegemony, each kept apart.',
  '五项大体一般：桑乔三世以家族霸权兼统卡斯蒂利亚与比利牛斯诸伯国，各自分治。')
Q('P02145-01', '- 0 0 0 -', 'Order and Integration weak: rebel barons took Segur and most castles, reducing the count to a few domains.',
  '秩序与整合为弱：叛乱男爵夺塞古尔及多数城堡，伯爵仅保数处领地。')
Q('P02147-01', '- 0 0 - 0', 'Order and Succession weak: Hammudid claimants usurped and deposed one another.', '秩序与更替为弱：哈穆德诸王位觊觎者相互篡位与废黜。')
Q('P00326-06', '0 + + 0 0', "Administration: oaths and written agreements (convenientiae) binding the castellans; Law: the first Usatges and the Peace and Truce; Mir Geribert's revolt local.",
  '行政：以誓约与书面协定约束城堡主；法令：首部《习惯法》与上帝和平；米尔·赫里贝特之叛限于一隅。')
Q('P02149-01', '+ 0 + 0 0', "Order: Córdoba at peace under the Jahwarids; Law: a council of notables and qadis governing by known rules.",
  '秩序：贾赫瓦尔家族治下科尔多瓦安宁；法令：显贵会议与法官依既定规则治理。')
Q('P00304-09', '+ 0 + 0 +', 'Order: no revolt under Ferdinand; Law: the Council of Coyanza (1055); Integration: León, Castile and Galicia under one king.',
  '秩序：费尔南多治下无叛；法令：科扬萨会议（1055年）；整合：莱昂、卡斯蒂利亚与加利西亚统于一王。')
Q('P00486-05', '+ 0 0 0 +', 'Order: no revolt under Ferdinand; Integration: Castile united with León and the lands won from Navarre.',
  '秩序：费尔南多治下无叛；整合：卡斯蒂利亚与莱昂及自纳瓦拉所得之地合一。')
Q('P02162-01', '0 0 0 - 0', "Succession weak: a son's usurpation and his execution; the other tests ordinary.", '更替为弱：子篡父位而被处死；余项一般。')
Q('P02135-04', '- 0 0 0 -', 'Order and Integration weak: the island split among the qaids and the east lost to Maniakes for a time.',
  '秩序与整合为弱：全岛分裂于诸卡伊德，东部一度失于马尼亚克斯。')
Q('P00317-10', '0 0 0 0 0', 'Tests ordinary on balance: popes named by the emperor ruled Rome; the reforming synods are the Church\'s work, not the state\'s (G3).',
  '五项大体一般：皇帝所立之教宗统治罗马；改革会议属教会之事，非国家治理（G3）。')
Q('P00328-06', '0 0 0 0 +', "Integration: the Dalmatian cities and islands brought under the crown (1069); the other tests ordinary: one strong test.",
  '整合：达尔马提亚诸城与岛屿归于王权（1069年）；余项一般：仅一项为强。')
Q('P00176-19', '- 0 0 - -', 'Order, Succession and Integration weak: coups and civil wars, four emperors in 22 years, Anatolia overrun.',
  '秩序、更替与整合皆弱：政变与内战，二十二年四帝，安纳托利亚沦陷。')
Q('P00304-10', '- 0 0 - 0', "Order and Succession weak: the brothers' war and Alfonso's exile.", '秩序与更替为弱：兄弟之战与阿方索流亡。')
Q('P02137-01', '- 0 0 0 0', 'Order weak: royal authority slipped and a bishop was murdered; the other tests ordinary.', '秩序为弱：王权衰落，主教遇害；余项一般。')
Q('P00297-08', '0 0 0 + 0', "Succession: elected doges and the ban on co-doges (1032) gave orderly transfers; the Orseolo exiles (1026-1032) left Order ordinary.",
  '更替：总督选立，禁设共治总督（1032年），交接有序；奥尔赛奥洛家族遭逐，秩序一般。')
Q('P00352-06', '- 0 0 - 0', 'Order and Succession weak: princes murdered or deposed by the emperors.', '秩序与更替为弱：诸亲王遭弑或为皇帝所废。')
Q('P02135-03', '0 0 0 - 0', "Succession weak: Ja'far II deposed (1019) and the brothers' war with outside help (1035-1037) at the end.",
  '更替为弱：贾法尔二世被废（1019年），末年兄弟借外援相争（1035—1037年）。')
Q('P00447-01', '0 + + 0 0', 'Administration: provinces (lộ) under court officials and land reclamation; Law: the Hình thư code (1042); the Nùng revolt held only the far north.',
  '行政：诸路由朝官治理，兼垦田；法令：《刑书》（1042年）；侬智高之乱仅据极北。')
Q('P00344-04', '0 + 0 0 +', 'Administration: royal officials over the Kyaukse irrigation districts; Integration: the Irrawaddy valley and Thaton under one king.',
  '行政：王室官员掌皎施灌溉区；整合：伊洛瓦底河谷与直通统于一王。')
Q('P01945-02', '- 0 0 - -', 'Order, Succession and Integration weak: rival imams divided the community as the Sulayhids advanced.',
  '秩序、更替与整合皆弱：诸伊玛目相争，苏莱希德步步进逼。')
Q('P00406-03', '- 0 0 - -', 'Order, Succession and Integration weak: family feuds, the Turkish troops making amirs, and Ray, Fars and Iraq lost.',
  '秩序、更替与整合皆弱：家族内讧，突厥军拥立埃米尔，失雷伊、法尔斯与伊拉克。')
Q('P00462-02', '- 0 0 - -', 'Order, Succession and Integration weak: succession wars and a divided emirate under Turkmen raids.', '秩序、更替与整合皆弱：争位之战，埃米尔国分裂于突厥蛮袭扰中。')
Q('P00198-03', '0 0 0 0 0', 'Tests ordinary on balance: the Ua Briain high kings rested on vassal kings, who do not count in the tests (G8.1).',
  '五项大体一般：乌阿·布赖恩至高王依附属诸王，属王不计入各项检验（G8.1）。')
Q('P02068-02', '0 0 0 0 0', "Tests ordinary on balance: counts sharing Provence with Toulouse's rival claim, with no war recorded.", '五项大体一般：诸伯共治普罗旺斯，图卢兹另有其主张，未见战事。')
Q('P02085-02', '- 0 0 - -', 'Order, Succession and Integration weak: the counts of Nantes and Rennes fought over the duchy.', '秩序、更替与整合皆弱：南特与雷恩二伯爵争夺公国。')
Q('P02088-02', '+ + 0 0 0', "Order: comital peace in Flanders; Administration: castellanies under the count's officers; Baldwin V guardian of the king of France.",
  '秩序：佛兰德伯爵之和平；行政：堡区由伯爵官员治理；鲍德温五世为法王监护人。')
Q('P02086-02', '0 + 0 0 0', "Administration: castellans held the count's keeps as his agents; Geoffrey Martel's revolt against his father (1036-1040): one strong test.",
  '行政：城堡主为伯爵之代理人据守其堡；杰弗里·马特尔叛父（1036—1040年）：仅一项为强。')
SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z: ('C', e, z, 'D10', 'def')
T31 = lambda e, z, k='g31': ('C', e, z, 'D10', k)
REST_CELLS = {
 'P01533-03': {'soc': SOCC('Plague among the tribes from 1006, with no death toll of about a tenth recorded.', '1006年起诸部疫病，未见约十分之一人口死亡。')},
 'P01471-04': {'mil': ('C', 'No army of note, but not overrun: an island prefecture under Goryeo.', '无可称之军，然未遭侵夺：高丽辖下之岛州。', 'D10', 'def')},
 'P01532-03': {'mil': ('C', "The Karakhanid raid of 1037 opened the phase; no later overrunning recorded (G4.1).", '1037年喀喇汗之袭在阶段之始；此后未见侵夺记载（G4.1）。', 'D10', 'most')},
 'P00477-04': {'soc': SOCC('Kairouan sacked (1057) and the flight to the coast, with no death toll of about a tenth recorded.', '凯鲁万被劫（1057年），民众逃往沿海，未见约十分之一人口死亡。')},
 'P00091-06': {'soc': SOCC('Chola raids and sieges across Rohana, with no famine or death toll of about a tenth recorded.', '朱罗袭扰围攻遍及罗哈纳，未见饥荒或约十分之一人口死亡。')},
 'P00091-17': {'soc': SOCC('Anuradhapura sacked and the court fled south, with no famine or death toll of about a tenth recorded.', '阿努拉德普勒被劫，朝廷南逃，未见饥荒或约十分之一人口死亡。')},
 'P00316-05': {'soc': SOCC('Córdoba sacked (1013) with massacres, with no death toll of about a tenth of al-Andalus recorded.', '科尔多瓦被劫（1013年）伴有屠杀，未见约十分之一安达卢斯人口死亡。')},
 'P02145-01': {'soc': SOCC('Arbitrary exactions on peasants are repression, not famine or deaths (G9).', '对农民任意勒索属镇压，非饥荒或死亡（G9）。', 'rep'),
               'mil': ('C', 'Segur and the castles were lost to its own barons, not to foreign invaders, and recovered.', '塞古尔与诸堡失于本国男爵而非外敌，其后收复。', 'D10', 'def')},
 'P02146-01': {'soc': SOCC('Arbitrary exactions on peasants are repression, not famine or deaths (G9).', '对农民任意勒索属镇压，非饥荒或死亡（G9）。', 'rep')},
 'P00452-04': {'soc': SOCC('The massacre of the Jews of Granada (1066), some thousands, below a tenth of the people (G9.2).', '格拉纳达屠杀犹太人（1066年），死者数千，不及人口十分之一（G9.2）。')},
 'P02135-04': {'tech': T31('Irrigation and the new crops were received from earlier Sicily and Ifriqiya: the ordinary toolkit of its age.', '灌溉与新作物承自前代西西里与伊夫里基亚：当世通行技术。', 'adopt')},
 'P02136-01': {'soc': SOCC('Plunder and ransom of the countryside, with no death toll of about a tenth recorded.', '劫掠乡间并勒索赎金，未见约十分之一人口死亡。')},
 'P00346-03': {'tech': T31("Constantine the African's translations were made at Montecassino after 1077, not under Gisulf (G3).", '康斯坦丁之医籍翻译成于1077年后之卡西诺山，非吉苏尔夫治下（G3）。', 'g3')},
 'P02132-03': {'tech': T31('Maritime law is Governance and shipbuilding the ordinary craft of its age (G3.1).', '海商法属治理，造船为当世通行工艺（G3.1）。'),
               'cult': ('C', 'The Hospital of St John is an institution (G3.1); no work of its own of note in these years.', '圣约翰医院属制度（G3.1）；此期无著名之作。', 'D10', 'g31')},
 'P00176-19': {'tech': T31('Received crafts and arms; no new technique of the phase recorded.', '承自前代之工艺与兵器；未见本期新技术。', 'adopt')},
 'P00317-09': {'soc': SOCC("The Roman factions' violence is repression, not famine or deaths of about a tenth (G9).", '罗马派系之暴力属镇压，非饥荒或约十分之一人口死亡（G9）。', 'rep')},
 'P00293-09': {'soc': SOCC('Some 15,000 soldiers blinded after Kleidion (1014): a serious loss, below a tenth of the people (G9.2).', '克雷迪昂之战后约一万五千士兵被刺瞎（1014年）：损失严重，不及人口十分之一（G9.2）。')},
 'P02135-03': {'tech': T31('Irrigation, citrus, sugar cane and cotton were received from earlier Sicily and Ifriqiya: the ordinary toolkit.', '灌溉、柑橘、甘蔗与棉花承自前代西西里与伊夫里基亚：当世通行技术。', 'adopt')},
 'P00406-03': {'tech': T31('Qanats and irrigation works inherited from earlier Iran: the ordinary toolkit of its age.', '坎儿井与灌溉工程承自前代伊朗：当世通行技术。', 'adopt')},
 'P00450-01': {'tech': T31('Silk weaving was a received craft and the Alcazaba a fortress (Military): the ordinary toolkit of its age.', '丝织为既有工艺，阿尔卡萨巴为要塞（军事）：当世通行技术。')},
 'P00450-02': {'tech': T31('Silk looms and water works were received crafts of al-Andalus: the ordinary toolkit of its age.', '丝织机与水利为安达卢斯既有工艺：当世通行技术。', 'adopt')},
 'P00448-05': {'tech': T31("The huerta's canals were older and its water court an institution (G3.1): the ordinary toolkit of its age.", '灌溉园之渠道早已有之，水法庭属制度（G3.1）：当世通行技术。')},
 'P02086-02': {'tech': T31('Stone keeps at Langeais and Loches are fortresses, counted under Military (G3.1).', '朗热与洛什之石堡属要塞，计入军事（G3.1）。')},
 'P00344-04': {'tech': T31('The Kyaukse irrigation is counted under Economy (G3.1) and was inherited from earlier Burma.', '皎施灌溉计入经济（G3.1），且承自前代缅甸。')},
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


# ---------------- D8: Long phase notes where missing (no datable turning point)
PH = {p['phase_id']: p for p in d.t['phases']}
for sid, (ne, nz) in LONGNOTE.items():
    p = PH[sid]
    assert not p['note_en'].startswith('Long phase'), sid
    d.set_phase(sid, source='enwiki', reason=f'"Long phase:" note (G4.6; {SES} D8 a)', note_en=ne + p['note_en'], note_zh=nz + p['note_zh'])

# This part of E05 = phases with their mid-year from 1000 up to, not including, 1075
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 1000 <= (int(p["start"]) + int(p["end"])) / 2 < 1075
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1'))
assert len(SCOPE) == 229, len(SCOPE)
assert len(FIRST) == 44, len(FIRST)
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
    f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    en_parts = [f'{SES} {PART} (rubric {RUBRIC}): ' + (RUNGTXT if first else
                'read by rule (no A or S, outside the top 30, no label fault): Governance on the five tests, wording to the world frame; other cells kept.')]
    zh_parts = [f'{SES} {PART}（评分标准{RUBRIC}）：' + ('第一组，六项维度均对照E05阶梯（及E04拜占庭963—1025年之级）判读。' if first else
                '按规则处理（无A、S，不在前三十，无标签问题）：治理依五项检验，措辞改为世界参照；余项维持。')]
    if sid in RUNGS:
        en_parts.append('Ladder rung of E05: a cell that differs from the ladder is listed for the M1d close (D11).'); zh_parts.append('E05阶梯之一级：与阶梯不同之格列入M1d收尾（D11）。')
    if sid in LONGSET:
        en_parts.append(f'Long phase kept whole: {RS["long"][0]}'); zh_parts.append(f'长阶段保留：{RS["long"][1]}')
    if sid in LONGNOTE:
        en_parts.append('"Long phase:" note added to the phase (D8 a).'); zh_parts.append('阶段备注增“长阶段：”（D8 a）。')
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
        assert new[q] == old[q], (sid, q, old[q], new[q])

if MISS:
    print('MISSES:'); [print('  ', *m) for m in MISS]
    if not DRY:
        raise SystemExit('fix the misses first')
ch = [x for x in log if x[2] != x[3]]
print(f'{SES}: {len(SCOPE)} rows rewritten; {len(log)} cells re-read or re-worded; {len(ch)} grade changes')
for sid, dim, a, b, dn, kind in ch:
    print(f'  {sid} {dim}: {a} -> {b}  ({dn}, {kind})')
if not DRY:
    d.save()
