"""S408 — Stage M1d-7: re-grade of the phases with their mid-year from 1150 up to, not including, 1225 (ladder era
E05, third session) under rubric v4.1.

Scope (roadmap Stage M1, M1d; S401 D0-D4 a). 269 phases have their mid-year from 1150 to 1224, none on 4.x and no
anchor among them, so 269 rows are rewritten. First set, all six dimensions read: 89 phases (S401 list), three of them
ladder rungs (Southern Song 1162-1234, the Almohads 1163-1213, Cambodia 1177-1218). The other 180 follow by rule.
Every touched row records rubric 4.1 and a note naming the session, the Governance tests and the G8.3 result, each
changed or re-worded cell with its decision and reason, and the source keys (Xuhui's standing instruction, S379).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S408-M1d7-1150-1224.md):
  D1  Military, the A test: the Mongol Empire 1206-1227 A->S (Zhongdu to Khwarazm and the Kalka); A kept for the
      Ghurids 1163-1206 and Saladin; A->B for first among neighbours (Khwarazm under Tekish, Denmark, Castile, Aragon,
      Milan, Georgia, Rum, the Hoysalas, Nur al-Din, France under Philip II, the Almohads 1147-1163).
  D2  Economy: A kept for Southern Song; A->B for Kilwa, Norman Sicily, Flanders (2), Champagne; D->C without a breakdown.
  D3  Culture: A kept for Southern Song, the Almohad rung and France under Philip II; A->B for one court, work or
      monument group or forms read within their own land.
  D4  Technology: buildings, fortresses and received crafts B->C; al-Jazari A->B (the B row); Lalibela A->C.
  D5  Governance, first set: every line in the five-test form, grade by G8.3.
  D6  Social welfare: B needs a livelihood fact; the Latin states' D->C; Jerusalem 1187-1192 D kept.
  D7  The rungs: Southern Song (A C A A A B), the Almohads (B B A B B B), Cambodia (B B B B B B), to the ladder.
  D8  Long phases: no split; a "Long phase:" note for the Tu'i Tonga 950-1470.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (180 phases).
  D11 Versions and what waits (documents only).
Run from the repo root:  python changes/S408_M1d7_1150_1224.py   then  python scripts/validate.py
"""

import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S408'
PART = 'M1d-7'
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

# ================================================================ FIRST SET (89 phases)
TEMPLE = ('C', 'Stone temples are counted under Culture (G3.1): the ordinary toolkit of its age.', '石构神庙计入文化（G3.1）：当世通行技术。', 'D4', 'g31')
LATSOC = ('C', 'No famine or death toll of about a tenth recorded; rule over other faiths is not a livelihood fact (G9).', '未见饥荒或约十分之一人口死亡；统治异教人口非生计事实（G9）。', 'D6', 'other')
LATGOV = ('0 0 0 0 0', 'Tests ordinary on balance: a prince ruling through barons with castles of their own and the Italian quarters.',
          '五项大体一般：君主经由自有城堡之男爵与意大利商区施治。')
ANDT = ('C', 'Andalusi building, paper and crafts were received forms (G3.1): the ordinary toolkit of its age.', '安达卢斯营建、造纸与工艺皆承自既有（G3.1）：当世通行技术。', 'D4', 'adopt')
SICS = ('C', 'Toleration of Muslims, Greeks and Jews is not a livelihood fact; none above the ordinary recorded (G9.3).', '宽容穆斯林、希腊人与犹太人非生计事实；未见高于一般者（G9.3）。', 'D6', 'liv')
IRANADOPT = ('C', 'Qanats, dams and paper were inherited (G3.1): the ordinary toolkit of its age.', '坎儿井、堤坝与造纸皆承自前代（G3.1）：当世通行技术。', 'D4', 'adopt')
LUR = ('C', 'Herding and farming in the Lur highlands; no breakdown or famine recorded: an ordinary pastoral economy.', '卢尔山地之畜牧与农耕；未见崩坏或饥荒：一般游牧经济。', 'D2', 'def')
FEUD = ('Tests ordinary on balance: hereditary kings with feudatory chiefs; no revolt or succession war recorded.', '五项大体一般：世袭君主与封臣共治；未见叛乱或争位之战。')
HOUSE = lambda e, z: ('0 0 0 0 0', 'Tests ordinary on balance: ' + e, '五项大体一般：' + z)

# ---- Central Africa, Central Asia
P('P00301-05', '0 + 0 0 0', 'Administration: regular taxation of the farmers around Njimi; the other tests ordinary in a thin record: one strong test.',
  '行政：恩吉米周边农民常规纳税；余项于有限记载中皆属一般：仅一项为强。')
P('P00323-05', '0 0 0 + 0', "Succession: the brothers shared rule for forty years without war; India held by slave generals: one strong test.",
  '更替：兄弟共治四十年而无战事；印度由奴隶将领镇守：仅一项为强。', {
  'mil': ('A', 'Tarain (1192), north India to Bengal and Khorasan to Bistam: with Saladin and Khwarazm the strongest power of its years.', '塔赖因之战（1192年），北印度至孟加拉、呼罗珊至比斯塔姆：与萨拉丁、花剌子模并为当世最强。', 'D1', 'cmp'),
  'tech': ('C', 'The Minaret of Jam is a building, counted under Culture (G3.1): the ordinary toolkit of its age.', '贾姆宣礼塔属建筑，计入文化（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00336-05', '0 0 0 0 -', 'Integration weak: separate khans at Khotan; the Kashgar khans tributary to the Qara Khitai; the rest ordinary.',
  '整合为弱：和田另有可汗；喀什噶尔诸汗向西辽纳贡；余项一般。', {
  'mil': ('D', 'Tributary of the Qara Khitai, its revolt crushed (1204): it survived under a patron (§4.2 D).', '为西辽之附庸，起事被镇压（1204年）：依庇护者存续（§4.2 D）。', 'D1', 'patron')})
P('P00492-05', '0 0 0 - 0', 'Succession weak: Sultan Shah fought him for Khorasan until 1193; Qipchak troops are not a test; the rest ordinary.',
  '更替为弱：苏丹沙与之争夺呼罗珊至1193年；钦察兵不属检验；余项一般。', {
  'mil': ('B', 'Ended the Seljuks of Iraq (1194) and took western Iran, still tributary to the Qara Khitai: first among its neighbours.', '灭伊拉克塞尔柱（1194年），取伊朗西部，仍向西辽纳贡：称雄邻近。', 'D1', 'peer')})
# ---- Central Europe
P('P00338-04', '0 0 0 - -', 'Succession weak: the double election of 1198 and anti-kings after 1246; Integration weak: princes took regalian rights (1220, 1231).',
  '更替为弱：1198年双重选举与1246年后之对立国王；整合为弱：诸侯得王权（1220、1231年）。', {
  'cult': ('B', 'Minnesang and the Nibelungenlied, read within the German lands; not taken up across Europe like Paris or the troubadours.', '恋歌与《尼伯龙根之歌》，流行于德意志诸地；未如巴黎或游吟诗人为全欧所接受。', 'D3', 'local'),
  'tech': ('C', 'Mills, mines and town crafts spread as they did across Europe: the ordinary toolkit of its age.', '磨坊、矿冶与城镇工艺之传布同于欧洲各地：当世通行技术。', 'D4', 'adopt')})
P('P00367-08', '0 + 0 - +', "Administration: Béla III's chancery; Integration: Croatia held from 1102; Succession weak: Byzantine-backed rival kings (1162–1173).",
  '行政：贝拉三世文书院；整合：自1102年据克罗地亚；更替为弱：拜占庭扶立之对立王。')
P('P02042-02', '- 0 0 - -', "Order, Succession and Integration weak: Odonic's rising against Władysław III, the duchy partitioned and occupied by Silesia.",
  '秩序、更替与整合皆弱：奥东之子起兵反瓦迪斯瓦夫三世，公国遭分割并为西里西亚所占。')
P('P02044-02', '0 + 0 0 +', 'Administration: German-law towns and villages founded through locators with fixed rents; Integration: Kraków (1232) held with Silesia.',
  '行政：经招募人建德意志法城镇与村庄，地租定额；整合：克拉科夫（1232年）与西里西亚同治。', {
  'cult': ('C', "Trzebnica abbey and St Hedwig's foundations are the Church's (G3); no work of the court of note.", '特热布尼察修道院与圣海德薇之奉献属教会（G3）；宫廷无著名之作。', 'D3', 'g3'),
  'tech': ('C', 'German-law settlement is Governance, not technique (G3.1): the ordinary toolkit of its age.', '德意志法殖民属治理，非技术（G3.1）：当世通行技术。', 'D4', 'g31')})
# ---- East Africa
P('P00425-04', '0 0 0 0 0', 'Tests ordinary on balance: a sultan with governors in Sofala and the island towns; no revolt or broken succession recorded.',
  '五项大体一般：苏丹置总督于索法拉与诸岛城镇；未见叛乱或更替中断。', {
  'econ': ('B', 'Controlled the Sofala gold trade: the richest town of the Swahili coast on one resource, not with Cairo or Song.', '控制索法拉黄金贸易：凭单一资源为斯瓦希里海岸首富之城，未及开罗或宋。', 'D2', 'one'),
  'tech': ('C', 'Coral-stone building is counted under Culture and the dhow was the common ship of the ocean (G3.1).', '珊瑚石营建计入文化，三角帆船为印度洋通行之船（G3.1）。', 'D4', 'g31')})
P('P00527-04', '0 0 0 0 0', 'Tests ordinary on balance: royal land grants (1204, 1225) and a court at Roha; no revolt or succession war recorded.',
  '五项大体一般：王室赐地（1204、1225年）与罗哈之朝廷；未见叛乱或争位之战。', {
  'cult': ('B', 'The eleven rock-hewn churches of Roha: one monument group, built in phases and not copied beyond Ethiopia.', '罗哈之十一座岩凿教堂：一组建筑，分期营造，未为埃塞俄比亚以外所仿效。', 'D3', 'one'),
  'tech': ('C', 'Rock-hewn churches are monuments, counted under Culture; carving them was an older Ethiopian technique (G3.1).', '岩凿教堂属纪念建筑，计入文化；凿岩建堂为埃塞俄比亚旧有之技（G3.1）。', 'D4', 'g31')},
  srcs=('lalibela_met',))
# ---- East Asia
P('P00340-06', *HOUSE("the idiquts kept their army and rule, paying tribute through a Gurkhan's resident.", '亦都护保有军队与治权，经菊儿汗之驻官纳贡。'), {
  'econ': ('B', "Turfan's irrigated oases and the caravan trade between China and Transoxiana, under the Qara Khitai's tribute.", '吐鲁番灌溉绿洲与中原、河中间之商队贸易，向西辽纳贡。', 'D9', 'lab'),
  'cult': ('B', 'Old Uyghur Buddhist and Christian texts and the cave temples of Bezeklik in use.', '回鹘文佛教与基督教文献，柏孜克里克石窟仍在使用。', 'D9', 'lab')})
P('P00392-09', '0 + 0 - 0', 'Administration: the Kyojong Dogam ran the government; Succession weak: the Choe deposed kings (1197, 1211); revolts put down.',
  '行政：教定都监主政；更替为弱：崔氏废立国王（1197、1211年）；诸乱平定。')
P('P00472-02', '0 + + 0 0', "Law: the Tiansheng code; Administration: Renzong's schools and examinations (1147); Ren Dejing's bid to split the state put down (1170).",
  '法令：《天盛律令》；行政：仁宗兴学与科举（1147年）；任得敬分国之谋被平（1170年）。')
P('P00507-02', '+ + + 0 0', 'Order: peace from the Longxing treaty (1165) to 1206; Administration: the census of 1207; Law: the Taihe code (1201).',
  '秩序：隆兴和议（1165年）至1206年太平；行政：1207年户口；法令：《泰和律》（1201年）。', {
  'soc': ('B', 'Ever-normal granaries in the prefectures and a long peace in which the registered people grew to 53.5 million (1207).', '诸州设常平仓，长期太平中著籍人口增至五千三百五十万（1207年）。', 'D6', 'livup')})
P('P00519-02', '+ + + 0 +', "Order: only local revolts; Administration: examination bureaucracy and registers; Law: the code and its courts; Integration: Wu Xi's defection (1207) undone.",
  '秩序：仅有局部叛乱；行政：科举官僚与户籍；法令：律令与法庭；整合：吴曦叛降（1207年）旋即平定。', {
  'econ': ('A', "Paper huizi, Quanzhou's sea trade and the largest cities: the richest economy of 1200, ahead of Cairo and the Almohads.", '纸币会子、泉州海贸与最大城市：1200年世界最富经济体，胜于开罗与穆瓦希德。', 'D7', 'cmp'),
  'cult': ('A', "Zhu Xi's Neo-Confucian synthesis, taken up in Korea, Japan and Vietnam: with Paris and the Almohads a centre of its age.", '朱熹理学集大成，为朝鲜、日本、越南所接受：与巴黎、穆瓦希德并为当世中心。', 'D7', 'cmp'),
  'tech': ('A', 'Compass navigation, watertight bulkheads and gunpowder bombs and fire lances in war: ahead of every other state of its age.', '罗盘导航、水密隔舱与火药炸弹、火枪用于战事：领先于当世各国。', 'D7', 'rung'),
  'soc': ('B', "Community granaries on Zhu Xi's model (1168, adopted 1181) beside the state relief granaries across the empire.", '朱熹社仓之制（1168年，1181年推行）与官办赈济仓廪遍于全国。', 'D7', 'livup')},
  srcs=('song_tech_1200', 'song_community_granary'))
P('P00561-01', '+ + + 0 0', "Order: no revolt inside the realm; Administration: decimal units and the guard; Law: the jasaq and Shigi Qutuqu's register of judgements.",
  '秩序：境内无叛乱；行政：十进制编制与怯薛；法令：札撒与失吉忽秃忽之断事青册。', {
  'mil': ('S', 'From Zhongdu (1215) to Khwarazm (1219–1221) and the Kalka (1223): conquest across Asia into Europe, the decisive army of its world.', '破中都（1215年）、灭花剌子模（1219—1221年）、胜于迦勒迦河（1223年）：征服横跨亚欧。', 'D1', 'stest'),
  'soc': ('C', 'Herding livelihoods as before; the massacres were of enemies outside its own lands, counted under Military (G9.2).', '牧业生计如旧；屠城所及为境外之敌，计入军事（G9.2）。', 'D6', 'livd')},
  srcs=('kalka_1223',))
P('P01534-02', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): Ziqi is known from Song and Dali records only.',
  '证据有限；五项无从判读（G5）：自杞仅见于宋与大理之记载。', {
  'soc': ('C', 'The Mongol massacre came with the conquest that ended it (1259); no famine or death toll inside the phase before (G4.1).', '蒙古屠戮在亡国之征服（1259年）；此前未见饥荒或大量死亡（G4.1）。', 'D6', 'most')})
# ---- East Europe
P('P00463-05', '0 0 0 + 0', 'Succession: the Olgovichi passed the seat by seniority without war; the other tests ordinary: one strong test.',
  '更替：奥列格系依长幼传位而无战事；余项一般：仅一项为强。', {
  'econ': ('B', 'Trade with the Cumans to the south and with Kiev, through a land of many towns.', '与南方库曼人及基辅通商，境内城镇众多。', 'D9', 'reg'),
  'cult': ('B', "The Lay of Igor's Campaign: one work, read within Rus' (A test, 3).", '《伊戈尔远征记》：一部作品，流传限于罗斯（A的检验第3项）。', 'D3', 'one')})
P('P00516-05', '0 0 0 - 0', "Succession weak: Andrei's murder (1174) opened a two-year war among his kin; curbing the boyars is not a test.",
  '更替为弱：安德烈遇弑（1174年）引发宗室两年之战；抑制贵族不属检验。', {
  'cult': ('B', "The Dormition Cathedral, the Golden Gates and the Intercession on the Nerl: one monument group within Rus'.", '圣母安息大教堂、金门与涅尔河畔圣母代祷教堂：罗斯境内之一组建筑。', 'D3', 'one')})
P('P00516-06', *HOUSE("Ryazan and Murom were dependants, who do not count (G8.1); no war inside the principality recorded.", '梁赞与穆罗姆为附庸，不计入检验（G8.1）；公国境内未见战事。'), {
  'cult': ('B', "St Demetrius Cathedral and the Vladimir chronicle: forms read within Rus' (A test, 2).", '圣德米特里大教堂与弗拉基米尔编年史：影响限于罗斯（A的检验第2项）。', 'D3', 'local')})
P('P00525-04', '0 0 0 - 0', 'Succession weak: princes invited and expelled in turn; the famine of 1230 is Social welfare, not a test.',
  '更替为弱：王公迭相延请与驱逐；1230年饥荒属民生，不属检验。')
P('P02004-03', '0 0 0 0 0', "Limited evidence; no test can be read (G5): the emirs' names are uncertain.", "证据有限；五项无从判读（G5）：诸埃米尔之名不详。")
# ---- North Africa
P('P00385-09', '- 0 0 - -', 'Order, Succession and Integration weak: vizier wars, murdered caliphs and Crusader and Zengid armies in Egypt (1163–1169).',
  '秩序、更替与整合皆弱：维齐尔之争、哈里发遇弑及十字军与赞吉军入埃及（1163—1169年）。', {
  'tech': ('C', 'Nile irrigation, glass, textiles and paper were inherited from earlier Egypt (G3.1): the ordinary toolkit of its age.', '尼罗河灌溉、玻璃、织物与造纸承自前代埃及（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P00513-02', '0 + 0 + 0', 'Administration: the talaba and the land survey; Succession: three caliphs in turn by designation; the Banu Ghaniya held Ifriqiya: Integration ordinary.',
  '行政：塔拉巴与土地丈量；更替：三位哈里发依指定相继；巴努加尼亚据伊夫里基亚：整合一般。', {
  'econ': ('B', 'Trade with Genoa and Pisa and the Almohad dinar: richest of North Africa, below Song and Egypt.', '与热那亚、比萨通商并铸穆瓦希德第纳尔：北非首富，未及宋与埃及。', 'D7', 'rung'),
  'mil': ('B', 'Alarcos (1195) won and the Banu Ghaniya held off; Las Navas (1212) lost: first among its neighbours.', '阿拉科斯之战（1195年）获胜，抵御巴努加尼亚；托洛萨会战（1212年）失利：称雄邻近。', 'D7', 'rung'),
  'cult': ('A', 'Ibn Rushd, read in Latin at Paris and Oxford, and the Giralda and Kutubiyya: a centre beside Song and Paris.', '伊本·鲁世德之著作以拉丁文行于巴黎与牛津，并有吉拉尔达塔与库图比亚：与宋、巴黎并为中心。', 'D7', 'cmp'),
  'tech': ('B', "Al-Bitruji's astronomy at Seville, later read in Latin; the buildings are counted under Culture (G3.1).", '比特鲁吉于塞维利亚之天文学，后译为拉丁文；建筑计入文化（G3.1）。', 'D7', 'rung'),
  'soc': ('B', "Al-Mansur's hospital at Marrakesh with physicians and stipends for the sick (al-Marrakushi): one foundation.", '曼苏尔于马拉喀什所建医院，设医师并给病者口粮（马拉库希所记）：一处设施而已。', 'D7', 'livup')},
  srcs=('marrakesh_bimaristan',))
P('P00513-05', '0 + 0 0 0', 'Administration: the survey of North Africa (1159) and a trained Almohad elite; risings at Sale and Ceuta put down: one strong test.',
  '行政：北非土地丈量（1159年）与受训之穆瓦希德精英；萨累与休达之乱平定：仅一项为强。', {
  'mil': ('B', 'Conquered Morocco, al-Andalus and Ifriqiya to Tripoli: the leading power of the western Mediterranean, below the era\'s best.', '征服摩洛哥、安达卢斯与伊夫里基亚至的黎波里：西地中海首强，未及当世最强。', 'D1', 'peer'),
  'tech': ANDT})
P('P00513-06', '- 0 0 - -', 'Order, Succession and Integration weak: rival caliphs from 1224, al-Andalus lost and the Hafsids breaking away.',
  '秩序、更替与整合皆弱：1224年起哈里发并立，失安达卢斯，哈夫斯离析。', {
  'cult': ('C', 'Almohad learning in decline; no work of the phase itself of note (G4.3).', '穆瓦希德学术衰落；本期无著名之作（G4.3）。', 'D3', 'decl'),
  'tech': ANDT})
# ---- North Europe
P('P00401-05', '0 - + 0 0', "Law: the laws written down (1117–1118) and the Althing's courts; Administration weak: no executive or revenue.",
  '法令：法律成文（1117—1118年）与阿尔庭之法庭；行政为弱：无执行机构与财政。', {
  'econ': ('C', 'Farming and herding with imports by Norwegian ships; no breakdown recorded: an ordinary pastoral economy.', '农牧兼营，以挪威船只输入物资；未见崩坏：一般游牧经济。', 'D2', 'def'),
  'mil': ('C', 'No army, yet never overrun or made tributary in these years.', '无军队，然此期未遭侵夺亦未纳贡。', 'D1', 'noD'),
  'cult': ('B', 'Íslendingabók, the First Grammatical Treatise and early sagas; the great sagas were written after 1220 (G4.2).', '《冰岛人之书》、《第一语法论》与早期萨迦；伟大萨迦成于1220年后（G4.2）。', 'D3', 'g42')})
P('P00409-17', '0 + + + 0', "Law: the provincial laws and the Jutland Code (1241); Administration: King Valdemar's Census Book (1231); Succession: three kings in turn without war.",
  '法令：各省法律与《日德兰法典》（1241年）；行政：土地册（1231年）；更替：三王相继无战事。', {
  'mil': ('B', 'Rügen (1168), Holstein and Estonia (1219) won; Bornhöved (1227) lost most of it: first among its neighbours.', '取吕根（1168年）、荷尔斯泰因与爱沙尼亚（1219年）；博恩赫沃德（1227年）后尽失：称雄邻近。', 'D1', 'peer')})
# ---- South Asia
P('P00249-03', '0 0 0 0 0', *FEUD)
P('P00334-06', '0 0 0 0 0', *FEUD, {'tech': TEMPLE})
P('P00342-10', '0 + 0 0 -', 'Administration: royal officials and temple records continued; Integration weak: Gangavāḍi lost and local chiefs rising.',
  '行政：王室官员与神庙簿册如旧；整合为弱：失甘伽瓦迪，地方首领坐大。', {
  'econ': ('B', 'Kaveri rice, temple endowments and merchant guilds trading overseas, still above the ordinary of its age.', '高韦里稻作、神庙捐产与商人行会之海外贸易，仍高于当世一般。', 'D9', 'lab'),
  'cult': ('B', 'The Periya Purāṇam and the Darasuram temple: works read within the Tamil country (A test, 2).', '《大往世书》与达拉苏拉姆神庙：影响限于泰米尔地区（A的检验第2项）。', 'D3', 'local'),
  'tech': TEMPLE,
  'soc': ('C', 'Temples and guilds are institutions, not a livelihood fact; none above the ordinary recorded (G9.3).', '神庙与行会属制度，非生计事实；未见高于一般者（G9.3）。', 'D6', 'liv')})
P('P00342-11', '0 0 0 0 -', 'Integration weak: the feudatory chiefs grew powerful; royal administration ordinary otherwise.',
  '整合为弱：封臣首领坐大；王室行政余项一般。', {
  'econ': ('B', 'Kaveri rice and temple endowments, with the merchant guilds still trading overseas.', '高韦里稻作与神庙捐产，商人行会仍经营海外贸易。', 'D9', 'lab'),
  'tech': TEMPLE})
P('P00417-04', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): known from royal grants and temple inscriptions.',
  '证据有限；五项无从判读（G5）：仅见于王室赐田与神庙铭文。', {
  'mil': ('B', 'Soratur (c. 1192) won and the Chola king restored; the north lost to Siṃhaṇa II: first among its neighbours.', '索拉图尔之战（约1192年）获胜，扶立朱罗王；北境失于辛哈纳二世：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', 'Janna, Rudrabhaṭṭa and the Amṛteśvara temple: Kannada works read within their own land (A test, 2).', '詹纳、鲁德拉巴塔与阿姆利特什瓦拉神庙：卡纳达语作品影响限于本土（A的检验第2项）。', 'D3', 'local'),
  'tech': TEMPLE})
P('P00424-03', '0 0 0 0 -', 'Integration weak: Vengi lost and the Kalachuris held Kalyāṇī (1157–1184) while the king sat at Banavasi.',
  '整合为弱：失文吉，迦拉丘里据卡利亚尼（1157—1184年），国王居巴纳瓦西。', {
  'econ': ('C', 'Temples endowed under the feudatories while Kalyāṇī was lost (1157): no fact above the ordinary (G4.3).', '卡利亚尼失陷（1157年）之际神庙由封臣供养：无高于一般之事实（G4.3）。', 'D2', 'decl'),
  'tech': TEMPLE})
P('P00488-04', '0 0 0 0 +', 'Integration: all Bengal held under one king; the other tests ordinary: one strong test.',
  '整合：全孟加拉统于一王；余项一般：仅一项为强。', {
  'cult': ('B', "Jayadeva's Gītagovinda, later sung across India, and Ballālasena's treatises: one court's works (A test, 3).", '胜天之《牧童歌》后传唱全印度，并有巴拉拉森纳之论著：一廷之作（A的检验第3项）。', 'D3', 'one')})
P('P00494-11', *HOUSE("the king ruled as Jagannātha's deputy through feudatories; no revolt or succession war recorded.", '国王以札格纳特代理人之名经封臣施治；未见叛乱或争位之战。'), {
  'econ': ('C', "Odisha's rice and temple endowments; no fact above the ordinary is recorded (§4.1).", '奥里萨稻作与神庙捐产；未见高于一般之事实（§4.1）。', 'D2', 'row'),
  'tech': TEMPLE})
P('P01374-06', '0 0 0 0 -', "Integration weak: the Vaghela generals ruled in the king's name; Aibak's sack (1197) is war, not a test.",
  '整合为弱：瓦格拉将领以王之名施治；艾巴克劫掠（1197年）属战事，不属检验。', {'tech': TEMPLE})
P('P01375-03', *HOUSE('a feudatory hierarchy and land grants are the era\'s ordinary state; no revolt recorded.', '封臣等级与赐田为当世一般之制；未见叛乱。'), {
  'econ': ('C', 'Varanasi and the middle Ganges plain: no fact above the ordinary is recorded (§4.1).', '瓦拉纳西与恒河中游平原：未见高于一般之事实（§4.1）。', 'D2', 'row')})
# ---- South Europe
P('P00297-10', '+ 0 0 + 0', 'Succession: the Great Council elected each doge (1172, 1178, 1192); Order: no rising in the city.',
  '更替：大议会选举历任总督（1172、1178、1192年）；秩序：城中无乱。', {
  'cult': ('C', "The Peace of Venice (1177) is diplomacy (G3.1); San Marco's mosaics continued in the received Byzantine manner.", '威尼斯和约（1177年）属外交（G3.1）；圣马可镶嵌画沿袭拜占庭旧式。', 'D3', 'g31'),
  'tech': ('C', 'The Arsenal and its galleys are counted under Military (G3.1): the ordinary toolkit of its age.', '兵工厂及其桨帆船计入军事（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00486-02', '0 0 0 0 +', 'Integration: frontier towns settled under fueros (Cuenca, 1177); the Lara–Castro feud in the minority did not break the realm.',
  '整合：边境城镇依特许法殖民（昆卡，1177年）；幼主时拉拉与卡斯特罗之争未致国裂。', {
  'mil': ('B', 'Las Navas (1212), won with Aragon and Navarre, after Alarcos (1195) was lost: first among its neighbours.', '与阿拉贡、纳瓦拉共胜于托洛萨会战（1212年），此前阿拉科斯之战（1195年）失利：称雄邻近。', 'D1', 'peer'),
  'tech': ('B', "Gerard of Cremona's translations of Arabic science at Toledo (to 1187): learning above the ordinary of its age.", '克雷莫纳的杰拉德于托莱多译阿拉伯科学（至1187年）：学术高于当世一般。', 'D9', 'lab')})
P('P00502-15', *HOUSE('an annual foreign podestà kept order among feuding noble houses.', '每年外聘之执政官维持互斗贵族间之秩序。'), {
  'tech': ('C', 'Galley fleets are Military and the portolan charts came later (G3.1, G4.2): the ordinary toolkit of its age.', '桨帆船队属军事，波特兰海图出现较晚（G3.1、G4.2）：当世通行技术。', 'D4', 'g31')})
P('P00509-05', '- 0 0 0 0', 'Order weak: the Buondelmonti feud (1216) and the Ghibelline expulsions (1248); the podestà rotated by rule.',
  '秩序为弱：布翁德尔蒙蒂之仇（1216年）与吉伯林派之驱逐（1248年）；执政官依制轮替。')
P('P00521-01', '0 + + 0 +', 'Administration: the dīwān and its registers; Law: the Assizes of Ariano; Integration: Latins, Greeks and Muslims under one crown.',
  '行政：迪万及其簿册；法令：《阿里亚诺法令》；整合：拉丁人、希腊人与穆斯林同奉一王。', {
  'econ': ('B', "Palermo's trade, silk and the royal monopolies: rich, but below Constantinople, Cairo and Song.", '巴勒莫贸易、丝绸与王室专营：富庶，然未及君士坦丁堡、开罗与宋。', 'D2', 'ladE5'),
  'cult': ('B', "The Palatine Chapel, Cefalù and Monreale: one realm's monument group, not taken up abroad (A test, 2).", '帕拉蒂纳礼拜堂、切法卢与蒙雷阿莱：一国之建筑群，未为他邦所接受（A的检验第2项）。', 'D3', 'local'),
  'tech': ('B', "Al-Idrisi's world map and geography for Roger II (1154): science above the ordinary of its age.", '伊德里西为罗杰二世所作世界地图与地理书（1154年）：科学高于当世一般。', 'D9', 'lab'),
  'soc': SICS})
P('P00521-02', '0 + + 0 0', 'Administration: justiciars and salaried officials trained at Naples (1224); Law: the Constitutions of Melfi (1231); anarchy in the minority.',
  '行政：政法官与那不勒斯（1224年）所育之受俸官员；法令：《梅尔菲宪章》（1231年）；幼主时动乱。', {
  'cult': ('B', "The Sicilian School of poetry flourished from about 1230, late in the phase (G4.1); Frederick's court one centre.", '西西里诗派约自1230年兴起，已在阶段后期（G4.1）；腓特烈之廷为一中心。', 'D3', 'most'),
  'tech': ('B', "Frederick II's De arte venandi cum avibus, an empirical study of birds; Castel del Monte is counted under Culture.", '腓特烈二世《鹰猎之术》，以观察研究鸟类；蒙特城堡计入文化。', 'D9', 'lab')})
P('P00539-01', '0 0 + 0 +', 'Law: the Usatges and the Furs of Valencia (1261); Integration: Aragon, Catalonia and Valencia each kept its own institutions.',
  '法令：《巴塞罗那惯例》与《巴伦西亚法典》（1261年）；整合：阿拉贡、加泰罗尼亚与巴伦西亚各存其制。', {
  'mil': ('B', 'Took Majorca (1229–1231) and Valencia (1238); Muret (1213) lost: first among its neighbours.', '取马略卡（1229—1231年）与巴伦西亚（1238年）；米雷之战（1213年）失利：称雄邻近。', 'D1', 'peer')})
P('P00685-06', *HOUSE("consuls, then podestà, with the Credenza of Sant'Ambrogio (1198) beside the nobles.", '先为执政官，后为外聘执政官，圣安布罗斯会社（1198年）与贵族并立。'), {
  'mil': ('B', 'Led the Lombard League to Legnano (1176), one victory beside its allies; Cortenuova (1237) lost: first among its neighbours.', '率伦巴第同盟胜于莱尼亚诺（1176年），与盟友共得一胜；科尔泰诺瓦之战（1237年）失利：称雄邻近。', 'D1', 'one')})
# ---- Southeast Asia
P('P00327-12', '0 + 0 0 +', 'Administration: 102 hospitals and 121 rest houses supplied from royal stores; Integration: Phimai and the Menam basin held under royal officials.',
  '行政：一百零二所医院与一百二十一所驿舍由王室仓储供给；整合：披迈与湄南河流域由王室官员治理。', {
  'econ': ('B', 'Greater Angkor at its peak, 0.7–0.9 M people (Klassen 2021), with new reservoirs: below Song in trade and crafts.', '大吴哥鼎盛，人口七十万至九十万（Klassen 2021），新建水库：贸易与工艺未及宋。', 'D7', 'rung'),
  'mil': ('B', 'Expelled the Cham and ruled Champa (1190–1203): mastery over its neighbours, not the era\'s strongest.', '逐占婆军并统治占婆（1190—1203年）：称雄邻近，未及当世最强。', 'D7', 'rung'),
  'cult': ('B', 'The Bayon, Ta Prohm and Preah Khan: one king\'s monument programme, not taken up beyond the Khmer lands.', '巴戎寺、塔普伦寺与圣剑寺：一王之营建，未为高棉以外所接受。', 'D7', 'rung'),
  'tech': ('B', 'Laterite roads with corbelled stone bridges and the Jayatataka reservoir: engineering above the ordinary of its age.', '红土路、叠涩石桥与阇耶塔塔卡水库：工程高于当世一般。', 'D7', 'rung'),
  'soc': ('B', '102 hospitals and 121 rest houses founded by one king (the Ta Prohm and Preah Khan steles): one ruler\'s foundations.', '一王所建一百零二所医院与一百二十一所驿舍（塔普伦寺、圣剑寺碑）：一君之施设。', 'D7', 'rung')})
P('P00344-06', '0 + + 0 0', "Administration: Sithu II's palace guard and royal officials over the widest territory; Law: the Dhammathat codes.",
  '行政：悉都二世之宫廷禁卫与王室官员遍及最广之疆域；法令：《达摩沙他》法典。', {
  'cult': ('B', 'Sulamani and Gawdawpalin temples and Burmese letters: forms read within Burma (A test, 2).', '苏拉玛尼寺、高道帕林寺与缅文文学：影响限于缅甸（A的检验第2项）。', 'D3', 'local'),
  'tech': ('C', 'Vaulted temples are counted under Culture and Kyaukse irrigation was older (G3.1): the ordinary toolkit of its age.', '拱顶神庙计入文化，皎施灌溉为前代所成（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00447-03', '- 0 0 - -', 'Order, Succession and Integration weak: risings, rebels in the capital (1209) and a court held by the Trần family.',
  '秩序、更替与整合皆弱：叛乱迭起，叛军入京（1209年），朝廷为陈氏所制。', {
  'cult': ('C', 'Buddhist temples in the received forms; no work of the phase of note (G4.3).', '佛寺循旧式；本期无著名之作（G4.3）。', 'D3', 'decl')})
P('P00473-02', *HOUSE('royal charters and titled officials; no revolt recorded until Genter (1222).', '王室特许状与有爵官员；至根特尔之战（1222年）未见叛乱。'), {
  'cult': ('B', 'The Kakawin Bharatayuddha and Smaradahana: Old Javanese poetry read within Java and Bali (A test, 2).', '《婆罗多族之战》与《爱神焚身》：古爪哇诗影响限于爪哇与巴厘（A的检验第2项）。', 'D3', 'local')})
# ---- West Asia
P('P00445-09', '0 + 0 0 +', "Administration: the great offices and the royal council; Integration: the Armenian marches held; Yuri's revolt (1191) put down.",
  '行政：诸大官职与御前会议；整合：据亚美尼亚边地；尤里之乱（1191年）平定。', {
  'mil': ('B', 'Shamkor (1195) and Basiani (1202), with protectorates to Trebizond and Shirvan: first among its neighbours.', '沙姆科尔（1195年）与巴西阿尼（1202年）之胜，保护国远及特拉布宗与希尔万：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', "Rustaveli's poem and Vardzia: one work and one monastery, read within Georgia (A test, 3).", '鲁斯塔韦利之长诗与瓦尔齐亚：一部作品与一座修院，影响限于格鲁吉亚（A的检验第3项）。', 'D3', 'one')})
P('P00468-03', '- 0 0 - 0', 'Order and Succession weak: Ghuzz bands, rival claimants and Ghurid and Khwarazmian interventions.',
  '秩序与更替为弱：古兹部众、对立继承人与古尔、花剌子模之干预。')
P('P00491-02', '- 0 0 - -', 'Order, Succession and Integration weak: rival emirs at al-Ahsa and Qatif at war (1143–1184).',
  '秩序、更替与整合皆弱：哈萨与卡提夫之埃米尔相争（1143—1184年）。')
P('P00491-05', '- 0 0 - -', 'Order, Succession and Integration weak: the emirate divided again and al-Ahsa taken by the Usfurids (c. 1223).',
  '秩序、更替与整合皆弱：埃米尔国再度分裂，哈萨为乌斯弗尔所夺（约1223年）。')
P('P00493-02', '0 0 0 - -', 'Succession and Integration weak: the realm shared among eleven sons (1186), civil war until 1205.',
  '更替与整合为弱：国土分予十一子（1186年），内战至1205年。', {
  'mil': ('B', 'Myriokephalon (1176), the Danishmend lands and the ports of Antalya and Sinop: first among its neighbours.', '密列奥塞法隆之战（1176年），取达尼什曼德诸地及安塔利亚、锡诺普二港：称雄邻近。', 'D1', 'peer')})
P('P00500-06', *LATGOV, {'soc': LATSOC})
P('P00501-02', '0 0 + - 0', "Law: the High Court and its assizes; Succession weak: Melisende's war with her son (1152) and the coup for Guy (1186).",
  '法令：高等法庭及其法令；更替为弱：梅丽桑德与其子之战（1152年）与拥立居伊之政变（1186年）。', {
  'cult': ('B', "William of Tyre's history and the Melisende Psalter; the Holy Sepulchre is the Church's (G3).", '提尔的威廉之史书与梅丽桑德诗篇；圣墓教堂属教会（G3）。', 'D9', 'g3'),
  'soc': LATSOC})
P('P00501-04', '- 0 0 - -', 'Order, Succession and Integration weak: rival kings Guy and Conrad and the kingdom reduced to Tyre.',
  '秩序、更替与整合皆弱：居伊与康拉德两王并立，王国仅余提尔。', {
  'soc': ('D', 'After Hattin some 15,000 Franks of Jerusalem were enslaved unransomed (1187); famine and plague in the siege of Acre.', '哈丁之战后耶路撒冷约一万五千法兰克人无力赎身而为奴（1187年）；阿卡之围饥疫交加。', 'D6', 'fall')})
P('P00501-05', *LATGOV, {'soc': LATSOC})
P('P00508-01', *HOUSE("the atabeg's house and household troops held Luristan; no succession war recorded.", '阿塔伯克家族及其亲兵据卢里斯坦；未见争位之战。'), {'econ': LUR})
P('P00524-06', '- 0 0 - -', "Order, Succession and Integration weak: the brothers' war (1191–1195), Maragha lost and Khwarazmian overlordship.",
  '秩序、更替与整合皆弱：兄弟之争（1191—1195年），失马拉盖，奉花剌子模为宗主。')
P('P00529-01', *HOUSE("the atabeg's house held Yazd under its overlords; no succession war recorded.", '阿塔伯克家族奉宗主据亚兹德；未见争位之战。'), {
  'mil': ('D', 'Atabegs appointed by the Seljuks, then tributary to the Khwarazmshahs: it survived under a patron (§4.2 D).', '阿塔伯克由塞尔柱委任，后向花剌子模沙纳贡：依庇护者存续（§4.2 D）。', 'D1', 'patron')})
P('P00541-01', '0 + 0 0 +', "Administration: the iqta and Egypt's diwans; Integration: Egypt, Syria and the Jazira held with kin as governors.",
  '行政：伊克塔与埃及诸迪万；整合：埃及、叙利亚与贾兹拉由宗亲镇守。', {
  'mil': ('A', 'Hattin and Jerusalem (1187), then the Third Crusade held to a truce: with the Ghurids the strongest power of its years.', '哈丁之战与收复耶路撒冷（1187年），继而迫第三次十字军议和：与古尔并为当世最强。', 'D1', 'cmp')})
P('P00541-04', '- 0 0 - -', 'Order, Succession and Integration weak: al-Aziz and al-Afdal at war (1194–1196) and the sultanate split.',
  '秩序、更替与整合皆弱：阿齐兹与阿夫达尔交战（1194—1196年），苏丹国分裂。')
P('P00541-05', '0 + 0 0 +', "Administration: Egypt's diwans and al-Kamil's revenue; Integration: Egypt, Syria and the Jazira held by his sons as appanages.",
  '行政：埃及诸迪万与卡米勒之财政；整合：埃及、叙利亚与贾兹拉由诸子分封镇守。')
P('P00543-04', *HOUSE("Khurshid's house held Lesser Luristan; his nephews' quarrels did not split it.", '胡尔希德家族据小卢里斯坦；诸侄之争未致分裂。'), {'econ': LUR})
P('P00548-04', *LATGOV, {'soc': LATSOC})
P('P01402-03', '0 + 0 0 0', "Administration: the caliph's own army and diwan under the vizier Ibn Hubayra; the Seljuk siege (1157) repelled: one strong test.",
  '行政：维齐尔伊本·胡拜拉主持哈里发之军队与迪万；击退塞尔柱之围（1157年）：仅一项为强。', {
  'cult': ('B', "Baghdad's madrasas and Hanbali scholars, with Cairo, Damascus and Khurasan standing level (A test, 2).", '巴格达之经学院与罕百里学者，与开罗、大马士革、呼罗珊相当（A的检验第2项）。', 'D3', 'peer'),
  'tech': IRANADOPT,
  'soc': ('B', "Baghdad's Adudi hospital, still served by physicians, and waqf-funded madrasas with stipends.", '巴格达阿杜迪医院仍有医师供职，并有瓦合甫资助、给予口粮之经学院。', 'D6', 'livup')})
P('P01402-04', '+ 0 0 0 0', "Order: Iraq quiet under the caliph's police for 45 years; Khuzestan added; caliphal diplomacy is not a test.",
  '秩序：伊拉克在哈里发治安下安定四十五年；增胡齐斯坦；哈里发外交不属检验。', {
  'cult': ('B', 'The futuwwa reformed under the caliph and taken up by courts from Konya to Cairo: an institution (G3.1).', '哈里发改造之富图瓦为科尼亚至开罗诸廷所采用：属制度（G3.1）。', 'D3', 'g31'),
  'tech': IRANADOPT,
  'soc': ('B', 'The Adudi hospital working, as Ibn Jubayr saw it in 1184, and al-Nasir\'s waqfs for the poor.', '阿杜迪医院运作如常（伊本·朱拜尔1184年所见），并有纳绥尔济贫之瓦合甫。', 'D6', 'livup')})
P('P01911-01', *HOUSE('Mosul held against Nur al-Din (1149) through the house and its troops.', '家族及其军队守摩苏尔以拒努尔丁（1149年）。'))
P('P01911-02', *HOUSE("Mosul held through two sieges (1182, 1185), then as Saladin's vassal (1186).", '摩苏尔历两次围城（1182、1185年）而守，后为萨拉丁之附庸（1186年）。'))
P('P01912-02', '0 + + 0 +', 'Law: the dar al-adl heard complaints; Administration: diwans and iqta; Integration: Aleppo, Damascus and Mosul under one ruler.',
  '法令：公正院受理申诉；行政：迪万与伊克塔；整合：阿勒颇、大马士革与摩苏尔统于一主。', {
  'mil': ('B', 'Shaizar, Harim (1164) and Banias won and Egypt taken by his general (1169): first among its neighbours.', '取沙伊扎尔、哈里姆（1164年）与巴尼亚斯，其将取埃及（1169年）：称雄邻近。', 'D1', 'peer'),
  'soc': ('B', 'The Nuri hospital at Damascus (1154) with free care, and madrasas with stipends in Damascus and Aleppo.', '大马士革努里医院（1154年）免费施治，大马士革与阿勒颇之经学院给予口粮。', 'D6', 'livup')})
P('P01923-02', *HOUSE('the Nisanid viziers governed Amid for the beys; no war inside recorded.', '尼桑家族之维齐尔为贝伊治阿米德；境内未见战事。'), {
  'mil': ('D', 'Under Artuqid suzerainty, viziers ruling Amid until Saladin took it (1183): it survived under a patron.', '奉阿尔图格为宗主，维齐尔治阿米德，至萨拉丁取之（1183年）：依庇护者存续。', 'D1', 'patron')})
P('P01925-01', '- 0 0 - 0', "Order and Succession weak: the family's wars over Malatya in the 1170s.",
  '秩序与更替为弱：1170年代家族争夺马拉蒂亚之战。', {
  'mil': ('D', "Malatya held between Rum and Nur al-Din's protection until Kilij Arslan II took it (1178).", '马拉蒂亚处罗姆与努尔丁庇护之间，至基利杰·阿尔斯兰二世取之（1178年）。', 'D1', 'patron')})
P('P01928-01', *HOUSE('the house held Divriği and Kemah; no succession war recorded.', '家族据迪夫里伊与凯马赫；未见争位之战。'), {
  'mil': ('D', "Şahinşah struck coins under Kilij Arslan II's suzerainty: it survived under a patron (§4.2 D).", '沙欣沙奉基利杰·阿尔斯兰二世为宗主而铸币：依庇护者存续（§4.2 D）。', 'D1', 'patron')})
P('P01932-03', *HOUSE("Nasir al-Din Mahmud's court at Amid; no succession war recorded.", '纳绥尔丁·马哈茂德之廷在阿米德；未见争位之战。'), {
  'mil': ('D', "Amid held as Saladin's grant (1183) under Ayyubid overlordship until al-Kamil took it (1232).", '阿米德为萨拉丁所赐（1183年），奉阿尤布为宗主，至卡米勒取之（1232年）。', 'D1', 'patron'),
  'tech': ('B', "Al-Jazari's Book of Ingenious Mechanical Devices (c. 1206), without a lasting economic or military advantage: the B row.", '加扎利《精巧机械装置知识之书》（约1206年），无持久之经济或军事优势：属B档。', 'D4', 'sciB')},
  srcs=('jazari_1206',))
P('P01933-03', *HOUSE('the house held Mardin and Dunaysir under its overlords.', '家族奉宗主据马尔丁与杜奈西尔。'), {
  'mil': ('D', "Under Saladin's overlordship, then the Ayyubids, the Khwarazmians and Rum in turn: it survived under a patron.", '先奉萨拉丁为宗主，后依次附阿尤布、花剌子模与罗姆：依庇护者存续。', 'D1', 'patron')})
P('P01935-01', *HOUSE('the house held Kharput; no succession war recorded.', '家族据哈尔普特；未见争位之战。'), {
  'mil': ('D', 'Kharput held between the Ayyubids and Rum until Kayqubad I took it (1234): it survived under a patron.', '哈尔普特处阿尤布与罗姆之间，至凯库巴德一世取之（1234年）：依庇护者存续。', 'D1', 'patron')})
P('P01943-03', *HOUSE('the princes ruled from Ij through their house and household troops.', '诸王公以伊吉为都，经家族与亲兵施治。'), {
  'econ': ('C', 'Herding and farming around Ij; Kerman won and lost (1200) is Military: an ordinary pastoral economy.', '伊吉周边之畜牧与农耕；得失克尔曼（1200年）属军事：一般游牧经济。', 'D2', 'def')})
P('P01944-03', *HOUSE('Sulafa Khatun held Ru\'in Dez with the house\'s troops.', '苏拉法哈通以家族之兵守鲁因德兹。'), {
  'econ': ('C', 'A castle district is small, not broken: size is graded by Area (G2); no breakdown recorded.', '一堡之地狭小而非崩坏：规模由面积体现（G2）；未见崩坏记载。', 'D2', 'size'),
  'mil': ('D', 'One castle, Ru\'in Dez, held under Eldiguzid pressure until Jalal al-Din took it (1225).', '仅据鲁因德兹一堡，受埃尔迪古兹压迫，至扎兰丁取之（1225年）。', 'D1', 'patron')})
# ---- West Europe
P('P00339-12', '+ + 0 + +', 'Order: no baronial war at home after 1214; Administration: baillis and the accounts of 1202; Succession: Louis VIII uncontested; Integration: Normandy held.',
  '秩序：1214年后无贵族之战；行政：执行官与1202年账簿；更替：路易八世继位无争；整合：据诺曼底。', {
  'mil': ('B', 'Normandy, Anjou and Poitou won (1204–1205) and Bouvines (1214): first among its neighbours, below Saladin or the Ghurids.', '取诺曼底、安茹与普瓦图（1204—1205年），胜于布汶（1214年）：称雄邻近，未及萨拉丁或古尔。', 'D1', 'peer'),
  'cult': ('A', 'The University of Paris (1200, 1215), Chartres and Notre-Dame, followed from England to Bohemia: a centre beside Song and the Almohads.', '巴黎大学（1200、1215年）、沙特尔与巴黎圣母院，英格兰至波希米亚皆效之：与宋、穆瓦希德并列。', 'D3', 'cmp'),
  'tech': ('C', 'Gothic cathedrals are counted under Culture (G3.1): the ordinary toolkit of its age.', '哥特式大教堂计入文化（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00487-07', '0 + + 0 0', 'Administration: the Exchequer and pipe rolls; Law: the common-law assizes and juries; the Great Revolt (1173–1174) and the barons\' war (1215).',
  '行政：财政署与卷档；法令：巡回审判与陪审；大叛乱（1173—1174年）与男爵战争（1215年）。')
P('P02068-03', '0 + 0 0 0', "Administration: Ramon Berenguer IV's bailiffs and the capital at Aix; the Baussenque wars put down: one strong test.",
  '行政：拉蒙·贝伦格尔四世之执行官与艾克斯都城；博桑克之战平定：仅一项为强。', {
  'cult': ('B', 'Troubadour lyric at the comital courts: one court among several Occitan courts (A test, 3).', '伯爵宫廷之游吟诗：奥克诸廷之一（A的检验第3项）。', 'D3', 'one')})
P('P02084-03', '- 0 + 0 0', "Law: the Rôles d'Oléron; Order weak: the barons rose again and again until Richard subdued them (1176–1188).",
  '法令：《奥莱龙海法》；秩序为弱：诸男爵屡叛，至理查平定（1176—1188年）。', {
  'cult': ('B', "Eleanor's courts at Poitiers and the troubadours: one court among the Occitan courts (A test, 3).", '埃莉诺于普瓦捷之宫廷与游吟诗人：奥克诸廷之一（A的检验第3项）。', 'D3', 'one')})
P('P02086-04', '0 + 0 0 0', 'Administration: the seneschal of Anjou governed for the absent counts; the other tests ordinary: one strong test.',
  '行政：安茹总管代远在之伯爵施治；余项一般：仅一项为强。', {
  'tech': ('C', 'Angevin vaults are buildings, counted under Culture (G3.1): the ordinary toolkit of its age.', '安茹拱顶属建筑，计入文化（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P02088-04', '0 + + 0 0', 'Administration: comital bailiffs and the Great Brief accounts (1187); Law: charters granted to the towns.',
  '行政：伯爵执行官与《大账》（1187年）；法令：授予诸城之特许状。', {
  'econ': ('B', 'Flemish cloth and the new ports Gravelines and Nieuwpoort: the leading cloth towns of the north, below Song or Cairo.', '佛兰德呢绒与新港格拉沃利讷、新港：北方首要之织呢城镇，未及宋或开罗。', 'D2', 'ladE5'),
  'tech': ('B', 'Dykes, sluices and drained polders on the coastal plain: water engineering above the ordinary of its age.', '沿海平原之堤坝、水闸与排水圩田：水利工程高于当世一般。', 'D9', 'lab')})
P('P02088-05', '0 0 0 - 0', "Succession weak: a long minority and the count's captivity (1214–1227); Artois lost to France.",
  '更替为弱：长期幼主与伯爵被俘（1214—1227年）；阿图瓦失于法兰西。', {
  'econ': ('B', 'Flemish cloth and the Bruges market at the centre of northern trade: below Song, Cairo and Venice.', '佛兰德呢绒与布鲁日市场为北方贸易中心：未及宋、开罗与威尼斯。', 'D2', 'ladE5'),
  'cult': ('B', 'Beguinages founded under Joan, a lay religious life taken up across the Low Countries.', '让娜时所建贝居安会院，世俗宗教生活传遍低地诸国。', 'D9', 'lab')})
P('P02090-03', '+ + 0 0 0', "Order: the count's safe-conduct on the fair roads; Administration: a chancery, accounts and castellanies at Troyes.",
  '秩序：伯爵护送集市道路之安全通行；行政：特鲁瓦之文书院、账簿与堡区。', {
  'econ': ('B', 'The fairs of Troyes, Provins, Lagny and Bar, where Italian and Flemish merchants met: one institution, below Song or Cairo.', '特鲁瓦、普罗万、拉尼与巴尔之集市，意大利与佛兰德商人会集：一项制度，未及宋或开罗。', 'D2', 'one'),
  'cult': ('B', "Chrétien de Troyes at Marie of France's court: one court (A test, 3).", '特鲁瓦的克雷蒂安在法兰西的玛丽之廷：一廷而已（A的检验第3项）。', 'D3', 'one')})
P('P02091-02', *HOUSE('the dukes ruled through counts and castellans with their own courts.', '公爵经自有法庭之伯爵与堡主施治。'), {
  'cult': ('B', "Burgundian Romanesque at Vézelay and Autun; Cîteaux is a Church order's house (G3).", '韦兹莱与欧坦之勃艮第罗马式；熙笃为修会之院（G3）。', 'D3', 'g3')})

# ---- D9: wording faults found by the label screen (grade unchanged)
WORD = {
 'P00486-02': {'econ': ('B', 'Wool and Burgos merchants trading north to Flanders, and frontier towns resettled under fueros.', '羊毛与布尔戈斯商人北贩佛兰德，边境城镇依特许法重建。', 'D9', 'lab')},
 'P00501-04': {'econ': ('D', "War devastation: the kingdom reduced to Tyre, its lands held by Saladin until 1191.", '战乱残破：王国仅余提尔，其地为萨拉丁所据至1191年。', 'D9', 'lab')},
 'P00525-04': {'econ': ('B', 'Furs and wax sold to Gotland and German merchants at the Peterhof, their court in the city.', '毛皮与蜂蜡售予哥得兰与德意志商人，其商馆彼得霍夫在城中。', 'D9', 'lab')},
 'P01374-06': {'econ': ('B', "Cambay's sea trade with the Gulf, and Vastupala's merchant wealth building temples at Abu and Girnar.", '坎贝与波斯湾之海贸，维斯杜帕拉以商贾之财建阿布山与吉尔纳尔神庙。', 'D9', 'lab')},
 'P02004-03': {'econ': ('B', "Bilär, a large walled city trading furs and grain between the Rus' and Khwarazm.", '比利亚尔，大城有墙，贩毛皮与谷物于罗斯与花剌子模之间。', 'D9', 'lab')},
}
for _sid, _cells in WORD.items():
    t = FIRST[_sid]; FIRST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])

# ================================================================ THE REST, BY RULE (Governance cells other than C, and a few lines)
def Q(sid, tests, gov_en, gov_zh, cells=None, srcs=()):
    assert sid not in REST, sid
    REST[sid] = (tests, gov_en, gov_zh, cells or {}, srcs)
Q('P00323-06', '- 0 0 - -', 'Order, Succession and Integration weak: sultans murdered in turn and the provinces lost to Khwarazm (1206–1215).',
  '秩序、更替与整合皆弱：诸苏丹相继遇害，诸省失于花剌子模（1206—1215年）。')
Q('P00492-02', '0 0 0 0 -', "Integration weak: Terken Khatun's court at Gurganj with its own diwan and Qipchak troops; the dyarchy is a label.",
  '整合为弱：秃儿罕可敦于玉龙杰赤自有迪万与钦察兵；双头之治属标签。')
Q('P00515-02', '0 + 0 0 0', 'Administration: a census and a household tax of one dinar; vassal khans do not count (G8.1): one strong test.',
  '行政：户口统计与每户一第纳尔之税；属汗不计入检验（G8.1）：仅一项为强。')
Q('P00515-04', '- 0 - 0 -', 'Order, Law and Integration weak: risings in Kashgar and Khotan, forced conversions and Transoxiana lost.',
  '秩序、法令与整合皆弱：喀什噶尔与和田起事，强迫改宗，失河中。')
Q('P00303-09', '- 0 0 - -', "Order, Succession and Integration weak: the Hōgen and Heiji wars, Kiyomori's coup (1179) and the Genpei War.",
  '秩序、更替与整合皆弱：保元、平治之乱，清盛之政变（1179年）与源平合战。')
Q('P00392-08', '- 0 0 - 0', 'Order and Succession weak: generals deposed Uijong (1170) and killed one another; the risings of 1173–1176.',
  '秩序与更替为弱：武将废毅宗（1170年）并相互残杀；1173—1176年诸乱。')
Q('P00472-03', '- 0 0 - 0', 'Order and Succession weak: the coup of 1211, a forced abdication (1223) and Mongol armies over most of the kingdom.',
  '秩序与更替为弱：1211年政变、1223年被迫禅位，蒙古军遍及大半国土。')
Q('P00507-03', '- 0 0 0 -', 'Order and Integration weak: Red Coat risings, Khitan and Puxian breakaways and the north lost; the court fled to Kaifeng.',
  '秩序与整合为弱：红袄军起事，契丹与蒲鲜自立，失北方；朝廷南迁开封。')
Q('P00522-06', '0 + 0 0 0', 'Administration: decimal units and the guard (1204), at the end of the phase; wars with Jamukha before: one strong test.',
  '行政：十进制编制与怯薛（1204年），在阶段末；此前与札木合交战：仅一项为强。')
Q('P00544-01', '0 + 0 0 +', 'Administration: shugo and jitō over the provinces; Integration: the northern Fujiwara conquered (1189); purges of 1203 and 1213.',
  '行政：守护与地头遍置诸国；整合：征服奥州藤原（1189年）；1203与1213年之清洗。')
Q('P01364-01', '- 0 0 - 0', 'Order and Succession weak: four rulers in three years, each killed by his rival.',
  '秩序与更替为弱：三年四主，皆为对手所杀。')
Q('P00437-04', '0 0 0 0 0', 'Tests ordinary on balance: curbing the boyars is not a test; no revolt or succession war recorded.',
  '五项大体一般：抑制贵族不属检验；未见叛乱或争位之战。')
Q('P00482-04', '0 + 0 0 0', "Administration: Rostislav's charter of 1136 set the see's revenues from each district: one strong test.",
  '行政：罗斯季斯拉夫1136年特许状定主教区各地之岁入：仅一项为强。')
Q('P00514-04', '- 0 0 - 0', 'Order and Succession weak: the boyars deposed Vladimir II and Hungary held Halych (1188–1189).',
  '秩序与更替为弱：贵族废弗拉基米尔二世，匈牙利据加利奇（1188—1189年）。')
Q('P00520-08', '0 0 0 - 0', "Succession weak: Gleb killed six princes at Isady (1217); no war over the land after Ingvar's return.",
  '更替为弱：格列布于伊萨季杀六王公（1217年）；英格瓦归国后境内无战事。')
Q('P00525-01', '0 0 0 0 0', 'Tests ordinary on balance: the veche chose posadnik and archbishop; princes of rival houses came and went.',
  '五项大体一般：市民会议选举市长与大主教；敌对家族之王公迭相来去。')
Q('P00553-04', '0 0 0 0 0', 'Tests ordinary on balance: Roman joined Galicia and Volhynia by force; curbing boyars is not a test.',
  '五项大体一般：罗曼以武力合并加利奇与沃伦；抑制贵族不属检验。')
Q('P02005-03', '- - 0 0 -', 'Order, Administration and Integration weak: rival lords "as many as villages" and no king over them.',
  '秩序、行政与整合皆弱：领主林立“多如村落”，无王统辖。')
Q('P00283-10', '0 0 0 0 0', 'Tests ordinary on balance: a king over Makuria and the Alodian lands; the Ayyubid raid repelled.',
  '五项大体一般：一王统马库里亚与阿勒瓦之地；击退阿尤布之侵袭。')
Q('P00356-08', '- 0 0 - 0', 'Order and Succession weak: some two dozen kings and pretenders fought for the throne from 1130 to 1240.',
  '秩序与更替为弱：1130至1240年约二十余位国王与觊觎者争夺王位。', srcs=('norway_civil_wars',))
Q('P00432-10', '- 0 0 - 0', 'Order and Succession weak: kings of two houses murdered in turn, with battles at Lena (1208) and Gestilren (1210).',
  '秩序与更替为弱：两家国王相继遇害，并有莱纳（1208年）与耶斯蒂尔伦（1210年）之战。')
Q('P00255-07', '0 0 0 - 0', "Succession weak: kings ousted and restored by Gujarat's favour; no war over the land recorded.",
  '更替为弱：国王因古吉拉特之好恶而废立；境内未见战事。')
Q('P00176-21', '- 0 0 - -', 'Order, Succession and Integration weak: Isaac II blinded (1195), Bulgaria and Cyprus lost and provincial lords in revolt.',
  '秩序、更替与整合皆弱：伊萨克二世被刺瞎（1195年），失保加利亚与塞浦路斯，地方领主叛乱。')
Q('P00317-12', '- 0 0 - 0', 'Order and Succession weak: the Commune of Rome (1143) drove out the popes and the schism of 1159–1177 split the see.',
  '秩序与更替为弱：罗马公社（1143年）驱逐教宗，1159—1177年分立分裂教座。', srcs=('commune_rome_1143',))
Q('P00484-06', '0 0 0 - 0', "Succession weak: rival judges Hugh and Peter shared and fought over the seat; Cagliari's domination is an overlord's.",
  '更替为弱：于格与彼得两法官共位相争；卡利亚里之控制属宗主。')
Q('P02140-05', '- 0 0 - 0', 'Order and Succession weak: Guerau de Cabrera seized the county and Aurembiaix fought him for it (1209–1231).',
  '秩序与更替为弱：卡布雷拉的格劳夺取伯国，奥伦比亚克斯与之相争（1209—1231年）。')
Q('P02185-01', '- 0 0 - 0', "Order and Succession weak: Boniface killed (1207) and the Lombard barons' revolt against the emperor (1208–1209).",
  '秩序与更替为弱：卜尼法斯战死（1207年），伦巴第男爵反叛皇帝（1208—1209年）。')
Q('P00528-07', '0 0 0 0 +', 'Integration: Lisbon and the Alentejo settled under forais; recognition by León and the pope is not a test: one strong test.',
  '整合：里斯本与阿连特茹依特许状殖民；莱昂与教宗之承认不属检验：仅一项为强。')
Q('P00153-19', '- 0 0 - -', 'Order, Succession and Integration weak: kings set up and removed by the Khmer, revolts and civil war until annexation (1203).',
  '秩序、更替与整合皆弱：国王由高棉废立，叛乱与内战至被吞并（1203年）。')
Q('P00447-05', '0 0 0 + 0', 'Succession: two child kings ruled through regents without war; the other tests ordinary: one strong test.',
  '更替：两位幼主经摄政治国而无战事；余项一般：仅一项为强。')
Q('P00524-05', '0 0 0 0 0', "Tests ordinary on balance: the atabegs held the sultan and Azerbaijan, Arran and Jibal; no war among them recorded.",
  '五项大体一般：阿塔伯克挟苏丹，据阿塞拜疆、阿兰与吉巴尔；其间未见内争。')
Q('P00550-06', '0 0 + 0 0', 'Law: the Assizes of Antioch adopted with Western offices; a crown is a label: one strong test.',
  '法令：采用《安条克法令》与西方官制；王冠属标签：仅一项为强。')
Q('P01912-01', '0 + + 0 0', 'Administration: regular taxation and diwans; Law: courts of justice under Nur al-Din.',
  '行政：常规赋税与迪万；法令：努尔丁治下之司法法庭。')
Q('P01926-03', '0 0 0 - 0', 'Succession weak: the beys deposed Mama Hatun; no war over the land recorded until Rum took it (1202).',
  '更替为弱：诸贝伊废玛玛哈敦；至罗姆取之（1202年）境内未见战事。')
Q('P00215-15', '0 + 0 0 0', 'Administration: a seneschal, charters and officers in the commotes; hegemony over other princes is vassalage (G8.1).',
  '行政：总管、特许状与各区官员；对其他王公之霸权属附庸关系（G8.1）。')
Q('P00341-10', '0 + 0 + 0', 'Administration: sheriffdoms and justiciars under David I; Succession: Malcolm IV (1153) and William (1165) without contest.',
  '行政：大卫一世设郡守与政法官；更替：马尔科姆四世（1153年）与威廉（1165年）继位无争。')
Q('P02083-05', '0 + + 0 0', 'Administration: the exchequer of Normandy and its pipe rolls; Law: the ducal courts and the written custom of Normandy.',
  '行政：诺曼底财政署及其卷档；法令：公爵法庭与诺曼底成文习惯法。')
Q('P02085-04', '0 0 + 0 0', "Law: the Assize of Count Geoffrey (1185) fixed baronial inheritance; the other tests ordinary: one strong test.",
  '法令：杰弗里伯爵法令（1185年）规定男爵继承；余项一般：仅一项为强。')

Q('P00483-05', '0 + 0 0 +', 'Administration: the Parakrama Samudra and 165 dams repaired under royal officials; Integration: Rohana brought under the crown after 1160.',
  '行政：王室官员修波罗迦罗摩海及一百六十五座水坝；整合：1160年后卢呼纳归于王权。')
Q('P00562-01', '0 + 0 0 +', 'Administration: iqta assignments, revenue officials and a cash-paid army; Integration: Bengal, Multan and Sind recovered.',
  '行政：伊克塔分封、税务官员与领饷常备军；整合：收复孟加拉、木尔坦与信德。')

SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z: ('C', e, z, 'D10', 'def')
T31 = lambda e, z, k='g31': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='most': ('C', e, z, 'D10', k)
REST_CELLS = {
 'P00492-04': {'econ': ('B', "Gurganj's caravan trade with the herders to the north and with the Volga Bulgars.", '玉龙杰赤与北方牧人及伏尔加保加尔之商队贸易。', 'D10', 'reg')},
 'P00527-01': {'tech': T31('Masonry in the Aksumite manner inside caves was a received technique (G3.1): the ordinary toolkit of its age.', '洞窟中之阿克苏姆式砌筑承自旧有（G3.1）：当世通行技术。', 'adopt')},
 'P00540-04': {'tech': T31('Irrigation tanks were common across south India (G3.1): the ordinary toolkit of its age.', '灌溉蓄水池为南印度所通行（G3.1）：当世通行技术。', 'adopt')},
 'P00557-01': {'tech': T31('Embankments and causeways are public works of a common kind (G3.1): the ordinary toolkit of its age.', '堤防与堤道属常见之公共工程（G3.1）：当世通行技术。', 'adopt')},
 'P02165-02': {'tech': ('C', ANDT[1], ANDT[2], 'D10', 'adopt')},
 'P02083-05': {'tech': T31('Château Gaillard is a fortress, counted under Military (G3.1): the ordinary toolkit of its age.', '盖拉尔城堡属要塞，计入军事（G3.1）：当世通行技术。')},
 'P00389-07': {'mil': MILC('Conquered by Singhasari only at the end (1284); it held its own before (G4.1).', '至阶段末方为新柯沙里所征服（1284年）；此前守土有余（G4.1）。')},
 'P00520-08': {'mil': MILC("Batu's destruction (1237) came at the end (G4.1); it held its own against its neighbours before.", '拔都之毁灭（1237年）在阶段末（G4.1）；此前对邻邦守土有余。')},
 'P00511-05': {'econ': ECC('Cork and the Lee valley were lost by conquest, which is Military; no breakdown of farming recorded.', '科克与利河谷失于征服，属军事；未见农业崩坏记载。')},
 'P00535-01': {'soc': SOCC("The vacana movement's rejection of caste is thought, not a livelihood fact; none above the ordinary recorded (G9.3).", '瓦恰纳运动否定种姓属思想，非生计事实；未见高于一般者（G9.3）。', 'liv')},
 'P00304-05': {'soc': SOCC("The Decreta's guarantees of home and property are law (Governance), not a livelihood fact (G9.3).", '《敕令》对家宅与财产之保障属法令（治理），非生计事实（G9.3）。', 'liv')},
 'P00559-03': {'soc': SOCC('No famine or death toll of about a tenth recorded; rule over Greek subjects is not a livelihood fact (G9).', '未见饥荒或约十分之一人口死亡；统治希腊臣民非生计事实（G9）。', 'other')},
 'P02087-05': {'soc': SOCC("Béziers (1209) was the Trencavels', not the count's; no death toll of about a tenth in the county recorded (G9.2).", '贝济耶（1209年）属特朗卡韦尔家族而非伯爵；伯国境内未见约十分之一人口死亡（G9.2）。')},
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

# This part of E05 = phases with their mid-year from 1150 up to, not including, 1225
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 1150 <= (int(p["start"]) + int(p["end"])) / 2 < 1225
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1'))
assert len(SCOPE) == 269, len(SCOPE)
assert len(FIRST) == 89, len(FIRST)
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
    zh_parts = [f'{SES} {PART}（评分标准{RUBRIC}）：' + ('第一组，六项维度均对照E05阶梯判读。' if first else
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
