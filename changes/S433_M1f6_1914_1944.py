"""S433 — Stage M1f-6: re-grade of the phases with their mid-year from 1914 up to, not including, 1945 (ladder era
E10, the sixth of the fourteen M1f sessions) under rubric v4.5.

Scope (roadmap Stage M1, M1f; S427 D0-D11 a). 206 phases have their mid-year from 1914 to 1944 and are not yet on rubric
4.x; no anchor falls in the scope. First set, all six dimensions read: 101 phases (the S427 list), eleven E10 rungs among
them (the United States 1933-1945, the United Kingdom 1922-1945, the USSR 1928-1939, Germany 1933-1939, Japan 1932-1945,
France 1936-1940, the Netherlands 1917-1940, Belgium 1918-1940, Fascist Italy, Nanjing China, Atatürk's Türkiye). The other
105 follow by rule. Every touched row records rubric 4.5 and a note naming the session, the Governance tests and the G8.3
result, each changed or re-worded cell with its decision and reason, and the source keys (Xuhui's standing instruction,
S379). This file keeps the earlier sessions' rule tables (copied from S432_M1f5_1881_1913.py) and adds its own after the
line "S433 additions".

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-04-S433-M1f6-1914-1944.md):
  D1  Military: A for the great powers with the comparison named; A->B for regional leaders (Poland, Finland, Paraguay,
      the Rif, the Dervish State, the CFLN); D only with an invader or patron named; occupations inside the phase D.
  D2  Economy: A needs the top tenth, B about the upper fifth or a notable fiscal or monetary innovation (S427 D4 a).
  D3  Culture: A with the comparison named; one movement, city or school B; new universities and school policy C.
  D4  Technology: arms to Military; received techniques C; A with the comparison named.
  D5  Governance, first set: every line in the five-test form, grade by G8.3.
  D6  Count check at 1914, 1929 and 1944 (few polities in force).
  D7  Bondage: Ethiopia's slaves (about a fifth), Tibet's serfs, the Soviet collective farmers bound by the passport law
      of 1932, Germany's forced labourers with its war dead.
  D8  Colonial tolls in a stored empire (G9.2 reading 4): the influenza in India and the Bengal famine for the United
      Kingdom (B), the Netherlands Indies (C), the Congo (C).
  D9  Catastrophes (G9.2): the USSR 1939-1945, Iran, Armenia, the Dervish State, the NDH D; China 1937-1945, Finland,
      France 1914-1919, Vichy, Greece and the civil-war states C with the toll named.
  D10 Economy breakdowns read with G4.1: D where a breakdown fills a short phase or recurs; named otherwise.
  D11 V-Dem bottom fifth (<= 20th pct), as S430-S432.
  D12 Schooling with life expectancy above the middle: B (G9.3); A needs the top tenth.
  D13 The eleven E10 rungs: Germany, the Netherlands and Belgium Economy A->B, the USSR Economy A->B, Nanjing China
      Economy and Military C->D, Japan Social welfare D->C, the US Social welfare A->B; the others at the ladder.
  D14 Wording by rule, grade unchanged.
  D15 The rest by rule (105 phases): Governance on the five tests.
Run from the repo root:  python changes/S433_M1f6_1914_1944.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S433'                           # the log's session: set before Data() (S418-S421 logged as S417)
PART = 'M1f-6'
RUBRIC = '4.5'
TODAY = '2026-12-04'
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


# ---------------------------------------------------------------- S407 additions
RS.update({
 'local': ('forms read within their own land, not taken up by other peoples across a macro-region (A test, 2; §4.3 A).',
           '其文化形式影响限于本土，未为一大区域内其他民族所接受（A的检验第2项；§4.3 A）。'),
 'ladE5': ("read against the ladder's E05 rungs: below the era's leaders in this dimension (G1, rubric §6).", '对照E05阶梯重读：此维度不及当世领先者（G1、§6）。'),
 'raise': ("re-read against the world of the phase's years: it stood with the leaders for most of them (G1, at every grade; G4.1).",
           '以本阶段年代之世界重读：多数年份与领先者并列（G1，各等级皆然；G4.1）。'),
 'livup': ('a named livelihood fact held for most of the phase (G9.3); deaths below a tenth leave B possible (G9.2).',
           '有贯穿多数年份之具名生计事实（G9.3）；死亡不及十分之一，可评B（G9.2）。'),
 'other': ('rule over people of other faiths is not a livelihood fact; D needs famine, deaths of about a tenth or bondage (G9, G10).',
           '统治异教人口非生计事实；评D须饥荒、约十分之一人口死亡或人身依附（G9、G10）。'),
 'long': ('no datable turning point inside the phase: kept whole with its "Long phase:" note and graded on most of its years (G4.6; D8 a).',
          '阶段内无可定年之转折：保留原阶段并附“长阶段：”备注，按多数年份评定（G4.6；D8 a）。'),
 'patron': ('the D row reads "survives by tribute or a patron": the line names the patron (§4.2 D).', 'D档原文为“依靠纳贡或庇护存续”：理由写明庇护者（§4.2 D）。'),
})
SOURCES = [
 ('nizam_mulk_seljuk', 'Encyclopaedia Britannica, "Nizam al-Mulk"; enwiki "Nizam al-Mulk" and "Malik-Shah I"; K. M. Setton (ed.), A History of the Crusades, vol. 1, ch. 5 (Wisconsin) (read through search extracts, S407)',
  'https://www.britannica.com/biography/Nizam-al-Mulk-Seljuq-vizier',
  "Nizam al-Mulk ran the civil administration as vizier from 1064 to 1092 through the diwans and his dependants, refined the iqta as revocable assignments for military pay, and founded the Nizamiyya madrasas, which supported students, teachers and libraries; Malik-Shah's uncle Qavurt was defeated near Hamadan (1074). Source for S407 D5, D6, D7 (the Seljuk rung 1072-1092)."),
 ('huizong_welfare', 'A. Goldschmidt, "Reacting to Epidemics: The Innovative Imperial Public Health System during the Late Northern Song Dynasty", Chinese Medicine and Culture 6.1 (2023), pp. 68-75; Journal of Song-Yuan Studies 44 (2014), pp. 139-173, on Cai Jing\'s reforms (read through search extracts, S407)',
  'https://doi.org/10.1097/MC9.0000000000000041',
  "Under Huizong (1100-1126) and his councillor Cai Jing the Northern Song state set up an empire-wide public health and relief system: poorhouses (juyang yuan), public hospitals (anji fang, from 1102) and paupers' cemeteries, beside the state schools. Source for S407 D6 (Northern Song 1100-1127 Social welfare B)."),
 ('pantokrator_typikon', 'R. Jordan (trans.), "Pantokrator: Typikon of Emperor John II Komnenos", in Byzantine Monastic Foundation Documents (Dumbarton Oaks, 2000), pp. 725-781; Hektoen International, "Byzantium: origin of the modern hospital" (read through search extracts, S407)',
  'https://artofthemiddleages.com/s/main/item/4390',
  "John II's typikon of 1136 set up at the Pantokrator a hospital of fifty beds in five wards, one for women, each with two physicians and assistants, an outpatient service, an old people's home and a leprosarium; physicians taught medicine there. Source for S407 D6 (Byzantium 1081-1185 Social welfare B)."),
 ('clement_iii_rome', 'enwiki "Antipope Clement III" and "Pope Urban II"; Encyclopedia.com, "Clement III, Antipope"; Britannica, "Sack of Rome (1084)" (read through search extracts, S407)',
  'https://en.wikipedia.org/wiki/Antipope_Clement_III',
  "Henry IV took most of Rome in March 1084 and had Clement III enthroned; Robert Guiscard's Normans drove him out and sacked the city (May 1084); Victor III and Urban II were elected outside Rome, Clement was back in Rome by 1089 and was forced out only in 1098, his party abandoning Castel Sant'Angelo in August 1098. Source for S407 D5 (Papal States 1059-1122 Governance D)."),
 ('mitakshara_kalyani', 'enwiki "Mitakshara" and "Vijnaneshvara", after P. V. Kane, History of Dharmasastra I.2 (1975) and R. Lingat, The Classical Law of India (1973) (read through search extracts, S407)',
  'https://en.wikipedia.org/wiki/Mit%C4%81k%E1%B9%A3ar%C4%81',
  "Vijnaneshvara wrote the Mitakshara at the court of Vikramaditya VI at Kalyani in the late 11th century; it became the authority on inheritance and family law in most of India except Bengal and Assam, where the Dayabhaga prevailed. Source for S407 D3 (the Western Chalukyas 1076-1126 Culture A)."),
 ('cahokia_scale', 'USC Scalar, "Archaeology of Complex Societies: Cahokia"; Society of Architectural Historians Archipedia, "Cahokia Mounds State Historic Site"; Frontiers in Sustainable Cities 1 (2019), "Cahokia" (read through search extracts, S407)',
  'https://sah-archipedia.org/node/12927',
  'Cahokia grew suddenly about 1050; most estimates of its people in 1100-1200 fall between 10,000 and 20,000; Monks Mound (291 by 236 m, 30 m high) and the levelled Grand Plaza of some 50 acres were planned from the start and built by hand, the town drawing rural labour into public works; a palisade enclosed the central precinct later in the 12th century. Source for S407 D7 (the Cahokia rung).'),
]
RUNGS = {'P00471-02', 'P02462-01'}
ANCHORS = {'P00426-02'}               # no anchor has its mid-year in 1075-1149; anchor 3 kept in the set as a guard
RUNGTXT = ('first set, all six dimensions read against the E05 rungs (Northern Song 997-1100, the Seljuks 1072-1092, '
           'the Fatimids 969-1021, the Cholas 985-1044, Cambodia 1177-1218, the Almohads 1163-1213, Cahokia 1050-1200).')
LONGSET = {'P00373-01', 'P01593-02'}
LONGNOTE = {
 'P00373-01': ('Long phase: the Chimú state of the Moche valley is dated by archaeology and a later dynastic tradition (Taycanamo) only, with no datable turning point between the founding of Chan Chan and the conquests beyond the valley. ',
               '长阶段：莫切谷之奇穆国仅凭考古与后世王统传说（泰卡纳莫）断代，自昌昌建城至谷外征服之间无可定年之转折。'),
 'P01593-02': ('Long phase: Haripunjaya is known from inscriptions and later chronicles only, with no datable turning point between the divergence of its art and the conquest by Mangrai (1292). ',
               '长阶段：哈里奔猜仅见于碑铭与后世编年，自其艺术自成一格至孟莱征服（1292年）之间无可定年之转折。'),
}
RULES.update({
 ('tech', 'Standard techniques of the region.'): NOADV,
 ('tech', 'Mounted archery of the steppe with oasis crafts.'): ('Mounted archery and oasis crafts' + TK, '骑射与绿洲工艺' + TKZ),
 ('cult', 'Ordinary output in the Arabic Islamic tradition.'): ('Mosques and Arabic letters in the common forms of its age; no work of note.', '清真寺与阿拉伯文字循当世通行之式；无著名作品。'),
 ('cult', 'Ordinary output in the Arabic-Islamic tradition.'): ('Mosques and Arabic letters in the common forms of its age; no work of note.', '清真寺与阿拉伯文字循当世通行之式；无著名作品。'),
 ('cult', 'Ordinary output in the Persianate Islamic tradition.'): ('Mosques and Persian letters in the common forms of its age; no work of note.', '清真寺与波斯文字循当世通行之式；无著名作品。'),
 ('tech', 'Mesoamerican stone and chinampa technique.'): ('Stone building and chinampa farming' + TK, '石构营建与浮田农耕' + TKZ),
 ('econ', 'Oka farming and steppe-border trade.'): ('Farming on the Oka and trade with the herders to the south: an ordinary agrarian economy.', '奥卡河农耕并与南方牧人通商：一般农业经济。'),
 ('cult', 'Ordinary output in the Latin tradition of the East.'): ('Churches and Latin letters in the common forms of its age; no work of note.', '教堂与拉丁文字循当世通行之式；无著名作品。'),
})



# ---------------------------------------------------------------- S408 additions
RS.update({
 'decl': ('decline phases are graded on their actual state, not on inherited prestige (G4.3).', '衰落阶段按实际状况评定，不计余荫（G4.3）。'),
 'sciB': ('science or invention without a lasting economic or military advantage is the Technology B row (G3.1, v4.1; §4.4 A).',
          '科学或发明而无持久之经济或军事优势者属科技B档（G3.1，v4.1；§4.4 A）。'),
 'size': ('size is graded by Area and Population only; a small territory is not a breakdown (G2, §4.1 D).', '规模只由面积与人口体现；疆域狭小不等于崩坏（G2、§4.1 D）。'),
 'noD': ('D needs repeated overrunning or survival by tribute or a patron (§4.2 D); none recorded.', '评D须屡遭侵夺或依纳贡、庇护存续（§4.2 D）；未见。'),
 'fall': ('enslavement and deaths of about a tenth or more of its people in the phase are D (G9.1, G9.2).', '本阶段人口约十分之一以上遭奴役或死亡者为D（G9.1、G9.2）。'),
 'rung': ("a rung read to the ladder's grade (S393 D8; D7 a).", '阶梯之一级按阶梯等级判读（S393 D8；D7 a）。'),
 'ladE5': ("read against the ladder's E05 rungs: below the era's leaders in this dimension (G1, rubric §6).", '对照E05阶梯重读：此维度不及当世领先者（G1、§6）。'),
})
SOURCES = [
 ('song_tech_1200', 'Columbia University, Asia for Educators, "Song Dynasty China: technological advances" (the compass; shipbuilding); enwiki "Science and technology of the Song dynasty" (read through search extracts, S408)',
  'https://afe.easia.columbia.edu/songdynasty-module/tech-compass.html',
  'The first reports of a compass used at sea date to 1119; Song shipbuilders led the world with watertight bulkheads, stern-post rudders and sounding lines; gunpowder weapons (fire lances, bombs) were used against the Jin and later the Mongols. Source for S408 D7 (the Southern Song rung, Technology A).'),
 ('song_community_granary', 'Xu Huailin, "Community granaries of the Southern Song", Journal of Hebei University (Philosophy and Social Science) 42.4 (2017), pp. 1-8; enwiki "Zhu Xi" (read through search extracts, S408)',
  'https://xb-zsb.hbu.edu.cn/EN/Y2017/V42/I4/1',
  'The first community granary was set up in Fujian in 1150; Zhu Xi founded one at Wufu (1168) whose rules, presented to the throne in 1181, became the model for granaries across the empire, beside the official relief granaries. Source for S408 D7 (the Southern Song rung, Social welfare B).'),
 ('kalka_1223', 'Encyclopaedia Britannica, "Battle of the Kalka River"; enwiki "Battle of the Kalka River" and "Subutai"; S. Turnbull, Genghis Khan and the Mongol Conquests 1190-1400 (Osprey), chronology (read through search extracts, S408)',
  'https://www.britannica.com/event/Battle-of-the-Kalka-River',
  'The Mongols took Zhongdu (1215), Kashgar (1218), Otrar and Bukhara (1219), Samarkand (1220) and the cities of Khurasan (1221); Jebe and Subutai rode through Georgia and the Caucasus and beat the Rus\' princes and the Cumans on the Kalka (31 May 1223), the first Mongol victory in Europe. Source for S408 D1 (the Mongol Empire 1206-1227 Military S).'),
 ('marrakesh_bimaristan', 'Abd al-Wahid al-Marrakushi, al-Mu\'jib, as reported by Yabiladi, "Dar al-Faraj, the Marrakech bimaristan"; Muslim Heritage, "Marrakech hospital"; Ostour 20 (Doha Institute, 2024) (read through search extracts, S408)',
  'https://muslimheritage.com/marrakech-hospital/',
  'Ya\'qub al-Mansur (1184-1199) built a hospital in the centre of Marrakesh, described by al-Marrakushi, with physicians such as Abu Ishaq al-Dani as chief, the oldest known in Morocco; the institution spread to other towns only under the Marinids. Source for S408 D7 (the Almohad rung, Social welfare B: one foundation).'),
 ('commune_rome_1143', 'Encyclopaedia Britannica, "Rome: the emergence of the Roman commune"; enwiki "Commune of Rome" and "1159 papal election"; EBSCO Research Starters, "Alexander III" (read through search extracts, S408)',
  'https://www.britannica.com/place/Rome/City-of-the-popes',
  'A revolution of 1143 made Rome a self-governing commune that survived papal and imperial attack until Clement III recognised it (1188); the election of 1159 produced two popes, and Alexander III was exiled from Rome for much of his reign until the peace with Frederick I (1177). Source for S408 D10 (the Papal States 1122-1198, Governance D).'),
 ('norway_civil_wars', 'enwiki "Civil war era in Norway", "Birkebeiner" and "Bagler" (read through search extracts, S408)',
  'https://en.wikipedia.org/wiki/Civil_war_era_in_Norway',
  'From 1130 to 1240 some two dozen rival kings and pretenders waged wars for the throne; from the 1170s the Birkebeiner and the Bagler divided the country, the Bagler holding the Oslofjord area at times, until Duke Skule\'s defeat in 1240. Source for S408 D10 (Norway 1130-1240, Governance D).'),
 ('lalibela_met', 'The Metropolitan Museum of Art, Heilbrunn Timeline, "The Rock-hewn Churches of Lalibela" (K. Windmuller-Luna) (read through search extracts, S408)',
  'https://www.metmuseum.org/toah/hd/lali/hd_lali.htm',
  'Tradition ascribes the eleven churches to King Lalibela (c. 1181-1221), but scholars date the complex to four or five phases between the seventh and thirteenth centuries; they were carved top-down from the rock, and Ethiopia has nearly 200 rock-hewn churches. Source for S408 D3, D4 (the Zagwe under Lalibela).'),
 ('jazari_1206', 'The Metropolitan Museum of Art, "The Elephant Clock", folio from al-Jazari\'s Book of Knowledge of Ingenious Mechanical Devices; Encyclopedia.com (Dictionary of Scientific Biography), "Al-Jazari" (read through search extracts, S408)',
  'https://www.metmuseum.org/toah/works-of-art/57.51.23',
  'Al-Jazari composed the treatise of fifty devices (water clocks, automata, fountains, water-raising machines) for the Artuqid ruler of Amid, Nasir al-Din Mahmud (r. 1201-1222), completed about 1206; many machines derived from earlier, mainly Islamic, models. Source for S408 D4 (the Artuqids of Amid, Technology B).'),
]
RUNGS = {'P00519-02', 'P00513-02', 'P00327-12'}
ANCHORS = {'P00426-02'}               # no anchor has its mid-year in 1150-1224; anchor 3 kept in the set as a guard
RUNGTXT = ('first set, all six dimensions read against the E05 rungs (Northern Song 997-1100, Southern Song 1162-1234, '
           'the Almohads 1163-1213, Cambodia 1177-1218, the Fatimids 969-1021, the Seljuks 1072-1092, the Cholas 985-1044, '
           'France 1226-1328, Cahokia 1050-1200).')
LONGSET = set()
LONGNOTE = {
 'P00421-04': ('Long phase: the sacred kings of Tonga are known from oral genealogies and archaeology only, with no datable turning point between the first Tuʻi Tonga and the division of the office (c. 1470). ',
               '长阶段：汤加圣王仅见于口传世系与考古，自首任图伊汤加至王权分立（约1470年）之间无可定年之转折。'),
}
RULES.update({
 ('cult', 'Ordinary output in the Islamic tradition of its region.'): ('Mosques and Arabic letters in the common forms of its age; no work of note.', '清真寺与阿拉伯文字循当世通行之式；无著名作品。'),
 ('tech', 'The usual technology of medieval Western Europe.'): NOADV,
})


# ---------------------------------------------------------------- S409 additions
RS.update({
 'bal': ('the relief granaries are set against war levies, inflation and the losses of the war: ordinary on balance (G9.3).',
         '赈济仓廪与兵役、通胀及战损相抵：大体一般（G9.3）。'),
 'lost': ('the loss of land and livelihood by a large part of the people counts (G9); the line names it.',
          '大部分人口失去土地与生计者计入（G9）；理由写明之。'),
 'level': ("taken up later by kindred neighbours, not on a level with the era's great centres (A test, 2; §4.3 A).",
           '后为同族邻邦所接受，未能与同时代大中心并列（A的检验第2项；§4.3 A）。'),
 'endD': ('the sack that ended the polity falls at the phase\'s end: graded on most of its years (G4.1); no earlier famine or toll of a tenth.',
          '终结政权之劫掠在阶段末：按多数年份评定（G4.1）；此前未见饥荒或十分之一之死亡。'),
 'rung': ("the rung read to the ladder's grade (S393 D8; D7 a).", '阶梯之一级按阶梯等级判读（S393 D8；D7 a）。'),
 'ladE5': ("read against the ladder's E05 rungs: below the era's leaders in this dimension (G1, rubric §6).", '对照E05阶梯重读：此维度不及当世领先者（G1、§6）。'),
 'long': ('no datable turning point inside the phase: kept whole with its "Long phase:" note and graded on most of its years (G4.6; D8 a).',
          '阶段内无可定年之转折：保留原阶段并附“长阶段：”备注，按多数年份评定（G4.6；D8 a）。'),
 'fact': ('the line now names the fact that carries the grade (G7, G10).', '理由改为写明支撑等级之事实（G7、G10）。'),
})
SOURCES = [
 ('lanxi_kencho_1253', 'enwiki "Lanxi Daolong", "Kenchō-ji" and "Enni"; Leiden University Scholarly Publications, on Zen before the Kamakura period; Oxford, From Chinese Chan to Japanese Zen (read through search extracts, S409)',
  'https://en.wikipedia.org/wiki/Lanxi_Daolong',
  'Enni Ben\'en studied at the Wanshou monastery in Hangzhou, chief of the Five Mountains, from 1235 to 1241; Lanxi Daolong, a Southern Song Chan master, came to Japan in 1246 and was the first abbot of Kenchō-ji (1253), built in the Song style at Hōjō Tokiyori\'s invitation; with the émigré monks Zen became a mainstream tradition in Japan. Source for S409 D3 (Southern Song 1234-1276 Culture A).'),
 ('papal_residences_13c', 'enwiki "Viterbo Papacy", "Orvieto and the popes" and "Perugia Papacy"; M. Jones, "The Avignon papacy", New Cambridge Medieval History VI (read through search extracts, S409)',
  'https://en.wikipedia.org/wiki/Viterbo_Papacy',
  'After 1226 no pope spent a whole summer in Rome; Gregory IX lived at Perugia 1228-1230 and 1234-1236, Innocent IV at Perugia 1251-1253; seven popes resided at Viterbo between 1257 and 1281; five took refuge at Orvieto, which from Nicholas IV to Benedict XI hosted the pope more often than Rome. Source for S409 D5 (the Papal States 1198-1309, Governance: Order weak).'),
 ('baybars_state', 'enwiki "Barid" and "Baybars"; Studia Islamica, "Sultan al-Zahir Baybars and the appointment of four chief qadis, 663/1265"; Turkish Journal of History (2024), on the postal system under Baybars; enwiki "Battle of Elbistan" (read through search extracts, S409)',
  'https://en.wikipedia.org/wiki/Baybars',
  'Baybars\' authority was confirmed without serious resistance save Sinjar al-Halabi\'s claim to Damascus; he created a new barid for Egypt and Syria, about 3,000 km of routes by the end of his reign, appointed four chief qadis, one for each Sunni school (1265), and beat the Mongol force in Rum at Elbistan (15 April 1277) before entering Kayseri. Source for S409 D1, D5 (the Mamluks 1260-1279, Military and Governance A).'),
 ('golden_horde_1291', 'enwiki "Toqta", "Talabuga", "Nogai Khan" and "List of wars and battles involving the Golden Horde"; J. Wilson, "Nogai the khanmaker: a historiographical problem", Golden Horde Review (read through search extracts, S409)',
  'https://en.wikipedia.org/wiki/Toqta',
  'Töde Möngke was set aside (1287) and Tele Buqa ruled with a four-way alliance of princes until Nogai and Toqta overthrew and killed him (1291); the Hungarian campaign of 1285-1286 was a Hungarian victory; Toqta and Nogai fought a civil war from 1297, ended by Nogai\'s death (1299). Source for S409 D1, D5 (the Golden Horde 1260-1299, Military B and Governance C).'),
 ('sukhothai_script', 'enwiki "Sukhothai script", "Ram Khamhaeng Inscription" and "Fakkham script"; UNESCO Silk Roads, "The King Ram Khamhaeng Inscription" (read through search extracts, S409)',
  'https://en.wikipedia.org/wiki/Sukhothai_script',
  'The Sukhothai script is first attested on the Ram Khamhaeng stele (c. 1283-1292; its authenticity has been doubted) and spread to Lan Na, Lan Xang and Ayutthaya; the Fakkham script derived from it is the prototype of the Lao script. Source for S409 D3 (Sukhothai 1279-1298, Culture B).'),
]
RUNGS = {'P00339-05'}
ANCHORS = {'P00561-02', 'P00544-02'}  # anchors 13 and 5: left for the M1d close (S401 D3)
RUNGTXT = ('first set, all six dimensions read against the E05 rungs (Northern Song 997-1100, Southern Song 1162-1234, '
           'the Mongol Empire 1227-1260, France 1226-1328, the Almohads 1163-1213, the Seljuks 1072-1092, the Cholas 985-1044, '
           'the Delhi Sultanate 1296-1320, Cambodia 1177-1218, Kamakura 1221-1274).')
LONGSET = set()
LONGNOTE = {
 'P01391-03': ('Long phase: the Manipur kings of these centuries are known from the Cheitharol Kumbaba, compiled later, with no datable turning point between Loiyumba and Ningthoukhomba. ',
               '长阶段：此数百年之曼尼普尔诸王仅见于后世编成之《王朝编年》，自洛伊雍巴至宁陀科姆巴之间无可定年之转折。'),
 'P02413-02': ('Long phase: Late Sicán is dated by radiocarbon and archaeology only, with no datable turning point between the move to Túcume and the Chimú conquest. ',
               '长阶段：晚期西坎仅凭放射性碳测年与考古断代，自迁都图库梅至奇穆征服之间无可定年之转折。'),
 'P02445-02': ('Long phase: Tututepec is known from the Mixtec codices and archaeology, with no datable turning point between Four Wind and the Triple Alliance. ',
               '长阶段：图图特佩克仅见于米斯特克抄本与考古，自四风至三方联盟之间无可定年之转折。'),
}
RULES.update({
 ('cult', "Ordinary for the Rus' of its time."): ('Churches, icons and chronicles in the common forms of its age; no work of note.', '教堂、圣像与编年史循当世通行之式；无著名作品。'),
 ('cult', 'Ordinary output in the Latin tradition of the East.'): ('Churches and Latin letters in the common forms of its age; no work of note.', '教堂与拉丁文字循当世通行之式；无著名作品。'),
 ('cult', 'Ordinary output in the Persianate Islamic tradition.'): ('Mosques and Persian letters in the common forms of its age; no work of note.', '清真寺与波斯文学循当世通行之式；无著名作品。'),
 ('cult', 'Ordinary output in the Arabic Islamic tradition.'): ('Mosques and Arabic letters in the common forms of its age; no work of note.', '清真寺与阿拉伯文字循当世通行之式；无著名作品。'),
 ('cult', 'Ordinary output in the Christian tradition of its region.'): CULC,
 ('soc', 'Ordinary for late medieval Anatolia.'): ORD,
 ('econ', 'Ordinary for the region and period.'): AGR,
 ('tech', 'Ordinary for the region and period.'): NOADV,
 ('tech', 'Standard Rajput arms, cavalry and hill forts.'): ('Arms, cavalry and hill forts' + TK, '兵器、骑兵与山城' + TKZ),
 ('tech', 'Wet-rice irrigation, brick and stucco temples and bronze casting: the ordinary technology of the Tai kingdoms.'): ('Wet-rice irrigation, brick and stucco temples and bronze casting' + TK, '水稻灌溉、砖灰神庙与青铜铸造' + TKZ),
 ('tech', 'Wet-rice and swidden farming, iron tools and boats: the ordinary technology of the archipelago.'): ('Wet-rice and swidden farming, iron tools and boats' + TK, '水稻与游耕、铁器与舟船' + TKZ),
 ('tech', 'Boat building, iron and gold working: the ordinary technology of the island ports.'): ('Boat building, iron and gold working' + TK, '造船、铁器与金器加工' + TKZ),
 ('tech', 'Standard Sudanic iron, cavalry, cotton weaving and earthen building of the period.'): ('Iron, cavalry, cotton weaving and earthen building' + TK, '铁器、骑兵、棉织与夯土营建' + TKZ),
 ('tech', 'Standard forest iron-working, farming and earthen building of the period.'): ('Iron-working, farming and earthen building' + TK, '冶铁、农耕与夯土营建' + TKZ),
 ('tech', 'Sahelian farming, herding, iron and cavalry of the period.'): ('Farming, herding, iron and cavalry' + TK, '农牧、铁器与骑兵' + TKZ),
 ('tech', 'Mesoamerican stone and chinampa technique.'): ('Stone tools, raised fields and masonry without iron, wheels or draught animals: C in the one world frame (G1).', '石器、垄田与石构，无铁器、车轮与役畜：于同一世界参照中为C（G1）。'),
})
WIDE = re.compile(WIDE.pattern + r"|Rus' of its time|late medieval Anatolia|Tai kingdoms|of the archipelago|island ports|Rajput|Sahelian|Sudanic"
                  r'|Mesoamerican|Maghrebi|Christian tradition|Karnataka Dravida|Dravidian manner|Greek world|Swahili coast|forest belt'
                  r'|Persianate Islamic|Arabic Islamic|Latin tradition of the East|Islamic tradition', re.I)

RULES.update({
 ('econ', 'Trade with Yuan China and the ports of the archipelago.'): ('Trade with Yuan China and the ports of Java and Sumatra.', '与元朝及爪哇、苏门答腊诸港通商。'),
 ('mil', 'Limited evidence; invaded from Gujarat, the Deccan and Delhi.'): ('Limited evidence; invaded from Gujarat, Devagiri and Delhi.', '证据有限；遭古吉拉特、德瓦吉里与德里入侵。'),
})


# ---------------------------------------------------------------- S410 additions
RS.update({
 'bd': ('deaths of about a tenth or more inside its territory during the phase are D (G9.2): the Black Death of 1347-1351 killed a third or more where recorded, and the phase ran on after it.',
        '本阶段境内死亡约十分之一以上者为D（G9.2）：1347—1351年黑死病于有记载处致三分之一以上人口死亡，且阶段于其后延续。'),
 'bdend': ("the plague or sack falls in the phase's last years: graded on most of its years (G4.1); no earlier toll of a tenth recorded.",
           '瘟疫或劫掠在阶段末年：按多数年份评定（G4.1）；此前未见十分之一之死亡。'),
 'famC': ('the famine is named in the line; no toll of about a tenth is measured and relief was given: C on balance (G9.2, G9.3).',
          '理由写明饥荒；未见约十分之一之死亡，且有赈济：大体为C（G9.2、G9.3）。'),
 'ladE6': ("read against the ladder's E06 rungs: below the era's leaders in this dimension (G1, rubric §6).", '对照E06阶梯重读：此维度不及当世领先者（G1、§6）。'),
 'rungB': ("the rung read on the five tests: Succession weak in 1293-1310 gives B by G8.3; the ladder's A is listed for the M1d close (S393 D8; D7 a).",
           '阶梯之一级依五项检验判读：1293—1310年更替为弱，按G8.3为B；阶梯之A列入M1d收尾（S393 D8；D7 a）。'),
 'civ': ('civil strife inside the realm is read under Governance (Order, Succession), not as a military defeat (G3.1, §4.2 D).',
         '境内之争计入治理（秩序、更替），不作为军事失败（G3.1、§4.2 D）。'),
})
SOURCES = [
 ('mamluk_nasir_reigns', 'enwiki "Al-Nasir Muhammad", "Al-Adil Kitbugha" and "Lajin"; A. Levanoni, A Turning Point in Mamluk History: the Third Reign of al-Nasir Muhammad (Brill, 1995), through search extracts; Mamluk Studies Review XIII (2009), F. Bauden (read through search extracts, S410)',
  'https://en.wikipedia.org/wiki/Al-Nasir_Muhammad',
  'Al-Nasir Muhammad reigned 1293-1294, 1299-1309 and 1310-1341; Kitbugha deposed him (1294), Lajin deposed Kitbugha (1296) and was killed by the emirs who had raised him (16 January 1299), Baybars II took the throne in 1309; from 1310 al-Nasir ruled nearly thirty years free of external danger. Source for S410 D5, D7 (the Mamluks 1279-1341, Governance: Succession weak, B).'),
 ('florence_supercompanies', 'enwiki "Compagnia dei Bardi" and "Peruzzi"; Encyclopaedia Britannica, "Peruzzi family"; E. S. Hunt, The Medieval Super-Companies (Cambridge, 1994), introduction; E. Russell on the Bardi and Peruzzi and Edward III, British History Online (read through search extracts, S410)',
  'https://en.wikipedia.org/wiki/Compagnia_dei_Bardi',
  'The Bardi, Peruzzi and Acciaiuoli companies reached exceptional size and reach and all collapsed in the 1340s; by the 1330s the Peruzzi were the second bank of Europe with fifteen branches from the Levant to London, the Bardi about half as large again; they lent to Edward III; Villani gives over 200 wool workshops and more than 30,000 people in the cloth trade (1338). Source for S410 D2 (Florence 1293-1343, Economy A).'),
 ('hungary_angevin_gold', 'enwiki "Kingdom of Hungary (1301-1526)", "Charles I of Hungary" and "Kremnica" (read through search extracts, S410)',
  'https://en.wikipedia.org/wiki/Kingdom_of_Hungary_(1301%E2%80%931526)',
  "Charles I defeated the oligarchs one by one and restored royal power; gold and silver mines opened in his reign produced about a third of the world's output until the 1490s, making Hungary Europe's largest gold producer; the Kremnica mint struck gold florins from 1335. Source for S410 D2, D5 (Hungary 1301-1387, Economy B on one resource, Governance B)."),
 ('tughluq_revolts', 'Encyclopaedia Britannica, "India: the Tughluqs"; Encyclopedia.com, "Muhammad bin Tughluq"; enwiki "Tughlaq dynasty" and "Madurai-Delhi confrontation" (read through search extracts, S410)',
  'https://www.britannica.com/place/India/The-Tughluqs',
  "1296-1335 was a time of near-continuous centralisation and expansion; the dynasty's height fell in 1330-1335; Ma'bar broke away in 1335, and revolts in the Deccan (1326, 1347), Bengal (1338), Gujarat (1345) and Sind (1350) lost Delhi the south, Bengal and Gujarat; the raised Doab taxes of 1328-1329 were followed by famine; the token currency was withdrawn. Source for S410 D1, D5, D6 (Delhi 1320-1351)."),
 ('alauddin_mongols', 'enwiki "Alauddin Khalji", "Battle of Kili", "Battle of Amroha" and "Mongol invasion of India (1306)"; Encyclopaedia Britannica, "India: the Khaljis" (read through search extracts, S410)',
  'https://en.wikipedia.org/wiki/Battle_of_Amroha',
  'Alauddin fended off at least five Mongol attacks in 1297-1306 (Jaran-Manjur, Sivistan, Kili 1299, Delhi 1303, Amroha 1305) and won on the Ravi (1306); he annexed Gujarat (1304), Ranthambhor (1301), Chittor (1303) and Malwa (1305). Source for S410 D1, D7 (Delhi 1296-1320, Military A, the rung).'),
 ('yuan_quanzhou_1313', 'Encyclopaedia Britannica, "Quanzhou" and "China: the Yuan"; UNESCO, "Quanzhou: Emporium of the World in Song-Yuan China"; Ibn Battuta, Travels (Gibb), on Zaitun; enwiki "Zhu Xi" and "Ayurbarwada Buyantu Khan" (read through search extracts, S410)',
  'https://www.britannica.com/place/Quanzhou',
  'Under the Yuan Quanzhou (Zaitun) was China\'s greatest port; Ibn Battuta called its harbour the greatest in the world, with about a hundred large junks; the emperor Renzong restored the examinations in 1313 (first held 1315), with Zhu Xi\'s Four Books as the curriculum, kept until 1905. Source for S410 D2, D3 (the Yuan 1294-1328, Economy A; Culture B, the orthodoxy credited to Song).'),
 ('siena_nine_plague', 'enwiki "Republic of Siena" and "Palazzo Pubblico"; D. Cristoferi on the Tavola delle Possessioni (1316-1320), Firenze University Press; T. Luongo, Siena (Penn); W. Bowsky, "The impact of the Black Death upon Sienese government and society", Speculum 39 (1964) (read through search extracts, S410)',
  'https://en.wikipedia.org/wiki/Republic_of_Siena',
  'The Nine ruled Siena 1287-1355 and compiled the Tavola delle Possessioni (1316-1320), the oldest and fullest property survey of a medieval Italian city; Ambrogio Lorenzetti painted the Good Government (1338-1339); after the Black Death of 1348 the city fell from about 42,000 to about 14,000. Source for S410 D3, D5, D6 (Siena 1287-1355).'),
 ('palaiologan_letters', 'enwiki "Palaeologan Renaissance"; A. A. Vasiliev, History of the Byzantine Empire, on Planudes and Moschopoulos; HAL, "Metochites and his books between the Chora and the Renaissance" (read through search extracts, S410)',
  'https://en.wikipedia.org/wiki/Palaeologan_Renaissance',
  "Metochites rebuilt the Chora (1316-1321); Planudes translated Cato, Ovid, Cicero and Caesar into Greek, and the many manuscripts of his work served in early humanism to teach Greek in the West; the era's legacy shows in the Italian Renaissance. Source for S410 D3 (Byzantium 1261-1341, Culture A)."),
 ('black_death_toll', 'enwiki "Black Death" and "Consequences of the Black Death"; O. J. Benedictow, "The Black Death: the greatest catastrophe ever", History Today (read through search extracts, S410)',
  'https://en.wikipedia.org/wiki/Black_Death',
  'The Black Death (1346-1353) killed an estimated 30-60 per cent of the people of Europe; Benedictow puts Florence and Siena at about 60 per cent; Provence and Dauphiné lost about 60 per cent of fiscal hearths. Source for S410 D6 (Social welfare D where the phase ran on after the plague).'),
]
RUNGS = {'P00562-05', 'P00590-02'}
ANCHORS = set()                       # no anchor has its mid-year in 1300-1349
RUNGTXT = ('first set, all six dimensions read against the E06 rungs (Ming 1402-1449, the Mamluks 1279-1341, the Timurids '
           'under Shah Rukh, Florence 1434-1494, Venice 1205-1508, Mali 1312-1389, the Ottomans 1413-1451) and the late E05 rungs '
           '(Southern Song 1162-1234, the Mongol Empire 1227-1260, France 1226-1328, the Delhi Sultanate 1296-1320).')
LONGSET = set()
LONGNOTE = {
 'P01591-04': ('Long phase: kept whole (G4.6); the Launggyet kings are known mainly from later Arakanese chronicles, and the only datable turn, Min Hti\'s death (1389), falls near the end. ',
               '长阶段：保留原阶段（G4.6）；朗吉特诸王主要见于后世若开编年史，唯一可定年之转折闵提之死（1389年）近于阶段末。'),
 'P02450-01': ("Long phase: kept whole (G4.6); the K'iche' rulers of these generations are known from the Popol Vuh and later títulos, with no datable turning point between Jakawitz and Q'uq'kumatz. ",
               '长阶段：保留原阶段（G4.6）；此数代基切统治者仅见于《波波尔·乌》与后世文书，自哈卡维茨至库库马茨之间无可定年之转折。'),
}
RULES.update({
 ('tech', 'Standard Sahelian iron, horses, cotton weaving and earthen building of the period.'): ('Iron, horses, cotton weaving and earthen building' + TK, '铁器、马匹、棉织与夯土营建' + TKZ),
 ('tech', 'Standard arms, forts and tank irrigation of the Deccan.'): ('Arms, forts and tank irrigation' + TK, '兵器、城堡与水塘灌溉' + TKZ),
})
TEMPLE = ('C', 'Stone temples are counted under Culture (G3.1): the ordinary toolkit of its age.', '石构神庙计入文化（G3.1）：当世通行技术。', 'D4', 'g31')
POLT = ('C', 'German-law settlement is Governance, not technique (G3.1): the ordinary toolkit of its age.', '德意志法殖民属治理，非技术（G3.1）：当世通行技术。', 'D4', 'g31')
LATSOC = ('C', 'No famine or death toll of about a tenth recorded; rule over other faiths is not a livelihood fact (G9).', '未见饥荒或约十分之一人口死亡；统治异教人口非生计事实（G9）。', 'D6', 'other')
ANDT = ('C', 'Andalusi building, paper and crafts were received forms (G3.1): the ordinary toolkit of its age.', '安达卢斯营建、造纸与工艺皆承自既有（G3.1）：当世通行技术。', 'D4', 'adopt')
IRANADOPT = ('C', 'Qanats, dams and paper were inherited (G3.1): the ordinary toolkit of its age.', '坎儿井、堤坝与造纸皆承自前代（G3.1）：当世通行技术。', 'D4', 'adopt')
HOUSE = lambda e, z: ('0 0 0 0 0', 'Tests ordinary on balance: ' + e, '五项大体一般：' + z)
PAT = lambda e, z: ('D', e, z, 'D1', 'patron')

# ---------------------------------------------------------------- S411 additions
PROBE = False
RS.update({
 'wave': ('a later plague wave counts only where a toll of about a tenth in the polity is recorded (G9.2): England lost about a fifth in 1361-1362.',
          '后续瘟疫唯有记载境内约十分之一死亡者方计（G9.2）：1361—1362年英格兰约五分之一人口死亡。'),
 'nowave': ('the Black Death fell before the phase; the later waves are named, but no toll of about a tenth in it is recorded (G9.2; D6 a).',
            '黑死病在本阶段之前；后续疫情写明，然未见境内约十分之一之死亡（G9.2；D6 a）。'),
 'conq': ('a conquest is Military; tribute and plunder count in Economy only as a named and lasting revenue or trade (G3.1).',
          '征服属军事；贡赋与掠夺唯为写明且持久之财源或贸易者方计入经济（G3.1）。'),
 'rungC': ("the rung's Social welfare read on G9: rigid strata are not a livelihood fact, and no famine, toll or bondage is recorded; the ladder's D is listed for the M1d close (S393 D8; D7 a).",
           '阶梯之一级之民生依G9判读：阶层固化非生计事实，未见饥荒、死亡或人身依附；阶梯之D列入M1d收尾（S393 D8；D7 a）。'),
 'rungT': ("the rung read to the ladder: the walls are one monument, credited under Culture (G3.1; D7 a).", '阶梯之一级按阶梯判读：石墙为单一建筑，计入文化（G3.1；D7 a）。'),
 'held': ('"held its own" is the C row: no main rival was beaten (§4.2 C).', '“守土自保”为C档：未击败主要对手（§4.2 C）。'),
 'svc': ("its lords' service abroad as hired captains is their own career, not the state's arms (G3).", '其君主受雇为外邦佣兵队长，乃个人之业，非本国之军力（G3）。'),
 'buy': ('lands gained by treaty, marriage or purchase are not a military fact (§4.2).', '以条约、婚姻或购买所得之地非军事事实（§4.2）。'),
})
SOURCES = [
 ('pestis_secunda_1361', 'enwiki "Black Death in England" and "Second plague pandemic"; P. Slavin, "Plague Strikes Back: the Pestis Secunda of 1361-62", Journal of Medieval and Early Modern Studies 54 (2024); Encyclopaedia Britannica, "Italy: famine, war and plague, 1340-80" (read through search extracts, S411)',
  'https://en.wikipedia.org/wiki/Black_Death_in_England',
  'In 1361-1362 the plague returned to England and killed about 20 per cent of the population (Slavin argues its impact was harsher than assumed); in Italy the disease returned in 1361-62, 1363, 1371, 1373-74, 1382-83 and 1398-1400, without tolls by state. Source for S411 D6 (later waves: D only where a toll of about a tenth is recorded).'),
 ('timur_campaigns', 'enwiki "Timurid conquests and invasions" and "Timur"; Encyclopaedia Britannica, "Timur"; World History Encyclopedia, "Timur" (read through search extracts, S411)',
  'https://en.wikipedia.org/wiki/Timurid_conquests_and_invasions',
  "Timur, generally undefeated in battle, beat the Golden Horde (Terek, 1395), sacked Delhi (1398), Aleppo and Damascus (1400-1401) and captured Bayezid I at Ankara (1402); the Golden Horde never regained its former standing; his empire fragmented after his death (1405). Source for S411 D1 (Timur 1370-1405, Military S) and D2, D5."),
 ('majapahit_court', 'enwiki "Majapahit", "Nagarakretagama" and "Hayam Wuruk"; Encyclopaedia Britannica, "Indonesia: the Majapahit era" (read through search extracts, S411)',
  'https://en.wikipedia.org/wiki/Majapahit',
  "Under Tribhuwana (1328-1350) and Hayam Wuruk (1350-1389), with Gajah Mada as chief minister, Majapahit's influence was restored in Bali, Sumatra and Borneo; the Nagarakretagama (1365) lists 98 tributaries; a council of ministers ran routine government and the Kutaramanawa was its written law; territorial rulers bound by marriage were brought into the court administration. Source for S411 D1-D3, D5 (Majapahit 1328-1389)."),
 ('teutonic_kniprode', 'enwiki "Winrich von Kniprode" and "State of the Teutonic Order"; a German study of the Order\'s accounts under Kniprode (digital.ulb.hhu.de) (read through search extracts, S411)',
  'https://en.wikipedia.org/wiki/Winrich_von_Kniprode',
  "Winrich von Kniprode, the longest-serving grand master (1351-1382), brought the Order's central administration to its height, with inventories taken in every castle and written accounts handed over at each change of office. Source for S411 D5 (the Teutonic Order 1309-1410, Governance A)."),
 ('ming_hongwu', 'Lumen Learning, "The economy under the Ming dynasty"; Samurai Archives, "Hongwu Emperor"; LSE Economic History working paper 364 (read through search extracts, S411)',
  'https://courses.lumenlearning.com/suny-worldhistory/chapter/the-economy-under-the-ming-dynasty/',
  'Hongwu enacted pro-agricultural policies to recover from the Yuan wars, froze land-tax rates on early surveys, issued paper money that could not be exchanged and banned private foreign trade; by 1425 the Ming notes had fallen to about 0.014 per cent of their Hongwu value. Source for S411 D2 (Ming 1368-1402, Economy B).'),
 ('ottoman_nicopolis', 'enwiki "Battle of Nicopolis" and "Hungarian-Ottoman War (1389-1396)"; Encyclopaedia Britannica, "Battle of Nicopolis" (read through search extracts, S411)',
  'https://en.wikipedia.org/wiki/Battle_of_Nicopolis',
  'After Kosovo (1389) the Ottomans held most of the Balkans and blockaded Constantinople from 1394; at Nicopolis (25 September 1396) they routed a crusader army from Hungary, France, Burgundy, Germany, England and Italy, ending large international efforts to halt their advance. Source for S411 D1 (the Ottomans 1362-1402, Military A).'),
 ('granada_plague', 'enwiki "Ibn al-Khatib" and "Black Death in Spain"; W. B. Ober and N. Aloush, "The plague at Granada, 1348-1349", Bulletin of the New York Academy of Medicine 58 (1982) (read through search extracts, S411)',
  'https://en.wikipedia.org/wiki/Black_Death_in_Spain',
  'The Black Death reached Granada in 1348-1349 and killed the vizier Ibn al-Jayyab, whom Ibn al-Khatib succeeded; Ibn al-Khatib and Ibn Khatima of Almeria wrote plague treatises; in Iberia the plague is put at 60-65 per cent, less documented in Castile and Granada. Source for S411 D6 (Granada 1340-1391, Social welfare D).'),
 ('prague_charles', 'Encyclopaedia Britannica, "Charles University"; enwiki "Peter Parler" and "Charles University" (read through search extracts, S411)',
  'https://www.britannica.com/topic/Charles-University',
  "Charles IV founded the university of Prague on 7 April 1348, the first in central Europe; Peter Parler, in Prague from 1356, built St Vitus Cathedral's choir and the Charles Bridge; Prague became one of Europe's largest cities. Source for S411 D3 (Bohemia 1346-1419, Culture A)."),
]
RUNGS = {'P00593-04'}
ANCHORS = {'P00582-02', 'P00297-02'}   # anchors 17 (Mali 1312-1389) and 21 (Venice 1205-1508): left for the M1d close (S401 D3)
RUNGTXT = ('first set, all six dimensions read against the E06 rungs (Ming 1402-1449 and 1449-1521, the Mamluks 1279-1341, the '
           'Timurids under Shah Rukh, Florence 1434-1494, Venice 1205-1508, the Ottomans 1413-1451, the Holy Roman Empire '
           '1356-1495, Mali 1312-1389, Great Zimbabwe, Joseon 1392-1592).')
LONGSET = set()
LONGNOTE = {
 'P00504-04': ('Long phase: kept whole (G4.6); the Saudeleur rulers are known from Pohnpeian oral tradition and the dates of Nan Madol\'s building, with no datable turning point before Isokelekel\'s conquest. ',
               '长阶段：保留原阶段（G4.6）；绍德雷尔诸王仅见于波纳佩口传与南马都尔营建之年代，至伊索克勒克尔征服之前无可定年之转折。'),
}
RULES.update({
 ('econ', 'Oka trade between steppe and forest.'): ('Trade along the Oka between the grasslands and the forest: an ordinary economy.', '沿奥卡河往来于草原与森林之间之贸易：一般经济。'),
 ('econ', 'Limited evidence; pastoral economy of the eastern Kipchak steppe.'): ('Limited evidence; herding on the grasslands east of the Volga.', '证据有限；伏尔加河以东草原之畜牧。'),
})
GOVC['Ordinary for its region and time.'] = ('All five tests ordinary: no strength or failure is recorded.', '五项皆属一般：未见突出之处或失败之记载。')
MESO = ('C', 'No famine or toll of about a tenth recorded; nobles over commoner farmers is a label, not a livelihood fact (G9).', '未见饥荒或约十分之一人口死亡；贵族居平民农户之上属标签，非生计事实（G9）。', 'D6', 'rep')
CASTLE1 = ('C', 'Stone castles are fortresses, counted under Military (G3.1): the ordinary toolkit of its age.', '石堡属要塞，计入军事（G3.1）：当世通行技术。', 'D4', 'g31')
BD = lambda e, z: ('D', e, z, 'D6', 'bd')
NOW = lambda e, z: ('C', e, z, 'D6', 'nowave')
RUSSOC = ('C', 'No famine or toll of about a tenth recorded; church and monastic charity: ordinary.', '未见饥荒或约十分之一人口死亡；教会与修院之济助：一般。', 'D9', 'fact')
EGYT = ('C', "Nile irrigation, glass, textiles and paper were Egypt's inherited crafts (G3.1): the ordinary toolkit of its age.", '尼罗河灌溉、玻璃、纺织与造纸皆埃及承袭之工艺（G3.1）：当世通行技术。', 'D4', 'adopt')


# ---------------------------------------------------------------- S412 additions
SES = 'S412'
PART = 'M1d-11'
TODAY = '2026-12-04'
PROBE = False
RS.update({
 'bdrus': ('the Black Death reached Pskov and Novgorod in 1352, inside the phase, which ran on after it: deaths of about a tenth or more are D (G9.2; S410 D6).',
           '黑死病于1352年及于普斯科夫与诺夫哥罗德，在本阶段之内且阶段延续其后：约十分之一以上死亡为D（G9.2；S410 D6）。'),
 'capital': ('the wave is measured only in the capital, not in the polity (S411 D6): C, listed for the M1d close.',
             '疫情仅有都城之统计，无全境之数（S411 D6）：评C，列入M1d收尾。'),
 'deport': ('captives carried off from its own territory count with deaths: well over a tenth of the people is D (G9.2).',
            '自其领土掳走之人口与死亡同计：远逾十分之一为D（G9.2）。'),
 'rungX': ('the rung read on G3.1: the ladder\'s grade is listed for the M1d close (S393 D8; D7 a).',
           '阶梯之一级依G3.1判读：阶梯之等级列入M1d收尾（S393 D8；D7 a）。'),
 'freecity': ('the Free City of Mainz lay outside the elector\'s rule until 1462; its printers are not credited to the electorate (G3).',
              '美因茨自由市至1462年不在选侯治下；其印刷不计入选侯国（G3）。'),
})
SOURCES = [
 ('ming_yongle_1402', 'S.-s. H. Tsai, Perpetual Happiness: the Ming Emperor Yongle (2001), ch. 6; enwiki "Chinese treasure ship" and "Ming treasure voyages"; Metropolitan Museum, Heilbrunn Timeline "China, 1400-1600" (read through search extracts, S412)',
  'https://en.wikipedia.org/wiki/Chinese_treasure_ship',
  'Yongle waived land taxes in the war zone and rebuilt the north after the war of 1399-1402; the treasure ships, built at the Longjiang yard from 1403, sailed to East Africa in seven voyages (1405-1433), by far the largest wooden ships of their age; Jingdezhen made blue-and-white wares in great numbers for home use and export, the Xuande imperial wares among the most famous. Source for S412 D1, D2, D4, D6 (Ming 1402-1449, the rung).'),
 ('hafsid_abufaris', 'enwiki "Abu Faris Abd al-Aziz II", "Hafsid dynasty" and "Hafsid architecture"; D. Wallace, "Tunis" (Europe: a Literary History, University of Pennsylvania) (read through search extracts, S412)',
  'https://en.wikipedia.org/wiki/Abu_Faris_Abd_al-Aziz_II',
  'Abu al-Abbas (1370-1394) reunited the Hafsid realm and began its apogee, continued under Abu Faris (1394-1434) and Uthman (1435-1488); Abu Faris abolished taxes he held contrary to the Quran, living instead on corsair revenue, campaigned to Tripoli, Gafsa, Tozeur and Biskra (1431), and patronised a library and a hospital and built many zawiya hostels. Source for S412 D5, D6 (the Hafsid rung).'),
 ('cairo_plague_1430', 'S. Borsch and T. Sabraa, "Plague Mortality in Late Medieval Cairo: Quantifying the Plague Outbreaks of 833/1430 and 864/1460", Mamluk Studies Review 19 (2016), pp. 115-148 (read through search extracts, S412)',
  'https://knowledge.uchicago.edu/record/1186/files/MSR_XIX_2016_Borsch_Sabraa.pdf',
  'Michael Dols tentatively put the deaths of the 1429-1430 plague in Cairo at some 90,000; Borsch and Sabraa reconstruct the Cairo outbreaks of 1430 and 1460 from the chroniclers\' counts; no figure for the whole sultanate. Source for S412 D6 (the Mamluks 1412-1468: the wave measured in the capital only).'),
 ('florence_plague_1400', 'D. Herlihy and C. Klapisch-Zuber, Tuscans and their Families: a Study of the Florentine Catasto of 1427 (1985), as reviewed in the New York Review of Books (1986); A. S. Morrison, J. Kirshner and A. Molho, "Epidemics in Renaissance Florence", American Journal of Public Health 75 (1985) (read through search extracts, S412)',
  'https://www.nybooks.com/articles/1986/10/09/the-other-florence/',
  'Florence had risen again to about 60,000 when the plague of 1400 killed some 12,000; the city counted about 38,000 in the catasto of 1427, which registered the households of the city, its contado and district (about 60,000 families). Source for S412 D5 (Administration: the catasto) and D6 (the 1400 wave measured in the city only).'),
 ('morea_1446', 'enwiki "Siege of the Hexamilion Wall (1446)" and "Ottoman conquest of the Morea"; Foundation of the Hellenic World, "The Morea. The battle of Kosovo" (read through search extracts, S412)',
  'https://en.wikipedia.org/wiki/Siege_of_the_Hexamilion_Wall_(1446)',
  'Ottoman raids broke the Hexamilion in 1423 and 1431 and carried off thousands of Moreotes in 1425; in December 1446 Murad II stormed the wall, sacked the towns and villages of the Morea and left with 60,000 captives, and the despots became tributary. Source for S412 D1 and D6 (Byzantium 1424-1453).'),
 ('brittany_feux_1426', 'enwiki "John V, Duke of Brittany"; Société d\'histoire et d\'archéologie de Bretagne, Isbled on the réformation générale des feux; H. Torchet on the réformation des fouages of 1426 (read through search extracts, S412)',
  'https://en.wikipedia.org/wiki/John_V,_Duke_of_Brittany',
  'John V (1399-1442) inherited the duchy in peace, reinforced ducal authority and built a coherent system of taxation; the general reformation of hearths, decided on 9 January 1426, counted the hearths of every parish by ducal commissioners, the basis of the fouage. Source for S412 D5 (Brittany 1364-1488, Governance B).'),
 ('mainz_free_city', 'enwiki "Free City of Mainz", "Adolf II (archbishop of Mainz)" and "Mainz Diocesan Feud" (read through search extracts, S412)',
  'https://en.wikipedia.org/wiki/Free_City_of_Mainz',
  'Mainz was a free imperial city from 1244 to 1462; in the diocesan feud Adolf II took the city on 28 October 1462, killed about 400 citizens, exiled another 400 including Gutenberg and revoked its privileges. Source for S412 D3, D4 (the Electorate of Mainz: the printing press was the free city\'s).'),
 ('burgundy_painting', 'enwiki "Early Netherlandish painting"; Encyclopaedia Britannica, "Early Netherlandish art"; P. Nuttall, From Flanders to Florence: the Impact of Netherlandish Painting, 1400-1500 (2004), as reviewed in Renaissance Quarterly (read through search extracts, S412)',
  'https://www.britannica.com/art/Early-Netherlandish-art',
  "Early Netherlandish painting flourished in the domains of the dukes of Burgundy; Rogier van der Weyden's art had a profound influence on neighbouring countries and on Quattrocento Italy; Nuttall traces its impact in Florence; Dufay and Binchois served Philip the Good's court. Source for S412 D3, D7 (Burgundy 1419-1467, Culture A)."),
 ('hussite_crusades', 'enwiki "Hussite Wars"; P. Soukup and others, "The Crusades Against the Hussites in Bohemia (1419-1436)" (Springer, 2024); HistoryNet, "Hussite Wars" (read through search extracts, S412)',
  'https://en.wikipedia.org/wiki/Hussite_Wars',
  'Between 1420 and 1431 the papacy and the lay powers of the Empire launched five large crusades against the Hussites, all defeated; the Hussites used hand cannons and wagon forts and raided German lands; the moderate Utraquists beat the Taborites at Lipany (30 May 1434). Source for S412 D1, D4, D5 (Bohemia 1419-1436).'),
 ('portugal_aviz', 'enwiki "Alfonsine Ordinances" and "Portuguese maritime exploration"; Encyclopaedia Britannica, "Portugal: medieval social and economic development" (read through search extracts, S412)',
  'https://en.wikipedia.org/wiki/Alfonsine_Ordinances',
  'The Alfonsine Ordinances (1446 or 1447) were a complete restatement of Portuguese law in five books; Gil Eanes passed Cape Bojador in 1434, the caravel carried the voyages beyond it from 1440, Madeira sugar gave the islands great economic importance. Source for S412 D4, D5 (Portugal 1385-1495, the rung).'),
 ('teutonic_wars_1414', 'enwiki "Hunger War" and "Thirteen Years\' War (1454-1466)"; Encyclopaedia Britannica, "Thirteen Years\' War" (read through search extracts, S412)',
  'https://en.wikipedia.org/wiki/Hunger_War',
  'The Hunger War of 1414 was named for the scorched-earth tactics of both sides, after which famine and plague swept through Prussia; the Thirteen Years\' War (1454-1466) began as a revolt of the Prussian Confederation and ended with the Second Peace of Thorn. Source for S412 D5, D6 (the Teutonic Order 1410-1466).'),
]
RUNGS = {'P00664-05', 'P00666-02', 'P00338-12', 'P00528-02', 'P00621-08', 'P02097-02', 'P00578-02'}
ANCHORS = set()                       # no anchor has its mid-year in 1400-1449
RUNGTXT = ('first set, all six dimensions read against the E06 rungs (Ming 1402-1449 and 1449-1521, the Mamluks 1279-1341, the '
           'Timurids under Shah Rukh, Florence 1434-1494, Venice 1205-1508, Portugal 1385-1495, the Ottomans 1413-1451, the '
           'Holy Roman Empire 1356-1495, Burgundy 1419-1467, Mali 1312-1389, the Hafsids 1370-1488, Joseon 1392-1592).')
LONGSET = set()
LONGNOTE = {}
TK2 = ('in common use; no technique of its own recorded.', '皆通行；未见自身之技术。')
RULES.update({
 ('tech', 'Standard arms, forts and tank irrigation of the Deccan.'): ('Tanks, hill forts and cavalry arms ' + TK2[0], '水塘、山堡与骑兵兵器' + TK2[1]),
 ('tech', 'Standard arms, building and irrigation of the region.'): ('Arms, brick building and irrigation ' + TK2[0], '兵器、砖构与灌溉' + TK2[1]),
 ('tech', 'Standard arms, forts and stepwells of western India.'): ('Arms, forts and stepwells ' + TK2[0], '兵器、城堡与阶梯井' + TK2[1]),
 ('tech', 'Standard Rajput arms, cavalry and hill forts.'): ('Cavalry, arms and hill forts ' + TK2[0], '骑兵、兵器与山堡' + TK2[1]),
 ('tech', 'Wet-rice and swidden farming, iron tools and boats: the ordinary technology of the archipelago.'): ('Wet-rice and swidden farming, iron tools and boats ' + TK2[0], '水稻与刀耕火种、铁器与舟船' + TK2[1]),
 ('tech', 'Wet-rice irrigation, brick and stucco temples and bronze casting: the ordinary technology of the Tai kingdoms.'): ('Wet-rice irrigation, brick temples and bronze casting ' + TK2[0], '水稻灌溉、砖砌佛寺与青铜铸造' + TK2[1]),
 ('tech', 'Standard Sahelian iron, cavalry and earthen building of the period.'): ('Iron, cavalry and earthen building ' + TK2[0], '铁器、骑兵与夯土建筑' + TK2[1]),
 ('tech', 'The usual technology of medieval Western Europe.'): NOADV,
 ('tech', 'Mesoamerican stone and chinampa technique.'): ('Stone tools and chinampa fields; no metal tools, wheel or draught animals (G1).', '石器与浮田；无金属工具、车轮与役畜（G1）。'),
 ('econ', 'Steppe raids hampered growth.'): ('Raids from the grasslands hampered growth: an ordinary economy.', '草原之袭扰阻碍发展：一般经济。'),
 ('tech', 'Wet-rice and swidden farming, iron tools, boats and swivel guns: the ordinary technology of the archipelago.'): ('Wet-rice and swidden farming, iron tools, boats and swivel guns ' + TK2[0], '水稻与刀耕火种、铁器、舟船与回旋炮' + TK2[1]),
 ('tech', 'Standard arms, building and wet-rice works of the region.'): ('Arms, building and wet-rice works ' + TK2[0], '兵器、建筑与水稻工程' + TK2[1]),
 ('tech', 'Wet-rice irrigation, iron weapons and boats: the ordinary technology of the archipelago.'): ('Wet-rice irrigation, iron weapons and boats ' + TK2[0], '水稻灌溉、铁兵器与舟船' + TK2[1]),
 ('soc', 'Ordinary for the time: recurrent famine, rigid strata.'): ('No famine or toll of about a tenth recorded; rigid strata are a label, not a livelihood fact (G9).', '未见饥荒或约十分之一之死亡；阶层固化属标签，非生计事实（G9）。'),
 ('soc', 'Ordinary for its time: manorial farming, recurrent dearth and war.'): ('No famine or toll of about a tenth recorded: manorial farming with dearth in bad years.', '未见饥荒或约十分之一之死亡：庄园农业，荒年歉收。'),
})
PATRON = lambda e, z: ('D', e + ' (§4.2 D: patron named).', z + '（§4.2 D：写明宗主）。', 'D1', 'patron')
SMALL = lambda e, z: ('C', e + '; small or poor is not a breakdown (G2).', z + '；狭小贫瘠不等于崩坏（G2）。', 'D2', 'size')
WORLD = ('C', 'Stone tools and chinampa or terrace fields; no metal tools, wheel or draught animals (G1).', '石器与浮田或梯田；无金属工具、车轮与役畜（G1）。', 'D4', 'world')
ANDT = ('C', 'Received crafts in common use (G3.1); no technique of its own recorded.', '传入之工艺通行（G3.1）；未见自身之技术。', 'D4', 'adopt')
GUNS = lambda e, z: ('C', e + ' are Military (G3.1): the ordinary toolkit of its age.', z + '属军事（G3.1）：当世通行技术。', 'D4', 'g31')



# ---------------------------------------------------------------- S413 additions
SES = 'S413'
PART = 'M1d-12'
TODAY = '2026-12-04'
PROBE = False
RS.update({
 'expel': ('the expulsion of 1492 carried off some 40,000-100,000 Jews of several million subjects, under a tenth (G9.2); repression is not graded as such (G9).',
           '1492年驱逐犹太人约四万至十万，于数百万臣民中不足十分之一（G9.2）；镇压本身不计入民生（G9）。'),
 'court': ('one court\'s patronage of artists and scholars, not a centre whose forms other peoples took up across a macro-region (A test, 2-3).',
           '一廷之赞助，非为一大区域他族所采用之中心（A的检验第2、3项）。'),
 'mob': ('a named livelihood fact of most of the phase: the examinations drew about half their graduates from families without degree holders (G9.3).',
         '贯穿多数年份之生计事实：科举及第者约半数出自无功名之家（G9.3）。'),
 'school': ('a named livelihood fact of most of the phase: schooling of commoner boys in every ward (G9.3).',
            '贯穿多数年份之生计事实：各街区皆教平民子弟（G9.3）。'),
 'oos': ('a region out of contact read in the one world frame: first of its region, not level with the era\'s leaders (G1; the ladder\'s E06 rung).',
         '互不相通之区域置于同一世界参照：为本区域之首，未及当世领先者（G1；E06阶梯）。'),
})
SOURCES = [
 ('ming_1449_1521', 'enwiki "Sesshū Tōyō", "Doucai", "Rebellion of 1510" and "Prince of Ning rebellion"; Japan Search (NDL), "Sesshu"; Metropolitan Museum, "Chicken cup" (1987.85); P. Ho, The Ladder of Success in Imperial China (1962), with the HKUST and Airiti re-examinations (read through search extracts, S413)',
  'https://en.wikipedia.org/wiki/Sessh%C5%AB_T%C5%8Dy%C5%8D',
  'Sesshū sailed to Ming China on an Ōuchi ship in 1467 and returned in 1469, absorbing Ming and Song academy painting; Chenghua imperial wares (1465-1487) perfected doucai overglaze enamels; Wang Yue struck the Mongol camps at Hongyanchi (1473); North China rose in 1510-1512 and the Prince of Ning revolted for 42 days in 1519; Ho found about half of Ming jinshi from families without degree holders. Source for S413 D1-D7 (Ming 1449-1521, the rung).'),
 ('aztec_schools', 'enwiki "Tēlpochcalli", "Calmecac" and "Macehualtin"; World History Encyclopedia, "Aztec Society" (read through search extracts, S413)',
  'https://en.wikipedia.org/wiki/T%C4%93lpochcalli',
  'Commoner boys (macehualtin) attended the telpochcalli, a school kept in each calpolli; noble sons went to the calmecac; the Codex Mendoza stresses the chances of advancement for commoners schooled in the telpochcalli. Source for S413 D6 (the Aztec rung, Social welfare B).'),
 ('medici_bank', 'enwiki "Medici Bank"; R. de Roover, The Rise and Decline of the Medici Bank (1963); themedicifamily.com, "The Medici Bank" (read through search extracts, S413)',
  'https://en.wikipedia.org/wiki/Medici_Bank',
  'The Medici Bank (1397-1494), the largest and most respected bank in Europe in its prime, opened Geneva (1435), Bruges (1439), London and Avignon (1446) and Milan (1452 or 1453) beside Rome and Venice; Geneva moved to Lyon in 1464. Source for S413 D2 (Florence 1434-1494, the rung).'),
 ('spain_expulsion_1492', 'enwiki "Expulsion of Jews from Spain" and "Alhambra Decree"; Université du Mans, "The expulsion of the Jews" (read through search extracts, S413)',
  'https://en.wikipedia.org/wiki/Expulsion_of_Jews_from_Spain',
  'The Alhambra Decree of 31 March 1492 ordered practising Jews to leave Castile and Aragon by 31 July; modern estimates of those expelled run from 40,000 to 200,000, most often 100,000-150,000, out of a Jewish-origin population of about 300,000, many of whom converted. Source for S413 D6 (Castile 1474-1516, Social welfare D->C).'),
 ('matthias_reforms', 'enwiki "Economic reforms of Matthias Corvinus" and "Black Army of Hungary"; Encyclopaedia Britannica, "Matthias I" (read through search extracts, S413)',
  'https://en.wikipedia.org/wiki/Economic_reforms_of_Matthias_Corvinus',
  'The diet of March 1467 replaced the chamber\'s profit with the tax of the treasury and ended exemptions of great landowners; a revolt in Transylvania followed and was put down; a decree of 1486 summarised the law; the Black Army, about 28,000 at its height, took Vienna in 1485. Source for S413 D1, D5 (Hungary 1458-1490).'),
 ('le_thanh_tong', 'enwiki "Lê Thánh Tông" and "Cham-Đại Việt War (1471)"; Encyclopaedia Britannica, "Later Le dynasty" and "Le Thanh Tong"; N. Cooke, JSEAS (2011), on the palace examinations from 1463 (read through search extracts, S413)',
  'https://en.wikipedia.org/wiki/L%C3%AA_Th%C3%A1nh_T%C3%B4ng',
  'Lê Thánh Tông (1460-1497) came to power in the coup against Lê Nghi Dân, divided the realm into 13 circuits under officials chosen by triennial examinations (from 1463), took Vijaya on 22 March 1471 and issued the Hồng Đức code (1483). Source for S413 D1, D5, D6 (the Lê 1460-1497).'),
 ('pires_cambay', 'T. Pires, Suma Oriental (1512-1515), ed. A. Cortesão (Hakluyt Society, 1944), as quoted by World History Encyclopedia, "Indian Ocean Trade before the European Conquest" (read through search extracts, S413)',
  'https://www.worldhistory.org/article/1800/indian-ocean-trade-before-the-european-conquest/',
  'Pires: Cambay stretches out two arms, to Aden and to Malacca, sending ships to Ormuz, the Deccan, Malabar, Ceylon, Bengal, Pegu, Siam, Pasai and Malacca; a thousand Gujarati merchants and four or five thousand seamen at Malacca; "Malacca cannot live without Cambay, nor Cambay without Malacca". Source for S413 D2 (Gujarat 1458-1511, Malacca 1488-1511).'),
 ('burgundy_mechelen', 'enwiki "Great Council of Mechelen", "Burgundian State" and "Flemish revolts against Maximilian of Austria"; W. Blockmans, "Autocratie ou polyarchie?" (1974) (read through search extracts, S413)',
  'https://en.wikipedia.org/wiki/Great_Council_of_Mechelen',
  'Charles the Bold fixed the ducal council at Mechelen as a Parlement in December 1473 (to January 1477), with a chamber of accounts there; Guelders was annexed in 1473; the cities of Flanders revolted against Maximilian in 1483-1485 and 1487-1492. Source for S413 D5 (Burgundy 1467-1477 and 1477-1506).'),
 ('inca_cliopatria', 'Cliopatria (Seshat Global History Databank, 2025, CC BY 4.0), the "Inca Empire" polygons 1440-1533 (git clone of the repository, S413); enwiki "Inca Empire" (read through search extracts, S413)',
  'https://github.com/Seshat-Global-History-Databank/cliopatria',
  'Cliopatria\'s Inca polygons: 1440-1449 about 8,900 km2, 1450-1474 about 154,000, 1475-1481 about 434,000, 1482-1496 about 537,000, 1497-1533 about 2,095,000; the stored figure for 1490 (1.7 million km2) rests on the conquest chronology. Source for S413 D8 (the Inca split at 1471, not proposed).'),
]
RUNGS = {'P00664-06', 'P00509-02', 'P00715-01', 'P00707-04'}
ANCHORS = {'P00681-01'}               # anchor 4, Joseon 1392-1592 (mid-year 1492): left for the M1d close with its G4.6 question (S401 D3, D4)
RUNGTXT = ('first set, all six dimensions read against the E06 rungs (Ming 1402-1449 and 1449-1521, the Mamluks 1279-1341, the '
           'Timurids under Shah Rukh, Florence 1434-1494, Venice 1205-1508, Portugal 1385-1495, the Ottomans 1413-1451, the '
           'Holy Roman Empire 1356-1495, Burgundy 1419-1467, the Inca 1438-1493, the Aztecs 1469-1502, the Hafsids 1370-1488).')
LONGSET = set()
LONGNOTE = {}
GOVC.update({
 'Ordinary for the region and time.': ('All five tests ordinary: no strength or failure is recorded.', '五项皆属一般：未见突出之处或失败之记载。'),
 'Ordinary for the region and period.': ('All five tests ordinary: no strength or failure is recorded.', '五项皆属一般：未见突出之处或失败之记载。'),
})
RULES.update({
 ('tech', 'Standard techniques of the region.'): NOADV,
 ('tech', 'Standard technology of the region.'): NOADV,
 ('tech', 'The usual technology of its region.'): NOADV,
 ('tech', 'The usual technology of its region and time.'): NOADV,
 ('tech', 'The standard technology of the region.'): NOADV,
 ('tech', 'Ordinary for the region and time.'): NOADV,
 ('tech', 'Ordinary for the region and period.'): NOADV,
 ('tech', 'Limited evidence; ordinary for the region and time.'): NOEVT,
 ('tech', 'The ordinary technology of Japan in its time.'): ('Wet-rice farming, iron and timber building ' + TK2[0], '水稻农耕、铁器与木构' + TK2[1]),
 ('tech', 'Irrigation, brick temples and bronze casting: the ordinary technology of the Burmese kingdoms.'): ('Irrigation, brick temples and bronze casting ' + TK2[0], '灌溉、砖砌佛寺与青铜铸造' + TK2[1]),
 ('tech', 'Kora-kora war fleets, forts and imported firearms: the ordinary technology of the island states.'): ('Kora-kora fleets, forts and imported firearms are Military (G3.1): the ordinary toolkit of its age.', '科拉科拉战船、堡垒与输入火器属军事（G3.1）：当世通行技术。'),
 ('tech', 'Wet-rice irrigation and iron working: the ordinary technology of the uplands.'): ('Wet-rice irrigation and iron working ' + TK2[0], '水稻灌溉与冶铁' + TK2[1]),
 ('tech', 'Standard Sahelian iron, horses, cotton weaving and earthen building of the period.'): ('Iron, horses, cotton weaving and earthen building ' + TK2[0], '铁器、马匹、棉织与夯土建筑' + TK2[1]),
 ('tech', 'Mounted archery and felt-yurt pastoralism of the steppe.'): STEPT,
 ('tech', 'Maghrebi farming, irrigation and building of the period.'): ('Irrigated farming and stone building' + TK, '灌溉农耕与石构营建' + TKZ),
 ('tech', 'Mounted archery of the steppe with oasis crafts.'): ('Horse, bow and felt tent with oasis crafts' + TK, '马、弓与毡帐兼绿洲工艺' + TKZ),
 ('cult', 'Ordinary for its region and time.'): ('Letters, churches or mosques in the common forms of its age; no work of note.', '文字、教堂或清真寺循当世通行之式；无著名作品。'),
 ('cult', 'Ordinary for the region and time.'): ('Letters and temples in the common forms of its age; no work of note.', '文字与庙宇循当世通行之式；无著名作品。'),
 ('cult', 'Ordinary for the Rus\' of its time.'): ('Churches, icons and chronicles in the common forms of its age; no work of note.', '教堂、圣像与编年史循当世通行之式；无著名作品。'),
 ('cult', 'Limited evidence; ordinary for its region.'): NOEV,
 ('cult', 'Ordinary output in the Arabic Islamic tradition.'): CULC,
 ('cult', 'Ordinary output in the Persianate Islamic tradition.'): CULC,
 ('cult', 'Ordinary output in the Latin tradition of the East.'): CULC,
 ('cult', 'Ordinary Islamic and Mande court culture.'): ('Court Islam and Mande griot tradition in the common forms of its age; no work of note.', '宫廷伊斯兰与曼德格里奥传统循当世通行之式；无著名作品。'),
 ('econ', 'Ordinary for its region and time.'): AGR,
 ('econ', 'Limited evidence; ordinary for its region.'): NOEV,
 ('econ', 'Limited evidence; ordinary for the region and time.'): NOEV,
 ('mil', 'Ordinary for the region and time.'): HELD,
 ('mil', 'Ordinary for the region and period.'): HELD,
 ('soc', 'Ordinary for the region and period.'): ORD,
 ('soc', 'Ordinary for the region and time.'): ORD,
 ('soc', 'Ordinary for the region and era.'): ORD,
 ('soc', 'Ordinary for medieval Arabia.'): ORD,
 ('soc', 'Ordinary for medieval Iran.'): ORD,
 ('soc', 'Ordinary for the Kantō of its time.'): ORD,
 ('soc', 'Ordinary for Japan of its time.'): ORD,
 ('soc', 'Limited evidence; ordinary for its region.'): NOEV,
 ('soc', 'Limited evidence; ordinary for the region.'): NOEV,
 ('soc', 'Limited evidence; ordinary for the region and time.'): NOEV,
})
TEA = ('C', 'No famine or toll of about a tenth recorded; Theravāda merit-making and monastic schooling in the common forms.', '未见饥荒或约十分之一之死亡；上座部积德与寺院教育循通行之式。', 'D9', 'fact')


# ---------------------------------------------------------------- S417 additions (M1e-1, era E07, rubric 4.3)
SES = 'S417'
PART = 'M1e-1'
RUBRIC = '4.5'
TODAY = '2026-12-04'
PROBE = False
RS.update({
 'contact': ('a contact epidemic recorded in its lands, a toll of about a tenth or more recorded for its region, and the phase ran on three years after it: D (G9.2 reading 1; S416 D4; D6 a).',
             '有来源记接触性疫病及于本政权之地，所在区域有约十分之一以上死亡之记载，且阶段其后延续三年以上：D（G9.2读法一；S416 D4；D6 a）。'),
 'short': ('a two-year phase is read on what it shows: the epidemic of 1520 and the siege fill it (G4.1; D6 a).',
           '两年之阶段就其所见判读：1520年疫病与围城即其全部（G4.1；D6 a）。'),
 'notoll': ('the event is named, but no toll of about a tenth is recorded for the polity or its region: C (G9.2 reading 1; S416 D4).',
            '写明其事，然本政权或其区域无约十分之一死亡之记载：C（G9.2读法一；S416 D4）。'),
 'cend': ('the epidemic reached it only at the phase\'s end: graded on its earlier years (G4.1, G9.2).',
          '疫病于阶段末方至：按此前年份评定（G4.1、G9.2）。'),
 'cap2': ('a toll measured only in the capital is read as a share of the polity\'s stored population (G9.2 reading 2; S416 D4): C.',
          '仅于都城计数之死亡按本政权所存人口折算（G9.2读法二；S416 D4）：C。'),
 'sone': ('the S test not met: in the phase its reach stayed within one civilisation; A by the A test (G1).',
          'S的检验未通过：本阶段其影响限于一个文明；依A的检验为A（G1）。'),
 'overrun': ('the D row: repeatedly overrun by outside powers; the line names them (§4.2 D).', 'D档：屡为外敌侵夺；理由写明侵夺者（§4.2 D）。'),
 'oneres': ('one mine, export boom or monopoly is Economy B at most; A needs a second leading fact (S416 D5).',
            '单一矿产、出口繁荣或专营至多为经济B；评A须另有一项领先之事实（S416 D5）。'),
 'oosE7': ("a region out of contact read in the one world frame: first of its region, not level with the era's leaders (G1; the ladder's E06 Aztec rung).",
           '互不相通之区域置于同一世界参照：为本区域之首，未及当世领先者（G1；E06阶梯三城同盟一级）。'),
 'rungE7': ("the open rung read to the ladder's E07 grade (S393 D8; D7 a).", '开放阶梯按E07阶梯等级判读（S393 D8；D7 a）。'),
})
SOURCES = [
 ('songhai_leo_1526', 'Leo Africanus, The History and Description of Africa (1526), as quoted by Boston University African Studies, "Kingdom of Songhai", and by Strayer and McKay (Macmillan) document readers; enwiki "Askia Muhammad I" and "Sankoré Madrasah" (read through search extracts, S417)',
  'https://www.bu.edu/africa/outreach/teachingresources/history/k_o_songhay',
  'Leo Africanus (in Timbuktu about 1510-1513): great store of doctors, judges, priests and other learned men bountifully maintained at the king\'s cost; food carried to Timbuktu by a large fleet of canoes; Askia Muhammad I (1493-1528) made Songhai the largest empire of West Africa\'s history, deposed by his son Musa (1528-1529). Source for S417 D1-D7 (Songhai, the E07 rung) and D1 (Kano).'),
 ('kaqchikel_plague_1520', 'Annals of the Kaqchikels (Memorial de Sololá), as excerpted by the Virginia Tech module "Demographic catastrophe", Evidence 10; Qatzij no. 3 (Universidad de San Carlos, IDEIPI) on the first epidemic in Kaqchikel lands (read through search extracts, S417)',
  'https://dhrhistory.s4.es.cloud.vt.edu/modules/us/mod01_pop/pdfs/10.pdf',
  'The Annals record that the plague spread in 1520 (day 1 Ah, 3 October 1520) and killed many, among them the authors\' father and grandfather; the first epidemic reached Kaqchikel territory in 1520 by trade with Tenochtitlan, four years before the Spaniards arrived (1524). Source for S417 D6 (the Kaqchikel kingdom 1491-1524, Social welfare D).'),
 ('smallpox_1520_mexico', 'EBSCO Research Starters, "Aztec Empire smallpox epidemic"; R. McCaa, "Spanish and Nahuatl views on smallpox and demographic catastrophe in the conquest of Mexico" (University of Minnesota), with F. Brooks\'s dissenting reading; enwiki "Zuangua" and "Tangaxuan II" (read through search extracts, S417)',
  'https://users.pop.umn.edu/~rmccaa/vircatas/vir6.htm',
  'The smallpox of 1520-1521 in central Mexico is commonly put at a third to a half of the people (EBSCO: 2-5 million dead); Brooks judged it mild, McCaa several times more lethal than in Europe though below a half; the cazonci Zuangua died of it in 1520; Tangaxuan II submitted to Cortés and was burned by Nuño de Guzmán (14 February 1530). Source for S417 D6 (the Purépecha 1520-1530 D, the Aztecs 1519-1521 D) and D1 (Purépecha D, patron named).'),
 ('peasants_war_1525', 'enwiki "German Peasants\' War" (after Blickle 1981); History Today, "The Great German Peasants\' War"; World History Encyclopedia, "German Peasants\' War" (read through search extracts, S417)',
  'https://en.wikipedia.org/wiki/German_Peasants%27_War',
  'The war of 1524-1525 mobilised about 300,000 peasants in the south and centre of the Empire; up to 100,000 were killed, about a tenth or less of a tenth of the Empire\'s people (stored 13 million). Source for S417 D6 (the Holy Roman Empire 1495-1555, Electoral Saxony, Mainz: Social welfare C with the war named).'),
 ('florence_epidemic_1527', 'A. S. Morrison, J. Kirshner and A. Molho, "Epidemics in Renaissance Florence", American Journal of Public Health 75 (1985); enwiki "Siege of Florence (1529-1530)" (read through search extracts, S417)',
  'https://pmc.ncbi.nlm.nih.gov/articles/PMC1646284',
  'Dowry Fund records show the most severe epidemics of Renaissance Florence in 1430, 1437-38, 1449-50, 1478-79 and 1527-31; in the last at least 20-25 per cent of the city\'s people are likely to have died; the imperial siege lasted from 24 October 1529 to 10 August 1530. Source for S417 D2, D6 (Florence 1527-1532: Economy D, Social welfare C by the capital-only reading).'),
 ('lombardy_1520s', 'J. Cartwright, Isabella d\'Este (1903), ch. XXXVII, quoting Sir Nicholas Carew\'s letter to Henry VIII from the Congress of Bologna (1529); S. K. Cohn, "Popular protest during the Italian Wars" (University of Glasgow eprint 305679), on the 1520s as a decade of plague, famine and war (read through search extracts, S417)',
  'https://digi.ub.uni-heidelberg.de/diglit/cartwright1903bd2/0300',
  'Carew in 1529: no labourers in the fields, no dwellers in the villages between Vercelli and Pavia, families begging in the Lombard cities; the 1520s in Italy marked by plague, famine and war; no toll for the duchy is given. Source for S417 D2, D6 (Milan 1521-1535: Economy D, Social welfare C with the plague and famine named).'),
 ('central_european_silver', 'J. U. Nef, "Silver production in Central Europe, 1450-1618", Journal of Political Economy 49 (1941); J. H. Munro, "South German silver mining, merchant-banking and Venetian commerce, 1470-1540" (University of Toronto, 1999); D. Chilosi and O. Volckart, LSE Working Paper 144/10; enwiki "Jakob Fugger" (read through search extracts, S417)',
  'https://www.economics.utoronto.ca/workingPapers/UT-ECIPA-MUNRO-99-02.pdf',
  'New silver at Schwaz, Freiberg, Schneeberg (about 45,000 marks a year in 1476-1485) and Joachimsthal multiplied Central European output two to five times before American silver; the Fuggers of Augsburg held an almost monopolistic hold on European copper and financed the Habsburgs. Source for S417 D2 (the Holy Roman Empire 1495-1555 Economy A; Electoral Saxony B by S416 D5).'),
 ('kongo_afonso', 'enwiki "Kingdom of Kongo" and "Afonso I of Kongo"; World History Encyclopedia, "Kingdom of Kongo"; Royal Museum for Central Africa, "The Kongo kingdom" (read through search extracts, S417)',
  'https://www.africamuseum.be/en/discover/history_articles/kongo-kingdom',
  'Kongo\'s governors served terms set by the king and appointed their own clients; nzimbu shells from Luanda were the currency; Afonso I (1509-1542/43) won the succession war of 1506 with Portuguese help, sent students and his son Henrique to Europe and wrote to Lisbon and Rome. Source for S417 D2, D3, D5 (Kongo 1491-1543).'),
]
RUNGS = {'P00731-02'}
ANCHORS = {'P00715-02'}              # anchor 25 (the Inca 1493-1527) is already on rubric 4.2 (S414) and stays out
RUNGTXT = ('first set, all six dimensions read against the E07 rungs (the Ottomans 1451-1683, the Mughals 1556-1707, Ming 1572-1644, '
           'Castile 1516-1598, the Safavids under Abbas I, the Dutch 1588-1648, Portugal 1495-1580, Tudor England, Hideyoshi\'s Japan, '
           'Poland-Lithuania, Bohemia 1526-1618, Saadi Morocco, Songhai, Kanem-Bornu 1570-1645, Ayutthaya 1584-1629, Benin) and, for the '
           'Americas, the E06 Aztec and Inca rungs.')
RUNGTXT_ZH = '第一组，六项维度均对照E07阶梯判读（美洲兼对照E06三城同盟与印加两级）。'
LONGSET = set()
LONGNOTE = {
 'P01650-01': ('Long phase: the kings of the line of Puna are known only from genealogies, and no turning point is datable inside the phase (300 years). ',
               '长阶段：普纳一系诸王仅见于谱系，阶段内无可定年之转折（三百年）。'),
}
WIDE = re.compile(WIDE.pattern +
                  r"|early modern (Europe|Asia|India|Iran|Japan|world)|Atlantic world|Indian Ocean world|Christendom"
                  r"|(Catholic|Protestant|Latin|Italian|German|Baltic|Balkan|Danubian|Iberian) (Europe|states|world|princes|lands)"
                  r"|gunpowder empires|Islamic gunpowder|Sinosphere|Sinitic|Confucian world|of the Empire's|Reich of its time"
                  r"|Hausa states|Akan states|Yoruba states|West African forest|Gold Coast states|Sahel|Great Lakes|Swahili"
                  r"|Indic|Mughal India|Rajput states|Deccan sultanates|Malay world|Indonesian archipelago|Philippine"
                  r"|Pacific islands|Polynesian|Plains|Eastern Woodlands|Iroquoian|colonial Americas|Spanish America"
                  r"|for (a|an) (small|petty|minor|middling) (state|principality|kingdom|duchy|county|city)"
                  r"|Rajput|Sudanic|Maghrebi|Mesoamerican|Deccan|of the region|Tai kingdoms|archipelago|island ports|Burmese kingdoms", re.I)
FORTS = ('Forts are Military (G3.1); tank irrigation in common use: the ordinary toolkit of its age.', '城堡属军事（G3.1）；蓄水池灌溉通行：当世通行技术。')
RAJT = ('Hill forts and cavalry are Military (G3.1); farming and stone building: the ordinary toolkit of its age.', '山堡与骑兵属军事（G3.1）；农耕与石构：当世通行技术。')
MAGT = ('Irrigated farming and stone building' + TK, '灌溉农耕与石构营建' + TKZ)
RULES.update({
 ('tech', 'Standard arms, building and irrigation of the region.'): NOADV,
 ('tech', 'Standard arms, building and wet-rice works of the region.'): NOADV,
 ('tech', 'Standard arms, forts and tank irrigation of the Deccan.'): FORTS,
 ('tech', 'Standard Rajput arms, cavalry and hill forts.'): RAJT,
 ('tech', 'Standard Sudanic iron, cavalry, cotton weaving and earthen building of the period.'): ('Iron, cotton weaving and earthen building ' + TK2[0], '铁器、棉织与夯土建筑' + TK2[1]),
 ('tech', 'Medieval Maghrebi farming, irrigation and building.'): MAGT,
 ('tech', 'Early modern Maghrebi farming, irrigation and building.'): MAGT,
 ('tech', 'Mesoamerican stone and chinampa technique.'): WORLD[1:3],
 ('tech', 'Wet-rice irrigation, brick and stucco temples and bronze casting: the ordinary technology of the Tai kingdoms.'): ('Wet-rice irrigation, brick and stucco temples and bronze casting ' + TK2[0], '水稻灌溉、砖构灰塑佛寺与铸铜' + TK2[1]),
 ('tech', 'Wet-rice and swidden farming, iron tools, boats and swivel guns: the ordinary technology of the archipelago.'): ('Wet-rice and swidden farming, iron tools and boats ' + TK2[0] + ' Swivel guns are Military (G3.1).', '水稻与刀耕火种、铁器与舟船' + TK2[1] + '回旋炮属军事（G3.1）。'),
 ('tech', 'Wet-rice and swidden farming, iron tools and boats: the ordinary technology of the archipelago.'): ('Wet-rice and swidden farming, iron tools and boats ' + TK2[0], '水稻与刀耕火种、铁器与舟船' + TK2[1]),
 ('tech', 'Wet-rice irrigation, iron weapons and boats: the ordinary technology of the archipelago.'): ('Wet-rice irrigation, iron weapons and boats ' + TK2[0], '水稻灌溉、铁兵器与舟船' + TK2[1]),
 ('tech', 'Stone-tool Polynesian technology: canoes, irrigated taro and fishponds.'): ('Stone tools, canoes, irrigated taro and fishponds; no metal, wheel or script (G1).', '石器、独木舟、灌溉芋田与鱼塘；无金属、车轮与文字（G1）。'),
 ('tech', 'Boat building, iron and gold working: the ordinary technology of the island ports.'): ('Boat building, iron and gold working ' + TK2[0], '造船、冶铁与金工' + TK2[1]),
})



# ---------------------------------------------------------------- S418 additions (M1e-2, era E07, rubric 4.3)
SES = 'S418'
PART = 'M1e-2'
RUBRIC = '4.5'
TODAY = '2026-12-04'
PROBE = False
RS.update({
 'cocol': ("the cocoliztli of 1545-1548 killed 5-15 million in New Spain, inside Castile's stored territory (§7b): D by G9.2 reading 1 (S416 D4); the ladder's C is listed for the M1e close.",
           '1545—1548年之科科利兹特利致新西班牙五百万至一千五百万人死亡，在卡斯蒂利亚所存疆域之内（§7b）：依G9.2读法一为D（S416 D4）；阶梯之C列入M1e收尾。'),
 'famshort': ('a three-year phase is read on what it shows: the famine of 1555-1556 around Agra and Delhi fills it (G4.1; §4.1 D, G9.3).',
              '三年之阶段就其所见判读：1555—1556年阿格拉与德里一带之饥荒即其全部（G4.1；§4.1 D、G9.3）。'),
 'vassD': ('princes set up and removed by an overlord survive by their patron: the D row, with the patron named (§4.2 D; G3.1 v4.2).',
           '君主由宗主立废，赖庇护者存续：D档，写明庇护者（§4.2 D；G3.1 v4.2）。'),
 'sciT': ('science and cartography are Technology, not Culture (G3.1): credited once, where they belong.',
          '科学与制图属科技而非文化（G3.1）：只计一次，归其所属。'),
 'rungD': ("the rung read on G9.2: the contact epidemics in its own territory give D where the ladder has C; listed for the M1e close (S393 D8; D7 a).",
           '阶梯一级依G9.2判读：本境之接触性疫病为D，阶梯为C；列入M1e收尾（S393 D8；D7 a）。'),
 'large': ("a large state measured against the world of its years, not against its own better years: the facts meet the higher row (G1, at every grade; the E06 and E07 Ming rungs).",
           '大国以当世之世界为参照，不以本朝盛时为参照：其事实合乎较高之档（G1，各等级皆然；E06与E07明代阶梯）。'),
})
SOURCES = [
 ('cocoliztli_1545', 'R. Acuna-Soto, D. W. Stahle, M. K. Cleaveland and M. D. Therrell, "Megadrought and megadeath in 16th century Mexico", Emerging Infectious Diseases 8 (2002); enwiki "Cocoliztli epidemics" (read through search extracts, S418)',
  'https://wwwnc.cdc.gov/eid/article/8/4/01-0175',
  'The cocoliztli of 1545-1548 killed an estimated 5 to 15 million people, up to 80 per cent of the native population of Mexico; that of 1576-1578 another 2 to 2.5 million, about half of those left; the smallpox of 1519-1520 had killed 5 to 8 million. Source for S418 D6, D7 (Castile 1516-1598, Social welfare D, the rung cell for the M1e close).'),
 ('patio_process', 'enwiki "Patio process" and "Bartolomé de Medina (mining specialist)"; Encyclopaedia Britannica, "patio process"; A. Probert, "Bartolomé de Medina: the patio process and the sixteenth century silver crisis" (read through search extracts, S418)',
  'https://en.wikipedia.org/wiki/Patio_process',
  'Bartolomé de Medina first used mercury amalgamation of silver ore at scale at Pachuca in New Spain in 1554 (some sources 1555 or 1557); the viceroy granted him a patent; the process replaced smelting as the main silver process of Spanish America until the 20th century. Source for S418 D4, D7 (Castile 1516-1598, Technology B).'),
 ('lisbon_plague_1569', 'Museu Virtual do Seguro, "1569 - the great plague comes to Portugal"; historyatlas, "The 1569 plague in Lisbon"; enwiki "Manueline Ordinances"; Encyclopedia.com, "Ordenações do Reino" (read through search extracts, S418)',
  'https://museuvirtualdoseguro.pt/timeline_slider_post/1569-big-plague/',
  'The Great Plague of Lisbon (July 1569 to spring 1570) killed some 50,000-60,000 in the city, about 4 per cent of the realm (stored 1.6 million); the Manueline Ordinances, a complete compilation of Portuguese law, were issued in 1512-1513 and in revised print in 1521 and governed the overseas possessions. Source for S418 D5, D6, D7 (Portugal 1495-1580).'),
 ('tudor_poor_laws', 'EBSCO Research Starters, "Elizabethan Poor Law"; workhouses.org.uk, "Origins of the Old Poor Law"; enwiki "Tudor poor laws" (read through search extracts, S418)',
  'https://www.workhouses.org.uk/poorlaws/origins.shtml',
  'The act of 1536 set up parish collections for the impotent poor; the act of 1552 introduced registers of the poor; compulsory poor-taxes in London, Norwich, York and other towns were made national in 1572 with a poor rate assessed by justices of the peace and administered by parish overseers; the acts of 1597 and 1601 codified the system. Source for S418 D6, D7 (Tudor England, Social welfare B).'),
 ('sher_shah_admin', 'Abbas Khan Sarwani, Tarikh-i Sher Shahi (c. 1580), as summarised by selfstudyhistory and GKToday; Journal of the Royal Asiatic Society, "Sher Shah\'s revenue system"; enwiki "Sher Shah Suri" (read through search extracts, S418)',
  'https://selfstudyhistory.com/2015/01/28/the-establishment-of-the-north-indian-empire-the-surs/',
  'Sher Shah (1540-1545) divided the realm into 47 sarkars and their parganas, assessed revenue on measured land with written pattas, struck the silver rupiya of 178 grains, and built about 1,700 sarais on the roads from Sonargaon to the Indus with markets and the post; Todar Mal served under him; Akbar kept much of the system. Source for S418 D2, D5, D6 (the Sur Empire 1538-1554).'),
 ('ming_1522_kunqu', 'Library of Congress, "An illustrated book of the Story of Three Kingdoms" (the Jiajing edition of 1522); Z. Chen, University of Alberta thesis (2017), on commercial printing of novels from 1522; enwiki "Kunqu"; Chinese Arts Quarterly (CCNU) on Wei Liangfu (read through search extracts, S418)',
  'https://blogs.loc.gov/international-collections/2016/12/an-illustrated-book-of-the-story-of-three-kingdoms/',
  'The Sanguozhi tongsu yanyi was printed in the first Jiajing year (1522), the start of the commercial printing of novels; Wei Liangfu (fl. 1522-1573) refined the Kunshan tunes after the 1550s into kunqu, which became the national elite theatre. Source for S418 D3 (Ming 1521-1572, Culture A).'),
 ('safavid_painters', 'Metropolitan Museum of Art, "The Shahnama of Shah Tahmasp"; Encyclopaedia Britannica, "Mir Sayyid Ali"; enwiki "Abd al-Samad" and "Mir Musavvir"; Encyclopedia.com, "Mughal painting" (read through search extracts, S418)',
  'https://www.metmuseum.org/essays/the-shahnama-of-shah-tahmasp',
  'The Shahnama of Shah Tahmasp was painted in the royal workshop at Tabriz about 1522-1540 and given to Selim II in 1568; Mir Sayyid Ali and Abd al-Samad of Tahmasp\'s atelier left for Humayun (1549-1555) and founded the Mughal school of painting. Source for S418 D3 (the Safavids under Tahmasp, Culture A; the Mughals 1540-1556).'),
 ('habsburg_nl_1531', 'enwiki "Council of State of the Habsburg Netherlands", "Privy Council of the Habsburg Netherlands" and "Gemma Frisius"; MacTutor (St Andrews), "Regnier Gemma Frisius"; P. Spicker (ed.), The Origins of Modern Welfare (2010), on Vives and the Ypres scheme (read through search extracts, S418)',
  'https://en.wikipedia.org/wiki/Council_of_State_of_the_Habsburg_Netherlands',
  'Charles V set up three collateral councils (State, Privy, Finances) by a decree of 1 October 1531; Gemma Frisius at Leuven proposed triangulation for surveying in 1533 and made globes with Mercator (1536-1537); Ypres reformed its poor relief in 1525 and Vives wrote De subventione pauperum for Bruges (1526). Source for S418 D3-D6 (the Burgundian State 1506-1555).'),
 ('siena_siege_1555', 'J. Rickard, "Siege of Siena, January 1554 - April 1555", historyofwar.org; enwiki "Republic of Siena" and "Battle of Marciano" (read through search extracts, S418)',
  'https://www.historyofwar.org/articles/siege_siena_1553_5.html',
  'The imperial and Florentine siege of Siena lasted from January 1554 to April 1555; Marciano (2 August 1554) ended hope of relief and starvation forced the surrender on 21 April 1555. Source for S418 D6 (Siena 1525-1555: the siege at the phase\'s end, Social welfare C).'),
]
RUNGS = {'P00528-09', 'P00579-04', 'P00487-11'}
ANCHORS = {'P00542-07'}               # anchor 18 (Benin 1504-1606): left for the M1e close (S416 D2); Joseon 1506-1592 already on 4.2
RUNGTXT = ('first set, all six dimensions read against the E07 rungs (the Ottomans 1451-1683, the Mughals 1556-1707, Ming 1572-1644, '
           'Castile 1516-1598, the Safavids under Abbas I, the Dutch 1588-1648, Portugal 1495-1580, Tudor England, Hideyoshi\'s Japan, '
           'Poland-Lithuania, Bohemia 1526-1618, Saadi Morocco, Songhai, Kanem-Bornu 1570-1645, Ayutthaya 1584-1629, Benin) and the '
           'E06 Ming 1449-1521 rung.')
RUNGTXT_ZH = '第一组，六项维度均对照E07阶梯判读（兼对照E06明代1449—1521年一级）。'
LONGSET = set()
LONGNOTE = {}
RULES.update({
 ('tech', 'The ordinary technology of its region and time.'): NOADV,
 ('tech', 'The standard technology of its region and time.'): NOADV,
 ('tech', 'Standard technology of the region.'): NOADV,
 ('tech', 'Standard Sahelian iron, cavalry, river craft and earthen building of the period.'): ('Iron, cavalry, river craft and earthen building ' + TK2[0], '铁器、骑兵、河船与夯土建筑' + TK2[1]),
})
IRV = lambda e, z: PATRON(e, z)
SOCD = ('C', 'No famine or toll of about a tenth recorded; caste strata are a label, not a livelihood fact (G9).', '未见饥荒或约十分之一之死亡；种姓阶层属标签，非生计事实（G9）。', 'D6', 'rep')
SOCI = ('C', 'No famine or toll of about a tenth recorded for these highlands (G9.2).', '此山地未见饥荒或约十分之一死亡之记载（G9.2）。', 'D9', 'fact')
DECT = ('C', 'Guns, forts and fleets are Military (G3.1); tanks, brick and stone building in common use: the ordinary toolkit.', '火器、城堡与舰队属军事（G3.1）；水塘与砖石营建通行：当世通行技术。', 'D4', 'g31')
JAVT = GUNS('Bronze cannon, forts and large junks', '铜炮、要塞与大型帆船')
BURT = GUNS('Portuguese gunners, cast cannon and forts', '葡萄牙炮手、铸炮与要塞')
GOVSTOCK = 'Tests ordinary: revenue offices and governors as in other Deccan states; '
GOVSTOCKZ = '五项皆属一般：税司与总督同于他邦；'

# ---------------------------------------------------------------- S419 additions (M1e-3, era E07, rubric 4.3)
SES = 'S419'
PART = 'M1e-3'
RUBRIC = '4.5'
TODAY = '2026-12-04'
PROBE = False
RS.update({
 'rungE7f': ("the rung read to the ladder's E07 grade (S393 D8, D10; D7 a).", '阶梯之一级按E07阶梯等级判读（S393 D8、D10；D7 a）。'),
 'ywar': ("the Thirty Years' War took about a fifth of the Empire's people and a third of Saxony's by 1645, and the phase ran on after it began: D by G9.2 reading 1 (S416 D4).",
          '三十年战争致帝国约五分之一、萨克森至1645年约三分之一人口死亡，本阶段于战事开始后仍延续：依G9.2读法一为D（S416 D4）。'),
 'relw': ('the wars of religion (1562-1598) killed two to four million of some 18 million (Knecht), and the phase ran on to 1643: D by G9.2 reading 1 (S416 D4).',
          '宗教战争（1562—1598年）致约一千八百万人中二百万至四百万死亡（克内希特），本阶段延续至1643年：依G9.2读法一为D（S416 D4）。'),
 'calv': ('the S test not met: Reformed Christianity spread across western and central Europe in these years, not across civilisations or continents; A by the A test (G1).',
          'S的检验未通过：归正宗于此期传遍西欧与中欧，未跨越文明或大洲；依A的检验为A（G1）。'),
 'occ': ("the depopulation of the plain lay in Ottoman Hungary, outside its stored territory (§7b); no toll of about a tenth recorded for Royal Hungary (G9.2).",
         '平原之荒芜在奥斯曼所占之匈牙利，不在其所存疆域之内（§7b）；王室匈牙利未见约十分之一死亡之记载（G9.2）。'),
 'bond': ('bondage before 1800 counts against B and A, not as D by itself (G9.1); no famine or toll of about a tenth recorded.',
          '1800年前之人身依附仅为评B、A之减分，本身不构成D（G9.1）；未见饥荒或约十分之一之死亡。'),
 'endK': ("the Safavid massacres and deportations of 1614-1616 fell in the phase's last years: graded on its earlier years (G4.1, G9.2).",
          '1614—1616年萨法维之屠杀与迁徙在阶段末数年：按此前年份评定（G4.1、G9.2）。'),
 'expel2': ("the expulsion of the Moriscos (1609-1614) carried off about a fifth of the Crown's people and a third of Valencia's, and the phase ran on: D (G9.2, as the 1492 reading measured it against a tenth).",
            '摩里斯科人之驱逐（1609—1614年）带走王国联合体约五分之一、瓦伦西亚约三分之一人口，本阶段延续其后：D（G9.2，依1492年之读法以十分之一衡量）。'),
})
SOURCES = [
 ('geneva_academy', 'Encyclopaedia Britannica, "Education: the Calvinist Reformation"; History Today, "John Calvin, the making of the reformer"; EBSCO Research Starters, "John Calvin" (read through search extracts, S419)',
  'https://www.britannica.com/topic/education/The-Calvinist-Reformation',
  'Calvin founded the Genevan Academy in 1559, which under Beza trained ministers who carried the Reformed church to France, the Netherlands, Scotland and England; the church order of Geneva became the model of Reformed churches across Europe. Source for S419 D3 (Geneva 1534-1603, Culture S->A).'),
 ('saxony_30yw', "B. Heal, \"Lutheran religious life during the Thirty Years War\", Journal of Ecclesiastical History (Cambridge); V. Gierok, \"The Thirty Years' War and the decline of urban Germany\" (Oxford), after P. H. Wilson (2008); enwiki \"Electorate of Saxony\" (Blaschke) (read through search extracts, S419)",
  'https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7F377159E054BED4703D73078721DA4C',
  "Electoral Saxony's pre-war population of about 1.5 million was reduced by about a third by 1645 (Blaschke: about half); Wilson puts the war's toll in the Empire at about a fifth, 16 million in 1600 to about 12.8 million in 1650. Source for S419 D6 (Saxony 1547-1648 Social welfare D; the Empire 1555-1648 and Mainz D kept)."),
 ('french_wars_toll', 'enwiki "French Wars of Religion" (after R. J. Knecht, The French Civil Wars, 2002, p. 91) (read through search extracts, S419)',
  'https://en.wikipedia.org/wiki/French_Wars_of_Religion',
  'Between two and four million people died from violence, famine or disease directly caused by the wars of religion of 1562-1598. Source for S419 D6 (France 1562-1643, Social welfare C->D, against a stored population of 18.5 million).'),
 ('morisco_expulsion', 'enwiki "Expulsion of the Moriscos" and "Morisco"; J. Ardit, Catalan Historical Review (IEC), on the Valencian Moriscos (read through search extracts, S419)',
  'https://en.wikipedia.org/wiki/Expulsion_of_the_Moriscos',
  'The Moriscos expelled in 1609-1614 were about a fifth of the people of the Crown of Aragon and a third of the Kingdom of Valencia (130,000 of 405,000 in 1609 by Ardit). Source for S419 D10 (the Crown of Aragon 1516-1640, Social welfare D kept).'),
 ('bohemia_schools', 'J. Polišenský, "Comenius and universal education in his native country" (Éditions de la Sorbonne); Czech School Inspectorate, history of schooling; Folia Historica Bohemica 36 (2021) on the Unity of Brethren (read through search extracts, S419)',
  'https://books.openedition.org/psorbonne/82362',
  'Literacy spread in Bohemia through the Unity of Brethren, which required regular school attendance, and the Hussite catechisms and the Czech primer of 1547; Utraquist towns kept Latin town schools under the supervision of Prague University in the 16th century, until 1620. Source for S419 D6, D7 (Bohemia 1526-1618, Social welfare B).'),
 ('council_troubles', 'Encyclopaedia Britannica, "Council of Troubles"; slovaronline, "Council of Troubles (Raad van Beroerten)"; Leiden University thesis, "A slaughterhouse of men: chronicling local justice under the Duke of Alba" (read through search extracts, S419)',
  'https://britannica.com/topic/Council-of-Troubles',
  'Alba set up the Council of Troubles in 1567; modern estimates give some 7,000 convictions in 1568-1573, with death sentences and confiscations; chroniclers recorded 1,034 executions in 1568 alone. Source for S419 D5 (the Habsburg Netherlands 1555-1581, Law weak, Governance C->D).'),
 ('hideyoshi_kenchi', 'Encyclopaedia Britannica, "Japan: early modern Japan" (the Taikō land survey 1583-1598, the sword hunt of 1588); World History Encyclopedia, "The Japanese invasion of Korea, 1592-8" (158,000 men); nippon.com (read through search extracts, S419)',
  'https://www.britannica.com/place/Japan/Early-modern-Japan-1550-1850',
  'The Taikō land survey was carried out across Japan from 1583 to 1598; the sword hunt of 1588 disarmed the peasantry and the status edicts separated the classes; in 1592 some 158,000 men were sent to Korea, with another 100,000 in reserve. Source for S419 D5, D7 (Hideyoshi 1582-1600, the rung).'),
 ('kakheti_1614', 'enwiki "Abbas I\'s Kakhetian and Kartlian campaigns" and "Teimuraz I of Kakheti" (read through search extracts, S419)',
  'https://en.wikipedia.org/wiki/Abbas_I%27s_Kakhetian_and_Kartlian_campaigns',
  "Abbas I's four campaigns of 1614-1617 in Kartli and Kakheti killed perhaps 60,000-100,000 Georgians and deported 130,000-200,000 to Iran; Constantine I killed his father Alexander II of Kakheti in an Iranian-sponsored coup (1605). Source for S419 D1, D6, D10 (Kakheti 1574-1616, Kartli 1555-1633)."),
 ('morocco_plague_1597', 'Yabiladi, "Ahmed al-Mansur, the sixteenth-century Moroccan sultan who died of the plague" (after S. Cory, Reviving the Islamic Caliphate in Early Modern Morocco, 2016); enwiki "Anglo-Moroccan alliance"; Fanack, "The Saadis"; UC dissertation on Saadian sugar (eScholarship) (read through search extracts, S419)',
  'https://en.yabiladi.com/articles/details/93148/ahmed-al-mansur-sixteenth-century-moroccan.html',
  "The plague of 1597-1598 took at least 450,000 Moroccan lives and returned in 1602; Sous sugar, ostrich feathers and saltpetre were exchanged for English cloth and arms after the Barbary Company (1585); Saadian Morocco was briefly one of the world's top sugar producers. Source for S419 D2, D4, D6, D7 (Ahmad al-Mansur, the rung)."),
 ('sixtus_v', 'Encyclopaedia Britannica, "Sixtus V"; Catholic Encyclopedia (New Advent), "Pope Sixtus V"; enwiki "Immensa aeterni Dei" (read through search extracts, S419)',
  'https://www.britannica.com/biography/Sixtus-V',
  'Gregory XIII left the Papal States in chaos with widespread banditry (12,000-27,000 bandits by one estimate); Sixtus V (1585-1590) suppressed the brigands within two years and by the bull Immensa aeterni Dei (January 1588) set up fifteen permanent congregations for the Church and the Papal States. Source for S419 D5 (the Papal States 1527-1648).'),
 ('bayinnaung', 'enwiki "Bayinnaung", "First Toungoo Empire" and "Burmese-Siamese War (1563-1564)"; EBSCO Research Starters, "Bayinnaung" (read through search extracts, S419)',
  'https://en.wikipedia.org/wiki/Bayinnaung',
  "Bayinnaung took Ayutthaya (1564, 1569), Lan Na and Lan Xang with armies of some 60,000 and Portuguese mercenaries; his empire was a loose collection of kingdoms loyal to him as universal ruler, held by patron-client ties, and Ava and Siam revolted within two years of his death. Source for S419 D1, D5 (Toungoo 1550-1581)."),
 ('guria_ottoman', 'enwiki "House of Gurieli", "Rostom Gurieli" and "Principality of Guria" (read through search extracts, S419)',
  'https://en.wikipedia.org/wiki/House_of_Gurieli',
  'The Ottomans blockaded Guria and took Gonio, Adjara and Chaneti in 1547; the Gurieli were forced to pay tribute to the Ottoman Empire from the mid-16th century. Source for S419 D1 (Guria 1545-1625, Military D with the patron named).'),
 ('eshaqvand_gilan', 'enwiki "Eshaqvand dynasty", "History of Gilan" and "Fuman, Iran" (read through search extracts, S419)',
  'https://en.wikipedia.org/wiki/Eshaqvand_dynasty',
  'The Eshaqvands ruled western Gilan (Bia-pas) from Fuman; Jamshid Khan moved the capital to Rasht in 1572-1573; Shah Abbas I annexed Gilan in 1592. Source for S419 D1, D5 (the Eshaqvand dynasty 1558-1592).'),
]
RUNGS = {'P00355-07', 'P00766-07', 'P00807-02'}
ANCHORS = {'P00621-02'}               # anchor 11 (the Ottomans 1451-1683): left for the M1e close (S416 D2)
RUNGTXT = ('first set, all six dimensions read against the E07 rungs (the Ottomans 1451-1683, the Mughals 1556-1707, Ming 1572-1644, '
           'Castile 1516-1598, the Safavids under Abbas I, the Dutch 1588-1648, Portugal 1495-1580, Tudor England, Hideyoshi\'s Japan, '
           'Poland-Lithuania, Bohemia 1526-1618, Saadi Morocco, Songhai, Kanem-Bornu 1570-1645, Ayutthaya 1584-1629, Benin).')
RUNGTXT_ZH = '第一组，六项维度均对照E07阶梯判读。'
LONGSET = set()
LONGNOTE = {
 'P01649-01': ('Long phase: the chiefs between Māʻilikūkahi and Kākuhihewa are known only from genealogies, and no turning point is datable inside the phase (200 years). ',
               '长阶段：马伊利库卡希至卡库希赫瓦诸首领仅见于谱系，阶段内无可定年之转折（二百年）。'),
 'P00592-04': ('Long phase: Ajuran rule is known mainly from tradition, and no turning point is datable before its fall (c. 1650). ',
               '长阶段：阿朱兰之统治主要见于传说，其衰亡（约1650年）前无可定年之转折。'),
}
RULES.update({
 ('tech', 'Standard techniques of the region.'): NOADV,
 ('cult', 'Ordinary output for a small state.'): CULC,
 ('tech', 'Standard Deccan arms: cavalry, matchlocks and hill forts.'): ('Cavalry, matchlocks and hill forts ' + TK2[0], '骑兵、火绳枪与山堡' + TK2[1]),
 ('tech', 'Ordinary for the region and period.'): NOADV,
})


# ---------------------------------------------------------------- S420 additions (M1e-4, era E07, rubric 4.3)
SES = 'S420'
PART = 'M1e-4'
RUBRIC = '4.5'
TODAY = '2026-12-04'
PROBE = False
RS.update({
 'mingt': ('the famines and epidemics of the 1630s-1640s and the rebel wars killed well over a tenth in north China, and the phase ran on after they began: D by G9.2 reading 1 (the Ming-Qing transition; S416 D4).',
           '1630—1640年代之饥荒、疫病与流寇之战致华北逾十分之一人口死亡，阶段于其后延续：依G9.2读法一为D（明清易代；S416 D4）。'),
 'venp': ('the plague of 1630-1631 killed about a third of Venice and 500,000-600,000 on the mainland (Nani, Casoni), well over a tenth of the Republic, and the phase ran on to 1669: D by G9.2 reading 1 (S416 D4).',
          '1630—1631年之疫致威尼斯城约三分之一、大陆领地五十至六十万人死亡（纳尼、卡索尼），远逾全共和国十分之一，阶段延续至1669年：依G9.2读法一为D（S416 D4）。'),
 'itp': ('the plague of 1630-1631 took between a fifth and a quarter of the people of northern Italy and Tuscany (Britannica), and the phase ran on: D by G9.2 reading 1 (S416 D4).',
         '1630—1631年之疫致意大利北部与托斯卡纳五分之一至四分之一人口死亡（大英百科），阶段延续其后：依G9.2读法一为D（S416 D4）。'),
 'itp56': ('the plague of 1656-1657 took about a fifth of the people of southern Italy, Lazio and Genoa (Britannica), and the phase ran on: D by G9.2 reading 1 (S416 D4).',
           '1656—1657年之疫致意大利南部、拉齐奥与热那亚约五分之一人口死亡（大英百科），阶段延续其后：依G9.2读法一为D（S416 D4）。'),
 'casp': ('the plague of 1596-1601 killed some 500,000 in Castile, about a tenth (MacKay), in the phase\'s first years, and the phase ran on: D by G9.2 reading 1 (S416 D4).',
          '1596—1601年之疫致卡斯蒂利亚约五十万人死亡，约十分之一（麦凯），在阶段之初，阶段延续其后：依G9.2读法一为D（S416 D4）。'),
 'sard': ('the plague of 1652-1656 killed over half the people of northern Sardinia in its first wave, and the phase ran on: D by G9.2 reading 1 (S416 D4).',
          '1652—1656年之疫首波致撒丁岛北部逾半人口死亡，阶段延续其后：依G9.2读法一为D（S416 D4）。'),
 'ywar2': ("the Thirty Years' War reached its lands, about a fifth of the Empire's people died (Wilson; Franz higher), and the phase ran on: D by G9.2 reading 1 (S416 D4); how a war's toll over the Empire is read for its member states is listed for the M1e close.",
           '三十年战争及于其地，帝国约五分之一人口死亡（威尔逊；弗朗茨所估更高），阶段延续其后：依G9.2读法一为D（S416 D4）；战争于帝国全境之死亡如何适用于各成员邦，列入M1e收尾。'),
 'rungXe': ("the rung read on G3.1: guns, forts and gunners are Military, and no other technique is recorded; the ladder's B is listed for the M1e close (S393 D8; D7 a).",
            '阶梯之一级依G3.1判读：火器、城堡与炮手属军事，别无技术记载；阶梯之B列入M1e收尾（S393 D8；D7 a）。'),
 'twoeco': ('A test met with a second leading fact beside the one resource (S416 D5): the line names the comparison (G7).',
            '单一资源之外另有一项领先之事实，A的检验通过（S416 D5）：理由写明所比较之对象（G7）。'),
})
SOURCES = [
 ('italy_plague_1630', 'enwiki "1629-1631 Italian plague" (after Hays 2005); Encyclopaedia Britannica, "Italy: the 17th-century crisis"; C. B. Vicentini and C. Contini (University of Ferrara) on Venice after Nani and Casoni; G. Lazzari et al., "A digital reconstruction of the 1630-1631 large plague outbreak in Venice", Scientific Reports 10 (2020) (read through search extracts, S420)',
  'https://en.wikipedia.org/wiki/1629%E2%80%931631_Italian_plague',
  'City tolls of 1630-1631: Verona 61 %, Parma 50 %, Milan 46 %, Venice 33 % (46,000 of 140,000), Bologna 24 %, Florence 12 %; Nani put the dead on the Venetian mainland at 500,000, Casoni at 600,000; Britannica: the plagues of 1630-1631 in northern Italy and Tuscany and of 1656-1657 in southern Italy, Lazio and Genoa cost between a quarter and a fifth of the people. Source for S420 D6, D10 (Venice 1573-1669, Tuscany, Parma, Mantua, Milan, the Three Leagues).'),
 ('plague_1656', 'enwiki "Naples Plague (1656)"; S. Scasciamacchia et al., "Plague epidemic in the Kingdom of Naples, 1656-1658", Emerging Infectious Diseases 18 (2012); Journal of Preventive Medicine and Hygiene 63 (2022) on Genoa and Sardinia; Eurostudium (Sapienza) on Genoa and Rome (read through search extracts, S420)',
  'https://en.wikipedia.org/wiki/Naples_Plague_(1656)',
  'The plague came from Spain to Sardinia in 1652 (first wave in the north killing over 55 %), to Naples in 1656 (up to 1.25 million dead in the kingdom, Naples about half its people) and to Genoa (about half the city, some 60,000); Sicily and parts of Calabria and Apulia were not affected. Source for S420 D10 (Naples, Genoa, Sardinia Social welfare D; Sicily C).'),
 ('castile_plague_1596', 'R. MacKay, Life in a Time of Pestilence: the Great Castilian Plague of 1596-1601 (Cambridge University Press, 2019), publisher\'s summary; enwiki "Great Plague of Seville" (read through search extracts, S420)',
  'https://www.cambridge.org/core/books/life-in-a-time-of-pestilence/introduction/7B4E697CA8B85314CCEF6CC4D0A97DED',
  'The plague landed at Santander in late 1596 and in five years killed some 500,000 in Castile, about 10 per cent of the people; the Great Plague of Seville (1647-1652) killed up to a quarter of the city. Source for S420 D6 (Castile 1598-1665, Social welfare D).'),
 ('kanei_famine', 'enwiki "Kan\'ei Great Famine" (read through search extracts, S420)',
  'https://en.wikipedia.org/wiki/Kan%27ei_Great_Famine',
  'The Kan\'ei famine of 1640-1643, after the rinderpest of 1638 and the eruption of 1640, killed an estimated 50,000-100,000 people. Source for S420 D6 (the Edo shogunate 1600-1651, Social welfare C).'),
 ('thirty_years_toll', 'G. Franz, Der Dreissigjährige Krieg und das deutsche Volk, as mapped in German History in Documents and Images; Q. Outram, "The socio-economic relations of warfare and the military mortality crises of the Thirty Years\' War" (White Rose eprint 385); Encyclopaedia Britannica on Württemberg (read through search extracts, S420)',
  'https://germanhistorydocs.org/en/from-the-reformations-to-the-thirty-years-war-1500-1648/estimated-casualties-during-the-thirty-years-war',
  'Franz estimated losses of about 40 per cent in the countryside and 33 per cent in the towns of the Empire, unevenly spread; Württemberg fell from 450,000 to 100,000 under the imperial occupation of 1634-1638; Brandenburg lost about half. Source for S420 D6, D10 (Austria, Bavaria, Cologne, Trier: Social welfare D by G9.2 reading 1).'),
]
RUNGS = {'P00301-10', 'P00664-08', 'P00655-10', 'P00761-07', 'P00804-01', 'P00812-04'}
ANCHORS = {'P00782-02'}               # anchor 8 (the Mughals 1556-1707): left for the M1e close (S416 D2)
RUNGTXT = ('first set, all six dimensions read against the E07 rungs (the Ottomans 1451-1683, the Mughals 1556-1707, Ming 1572-1644, '
           'Castile 1516-1598, the Safavids under Abbas I, the Dutch 1588-1648, Portugal 1495-1580, Tudor England, Hideyoshi\'s Japan, '
           'Poland-Lithuania, Bohemia 1526-1618, Saadi Morocco, Songhai, Kanem-Bornu 1570-1645, Ayutthaya 1584-1629, Benin).')
RUNGTXT_ZH = '第一组，六项维度均对照E07阶梯判读。'
LONGSET = set()
LONGNOTE = {
 'P00906-01': ('Long phase: the chiefs of the line of ʻUmi-a-Līloa are known from genealogies and chants, and no turning point is datable before Alapaʻinui (235 years). ',
               '长阶段：乌米-阿-利洛阿一系诸首领仅见于谱系与颂歌，阿拉帕伊努伊之前无可定年之转折（二百三十五年）。'),
 'P01648-01': ('Long phase: the kings from Piʻilani to Kahekili II are known from genealogies and chants, and no turning point is datable inside the phase (283 years). ',
               '长阶段：皮伊拉尼至卡赫基利二世诸王仅见于谱系与颂歌，阶段内无可定年之转折（二百八十三年）。'),
}
RULES.update({
 ('tech', 'The ordinary technology of the steppe in its time.'): STEPT,
 ('tech', 'The ordinary steppe arms of the time.'): STEPT,
 ('tech', 'The great fortress of Wolio; archipelago shipbuilding.'): ('The Wolio fortress is Military (G3.1); boatbuilding ' + TK2[0], '沃利奥城堡属军事（G3.1）；造船' + TK2[1]),
})
SOCK = lambda e, z, k='bond': ('C', e, z, 'D6', k)


# ---------------------------------------------------------------- S421 additions (M1e-5, era E08, rubric 4.3)
SES = 'S421'
PART = 'M1e-5'
RUBRIC = '4.5'
TODAY = '2026-12-04'
ERA = 'E08'
PROBE = False
RS.update({
 'rungE8': ("the rung read to the ladder's E08 grade (S393 D8, D10; D7 a).", '阶梯之一级按E08阶梯等级判读（S393 D8、D10；D7 a）。'),
 'fr93': ("the famines of 1693-1694 and 1709-1710 killed over two million, about a tenth of the people (O Grada and Chevet; Felix), and the phase ran on: D by G9.2 reading 1 (S416 D4); the ladder's C is listed for the M1e close.",
          '1693—1694与1709—1710年之饥荒致逾二百万人死亡，约十分之一（奥格拉达与谢韦；费利克斯），阶段延续其后：依G9.2读法一为D（S416 D4）；阶梯之C列入M1e收尾。'),
 'kor': ('the Gyeongsin (1670-1671) and Eulbyeong (1695-1696) famines killed a quarter to a third of the people by scholars\' estimates (1.41 million in the Annals for the second), and the phase ran on: D by G9.2 reading 1 (S416 D4).',
         '庚辛（1670—1671年）与乙丙（1695—1696年）大饥荒据学者估计致四分之一至三分之一人口死亡（实录载后者一百四十一万），阶段延续其后：依G9.2读法一为D（S416 D4）。'),
 'swf': ('the famine of 1695-1697 killed about a third of Finland and a fifth of Estonia and Livonia, all inside the realm, and the phase ran on: D by G9.2 reading 1 (S416 D4).',
         '1695—1697年之饥荒致芬兰约三分之一、爱沙尼亚与利沃尼亚约五分之一人口死亡，皆在王国境内，阶段延续其后：依G9.2读法一为D（S416 D4）。'),
 'iroq': ("smallpox from 1634 cut the Mohawk from about 7,700 to 2,800 (Snow), and the phase ran on: a contact epidemic in its lands, D by G9.2 reading 1 (S416 D4).",
          '1634年起之天花使莫霍克人自约七千七百减至二千八百（斯诺），阶段延续其后：接触性疫病及于其地，依G9.2读法一为D（S416 D4）。'),
 'qingt': ('the Ming-Qing transition (the Yangzhou massacre, Sichuan emptied, the coastal evacuation of 1661-1683) killed well over a tenth in its lands: D by G9.2 reading 1 (S416 D4).',
           '明清易代（扬州之屠、四川荒芜、1661—1683年之迁界）致其境内逾十分之一人口死亡：依G9.2读法一为D（S416 D4）。'),
 'dels': ('the wars, famine and plague of 1648-1660 cost Poland an estimated third of its people, and the phase ran on: D by G9.2 reading 1 (S416 D4).',
          '1648—1660年之战争、饥荒与瘟疫致波兰估计三分之一人口损失，阶段延续其后：依G9.2读法一为D（S416 D4）。'),
 'valp': ('the plague of 1647-1652 killed about 20,000 in Valencia and 46,789 in the rest of its kingdom (Gavalda), well over a tenth there, with the Reapers\' War; the phase ran on: D by G9.2 reading 1 (S416 D4).',
          '1647—1652年之疫致瓦伦西亚城约二万、王国其余地方四万六千七百八十九人死亡（加瓦尔达），当地逾十分之一，兼收割者战争；阶段延续其后：依G9.2读法一为D（S416 D4）。'),
 'rag': ('the earthquake of 1667 killed 3,000-5,000, about a tenth of the Republic, and the phase ran on: D (G9.2).',
         '1667年地震致三千至五千人死亡，约共和国十分之一，阶段延续其后：D（G9.2）。'),
 'scf': ('the famine of the 1690s killed 5-15 % of the people of Scotland, and the phase ran on to 1707: D by G9.2 reading 1 (S416 D4).',
         '1690年代之饥荒致苏格兰百分之五至十五人口死亡，阶段延续至1707年：依G9.2读法一为D（S416 D4）。'),
 'decf': ('the famine of 1702-1704 killed some two million in the war-torn south, and the phase ran on to 1707: D by G9.2 reading 1 (S416 D4).',
          '1702—1704年之饥荒致战乱之南方约二百万人死亡，阶段延续至1707年：依G9.2读法一为D（S416 D4）。'),
 'tr58': ('a four-year phase read on what it shows: the Ottoman and Tatar invasions of 1658 and 1661 burned whole districts and carried off captives by thousands; D kept, the toll unmeasured, listed for the M1e close.',
          '四年之阶段就其所见判读：1658与1661年奥斯曼与鞑靼入侵焚毁整区、掳人以千计；D维持，死亡未有定数，列入M1e收尾。'),
 'edoG': ("the rung's Governance read on the five tests: +4 and no test weak gives A by G8.3, as for Edo 1600-1651 (S420); the ladder's B is listed for the M1e close (S393 D8; D7 a).",
          '阶梯之一级之治理依五项检验判读：合计+4且无一项弱，依G8.3为A，同于江户1600—1651年（S420）；阶梯之B列入M1e收尾。'),
 'twocont': ('A test met: the line names the comparison (G7), with origin credit for the later reach of the works made in the phase (G3).',
             'A的检验通过：理由写明所比较之对象（G7），并依本源归属计其后世影响（G3）。'),
})
SOURCES = [
 ('france_famines_1693', 'EBSCO Research Starters, "Famine and Inflation in 17th-Century France" (after J. Felix); C. O Grada and J.-M. Chevet, "Famine and market in ancien regime France", Journal of Economic History 62 (2002); enwiki "List of famines" (read through search extracts, S421)',
  'https://ebsco.com/research-starters/history/famine-and-inflation-17th-century-france',
  'Between 1.3 and 2 million people, roughly a tenth of the population, died in the famine of 1693-1694; the famines of 1693-1694 and 1709-1710 together killed over two million. Source for S421 D6, D7 (France under Louis XIV, Social welfare D kept, the ladder\'s C listed for the M1e close).'),
 ('korea_famines_1670', 'enwiki "Kyongsin Famine"; enwiki "List of famines" (the Eulbyeong famine, 1,410,000 in the Annals); Hankyung, "Josean society changed by the great famines" (read through search extracts, S421)',
  'https://en.wikipedia.org/wiki/Ky%C5%8Fngsin_Famine',
  'The Gyeongsin famine of 1670-1671 killed between 100,000 and a million or more; scholars estimate that it and the Eulbyeong famine of 1695-1696 together killed 23-33 % of Korea\'s people; the Annals record 1,410,000 dead in the second. Source for S421 D6 (Joseon 1637-1724, Social welfare C->D).'),
 ('north_famine_1695', 'enwiki "Great Famine of 1695-1697" and "Great Famine of Estonia"; enwiki "List of famines" (Scotland in the 1690s, 5-15 %; the Deccan 1702-1704, two million; Poland 1648-1660, a third) (read through search extracts, S421)',
  'https://en.wikipedia.org/wiki/Great_Famine_of_1695%E2%80%931697',
  'The famine of 1695-1697 killed about a third of Finland (150,000 of 500,000) and a fifth of Swedish Estonia and Livonia (70,000-100,000); Scotland lost 5-15 % in the famine of the 1690s; the Deccan famine of 1702-1704 killed some two million; Poland lost an estimated third of its people in 1648-1660. Source for S421 D6, D10 (Sweden, Scotland, the Marathas, Poland-Lithuania).'),
 ('mohawk_smallpox', 'US Deadly Events, "1634-1635 smallpox epidemic, Five Nations" (after D. Snow and K. Y. Hopkins); EBSCO Research Starters, "Native American smallpox epidemics in the 17th century"; NLM Native Voices, "1639: smallpox epidemic disrupts the Huron Nation" (read through search extracts, S421)',
  'https://www.usdeadlyevents.com/?p=135',
  'After the smallpox of 1634 the Mohawk fell from about 7,740 to 2,835 (Snow), a decline of some 63 %; the Wendat were halved by 1639 and then dispersed by the Haudenosaunee. Source for S421 D6 (the Haudenosaunee 1609-1701, Social welfare D).'),
 ('dubrovnik_1667', 'enwiki "1667 Dubrovnik earthquake"; P. Balija, "Thefts behind the restoration of Dubrovnik after the great earthquake of 1667", Dubrovnik Annals 24 (2020) (read through search extracts, S421)',
  'https://en.wikipedia.org/wiki/1667_Dubrovnik_earthquake',
  'The earthquake of 6 April 1667 almost destroyed the city and killed some 3,000-5,000, almost half the city\'s people and half the nobility. Source for S421 D10 (Ragusa 1667-1684, Social welfare D).'),
 ('tamagawa_1653', 'enwiki "Tamagawa Aqueduct"; Tokyo Metropolitan Library, "Illustrated map of Tamagawa Aqueduct" (read through search extracts, S421)',
  'https://en.wikipedia.org/wiki/Tamagawa_Aqueduct',
  'The shogunate built the 43-km Tamagawa aqueduct in 1653-1654 to bring drinking water to Edo and irrigation to the villages of the Musashino plateau. Source for S421 D6, D7 (Edo 1651-1716, Social welfare B, the rung).'),
 ('spain_plague_1647', 'enwiki "Great Plague of Seville"; V. J. Escarti after F. Gavalda on the plague in the Kingdom of Valencia, 1647-1652 (IGI Global chapter) (read through search extracts, S421)',
  'https://en.wikipedia.org/wiki/Great_Plague_of_Seville',
  'The plague of 1647-1652 struck Valencia first (some 20,000-30,000 dead in the city; 46,789 more in the rest of the kingdom by Gavalda) and swept north into Aragon and Catalonia; Spain lost some 500,000. Source for S421 D6 (the Crown of Aragon 1640-1700, Social welfare D).'),
 ('transylvania_1658', 'B. Kopeczi (ed.), History of Transylvania, "Demographic change" (Hungarian Electronic Library, MEK); Hungarian Ottoman Wars, "1658" (read through search extracts, S421)',
  'https://mek.oszk.hu/03400/03407/html/230.html',
  'In 1658 and 1661 Ottoman and Tatar armies burned whole districts and carried off captives in groups of 3,000-8,000 (Evliya Celebi); the Hungarian, Szekely, Romanian and Saxon populations suffered huge losses. Source for S421 D10 (Transylvania 1657-1661, Social welfare D kept, the toll unmeasured).'),
]
RUNGS = {'P00339-15', 'P00816-04'}
ANCHORS = {'P00812-02'}               # anchor 22 (the Dutch Republic 1648-1713): left for the M1e close (S416 D2)
RUNGTXT = ('first set, all six dimensions read against the E08 rungs (Qing 1683-1735, France under Louis XIV, Britain 1707-1763, '
           'the Dutch 1648-1713, Russia under Peter I, Edo 1651-1716, Prussia 1740-1772, the Ottomans 1703-1789, the Marathas 1749-1761, '
           'Portugal 1706-1777, Dahomey, Ahom 1682-1769) and the late E07 rungs (the Mughals 1556-1707, the Ottomans 1451-1683, Ming 1572-1644).')
RUNGTXT_ZH = '第一组，六项维度均对照E08阶梯及E07晚期阶梯判读。'
LONGSET = {'P00595-04', 'P00790-04', 'P01744-02', 'P02253-02', 'P02268-02'}   # each has its "Long phase:" note already
LONGNOTE = {}
GOVNOTE = {'P00816-04': RS['edoG']}
RULES.update({
 ('tech', 'Wet-rice irrigation, brick and stucco temples and bronze casting: the ordinary technology of the Tai kingdoms.'):
     ('Wet-rice irrigation, brick and stucco temples and bronze casting' + TK2[0], '水稻灌溉、砖与灰塑佛寺及青铜铸造' + TK2[1]),
 ('tech', 'Wet-rice and swidden farming, iron tools and boats: the ordinary technology of the archipelago.'):
     ('Wet-rice and swidden farming, iron tools and boats' + TK2[0], '水稻与游耕、铁器与船只' + TK2[1]),
 ('tech', 'Wet-rice and swidden farming, iron tools, boats and swivel guns: the ordinary technology of the archipelago.'):
     ('Wet-rice and swidden farming, iron tools, boats and swivel guns' + TK2[0], '水稻与游耕、铁器、船只与回旋炮' + TK2[1]),
 ('tech', 'Subak irrigation, wet rice, temple building and smithing: the ordinary technology of the Balinese states.'):
     ('Subak irrigation, wet rice, temple building and smithing' + TK2[0], '苏巴克灌溉、水稻、建庙与锻冶' + TK2[1]),
 ('tech', 'Irrigation, brick temples and bronze casting: the ordinary technology of the Burmese kingdoms.'):
     ('Irrigation, brick temples and bronze casting' + TK2[0], '灌溉、砖砌佛寺与青铜铸造' + TK2[1]),
 ('tech', 'Wet-rice irrigation, iron weapons and boats: the ordinary technology of the archipelago.'):
     ('Wet-rice irrigation, iron weapons and boats' + TK2[0], '水稻灌溉、铁制兵器与船只' + TK2[1]),
})
RULES.update({
 ('econ', 'Ports trading with the Malay world and Makassar; a shrinking territory.'):
     ('Ports trading with Malay and Makassar merchants; a shrinking territory.', '港口与马来及望加锡商人通商；疆土日蹙。'),
 ('tech', 'Firearms bought from Europeans beside the standard Sahelian crafts.'):
     ('Firearms bought from Europeans beside the savanna crafts' + TK2[0], '自欧洲人购入之火器与草原工艺' + TK2[1]),
 ('cult', 'Islamic scholarship of the region.'):
     ('Islamic scholarship in the common forms of its age; no work of note.', '伊斯兰学术循当世通行之式；无著名作品。'),
 ('tech', 'Cavalry, matchlocks and artillery of the region.'):
     ('Cavalry, matchlocks and artillery are Military (G3.1); the rest ' + TK2[0], '骑兵、火绳枪与火炮属军事（G3.1）；余' + TK2[1]),
 ('soc', 'Han society of Fujian, harmed by the evacuation of the coast.'):
     ('The coastal evacuation harmed Fujian; no toll of about a tenth recorded for these two years (G9.2).', '迁界为害福建；此两年未见约十分之一之死亡（G9.2）。'),
 ('econ', 'Lime quarries and plains trade; coinage from 1669.'):
     ('Lime quarries and trade with the Surma lowlands; coinage from 1669.', '石灰采场与苏尔马低地之贸易；1669年起铸币。'),
})
SOCK = lambda e, z, k='bond': ('C', e, z, 'D6', k)
CNONE = ('No famine or toll of about a tenth recorded for these years; rigid strata are a label, not a livelihood fact (G9).',
         '此期未见饥荒或约十分之一之死亡；等级森严属标签，非生计事实（G9）。')
GUNT = ('Artillery and great forts are Military (G3.1): the ordinary toolkit of its age.', '火炮与巨堡属军事（G3.1）：当世通行技术。')
STONE = ('Mortarless stone walling of royal enclosures is building, credited under Culture (G3.1).', '王室围垣之干砌石墙属建筑，计入文化（G3.1）。')
NEWT = ('Newar bronze casting and woodcarving are art, credited under Culture (G3.1); brick building as elsewhere.', '尼瓦尔青铜铸造与木雕属艺术，计入文化（G3.1）；砖构同于他处。')

# ================================================================ FIRST SET (68 phases; anchor 22, the Dutch Republic, left for the close)
FIRST = {}
# ---- Central Africa
P('P00679-08', '0 0 0 0 -', "Integration weak: Soyo held apart and beat Garcia II's armies four times; the other tests ordinary; Mbwila (1665) ended the phase.",
  '整合为弱：索约自立，四败加西亚二世之军；余项一般；姆布维拉之战（1665年）终结本阶段。', {
  'econ': ('B', 'Nzimbu shell money and raffia cloth currencies, copper and the Dutch and Luanda trade: first of west-central Africa, far below the leaders.', '贝币与酒椰布货币、铜及与荷兰、罗安达之贸易：中西非之首，远不及领先者。', 'D2', 'lead'),
  'mil': ('C', 'Kombi (1647) won with the Dutch and Njinga, but Soyo beat it four times and Mbwila (1665) ended it: held its own at best.', '孔比（1647年）偕荷兰与恩津加获胜，然四败于索约，姆布维拉（1665年）终之：至多守土。', 'D1', 'held'),
  'cult': ('B', "Capuchin missions from 1645 and Brusciotto's Kikongo grammar (1659): one court's Catholicism, read within the kingdom.", '1645年起之嘉布遣会传教与布鲁肖托之刚果语语法（1659年）：一廷之天主教，限于境内。', 'D3', 'court'),
  'tech': ('C', 'Portuguese letters and schools were received; raffia weaving and copper work in common use (G3.1): the ordinary toolkit.', '葡萄牙文字与学校为传入；酒椰织造与铜工通行（G3.1）：当世通行技术。', 'D4', 'adopt'),
  'soc': SOCK('Nobles, free villagers and slaves sold to Luanda and the Dutch; no famine or toll of about a tenth recorded.', '贵族、自由村民与售予罗安达及荷兰之奴隶；未见饥荒或约十分之一之死亡。')})
P('P02338-02', '0 0 0 0 0', "Tests ordinary: grand princes chosen within the da Silva kanda; Kitombo's victory and Kongo's wars did not break the state.",
  '五项皆属一般：大亲王于达席尔瓦氏族内推立；基通博之胜与刚果之战未使国家破裂。', {
  'econ': ('C', "Mpinda's coast trade; Dutch guns are credited under Military (G3.1): one port's trade (A test, 3).", '姆平达之海岸贸易；荷兰枪炮计入军事（G3.1）：一港之贸易（A的检验第3项）。', 'D2', 'one'),
  'mil': ('B', 'Routed the Portuguese at Kitombo (1670) and made kings of Kongo: first among its neighbours, one victory (A test, 2-3).', '于基通博大败葡萄牙人（1670年），拥立刚果国王：称雄邻近，一战而已（A的检验第2—3项）。', 'D1', 'peer')})
# ---- Central Asia
P('P00733-10', '0 0 + 0 0', "Law: Tauke's Zheti Zhargy, a written customary code; the other tests ordinary under the Dzungar wars: one strong test (G8.3).",
  '法令：头克汗之《七法典》，成文之习惯法；准噶尔战事下余项一般：仅一项为强（G8.3）。', {
  'cult': ('C', "Tauke's Zheti Zhargy is a law, credited under Governance (G3.1); oral epic and letters in the common forms.", '头克汗之《七法典》属法令，计入治理（G3.1）；口传史诗与文字循通行之式。', 'D3', 'law')})
# ---- Central Europe
P('P02056-02', '0 + + 0 0', 'Administration: the Chambre des blés (1628) and the Hôpital général; Law: the civil edicts and the consistory; the troubles of 1707 came late.',
  '行政：粮仓局（1628年）与总医院；法令：民事法令与长老会；1707年之乱在后期。', {
  'econ': ('B', 'Watchmaking, banking and gilding in one city of 20,000: above the ordinary, far below Amsterdam and London (A test, 2-3).', '一城二万人之制表、银行与镀金：高于一般，远不及阿姆斯特丹与伦敦（A的检验第2—3项）。', 'D2', 'one'),
  'cult': ('B', 'The Academy and the presses of a Protestant refuge: a regional centre of learning (§4.3 B).', '新教避难之城之学院与书坊：区域性学术中心（§4.3 B）。', 'D3', 'fact'),
  'tech': ('B', 'Huguenot watchmakers made Geneva a centre of the trade, its watches sold across Europe: a craft above the ordinary (§4.4 B).', '胡格诺派制表匠使日内瓦成为制表中心，钟表销于全欧：工艺高于一般（§4.4 B）。', 'D4', 'fact'),
  'soc': ('B', "The Chambre des blés stocked grain against dearth from 1628, beside the Hôpital's poor relief and schools (G9.3).", '粮仓局自1628年储粮备荒，另有总医院之济贫与学校（G9.3）。', 'D6', 'fact')})
P('P00338-15', '0 0 + 0 -', 'Law: the Chamber Court and the Aulic Council heard princes and subjects; Integration weak: the princes sovereign in all but name (Westphalia).',
  '法令：帝国枢密法院与宫廷法院受理诸侯与臣民之讼；整合为弱：诸侯名为臣属而实为主权者（威斯特伐利亚）。', {
  'mil': ('B', 'Imperial armies held Vienna (1683) with Poland and fought France on the Rhine: one ally among several, short of the leaders.', '帝国军偕波兰守维也纳（1683年），于莱茵河与法国作战：诸盟军之一，不及领先者。', 'D1', 'peer'),
  'cult': ('B', 'German baroque courts took Italian and French forms; Leibniz and Bach are one scholar and one composer (A test, 2-3).', '德意志巴洛克诸廷取法意大利与法国；莱布尼茨与巴赫为一学者、一作曲家（A的检验第2—3项）。', 'D3', 'court'),
  'tech': ('B', "Guericke's vacuum pump (1650s), Leibniz's calculus (1684) and the Leopoldina (1652): science above the ordinary (§4.4 B).", '居里克之真空泵、莱布尼茨之微积分（1684年）与利奥波第那学院：科学高于一般（§4.4 B）。', 'D4', 'sciB'),
  'soc': ('C', "The Thirty Years' War ended as the phase began; the plagues of 1679-1680 in Vienna and Prague are named, no toll of a tenth.", '三十年战争于阶段之初结束；写明1679—1680年维也纳与布拉格之疫，未见十分之一之死亡。', 'D6', 'notoll')})
P('P00726-10', '0 + 0 0 0', "Administration: the standing army (1649) and the Hofkammer's finances; the other tests ordinary: one strong test (G8.3).",
  '行政：常备军（1649年）与宫廷财政院；余项一般：仅一项为强（G8.3）。', {
  'econ': ('C', "Recovery after the war; Hörnigk's Österreich über alles (1684) was a programme, not a leading fact (§4.1 C).", '战后复苏；霍尼克之《奥地利高于一切》（1684年）乃一纲领，非领先之事实（§4.1 C）。', 'D2', 'row'),
  'mil': ('A', 'St Gotthard (1664), Vienna held (1683), Buda (1686) and Zenta (1697) won Hungary: with France the strongest arms of Europe.', '圣哥达（1664年）、守维也纳（1683年）、布达与森塔而得匈牙利：与法国同为欧洲最强。', 'D1', 'cmp'),
  'cult': ('B', "Leopold I's court opera and Fischer von Erlach's first works in Vienna: one court's baroque (A test, 3).", '利奥波德一世之宫廷歌剧与菲舍尔·冯·埃拉赫在维也纳之早期作品：一廷之巴洛克（A的检验第3项）。', 'D3', 'court'),
  'soc': ('C', 'The plague of 1679 is named in Vienna; a toll measured in the capital only is a small share of the lands (G9.2 reading 2).', '写明1679年维也纳之疫；仅见于都城之死亡数占诸邦人口甚小（G9.2读法二）。', 'D6', 'cap2')})
P('P01436-08', '0 + 0 0 +', "Administration: the General War Commissariat and the excise (1667); Integration: the estates of Cleves, Mark and Prussia brought under the elector.",
  '行政：军事总署与消费税（1667年）；整合：克莱沃、马克与普鲁士之等级会议皆服于选侯。', {
  'econ': ('C', 'Recovery from losing half its people; the Oder-Spree canal (1669) and Huguenot crafts (1685) were beginnings (§4.1 C).', '失半数人口后之复苏；奥得—施普雷运河（1669年）与胡格诺工艺（1685年）方始（§4.1 C）。', 'D2', 'row'),
  'mil': ('B', 'A standing army near 30,000 and Fehrbellin (1675): first among its neighbours, short of France and the Habsburgs (A test, 2).', '近三万常备军与费尔贝林之战（1675年）：称雄邻近，不及法国与哈布斯堡（A的检验第2项）。', 'D1', 'peer'),
  'cult': ('C', 'The Academy of Arts (1696) came at the end (G4.1); court building and Huguenot settlers in the common forms.', '艺术学院（1696年）在阶段末（G4.1）；宫廷营建与胡格诺移民循通行之式。', 'D3', 'most'),
  'soc': ('C', 'The Edict of Potsdam (1685) is policy, not a livelihood fact of most years (G9.3); no famine or toll of a tenth.', '波茨坦敕令（1685年）属政策，非多数年份之生计事实（G9.3）；未见饥荒或十分之一之死亡。', 'D6', 'liv')})
P('P02055-04', '0 0 0 0 0', "Tests ordinary: Charles Louis rebuilt the electorate after the war; Turenne's devastation (1674) did not break the state.",
  '五项皆属一般：卡尔·路德维希于战后重建选侯国；蒂雷纳之蹂躏（1674年）未使国家破裂。', {
  'econ': ('D', "Turenne's armies burned the Palatinate (1674) before the land had recovered from the war: a breakdown (§4.1 D).", '蒂雷纳之军焚掠普法尔茨（1674年），时战后尚未恢复：崩坏（§4.1 D）。', 'D2', 'fact'),
  'mil': ('D', "Overrun by Turenne's French army (1674) and defended only by the Empire and its allies (§4.2 D: invader named).", '为蒂雷纳之法军蹂躏（1674年），仅赖帝国及其盟友防卫（§4.2 D：写明侵夺者）。', 'D1', 'overrun'),
  'soc': ('C', "Turenne's devastation of 1674 is named; no toll of about a tenth recorded for the phase (G9.2); settlers invited.", '写明1674年蒂雷纳之蹂躏；本阶段未见约十分之一之死亡（G9.2）；招徕移民。', 'D6', 'notoll')})
P('P00804-06', '0 - 0 0 0', 'Administration weak: Sejms broken by the liberum veto and taxes unvoted; Order ordinary; the elections of 1669, 1674 and 1697 by rule.',
  '行政为弱：议会屡因自由否决而散，赋税未决；秩序一般；1669、1674与1697年之选举依制。', {
  'econ': ('C', 'Gdańsk grain exports lower after the Deluge; an ordinary serf-worked agrarian economy (§4.1 C).', '大洪水后格但斯克谷物出口减少；农奴耕作之一般农业经济（§4.1 C）。', 'D2', 'reg'),
  'mil': ('B', "Khotyn (1673) and Sobieski's relief of Vienna (1683), but Podolia lost (1672-1699): first among its neighbours (A test, 2).", '霍京（1673年）与索别斯基解维也纳之围（1683年），然失波多里亚：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', 'Wilanów and the portraits of the szlachta: distinctive forms read within the Commonwealth (§4.3 B).', '维拉努夫宫与施拉赫塔肖像：独特之形式，限于联邦之内（§4.3 B）。', 'D3', 'fact'),
  'soc': SOCK('Serfdom bound most peasants (G9.1); no famine or toll of about a tenth recorded in these years.', '农奴制束缚多数农民（G9.1）；此期未见饥荒或约十分之一之死亡。')})
# ---- East Africa
P('P00602-15', '0 0 0 + 0', 'Succession: Fasilides, Yohannes I and Iyasu I in order; a fixed capital at Gondar is the ordinary court of the era; the rest ordinary.',
  '更替：法西利达斯、约翰尼斯一世与伊雅苏一世依序相继；定都贡德尔属当世一般之朝廷；余项一般。', {
  'econ': ('B', "Gondar's caravans to Sennar and Massawa: the richest trade of the Horn, below the world's leaders (§4.1 B).", '贡德尔至森纳尔与马萨瓦之商队：非洲之角最富之贸易，未及世界领先者（§4.1 B）。', 'D2', 'lead'),
  'mil': ('B', 'Fasilides and Iyasu I campaigned against the Oromo and Agaw and to the south-west: first among its neighbours (A test, 2).', '法西利达斯与伊雅苏一世征奥罗莫人与阿高人，远征西南：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'cult': ('B', "Gondar's castles, churches and painting: one court's forms, read within the empire (A test, 2-3).", '贡德尔之城堡、教堂与绘画：一廷之形式，限于境内（A的检验第2—3项）。', 'D3', 'court'),
  'tech': ('C', 'Lime-mortar castles are buildings, credited under Culture (G3.1); the other crafts received.', '石灰砂浆城堡属建筑，计入文化（G3.1）；余皆传入之工艺。', 'D4', 'g31'),
  'soc': ('C', 'Peasants under gult and rist holders; no famine or toll of about a tenth recorded (G9).', '农民处古尔特与里斯特持有者之下；未见饥荒或约十分之一之死亡（G9）。', 'D6', 'livd')})
P('P00840-01', '0 0 0 0 0', 'Tests ordinary: emirs with a council of kabirs and a qadi; Oromo raids did not break the walled city.',
  '五项皆属一般：埃米尔与卡比尔议事会及卡迪共治；奥罗莫人之袭扰未破此城。', {
  'econ': ('B', "Harar's caravans between the highlands and Zeila: a rich regional trade town (§4.1 B).", '哈勒尔往来高原与泽拉之商队：富庶之区域商城（§4.1 B）。', 'D2', 'fact'),
  'cult': ('B', 'Harari Qurans and a centre of Islamic learning in the Horn, read within its neighbourhood (§4.3 B).', '哈勒尔《古兰经》抄本，非洲之角之伊斯兰学术中心，影响限于邻近（§4.3 B）。', 'D3', 'fact')})
P('P00594-04', '0 0 0 0 0', "Limited evidence; no test can be read (G5): Ndori's armies and cattle clientship are known from oral tradition.",
  '证据有限；五项无从判读（G5）：恩多里之军队与牛只庇护制仅见于口传。', {
  'soc': SOCK('Cattle clientship bound cultivators to herders; bondage before 1800 is not D by itself (G9.1); no famine recorded.', '牛只庇护制使耕者依附牧者；1800年前之依附本身不构成D（G9.1）；未见饥荒。')})
P('P00752-01', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): the reth and village chiefs known from tradition.',
  '证据有限；五项无从判读（G5）：雷斯与村长仅见于传说。', {
  'econ': ('C', 'Sorghum, cattle and raiding: small or poor is not a breakdown (G2, §4.1 D).', '高粱、牛与劫掠：狭小贫瘠不等于崩坏（G2、§4.1 D）。', 'D2', 'size')})
# ---- East Asia
P('P00681-07', '+ + - 0 0', 'Order: no internal war after 1637; Administration: the Daedong tax nationwide (to 1708); Law weak: the purges of 1680, 1689 and 1694.',
  '秩序：1637年后无内战；行政：大同法推及全国；法令为弱：1680、1689、1694年换局。', {
  'econ': ('B', 'The Daedong rice tax and the Sangpyeong tongbo coin (1678) spread markets: a fiscal and monetary change above the ordinary.', '大同米税与常平通宝（1678年）推广市场：高于一般之财政与币制变革。', 'D2', 'fact'),
  'soc': ('D', 'The Gyeongsin (1670-1671) and Eulbyeong (1695-1696) famines killed a quarter to a third of the people; the phase ran on (G9.2).', '庚辛（1670年起）与乙丙（1695年起）大饥荒致四分之一至三分之一人口死亡（G9.2）。', 'D6', 'kor')}, ('korea_famines_1670',))
P('P00831-01', '- + 0 0 0', 'Order weak: the Three Feudatories (1673-1681) and the Zheng held the south; Administration: the Ming ministries kept with dual Manchu-Han posts.',
  '秩序为弱：三藩（1673—1681年）与郑氏据南方；行政：沿用明之部院，满汉复职。', {
  'mil': ('A', 'Took Ming China, crushed the Three Feudatories (1673-1681) and took Taiwan (1683): with the Ottomans and France the strongest arms of its age.', '取明之天下，平三藩（1673—1681年），取台湾（1683年）：与奥斯曼、法国同为当世最强。', 'D1', 'cmp'),
  'soc': ('D', 'The Yangzhou massacre, Sichuan emptied and the coastal evacuation (1661-1683): the conquest killed well over a tenth (G9.2).', '扬州之屠、四川荒芜与迁界（1661—1683年）：征服致逾十分之一人口死亡（G9.2）。', 'D6', 'qingt')})
P('P00816-04', '+ + 0 + +', 'Order: no war or rising after 1651; Administration: magistrates and village registers; Succession: four shoguns by rule; Integration: alternate attendance held.',
  '秩序：1651年后无战乱；行政：奉行与村落户籍；更替：四代将军依制相继；整合：参勤交代维持。', {
  'econ': ('A', "Osaka's rice exchange and merchant houses and Edo of a million: with France and the Dutch a leading economy of its age.", '大阪米市与商家，江户人口百万：与法国、荷兰并为当世领先之经济。', 'D2', 'cmp'),
  'cult': ('B', 'Bashō, Saikaku, Chikamatsu and Moronobu: famous forms read only in a Japan closed to the world (the rung; A test, 2).', '芭蕉、西鹤、近松与菱川师宣：盛名之作，仅行于锁国之日本（阶梯；A的检验第2项）。', 'D7', 'rungE8'),
  'tech': ('B', "Seki Takakazu's mathematics and Miyazaki Yasusada's farming manual (1697): science and agronomy above the ordinary (the rung).", '关孝和之数学与宫崎安贞之《农业全书》（1697年）：科学与农学高于一般（阶梯）。', 'D7', 'rungE8'),
  'soc': ('B', 'The Tamagawa aqueduct (1653) watered Edo and the Musashino villages; temple schools spread literacy (the rung).', '玉川上水（1653年）供江户与武藏野诸村用水；寺子屋推广识字（阶梯）。', 'D7', 'rungE8')}, ('tamagawa_1653',))
P('P00828-04', '0 0 0 0 -', "Integration weak: Tsewang Rabtan broke away (1689); Galdan's personal rule otherwise ordinary.",
  '整合为弱：策妄阿拉布坦自立（1689年）；噶尔丹之个人统治余皆一般。', {
  'mil': ('B', 'Took the Tarim (1680) and overran Khalkha (1688), then lost to the Qing at Ulan Butung (1690) and Jao Modo (1696): first among neighbours.', '取塔里木（1680年），蹂躏喀尔喀（1688年），后败于乌兰布通与昭莫多（1696年）：称雄邻近。', 'D1', 'peer')})
# ---- Eastern Europe
P('P02011-03', '0 + 0 0 0', "Administration: Duke Jacob's domain manufactories and fleet; the other tests ordinary: one strong test; the Swedish capture (1658) ended it.",
  '行政：雅各布公爵之领地工场与船队；余项一般：仅一项为强；瑞典俘之（1658年）而终。', {
  'econ': ('B', "Duke Jacob's fleet, ironworks and colonies on Tobago and the Gambia: a notable commercial venture of a small state (§4.1 B).", '雅各布公爵之船队、铁厂与多巴哥、冈比亚殖民地：小国显著之商业事业（§4.1 B）。', 'D2', 'one'),
  'cult': ('C', "Mitau's court in the common German forms; no work of note (A test, 3).", '米陶宫廷循德意志通行之式；无著名作品（A的检验第3项）。', 'D3', 'row'),
  'tech': ('C', 'Shipyards and powder mills worked by Dutch masters: received crafts (G3.1).', '荷兰工匠经营之船厂与火药坊：传入之工艺（G3.1）。', 'D4', 'adopt')})
P('P02021-01', '0 0 0 0 0', 'Tests ordinary: the council chose the khalklavchi; no strength or failure is recorded.',
  '五项皆属一般：议事会推立哈尔克拉夫奇；未见突出或失败之记载。', {
  'cult': ('B', 'Kumukh a centre of Arabic learning for Dagestan, read within its neighbourhood (§4.3 B).', '库穆赫为达吉斯坦阿拉伯学术中心，影响限于邻近（§4.3 B）。', 'D3', 'fact')})
P('P00718-07', '0 0 0 - 0', 'Succession weak: khans set up and deposed by the Porte in quick turns; the other tests ordinary.',
  '更替为弱：汗由奥斯曼朝廷屡立屡废；余项一般。', {
  'econ': ('C', "The slave trade fed on raids, credited under Military (G3.1); herding and Kaffa's trade otherwise ordinary.", '奴隶贸易源于劫掠，计入军事（G3.1）；畜牧与卡法之贸易余皆一般。', 'D2', 'conq'),
  'mil': ('B', 'Zhovti Vody (1648) with the Cossacks and Chyhyryn (1678) with the Porte: an ally first among its neighbours (A test, 2).', '黄水（1648年）偕哥萨克，奇吉林（1678年）偕奥斯曼：盟军中称雄邻近（A的检验第2项）。', 'D1', 'peer')})
# ---- North Africa
P('P00763-04', '0 + 0 0 0', "Administration: the sultan's trade monopoly at Sennar; the slave army is Military; the other tests ordinary: one strong test.",
  '行政：苏丹于森纳尔之贸易专营；奴隶军属军事；余项一般：仅一项为强。', {
  'econ': ('B', "Sennar's Red Sea and Egyptian trade: first of the Nilotic Sudan, below the leaders (§4.1 B).", '森纳尔之红海与埃及贸易：尼罗苏丹之首，未及领先者（§4.1 B）。', 'D2', 'lead'),
  'mil': ('B', "Took Taqali's tribute and Fazughli: first among its neighbours (A test, 2).", '令塔加利纳贡，取法祖格利：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'cult': ('B', 'Sufi teachers and their schools spread Islam across the Sudan, read within its neighbourhood (§4.3 B).', '苏非导师及其学校传伊斯兰教于苏丹，影响限于邻近（§4.3 B）。', 'D3', 'fact')})
P('P00845-05', '+ + 0 - +', "Order and Integration: all Morocco held by Ismail's qaids and garrisons; Administration: the makhzan; Succession weak: Ibn Muhriz fought Ismail to 1687.",
  '秩序与整合：卡伊德与戍军控制全摩洛哥；行政：马赫赞；更替为弱：伊本·穆赫里兹与之争至1687年。', {
  'econ': ('C', 'Corsair prizes are raids, credited under Military (G3.1); the caravan trade to Timbuktu ordinary (§4.1 C).', '海盗所获属劫掠，计入军事（G3.1）；通廷巴克图之商队一般（§4.1 C）。', 'D2', 'conq'),
  'mil': ('B', 'Unified Morocco and took Mamora (1681), Tangier (1684) and Larache (1689); Ceuta held out: first among its neighbours (A test, 2).', '统一摩洛哥，取马莫拉（1681年）、丹吉尔（1684年）与拉腊什（1689年）；休达未下：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', "Meknes's palaces, walls and granaries: one ruler's building programme (A test, 3).", '梅克内斯之宫殿、城墙与粮仓：一君之营建（A的检验第3项）。', 'D3', 'fact'),
  'tech': ('C', "Firearms were received and the sugar mills older; Meknes's building is Culture (G3.1).", '火器为传入，糖坊乃前代所有；梅克内斯之营建属文化（G3.1）。', 'D4', 'g31'),
  'soc': SOCK("Forced labour on Meknes and the Abid's levies; bondage before 1800 is not D by itself (G9.1); no famine recorded.", '梅克内斯之强迫劳役与黑奴军之征发；1800年前之依附本身不构成D（G9.1）；未见饥荒。')})
# ---- North America
P('P02463-02', '+ 0 0 + +', 'Order: peace among the Five Nations under the Great Law; Succession: clan mothers chose the sachems; Integration: adopted captives held in the League.',
  '秩序：五族依《大法》相安；更替：氏族母亲推选酋长；整合：收养之俘虏纳入联盟。', {
  'econ': ('C', 'Furs traded at Fort Orange and Albany for guns and cloth: one export beside maize farming (S416 D5; §4.1 C).', '于奥兰治堡与奥尔巴尼以毛皮易枪布：玉米农耕之外一项出口（S416 D5；§4.1 C）。', 'D2', 'oneres'),
  'mil': ('B', 'Destroyed the Wendat (1649) and the Erie; French armies burned its towns (1666, 1687, 1696): first among its neighbours.', '灭温达特（1649年）与伊利；法军焚其村镇（1666、1687、1696年）：称雄邻近。', 'D1', 'peer'),
  'soc': ('D', 'Smallpox from 1634 cut the Mohawk from about 7,700 to 2,800 (Snow); the phase ran on: well over a tenth (G9.2).', '1634年起之天花使莫霍克人自约七千七百减至二千八百（斯诺）；阶段延续：远逾十分之一（G9.2）。', 'D6', 'iroq')}, ('mohawk_smallpox',))
# ---- Northern Europe
P('P00409-19', '0 + + + 0', "Administration: the colleges and Christian V's land register (1688); Law: Danske Lov (1683); Succession: hereditary by the King's Law (1665).",
  '行政：诸院与土地册（1688年）；法令：《丹麦法》（1683年）；更替：依《王法》世袭。', {
  'mil': ('C', 'Køge Bay (1677) won at sea, but Scania not regained (1679): held its own (§4.2 C).', '克厄湾海战获胜（1677年），然未复斯堪尼亚（1679年）：守土自保（§4.2 C）。', 'D1', 'held'),
  'soc': ('C', 'The plague of 1711 killed about a third of Copenhagen, a toll measured in the capital near the end (G9.2 reading 2).', '1711年之疫致哥本哈根约三分之一死亡，仅见于都城且在阶段末（G9.2读法二）。', 'D6', 'cap2')})
P('P00432-15', '+ + + + 0', 'Order: no revolt; Administration: the reduction and the allotment system; Law: the Svea Court and the Church Law (1686); Succession by rule (1697).',
  '秩序：无乱；行政：收回王田与分配制；法令：斯维亚法院与教会法（1686年）；更替依制（1697年）。', {
  'econ': ('C', 'Copper and iron exports beside war finance and the famine of 1695-1697: an ordinary economy on balance (§4.1 C).', '铜铁出口之外有战时财政与1695—1697年之饥荒：总体一般（§4.1 C）。', 'D2', 'row'),
  'mil': ('A', "Charles XI's allotment army won Narva (1700) and Kliszów (1702) before Poltava (1709): with France the strongest arms of its age.", '分配制军胜纳尔瓦（1700年）与克利舒夫，后败于波尔塔瓦（1709年）：与法国同为最强。', 'D1', 'cmp'),
  'tech': ('B', "Polhem's mining hoists and machines: engineering above the ordinary; Karlskrona is a naval base, credited under Military (G3.1).", '波尔海姆之矿井提升机与机械：工程高于一般；卡尔斯克鲁纳为海军基地，计入军事（G3.1）。', 'D4', 'g31'),
  'soc': ('D', 'The famine of 1695-1697 killed a third of Finland and a fifth of Estonia, and the plague of 1710-1711 followed (G9.2).', '1695—1697年饥荒致芬兰三分之一、爱沙尼亚五分之一死亡，1710年起又有疫（G9.2）。', 'D6', 'swf')}, ('north_famine_1695',))
# ---- Southern Africa
P('P00705-05', '- 0 0 - 0', 'Order and Succession weak: civil war, and the mambo exiled and restored only by a prazo army.',
  '秩序与更替为弱：内战，曼博被逐，赖普拉佐军方得复位。', {
  'mil': ('D', 'Restored only by a Portuguese prazo army after the civil war (§4.2 D: patron named).', '内战后赖葡萄牙普拉佐军方得复国（§4.2 D：写明庇护者）。', 'D1', 'patron'),
  'cult': ('B', 'Stone-walled royal enclosures and the Mhondoro cults: distinctive forms read within the plateau (§4.3 B).', '石砌王室围垣与姆洪多罗崇拜：独特之形式，限于高原（§4.3 B）。', 'D3', 'g31'),
  'tech': ('C', *STONE, 'D4', 'g31')})
P('P02375-02', '0 0 0 0 0', 'Tests ordinary: a king with a council and tributary chiefs; no strength or failure is recorded.',
  '五项皆属一般：国王与议事会及纳贡酋长共治；未见突出或失败之记载。', {
  'econ': ('B', "The interior's slave market with Portuguese pombeiros: one export, first among its neighbours (S416 D5).", '内陆之奴隶市场，与葡萄牙行商交易：一项出口，称雄邻近（S416 D5）。', 'D2', 'oneres'),
  'mil': ('B', 'Took Bembe (1657) and held the Kwango: first among its neighbours (A test, 2).', '取本贝（1657年），据宽果河：称雄邻近（A的检验第2项）。', 'D1', 'peer')})
P('P00844-04', '0 0 0 0 0', "Tests ordinary: chiefs installed and tribute taken over Butua and Manyika is vassal rule (G8.1).",
  '五项皆属一般：于布图阿与曼伊卡立酋收贡属附庸统治（G8.1）。', {
  'mil': ('B', 'Drove the Portuguese from the plateau (Dambarare, 1693) and took Butua and Manyika: first among its neighbours (A test, 2).', '逐葡萄牙人出高原（丹巴拉雷，1693年），取布图阿与曼伊卡：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'cult': ('B', 'Stone-walled royal enclosures and the Mhondoro cults: distinctive forms read within the plateau (§4.3 B).', '石砌王室围垣与姆洪多罗崇拜：独特之形式，限于高原（§4.3 B）。', 'D3', 'g31'),
  'tech': ('C', *STONE, 'D4', 'g31')})
# ---- South Asia
P('P01384-04', '0 0 0 0 0', 'Tests ordinary: the gyalpo with kalons and district governors; defeat by the Mughals (1639) and the Tibetan war (1679-1684) did not break it.',
  '五项皆属一般：国王与噶伦及地方长官共治；败于莫卧儿（1639年）与藏战未破国。', {
  'econ': ('B', 'Leh the entrepôt of the Kashmir-Yarkand-Lhasa trade and pashmina wool: a rich regional trade centre (§4.1 B).', '列城为克什米尔—叶尔羌—拉萨贸易之货栈，兼产羊绒：富庶之区域商贸中心（§4.1 B）。', 'D2', 'fact'),
  'mil': ('B', 'Took Guge (1630), then beaten by the Mughals in Baltistan (1639): first among its neighbours for most years.', '取古格（1630年），后于巴尔蒂斯坦败于莫卧儿（1639年）：多数年份称雄邻近。', 'D1', 'peer'),
  'cult': ('B', "Leh Palace, Hemis and Hanle under Sengge Namgyal: one court's Buddhist works, read within the Tibetan lands (A test, 2-3).", '僧格朗杰时之列城宫、海米斯寺与汉勒寺：一廷之佛教建筑，限于藏地（A的检验第2—3项）。', 'D3', 'court'),
  'tech': ('C', 'Matchlocks, forts and the militia are Military (G3.1): the ordinary toolkit of its age.', '火绳枪、城堡与民兵属军事（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P01386-05', '0 0 0 0 0', "Tests ordinary: Pratap Malla ruled through pradhans and kajis; the valley's wars with Patan and Bhaktapur did not break the state.",
  '五项皆属一般：普拉塔普·马拉经首相与卡吉统治；谷内与帕坦、巴克塔普尔之战未使国家破裂。', {
  'econ': ('B', 'Silver coins struck for Tibet and the Kuti trade: a rich regional trade centre (§4.1 B).', '为西藏铸银币，经营聂拉木贸易：富庶之区域商贸中心（§4.1 B）。', 'D2', 'fact'),
  'cult': ('B', "Pratap Malla's Hanuman Dhoka, temples and Newar drama: one valley's forms (A test, 2-3).", '普拉塔普·马拉之哈努曼多卡宫、诸寺与尼瓦尔戏剧：一谷之形式（A的检验第2—3项）。', 'D3', 'court'),
  'tech': ('C', *NEWT, 'D4', 'g31'),
  'soc': ('B', 'Guthi trusts kept temples, rest-houses and water spouts through the phase: public works above the ordinary (G9.3).', '古提信托终本阶段维护寺庙、驿舍与水口：公共工程高于一般（G9.3）。', 'D6', 'fact')})
P('P01388-02', '0 0 0 0 0', "Tests ordinary: Siddhi Narasimha's court ruled through pradhans; the valley's wars with Kantipur did not break the state.",
  '五项皆属一般：悉地·那罗辛哈之朝廷经首相统治；谷内与坎蒂普尔之战未使国家破裂。', {
  'econ': ('B', "Silver coins for Tibet and the Lhasa trade of Patan's merchants: a rich regional trade centre (§4.1 B).", '为西藏铸银币，帕坦商人经营拉萨贸易：富庶之区域商贸中心（§4.1 B）。', 'D2', 'fact'),
  'cult': ('B', "Siddhi Narasimha's Krishna Mandir (1637) and the palace square: one city's forms (A test, 2-3).", '悉地·那罗辛哈之黑天庙（1637年）与王宫广场：一城之形式（A的检验第2—3项）。', 'D3', 'court'),
  'tech': ('C', *NEWT, 'D4', 'g31'),
  'soc': ('B', "Guthi trusts kept temples, rest-houses and Patan's water spouts: public works above the ordinary (G9.3).", '古提信托维护寺庙、驿舍与帕坦之水口：公共工程高于一般（G9.3）。', 'D6', 'fact')})
P('P01760-01', '0 0 0 0 0', 'Tests ordinary: a small mountain kingship paying tribute to Kashgar; no strength or failure is recorded.',
  '五项皆属一般：向喀什噶尔纳贡之山地小王国；未见突出或失败之记载。', {
  'econ': ('C', 'Farming and herding in high valleys with the slave and caravan trade: small or poor is not a breakdown (G2).', '高山河谷之农牧与奴隶、商队贸易：狭小贫瘠不等于崩坏（G2）。', 'D2', 'size'),
  'soc': SOCK('Slave raiding and the sale of captives; bondage before 1800 is not D by itself (G9.1); no famine or deaths of a tenth.', '掳奴并贩卖俘虏；1800年前之依附本身不构成D（G9.1）；未见饥荒或十分之一之死亡。')})
P('P00751-07', '- 0 0 - -', "Order weak: regency feuds and rebel nobles; Succession weak: the minor Sikandar's regents fought; Integration weak: the Konkan lost to Shivaji.",
  '秩序为弱：摄政纷争与叛臣；更替为弱：幼主西坎达尔之摄政相争；整合为弱：康坎失于希瓦吉。', {
  'mil': ('D', 'Lost Bidar (1657) and the Konkan, then the capital to Aurangzeb (1686): overrun by the Mughals and Marathas (§4.2 D).', '失比德尔（1657年）与康坎，终失都城于奥朗则布（1686年）：为莫卧儿与马拉塔所侵夺。', 'D1', 'overrun'),
  'cult': ('B', "Ali II's unfinished tomb and the Bijapur painters: one court's works (A test, 3).", '阿里二世未竟之陵与比贾布尔画师：一廷之作（A的检验第3项）。', 'D3', 'court'),
  'tech': ('C', *GUNT, 'D4', 'g31'),
  'soc': ('C', *CNONE, 'D6', 'livd')})
P('P00775-03', '0 + 0 0 0', "Administration: Madanna's Brahmin revenue officers; the other tests ordinary: one strong test; the Mughal siege (1687) ended the phase.",
  '行政：马丹纳之婆罗门税官；余项一般：仅一项为强；莫卧儿之围（1687年）终结本阶段。', {
  'econ': ('B', "Kollur's diamonds and Masulipatnam's chintz still sold under Madanna, below the Dutch and the Mughals (§4.1 B).", '马丹纳时科卢尔钻石与默苏利珀德姆印花布仍畅销，不及荷兰与莫卧儿（§4.1 B）。', 'D2', 'row'),
  'mil': ('D', "Paid tribute to the Mughals and fell to Aurangzeb's siege (1687) (§4.2 D: patron named).", '向莫卧儿纳贡，终陷于奥朗则布之围（1687年）（§4.2 D：写明宗主）。', 'D1', 'patron'),
  'cult': ('B', "Ramadasu's Telugu devotional songs at Bhadrachalam: one poet's work (A test, 3).", '拉玛达苏于帕德拉查拉姆之泰卢固语颂歌：一诗人之作（A的检验第3项）。', 'D3', 'one'),
  'tech': ('C', *GUNT, 'D4', 'g31'),
  'soc': ('C', *CNONE, 'D6', 'livd')})
# ---- Southern Europe
P('P00615-04', '0 0 0 + 0', 'Succession: captains regent chosen each half-year under the statutes of 1600; the other tests ordinary: one strong test.',
  '更替：依1600年法规每半年选执政官；余项一般：仅一项为强。', {
  'mil': ('D', "A militia only; its safety rested on the Papal States' protection (§4.2 D: patron named).", '仅有民兵；安全赖教皇国之庇护（§4.2 D：写明庇护者）。', 'D1', 'patron')})
P('P02217-04', '0 0 0 0 0', 'Tests ordinary: Spanish governors with the Senate under an absent duke; no revolt or broken succession recorded.',
  '五项皆属一般：西班牙总督与元老院治于远方之公爵名下；未见叛乱或继承中断。', {
  'econ': ('D', "The plague of 1630 and the wool trade's collapse broke the economy at the phase's start; war taxes followed (§4.1 D).", '1630年之疫与毛纺业之崩溃于阶段之初使经济崩坏，战税随之（§4.1 D）。', 'D2', 'fact'),
  'soc': ('D', 'The plague of 1630 killed 46 % of Milan and a fifth to a quarter in northern Italy; the phase ran on (G9.2).', '1630年之疫致米兰城百分之四十六、意大利北部五分之一至四分之一人口死亡；阶段延续（G9.2）。', 'D6', 'itp')}, ('italy_plague_1630',))
P('P00528-11', '0 0 0 - 0', 'Succession weak: Afonso VI deposed by his brother Pedro (1667-1668); the other tests ordinary; Brazil held, Asian forts lost.',
  '更替为弱：阿方索六世为其弟佩德罗所废（1667—1668年）；余项一般；保巴西，失亚洲诸堡。', {
  'econ': ('B', 'Brazilian sugar and, from the 1690s, Minas gold through Lisbon: above the ordinary, below the Dutch and England (§4.1 B).', '巴西蔗糖与1690年代起米纳斯黄金经里斯本：高于一般，不及荷兰与英格兰（§4.1 B）。', 'D2', 'row'),
  'mil': ('B', 'Won the Restoration War at Elvas, Ameixial and Montes Claros (1659-1665): first among its neighbours (A test, 2).', '于埃尔瓦什、阿梅西亚尔与蒙特斯克拉罗斯（1659—1665年）赢得复国战争：称雄邻近。', 'D1', 'peer')})
P('P00539-10', '- 0 0 0 -', "Order weak: the Reapers' War (1640-1652); Integration weak: Catalonia under France to 1652 and Roussillon lost (1659).",
  '秩序为弱：收割者战争（1640—1652年）；整合为弱：加泰罗尼亚归法至1652年，失鲁西永。', {
  'mil': ('D', 'Catalonia held by France for a decade and Roussillon ceded (1659): overrun by France (§4.2 D).', '加泰罗尼亚为法国所据十年，割鲁西永（1659年）：为法国所侵夺（§4.2 D）。', 'D1', 'overrun'),
  'soc': ('D', "The plague of 1647-1652 killed over a tenth in Valencia's city and kingdom (Gavaldà), with the Reapers' War; the phase ran on.", '1647—1652年之疫致瓦伦西亚城与王国逾十分之一人口死亡（加瓦尔达），兼收割者战争；阶段延续。', 'D6', 'valp')}, ('spain_plague_1647',))
P('P00646-04', '- 0 0 - 0', 'Order weak: Cossack, Polish and Tatar armies fought across the land; Succession weak: princes made and unmade at the Porte.',
  '秩序为弱：哥萨克、波兰与鞑靼之军转战境内；更替为弱：君主由奥斯曼朝廷立废。', {
  'mil': ('D', "Invaded by Cossacks, Poles and Tatars and ruled by the Porte's appointees (§4.2 D: patron named).", '屡遭哥萨克、波兰与鞑靼入侵，由奥斯曼朝廷委任之君主统治（§4.2 D：写明宗主）。', 'D1', 'patron'),
  'cult': ('B', "Miron Costin's chronicle and Dosoftei's Romanian psalter (1673): distinctive letters read within the land (§4.3 B).", '米隆·科斯廷之编年史与多索夫泰之罗马尼亚语诗篇（1673年）：独特之文字，限于境内（§4.3 B）。', 'D3', 'fact'),
  'soc': ('C', 'War and flight are named; no toll of about a tenth is recorded for the principality (G9.2).', '写明战乱与流离；本公国未见约十分之一死亡之记载（G9.2）。', 'D6', 'notoll')})
# ---- Southeast Asia
P('P00655-11', '0 + 0 - 0', "Administration: provinces under governors from the capital; Succession weak: Narai won the throne by killings (1656); Phetracha's coup (1688) came at the end.",
  '行政：诸省由京派总督治理；更替为弱：那莱以杀戮得位（1656年），帕碧罗阇政变在阶段末。', {
  'econ': ('B', 'Royal trade monopolies with Dutch, French, Persian and Chinese merchants: a rich entrepôt, first of the mainland (A test, 2).', '王室贸易专营，与荷兰、法国、波斯及中国商人交易：富庶之商港，中南半岛之首（A的检验第2项）。', 'D2', 'peer'),
  'mil': ('C', 'Held its frontiers; the Chiang Mai campaign (1661-1662) a raid: held its own (§4.2 C).', '守其边境；清迈之役（1661—1662年）乃一掠而已：守土自保（§4.2 C）。', 'D1', 'held'),
  'cult': ('B', "Narai's court poetry and its Persian and French embassies: one court's works (A test, 2-3).", '那莱之宫廷诗歌与波斯、法国使节往来：一廷之作（A的检验第2—3项）。', 'D3', 'court'),
  'tech': ('C', 'Foreign gunners, cast cannon and brick forts are Military (G3.1): the ordinary toolkit of its age.', '外籍炮手、铸炮与砖堡属军事（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P01635-02', '0 0 0 0 0', "Tests ordinary: one kingdom over the Mahakam basin after Martapura's conquest; no strength or failure is recorded.",
  '五项皆属一般：并马塔普拉后统一马哈坎河流域；未见突出或失败之记载。', {
  'mil': ('C', 'Took the old kingdom of Martapura (1635) at the start; no main rival beaten after it (§4.2 C).', '阶段之初取旧国马塔普拉（1635年）；其后未败主要对手（§4.2 C）。', 'D1', 'most')})
P('P00657-03', '+ 0 + 0 0', "Order: a 57-year reign without civil war (van Wuysthoff, Marini); Law: strict justice, the king's own son executed; the rest ordinary.",
  '秩序：五十七年之治无内战（范·韦斯特霍夫、马里尼）；法令：执法严明，王子亦伏法；余项一般。', {
  'econ': ('C', "Van Wuysthoff's gold, benzoin and lac trade (1641): one traveller's report of an inland trade (§4.1 C).", '范·韦斯特霍夫所记之黄金、安息香与紫胶贸易（1641年）：一旅人所记之内陆贸易（§4.1 C）。', 'D2', 'row'),
  'cult': ('B', "Vientiane's monasteries drew monks from Siam and Cambodia: one court's Buddhist learning (A test, 2-3).", '万象诸寺吸引暹罗与柬埔寨之僧：一廷之佛学（A的检验第2—3项）。', 'D3', 'court')})
P('P00755-06', '0 0 0 + -', 'Succession: four sultanahs in order, chosen with the orangkaya council; Integration weak: the west coast and peninsular states lost to the VOC.',
  '更替：四女苏丹依序继位，与贵族议会共推；整合为弱：西海岸与半岛诸邦失于荷兰东印度公司。', {
  'econ': ('B', 'Pepper of the north Sumatran coast sold to Gujaratis and the English: a rich regional port (§4.1 B).', '苏门答腊北岸胡椒售予古吉拉特人与英人：富庶之区域港口（§4.1 B）。', 'D2', 'fact'),
  'cult': ('B', "Abdurrauf of Singkil's Malay Qur'an commentary: one scholar's work, read across the Malay lands (A test, 3).", '辛基尔之阿卜杜·拉乌夫之马来语《古兰经》注：一学者之作，读于马来诸地（A的检验第3项）。', 'D3', 'one')})
P('P00728-04', '0 0 0 0 0', 'Tests ordinary: the ruma bichara of datus around the sultan; no strength or failure is recorded.',
  '五项皆属一般：苏丹与诸拿督之议事会；未见突出或失败之记载。', {
  'econ': ('B', "Jolo's trade in pearls, tortoiseshell and slaves with Chinese junks: a regional trade centre (§4.1 B).", '霍洛以珍珠、玳瑁与奴隶与中国帆船贸易：区域商贸中心（§4.1 B）。', 'D2', 'fact'),
  'mil': ('B', 'Won the north-east coast of Borneo and fought Maguindanao: first among its neighbours (A test, 2).', '得婆罗洲东北沿海，与马京达瑙相争：称雄邻近（A的检验第2项）。', 'D1', 'peer')})
P('P00800-03', '0 + 0 0 0', "Administration: Ageng's canals, new rice lands and port officials; the civil war with his son (1680-1683) came at the end (G4.1).",
  '行政：阿贡之运河、新垦稻田与港务官；父子内战（1680—1683年）在阶段末（G4.1）。', {
  'econ': ('B', 'Free trade with English, Danes and Chinese and new rice lands from Tanara to Anyer: a rich regional port (A test, 2).', '与英人、丹麦人及华人自由贸易，自塔纳拉至安耶尔新垦稻田：富庶之区域港口（A的检验第2项）。', 'D2', 'peer'),
  'mil': ('C', 'The war against Batavia (1656-1659) ended in a truce: a defence held (§4.2 C).', '与巴达维亚之战（1656—1659年）以停战告终：守土而已（§4.2 C）。', 'D1', 'held'),
  'cult': ('B', "The last flowering of Banten's court and the Great Mosque's learning: one court's works (§4.3 B).", '万丹宫廷与大清真寺学术之最后繁荣：一廷之作（§4.3 B）。', 'D3', 'court'),
  'tech': ('C', 'Irrigation canals as on all Java\'s coasts; muskets and cannon bought from Europe (G3.1): the ordinary toolkit.', '灌溉渠同于爪哇沿海各地；火枪与火炮购自欧洲（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P01618-01', '0 0 0 0 +', 'Integration: Panji Sakti united north Bali; the other tests ordinary: one strong test (G8.3).',
  '整合：潘吉·萨克蒂统一巴厘北部；余项一般：仅一项为强（G8.3）。', {
  'mil': ('B', 'United the north, took Jembrana and raided Blambangan (1697): first among its neighbours (A test, 2).', '统一北部，取任布拉纳，袭布兰巴甘（1697年）：称雄邻近（A的检验第2项）。', 'D1', 'peer')})
P('P01608-05', '0 + 0 0 0', "Administration: Thalun's appointed governors and revenue rolls kept; the other tests ordinary: one strong test (G8.3).",
  '行政：沿用他隆之委任总督与税册；余项一般：仅一项为强（G8.3）。', {
  'econ': ('C', 'Steady trade with Dutch and Indian merchants at Syriam: ordinary exchange (§4.1 C).', '于沙廉与荷兰及印度商人之稳定贸易：一般交换（§4.1 C）。', 'D2', 'row'),
  'cult': ('B', "Buddhist scholarship and chronicles at Ava's court, read within the kingdom (§4.3 B).", '阿瓦宫廷之佛学与编年史，限于境内（§4.3 B）。', 'D3', 'fact')})
P('P01630-05', '0 0 0 0 0', "Tests ordinary: Arung Palakka's overlordship of the peninsula beside the VOC is vassal rule (G8.1).",
  '五项皆属一般：阿隆·巴拉卡偕荷兰东印度公司对半岛之宗主权属附庸统治（G8.1）。', {
  'econ': ('C', 'Tribute and labour from the subject kingdoms are Military (G3.1); rice farming ordinary.', '属国之贡赋与劳役属军事（G3.1）；稻作一般。', 'D2', 'conq'),
  'mil': ('B', 'Arung Palakka broke Gowa with the VOC (1667-1669) and led expeditions to Java and Sumatra: first among its neighbours.', '阿隆·巴拉卡偕荷兰东印度公司破戈瓦（1667—1669年），远征爪哇与苏门答腊：称雄邻近。', 'D1', 'peer')})
P('P00785-08', '0 0 0 0 0', "Tests ordinary: the Laksamana ruled for the sultan at Riau, from Batu Sawar's loss (1673) to Mahmud II's murder (1699).",
  '五项皆属一般：海军都督代治廖内；失巴株沙瓦（1673年）始，马哈茂德二世遇弑（1699年）终。', {
  'econ': ('B', 'Riau grew into a leading entrepôt of the Straits under the Laksamana: a regional trade centre (§4.1 B).', '廖内于海军都督治下成为海峡要港：区域商贸中心（§4.1 B）。', 'D2', 'fact')})
# ---- West Africa
P('P00822-05', '0 0 0 0 0', 'Tests ordinary: an imperial capital at Abankeseso over tributary towns is vassal rule (G8.1).',
  '五项皆属一般：以阿班克塞索为都统辖纳贡诸镇属附庸统治（G8.1）。', {
  'econ': ('B', 'The leading gold producer of the forest and the western routes to the forts: one resource, B at most (S416 D5).', '森林地带首要之产金国，掌通往诸堡之西路：单一资源，至多B（S416 D5）。', 'D2', 'oneres'),
  'mil': ('B', 'Took Sefwi, Wassa and Aowin: first among its neighbours, short of the leaders (A test, 2).', '取塞夫维、瓦萨与阿奥温：称雄邻近，不及领先者（A的检验第2项）。', 'D1', 'peer')})
P('P00806-05', '0 0 0 - 0', 'Succession weak: alaafins deposed or forced to die by the Oyo Mesi; the other tests ordinary.',
  '更替为弱：阿拉芬为奥约梅西所废或被迫自尽；余项一般。', {
  'econ': ('C', 'Tribute is Military (G3.1); the savanna and coast trade through Oyo ordinary (§4.1 C).', '贡赋属军事（G3.1）；经奥约之草原与海岸贸易一般（§4.1 C）。', 'D2', 'conq'),
  'mil': ('B', 'Cavalry raids to the coast (1698) and Allada brought under Oyo: first among its neighbours (A test, 2).', '骑兵袭扰直抵海岸（1698年），令阿拉达臣服：称雄邻近（A的检验第2项）。', 'D1', 'peer')})
P('P00809-02', '0 0 0 - 0', 'Succession weak: anarchy between reigns; the governors of 26 districts otherwise ordinary.',
  '更替为弱：王位交替之际陷于无序；二十六区之长官余皆一般。', {
  'econ': ('B', 'A principal slave market, about a thousand a month (1692-1700): one export trade, B at most (S416 D5).', '主要之奴隶市场，每月约千人（1692—1700年）：单一出口贸易，至多B（S416 D5）。', 'D2', 'oneres')})
P('P00797-02', '0 0 0 0 0', 'Tests ordinary: joint rule after Ansa Sasraku; the tributary coast towns are vassal rule (G8.1).',
  '五项皆属一般：安萨·萨斯拉库之后共治；纳贡之沿海诸镇属附庸统治（G8.1）。', {
  'mil': ('B', 'Took Accra, Ladoku and Agona and seized Christiansborg (1693): first among its neighbours (A test, 2).', '取阿克拉、拉多库与阿戈纳，夺克里斯蒂安堡（1693年）：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'tech': ('C', 'Musketeers replacing archers is Military (G3.1); the muskets were bought: the ordinary toolkit.', '以火枪兵代弓手属军事（G3.1）；火枪为购入：当世通行技术。', 'D4', 'g31')})
# ---- West Asia
P('P01968-03', '- 0 0 - 0', 'Order weak: civil wars among the Gurieli; Succession weak: princes blinded or deposed in coups.',
  '秩序为弱：古里埃利家族内战；更替为弱：君主遭刺目或政变被废。', {
  'mil': ('D', 'Paid tribute to the Ottomans, whose pashas at Akhaltsikhe made and unmade princes (§4.2 D: patron named).', '向奥斯曼纳贡，阿哈尔齐赫之帕夏立废其君（§4.2 D：写明宗主）。', 'D1', 'patron')})
P('P00445-16', '0 0 0 0 0', 'Tests ordinary: Muslim walis of the Mukhrani line ruled through the noble houses under the shah.',
  '五项皆属一般：穆赫拉尼系穆斯林总督经诸贵族家族治理，臣属于沙阿。', {
  'mil': ('D', 'Ruled by walis named by the Safavid shah (§4.2 D: patron named).', '由萨法维沙阿委任之总督统治（§4.2 D：写明宗主）。', 'D1', 'patron'),
  'cult': ('C', "Vakhtang VI's press (1709) and his edition of the chronicles came at the end (G4.1); his code is Governance (G3.1).", '瓦赫坦六世之印刷所（1709年）与编年史校订在阶段末（G4.1）；其法典属治理（G3.1）。', 'D3', 'most')})
P('P00813-04', '0 + 0 0 +', 'Administration: governors over the provinces; Integration: Yemen from Asir to Zafar under one imam; the other tests ordinary.',
  '行政：诸省设总督；整合：自阿西尔至佐法尔之也门统于一伊玛目；余项一般。', {
  'econ': ('B', "Mocha's coffee drew Dutch, English and Indian traders: one export, B at most (S416 D5).", '穆哈之咖啡吸引荷兰、英国与印度商人：单一出口，至多B（S416 D5）。', 'D2', 'oneres'),
  'mil': ('B', 'Conquered Yemen from Asir to Zafar and Hadramawt (1658): first among its neighbours (A test, 2).', '征服自阿西尔至佐法尔之也门及哈德拉毛（1658年）：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'cult': ('B', "Zaydi scholarship and the mosques of Sana'a, read within Yemen (§4.3 B).", '栽德派学术与萨那诸清真寺，限于也门（§4.3 B）。', 'D3', 'fact')})
P('P01969-04', '- 0 0 - 0', 'Order weak: wars with Imereti and Guria; Succession weak: the first Dadiani house ended in coups and short reigns.',
  '秩序为弱：与伊梅列季及古里亚交战；更替为弱：达迪亚尼前系终于政变与短祚。', {
  'mil': ('D', 'Paid tribute to the Ottomans and was invaded by Imereti (§4.2 D: patron named).', '向奥斯曼纳贡，屡遭伊梅列季入侵（§4.2 D：写明宗主）。', 'D1', 'patron')})
P('P00686-05', '- 0 0 - 0', 'Order weak: civil wars and murders in the ruling house; Succession weak: short reigns under the Zaydi imams.',
  '秩序为弱：王室内战与谋杀；更替为弱：栽德派伊玛目治下诸君短祚。', {
  'mil': ('D', 'Ruled by the Zaydi imams from 1659 (§4.2 D: patron named).', '1659年起受栽德派伊玛目统治（§4.2 D：写明宗主）。', 'D1', 'patron'),
  'cult': ('B', "Tarim's scholars and mosques: a centre of learning read in Hadramawt and its diaspora (§4.3 B).", '塔里姆之学者与清真寺：学术中心，影响及于哈德拉毛及其侨民（§4.3 B）。', 'D3', 'fact')})
P('P00730-06', '- 0 0 - 0', "Order weak: the princes' wars over the crown; Succession weak: kings set up and deposed by the princes and the pasha of Akhaltsikhe.",
  '秩序为弱：诸侯争夺王位之战；更替为弱：国王由诸侯与阿哈尔齐赫帕夏立废。', {
  'mil': ('D', 'Paid tribute to the Ottomans, whose pashas installed its kings (§4.2 D: patron named).', '向奥斯曼纳贡，其帕夏扶立国王（§4.2 D：写明宗主）。', 'D1', 'patron')})
P('P00735-06', '0 0 0 0 0', 'Tests ordinary: kings named by the shah ruled through the noble houses; a short phase read on what it shows.',
  '五项皆属一般：沙阿所命之王经诸贵族家族治理；短阶段就其所见判读。', {
  'mil': ('D', 'Its kings named and removed by the Safavid shah (§4.2 D: patron named).', '其王由萨法维沙阿任免（§4.2 D：写明宗主）。', 'D1', 'patron')})
P('P00761-03', '0 0 0 0 0', 'Tests ordinary: government passed to the harem and court eunuchs, but no revolt broke the state before Kandahar (1709).',
  '五项皆属一般：政归后宫与宦官，然坎大哈之变（1709年）前未有叛乱破国。', {
  'econ': ('B', "Isfahan's silk and caravan trade with the VOC and Armenian merchants: above the ordinary, below the Mughals and Europe (§4.1 B).", '伊斯法罕与荷兰东印度公司及亚美尼亚商人之丝绸与商队贸易：高于一般，不及莫卧儿与欧洲（§4.1 B）。', 'D2', 'row'),
  'cult': ('B', "Majlisi's Bihar al-Anwar and the Chahar Bagh school (1704-1714): one court's works (A test, 3).", '马吉利西之《光之海》与四园经学院（1704—1714年）：一廷之作（A的检验第3项）。', 'D3', 'court'),
  'soc': ('C', 'Repression of Sunnis and Zoroastrians is not graded (G9); no famine or toll of about a tenth recorded.', '迫害逊尼派与琐罗亚斯德教徒不计入等级（G9）；未见饥荒或约十分之一之死亡。', 'D6', 'rep')})
P('P00621-09', '- + 0 - 0', 'Order weak: the army revolt that deposed Mehmed IV (1687); Succession weak: three sultans in eight years; Administration: the Köprülü reforms.',
  '秩序为弱：军队叛乱废穆罕默德四世（1687年）；更替为弱：八年三帝；行政：柯普吕律改革。', {
  'econ': ('B', 'A large integrated market strained by war taxes; the life-term tax farms (1695): above the ordinary, below France and the Dutch.', '受战税所累之大型整合市场；终身包税制（1695年）：高于一般，不及法国与荷兰。', 'D2', 'row'),
  'mil': ('C', 'Lost Hungary at Vienna (1683), Mohács (1687) and Zenta (1697), though Belgrade was retaken (1690): held its own at best.', '败于维也纳（1683年）、莫哈奇与森塔（1697年）而失匈牙利，虽复贝尔格莱德：至多守土。', 'D1', 'held'),
  'cult': ('B', "Nabi's poetry and Evliya Çelebi's travels at one court, read within the empire (§4.3 B).", '纳比之诗与艾弗里雅·切莱比之游记，出于一廷，限于境内（§4.3 B）。', 'D3', 'court')})
# ---- Western Europe
P('P00339-15', '+ + + + +', 'Order: no revolt after the Fronde (1653); Administration: intendants; Law: the ordinances of 1667 and 1670; Succession by rule; Integration: provinces held.',
  '秩序：投石党后无乱；行政：监察官；法令：1667、1670年敕令；更替依制；整合：诸省维持。', {
  'econ': ('A', "Colbert's manufactures and companies and the Canal du Midi (1681): with the Dutch and England a leading economy of its age.", '柯尔贝尔之工场与公司及南运河（1681年）：与荷兰、英格兰并为当世领先之经济。', 'D2', 'cmp'),
  'mil': ('A', "Europe's largest army and Vauban's fortresses fought all Europe to a draw (1688-1714): with the Ottomans the strongest of its age.", '欧洲最大之军队与沃邦之要塞与全欧战成平局（1688—1714年）：与奥斯曼同为当世最强。', 'D1', 'cmp'),
  'cult': ('A', "Versailles, Molière and Racine; French became the language of Europe's courts: the leading cultural centre of its age.", '凡尔赛、莫里哀与拉辛；法语成为欧洲宫廷之语言：当世首要之文化中心。', 'D3', 'cmp'),
  'tech': ('A', "The Académie des sciences (1666), the Observatory and the Canal du Midi's engineering: with England at the world frontier.", '科学院（1666年）、巴黎天文台与南运河之工程：与英格兰同处世界前沿。', 'D4', 'cmp'),
  'soc': ('D', 'The famines of 1693-1694 and 1709-1710 killed over two million, about a tenth of the people; the phase ran on (G9.2).', '1693—1694与1709—1710年之饥荒致逾二百万人死亡，约十分之一；阶段延续（G9.2）。', 'D7', 'fr93')}, ('france_famines_1693',))
P('P01429-01', '0 + 0 0 0', 'Administration: the monthly assessment and the excise kept a standing army and navy paid; the other tests ordinary in a four-year phase.',
  '行政：月赋与消费税供养常备陆海军；四年之阶段中余项一般。', {
  'econ': ('B', 'The Navigation Act (1651) against the Dutch carrying trade: a commercial measure above the ordinary (§4.1 B).', '针对荷兰转运贸易之《航海法》（1651年）：高于一般之商业举措（§4.1 B）。', 'D2', 'fact'),
  'mil': ('A', 'Conquered Ireland and Scotland and beat the Dutch at sea (1652-1653): with France and Sweden the strongest arms of its years.', '征服爱尔兰与苏格兰，海上败荷兰（1652—1653年）：与法国、瑞典同为当时最强。', 'D1', 'cmp'),
  'cult': ('B', "Hobbes's Leviathan (1651) and Milton's prose: one book and one writer (A test, 3).", '霍布斯之《利维坦》（1651年）与弥尔顿之散文：一书一作家（A的检验第3项）。', 'D3', 'one')})
P('P01429-02', '+ + 0 0 +', 'Order: the risings of 1655 put down within weeks; Administration: the major-generals and assessments; Integration: England, Scotland and Ireland under one Parliament.',
  '秩序：1655年之起事数周即平；行政：少将区制与赋税；整合：英格兰、苏格兰与爱尔兰同属一议会。', {
  'econ': ('B', 'Colonial trade with Jamaica taken (1655) and the Navigation Act kept: above the ordinary, below the Dutch (§4.1 B).', '殖民贸易，取牙买加（1655年），维持《航海法》：高于一般，不及荷兰（§4.1 B）。', 'D2', 'row'),
  'mil': ('A', "Blake's fleet at Santa Cruz (1657) and the Dunes (1658) with France, Jamaica taken (1655): with France and Sweden the strongest.", '布莱克之圣克鲁斯（1657年）与偕法之沙丘（1658年），取牙买加：与法、瑞同为最强。', 'D1', 'cmp'),
  'cult': ('B', "Milton's Latin defences of the Commonwealth and Harrington's Oceana (1656): letters above the ordinary (§4.3 B).", '弥尔顿为共和国所作之拉丁文辩护与哈林顿之《大洋国》（1656年）：文字高于一般（§4.3 B）。', 'D3', 'fact')})
P('P01429-03', '- 0 0 - 0', "Order weak: rival army juntas and parliaments; Succession weak: Richard Cromwell's fall left no settled government.",
  '秩序为弱：军方集团与议会相争；更替为弱：理查德·克伦威尔下台后政府未定。')
P('P00487-12', '0 + + 0 0', 'Administration: the Treasury and an excise service; Law: the common-law courts and the Habeas Corpus Act (1679); the 1688 flight came at the end.',
  '行政：财政部与消费税署；法令：普通法院与《人身保护法》（1679年）；1688年国王出奔在阶段末。', {
  'econ': ('B', "The Navigation Acts and London's colonial re-export trade: above the ordinary, below the Dutch (§4.1 B).", '《航海法》与伦敦之殖民地转口贸易：高于一般，不及荷兰（§4.1 B）。', 'D2', 'row'),
  'mil': ('B', 'Took New York (1664) but suffered the Medway raid (1667) in drawn Dutch wars: first among its neighbours, short of France.', '取纽约（1664年），然于梅德韦遭袭（1667年），与荷兰之战胜负未分：称雄邻近，不及法国。', 'D1', 'peer'),
  'cult': ('A', 'Paradise Lost (1667), Dryden and Wren, read and copied across Europe after (origin credit): with France and Italy a centre.', '《失乐园》（1667年）、德莱顿与雷恩，其后为全欧所读所仿（本源归属）：与法、意并为中心。', 'D3', 'twocont'),
  'tech': ('B', "Newton's Principia (1687), Boyle and Hooke: science without a lasting advantage in these years is the B row (G3.1).", '牛顿《原理》（1687年）、玻意耳与胡克：此期无持久优势之科学属B档（G3.1）。', 'D4', 'sciB'),
  'soc': ('C', 'The Great Plague (1665) killed about a fifth of London, a capital-only toll, a small share of the kingdom (G9.2 reading 2).', '大瘟疫（1665年）致伦敦约五分之一死亡，仅见于都城，占王国人口甚小（G9.2读法二）。', 'D6', 'cap2')})
P('P00487-13', '+ + + + 0', 'Order: no rising after 1691; Administration: the Bank and the excise; Law: the Bill of Rights and judges\' tenure (1701); Succession by statute.',
  '秩序：1691年后无乱；行政：银行与消费税；法令：《权利法案》与法官终身制（1701年）；更替依法。', {
  'econ': ('A', 'The Bank of England (1694) and a funded national debt: with Amsterdam the leading financial system of its age.', '英格兰银行（1694年）与有担保之国债：与阿姆斯特丹并为当世领先之金融体系。', 'D2', 'cmp'),
  'mil': ('A', "The Grand Alliance's wars and Marlborough's Blenheim (1704): with France the strongest arms of its age.", '大同盟之战与马尔伯勒之布伦海姆大捷（1704年）：与法国同为当世最强。', 'D1', 'cmp'),
  'cult': ('A', "Locke's Two Treatises and Essay (1689-1690), taken up across Europe and America (origin credit): with France a centre.", '洛克《政府论》与《人类理解论》（1689—1690年）为欧美所取（本源归属）：与法国并为中心。', 'D3', 'twocont'),
  'tech': ('A', "Savery's steam pump (1698), first of the engines that drained mines, and Newton's Opticks (1704): at the world frontier.", '萨弗里之蒸汽泵（1698年），矿井排水机之始，及牛顿《光学》（1704年）：处世界前沿。', 'D4', 'cmp'),
  'soc': ('C', 'Parish poor relief under the old poor law; dearth in the 1690s, no famine of a tenth in England (G9.2).', '旧济贫法下之教区济贫；1690年代歉收，英格兰无十分之一死亡之饥荒（G9.2）。', 'D6', 'notoll')})

# ================================================================ THE REST (151 phases), by rule
REST = {}
Q('P00825-03', '0 + 0 0 0', "Administration: Shyaam's titled offices and a council of the subgroups; the other tests ordinary: one strong test (G8.3).",
  '行政：希亚姆所设之衔职与各支议事会；余项一般：仅一项为强（G8.3）。')
Q('P00777-05', '0 0 0 0 0', 'Tests ordinary: tributaries under ngars are vassal rule (G8.1); court officials and guilds as elsewhere.',
  '五项皆属一般：纳贡诸地之恩加尔属附庸统治（G8.1）；朝官与行会同于他处。')
Q('P00679-09', '- 0 0 - -', 'Order weak: civil war at São Salvador; Succession weak: rival kings and murdered claimants; Integration weak: Soyo made the kings.',
  '秩序为弱：圣萨尔瓦多之内战；更替为弱：诸王并立，争位者遇害；整合为弱：国王由索约所立。')
Q('P00758-04', '0 0 0 + 0', 'Succession: positional succession and perpetual kinship gave a known rule; the other tests ordinary: one strong test (G8.3).',
  '更替：位置继承与永久亲属制为既定规则；余项一般：仅一项为强（G8.3）。')
Q('P01802-01', '0 0 0 0 0', "Tests ordinary: Mir Yar Beg and his sons held the valleys; the division among the sons (1708) came late (G4.1).",
  '五项皆属一般：米尔·亚尔·伯克父子据诸河谷；诸子分国（1708年）在后期（G4.1）。')
Q('P00804-05', '- - 0 0 -', "Order weak: Khmelnytsky's rising and the Deluge; Administration weak: the first liberum veto (1652); Integration weak: the Left Bank lost.",
  '秩序为弱：赫梅利尼茨基起义与大洪水；行政为弱：首次自由否决（1652年）；整合为弱：失左岸。')
Q('P00780-09', '0 + 0 0 0', "Administration: the Great Elector's officials over the estates of Königsberg (Kalckstein executed, 1672); the other tests ordinary.",
  '行政：大选侯之官员制服柯尼斯堡等级会议（处决卡尔克施泰因，1672年）；余项一般。')
Q('P00792-05', '0 0 0 0 0', 'Tests ordinary: noble castes and fiefs defined by the king at Antananarivo; no strength or failure is recorded.',
  '五项皆属一般：塔那那利佛国王所定之贵族等级与封地；未见突出或失败之记载。')
Q('P00627-07', '0 + 0 0 0', 'Administration: appointed chiefs over the conquered counties; the other tests ordinary: one strong test (G8.3).',
  '行政：于所征服诸郡委任酋长；余项一般：仅一项为强（G8.3）。')
Q('P00722-03', '0 0 0 0 0', 'Tests ordinary: the rival claimants of 1704 and the Sadacha conquest came at the end (G4.1).',
  '五项皆属一般：1704年之争位与萨达查之征服皆在阶段末（G4.1）。')
Q('P00828-01', '0 0 + 0 0', 'Law: the Mongol-Oirat Code (1640) bound the Oirat and Khalkha princes; the other tests ordinary: one strong test (G8.3).',
  '法令：《蒙古—卫拉特法典》（1640年）约束卫拉特与喀尔喀诸王公；余项一般：仅一项为强（G8.3）。')
Q('P00770-06', '- 0 0 - 0', 'Order weak: the Black and White Mountain khojas fought; Succession weak: khans made and unmade by the factions.',
  '秩序为弱：黑山派与白山派和卓相攻；更替为弱：汗由各派立废。')
Q('P00839-04', '- 0 0 - -', 'Order weak: war across the south-west; Succession weak: Sun Kewang held the emperor captive; Integration weak: the generals split (1657).',
  '秩序为弱：西南全境战乱；更替为弱：孙可望挟持皇帝；整合为弱：诸将分裂（1657年）。')
Q('P00835-05', '0 + 0 0 0', "Administration: the desi Sangye Gyatso governed Tibet; the Great Fifth's death was concealed fifteen years; one strong test (G8.3).",
  '行政：第司桑结嘉措治理西藏；五世达赖之死秘不发丧十五年；仅一项为强（G8.3）。')
Q('P02013-01', '0 + 0 0 0', "Administration: regiments and companies under the hetman's officers; the other tests ordinary in war (G8.3).",
  '行政：盖特曼属下之团与连；战时余项一般（G8.3）。')
Q('P02013-02', '- 0 0 0 0', "Order weak: officer rivalry and civil strife after Khmelnytsky's death (1657); the other tests ordinary.",
  '秩序为弱：赫梅利尼茨基死后（1657年）军官相争，内乱不息；余项一般。')
Q('P02013-03', '- 0 0 - 0', 'Order weak: war between the Right- and Left-Bank hetmans; Succession weak: rival hetmans contested the office.',
  '秩序为弱：右岸与左岸盖特曼交战；更替为弱：盖特曼之位多人相争。')
Q('P02019-03', '- 0 0 0 0', 'Order weak: civil wars among the princely houses; the other tests ordinary.',
  '秩序为弱：诸王公家族内战；余项一般。')
Q('P02011-04', '0 + 0 0 0', "Administration: Jacob's domain manufactories and fleet restored after the Swedish war; one strong test (G8.3).",
  '行政：瑞典战后雅各布重建领地工场与船队；仅一项为强（G8.3）。')
Q('P02252-03', '0 0 0 - 0', 'Succession weak: a usurper and a divided house; the other tests ordinary.',
  '更替为弱：篡位者与分裂之王室；余项一般。')
Q('P02251-02', '+ 0 0 + 0', "Order: Hammuda Bey's columns held the interior; Succession: the beylik passed from father to son (1666); the rest ordinary.",
  '秩序：哈穆达贝伊之征税军控制内地；更替：贝伊之位父子相传（1666年）；余项一般。')
Q('P01416-01', '0 0 0 - 0', 'Succession weak: four aghas, each killed in office; the other tests ordinary.',
  '更替为弱：四任阿迦皆于任上被杀；余项一般。')
Q('P01416-02', '0 0 0 - 0', 'Succession weak: deys elected and murdered by the militia; the other tests ordinary.',
  '更替为弱：德伊由禁卫军推立又遭杀害；余项一般。')
Q('P02251-03', '- 0 0 - 0', 'Order weak: civil war among the Muradid princes; Succession weak: the beylik fought over; Algiers invaded twice.',
  '秩序为弱：穆拉德家族诸王子内战；更替为弱：争夺贝伊之位；阿尔及尔两度入侵。')
Q('P02374-03', '- 0 0 - 0', "Order weak: civil war; Succession weak: the throne usurped after Queen Barbara's death (1666).",
  '秩序为弱：内战；更替为弱：芭芭拉女王死后（1666年）王位被篡。')
Q('P00892-08', '0 0 + 0 0', "Law: Ram Shah's codes of justice and weights, proverbial in the hills; the other tests ordinary: one strong test (G8.3).",
  '法令：拉姆·沙阿之司法与度量法规，于山区传为美谈；余项一般：仅一项为强（G8.3）。')
Q('P00530-05', '0 0 0 - 0', 'Succession weak: disputed successions within the Jadeja brotherhood; the other tests ordinary.',
  '更替为弱：贾德贾宗族内继位相争；余项一般。')
Q('P00756-05', '0 + 0 0 0', "Administration: Shivappa Nayaka's revenue settlement (shist); the other tests ordinary: one strong test (G8.3).",
  '行政：希瓦帕·纳亚卡之田赋厘定；余项一般：仅一项为强（G8.3）。')
Q('P00821-05', '0 + + 0 0', "Administration: penlops and dzongpons under the Desi; Law: the Tsa Yig upheld and Tenzin Rabgye's reforms; the rest ordinary.",
  '行政：第司之下设本洛与宗本；法令：维持《察依》与丹增绕杰之改革；余项一般。')
Q('P00737-07', '0 0 0 0 0', 'Tests ordinary: adigars and disavas over the provinces; the risings of 1664 and 1671 were put down.',
  '五项皆属一般：阿迪加与迪萨瓦治理诸省；1664与1671年之叛乱皆平。')
Q('P00771-08', '0 0 0 - 0', "Succession weak: the throne often fought over among the nobles' factions; the other tests ordinary.",
  '更替为弱：贵族各派屡争王位；余项一般。')
Q('P00786-05', '- 0 0 0 -', 'Order weak: ministerial mutinies; Integration weak: provinces lost to Mysore, the Marathas and the Sethupathis.',
  '秩序为弱：大臣哗变；整合为弱：诸省失于迈索尔、马拉塔与塞图帕蒂。')
Q('P00847-05', '0 + 0 0 0', "Administration: the Ashta Pradhan council, salaried officials and revenue assessment; Sambhaji's contested accession (1680) settled; one strong test.",
  '行政：八大臣议事会、领俸官吏与田赋核定；桑巴吉继位之争（1680年）得解；仅一项为强。')
Q('P00690-06', '0 + 0 0 0', "Administration: Chikka Devaraja's eighteen departments (attavana) and a postal service; the other tests ordinary: one strong test (G8.3).",
  '行政：奇卡·德瓦拉贾之十八部（attavana）与驿传；余项一般：仅一项为强（G8.3）。')
Q('P00702-15', '0 0 0 0 0', 'Tests ordinary: the civil war of 1639-1642 under the regency was short; Victor Amadeus II ruled firmly from 1684.',
  '五项皆属一般：1639—1642年摄政期之内战短暂；维克多·阿马戴乌斯二世自1684年起有效统治。')
Q('P00633-10', '0 0 0 - 0', 'Succession weak: the throne contested among the boyar houses after Matei Basarab; the other tests ordinary.',
  '更替为弱：马泰·巴萨拉布之后诸波雅尔家族争位；余项一般。')
Q('P02213-05', '- 0 0 - -', 'Order weak: Ottoman and Tatar invasions; Succession weak: princes deposed or installed by the Porte; Integration weak: Várad lost (1660).',
  '秩序为弱：奥斯曼与鞑靼入侵；更替为弱：君主由奥斯曼朝廷废立；整合为弱：失瓦拉德（1660年）。')
Q('P00297-13', '+ + + + 0', 'Order: no revolt; Administration and Law: the councils, magistracies and Quarantie; Succession: doges elected by rule; Integration ordinary.',
  '秩序：无乱；行政与法令：诸议会、官署与四十人法院；更替：总督依制选出；整合一般。')
Q('P00327-18', '- 0 0 - 0', 'Order weak: rival princes backed by Siam and the Nguyễn fought for Oudong; Succession weak: kings made by outside patrons.',
  '秩序为弱：暹罗与阮氏扶持之诸王子争夺乌栋；更替为弱：国王由外力扶立。')
Q('P00709-07', '0 0 0 0 0', "Tests ordinary: Narapati's usurpation opened the phase; risings in Chittagong did not break the state.",
  '五项皆属一般：那罗波帝篡位开启本阶段；吉大港之乱未使国家破裂。')
Q('P00810-06', '- 0 - 0 0', "Order weak: Trunajaya's rebellion (1674-1677); Law weak: Amangkurat I's massacres of ulama and nobles; the rest ordinary.",
  '秩序为弱：特鲁纳查亚之乱（1674—1677年）；法令为弱：阿芒古拉特一世屠戮乌理玛与贵族。')
Q('P00747-07', '- 0 0 0 0', "Order weak: the grandees' revolts put down only with the VOC's help; the other tests ordinary.",
  '秩序为弱：权贵之叛赖荷兰东印度公司方平；余项一般。')
Q('P01615-05', '- 0 0 - -', 'Order weak: the regional lords fought the usurper; Succession weak: Anglurah Agung seized the throne; Integration weak: the realm divided.',
  '秩序为弱：各地领主与篡位者交战；更替为弱：安格卢拉·阿贡夺位；整合为弱：国土分裂。')
Q('P00723-07', '0 0 0 0 0', "Tests ordinary: Saifuddin's gifts to the Papuan islands are vassal rule (G8.1); no failure is recorded.",
  '五项皆属一般：赛夫丁赠礼于巴布亚诸岛属附庸统治（G8.1）；未见失败之记载。')
Q('P00665-06', '- 0 0 - -', 'Order weak: the civil war of 1660-1673; Succession weak: two rival sultans; Integration weak: the north-east ceded to Sulu.',
  '秩序为弱：1660—1673年之内战；更替为弱：两苏丹并立；整合为弱：东北部让予苏禄。')
Q('P00781-06', '- 0 0 - 0', 'Order weak: civil war between Agung and Tahlilullah; Succession weak: two courts claimed the throne.',
  '秩序为弱：阿贡与塔利卢拉内战；更替为弱：两朝廷并争王位。')
Q('P00709-08', '- 0 0 - 0', 'Order weak: the palace guards made and unmade kings; Succession weak: many short reigns after 1684.',
  '秩序为弱：宫廷卫队立废国王；更替为弱：1684年后诸王多短祚。')
Q('P00819-07', '- 0 0 - -', 'Order and Integration weak: Jambi split between princes at Upper and Lower Jambi; Succession weak: two claimants.',
  '秩序与整合为弱：占碑分裂，上下占碑各有其主；更替为弱：两人争位。')
Q('P02322-01', '0 0 0 - 0', 'Succession weak: a long vacancy after Akinsewa Ogbolu; the other tests ordinary.',
  '更替为弱：阿金塞瓦·奥博卢之后王位久虚；余项一般。')
Q('P00815-05', '0 + 0 + 0', 'Administration: offices set by Houegbadja; Succession: the royal rule of succession kept from Houegbadja to Akaba; the rest ordinary.',
  '行政：韦格巴贾所设之官职；更替：自韦格巴贾至阿卡巴依王位继承之制；余项一般。')
Q('P02261-02', '- 0 0 - 0', 'Order weak: Arma factions fought over the city; Succession weak: over a hundred pashas, most for months.',
  '秩序为弱：阿尔马各派争城；更替为弱：帕夏逾百，多仅数月。')
Q('P00769-07', '- 0 0 - 0', 'Order weak: civil wars; Succession weak: no rule of succession among the Denianke.',
  '秩序为弱：内战；更替为弱：德尼扬克家族无继承之制。')
Q('P02274-01', '0 0 0 - 0', "Succession weak: contested successions after Jakpa's death; the other tests ordinary.",
  '更替为弱：贾克帕死后继位相争；余项一般。')
Q('P00822-03', '- 0 0 - 0', "Order weak: subject towns rose after Boa Amponsem's death; Succession weak: Ntim Gyakari's contested rule; Feyiase (1701) ended it.",
  '秩序为弱：博阿·安蓬森死后属镇起事；更替为弱：恩廷·贾卡里之位有争；费耶阿塞之战（1701年）终之。')
# -- Other cells read on the rules (grades and lines)
SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z, k='size': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='most': ('C', e, z, 'D10', k)
REST_CELLS = {
 'P00825-03': {'cult': ('C', "Shyaam's founding legend and titled court are tradition; the ndop figures are later works (G4.2).", '希亚姆之立国传说与衔职宫廷属传说；恩多普雕像乃后世之作（G4.2）。', 'D10', 'g42')},
 'P00777-05': {'econ': ECC('Slaves and eunuchs from raids are Military (G3.1); ivory and cloth to Bornu ordinary (§4.1 C).', '掳得之奴隶与宦官属军事（G3.1）；售往博尔努之象牙与布匹一般（§4.1 C）。', 'conq')},
 'P00679-09': {'cult': ('C', 'Churches and letters in the common forms of the time; the capital in civil war (G10).', '教堂与文字循当时通行之式；都城陷于内战（G10）。', 'D10', 'lab')},
 'P00679-10': {'cult': ('C', "Kimpa Vita's Antonian movement (1704-1706) came at the end (G4.1); churches in the common forms before it.", '金帕·维塔之安东尼派运动（1704—1706年）在阶段末（G4.1）；此前教堂循通行之式。', 'D10', 'most')},
 'P00659-11': {'mil': MILC('A standing army (1682) and a contingent at Vienna (1683): one ally among many (§4.2 C).', '常备军（1682年）与维也纳之援军（1683年）：众盟军之一（§4.2 C）。', 'peer')},
 'P00804-05': {'soc': ('D', 'Wars, famine and plague of 1648-1660 cost Poland an estimated third of its people (G9.2).', '1648—1660年之战争、饥荒与瘟疫致波兰估计三分之一人口损失（G9.2）。', 'D10', 'dels')},
 'P00780-09': {'mil': ('C', 'Sovereignty won at Labiau and Wehlau (1656-1657) by treaty is not a military fact (§4.2).', '于拉比奥与韦劳（1656—1657年）以条约得主权，非军事事实（§4.2）。', 'D10', 'buy')},
 'P00722-03': {'econ': ECC('An economy cut off from the trade routes; small or poor is not a breakdown (G2).', '与商路隔绝之经济；狭小贫瘠不等于崩坏（G2）。'),
               'mil': MILC('The Sadacha conquest (1710) came at the end (G4.1); the civil war is Governance (G3.1).', '萨达查之征服（1710年）在阶段末（G4.1）；内战属治理（G3.1）。')},
 'P00808-04': {'mil': MILC("Harar's break (1647) opened the phase; no later defeat recorded (§4.2 C).", '哈勒尔之分离（1647年）开启本阶段；其后未见败绩（§4.2 C）。')},
 'P00770-06': {'mil': MILC('The Dzungar conquest (1678-1680) came at the end (G4.1); the khojas\' wars are Governance (G3.1).', '准噶尔之征服（1678—1680年）在阶段末（G4.1）；和卓之争属治理（G3.1）。')},
 'P00826-01': {'econ': ('B', "The Zheng fleet's trade from Nagasaki to Batavia financed the regime: a rich maritime trade (§4.1 B).", '郑氏船队自长崎至巴达维亚之贸易供养其政权：富庶之海上贸易（§4.1 B）。', 'D9', 'reg')},
 'P00826-02': {'econ': ('B', "Sugar, deer hides and the Japan trade, and military farms that opened land on Taiwan: a rich regional trade (§4.1 B).", '蔗糖、鹿皮与对日贸易，屯田开垦台湾土地：富庶之区域贸易（§4.1 B）。', 'D9', 'reg')},
 'P02011-04': {'tech': ('C', 'Shipyards and ironworks worked by Dutch masters: received crafts (G3.1).', '荷兰工匠经营之船厂与铁厂：传入之工艺（G3.1）。', 'D10', 'adopt')},
 'P02249-02': {'econ': ECC('Corsairing is raiding, credited under Military (G3.1): no other trade of note (§4.1 C).', '海盗劫掠属军事（G3.1）：别无显著之贸易（§4.1 C）。', 'conq')},
 'P01416-01': {'econ': ECC('Corsair prizes and ransoms are raids, credited under Military (G3.1); the town trade ordinary.', '海盗所获与赎金属劫掠，计入军事（G3.1）；城市贸易一般。', 'conq')},
 'P01416-02': {'econ': ECC('Corsairing and the tribute of European states are Military (G3.1); the town trade ordinary.', '海盗劫掠与欧洲诸国之贡金属军事（G3.1）；城市贸易一般。', 'conq')},
 'P02251-03': {'soc': SOCC('Civil war and plague are named; no toll of about a tenth is recorded for the regency (G9.2).', '写明内战与瘟疫；本摄政国未见约十分之一死亡之记载（G9.2）。', 'notoll')},
 'P02416-01': {'econ': ECC('Farming in a forest refuge: small or poor is not a breakdown (G2).', '森林避难地之农耕：狭小贫瘠不等于崩坏（G2）。')},
 'P00690-06': {'econ': ECC("The revenue reform and the postal service are Governance (G3.1); farming and trade ordinary.", '田赋改革与驿传属治理（G3.1）；农耕与贸易一般。', 'g31')},
 'P00847-05': {'tech': ('C', 'Sea forts, the navy and the hill forts are Military (G3.1): the ordinary toolkit of its age.', '海堡、海军与山堡属军事（G3.1）：当世通行技术。', 'D10', 'g31')},
 'P00847-06': {'econ': ('D', 'Two decades of war devastated its lands and revenue came from raids: a breakdown (§4.1 D).', '二十年战争蹂躏其地，岁入出于劫掠：崩坏（§4.1 D）。', 'D9', 'reg'),
               'soc': ('D', 'The famine of 1702-1704 killed some two million in the war-torn south; the phase ran on (G9.2).', '1702—1704年之饥荒致战乱之南方约二百万人死亡；阶段延续（G9.2）。', 'D10', 'decf')},
 'P00725-02': {'soc': ('D', 'The plague of 1630 took a fifth to a quarter in northern Italy, Modena included; the phase ran on to 1702.', '1630年之疫致意大利北部（含摩德纳）五分之一至四分之一人口死亡；阶段延续至1702年。', 'D10', 'itp')},
 'P00702-15': {'mil': MILC('The defence of Turin (1706) came at the end (G4.1); French tutelage before it.', '都灵保卫战（1706年）在阶段末（G4.1）；此前受法国监护。'),
               'soc': ('D', 'The plague of 1630 took a fifth to a quarter in northern Italy and Piedmont, and the phase ran on (G9.2).', '1630年之疫致意大利北部与皮埃蒙特五分之一至四分之一人口死亡，阶段延续（G9.2）。', 'D10', 'itp')},
 'P02213-05': {'soc': ('D', 'The Ottoman and Tatar invasions of 1658 and 1661 burned whole districts and carried off captives by thousands.', '1658与1661年奥斯曼与鞑靼入侵焚毁整区，掳人以千计。', 'D10', 'tr58')},
 'P00660-05': {'soc': ('D', 'The earthquake of 1667 killed 3,000-5,000, about a tenth of the Republic, and half the nobility (G9.2).', '1667年地震致三千至五千人死亡，约共和国十分之一，贵族半数罹难（G9.2）。', 'D10', 'rag')},
 'P01644-01': {'tech': ('C', 'Western-style forts and cast cannon are Military (G3.1): the ordinary toolkit of its age.', '西式城堡与铸炮属军事（G3.1）：当世通行技术。', 'D10', 'g31')},
 'P01615-04': {'mil': MILC('The civil war and the lords\' secession are Governance (G3.1); no outside power overran it.', '内战与领主分离属治理（G3.1）；未遭外敌侵夺。', 'civ')},
 'P01629-05': {'tech': ('C', 'Firearms, cannon and brick forts are Military (G3.1), adopted from others: the ordinary toolkit.', '火器、火炮与砖堡属军事（G3.1），取自他处：当世通行技术。', 'D10', 'g31')},
 'P00709-08': {'mil': MILC("Chittagong lost to the Mughals (1666) at the start; the guards' coups are Governance (G3.1).", '阶段之初失吉大港于莫卧儿（1666年）；卫队政变属治理（G3.1）。', 'civ')},
 'P02094-01': {'econ': ECC('The ruin of war and plague came before the phase (G4.2); a restored duchy until the French return (1670).', '战争与瘟疫之破坏在本阶段之前（G4.2）；法军重来（1670年）前公国得复。', 'g42'),
               'soc': SOCC('The loss of nearly half its people came in the war before the phase (G4.2); no later toll recorded.', '人口近半之损失在本阶段之前之战争（G4.2）；此后未见死亡记载。', 'g42')},
 'P00341-18': {'soc': ('D', 'The famine of the 1690s killed 5-15 % of the people, and the phase ran on to 1707 (G9.2).', '1690年代之饥荒致百分之五至十五人口死亡，阶段延续至1707年（G9.2）。', 'D10', 'scf')},
}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
for _sid, _s in (('P00804-05', ('north_famine_1695',)), ('P00847-06', ('north_famine_1695',)), ('P00341-18', ('north_famine_1695',)),
                 ('P00725-02', ('italy_plague_1630',)), ('P00702-15', ('italy_plague_1630',)), ('P02213-05', ('transylvania_1658',)),
                 ('P00660-05', ('dubrovnik_1667',))):
    t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], t[3], _s)

# ---------------------------------------------------------------- S422 additions (M1e-6, era E08, rubric 4.3)
SES = 'S422'
PART = 'M1e-6'
RUBRIC = '4.5'
TODAY = '2026-12-04'
ERA = 'E08'
PROBE = False
RS.update({
 'prup': ('the plague of 1709-1711 killed 165,000-245,000 in East Prussia, over a third of the province and about a tenth of the kingdom, and the phase ran on: D by G9.2 reading 1 (S416 D4).',
          '1709—1711年之疫致东普鲁士十六万五千至二十四万五千人死亡，逾该省三分之一、约王国十分之一，阶段延续其后：依G9.2读法一为D（S416 D4）。'),
 'hunp': ('the plague of 1708-1711 killed more than half a million in Hungary, well over a tenth of the people, and the phase ran on: D by G9.2 reading 1 (S416 D4).',
          '1708—1711年之疫致匈牙利逾五十万人死亡，远逾十分之一，阶段延续其后：依G9.2读法一为D（S416 D4）。'),
 'rusG': ("the rung's Governance read on the five tests: Administration and Integration strong, the risings of 1704-1711 put down (Order ordinary), +2 gives B by G8.3; the ladder's A is listed for the M1e close (S393 D8; D7 a).",
          '阶梯之一级之治理依五项检验判读：行政与整合为强，1704—1711年诸起事皆平（秩序一般），合计+2，依G8.3为B；阶梯之A列入M1e收尾。'),
 'gnwp': ('the plague of 1709-1711 took up to three-quarters in the new Baltic provinces but a small share of the empire: C with the plague named (G9.2; S416 D4).',
          '1709—1711年之疫致新得之波罗的海诸省至多四分之三人口死亡，然占帝国人口甚小：C，写明疫病（G9.2；S416 D4）。'),
 'twoeco2': ('A test met with a second leading fact beside the export (S416 D5): the line names the comparison (G7).',
             'A的检验通过：出口之外另有一项领先之事实（S416 D5）；理由写明比较对象（G7）。'),
})
SOURCES = [
 ('prussia_plague_1709', 'enwiki "Great Northern War plague outbreak"; Z. Szultka, "Dynamika rozwoju zaludnienia Prus Ksiazecych (Wschodnich) w XVIII wieku", Komunikaty Mazursko-Warminskie 2004/2 (after Dieterici) (read through search extracts, S422)',
  'https://en.wikipedia.org/wiki/Great_Northern_War_plague_outbreak',
  'East Prussia had about 600,000-610,000 people before the plague of 1709-1711 and lost 165,000 (Dieterici) to more than 200,000 or up to 245,000 (enwiki), over a third; Konigsberg lost more than 9,500, about a quarter; the toll along the coast from Prussia to Estonia reached two-thirds or three-quarters in wide areas. Source for S422 D6 (Prussia 1701-1740, Social welfare C->D) and Russia 1682-1725 (the Baltic provinces, C).'),
 ('hungary_plague_1709', 'Orvostorteneti Kozlemenyek, Supplementum 1997 (chronology of epidemics in Hungary: 1708-1711 country-wide plague, more than half a million dead) and 2000 (losses of 1708-1715 five times those of the war of independence) (Hungaricana; read through search extracts, S422)',
  'https://library.hungaricana.hu/en/view/ORSZ_ORVO_OK_Suppl_1997_021/?pg=209',
  'The country-wide plague of 1708-1711 killed more than half a million in Hungary; the epidemics of 1708-1715 killed five times as many as Rakoczi\'s war of 1703-1711; a later country-wide plague (1738-1742) followed. Source for S422 D10 (Hungary 1687-1790, Social welfare C->D; the Confederated Estates 1705-1711, D kept).'),
 ('qing_granaries', 'P.-E. Will and R. Bin Wong, Nourish the People: The State Civilian Granary System in China, 1650-1850 (Michigan, 1991; OAPEN 2020); Britannica, "ever-normal granaries"; M. Hao and K. Liu, EHS blog (2020) (read through search extracts, S422)',
  'https://library.oapen.org/handle/20.500.12657/41560',
  'Under the Qing every county kept ever-normal granaries to stabilise prices and offset crop failures; famine relief, rare under Kangxi, became regular under Yongzheng and early Qianlong. Source for S422 D7 (Qing 1683-1735, Social welfare B, the rung).'),
 ('russia_peter', 'Britannica, "Russian Empire: the reign of Peter the Great"; enwiki "Revision list", "Bulavin Rebellion" and "Bashkir rebellion of 1704-1711" (read through search extracts, S422)',
  'https://www.britannica.com/place/Russian-Empire/The-reign-of-Peter-the-Great',
  'The colleges were set up in 1718-1722; the census decreed in November 1718 counted 5.5 million men liable to the poll tax, which turned the deficit into a surplus by 1724; the Baltic fleet grew to 44 ships of the line by 1724; the Bulavin (1707-1708) and Bashkir (1704-1711) risings were put down. Source for S422 D7 (Russia 1682-1725, the rung; Governance B against the ladder\'s A).'),
 ('newcomen_1733', 'enwiki "Thomas Newcomen" and "Newcomen atmospheric engine"; EBSCO Research Starters, "Steam engine is developed" (read through search extracts, S422)',
  'https://en.wikipedia.org/wiki/Thomas_Newcomen',
  'The first successful Newcomen engine worked near Dudley in 1712; by 1733 about 125 had been installed in the main mining districts of Britain and on the Continent (France, Belgium, Spain, Hungary, Sweden). Source for S422 D7 (Great Britain 1707-1763, Technology A, the rung).'),
 ('bengal_textiles', 'Om Prakash, The Dutch East India Company and the Economy of Bengal, 1630-1720 (Princeton, 1985), table 6.1 as cited in S. Houghteling, JHNA 15:1 (2023); Om Prakash, GEHN papers (LSE) (read through search extracts, S422)',
  'https://jhna.org/articles/filaments-of-textile-trade-subtle-and-broad-trends-in-exports-from-south-asia-maritime-southeast-asia/',
  'Bengal supplied the largest share of the textiles and raw silk the Dutch and English companies carried from Asia to Europe; in Prakash\'s table the VOC bought 5.47 million Bengal pieces (16.4 million guilders) against 3.12 million from Coromandel and 1.31 million from Gujarat. Source for S422 D2 (the Bengal Subah 1717-1740, Economy A kept).'),
]
RUNGS = {'P00831-08', 'P00600-06', 'P00859-01', 'P01380-07'}
ANCHORS = set()                        # no anchor has its mid-year in 1700-1739
RUNGTXT = ('first set, all six dimensions read against the E08 rungs (Qing 1683-1735, France under Louis XIV, Britain 1707-1763, '
           'the Dutch 1648-1713, Russia under Peter I, Edo 1651-1716, Prussia 1740-1772, the Ottomans 1703-1789, the Marathas 1749-1761, '
           'Portugal 1706-1777, Dahomey, Ahom 1682-1769) and the late E07 rungs (the Mughals 1556-1707, the Ottomans 1451-1683).')
RUNGTXT_ZH = '第一组，六项维度均对照E08阶梯及E07晚期阶梯判读。'
LONGSET = {'P02057-03', 'P02058-01', 'P01750-03', 'P00606-02', 'P01422-02', 'P00841-01', 'P02260-02', 'P01067-12'}
LONGNOTE = {'P01652-01': ('Long phase: no datable turning point between the first Takumasiva king and the Tongan raid of 1835; the chiefly families chose the Lavelua in turn. ',
                          '长阶段：自首位塔库马西瓦王至1835年汤加人来袭，无可定年之转折；拉韦卢阿由诸酋长家族轮流推立。')}
GOVNOTE = {'P00600-06': RS['rusG']}
RULES.update({
 ('tech', 'Firearms bought on the coast beside the standard Sahelian crafts.'):
     ('Firearms bought on the coast beside the savanna crafts' + TK2[0], '沿海购入之火器与草原工艺' + TK2[1]),
 ('cult', 'Limited evidence; Polynesian customs shared with Tonga.'): NOEV,
})
OVR = lambda e, z: ('D', e, z, 'D1', 'overrun')
PAT = lambda e, z: ('D', e, z, 'D1', 'patron')

# ================================================================ FIRST SET (57 phases; no anchor in the scope)
FIRST = {}
# ---- Caribbean
P('P02428-01', '0 0 0 0 0', "Tests ordinary: Cudjoe's captains held the Cockpit towns; the treaty of 1739 kept his command.",
  '五项皆属一般：卡乔之头领据守驾驶舱地诸镇；1739年条约保其统领。', {
  'mil': ('B', 'Fought the colony to a standstill in the First Maroon War and won the treaty of 1739: first among its neighbours.', '第一次逃奴战争中与殖民地相持，赢得1739年条约：称雄邻近。', 'D1', 'peer'),
  'tech': ('C', 'Captured muskets, the abeng horn and hill farming: the ordinary toolkit of its age (§4.4 D needs more).', '缴获之火枪、阿本号角与山地农耕：当世通行技术（§4.4之D须更甚）。', 'D4', 'def')})
# ---- Central Africa
P('P00679-11', '0 0 0 0 -', 'Integration weak: Soyo and the outer provinces only nominal; succession rotated between the Kinlaza and Kimpanzu by agreement.',
  '整合为弱：索约与外省仅属名义；王位依约于金拉扎与金潘祖两系间轮替。', {
  'cult': ('B', "São Salvador restored and the Christian crucifixes and saints' figures of Kongo's workshops: one kingdom's art (A test, 3).", '圣萨尔瓦多重建，刚果作坊之基督受难像与圣像：一国之艺术（A的检验第3项）。', 'D3', 'fact')})
P('P00825-04', '0 + 0 0 0', "Administration: the nyim's titled officials and councils; the other tests ordinary: one strong test (G8.3).",
  '行政：尼姆之衔职官员与议事会；余项一般：仅一项为强（G8.3）。', {
  'cult': ('B', 'The ndop royal figures and raffia velvet: one court\'s art, read within the Kasai (A test, 3).', '恩多普王像与酒椰绒布：一廷之艺术，限于开赛河一带（A的检验第3项）。', 'D3', 'court'),
  'tech': ('C', 'Carving and raffia weaving are art, credited under Culture (G3.1); smithing as elsewhere.', '雕刻与酒椰织造属艺术，计入文化（G3.1）；锻冶同于他处。', 'D4', 'g31')})
# ---- Central Europe
P('P00659-12', '0 0 0 0 0', 'Tests ordinary: the general excise (1703) and Brühl\'s debts; electors succeeded by rule; occupations are Military.',
  '五项皆属一般：一般消费税（1703年）与布吕尔之债务；选侯依制继位；遭占领属军事。', {
  'econ': ('B', "Meissen's porcelain manufactory (1710) and the Leipzig fairs: above the ordinary economy of its age (§4.1 B).", '迈森瓷厂（1710年）与莱比锡博览会：高于当世一般经济（§4.1 B）。', 'D2', 'fact'),
  'mil': OVR('Overrun by Sweden (1706-1707) and Prussia (1745, 1756): repeatedly occupied by outside powers (§4.2 D).', '为瑞典（1706—1707年）与普鲁士（1745、1756年）所占：屡遭外敌占领（§4.2 D）。'),
  'cult': ('B', "Dresden's Zwinger and court music and Bach at Leipzig: one court and one composer (A test, 3).", '德累斯顿之茨温格宫与宫廷音乐，及巴赫在莱比锡：一廷一作曲家（A的检验第3项）。', 'D3', 'court'),
  'tech': ('B', "Böttger's hard-paste porcelain (1708), the first made in Europe: an invention of more than local importance (§4.4 B).", '伯特格尔之硬质瓷（1708年），欧洲首制：影响超出本地之发明（§4.4 B）。', 'D4', 'fact'),
  'soc': ('C', 'The Prussian occupation of 1756-1763 came at the end (G4.1); no famine or toll of a tenth before it.', '1756—1763年普鲁士之占领在阶段末（G4.1）；此前未见饥荒或十分之一之死亡。', 'D6', 'cend')})
P('P00726-11', '0 0 0 + 0', 'Succession: the Pragmatic Sanction (1713) accepted by the estates; the other tests ordinary: one strong test (G8.3).',
  '更替：国事诏书（1713年）获诸等级接受；余项一般：仅一项为强（G8.3）。', {
  'econ': ('B', 'The Ostend Company (1722) and Trieste\'s free port (1719): commercial measures above the ordinary (§4.1 B).', '奥斯坦德公司（1722年）与的里雅斯特自由港（1719年）：高于一般之商业举措（§4.1 B）。', 'D2', 'fact'),
  'mil': ('A', 'Eugene won Blenheim, Turin (1706), Peterwardein and Belgrade (1717): with France and Britain the strongest arms of Europe.', '欧根胜于布伦海姆、都灵（1706年）、彼得罗瓦拉丁与贝尔格莱德（1717年）：与法、英同为欧洲最强。', 'D1', 'cmp'),
  'cult': ('B', "The Karlskirche and Belvedere, Fux and Metastasio at Vienna: one court's baroque, below Paris and London (A test, 3).", '卡尔教堂与美景宫，富克斯与梅塔斯塔西奥在维也纳：一廷之巴洛克，不及巴黎与伦敦（A的检验第3项）。', 'D3', 'court'),
  'soc': ('C', 'The plague of 1713 struck Vienna and Lower Austria; no toll of a tenth recorded for the lands (G9.2).', '1713年之疫袭维也纳与下奥地利；诸领地未见十分之一死亡之记载（G9.2）。', 'D6', 'notoll')})
P('P00780-04', '+ + 0 + +', 'Order: no revolt; Administration: the General Directory (1723) and cantons; Succession by rule (1713); Integration: Cleves to Memel under one administration.',
  '秩序：无乱；行政：总执行局（1723年）与征兵区；更替依制；整合：克莱沃至梅梅尔同一行政。', {
  'econ': ('B', "Frederick William I's domains and excise paid for the army without debt and left a war chest: a fiscal system above the ordinary.", '腓特烈·威廉一世之王室领地与消费税供养军队而无债，并留战备金：高于一般之财政。', 'D2', 'fact'),
  'mil': ('B', 'The fourth army of Europe (about 80,000 by 1740) fought only at Stralsund (1715): numbers without the leaders\' record.', '欧洲第四大军队（1740年约八万）仅战于施特拉尔松（1715年）：有其众而无领先者之战绩。', 'D1', 'row'),
  'cult': ('B', "Leibniz's Academy of Sciences at Berlin (1700): one academy, a regional centre of learning (§4.3 B).", '莱布尼茨之柏林科学院（1700年）：一院而已，区域学术中心（§4.3 B）。', 'D3', 'one'),
  'soc': ('D', 'The plague of 1709-1711 killed 165,000-245,000 in East Prussia, about a tenth of the kingdom; the phase ran on (G9.2).', '1709—1711年之疫致东普鲁士逾十六万人死亡，约王国十分之一；阶段延续（G9.2）。', 'D6', 'prup')}, ('prussia_plague_1709',))
P('P02052-04', '0 0 0 0 0', "Tests ordinary: electors chosen by the chapter; the Schönborn chancery and the French occupation of 1688-1689 named.",
  '五项皆属一般：选侯由教士团推选；舍恩博恩之秘书厅与1688—1689年法军占领。', {
  'mil': PAT('Occupied by France (1688-1689) and kept by the Empire\'s armies and allies (§4.2 D: patron named).', '为法国所占（1688—1689年），赖帝国军队与盟友保全（§4.2 D：写明庇护者）。'),
  'cult': ('B', 'The Schönborn palaces and churches and an Enlightenment university at Mainz: one court\'s works (A test, 3).', '舍恩博恩之宫殿与教堂及美因茨之启蒙大学：一廷之作（A的检验第3项）。', 'D3', 'court')})
# ---- East Africa
P('P00594-05', '0 + 0 0 0', 'Administration: the court governed through the social armies (ingabo) and their chiefs; the other tests ordinary: one strong test (G8.3).',
  '行政：宫廷经由社会军团（ingabo）及其首领治理；余项一般：仅一项为强（G8.3）。', {
  'soc': SOCK('Clientship bound cultivators to herders: bondage before 1800 counts against B, not as D (G9.1); no famine recorded.', '依附关系使农民从属于牧者：1800年前之人身依附减分而不成D（G9.1）；未见饥荒。')})
P('P02355-02', '0 0 0 0 0', 'Tests ordinary: sultans with the council of the patrician lineages; the wars with Lamu did not break the state.',
  '五项皆属一般：苏丹与贵族世系议事会共治；与拉穆之战未使国家破裂。', {
  'econ': ('B', 'The archipelago\'s ivory and cloth trade, silk weaving and goldsmiths at Pate: a rich regional trade centre (§4.1 B).', '群岛之象牙与布匹贸易，帕泰之丝织与金匠：富庶之区域贸易中心（§4.1 B）。', 'D2', 'fact'),
  'mil': ('C', 'Held Lamu and the islands against its neighbours: the C row, no main rival beaten (§4.2 C).', '对邻敌守住拉穆与诸岛：C档，未败主要对手（§4.2 C）。', 'D1', 'held'),
  'cult': ('B', 'The Utendi wa Tambuka (1728) and Kiamu verse, read along the East African coast: one town\'s poetry (A test, 3).', '《坦布卡之诗》（1728年）与基阿穆诗歌，传诵于斯瓦希里沿岸：一城之诗（A的检验第3项）。', 'D3', 'one'),
  'tech': ('C', 'Carved plaster and furniture are art, credited under Culture (G3.1); coral building and dhows in common use.', '雕饰灰泥与家具属艺术，计入文化（G3.1）；珊瑚石建筑与独桅帆船通行。', 'D4', 'g31')})
P('P02358-01', '0 0 0 0 0', 'Tests ordinary: sultans at Domoni with the patrician lineages; no revolt or broken succession recorded.',
  '五项皆属一般：多莫尼之苏丹与贵族世系共治；未见叛乱或继承破裂。', {
  'tech': ('C', 'Coral-stone mosques are building, credited under Culture (G3.1); dhows in common use.', '珊瑚石清真寺属建筑，计入文化（G3.1）；独桅帆船通行。', 'D4', 'g31')})
# ---- East Asia
P('P00828-02', '+ 0 0 0 0', 'Order: no revolt under Tsewang Rabtan and Galdan Tseren; the other tests ordinary: one strong test (G8.3).',
  '秩序：策妄阿拉布坦与噶尔丹策零治下无乱；余项一般：仅一项为强（G8.3）。', {
  'econ': ('C', 'Herding with Tarim farming colonies and copper coins: tribute from the oases is Military (G3.1); an ordinary economy.', '畜牧兼塔里木屯田与铜钱：绿洲之贡赋属军事（G3.1）；一般经济。', 'D2', 'conq'),
  'mil': ('B', 'Crushed the Kazakhs (1723), took Lhasa (1717) and beat the Qing at Hoton Nor (1731), then lost at Erdene Zuu: first among its neighbours.', '破哈萨克（1723年），取拉萨（1717年），和通淖尔败清（1731年），后败于光显寺：称雄邻近。', 'D1', 'peer'),
  'tech': ('C', "Cannon cast with the Swedish prisoner Renat's help: a craft received from elsewhere (G3.1).", '借瑞典俘虏雷纳特之助铸炮：自外传入之工艺（G3.1）。', 'D4', 'adopt')})
P('P00831-08', '+ + + 0 +', 'Order: no revolt of note after 1681; Administration: the Grand Council and palace memorials; Law: the Qing code; Integration: Taiwan, Khalkha, Tibet held.',
  '秩序：1681年后无大乱；行政：军机处与奏折；法令：大清律；整合：台湾、喀尔喀、西藏皆维持。', {
  'econ': ('A', "The tax reforms of 1712 and 1723-1729 and the Yangzi markets that drew the world's silver: with Britain and Bengal a leading economy.", '1712年与1723—1729年之赋役改革，长江诸市吸纳世界白银：与英国、孟加拉并为领先之经济。', 'D7', 'cmp'),
  'mil': ('A', 'Beat Galdan (1696), held Albazin, took Khalkha (1691), Tibet (1720) and Qinghai (1724): with the Ottomans and France the strongest.', '败噶尔丹（1696年），守雅克萨，得喀尔喀、西藏与青海（1724年）：与奥斯曼、法国同为最强。', 'D7', 'cmp'),
  'cult': ('A', 'The Kangxi Dictionary (1716) and the Gujin tushu jicheng (1726), a taste copied from Korea to Europe: with France a world centre.', '《康熙字典》（1716年）与《古今图书集成》，其风尚自朝鲜至欧洲皆仿：与法国并为世界中心。', 'D7', 'rungE8'),
  'tech': ('B', "Jingdezhen porcelain and enamels and the Jesuit-surveyed atlas (1718): manufacture above the ordinary, behind Europe's new science.", '景德镇瓷器与珐琅及耶稣会士测绘之全图（1718年）：制造高于一般，不及欧洲新科学。', 'D7', 'rungE8'),
  'soc': ('B', 'Ever-normal granaries in every county, with relief made regular under Yongzheng (Will and Wong): above the ordinary (§4.6 B).', '各县皆设常平仓，雍正时赈济成为常制（魏丕信与王国斌）：高于一般（§4.6 B）。', 'D7', 'rungE8')}, ('qing_granaries',))
# ---- Eastern Europe
P('P00600-06', '0 + 0 0 +', 'Administration: the colleges (1718-1722) and the census and poll tax of 1718-1724; Integration: the guberniyas held; the risings of 1704-1711 put down.',
  '行政：诸院（1718年起）与人口登记及人头税；整合：诸省维持；1704—1711年诸乱皆平。', {
  'econ': ('B', 'Urals ironworks, state manufactories and the Baltic ports from 1703: above the ordinary, below Britain and the Dutch (the rung).', '乌拉尔铁厂、官办工场与1703年起之波罗的海港口：高于一般，不及英、荷（阶梯）。', 'D7', 'rungE8'),
  'mil': ('A', 'Poltava (1709), a Baltic fleet of 44 ships of the line by 1724 and Nystad (1721): with France and Austria among the strongest.', '波尔塔瓦（1709年），1724年波罗的海战列舰四十四艘，尼斯塔德和约：与法、奥同列最强。', 'D7', 'cmp'),
  'cult': ('B', 'St Petersburg (1703), the civil script (1708) and the Academy decreed (1724): one court\'s westernising works (the rung).', '圣彼得堡（1703年）、民用字体（1708年）与诏设科学院（1724年）：一廷之西化之作（阶梯）。', 'D7', 'rungE8'),
  'tech': ('B', 'Early mastery of western shipbuilding and Urals iron smelting, frontier techniques made elsewhere (§4.4 B; the rung).', '早得西方造船与乌拉尔冶铁之法，乃他处所创之前沿技术（§4.4 B；阶梯）。', 'D7', 'rungE8'),
  'soc': ('C', 'Serfdom bound most peasants (G9.1); the plague of 1710 struck the new Baltic provinces, a small share of the empire.', '农奴制约束多数农民（G9.1）；1710年之疫袭新得之波罗的海诸省，占帝国人口甚小。', 'D6', 'gnwp')}, ('russia_peter', 'prussia_plague_1709'))
P('P00827-06', '+ 0 0 0 0', "Order: no revolt in Ayuka's long reign; the zargo court and the uluses' taishis ordinary: one strong test (G8.3).",
  '秩序：阿玉奇长期在位无乱；扎尔古法庭与各兀鲁思台吉皆一般：仅一项为强（G8.3）。', {
  'econ': ('C', 'Horses and cattle traded to Russia, the Qing and Persia: an ordinary pastoral economy (§4.1 C).', '马牛售予俄国、清朝与波斯：一般游牧经济（§4.1 C）。', 'D2', 'row'),
  'mil': ('B', 'Ayuka\'s cavalry at Azov (1696) and the Kuban expedition (1711), raiding the Nogais and Kazakhs: first among its neighbours.', '阿玉奇之骑兵战于亚速（1696年）与库班远征（1711年），掠诺盖与哈萨克：称雄邻近。', 'D1', 'peer'),
  'cult': ('C', 'The Clear Script (1648) is credited to the Oirats where it was made (G3); monasteries in the common forms.', '托忒文（1648年）计入其创制之卫拉特（G3）；寺院循通行之式。', 'D3', 'g42')})
P('P02021-02', '0 0 0 0 0', 'Tests ordinary: khans elected with the divan; Nader\'s invasions are Military.',
  '五项皆属一般：汗与议事会共推；纳迪尔之入侵属军事。', {
  'mil': ('B', 'Took Shamakhi (1721) and held Shirvan (1728-1734), then fought Nader: first among its neighbours (A test, 2).', '取舍马卡（1721年），据希尔万（1728—1734年），后与纳迪尔战：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'cult': ('B', "Kumukh's madrasas and Arabic scholarship drew students from Dagestan: a regional centre of learning (§4.3 B).", '库穆赫之经学院与阿拉伯文学术吸引达吉斯坦学子：区域学术中心（§4.3 B）。', 'D3', 'fact')})
# ---- North Africa
P('P00858-04', '0 0 0 - 0', "Succession weak: Ali Pasha's revolt (1728) against the designated heir; peace and the beylik's offices before it.",
  '更替为弱：阿里帕夏（1728年）起兵反对所立之储；此前太平，贝伊诸官如常。', {
  'econ': ('C', "Olive planting and the chechia and Mediterranean trade of Tunis: an ordinary economy of its age (§4.1 C).", '植橄榄与突尼斯之毡帽及地中海贸易：当世一般经济（§4.1 C）。', 'D2', 'row'),
  'mil': ('C', "Repelled Algiers' siege (1705) and refused the Porte's envoy (1715): defended its territory, the C row.", '击退阿尔及尔之围（1705年），拒奥斯曼使者（1715年）：守土，C档。', 'D1', 'held'),
  'cult': ('C', "Husayn's mosques and madrasas in the common Ottoman-Tunisian forms; no work of note (§4.3 C).", '侯赛因之清真寺与经学院循奥斯曼—突尼斯通行之式；无著名作品（§4.3 C）。', 'D3', 'row')})
# ---- North America
P('P02463-03', '+ 0 0 + +', 'Order: peace among the Six Nations under the Great Law; Succession: clan mothers chose the sachems; Integration: the Tuscarora admitted (1722).',
  '秩序：大法之下六族和平；更替：氏族母选立酋长；整合：接纳塔斯卡罗拉（1722年）。', {
  'econ': ('C', 'Furs traded at Albany and Niagara: one export, an ordinary economy (§4.1 C; S416 D5).', '于奥尔巴尼与尼亚加拉售毛皮：一项出口，一般经济（§4.1 C；S416 D5）。', 'D2', 'oneres'),
  'mil': ('C', 'Neutral between France and Britain after the Great Peace (1701): diplomacy, not victories (§4.2 C).', '大和约（1701年）后中立于英法之间：外交而非战胜（§4.2 C）。', 'D1', 'held'),
  'soc': ('C', 'Lands sold or lost to the colonies; no famine or toll of a tenth recorded in these years (G9.2).', '土地售予或失于殖民地；此期未见饥荒或十分之一之死亡（G9.2）。', 'D6', 'notoll')})
# ---- Polynesia
P('P01652-01', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): the Lavelua chosen by the chiefly families in turn.',
  '证据有限；五项无从判读（G5）：拉韦卢阿由诸酋长家族轮流推立。', {
  'mil': ('C', 'Limited evidence; no invasion or defeat recorded before the Tongan raid of 1835 (§4.2 D needs more).', '证据有限；1835年汤加来袭前未见入侵或败绩（§4.2之D须更甚）。', 'D1', 'noD'),
  'tech': ('C', 'Stone adzes, canoes and taro fields; no metal, wheel or script, set against the Pacific voyaging craft (G1).', '石锛、独木舟与芋田；无金属、车轮与文字，与太平洋航海之技相抵（G1）。', 'D4', 'world')})
# ---- South Asia
P('P00467-05', '0 0 0 0 0', "Tests ordinary: Jai Singh's restoration (1708) opened the phase; nobles held fiefs; his Mughal governorships lay outside.",
  '五项皆属一般：杰伊·辛格复国（1708年）开启本阶段；贵族领封地；其莫卧儿总督之职在境外。', {
  'econ': ('B', "Jaipur's planned bazaars drew bankers and traders from 1727: a rich regional trade centre (§4.1 B).", '1727年起斋浦尔规划之市集吸引银商与商贾：富庶之区域贸易中心（§4.1 B）。', 'D2', 'fact'),
  'mil': ('C', 'Recovered Amber and Sambhar, then beaten by the Marathas at Mandsaur (1732): held its own (§4.2 C).', '收复安贝尔与桑珀尔，后于曼德索尔败于马拉塔（1732年）：守土而已（§4.2 C）。', 'D1', 'held'),
  'cult': ('B', 'Jaipur (1727), a planned city on a grid: one city, its observatories credited under Technology (G3.1).', '斋浦尔（1727年），棋盘式规划之城：一城而已，其天文台计入科技（G3.1）。', 'D3', 'one'),
  'tech': ('B', "The Jantar Mantar instruments and the Zij-i Muhammad Shahi tables: science without a lasting advantage (§4.4 B).", '简塔·曼塔天文仪器与《穆罕默德沙历表》：无持久优势之科学（§4.4 B）。', 'D4', 'sciB')})
P('P00782-07', '- 0 0 - -', 'Order weak: kingmaker nobles and Farrukhsiyar killed (1719); Succession weak: wars of 1707 and 1712; Integration weak: Bengal, Awadh, Hyderabad autonomous.',
  '秩序为弱：权臣废立，杀法鲁克西亚尔（1719年）；更替为弱：两度继承战；整合为弱：诸大省自立。', {
  'econ': ('B', 'The textile and grain economy of Hindustan still above the ordinary, its revenue withheld by the provinces (§4.1 B).', '印度斯坦之纺织与粮食经济仍高于一般，岁入为诸省所扣（§4.1 B）。', 'D2', 'fact'),
  'mil': OVR('Maratha armies overran Malwa and Gujarat and raided Delhi (1737); Nader routed it at Karnal (1739) (§4.2 D).', '马拉塔军侵夺马尔瓦与古吉拉特，掠德里（1737年）；纳迪尔败之于卡尔纳尔（§4.2 D）。'),
  'cult': ('B', "Urdu poetry after Wali's Delhi visit and Sadarang's khayal at Muhammad Shah's court: one court's patronage (A test, 3).", '瓦利访德里后之乌尔都诗与穆罕默德沙宫廷中萨达朗之卡雅尔：一廷之赞助（A的检验第3项）。', 'D3', 'court'),
  'tech': ('C', 'Artillery is Military (G3.1) and the crafts were inherited: the ordinary toolkit of its age (§4.4 C).', '火炮属军事（G3.1），工艺承自前代：当世通行技术（§4.4 C）。', 'D4', 'adopt'),
  'soc': ('C', "Nader's massacre in Delhi (1739) came at the end (G4.1); no famine or toll of a tenth recorded before it.", '纳迪尔屠德里（1739年）在阶段末（G4.1）；此前未见饥荒或十分之一之死亡。', 'D6', 'cend')})
P('P00847-02', '0 + 0 0 0', "Administration: the Peshwa's secretariat at Pune and the revenue shares under the sanads of 1719; Tarabai's war ended in Kolhapur's split.",
  '行政：浦那之佩什瓦秘书厅与1719年敕令下之税收分成；塔拉巴伊之战以科尔哈布尔分立告终。', {
  'econ': ('C', 'Chauth and sardeshmukhi levied by arms are Military (G3.1); its farming economy ordinary.', '以兵力征收之四一税与十一税属军事（G3.1）；其农业经济一般。', 'D2', 'conq'),
  'mil': ('B', "Baji Rao routed the Nizam at Palkhed (1728) and Bhopal (1737) and raided Delhi: the leading power of India, below the world's best.", '巴吉·拉奥于帕尔赫德（1728年）与博帕尔（1737年）大败尼扎姆，掠德里：印度首强，不及世界最强。', 'D1', 'peer')})
P('P01380-07', '+ + 0 0 0', 'Order: no revolt until the Moamoria (1769) at the end; Administration: the paik registers and khel units under the Bar-Barua and Bar-Phukan.',
  '秩序：至末年之莫阿莫里亚之乱（1769年）前无乱；行政：派克名册与凯尔单位，隶于大巴鲁阿与大普坎。', {
  'econ': ('C', 'Wet rice under the paik corvée, coinage and the Tibetan border trade: an ordinary economy of its age (the rung).', '派克徭役下之水稻、铸币与西藏边市：当世一般经济（阶梯）。', 'D7', 'rungE8'),
  'mil': ('B', 'Subdued the Dimasa and Jaintia kingdoms (1706-1708) and held the Manas line: first among its neighbours (the rung).', '征服迪马萨与贾因蒂亚（1706—1708年），守马纳斯河一线：称雄邻近（阶梯）。', 'D7', 'rungE8'),
  'cult': ('B', "The Rang Ghar, Sivasagar's temples and the buranji chronicles: one kingdom's works (the rung).", '朗加尔、锡沃萨格尔诸庙与布兰吉编年：一国之作（阶梯）。', 'D7', 'rungE8'),
  'tech': ('C', 'Brick palaces and great tanks are building, credited under Culture (G3.1): the ordinary toolkit (the rung).', '砖砌宫殿与大池属建筑，计入文化（G3.1）：当世通行技术（阶梯）。', 'D7', 'rungE8'),
  'soc': ('B', 'Each paik held two puras of rice land for his service: a livelihood fact of most of the phase (G9.3; the rung).', '每名派克以服役得二普拉稻田：贯穿多数年份之生计事实（G9.3；阶梯）。', 'D7', 'rungE8')})
P('P01384-05', '0 0 0 0 0', 'Tests ordinary: the gyalpo with his kalon and district governors; tribute missions to Lhasa are not a test (G8.1).',
  '五项皆属一般：国王与噶伦及地方长官；向拉萨之进贡使团非检验（G8.1）。', {
  'econ': ('B', "Leh's caravan trade between Kashmir, Yarkand and Lhasa and the pashmina wool: a rich regional trade centre (§4.1 B).", '列城往来克什米尔、叶尔羌与拉萨之商队贸易及帕什米纳羊绒：富庶之区域贸易中心（§4.1 B）。', 'D2', 'fact'),
  'cult': ('B', 'The gompas of Hemis and Lamayuru and the Ladakh Chronicles: one valley\'s Tibetan Buddhist art (A test, 3).', '赫米斯与拉玛玉如诸寺及《拉达克王统记》：一河谷之藏传佛教艺术（A的检验第3项）。', 'D3', 'one'),
  'tech': ('C', 'Forts, matchlocks and estate militias are Military (G3.1): the ordinary toolkit of its age.', '城堡、火绳枪与庄园民兵属军事（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P01387-03', '0 0 0 0 0', 'Tests ordinary: kings ruling through the pradhans and kajis of the city; the Gorkha conquest came at the end.',
  '五项皆属一般：国王经由城中普拉丹与卡吉治理；廓尔喀征服在阶段末。', {
  'cult': ('B', "The Nyatapola temple (1702) and the palace of fifty-five windows: one city's Newar architecture (A test, 3).", '尼亚塔波拉塔（1702年）与五十五窗宫：一城之尼瓦尔建筑（A的检验第3项）。', 'D3', 'one'),
  'tech': ('C', NEWT[0], NEWT[1], 'D4', 'g31'),
  'soc': ('B', 'Guthi trusts kept temples, rest-houses and water spouts across the city: public works above the ordinary (§4.6 B).', '古提信托维持全城寺庙、旅舍与水口：高于一般之公共设施（§4.6 B）。', 'D6', 'fact')})
P('P01389-02', '+ + 0 0 0', "Order: no revolt under the Nasiri nawabs; Administration: Murshid Quli's revenue settlement and khalsa lands; Alivardi's coup (1740) ended it.",
  '秩序：纳西里诸纳瓦卜治下无乱；行政：穆尔希德·库里之田赋厘定与皇庄；阿利瓦迪政变终之。', {
  'econ': ('A', "Bengal's muslin, silk and saltpetre, the European companies' largest Asian source, and Jagat Seth's banks: with Britain and the Yangzi a leading economy.", '孟加拉之细布、生丝与硝石为欧洲诸公司最大之亚洲货源，兼塞特银行：与英国、长江并为领先经济。', 'D2', 'twoeco2')}, ('bengal_textiles',))
P('P01742-04', '- 0 0 0 -', 'Order weak: the Bednur invasions (1732-1737) and feuding princes regent; Integration weak: Kadathanad broke away (1749).',
  '秩序为弱：贝德努尔入侵（1732—1737年），摄政王子相争；整合为弱：卡达塔纳德分离。', {
  'econ': ('C', 'Pepper and cardamom sold through Tellicherry, revenues mortgaged to the Company: poor, not a breakdown (§4.1 D).', '胡椒与豆蔻经特利切里出售，岁入抵押于公司：贫弱而非崩坏（§4.1 D）。', 'D2', 'size'),
  'mil': PAT('Overrun by Bednur (1732-1734) and saved only by the Company at Tellicherry (§4.2 D: patron named).', '为贝德努尔所侵（1732—1734年），赖特利切里之公司方得保全（§4.2 D：写明庇护者）。')})
# ---- Southern Europe
P('P00317-03', '0 0 0 0 0', 'Tests ordinary: elected popes with legates over the provinces; the bull against nepotism (1692) and mild reforms.',
  '五项皆属一般：教皇选立，使节治理诸省；反裙带诏书（1692年）与温和改革。', {
  'mil': OVR('Austrian troops took Comacchio (1708) and forced the pope to terms (1709); armies crossed it at will (§4.2 D).', '奥地利军取科马基奥（1708年），迫教皇议和（1709年）；诸军任意过境（§4.2 D）。'),
  'cult': ('B', "The Spanish Steps (1725), the Trevi Fountain and the Grand Tour's academies: one city's art; Rome's antiquity is inherited (G3).", '西班牙阶梯（1725年）、特雷维喷泉与大旅行之学院：一城之艺术；罗马古迹承自前代（G3）。', 'D3', 'one')})
P('P00539-12', '- 0 0 - -', 'Order weak: war between rival kings; Succession weak: Charles III against Philip V; Integration weak: Valencia and Aragon lost (1707).',
  '秩序为弱：两王交战；更替为弱：查理三世对腓力五世；整合为弱：失瓦伦西亚与阿拉贡（1707年）。', {
  'econ': ('D', 'The sieges of Barcelona (1705, 1713-1714) and the loss of the realms\' revenues: a breakdown inside the phase (§4.1 D).', '巴塞罗那之围（1705、1713—1714年）与诸王国岁入之丧失：阶段内之崩坏（§4.1 D）。', 'D2', 'fact'),
  'mil': OVR('Beaten by the Bourbon and French armies at Almansa (1707) and Barcelona (1714) (§4.2 D).', '于阿尔曼萨（1707年）与巴塞罗那（1714年）为波旁与法军所败（§4.2 D）。')})
P('P00579-07', '0 + 0 0 +', 'Administration: the secretaries of state and intendants (1718); Integration: the Nueva Planta united the Crown of Aragon to Castile\'s government.',
  '行政：国务秘书与监察官（1718年）；整合：新基本法令使阿拉贡王冠并入卡斯蒂利亚之治理。', {
  'mil': ('B', 'Won the succession war and took Naples and Sicily (1734) for the dynasty, but lost at Cape Passaro (1718): below France and Britain.', '赢得继承战争，为王朝取那不勒斯与西西里（1734年），然败于帕萨罗角（1718年）：不及英、法。', 'D1', 'peer')})
P('P00606-02', '0 0 0 0 0', 'Tests ordinary: the Consell de la Terra under distant co-princes; no revolt or broken succession recorded.',
  '五项皆属一般：远方共治亲王之下之土地议事会；未见叛乱或继承破裂。', {
  'mil': PAT('A militia only, its neutrality kept by the co-princes of France and Urgell (§4.2 D: patron named).', '仅有民兵，其中立赖法国与乌赫尔共治亲王维持（§4.2 D：写明庇护者）。')})
P('P00633-11', '0 0 0 - 0', "Succession weak: Brâncoveanu executed by the Porte (1714) and the throne made by Constantinople; the other tests ordinary.",
  '更替为弱：布伦科维亚努为奥斯曼朝廷所杀（1714年），王位由君士坦丁堡定；余项一般。', {
  'econ': ('C', 'A wealthy court is not productivity or trade; the grain and cattle economy of a tributary principality (§4.1 C).', '宫廷富有不等于生产与贸易；纳贡公国之粮畜经济（§4.1 C）。', 'D2', 'row'),
  'mil': PAT('A tributary principality, its prince set up and removed by the Porte (§4.2 D: patron named).', '纳贡公国，其君由奥斯曼朝廷废立（§4.2 D：写明庇护者）。'),
  'cult': ('B', 'The Brâncovenesc style of Hurezi and the presses in Romanian, Greek and Arabic: one court\'s works (A test, 3).', '胡雷济之布伦科维亚努风格与罗马尼亚文、希腊文、阿拉伯文印刷所：一廷之作（A的检验第3项）。', 'D3', 'court')})
P('P00788-09', '0 0 0 0 0', "Tests ordinary: Cosimo III's long reign kept order; the succession settled by the powers (1718-1735) did not break the state.",
  '五项皆属一般：科西莫三世长期在位，秩序维持；列强议定继承（1718—1735年）未使国家破裂。', {
  'econ': ('C', "Livorno's free port flourished while Florence's silk declined: decline, not a breakdown (§4.1 D).", '里窝那自由港兴盛，佛罗伦萨丝业衰落：衰退而非崩坏（§4.1 D）。', 'D2', 'row'),
  'mil': PAT('Its succession disposed of by the powers (1718) and Spanish garrisons sent in (1731) (§4.2 D: patron named).', '其继承由列强处置（1718年），西班牙驻军入境（1731年）（§4.2 D：写明庇护者）。'),
  'soc': ('C', 'Beggars in Florence and a falling population, but no famine or toll of a tenth recorded (G9.2).', '佛罗伦萨乞丐众多，人口下降，然未见饥荒或十分之一之死亡（G9.2）。', 'D6', 'livd')})
P('P00793-09', '0 0 0 0 0', 'Tests ordinary: a small court with its own administration; no revolt or broken succession recorded.',
  '五项皆属一般：小朝廷自有行政；未见叛乱或继承破裂。', {
  'mil': PAT('Imperial troops quartered on it and its succession fixed by the powers (1718) (§4.2 D: patron named).', '帝国军队驻扎其境，其继承由列强议定（1718年）（§4.2 D：写明庇护者）。')})
P('P00793-10', '0 0 0 0 0', 'Tests ordinary in a five-year phase: a regency, then Charles\'s court (1732) until he left for Naples.',
  '五年之阶段中五项皆属一般：先为摄政，后为卡洛斯之廷（1732年），至其往那不勒斯。', {
  'mil': OVR('Occupied by Austria in 1731 and handed over to the Habsburgs (1736) (§4.2 D).', '1731年为奥地利所占，1736年交予哈布斯堡（§4.2 D）。')})
P('P00854-03', '- - 0 0 -', 'Order weak: blood feuds and the Ottoman campaigns of 1712 and 1714; Administration weak: no offices beyond the vladika; Integration weak: tribes apart.',
  '秩序为弱：血仇与1712、1714年奥斯曼之征讨；行政为弱：主教之外无官署；整合为弱：诸部各自为政。', {
  'econ': ('C', 'Highland herding and terrace farming: small or poor is not a breakdown (G2, §4.1 D).', '山地畜牧与梯田耕作：狭小贫瘠不等于崩坏（G2、§4.1 D）。', 'D2', 'size'),
  'cult': ('C', "Cetinje monastery rebuilt by Danilo and the oral epic: the common forms of its age (§4.3 C).", '达尼洛重建之采蒂涅修道院与口传史诗：当世通行之式（§4.3 C）。', 'D3', 'def'),
  'tech': ('C', 'Muskets, stone houses and herding: the ordinary toolkit of a highland people (§4.4 D needs more).', '火枪、石屋与畜牧：山地民族通行技术（§4.4之D须更甚）。', 'D4', 'def'),
  'soc': ('C', 'Blood feuds and the Ottoman raids of 1712 and 1714; no famine or toll of a tenth recorded (G9.2).', '血仇与1712、1714年奥斯曼之袭扰；未见饥荒或十分之一之死亡（G9.2）。', 'D6', 'livd')})
P('P02217-06', '0 0 0 0 0', 'Tests ordinary: governors and the senate under a distant duke; no revolt recorded.',
  '五项皆属一般：远方公爵之下之总督与元老院；未见叛乱。', {
  'mil': PAT('Defended only by the emperor\'s armies; Alessandria and the Lomellina ceded to Savoy (1707) (§4.2 D: patron named).', '仅赖皇帝之军防卫；亚历山德里亚与洛梅利纳割予萨伏依（1707年）（§4.2 D：写明庇护者）。')})
# ---- Southeast Asia
P('P00655-12', '0 0 0 - 0', 'Succession weak: wars at the deaths of Phetracha (1703), Sua (1709) and Thai Sa (1733); the other tests ordinary.',
  '更替为弱：碧陀罗阇（1703年）、素（1709年）与泰沙（1733年）死时之继承战；余项一般。', {
  'econ': ('B', 'The rice trade with China through Chinese merchants: a rich entrepôt, first of the mainland, one trade (S416 D5).', '经华商与中国之稻米贸易：富庶之商埠，大陆东南之首，一项贸易（S416 D5）。', 'D2', 'oneres'),
  'cult': ('C', 'Temple restoration and court letters in the common forms; the revival came under Borommakot (1733-1758, G4.2).', '修复寺庙与宫廷文学循通行之式；复兴在波隆摩谷时（1733—1758年，G4.2）。', 'D3', 'g42'),
  'tech': ('C', GUNT[0], GUNT[1], 'D4', 'g31')})
P('P00708-03', '0 0 0 0 0', 'Tests ordinary: the Trịnh lords ruled for the Lê; the risings of the 1740s were put down; most years at peace (G4.1).',
  '五项皆属一般：郑主代黎治国；1740年代之起事皆平；多数年份太平（G4.1）。', {
  'econ': ('C', 'Rice, the craft villages and Chinese-run mines in the north; Phố Hiến\'s trade declined: an ordinary economy (§4.1 C).', '北方之稻米、手工村与华人经营之矿；庯宪之贸易衰落：一般经济（§4.1 C）。', 'D2', 'row'),
  'cult': ('B', "Lê Quý Đôn's encyclopaedic works: one scholar, read within Đại Việt (A test, 3).", '黎贵惇之类书：一位学者，读者限于大越（A的检验第3项）。', 'D3', 'one'),
  'soc': ('C', 'Famines and peasant risings of the 1740s named; no toll of a tenth recorded, and most years were the Trịnh peace (G4.1).', '写明1740年代之饥荒与农民起事；未见十分之一之死亡，多数年份为郑氏太平（G4.1）。', 'D6', 'notoll')})
P('P00917-07', '0 + 0 0 +', 'Administration: provinces organised with registers (Gia Định, 1698); Integration: Panduranga and the delta held; the rest ordinary.',
  '行政：设府并造册（嘉定，1698年）；整合：宾童龙与三角洲皆维持；余项一般。', {
  'econ': ('B', "Hội An's China and Japan trade and the new rice lands of the Mekong delta: a rich regional trade (§4.1 B).", '会安之对华对日贸易与湄公河三角洲之新垦稻田：富庶之区域贸易（§4.1 B）。', 'D2', 'fact'),
  'mil': ('B', 'Absorbed Panduranga (1693) and took the Khmer delta: first among its neighbours (A test, 2).', '并宾童龙（1693年），取高棉三角洲：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'cult': ('C', "Nguyễn Phúc Chu's Buddhist revival with Thạch Liêm (1695): one court's piety in the common forms (§4.3 C).", '阮福淍偕石濂之佛教复兴（1695年）：一廷之信仰，循通行之式（§4.3 C）。', 'D3', 'row')})
# ---- West Africa
P('P00795-06', '0 0 0 0 0', "Tests ordinary: Lat Sukaabe's centralised court with the Geej matrilineage; the marabouts co-opted.",
  '五项皆属一般：拉特·苏卡贝之集权朝廷与盖杰母系；马拉布特为其所用。', {
  'econ': ('C', 'Royal control of the slave and gum trade with the French: tribute of one trade, an ordinary economy (§4.1 C).', '王室控制对法之奴隶与树胶贸易：一项贸易之抽成，一般经济（§4.1 C）。', 'D2', 'oneres'),
  'mil': ('B', 'A firearms army of royal slaves (tyeddo) that ruled Cayor and Baol together: first among its neighbours.', '王室奴隶组成之火器军（tyeddo），兼领卡约尔与巴奥尔：称雄邻近。', 'D1', 'peer')})
P('P00809-04', '0 0 0 0 0', 'Tests ordinary: the court at Savi among the company lodges; Dahomey\'s conquest (1727) ended it.',
  '五项皆属一般：萨维之朝廷居诸公司商馆之间；达荷美之征服（1727年）终之。', {
  'econ': ('B', "The slave market at Ouidah, where every company's ships waited on the king: one trade, B at most (S416 D5).", '维达之奴隶市场，各公司船只皆候王命：一项贸易，至多B（S416 D5）。', 'D2', 'oneres')})
P('P00815-06', '0 + 0 + 0', "Administration: Agaja's standing army and royal officers over the conquests; Succession: the royal rule kept; Oyo's tribute is Military.",
  '行政：阿加贾之常备军与王室官员治理所征之地；更替：王位继承之制维持；向奥约纳贡属军事。', {
  'econ': ('C', "Ouidah's trade taken by conquest (1727) fell under the wars: plunder is Military (G3.1).", '以征服取得之维达贸易（1727年）因战事而衰：掠夺属军事（G3.1）。', 'D2', 'conq'),
  'mil': ('B', 'A standing army took Allada (1724) and Whydah (1727), yet paid tribute to Oyo from 1730: first among its neighbours.', '常备军取阿拉达（1724年）与维达（1727年），然1730年起向奥约纳贡：称雄邻近。', 'D1', 'peer'),
  'tech': ('C', 'Firearms and field fortifications are Military (G3.1): the ordinary toolkit of its age.', '火器与野战工事属军事（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00865-04', '0 0 0 0 0', "Tests ordinary: Seku Watara's alliance of war houses; no revolt or broken succession before his death.",
  '五项皆属一般：塞库·瓦塔拉之武家联盟；其死前未见叛乱或继承破裂。', {
  'econ': ('B', 'Kong\'s Dyula merchants on the gold and kola routes from Djenné to the coast: a rich regional trade centre (§4.1 B).', '孔之迪尤拉商人行于自杰内至海岸之黄金与可乐果商路：富庶之区域贸易中心（§4.1 B）。', 'D2', 'fact'),
  'mil': ('B', 'Took Sya (1737) and besieged Ségou for nine months (1739-1740): first among its neighbours (A test, 2).', '取锡亚（1737年），围塞古九月（1739—1740年）：称雄邻近（A的检验第2项）。', 'D1', 'peer')})
P('P00866-01', '0 + 0 0 0', "Administration: Biton's tondjon army and his levy of cowries; the other tests ordinary: one strong test (G8.3).",
  '行政：比通之通戎军与贝币征课；余项一般：仅一项为强（G8.3）。', {
  'econ': ('C', 'The Niger trade and cowrie levies: taxation is Governance (G3.1); an ordinary economy (§4.1 C).', '尼日尔河贸易与贝币征课：赋税属治理（G3.1）；一般经济（§4.1 C）。', 'D2', 'g31'),
  'mil': ('B', 'The tondjon army and war canoes beat Kong twice (1725, 1740) and took Djenné: first among its neighbours (A test, 2).', '通戎军与战舟两败孔（1725、1740年），取杰内：称雄邻近（A的检验第2项）。', 'D1', 'peer')})
P('P00875-01', '0 0 0 0 0', 'Tests ordinary: the jihad founded a federation of nine diwe under an elected almamy.',
  '五项皆属一般：圣战建立九迪瓦之联邦，由选立之阿尔马米统领。', {
  'mil': ('B', 'Beat the Yalunka at Talansan (1727) and held the highlands: first among its neighbours (A test, 2).', '于塔兰桑败亚隆卡（1727年），据有高原：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'cult': ('C', "The jihad's Quranic schools in the common forms; Futa Jallon's fame for learning came later (G4.2).", '圣战之古兰经学校循通行之式；富塔贾隆之学名在后（G4.2）。', 'D3', 'g42')})
P('P02269-01', '0 0 0 - 0', "Succession weak: the interregnum after Bubu Malick; the other tests ordinary.",
  '更替为弱：布布·马利克死后之空位；余项一般。', {
  'cult': ('C', 'A refuge for Muslim scholars is a label; no school or work of its own is named (G10).', '穆斯林学者之避难所属标签；未见自身之学校或著作（G10）。', 'D3', 'lab')})
P('P02299-01', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): the houses of Duke Monmouth and Duke Africa under short reigns.',
  '证据有限；五项无从判读（G5）：短祚诸王之下之蒙茅斯公爵与非洲公爵诸家。', {
  'econ': ('B', 'The slave port for Igboland where Barbot found English and Dutch ships (1699): a rich trading town, one trade (S416 D5).', '伊博地区之奴隶港，巴尔博见英荷之船（1699年）：富庶之商镇，一项贸易（S416 D5）。', 'D2', 'oneres')})
P('P02308-02', '0 0 0 - 0', 'Succession weak: a run of short reigns from Gimba III to Lafiya II; the other tests ordinary.',
  '更替为弱：自金巴三世至拉菲亚二世诸王短祚相继；余项一般。', {
  'mil': ('C', 'Raided for slaves by its neighbours, but no invader overran it or took tribute (§4.2 D needs more).', '为邻国掠奴，然未遭侵夺或纳贡（§4.2之D须更甚）。', 'D1', 'noD')})
# ---- West Asia
P('P00721-04', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): a town chief over kin and clients; no disorder recorded.',
  '证据有限；五项无从判读（G5）：镇长统领亲族与依附者；未见失序。', {
  'econ': ('C', 'A single oasis of dates and grain: small or poor is not a breakdown (G2, §4.1 D).', '一片椰枣与谷物之绿洲：狭小贫瘠不等于崩坏（G2、§4.1 D）。', 'D2', 'size'),
  'mil': ('C', 'A small town force that held its own by alliances; no outside power overran it (§4.2 D needs more).', '小镇武力，借结盟守土；未遭外敌侵夺（§4.2之D须更甚）。', 'D1', 'noD')})
P('P00730-07', '- 0 0 - -', 'Order weak: feuds with the Dadiani; Succession weak: Ottoman-backed coups (1741, 1746); Integration weak: Mingrelia and Guria apart.',
  '秩序为弱：与达迪亚尼相争；更替为弱：奥斯曼所助之政变（1741、1746年）；整合为弱：二公国自立。', {
  'econ': ('C', 'Farming and wine, with captives sold by princes: no breakdown of the economy recorded (§4.1 D).', '农耕与葡萄酒，诸侯售卖俘虏：未见经济崩坏之记载（§4.1 D）。', 'D2', 'row'),
  'mil': PAT('Under Ottoman suzerainty, its kings set up by Ottoman-backed coups (§4.2 D: patron named).', '处奥斯曼宗主之下，国王由奥斯曼支持之政变所立（§4.2 D：写明庇护者）。')})
P('P00761-09', '- - 0 - -', "Order weak: the Afghans held Isfahan; Administration weak: Tahmasp's court wandering in the north; Succession weak; Integration weak: the west lost.",
  '秩序为弱：阿富汗人据伊斯法罕；行政为弱：塔赫马斯普之廷流徙于北方；更替为弱；整合为弱：失西部。', {
  'econ': ('D', 'Isfahan in Afghan hands and the west under Ottoman and Russian armies: a breakdown inside the phase (§4.1 D).', '伊斯法罕落入阿富汗人之手，西部为奥斯曼与俄军所据：阶段内之崩坏（§4.1 D）。', 'D2', 'fact'),
  'mil': OVR('The Afghans, Ottomans and Russians took Isfahan, the west and the Caspian provinces (1722-1724) (§4.2 D).', '阿富汗、奥斯曼与俄国取伊斯法罕、西部与里海诸省（1722—1724年）（§4.2 D）。'),
  'soc': ('C', 'War and exactions are named; no toll of about a tenth is recorded for these years (G9.2).', '写明战争与苛敛；此期未见约十分之一死亡之记载（G9.2）。', 'D6', 'notoll')})
P('P00761-10', '+ 0 0 0 +', "Order: Nader put down the revolts; Integration: Isfahan, the west and the Caucasus recovered; the other tests ordinary in a four-year phase.",
  '秩序：纳迪尔平定诸叛；整合：收复伊斯法罕、西部与高加索；四年之阶段中余项一般。', {
  'mil': ('A', 'Nader drove out the Afghans and beat the Ottomans at Yeghevard (1735); Russia gave back the Caspian lands: with the Ottomans the strongest of Asia.', '纳迪尔逐阿富汗人，于耶格瓦尔德败奥斯曼（1735年）；俄国归还里海诸地：与奥斯曼同为亚洲最强。', 'D1', 'cmp')})
P('P00824-03', '- 0 0 - -', 'Order weak: civil war between the Ghafiri and Hinawi; Succession weak: Saif bin Sultan II four times enthroned; Integration weak: the coast lost.',
  '秩序为弱：加菲里与希纳维两派内战；更替为弱：赛义夫·本·苏尔坦二世四度即位；整合为弱：失沿海。', {
  'mil': OVR('Nader Shah\'s armies invaded (1737, 1742) and held Muscat and the coast (§4.2 D).', '纳迪尔沙之军入侵（1737、1742年），据马斯喀特与沿海（§4.2 D）。'),
  'soc': ('C', 'The civil war and the Persian occupation are named; no toll of about a tenth is recorded (G9.2).', '写明内战与波斯占领；未见约十分之一死亡之记载（G9.2）。', 'D6', 'notoll')})
P('P01067-12', '- 0 0 - 0', 'Order weak: fighting among the sharifs; Succession weak: frequent depositions by rival claimants and the governors.',
  '秩序为弱：诸谢里夫相争；更替为弱：对立者与总督屡加废立。', {
  'cult': ('C', "The haram's scholars came from the whole Muslim world, hosted, not created, by the sharifs (G3).", '禁寺之学者来自整个伊斯兰世界，为谢里夫所寄托而非所创（G3）。', 'D3', 'g3')})
P('P01411-01', '0 0 0 0 0', 'Tests ordinary: royal rule through the great noble houses, with David II governing for his father.',
  '五项皆属一般：王室经由大贵族之家治理，大卫二世代父理政。', {
  'mil': PAT('A Safavid vassal, raided by the Dagestanis (§4.2 D: patron named).', '萨法维之附庸，遭达吉斯坦人袭扰（§4.2 D：写明庇护者）。')})
# ---- Western Europe
P('P00812-05', '+ 0 + 0 0', 'Order: no revolt until 1747; Law: provincial courts and secure contracts; Administration ordinary: the Generality stopped payments (1715).',
  '秩序：1747年前无乱；法令：省级法院与契约有保障；行政一般：联省财政停付（1715年）。', {
  'econ': ('A', "Amsterdam remained Europe's capital market, lending to Britain and the powers: with London a leading economy of its age.", '阿姆斯特丹仍为欧洲之资本市场，贷款予英国与列强：与伦敦并为当世领先之经济。', 'D2', 'cmp'),
  'cult': ('B', "Boerhaave's clinical teaching and 's Gravesande's Newtonian physics drew students from all Europe to Leiden: one university.", '布尔哈夫之临床教学与斯赫拉弗桑德之牛顿物理吸引全欧学子至莱顿：一校而已。', 'D3', 'one'),
  'tech': ('B', "Fahrenheit's mercury thermometer (1714) and Leiden's instrument makers: science without a lasting advantage (§4.4 B).", '华伦海特之水银温度计（1714年）与莱顿之仪器匠：无持久优势之科学（§4.4 B）。', 'D4', 'sciB'),
  'soc': ('B', 'Town poor relief, orphanages and high literacy held in every province: livelihoods above the ordinary (§4.6 B).', '各省城市济贫、孤儿院与高识字率：生计高于一般（§4.6 B）。', 'D6', 'fact')})
P('P00859-01', '+ + + + 0', 'Order: only the Jacobite risings of 1715 and 1745, put down within months; Administration: the excise and Treasury; Law: secure courts; Succession by statute.',
  '秩序：仅1715与1745年詹姆斯党起事，数月即平；行政：消费税与财政部；法令：法院可靠；更替依法。', {
  'econ': ('A', 'The Bank, a funded debt and the Atlantic re-export trade: with Amsterdam the leading economy and capital market of its age.', '英格兰银行、有担保之国债与大西洋转口贸易：与阿姆斯特丹并为当世领先之经济与资本市场。', 'D7', 'cmp'),
  'mil': ('A', 'Command of the sea, Dettingen (1743), Plassey (1757) and Quebec (1759): with France the strongest arms of its age.', '制海权，德廷根（1743年）、普拉西（1757年）与魁北克（1759年）：与法国同为当世最强。', 'D7', 'cmp'),
  'cult': ('A', "Hume, Johnson's Dictionary, Handel and the novels of Defoe, Richardson and Fielding, read across Europe: with France the leading centre.", '休谟、约翰逊之词典、亨德尔与笛福、理查森、菲尔丁之小说，全欧皆读：与法国并为首要中心。', 'D7', 'cmp'),
  'tech': ('A', "Darby's coke smelting (1709) and about 125 Newcomen engines by 1733, copied on the Continent: at the world frontier, with a lasting edge.", '达比之焦炭炼铁（1709年）与至1733年约一百二十五台纽科门机，欧陆仿之：处世界前沿，具持久优势。', 'D7', 'cmp'),
  'soc': ('B', 'Parish relief under the poor law and literacy of about 60 per cent of men: livelihoods above the ordinary (§4.6 B).', '济贫法下之教区救济与男子识字约六成：生计高于一般（§4.6 B）。', 'D7', 'rungE8')}, ('newcomen_1733',))

# ================================================================ THE REST (153 phases), by rule
REST = {}
Q('P00301-11', '0 0 0 0 0', 'Tests ordinary: a long-lived court at Ngazargamu with fief-holders; no revolt or broken succession recorded.',
  '五项皆属一般：恩加扎尔加穆之朝廷长存，领封者辅之；未见叛乱或继承破裂。')
Q('P00542-09', '- 0 0 - -', 'Order weak: the civil war; Succession weak: the oba\'s authority defied; Integration weak: the chiefs ruled their own towns.',
  '秩序为弱：内战；更替为弱：奥巴之权遭蔑视；整合为弱：诸酋长各治其镇。')
Q('P00576-09', '- 0 0 - 0', 'Order weak: the war between Abhai Singh and Bakht Singh; Succession weak: Ajit Singh killed by his son (1724).',
  '秩序为弱：阿拜·辛格与巴克特·辛格交战；更替为弱：阿吉特·辛格为其子所杀（1724年）。')
Q('P00657-09', '- 0 0 - -', 'Order weak: civil wars after Sourigna Vongsa; Succession weak: usurpations; Integration weak: the partition of 1707.',
  '秩序为弱：苏里亚旺萨之后内战；更替为弱：篡位相继；整合为弱：1707年之分裂。')
Q('P00661-07', '- 0 0 - 0', 'Order weak: civil wars; Succession weak: rival buurbas installed by Cayor and the claimants.',
  '秩序为弱：内战；更替为弱：卡约尔与诸争位者扶立之对立君主。')
Q('P00680-04', '0 + 0 + 0', 'Administration: the council of state and provincial governors; Succession: kings chosen by the council from the royal clan; the rest ordinary.',
  '行政：国务议事会与地方长官；更替：议事会于王族中选立国王；余项一般。')
Q('P00774-03', '- 0 0 - 0', 'Order weak: five decades of factional fighting; Succession weak: rulers made and unmade by the factions.',
  '秩序为弱：五十年派系争斗；更替为弱：君主由派系废立。')
Q('P00785-02', '- 0 0 - -', 'Order weak: the Bugis and Raja Kecil fought for the throne; Succession weak: a new house and a usurper; Integration weak.',
  '秩序为弱：布吉斯人与拉惹吉吉争位；更替为弱：新王室与篡位者；整合为弱。')
Q('P00786-06', '- 0 0 0 -', 'Order weak: rule by palace ministers and their feuds; Integration weak: breakaway palegars and Ramnad lost (1702).',
  '秩序为弱：宫廷大臣专权相争；整合为弱：诸领主分离，失拉姆纳德（1702年）。')
Q('P00804-07', '- 0 0 - -', 'Order weak: civil war between the confederations; Succession weak: two kings (Augustus II, Stanisław); Integration weak: the lands occupied.',
  '秩序为弱：诸联盟内战；更替为弱：两王并立（奥古斯特二世、斯坦尼斯瓦夫）；整合为弱：国土被占。')
Q('P00810-08', '- 0 0 - -', 'Order weak: repeated revolts; Succession weak: kings installed with VOC help; Integration weak: the north coast under the Company.',
  '秩序为弱：叛乱屡起；更替为弱：国王借荷兰东印度公司之力即位；整合为弱：北海岸属公司。')
Q('P00817-05', '- 0 0 - 0', 'Order weak: fratricidal wars; Succession weak: the sons of Bukr fought for the throne.',
  '秩序为弱：兄弟相残之战；更替为弱：布克尔诸子争位。')
Q('P00835-03', '- 0 0 0 -', "Order weak: Lhazang's coup and the deposition of the Sixth Dalai Lama split Tibet; Integration weak: the Tibetans' loyalty lost.",
  '秩序为弱：拉藏汗之政变与废黜六世达赖分裂西藏；整合为弱：失藏人之效忠。')
Q('P00857-04', '0 0 + 0 +', "Law: Okomfo Anokye's laws for the union; Integration: the states held under the Golden Stool; the rest ordinary.",
  '法令：奥孔佛·阿诺奇为联盟所定之法；整合：诸邦归于金凳之下；余项一般。')
Q('P00862-05', '- 0 0 - 0', 'Order weak: a war of conquest in progress; Succession weak: Mahmud killed his uncle to take power (1717).',
  '秩序为弱：征战未已；更替为弱：马哈茂德杀叔夺位（1717年）。')
Q('P00864-01', '0 0 0 - 0', "Succession weak: Dost Ali fell (1740) and two nawabs were murdered (1742, 1744); Saadatullah's long reign before it.",
  '更替为弱：多斯特·阿里阵亡（1740年），两纳瓦卜遇害（1742、1744年）；此前萨阿杜拉久在位。')
Q('P00872-04', '+ + 0 0 0', "Order: Saadat Khan subdued the zamindars; Administration: his revenue settlement; the other tests ordinary.",
  '秩序：萨阿达特汗制服诸地主；行政：其田赋厘定；余项一般。')
Q('P00874-04', '+ + 0 0 0', 'Order: Asaf Jah held the six southern subahs; Administration: the Mughal revenue system under his diwan; the other tests ordinary.',
  '秩序：阿萨夫·贾领德干六省；行政：其迪万主持莫卧儿税制；余项一般。')
Q('P01417-03', '+ 0 0 0 +', 'Order: the Turkish officers removed (1711) and no revolt after; Integration: the Fezzan and Cyrenaica brought under; the rest ordinary.',
  '秩序：除土耳其军官（1711年），此后无乱；整合：费赞与昔兰尼加归附；余项一般。')
Q('P01728-03', '- 0 0 0 -', 'Order weak: court intrigue and rebellious jagirdars; Integration weak: forts lost to its neighbours.',
  '秩序为弱：宫廷阴谋与叛乱之领地主；整合为弱：诸堡失于邻邦。')
Q('P01731-01', '+ 0 0 0 +', 'Order: Bakht Buland brought order and settled villages (Jenkins); Integration: Hindus and Muslims in his service; the rest ordinary.',
  '秩序：巴赫特·布兰德建立秩序、安置村落（詹金斯）；整合：印度教徒与穆斯林皆为其用；余项一般。')
Q('P01735-01', '0 0 0 - 0', 'Succession weak: Budh Singh deposed by Jaipur and a nominee installed (1729); the other tests ordinary.',
  '更替为弱：布德·辛格为斋浦尔所废，另立其所举之人（1729年）；余项一般。')
Q('P02095-01', '+ + + 0 0', 'Order: peace restored after the French occupation; Administration: a reformed administration; Law: the Code Léopold (1701).',
  '秩序：法军占领后恢复太平；行政：改革之行政；法令：《利奥波德法典》（1701年）。')
Q('P02367-01', '0 0 + 0 +', 'Law: common laws over the allied chiefs; Integration: 200 miles of coast held for four decades; the rest ordinary.',
  '法令：同盟诸酋共守之法；整合：二百英里海岸维持四十年；余项一般。')
Q('P02374-04', '0 0 0 0 0', 'Tests ordinary: queens and kings of the Guterres line; the civil wars of the 1750s came late.',
  '五项皆属一般：古特雷斯系之女王与国王；1750年代之内战在后。')
Q('P00602-16', '0 0 0 - 0', 'Succession weak: Tekle Haymanot I killed (1708) and Dawit III poisoned (1721); the other tests ordinary.',
  '更替为弱：特克勒·海马诺特一世被杀（1708年），达维特三世被毒（1721年）；余项一般。')
Q('P00772-05', '0 0 0 - 0', 'Succession weak: wars between rival seats; the other tests ordinary.',
  '更替为弱：对立王座之间交战；余项一般。')
Q('P01630-06', '0 0 0 - 0', 'Succession weak: contested successions; personal unions with Soppeng and Gowa; the other tests ordinary.',
  '更替为弱：继位相争；与索彭及戈瓦共主；余项一般。')
Q('P01618-02', '0 0 0 - 0', "Succession weak: struggles for power after the founder's death; the other tests ordinary.",
  '更替为弱：开国者死后争权；余项一般。')
Q('P00718-03', '0 0 0 - 0', 'Succession weak: khans replaced by the Porte; the other tests ordinary.',
  '更替为弱：可汗由奥斯曼朝廷更换；余项一般。')
Q('P02266-03', '0 0 0 - 0', 'Succession weak: short reigns of the early eighteenth century; the other tests ordinary.',
  '更替为弱：十八世纪初诸王短祚；余项一般。')
Q('P02287-03', '0 0 0 - 0', 'Succession weak: short reigns among four branches; the other tests ordinary.',
  '更替为弱：四支之间诸王短祚；余项一般。')
Q('P02291-01', '0 0 0 0 -', 'Integration weak: subject towns lost; an abdication did not break the state.',
  '整合为弱：失所属诸镇；一次逊位未使国家破裂。')
Q('P01639-03', '0 0 0 0 0', "Tests ordinary: Mahmud Iskandar's long reign; the civil wars of the 1740s came at the end (G4.1).",
  '五项皆属一般：马哈茂德·伊斯坎达尔长期在位；1740年代之内战在阶段末（G4.1）。')
Q('P00649-03', '0 0 0 0 -', 'Integration weak: power divided between the courts of Suruaso and Sungai Tarab; the other tests ordinary.',
  '整合为弱：权分于苏鲁阿索与双溪达拉两廷；余项一般。')
Q('P00754-02', '0 0 0 0 0', 'Tests ordinary: the Maad Saloum and his council; the short reigns of the 1760s came late.',
  '五项皆属一般：萨卢姆王与其议事会；1760年代之短祚在后。')
Q('P02055-05', '0 0 0 0 0', 'Tests ordinary: an absent court at Düsseldorf; no revolt or broken succession recorded.',
  '五项皆属一般：朝廷远在杜塞尔多夫；未见叛乱或继承破裂。')
# -- Other cells read on the rules (grades and lines)
REST_CELLS = {
 'P02429-01': {'tech': ('C', 'Captured muskets, the abeng and mountain farming: the ordinary toolkit of its age (§4.4 D needs more).', '缴获之火枪、阿本号角与山地农耕：当世通行技术（§4.4之D须更甚）。', 'D10', 'def')},
 'P00301-11': {'soc': SOCC('The droughts and famines of the late seventeenth and eighteenth centuries are named; no toll of a tenth recorded (G9.2).', '写明十七世纪末与十八世纪之旱灾与饥荒；未见十分之一之死亡（G9.2）。', 'notoll')},
 'P00830-05': {'soc': SOCC("A great drought under Ya'qub Arus is named; no toll of a tenth recorded (G9.2).", '写明叶尔孤卜·阿鲁斯时之大旱；未见十分之一之死亡（G9.2）。', 'notoll')},
 'P00862-02': {'soc': SOCC('The massacre of Safavid princes and notables (1726) is repression; no toll of a tenth recorded (G9).', '屠戮萨法维诸王子与显贵（1726年）属镇压；未见十分之一之死亡（G9）。', 'rep')},
 'P00367-17': {'soc': ('D', 'The plague of 1708-1711 killed more than half a million in Hungary, over a tenth; the phase ran on (G9.2).', '1708—1711年之疫致匈牙利逾五十万人死亡，逾十分之一；阶段延续（G9.2）。', 'D10', 'hunp')},
 'P02059-01': {'soc': ('D', 'The plague of 1708-1711, which killed more than half a million in Hungary, and the war fill the phase (G9.2).', '1708—1711年之疫（匈牙利死者逾五十万）与战争贯穿本阶段（G9.2）。', 'D10', 'hunp')},
 'P00823-09': {'mil': MILC("Austria's occupation of 1742-1745 came at the end (G4.1); the restored electorate held its own before it.", '1742—1745年奥地利之占领在阶段末（G4.1）；此前复国之选侯国守土。')},
 'P02055-05': {'econ': ECC('The French devastation of 1689 came in the first years; the economy recovered after 1697 (G4.1).', '1689年法军之蹂躏在阶段初；1697年后经济恢复（G4.1）。', 'most'),
               'soc': SOCC('Religious strife and emigration are named; no famine or toll of a tenth recorded (G9).', '写明宗教纷争与移民；未见饥荒或十分之一之死亡（G9）。', 'rep')},
 'P00835-03': {'mil': MILC("The Dzungar conquest of Lhasa (1717) came at the end (G4.1); the khanate held Tibet before it.", '准噶尔取拉萨（1717年）在阶段末（G4.1）；此前汗国据有西藏。')},
 'P01417-03': {'econ': ECC('Corsairing is raiding, credited under Military (G3.1); the Saharan caravan trade ordinary (§4.1 C).', '海盗劫掠属军事（G3.1）；撒哈拉商队贸易一般（§4.1 C）。', 'conq')},
 'P00756-03': {'mil': MILC("The loss of Bidanur to Hyder Ali (1763) came at the end (G4.1); the kingdom held its own before it.", '失比达努尔于海德尔·阿里（1763年）在阶段末（G4.1）；此前王国守土。')},
 'P00786-06': {'mil': MILC("Ramnad's secession is Governance (G3.1) and Chanda Sahib's conquest (1736) came at the end (G4.1).", '拉姆纳德之分离属治理（G3.1），昌达·萨希卜之征服（1736年）在阶段末（G4.1）。', 'civ'),
               'cult': ('C', "Mangammal's roads and choultries are public works, not culture (G3.1); temple grants in the common forms.", '曼加马尔之道路与驿舍属公共工程，非文化（G3.1）；寺庙赐地循通行之式。', 'D10', 'g31')},
 'P01750-03': {'mil': MILC('The Mughal occupation (1634-1637) and the Dogra conquest (1840) fall at the ends (G4.1); it held its valleys between.', '莫卧儿之占领（1634—1637年）与多格拉之征服（1840年）皆在两端（G4.1）；其间守其河谷。')},
 'P00549-06': {'econ': ECC('A fishing town: small or poor is not a breakdown (G2, §4.1 D).', '渔镇：狭小贫瘠不等于崩坏（G2、§4.1 D）。')},
 'P00649-03': {'cult': ('B', "The prestige of the Minangkabau royal house, sought by Negeri Sembilan's chiefs for their rulers: a regional court culture.", '米南加保王室之声望，森美兰诸酋为其君主所求：区域宫廷文化。', 'D9', 'reg')},
 'P00810-08': {'econ': ECC('Rice, timber and coffee delivered to the VOC are tribute, not a breakdown of the economy (§4.1 D).', '向荷兰东印度公司交纳之稻米、木材与咖啡属贡纳，非经济崩坏（§4.1 D）。', 'row')},
 'P00610-05': {'mil': ('B', "The brak's army was the strongest of the lower Senegal in the 1730s: first among its neighbours (A test, 2).", '1730年代布拉克之军为塞内加尔河下游最强：称雄邻近（A的检验第2项）。', 'D9', 'reg')},
 'P00754-02': {'econ': ('B', 'Salt of the Saloum delta and the river trade with the Europeans: a rich trading kingdom (§4.1 B).', '萨卢姆三角洲之盐与对欧河运贸易：富庶之商贸王国（§4.1 B）。', 'D9', 'reg')},
 'P00797-04': {'econ': ECC('Tribute from Whydah to Winneba is Military (G3.1); the gold and slave trade ordinary.', '自维达至温内巴之贡赋属军事（G3.1）；黄金与奴隶贸易一般。', 'conq'),
               'tech': ('C', 'Musket armies of 25,000 or more are Military (G3.1): the ordinary toolkit of its age.', '二万五千以上之火枪军属军事（G3.1）：当世通行技术。', 'D10', 'g31')},
 'P00851-01': {'econ': ('B', 'Majunga\'s trade with Arab, Indian and European ships in slaves and cattle: a rich regional trade centre (§4.1 B).', '马任加与阿拉伯、印度及欧洲船只之奴隶与牛只贸易：富庶之区域贸易中心（§4.1 B）。', 'D9', 'reg')},
 'P00874-04': {'econ': ('B', "The revenue of six subahs and Golconda's diamonds and cloth: above the ordinary economy of its age (§4.1 B).", '六省之岁入与戈尔康达之钻石与布匹：高于当世一般经济（§4.1 B）。', 'D9', 'reg')},
}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
for _sid, _s in (('P00367-17', ('hungary_plague_1709',)), ('P02059-01', ('hungary_plague_1709',))):
    t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], t[3], _s)

# ---------------------------------------------------------------- S423 additions (M1e-7, era E08, rubric 4.3)
SES = 'S423'
PART = 'M1e-7'
RUBRIC = '4.5'
TODAY = '2026-12-04'
ERA = 'E08'
PROBE = False
RS.update({
 'prusD': ("the Seven Years' War cost Prussia about a tenth of its people (Routledge), and the phase ran on to 1772: D by G9.2 reading 1 (S416 D4); the ladder's B is listed for the M1e close (D7 a).",
           '七年战争致普鲁士约十分之一人口损失，阶段延续至1772年：依G9.2读法一为D（S416 D4）；阶梯之B列入M1e收尾（D7 a）。'),
 'bohf': ('the famine of 1770-1772 killed about 250,000 in Bohemia, a tenth there but a small share of the monarchy: C with the famine named, as for the Baltic plague in Russia (S422); the school ordinance of 1774 came at the end (G9.3).',
          '1770—1772年之饥荒致波希米亚约二十五万人死亡，占该地十分之一，然占全君主国甚小：C，写明饥荒，同S422俄国波罗的海之疫；1774年学校令在阶段末（G9.3）。'),
 'lisb': ('the earthquake of 1755 killed 30,000-40,000 of some three million, about one in a hundred: C, B at most (G9.2).',
          '1755年地震致三四万人死亡，约占三百万人口百分之一：C，至多B（G9.2）。'),
 'marG': ("the rung's Governance read on the five tests: Administration strong (the Peshwa's daftar), Integration ordinary (the sardars held their own lands), +1 gives C by G8.3; the ladder's B is listed for the M1e close (S393 D8; D7 a).",
          '阶梯之一级之治理依五项检验判读：行政为强（佩什瓦档案处），整合一般（诸萨达尔各据其地），合计+1，依G8.3为C；阶梯之B列入M1e收尾（D7 a）。'),
 'dzg': ('the Qing conquest and smallpox killed 70-80 per cent of the Dzungars (enwiki, after Clarke): D kept, the toll named (G9.2).',
         '清之征服与天花致准噶尔人百分之七十至八十死亡（英文维基，据克拉克）：D维持，写明死亡人数（G9.2）。'),
})
SOURCES = [
 ('prussia_syw_losses', "Routledge (Taylor & Francis) chapter on the end of the Seven Years' War, abstract: Prussia 'had lost 10 percent of her population' (read through search extracts, S423)",
  'https://www.taylorfrancis.com/books/9781135975104/chapters/10.4324/9781315063683-10',
  "Prussia survived the Seven Years' War intact but had lost about 10 per cent of its population and was near economic breakdown. Source for S423 D6 (Prussia 1740-1772, the rung, Social welfare B->D)."),
 ('bohemia_famine_1771', 'R. Brazdil, H. Valasek, J. Luterbacher and J. Mackova, "Die Hungerjahre 1770-1772 in den boehmischen Laendern", OeZG; enwiki "Famines in the Czech lands"; Czech Technical University historical atlas of the Czech lands (read through search extracts, S423)',
  'https://cha.fsv.cvut.cz/en/mapp.php?map=4Ab',
  'The crop failures of 1770-1772 killed about 250,000 in Bohemia, about a tenth of its people (the atlas; enwiki gives 12 per cent of the Czech lands, up to 500,000); Moravia lost less. Source for S423 D6 (Austria 1740-1780, Social welfare B->C, the famine named).'),
 ('lisbon_1755', 'enwiki "1755 Lisbon earthquake" (A. Pereira: 30,000-40,000 killed of about 200,000 in Lisbon); EBSCO Research Starters, "Lisbon earthquake" (Portugal almost 3 million) (read through search extracts, S423)',
  'https://en.wikipedia.org/wiki/1755_Lisbon_earthquake',
  'The earthquake, tsunami and fire of 1 November 1755 killed about 30,000-40,000 in Lisbon of a kingdom of almost three million, about one in a hundred. Source for S423 D7 (Portugal 1706-1777, the rung, Social welfare C).'),
 ('dzungar_genocide', 'enwiki "Dzungar genocide" (after M. Clarke 2004 and others) (read through search extracts, S423)',
  'https://en.wikipedia.org/wiki/Dzungar_genocide',
  'About 70-80 per cent of the Dzungars, some 420,000-480,000 people, were killed by war and disease during and after the Qing conquest of 1755-1757. Source for S423 D10 (the Dzungar civil war and Qing conquest 1745-1757, Social welfare D kept).'),
 ('sweden_literacy', 'enwiki "Swedish Church Law 1686"; E. Johansson, "Popular literacy in Scandinavia about 1600-1900", Historical Social Research 10:2 (1985); Springer chapter on household instruction before the school act of 1842 (read through search extracts, S423)',
  'https://en.wikipedia.org/wiki/Swedish_Church_Law_1686',
  'The Church Law of 1686 made the clergy examine every household in reading and the catechism (husforhor) and keep registers; household instruction made most Swedes able to read in the eighteenth century. Source for S423 D6 (Sweden 1718-1772, Social welfare C->B).'),
 ('tripoli_plague_1785', "Qantara.de review of Miss Tully's Narrative of a Ten Years' Residence at Tripoli in Africa (1816) (read through search extracts, S423)",
  'https://en.qantara.de/content/libya-miss-tullys-narrative-of-a-ten-year-residence-at-tripoli-in-africa',
  "In the plague of 1785 a quarter of Tripoli's 14,000 inhabitants died within two months, after the famine of 1784. Source for S423 D10 (Karamanli Tripolitania 1745-1793, Social welfare D->C, a toll measured in the capital)."),
]
RUNGS = {'P00621-10', 'P00528-12', 'P00831-09', 'P00780-10', 'P00847-07'}
ANCHORS = set()                        # no anchor has its mid-year in 1740-1769
RUNGTXT = ('first set, all six dimensions read against the E08 rungs (Qing 1683-1735 and 1735-1796, France under Louis XIV, Britain 1707-1763, '
           'the Dutch 1648-1713, Russia under Peter I, Edo 1651-1716, Prussia 1740-1772, the Ottomans 1703-1789, the Marathas 1749-1761, '
           'Portugal 1706-1777, Dahomey, Ahom 1682-1769).')
RUNGTXT_ZH = '第一组，六项维度均对照E08阶梯判读。'
LONGSET = {'P00653-02', 'P00704-05', 'P00760-02'}      # each has its "Long phase:" note already
LONGNOTE = {}
GOVNOTE = {'P00847-07': RS['marG']}
RULES.update({})
OVR = lambda e, z: ('D', e, z, 'D1', 'overrun')
PAT = lambda e, z: ('D', e, z, 'D1', 'patron')
PEER = lambda e, z: ('B', e, z, 'D1', 'peer')
G31T = lambda e, z: ('C', e, z, 'D4', 'g31')

# ================================================================ FIRST SET (60 phases; no anchor in the scope)
FIRST = {}
# ---- Central Asia
P('P00883-04', '0 0 0 0 0', 'Tests ordinary: a council of Durrani chiefs and fiefs for service; the Punjab lost to the Sikhs by 1765 lay at the edge.',
  '五项皆属一般：杜兰尼诸酋议事，以封地酬功；1765年前旁遮普失于锡克人，在边缘。', {
  'econ': ('C', 'Plunder from India is booty, not productivity; the caravan trade of Kandahar and Kabul ordinary (§4.1 C).', '掠自印度之财属战利，非生产；坎大哈与喀布尔之商队贸易一般（§4.1 C）。', 'D2', 'booty'),
  'mil': ('A', "Sacked Delhi (1757) and broke the Marathas at Panipat (1761), one of the century's largest battles: with Qing and Russia among the strongest.", '劫德里（1757年），于帕尼帕特大破马拉塔（1761年），为本世纪最大会战之一：与清、俄同列最强。', 'D1', 'cmp'),
  'cult': ('B', "Ahmad Shah's own Pashto poems and the Kandahar court: one court's letters (A test, 3).", '艾哈迈德沙自作之普什图诗与坎大哈宫廷：一廷之文学（A的检验第3项）。', 'D3', 'court'),
  'tech': G31T('Matchlocks and camel-borne swivel guns are Military (G3.1); the rest in common use; no technique of its own recorded.', '火绳枪与驼载回旋炮属军事（G3.1）；余皆通行；未见自身之技术。')})
# ---- Central Europe
P('P00726-12', '0 + 0 0 +', "Administration: Haugwitz's Directorium (1749) and the Theresian cadastre; Integration: Hungary held by the Diet of 1741, Lombardy and the Netherlands kept.",
  '行政：豪格维茨总署（1749年）与特蕾西亚土地册；整合：1741年议会保匈牙利，伦巴第、尼德兰皆存。', {
  'cult': ('A', "Gluck's reform opera (Orfeo, 1762) and Haydn's symphonies and quartets, taken up from Paris to London: with France and Britain a leading centre.", '格鲁克之改革歌剧（1762年）与海顿之交响曲、四重奏，巴黎至伦敦皆采用：与法、英同为领先中心。', 'D3', 'cmp'),
  'soc': ('C', 'The famine of 1770-1772 killed about a tenth of Bohemia, a small share of the monarchy; the school ordinance (1774) came late.', '1770—1772年饥荒致波希米亚约十分之一人口死亡，占全君主国甚小；学校令（1774年）在后。', 'D6', 'bohf')}, ('bohemia_famine_1771',))
P('P00780-10', '+ + + 0 +', "Order: no revolt; Administration: the General Directory and cantons; Law: Cocceji's courts (1747-1755); Integration: Silesia and East Frisia held.",
  '秩序：无乱；行政：总执行局、征兵区；法令：科克采伊之司法改革；整合：西里西亚、东弗里斯兰皆固。', {
  'econ': ('B', 'Silesian linen and the canals and colonisation of the Oder marshes: above the ordinary, below Britain and the Dutch (the rung).', '西里西亚亚麻布与奥得河沼泽之运河与垦殖：高于一般，不及英、荷（阶梯）。', 'D7', 'rungE8'),
  'mil': ('A', "Held off Austria, France and Russia in the Seven Years' War (1756-1763): with Britain and Russia the strongest arms of its age.", '七年战争（1756—1763年）中独抗奥、法、俄：与英、俄同为当世最强。', 'D1', 'cmp'),
  'cult': ('B', "Sanssouci, the Berlin Academy under Maupertuis and Frederick's French letters: one court's works (A test, 3; the rung).", '无忧宫、莫佩尔蒂主持之柏林科学院与腓特烈之法文著述：一廷之作（A的检验第3项；阶梯）。', 'D7', 'rungE8'),
  'soc': ('D', "The Seven Years' War cost Prussia about a tenth of its people and the phase ran on to 1772 (G9.2); the school code (1763).", '七年战争致普鲁士约十分之一人口损失，阶段延续至1772年（G9.2）；另有乡村学校令（1763年）。', 'D6', 'prusD')}, ('prussia_syw_losses',))
P('P00823-10', '0 0 + 0 0', "Law: Kreittmayr's codes (1751-1756); the other tests ordinary: one strong test (G8.3).",
  '法令：克赖特迈尔诸法典（1751—1756年）；余项一般：仅一项为强（G8.3）。', {
  'mil': ('C', 'Neutral after the peace of Füssen (1745); no invasion until the war of 1778: held its own (§4.2 C).', '富森和约（1745年）后中立；至1778年之战未遭入侵：守土（§4.2 C）。', 'D1', 'noD')})
P('P00852-02', '0 0 0 0 0', 'Tests ordinary: a privy council governed for the absent king; no revolt or broken succession recorded.',
  '五项皆属一般：枢密院代远在之国王理政；未见叛乱或继承破裂。', {
  'cult': ('B', 'Göttingen University (1734), a leading academy of Enlightenment learning: one university (A test, 3).', '哥廷根大学（1734年），启蒙学术之重镇：一校而已（A的检验第3项）。', 'D3', 'one')})
P('P01430-08', '0 0 0 0 -', 'Integration weak: thirteen cantons and their subject lands without a common administration; the other tests ordinary.',
  '整合为弱：十三州及其属地无共同行政；余项一般。', {
  'econ': ('B', 'Watchmaking and cotton spinning and printing in Zurich, Basel and the Jura: above the ordinary, below Britain and the Dutch.', '苏黎世、巴塞尔与汝拉之钟表制造与棉纺、印花：高于一般，不及英、荷。', 'D2', 'row'),
  'cult': ('B', "Haller's poem Die Alpen and Bodmer's Zurich circle: a regional centre of letters; the Bernoullis' mathematics is Technology (G3.1).", '哈勒之诗《阿尔卑斯山》与博德默之苏黎世文社：区域文学中心；伯努利家族之数学计入科技（G3.1）。', 'D3', 'sciT'),
  'tech': ('B', "Daniel Bernoulli's Hydrodynamica (1738) and Jura watchmaking: science and craft above the ordinary (§4.4 B).", '丹尼尔·伯努利之《流体力学》（1738年）与汝拉钟表：科学与工艺高于一般（§4.4 B）。', 'D4', 'fact'),
  'soc': ('B', "Parish schools of the Protestant cantons taught most children to read; Pestalozzi's work came late (G4.1).", '新教诸州教区学校使多数儿童识字；裴斯泰洛齐之事业在后（G4.1）。', 'D6', 'fact')})
P('P02053-04', '0 0 0 0 0', "Tests ordinary: electors chosen by the chapter; Joseph Clemens's exile under the imperial ban (1702-1714) did not break the state.",
  '五项皆属一般：选侯由教士团推选；约瑟夫·克莱门斯遭帝国禁令流亡（1702—1714年）未使国家破裂。', {
  'mil': PAT('Occupied by the allies under the imperial ban (1702-1714) and kept by the Empire and France in turn (§4.2 D: patron named).', '帝国禁令期间为盟军所占（1702—1714年），先后赖帝国与法国保全（§4.2 D：写明庇护者）。'),
  'cult': ('B', "The Brühl palaces and the Bonn court music in which the young Beethoven grew up: one court's works (A test, 3).", '布吕尔诸宫与波恩宫廷音乐（少年贝多芬成长于此）：一廷之作（A的检验第3项）。', 'D3', 'court')})
P('P02055-06', '0 0 0 0 0', "Tests ordinary: Charles Theodore's court at Mannheim governed the Palatinate and Jülich-Berg; no revolt or broken succession.",
  '五项皆属一般：卡尔·特奥多尔之曼海姆宫廷治普法尔茨与于利希-贝格；无乱，继承未断。', {
  'mil': PAT("A small army; the electorate relied on France and the Empire's alliances in the wars of 1741-1763 (§4.2 D: patron named).", '军力薄弱；1741—1763年诸战中赖法国与帝国同盟（§4.2 D：写明庇护者）。'),
  'cult': ('B', "The Mannheim orchestra and its symphonists and the Mannheim academy: one court's school (A test, 3).", '曼海姆乐团及其交响曲作曲家与曼海姆学院：一廷之流派（A的检验第3项）。', 'D3', 'court')})
P('P02056-03', '0 0 0 0 0', 'Tests ordinary: the Mediation of 1738 settled the councils; the disputes of 1762-1768 did not break the state.',
  '五项皆属一般：1738年调停议定诸议会；1762—1768年之争未使国家破裂。', {
  'econ': ('B', "Watchmaking employed a third of the men and its bankers lent to France: one city's trade and finance (A test, 3).", '钟表业雇男丁三分之一，银行家放贷于法国：一城之商业与金融（A的检验第3项）。', 'D2', 'one'),
  'mil': ('C', 'Walls and militia under the guarantee of France, Bern and Zurich; the troops of 1782 came at the end (G3.1, G4.1).', '城墙与民兵，在法国、伯尔尼与苏黎世保证之下；1782年外军在阶段末（G3.1、G4.1）。', 'D1', 'civ'),
  'cult': ('B', "Rousseau, a citizen, wrote in France and his books were burned at Geneva; Voltaire's Ferney lay in France (G3): a regional centre.", '卢梭虽为公民，著述于法国，其书在日内瓦遭焚；伏尔泰之费尔奈在法国（G3）：区域中心。', 'D3', 'g3'),
  'tech': ('B', "Saussure's Alpine geology and instruments and Genevan watch movements: science and craft above the ordinary (§4.4 B).", '索绪尔之阿尔卑斯地质与仪器及日内瓦表芯：科学与工艺高于一般（§4.4 B）。', 'D4', 'fact'),
  'soc': ('B', "The Calvinist city's schools taught most citizens to read and the Hôpital général cared for the poor (§4.6 B).", '加尔文城之学校使多数公民识字，总医院济贫（§4.6 B）。', 'D6', 'fact')})
# ---- East Africa
P('P00792-06', '- 0 0 - -', 'Order weak: war among four principalities; Succession weak: rival kings; Integration weak: the kingdom divided.',
  '秩序为弱：四邦交战；更替为弱：诸王并立；整合为弱：王国分裂。', {
  'mil': ('C', 'War among the four principalities is civil strife, read under Governance (G3.1); no outside invader recorded.', '四邦交战属内乱，于治理中判读（G3.1）；未见外敌入侵。', 'D1', 'civ')})
P('P00851-04', '0 0 0 - -', 'Succession weak: the royal line split with short reigns; Integration weak: Marovoay and Majunga apart; no civil war over most of the land.',
  '更替为弱：王系分裂，在位短促；整合为弱：马罗沃艾与马任加分立；大部地区未见内战。')
P('P02358-02', '0 0 0 - 0', 'Succession weak: contested reigns; the other tests ordinary.', '更替为弱：王位相争；余项一般。', {
  'tech': G31T('Coral-stone mosques and houses are Culture and dhows are in common use (G3.1): the ordinary toolkit of its age.', '珊瑚石清真寺与宅第属文化，独桅帆船为通行之器（G3.1）：当世通行技术。')})
P('P02359-01', '0 0 0 0 0', 'Tests ordinary: the mugabe ruled with Hima chiefs; no revolt or broken succession recorded.',
  '五项皆属一般：穆加贝与希马诸酋共治；未见叛乱或继承破裂。', {
  'soc': ('C', 'Clientship binding cultivators to herders is bondage before 1800: it counts against B and A only (G9.1).', '耕者依附牧者之庇护关系属1800年前之人身依附：仅为评B、A之减分（G9.1）。', 'D6', 'bond')})
# ---- East Asia
P('P00681-08', '0 + + 0 0', 'Administration: the equal-service law (1750) recast the military-cloth levy; Law: the Sok daejeon (1746) and Daejeon tongpyeon (1785).',
  '行政：均役法（1750年）改革军布征收；法令：《续大典》（1746年）与《大典通编》（1785年）。', {
  'tech': G31T("Hwaseong (1796), built with Jeong Yak-yong's cranes, is a fortress and came at the end (G3.1, G4.1); crafts in common use.", '华城（1796年）用丁若镛之起重机筑成，属城塞且在阶段末（G3.1、G4.1）；工艺皆通行。')})
P('P00816-05', '+ + + + +', 'Order: no war or rising of note; Administration: the census of 1721; Law: the Kujikata osadamegaki (1742); Succession by rule; Integration: alternate attendance.',
  '秩序：无战乱；行政：1721年户口调查；法令：《公事方御定书》；更替依制；整合：参勤交代。', {
  'econ': ('A', "The Dōjima rice futures (1730), Osaka's merchant houses and Edo of a million: with Britain and Qing a leading economy of its age.", '堂岛米期货（1730年）、大坂商家与百万之江户：与英、清同为当世领先经济。', 'D2', 'large'),
  'tech': ('C', 'Rangaku translated European anatomy (1774) and sweet potatoes were spread: received learning and crops (G3.1).', '兰学译欧洲解剖学（1774年），推广甘薯：所受之学与作物（G3.1）。', 'D4', 'adopt'),
  'soc': ('B', "Temple schools spread reading and Yoshimune's granaries and free clinic (1722) gave relief; the Tenmei famine came at the end.", '寺子屋普及读写，吉宗之仓储与小石川养生所（1722年）施救；天明饥荒在阶段末。', 'D6', 'livup')})
P('P00831-09', '+ + + + +', 'Order: no revolt of note before 1774; Administration: the Grand Council; Law: the Qing code; Succession by rule; Integration: Xinjiang and Tibet held.',
  '秩序：1774年前无重大叛乱；行政：军机处；法令：大清律例；更替依制；整合：新疆、西藏皆固。', {
  'econ': ('A', "The Yangzi and Canton markets that drew the world's silver and a population passing 300 million: with Britain the leading economy.", '长江与广州之市场吸纳世界白银，人口逾三亿：与英国同为领先经济。', 'D2', 'cmp'),
  'mil': ('A', 'The Ten Great Campaigns took Dzungaria and Altishahr (1755-1759), though Burma and Vietnam failed: with Russia and Britain the strongest.', '十全武功平准噶尔与回部（1755—1759年），缅甸、越南之役失利：与俄、英同为最强。', 'D1', 'cmp'),
  'cult': ('A', 'The Siku quanshu, evidential scholarship and Dream of the Red Chamber, read from Korea to Vietnam: with France and Britain a world centre.', '《四库全书》、考据学与《红楼梦》，朝鲜至越南皆读：与法、英同为世界文化中心。', 'D3', 'cmp'),
  'tech': ('B', "Porcelain and silk manufacture and the Qianlong atlas: manufacture above the ordinary, behind Europe's new science (the rung).", '瓷器与丝织及乾隆舆图：制造高于一般，落后于欧洲新科学（阶梯）。', 'D7', 'rungE8'),
  'soc': ('B', 'Ever-normal granaries, regular relief and tax remissions under Qianlong: above the ordinary, though living standards did not rise (§4.6 B).', '常平仓、常规赈济与乾隆蠲免钱粮：高于一般，惟生活水平未升（§4.6 B）。', 'D6', 'fact')}, ('qing_granaries',))
# ---- Eastern Europe
P('P00600-07', '0 + 0 - +', 'Administration: the Senate and the provincial reform (1775); Integration: Ukraine and the Baltic held; Succession weak: the palace coups of 1741 and 1762.',
  '行政：枢密院与1775年省制改革；整合：乌克兰、波罗的海皆固；更替为弱：1741、1762年政变。', {
  'econ': ('B', "Urals iron, the world's largest output by mid-century, and grain from the south: one export, B at most (S416 D5).", '乌拉尔之铁至世纪中叶产量居世界之首，兼南方谷物：单一出口至多为B（S416 D5）。', 'D2', 'oneres'),
  'mil': ('A', 'Beat Prussia at Kunersdorf (1759), took Berlin (1760) and won Kagul and Chesma (1770): with Britain and Qing the strongest.', '1759年胜普鲁士于库讷斯多夫，1760年入柏林，1770年胜于卡古尔与切什梅：与英、清同列最强。', 'D1', 'cmp')})
# ---- North Africa
P('P01416-03', '0 0 0 0 0', "Tests ordinary: deys chosen by the janissary divan, several murdered before Muhammad ben Osman's long reign (1766-1791).",
  '五项皆属一般：德伊由禁卫军议会推举，穆罕默德·本·奥斯曼长期在位（1766—1791年）前数人遇害。', {
  'econ': ('C', 'Tribute from European states is Military (G3.1); grain exports to Marseille ordinary (§4.1 C).', '欧洲诸国之贡金属军事（G3.1）；输往马赛之谷物一般（§4.1 C）。', 'D2', 'conq'),
  'cult': ('C', 'Mosques and palaces of Algiers in the common Ottoman forms; no work of its own beyond them.', '阿尔及尔之清真寺与宫殿循奥斯曼通行之式；别无自身之作。', 'D3', 'row')})
# ---- Northern Europe
P('P00409-20', '+ + + 0 +', 'Order: no revolt; Administration: the colleges (V-Dem capacity 92nd percentile); Law: Danske Lov; Integration: Norway and the duchies held.',
  '秩序：无乱；行政：诸院（V-Dem能力第92百分位）；法令：《丹麦法典》；整合：挪威与诸公国皆固。')
P('P00432-16', '0 + + 0 0', 'Administration: the Tabellverket, the first national population returns (1749); Law: the Code of 1734; the other tests ordinary.',
  '行政：人口统计局（1749年），首创全国人口统计；法令：1734年法典；余项一般。', {
  'cult': ('B', "Dalin's prose and Bellman's early songs, read within Sweden; Linnaeus and Celsius are science, credited under Technology (G3.1).", '达林之散文与贝尔曼早期歌谣，读者限于瑞典；林奈与摄尔修斯属科学，计入科技（G3.1）。', 'D3', 'sciT'),
  'tech': ('B', "Linnaeus's classification (1735), adopted worldwide, and Celsius's scale beside Swedish bar iron: science above the ordinary (§4.4 B).", '林奈之分类法（1735年）通行世界，摄尔修斯温标与瑞典条铁：科学高于一般（§4.4 B）。', 'D4', 'sciB'),
  'soc': ('B', 'Household examinations under the Church Law of 1686 taught most Swedes to read: a livelihood fact of the whole phase (G9.3).', '依1686年教会法之家庭考问使多数瑞典人识字：贯穿本阶段之生计事实（G9.3）。', 'D6', 'livup')}, ('sweden_literacy',))
# ---- Southern Africa
P('P00844-05', '0 0 0 0 0', "Tests ordinary: the mambo with the dale council; the tributary chiefs' shifting loyalty lies outside its own lands (G8.1).",
  '五项皆属一般：曼博与达莱议事会；属邦诸酋之向背在自有领土之外（G8.1）。', {
  'econ': ('B', 'Gold of the plateau sold at the Zumbo fair and cattle loans: the richest state of the Zimbabwe plateau (§4.1 B).', '高原之金售于宗博集市，兼以牛只借贷：津巴布韦高原最富之国（§4.1 B）。', 'D2', 'lead'),
  'tech': G31T('Mortarless stone walling is building, credited under Culture (G3.1), and an older craft of the plateau: the ordinary toolkit.', '干砌石墙属建筑，计入文化（G3.1），且为高原旧有之艺：通行技术。')})
# ---- South America
P('P02417-01', '- 0 0 - 0', "Order weak: Coffij's and Accabre's men fought each other; Succession weak: Coffij's death (1763) and a rival leader.",
  '秩序为弱：科菲与阿卡布雷之众相攻；更替为弱：科菲之死（1763年）与对立首领。', {
  'soc': ('C', 'A year of war in the captured plantations; freedom from slavery is a status, not a measured livelihood (G9, G10).', '据种植园作战一年；脱离奴役为身份，非可衡量之生计（G9、G10）。', 'D6', 'lab')})
# ---- South Asia
P('P00847-07', '0 + 0 0 0', "Administration: the Peshwa's daftar of revenue records; Integration ordinary: Scindia, Holkar and the Bhonsles held their own lands; one strong test.",
  '行政：佩什瓦档案处存田赋簿籍；整合一般：辛迪亚、霍尔卡与本斯勒各据其地；仅一项为强。', {
  'mil': ('A', 'Raised chauth across most of India and reached Attock (1758); Panipat (1761) came at the end: with Qing and Russia among the strongest.', '征税遍及印度大半，兵抵阿托克（1758年）；帕尼帕特（1761年）在阶段末：与清、俄同列最强。', 'D1', 'cmp')})
P('P00892-09', '0 + 0 0 0', 'Administration: standing companies paid by land assignments and the trade of the passes controlled; the other tests ordinary.',
  '行政：常备连队以授地供养，控制山口贸易；余项一般。', {
  'mil': PEER('Standing gulma companies took Nuwakot (1744), blockaded the valley and took Kathmandu (1768): first among its neighbours (A test, 2).', '常备连队取努瓦科特（1744年），封锁河谷，取加德满都（1768年）：称雄邻近（A的检验第2项）。'),
  'tech': G31T('Muskets from Banaras and companies on the European model are Military and received (G3.1): the ordinary toolkit.', '购自贝拿勒斯之火枪与仿欧式连队属军事且为外来（G3.1）：通行技术。')})
P('P01386-06', '- 0 0 - 0', "Order weak: the nobles' revolt; Succession weak: Jaya Prakash deposed and restored (1746-1750).",
  '秩序为弱：贵族叛乱；更替为弱：贾亚·普拉卡什被废又复位（1746—1750年）。', {
  'econ': ('C', 'The Gorkha blockade (1757-1768) cut the trade of its last decade; graded on most of its years (G4.1).', '廓尔喀之封锁（1757—1768年）断其末十年之贸易；按大部分年份评分（G4.1）。', 'D2', 'most'),
  'tech': G31T('Newar metal-casting, brick and woodcarving are art and building, credited under Culture (G3.1): the ordinary toolkit.', '尼瓦尔铸金、砖作与木雕属艺术与建筑，计入文化（G3.1）：通行技术。')})
P('P01388-03', '- 0 0 - 0', "Order weak: the kajis' feuds; Succession weak: the kajis made and unmade kings.",
  '秩序为弱：诸卡吉相争；更替为弱：诸卡吉废立国王。', {
  'tech': G31T("Newar metal-casting, brick and woodcarving are the city's art and building, credited under Culture (G3.1).", '尼瓦尔铸金、砖作与木雕为本城之艺术与建筑，计入文化（G3.1）。')})
P('P01390-09', '+ + 0 0 +', 'Order: the Ettuveetil nobles broken and no revolt after; Administration: revenue departments and a land survey; Integration: the annexed kingdoms held.',
  '秩序：八家贵族既平，此后无乱；行政：税务诸司与土地丈量；整合：所并诸国皆固。', {
  'mil': PEER('Beat the Dutch at Colachel (1741) and annexed its neighbours with a drilled army: first among its neighbours (A test, 2).', '科拉切尔败荷兰（1741年），以操练之军兼并邻邦：称雄邻近（A的检验第2项）。'),
  'tech': G31T('European drill and artillery under De Lannoy are Military and received (G3.1): the ordinary toolkit of its age.', '德兰诺伊所授欧式操练与火炮属军事且为外来（G3.1）：当世通行技术。')})
P('P01760-02', '- 0 0 - 0', 'Order and Succession weak: rapid successions by fratricide and wars between the Kator and Khushwaqt lines.',
  '秩序与更替为弱：兄弟相残，迭相继位，卡托尔与胡什瓦克特两系交战。', {
  'econ': ('C', 'Valley farming and herding with the slave and caravan trade: small or poor is not a breakdown (G2, §4.1 D).', '河谷农牧兼奴隶与商队贸易：狭小贫瘠不等于崩坏（G2、§4.1 D）。', 'D2', 'size'),
  'mil': OVR('Invaded by Badakhshan (1751) and its throne taken by Kashgari-backed claimants (§4.2 D: invaders named).', '为巴达赫尚所侵（1751年），王位为喀什噶尔所扶之争位者所夺（§4.2 D：写明入侵者）。'),
  'soc': ('C', 'Slave raiding and the sale of captives count against B and A before 1800, not as D (G9.1); no famine toll recorded.', '掠卖人口于1800年前仅为评B、A之减分，不构成D（G9.1）；未见饥荒死亡之记载。', 'D6', 'bond')})
# ---- Southern Europe
P('P00528-12', '0 + 0 0 +', "Administration: Pombal's Royal Treasury (1761) and trading companies; Integration: Brazil and Minas held; the Távora trial (1759) a single purge.",
  '行政：庞巴尔之王室财政部（1761年）与贸易公司；整合：巴西皆固；塔沃拉案（1759年）仅一次清洗。', {
  'econ': ('B', "Brazilian gold and diamonds passed through Lisbon to Britain; Pombal's companies came late: one resource (S416 D5; the rung).", '巴西金与钻石经里斯本流入英国；庞巴尔之公司在后：单一资源（S416 D5；阶梯）。', 'D7', 'oneres'),
  'soc': ('C', 'The Lisbon earthquake (1755) killed 30,000-40,000 of some three million, about one in a hundred (G9.2: B at most).', '里斯本地震（1755年）致三四万人死亡，约占三百万人口百分之一（G9.2：至多B）。', 'D6', 'lisb')}, ('lisbon_1755',))
P('P00615-05', '0 0 0 0 0', "Tests ordinary: the captains regent and a council co-opting its members; Alberoni's occupation (1739-1740) came before the phase.",
  '五项皆属一般：执政官与自行增补之议会；阿尔贝罗尼之占领（1739—1740年）在本阶段前。', {
  'mil': PAT("A militia; its independence restored by the pope (1740) and kept under the Papal States' protection (§4.2 D: patron named).", '民兵而已；独立由教皇恢复（1740年），赖教皇国保护存续（§4.2 D：写明庇护者）。')})
P('P00702-03', '+ + + 0 0', 'Order: no revolt; Administration: the cadastre (1731) and intendants; Law: the Royal Constitutions (1723, 1729, 1770).',
  '秩序：无乱；行政：土地册（1731年）与总监；法令：《王国法典》（1723、1729、1770年）。')
P('P00788-10', '0 0 0 0 0', "Tests ordinary: Richecourt's regency council for an absent grand duke; no revolt or broken succession.",
  '五项皆属一般：里什古尔之摄政会代远在之大公理政；无乱，继承未断。', {
  'mil': PAT('No army of weight; held for the Habsburg grand duke by Austrian garrisons (§4.2 D: patron named).', '无足轻重之军；赖奥地利驻军为哈布斯堡大公守之（§4.2 D：写明庇护者）。')})
P('P00793-11', '0 + 0 0 0', "Administration: Du Tillot's reforms of the fisc and of Church lands; the other tests ordinary: one strong test (G8.3).",
  '行政：杜蒂洛改革财政与教产；余项一般：仅一项为强（G8.3）。', {
  'mil': PAT('No army of weight; the duchy given by the peace of 1748 and kept by France and Spain (§4.2 D: patron named).', '无足轻重之军；1748年和约所予，赖法、西保全（§4.2 D：写明庇护者）。'),
  'cult': ('B', "Du Tillot's court drew Condillac as the prince's tutor: one court's Enlightenment (A test, 3).", '杜蒂洛之宫廷延孔狄亚克为王子师：一廷之启蒙（A的检验第3项）。', 'D3', 'court')})
P('P00854-04', '- 0 0 0 -', 'Order weak: blood feuds among the clans; Integration weak: the tribes outside the bishops\' reach; an impostor tsar (1767-1773).',
  '秩序为弱：诸氏族血仇；整合为弱：诸部不受主教节制；冒名沙皇（1767—1773年）。', {
  'econ': ('C', 'Pastoral and subsistence farming in the mountains: small or poor is not a breakdown (G2, §4.1 D).', '山地畜牧与自给农耕：狭小贫瘠不等于崩坏（G2、§4.1 D）。', 'D2', 'size'),
  'cult': ('C', "Vasilije's History of Montenegro (1754) and the Cetinje monastery: letters in the common Orthodox forms.", '瓦西里耶之《黑山史》（1754年）与采蒂涅修道院：文字循东正教通行之式。', 'D3', 'fact'),
  'tech': ('C', 'Mountain farming, arms and stone houses in common use: not clearly behind its age (§4.4 D needs more).', '山地农耕、兵器与石屋皆通行：未明显落后于当世（§4.4之D须更甚）。', 'D4', 'def'),
  'soc': ('C', 'Blood feuds and poverty are named; no famine or toll of a tenth recorded (G9.3).', '写明血仇与贫困；未见饥荒或十分之一之死亡（G9.3）。', 'D6', 'livd')})
P('P00870-01', '0 + 0 0 0', "Administration: Bogino's reforms (1759-1773), the reopened universities and grain banks; the other tests ordinary.",
  '行政：博吉诺之改革（1759—1773年），重开大学，设谷仓；余项一般。', {
  'econ': ('C', 'A poor island of herding and feudal estates: small or poor is not a breakdown (G2, §4.1 D).', '畜牧与封建庄园之贫岛：狭小贫瘠不等于崩坏（G2、§4.1 D）。', 'D2', 'size'),
  'soc': ('C', 'Feudal dues are named and the revolt of 1793-1796 came at the end (G4.1); no famine toll of a tenth recorded.', '写明封建赋役，1793—1796年之乱在阶段末（G4.1）；未见十分之一之饥荒死亡。', 'D6', 'livd')})
P('P00877-04', '0 + 0 0 0', "Administration: Tanucci's reforms and the catasto onciario (1741); the other tests ordinary: one strong test (G8.3).",
  '行政：塔努奇之改革与盎司土地册（1741年）；余项一般：仅一项为强（G8.3）。')
P('P02217-07', '0 + 0 0 0', "Administration: the Theresian cadastre (1760) and Firmian's government; the other tests ordinary: one strong test (G8.3).",
  '行政：特蕾西亚土地册（1760年）与菲尔米安之治；余项一般：仅一项为强（G8.3）。', {
  'mil': PAT('No army of its own; held as a Habsburg province by Austrian troops (§4.2 D: patron named).', '无自有之军；为哈布斯堡之省，赖奥军镇守（§4.2 D：写明庇护者）。'),
  'cult': ('B', "Beccaria's On Crimes and Punishments (1764), read across Europe, with Verri and Parini: one city's circle (A test, 3).", '贝卡里亚之《论犯罪与刑罚》（1764年）传遍欧洲，兼韦里与帕里尼：一城之文社（A的检验第3项）。', 'D3', 'one')})
# ---- Southeast Asia
P('P00655-13', '0 0 0 - 0', "Succession weak: the princes' war of 1733 and Uthumphon's abdication for Ekkathat (1758); the other tests ordinary until the invasions.",
  '更替为弱：1733年诸王子之争与乌通蓬让位于厄伽陀（1758年）；入侵前余项一般。', {
  'mil': ('C', 'The Burmese invasions of 1759-1760 and 1765-1767 came in its last years (G4.1); it held its own before them.', '缅军1759—1760年与1765—1767年之入侵在末年（G4.1）；此前守土。', 'D1', 'most'),
  'cult': ('B', "Borommakot's Sangha revival and the monks sent to restore ordination in Kandy (1753): one court's revival (A test, 3).", '波隆摩谷之僧团复兴，遣僧赴康提恢复戒统（1753年）：一廷之复兴（A的检验第3项）。', 'D3', 'one'),
  'tech': G31T('Foreign gunners, cast cannon and brick forts are Military (G3.1): the ordinary toolkit of its age.', '外籍炮手、铸炮与砖堡属军事（G3.1）：当世通行技术。')})
P('P00755-07', '0 0 0 0 -', 'Integration weak: the uleebalang chiefs ruled their own districts; rival sultans did not split the state for long.',
  '整合为弱：诸乌勒巴朗各治其地；对立苏丹未久分国家。', {
  'mil': ('C', 'Civil wars between rival sultans are Governance (G3.1); no outside invader recorded: held its own.', '对立苏丹之内战属治理（G3.1）；未见外敌入侵：守土。', 'D1', 'civ')})
P('P00781-08', '0 0 0 - 0', "Succession weak: Tamjidillah's house displaced the rightful line with VOC backing; the other tests ordinary.",
  '更替为弱：塔姆吉迪拉之系借荷兰东印度公司之力取代正系；余项一般。')
P('P00785-03', '0 0 0 0 0', 'Tests ordinary: the sultans reigned and the Bugis viceroys ruled by the oath of 1722; no revolt or broken succession.',
  '五项皆属一般：苏丹在位，布吉斯副王依1722年盟誓理政；无乱，继承未断。', {
  'cult': ('C', "Malay court letters in the common forms; Riau's literary flowering came in the next century (G4.2).", '马来宫廷文学循通行之式；廖内之文学兴盛在下一世纪（G4.2）。', 'D3', 'g42')})
P('P00887-04', '+ 0 0 0 +', 'Order: Alaungpaya reunited the kingdom and put down the Mon; Integration: Lower Burma held after Pegu (1757); the rest ordinary.',
  '秩序：雍籍牙统一王国，平孟人；整合：取勃固（1757年）后下缅甸皆固；余项一般。', {
  'mil': PEER('Reunified Burma, took Pegu (1757) and invaded Manipur and Siam (1760): first among its neighbours (A test, 2).', '统一缅甸，取勃固（1757年），侵曼尼普尔与暹罗（1760年）：称雄邻近（A的检验第2项）。'),
  'tech': G31T('Portuguese and Indian gunners, cast cannon and forts are Military (G3.1): the ordinary toolkit of its age.', '葡萄牙与印度炮手、铸炮与城堡属军事（G3.1）：当世通行技术。')})
# ---- West Africa
P('P00542-10', '+ 0 0 + 0', 'Order: the civil war ended under Akenzua II; Succession: obas succeeded by primogeniture, Akengbuda reigning 54 years.',
  '秩序：阿肯祖阿二世时内战平息；更替：奥巴依长子继承，阿肯布达在位五十四年。', {
  'econ': ('C', "Akenzua's wealth from the European trade is one court's; the Benin river trade ordinary (§4.1 C).", '阿肯祖阿得自欧洲贸易之财属一廷；贝宁河贸易一般（§4.1 C）。', 'D2', 'one')})
P('P00806-06', '0 0 - - 0', "Law weak: Bashorun Gaha's tyranny; Succession weak: alaafins forced to suicide; order held, Dahomey tributary.",
  '法令为弱：巴肖伦·加哈之暴政；更替为弱：阿拉芬被迫自尽；秩序尚存，达荷美称臣。', {
  'econ': ('B', "Markets of Oyo-Ile and the slave trade through Porto-Novo: above the ordinary; Dahomey's tribute is Military (G3.1).", '奥约-伊莱之市场与经波多诺伏之奴隶贸易：高于一般；达荷美之贡属军事（G3.1）。', 'D2', 'conq'),
  'mil': PEER('Eleven cavalry invasions made Dahomey tributary (1726-1748): first among its neighbours (A test, 2).', '十一次骑兵入侵使达荷美称臣（1726—1748年）：称雄邻近（A的检验第2项）。')})
P('P00829-04', '0 0 0 0 0', 'Tests ordinary: the Massassi held the army and a fixed capital; no revolt or broken succession recorded.',
  '五项皆属一般：马萨西掌军，定都一处；未见叛乱或继承破裂。', {
  'mil': PEER('Made Diarra and Khasso pay tribute and raided to the Senegal: first among its neighbours (A test, 2).', '使迪亚拉与卡索纳贡，掠至塞内加尔河：称雄邻近（A的检验第2项）。')})
P('P00857-01', '0 + 0 0 +', "Administration: Opoku Ware's treasury and appointed officials; Integration: Bono, Akyem and eastern Gonja made provinces.",
  '行政：奥波库·瓦雷之国库与委任官员；整合：博诺、阿基姆与东贡贾划为行省。', {
  'mil': PEER('Conquered Bono (1723), Akyem (1742) and eastern Gonja: first among its neighbours (A test, 2).', '征服博诺（1723年）、阿基姆（1742年）与东贡贾：称雄邻近（A的检验第2项）。')})
P('P02262-04', '0 0 0 0 0', 'Tests ordinary: sarauta officials; tribute to Bornu ended under Agwaragi; no revolt or broken succession recorded.',
  '五项皆属一般：萨劳塔官制；阿格瓦拉吉时止向博尔努纳贡；未见叛乱或继承破裂。', {
  'econ': ('B', "The chief commercial city of the Hausa, with quarters for each trading people: one city's trade (A test, 3).", '豪萨商业首城，各商族分坊而居：一城之贸易（A的检验第3项）。', 'D2', 'one'),
  'cult': ('B', 'Scholars who preferred Katsina to Timbuktu and refined Hausa letters: a regional centre of learning (§4.3 B).', '学者舍廷巴克图而就卡齐纳，豪萨文辞精雅：区域学术中心（§4.3 B）。', 'D3', 'local'),
  'soc': ('C', "Barth's praise of its manners and a city of perhaps 100,000 are not livelihood facts (G9.3).", '巴尔特赞其礼俗、城中或有十万人，皆非生计事实（G9.3）。', 'D6', 'liv')})
P('P02263-03', '0 0 0 0 0', 'Tests ordinary: a new capital at Alkalawa; no revolt or broken succession recorded.',
  '五项皆属一般：新都阿尔卡拉瓦；未见叛乱或继承破裂。', {
  'mil': PEER('Destroyed Birnin Zamfara (1762) and became the strongest of the Hausa kingdoms: first among its neighbours (A test, 2).', '毁赞法拉城（1762年），成豪萨诸国最强：称雄邻近（A的检验第2项）。')})
P('P02278-01', '0 0 0 0 0', 'Tests ordinary: kings of the Allada line; one interregnum did not break the state.',
  '五项皆属一般：阿拉达系诸王；一次空位未使国家破裂。', {
  'mil': ('C', 'Limited evidence; a tributary of Oyo, which kept Dahomey off it; no war of its own recorded.', '证据有限；奥约之属邦，赖之阻达荷美；未见自身战事之记载。', 'D1', 'def')})
P('P02310-02', '0 0 0 0 0', 'Tests ordinary: brothers succeeded in turn by custom; no civil war recorded.',
  '五项皆属一般：兄弟依俗相继；未见内战。', {
  'econ': ('C', 'Slaves and gold sold to the French posts on the Senegal: one trade, ordinary (§4.1 C).', '向塞内加尔河法国商站出售奴隶与黄金：单一贸易，一般（§4.1 C）。', 'D2', 'oneres')})
# ---- West Asia
P('P00621-10', '0 0 0 0 -', "Integration weak: ayan notables, the Baghdad mamluks and Ali Bey's Egypt ruled their own; the Patrona Halil revolt (1730) put down.",
  '整合为弱：地方显贵、巴格达马穆鲁克与阿里贝伊之埃及各自为政；帕特罗纳·哈利勒之乱（1730年）既平。')
P('P00879-01', '0 0 - 0 0', 'Law weak: confiscations and terror in the last years; order held until the revolts of 1744-1747; the other tests ordinary.',
  '法令为弱：末年之没收与恐怖；1744—1747年诸乱前秩序尚存；余项一般。', {
  'mil': ('A', 'Karnal (1739), the sack of Delhi and the conquest of Bukhara and Khiva (1740): with Qing and Russia the strongest arms of its age.', '卡尔纳尔（1739年）、劫德里、征布哈拉与希瓦（1740年）：与清、俄同为当世最强。', 'D1', 'cmp'),
  'tech': G31T('The artillery train and the Caspian and Gulf fleets are Military (G3.1): the ordinary toolkit of its age.', '炮兵辎重与里海、海湾舰队属军事（G3.1）：当世通行技术。'),
  'soc': ('C', 'Exactions, blindings and revolts are named; no famine or toll of a tenth is recorded (G9).', '写明苛敛、刺目与叛乱；未见饥荒或十分之一之死亡（G9）。', 'D6', 'rep')})
P('P00879-03', '- 0 0 - -', 'Order weak: civil war; Succession weak: Adil Shah, Ibrahim and Shahrukh in three years; Integration weak: the provinces lost.',
  '秩序为弱：内战；更替为弱：三年间阿迪勒沙、易卜拉欣与沙赫鲁赫相继；整合为弱：诸省皆失。', {
  'mil': OVR('Ahmad Shah Durrani took Herat and besieged Mashhad (1750) while the army broke up among the claimants (§4.2 D: invader named).', '艾哈迈德沙·杜兰尼取赫拉特，围马什哈德（1750年），军队分属诸争位者（§4.2 D：写明入侵者）。'),
  'soc': ('C', 'A three-year phase read on what it shows: war and exactions are named, but no toll of a tenth is recorded (G9.2).', '三年之阶段就其所见判读：写明战争与苛敛，未见十分之一之死亡（G9.2）。', 'D6', 'livd')})
P('P01411-03', '0 0 0 0 0', "Tests ordinary: Teimuraz II ruled through the great noble houses under Nader's suzerainty.",
  '五项皆属一般：泰穆拉兹二世在纳迪尔宗主之下经由诸大贵族理政。', {
  'mil': PAT("Ruled under Nader Shah's suzerainty with Persian garrisons (§4.2 D: patron named).", '处纳迪尔沙宗主之下，有波斯驻军（§4.2 D：写明宗主）。')})
P('P01968-04', '- 0 0 - 0', 'Order weak: wars among the princes and nobles; Succession weak: princes deposed by rivals before Katsia II.',
  '秩序为弱：诸侯与贵族交战；更替为弱：卡齐亚二世前诸侯屡为对手所废。', {
  'econ': ('C', 'The slave trade and raids are named; no recorded breakdown of farming or trade (§4.1 D).', '写明奴隶贸易与劫掠；未见农商崩坏之记载（§4.1 D）。', 'D2', 'row'),
  'mil': PAT('Held as a vassal of Imereti and under Ottoman pressure on the coast (§4.2 D: patron named).', '为伊梅列季之藩属，沿海受奥斯曼威压（§4.2 D：写明宗主）。')})
P('P01970-02', '0 0 0 0 0', 'Tests ordinary: hereditary princes over the nobility; no civil war recorded.',
  '五项皆属一般：世袭公爵统领贵族；未见内战。', {
  'cult': ('C', 'Churches and chronicles in the common Georgian forms; a mainly oral culture is not shown (§4.3 D).', '教堂与编年循格鲁吉亚通行之式；未见以口述为主（§4.3 D）。', 'D3', 'def')})
P('P01975-01', '0 0 0 0 0', 'Tests ordinary: a hereditary khan with his begs; no revolt or broken succession recorded.',
  '五项皆属一般：世袭汗与诸伯克；未见叛乱或继承破裂。', {
  'mil': ('C', 'No overlord or invader is named: a hereditary khanate holding its own (§4.2 D needs more).', '未写明宗主或入侵者：世袭汗国守土（§4.2之D须更甚）。', 'D1', 'noD')})
P('P01980-01', '- 0 0 0 0', "Order weak: a warlord's shifting alliances in Azerbaijan; the other tests ordinary in five years.",
  '秩序为弱：阿扎德汗于阿塞拜疆分合无常；五年之间余项一般。', {
  'cult': ('C', 'Limited evidence; Persian letters and mosques in the common forms (§4.3 D needs more).', '证据有限；波斯文学与清真寺循通行之式（§4.3之D须更甚）。', 'D3', 'def'),
  'soc': ('C', 'War and exactions are named; no famine or toll of a tenth recorded (G9.2).', '写明战争与苛敛；未见饥荒或十分之一之死亡（G9.2）。', 'D6', 'livd')})
P('P01981-01', '- 0 0 0 0', "Order weak: a warlord's shifting alliances around Urmia; the other tests ordinary in four years.",
  '秩序为弱：乌尔米耶一带分合无常；四年之间余项一般。', {
  'cult': ('C', 'Limited evidence; Persian letters and mosques in the common forms (§4.3 D needs more).', '证据有限；波斯文学与清真寺循通行之式（§4.3之D须更甚）。', 'D3', 'def')})
# ---- Western Europe
P('P00339-08', '+ 0 0 + +', 'Order: no civil war from 1715 to 1789; Succession by rule (1715, 1774); Integration: Lorraine and Corsica absorbed; Administration ordinary: chronic deficits.',
  '秩序：1715—1789年无内战；更替依制；整合：并洛林、科西嘉；行政一般：长期赤字。', {
  'econ': ('A', "Atlantic trade and Saint-Domingue's sugar made France the largest colonial trader by 1780: with Britain the leading economy of its age.", '大西洋贸易与圣多明各之糖使法国至1780年为最大殖民贸易国：与英国同为当世领先经济。', 'D2', 'cmp'),
  'cult': ('A', 'Montesquieu, Voltaire, Rousseau and the Encyclopédie, read from Lisbon to St Petersburg: with Britain the leading centre of its age.', '孟德斯鸠、伏尔泰、卢梭与《百科全书》，自里斯本至圣彼得堡皆读：与英国同为当世领先中心。', 'D3', 'cmp'),
  'tech': ('A', "The Ponts et Chaussées school (1747) and roads, Vaucanson's loom, Lavoisier and the balloon (1783): with Britain at the world frontier.", '路桥学校（1747年）与道路、沃康松之织机、拉瓦锡与气球（1783年）：与英国并居世界前沿。', 'D4', 'cmp')})

# ================================================================ THE REST (141 phases), by rule
REST = {}
Q('P00327-19', '- 0 0 - -', 'Order weak: civil wars; Succession weak: kings installed alternately by Siam and the Nguyễn; Integration weak: the delta lost.',
  '秩序为弱：内战；更替为弱：国王由暹罗与阮氏交替扶立；整合为弱：失湄公河三角洲。')
Q('P00467-06', '- 0 0 - 0', 'Order weak: the war of Ishwari and Madho Singh; Succession weak: Ishwari Singh driven to suicide (1750).',
  '秩序为弱：伊什瓦里与马多·辛格之战；更替为弱：伊什瓦里·辛格被迫自尽（1750年）。')
Q('P00660-03', '+ 0 + + 0', "Order: no revolt; Law: the republic's statutes and courts; Succession: a monthly rector chosen by rule; the rest ordinary.",
  '秩序：无乱；法令：共和国之法规与法庭；更替：每月依制选任执政；余项一般。')
Q('P00694-12', '- 0 0 - -', 'Order weak: Shamsher Gazi seized the lowlands; Succession weak: rival princes enthroned by Bengal officials; Integration weak: Udaipur lost.',
  '秩序为弱：沙姆谢尔·加齐据低地；更替为弱：孟加拉官员扶立对立王子；整合为弱：失乌代布尔。')
Q('P00758-05', '0 + 0 0 +', 'Administration: titled officials and kilolo who collected tribute; Integration: a widening ring of title-holders bound to the mwaant yav.',
  '行政：衔职官员与基洛洛征收贡赋；整合：日广之衔职者效忠于姆万特·亚夫。')
Q('P00771-09', '- 0 0 - -', 'Order weak: assassinations at court; Succession weak: child kings and a Bhutanese envoy in charge; Integration weak: northern lands lost.',
  '秩序为弱：宫廷刺杀；更替为弱：幼主在位，不丹使臣专权；整合为弱：失北方之地。')
Q('P00782-08', '- 0 0 - -', "Order weak: the wazirs' wars at Delhi; Succession weak: emperors deposed and blinded (1754, 1759); Integration weak: provinces gone to governors.",
  '秩序为弱：维齐尔于德里交战；更替为弱：皇帝被废刺目（1754、1759年）；整合为弱：诸省归总督。')
Q('P00821-06', '- 0 0 - -', "Order weak: civil war among the penlops; Succession weak: the Desi's office contested; Integration weak.",
  '秩序为弱：诸本洛内战；更替为弱：第悉之位相争；整合为弱。')
Q('P00828-03', '- 0 0 - -', 'Order weak: civil war (1745-1755); Succession weak: usurpations and murders among the princes; Integration weak: the tribes went over to the Qing.',
  '秩序为弱：内战（1745—1755年）；更替为弱：诸王子篡弑相继；整合为弱：诸部降清。')
Q('P00843-02', '+ 0 0 + 0', 'Order: no revolt of note; Succession: long reigns passed by rule from Mahmud Badaruddin I; the rest ordinary.',
  '秩序：无重大叛乱；更替：自马哈茂德·巴达鲁丁一世以来依制传位；余项一般。')
Q('P00848-02', '- 0 0 - 0', 'Order weak: the succession war; Succession weak: five rulers in three years and a usurpation.',
  '秩序为弱：继承战争；更替为弱：三年五主，并有篡位。')
Q('P00864-02', '- 0 0 - -', 'Order weak: the Carnatic wars; Succession weak: rival nawabs backed by France and Britain; Integration weak.',
  '秩序为弱：卡纳蒂克战争；更替为弱：法、英各扶对立纳瓦卜；整合为弱。')
Q('P00866-04', '- 0 0 - 0', 'Order weak: the tondjon slave soldiers ruled; Succession weak: faamas assassinated and deposed.',
  '秩序为弱：通琼奴兵专权；更替为弱：法马遇刺被废。')
Q('P00872-05', '+ + 0 0 0', 'Order: Shuja held Awadh and its zamindars; Administration: the revenue rebuilt to pay the indemnity of 1765; the rest ordinary.',
  '秩序：舒贾控奥德及诸地主；行政：重建田赋以付1765年赔款；余项一般。')
Q('P00874-05', '- 0 0 - 0', 'Order weak: murders at court; Succession weak: three nizams in four years, made by the French.',
  '秩序为弱：宫廷谋杀；更替为弱：四年三尼扎姆，由法国人扶立。')
Q('P01389-03', '0 + 0 0 0', "Administration: Alivardi's revenue and Jagat Seth's treasury; Order ordinary under the Maratha raids; the succession quarrel of 1756-1757 came at the end.",
  '行政：阿利瓦尔迪之田赋与贾加特·塞特之金库；马拉塔劫掠下秩序一般；继位之争在末年。')
Q('P01607-02', '0 0 - 0 0', 'Law weak: captives executed and Burmans persecuted; the other tests ordinary in ten years.',
  '法令为弱：处决俘虏，迫害缅人；十年间余项一般。')
Q('P01608-02', '- 0 0 0 -', 'Order weak: the Mon revolt of 1740; Integration weak: Lower Burma lost to Pegu.',
  '秩序为弱：1740年孟人起事；整合为弱：失下缅甸于勃固。')
Q('P01611-02', '0 0 0 0 0', "Tests ordinary: a short phase read on what it shows (G8.1); Ong Chan's rule and one failed revolt.",
  '五项皆属一般：短阶段就其所见判读（G8.1）；翁占之治与一次失败之起事。')
Q('P01615-07', '0 0 0 - 0', 'Succession weak: a king deposed with outside help; the other tests ordinary.',
  '更替为弱：国王借外力被废；余项一般。')
Q('P01618-04', '0 0 0 0 -', 'Integration weak: the realm split between Sukasada and Singaraja; no civil war recorded.',
  '整合为弱：国分苏卡萨达与新加拉惹；未见内战。')
Q('P01641-01', '0 + 0 0 0', "Administration: Mansur I's ordered government; the other tests ordinary: one strong test (G8.3).",
  '行政：曼苏尔一世之有序治理；余项一般：仅一项为强（G8.3）。')
Q('P01732-03', '0 0 - 0 0', 'Law weak: the ruler killed his own dewan; the other tests ordinary.',
  '法令为弱：君主杀其迪万；余项一般。')
Q('P01738-03', '0 0 0 - 0', 'Succession weak: a disputed succession settled by Hyder Ali; the other tests ordinary.',
  '更替为弱：继位之争由海德尔·阿里裁定；余项一般。')
Q('P01796-02', '0 0 0 - -', 'Succession weak: rival khans; Integration weak: tribes leaving the khan; no civil war recorded.',
  '更替为弱：对立诸汗；整合为弱：诸部离汗；未见内战。')
Q('P01985-01', '0 + 0 0 +', "Administration: the mamluk household's trained officials; Integration: Baghdad, Basra and Shahrizor held together.",
  '行政：马穆鲁克家族训练之官员；整合：巴格达、巴士拉与沙赫里佐尔合而治之。')
Q('P02016-04', '0 0 0 - 0', 'Succession weak: rival shamkhals and contested successions; the other tests ordinary.',
  '更替为弱：对立沙姆哈尔与继位之争；余项一般。')
Q('P02269-02', '+ 0 0 0 0', 'Order: central authority restored under Maka Jiba; the other tests ordinary: one strong test (G8.3).',
  '秩序：马卡·吉巴恢复中央权威；余项一般：仅一项为强（G8.3）。')
Q('P02272-02', '0 + 0 0 0', 'Administration: court ministers and provinces under dimas at the new capital; the other tests ordinary: one strong test (G8.3).',
  '行政：新都之朝臣与迪马所辖诸省；余项一般：仅一项为强（G8.3）。')
Q('P02289-02', '0 0 0 0 0', "Tests ordinary: councils rotating among the houses and a women's council; no revolt or broken succession recorded.",
  '五项皆属一般：诸家轮值议事与妇女议事会；未见叛乱或继承破裂。')
Q('P02365-03', '- 0 0 - 0', 'Order weak: civil war at each death; Succession weak: rival heirs.',
  '秩序为弱：每逢王死即内战；更替为弱：继承人相争。')
Q('P00798-02', '0 0 0 - 0', 'Succession weak: long interregna under the council; the other tests ordinary.',
  '更替为弱：议事会治下久虚王位；余项一般。')
Q('P00858-05', '0 0 0 - 0', 'Succession weak: Ali Pasha took power from his uncle and fell to his cousins (1756); the other tests ordinary.',
  '更替为弱：阿里帕夏夺其叔之权，1756年为堂兄弟所推翻；余项一般。')
Q('P01417-04', '0 0 0 - 0', "Succession weak: war between Ali's sons; the other tests ordinary before the civil war of 1790-1795.",
  '更替为弱：阿里诸子相争；1790—1795年内战前余项一般。')
Q('P00795-07', '0 0 0 - 0', 'Succession weak: succession wars; tribute to the Trarza is Military (G3.1).',
  '更替为弱：继承战争；向特拉尔扎纳贡属军事（G3.1）。')
Q('P00833-05', '0 0 0 - 0', 'Succession weak: disputed successions settled with Moroccan backing; the other tests ordinary.',
  '更替为弱：继位之争借摩洛哥之助而定；余项一般。')
Q('P01631-05', '0 0 0 - 0', 'Succession weak: long vacancies after 1770; the other tests ordinary for most of the phase.',
  '更替为弱：1770年后长期空位；大部分年份余项一般。')
Q('P01635-03', '0 0 0 - 0', 'Succession weak: a regency and a disputed succession; the other tests ordinary.',
  '更替为弱：摄政与继位之争；余项一般。')
Q('P00917-08', '0 0 0 0 0', "Tests ordinary: the Nguyễn lords' administration; Trương Phúc Loan's heavy taxes came in the last years.",
  '五项皆属一般：阮主之行政；张福峦之重税在末年。')
Q('P00723-08', '0 0 0 - -', 'Succession weak: the sultan deposed by the VOC; Integration weak: East Seram ceded.',
  '更替为弱：苏丹为荷兰东印度公司所废；整合为弱：割让东塞兰。')
Q('P00709-09', '0 0 0 - 0', 'Succession weak: usurpers after order was restored; the other tests ordinary.',
  '更替为弱：秩序恢复后篡位者相继；余项一般。')
Q('P00297-14', '0 0 0 0 0', 'Tests ordinary: the patrician councils governed the Terraferma without revolt; reform failed but nothing broke.',
  '五项皆属一般：贵族诸议会治陆地领土而无乱；改革未成，亦无崩坏。')
Q('P01393-02', '0 0 0 - 0', 'Succession weak: a disputed succession after Panipat; the other tests ordinary.',
  '更替为弱：帕尼帕特后继位之争；余项一般。')
Q('P01986-02', '0 0 0 - 0', "Succession weak: his sons' revolts; the other tests ordinary.", '更替为弱：诸子叛乱；余项一般。')
Q('P00767-07', '0 0 0 0 0', 'Tests ordinary: factions within the ruling house; no civil war recorded.', '五项皆属一般：王室内部有派系；未见内战。')
Q('P01395-03', '0 0 0 0 0', "Tests ordinary: Janoji's rule; the succession war of 1772 came after the end.", '五项皆属一般：贾诺吉之治；1772年继承战争在阶段之后。')
Q('P00440-06', '0 0 0 0 0', 'Tests ordinary: a council of state with Fulani seats; the jihad that overthrew it came at the end (G4.1).',
  '五项皆属一般：设富拉尼席位之国务议事会；推翻之之圣战在阶段末（G4.1）。')
# -- Other cells read on the rules (grades and lines)
SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z, k='size': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='most': ('C', e, z, 'D10', k)
REST_CELLS = {
 'P00758-05': {'econ': ECC('Tribute from title-holders is Military (G3.1); salt, copper and the caravan trade ordinary (§4.1 C).', '衔职者之贡赋属军事（G3.1）；盐、铜与商队贸易一般（§4.1 C）。', 'conq')},
 'P00768-10': {'mil': MILC('Khans expelled by their own begs is civil strife (G3.1); the Yomut raids came from within its lands.', '汗为本部伯克所逐属内乱（G3.1）；约穆特人之劫掠出自境内。', 'civ')},
 'P00804-08': {'mil': ('D', 'An army of 24,000 could not stop the Russian armies of 1733-1735 and 1764 that made its kings (§4.2 D: invader named).', '二万四千之军无力阻俄军（1733—1735年、1764年）扶立国王（§4.2 D：写明入侵者）。', 'D10', 'overrun')},
 'P00704-05': {'mil': MILC('Breakaways and succession wars are civil strife, read under Governance (G3.1); no outside invader recorded.', '分离与继承战争属内乱，于治理中判读（G3.1）；未见外敌。', 'civ')},
 'P00828-03': {'soc': ('D', 'Smallpox and the Qing massacres killed 70-80 per cent of the Dzungars, about 420,000-480,000 (G9.2).', '天花与清军屠戮致准噶尔人百分之七十至八十死亡，约四十二万至四十八万（G9.2）。', 'D10', 'dzg')},
 'P00845-06': {'mil': MILC('Sultans made and unmade by the Bukhari army is civil strife, read under Governance (G3.1); no outside invader.', '布哈里军废立苏丹属内乱，于治理中判读（G3.1）；无外敌。', 'civ'),
               'soc': SOCC('The famine of 1737-1738 and the plague of 1742-1744 are named; no toll of a tenth recorded (G9.2).', '写明1737—1738年饥荒与1742—1744年瘟疫；未见十分之一之死亡（G9.2）。', 'notoll')},
 'P00858-05': {'cult': ('C', "Ali Pasha's madrasas in Tunis in the common Ottoman forms: one ruler's foundations (§4.3 C).", '阿里帕夏于突尼斯所建经学院循奥斯曼通行之式：一君之兴建（§4.3 C）。', 'D10', 'one'),
               'soc': SOCC('Twelve years of civil war are named; no famine or toll of a tenth recorded (G9.2).', '写明十二年内战；未见饥荒或十分之一之死亡（G9.2）。', 'notoll')},
 'P01417-04': {'soc': SOCC("The plague of 1785 killed about a quarter of the capital's 14,000, a small share of the land (G9.2 reading 2).", '1785年之疫致都城一万四千人中约四分之一死亡，占全境甚小（G9.2读法二）。', 'cap2')},
 'P00467-06': {'soc': SOCC('Maratha raids and exactions are named; no famine or toll of a tenth recorded (G9.2).', '写明马拉塔之劫掠与苛索；未见饥荒或十分之一之死亡（G9.2）。', 'notoll')},
 'P00694-12': {'mil': ('D', "Lost its lowlands to the Nawab of Bengal's men and Udaipur to Shamsher Gazi (§4.2 D: invaders named).", '失低地于孟加拉纳瓦卜之众，失乌代布尔于沙姆谢尔·加齐（§4.2 D：写明入侵者）。', 'D10', 'overrun')},
 'P00737-08': {'mil': MILC('The Dutch burning of Kandy (1765) came at the end (G4.1); the kingdom held its own before it.', '荷兰人焚康提（1765年）在阶段末（G4.1）；此前王国守土。'),
               'soc': SOCC('The near-famine after the Dutch devastation of 1764-1765 came at the end (G4.1); no toll of a tenth recorded.', '1764—1765年荷兰蹂躏后之近饥荒在阶段末（G4.1）；未见十分之一之死亡。', 'bdend')},
 'P00771-09': {'soc': SOCC("The famine of 1770 came in the phase's last years and no toll is recorded for the kingdom (G4.1, G9.2).", '1770年饥荒在阶段末年，王国未见死亡之记载（G4.1、G9.2）。', 'bdend')},
 'P00782-08': {'soc': SOCC('The sacks of Delhi (1739, 1757) killed tens of thousands in the capital, a small share of the empire (G9.2 reading 2).', '德里两遭劫掠（1739、1757年），都城死者数万，占帝国人口甚小（G9.2读法二）。', 'cap2')},
 'P00782-09': {'soc': SOCC('War and dislocation around Delhi are named; no famine or toll of a tenth recorded (G9.2).', '写明德里周边之战乱流离；未见饥荒或十分之一之死亡（G9.2）。', 'notoll')},
 'P00836-05': {'mil': MILC('The Bhutanese occupation (1700-1708) and the Gorkha invasion (1788) fall at the ends (G4.1); it held its own between.', '不丹之占领（1700—1708年）与廓尔喀之入侵（1788年）皆在两端（G4.1）；其间守土。')},
 'P00848-04': {'econ': ECC('Fixed tribute to the Nawab of Arcot is Military (G3.1); the farming of the Kaveri delta ordinary.', '向阿尔果德纳瓦卜之定额贡赋属军事（G3.1）；高韦里三角洲农耕一般。', 'conq')},
 'P00864-02': {'soc': SOCC('The devastation of two decades of war is named; no famine or toll of a tenth recorded (G9.2).', '写明二十年战乱之蹂躏；未见饥荒或十分之一之死亡（G9.2）。', 'notoll')},
 'P01385-09': {'econ': ECC('An indemnity it could not pay (1756) is debt, not a breakdown of the pepper trade (§4.1 D).', '无力支付之赔款（1756年）属债务，非胡椒贸易之崩坏（§4.1 D）。', 'row'),
               'tech': ('C', "Feudal levies against Mysore's drilled army are Military (G3.1); its toolkit was not behind its age.", '以封建征兵敌迈索尔之操练军属军事（G3.1）；其技术未落后于当世。', 'D10', 'def')},
 'P01721-03': {'mil': MILC('The Ahom sack of the capital (1707) came in the first years (G4.1); the kingdom held its own after it.', '阿洪人劫都城（1707年）在阶段初（G4.1）；此后王国守土。'),
               'econ': ('C', 'Lime quarries, trade with the Surma lowlands and its own coinage: an ordinary economy (§4.1 C).', '石灰矿、与苏尔玛低地之贸易及自铸钱币：一般经济（§4.1 C）。', 'D9', 'reg')},
 'P01728-04': {'econ': ECC('Four lakhs a year to the Sagar Marathas is tribute, Military (G3.1); no breakdown recorded.', '每年四十万卢比纳于萨格尔马拉塔人属贡赋，计入军事（G3.1）；未见崩坏。', 'conq'),
               'soc': SOCC('Maratha raids and exactions are named; no famine or toll of a tenth recorded (G9.2).', '写明马拉塔之劫掠与苛索；未见饥荒或十分之一之死亡（G9.2）。', 'notoll')},
 'P01732-03': {'soc': SOCC('Maratha exactions of two-thirds of the revenue are named; no famine or toll of a tenth recorded (G9.2).', '写明马拉塔索取三分之二岁入；未见饥荒或十分之一之死亡（G9.2）。', 'notoll')},
 'P01738-03': {'mil': MILC('The land and tribute ceded to Hyder Ali (1770) came in the last decade (G4.1); it held its own before.', '割地纳贡于海德尔·阿里（1770年）在末十年（G4.1）；此前守土。')},
 'P01739-03': {'mil': MILC('Taken by Hyder Ali (1779) at the end (G4.1); it held its own before.', '为海德尔·阿里所取（1779年），在阶段末（G4.1）；此前守土。')},
 'P01740-02': {'mil': MILC('The partition with Sivaganga (1730) is Governance and the conquest of 1772 came at the end (G3.1, G4.1).', '与锡瓦甘加分治（1730年）属治理，1772年之征服在阶段末（G3.1、G4.1）。', 'civ')},
 'P01741-05': {'mil': ('D', "Lost its north to the Zamorin and survived by Travancore's protection (1762) (§4.2 D: patron named).", '北部失于扎莫林，赖特拉凡科尔之保护存续（1762年）（§4.2 D：写明庇护者）。', 'D10', 'patron')},
 'P01746-06': {'mil': ('D', 'Almora sacked by the Rohillas (1743-1744), the lowlands lost and conquered by Garhwal (1779) (§4.2 D: invaders named).', '阿尔莫拉遭罗希拉人劫掠（1743—1744年），失低地，1779年为加瓦尔所并（§4.2 D）。', 'D10', 'overrun')},
 'P00297-14': {'mil': MILC('An armed neutrality with a fleet that bombarded the Barbary ports (1784-1786); no invasion until 1797 (§4.2 D needs more).', '武装中立，舰队炮击北非诸港（1784—1786年）；1797年前未遭入侵（§4.2之D须更甚）。', 'noD')},
 'P02176-01': {'econ': ECC('A poor island at war is named; no recorded breakdown of farming or trade (§4.1 D).', '写明战时之贫岛；未见农商崩坏之记载（§4.1 D）。', 'size'),
               'cult': ('C', "The university of Corte (1765) and fame through Boswell and Rousseau: the constitution's fame is Governance (G3.1).", '科尔泰大学（1765年）与因博斯韦尔、卢梭而得之声名：宪法之声名属治理（G3.1）。', 'D10', 'g31')},
 'P00709-09': {'mil': MILC('The Burmese conquest (1785) came at the end (G4.1); it held its own before.', '缅甸之征服（1785年）在阶段末（G4.1）；此前守土。')},
 'P00860-01': {'mil': MILC('The Thonburi conquest (1778-1779) came at the end (G4.1); it held its own before.', '吞武里之征服（1778—1779年）在阶段末（G4.1）；此前守土。')},
 'P00868-05': {'mil': MILC('The Thonburi conquest (1778-1779) came at the end (G4.1); the principality held its own before.', '吞武里之征服（1778—1779年）在阶段末（G4.1）；此前公国守土。')},
 'P01607-02': {'soc': SOCC('Forced earrings and haircuts on the Burmans are repression; no famine or toll of a tenth recorded (G9).', '强令缅人穿耳剃发属镇压；未见饥荒或十分之一之死亡（G9）。', 'rep')},
 'P01608-02': {'mil': ('D', 'Manipuri raids reached Sagaing (1738-1749) and Pegu took Ava (1752) (§4.2 D: invaders named).', '曼尼普尔之劫掠至实皆（1738—1749年），勃固取阿瓦（1752年）（§4.2 D：写明入侵者）。', 'D10', 'overrun')},
 'P01631-05': {'cult': ('C', 'The Ammana Gappa code of commerce and navigation is law, credited under Governance (G3.1); letters in the common Bugis forms.', '《阿玛纳·加帕》商航法典属法令，计入治理（G3.1）；文字循布吉斯通行之式。', 'D10', 'law')},
 'P00769-03': {'soc': SOCC('Farmers left open to Moorish raids are named; no famine or toll of a tenth recorded (G9.2).', '写明农民受摩尔人劫掠；未见饥荒或十分之一之死亡（G9.2）。', 'notoll')},
 'P02289-02': {'soc': SOCC('A political role for women is not a livelihood fact (G9.3); none above the ordinary recorded.', '妇女之政治地位非生计事实（G9.3）；未见高于一般之记载。', 'liv')},
 'P02290-01': {'econ': ECC('Ivory carving for the Benin court is art, credited under Culture (G3.1); farming and trade ordinary.', '为贝宁宫廷雕象牙属艺术，计入文化（G3.1）；农商一般。', 'g31')},
 'P02293-01': {'econ': ('B', 'Anomabo, the busiest slave and gold port between Elmina and Accra: a rich trading centre (§4.1 B).', '阿诺马布为埃尔米纳与阿克拉之间最繁忙之奴隶与黄金港：富庶之商贸中心（§4.1 B）。', 'D9', 'reg')},
 'P01598-02': {'econ': ('B', "Hà Tiên's free port and the settlement of land to Cà Mau: a rich trading centre (§4.1 B).", '河仙之自由港与开垦至金瓯之地：富庶之商贸中心（§4.1 B）。', 'D9', 'reg')},
 'P00759-06': {'mil': ('C', 'Wars with Bornu and the Wandala lowland peoples: held its own (§4.2 C).', '与博尔努及曼达拉低地诸族交战：守土（§4.2 C）。', 'D9', 'reg')},
 'P00660-03': {'cult': ('B', "Baroque churches rebuilt after the earthquake and the republic's letters; Bošković's physics is Technology, done abroad (G3, G3.1).", '地震后重建之巴洛克教堂与共和国之文学；博什科维奇之物理属科技，且成于国外（G3、G3.1）。', 'D10', 'sciT')},
 'P01389-03': {'soc': SOCC('The Maratha raids of 1742-1751 wasted western Bengal, a small share of the province; no famine toll of a tenth (G9.2).', '1742—1751年马拉塔劫掠蹂躏西孟加拉，占全省甚小；未见十分之一之饥荒死亡（G9.2）。', 'notoll')},
}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
for _sid, _s in (('P00828-03', ('dzungar_genocide',)), ('P01417-04', ('tripoli_plague_1785',))):
    t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], t[3], _s)


# ---------------------------------------------------------------- S424 additions (M1e-8, era E08, rubric 4.3)
SES = 'S428'
PART = 'M1f-1'
RUBRIC = '4.5'
TODAY = '2026-12-04'
ERA = 'E08'
PROBE = False
RS.update({
 'chal': ('the Chalisa famine (1783-1784) is recorded in its lands (the Delhi territories, the Doab, western Oudh, eastern Punjab, Rajputana), up to 11 million died in it and the south Indian famine before it, large areas were depopulated, and the phase ran on three years after: D by G9.2 reading 1 (S416 D4; D12 a).',
          '其地有“四十年饥荒”（1783—1784年）之记载（德里诸地、河间地、奥德西部、东旁遮普、拉杰普塔纳），连同此前南印度饥荒死者至多一千一百万，大片地区人烟断绝，阶段其后延续三年以上：依G9.2读法一为D（S416 D4；D12 a）。'),
 'chalend': ("the Chalisa famine (1783-1784) fell in the phase's last year: graded on its earlier years (G4.1, G9.2; D12 a).",
             '“四十年饥荒”（1783—1784年）在阶段末年：按此前年份评分（G4.1、G9.2；D12 a）。'),
 'chalsh': ('the Chalisa famine (1783-1784) reached Kashmir, one province of the empire, a small share of its people: C with the famine named, as for the Bohemian famine in Austria (S423; D12 a).',
            '“四十年饥荒”（1783—1784年）波及克什米尔，仅帝国一省，占其人口甚小：C，写明饥荒，同S423奥地利之波希米亚饥荒（D12 a）。'),
 'moam': ('the Moamoria rebellion and its famines killed about half the people of the kingdom (enwiki "Moamoria rebellion"), and the phase ran on: D kept, the toll named (G9.2).',
          '摩阿摩利亚起事及其饥荒致王国约半数人口死亡（英文维基），阶段其后延续：D维持，写明死亡人数（G9.2）。'),
 'tupac': ('the rising of Tupac Amaru II (1780-1783) killed up to 100,000 in the Andes (Walker), well under a tenth even of Peru and Charcas and a small share of the monarchy: C with the rising named (G9.2, as for Austria, S423).',
           '图帕克·阿马鲁二世起事（1780—1783年）于安第斯死者至多十万（沃克），尚不及秘鲁与查尔卡斯十分之一，占全君主国甚小：C，写明起事（G9.2，同S423奥地利）。'),
 'manga': ('the captivity of the Canara Christians (1784-1799) took 60,000-80,000 and about 20,000 died on the march (enwiki), a small share of the kingdom: C with the captivity named (G9.2); repression is not graded as such (G9).',
           '卡纳拉基督徒之囚（1784—1799年）掳六至八万人，途中约两万人死亡（英文维基），占王国人口甚小：C，写明此事（G9.2）；镇压本身不评分（G9）。'),
 'kab': ('plague and war cut the Kabardians nine- or tenfold between the late eighteenth century and 1825 (Kavkazologiya 2025; enwiki: 1818 census 50,000), and the phase ran on: D kept, the toll named (G9.2).',
         '瘟疫与战争致卡巴尔达人自十八世纪末至1825年减少九至十倍（《高加索学》2025年；英文维基：1818年人口调查五万），阶段其后延续：D维持，写明死亡（G9.2）。'),
 'cair': ("the plague of 1791 killed 30,000-60,000 in Cairo (al-Khashshab), a small share of Egypt, in the phase's last year: C (G9.2 reading 2, G4.1).",
          '1791年之疫于开罗死者三至六万（哈沙卜），占埃及甚小，且在阶段末年：C（G9.2读法二、G4.1）。'),
 'slav5': ('bondage of about a fifth of the people before 1800 counts against B and A (G9.1); no famine or toll of a tenth is recorded: C.',
           '1800年前约五分之一人口受奴役，为评B、A之减分（G9.1）；未见饥荒或十分之一之死亡：C。'),
 'vend': ('the war in the Vendée and the Terror killed some 200,000-250,000 of about 28 million, under a tenth (G9.2: B at most); repression is not graded as such (G9): C.',
          '旺代战争与恐怖统治死者约二十至二十五万，占约二千八百万人口不及十分之一（G9.2：至多B）；镇压本身不评分（G9）：C。'),
 'convG': ('read on the five tests: Order weak (the Vendee and the federalist risings), Law weak (the Law of Suspects), Succession weak (the purges of 1793 and Thermidor), Administration strong (the levee en masse): total -2 with Order weak gives D by G8.3.',
           '依五项检验判读：秩序弱（旺代与联邦派起事）、法令弱（嫌疑犯法）、更替弱（1793年清洗与热月政变）、行政强（全民征兵）：合计-2且秩序弱，依G8.3为D。'),
 'usS': ("the S test met for Governance (G1, G8.3): +4 with no test weak, and the federal constitution, the presidency and judicial review were taken up across the Americas and later in Europe and Asia with a lasting effect; the line names the reach.",
         '治理合乎S的检验（G1、G8.3）：合计+4且无一项弱，联邦宪制、总统制与司法审查为美洲及其后欧亚各国采用，影响持久；理由写明其影响范围。'),
 'brS': ('the S test met (G1): the factory, the steam engine and the new iron spread across continents and transformed productivity worldwide over the long term (§4.4 S); the line names the reach.',
         '合乎S的检验（G1）：工厂、蒸汽机与新式炼铁传至各大洲，长期改变全球生产力（§4.4 S）；理由写明其影响范围。'),
 'g3c': ('credited once, where the work was made: Mozart and Haydn to Austria, Kant to Prussia, Freiberg to Saxony, Gottingen to Hanover (G3); the Empire keeps what has no polity of its own.',
         '一事只记一处，归于成事之地：莫扎特、海顿归奥地利，康德归普鲁士，弗赖贝格归萨克森，哥廷根归汉诺威（G3）；帝国仅计无所属政权者。'),
 'one1': ('one work, however famous, is B at most (A test, 3); origin credit counts its later reach, but breadth is not met.',
          '单一作品无论多著名至多B（A的检验第3项）；源起之功计其后世影响，然广度未达。'),
 'chalE': ('the Chalisa famine (1783-1784) in its lands is a breakdown inside the phase (§4.1 D; D12 a); tribute and exactions alone would be Military (G3.1).',
           '其地之“四十年饥荒”（1783—1784年）为阶段内之崩坏（§4.1 D；D12 a）；仅有贡赋与苛索则属军事（G3.1）。'),
 'end': ('the defeat or conquest falls at the phase\'s end: graded on most of its years (G4.1).',
         '战败或被征服在阶段末：按大部分年份评分（G4.1）。'),
})
SOURCES = [
 ('chalisa_famine', 'enwiki "Chalisa famine" and "Timeline of major famines in India during British rule" (after Grove, El Nino history) (read through search extracts, S424)',
  'https://en.wikipedia.org/wiki/Chalisa_famine',
  'The famine of 1783-1784 struck the Delhi territories, the Doab, western Oudh, Rohilkhand, eastern Punjab, Rajputana and Kashmir after the south Indian famine of 1782-1783; up to 11 million may have died in the two, large areas were depopulated (60 per cent of the villages of the middle Doab). Source for S424 D12 (the Chalisa reading).'),
 ('moamoria_rebellion', 'enwiki "Moamoria rebellion" and "Ahom kingdom" (population 2.4-3 million before the rising; 2,880,000 in 1711) (read through search extracts, S424)',
  'https://en.wikipedia.org/wiki/Moamoria_rebellion',
  'The rising of 1769-1805 twice took the Ahom capital; about half the population of the kingdom perished and the economy was destroyed. Source for S424 D10 (the Ahom kingdom 1769-1822, Social welfare and Economy D kept).'),
 ('cairo_plague_1791', 'Cambridge University Press chapter "Plague in eighteenth-century Cairo: in search of burial and memorial sites" (in Plague and Contagion in the Islamic Mediterranean); International Journal of Middle East Studies article "Boom: Cairo, Egypt, in disaster, 1787" (read through search extracts, S424)',
  'https://www.cambridge.org/core/books/plague-and-contagion-in-the-islamic-mediterranean/plague-in-eighteenthcentury-cairo-in-search-of-burial-and-memorial-sites/EC7C3CAC20A4625E71793C13E17D6FF6',
  "Al-Khashshab put the plague deaths of 1791 at 1,000-2,000 a day, some 30,000-60,000 of Cairo's people; plague returned in 1788, 1791, 1792 and 1799 and epizootics in 1784-1792. Source for S424 D10 (Mamluk Egypt 1786-1791, Social welfare D->C, a capital toll at the end)."),
 ('tupac_amaru_rising', 'C. Walker, "Peru: reflections of Tupac Amaru", Berkeley Review of Latin American Studies (2014); enwiki "Rebellion of Tupac Amaru II" (read through search extracts, S424)',
  'https://clacs.berkeley.edu/node/1340',
  'The rising of 1780-1783 in the Andes cost up to 100,000 lives, mostly indigenous people suspected of supporting it. Source for S424 D6 (Castile 1746-1808, Social welfare C, the rising named).'),
 ('mangalore_captivity', 'enwiki "Captivity of Mangalorean Catholics at Seringapatam" and "History of Mangalorean Catholics" (read through search extracts, S424)',
  'https://en.wikipedia.org/wiki/Captivity_of_Mangalorean_Catholics_at_Seringapatam',
  "Tipu Sultan deported 60,000-80,000 Christians of Canara to Seringapatam (1784-1799); about 20,000 died on the march and 15,000-20,000 came out alive as Christians. Source for S424 D10 (Mysore 1782-1799, Social welfare D->C, the captivity named)."),
 ('kabarda_decline', 'Kavkazologiya (June 2025, DOAJ) article on Russian sources on the Kabardians, last third of the 18th to the first quarter of the 19th century; enwiki "Kabardia" (1818 census 50,000) (read through search extracts, S424)',
  'https://doaj.org/article/ae0b95135321422aa596f915908d13c2',
  'Russian sources recorded a nine- to tenfold fall in the number of Kabardians between the late eighteenth century and 1825, chiefly by plague and war; the 1818 census found about 50,000. Source for S424 D10 (Kabardia 1739-1822, Social welfare D kept).'),
]
RUNGS = {'P00815-07'}
ANCHORS = set()                        # no anchor has its mid-year in 1770-1799
RUNGTXT = ('first set, all six dimensions read against the E08 rungs (Qing 1683-1735 and 1735-1796, France under Louis XIV, Britain 1707-1763, '
           'the Dutch 1648-1713, Russia under Peter I, Edo 1651-1716, Prussia 1740-1772, the Ottomans 1703-1789, the Marathas 1749-1761, '
           'Portugal 1706-1777, Dahomey, Ahom 1682-1769).')
RUNGTXT_ZH = '第一组，六项维度均对照E08阶梯判读。'
LONGSET = {'P02338-03'}                # has its "Long phase:" note already
LONGNOTE = {}
GOVNOTE = {}
NAMEONLY = {'P02053-05', 'P00708-10'}
GOVC.update({
 'Ordinary for the region and period.': ('All five tests ordinary: no strength or failure is recorded.', '五项皆属一般：未见突出之处或失败之记载。'),
 'Ordinary for the region and time.': ('All five tests ordinary: no strength or failure is recorded.', '五项皆属一般：未见突出之处或失败之记载。'),
})
RULES.update({
 ('tech', 'Stone-tool Polynesian technology with large voyaging and war canoes.'): ('Stone tools and large voyaging and war canoes; no metal tools, wheel or script (G1).', '石器与大型航海及作战独木舟；无金属工具、车轮与文字（G1）。'),
})
OVR = lambda e, z: ('D', e, z, 'D1', 'overrun')
PAT = lambda e, z: ('D', e, z, 'D1', 'patron')
PEER = lambda e, z: ('B', e, z, 'D1', 'peer')
G31T = lambda e, z: ('C', e, z, 'D4', 'g31')
CHAL = lambda e, z, dn='D12': ('D', e, z, dn, 'chal')
SOCR = ('C', 'No famine or toll of a tenth recorded; caste strata are a label, not a livelihood fact (G9).', '未见饥荒或十分之一之死亡；种姓阶层属标签，非生计事实（G9）。', 'D9', 'lab')
GUNT = lambda e, z: ('C', e + ' are Military (G3.1): the ordinary toolkit of its age.', z + '属军事（G3.1）：当世通行技术。', 'D4', 'g31')

# ================================================================ FIRST SET (75 phases; no anchor in the scope)
FIRST = {}
# ---- Central Africa
P('P00684-03', '0 0 0 0 0', "Tests ordinary: conquered chiefdoms absorbed under the mfon, known from oral tradition; no strength or failure recorded.",
  '五项皆属一般：所征诸酋邦并入姆丰治下，见于口述传统；未见突出或失败。', {
  'mil': ('B', "Mbuembue's wars took and absorbed the neighbouring Grassfields chiefdoms: first among its neighbours (A test, 2).", '姆布恩布埃征服并吞并邻近草原诸酋邦：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'soc': ('C', 'Conquered peoples resettled as dependants: bondage before 1800 counts against B only (G9.1); no famine or toll recorded.', '所征之民迁为依附者：1800年前之人身依附仅为评B之减分（G9.1）；未见饥荒或死亡记载。', 'D6', 'bond')})
# ---- Central Europe
P('P00338-16', '- 0 + 0 -', "Order weak: the Silesian, Seven Years' and Bavarian wars among its members; Law: the Chamber Court and Aulic Council; Integration weak.",
  '秩序为弱：成员间之西里西亚、七年与巴伐利亚诸战；法令：帝国枢密法院与宫廷法院；整合为弱。', {
  'econ': ('B', 'Saxon and Rhineland manufactures and the Hamburg and Frankfurt trade and banks: above the ordinary, below Britain and the Dutch.', '萨克森与莱茵兰之工场、汉堡与法兰克福之商贸与银行：高于一般，不及英、荷。', 'D2', 'fact'),
  'mil': ('C', "The Reichsarmee was routed at Rossbach (1757) and the left bank lost (1797) at the end; Austria's and Prussia's arms are their own (G3).", '帝国军败于罗斯巴赫（1757年），末年失莱茵左岸于法国；奥、普之军各属其国（G3）。', 'D1', 'g3'),
  'cult': ('A', "Goethe, Schiller, Herder and Wieland at Weimar, read from Paris to Moscow (Werther, 1774): with France and Britain a world centre of letters.", '歌德、席勒、赫尔德与维兰德聚于魏玛，巴黎至莫斯科皆读（《维特》1774年）：与法英同为世界文学中心。', 'D3', 'g3c'),
  'tech': ('C', 'Freiberg is credited to Saxony and Göttingen to Hanover (G3); no technique of the Empire itself is recorded.', '弗赖贝格归萨克森，哥廷根归汉诺威（G3）；未见帝国本身之技术。', 'D4', 'g3c'),
  'soc': ('C', "The Seven Years' War and the famine of 1770-1772 are named; no toll of a tenth of the Empire is recorded (G9.2).", '写明七年战争与1770—1772年饥荒；未见帝国十分之一之死亡（G9.2）。', 'D6', 'notoll')})
P('P00659-13', '0 + 0 0 0', "Administration: the Rétablissement commission restored the finances and the excise after 1763; the other tests ordinary: one strong test (G8.3).",
  '行政：1763年后复兴委员会整顿财政与消费税；余项一般：仅一项为强（G8.3）。', {
  'econ': ('B', 'The Leipzig fairs and Saxon textile, mining and porcelain works restored after 1763: above the ordinary economy of its age (§4.1 B).', '莱比锡集市与1763年后复兴之萨克森纺织、矿冶与瓷器工场：高于当世一般经济（§4.1 B）。', 'D2', 'fact'),
  'cult': ('B', "Dresden's galleries and court music and Leipzig's publishing: one court and one city (A test, 3); Freiberg is Technology (G3.1).", '德累斯顿之画廊与宫廷音乐及莱比锡出版：一廷一城（A的检验第3项）；弗赖贝格属科技（G3.1）。', 'D3', 'sciT'),
  'tech': ('B', "The Freiberg Mining Academy (1765) and Werner's geology, studied across Europe: science above the ordinary (§4.4 B).", '弗赖贝格矿业学院（1765年）与韦尔纳之地质学，欧洲各地研习：科学高于一般（§4.4 B）。', 'D4', 'sciB')})
P('P00726-13', '0 + + + 0', "Administration: the Josephine cadastre and one bureaucracy; Law: the codes of 1786-1787; Succession by rule (1790, 1792); the Brabant revolt checked Integration.",
  '行政：约瑟夫土地册与统一官僚；法令：1786—1787年法典；更替依制；布拉班特起事使整合未强。', {
  'econ': ('B', 'Bohemian linen and glass and Vienna manufactures inside a customs union (1775): above the ordinary, below Britain and the Dutch.', '波希米亚亚麻与玻璃及维也纳工场，处于关税同盟（1775年）中：高于一般，不及英、荷。', 'D2', 'fact'),
  'mil': ('B', 'Took Belgrade (1789) and won in Germany (1796, 1799), but lost the Netherlands and Italy to France: below Britain and France.', '取贝尔格莱德（1789年），胜于德意志（1796、1799年），然失尼德兰与意大利：不及英、法。', 'D1', 'g1all'),
  'cult': ('A', "Mozart's and Haydn's Viennese classical style, played from London to St Petersburg: with France and Britain a world centre.", '莫扎特与海顿之维也纳古典风格，伦敦至圣彼得堡皆演奏：与法、英同为世界中心。', 'D3', 'cmp'),
  'soc': ('B', "Personal serfdom ended (1781), Felbiger's compulsory schools (1774) and the General Hospital (1784): livelihood facts of the phase.", '废人身农奴制（1781年）、费尔比格之义务学校（1774年）与总医院（1784年）：本期生计事实。', 'D6', 'livup')})
P('P00780-11', '+ + + + 0', "Order: no revolt; Administration: the General Directory and the excise; Law: the General State Laws (1794); Succession by rule (1786, 1797).",
  '秩序：无乱；行政：总执行局与消费税；法令：《普鲁士邦法》（1794年）；更替依制。', {
  'econ': ('B', 'Silesian linen, the Seehandlung (1772) and grain from West Prussia: above the ordinary, below Britain and the Dutch.', '西里西亚亚麻、海外贸易公司（1772年）与西普鲁士谷物：高于一般，不及英、荷。', 'D2', 'fact'),
  'mil': ('B', 'Took West Prussia and Danzig in the partitions and occupied Holland (1787), but turned back at Valmy (1792); Jena (1806) at the end.', '瓜分中取西普鲁士与但泽，1787年占荷兰，然于瓦尔米折返（1792年）；耶拿（1806年）在末。', 'D1', 'g1all'),
  'cult': ('A', "Kant's critiques (1781-1790) and Mendelssohn's Haskalah, taken up across Europe: with France and Britain a centre of European thought.", '康德诸批判（1781—1790年）与门德尔松之犹太启蒙，传遍欧洲：与法、英同为欧洲思想中心。', 'D3', 'cmp'),
  'soc': ('C', 'Grain magazines eased dearths, but hereditary serfdom east of the Elbe bound much of the peasantry (G9.1).', '粮仓缓解饥荒，然易北河以东世袭农奴制束缚大半农民（G9.1）。', 'D6', 'bond')})
P('P00804-04', '- + 0 0 -', 'Order weak: the Bar Confederation (1768-1772) and Targowica (1792); Administration: the Permanent Council (1775); Integration weak: the Russian ambassador ruled.',
  '秩序为弱：巴尔联盟与塔尔戈维察联盟；行政：常设议会（1775年）；整合为弱：俄使专权。', {
  'mil': ('D', 'Russian armies made its king (1764), crushed the Bar Confederation and the risings of 1792 and 1794 (§4.2 D: invader named).', '俄军立其王（1764年），镇压巴尔联盟及1792、1794年之役（§4.2 D：写明入侵者）。', 'D1', 'overrun'),
  'cult': ('B', "Stanisław August's Warsaw: Krasicki, the National Theatre and Bacciarelli; the education commission and the constitution are Governance (G3.1).", '斯坦尼斯瓦夫·奥古斯特之华沙：克拉西茨基、国家剧院与巴恰雷利；教育委员会与宪法属治理（G3.1）。', 'D3', 'court'),
  'soc': ('C', 'The Commission of National Education (1773) reformed the schools, but serfdom bound most peasants (G9.1).', '国民教育委员会（1773年）改革学校，然农奴制束缚多数农民（G9.1）。', 'D6', 'bond')})
# ---- East Africa
P('P00594-06', '0 + 0 0 0', 'Administration: separate chiefs of land, cattle and armies named by the mwami; the other tests ordinary: one strong test (G8.3).',
  '行政：姆瓦米分设土地、牛只与军队诸酋；余项一般：仅一项为强（G8.3）。', {
  'mil': ('B', 'Standing social armies took Ndorwa and pressed Burundi and Gisaka: first among its neighbours (A test, 2).', '常设之社会军团取恩多尔瓦，进逼布隆迪与吉萨卡：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'cult': ('C', 'The royal ritual code and dynastic poetry, oral and read within the kingdom (§4.3 C).', '王室仪典与王朝诗歌，口传而限于王国之内（§4.3 C）。', 'D3', 'local'),
  'soc': ('C', 'Clientship binding cultivators to herders is bondage before 1800: it counts against B and A only (G9.1).', '耕者依附牧者之庇护关系属1800年前之人身依附：仅为评B、A之减分（G9.1）。', 'D6', 'bond')})
P('P00680-05', '0 0 0 0 0', 'Tests ordinary: a sacred king with a council of state and provincial governors; no revolt or broken succession recorded.',
  '五项皆属一般：神圣国王与国务会议及诸省总督；未见叛乱或继承破裂。', {
  'mil': ('B', 'Made Wolaita and Konta tributary and reached its greatest extent: first among its neighbours (A test, 2).', '使沃拉伊塔与孔塔纳贡，疆域达极盛：称雄邻近（A的检验第2项）。', 'D1', 'peer')})
P('P00885-01', '0 0 0 0 0', 'Tests ordinary: a sultan with the clan assembly (shir) and customary law (xeer); no strength or failure recorded.',
  '五项皆属一般：苏丹与氏族大会（希尔）及习惯法（赫尔）；未见突出或失败。', {
  'cult': ('C', 'Gabay poetry and Islamic learning shared with the other Somali clans (§4.3 C).', '加巴伊诗歌与伊斯兰学问，与其他索马里氏族所共有（§4.3 C）。', 'D3', 'local')})
P('P02355-03', '- 0 0 - 0', 'Order weak: civil wars between rival claimants; Succession weak: rulers set up with Lamu or Omani backing.',
  '秩序为弱：对立继位者内战；更替为弱：统治者借拉穆或阿曼之助而立。', {
  'mil': ('C', 'Wars with Lamu held to a balance until the defeat at Shela (1812-1813) near the end (G4.1).', '与拉穆之战相持，至末年谢拉之败（1812—1813年）（G4.1）。', 'D1', 'end'),
  'cult': ('B', "The Utendi wa Tambuka (1728) and Pate's later poets and scholars, read along the coast: a centre of letters within its own neighbourhood.", '《坦布卡之歌》（1728年）及帕泰其后之诗人与学者，沿岸传诵：影响限于邻近之文学中心。', 'D9', 'reg'),
  'tech': G31T('Coral-stone mosques and houses are Culture and dhows are in common use (G3.1): the ordinary toolkit of its age.', '珊瑚石清真寺与宅第属文化，独桅帆船为通行之器（G3.1）：当世通行技术。')})
# ---- North Africa
P('P00817-06', '0 + 0 0 0', 'Administration: title-holders and hakura estates granted from El Fasher; the other tests ordinary: one strong test (G8.3).',
  '行政：法希尔授衔职与哈库拉封地；余项一般：仅一项为强（G8.3）。', {
  'econ': ('C', 'The Forty Days Road caravans to Asyut are one trade (§4.1 C); savanna farming ordinary.', '通往艾斯尤特之“四十日路”商队为单一贸易（§4.1 C）；草原农耕一般。', 'D2', 'one'),
  'mil': ('B', 'Took Kordofan from the Funj (1785) with heavy cavalry: first among its neighbours (A test, 2).', '以重骑兵自丰吉取科尔多凡（1785年）：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'cult': ('C', 'Scholars settled and El Fasher founded in the common Islamic forms of its age; a capital is building, not a form others took up.', '学者定居，法希尔建城，循当世伊斯兰通行之式；建都属营建，非他族所取法之形式。', 'D3', 'row')})
P('P00845-07', '+ 0 0 0 0', 'Order: the anarchy of 1727-1757 ended and no great revolt followed; the other tests ordinary: one strong test (G8.3).',
  '秩序：1727—1757年之乱既终，此后无大叛乱；余项一般：仅一项为强（G8.3）。', {
  'econ': ('B', "Essaouira (1764), a planned royal port with the sultan's merchants, carried Morocco's European trade: a commercial innovation (§4.1 B).", '索维拉（1764年）为王家规划之港，由苏丹商人经营对欧贸易：商业制度之创新（§4.1 B）。', 'D9', 'fact'),
  'cult': ('C', "Mosques and Essaouira's new town in the common Islamic forms of its age; the sultan's treatises were read at his court (§4.3 C).", '清真寺与索维拉新城循当世伊斯兰通行之式；苏丹之论著仅宫廷诵读（§4.3 C）。', 'D3', 'local'),
  'soc': ('C', 'The famine of 1776-1782 is named; grain was imported and handed out, but no toll is measured: C on balance (G9.2, G9.3).', '写明1776—1782年饥荒；进口并分发粮食，然死亡未见计数：大体为C（G9.2、G9.3）。', 'D6', 'famC')})
P('P02256-02', '0 0 0 0 +', "Integration: Upper Egypt's Hawwara brought under Cairo (1769); the other tests ordinary in a four-year phase.",
  '整合：上埃及之哈瓦拉归于开罗（1769年）；四年之阶段余项一般。', {
  'econ': ('B', "Cairo's coffee and cloth trade and the Red Sea customs, coined in Ali Bey's name: a rich trade centre within its neighbourhood.", '开罗之咖啡与布匹贸易及红海关税，以阿里贝伊之名铸币：影响限于邻近之富庶商贸中心。', 'D9', 'fact'),
  'mil': ('B', "Took Mecca (1770) and Damascus (1771), then lost them when Abu al-Dhahab turned: first among its neighbours (A test, 3).", '取麦加（1770年）与大马士革（1771年），阿布·达哈卜倒戈后复失：称雄邻近（A的检验第3项）。', 'D1', 'peer')})
# ---- North America
P('P00895-06', '0 - 0 0 0', 'Administration weak: Congress could not tax and lived on requisitions and paper money; the other tests ordinary; British occupation is Military.',
  '行政为弱：国会无征税权，赖摊派与纸币；余项一般；英军占领属军事。', {
  'econ': ('C', 'War cut the Atlantic trade and the Continental dollar collapsed late (1779-1781), but farms fed the armies (§4.1 C, G4.1).', '战争阻断大西洋贸易，大陆币后期崩溃（1779—1781年），然农场仍养军队（G4.1）。', 'D9', 'fact'),
  'mil': ('B', 'Won at Saratoga (1777) and with France held Britain off: defeated its main rival with an ally, below the leading powers.', '胜于萨拉托加（1777年），与法国共拒英国：借盟友击败主要对手，不及领先大国。', 'D9', 'fact'),
  'cult': ('B', 'The Declaration of Independence and Paine\'s Common Sense, later read wherever revolutions began: one work with origin credit.', '《独立宣言》与潘恩之《常识》，其后革命之处皆读：单一作品，计源起之功。', 'D3', 'one1'),
  'soc': ('C', 'Freehold farms and literacy among the free, but about a fifth of the people enslaved (G9.1); no famine or toll of a tenth.', '自由人有自耕田与识字，然约五分之一人口受奴役（G9.1）；未见饥荒或十分之一之死亡。', 'D6', 'slav5')})
P('P00895-08', '+ + + + 0', 'Order: the Whiskey Rebellion put down; Administration: Treasury and census (1790); Law: federal courts; Succession by rule; a constitution copied across continents.',
  '秩序：平威士忌叛乱；行政：财政部与1790年普查；法令：联邦法院；更替依制；宪制为各大洲仿效。', {
  'cult': ('B', "Webster's speller and the Federalist debate's newspapers, read within the republic: forms that stayed in their own land.", '韦伯斯特拼字书与联邦论辩之报刊，读者限于本国：影响未出本土之形式。', 'D9', 'fact'),
  'soc': ('C', 'Freehold land and literacy among whites, but about a fifth of the people enslaved (G9.1); yellow fever struck Philadelphia (1793).', '白人有自耕地与识字，然约五分之一人口受奴役（G9.1）；1793年黄热病袭费城。', 'D6', 'slav5')})
P('P00896-01', '0 0 0 + 0', "Succession: governor and assembly chosen each year by rule; New York's claim kept the other tests ordinary: one strong test (G8.3).",
  '更替：总督与议会依制岁选；纽约之领土主张使余项一般：仅一项为强（G8.3）。', {
  'cult': ('C', 'Letters and churches in the common New England forms; its constitution of 1777 is Governance (G3.1).', '文字与教堂循新英格兰通行之式；1777年宪法属治理（G3.1）。', 'D9', 'g31'),
  'soc': ('B', 'Town schools required by the constitution of 1777 and freehold farms for most families, without slavery: livelihoods above the ordinary.', '1777年宪法规定各镇设学，多数家庭有自耕田，且无奴隶：生计高于一般。', 'D9', 'fact')})
# ---- Northern Europe
P('P00432-17', '0 + + 0 0', 'Administration: the Tabellverket returns and the currency reform (1776); Law: the Code of 1734, torture abolished (1772); the other tests ordinary.',
  '行政：人口统计局之报表与1776年币制改革；法令：1734年法典，1772年废酷刑；余项一般。', {
  'cult': ('B', "Bellman's songs, Kellgren and the Swedish Academy (1786) under Gustav III: a court-centred culture read within Sweden.", '贝尔曼之歌、凯尔格伦与古斯塔夫三世之瑞典学院（1786年）：以宫廷为中心，读者限于瑞典。', 'D9', 'fact'),
  'soc': ('B', 'Household reading examinations under the Church Law of 1686 kept most Swedes literate: a livelihood fact of the whole phase (G9.3).', '依1686年教会法之家庭考问使多数瑞典人识字：贯穿本阶段之生计事实（G9.3）。', 'D6', 'livup')}, ('sweden_literacy',))
# ---- Southern Africa
P('P02374-05', '- 0 0 - -', 'Order weak: civil war between two courts; Succession weak: rival rulers; Integration weak: the kingdom split.',
  '秩序为弱：两廷内战；更替为弱：对立君主；整合为弱：王国分裂。', {
  'mil': ('C', 'War between the rival courts is civil strife, read under Governance (G3.1); no outside invader recorded.', '对立两廷之战属内乱，于治理中判读（G3.1）；未见外敌入侵。', 'D1', 'civ')})
P('P02375-04', '0 0 0 - 0', 'Succession weak: short reigns rotating among the electoral lineages, several ended by murder; the other tests ordinary.',
  '更替为弱：诸选王世系轮替而在位短促，数人遇害；余项一般。', {
  'econ': ('C', 'The slave market at the Kwango for Luanda is one trade (§4.1 C); farming and salt ordinary.', '宽果河畔供应罗安达之奴隶市场为单一贸易（§4.1 C）；农耕与盐一般。', 'D2', 'one'),
  'mil': ('C', 'Held the Kwango market against Portuguese and Lunda pressure; no conquest recorded (§4.2 C).', '于葡萄牙与隆达压力下守住宽果市场；未见征服（§4.2 C）。', 'D1', 'held')})
# ---- South Asia
P('P00690-08', '0 + 0 0 0', "Administration: Hyder's appointed amildars and revenue; Order and Integration ordinary under the Nayar risings in Malabar; one strong test (G8.3).",
  '行政：海德尔委任之税官与田赋；马拉巴尔奈尔人起事下秩序与整合一般；仅一项为强（G8.3）。', {
  'econ': ('B', 'Sandalwood and pepper monopolies and the Bangalore cloth trade: above the ordinary economy of its age (§4.1 B).', '檀香与胡椒专卖及班加罗尔布匹贸易：高于当世一般经济（§4.1 B）。', 'D9', 'fact'),
  'mil': ('B', "Beat the Company at Pollilur (1780) but lost to the Marathas (1771) and at Porto Novo (1781): first among its neighbours.", '波利卢尔败东印度公司（1780年），然1771年负于马拉塔，1781年败于波多诺伏：称雄邻近。', 'D1', 'peer'),
  'tech': ('B', 'Iron-cased war rockets, later copied by Britain (Congreve): an invention of more than local importance (§4.4 B).', '铁壳战争火箭，其后为英国仿制（康格里夫）：超出本地意义之发明（§4.4 B）。', 'D4', 'fact')})
P('P00892-10', '0 0 0 0 0', 'Tests ordinary: regents for the child Rana Bahadur quarrelled without breaking the state; the conquered hill states held.',
  '五项皆属一般：幼主拉纳·巴哈杜尔之摄政相争而国未裂；所征山邦皆固。', {
  'mil': PEER('Conquered from Sikkim to Kumaon and looted Tashilhunpo (1791); the Qing war (1792) came at the end: first among its neighbours.', '自锡金至库马盎皆克，1791年劫扎什伦布寺；清军之役（1792年）在末：称雄邻近。'),
  'tech': GUNT('Locally cast cannon and muskets for the standing army', '常备军之本地铸炮与火枪'),
  'soc': SOCR})
P('P01384-06', '0 0 0 - 0', 'Succession weak: quarrels in the royal house over the throne; the other tests ordinary.',
  '更替为弱：王室争位；余项一般。', {
  'econ': ('C', 'The pashmina transit trade between Kashmir and Tibet is one trade (§4.1 C); high-valley farming ordinary.', '克什米尔与西藏间之羊绒转运为单一贸易（§4.1 C）；高谷农耕一般。', 'D2', 'one'),
  'mil': ('C', 'Held its own until the Dogra conquest (1834) at the end (G4.1).', '守土至末年多格拉之征服（1834年）（G4.1）。', 'D1', 'end'),
  'cult': ('C', 'Gompas, wall paintings and the Ladakh Chronicles in the common Tibetan Buddhist forms (§4.3 C).', '寺院、壁画与《拉达克王统记》循藏传佛教通行之式（§4.3 C）。', 'D3', 'local'),
  'tech': GUNT('Forts and matchlocks', '堡垒与火绳枪'),
  'soc': ('C', 'No famine or toll of a tenth recorded; monastic and noble estates held the land (G9).', '未见饥荒或十分之一之死亡；寺院与贵族庄园占有土地（G9）。', 'D9', 'lab')})
P('P01390-10', '+ + 0 0 +', 'Order: no revolt; Administration: Raja Kesavadas and the revenue departments; Integration: the annexed principalities held.',
  '秩序：无乱；行政：罗阇·克沙瓦达斯与税务诸司；整合：所并诸邦皆固。', {
  'econ': ('B', 'The pepper monopoly, Alleppey port (1762) and new roads: above the ordinary economy of its age (§4.1 B).', '胡椒专卖、阿勒皮港（1762年）与新路：高于当世一般经济（§4.1 B）。', 'D9', 'fact'),
  'mil': ('C', "Held the Nedumkotta lines against Tipu (1789-1790) with the Company's help: held its own (§4.2 C).", '借东印度公司之助守内杜姆科塔防线拒提普（1789—1790年）：守土（§4.2 C）。', 'D1', 'held'),
  'cult': ('B', "Kathakali plays of the king's court (Balarama Bharatam): one court's form (A test, 3).", '国王宫廷之卡塔卡利剧（《巴拉罗摩婆罗多》）：一廷之形式（A的检验第3项）。', 'D9', 'fact'),
  'tech': GUNT('Fortified lines and a drilled army', '防线与操练之军'),
  'soc': SOCR})
P('P01393-03', '0 + 0 0 0', "Administration: de Boigne's brigades paid from assigned districts; Order ordinary under the wars with Jaipur, Jodhpur and the Rohillas; one strong test.",
  '行政：德布瓦涅诸旅以指定地区之赋供养；与斋浦尔、焦特布尔及罗希拉交战下秩序一般；仅一项为强。', {
  'econ': ('C', 'Malwa farming and assigned revenues are Governance (G3.1); no trade or craft above the ordinary recorded.', '马尔瓦农耕与指定岁入属治理（G3.1）；未见高于一般之商贸或工艺。', 'D2', 'g31'),
  'mil': PEER("De Boigne's brigades won at Patan and Merta (1790) and Lakheri (1793), but lost at Lalsot (1787): first among its neighbours.", '德布瓦涅诸旅胜于帕坦、梅尔塔（1790）与拉克里（1793），然败于拉尔索特（1787）：称雄邻近。'),
  'tech': GUNT('European-drilled brigades and the Agra gun foundry', '欧式操练诸旅与阿格拉铸炮厂')})
P('P01734-06', '0 0 - 0 0', "Law weak: the minister Salim Singh's exactions and killings; the other tests ordinary.",
  '法令为弱：大臣萨利姆·辛格之苛索与杀戮；余项一般。', {
  'econ': ('D', 'The Chalisa famine (1783-1784) and the decline of the caravan trade: a breakdown inside the phase (§4.1 D).', '“四十年饥荒”（1783—1784年）与商队贸易之衰：本阶段内之崩坏（§4.1 D）。', 'D12', 'chalE'),
  'mil': ('C', 'Lost outlying lands to Bikaner and Jodhpur but was not overrun (§4.2 D needs more).', '外围之地失于比卡内尔与焦特布尔，然未遭侵夺（§4.2 D须更甚）。', 'D1', 'noD'),
  'soc': CHAL('The Chalisa famine (1783-1784), with up to millions dead, struck Jaisalmer among the lands named in its record, and the phase ran on (G9.2).', '“四十年饥荒”（1783—1784年）死者以百万计，杰伊瑟尔梅尔在其灾区之列，阶段延续（G9.2）。')}, ('chalisa_famine',))
P('P01748-03', '0 0 0 0 0', "Tests ordinary: Sansar Chand ruled through a diwan and the hill chiefs; no revolt or broken succession before the Gorkha war.",
  '五项皆属一般：桑萨尔·昌德借迪万与山地诸酋理政；廓尔喀之战前未见叛乱或继承破裂。', {
  'econ': ('C', "Kangra valley farming and Sansar Chand's water channels: an ordinary agrarian economy (§4.1 C).", '康格拉河谷农耕与桑萨尔·昌德之水渠：一般农业经济（§4.1 C）。', 'D2', 'row'),
  'mil': ('B', 'Subdued Guler, Mandi and Chamba (1786-1794): first among its neighbours (A test, 2).', '降服古勒尔、曼迪与昌巴（1786—1794年）：称雄邻近（A的检验第2项）。', 'D9', 'fact'),
  'cult': ('B', "The Kangra school of painting at Sansar Chand's court: one court's school (A test, 3).", '桑萨尔·昌德宫廷之康格拉画派：一廷之流派（A的检验第3项）。', 'D3', 'court'),
  'soc': SOCR})
P('P01759-02', '0 0 0 0 0', 'Tests ordinary: a raja under regents with Maratha officers and the forts of the Ghats; no revolt or broken succession recorded.',
  '五项皆属一般：罗阇由摄政与马拉塔官员辅政，据西高止山诸堡；未见叛乱或继承破裂。', {
  'mil': ('D', 'British expeditions took its coastal forts (1765, 1792) to end its sea raids (§4.2 D: invader named).', '英军两度远征夺其沿海诸堡（1765、1792年）以止海掠（§4.2 D：写明入侵者）。', 'D1', 'overrun'),
  'tech': GUNT('Cavalry, matchlocks and artillery', '骑兵、火绳枪与火炮'),
  'soc': SOCR})
P('P01761-01', '0 0 0 0 0', 'Tests ordinary: the mir with a wazir and village headmen; tribute to the Qing lay outside its own rule.',
  '五项皆属一般：米尔与瓦齐尔及村长；向清朝纳贡在其自治之外。', {
  'econ': ('C', 'Farming and herding in high valleys with caravan and slave trade: small or poor is not a breakdown (G2).', '高谷农牧兼商队与奴隶贸易：狭小贫瘠不等于崩坏（G2）。', 'D2', 'size'),
  'cult': ('D', 'An oral Burusho culture with little lasting record (§4.3 D).', '口传之布鲁绍文化，少有传世记录（§4.3 D）。', 'D9', 'fact'),
  'soc': ('C', 'Slave raiding and sale of captives are named; no famine or toll of a tenth recorded (G9.1).', '写明劫掠与贩卖俘虏；未见饥荒或十分之一之死亡（G9.1）。', 'D6', 'bond')})
# ---- Southern Europe
P('P00579-08', '0 + 0 0 +', 'Administration: the intendants, the Ensenada cadastre and the census of 1787; Integration: the American intendancies (1782-1786) held the empire.',
  '行政：督察官、恩塞纳达地籍与1787年人口普查；整合：美洲诸督察区（1782—1786年）维系帝国。', {
  'econ': ('B', 'Free trade with the Indies (1778) and the royal manufactures: above the ordinary, below Britain and France (§4.1 B).', '与西印度自由贸易（1778年）与王家工场：高于一般，不及英、法（§4.1 B）。', 'D9', 'fact'),
  'mil': ('B', 'Took Minorca and Florida (1781-1783), but was beaten by France (1793-1795): below Britain and France.', '取米诺卡与佛罗里达（1781—1783年），然1793—1795年败于法国：不及英、法。', 'D9', 'fact'),
  'cult': ('B', "Goya, Jovellanos and the royal academies: a regional centre of art and letters (§4.3 B).", '戈雅、霍韦利亚诺斯与诸王家学院：区域性艺术与文学中心（§4.3 B）。', 'D9', 'fact'),
  'tech': ('B', "Malaspina's voyage, the botanical expeditions and the royal factories: science above the ordinary (§4.4 B).", '马拉斯皮纳之航行、植物学考察与王家工场：科学高于一般（§4.4 B）。', 'D9', 'sciB'),
  'soc': ('C', 'The rising of Túpac Amaru II (1780-1783) killed up to 100,000, a small share of the monarchy (G9.2); no famine of a tenth.', '图帕克·阿马鲁二世起事（1780—1783年）死者至多十万，占全国甚小（G9.2）；未见大饥荒。', 'D6', 'tupac')}, ('tupac_amaru_rising',))
P('P00702-16', '0 + + 0 0', 'Administration: the intendants and the Piedmont cadastre; Law: the Royal Constitutions (1770); Savoy and Nice lost to France (1792) is Military.',
  '行政：督察官与皮埃蒙特地籍；法令：《王家宪章》（1770年）；1792年失萨伏依与尼斯于法国属军事。', {
  'econ': ('B', "Piedmont's organzine silk, the finest in Europe, and the irrigated rice of the plain: above the ordinary (§4.1 B).", '皮埃蒙特之经丝为欧洲之最，平原有灌溉稻作：高于一般（§4.1 B）。', 'D9', 'fact'),
  'mil': ('C', 'At peace to 1792; the loss of Savoy and Nice and the defeat by Bonaparte (1796) came at the end (G4.1).', '至1792年无战事；失萨伏依与尼斯及1796年败于波拿巴皆在末（G4.1）。', 'D1', 'end')})
P('P00788-04', '- 0 0 - 0', 'Order weak: the Viva Maria risings (1799); Succession weak: the grand duke driven out by the French (1799).',
  '秩序为弱：“万岁玛利亚”起事（1799年）；更替为弱：大公为法军所逐（1799年）。', {
  'mil': OVR('A small army; occupied by the French (1799, 1800) and by Austria between (§4.2 D: invaders named).', '军力薄弱；为法军所占（1799、1800年），其间为奥军所据（§4.2 D：写明入侵者）。'),
  'soc': ('C', 'The Viva Maria risings and French requisitions (1799) are named; no famine or toll of a tenth recorded (G9.2).', '写明“万岁玛利亚”起事与法军征发（1799年）；未见饥荒或十分之一之死亡（G9.2）。', 'D6', 'notoll')})
P('P00788-11', '+ + + + 0', 'Order: no revolt; Administration: the communal reform (1774); Law: the Leopoldine code (1786) ended torture and death; Succession by rule (1790).',
  '秩序：无乱；行政：1774年地方改革；法令：《利奥波德法典》（1786年）废酷刑与死刑；更替依制。', {
  'mil': ('C', 'Leopold cut the army and kept neutral; no invasion recorded (§4.2 D needs more).', '利奥波德裁军守中立；未见入侵（§4.2 D须更甚）。', 'D1', 'noD'),
  'cult': ('B', "The Uffizi opened to the public (1769) and the Tuscan reformers: a regional centre of art and learning (§4.3 B).", '乌菲兹向公众开放（1769年）与托斯卡纳改革家：区域性艺术与学术中心（§4.3 B）。', 'D9', 'fact'),
  'soc': ('B', 'Hospitals reformed, foundling and poor relief reorganised and the grain trade freed: livelihood facts of the phase (§4.6 B).', '医院改革，育婴与济贫重整，粮食贸易开放：本阶段之生计事实（§4.6 B）。', 'D9', 'fact')})
P('P00793-03', '0 0 0 0 -', 'Integration weak: French troops held the duchy; the duke kept his court and officials, no revolt recorded.',
  '整合为弱：法军据公国；公爵保其宫廷与官员，未见叛乱。', {
  'mil': OVR('Occupied by the French from 1796 and made to pay war levies (§4.2 D: invader named).', '1796年起为法军所占并被迫纳军费（§4.2 D：写明入侵者）。')})
P('P00793-12', '', '', '', {
  'mil': ('C', 'A small army and neutrality; no invasion recorded before 1796 (§4.2 D needs more).', '军力薄弱，守中立；1796年前未见入侵（§4.2 D须更甚）。', 'D1', 'noD'),
  'cult': ('B', "Bodoni's press, whose types were copied across Europe, and the Palatine Library: one press and one library (A test, 3).", '博多尼印坊（其字体为欧洲各地仿用）与帕拉蒂纳图书馆：一坊一馆（A的检验第3项）。', 'D9', 'fact')})
P('P02217-08', '0 + + 0 0', "Administration: the Lombard cadastre and Joseph II's council of government; Law: the reformed courts; the other tests ordinary.",
  '行政：伦巴第地籍与约瑟夫二世之政务会议；法令：改革之法院；余项一般。', {
  'econ': ('B', 'Irrigated Lombard farming, rice and silk: above the ordinary economy of its age (§4.1 B).', '伦巴第灌溉农业、稻与丝：高于当世一般经济（§4.1 B）。', 'D9', 'fact'),
  'mil': PAT('No army of its own; defended by Austria until the French conquest (1796) (§4.2 D: patron named).', '无自有之军；赖奥地利保卫，至1796年为法军所征服（§4.2 D：写明庇护者）。')})
P('P02221-01', '0 0 0 0 0', 'Tests ordinary: the Bushati household ruled through tribal alliances, nominally under the Porte; no strength or failure recorded.',
  '五项皆属一般：布沙蒂家族借部落联盟统治，名义上属奥斯曼；未见突出或失败。', {
  'mil': ('B', 'Kara Mahmud beat Ottoman expeditions (1785-1787) and Venetian forces: first among its neighbours (A test, 2).', '卡拉·马哈茂德击败奥斯曼讨伐（1785—1787年）与威尼斯军：称雄邻近（A的检验第2项）。', 'D9', 'fact'),
  'tech': ('C', 'Without evidence pointing up or down: the ordinary toolkit of its age (G5).', '无证据显示高低：当世通行技术（G5）。', 'D4', 'def'),
  'soc': ('C', 'Raids and blood feuds are named; no famine or toll of a tenth recorded (G9.2).', '写明劫掠与血仇；未见饥荒或十分之一之死亡（G9.2）。', 'D6', 'livd')})
# ---- Southeast Asia
P('P00887-05', '+ 0 0 0 0', 'Order: no revolt of note before the Mon rising (1773); Lan Na lost to Siam (1775); the coup of 1782 ended the phase.',
  '秩序：1773年孟人起事前无重大叛乱；兰纳失于暹罗（1775年）；1782年政变终本阶段。', {
  'mil': ('A', 'Took Ayutthaya (1767) and threw back four Qing invasions (1765-1769): stood against Qing, the leading army of its age.', '取阿瑜陀耶（1767年），四度击退清军（1765—1769年）：与当世最强之清军相抗。', 'D1', 'cmp'),
  'cult': ('B', 'Siamese court artists and dramas taken to Ava gave Burma the yodaya songs and the Ramayana stage: forms of its own neighbourhood.', '暹罗宫廷艺人与戏剧移至阿瓦，缅甸遂有“由达耶”歌与罗摩衍那剧：影响限于邻近。', 'D9', 'fact'),
  'tech': GUNT('Portuguese and Indian gunners, cast cannon and forts', '葡萄牙与印度炮手、铸炮与堡垒')})
P('P00891-03', '+ 0 0 0 0', "Order: the rival regimes put down by 1770 and none rose after; Taksin's deposition (1782) ended the phase; one strong test (G8.3).",
  '秩序：1770年前平定诸对立政权，此后无起事；1782年达信被废终本阶段；仅一项为强（G8.3）。', {
  'mil': PEER('Reunited Siam, threw back the Burmese (1775-1776) and took Vientiane (1779): first among its neighbours (A test, 2).', '统一暹罗，击退缅军（1775—1776年），1779年取万象：称雄邻近（A的检验第2项）。'),
  'tech': GUNT('Firearms with foreign gunners, cast cannon and brick forts', '火器与外籍炮手、铸炮与砖堡')})
P('P00897-04', '', '', '', {})
P('P00898-01', '- 0 0 0 0', 'Order weak: war with the Nguyễn lords for the south; the other tests ordinary under the three brothers.',
  '秩序为弱：与阮主争南方之战；三兄弟治下余项一般。', {
  'mil': PEER('Beat the Nguyễn, the Siamese at Rạch Gầm (1785) and the Trịnh (1786): first among its neighbours (A test, 2).', '败阮主，1785年于沥涔败暹罗，1786年败郑主：称雄邻近（A的检验第2项）。')})
P('P00898-02', '- 0 0 0 -', "Order weak: war with Nguyễn Ánh's rival state; Integration weak: Nhạc's realm at Quy Nhơn apart and the brothers at war (1787).",
  '秩序为弱：与阮福映之对立政权交战；整合为弱：阮岳之归仁独立，兄弟相攻（1787年）。', {
  'mil': PEER('Routed the Qing at Ngọc Hồi-Đống Đa (1789), one victory, then lost the south to the Nguyễn (A test, 3).', '1789年于玉回—栋多大败清军，仅此一捷，其后失南方于阮氏（A的检验第3项）。')})
P('P00899-04', '+ + + 0 0', 'Order: no revolt; Administration: the ministries and corvée registers rebuilt; Law: the old laws revised into the Three Seals Law (1805).',
  '秩序：无乱；行政：重建诸部与役丁簿籍；法令：旧法修订为《三印法典》（1805年）。', {
  'mil': PEER('Threw back the Nine Armies (1785-1786) and ruled Lan Na and the Lao states: first among its neighbours (A test, 2).', '击退九路缅军（1785—1786年），统辖兰纳与老挝诸邦：称雄邻近（A的检验第2项）。'),
  'tech': GUNT('Firearms with foreign gunners, cast cannon and brick forts', '火器与外籍炮手、铸炮与砖堡')})
P('P00917-10', '- + 0 0 0', "Order weak: war with the Tây Sơn state; Administration: Gia Định's rice levy and officials ran the war; one strong test.",
  '秩序为弱：与西山政权交战；行政：嘉定之稻米征收与官员支撑战争；仅一项为强。', {
  'mil': PEER('A new fleet and drilled army beat the Tây Sơn at Thị Nại (1801) and took Phú Xuân: first among its neighbours.', '新舰队与操练之军1801年于施耐败西山，取富春：称雄邻近。'),
  'tech': GUNT("Saigon's Vauban-style citadel (1790) and European-built ships", '西贡沃邦式城堡（1790年）与欧式舰船')})
P('P01638-01', '', '', '', {})
# ---- West Africa
P('P00806-07', '+ 0 0 0 0', "Order: no civil war after Gaha's fall (1774); Awole's forced suicide (1796) ended the phase; one strong test (G8.3).",
  '秩序：加哈倒台（1774年）后无内战；阿沃莱被迫自尽（1796年）终本阶段；仅一项为强（G8.3）。', {
  'econ': ('B', 'Markets of Oyo-Ile and the trade through Porto-Novo: above the ordinary; its area is graded under Area (G2).', '奥约伊莱之市场与经波多诺伏之贸易：高于一般；疆域计入面积（G2）。', 'D2', 'size'),
  'mil': ('C', 'Beaten by Borgu (1783) and Nupe (1791), though Dahomey still paid tribute: held its own (§4.2 C).', '1783年败于博尔古，1791年败于努佩，然达荷美仍纳贡：守土（§4.2 C）。', 'D9', 'fact')})
P('P00815-07', '0 + 0 0 +', 'Administration: appointed officials paired with royal women and a count of the people; Integration: Allada and Whydah held; the rest ordinary.',
  '行政：委任官员与王室女官相配，并清点人口；整合：阿拉达与维达皆固；余项一般。', {
  'econ': ('B', "Whydah's slave trade, the largest royal income: one trade, not a leading economy (the rung; S416 D5).", '维达之奴隶贸易为王室最大收入：单一贸易，非领先经济（阶梯；S416 D5）。', 'D7', 'rungE8'),
  'mil': ('B', 'Women soldiers and musket regiments beat the Mahi, while Dahomey paid tribute to Oyo: first among its neighbours (the rung).', '女兵与火枪团败马希人，同时向奥约纳贡：称雄邻近（阶梯）。', 'D7', 'rungE8'),
  'soc': ('C', 'Captives sold and sacrificed at the Customs: bondage and slave raiding count against B only (G9.1).', '俘虏于年祭中出售与献祭：人身依附与劫掠仅为评B之减分（G9.1）。', 'D7', 'rungE8')})
P('P00857-05', '+ + 0 0 0', "Order: no civil war in metropolitan Asante; Administration: Kwadwo's appointed officials, the treasury and the great roads; the rest ordinary.",
  '秩序：阿散蒂本部无内战；行政：夸德沃之委任官员、国库与大道；余项一般。', {
  'econ': ('B', 'Gold dust as currency and the kola trade to Hausaland through Salaga; northern tribute is Military (G3.1).', '金砂为币，经萨拉加向豪萨地区之可乐果贸易；北方贡赋属军事（G3.1）。', 'D9', 'conq'),
  'mil': PEER('Took Dagomba (1772) and held Gonja and the north: first among its neighbours (A test, 2).', '取达贡巴（1772年），控贡贾与北方：称雄邻近（A的检验第2项）。')})
P('P00865-05', '0 0 0 0 -', 'Integration weak: separate Watara war houses held their own fiefs; the other tests ordinary.',
  '整合为弱：瓦塔拉诸战家各据封地；余项一般。', {
  'soc': ('C', 'No famine or toll of a tenth recorded; nobles, castes and slaves: bondage counts against B only (G9.1).', '未见饥荒或十分之一之死亡；贵族、种姓与奴隶：人身依附仅为评B之减分（G9.1）。', 'D9', 'lab')})
P('P00866-02', '+ 0 0 0 0', "Order: no civil war under Ngolo Diarra's line after 1766; the other tests ordinary: one strong test (G8.3).",
  '秩序：1766年后恩戈洛·迪亚拉一系治下无内战；余项一般：仅一项为强（G8.3）。', {
  'mil': PEER('Took Timbuktu and Massina with a powerful cavalry: first among its neighbours (A test, 2).', '以强大骑兵取廷巴克图与马西纳：称雄邻近（A的检验第2项）。'),
  'cult': ('C', 'Bambara cults and a capital admired by Mungo Park (1796); a city is not a form others took up (§4.3 C).', '班巴拉诸教与蒙戈·帕克所赞之都（1796年）；城市非他族所取法之形式（§4.3 C）。', 'D3', 'one')})
P('P00875-04', '0 0 + 0 0', 'Law: sharia courts under the almamy and council; the other tests ordinary: one strong test (G8.3).',
  '法令：伊玛目与议事会治下之伊斯兰法庭；余项一般：仅一项为强（G8.3）。', {
  'econ': ('C', 'Herding and slave-worked farms with trade to the coast: an ordinary economy (§4.1 C).', '畜牧与奴隶耕作之农田，兼与沿海贸易：一般经济（§4.1 C）。', 'D2', 'row'),
  'mil': PEER("Ibrahima Sori's victories over the Wassulu and the coast peoples: first among its neighbours (A test, 2).", '易卜拉欣·索里胜瓦苏卢与沿海诸族：称雄邻近（A的检验第2项）。')})
P('P00894-01', '0 0 + 0 0', 'Law: clerical courts and sharia under the elected almamy; the other tests ordinary: one strong test (G8.3).',
  '法令：民选伊玛目治下之教士法庭与伊斯兰法；余项一般：仅一项为强（G8.3）。', {
  'econ': ('C', 'Tolls taken from the French river trade are tribute, Military (G3.1); flood farming ordinary.', '向法国河上贸易收取之通行费属贡赋，计入军事（G3.1）；泛滥地农耕一般。', 'D2', 'conq'),
  'cult': ('B', 'The Futa Toro revolution, a model for the later jihads of Sokoto and Masina: origin credit within its own neighbourhood.', '富塔托罗之革命为其后索科托与马西纳圣战之楷模：计源起之功，影响限于邻近。', 'D9', 'origin'),
  'soc': ('C', 'Muslims protected from sale abroad (1785), but slavery widespread (G9.1); no relief or schooling above the ordinary.', '穆斯林免于外卖（1785年），然奴隶制普遍（G9.1）；未见高于一般之赈济或教育。', 'D6', 'liv')})
P('P02265-03', '0 0 0 0 0', "Tests ordinary: the etsu over the Beni chiefs and the Kede river lords; Ma'azu's long reign without a recorded civil war.",
  '五项皆属一般：埃楚统贝尼诸酋与凯德河上领主；马阿祖长期在位，未见内战。', {
  'econ': ('B', 'A crossroads of the middle Niger: river trade, cloth and glass beads above the ordinary economy of its age (§4.1 B).', '尼日尔河中游之交汇：河运、布匹与玻璃珠，高于当世一般经济（§4.1 B）。', 'D9', 'fact'),
  'tech': ('C', 'Glass beads and brass work are art crafts, credited under Culture (G3.1): the ordinary toolkit of its age.', '玻璃珠与铜器属工艺美术，计入文化（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P02298-01', '0 0 0 0 0', 'Tests ordinary: a new Pepple dynasty with new house chiefs; no civil war or broken succession recorded.',
  '五项皆属一般：新立之佩普尔王朝与新家族首领；未见内战或继承破裂。', {
  'econ': ('B', 'A chief slave port of the Bight of Biafra: one trade, B at most (S416 D5).', '比夫拉湾主要奴隶港之一：单一贸易至多为B（S416 D5）。', 'D2', 'oneres'),
  'mil': ('B', 'War canoes with bow cannon beat its delta rivals: first among its neighbours (A test, 2).', '船首装炮之战舟胜三角洲诸敌：称雄邻近（A的检验第2项）。', 'D9', 'peer')})
P('P02311-02', '0 0 0 + 0', 'Succession: the kingship rotated among seven towns by rule; the other tests ordinary: one strong test (G8.3).',
  '更替：王位依制轮于七镇；余项一般：仅一项为强（G8.3）。', {
  'econ': ('C', 'Tolls on the Gambia trade at Barra are tribute (G3.1); farming and the slave trade ordinary.', '巴拉对冈比亚河贸易之通行费属贡赋（G3.1）；农耕与奴隶贸易一般。', 'D2', 'conq')})
# ---- West Asia
P('P00730-09', '- 0 0 - 0', 'Order weak: civil war between David II and Solomon II (1789-1792); Succession weak: the throne taken with an outside army.',
  '秩序为弱：大卫二世与所罗门二世内战（1789—1792年）；更替为弱：借外军夺位。', {
  'mil': PAT('Solomon II was set up by Heraclius II of Kartli-Kakheti, and the pashas of Akhaltsikhe raided (§4.2 D: patron named).', '所罗门二世由卡特利-卡赫季之赫拉克利乌斯二世扶立，阿哈尔齐赫帕夏劫掠（§4.2 D：写明庇护者）。')})
P('P00846-04', '- 0 0 - 0', "Order weak: war among Urayar's sons; Succession weak: the shaykhs deposed by their brothers.",
  '秩序为弱：乌赖尔诸子相攻；更替为弱：谢赫为兄弟所废。', {
  'mil': OVR('Repeatedly raided by the Saudis and lost al-Hasa to them (1793-1796) (§4.2 D: invader named).', '屡遭沙特劫掠，失哈萨于沙特（1793—1796年）（§4.2 D：写明入侵者）。')})
P('P00879-02', '0 - 0 0 -', "Administration weak: a blind shah at Mashhad amid tribal chiefs; Integration weak: Khorasan's khans independent; Order ordinary.",
  '行政为弱：马什哈德之盲眼沙阿处诸部酋之间；整合为弱：呼罗珊诸汗自立；秩序一般。', {
  'mil': PAT('Mashhad held under the protection of the Durrani shahs (§4.2 D: patron named).', '马什哈德赖杜兰尼诸沙阿保护而存（§4.2 D：写明庇护者）。')})
P('P00886-02', '- 0 0 - -', 'Order weak: civil war among the Zands and with the Qajars; Succession weak: five rulers in fifteen years; Integration weak.',
  '秩序为弱：赞德内战并与恺加交战；更替为弱：十五年五主；整合为弱。', {
  'soc': ('C', "Kerman's sack and the blinding of its men (1794) came at the end, a city's toll (G4.1, G9.2).", '克尔曼之劫与男丁致盲（1794年）在阶段末，且属一城之数（G4.1、G9.2）。', 'D6', 'bdend')})
P('P00886-04', '+ 0 0 0 +', "Order: Iran outside Khorasan at peace from 1765; Integration: the provinces held under the vakil's governors; the rest ordinary.",
  '秩序：1765年后呼罗珊以外之伊朗安定；整合：诸省由摄政之总督统辖；余项一般。', {
  'econ': ('B', "Shiraz's Vakil bazaar and the Gulf trade through Bushehr after the wars: above the ordinary economy of its age (§4.1 B).", '战后设拉子之摄政巴扎与经布什尔之海湾贸易：高于当世一般经济（§4.1 B）。', 'D9', 'fact'),
  'cult': ('B', "The Vakil mosque, bazaar and baths at Shiraz: one monument group (A test, 3).", '设拉子之摄政清真寺、巴扎与浴室：一组建筑（A的检验第3项）。', 'D9', 'one'),
  'soc': ('C', 'A remembered peace after the Afsharid wars; no relief or schooling above the ordinary is recorded (G9.3).', '阿夫沙尔战乱后之太平为人所忆；未见高于一般之赈济或教育（G9.3）。', 'D6', 'liv')})
P('P00888-01', '0 0 0 0 0', 'Tests ordinary: the Sabah ruler with the merchant families; no revolt or broken succession recorded.',
  '五项皆属一般：萨巴赫统治者与商人家族共治；未见叛乱或继承破裂。', {
  'mil': ('C', 'Beat the Bani Kaab at sea (1783) and held its town; no conquest by others recorded (§4.2 C).', '1783年海上败巴尼卡布，守其城；未见为他国所征服（§4.2 C）。', 'D1', 'noD')})
P('P00889-03', '0 0 0 0 0', 'Tests ordinary: the Al Nahyan shaykhs ruled the Bani Yas from Abu Dhabi town (1793); no broken succession recorded before 1816.',
  '五项皆属一般：阿勒纳哈扬谢赫自阿布扎比城统巴尼亚斯（1793年）；1816年前未见继承破裂。', {
  'mil': ('C', 'Held its pearling banks and towns among the Gulf powers; no conquest recorded (§4.2 C).', '于海湾诸强间守其采珠场与城镇；未见被征服（§4.2 C）。', 'D1', 'noD')})
P('P00890-01', '0 + 0 0 0', "Administration: Heraclius II's standing levy (morige) and court reforms; Lezgian raids kept Order ordinary; one strong test (G8.3).",
  '行政：赫拉克利乌斯二世之轮值常备军与司法改革；列兹金人劫掠使秩序一般；仅一项为强（G8.3）。', {
  'mil': ('B', 'Beat the Lezgian raiders and made Erivan and Ganja tributary (1760s-1780s): first among its neighbours (A test, 2).', '击退列兹金劫掠者，使埃里温与占贾纳贡（1760至1780年代）：称雄邻近（A的检验第2项）。', 'D9', 'peer')})
P('P00903-05', '- 0 0 0 0', 'Order weak: civil war with the Zands until 1794; the other tests ordinary; his murder (1797) ended the phase.',
  '秩序为弱：与赞德内战至1794年；余项一般；1797年遇刺终本阶段。', {
  'mil': PEER('Reunited Iran, sacked Kerman (1794) and Tiflis (1795): first among its neighbours, below Russia (A test, 2).', '统一伊朗，劫克尔曼（1794年）与第比利斯（1795年）：称雄邻近，不及俄国（A的检验第2项）。'),
  'soc': ('C', "Kerman's men blinded (1794) and Tiflis sacked: a city's toll, a small share of Iran (G9.2 reading 2).", '克尔曼男丁致盲（1794年），第比利斯遭劫：一城之数，占伊朗甚小（G9.2读法二）。', 'D6', 'cap2')})
P('P01970-03', '0 0 0 0 0', 'Tests ordinary: Kelesh Bey ruled the Abkhaz nobility from Sukhum under the Porte; no revolt recorded before his murder (1808).',
  '五项皆属一般：克列什贝伊自苏呼米统阿布哈兹贵族，名属奥斯曼；1808年遇刺前未见叛乱。')
P('P01971-01', '0 0 0 0 0', 'Tests ordinary: Hasan Ali Khan and his successors ruled through the begs of Erivan; no civil war recorded.',
  '五项皆属一般：哈桑·阿里汗及其后继者借埃里温诸伯克理政；未见内战。', {
  'mil': PAT('Paid tribute to Heraclius II of Kartli-Kakheti from the 1760s (§4.2 D: patron named).', '1760年代起向卡特利-卡赫季之赫拉克利乌斯二世纳贡（§4.2 D：写明宗主）。')})
P('P01973-01', '0 0 0 0 0', "Tests ordinary: Shahverdi Khan's line ruled Ganja through its begs; Javad Khan held it until the Russian storm (1804).",
  '五项皆属一般：沙赫韦尔迪汗一系借诸伯克治占贾；贾瓦德汗守至1804年俄军攻城。', {
  'mil': PAT('Paid tribute to Heraclius II of Kartli-Kakheti (1780s); taken by Russia (1804) at the end (§4.2 D: patron named).', '1780年代向赫拉克利乌斯二世纳贡；1804年为俄国所取，在末（§4.2 D：写明宗主）。')})
P('P01975-02', '0 0 0 0 0', 'Tests ordinary: Aghasi Khan and Mostafa Khan ruled Shamakhi through the begs; no civil war recorded.',
  '五项皆属一般：阿加西汗与穆斯塔法汗借诸伯克治舍马基；未见内战。', {
  'mil': PAT('Kept under Fath-Ali Khan of Quba until his death (1789) (§4.2 D: patron named).', '受古巴之法塔赫·阿里汗节制至其卒（1789年）（§4.2 D：写明宗主）。')})
P('P01977-01', '0 0 0 0 0', "Tests ordinary: the khans ruled Baku's oil and salt works through the begs; no civil war recorded.",
  '五项皆属一般：诸汗借伯克经营巴库之油盐；未见内战。', {
  'mil': PAT('Dependent on Fath-Ali Khan of Quba from 1768 until his death (1789) (§4.2 D: patron named).', '1768年起依附古巴之法塔赫·阿里汗，至其卒（1789年）（§4.2 D：写明宗主）。')})
P('P01978-01', '0 0 0 0 0', 'Tests ordinary: Qara Khan and Mir-Mostafa Khan ruled Talysh through the begs; no civil war recorded.',
  '五项皆属一般：卡拉汗与米尔·穆斯塔法汗借诸伯克治塔雷什；未见内战。', {
  'mil': ('C', 'Held its forests and coast between Quba, Gilan and the Qajars; no conquest recorded (§4.2 C).', '于古巴、吉兰与恺加之间守其林地与海岸；未见被征服（§4.2 C）。', 'D1', 'noD')})
P('P01979-01', '0 0 0 - 0', 'Succession weak: Kangarlu khans installed and removed by Erivan, Karabakh and the Qajars; the other tests ordinary.',
  '更替为弱：坎加尔卢诸汗由埃里温、卡拉巴赫与恺加废立；余项一般。', {
  'mil': PAT('Khans set up by Ibrahim Khalil of Karabakh and by the Qajars in turn (§4.2 D: patrons named).', '诸汗先后由卡拉巴赫之易卜拉欣·哈利勒与恺加扶立（§4.2 D：写明宗主）。')})
# ---- Western Europe
P('P00812-06', '0 0 0 0 0', "Tests ordinary: the hereditary stadtholderate (1747) ruled with the States; the Patriot troubles (1785-1787) came late.",
  '五项皆属一般：世袭执政（1747年）与三级会议共治；爱国者之乱（1785—1787年）在后。', {
  'econ': ('A', 'Amsterdam lent to the governments of Europe and the Dutch earned the highest incomes per head: with Britain a leading economy.', '阿姆斯特丹放贷于欧洲诸国政府，荷兰人均收入最高：与英国同为领先经济。', 'D2', 'cmp'),
  'mil': ('C', 'A navy beaten in the Fourth Anglo-Dutch War (1780-1784); the Prussian march (1787) was called in by the stadtholder: held its own.', '海军败于第四次英荷战争（1780—1784年）；1787年普军乃执政所招：守土。', 'D9', 'fact'),
  'cult': ('B', "Dutch presses printed the French Enlightenment's banned books and the Patriot press: a centre of letters within its neighbourhood.", '荷兰印坊刊行法国启蒙禁书与爱国者报刊：影响限于邻近之文学中心。', 'D9', 'fact'),
  'tech': ('B', 'Wind-driven sawmills and drainage mills and steam pumps tried in the polders (1787): above the ordinary, behind Britain.', '风力锯木与排水风车及圩田试用蒸汽泵（1787年）：高于一般，落后于英国。', 'D9', 'reg'),
  'soc': ('B', 'Town poor relief, orphanages and literacy above half of adults in every province: livelihoods above the ordinary (§4.6 B).', '各省之城市济贫、孤儿院与过半成人识字：生计高于一般（§4.6 B）。', 'D9', 'fact')})
P('P00859-02', '+ + + 0 +', 'Order: no revolt in Great Britain; Administration: the excise and the sinking fund (1786); Law: the common-law courts; Integration: Scotland held.',
  '秩序：大不列颠无乱；行政：消费税与偿债基金（1786年）；法令：普通法法院；整合：苏格兰稳固。', {
  'econ': ('A', "Cotton mills, canals and the world's largest trade, with London the centre of credit: with Qing the leading economy.", '棉纺厂、运河与世界最大之贸易，伦敦为信贷中心：与清同为领先经济。', 'D2', 'cmp'),
  'mil': ('A', 'Lost America but kept naval mastery (the Saintes 1782, the Nile 1798): with France and Russia the strongest power.', '失美洲而保海上霸权（1782年桑特、1798年尼罗河）：与法、俄同列最强。', 'D1', 'cmp'),
  'cult': ('A', 'Smith, Gibbon, Burke and Johnson, read across Europe and its colonies: with France a world centre of thought.', '斯密、吉本、伯克与约翰逊，欧洲及其殖民地皆读：与法国同为世界思想中心。', 'D3', 'cmp'),
  'tech': ('S', "Watt's engine, Arkwright's mill and Cort's iron began the Industrial Revolution, taken up across continents: a defining case.", '瓦特蒸汽机、阿克赖特水力纺纱厂与科特炼铁开工业革命，传至各大洲：全史典范。', 'D4', 'brS'),
  'soc': ('B', "Parish relief under the Old Poor Law, Gilbert's Act (1782) and Speenhamland (1795): relief beyond the ordinary (§4.6 B).", '旧济贫法之教区救济、吉尔伯特法（1782年）与斯宾汉姆兰制（1795年）：救济高于一般。', 'D9', 'fact')})
P('P00904-01', '- + - - 0', 'Order weak: the Vendée and the federalist risings; Administration: the levée en masse; Law weak: the Law of Suspects; Succession weak: the purges and Thermidor.',
  '秩序为弱：旺代与联邦派起事；行政：全民征兵；法令为弱：嫌疑犯法；更替为弱：清洗与热月政变。', {
  'mil': ('A', 'The levée en masse beat the First Coalition (Fleurus, 1794): with Britain and Russia the strongest arms of its age.', '全民征兵击败第一次反法同盟（弗勒吕斯，1794年）：与英、俄同为当世最强。', 'D1', 'cmp'),
  'cult': ('A', 'Paris with London the centre of European letters: David, the Louvre opened (1793) and republican forms copied by the sister republics.', '巴黎与伦敦同为欧洲文学中心：大卫、卢浮宫开放（1793年），姊妹共和国仿其共和形式。', 'D3', 'cmp'),
  'tech': ('A', "Chappe's semaphore (1794), the metre and the École polytechnique (1794), with Lavoisier's chemistry: with Britain at the frontier.", '沙普之信号机（1794年）、米制与综合理工学院（1794年），兼拉瓦锡之化学：与英国同处前沿。', 'D4', 'cmp'),
  'soc': ('C', 'The Vendée war and the Terror killed some 200,000-250,000 of 28 million, under a tenth (G9.2); repression is not graded (G9).', '旺代战争与恐怖统治死者约二十至二十五万，占二千八百万不及十分之一（G9.2）；镇压不评分（G9）。', 'D6', 'vend')})
P('P00904-02', '0 0 0 - 0', 'Succession weak: the coups of Fructidor (1797) and Floréal (1798) undid elections; the other tests ordinary; Brumaire ended the phase.',
  '更替为弱：果月（1797年）与花月（1798年）政变推翻选举；余项一般；雾月政变终本阶段。', {
  'econ': ('C', 'The two-thirds bankruptcy (1797) and the mandats\' collapse ended paper money, but farming and trade went on (§4.1 C).', '三分之二破产（1797年）与土地票崩溃终结纸币，然农商未断（§4.1 C）。', 'D9', 'fact'),
  'mil': ('A', "Bonaparte's Italian campaign and Campo Formio (1797): with Britain and Russia the strongest arms of its age.", '波拿巴之意大利战役与坎波福米奥和约（1797年）：与英、俄同为当世最强。', 'D1', 'cmp'),
  'cult': ('A', 'The Institut de France (1795) and the scholars of the Egyptian expedition: with Britain a world centre of learning.', '法兰西学院（1795年）与埃及远征之学者：与英国同为世界学术中心。', 'D3', 'cmp'),
  'tech': ('A', 'The metric system made law (1795, 1799), the Conservatoire des arts et métiers and Monge and Laplace: with Britain at the frontier.', '米制入法（1795、1799年）、国立工艺学院与蒙日、拉普拉斯：与英国同处前沿。', 'D4', 'cmp'),
  'soc': ('C', "No famine or toll of a tenth recorded; the mandats' inflation and brigandage hit livelihoods (G9.2).", '未见饥荒或十分之一之死亡；土地票之通胀与盗匪害及生计（G9.2）。', 'D9', 'lab')})
P('P00905-01', '0 0 0 0 0', 'Tests ordinary: the National Assembly governed, deadlocked over a unitary constitution; the coup of 1798 ended the phase.',
  '五项皆属一般：国民议会理政，于单一制宪法相持不下；1798年政变终本阶段。', {
  'econ': ('C', "The British blockade crippled Amsterdam's trade and finance (1795-1798): no longer above the ordinary (G1).", '英国封锁重创阿姆斯特丹之贸易与金融（1795—1798年）：已不高于一般（G1）。', 'D2', 'g1all'),
  'mil': OVR('Its fleet lost at Camperdown (1797) and French troops kept in the land (§4.2 D: invader and patron named).', '舰队覆于坎珀当（1797年），法军驻于境内（§4.2 D：写明入侵者与庇护者）。'),
  'tech': ('B', 'Dutch wind-driven sawmills and drainage mills: above the ordinary technology of its age, behind Britain (§4.4 B).', '荷兰风力锯木与排水风车：高于当世通行技术，落后于英国（§4.4 B）。', 'D9', 'reg'),
  'soc': ('C', 'Equal rights for Catholics and Jews (1796) are rights, not livelihoods (G9); the blockade years add no relief above the ordinary.', '天主教徒与犹太人平权（1796年）属权利，非生计（G9）；封锁年间未见高于一般之救济。', 'D6', 'liv')})

# ================================================================ THE REST (151 phases), by rule
REST = {}
Q('P00694-05', '0 0 0 0 0', 'Tests ordinary: the hill administration kept while the lowland revenue was owed to Bengal; no civil war recorded.',
  '五项皆属一般：山地行政如故，低地之赋则欠孟加拉；未见内战。')
Q('P00768-06', '0 0 0 0 0', 'Tests ordinary: the Qongrat inaqs governed through puppet Chinggisid khans; no civil war recorded.',
  '五项皆属一般：宏吉剌部伊纳克借傀儡成吉思汗裔之汗理政；未见内战。')
Q('P00301-12', '0 0 0 0 0', 'Tests ordinary for most of the phase; the Fulani jihad that took the western provinces (1804-1808) came at the end (G4.1).',
  '本阶段大部分时间五项皆属一般；夺西部诸省之富拉尼圣战（1804—1808年）在末（G4.1）。')
Q('P00679-12', '- 0 0 - -', 'Order weak: succession wars between rival courts; Succession weak: rival kings; Integration weak: Soyo and the provinces apart.',
  '秩序为弱：对立两廷之继承战争；更替为弱：诸王并立；整合为弱：索约与诸省自立。')
Q('P00883-05', '0 + 0 0 -', 'Administration: the Qizilbash guard and court officials at Kabul; Integration weak: Sindh, Balkh and the Punjab slipping away.',
  '行政：喀布尔之奇兹尔巴什卫队与朝臣；整合为弱：信德、巴尔赫与旁遮普渐失。')
Q('P01797-02', '0 0 0 0 +', 'Integration: Abylai held the three jüz under one khan (1771); the other tests ordinary: one strong test (G8.3).',
  '整合：阿布赉以一汗统三玉兹（1771年）；余项一般：仅一项为强（G8.3）。')
Q('P01802-03', '0 0 0 - 0', 'Limited evidence; Succession weak: short-lived mirs; the Qataghan wars are Military (G3.1).',
  '证据有限；更替为弱：诸米尔在位短促；卡塔甘之战属军事（G3.1）。')
Q('P00823-11', '0 0 0 0 0', "Tests ordinary: Charles Theodore ruled from Munich through ministers; the War of the Bavarian Succession (1778-1779) did not break the state.",
  '五项皆属一般：卡尔·特奥多尔自慕尼黑借诸臣理政；巴伐利亚继承战争（1778—1779年）未致国裂。')
Q('P02052-05', '- 0 0 0 -', 'Order weak: the Mainz Republic (1793) set up a rival government; Integration weak: the left bank lost; the court fled to Aschaffenburg.',
  '秩序为弱：美因茨共和国（1793年）另立政府；整合为弱：失左岸；朝廷迁阿沙芬堡。')
Q('P02053-05', '0 - 0 - -', 'Institutions in name only: an elector in exile governed the Westphalian remainder until the see fell vacant (1801).',
  '机构名存实亡：流亡选侯遥治威斯特法伦余地，至1801年主教位虚悬。')
Q('P02056-04', '- 0 - - 0', 'Order weak: the revolution of 1794; Law weak: revolutionary tribunals and executions; Succession weak: the councils overthrown twice.',
  '秩序为弱：1794年革命；法令为弱：革命法庭与处决；更替为弱：议会两度被推翻。')
Q('P00627-08', '0 0 0 - 0', "Succession weak: princes' wars over the throne; the other tests ordinary.",
  '更替为弱：诸王子争位之战；余项一般。')
Q('P00792-07', '0 + + 0 +', "Administration: markets and fanompoana labour organised by the king; Law: Andrianampoinimerina's laws; Integration: the four kingdoms of Imerina reunited.",
  '行政：国王组织市场与劳役；法令：安德里亚纳姆波伊尼梅里纳之法；整合：伊梅里纳四国重归一统。')
Q('P00851-05', '+ 0 0 0 0', "Order: Ravahiny's alliances kept the peace; the other tests ordinary: one strong test (G8.3).",
  '秩序：拉瓦希尼之结盟保和平；余项一般：仅一项为强（G8.3）。')
Q('P02344-02', '0 + 0 0 +', "Administration: Asfa Wossen's tax reforms and district agents; Integration: lands retaken from the Oromo held under Ankober.",
  '行政：阿斯法·沃森之赋税改革与地方专员；整合：自奥罗莫收复之地归安科贝尔。')
Q('P02367-02', '0 0 0 - -', 'Succession weak: one king assassinated; Integration weak: chiefs broke away from the confederation; no civil war recorded.',
  '更替为弱：一王遇刺；整合为弱：诸酋脱离联盟；未见内战。')
Q('P02367-03', '0 0 0 - 0', 'Succession weak: the king deposed with French help (1803) as the phase ended; the other tests ordinary.',
  '更替为弱：国王借法国之助被废（1803年），本阶段随之终；余项一般。')
Q('P00718-08', '- 0 0 - 0', 'Order weak: civil war between Devlet IV and Şahin Giray (1776-1777); Succession weak: khans made and unmade.',
  '秩序为弱：德夫莱特四世与沙欣·格莱内战（1776—1777年）；更替为弱：汗位废立无常。')
Q('P00763-06', '- 0 0 - 0', 'Order weak: regents and sultans at war; Succession weak: sultans deposed by the Hamaj regents.',
  '秩序为弱：摄政与苏丹交战；更替为弱：苏丹为哈马吉摄政所废。')
Q('P00858-06', '+ + 0 0 0', "Order: Hammuda's firm rule without revolt; Administration: the treasury and customs ordered; the rest ordinary.",
  '秩序：哈穆达严治无乱；行政：整顿国库与关税；余项一般。')
Q('P02256-03', '- 0 0 0 0', 'Order weak: Murad and Ibrahim fought the other beys (1777-1778, 1784); the other tests ordinary.',
  '秩序为弱：穆拉德与易卜拉欣与诸贝伊交战（1777—1778、1784年）；余项一般。')
Q('P02256-05', '0 0 - 0 0', "Law weak: the duumvirs' exactions from merchants and peasants; the other tests ordinary.",
  '法令为弱：二头执政对商民之苛索；余项一般。')
Q('P00895-07', '0 - 0 0 0', "Administration weak: no revenue of its own and requisitions unpaid; Order ordinary: Shays' Rebellion put down by Massachusetts (1787).",
  '行政为弱：无自有岁入，摊派不缴；秩序一般：谢斯起义由马萨诸塞平定（1787年）。')
Q('P00906-06', '- 0 0 0 -', 'Order weak: civil war on Hawaiʻi island (1782-1791); Integration weak: the island divided among rival chiefs.',
  '秩序为弱：夏威夷岛内战（1782—1791年）；整合为弱：岛为对立诸酋所分。')
Q('P02371-02', '0 0 0 - 0', 'Succession weak: frequent wars over the collateral succession; the other tests ordinary.',
  '更替为弱：旁系继承屡生战事；余项一般。')
Q('P02382-02', '0 0 0 0 -', 'Integration weak: the house divided between the Great and Right-hand sections; the other tests ordinary.',
  '整合为弱：王室分为大宅与右手两支；余项一般。')
Q('P00255-04', '- 0 0 - -', 'Order weak: the feuds of the Chundawat and Shaktawat nobles; Succession weak: Ari Singh murdered (1773); Integration weak.',
  '秩序为弱：琼达瓦特与夏克塔瓦特贵族世仇；更替为弱：阿里·辛格遇刺（1773年）；整合为弱。')
Q('P00576-10', '- 0 0 - -', 'Order weak: the war of Vijay Singh and Ram Singh; Succession weak: rival kings; Integration weak: a Maratha-imposed partition.',
  '秩序为弱：维杰·辛格与拉姆·辛格之战；更替为弱：二王并立；整合为弱：马拉塔强行分治。')
Q('P00690-09', '0 + 0 0 -', "Administration: Tipu's new departments and revenue regulations; Integration weak: Coorg and Malabar in revolt.",
  '行政：提普之新设诸司与田赋规章；整合为弱：库尔格与马拉巴尔叛乱。')
Q('P00737-09', '0 0 0 0 0', 'Tests ordinary for most of the phase; the executions and the risings of 1808 and 1810 under Sri Vikrama Rajasinha came late (G4.1).',
  '本阶段大部分时间五项一般；室利·维克拉马·拉贾辛哈之处决及1808、1810年起事在后（G4.1）。')
Q('P00782-10', '0 + 0 0 0', "Administration: Najaf Khan's revenue and regular army around Delhi; the other tests ordinary: one strong test (G8.3).",
  '行政：纳贾夫汗于德里周边之田赋与常备军；余项一般：仅一项为强（G8.3）。')
Q('P00847-03', '0 + 0 - 0', "Administration: Nana Fadnavis's council and revenue offices; Succession weak: Narayanrao murdered (1773) and the strife of 1795-1802.",
  '行政：纳纳·法德纳维斯之议事会与税司；更替为弱：纳拉扬拉奥遇刺（1773年）与1795年后之争。')
Q('P00872-02', '0 - 0 0 0', "Administration weak: revenue farmed and dissipated while the Company's resident gained control; the other tests ordinary.",
  '行政为弱：田赋包税而耗散，东印度公司驻扎官渐掌大权；余项一般。')
Q('P00874-02', '0 + 0 0 0', 'Administration: ministers ran the revenue system under Nizam Ali; the other tests ordinary: one strong test (G8.3).',
  '行政：尼扎姆·阿里治下诸臣主理田赋；余项一般：仅一项为强（G8.3）。')
Q('P01380-08', '- 0 0 - -', 'Order weak: the Moamoria rebellion twice took the capital; Succession weak: regicide and puppet kings; Integration weak: the Matak lands apart.',
  '秩序为弱：摩阿摩利亚起事两陷都城；更替为弱：弑君与傀儡国王；整合为弱：马塔克之地自立。')
Q('P01392-01', '- 0 0 0 -', 'Order weak: the misls fought one another; Integration weak: the Sarbat Khalsa lapsed after the 1760s.',
  '秩序为弱：诸米斯尔相攻；整合为弱：1760年代后锡克大会不再召开。')
Q('P01394-03', '+ 0 + 0 0', "Order: Malwa at peace under Ahilyabai; Law: her own hearing of petitions, recorded by Malcolm; the rest ordinary.",
  '秩序：阿希利亚拜治下马尔瓦安定；法令：亲理诉状，见于马尔科姆之记；余项一般。')
Q('P01733-03', '- 0 0 - 0', 'Order weak: war between the claimants in the interregnum (1779-1785); Succession weak: six years without a raja.',
  '秩序为弱：空位期（1779—1785年）诸继位者交战；更替为弱：六年无罗阇。')
Q('P01736-02', '+ + 0 0 0', "Order: Zalim Singh's army kept Kota safe; Administration: his revenue survey; the puppet raja's succession untested.",
  '秩序：扎利姆·辛格之军保哥塔安全；行政：其田赋清丈；傀儡罗阇之更替未经检验。')
Q('P01746-07', '- 0 0 - 0', 'Order weak: the Joshi faction fought the rajas; Succession weak: rival rajas set up and removed.',
  '秩序为弱：乔希派与诸罗阇交战；更替为弱：对立罗阇废立无常。')
Q('P01753-02', '0 0 0 - 0', 'Succession weak: two rajas murdered and a regency; the other tests ordinary.',
  '更替为弱：两罗阇遇刺，继以摄政；余项一般。')
Q('P01757-03', '0 + 0 0 +', "Administration: Nasir Khan's grand vizier, standing army and offices; Integration: the Baloch tribes held under one khan.",
  '行政：纳西尔汗之大维齐尔、常备军与官署；整合：俾路支诸部统于一汗。')
Q('P00502-21', '0 0 0 0 -', 'Integration weak: the Corsican revolt (1755-1768) ended in its sale to France; the councils otherwise governed the city.',
  '整合为弱：科西嘉起事（1755—1768年）终以售予法国；余则诸议会治城。')
Q('P00528-13', '0 0 0 0 0', "Tests ordinary: Maria I's ministers and from 1792 the prince regent governed; Pombal's fall (1777) did not break the state.",
  '五项皆属一般：玛丽亚一世之大臣及1792年后摄政王理政；庞巴尔下台（1777年）未使国家破裂。')
Q('P00725-08', '0 0 + 0 0', 'Law: the Estense code (1771); the other tests ordinary: one strong test (G8.3).',
  '法令：《埃斯特法典》（1771年）；余项一般：仅一项为强（G8.3）。')
Q('P00877-05', '0 0 0 0 0', 'Tests ordinary: Tanucci and then Acton governed for Ferdinand; the Parthenopean Republic (1799) came at the end (G4.1).',
  '五项皆属一般：塔努奇与阿克顿相继为斐迪南理政；帕耳忒诺珀共和国（1799年）在末（G4.1）。')
Q('P00708-10', '- - 0 - -', 'Institutions in name only: an emperor without power under the Tây Sơn, who fled to China (1789).',
  '机构名存实亡：西山治下无权之帝，1789年奔中国。')
Q('P00728-05', '0 0 0 - -', 'Succession weak: sultans deposed and restored; Integration weak: datus autonomous on their rivers.',
  '更替为弱：苏丹废而复立；整合为弱：诸达图据河自治。')
Q('P00917-09', '- 0 0 - -', 'Order weak: war with the Tây Sơn state; Succession weak: the lords killed (1777); Integration weak: the north and the centre lost.',
  '秩序为弱：与西山政权交战；更替为弱：诸主遇害（1777年）；整合为弱：失北方与中部。')
Q('P01616-03', '0 0 0 0 +', 'Integration: Buleleng and Jembrana annexed and held; princes on other thrones are vassal rule (G8.1).',
  '整合：并布勒伦与任布拉纳而固之；他国王位上之王子属附庸（G8.1）。')
Q('P00613-05', '- 0 0 0 -', 'Order weak: the kingdom overrun and the king in refuge at Kiawa; Integration weak: its lands under Gobir.',
  '秩序为弱：王国被侵夺，国王避居基亚瓦；整合为弱：其地归戈比尔。')
Q('P02019-04', '- 0 0 0 0', 'Order weak: strife among the princes (1793-1809); the other tests ordinary under the grand prince and the khasa council.',
  '秩序为弱：诸王公相争（1793—1809年）；大公与哈萨议事会治下余项一般。')
Q('P01985-02', '+ + 0 0 0', 'Order: Sulayman curbed the Janissaries and the factions; Administration: trained mamluk officials; the rest ordinary.',
  '秩序：苏莱曼压制禁卫军与诸派；行政：受训之马穆鲁克官员；余项一般。')
# -- Other cells read on the rules (grades and lines)
SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z, k='size': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='end': ('C', e, z, 'D10', k)
CHALR = lambda e, z: ('D', e, z, 'D12', 'chal')
CHALE = lambda e, z: ('D', e, z, 'D12', 'chalE')
REST_CELLS = {
 'P00301-12': {'mil': MILC('Beaten by Mandara (1781) as the phase began and Ngazargamu sacked (1808) at its end (G4.1); held its own between.', '阶段初败于曼达拉（1781年），末年恩加扎尔加穆遭劫（1808年）（G4.1）；其间守土。'),
               'soc': SOCC('War and flight in the core are named; no famine or toll of a tenth recorded (G9.2).', '写明核心区之战乱流离；未见饥荒或十分之一之死亡（G9.2）。')},
 'P00777-06': {'econ': ECC('The eunuch trade to Bornu, Wadai and Istanbul is one trade (§4.1 C); farming ordinary.', '向博尔努、瓦达伊与伊斯坦布尔之宦官贸易为单一贸易（§4.1 C）；农耕一般。', 'one')},
 'P00883-05': {'econ': ECC('Revenues from Kashmir, Multan and Sindh are tribute (G3.1); the caravan trade of Kabul ordinary.', '克什米尔、木尔坦与信德之岁入属贡赋（G3.1）；喀布尔商队贸易一般。', 'conq'),
               'soc': SOCC('The Chalisa famine (1783-1784) reached Kashmir, a small share of the empire; no toll of a tenth (G9.2).', '“四十年饥荒”（1783—1784年）波及克什米尔，占帝国甚小；未见十分之一之死亡（G9.2）。', 'chalsh')},
 'P02053-05': {'econ': ECC('A rump of lands after the conquest; small is not a breakdown (G2).', '征服后之残余领地；狭小不等于崩坏（G2）。')},
 'P02054-05': {'econ': ECC('A remnant of lands on the right bank; small is not a breakdown (G2).', '右岸之残余领地；狭小不等于崩坏（G2）。')},
 'P02056-04': {'mil': ('D', 'A revolution under French pressure (1792) and annexation by France (1798) (§4.2 D: patron and invader named).', '法国压力下之革命（1792年），终为法国所并（1798年）（§4.2 D：写明庇护者与入侵者）。', 'D10', 'patron')},
 'P02057-04': {'econ': ECC('The Valtellina lost is land, not a breakdown of farming or trade (§4.1 D).', '失瓦尔泰利纳为失地，非农商之崩坏（§4.1 D）。')},
 'P00602-17': {'econ': ECC('An empty treasury is fiscal, not a breakdown of farming or trade (§4.1 D).', '国库空虚属财政，非农商之崩坏（§4.1 D）。', 'row')},
 'P00627-08': {'econ': ECC("Buddu's iron and the Karagwe trade are one trade (§4.1 C); banana farming ordinary.", '布杜之铁与卡拉圭之贸易为单一贸易（§4.1 C）；香蕉农耕一般。', 'one')},
 'P02367-03': {'econ': ECC('Trade in French hands is not a breakdown of farming or trade (§4.1 D).', '贸易操于法人之手，非农商之崩坏（§4.1 D）。', 'row')},
 'P01556-01': {'soc': SOCC('Massacres between Zhangzhou, Quanzhou and Hakka villages are named; no toll of a tenth recorded (G9.2).', '写明漳、泉与客家村落之互相屠戮；未见十分之一之死亡（G9.2）。', 'notoll')},
 'P02019-04': {'soc': ('D', 'Plague and war cut the Kabardians nine- or tenfold by 1825 (1818 census 50,000), and the phase ran on (G9.2).', '瘟疫与战争致卡巴尔达人至1825年减少九至十倍（1818年人口调查五万），阶段其后延续（G9.2）。', 'D10', 'kab')},
 'P00858-06': {'mil': ('C', 'Fought Venice (1784-1792) and paid tribute to Algiers until 1807, without being overrun: held its own (§4.2 C).', '与威尼斯交战（1784—1792年），至1807年向阿尔及尔纳贡，未遭侵夺：守土（§4.2 C）。', 'D10', 'held'),
               'cult': ('C', "Hammuda's palaces and mosques in the common Ottoman forms: one ruler's foundations (§4.3 C).", '哈穆达之宫殿与清真寺循奥斯曼通行之式：一君之兴建（§4.3 C）。', 'D10', 'one')},
 'P02256-03': {'soc': SOCC('The famine and plague of 1783-1784 at Cairo are named; no toll of a tenth of Egypt recorded (G9.2).', '写明1783—1784年开罗之饥荒与瘟疫；未见埃及十分之一之死亡（G9.2）。', 'notoll')},
 'P02256-04': {'econ': ('D', 'Epizootics (1787-1788), floods (1790) and the plague of 1791 in a five-year phase: a breakdown inside it (§4.1 D).', '五年间牲畜疫（1787—1788）、洪水（1790）与1791年瘟疫：阶段内之崩坏（§4.1 D）。', 'D10', 'fact'),
               'mil': ('D', "Retaken by Hasan Pasha's Ottoman force (1786), which drove the beys to Upper Egypt (§4.2 D: invader named).", '为哈桑帕夏之奥斯曼军所复取（1786年），诸贝伊退至上埃及（§4.2 D：写明入侵者）。', 'D10', 'overrun'),
               'soc': SOCC('The plague of 1791 killed 30,000-60,000 in Cairo, a small share of Egypt, in the last year (G9.2 reading 2).', '1791年之疫于开罗死者三至六万，占埃及甚小，且在末年（G9.2读法二）。', 'cair')},
 'P02256-05': {'mil': MILC("Routed by Bonaparte at the Pyramids (1798) at the phase's end (G4.1); held its own before.", '1798年金字塔之役为波拿巴所败，在阶段末（G4.1）；此前守土。')},
 'P02257-01': {'mil': ('C', "Held its hills against its neighbours under Sennar's tribute (§4.2 C).", '向森纳尔纳贡而守其山地（§4.2 C）。', 'D10', 'held')},
 'P00895-07': {'mil': ('C', "A tiny army; Britain kept its western forts, and Shays' Rebellion is civil strife (G3.1): held its own (§4.2 C).", '军队甚小；英国保留西部诸堡，谢斯起义属内乱（G3.1）：守土（§4.2 C）。', 'D10', 'civ'),
               'soc': SOCC('The Land Ordinance set aside school lots, but about a fifth of the people were enslaved (G9.1); no toll of a tenth.', '土地法令预留学田，然约五分之一人口受奴役（G9.1）；未见十分之一之死亡。', 'slav5')},
 'P02385-02': {'econ': ECC('The ivory routes to Delagoa Bay are one trade (§4.1 C); farming and herding ordinary.', '通往德拉瓜湾之象牙商路为单一贸易（§4.1 C）；农牧一般。', 'one')},
 'P00255-04': {'econ': CHALE('The Chalisa famine (1783-1784) and the Maratha and Pindari exactions: a breakdown inside the phase (§4.1 D).', '“四十年饥荒”（1783—1784年）与马拉塔、平达里之苛索：阶段内之崩坏（§4.1 D）。'),
               'soc': CHALR('The Chalisa famine (1783-1784) struck Mewar among the lands named in its record, Pindari raids after, and the phase ran on (G9.2).', '“四十年饥荒”（1783—1784年）梅瓦尔在其灾区之列，其后平达里劫掠，阶段延续（G9.2）。')},
 'P00467-04': {'econ': CHALE('The Chalisa famine (1783-1784) and Maratha exactions impoverished the state: a breakdown inside the phase (§4.1 D).', '“四十年饥荒”（1783—1784年）与马拉塔之苛索使邦国困穷：阶段内之崩坏（§4.1 D）。'),
               'soc': CHALR('The Chalisa famine (1783-1784) struck Jaipur among the lands named in its record, Pindari raids after, and the phase ran on (G9.2).', '“四十年饥荒”（1783—1784年）斋浦尔在其灾区之列，其后平达里劫掠，阶段延续（G9.2）。')},
 'P00530-07': {'soc': SOCC('War with Sind and persecution under Rayadhan III are named; no famine or toll of a tenth recorded (G9.2).', '写明与信德之战及拉亚丹三世之迫害；未见饥荒或十分之一之死亡（G9.2）。', 'notoll')},
 'P00576-10': {'econ': CHALE('The Chalisa famine (1783-1784) and Maratha tribute that halved the revenue: a breakdown inside the phase (§4.1 D).', '“四十年饥荒”（1783—1784年）与使岁入减半之马拉塔贡赋：阶段内之崩坏（§4.1 D）。'),
               'soc': CHALR('The Chalisa famine (1783-1784) struck Jodhpur among the lands named in its record, with Maratha exactions, and the phase ran on (G9.2).', '“四十年饥荒”（1783—1784年）焦特布尔在其灾区之列，兼马拉塔苛索，阶段延续（G9.2）。')},
 'P00690-09': {'soc': SOCC('The Canara Christians taken captive (60,000-80,000; 20,000 died) and Coorg deported: a small share of the kingdom (G9.2).', '卡纳拉基督徒被掳（六至八万，两万死亡）及库尔格人被迁：占王国甚小（G9.2）。', 'manga')},
 'P00737-09': {'econ': ECC('The coasts ceded (1766) left trade through Dutch and British ports; no breakdown of farming recorded (§4.1 D).', '割让海岸（1766年）后贸易经荷、英口岸；未见农业崩坏（§4.1 D）。', 'row')},
 'P00782-10': {'soc': SOCC("The Chalisa famine (1783-1784) around Delhi fell in the phase's last year (G4.1, G9.2).", '德里周边之“四十年饥荒”（1783—1784年）在阶段末年（G4.1、G9.2）。', 'chalend')},
 'P00864-03': {'econ': ('D', "Hyder Ali's invasion (1780) and the famine of 1782-1783 wasted the Carnatic: a breakdown inside the phase (§4.1 D).", '海德尔·阿里入侵（1780年）与1782—1783年饥荒蹂躏卡纳蒂克：阶段内之崩坏（§4.1 D）。', 'D10', 'fact'),
               'soc': SOCC('The famine of 1782-1783 in the south is named; no toll of a tenth recorded for the Carnatic (G9.2).', '写明1782—1783年南方饥荒；未见卡纳蒂克十分之一之死亡（G9.2）。', 'notoll')},
 'P00872-02': {'soc': CHALR('The Chalisa famine (1783-1784) struck western Oudh; the Bara Imambara was built as relief work, and the phase ran on (G9.2).', '“四十年饥荒”（1783—1784年）袭奥德西部；建大伊玛目堂以工代赈，阶段延续（G9.2）。')},
 'P01380-08': {'econ': ('D', 'The rebellion and its famines wrecked the paik economy: a breakdown inside the phase (§4.1 D).', '起事及其饥荒摧毁派克劳役经济：阶段内之崩坏（§4.1 D）。', 'D10', 'moam'),
               'soc': ('D', 'About half the people perished in the Moamoria rebellion and its famines (G9.2).', '摩阿摩利亚起事及其饥荒致约半数人口死亡（G9.2）。', 'D10', 'moam')},
 'P01385-02': {'econ': ECC('A tribute owed to Mysore is debt, not a breakdown of the pepper trade (§4.1 D).', '欠迈索尔之贡赋属债务，非胡椒贸易之崩坏（§4.1 D）。', 'row'),
               'mil': ('D', 'Restored as a tributary of Mysore and retaken by Hyder Ali without resistance (1774) (§4.2 D: patron named).', '以迈索尔属邦复国，1774年海德尔·阿里不战复取（§4.2 D：写明宗主）。', 'D10', 'patron'),
               'soc': SOCC('Devastation by the occupation and the risings is named; no famine or toll of a tenth recorded (G9.2).', '写明占领与起事之蹂躏；未见饥荒或十分之一之死亡（G9.2）。', 'notoll')},
 'P01392-01': {'soc': CHALR('The Chalisa famine (1783-1784) struck the Punjab and the Doab, depopulating large areas, and the phase ran on (G9.2).', '“四十年饥荒”（1783—1784年）袭旁遮普与河间地，大片地区人烟断绝，阶段延续（G9.2）。')},
 'P01395-04': {'mil': MILC('Defeated at Assaye and Argaon (1803) late in the phase (G4.1); it held its own before.', '1803年阿萨耶与阿尔冈之败在阶段后期（G4.1）；此前守土。')},
 'P01735-02': {'econ': CHALE('The Chalisa famine (1783-1784) and Maratha tribute: a breakdown inside the phase (§4.1 D).', '“四十年饥荒”（1783—1784年）与马拉塔贡赋：阶段内之崩坏（§4.1 D）。'),
               'soc': CHALR('The Chalisa famine (1783-1784) struck Bundi among the lands named in its record, Pindari ravages after; the phase ran on (G9.2).', '“四十年饥荒”（1783—1784年）本迪在其灾区之列，其后平达里蹂躏，阶段延续（G9.2）。')},
 'P01736-02': {'soc': CHALR('The Chalisa famine (1783-1784) struck Kota among the lands named in its record, and the phase ran on (G9.2).', '“四十年饥荒”（1783—1784年）哥塔在其灾区之列，阶段延续（G9.2）。')},
 'P01737-01': {'soc': CHALR('The Chalisa famine (1783-1784) struck the lands about Delhi, Alwar among them, and the phase ran on (G9.2).', '“四十年饥荒”（1783—1784年）袭德里周边，阿尔瓦尔在内，阶段延续（G9.2）。')},
 'P01738-04': {'soc': SOCC("Tipu's deportations of the Coorgs (1785-1786) fell before the phase (G4.2); no toll in its own years.", '提普迁徙库尔格人（1785—1786年）在本阶段之前（G4.2）；本阶段未见死亡之数。', 'g42')},
 'P01741-06': {'econ': ECC('Annual tribute to Mysore is Military (G3.1); the pepper trade ordinary.', '每年纳于迈索尔之贡属军事（G3.1）；胡椒贸易一般。', 'conq'),
               'mil': ('D', 'Submitted to Hyder Ali without a war (1776) and paid him tribute (§4.2 D: patron named).', '不战而降于海德尔·阿里（1776年）并纳贡（§4.2 D：写明宗主）。', 'D10', 'patron')},
 'P01746-07': {'mil': MILC('Conquered by the Gorkhas (1790) at the end of a four-year phase (G4.1).', '四年之阶段末为廓尔喀所征服（1790年）（G4.1）。')},
 'P01747-05': {'mil': ('D', 'Paid tribute to the Gorkhas after their invasion (1791) and was conquered by them (1803-1804) (§4.2 D: patron named).', '廓尔喀入侵（1791年）后纳贡，1803—1804年为其所并（§4.2 D：写明宗主）。', 'D10', 'patron')},
 'P01753-03': {'soc': CHALR('The Chalisa famine (1783-1784) struck the lands about Delhi and Agra, and the phase ran on (G9.2).', '“四十年饥荒”（1783—1784年）袭德里与阿格拉周边，阶段延续（G9.2）。')},
 'P01754-02': {'soc': CHALR('The Chalisa famine (1783-1784) depopulated eastern Punjab, and the phase ran on (G9.2).', '“四十年饥荒”（1783—1784年）使东旁遮普人烟断绝，阶段延续（G9.2）。')},
 'P00502-21': {'mil': ('C', 'The Austrian occupation (1746) came as the phase began and Corsica was lost to revolt and sale: held its own (G3.1, G4.1).', '奥军占领（1746年）在阶段初，科西嘉因起事与出售而失：守土（G3.1、G4.1）。', 'D10', 'civ')},
 'P00708-10': {'mil': ('D', 'Kept by the Tây Sơn and then restored by a Qing army (1788) (§4.2 D: patrons named).', '先赖西山，后由清军复立（1788年）（§4.2 D：写明庇护者）。', 'D10', 'patron')},
 'P00728-05': {'cult': ('C', "Azim ud-Din I's law code is Governance (G3.1); Arabic learning in the common Malay-Muslim forms.", '阿齐姆丁一世之法典属治理（G3.1）；阿拉伯学问循马来穆斯林通行之式。', 'D10', 'law')},
 'P00873-04': {'econ': ECC('The interior trade through Pekanbaru is one trade (§4.1 C); farming and river trade ordinary.', '经北干巴鲁之内陆贸易为单一贸易（§4.1 C）；农耕与河运一般。', 'one')},
 'P01639-04': {'econ': ECC('Tin sold under the Dutch monopoly is one resource (§4.1 C; S416 D5).', '荷兰专卖下之锡为单一资源（§4.1 C；S416 D5）。', 'oneres')},
 'P00613-05': {'mil': ('D', 'Overrun by Gobir, its capital destroyed and the king in refuge at Kiawa (§4.2 D: invader named).', '为戈比尔所侵夺，都城被毁，国王避居基亚瓦（§4.2 D：写明入侵者）。', 'D10', 'overrun')},
}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
for _sid, _s in (('P01380-08', ('moamoria_rebellion',)), ('P02256-04', ('cairo_plague_1791',)), ('P00690-09', ('mangalore_captivity',)),
                 ('P02019-04', ('kabarda_decline',)), ('P00255-04', ('chalisa_famine',)), ('P00467-04', ('chalisa_famine',)),
                 ('P00576-10', ('chalisa_famine',)), ('P00782-10', ('chalisa_famine',)), ('P00872-02', ('chalisa_famine',)),
                 ('P00883-05', ('chalisa_famine',)), ('P01392-01', ('chalisa_famine',)), ('P01735-02', ('chalisa_famine',)),
                 ('P01736-02', ('chalisa_famine',)), ('P01737-01', ('chalisa_famine',)), ('P01753-03', ('chalisa_famine',)),
                 ('P01754-02', ('chalisa_famine',))):
    t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], t[3], _s)
GOVS = {'P00895-08'}
GOVNOTE = {'P00895-08': RS['usS'], 'P00904-01': RS['convG']}



# ================================================================ S428 additions (M1f-1, era E09, rubric 4.5)
SES = 'S428'
PART = 'M1f-1'
RUBRIC = '4.5'
ERA = 'E09'
PROBE = False
RS.update({
 'shr': ('bondage: a source records about a third or more of the people enslaved in a region that plainly holds its lands, and no lower share of its own: D (G9.1; G9.2 reading 6; S427 D7 a).',
         '人身依附：有来源记其所在区域约三分之一以上人口为奴，且无本政权较低之比例：D（G9.1；G9.2读法六；S427 D7 a）。'),
 'own': ('bondage of about a fifth or more of its own people is recorded: D from 1800 (G9.1; S427 D6 a).',
         '本政权约五分之一以上人口处于人身依附有记载：1800年后为D（G9.1；S427 D6 a）。'),
 'noshr': ('bondage is named, but no share is recorded for the polity or a region that plainly holds its lands: C with the bondage named (G9.3; S427 D7 a).',
           '写明人身依附，然本政权及明显包含其地之区域皆无比例记载：C，并写明依附（G9.3；S427 D7 a）。'),
 'chit': ('raiding and the sale of captives are named, but no share in bondage and no toll of a tenth is recorded: C, as for its earlier phases and Hunza (S427 D8 a).',
          '写明劫掠与贩卖俘虏，然无依附比例与十分之一死亡之记载：C，同其前期阶段与罕萨（S427 D8 a）。'),
 'force': ('field labourers bound to the estates by law, the bulk of the people, are forced labour under G9.1: D from 1800 (S427 D6 a).',
           '依法束缚于种植园之田工占人口大半，属G9.1之强迫劳动：1800年后为D（S427 D6 a）。'),
 'serf': ('personal serfdom of most of the people (no free movement) lasted through the phase: D from 1800 (G9.1; D13 a).',
          '多数人口处于人身农奴制（无迁徙自由），贯穿本阶段：1800年后为D（G9.1；D13 a）。'),
 'robot': ('labour dues owed by personally free tenants are a rent, not bondage under G9.1 (D13 a): no famine or toll of a tenth recorded: C.',
           '人身自由之佃户所负劳役为地租，非G9.1之人身依附（D13 a）；未见饥荒或十分之一之死亡：C。'),
 'abol': ('abolition is a reform, not a livelihood fact held for most of the phase (G9.3); slaves were few: C (S427 §3).',
          '废奴为改革，非贯穿多数年份之生计事实（G9.3）；奴隶甚少：C（S427 §3）。'),
 'pen': ('the Peninsular War killed over half a million of some eleven million, about a twentieth (G9.2 reading 5): under a tenth, C with the toll named (D12 a).',
         '半岛战争死者逾五十万，约占一千一百万之二十分之一（G9.2读法五）：不足十分之一，C并写明死亡数（D12 a）。'),
 'mor': ('the plague of 1799-1800 killed a quarter or more of Morocco (Fez about 65,000, Marrakesh 50,000), and the phase ran on two decades: D (G9.2 reading 1; D12 a).',
         '1799—1800年之疫死摩洛哥四分之一以上（非斯约六万五千、马拉喀什五万），阶段延续二十余年：D（G9.2读法一；D12 a）。'),
 'kutch': ('the famine and pestilence of 1812-1813 carried off about half of those crowded into the towns (Bombay Gazetteer), and the phase ran on: D (G9.2; D12 a).',
           '1812—1813年之饥荒与疫病使聚居城镇者死去约半（《孟买地方志》），阶段延续：D（G9.2；D12 a）。'),
 'ven': ('the War to the Death filled the phase; Venezuela lost a quarter to a third of its people in the wars of 1810-1830 (enwiki): D (G9.2, a short phase read on what it shows; D12 a).',
         '“殊死战争”充满本阶段；委内瑞拉于1810—1830年战争中失人口四分之一至三分之一（英文维基）：D（G9.2，短阶段就其所见判读；D12 a）。'),
 'cap1': ('the plague is recorded in the capital, without a share for the polity: a toll measured only in a capital does not make D by itself (G9.2 reading 6; D12 a).',
          '疫病见于都城，无全国比例：仅都城有计数者不单独构成D（G9.2读法六；D12 a）。'),
 'famno': ('the famine is named, but no share of the people is recorded: a famine without any share does not make D by itself (G9.2 reading 6; D12 a).',
           '写明饥荒，然无人口比例记载：无比例之饥荒不单独构成D（G9.2读法六；D12 a）。'),
 'navS': ('the S test met (G1): Trafalgar (1805) and the blockade gave command of the oceans across continents, the base of a century of British sea power.',
          'S的检验通过（G1）：特拉法尔加（1805年）与封锁使其制海权跨越诸大洲，奠定其后一个世纪之英国海权。'),
 'euro': ('the S test not met: dominance within Europe, one macro-region, in a war lost in 1814 (G1: A at most); A by the A test.',
          'S的检验未通过：称雄于欧洲一个大区域，且所涉战争于1814年失败（G1：至多A）；依A的检验为A。'),
 'pat5': ('a state without an army of weight and without a protector that keeps its land is C; Military D needs an invader or patron named (S427 D5 a).',
          '无重兵亦无庇护者而能保其地者为C；军事评D须写明入侵者或庇护者（S427 D5 a）。'),
 'occd': ('occupied or overrun by an outside power inside the phase: the D row, with the power named (§4.2 D; S427 D5 a).',
          '本阶段内为外国所占领或侵夺：D档，写明该国（§4.2 D；S427 D5 a）。'),
 'patd': ('kept by a named patron inside the phase: the D row (§4.2 D; S427 D5 a).',
          '本阶段内赖具名庇护者存续：D档（§4.2 D；S427 D5 a）。'),
 'rungZ': ('the open rung read to the ladder (S393 D8; D11 a): cattle are war booty (G3.1), hegemony among its neighbours, the stabbing spear and horns are Military.',
           '开放阶梯依阶梯判读（S393 D8；D11 a）：牛群为战利品（G3.1），称雄邻近，短矛与牛角阵属军事。'),
 'g31a': ('arms, gunners, forts and drilled regiments are Military, not Technology (G3.1): the ordinary toolkit of its age.',
          '兵器、炮手、城堡与操练之兵属军事，不计科技（G3.1）：当世通行技术。'),
 'brk': ('a breakdown inside the phase is named (§4.1 D; G6).', '写明本阶段内之崩坏（§4.1 D；G6）。'),
 'nobrk': ('no breakdown inside the phase is recorded: C (§4.1 D; G6).', '未见本阶段内之崩坏：C（§4.1 D；G6）。'),
 'kongsi': ('shares and mutual aid for kongsi members only, not for the Dayak and Malay majority: no livelihood fact for most people (G9.3).',
            '股份与互助仅及公司成员，不及达雅与马来多数：多数人无生计事实（G9.3）。'),
 'sch': ('a named livelihood fact of most of the phase: compulsory or state schooling (G9.3).', '贯穿多数年份之具名生计事实：义务或国立学校（G9.3）。'),
 'relief': ('a named livelihood fact of most of the phase: public relief offices in every commune and vaccination (G9.3).',
            '贯穿多数年份之具名生计事实：各市镇之公共救济处与种痘（G9.3）。'),
})
SOURCES = [
 ('enwiki_history_of_slavery_africa', 'enwiki "History of slavery" (section Africa) and "Slavery in Africa" (read through search extracts, S428)',
  'https://en.wikipedia.org/wiki/History_of_slavery',
  'Shares of the enslaved: close to a third in Senegambia (1300-1900); about a third in the Islamic states of the Western Sudan including Segou; about half in Sierra Leone; at least half among the Duala, the Igbo and other peoples of the lower Niger, the Kongo, Kasanje and the Chokwe (19th century); a third among the Ashanti and Yoruba; Kanem about a third, Bornu perhaps 40 %; one- to two-thirds in the Fulani jihad states (1750-1900); the Sokoto Caliphate half-slave. Source for S428 D7 (regional shares, G9.2 reading 6).'),
 ('lovejoy_sokoto_slavery', 'Lovejoy, Paul E., in Slaves and Slavery in Africa / The Ideology of Slavery in Africa (Lovejoy 1981: 201; 1979: 1280; after Watts 1983: 191) (digital text, University of Wisconsin Digital Collections; read through search extracts, S428)',
  'https://search.library.wisc.edu/digital/AMLPN3OKGEB5O38U/text/AJNRB3QSWTUC3V8W',
  'Slaves were 25-50 % of the people of the Sokoto Caliphate by the conquest; in some rural districts they were the bulk of the farming population as early as the 1820s. Independent source for S428 D7 (Hausaland and the jihad states).'),
 ('klein_fwa_slaves', 'Klein, Martin A., Slavery and Colonial Rule in French West Africa (Cambridge 1998), appendix 1 "How many slaves?" (read through search extracts, S428)',
  'https://www.cambridge.org/core/books/slavery-and-colonial-rule-in-french-west-africa/appendixes/E3C574076E1859C45CB3E8226AEC2087',
  'Over 30 % of the people of French West Africa were slaves at the turn of the twentieth century (the 1894 and 1904 questionnaires); listed for S428 D7 b (the Mossi and Borgu kingdoms), not used under a.'),
 ('morocco_plague_1799', 'El Bezzaz, M. A., "La peste de 1798-1800 au Maroc", Hespéris-Tamuda 23 (1985); Dynamis article "La epidemia de peste de 1799 y 1800 en Marruecos"; arwiki/marefa "وباء الطاعون بالمغرب (1799-1800)" (read through search extracts, S428)',
  'https://revistaseug.ugr.es/index.php/dynamis/article/view/26888',
  'The plague of 1799-1800 was without precedent; Morocco lost between a quarter and [more] of its people, Fez nearly 65,000, Marrakesh 50,000, Rabat about a third. Source for S428 D12 (the Sharifan Sultanate 1790-1822, Social welfare D kept).'),
 ('bombay_gazetteer_cutch', 'Gazetteer of the Bombay Presidency, Cutch, Palanpur and Mahi Kantha (1880), famine of 1812-1813, as quoted in the Report on the Plague in Cutch 1896-1897 and khojawiki "Gujarat Famines & Khoja Migrations" (read through search extracts, S428)',
  'https://deriv.nls.uk/dcn9/7444/74442807.9.htm',
  'Locusts in 1811 and the failure of the rains in 1812; among the people crowded into the towns a pestilence carried off half their number, and large numbers fled to Sind; 1813 the fiercest famine on record. Source for S428 D12 (Cutch 1786-1819, Social welfare D kept).'),
 ('venezuela_population_war', 'enwiki "Venezuela" (history section: a quarter to a third of the people lost in the wars of independence; about 800,000 in 1830) and "Venezuelan War of Independence" (read through search extracts, S428)',
  'https://en.wikipedia.org/wiki/Venezuela',
  'Between a quarter and a third of the population was lost during the two decades of war (about half of those of European descent). Source for S428 D12 (the Republic of Venezuela 1813-1814, Social welfare D kept).'),
 ('napoleonic_casualties_spain', 'enwiki "Napoleonic Wars casualties" (Spanish: over 300,000 military deaths, over 586,000 killed in all); Prados de la Escosura and Santiago-Caballero, "The Napoleonic Wars: a watershed in Spanish history", CEPR DP15616 (read through search extracts, S428)',
  'https://en.wikipedia.org/wiki/Napoleonic_Wars_casualties',
  'Spain lost over 586,000 dead in 1808-1814 of some eleven million, about a twentieth; the war had a higher demographic impact than any other conflict of the modern era in Spain. Source for S428 D12 (Castile 1808-1814, Social welfare D to C).'),
 ('mecklenburg_serfdom_1820', 'Statistical handbook of the German states (EconBiz digitised, p. 186, Mecklenburg-Schwerin: "bis 1820 ... Leibeigenschaft ..., der die Mehrzahl der Einwohner unterlag"); Greifswald "Emigration aus Mecklenburg" (serfdom abolished 1820) (read through search extracts, S428)',
  'https://digi.econbiz.de/viewer/fullscreen/834619415/202/',
  'Serfdom lasted in Mecklenburg until 1820, longer than anywhere else in Germany, and bound the majority of the inhabitants. Source for S428 D13 (Mecklenburg-Schwerin 1806-1815, Social welfare C to D).'),
 ('kenya_coast_slavery', 'enwiki "Slavery in Kenya" (read through search extract, S428)', 'https://en.wikipedia.org/wiki/Slavery_in_Kenya',
  'Slaves may have been nearly 90 % of the people of the Kenyan coast at certain points in the nineteenth century, under the later plantation economy. Listed for S428 D7: no share for the Mazrui years.'),
]
RUNGS = {'P00957-01'}
ANCHORS = set()                        # anchor 23 (UK 1815-1867) has its mid-year in 1841: M1f-2, left to the close
RUNGTXT = ('first set, all six dimensions read against the E09 rungs (the United Kingdom 1815-1867, France 1879-1899, the German Empire 1871-1890, '
           'the United States 1877-1898, Russia 1855-1905, the Ottoman Tanzimat, Qing 1861-1895, Sokoto, Wadai, the Zulu) and the late E08 rungs.')
RUNGTXT_ZH = '第一组，六项维度均对照E09阶梯及E08晚期阶梯判读。'
LONGSET = {'P00698-03'}                # Agadez 1740-1906 has its "Long phase:" note already
LONGNOTE = {}
GOVNOTE = {}
NAMEONLY = set()
GOVS = set()
OVR = lambda e, z: ('D', e, z, 'D1', 'occd')
PAT = lambda e, z: ('D', e, z, 'D1', 'patd')
PEER = lambda e, z: ('B', e, z, 'D1', 'peer')
MILC = lambda e, z, k='pat5': ('C', e, z, 'D1', k)
ARMS = lambda e, z: ('C', e, z, 'D4', 'g31a')
SHR = lambda e, z: ('D', e, z, 'D7', 'shr')
NOSHR = lambda e, z: ('C', e, z, 'D7', 'noshr')
LIVD = lambda e, z, k='livd': ('C', e, z, 'D12', k)
ONE = lambda g, e, z: (g, e, z, 'D2', 'oneres')
ECD = lambda e, z: ('D', e, z, 'D2', 'brk')
CULB = lambda e, z: ('B', e, z, 'D3', 'fact')
RS['long'] = ('no datable turning point inside the phase: kept whole with its "Long phase:" note and graded on most of its years (G4.6; S427 §2).',
              '阶段内无可定年之转折：整体保留并附“长阶段：”备注，按多数年份评定（G4.6；S427 §2）。')

# ================================================================ FIRST SET (81 phases; no anchor in the scope)
FIRST = {}
SRC7 = ('enwiki_history_of_slavery_africa',)
RULES.update({
 ('tech', 'Wet-rice farming, tin smelting, boats and cannon: the ordinary technology of the peninsula.'): ('Wet-rice farming, tin smelting, boats and cannon' + TK, '水稻农耕、炼锡、舟船与火炮' + TKZ),
})
# ---- Central Africa
P('P02334-01', '0 0 0 0 0', 'Tests ordinary: a senior chief among the Duala lineage heads; no strength or failure recorded.',
  '五项皆属一般：杜阿拉诸宗族首领中之长者；未见突出或失败。', {
  'econ': ONE('B', 'Middlemen of the Cameroons river trade with European ships: one trade, above the ordinary (§4.1 B).', '喀麦隆河与欧洲船只贸易之中间商：单一贸易，高于一般（§4.1 B）。'),
  'soc': SHR('At least half the Duala were enslaved in the nineteenth century (enwiki, after Lovejoy and Eckert) (G9.1).', '十九世纪杜阿拉人至少半数为奴（英文维基，据洛夫乔伊与埃克特）（G9.1）。')}, SRC7)
P('P02336-02', '0 0 0 0 0', 'Tests ordinary: royal authority at Sangatanga over the Orungu clans; no civil war recorded.',
  '五项皆属一般：桑加坦加之王权统奥伦古诸氏族；未见内战。', {
  'econ': ONE('B', 'The main slave outlet of the northern Gabon coast, with river tolls: one trade (§4.1 B).', '加蓬北部海岸主要之奴隶出口地，兼收河税：单一贸易（§4.1 B）。'),
  'soc': NOSHR('Slaves sold to the Atlantic trade; no share in bondage or toll of a tenth recorded for the Orungu (G9.3).', '奴隶售入大西洋贸易；奥伦古未见依附比例或十分之一之死亡（G9.3）。')}, SRC7)
P('P00811-05', '0 + 0 0 +', 'Administration: titled governors (bilolo) over the provinces; Integration: lands to the Lukuga held under the mulopwe.',
  '行政：诸省设有封号之总督；整合：直至卢库加之地归于国王。', {
  'econ': ('B', 'Copper crosses, salt and iron traded across the savanna to Kazembe and the east-coast routes: rich, far below the leaders (§4.1 B).', '铜十字、盐与铁跨草原贸易至卡曾贝与东海岸商路：富庶之区域贸易（§4.1 B）。', 'D2', 'fact'),
  'soc': NOSHR('Royal kin, titled nobles, free villagers and slaves; no share in bondage or toll of a tenth recorded (G9.3).', '王族、封号贵族、自由村民与奴隶；未见依附比例或十分之一之死亡（G9.3）。')}, SRC7)
P('P00758-06', '0 + 0 + 0', 'Administration: tribute-collecting kalala and the planned Musumba court; Succession: Naweej II reigned long by the electors\' rule.',
  '行政：征贡之官与规划之穆松巴王廷；更替：纳韦吉二世依选王者之制久居其位。', {
  'soc': NOSHR('Slave raiding and sale to the Ovimbundu and Imbangala caravans; no share in bondage recorded for the Lunda (G9.3).', '劫奴并售予奥文本杜与因班加拉商队；未见隆达之依附比例（G9.3）。')}, SRC7)
P('P00830-07', '+ + 0 0 0', "Order: no revolt under Sabun; Administration: provincial kamkolaks and royal caravans to Benghazi; the other tests ordinary.",
  '秩序：萨本在位无叛乱；行政：各省总督与通往班加西之王家商队；余项一般。', {
  'econ': ONE('B', 'Sabun opened the caravan road to Benghazi and minted coin: one route, above the ordinary (§4.1 B; the ladder\'s Wadai rung).', '萨本开通往班加西之商路并铸币：单一商路，高于一般（§4.1 B；阶梯之瓦代一级）。'),
  'mil': PEER('Conquered Bagirmi, Dar Sila and Dar Runga: first among its neighbours, not level with the leaders of 1810.', '征服巴吉尔米、达尔锡拉与达尔伦加：称雄邻近，未及1810年之领先者。'),
  'tech': ARMS('Chain mail and firearms bought through Tripoli and Benghazi', '经的黎波里与班加西购入之锁甲与火器'),
  'soc': NOSHR('Many slaves taken on the southern frontier; no share recorded for Wadai (G9.3).', '南疆掳奴甚众；未见瓦代之比例记载（G9.3）。')}, SRC7)
# ---- East Africa
P('P00840-06', '0 0 0 0 0', 'Tests ordinary: emirs chose their heirs within the house; garads and malaks held the districts to Dawaro.',
  '五项皆属一般：埃米尔于家族内择嗣；诸地方长官治至达瓦罗。', {
  'cult': CULB("Harar's shrines and its Harari scholarship, visited across the Somali and Oromo lands: a regional centre (§4.3 B).", '哈勒尔之圣祠与哈拉里学问，索马里与奥罗莫之地皆来求之：区域中心（§4.3 B）。'),
  'soc': NOSHR('Slaves traded at the Shewa market and the coast; no share in bondage recorded for Harar (G9.3).', '奴隶于绍阿市场与海岸贸易；未见哈勒尔之依附比例（G9.3）。')}, SRC7)
P('P00893-01', '0 0 + 0 0', 'Law: clan disputes settled by xeer customary law in the shir assembly; the other tests ordinary: one strong test (G8.3).',
  '法令：氏族纠纷依习惯法于大会中裁决；余项一般：仅一项为强（G8.3）。', {
  'cult': ('C', 'Gabay poetry and Islamic learning are shared by all Somali clans, not made by this sultanate alone (G3): ordinary.', '诗歌与伊斯兰学问为索马里诸氏族共有，非本苏丹国独创（G3）：一般。', 'D3', 'g3')})
P('P00851-03', '- 0 0 - -', 'Order weak: Merina invasions (1820-1824); Succession weak: Tsimalomo and Andriantsoly disputed; Integration weak: Majunga lost.',
  '秩序为弱：梅里纳入侵（1820—1824年）；更替为弱：继位之争；整合为弱：失马任加。', {
  'mil': OVR("Overrun by Radama I's Merina armies, who took Majunga (1824) (§4.2 D: invader named).", '为拉达马一世之梅里纳军所侵夺，失马任加（1824年）（§4.2 D：写明入侵者）。'),
  'soc': NOSHR('Slaves bought from East Africa and raided; no share in bondage recorded for Boina (G9.3).', '自东非购奴并劫掠；未见博伊纳之依附比例（G9.3）。')}, SRC7)
P('P00850-02', '0 0 0 0 +', "Integration: Ntare IV's sons set over the conquered lands under the mwami; the other tests ordinary: one strong test (G8.3).",
  '整合：恩塔雷四世诸子分治所征之地；余项一般：仅一项为强（G8.3）。', {
  'mil': PEER('Ntare IV took Buyogoma and Buragane and shared Bugesera with Rwanda: first among its neighbours (A test, 2).', '恩塔雷四世取布约戈马与布拉加内，并与卢旺达瓜分布格塞拉：称雄邻近（A的检验第2项）。')})
P('P00792-08', '', '', '', {
  'econ': ('C', 'British subsidies (1817) and mission workshops are aid and skills received: an ordinary rice economy (§4.1 C).', '英国津贴（1817年）与教会工坊为外援与引入之技艺：一般稻作经济（§4.1 C）。', 'D2', 'row'),
  'mil': PEER("Radama's British-trained army took most of Madagascar: first on the island, far below the arms of 1820's leaders.", '拉达马之英式军队取马达加斯加大部：岛上之首，远不及1820年之领先者。'),
  'tech': ('C', 'Firearms, printing and crafts were brought by British and missionary artisans (G3.1): received, in ordinary use.', '火器、印刷与工艺由英国与传教士工匠引入（G3.1）：引入之技术，循常使用。', 'D4', 'adopt'),
  'soc': NOSHR('Slave export banned (1817), slaves and fanompoana labour kept at home; no share for these years (Campbell) (G9.3).', '禁奴出口（1817年），国内仍有奴隶与劳役；此期无比例记载（坎贝尔）（G9.3）。')})
P('P02359-02', '0 0 0 0 0', 'Tests ordinary: the mugabe ruled with emitwe war-leaders; expansion into Mpororo did not break the state.',
  '五项皆属一般：国王偕战团首领而治；向姆波罗罗扩张未致国裂。', {
  'soc': ('C', 'Clientship tied cultivators to cattle-holding patrons; it is not bondage, and no share or toll is recorded (G9.1, G9.3).', '依附关系使耕者附于牧牛之主；非人身依附，亦无比例或死亡记载（G9.1、G9.3）。', 'D7', 'noshr')})
P('P02356-02', '0 0 0 0 +', 'Integration: the coast from Malindi to Pangani and Pemba held under the Mazrui governors; the other tests ordinary.',
  '整合：自马林迪至潘加尼之海岸与奔巴岛归马兹鲁伊总督；余项一般。', {
  'tech': ('C', 'Fort Jesus was built by the Portuguese (G3); guns are Military (G3.1): the ordinary toolkit of its age.', '耶稣堡为葡萄牙人所建（G3）；火炮属军事（G3.1）：当世通行技术。', 'D4', 'g3'),
  'soc': NOSHR('Slaves worked Pemba and the coast; the coast\'s high shares date from the later plantations, none recorded for these years (G9.3).', '奴隶耕作奔巴与海岸；海岸高比例属后期种植园，此期无记载（G9.3）。')}, ('kenya_coast_slavery',))
P('P00752-03', '0 0 0 0 0', "Tests ordinary: the reth ruled through village chiefs; the slavers' attacks are Military (G3.1).",
  '五项皆属一般：王经村长而治；奴贩之攻掠属军事（G3.1）。', {
  'econ': ('C', 'Durra, cattle and fishing on the White Nile; raids are named, no recorded breakdown (§4.1 D).', '白尼罗河畔之高粱、牧牛与渔捞；写明劫掠，未见崩坏之记载（§4.1 D）。', 'D2', 'nobrk'),
  'mil': OVR('Turco-Egyptian slavers from 1821 and Dinka advances took the Sobat lands (§4.2 D: invaders named).', '1821年起之土埃奴贩与丁卡人之推进夺索巴特之地（§4.2 D：写明入侵者）。'),
  'soc': NOSHR('Raids carried off Shilluk as slaves after 1821; no toll of a tenth or share recorded (G9.2, G9.3).', '1821年后劫掠掳施卢克人为奴；未见十分之一之死亡或比例（G9.2、G9.3）。')})
P('P02358-03', '0 0 0 0 -', 'Integration weak: Mohéli lost (1830); the sultan and patrician council otherwise ordinary.',
  '整合为弱：失莫埃利（1830年）；苏丹与贵族议会余项一般。', {
  'mil': OVR('Sakalava and Betsimisaraka raiding fleets struck the island for two decades (§4.2 D: raiders named).', '萨卡拉瓦与贝齐米萨拉卡之劫掠船队袭岛二十年（§4.2 D：写明劫掠者）。'),
  'tech': ('C', "Mutsamudu's walls and citadel are building, credited under Culture (G3.1); the ordinary toolkit of its age.", '穆察穆杜之城墙与城堡属建筑，计入文化（G3.1）；当世通行技术。', 'D4', 'g31'),
  'soc': NOSHR('The raids carried off islanders as slaves; no toll of a tenth or share in bondage recorded (G9.2, G9.3).', '劫掠掳岛民为奴；未见十分之一之死亡或依附比例（G9.2、G9.3）。')})
# ---- North Africa
P('P01417-02', '0 0 0 0 +', "Integration: Yusuf took the Fezzan (1811) and held it; the civil war of 1832-1835 came at the end (G4.1).",
  '整合：优素福取费赞（1811年）并守之；1832—1835年内战在末（G4.1）。', {
  'econ': ONE('B', 'The Bornu caravan trade through the Fezzan; American tribute is Military (G3.1): one trade (§4.1 B).', '经费赞至博尔努之商队贸易；美国之贡款属军事（G3.1）：单一贸易（§4.1 B）。'),
  'soc': ('C', 'The Jawazi massacre (1817) killed hundreds to a few thousand of some half a million: under a tenth (G9.2).', '贾瓦齐屠杀（1817年）死数百至数千，约五十万人中：不足十分之一（G9.2）。', 'D12', 'notoll')})
# ---- Southern Africa
P('P00842-02', '0 0 + 0 +', "Law: Mulambwa's laws; Integration: Nkoya and Mbunda chiefs seated in the kuta council.",
  '法令：穆兰布瓦之法；整合：恩科亚与姆本杜诸酋列席议事会。', {
  'econ': ('C', 'Floodplain farming, cattle and fish with tribute to the Litunga: an ordinary economy; tribute is Military (G3.1).', '泛滥平原之农耕、牛与鱼，并向国王纳贡：一般经济；贡赋属军事（G3.1）。', 'D2', 'row'),
  'cult': ('C', "Royal grave cults and court ritual; Mulambwa's laws are Governance (G3.1): ordinary.", '王墓崇拜与宫廷礼仪；穆兰布瓦之法属治理（G3.1）：一般。', 'D3', 'law'),
  'soc': NOSHR('Aristocrats, commoners and serfs under law; no share in bondage or toll of a tenth recorded (G9.3).', '贵族、平民与农奴各依法；未见依附比例或十分之一之死亡（G9.3）。')})
P('P00844-06', '- 0 0 - -', 'Order weak: civil wars among the Changamire claimants; Succession weak: rival claimants; Integration weak: the Mutinhima revolt.',
  '秩序为弱：诸争位者内战；更替为弱：继位相争；整合为弱：穆廷希马叛乱。', {
  'tech': ('C', 'Mortarless stone walling of royal enclosures is building, credited under Culture (G3.1).', '王室围垣之干砌石墙属建筑，计入文化（G3.1）。', 'D4', 'g31'),
  'soc': LIVD('The droughts of 1795-1800 and 1824-1829 brought famine; no share of the people recorded (G9.2 reading 6).', '1795—1800与1824—1829年之旱致饥；未见人口比例记载（G9.2读法六）。', 'famno')})
P('P00957-01', '0 + 0 0 +', "Administration: age regiments (amabutho) and appointed izinduna; Integration: the conquered chiefdoms absorbed into the kingdom.",
  '行政：年龄团与委任之官；整合：所征诸酋邦并入王国。', {
  'econ': ('C', 'Cattle taken in war and redistributed by the king are booty, credited under Military (G3.1): an ordinary herding economy.', '战掠之牛由王再分配属战利品，计入军事（G3.1）：一般畜牧经济。', 'D11', 'rungZ'),
  'mil': ('B', "Shaka's regiments broke the Ndwandwe (1819) and dominated the lands from the Pongola to the Mzimkhulu: hegemony among its neighbours.", '沙卡之兵团破恩德万德韦（1819年），称雄蓬戈拉河至姆齐姆库卢河之间：称雄邻近。', 'D11', 'rungZ'),
  'tech': ('C', 'The short stabbing spear and the horns formation are Military (G3.1): iron and herding in ordinary use.', '短刺矛与牛角阵属军事（G3.1）：铁器与畜牧循常使用。', 'D11', 'rungZ'),
  'soc': ('C', 'Young men bound to the regiments for years; the wars fell mostly on neighbours: no toll of a tenth in its lands (G9.2).', '青年久服兵团；战祸多及邻邦，境内未见十分之一之死亡（G9.2）。', 'D11', 'notoll')})
# ---- West Africa
P('P00857-06', '0 + 0 + 0', 'Administration: appointed officials and the Kumasi council (Wilks); Succession: Osei Bonsu by the rule of the Golden Stool; the coast wars are Military.',
  '行政：委任官员与库马西议会（威尔克斯）；更替：奥塞·邦苏依金凳之制继位；沿海战事属军事。', {
  'econ': ONE('B', 'Gold and the kola trade to the north, with direct access to the coast after 1807: first of the Gold Coast, not a world leader.', '黄金与北运之可乐果，1807年后直通海岸：黄金海岸之首，非世界领先。'),
  'mil': PEER('Absorbed the Fante (1807-1816) and beat the British at Nsamankow (1824): first among its neighbours, short of the leaders.', '并芳蒂（1807—1816年），于恩萨曼考败英军（1824年）：称雄邻近，不及领先者。'),
  'soc': SHR('About a third of the Ashanti were enslaved (enwiki, after Lovejoy); raids and the Atlantic trade continued (G9.1).', '阿散蒂人约三分之一为奴（英文维基，据洛夫乔伊）；劫掠与大西洋贸易未止（G9.1）。')}, SRC7)
P('P02304-01', '', '', '', {
  'econ': ONE('B', 'Trade on the upper Calabar river with the European ships: one trade, above the ordinary (§4.1 B).', '上卡拉巴尔河与欧洲船只之贸易：单一贸易，高于一般（§4.1 B）。'),
  'cult': CULB('Ekpe lodges and nsibidi signs, taken up by the Cross River and Cameroons peoples: a regional form (§4.3 B).', '埃克佩会社与恩西比迪符号为克罗斯河与喀麦隆诸民族采用：区域性形式（§4.3 B）。'),
  'soc': NOSHR('House slavery and the slave trade are named; no share is recorded for Old Calabar, outside the lower Niger (G9.3).', '写明家奴与奴隶贸易；旧卡拉巴尔在下尼日尔之外，无比例记载（G9.3）。')}, SRC7)
P('P02303-01', '0 0 0 0 0', 'Tests ordinary: kings of the Duke and Eyamba houses chosen through Ekpe; no civil war recorded.',
  '五项皆属一般：杜克与埃扬巴两家之王经埃克佩会社推立；未见内战。', {
  'econ': ONE('B', 'Old Calabar exported several thousand slaves a year, one trade: B at most (§4.1; S416 D5).', '旧卡拉巴尔年输出奴隶数千，单一贸易：至多B（§4.1；S416 D5）。'),
  'cult': CULB('Ekpe lodges and nsibidi signs, taken up by the Cross River and Cameroons peoples: a regional form (§4.3 B).', '埃克佩会社与恩西比迪符号为克罗斯河与喀麦隆诸民族采用：区域性形式（§4.3 B）。'),
  'soc': NOSHR('House slavery and the slave trade are named; no share is recorded for Old Calabar, outside the lower Niger (G9.3).', '写明家奴与奴隶贸易；旧卡拉巴尔在下尼日尔之外，无比例记载（G9.3）。')}, SRC7)
P('P02303-02', '0 + 0 0 0', "Administration: Great Duke Ephraim fixed the comey and ran the town's trade through Ekpe; the other tests ordinary: one strong test (G8.3).",
  '行政：大公爵以法莲定关税，借埃克佩会社掌全镇贸易；余项一般：仅一项为强（G8.3）。', {
  'econ': ONE('B', "Great Duke Ephraim's slave and palm-oil trade: one port's trade, B at most (§4.1; S416 D5).", '大公爵以法莲之奴隶与棕榈油贸易：一港之贸易，至多B（§4.1；S416 D5）。'),
  'cult': CULB('Ekpe lodges and nsibidi signs, taken up by the Cross River and Cameroons peoples: a regional form (§4.3 B).', '埃克佩会社与恩西比迪符号为克罗斯河与喀麦隆诸民族采用：区域性形式（§4.3 B）。'),
  'soc': NOSHR('House slavery and the slave trade are named; no share is recorded for Old Calabar, outside the lower Niger (G9.3).', '写明家奴与奴隶贸易；旧卡拉巴尔在下尼日尔之外，无比例记载（G9.3）。')}, SRC7)
P('P00833-06', '0 0 0 0 0', 'Tests ordinary: long reigns of the Awlad Ahmad bin Daman emirs; the defeat by Futa Toro (1786) opened the phase.',
  '五项皆属一般：特拉扎埃米尔久在位；1786年败于富塔托罗为本阶段之始。', {
  'econ': ONE('B', 'Gum arabic sold at Saint-Louis and Portendick, its main source: one export (§4.1; S416 D5).', '阿拉伯胶售于圣路易与波滕迪克，为其主要来源：单一出口（§4.1；S416 D5）。'),
  'cult': ('C', 'Zawaya scholarship in the common Saharan Maliki forms; no work of its own named.', '学者部落之学问循撒哈拉马立克派通行之式；未见自身之作。', 'D9', 'reg'),
  'soc': NOSHR('Warrior, zawaya, tributary and slave ranks; no share recorded for the emirates north of the river (G9.3).', '武士、学者、纳贡者与奴隶诸等；河北诸埃米尔国无比例记载（G9.3）。')}, SRC7)
P('P02287-04', '0 0 + + 0', 'Law: the Osugbo courts; Succession: long reigns of the Awujale by rule; the Owu war is Military.',
  '法令：奥苏博法庭；更替：阿乌贾莱依制久在位；奥武之战属军事。', {
  'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); the Owu war fed the trade (G9.1).', '约鲁巴人约三分之一为奴（英文维基，据洛夫乔伊）；奥武之战助长贩奴（G9.1）。')}, SRC7)
P('P00875-05', '', '', '', {
  'econ': ONE('B', 'Hides, gold and slaves sold to the factories of the Rio Pongo and Rio Nunez: one trade (§4.1; S416 D5).', '皮革、黄金与奴隶售予蓬戈河与努涅斯河之商站：单一贸易（§4.1；S416 D5）。'),
  'cult': CULB('Fulfulde verse in Arabic script and the schools of Labé and Timbo, read across Upper Guinea (§4.3 B).', '以阿拉伯字母书写之富拉语诗与拉贝、廷博之学校，传读上几内亚（§4.3 B）。'),
  'soc': ('D', 'Slaves, perhaps half the people, worked the farms (Rodney, Lovejoy); the Hubbu revolt (1840s) came later (G9.1).', '奴隶或占人口之半，耕作田地（罗德尼、洛夫乔伊）；胡布起事在后（G9.1）。', 'D6', 'own')}, SRC7)
P('P02299-02', '0 0 0 0 0', 'Tests ordinary: the Amakiri house founded a new line of kings; the wars with Bonny are Military.',
  '五项皆属一般：阿马基里家族开新王系；与邦尼之战属军事。', {
  'econ': ONE('B', 'New Calabar, one of three ports that shipped nine-tenths of the Bight of Biafra\'s slaves: one trade (§4.1).', '新卡拉巴尔为比夫拉湾九成奴隶输出三港之一：单一贸易（§4.1）。'),
  'soc': SHR('At least half the people of the lower Niger were enslaved (enwiki, after Lovejoy); house slaves filled the canoe houses (G9.1).', '下尼日尔诸民至少半数为奴（英文维基，据洛夫乔伊）；家奴充斥各独木舟家（G9.1）。')}, SRC7)
P('P02298-02', '0 + 0 0 0', "Administration: Opubo fixed the comey paid by ships and ran the trade through the houses; the other tests ordinary.",
  '行政：奥普博定船只所纳关税，经诸家族掌贸易；余项一般。', {
  'econ': ONE('B', "Bonny led the Bight of Biafra's slave exports, then palm oil: one trade, B at most (§4.1; S416 D5).", '邦尼领比夫拉湾奴隶出口，后转棕榈油：单一贸易，至多B（§4.1；S416 D5）。'),
  'mil': ('C', 'War canoes guarded its trade routes; no main rival was beaten (§4.2 C).', '战舟护卫商路；未击败主要对手（§4.2 C）。', 'D1', 'held'),
  'soc': SHR('At least half the people of the lower Niger were enslaved (enwiki, after Lovejoy); Igbo house slaves made up most of Bonny (G9.1).', '下尼日尔诸民至少半数为奴（英文维基，据洛夫乔伊）；邦尼多为伊博家奴（G9.1）。')}, SRC7)
P('P02322-03', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): long reigns until the Egba took the town.',
  '证据有限；五项无从判读（G5）：诸王久在位，直至埃格巴取其城。', {
  'mil': OVR('Conquered by the Egba of Abeokuta (§4.2 D: invader named).', '为阿贝奥库塔之埃格巴人所征服（§4.2 D：写明入侵者）。'),
  'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); the wars sent captives to the coast (G9.1).', '约鲁巴人约三分之一为奴（英文维基，据洛夫乔伊）；战事送俘虏至海岸（G9.1）。')}, SRC7)
P('P02278-02', '0 0 0 0 0', 'Tests ordinary: short reigns under the rotation among the royal branches; no civil war recorded.',
  '五项皆属一般：王族诸支轮替，在位多短；未见内战。', {
  'econ': ONE('B', 'Slaves and then palm oil through the lagoon to Lagos and Ouidah: one trade (§4.1; S416 D5).', '经泻湖至拉各斯与维达之奴隶，后为棕榈油：单一贸易（§4.1；S416 D5）。'),
  'soc': NOSHR('Slaves sold to the Atlantic trade; no share in bondage recorded for the Gun kingdom (G9.3).', '奴隶售入大西洋贸易；未见古恩王国之依附比例（G9.3）。')}, SRC7)
P('P02266-04', '0 0 0 0 0', "Tests ordinary: Akengbuwa's long reign; the interregnum after his death (1848) came at the end (G4.1).",
  '五项皆属一般：阿肯布瓦久在位；其死后之空位（1848年）在末（G4.1）。', {
  'tech': ARMS('Swivel-mounted blunderbuss batteries on war canoes (Landolphe)', '战舟上之回旋喇叭枪炮组（朗多尔夫）'),
  'soc': SHR('At least half the people of the lower Niger were enslaved (enwiki, after Lovejoy); the Itsekiri houses held many (G9.1).', '下尼日尔诸民至少半数为奴（英文维基，据洛夫乔伊）；伊策基里诸家多蓄奴（G9.1）。')}, SRC7)
P('P02300-02', '0 0 0 0 -', 'Integration weak: Bassambiri split from Nembe under King Boy; the other tests ordinary.',
  '整合为弱：巴桑比里在博伊王治下与嫩贝分立；余项一般。', {
  'econ': ONE('B', 'The slave trade moved to the Brass river after 1807, then palm oil: one trade (§4.1; S416 D5).', '1807年后奴隶贸易移至布拉斯河，后转棕榈油：单一贸易（§4.1；S416 D5）。'),
  'soc': SHR('At least half the people of the lower Niger were enslaved (enwiki, after Lovejoy); house slaves manned the canoes (G9.1).', '下尼日尔诸民至少半数为奴（英文维基，据洛夫乔伊）；家奴操舟（G9.1）。')}, SRC7)
P('P00922-01', '0 0 + 0 +', 'Law: sharia courts set up in the conquered states; Integration: flag-bearers made emirs of Kano, Katsina and Zaria under the caliph.',
  '法令：于所征诸国立伊斯兰法庭；整合：授旗者为卡诺、卡齐纳与扎里亚之埃米尔，统于哈里发。', {
  'mil': PEER('Overthrew the Hausa kingdoms in four years (1804-1808): the leading power of the central Sudan, far short of 1810\'s leaders.', '四年内推翻豪萨诸国（1804—1808年）：中苏丹之首强，远不及1810年之领先者。'),
  'cult': ('B', 'The Arabic and Fulfulde works of Usman, Abdullahi and Bello, read across the Sudan: a regional centre, below the era\'s great centres.', '奥斯曼、阿卜杜拉与贝洛之阿拉伯文与富拉文著作传读苏丹各地：区域中心，未及当世大中心。', 'D3', 'level'),
  'soc': SHR('Slaves were a quarter to a half of the caliphate\'s people (Lovejoy) and the jihad enslaved many more (G9.1).', '奴隶占哈里发国人口四分之一至一半（洛夫乔伊），圣战更掳众多（G9.1）。')}, ('lovejoy_sokoto_slavery', 'enwiki_history_of_slavery_africa'))
P('P00866-05', '0 0 0 0 -', 'Integration weak: Massina lost to Seku Amadu after Noukouma (1818); the other tests ordinary.',
  '整合为弱：努库马之战（1818年）后失马西纳于塞库·阿马杜；余项一般。', {
  'soc': SHR('About a third of the people of the Western Sudan states, Segou among them, were enslaved (enwiki) (G9.1).', '西苏丹诸国（塞古在内）约三分之一人口为奴（英文维基）（G9.1）。')}, SRC7)
# ---- Caribbean and the Americas
P('P00919-01', '0 0 - 0 0', 'Order ordinary; Law weak: decrees by the emperor and the massacre of 1804; the revolt of 1806 that killed him ended the phase.',
  '秩序一般；法令为弱：皇帝之诏令与1804年之屠杀；1806年之叛乱杀之，终结本阶段。', {
  'econ': ECD('Sugar output a fraction of 1789 after the war, the estates worked under compulsion: a breakdown (§4.1 D).', '战后糖产仅及1789年之一部，种植园强迫劳作：崩坏（§4.1 D）。'),
  'mil': ('C', "Forts built in the interior against a French return; the siege of Santo Domingo (1805) failed: held its own.", '于内陆筑堡以防法国复来；围圣多明各（1805年）未克：守土。', 'D1', 'held'),
  'soc': ('D', 'Cultivators, most of the people, were bound to the estates under armed overseers (G9.1).', '耕者占人口大半，于武装监工下束缚于种植园（G9.1）。', 'D6', 'force')})
P('P00939-01', '', '', '', {
  'mil': ('C', 'A large standing army held the north; the war with the southern republic stood still: held its own.', '庞大常备军守北方；与南方共和国之战相持：守土。', 'D1', 'held'),
  'tech': ('C', "The Citadelle Laferrière and Sans-Souci are building, credited under Culture (G3.1).", '拉费里耶尔堡与无忧宫属建筑，计入文化（G3.1）。', 'D4', 'g31'),
  'soc': ('D', 'The Code Henry bound the field labourers, most of the people, to the estates (G9.1).', '《亨利法典》将占人口大半之田工束缚于种植园（G9.1）。', 'D6', 'force')})
P('P00963-03', '0 0 0 0 0', 'Tests ordinary: the Constituent Assembly and three triumvirates in two years; the civil war of 1826 came later.',
  '五项皆属一般：两年间之制宪会议与三届三人执政；1826年之内战在后。', {
  'econ': ECD('The federal treasury empty and the British loan sought: no revenue to pay the state (§4.1 D).', '联邦国库空虚，求借英款：无以支应国用（§4.1 D）。'),
  'soc': ('C', 'Slavery abolished (1824); slaves were few, and no livelihood fact held for most of the phase (G9.3).', '废除奴隶制（1824年）；奴隶甚少，未见贯穿多数年份之生计事实（G9.3）。', 'D6', 'abol')})
P('P00938-01', '', '', '', {
  'econ': ECD('The earthquake of 1812 destroyed Caracas and the war cut the cacao trade: a breakdown (§4.1 D).', '1812年地震毁加拉加斯，战事断可可贸易：崩坏（§4.1 D）。'),
  'mil': OVR("Monteverde's royalist army destroyed the republic (1812) (§4.2 D: invader named).", '蒙特韦尔德之保王军毁共和国（1812年）（§4.2 D：写明入侵者）。'),
  'soc': ('C', 'Slaves were under a tenth of Venezuela; the earthquake killed 15,000-20,000, about 2 %: C (G9.1, G9.2).', '奴隶不及委内瑞拉人口十分之一；地震死一万五千至二万，约百分之二：C（G9.1、G9.2）。', 'D12', 'notoll')})
P('P02419-01', '', '', '', {
  'econ': ECD('War with the United Provinces and the royalists cut trade and revenue in its two years: a breakdown (§4.1 D).', '与联合省及保王军之战两年间断贸易与岁入：崩坏（§4.1 D）。')})
P('P02420-01', '', '', '', {})
P('P00959-06', '0 0 0 0 0', "Tests ordinary: O'Higgins governed by decree as Supreme Director and abdicated in 1823 without civil war.",
  '五项皆属一般：奥希金斯以最高执政身份发令，1823年退位未起内战。', {
  'mil': PEER("Won Maipú (1818), and Cochrane's navy carried San Martín to Peru: the leading power of the Pacific coast, short of the leaders.", '胜于迈普（1818年），科克伦之海军载圣马丁至秘鲁：太平洋沿岸之首强，不及领先者。')})
P('P00960-01', '0 0 0 0 -', "Integration weak: Páez's revolt in Venezuela (1826); the other tests ordinary under the Cúcuta constitution.",
  '整合为弱：派斯于委内瑞拉起事（1826年）；库库塔宪法下余项一般。', {
  'mil': PEER("Bolívar's armies freed Venezuela, Ecuador and Peru (Ayacucho, 1824): the leading power of South America, forces short of Europe's.", '玻利瓦尔之军解放委内瑞拉、厄瓜多尔与秘鲁（阿亚库乔，1824年）：南美首强，兵力不及欧洲。')})
P('P01433-01', '', '', '', {
  'econ': ECD('The War to the Death wrecked the plantations and the cacao trade: a breakdown (§4.1 D).', '殊死战争毁种植园与可可贸易：崩坏（§4.1 D）。'),
  'soc': ('D', 'The War to the Death filled the phase with massacres; Venezuela lost a quarter to a third of its people in the wars (G9.2).', '殊死战争使本阶段屠杀不绝；委内瑞拉于战中失人口四分之一至三分之一（G9.2）。', 'D12', 'ven')}, ('venezuela_population_war',))
P('P01434-01', '0 0 0 0 0', 'Tests ordinary: the Council of State and the Congress of Angostura (1819) governed the free provinces; no revolt recorded.',
  '五项皆属一般：国务会议与安戈斯图拉国会（1819年）治理自由诸省；未见叛乱。', {
  'econ': ECD('The war still held the llanos and the ports, the cacao trade cut: a breakdown (§4.1 D).', '战事仍据牧原与港口，可可贸易断绝：崩坏（§4.1 D）。')})
P('P00937-01', '- 0 0 0 -', 'Order weak: civil war between centralists and federalists; Integration weak: Cundinamarca and the royalist provinces apart.',
  '秩序为弱：集权派与联邦派内战；整合为弱：昆迪纳马卡与保王诸省自立。', {
  'econ': ECD('Civil war and the royalist reconquest cut trade and revenue: a breakdown (§4.1 D).', '内战与保王军之再征服断贸易与岁入：崩坏（§4.1 D）。'),
  'mil': OVR("Morillo's Spanish expedition retook New Granada (1815-1816) (§4.2 D: invader named).", '莫里略之西班牙远征军重取新格拉纳达（1815—1816年）（§4.2 D：写明入侵者）。')})
P('P00955-01', '- 0 0 0 -', "Order weak: war with Artigas's Federal League and the collapse of 1820; Integration weak: Paraguay and the Littoral outside its control.",
  '秩序为弱：与阿蒂加斯联盟之战及1820年之崩溃；整合为弱：巴拉圭与沿河诸省不受其制。', {
  'mil': PEER("San Martín's Army of the Andes freed Chile (Chacabuco, Maipú): the leading power of southern South America, short of the leaders.", '圣马丁之安第斯军解放智利（查卡布科、迈普）：本区域首强，不及领先者。')})
# ---- Asia
P('P00863-05', '0 + 0 0 +', 'Administration: a standing army and new revenue offices; Integration: Tashkent and Turkestan held; Alim\'s murder (1811) did not break the state.',
  '行政：常备军与新税司；整合：据塔什干与突厥斯坦；阿利姆遇刺（1811年）未致国裂。')
P('P00816-03', '0 0 0 + +', 'Succession: shoguns by rule; Integration: the domains held by alternate attendance; the Kansei and Tenpō reforms failed (Administration ordinary).',
  '更替：将军依制继承；整合：参勤交代维系诸藩；宽政与天保改革失败（行政一般）。', {
  'cult': ('A', 'Hokusai and Hiroshige, later taken up across Europe as Japonisme, with kabuki and kokugaku: beside Paris and London a world centre of art.', '北斋与广重，后为欧洲日本主义所取法，并有歌舞伎与国学：与巴黎、伦敦并为世界艺术中心。', 'D3', 'twocont'),
  'soc': ('C', 'The Tenpō famine (1833-1837) killed a few hundred thousand of some thirty million, about 1 % (G9.2).', '天保饥荒（1833—1837年）死数十万，约三千万人之百分之一（G9.2）。', 'D12', 'notoll')})
P('P00831-03', '0 0 0 + 0', 'Succession: Jiaqing and Daoguang by the sealed-casket rule; the White Lotus rising (1796-1804) was put down; the other tests ordinary.',
  '更替：嘉庆与道光依秘密建储；白莲教起事（1796—1804年）平定；余项一般。', {
  'soc': ('C', 'The White Lotus war and the dearths of the 1830s are named; no toll of a tenth of the empire recorded (G9.2 reading 2).', '写明白莲教之战与道光年间之荒歉；未见全国十分之一之死亡（G9.2读法二）。', 'D12', 'notoll')})
P('P01760-03', '0 0 0 0 0', 'Tests ordinary: the mehtar ruled through appointed officials and a daily durbar; succession wars among his sons came later.',
  '五项皆属一般：梅塔尔经委任官员与每日议事而治；诸子争位在后。', {
  'soc': ('C', 'Slave raiding and the sale of captives are named; no share in bondage or toll of a tenth recorded (G9.3).', '写明劫奴与贩卖俘虏；未见依附比例或十分之一之死亡（G9.3）。', 'D8', 'chit')})
P('P00892-11', '0 0 0 - 0', 'Succession weak: Rana Bahadur murdered (1806) and Bhimsen Thapa\'s purge; the other tests ordinary.',
  '更替为弱：拉纳·巴哈杜尔遇刺（1806年）与比姆森·塔帕之清洗；余项一般。', {
  'mil': PEER('Ruled from the Tista to the Sutlej and held the Company at Kalunga (1814), but lost the war (Sugauli, 1816).', '自提斯塔河至萨特莱杰河，于卡伦加挡东印度公司（1814年），然终败（萨高利，1816年）。'),
  'tech': ARMS("Bhimsen Thapa's arsenal and drilled regiments", '比姆森·塔帕之兵工厂与操练之兵'),
  'soc': ('C', 'Slavery and bonded labour were under a tenth (about 51,000 freed in 1924); no famine or toll recorded (G9.1).', '奴隶与债役不及十分之一（1924年释放约五万一千人）；未见饥荒或死亡（G9.1）。', 'D6', 'fact')})
P('P00911-01', '+ + 0 0 +', 'Order: peace inside the Punjab; Administration: kardars and diwans collected the revenue; Integration: Multan, Kashmir and Peshawar held under governors.',
  '秩序：旁遮普境内和平；行政：收税官与财政官征赋；整合：木尔坦、克什米尔与白沙瓦归总督。', {
  'mil': PEER('The European-drilled Fauj-i-Khas took Multan, Kashmir and Peshawar: first power of north India, short of the Company and the leaders.', '欧式操练之亲军取木尔坦、克什米尔与白沙瓦：北印度首强，不及东印度公司与领先者。'),
  'tech': ARMS('Lahore foundries casting European-pattern artillery', '拉合尔铸造欧式火炮之工场'),
  'soc': ('C', 'No famine or toll of about a tenth recorded; caste strata are a label, not a livelihood fact (G9).', '未见饥荒或约十分之一之死亡；种姓阶层属标签，非生计事实（G9）。', 'D9', 'lab')})
P('P01638-02', '0 0 0 - 0', "Succession weak: Zhu Fenghua's bid for life tenure split the member kongsis; the other tests ordinary.",
  '更替为弱：朱凤华谋终身任职，致成员公司分裂；余项一般。', {
  'soc': ('C', 'Shares and mutual aid for kongsi members only; no livelihood fact for the Dayak and Malay majority (G9.3).', '股份与互助仅及公司成员；达雅与马来多数无生计事实（G9.3）。', 'D6', 'kongsi')})
P('P00887-02', '0 + 0 0 0', 'Administration: the revenue inquests (sittans) of 1784 and 1803; the other tests ordinary: one strong test (G8.3).',
  '行政：1784与1803年之户赋清查；余项一般：仅一项为强（G8.3）。', {
  'econ': ('C', 'The inquests are Governance (G3.1); rice farming and the India and China trade: an ordinary economy.', '清查属治理（G3.1）；稻作与印度、中国之贸易：一般经济。', 'D2', 'g31'),
  'tech': ARMS('Portuguese and Indian gunners, cast cannon and forts', '葡萄牙与印度炮手、铸炮与城堡')})
P('P00897-05', '', '', '', {
  'soc': ('C', 'Shares and mutual aid for kongsi members only; no livelihood fact for the Dayak and Malay majority (G9.3).', '股份与互助仅及公司成员；达雅与马来多数无生计事实（G9.3）。', 'D6', 'kongsi')})
P('P00903-04', '', '', '', {
  'econ': ('C', 'Trade with Russia and Britain grew, but no fact places the economy above the ordinary of 1815 (§4.1 C).', '与俄英贸易渐增，然无事实使其经济高于1815年之一般（§4.1 C）。', 'D2', 'row')})
P('P00621-11', '', '', '', {})
P('P00813-06', '- 0 0 - -', 'Order weak: tribal risings and civil war; Succession weak: imams deposed and murdered; Integration weak: the Tihama coast lost.',
  '秩序为弱：部落起事与内战；更替为弱：伊玛目被废被杀；整合为弱：失帖哈麦海岸。', {
  'mil': OVR('Lost the coast to the Wahhabis (1803) and to Muhammad Ali\'s Egypt (§4.2 D: invaders named).', '失海岸于瓦哈比派（1803年）与穆罕默德·阿里之埃及（§4.2 D：写明入侵者）。'),
  'cult': ('B', "Al-Shawkani's works of law and hadith: one scholar, read beyond Yemen (A test, 3; §4.3 B).", '肖卡尼之法学与圣训著作：一位学者，读者越出也门（A的检验第3项；§4.3 B）。', 'D3', 'one')})
P('P01067-13', '- 0 0 - -', 'Order weak: Saudi occupation (1803-1813); Succession weak: Ghalib deposed by the Egyptians (1813); Integration weak: Mecca held by others.',
  '秩序为弱：沙特占领（1803—1813年）；更替为弱：加利卜遭埃及废黜；整合为弱：麦加为他国所据。')
P('P01414-02', '0 0 0 0 0', 'Tests ordinary: joint rule of the Al Khalifa brothers; the civil war of 1842-1843 came at the end (G4.1).',
  '五项皆属一般：哈利法家族兄弟共治；1842—1843年之内战在末（G4.1）。', {
  'mil': PAT('Held by Omani occupation (1802), Wahhabi overlordship (1810) and the British General Treaty (1820) (§4.2 D: patrons named).', '受阿曼占领（1802年）、瓦哈比宗主（1810年）与英国总和约（1820年）（§4.2 D）。')})
# ---- Europe
P('P00726-05', '', '', '', {
  'cult': ('A', "Beethoven's symphonies and Haydn's late works made Vienna, with Paris, the world centre of music, played from London to Moscow.", '贝多芬之交响曲与海顿晚期作品使维也纳与巴黎并为世界音乐中心，伦敦至莫斯科皆演奏之。', 'D3', 'cmp')})
P('P00823-12', '0 + + 0 0', "Administration: Montgelas's centralised ministries and cadastre; Law: Feuerbach's penal code (1813); the Tyrolean rising (1809) kept Order ordinary.",
  '行政：蒙特格拉斯之集权各部与地籍；法令：费尔巴哈刑法典（1813年）；蒂罗尔起事致秩序一般。', {
  'econ': ('B', 'Internal customs abolished (1807) and church lands sold into one market: a notable commercial innovation (§4.1 B).', '废内地关税（1807年），出售教产成统一市场：显著之商业创新（§4.1 B）。', 'D2', 'fact'),
  'mil': ('C', "Contingents in Napoleon's campaigns, some 30,000 lost in Russia: an ally's forces, no rival beaten of its own (§4.2 C).", '拿破仑诸役之分遣队，约三万人殁于俄国：盟军之兵，未独败强敌（§4.2 C）。', 'D1', 'g3'),
  'soc': ('B', 'Compulsory schooling (1802) and serfdom ended (1808) (G9.3).', '义务教育（1802年）与废除农奴制（1808年）（G9.3）。', 'D6', 'sch')})
P('P00367-18', '0 0 0 0 0', 'Tests ordinary: the diets met and legislated under Vienna; the county system governed; no revolt before 1848.',
  '五项皆属一般：议会在维也纳下集会立法；州县制度治理；1848年前未见叛乱。', {
  'econ': ('C', 'Grain sold to Austria and an agrarian economy; the Chain Bridge opened only in 1849 (§4.1 C).', '谷物售奥地利，农业经济；链桥迟至1849年方通（§4.1 C）。', 'D2', 'row'),
  'soc': ('C', 'Labour dues of free tenants are a rent (D13 a); the cholera of 1831 killed about 2 % (G9.2).', '自由佃户之劳役属地租（D13 a）；1831年霍乱死约百分之二（G9.2）。', 'D13', 'robot')})
P('P00579-15', '- - 0 - -', 'Order weak: war and rival governments (Joseph I, the Cádiz Cortes); Administration weak: revenue lost; Succession weak: Bayonne; Integration weak: the juntas.',
  '秩序为弱：战争与对立政府；行政为弱：岁入尽失；更替为弱：巴约讷让位；整合为弱：美洲诸洲议会。', {
  'econ': ECD('French occupation, sieges and the famine of 1811-1812 devastated the country: a breakdown (§4.1 D).', '法军占领、围城与1811—1812年饥荒蹂躏全国：崩坏（§4.1 D）。'),
  'mil': OVR('Overrun by France (1808-1810) and freed only with Wellington\'s British armies (§4.2 D: invader and patron named).', '为法国所侵夺（1808—1810年），赖威灵顿之英军方得解放（§4.2 D：写明入侵者与庇护者）。'),
  'cult': ('B', "Goya's Disasters of War and late portraits: one painter (A test, 3); the Cádiz constitution is Governance (G3.1).", '戈雅之《战争的灾难》与晚期肖像：一位画家（A的检验第3项）；加的斯宪法属治理（G3.1）。', 'D3', 'one'),
  'soc': ('C', 'The war killed over 586,000 of some eleven million, about a twentieth: under a tenth (G9.2 reading 5).', '战争死逾五十八万六千，约一千一百万人之二十分之一：不足十分之一（G9.2读法五）。', 'D12', 'pen')}, ('napoleonic_casualties_spain',))
P('P00579-16', '', '', '', {
  'econ': ECD("American silver cut by the revolts and the debt unpaid; Garay's reform failed (1817): a breakdown (§4.1 D).", '美洲白银因叛乱而断，债务不偿；加赖改革失败（1817年）：崩坏（§4.1 D）。'),
  'mil': OVR('Beaten at Chacabuco and Maipú by the Argentine and Chilean armies, losing Chile (§4.2 D: powers named).', '于查卡布科与迈普败于阿根廷与智利之军，失智利（§4.2 D：写明对手）。')})
P('P00579-17', '- 0 0 0 -', "Order weak: the royalist risings and the Regency of Urgell (1822-1823); Integration weak: Mexico and Peru lost; French invasion at the end.",
  '秩序为弱：保王起事与乌赫尔摄政（1822—1823年）；整合为弱：失墨西哥与秘鲁；末年法军入侵。', {
  'econ': ECD('The colonial revenue lost and the Cortes in default on its loans: a breakdown (§4.1 D).', '殖民地岁入尽失，国会借款违约：崩坏（§4.1 D）。'),
  'mil': OVR("Lost Mexico and Peru and was invaded by France's Hundred Thousand Sons of Saint Louis (1823) (§4.2 D: powers named).", '失墨西哥与秘鲁，又为法国“圣路易十万子弟”所侵（1823年）（§4.2 D：写明对手）。')})
P('P00877-02', '- 0 - 0 -', 'Order weak: the Parthenopean Republic and the Sanfedist war (1799); Law weak: the Giunta di Stato\'s executions; Integration weak: the court at Palermo.',
  '秩序为弱：帕尔泰诺佩共和国与圣信军之战；法令为弱：特别法庭处决；整合为弱：朝廷居巴勒莫。', {
  'econ': ECD('Two invasions, the war of 1799 and the loss of revenue to the occupiers: a breakdown (§4.1 D).', '两度入侵、1799年之战与岁入为占领者所夺：崩坏（§4.1 D）。'),
  'mil': OVR('Overrun by France in 1799 and again in 1806 (§4.2 D: invader named).', '1799年与1806年两度为法国所侵夺（§4.2 D：写明入侵者）。'),
  'soc': ('C', 'The war and reprisals of 1799 killed thousands of some five million; no toll of a tenth recorded (G9.2).', '1799年之战与报复死者数千，约五百万人中；未见十分之一之死亡（G9.2）。', 'D12', 'notoll')})
P('P00528-14', '', '', '', {
  'econ': ECD('Three French invasions (1807-1811) and the end of the Brazil monopoly (1808, 1810): a breakdown (§4.1 D).', '法军三度入侵（1807—1811年）与巴西专营之终（1808、1810年）：崩坏（§4.1 D）。'),
  'mil': OVR("Overrun by France three times and freed only by Wellington's British army (§4.2 D: invader and patron named).", '三度为法国所侵夺，赖威灵顿之英军方得解放（§4.2 D：写明入侵者与庇护者）。')})
P('P00878-05', '', '', '', {
  'mil': PAT("Kept by Bentinck's British garrison, its only defence against Murat (§4.2 D: patron named).", '赖本廷克之英国驻军为唯一防御以拒缪拉（§4.2 D：写明庇护者）。')})
P('P00956-03', '0 0 0 0 0', 'Order ordinary: the revolution of 1820-1821 and the Sicilian rising were put down; Succession: Francis I by rule (1825); the rest ordinary.',
  '秩序一般：1820—1821年革命与西西里起事皆平；更替：1825年依制继位；余项一般。', {
  'mil': OVR('Beaten by Austria at Rieti (1821) and occupied by Austrian troops until 1827 (§4.2 D: power named).', '于列蒂败于奥地利（1821年），奥军驻占至1827年（§4.2 D：写明其国）。')})
P('P00317-04', '0 + 0 0 0', "Administration: Consalvi's reforms of revenue and courts under the Concordat; the other tests ordinary until the French annexation.",
  '行政：孔萨尔维于政教协定下改革税务与法庭；余项一般，至法国兼并。', {
  'mil': OVR('Occupied by France at Ancona and then Rome (1808) (§4.2 D: invader named).', '为法国所占，先安科纳后罗马（1808年）（§4.2 D：写明入侵者）。'),
  'soc': ('C', 'Requisitions under the occupation are named; no famine or toll of a tenth recorded (G9.2).', '写明占领下之征发；未见饥荒或十分之一之死亡（G9.2）。', 'D12', 'livd')})
P('P02221-02', '0 0 0 0 -', "Integration weak: Mustafa Reshit's revolt against the Porte (1830-1831) at the end; household rule otherwise ordinary.",
  '整合为弱：穆斯塔法·雷希特叛奥斯曼（1830—1831年）于末；家族统治余项一般。', {
  'mil': ('C', 'Beaten by Montenegro as the phase began (1796) and besieged at Rozafa at its end (1831): held its own between (G4.1).', '阶段之初败于黑山（1796年），末于罗扎法被围（1831年）：其间守土（G4.1）。', 'D1', 'end'),
  'tech': ('C', 'Muskets, forts and the crafts of Shkodër: the ordinary toolkit of its age.', '火枪、城堡与斯库台之工艺：当世通行技术。', 'D4', 'lab'),
  'soc': ('C', 'Raids and blood feuds are named; no famine or toll of a tenth recorded (G9.2).', '写明劫掠与血仇；未见饥荒或十分之一之死亡（G9.2）。', 'D12', 'livd')})
P('P00854-05', '0 0 + 0 0', "Law: Petar I's code (1798, 1803) over the clans; the other tests ordinary: one strong test (G8.3).",
  '法令：彼得一世之法典（1798、1803年）施于诸部；余项一般：仅一项为强（G8.3）。', {
  'cult': ('C', "Petar I's code is Governance (G3.1); church letters and oral epic in the common forms.", '彼得一世之法典属治理（G3.1）；教会文字与口传史诗循通行之式。', 'D3', 'law'),
  'tech': ('C', 'Muskets, mountain farming and stone building: the ordinary toolkit of its age.', '火枪、山地农耕与石构：当世通行技术。', 'D4', 'lab')})
P('P00606-07', '0 0 0 0 0', "Tests ordinary: one co-prince for a time, then Napoleon's restoration of the co-principality (1806); no revolt recorded.",
  '五项皆属一般：一度仅一共治亲王，后拿破仑复其共治（1806年）；未见叛乱。', {
  'mil': MILC('A militia only, but no war reached it and no protector kept it (§4.2; S427 D5).', '仅有民兵，然无战事及之，亦无庇护者维系（§4.2；S427 D5）。')})
P('P00920-01', '+ + + 0 +', 'Order: no revolt in France; Administration: prefects in 130 departments; Law: the five codes; Integration: the annexed lands under French law.',
  '秩序：法国境内无叛乱；行政：一百三十省之省长；法令：五部法典；整合：并入之地行法国法。', {
  'mil': ('A', 'The Grande Armée from Austerlitz to Wagram: with Britain the strongest power of 1810, its dominance within Europe.', '大军团自奥斯特里茨至瓦格拉姆：与英国并为1810年最强，称雄欧洲。', 'D1', 'euro'),
  'cult': ('A', 'Empire style, copied from Stockholm to St Petersburg, and the Musée Napoléon: with Britain and Weimar a world centre.', '帝国风格为斯德哥尔摩至圣彼得堡所仿，拿破仑博物馆：与英国、魏玛并为世界中心。', 'D3', 'cmp'),
  'tech': ('A', "Laplace, Gay-Lussac and Cuvier, the École polytechnique, Jacquard's loom (1804) and Appert's canning: with Britain at the world frontier.", '拉普拉斯、盖-吕萨克与居维叶，理工学院，雅卡尔织机（1804年）与阿佩尔罐藏：与英国并居世界前沿。', 'D4', 'cmp'),
  'soc': ('B', 'Public relief offices in every commune and the vaccination committees (from 1800); war deaths about 2-3 % (G9.2, G9.3).', '各市镇之公共救济处与种痘委员会（1800年起）；战死约百分之二至三（G9.2、G9.3）。', 'D6', 'relief')})
P('P00920-02', '0 + + 0 0', 'Administration: the prefects held until the invasion; Law: the codes; the lost annexed lands came at the end (Integration ordinary).',
  '行政：省长体制维持至入侵；法令：诸法典；所并之地之失在末（整合一般）。', {
  'cult': ('B', "The Empire's styles were made before 1812 (G4.2); two years of war added no new forms of world reach.", '帝国之风格成于1812年前（G4.2）；两年战事未增世界影响之新形式。', 'D3', 'g42'),
  'tech': ('A', "Laplace's probability (1812), Gay-Lussac's iodine work and the polytechnicians: with Britain at the world frontier.", '拉普拉斯之概率论（1812年）、盖-吕萨克之碘研究与理工学院：与英国并居世界前沿。', 'D4', 'cmp'),
  'soc': ('C', 'Mass conscription and the invasion of 1814; war deaths about 1-2 % of the Empire (G9.2).', '大规模征兵与1814年之入侵；战死约占帝国百分之一至二（G9.2）。', 'D12', 'notoll')})
P('P00904-03', '+ + + 0 +', 'Order: the Vendée pacified; Administration: the prefects (1800) and the Bank of France; Law: the Civil Code (1804); Integration: the departments.',
  '秩序：旺代平定；行政：省长（1800年）与法兰西银行；法令：民法典（1804年）；整合：诸省。', {
  'cult': ('A', "David's paintings, Chateaubriand's Génie du christianisme (1802) and the Louvre's collections: with Britain and Weimar a world centre.", '大卫之画、夏多布里昂《基督教真谛》（1802年）与卢浮宫藏品：与英国、魏玛并为世界中心。', 'D3', 'cmp'),
  'tech': ('A', "Laplace's Mécanique céleste, Lamarck and Bichat, Lebon's gas light: with Britain at the world frontier of science.", '拉普拉斯《天体力学》、拉马克与比夏、勒邦之煤气灯：与英国并居世界科学前沿。', 'D4', 'cmp'),
  'soc': ('B', 'Public relief offices in every commune and the central vaccination committee (1800) (G9.3).', '各市镇之公共救济处与中央种痘委员会（1800年）（G9.3）。', 'D6', 'relief')})
P('P00949-01', '0 + + 0 0', 'Administration: the prefects and a balanced budget; Law: the Charter and the codes; the Hundred Days and the White Terror kept the others ordinary.',
  '行政：省长与收支平衡；法令：宪章与诸法典；百日王朝与白色恐怖使余项一般。', {
  'cult': ('A', 'Chateaubriand, Lamartine and Géricault\'s Raft (1819), read and copied across Europe: with Britain a world centre of Romanticism.', '夏多布里昂、拉马丁与热里科《梅杜莎之筏》（1819年），传读仿效于全欧：与英国并为浪漫主义世界中心。', 'D3', 'cmp'),
  'tech': ('A', "Fresnel's optics, Ampère's electrodynamics (1820), Laennec's stethoscope and Niépce's first photographs: with Britain at the world frontier.", '菲涅耳光学、安培电动力学（1820年）、拉埃内克听诊器与尼埃普斯之首批照片：与英国并居世界前沿。', 'D4', 'cmp'),
  'soc': ('C', 'The dearth of 1816-1817 and the White Terror are named; no toll of a tenth recorded (G9.2).', '写明1816—1817年之荒歉与白色恐怖；未见十分之一之死亡（G9.2）。', 'D12', 'notoll')})
P('P00950-01', '', '', '', {
  'econ': ('B', "Amsterdam's trade and banks reopened after the blockade, income per head among the highest: above the ordinary (§4.1 B).", '封锁解除后阿姆斯特丹之贸易与银行重开，人均收入居前：高于一般（§4.1 B）。', 'D2', 'fact'),
  'tech': ('C', 'No new technique recorded in its two years: the ordinary toolkit of its age.', '两年间未见新技术：当世通行技术。', 'D4', 'lab')})
P('P00950-06', '', '', '', {
  'tech': ('B', "Cockerill's Seraing works (1817) built steam engines and machines, the Continent's first such: early mastery of frontier techniques (§4.4 B).", '科克里尔之塞兰工厂（1817年）造蒸汽机与机器，为大陆首创：率先掌握前沿技术（§4.4 B）。', 'D4', 'fact')})
P('P00859-03', '+ + + + 0', 'Order: no rising beyond control; Administration: the first census (1801) and the income tax; Law: courts at work; Succession: the Regency (1811) by statute.',
  '秩序：无失控之乱；行政：首次普查（1801年）与所得税；法令：法庭运作；更替：依法摄政。', {
  'econ': ('A', 'The leading industrial economy and the hub of world trade, which outlasted the Continental System: the richest of 1810.', '首要之工业经济与世界贸易枢纽，挺过大陆封锁：1810年最富者。', 'D2', 'cmp'),
  'mil': ('S', 'Trafalgar (1805) and the blockade gave command of the oceans across continents; Wellington won in Iberia and at Waterloo.', '特拉法尔加（1805年）与封锁使其制海权跨越诸大洲；威灵顿胜于伊比利亚与滑铁卢。', 'D1', 'navS'),
  'cult': ('A', 'Wordsworth, Byron and Scott, read and translated across Europe, and Bentham: with France and Weimar a world centre of letters.', '华兹华斯、拜伦与司各特传读译介于全欧，边沁：与法国、魏玛并为世界文学中心。', 'D3', 'cmp'),
  'tech': ('S', "Trevithick's locomotive (1804), Maudslay's machine tools and gas light spread the factory system worldwide over the long term.", '特里维西克之机车（1804年）、莫兹利之机床与煤气灯使工厂制度长期遍及世界。', 'D4', 'brS'),
  'soc': ('B', 'Poor Law outdoor relief by bread scales and the Sunday schools; dearth in 1800-1801 and 1812 below a tenth (G9.3).', '济贫法按面包价补助之院外救济与主日学校；1800与1812年荒歉不及十分之一（G9.3）。', 'D6', 'fact')})
# ---- Oceania
P('P00421-05', '- 0 0 - -', "Order weak: civil war from 1799; Succession weak: the Tuʻi Kanokupolu killed; Integration weak: the islands under rival chiefs.",
  '秩序为弱：1799年起内战；更替为弱：图伊卡诺库波卢被杀；整合为弱：诸岛分属对立酋长。', {
  'tech': ('D', 'Stone tools and canoes, no metal working, wheel or script of its own; muskets came only from ships (G1).', '石器与舟楫，无自身之金属加工、车轮与文字；火枪仅得自船只（G1）。', 'D4', 'world'),
  'soc': ('C', 'Half a century of war is named, but no toll of a tenth recorded (G9.2).', '写明半世纪之战，然未见十分之一之死亡（G9.2）。', 'D12', 'notoll')})

# ================================================================ THE REST (135 phases), by rule
REST = {}
Q('P00698-03', '- 0 0 - -', 'Order weak: the Kel Ewey and Kel Gress confederations fought over the town; Succession weak: sultans raised and deposed by them; Integration weak.',
  '秩序为弱：凯尔埃韦与凯尔格雷斯两部争城；更替为弱：苏丹由诸部废立；整合为弱。')
Q('P00610-06', '- 0 0 - -', 'Order weak: civil wars among the royal lineages; Succession weak: brak raised by Trarza and Cayor; Integration weak: Moorish raids unchecked.',
  '秩序为弱：王族诸支内战；更替为弱：国王由特拉扎与卡约尔所立；整合为弱：摩尔人劫掠不止。')
Q('P00821-07', '0 0 0 - -', 'Succession weak: Desi Druk rulers deposed and rival Desis at Thimphu and Punakha; Integration weak: the Penlops of Paro and Trongsa autonomous.',
  '更替为弱：第悉屡被废，廷布与普那卡另立第悉；整合为弱：帕罗与通萨之宗本自治。')
Q('P02280-01', '0 0 0 + 0', 'Succession: the awoamefia chosen in turn from two clans by rule; the wing chiefs and councils otherwise ordinary: one strong test (G8.3).',
  '更替：王依制由两氏族轮选；诸翼酋长与议会余项一般：仅一项为强（G8.3）。')
Q('P02387-01', '0 0 0 0 +', "Integration: Thulare bound the chiefdoms to the paramountcy by royal marriages; the other tests ordinary: one strong test (G8.3).",
  '整合：图拉雷以王室联姻系诸酋于宗主之下；余项一般：仅一项为强（G8.3）。')
Q('P02272-03', '+ 0 0 0 0', 'Order: a stable court under the Mogho Naba without civil war; the other tests ordinary: one strong test (G8.3).',
  '秩序：莫戈纳巴之朝廷稳定，无内战；余项一般：仅一项为强（G8.3）。')
Q('P00873-05', '0 0 0 0 +', 'Integration: twelve dependencies of the east coast held under the sayyid sultans; the other tests ordinary: one strong test (G8.3).',
  '整合：东海岸十二属地归赛义德苏丹；余项一般：仅一项为强（G8.3）。')
Q('P00530-08', '- 0 0 - 0', "Order weak: factional war between the minister Fateh Muhammad and the jamadars; Succession weak: a titular rao held captive.",
  '秩序为弱：大臣法特赫·穆罕默德与诸将派系相争；更替为弱：名义之王遭幽禁。')
Q('P02017-04', '0 0 0 - 0', 'Succession weak: disputed successions of the utsmis under Russian pressure; the other tests ordinary.',
  '更替为弱：俄国压力下乌茨米继承之争；余项一般。')
Q('P00763-07', '- - 0 - -', 'Order weak: civil war among the Hamaj regents; Administration weak: revenue by plunder; Succession weak: sultans set up and killed; Integration weak.',
  '秩序为弱：哈马吉摄政间内战；行政为弱：以劫掠取财；更替为弱：苏丹废立无常；整合为弱。')
Q('P02315-01', '0 0 + 0 +', 'Law: the serigne ruled with two assemblies under written rules; Integration: the Cap-Vert villages united against Cayor.',
  '法令：首领偕两议会依成文规条治理；整合：佛得角半岛诸村联合以拒卡约尔。')
Q('P01416-04', '- 0 0 - 0', 'Order weak: the janissary revolts and the Darqawa rising; Succession weak: deys murdered in quick succession (1805-1817).',
  '秩序为弱：近卫军兵变与达尔卡瓦起事；更替为弱：德伊接连被杀（1805—1817年）。')
Q('P00576-11', '- - 0 - 0', "Order weak: the nobles' revolts and Amir Khan's Pindaris; Administration weak: revenue mortgaged to tribute; Succession weak: the rival claimant Dhonkal Singh.",
  '秩序为弱：贵族叛乱与阿米尔·汗之平达里；行政为弱：岁入抵贡；更替为弱：东卡尔·辛格争位。')
Q('P00883-02', '- 0 0 - -', "Order weak: civil wars among Timur Shah's sons; Succession weak: rival shahs blinded and deposed; Integration weak: Kashmir and Multan lost.",
  '秩序为弱：帖木儿沙诸子内战；更替为弱：诸沙被刺瞎废黜；整合为弱：失克什米尔与木尔坦。')
Q('P00884-04', '0 0 0 0 -', 'Integration weak: Sar-i Pul seceded; a Persian-backed regency (1830) came late; the other tests ordinary.',
  '整合为弱：萨尔普勒分立；波斯支持之摄政（1830年）在后；余项一般。')
Q('P00906-07', '+ + 0 0 +', 'Order: peace after the conquest; Administration: royal governors and the sandalwood monopoly; Integration: Kauaʻi bound by treaty (1810).',
  '秩序：征服后和平；行政：王家总督与檀香木专卖；整合：考艾岛以约归附（1810年）。')
Q('P00806-03', '- 0 0 - -', 'Order weak: Afonja\'s revolt and the Ilorin jihad; Succession weak: an interregnum; Integration weak: Ilorin and the provinces seceded.',
  '秩序为弱：阿逢贾叛乱与伊洛林圣战；更替为弱：空位；整合为弱：伊洛林与诸省分立。')
Q('P00907-02', '0 + + 0 0', "Administration: Melzi's prefects and finances; Law: the French codes introduced; the other tests ordinary.",
  '行政：梅尔齐之省长与财政；法令：引入法国法典；余项一般。')
Q('P01985-03', '0 + 0 0 0', "Administration: Dawud Pasha's reformed revenue and army; the other tests ordinary: one strong test (G8.3).",
  '行政：达乌德帕夏改革税收与军队；余项一般：仅一项为强（G8.3）。')
Q('P00649-05', '- 0 0 - -', 'Order weak: the Padri war; Succession weak: the royal family killed at Kota Tangah (1815); Integration weak: the highlands under the Padri.',
  '秩序为弱：帕德里战争；更替为弱：王族于哥打丹加被杀（1815年）；整合为弱：高地落入帕德里之手。')
Q('P00929-05', '0 + 0 0 0', "Administration: Charles Frederick's reformed offices joined the new lands (1803); the other tests ordinary: one strong test (G8.3).",
  '行政：卡尔·弗里德里希之改革官署并入新地（1803年）；余项一般：仅一项为强（G8.3）。')
Q('P00923-01', '0 + + 0 0', 'Administration: prefects and a uniform tax; Law: the Napoleonic codes; the risings of 1809 put down (Order ordinary).',
  '行政：省长与统一税制；法令：拿破仑法典；1809年起事被平（秩序一般）。')
Q('P00924-04', '0 + 0 0 +', "Administration: the cadastre and state monopolies; Integration: the beys destroyed (1811) and Upper Egypt brought under Cairo.",
  '行政：地籍与国家专卖；整合：诸贝伊被灭（1811年），上埃及归开罗。')
Q('P00928-01', '0 + + 0 0', 'Administration: one administration for the new lands; Law: serfdom abolished and equal taxation (1812); the other tests ordinary.',
  '行政：新得之地设统一行政；法令：废农奴制、均赋（1812年）；余项一般。')
Q('P00929-01', '0 + + 0 0', "Administration: Reitzenstein's ministries; Law: the Badisches Landrecht (1810); the other tests ordinary.",
  '行政：赖岑施泰因之诸部；法令：巴登邦法（1810年）；余项一般。')
Q('P01616-04', '- 0 0 - 0', "Order weak: usurpation and fighting within the house; Succession weak: kings placed by Buleleng's branch.",
  '秩序为弱：篡位与王族内斗；更替为弱：国王由布莱伦一支所立。')
Q('P02060-01', '- 0 - 0 0', "Order weak: the rising of 1830 drove Charles II out; Law weak: his arbitrary rule against the estates; the other tests ordinary.",
  '秩序为弱：1830年起事逐卡尔二世；法令为弱：其专断违逆等级议会；余项一般。')
Q('P00961-02', '- 0 - - 0', 'Order weak: the Casa Mata revolt; Law weak: Congress dissolved and deputies arrested; Succession weak: the emperor overthrown (1823).',
  '秩序为弱：卡萨马塔起事；法令为弱：解散国会、逮捕议员；更替为弱：皇帝被推翻（1823年）。')
Q('P00962-03', '- 0 0 - -', 'Order weak: the Balconcillo mutiny (1823); Succession weak: two rival presidents (Riva-Agüero and Torre Tagle); Integration weak: royalist Peru.',
  '秩序为弱：巴尔孔西略兵变（1823年）；更替为弱：两总统并立；整合为弱：秘鲁多为保王军所据。')
Q('P00528-16', '- 0 0 - 0', 'Order weak: the Vilafrancada (1823) and the Abrilada (1824); Succession weak: Dom Miguel\'s coups against his father.',
  '秩序为弱：维拉弗兰卡达（1823年）与四月叛乱（1824年）；更替为弱：唐·米格尔反其父之政变。')
# C lines that are a label alone (G10)
Q('P00926-01', '0 + 0 0 0', "Administration: estates leased and worked under military overseers, the revenue collected; the other tests ordinary: one strong test (G8.3).",
  '行政：种植园出租，军官监工，岁入可收；余项一般：仅一项为强（G8.3）。')
Q('P00927-01', '0 0 0 0 0', "Tests ordinary: the senate republic, then Pétion president for life (1816); the war with the North did not break it.",
  '五项皆属一般：参议院共和，后佩蒂翁终身总统（1816年）；与北方之战未致国裂。')
Q('P00961-01', '0 0 0 0 0', 'Tests ordinary: a provisional regency under Iturbide awaiting a monarch; no revolt in its year.',
  '五项皆属一般：伊图尔维德主持之临时摄政，待君主；一年间未见叛乱。')
Q('P00999-14', '0 0 0 0 0', 'Tests ordinary: a provisional triumvirate with the constituent congress; no revolt in its year.',
  '五项皆属一般：临时三人执政与制宪国会；一年间未见叛乱。')
Q('P00962-02', '0 0 0 0 -', "Integration weak: the royalists held the highlands; San Martín's Protectorate otherwise ordinary.",
  '整合为弱：保王军据高原；圣马丁之护国政府余项一般。')
Q('P02421-01', '0 0 0 0 0', "Tests ordinary: a league of provinces under Artigas as Protector; Portugal's invasion is Military.",
  '五项皆属一般：阿蒂加斯为护国者之诸省联盟；葡萄牙入侵属军事。')
Q('P00930-05', '0 0 0 0 0', 'Tests ordinary: the grand duke governed without a constitution until 1820; no revolt recorded.',
  '五项皆属一般：大公无宪而治，至1820年；未见叛乱。')
Q('P01431-03', '0 0 0 0 0', 'Tests ordinary: patrician cantonal governments restored and a weak federal Diet; no civil war before 1830.',
  '五项皆属一般：恢复贵族州政府，联邦议会薄弱；1830年前未见内战。')
Q('P00528-15', '0 0 0 0 -', 'Integration weak: Brazil declared independence (1822); the first constitution (1822) otherwise held until the Vilafrancada.',
  '整合为弱：巴西宣布独立（1822年）；首部宪法（1822年）维持至维拉弗兰卡达。')
Q('P00870-02', '0 0 0 0 0', 'Tests ordinary: the court at Cagliari governed the island with the Stamenti; no revolt beyond control recorded.',
  '五项皆属一般：卡利亚里之朝廷偕等级议会治岛；未见失控之乱。')
Q('P00878-02', '0 0 0 0 0', 'Tests ordinary: the court at Palermo quarrelled with the barons over taxes; no civil war recorded.',
  '五项皆属一般：巴勒莫朝廷与诸男爵争税；未见内战。')
Q('P00952-01', '0 0 0 0 0', 'Tests ordinary: the duke governed with the estates under the old union; no revolt recorded.',
  '五项皆属一般：公爵依旧联合与等级议会共治；未见叛乱。')
Q('P00933-05', '0 0 0 0 0', 'Tests ordinary: the elector in conflict with the estates; no revolt in three years.',
  '五项皆属一般：选侯与等级议会相争；三年间未见叛乱。')

SRCN = ('enwiki_history_of_slavery_africa',)
REST_CELLS = {
 # D7: regional shares (Senegambia, the Western Sudan states, the Yoruba, Hausaland)
 'P00795-08': {'soc': SHR('Close to a third of the people of Senegambia were enslaved (enwiki, after Barry and Klein); ceddo raids on the peasantry (G9.1).', '塞内冈比亚近三分之一人口为奴（英文维基，据巴里与克莱因）；武士劫掠农民（G9.1）。')},
 'P00661-08': {'soc': SHR('Close to a third of the people of Senegambia were enslaved (enwiki); nobles, free men, castes and slaves (G9.1).', '塞内冈比亚近三分之一人口为奴（英文维基）；贵族、自由民、种姓与奴隶（G9.1）。')},
 'P00754-06': {'soc': SHR('Close to a third of the people of Senegambia were enslaved (enwiki); ceddo preyed on their subjects (G9.1).', '塞内冈比亚近三分之一人口为奴（英文维基）；武士欺凌臣民（G9.1）。')},
 'P02315-01': {'soc': SHR('Close to a third of the people of Senegambia were enslaved (enwiki); no lower share recorded for the Lebou (G9.1).', '塞内冈比亚近三分之一人口为奴（英文维基）；未见勒布人较低之比例（G9.1）。')},
 'P00610-06': {'soc': SHR('Close to a third of Senegambia enslaved (enwiki); over 8,000 taken from Waalo in 1775 alone (G9.1, G9.2).', '塞内冈比亚近三分之一人口为奴（英文维基）；1775年一年即自瓦洛掳走八千余人（G9.1、G9.2）。')},
 'P00790-03': {'soc': SHR('Close to a third of the people of Senegambia were enslaved (enwiki); the nyancho taxed and raided the Fula (G9.1).', '塞内冈比亚近三分之一人口为奴（英文维基）；贵族征敛并劫掠富拉人（G9.1）。')},
 'P00865-06': {'soc': SHR('About a third of the people of the Western Sudan states were enslaved (enwiki); nobles, free men, castes and slaves (G9.1).', '西苏丹诸国约三分之一人口为奴（英文维基）；贵族、自由民、种姓与奴隶（G9.1）。')},
 'P02316-02': {'soc': SHR('About a third of the people of the Western Sudan states were enslaved (enwiki); Juula masters and slaves at Sya (G9.1).', '西苏丹诸国约三分之一人口为奴（英文维基）；夏城之久拉主人与奴隶（G9.1）。')},
 'P02286-01': {'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); royals, chiefs, commoners and slaves (G9.1).', '约鲁巴人约三分之一为奴（英文维基，据洛夫乔伊）；王族、酋长、平民与奴隶（G9.1）。')},
 'P02288-03': {'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); royals, chiefs, commoners and slaves (G9.1).', '约鲁巴人约三分之一为奴（英文维基，据洛夫乔伊）；王族、酋长、平民与奴隶（G9.1）。')},
 'P02292-01': {'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); royals, chiefs, commoners and slaves (G9.1).', '约鲁巴人约三分之一为奴（英文维基，据洛夫乔伊）；王族、酋长、平民与奴隶（G9.1）。')},
 'P02289-03': {'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); refugees from the wars came in (G9.1).', '约鲁巴人约三分之一为奴（英文维基，据洛夫乔伊）；战乱难民涌入（G9.1）。')},
 'P02290-02': {'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); royals, chiefs, commoners and slaves (G9.1).', '约鲁巴人约三分之一为奴（英文维基，据洛夫乔伊）；王族、酋长、平民与奴隶（G9.1）。')},
 'P00806-03': {'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); Oyo\'s wars flooded the Atlantic trade with captives (G9.1).', '约鲁巴人约三分之一为奴（英文维基，据洛夫乔伊）；奥约之战使俘虏充斥大西洋贸易（G9.1）。')},
 'P02263-04': {'soc': SHR('Slaves were a quarter to a half of the people of Hausaland (Lovejoy); heavy taxes on the poor (G9.1).', '豪萨地区奴隶占人口四分之一至一半（洛夫乔伊）；穷人赋重（G9.1）。')},
 'P02263-05': {'soc': SHR('Slaves were a quarter to a half of the people of Hausaland (Lovejoy); the kings fought on from the north-east (G9.1).', '豪萨地区奴隶占人口四分之一至一半（洛夫乔伊）；诸王自东北续战（G9.1）。')},
 'P02264-04': {'soc': SHR('Slaves were a quarter to a half of the people of Hausaland (Lovejoy); the war with Gwandu took captives (G9.1).', '豪萨地区奴隶占人口四分之一至一半（洛夫乔伊）；与关杜之战掳人（G9.1）。')},
 'P00451-08': {'soc': SHR('Slaves were a quarter to a half of the people of Hausaland (Lovejoy); the court in exile at Zuba (G9.1).', '豪萨地区奴隶占人口四分之一至一半（洛夫乔伊）；流亡朝廷居祖巴（G9.1）。')},
 'P02375-05': {'soc': SHR('At least half the people of Kasanje were enslaved in the nineteenth century (enwiki); slaves sold to the Atlantic trade (G9.1).', '十九世纪卡桑杰至少半数人口为奴（英文维基）；奴隶售入大西洋贸易（G9.1）。')},
 # D7: bondage without a share -> C
 'P02274-03': {'soc': NOSHR('Slaves paid as tribute to Asante and raided from neighbours; no share recorded for Gonja (G9.3).', '向阿散蒂纳奴为贡，劫掠邻邦；未见贡贾之比例（G9.3）。')},
 'P02271-03': {'soc': NOSHR('Slaves paid as tribute to Asante and raided from neighbours; no share recorded for Dagbon (G9.3).', '向阿散蒂纳奴为贡，劫掠邻邦；未见达戈姆巴之比例（G9.3）。')},
 'P02280-01': {'soc': NOSHR('Slave raiding and sales to the Atlantic trade; no share in bondage recorded for the Anlo (G9.3).', '劫奴并售入大西洋贸易；未见安洛之依附比例（G9.3）。')},
 'P02377-02': {'soc': NOSHR('Slave raiding and sales to the caravans; no share recorded for Viye, outside Kasanje and the Chokwe (G9.3).', '劫奴并售予商队；比耶在卡桑杰与乔奎之外，无比例记载（G9.3）。')},
 # D12 and the D rules of G9: no toll recorded -> C
 'P00602-18': {'soc': LIVD("Plunder by the lords' soldiers and flight of peasants are named; no famine or toll of a tenth recorded (G9.2).", '写明诸侯兵卒之劫掠与农民逃散；未见饥荒或十分之一之死亡（G9.2）。')},
 'P00763-07': {'soc': LIVD('Civil war among the regents is named; no famine or toll of a tenth recorded (G9.2).', '写明摄政间之内战；未见饥荒或十分之一之死亡（G9.2）。'),
               'mil': ('C', 'The Egyptian conquest (1821) came at the phase\'s end; the civil wars are Governance (G3.1, G4.1).', '埃及征服（1821年）在阶段之末；内战属治理（G3.1、G4.1）。', 'D10', 'end')},
 'P01416-04': {'soc': ('C', 'The plague of 1817-1818 struck Algiers and the famine years are named; no share recorded for the regency (G9.2).', '写明1817—1818年阿尔及尔之疫与荒年；未见摄政国之比例（G9.2）。', 'D12', 'cap1')},
 'P00870-02': {'soc': LIVD('The famine of 1812 is named in Sardinia; no share of the people recorded (G9.2 reading 6).', '写明撒丁1812年之饥荒；未见人口比例记载（G9.2读法六）。', 'famno')},
 'P01985-03': {'soc': ('C', 'The plague and flood of 1831 struck Baghdad in the phase\'s last year: graded on its earlier years (G4.1, G9.2).', '1831年之疫与洪水袭巴格达于阶段末年：按此前年份评定（G4.1、G9.2）。', 'D12', 'end')},
 'P00881-02': {'soc': ('C', 'The sack of Karbala (1802) fell before the phase and outside its land (G4.2, G9.2); no famine or toll of a tenth.', '卡尔巴拉之劫（1802年）在本阶段之前且在其境外（G4.2、G9.2）；未见饥荒或十分之一之死亡。', 'D12', 'g42')},
 'P02220-01': {'soc': LIVD('War, flight and the reprisals of 1813 are named; no toll of a tenth recorded (G9.2).', '写明战争、逃亡与1813年之报复；未见十分之一之死亡（G9.2）。')},
 'P01984-01': {'soc': ('C', 'The Yazidi massacres (1832) fell on enemies in Sheikhan, outside its land (Military, G9.2); no toll of a tenth of its own.', '雅兹迪屠杀（1832年）施于谢汉之敌，在其境外（属军事，G9.2）；本境未见十分之一之死亡。', 'D12', 'notoll')},
 'P00926-01': {'soc': ('D', "Field labourers, most of the people, bound to Christophe's leased estates under military overseers (G9.1).", '占人口大半之田工于军官监工下束缚于克里斯托夫出租之种植园（G9.1）。', 'D6', 'force')},
 'P00530-08': {'soc': ('D', 'The famine and pestilence of 1812-1813 carried off half of those crowded into the towns (Bombay Gazetteer), and the phase ran on (G9.2).', '1812—1813年饥荒与疫病使聚居城镇者死去约半（《孟买地方志》），阶段延续（G9.2）。', 'D12', 'kutch')},
 'P00845-08': {'soc': ('D', 'The plague of 1799-1800 killed a quarter or more of Morocco (Fez about 65,000), and the phase ran on two decades (G9.2).', '1799—1800年之疫死摩洛哥四分之一以上（非斯约六万五千），阶段延续二十余年（G9.2）。', 'D12', 'mor')},
 # D13: serfdom
 'P00952-01': {'soc': ('D', 'Serfdom bound the majority of the inhabitants until 1820, the longest in Germany (G9.1).', '农奴制束缚多数居民至1820年，为德意志最久（G9.1）。', 'D13', 'serf')},
 # D5 and §4.2: Military D needs an invader or patron named
 'P00532-03': {'mil': ('C', "The Ali Raja's occupation of Malé (1752) opened the phase; it held its own for most of its years (G4.1).", '阿里王占马累（1752年）在阶段之初；多数年份守土（G4.1）。', 'D10', 'most')},
 'P02366-02': {'mil': ('C', "Radama's conquest (1823) came at the phase's end: graded on most of its years (G4.1).", '拉达马之征服（1823年）在阶段之末：按多数年份评定（G4.1）。', 'D10', 'end')},
 'P00649-05': {'mil': ('C', 'The Padri war is a civil war, read under Governance (G3.1); the Dutch came only in 1821, at the end.', '帕德里战争属内战，于治理中判读（G3.1）；荷兰人至1821年方至，在末。', 'D10', 'civ')},
 'P01431-01': {'mil': PAT("Under Napoleon's mediation, its regiments levied for his wars (the Berezina) (§4.2 D: patron named).", '受拿破仑调停，其团队被征入其战事（别列津纳）（§4.2 D：写明庇护者）。')},
 'P00659-14': {'mil': MILC('Lost half its land at Vienna (1815) as the phase began; no war or patron after (§4.2; S427 D5).', '阶段之初于维也纳会议失半境（1815年）；其后无战事亦无庇护者（§4.2；S427 D5）。')},
 'P02056-05': {'mil': PAT('Austrian troops its only defence until it joined the Confederation (1815) (§4.2 D: patron named).', '奥军为其唯一防御，至加入邦联（1815年）（§4.2 D：写明庇护者）。')},
 'P01753-04': {'mil': PAT('Held under the Company\'s guarantee of 1805, then stormed by Combermere (1826) (§4.2 D: patron named).', '依1805年东印度公司之保证存续，后为康伯米尔攻陷（1826年）（§4.2 D：写明庇护者）。')},
 'P01393-04': {'mil': OVR("Perron's brigades destroyed by the Company at Assaye and Laswari (1803), lands ceded at Surji-Anjangaon (§4.2 D: invader named).", '佩隆之旅毁于东印度公司（阿萨耶、拉斯瓦里，1803年），割地求和（§4.2 D：写明入侵者）。')},
 'P00962-03': {'mil': OVR("Lost the Intermedios campaigns to Spain's royalist armies, which held Lima twice (1823) (§4.2 D: power named).", '于中部诸港战役败于西班牙保王军，利马两度失守（1823年）（§4.2 D：写明其军）。')},
}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
for _sid, _s in (('P02375-05', SRCN), ('P02274-03', SRCN), ('P02271-03', SRCN), ('P02280-01', SRCN), ('P02377-02', SRCN),
                 ('P00795-08', SRCN), ('P00661-08', SRCN), ('P00754-06', SRCN), ('P02315-01', SRCN), ('P00610-06', SRCN), ('P00790-03', SRCN),
                 ('P00865-06', SRCN), ('P02316-02', SRCN), ('P02286-01', SRCN), ('P02288-03', SRCN), ('P02292-01', SRCN), ('P02289-03', SRCN),
                 ('P02290-02', SRCN), ('P00806-03', SRCN), ('P02263-04', ('lovejoy_sokoto_slavery',)), ('P02263-05', ('lovejoy_sokoto_slavery',)),
                 ('P02264-04', ('lovejoy_sokoto_slavery',)), ('P00451-08', ('lovejoy_sokoto_slavery',)), ('P00530-08', ('bombay_gazetteer_cutch',)),
                 ('P00845-08', ('morocco_plague_1799',)), ('P00952-01', ('mecklenburg_serfdom_1820',))):
    t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], t[3], _s)


# ================================================================ S429 additions (M1f-2, era E09, rubric 4.5)
SES = 'S429'
PART = 'M1f-2'
RUBRIC = '4.5'
ERA = 'E09'
RUNGD = 'D5'
PROBE = False
RS.update({
 'usD': ('about a sixth of the people were enslaved (2,487,355 of 17,069,453 in the census of 1840): "about a fifth" read as about 15 % (S427 D6 a): D from 1800 (G9.1).',
         '约六分之一人口为奴（1840年人口普查：17,069,453人中2,487,355人）；“约五分之一”按约15%读（S427 D6 a）：1800年后为D（G9.1）。'),
 'texD': ('slaves rose from about 12 % (1835) to 27 % of the people at the first census (1847), about a fifth or more for most years: D from 1800 (G9.1).',
          '奴隶自约12%（1835年）升至首次普查之27%（1847年），多数年份约五分之一以上：1800年后为D（G9.1）。'),
 'brD': ('about three in ten were slaves (1,107,389 of 3,596,132 in 1819): D from 1800 (G9.1).',
         '约十分之三为奴（1819年：3,596,132人中1,107,389人）：1800年后为D（G9.1）。'),
 'bukD': ("Wolff (1843-1845) counted 200,000 Persian slaves among 1.2 million, about a sixth: D from 1800 (G9.1; one traveller's estimate).",
          '沃尔夫（1843—1845年）记一百二十万人中有波斯奴二十万，约六分之一：1800年后为D（G9.1；一位旅行者之估计）。'),
 'khiC': ('about 29,300 Persian slaves were counted at the conquest (1873), some 4 % of the stored 0.8 million: under a tenth, C with the slavery named (G9.1).',
          '征服时（1873年）计波斯奴约29,300人，约占所存八十万人之4%：不足十分之一，C并写明奴隶制（G9.1）。'),
 'omD': ('two-thirds of Zanzibar and Pemba were slaves (Smee 1811; Burton 1858), some 130,000-260,000 of the stored 1 million, about a fifth: D (G9.1).',
         '桑给巴尔与奔巴三分之二为奴（斯米1811年；伯顿1858年），约十三万至二十六万，占所存一百万之约五分之一：D（G9.1）。'),
 'egyD': ('peasants who fled their villages to escape cotton work, taxes or the corvée were caught and sent back (Fahmy): personal bondage of most of the people, D from 1800 (G9.1; the S428 D13 reading; D6 a).',
          '为逃棉作、赋税或徭役而离村之农民被捕送回（法赫米）：多数人口之人身依附，1800年后为D（G9.1；依S428 D13之读法；D6 a）。'),
 'rusD': ('private serfs were about 38 % of the people before 1861 (enwiki), bound to their lords without free movement: D from 1800 (G9.1; S428 D13 a).',
          '1861年前私有农奴约占人口38%（英文维基），束缚于领主、无迁徙自由：1800年后为D（G9.1；S428 D13 a）。'),
 'imeD': ('fanompoana forced labour bound the free subjects of Imerina and, with war and disease, made the state a negative demographic force (Campbell): D (G9.1, G9.2).',
          '劳役制束缚伊梅里纳之自由民，加以战争与疾病，使国家成为人口减少之力（坎贝尔）：D（G9.1、G9.2）。'),
 'sokD': ("slaves were a quarter to a half of the caliphate's people (Lovejoy): D from 1800 (G9.1), as for 1804-1817 (S428).",
          '奴隶占哈里发国人口四分之一至一半（洛夫乔伊）：1800年后为D（G9.1），同1804—1817年（S428）。'),
 'grD': ('the people of the liberated lands fell from about 939,000 (1821) to 753,400 at the census of 1828, about a fifth lost (enwiki): D (G9.2).',
         '解放区人口自约939,000（1821年）降至1828年普查之753,400，失约五分之一（英文维基）：D（G9.2）。'),
 'hawD': ('whooping cough and measles killed some 22,000 of the 130,313 counted in 1831-1832, about a sixth, and the phase ran on (G9.2; D8 a).',
          '百日咳与麻疹致1831—1832年所计130,313人中约22,000人死亡，约六分之一，阶段延续（G9.2；D8 a）。'),
 'vdemL': ("life expectancy in the world's bottom fifth (V-Dem e_pelifeex, median percentile over the phase's years): D (G9, G1; R5's check, S427 D10 a; D11 a).",
           '预期寿命居世界末五分之一（V-Dem e_pelifeex，本阶段各年百分位之中位数）：D（G9、G1；R5之检查，S427 D10 a；D11 a）。'),
 'vdemE': ("income per head in the world's bottom fifth (V-Dem e_gdppc, median percentile over the phase's years): D (G6; S427 D10 a; D11 a).",
           '人均收入居世界末五分之一（V-Dem e_gdppc，本阶段各年百分位之中位数）：D（G6；S427 D10 a；D11 a）。'),
 'topE': ('from 1800 Economy A needs income per head in about the top tenth (S427 D4 a); the V-Dem median percentile over the phase is lower: B.',
          '1800年后经济A须人均收入约居前十分之一（S427 D4 a）；本阶段V-Dem百分位中位数较低：B。'),
 'topS': ('from 1800 Social welfare A needs the indicator in about the top tenth (S427 D4 a); life expectancy (V-Dem) is lower: B (D12 a).',
          '1800年后民生A须指标约居前十分之一（S427 D4 a）；V-Dem预期寿命较低：B（D12 a）。'),
 'cmpE': ('A test met and the indicator in the top tenth (S427 D4 a); the line names the comparison and the percentile (G7).',
          'A的检验通过，指标居前十分之一（S427 D4 a）；理由写明比较对象与百分位（G7）。'),
 'upE': ('income per head in the upper fifth (V-Dem) with no breakdown inside the phase: the B row (§4.1 B; S427 D4 a).',
         '人均收入居上五分之一（V-Dem），本阶段无崩坏：B档（§4.1 B；S427 D4 a）。'),
 'sch2': ('a named livelihood fact of most of the phase: compulsory schooling or church reading examinations, with life expectancy in the upper fifth (V-Dem) (G9.3; D12 a).',
          '贯穿多数年份之具名生计事实：义务教育或教会识字考查，且预期寿命居上五分之一（V-Dem）（G9.3；D12 a）。'),
 'natC': ('labour and pass laws and the apprenticing of African children are named, but no share of the people bound and no toll of a tenth is recorded: C (G9.1; D13 a).',
          '写明劳役、通行法与非洲儿童之学徒制，然无受束缚人口之比例，亦无十分之一之死亡：C（G9.1；D13 a）。'),
 'oneC': ('one court, city or scholar is B at most; nothing here is above the common forms of its age (G1, v4.4).',
          '一廷、一城或一学者至多B；此处无高于当世通行之作（G1，v4.4）。'),
 'twoD': ('Culture counts creation and diffusion; censorship, isolation or persecution is policy, not a Culture grade (G10).',
          '文化计创造与传播；审查、闭关或迫害属政策，不定文化等级（G10）。'),
})
SOURCES = [
 ('us_census_1840', 'enwiki "1840 United States census" (17,069,453 people, 2,487,355 slaves) and the Census Bureau compendium (read through search extracts, S429)',
  'https://en.wikipedia.org/wiki/1840_United_States_census',
  'The census of 1 June 1840 counted 17,069,453 people, 2,487,355 of them slaves (14.6 %); in 1810 the share was about 16.5 %. Source for S429 D6 (the United States 1803-1848, Social welfare B to D, S427 D6 a).'),
 ('texas_slavery_census', 'Texapedia "History of slavery in Texas"; Texas State Library "Slavery"; UNT Texas History Portal (about 5,000 slaves at independence, 38,753 at the census of 1847) (read through search extracts, S429)',
  'https://texapedia.info/history-slavery/',
  'The share of slaves rose from about 12 % of the people in 1835 to about 27 % in 1847, the year of the first state census (38,753 of about 142,000). Source for S429 D6 (the Republic of Texas 1836-1846, Social welfare C to D).'),
 ('brazil_census_1819', 'Velloso de Oliveira\'s count of 1819 as tabulated in Revista USP and Klein, HAHR (1,107,389 slaves of 3,596,132, Indians not counted) (read through search extracts, S429)',
  'https://periodicos.usp.br/revusp/article/download/196259/181003/548433',
  'Brazil in 1819: 2,488,743 free and 1,107,389 enslaved, 3,596,132 in all (about 31 % enslaved); in 1822 about 1.5 of 3.5 million (Wilson Center). Source for S429 D6 (the Empire of Brazil 1822-1850, Social welfare D kept).'),
 ('wolff_bukhara_slaves', 'enwiki "Khivan slave trade" and "Slavery in Asia" (Wolff\'s report of 1843-1845: Bukhara 1.2 million with 200,000 Persian slaves; Khoroshkhin: 29,291 Iranian slaves in Khiva at the conquest of 1873) (read through search extracts, S429)',
  'https://en.wikipedia.org/wiki/Khivan_slave_trade',
  'Bukhara about a sixth enslaved (Wolff); Khiva 29,300 Persian slaves and 6,515 freedmen in 1873 (Khoroshkhin, after Eden). Source for S429 D6 (Bukhara D kept, Khiva D to C).'),
 ('zanzibar_slavery', 'enwiki "Slavery in Zanzibar" and Ingrams (Smee 1811: 200,000 people with two-thirds slaves; Burton 1858: 400,000 with two-thirds) (read through search extracts, S429)',
  'https://en.wikipedia.org/wiki/Slavery_in_Zanzibar',
  'Two-thirds of the people of Zanzibar and Pemba were slaves in the 1850s, and Smee gave the same ratio for 1811. Source for S429 D6 (the Omani Empire 1806-1856, Social welfare D kept).'),
 ('fahmy_mehmed_ali', 'Fahmy, Khaled, Mehmed Ali: From Ottoman Governor to Ruler of Egypt (Oxford 2009), ch. 5; Fahmy, All the Pasha\'s Men (1997); Fahmy, "The era of Muhammad Ali Pasha" in The Cambridge History of Egypt vol. 2 (read through search extracts, S429)',
  'https://psi427.cankaya.edu.tr/uploads/files/Fahmy%2C%20Mehmed%20Ali%2C%20Ch.5.pdf',
  'Peasants laboured the year round on the new cotton, were dragged into corvée gangs for the canals, and those who fled their villages to escape cultivation, taxes or the corvée were caught and sent back. Source for S429 D6 (Egypt 1820-1841, Social welfare C to D).'),
 ('campbell_fanompoana', 'Campbell, Gwyn, "Slavery and fanompoana: the structure of forced labour in Imerina (Madagascar), 1790-1861", Journal of African History 29 (1988); "The state and pre-colonial demographic history: the case of nineteenth-century Madagascar", JAH 32 (1991) (read through search extracts, S429)',
  'https://www.doi.org/10.1017/S0021853700030589',
  'From the mid-1820s fanompoana forced labour was the organising principle of the Merina economy; its demands, with war and disease, made the state a negative demographic force (little or no population growth 1820-1895). Source for S429 D6 (Imerina 1828-1861, Social welfare D kept).'),
 ('greece_census_1828', 'enwiki "Demographic history of modern Greece" (1821 estimate 938,765 for the Peloponnese, Central Greece and some islands; first census 1828: 753,400) and "Massacres in the Greek War of Independence" (read through search extracts, S429)',
  'https://en.wikipedia.org/wiki/Demographic_history_of_modern_Greece',
  'The lands of the new state lost about a fifth of their people between 1821 and 1828 (death, enslavement and flight). Source for S429 D8 (the Hellenic State 1822-1828, Social welfare D kept).'),
 ('hawaii_epidemics_1830s', 'Schmitt, The Missionary Censuses of Hawaii (1973) and Historical Statistics of Hawaii (1977) via the State of Hawaii Data Book (130,313 in 1831-1832, 108,579 in 1835-1836); Punahou Bulletin "Troubled times" (about 22,000 dead of whooping cough and measles 1832-1836) (read through search extracts, S429)',
  'https://files.hawaii.gov/dbedt/economic/databook/2016-individual/01/010116.pdf',
  'The missionary censuses fell from 130,313 to 108,579 in four years; about 22,000 died of whooping cough and measles. Source for S429 D8 (the Hawaiian Kingdom 1819-1840, Social welfare B to D).'),
 ('russia_serfs_share', 'enwiki "Emancipation reform of 1861" (private serfs about 38 % of the people; over 23 million freed); Moon, The Abolition of Serfdom in Russia (about 35 %) (read through search extracts, S429)',
  'https://en.wikipedia.org/wiki/Emancipation_reform_of_1861',
  'Privately owned serfs were an estimated 38 % of the people of the empire before 1861, bound to the estates and to their lords. Source for S429 D6 (the Russian Empire 1801-1855, Social welfare D kept, S428 D13).'),
]
RUNGS = set()
ANCHORS = {'P00859-04'}               # anchor 23 (the United Kingdom 1815-1867) and its E09 rung: left to the close (S427 D2 a)
RUNGTXT = ('first set, all six dimensions read against the E09 rungs (the United Kingdom 1815-1867, France 1879-1899, the German Empire 1871-1890, '
           'the United States 1877-1898, Russia 1855-1905, the Ottoman Tanzimat, Qing 1861-1895, Sokoto, Wadai, the Zulu) and the late E08 rungs.')
RUNGTXT_ZH = '第一组，六项维度均对照E09阶梯及E08晚期阶梯判读。'
LONGSET = set()
LONGNOTE = {}
GOVNOTE = {}
NAMEONLY = set()
GOVS = set()
OVR = lambda e, z: ('D', e, z, 'D1', 'occd')
PAT = lambda e, z: ('D', e, z, 'D1', 'patd')
PEER = lambda e, z: ('B', e, z, 'D1', 'peer')
MILC = lambda e, z, k='pat5': ('C', e, z, 'D1', k)
ARMS = lambda e, z: ('C', e, z, 'D4', 'g31a')
SHR = lambda e, z: ('D', e, z, 'D7', 'shr')
NOSHR = lambda e, z: ('C', e, z, 'D7', 'noshr')
CAT = lambda e, z, k='famno': ('C', e, z, 'D8', k)
VDL = lambda e, z: ('D', e, z, 'D11', 'vdemL')
ONE = lambda g, e, z: (g, e, z, 'D2', 'oneres')
NOB = lambda e, z: ('C', e, z, 'D2', 'nobrk')
ABOL = lambda e, z: ('C', e, z, 'D6', 'abol')
SRC7 = ('enwiki_history_of_slavery_africa',)
SRCL = ('lovejoy_sokoto_slavery', 'enwiki_history_of_slavery_africa')
VD = ('vdem_v16',)


# ================================================================ FIRST SET (100 phases; anchor 23 left to the close)
FIRST = {}
# ---- Central Africa
P('P00301-13', '0 0 0 0 +', "Integration: al-Kanemi won back Bornu's provinces from the Fulani and held them; puppet mais beside the shehu otherwise ordinary.",
  '整合：卡内米自富拉尼人手中收复博尔努诸省并守之；傀儡麦与谢胡并立，余项一般。', {
  'soc': SHR('Perhaps 40 % of Bornu was enslaved (enwiki "History of slavery", after Lovejoy), with drought recurrent (G9.1).', '博尔努或四成人口为奴（英文维基，据洛夫乔伊），旱灾频仍（G9.1）。')}, SRC7)
P('P00825-02', '0 + + 0 0', 'Administration: titled officials and tribute collectors over the villages; Law: courts and juries under the nyim (Vansina).',
  '行政：有封号之官员与征贡者治诸村；法令：国王之下有法庭与陪审（万西纳）。', {
  'tech': ('C', 'Raffia cloth and carving are crafts credited under Culture (G3.1); iron and hoe farming in ordinary use.', '酒椰布与雕刻属工艺，计入文化（G3.1）；铁器与锄耕循常使用。', 'D4', 'g31'),
  'soc': ('C', 'Titles held by half the Bushoong men are offices, not a livelihood fact (G9.3); no famine or toll recorded.', '布雄男子半数有封号，属职位而非生计事实（G9.3）；未见饥荒或死亡记载。', 'D6', 'liv')})
P('P02335-01', '0 0 0 0 0', 'Tests ordinary: King Akwa over the Duala traders of Akwa town; the rivalry with Bell is Military, not civil war.',
  '五项皆属一般：阿夸王统阿夸镇之杜阿拉商人；与贝尔之争属军事，非内战。', {
  'soc': SHR('At least half the Duala were enslaved in the nineteenth century (enwiki, after Lovejoy and Eckert) (G9.1).', '十九世纪杜阿拉人至少半数为奴（英文维基，据洛夫乔伊与埃克特）（G9.1）。')}, SRC7)
# ---- East Africa
P('P00594-07', '0 0 0 0 0', 'Tests ordinary: the mwami ruled through army, land and cattle chiefs; the great lineages contested influence at court.',
  '五项皆属一般：国王经军事、土地与牛群诸首领而治；诸大宗族于宫廷争势。', {
  'soc': ('C', 'Ubuhake clientship tied cultivators to cattle patrons; it is not bondage, and no share or toll is recorded (G9.1, G9.3).', '牛契依附使耕者附于牧牛之主；非人身依附，亦无比例或死亡记载（G9.1、G9.3）。', 'D7', 'noshr')})
P('P00627-09', '0 + 0 0 +', 'Administration: appointed bakungu and batongole chiefs under the kabaka; Integration: Buddu and the Sese islands held by them.',
  '行政：国王之下委任之诸酋；整合：布杜与塞塞诸岛由其治理。', {
  'econ': ('C', 'Banana farming and barkcloth; the coastal ivory traders reached the court only in 1844 (G4.1): an ordinary economy.', '香蕉种植与树皮布；沿海象牙商至1844年方抵王廷（G4.1）：一般经济。', 'D2', 'most'),
  'tech': ('C', 'War canoes are Military (G3.1); roads, bananas and barkcloth in ordinary use.', '战舟属军事（G3.1）；道路、香蕉与树皮布循常使用。', 'D4', 'g31a'),
  'soc': NOSHR('Slave raids on Busoga and royal executions are named; no share in bondage or toll of a tenth recorded (G9).', '写明劫掠布索加之奴与王室处决；未见依附比例或十分之一之死亡（G9）。')}, SRC7)
P('P00680-06', '0 + 0 0 +', 'Administration: the council of seven and appointed district governors; Integration: the provinces held behind ditch-and-gate frontiers.',
  '行政：七人议会与委任之地方长官；整合：诸省以壕沟与关门之边界守之。', {
  'soc': NOSHR('Slave raiding and a slave-exporting trade are named; no share in bondage recorded for Kaffa (G9.3).', '写明劫奴与奴隶出口；未见卡法之依附比例（G9.3）。')}, SRC7)
P('P00792-09', '0 + - 0 0', 'Administration: fanompoana service and a standing army of 20,000-30,000; Law weak: the tangena ordeal and the persecutions; the others ordinary.',
  '行政：劳役制与二三万常备军；法令为弱：毒豆神判与迫害；余项一般。', {
  'cult': ('C', 'The Malagasy Bible was printed (1835) before the expulsions; persecution is policy, not a Culture grade (G10).', '马达加斯加文《圣经》于驱逐前印成（1835年）；迫害属政策，不定文化等级（G10）。', 'D3', 'twoD'),
  'tech': ('B', "Laborde's Mantasoa works (from 1837), a blast furnace, foundry and workshops: early mastery of techniques made elsewhere (§4.4 B).", '拉博尔德之曼塔索阿工场（1837年起）：高炉、铸造与作坊，率先掌握他处之技术（§4.4 B）。', 'D4', 'fact'),
  'soc': ('D', 'Fanompoana forced labour bound the free subjects and, with war and disease, cut the population (Campbell) (G9.1).', '劳役制束缚自由民，加以战争与疾病，使人口减少（坎贝尔）（G9.1）。', 'D6', 'imeD')}, ('campbell_fanompoana',))
P('P00853-05', '0 0 0 0 +', 'Integration: the Shabelle clans allied under the Gobroon sultan; the other tests ordinary: one strong test (G8.3).',
  '整合：谢贝利诸氏族结盟于戈布龙苏丹之下；余项一般：仅一项为强（G8.3）。', {
  'soc': NOSHR('Slaves worked the Shabelle river farms; no share recorded for these years (G9.3).', '奴隶耕作谢贝利河之田；此期无比例记载（G9.3）。')}, SRC7)
P('P00880-04', '0 + 0 0 +', 'Administration: royal lands, market officials and district governors; Integration: Badi-Folla absorbed and Islam made the state faith.',
  '行政：王田、市场官与地方长官；整合：并巴迪－福拉，以伊斯兰教为国教。', {
  'soc': NOSHR('Slave raiding and a slave-exporting trade are named; no share in bondage recorded for Jimma (G9.3).', '写明劫奴与奴隶出口；未见吉马之依附比例（G9.3）。')}, SRC7)
P('P00885-04', '0 0 0 - -', 'Succession weak: the dispute after Guled; Integration weak: the Habr Yunis broke away; order kept among the clans: C (G8.3).',
  '更替为弱：古莱德死后之争；整合为弱：哈布尔尤尼斯分立；诸氏族间秩序尚存：C（G8.3）。', {
  'cult': ('C', 'Gabay poetry and Islamic learning are shared by all Somali clans, not made by this sultanate alone (G3).', '诗歌与伊斯兰学问为索马里诸氏族共有，非本苏丹国独创（G3）。', 'D3', 'g3')})
P('P00968-04', '0 0 0 0 0', "Tests ordinary: Soshangane's regiments held the conquered Tsonga and Ndau chiefs by tribute; no civil war recorded.",
  '五项皆属一般：索尚甘之兵团以贡赋控所征之聪加与恩达乌诸酋；未见内战。', {
  'mil': PEER("Beat Shaka's army (1828) and sacked three Portuguese posts: hegemony among its neighbours, not the leaders of 1830.", '败沙卡之军（1828年），劫葡萄牙三据点：称雄邻近，未及1830年之领先者。'),
  'soc': NOSHR('Raids took captives and slaves among the Tsonga; no share in bondage or toll of a tenth recorded (G9.3).', '劫掠掳聪加人为奴；未见依附比例或十分之一之死亡（G9.3）。')}, SRC7)
P('P02344-03', '+ + 0 0 +', 'Order: internal peace under Sahle Selassie; Administration: provincial governors and tribute in kind; Integration: the Tulama and Gurage absorbed.',
  '秩序：萨赫勒·塞拉西治下境内安宁；行政：地方长官与实物贡赋；整合：并图拉马与古拉格。', {
  'cult': ('C', 'Church learning in the common Ethiopian forms; foreign missions received are not its own work (G3).', '教会学问循埃塞俄比亚通行之式；所接待之外国传教团非其自作（G3）。', 'D3', 'g3'),
  'soc': CAT('Famine and cholera (1829-1835) and slave raids are named; no share of the people or toll of a tenth recorded (G9.2).', '写明饥荒与霍乱（1829—1835年）及劫奴；未见人口比例或十分之一之死亡（G9.2）。')})
P('P02345-03', '0 0 0 0 -', "Integration weak: Wube held Tigray by force against its lords; the other tests ordinary; the embassies are not a test (G8).",
  '整合为弱：乌贝以武力控提格雷诸领主；余项一般；遣使非检验（G8）。', {
  'cult': ('C', 'Bringing Abuna Salama III and receiving the Lazarists are church politics, not works made in Semien (G3).', '迎立阿布纳萨拉马三世与接待遣使会属教会政治，非塞米恩之创作（G3）。', 'D3', 'g3'),
  'soc': CAT('Raids in Tigray and Eritrea are named; no toll of a tenth recorded in its own lands (G9.2).', '写明于提格雷与厄立特里亚之劫掠；境内未见十分之一之死亡（G9.2）。', 'notoll')})
P('P02346-01', '+ + 0 0 0', "Order: peace under Abba Bagibo; Administration: market officials and district governors at Saqqa; the other tests ordinary.",
  '秩序：阿巴·巴吉博治下安宁；行政：萨卡之市场官与地方长官；余项一般。', {
  'soc': CAT('Plague in the late 1840s and slavery are named; no toll of a tenth or share in bondage recorded (G9.2, G9.3).', '写明1840年代后期之疫与奴隶制；未见十分之一之死亡或依附比例（G9.2、G9.3）。')})
P('P02356-03', '', '', '', {
  'tech': ('C', 'Fort Jesus was built by the Portuguese (G3) and its guns are Military (G3.1): the ordinary toolkit of its age.', '耶稣堡为葡萄牙人所建（G3），火炮属军事（G3.1）：当世通行技术。', 'D4', 'g3'),
  'soc': NOSHR('Slave trading and slave labour are named; the coast\'s high shares date from the later plantations (G9.3).', '写明奴隶贸易与奴工；海岸之高比例属后期种植园（G9.3）。')}, ('kenya_coast_slavery',))
P('P02357-01', '0 0 0 + 0', 'Succession: sultans chosen in turn from the noble houses by rule; the other tests ordinary: one strong test (G8.3).',
  '更替：苏丹依制轮选于诸贵族家；余项一般：仅一项为强（G8.3）。', {
  'soc': NOSHR('Slave trading and slave labour are named; no share in bondage recorded for Angoche (G9.3).', '写明奴隶贸易与奴工；未见安戈谢之依附比例（G9.3）。')}, SRC7)
P('P02361-02', '0 + 0 0 +', "Administration: Kimweri's sons and officials collected tribute (Feierman); Integration: Usambara to the coast at Pangani held under him.",
  '行政：基姆韦里诸子与官员征贡（费尔曼）；整合：乌桑巴拉至潘加尼海岸归其治下。', {
  'econ': ('C', 'Tribute from the coastal towns is Military (G3.1); hoe farming and passing caravans: an ordinary economy.', '沿海城镇之贡赋属军事（G3.1）；锄耕与过境商队：一般经济。', 'D2', 'g31')})
P('P02363-01', '0 0 0 0 0', "Tests ordinary: Zwangendaba's age regiments absorbed captives; the kingdom split only after his death (1848), at the end.",
  '五项皆属一般：兹万根达巴之年龄团吸纳俘虏；王国至其死（1848年）方分裂，在末。', {
  'mil': PEER('Ngoni regiments raided from the Zambezi to Ufipa: hegemony among its neighbours, far below the leaders of 1840.', '恩戈尼兵团自赞比西河劫掠至乌菲帕：称雄邻近，远不及1840年之领先者。'),
  'soc': NOSHR('Raids took captives and slaves; no share in bondage or toll of a tenth recorded for the Ngoni (G9.3).', '劫掠掳人为奴；未见恩戈尼之依附比例或十分之一之死亡（G9.3）。')}, SRC7)
# ---- North Africa
P('P00858-02', '0 + 0 + 0', "Administration: Ahmad Bey's ministries and new army (1837-1855); Succession: beys by seniority in the Husaynid house; the others ordinary.",
  '行政：艾哈迈德贝伊之部与新军（1837—1855年）；更替：侯赛因家依长幼继贝伊位；余项一般。', {
  'tech': ('C', 'The Bardo military school and the arms and cloth works are Military or received techniques (G3.1); the mint is Economy.', '巴尔多军校与军械、布厂属军事或引入之技术（G3.1）；铸币属经济。', 'D4', 'g31a'),
  'soc': ABOL('Slavery abolished (1846) and Jews\' disabilities lifted (1857) are reforms near the end, not livelihoods of most years (G9.3).', '废奴（1846年）与解除犹太人之限制（1857年）为近末之改革，非多数年份之生计（G9.3）。')})
P('P00924-05', '', '', '', {
  'econ': ('B', 'Long-staple cotton (1821) and state monopolies: one export; income per head at the 57th percentile (V-Dem), not the top tenth.', '长绒棉（1821年）与国家专卖：单一出口；人均收入居第57百分位（V-Dem），非前十分之一。', 'D2', 'topE'),
  'mil': PEER('Took the Sudan, Syria and Konya (1832), until Britain and Austria forced it back (1840): first from the Nile to Syria.', '取苏丹、叙利亚与科尼亚（1832年），后为英奥所迫而退（1840年）：尼罗河至叙利亚之首。'),
  'tech': ('B', 'Mills, arsenals and the Alexandria dockyard on European models: early mastery of techniques made elsewhere, not the frontier (§4.4 B).', '依欧式建纺织厂、兵工厂与亚历山大船坞：率先掌握他处之技术，非前沿（§4.4 B）。', 'D4', 'row'),
  'soc': ('D', 'Peasants who fled cotton work, taxes or the corvée were caught and sent back to their villages (Fahmy) (G9.1).', '逃避棉作、赋税或徭役之农民被捕送回原村（法赫米）（G9.1）。', 'D6', 'egyD')}, ('fahmy_mehmed_ali', 'vdem_v16'))
P('P00978-01', '0 + 0 0 +', 'Administration: khalifaliks, a regular army and taxes in kind; Integration: the tribes of western and central Algeria bound by allegiance.',
  '行政：诸哈里发辖区、常备军与实物税；整合：阿尔及利亚西部与中部诸部以效忠相系。', {
  'mil': PEER('Won the Macta (1835) and two treaties (1834, 1837), but lost Mascara and Tlemcen (1835-1836): first among its neighbours.', '胜于马克塔（1835年）并订两约，然失马斯卡拉与特莱姆森（1835—1836年）：称雄邻近。'),
  'tech': ARMS('The arms works and foundries at Miliana and Tagdemt are Military (G3.1): the ordinary toolkit of its age.', '米利亚纳与塔格德姆特之军械与铸造属军事（G3.1）：当世通行技术。'),
  'soc': ('C', 'War requisitions on the tribes are named; no famine or toll of a tenth recorded (G9.2).', '写明对诸部之战时征发；未见饥荒或十分之一之死亡（G9.2）。', 'D9', 'fact')})
# ---- Southern Africa
P('P00987-01', '0 - 0 0 -', 'Administration weak: a Volksraad without an executive or regular revenue; Integration weak: most Africans outside its control: C (G8.3).',
  '行政为弱：人民议会无行政首长亦无常税；整合为弱：多数非洲人不在其控制之内：C（G8.3）。', {
  'soc': ('C', 'Labour and pass laws and the apprenticing of African children are named; no share bound or toll recorded (G9.1).', '写明劳役、通行法与非洲儿童之学徒制；无受缚比例或死亡记载（G9.1）。', 'D13', 'natC')})
P('P00987-02', '- - 0 0 -', "Order weak: British troops relieved Port Natal against the Boers; Administration weak; Integration weak: the Raad's writ ended at its camps.",
  '秩序为弱：英军解纳塔尔港之围；行政为弱；整合为弱：议会政令不出其营地。', {
  'mil': OVR('Besieged Port Natal but submitted to the British relief force (1842) (§4.2 D: power named).', '围纳塔尔港，然降于英国援军（1842年）（§4.2 D：写明其国）。'),
  'soc': ('C', 'Labour and pass laws are named; no share bound or toll of a tenth recorded in these months (G9.1).', '写明劳役与通行法；此数月未见受缚比例或十分之一之死亡（G9.1）。', 'D13', 'natC')})
P('P02339-01', '0 + 0 0 +', 'Administration: senior chiefs and royal tribute officials at the capital; Integration: tribute from Katanga under the mwata kazembe.',
  '行政：王都之高级酋长与王家征贡官；整合：加丹加之贡归于卡曾贝王。', {
  'soc': NOSHR('Slaves were taken and sold to Tete and Angola; no share in bondage recorded for Kazembe (G9.3).', '掳奴售往太特与安哥拉；未见卡曾贝之依附比例（G9.3）。')}, SRC7)
P('P02376-02', '0 + 0 0 +', 'Administration: 82 chiefdoms and 2,056 villages listed under the king (1799); Integration: the chiefdoms held by royal tribute.',
  '行政：国王之下列82酋邦、2,056村（1799年）；整合：诸酋邦以王贡相系。', {
  'soc': NOSHR('Slave raiding and sale to the Atlantic trade are named; no share in bondage recorded for the Ovimbundu (G9.3).', '写明劫奴并售入大西洋贸易；未见奥文本杜之依附比例（G9.3）。')}, SRC7)
P('P02378-01', '+ 0 0 0 +', 'Order: no revolt under Sebetwane; Integration: Luyana chiefs kept their offices and were married into the Kololo.',
  '秩序：塞贝特瓦内治下无叛乱；整合：卢亚纳诸酋保其职并与科洛洛通婚。', {
  'soc': NOSHR('Slave raiding and sale to the caravan trade are named; no share in bondage recorded (G9.3).', '写明劫奴并售予商队；未见依附比例（G9.3）。')}, SRC7)
P('P02386-01', '0 0 0 0 +', 'Integration: refugee chiefdoms incorporated under Moshoeshoe at Thaba Bosiu; the other tests ordinary: one strong test (G8.3).',
  '整合：难民诸酋邦并于塔巴博修之莫舒舒；余项一般：仅一项为强（G8.3）。')

# ---- West Africa
P('P00815-08', '+ + 0 0 0', 'Order: no revolt after Ghezo took power (1818); Administration: paired ministers, the viceroy at Whydah and royal counts of people.',
  '秩序：盖佐掌权（1818年）后无叛乱；行政：成对之大臣、维达总督与王家人口清点。', {
  'mil': PEER('Threw off Oyo (1823) and raided the Yoruba, but failed before Abeokuta (1851): hegemony among its neighbours.', '摆脱奥约（1823年）并劫掠约鲁巴，然败于阿贝奥库塔（1851年）：称雄邻近。'),
  'soc': NOSHR('Captives taken from the Yoruba worked royal palm estates or were sold; no share in bondage recorded for Dahomey (G9.3).', '自约鲁巴掳得之俘虏耕王家棕榈园或被售；未见达荷美之依附比例（G9.3）。')}, SRC7)
P('P00829-03', '0 0 0 0 0', 'Tests ordinary: the Massassi kings at Nioro kept peace with Ségou; no civil war recorded.',
  '五项皆属一般：尼奥罗之马萨西诸王与塞古相安；未见内战。', {
  'soc': SHR('About a third were enslaved in the Bambara and Islamic states of the Western Sudan (enwiki, after Lovejoy) (G9.1).', '西苏丹班巴拉与伊斯兰诸国约三分之一人口为奴（英文维基，据洛夫乔伊）（G9.1）。')}, SRC7)
P('P00857-07', '+ + 0 + 0', 'Order: long internal peace; Administration: the Kumasi offices (Wilks); Succession: Kwaku Dua I by the rule of the Golden Stool.',
  '秩序：长期境内安宁；行政：库马西之官署（威尔克斯）；更替：夸库·杜阿一世依金凳之制继位。', {
  'soc': SHR('About a third of the Ashanti were enslaved (enwiki, after Lovejoy); raids and sales continued (G9.1).', '阿散蒂人约三分之一为奴（英文维基，据洛夫乔伊）；劫掠与贩卖不止（G9.1）。')}, SRC7)
P('P00922-04', '0 + + 0 0', "Administration: emirs and wazirs appointed by the caliph; Law: sharia courts in every emirate; revolts in Gobir and Zamfara keep Order ordinary.",
  '行政：哈里发委任埃米尔与维齐尔；法令：各埃米尔国设教法庭；戈比尔与赞法拉之叛使秩序仅属一般。', {
  'mil': PEER('Frontier ribats and the victory at Gawakuke (1836): first of Hausaland, short of the leaders of 1830.', '边疆堡垒与高瓦库凯之胜（1836年）：豪萨之首，不及1830年之领先者。'),
  'cult': ('B', "Bello's histories and the jihad scholars' writings: a regional centre of Islamic learning in the central Sudan (§4.3 B).", '贝洛之史著与圣战学者之著述：中苏丹伊斯兰学问之区域中心（§4.3 B）。', 'D3', 'peer'),
  'soc': ('D', "Slaves were a quarter to a half of the caliphate's people (Lovejoy), the bulk of farm labour in some districts (G9.1).", '奴隶占哈里发国人口四分之一至一半（洛夫乔伊），部分地区为农耕主力（G9.1）。', 'D6', 'sokD')}, SRCL)
P('P00958-04', '+ + + 0 0', 'Order: herders and farmers kept to set seasons in the delta; Administration: the Grand Council and provinces; Law: the Dina code.',
  '秩序：三角洲牧农依时令而行；行政：大议会与诸省；法令：《迪纳》法典。', {
  'cult': ('B', 'Six hundred Quranic schools and the Dina: a regional centre of Islamic learning (§4.3 B).', '六百所古兰经学校与《迪纳》：伊斯兰学问之区域中心（§4.3 B）。', 'D3', 'peer'),
  'soc': SHR('About a third were enslaved in the Islamic states of the Western Sudan (enwiki, after Lovejoy); relief for widows is named (G9.1).', '西苏丹伊斯兰诸国约三分之一人口为奴（英文维基，据洛夫乔伊）；写明对寡妇之济助（G9.1）。')}, SRC7)
P('P02281-01', '0 0 0 + 0', 'Succession: war chiefs rose by merit through ranked titles; the other tests ordinary: one strong test (G8.3).',
  '更替：武将依功晋升序列之衔；余项一般：仅一项为强（G8.3）。', {
  'mil': PEER('Halted the Ilorin jihad at Osogbo (c. 1840): hegemony among the Yoruba towns, far below the leaders.', '于奥绍博阻伊洛林圣战（约1840年）：称雄约鲁巴诸城，远不及领先者。'),
  'tech': ARMS('Blacksmiths making guns and swords serve Military (G3.1): the ordinary toolkit of its age.', '铁匠造枪剑属军事（G3.1）：当世通行技术。'),
  'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); war camps took captives (G9.1).', '约鲁巴人约三分之一为奴（英文维基，据洛夫乔伊）；军营掳俘（G9.1）。')}, SRC7)
P('P02282-01', '0 0 0 0 +', 'Integration: refugee Egba townships united in one city under Sodeke; the other tests ordinary: one strong test (G8.3).',
  '整合：埃格巴难民诸镇于索德克之下合为一城；余项一般：仅一项为强（G8.3）。', {
  'mil': PEER('Held Abeokuta against Dahomey (1851) and raided its neighbours: hegemony among them at most, far below the leaders.', '守阿贝奥库塔以拒达荷美（1851年）并劫掠邻邦：至多称雄邻近，远不及领先者。'),
  'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); wars filled the slave farms (G9.1).', '约鲁巴人约三分之一为奴（英文维基，据洛夫乔伊）；战争充实奴田（G9.1）。')}, SRC7)
P('P02286-02', '0 0 0 0 -', 'Integration weak: the city divided with Modakeke; the other tests ordinary: C (G8.3).',
  '整合为弱：城与莫达凯凯分立；余项一般：C（G8.3）。', {
  'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); wars and refugees from Oyo (G9.1).', '约鲁巴人约三分之一为奴（英文维基，据洛夫乔伊）；战乱与奥约难民（G9.1）。')}, SRC7)
P('P02291-03', '', '', '', {
  'mil': PAT('Paid tribute to Benin, whose army took the town (1818) (§4.2 D: power named).', '向贝宁纳贡，其军取此城（1818年）（§4.2 D：写明其国）。'),
  'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); wars and refugees in Ekiti (G9.1).', '约鲁巴人约三分之一为奴（英文维基，据洛夫乔伊）；埃基蒂之战乱与难民（G9.1）。')}, SRC7)
P('P02298-03', '', '', '', {
  'soc': SHR('At least half the peoples of the lower Niger were enslaved (enwiki, after Lovejoy); canoe houses absorbed them (G9.1).', '尼日尔河下游诸族至少半数为奴（英文维基，据洛夫乔伊）；独木舟家族吸纳之（G9.1）。')}, SRC7)
P('P02303-03', '0 0 0 - 0', 'Succession weak: the disputed succession after Eyamba V; the other tests ordinary: C (G8.3).',
  '更替为弱：埃扬巴五世后继位之争；余项一般：C（G8.3）。', {
  'soc': NOSHR('Slave trading and house slavery are named; Old Calabar lies outside the lower Niger and no share is recorded (Latham) (G9.3).', '写明奴隶贸易与家奴；旧卡拉巴尔在尼日尔河下游之外，无比例记载（莱瑟姆）（G9.3）。')}, SRC7)
P('P02310-03', '- 0 0 - -', 'Order weak: wars among the Khasso chiefdoms; Succession weak: rival lines; Integration weak: the kingdom split into five.',
  '秩序为弱：卡索诸酋邦相攻；更替为弱：诸支相争；整合为弱：王国分为五。')
P('P02321-02', '', '', '', {
  'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); the Egba wars made refugees (G9.1).', '约鲁巴人约三分之一为奴（英文维基，据洛夫乔伊）；埃格巴战争致难民（G9.1）。')}, SRC7)
# ---- Central America
P('P00963-02', '- - 0 0 -', "Order weak: Carrera's war against the federation; Administration weak: no federal revenue; Integration weak: three states seceded (1838).",
  '秩序为弱：卡雷拉与联邦之战；行政为弱：无联邦岁入；整合为弱：三州分离（1838年）。', {
  'mil': ('C', "Defeat by Carrera's rising is civil war, read under Governance (G3.1); no outside invader.", '败于卡雷拉之起事属内战，于治理中判读（G3.1）；无外敌。', 'D1', 'civ'),
  'soc': VDL('Life expectancy of its member states in the bottom fifth (Guatemala 9th, Nicaragua 2nd pct, V-Dem); civil war (G9).', '成员州预期寿命居末五分之一（危地马拉第9、尼加拉瓜第2百分位，V-Dem）；内战（G9）。')}, VD)
P('P00963-04', '- - 0 - -', "Order weak: the civil war of 1826-1829; Succession weak: Arce's break with Guatemala's government; Integration weak: the states in arms.",
  '秩序为弱：1826—1829年内战；更替为弱：阿尔塞与危地马拉州政府决裂；整合为弱：诸州兴兵。', {
  'soc': VDL('Life expectancy of its member states in the bottom fifth (Guatemala 9th, El Salvador 16th pct, V-Dem) (G9).', '成员州预期寿命居末五分之一（危地马拉第9、萨尔瓦多第16百分位，V-Dem）（G9）。')}, VD)
P('P00963-05', '- 0 + 0 -', "Order weak: risings to Carrera's (1837); Law: the Liberal codes and juries; Integration weak: the states ignored the federal power.",
  '秩序为弱：叛乱至卡雷拉起事（1837年）；法令：自由派法典与陪审；整合为弱：诸州不奉联邦。', {
  'econ': NOB('The indigo slump and debts are named without a recorded breakdown: C (§4.1 D).', '写明靛蓝萧条与债务，未见崩坏之记载：C（§4.1 D）。'),
  'cult': ('C', 'Liberal schools and press are policy and schooling, not cultural works of their own: letters in the common forms.', '自由派学校与报刊属政策与教育，非自身之文化作品：文字循通行之式。', 'D3', 'row'),
  'soc': VDL('Life expectancy of its member states in the bottom fifth (V-Dem); civil marriage and juries are law, not livelihoods (G9).', '成员州预期寿命居末五分之一（V-Dem）；民事婚姻与陪审属法律，非生计（G9）。')}, VD)
P('P00999-15', '- 0 0 - 0', 'Order weak: the Parián riot and the civil war of 1832; Succession weak: the election of 1828 overturned by arms.',
  '秩序为弱：帕里安暴乱与1832年内战；更替为弱：1828年选举为兵变所推翻。', {
  'mil': ('C', "Beat Barradas's Spanish landing at Tampico (1829): one campaign, holding its own (§4.2 C).", '败巴拉达斯于坦皮科之西班牙登陆（1829年）：一役而已，守土（§4.2 C）。', 'D1', 'row'),
  'soc': VDL('Life expectancy in the world\'s bottom fifth (9th pct, V-Dem); the abolition of slavery (1829) was a reform (G9).', '预期寿命居世界末五分之一（第9百分位，V-Dem）；废奴（1829年）为改革（G9）。')}, VD)
P('P01002-05', '- 0 0 - 0', "Order weak: Morazán's invasion and execution (1842) and the coups of 1846-1847; Succession weak: presidents removed by force.",
  '秩序为弱：莫拉桑之入侵与被处决（1842年）及1846—1847年政变；更替为弱：总统屡以武力去职。')
# ---- North America
P('P00895-09', '', '', '', {
  'econ': ('A', 'Cotton exports, canals and the market revolution: income per head at the 96th percentile (V-Dem), with Britain and the Netherlands.', '棉花出口、运河与市场革命：人均收入居第96百分位（V-Dem），与英国、荷兰并列。', 'D2', 'cmpE'),
  'tech': ('A', "Steamboats, Morse's telegraph (1844) and interchangeable parts: at the frontier with Britain (§4.4 A).", '汽船、莫尔斯电报（1844年）与可互换零件：与英国同处前沿（§4.4 A）。', 'D4', 'cmp'),
  'soc': ('D', 'About a sixth of the people were enslaved (2,487,355 of 17,069,453 in 1840); Indian removal (G9.1).', '约六分之一人口为奴（1840年：一千七百万人中约二百五十万）；印第安人迁移（G9.1）。', 'D6', 'usD')}, ('us_census_1840', 'vdem_v16'))
# ---- South America
P('P00940-07', '+ + 0 0 0', 'Order: no revolt after the plot of 1820 was crushed; Administration: state estancias and revenue under Francia; the others ordinary.',
  '秩序：1820年密谋被粉碎后无叛乱；行政：弗朗西亚治下之国营牧场与岁入；余项一般。', {
  'cult': ('C', 'The isolation and the closed seminary are policy, not a Culture grade (G10); letters in the common forms.', '闭关与关闭神学院属政策，不定文化等级（G10）；文字循通行之式。', 'D3', 'twoD'),
  'soc': ('C', 'Expropriation of the elite and the Church is not a livelihood fact; no famine or toll of a tenth recorded (G9).', '剥夺精英与教会非生计事实；未见饥荒或十分之一之死亡（G9）。', 'D9', 'rep')})
P('P00940-08', '0 0 0 0 0', 'Tests ordinary: juntas and the consulate of López and Alonso followed Francia without civil war.',
  '五项皆属一般：洪达与洛佩斯、阿隆索之执政继弗朗西亚，未有内战。')
P('P00959-07', '- 0 0 - 0', "Order weak: risings and mutinies under Freire; Succession weak: six heads of government in six years.",
  '秩序为弱：弗雷雷治下之起事与兵变；更替为弱：六年六易政府首脑。', {
  'mil': ('C', 'Took Chiloé from the last royalists (1826): one campaign, holding its own (§4.2 C).', '自最后之保王军取奇洛埃（1826年）：一役而已，守土（§4.2 C）。', 'D1', 'row'),
  'soc': ABOL('The abolition of slavery (1823) was a reform; slaves were few: no livelihood fact of most years (G9.3).', '废奴（1823年）为改革；奴隶甚少：无多数年份之生计事实（G9.3）。')})
P('P00962-04', '0 0 0 0 0', "Tests ordinary: Bolívar's dictatorship held the country after Ayacucho; the Lifetime Constitution fell with him (1827), at the end.",
  '五项皆属一般：阿亚库乔后玻利瓦尔之独裁据有全境；终身宪法随其去而废（1827年），在末。', {
  'mil': PEER('Junín and Ayacucho (1824) ended Spanish rule with Colombian troops: decisive in South America, short of the world\'s leaders.', '胡宁与阿亚库乔（1824年）偕哥伦比亚军终结西班牙统治：于南美具决定性，未及世界领先者。'),
  'soc': ('C', 'Slavery kept, the slaves a small share; no famine or toll of a tenth recorded (G9.1, G9.2).', '奴隶制保留，奴隶占比甚小；未见饥荒或十分之一之死亡（G9.1、G9.2）。', 'D9', 'fact')})
P('P00962-05', '- 0 0 - 0', 'Order weak: coups and the civil war of 1834; Succession weak: presidents installed and removed by arms.',
  '秩序为弱：政变与1834年内战；更替为弱：总统以兵力立废。', {
  'soc': ('C', 'Slavery kept, the slaves a small share; no famine or toll of a tenth recorded (G9.1, G9.2).', '奴隶制保留，奴隶占比甚小；未见饥荒或十分之一之死亡（G9.1、G9.2）。', 'D9', 'fact')})
P('P00964-01', '0 0 0 0 -', 'Integration weak: the Cisplatine province lost (1828); the Confederation of the Equator was put down within months; the others ordinary.',
  '整合为弱：失西斯普拉丁省（1828年）；赤道联邦数月即平；余项一般。', {
  'soc': ('D', 'About three in ten were slaves (1,107,389 of 3,596,132 in 1819) (G9.1).', '约十分之三为奴（1819年：3,596,132人中1,107,389人）（G9.1）。', 'D6', 'brD')}, ('brazil_census_1819',))
P('P00964-02', '- 0 0 0 -', 'Order weak: the Cabanagem, Sabinada, Balaiada and Farrapos revolts; Integration weak: Rio Grande do Sul in secession.',
  '秩序为弱：卡巴纳仁、萨比纳达、巴莱亚达与法拉波斯之乱；整合为弱：南里奥格兰德分离。', {
  'soc': ('D', 'Slaves were about three in ten of the people (1819 count; 1.5 of 3.5 million in 1822) (G9.1).', '奴隶约占人口十分之三（1819年计数；1822年三百五十万中一百五十万）（G9.1）。', 'D6', 'brD')}, ('brazil_census_1819',))
P('P00964-05', '', '', '', {
  'soc': ('D', 'Slaves were about three in ten of the people, and the trade ran on to 1850 (G9.1).', '奴隶约占人口十分之三，奴隶贸易延至1850年（G9.1）。', 'D6', 'brD')}, ('brazil_census_1819',))
P('P00977-02', '- 0 - 0 0', 'Order weak: the civil wars of 1839-1841 and the Mazorca; Law weak: confiscation and terror against unitarians; the others ordinary.',
  '秩序为弱：1839—1841年内战与马索卡；法令为弱：对统一派之籍没与恐怖；余项一般。', {
  'cult': ('C', 'Censorship and the exile of writers are policy, not a Culture grade (G10); letters in the common forms.', '审查与作家流亡属政策，不定文化等级（G10）；文字循通行之式。', 'D3', 'twoD')})
P('P00992-07', '- 0 0 - 0', 'Order weak: caudillo civil wars; Succession weak: six heads of state in four years.',
  '秩序为弱：考迪罗内战；更替为弱：四年六易元首。')
P('P02418-01', '0 0 0 0 0', 'Tests ordinary: an assembly and constitution under Bento Gonçalves; the war with the Empire is Military.',
  '五项皆属一般：本托·贡萨尔维斯之下有议会与宪法；与帝国之战属军事。', {
  'soc': ('C', 'Freed slaves fought in its army, but slavery stood in its lands; no share or toll recorded (G9.1).', '获释之奴从军，然境内仍有奴隶制；未见比例或死亡记载（G9.1）。', 'D9', 'fact')})

# ---- Central Asia
P('P00768-04', '0 + 0 0 +', 'Administration: the Qongrat khans centralised revenue and dug new canals; Integration: the delta and the Turkmen tribes brought under the khan.',
  '行政：洪格拉特诸汗集中税收并开新渠；整合：三角洲与土库曼诸部归于汗。', {
  'soc': ('C', 'About 29,300 Persian slaves were counted in 1873, some 4 % of the people: under a tenth (G9.1).', '1873年计波斯奴约29,300人，约占人口4%：不足十分之一（G9.1）。', 'D6', 'khiC')}, ('wolff_bukhara_slaves',))
P('P00901-02', '0 + - 0 0', 'Administration: a paid regular army in place of the Uzbek begs; Law weak: executions without process; the others ordinary.',
  '行政：以领饷之常备军代乌兹别克诸伯克；法令为弱：不经审理之处决；余项一般。', {
  'soc': ('D', "Wolff (1843-1845) counted 200,000 Persian slaves among 1.2 million, about a sixth (G9.1).", '沃尔夫（1843—1845年）记一百二十万人中有波斯奴二十万，约六分之一（G9.1）。', 'D6', 'bukD')}, ('wolff_bukhara_slaves',))
P('P01801-02', '0 0 0 0 +', "Integration: Badakhshan and the lands beyond the Oxus held under Murad Beg's mirs; the other tests ordinary: one strong test.",
  '整合：巴达赫尚与阿姆河以北之地归穆拉德伯克之诸米尔；余项一般：仅一项为强。', {
  'soc': CAT('Deportations from Badakhshan and slave raids are named; no share in bondage or toll of a tenth recorded (G9.1, G9.2).', '写明自巴达赫尚之迁徙与劫奴；未见依附比例或十分之一之死亡（G9.1、G9.2）。', 'notoll')})
P('P01804-01', '0 0 0 - 0', 'Succession weak: Kamran against his father, then the vizier Yar Muhammad held power; order held through the siege: C (G8.3).',
  '更替为弱：卡姆兰与其父相争，后维齐尔亚尔·穆罕默德擅权；围城中秩序尚存：C（G8.3）。', {
  'soc': CAT('Famine struck the city in the siege of 1837-1838; no share for the state recorded (G9.2 reading 6).', '1837—1838年围城时城中饥荒；未见全国比例（G9.2读法六）。', 'cap1')})
# ---- South Asia
P('P01384-07', '- 0 0 - -', 'Order weak: the Dogra invasion; Succession weak: the gyalpo deposed (1836); Integration weak: the districts submitted to Zorawar Singh.',
  '秩序为弱：多格拉入侵；更替为弱：国王被废（1836年）；整合为弱：诸区降于佐拉瓦尔·辛格。', {
  'cult': ('C', 'The gompas and the Ladakh Chronicles are earlier works (G4.2); nothing new in these two years.', '寺院与《拉达克编年史》皆前代之作（G4.2）；此二年无新作。', 'D3', 'g42'),
  'tech': ARMS('Estate militia, forts and matchlocks are Military (G3.1): the ordinary toolkit of its age.', '庄园民兵、城堡与火绳枪属军事（G3.1）：当世通行技术。')})
P('P01765-01', '0 0 0 0 0', "Tests ordinary: Ghazan Khan's standing army over the Yusufzai clans and tributaries; no civil war recorded.",
  '五项皆属一般：加赞汗以常备军统优素福扎伊诸部与属地；未见内战。')
# ---- Southeast Asia
P('P00887-06', '0 0 0 - -', "Succession weak: Tharrawaddy deposed Bagyidaw (1837); Integration weak: Assam, Manipur, Arakan and Tenasserim lost (1826): C (G8.3).",
  '更替为弱：沙耶瓦底废孟既（1837年）；整合为弱：失阿萨姆、若开等地（1826年）：C（G8.3）。', {
  'tech': ARMS('Foreign gunners, cast cannon and forts are Military (G3.1): the ordinary toolkit of its age.', '外籍炮手、铸炮与城堡属军事（G3.1）：当世通行技术。')})
P('P00899-05', '', '', '', {
  'cult': ('B', "Sunthorn Phu's verse and the Wat Pho inscriptions: distinctive forms read within Siam and its neighbours (§4.3 B).", '顺通蒲之诗与卧佛寺碑铭：独特之形式，影响限于暹罗及邻邦（§4.3 B）。', 'D3', 'peer'),
  'tech': ARMS('Foreign gunners, cast cannon and brick forts are Military (G3.1): the ordinary toolkit of its age.', '外籍炮手、铸炮与砖堡属军事（G3.1）：当世通行技术。')})
P('P00917-02', '0 + + 0 0', "Administration: Minh Mạng's six ministries, 31 provinces and land registers; Law: the Gia Long code; Lê Văn Khôi's revolt keeps Order ordinary.",
  '行政：明命之六部、三十一省与地簿；法令：《嘉隆律》；黎文𠐤之乱使秩序仅属一般。', {
  'cult': ('B', "Nguyễn Du's Tale of Kiều and the Huế monuments: distinctive forms read within Vietnam (§4.3 B).", '阮攸之《金云翘传》与顺化建筑：独特之形式，影响限于越南（§4.3 B）。', 'D3', 'peer')})
P('P01620-04', '0 0 0 0 0', "Tests ordinary: Kesiman's lord ruled over titular rajas; no civil war recorded.",
  '五项皆属一般：克西曼之主统名义上之诸王；未见内战。')
P('P01638-03', '0 0 + 0 0', 'Law: kongsi rules and elected heads; the Dagang dominance otherwise ordinary: one strong test (G8.3).',
  '法令：公司规约与选任之首领；大港独大，余项一般：仅一项为强（G8.3）。', {
  'soc': ('C', 'Kongsi shares, mutual aid and schools served members only, not the Dayak and Malay majority (G9.3).', '股份、互助与学堂仅及公司成员，不及达雅与马来多数（G9.3）。', 'D6', 'kongsi')})
# ---- West Asia
P('P00882-02', '0 0 0 0 +', "Integration: Zanzibar and the coast from Mogadishu to Kilwa held under Said's governors; the other tests ordinary: one strong test.",
  '整合：桑给巴尔及自摩加迪沙至基尔瓦之海岸归赛义德之总督；余项一般：仅一项为强。', {
  'soc': ('D', 'Two-thirds of Zanzibar and Pemba were slaves (Smee 1811, Burton 1858), about a fifth of the realm (G9.1).', '桑给巴尔与奔巴三分之二为奴（斯米1811年、伯顿1858年），约占全境五分之一（G9.1）。', 'D6', 'omD')}, ('zanzibar_slavery',))
P('P00888-02', '0 0 0 + 0', 'Succession: Jaber and Sabah chosen within the ruling house without strife; the other tests ordinary: one strong test (G8.3).',
  '更替：贾比尔与萨巴赫于统治家族内选立，无争；余项一般：仅一项为强（G8.3）。', {
  'mil': MILC('A small tribal force kept the town by alliances; no war or patron named (S427 D5).', '小规模部落武力以结盟保城；未见战事或庇护者（S427 D5）。')})
P('P01992-01', '0 0 0 0 0', 'Tests ordinary: the Al Mualla sheikhs ruled the town and its pearl banks; no civil war recorded.',
  '五项皆属一般：穆阿拉家族谢赫统城与珠场；未见内战。', {
  'mil': MILC('A small tribal force; the maritime truces with Britain (1820, 1835) bound its fleet, not its defence (S427 D5).', '小规模部落武力；与英国之海上休战（1820、1835年）约束其船队，非其防卫（S427 D5）。')})
# ---- Europe
P('P00726-06', '+ + 0 0 0', 'Order: no revolt in the Austrian lands before 1848; Administration: the court chambers, police and conscription registers; the others ordinary.',
  '秩序：1848年前奥地利诸地无叛乱；行政：宫廷各署、警察与征兵簿；余项一般。', {
  'cult': ('A', "Schubert's songs, Biedermeier art and Strauss's waltzes, taken up across Europe: with Paris and Berlin among the centres.", '舒伯特之歌曲、比德迈尔艺术与施特劳斯之圆舞曲为全欧所取法：与巴黎、柏林同为中心。', 'D3', 'cmp')})
P('P00780-06', '', '', '', {
  'econ': ('B', 'The Zollverein (1834), Rhine and Silesian industry: income per head at the 81st percentile (V-Dem), below the top tenth.', '关税同盟（1834年）、莱茵与西里西亚之工业：人均收入居第81百分位（V-Dem），未及前十分之一。', 'D2', 'topE'),
  'mil': PEER('The reformed army shared Leipzig and Waterloo with its allies; the weakest great power in the peace after 1815.', '改革后之军偕盟军胜于莱比锡与滑铁卢；1815年后和平中为最弱之强国。'),
  'cult': ('A', "Humboldt's university (1810), Hegel and Schinkel: the research university copied across Europe and America.", '洪堡之大学（1810年）、黑格尔与申克尔：研究型大学为欧美所仿效。', 'D3', 'cmp'),
  'soc': ('B', 'Serfdom ended (1807) and schooling made compulsory; life expectancy at the 84th percentile (V-Dem), below the top tenth.', '农奴制废除（1807年）且义务教育；预期寿命居第84百分位（V-Dem），未及前十分之一。', 'D12', 'topS')}, VD)
P('P00823-05', '0 + + 0 0', "Administration: Montgelas's ministries and the land cadastre; Law: Feuerbach's penal code (1813) and the constitution of 1818 upheld.",
  '行政：蒙特格拉斯之各部与土地册；法令：费尔巴哈刑法典（1813年）与1818年宪法得以施行。', {
  'cult': ('B', "Ludwig I's Munich, Klenze's buildings and the Glyptothek: one court and city, its forms not taken up abroad (G1, v4.4).", '路德维希一世之慕尼黑、克伦策之建筑与古代雕塑馆：一廷一城，其形式未为他国取法（G1，v4.4）。', 'D3', 'one'),
  'soc': ('B', 'Compulsory schooling (1802) was in force through the phase, as for 1799-1818 (S428) (G9.3).', '义务教育（1802年）贯穿本阶段，同1799—1818年（S428）（G9.3）。', 'D12', 'sch')})
P('P00918-07', '0 0 0 0 0', "Tests ordinary: the constitution of 1831 is a form, not a test (G8); Hassenpflug's quarrel with the estates did not break order.",
  '五项皆属一般：1831年宪法为形式而非检验（G8）；哈森普夫卢格与等级会议之争未致失序。')
P('P00929-02', '0 + + 0 0', "Administration: a trained bureaucracy and Tulla's Rhine works; Law: the Baden Landrecht (1810) and the constitution of 1818; 1848-1849 came at the end.",
  '行政：训练有素之官僚与图拉之莱茵工程；法令：巴登邦法与1818年宪法；1848年事在末。')
P('P00933-02', '0 + + 0 0', 'Administration: a ministerial bureaucracy and the cadastre; Law: the constitution of 1819 upheld by courts and estates.',
  '行政：各部官僚与土地册；法令：1819年宪法得法院与等级会议之维护。')
P('P01431-04', '0 0 0 0 -', 'Integration weak: the Sonderbund (1845-1847) split the Confederation; the free-corps raids keep Order ordinary; cantonal charters are a form (G8).',
  '整合为弱：分离联盟（1845—1847年）分裂邦联；自由军之袭使秩序仅属一般；宪章为形式。', {
  'econ': ('B', 'Cotton, watches and silk: income per head at the 81st percentile (V-Dem), below the top tenth.', '棉纺、钟表与丝绸：人均收入居第81百分位（V-Dem），未及前十分之一。', 'D2', 'topE')}, VD)
P('P00600-08', '', '', '', {
  'mil': ('A', 'Beat Napoleon (1812-1814), Persia (1828) and the Ottomans (1829): with Britain and France the great powers of the age.', '败拿破仑（1812—1814年）、波斯（1828年）与奥斯曼（1829年）：与英法同为当世强国。', 'D1', 'cmp'),
  'cult': ('B', 'Pushkin, Gogol and Glinka founded a national canon, read abroad only later (G4.1): a centre within Russia (§4.3 B).', '普希金、果戈理与格林卡奠定民族经典，其外传在后（G4.1）：俄国境内之中心（§4.3 B）。', 'D3', 'peer'),
  'soc': ('D', 'Private serfs, about 38 % of the people, were bound to their lords without free movement (G9.1).', '私有农奴约占人口38%，束缚于领主而无迁徙自由（G9.1）。', 'D6', 'rusD')}, ('russia_serfs_share',))
P('P00409-10', '+ + 0 + 0', 'Order: no revolt; Administration: the collegial bureaucracy and the land register of 1844; Succession: Christian VIII (1839) by the Royal Law.',
  '秩序：无叛乱；行政：合议制官僚与1844年地簿；更替：克里斯蒂安八世依王法继位（1839年）。', {
  'econ': ('B', 'Grain exports recovered after the bankruptcy of 1813; income per head at the 92nd percentile (V-Dem), the upper fifth.', '1813年破产后谷物出口复苏；人均收入居第92百分位（V-Dem），上五分之一。', 'D2', 'upE'),
  'mil': MILC('A small army after the fleet was lost (1807); no war or patron inside the phase (S427 D5).', '舰队丧失（1807年）后军力甚小；本阶段无战事亦无庇护者（S427 D5）。'),
  'cult': ('A', "Andersen's tales, Thorvaldsen's sculpture and Kierkegaard, taken up across Europe: with Paris, Vienna and Berlin.", '安徒生之童话、托瓦尔森之雕塑与克尔凯郭尔为全欧所取法：与巴黎、维也纳、柏林并列。', 'D3', 'cmp'),
  'soc': ('B', 'The school law of 1814 made seven years compulsory; life expectancy at the 98th percentile (V-Dem) (G9.3).', '1814年学校法定七年义务教育；预期寿命居第98百分位（V-Dem）（G9.3）。', 'D12', 'sch2')}, VD)
P('P00317-19', '- - 0 0 -', 'Order weak: the risings of 1831 put down by Austrian troops; Administration weak: clerical offices and banditry; Integration weak: the Legations.',
  '秩序为弱：1831年起事由奥军镇压；行政为弱：教士官署与盗匪；整合为弱：教皇特使区。', {
  'mil': PAT('Austrian troops (1831-1838) and the French at Ancona held it (§4.2 D: patrons named).', '奥军（1831—1838年）与驻安科纳之法军维持之（§4.2 D：写明庇护者）。')})
P('P00528-18', '- 0 0 - 0', "Order weak: the Liberal Wars; Succession weak: Miguel usurped his niece's throne (1828).",
  '秩序为弱：自由派战争；更替为弱：米格尔篡其侄女之位（1828年）。')
P('P00579-18', '', '', '', {
  'econ': ('D', 'Ferdinand repudiated the liberal loans (1823) and the American revenue was lost: default and fiscal breakdown (§4.1 D).', '费尔南多拒偿自由派之借款（1823年）且失美洲岁入：违约与财政崩坏（§4.1 D）。', 'D2', 'brk'),
  'mil': OVR('The French occupied Spain (1823-1828) and the mainland colonies were lost (§4.2 D: power named).', '法军占领西班牙（1823—1828年），大陆殖民地尽失（§4.2 D：写明其国）。'),
  'soc': VDL("Life expectancy in the world's bottom fifth (17th pct, V-Dem) through the phase (G9).", '预期寿命终本阶段居世界末五分之一（第17百分位，V-Dem）（G9）。')}, VD)
P('P00606-08', '0 0 0 0 0', 'Tests ordinary: the General Council of the parishes under the two co-princes; no disorder recorded.',
  '五项皆属一般：两共治君主之下之诸堂区总议会；未见失序。', {
  'mil': MILC('A militia only; no war, occupation or patron inside the phase (S427 D5).', '仅有民兵；本阶段无战事、占领或庇护者（S427 D5）。')})
P('P00615-06', '0 0 0 0 0', 'Tests ordinary: the Grand and General Council and the captains regent; it survived Napoleon and 1815 by tact.',
  '五项皆属一般：大议会与执政官；以机变度过拿破仑与1815年。', {
  'mil': MILC('A militia only; no war, occupation or patron inside the phase (S427 D5).', '仅有民兵；本阶段无战事、占领或庇护者（S427 D5）。')})
P('P00788-05', '0 + + 0 0', "Administration: Fossombroni's ministry and the land cadastre (1834); Law: the Leopoldine codes and mild courts.",
  '行政：福松布罗尼之内阁与土地册（1834年）；法令：利奥波德法典与宽和之法庭。', {
  'mil': MILC('Neutral with a small army; no war or occupation inside the phase (S427 D5).', '中立而军小；本阶段无战事或占领（S427 D5）。')})
P('P00854-06', '0 + 0 0 0', 'Administration: the Senate (1831) and the first regular taxes (1833); feuds keep Order ordinary: one strong test (G8.3).',
  '行政：元老院（1831年）与首次常税（1833年）；仇杀使秩序仅属一般：仅一项为强（G8.3）。', {
  'tech': ('C', 'Herding, farming and arms in the common Balkan forms; D needs lagging across the board (§4.4 D).', '畜牧、农耕与兵器循巴尔干通行之式；评D须全面落后（§4.4 D）。', 'D4', 'row')})
P('P00870-03', '0 0 + 0 0', "Law: Charles Felix's code (1827) and the end of feudal jurisdictions; the other tests ordinary: one strong test (G8.3).",
  '法令：卡洛·费利切之法典（1827年）与封建司法之终结；余项一般：仅一项为强（G8.3）。', {
  'mil': MILC('No army of weight and no war or occupation inside the phase (S427 D5).', '无足轻重之军力；本阶段无战事或占领（S427 D5）。')})
P('P00943-01', '0 0 0 0 0', 'Tests ordinary: a mild government of Austrian ministers; the rising of 1831 is counted under Military, as an intervention.',
  '五项皆属一般：奥籍大臣之宽和政府；1831年之起事以干预计入军事。', {
  'mil': PAT('Austrian troops restored Marie Louise after the rising of 1831 (§4.2 D: patron named).', '1831年起事后奥军复立玛丽·路易丝（§4.2 D：写明庇护者）。')})
P('P00951-01', '', '', '', {
  'mil': MILC('No army of weight and no war or occupation inside the phase (S427 D5).', '无足轻重之军力；本阶段无战事或占领（S427 D5）。')})
P('P00953-05', '', '', '', {
  'tech': ('C', 'Farming, herding and arms in the common Balkan forms; D needs lagging across the board (§4.4 D).', '农耕、畜牧与兵器循巴尔干通行之式；评D须全面落后（§4.4 D）。', 'D4', 'row')})
P('P00956-04', '0 + 0 0 0', 'Administration: a centralised ministry and finances that paid for the first Italian railway; the risings of 1837 and 1844 kept Order ordinary.',
  '行政：中央集权之内阁与财政，资助意大利首条铁路；1837与1844年起事使秩序仅属一般。')
P('P00949-02', '0 + + 0 0', 'Administration: prefects and a regular budget; Law: the Napoleonic codes upheld; the July Revolution (1830) came at the end.',
  '行政：省长与常规预算；法令：拿破仑法典得以施行；七月革命（1830年）在末。', {
  'cult': ('A', 'Hugo, Delacroix and Berlioz: Paris led the Romantic movement taken up across Europe.', '雨果、德拉克洛瓦与柏辽兹：巴黎引领全欧取法之浪漫主义。', 'D3', 'cmp'),
  'tech': ('A', "Fresnel's lens, Ampère's electrodynamics and Champollion: Paris with London at the frontier of science.", '菲涅耳透镜、安培电动力学与商博良：巴黎与伦敦同处科学前沿。', 'D4', 'cmp')})
P('P00950-07', '0 + 0 0 -', 'Administration: the cultivation system restored the finances; Integration weak: Belgium lost (1830-1839): C (G8.3).',
  '行政：强迫种植制恢复财政；整合为弱：失比利时（1830—1839年）：C（G8.3）。', {
  'tech': ('B', 'The Amsterdam-Haarlem railway (1839) and steam pumps to drain the Haarlemmermeer (from 1840): early mastery of new techniques.', '阿姆斯特丹—哈勒姆铁路（1839年）与排干哈勒姆湖之蒸汽泵（1840年起）：率先掌握新技术。', 'D9', 'lab')})
P('P00972-01', '0 + + 0 0', 'Administration: prefects and the school law of 1833; Law: the codes upheld; the Lyon and Paris risings keep Order ordinary.',
  '行政：省长与1833年学校法；法令：法典得以施行；里昂与巴黎之起事使秩序仅属一般。', {
  'cult': ('A', 'Balzac, Hugo, Daumier and the daguerreotype (1839): Paris the capital of letters taken up across Europe.', '巴尔扎克、雨果、杜米埃与达盖尔照相（1839年）：巴黎为全欧取法之文坛之都。', 'D3', 'cmp'),
  'tech': ('A', 'The daguerreotype (1839), the first railways and Sauvage\'s screw propeller: with Britain at the frontier.', '达盖尔照相（1839年）、首批铁路与索瓦日之螺旋桨：与英国同处前沿。', 'D4', 'cmp')})
P('P00972-02', '0 + + 0 0', 'Administration: prefects and the railway law of 1842; Law: the codes upheld; ministries stable under Guizot.',
  '行政：省长与1842年铁路法；法令：法典得以施行；基佐治下内阁稳定。', {
  'econ': ('A', 'Railway building and the Paris banks: income per head at the 90th percentile (V-Dem), among the leaders with Britain.', '铁路建设与巴黎银行：人均收入居第90百分位（V-Dem），与英国同列领先。', 'D2', 'cmpE'),
  'cult': ('A', 'Romantic Paris, from Balzac and Dumas to Chopin and Liszt: with London and Vienna the leading centre of letters and music.', '浪漫主义之巴黎，自巴尔扎克、大仲马至肖邦、李斯特：与伦敦、维也纳并为文学与音乐之首要中心。', 'D3', 'cmp'),
  'tech': ('A', "Fourneyron's turbine and Le Verrier's Neptune (1846) beside the railway engineers: with Britain at the frontier.", '富尔内隆之水轮机与勒维耶之海王星（1846年），兼铁路工程师：与英国同处前沿。', 'D4', 'cmp')}, VD)
# ---- Oceania
P('P01658-01', '', '', '', {
  'tech': ('D', 'Shell and stone tools with little iron yet: behind the toolkit of 1840 across the board (G1, regions out of contact).', '贝石工具，铁器尚少：全面落后于1840年之通行技术（G1，互不相通区域）。', 'D4', 'world')})
P('P01653-02', '0 0 + 0 0', "Law: the written code of 1823 under the queen and chiefs; the other tests ordinary: one strong test (G8.3).",
  '法令：女王与诸酋之下之成文法典（1823年）；余项一般：仅一项为强（G8.3）。', {
  'tech': ('C', 'Iron tools and mission printing were received from Europe (G3.1): the ordinary toolkit of its age.', '铁器与教会印刷得自欧洲（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P01654-01', '0 0 + 0 0', 'Law: the written code from 1820; the Mamaia war was won (1832); the other tests ordinary: one strong test (G8.3).',
  '法令：1820年起之成文法典；胜于马迈亚战争（1832年）；余项一般：仅一项为强（G8.3）。', {
  'tech': ('C', 'Iron tools and mission printing were received from Europe (G3.1): the ordinary toolkit of its age.', '铁器与教会印刷得自欧洲（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P01656-01', '', '', '', {
  'cult': ('C', 'Limited evidence; carved images and stone marae, no work of note recorded.', '证据有限；雕像与石砌会堂，未见著名作品。', 'D9', 'reg'),
  'tech': ('D', 'Stone tools before the mission, with no iron: behind the toolkit of 1830 across the board (G1, regions out of contact).', '传教前用石器，无铁：全面落后于1830年之通行技术（G1，互不相通区域）。', 'D4', 'world'),
  'soc': CAT('Famines and cannibalism are recorded without a toll; D needs chronic famine or a tenth dead (G9.2, G5).', '有饥荒与食人之记载而无死亡数；评D须长期饥荒或十分之一死亡（G9.2、G5）。', 'notoll')})


# ================================================================ THE REST (116 phases), by rule
REST = {}
Q('P00432-18', '+ + 0 + 0', 'Order: no revolt after 1809; Administration: the central boards and county governors; Succession: Bernadotte (1818) and Oscar I (1844) by rule.',
  '秩序：1809年后无叛乱；行政：中央各署与省长；更替：1818与1844年两度依制继位。')
Q('P00528-19', '- 0 - 0 0', 'Order weak: the September Revolution (1836), Maria da Fonte and the Patuleia (1846-1847); Law weak: the charter suspended and restored by coups.',
  '秩序为弱：九月革命（1836年）与帕图莱亚内战（1846—1847年）；法令为弱：宪章屡因政变废立。')
Q('P00579-19', '- 0 0 - 0', 'Order weak: the First Carlist War over the north; Succession weak: the regency contested by Don Carlos and taken by Espartero (1840).',
  '秩序为弱：第一次卡洛斯战争遍及北方；更替为弱：唐卡洛斯争摄政，埃斯帕特罗夺之（1840年）。')
Q('P00684-04', '0 0 0 - 0', 'Succession weak: kings murdered and a court leader usurping; the other tests ordinary: C (G8.3).',
  '更替为弱：国王遇弑，宫廷首领篡位；余项一般：C（G8.3）。')
Q('P00830-08', '- 0 0 - 0', 'Order weak: civil wars among six sultans; Succession weak: the throne disputed until Darfur installed Muhammad Sharif (1838).',
  '秩序为弱：六苏丹间内战；更替为弱：王位相争，至达尔富尔立穆罕默德·谢里夫（1838年）。')
Q('P00911-02', '- 0 0 - 0', 'Order weak: the Khalsa army over the court; Succession weak: four rulers and several wazirs killed in six years.',
  '秩序为弱：卡尔萨军凌驾宫廷；更替为弱：六年间四君与数宰相被杀。')
Q('P00928-02', '0 + 0 0 0', "Administration: Nassau's unified offices and the school reform; the constitution of 1814 is a form (G8): one strong test.",
  '行政：拿骚统一之官署与学校改革；1814年宪法为形式（G8）：仅一项为强。')
Q('P00955-04', '- 0 0 0 -', 'Order weak: the provinces in arms against the constitution of 1826; Integration weak: the interior refused Buenos Aires.',
  '秩序为弱：诸省兴兵反对1826年宪法；整合为弱：内地诸省拒奉布宜诺斯艾利斯。')
Q('P00955-05', '- 0 0 - 0', "Order weak: Lavalle's coup, Dorrego shot (1828) and civil war; Succession weak: governors set up by arms.",
  '秩序为弱：拉瓦列政变、多雷戈被枪决（1828年）与内战；更替为弱：总督以兵力立。')
Q('P00957-04', '0 0 - 0 0', "Law weak: Dingane's purges of chiefs and kin; Order held until Mpande's secession at the end (1839-1840): C (G8.3).",
  '法令为弱：丁冈清洗诸酋与亲族；秩序维持至末年姆潘德分离（1839—1840年）：C（G8.3）。')
Q('P00959-08', '- 0 0 - 0', 'Order weak: the civil war of 1829-1830 (Lircay); Succession weak: the disputed vice-presidential election.',
  '秩序为弱：1829—1830年内战（利尔凯）；更替为弱：副总统选举之争。')
Q('P00960-04', '- 0 0 - -', "Order weak: Urdaneta's coup (1830); Succession weak: no accepted president; Integration weak: Venezuela and Ecuador seceded.",
  '秩序为弱：乌达内塔政变（1830年）；更替为弱：无公认之总统；整合为弱：委内瑞拉与厄瓜多尔分离。')
Q('P00970-02', '- 0 0 - -', 'Order weak: the civil wars of 1823-1825; Succession weak: rival executives; Integration weak: islands and chieftains on their own.',
  '秩序为弱：1823—1825年内战；更替为弱：对立之执政；整合为弱：诸岛与首领自行其是。')
Q('P00970-04', '- - 0 - 0', 'Order weak: armed bands after Kapodistrias was killed (1831); Administration weak: rival committees; Succession weak.',
  '秩序为弱：卡波迪斯特里亚斯遇刺（1831年）后武装团伙横行；行政为弱：委员会对立；更替为弱。')
Q('P00977-04', '- 0 0 - 0', 'Order weak: the Revolution of the Restorers (1833) and Quiroga murdered (1835); Succession weak: governors forced out.',
  '秩序为弱：复辟者革命（1833年）与基罗加遇害（1835年）；更替为弱：总督被迫去职。')
Q('P00993-05', '- 0 0 - -', 'Order weak: flight before the Voortrekkers and the Zulu; Succession weak: a rival king set up in the north; Integration weak.',
  '秩序为弱：避布尔先民与祖鲁而逃；更替为弱：北方另立一王；整合为弱。')
Q('P00994-01', '0 0 + 0 0', "Law: Rejón's constitution with the amparo writ (1841); the other tests ordinary: one strong test (G8.3).",
  '法令：雷洪之宪法与保护令状（1841年）；余项一般：仅一项为强（G8.3）。')
Q('P00999-12', '- 0 0 - -', 'Order weak: pronunciamientos; Succession weak: presidents deposed by arms; Integration weak: Texas and Yucatán seceded.',
  '秩序为弱：军事政变宣言；更替为弱：总统屡为兵力所废；整合为弱：得克萨斯与尤卡坦分离。')
Q('P01619-02', '0 0 0 0 +', 'Integration: Karangasem conquered and held (1838); the patih Jelantik otherwise ordinary: one strong test (G8.3).',
  '整合：征服并守卡朗阿森（1838年）；宰相杰兰蒂克余项一般：仅一项为强（G8.3）。')
Q('P02255-01', '0 + 0 0 0', "Administration: Ahmed Bey's reformed taxes and army under siege; the other tests ordinary: one strong test (G8.3).",
  '行政：艾哈迈德贝伊于围困中改革赋税与军队；余项一般：仅一项为强（G8.3）。')
Q('P02315-02', '0 0 + 0 +', 'Law: the serigne ruled with two assemblies under written rules; Integration: the Cap-Vert villages united.',
  '法令：首领偕两议会依成文规条治理；整合：佛得角半岛诸村联合。')
Q('P02329-02', '0 0 0 0 +', 'Integration: chiefdoms kept their dynasties under the Fon of Nso; the other tests ordinary: one strong test (G8.3).',
  '整合：诸酋邦保其王系而归于恩索之王；余项一般：仅一项为强（G8.3）。')
Q('P02365-04', '- 0 0 0 -', 'Order weak: the Merina wars in its lands; Integration weak: the south lost and submission only nominal.',
  '秩序为弱：梅里纳战争在其境内；整合为弱：失南部，臣服有名无实。')
Q('P02381-02', '0 0 0 0 +', 'Integration: the Emakhandzambili chiefdoms incorporated under Sobhuza; the other tests ordinary: one strong test (G8.3).',
  '整合：并入埃马汉赞比利诸酋于索布扎之下；余项一般：仅一项为强（G8.3）。')
Q('P02384-01', '0 0 0 0 +', "Integration: Faku's brothers ruled large sections loyal to him; the other tests ordinary: one strong test (G8.3).",
  '整合：法库诸弟分治大区而效忠于彼；余项一般：仅一项为强（G8.3）。')
Q('P02386-02', '+ 0 0 0 +', 'Order: internal peace under Moshoeshoe; Integration: refugee chiefdoms and missions settled under him.',
  '秩序：莫舒舒治下境内安宁；整合：难民诸酋与传教站安置于其下。')
Q('P00777-07', '0 0 0 - 0', 'Succession weak: wars of succession under two overlords; the other tests ordinary: C (G8.3).',
  '更替为弱：两宗主之下之继位战争；余项一般：C（G8.3）。')
Q('P02269-04', '0 0 0 - 0', 'Succession weak: disputed successions of the almamys; the other tests ordinary: C (G8.3).',
  '更替为弱：阿尔马米继位之争；余项一般：C（G8.3）。')
Q('P02311-03', '0 0 0 - 0', 'Succession weak: poisoned kings and short reigns; the other tests ordinary: C (G8.3).',
  '更替为弱：国王遭毒杀，在位短促；余项一般：C（G8.3）。')
Q('P01630-08', '0 0 0 - 0', 'Succession weak: queens and disputed successions; the other tests ordinary: C (G8.3).',
  '更替为弱：女王与继位之争；余项一般：C（G8.3）。')
Q('P02253-03', '0 0 0 - 0', 'Succession weak: disputed successions around a female ruler; the other tests ordinary: C (G8.3).',
  '更替为弱：女君前后之继位纷争；余项一般：C（G8.3）。')
Q('P00989-07', '0 0 0 - 0', 'Succession weak: the coups of 1839-1841 before Ballivián; the other tests ordinary: C (G8.3).',
  '更替为弱：巴利维安之前1839—1841年之政变；余项一般：C（G8.3）。')
Q('P01617-04', '0 0 0 - 0', 'Succession weak: brief reigns and a widow beside the king; the other tests ordinary: C (G8.3).',
  '更替为弱：在位短促，寡后辅王；余项一般：C（G8.3）。')
Q('P00903-06', '0 - 0 0 0', "Administration weak: Aqasi's government let revenue and the army decay; the other tests ordinary: C (G8.3).",
  '行政为弱：阿加西之政使税收与军队废弛；余项一般：C（G8.3）。')
Q('P00989-06', '+ 0 + 0 0', 'Order: eight years without revolt under Santa Cruz; Law: the Santa Cruz civil and penal codes (1831), among the first of the new republics.',
  '秩序：圣克鲁斯治下八年无叛乱；法令：圣克鲁斯民法与刑法典（1831年），为诸新共和国最早者之一。')
Q('P00873-03', '0 0 0 0 -', 'Integration weak: the dependencies broke away; the other tests ordinary: C (G8.3).',
  '整合为弱：诸属地分离；余项一般：C（G8.3）。')

FIRST_X = {
 'P00933-02': {'econ': ('B', "Hohenheim's agrarian reforms and the Zollverein market (1834): farming and trade above the ordinary (§4.1 B).", '霍恩海姆之农业改良与关税同盟市场（1834年）：农商高于一般（§4.1 B）。', 'D9', 'lab')},
 'P00726-06': {'mil': ('B', "Radetzky put down the Italian risings (1821, 1831) for the Confederation's leading power: hegemony among its neighbours.", '拉德茨基镇压意大利诸起事（1821、1831年），为邦联首强：称雄邻近。', 'D9', 'lab')},
 'P01620-04': {'mil': ('B', 'Made Mengwi subordinate (1829) and led the southern Balinese kingdoms: hegemony among its neighbours.', '使门维臣服（1829年），居巴厘南部诸国之首：称雄邻近。', 'D9', 'lab')},
 'P02418-01': {'mil': ('B', "Garibaldi's and Bento Gonçalves's horsemen held the Empire off for nine years: one war, above holding its own.", '加里波第与本托·贡萨尔维斯之骑兵拒帝国九年：一场战争，高于自保。', 'D9', 'lab')},
}
REST_CELLS = {
 # D7: regional shares
 'P02334-02': {'soc': SHR('At least half the Duala were enslaved in the nineteenth century (enwiki, after Lovejoy and Eckert) (G9.1).', '十九世纪杜阿拉人至少半数为奴（英文维基，据洛夫乔伊与埃克特）（G9.1）。')},
 'P00679-13': {'soc': SHR('At least half the Kongo were enslaved in the nineteenth century (enwiki, after Lovejoy) (G9.1).', '十九世纪刚果人至少半数为奴（英文维基，据洛夫乔伊）（G9.1）。'),
               'mil': PAT('Kings needed Portuguese help from Luanda to win the throne (§4.2 D: patron named).', '国王须借罗安达之葡萄牙援助方得王位（§4.2 D：写明庇护者）。')},
 'P00764-06': {'soc': SHR('About half the people of Sierra Leone were enslaved (enwiki, after Lovejoy) (G9.1).', '塞拉利昂约半数人口为奴（英文维基，据洛夫乔伊）（G9.1）。')},
 'P00894-02': {'soc': SHR("Close to a third were enslaved in Senegambia, Futa Toro's region (enwiki, after Lovejoy); the almamys' raids added captives (G9.1).", '富塔托罗所在之塞内冈比亚近三分之一为奴（英文维基，据洛夫乔伊）；劫掠增俘（G9.1）。')},
 'P02267-05': {'soc': SHR('Close to a third were enslaved in Senegambia, which holds Baol (enwiki, after Lovejoy); captives also went to the coast (G9.1).', '包含巴奥尔之塞内冈比亚近三分之一人口为奴（英文维基，据洛夫乔伊）；俘虏亦售往海岸（G9.1）。')},
 'P02269-04': {'soc': SHR("Close to a third were enslaved in Senegambia, upper reaches included (enwiki, after Lovejoy); Bundu's slaves farmed for the French forts (G9.1).", '塞内冈比亚含上游近三分之一人口为奴（英文维基，据洛夫乔伊）；本杜之奴为法国堡垒种粮（G9.1）。')},
 'P02311-03': {'soc': SHR('Close to a third were enslaved in Senegambia, the Gambia river included (enwiki, after Lovejoy) (G9.1).', '塞内冈比亚含冈比亚河近三分之一人口为奴（英文维基，据洛夫乔伊）（G9.1）。')},
 'P02315-02': {'soc': SHR('Close to a third were enslaved in Senegambia (enwiki, after Lovejoy); Lebou households on Cap-Vert held slaves too (G9.1).', '塞内冈比亚近三分之一人口为奴（英文维基，据洛夫乔伊）；佛得角之勒布户亦蓄奴（G9.1）。')},
 'P02262-05': {'soc': SHR('A quarter to a half of the people of Hausaland were slaves (Lovejoy) (G9.1).', '豪萨地区四分之一至一半人口为奴（洛夫乔伊）（G9.1）。')},
 'P00994-01': {'soc': NOSHR('Maya debt peonage on the haciendas is named; no share of the people bound is recorded (G9.1).', '写明庄园中玛雅人之债务劳役；未见受缚人口之比例（G9.1）。')},
 # D8: catastrophes
 'P00970-02': {'soc': ('D', 'The people of the liberated lands fell from about 939,000 (1821) to 753,400 (1828), about a fifth (G9.2).', '解放区人口自约939,000（1821年）降至753,400（1828年），约五分之一（G9.2）。', 'D8', 'grD')},
 'P00906-08': {'soc': ('D', 'Whooping cough and measles killed some 22,000 of 130,313 counted in 1831-1832, about a sixth (G9.2).', '百日咳与麻疹致1832年所计十三万人中约二万二千人死亡，约六分之一（G9.2）。', 'D8', 'hawD')},
 'P01391-02': {'soc': CAT('The Burmese devastation (1819-1826) came before the phase; people returned under Gambhir Singh (G4.2, G9.2).', '缅军之蹂躏（1819—1826年）在本阶段之前；甘比尔·辛格治下人口回归（G4.2、G9.2）。', 'g42'),
               'econ': NOB('The land laid waste before the phase was being resettled; no breakdown inside it (§4.1 D).', '本阶段前荒废之地正复垦；阶段内无崩坏（§4.1 D）。')},
 'P00971-06': {'soc': CAT('The Salsipuedes massacre (1831) killed a few hundred Charrúa: far under a tenth (G9.2).', '萨尔西普埃德斯屠杀（1831年）死查鲁亚人数百：远不及十分之一（G9.2）。', 'notoll')},
 # D11: V-Dem bottom fifth
 'P00927-08': {'soc': VDL("Life expectancy in the world's bottom fifth (14th pct, V-Dem); Boyer's Rural Code went largely unenforced (G9).", '预期寿命居世界末五分之一（第14百分位，V-Dem）；布瓦耶之《农村法》多未施行（G9）。'),
               'econ': NOB('The French indemnity of 1825 was a debt, not a breakdown; income per head at the 69th percentile (V-Dem).', '1825年对法赔款属债务，非崩坏；人均收入居第69百分位（V-Dem）。')},
 'P00999-12': {'soc': VDL("Life expectancy in the world's bottom fifth (11th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第11百分位，V-Dem）（G9）。'),
               'mil': OVR("France took Veracruz's fortress (1838) and Texas was lost (1836) (§4.2 D: powers named).", '法国取韦拉克鲁斯要塞（1838年），失得克萨斯（1836年）（§4.2 D：写明其国）。')},
 'P00990-06': {'soc': VDL("Life expectancy in the world's bottom fifth (9th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第9百分位，V-Dem）（G9）。')},
 'P00965-01': {'soc': VDL("Life expectancy in the world's bottom fifth (10th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第10百分位，V-Dem）（G9）。')},
 'P00903-06': {'soc': VDL("Life expectancy in the world's bottom fifth (4th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第4百分位，V-Dem）（G9）。')},
 'P00681-09': {'soc': VDL("Life expectancy in the bottom fifth (7th pct, V-Dem); cholera (1821) and the risings of 1811 and 1862 (G9).", '预期寿命居末五分之一（第7百分位，V-Dem）；霍乱（1821年）与民乱（G9）。'),
               'econ': ('D', "Offices sold and the grain loans corrupt; income per head in the world's bottom fifth (7th pct, V-Dem).", '卖官与还谷之弊；人均收入居世界末五分之一（第7百分位，V-Dem）。', 'D11', 'vdemE')},
 'P00892-12': {'econ': ('D', "Income per head in the world's bottom fifth (2nd pct, V-Dem): hill farming and transit trade.", '人均收入居世界末五分之一（第2百分位，V-Dem）：山地农耕与过境贸易。', 'D11', 'vdemE')},
 # D12: schooling
 'P00432-18': {'soc': ('B', 'Church reading examinations kept most Swedes literate, the folkskola law (1842) followed; life expectancy 98th pct (V-Dem).', '教会识字考查使多数瑞典人识字，继以国民学校法（1842年）；预期寿命第98百分位（V-Dem）。', 'D12', 'sch2'),
               'mil': MILC('Peace from 1814 with modest forces; no war or patron inside the phase (S427 D5).', '1814年起和平，兵力适中；本阶段无战事亦无庇护者（S427 D5）。')},
 # D1 and D10: Military D needs an invader or patron named
 'P00830-08': {'mil': ('C', "The six sultans' wars are civil war, read under Governance (G3.1); Darfur's intervention came at the end (1838).", '六苏丹之战属内战，于治理中判读（G3.1）；达尔富尔之干预在末（1838年）。', 'D10', 'civ')},
 'P00777-07': {'mil': PAT("Tributary of Wadai after Massenya's sack (1805) (§4.2 D: power named).", '马塞尼亚遭劫（1805年）后向瓦代纳贡（§4.2 D：写明其国）。')},
 'P02368-01': {'mil': MILC('Sacked once by the Mudaito (1814); otherwise it held its port (§4.2; S427 D5).', '曾遭穆代托人劫掠一次（1814年）；此外守其港（§4.2；S427 D5）。', 'row')},
 'P00845-09': {'mil': MILC('Lost at Isly (1844) and Tangier and Mogador were bombarded, but no land was taken (§4.2 D).', '败于伊斯利（1844年），丹吉尔与摩加多尔遭炮击，然未失地（§4.2 D）。', 'row')},
 'P02253-03': {'mil': ('C', 'The French column took Tuggurt (1854) at the end: graded on most of its years (G4.1).', '法军纵队取图古尔特（1854年）在末：按多数年份评定（G4.1）。', 'D10', 'end')},
 'P00842-05': {'mil': ('C', 'The succession war is civil war (G3.1); the Kololo conquest came at the end (G4.1).', '继位之战属内战（G3.1）；科洛洛之征服在末（G4.1）。', 'D10', 'civ')},
 'P02349-01': {'mil': MILC("A king killed by Gumma is named without a date; no overrunning in the phase recorded (S427 D5).", '写明国王为古马所杀而无年份；本阶段未见被侵夺（S427 D5）。', 'row')},
 'P02398-01': {'mil': MILC('A small band of mounted gunmen; no war lost or patron named (S427 D5).', '小股骑枪手；未见战败或庇护者（S427 D5）。')},
 'P00960-04': {'mil': ('C', 'The army split by region in a civil war, read under Governance (G3.1); no outside invader.', '军队于内战中依地域分裂，于治理中判读（G3.1）；无外敌。', 'D10', 'civ'),
               'econ': NOB('The collapse of the union was political; no economic breakdown inside the phase is recorded (§4.1 D).', '联盟瓦解属政治；本阶段未见经济崩坏（§4.1 D）。')},
 'P01657-01': {'mil': MILC('No war recorded and no patron; a small force held the island (S427 D5).', '未见战事亦无庇护者；小股兵力守岛（S427 D5）。')},
 # D2 and D10: Economy D needs a breakdown named
 'P01632-05': {'econ': NOB('Called a decayed backwater by Brooke, but no breakdown inside the phase is recorded (§4.1 D).', '布鲁克称其衰败之地，然未见阶段内之崩坏（§4.1 D）。')},
 'P02024-01': {'econ': NOB('A war economy of the mountains; no breakdown inside the phase is recorded (§4.1 D).', '山地之战时经济；未见阶段内之崩坏（§4.1 D）。')},
 'P02024-02': {'econ': NOB('A war economy of the mountains; Akhulgo fell (1839) but no wider breakdown is recorded (§4.1 D).', '山地之战时经济；阿胡尔戈陷落（1839年），未见更广之崩坏（§4.1 D）。')},
 # D3: one fact, one dimension
 'P00930-02': {'cult': ('C', "Liebig's laboratory is science, credited under Technology (G3.1); letters in the common forms.", '李比希之实验室属科学，计入科技（G3.1）；文字循通行之式。', 'D3', 'g31')},
}
for _sid, _cells in FIRST_X.items():
    if _sid in FIRST:
        t = FIRST[_sid]; FIRST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST_CELLS.setdefault(_sid, {}).update(_cells)
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
for _sid, _s in (('P02334-02', SRC7), ('P00679-13', SRC7), ('P00764-06', SRC7), ('P00894-02', SRC7), ('P02267-05', SRC7), ('P02269-04', SRC7),
                 ('P02311-03', SRC7), ('P02315-02', SRC7), ('P02262-05', ('lovejoy_sokoto_slavery',)), ('P00970-02', ('greece_census_1828',)),
                 ('P00906-08', ('hawaii_epidemics_1830s', 'hawaii_census')), ('P00927-08', VD), ('P00999-12', VD), ('P00990-06', VD), ('P00965-01', VD),
                 ('P00903-06', VD), ('P00681-09', VD), ('P00892-12', VD), ('P00432-18', VD)):
    t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], t[3], _s)




# ================================================================ S430 additions (M1f-3, era E09, rubric 4.5)
SES = 'S430'
PART = 'M1f-3'
RUBRIC = '4.5'
ERA = 'E09'
RUNGD = 'D13'
PROBE = False
RS.update({
 'usC': ('about an eighth of the people were enslaved (3,204,313 of 23,191,876 in 1850; 3,953,760 of 31,443,321 in 1860), under "about a fifth" (15 %, S427 D6 a); the common schools reached the free states only, so no livelihood fact holds for most of the people: C (G9.1, G9.3; D6 a).',
         '约八分之一人口为奴（1850年23,191,876人中3,204,313人；1860年31,443,321人中3,953,760人），不及“约五分之一”（15%，S427 D6 a）；公立学校仅及自由州，无覆盖多数人口之生计事实：C（G9.1、G9.3；D6 a）。'),
 'csaD': ('about two-fifths of the eleven states\' 9.1 million people were slaves at the census of 1860 (3.5-3.7 million): D from 1800 (G9.1; D7 a).',
          '1860年普查时十一州910万人中约五分之二为奴（350万至370万）：1800年后为D（G9.1；D7 a）。'),
 'brD2': ('slaves fell from about three in ten (1819) to 15.2 % at the census of 1872 (1,510,806 of 9,930,478): about a fifth or more over most of the phase, D from 1800 (G9.1; D7 a).',
          '奴隶自约十分之三（1819年）降至1872年普查之15.2%（9,930,478人中1,510,806人）：本阶段多数年份约五分之一以上，1800年后为D（G9.1；D7 a）。'),
 'siamD': ('Bowring (1855) judged "much more than a third of all Siamese" slaves, and Grabowsky up to a quarter, mostly debt bondsmen: about a fifth or more, D from 1800 (G9.1; D7 a).',
           '鲍林（1855年）谓暹罗人“远逾三分之一”为奴，格拉博夫斯基估至四分之一，多为债奴：约五分之一以上，1800年后为D（G9.1；D7 a）。'),
 'zanD': ('two-thirds of the people of Zanzibar and Pemba were slaves (Burton 1858), about a fifth or more of the realm: D (G9.1; D7 a).',
          '桑给巴尔与奔巴三分之二人口为奴（伯顿1858年），约占全境五分之一以上：D（G9.1；D7 a）。'),
 'egyC': ('corvée gangs for the Suez Canal (from 1861, some 20,000 men at a time) are named, but no share bound for most of the phase is recorded and the land law of 1858 is a property reform: C (G9.1, G9.3; D7 a).',
          '写明苏伊士运河之徭役（1861年起，每次约二万人），然无本阶段多数年份受缚之比例，1858年土地法属产权改革：C（G9.1、G9.3；D7 a）。'),
 'chechD': ('historians estimate that Chechnya lost about half its people in the war with Russia, 1840-1859, inside the phase: D (G9.2; D9 a).',
            '史家估计1840—1859年对俄战争中车臣人口损失约半，在本阶段之内：D（G9.2；D9 a）。'),
 'xhoD': ('the cattle-killing (1856-1857) starved about 40,000 Xhosa and drove at least 40,000 more from their homes (Peires), well over a tenth: D (G9.2; D9 a).',
          '杀牛运动（1856—1857年）致约四万科萨人饿死，另至少四万人离乡（派雷斯），远逾十分之一：D（G9.2；D9 a）。'),
 'kosD': ('epidemics cut the people from 1,106 (1856) to 600 (1864) and 397 (1874), more than half: D (G9.2; D9 a).',
          '疫病使人口自1,106（1856年）减至600（1864年）与397（1874年），过半：D（G9.2；D9 a）。'),
 'manD': ('disease, forced labour on the mission\'s stone works and emigration cut the people from 2,124 counted in 1834 to about 500 by 1871: D (G9.2, G9.1; D9 a).',
          '疾病、为教会石构服劳役与外迁，使人口自1834年所计2,124人降至1871年约500人：D（G9.2、G9.1；D9 a）。'),
 'hawD2': ('measles, whooping cough and influenza killed about 10,000 in 1848-1849, over a tenth (Schmitt and Nordyke), and smallpox 2,500-6,000 in 1853: D (G9.2; D9 a).',
           '1848—1849年麻疹、百日咳与流感致约一万人死亡，逾十分之一（施米特与诺代克），1853年天花又致二千五百至六千人死亡：D（G9.2；D9 a）。'),
 'crD': ('cholera brought back from Rivas (1856) killed nearly 10,000 of just over 100,000, about a tenth, and the phase ran on: D (G9.2; D9 a).',
         '自里瓦斯带回之霍乱（1856年）致略逾十万人中近一万人死亡，约十分之一，阶段延续：D（G9.2；D9 a）。'),
 'famE': ('devastation and famine are named, but no share of the people lost is recorded: a famine without any share does not make D by itself (G9.2 reading 6; D9 a).',
          '写明蹂躏与饥荒，然无人口损失之比例：无比例之饥荒不单独构成D（G9.2读法六；D9 a）。'),
 'boerC': ('labour and pass laws and the apprenticing (inboekelinge) of African children are named, but no share of the people bound and no toll of a tenth is recorded: C, as for Natalia (G9.1; S429 D13; D10 a).',
           '写明劳役、通行法与非洲儿童之学徒制（inboekelinge），然无受缚人口之比例，亦无十分之一之死亡：C，同纳塔利亚（G9.1；S429 D13；D10 a）。'),
 'libC': ('settler rule over the indigenous majority is a label, not a livelihood measure; no share bound or toll of a tenth, life expectancy 40th pct (V-Dem): C (G9, G10; D10 a).',
          '移民治土著多数属标签，非生计尺度；无受缚比例或十分之一之死亡，预期寿命第40百分位（V-Dem）：C（G9、G10；D10 a）。'),
 'polr': ('civil liberties and political rights are not a livelihood fact (G9); no famine or toll of a tenth recorded: C (D12 a).',
          '公民自由与政治权利非生计事实（G9）；未见饥荒或十分之一之死亡：C（D12 a）。'),
 'reform': ('a reform is not a livelihood fact held for most of the phase (G9.3); no famine, toll or bondage share recorded: C (D12 a).',
            '改革非贯穿本阶段多数年份之生计事实（G9.3）；未见饥荒、死亡或依附比例：C（D12 a）。'),
 'infra': ('poor roads are poverty, not a missing technique; ox carts, mule trails and ranching are the ordinary toolkit of its age (G1, G10; D4 a).',
           '道路简陋属贫困，非缺乏技术；牛车、驮道与牧场为当世通行技术（G1、G10；D4 a）。'),
 'recv': ('firearms, iron tools and horses obtained by trade and used as others used them are the ordinary toolkit; lacking an industry is not lacking a technique (G1, G3.1; D4 a).',
          '经贸易所得之火器、铁器与马匹，使用如常，为通行技术；无工业不等于无技术（G1、G3.1；D4 a）。'),
 'iron': ('iron tools and mission printing were received and in common use by these years: the ordinary toolkit of its age, as for Huahine and Raiatea (G3.1; S429 D4; D4 a).',
          '此时已得铁器与教会印刷并通行：当世通行技术，同胡阿希内与赖阿特阿（G3.1；S429 D4；D4 a）。'),
 'fail': ('failed offensives are not an overrunning; Military D needs an invader or patron named (S427 D5 a; D1 a).',
          '进攻失败不等于被侵夺；军事评D须写明侵略者或庇护者（S427 D5 a；D1 a）。'),
 'saxE': ('no comparable income series for Saxony; Germany\'s median (82nd pct, V-Dem) is below the top tenth: first among German states, B (S427 D4 a; D2 a).',
          '萨克森无可比之收入序列；德意志中位数（第82百分位，V-Dem）未及前十分之一：德意志诸邦之首，B（S427 D4 a；D2 a）。'),
 'oral': ('an oral tradition is not below the ordinary by itself; limited evidence, no work of note: C (G5, G10; D3 a).',
          '口传传统本身不低于一般；证据有限，无著名作品：C（G5、G10；D3 a）。'),
 'nor': ('a named livelihood fact of most of the phase: the school laws of 1827 and 1860, with life expectancy the highest recorded in 1850 (FHI) (G9.3; D12 a).',
         '贯穿多数年份之具名生计事实：1827与1860年学校法，且1850年预期寿命居有记录者之首（挪威公共卫生研究院）（G9.3；D12 a）。'),
 'rungE9': ('the rung read to the ladder\'s E09 grade, line rewritten with the phase\'s own facts (S393 D8; D13 a).',
            '阶梯之一级，依E09阶梯等级判读，理由改写为本阶段事实（S393 D8；D13 a）。'),
 'sch3': ('a named livelihood fact of most of the phase: compulsory or communal schooling, with life expectancy in the upper fifth (V-Dem) where measured (G9.3; D12 a).',
          '贯穿多数年份之具名生计事实：义务或村社学校，有测量者预期寿命居上五分之一（V-Dem）（G9.3；D12 a）。'),
})
SOURCES = [
 ('us_census_1850_1860', 'U.S. Census Bureau, "1850 Fast Facts" and "1860 Fast Facts"; enwiki "1860 United States census"; NCpedia "Population of the United States, 1790-1860" (University of Virginia census browser) (read through search extracts, S430)',
  'https://en.wikipedia.org/wiki/1860_United_States_census',
  'The census counted 23,191,876 people with 3,204,313 slaves in 1850 (13.8 %) and 31,443,321 with 3,953,760 slaves in 1860 (12.6 %). Source for S430 D6 (the United States 1848-1861, Social welfare B to C).'),
 ('csa_census_1860', 'Census of 1860 for the eleven Confederate states (Henretta et al., America: A Concise History, ch. 15: 9.1 million people, 3.67 million slaves, 40 %; enwiki "Confederate States of America": 9,103,332 and 3,521,110) (read through search extracts, S430)',
  'https://en.wikipedia.org/wiki/Confederate_States_of_America',
  'The eleven seceding states had about 9.1 million people in 1860, of whom 3.5-3.7 million (about 40 %) were slaves. Source for S430 D7 (the Confederate States 1861-1865, Social welfare D kept).'),
 ('brazil_census_1872', 'Recenseamento do Brazil em 1872 as summarised in enwiki "1872 Brazilian census" and Chalhoub, International Review of Social History 56 (2011) (9,930,478 people; 1,510,806 slaves, 15.2 %) (read through search extracts, S430)',
  'https://en.wikipedia.org/wiki/1872_Brazilian_census',
  'The first national census (1872) counted 9,930,478 people, 1,510,806 of them slaves (15.2 %). Source for S430 D7 (the Empire of Brazil 1850-1871, Social welfare D kept, with the count of 1819).'),
 ('siam_slavery', 'Bowring, The Kingdom and People of Siam (1857) ("much more than a third of all Siamese are slaves", as quoted in the Phuket News, 2019); Grabowsky, "The Thai census of 1904", Journal of the Siam Society 84 (1996) (slaves up to a quarter); Cruikshank, "Slavery in nineteenth century Siam", JSS 63 (1975) (read through search extracts, S430)',
  'https://thesiamsociety.org/wp-content/uploads/1996/03/JSS_084_1d_Grabowsky_ThaiCensus1904.pdf',
  'Debt slaves and war captives were a quarter to over a third of the Thai people in the mid-nineteenth century. Source for S430 D7 (the Rattanakosin Kingdom under Mongkut 1851-1868, Social welfare C to D).'),
 ('suez_corvee', 'Hansard, HC Deb 15 May 1863 and 16 March 1865 (forced labour on the Suez Canal); the Egyptian government\'s memorandum on the canal workers (20,000 at work, 40,000 on the road) as printed in the U.S. Annual Message of the President, 1864 (Wisconsin Digital Collections) (read through search extracts, S430)',
  'https://api.parliament.uk/historic-hansard/commons/1863/may/15/question-3',
  'From 1861 the canal company was supplied with Egyptian fellahin by corvée, about 20,000 at work at a time, until the Porte and the pasha ended forced labour on the works (1863-1864). Source for S430 D7 (Egypt 1841-1863, Social welfare B to C).'),
 ('chechnya_war_losses', 'PBS Wide Angle, "Explore Chechnya\'s turbulent past, 1817-1964: the Caucasian Wars" (2002): historians estimate that between 1840 and 1859 Chechnya lost half its population (read through search extracts, S430)',
  'https://www.pbs.org/wnet/wideangle/uncategorized/explore-chechnyas-turbulent-past-1817-1964-the-caucasian-wars/3307',
  'Between 1840 and 1859 Chechnya lost about half its people and its economy in the war with Russia. Source for S430 D9 (the Caucasian Imamate 1840-1859, Social welfare D kept; one secondary summary).'),
 ('xhosa_cattle_killing', 'Peires, J. B., "The central beliefs of the Xhosa cattle-killing", Journal of African History 28 (1987) and The Dead Will Arise (1989); enwiki "Nongqawuse" (British Kaffraria fell from 105,000 to under 27,000) (read through search extracts, S430)',
  'https://en.wikipedia.org/wiki/Nongqawuse',
  'About 400,000 cattle were killed in 1856-1857; some 40,000 Xhosa died of starvation and at least another 40,000 left their homes. Source for S430 D9 (the Xhosa Kingdom 1835-1858, Social welfare D kept).'),
 ('kosrae_population', 'Outline of Kosraen history, College of Micronesia (influenza of 1856: 113 dead of 1,106; 600 in 1864/1868); Ritter, Micronesica 17 (1981); Hezel via enwiki "Health in the Federated States of Micronesia" (read through search extracts, S430)',
  'https://www.comfsm.fm/~dleeling/kosrae/history.html',
  'Kosrae fell from 1,106 people (1856) to about 600 in the 1860s and 397 in 1874. Source for S430 D9 (the Kingdom of Kosrae 1852-1874, Social welfare D kept).'),
 ('mangareva_population', 'enwiki "Honoré Laval", "Rikitea" and "Gambier Islands" (2,124 counted by the missionaries in 1834; about 500 after Laval left in 1871; forced labour on more than 100 stone buildings) (read through search extracts, S430)',
  'https://en.wikipedia.org/wiki/Honor%C3%A9_Laval',
  'The Gambier islanders fell from 2,124 (1834) to about 500 by 1871 through epidemics, forced labour on the mission\'s buildings and emigration. Source for S430 D9 (the Kingdom of Mangareva 1836-1871, Social welfare D kept).'),
 ('hawaii_epidemics_1848', 'Schmitt and Nordyke, "Death in Hawai\'i: the epidemics of 1848-1849", Hawaiian Journal of History 35 (2001) (about 10,000 dead, more than a tenth); Schmitt (1970) on the smallpox of 1853 (5,000-6,000) (read through search extracts, S430)',
  'https://core.ac.uk/download/5014607.pdf',
  'Measles, whooping cough, dysentery and influenza killed an estimated 10,000 in 1848-1849, more than one-tenth of the people; smallpox killed 2,500-6,000 more in 1853. Source for S430 D9 (the Hawaiian Kingdom 1840-1864, Social welfare C to D).'),
 ('costa_rica_cholera_1856', 'Botey Sobrado, "La epidemia del cólera (1856) en Costa Rica", Diálogos 9 (2008); Mata, Revista Nacional de Cultura 14 (1992); The Costa Rica News (nearly 10,000 dead, almost 10 % of just over 100,000) (read through search extracts, S430)',
  'https://doi.org/10.15517/dre.v9i0.31155',
  'The cholera brought back by the army from Rivas in 1856 killed nearly 10,000 people, about a tenth of Costa Rica. Source for S430 D9 (Costa Rica 1849-1859, Social welfare D kept).'),
 ('norway_life_1850', 'Norwegian Institute of Public Health (FHI), "Life expectancy in Norway" (life expectancy computed from 1846; already the best in the world in 1850); Skinningsrud and Skjelmo, Nordic Journal of Educational History (the elementary school acts of 1827 and 1860) (read through search extracts, S430)',
  'https://www.fhi.no/en/he/hin/population/life-expectancy',
  'Norway had the highest recorded life expectancy in the world in 1850, and the school acts of 1827 and 1860 kept elementary schooling general. Source for S430 D12 (Norway 1814-1884, Social welfare C to B).'),
]
RUNGS = {'P00621-12'}                  # the Ottoman Tanzimat (1839-1876), an E09 rung, mid-year 1857.5
ANCHORS = set()                        # no anchor has its mid-year in 1846-1863
RUNGTXT = ('first set, all six dimensions read against the E09 rungs (the United Kingdom 1815-1867, France 1879-1899, the German Empire 1871-1890, '
           'the United States 1877-1898, Russia 1855-1905, the Ottoman Tanzimat, Qing 1861-1895, Sokoto, Wadai, the Zulu).')
RUNGTXT_ZH = '第一组，六项维度均对照E09阶梯判读。'
LONGSET = set()
LONGNOTE = {}
GOVNOTE = {}
NAMEONLY = set()
GOVS = set()
OVR = lambda e, z: ('D', e, z, 'D1', 'occd')
PAT = lambda e, z: ('D', e, z, 'D1', 'patd')
PEER = lambda e, z: ('B', e, z, 'D1', 'peer')
MILC = lambda e, z, k='pat5': ('C', e, z, 'D1', k)
CIV = lambda e, z: ('C', e, z, 'D1', 'civ')
ENDM = lambda e, z: ('C', e, z, 'D1', 'end')
ARMS = lambda e, z: ('C', e, z, 'D4', 'g31a')
SHR = lambda e, z: ('D', e, z, 'D8', 'shr')
NOSHR = lambda e, z: ('C', e, z, 'D8', 'noshr')
CAT = lambda e, z, k='famE': ('C', e, z, 'D9', k)
VDL = lambda e, z: ('D', e, z, 'D11', 'vdemL')
VDE = lambda e, z: ('D', e, z, 'D11', 'vdemE')
ONE = lambda g, e, z: (g, e, z, 'D2', 'oneres')
NOB = lambda e, z: ('C', e, z, 'D2', 'nobrk')
REF = lambda e, z: ('C', e, z, 'D12', 'reform')
IRON = ('C', 'Iron tools from traders and mission printing were received and in common use (G3.1): the ordinary toolkit of its age.',
        '得自商人之铁器与教会印刷已通行（G3.1）：当世通行技术。', 'D4', 'iron')
RECV = ('C', 'Firearms, iron tools and horses obtained by trade and used as others used them: the ordinary toolkit of its age.',
        '经贸易所得之火器、铁器与马匹，使用如常：当世通行技术。', 'D4', 'recv')
ROADS = ('C', 'Ox carts, mule trails and ranching: poor roads are poverty, not a missing technique (G1, G10).',
         '牛车、驮道与牧场：道路简陋属贫困，非缺乏技术（G1、G10）。', 'D4', 'infra')
SAH = ('C', 'Farming, herding, iron and cavalry: the ordinary toolkit of its age.', '农牧、铁器与骑兵，为当世通行技术。', 'D14', 'reg')
SUD = ('C', 'Iron, cavalry, cotton weaving and earthen building: the ordinary toolkit of its age.', '铁器、骑兵、棉织与土构建筑，为当世通行技术。', 'D14', 'reg')
GUNS = ARMS('Bought firearms are Military (G3.1); iron, cotton weaving and earthen building: the ordinary toolkit of its age.',
            '购入之火器属军事（G3.1）；铁器、棉织与土构建筑：当世通行技术。')
SRC7 = ('enwiki_history_of_slavery_africa',)
SRCL = ('lovejoy_sokoto_slavery', 'enwiki_history_of_slavery_africa')
VD = ('vdem_v16',)
RULES.update({
 ('tech', 'Standard techniques of the region.'): NOADV,
 ('tech', 'The usual technology of its region.'): NOADV,
 ('tech', 'The usual technology of its region and time.'): NOADV,
})
GOVC.update({
 'Ordinary for the region and period.': ('All five tests ordinary: no strength or failure is recorded.', '五项皆属一般：未见突出之处或失败之记载。'),
})
BOERS = ('C', 'Labour and pass laws and the apprenticing of African children are named; no share bound or toll of a tenth recorded (G9.1).',
         '写明劳役、通行法与非洲儿童之学徒制；未见受缚比例或十分之一之死亡（G9.1）。', 'D10', 'boerC')

BOER = lambda e, z: ('C', e + ' are named; no share bound or toll of a tenth (G9.1).', z + '；未见受缚比例或十分之一之死亡（G9.1）。', 'D10', 'boerC')

# ================================================================ FIRST SET (104 phases; the Tanzimat rung included; no anchor in the scope)
FIRST = {}
# ---- Central Africa
P('P00811-03', '0 0 0 0 0', 'Tests ordinary: Ilunga Kabale ruled through titled officials and tributary chiefs; the succession crisis came only after 1886.',
  '五项皆属一般：伊伦加·卡巴莱经封号官员与纳贡诸酋而治；继位危机至1886年后方起。', {
  'econ': ONE('B', 'Ivory and captives sold to the east-coast caravans from the widest Luba realm: one trade (S416 D5).', '自鼎盛之卢巴境内向东岸商队售象牙与俘虏：单一贸易（S416 D5）。'),
  'cult': ('B', 'Luba sculpture, lukasa memory boards and kasala praise poetry; its regalia were copied by neighbouring courts (§4.3 B).', '卢巴雕刻、卢卡萨记事板与卡萨拉颂诗；其王权器物为邻近诸廷所仿（§4.3 B）。', 'D3', 'fact'),
  'soc': NOSHR('Slave raiding and sales to the east-coast caravans are named; no share in bondage recorded for the Luba (G9.3).', '写明劫奴并售予斯瓦希里商队；未见卢巴之依附比例（G9.3）。')}, SRC7)
P('P00830-09', '0 + 0 0 +', "Administration: aguid governors and the Benghazi trade revenue; Integration: the provinces held after independence was regained (1838).",
  '行政：阿吉德总督与班加西商路之税入；整合：1838年复独立后诸省得以保有。', {
  'econ': ONE('B', 'Caravans to Benghazi carried ivory and slaves north beside the Senussi lodges: one route, B at most (S416 D5).', '经赛努西会所北运象牙与奴隶至班加西之商队：单一商路，至多B（S416 D5）。'),
  'cult': ('C', 'The Senussi order came from Cyrenaica and a new capital is Governance (G3); letters in the common forms of its age.', '赛努西教团来自昔兰尼加，迁都属治理（G3）；文字循当世通行之式。', 'D3', 'g3'),
  'tech': SAH,
  'soc': NOSHR('Many slaves taken on the southern frontier are named; no share recorded for Wadai (G9.3).', '写明南疆掳奴甚众；未见瓦代之比例（G9.3）。')}, SRC7)
P('P01016-02', '0 0 0 0 0', 'Tests ordinary: Msiri ruled the conquered chiefs through kin and Nyamwezi headmen; no revolt or broken succession in the phase.',
  '五项皆属一般：姆西里经亲族与尼亚姆维齐头人治被征服诸酋；本阶段无叛乱或继位断裂。', {
  'soc': NOSHR('Slave raiding and sales for guns are named; no share in bondage recorded for the Yeke (G9.3).', '写明劫奴以换枪；未见耶凯之依附比例（G9.3）。')}, SRC7)
P('P02333-01', '0 + 0 0 0', "Administration: the lamido's faada council and tax collectors over the conquered Mbum lands; the other tests ordinary: one strong test (G8.3).",
  '行政：拉米多之法达议会与征税官治被征服之姆布姆地区；余项一般：仅一项为强（G8.3）。', {
  'soc': SHR("Slaves were a quarter to a half of the people of the Sokoto Caliphate, Adamawa's lamidates included (Lovejoy); the dumde estates (G9.1).", '索科托哈里发国四分之一至一半人口为奴，阿达马瓦诸拉米多领在内（洛夫乔伊）；奴隶种植园（G9.1）。')}, SRCL)
P('P02336-03', '0 0 0 0 0', 'Tests ordinary: the king ruled Cape Lopez through the clan heads; the treaties with the French did not break the state.',
  '五项皆属一般：国王经氏族首领治洛佩斯角；与法国之约未致国家断裂。', {
  'soc': NOSHR('Contraband slaving to Brazil is named; no share in bondage or toll of a tenth recorded for the Orungu (G9.3).', '写明向巴西走私奴隶；未见奥伦古之依附比例或十分之一之死亡（G9.3）。')}, SRC7)
# ---- East Africa
P('P00602-19', '- 0 - 0 -', 'Order weak: revolts in Wollo, Gojjam, Shewa and Tigray from the 1860s; Law weak: mass executions and mutilations; Integration weak: the provinces lost.',
  '秩序为弱：1860年代起沃洛、戈贾姆、绍阿与提格雷皆叛；法令为弱：滥杀与刑残；整合为弱：诸省丧失。', {
  'econ': VDE("Heavy tribute and trade cut by revolts; income per head in the world's bottom fifth (4th pct, V-Dem).", '重税与叛乱阻断贸易；人均收入居世界末五分之一（第4百分位，V-Dem）。'),
  'tech': ARMS('The Gafat mortars cast by missionaries are Military (G3.1); plough farming and stone churches: the ordinary toolkit of its age.', '传教士于加法特所铸臼炮属军事（G3.1）；犁耕与石构教堂：当世通行技术。'),
  'soc': CAT('The devastation of rebel provinces and famine are named; no share of the people lost is recorded (G9.2).', '写明叛省之蹂躏与饥荒；未见人口损失之比例（G9.2）。')}, VD)
P('P00704-06', '- 0 0 - -', "Order weak: the Yao and Ngoni raids; Succession weak: Sosola seized the title with Yao help; Integration weak: Mponda's Yao settled apart.",
  '秩序为弱：瑶人与恩戈尼人劫掠；更替为弱：索索拉借瑶人之助夺号；整合为弱：蓬达之瑶人另居。', {
  'mil': OVR('Overrun by the Maseko Ngoni and the Yao slave raiders (§4.2 D: invaders named).', '为马塞科恩戈尼人与瑶人劫奴者所侵夺（§4.2 D：写明侵略者）。'),
  'soc': NOSHR('Raids, captives and slaving are named; no share in bondage or toll of a tenth recorded for the Chewa (G9.3).', '写明劫掠、掳掠与贩奴；未见切瓦人之依附比例或十分之一之死亡（G9.3）。')}, SRC7)
P('P00853-06', '0 0 0 0 +', 'Integration: Ahmed Yusuf held the Shabelle clans in the Geledi alliance; the other tests ordinary: one strong test (G8.3).',
  '整合：艾哈迈德·优素福维系谢贝利诸氏族之盖莱迪同盟；余项一般：仅一项为强（G8.3）。', {
  'soc': NOSHR('Slaves worked the Shabelle river farms; no share recorded for the sultanate in these years (G9.3).', '奴隶耕作谢贝利河之田；此期未见苏丹国之比例（G9.3）。')}, SRC7)
P('P00885-05', '0 0 0 0 0', 'Tests ordinary: Hassan Farah ruled with the shir assembly and xeer law; no revolt or broken succession recorded.',
  '五项皆属一般：哈桑·法拉与希尔议会及习惯法共治；未见叛乱或继位断裂。', {
  'cult': ('C', 'Gabay poetry and Islamic learning were shared by all Somali clans; no work of its own is named (G3, G1).', '加拜诗与伊斯兰学问为索马里诸氏族所共有；未见其自身之作（G3、G1）。', 'D3', 'g3')})
P('P00968-05', '0 0 0 0 +', 'Integration: conquered Tsonga and Ndau youths drafted into the Nguni regiments; the other tests ordinary: one strong test (G8.3).',
  '整合：被征服之聪加与恩道青年编入恩古尼兵团；余项一般：仅一项为强（G8.3）。', {
  'soc': NOSHR('Raids took captives and slaves among the Tsonga; no share in bondage or toll of a tenth recorded (G9.3).', '劫掠聪加人为俘为奴；未见依附比例或十分之一之死亡（G9.3）。')}, SRC7)
P('P00968-06', '- 0 0 - -', 'Order weak: the war of Mawewe and Mzila; Succession weak: the heir fled to the Transvaal; Integration weak: Portuguese and Boer allies in the south.',
  '秩序为弱：马韦韦与姆齐拉之战；更替为弱：嗣君逃往德兰士瓦；整合为弱：南方有葡萄牙与布尔盟军。', {
  'mil': CIV('The succession war is read under Governance (G3.1); Portuguese and Boer help went to the rebel claimant.', '继位之战于治理中判读（G3.1）；葡萄牙与布尔之援助助其争位者。'),
  'soc': NOSHR('The succession war took captives; no toll of a tenth or share in bondage recorded (G9.2, G9.3).', '继位之战掳人；未见十分之一之死亡或依附比例（G9.2、G9.3）。')}, SRC7)
P('P01014-01', '0 0 0 0 0', "Tests ordinary: Majid ruled through Omani governors on the coast; Barghash's rising (1859) failed and the Canning Award settled the split.",
  '五项皆属一般：马吉德经阿曼总督治沿岸；巴尔加什之起事（1859年）失败，坎宁裁决定其分治。', {
  'cult': ('B', 'Zanzibar town drew Islamic scholars and poets from the whole East African coast (§4.3 B).', '桑给巴尔城汇聚东非沿岸之伊斯兰学者与诗人（§4.3 B）。', 'D14', 'reg'),
  'econ': ONE('B', 'Cloves of Zanzibar and Pemba and the ivory caravans: the first port of East Africa, one export economy (S416 D5).', '桑给巴尔与奔巴之丁香及象牙商队：东非第一港，单一出口经济（S416 D5）。'),
  'soc': ('D', 'Two-thirds of the people of Zanzibar and Pemba were slaves (Burton 1858), about a fifth or more of the realm (G9.1).', '桑给巴尔与奔巴三分之二人口为奴（伯顿1858年），约占全境五分之一以上（G9.1）。', 'D7', 'zanD')}, ('zanzibar_slavery',))
P('P02358-04', '0 0 0 0 0', 'Tests ordinary: the sultans ruled with the patrician lineages of Mutsamudu; no revolt or broken succession recorded.',
  '五项皆属一般：苏丹与穆察穆杜之贵族世系共治；未见叛乱或继位断裂。', {
  'soc': NOSHR("Slave labour on Abdallah III's sugar estates is named; no share in bondage recorded for Anjouan (G9.3).", '写明阿卜杜拉三世糖园之奴工；未见昂儒昂之依附比例（G9.3）。')}, SRC7)
P('P02359-03', '0 0 0 0 0', 'Tests ordinary: the mugabe ruled through emitwe war-leaders and cattle chiefs; the succession war came after 1867.',
  '五项皆属一般：国王经埃米特韦军首与牛群诸首领而治；继位之战在1867年后。', {
  'soc': NOSHR('Hereditary clientship tied cultivators to herders; it is not bondage, and no share or toll is recorded (G9.1, G9.3).', '世袭依附使耕者附于牧者；非人身依附，亦无比例或死亡记载（G9.1、G9.3）。')})
P('P02363-02', '- 0 0 - -', 'Order weak: civil war under the regents; Succession weak: the heir contested for nine years; Integration weak: Mpezeni and the Gwangwara left.',
  '秩序为弱：摄政期间内战；更替为弱：嗣位争执九年；整合为弱：姆佩泽尼与关瓜拉人离去。', {
  'mil': CIV('The civil war and the division of the Jere are read under Governance (G3.1); no outside invader.', '内战与杰雷之分裂于治理中判读（G3.1）；无外敌。'),
  'soc': NOSHR('Raids took captives and slaves; no share in bondage or toll of a tenth recorded for the Jere (G9.3).', '劫掠为俘为奴；未见杰雷之依附比例或十分之一之死亡（G9.3）。')}, SRC7)
P('P02364-01', '0 0 0 0 0', 'Tests ordinary: Mputa ruled through appointed and subject chiefs; no revolt or broken succession recorded.',
  '五项皆属一般：姆普塔经委任及臣服诸酋而治；未见叛乱或继位断裂。', {
  'mil': PEER('Crossed the Zambezi and raided the Chewa from Songea: hegemony among its neighbours.', '渡赞比西河，自松盖阿劫掠切瓦人：称雄邻近。'),
  'soc': NOSHR('Raids took captives and slaves; no share in bondage or toll of a tenth recorded for the Maseko (G9.3).', '劫掠为俘为奴；未见马塞科之依附比例或十分之一之死亡（G9.3）。')}, SRC7)
P('P02368-02', '0 0 0 0 0', 'Tests ordinary: the sultan ruled the port with the Afar clan heads; the sale of Obock (1862) did not break the state.',
  '五项皆属一般：苏丹与阿法尔氏族首领共治港口；出售奥博克（1862年）未致国家断裂。', {
  'mil': ENDM("Tribute to Haji Sharmarke was brief and Egypt's garrison came at the end (1875): graded on most of its years (G4.1).", '向哈吉·沙马克纳贡为时甚短，埃及驻军在末（1875年）：按多数年份评定（G4.1）。'),
  'soc': NOSHR('The slave market of Tadjoura is named; no share in bondage recorded for its own people (G9.3).', '写明塔朱拉之奴隶市场；未见本地人口之依附比例（G9.3）。')}, SRC7)
# ---- North Africa
P('P00858-07', '0 0 + 0 0', 'Law: the constitution of 1861 set courts and a Supreme Council; the other tests ordinary; the revolt of 1864 ends the phase (G8.3).',
  '法令：1861年宪法设法院与最高议会；余项一般；1864年叛乱终结本阶段（G8.3）。', {
  'cult': ('C', 'The constitution is credited under Governance (G3.1); the gazette al-Raid (1860) and the Zitouna in the common forms.', '宪法计入治理（G3.1）；官报《向导》（1860年）与宰图纳循通行之式。', 'D3', 'g31'),
  'tech': ('C', 'The telegraph and the press were received from Europe and used as elsewhere (G3.1): the ordinary toolkit of its age.', '电报与印刷得自欧洲，使用如常（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P00924-06', '+ 0 + 0 0', "Order: internal peace under Abbas and Sa'id; Law: the land law of 1858 gave title to holders; capacity 50th pct (V-Dem).",
  "秩序：阿拔斯与赛义德治下安宁；法令：1858年土地法予持有者产权；能力第50百分位（V-Dem）。", {
  'soc': ('C', 'Corvée gangs dug the Suez Canal, some 20,000 at a time from 1861; the land law of 1858 is a property reform (G9.1, G9.3).', '1861年起徭役队开凿苏伊士运河，每次约二万人；1858年土地法属产权改革（G9.1、G9.3）。', 'D7', 'egyC')}, ('suez_corvee', 'fahmy_mehmed_ali', 'vdem_v16'))
# ---- Southern Africa
P('P01010-05', '', '', '', {
  'soc': BOER("The Ohrigstad Volksraad's labour and pass laws and the apprenticing of African children", '写明奥里赫斯塔德议会之劳役、通行法与非洲儿童学徒制')})
P('P01010-06', '', '', '', {
  'soc': BOER("The commandants' labour levies, pass laws and the apprenticing of captured children", '写明各军区司令之劳役征派、通行法与掳得儿童之学徒制')})
P('P01010-07', '- 0 0 - -', 'Order weak: the civil war of 1861-1864; Succession weak: rival acting presidents; Integration weak: Lydenburg and Zoutpansberg went their own way.',
  '秩序为弱：1861—1864年内战；更替为弱：代理总统对立；整合为弱：莱登堡与索特潘斯山区自行其是。', {
  'mil': CIV('The civil war among the burghers is read under Governance (G3.1); no outside invader.', '市民间之内战于治理中判读（G3.1）；无外敌。'),
  'soc': BOER('Pass laws under the Grondwet of 1857 and the apprenticing of African children', '写明1857年宪法下之通行法与非洲儿童学徒制')})
P('P01013-04', '0 0 + 0 0', "Law: the constitution of 1854 and the landdrosts' courts; the other tests ordinary; the Basotho war is Military (G8.3).",
  '法令：1854年宪法与地方官法庭；余项一般；巴苏陀战争属军事（G8.3）。', {
  'soc': BOER('Labour contracts, pass laws and the apprenticing of Basotho captives', '写明劳动契约、通行法与巴苏陀俘虏之学徒制')})
P('P02391-01', '0 0 0 0 0', 'Tests ordinary: a Volksraad and landdrost over a few hundred families; no disorder recorded.',
  '五项皆属一般：议会与地方官治数百户；未见失序。', {
  'mil': MILC('A small burgher commando; no war lost or patron inside the phase (S427 D5).', '小股市民民兵；本阶段无战败亦无庇护者（S427 D5）。'),
  'soc': BOER('Labour levies on the Pedi border and the apprenticing of African children', '写明佩迪边境之劳役征派与非洲儿童学徒制')})
P('P02392-01', '', '', '', {
  'mil': MILC('A few hundred families with a small commando; no war lost or patron recorded (S427 D5).', '数百户与小股民兵；未见战败或庇护者（S427 D5）。'),
  'soc': BOER('Labour on the Zulu border farms and the apprenticing of African children', '写明祖鲁边境农场之劳役与非洲儿童学徒制')})
P('P02339-02', '- 0 0 - 0', 'Order weak: war with Msiri on the west bank and a king killed; Succession weak: short reigns and succession wars.',
  '秩序为弱：与姆西里争西岸，一王被杀；更替为弱：在位短促，继位之战。', {
  'econ': ('C', 'The trade passed to Msiri and the east-coast traders; no breakdown inside the phase is recorded (§4.1 C).', '贸易转入姆西里与东岸商人之手；未见阶段内之崩坏（§4.1 C）。', 'D14', 'reg'),
  'mil': OVR("Msiri's Yeke took the west bank and with Tippu Tip attacked the capital (1870) (§4.2 D: invaders named).", '姆西里之耶凯人取西岸，并偕蒂普·蒂普攻都城（1870年）（§4.2 D：写明侵略者）。'),
  'soc': NOSHR('Slaves were taken and sold to Tete and Angola; no share in bondage recorded for Kazembe (G9.3).', '掳人售往太特与安哥拉；未见卡曾贝之依附比例（G9.3）。')}, SRC7)
P('P02373-01', '0 0 0 0 0', 'Tests ordinary: the da Cruz lords ruled the prazo with their chikunda captains; Bonga succeeded without a break.',
  '五项皆属一般：达克鲁斯领主偕奇昆达首领治领地；邦加继位未断。', {
  'tech': ARMS('The aringa stockade and bought firearms are Military (G3.1): the ordinary toolkit of its age.', '阿林加寨垒与购入之火器属军事（G3.1）：当世通行技术。'),
  'soc': NOSHR('Slave raiding by the chikunda is named; no share in bondage recorded for the Zambezi prazos (G9.3).', '写明奇昆达劫奴；未见赞比西领地之依附比例（G9.3）。')}, SRC7)
P('P02378-02', '- 0 - - 0', "Order weak: Mpepe's revolt (1853) and the war of Mamili and Mbololo; Law weak: the leper king's purges; Succession weak.",
  '秩序为弱：姆佩佩之叛（1853年）与马米利、姆博洛洛之战；法令为弱：麻风王之清洗；更替为弱。', {
  'soc': NOSHR('Slave raiding and sales to the Mambari are named; no share in bondage recorded for the Kololo (G9.3).', '写明劫奴并售予曼巴里人；未见科洛洛之依附比例（G9.3）。')}, SRC7)
P('P02379-02', '0 0 0 0 +', 'Integration: the conquered Bisa lands held under chiefs of the royal kin; the other tests ordinary: one strong test (G8.3).',
  '整合：被征服之比萨地区由王族诸酋治理；余项一般：仅一项为强（G8.3）。', {
  'soc': NOSHR('Slave raiding and sales to the caravans are named; no share in bondage recorded for the Bemba (G9.3).', '写明劫奴并售予商队；未见本巴之依附比例（G9.3）。')}, SRC7)
P('P02381-03', '0 + 0 0 +', "Administration: royal villages and regiments under the king's governors; Integration: the Emakhandzambili and northern chiefs held under princes.",
  '行政：王室村落与兵团由国王之长官统辖；整合：埃马汉赞比利与北方诸酋由王子治理。', {
  'econ': ('C', 'Cattle and captives taken in raids are Military (G3.1); farming and herding: an ordinary economy.', '劫掠所得之牛与俘属军事（G3.1）；农牧：一般经济。', 'D2', 'conq'),
  'soc': NOSHR('Raiding for captives is named; no share in bondage or toll of a tenth recorded for the Swazi (G9.3).', '写明劫掠为俘；未见斯威士之依附比例或十分之一之死亡（G9.3）。')}, SRC7)
P('P02389-01', '0 0 0 0 0', 'Tests ordinary: the kgosi ruled through the kgotla and the headmen of subject peoples; no revolt recorded until Macheng returned.',
  '五项皆属一般：首领经议事会与臣属诸族头人而治；至马琴返回前未见叛乱。', {
  'soc': NOSHR('Kalanga and Sarwa subjects held as serfs (bolata) are named; no share bound is recorded (G9.1, G9.3).', '写明卡兰加与萨瓦臣民为农奴（博拉塔）；未见受缚之比例（G9.1、G9.3）。')}, SRC7)
P('P02390-01', '0 0 0 0 0', 'Tests ordinary: the kgosi ruled the Yei and Mbukushu through the kgotla and headmen; no revolt or broken succession recorded.',
  '五项皆属一般：首领经议事会与头人治耶伊与姆布库舒人；未见叛乱或继位断裂。', {
  'soc': NOSHR('Yei and Mbukushu subjects held as serfs are named; no share bound is recorded (G9.1, G9.3).', '写明耶伊与姆布库舒臣民为农奴；未见受缚之比例（G9.1、G9.3）。')}, SRC7)
# ---- West Africa
P('P00542-11', '0 0 0 0 0', 'Tests ordinary: the oba ruled through the palace societies and town chiefs; the conquest of 1897 ends the phase.',
  '五项皆属一般：国王经宫廷诸会与城镇首领而治；1897年之征服终结本阶段。')
P('P00866-06', '- 0 0 - 0', 'Order weak: the tondjon leaders made and unmade faamas; Succession weak: faamas in rapid succession, Torokoro Mari executed.',
  '秩序为弱：通琼首领废立法阿马；更替为弱：法阿马更迭频仍，托罗科罗·马里被处决。', {
  'mil': ENDM("Umar's conquest (1861) ends the phase; Massala Demba warred on Kaarta: graded on most of its years (G4.1).", '乌马尔之征服（1861年）终结本阶段；马萨拉·登巴攻卡尔塔：按多数年份评定（G4.1）。'),
  'tech': GUNS,
  'soc': SHR('About a third of the people of the Western Sudan states were enslaved (enwiki); the tondjon were slave soldiers (G9.1).', '西苏丹诸国约三分之一人口为奴（英文维基）；通琼为奴隶兵（G9.1）。')}, SRC7)
P('P00922-05', '0 + + 0 0', "Administration: emirs turbaned and visited, tribute sent to Sokoto; Law: qadis' courts under sharia; Hadejia's revolt (1851) defied the caliph.",
  '行政：埃米尔受冠受巡，贡赋送索科托；法令：卡迪依伊斯兰法审判；哈德贾之叛（1851年）抗命。', {
  'cult': ('B', "Nana Asma'u's verse and schools were read across Hausaland: a regional centre of learning, not level with the era's leaders.", '娜娜·阿斯玛乌之诗与学校通行于豪萨地区：区域学术中心，未及当世领先者。', 'D3', 'level'),
  'tech': SUD,
  'soc': ('D', "Slaves were a quarter to a half of the caliphate's people (Lovejoy), as in 1817-1837 (G9.1).", '奴隶占哈里发国人口四分之一至一半（洛夫乔伊），同1817—1837年（G9.1）。', 'D7', 'sokD')}, SRCL)
P('P01009-01', '0 0 0 0 0', "Tests ordinary: Umar ruled through talibé governors and qadis; Ba Lobbo's rising (1863) came at the end.",
  '五项皆属一般：乌马尔经门徒总督与卡迪而治；巴·洛博之起事（1863年）在末。', {
  'mil': PEER("Conquered Kaarta, Ségou and Massina in a decade: first among West African powers, not level with the era's leaders.", '十年间征服卡尔塔、塞古与马西纳：西非诸强之首，未及当世领先者。'),
  'tech': GUNS,
  'soc': SHR('About a third of the people of the Western Sudan states were enslaved (enwiki); the jihad took captives by the thousand (G9.1).', '西苏丹诸国约三分之一人口为奴（英文维基）；圣战掳人以千计（G9.1）。')}, SRC7)
P('P02281-02', '0 0 0 + +', "Succession: titles passed by promotion in the chiefs' lines without war; Integration: ajele residents over the subject towns.",
  '更替：头衔依首领系列晋升而无战事；整合：派驻常驻官治属镇。', {
  'mil': PEER('Destroyed Ijaye (1862) and led the Yoruba wars: first among its neighbours.', '毁伊贾耶（1862年），主导约鲁巴诸战：称雄邻近。'),
  'tech': ARMS("Gun repair and smelting served the war chiefs: arms are Military (G3.1); the ordinary toolkit of its age.", '修枪与冶炼服务于军事首领：兵器属军事（G3.1）；当世通行技术。'),
  'soc': SHR("About a third of the Yoruba were enslaved (enwiki, after Lovejoy); captives worked the war chiefs' farms (G9.1).", '约三分之一约鲁巴人为奴（英文维基，据洛夫乔伊）；俘虏耕作军事首领之田（G9.1）。')}, SRC7)
P('P02288-04', '0 0 0 - 0', 'Succession weak: two regencies and short reigns; the other tests ordinary: C (G8.3).',
  '更替为弱：两度摄政，在位短促；余项一般：C（G8.3）。', {
  'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); captives and refugees of the Ibadan wars (G9.1).', '约三分之一约鲁巴人为奴（英文维基，据洛夫乔伊）；伊巴丹诸战之俘虏与难民（G9.1）。')}, SRC7)
P('P02289-04', '- 0 0 - 0', 'Order weak: the civil wars of 1845-1872 and the capital moved three times; Succession weak: rapid changes of ruler.',
  '秩序为弱：1845—1872年内战，三迁都城；更替为弱：统治者更迭频仍。', {
  'mil': CIV('The civil wars are read under Governance (G3.1); no outside invader is named.', '内战于治理中判读（G3.1）；未写明外敌。'),
  'soc': SHR("About a third of the Yoruba were enslaved (enwiki, after Lovejoy); Ondo's chiefs turned their wealth into slaves (G9.1).", '约三分之一约鲁巴人为奴（英文维基，据洛夫乔伊）；翁多诸首领以财蓄奴（G9.1）。')}, SRC7)
P('P02298-04', '- 0 0 - 0', "Order weak: the Manilla and Anna Pepple houses at war; Succession weak: a consul's regency and King William deposed and restored.",
  '秩序为弱：马尼拉与安娜·佩普尔两家相战；更替为弱：领事摄政，威廉王废而复立。', {
  'soc': SHR('At least half the people of the lower Niger were enslaved (enwiki, after Lovejoy); slaves filled the canoe houses (G9.1).', '下尼日尔至少半数人口为奴（英文维基，据洛夫乔伊）；奴隶充实独木舟家族（G9.1）。')}, SRC7)
P('P02299-03', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): Karibo reigned long over the canoe houses of Elem Kalabari.',
  '证据有限；五项无从判读（G5）：卡里博长期治埃莱姆卡拉巴里之独木舟家族。', {
  'soc': SHR('At least half the people of the lower Niger were enslaved (enwiki, after Lovejoy); canoe houses absorbed them (G9.1).', '下尼日尔至少半数人口为奴（英文维基，据洛夫乔伊）；独木舟家族吸纳之（G9.1）。')}, SRC7)
P('P02300-03', '0 0 0 0 0', 'Tests ordinary: twin kings at Nembe and Twon-Brass shared rule without a break.',
  '五项皆属一般：内姆贝与特翁—布拉斯之双王共治未断。', {
  'soc': SHR('At least half the people of the lower Niger were enslaved (enwiki, after Lovejoy); house slaves manned the oil canoes (G9.1).', '下尼日尔至少半数人口为奴（英文维基，据洛夫乔伊）；家奴操油船（G9.1）。')}, SRC7)
P('P02303-04', '0 0 + 0 0', "Law: the traders' Court of Equity (1856) and the Ekpe laws; the other tests ordinary: one strong test (G8.3).",
  '法令：商人衡平法庭（1856年）与埃克佩之法；余项一般：仅一项为强（G8.3）。', {
  'soc': NOSHR('House slavery and the slave trade are named; Old Calabar lies outside the lower Niger and no share is recorded (G9.3).', '写明家奴与奴隶贸易；老卡拉巴尔不在下尼日尔，未见比例（G9.3）。')}, SRC7)
P('P02304-02', '0 0 + 0 0', "Law: Eyo Honesty II's Ekpe laws against twin killing and sacrifice; the other tests ordinary: one strong test (G8.3).",
  '法令：埃约·奥内斯蒂二世以埃克佩之法禁杀双胞胎与人祭；余项一般：仅一项为强（G8.3）。', {
  'econ': ONE('B', 'Eyo Honesty II, the richest trader of Calabar, sold palm oil to the British: one export, B at most (S416 D5).', '埃约·奥内斯蒂二世为卡拉巴尔首富，向英国售棕榈油：单一出口，至多B（S416 D5）。'),
  'cult': ('C', 'Inviting the Presbyterian mission (1846) is policy, not a work (G10); Ekpe in the common Calabar forms.', '邀长老会传教团（1846年）属政策，非作品（G10）；埃克佩循卡拉巴尔通行之式。', 'D3', 'lab'),
  'soc': REF('Ending twin killing and human sacrifice is a reform, not a livelihood fact of most people; house slavery named (G9.3).', '废杀双胞胎与人祭属改革，非多数人之生计事实；写明家奴（G9.3）。')}, SRC7)
P('P02305-01', '0 0 0 0 0', 'Tests ordinary: the malam house ruled the hill peoples from the Kabara hills; no revolt or broken succession recorded.',
  '五项皆属一般：学者世家自卡巴拉山治诸山民；未见叛乱或继位断裂。', {
  'soc': SHR('Slaves were a quarter to a half of the people of Hausaland (Lovejoy); Ningi raided Kano and Bauchi for captives (G9.1).', '豪萨地区四分之一至一半人口为奴（洛夫乔伊）；宁吉劫卡诺与包奇为俘（G9.1）。')}, ('lovejoy_sokoto_slavery',))
P('P02306-01', '0 0 0 0 0', 'Tests ordinary: Buhari ruled Hadejia by force after killing Ahmadu; no revolt inside it recorded.',
  '五项皆属一般：布哈里杀艾哈迈杜后以力治哈德贾；境内未见叛乱。', {
  'mil': PEER("Defeated the caliph's armies (1853) and raided Kano and Katagum: hegemony among its neighbours.", '败哈里发之军（1853年），劫卡诺与卡塔古姆：称雄邻近。'),
  'soc': SHR('Slaves were a quarter to a half of the people of Hausaland (Lovejoy); Buhari sold captives taken in his raids (G9.1).', '豪萨地区四分之一至一半人口为奴（洛夫乔伊）；布哈里售劫掠所得之俘（G9.1）。')}, ('lovejoy_sokoto_slavery',))
# ---- Caribbean and Central America
P('P01004-01', '0 0 - 0 0', "Law weak: the persecution and executions of the mulatto opposition; Order held until Geffrard's revolution ended the phase (G8.3).",
  '法令为弱：迫害并处决混血反对派；秩序维持至热弗拉尔革命终结本阶段（G8.3）。', {
  'mil': ('C', 'The invasions of the east (1849, 1855-1856) failed, but no Haitian land was lost: not overrun (§4.2).', '东征（1849、1855—1856年）失败，然海地未失地：未被侵夺（§4.2）。', 'D1', 'fail'),
  'soc': VDL("Life expectancy in the world's bottom fifth (20th pct, V-Dem); the coffee monopoly bore on the peasants (G9).", '预期寿命居世界末五分之一（第20百分位，V-Dem）；咖啡专营压在农民身上（G9）。')}, VD)
P('P00986-07', '- 0 0 - 0', 'Order weak: León and Granada at war and Malespín\'s siege (1844-1845); Succession weak: supreme directors set up and deposed by arms.',
  '秩序为弱：莱昂与格拉纳达相战，马莱斯平围城（1844—1845年）；更替为弱：最高执政以兵力立废。', {
  'mil': OVR("Malespín's Salvadoran-Honduran army besieged León and Britain seized San Juan del Norte (1848) (§4.2 D: powers named).", '马莱斯平之萨尔瓦多—洪都拉斯军围莱昂，英国夺圣胡安德尔诺特（1848年）（§4.2 D：写明其国）。'),
  'tech': ROADS,
  'soc': VDL("Life expectancy in the world's bottom fifth (2nd pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第2百分位，V-Dem）（G9）。')}, VD)
P('P00986-08', '- 0 0 - -', 'Order weak: the National War; Succession weak: Walker usurped the presidency; Integration weak: rival governments at León and Granada.',
  '秩序为弱：国民战争；更替为弱：沃克篡夺总统；整合为弱：莱昂与格拉纳达对立政府。', {
  'mil': OVR("Walker's filibusters took Granada and ruled (1855-1857) (§4.2 D: the invader named).", '沃克之冒险军取格拉纳达并执政（1855—1857年）（§4.2 D：写明侵略者）。'),
  'soc': VDL("Life expectancy in the world's bottom fifth (2nd pct, V-Dem); war and cholera (1856); Walker's slave decree unenforced (G9).", '预期寿命居世界末五分之一（第2百分位，V-Dem）；战争与霍乱（1856年）；奴隶令未行（G9）。')}, VD)
P('P00991-07', '- 0 0 - 0', 'Order weak: coups and civil wars; Succession weak: presidents set up by Guatemala or by arms, rival governments in 1871-1876.',
  '秩序为弱：政变与内战；更替为弱：总统由危地马拉或兵力所立，1871—1876年对立政府。', {
  'mil': OVR("Guatemala overthrew Cabañas (1855) and Walker's filibusters landed at Trujillo (1860) (§4.2 D: powers named).", '危地马拉推翻卡瓦尼亚斯（1855年），沃克冒险军登陆特鲁希略（1860年）（§4.2 D：写明）。'),
  'tech': ROADS})
P('P00994-02', '- - 0 - -', 'Order weak: Mérida against Campeche, then the Caste War; Administration weak: the government fled to the coast; Integration weak: the east lost.',
  '秩序为弱：梅里达对坎佩切，继以种姓战争；行政为弱：政府逃往沿海；整合为弱：失东部。', {
  'mil': CIV('The Caste War was a rising of its own Maya people, read under Governance (G3.1); no outside invader.', '种姓战争为本国玛雅人之起事，于治理中判读（G3.1）；无外敌。')})
P('P00995-06', '- 0 0 - 0', 'Order weak: coups and the wars with Guatemala; Succession weak: Barrios overthrown by Carrera (1863) and presidents forced out.',
  '秩序为弱：政变与对危地马拉之战；更替为弱：巴里奥斯为卡雷拉所推翻（1863年），总统屡被逐。', {
  'mil': OVR("Carrera's Guatemalans won at La Arada (1851) and took San Salvador (1863) (§4.2 D: the power named).", '卡雷拉之危地马拉军胜于拉阿拉达（1851年），取圣萨尔瓦多（1863年）（§4.2 D：写明其国）。'),
  'tech': ROADS,
  'soc': VDL("Life expectancy in the world's bottom fifth (15th pct, V-Dem); the earthquake of 1854 (G9).", '预期寿命居世界末五分之一（第15百分位，V-Dem）；1854年地震（G9）。')}, VD)
P('P00999-16', '- 0 0 0 0', 'Order weak: the Revolution of Ayutla held the south from 1854; the other tests ordinary: C at most (G8.3).',
  '秩序为弱：阿尤特拉革命自1854年据南方；余项一般：至多C（G8.3）。', {
  'soc': VDL("Life expectancy in the world's bottom fifth (11th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第11百分位，V-Dem）（G9）。')}, VD)
P('P02457-01', '0 0 0 - 0', 'Succession weak: years without an overall leader (1853-1856); the generals of the Cross otherwise ordinary: C (G8.3).',
  '更替为弱：1853—1856年无统一领袖；十字架诸将领余项一般：C（G8.3）。', {
  'econ': NOB('Maize farming and raids in the forest; no breakdown inside the phase is recorded (§4.1 D).', '林中玉米农耕与劫掠；未见阶段内之崩坏（§4.1 D）。'),
  'tech': RECV,
  'soc': NOSHR('Captives from Yucatán were made to work for the generals; no share in bondage recorded (G9.3).', '尤卡坦俘虏为诸将领服役；未见依附比例（G9.3）。')})
P('P02457-02', '0 0 0 - 0', 'Succession weak: Zapata\'s coup and death (1863-1864); the other tests ordinary: C (G8.3).',
  '更替为弱：萨帕塔之政变与身死（1863—1864年）；余项一般：C（G8.3）。', {
  'tech': ('C', 'Arms, iron tools and cloth bought in Belize and used as others used them: the ordinary toolkit of its age.', '于伯利兹购得兵器、铁器与布匹，使用如常：当世通行技术。', 'D4', 'recv'),
  'soc': NOSHR('White and mestizo captives worked for the Cross; no share in bondage recorded (G9.3).', '白人与混血俘虏为十字架服役；未见依附比例（G9.3）。')})
# ---- North America
P('P00895-10', '0 0 + + 0', 'Law: federal courts and the common law; Succession: elections held by rule to 1860; Order ordinary: Bleeding Kansas; secession ends the phase.',
  '法令：联邦法院与普通法；更替：至1860年依制选举；秩序一般：堪萨斯流血冲突；分离终结本阶段。', {
  'econ': ('A', 'Railways, California gold and the reaper; income per head 98th pct (V-Dem), with Britain among the leaders (A test).', '铁路、加州黄金与收割机；人均收入第98百分位（V-Dem），与英国同居领先（A的检验）。', 'D2', 'cmpE'),
  'tech': ('A', "McCormick's reaper, Colt's revolver, Singer's sewing machine and Otis's elevator: with Britain at the frontier (A test).", '麦考密克收割机、柯尔特左轮、胜家缝纫机与奥的斯电梯：与英国同居前沿（A的检验）。', 'D4', 'cmp'),
  'soc': ('C', 'About an eighth enslaved (3.2 of 23.2 million, 1850); free schools reached only the free states (G9.1, G9.3).', '约八分之一为奴（1850年2,320万中320万）；公立学校仅及自由州（G9.1、G9.3）。', 'D6', 'usC')}, ('us_census_1850_1860', 'vdem_v16'))
P('P00895-11', '', '', '', {
  'econ': ('A', 'Northern industry outproduced the South, with greenbacks and national banks; income per head 98th pct (V-Dem) (A test).', '北方工业产量远超南方，发行绿背纸币，设国家银行；人均收入第98百分位（V-Dem）（A的检验）。', 'D2', 'cmpE'),
  'mil': ('A', 'Raised two million soldiers with ironclads and railway logistics: with Britain and France among the leading powers (A test).', '募兵二百万，铁甲舰与铁路后勤：与英法同居领先强国（A的检验）。', 'D1', 'cmp'),
  'tech': ('A', 'Machine tools and mass production, the railway and telegraph networks and the Pullman car (1864): with Britain at the frontier (A test).', '机床与大量生产、铁路与电报网及普尔曼卧车（1864年）：与英国同居前沿（A的检验）。', 'D4', 'cmp')}, ('vdem_v16',))
P('P01020-04', '0 + 0 0 -', "Administration: the first American conscription (1862) and the tax in kind; Integration weak: unionist east Tennessee and the governors' state rights.",
  '行政：美洲首次征兵（1862年）与实物税；整合为弱：田纳西东部之联邦派与诸州长之州权。', {
  'tech': ARMS('The submarine Hunley and the ironclad Virginia are Military (G3.1): the ordinary toolkit of its age.', '亨利号潜艇与弗吉尼亚号铁甲舰属军事（G3.1）：当世通行技术。'),
  'soc': ('D', 'About two-fifths of its 9.1 million people were slaves at the census of 1860 (3.5-3.7 million) (G9.1).', '1860年普查时910万人中约五分之二为奴（350万至370万）（G9.1）。', 'D7', 'csaD')}, ('csa_census_1860',))
# ---- South America
P('P00959-09', '', '', '', {
  'mil': PEER('Beat the Peru-Bolivian Confederation at Yungay (1839): first on the Pacific coast, not a world power.', '于永盖败秘鲁—玻利维亚邦联（1839年）：太平洋沿岸之首，非世界强国。')})
P('P00964-03', '', '', '', {
  'mil': PEER('Won the Platine War (1852) and, with Argentina and Uruguay, the Paraguayan War: first in South America.', '胜于拉普拉塔战争（1852年），并偕阿根廷与乌拉圭胜巴拉圭战争：南美之首。'),
  'soc': ('D', 'Slaves fell from about three in ten (1819) to 15.2 % at the census of 1872 (1,510,806 of 9,930,478) (G9.1).', '奴隶自约十分之三（1819年）降至1872年普查之15.2%（151万／993万）（G9.1）。', 'D7', 'brD2')}, ('brazil_census_1872', 'brazil_census_1819'))
P('P00971-07', '- 0 0 - -', "Order weak: the Guerra Grande; Succession weak: the Defence and the Cerrito each claimed the presidency; Integration weak: the interior under Oribe.",
  '秩序为弱：大战争；更替为弱：防卫政府与塞里托政府各称总统；整合为弱：内地归奥里韦。', {
  'mil': PAT("Rosas's Argentine troops under Oribe besieged Montevideo nine years; France, Britain and Brazil kept the Defence (§4.2 D: patrons named).", '罗萨斯之阿根廷军随奥里韦围蒙得维的亚九年；英法与巴西维持防卫政府（§4.2 D：写明庇护者）。'),
  'soc': REF('Slavery was abolished (1842-1846) by both sides to raise soldiers: a reform; the siege filled the phase (G9.3).', '双方为募兵而废奴（1842—1846年）：属改革；围城贯穿本阶段（G9.3）。')})
P('P00971-08', '- 0 0 - 0', 'Order weak: the coup of 1853, the Quinteros rising (1858) and Flores\'s crusade; Succession weak: presidents forced out by arms.',
  '秩序为弱：1853年政变、金特罗斯起事（1858年）与弗洛雷斯之远征；更替为弱：总统屡为兵力所逐。', {
  'mil': PAT('A Brazilian division kept the government (1854-1856) and Brazil intervened again at the end (§4.2 D: patron named).', '巴西师团维持政府（1854—1856年），末年巴西再度干预（§4.2 D：写明庇护者）。')})
P('P00975-06', '0 0 0 - 0', "Succession weak: Urbina's coup (1851) and governments set up by the army; the other tests ordinary: C (G8.3).",
  '更替为弱：乌尔维纳之政变（1851年）与军队所立之政府；余项一般：C（G8.3）。', {
  'econ': VDE("Cacao exports and slow growth; income per head in the world's bottom fifth (19th pct, V-Dem).", '可可出口，增长迟缓；人均收入居世界末五分之一（第19百分位，V-Dem）。'),
  'mil': CIV("Civil wars are read under Governance (G3.1); Peru's blockade came only at the end (1858-1859).", '内战于治理中判读（G3.1）；秘鲁之封锁至末年方至（1858—1859年）。'),
  'soc': REF('Slavery (1851) and Indian tribute (1857) abolished: reforms late in the phase, not a livelihood fact of most years (G9.3).', '废奴（1851年）与废印第安人头税（1857年）：阶段后期之改革，非多数年份之生计事实（G9.3）。')}, VD)
P('P00989-08', '- 0 0 - 0', 'Order weak: some forty risings against Belzu; Succession weak: power taken by revolt (1848) and kept by force.',
  '秩序为弱：反贝尔苏之起事约四十次；更替为弱：以叛乱夺权（1848年），以武力维持。')
P('P00989-09', '0 + 0 0 0', "Administration: Linares's fiscal and administrative reforms; the other tests ordinary; deposed by his ministers at the end (G8.3).",
  '行政：利纳雷斯之财政与行政改革；余项一般；末年为其阁员所废（G8.3）。')
P('P00992-08', '0 + + - 0', 'Administration: the first national budget (1846) and guano revenue; Law: the Civil Code (1852); Succession weak: Echenique overthrown (1855).',
  '行政：首部国家预算（1846年）与鸟粪税入；法令：民法典（1852年）；更替为弱：埃切尼克被推翻。', {
  'tech': ('B', 'The Lima-Callao railway (1851), among the first in South America, and the steam navy: early mastery (§4.4 B).', '利马—卡亚俄铁路（1851年），南美最早者之一，及蒸汽海军：率先掌握（§4.4 B）。', 'D4', 'fact'),
  'soc': REF('Slavery and Indian tribute abolished (1854): reforms in mid-phase; life expectancy 74th pct (V-Dem) (G9.3).', '废奴与废印第安人头税（1854年）：阶段中期之改革；预期寿命第74百分位（V-Dem）（G9.3）。')}, VD)
P('P02422-01', '0 0 0 0 +', 'Integration: Calfucurá held the caciques of the pampas in one confederation; the other tests ordinary: one strong test (G8.3).',
  '整合：卡尔夫库拉联合潘帕斯诸酋为一邦联；余项一般：仅一项为强（G8.3）。', {
  'tech': RECV})
P('P02423-01', '0 0 0 0 0', "Tests ordinary: the principal cacique ruled with parliaments of the caciques; succession stayed in Painé's line.",
  '五项皆属一般：主酋与诸酋议会共治；继位不出派内之系。', {
  'tech': ('C', 'Horses, bought firearms and silverwork used as others used them: the ordinary toolkit of its age.', '马匹、购入之火器与银器，使用如常：当世通行技术。', 'D4', 'recv')})
# ---- Asia
P('P00831-10', '- 0 0 0 -', 'Order weak: the Taiping held the south-east and the Nian the north; Integration weak: provinces under the regional militia armies.',
  '秩序为弱：太平天国据东南，捻军扰北方；整合为弱：诸省落入地方团练之手。', {
  'econ': VDE("The lower Yangtze devastated by war; income per head in the world's bottom fifth (3rd pct, V-Dem).", '长江下游为战火所毁；人均收入居世界末五分之一（第3百分位，V-Dem）。'),
  'mil': OVR('Britain and France took Beijing (1860) and Russia took Outer Manchuria (§4.2 D: powers named).', '英法占北京（1860年），俄取外东北（§4.2 D：写明其国）。'),
  'soc': VDL("Life expectancy in the world's bottom fifth (17th pct, V-Dem); the Taiping and Nian wars killed millions (G9, G9.2).", '预期寿命居世界末五分之一（第17百分位，V-Dem）；太平天国与捻军之战死者数百万（G9.2）。')}, VD)
P('P01761-02', '0 0 0 0 0', 'Tests ordinary: the mir ruled through the wazir and village headmen; no revolt or broken succession recorded.',
  '五项皆属一般：米尔经大臣与村头人而治；未见叛乱或继位断裂。', {
  'cult': ('C', 'Limited evidence; an oral Burushaski tradition and Ismaili practice; no work of note (G5).', '证据有限；布鲁沙斯基语口传与伊斯玛仪派信仰；无著名作品（G5）。', 'D3', 'oral'),
  'soc': ('C', 'Slave raiding and the sale of captives are named; no share in bondage or toll of a tenth recorded (G9.3).', '写明劫奴与售俘；未见依附比例或十分之一之死亡（G9.3）。', 'D8', 'chit')})
P('P01763-01', '0 + 0 0 0', "Administration: a treasury, a small standing force and qazis under the jirga's king; one strong test (G8.3).",
  '行政：部落会议所立之王有府库、小股常备军与卡迪；仅一项为强（G8.3）。', {
  'cult': ('C', 'Limited evidence; Pashto oral poetry and the Akhund of Swat\'s teaching in the common forms (G5).', '证据有限；普什图口传诗歌与斯瓦特阿洪之教，循通行之式（G5）。', 'D3', 'oral')})
P('P00899-06', '', '', '', {
  'econ': ONE('B', 'Rice exports boomed after the Bowring Treaty (1855): one export; income per head 35th pct (V-Dem).', '鲍林条约（1855年）后稻米出口大增：单一出口；人均收入第35百分位（V-Dem）。'),
  'tech': ('C', 'Printing presses, steamships and Western buildings were received and used as elsewhere (G3.1): the ordinary toolkit of its age.', '印刷机、轮船与西式建筑得自外国，使用如常（G3.1）：当世通行技术。', 'D4', 'adopt'),
  'soc': ('D', 'Bowring (1855) judged over a third of Siamese slaves, mostly debt bondsmen; Grabowsky up to a quarter (G9.1).', '鲍林（1855年）谓逾三分之一暹罗人为奴，多为债奴；格拉博夫斯基估至四分之一（G9.1）。', 'D7', 'siamD')}, ('siam_slavery', 'vdem_v16'))
P('P01631-06', '0 0 0 - 0', 'Succession weak: long vacancies of the arung matowa; the council of the three limbs otherwise ordinary: C (G8.3).',
  '更替为弱：阿隆马托瓦长期空缺；三肢议会余项一般：C（G8.3）。', {
  'econ': ('B', 'Wajo merchant colonies traded across the islands from Singapore to Sumbawa: trade above the ordinary (§4.1 B).', '瓦乔商人聚落之贸易遍及诸岛，自新加坡至松巴哇：贸易高于一般（§4.1 B）。', 'D14', 'reg'),
  'tech': ('C', 'Wet-rice irrigation, iron and boats' + TK, '水稻灌溉、铁器与舟船' + TKZ, 'D14', 'reg')})
P('P00621-12', '0 0 + 0 -', 'Law: the Tanzimat codes, nizamiye courts and the Mecelle; Integration weak: Serbia and the Principalities autonomous, territory 60 % (V-Dem); capacity 37th pct.',
  '法令：坦齐马特法典、世俗法院与民法典；整合为弱：塞尔维亚与两公国自治，实控60%；能力第37百分位。', {
  'econ': ('B', 'Free trade under the treaty of 1838, the first railways (1856) and the Galata banks; income 55th pct (V-Dem).', '1838年条约下之自由贸易、首批铁路（1856年）与加拉塔银行；人均收入第55百分位（V-Dem）。', 'D13', 'rungE9'),
  'mil': ('B', 'Held the Danube and Kars beside Britain and France in the Crimean War (1853-1856): a regional power.', '克里米亚战争（1853—1856年）中偕英法守多瑙河与卡尔斯：区域强国。', 'D13', 'rungE9'),
  'cult': ('B', "The first private Turkish newspapers (1860), Şinasi's play and Namık Kemal: new forms taken up across Ottoman lands.", '首批私营土耳其文报纸（1860年）、希纳西之剧作与纳米克·凯末尔：新形式通行于奥斯曼各地。', 'D13', 'rungE9'),
  'tech': ('B', 'The telegraph (1855), steam navigation and the Tophane works: early mastery of techniques made elsewhere (§4.4 B).', '电报（1855年）、蒸汽航运与托普哈内工场：率先掌握他处之技术（§4.4 B）。', 'D13', 'rungE9'),
  'soc': ('B', 'State rüşdiye schools spread from 1847 and the Land Code (1858) secured peasant title; life expectancy 71st pct (V-Dem).', '1847年起官办中学推广，1858年土地法保障农民产权；预期寿命第71百分位（V-Dem）。', 'D13', 'rungE9')}, VD)
P('P01015-01', '- 0 0 - 0', "Order weak: Thuwaini murdered (1866) and Azzan bin Qais's rising; Succession weak: rulers set up by force (1866-1871).",
  '秩序为弱：苏韦尼遇弑（1866年）与阿赞起事；更替为弱：统治者以武力立（1866—1871年）。', {
  'mil': CIV("Azzan bin Qais's imamate took Muscat (1868) in a civil war, read under Governance (G3.1).", '阿赞·本·盖斯之伊玛目国于内战中取马斯喀特（1868年），于治理中判读（G3.1）。')})
P('P01414-03', '- 0 0 - 0', "Order weak: Muhammad bin Khalifa's war with his kin and the Qatari war (1867-1868); Succession weak: rulers deposed by force (1868-1869).",
  '秩序为弱：族内之战与卡塔尔之战（1867—68年）；更替为弱：以武力废立（1868—69年）。', {
  'mil': PAT('Paid zakat to Faisal of Najd from 1851 and was bound by the British truce of 1861 (§4.2 D: patrons named).', '1851年起向纳季德之费萨尔纳天课，1861年受英国停战约束缚（§4.2 D：写明庇护者）。')})
P('P01990-02', '0 0 0 0 -', 'Integration weak: Ras al-Khaimah broke away (1869); the other tests ordinary: C (G8.3).',
  '整合为弱：哈伊马角分离（1869年）；余项一般：C（G8.3）。', {
  'mil': MILC('A small tribal force; the maritime truces bound its fleet, but no land was lost and no protector kept it (S427 D5).', '小股部落武力；海上停战约束其舰船，然未失地，亦无保护者维持（S427 D5）。')})
P('P01993-01', '0 0 0 0 0', 'Tests ordinary: the Al Nuaimi sheikhs ruled with the tribal chiefs; no revolt or broken succession recorded.',
  '五项皆属一般：努艾米家族谢赫与部落首领共治；未见叛乱或继位断裂。', {
  'mil': MILC('A small tribal force; the truces of 1820 and 1853 bound the sea, not the land, and no war was lost (S427 D5).', '小股部落武力；1820与1853年之约束于海而不及陆，未见战败（S427 D5）。')})
P('P01994-01', '0 0 0 0 0', 'Tests ordinary: the Al Maktoum sheikhs succeeded one another without a break; the creek town grew under them.',
  '五项皆属一般：马克图姆家族谢赫相继未断；溪港于其治下成长。', {
  'mil': MILC('A small tribal force; it held its secession from Abu Dhabi and no war or protector is recorded (S427 D5).', '小股部落武力；守其自阿布扎比之分离，未见战事或保护者（S427 D5）。')})
# ---- Europe
P('P00659-15', '0 + + 0 0', 'Administration: the ministries and a trained bureaucracy; Law: the constitution of 1831 and the courts; the May Uprising (1849) put down.',
  '行政：各部与训练有素之官僚；法令：1831年宪法与法院；五月起义（1849年）被平定。', {
  'econ': ('B', 'Chemnitz textiles and machine-building and the Leipzig fairs: the leading industrial state of Germany (S427 D4).', '开姆尼茨纺织与机器制造及莱比锡博览会：德意志首要工业邦（S427 D4）。', 'D2', 'saxE'),
  'cult': ('A', "Leipzig's conservatory (1843) and publishers, Wagner and Schumann at Dresden: with Paris and Vienna, the music centres (A test).", '莱比锡音乐学院（1843年）与出版商，瓦格纳与舒曼在德累斯顿：与巴黎、维也纳同为乐都（A的检验）。', 'D3', 'cmp'),
  'tech': ('B', 'The Leipzig-Dresden railway (1839) and Chemnitz machine-building: early mastery, not at the frontier with Britain.', '莱比锡—德累斯顿铁路（1839年）与开姆尼茨机器制造：率先掌握，未及英国之前沿。', 'D4', 'peer'),
  'soc': ('B', 'Compulsory elementary schooling (law of 1835) and the peasant emancipation of 1832 held over the phase (G9.3).', '义务初等教育（1835年法）与1832年农民解放贯穿本阶段（G9.3）。', 'D12', 'sch3')})
P('P00726-14', '+ + 0 0 0', "Order: no revolt after 1851 under the gendarmerie; Administration: Bach's centralised bureaucracy; the loss of Lombardy (1859) is Military.",
  '秩序：1851年后宪兵治下无叛乱；行政：巴赫之中央集权官僚；失伦巴第（1859年）属军事。')
P('P00780-12', '0 + + 0 0', 'Administration: a trained bureaucracy over the provinces; Law: the courts and the constitution of 1850; the regency (1858) by rule.',
  '行政：训练有素之官僚遍及诸省；法令：法院与1850年宪法；摄政（1858年）依制。', {
  'econ': ('B', "Ruhr coal and iron and the Zollverein; income per head 82nd pct (V-Dem), below the top tenth (S427 D4).", '鲁尔煤铁与关税同盟；人均收入第82百分位（V-Dem），未及前十分之一（S427 D4）。', 'D2', 'topE'),
  'tech': ('A', "Krupp's cast steel, Siemens & Halske's telegraph (1847) and Borsig's locomotives: with Britain and France at the frontier (A test).", '克虏伯铸钢、西门子—哈尔斯克电报（1847年）与博尔西希机车：与英法同居前沿（A的检验）。', 'D4', 'cmp'),
  'soc': ('B', 'Compulsory schooling with literacy among the highest in Europe; life expectancy 87th pct (V-Dem) (G9.3).', '义务教育，识字率居欧洲最高之列；预期寿命第87百分位（V-Dem）（G9.3）。', 'D12', 'sch3')}, VD)
P('P00823-07', '0 + + 0 0', 'Administration: the ministries and district governments; Law: the constitution and courts; the war of 1866 is Military.',
  '行政：各部与地区政府；法令：宪法与法院；1866年之战属军事。', {
  'cult': ('B', "Munich's court premieres and galleries under Maximilian II and Ludwig II: one court and city, B at most (G1, v4.4).", '马克西米利安二世与路德维希二世治下慕尼黑宫廷首演与画廊：一廷一城，至多B（G1，v4.4）。', 'D3', 'one'),
  'soc': ('B', 'Compulsory schooling since 1802 reached most children, with the poor-relief law of Maximilian II (G9.3).', '1802年以来之义务教育覆盖多数儿童，并有马克西米利安二世之济贫法（G9.3）。', 'D12', 'sch3')})
P('P00929-04', '0 + + 0 0', "Administration: a capable ministerial bureaucracy; Law: the Badisches Landrecht and the courts; the Prussian occupation (1849-1850) at the start.",
  '行政：能干之部会官僚；法令：《巴登邦法》与法院；普鲁士占领（1849—1850年）在初。', {
  'cult': ('C', "Bunsen's and Kirchhoff's science is credited under Technology (G3.1); letters in the common forms of its age.", '本生与基尔霍夫之科学计入科技（G3.1）；文字循当世通行之式。', 'D3', 'g31')})
P('P01003-01', '+ 0 + + +', 'Order: no civil war after 1848; Law: the federal court and cantonal codes; Succession: the Federal Council elected by rule; Integration: the Sonderbund reconciled.',
  '秩序：1848年后无内战；法令：联邦法院与各州法典；更替：联邦委员会依制选举；整合：诸州和解。', {
  'econ': ('A', 'Railways, banks (Credit Suisse 1856) and watch and textile exports; income 91st pct (V-Dem), with Britain and Belgium (A test).', '铁路、银行（瑞士信贷，1856年）与钟表纺织出口；人均收入第91百分位，与英、比并列（A的检验）。', 'D2', 'cmpE'),
  'soc': ('B', 'Free compulsory primary schooling in the cantons; schooling 100th and life expectancy 85th pct (V-Dem) (G9.3).', '各州免费义务初等教育；受教育年限第100、预期寿命第85百分位（V-Dem）（G9.3）。', 'D12', 'sch3')}, VD)
P('P02024-03', '0 + + 0 0', 'Administration: the naibates, the divan and a treasury; Law: sharia courts of the naibs; the other tests ordinary.',
  '行政：纳伊卜辖区、议会与府库；法令：纳伊卜之伊斯兰法庭；余项一般。', {
  'mil': PEER('Held off Russia for two decades and won at Dargo (1845): a guerrilla state, not level with the era\'s leaders.', '抗俄二十年，胜于达尔戈（1845年）：游击之国，未及当世领先者。'),
  'tech': ARMS('Gunpowder and cannon workshops are Military (G3.1): the ordinary toolkit of its age.', '火药与铸炮工场属军事（G3.1）：当世通行技术。'),
  'soc': ('D', 'Historians estimate Chechnya lost about half its people in the war with Russia, 1840-1859 (G9.2).', '史家估计1840—1859年对俄战争中车臣人口损失约半（G9.2）。', 'D9', 'chechD')}, ('chechnya_war_losses',))
P('P00409-21', '0 + + 0 0', 'Administration: the collegial bureaucracy (capacity 92nd pct); Law: Danske Lov and the courts; the rising in the duchies (1848-1851) put down.',
  '行政：集议制官僚（能力第92百分位）；法令：丹麦法典与法院；公国起事（1848—1851年）平定。', {
  'econ': ('B', 'Grain and cattle exports and the first railway (1847); income per head 90th pct (V-Dem), no breakdown (§4.1 B).', '谷物与牲畜出口及首条铁路（1847年）；人均收入第90百分位（V-Dem），无崩坏（§4.1 B）。', 'D2', 'upE'),
  'cult': ('A', "Andersen, Kierkegaard and Grundtvig's folk high schools, taken up across Scandinavia: with Paris and Germany (A test).", '安徒生、克尔凯郭尔与格隆维之民众高等学校，为斯堪的纳维亚各地所取法：与巴黎、德意志并列（A的检验）。', 'D3', 'cmp'),
  'soc': ('B', 'The school law of 1814 kept schooling general; life expectancy 100th pct (V-Dem) (G9.3).', '1814年学校法使教育普及；预期寿命第100百分位（V-Dem）（G9.3）。', 'D12', 'sch2')}, VD)
P('P00947-01', '+ + + 0 0', "Order: no revolt; Administration: the officials' state over the districts; Law: the Eidsvoll constitution and the courts.",
  '秩序：无叛乱；行政：官员国家治理诸区；法令：埃兹沃尔宪法与法院。', {
  'mil': MILC('A small army of its own in the union with Sweden; no war or patron inside the phase (S427 D5).', '与瑞典联合中自有小股军队；本阶段无战事亦无庇护者（S427 D5）。'),
  'soc': ('B', 'The school acts of 1827 and 1860 kept schooling general; life expectancy the highest recorded in 1850 (FHI) (G9.3).', '1827与1860年学校法使教育普及；1850年预期寿命居世界之首（挪威卫生研究院）（G9.3）。', 'D12', 'nor')}, ('norway_life_1850',))
P('P00317-20', '- 0 0 0 -', "Order weak: Rossi's murder, the pope's flight and the Roman Republic (1848-1849); Integration weak: the Legations held only by Austrian troops.",
  '秩序为弱：罗西遇刺、教皇出奔与罗马共和国（1848—1849年）；整合为弱：使节辖区赖奥军维持。', {
  'mil': PAT('Held by French and Austrian garrisons from 1849 (§4.2 D: patrons named).', '1849年起由法、奥驻军维持（§4.2 D：写明庇护者）。')})
P('P00579-11', '- + + 0 0', "Order weak: the Vicalvarada (1854) and the risings of 1866; Administration: the Guardia Civil (1844) and Mon's tax reform; Law: the Penal Code (1848).",
  '秩序为弱：1854与1866年起事；行政：国民警卫队（1844年）与税改；法令：刑法典（1848）。', {
  'soc': VDL("Life expectancy in the world's bottom fifth (20th pct, V-Dem); cholera in 1854-1855 and 1865 (G9).", '预期寿命居世界末五分之一（第20百分位，V-Dem）；1854—1855与1865年霍乱（G9）。')}, VD)
P('P00788-06', '', '', '', {
  'mil': OVR('Austrian troops occupied it until 1855 (§4.2 D: the power named).', '奥军占领至1855年（§4.2 D：写明其国）。')})
P('P00870-08', '0 + + 0 0', "Administration: Cavour's ministries and finances; Law: the Siccardi laws and the codes; unification (1859-1861) came at the end (G4.1).",
  '行政：加富尔之内阁与财政；法令：西卡尔迪法与诸法典；统一（1859—1861年）在末（G4.1）。', {
  'soc': ('C', 'Civil liberties under the Statuto are political rights, not a livelihood fact (G9); no famine or toll recorded.', '宪章下之公民自由属政治权利，非生计事实（G9）；未见饥荒或死亡记载。', 'D12', 'polr')})
P('P00943-03', '', '', '', {
  'mil': PAT('Austrian garrisons held Parma and Piacenza (§4.2 D: the patron named).', '奥军驻守帕尔马与皮亚琴察（§4.2 D：写明庇护者）。')})
P('P00943-04', '', '', '', {
  'mil': PAT('An Austrian garrison held Piacenza and the duke relied on it (§4.2 D: the patron named).', '奥军驻守皮亚琴察，公爵赖之（§4.2 D：写明庇护者）。')})
P('P00953-06', '0 + + - 0', 'Administration: a salaried bureaucracy built by the Defenders; Law: the Civil Code (1844); Succession weak: Mihailo deposed (1842).',
  '行政：护宪派所建之支薪官僚；法令：民法典（1844年）；更替为弱：米哈伊洛被废（1842年）。', {
  'tech': ('C', 'Iron ploughs, mills and the state printing press in common use (G3.1): the ordinary toolkit of its age.', '铁犁、磨坊与官办印刷通行（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P00956-06', '- 0 0 0 -', 'Order weak: Sicily and Naples lost to the risings and Garibaldi; Integration weak: the provinces went over to Sardinia.',
  '秩序为弱：西西里与那不勒斯失于起事与加里波第；整合为弱：诸省归附撒丁。', {
  'mil': OVR("Garibaldi's Thousand and the Sardinian army overran it (1860-1861) (§4.2 D: the invaders named).", '加里波第之千人军与撒丁军侵夺之（1860—1861年）（§4.2 D：写明侵略者）。')})
P('P00954-01', '0 0 0 0 0', "Tests ordinary: the grand duchy's own administration under its constitutions; William III's coup (1856) did not break the state.",
  '五项皆属一般：大公国依其宪法自行治理；威廉三世之政变（1856年）未致国家断裂。', {
  'mil': PAT('The Prussian federal garrison held the fortress; defence was left to the Confederation (§4.2 D: patron named).', '普鲁士之邦联驻军守要塞；防务委诸邦联（§4.2 D：写明庇护者）。')})
P('P00974-04', '+ + + 0 0', 'Order: no revolt after 1831; Administration: a centralised bureaucracy and the state railways; Law: the constitution and the Napoleonic codes.',
  '秩序：1831年后无叛乱；行政：中央集权官僚与国营铁路；法令：宪法与拿破仑法典。', {
  'econ': ('A', 'The first industrialised economy of the Continent: coal, iron and the railway net; income 95th pct (V-Dem), with Britain (A test).', '欧陆首个工业化经济：煤铁与铁路网；人均收入第95百分位（V-Dem），与英国并列（A的检验）。', 'D2', 'cmpE'),
  'tech': ('A', "The first Continental railway (1835), Cockerill's engine works and the Liège ironworks: with Britain at the frontier (A test).", '欧陆首条铁路（1835年）、科克里尔机器厂与列日铁厂：与英国同居前沿（A的检验）。', 'D4', 'cmp')}, VD)
P('P01001-01', '', '', '', {
  'cult': ('A', "Hugo, Lamartine and Courbet's realism kept Paris the leading centre of European letters and painting (A test).", '雨果、拉马丁与库尔贝之写实主义使巴黎为欧洲文学与绘画之中心（A的检验）。', 'D3', 'cmp'),
  'tech': ('A', "Fizeau's speed of light (1849) and Foucault's pendulum (1851): with Britain at the frontier (A test).", '菲索测光速（1849年）与傅科摆（1851年）：与英国同居前沿（A的检验）。', 'D4', 'cmp'),
  'soc': ('B', 'The Guizot law (1833) put a school in every commune; life expectancy 95th pct (V-Dem) (G9.3).', '基佐法（1833年）使每一市镇设校；预期寿命第95百分位（V-Dem）（G9.3）。', 'D12', 'sch3')}, VD)
P('P01001-02', '0 + - 0 0', 'Administration: the prefects over the departments; Law weak: the mixed commissions deported some 10,000 without trial (1852).',
  '行政：各省省长；法令为弱：混合委员会未经审判流放约一万人（1852年）。', {
  'mil': CIV('The army was used in the coup and against the risings in the provinces, read under Governance (G3.1).', '军队用于政变与镇压外省起事，于治理中判读（G3.1）。'),
  'cult': ('A', "Paris remained the centre of European letters and painting, with Hugo's pamphlets from exile (A test).", '巴黎仍为欧洲文学与绘画之中心，雨果自流亡地发文（A的检验）。', 'D3', 'cmp'),
  'tech': ('A', "Foucault's gyroscope (1852) and Giffard's steam airship (1852): with Britain at the frontier (A test).", '傅科陀螺仪（1852年）与吉法尔蒸汽飞艇（1852年）：与英国同居前沿（A的检验）。', 'D4', 'cmp'),
  'soc': ('B', 'Communal schools under the Guizot law and life expectancy 93rd pct (V-Dem); repression is not graded (G9.3).', '基佐法下之市镇学校，预期寿命第93百分位（V-Dem）；镇压不入评（G9.3）。', 'D12', 'sch3')}, VD)
P('P01008-01', '+ + + 0 0', "Order: no revolt after 1852; Administration: the prefects and Haussmann's works; Law: the codes and the courts.",
  '秩序：1852年后无叛乱；行政：各省省长与奥斯曼之工程；法令：诸法典与法院。', {
  'econ': ('A', 'The Crédit mobilier, the railway boom and Haussmann\'s Paris; income 88th pct (V-Dem), with Britain and Belgium (A test).', '动产信贷银行、铁路热潮与奥斯曼之巴黎；人均收入第88百分位，与英、比并列（A的检验）。', 'D2', 'cmpE'),
  'mil': ('A', 'Won in the Crimea (1856) and at Solferino (1859): with Britain and Russia the leading military powers (A test).', '胜于克里米亚（1856年）与索尔费里诺（1859年）：与英俄同为领先军事强国（A的检验）。', 'D1', 'cmp'),
  'cult': ('A', 'Flaubert, Baudelaire and the Exposition of 1855: Paris the leading centre of European letters and art (A test).', '福楼拜、波德莱尔与1855年博览会：巴黎为欧洲文学与艺术之中心（A的检验）。', 'D3', 'cmp'),
  'tech': ('A', "Pasteur's fermentation (1857), Lenoir's gas engine (1860) and Sainte-Claire Deville's aluminium: with Britain at the frontier (A test).", '巴斯德发酵研究（1857年）、勒努瓦煤气机（1860年）与德维尔之铝：与英国同居前沿（A的检验）。', 'D4', 'cmp'),
  'soc': ('B', 'Communal schools under the Guizot and Falloux laws and rising wages; life expectancy 91st pct (V-Dem) (G9.3).', '基佐法与法卢法下之市镇学校，工资上升；预期寿命第91百分位（V-Dem）（G9.3）。', 'D12', 'sch3')}, VD)
# ---- Oceania
P('P01657-02', '0 - 0 0 0', 'Administration weak: the chiefly titles lapsed as the people died; the king reigned until his deposition at the end (G8.3).',
  '行政为弱：人口死亡致酋长封号废弛；国王在位至末年被废（G8.3）。', {
  'mil': MILC('No force and no war or patron recorded inside the phase (S427 D5).', '无武力；本阶段未见战事或庇护者（S427 D5）。'),
  'tech': IRON,
  'soc': ('D', 'Epidemics cut the people from 1,106 (1856) to 600 (1864) and 397 (1874) (G9.2).', '疫病使人口自1,106（1856年）减至600（1864年）与397（1874年）（G9.2）。', 'D9', 'kosD')}, ('kosrae_population',))
P('P01435-01', '+ 0 + 0 +', 'Order: no war after the unification of 1852; Law: the Code of Vava\'u (1850) and the code of 1862; Integration: all Tonga under one king.',
  '秩序：1852年统一后无战事；法令：瓦瓦乌法典（1850年）与1862年法典；整合：全汤加归于一王。', {
  'tech': ('C', 'Iron tools and Methodist printing in Tongan were received and in common use (G3.1): the ordinary toolkit of its age.', '铁器与卫理公会之汤加文印刷已通行（G3.1）：当世通行技术。', 'D4', 'iron'),
  'soc': REF('The emancipation edict (1862) is a reform in mid-phase; mission schools named without a measure of their reach (G9.3).', '解放敕令（1862年）属阶段中期之改革；写明教会学校而无其覆盖之尺度（G9.3）。')})
P('P01655-03', '0 0 + 0 0', 'Law: the Christian code of 1820; the other tests ordinary; Maupiti seceded only late (1876) (G8.3).',
  '法令：1820年基督教法典；余项一般；莫皮蒂分离已在后期（1876年）（G8.3）。', {
  'mil': MILC('Lost the Mamaia war (1832) but no land; no standing force and no patron until 1888 (S427 D5).', '败于马迈阿战争（1832年）而未失地；至1888年无常备军亦无庇护者（S427 D5）。'),
  'tech': ('C', 'Iron tools and Tahitian printing from the mission were received and in common use (G3.1): the ordinary toolkit of its age.', '铁器与教会之塔希提文印刷已通行（G3.1）：当世通行技术。', 'D4', 'iron')})


# ================================================================ THE REST (118 phases), by rule
REST = {}
Q('P00792-10', '0 0 0 0 0', 'Tests ordinary: a reign of under two years; the coup of 1863 that killed the king ends the phase (G8.1).',
  '五项皆属一般：在位不足两年；1863年弑君之政变终结本阶段（G8.1）。')
Q('P02257-02', '0 0 0 - 0', 'Succession weak: conflicts among claimants (1840-1880); the other tests ordinary: C (G8.3).',
  '更替为弱：诸争位者相争（1840—1880年）；余项一般：C（G8.3）。')
Q('P00993-06', '0 + 0 0 +', 'Administration: regimental towns under appointed izinduna; Integration: Sotho and Shona captives absorbed into the Enhla and Holi ranks.',
  '行政：兵团城镇由委任之因杜纳统辖；整合：索托与绍纳俘虏编入恩赫拉与霍利阶层。')
Q('P02383-03', '0 0 0 0 -', 'Integration weak: the Emigrant Thembu broke away under Cape rule; Joyi\'s regency otherwise ordinary: C (G8.3).',
  '整合为弱：移居之滕布人脱离而归开普治理；乔伊摄政余项一般：C（G8.3）。')
Q('P02384-02', '0 0 0 0 +', "Integration: Faku's sons Ndamase and Mqikela ruled large sections loyal to him; one strong test (G8.3).",
  '整合：法库之子恩达马塞与姆奇凯拉分治大区而效忠于彼；仅一项为强（G8.3）。')
Q('P02386-03', '+ 0 0 0 +', 'Order: internal peace under Moshoeshoe; Integration: refugee chiefdoms held under his sons and the pitso.',
  '秩序：莫舒舒治下境内安宁；整合：难民诸酋由其诸子与民众大会统辖。')
Q('P00661-09', '- 0 0 - 0', 'Order weak: the wars of short reigns; Succession weak: rulers made by Cayor, by Maba and by Amadou Ba.',
  '秩序为弱：短促诸朝之战；更替为弱：统治者由卡约尔、马巴与阿马杜·巴所立。')
Q('P00790-05', '- 0 0 0 -', "Order weak: Alfa Molo's Fula revolt in Firdu; Integration weak: the provinces in revolt with Futa Jallon's help.",
  '秩序为弱：阿尔法·莫洛于菲尔杜之富拉起事；整合为弱：诸省借富塔贾隆之助而叛。')
Q('P00795-09', '- 0 0 - 0', 'Order weak: the Ndiambour revolt and the French invasion; Succession weak: damels installed and deposed by Faidherbe.',
  '秩序为弱：恩迪昂布尔之叛与法军入侵；更替为弱：达梅尔由费代尔布立废。')
Q('P02268-03', '0 0 0 0 0', 'Tests ordinary: Kumba Ndoffene Famak ruled with the lamanes and the Guelowar lineage; recognition by France is not a test (G8).',
  '五项皆属一般：昆巴·恩多费内·法马克与地主及盖洛瓦尔世系共治；法国之承认非检验项（G8）。')
Q('P02269-05', '- 0 0 - 0', "Order weak: the civil war of 1853-1854 and Umar's takeover; Succession weak: a ruler set up by the French (1858).",
  '秩序为弱：1853—1854年内战与乌马尔之接管；更替为弱：法国所立之统治者（1858年）。')
Q('P02280-02', '0 + 0 0 0', 'Administration: the three wings and their councils under the awoamefia; one strong test (G8.3).',
  '行政：三翼及其议会统于国王之下；仅一项为强（G8.3）。')
Q('P02313-02', '0 0 0 - 0', "Succession weak: murders of emirs after Ahmad 'Ayda; the other tests ordinary: C (G8.3).",
  '更替为弱：艾哈迈德·阿伊达之后诸埃米尔遇弑；余项一般：C（G8.3）。')
Q('P02316-03', '- 0 0 0 -', 'Order weak: the Bobo and the vassal towns rose after 1839; Integration weak: the realm split among Watara princes.',
  '秩序为弱：1839年后博博人与属镇起事；整合为弱：国土分于瓦塔拉诸王子。')
Q('P00927-09', '- 0 0 - -', 'Order weak: the piquet risings and coups; Succession weak: four presidents in four years; Integration weak: the east lost (1844).',
  '秩序为弱：皮凯起事与政变；更替为弱：四年四任总统；整合为弱：失东部（1844年）。')
Q('P00998-01', '- 0 0 - 0', 'Order weak: the Cibao revolution (1857-1858) and repeated risings; Succession weak: Santana and Báez took power by arms.',
  '秩序为弱：锡瓦奥革命（1857—1858年）与屡次起事；更替为弱：桑塔纳与巴埃斯以兵力夺权。')
Q('P00999-01', '0 0 0 0 -', 'Integration weak: half the territory lost to the United States (1848) and the Caste War in Yucatán; the other tests ordinary: C (G8.3).',
  '整合为弱：半数领土失于美国（1848年），尤卡坦种姓战争；余项一般：C（G8.3）。')
Q('P00999-02', '- 0 0 - -', "Order weak: the Reform War; Succession weak: rival presidents Juárez and Zuloaga; Integration weak: two governments held separate regions.",
  '秩序为弱：改革战争；更替为弱：华雷斯与苏洛阿加两总统对立；整合为弱：两政府各据一方。')
Q('P00975-07', '- 0 0 - -', 'Order weak: civil war; Succession weak: four rival governments; Integration weak: Guayaquil, Quito, Loja and Cuenca apart.',
  '秩序为弱：内战；更替为弱：四政府对立；整合为弱：瓜亚基尔、基多、洛哈与昆卡各自为政。')
Q('P00989-10', '0 0 - 0 0', 'Law weak: the massacre of political prisoners at Loreto (1861); the other tests ordinary: C (G8.3).',
  '法令为弱：洛雷托屠杀政治犯（1861年）；余项一般：C（G8.3）。')
Q('P01045-11', '- 0 0 - 0', 'Order weak: the civil war of 1860-1862; Succession weak: Mosquera took power by arms and ruled by decree.',
  '秩序为弱：1860—1862年内战；更替为弱：莫斯克拉以兵力夺权，以命令治国。')
Q('P01342-15', '- 0 0 - -', 'Order weak: the Federal War; Succession weak: provisional presidents set up by arms; Integration weak: federalist regions held by the rebels.',
  '秩序为弱：联邦战争；更替为弱：临时总统以兵力立；整合为弱：联邦派地区为叛军所据。')
Q('P00863-03', '- 0 0 - 0', 'Order weak: wars between the Qipchaq and the Sarts; Succession weak: khans deposed by Qipchaq and Kyrgyz chiefs.',
  '秩序为弱：钦察人与萨尔特人相战；更替为弱：可汗为钦察与吉尔吉斯首领所废。')
Q('P00884-05', '0 0 0 - 0', 'Succession weak: rivalry of the brothers Hukumat Khan and Muhammad Husain Khan; the other tests ordinary: C (G8.3).',
  '更替为弱：胡库马特汗与穆罕默德·侯赛因汗兄弟相争；余项一般：C（G8.3）。')
Q('P01800-02', '0 0 0 - 0', "Succession weak: war among the brothers' sons after Kohan Dil's death (1855); the other tests ordinary: C (G8.3).",
  '更替为弱：科罕迪尔死后（1855年）诸侄相争；余项一般：C（G8.3）。')
Q('P01804-03', '- 0 0 - 0', 'Order weak: coups among viziers and princes; Succession weak: rulers set up and killed (1851-1856).',
  '秩序为弱：宰相与王子间之政变；更替为弱：统治者屡立屡杀（1851—1856年）。')
Q('P00816-06', '- 0 0 0 -', 'Order weak: the Chōshū wars and the Boshin War; Integration weak: Satsuma and Chōshū beyond control.',
  '秩序为弱：长州征伐与戊辰战争；整合为弱：萨摩与长州不受控制。')
Q('P01006-03', '- 0 0 - -', 'Order weak: the Tianjing incident and the kings\' feuds; Succession weak: Yang Xiuqing and Wei Changhui killed; Integration weak: Shi Dakai left.',
  '秩序为弱：天京事变与诸王内讧；更替为弱：杨秀清与韦昌辉被杀；整合为弱：石达开出走。')
Q('P00755-08', '0 + 0 0 0', 'Administration: Tuanku Ibrahim restored royal revenue from the pepper rajas; the uleebalang otherwise ruled alone: one strong test (G8.3).',
  '行政：端古易卜拉欣恢复向胡椒诸拉惹征收之王室税入；余则乌勒巴朗自治：仅一项为强（G8.3）。')
Q('P00997-01', '0 0 + 0 0', "Law: Brooke's code (1842) applied with the Malay datu; the Bau rising (1857) put down; one strong test (G8.3).",
  '法令：布鲁克法典（1842年）偕马来拿督施行；鲍镇起事（1857年）被平定；仅一项为强（G8.3）。')
Q('P01397-03', '0 0 0 - -', 'Succession weak: disputed elections of the Yamtuan; Integration weak: the chiefs acting alone; Order held: C (G8.3).',
  '更替为弱：最高统治者之推选屡有争执；整合为弱：诸首领自行其是；秩序维持：C（G8.3）。')
Q('P01639-05', '- 0 0 - -', 'Order weak: the Larut wars of the Chinese societies; Succession weak: disputed sultans; Integration weak: the chiefs beyond control.',
  '秩序为弱：华人会党之拉律战争；更替为弱：苏丹继位之争；整合为弱：诸首领不受控制。')
Q('P00367-19', '- + 0 0 -', 'Order weak: war with the Croats, Serbs and Romanians inside the realm; Administration: the ministries raised an army and money; Integration weak.',
  '秩序为弱：与境内克罗地亚人、塞尔维亚人与罗马尼亚人交战；行政：内阁筹建军队与财源；整合为弱。')
Q('P02060-02', '+ + 0 0 0', 'Order: no revolt after 1831; Administration: the ministries and the state railway; the constitution of 1832 is a form (G8).',
  '秩序：1831年后无叛乱；行政：各部与国营铁路；1832年宪法为形式（G8）。')
Q('P00725-05', '- 0 0 0 0', 'Order weak: the revolution of 1848 drove the duke out for months; Austrian troops restored him; the other tests ordinary: C (G8.3).',
  '秩序为弱：1848年革命逐公爵数月；奥军复立之；余项一般：C（G8.3）。')
Q('P00788-12', '- 0 0 - 0', 'Order weak: the Livorno rising and the republic of 1849; Succession weak: the grand duke fled and was restored by Austrian arms.',
  '秩序为弱：里窝那起事与1849年共和国；更替为弱：大公出奔，赖奥军复位。')
Q('P00870-07', '0 + + 0 0', "Administration: Charles Albert's reforms of 1847; Law: the Albertine codes and courts.",
  '行政：卡洛·阿尔贝托1847年之改革；法令：阿尔贝托诸法典与法院。')
Q('P00956-02', '0 0 - 0 0', 'Law weak: political trials and the imprisonments Gladstone denounced (1851); Order held until 1860: C (G8.3).',
  '法令为弱：政治审判与格莱斯顿所斥之囚禁（1851年）；秩序维持至1860年：C（G8.3）。')
Q('P00956-05', '- 0 0 0 -', 'Order weak: the revolutions of 1848 and the fighting in Naples; Integration weak: Sicily seceded (1848-1849).',
  '秩序为弱：1848年革命与那不勒斯巷战；整合为弱：西西里分离（1848—1849年）。')
Q('P00906-09', '+ + + 0 0', 'Order: no revolt; Administration: the ministries and the Great Māhele land survey (1848); Law: the constitutions and courts.',
  '秩序：无叛乱；行政：各部与大分地之土地测量（1848年）；法令：宪法与法院。')
Q('P01660-01', '0 + + 0 0', "Administration: council, magistrates and police over the Waikato tribes; Law: the king's runanga laws.",
  '行政：议会、治安官与警察治怀卡托诸部；法令：国王议会之法。')

REST_CELLS = {
 # D1: Military D needs an invader or patron named; civil war is Governance
 'P00759-08': {'mil': OVR("Bornu's war (c. 1850) and Fulani raids took its lands and tributaries (§4.2 D: powers named).", '博尔努之战（约1850年）与富拉尼劫掠夺其土地与属邦（§4.2 D：写明其国）。')},
 'P00817-08': {'mil': ENDM("Al-Zubayr's conquest (1874) ends the phase: graded on most of its years (G4.1).", '祖拜尔之征服（1874年）终结本阶段：按多数年份评定（G4.1）。')},
 'P00790-05': {'mil': ENDM('The fall of Kansala (1867) ends the phase; the Fula revolt is civil war (G4.1, G3.1).', '坎萨拉陷落（1867年）终结本阶段；富拉之叛属内战（G4.1、G3.1）。'),
               'soc': SHR('Close to a third of the people of Senegambia were enslaved (enwiki); the nyancho raided the Fula for captives (G9.1).', '塞内冈比亚近三分之一人口为奴（英文维基）；贵族劫富拉人为俘（G9.1）。')},
 'P00795-09': {'mil': PAT('France installed and deposed the damels (1861-1864) and annexed Cayor (§4.2 D: the power named).', '法国立废达梅尔（1861—1864年）并吞卡约尔（§4.2 D：写明其国）。'),
               'soc': SHR('Close to a third of the people of Senegambia were enslaved (enwiki, after Barry and Klein); ceddo raids on the peasants (G9.1).', '塞内冈比亚近三分之一人口为奴（英文维基，据巴里与克莱因）；武士劫掠农民（G9.1）。')},
 'P01000-05': {'mil': MILC('A settler militia fought the interior peoples; no outside invader or patron (S427 D5).', '移民民兵与内地诸族作战；无外敌亦无庇护者（S427 D5）。'),
               'soc': ('C', 'Settler rule over the indigenous majority is a label; no share bound or toll of a tenth; life expectancy 40th pct (V-Dem) (G9).', '移民治土著多数属标签；未见受缚比例或十分之一之死亡；预期寿命第40百分位（V-Dem）（G9）。', 'D10', 'libC')},
 'P01012-01': {'mil': PAT('Saved from the Grebo only by Liberian troops under Roberts, then annexed (1857) (§4.2 D: patron named).', '赖罗伯茨率利比里亚军方免于格雷博人，旋被兼并（1857年）（§4.2 D：写明庇护者）。'),
               'econ': ('C', 'A tiny settlement in want; small or poor is not a breakdown (G2; §4.1 D).', '小聚落困乏；狭小贫穷不等于崩坏（G2；§4.1 D）。', 'D2', 'size')},
 'P00927-09': {'mil': CIV('The east seceded (1844) and the invasions to win it back failed: secession is read under Governance (G3.1).', '东部分离（1844年），收复之征失败：分离于治理中判读（G3.1）。')},
 'P00816-06': {'mil': CIV('The Chōshū and Boshin wars were civil wars, read under Governance (G3.1); Western bombardments struck Chōshū and Satsuma.', '长州征伐与戊辰战争属内战，于治理中判读（G3.1）；西方炮击针对长州与萨摩。')},
 'P00852-07': {'mil': ENDM('Defeated and annexed by Prussia (1866) at the phase\'s end: graded on most of its years (G4.1).', '败于普鲁士并被兼并（1866年）在末：按多数年份评定（G4.1）。')},
 'P00918-04': {'mil': ENDM('Annexed by Prussia without resistance (1866) at the phase\'s end: graded on most of its years (G4.1).', '为普鲁士不战而并（1866年）在末：按多数年份评定（G4.1）。')},
 'P00928-04': {'mil': ENDM('Sided with Austria and was annexed (1866) at the phase\'s end: graded on most of its years (G4.1).', '附奥地利而被兼并（1866年）在末：按多数年份评定（G4.1）。')},
 'P01027-05': {'mil': MILC('A new militia army; no war lost or patron inside the phase (S427 D5).', '新建之民兵军；本阶段无战败亦无庇护者（S427 D5）。'),
               'soc': ('C', 'Clacă labour dues of personally free peasants are a rent, not bondage; no famine or toll of a tenth (G9.1).', '人身自由之农民所负劳役租属地租，非人身依附；未见饥荒或十分之一之死亡（G9.1）。', 'D7', 'robot')},
 'P00906-09': {'mil': ('C', 'The Paulet occupation (1843) lasted five months and was undone by London: graded on most of its years (G4.1).', '保莱特占领（1843年）历五月，为伦敦所撤：按多数年份评定（G4.1）。', 'D1', 'most'),
               'soc': ('D', 'Measles, whooping cough and influenza killed about 10,000 (1848-1849), over a tenth; smallpox 2,500-6,000 more (1853) (G9.2).', '麻疹、百日咳与流感致约一万人死（1848—49年），逾十分之一；1853年天花死数千（G9.2）。', 'D9', 'hawD2')},
 'P01656-02': {'mil': MILC('No force; no war or protector is recorded inside the phase (S427 D5).', '无武力；本阶段未见战事或保护者（S427 D5）。'),
               'soc': ('D', "Disease, forced labour on the mission's stone works and emigration cut the people from 2,124 (1834) to about 500 by 1871 (G9.2).", '疾病、为教会石构服劳役与外迁，使人口自2,124（1834年）降至1871年约500人（G9.2）。', 'D9', 'manD')},
 # D4: arms and received techniques
 'P00997-01': {'tech': ARMS('Steamers, firearms and forts are Military (G3.1): the ordinary toolkit of its age.', '轮船、火器与堡垒属军事（G3.1）：当世通行技术。')},
 'P01006-03': {'tech': ARMS('Bought foreign arms are Military (G3.1); farming and crafts of the Yangtze: the ordinary toolkit of its age.', '购入之洋械属军事（G3.1）；长江流域之农耕与工艺：当世通行技术。')},
 'P01006-04': {'tech': ARMS('Older weapons and few firearms are Military (G3.1); farming and crafts of the south: the ordinary toolkit of its age.', '旧式兵器与少量火器属军事（G3.1）；南方农耕与工艺：当世通行技术。')},
 # D3: one fact, one dimension; policy is not a work
 'P00792-10': {'cult': ('C', 'Freedom of religion is policy, not a work (G10); letters and churches in the common forms of its age.', '宗教自由属政策，非作品（G10）；文字与教堂循当世通行之式。', 'D3', 'twoD')},
 'P02268-03': {'cult': ('C', 'Defending the Serer religion is policy, not a work (G10); Serer rites in their common forms.', '捍卫塞雷尔宗教属政策，非作品（G10）；塞雷尔礼俗循通行之式。', 'D3', 'twoD'),
               'soc': SHR('Close to a third of the people of Senegambia were enslaved (enwiki); Sine\'s nobles held slaves as well (G9.1).', '塞内冈比亚近三分之一人口为奴（英文维基）；锡内贵族亦蓄奴（G9.1）。')},
 # D8: regional shares
 'P00661-09': {'soc': SHR('Close to a third of the people of Senegambia were enslaved (enwiki); nobles, free men, castes and slaves of Jolof (G9.1).', '塞内冈比亚近三分之一人口为奴（英文维基）；约洛夫之贵族、自由民、种姓与奴隶（G9.1）。')},
 'P00894-04': {'soc': SHR('Close to a third were enslaved in Senegambia, Futa Toro\'s region (enwiki, after Lovejoy); slaves farmed the river lands (G9.1).', '富塔托罗所在之塞内冈比亚近三分之一为奴（英文维基，据洛夫乔伊）；奴隶耕河岸之田（G9.1）。')},
 'P02269-05': {'soc': SHR('Close to a third were enslaved in Senegambia, upper reaches included (enwiki); mass emigration east with Umar (G9.1).', '塞内冈比亚含上游近三分之一为奴（英文维基）；随乌马尔大批东迁（G9.1）。')},
 'P00806-08': {'soc': SHR("About a third of the Yoruba were enslaved (enwiki, after Lovejoy); Atiba's captives worked the farms of the new Oyo (G9.1).", '约三分之一约鲁巴人为奴（英文维基，据洛夫乔伊）；阿蒂巴之俘耕新奥约之田（G9.1）。')},
 'P02290-03': {'soc': SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); royals, chiefs, commoners and slaves of Owo (G9.1).', '约三分之一约鲁巴人为奴（英文维基，据洛夫乔伊）；奥沃之王族、首领、平民与奴隶（G9.1）。')},
 'P02301-02': {'soc': SHR('At least half the people of the lower Niger were enslaved (enwiki, after Lovejoy); house slaves in the Okrika canoe houses (G9.1).', '下尼日尔至少半数人口为奴（英文维基，据洛夫乔伊）；奥克里卡独木舟家族中之家奴（G9.1）。')},
 'P00958-05': {'soc': SHR("About a third were enslaved in the Islamic states of the Western Sudan (enwiki, after Lovejoy); Massina's rimaybe farmed the delta (G9.1).", '西苏丹伊斯兰诸国约三分之一为奴（英文维基，据洛夫乔伊）；马西纳之依附农耕三角洲（G9.1）。')},
 'P00940-09': {'mil': ('B', 'The largest standing army of South America under López, untested in war until 1864: above holding its own (§4.2 B).', '洛佩斯治下南美最大之常备军，1864年前未经战事：高于自保（§4.2 B）。', 'D14', 'reg')},
 'P00841-03': {'econ': ('C', 'Trade between the savanna and the forest towns: an ordinary economy (§4.1 C).', '草原与森林诸镇间之贸易：一般经济（§4.1 C）。', 'D14', 'reg'),
               'soc': SHR('About a third of the people of the Western Sudan states were enslaved (enwiki); Tieba himself was once sold as a slave (G9.1).', '西苏丹诸国约三分之一人口为奴（英文维基）；蒂埃巴本人曾被卖为奴（G9.1）。')},
 'P02316-03': {'soc': SHR('About a third of the people of the Western Sudan states were enslaved (enwiki); Juula masters and slaves at Sya (G9.1).', '西苏丹诸国约三分之一人口为奴（英文维基）；夏城之久拉主人与奴隶（G9.1）。')},
 'P00993-06': {'soc': ('C', 'The Zansi, Enhla and Holi ranks are a label, not a livelihood fact; no share bound or toll of a tenth recorded (G9, G10).', '赞西、恩赫拉与霍利之等级属标签，非生计事实；未见受缚比例或十分之一之死亡（G9、G10）。', 'D8', 'lab')},
 'P02399-02': {'soc': NOSHR('Raids and cattle seizures on the Herero are named; no toll of a tenth or share in bondage recorded (G9.2, G9.3).', '写明劫掠赫雷罗人与夺牛；未见十分之一之死亡或依附比例（G9.2、G9.3）。')},
 'P01659-02': {'soc': ('C', 'War and the killing of captives are named; no toll of a tenth or share bound is recorded (G9.2).', '写明战争与杀俘；未见十分之一之死亡或受缚比例（G9.2）。', 'D9', 'notoll')},
 # D9: catastrophes with a toll
 'P02382-04': {'soc': ('D', 'The cattle-killing (1856-1857) starved about 40,000 and drove at least 40,000 more from their homes (Peires) (G9.2).', '杀牛运动（1856—1857年）致约四万人饿死，另至少四万人离乡（派雷斯）（G9.2）。', 'D9', 'xhoD')},
 'P01002-06': {'soc': ('D', 'Cholera brought back from Rivas (1856) killed nearly 10,000 of just over 100,000, about a tenth (G9.2).', '自里瓦斯带回之霍乱（1856年）致略逾十万人中近一万人死亡，约十分之一（G9.2）。', 'D9', 'crD')},
 # D10: settler states
 # D11: V-Dem bottom fifth
 'P00927-10': {'soc': VDL("Life expectancy in the world's bottom fifth (19th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第19百分位，V-Dem）（G9）。')},
 'P00990-07': {'soc': VDL("Life expectancy in the world's bottom fifth (9th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第9百分位，V-Dem）（G9）。')},
 'P00965-07': {'soc': VDL("Life expectancy in the world's bottom fifth (14th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第14百分位，V-Dem）（G9）。')},
 'P00999-02': {'soc': VDL("Life expectancy in the world's bottom fifth (11th pct, V-Dem); the Reform Laws are reforms, not a livelihood fact (G9).", '预期寿命居世界末五分之一（第11百分位，V-Dem）；改革法属改革，非生计事实（G9）。')},
 'P00999-17': {'soc': VDL("Life expectancy in the world's bottom fifth (11th pct, V-Dem); the end of the fueros is a reform (G9).", '预期寿命居世界末五分之一（第11百分位，V-Dem）；废除特权属改革（G9）。')},
 # D12: reforms are not a livelihood fact
 'P00367-19': {'soc': REF('Serfdom ended by the April Laws (1848): a reform, not a livelihood fact held over the phase; war filled it (G9.3).', '四月法令废农奴制（1848年）：属改革，非贯穿本阶段之生计事实；战争贯穿之（G9.3）。')},
 'P00726-07': {'soc': REF('Peasant emancipation (1848) is a reform, not yet a livelihood fact over the phase (G9.3).', '农民解放（1848年）属改革，尚非贯穿本阶段之生计事实（G9.3）。')},
}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
for _sid, _s in (('P02268-03', SRC7), ('P00661-09', SRC7), ('P00790-05', SRC7), ('P00795-09', SRC7), ('P00894-04', SRC7), ('P02269-05', SRC7),
                 ('P00806-08', SRC7), ('P02290-03', SRC7), ('P02301-02', SRC7), ('P00958-05', SRC7), ('P00841-03', SRC7), ('P02316-03', SRC7),
                 ('P00906-09', ('hawaii_epidemics_1848',)), ('P01656-02', ('mangareva_population',)), ('P02382-04', ('xhosa_cattle_killing',)),
                 ('P01002-06', ('costa_rica_cholera_1856',)), ('P01000-05', VD), ('P00927-10', VD), ('P00990-07', VD), ('P00965-07', VD),
                 ('P00999-02', VD), ('P00999-17', VD)):
    t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], t[3], _s)


# ================================================================ S431 additions (M1f-4, era E09, rubric 4.5)
SES = 'S431'
PART = 'M1f-4'
RUBRIC = '4.5'
ERA = 'E09'
RUNGD = 'D13'
PROBE = False
RS.update({
 'parD': ('the census of 1870 implies that Paraguay lost 60-69 % of its people in the war (Whigham and Potthast); lower estimates (Reber) are disputed: well over a tenth, D (G9.2; D6 a).',
          '1870年普查显示巴拉圭于战争中失人口60%至69%（惠格姆与波塔斯特）；较低之估计（雷伯）尚有争议：远逾十分之一，D（G9.2；D6 a）。'),
 'brC2': ('slaves fell from 15.2 % at the census of 1872 to about 700,000 freed in 1888, some 5 %: under about 15 % for most of the phase, so not D; no livelihood fact above the ordinary: C (G9.1, G9.3; D7 a).',
          '奴隶自1872年普查之15.2%降至1888年获释时约七十万，约5%：多数年份不足约15%，故非D；无高于一般之生计事实：C（G9.1、G9.3；D7 a）。'),
 'iranD': ('the famine of 1870-1872 killed about 1.5 million, some 15-25 % of the people (Gilbar, accepted by Okazaki and Melville), and life expectancy sat at the 4th pct (V-Dem): D (G9.2; D9 a).',
           '1870—1872年饥荒致约一百五十万人死亡，约占人口15%至25%（吉尔巴尔，冈崎与梅尔维尔从之），且预期寿命居第4百分位（V-Dem）：D（G9.2；D9 a）。'),
 'qingF': ('the famine of 1876-1879 killed 9.5-13 million, about 3 % of some 400 million, mostly in Shanxi: a large state struck in some provinces stays a share, under a tenth: C (G9.2 reading 2; D9 a).',
           '1876—1879年饥荒致九百五十万至一千三百万人死亡，约占四亿之3%，多在山西：大国数省受灾按比例计，不足十分之一：C（G9.2读法二；D9 a）。'),
 'chileC': ('the seizure of Araucanía struck the Mapuche, a small part of the people; no famine, toll of a tenth or bondage share, and life expectancy 28th pct (V-Dem): C, one grade under the rung as drawn (G9; D13 a).',
            '占领阿劳卡尼亚所及为马普切人，属人口之小部分；无饥荒、十分之一之死亡或依附比例，预期寿命第28百分位（V-Dem）：C，较阶梯原定低一级（G9；D13 a）。'),
 'gerE': ('income per head at the 82nd pct (V-Dem), below the top tenth that S427 D4 a asks of Economy A from 1800, as for Prussia (S430 D2): B, one grade under the rung as drawn (D13 a).',
          '人均收入居第82百分位（V-Dem），未及S427 D4 a所定1800年后经济A须居之前十分之一，同普鲁士（S430 D2）：B，较阶梯原定低一级（D13 a）。'),
 'gerS': ('life expectancy at the 81st pct (V-Dem), below the top tenth (S427 D4 a), and the insurance laws came in 1883-1889, the phase\'s last years (G4.1): B on schooling, one grade under the rung as drawn (D13 a).',
          '预期寿命居第81百分位（V-Dem），未及前十分之一（S427 D4 a），保险法在1883—1889年，属阶段末年（G4.1）：依学校教育为B，较阶梯原定低一级（D13 a）。'),
 'endS': ('the catastrophe began in the phase\'s last years: graded on its earlier years (G4.1, G9.2); no famine or toll of a tenth before it: C (D9 a).',
          '灾变始于阶段末年：按此前年份评定（G4.1、G9.2）；此前未见饥荒或十分之一之死亡：C（D9 a）。'),
 'schA': ('a named livelihood fact of most of the phase: compulsory primary schooling in force through the phase (G9.3; D12 a).',
          '贯穿多数年份之具名生计事实：义务初等教育施行于本阶段（G9.3；D12 a）。'),
 'suez': ('the railways, telegraph and canal works were built with French and British engineers and used early: early mastery of techniques made elsewhere is the B row, not A (§4.4; G3).',
          '铁路、电报与运河工程由法英工程师修建而早用：率先掌握他处之技术属B档，非A（§4.4；G3）。'),
 'stored': ('the stored population of the polity fell by about a tenth or more inside the phase, and the line names the war that caused it (G9.2; a short phase read on what it shows).',
            '本政权所存人口于本阶段内减少约十分之一以上，理由写明致此之战事（G9.2；短阶段就其所见判读）。'),
 'once': ('a work is credited once, to the polity where it was made (G3, v4.4): Wagner\'s and Brahms\'s works of these years were made in Bavaria, Switzerland and Vienna.',
          '作品只计一次，计于其产生地之政权（G3，v4.4）：瓦格纳与勃拉姆斯此期之作成于巴伐利亚、瑞士与维也纳。'),
 'remit': ('wages earned by migrants abroad that buy guns and cattle make a remittance economy, C (§4.1 C; G6).',
           '外出务工之工资购买枪支与牛群，属侨汇经济，C（§4.1 C；G6）。'),
 'midE': ('income per head in the middle of its era (V-Dem) and no fiscal, monetary or commercial innovation of note: C (§4.1 C; S427 D4 a; D2 a).',
          '人均收入居同时代中间（V-Dem），无显著之财政、货币或商业创新：C（§4.1 C；S427 D4 a；D2 a）。'),
})
SOURCES = [
 ('paraguay_war_losses', 'Whigham, Thomas L., and Barbara Potthast, "The Paraguayan Rosetta Stone: new insights into the demographics of the Paraguayan War, 1864-1870", Latin American Research Review 34 (1999); Kleinpenning, J. M. G., "Strong reservations about new insights", LARR 37 (2002); enwiki "Paraguayan War casualties" (read through search extracts, S431)',
  'https://doi.org/10.1017/S0023879100024341',
  'The census of 1870 counted 116,351 people (141,351-166,351 with the missing districts) against 420,000-450,000 in 1864: a loss of 60-69 %; Reber and Kleinpenning dispute the base. Source for S431 D6 (Paraguay 1862-1870, Social welfare D kept).'),
 ('brazil_abolition_1888', 'Wilson Center, Brazil Institute, "Slavery in Brazil" (the remaining 700,000 enslaved persons freed on 13 May 1888); enwiki "1872 Brazilian census" (15.2 %) (read through search extracts, S431)',
  'https://www.wilsoncenter.org/blog-post/slavery-brazil',
  'About 700,000 people were still enslaved when the Golden Law freed them in 1888, some 5 % of the people, against 15.2 % in 1872. Source for S431 D7 (the Empire of Brazil 1871-1889, Social welfare C kept).'),
 ('persian_famine_1870', 'enwiki "Persian famine of 1870-1872"; Okazaki, Shoko, "The great Persian famine of 1870-71", BSOAS 49 (1986); Melville, Charles, "Persian famine of 1870-1872: prices and politics", Disasters 12 (1988) (read through search extracts, S431)',
  'https://doi.org/10.1017/S0041977X00042609',
  'Gilbar\'s estimate of 1.5 million deaths, between 15 % and 20-25 % of the people, is accepted by Okazaki and Melville; contemporary estimates range from 0.2 to 3 million. Source for S431 D9 (Iran 1848-1896, Social welfare C to D).'),
 ('north_china_famine_1876', 'enwiki "Northern Chinese Famine of 1876-1879" (9.5-13 million dead, Edgerton-Tarpley; Shanxi 5.5 million) (read through search extracts, S431)',
  'https://en.wikipedia.org/wiki/Northern_Chinese_Famine_of_1876%E2%80%931879',
  'Between 9.5 and 13 million died, mostly in Shanxi (5.5 million), Zhili, Henan and Shandong. Source for S431 D9 (Qing 1861-1895, Social welfare C kept as a share of the empire).'),
]
RUNGS = {'P00600-09', 'P00830-03', 'P00831-11', 'P00922-06', 'P00959-10', 'P01035-04'}
ANCHORS = set()                        # no anchor has its mid-year in 1864-1880
RUNGTXT = ('first set, all six dimensions read against the E09 rungs (the United Kingdom 1815-1867, France 1879-1899, the German Empire 1871-1890, '
           'the United States 1877-1898, Russia 1855-1905, the Ottoman Tanzimat, Qing 1861-1895, Chile 1861-1891, Sokoto, Wadai, the Zulu).')
RUNGTXT_ZH = '第一组，六项维度均对照E09阶梯判读。'
LONGSET = set()
LONGNOTE = {}
GOVNOTE = {}
NAMEONLY = set()
GOVS = set()
OVR = lambda e, z: ('D', e, z, 'D1', 'occd')
PAT = lambda e, z: ('D', e, z, 'D1', 'patd')
PEER = lambda e, z: ('B', e, z, 'D1', 'peer')
MILC = lambda e, z, k='pat5': ('C', e, z, 'D1', k)
CIV = lambda e, z: ('C', e, z, 'D1', 'civ')
ENDM = lambda e, z: ('C', e, z, 'D1', 'end')
ARMS = lambda e, z: ('C', e, z, 'D4', 'g31a')
ADOPT = lambda e, z: ('C', e, z, 'D4', 'adopt')
SHR = lambda e, z: ('D', e, z, 'D8', 'shr')
NOSHR = lambda e, z: ('C', e, z, 'D8', 'noshr')
CAT = lambda e, z, k='famE': ('C', e, z, 'D9', k)
VDL = lambda e, z: ('D', e, z, 'D11', 'vdemL')
VDE = lambda e, z: ('D', e, z, 'D11', 'vdemE')
ONE = lambda g, e, z: (g, e, z, 'D2', 'oneres')
NOB = lambda e, z: ('C', e, z, 'D2', 'nobrk')
REF = lambda e, z: ('C', e, z, 'D12', 'reform')
RUNG = lambda g, e, z: (g, e, z, 'D13', 'rungE9')
G3C = lambda e, z: ('C', e, z, 'D3', 'g3')
ORAL = ('C', 'Limited evidence; an oral tradition is not below the ordinary, and no work of note is recorded (G5).', '证据有限；口传传统不低于一般，亦未见著名作品（G5）。', 'D3', 'oral')
CHIT = ('C', 'Slave raiding and the sale of captives are named; no share in bondage or toll of a tenth recorded (S427 D8 a).', '写明劫奴与贩卖俘虏；未见依附比例或十分之一之死亡（S427 D8 a）。', 'D8', 'chit')
SRC7 = ('enwiki_history_of_slavery_africa',)
SRCL = ('lovejoy_sokoto_slavery', 'enwiki_history_of_slavery_africa')
VD = ('vdem_v16',)
TIJ = G3C('Islamic learning and the Tijani order were shared across the Western Sudan (G3); no work of its own is named.', '伊斯兰学问与提加尼教团为西苏丹各地所共有（G3）；未见其自身之作。')
SENEG = lambda e, z: SHR('Close to a third of the people of Senegambia were enslaved (enwiki); ' + e + ' (G9.1).', '塞内冈比亚近三分之一人口为奴（英文维基）；' + z + '（G9.1）。')
YOR = lambda e, z: SHR('About a third of the Yoruba were enslaved (enwiki, after Lovejoy); ' + e + ' (G9.1).', '约三分之一约鲁巴人为奴（英文维基，据洛夫乔伊）；' + z + '（G9.1）。')
NIG = lambda e, z: SHR('At least half the people of the lower Niger were enslaved (enwiki, after Lovejoy); ' + e + ' (G9.1).', '下尼日尔至少半数人口为奴（英文维基，据洛夫乔伊）；' + z + '（G9.1）。')
WSUD = lambda e, z: SHR('About a third of the people of the Western Sudan states were enslaved (enwiki); ' + e + ' (G9.1).', '西苏丹诸国约三分之一人口为奴（英文维基）；' + z + '（G9.1）。')
HAUS = lambda e, z: SHR('A quarter to a half of the people of Hausaland were slaves (Lovejoy); ' + e + ' (G9.1).', '豪萨地区四分之一至一半人口为奴（洛夫乔伊）；' + z + '（G9.1）。')
NOS = lambda who, e, z, zwho: NOSHR(e + '; no share in bondage recorded for ' + who + ' (G9.3).', z + '；未见' + zwho + '之依附比例（G9.3）。')
RULES.update({
 ('soc', 'Ordinary for medieval Arabia.'): ORD,
})

# ================================================================ FIRST SET (102 phases; six E09 rungs; no anchor in the scope)
FIRST = {}
# ---- Central Africa
P('P00758-07', '- 0 0 - 0', 'Order weak: succession wars fought with Chokwe mercenaries; Succession weak: eleven kings in 35 years; the other tests ordinary.',
  '秩序为弱：继位之战倚乔奎佣兵；更替为弱：三十五年间十一王；余项一般。', {
  'mil': CIV('The succession wars and the Chokwe mercenaries are read under Governance (G3.1); the Chokwe took the Musumba only at the end.', '继位之战与乔奎佣兵于治理中判读（G3.1）；乔奎人至末年方取王都。'),
  'soc': NOS('the Lunda', 'Slave raiding and sales to the Ovimbundu and Imbangala caravans are named', '写明劫奴并售予奥文本杜与因班加拉商队', '隆达')}, SRC7)
P('P00830-03', '+ + 0 0 0', "Order: no revolt under Ali (1858-1874) and Yusuf (1874-1898); Administration: aguid governors and the Benghazi road's revenue.",
  '秩序：阿里与优素福治下无叛乱；行政：阿吉德总督与班加西商路之税入。', {
  'econ': RUNG('B', 'Slaves, ivory and ostrich feathers went north on the Benghazi road under Senussi protection: one route, B at most (S416 D5).', '奴隶、象牙与鸵鸟羽经赛努西庇护之班加西商路北运：单一商路，至多B（S416 D5）。'),
  'mil': RUNG('B', 'The leading power of the eastern Chad basin, which sacked Massenya (1870) with some 4,000 muskets: a regional leader, not a world power.', '乍得盆地东部之首强，以约四千支火枪洗劫马塞尼亚（1870年）：区域之首，非世界强国。'),
  'cult': RUNG('C', "The Senussi order came from Cyrenaica and Nachtigal's account is his own (G3); letters in the common forms of its age.", '赛努西教团来自昔兰尼加，纳赫蒂加尔之记述属其本人（G3）；文字循当世通行之式。'),
  'tech': RUNG('C', 'Bronze cannon cast at Abéché by Turkish and Egyptian smiths are Military (G3.1); farming, herding and iron: the ordinary toolkit.', '土耳其与埃及工匠于阿贝歇所铸铜炮属军事（G3.1）；农牧与铁器：当世通行技术。'),
  'soc': NOS('Wadai', 'Captives of the southern raids sold north are named', '写明南方劫掠之俘虏北售', '瓦代')}, SRC7)
P('P01016-03', '0 0 0 0 -', "Integration weak: the Sanga revolt (1886-1891) against Msiri's chiefs; the other tests ordinary: C (G8.3).",
  '整合为弱：桑加人反姆西里诸酋之起事（1886—1891年）；余项一般：C（G8.3）。', {
  'econ': ONE('B', 'Copper and ivory sold both ways, to Benguela and to the east coast: one trade, B at most (S416 D5).', '铜与象牙两向出售，西至本格拉，东至斯瓦希里海岸：单一贸易，至多B（S416 D5）。'),
  'mil': PEER("Took Kazembe's western provinces and held Katanga: first in south-central Africa, not a world power.", '夺卡曾贝之西部诸省，据有加丹加：中南非之首，非世界强国。'),
  'soc': NOS('the Yeke', 'Slave raiding and sales for guns are named', '写明劫奴以换枪', '耶凯')}, SRC7)
P('P01019-01', '0 0 0 0 0', 'Tests ordinary: tribute from the Manyema sultans through agents at Kasongo and Nyangwe; no revolt or broken succession recorded.',
  '五项皆属一般：经卡松戈与尼扬圭之代理人收马涅马诸苏丹之贡；未见叛乱或继位断裂。', {
  'econ': ONE('B', 'Ivory of the Lualaba carried by caravan to Zanzibar: one trade, B at most (S416 D5).', '卢阿拉巴之象牙经商队运至桑给巴尔：单一贸易，至多B（S416 D5）。'),
  'mil': PEER('Gun-armed caravans made many Manyema chiefs tributary: first in the eastern Congo, not a world power.', '持枪商队使众多马涅马酋长纳贡：刚果东部之首，非世界强国。'),
  'soc': NOS('the state', 'Raiding for slaves and ivory is named', '写明劫掠奴隶与象牙', '本国')}, SRC7)
P('P02328-02', '0 0 0 0 -', "Integration weak: Tuba's brothers held rival kingdoms beside the core; the other tests ordinary: C (G8.3).",
  '整合为弱：图巴诸弟另据王国于核心之侧；余项一般：C（G8.3）。', {
  'econ': ONE('B', 'Ivory sold to the Khartoum merchants for copper and cloth: one trade, B at most (S416 D5).', '以象牙易喀土穆商人之铜与布：单一贸易，至多B（S416 D5）。'),
  'cult': ('B', "Mbunza's great hall, court music and carving, described by Schweinfurth (1870): one court, B at most (G1, v4.4).", '姆本扎之大殿、宫廷音乐与雕刻，见于施魏因富特之记述（1870年）：一廷，至多B（G1，v4.4）。', 'D3', 'one')})
P('P02336-04', '0 - 0 0 -', "Administration weak: the king's slave-trade revenue gone; Integration weak: the clans acting alone after the cession; Order held: C (G8.3).",
  '行政为弱：国王之奴隶贸易税入已失；整合为弱：割让后诸氏族各行其是；秩序维持：C（G8.3）。', {
  'econ': NOB('The slave-trade revenue was lost after the cession; no breakdown of output is recorded (§4.1 D).', '割让后失奴隶贸易之税入；未见产出崩坏之记载（§4.1 D）。'),
  'soc': NOS('the Orungu', 'Slaves of the royals and title-holders are named', '写明王族与封号者之奴隶', '奥伦古')}, SRC7)
P('P02341-03', '0 0 0 0 0', 'Tests ordinary: a small kingdom on Lake Tanganyika allied with the coast traders; no revolt or broken succession recorded.',
  '五项皆属一般：坦噶尼喀湖畔小王国，与斯瓦希里商人结盟；未见叛乱或继位断裂。', {
  'soc': NOS('Vira', 'Slaves sold on the lake routes are named', '写明湖上商路之贩奴', '维拉')}, SRC7)
# ---- Caribbean and Central America
P('P01026-03', '0 0 0 - 0', 'Succession weak: four provisional presidents, Salcedo deposed and shot (1864); the war with Spain is read under Military: C (G8.3).',
  '更替为弱：四任临时总统，萨尔塞多被废并枪决（1864年）；对西班牙之战于军事中判读：C（G8.3）。', {
  'mil': PEER('Drove the Spanish army out by guerrilla war (1863-1865): beat its main rival, not a world power.', '以游击战逐出西班牙军（1863—1865年）：胜其主要对手，非世界强国。')})
P('P02458-01', '0 + 0 0 0', "Administration: Cajeme's captains, a tax on the valley's crops and a council over the eight towns; one strong test (G8.3).",
  '行政：卡赫梅之队长、谷地作物之税与八镇之议会；仅一项为强（G8.3）。', {
  'mil': PEER("Held off Sonora's forces for a decade until the federal army (1885-1886): beat its main rival, not a world power.", '抵御索诺拉之军十年，至联邦军来攻（1885—1886年）：胜其主要对手，非世界强国。'),
  'tech': ('C', 'Irrigated farming of the Yaqui valley and firearms bought from traders: the ordinary toolkit of its age.', '亚基河谷灌溉农耕与购自商人之火器：当世通行技术。', 'D4', 'recv')})
# ---- Central Asia
P('P00768-11', '- 0 0 - -', 'Order weak: the Yomut and Chowdur war; Succession weak: khans killed by Turkmens (1855-1856); Integration weak: the Turkmen beyond control.',
  '秩序为弱：约穆特与乔杜尔之战；更替为弱：汗为土库曼人所杀；整合为弱：土库曼人不受控制。', {
  'mil': ENDM('The Turkmen war is civil (G3.1); Russia took Khiva only at the end (1873): graded on most of its years (G4.1).', '土库曼之战属内战（G3.1）；俄国至末年方取希瓦（1873年）：按多数年份评定（G4.1）。'),
  'soc': CAT('Famine and plague in the Turkmen war are named, no toll recorded; Persian slaves were about 4 % at the conquest (G9.2, G9.1).', '写明土库曼之战中之饥荒与瘟疫，无死亡数；征服时波斯奴约占4%（G9.2、G9.1）。')}, ('wolff_bukhara_slaves',))
# ---- Central Europe
P('P00726-15', '0 + + 0 -', 'Administration: the bureaucracy and the census of 1857; Law: the codes and courts; Integration weak: Hungary refused the Reichsrat.',
  '行政：官僚与1857年普查；法令：法典与法院；整合为弱：匈牙利拒入帝国议会。', {
  'econ': ('B', 'Railways, the Creditanstalt and Bohemian industry; income per head 86th pct (V-Dem), below the top tenth.', '铁路、信贷银行与波希米亚工业；人均收入居第86百分位（V-Dem），未及前十分之一。', 'D2', 'upE'),
  'mil': ENDM('Lost Venetia and the lead of Germany at Königgrätz (1866), in the phase\'s last year (G4.1).', '于克尼格雷茨（1866年）失威尼西亚与德意志之领导权，在阶段末年（G4.1）。'),
  'cult': ('B', "Vienna's waltz and opera were a centre within Central Europe; Brahms's great works came after 1867 (G4.2).", '维也纳之圆舞曲与歌剧为中欧之中心；勃拉姆斯之大作在1867年后（G4.2）。', 'D3', 'peer'),
  'tech': ('B', "Mendel's laws of heredity (Brno, 1866) and Austrian railway engineering: work of more than local importance (§4.4 B).", '孟德尔遗传定律（布尔诺，1866年）与奥地利铁路工程：超出本地意义之成就（§4.4 B）。', 'D4', 'fact')}, VD)
P('P00780-07', '+ + 0 0 0', 'Order: no revolt; Administration: the bureaucracy collected the taxes through the budget conflict; Law and Succession ordinary.',
  '秩序：无叛乱；行政：预算冲突中官僚照常征税；法令与更替一般。', {
  'econ': ('B', "Krupp, Ruhr coal and the railways: Germany's industrial lead; income per head 84th pct (V-Dem), below the top tenth.", '克虏伯、鲁尔煤与铁路：德意志之工业首位；人均收入居第84百分位（V-Dem），未及前十分之一。', 'D2', 'topE'),
  'mil': ('A', 'Beat Denmark (1864) and Austria (1866) in weeks with the general staff and railway mobilisation: with France and Britain the strongest powers.', '以总参谋部与铁路动员数周间胜丹麦（1864年）与奥地利（1866年）：与法英同为最强。', 'D1', 'cmp'),
  'cult': ('B', 'Helmholtz, Virchow and Mommsen at the Prussian universities: a centre of learning whose model spread later (§4.3 B).', '亥姆霍兹、菲尔绍与蒙森在普鲁士诸大学：学术中心，其模式外传在后（§4.3 B）。', 'D3', 'fact'),
  'tech': ('A', "Siemens's dynamo (1866), Krupp cast steel and Bayer's dye works at Barmen: with Britain and France at the frontier (A test).", '西门子发电机（1866年）、克虏伯铸钢与巴门之拜耳染料厂：与英法同居前沿（A的检验）。', 'D4', 'cmp'),
  'soc': ('B', 'Compulsory schooling in force across the kingdom; life expectancy 89th pct (V-Dem) (G9.3).', '义务教育施行全国；预期寿命第89百分位（V-Dem）（G9.3）。', 'D12', 'sch3')}, VD)
P('P01028-04', '+ + + 0 0', 'Order: no revolt of note; Administration: the dual ministries and the census of 1869; Law: the December constitution and courts.',
  '秩序：无重大叛乱；行政：二元内阁与1869年普查；法令：十二月宪法与法院。', {
  'econ': ('B', 'Railways and the Gründerzeit boom until the crash of 1873; income per head 78th pct (V-Dem), about the upper fifth.', '铁路与创业时代繁荣至1873年崩盘；人均收入第78百分位（V-Dem），约居上五分之一。', 'D2', 'upE'),
  'cult': ('A', 'Brahms, Bruckner and the Strauss waltz in Vienna, played from Paris to New York: with Paris the musical centre of the age.', '维也纳之勃拉姆斯、布鲁克纳与施特劳斯圆舞曲，自巴黎至纽约皆奏之：与巴黎同为当世音乐中心。', 'D3', 'cmp'),
  'tech': ('B', "Railway engineering and Boltzmann's statistical physics (1872-1877): work of more than local importance (§4.4 B).", '铁路工程与玻尔兹曼之统计物理（1872—1877年）：超出本地意义之成就（§4.4 B）。', 'D4', 'fact'),
  'soc': ('B', 'The school laws of 1868-1869 made eight years of schooling compulsory through the phase; life expectancy 64th pct (V-Dem).', '1868—1869年学校法使八年义务教育贯穿本阶段；预期寿命第64百分位（V-Dem）。', 'D12', 'schA')}, VD)
P('P01035-01', '+ + + 0 +', 'Order: no revolt; Administration: federal offices and the customs parliament; Law: the federal penal code (1870); Integration: the northern states joined.',
  '秩序：无叛乱；行政：联邦机构与关税议会；法令：联邦刑法（1870年）；整合：北德诸邦合一。', {
  'econ': ('B', 'The customs parliament and rapid industrial growth; income per head 82nd pct (V-Dem), below the top tenth.', '关税议会与工业迅速增长；人均收入居第82百分位（V-Dem），未及前十分之一。', 'D2', 'topE'),
  'mil': ('A', 'Beat France in six months and took Paris (1870-1871): the strongest army of the age (A test).', '六月内胜法国，攻取巴黎（1870—1871年）：当世最强之军（A的检验）。', 'D1', 'cmp'),
  'cult': ('B', 'The Prussian universities and the Leipzig publishers: a centre of learning; Wagner and Brahms are credited where they worked (G3).', '普鲁士诸大学与莱比锡出版：学术中心；瓦格纳与勃拉姆斯计入其工作之地（G3）。', 'D3', 'once'),
  'tech': ('A', 'Krupp guns and steel, Siemens and the Bayer and Hoechst dye works: with Britain and France at the frontier (A test).', '克虏伯之炮与钢、西门子及拜耳与赫希斯特染料厂：与英法同居前沿（A的检验）。', 'D4', 'cmp'),
  'soc': ('B', 'Compulsory schooling in the Prussian lands and freedom of movement; life expectancy 86th pct (V-Dem) (G9.3).', '普鲁士之义务教育与迁徙自由；预期寿命第86百分位（V-Dem）（G9.3）。', 'D12', 'sch3')}, VD)
P('P01035-04', '+ + + + 0', 'Order: no revolt; Administration: the Reich offices and five-yearly censuses; Law: the Reich codes and Reichsgericht (1879); Succession: 1888 by the constitution.',
  '秩序：无叛乱；行政：帝国机构与五年普查；法令：帝国法典与法院（1879年）；更替：1888年依宪法。', {
  'econ': ('B', 'The second industrial economy of Europe and the mark (1873); income per head 82nd pct (V-Dem), below the top tenth.', '欧洲第二工业经济与马克（1873年）；人均收入居第82百分位（V-Dem），未及前十分之一。', 'D13', 'gerE'),
  'mil': ('A', 'The strongest army in Europe after 1871, keeping the peace through the alliance system: with Britain the leading powers (A test).', '1871年后欧洲最强之军，以同盟体系维持和平：与英国同为领先强国（A的检验）。', 'D1', 'cmp'),
  'cult': ('A', "Wagner's Bayreuth (1876), Nietzsche and the German universities, taken up across Europe and America: with Paris the leading centre.", '瓦格纳之拜罗伊特（1876年）、尼采与德意志诸大学，为欧美所取法：与巴黎同为首要中心。', 'D3', 'cmp'),
  'tech': ('A', "Siemens's electrical industry, Koch's bacteriology (1882), Benz's car (1886) and the dye industry: with Britain and the US at the frontier.", '西门子之电气工业、科赫细菌学（1882年）、奔驰汽车（1886年）与染料工业：与英美同居前沿。', 'D4', 'cmp'),
  'soc': ('B', 'Compulsory schooling across the Reich; life expectancy 81st pct (V-Dem); sickness, accident and old-age insurance only from 1883-1889.', '帝国义务教育；预期寿命第81百分位（V-Dem）；疾病、工伤与养老保险始于1883—1889年。', 'D13', 'gerS')}, VD)
# ---- East Africa
P('P00602-20', '0 - 0 - -', 'Administration weak: capacity 12th pct (V-Dem); Succession weak: the war for the throne (1868-1872); Integration weak: Shewa and Gojjam under their own kings.',
  '行政为弱：能力第12百分位；更替为弱：争位之战（1868—1872年）；整合为弱：绍阿、戈贾姆自立。', {
  'econ': VDE("Trade cut off by Egypt and Italy on the coast; income per head in the world's bottom fifth (4th pct, V-Dem).", '沿海为埃及与意大利所阻，贸易断绝；人均收入居世界末五分之一（第4百分位，V-Dem）。'),
  'mil': PEER('Beat Egypt at Gundet and Gura (1875-1876) and Italy at Dogali (1887): the leading African army, not a world power.', '于贡德特与古拉胜埃及（1875—1876年），于多加利胜意大利（1887年）：非洲首强，非世界强国。'),
  'cult': ('C', 'The Boru Meda council (1878) is policy (G10); churches and letters in the common Ethiopian forms.', '博鲁梅达会议（1878年）属政策（G10）；教堂与文字循埃塞俄比亚通行之式。', 'D3', 'twoD'),
  'soc': ('C', 'Forced conversions in Wollo are repression, not graded; the great famine began only in 1888, at the end (G4.1).', '沃洛之强迫改宗属镇压，不计；大饥荒至1888年末年方起（G4.1）。', 'D9', 'endS')}, VD)
P('P00627-03', '+ + - 0 +', 'Order: no revolt under Muteesa; Administration: appointed bakungu and batongole chiefs and royal roads; Law weak: executions at whim; Integration: Buddu and Kyagwe held.',
  '秩序：穆特萨治下无叛乱；行政：委任之酋长与王家道路；法令为弱：随意处决；整合：布杜与基亚圭稳固。', {
  'econ': ONE('B', 'Ivory and slaves sold to the coast traders for cloth and guns: one trade, B at most (S416 D5).', '以象牙与奴隶向沿海商人换布与枪：单一贸易，至多B（S416 D5）。'),
  'mil': PEER('Armies of tens of thousands and war-canoe fleets raided Busoga and Bunyoro for tribute: first on Lake Victoria.', '数万之军与战舟舰队劫掠布索加与布尼奥罗以索贡：维多利亚湖之首。'),
  'cult': G3C('Islam and the missions came from outside and were hosted at court (G3); Luganda writing began only in the 1880s.', '伊斯兰教与传教团来自外部，为宫廷所容（G3）；卢干达文字至1880年代方始。'),
  'tech': ('C', 'A planned capital and royal roads are Governance and Culture (G3.1); bark-cloth and banana farming: the ordinary toolkit.', '规划之都城与王家道路属治理与文化（G3.1）；树皮布与香蕉种植：当世通行技术。', 'D4', 'g31'),
  'soc': NOSHR('Slaves taken in raids and court executions are named; no share bound or toll of a tenth recorded (G9.3).', '写明劫掠所得之奴与宫廷处决；未见依附比例或十分之一之死亡（G9.3）。')})
P('P00792-11', '+ + + 0 0', "Order: Rainilaiarivony's government without revolt; Administration: governors and the ministries (1881); Law: the codes of 1868 and 1881.",
  '秩序：赖尼莱阿里沃尼执政无叛乱；行政：总督与各部（1881年）；法令：1868与1881年法典。', {
  'cult': ('C', 'The state church (1869) and the mission schools are policy and hosted (G3, G10); Malagasy letters in the common forms.', '国教（1869年）与教会学校属政策与所容（G3、G10）；马达加斯加文字循通行之式。', 'D3', 'twoD'),
  'soc': ('D', 'Fanompoana forced labour bound the free subjects through the phase and, with slavery, cut the population (Campbell) (G9.1).', '劳役制贯穿本阶段束缚自由民，加以奴隶制，使人口减少（坎贝尔）（G9.1）。', 'D7', 'imeD')}, ('campbell_fanompoana',))
P('P00850-03', '0 0 0 0 -', 'Integration weak: the Batare princes held about half the kingdom; the rivalry is counted once (G8.1); the other tests ordinary.',
  '整合为弱：巴塔雷诸王子据有约半王国；王族之争只计一次（G8.1）；余项一般。', {
  'mil': PEER("Repelled Rumaliza's slavers (1884) and kept the coast traders out: first in its neighbourhood.", '击退鲁马利扎之劫奴者（1884年），拒沿海商人于外：称雄邻近。'),
  'cult': ('B', 'The royal drums and the Muganuro first-fruits festival: distinctive forms known to its neighbours (§4.3 B).', '王家鼓乐与穆加努罗尝新节：大湖地区所知之独特形式（§4.3 B）。', 'D3', 'fact')})
P('P00880-05', '0 + 0 0 0', 'Administration: the azazi minister and governors under the moti; the other tests ordinary: one strong test (G8.3).',
  '行政：首席大臣与君主下之总督；余项一般：仅一项为强（G8.3）。', {
  'econ': ONE('B', 'Hirmata, the largest market of the south-west, traded coffee, slaves and ivory: one trade hub, B at most (S416 D5).', '西南最大市场希尔马塔经营咖啡、奴隶与象牙：单一贸易枢纽，至多B（S416 D5）。'),
  'mil': PEER('The strongest army of the Gibe states, which annexed Garo: first among its neighbours.', '吉贝诸国中最强之军，兼并加罗：称雄邻近。'),
  'soc': NOS('Jimma', 'Slave raiding and the slave market at Hirmata are named', '写明劫奴与希尔马塔奴市', '吉马')}, SRC7)
P('P00893-04', '0 0 0 0 0', 'Tests ordinary: the sultan with the shir assembly and xeer law; the civil war that ends the phase (1879) is its boundary.',
  '五项皆属一般：苏丹与希尔议会及习惯法共治；终结本阶段之内战（1879年）为其边界。', {
  'mil': PEER('Fought the Rayyad wars against the Darod of the Haud (from 1870): first among neighbouring clans.', '对豪德之达鲁德人进行雷亚德战争（1870年起）：称雄邻近诸氏族。'),
  'cult': ('C', 'Gabay poetry and Islamic learning were shared by all Somali clans; no work of its own is named (G3, G1).', '加拜诗与伊斯兰学问为索马里诸氏族所共有；未见其自身之作（G3、G1）。', 'D3', 'g3')})
P('P00968-07', '0 0 0 0 +', "Integration: Mzila's tours held the provinces from the Limpopo to the Zambezi; the other tests ordinary: one strong test (G8.3).",
  '整合：姆齐拉巡行维系林波波河至赞比西河诸省；余项一般：仅一项为强（G8.3）。', {
  'mil': PEER('Held the land from the Limpopo to the Zambezi and raided Sofala and Inhambane: first among its neighbours.', '据林波波河至赞比西河之地，劫掠索法拉与伊尼扬巴内：称雄邻近。'),
  'soc': NOS('Gaza', 'Raids, captives and slaving are named', '写明劫掠、掳掠与贩奴', '加扎')}, SRC7)
P('P01014-02', '0 + 0 0 -', 'Administration: customs farmed and a revenue that paid an army; Integration weak: the mainland coast lost to Germany and Britain (1886-1890).',
  '行政：包税之关税与足以养军之税入；整合为弱：大陆沿岸为德英所夺（1886—1890年）。', {
  'econ': ONE('B', 'Cloves of Zanzibar and Pemba and the ivory caravans to the Congo: the first port of East Africa, one export economy (S416 D5).', '桑给巴尔与奔巴之丁香及通刚果之象牙商队：东非第一港，单一出口经济（S416 D5）。'),
  'mil': ('C', 'A regular army under Mathews; the mainland claims were lost only in 1886-1890, late in the phase (G4.1).', '马修斯统率之常备军；大陆领地至1886—1890年方失，在阶段后期（G4.1）。', 'D1', 'most'),
  'cult': ('B', 'Zanzibar town drew Islamic scholars and poets from the whole east coast of Africa (§4.3 B).', '桑给巴尔城汇聚东非沿岸之伊斯兰学者与斯瓦希里诗人（§4.3 B）。', 'D3', 'fact'),
  'tech': ADOPT('Piped water, the telegraph cable (1879) and steamers were received and used as others used them (G3.1).', '自来水、电报海缆（1879年）与轮船皆受自外而使用如常（G3.1）。'),
  'soc': ('D', 'Two-thirds of the people of Zanzibar and Pemba were slaves (Burton), and plantation slavery went on after 1873 (G9.1).', '桑给巴尔与奔巴三分之二人口为奴（伯顿），1873年后种植园奴隶制依旧（G9.1）。', 'D7', 'zanD')}, ('zanzibar_slavery',))
P('P02344-04', '+ + 0 0 0', "Order: no revolt in Shewa; Administration: appointed governors and the tribute of the conquered south.",
  '秩序：绍阿无叛乱；行政：委任之总督与被征服南方之贡赋。', {
  'econ': ONE('B', 'Tribute of the conquered south, ivory, coffee and the Harar road: one tribute economy, B at most (S416 D5).', '被征服南方之贡赋、象牙、咖啡与哈勒尔商路：单一贡赋经济，至多B（S416 D5）。'),
  'mil': PEER('Conquered the Oromo south and Harar (1887) and beat Gojjam at Embabo (1882): second in the Horn, not a world power.', '征服奥罗莫南方与哈勒尔（1887年），于恩巴博胜戈贾姆（1882年）：非洲之角次强，非世界强国。'),
  'cult': ('C', 'The Entoto churches and the new seat at Addis Ababa (1886) follow the common Ethiopian forms (G1).', '恩托托诸教堂与新都亚的斯亚贝巴（1886年）循埃塞俄比亚通行之式（G1）。', 'D3', 'row'),
  'tech': ARMS('Imported Remington rifles and artillery are Military (G3.1): the ordinary toolkit of its age.', '进口之雷明顿步枪与火炮属军事（G3.1）：当世通行技术。'),
  'soc': NOS('Shewa', 'The enslavement of conquered southern peoples is named', '写明被征服南方民族之受奴役', '绍阿')}, SRC7)
P('P02357-02', '0 0 0 0 0', "Tests ordinary: Musa ruled the mainland chiefdoms through kin and allies; no revolt or broken succession recorded.",
  '五项皆属一般：穆萨经亲族与盟友治大陆诸酋邦；未见叛乱或继位断裂。', {
  'econ': ONE('B', 'Slaves and ivory shipped beyond Portuguese control: one trade, B at most (S416 D5).', '于葡萄牙控制之外运出奴隶与象牙：单一贸易，至多B（S416 D5）。'),
  'mil': PEER('Conquered the Lomwe and Maganja da Costa with firearms: first on the coast north of the Zambezi.', '以火器征服洛姆韦与马甘贾达科斯塔：赞比西河以北海岸之首。'),
  'cult': G3C('Islamic learning and coastal letters were shared by all the towns from Kilwa to Sofala (G3, G1).', '伊斯兰学问与斯瓦希里文学为沿海诸城所共有（G3、G1）。'),
  'soc': NOS('Angoche', 'The mass enslavement of the Lomwe is named', '写明洛姆韦人之大规模受奴役', '安戈谢')}, SRC7)
P('P02360-01', '0 0 0 0 +', 'Integration: the clans of Udongwe, Milanzi and Bkalinga brought in by conquest and marriage; the other tests ordinary: C (G8.3).',
  '整合：以征服与联姻收乌东圭、米兰齐与布卡林加诸氏族；余项一般：C（G8.3）。', {
  'mil': PEER("Unified Uhehe by conquest and drove Merere's Sangu from Utengule (1875): first among its neighbours.", '以征服统一乌赫赫，逐梅雷雷之桑古人出乌滕古莱（1875年）：称雄邻近。'),
  'soc': NOS('the Hehe', 'Raids, captives and slaving are named', '写明劫掠、掳掠与贩奴', '赫赫')}, SRC7)
P('P02361-03', '- 0 0 - -', 'Order weak: the war of Shekulwavu and Semboja; Succession weak: the king killed; Integration weak: the kingdom split between kin.',
  '秩序为弱：谢库尔瓦武与森博贾之战；更替为弱：国王被杀；整合为弱：王国分裂于亲族。', {
  'econ': ('C', 'Trade moved from Vugha to the caravan towns below the mountains: an ordinary farming economy.', '贸易自武加移至山下之商队城镇：一般农业经济。', 'D14', 'reg'),
  'mil': CIV('The war between Shekulwavu and Semboja and the burning of Vugha are civil war, read under Governance (G3.1).', '谢库尔瓦武与森博贾之战及武加之焚毁属内战，于治理中判读（G3.1）。'),
  'soc': NOSHR('Raids and captives of the civil war are named; no share in bondage or toll of a tenth recorded (G9.2, G9.3).', '写明内战之劫掠与掳掠；未见依附比例或十分之一之死亡（G9.2、G9.3）。')}, SRC7)
P('P02362-01', '0 + 0 0 +', "Administration: appointed vatwale governed the provinces; Integration: the Kimbu chiefdoms held under them.",
  '行政：委任之瓦特瓦莱治诸省；整合：金布诸酋邦受其统辖。', {
  'econ': ONE('B', 'Ivory of Ukimbu taken by the ruga-ruga and sold to the coast caravans: one trade, B at most (S416 D5).', '鲁加鲁加所取乌金布之象牙售予沿海商队：单一贸易，至多B（S416 D5）。'),
  'mil': PEER("Nyungu's ruga-ruga conquered most of Ukimbu: first among its neighbours.", '尼温古之鲁加鲁加征服乌金布大部：称雄邻近。'),
  'soc': NOS('Kiwele', 'Raids, captives and slaving are named', '写明劫掠、掳掠与贩奴', '基韦莱')}, SRC7)
P('P02363-03', '0 0 0 0 +', 'Integration: conquered Tumbuka and Tonga taken into the regiments as Ngoni; the other tests ordinary: one strong test (G8.3).',
  '整合：被征服之通布卡与通加人编入兵团为恩戈尼；余项一般：仅一项为强（G8.3）。', {
  'mil': PEER('Age-regiments on the Zulu model conquered the Tumbuka and Tonga lands: first north-west of Lake Malawi.', '仿祖鲁之年龄兵团征服通布卡与通加之地：马拉维湖西北之首。'),
  'soc': NOS('the Jere', 'Raids, captives and slaving are named', '写明劫掠、掳掠与贩奴', '杰雷')}, SRC7)
P('P02364-02', '0 0 0 0 0', 'Tests ordinary: Cidiaonga ruled as regent for the heir; the defeat and retreat are read under Military.',
  '五项皆属一般：西迪奥恩加为嗣君摄政；战败与南撤于军事中判读。', {
  'mil': OVR('Defeated and driven south across the Rovuma by the Gwangwara Ngoni (§4.2 D: invader named).', '为关瓜拉恩戈尼人所败，南撤渡鲁伍马河（§4.2 D：写明侵略者）。'),
  'soc': NOS('the Maseko', 'Raids, captives and slaving are named', '写明劫掠、掳掠与贩奴', '马塞科')}, SRC7)
P('P02365-05', '0 0 0 0 0', 'Tests ordinary: kings of the north beyond Merina rule with their councils; the Merina expeditions are read under Military.',
  '五项皆属一般：北方诸王与其议会自治于梅里纳之外；梅里纳之远征于军事中判读。', {
  'soc': NOS('northern Menabe', 'The slave trade to the west coast until 1896 is named', '写明至1896年之西岸奴隶贸易', '北梅纳贝')}, SRC7)
# ---- East Asia
P('P00831-11', '- 0 0 0 0', 'Order weak: the Taiping to 1864, the Nian to 1868 and the Dungan and Panthay wars to 1877; the other tests ordinary: C (G8.3).',
  '秩序为弱：太平天国至1864年、捻军至1868年、回民之战至1877年；余项一般：C。', {
  'econ': VDE("Arsenals, mines and the China Merchants company were few; income per head in the world's bottom fifth (4th pct, V-Dem).", '机器局、矿务与招商局为数尚少；人均收入居世界末五分之一（第4百分位，V-Dem）。'),
  'mil': RUNG('C', 'Crushed the Taiping and the Dungans and retook Xinjiang (1877), but lost to France (1885) and Japan (1895): holds its own.', '平定太平天国与回民，收复新疆（1877年），然败于法国（1885年）与日本（1895年）：自保有余。'),
  'cult': RUNG('C', 'Translations at the Tongwen Guan and the Jiangnan Arsenal; letters and arts in the common forms, no new work of reach.', '同文馆与江南制造局之译书；文艺循通行之式，无影响深远之新作。'),
  'tech': RUNG('C', 'Arsenals, steamships and telegraphs copied from the West and used as others used them (G3.1): the ordinary toolkit.', '仿自西方之机器局、轮船与电报，使用如常（G3.1）：当世通行技术。'),
  'soc': ('C', 'The famine of 1876-1879 killed 9.5-13 million, about 3 % of some 400 million, mostly in Shanxi (G9.2 reading 2).', '1876—1879年饥荒死者九百五十万至一千三百万，约占四亿之3%，多在山西（G9.2读法二）。', 'D9', 'qingF')}, ('north_china_famine_1876', 'vdem_v16'))
P('P01032-05', '0 + + 0 +', 'Administration: prefectures (1871), the land survey and the koseki registers; Law: the penal code (1880) and courts; Integration: the domains abolished.',
  '行政：废藩置县（1871年）、土地测量与户籍；法令：刑法（1880年）与法院；整合：废除诸藩。', {
  'econ': ('B', 'The land-tax reform (1873), state mills and the Bank of Japan (1882): notable fiscal innovation; income per head 41st pct.', '地租改正（1873年）、官营工厂与日本银行（1882年）：显著之财政创新；人均收入第41百分位。', 'D2', 'fact'),
  'mil': PEER('The conscript army ended the Satsuma rebellion (1877) and landed on Taiwan (1874): a rising power beside Qing, not yet a world power.', '征兵之军平定萨摩之乱（1877年），出兵台湾（1874年）：与清并起之强国，尚非世界强国。'),
  'cult': ('B', "Fukuzawa Yukichi and the translation of Western learning; the prints that shaped Japonisme are credited to Edo (G3).", '福泽谕吉与西学之翻译；影响日本主义之浮世绘计入江户（G3）。', 'D3', 'g42'),
  'tech': ('B', 'Railways (1872), the telegraph, the Tomioka mill and shipyards within two decades: early mastery of frontier techniques (§4.4 B).', '铁路（1872年）、电报、富冈制丝场与船厂二十年内俱成：率先掌握前沿技术（§4.4 B）。', 'D4', 'fact'),
  'soc': ('B', 'Compulsory primary schooling from 1872, about half the children enrolled by the 1880s; life expectancy 75th pct (V-Dem).', '1872年起初等义务教育，至1880年代约半数儿童入学；预期寿命第75百分位（V-Dem）。', 'D12', 'schA')}, VD)
# ---- Eastern Europe
P('P00600-09', '0 + + + 0', 'Administration: the zemstvos and the census of 1897; Law: the court reform of 1864 with juries; Succession: 1881 and 1894 by the dynastic law.',
  '行政：地方自治会与1897年普查；法令：1864年司法改革与陪审；更替：1881与1894年依法。', {
  'econ': RUNG('B', "Railways from about 1,000 to over 50,000 km, the State Bank (1860) and Witte's industry; income per head 65th pct (V-Dem).", '铁路自约千公里增至五万余公里，国家银行（1860年）与维特之工业；人均收入第65百分位。'),
  'mil': RUNG('B', 'Beat the Ottomans (1877-1878) and conquered Central Asia, but lost to Japan (1904-1905): first of a macro-region, short of the best.', '胜奥斯曼（1877—1878年），征服中亚，然败于日本（1905年）：大区域之首，未及最强。'),
  'cult': ('A', 'Tolstoy, Dostoevsky, Tchaikovsky and Chekhov, read and played across Europe and America: with Paris and Germany (A test).', '托尔斯泰、陀思妥耶夫斯基、柴可夫斯基与契诃夫，欧美广为读演：与巴黎、德意志并列（A的检验）。', 'D3', 'cmp'),
  'tech': RUNG('B', "Mendeleev's periodic table (1869) and the Trans-Siberian railway: work of more than local importance, short of the frontier (§4.4 B).", '门捷列夫元素周期表（1869年）与西伯利亚大铁路：超出本地意义之成就，未至前沿（§4.4 B）。'),
  'soc': RUNG('C', 'Serfdom ended in 1861 and zemstvo schools spread; the famine of 1891-1892 killed under a hundredth; life expectancy 24th pct.', '农奴制废于1861年，自治会学校推广；1891年饥荒死者不足百分之一；预期寿命第24百分位。')}, VD)
# ---- Micronesia
P('P01657-03', '0 0 0 0 0', 'Tests ordinary: kings chosen by the assembly with the church; no revolt recorded.',
  '五项皆属一般：国王由议会与教会推举；未见叛乱。', {
  'mil': MILC('No force; no war or protector inside the phase until the German flag (1885) at its end (S427 D5).', '无武力；本阶段内无战事亦无保护者，至末年德国升旗（1885年）（S427 D5）。'),
  'tech': IRON})
P('P01658-02', '0 + 0 0 +', 'Administration: the royal monopoly of trade and closed borders; Integration: Kuria and Aranuka brought under the king (1863).',
  '行政：王室专营贸易与封闭边境；整合：库里亚与阿拉努卡归于王（1863年）。', {
  'soc': CAT('Massacres and the depopulation of Kuria and Aranuka are named; no toll for the state recorded (G9.2).', '写明库里亚与阿拉努卡之屠杀与人口减少；未见全国死亡数（G9.2）。', 'notoll')})
# ---- North Africa
P('P00924-07', '+ + + 0 0', 'Order: internal peace; Administration: provinces, railways and the cadastre; Law: the Mixed Courts (1875); foreign control only from 1876.',
  '秩序：境内和平；行政：诸省、铁路与地籍；法令：混合法庭（1875年）；外国控制自1876年始。', {
  'econ': ONE('B', 'Cotton exports boomed after 1861 until the bankruptcy of 1876 near the end: one export, B at most (S416 D5).', '1861年后棉花出口繁荣，至1876年近末年破产：单一出口，至多B（S416 D5）。'),
  'cult': ('B', 'The Cairo Opera (1869), the Egyptian Museum and the new schools and press: a centre of Arabic letters and arts (§4.3 B).', '开罗歌剧院（1869年）、埃及博物馆与新学校、报刊：阿拉伯文艺之中心（§4.3 B）。', 'D3', 'fact'),
  'tech': ('B', 'Railways, telegraphs and the Suez Canal works (1869), built with French and British engineers: early mastery (§4.4 B).', '铁路、电报与苏伊士运河工程（1869年），由法英工程师修建：率先掌握（§4.4 B）。', 'D4', 'suez'),
  'soc': ('C', 'Corvée gangs and heavy taxes on the peasants are named, but no share bound or toll of a tenth is recorded (G9.1).', '写明徭役与对农民之重税，然未见受缚比例或十分之一之死亡（G9.1）。', 'D7', 'egyC')})
# ---- North America
P('P00895-12', '- 0 0 0 0', 'Order weak: paramilitary violence across the former Confederacy; the disputed election of 1876 settled without a break: C (G8.3).',
  '秩序为弱：前邦联各州之准军事暴力；1876年选举争议获解决而国家未裂：C（G8.3）。', {
  'econ': ('A', 'The transcontinental railroad (1869) and the industrial boom; income per head 96th pct (V-Dem): with Britain.', '横贯大陆铁路（1869年）与工业繁荣；人均收入第96百分位（V-Dem）：与英国并列。', 'D2', 'cmpE'),
  'mil': ('C', 'Demobilised to some 25,000 regulars; the wars with the Sioux and others were frontier campaigns: holds its own (§4.2 C).', '裁军至约二万五千常备军；西部印第安战争属边疆之役：自保有余（§4.2 C）。', 'D14', 'reg'),
  'cult': ('B', 'Twain and Whitman, read at home first, their reach abroad later (G4.2): distinctive letters (§4.3 B).', '马克·吐温与惠特曼，先行于国内，外传在后（G4.2）：独特之文学（§4.3 B）。', 'D3', 'fact'),
  'tech': ('A', "The air brake (1869), the typewriter and Bell's telephone (1876): with Britain at the frontier (A test).", '空气制动器（1869年）、打字机与贝尔电话（1876年）：与英国同居前沿（A的检验）。', 'D4', 'cmp'),
  'soc': ('B', "Freedmen's schools and common schools spread to the South; life expectancy 88th pct (V-Dem) (G9.3).", '自由民学校与公立学校推及南方；预期寿命第88百分位（V-Dem）（G9.3）。', 'D12', 'sch3')}, VD)
# ---- Polynesia
P('P01652-02', '0 0 0 0 0', "Tests ordinary: the king governed with Bishop Bataillon's mission; no revolt or broken succession recorded.",
  '五项皆属一般：国王与巴塔永主教之传教团共治；未见叛乱或继位断裂。', {
  'mil': MILC('No standing force; no war or protector inside the phase before the French protectorate (1887) at its end (S427 D5).', '无常备武力；末年法国保护（1887年）之前无战事亦无保护者（S427 D5）。'),
  'tech': IRON})
P('P01653-03', '- 0 0 - -', 'Order weak: factional wars of the district governors; Succession weak: Ariʻimate deposed (1868); Integration weak: governors held the districts.',
  '秩序为弱：区长派系之战；更替为弱：阿里伊马特被废（1868年）；整合为弱：区长据其辖区。', {
  'mil': PAT('Independence held only under the Jarnac Convention, guaranteed by France and Britain (1847) (§4.2 D: patrons named).', '独立仅凭法英保证之雅尔纳克条约（1847年）维持（§4.2 D：写明保护者）。'),
  'tech': IRON})
P('P01654-02', '- 0 0 - -', 'Order weak: risings of the district governors; Succession weak: Tamatoa IV and V deposed; Integration weak: the districts beyond control.',
  '秩序为弱：区长之起事；更替为弱：塔马托阿四世与五世被废；整合为弱：诸区不受控制。', {
  'mil': PAT('Independence held under the Jarnac Convention of France and Britain (1847), then a French protectorate (1880) (§4.2 D: patrons named).', '独立凭法英之雅尔纳克条约（1847年）维持，继以法国保护（1880年）（§4.2 D：写明保护者）。'),
  'tech': IRON})
# ---- Southern Africa
P('P00842-06', '0 0 0 0 0', "Tests ordinary: Sipopa restored the Luyi kingship over the plain; Mamili's rising (1876) ends the phase.",
  '五项皆属一般：西波帕恢复卢伊王权于平原；马米利之起事（1876年）终结本阶段。', {
  'econ': ONE('B', "Ivory sold to the Mambari and to Westbeech's traders: one trade, B at most (S416 D5).", '售象牙予曼巴里人与韦斯特比奇之商人：单一贸易，至多B（S416 D5）。'),
  'mil': PEER('Pacified the Bulozi plain after the Kololo and foiled the plot of 1869: first on the upper Zambezi.', '逐科洛洛人后平定布洛齐平原，挫1869年之谋：赞比西河上游之首。'),
  'soc': NOS('the Lozi', 'Slaves sold to the Mambari caravans and serfs of the plain are named', '写明售予曼巴里商队之奴与平原之农奴', '洛兹')}, SRC7)
P('P00842-07', '- 0 0 - 0', "Order weak: Mamili's and Mataa's risings; Succession weak: Mwanawina deposed (1878) and Lubosi driven out (1884).",
  '秩序为弱：马米利与马塔之起事；更替为弱：姆瓦纳维纳被废（1878年），卢博西被逐（1884年）。', {
  'mil': CIV('Rebellions and the civil war are read under Governance (G3.1); no outside invader inside the phase.', '叛乱与内战于治理中判读（G3.1）；本阶段无外敌。'),
  'soc': NOS('the Lozi', 'Slave raiding and sales to the caravans are named', '写明劫奴并售予商队', '洛兹')}, SRC7)
P('P00957-07', '+ 0 0 + 0', "Order: no revolt after Cetshwayo's installation (1873); Succession: the recognised heir succeeded by rule; regiments revived.",
  '秩序：塞奇瓦约即位（1873年）后无叛乱；更替：公认之嗣君依规继位；兵团复建。', {
  'mil': PEER('Won at Isandlwana (1879) and lost the war at Ulundi: first in south-east Africa, not a world power (G4.1).', '胜于伊散德尔瓦纳（1879年），败于乌伦迪：东南非之首，非世界强国（G4.1）。')})
P('P00993-08', '0 0 0 0 0', "Tests ordinary: the king with the izinduna and the council; Mbiko's revolt ended before the phase (1870).",
  '五项皆属一般：国王与诸因杜纳及议会共治；姆比科之叛于本阶段前（1870年）结束。', {
  'mil': PEER("Raided from the Zambezi to the Limpopo and beat Mangwane's invasion (1872): first among its neighbours.", '劫掠自赞比西河至林波波河，击退曼瓜内之入侵（1872年）：称雄邻近。'),
  'soc': ('C', 'The Zansi, Enhla and Holi ranks are a label; captives were incorporated; no share bound or toll of a tenth (G9, G10).', '赞西、恩赫拉与霍利之等级属标签；俘虏被吸纳；未见受缚比例或十分之一之死亡（G9、G10）。', 'D8', 'lab')})
P('P01010-08', '0 - 0 0 -', 'Administration weak: taxes unpaid and the treasury empty by 1877; Integration weak: Schoemansdal abandoned (1867); Order held: C (G8.3).',
  '行政为弱：赋税不缴，国库空虚；整合为弱：放弃斯霍曼斯达尔（1867年）；秩序维持：C。', {
  'econ': ('D', "The treasury was empty and its paper money worthless by 1876-1877: state bankruptcy inside the phase (§4.1 D).", '至1876—1877年国库空虚，纸币一文不值：本阶段内国家破产（§4.1 D）。', 'D2', 'brk'),
  'mil': ('C', 'The failed offensive against Sekhukhune (1876) is not an overrunning; annexed by Britain at the end (1877) (G4.1).', '进攻塞库库内失败（1876年）不等于被侵夺；末年为英国所并（1877年）（G4.1）。', 'D1', 'fail'),
  'soc': BOERS})
P('P01013-05', '+ 0 + + 0', 'Order: peace at home; Law: courts and the constitution of 1854 upheld; Succession: Brand re-elected by rule five times.',
  '秩序：境内和平；法令：法院与1854年宪法得维护；更替：布兰德依规五度连任。', {
  'soc': BOERS})
P('P02373-02', '- 0 0 - 0', 'Order weak: family quarrels and dethronings during the Zambezi wars; Succession weak: rulers deposed by their kin.',
  '秩序为弱：赞比西战争中之家族争斗与废立；更替为弱：统治者为亲族所废。', {
  'mil': PEER('Destroyed four Portuguese expeditions (1867-1875) from its aringa: held off a colonial power, first on the Zambezi.', '凭寨垒歼灭葡萄牙四次远征（1867—1875年）：抵御殖民强国，赞比西河之首。'),
  'tech': ARMS('The aringa stockade and the breech-loaders are Military (G3.1): the ordinary toolkit of its age.', '寨垒与后膛枪属军事（G3.1）：当世通行技术。'),
  'soc': NOS('Massangano', 'Slave raiding by the chikunda armies is named', '写明奇昆达军之劫奴', '马桑加诺')}, SRC7)
P('P02377-03', '0 0 0 0 0', 'Tests ordinary: the king with his council and tributary chiefs; no revolt recorded after the war of 1848.',
  '五项皆属一般：国王与议会及纳贡诸酋共治；1848年之战后未见叛乱。', {
  'econ': ONE('B', "Silva Porto's caravans carried wax, ivory and rubber to the Zambezi and the coast: one trade, B at most (S416 D5).", '席尔瓦·波尔图之商队运蜡、象牙与橡胶至赞比西河与海岸：单一贸易，至多B（S416 D5）。'),
  'soc': NOSHR('Slave raiding and sales to the Atlantic trade; no share recorded for Viye, outside Kasanje and the Chokwe (G9.3).', '劫奴并售予大西洋贸易；未见维耶之比例，其地在卡桑杰与乔奎之外（G9.3）。')}, SRC7)
P('P02379-03', '0 0 0 0 +', 'Integration: a federation of chiefdoms held under royal kin; the other tests ordinary: one strong test (G8.3).',
  '整合：诸酋邦联由王族统辖；余项一般：仅一项为强（G8.3）。', {
  'econ': ONE('B', 'Ivory and slaves sold to the coast traders for guns and cloth: one trade, B at most (S416 D5).', '以象牙与奴隶向斯瓦希里商人换枪与布：单一贸易，至多B（S416 D5）。'),
  'mil': PEER('Defeated the Ngoni (c. 1870) and dominated the plateau: first among its neighbours.', '败恩戈尼人（约1870年），称雄高原：称雄邻近。'),
  'soc': NOS('the Bemba', 'Slave raiding and sales to the caravans are named', '写明劫奴并售予商队', '本巴')}, SRC7)
P('P02380-01', '0 0 0 0 0', 'Tests ordinary: the inkosi with regimental and village heads; no revolt or broken succession recorded.',
  '五项皆属一般：酋王与兵团及村落首领共治；未见叛乱或继位断裂。', {
  'mil': PEER('Zulu-style regiments subdued the Chewa and Nsenga: first among its neighbours.', '祖鲁式兵团征服切瓦与恩森加人：称雄邻近。'),
  'soc': NOS('the Ngoni of Mpezeni', 'Slave raiding and sales to the caravans are named', '写明劫奴并售予商队', '姆佩泽尼之恩戈尼')}, SRC7)
P('P02387-05', '0 0 0 0 0', 'Tests ordinary: a strong paramountcy that expelled the converts; no revolt recorded until the British wars (1878-1879).',
  '五项皆属一般：强势之最高酋长逐改宗者；至英国之战（1878—1879年）前未见叛乱。', {
  'econ': ('C', 'Migrant wages from the Kimberley diamond fields bought guns and cattle: a remittance economy (§4.1 C; G6).', '金伯利钻石矿之务工工资购买枪支与牛群：侨汇经济（§4.1 C；G6）。', 'D2', 'remit'),
  'mil': PEER('Beat back the South African Republic (1876) before falling to Britain (1879): first among its neighbours (G4.1).', '击退南非共和国（1876年），后败于英国（1879年）：称雄邻近（G4.1）。'),
  'tech': ARMS('Regiments armed with breech-loaders are Military (G3.1): the ordinary toolkit of its age.', '装备后膛枪之兵团属军事（G3.1）：当世通行技术。')})
P('P02389-02', '- 0 0 - 0', "Order weak: the civil war of 1866 and the Kwena intervention; Succession weak: four changes of ruler by force.",
  '秩序为弱：1866年内战与奎纳人之干预；更替为弱：四度以武力易主。', {
  'econ': ONE('B', 'Ivory and ostrich feathers through Shoshong, the trade road to the north: one trade, B at most (S416 D5).', '经肖雄之象牙与鸵鸟羽，北上之商路：单一贸易，至多B（S416 D5）。'),
  'soc': ('C', 'Kalanga and Sarwa subjects held as serfs (bolata) are named; no share bound is recorded (G9.1, G9.3).', '写明卡兰加与萨尔瓦属民为农奴；未见受缚比例（G9.1、G9.3）。', 'D8', 'noshr')})
P('P02389-03', '+ + + 0 0', "Order: no revolt after 1875; Administration: regiments, tax and the trade road ruled from Shoshong; Law: Khama's laws, the liquor ban enforced.",
  '秩序：1875年后无叛乱；行政：兵团、赋税与商路由肖雄统辖；法令：卡马之法与禁酒令得施行。', {
  'econ': ONE('B', 'Wagons, ploughs and the trade road through Shoshong: one trade, B at most (S416 D5).', '牛车、犁与经肖雄之商路：单一贸易，至多B（S416 D5）。'),
  'cult': G3C('The LMS mission and its schools were hosted (G3); a Christian kingship is policy (G10).', '伦敦传道会与其学校为所容（G3）；基督教王权属政策（G10）。'),
  'soc': ('C', 'Kalanga and Sarwa subjects held as serfs (bolata) are named; no share bound is recorded (G9.1, G9.3).', '写明卡兰加与萨尔瓦属民为农奴；未见受缚比例（G9.1、G9.3）。', 'D8', 'noshr')})
# ---- South America
P('P00940-02', '0 + - 0 0', 'Administration: the López state levied every man and the estancias; Law weak: the San Fernando purges (1868); occupation only at the end.',
  '行政：洛佩斯政权征调全体男丁与庄园；法令为弱：圣费尔南多清洗（1868年）；末年方被占领。', {
  'econ': ('D', 'Ruined by total war: farms, herds and towns destroyed and Asunción taken (1869) (§4.1 D).', '总体战致毁：农田、畜群与城镇被毁，亚松森陷落（1869年）（§4.1 D）。', 'D2', 'brk'),
  'mil': OVR('Overrun and occupied by Brazil, Argentina and Uruguay (1868-1870), its army destroyed (§4.2 D: invaders named).', '为巴西、阿根廷与乌拉圭所侵占（1868—1870年），军队覆灭（§4.2 D：写明侵略者）。'),
  'soc': ('D', 'The war cost Paraguay 60-69 % of its people (Whigham and Potthast, census of 1870); lower estimates are disputed (G9.2).', '战争使巴拉圭失人口60%至69%（惠格姆与波塔斯特，1870年普查）；较低之估计有争议（G9.2）。', 'D6', 'parD')}, ('paraguay_war_losses',))
P('P00959-10', '+ 0 + + 0', 'Order: peace at home until 1891; Law: the Civil Code and courts; Succession: presidents elected by rule, single terms from 1871.',
  '秩序：至1891年境内和平；法令：民法典与法院；更替：总统依规选举，1871年起限一任。', {
  'econ': RUNG('B', 'Copper, wheat and, after 1879, the nitrate provinces; income per head 65th pct (V-Dem): one resource boom, B (S416 D5).', '铜、小麦及1879年后之硝石诸省；人均收入第65百分位：单一资源繁荣，B（S416 D5）。'),
  'mil': RUNG('B', 'Beat Peru and Bolivia in the War of the Pacific (1879-1884): first on the Pacific coast, short of the great powers.', '于太平洋战争中胜秘鲁与玻利维亚（1879—1884年）：太平洋沿岸之首，未及列强。'),
  'cult': RUNG('B', 'The University of Chile and the historians Barros Arana and Vicuña Mackenna: a centre of letters within South America.', '智利大学与史家巴罗斯·阿拉纳、比库尼亚·麦肯纳：南美之文学中心。'),
  'tech': RUNG('B', "Railways, ports and nitrate works built early, beside Peru's and Argentina's: early mastery (§4.4 B).", '铁路、港口与硝石工场较早建成，与秘鲁、阿根廷并列：率先掌握（§4.4 B）。'),
  'soc': ('C', 'Araucanía was seized from the Mapuche, a small part of the people; no famine or toll of a tenth; life expectancy 28th pct.', '阿劳卡尼亚夺自马普切人，属人口之小部分；未见饥荒或十分之一之死亡；预期寿命第28百分位。', 'D13', 'chileC')}, VD)
P('P00964-04', '+ 0 0 + +', 'Order: no revolt until the coup of 1889; Succession: cabinets and the regencies by rule; Integration: the whole empire held.',
  '秩序：至1889年政变前无叛乱；更替：内阁与摄政依规；整合：全帝国稳固。', {
  'econ': VDE("Coffee exports and immigration; income per head in the world's bottom fifth (18th pct, V-Dem).", '咖啡出口与移民；人均收入居世界末五分之一（第18百分位，V-Dem）。'),
  'cult': ('B', "Machado de Assis's novels and Carlos Gomes's operas: distinctive works known in the Americas and Europe (§4.3 B).", '马查多·德·阿西斯之小说与卡洛斯·戈梅斯之歌剧：美洲与欧洲所知之独特作品（§4.3 B）。', 'D3', 'fact'),
  'tech': ADOPT('Railways and the telegraph cable to Europe (1874) were received and used as others used them (G3.1).', '铁路与通欧洲之电报海缆（1874年）皆受自外而使用如常（G3.1）。'),
  'soc': ('C', 'Slaves fell from 15.2 % (1872) to some 5 % (700,000 freed in 1888): under 15 % most years; life expectancy 26th pct.', '奴隶自15.2%（1872年）降至约5%（1888年）：多数年份不足15%；预期寿命第26百分位。', 'D7', 'brC2')}, ('brazil_census_1872', 'brazil_abolition_1888', 'vdem_v16'))
P('P00975-08', '0 + - - 0', "Administration: García Moreno's roads, schools and finances; Law weak: the Black Charter and executions; Succession weak: the coup of 1869.",
  '行政：加西亚·莫雷诺之道路、学校与财政；法令为弱：“黑色宪章”与处决；更替为弱：1869年政变。', {
  'econ': VDE("Cacao exports and slow growth; income per head in the world's bottom fifth (11th pct, V-Dem).", '可可出口，增长迟缓；人均收入居世界末五分之一（第11百分位，V-Dem）。'),
  'cult': ('C', 'The Polytechnic and the Catholic schools are policy and Social welfare (G3.1); letters in the common forms of its age.', '理工学院与天主教学校属政策与民生（G3.1）；文字循当世通行之式。', 'D3', 'g31')}, VD)
P('P00975-09', '- 0 0 - 0', "Order weak: the Restoration war against Veintemilla (1882-1883); Succession weak: power taken by coup and kept by self-proclamation (1882).",
  '秩序为弱：反文廷米利亚之复辟战争（1882—1883年）；更替为弱：政变夺权，复自立。', {
  'econ': VDE("Cacao exports and slow growth; income per head in the world's bottom fifth (11th pct, V-Dem).", '可可出口，增长迟缓；人均收入居世界末五分之一（第11百分位，V-Dem）。')}, VD)
P('P00989-11', '- 0 - 0 0', "Order weak: the risings against Melgarejo; Law weak: the communities' lands sold by decree; the coup and the flight are its boundaries.",
  '秩序为弱：反梅尔加雷霍之起事；法令为弱：以敕令出售村社土地；政变与出逃为其边界。', {
  'mil': ('D', 'Ceded lands to Brazil by the Treaty of Ayacucho (1867) and the Atacama border to Chile (1866) (§4.2 D: powers named).', '依阿亚库乔条约（1867年）割地予巴西，阿塔卡马边界让智利（§4.2 D：写明其国）。', 'D1', 'occd')}, VD)
P('P00992-09', '- 0 0 0 0', "Order weak: the Arequipa and Chiclayo risings; Prado's seizure (1865) and his fall (1868) are the phase's boundaries: C (G8.3).",
  '秩序为弱：阿雷基帕与奇克拉约之起事；普拉多之夺权与下台为阶段边界：C（G8.3）。', {
  'econ': ONE('B', 'Guano exports funded the state: one export boom, B at most; income per head 41st pct (V-Dem) (S416 D5).', '鸟粪出口支撑国家财政：单一出口繁荣，至多B；人均收入第41百分位（V-Dem）（S416 D5）。'),
  'mil': PEER('Repelled the Spanish fleet at Callao (2 May 1866) with Chile: one victory, B at most (A test 3).', '偕智利于卡亚俄击退西班牙舰队（1866年5月2日）：一次胜仗，至多B（A的检验第3项）。')}, VD)
P('P01045-12', '- 0 0 0 -', 'Order weak: the civil wars of 1876-1877 and 1884-1885 and many state wars; Integration weak: nine sovereign states beyond federal control.',
  '秩序为弱：1876—1877与1884—1885年内战及诸州之战；整合为弱：九个主权州不受联邦控制。', {
  'mil': CIV('The civil wars of 1876-1877 and 1884-1885 are read under Governance (G3.1); no outside invader.', '1876—1877与1884—1885年内战于治理中判读（G3.1）；无外敌。'),
  'cult': ('C', 'Press freedom and the education reform of 1870 are policy (G10); letters in the common forms of its age.', '新闻自由与1870年教育改革属政策（G10）；文字循当世通行之式。', 'D3', 'twoD')}, VD)
# ---- South Asia
P('P01760-04', '0 0 0 0 0', 'Tests ordinary: the mehtar ruled through appointed officials and a daily durbar of notables; the succession war came after 1892.',
  '五项皆属一般：梅塔尔经委任官员与每日贵族会议而治；继位之战在1892年后。', {
  'soc': CHIT})
P('P01762-01', '0 0 0 0 0', 'Tests ordinary: the mir with a wazir and village headmen, paying tribute to Kashmir; no revolt or broken succession.',
  '五项皆属一般：米尔与瓦齐尔及村长共治，向克什米尔纳贡；未见叛乱或继位断裂。', {
  'cult': ORAL, 'soc': CHIT})
P('P01765-02', '0 0 0 0 0', 'Tests ordinary: the khan with a standing force over Yusufzai clans and tributaries; the losses to Jandol are read under Military.',
  '五项皆属一般：汗以常备之兵统辖优素福扎伊诸部与属邦；失地于詹多尔于军事中判读。', {
  'mil': OVR('Lost more than half of Dir to Umra Khan of Jandol (§4.2 D: power named).', '迪尔逾半为詹多尔之乌姆拉汗所夺（§4.2 D：写明其国）。'),
  'cult': ORAL})
# ---- Southern Europe
P('P00528-20', '+ 0 0 + 0', 'Order: civil peace after the Regeneration (1851); Succession: kings (1853, 1861, 1889) by the Charter and party rotation.',
  '秩序：1851年后国内和平；更替：国王（1853、1861、1889年）依宪章继位。', {
  'econ': ('C', "Fontes's railways and roads on an agrarian base; income per head 54th pct (V-Dem), the middle of its era (S427 D4).", '丰特斯之铁路与道路，以农业为本；人均收入第54百分位（V-Dem），居中（S427 D4）。', 'D2', 'midE'),
  'cult': ('B', 'Eça de Queirós, Antero de Quental and the Generation of 1870: distinctive letters read within the Portuguese world (§4.3 B).', '埃萨·德·克罗斯、安特罗·德·肯塔尔与1870年一代：葡语世界所读之独特文学（§4.3 B）。', 'D3', 'fact'),
  'tech': ADOPT('Railways and the telegraph were received and spread as elsewhere (G3.1): the ordinary toolkit of its age.', '铁路与电报皆受自外而推广如他处（G3.1）：当世通行技术。')}, VD)
P('P01011-01', '0 0 + 0 0', "Law: Danilo's general code (1855); Danilo's murder (1860) left the succession by rule to Nikola: one strong test (G8.3).",
  '法令：达尼洛法典（1855年）；达尼洛遇刺（1860年）后尼古拉依规继位：仅一项为强（G8.3）。', {
  'mil': PEER('Beat the Ottomans at Grahovac (1858) and in 1876-1878, doubling its land at Berlin: first among its neighbours.', '于格拉霍瓦茨（1858年）及1876—1878年胜奥斯曼，柏林会议后疆土倍增：称雄邻近。'),
  'tech': ('C', 'Pastoral farming, stone villages and bought rifles: the ordinary toolkit of its age (G1).', '畜牧农耕、石构村落与购入之步枪：当世通行技术（G1）。', 'D4', 'recv')})
P('P01027-06', '0 + + 0 0', 'Administration: the land reform (1864) and the secularised monastic estates; Law: the Civil Code (1865); two years read on what they show.',
  '行政：1864年土地改革与修院地产世俗化；法令：民法典（1865年）；两年之期就其所见判读。', {
  'mil': MILC('A small army; no war or patron inside the phase (S427 D5).', '军队甚小；本阶段无战事亦无庇护者（S427 D5）。'),
  'soc': REF('The emancipation of the peasants (1864) is a reform; no famine or toll of a tenth recorded (G9.3).', '农民解放（1864年）属改革；未见饥荒或十分之一之死亡（G9.3）。')})
# ---- Southeast Asia
P('P00887-07', '0 + 0 - 0', "Administration: salaried officials and the thathameda tax; Succession weak: the Myingun revolt (1866) and Thibaw's massacre of princes (1879).",
  '行政：官员领俸与户税；更替为弱：敏贡王子之叛（1866年）与锡袍屠戮诸王子（1879年）。', {
  'econ': VDE("Mindon's coinage and factories on a rice economy; income per head at the bottom-fifth line (20th pct, V-Dem).", '敏东之铸币与工厂立于稻作经济；人均收入在末五分之一之线（第20百分位，V-Dem）。'),
  'mil': ENDM('Annexed in a two-week war with Britain (1885) at the phase\'s end: graded on most of its years (G4.1).', '末年与英国两周之战后被并（1885年）：按多数年份评定（G4.1）。'),
  'cult': ('B', 'The Fifth Buddhist Council (1871) and the marble Tipitaka at Mandalay: a Theravāda centre for Burma and its neighbours (§4.3 B).', '第五次佛经结集（1871年）与曼德勒之大理石三藏：缅甸及其邻邦之上座部中心（§4.3 B）。', 'D3', 'peer'),
  'tech': ADOPT("Mindon's factories, telegraph and steamers were received and run with foreign engineers (G3.1): the ordinary toolkit.", '敏东之工厂、电报与轮船受自外，由外籍工程师经营（G3.1）：当世通行技术。')}, VD)
P('P01642-03', '0 + 0 0 0', "Administration: Muhammad II's centralised court and district chiefs at Kota Bharu (1844); one strong test (G8.3).",
  '行政：穆罕默德二世于哥打巴鲁（1844年）之集权朝廷与县酋；仅一项为强（G8.3）。', {
  'cult': ('B', 'Kota Bharu drew students of Islamic learning from the peninsula and Patani: a regional centre (§4.3 B).', '哥打巴鲁吸引半岛与北大年之伊斯兰学子：区域中心（§4.3 B）。', 'D3', 'fact')})
# ---- West Africa
P('P00754-07', '- 0 0 0 -', "Order weak: Maba's jihad and the civil war of Guédel Mbodj; Integration weak: most of the land lost to the Rip.",
  '秩序为弱：马巴之圣战与格德尔·姆博吉之内战；整合为弱：大部分土地失于里普。', {
  'mil': OVR("Most of the kingdom was taken by Maba's jihad from the Rip (1861-1867) (§4.2 D: invader named).", '王国大部为里普之马巴圣战所夺（1861—1867年）（§4.2 D：写明侵略者）。'),
  'soc': SENEG('the jihad took captives', '圣战掳人')}, SRC7)
P('P00795-04', '0 0 0 0 0', 'Tests ordinary: a damel recognised by France (1871), then at war with it; his expulsion (1882) ends the phase.',
  '五项皆属一般：达梅尔获法国承认（1871年），继与之交战；其被逐（1882年）终结本阶段。', {
  'mil': PEER('Won at Mékhé (1869) and Samba Sadio (1875) and fought the French railway war: first among the Wolof states.', '胜于梅凯（1869年）与桑巴萨迪奥（1875年），并与法国争铁路之战：沃洛夫诸国之首。'),
  'cult': G3C("Lat Dior's turn to Islam was a religious choice shared across Senegambia (G3); letters in the common forms.", '拉特·迪奥尔之归信伊斯兰为塞内冈比亚共有之宗教选择（G3）；文字循通行之式。'),
  'soc': SENEG('nobles, free men, castes and slaves of Cayor', '卡约尔之贵族、自由民、种姓与奴隶')}, SRC7)
P('P00806-09', '0 0 0 0 -', "Integration weak: the overlordship over Ibadan and the Yoruba towns was nominal; the other tests ordinary: C (G8.3).",
  '整合为弱：对伊巴丹与约鲁巴诸镇之宗主权名存而已；余项一般：C（G8.3）。', {
  'soc': YOR('the Yoruba wars took captives', '约鲁巴诸战掳人')}, SRC7)
P('P00857-08', '- 0 0 - -', 'Order weak: the civil war of 1883-1888; Succession weak: Kofi Karikari and Mensa Bonsu deposed; Integration weak: the south lost at Fomena (1874).',
  '秩序为弱：1883—1888年内战；更替为弱：两王被废；整合为弱：福梅纳条约失南方（1874年）。', {
  'mil': ('C', 'Kumasi was burnt by the British (1874) and the south lost, but the core held for most of the years (G4.1).', '库马西为英军所焚（1874年），南方丧失，然核心于多数年份得保（G4.1）。', 'D1', 'most'),
  'soc': SHR('About a third of the Ashanti were enslaved (enwiki, after Lovejoy); war and civil war took captives (G9.1).', '约三分之一阿散蒂人为奴（英文维基，据洛夫乔伊）；战争与内战掳人（G9.1）。')}, SRC7)
P('P00875-03', '- 0 0 0 0', 'Order weak: the Hubbu revolt held the north-west for decades; the alternation of the almamys kept: C (G8.3).',
  '秩序为弱：胡布派之叛据西北数十年；阿尔马米轮替得以维持：C（G8.3）。', {
  'econ': ONE('B', 'Hides, rubber and slaves sent down the rivers to the coast traders: one trade, B at most (S416 D5).', '皮革、橡胶与奴隶顺河运至沿海商人：单一贸易，至多B（S416 D5）。'),
  'mil': PEER('Destroyed Kaabu at Kansala (1867) with Fuladu: first among its neighbours.', '偕富拉杜于坎萨拉灭卡布（1867年）：称雄邻近。'),
  'cult': ('B', 'The schools of Timbo and Labé and Fulfulde verse in Ajami: a centre of Islamic learning within West Africa (§4.3 B).', '廷博与拉贝之学校与阿贾米字母之富拉尼语诗：西非之伊斯兰学术中心（§4.3 B）。', 'D3', 'peer'),
  'soc': SHR('A third to two-thirds of the people of the Fulani jihad states were slaves (enwiki); slaves did most farm work (G9.1).', '富拉尼圣战诸国三分之一至三分之二人口为奴（英文维基）；农作多由奴隶（G9.1）。')}, SRC7)
P('P00922-06', '0 + + 0 0', 'Administration: emirs, viziers and the tribute sent to Sokoto; Law: sharia courts under qadis; the Hadejia revolt ended in 1863.',
  '行政：诸埃米尔、大臣与解送索科托之贡赋；法令：卡迪主持之教法法庭；哈德贾之叛于1863年平定。', {
  'econ': RUNG('B', 'Kano cloth and dyeing and the slave plantations of Kano and Zaria: the richest economy of West Africa, not a world leader.', '卡诺之布匹染织与卡诺、扎里亚之奴隶种植园：西非最富之经济，非世界领先。'),
  'mil': RUNG('B', 'Bida and Adamawa pushed the frontier south; peace with Kebbi by treaty (1867): the leading power between the Niger and Chad.', '比达与阿达马瓦南拓边疆；与凯比立约言和（1867年）：尼日尔河与乍得湖间之首强。'),
  'cult': RUNG('B', "The Fodio family's Arabic and Fulfulde writings were read across the emirates: a regional centre of learning.", '福迪奥家族之阿拉伯文与富拉尼文著作遍读于诸埃米尔国：区域学术中心。'),
  'tech': SUD,
  'soc': ('D', "Slaves were a quarter to a half of the caliphate's people (Lovejoy): D from 1800 (G9.1; S427 D6 a).", '奴隶占哈里发国人口四分之一至一半（洛夫乔伊）：1800年后为D（G9.1；S427 D6 a）。', 'D13', 'sokD')}, SRCL)
P('P01009-02', '- 0 0 - -', "Order weak: the Bambara revolts of Beledugu; Succession weak: the risings of Ahmadu's brothers; Integration weak: Massina and Nioro apart.",
  '秩序为弱：贝莱杜古之班巴拉起事；更替为弱：艾哈迈杜诸弟之叛；整合为弱：马西纳与尼奥罗自立。', {
  'soc': WSUD("Ahmadu's raids took captives", '艾哈迈杜之劫掠掳人')}, SRC7)
P('P02262-06', '0 0 0 - 0', 'Succession weak: kings deposed and restored in the 1890s; Dan Baskore ruled most of the years: C (G8.3, G4.1).',
  '更替为弱：1890年代国王屡废屡立；丹·巴斯科雷统治大部分年份：C（G8.3、G4.1）。', {
  'mil': PEER('Dan Baskore raided deep into Katsina, Kano and Zaria from Maradi: first in its neighbourhood.', '丹·巴斯科雷自马拉迪深入劫掠卡齐纳、卡诺与扎里亚：称雄邻近。'),
  'soc': HAUS('captives of the raids', '劫掠之俘虏')}, SRCL)
P('P02278-03', '0 0 0 0 0', 'Tests ordinary: kings Sodji and Tofa sought French protection against Dahomey; no revolt recorded.',
  '五项皆属一般：索吉与托法二王求法国保护以抗达荷美；未见叛乱。', {
  'econ': ONE('B', 'Palm oil sold through Afro-Brazilian merchants on the lagoon: one trade, B at most (S416 D5).', '经潟湖之巴西裔非洲商人售棕榈油：单一贸易，至多B（S416 D5）。'),
  'soc': NOS('the Gun kingdom', 'Slaves of the royals and merchants are named', '写明王族与商人之奴隶', '贡人王国')}, SRC7)
P('P02282-02', '0 + 0 0 0', 'Administration: the Board of Management (1865) with customs and post; the other tests ordinary: one strong test (G8.3).',
  '行政：管理委员会（1865年）设海关与邮政；余项一般：仅一项为强（G8.3）。', {
  'econ': ONE('B', 'Palm oil sent down the Ogun to Lagos: one trade, B at most (S416 D5).', '棕榈油顺奥贡河运至拉各斯：单一贸易，至多B（S416 D5）。'),
  'mil': PEER('Beat Dahomey before Abeokuta again (1864): first among the southern Yoruba.', '于阿贝奥库塔城下再败达荷美（1864年）：南约鲁巴之首。'),
  'soc': YOR('slaves worked the Egba farms', '奴隶耕作埃格巴之田')}, SRC7)
P('P02287-05', '0 + 0 0 0', "Administration: the Awujale with the Osugbo council and the toll posts on the trade routes; one strong test (G8.3).",
  '行政：阿武贾莱与奥苏格博议会及商路关卡；仅一项为强（G8.3）。', {
  'econ': ONE('B', "The middlemen's monopoly of the trade between Lagos and Ibadan: one trade, B at most (S416 D5).", '中间商垄断拉各斯与伊巴丹间之贸易：单一贸易，至多B（S416 D5）。'),
  'soc': YOR('slave labour on the trade routes', '商路上之奴隶劳动')}, SRC7)
P('P02292-02', '0 0 0 0 0', 'Tests ordinary: a regency before the conquest; the Dahomean raids are read under Military.',
  '五项皆属一般：征服前之摄政；达荷美之劫掠于军事中判读。', {
  'mil': OVR('Raided repeatedly and destroyed by Dahomey (1886) (§4.2 D: invader named).', '屡遭达荷美劫掠，终为所灭（1886年）（§4.2 D：写明侵略者）。'),
  'soc': YOR('wars, enslavement and refugees', '战争、奴役与流亡')}, SRC7)
P('P02299-04', '0 0 0 - 0', 'Succession weak: factions of the royal family contested the headship; the other tests ordinary: C (G8.3).',
  '更替为弱：王族派系争夺首领之位；余项一般：C（G8.3）。', {
  'econ': ONE('B', 'Palm oil bought at the inland river markets for the British ships: one trade, B at most (S416 D5).', '于内河市场购棕榈油售予英国商船：单一贸易，至多B（S416 D5）。'),
  'mil': ('C', 'Defeated by Nembe (1863) and ambushed by Okrika: lost battles, not an overrunning; the exodus came at the end (G4.1).', '败于嫩贝（1863年），遭奥克里卡伏击：战败而非被侵夺；出走在末年（G4.1）。', 'D1', 'end'),
  'soc': NIG('canoe houses absorbed them', '独木舟家族吸纳之')}, SRC7)
P('P02302-01', '+ + 0 0 0', "Order: no revolt under Jaja; Administration: the house heads under him and the markets regulated from Opobo.",
  '秩序：贾贾治下无叛乱；行政：诸家族首领受其统辖，市场由奥波博管理。', {
  'econ': ONE('B', "Jaja's palm-oil monopoly of the Imo markets, sold direct to Britain: one trade, B at most (S416 D5).", '贾贾垄断伊莫河市场之棕榈油并直售英国：单一贸易，至多B（S416 D5）。'),
  'mil': PEER('War canoes held the Imo river markets against Bonny: first in the eastern delta.', '战舟据守伊莫河市场以抗邦尼：东三角洲之首。'),
  'tech': ('C', 'A secular school staffed from Britain is Social welfare (G3.1); canoes and bought firearms: the ordinary toolkit.', '由英国派员之世俗学校属民生（G3.1）；独木舟与购入之火器：当世通行技术。', 'D4', 'g31'),
  'soc': NIG('slaves filled the canoe houses', '奴隶充入独木舟家族')}, SRC7)
P('P02309-01', '0 + 0 0 +', "Administration: Maba's marabout governors over the conquered kingdoms; Integration: Saloum and Badibu held under the almamy.",
  '行政：马巴委任马拉布总督治被征服诸国；整合：萨卢姆与巴迪布归阿尔马米统辖。', {
  'mil': PEER('Conquered Saloum and beat the French at Pathé Badiane (1865): first in Senegambia, not a world power.', '征服萨卢姆，于帕泰巴迪亚内败法军（1865年）：塞内冈比亚之首，非世界强国。'),
  'cult': TIJ,
  'soc': SENEG('the jihad took captives by the thousand', '圣战掳人数以千计')}, SRC7)
P('P02309-02', '- 0 0 - -', "Order weak: Biran Ceesay's civil war (1877); Succession weak: the regency and Saer Maty's war; Integration weak: Saloum lost.",
  '秩序为弱：比兰·塞赛之内战（1877年）；更替为弱：摄政与赛尔·马蒂之战；整合为弱：失萨卢姆。', {
  'cult': TIJ,
  'soc': SENEG('wars, enslavement and refugees', '战争、奴役与流亡')}, SRC7)
P('P02311-04', '- 0 0 0 -', 'Order weak: the marabout wars; Integration weak: the king in exile at Bathurst and the land held by others.',
  '秩序为弱：马拉布之战；整合为弱：国王流亡巴瑟斯特，土地为他人所据。', {
  'mil': OVR('Overrun by the marabouts of Badibu (1862-1866) (§4.2 D: invaders named).', '为巴迪布之马拉布所侵夺（1862—1866年）（§4.2 D：写明侵略者）。'),
  'soc': SENEG('the marabout wars took captives', '马拉布之战掳人')}, SRC7)
P('P02312-01', '0 + 0 0 0', "Administration: Alfa Molo's five provinces under appointed chiefs and the capital at Ndorna (1874); one strong test (G8.3).",
  '行政：阿尔法·莫洛之五省由委任首领治理，定都恩多尔纳（1874年）；仅一项为强（G8.3）。', {
  'mil': PEER('Destroyed Kaabu at Kansala (1867) with Futa Jallon and fought Fode Kaba: first in the upper Casamance.', '偕富塔贾隆于坎萨拉灭卡布（1867年），并与福德·卡巴交战：卡萨芒斯上游之首。'),
  'soc': SENEG('the wars took captives', '诸战掳人')}, SRC7)
P('P02317-01', '0 0 0 0 0', 'Tests ordinary: a faama with slave generals; the revolt of 1878-1879 was put down within the year.',
  '五项皆属一般：法阿马与奴隶将领；1878—1879年之叛一年内平定。', {
  'mil': PEER('Conquered Nafana, Folon and Bodougou: first among its neighbours.', '征服纳法纳、福隆与博杜古：称雄邻近。'),
  'soc': WSUD('most villages were enslaved', '多数村落受奴役')}, SRC7)
P('P02318-01', '0 + 0 0 0', 'Administration: the Fulani administration of the delta kept under Futanke governors; one strong test (G8.3).',
  '行政：三角洲之富拉尼行政由富坦凯总督沿用；仅一项为强（G8.3）。', {
  'econ': ('B', 'Rice, cattle and fish of the inner Niger delta with the Djenné trade: the richest land of the Niger bend (§4.1 B).', '尼日尔内陆三角洲之稻米、牛群与渔获及杰内之贸易：尼日尔河湾最富之地（§4.1 B）。', 'D2', 'fact'),
  'mil': PEER("Crushed Ba Lobbo's revolt and held the delta against Ségou: first in the Niger bend.", '平定巴·洛博之叛，据三角洲以抗塞古：尼日尔河湾之首。'),
  'cult': TIJ,
  'soc': WSUD('Futanke masters over Fulani, Bambara and Dogon', '富坦凯主人统治富拉尼、班巴拉与多贡人')}, SRC7)
P('P02319-01', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): leaders chosen by the Zarma war bands.',
  '证据有限；五项无从判读（G5）：首领由扎尔马战团推举。', {
  'mil': PEER('Conquered the Gurunsi country from Tumu: first among its neighbours.', '自图穆征服古伦西地区：称雄邻近。'),
  'soc': WSUD('the Gurunsi raids took captives', '劫掠古伦西人掳人')}, SRC7)
P('P02324-01', '+ + 0 0 0', "Order: no revolt under Tanimun; Administration: slave officials under the ciroma and yakudima, and Zinder's walls.",
  '秩序：塔尼蒙治下无叛乱；行政：奇罗马与亚库迪马统辖之奴隶官员，及津德尔城墙。', {
  'econ': ONE('B', 'The Tripoli-Kano caravan road, salt pans and ostrich feathers: one route, B at most (S416 D5).', '的黎波里至卡诺之商路、盐池与鸵鸟羽：单一商路，至多B（S416 D5）。'),
  'mil': PEER("Took Bornu's western vassals and sacked Munio (1863): first between Kano and Bornu.", '夺博尔努西部诸属邦，洗劫穆尼奥（1863年）：卡诺与博尔努之间之首。'),
  'tech': ARMS('Cannon and gun carriages made in Zinder are Military (G3.1): the ordinary toolkit of its age.', '津德尔所造火炮与炮架属军事（G3.1）：当世通行技术。'),
  'soc': HAUS('slave officials and farms at Zinder', '津德尔之奴隶官员与田庄')}, SRCL)
# ---- West Asia
P('P00621-13', '0 0 0 0 -', 'Integration weak: territory 55 % (V-Dem) and the Balkan risings; the parliament earns nothing as such (G8); prorogued at the end (1878).',
  '整合为弱：控制领土55%（V-Dem）与巴尔干起事；议会本身不加分（G8）；末年休会（1878年）。', {
  'econ': ('D', 'War ruin and the debt payments suspended after the default of 1875 (§4.1 D).', '战争破坏与1875年违约后停付债务（§4.1 D）。', 'D2', 'brk'),
  'mil': OVR("Lost the war to Russia, whose army reached San Stefano at Istanbul's gates (1878) (§4.2 D: invader named).", '败于俄国，俄军抵伊斯坦布尔城下之圣斯特凡诺（1878年）（§4.2 D：写明侵略者）。'),
  'cult': ('C', 'The constitutional press of two years is policy and letters in the common forms (G10).', '两年之立宪报刊属政策，文字循通行之式（G10）。', 'D3', 'twoD'),
  'tech': ADOPT('Telegraph and railways were received and used as others used them (G3.1): the ordinary toolkit of its age.', '电报与铁路皆受自外而使用如常（G3.1）：当世通行技术。'),
  'soc': CAT('Refugees and massacres in the Balkan war are named; no toll of a tenth recorded for the empire (G9.2).', '写明巴尔干战争之难民与屠杀；未见全国十分之一之死亡（G9.2）。', 'notoll')}, VD)
P('P00903-02', '0 0 0 0 -', 'Integration weak: the tribes beyond control, territory 68 % (V-Dem); the Babi risings put down early; capacity 30th pct.',
  '整合为弱：诸部族不受控制，控制领土68%（V-Dem）；巴布派起事早期即平；国家能力第30百分位。', {
  'econ': ('C', 'Opium and cotton exports and the telegraph concessions; income per head 35th pct (V-Dem), the middle of its era.', '鸦片与棉花出口及电报特许；人均收入第35百分位（V-Dem），居同时代之中。', 'D2', 'midE'),
  'cult': ('B', 'The Dar ol-Fonun (1851), the Takyeh Dowlat passion plays and Qajar painting: forms known within the region (§4.3 B).', '技艺学院（1851年）、国家剧场之受难剧与恺加绘画：区域内所知之形式（§4.3 B）。', 'D3', 'fact'),
  'soc': ('D', 'The famine of 1870-1872 killed about 1.5 million, 15-25 % (Gilbar); life expectancy 4th pct (V-Dem) (G9.2).', '1870—1872年饥荒死约一百五十万，占15%至25%（吉尔巴尔）；预期寿命第4百分位。', 'D9', 'iranD')}, ('persian_famine_1870', 'vdem_v16'))
P('P00967-02', '- 0 0 - -', "Order weak: the war of Faisal's sons; Succession weak: murders and short reigns; Integration weak: al-Hasa and the Qasim lost.",
  '秩序为弱：费萨尔诸子之战；更替为弱：谋杀与短命之统治；整合为弱：失哈萨与卡西姆。', {
  'mil': OVR("The Ottomans took al-Hasa (1871) during the brothers' war, and the Rashidi took Riyadh at the end (§4.2 D: powers named).", '兄弟之战中奥斯曼取哈萨（1871年），末年拉希德家族取利雅得（§4.2 D：写明其国）。')})
P('P01067-14', '0 0 0 0 0', 'Tests ordinary: emirs of the Awn and Zayd clans beside the Ottoman governors; depositions by Istanbul are its known rule.',
  '五项皆属一般：奥恩与宰德两族之埃米尔与奥斯曼总督并立；由伊斯坦布尔废立为其既定之规。', {
  'cult': G3C('The haram and its scholars drew pilgrims from the whole Muslim world, an inheritance the emirs hosted (G3).', '圣寺及其学者吸引整个穆斯林世界之朝觐者，为诸埃米尔所承袭而容之（G3）。')})
P('P01991-01', '0 0 0 0 0', 'Tests ordinary: Humaid ruled with the tribal chiefs after the separation from Sharjah (1869); no revolt recorded.',
  '五项皆属一般：与沙迦分立（1869年）后胡迈德与部族首领共治；未见叛乱。', {
  'mil': MILC('A small tribal force; no war lost or patron inside the phase before the Exclusive Agreement (1892) (S427 D5).', '部族之兵甚少；专属协定（1892年）前本阶段无战败亦无庇护者（S427 D5）。')})
P('P01996-01', '0 0 0 0 0', 'Tests ordinary: Muhammad bin Thani ruled Doha and the Qatari tribes with Jassim; no revolt recorded.',
  '五项皆属一般：穆罕默德·本·萨尼偕贾西姆治多哈与卡塔尔诸部；未见叛乱。', {
  'mil': PAT('Kept by the Ottoman garrison at Doha (1871) after the British agreement of 1868 (§4.2 D: patrons named).', '1868年对英协定后赖多哈之奥斯曼驻军（1871年）维持（§4.2 D：写明保护者）。')})
# ---- Western Europe
P('P00954-04', '+ 0 + 0 0', 'Order: no revolt; Law: the codes and courts under the constitution of 1868; the other tests ordinary.',
  '秩序：无叛乱；法令：1868年宪法下之法典与法院；余项一般。', {
  'econ': ONE('B', 'Minette iron ore and the first steelworks; income per head at the top (V-Dem): one resource, B at most (S416 D5).', '米内特铁矿与最早之钢厂；人均收入居首（V-Dem）：单一资源，至多B（S416 D5）。'),
  'mil': PAT('Neutral under the guarantee of the great powers (London, 1867), with no army beyond a guard (§4.2 D: patrons named).', '凭列强之保证中立（伦敦，1867年），除卫队外无军（§4.2 D：写明保护者）。'),
  'cult': ('C', 'Letters and churches in the common forms of its age; no work of note.', '文字与教堂循当世通行之式；无著名作品。', 'D3', 'lab'),
  'tech': ('B', 'The Thomas steel process taken up at Dudelange (1886) within a few years of its invention: early mastery (§4.4 B).', '托马斯炼钢法发明数年即于迪德朗日采用（1886年）：率先掌握（§4.4 B）。', 'D4', 'fact')}, VD)
P('P01008-02', '+ + + 0 0', 'Order: no revolt; Administration: the prefects and the census; Law: the codes and courts; the liberal reforms earn nothing as such (G8).',
  '秩序：无叛乱；行政：省长与普查；法令：法典与法院；自由化改革本身不加分（G8）。', {
  'econ': ('A', 'Free trade (1860), the Crédit Lyonnais and the Exposition of 1867; income per head 88th pct (V-Dem): with Britain.', '自由贸易（1860年）、里昂信贷银行与1867年博览会；人均收入第88百分位：与英国并列。', 'D2', 'cmpE'),
  'mil': PEER('Took Cochinchina (1862) but failed in Mexico (1861-1867): short of Prussia and Britain by the end.', '取交趾支那（1862年），然墨西哥之役失败（1861—1867年）：至末未及普鲁士与英国。'),
  'cult': ('A', "Manet, Offenbach, Flaubert and Garnier's Opéra: Paris set the forms of art and theatre across Europe (A test).", '马奈、奥芬巴赫、福楼拜与加尼叶歌剧院：巴黎为欧洲艺术与剧场定式（A的检验）。', 'D3', 'cmp'),
  'tech': ('A', "Pasteur's germ work, the Martin furnace (1865) and Lenoir's engine: with Britain and Prussia at the frontier.", '巴斯德之细菌研究、马丁炉（1865年）与勒努瓦发动机：与英普同居前沿。', 'D4', 'cmp'),
  'soc': ('B', "Duruy's primary schools and the right to strike (1864); life expectancy 93rd pct (V-Dem) (G9.3).", '迪吕伊之初等学校与罢工权（1864年）；预期寿命第93百分位（V-Dem）（G9.3）。', 'D12', 'sch3')}, VD)
P('P01008-03', '+ + + 0 0', 'Order, Administration and Law: the French state and codes held for eight months; Sedan ends the phase.',
  '秩序、行政与法令：法国国家与法典维持八个月；色当终结本阶段。', {
  'econ': ('B', 'A leading industrial and financial economy; income per head 84th pct (V-Dem), below the top tenth (S427 D4).', '领先之工业与金融经济；人均收入第84百分位（V-Dem），未及前十分之一（S427 D4）。', 'D2', 'topE'),
  'mil': OVR('Routed by Prussia and its German allies; the emperor taken at Sedan (1870) (§4.2 D: invader named).', '为普鲁士及其德意志盟邦所败；皇帝于色当被俘（1870年）（§4.2 D：写明侵略者）。'),
  'cult': ('A', 'Paris, where Impressionism was forming, set the forms of art across Europe, as in the phases either side (A test).', '印象派正在形成之巴黎为欧洲艺术定式，同前后阶段（A的检验）。', 'D3', 'cmp'),
  'tech': ('A', 'French science and engineering stood at the frontier with Britain and Germany, as in the phases either side.', '法国之科学与工程与英德同居前沿，同前后阶段。', 'D4', 'cmp'),
  'soc': ('B', 'Primary schooling in force, as before the war; life expectancy 76th pct (V-Dem, one year).', '初等教育照常施行，同战前；预期寿命第76百分位（V-Dem，一年）。', 'D12', 'schA')}, VD)
P('P01033-04', '0 + + 0 0', 'Administration: the prefects and the indemnity loans; Law: the codes and courts; the Commune (1871) was Paris alone: Order ordinary.',
  '行政：省长与赔款公债；法令：法典与法院；公社（1871年）仅限巴黎：秩序一般。', {
  'econ': ('B', 'Paid the 5,000-million indemnity within three years; income per head 82nd pct (V-Dem), below the top tenth (S427 D4).', '三年内付清五十亿赔款；人均收入第82百分位（V-Dem），未及前十分之一（S427 D4）。', 'D2', 'topE'),
  'mil': ('C', 'Lost Alsace-Lorraine (1871) and crushed the Commune; the army was rebuilt for most of the phase (G4.1).', '失阿尔萨斯—洛林（1871年），镇压公社；本阶段多数年份重建军队（G4.1）。', 'D1', 'most'),
  'cult': ('A', 'The first Impressionist exhibition (1874), Zola and Bizet: Paris the centre whose forms Europe took up (A test).', '首届印象派画展（1874年）、左拉与比才：巴黎为欧洲取法之中心（A的检验）。', 'D3', 'cmp'),
  'tech': ('A', "Gramme's dynamo (1871), Pasteur and Eiffel's engineering: with Germany, Britain and the US at the frontier.", '格拉姆发电机（1871年）、巴斯德与埃菲尔之工程：与德英美同居前沿。', 'D4', 'cmp'),
  'soc': ('B', 'Primary schooling and life expectancy at the 92nd pct (V-Dem); the Bloody Week killed under a hundredth (G9.3, G9.2).', '初等教育，预期寿命第92百分位（V-Dem）；“流血周”死者不足百分之一（G9.3、G9.2）。', 'D12', 'sch3')}, VD)

# ================================================================ REST (113 phases by rule; D15 Governance, other cells as named)
REST = {}
Q('P00927-11', '- 0 0 - -', 'Order weak: the civil war of 1868-1869 with rival governments in the north and south; Succession weak: Salnave overthrown and shot.',
  '秩序为弱：1868—1869年内战，南北各有政府；更替为弱：萨尔纳夫被推翻并处决。')
Q('P01026-04', '- 0 0 - 0', "Order weak: the risings of the Reds and Blues; Succession weak: the coups of 1876-1879, some twenty governments in fourteen years.",
  '秩序为弱：红党与蓝党之起事；更替为弱：1876—1879年诸政变，十四年间约二十届政府。')
Q('P00936-02', '0 + 0 0 0', "Administration: Osman Mahamuud's tolls on the frankincense trade; the war with Yusuf Ali is counted under Succession once: C (G8.1).",
  '行政：奥斯曼·马哈茂德征乳香贸易之税；与优素福·阿里之战只计于更替一次：C（G8.1）。')
Q('P00681-10', '- - 0 0 0', 'Order weak: the soldiers\' mutiny (1882), the Gapsin coup (1884) and the Donghak war (1894); Administration weak: unpaid soldiers and Qing tutelage.',
  '秩序为弱：壬午军乱、甲申政变与东学之战；行政为弱：军饷不发与清朝之监护。')
Q('P01541-01', '- 0 0 - 0', 'Order weak: war for the oases in two years; Succession weak: khoja khans set up and removed by Yakub Beg.',
  '秩序为弱：两年间争夺诸绿洲之战；更替为弱：和卓汗由阿古柏立废。')
Q('P00906-10', '+ + + 0 0', "Order: no revolt; Administration: the cabinet and the census of 1866; Law: the constitution of 1864 and courts.",
  '秩序：无叛乱；行政：内阁与1866年普查；法令：1864年宪法与法院。')
Q('P02388-01', '0 0 0 0 +', 'Integration: Makhado extended his rule over many mahosi; the other tests ordinary: one strong test (G8.3).',
  '整合：马哈多扩其统治于众多首领；余项一般：仅一项为强（G8.3）。')
Q('P00989-13', '- 0 0 - 0', "Order weak: Daza's coup and the lost war; Succession weak: Daza deposed by mutiny (1879).",
  '秩序为弱：达萨之政变与败战；更替为弱：达萨为兵变所废（1879年）。')
Q('P00992-10', '0 + 0 + 0', 'Administration: the national census of 1876 and the guano revenue; Succession: Pardo (1872) and Prado (1876) elected by rule.',
  '行政：1876年全国普查与鸟粪税入；更替：帕尔多（1872年）与普拉多（1876年）依规当选。')
Q('P00579-12', '- 0 0 - -', "Order weak: the Carlist war and the cantons; Succession weak: Prim murdered and Amadeo's abdication (1873); Integration weak: Cuba's Ten Years' War.",
  '秩序为弱：卡洛斯派战争与诸州；更替为弱：普里姆遇刺与阿马德奥退位；整合为弱：古巴战争。')
Q('P00870-09', '0 + + 0 0', 'Administration: prefects, the censuses of 1861 and 1871 and the balanced budget (1876); Law: the Civil Code (1865); brigandage kept Order ordinary.',
  '行政：省长、1861与1871年普查及平衡预算；法令：民法典（1865年）；盗匪使秩序仅属一般。')
Q('P01036-01', '- 0 0 - -', 'Order weak: the cantonal rising and the Carlist war; Succession weak: four presidents in eleven months; Integration weak: cantons seceded.',
  '秩序为弱：诸州起事与卡洛斯派战争；更替为弱：十一个月四任总统；整合为弱：诸州分离。')
Q('P00997-02', '+ + 0 0 0', 'Order: no rising after 1868; Administration: the residency service and the Council Negri (1867).',
  '秩序：1868年后无起事；行政：驻扎官制度与国家议会（1867年）。')
Q('P01640-04', '- 0 0 - -', 'Order weak: the Klang War among the chiefs and Chinese factions; Succession weak: rival claims to Klang; Integration weak: chiefs acting alone.',
  '秩序为弱：诸酋与华人帮派之巴生战争；更替为弱：巴生之争；整合为弱：诸酋各自为政。')
Q('P01645-01', '+ + 0 0 0', "Order: no revolt; Administration: Abu Bakar's civil service and the kangchu licences over the Chinese settlements.",
  '秩序：无叛乱；行政：阿布·巴卡尔之文官与对华人港主之执照。')
Q('P00815-03', '+ + 0 0 0', 'Order: no revolt at home until the French wars; Administration: the court officials, the counts of people and the annual customs.',
  '秩序：法国战争前境内无叛乱；行政：朝廷官员、人口计数与年度大典之征敛。')
Q('P00894-05', '- 0 0 - -', 'Order weak: the strongmen\'s wars; Succession weak: long interregnums and nominal almamys; Integration weak: Bosseya under Abdul Bokar Kan.',
  '秩序为弱：强人之战；更替为弱：长期空位与名义之阿尔马米；整合为弱：博塞亚归阿卜杜勒·博卡尔·坎。')
Q('P01031-01', '0 0 0 0 0', 'Tests ordinary: the council and assembly at Mankessim and the constitution of 1871 are forms (G8); collapsed after five years.',
  '五项皆属一般：曼克辛之议会与1871年宪法为形式（G8）；五年后瓦解。')
Q('P02263-06', '- 0 0 - 0', 'Order weak: wars between rival branches; Succession weak: kings deposed and restored.',
  '秩序为弱：对立支系之战；更替为弱：国王屡废屡立。')
Q('P02273-04', '- 0 0 - -', 'Order weak: the civil wars from 1877; Succession weak: the king in exile; Integration weak: the kingdom divided.',
  '秩序为弱：1877年起之内战；更替为弱：国王流亡；整合为弱：王国分裂。')
Q('P02298-05', '0 0 0 - 0', "Succession weak: King George deposed (1883) under Oko Jumbo's rule; the wars with Kalabari are read under Military: C (G8.3).",
  '更替为弱：乔治王被废（1883年），奥科·琼博当政；与卡拉巴里之战于军事中判读：C（G8.3）。')

SVD = lambda pct, e, z: VDL(f"Life expectancy in the world's bottom fifth ({pct} pct, V-Dem)" + e + ' (G9).', f'预期寿命居世界末五分之一（第{pct}百分位，V-Dem）' + z + '（G9）。')
REST_CELLS = {
 # D1: Military D needs an invader or patron named; civil war is Governance
 'P00927-11': {'mil': CIV('The civil war of 1868-1869 is read under Governance (G3.1); no outside invader.', '1868—1869年内战于治理中判读（G3.1）；无外敌。')},
 'P00840-03': {'mil': ENDM('Taken by Egypt without resistance (1875) at the phase\'s end: graded on most of its years (G4.1).', '末年为埃及不战而取（1875年）：按多数年份评定（G4.1）。')},
 'P00849-03': {'mil': ENDM('The succession war of 1843 opens the phase and the Italians took Mogadishu only at its end (1893) (G4.1).', '1843年继位之战开启本阶段，意大利人至末年方取摩加迪沙（1893年）（G4.1）。')},
 'P01034-01': {'mil': MILC('A small armed constabulary and the chiefs\' levies; no war or patron inside the phase (S427 D5).', '小规模武装警察与诸酋征兵；本阶段无战事亦无庇护者（S427 D5）。'),
               'tech': ('C', 'Imported tools, boats and printing in Fijian used as others used them: the ordinary toolkit of its age (G3.1).', '进口之工具、船只与斐济语印刷，使用如常：当世通行技术（G3.1）。', 'D4', 'iron')},
 'P00858-03': {'mil': ENDM('Occupied by France (1881) at the phase\'s end: graded on most of its years (G4.1).', '末年为法国所占（1881年）：按多数年份评定（G4.1）。'),
               'cult': ('C', 'Sadiki College (1875) is a school, Social welfare and Governance (G3.1); letters in the common forms.', '萨迪基学院（1875年）为学校，属民生与治理（G3.1）；文字循通行之式。', 'D3', 'g31')},
 'P00924-08': {'mil': ENDM('Defeated at Tel el-Kebir and occupied by Britain (1882) at the phase\'s end (G4.1).', '末年于泰勒凯比尔战败，为英国所占（1882年）（G4.1）。')},
 'P00906-10': {'mil': MILC('A royal guard only; no war or patron inside the phase (S427 D5).', '仅有王家卫队；本阶段无战事亦无庇护者（S427 D5）。')},
 'P00906-11': {'mil': MILC('The Household Guard mutiny (1873) is Governance (G3.1); no war or patron inside the phase (S427 D5).', '王家卫队兵变（1873年）属治理（G3.1）；本阶段无战事亦无庇护者（S427 D5）。')},
 'P00906-12': {'mil': MILC('Small volunteer companies only; no war or patron inside the phase (S427 D5).', '仅有小规模志愿连队；本阶段无战事亦无庇护者（S427 D5）。')},
 'P02403-01': {'mil': MILC('A small band of gunmen; no outside invader or patron inside the phase (S427 D5).', '仅一小队枪手；本阶段无外敌亦无庇护者（S427 D5）。')},
 'P00579-12': {'mil': CIV("The Carlist war and Cuba's Ten Years' War are risings inside the realm, read under Governance (G3.1).", '卡洛斯派战争与古巴十年战争属境内起事，于治理中判读（G3.1）。'),
               'soc': SVD('16th', '', '')},
 'P01040-06': {'mil': PAT('The new army was officered and commanded by Russians, its war minister a Russian general (§4.2 D: patron named).', '新军由俄国军官统率，陆军大臣为俄国将军（§4.2 D：写明庇护者）。')},
 'P02273-04': {'mil': CIV('Defeats by Yako, the Jelgoji and Riziam came in wars among the Mossi and the civil war, read under Governance (G3.1).', '败于亚科、杰尔戈吉与里齐亚姆，属莫西诸国间之战与内战，于治理中判读（G3.1）。')},
 # D4: arms and received techniques
 'P00992-10': {'tech': ('B', "Meiggs's Central Railway climbing the Andes (from 1870), the highest of its age: engineering of more than local importance.", '梅格斯之中央铁路自1870年攀越安第斯山，为当世最高：超出本地意义之工程。', 'D4', 'fact')},
 'P00845-10': {'tech': ('C', 'Army and fiscal reforms are Military and Governance (G3.1); farming, irrigation and building: the ordinary toolkit.', '军队与财政改革属军事与治理（G3.1）；农耕、灌溉与营建：当世通行技术。', 'D4', 'g31')},
 'P00997-02': {'tech': ARMS('Steamers, firearms and forts are Military (G3.1): the ordinary toolkit of its age.', '轮船、火器与堡垒属军事（G3.1）：当世通行技术。')},
 'P01645-01': {'tech': ADOPT('The telegraph, roads and a new capital at Johor Bahru were received and built as elsewhere (G3.1).', '电报、道路与新山之新都皆受自外而建如他处（G3.1）。')},
 # D3: an institution or constitution is Governance
 'P01031-01': {'cult': ('C', 'A written constitution is Governance (G3.1); educated leaders and letters in the common forms of its age.', '成文宪法属治理（G3.1）；受教育之领袖与文字循当世通行之式。', 'D3', 'g31')},
 # D2: income per head in the upper fifth
 'P00971-09': {'econ': ('B', 'Hides, jerked beef and wool through Montevideo; income per head 92nd pct (V-Dem), the upper fifth.', '经蒙得维的亚之皮革、肉干与羊毛；人均收入第92百分位（V-Dem），上五分之一。', 'D2', 'upE')},
 'P00971-10': {'econ': ('B', 'Wool and the saladeros through Montevideo; income per head 91st pct (V-Dem), the upper fifth, before the crisis of 1875.', '经蒙得维的亚之羊毛与腌肉厂；人均收入第91百分位（V-Dem），上五分之一，1875年危机在后。', 'D2', 'upE')},
 # D11: V-Dem bottom fifth
 'P00681-10': {'econ': VDE("Treaty ports and Japanese trade after 1876; income per head in the world's bottom fifth (10th pct, V-Dem).", '1876年后之通商口岸与对日贸易；人均收入居世界末五分之一（第10百分位，V-Dem）。'),
               'mil': PAT('Lost Ganghwa to Japan (1875) and relied on Qing and Japanese troops (§4.2 D: patrons named).', '江华失于日本（1875年），倚清朝与日本之兵（§4.2 D：写明庇护者）。'),
               'soc': SVD('2nd', '; the Donghak war, famine and epidemics', '；东学之战、饥荒与疫病')},
 'P00927-12': {'soc': SVD('17th', '', '')},
 'P00986-09': {'soc': SVD('8th', '', '')},
 'P00990-08': {'soc': SVD('6th', '', '')},
 'P00990-09': {'soc': SVD('6th', '', '')},
 'P00990-10': {'soc': SVD('6th', '; mandamiento forced labour for the coffee farms', '；咖啡庄园之强制劳役')},
 'P00999-03': {'soc': SVD('10th', '', '')},
 'P00999-13': {'soc': SVD('11th', '; war and occupation', '；战争与占领')},
 'P01002-08': {'soc': SVD('18th', '; the end of the death penalty is not a livelihood fact', '；废除死刑非生计事实')},
 'P01036-02': {'soc': SVD('14th', '; the Carlist war', '；卡洛斯派战争')},
 'P01037-04': {'soc': SVD('14th', '', '')},
 'P00870-09': {'soc': SVD('20th', ', at the line; the macinato tax and the southern unrest', '，在线上；磨粉税与南方之动乱')},
 'P00989-12': {'econ': VDE("Silver revived on an agrarian base; income per head at the bottom-fifth line (20th pct, V-Dem).", '农业之上白银复苏；人均收入在末五分之一之线（第20百分位，V-Dem）。')},
 'P00317-21': {'econ': VDE("Agriculture, pilgrims and church revenues; income per head in the world's bottom fifth (13th pct, V-Dem).", '农业、朝圣与教会收入；人均收入居世界末五分之一（第13百分位，V-Dem）。')},
 # D7, D8: own and regional shares of bondage
 'P00301-14': {'soc': ('D', 'Perhaps 40 % of Bornu was enslaved (enwiki, after Lovejoy), with drought recurrent (G9.1).', '博尔努或有40%人口为奴（英文维基，据洛夫乔伊），旱灾频仍（G9.1）。', 'D7', 'own')},
 'P02375-06': {'soc': SHR('At least half the people of Kasanje were enslaved in the nineteenth century (enwiki); slaves sold to the Atlantic trade (G9.1).', '十九世纪卡桑杰至少半数人口为奴（英文维基）；奴隶售予大西洋贸易（G9.1）。')},
 'P02334-03': {'soc': SHR('At least half the Duala were enslaved in the nineteenth century (enwiki, after Lovejoy and Eckert) (G9.1).', '十九世纪杜阿拉人至少半数为奴（英文维基，据洛夫乔伊与埃克特）（G9.1）。')},
 'P02335-02': {'soc': SHR('At least half the Duala were enslaved in the nineteenth century (enwiki, after Lovejoy and Eckert) (G9.1).', '十九世纪杜阿拉人至少半数为奴（英文维基，据洛夫乔伊与埃克特）（G9.1）。')},
 'P02298-05': {'soc': NIG('slaves filled the canoe houses', '奴隶充入独木舟家族')},
 'P02267-06': {'soc': SENEG('nobles, free men, castes and slaves of Baol', '巴奥勒之贵族、自由民、种姓与奴隶')},
 'P00865-03': {'soc': WSUD('Juula masters and slaves at Kong', '孔城之久拉主人与奴隶')},
 'P00451-09': {'soc': HAUS('the court of Abuja held slaves', '阿布贾朝廷蓄奴')},
 'P02263-06': {'soc': HAUS('the kings fought on from Tsibiri', '诸王自齐比里续战')},
 'P02264-05': {'soc': HAUS('the wars with Gwandu took captives', '与关杜之战掳人')},
 'P00815-03': {'soc': NOS('Dahomey', 'Slave raids and the sacrifice of captives are named', '写明劫奴与以俘献祭', '达荷美')},
 'P02402-01': {'soc': NOSHR('Raids and cattle seizure are named; no share in bondage or toll of a tenth recorded (G9.2, G9.3).', '写明劫掠与夺牛；未见依附比例或十分之一之死亡（G9.2、G9.3）。')},
 'P02272-04': {'soc': NOS('Wogodogo', 'Royals, commoners and slaves are named', '写明王族、平民与奴隶', '瓦加杜古')},
 'P02273-04_': None,
 'P02276-03': {'soc': NOS('Nungu', 'Royals, commoners and slaves are named', '写明王族、平民与奴隶', '农古')},
 'P02283-03': {'soc': NOS('Bussa', 'Royals, commoners and slaves are named', '写明王族、平民与奴隶', '布萨')},
 'P02285-02': {'soc': NOS('Kouandé', 'Royals, commoners and slaves are named', '写明王族、平民与奴隶', '宽代')},
 # D9: catastrophes with or without a toll
 'P00595-06': {'soc': ('C', "The mass deaths of Menelik's conquest came in 1894, at the phase's end (G4.1); none before them recorded.", '梅内利克征服之大量死亡在1894年阶段末（G4.1）；此前未见。', 'D9', 'endS')},
 'P01541-02': {'soc': CAT('Harsh sharia and slavery are named, but no share bound or toll of a tenth is recorded (G9, G9.2).', '写明严苛之教法与奴隶制，然未见受缚比例或十分之一之死亡（G9、G9.2）。', 'notoll')},
 'P01549-01': {'soc': CAT('Massacres of Han, Mongols and others in Kucha, Aksu and Karashahr are named; no toll for the state recorded (G9.2).', '写明库车、阿克苏与喀喇沙尔之屠杀汉、蒙等人；未见全国死亡数（G9.2）。', 'notoll')},
 'P01559-02': {'soc': ('C', 'The killing at the fall of Jingzhuyuan (1868) came at the phase\'s end (G4.1); none before it recorded.', '荆竹园陷落时之杀戮（1868年）在阶段末（G4.1）；此前未见。', 'D9', 'endS')},
 'P01551-01': {'soc': ('D', 'The Manchu, Solon and Han garrisons were massacred; the stored people fell from 150,000 to 130,000 (G9.2).', '满、索伦与汉驻防被屠；所存人口自十五万降至十三万（G9.2）。', 'D9', 'stored')},
 'P01563-01': {'soc': ('D', 'War between Hui and Han cut the oasis from about 100,000 to 70,000 by 1869 (stored figures) (G9.2).', '回汉之战使绿洲人口自约十万降至1869年之七万（所存数据）（G9.2）。', 'D9', 'stored')},
 'P01563-02': {'soc': ('D', 'The oasis fell from about 70,000 to 50,000 people under arms and siege (stored figures) (G9.2).', '兵围之下绿洲人口自约七万降至五万（所存数据）（G9.2）。', 'D9', 'stored')},
 'P01660-02': {'soc': CAT('Refugees from the confiscated Waikato are named; no toll of a tenth or famine is recorded (G9.2).', '写明被没收之怀卡托之难民；未见十分之一之死亡或饥荒（G9.2）。', 'notoll')},
}
REST_CELLS = {k: v for k, v in REST_CELLS.items() if v}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
_SR = {}
for _sid in ('P02375-06', 'P02334-03', 'P02335-02', 'P02298-05', 'P02267-06', 'P00865-03', 'P00815-03', 'P02272-04', 'P02276-03', 'P02283-03', 'P02285-02', 'P00301-14'):
    _SR[_sid] = SRC7
for _sid in ('P00451-09', 'P02263-06', 'P02264-05'):
    _SR[_sid] = SRCL
for _sid in ('P00681-10', 'P00927-12', 'P00986-09', 'P00990-08', 'P00990-09', 'P00990-10', 'P00999-03', 'P00999-13', 'P01002-08', 'P01036-02', 'P01037-04',
             'P00870-09', 'P00579-12', 'P00989-12', 'P00317-21', 'P00971-09', 'P00971-10'):
    _SR[_sid] = VD
for _sid, _s in _SR.items():
    t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], t[3], _s)




# ================================================================ S432 additions (M1f-5, era E09, rubric 4.5)
SES = 'S432'
PART = 'M1f-5'
RUBRIC = '4.5'
ERA = 'E09'
RUNGD = 'D13'
PROBE = False
RS.update({
 'indF': ('the famines of 1876-1878 (5.6-9.6 million), 1896-1897 (about 5 million) and 1899-1900 (1-4.5 million) fell inside the stored empire of about 430 million: about 2-5 % together, under a tenth, so B at most (G9.2 readings 3 and 4; D9 a).',
          '1876—1878年（五百六十万至九百六十万）、1896—1897年（约五百万）与1899—1900年（一百万至四百五十万）之饥荒皆在所存帝国约四亿三千万人之内：合计约2%至5%，不足十分之一，故至多B（G9.2读法三、四；D9 a）。'),
 'ethD': ('the Great Famine of 1888-1892 killed about two million, up to a third of the people (Pankhurst), in the phase\'s first years, and the phase ran on: D (G9.2; D9 a).',
          '1888—1892年大饥荒致约二百万人死亡，多至人口三分之一（潘克赫斯特），发生于本阶段初年且阶段延续：D（G9.2；D9 a）。'),
 'cfsD': ('the population fall under the Free State is put at 1.5 to 13 million (disputed), against about 9 million stored: even the lowest estimate is over a tenth (G9.2; D9 a).',
          '自由邦治下人口减少估计为一百五十万至一千三百万（有争议），所存人口约九百万：最低估计亦逾十分之一（G9.2；D9 a）。'),
 'cfsC': ('forced porterage and the eastern slave raids are named, but the measured losses fall under the rubber regime from 1892; no share or toll recorded for these years: C (G9.2, G9.3; D9 a).',
          '写明强迫搬运与东部劫奴，然可计之损失属1892年后之橡胶制度；此数年未见比例或死亡数：C（G9.2、G9.3；D9 a）。'),
 'mahD': ('the famine of 1888-1892 killed about 1.5 million (enwiki), and war, famine and disease cut the Sudan from about 7 to 2-3 million: D (G9.2; D9 a).',
          '1888—1892年饥荒致约一百五十万人死亡（英文维基），战争、饥荒与疾病使苏丹人口自约七百万降至二三百万：D（G9.2；D9 a）。'),
 'armD': ('the Armenian genocide (0.6-1.5 million), the Assyrian and Greek deportations and the wartime famines killed well over a tenth of some 18-21 million, and the phase ran on: D (G9.2; D9 a).',
          '亚美尼亚种族灭绝（六十万至一百五十万）、亚述与希腊人之驱逐及战时饥荒，致死远逾一千八百万至二千一百万之十分之一，阶段延续：D（G9.2；D9 a）。'),
 'hamC': ('the Hamidian massacres of 1894-1896 killed 80,000-300,000 of some 20 million, about 1 %: a serious loss under a tenth, B at most; life expectancy 67th pct: C (G9.2; D9 a).',
          '1894—1896年哈米德屠杀致八万至三十万人死亡，约占二千万之1%：严重而不足十分之一，至多B；预期寿命第67百分位：C（G9.2；D9 a）。'),
 'boerC2': ('the camps killed about 28,000 Boers and 20,000 Africans in both republics together, about 4 % of some 1.3 million stored: under a tenth, C with the toll named (G9.2; D10 a).',
            '集中营于两共和国合计致约二万八千布尔人与二万非洲人死亡，约占所存一百三十万之4%：不足十分之一，C并写明死亡数（G9.2；D10 a）。'),
 'serbD': ('Serbia lost about a sixth to a quarter of its people in 1914-1918 (typhus, occupation and war), and the phase ran on after the losses began: D (G9.2; D9 a).',
           '塞尔维亚于1914—1918年失人口约六分之一至四分之一（斑疹伤寒、占领与战争），损失始后阶段延续：D（G9.2；D9 a）。'),
 'bulC': ('about 140,000 died in the wars of 1912-1918 (enwiki), about 3 % of some 4.5 million: under a tenth, C with the toll named (G9.2; D9 a).',
          '1912—1918年诸战约十四万人死亡（英文维基），约占四百五十万之3%：不足十分之一，C并写明死亡数（G9.2；D9 a）。'),
 'siamS': ('life expectancy at the 20th pct (V-Dem), at the line of the bottom fifth (S431 D11), and slaves were over a third at the phase\'s start, freed by stages to 1905: D, two grades under the rung as drawn (D13 a).',
           '预期寿命第20百分位（V-Dem），恰在末五分之一之线上（S431 D11），且阶段之初奴隶逾三分之一，至1905年分批解放：D，较阶梯原定低两级（D13 a）。'),
 'ethE': ('income per head at the 2nd pct (V-Dem), in the world\'s bottom fifth, as for the phase before (S431 D11): D, two grades under the rung as drawn (D13 a).',
          '人均收入居第2百分位（V-Dem），在世界末五分之一，同前一阶段（S431 D11）：D，较阶梯原定低两级（D13 a）。'),
 'frE': ('income per head at the 80th pct (V-Dem), below the top tenth that S427 D4 a asks of Economy A from 1800, as for the German Empire (S431 D13): B, one grade under the rung as drawn (D13 a).',
         '人均收入居第80百分位（V-Dem），未及S427 D4 a所定1800年后经济A须居之前十分之一，同德意志帝国（S431 D13）：B，较阶梯原定低一级（D13 a）。'),
 'upmid': ('income per head below about the upper fifth (V-Dem) and no fiscal, monetary or commercial innovation of note: C (§4.1 C; S427 D4 a; D2 a).',
           '人均收入未及约上五分之一（V-Dem），无显著之财政、货币或商业创新：C（§4.1 C；S427 D4 a；D2 a）。'),
 'fiscB': ('a notable fiscal and monetary innovation of most of the phase carries B below the upper fifth, as for Japan 1868-1890 (S431 D2 a); one export alone would not (§4.1 B; D2 a).',
           '贯穿多数年份之显著财政与货币创新，于上五分之一以下仍可为B，同日本1868—1890年（S431 D2 a）；单一出口则否（§4.1 B；D2 a）。'),
 'sch4': ('a named livelihood fact of most of the phase: compulsory schooling in force, with life expectancy above the middle (V-Dem), as Austria-Hungary and Japan (S431 D12 a) (G9.3).',
          '贯穿多数年份之具名生计事实：义务教育施行，预期寿命居中位以上（V-Dem），同奥匈与日本（S431 D12 a）（G9.3）。'),
 'once2': ('a work is credited once, to the polity where it was made (G3, v4.4): Marconi\'s radio was developed in Britain and Picasso\'s Cubism in Paris.',
           '作品只计一次，计于其产生地之政权（G3，v4.4）：马可尼之无线电成于英国，毕加索之立体主义成于巴黎。'),
 'ukC': ('the S test not met for Culture: the leading forms of these years were shared with Paris, Germany and Russia, and codified sport is not the Culture row (G1, §4.3): A by the A test.',
         '文化S之检验未通过：此期领先之形式与巴黎、德意志、俄国共享，竞技运动之规则化不属文化档（G1、§4.3）：依A的检验为A。'),
 'bel8': ('overrun and occupied by Germany in 1914-1918, four of the phase\'s ten years, its army held only the Yser strip: the D row, with the invader named (§4.2 D; S427 D5 a).',
          '1914—1918年为德国侵占，占本阶段十年之四，其军仅守伊瑟河一隅：D档，写明侵略者（§4.2 D；S427 D5 a）。'),
 'netS': ('the Netherlands\' school and social laws reached the home provinces; the stored people include the Indies (G9.2 reading 4), where no famine or toll of a tenth is recorded in these years: B kept to the ladder.',
          '荷兰之学校与社会立法及于本土；所存人口含东印度（G9.2读法四），此期该地未见饥荒或十分之一之死亡：依阶梯维持B。'),
 'ladB': ('the open rung read to the ladder\'s E09 grade, one grade under the stored grade: the line names the comparison (S393 D8; D13 a).',
          '未定阶梯依E09阶梯之等级判读，较所存等级低一级：理由写明比较对象（S393 D8；D13 a）。'),
 'occd2': ('occupied or overrun by an outside power inside the phase, read on what a short phase shows: the D row, with the power named (§4.2 D; S427 D5 a).',
           '本阶段内为外部势力所占或侵夺，短阶段就其所见判读：D档，写明该势力（§4.2 D；S427 D5 a）。'),
 'darD': ('some 40,000 captives taken in a decade (Julien) against about 80,000 people stored: bondage of a large part of the people, D (G9.1; D7 a).',
          '十年间掳约四万人（朱利安），所存人口约八万：大部分人口受役，D（G9.1；D7 a）。'),
 'kabD': ('Le Campion counted 12,000 slaves among 19,000 people (1898): bondage of about three-fifths of its own people, D (G9.1; D7 a).',
          '勒康皮翁计1898年一万九千人中奴隶一万二千：本国约五分之三人口受役，D（G9.1；D7 a）。'),
 'bornD': ('about 40 % of the people of Bornu were slaves (enwiki, after Lovejoy), and Rabih held Bornu: D from 1800 (G9.1; S431 D7 a).',
           '博尔努约40%人口为奴（英文维基，据洛夫乔伊），拉比赫据有博尔努：1800年后为D（G9.1；S431 D7 a）。'),
 'c20': ('the regional share is a nineteenth-century figure, and the phase ran mostly after the colony\'s slavery ordinances of 1901: no share recorded for these years, C (G9.3; D8 a).',
         '区域比例为十九世纪之数，本阶段多在殖民地1901年奴隶条例之后：此期未见比例，C（G9.3；D8 a）。'),
 'dervC': ('the famine and the clan wars that took a third of the protectorate\'s men came after 1910, at and beyond the phase\'s end: graded on its earlier years, no toll of a tenth recorded (G4.1, G9.2; D9 a).',
           '使保护地男子丧失三分之一之饥荒与氏族战争在1910年后，属阶段末年及其后：按此前年份评定，未见十分之一之死亡（G4.1、G9.2；D9 a）。'),
})
SOURCES = [
 ('indian_famines_1876_1900', 'enwiki "Great Famine of 1876-1878" (5.6-9.6 million; a modern demographic estimate of 8.2 million), "Timeline of major famines in India during British rule" (1896-1897 about 5 million; 1899-1900 1-4.5 million), after the Cambridge Economic History of India, vol. 2 (read through search extracts, S432)',
  'https://en.wikipedia.org/wiki/Timeline_of_major_famines_in_India_during_British_rule',
  'Excess deaths of the three great famines of 1876-1900 in British India and the princely states; set against the stored population of the British Empire (430 million, 1913). Source for S432 D9 (the United Kingdom 1867-1914, Social welfare A to B).'),
 ('ethiopia_famine_1888', 'Pankhurst, Richard, "The Great Ethiopian Famine of 1888-1892: a new assessment", Journal of the History of Medicine and Allied Sciences 21 (1966); IFPRI/CGIAR famine table after Pankhurst (an estimated 2 million dead) (read through search extracts, S432)',
  'https://doi.org/10.1093/jhmas/xxi.2.95',
  'Rinderpest, drought and locusts; about 90 % of cattle lost and an estimated two million dead, up to a third of the people. Source for S432 D9 and D13 (Ethiopia 1889-1916, Social welfare D kept).'),
 ('congo_free_state_decline', 'enwiki "Atrocities in the Congo Free State" (modern estimates of the population fall 1.5-13 million, disputed); Vansina (2010) and Hochschild (1998) as summarised by Lowes and Montero (VoxEU) (read through search extracts, S432)',
  'https://en.wikipedia.org/wiki/Atrocities_in_the_Congo_Free_State',
  'The size of the fall is disputed; disease, made worse by the rubber regime, was its main direct cause. Source for S432 D9 (the Congo Free State 1892-1908 D kept; 1885-1892 C).'),
 ('sudan_famine_1888', 'enwiki "1888-1892 Sudan famine" (about 1.5 million dead) and "Mahdist State" (about 7 million before the Mahdiyya, 2-3 million after; Wingate\'s higher figures called exaggerated) (read through search extracts, S432)',
  'https://en.wikipedia.org/wiki/1888%E2%80%931892_Sudan_famine',
  'Famine of the Year Six (Sanat Sitta). Source for S432 D9 (the Mahdist State 1885-1898, Social welfare D kept).'),
 ('siam_slavery', 'enwiki "Slavery in Thailand" (abolition by stages 1874-1905); Suan Sunandha Rajabhat University, "1st April 1905" (slaves more than a third of the population before the reforms) (read through search extracts, S432)',
  'https://en.wikipedia.org/wiki/Slavery_in_Thailand',
  'The act of 1874 freed those born into slavery from 1868 at the age of 21; the act of 1905 ended debt slavery. Source for S432 D13 (Siam 1868-1910, Social welfare).'),
 ('ottoman_ww1_losses', 'enwiki "Casualties of the Armenian genocide" (0.6-1.5 million), "Ottoman casualties of World War I" (Greek and Assyrian deportations, famine); Beşikçi in 1914-1918-online (18.5 million counted in 1914) (read through search extracts, S432)',
  'https://encyclopedia.1914-1918-online.net/article/war_losses_ottoman_empiremiddle_east',
  'Civilian deaths in Anatolia, Syria and Iraq during the war, the Armenian genocide among them. Source for S432 D9 (the Ottoman Empire 1908-1918, Social welfare D kept).'),
 ('hamidian_massacres', 'enwiki "Hamidian massacres" (80,000-300,000 dead, 1894-1897; up to 25,000 Assyrians); Britannica, "Hamidian massacres" (read through search extracts, S432)',
  'https://en.wikipedia.org/wiki/Hamidian_massacres',
  'Massacres of Armenians, mostly 1894-1896. Source for S432 D9 (the Ottoman Empire 1878-1908, Social welfare D to C).'),
 ('boer_camps', 'enwiki "Second Boer War concentration camps" (27,927 Boers, about 20,000 Africans); University of Warwick camp morbidity project (about 25,000 white deaths verified) (read through search extracts, S432)',
  'https://en.wikipedia.org/wiki/Second_Boer_War_concentration_camps',
  'Deaths in the white and black camps of both republics and the colonies, 1900-1902. Source for S432 D10 (the South African Republic and the Orange Free State 1899-1902, Social welfare D to C).'),
 ('serbia_ww1_losses', 'The National Archives (UK), "Europe: Serbia" ("losing a quarter of its population"); The Guardian, First World War deaths by country (16.1 %) (read through search extracts, S432)',
  'https://www.nationalarchives.gov.uk/europe/serbia/',
  'War, typhus (1915) and occupation, 1914-1918. Source for S432 D9 (Serbia 1903-1918, Social welfare D kept).'),
 ('bulgaria_war_losses', 'enwiki "Demographic history of Bulgaria" (about 140,000 died in the Balkan wars and the First World War, 1910-1920) (read through search extracts, S432)',
  'https://en.wikipedia.org/wiki/Demographic_history_of_Bulgaria',
  'War deaths against a population of some 4.3-4.8 million. Source for S432 D9 (Bulgaria 1908-1918, Social welfare D to C).'),
]
RUNGS = {'P00950-03', 'P00974-05', 'P00899-02', 'P00895-13', 'P01033-05', 'P00602-21', 'P01032-06'}
ANCHORS = set()                        # no anchor has its mid-year in 1881-1913
RUNGTXT = ('first set, all six dimensions read against the E09 rungs (the United Kingdom 1815-1867, France 1879-1899, the German Empire 1871-1890, '
           'the United States 1877-1898, Russia 1855-1905, Belgium, the Netherlands, Meiji Japan 1890-1912, Siam, Ethiopia under Menelik, Qing 1861-1895, Chile 1861-1891, Sokoto, Wadai).')
RUNGTXT_ZH = '第一组，六项维度均对照E09阶梯判读。'
LONGSET = set()
LONGNOTE = {}
GOVNOTE = {}
NAMEONLY = set()
GOVS = {'P00859-05'}                   # the United Kingdom 1867-1914: Governance S kept on the S test (Westminster model taken up across continents)
VD = ('vdem_v16',)
SRCY = ('enwiki_history_of_slavery_africa',)
LADB = lambda g, e, z, k='ladB': (g, e, z, 'D13', k)
UPM = lambda e, z: ('C', e, z, 'D2', 'upmid')
RULES.update({
 ('tech', 'Standard techniques of the region.'): NOADV,
 ('tech', 'The usual technology of its region.'): NOADV,
 ('cult', 'Ordinary output for a small state.'): ('Letters and churches in the common forms of its age; no work of note.', '文字与教堂循当世通行之式；无著名作品。'),
 ('soc', 'Ordinary for its region and time.'): ORD,
 ('soc', 'Ordinary for the region.'): ORD,
 ('econ', 'Ordinary for the region and time.'): AGR,
})

# ================================================================ FIRST SET (105 phases; seven E09 rungs; no anchor in the scope)
FIRST = {}
REST = {}
REST_CELLS = {}
# ---- Caribbean and Central America
P('P01026-02', '- 0 0 - 0', 'Order weak: the civil wars of 1902-1904 and 1911-1914; Succession weak: Cáceres murdered (1911) and the coups that followed.',
  '秩序为弱：1902—1904与1911—1914年内战；更替为弱：卡塞雷斯遇刺（1911年）及政变。', {
  'econ': ('D', 'The default on the foreign debt brought the US customs receivership (1905): a breakdown inside the phase (§4.1 D).', '外债违约致美国接管海关（1905年）：本阶段内之崩坏（§4.1 D）。', 'D2', 'brk'),
  'mil': PAT('The United States ran the customs from 1905 and landed marines (1903-1904, 1912, 1916) (§4.2 D: power named).', '美国自1905年掌管海关，屡派陆战队登陆（1903—1904、1912、1916年）。')}, VD)
P('P02457-03', '0 0 0 0 0', 'Tests ordinary: generals governed under the Speaking Cross for three decades; no schism or civil war recorded.',
  '五项皆一般：诸将于“会说话之十字架”下治理三十年；未见分裂或内战。', {
  'tech': ('C', 'Firearms bought in British Honduras and milpa farming were the ordinary toolkit; lacking an arms industry is not lacking a technique (G1).', '自英属洪都拉斯购入之枪械与玉米田耕作为通行技术；无军火工业不等于缺少技术（G1）。', 'D4', 'recv')})
P('P00999-04', '+ + 0 0 +', "Order: the Pax Porfiriana kept by the rurales; Administration: Limantour's balanced budgets from 1895; Integration: territory 96 % under control (V-Dem).",
  '秩序：乡警维持之“波菲里奥和平”；行政：利曼图尔之平衡预算；整合：控制领土96%（V-Dem）。', {
  'econ': ('B', "Limantour's balanced budgets (from 1895) and the monetary reform of 1905, with 19,000 km of railways; income per head 40th pct.", '利曼图尔之平衡预算（1895年起）与1905年币制改革，铁路一万九千公里；人均收入第40百分位。', 'D2', 'fiscB'),
  'cult': ('B', "Posada's prints and the modernista poets Gutiérrez Nájera and Nervo: work above the common forms, not taken up abroad (§4.3 B).", '波萨达之版画与现代主义诗人古铁雷斯·纳赫拉、内尔沃：高于通行之作，未为外国取法（§4.3 B）。', 'D3', 'row'),
  'tech': ADOPT('Railways, the telegraph and electric light were built with foreign capital and engineers and used as elsewhere (G3.1).', '铁路、电报与电灯以外国资本与工程师建成，使用如他处（G3.1）。'),
  'soc': VDL("Life expectancy in the world's bottom fifth (9th pct, V-Dem); debt peonage on the southern estates (G9).", '预期寿命居世界末五分之一（第9百分位，V-Dem）；南部庄园之债务劳役（G9）。')}, VD)
P('P00986-02', '0 0 0 0 +', 'Integration: the Mosquito Coast brought under Managua (1894); the revolution of 1893 opens the phase; the other tests ordinary.',
  '整合：蚊子海岸归于马那瓜（1894年）；1893年革命为本阶段之始；余项一般。', {
  'soc': VDL("Life expectancy in the world's bottom fifth (9th pct, V-Dem); the separation of church and state is a reform (G9).", '预期寿命居世界末五分之一（第9百分位，V-Dem）；政教分离属改革（G9）。')}, VD)
P('P00986-10', '0 0 0 0 +', "Integration: the Mosquito Coast held under Managua; Zelaya's risings of 1899 put down; the other tests ordinary.",
  '整合：蚊子海岸归马那瓜统辖；1899年之起事被平定；余项一般。', {
  'mil': PEER('Beat Honduras at Namasigüe and took Tegucigalpa (1907): first in Central America, not beside the leaders.', '于纳马西圭败洪都拉斯并取特古西加尔巴（1907年）：中美洲之首，未及领先者。'),
  'soc': VDL("Life expectancy in the world's bottom fifth (8th pct, V-Dem); coffee and railways did not reach most people (G9).", '预期寿命居世界末五分之一（第8百分位，V-Dem）；咖啡与铁路未及多数人（G9）。')}, VD)
P('P00991-09', '- 0 0 - 0', "Order weak: the civil wars of 1903 and 1907-1911; Succession weak: Bonilla's coup (1903) and his fall to Nicaragua (1907).",
  '秩序为弱：1903与1907—1911年内战；更替为弱：博尼利亚政变（1903年），后为尼国所逐。', {
  'mil': OVR('Nicaraguan troops took Tegucigalpa and installed Dávila (1907) (§4.2 D: invader named).', '尼加拉瓜军取特古西加尔巴并扶立达维拉（1907年）（§4.2 D：写明侵略者）。')}, VD)
P('P01052-05', '0 0 0 0 0', 'Tests ordinary: a founding junta governed for three months until the constitution of 1904.',
  '五项皆一般：建国执政委员会治理三月，至1904年宪法。', {
  'mil': PAT('Its independence was guarded by US warships and the Hay-Bunau-Varilla treaty (1903) (§4.2 D: patron named).', '其独立赖美国军舰与海—比条约（1903年）保护（§4.2 D：写明保护者）。')}, VD)
P('P00986-11', '- 0 0 - 0', "Order weak: Estrada's rising (1909-1910) and Mena's revolt (1912); Succession weak: Zelaya, Madriz and Estrada fell within three years.",
  '秩序为弱：埃斯特拉达起事（1909—1910年）与梅纳之叛（1912年）；更替为弱：三年三元首倒台。', {
  'mil': PAT('Kept by the United States: the Dawson agreements (1910) and the marines who landed in 1912 (§4.2 D: patron named).', '赖美国维持：道森协定（1910年）与1912年登陆之海军陆战队（§4.2 D：写明保护者）。'),
  'soc': VDL("Life expectancy in the world's bottom fifth (6th pct, V-Dem); debt and the civil war (G9).", '预期寿命居世界末五分之一（第6百分位，V-Dem）；债务与内战（G9）。')}, VD)
P('P00999-19', '- 0 0 - -', "Order weak: the Constitutionalist war; Succession weak: Madero murdered in Huerta's coup (1913); Integration weak: the north held by the rebels.",
  '秩序为弱：护宪战争；更替为弱：马德罗于韦尔塔政变中遇害（1913年）；整合为弱：北方为起事者所据。', {
  'econ': ('D', 'The civil war and the default on the foreign debt (1914): a breakdown inside the phase (§4.1 D).', '内战与外债违约（1914年）：本阶段内之崩坏（§4.1 D）。', 'D2', 'brk'),
  'mil': OVR('US forces occupied Veracruz (1914) as the Constitutionalists advanced (§4.2 D: invader named).', '护宪军推进之际美军占领韦拉克鲁斯（1914年）（§4.2 D：写明侵略者）。'),
  'soc': VDL("Life expectancy in the world's bottom fifth (9th pct, V-Dem); political murders are repression, not graded (G9).", '预期寿命居世界末五分之一（第9百分位，V-Dem）；政治谋杀属镇压，不计（G9）。')}, VD)
# ---- Central Africa
P('P02333-02', '0 0 0 0 +', "Integration: the conquered Mbum and Laka lands held under the lamido; the princes' plots put down; the other tests ordinary.",
  '整合：所征服之姆布姆与拉卡之地归拉米多统辖；诸王子之谋被平；余项一般。', {
  'mil': PEER('Wars on the Mbum and the Laka and raids south for captives: one of the strongest lamidates, first among its neighbours.', '征伐姆布姆与拉卡，南下掳人：最强之拉米多国之一，邻邦之首。'),
  'soc': ('D', "Slaves were a quarter to a half of the people of the Sokoto Caliphate, Adamawa's lamidates included (Lovejoy); captives held at Rey (G9.1).", '索科托哈里发国（含阿达马瓦诸拉米多国）四分之一至一半人口为奴（洛夫乔伊）；雷城蓄俘（G9.1）。', 'D8', 'shr')}, SRCL)
P('P02342-01', '0 - 0 0 -', 'Administration weak: river posts run from Brussels; Integration weak: most of the claimed land and the Arab east outside control.',
  '行政为弱：沿河据点由布鲁塞尔管理；整合为弱：所主张之地大半及东部阿拉伯区不受控制。', {
  'soc': ('C', 'Forced porterage and the eastern slave raids are named, but the measured losses fall under the rubber regime from 1892 (G9.2).', '写明强迫搬运与东部劫奴，然可计之损失属1892年后之橡胶制度（G9.2）。', 'D9', 'cfsC')}, ('congo_free_state_decline',))
P('P00811-06', '- 0 0 - -', 'Order weak: the succession war; Succession weak: five pretenders killed; Integration weak: the realm divided between rival kings.',
  '秩序为弱：继承之战；更替为弱：五名争位者被杀；整合为弱：国土为对立之王所分。', {
  'econ': ('D', 'The succession war and the raiders cut the caravan routes: a breakdown inside the phase (§4.1 D).', '继承之战与劫掠者截断商路：本阶段内之崩坏（§4.1 D）。', 'D2', 'brk'),
  'mil': CIV('The succession war and the division are read under Governance (G3.1); no outside invader is named.', '继承之战与分裂于治理中判读（G3.1）；未见外敌。'),
  'soc': NOS('the Luba', 'Slave raiding and sales to the caravans are named', '写明劫奴并售与商队', '卢巴')})
P('P00758-08', '- 0 0 0 -', 'Order weak: the Chokwe held the Musumba; Integration weak: the king ruled from the countryside; the other tests ordinary.',
  '秩序为弱：乔奎人据王都；整合为弱：国王避居乡间；余项一般。', {
  'econ': ('D', 'The Chokwe held the capital and took the caravan trade: a breakdown inside the phase (§4.1 D).', '乔奎人据都城并夺商队贸易：本阶段内之崩坏（§4.1 D）。', 'D2', 'brk'),
  'mil': OVR('The Chokwe beat Mushid at Kawend and occupied the capital, 1887-1898 (§4.2 D: invader named).', '乔奎人于卡文德败穆希德，1887—1898年占据都城（§4.2 D：写明侵略者）。'),
  'soc': NOS('the Lunda', 'Slave raiding and sales to the caravans are named', '写明劫奴并售与商队', '隆达')})
P('P00684-02', '0 + 0 0 0', "Administration: Njoya's court officials kept the kingdom's records in his script; the regency passed to him by rule; the other tests ordinary.",
  '行政：恩乔亚之宫廷官员以其文字记录国事；摄政依规传位于他；余项一般。', {
  'cult': ('B', "Njoya's Bamum script (about 1896) and his history of the kingdom: one court's creation, not taken up by other peoples (A test, 3).", '恩乔亚之巴穆姆文字（约1896年）及其所撰王国史：一宫廷之创造，未为他族取法（A的检验，3）。', 'D3', 'one'),
  'tech': ('C', 'The script is credited under Culture (G3.1); farming, smithing and royal crafts were the ordinary toolkit.', '文字计入文化（G3.1）；农耕、锻冶与王室工艺为通行技术。', 'D4', 'g31')})
P('P02333-03', '- 0 0 - 0', "Order weak: flight before the Germans; Succession weak: Mal Hamadou's succession by parricide.",
  '秩序为弱：在德军前奔逃；更替为弱：马勒·哈马杜弑父继位。', {
  'mil': ('D', 'Taken by the Germans after the bombardment of Rey (1901), which fills the short phase (§4.2 D: invader named).', '德军炮击雷城后取之（1901年），占满本短阶段（§4.2 D：写明侵略者）。', 'D1', 'occd2'),
  'soc': ('D', "Slaves were a quarter to a half of the people of the Sokoto Caliphate, Adamawa's lamidates included (Lovejoy) (G9.1).", '索科托哈里发国（含阿达马瓦诸拉米多国）四分之一至一半人口为奴（洛夫乔伊）（G9.1）。', 'D8', 'shr')}, SRCL)
# ---- Central Europe
P('P01003-02', '+ 0 + + +', 'Order: no revolt; Law: the federal code of obligations (1881); Succession: the Federal Council elected by rule; Integration: four languages and both faiths held.',
  '秩序：无叛乱；法令：联邦债法（1881年）；更替：联邦委员会依规选举；整合：四种语言与两教皆合。', {
  'econ': ('A', 'Chemicals at Basel, machinery, banking and the Gotthard line (1882); income per head 93rd pct (V-Dem): with Britain and the US.', '巴塞尔化工、机械、银行与戈特哈德铁路（1882年）；人均收入第93百分位（V-Dem）：与英美并列。', 'D2', 'cmpE'),
  'tech': ('A', "Brown Boveri's and Oerlikon's power transmission and turbines and Sulzer's diesels: with Germany and the US at the frontier.", '布朗—勃法瑞与厄利孔之输电与涡轮、苏尔寿之柴油机：与德美同居前沿。', 'D4', 'cmp'),
  'soc': ('B', 'The Federal Factory Act (1877) and free compulsory schooling; life expectancy 90th pct (V-Dem) (G9.3).', '联邦工厂法（1877年）与免费义务教育；预期寿命第90百分位（V-Dem）（G9.3）。', 'D12', 'sch3')}, VD)
P('P01028-05', '+ + + 0 0', 'Order: no revolt of note; Administration: the dual ministries and decennial censuses; Law: the codes and courts of both halves.',
  '秩序：无重大叛乱；行政：二元内阁与十年一次之普查；法令：两半之法典与法院。', {
  'econ': ('B', 'Bohemian industry, Budapest milling and Škoda; income per head 77th pct (V-Dem), about the upper fifth.', '波希米亚工业、布达佩斯面粉业与斯柯达；人均收入第77百分位（V-Dem），约居上五分之一。', 'D2', 'upE'),
  'mil': PEER('Occupied Bosnia (1878) and held the Dual Alliance with Germany: a great power of the second rank, not beside the leaders.', '占领波斯尼亚（1878年），与德国结两国同盟：二流强国，未及领先者。'),
  'cult': ('A', 'Vienna 1900: Mahler, Klimt and the Secession and Freud, taken up across Europe: with Paris the leading centre (A test).', '一九〇〇年之维也纳：马勒、克里姆特与分离派、弗洛伊德，为欧洲取法：与巴黎同为首要中心（A的检验）。', 'D3', 'cmp'),
  'tech': ('B', "The Ganz ZBD transformer (Budapest, 1885) and Auer von Welsbach's gas mantle: work of more than local importance (§4.4 B).", '冈茨厂ZBD变压器（布达佩斯，1885年）与奥尔之汽灯纱罩：超出本地意义之成就（§4.4 B）。', 'D4', 'fact'),
  'soc': ('B', 'Compulsory schooling and the sickness and accident insurance of 1887-1888; life expectancy 70th pct (V-Dem).', '义务教育与1887—1888年之疾病、工伤保险；预期寿命第70百分位（V-Dem）。', 'D12', 'sch4')}, VD)
P('P01035-02', '+ + + 0 0', 'Order: no revolt; Administration: the Reich offices and five-yearly censuses; Law: the Civil Code (1900) and the Reichsgericht; Succession untested.',
  '秩序：无叛乱；行政：帝国机构与五年普查；法令：民法典（1900年）与帝国法院；更替未经检验。', {
  'econ': ('B', "Europe's largest industrial economy by 1913 (chemicals, steel, electricity); income per head 83rd pct (V-Dem), below the top tenth.", '至1913年为欧洲最大工业经济（化工、钢铁、电气）；人均收入第83百分位，未及前十分之一。', 'D2', 'topE'),
  'mil': ('A', "The strongest army in Europe and the second navy after Britain's (Tirpitz, 1898-1912): with Britain the leading powers (A test).", '欧洲最强之陆军与仅次于英国之海军（蒂尔皮茨，1898—1912年）：与英国同为领先强国（A的检验）。', 'D1', 'cmp'),
  'cult': ('A', 'Thomas Mann, Max Weber, Expressionism and the German universities, taken up across Europe and America: with Paris the leading centre.', '托马斯·曼、马克斯·韦伯、表现主义与德意志诸大学，为欧美所取法：与巴黎同为首要中心。', 'D3', 'cmp'),
  'tech': ('S', 'Haber-Bosch (1909-1913), X-rays (1895), quantum theory and the electrical and chemical industries spread across continents and lasted.', '哈伯—博施法（1909—1913年）、X射线（1895年）、量子论与电气化工工业遍及各洲且持久。', 'D4', 'stest'),
  'soc': ('B', 'Social insurance and compulsory schooling through the phase; life expectancy 79th pct (V-Dem), below the top tenth (S427 D4).', '社会保险与义务教育贯穿本阶段；预期寿命第79百分位（V-Dem），未及前十分之一（S427 D4）。', 'D12', 'topS')}, VD)
P('P01028-06', '+ + + 0 0', 'Order: no revolt; Administration: the dual ministries and the census of 1910; Law: the codes and courts; obstruction in parliament is not a test (G8).',
  '秩序：无叛乱；行政：二元内阁与1910年普查；法令：法典与法院；议会阻挠非检验项（G8）。', {
  'econ': ('B', 'Bohemian and Austrian industry beside agrarian Hungary; income per head 76th pct (V-Dem), about the upper fifth.', '波希米亚与奥地利工业，匈牙利以农为主；人均收入第76百分位（V-Dem），约居上五分之一。', 'D2', 'upE'),
  'mil': ('C', 'Annexed Bosnia (1908) without war; the war of 1914 came only at the end (§4.2 C).', '兼并波斯尼亚（1908年）而未战；1914年之战至末年方起（§4.2 C）。', 'D1', 'most'),
  'cult': ('A', "Schoenberg's atonal music, Kafka in Prague, Klimt and Schiele, taken up across Europe: with Paris a leading centre (A test).", '勋伯格之无调性音乐、布拉格之卡夫卡、克里姆特与席勒，为欧洲取法：与巴黎同为首要中心（A的检验）。', 'D3', 'cmp'),
  'tech': ('B', "Kaplan's turbine (Brno, 1912) and the engineering schools of Vienna and Prague: work of more than local importance (§4.4 B).", '卡普兰涡轮（布尔诺，1912年）与维也纳、布拉格之工程学院：超出本地意义之成就（§4.4 B）。', 'D4', 'fact'),
  'soc': ('B', 'Compulsory schooling and social insurance in force; life expectancy 72nd pct (V-Dem) (G9.3).', '义务教育与社会保险施行；预期寿命第72百分位（V-Dem）（G9.3）。', 'D12', 'sch4')}, VD)

# ---- East Africa
P('P00594-08', '0 + 0 0 +', 'Administration: provinces, districts and hills under appointed chiefs; Integration: Gisaka and the western lands brought under the court.',
  '行政：省、区与山丘由委任酋长治理；整合：吉萨卡与西部诸地归于王廷。', {
  'mil': PEER("Rwabugiri's standing armies conquered Gisaka and raided Nkore, Burundi and Ijwi: first among its neighbours, not beside the leaders.", '鲁瓦布吉里之常备军征服吉萨卡，劫掠恩科雷、布隆迪与伊朱伊：邻邦之首，未及领先者。'),
  'soc': ('C', 'Uburetwa labour dues were laid on Hutu cultivators; dues owed by free tenants are a rent, not bondage (G9.1).', '乌布雷特瓦劳役加于胡图农户；自由佃户之劳役属地租，非人身依附（G9.1）。', 'D7', 'robot')})
P('P02359-04', '0 0 0 - 0', "Succession weak: the princes' war on Mutambuka's death; the other tests ordinary.",
  '更替为弱：穆坦布卡死后诸王子之战；余项一般。', {
  'mil': ('C', "Rwabugiri's raids (1881) and rinderpest struck it, but no outside power held it (S427 D5).", '鲁瓦布吉里之劫掠（1881年）与牛瘟俱至，然未为外部势力所据（S427 D5）。', 'D1', 'pat5'),
  'soc': ('C', 'Hereditary clientship tied cultivators to herders; it is not bondage, and no share or toll is recorded (G9.1, G9.3).', '世袭庇护关系使农户依附牧主；此非人身依附，亦未见比例或死亡数（G9.1、G9.3）。', 'D7', 'robot')})
P('P02361-04', '- 0 0 - -', "Order weak: Semboja's wars with the Vugha kings; Succession weak: kings made and unmade from Mazinde; Integration weak: the kingdom split.",
  '秩序为弱：森博贾与武加诸王之战；更替为弱：诸王由马津德立废；整合为弱：王国分裂。', {
  'soc': NOS('the Shambaa', 'Raids, captives and slaving through Pangani are named', '写明劫掠、俘虏与经潘加尼之贩奴', '尚巴')})
P('P00680-07', '0 + + 0 0', 'Administration: provinces under appointed governors and the guarded frontier gates; Law: the king toured to enforce his laws.',
  '行政：诸省由委任总督治理，边门设守；法令：国王巡行以执其法。', {
  'econ': ONE('B', 'Coffee, civet and slaves sold through the Gibe markets: one trade, B at most (S416 D5).', '咖啡、麝香与奴隶经吉贝诸市输出：单一贸易，至多B（S416 D5）。'),
  'mil': PEER("Repulsed Menelik's invasions of 1890 and 1893 before falling in 1897: first among its neighbours.", '击退孟尼利克1890与1893年之入侵，至1897年方陷：邻邦之首。'),
  'tech': ('C', 'Old firearms against rifles are Military (G3.1); farming, weaving and ironwork were the ordinary toolkit.', '旧式火器对步枪属军事（G3.1）；农耕、纺织与铁器为通行技术。', 'D4', 'g31a'),
  'soc': NOS('Kaffa', 'Slave raiding and a slave-exporting trade are named', '写明劫奴与输奴贸易', '卡法')})
P('P00885-03', '0 0 0 0 -', 'Integration weak: reduced to the Eidagale as the other clans broke away under Egypt and Britain; the other tests ordinary.',
  '整合为弱：其余氏族于埃及与英国治下脱离，仅余艾达加莱；余项一般。', {
  'cult': G3C('Gabay poetry and Islamic learning were shared by all the Somali clans (G3); no work of its own is named.', '加贝体诗歌与伊斯兰学问为索马里各氏族所共有（G3）；未见其自身之作。')})
P('P02357-03', '- 0 0 - -', 'Order weak: the seven-sided civil war; Succession weak: rival claimants to the sultanate; Integration weak: chiefs acting alone.',
  '秩序为弱：七方之内战；更替为弱：苏丹之位争夺；整合为弱：诸酋各自为政。', {
  'cult': G3C('Islamic learning and letters were shared with the other coastal sultanates (G3); no work of its own is named.', '伊斯兰学问与斯瓦希里文学为沿岸所共有（G3）；未见其自身之作。'),
  'soc': NOS('Angoche', 'Slave trading and slave labour are named', '写明贩奴与奴隶劳作', '安戈谢')})
P('P00853-03', '', '', '', {
  'soc': NOS('the Geledi', 'Slaves worked the Shabelle river farms', '写明奴隶耕作谢贝利河农田', '格勒迪')})
P('P02364-03', '0 0 0 - -', 'Succession weak: the house divided into the rival lines of Cikusi and Chifisi; Integration weak: the kingdom split between them.',
  '更替为弱：王室分为奇库西与奇菲西两支；整合为弱：王国为二者所分。', {
  'mil': PEER("Raided the Shire Highlands and the lowlands (1882) and taxed the Yao and Mang'anja: first among its neighbours.", '劫掠夏尔高地与低地（1882年），向尧人与曼甘贾人征贡：邻邦之首。'),
  'soc': NOS('the Maseko', 'Raids, captives and slaving are named', '写明劫掠、俘虏与贩奴', '马塞科')})
P('P00893-05', '- 0 0 - -', 'Order weak: war between the two sultans; Succession weak: rival sultans from 1879; Integration weak: the country divided between them.',
  '秩序为弱：两苏丹之战；更替为弱：1879年起二苏丹并立；整合为弱：国土为二者所分。', {
  'mil': CIV('The war between the two sultans is read under Governance (G3.1); no outside invader is named.', '两苏丹之战于治理中判读（G3.1）；未见外敌。'),
  'cult': G3C('Gabay poetry and Islamic learning were shared by all the Somali clans (G3); no work of its own is named.', '加贝体诗歌与伊斯兰学问为索马里各氏族所共有（G3）；未见其自身之作。')})
P('P02360-02', '0 + 0 0 +', "Administration: Mkwawa's appointed governors and the fortress capital at Kalenga; Integration: the conquered chiefdoms held.",
  '行政：姆夸瓦委任之总督与卡伦加要塞都城；整合：所征服之诸酋邦稳固。', {
  'mil': PEER("Mkwawa's regiments raided from Ugogo to the Rufiji and the caravan routes: first among its neighbours, not beside the leaders.", '姆夸瓦之兵团自乌戈戈劫掠至鲁菲吉及商路：邻邦之首，未及领先者。'),
  'soc': NOS('the Hehe', 'Raids, captives and slaving are named', '写明劫掠、俘虏与贩奴', '赫赫')})
P('P00627-10', '- 0 0 - 0', 'Order weak: the wars of religion; Succession weak: Mwanga deposed (1888), Kiwewa and Kalema set up, Mwanga restored (1889).',
  '秩序为弱：宗教战争；更替为弱：姆旺加被废（1888年），二王相继被立，姆旺加复位（1889年）。', {
  'mil': CIV('The wars between Christian and Muslim parties are read under Governance (G3.1); Lugard came only at the end (1890).', '基督教与穆斯林派系之战于治理中判读（G3.1）；卢加德至末年方至（1890年）。'),
  'cult': G3C('Christian and Muslim conversion and the mission schools are hosted religion and policy (G3); no work of its own is named.', '基督教与伊斯兰之皈依及教会学校属所容之宗教与政策（G3）；未见其自身之作。')})
P('P00602-21', '0 + 0 0 +', 'Administration: the first ministries (1907) and governors over the southern provinces; Integration: the conquered south held under garrisons.',
  '行政：首批部会（1907年）与南方诸省之总督；整合：所征服之南方以驻军维持。', {
  'econ': ('D', "Income per head in the world's bottom fifth (2nd pct, V-Dem), despite the Bank of Abyssinia (1905) and the Djibouti railway.", '人均收入居世界末五分之一（第2百分位，V-Dem），虽有阿比西尼亚银行（1905年）与吉布提铁路。', 'D13', 'ethE'),
  'mil': LADB('B', 'Beat Italy at Adwa (1896) and doubled its territory: the strongest African state, not a world power (the ladder).', '于阿杜瓦败意大利（1896年），领土倍增：非洲最强之国，非世界强国（依阶梯）。'),
  'cult': ('B', "Afawarq's Tobbya (1908), the first Amharic novel, and the churches of Entoto and Addis Ababa: above the common forms.", '阿法沃克之《托比亚》（1908年，首部阿姆哈拉语小说）与恩托托及亚的斯亚贝巴之教堂：高于通行之式。', 'D13', 'rungE9'),
  'tech': LADB('C', 'The telegraph, telephone and railway were built by foreign firms and used as elsewhere: the ordinary toolkit (G3.1; the ladder).', '电报、电话与铁路由外国公司修建，使用如他处：通行技术（G3.1；依阶梯）。'),
  'soc': ('D', 'The Great Famine of 1888-1892 killed about two million, up to a third (Pankhurst), and the phase ran on; slave raiding in the south.', '1888—1892年大饥荒致约二百万人死亡，多至三分之一（潘克赫斯特），阶段延续；南方劫奴。', 'D9', 'ethD')}, VD + ('ethiopia_famine_1888',))
P('P02360-03', '0 0 0 0 +', 'Integration: Mkwawa held the chiefs through the German war; the other tests ordinary.',
  '整合：对德战争中姆夸瓦维系诸酋；余项一般。', {
  'econ': ('D', 'The German war and the storming of Kalenga (1894) laid Uhehe waste: a breakdown inside the phase (§4.1 D).', '对德战争与卡伦加被攻陷（1894年）使乌赫赫残破：本阶段内之崩坏（§4.1 D）。', 'D2', 'brk'),
  'mil': PEER("Destroyed Zelewski's German column at Lugalo (1891) and held out until Kalenga fell (1894): first among its neighbours.", '于卢加洛歼灭泽勒夫斯基之德军纵队（1891年），坚守至卡伦加陷落（1894年）：邻邦之首。'),
  'soc': CAT('War and scorched earth are named, but no share of the people lost is recorded for these years (G9.2).', '写明战争与焦土，然此数年未见人口损失比例（G9.2）。')})
P('P02353-01', '0 + 0 0 0', "Administration: the Sayyid's Khususi council, treasury and forts; the other tests ordinary.",
  '行政：赛义德之胡苏西议事会、库藏与堡垒；余项一般。', {
  'mil': PEER('Held off British, Italian and Ethiopian expeditions (1901-1904) and won the Nugaal (1905): first among its neighbours, not beside the leaders.', '抵御英、意、埃塞俄比亚之远征（1901—1904年），得努加尔（1905年）：邻邦之首，未及领先者。'),
  'cult': ('B', "The Sayyid's poems, classics of Somali literature: one poet, however fine, is B at most (A test, 3).", '赛义德之诗为索马里文学经典：一位诗人无论多出色，至多B（A的检验，3）。', 'D3', 'one1'),
  'soc': ('C', "The famine and clan wars that cost a third of the protectorate's men came after 1910; no earlier toll of a tenth (G4.1).", '使保护地男子丧失三分之一之饥荒与氏族战争在1910年后；此前未见十分之一之死亡。', 'D9', 'dervC')})
# ---- East Asia
P('P01032-06', '+ + + + 0', 'Order: no rising; Administration: the examined bureaucracy and the koseki; Law: the codes of 1890-1898 and courts; Succession: 1912 by the Imperial House Law.',
  '秩序：无起事；行政：考任官僚与户籍；法令：1890—1898年法典与法院；更替：依皇室典范。', {
  'econ': LADB('B', 'Textile mills, Yawata steel (1901) and the gold standard (1897); income per head 50th pct (V-Dem): B by the ladder.', '纺织厂、八幡制铁（1901年）与金本位（1897年）；人均收入第50百分位：依阶梯为B。'),
  'mil': ('A', 'Beat Qing (1895) and Russia (1905), the first Asian victory over a European great power: among the leading powers (A test).', '胜清（1895年）与俄（1905年），亚洲首次战胜欧洲强国：跻身领先强国（A的检验）。', 'D1', 'cmp'),
  'cult': ('B', "Sōseki and the Meiji novel and Okakura's Nihonga school: above the common forms, not yet taken up abroad.", '夏目漱石与明治小说、冈仓天心之日本画派：高于通行之式，尚未为外国取法。', 'D13', 'rungE9'),
  'tech': ('B', "Japanese-built ships and railways and Kitasato's bacteriology: work of more than local importance, short of the frontier.", '日本自造之船舶与铁路、北里柴三郎之细菌学：超出本地意义之成就，未至前沿。', 'D13', 'rungE9'),
  'soc': ('B', 'Compulsory schooling with enrolment over 90 % by 1905; life expectancy 70th pct (V-Dem) (G9.3).', '义务教育，至1905年入学率逾90%；预期寿命第70百分位（V-Dem）（G9.3）。', 'D12', 'sch4')}, VD)
P('P00831-12', '- 0 0 0 0', 'Order weak: the Boxer rising (1900) and the risings of 1911; the New Policies and the regency of 1908 kept the other tests ordinary.',
  '秩序为弱：义和团（1900年）与1911年诸起事；新政与1908年之摄政使余项维持一般。', {
  'econ': VDE("Income per head in the world's bottom fifth (2nd pct, V-Dem); the Boxer indemnity (1901) burdened it for decades.", '人均收入居世界末五分之一（第2百分位，V-Dem）；庚子赔款（1901年）负担数十年。'),
  'mil': OVR("The Eight-Nation Alliance took Beijing (1900), after Japan's victory of 1895 (§4.2 D: invaders named).", '八国联军攻占北京（1900年），在日本1895年之胜后（§4.2 D：写明侵略者）。'),
  'soc': CAT('Boxer violence and the famine of 1906-1907 are named, but no toll of a tenth of some 400 million (G9.2 reading 2).', '写明义和团之暴力与1906—1907年饥荒，然未及四亿之十分之一（G9.2读法二）。')}, VD)
# ---- Eastern Europe
P('P00600-17', '- + 0 0 0', "Order weak: the revolution of 1905-1907 and Stolypin's murder (1911); Administration: the land-settlement commissions and the census apparatus.",
  '秩序为弱：1905—1907年革命与斯托雷平遇刺（1911年）；行政：土地整理委员会与普查机构。', {
  'econ': UPM('The fastest industrial growth in Europe (1908-1913), but income per head 61st pct (V-Dem), below the upper fifth.', '欧洲最快之工业增长（1908—1913年），然人均收入第61百分位（V-Dem），未及上五分之一。'),
  'mil': PEER('The largest army in Europe, rebuilt after 1905; the Brusilov offensive (1916) beside the losses of 1915: below the leaders.', '欧洲最大之陆军，1905年后重建；布鲁西洛夫攻势（1916年）与1915年之损失并见：未及领先者。'),
  'cult': ('A', "Stanislavski's theatre, the Silver Age poets and Scriabin, taken up across Europe and America: with Paris and Vienna (A test).", '斯坦尼斯拉夫斯基之戏剧、白银时代诗人与斯克里亚宾，为欧美取法：与巴黎、维也纳并列（A的检验）。', 'D3', 'cmp'),
  'tech': ('B', "Sikorsky's four-engined Ilya Muromets (1913) and Pavlov's physiology: work of more than local importance (§4.4 B).", '西科尔斯基之四发客机（1913年）与巴甫洛夫生理学：超出本地意义之成就（§4.4 B）。', 'D4', 'fact'),
  'soc': ('C', 'Worker insurance (1912) and zemstvo schools; war losses of 1914-1917 under a tenth; life expectancy 48th pct (V-Dem).', '工人保险（1912年）与地方自治会学校；1914—1917年战损不足十分之一；预期寿命第48百分位。', 'D9', 'fact')}, VD)
# ---- North Africa
P('P01041-01', '0 0 0 0 +', "Integration: the Mahdi's emirs held the Sudan from Kordofan to the Nile; the other tests ordinary.",
  '整合：马赫迪之埃米尔据有自科尔多凡至尼罗河之苏丹；余项一般。', {
  'econ': ('D', "The war and the sieges of El Obeid and Khartoum broke the Turkiyya's trade and revenue: a breakdown inside the phase (§4.1 D).", '战争与欧拜伊德、喀土穆之围摧毁土耳其—埃及时期之贸易与税收：本阶段内之崩坏（§4.1 D）。', 'D2', 'brk'),
  'mil': PEER("Destroyed Hicks's army (1883) and took Khartoum (1885): master of the Sudan, not beside the leaders.", '歼灭希克斯之军（1883年），攻取喀土穆（1885年）：据有苏丹，未及领先者。'),
  'cult': ('B', "The Mahdi's ratib and proclamations founded a new religious movement across the Sudan: above the common forms.", '马赫迪之祷文与诏令开创遍及苏丹之新宗教运动：高于通行之式。', 'D3', 'row')})
# ---- North America
P('P00895-13', '0 + + + 0', "Administration: the Pendleton civil service (1883) and the census; Law: federal and state courts; Succession: Garfield's murder (1881) passed by the constitution.",
  '行政：彭德尔顿文官制（1883年）与普查；法令：联邦与州法院；更替：加菲尔德遇刺后依宪法交接。', {
  'econ': ('A', 'The largest industrial output by the 1890s (steel, oil, railways); income per head 98th pct (V-Dem): with Britain.', '至1890年代工业产出居首（钢铁、石油、铁路）；人均收入第98百分位（V-Dem）：与英国并列。', 'D2', 'cmpE'),
  'mil': ('C', 'A small army after the Sioux and Apache wars and a steel navy from 1883; no war with a power before 1898 (§4.2 C).', '苏族与阿帕奇之战后陆军规模小，1883年起建钢铁海军；1898年前未与强国交战（§4.2 C）。', 'D13', 'rungE9'),
  'cult': ('B', 'Twain and Henry James and the Chicago skyscraper: above the common forms, short of Paris and Germany.', '马克·吐温与亨利·詹姆斯、芝加哥摩天楼：高于通行之式，未及巴黎与德意志。', 'D13', 'rungE9'),
  'tech': ('S', "Edison's light and power stations, Bell's telephone and Westinghouse's alternating current spread across continents and lasted.", '爱迪生之电灯与电站、贝尔之电话与西屋之交流电传遍各大洲且影响持久。', 'D4', 'stest'),
  'soc': ('B', 'Common schools in every state; life expectancy 86th pct (V-Dem); Jim Crow is repression, not graded (G9).', '各州皆有公立学校；预期寿命第86百分位（V-Dem）；吉姆·克劳法属镇压，不计（G9）。', 'D12', 'sch4')}, VD)
# ---- Northern Europe
P('P00409-22', '+ + 0 0 0', "Order: no revolt; Administration: the census and the county offices; Estrup's provisional laws (1885-1894) count only through the tests (G8).",
  '秩序：无叛乱；行政：普查与郡署；埃斯特鲁普之临时法（1885—1894年）只依检验判读（G8）。', {
  'econ': ('B', 'Cooperative dairies and bacon for Britain; income per head 85th pct (V-Dem), in the upper fifth.', '合作社乳业与销英之培根；人均收入第85百分位（V-Dem），居上五分之一。', 'D2', 'upE'),
  'mil': MILC('A small army after 1864, neutral; no war or patron inside the phase (S427 D5).', '1864年后陆军规模小，中立；本阶段内无战事或保护者（S427 D5）。'),
  'cult': ('B', "Brandes's Modern Breakthrough, J. P. Jacobsen and Drachmann: above the common forms, read across Scandinavia.", '勃兰兑斯之“现代突破”、雅各布森与德拉克曼：高于通行之式，斯堪的纳维亚广为阅读。', 'D3', 'row'),
  'soc': ('B', 'General schooling and old-age relief (1891); life expectancy 98th pct (V-Dem) (G9.3).', '普及教育与老年救济（1891年）；预期寿命第98百分位（V-Dem）（G9.3）。', 'D12', 'sch3')}, VD)
P('P00432-19', '+ + + 0 0', "Order: no revolt; Administration: the census and county boards; Law: the codes and courts; the union's end (1905) passed in peace.",
  '秩序：无叛乱；行政：普查与郡府；法令：法典与法院；联合之终结（1905年）和平完成。', {
  'econ': UPM('Iron ore, timber and engineering grew fast, but income per head 73rd pct (V-Dem), below the upper fifth.', '铁矿、木材与工程业增长迅速，然人均收入第73百分位（V-Dem），未及上五分之一。'),
  'mil': MILC('Neutral with a conscript army; no war or patron inside the phase (S427 D5).', '中立，有征兵之军；本阶段内无战事或保护者（S427 D5）。'),
  'cult': ('B', 'Strindberg and Lagerlöf, read and staged across Europe: above the common forms, one literature (A test, 3).', '斯特林堡与拉格洛夫，欧洲广为阅读与上演：高于通行之式，限于一国文学（A的检验，3）。', 'D3', 'row'),
  'tech': ('B', "Nobel's dynamite, de Laval's separator, Wingquist's ball bearing (1907) and Dalén's light: work of more than local importance.", '诺贝尔之炸药、德拉瓦尔之分离机、温奎斯特之滚珠轴承（1907年）与达伦之灯：超出本地意义之成就。', 'D4', 'fact'),
  'soc': ('B', 'The folkskola for all and pensions (1913); life expectancy 100th pct (V-Dem); emigration is not a livelihood measure (G9).', '人人入国民学校与养老金（1913年）；预期寿命第100百分位（V-Dem）；移民非生计指标（G9）。', 'D12', 'sch3')}, VD)
P('P00947-05', '', '', '', {
  'econ': ONE('B', 'One of the largest merchant fleets, with timber and fish exports: shipping, B at most (S416 D5).', '世界最大商船队之一，兼输木材与鱼：航运，至多B（S416 D5）。'),
  'mil': MILC('A small army of its own in the union; no war or patron inside the phase (S427 D5).', '联合中有其自身之小军；本阶段内无战事或保护者（S427 D5）。'),
  'cult': ('A', "Ibsen's drama, Grieg and Munch were taken up across Europe and America: with Paris and Germany in drama and painting (A test).", '易卜生之戏剧、格里格与蒙克为欧美所取法：于戏剧与绘画与巴黎、德意志并列（A的检验）。', 'D3', 'cmp'),
  'soc': ('B', 'The school acts of 1860 and 1889 kept schooling general; life expectancy among the highest recorded (G9.3).', '1860与1889年学校法使教育普及；预期寿命居有记录者最高之列（G9.3）。', 'D12', 'nor')})
# ---- Polynesia
P('P01651-01', '', '', '', {
  'mil': PAT('German, American and British warships and consuls set up and removed kings; Germany installed Tamasese (1887) (§4.2 D: patrons named).', '德、美、英之军舰与领事立废诸王；德国扶立塔马塞塞（1887年）（§4.2 D：写明保护者）。'),
  'tech': ('C', 'Iron tools, boats and mission printing were received and in common use: the ordinary toolkit of its age (G3.1).', '铁器、舟船与教会印刷皆为传入且通行：当世通行技术（G3.1）。', 'D4', 'iron')})
P('P01435-02', '0 + + + 0', 'Administration: the crown land registry and the nobles\' estates; Law: the constitution of 1875 and the codes; Succession: Tupou II (1893) by the constitution.',
  '行政：王室土地登记与贵族领地；法令：1875年宪法与法典；更替：图普二世（1893年）依宪继位。', {
  'mil': MILC('A small defence force; British protection came only at the end (1900) (S427 D5).', '防卫力量小；英国保护至末年方至（1900年）（S427 D5）。'),
  'tech': ('C', 'Iron tools, boats and mission printing were received and in common use: the ordinary toolkit of its age (G3.1).', '铁器、舟船与教会印刷皆为传入且通行：当世通行技术（G3.1）。', 'D4', 'iron'),
  'soc': ('B', 'Every taxpaying man held a land allotment by law and schooling was free and compulsory from 1876 (G9.3).', '依法每名纳税男子分得土地，1876年起免费义务教育（G9.3）。', 'D12', 'fact')})

# ---- Southern Africa
P('P02409-01', '0 0 0 0 0', 'Tests ordinary: a sacred king ruled with his headmen; no revolt or contested succession recorded.',
  '五项皆一般：神圣之王与头人共治；未见叛乱或争位。', {
  'mil': MILC("A small kingdom's levies; no war of conquest against it inside the phase (S427 D5).", '小王国之征兵；本阶段内未遭征服之战（S427 D5）。')})
P('P02390-02', '0 0 0 - 0', "Succession weak: the regency and the disputed succession after Moremi II's minority; the other tests ordinary.",
  '更替为弱：莫雷米二世年幼时之摄政与争位；余项一般。', {
  'mil': PEER('Defeated the Ndebele invasion at Khutiyabasadi (1884): first among its neighbours.', '于库蒂亚巴萨迪击退恩德贝莱之入侵（1884年）：邻邦之首。'),
  'soc': NOS('the Tawana', 'Yei and Mbukushu subjects held as serfs are named', '写明叶伊与姆布库舒臣民为农奴', '塔瓦纳')})
P('P02376-03', '0 0 0 0 +', 'Integration: the neighbouring kingdoms kept subservient to Ekuikui; the other tests ordinary.',
  '整合：邻近诸王国臣服于埃奎奎；余项一般。', {
  'econ': ONE('B', 'The rubber trade of the 1880s brought unprecedented wealth to the Ovimbundu caravans: one trade, B at most (S416 D5).', '1880年代橡胶贸易为奥文本杜商队带来空前财富：单一贸易，至多B（S416 D5）。'),
  'cult': G3C("The American mission's Umbundu texts (1881) are hosted work (G3); ancestor cults in the common forms.", '美国差会之翁本杜语文本（1881年）属所容之作（G3）；祖先崇拜循通行之式。')})
P('P02393-01', '0 0 0 0 0', 'Tests ordinary: an elected head and Volksraad governed for three years until British annexation.',
  '五项皆一般：民选首脑与人民议会治理三年，至英国兼并。', {
  'mil': MILC('A small commando; British annexation came at the end (1885) (S427 D5; G4.1).', '小型民团；英国兼并在末年（1885年）（S427 D5；G4.1）。'),
  'soc': ('C', 'The African majority was excluded from land and citizenship; no share bound or toll of a tenth recorded (G9.1).', '非洲人多数被排除于土地与公民权之外；未见受役比例或十分之一之死亡（G9.1）。', 'D10', 'boerC')})
P('P02394-01', '', '', '', {
  'mil': MILC("A small commando at war with the Barolong; Warren's expedition ended it at the end (1885) (S427 D5; G4.1).", '小型民团与巴罗隆人交战；沃伦远征于末年终结之（1885年）（S427 D5；G4.1）。'),
  'soc': ('C', 'Tswana land seized in the war with the Barolong is named; no share of the people bound or toll of a tenth recorded (G9).', '写明与巴罗隆人交战中夺取茨瓦纳土地；未见受役比例或十分之一之死亡（G9）。', 'D10', 'boerC')})
P('P02379-04', '0 0 - - 0', "Law weak: mutilation and seizure at the chief's will; Succession weak: the vacancy of 1896-1898; the other tests ordinary.",
  '法令为弱：酋长随意肢刑与没收；更替为弱：1896—1898年王位空缺；余项一般。', {
  'econ': ONE('B', 'Slaves and ivory sold to the coast caravans at their height: one trade, B at most (S416 D5).', '奴隶与象牙售与斯瓦希里商队，达于极盛：单一贸易，至多B（S416 D5）。'),
  'soc': NOS('the Bemba', 'Slave raiding and sales to the caravans are named', '写明劫奴并售与商队', '本巴')})
P('P01010-02', '+ + 0 + 0', 'Order: the Jameson Raid (1895-1896) defeated; Administration: the Rand revenue, mining law and state railway; Succession: Kruger re-elected by the constitution.',
  '秩序：挫败詹姆森袭击（1895—1896年）；行政：兰德税收、矿业法与国营铁路；更替：克鲁格连任。', {
  'econ': ONE('B', "The Witwatersrand made it the world's largest gold producer: one resource, B at most (S416 D5).", '威特沃特斯兰德使其成为世界最大产金国：单一资源，至多B（S416 D5）。'),
  'tech': ('B', 'Deep-level mining and the cyanide process, taken up on the Rand (1890) within three years of its invention: early mastery (§4.4 B).', '深层采矿与氰化法，发明三年内即于兰德采用（1890年）：率先掌握（§4.4 B）。', 'D4', 'fact'),
  'soc': ('C', 'The African majority was excluded from land and citizenship and bound by pass laws; no share bound or toll of a tenth recorded (G9.1).', '非洲人多数被排除于土地与公民权之外并受通行证法约束；未见受役比例或十分之一之死亡（G9.1）。', 'D10', 'boerC')})
P('P01044-01', '0 0 0 0 0', "Tests ordinary: a small elected republic on Dinuzulu's grant for four years until it joined the Transvaal.",
  '五项皆一般：据迪努祖鲁所授之地建立之小民选共和国，存四年后并入德兰士瓦。', {
  'mil': MILC('A small commando; no war or patron inside the phase (S427 D5).', '小型民团；本阶段内无战事或保护者（S427 D5）。'),
  'soc': ('C', 'The African majority was excluded from land and citizenship; no share bound or toll of a tenth recorded (G9.1).', '非洲人多数被排除于土地与公民权之外；未见受役比例或十分之一之死亡（G9.1）。', 'D10', 'boerC')})
P('P00842-08', '0 + 0 0 +', 'Administration: Lewanika revived the lilalo councils and the tribute system; Integration: Lukwakwa and the subject peoples held.',
  '行政：勒瓦尼卡复兴利拉洛议事会与贡赋制；整合：卢克瓦克瓦与属民稳固。', {
  'econ': ('C', 'Floodplain farming, cattle and tribute in kind were an ordinary economy; the canals are counted under Technology (G3.1).', '泛滥平原农耕、牛群与实物贡赋为一般经济；运河计入科技（G3.1）。', 'D2', 'g31'),
  'mil': PEER('Conquered Lukwakwa and raided the Ila and Tonga: first in the upper Zambezi.', '征服卢克瓦克瓦，劫掠伊拉与通加：赞比西河上游之首。'),
  'cult': G3C('The Paris Mission schools (1886) are hosted work (G3); royal ceremony in the common forms.', '巴黎差会学校（1886年）属所容之作（G3）；王室仪典循通行之式。'),
  'tech': ('B', 'Canals dug across the floodplain under Lewanika for drainage and boats: works above the common toolkit (§4.4 B).', '勒瓦尼卡治下于泛滥平原开凿排水与行船之运河：高于通行技术之工程（§4.4 B）。', 'D4', 'fact'),
  'soc': NOS('the Lozi', 'Slave raiding and sales to the caravans are named', '写明劫奴并售与商队', '洛齐')})
P('P00993-09', '0 0 0 0 0', "Tests ordinary: Lobengula held the regiments and dealt with the Company by treaty until the war of 1893.",
  '五项皆一般：洛本古拉维系诸兵团，以条约与公司周旋，至1893年之战。', {
  'mil': ENDM("The Company's invasion and Maxim guns took Bulawayo (1893) in the phase's last year: graded on most of its years (G4.1).", '公司入侵以马克沁机枪取布拉瓦约（1893年），在本阶段末年：按多数年份评定（G4.1）。'),
  'soc': ('C', 'The Zansi, Enhla and Holi ranks are a label and raiding for captives is named; no share bound or toll of a tenth (G9, G10).', '赞西、恩赫拉与霍利之等级属标签，写明劫掠俘虏；未见受役比例或十分之一之死亡（G9、G10）。', 'D8', 'noshr')})
P('P01013-06', '', '', '', {
  'soc': ('C', 'The African majority was excluded from land and citizenship and bound by pass laws; no share bound or toll of a tenth recorded (G9.1).', '非洲人多数被排除于土地与公民权之外并受通行证法约束；未见受役比例或十分之一之死亡（G9.1）。', 'D10', 'boerC')})
P('P02380-02', '0 0 0 0 0', 'Tests ordinary: Mpezeni refused treaties and held his regiments until the war of 1898.',
  '五项皆一般：姆佩泽尼拒签条约，维系诸兵团至1898年之战。', {
  'soc': NOS('the Ngoni of Mpezeni', 'Slave raiding and sales to the caravans are named', '写明劫奴并售与商队', '姆佩泽尼之恩戈尼')})
P('P01010-03', '0 - 0 0 -', 'Administration weak: government in the field after Pretoria fell (1900); Integration weak: the towns and railways held by British troops.',
  '行政为弱：比勒陀利亚陷落（1900年）后政府转战于野；整合为弱：城镇与铁路为英军所据。', {
  'econ': ('D', 'Scorched earth burned the farms and the gold mines stopped (1899-1902): a breakdown inside the phase (§4.1 D).', '焦土焚毁农庄，金矿停产（1899—1902年）：本阶段内之崩坏（§4.1 D）。', 'D2', 'brk'),
  'mil': PEER('Beat the British at Colenso (1899) and held a guerrilla war for two years against an empire: B, not beside the leaders.', '于科伦索败英军（1899年），对帝国游击两年：B，未及领先者。'),
  'soc': ('C', 'The camps killed about 28,000 Boers and 20,000 Africans in both republics, about 4 % of some 1.3 million: under a tenth (G9.2).', '集中营于两共和国致约二万八千布尔人与二万非洲人死亡，约占一百三十万之4%：不足十分之一（G9.2）。', 'D10', 'boerC2')}, ('boer_camps',))
P('P01013-03', '0 - 0 0 -', 'Administration weak: government in the field after Bloemfontein fell (1900); Integration weak: the towns and railways held by British troops.',
  '行政为弱：布隆方丹陷落（1900年）后政府转战于野；整合为弱：城镇与铁路为英军所据。', {
  'econ': ('D', 'Scorched earth burned the farms of the Free State (1900-1902): a breakdown inside the phase (§4.1 D).', '焦土焚毁自由邦之农庄（1900—1902年）：本阶段内之崩坏（§4.1 D）。', 'D2', 'brk'),
  'mil': PEER("De Wet's guerrilla war held the British for two years after Bloemfontein fell (1900): B, not beside the leaders.", '德韦特之游击战于布隆方丹陷落（1900年）后牵制英军两年：B，未及领先者。'),
  'soc': ('C', 'The camps killed about 28,000 Boers and 20,000 Africans in both republics, about 4 % of some 1.3 million: under a tenth (G9.2).', '集中营于两共和国致约二万八千布尔人与二万非洲人死亡，约占一百三十万之4%：不足十分之一（G9.2）。', 'D10', 'boerC2')}, ('boer_camps',))
# ---- South America
P('P00971-11', '+ + 0 - 0', "Order: Latorre's rural police ended the caudillo wars; Administration: the civil registry (1879); Succession weak: Latorre's fall (1880) and Santos's rule by force.",
  '秩序：拉托雷之乡警终结军阀之战；行政：民事登记（1879年）；更替为弱：拉托雷下台，桑托斯武力执政。', {
  'econ': ('B', 'Wire fencing and the improved ranches under Latorre; income per head 89th pct (V-Dem), in the upper fifth.', '拉托雷治下之铁丝围栏与改良牧场；人均收入第89百分位（V-Dem），居上五分之一。', 'D2', 'upE'),
  'mil': ('C', 'The army ruled at home; no foreign war or patron inside the phase (S427 D5).', '军队于国内执政；本阶段内无对外战争或保护者（S427 D5）。', 'D1', 'pat5'),
  'cult': ('C', "Varela's school reform is counted under Social welfare (G3.1); letters and churches in the common forms of its age.", '巴雷拉之教育改革计入民生（G3.1）；文字与教堂循当世通行之式。', 'D3', 'g31'),
  'tech': ADOPT('Railways and the telegraph were built by British firms and used as elsewhere (G3.1).', '铁路与电报由英国公司修建，使用如他处（G3.1）。'),
  'soc': ('C', "Varela's free compulsory schooling (1877), but life expectancy 40th pct (V-Dem), not above the middle: C (G9.3).", '巴雷拉之免费义务教育（1877年），然预期寿命第40百分位，未居中位以上：C（G9.3）。', 'D12', 'liv')}, VD)
P('P01022-02', '0 + 0 + +', 'Administration: the censuses (1895, 1914) and the Law 1420 schools; Succession: presidents by the constitution; Integration: Patagonia and the Chaco brought under the state.',
  '行政：普查（1895、1914年）与1420号法令学校；更替：总统依宪交接；整合：巴塔哥尼亚与查科。', {
  'econ': ('B', 'Grain and chilled-beef exports made it one of the richest economies; income per head 87th pct (V-Dem), below the top tenth.', '谷物与冷藏牛肉出口使之跻身最富经济体之列；人均收入第87百分位（V-Dem），未及前十分之一。', 'D2', 'topE'),
  'mil': PEER("Conquered the Pampas and the Chaco (1878-1884) and kept pace with Chile's navy: first among its neighbours.", '征服潘帕斯与查科（1878—1884年），海军与智利并驾：邻邦之首。'),
  'cult': ('B', "Darío's Prosas profanas (Buenos Aires, 1896) and the modernista circle: above the common forms (§4.3 B).", '达里奥之《世俗的圣歌》（布宜诺斯艾利斯，1896年）与现代主义圈子：高于通行之式（§4.3 B）。', 'D3', 'row'),
  'tech': ADOPT('A dense railway network and refrigerated meat ships, built and run with British capital and used as elsewhere (G3.1).', '稠密之铁路网与冷藏运肉船，以英国资本修建经营，使用如他处（G3.1）。'),
  'soc': ('B', 'Free secular compulsory schooling (Law 1420, 1884); life expectancy 64th pct (V-Dem); the Pampas dispossession struck a small part.', '免费世俗义务教育（1420号法令，1884年）；预期寿命第64百分位；潘帕斯之剥夺仅及少数。', 'D12', 'sch4')}, VD)
P('P00971-12', '- 0 0 0 0', "Order weak: Saravia's Blanco rising of 1897; the other tests ordinary.",
  '秩序为弱：萨拉维亚之白党起事（1897年）；余项一般。', {
  'econ': ('B', 'Wool, beef and immigrants through Montevideo; income per head 78th pct (V-Dem), about the upper fifth.', '羊毛、牛肉与移民经蒙得维的亚；人均收入第78百分位（V-Dem），约居上五分之一。', 'D2', 'upE'),
  'cult': ('C', 'Schools and the press in the common forms of its age; no work of note (§4.3 C).', '学校与报刊循当世通行之式；无著名作品（§4.3 C）。', 'D3', 'row'),
  'tech': ADOPT('The port of Montevideo and the railways were built by British firms and used as elsewhere (G3.1).', '蒙得维的亚港与铁路由英国公司修建，使用如他处（G3.1）。')}, VD)
P('P00959-02', '0 + 0 + 0', 'Administration: the nitrate revenue and the censuses; Succession: presidents elected by rule after 1891; the strikes put down kept Order ordinary.',
  '行政：硝石税入与普查；更替：1891年后总统依规选出；罢工被镇压，秩序一般。', {
  'econ': ONE('B', 'Nitrate exports paid for the state; income per head 69th pct (V-Dem): one resource, B at most (S416 D5).', '硝石出口支撑国家财政；人均收入第69百分位（V-Dem）：单一资源，至多B（S416 D5）。'),
  'mil': ('C', 'A Prussian-trained army and a navy that kept pace with Argentina; no war inside the phase (S427 D5).', '普鲁士式训练之陆军与可与阿根廷匹敌之海军；本阶段内无战事（S427 D5）。', 'D1', 'pat5'),
  'cult': ('C', 'Schools and the press in the common forms of its age; no work of note before Mistral (§4.3 C).', '学校与报刊循当世通行之式；米斯特拉尔之前无著名作品（§4.3 C）。', 'D3', 'row'),
  'tech': ADOPT('Railways and ports were built with foreign capital and used as elsewhere (G3.1).', '铁路与港口以外国资本修建，使用如他处（G3.1）。'),
  'soc': VDL("Life expectancy in the world's bottom fifth (14th pct, V-Dem); the Santa María massacre (1907) (G9).", '预期寿命居世界末五分之一（第14百分位，V-Dem）；圣玛利亚学校屠杀（1907年）（G9）。')}, VD)
P('P01046-01', '- 0 0 0 0', 'Order weak: the Federalist and naval revolts (1893-1895), Canudos (1896-1897) and the Contestado (1912-1916).',
  '秩序为弱：联邦派与海军之叛（1893—1895年）、卡努杜斯与争议区之战（1912—1916年）。', {
  'econ': VDE("Income per head in the world's bottom fifth (12th pct, V-Dem), despite the coffee and rubber booms.", '人均收入居世界末五分之一（第12百分位，V-Dem），虽有咖啡与橡胶之繁荣。'),
  'mil': MILC('A large army used at home (Canudos, the Contestado); Acre was bought by treaty (1903): no war abroad (§4.2 C).', '大军用于国内（卡努杜斯、争议区）；阿克里以条约购得（1903年）：无对外战争（§4.2 C）。', 'held'),
  'cult': ('B', "Machado de Assis's late novels and da Cunha's Os Sertões (1902): above the common forms (§4.3 B).", '马查多·德·阿西斯之晚期小说与达库尼亚之《腹地》（1902年）：高于通行之式（§4.3 B）。', 'D3', 'row'),
  'soc': VDL("Life expectancy in the world's bottom fifth (15th pct, V-Dem); freedmen without land or schooling (G9).", '预期寿命居世界末五分之一（第15百分位，V-Dem）；获释奴隶无地无学（G9）。')}, VD)
P('P00975-02', '- 0 0 - 0', "Order weak: the civil wars of 1911-1912; Succession weak: Alfaro's seizures of power (1895, 1906) and his murder (1912).",
  '秩序为弱：1911—1912年内战；更替为弱：阿尔法罗两度夺权（1895、1906年）及其遇害。', {
  'econ': UPM('Cacao exports and the railway, but income per head 28th pct (V-Dem): one export, below the upper fifth.', '可可出口与铁路，然人均收入第28百分位（V-Dem）：单一出口，未及上五分之一。'),
  'cult': ('C', 'Secular schools and civil marriage are policy (G10); letters in the common forms of its age.', '世俗学校与民事婚姻属政策（G10）；文学循当世通行之式。', 'D3', 'twoD'),
  'tech': ADOPT('The Guayaquil-Quito railway (1908) was built by a US firm and used as elsewhere (G3.1).', '瓜亚基尔—基多铁路（1908年）由美国公司修建，使用如他处（G3.1）。'),
  'soc': ('C', "The Guayaquil massacre (1922) came near the phase's end; no famine or toll of a tenth; life expectancy 33rd pct.", '瓜亚基尔屠杀（1922年）近阶段末；无饥荒或十分之一之死亡；预期寿命第33百分位。', 'D9', 'endS')}, VD)
P('P00992-13', '0 + 0 0 0', 'Administration: the tax collection company and the fiscal reforms of the civilian presidents; the coup of 1914 settled without breaking the state.',
  '行政：征税公司与文人总统之财政改革；1914年政变平息而国未破。', {
  'econ': UPM('Sugar, cotton, rubber and copper exports, but income per head 24th pct (V-Dem), below the upper fifth.', '糖、棉、橡胶与铜出口，然人均收入第24百分位（V-Dem），未及上五分之一。'),
  'cult': ('C', "González Prada's essays and the universities in the common forms; Vallejo's first book came at the end (1919).", '冈萨雷斯·普拉达之文章与诸大学循通行之式；巴列霍之首部诗集在末年（1919年）。', 'D3', 'row'),
  'soc': ('C', 'The Putumayo killings (some 30,000) and peonage are named, but under a tenth; life expectancy 26th pct (V-Dem).', '写明普图马约之屠杀（约三万）与债役，然不足十分之一；预期寿命第26百分位（V-Dem）。', 'D9', 'notoll')}, VD)
P('P01045-13', '+ + - 0 0', "Order: peace after the Thousand Days' War; Administration: Reyes's fiscal reform and new peso; Law weak: rule by decree after the congress was closed (1905).",
  '秩序：千日战争后之和平；行政：雷耶斯之财政改革与新比索；法令为弱：国会关闭（1905年）后以令治国。', {
  'econ': VDE("Income per head in the world's bottom fifth (13th pct, V-Dem); Reyes's tariffs and the new peso.", '人均收入居世界末五分之一（第13百分位，V-Dem）；雷耶斯之关税与新比索。'),
  'mil': MILC('A small army after the civil war; Panama was lost before the phase (1903) (S427 D5).', '内战后陆军规模小；巴拿马失于本阶段之前（1903年）（S427 D5）。')}, VD)
# ---- South Asia
P('P00892-02', '+ 0 + - 0', 'Order: no rising against the Ranas; Law: the Muluki Ain (1854); Succession weak: the Rana coups of 1885 and 1901.',
  '秩序：无反拉纳之起事；法令：《穆卢基·艾因》（1854年）；更替为弱：1885、1901年拉纳政变。', {
  'econ': VDE("Income per head in the world's bottom fifth (4th pct, V-Dem), from farming and the Gurkha soldiers' pay.", '人均收入居世界末五分之一（第4百分位，V-Dem），赖农耕与廓尔喀士兵之饷。'),
  'mil': MILC("Won the Tibetan war of 1855-1856 early on, then kept the peace; Gurkha service is Britain's army (G3).", '早年胜于1855—1856年对藏之战，其后守和；廓尔喀服役属英军（G3）。', 'held')}, VD)
# ---- Southern Europe
P('P00615-07', '0 0 0 0 0', 'Tests ordinary: a small council co-opted the captains regent; no revolt recorded.',
  '五项皆一般：小议会互选执政官；未见叛乱。', {
  'mil': MILC('A militia only; the friendship treaty with Italy (1862) is no protectorate (S427 D5).', '仅有民兵；与意大利之友好条约（1862年）非保护关系（S427 D5）。')})
P('P00606-09', '0 0 0 0 0', 'Tests ordinary: a council of heads of households under the co-princes; the revolution of 1881 was settled.',
  '五项皆一般：共主之下由户主议会治理；1881年革命得以平息。', {
  'mil': MILC('A militia only; the co-princes are its rulers, not a patron (S427 D5).', '仅有民兵；共治君主为其统治者，非保护者（S427 D5）。')})
P('P00870-10', '0 + + + 0', 'Administration: prefects, the censuses and the Coppino schools; Law: the Zanardelli code (1889) and courts; Succession: 1878 and 1900 by the statute.',
  '行政：省长、普查与科皮诺学校；法令：扎纳尔代利刑法（1889年）与法院；更替：依宪章。', {
  'econ': UPM('Tariffs (1887), Terni steel and the first northern industries; income per head 71st pct (V-Dem), below the upper fifth.', '关税（1887年）、特尔尼钢铁与北方最初之工业；人均收入第71百分位（V-Dem），未及上五分之一。'),
  'cult': ('B', "Verdi's Otello (1887) and Falstaff (1893), Verga and Puccini's first operas: above the common forms, short of Paris and Vienna.", '威尔第之《奥赛罗》与《法尔斯塔夫》、维尔加与普契尼早期歌剧：高于通行之式，未及巴黎与维也纳。', 'D3', 'row'),
  'soc': ('B', 'The Coppino law (1877) made primary schooling compulsory; life expectancy 72nd pct (V-Dem) (G9.3).', '科皮诺法（1877年）实行初等义务教育；预期寿命第72百分位（V-Dem）（G9.3）。', 'D12', 'sch4')}, VD)
P('P01011-02', '', '', '', {
  'tech': ('C', 'Farming, herding and the first roads and telegraph were the ordinary toolkit; poverty is not a missing technique (G1, G10).', '农耕、畜牧与最初之道路、电报为通行技术；贫穷不等于缺少技术（G1、G10）。', 'D4', 'infra')}, VD)
P('P01037-05', '0 + + + -', 'Administration: the census and provincial deputations; Law: the Civil Code (1889); Succession: the regency (1885) by rule; Integration weak: the Cuban and Pacific colonial wars.',
  '行政：普查与省议会；法令：民法典（1889年）；更替：摄政依规；整合为弱：古巴与菲律宾之战。', {
  'mil': OVR('Defeated by the United States (1898), which took Cuba, Puerto Rico and its Pacific colonies (§4.2 D: invader named).', '为美国所败（1898年），失古巴、波多黎各与菲律宾（§4.2 D：写明侵略者）。'),
  'cult': ('B', "Gaudí's Barcelona, Albéniz and the Generation of '98: one city's modernisme and national letters, not taken up abroad (A test, 2).", '高迪之巴塞罗那、阿尔贝尼斯与“九八年一代”：一城之现代主义与本国文学，未为外国取法（A的检验，2）。', 'D3', 'local')}, VD)
P('P00528-21', '0 0 - - 0', "Law weak: rule by decree under João Franco (1907); Succession weak: the regicide (1908); the other tests ordinary.",
  '法令为弱：若昂·佛朗哥以令治国（1907年）；更替为弱：弑君（1908年）；余项一般。', {
  'econ': ('D', 'The state bankruptcy and partial default of 1892: a breakdown inside the phase (§4.1 D).', '1892年国家破产与部分违约：本阶段内之崩坏（§4.1 D）。', 'D2', 'brk'),
  'cult': ('B', "Eça de Queirós's late novels and Columbano's painting: above the common forms (§4.3 B).", '埃萨·德·克罗斯之晚期小说与科隆巴诺之绘画：高于通行之式（§4.3 B）。', 'D3', 'row')}, VD)
P('P00870-11', '0 + + + 0', "Administration: Giolitti's ministries and the census of 1911; Law: the codes and courts; Succession: 1900 by the statute after Umberto's murder.",
  '行政：焦利蒂之内阁与1911年普查；法令：法典与法院；更替：翁贝托遇刺后1900年依宪章继位。', {
  'econ': UPM('The industrial take-off of the north (Fiat, Pirelli, hydro power), but income per head 65th pct (V-Dem), below the upper fifth.', '北方工业起飞（菲亚特、倍耐力、水电），然人均收入第65百分位（V-Dem），未及上五分之一。'),
  'mil': PEER('Took Libya and the Dodecanese from the Ottomans (1911-1912): a great power of the second rank, not beside the leaders.', '自奥斯曼取利比亚与多德卡尼斯（1911—1912年）：二流强国，未及领先者。'),
  'cult': ('A', "Futurism (1909), taken up from Paris to Moscow, Puccini's operas staged worldwide and Montessori's method: with Paris (A test).", '未来主义（1909年）自巴黎至莫斯科皆取法，普契尼歌剧遍演世界，蒙台梭利教学法：与巴黎并列。', 'D3', 'cmp'),
  'tech': ('B', "Alpine hydro-electric power and Pirelli's cables; Marconi's radio was developed in Britain (G3): work of more than local importance.", '阿尔卑斯水电与倍耐力电缆；马可尼之无线电成于英国（G3）：超出本地意义之成就。', 'D4', 'once2'),
  'soc': ('B', 'Compulsory schooling extended (1904, 1911); life expectancy 75th pct (V-Dem) (G9.3).', '义务教育延长（1904、1911年）；预期寿命第75百分位（V-Dem）（G9.3）。', 'D12', 'sch4')}, VD)
P('P01037-02', '- 0 0 0 0', 'Order weak: the Tragic Week (1909), the crisis of 1917 and the pistolerismo of Barcelona; the other tests ordinary.',
  '秩序为弱：悲惨周（1909年）、1917年危机与巴塞罗那之枪手暴力；余项一般。', {
  'econ': UPM('A neutral wartime boom and Basque and Catalan industry, but income per head 68th pct (V-Dem), below the upper fifth.', '中立之战时繁荣与巴斯克、加泰罗尼亚工业，然人均收入第68百分位（V-Dem），未及上五分之一。'),
  'mil': ('C', 'Held northern Morocco for most of the years; the rout at Annual (1921) came near the end (G4.1).', '多数年份据有摩洛哥北部；阿努瓦尔之溃（1921年）近末年（G4.1）。', 'D1', 'most'),
  'cult': ('B', "Unamuno, Ortega and Falla; Picasso's Cubism was made in Paris (G3): national letters and music, not a leading centre.", '乌纳穆诺、奥尔特加与法雅；毕加索之立体主义成于巴黎（G3）：本国文学与音乐，非首要中心。', 'D3', 'once2'),
  'tech': ('B', "Ramón y Cajal's neuron doctrine (Nobel 1906) and Torres Quevedo's machines: science of more than local importance (§4.4 B).", '卡哈尔之神经元学说（1906年诺贝尔奖）与托雷斯·克韦多之机器：超出本地意义之科学（§4.4 B）。', 'D4', 'sciB'),
  'soc': ('B', 'Compulsory schooling under the ministry of 1900; life expectancy 65th pct (V-Dem); the flu of 1918 killed about 1 % (G9.3).', '1900年教育部下之义务教育；预期寿命第65百分位；1918年流感死者约1%（G9.3）。', 'D12', 'sch4')}, VD)
P('P01011-04', '0 0 0 0 0', 'Tests ordinary: the constitution of 1905 and the kingdom of 1910; the occupation of 1916 ends the phase.',
  '五项皆一般：1905年宪法与1910年称王；1916年之占领终结本阶段。', {
  'tech': ('C', 'Farming, herding and the first roads and telegraph were the ordinary toolkit; poverty is not a missing technique (G1, G10).', '农耕、畜牧与最初之道路、电报为通行技术；贫穷不等于缺少技术（G1、G10）。', 'D4', 'infra')}, VD)
P('P01065-03', '- - 0 0 -', "Order weak: Serbian, Montenegrin and Greek armies held most of the land; Administration weak: a provisional government at Vlorë; Integration weak: Essad Pasha's rival regime.",
  '秩序为弱：塞、黑、希腊军据其大半；行政为弱：发罗拉之临时政府；整合为弱：埃萨德帕夏另立政权。', {
  'econ': VDE("Income per head in the world's bottom fifth (20th pct, V-Dem), at the line; farming and herding at war.", '人均收入居世界末五分之一（第20百分位，V-Dem），恰在线上；战时之农牧。'),
  'mil': OVR('Serbian, Montenegrin and Greek armies occupied most of its land (1912-1913) (§4.2 D: invaders named).', '塞尔维亚、黑山与希腊军占其大半（1912—1913年）（§4.2 D：写明侵略者）。'),
  'cult': ('C', 'Limited evidence; little output in two years is not below the ordinary, and no work of note is recorded (G5).', '证据有限；两年间产出少不等于低于一般，未见著名作品（G5）。', 'D3', 'def'),
  'tech': ('C', 'Limited evidence; farming and herding were the ordinary toolkit; poverty is not a missing technique (G1, G10).', '证据有限；农牧为通行技术；贫穷不等于缺少技术（G1、G10）。', 'D4', 'infra')}, VD)
# ---- Southeast Asia
P('P00899-02', '0 + + 0 +', 'Administration: the ministries (1892) and the monthon system; Law: the courts and the penal code (1908); Integration: the tributaries brought under governors.',
  '行政：诸部（1892年）与省制；法令：法院与刑法（1908年）；整合：朝贡诸邦归于总督。', {
  'econ': LADB('B', 'The treasury reforms, the baht and the gold-exchange standard (1908), with rice exports; income per head 23rd pct (V-Dem).', '财政改革、铢与金汇兑本位（1908年），兼稻米出口；人均收入第23百分位（V-Dem）。', 'fiscB'),
  'mil': ('C', 'Ceded Laos (1893) and western Cambodia (1907) to France under gunboat pressure; its core was not occupied (§4.2 C).', '于炮舰压力下割老挝（1893年）与柬埔寨西部（1907年）予法；本土未被占领（§4.2 C）。', 'D13', 'rungE9'),
  'cult': ('B', "Wat Benchamabophit, the Vajirañāṇa library and Chulalongkorn's own writings: above the common forms.", '大理石寺、瓦栖拉延图书馆与朱拉隆功之著述：高于通行之式。', 'D13', 'rungE9'),
  'tech': LADB('C', 'Railways, the telegraph and public works were built by foreign engineers and used as elsewhere (G3.1; the ladder).', '铁路、电报与公共工程由外国工程师修建，使用如他处（G3.1；依阶梯）。'),
  'soc': ('D', 'Life expectancy 20th pct (V-Dem), at the line; slaves, over a third at the start, were freed by stages to 1905 (G9.1).', '预期寿命第20百分位，恰在线上；初时逾三分之一之奴隶至1905年分批解放（G9.1）。', 'D13', 'siamS')}, VD + ('siam_slavery',))

# ---- West Africa
P('P02305-02', '0 0 0 0 0', 'Tests ordinary: malams succeeded one another in the hill state; no civil war recorded.',
  '五项皆一般：山地之国由诸马拉姆相继治理；未见内战。', {
  'mil': PEER('Raided Kano and Bauchi repeatedly and beat their armies: first among its neighbours, not beside the leaders.', '屡劫卡诺与包奇并败其军：邻邦之首，未及领先者。'),
  'soc': HAUS('Ningi raided Kano and Bauchi for captives', '宁吉劫掠卡诺与包奇以掳人')}, SRCL)
P('P02281-03', '0 + 0 + 0', 'Administration: the ajele residents in the subject towns; Succession: the titled lines rotated the Bale and Balogun offices by rule.',
  '行政：驻于属镇之阿杰莱；更替：诸有爵系依规轮任巴莱与巴洛贡之职。', {
  'econ': ONE('B', 'Tribute and tolls from the subject towns and the Lagos trade: one network, B at most (S416 D5).', '属镇之贡赋、通行税与拉各斯贸易：单一网络，至多B（S416 D5）。'),
  'mil': PEER('Held the Ekiti Parapo to the Kiriji stalemate for sixteen years: first among its neighbours, not beside the leaders.', '与埃基蒂同盟于基里吉相持十六年：邻邦之首，未及领先者。'),
  'tech': ARMS("Gun-making and smelting served the war chiefs' armies and are Military (G3.1); farming and crafts were the ordinary toolkit.", '造枪与冶炼服务于军事首领之军，属军事（G3.1）；农耕与工艺为通行技术。'),
  'soc': YOR("captives worked the war chiefs' farms", '俘虏耕作军事首领之农庄')}, SRCY)
P('P02313-03', '0 0 0 - 0', 'Succession weak: the emir of peace assassinated (1891) and the rivalry that followed; the other tests ordinary.',
  '更替为弱：“和平埃米尔”遇刺（1891年）及其后之争；余项一般。', {
  'mil': PEER("Ma al-'Aynin's resistance from Smara drew the western Sahara against France: first among its neighbours.", '马·艾宁自斯马拉发动抵抗，聚西撒哈拉以抗法：邻邦之首。'),
  'cult': G3C('Islamic learning under the emir of peace was shared across the western Sahara (G3); no work of its own is named.', '“和平埃米尔”治下之伊斯兰学问为西撒哈拉所共有（G3）；未见其自身之作。')})
P('P02303-05', '0 0 0 0 0', "Tests ordinary: the king ruled with the Ekpe society under a consul's eye; no revolt recorded.",
  '五项皆一般：国王与埃克佩会共治，受领事监视；未见叛乱。', {
  'econ': ONE('B', 'Palm oil through Calabar, seat of the Oil Rivers Protectorate: one export, B at most (S416 D5).', '棕榈油经卡拉巴尔输出，为油河保护地之治所：单一出口，至多B（S416 D5）。'),
  'cult': ('B', 'The Ekpe society, its masks and the nsibidi signs, shared with the Efik and Ejagham towns around it: above the common forms.', '埃克佩会及其面具与恩西比迪符号，与周边埃菲克、埃贾格姆诸镇共享：高于通行之式。', 'D3', 'row')})
P('P00661-10', '+ 0 0 0 +', 'Order: Alboury ended the raiding of the provinces; Integration: royal control restored over them; the other tests ordinary.',
  '秩序：阿尔布里止息诸省之劫掠；整合：王权恢复于诸省；余项一般。', {
  'mil': PEER('The tata of Yang-Yang and the victory over Cayor at Gile (1886): first among its neighbours.', '扬扬之城塞与吉莱之役胜卡约尔（1886年）：邻邦之首。'),
  'tech': ARMS('Firearms bought on the coast are Military (G3.1); farming, weaving and iron were the ordinary toolkit.', '沿海购入之火器属军事（G3.1）；农耕、纺织与铁器为通行技术。'),
  'soc': SENEG('nobles, free men, castes and slaves of Jolof', '若洛夫之贵族、自由民、种姓与奴隶')}, SRCY)
P('P02288-05', '0 0 0 0 0', 'Tests ordinary: the war chiefs governed beside the Owa; no civil war recorded.',
  '五项皆一般：军事首领与奥瓦共治；未见内战。', {
  'mil': PEER('Ogedengbe led the Ekiti Parapo and held Ibadan at Kiriji (1878-1886): first among its neighbours.', '奥格登格贝统领埃基蒂同盟，于基里吉抗衡伊巴丹（1878—1886年）：邻邦之首。'),
  'soc': YOR('captives and refugees of the Kiriji war', '基里吉战争之俘虏与难民')}, SRCY)
P('P02291-04', '0 0 0 0 0', 'Tests ordinary: Akure broke its tribute to Benin and fought in the Ekiti Parapo; no civil war recorded.',
  '五项皆一般：阿库雷断绝对贝宁之贡，加入埃基蒂同盟作战；未见内战。', {
  'soc': YOR('wars and refugees in Ekiti', '埃基蒂之战争与难民')}, SRCY)
P('P01000-06', '+ 0 0 + -', 'Order: no coup; Succession: True Whig presidents by election; Integration weak: the interior under the Frontier Force only from the 1910s.',
  '秩序：无政变；更替：真辉格党总统依选举；整合为弱：内地至1910年代方由边防军控制。', {
  'econ': VDE("Income per head in the world's bottom fifth (18th pct, V-Dem); the receivership (1912) and the Firestone lease (1926).", '人均收入居世界末五分之一（第18百分位）；关税接管（1912年）与凡士通租约（1926年）。'),
  'mil': PAT('Kept by the United States: the receivership of 1912 and the American-officered Frontier Force; borderlands ceded to Britain and France.', '赖美国维持：1912年接管与美籍军官统领之边防军；边地割予英法。'),
  'soc': ('C', 'Forced labour shipped to Fernando Po is named (League of Nations, 1930), but no share bound is recorded; life expectancy 33rd pct.', '写明运往费尔南多波之强迫劳工（国联，1930年），然未见受役比例；预期寿命第33百分位。', 'D7', 'noshr')}, VD)
P('P01039-01', '0 + 0 0 +', 'Administration: provinces under kin and sofa commanders; Integration: the Milo and Niger lands held.',
  '行政：诸省由亲族与索法将领治理；整合：米洛河与尼日尔河之地稳固。', {
  'econ': ONE('B', 'The Buré gold fields and the arms trade with Freetown: one resource, B at most (S416 D5).', '布雷金矿与对弗里敦之军火贸易：单一资源，至多B（S416 D5）。'),
  'mil': PEER('A professional sofa army beat French columns at Woyowayanko (1882): first among its neighbours, not beside the leaders.', '职业索法军于沃约瓦扬科败法军纵队（1882年）：邻邦之首，未及领先者。'),
  'cult': G3C('Islamic learning was shared across the Western Sudan (G3); no work of its own is named.', '伊斯兰学问为西苏丹各地所共有（G3）；未见其自身之作。'),
  'tech': ARMS('Workshops that copied French rifles served the sofas and are Military (G3.1); farming and smithing were the ordinary toolkit.', '仿造法国步枪之工坊服务于索法军，属军事（G3.1）；农耕与锻冶为通行技术。'),
  'soc': WSUD('sofa captives were sold for horses', '索法之战俘虏换马')}, SRCY)
P('P02300-04', '', '', '', {
  'mil': PEER("Destroyed the Royal Niger Company's depot at Akassa (1895): first in the eastern delta, not beside the leaders.", '摧毁皇家尼日尔公司之阿卡萨货栈（1895年）：东三角洲之首，未及领先者。'),
  'soc': NIG('house slaves manned the oil canoes', '家奴操驾油船')}, SRCY)
P('P00922-03', '0 0 0 0 -', "Integration weak: the southern emirates lost to the Company and France, and Kano's civil war (1893-1895); the other tests ordinary.",
  '整合为弱：南方诸酋长国失于公司与法国，卡诺内战（1893—1895年）；余项一般。', {
  'econ': ONE('B', 'Kano cloth and the caravans across the Sahara: one trading network, B at most (S416 D5).', '卡诺布匹与穿越撒哈拉之商队：单一贸易网络，至多B（S416 D5）。'),
  'mil': ENDM('Lost the southern emirates to the Company (1897) and fell to Lugard at the end (1903) (G4.1).', '南方诸酋长国失于公司（1897年），末年为卢加德所取（1903年）（G4.1）。'),
  'cult': ('B', "The Fodiawa's schools and Arabic writing went on at Sokoto and Wurno: above the common forms, as in the phase before.", '福迪奥家族之学校与阿拉伯文著述于索科托与武尔诺延续：高于通行之式，同前一阶段。', 'D3', 'row'),
  'tech': ('C', 'Iron, cotton weaving and earthen building were the ordinary toolkit; cavalry is Military (G3.1).', '铁器、棉织与夯土建筑为通行技术；骑兵属军事（G3.1）。', 'D4', 'g31a'),
  'soc': ('D', "Slaves were a quarter to a half of the caliphate's people (Lovejoy), as before 1881: D from 1800 (G9.1).", '奴隶占哈里发国人口四分之一至一半（洛夫乔伊），同1881年前：1800年后为D（G9.1）。', 'D7', 'sokD')}, SRCL)
P('P02312-02', '', '', '', {
  'mil': PEER('Conquered Niani and Kantora and played Britain against France: first in the upper Casamance.', '征服尼亚尼与坎托拉，周旋于英法之间：上卡萨芒斯之首。'),
  'soc': SENEG('the wars took captives', '战争掳人')}, SRCY)
P('P02317-02', '0 0 0 0 0', "Tests ordinary: Moriba's diplomacy kept the kingdom as Samori's ally; no civil war recorded.",
  '五项皆一般：莫里巴之外交使王国为萨莫里之盟邦；未见内战。', {
  'mil': PEER('Destroyed Nafana at Kungbéni beside Samori: first among its neighbours.', '与萨莫里同于昆贝尼灭纳法纳：邻邦之首。'),
  'soc': ('D', 'Le Campion counted 12,000 slaves among 19,000 people (1898): bondage of about three-fifths of its own people (G9.1).', '勒康皮翁计1898年一万九千人中奴隶一万二千：本国约五分之三人口受役（G9.1）。', 'D7', 'kabD')})
P('P02319-02', '0 0 0 0 0', 'Tests ordinary: Babatu ruled as warlord emir with his captains; no civil war recorded.',
  '五项皆一般：巴巴图以军阀埃米尔与诸将共治；未见内战。', {
  'mil': PEER('Beat Wala at Nasa and Wa and raided the Gurunsi and Dagarti: first among its neighbours.', '于纳萨与瓦败瓦拉，劫掠古伦西与达加尔蒂：邻邦之首。'),
  'soc': WSUD('the Gurunsi raids took captives', '古伦西之劫掠掳人')}, SRCY)
P('P02318-02', '0 0 0 0 0', 'Tests ordinary: the brothers succeeded briefly at Bandiagara until the French came (1891).',
  '五项皆一般：兄弟相继短暂治理班贾加拉，至法军来临（1891年）。', {
  'cult': TIJ,
  'soc': WSUD('Futanke masters over Fulani, Bambara and Dogon', '富坦凯主人居富拉尼、班巴拉与多贡人之上')}, SRCY)
# ---- West Asia
P('P00888-03', '0 0 0 0 0', "Tests ordinary: the Sabah ruled with the merchants and tribal chiefs; Mubarak's seizure (1896) was settled without breaking the state.",
  '五项皆一般：萨巴赫家族与商人、部落首领共治；穆巴拉克夺位（1896年）平息而国未破。', {
  'mil': MILC('A small force kept the town by alliances; the British treaty came only at the end (1899) (S427 D5).', '小股兵力赖同盟守城；英国条约至末年方订（1899年）（S427 D5）。')})
P('P00621-14', '0 + 0 0 -', 'Administration: the provincial reforms, the census of 1881-1893 and the schools; Integration weak: Eastern Rumelia, Crete and Macedonia slipped from control.',
  '行政：行省改革、1881—1893年普查与学校；整合为弱：东鲁米利亚、克里特与马其顿脱离控制。', {
  'mil': ('C', 'Beat Greece (1897), but lost Eastern Rumelia, Tunisia and Egypt without a fight: holds its own (§4.2 C).', '胜希腊（1897年），然东鲁米利亚、突尼斯与埃及不战而失：守土而已（§4.2 C）。', 'D1', 'held'),
  'cult': ('B', "The Servet-i Fünun writers and Tevfik Fikret with the new press: Ottoman letters above the common forms.", '“学术财富”派作家与特夫菲克·菲克雷特及新报刊：奥斯曼文学高于通行之式。', 'D3', 'row'),
  'tech': ADOPT('The Hejaz and Baghdad railways and the telegraph were built with German and Ottoman engineers and used as elsewhere (G3.1).', '汉志与巴格达铁路及电报由德国与奥斯曼工程师修建，使用如他处（G3.1）。'),
  'soc': ('C', 'The Hamidian massacres (1894-1896) killed 80,000-300,000 of some 20 million, about 1 %; life expectancy 67th pct (V-Dem).', '哈米德屠杀（1894—1896年）死八万至三十万，约占二千万之1%；预期寿命第67百分位。', 'D9', 'hamC')}, VD + ('hamidian_massacres',))
P('P00983-02', '- 0 0 - 0', 'Order weak: the Saudi-Rashidi wars inside Najd; Succession weak: three emirs murdered in 1906-1908.',
  '秩序为弱：纳季德境内之沙特—拉希德战争；更替为弱：1906—1908年三位埃米尔遇害。')
P('P00903-08', '- 0 0 0 0', 'Order weak: the risings and assassinations of the constitutional revolution; the first Majlis and cabinets kept the other tests ordinary.',
  '秩序为弱：立宪革命中之起事与暗杀；首届议会与内阁使余项维持一般。', {
  'mil': PAT('The Cossack Brigade under Russian officers was the shah\'s only force, and the convention of 1907 split Iran into spheres (§4.2 D: patron named).', '俄籍军官统领之哥萨克旅为国王唯一之军，1907年协约划伊朗为势力范围（§4.2 D：写明保护者）。'),
  'cult': ('B', "Dehkhoda's Sur-e Esrafil and the constitutional press: new forms above the common ones (§4.3 B).", '德胡达之《天使号角》与立宪报刊：高于通行之新形式（§4.3 B）。', 'D3', 'row'),
  'soc': VDL("Life expectancy in the world's bottom fifth (4th pct, V-Dem); the revolution is not a livelihood fact (G9).", '预期寿命居世界末五分之一（第4百分位，V-Dem）；革命非生计事实（G9）。')}, VD)
P('P00903-09', '- 0 0 - 0', 'Order weak: the civil war and the siege of Tabriz; Succession weak: Mohammad Ali Shah deposed (1909).',
  '秩序为弱：内战与大不里士之围；更替为弱：穆罕默德·阿里沙被废（1909年）。', {
  'mil': OVR("Russian troops entered Tabriz (1909) as the shah's forces besieged it (§4.2 D: invader named).", '国王之军围大不里士时俄军入城（1909年）（§4.2 D：写明侵略者）。'),
  'soc': VDL("Life expectancy in the world's bottom fifth (4th pct, V-Dem); repression of the constitutionalists is not graded (G9).", '预期寿命居世界末五分之一（第4百分位，V-Dem）；镇压立宪派不计（G9）。')}, VD)
# ---- Western Europe
P('P00950-03', '+ + + + 0', 'Order: no revolt; Administration: the census and the provincial and municipal laws; Law: the codes and courts; Succession: 1849 and 1890 by rule.',
  '秩序：无叛乱；行政：普查与省、市法；法令：法典与法院；更替：1849与1890年（含摄政）依规。', {
  'econ': ('A', 'Trade, Rotterdam and Indies revenue made it one of the richest economies; income per head 91st pct (V-Dem): with Britain.', '贸易、鹿特丹与东印度税入使之跻身最富经济体之列；人均收入第91百分位（V-Dem）：与英国并列。', 'D2', 'cmpE'),
  'mil': ('C', 'Neutral in Europe with a small army; the Aceh and Bali wars were fought in the Indies (§4.2 C).', '于欧洲中立，陆军规模小；亚齐与巴厘之战在东印度（§4.2 C）。', 'D13', 'rungE9'),
  'cult': LADB('B', 'Van Gogh worked mostly in France (G3); the Hague School and Couperus: above the common forms, not a leading centre (the ladder).', '梵高主要于法国作画（G3）；海牙画派与库佩鲁斯：高于通行之式，非首要中心（依阶梯）。'),
  'tech': LADB('B', "Lorentz's, Zeeman's and Kamerlingh Onnes's physics and the North Sea Canal (1876): science of more than local importance.", '洛伦兹、塞曼与卡末林·昂内斯之物理学及北海运河（1876年）：超出本地意义之科学。'),
  'soc': ('B', 'Primary schooling from the laws of 1806 and 1857 and the child-labour law (1874); life expectancy 88th pct (V-Dem).', '1806与1857年法令下之初等教育与童工法（1874年）；预期寿命第88百分位（V-Dem）。', 'D13', 'netS')}, VD)
P('P00948-02', '', '', '', {
  'econ': ONE('B', 'The Monte Carlo casino (1863) and tourism made a rich principality: one trade, B at most (S416 D5).', '蒙特卡洛赌场（1863年）与旅游使公国富裕：单一行业，至多B（S416 D5）。'),
  'mil': PAT('Defended by France under the treaty of 1861, with no army beyond a guard (§4.2 D: patron named).', '依1861年条约由法国防卫，除卫队外无军（§4.2 D：写明保护者）。'),
  'cult': ('B', "The Opéra de Monte-Carlo (1879) staged premières by Massenet and others: one court's patronage, B at most (A test, 3).", '蒙特卡洛歌剧院（1879年）首演马斯奈等人之作：一宫廷之赞助，至多B（A的检验，3）。', 'D3', 'court'),
  'tech': ('B', "Albert I's oceanographic campaigns and the Oceanographic Museum (1910): science of more than local importance (§4.4 B).", '阿尔贝一世之海洋考察与海洋博物馆（1910年）：超出本地意义之科学（§4.4 B）。', 'D4', 'sciT')})
P('P00974-05', '+ + + 0 0', 'Order: no revolt, the strikes of 1886 put down; Administration: the census and the central bureaucracy; Law: the codes and courts.',
  '秩序：无叛乱，1886年罢工被平定；行政：普查与中央官僚；法令：法典与法院。', {
  'econ': ('A', "Coal, steel, Cockerill and Antwerp's port; income per head 93rd pct (V-Dem): with Britain the most industrial economy.", '煤、钢、科克里尔与安特卫普港；人均收入第93百分位（V-Dem）：与英国同为最工业化之经济。', 'D2', 'cmpE'),
  'mil': ('C', 'A small army under guaranteed neutrality; no war or patron inside the phase (§4.2 C).', '受保证之中立下陆军规模小；本阶段内无战事或保护者（§4.2 C）。', 'D13', 'rungE9'),
  'cult': LADB('B', "Horta's Art Nouveau houses, Ensor and the Libre Esthétique: above the common forms, short of Paris (the ladder).", '奥尔塔之新艺术住宅、恩索尔与自由美学社：高于通行之式，未及巴黎（依阶梯）。'),
  'tech': ('A', "Solvay's soda process, worked worldwide from Couillet (1865), and Cockerill's engineering: with Britain and Germany at the frontier.", '索尔维制碱法自库耶（1865年）推行全球，科克里尔之工程：与英德同居前沿。', 'D4', 'cmp'),
  'soc': ('C', 'No compulsory schooling until 1914, low wages and the strikes of 1886; life expectancy 90th pct (V-Dem): C (G9.3).', '1914年前无义务教育，工资低，1886年罢工；预期寿命第90百分位（V-Dem）：C（G9.3）。', 'D13', 'rungE9')}, VD)
P('P00859-05', '+ + + + 0', 'Order, Administration (the examined civil service, 1870), Law and Succession (1901, 1910) strong; the Westminster model was taken up across continents: S.',
  '秩序、行政（1870年考任文官）、法令与更替（1901、1910年）皆强；议会制为各洲所采：S。', {
  'econ': ('S', 'The City of London financed world trade and sterling on gold set its terms across continents; income per head 96th pct (V-Dem).', '伦敦金融城为世界贸易融资，金本位英镑为各大洲定规；人均收入第96百分位（V-Dem）。', 'D2', 'stest'),
  'mil': ('S', "The two-power naval standard and garrisons on every continent: unmatched command of the world's oceans through the phase.", '两强标准之海军与遍布各大洲之驻军，使本阶段始终掌控海洋。', 'D1', 'stest'),
  'cult': ('A', 'Hardy, Wilde, Kipling and the Arts and Crafts movement were taken up abroad: with Paris and Germany (A test).', '哈代、王尔德、吉卜林与工艺美术运动为外国所取法：与巴黎、德意志并列（A的检验）。', 'D3', 'ukC'),
  'tech': ('A', "Parsons's turbine (1884), Dunlop's tyre and the work of Kelvin and Maxwell: with Germany and the US at the frontier.", '帕森斯涡轮（1884年）、邓禄普轮胎与开尔文、麦克斯韦之研究：与德美同居前沿。', 'D4', 'cmp'),
  'soc': ('B', 'Schooling (1870) and pensions (1908); the Indian famines of 1876-1900 killed about 2-5 % of the stored empire (G9.2).', '教育法（1870年）与养老金（1908年）；1876—1900年印度饥荒死者约占所存帝国2%至5%。', 'D9', 'indF')}, VD + ('indian_famines_1876_1900',))
P('P01033-05', '+ + + + 0', 'Order: Boulanger and Panama passed without revolt; Administration: the prefects, census and Ferry\'s schools; Law: the codes and courts; Succession: presidents by the constitution.',
  '秩序：布朗热与巴拿马丑闻未致叛乱；行政：省长、普查与费里之学校；法令：法典与法院；更替：总统依宪法。', {
  'econ': ('B', 'The second industrial revolution and colonial trade; income per head 80th pct (V-Dem), below the top tenth (S427 D4).', '第二次工业革命与殖民贸易；人均收入第80百分位（V-Dem），未及前十分之一（S427 D4）。', 'D13', 'frE'),
  'mil': ('A', "A conscript army second to Germany's and the second colonial empire in Africa and Indochina: among the leading powers (A test).", '仅次于德国之征兵军与非洲、印度支那之第二大殖民帝国：跻身领先强国（A的检验）。', 'D1', 'cmp'),
  'cult': ('A', 'Impressionism, Rodin and Zola made Paris the leading art capital, whose forms Europe and America took up (A test).', '印象派、罗丹与左拉使巴黎成为欧美取法之艺术之都（A的检验）。', 'D3', 'cmp'),
  'tech': ('A', "Pasteur's rabies vaccine (1885), Eiffel's engineering and the Lumières' cinema (1895): with Germany, Britain and the US at the frontier.", '巴斯德之狂犬病疫苗（1885年）、埃菲尔之工程与卢米埃尔之电影（1895年）：与德英美同居前沿。', 'D4', 'cmp'),
  'soc': ('B', "Ferry's free compulsory schooling (1881-1882) and union rights (1884); life expectancy 88th pct (V-Dem), below the top tenth.", '费里之免费义务教育（1881年起）与工会权（1884年）；预期寿命第88百分位（未及前十分之一）。', 'D12', 'topS')}, VD)
P('P00954-05', '+ 0 + + 0', 'Order: no revolt; Law: the codes and courts; Succession: 1905 and 1912 by the Nassau family pact; the occupation of 1914 came late.',
  '秩序：无叛乱；法令：法典与法院；更替：1905与1912年依拿骚家族协定；1914年之占领在后期。', {
  'econ': ONE('B', 'Steel from the minette ore (ARBED, 1911) made it the richest per head (99th pct): one resource, B at most (S416 D5).', '米内特矿之钢铁（阿尔贝德，1911年）使其人均最富（第99百分位）：单一资源，至多B。'),
  'mil': PAT('Neutral under the London guarantee with no army beyond a guard; occupied by Germany in 1914-1918 (§4.2 D: patron named).', '凭伦敦之保证中立，除卫队外无军；1914—1918年为德国占领（§4.2 D：写明保护者）。'),
  'cult': ('C', 'Letters and churches in the common forms of its age; no work of note.', '文字与教堂循当世通行之式；无著名作品。', 'D3', 'lab'),
  'tech': ADOPT('The Thomas process, early mastered in the phase before, was now in common use (G3.1).', '前一阶段率先掌握之托马斯法此时已属通行（G3.1）。'),
  'soc': ('B', 'Sickness and accident insurance (1901-1902) and compulsory schooling (1881); life expectancy 82nd pct (V-Dem) (G9.3).', '疾病与工伤保险（1901—1902年）及义务教育（1881年）；预期寿命第82百分位（G9.3）。', 'D12', 'sch3')}, VD)
P('P01033-02', '+ + + + 0', 'Order: no revolt; Administration: prefects, census and schools; Law: the codes and courts, which settled the Dreyfus affair; Succession: by the constitution.',
  '秩序：无叛乱；行政：省长、普查与学校；法令：法典与法院（德雷福斯案由其解决）；更替：依宪法。', {
  'econ': ('B', 'The second capital exporter in the world; income per head 78th pct (V-Dem), below the top tenth (S427 D4).', '世界第二资本输出国；人均收入第78百分位（V-Dem），未及前十分之一（S427 D4）。', 'D2', 'topE'),
  'mil': ('A', "The Entente, a conscript army second only to Germany's and the conquest of Morocco (1907-1912): among the leading powers.", '协约、仅次于德国之征兵军与征服摩洛哥（1907—1912年）：跻身领先强国。', 'D1', 'cmp'),
  'cult': ('A', 'Picasso, Matisse, Debussy and Proust made Paris the leading centre, whose forms Europe and America took up (A test).', '巴黎之毕加索、马蒂斯、德彪西与普鲁斯特，为欧美取法之中心（A的检验）。', 'D3', 'cmp'),
  'tech': ('A', "Blériot's and Farman's aviation, Renault's cars and the Curies' radium: with Germany and the US at the frontier.", '布莱里奥与法尔曼之航空、雷诺汽车与居里夫妇之镭：与德美同居前沿。', 'D4', 'cmp'),
  'soc': ('B', "Free compulsory schooling and workers' pensions (1910); life expectancy 81st pct (V-Dem), below the top tenth.", '免费义务教育与工人养老金（1910年）；预期寿命第81百分位（V-Dem），未及前十分之一。', 'D12', 'topS')}, VD)
P('P00974-06', '', '', '', {
  'econ': ('B', "Industry and the Congo's resources; income per head 87th pct (V-Dem), below the top tenth (S427 D4).", '工业与刚果之资源；人均收入第87百分位（V-Dem），未及前十分之一（S427 D4）。', 'D2', 'topE'),
  'mil': ('D', 'Overrun and occupied by Germany (1914-1918), four of its ten years; the army held only the Yser strip (§4.2 D: invader named).', '为德国侵占（1914—1918年），占十年之四；其军仅守伊瑟河一隅（§4.2 D：写明侵略者）。', 'D1', 'bel8'),
  'cult': ('B', "Maeterlinck's plays (Nobel 1911) and Verhaeren's poems: national letters read abroad, one movement (A test, 3).", '梅特林克之戏剧（1911年诺贝尔奖）与维尔哈伦之诗：外国所读之本国文学，限一运动（A的检验，3）。', 'D3', 'one'),
  'tech': ('B', 'The engineering works of Liège and Charleroi took up new techniques early; Bakelite was made in the US (G3): §4.4 B.', '列日与沙勒罗瓦之工程厂率先采用新技术；电木成于美国（G3）：§4.4 B。', 'D4', 'row')}, VD)

# ================================================================ REST (115 phases by rule; D15 Governance, other cells as named)
Q('P00927-15', '- 0 0 - 0', 'Order weak: caco armies toppled governments; Succession weak: six presidents in four years (1911-1915).',
  '秩序为弱：卡科武装推翻政府；更替为弱：四年间六任总统（1911—1915年）。')
Q('P02329-03', '0 0 0 0 +', "Integration: the largest Grassfields fondom held its tributary chiefdoms; one strong test (G8.3).",
  '整合：草原区最大之酋邦维系其纳贡诸酋邦；仅一项为强（G8.3）。')
Q('P00777-09', '- - 0 0 -', 'Order weak: Rabih took the core; Administration weak: a court in flight in the south; Integration weak: the provinces lost.',
  '秩序为弱：拉比赫夺其腹地；行政为弱：朝廷南逃；整合为弱：诸省尽失。')
Q('P02327-02', '- - 0 0 0', "Order and Administration weak: a court in flight after al-Sanusi's death (1911).",
  '秩序与行政为弱：萨努西死后（1911年）朝廷流亡。')
Q('P01002-10', '+ 0 0 + 0', "Order: peace from 1890 to Tinoco's coup at the end (1917); Succession: indirect elections passed office by rule.",
  '秩序：1890年至末年蒂诺科政变（1917年）间之和平；更替：间接选举依规交接。')
Q('P00799-07', '0 + 0 0 +', 'Administration: the abarusura standing army and appointed chiefs; Integration: Toro retaken (1876).',
  '行政：阿巴鲁苏拉常备军与委任酋长；整合：收复托罗（1876年）。')
Q('P00968-03', '0 0 0 0 -', 'Integration weak: the Chopi and other subject peoples revolted; diplomacy with Portugal and Britain is not a test (G8).',
  '整合为弱：乔皮等属民起事；与葡英之外交非检验项（G8）。')
Q('P02362-02', '0 0 0 + 0', "Succession: Nyungu's hegemony passed to Mgalula and Msavila without breaking; one strong test (G8.3).",
  '更替：纽恩古之霸权传于姆加卢拉与姆萨维拉而未破；仅一项为强（G8.3）。')
Q('P02364-04', '0 0 0 - -', "Succession weak: the rival lines of the house; Integration weak: the division and the protectorate's advance.",
  '更替为弱：王室对立之支系；整合为弱：分裂与保护地之推进。')
Q('P00594-09', '- 0 0 - 0', 'Order weak: the Rucunshu coup (1896) and the purges; Succession weak: Rutarindwa killed and a minor set up under regents.',
  '秩序为弱：鲁昆舒政变（1896年）与清洗；更替为弱：鲁塔林达瓦被杀，幼主由摄政辅立。')
Q('P01041-02', '0 + 0 + 0', "Administration: the Khalifa's treasury and appointed governors; Succession: the Khalifa succeeded by the Mahdi's choice; the risings were put down.",
  '行政：哈里发之国库与委任总督；更替：哈里发依马赫迪之选继位；诸起事被平。')
Q('P00817-04', '+ + 0 0 0', "Order: no rising against Ali Dinar; Administration: his restored offices and taxes at El Fasher.",
  '秩序：无反阿里·迪纳尔之起事；行政：其于法希尔恢复之官署与赋税。')
Q('P00845-12', '- 0 0 - -', 'Order weak: the Hafidiya civil war; Succession weak: Abd al-Aziz deposed (1908); Integration weak: Bu Himara held the north-east.',
  '秩序为弱：哈菲兹派内战；更替为弱：阿卜杜勒阿齐兹被废（1908年）；整合为弱：布·希马拉据东北。')
Q('P02375-07', '- 0 0 - 0', 'Order weak: the civil wars among the clans; Succession weak: long vacancies as the clans could not agree.',
  '秩序为弱：诸氏族间之内战；更替为弱：诸氏族不和，王位久虚。')
Q('P02371-04', '0 0 0 - 0', 'Succession weak: rival Makombes contested the throne; the other tests ordinary.',
  '更替为弱：对立之马孔贝争位；余项一般。')
Q('P00992-11', '- 0 0 - -', "Order weak: rival governments under the Chilean occupation; Succession weak: Prado's flight (1879) and four rival presidents; Integration weak.",
  '秩序为弱：智利占领下之对立政府；更替为弱：普拉多出逃（1879年）与四位对立总统；整合为弱。')
Q('P00953-03', '0 0 - - 0', "Law weak: constitutions suspended by royal coups (1893, 1894); Succession weak: Milan's abdication and Alexander's coups; the regicide of 1903 ends the phase.",
  '法令为弱：王室政变停宪（1893、1894年）；更替为弱：米兰退位，亚历山大政变，1903年弑君。')
Q('P00833-03', '- 0 0 - 0', 'Order weak: the wars over the Chemama; Succession weak: emirs murdered in succession.',
  '秩序为弱：争夺谢马马之战；更替为弱：诸埃米尔相继被杀。')
Q('P00764-07', '0 0 0 - 0', 'Succession weak: the throne vacant for eighteen years under a regency; the other tests ordinary.',
  '更替为弱：摄政下王位空缺十八年；余项一般。')
Q('P02274-04', '- 0 0 - 0', 'Order weak: the civil war of 1892; Succession weak: an interregnum.',
  '秩序为弱：1892年内战；更替为弱：王位空缺。')
Q('P02282-03', '+ + 0 0 0', 'Order: no war inside the phase; Administration: the Egba United Government with a council, secretary and customs revenue.',
  '秩序：本阶段内无战事；行政：埃格巴联合政府设议事会、秘书与关税。')
Q('P00903-07', '0 - 0 0 0', 'Administration weak: offices sold and the customs pledged for foreign loans; the revolution of 1905-1906 ends the phase.',
  '行政为弱：卖官与以关税抵押外债；1905—1906年革命终结本阶段。')

REST_CELLS = {
 # ---- Caribbean
 'P00927-13': {'tech': ADOPT('The telegraph and the Postal Union (1881) were received and used as elsewhere (G3.1).', '电报与万国邮政联盟（1881年）皆为传入，使用如他处（G3.1）。'),
               'soc': VDL("Life expectancy in the world's bottom fifth (17th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第17百分位，V-Dem）（G9）。')},
 'P00927-14': {'cult': ('B', "Firmin's De l'égalité des races humaines (1885), answering Gobineau: one work, B at most (A test, 3).", '菲尔曼之《论人种平等》（1885年）回应戈比诺：一部作品，至多B（A的检验，3）。', 'D3', 'one1'),
               'tech': ADOPT("Hyppolite's bridges, markets and telegraph used received techniques as elsewhere (G3.1).", '伊波利特之桥梁、市场与电报以传入之技术建成，使用如他处（G3.1）。'),
               'soc': VDL("Life expectancy in the world's bottom fifth (20th pct, V-Dem), at the line (G9).", '预期寿命居世界末五分之一（第20百分位，V-Dem），恰在线上（G9）。')},
 'P00927-15': {'mil': CIV('Caco armies that toppled presidents are civil war, read under Governance (G3.1); the US landing (1915) came at the end.', '推翻总统之卡科武装属内战，于治理中判读（G3.1）；美军登陆（1915年）在末年。')},
 'P01051-01': {'mil': PAT('Under the Platt Amendment the United States held Guantánamo and the right to intervene, used in 1906 (§4.2 D: patron named).', '依普拉特修正案美国据关塔那摩并保有干涉权，1906年行之（§4.2 D：写明保护者）。')},
 # ---- Central Africa
 'P00777-08': {'soc': ('C', 'Drought and flight from the country are named, but no share of the people lost is recorded (G9.2 reading 6).', '写明旱灾与人口外逃，然未见人口损失比例（G9.2读法六）。', 'D9', 'famno')},
 'P00825-05': {'mil': ENDM('Raided by the Zappo Zap with Free State backing and conquered (1899-1900) at the end: graded on most of its years (G4.1).', '末年为自由邦支持之扎波扎普人劫掠并被征服（1899—1900年）：按多数年份评定（G4.1）。'),
               'cult': ('B', 'Kuba raffia cloth, masks and the ndop royal figures: work above the common forms of its age (§4.3 B).', '库巴酒椰布、面具与恩多普王像：高于当世通行之作（§4.3 B）。', 'D3', 'row')},
 'P02327-01': {'soc': ('D', 'Some 40,000 captives taken in a decade (Julien) against about 80,000 people stored: bondage of a large part (G9.1).', '十年间掳约四万人（朱利安），所存人口约八万：大部分人口受役（G9.1）。', 'D7', 'darD')},
 'P02342-02': {'mil': PEER('Defeated the Arab-led states of the eastern Congo (1892-1894) and reached the Nile: first among its neighbours.', '击败刚果东部阿拉伯人主导之诸国（1892—1894年），抵尼罗河：邻邦之首。'),
               'soc': ('D', 'The population fall under the Free State is put at 1.5-13 million (disputed) against about 9 million: over a tenth on any estimate (G9.2).', '自由邦治下人口减少估计为一百五十万至一千三百万（有争议），所存约九百万：皆逾十分之一。', 'D9', 'cfsD')},
 'P00759-09': {'mil': ENDM('Lost Doulo and held Mora until the German conquest at the end (1902) (G4.1).', '失杜洛，守莫拉至末年德国征服（1902年）（G4.1）。'),
               'soc': ('C', 'War and raids are named, but no share in bondage or toll of a tenth is recorded for Mandara (G9.3).', '写明战争与劫掠，然未见曼达拉之依附比例或十分之一之死亡（G9.3）。', 'D8', 'noshr')},
 'P00777-09': {'mil': OVR('Rabih took and burned Massenya (1893); the court survived in the south under French protection (1897) (§4.2 D: invader named).', '拉比赫攻焚马森亚（1893年）；朝廷于南方赖法国保护存续（1897年）（§4.2 D：写明侵略者）。'),
               'soc': CAT('War and the dispersal of the people are named, but no share lost is recorded (G9.2).', '写明战争与人口离散，然未见损失比例（G9.2）。')},
 'P02325-01': {'soc': ('D', 'About 40 % of the people of Bornu were slaves (enwiki, after Lovejoy); Rabih held Bornu and sacked Kukawa (G9.1).', '博尔努约40%人口为奴（英文维基，据洛夫乔伊）；拉比赫据博尔努，劫库卡瓦（G9.1）。', 'D7', 'bornD')},
 'P00830-10': {'tech': ARMS('Martini-Henry, Remington and Gras rifles are Military (G3.1); farming and crafts were the ordinary toolkit.', '马蒂尼—亨利、雷明顿与格拉斯步枪属军事（G3.1）；农耕与工艺为通行技术。')},
 'P02327-02': {'mil': ('D', 'The French killed al-Sanusi (1911) and drove Kamun to a last stand at Ouanda Djallé (§4.2 D: invader named).', '法军杀萨努西（1911年），迫卡蒙于万达贾莱作最后抵抗（§4.2 D：写明侵略者）。', 'D1', 'occd2'),
               'soc': CAT('War and flight are named in a one-year phase, but no share lost is recorded (G9.2).', '一年之阶段写明战争与逃亡，然未见损失比例（G9.2）。')},
 # ---- Central America
 'P00995-07': {'econ': UPM('Coffee exports boomed, but income per head 31st pct (V-Dem): one export, below the upper fifth.', '咖啡出口繁荣，然人均收入第31百分位（V-Dem）：单一出口，未及上五分之一。'),
               'soc': VDL("Life expectancy in the world's bottom fifth (12th pct, V-Dem); the communal lands abolished (1881-1882) (G9).", '预期寿命居世界末五分之一（第12百分位，V-Dem）；公社土地被废（1881—1882年）（G9）。')},
 'P00991-08': {'cult': ('C', 'Codes and schools belong to Governance and Social welfare (G3.1); letters in the common forms of its age.', '法典与学校属治理与民生（G3.1）；文学循当世通行之式。', 'D3', 'g31')},
 'P01002-09': {'cult': ('C', 'Free compulsory schooling (1886) is counted under Social welfare (G3.1); letters in the common forms.', '免费义务教育（1886年）计入民生（G3.1）；文学循通行之式。', 'D3', 'g31'),
               'soc': VDL("Life expectancy in the world's bottom fifth (15th pct, V-Dem), despite the school law of 1886 (G9).", '预期寿命居世界末五分之一（第15百分位，V-Dem），虽有1886年学校法（G9）。')},
 'P00990-11': {'econ': UPM('Coffee prosperity to 1897, but income per head 46th pct (V-Dem): one export, below the upper fifth.', '至1897年咖啡繁荣，然人均收入第46百分位（V-Dem）：单一出口，未及上五分之一。'),
               'cult': ('C', 'The Exposición Centroamericana (1897) is one event; letters in the common forms of its age.', '中美洲博览会（1897年）为一时之事；文学循当世通行之式。', 'D3', 'one'),
               'soc': VDL("Life expectancy in the world's bottom fifth (6th pct, V-Dem); mandamiento forced labour for the coffee farms (G9).", '预期寿命居世界末五分之一（第6百分位，V-Dem）；咖啡园之强制劳役（G9）。')},
 'P01002-10': {'econ': UPM('Coffee and bananas through the Limón railway, but income per head 64th pct (V-Dem), below the upper fifth.', '咖啡与香蕉经利蒙铁路输出，然人均收入第64百分位（V-Dem），未及上五分之一。'),
               'cult': ('C', 'Wide literacy is counted under Social welfare (G3.1); letters in the common forms of its age.', '识字普及计入民生（G3.1）；文学循当世通行之式。', 'D3', 'g31')},
 'P02459-01': {'mil': MILC('No common army; the member states kept their own and no outside power held them (S427 D5).', '无共同之军；各成员国自有其军，未为外部势力所据（S427 D5）。'),
               'soc': VDL("Life expectancy in the world's bottom fifth (12th pct for El Salvador, V-Dem) (G9).", '预期寿命居世界末五分之一（萨尔瓦多第12百分位，V-Dem）（G9）。')},
 'P00990-12': {'soc': VDL("Life expectancy in the world's bottom fifth (6th pct, V-Dem); mandamiento forced labour (G9).", '预期寿命居世界末五分之一（第6百分位，V-Dem）；强制劳役（G9）。')},
 'P00995-08': {'econ': UPM('Coffee prosperity, but income per head 26th pct (V-Dem): one export, below the upper fifth.', '咖啡繁荣，然人均收入第26百分位（V-Dem）：单一出口，未及上五分之一。'),
               'soc': VDL("Life expectancy in the world's bottom fifth (12th pct, V-Dem); landless peasants (G9).", '预期寿命居世界末五分之一（第12百分位，V-Dem）；无地农民（G9）。')},
 'P00999-18': {'mil': CIV('The revolts of Orozco and Zapata are civil war, read under Governance (G3.1); no outside invader inside the phase.', '奥罗斯科与萨帕塔之叛属内战，于治理中判读（G3.1）；本阶段内无外敌。'),
               'soc': VDL("Life expectancy in the world's bottom fifth (7th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第7百分位，V-Dem）（G9）。')},
 # ---- Central Europe
 'P00869-02': {'mil': MILC('Its army was abolished (1868); the Austrian customs union is no protectorate (S427 D5).', '其军于1868年废除；奥地利关税同盟非保护关系（S427 D5）。')},
 # ---- East Africa
 'P00792-12': {'cult': G3C('Literacy and churches came with the missions and the state church: hosted religion and policy (G3).', '识字与教堂随差会与国家教会而来：所容之宗教与政策（G3）。'),
               'soc': ('D', 'Fanompoana forced labour bound the free subjects through the phase, as before 1883 (Campbell) (G9.1).', '法诺姆波阿纳劳役贯穿本阶段束缚自由臣民，同1883年前（坎贝尔）（G9.1）。', 'D7', 'imeD')},
 'P00840-04': {'mil': ENDM("Defeated at Chelenqo by Menelik (1887), which ends the phase: graded on its earlier years (G4.1).", '于切伦科为孟尼利克所败（1887年），终结本阶段：按此前年份评定（G4.1）。')},
 'P00968-03': {'soc': ('C', 'Revolts of subject peoples and famine are named, but no share bound or toll of a tenth is recorded for Gaza (G9.2, G9.3).', '写明属民起事与饥荒，然未见加扎之受役比例或十分之一之死亡（G9.2、G9.3）。', 'D8', 'noshr')},
 'P01038-03': {'mil': PAT('Under the Italian protection treaty of 1889, with Italian subsidies and arms (§4.2 D: patron named).', '依1889年意大利保护条约，受意大利补贴与军械（§4.2 D：写明保护者）。'),
               'cult': ('C', 'The Osmanya script came only in the 1920s (G4.2); letters and Islamic learning in the common forms.', '奥斯曼亚文字至1920年代方出（G4.2）；文字与伊斯兰学问循通行之式。', 'D3', 'g42')},
 'P02363-04': {'cult': G3C('The Livingstonia schools and literacy are hosted mission work (G3); ancestor cults in the common forms.', '利文斯通尼亚学校与识字属所容之差会之作（G3）；祖先崇拜循通行之式。')},
 'P02364-04': {'mil': ENDM("Gomani was shot by British forces (1896) at the phase's end: graded on its earlier years (G4.1).", '戈马尼于末年为英军射杀（1896年）：按此前年份评定（G4.1）。')},
 'P00594-09': {'mil': ('D', "Beaten at Shangi (1896) by the Congo Free State's Force Publique in a two-year phase (§4.2 D: invader named).", '两年之阶段中于尚吉为刚果自由邦公安军所败（1896年）（§4.2 D：写明侵略者）。', 'D1', 'occd2')},
 # ---- East Asia
 'P00681-04': {'econ': VDE("Income per head in the world's bottom fifth (10th pct, V-Dem); the Gwangmu land survey (1898-1904).", '人均收入居世界末五分之一（第10百分位，V-Dem）；光武量田（1898—1904年）。'),
               'mil': OVR('Japanese troops occupied Korea in the Russo-Japanese War (1904) (§4.2 D: invader named).', '日俄战争中日军占领韩国（1904年）（§4.2 D：写明侵略者）。'),
               'soc': VDL("Life expectancy in the world's bottom fifth (2nd pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第2百分位，V-Dem）（G9）。')},
 'P01061-01': {'tech': ('C', 'Herding and the first telegraph and press were the ordinary toolkit of a pastoral land (G1, G10).', '畜牧与最初之电报、印刷为牧区通行技术（G1、G10）。', 'D4', 'infra'),
               'soc': ('C', 'Lamas were about a third of men, and debts and corvée are named, but no share bound is recorded (G9.1, G10).', '喇嘛约占男子三分之一，写明债务与差役，然未见受役比例（G9.1、G10）。', 'D7', 'noshr')},
 # ---- North Africa
 'P01041-02': {'soc': ('D', 'The famine of 1888-1892 killed about 1.5 million; war, famine and disease cut the Sudan from about 7 to 2-3 million (G9.2).', '1888—1892年饥荒死约一百五十万；战争、饥荒与疾病使苏丹自约七百万降至二三百万。', 'D9', 'mahD')},
 'P00845-11': {'econ': ('C', 'Debts and the failed tartib tax (1901), without default or famine: no breakdown inside the phase (§4.1 D; G6).', '债务与失败之塔尔提卜税（1901年），无违约或饥荒：本阶段内无崩坏（§4.1 D；G6）。', 'D2', 'nobrk'),
               'mil': CIV("Bu Himara's pretender rising held the north-east and is read under Governance (G3.1); no outside occupation inside the phase.", '布·希马拉之僭位起事据东北，于治理中判读（G3.1）；本阶段内无外部占领。')},
 'P01041-04': {'mil': OVR('The Anglo-Egyptian army routed it at Omdurman (1898) and Umm Diwaykarat (1899) (§4.2 D: invader named).', '英埃联军于恩图曼（1898年）与乌姆迪瓦伊卡拉特（1899年）击溃之（§4.2 D：写明侵略者）。')},
 'P00845-12': {'mil': OVR('France occupied Oujda and Casablanca (1907) and Spain the north (§4.2 D: invaders named).', '法国占乌季达与卡萨布兰卡（1907年），西班牙占北部（§4.2 D：写明侵略者）。')},
 # ---- Polynesia
 'P00906-13': {'mil': ENDM('Planter rifle companies backed the constitution of 1887; US marines landed for the overthrow (1893) at the end (G4.1).', '种植园主之步枪队支持1887年宪法；美军陆战队于末年为推翻王国登陆（1893年）（G4.1）。')},
 'P01047-02': {'mil': PAT("Held power with the US minister's backing and marines from the Boston (1893) (§4.2 D: patron named).", '赖美国公使支持与波士顿号陆战队掌权（1893年）（§4.2 D：写明保护者）。')},
 'P01047-01': {'mil': MILC('Its National Guard put down the royalist rising (1895); annexation came at the end (1898) (S427 D5).', '其国民警卫队平定保王派起事（1895年）；兼并在末年（1898年）（S427 D5）。')},
 # ---- Southern Africa
 'P02404-01': {'mil': PAT('Under the German protection treaty of 1885, with a small band of gunmen (§4.2 D: patron named).', '依1885年德国保护条约，仅有小股枪手（§4.2 D：写明保护者）。')},
 'P02375-07': {'econ': ('C', 'The trade fair declined with the slave trade, a slump without a recorded breakdown (§4.1 D; G6).', '集市随奴隶贸易而衰，属衰退而无崩坏之记载（§4.1 D；G6）。', 'D2', 'nobrk'),
               'mil': CIV('Civil war among the clans is read under Governance (G3.1); the Portuguese crushed the revolt only at the end (1912).', '诸氏族之内战于治理中判读（G3.1）；葡萄牙至末年方镇压起事（1912年）。'),
               'soc': ('D', 'At least half the people of Kasanje were enslaved in the nineteenth century (enwiki) (G9.1).', '十九世纪卡桑热至少半数人口为奴（英文维基）（G9.1）。', 'D8', 'shr')},
 'P02395-01': {'mil': MILC('A handful of burghers; the Transvaal took it in at the end (1891) (S427 D5).', '仅数名市民；末年并入德兰士瓦（1891年）（S427 D5）。')},
 'P02381-05': {'econ': ('C', 'Concessions covered most of the country, but no breakdown inside the phase is recorded (§4.1 D; G6).', '特许权遍及全国，然本阶段内未见崩坏（§4.1 D；G6）。', 'D2', 'nobrk')},
 'P02376-04': {'econ': ('C', "The rubber price crash (1902) fell at the phase's end: graded on its earlier years (G4.1; §4.1 D).", '橡胶价格崩落（1902年）在末年：按此前年份评定（G4.1；§4.1 D）。', 'D2', 'end')},
 'P02388-02': {'econ': ('D', 'Drought, locusts and the rinderpest of 1896 killed the herds and crops: a breakdown inside the phase (§4.1 D).', '旱灾、蝗灾与1896年牛瘟毁其牲畜与庄稼：本阶段内之崩坏（§4.1 D）。', 'D2', 'brk'),
               'mil': ENDM("Overrun by the Transvaal's artillery (1898) at the phase's end: graded on its earlier years (G4.1).", '末年为德兰士瓦之炮兵所破（1898年）：按此前年份评定（G4.1）。')},
 'P02406-02': {'soc': ('C', "The famine of 1915 came near the phase's end: graded on its earlier years (G4.1, G9.2).", '1915年饥荒近阶段末：按此前年份评定（G4.1、G9.2）。', 'D9', 'endS')},
 # ---- South America
 'P00940-10': {'mil': ('C', 'Brazilian troops stayed until 1876, a sixth of the phase; for most of its years no outside power held it (G4.1).', '巴西军驻至1876年，占本阶段六分之一；多数年份无外部势力据之（G4.1）。', 'D1', 'most')},
 'P00992-11': {'mil': OVR('Chile won the War of the Pacific, took Tarapacá and occupied Lima (1881-1883) (§4.2 D: invader named).', '智利赢得太平洋战争，取塔拉帕卡并占领利马（1881—1883年）（§4.2 D：写明侵略者）。')},
 'P00989-14': {'econ': UPM('The silver boom of Huanchaca, but income per head 22nd pct (V-Dem): one resource, below the upper fifth.', '万查卡之白银繁荣，然人均收入第22百分位（V-Dem）：单一资源，未及上五分之一。'),
               'tech': ADOPT('The railway to the Pacific (1892) was built by a British-Chilean firm and used as elsewhere (G3.1).', '通往太平洋之铁路（1892年）由英智公司修建，使用如他处（G3.1）。'),
               'soc': ('C', 'Kuruyuki (1892) and the sale of communal lands are named, but no share lost is recorded; life expectancy 27th pct (V-Dem).', '写明库鲁尤基（1892年）与公社土地出售，然未见损失比例；预期寿命第27百分位（V-Dem）。', 'D9', 'notoll')},
 'P00975-10': {'econ': VDE("Income per head in the world's bottom fifth (15th pct, V-Dem); the cacao boom was only beginning.", '人均收入居世界末五分之一（第15百分位，V-Dem）；可可繁荣方始。')},
 'P00992-12': {'econ': VDE("Income per head in the world's bottom fifth (10th pct, V-Dem); the Grace Contract (1889) traded the railways for the debt.", '人均收入居世界末五分之一（第10百分位，V-Dem）；格雷斯合同（1889年）以铁路抵债。')},
 'P01045-01': {'econ': VDE("Income per head in the world's bottom fifth (20th pct, V-Dem), at the line; the Thousand Days' War.", '人均收入居世界末五分之一（第20百分位，V-Dem），恰在线上；千日战争。'),
               'mil': CIV("The Thousand Days' War is civil war, read under Governance (G3.1); Panama was lost to a US-backed secession at the end (1903).", '千日战争属内战，于治理中判读（G3.1）；巴拿马于末年在美国支持下分离（1903年）。')},
 # ---- South Asia
 'P01054-01': {'mil': MILC('Dzong militias only; the British treaty of Punakha came at the end (1910) (S427 D5).', '仅有宗堡民兵；英国之普那卡条约在末年（1910年）（S427 D5）。'),
               'tech': ('C', 'No roads or modern schools is poverty, not a missing technique; farming and building were the ordinary toolkit (G1, G10).', '无道路与新式学校属贫穷，非缺少技术；农耕与营建为通行技术（G1、G10）。', 'D4', 'infra'),
               'soc': ('C', 'Serf and corvée labour are named, but no share bound is recorded for Bhutan (G9.3).', '写明农奴与差役，然未见不丹之受役比例（G9.3）。', 'D7', 'noshr')},
 # ---- Southern Europe
 'P00953-03': {'econ': VDE("Income per head in the world's bottom fifth (19th pct, V-Dem); railways on foreign debt.", '人均收入居世界末五分之一（第19百分位，V-Dem）；以外债修铁路。'),
               'mil': ('C', 'Lost the battle of Slivnitsa (1885) to Bulgaria but no land: lost battles, not an overrunning (S427 D5).', '于斯利夫尼察败于保加利亚（1885年）而未失地：败仗非被侵夺（S427 D5）。', 'D1', 'fail')},
 'P01027-02': {'econ': VDE("Income per head in the world's bottom fifth (6th pct, V-Dem), despite Ploiești oil and grain exports.", '人均收入居世界末五分之一（第6百分位，V-Dem），虽有普洛耶什蒂石油与谷物出口。'),
               'soc': ('C', 'The peasant revolt of 1907 was crushed with hundreds to 11,000 dead, under a hundredth; life expectancy 60th pct (V-Dem).', '1907年农民起事被镇压，死者数百至一万一千，不足百分之一；预期寿命第60百分位（V-Dem）。', 'D9', 'notoll')},
 'P01040-07': {'mil': PAT('The army was officered and commanded by Russians and its war minister was a Russian general (§4.2 D: patron named).', '军队由俄国军官统领，其陆军大臣为俄国将军（§4.2 D：写明保护者）。')},
 'P00979-10': {'mil': ('C', "Routed by the Ottomans in 1897, the first year, and at war again only at the end (1912): graded on most of its years (G4.1).", '1897年（本阶段首年）为奥斯曼所败，至末年（1912年）方再战：按多数年份评定（G4.1）。', 'D1', 'most')},
 'P00953-04': {'econ': VDE("Income per head in the world's bottom fifth (15th pct, V-Dem); the Customs War with Austria (1906-1911).", '人均收入居世界末五分之一（第15百分位，V-Dem）；与奥地利之关税战（1906—1911年）。'),
               'soc': ('D', 'Serbia lost about a sixth to a quarter of its people in 1914-1918 to war, typhus and occupation (G9.2).', '塞尔维亚于1914—1918年因战争、斑疹伤寒与占领失人口约六分之一至四分之一（G9.2）。', 'D9', 'serbD')},
 'P01040-03': {'soc': ('C', 'About 140,000 died in the wars of 1912-1918 (enwiki), about 3 % of some 4.5 million: under a tenth (G9.2).', '1912—1918年诸战约十四万人死亡（英文维基），约占四百五十万之3%：不足十分之一（G9.2）。', 'D9', 'bulC')},
 # ---- Southeast Asia
 'P01646-01': {'soc': ('C', 'Limited evidence; schools and the Malolos Literary University in the common forms of its age (G5).', '证据有限；学校与马洛洛斯文学大学循当世通行之式（G5）。', 'D14', 'reg')},
 'P01646-02': {'soc': CAT('War deaths, famine and cholera in the war zones are named, but no share lost in 1899 is recorded (G9.2).', '写明战区之战死、饥荒与霍乱，然未见1899年之损失比例（G9.2）。')},
 # ---- West Africa
 'P00833-03': {'cult': G3C('Islamic learning was shared across the western Sahara (G3); no work of its own is named.', '伊斯兰学问为西撒哈拉所共有（G3）；未见其自身之作。'),
               'tech': ARMS('Firearms bought from Europeans are Military (G3.1); herding and oasis crafts were the ordinary toolkit.', '自欧洲人购入之火器属军事（G3.1）；畜牧与绿洲工艺为通行技术。')},
 'P02268-04': {'tech': ('C', 'Iron, horses, cotton weaving and earthen building were the ordinary toolkit of its age.', '铁器、马匹、棉织与夯土建筑为当世通行技术。', 'D4', 'lab'),
               'soc': SENEG("Sine's nobles held slaves as well", '锡内之贵族亦蓄奴')},
 'P00764-07': {'soc': ('D', 'About half the people of Sierra Leone were enslaved (enwiki, after Lovejoy) (G9.1).', '塞拉利昂约半数人口为奴（英文维基，据洛夫乔伊）（G9.1）。', 'D8', 'shr')},
 'P02289-05': {'econ': ONE('B', 'The Ondo road to Lagos carried the eastern Yoruba trade: one route, B at most (S416 D5).', '通往拉各斯之翁多道路承载约鲁巴东部之贸易：单一商路，至多B（S416 D5）。'),
               'soc': YOR("Ondo's chiefs turned their wealth into slaves", '翁多诸酋将财富化为奴隶')},
 'P02274-04': {'mil': OVR("Samori's and Babatu's armies overran its western and northern lands in the 1890s (§4.2 D: invaders named).", '1890年代萨莫里与巴巴图之军侵夺其西部与北部（§4.2 D：写明侵略者）。'),
               'soc': CAT("Raids by Samori's and Babatu's armies are named, but no share of the people lost is recorded (G9.2).", '写明萨莫里与巴巴图之军劫掠，然未见人口损失比例（G9.2）。')},
 'P02277-03': {'mil': ENDM("Overrun by Samori (1895) at the phase's end: graded on its earlier years (G4.1).", '末年为萨莫里所破（1895年）：按此前年份评定（G4.1）。'),
               'soc': ('C', "The devastation of the towns (1895) came at the phase's end (G4.1); no share in bondage recorded for Gyaman (G9.3).", '诸城之毁（1895年）在末年（G4.1）；未见贾曼之依附比例（G9.3）。', 'D9', 'endS')},
 'P02297-02': {'cult': G3C("Masks and the Ifa cult were shared with the Yoruba and Igbo lands (G3); the Ata's court in the common forms.", '面具与伊法崇拜与约鲁巴、伊博地区共有（G3）；阿塔之宫廷循通行之式。')},
 'P02301-03': {'soc': NIG('house slaves in the Okrika canoe houses', '奥克里卡独木舟之家之家奴')},
 'P00841-02': {'tech': ('C', 'The tata of Sikasso is Military (G3.1); farming, smithing and earthen building were the ordinary toolkit.', '锡卡索之城塞属军事（G3.1）；农耕、锻冶与夯土建筑为通行技术。', 'D4', 'g31a'),
               'soc': WSUD('the Bagoé frontier was depopulated by war', '巴戈埃边地因战争而空')},
 'P00894-06': {'soc': SENEG("emigration east and the strongmen's wars", '东迁与强人之战')},
 'P02316-04': {'soc': WSUD('Juula masters and slaves at Bobo-Dioulasso', '博博迪乌拉索之久拉主人与奴隶')},
 'P02299-05': {'mil': CIV('The civil war that split Abonnema from Buguma is read under Governance (G3.1); no outside invader.', '致阿邦内马与布古马分裂之内战于治理中判读（G3.1）；无外敌。'),
               'soc': NIG('canoe houses absorbed slaves and freemen', '独木舟之家吸纳奴隶与自由民')},
 'P02324-02': {'econ': ONE('B', 'Zinder on the trans-Saharan route to Kano and Tripoli: one trade route, B at most (S416 D5).', '津德尔位于通往卡诺与的黎波里之撒哈拉商路：单一商路，至多B（S416 D5）。'),
               'tech': ARMS('Locally cast cannon are Military (G3.1); farming, crafts and building were the ordinary toolkit.', '本地铸造之火炮属军事（G3.1）；农耕、工艺与营建为通行技术。'),
               'soc': HAUS('slave officials and farms at Zinder', '津德尔之奴隶官员与农庄')},
 'P00857-09': {'soc': ('D', 'About a third of the Ashanti were enslaved (enwiki, after Lovejoy) (G9.1).', '约三分之一阿散蒂人为奴（英文维基，据洛夫乔伊）（G9.1）。', 'D8', 'shr')},
 'P01039-02': {'tech': ARMS('Local manufacture and repair of firearms served the sofas and are Military (G3.1).', '火器之本地制造与修理服务于索法军，属军事（G3.1）。'),
               'soc': WSUD('each area was devastated before evacuation', '撤离前每地皆遭破坏')},
 'P02282-03': {'soc': ('C', 'Slavery is named, but the regional share is a nineteenth-century figure and no share is recorded for these years (G9.3).', '写明奴隶制，然区域比例为十九世纪之数，此期未见比例（G9.3）。', 'D8', 'c20')},
 # ---- West Asia
 'P01987-01': {'cult': ('B', "Tarim's religious schools drew students from the Hadrami diaspora: one city's learning, B at most (A test, 3).", '塔里姆之宗教学校吸引哈德拉米侨民子弟：一城之学，至多B（A的检验，3）。', 'D3', 'one')},
 'P01015-05': {'mil': PAT('British warships defended Muscat against the interior (1895), and a subsidy and treaties bound it (§4.2 D: patron named).', '英舰为马斯喀特抵御内地（1895年），并以补贴与条约相约束（§4.2 D：写明保护者）。')},
 'P00903-07': {'mil': PAT("The Cossack Brigade under Russian officers was the shah's only effective force (§4.2 D: patron named).", '俄籍军官统领之哥萨克旅为国王唯一有效之军（§4.2 D：写明保护者）。'),
               'soc': VDL("Life expectancy in the world's bottom fifth (4th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第4百分位，V-Dem）（G9）。')},
 'P00621-15': {'tech': ARMS('A modern army with German advisers is Military (G3.1); railways and the telegraph were received and used as elsewhere.', '德国顾问训练之新军属军事（G3.1）；铁路与电报为传入且使用如他处。'),
               'soc': ('D', 'The Armenian genocide (0.6-1.5 million), the Assyrian and Greek deportations and the war famines killed well over a tenth (G9.2).', '亚美尼亚种族灭绝（六十万至一百五十万）、亚述与希腊人之驱逐及战时饥荒致死远逾十分之一（G9.2）。', 'D9', 'armD')},
}
REST_CELLS = {k: v for k, v in REST_CELLS.items() if v}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
_SR = {}
for _sid in ('P02375-07', 'P00764-07', 'P02289-05', 'P02301-03', 'P00841-02', 'P00894-06', 'P02316-04', 'P02299-05', 'P00857-09', 'P01039-02', 'P02268-04', 'P02282-03'):
    _SR[_sid] = SRCY
for _sid in ('P02324-02', 'P02325-01'):
    _SR[_sid] = SRCL
for _sid in ('P00927-13', 'P00927-14', 'P00995-07', 'P01002-09', 'P00990-11', 'P01002-10', 'P02459-01', 'P00990-12', 'P00995-08', 'P00999-18',
             'P00681-04', 'P00989-14', 'P00975-10', 'P00992-12', 'P01045-01', 'P00953-03', 'P01027-02', 'P00953-04', 'P00903-07'):
    _SR[_sid] = VD
_SR['P02342-02'] = ('congo_free_state_decline',)
_SR['P01041-02'] = ('sudan_famine_1888',)
_SR['P01040-03'] = ('bulgaria_war_losses',)
_SR['P00621-15'] = ('ottoman_ww1_losses',)
_SR['P00953-04'] = VD + ('serbia_ww1_losses',)
_SR['P00792-12'] = ('campbell_fanompoana',)
for _sid, _s in _SR.items():
    t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], t[3], _s)



# ================================================================ S433 additions (M1f-6, era E10, rubric 4.5)
SES = 'S433'
PART = 'M1f-6'
RUBRIC = '4.5'
ERA = 'E10'
RUNGD = 'D13'
PROBE = False
RS.update({
 'e10E': ("income per head below the top tenth (V-Dem) that S427 D4 a asks of Economy A from 1800, as for France and the German Empire (S431, S432 D13): B, one grade under the rung as drawn (D13 a).",
          '人均收入未及S427 D4 a所定1800年后经济A须居之前十分之一（V-Dem），同法国与德意志帝国（S431、S432 D13）：B，较阶梯原定低一级（D13 a）。'),
 'planE': ("income per head at the 61st pct (V-Dem), below the top tenth; the five-year plans are a notable economic innovation of most of the phase, as fiscal innovation carried B for Japan (S431 D2): B, one grade under the rung as drawn (D13 a).",
           '人均收入第61百分位（V-Dem），未及前十分之一；五年计划为贯穿多数年份之显著经济创新，同财政创新使日本得B（S431 D2）：B，较阶梯原定低一级（D13 a）。'),
 'cnE': ("income per head at the 9th pct (V-Dem), in the world's bottom fifth, as for Qing (S431 D11): D, one grade under the rung as drawn (D13 a).",
         '人均收入第9百分位（V-Dem），居世界末五分之一，同清（S431 D11）：D，较阶梯原定低一级（D13 a）。'),
 'cnM': ("Japan took Manchuria (1931), fought at Shanghai (1932) and took Rehe (1933) inside the phase: repeatedly overrun, the D row with the invader named, one grade under the rung as drawn (§4.2 D; D13 a).",
         '日本于本阶段内取东北（1931年）、战于上海（1932年）、取热河（1933年）：屡遭侵夺，D档并写明侵略者，较阶梯原定低一级（§4.2 D；D13 a）。'),
 'jpS': ("about 3.1 million Japanese war dead (about 3 % of the stored 104 million) and the forced mobilisation of Koreans, most of it after 1938: under a tenth, C, one grade above the rung as drawn (G9.1, G9.2; D13 a).",
         '日本战死约三百一十万（约占所存一亿零四百万之3%），朝鲜人之强制动员多在1938年后：不足十分之一，C，较阶梯原定高一级（G9.1、G9.2；D13 a）。'),
 'usS': ("life expectancy at the 85th pct (V-Dem), below the top tenth that S427 D4 a asks of Social welfare A from 1800, as for the German Empire (S431 D13): B on Social Security, one grade under the rung as drawn (D13 a).",
         '预期寿命第85百分位（V-Dem），未及S427 D4 a所定1800年后民生A须居之前十分之一，同德意志帝国（S431 D13）：依社会保障为B，较阶梯原定低一级（D13 a）。'),
 'kolkD': ("collective farmers, most of the people, were denied passports and free movement from December 1932 (enwiki, Kessler): personal bondage of most of the people, D as serfdom is (G9.1; S428 D13; D7 a); the famine of 1930-1933 is named.",
           '自1932年12月，集体农庄庄员（人口之大部）不得领护照、不得自由迁徙（英文维基、凯斯勒）：大部分人口之人身依附，同农奴制为D（G9.1；S428 D13；D7 a）；并写明1930—1933年饥荒。'),
 'ethS': ("the Anti-Slavery Society counted about 2 million slaves in the early 1930s among 8-16 million people (enwiki): about a fifth, D from 1800 (G9.1; D7 a).",
          '反奴隶制协会计1930年代初奴隶约二百万，人口八百万至一千六百万（英文维基）：约五分之一，1800年后为D（G9.1；D7 a）。'),
 'tibD': ("Goldstein finds all laymen but a few hundred noble families hereditary serfs tied to estates (Miller disputes the word): serfdom of most of the people, D (G9.1; D7 a).",
          '戈尔斯坦认为除数百贵族家庭外，俗人皆为世袭农奴、附于庄园（米勒对此称谓有异议）：大部分人口为农奴，D（G9.1；D7 a）。'),
 'gerS': ("some 7 million German dead (Overmans, Kammerer), the death camps in annexed Poland and 7.6 million forced labourers in 1944, a fifth of the labour force: about a tenth, D (G9.1, G9.2; D7 a).",
          '德国约七百万人死亡（奥弗曼斯、卡默勒），被吞并之波兰境内有死亡营，1944年强迫劳工七百六十万，占劳动力五分之一：约十分之一，D（G9.1、G9.2；D7 a）。'),
 'ussrW': ("about 27 million Soviet dead in 1941-1945, over a tenth of some 197 million (enwiki), and the deportation of whole peoples: D (G9.2; D9 a).",
           '1941—1945年苏联约二千七百万人死亡，逾约一亿九千七百万之十分之一（英文维基），并有整个民族之流放：D（G9.2；D9 a）。'),
 'chinaC': ("15-20 million war dead, 3-4 % of some 470 million, and the Henan famine (0.7-2 million, one province): under a tenth, C with the toll named (G9.2 readings 2 and 3; D9 a).",
            '战争死亡一千五百万至二千万，约占四亿七千万之3%至4%，河南饥荒七十万至二百万（一省）：不足十分之一，C并写明死亡数（G9.2读法二、三；D9 a）。'),
 'nlC': ("deaths at home (about 200,000, with 102,000 Jews) and in the stored Indies (2.4-4 million under the Japanese) were about 4-5 % of some 79 million: under a tenth, C (G9.2 reading 4; D8 a).",
         '本土死亡约二十万（含犹太人十万二千），所存东印度于日占期间死亡二百四十万至四百万，合计约占七千九百万之4%至5%：不足十分之一，C（G9.2读法四；D8 a）。'),
 'beC': ("about 88,000 Belgian dead and 25,000 Jews deported, about 1 % even without the stored Congo: under a tenth, C (G9.2 reading 4; D8 a).",
         '比利时约八万八千人死亡，犹太人二万五千被驱逐，不计所存刚果亦约1%：不足十分之一，C（G9.2读法四；D8 a）。'),
 'vichyC': ("the anti-Jewish statutes and the round-ups of 1942 are named; most deportations came after the phase and no toll of a tenth is recorded: C (G9.2; D9 a).",
            '写明反犹法令与1942年之搜捕；驱逐多在本阶段之后，未见十分之一之死亡：C（G9.2；D9 a）。'),
 'ukF': ("the influenza of 1918 killed 12-14 million in British India and the war about 900,000 Britons: about 3 % of the stored empire of 450 million, B at most (G9.2 reading 4; D8 a).",
         '1918年流感于英属印度致一千二百万至一千四百万人死亡，大战致英人约九十万死亡：约占所存帝国四亿五千万之3%，至多B（G9.2读法四；D8 a）。'),
 'ukB': ("the Bengal famine (1943) killed 2.1-3 million inside the stored empire of 540 million, under 1 %, and the pensions and insurance held: B (G9.2 reading 4; D8 a).",
         '孟加拉饥荒（1943年）于所存帝国五亿四千万之内致二百一十万至三百万人死亡，不足1%，养老金与保险维持：B（G9.2读法四；D8 a）。'),
 'iranF': ("the famine of 1917-1919 killed about 2 million (the mainstream estimate; Majd's 8-10 million is disputed) of some 11 million, and life expectancy sat at the 2nd pct: D (G9.2; D9 a).",
           '1917—1919年饥荒致约二百万人死亡（主流估计；马吉德之八百万至一千万有争议），人口约一千一百万，且预期寿命居第2百分位：D（G9.2；D9 a）。'),
 'arm2D': ("famine and typhus killed nearly 200,000 in 1918-1919 (Hovannisian), about a fifth of the republic, and the phase ran on: D (G9.2; D9 a).",
           '1918—1919年饥荒与斑疹伤寒致近二十万人死亡（霍万尼西安），约占共和国五分之一，阶段延续：D（G9.2；D9 a）。'),
 'somD': ("the clan wars after the British withdrawal killed an estimated third of the protectorate's men (HistoryNet, after Jardine), and the war ran on to 1920: D (G9.2; D9 a).",
          '英军撤出后之氏族战争致保护地男子约三分之一死亡（HistoryNet，据贾丁），战事延至1920年：D（G9.2；D9 a）。'),
 'ndhD': ("the Ustaša killed 330,000-390,000 Serbs, some 32,000 Jews and 26,000 Roma of 6.3 million in 1941-1945, and the war went on in its lands: about a tenth, D (G9.2; D9 a).",
          '1941—1945年乌斯塔沙于六百三十万人中杀害塞尔维亚人三十三万至三十九万、犹太人约三万二千、罗姆人二万六千，战事持续：约十分之一，D（G9.2；D9 a）。'),
 'finC': ("about 95,000 Finns died in the two wars and 400,000 Karelians were resettled: about 2.5 %, under a tenth, C (G9.2; D9 a).",
          '两次战争中芬兰约九万五千人死亡，卡累利阿人四十万迁居：约2.5%，不足十分之一，C（G9.2；D9 a）。'),
 'warC': ("war deaths or a famine are named, but no toll of about a tenth is recorded for its own lands: C (G9.2 reading 6; D9 a).",
          '写明战争死亡或饥荒，然其本土未见约十分之一之死亡：C（G9.2读法六；D9 a）。'),
 'mexD': ("life expectancy at the 12th pct (V-Dem) and the revolution's demographic loss of about 2 million in 1910-1921 (McCaa), the deaths peaking in 1914-1916: D (G9, G9.2; D11 a).",
          '预期寿命第12百分位（V-Dem），且1910—1921年革命之人口损失约二百万（麦卡），死亡于1914—1916年最多：D（G9、G9.2；D11 a）。'),
 'brk2': ("a breakdown fills a short phase or recurs in it (output per head down a fifth or more, hyperinflation, war devastation or occupation): D (§4.1 D, G6, G4.1; D10 a).",
          '崩坏充满短阶段或于阶段内反复（人均产出降五分之一以上、恶性通胀、战争破坏或占领）：D（§4.1 D、G6、G4.1；D10 a）。'),
 'brkN': ("the breakdown is named, but it took a few years of a long phase: graded on most of its years (G4.1; §4.1; D10 a).",
          '写明崩坏，然仅占长阶段之数年：按多数年份评定（G4.1；§4.1；D10 a）。'),
 'occ2': ("the Rhineland was under Allied occupation for most of the phase and the Ruhr was seized (1923-1925): occupied by outside powers inside the phase, the D row with the powers named (§4.2 D; S427 D5 a).",
          '莱茵兰于本阶段多数年份为协约国占领，鲁尔被占（1923—1925年）：本阶段内为外部势力所占，D档并写明该等势力（§4.2 D；S427 D5 a）。'),
 'ulife': ("V-Dem's life expectancy for Uruguay is flat at 32.7 years through the phase (an interpolation), so its percentile is not read; the welfare laws of 1915-1919 and free secondary schooling carry B, not A (G9.3; D12 a).",
           'V-Dem之乌拉圭预期寿命于本阶段平直为32.7岁（系插值），故不读其百分位；1915—1919年之福利立法与免费中学教育可为B，非A（G9.3；D12 a）。'),
 'mexS': ("life expectancy at the 38th pct (V-Dem), below the middle: the land reform and the schools are reforms, not a measured livelihood of most of the phase: C (G9.3; D12 a).",
          '预期寿命第38百分位（V-Dem），低于中位：土地改革与学校属改革，非贯穿多数年份之可计生计：C（G9.3；D12 a）。'),
 'crS': ("social security (1941) and the labour code (1943) with life expectancy at the 60th pct carry B; A needs the indicator in about the top tenth (S427 D4 a; D12 a).",
         '社会保障（1941年）与劳工法（1943年），预期寿命第60百分位，可为B；A须指标约居前十分之一（S427 D4 a；D12 a）。'),
 'move': ("one movement, however famous and taken up abroad, without a leading centre's breadth: B at most (A test, 3; G1 v4.4; D3 a).",
          '一个运动，虽著名且为外国取法，而无首要中心之广度：至多B（A的检验第3项；G1 v4.4；D3 a）。'),
 'uniC': ("a new national university, school policy or press is the common provision of its age, not a cultural form of note (G1 v4.4, G3.1; D3 a).",
          '新设之国立大学、教育政策或报刊为当世通行之设施，非著名之文化形式（G1 v4.4、G3.1；D3 a）。'),
 'jpE': ("income per head at the 58th pct (V-Dem), below about the upper fifth, and no fiscal or monetary innovation of note in these years (the return to gold in 1930 failed): C, as for Italy and Sweden (S432 D2 a; D2 a).",
         '人均收入第58百分位（V-Dem），未及约上五分之一，此期亦无显著之财政或货币创新（1930年恢复金本位失败）：C，同意大利与瑞典（S432 D2 a；D2 a）。'),
 'trE': ("output per head fell by about a quarter in 1939-1945 (V-Dem) under mobilisation and the Varlık tax: a breakdown over most of the phase, D (§4.1 D, G6; D10 a).",
         '1939—1945年动员与财富税之下人均产出降约四分之一（V-Dem）：崩坏贯穿本阶段多数年份，D（§4.1 D、G6；D10 a）。'),
 'occG': ("occupation is read under Military (G3.1); the government is read where it governed, the colonies and the forces abroad: tests ordinary (G8.1).",
          '占领于军事中判读（G3.1）；政府就其所治之处判读，即殖民地与海外军队：各项一般（G8.1）。'),
 'monS': ("prosperity is not a livelihood fact (G9.3), and none held for most of the phase is named: C (D12 a).",
          '繁荣非生计事实（G9.3），亦未写明贯穿多数年份者：C（D12 a）。'),
 'saC': ("the exclusion of the African majority from land under the Land Acts and the pass laws is a loss of livelihood for a large part of the people (G9): D kept.",
         '依土地法与通行证法将非洲人多数排斥于土地之外，属大部分人口失去生计（G9）：维持D。'),
 'swS': ("life expectancy at the 90th pct (V-Dem), but no old-age insurance until 1948 and wartime rationing: the A row's relief is not shown above the leaders', B (§4.6; G9.3; D12 a).",
         '预期寿命第90百分位（V-Dem），然1948年前无养老保险，且战时配给：A档之赈济未见高于领先者，B（§4.6；G9.3；D12 a）。'),
 'fisc2': ("a notable fiscal or monetary innovation of most of the phase carries B below the upper fifth, as for Mexico and Japan (S431, S432 D2 a; D2 a).",
           '贯穿多数年份之显著财政或货币创新，于上五分之一以下仍可为B，同墨西哥与日本（S431、S432 D2 a；D2 a）。'),
 'csM': ("a well-armed army that never fought: it yielded the Sudetenland at Munich (1938) at the phase's end; holding its own is the C row (§4.2 C; G4.1).",
         '军备精良而未曾作战：至阶段末于慕尼黑让出苏台德（1938年）；自保属C档（§4.2 C；G4.1）。'),
 'rungE10': ("the rung read to the ladder's E10 grade, line rewritten with the phase's own facts (S393 D8; D13 a).",
             '依E10阶梯之等级判读，理由以本阶段之事实改写（S393 D8；D13 a）。'),
 'belS': ("Belgium's insurance laws and compulsory schooling reached the home provinces; the stored people include the Congo, where no famine or toll of a tenth is recorded in these years: B kept to the ladder (G9.2 reading 4).",
          '比利时之保险法与义务教育及于本土；所存人口含刚果，此期该地未见饥荒或十分之一之死亡：依阶梯维持B（G9.2读法四）。'),
})
SOURCES = [
 ('ethiopia_slavery_1930s', 'enwiki "Modernization under Haile Selassie" (the Anti-Slavery Society\'s estimate of 2 million slaves in the early 1930s) and "Slavery in Ethiopia"; Library of Congress, In Custodia Legis, "Abolition of slavery in Ethiopia" (2012) (read through search extracts, S433)',
  'https://blogs.loc.gov/law/2012/02/abolition-of-slavery-in-ethiopia/',
  'About 2 million slaves in the early 1930s among an estimated 8-16 million people; the decrees of 1923-1924 were only partly applied; abolition in 1942. Source for S433 D7 (Ethiopia 1916-1930 and 1930-1936, Social welfare D).'),
 ('soviet_famine_1932', 'enwiki "Soviet famine of 1930-1933" (5.7-8.7 million dead); Markevich, Naumenko and Qian, "The Soviet Great Famine, 1932-33" (TCD seminar paper, 2020: Davies and Wheatcroft 5.5-6.5 million) (read through search extracts, S433)',
  'https://en.wikipedia.org/wiki/Soviet_famine_of_1930%E2%80%931933',
  'Famine deaths across the grain regions, Ukraine and Kazakhstan; set against some 160-170 million Soviet people. Source for S433 D7 (the USSR 1928-1939, Social welfare D on the ladder).'),
 ('soviet_passport_1932', 'enwiki "Passport system in the Soviet Union" (decree of 27 December 1932; kolkhozniks without passports could not move to towns without permission); Kessler, Gijs, "The passport system and state control over population flows in the Soviet Union, 1932-1940", Cahiers du monde russe 42 (2001) (read through search extracts, S433)',
  'https://journals.openedition.org/monderusse/8464',
  'Most rural residents were denied passports until the 1970s; the traditional view is that the system tied the peasantry to the kolkhozy. Source for S433 D7 (the USSR 1928-1939, collective farmers bound: G9.1).'),
 ('russian_famine_1921', 'enwiki "Russian famine of 1921-1922" (about 5 million dead); University of Warwick, Modern Records Centre, "Famine in Russia, 1921-1922" (1 to 10 million, 5 million most often quoted) (read through search extracts, S433)',
  'https://warwick.ac.uk/services/library/mrc/explorefurther/digital/russia/famine/',
  'Famine of the Volga and Ural regions after the civil war. Source for S433 D9 (the RSFSR 1918-1921 and 1921-1922, Social welfare D).'),
 ('soviet_ww2_losses', 'enwiki "World War II casualties of the Soviet Union" (about 27 million, after Andreev, Darski and Kharkova); Ministero della Difesa (Italy), Conflitti militari e popolazioni civili, vol. I, p. 469 (26-27 million, over 13 % of the prewar people) (read through search extracts, S433)',
  'https://en.wikipedia.org/wiki/World_War_II_casualties_of_the_Soviet_Union',
  'Civilian and military losses from all war-related causes, 1941-1945. Source for S433 D9 (the USSR 1939-1945, Social welfare D).'),
 ('german_ww2_losses', 'enwiki "German casualties in World War II" (Overmans: 5.3 million military dead); HistClo after Kammerer and Kammerer (about 7.4 million military and civilian); Herbert, Ulrich, "Forced laborers in the Third Reich: an overview", ILWCH 58 (2000); National WWII Museum, "Nazi forced labor policy in Eastern Europe" (7.6 million foreign workers in August 1944, a fifth of the labour force) (read through search extracts, S433)',
  'https://doi.org/10.1017/S0147547900003677',
  'German war dead and the foreign forced labourers inside the Greater German Reich. Source for S433 D7 (the German Reich 1939-1945, Social welfare D kept).'),
 ('japan_war_losses', 'Japan Press Weekly after the Ministry of Health and Welfare (3.1 million Japanese war dead: 2.3 million military, 0.8 million civilians); Saaler, Sven, in The Asia-Pacific Journal: Japan Focus 21:10 (2023) (Korean victims of forced mobilisation about 8 million in all, about 1 million sent to Japan) (read through search extracts, S433)',
  'https://apjjf.org/?p=32864',
  'Japanese dead of 1937-1945 and the wartime mobilisation of Korean labour. Source for S433 D13 (Japan 1932-1945, Social welfare C, the rung as drawn D).'),
 ('china_war_losses', 'enwiki "Second Sino-Japanese War" (15-22 million dead) and "Chinese famine of 1942-1943" (Garnaut about 700,000; Eastman 2-3 million); History.com after Mitter (12-20 million) (read through search extracts, S433)',
  'https://en.wikipedia.org/wiki/Chinese_famine_of_1942%E2%80%931943',
  'War dead, mostly civilians, of 1937-1945 and the Henan famine of 1942-1943. Source for S433 D9 (the Republic of China 1937-1945, Social welfare D to C).'),
 ('indies_occupation_losses', 'enwiki "Japanese occupation of the Dutch East Indies" (four million dead, after Dower) and "Romusha"; NIOD, "Japanese occupation and Pacific War: numbers" (Javanese deaths about 2.5 million); van der Eng, Pierre, "Mortality from the 1944-1945 famine in Java" (ANU, 2024: net loss 3.4 million) (read through search extracts, S433)',
  'https://www.niod.nl/en/frequently-asked-questions/japanese-occupation-and-pacific-war-numbers',
  'Deaths in the Netherlands Indies under the Japanese occupation, 1942-1945, inside the stored territory of the Kingdom. Source for S433 D8 (the Netherlands 1940-1945, Social welfare D to C).'),
 ('india_influenza_1918', 'enwiki "1918 flu pandemic in India" (12-18 million; Arnold at least 12 million, about 5 % of India); Chandra, Kuljanin and Wray, Demography 49 (2012) (11-14 million excess deaths) (read through search extracts, S433)',
  'https://doi.org/10.1007/s13524-012-0116-x',
  'Influenza deaths in British India and the princely states, 1918-1919, inside the stored British Empire. Source for S433 D8 (the United Kingdom 1914-1922, Social welfare B kept).'),
 ('bengal_famine_1943', 'enwiki "Bengal famine of 1943" (0.8-3.8 million; consensus about 2.1 million, after O Grada); Britannica, "Bengal famine of 1943" (some three million) (read through search extracts, S433)',
  'https://www.britannica.com/event/Bengal-famine-of-1943',
  'Famine in Bengal, 1943-1944, inside the stored British Empire of about 540 million. Source for S433 D8 (the United Kingdom 1922-1945, Social welfare B kept).'),
 ('persian_famine_1917', 'enwiki "Persian famine of 1917-1919" (about 2 million in the mainstream view; Majd 8-10 million, disputed) (read through search extracts, S433)',
  'https://en.wikipedia.org/wiki/Persian_famine_of_1917%E2%80%931919',
  'Hunger, cholera, typhus, plague and influenza during the wartime occupation. Source for S433 D9 (Iran 1909-1925, Social welfare D kept).'),
 ('armenia_famine_1919', 'Hovannisian, Richard G., "Caucasian Armenia between Imperial and Soviet rule" (Wilson Center Occasional Paper 99, 1980: nearly 200,000 swept away by famine, contagion and exposure); Armenian National Archives (aniarc.am), 180,000 dead in the winter of 1918-1919 (read through search extracts, S433)',
  'https://www.wilsoncenter.org/sites/default/files/media/documents/publication/op99_caucasian_armenia_hovannisian_1980.pdf',
  'Famine and typhus among the refugees and people of the Republic of Armenia, about a fifth of some 900,000-1,000,000. Source for S433 D9 (Armenia 1918-1920, Social welfare D kept).'),
 ('romania_ww1_losses', 'enwiki "Romania in World War I" (about 335,000 military dead; 330,000-430,000 civilians dead of war-related causes); NZHistory, "Kingdom of Romania" (8 million people in 1916) (read through search extracts, S433)',
  'https://en.wikipedia.org/wiki/Romania_in_World_War_I',
  'Military and civilian losses of 1916-1918, close to a tenth. Source for S433 D9 (Romania 1916-1918, Social welfare D kept).'),
 ('mexico_revolution_losses', 'McCaa, Robert, "Missing millions: the human cost of the Mexican Revolution" (University of Minnesota Population Center, 2001: a demographic loss of 2.1 million, 1910-1921); El Universal after Garciadiego (read through search extracts, S433)',
  'https://users.pop.umn.edu/~rmccaa/missmill/abstract.htm',
  'Deaths, lost births and emigration; death rates peaked in 1913-1916. Source for S433 D11 (Mexico 1914-1917, Social welfare D).'),
 ('ndh_genocide', 'enwiki "Genocide of Serbs in the Independent State of Croatia" (200,000-500,000); Jewish Virtual Library, "Jasenovac" (330,000-390,000 Serbs, about 32,000 Jews; 6.3 million people); Encyclopedia.com, "Croatia, Independent State of" (26,000 Roma) (read through search extracts, S433)',
  'https://www.jewishvirtuallibrary.org/jasenovac-camp',
  'Victims of the Ustaša and the occupiers in the NDH, 1941-1945. Source for S433 D9 (the Independent State of Croatia 1943-1945, Social welfare D kept).'),
 ('tibet_serfdom', 'Goldstein, Melvyn C., "Serfdom and mobility: an examination of the institution of human lease in traditional Tibetan society", Journal of Asian Studies 30 (1971); enwiki "Serfdom in Tibet controversy" (Miller\'s objections) (read through search extracts, S433)',
  'https://doi.org/10.2307/2942716',
  'All laymen except a few hundred aristocratic families were hereditary serfs tied to a lord through an estate (Goldstein); the term is disputed. Source for S433 D7 (Tibet 1912-1934 and 1934-1951, Social welfare D kept).'),
 ('somaliland_clan_wars', 'HistoryNet, "Camelback colonialism" (an estimated third of the male population perished in the clan wars after 1910), after Jardine, Douglas, The Mad Mullah of Somaliland (London, 1923) (read through search extracts, S433)',
  'https://historynet.com/camelback-colonialism/',
  'Intertribal war after the British withdrawal to the coast (1910) and the dervish raids. Source for S433 D9 (the Dervish State 1910-1920, Social welfare D kept).'),
]
RUNGS = {'P00859-07', 'P00870-13', 'P00895-14', 'P00950-08', 'P00974-07', 'P01032-03', 'P01033-07', 'P01062-02', 'P01073-04', 'P01087-02', 'P01089-04'}
ANCHORS = set()                        # no anchor has its mid-year in 1914-1944
RUNGTXT = ('first set, all six dimensions read against the E10 rungs (the United States 1933-1945, the United Kingdom 1922-1945, the USSR 1928-1939, '
           'Germany 1933-1939, Japan 1932-1945, France 1936-1940, the Netherlands, Belgium, Fascist Italy, Nanjing China, Atatürk\'s Türkiye) and the E09 rungs near 1914.')
RUNGTXT_ZH = '第一组，六项维度均对照E10阶梯（及1914年前后之E09阶梯）判读。'
LONGSET = set()
LONGNOTE = {}
GOVNOTE = {}
NAMEONLY = set()
GOVS = set()
VD = ('vdem_v16',)
R10 = lambda g, e, z, k: (g, e, z, 'D13', k)
BRK = lambda e, z: ('D', e, z, 'D10', 'brk2')
BRKN = lambda g, e, z: (g, e, z, 'D10', 'brkN')
UPM = lambda e, z: ('C', e, z, 'D2', 'upmid')
UPE = lambda e, z: ('B', e, z, 'D2', 'upE')
FISC = lambda e, z: ('B', e, z, 'D2', 'fisc2')
SCH = lambda e, z: ('B', e, z, 'D12', 'sch4')
UNIC = lambda e, z: ('C', e, z, 'D3', 'uniC')
MOVE = lambda e, z: ('B', e, z, 'D3', 'move')
WARC = lambda e, z: ('C', e, z, 'D9', 'warC')
OCCG = ('0 0 0 0 0', 'occG')
RULES.update({
 ('tech', 'The usual technology of Central Europe.'): NOADV,
 ('soc', 'Limited evidence; ordinary for the period.'): NOEV,
})


# ================================================================ FIRST SET (101 phases; eleven E10 rungs; no anchor in the scope)
FIRST = {}
REST = {}
REST_CELLS = {}
# ---- Caribbean and Central America
P('P00990-15', '0 0 0 + 0', 'Succession: the junta handed power to the elected Arévalo (March 1945); the revolution of October 1944 opens the phase.',
  '更替：执政委员会将权力移交民选之阿雷瓦洛（1945年3月）；1944年10月革命为本阶段之始。', {
  'soc': VDL("Life expectancy in the world's bottom fifth (18th pct, V-Dem); abolishing forced labour is a reform (G9).", '预期寿命居世界末五分之一（第18百分位，V-Dem）；废除强迫劳动属改革（G9）。')}, VD)
P('P00991-02', '- 0 0 - -', 'Order weak: the civil wars of 1911, 1919 and 1924; Succession weak: the coups; Integration weak: territory under control low (V-Dem).',
  '秩序为弱：1911、1919、1924年内战；更替为弱：政变；整合为弱：实控领土低（V-Dem）。', {
  'econ': UPM('The leading banana exporter, run by the fruit companies; income per head 43rd pct (V-Dem): one export in the middle.', '香蕉出口居首，由水果公司经营；人均收入第43百分位（V-Dem）：中游之单一出口。'),
  'mil': PAT('US marines landed in 1912, 1919 and 1924 to end its civil wars (§4.2 D: power named).', '美国海军陆战队于1912、1919、1924年登陆以止其内战（§4.2 D：写明该势力）。'),
  'soc': ('C', 'Life expectancy at the 23rd pct (V-Dem), above the bottom fifth; company towns are not a measure (G9).', '预期寿命第23百分位（V-Dem），在末五分之一之上；公司城镇非生计指标（G9）。', 'D11', 'row')}, VD)
P('P00991-10', '+ 0 0 0 0', "Order: no civil war under Carías after 1933; his terms extended by amended constitutions; one strong test (G8.3).",
  '秩序：1933年后卡里亚斯治下无内战；其任期以修宪延长；仅一项为强（G8.3）。', {}, VD)
P('P00999-21', '- 0 0 - 0', 'Order weak: the risings of 1923 and 1929 and the Cristero war; Succession weak: Carranza (1920) and Obregón (1928) murdered.',
  '秩序为弱：1923、1929年叛乱与基督战争；更替为弱：卡兰萨与奥夫雷贡遇害（1920、1928）', {
  'mil': CIV('The Cristero war and the generals\' risings are civil war, read under Governance (G3.1); no outside invader.', '基督战争与将军叛乱属内战，于治理中判读（G3.1）；无外敌。'),
  'cult': MOVE("Rivera's, Orozco's and Siqueiros's murals (from 1922): one movement, taken up in the US, not a leading centre (A test, 3).", '里维拉、奥罗斯科与西凯罗斯之壁画（1922年起）：一个运动，为美国取法，非首要中心。'),
  'soc': VDL("Life expectancy at the 20th pct (V-Dem), at the line of the bottom fifth; the Cristero war (G9).", '预期寿命第20百分位（V-Dem），恰在末五分之一之线；基督战争（G9）。')}, VD)
P('P00999-22', '0 + 0 + 0', 'Administration: fiscal capacity 76th pct (V-Dem) and the oil expropriation run by the state; Succession: transfers by party rule (1934, 1940).',
  '行政：财政能力第76百分位，征收之石油由国家经营；更替：依党规交接（1934、1940年）。', {
  'econ': UPM('Oil nationalised (1938) and early industry; income per head 38th pct (V-Dem), below about the upper fifth.', '石油国有化（1938年）与初期工业；人均收入第38百分位（V-Dem），未及约上五分之一。'),
  'cult': MOVE("The muralists' public works and the Spanish exiles' presses and Colegio de México: one movement and its guests (A test, 3).", '壁画家之公共作品与西班牙流亡者之出版及墨西哥学院：一个运动及其客居者（A的检验第3项）。'),
  'soc': ('C', "Cárdenas's land grants and rural schools; life expectancy 38th pct (V-Dem), below the middle (G9.3).", '卡德纳斯之土地分配与乡村学校；预期寿命第38百分位（V-Dem），低于中位（G9.3）。', 'D12', 'mexS')}, VD)
P('P01002-13', '0 0 0 0 0', 'Tests ordinary: the elected transfer of 1944 held; the civil war of 1948 came at the end (G4.1).',
  '五项皆一般：1944年选举交接维持；1948年内战在末年（G4.1）。', {
  'cult': UNIC('The University of Costa Rica (1940) is a new national university: the common provision of its age.', '哥斯达黎加大学（1940年）为新设之国立大学：当世通行之设施。'),
  'soc': ('B', 'Social security (1941) and the labour code (1943); life expectancy 60th pct (V-Dem) (G9.3).', '社会保障（1941年）与劳工法（1943年）；预期寿命第60百分位（V-Dem）（G9.3）。', 'D12', 'crS')}, VD)
P('P01052-06', '0 0 0 0 0', 'Tests ordinary: elections in 1932, 1936 and 1940 inside the coups of 1931 and 1941 that bound the phase.',
  '五项皆一般：1932、1936、1940年选举，在界定本阶段之1931与1941年政变之间。', {
  'mil': PAT('The United States guaranteed its independence under the 1903 treaty until the Hull-Alfaro treaty took effect (1939) (§4.2 D: patron named).', '美国依1903年条约保障其独立，至赫尔—阿尔法罗条约生效（1939年）（§4.2 D：写明保护者）。'),
  'cult': UNIC('The University of Panama (1935) is a new national university: the common provision of its age.', '巴拿马大学（1935年）为新设之国立大学：当世通行之设施。')}, VD)
# ---- Central Europe
P('P00869-03', '+ 0 + 0 0', 'Order: no revolt; Law: the constitution of 1921 and the Swiss civil and customs law; the other tests ordinary.',
  '秩序：无叛乱；法令：1921年宪法与瑞士之民法与关税法；余项一般。', {
  'mil': MILC('No army and no protector that kept its land; no war inside the phase (S427 D5).', '无军队，亦无保其领土之庇护者；本阶段无战事（S427 D5）。')})
P('P01003-03', '+ + + + +', 'Order: the general strike of 1918 ended in days; Administration and Law strong; Succession: the Federal Council by rule; Integration: four languages held.',
  '秩序：1918年总罢工数日即止；行政与法令为强；更替：联邦委员会依规；整合：四种语言共处。', {
  'econ': ('A', 'Banking, chemicals and machinery through both wars; income per head 92nd pct (V-Dem): with the US and Britain.', '两次大战中之银行、化工与机械；人均收入第92百分位（V-Dem）：与美英并列。', 'D2', 'cmpE'),
  'mil': ('C', 'Armed neutrality and the Alpine redoubt (1940) deterred invasion; it fought no war (§4.2 C).', '武装中立与阿尔卑斯据守（1940年）慑止入侵；未曾作战（§4.2 C）。', 'D1', 'row'),
  'cult': ('B', "Dada at Zurich's Cabaret Voltaire (1916) and Jung's analytical psychology: one movement and one school (A test, 3).", '苏黎世伏尔泰酒馆之达达（1916年）与荣格之分析心理学：一个运动与一个学派（A的检验第3项）。', 'D3', 'move'),
  'tech': ('A', "Ciba, Sandoz and Roche, Müller's DDT (1939) and Reichstein's hormone work: with Germany and the US at the chemical frontier.", '汽巴、山德士与罗氏，米勒之DDT（1939年）与赖希施泰因之激素研究：与德美同居化工前沿。', 'D4', 'cmp'),
  'soc': ('B', 'Free compulsory schooling and wartime reserves (Plan Wahlen); life expectancy 90th pct, but no old-age insurance until 1948.', '免费义务教育与战时储备（瓦伦计划）；预期寿命第90百分位，然1948年前无养老保险。', 'D12', 'swS')}, VD)
P('P01035-03', '+ + 0 0 0', 'Order: no revolt until November 1918, at the end; Administration: the war raw-materials office and Reich-wide rationing.',
  '秩序：至1918年11月（末年）无叛乱；行政：战时原料局与全国配给。', {
  'mil': ('A', 'The strongest army of the war, fighting France, Russia and Britain at once until 1918: with Britain the leading powers.', '大战中最强之陆军，同时对法、俄、英作战至1918年：与英国同为领先强国。', 'D1', 'cmp'),
  'cult': ('C', "Wartime censorship; Expressionist painting and drama went on in prewar forms, and Einstein's work is Technology (G3.1).", '战时审查；表现主义绘画与戏剧沿战前之式，爱因斯坦之研究属科技（G3.1）。', 'D3', 'row'),
  'tech': ('A', "Haber's gas warfare (1915), the U-boats and Einstein's general relativity (1915): with Britain at the frontier.", '哈伯之毒气战（1915年）、潜艇与爱因斯坦之广义相对论（1915年）：与英国同居前沿。', 'D4', 'cmp')}, VD)
P('P01073-04', '+ 0 - 0 +', 'Order: no internal war; Law weak: the Night of the Long Knives and the Gestapo above the courts; Integration: the Länder absorbed (1934).',
  '秩序：无内战；法令为弱：长刀之夜与凌驾法院之盖世太保；整合：各邦并入（1934年）。', {
  'econ': R10('B', "Rearmament, the autobahns and Schacht's Mefo bills; income per head 85th pct (V-Dem), below the top tenth.", '重整军备、高速公路与沙赫特之梅福票据；人均收入第85百分位（V-Dem），未及前十分之一。', 'e10E'),
  'mil': ('A', 'Conscription (1935) and rearmament gave the largest, best-equipped army in Europe and the Luftwaffe by 1939: with the leading powers.', '征兵（1935年）与重整军备，至1939年有欧洲最大、装备最精之陆军与空军：与领先强国并列。', 'D1', 'cmp'),
  'cult': ('C', 'Book burnings and the flight of Jewish and dissident artists are policy, not a Culture grade; output stayed in the common forms.', '焚书及犹太与异见艺术家之出走属政策，不定文化等级；作品仍循通行之式。', 'D13', 'twoD'),
  'tech': ('A', 'Hahn and Strassmann\'s fission (1938), the He 178 jet (1939) and the rocket work: with the US and Britain at the frontier.', '哈恩与施特拉斯曼之核裂变（1938年）、He 178喷气机（1939年）与火箭研究：与美英同居前沿。', 'D4', 'cmp')}, VD)
P('P01073-05', '+ 0 - 0 0', 'Order held to the last months; Law weak: the camps, the Gestapo and decree law; the collapse of 1945 is the end (G4.1).',
  '秩序维持至最后数月；法令为弱：集中营、盖世太保与法令统治；1945年崩溃为其终（G4.1）。', {
  'econ': ('B', 'A war economy at the 90th pct of income per head (V-Dem) to 1944; collapse came in 1945, at the end (G4.1).', '至1944年战时经济人均收入第90百分位（V-Dem）；崩溃在1945年，属末年（G4.1）。', 'D10', 'brkN'),
  'mil': ('A', 'Overran Poland, France, the Balkans and much of the Soviet Union (1939-1942): with the US and the USSR the strongest powers.', '攻占波兰、法国、巴尔干与苏联大片土地（1939—1942年）：与美苏同为最强。', 'D1', 'cmp'),
  'cult': ('C', 'Censorship, propaganda and plunder are policy, not a Culture grade; output stayed in the common forms (G10).', '审查、宣传与掠夺属政策，不定文化等级；作品仍循通行之式（G10）。', 'D3', 'twoD'),
  'tech': ('A', "The Me 262 jet (1944), the V-2 ballistic missile and Zuse's Z3 computer (1941): with the US and Britain at the frontier.", 'Me 262喷气机（1944年）、V-2弹道导弹与楚泽之Z3计算机（1941年）：与美英同居前沿。', 'D4', 'cmp'),
  'soc': ('D', 'Some 7 million German dead, the death camps in annexed Poland and 7.6 million forced labourers (1944): about a tenth (G9.1, G9.2).', '德国约七百万人死亡，被吞并之波兰有死亡营，强迫劳工七百六十万（1944年）：约十分之一。', 'D7', 'gerS')}, VD + ('german_ww2_losses',))
P('P01073-06', '- 0 0 0 0', 'Order weak: the Spartacist rising, the Kapp and Munich putsches (1919-1923) and the street fighting of 1930-1933; the other tests ordinary.',
  '秩序为弱：斯巴达克斯起义、卡普与慕尼黑政变（1919—1923年）、1930—1933年街斗。', {
  'econ': BRKN('B', 'The hyperinflation of 1923 is named; on most of its years the second industrial economy of Europe, income 75th pct (V-Dem).', '写明1923年恶性通胀；多数年份为欧洲第二工业经济，人均收入第75百分位（V-Dem）。'),
  'mil': ('D', 'The Allies occupied the Rhineland for most of the phase, and France and Belgium seized the Ruhr (1923-1925) (§4.2 D: powers named).', '协约国于本阶段多数年份占领莱茵兰，法比夺占鲁尔（1923—1925年）（§4.2 D：写明之）。', 'D1', 'occ2'),
  'cult': ('A', 'The Bauhaus, Brecht, Expressionist film and Thomas Mann, taken up across Europe and America: with Paris the leading centre.', '包豪斯、布莱希特、表现主义电影与托马斯·曼，为欧美所取法：与巴黎同为首要中心。', 'D3', 'cmp'),
  'tech': ('A', 'Quantum mechanics at Göttingen (Heisenberg, Born), IG Farben\'s synthetic fuels and Siemens: with the US and Britain at the frontier.', '哥廷根之量子力学（海森堡、玻恩）、法本之合成燃料与西门子：与美英同居前沿。', 'D4', 'cmp'),
  'soc': SCH('Unemployment insurance (1927) and compulsory schooling; life expectancy 80th pct (V-Dem) (G9.3).', '失业保险（1927年）与义务教育；预期寿命第80百分位（V-Dem）（G9.3）。')}, VD)
P('P01074-04', '+ + + + 0', 'Order: no revolt; Administration: the censuses of 1921 and 1930; Law: courts and codes; Succession: Masaryk to Beneš by election (1935).',
  '秩序：无叛乱；行政：1921、1930年普查；法令：法院与法典；更替：马萨里克依选举传贝奈斯。', {
  'econ': FISC("Rašín's currency separation (1919) kept a stable crown beside its neighbours' inflations; Škoda and Baťa; income 72nd pct.", '拉辛之货币分立（1919年）使克朗稳定，邻国则通胀；斯柯达与巴塔；人均收入第72百分位。'),
  'mil': ('C', 'A well-armed army and border forts that never fought: it yielded the Sudetenland at Munich (1938), at the end (§4.2 C).', '军备精良、边境筑垒而未曾作战：至末年于慕尼黑让出苏台德（1938年）（§4.2 C）。', 'D1', 'csM'),
  'tech': ('B', "Škoda's heavy engineering and Baťa's assembly-line shoe works at Zlín: early mastery of frontier techniques (§4.4 B).", '斯柯达之重型工程与巴塔于兹林之流水线制鞋：率先掌握前沿技术（§4.4 B）。', 'D4', 'fact')}, VD)
P('P01075-01', '0 0 0 - 0', 'Succession weak: President Narutowicz murdered (1922) and fourteen cabinets in seven years; the May coup of 1926 ends the phase.',
  '更替为弱：纳鲁托维奇总统遇刺（1922年），七年十四届内阁；1926年五月政变终结本阶段。', {
  'econ': BRK('The war of 1919-1920 laid waste the east and the hyperinflation of 1923 ended the mark: breakdowns in a short phase (§4.1 D).', '1919—1920年战争破坏东部，1923年恶性通胀终结马克：短阶段内之崩坏（§4.1 D）。'),
  'mil': PEER('Beat the Red Army at Warsaw and on the Niemen (1920): first in eastern Europe, not beside the leading powers.', '于华沙与涅曼河败红军（1920年）：东欧之首，未及领先强国。'),
  'cult': ('B', "Reymont's Nobel prize (1924), Żeromski and the revived universities of Warsaw and Kraków: work above the common forms (§4.3 B).", '莱蒙特获诺贝尔奖（1924年）、热罗姆斯基与复兴之华沙、克拉科夫大学：高于通行之作（§4.3 B）。', 'D3', 'fact')}, VD)
P('P01082-01', '- 0 0 0 0', 'Order weak: the Palace of Justice fire (1927) and the armed party militias; the other tests ordinary.',
  '秩序为弱：司法宫之火（1927年）与武装之党派民兵；余项一般。', {
  'econ': BRKN('C', 'The hyperinflation of 1922 and the Creditanstalt crash (1931) are named; income per head 69th pct (V-Dem).', '写明1922年恶性通胀与信贷银行倒闭（1931年）；人均收入第69百分位（V-Dem）。'),
  'mil': MILC('Saint-Germain limited the army to 30,000; no war and no occupation inside the phase (S427 D5).', '圣日耳曼条约限其军三万；本阶段无战事亦无占领（S427 D5）。'),
  'cult': ('A', "The Vienna Circle, Freud's psychoanalysis and Schoenberg's twelve-tone method, taken up across Europe and America: with Paris and Berlin.", '维也纳学派、弗洛伊德之精神分析与勋伯格之十二音技法，为欧美取法：与巴黎、柏林并列。', 'D3', 'cmp'),
  'tech': ('B', "Wagner-Jauregg's malaria therapy (Nobel 1927) and Vienna's medical school: science of more than local importance (§4.4 B).", '瓦格纳—尧雷格之疟疾疗法（1927年诺贝尔奖）与维也纳医学院：超出本地意义之科学（§4.4 B）。', 'D4', 'once2')}, VD)
P('P01082-03', '- 0 - 0 0', 'Order weak: the civil war of February 1934 and the Nazi putsch (July 1934); Law weak: parliament closed and detention camps.',
  '秩序为弱：1934年2月内战与纳粹政变（1934年7月）；法令为弱：议会关闭与拘留营。', {
  'mil': PAT("Kept by Mussolini's guarantee (troops to the Brenner, 1934) until Germany annexed it unresisted (1938) (§4.2 D: patron named).", '赖墨索里尼之保证（1934年陈兵布伦纳）至德国不战而吞并（1938年）（§4.2 D：写明保护者）。')}, VD)
# ---- East Africa
P('P00602-22', '0 - 0 0 -', 'Administration and Integration weak: capacity 18th pct and the rases\' provinces outside control; the coup of 1916 opens the phase.',
  '行政与整合为弱：能力第18百分位，诸拉斯之省不受控制；1916年政变为本阶段之始。', {
  'econ': VDE("Income per head in the world's bottom fifth (2nd pct, V-Dem); coffee and hides by the Djibouti railway (G6).", '人均收入居世界末五分之一（第2百分位，V-Dem）；咖啡与皮革经吉布提铁路输出（G6）。'),
  'cult': ('B', "The Ethiopian church's Ge'ez letters and painting and Hiruy's Amharic histories: distinctive forms within its own lands (§4.3 B).", '埃塞俄比亚教会之吉兹文献与绘画、希鲁伊之阿姆哈拉语史书：本土独特之形式（§4.3 B）。', 'D3', 'fact'),
  'tech': ADOPT('Motor cars, the telephone and the first aircraft were bought abroad and used as elsewhere (G3.1).', '汽车、电话与首批飞机购自外国，使用如他处（G3.1）。'),
  'soc': ('D', 'The Anti-Slavery Society counted about 2 million slaves among 8-16 million (early 1930s); the decree of 1924 was little applied (G9.1).', '1930年代初奴隶约二百万，人口八百万至一千六百万（反奴隶制协会）；1924年法令少施行。', 'D7', 'ethS')}, VD + ('ethiopia_slavery_1930s',))
P('P02353-02', '0 0 0 0 0', "Tests ordinary: the Sayyid ruled the dervish forts through the Khususi council; no schism until the bombing of 1920.",
  '五项皆一般：赛义德经胡苏西议会治理诸德尔维希堡垒；至1920年轰炸前无分裂。', {
  'mil': PEER('Beat the Somaliland Camel Corps at Dul Madoba (1913) and held the interior to 1920: first among its neighbours.', '于杜勒马多巴败索马里兰骆驼队（1913年），据内地至1920年：邻邦之首。'),
  'cult': ('B', "The Sayyid's gabay poetry, a classic of Somali letters: one poet's work, not taken up across a macro-region (A test, 3).", '赛义德之加贝体诗歌为索马里文学经典：一位诗人之作，未为一大区域取法（A的检验第3项）。', 'D3', 'one'),
  'tech': ARMS("Taleh's stone forts, built by Yemeni masons, are Military (G3.1); herding and caravans were the ordinary toolkit.", '塔莱赫之石堡由也门石匠所建，属军事（G3.1）；畜牧与商队为通行技术。'),
  'soc': ('D', "The clan wars after the British withdrawal killed an estimated third of the protectorate's men (after Jardine); war ran to 1920.", '英军撤出后之氏族战争致保护地男子约三分之一死亡（据贾丁）；战事至1920年。', 'D9', 'somD')}, ('somaliland_clan_wars',))
# ---- East Asia
P('P01032-02', '0 + + 0 +', 'Administration: the prefectural bureaucracy and the censuses of 1920-1930; Law: the codes and courts; Integration: Korea and Taiwan held.',
  '行政：府县官僚与1920—1930年普查；法令：法典与法院；整合：朝鲜与台湾在治。', {
  'econ': ('C', 'Wartime boom and textile exports; income per head 58th pct (V-Dem); the return to gold (1930) failed.', '战时繁荣与纺织出口；人均收入第58百分位（V-Dem）；恢复金本位（1930年）失败。', 'D2', 'jpE'),
  'mil': ('A', 'The third navy of the world (Washington treaty, 1922) and the army that took Tsingtao (1914) and Manchuria (1931): with Britain and the US.', '世界第三之海军（华盛顿条约，1922年），陆军取青岛（1914年）与东北（1931年）：与英美并列。', 'D1', 'cmp'),
  'soc': SCH('Six years of compulsory schooling and rising town wages; life expectancy 58th pct (V-Dem); the rice riots of 1918.', '六年义务教育与城镇工资上升；预期寿命第58百分位（V-Dem）；1918年米骚动。')}, VD)
P('P01032-03', '- + 0 0 +', 'Order weak: the coups of 1932 and 1936; Administration: the planning ministries; Integration: Korea and Taiwan held.',
  '秩序为弱：1932、1936年政变；行政：计划诸省；整合：朝鲜与台湾在治。', {
  'econ': R10('B', "Takahashi's reflation (1931-1936) and heavy industry; income 59th pct (V-Dem); ruin came in 1944-1945, at the end (G4.1).", '高桥之再膨胀（1931—1936年）与重工业；人均收入第59百分位；毁坏在1944—1945末年。', 'fisc2'),
  'mil': ('A', 'Took eastern China (1937) and South-East Asia (1941-1942) with the third navy of the world: among the strongest powers to 1943.', '以世界第三之海军取中国东部（1937年）与东南亚（1941—1942年）：至1943年列最强之列。', 'D1', 'cmp'),
  'tech': ('A', 'The Zero fighter, the Long Lance torpedo, Yamato and carrier aviation: with the US and Britain at the naval frontier.', '零式战机、九三式氧气鱼雷、大和号与航母航空：与美英同居海军前沿。', 'D4', 'cmp'),
  'soc': R10('C', 'About 3.1 million Japanese war dead (3 % of 104 million stored) and Koreans mobilised for labour, mostly after 1938 (G9.1, G9.2).', '日本战死约三百一十万（占所存一亿零四百万之3%），朝鲜人被动员劳役多在1938年后。', 'jpS')}, VD + ('japan_war_losses',))
P('P01061-02', '0 0 0 0 0', "Tests ordinary: the Bogd Khan's five ministries under Russian protection; no revolt recorded until China took Urga (1919).",
  '五项皆一般：博格达汗之五部在俄国保护下；至中国取库伦（1919年）前未见叛乱。', {
  'econ': ('D', 'Trade with Russia, its main market, collapsed after 1917: a breakdown inside the phase (§4.1 D).', '与主要市场俄国之贸易于1917年后崩溃：本阶段内之崩坏（§4.1 D）。', 'D2', 'brk'),
  'mil': PAT('Its autonomy rested on Russia under the Kyakhta treaty (1915) until Chinese troops took Urga (1919) (§4.2 D: patron named).', '其自治赖俄国依恰克图条约（1915年），至中国军取库伦（1919年）（§4.2 D：写明保护者）。'),
  'tech': ('C', 'Herding, felt tents and Russian goods: the ordinary toolkit of herders; nothing used by its neighbours was lacking (G1).', '畜牧、毡帐与俄国货物：草原通行技术；邻邦所用者无所缺（G1）。', 'D4', 'adopt'),
  'soc': ('C', "Debts to Chinese firms and the monasteries' dues are named; no bondage share or toll of a tenth recorded (G9.1).", '写明对中国商号之债务与寺院课役；未见依附比例或十分之一之死亡（G9.1）。', 'D7', 'livd')})
P('P01061-03', '0 0 - 0 0', 'Law weak: the purges of 1922 (Bodoo shot); the other tests ordinary under a limited monarch (to 1924).',
  '法令为弱：1922年清洗（博多被枪决）；博格达汗为有限君主至其卒（1924年）。', {
  'econ': VDE("Income per head in the world's bottom fifth (6th pct, V-Dem) (G6).", '人均收入居世界末五分之一（第6百分位，V-Dem）（G6）。'),
  'mil': PAT("Ungern's White army held Urga (1921) and Soviet troops stayed to 1925 to keep the People's Government (§4.2 D: patron named).", '恩琴之白军据库伦（1921年），苏军驻至1925年以维人民政府（§4.2 D：写明保护者）。'),
  'tech': ('C', 'Herding, felt tents and Russian goods: the ordinary toolkit of herders; nothing used by its neighbours was lacking (G1).', '畜牧、毡帐与俄国货物：草原通行技术；邻邦所用者无所缺（G1）。', 'D4', 'adopt'),
  'soc': VDL("Life expectancy in the world's bottom fifth (8th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第8百分位，V-Dem）（G9）。')}, VD)
P('P01062-01', '- 0 0 - -', 'Order weak: the warlord wars; Succession weak: presidents made by warlords; Integration weak: rival governments at Guangzhou.',
  '秩序为弱：军阀混战；更替为弱：总统由军阀所立；整合为弱：广州之对立政府。', {
  'econ': VDE("Income per head in the world's bottom fifth (9th pct, V-Dem); Shanghai's boom of 1914-1922 is named (G6).", '人均收入居世界末五分之一（第9百分位，V-Dem）；写明1914—1922年上海之繁荣（G6）。'),
  'mil': OVR('Japan held Shandong (1914-1922) and clashed at Jinan (1928); the warlord wars are Governance (§4.2 D: invader named).', '日本据山东（1914—1922年），并有济南事件（1928年）；军阀混战属治理（§4.2 D）。')}, VD)
P('P01062-02', '- + 0 0 -', "Order weak: the civil wars with the Communists and the generals' war of 1930; Administration: the customs, salt revenue and fabi (1935).",
  '秩序为弱：与共产党之内战与中原大战（1930年）；行政：海关、盐税与法币（1935年）。', {
  'econ': R10('D', "Income per head in the world's bottom fifth (9th pct, V-Dem); tariff autonomy and the fabi (1935) are named (G6).", '人均收入居世界末五分之一（第9百分位，V-Dem）；写明关税自主与法币（1935年）（G6）。', 'cnE'),
  'mil': R10('D', 'Japan took Manchuria (1931), fought at Shanghai (1932) and took Rehe (1933) (§4.2 D: invader named).', '日本取东北（1931年）、战于上海（1932年）、取热河（1933年）（§4.2 D：写明侵略者）。', 'cnM')}, VD)
P('P01062-03', '0 0 0 0 -', 'Integration weak: the Communist base areas and the occupied coast outside Chongqing\'s control; the other tests ordinary.',
  '整合为弱：共产党根据地与沦陷沿海不在重庆控制之下；余项一般。', {
  'mil': OVR('Japan overran eastern China, from Beijing and Shanghai (1937) to Ichigo (1944) (§4.2 D: invader named).', '日本侵占中国东部，自北平、上海（1937年）至一号作战（1944年）（§4.2 D：写明侵略者）。'),
  'soc': ('C', '15-20 million war dead, 3-4 % of 470 million, and the Henan famine (0.7-2 million, one province): under a tenth (G9.2).', '战死一千五百万至二千万，占四亿七千万之3%至4%；河南饥荒七十万至二百万（一省）：不足十分之一。', 'D9', 'chinaC')}, VD + ('china_war_losses',))
# ---- Eastern Europe
P('P01068-01', '- 0 - 0 -', 'Order, Law and Integration weak: the civil war, the Red Terror and the borderlands lost; Succession ordinary.',
  '秩序、法令与整合为弱：内战、红色恐怖与边疆丧失；更替一般。', {
  'mil': ('B', 'Retook Ukraine and the Caucasus republics (1920-1921) and outlasted the Allied interventions, but lost the Polish war (1920).', '收复乌克兰与高加索诸共和国（1920—1921年），挺过协约国干涉，然败于波兰战争（1920年）。', 'D1', 'peer'),
  'cult': ('B', 'The revolutionary avant-garde of Malevich, Tatlin and Mayakovsky: forms taken up abroad only in the next phase (G4.2).', '马列维奇、塔特林与马雅可夫斯基之革命先锋派：至下一阶段方为外国取法（G4.2）。', 'D3', 'g42'),
  'soc': ('D', 'The civil war, the epidemics and the famine of 1921-1922 (about 5 million) killed well over a tenth; life expectancy 6th pct (V-Dem).', '内战、疫病与1921—1922年饥荒（约五百万）致死远逾十分之一；预期寿命第6百分位（V-Dem）。', 'D9', 'stored')}, VD + ('russian_famine_1921',))
P('P01087-01', '0 0 0 0 +', 'Integration: the Union of 1922 held Ukraine, the Caucasus and Central Asia; Lenin\'s succession settled by faction struggle without a break.',
  '整合：1922年联盟统辖乌克兰、高加索与中亚；列宁之继承以派系斗争解决而未裂。', {
  'mil': ('B', 'The Red Army, the largest in Europe, held the Soviet borders and broke the Basmachi: leading power of northern Eurasia, short of the best.', '红军为欧洲最大，守苏联边境，击溃巴斯马奇：北欧亚之首强，未及最强者。', 'D1', 'peer'),
  'cult': ('A', "Eisenstein's montage, Constructivism and the Comintern's Marxism-Leninism, taken up across Europe and Asia: with Paris and Berlin.", '爱森斯坦之蒙太奇、构成主义与共产国际之马列主义，为欧亚取法：与巴黎、柏林并列。', 'D3', 'cmp')}, VD)
P('P01087-02', '0 + - 0 0', 'Administration: the plan offices and the censuses of 1937 and 1939; Law weak: the Great Purge and the troikas.',
  '行政：计划机关与1937、1939年普查；法令为弱：大清洗与三人小组。', {
  'econ': R10('B', 'The five-year plans made it the third industrial producer (Magnitogorsk, the Dnieper dam); income per head 61st pct (V-Dem).', '五年计划使之为第三工业生产国（马格尼托哥尔斯克、第聂伯水坝）；人均收入第61百分位（V-Dem）。', 'planE'),
  'mil': ('A', 'The largest tank and air forces of the 1930s, Khalkhin Gol won (1939): with Germany and Japan among the strongest powers.', '1930年代最大之坦克与空军，哈勒欣河获胜（1939年）：与德日同列最强。', 'D1', 'cmp'),
  'cult': ('A', 'Marxism-Leninism spread by the Comintern, socialist realism, Shostakovich and Eisenstein: forms taken up across continents.', '共产国际传布之马列主义、社会主义现实主义、肖斯塔科维奇与爱森斯坦：为各洲所取法。', 'D3', 'cmp'),
  'tech': ('B', "Magnitogorsk, the Dnieper dam and Tupolev's record flights: early mastery of frontier techniques made elsewhere (§4.4 B).", '马格尼托哥尔斯克、第聂伯水坝与图波列夫之纪录飞行：率先掌握他处之前沿技术（§4.4 B）。', 'D13', 'rungE10'),
  'soc': ('D', 'Collective farmers denied passports and free movement (1932), the famine of 1930-1933 (5.7-8.7 million) and the Gulag (G9.1).', '庄员不得领护照与自由迁徙（1932年）；1930—1933年饥荒死五百七十万至八百七十万；古拉格。', 'D7', 'kolkD')}, VD + ('soviet_passport_1932', 'soviet_famine_1932'))
P('P01087-03', '0 + - 0 -', 'Administration: the State Defence Committee moved 1,500 factories east; Law weak: the deportations; Integration weak: the western lands lost (1941-1943).',
  '行政：国防委员会东迁一千五百家工厂；法令为弱：流放；整合为弱：西部丧失（1941—1943年）。', {
  'mil': ('S', 'Destroyed most of the German army from Stalingrad to Berlin (1942-1945) and took Manchuria: a lasting order across Europe and Asia.', '自斯大林格勒至柏林歼灭德军主力（1942—1945年）并取东北：于欧亚建立持久之秩序。', 'D1', 'stest'),
  'tech': ARMS('The T-34 and the Katyusha are Military (G3.1); the industry used the techniques of its age.', 'T-34与喀秋莎属军事（G3.1）；工业用当世之技术。'),
  'soc': ('D', 'About 27 million dead in 1941-1945, over a tenth of the people, and the deportation of whole peoples (G9.2).', '1941—1945年约二千七百万人死亡，逾人口十分之一，并有整个民族之流放（G9.2）。', 'D9', 'ussrW')}, VD + ('soviet_ww2_losses',))
P('P01076-02', '+ 0 + + 0', 'Order: the communist putsch of 1924 failed; Law: the cultural-autonomy law (1925) and courts; Succession: cabinets by the Riigikogu.',
  '秩序：1924年共产党政变失败；法令：文化自治法（1925年）与法院；更替：内阁由国会依规产生。', {
  'econ': UPE('Farm exports to Britain and Germany and the kroon (1928); income per head 78th pct (V-Dem).', '农产品输往英德与克朗（1928年）；人均收入第78百分位（V-Dem）。'),
  'mil': MILC('A small army and no war inside the phase (S427 D5).', '小规模军队，本阶段无战事（S427 D5）。'),
  'soc': SCH('Compulsory schooling (1920) and the land reform; life expectancy 86th pct (V-Dem) (G9.3).', '义务教育（1920年）与土地改革；预期寿命第86百分位（V-Dem）（G9.3）。')}, VD)
P('P01077-02', '+ 0 + + 0', 'Order: no revolt; Law: the Satversme (1922) and the courts; Succession: presidents and cabinets elected by the Saeima.',
  '秩序：无叛乱；法令：宪法（1922年）与法院；更替：总统与内阁由议会选出。', {
  'econ': UPE('Farm exports, the lats (1922) and the revived port of Riga; income per head 93rd pct (V-Dem), not beside the leaders.', '农产品出口、拉特（1922年）与复兴之里加港；人均收入第93百分位（V-Dem），未与领先者并列。'),
  'mil': MILC('A small army and no war inside the phase (S427 D5).', '小规模军队，本阶段无战事（S427 D5）。'),
  'soc': SCH('Compulsory schooling and the land reform; life expectancy 92nd pct (V-Dem) (G9.3).', '义务教育与土地改革；预期寿命第92百分位（V-Dem）（G9.3）。')}, VD)
# ---- North Africa
P('P02258-01', '+ + 0 0 0', "Order: the Rif tribes under one command; Administration: a ministry, taxes and courts under Abd el-Krim.",
  '秩序：里夫诸部归于一令；行政：阿卜杜·克里姆治下之部会、赋税与法庭。', {
  'mil': PEER('Destroyed a Spanish army at Annual (1921) and held the Rif until France and Spain combined (1925-1926).', '于阿瓦勒歼西班牙军（1921年），据里夫至法西联兵（1925—1926年）。'),
  'soc': CAT('Spanish gas attacks and famine are named, but no share of the people lost is recorded (G9.2 reading 6).', '写明西班牙之毒气攻击与饥荒，然未见人口损失比例（G9.2读法六）。')})
# ---- North America
P('P00895-03', '+ + + + 0', 'Order, Administration (the income tax and the Federal Reserve, 1913), Law and Succession strong; Integration ordinary.',
  '秩序、行政（所得税与联邦储备，1913年）、法令与更替为强；整合一般。', {
  'econ': ('A', 'The largest economy and creditor of the world after 1918; income per head 100th pct (V-Dem); the crash came at the end.', '世界最大经济体，1918年后为世界债权国；人均收入第100百分位（V-Dem）；崩盘在末年。', 'D2', 'cmpE'),
  'mil': ('A', 'Beat Spain (1898), sent two million men to France (1918) and kept a navy equal to Britain\'s (1922): among the leading powers.', '败西班牙（1898年），遣二百万人赴法（1918年），海军与英国对等（1922年）：列领先强国。', 'D1', 'cmp'),
  'cult': ('A', 'Hollywood films and jazz, taken up across the world by the 1920s: with Paris the leading centre (A test).', '好莱坞电影与爵士乐，至1920年代为全世界所取：与巴黎同为首要中心（A的检验）。', 'D3', 'cmp'),
  'tech': ('S', "Ford's moving assembly line (1913), the Wrights' aeroplane (1903) and mass electrification spread across continents and lasted.", '福特之移动装配线（1913年）、莱特兄弟之飞机（1903年）与大规模电气化遍及各洲且持久。', 'D4', 'stest'),
  'soc': ('B', 'High schools for most (by 1930) and high wages; life expectancy 87th pct (V-Dem), below the top tenth (S427 D4).', '至1930年多数人入中学，工资高；预期寿命第87百分位（V-Dem），未及前十分之一。', 'D12', 'topS')}, VD)
P('P00895-14', '+ + + + 0', 'Order, Administration (the New Deal agencies), Law and Succession (Roosevelt to Truman, 1945) strong; Integration ordinary.',
  '秩序、行政（新政诸机构）、法令与更替（罗斯福传杜鲁门，1945年）为强；整合一般。', {
  'econ': ('S', 'Lend-Lease, the arsenal of the Allies and Bretton Woods (1944) set the terms of money and trade across the world.', '租借法案、盟国兵工厂与布雷顿森林（1944年）为多个文明定货币与贸易之规。', 'D13', 'stest'),
  'mil': ('S', 'Won a two-ocean war against Japan and Germany (1941-1945) with bases on every continent and the atomic bomb.', '于两洋战胜日德（1941—1945年），基地遍布各洲并有原子弹。', 'D13', 'stest'),
  'cult': ('A', "Hollywood's golden age, swing and the refugee scholars of New York: with Paris the leading centre (A test).", '好莱坞黄金时代、摇摆乐与纽约之流亡学者：与巴黎同为首要中心（A的检验）。', 'D13', 'cmp'),
  'tech': ('S', 'The Manhattan Project, radar in mass production and ENIAC transformed warfare and computing across continents.', '曼哈顿计划、雷达量产与ENIAC改变各洲之战争与计算。', 'D13', 'stest'),
  'soc': R10('B', 'Social Security (1935) and the GI Bill (1944); life expectancy 85th pct (V-Dem), below the top tenth.', '社会保障法（1935年）与退伍军人法（1944年）；预期寿命第85百分位，未及前十分之一。', 'usS')}, VD)
P('P01029-02', '+ + + + 0', 'Order, Administration, Law and Succession strong: the census, the courts and elected transfers (1935, 1948); Integration ordinary (the conscription crisis of 1944).',
  '秩序、行政、法令、更替为强：普查、法院与选举交接（1935、1948年）；整合一般（征兵危机）。', {
  'econ': ('B', 'Depression to 1939, then war industry; income per head 90th pct (V-Dem), with wheat and nickel exports.', '1939年前萧条，其后战时工业；人均收入第90百分位（V-Dem），出口小麦与镍。', 'D2', 'upE')}, VD)
# ---- North Asia
P('P01808-01', '0 0 0 0 0', 'Limited evidence; tests ordinary: the khurals and the constitution of 1921 are forms (G8); no revolt recorded.',
  '证据有限；五项皆一般：大呼拉尔与1921年宪法为形式（G8）；未见叛乱。', {
  'mil': PAT('Its independence rested on Soviet Russia, whose partisans drove out the Whites and the Mongols (1921) (§4.2 D: patron named).', '其独立赖苏俄，苏俄游击队逐白军与蒙古军（1921年）（§4.2 D：写明保护者）。'),
  'tech': ('C', 'Limited evidence; herding, felt tents and Russian tools: the ordinary toolkit; nothing its neighbours used was lacking (G1).', '证据有限；畜牧、毡帐与俄国工具：通行技术；邻邦所用者无所缺（G1）。', 'D4', 'adopt')})
P('P01808-02', '0 0 0 0 0', "Tests ordinary: Donduk Kuular's one-party government until the Comintern's purge of 1929, at the end.",
  '五项皆一般：东杜克·库拉尔之一党政府，至末年1929年共产国际之清洗。', {
  'mil': PAT('Soviet advisers and the Comintern made and unmade its government (1929) (§4.2 D: patron named).', '苏联顾问与共产国际立废其政府（1929年）（§4.2 D：写明保护者）。'),
  'tech': ('C', 'Limited evidence; herding, felt tents and Russian tools: the ordinary toolkit; nothing its neighbours used was lacking (G1).', '证据有限；畜牧、毡帐与俄国工具：通行技术；邻邦所用者无所缺（G1）。', 'D4', 'adopt')})
# ---- Northern Europe
P('P00409-23', '+ + + + 0', 'Order, Administration, Law and Succession strong: no revolt, the censuses, the courts and cabinets by rule (1901-1940).',
  '秩序、行政、法令与更替为强：无叛乱、普查、法院与依规组阁（1901—1940年）。', {
  'mil': ENDM('Neutral, and occupied by Germany in a morning (1940) only in the phase\'s last years (G4.1).', '中立，至末年为德国一朝占领（1940年）（G4.1）。'),
  'cult': ('B', "Carl Nielsen's symphonies and the design of Klint and Henningsen: forms above the common, taken up in the north (§4.3 B).", '尼尔森之交响曲与克林特、亨宁森之设计：高于通行之作，为北欧取法（§4.3 B）。', 'D3', 'fact'),
  'tech': ('B', "Bohr's atom (1913) and Copenhagen institute and Burmeister & Wain's diesel ships (1912): work of more than local importance.", '玻尔之原子模型（1913年）与哥本哈根研究所、B&W之柴油船（1912年）：超出本地意义之成就。', 'D4', 'sciB')}, VD)
P('P00947-02', '+ + + + 0', 'Order, Administration, Law and Succession strong: no revolt, the censuses, the courts and cabinets by rule; Integration ordinary.',
  '秩序、行政、法令与更替为强：无叛乱、普查、法院与依规组阁；整合一般。', {
  'econ': UPM('The fourth merchant fleet of the world and hydropower; income per head 74th pct (V-Dem), below about the upper fifth.', '世界第四之商船队与水电；人均收入第74百分位（V-Dem），未及约上五分之一。'),
  'mil': ENDM('Neutral, and overrun by Germany in two months (1940) only at the phase\'s end (G4.1).', '中立，至阶段末方为德国两月攻占（1940年）（G4.1）。'),
  'cult': ('B', "Hamsun's and Undset's novels (Nobel 1920, 1928) and Vigeland's sculpture: work above the common forms (§4.3 B).", '汉姆生与温塞特之小说（1920、1928年诺贝尔奖）与维格兰之雕塑：高于通行之作（§4.3 B）。', 'D3', 'fact'),
  'tech': ('B', 'Birkeland and Eyde\'s nitrogen fixation (1905) and the electrochemical industry: work of more than local importance (§4.4 B).', '伯克兰与艾德之固氮法（1905年）与电化工业：超出本地意义之成就（§4.4 B）。', 'D4', 'fact'),
  'soc': SCH('Seven years of compulsory schooling and the pensions of 1936; life expectancy 98th pct (V-Dem) (G9.3).', '七年义务教育与1936年养老金；预期寿命第98百分位（V-Dem）（G9.3）。')}, VD)
P('P01069-04', '0 0 + + 0', 'Law: the codes and courts; Succession: presidents elected by rule (1919-1937); the Lapua movement and Mäntsälä (1932) put down.',
  '法令：法典与法院；更替：总统依规选出（1919—1937年）；拉普阿运动与门采莱（1932年）被平。', {
  'soc': SCH('Compulsory schooling (1921) and the land reform for crofters; life expectancy 69th pct (V-Dem) (G9.3).', '义务教育（1921年）与佃农土地改革；预期寿命第69百分位（V-Dem）（G9.3）。')}, VD)
P('P01069-05', '+ + 0 + 0', 'Order: no revolt in wartime; Administration: the evacuation of Karelia and rationing; Succession: Ryti and Mannerheim by rule (1940, 1944).',
  '秩序：战时无叛乱；行政：卡累利阿之撤离与配给；更替：吕蒂与曼纳海姆依规（1940、1944年）。', {
  'mil': PEER('Held off the Soviet Union in the Winter War (1939-1940) and the Continuation War, losing Karelia: not beside the leading powers.', '于冬季战争（1939—1940年）与继续战争中抵御苏联，失卡累利阿：未及领先强国。'),
  'soc': ('C', 'About 95,000 dead in the two wars and 400,000 Karelians resettled: about 2.5 %, under a tenth (G9.2).', '两次战争约九万五千人死亡，卡累利阿人四十万迁居：约2.5%，不足十分之一（G9.2）。', 'D9', 'finC')}, VD)
# ---- Southern Africa
P('P01058-01', '+ + 0 + 0', 'Order: no revolt; Administration: fiscal capacity 85th pct and the census of 1936; Succession: governments by election and the Fusion (1934).',
  '秩序：无叛乱；行政：财政能力第85百分位与1936年普查；更替：选举组阁与合并（1934年）。', {
  'econ': UPM('Gold mining recovered after leaving gold (1932); income per head 59th pct (V-Dem): one resource in the middle.', '脱离金本位（1932年）后金矿业复苏；人均收入第59百分位（V-Dem）：中游之单一资源。'),
  'tech': ('B', "Deep-level gold mining on the Rand and ISCOR's steel works (1934): early mastery of frontier techniques (§4.4 B).", '兰德之深层金矿开采与南非钢铁公司之钢厂（1934年）：率先掌握前沿技术（§4.4 B）。', 'D4', 'fact'),
  'soc': ('D', 'The African majority confined by the Land Acts to about a tenth of the land and to migrant labour (G9).', '依土地法，非洲人多数被限于约十分之一之土地并从事流动劳工（G9）。', 'D9', 'saC')}, VD)
P('P01058-02', '+ + 0 + 0', 'Order: no revolt; Administration: fiscal capacity 84th pct and war mobilisation; Succession: Smuts by parliamentary rule (1939).',
  '秩序：无叛乱；行政：财政能力第84百分位与战时动员；更替：史末资依议会规则（1939年）。', {
  'econ': UPM('Gold, then war industry; income per head 67th pct (V-Dem), below about the upper fifth.', '黄金，其后战时工业；人均收入第67百分位（V-Dem），未及约上五分之一。'),
  'mil': ('B', 'Beat the Italians in East Africa (1941) and fought at El Alamein and in Italy: beside, not level with, the leading powers.', '于东非败意军（1941年），战于阿拉曼与意大利：随领先强国作战而未及之。', 'D1', 'peer'),
  'tech': ('B', "Deep-level gold mining and ISCOR's steel, turned to munitions in the war: early mastery of frontier techniques (§4.4 B).", '深层金矿开采与南非钢铁公司之钢，战时转产军需：率先掌握前沿技术（§4.4 B）。', 'D4', 'fact'),
  'soc': ('D', 'The African majority confined by the Land Acts and pass laws to the reserves and migrant labour (G9).', '依土地法与通行证法，非洲人多数被限于保留地与流动劳工（G9）。', 'D9', 'saC')}, VD)

# ---- South America
P('P00940-11', '- 0 0 - 0', 'Order weak: the civil wars of 1904, 1911-1912 and 1922-1923; Succession weak: presidents overthrown by revolt.',
  '秩序为弱：1904、1911—1912、1922—1923年内战；更替为弱：总统为叛乱所推翻。', {
  'mil': PEER('Won the Chaco War against Bolivia (1932-1935): first among its neighbours, not beside the leading powers.', '于查科战争败玻利维亚（1932—1935年）：邻邦之首，未及领先强国。')}, VD)
P('P00940-12', '- 0 0 - 0', 'Order weak: the coups of 1936 and 1937; Succession weak: Franco overthrown within eighteen months.',
  '秩序为弱：1936、1937年政变；更替为弱：佛朗哥十八个月内被推翻。', {
  'soc': REF('The Febrerista land decrees are a reform; life expectancy 42nd pct (V-Dem); no livelihood fact of most of the phase (G9.3).', '二月党之土地法令属改革；预期寿命第42百分位（V-Dem）；未见贯穿多数年份之生计事实（G9.3）。')}, VD)
P('P00940-13', '- 0 - 0 0', 'Order weak: the civil war of 1947; Law weak: rule by decree with parties banned and opponents exiled.',
  '秩序为弱：1947年内战；法令为弱：以法令统治，禁党并放逐反对者。', {}, VD)
P('P00959-14', '- 0 0 - 0', 'Order weak: the naval mutiny (1931) and the Socialist Republic\'s coup (1932); Succession weak: eight governments in eighteen months.',
  '秩序为弱：海军兵变（1931年）与社会主义共和国之政变（1932年）；更替为弱：十八个月八届政府。', {}, VD)
P('P00971-13', '+ + + + +', 'Order after the war of 1904; Administration and Law strong: the state firms and the secular codes; Succession: the colegiado and elected transfers.',
  '1904年战后秩序为强；行政与法令为强：国营企业与世俗法典；更替：合议制与选举交接。', {
  'econ': FISC("Batlle's state bank, insurance and power monopolies (1911-1912) beside meat exports; income per head 71st pct (V-Dem).", '巴特列之国家银行、保险与电力专营（1911—1912年），兼肉类出口；人均收入第71百分位。'),
  'cult': ('B', "Quiroga's stories, Agustini's verse and Figari's painting, read across the Spanish-speaking world: not a leading centre (§4.3 B).", '基罗加之小说、阿古斯蒂尼之诗与菲加里之画，为西语世界所读：非首要中心（§4.3 B）。', 'D3', 'fact'),
  'tech': ADOPT('Electric power and telephones by state firms used techniques made elsewhere, as others used them (G3.1).', '国营企业之电力与电话用他处之技术，使用如常（G3.1）。'),
  'soc': ('B', 'The eight-hour day (1915), pensions (1919) and free secondary schooling; V-Dem\'s life series is flat here (32.7 years).', '八小时工作制（1915年）、养老金（1919年）与免费中学；V-Dem寿命序列此处平直（32.7岁）', 'D12', 'ulife')}, VD)
P('P00975-11', '0 + 0 0 0', "Administration: the central bank and comptroller (1927) on Kemmerer's advice; the coup of 1925 opens the phase; one strong test.",
  '行政：依凯默勒之议设中央银行与审计署（1927年）；1925年政变为本阶段之始；仅一项为强。', {}, VD)
P('P00989-16', '0 0 0 + 0', 'Succession: the caretaker junta handed power to the elected Salamanca (1931); one strong test (G8.3).',
  '更替：看守执政委员会将权力移交民选之萨拉曼卡（1931年）；仅一项为强（G8.3）。', {
  'soc': VDL("Life expectancy in the world's bottom fifth (8th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第8百分位，V-Dem）（G9）。')}, VD)
P('P00989-18', '- 0 0 - 0', "Order weak: the coups of 1936 and 1937; Succession weak: Busch's dictatorship and death (1939).",
  '秩序为弱：1936、1937年政变；更替为弱：布施之独裁与身亡（1939年）。', {
  'soc': VDL("Life expectancy in the world's bottom fifth (6th pct, V-Dem); the social constitution of 1938 is a reform (G9).", '预期寿命居世界末五分之一（第6百分位，V-Dem）；1938年社会宪法属改革（G9）。')}, VD)
P('P00989-20', '- 0 - - 0', 'Order weak: the coup of 1943 and the risings; Law weak: the killings of 1944; Succession weak: Villarroel lynched (1946).',
  '秩序为弱：1943年政变与起事；法令为弱：1944年杀戮；更替为弱：比利亚罗埃尔遭私刑（1946年）', {
  'soc': VDL("Life expectancy in the world's bottom fifth (10th pct, V-Dem); abolishing pongueaje (1945) is a reform (G9).", '预期寿命居世界末五分之一（第10百分位，V-Dem）；废除庞格阿热（1945年）属改革（G9）。')}, VD)
P('P00992-14', '+ 0 0 0 0', "Order: eleven years without revolt, territory 98 % (V-Dem); Leguía's re-elections by amended rule; one strong test.",
  '秩序：十一年无叛乱，实控领土98%（V-Dem）；莱吉亚以修宪连任；仅一项为强。', {
  'econ': UPM('Foreign loans, public works and copper and oil exports; income per head 42nd pct (V-Dem).', '外债、公共工程与铜、石油出口；人均收入第42百分位（V-Dem）。'),
  'cult': ('B', "Vallejo's Trilce (1922) and Mariátegui's Seven Essays (1928), read across the Spanish-speaking world: not a leading centre (§4.3 B).", '巴列霍之《特里尔塞》（1922年）与马里亚特吉之《七论》（1928年）：为西语世界所读。', 'D3', 'fact'),
  'soc': VDL("Life expectancy in the world's bottom fifth (17th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第17百分位，V-Dem）（G9）。')}, VD)
P('P00992-16', '+ 0 0 + 0', 'Order: no revolt to 1948, territory 98 % (V-Dem); Succession: the free election of 1945; the coup of 1948 is the end.',
  '秩序：至1948年无叛乱，实控领土98%；更替：1945年自由选举；1948年政变为其终。', {
  'soc': VDL("Life expectancy in the world's bottom fifth (10th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第10百分位，V-Dem）（G9）。')}, VD)
P('P01022-09', '0 0 0 + 0', 'Succession: elected transfers (1916, 1922, 1928); the Tragic Week (1919) and Patagonia (1921) put down; one strong test.',
  '更替：选举交接（1916、1922、1928年）；悲剧周与巴塔哥尼亚之乱被平；仅一项为强。', {
  'cult': ('B', "Gardel's tango, taken up from Paris to New York, and the Buenos Aires avant-garde of Borges: one city's forms (A test, 3).", '加德尔之探戈为巴黎至纽约所取，及博尔赫斯之布宜诺斯艾利斯先锋派：一城之形式（A的检验第3项）。', 'D3', 'one'),
  'tech': ('C', 'YPF, the state oil company (1922), is Economy (G3.1); railways, meat packing and refining used received techniques.', '国家石油公司YPF（1922年）属经济（G3.1）；铁路、肉类加工与炼油用传入之技术。', 'D4', 'g31'),
  'soc': SCH('Free compulsory schooling (Law 1420) through the phase; life expectancy 74th pct (V-Dem) (G9.3).', '免费义务教育（1420号法）贯穿本阶段；预期寿命第74百分位（V-Dem）（G9.3）。')}, VD)
P('P01022-10', '0 0 0 0 0', 'Tests ordinary: provisional military rule after the coup of 1930, which opens the phase; the election of 1931 held.',
  '五项皆一般：1930年政变（本阶段之始）后之临时军政；1931年选举举行。', {
  'econ': UPE('Grain and beef exports hit by the world Depression without a breakdown; income per head 81st pct (V-Dem).', '谷物与牛肉出口受世界萧条打击而未崩坏；人均收入第81百分位（V-Dem）。'),
  'soc': SCH('Free compulsory schooling (Law 1420); life expectancy 69th pct (V-Dem) (G9.3).', '免费义务教育（1420号法）；预期寿命第69百分位（V-Dem）（G9.3）。')}, VD)
P('P01045-02', '0 0 0 + -', 'Succession: elected transfers through the Conservative years; Integration weak: territory under control 78 % (V-Dem).',
  '更替：保守党时期之选举交接；整合为弱：实控领土78%（V-Dem）。', {
  'econ': UPM('The coffee boom and the Panama indemnity; income per head 35th pct (V-Dem): one export in the middle.', '咖啡繁荣与巴拿马赔款；人均收入第35百分位（V-Dem）：中游之单一出口。'),
  'mil': MILC('A small army and no war inside the phase; Panama was lost before it (S427 D5).', '小规模军队，本阶段无战事；巴拿马失于此前（S427 D5）。')}, VD)
P('P01045-14', '0 0 0 + -', 'Succession: the peaceful alternation of 1930 and elected transfers; Integration weak: territory under control 78 % (V-Dem).',
  '更替：1930年和平轮替与选举交接；整合为弱：实控领土78%（V-Dem）。', {
  'econ': UPM('Coffee and early industry; income per head 48th pct (V-Dem), below about the upper fifth.', '咖啡与初期工业；人均收入第48百分位（V-Dem），未及约上五分之一。'),
  'cult': UNIC("López Pumarejo's school reforms and the Piedra y Cielo poets: policy and letters in the common forms of its age.", '洛佩斯·普马雷霍之教育改革与“石与天”诗人：当世通行之政策与文学。')}, VD)
P('P01046-07', '- 0 0 0 0', 'Order weak: the Constitutionalist war of São Paulo (1932); the revolution of 1930 opens the phase; the other tests ordinary.',
  '秩序为弱：圣保罗护宪战争（1932年）；1930年革命为本阶段之始；余项一般。', {
  'econ': VDE("Income per head in the world's bottom fifth (13th pct, V-Dem); the coffee collapse (G6).", '人均收入居世界末五分之一（第13百分位，V-Dem）；咖啡崩溃（G6）。'),
  'mil': CIV('The São Paulo war of 1932 is civil war, read under Governance (G3.1); no outside war inside the phase.', '1932年圣保罗之战属内战，于治理中判读（G3.1）；本阶段无对外战争。'),
  'soc': VDL("Life expectancy in the world's bottom fifth (11th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第11百分位，V-Dem）（G9）。')}, VD)
P('P01046-08', '- 0 0 0 0', 'Order weak: the communist rising of 1935 and the state of siege; the other tests ordinary.',
  '秩序为弱：1935年共产党起事与戒严；余项一般。', {
  'econ': VDE("Income per head in the world's bottom fifth (17th pct, V-Dem) (G6).", '人均收入居世界末五分之一（第17百分位，V-Dem）（G6）。'),
  'mil': CIV('The rising of 1935 is civil strife, read under Governance (G3.1); no outside war inside the phase.', '1935年起事属内乱，于治理中判读（G3.1）；本阶段无对外战争。'),
  'soc': VDL("Life expectancy in the world's bottom fifth (12th pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第12百分位，V-Dem）（G9）。')}, VD)
P('P01046-09', '+ + 0 0 +', 'Order: no revolt after the Integralist putsch (1938); Administration: the DASP merit service and the census of 1940; Integration: interventors over the states.',
  '秩序：1938年整合党政变后无叛乱；行政：择优文官与1940年普查；整合：各州由干预官统辖。', {
  'econ': UPM('State-led industry and Volta Redonda begun (1941); income per head 21st pct (V-Dem), just above the bottom fifth.', '国家主导之工业，沃尔塔雷东达始建（1941年）；人均收入第21百分位，略在末五分之一之上。'),
  'mil': ('B', 'The only force from its continent in Europe (FEB, 25,000 men, Italy 1944-1945) and the South Atlantic patrols: first among its neighbours.', '其大洲唯一赴欧之军（远征军二万五千人，1944—1945年意大利）与南大西洋巡逻：邻邦之首。', 'D1', 'peer'),
  'cult': ('B', 'The Ministry of Education building (1936-1943) by Costa and Niemeyer, Portinari and Villa-Lobos: forms above the common (§4.3 B).', '科斯塔与尼迈耶之教育部大楼（1936—1943年）、波尔蒂纳里与维拉—罗伯斯：高于通行之作。', 'D3', 'fact'),
  'soc': VDL("Life expectancy in the world's bottom fifth (19th pct, V-Dem); the labour code (1943) is a reform (G9).", '预期寿命居世界末五分之一（第19百分位，V-Dem）；劳工法（1943年）属改革（G9）。')}, VD)
P('P01342-07', '+ 0 - 0 +', "Order: Gómez ended the caudillo wars; Law weak: arbitrary seizures and prisons; Integration: a national army and roads.",
  '秩序：戈麦斯结束考迪罗之战；法令为弱：任意没收与监禁；整合：国军与道路。', {
  'econ': UPM('Oil from the 1920s, coffee and cacao before; income per head 30th pct (V-Dem): one resource in the middle.', '1920年代起石油，此前咖啡与可可；人均收入第30百分位（V-Dem）：中游之单一资源。')}, VD)
P('P01342-08', '+ 0 0 + 0', 'Order: no civil war; Succession: López Contreras to Medina by congressional election (1941); the coup of 1945 is the end.',
  '秩序：无内战；更替：洛佩斯·孔特雷拉斯经国会选举传梅迪纳（1941年）；1945年政变为其终。', {
  'econ': UPM('Oil exports fund the state; the hydrocarbons law (1943) came near the end; income per head 59th pct (V-Dem).', '石油出口支撑国家；烃类法（1943年）近末年；人均收入第59百分位（V-Dem）。')}, VD)
# ---- Southern Europe
P('P00615-08', '0 0 0 + 0', 'Succession: the councils elected by rule after the Arengo of 1906; one strong test (G8.3).',
  '更替：1906年大会后议会依规选出；仅一项为强（G8.3）。', {
  'econ': NOB('War inflation and unemployment are named, but no breakdown inside the phase is recorded (§4.1).', '写明战时通胀与失业，然本阶段内未见崩坏（§4.1）。'),
  'mil': MILC('A militia; no war, occupation or protector keeping its land inside the phase (S427 D5).', '民兵；本阶段无战事、占领或保其领土之庇护者（S427 D5）。')})
P('P00615-09', '0 0 0 0 0', 'Tests ordinary: one-party rule under the captains regent elected by rule; no revolt recorded.',
  '五项皆一般：依规选出之执政官下之一党统治；未见叛乱。', {
  'mil': MILC('A militia; no war, occupation or protector keeping its land inside the phase (S427 D5).', '民兵；本阶段无战事、占领或保其领土之庇护者（S427 D5）。')})
P('P00870-12', '- + 0 - 0', 'Order weak: the squadrist violence (1920-1922); Administration: capacity 82nd pct; Succession weak: the March on Rome (1922).',
  '秩序为弱：黑衫队暴力（1920—1922年）；行政：能力第82百分位；更替为弱：进军罗马。', {}, VD)
P('P00870-13', '+ + - 0 0', 'Order: no internal war; Administration: capacity 77th pct and the IRI; Law weak: the Special Tribunal and confinement.',
  '秩序：无内战；行政：能力第77百分位与工业复兴公司；法令为弱：特别法庭与流放。', {
  'econ': R10('C', 'Corporatism, autarky and the IRI (1933); income per head 63rd pct (V-Dem), below about the upper fifth.', '社团主义、自给自足与工业复兴公司（1933年）；人均收入第63百分位（V-Dem），未及上五分之一。', 'upmid'),
  'mil': R10('B', 'Conquered Ethiopia (1935-1936) and sent 70,000 men to Spain: hegemony over weaker states, not beside the leading powers.', '征服埃塞俄比亚（1935—1936年），遣七万人赴西班牙：压制弱国，未及领先强国。', 'rungE10'),
  'cult': R10('B', "Terragni's rationalist buildings, the Venice film festival (1932) and Pirandello's Nobel (1934): forms above the common.", '泰拉尼之理性主义建筑、威尼斯电影节（1932年）与皮兰德娄获诺贝尔奖（1934年）：高于通行之作。', 'rungE10'),
  'tech': R10('B', "Fermi's slow neutrons (1934) and the Macchi seaplane speed record (1934): science of more than local importance.", '费米之慢中子（1934年）与马基水上飞机速度纪录（1934年）：超出本地意义之科学。', 'rungE10'),
  'soc': R10('C', 'The racial laws (1938) and repression are not graded; no famine or toll; life expectancy 68th pct (V-Dem) (G9).', '种族法（1938年）与镇压不计；无饥荒或死亡；预期寿命第68百分位（V-Dem）（G9）。', 'rungE10')}, VD)
P('P00979-04', '+ - 0 0 0', 'Order: territory 100 % (V-Dem) and no revolt after 1935; Administration weak: capacity 8th pct (V-Dem).',
  '秩序：实控领土100%（V-Dem），1935年后无叛乱；行政为弱：能力第8百分位（V-Dem）。', {}, VD)
P('P01027-03', '0 0 0 - 0', "Succession weak: Carol's return (1930) and the murder of Prime Minister Duca (1933); the other tests ordinary.",
  '更替为弱：卡罗尔归国（1930年）与杜卡总理遇刺（1933年）；余项一般。', {
  'econ': VDE("Income per head in the world's bottom fifth (7th pct, V-Dem); land reform and oil are named (G6).", '人均收入居世界末五分之一（第7百分位，V-Dem）；写明土地改革与石油（G6）。'),
  'cult': ('B', "Rebreanu's novels, Blaga's verse and Eliade's early work: letters above the common forms; Brâncuși worked in Paris (G3).", '雷布雷亚努之小说、布拉加之诗与伊利亚德之早期作品：高于通行之文学；布朗库西成于巴黎（G3）。', 'D3', 'once2')}, VD)
P('P01037-03', '+ 0 0 0 0', 'Order: the Rif war ended (1927) and the pistolerismo stopped; one strong test; the dictatorship is a label (G8).',
  '秩序：里夫战争结束（1927年），枪手暗杀止息；仅一项为强；独裁为标签（G8）。', {
  'econ': UPM('Public works and the boom of the 1920s; income per head 68th pct (V-Dem), below about the upper fifth.', '公共工程与1920年代之繁荣；人均收入第68百分位（V-Dem），未及约上五分之一。'),
  'cult': MOVE("The Generation of '27 (Lorca, Alberti, Guillén): one movement; Dalí, Buñuel and Miró worked in Paris (G3).", '二七年一代（洛尔卡、阿尔维蒂、纪廉）：一个运动；达利、布努埃尔与米罗成于巴黎（G3）。'),
  'tech': ('B', "De la Cierva's autogiro (Getafe, 1923), later built in Britain and the US: an invention of more than local importance.", '德拉谢尔瓦之旋翼机（赫塔费，1923年），后于英美制造：超出本地意义之发明。', 'D4', 'fact')}, VD)
P('P01059-01', '- 0 0 - 0', 'Order weak: the revolts of 1915, 1919 and 1921; Succession weak: forty-five governments and Sidónio Pais murdered (1918).',
  '秩序为弱：1915、1919、1921年叛乱；更替为弱：四十五届政府，派斯总统遇刺（1918年）。', {}, VD)
P('P01065-02', '- - 0 - -', 'Order weak: the June Revolution (1924) and Zogu\'s return; Administration weak: capacity 15th pct; Succession and Integration weak.',
  '秩序为弱：六月革命（1924年）与索古之复归；行政为弱：能力第15百分位；更替与整合为弱。', {
  'econ': ('C', 'A poor pastoral economy; income per head 22nd pct (V-Dem), above the bottom fifth (S432 D11).', '贫穷之畜牧经济；人均收入第22百分位（V-Dem），在末五分之一之上（S432 D11）。', 'D11', 'row'),
  'mil': OVR('Italy held Vlorë to 1920 and Yugoslav troops crossed the north (1921) (§4.2 D: invaders named).', '意大利据发罗拉至1920年，南斯拉夫军越北境（1921年）（§4.2 D：写明侵略者）。'),
  'cult': ('C', "Fishta's and Noli's letters in the new written Albanian: the common forms, not below them (G5, G10).", '菲什塔与诺利之阿尔巴尼亚语新文学：通行之式，并不低于（G5、G10）。', 'D3', 'oral'),
  'tech': ('C', 'Poor roads are poverty, not a missing technique: farming, herding and imported tools were the ordinary toolkit (G1, G10).', '道路简陋属贫穷，非缺技术：农耕、畜牧与进口工具为通行技术（G1、G10）。', 'D4', 'infra')}, VD)
P('P01065-04', '- - 0 - -', 'Order weak: the peasant revolt of 1914; Administration weak: a Dutch-officered gendarmerie only; Succession weak: the prince fled (1914).',
  '秩序为弱：1914年农民起义；行政为弱：仅有荷兰军官统领之宪兵；更替为弱：亲王出逃（1914年）。', {
  'econ': ('C', 'A poor pastoral economy; income per head 21st pct (V-Dem), above the bottom fifth (S432 D11).', '贫穷之畜牧经济；人均收入第21百分位（V-Dem），在末五分之一之上（S432 D11）。', 'D11', 'row'),
  'mil': OVR('Greek, Italian, Serbian and Austro-Hungarian troops occupied its lands (1914-1916) (§4.2 D: invaders named).', '希腊、意大利、塞尔维亚与奥匈军队占其国土（1914—1916年）（§4.2 D：写明侵略者）。'),
  'cult': ('C', 'Letters in the new written Albanian: the common forms, not below them (G5, G10).', '阿尔巴尼亚语新文学：通行之式，并不低于（G5、G10）。', 'D3', 'oral'),
  'tech': ('C', 'Poor roads are poverty, not a missing technique: farming, herding and imported tools were the ordinary toolkit (G1, G10).', '道路简陋属贫穷，非缺技术：农耕、畜牧与进口工具为通行技术（G1、G10）。', 'D4', 'infra')}, VD)
P('P01079-01', '0 0 0 0 -', 'Integration weak: the Croatian Peasant Party\'s boycott and the parliament shooting (1928); the other tests ordinary.',
  '整合为弱：克罗地亚农民党之抵制与议会枪击（1928年）；余项一般。', {
  'econ': VDE("Income per head in the world's bottom fifth (11th pct, V-Dem); land reform is named (G6).", '人均收入居世界末五分之一（第11百分位，V-Dem）；写明土地改革（G6）。')}, VD)
P('P01093-01', '0 - 0 0 0', 'Administration weak: capacity 16th pct (V-Dem); tribal revolts put down; the other tests ordinary.',
  '行政为弱：能力第16百分位（V-Dem）；部落叛乱被平；余项一般。', {
  'econ': ('C', 'A poor economy on Italian loans (SVEA, 1925); income per head 22nd pct (V-Dem), above the bottom fifth.', '依赖意大利贷款（1925年）之贫穷经济；人均收入第22百分位（V-Dem），在末五分之一之上。', 'D11', 'row'),
  'mil': PAT('Bound to Italy by the first Treaty of Tirana (1926), with Italian officers in its army (§4.2 D: patron named).', '依第一次地拉那条约（1926年）附于意大利，军中有意大利军官（§4.2 D：写明保护者）。'),
  'cult': ('C', 'Letters in the new written Albanian: the common forms, not below them (G5, G10).', '阿尔巴尼亚语新文学：通行之式，并不低于（G5、G10）。', 'D3', 'oral'),
  'tech': ('C', 'Poor roads are poverty, not a missing technique: farming, herding and imported tools were the ordinary toolkit (G1, G10).', '道路简陋属贫穷，非缺技术：农耕、畜牧与进口工具为通行技术（G1、G10）。', 'D4', 'infra')}, VD)
P('P01097-01', '0 0 0 0 0', 'Tests ordinary: Zog survived the Fier rising (1935); the Italian invasion of 1939 is the end.',
  '五项皆一般：索古挺过菲埃尔起事（1935年）；1939年意大利入侵为其终。', {
  'econ': ('C', 'A poor economy on Italian loans; income per head 21st pct (V-Dem), above the bottom fifth (S432 D11).', '依赖意大利贷款之贫穷经济；人均收入第21百分位（V-Dem），在末五分之一之上（S432 D11）。', 'D11', 'row'),
  'mil': PAT('Allied to Italy by the second Treaty of Tirana (1927), its army under Italian officers until the invasion (1939) (§4.2 D: patron named).', '依第二次地拉那条约（1927年）附于意大利，军由意大利军官统领至入侵（1939年）（§4.2 D）。'),
  'cult': ('C', 'Letters in the new written Albanian: the common forms, not below them (G5, G10).', '阿尔巴尼亚语新文学：通行之式，并不低于（G5、G10）。', 'D3', 'oral'),
  'tech': ('C', 'Poor roads are poverty, not a missing technique: farming, herding and imported tools were the ordinary toolkit (G1, G10).', '道路简陋属贫穷，非缺技术：农耕、畜牧与进口工具为通行技术（G1、G10）。', 'D4', 'infra')}, VD)
P('P01098-01', '+ 0 + + 0', 'Order: no unrest; Law: the Lateran laws and the Vatican courts; Succession: the conclave of 1939 by rule.',
  '秩序：无乱；法令：拉特兰法规与梵蒂冈法庭；更替：1939年依规之选举教宗会议。', {
  'mil': MILC('No army of weight and no protector that kept its land; the war passed it by (S427 D5).', '无有力之军，亦无保其领土之庇护者；战火未及（S427 D5）。'),
  'cult': G3C("The museums and library were inherited and the Church's institutions hosted (G3); Vatican Radio (1931) is one station.", '博物馆与图书馆承自前代，教会机构为所寄托（G3）；梵蒂冈电台（1931年）仅一台。'),
  'soc': ('C', 'A haven in the war is not a livelihood fact of most of the phase for its few residents (G9.3).', '战时避难所非其少数居民贯穿多数年份之生计事实（G9.3）。', 'D12', 'liv')})
P('P01099-01', '- 0 0 0 0', 'Order weak: the Sanjurjada (1932), Casas Viejas (1933) and the Asturian rising (1934); the other tests ordinary.',
  '秩序为弱：桑胡尔霍政变（1932年）、卡萨斯别哈斯（1933年）与阿斯图里亚斯起义（1934年）', {
  'cult': MOVE("Lorca's theatre and La Barraca, with the Generation of '27: one movement, not a leading centre (A test, 3).", '洛尔卡之戏剧与巴拉卡剧团，及二七年一代：一个运动，非首要中心（A的检验第3项）。'),
  'soc': SCH('Compulsory schooling with some 7,000 new schools (1931-1933); life expectancy 63rd pct (V-Dem) (G9.3).', '义务教育，新建学校约七千所（1931—1933年）；预期寿命第63百分位（V-Dem）（G9.3）。')}, VD)
P('P01099-03', '0 0 0 0 0', 'Tests ordinary: a provisional government framed the constitution of December 1931; the church burnings of May put down.',
  '五项皆一般：临时政府制定1931年12月宪法；五月焚教堂事件被平。', {
  'cult': MOVE("The Generation of '27 at its height (Lorca, Alberti, Guillén): one movement (A test, 3).", '二七年一代正盛（洛尔卡、阿尔维蒂、纪廉）：一个运动（A的检验第3项）。')})
# ---- Southeast Asia
P('P00899-03', '0 + + 0 +', 'Administration: the monthon provinces and the censuses of 1919 and 1929; Law: the codes and the treaties ending extraterritoriality; Integration strong.',
  '行政：省区制度与1919、1929年普查；法令：法典与废除治外法权之条约；整合为强。', {
  'econ': VDE("Income per head in the world's bottom fifth (12th pct, V-Dem); rice exports are named (G6).", '人均收入居世界末五分之一（第12百分位，V-Dem）；写明大米出口（G6）。'),
  'tech': ADOPT('Railways, electricity and radio in Bangkok were built with foreign engineers and used as elsewhere (G3.1).', '曼谷之铁路、电力与无线电由外国工程师修建，使用如他处（G3.1）。'),
  'soc': VDL("Life expectancy in the world's bottom fifth (17th pct, V-Dem); compulsory schooling (1921) is named (G9).", '预期寿命居世界末五分之一（第17百分位，V-Dem）；写明义务教育（1921年）（G9）。')}, VD)
P('P01102-05', '0 0 0 - 0', 'Succession weak: the coups of 1933 and the Boworadet rising put down; the other tests ordinary.',
  '更替为弱：1933年政变与波汶拉德叛乱被平；余项一般。', {
  'econ': VDE("Income per head in the world's bottom fifth (11th pct, V-Dem); rice, tin and teak exports (G6).", '人均收入居世界末五分之一（第11百分位，V-Dem）；大米、锡与柚木出口（G6）。'),
  'mil': ('C', 'Won four provinces from French Indochina (1941); Japanese troops in the country 1941-1945, a third of the phase (G4.1).', '自法属印度支那夺四省（1941年）；日军驻其国1941—1945年，占阶段三分之一（G4.1）。', 'D1', 'most')}, VD)
# ---- West Asia
P('P01050-09', '0 - 0 0 +', 'Administration weak: capacity 13th pct (V-Dem); Integration: the Hejaz, Najd and Asir joined (1932); the Ikhwan revolt put down.',
  '行政为弱：能力第13百分位；整合：汉志、内志与阿西尔合并（1932年）；伊赫万叛乱被平。', {
  'mil': ('B', 'Crushed the Ikhwan (1929-1930) and beat Yemen (1934): hegemony over its Arabian neighbours (§4.2 B).', '击溃伊赫万（1929—1930年）并败也门（1934年）：称雄阿拉伯诸邻（§4.2 B）。', 'D1', 'peer'),
  'cult': G3C('Custody of Mecca and Medina is a hosted institution (G3); Wahhabi scholarship kept to the common forms.', '守护麦加与麦地那属所寄托之机构（G3）；瓦哈比学问循通行之式。')}, VD)
P('P01089-04', '0 + + 0 0', 'Administration: the bureaucracy and the censuses of 1927 and 1935; Law: the civil code (1926) and courts; the Kurdish risings put down.',
  '行政：官僚体系与1927、1935年普查；法令：民法典（1926年）与法院；库尔德叛乱被平。', {
  'econ': R10('C', 'Statism, the Sümerbank mills and railways; income per head 27th pct (V-Dem): the C row.', '国家主义、苏美尔银行之工厂与铁路；人均收入第27百分位（V-Dem）：C档。', 'rungE10'),
  'mil': CIV('The Sheikh Said (1925) and Dersim (1937-1938) risings are read under Governance (G3.1); no outside war.', '谢赫赛义德（1925年）与德西姆（1937—1938年）叛乱于治理中判读（G3.1）；无对外战争。'),
  'cult': R10('B', "The Latin alphabet (1928) and the language reform, with Nâzım Hikmet's verse: distinctive forms at home (§4.3 B).", '拉丁字母（1928年）与语言改革，及希克梅特之诗：本土独特之形式（§4.3 B）。', 'rungE10'),
  'soc': R10('C', 'Village schools and the new alphabet raised literacy from about a tenth; life expectancy 39th pct (V-Dem) (G9.3).', '乡村学校与新字母使识字率自约十分之一提升；预期寿命第39百分位（V-Dem）（G9.3）。', 'rungE10')}, VD)
P('P01089-05', '+ + - + 0', 'Order: no revolt; Administration: wartime mobilisation; Law weak: the Varlık tax confiscations (1942); Succession: Atatürk to İnönü by rule (1938).',
  '秩序：无叛乱；行政：战时动员；法令为弱：财富税没收（1942年）；更替：依规传伊诺努（1938年）。', {
  'econ': ('D', 'Output per head fell by about a quarter in 1939-1945 (V-Dem) under mobilisation and the Varlık tax (§4.1 D).', '1939—1945年动员与财富税之下人均产出降约四分之一（V-Dem）（§4.1 D）。', 'D10', 'trE'),
  'cult': ('B', "Orhan Veli's Garip poetry (1941) and Sait Faik's stories: letters above the common forms, read at home (§4.3 B).", '奥尔汗·维利之“怪异”诗（1941年）与萨伊特·法伊克之小说：高于通行之文学（§4.3 B）。', 'D3', 'fact')}, VD)
P('P01094-01', '+ 0 + 0 +', 'Order: the tribes disarmed; Law: the civil code (1928-1935) and courts; Integration: the provinces under Tehran; capacity 11th pct.',
  '秩序：解除部落武装；法令：民法典（1928—1935年）与法院；整合：诸省归德黑兰。', {
  'econ': UPM('The Trans-Iranian Railway (1927-1938) and state factories; income per head 31st pct (V-Dem).', '跨伊朗铁路（1927—1938年）与国营工厂；人均收入第31百分位（V-Dem）。'),
  'mil': CIV('Subduing the tribes is read under Governance (G3.1); the Anglo-Soviet invasion (1941) came at the end (G4.1).', '平定部落于治理中判读（G3.1）；英苏入侵（1941年）在末年（G4.1）。'),
  'cult': ('B', "The Ferdowsi millennium (1934), the Academy of Iran (1935) and Hedayat's The Blind Owl (1937): letters above the common forms.", '菲尔多西千年纪念（1934年）、伊朗学院与赫达亚特之《盲枭》（1937年）：高于通行之文学。', 'D3', 'fact'),
  'soc': VDL("Life expectancy in the world's bottom fifth (2nd pct, V-Dem) (G9).", '预期寿命居世界末五分之一（第2百分位，V-Dem）（G9）。')}, VD)
# ---- Western Europe
P('P00859-07', '+ + + + 0', 'Order (the general strike of 1926 passed peacefully), Administration, Law and Succession strong; Integration ordinary (the Irish state had left).',
  '秩序（1926年总罢工和平收场）、行政、法令与更替为强；整合一般（爱尔兰已脱离）。', {
  'econ': ('A', 'The sterling area and the City of London; income per head 94th pct (V-Dem): with the US the leading economies.', '英镑区与伦敦金融城；人均收入第94百分位（V-Dem）：与美国同为领先经济体。', 'D2', 'cmpE'),
  'mil': ('S', 'Fought Germany, Italy and Japan across continents (1939-1945): the Battle of Britain, the Atlantic, North Africa and Burma.', '跨洲对德、意、日作战（1939—1945年）：不列颠之战、大西洋、北非与缅甸。', 'D13', 'stest'),
  'cult': ('A', "Keynes's General Theory (1936), the BBC and the modernism of Woolf and Eliot, taken up worldwide: with Paris and New York.", '凯恩斯之《通论》（1936年）、BBC与伍尔夫、艾略特之现代主义，为世界所取：与巴黎、纽约并列。', 'D13', 'cmp'),
  'tech': ('A', "Radar, Whittle's jet engine, penicillin's development and Colossus: with the US and Germany at the frontier.", '雷达、惠特尔之喷气发动机、青霉素之开发与巨像计算机：与美德同居前沿。', 'D13', 'cmp'),
  'soc': ('B', 'Pensions and unemployment insurance through the slump; the Bengal famine (1943, 2.1-3 million) was under 1 % of the stored empire.', '萧条中养老金与失业保险维持；孟加拉饥荒（1943年，二百一十万至三百万）不足所存帝国1%。', 'D8', 'ukB')}, VD + ('bengal_famine_1943',))
P('P00859-10', '+ + + + -', 'Order, Administration, Law and Succession strong; Integration weak: the Easter Rising (1916) and the Irish war, Ireland lost (1922).',
  '秩序、行政、法令、更替为强；整合为弱：复活节起义（1916年）与爱尔兰战争，爱尔兰脱离。', {
  'econ': ('A', 'War finance for the Allies through the City; income per head 92nd pct (V-Dem): with the US the leading economies.', '经伦敦金融城为协约国筹措战费；人均收入第92百分位（V-Dem）：与美国同为领先经济体。', 'D2', 'cmpE'),
  'mil': ('S', 'Fought on every continent and held the seas with the Grand Fleet (1914-1918): a global naval order that lasted.', '于各大洲作战，以大舰队控制海洋（1914—1918年）：持久之全球海上秩序。', 'D1', 'stest'),
  'cult': ('A', "The war poets, Eliot's The Waste Land (1922) and Woolf's novels, taken up across the English-speaking world and Europe: with Paris.", '战争诗人、艾略特之《荒原》（1922年）与伍尔夫之小说，为英语世界与欧洲所取：与巴黎并列。', 'D3', 'cmp'),
  'tech': ('A', 'The first tanks (1916), ASDIC sonar and the first flush-deck carrier (Argus, 1918): with Germany at the frontier.', '首批坦克（1916年）、ASDIC声呐与首艘全通甲板航母（百眼巨人号，1918年）：与德国同居前沿。', 'D4', 'cmp'),
  'soc': ('B', "Fisher's school act (1918) and national insurance; the 1918 influenza (12-14 million in India) was about 3 % of the stored empire.", '费舍尔教育法（1918年）与国民保险；1918年流感（印度一千二百万至一千四百万）约占所存帝国3%。', 'D8', 'ukF')}, VD + ('india_influenza_1918',))
P('P00948-04', '0 0 0 0 0', 'Tests ordinary: the constitution of 1911 and its council; Louis II succeeded by rule (1922); occupation is read under Military.',
  '五项皆一般：1911年宪法及其议会；路易二世依规继位（1922年）；占领于军事中判读。', {
  'mil': PAT('France guaranteed its independence by the treaty of 1918, and Italy and Germany occupied it (1942-1944) (§4.2 D: patron named).', '法国依1918年条约保障其独立，意德占领之（1942—1944年）（§4.2 D：写明保护者）。'),
  'soc': ('C', 'Prosperity is not a livelihood fact (G9.3); none held for most of the phase is named.', '繁荣非生计事实（G9.3）；未写明贯穿多数年份者。', 'D12', 'monS')})
P('P00950-08', '+ + + + 0', 'Order, Administration, Law and Succession strong: no revolt, the censuses and cabinets by rule; Integration ordinary (the Indies).',
  '秩序、行政、法令与更替为强：无叛乱、普查与依规组阁；整合一般（东印度）。', {
  'econ': R10('B', 'Philips, Shell and the port of Rotterdam; income per head 85th pct (V-Dem), below the top tenth (S427 D4).', '飞利浦、壳牌与鹿特丹港；人均收入第85百分位（V-Dem），未及前十分之一（S427 D4）。', 'e10E'),
  'cult': R10('B', 'De Stijl (Mondrian, Rietveld) and Huizinga: one movement taken up abroad, not a leading centre (A test, 3).', '风格派（蒙德里安、里特费尔德）与赫伊津哈：为外国取法之一个运动，非首要中心（A的检验第3项）。', 'rungE10'),
  'tech': R10('B', "The Afsluitdijk (1932), Fokker's aircraft and Philips's research laboratory: work of more than local importance (§4.4 B).", '拦海大坝（1932年）、福克飞机与飞利浦研究所：超出本地意义之成就（§4.4 B）。', 'rungE10'),
  'soc': R10('B', 'Insurance laws and schools at home; no famine or toll of a tenth in the stored Indies in these years (G9.2 reading 4).', '本土之保险法与学校；此期所存东印度未见饥荒或十分之一之死亡（G9.2读法四）。', 'netS')}, VD)
P('P00950-09', '0 0 0 0 0', 'Tests ordinary where it governed: the London cabinet kept Suriname, Curaçao and the fleet; occupation is read under Military (G3.1).',
  '五项就其所治之处皆一般：伦敦内阁保有苏里南、库拉索与船队；占领于军事中判读（G3.1）。', {
  'econ': BRK('Occupation, plunder and the hunger winter: output per head fell by over a quarter (V-Dem) inside a short phase (§4.1 D).', '占领、掠夺与饥饿之冬：短阶段内人均产出降逾四分之一（V-Dem）（§4.1 D）。'),
  'mil': OVR('Overrun by Germany in five days (1940) and the Indies by Japan (1942) (§4.2 D: invaders named).', '五日内为德国攻占（1940年），东印度为日本所占（1942年）（§4.2 D：写明侵略者）。'),
  'cult': ('C', 'An underground press is resistance, not a cultural form of note; output stayed in the common forms (G10).', '地下报刊属抵抗，非著名之文化形式；作品循通行之式（G10）。', 'D3', 'row'),
  'tech': ('C', 'Under occupation its industry worked for German orders with the techniques of its age (G4.1).', '占领下其工业以当世技术为德国订货生产（G4.1）。', 'D4', 'row'),
  'soc': ('C', 'About 200,000 dead at home, with 102,000 Jews, and 2.4-4 million in the stored Indies: about 4-5 % of 79 million (G9.2).', '本土约二十万死（含犹太人十万二千），所存东印度二百四十万至四百万：约占七千九百万之4%至5%。', 'D8', 'nlC')}, VD + ('indies_occupation_losses',))
P('P00954-06', '+ 0 + + 0', 'Order: no revolt after 1919; Law: the constitution of 1919 and the courts; Succession: cabinets by rule under Charlotte.',
  '秩序：1919年后无叛乱；法令：1919年宪法与法院；更替：夏洛特治下依规组阁。', {
  'mil': PAT('Its neutrality rested on the guarantors of the treaty of London (1867); Germany overran it (1940), at the end (§4.2 D: patrons named).', '其中立赖伦敦条约（1867年）之保证国；德国至末年攻占之（1940年）（§4.2 D：写明保护者）。'),
  'tech': ADOPT("ARBED's Thomas steel works at Esch and Belval used the methods of their age, made elsewhere (G3.1).", '阿尔贝德于埃施与贝尔瓦之托马斯炼钢厂用当世他处所创之法（G3.1）。'),
  'soc': SCH('Social insurance laws and compulsory schooling; life expectancy 79th pct (V-Dem) (G9.3).', '社会保险法与义务教育；预期寿命第79百分位（V-Dem）（G9.3）。')}, VD)
P('P00974-07', '+ + 0 0 0', 'Order: no revolt; Administration: the censuses and the Congo\'s administration; cabinet crises are not a test (G8).',
  '秩序：无叛乱；行政：普查与刚果之行政；内阁危机非检验项（G8）。', {
  'econ': R10('B', "Reconstruction, steel and the Congo's copper; income per head 83rd pct (V-Dem), below the top tenth (S427 D4).", '重建、钢铁与刚果之铜；人均收入第83百分位（V-Dem），未及前十分之一（S427 D4）。', 'e10E'),
  'cult': R10('B', 'Magritte and Belgian surrealism, Simenon and Hergé: one movement and popular forms, not a leading centre (A test, 3).', '马格利特与比利时超现实主义、西默农与埃尔热：一个运动与通俗形式，非首要中心（A的检验第3项）。', 'rungE10'),
  'tech': R10('B', "Solvay's and Gevaert's chemistry and Union Minière's copper refining: work of more than local importance (§4.4 B).", '索尔维与吉华之化学及上加丹加矿业联盟之铜精炼：超出本地意义之成就（§4.4 B）。', 'rungE10'),
  'soc': R10('B', 'Social insurance and compulsory schooling (1914); life expectancy 79th pct; no famine of a tenth in the Congo in these years.', '社会保险与义务教育（1914年）；预期寿命第79百分位；此期刚果未见十分之一之饥荒。', 'belS')}, VD)
P('P00974-08', '0 0 0 0 0', 'Tests ordinary where it governed: the London government kept the Congo and its forces in the war; occupation is read under Military (G3.1).',
  '五项就其所治之处皆一般：伦敦政府保有刚果及其参战之军；占领于军事中判读（G3.1）。', {
  'mil': OVR('Overrun and occupied by Germany (1940), the army capitulating in eighteen days (§4.2 D: invader named).', '为德国攻占（1940年），军队十八日即投降（§4.2 D：写明侵略者）。'),
  'cult': ('C', 'Underground culture is resistance, not a cultural form of note; output stayed in the common forms (G10).', '地下文化属抵抗，非著名之文化形式；作品循通行之式（G10）。', 'D3', 'row'),
  'tech': ('C', 'Under occupation its industry worked for German orders with the techniques of its age (G4.1).', '占领下其工业以当世技术为德国订货生产（G4.1）。', 'D4', 'row'),
  'soc': ('C', 'About 88,000 Belgian dead and 25,000 Jews deported, about 1 % even without the stored Congo (G9.2).', '比利时约八万八千人死亡，犹太人二万五千被驱逐，不计刚果亦约1%（G9.2）。', 'D8', 'beC')}, VD)
P('P01033-03', '0 + + 0 0', 'Administration: the reconstruction of the north and the censuses; Law: the codes and courts; the riots of February 1934 put down.',
  '行政：北部之重建与普查；法令：法典与法院；1934年2月骚乱被平。', {
  'econ': ('B', 'Reconstruction and the Poincaré franc (1928); income per head 80th pct (V-Dem), below the top tenth (S427 D4).', '重建与普恩加莱法郎（1928年）；人均收入第80百分位（V-Dem），未及前十分之一。', 'D2', 'topE'),
  'mil': ('A', "Europe's largest army, the Maginot Line and the Ruhr occupation (1923): with Britain the leading powers of the 1920s.", '欧洲最大之陆军、马其诺防线与占领鲁尔（1923年）：与英国同为1920年代之领先强国。', 'D1', 'cmp'),
  'cult': ('A', 'Surrealism, Le Corbusier and the Paris of Picasso and Stravinsky, taken up worldwide: the leading centre of the world.', '超现实主义、勒·柯布西耶与毕加索、斯特拉文斯基之巴黎，为世界所取：世界首要中心。', 'D3', 'cmp'),
  'tech': ('A', "The Joliot-Curies' artificial radioactivity (1934), de Broglie's waves and Citroën's front drive: with Germany and the US at the frontier.", '约里奥—居里之人工放射性（1934年）、德布罗意之物质波与雪铁龙前驱：与德美同居前沿。', 'D4', 'cmp'),
  'soc': SCH('Social insurance (1928-1930) and compulsory schooling; life expectancy 76th pct (V-Dem) (G9.3).', '社会保险（1928—1930年）与义务教育；预期寿命第76百分位（V-Dem）（G9.3）。')}, VD)
P('P01033-06', '+ + + 0 +', 'Order: the union sacrée held; Administration: the war ministries and rationing; Law: the courts; Integration: the colonies held.',
  '秩序：神圣联盟维持；行政：战时诸部与配给；法令：法院；整合：殖民地在治。', {
  'mil': ('A', "Held the Western Front with Britain and won in 1918 under Foch's command: with Britain and Germany the leading powers.", '与英国守西线，1918年于福煦统帅下获胜：与英德同为领先强国。', 'D1', 'cmp'),
  'tech': ('A', "Langevin's ultrasonic sonar (1917) and the largest aero-engine industry of the war (Gnome, Hispano-Suiza): with Britain and Germany.", '朗之万之超声波声呐（1917年）与大战中最大之航空发动机工业（土地神、西斯帕诺—苏莎）：与英德并列。', 'D4', 'cmp'),
  'soc': ('C', 'About 1.4 million soldiers and 300,000 civilians dead, with the influenza: about 4 % of metropolitan France (G9.2).', '士兵约一百四十万、平民三十万死亡，另有流感：约占法国本土4%（G9.2）。', 'D9', 'warC')}, VD)
P('P01033-07', '0 0 + 0 0', 'Law: the codes and courts; the strikes of 1936 settled at Matignon; one strong test; divided cabinets are not a test (G8).',
  '法令：法典与法院；1936年罢工经马提翁协议解决；仅一项为强；内阁分歧非检验项（G8）。', {
  'econ': R10('B', "The Matignon accords and the devaluation (1936) amid stagnation; income per head 76th pct (V-Dem).", '马提翁协议与贬值（1936年）而经济停滞；人均收入第76百分位（V-Dem）。', 'rungE10'),
  'mil': R10('C', "Overrun in six weeks (May-June 1940) at the phase's end; before it the largest army of Europe's west (G4.1).", '至阶段末六周即溃（1940年5—6月）；此前为西欧最大之军（G4.1）。', 'most'),
  'cult': ('A', "Renoir's films, Malraux and Sartre's Nausea (1938), and Picasso's Guernica painted in Paris (1937): the leading centre of the world.", '雷诺阿之电影、萨特之《恶心》（1938年）、成于巴黎之《格尔尼卡》（1937年）：世界首要中心。', 'D13', 'cmp'),
  'tech': ('A', "The Joliot-Curies' chain-reaction work (1939) and the Dewoitine fighters: with Germany and Britain at the frontier.", '约里奥—居里之链式反应研究（1939年）与德瓦蒂纳战机：与德英同居前沿。', 'D13', 'cmp'),
  'soc': SCH('Paid holidays and the forty-hour week (1936), schooling compulsory to fourteen; life expectancy 77th pct (V-Dem).', '带薪假期与四十小时工作周（1936年），义务教育至十四岁；预期寿命第77百分位（V-Dem）。')}, VD)
P('P01107-04', '+ 0 + + 0', 'Order: no revolt in the Emergency; Law: the constitution of 1937 and the courts; Succession: the change of government (1948) by election.',
  '秩序：紧急时期无叛乱；法令：1937年宪法与法院；更替：1948年选举换届。', {
  'cult': ('B', "Flann O'Brien's At Swim-Two-Birds (1939) and Kavanagh's The Great Hunger (1942); Joyce wrote in Paris (G3).", '奥布莱恩之《双鸟泳》（1939年）与卡瓦纳之《大饥荒》（1942年）；乔伊斯写作于巴黎（G3）。', 'D3', 'once2'),
  'soc': SCH('Compulsory schooling (1926) and the old-age pension; life expectancy 80th pct (V-Dem) (G9.3).', '义务教育（1926年）与养老金；预期寿命第80百分位（V-Dem）（G9.3）。')}, VD)
P('P01115-04', '0 0 0 0 0', 'Tests ordinary: government by ordinance in exile over French Equatorial Africa and the Levant; no revolt in its lands.',
  '五项皆一般：流亡中以法令治理法属赤道非洲与黎凡特；其地无叛乱。', {})
P('P01115-05', '0 0 0 0 -', 'Integration weak: territory under control 75 % (V-Dem), metropolitan France still occupied; the other tests ordinary.',
  '整合为弱：实控领土75%（V-Dem），法国本土仍被占；余项一般。', {
  'mil': PEER('The re-armed Army of Africa in Italy (Monte Cassino, 1944) and Provence: beside, not level with, the leading powers.', '重整之非洲军于意大利（卡西诺山，1944年）与普罗旺斯：随领先强国作战而未及之。'),
  'cult': ('C', "Exile reviews in Algiers (Fontaine) and the radio: wartime letters in the common forms (G10).", '阿尔及尔之流亡刊物（《泉》）与电台：通行之战时文学（G10）。', 'D3', 'row')}, VD)
P('P02099-01', '0 0 - 0 -', 'Law weak: the anti-Jewish statutes and special courts; Integration weak: the north under German occupation and colonies lost to Free France.',
  '法令为弱：反犹法令与特别法庭；整合为弱：北部为德国占领，殖民地归自由法国。', {
  'cult': ('B', "Camus's The Stranger (1942) and Sartre's work went on in occupied Paris under censorship: work above the common forms (§4.3 B).", '加缪之《局外人》（1942年）与萨特之作于被占巴黎在审查下延续：高于通行之作（§4.3 B）。', 'D3', 'fact'),
  'tech': ('C', 'Its industry worked for German orders with the techniques of its age (G4.1).', '其工业以当世技术为德国订货生产（G4.1）。', 'D4', 'row'),
  'soc': ('C', 'The anti-Jewish statutes and the round-ups of 1942 are named; most deportations came later; no toll of a tenth (G9.2).', '写明反犹法令与1942年之搜捕；驱逐多在其后；未见十分之一之死亡（G9.2）。', 'D9', 'vichyC')}, VD)


# ================================================================ REST (105 phases by rule; D15 Governance, other cells as named)
Q('P01051-04', '- 0 0 0 0', 'Order weak: the rising of 1912 and the Chambelona revolt (1917); transfers by election otherwise; the other tests ordinary.',
  '秩序为弱：1912年起事与钱贝洛纳叛乱（1917年）；余皆以选举交接；余项一般。')
Q('P01051-05', '0 0 - 0 0', "Law weak: Machado's terror against opponents (1928-1933); the other tests ordinary; the revolution of 1933 ends the phase.",
  '法令为弱：马查多对反对者之恐怖（1928—1933年）；实控领土98%；1933年革命终结本阶段。')
Q('P01051-06', '0 0 0 - 0', 'Succession weak: Batista made and unmade five presidents (1933-1940); the other tests ordinary.',
  '更替为弱：巴蒂斯塔立废五任总统（1933—1940年）；余项一般。')
Q('P00990-13', '0 0 0 - 0', "Succession weak: Estrada Cabrera deposed (1920) and Orellana's coup (1921); the other tests ordinary.",
  '更替为弱：埃斯特拉达·卡夫雷拉被废（1920年）与奥雷利亚纳政变（1921年）；余项一般。')
Q('P00999-20', '- 0 0 - -', 'Order weak: the war of the Constitutionalists and the Convention; Succession weak: rival governments; Integration weak: Villa and Zapata held regions.',
  '秩序为弱：护宪派与国民大会派之战；更替为弱：对立政府；整合为弱：比利亚与萨帕塔据地。')
Q('P00768-07', '- 0 0 - -', 'Order weak: the war of Uzbeks and Turkmens; Succession weak: khans set up and killed by Junaid; Integration weak.',
  '秩序为弱：乌兹别克与土库曼之战；更替为弱：可汗由朱奈德立废；整合为弱。')
Q('P00965-09', '- - 0 0 -', 'Order, Administration and Integration weak: a rebel court holding Kabul and its plain for nine months.',
  '秩序、行政与整合为弱：叛军朝廷据喀布尔及其平原九个月。')
Q('P01807-01', '- - 0 0 -', "Order weak: the war with Junaid Khan's Turkmen; Administration weak: a government of months; Integration weak.",
  '秩序为弱：与朱奈德汗之土库曼人交战；行政为弱：数月之政府；整合为弱。')
Q('P01028-03', '0 0 0 0 -', 'Integration weak: the national councils broke away in October 1918; the Reichsrat suspended to 1917; Karl succeeded by rule (1916).',
  '整合为弱：1918年10月诸民族委员会脱离；帝国议会停至1917年；卡尔依规继位（1916年）。')
Q('P01075-03', '0 + 0 0 0', 'Administration: fiscal capacity 95th pct (V-Dem) and the Central Industrial District (1936); one strong test (G8.3).',
  '行政：财政能力第95百分位（V-Dem）与中央工业区（1936年）；仅一项为强（G8.3）。')
Q('P01083-01', '+ + 0 0 0', "Order: Bethlen's consolidation after the White Terror; Administration: the League loan (1924) and fiscal capacity 77th pct (V-Dem).",
  '秩序：白色恐怖后贝特伦之整固；行政：国联贷款（1924年）与财政能力第77百分位（V-Dem）。')
Q('P01062-05', '- 0 0 - -', 'Order weak: the Second Revolution (1913) and the National Protection War; Succession weak: the empire of 1915-1916; Integration weak.',
  '秩序为弱：二次革命（1913年）与护国战争；更替为弱：1915—1916年帝制；整合为弱。')
Q('P01063-02', '0 0 0 - 0', 'Succession weak: the regency quarrels and the Reting affair (1947); the other tests ordinary.',
  '更替为弱：摄政之争与热振事件（1947年）；余项一般。')
Q('P01092-04', '- 0 - 0 0', 'Order weak: the armed uprising of 1932 in the west; Law weak: the leftist confiscations of 1929-1932.',
  '秩序为弱：1932年西部武装起义；法令为弱：1929—1932年之左倾没收。')
Q('P01068-02', '- 0 0 0 -', 'Order weak: the civil war began (1918); Integration weak: Finland, Ukraine and the Caucasus broke away; the October coup opens the phase.',
  '秩序为弱：内战爆发（1918年）；整合为弱：芬兰、乌克兰与高加索脱离；十月政变为本阶段之始。')
Q('P01086-04', '0 0 0 - 0', 'Succession weak: the British tanks at Abdeen (1942) imposed a cabinet; the other tests ordinary; the Cairo fire (1952) is the end.',
  '更替为弱：英军坦克包围阿卜丁宫（1942年）强立内阁；余项一般；开罗大火（1952年）为其终。')
Q('P01069-01', '- 0 0 - 0', 'Order weak: the civil war of 1918; Succession weak: a king elected and dropped (1918); the other tests ordinary.',
  '秩序为弱：1918年内战；更替为弱：选立国王而又放弃（1918年）；余项一般。')
Q('P00971-14', '0 0 0 - 0', "Succession weak: Baldomir's coup of 1942 inside the phase; Terra's of 1933 opens it; the other tests ordinary.",
  '更替为弱：阶段内巴尔多米尔之1942年政变；特拉之1933年政变为其始；余项一般。')
Q('P00975-12', '- 0 0 - 0', "Order weak: the Four Days' War (1932); Succession weak: four presidents in four years.",
  '秩序为弱：四日战争（1932年）；更替为弱：四年四任总统。')
Q('P00975-14', '0 0 0 - 0', 'Succession weak: the Glorious May revolt (1944) and the fall of Velasco (1947); the other tests ordinary.',
  '更替为弱：光荣五月起事（1944年）与贝拉斯科之倒台（1947年）；余项一般。')
Q('P00989-15', '0 0 0 - 0', 'Succession weak: the Republican coup of 1920; the Liberal transfers by election before it; the other tests ordinary.',
  '更替为弱：1920年共和党政变；此前自由党以选举交接；余项一般。')
Q('P00989-17', '0 0 0 - 0', 'Succession weak: President Salamanca deposed by the army at Villamontes (1934); the other tests ordinary.',
  '更替为弱：萨拉曼卡总统于比亚蒙特斯为军队所废（1934年）；余项一般。')
Q('P00989-19', '0 0 0 0 0', "Tests ordinary: Peñaranda elected (1940); Villarroel's coup of 1943 is the end; no civil war.",
  '五项皆一般：佩尼亚兰达当选（1940年）；比利亚罗埃尔之1943年政变为其终；无内战。')
Q('P01764-01', '0 + + 0 0', 'Administration: appointed hakims and a standing army; Law: qazis in every district; the other tests ordinary.',
  '行政：委任之哈基姆与常备军；法令：各区设卡迪；余项一般。')
Q('P00870-15', '- - 0 0 -', 'Order weak: the civil war against the Salò republic; Administration weak: Allied supervision; Integration weak: the north held by Germany.',
  '秩序为弱：与萨洛共和国之内战；行政为弱：盟国监管；整合为弱：北部为德国所据。')
Q('P00979-03', '- 0 0 - -', 'Order weak: the National Schism (1916-1917); Succession weak: rival governments at Athens and Thessaloniki; Integration weak.',
  '秩序为弱：民族分裂（1916—1917年）；更替为弱：雅典与塞萨洛尼基之对立政府；整合为弱。')
Q('P01040-04', '- 0 - - 0', 'Order weak: the coup and September rising (1923) and the cathedral bombing (1925); Law weak: the White Terror; Succession weak.',
  '秩序为弱：1923年政变与九月起义及1925年教堂爆炸；法令为弱：白色恐怖；更替为弱。')
Q('P01090-01', '0 0 0 - 0', "Succession weak: Plastiras's coup attempt (1933) and the Venizelist rising (1935); the other tests ordinary.",
  '更替为弱：普拉斯蒂拉斯政变未遂（1933年）与韦尼泽洛斯派起事（1935年）；余项一般。')
Q('P01090-02', '0 0 0 - 0', "Succession weak: three governments in a year; Pangalos's coup (1925) ends the phase; the other tests ordinary.",
  '更替为弱：一年三届政府；潘加洛斯政变（1925年）终结本阶段；余项一般。')
Q('P01099-02', '- - - 0 -', 'Order, Administration, Law and Integration weak: revolutionary committees and rival authorities in a divided land.',
  '秩序、行政、法令与整合为弱：分裂国土中之革命委员会与对立权威。')
Q('P00621-16', '- - 0 0 -', 'Order and Integration weak: the national movement\'s rival government at Ankara; Administration weak under Allied occupation.',
  '秩序与整合为弱：民族运动于安卡拉之对立政府；行政于协约国占领下为弱。')
Q('P00903-10', '- - 0 0 -', "Order weak: the Jangali and Khiabani risings; Administration weak: short-lived cabinets; Integration weak: three foreign armies.",
  '秩序为弱：森林党与希亚巴尼起事；行政为弱：内阁短暂；整合为弱：三国军队驻扎。')
Q('P01015-06', '- - 0 0 -', 'Order and Integration weak: the interior lost to the imamate (to the Treaty of Seeb, 1920); Administration weak: customs pledged to British loans.',
  '秩序与整合为弱：内地失于伊玛目国（至1920年锡卜条约）；行政为弱：关税抵押英国贷款。')
Q('P01050-02', '0 0 0 0 0', 'Tests ordinary: Ibn Saud ruled Najd and al-Hasa through his kin and the tribal chiefs; no revolt recorded.',
  '五项皆一般：伊本·沙特经宗亲与部落酋长治理内志与哈萨；未见叛乱。')
Q('P01053-01', '0 0 0 0 0', 'Tests ordinary: the Idrisi ruled the Tihama through kin and tribal chiefs; no revolt recorded until the succession war (1923).',
  '五项皆一般：伊德里斯经宗亲与部落酋长治理帖哈麦；至继承之战（1923年）前未见叛乱。')
Q('P01066-01', '0 0 0 0 0', 'Tests ordinary: the sheikh ruled the highlands through tribal chiefs until the Saudi conquest (1920).',
  '五项皆一般：谢赫经部落酋长治理高地，至沙特征服（1920年）。')
Q('P01071-01', '0 - 0 0 -', 'Administration weak: a government of refugees without revenue; Integration weak: Kars and Zangezur contested; Order ordinary.',
  '行政为弱：无财源之难民政府；整合为弱：卡尔斯与赞格祖尔有争；秩序一般。')
Q('P01072-01', '0 0 + + 0', 'Law: the constitution of 1921 and the land reform\'s courts; Succession: governments by the elected assembly; order held to the invasion (1921).',
  '法令：1921年宪法与土地改革之法庭；更替：由民选议会组阁；秩序维持至入侵（1921年）。')
Q('P01081-01', '0 0 0 0 0', "Tests ordinary: the imam governed through his sons as provincial governors; the Zaraniq and Hashid risings put down; murdered (1948) at the end.",
  '五项皆一般：伊玛目以诸子为省长；扎拉尼克与哈希德起事被平；末年遇刺（1948年）。')
Q('P01100-01', '0 0 0 - 0', 'Succession weak: the coups of 1936 and 1941; the Assyrian and tribal risings put down; the other tests ordinary.',
  '更替为弱：1936、1941年政变；亚述与部落起事被平；余项一般。')
Q('P01415-01', '0 + 0 0 +', 'Administration: the Assembly\'s ministries and the national levies (1921); Integration: Anatolia brought under Ankara; risings put down.',
  '行政：大国民议会之诸部与国民征收令（1921年）；整合：安纳托利亚归于安卡拉；诸叛乱被平。')
Q('P01997-01', '0 0 0 0 0', 'Tests ordinary: imams chosen by the ulama and tribal chiefs ruled through walis; the Treaty of Seeb (1920) kept the peace.',
  '五项皆一般：由乌莱玛与部落酋长推举之伊玛目经瓦利治理；锡卜条约（1920年）维持和平。')
Q('P01085-02', '+ 0 + + 0', 'Order: the Blueshirts contained (1933); Law: the courts and the civil service; Succession: the change of government in 1932.',
  '秩序：蓝衫党受遏（1933年）；法令：法院与文官；更替：1932年政府更替。')
Q('P02326-03', '0 0 0 0 0', "Tests ordinary: Bahr al-Din's long reign under the Gilani agreement with France; a rising foiled (1918).",
  '五项皆一般：巴赫尔丁依与法国之吉拉尼协定长期在位；一次起事被挫（1918年）。')

SVD = lambda pct, e, z: VDL(f"Life expectancy in the world's bottom fifth ({pct} pct, V-Dem)" + e + ' (G9).', f'预期寿命居世界末五分之一（第{pct[:-2]}百分位，V-Dem）' + z + '（G9）。')
EVD = lambda pct, e, z: VDE(f"Income per head in the world's bottom fifth ({pct} pct, V-Dem)" + e + ' (G6).', f'人均收入居世界末五分之一（第{pct[:-2]}百分位，V-Dem）' + z + '（G6）。')
REST_CELLS = {
 # ---- Caribbean and Central America
 'P00927-16': {'soc': SVD('14th', '; the campaign against Vodou is repression, not graded', '；反伏都教运动属镇压，不计')},
 'P01051-04': {'econ': UPM('The largest sugar exporter and the Dance of the Millions (1920); income per head 59th pct (V-Dem): one export in the middle.', '最大糖出口国与“百万之舞”（1920年）；人均收入第59百分位（V-Dem）：中游之单一出口。'),
               'mil': PAT('Under the Platt Amendment the United States landed troops in 1912 and 1917-1922 (§4.2 D: patron named).', '依普拉特修正案，美国于1912年与1917—1922年派兵登陆（§4.2 D：写明保护者）。')},
 'P01051-05': {'econ': BRK('Sugar prices collapsed and output per head fell by over a quarter (1929-1933, V-Dem): half of an eight-year phase.', '糖价崩落，人均产出降逾四分之一（1929—1933年，V-Dem）：占八年阶段之半。'),
               'mil': PAT('The Platt Amendment, with the US right to intervene, held until 1934 (§4.2 D: patron named).', '普拉特修正案及美国干涉权维持至1934年（§4.2 D：写明保护者）。')},
 'P00986-12': {'econ': NOB('US control of the customs and finances (from 1911) is named, but no breakdown inside the phase is recorded (§4.1).', '写明美国自1911年控制海关与财政，然本阶段内未见崩坏（§4.1）。'),
               'soc': SVD('5th', '', '')},
 'P00986-13': {'econ': ('D', 'The Constitutionalist war (1926-1927), Sandino\'s war and the Managua earthquake (1931): breakdowns inside the phase (§4.1 D).', '护宪战争（1926—1927年）、桑地诺之战与马那瓜地震（1931年）：本阶段内之崩坏。', 'D2', 'brk'),
               'soc': SVD('12th', '', '')},
 'P00986-14': {'soc': SVD('17th', '', '')},
 'P00990-13': {'soc': SVD('3rd', '; forced labour on the coffee estates', '；咖啡庄园之强迫劳动')},
 'P00990-14': {'soc': SVD('4th', "; Ubico's vagrancy law (1934) bound Indians to labour", '；流浪法（1934年）迫印第安人服役')},
 'P00995-09': {'econ': EVD('18th', '; coffee exports', '；咖啡出口')},
 'P00995-10': {'econ': EVD('18th', '; the coffee price collapse', '；咖啡价格崩落'), 'soc': SVD('8th', '', '')},
 'P00995-11': {'econ': EVD('17th', '; the central bank (1934) is named', '；写明中央银行（1934年）')},
 'P00999-20': {'mil': OVR('US forces held Veracruz (1914) and Pershing\'s expedition entered Chihuahua (1916-1917) (§4.2 D: invader named).', '美军据韦拉克鲁斯（1914年），潘兴远征军入奇瓦瓦（1916—1917年）（§4.2 D）。'),
               'soc': ('D', "Life expectancy 12th pct (V-Dem) and the revolution's loss of about 2 million in 1910-1921 (McCaa), peaking in 1914-1916.", '预期寿命第12百分位；革命于1910—1921年人口损失约二百万（麦卡），1914—1916年最重。', 'D11', 'mexD')},
 'P01002-12': {'mil': ('C', 'Lost the battles of the Coto War (1921), but the US made Panama yield Coto: no overrunning (S427 D5).', '于科托战争（1921年）战败，然美国使巴拿马让出科托：未遭侵夺（S427 D5）。', 'D1', 'fail'),
               'cult': UNIC('Schools and the press are the common provision of its age, not a cultural form of note.', '学校与报刊为当世通行之设施，非著名之文化形式。')},
 'P01052-01': {'econ': UPM('The Canal Zone trade and services; income per head 55th pct (V-Dem): one resource in the middle.', '运河区之贸易与服务；人均收入第55百分位（V-Dem）：中游之单一资源。'),
               'tech': ('C', 'The canal was built by the United States (1904-1914), not by the republic (G3).', '运河由美国修建（1904—1914年），非共和国所建（G3）。', 'D4', 'g3')},
 # ---- Central Asia
 'P00768-07': {'soc': CAT('The war of Uzbeks and Turkmens is named, but no share of the people lost is recorded (G9.2 reading 6).', '写明乌兹别克与土库曼之战，然未见人口损失比例（G9.2读法六）。')},
 'P00965-03': {'cult': UNIC("Amanullah's schools for girls and newspapers are policy; the Pashto movement kept to the common forms.", '阿曼努拉之女校与报纸属政策；普什图运动循通行之式。')},
 'P00965-09': {'cult': ('C', 'Closing the schools is policy, not a Culture grade; output stayed in the common forms (G10).', '关闭学校属政策，不定文化等级；作品循通行之式（G10）。', 'D3', 'twoD')},
 'P01806-01': {'mil': PAT('Kept by the Red Army against the Basmachi and Enver Pasha (1921-1922) (§4.2 D: patron named).', '赖红军抵御巴斯马奇与恩维尔帕夏（1921—1922年）（§4.2 D：写明保护者）。'),
               'tech': ('C', "Oasis irrigation, cotton and Russian goods in Bukhara's towns: the ordinary toolkit; nothing used nearby was lacking (G1).", '绿洲灌溉、棉花与俄国货物：当地城市之通行技术；邻近所用者无所缺（G1）。', 'D4', 'adopt')},
 'P01807-01': {'tech': ('C', 'Limited evidence; oasis irrigation and the tools of its age; nothing used nearby was lacking (G1).', '证据有限；绿洲灌溉与当世工具；邻近所用者无所缺（G1）。', 'D4', 'adopt')},
 # ---- Central Europe
 'P01028-03': {'mil': PAT('Russia overran Galicia and Bukovina (1914-1916) and German armies held its fronts (§4.2 D: invader and patron named).', '俄国攻占加利西亚与布科维纳（1914—1916年），德军支撑其各线（§4.2 D：写明二者）。')},
 'P01075-02': {'mil': ('C', 'Held its own with a large conscript army and the pacts of 1932 and 1934; no war inside the phase (§4.2 C).', '以大规模征兵军队与1932、1934年条约自保；本阶段无战事（§4.2 C）。', 'D1', 'lab')},
 'P01075-03': {'mil': ENDM('Overrun by Germany and the Soviet Union in five weeks (1939), at the phase\'s end (G4.1).', '至阶段末五周内为德苏所占（1939年）（G4.1）。')},
 # ---- East Africa and East Asia
 'P00602-23': {'econ': EVD('1st', '; coffee and the Bank of Ethiopia (1931) are named', '；写明咖啡与埃塞俄比亚银行（1931年）'),
               'tech': ADOPT('A few aircraft and the radio were bought abroad and used as others used them (G3.1).', '少量飞机与无线电购自外国，使用如常（G3.1）。'),
               'soc': ('D', 'About 2 million slaves among 8-16 million (Anti-Slavery Society, early 1930s), life expectancy 18th pct, and the war of 1935-1936.', '奴隶约二百万，人口八百万至一千六百万（反奴隶制协会）；预期寿命第18百分位；意埃战争。', 'D7', 'ethS')},
 'P01062-05': {'econ': EVD('7th', '; treaty-port industry and foreign loans', '；通商口岸之工业与外债')},
 'P01063-01': {'econ': NOB('Farming, herding and the wool trade with India; no breakdown inside the phase is recorded (§4.1).', '农牧与对印度之羊毛贸易；本阶段内未见崩坏（§4.1）。'),
               'tech': ('C', 'A mint, a small power plant and the telegraph from India beside farming and herding: received techniques in use (G3.1).', '造币厂、小电站与来自印度之电报，兼农牧：传入之技术在用（G3.1）。', 'D4', 'adopt'),
               'soc': ('D', 'All laymen but a few hundred noble families were hereditary serfs tied to estates (Goldstein; the word is disputed) (G9.1).', '除数百贵族家庭外，俗人皆为附于庄园之世袭农奴（戈尔斯坦；此称谓有争议）（G9.1）。', 'D7', 'tibD')},
 'P01063-02': {'econ': NOB('Farming, herding and wartime trade with India and China; no breakdown inside the phase is recorded (§4.1).', '农牧与战时对印度、中国之贸易；本阶段内未见崩坏（§4.1）。'),
               'mil': ENDM('The army was destroyed at Chamdo (1950), at the phase\'s end (G4.1).', '军队于昌都被歼（1950年），在阶段末（G4.1）。'),
               'tech': ('C', 'Farming, herding and the first radio link of the 1940s: received techniques in use (G3.1).', '农牧与1940年代之首条无线电线路：传入之技术在用（G3.1）。', 'D4', 'adopt'),
               'soc': ('D', 'Serfdom and estate labour of most laymen unchanged (Goldstein; the word is disputed) (G9.1).', '多数俗人之农奴身份与庄园劳役未变（戈尔斯坦；此称谓有争议）（G9.1）。', 'D7', 'tibD')},
 'P01092-04': {'econ': EVD('5th', '; collectivisation (1929-1932) lost about a third of the herds', '；集体化失牲畜约三分之一'),
               'mil': PAT('Its People\'s Army was trained and armed by the Soviet Union, the regime\'s patron (§4.2 D: patron named).', '人民军由苏联训练与武装，苏联为其政权之保护者（§4.2 D：写明保护者）。'),
               'tech': ('C', 'Herding and the first power station and combine (1934): received techniques in use (G3.1).', '畜牧与首座电站、工业联合厂（1934年）：传入之技术在用（G3.1）。', 'D4', 'adopt'),
               'soc': SVD('5th', '; famine and flight in collectivisation', '；集体化中之饥荒与逃亡')},
 'P01092-05': {'mil': PAT('Soviet troops returned (1937) and fought beside it at Khalkhin Gol (1939) (§4.2 D: patron named).', '苏军重来（1937年），并于哈勒欣河并肩作战（1939年）（§4.2 D：写明保护者）。'),
               'cult': ('C', 'Destroying the monasteries is policy, not a Culture grade; the Cyrillic script and a university (1942) were adopted forms (G10).', '摧毁寺院属政策，不定文化等级；西里尔字母与大学（1942年）为采纳之形式（G10）。', 'D3', 'twoD'),
               'soc': SVD('5th', '; the Great Repression killed some 20,000-35,000', '；大清洗致约二万至三万五千人死亡')},
 'P01542-02': {'econ': NOB('A poor loess region after the loss of the southern soviets; no breakdown of its own lands recorded (§4.1).', '失南方苏区后之贫瘠黄土地区；其本地未见崩坏（§4.1）。')},
 # ---- Eastern Europe
 'P01068-02': {'mil': OVR('Germany\'s advance of February 1918 forced Brest-Litovsk, ceding Ukraine, the Baltic and Poland (§4.2 D: invader named).', '德国1918年2月之进攻迫签布列斯特和约，割让乌克兰、波罗的海与波兰（§4.2 D：写明侵略者）。')},
 'P01068-03': {'soc': SVD('6th', '; the famine of 1921-1922 killed about 5 million', '；1921—1922年饥荒约五百万死')},
 'P01076-05': {'econ': UPE('Recovery after the Depression and the oil-shale industry; income per head 77th pct (V-Dem).', '萧条后之复苏与油页岩工业；人均收入第77百分位（V-Dem）。'),
               'mil': ENDM('Neutral; it accepted Soviet bases under threat (1939) only at the phase\'s end (G4.1).', '中立；至阶段末受迫接受苏联基地（1939年）（G4.1）。'),
               'soc': SCH('Compulsory schooling and the land reform; life expectancy 92nd pct (V-Dem) (G9.3).', '义务教育与土地改革；预期寿命第92百分位（V-Dem）（G9.3）。')},
 'P01077-04': {'soc': CAT('Famine, the Red Terror and refugees are named, but no share of the people lost is recorded (G9.2 reading 6).', '写明饥荒、红色恐怖与难民，然未见人口损失比例（G9.2读法六）。')},
 'P01077-05': {'econ': UPE("Butter and timber exports and the VEF works; income per head 91st pct (V-Dem), not beside the leaders.", '黄油与木材出口及VEF工厂；人均收入第91百分位（V-Dem），未与领先者并列。'),
               'mil': ENDM('Neutral; it accepted Soviet bases under threat (1939) only at the phase\'s end (G4.1).', '中立；至阶段末受迫接受苏联基地（1939年）（G4.1）。'),
               'soc': SCH('Compulsory schooling and the land reform; life expectancy 95th pct (V-Dem) (G9.3).', '义务教育与土地改革；预期寿命第95百分位（V-Dem）（G9.3）。')},
 'P01078-01': {'econ': UPE('Land reform, the litas (1922) and farm exports; income per head 91st pct (V-Dem).', '土地改革、立特（1922年）与农产品出口；人均收入第91百分位（V-Dem）。'),
               'cult': UNIC('The University of Lithuania (1922) and national schooling: the common provision of its age.', '立陶宛大学（1922年）与国民教育：当世通行之设施。')},
 'P01078-02': {'econ': UPE('Cooperative dairy and meat exports and low debt; income per head 90th pct (V-Dem).', '合作社乳肉出口，债务低；人均收入第90百分位（V-Dem）。'),
               'mil': ENDM('It yielded to the Polish (1938), German (1939) and Soviet ultimatums only in the phase\'s last years (G4.1).', '至阶段末年方屈从波兰（1938年）、德国（1939年）与苏联之最后通牒（G4.1）。'),
               'cult': ('C', 'National letters in the common forms; basketball titles are sport, not the Culture row (§4.3).', '循通行之式之民族文学；篮球冠军属体育，非文化档（§4.3）。', 'D3', 'row')},
 'P02014-01': {'mil': CIV('The war with the Reds is civil war, read under Governance (G3.1); the spring offensive of 1919 is named.', '与红军之战属内战，于治理中判读（G3.1）；写明1919年春季攻势。'),
               'soc': CAT('Reprisals and the typhus epidemics are named, but no share of its people lost is recorded (G9.2 reading 6).', '写明报复与斑疹伤寒流行，然未见其人口损失比例（G9.2读法六）。')},
 'P02014-02': {'soc': CAT('Refugees and hunger in the Crimea are named, but no share of the people lost is recorded (G9.2 reading 6).', '写明克里米亚之难民与饥饿，然未见人口损失比例（G9.2读法六）。')},
 'P02015-02': {'soc': CAT('Pogroms, typhus and famine are named, but no share of the people lost is recorded (G9.2 reading 6).', '写明屠犹、斑疹伤寒与饥荒，然未见人口损失比例（G9.2读法六）。')},
 # ---- North Africa
 'P01086-01': {'econ': EVD('6th', '; cotton hit by the Depression', '；棉花受萧条打击')},
 'P01086-04': {'econ': EVD('11th', '; the wartime boom and inflation', '；战时繁荣与通胀'),
               'mil': OVR('Italy and Germany invaded the western desert to El Alamein (1940-1942), held off by the British army (§4.2 D: invader named).', '意德入侵西部沙漠直抵阿拉曼（1940—1942年），为英军所阻（§4.2 D：写明侵略者）。')},
 # ---- Northern Europe
 'P01080-01': {'mil': MILC('No armed forces and no protector keeping its land; perpetual neutrality (S427 D5).', '无武装力量，亦无保其领土之庇护者；永久中立（S427 D5）。')},
 # ---- South America
 'P00959-11': {'soc': SVD('18th', '; the labour laws of 1924 are a reform', '；1924年劳工法属改革')},
 'P00959-12': {'soc': SVD('20th', ', at the line', '，恰在线上')},
 'P00959-13': {'tech': ADOPT('Public works built with received techniques and used as elsewhere (G3.1).', '以传入之技术修建之公共工程，使用如他处（G3.1）。')},
 'P00975-12': {'soc': SVD('19th', '', '')},
 'P00975-13': {'soc': SVD('15th', '; the labour code (1938) is a reform', '；劳工法（1938年）属改革')},
 'P00975-14': {'mil': OVR('Peru overran El Oro (1941) and took the Amazon lands at Rio de Janeiro (1942) (§4.2 D: invader named).', '秘鲁攻占埃尔奥罗（1941年），并于里约取亚马孙之地（1942年）（§4.2 D：写明侵略者）。')},
 'P00989-15': {'econ': UPM('The tin boom of Patiño; income per head 26th pct (V-Dem): one export in the middle.', '帕蒂尼奥之锡繁荣；人均收入第26百分位（V-Dem）：中游之单一出口。'),
               'tech': ADOPT('The railway network was built with foreign capital and engineers and used as elsewhere (G3.1).', '铁路网以外国资本与工程师修建，使用如他处（G3.1）。'),
               'soc': SVD('16th', '; haciendas expanded over Indian lands', '；庄园侵占印第安人土地')},
 'P00989-17': {'econ': ('C', 'Depression and war; income per head 24th pct (V-Dem), above the bottom fifth (S432 D11); no breakdown measured.', '萧条与战争；人均收入第24百分位（V-Dem），在末五分之一之上；未见可计之崩坏。', 'D11', 'row')},
 'P00989-19': {'soc': SVD('8th', '; the Catavi massacre (1942)', '；卡塔维屠杀（1942年）')},
 'P01022-11': {'econ': UPE('Recovery, the Roca-Runciman pact and the central bank (1935); income per head 79th pct (V-Dem).', '复苏、罗卡—朗西曼协定与中央银行（1935年）；人均收入第79百分位（V-Dem）。'),
               'soc': SCH('Free compulsory schooling (Law 1420); life expectancy 71st pct (V-Dem) (G9.3).', '免费义务教育（1420号法）；预期寿命第71百分位（V-Dem）（G9.3）。')},
 'P01022-12': {'econ': UPE('Wartime exports and a state industrial plan; income per head 85th pct (V-Dem).', '战时出口与国家工业计划；人均收入第85百分位（V-Dem）。')},
 # ---- Southern Europe
 'P00870-14': {'mil': ('C', 'Its offensives failed in Greece, Africa and Russia, but its own land was not overrun before Sicily (1943), at the end (S427 D5).', '其攻势于希腊、非洲与俄国失败，然本土至末年西西里（1943年）前未遭侵夺（S427 D5）。', 'D1', 'fail')},
 'P00870-15': {'mil': OVR('Germany occupied the north and the Allies fought up the peninsula (1943-1945) (§4.2 D: invaders named).', '德国占据北部，盟军沿半岛北进（1943—1945年）（§4.2 D：写明侵略者）。')},
 'P00979-03': {'econ': BRK('The Balkan wars and the Allied blockade (1916): output per head fell by about a quarter in 1912-1916 (V-Dem).', '巴尔干战争与协约国封锁（1916年）：1912—1916年人均产出降约四分之一（V-Dem）。'),
               'soc': CAT('War, flight and the refugees of 1922 are named, but no share of the people lost in its own lands is recorded (G9.2).', '写明战争、逃亡与1922年难民，然其本土未见人口损失比例（G9.2）。')},
 'P00979-11': {'econ': NOB('Defeat and 1.2 million refugees to absorb are named, but no breakdown of output is recorded (§4.1).', '写明战败与安置一百二十万难民，然未见产出崩坏（§4.1）。'),
               'mil': ('C', 'The army defeated in Anatolia was reorganised on the Evros; no invasion of its own land (S427 D5).', '败于安纳托利亚之军于埃夫罗斯河重整；本土未遭入侵（S427 D5）。', 'D1', 'fail'),
               'soc': CAT('Refugee camps, epidemics and executions are named, but no share of the people lost is recorded (G9.2 reading 6).', '写明难民营、疫病与处决，然未见人口损失比例（G9.2读法六）。')},
 'P01027-08': {'mil': OVR('Germany, Austria-Hungary and Bulgaria overran two-thirds of the kingdom (1916), with Bucharest (§4.2 D: invaders named).', '德、奥匈与保加利亚攻占王国三分之二（1916年），含布加勒斯特（§4.2 D：写明侵略者）。')},
 'P01027-09': {'econ': EVD('7th', '; rearmament and German trade', '；重整军备与对德贸易'),
               'mil': ENDM('It gave up Bessarabia, northern Transylvania and southern Dobruja under ultimatums (1940), at the end (G4.1).', '至末年在最后通牒下让出比萨拉比亚、北特兰西瓦尼亚与南多布罗加（1940年）（G4.1）。')},
 'P01040-04': {'mil': MILC('Neuilly limited the army; no war or occupation inside the phase (S427 D5).', '纳伊条约限其军队；本阶段无战事亦无占领（S427 D5）。')},
 'P01059-05': {'econ': FISC("Salazar's balanced budgets and surpluses from 1928; income per head 47th pct (V-Dem).", '萨拉查自1928年之平衡预算与盈余；人均收入第47百分位（V-Dem）。')},
 'P01079-05': {'econ': EVD('11th', '; recovery through German trade', '；借对德贸易复苏'),
               'mil': ENDM('It collapsed in eleven days before Germany (1941), at the phase\'s end (G4.1).', '至阶段末十一日内败于德国（1941年）（G4.1）。')},
 'P01090-02': {'soc': ('C', 'About 1.2 million refugees, a fifth of the people, in camps: displacement, with no toll of a tenth recorded (G9.2).', '约一百二十万难民（人口五分之一）居营地：属流离，未见十分之一之死亡（G9.2）。', 'D9', 'warC')},
 'P01099-02': {'cult': ('B', "The Republic's war posters and Miguel Hernández's war verse; Guernica was painted in Paris (G3).", '共和国之战争海报与米格尔·埃尔南德斯之战争诗；《格尔尼卡》成于巴黎（G3）。', 'D3', 'once2')},
 'P01106-04': {'mil': CIV('The victory was in a civil war, read under Governance (G3.1), won with German and Italian aid.', '胜利在内战，于治理中判读（G3.1），赖德意援助而胜。')},
 'P01112-04': {'mil': OVR('Germany occupied most of the country until the Partisans and the Red Army took Belgrade (1944) (§4.2 D: invader named).', '德国占据大部国土，至游击队与红军取贝尔格莱德（1944年）（§4.2 D：写明侵略者）。')},
 'P02222-01': {'mil': PAT('Kept by German and Italian occupation troops against the Partisans (§4.2 D: patron named).', '赖德意占领军抵御游击队（§4.2 D：写明保护者）。'),
               'soc': ('D', 'The Ustaša killed 330,000-390,000 Serbs, 32,000 Jews and 26,000 Roma of 6.3 million in 1941-1945, and the war went on (G9.2).', '1941—1945年乌斯塔沙于六百三十万人中杀塞族三十三万至三十九万、犹太人与罗姆人近六万。', 'D9', 'ndhD')},
 # ---- West Asia
 'P00621-16': {'soc': CAT('War, refugees and famine are named, but no share of the rump empire\'s people lost is recorded (G9.2 reading 6).', '写明战争、难民与饥荒，然未见残余帝国之人口损失比例（G9.2读法六）。')},
 'P00903-10': {'soc': ('D', 'The famine of 1917-1919 killed about 2 million of some 11 million (Majd\'s higher toll disputed); life expectancy 2nd pct (G9.2).', '1917—1919年饥荒于约一千一百万人中致约二百万死（更高之估计有争议）；预期寿命第2百分位。', 'D9', 'iranF')},
 'P01015-06': {'econ': EVD('20th', ', at the line; debts and British loans', '，恰在线上；债务与英国贷款')},
 'P01070-01': {'econ': ONE('C', "Baku's oil, one resource, was cut off from its Russian market and its output fell in the war (S416 D5).", '巴库之石油为单一资源，与俄国市场断绝，战时产量下降（S416 D5）。'),
               'cult': UNIC('Baku State University (1919) and the press: the common provision of its age.', '巴库国立大学（1919年）与报刊：当世通行之设施。')},
 'P01071-01': {'cult': CULC,
               'soc': ('D', 'Famine and typhus killed nearly 200,000 in 1918-1919, about a fifth of the republic (Hovannisian) (G9.2).', '1918—1919年饥荒与斑疹伤寒致近二十万人死亡，约占共和国五分之一（霍万尼西安）（G9.2）。', 'D9', 'arm2D')},
 'P01072-01': {'cult': UNIC('Tbilisi State University (1918): a new national university, the common provision of its age.', '第比利斯国立大学（1918年）：新设之国立大学，当世通行之设施。')},
 'P01081-01': {'tech': ('C', 'Isolation kept out machines, but terrace farming, coffee and firearms were the ordinary toolkit of Arabia (G1, G10).', '闭关拒机器，然梯田农耕、咖啡与火器为阿拉伯通行技术（G1、G10）。', 'D4', 'infra'),
               'soc': SVD('7th', '', '')},
 'P01415-01': {'soc': CAT('War, deportations and refugees are named, but no share of its people lost is recorded (G9.2 reading 6).', '写明战争、驱逐与难民，然未见其人口损失比例（G9.2读法六）。')},
 # ---- Western Europe
 'P01085-02': {'soc': SCH('Compulsory schooling (1926) and the old-age pension; life expectancy 77th pct (V-Dem) (G9.3).', '义务教育（1926年）与养老金；预期寿命第77百分位（V-Dem）（G9.3）。')},
}
REST_CELLS['P01071-01']['cult'] = ('C', CULC[0], CULC[1], 'D3', 'lab')
REST_CELLS = {k: v for k, v in REST_CELLS.items() if v}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
_SR = {}
for _sid in ('P00927-16', 'P00986-12', 'P00986-13', 'P00986-14', 'P00990-13', 'P00990-14', 'P00995-09', 'P00995-10', 'P00995-11', 'P01051-04', 'P01051-05',
             'P01052-01', 'P01075-03', 'P01083-01', 'P01062-05', 'P01092-04', 'P01092-05', 'P01068-03', 'P01076-05', 'P01077-05', 'P01078-01', 'P01078-02',
             'P01086-01', 'P01086-04', 'P00959-11', 'P00959-12', 'P00975-12', 'P00975-13', 'P00989-15', 'P00989-17', 'P00989-19', 'P01022-11', 'P01022-12',
             'P00979-03', 'P01027-09', 'P01059-05', 'P01079-05', 'P01015-06', 'P01081-01', 'P01085-02'):
    _SR[_sid] = VD
_SR['P00999-20'] = VD + ('mexico_revolution_losses',)
_SR['P00602-23'] = VD + ('ethiopia_slavery_1930s',)
_SR['P01063-01'] = ('tibet_serfdom',)
_SR['P01063-02'] = ('tibet_serfdom',)
_SR['P02222-01'] = ('ndh_genocide',)
_SR['P00903-10'] = VD + ('persian_famine_1917',)
_SR['P01071-01'] = ('armenia_famine_1919',)
_SR['P01027-08'] = ('romania_ww1_losses',)
for _sid, _s in _SR.items():
    t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], t[3], _s)


# ================================================================ APPLY
for sid, cit, url, note in SOURCES:
    d.add_source(sid, cit, url, TODAY, note)


def rule(tests, sid=''):
    t = tests.split(); tot = sum({'+': 1, '0': 0, '-': -1}[c] for c in t); weak = t.count('-')
    if sid in NAMEONLY: return 'D', tot
    if tot >= 4 and weak == 0: return ('S' if sid in GOVS else 'A'), tot
    if tot >= 2 and t[0] != '-': return 'B', tot
    if t[0] == '-' and tot <= -2: return 'D', tot
    return 'C', tot


# ---------------- D8: Long phase notes where missing (no datable turning point)
PH = {p['phase_id']: p for p in d.t['phases']}
for sid, (ne, nz) in LONGNOTE.items():
    p = PH[sid]
    assert not p['note_en'].startswith('Long phase'), sid
    d.set_phase(sid, source='enwiki', reason=f'"Long phase:" note (G4.6; {SES} D8 a)', note_en=ne + p['note_en'], note_zh=nz + p['note_zh'])

# The sixth session of M1f (era E10) = phases with their mid-year from 1914 up to, not including, 1945
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 1914 <= (int(p["start"]) + int(p["end"])) / 2 < 1945
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1', '4.2', '4.3', '4.4', '4.5'))
assert len(SCOPE) == 206, len(SCOPE)
assert len(FIRST) == 101 or PROBE, len(FIRST)
FS = {r['phase_id'] for r in __import__('csv').DictReader(open(os.path.join('..', 'notes', 'review', 'S427-M1f-first-set.csv'), encoding='utf-8-sig')) if r['first_set'] == 'True'}
assert PROBE or set(FIRST) == (FS & set(SCOPE)), (sorted(set(FIRST) - FS), sorted((FS & set(SCOPE)) - set(FIRST)))
assert PROBE or RUNGS <= set(FIRST)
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
    zh_parts = [f'{SES} {PART}（评分标准{RUBRIC}）：' + (RUNGTXT_ZH if first else
                '按规则处理（无A、S，不在前三十，无标签问题）：治理依五项检验，措辞改为世界参照；余项维持。')]
    if sid in RUNGS:
        en_parts.append(f'Ladder rung of {ERA}, read to the ladder ({RUNGD} a); the ladder is closed at the M1f close.'); zh_parts.append(f'{ERA}阶梯之一级，依阶梯判读（{RUNGD} a）；阶梯于M1f收尾时定稿。')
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
            en_parts.append(f'{DN[dim][0]} C kept, line re-worded (D14 a): {RS["reg"][0]}')
            zh_parts.append(f'{DN[dim][1]}C维持，理由改写（D14 a）：{RS["reg"][1]}')
            log.append((sid, dim, 'C', 'C', 'D14', 'rule'))
    a = old['gov']
    dn = 'D5' if first else 'D15'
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
        if sid in GOVNOTE:
            en_parts.append(f'Governance reading ({dn} a): {GOVNOTE[sid][0]}'); zh_parts.append(f'治理判读（{dn} a）：{GOVNOTE[sid][1]}')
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


