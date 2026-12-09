"""S405 — Stage M1d-4: re-grade of the phases with their mid-year from 920 up to, not including, 1000 (ladder era
E04, fourth session) under rubric v4.1.

Scope (roadmap Stage M1, M1d; S401 D0-D4 a). 232 phases have their mid-year from 920 to 999, none on 4.x and no anchor
among them; all 232 rows are rewritten. First set, all six dimensions read: 56 phases (S401 list), two of them ladder
rungs (Byzantium 963-1025, the Fatimids 969-1021). The other 176 follow by rule. Every touched row records rubric 4.1
and a note naming the session, the Governance tests and the G8.3 result, each changed or re-worded cell with its
decision and reason, and the source keys (Xuhui's standing instruction, S379).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S405-M1d4-920-999.md):
  D1  Military, the A test: A kept for Hungary 895-955 and Byzantium 963-1025; A->B for first among neighbours or one
      of several rivals; B->C for one campaign, a defence or internal order.
  D2  Economy: A kept for the Samanids 900-943, Córdoba 929-976, Byzantium 963-1025 and the Fatimids 969-1021; A->B for
      Amalfi and England (2); B->C where no fact is above the ordinary; the Ikhshidids 966-968 C->D (famine).
  D3  Culture: A kept for the Samanids 900-943, Southern Tang 937-958, Córdoba 929-976, Byzantium, the Fatimids and the
      Abbasids 908-936; A->B for one court, scholar, monument group or work; B->C for received forms.
  D4  Technology: no A left (the Abbasids 908-936 A->B: science without a lasting lead); B->C for buildings, military
      arms and received or inherited techniques.
  D5  Governance, first set: every line in the five-test form, grade by G8.3.
  D6  Social welfare: B needs a livelihood fact (G9.3); the Ikhshidids 966-968 C->D (chronic famine).
  D7  The rungs: Byzantium 963-1025 to the ladder but Technology C; the Fatimids 969-1021 Military B (ladder) and
      Governance B (+2 on the tests; ladder A).
  D8  Long phases: Chichen Itza 869-1100 kept whole; a "Long phase:" note for Lemro 818-1103.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (176 phases): Governance on the five tests where not C; Social welfare D without famine or a
      death toll of about a tenth -> C; Economy D without a breakdown -> C; rows record rubric 4.1.
  D11 Versions and what waits (documents only).
Run from the repo root:  python changes/S405_M1d4_920_999.py   then  python scripts/validate.py
"""

import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S405'
PART = 'M1d-4'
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

# ================================================================ FIRST SET (56 phases)
CC = lambda d, k='lab': ('C', CULC[0], CULC[1], d, k)
ITECH = ('C', 'Nile basin irrigation, glass, textiles and paper received from earlier Egypt: the ordinary toolkit of its age.',
         '尼罗河灌溉、玻璃、纺织与造纸承自前代埃及：当世通行技术。', 'D4', 'adopt')
TEMPLE = ('C', 'Stone temples are counted under Culture (G3.1): the ordinary toolkit of its age.', '石构神庙计入文化（G3.1）：当世通行技术。', 'D4', 'g31')
STPAPER = ('C', 'Chengxin Hall paper and Li Tinggui ink are counted under Economy (G3.1): the ordinary toolkit of its age.',
           '澄心堂纸与李廷珪墨计入经济（G3.1）：当世通行技术。', 'D4', 'g31')
JAZ = ('C', "Jazira grain and Mosul's trade: an ordinary agrarian economy.", '杰济拉之谷物与摩苏尔之贸易：一般农业经济。', 'D2', 'row')

# ---- The Americas (a region out of contact: Chichen Itza leads Mesoamerica)
P('P02443-01', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): its rulers are known from lintels to about 900, then from archaeology only.',
  '证据有限；五项无从判读（G5）：统治者约900年前见于门楣铭文，此后仅凭考古。', {
  'econ': ('B', 'Salt, cotton and obsidian traded through Isla Cerritos as far as Central America: first of a region out of contact.', '经伊斯拉塞里托斯港贩运盐、棉与黑曜石，远及中美洲南部：互不相通区域之首。', 'D2', 'lead'),
  'mil': ('B', 'Conquered or overawed the cities of northern and central Yucatán: first of a region out of contact.', '征服或威服尤卡坦北部与中部诸城：互不相通区域之首。', 'D1', 'lead'),
  'cult': ('B', 'The Castillo, the Great Ballcourt and the Feathered Serpent cult taken up across Yucatán: first of a region out of contact.', '卡斯蒂略金字塔、大球场与羽蛇崇拜行于尤卡坦：互不相通区域之首。', 'D3', 'lead'),
  'tech': ('C', 'Colonnaded halls are buildings (Culture); stone tools without metal, wheels or draught animals: the whole toolkit weighed.', '柱廊大厅属建筑（文化）；石器而无金属、车轮与役畜：通盘衡量。', 'D4', 'world'),
  'soc': ('C', 'Nobles over commoner farmers; no livelihood fact above or below the ordinary is recorded.', '贵族统治平民农夫；未见高于或低于一般之生计记载。', 'D6', 'lab')})
P('P00234-02', '0 0 0 0 0', "Limited evidence; no test can be read (G5): Tula's kings are known from later Aztec tradition and archaeology.",
  '证据有限；五项无从判读（G5）：图拉诸王仅见于后世阿兹特克传说与考古。', {
  'econ': ('C', 'Obsidian from Pachuca worked and traded: one resource beside ordinary maize farming.', '开采并贩运帕丘卡黑曜石：玉米农耕之外仅一项资源。', 'D2', 'one'),
  'mil': ('B', 'Tula ruled or overawed its neighbours in the Mezquital and the Basin of Mexico: hegemony among its neighbours.', '图拉统辖或威服梅斯基塔尔与墨西哥盆地之邻邦：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', 'The Atlantean columns and the Burnt Palace, a style shared with Chichen Itza and remembered by the Aztecs as Tollan.', '亚特兰蒂斯石柱与焚宫，其式见于奇琴伊察，后为阿兹特克人奉为“托兰”。', 'D3', 'lab'),
  'tech': ('C', 'Stone building and obsidian blades without metal tools, wheels or draught animals: the whole toolkit weighed.', '石构与黑曜石刃，而无金属工具、车轮与役畜：通盘衡量。', 'D4', 'world'),
  'soc': ('C', 'A city of migrants is not a livelihood fact (G9.3); none is recorded.', '移民之城非生计事实（G9.3）；未见相关记载。', 'D6', 'liv')})
# ---- Central Asia
P('P00329-02', '0 + 0 0 +', "Administration: ten diwans at Bukhara under Jayhani; Integration: Transoxiana and Khorasan held; Order ordinary: risings after Ahmad's murder (914).",
  '行政：布哈拉十迪万，贾伊哈尼主之；整合：据河中与呼罗珊；秩序一般：艾哈迈德遇刺（914年）后之叛乱。', {
  'econ': ('A', 'Samanid dirhams were most of the silver reaching northern Europe, with Samarkand paper: with Byzantium and Baghdad a leading economy.', '萨曼迪拉姆占北欧所得白银之大半，兼撒马尔罕纸：与拜占庭、巴格达并为领先经济。', 'D2', 'cmp'),
  'cult': ('A', 'Rudaki and the New Persian poetry of Bukhara, later the letters of Iran, India and Anatolia: with Baghdad and Córdoba a centre.', '鲁达基与布哈拉之新波斯语诗，后为伊朗、印度、安纳托利亚所宗：与巴格达、科尔多瓦并为中心。', 'D3', 'cmp'),
  'mil': ('B', 'Beat the Saffarids, held Khorasan, Ray and Tabaristan and raided the Turks of the north: hegemony among its neighbours.', '败萨法尔，据呼罗珊、雷伊与塔巴里斯坦，进袭北方突厥：称雄邻近。', 'D1', 'peer'),
  'tech': ('C', 'Paper was received from China (751) and the mausoleum is a building (Culture): the ordinary toolkit of its age.', '纸得自中国（751年），陵墓属建筑（文化）：当世通行技术。', 'D4', 'adopt'),
  'soc': ('C', 'Madrasas and ribats are endowments, not a livelihood fact (G9.3).', '经学院与边堡属捐建，非生计事实（G9.3）。', 'D6', 'liv')}, srcs=('samanid_dirhams',))
P('P00336-01', '0 0 0 0 0', 'Tests ordinary on balance: a senior and a junior khan shared the realm; the war with Khotan did not break it.',
  '五项大体一般：大汗与副汗分治；与于阗之战未致国裂。', {
  'cult': ('C', 'Satuq Bughra Khan received Islam (c. 934); the Karakhanid Turkic letters came later (G4.2).', '萨图克·布格拉汗皈依伊斯兰（约934年）；喀喇汗突厥文学晚出（G4.2）。', 'D3', 'g42')})
P('P00329-04', '- 0 0 0 0', 'Order weak: Abu Ali Chaghani took Bukhara (947) and the Turkic generals contended for the court; the diwans worked on.',
  '秩序为弱：阿布·阿里·查加尼攻占布哈拉（947年），突厥将领争夺朝政；诸迪万照常运作。', {
  'econ': ('B', "Bukhara and Samarkand still traded with the herders of the north and Rus', though dirham output fell after the 940s.", '布哈拉与撒马尔罕仍与北方牧人及罗斯通商，然940年代后迪拉姆铸量下降。', 'D2', 'lab'),
  'cult': ('B', "Bal'ami's Persian Tabari (963) and the Persian Quran commentary: one court's translations (A test, 3).", '巴勒阿米之波斯语《塔巴里史》（963年）与波斯语古兰经注：一廷之译述（A的检验第3项）。', 'D3', 'one'),
  'tech': ('C', 'Samarkand paper and Nishapur slipware continued received crafts: the ordinary toolkit of its age.', '撒马尔罕纸与内沙布尔釉陶沿袭既有工艺：当世通行技术。', 'D4', 'adopt')}, srcs=('samanid_dirhams',))
P('P00329-05', '- 0 0 0 -', "Order and Integration weak: Simjurid and Fa'iq revolts, Khorasan held by its generals, Bukhara taken by the Karakhanids (992).",
  '秩序与整合为弱：西姆朱尔与法伊克叛乱，呼罗珊为将领所据，布哈拉陷于喀喇汗（992年）。', {
  'cult': ('B', "Bukhara's library and Daqiqi's verses: one library and one poet; Avicenna's works were written later and elsewhere (G4.2).", '布哈拉书库与达吉基之诗：一库一诗人；伊本·西那之著作成于后世他处（G4.2）。', 'D3', 'one')})
# ---- Central Europe
P('P00367-01', '0 0 0 0 0', 'Tests ordinary on balance: a grand prince beside the gyula and horka; the tribes held together through sixty years of raiding.',
  '五项大体一般：大公与久洛、霍尔卡并立；六十年征掠间诸部未散。', {
  'mil': ('A', 'Some forty campaigns from Saxony to Iberia and Constantinople, most successful; tribute from Italy, East Francia and Byzantium: a first power.', '自萨克森至伊比利亚与君士坦丁堡出征约四十次，多获胜；意大利、东法兰克与拜占庭纳贡：当世一流。', 'D1', 'cmp'),
  'cult': ('C', 'Limited evidence; the Székely runic script and sabretache metalwork, local in reach.', '证据有限；塞凯伊如尼文字与箭囊金属饰，影响限于本地。', 'D3', 'reg')}, srcs=('hungarian_raids',))
P('P00338-08', '0 + 0 0 0', 'Administration: bishops and abbeys owed the royal service; ducal revolts (939, 953) and the contested regency (984) put down: one strong test.',
  '行政：主教与修道院承担王役；公爵之叛（939、953年）与984年摄政之争皆平：仅一项为强。', {
  'mil': ('B', 'Lechfeld (955) and Italy taken (951, 961), but Stilo lost (982) and the Slav marches (983): the leading Latin power, below Byzantium.', '莱希菲尔德（955年）、取意大利，然败于斯蒂洛（982年）、失斯拉夫边区：拉丁首强，逊于拜占庭。', 'D1', 'peer')})
# ---- East Asia
P('P01533-01', '0 0 0 0 0', 'Tests ordinary on balance: an acting governor with magistrate, judges and commanders over one town.',
  '五项大体一般：权知留后，置县令、判官与都押衙，统一城。', {
  'mil': ('C', 'Held Liangzhou among the Tibetan and Uyghur tribes for four decades; no defeat recorded.', '于吐蕃、回鹘诸部间守凉州四十年；未见败绩。', 'D1', 'def'),
  'cult': ('C', 'Limited evidence; a Chinese garrison town using Chinese letters, with no work of its own recorded.', '证据有限；行汉字之汉人戍城，未见自身之作。', 'D3', 'def')})
P('P01533-02', '0 - 0 0 0', 'Administration weak: tribal chiefs with little regular administration; a court governor driven out; no civil war recorded.',
  '行政弱：部落首领，常规行政薄弱；朝廷所遣知州被逐；无内战记录。', {
  'cult': ('C', 'Limited evidence; Tibetan chiefs over a Chinese town, with no work of its own recorded.', '证据有限；吐蕃首领统汉人城邑，未见自身之作。', 'D3', 'def')})
P('P00345-06', '0 + 0 0 0', "Administration: Chinese offices and household registers at Dunhuang; Cao Zongshou's seizure of power (1002) left Succession ordinary: one strong test.",
  '行政：敦煌之汉式官制与户籍；曹宗寿夺位（1002年），更替属一般：仅一项为强。', {
  'econ': ('C', 'Tribute missions and caravan trade between Khotan, Ganzhou and the Chinese courts: an ordinary oasis economy.', '往来于阗、甘州与中原诸朝之贡使与商队：一般绿洲经济。', 'D2', 'row'),
  'cult': ('B', 'New Mogao caves and the Library Cave manuscripts: one site, a regional centre of Buddhist art (A test, 3).', '莫高窟新窟与藏经洞文献：一处遗址，区域佛教艺术中心（A的检验第3项）。', 'D3', 'one'),
  'tech': ('C', 'Woodblock prints made at Dunhuang (947) used a technique received from China: the ordinary toolkit of its age.', '敦煌刻印（947年）所用乃得自中原之技术：当世通行技术。', 'D4', 'adopt')})
P('P00392-05', '0 + - 0 +', "Administration: examinations (958) and Gwangjong's slave review; Integration: Silla, Later Baekje and Balhae's elite absorbed; Law weak: Gwangjong's purges.",
  '行政：开科（958年）与光宗奴婢按检；整合：并新罗、后百济，纳渤海遗民；法令为弱：光宗之清洗。', {
  'mil': ('B', 'Beat Later Baekje at Illicheon and unified the Later Three Kingdoms (936): hegemony among its neighbours.', '一利川败后百济，统一后三国（936年）：称雄邻近。', 'D1', 'peer'),
  'cult': ('C', 'State Buddhism in the received forms; the Ten Injunctions are Governance (G3.1).', '国家佛教循既有之式；《训要十条》属治理（G3.1）。', 'D3', 'g31')})
P('P00382-03', '0 0 0 - 0', 'Succession weak: three rulers in sixteen years, Qian Hongzong deposed by his generals (947); the other tests ordinary.',
  '更替为弱：十六年三易其主，钱弘倧为大将所废（947年）；余项一般。', {
  'mil': ('C', 'Took Fuzhou from Southern Tang (947): one campaign, otherwise held its own.', '自南唐取福州（947年）：仅一役，此外守土而已。', 'D1', 'one'),
  'cult': ('C', 'Buddhist patronage in the received forms; the great works came under Qian Chu (G4.2).', '崇佛循既有之式；大规模佛事在钱俶朝（G4.2）。', 'D3', 'g42'),
  'tech': ('C', 'Yue celadon kilns inherited from Tang: the ordinary toolkit of its age (G3.1).', '越窑青瓷承自唐：当世通行技术（G3.1）。', 'D4', 'adopt')})
P('P00410-01', '+ + 0 0 0', "Order: no revolt in Jiangnan under Li Bian; Administration: Song Qiqiu's taxes in kind and the examinations (952).",
  '秩序：李昪时江南无叛；行政：宋齐丘以实物征税，开科取士（952年）。', {
  'cult': ('A', "Dong Yuan's landscapes, the model of Chinese brush painting for nine centuries, and Feng Yansi's ci: with Córdoba and Constantinople a centre of art.", '董源山水为此后九百年中国画之典范，兼冯延巳之词：与科尔多瓦、君士坦丁堡并为艺术中心。', 'D3', 'cmp'),
  'tech': STPAPER,
  'soc': ('C', "Li Bian's light taxes held for six of twenty-one years; Li Jing's wars (945-951) brought heavy levies (G4.1).", '李昪之轻赋仅行于二十一年中之六年；李璟用兵（945—951年）征敛加重（G4.1）。', 'D6', 'most')}, srcs=('dong_yuan_southern',))
P('P00410-02', '0 0 0 0 0', "Tests ordinary on balance: Li Yu's court kept Jiangnan's offices working under Zhou and Song suzerainty until the conquest (975).",
  '五项大体一般：李煜朝廷于周、宋宗主下维持江南官署，至被灭（975年）。', {
  'econ': ('B', "Jiangnan's rice and crafts still paid heavy tribute to Zhou and Song: intensive farming with dense towns.", '江南稻作与手工业仍足以向周、宋纳巨贡：集约农业与密集城镇。', 'D2', 'lab'),
  'cult': ('B', "Li Yu's ci and Gu Hongzhong's Night Revels: one poet and one painting, read within China in these years (A test, 3).", '李煜之词与顾闳中《夜宴图》：一诗人一画作，此期影响限于中国（A的检验第3项）。', 'D3', 'one'),
  'tech': STPAPER})
# ---- Eastern Europe
P('P00358-05', '0 + 0 - 0', "Administration: Olga's tribute stations (pogosty); Succession weak: Sviatoslav's sons fought for Kiev (975-980).",
  '行政：奥尔加之征贡点；更替为弱：斯维亚托斯拉夫诸子争基辅（975—980年）。', {
  'mil': ('B', 'Sviatoslav destroyed Khazaria (965) and took Bulgaria, but was beaten by Byzantium at Dorostolon (971): one of several rivals.', '斯维亚托斯拉夫灭可萨（965年）、取保加利亚，然于多罗斯托隆败于拜占庭（971年）：数强之一。', 'D1', 'peer')})
# ---- North Africa
P('P00407-01', '+ 0 0 0 0', 'Order: al-Ikhshid ended thirty years of mutiny in Egypt; the other tests ordinary: one strong test.',
  '秩序：伊赫什德平息埃及三十年之兵变；余项一般：仅一项为强。', {'tech': ITECH})
P('P00407-02', '+ 0 0 0 0', 'Order: Kafur held Egypt and southern Syria for twenty years under nominal princes; the other tests ordinary.',
  '秩序：卡夫尔以名义君主之名据埃及与南叙利亚二十年；余项一般。', {
  'mil': ('C', 'Held off the Fatimids, the Nubians and the Hamdanids: defence without expansion.', '抵御法蒂玛、努比亚人与哈姆丹家族：守而未拓。', 'D1', 'row'),
  'cult': ('B', "Al-Mutanabbi's panegyrics and satires of Kafur (957-962): one poet, among the greatest of Arabic letters.", '穆太奈比咏赞并讽刺卡夫尔之诗（957—962年）：一位诗人，阿拉伯文学之翘楚。', 'D3', 'one'),
  'tech': ITECH,
  'soc': ('C', "The famine of the low Niles began in 963, at the phase's end (G4.1).", '尼罗河低水之饥荒始于963年，在阶段末（G4.1）。', 'D6', 'most')})
P('P00407-04', '0 0 0 0 0', 'Tests ordinary on balance: Kafur ruled in his own name for two years; famine but no revolt recorded.',
  '五项大体一般：卡夫尔亲政两年；有饥荒而无叛乱记载。', {
  'econ': ('D', 'Famine from the low Niles of 963-968 throughout the phase: a breakdown.', '963至968年尼罗河低水致饥荒贯穿本阶段：经济崩坏。', 'D2', 'famine'),
  'cult': ('C', "Al-Mutanabbi's Kafur poems belong to 957-962 (G4.2); no work of these two years.", '穆太奈比咏卡夫尔之诗属957—962年（G4.2）；此两年无作。', 'D3', 'g42'),
  'tech': ITECH,
  'soc': ('D', 'Chronic famine from the low Niles of 963-968 (G9.3).', '963至968年尼罗河低水所致之长期饥荒（G9.3）。', 'D6', 'famine')}, srcs=('egypt_famine_963',))
P('P00407-05', '- 0 0 - -', 'Order, Succession and Integration weak: a child ruler, factions fighting in Fustat and southern Syria lost to the Qarmatians (968).',
  '秩序、更替与整合皆弱：幼主在位，福斯塔特派系相争，南叙利亚失于卡尔马特（968年）。', {
  'econ': ('D', 'Famine and plague after the low Niles of 963-968: a breakdown.', '963至968年尼罗河低水后之饥荒与瘟疫：经济崩坏。', 'D2', 'famine'),
  'tech': ITECH,
  'soc': ('D', 'Chronic famine and plague after the low Niles of 963-968 (G9.3).', '963至968年尼罗河低水后之长期饥荒与瘟疫（G9.3）。', 'D6', 'famine')}, srcs=('egypt_famine_963',))
P('P00385-05', '0 + 0 0 0', "Administration: diwans and the Kutama army paid from Ifriqiya's taxes; Abu Yazid's revolt crushed (947): one strong test.",
  '行政：诸迪万，以伊夫里基叶赋税供养库塔马军；阿布·叶齐德之叛平定（947年）：仅一项为强。', {
  'mil': ('B', "Crushed Abu Yazid (947) and sent Jawhar to the Atlantic (958-959): the leading power of north-west Africa, below Byzantium.", '平阿布·叶齐德（947年），遣焦海尔西抵大西洋（958—959年）：西北非首强，逊于拜占庭。', 'D1', 'peer')})
P('P00385-06', '0 + 0 0 +', "Administration: Ibn Killis's diwans and central revenue collection; Integration: Egypt, Palestine and the Hejaz held; Law ordinary despite al-Hakim's decrees.",
  '行政：伊本·基利斯之诸迪万与中央征税；整合：据埃及、巴勒斯坦与汉志；哈基姆诸令下法令仍属一般。', {
  'econ': ('A', 'Cairo and the Red Sea route to India with the Mediterranean trade: with Byzantium and Song the leading economies.', '开罗与通印度之红海航路，兼地中海贸易：与拜占庭、宋并为领先经济。', 'D2', 'cmp'),
  'mil': ('B', 'Took Egypt, Palestine and southern Syria, but Antioch and Aleppo stayed beyond reach: one of several rivals (the ladder).', '取埃及、巴勒斯坦与南叙利亚，然安条克与阿勒颇未能得手：数强之一（阶梯）。', 'D1', 'rung'),
  'cult': ('A', 'Al-Azhar (972), the House of Knowledge (1005) and the Ismaili mission from Sind to Yemen: with Constantinople and Song a world centre.', '爱资哈尔（972年）、智慧宫（1005年）与远及信德、也门之宣教：与君士坦丁堡、宋并为世界中心。', 'D3', 'cmp'),
  'tech': ('B', "Ibn al-Haytham's optics and Ibn Yunus's Hakimi tables, written in Cairo: science without a lasting economic lead.", '伊本·海赛姆之光学与伊本·尤努斯之《哈基姆历表》成于开罗：属科学，无持久经济优势。', 'D4', 'row'),
  'soc': ('C', "Al-Hakim's persecutions are repression, not graded (G9); the famine of 996-997 was brief, with no toll recorded.", '哈基姆之迫害属镇压，不计（G9）；996—997年之饥荒短暂，未见死亡数字。', 'D6', 'rep')}, srcs=('ibn_killis_diwans',))
# ---- Northern Europe
P('P00401-03', '0 - + 0 0', 'Law: the Althing (930), the law-speaker and quarter courts (965); Administration weak: no king, officials or taxes.',
  '法令：阿尔庭（930年）、宣法人与四区法庭（965年）；行政为弱：无王、无官、无税。', {
  'econ': ('C', 'Farming, herding and fishing with some trade to Norway: an ordinary subsistence economy, no breakdown recorded.', '农牧渔业兼与挪威通商：一般自给经济，未见崩坏。', 'D2', 'def'),
  'mil': ('C', "No army beyond the chieftains' followings, but no invasion either: held its own.", '除酋长扈从外无军，亦未遭入侵：守土而已。', 'D1', 'def'),
  'cult': ('C', "Egill Skallagrímsson's skaldic verse stayed oral until the thirteenth century: no written work of the phase.", '埃吉尔之吟唱诗至十三世纪方成文：本阶段无书面作品。', 'D3', 'lab')})
P('P00409-15', '0 + 0 - 0', "Administration: the Trelleborg forts built by royal levy and a royal coinage (c. 995); Succession weak: Sweyn's revolt against Harald (986).",
  '行政：以王家征役筑特雷勒堡要塞，约995年起铸王币；更替为弱：斯温叛父哈拉尔（986年）。', {
  'mil': ('B', "Conquered England (1013-1016) and ruled the North Sea under Cnut, but only in the last third of its years (G4.1).", '征服英格兰（1013—1016年），克努特称雄北海，然仅在末三分之一年份（G4.1）。', 'D1', 'most'),
  'tech': ('C', 'The Trelleborg forts are Military (G3.1) and the Ravning bridge one work: the ordinary toolkit of its age.', '特雷勒堡要塞属军事（G3.1），拉夫宁桥仅一项工程：当世通行技术。', 'D4', 'g31')})
# ---- South Asia
P('P00342-05', '+ + 0 0 0', 'Administration: Uttaramerur inscriptions set written rules for village assemblies; order: no internal war before Takkolam (949).',
  '行政：乌塔拉梅鲁尔铭文为村社议会定成文规则；秩序：塔科拉姆之战（949年）前无内战。', {
  'mil': ('B', 'Took Madurai and invaded Sri Lanka, then lost to the Rashtrakutas at Takkolam (949): hegemony among its neighbours.', '取马杜赖、入侵锡兰，后于塔科拉姆败于罗湿陀罗拘陀（949年）：称雄邻近。', 'D1', 'peer'),
  'tech': TEMPLE})
P('P00357-05', *AUTO, cells={
  'mil': ('B', 'Conquered the Bhauma-Kara kingdom and held coastal Odisha: hegemony among its neighbours.', '征服鲍玛-卡拉王国，据奥里萨沿海：称雄邻近。', 'D1', 'peer')})
P('P01702-02', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): imperial titles and grants from Vikramapura, no institutions recorded.',
  '证据有限；五项无从判读（G5）：仅见毗伽罗摩补罗之帝号与赐地，未见制度记载。', {
  'econ': ('C', 'Limited evidence; trade across the Bay of Bengal and settlement in Sylhet, nothing above the ordinary recorded.', '证据有限；跨孟加拉湾通商并拓殖锡尔赫特，未见高于一般之记载。', 'D2', 'row'),
  'mil': ('C', "Śrīcandra's campaign in Kāmarūpa: one campaign (A test, 3); otherwise held its own.", '吉祥月征迦摩缕波：仅一役；此外守土而已。', 'D1', 'one')})
P('P00182-09', '0 0 0 0 0', 'Tests ordinary on balance: the civil war of 975 put down by Cāvuṇḍarāya; a Rashtrakuta feudatory to 973.',
  '五项大体一般：975年之内战为遮文荼罗耶平定；973年前为罗湿陀罗拘陀之藩属。', {
  'cult': ('B', "The Gommaṭeśvara colossus and Cāvuṇḍarāya's Kannada Purāṇa (978): one monument and one work (A test, 3).", '戈马特斯瓦拉巨像与遮文荼罗耶之卡纳达语往世书（978年）：一像一书（A的检验第3项）。', 'D3', 'one'),
  'tech': ('C', 'The monolith is counted under Culture (G3.1): the ordinary toolkit of its age.', '独石像计入文化（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00314-03', *AUTO, cells={
  'econ': ('B', 'The revenue of a large kingdom and the plunder of the Tamil country: clearly above the ordinary, below Constantinople and Córdoba.', '大国之税入与泰米尔地区之掳掠：明显高于一般，逊于君士坦丁堡与科尔多瓦。', 'D2', 'ladE'),
  'mil': ('B', 'Krishna III beat the Cholas at Takkolam (949) and held Tondaimandalam: hegemony in India, no reach beyond it.', '克里希纳三世于塔科拉姆败朱罗（949年），据通戴曼达拉姆：称雄印度，未及其外。', 'D1', 'peer')})
P('P00349-06', '0 0 0 - 0', 'Succession weak: Diddā had her grandson Bhīmagupta killed and ruled alone (980-1003); the other tests ordinary.',
  '更替为弱：狄达弑其孙毗摩笈多而独治（980—1003年）；余项一般。', {
  'mil': ('C', "Diddā's generals put down the Ḍāmara revolts: internal order, no war against rivals (§4.2).", '狄达之将平达摩罗之乱：属内政，非对外战事（§4.2）。', 'D1', 'row'),
  'cult': ('B', "Abhinavagupta's philosophy and aesthetics: one scholar, later read across India (A test, 3).", '新护之哲学与美学：一位学者，后行于全印度（A的检验第3项）。', 'D3', 'one')})
P('P00334-04', *AUTO, cells={
  'econ': ('C', 'Tanks and temple endowments in Bundelkhand: an ordinary farming economy.', '本德尔坎德之蓄水池与神庙供养：一般农业经济。', 'D2', 'row'),
  'cult': ('B', 'The Khajuraho temples, the summit of the Nagara style: one monument group (A test, 3).', '克久拉霍神庙群，那伽罗式之巅峰：一组建筑（A的检验第3项）。', 'D3', 'one'),
  'tech': TEMPLE})
P('P01373-04', *AUTO, cells={
  'econ': ('B', 'Pepper ports at Kollam and Kodungallur, with charters for Jewish and Christian merchant guilds: a rich trade centre, below Cairo.', '奎隆与科敦格阿卢尔之胡椒港，赐犹太与基督徒商会特许状：富庶商贸中心，逊于开罗。', 'D2', 'ladE')})
# ---- Southern Europe
P('P00304-08', '0 0 0 - 0', "Succession weak: Alfonso III's sons and their heirs disputed the throne (910-932); the other tests ordinary.",
  '更替为弱：阿方索三世诸子及其后嗣争位（910—932年）；余项一般。', {
  'mil': ('B', 'Won at Simancas (939) and resettled the Tormes: defeats its main rival, hegemony among its neighbours.', '西曼卡斯之胜（939年），移民托尔梅斯河：败其主敌，称雄邻近。', 'D1', 'peer')})
P('P02132-02', '0 0 0 - 0', 'Succession weak: dukes overthrown by their kin (958, 1034); the other tests ordinary.',
  '更替为弱：公爵屡为族人所废（958、1034年）；余项一般。', {
  'econ': ('B', "Ibn Hawqal's richest town of Lombardy, with colonies at Constantinople and Cairo: one city, below both (A test, 3).", '伊本·豪卡勒称其为伦巴第最富之城，于君士坦丁堡与开罗设侨居地：仅一城，逊于二者。', 'D2', 'one'),
  'cult': ('C', 'Churches and the archbishopric (987) in the common forms; the bronze doors were cast in Constantinople after the phase.', '教堂与大主教区（987年）循通行之式；青铜门系阶段后铸于君士坦丁堡。', 'D3', 'g3'),
  'tech': ('C', 'Its maritime usages are Governance and its ships of the common kind (G3.1): the ordinary toolkit of its age.', '其海事惯例属治理，船舶亦属通行之式（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00316-03', '+ + 0 0 +', 'Order: peace in al-Andalus after Bobastro (928); Administration: salaried officials and regular taxes; Integration: the Toledo and Zaragoza marches held.',
  '秩序：波瓦斯特罗陷落（928年）后境内安宁；行政：受俸官吏与常规税收；整合：据托莱多与萨拉戈萨边区。', {
  'econ': ('A', 'Córdoba among the largest cities of the world, the gold dinar and Saharan gold: with Constantinople and Baghdad a leading economy.', '科尔多瓦为世界大城之一，金第纳尔与撒哈拉黄金：与君士坦丁堡、巴格达并为领先经济。', 'D2', 'cmp'),
  'cult': ('A', "Madinat al-Zahra and al-Hakam II's library, reported at 400,000 volumes: with Baghdad and Constantinople a world centre of learning.", '扎赫拉城与哈卡姆二世据称四十万卷之藏书：与巴格达、君士坦丁堡并为世界学术中心。', 'D3', 'cmp'),
  'tech': ('B', "Al-Zahrawi's surgery at al-Hakam II's court and Andalusi astronomy: science without a lasting economic lead.", '宰赫拉威于哈卡姆二世宫廷之外科与安达卢斯天文学：属科学，无持久经济优势。', 'D4', 'row'),
  'soc': ('C', '"Wide prosperity" is not a livelihood fact (G9.3); none is recorded for most of the phase.', '“普遍繁荣”非生计事实（G9.3）；多数年份未见相关记载。', 'D6', 'liv')}, srcs=('hakam_library',))
P('P02131-03', '0 0 0 0 0', 'Tests ordinary on balance: Abd al-Aziz ruled by inheritance until the Byzantine siege of Chandax (960-961).',
  '五项大体一般：阿卜杜·阿齐兹世袭统治，至拜占庭围坎迪亚（960—961年）。', {
  'soc': ('C', "The massacre and enslavement at Chandax came at the fall (961), the phase's end (G4.1).", '坎迪亚之屠杀与奴役在城陷时（961年），即阶段末（G4.1）。', 'D6', 'most')})
P('P00176-17', '+ + + 0 +', 'Order: peace after Bardas Phokas (989); Administration: tax registers and the allelengyon; Law: the land laws (996) enforced; Integration: Bulgaria and Antioch held.',
  '秩序：989年后安宁；行政：税册与连带税；法令：土地法（996年）得行；整合：据保加利亚与安条克。', {
  'econ': ('A', 'Basil II left 200,000 pounds of gold; Constantinople with Cairo and Kaifeng among the largest markets of the world.', '巴西尔二世遗金二十万磅；君士坦丁堡与开罗、开封并为世界最大市场。', 'D2', 'cmp'),
  'mil': ('A', 'Took Cilicia, Antioch (969) and Bulgaria (1018): with the Fatimids and Song a first power of its years.', '取奇里乞亚、安条克（969年）与保加利亚（1018年）：与法蒂玛、宋并为当世一流强权。', 'D1', 'cmp'),
  'cult': ('A', "The conversion of Rus' (988) carried Byzantine faith, script and art north: with Song and Cairo a world centre.", '罗斯皈依（988年）使拜占庭之信仰、文字与艺术北传：与宋、开罗并为世界中心。', 'D3', 'cmp'),
  'tech': ('C', 'Heavy cavalry and Greek fire are Military and inherited (G3.1): the ordinary toolkit of its age.', '重骑兵与希腊火属军事且承自前代（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('B', "Basil II's land laws (996) kept smallholders on their land; relief outside the capital is not recorded.", '巴西尔二世之土地法（996年）保小农之地；都城以外未见赈济记载。', 'D6', 'lab')})
P('P02135-02', '0 + 0 0 0', 'Administration: a working diwan at Palermo; Succession ordinary: Jabir deposed (983): one strong test.',
  '行政：巴勒莫之迪万运作有序；更替一般：贾比尔被废（983年）：仅一项为强。', {
  'mil': ('B', "Destroyed Otto II's army at Stilo (982): one victory (A test, 3), hegemony among its neighbours.", '于斯蒂洛歼奥托二世之军（982年）：一场胜仗（A的检验第3项），称雄邻近。', 'D1', 'one'),
  'tech': ('C', 'Irrigation, citrus, sugar cane and cotton were received from the east (G3.1): the ordinary toolkit of its age.', '灌溉、柑橘、甘蔗与棉花得自东方（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P00316-04', '+ + 0 0 0', 'Order: peace inside al-Andalus under Almanzor to 1009; Administration: a salaried army paid from regular taxes.',
  '秩序：曼苏尔治下安达卢斯境内安宁至1009年；行政：以常规税收供养受饷之军。', {
  'econ': ('B', "Córdoba still the largest city of the West, its revenue swelled by Almanzor's booty: below Cairo and Constantinople.", '科尔多瓦仍为西方最大城市，财赋因曼苏尔之战利品而增：逊于开罗与君士坦丁堡。', 'D2', 'ladE'),
  'mil': ('B', "Almanzor's fifty-odd campaigns sacked Barcelona (985) and Santiago (997): hegemony in Iberia, no reach beyond it.", '曼苏尔出征约五十次，劫巴塞罗那（985年）与圣地亚哥（997年）：称雄伊比利亚，未及其外。', 'D1', 'peer'),
  'tech': ('C', 'Andalusi irrigation and crafts were received and coinage is Economy (G3.1): the ordinary toolkit of its age.', '安达卢斯之灌溉与工艺承自前代，铸币属经济（G3.1）：当世通行技术。', 'D4', 'adopt'),
  'soc': ('C', 'Berber troops and Cordoban resentment are politics; no livelihood fact above or below the ordinary.', '柏柏尔军与科尔多瓦人之不满属政治；未见高于或低于一般之生计事实。', 'D6', 'lab')})
# ---- Southeast Asia
P('P00153-14', '0 0 0 0 0', 'Tests ordinary on balance: a king of kings over principalities with their own lords; Indrapura sacked by Lê Hoàn at the end (982).',
  '五项大体一般：万王之王统辖自有首领之诸地区；末年因陀罗补罗为黎桓所破（982年）。', {
  'cult': ('B', 'The Đồng Dương monastery (875) and the Mỹ Sơn style: a distinct Cham art, read within Champa (A test, 2).', '同阳佛寺（875年）与美山风格：自成一格之占婆艺术，影响限于本国（A的检验第2项）。', 'D3', 'peer')})
P('P00327-09', '0 + 0 - 0', 'Administration: royal officials and temple estates; succession weak: the Koh Ker court (928-944) and the war of 1002-1006.',
  '行政：王室官吏与寺院庄园；更替弱：贡开朝廷（928—944年）与1002—1006年内战。', {
  'tech': ('C', 'The East Baray is counted under Economy (G3.1); brick and sandstone building of the common kind.', '东池计入经济（G3.1）；砖石营建属通行之式。', 'D4', 'g31')})
P('P00435-01', '0 0 0 - 0', "Succession weak: Lê Hoàn's sons fought for the throne (1005); princes governed the provinces.",
  '更替为弱：黎桓诸子争位（1005年）；诸王分镇各地。', {
  'mil': ('B', 'Routed the Song invasion (981) and sacked Indrapura (982): hegemony among its neighbours.', '大败宋军（981年），破因陀罗补罗（982年）：称雄邻近。', 'D1', 'peer')})
# ---- West Asia
P('P00313-10', '- 0 0 - -', "Order, Succession and Integration weak: Mu'nis's revolts, al-Muqtadir killed (932), al-Qahir blinded, the provinces lost to amirs.",
  '秩序、更替与整合皆弱：穆尼斯之叛，穆克塔迪尔被杀（932年），卡希尔被刺瞎，诸省落入埃米尔之手。', {
  'econ': ('B', 'Baghdad still among the largest cities, though revenue was farmed out and the treasury in crisis: below Constantinople.', '巴格达仍为大城之一，然包税而国库窘迫：逊于君士坦丁堡。', 'D2', 'g1all'),
  'cult': ('A', "Al-Tabari's History (915), al-Ash'ari and al-Farabi in Baghdad: with Constantinople and Córdoba a world centre of learning.", '塔巴里之《历史》（915年）、艾什尔里与法拉比在巴格达：与君士坦丁堡、科尔多瓦并为世界学术中心。', 'D3', 'cmp'),
  'tech': ('B', "Al-Razi's medicine and al-Battani's tables: science at the frontier, without a lasting economic or military lead (§4.4).", '拉齐之医学与巴塔尼之历表：科学居前沿，然无持久经济或军事优势（§4.4）。', 'D4', 'row'),
  'soc': ('B', "Baghdad's hospitals, waqfs and water supply: one city, the rest of Iraq not reached (A test, 3).", '巴格达之医院、瓦克夫与供水：仅一城，未及伊拉克其余地区（A的检验第3项）。', 'D6', 'one')})
P('P00359-05', '0 0 0 0 0', 'Tests ordinary on balance: Ashot II fought a rival king (914-921); Abas I then kept a quarter-century of peace.',
  '五项大体一般：阿绍特二世与对立之王交战（914—921年）；阿巴斯一世其后保境安宁二十余年。', {
  'mil': ('B', 'Ashot II the Iron drove out the Sajids and recovered the kingdom: hegemony among its neighbours.', '铁腕阿绍特二世逐萨吉家，收复国土：称雄邻近。', 'D1', 'peer'),
  'cult': CC('D3')})
P('P00370-02', '0 0 0 0 0', 'Tests ordinary on balance: Abu Tahir and his brothers ruled jointly from al-Ahsa; no revolt recorded.',
  '五项大体一般：阿布·塔希尔兄弟于哈萨共治；未见叛乱记载。', {
  'econ': ('C', 'Tribute from Baghdad and the pilgrims is plunder, not production: an ordinary oasis economy.', '巴格达与朝觐者之贡赋属掠取，非生产：一般绿洲经济。', 'D2', 'row'),
  'mil': ('B', 'Nearly took Baghdad (927) and sacked Mecca (930): hegemony among its neighbours, no lasting conquest.', '几取巴格达（927年），劫掠麦加（930年）：称雄邻近，未有持久之征服。', 'D1', 'peer'),
  'soc': ('C', "Nasir-i Khusraw's loans and exemptions describe al-Ahsa in 1051, after the phase (G4.2).", '纳西尔·霍斯陆所记之借贷与免税属1051年之哈萨，在阶段之后（G4.2）。', 'D6', 'g42')})
P('P00402-01', '0 0 0 0 0', 'All five tests ordinary: Mardavij conquered Jibal and held it; his murder (935) ends the phase.',
  '五项皆一般：马尔达维吉征服吉巴勒并据守；其遇刺（935年）为阶段终点。', {
  'econ': ('C', 'The revenues of Jibal and its towns: an ordinary agrarian economy taken by conquest.', '吉巴勒及其城镇之税收：以征服所得之一般农业经济。', 'D2', 'row'),
  'mil': ('B', 'Took Jibal, Isfahan and Tabaristan in four years: hegemony among its neighbours (A test, 4).', '四年内取吉巴勒、伊斯法罕与塔巴里斯坦：称雄邻近（A的检验第4项）。', 'D1', 'peer'),
  'cult': CC('D3')})
P('P00406-04', '0 0 0 0 0', 'Tests ordinary on balance: three brothers shared Fars, Jibal and Iraq under the eldest as senior amir.',
  '五项大体一般：三兄弟以长兄为首分治法尔斯、吉巴勒与伊拉克。', {
  'econ': ('B', 'Fars and Jibal, and Iraq from 945: rich provinces, clearly above the ordinary, below Constantinople.', '法尔斯与吉巴勒，945年后兼伊拉克：富庶诸省，明显高于一般，逊于君士坦丁堡。', 'D2', 'ladE'),
  'mil': ('B', 'Took Fars, Jibal and Baghdad (945): hegemony among its neighbours, with the Samanids and Hamdanids as rivals.', '取法尔斯、吉巴勒与巴格达（945年）：称雄邻近，与萨曼、哈姆丹并立。', 'D1', 'peer')})
P('P00362-01', '0 - 0 0 0', 'Administration weak: rule through the house and tribal allies, with no standing offices; the other tests ordinary.',
  '行政为弱：经家族与部落盟友统治，无常设官署；余项一般。', {'econ': JAZ})
P('P01405-02', '0 0 0 0 -', 'Integration weak: governors and the Bedouin tribes revolted repeatedly; the other tests ordinary.',
  '整合为弱：总督与贝都因诸部屡叛；余项一般。', {
  'econ': ('C', 'Northern Syrian trade and Jaziran lands: an ordinary agrarian economy.', '北叙利亚之贸易与杰济拉诸地：一般农业经济。', 'D2', 'row'),
  'mil': ('B', 'Raided Byzantine Anatolia almost yearly for two decades, until Aleppo was sacked (962): a leading rival among its neighbours.', '二十年间几乎年年攻入拜占庭安纳托利亚，至阿勒颇被劫（962年）：邻邦间之主要对手。', 'D1', 'peer'),
  'cult': ('B', 'Al-Mutanabbi, Abu Firas and al-Farabi at one court: breadth of one court only (A test, 3).', '穆太奈比、阿布·菲拉斯与法拉比同在一廷：仅一廷而已（A的检验第3项）。', 'D3', 'one')})
P('P00362-02', '0 - 0 0 0', 'Administration weak: rule through the house, its household troops and tribal allies; Mosul lost to the Buyids twice.',
  '行政为弱：经家族、扈从与部落盟友统治；两度失摩苏尔于布韦希。', {'econ': JAZ})
P('P00406-06', '+ + 0 0 +', "Order: Baghdad's peace restored; Administration: the diwans and the post under one vizier; Integration: Iraq, Fars, Jibal and Kerman united.",
  '秩序：巴格达复归安宁；行政：诸迪万与驿传统于一维齐尔；整合：统一伊拉克、法尔斯、吉巴勒与克尔曼。', {
  'mil': ('B', 'United the Buyid lands and forced the Ziyarids and Hamdanids to submit: hegemony among its neighbours.', '统一布韦希诸地，迫齐亚尔与哈姆丹臣服：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', "Al-Farisi's grammar and the poets of Adud al-Dawla's court: one court (A test, 3); the hospital is Social welfare.", '法里西之语法学与阿杜德·道拉宫廷诗人：一廷而已（A的检验第3项）；医院计入民生。', 'D3', 'one'),
  'tech': ('C', 'The Band-i Amir weir was built in Fars before 976 (G4.2): the ordinary toolkit of its age.', '阿米尔堰建于976年前之法尔斯（G4.2）：当世通行技术。', 'D4', 'g42'),
  'soc': ('B', "Baghdad's canals, bridges and markets restored and the Adudi hospital founded (982).", '修复巴格达之运河、桥梁与市场，建阿杜德医院（982年）。', 'D6', 'lab')})
P('P01405-04', '0 0 0 0 0', "Tests ordinary on balance: Sa'd al-Dawla and his son ruled through household troops, pressed by Byzantium and the Fatimids.",
  '五项大体一般：萨德·道拉父子经扈从统治，受拜占庭与法蒂玛之逼。')
P('P00428-02', '+ 0 0 0 0', 'Order: Badr held the Zagros in peace for over thirty years; the other tests ordinary: one strong test.',
  '秩序：巴德尔保扎格罗斯安宁三十余年；余项一般：仅一项为强。', {
  'soc': ('B', "Badr's caravanserais and yearly alms over thirty-six years: one ruler's charity (B at most).", '巴德尔三十六年间之商队驿站与岁施：一君之施济（至多B）。', 'D6', 'one')})
P('P00406-07', '- 0 0 - -', "Order, Succession and Integration weak: Adud al-Dawla's sons fought over Iraq, Fars and Jibal for three decades.",
  '秩序、更替与整合皆弱：阿杜德·道拉诸子争夺伊拉克、法尔斯与吉巴勒三十年。', {
  'tech': ('C', 'Qanats and the irrigation of the Iranian plateau were inherited: the ordinary toolkit of its age.', '伊朗高原之坎儿井与灌溉承自前代：当世通行技术。', 'D4', 'adopt')})
# ---- Western Europe
P('P00235-04', '0 + + 0 0', 'Administration: shires, hundreds and writs; Law: the codes of Æthelstan and Edgar; Succession ordinary: the kingdom split between Eadwig and Edgar (957-959).',
  '行政：郡、百户区与令状；法令：埃塞尔斯坦与埃德加之法典；更替一般：二王分治（957—959年）。', {
  'econ': ('B', "A single silver penny reminted every few years (Edgar's reform, 973): a monetary innovation, below Constantinople and Córdoba.", '统一银便士定期重铸（埃德加改革，973年）：货币创新，逊于君士坦丁堡与科尔多瓦。', 'D2', 'ladE'),
  'mil': ('B', 'Brunanburh (937) and York won (954): first among the kingdoms of Britain.', '布鲁南堡之役（937年），取约克（954年）：不列颠诸国之首。', 'D1', 'peer'),
  'cult': ('B', 'The Benedictine reform of Dunstan and Æthelwold and the Winchester school: read within England (A test, 2).', '邓斯坦与埃塞尔沃尔德之本笃会改革及温切斯特学派：影响限于英格兰（A的检验第2项）。', 'D3', 'peer')})
P('P00235-05', '- + 0 0 -', 'Administration: the geld assessed on hides; Order and Integration weak: Danish armies at large from 991, the north submitting to Sweyn (1013).',
  '行政：按海德征丹麦金；秩序与整合为弱：991年起丹麦军纵横，北方降于斯温（1013年）。', {
  'econ': ('B', 'The geld raised tens of thousands of pounds of silver from a coined economy: a fiscal feat, below Constantinople and Cairo.', '丹麦金征得数万镑白银：财政之能，逊于君士坦丁堡与开罗。', 'D2', 'ladE'),
  'cult': ('B', "Ælfric's and Wulfstan's English prose: read within England (A test, 2).", '埃尔夫里克与伍尔夫斯坦之英语散文：影响限于英格兰（A的检验第2项）。', 'D3', 'peer')})

# ================================================================ THE REST, BY RULE (Governance cells other than C, and a few lines)
Q('P00396-01', '0 0 0 0 0', 'Tests ordinary on balance: the Gao house kept three prefectures for half a century by deference to every court.', '五项大体一般：高氏以事奉诸朝保三州半个世纪。')
Q('P00405-01', '+ 0 0 0 +', 'Order: Sichuan at peace for two decades; Integration: Dongchuan, Shannan West, Qin and Feng held under one court.', '秩序：蜀中安宁二十年；整合：东川、山南西道与秦、凤二州统于一廷。')
Q('P00416-02', '+ 0 0 0 0', "Order: Liu Congxiao's Quanzhou without revolt; the other tests ordinary: one strong test.", '秩序：留从效治下泉州无叛；余项一般：仅一项为强。')
Q('P00382-02', '+ + 0 0 0', 'Order: thirty years without revolt; Administration: a standing corps kept the dykes and the Hangzhou seawall.', '秩序：三十年无叛；行政：设常备之兵修治堤堰与杭州海塘。')
Q('P00422-03', '0 + + 0 0', 'Administration: the land survey and tax equalisation (958); Law: the Da Zhou Xingtong (958); the other tests ordinary.', '行政：均田括地（958年）；法令：《大周刑统》（958年）；余项一般。')
Q('P00426-01', '0 + + 0 +', 'Administration: examinations and fiscal commissioners; Law: the Song Xingtong (963); Integration: the southern states absorbed; Order ordinary: the Sichuan rising (993).', '行政：科举与转运使；法令：《宋刑统》（963年）；整合：并南方诸国；秩序一般：蜀中起事（993年）。')
Q('P00385-04', '- + 0 0 0', "Order weak: the Kutama revolts and Abu Yazid's rising (943-947); Administration: diwans at Mahdia.", '秩序为弱：库塔马人之叛与阿布·叶齐德起事（943—947年）；行政：马赫迪耶之诸迪万。')
Q('P00349-05', '0 0 0 0 0', "Tests ordinary on balance: Yaśaskara, chosen by an assembly of brahmins, ruled justly by Kalhana's account; no test reads strong.", '五项大体一般：耶舍斯迦罗由婆罗门会议推立，据迦尔诃那所记为治公正；无一项可判为强。')
Q('P00342-06', '0 + 0 - 0', "Administration: royal officials and village assemblies; Succession weak: Aditya II murdered (969) and Uttama's disputed accession.", '行政：王室官吏与村社议会；更替为弱：阿迭多二世被刺（969年），乌塔摩继位有争。')
Q('P00351-05', '0 0 0 0 0', "Tests ordinary on balance: al-Maqdisi praised its government; one traveller's report, no test reads strong.", '五项大体一般：穆卡达西称其政事；仅一位旅行者之记载，无一项可判为强。')
Q('P00352-05', '0 0 0 + +', 'Succession: co-rulers named in each generation for eighty years; Integration: Capua and Benevento held together from 900.', '更替：八十年间每代皆立共治者；整合：900年起卡普阿与贝内文托合治。')
Q('P00316-07', '- + 0 0 0', "Order weak: Ibn Hafsun's revolt held much of the south until 928; Administration: the provinces brought back under the emir's officials.", '秩序为弱：伊本·哈夫松之叛据南方大片地区至928年；行政：诸省渐归埃米尔官吏治下。')
Q('P00293-07', '0 0 0 0 0', "Tests ordinary on balance: Peter's brothers revolted (928, 930) and Serbia was lost (933), but the tsardom held.", '五项大体一般：彼得诸弟起事（928、930年），失塞尔维亚（933年），然帝国未失。')
Q('P00431-01', '0 + 0 0 +', "Administration: ten army circuits (971) and ranked officials; Integration: the twelve warlords' lands held under one court.", '行政：十道军（971年）与品级官吏；整合：十二使君之地统于一廷。')
Q('P00406-05', '0 0 0 0 0', 'Tests ordinary on balance: three Buyid branches under a senior amir, the caliph kept as a figurehead, the army paid in iqta.', '五项大体一般：布韦希三支奉一长，哈里发为傀儡，以伊克塔供养军队。')
Q('P00394-01', '0 0 0 0 0', "Tests ordinary on balance: Hywel's laws were written down only in the thirteenth century; his rule over most of Wales lasted eight years.", '五项大体一般：豪厄尔之法至十三世纪方成文；其统辖威尔士大部仅八年。')
Q('P02083-02', '+ + 0 0 0', "Order: no baronial war after the 940s, the peasants' rising (996) put down; Administration: vicomtes collecting the duke's revenue.", '秩序：940年代后无贵族之战，农民起事（996年）平定；行政：子爵征收公爵岁入。')
Q('P00247-06', '0 0 0 0 0', 'Tests ordinary on balance: Máel Sechnaill was high king (980-1002, 1014-1022) over kings who kept their own realms.', '五项大体一般：梅尔·塞克奈尔为至高王（980—1002、1014—1022年），诸王各保其国。')
Q('P00198-08', '0 0 0 0 0', "Tests ordinary on balance: Brian took the hostages of every province, but the other kingdoms kept their own kings (G8.1).", '五项大体一般：布赖恩收各省人质，然诸国仍各有其王（G8.1）。')
Q('P00386-02', '- 0 0 - 0', 'Order and Succession weak: a mutiny killed Wang Rong and his clan (921); Zhenzhou besieged to its fall (922).', '秩序与更替为弱：兵变杀王镕及其族（921年）；镇州被围至陷落（922年）。')
Q('P00384-03', '- 0 0 - -', 'Order, Succession and Integration weak: five rulers killed in twenty years and the Yin state split off (943).', '秩序、更替与整合皆弱：二十年五主被弑，殷国分立（943年）。')
Q('P00408-01', '- 0 0 0 -', "Order and Integration weak: governors' revolts (937, 941) and a court under Liao suzerainty, until the Liao took Kaifeng (947).", '秩序与整合为弱：节度使之叛（937、941年），朝廷奉辽为宗主，至辽陷开封（947年）。')
Q('P01520-01', '- 0 0 - 0', 'Order and Succession weak: Li Renda killed his monk-emperor and changed masters three times in two years.', '秩序与更替为弱：李仁达弑其僧帝，两年三易其主。')
Q('P00381-03', '- 0 0 - -', 'Order, Succession and Integration weak: the Ma brothers fought for the throne until Southern Tang took Changsha (951).', '秩序、更替与整合皆弱：马氏兄弟争位，至南唐取长沙（951年）。')
Q('P00414-01', '- 0 - 0 0', "Order and Law weak: three governors' revolts (948-949) and the ministers massacred (950).", '秩序与法令为弱：三镇叛乱（948—949年），诛杀大臣（950年）。')
Q('P01513-01', '- 0 0 - 0', 'Order and Succession weak: governors killed twice in five years; then harsh law and spies.', '秩序与更替为弱：五年两度弑帅；其后严刑与密探。')
Q('P02128-05', '- 0 0 - 0', "Order and Succession weak: a contested accession and Queen Adelaide's captivity.", '秩序与更替为弱：继位有争，阿德莱德王后被囚。')
Q('P00304-03', '- 0 0 - 0', 'Order and Succession weak: Sancho I deposed (958), rival kings (982-984) and regencies.', '秩序与更替为弱：桑乔一世被废（958年），对立之王（982—984年）与摄政。')
Q('P02128-06', '- 0 0 0 -', 'Order and Integration weak: kings as German vassals, at war with their magnates, the eastern marches lost.', '秩序与整合为弱：诸王为德意志之附庸，与权贵交战，失东部边区。')
Q('P01597-03', '- 0 0 - 0', 'Order and Succession weak: a usurper who murdered his lord and called in the Southern Han.', '秩序与更替为弱：篡位者弑其主并引南汉入境。')
Q('P00412-03', '- 0 0 0 -', "Order and Integration weak: local strongmen rose against the regent's court.", '秩序与整合为弱：各地豪强起而反抗摄政之廷。')
Q('P00412-02', '- 0 0 0 -', 'Order and Integration weak: two kings sharing a weakening throne amid local warlords.', '秩序与整合为弱：二王共治日衰之位，地方豪强并起。')
Q('P00313-11', '- - 0 - -', "Order, Administration, Succession and Integration weak: rival amirs fought for Baghdad and its revenues; al-Muttaqi blinded (944).", '秩序、行政、更替与整合皆弱：诸埃米尔争夺巴格达及其财赋；穆塔基被刺瞎（944年）。')
Q('P01405-03', '- 0 0 0 -', 'Order and Integration weak: rebel ghulams held Aleppo and the western lands passed to Byzantium.', '秩序与整合为弱：叛乱之古拉姆据阿勒颇，西部诸地归拜占庭。')
Q('P00321-03', '0 0 0 0 0', "Tests ordinary on balance: Theodosius III's anarchy ended with Bagrat's accession (978) under David of Tao's protection.", '五项大体一般：狄奥多西三世之乱以巴格拉特在陶之大卫保护下即位（978年）而止。')
Q('P00393-03', '0 0 0 0 0', 'Tests ordinary on balance: the house kept Tarom after Azerbaijan passed to the Rawwadids (979).', '五项大体一般：阿塞拜疆归拉瓦德后，家族仍保塔罗姆（979年）。')
Q('P00339-09', '- 0 0 - -', 'Order, Succession and Integration weak: rival kings elected by the magnates and royal power reduced to a few domains.', '秩序、更替与整合皆弱：权贵另立之王相争，王权仅及数处领地。')
Q('P01426-02', '- 0 0 - 0', 'Order and Succession weak: rival kings with brief reigns.', '秩序与更替为弱：诸王相争，在位皆短。')
Q('P01510-02', '0 0 - 0 0', 'Order ordinary as a Later Tang vassal for most of the phase; Law weak: "killings every day" in the siege of 928-929.', '秩序一般：多数年份为后唐藩属；法令为弱：928—929年围城中“日有杀戮”。')
Q('P00399-01', '0 0 - 0 0', "Order ordinary until Duan Siping's rising ended the phase (937); Law weak: Yang Ganzhen's harsh rule.", '秩序一般：至段思平起事（937年）终结本阶段；法令为弱：杨干贞为政苛暴。')
Q('P01518-02', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): a change of house (976) and weak princes after 989, no civil war recorded.', '证据有限；五项无从判读（G5）：976年易姓，989年后诸王孱弱，未见内战记载。')
SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z: ('C', e, z, 'D10', 'def')
REST_CELLS = {
 'P00386-02': {'soc': SOCC('The siege of Zhenzhou (921-922) and famine in one city, with no death toll of about a tenth recorded.', '镇州之围（921—922年）及一城之饥，未见约十分之一人口死亡。')},
 'P01510-02': {'soc': SOCC('The clan massacre (921) is repression and the siege came at the end; no death toll of about a tenth.', '灭族（921年）属镇压，围城在末期；未见约十分之一人口死亡。', 'rep'),
               'econ': ECC('Failing to supply passing armies is not a breakdown; no famine recorded.', '未能供给过境之军非经济崩坏；未见饥荒记载。')},
 'P00139-12': {'soc': SOCC('The sack of Gyeongju (927) opened the phase; no famine or death toll of about a tenth recorded.', '庆州被劫（927年）在阶段之始；未见饥荒或约十分之一人口死亡。'),
               'econ': ECC('The sack of Gyeongju (927) opened the phase; no breakdown recorded after it.', '庆州被劫（927年）在阶段之始；其后未见崩坏记载。')},
 'P00384-03': {'soc': SOCC('Civil war and heavy levies, with no famine or death toll of about a tenth recorded.', '内战与重赋，未见饥荒或约十分之一人口死亡。')},
 'P01518-01': {'soc': SOCC('Liao raids took captives and broke forts, with no death toll of about a tenth recorded.', '辽军掳掠并毁堡垒，未见约十分之一人口死亡。'),
               'econ': ECC('Limited evidence; too poor to send its own embassies, but no breakdown recorded.', '证据有限；贫弱不能自遣使，然未见崩坏记载。')},
 'P01520-01': {'soc': SOCC('The siege of Fuzhou, with no death toll of about a tenth recorded.', '福州之围，未见约十分之一人口死亡。'),
               'econ': ECC('Limited evidence; one prefecture with no fiscal record and no breakdown recorded.', '证据有限；一州而无财政记载，亦未见崩坏。')},
 'P00381-03': {'soc': SOCC('Changsha sacked (950) in a civil war, with no death toll of about a tenth recorded.', '内战中长沙被劫（950年），未见约十分之一人口死亡。')},
 'P00423-01': {'soc': SOCC('Heavy conscription and 35,220 registered households by 979, with no famine or death toll recorded.', '征兵繁重，至979年仅登记三万五千余户，未见饥荒或死亡记载。'),
               'econ': ECC('Poor Shanxi paying tribute to the Liao, with no breakdown recorded.', '贫瘠之河东向辽纳贡，未见崩坏记载。')},
 'P01518-02': {'soc': SOCC('Tens of thousands of refugees fled to Goryeo (979), with no famine or death toll recorded.', '数万流民投奔高丽（979年），未见饥荒或死亡记载。'),
               'econ': ECC('Limited evidence; horses and arrows sent as tribute, no breakdown recorded.', '证据有限；以马与箭入贡，未见崩坏记载。')},
 'P00326-05': {'tech': ('B', 'Arabic astronomy and the astrolabe reached western Christendom through Ripoll, where Gerbert studied.', '阿拉伯天文学与星盘经里波尔传入西方基督教世界，热尔贝曾就学于此。', 'D9', 'reg')},
 'P00362-03': {'econ': ('B', 'Abu Taghlib among the richest princes of his day, with great cash reserves from Jazira grain.', '阿布·塔格利卜为当时最富之君主之一，以杰济拉谷物积巨款。', 'D9', 'reg')},
 'P02475-02': {'mil': ('B', "Captured the rulers of Shirvan and al-Bab (912) and arbitrated Derbent's successions: hegemony among its neighbours.", '俘希尔万与巴卜之君（912年），裁断杰尔宾特之继位：称雄邻近。', 'D9', 'reg')},
 'P00405-01': {'tech': ('C', 'The Chengdu printing of the classics (953) used a technique received from Tang: the ordinary toolkit of its age.', '成都刻印经书（953年）所用乃承自唐之技术：当世通行技术。', 'D10', 'adopt'),
               'soc': ('C', '"Peace and prosperity" is not a livelihood fact (G9.3); none is recorded.', '“安定富庶”非生计事实（G9.3）；未见相关记载。', 'D10', 'liv')},
 'P00405-03': {'tech': ('C', 'Printing at Chengdu continued a technique received from Tang: the ordinary toolkit of its age.', '成都刻印沿袭承自唐之技术：当世通行技术。', 'D10', 'adopt')},
 'P00426-01': {'soc': ('C', "The ever-normal granaries were restored only in 992, at the phase's end (G4.1); no other livelihood fact recorded.", '常平仓至992年方复设，在阶段末（G4.1）；未见其他生计事实。', 'D10', 'most')},
 'P00472-08': {'econ': ECC('Herding on the frontier prefectures, with horses sent as tribute: an ordinary pastoral economy.', '边州畜牧，以马入贡：一般游牧经济。')},
 'P00321-03': {'mil': ('C', "The throne was settled by Tao's intervention (978); no war lost on its own frontiers recorded (G4.1).", '王位由陶之干预而定（978年）；未见边境败绩记载（G4.1）。', 'D10', 'most')},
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

# This part of E04 = phases with their mid-year from 920 up to, not including, 1000
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 920 <= (int(p['start']) + int(p['end'])) / 2 < 1000
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1'))
assert len(SCOPE) == 232, len(SCOPE)
assert len(FIRST) == 56, len(FIRST)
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
    zh_parts = [f'{SES} {PART}（评分标准{RUBRIC}）：' + ('第一组，六项维度均对照E04阶梯判读。' if first else
                '按规则处理（无A、S，不在前三十，无标签问题）：治理依五项检验，措辞改为世界参照；余项维持。')]
    if sid in RUNGS:
        en_parts.append('Ladder rung of E04: a cell that differs from the ladder is listed for the M1d close (D11).'); zh_parts.append('E04阶梯之一级：与阶梯不同之格列入M1d收尾（D11）。')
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
