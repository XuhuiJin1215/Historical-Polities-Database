"""S410 — Stage M1d-9: re-grade of the phases with their mid-year from 1300 up to, not including, 1350 (ladder era
E06, first session) under rubric v4.1.

Scope (roadmap Stage M1, M1d; S401 D0-D4 a). 186 phases have their mid-year from 1300 to 1349, none on 4.x and no
anchor among them, so 186 rows are rewritten. First set, all six dimensions read: 57 phases (the S401 list), two of
them ladder rungs (the Delhi Sultanate 1296-1320 in the E05 table, the Mamluks 1279-1341 in the E06 table). The other
129 follow by rule. Every touched row records rubric 4.1 and a note naming the session, the Governance tests and the
G8.3 result, each changed or re-worded cell with its decision and reason, and the source keys (Xuhui's standing
instruction, S379). This file keeps the earlier sessions' rule tables (RULES, WIDE, RS) and adds its own.

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-04-S410-M1d9-1300-1349.md):
  D1  Military, the A test: A kept for the Mamluks 1279-1341 and Alauddin's Delhi; Delhi 1320-1351 and Aragon A->B;
      the Yuan 1294-1328 C->B (G1 at every grade); D->C where the overrunning came at the end or none is recorded.
  D2  Economy: A kept for the Mamluks and Florence; the Yuan 1294-1328 B->A (Quanzhou); A->B for Hungary (gold: one
      resource), Aragon, the Golden Horde, Kilwa and Flanders; B->C and D->C by the row.
  D3  Culture: A kept for the Mamluks, the Ilkhanate under Ghazan, Florence and Byzantium; A->B for Siena, the Malla,
      the Tran, the Marinids x2 and Naples (one city, school or court; forms read within their own land).
  D4  Technology: no A; B->C for buildings, castles, German-law settlement, received crafts and bookkeeping.
  D5  Governance, first set: every line in the five-test form, grade by G8.3 (the Mamluks A->B on Succession weak).
  D6  Social welfare: the Black Death inside a phase that ran on after it is D (G9.2), at a phase's end C (G4.1).
  D7  The rungs: Delhi 1296-1320 to the ladder; the Mamluks 1279-1341 Governance B, for the M1d close.
  D8  Long phases: no split; "Long phase:" notes for Lemro (Launggyet) 1251-1406 and K'iche' 1225-1400.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (129 phases).
  D11 Versions and what waits (documents only).
Run from the repo root:  python changes/S410_M1d9_1300_1349.py   then  python scripts/validate.py
"""

import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S410'
PART = 'M1d-9'
RUBRIC = '4.1'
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

# ================================================================ FIRST SET (57 phases)
CASTLE1 = ('C', 'Stone castles are fortresses, counted under Military (G3.1): the ordinary toolkit of its age.', '石堡属要塞，计入军事（G3.1）：当世通行技术。', 'D4', 'g31')
BD = lambda e, z: ('D', e, z, 'D6', 'bd')

# ---- Central Europe
P('P00338-11', '0 0 0 - -', 'Succession weak: the double election of 1314 and war to Mühldorf (1322); Integration weak: princes ruled their lands as their own.',
  '更替为弱：1314年双重选举，战至米尔多夫（1322年）；整合为弱：诸侯各自治其领地。', {
  'econ': ('B', 'Lübeck and the Hanse, Cologne and the Rhine towns, and Saxon silver at Freiberg: above the ordinary, below the Italian cities.', '吕贝克与汉萨、科隆与莱茵诸城及弗赖贝格之萨克森白银：高于一般，未及意大利诸城。', 'D9', 'fact'),
  'cult': ('B', "Meister Eckhart's sermons, the Manesse Codex (c. 1304) and Cologne's cathedral choir (1322): above the ordinary, below Paris and Florence.", '埃克哈特之布道、《马内塞抄本》与科隆大教堂唱诗堂（1322年）：高于一般，未及巴黎与佛罗伦萨。', 'D9', 'fact'),
  'tech': ('C', 'Mills, mines and town crafts spread as they did across Europe: the ordinary toolkit of its age.', '磨坊、矿冶与城镇工艺之传布同于欧洲各地：当世通行技术。', 'D4', 'adopt'),
  'soc': BD('The Black Death (1348–1350) killed perhaps a third or more, after the famine of 1315–1317; the phase ran on to 1356.', '黑死病（1348—1350年）致约三分之一以上人口死亡，此前有大饥荒；阶段延至1356年。')},
  srcs=('black_death_toll',))
P('P00355-09', '0 0 0 - 0', 'Succession weak: Henry of Carinthia, Rudolf of Habsburg and John fought for the crown (1306–1310); John left the realm to the barons.',
  '更替为弱：卡林西亚的亨利、鲁道夫与约翰争夺王冠（1306—1310年）；约翰委政于贵族。', {
  'econ': ('B', 'Kutná Hora silver, from the largest silver mines of Europe, and the Prague groschen (1300): one resource, above the ordinary.', '库特纳霍拉白银出自欧洲最大银矿，并铸布拉格格罗申（1300年）：单一资源，高于一般。', 'D9', 'fact'),
  'tech': ('C', 'Mining and town crafts came with German settlers, as across central Europe (G3.1): the ordinary toolkit of its age.', '矿冶与城镇工艺随德意志移民而来，同于中欧各地（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P00367-10', '+ + 0 0 0', 'Order: the oligarchs beaten (Rozgony, 1312) and peace kept to 1382; Administration: the honor system, the gold regale and the thirtieth customs.',
  '秩序：击败寡头（1312年），至1382年境内太平；行政：职田制、黄金王权与三十分之一关税。', {
  'econ': ('B', "Kremnica gold and silver, by one estimate a third of the world's output, and the gold florin (1325): one resource, below Italy and Cairo.", '克雷姆尼察金银，据估占世界产量三分之一，并铸金弗罗林（1325年）：单一资源，未及意大利与开罗。', 'D2', 'one')},
  srcs=('hungary_angevin_gold',))
P('P02044-04', *HOUSE('guardianships for Henry VI and his homage to Bohemia (1327), which ends the phase.', '亨利六世之监护期与其向波希米亚称臣（1327年），后者终结本阶段。'), {
  'econ': ('B', 'Wrocław on the road from Kraków to Leipzig and Prague, with its cloth hall and staple right: one city\'s trade.', '弗罗茨瓦夫居克拉科夫通莱比锡与布拉格之路，有布市与货物集散权：一城之贸易。', 'D9', 'fact'),
  'tech': POLT})
P('P02048-02', '', '', '', {'tech': POLT})
P('P02048-03', '', '', '', {'tech': POLT})
# ---- East Asia
P('P00603-02', '0 + 0 - +', 'Administration: branch provinces, the census and examinations (1315); Integration: Yunnan and Tibet held; Succession weak: Ananda killed (1307), Shidebala murdered (1323).',
  '行政：行省、户籍与科举；整合：保有云南与吐蕃；更替为弱：阿难答被杀，英宗遇弑（1323年）。', {
  'econ': ('A', 'Quanzhou, the greatest port of the world (Ibn Battuta), sea-borne grain to Dadu and paper money: with Cairo the largest economy of its age.', '泉州为世界最大港（伊本·白图泰），海运漕粮至大都，行纸钞：与开罗并为当世最大经济。', 'D2', 'raise'),
  'mil': ('B', 'Beat Kaidu and Duwa (1301) and won the peace of 1304 with the western khans, but failed in Burma and Lan Na: above the ordinary.', '败海都与都哇（1301年），促成1304年和议，然征缅与八百媳妇失利：高于一般。', 'D1', 'g1all'),
  'cult': ('B', "Zhao Mengfu's calligraphy and painting and the zaju stage; Zhu Xi's orthodoxy is Song's (G3) and its use in the examinations Governance.", '赵孟頫书画与杂剧；朱子之学归宋（G3），其用于科举属治理。', 'D3', 'g3')},
  srcs=('yuan_quanzhou_1313',))
# ---- East Europe
P('P00573-06', '+ 0 0 0 +', "Order: no civil war after Nogai's fall (1300); Integration: the grasslands from the Crimea to Khwarazm held under Öz Beg's emirs.",
  '秩序：那海败亡（1300年）后无内战；整合：自克里米亚至花剌子模之草原由月即别诸埃米尔统辖。', {
  'econ': ('B', 'Sarai, Urgench and the Genoese at Caffa and Tana on the road to China: a great transit hub, below Cairo and Yuan China.', '萨莱、玉龙杰赤及卡法、塔纳之热那亚人居通中国之商路：重要转运枢纽，未及开罗与元。', 'D2', 'peer'),
  'cult': ('C', "Öz Beg's conversion (1313) and New Sarai's mosques are faith and building in the common forms; no work of its own recorded.", '月即别改宗（1313年）与新萨莱清真寺属信仰与通行营建；未见自身之作。', 'D3', 'lab'),
  'soc': ('C', 'No famine or toll of about a tenth recorded; waqf charity in the towns: ordinary.', '未见饥荒或约十分之一人口死亡；城中有瓦合甫之慈善：一般。', 'D9', 'fact')},
  srcs=('golden_horde_1291',))
P('P00584-06', '0 0 0 0 +', "Integration: Black Ruthenia, Polotsk and Vitebsk held under Gediminas' sons; the other tests ordinary: one strong test.",
  '整合：黑罗斯、波洛茨克与维捷布斯克由格迪米纳斯诸子统辖；余项一般：仅一项为强。', {
  'econ': ('C', 'German merchants and craftsmen invited to new Vilnius (1323); furs, wax and Ruthenian tribute: no trade above the ordinary.', '招徕德意志商人与工匠至新建之维尔纽斯（1323年）；毛皮、蜂蜡与罗斯贡赋：贸易未逾一般。', 'D2', 'row'),
  'cult': ('C', "Gediminas' Latin letters are diplomacy and tolerance a policy; pagan cult and Ruthenian churches in the common forms.", '格迪米纳斯之拉丁文书信属外交，宽容属政策；异教祭祀与罗斯教堂循通行之式。', 'D3', 'lab'),
  'soc': ('C', 'No famine or toll of about a tenth recorded; no public provision either: ordinary.', '未见饥荒或约十分之一人口死亡；亦无公共保障：一般。', 'D9', 'fact')})
P('P02008-03', '0 + 0 0 0', 'Administration: commanderies and advocacies under the master; war with Riga and its archbishop (1297–1330): one strong test.',
  '行政：团长之下设辖区与司法区；与里加及其大主教交战（1297—1330年）：仅一项为强。', {
  'econ': ('C', 'Grain and furs went out through Riga and the Hanse towns, whose trade it was: the Order\'s own economy ordinary.', '谷物与毛皮经里加及汉萨诸城输出，贸易属诸城：骑士团自身经济一般。', 'D2', 'g3'),
  'cult': ('C', 'The Rhymed Chronicle (c. 1290) is one work at the start; churches and castles in the common forms.', '《韵文编年史》（约1290年）为阶段初之一部作品；教堂与城堡循通行之式。', 'D3', 'row'),
  'tech': CASTLE1})
# ---- East Africa, North Africa
P('P00425-05', *HOUSE('a sultan with a council of the patrician lineages; no revolt or broken succession recorded.', '苏丹与贵族世系议会共治；未见叛乱或继承断裂之记载。'), {
  'econ': ('B', 'Sofala gold carried north, its own copper coinage and Chinese porcelain: first of the East African trading towns, below Cairo or Quanzhou.', '转运索法拉黄金，自铸铜币，输入中国瓷器：斯瓦希里海岸之首，未及开罗与泉州。', 'D2', 'peer'),
  'mil': ('C', 'Held its coast towns from Mafia to Sofala; no campaign beyond them recorded: the C row.', '控有自马菲亚至索法拉之沿岸城镇；未见此外之战事：属C档。', 'D1', 'row'),
  'tech': ('C', 'Coral-stone building is Culture and monsoon sailing the common craft of Indian Ocean seamen (G3.1): the ordinary toolkit of its age.', '珊瑚石建筑属文化，季风航行为沿海通行之术（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00578-07', *HOUSE('pretenders backed by Tlemcen beaten and the Marinid alliance kept; the Marinid conquest (1347) ends the phase.', '击败特莱姆森所支持之觊觎者，维持马林之盟；马林之征服（1347年）终结本阶段。'), {
  'econ': ('B', "Tunis' treaties with Aragon, Venice and Pisa and its grain and wool trade: above the ordinary.", '突尼斯与阿拉贡、威尼斯、比萨之条约及其谷物与羊毛贸易：高于一般。', 'D9', 'fact'),
  'cult': ('B', "The Zaytuna mosque school and Tunis' Maliki jurists (Ibn Abd al-Salam, Ibn Arafa): one city's learning.", '宰图纳清真寺学校与突尼斯马立克派法学家（伊本·阿卜杜·萨拉姆、伊本·阿拉法）：一城之学。', 'D9', 'fact'),
  'tech': ANDT})
P('P00587-06', '0 0 0 0 0', "Tests ordinary on balance: three sultans in three years (1307–1310), then Abu Sa'id, whose son Abu Ali rebelled at Sijilmasa (1315).",
  '五项大体一般：三年三易苏丹，后为阿布·赛义德，其子据西吉尔马萨叛（1315年）。', {
  'cult': ('B', 'The Attarine (1325) and Sahrij madrasas of Fez, with zellij and carved stucco: one city\'s buildings.', '非斯之阿塔林（1325年）与萨赫里杰经学院，饰以彩瓷与灰泥雕刻：一城之建筑。', 'D3', 'one'),
  'tech': ANDT})
P('P00587-07', '0 0 0 - -', 'Succession weak: Abu Inan rose against his father (1348) and was strangled by his vizier (1358); Integration weak: Tlemcen and Tunis won and lost.',
  '更替为弱：阿布·伊南起兵反父（1348年），后为维齐尔所缢；整合为弱：特莱姆森与突尼斯得而复失。', {
  'econ': ('B', 'Revenue of Morocco and the trans-Saharan gold through Sijilmasa; Tlemcen and Tunis held only briefly.', '摩洛哥之岁入与经西吉尔马萨之撒哈拉黄金；特莱姆森与突尼斯仅短暂据有。', 'D9', 'fact'),
  'cult': ('B', "The Bou Inania madrasa (1350–1355) and Ibn Battuta's Rihla, dictated at Abu Inan's court (1355): one court's patronage.", '布伊纳尼亚经学院与伊本·白图泰于阿布·伊南宫廷口述之《游记》（1355年）：一廷之赞助。', 'D3', 'one'),
  'tech': ANDT,
  'soc': BD('The Black Death (1348–1349) struck Fez and Tunis, where Ibn Khaldun lost both parents; perhaps a third died across North Africa.', '黑死病（1348—1349年）袭非斯与突尼斯，伊本·赫勒敦父母皆殁；北非约三分之一人口死亡。')},
  srcs=('black_death_toll',))
P('P00590-02', '+ + + - +', 'Administration: the rawks of 1298 and 1315; Law: four chief qadis; Order and Integration strong; Succession weak: Khalil and Lajin murdered, al-Nasir twice deposed.',
  '行政：两次土地清丈；法令：四大法官；秩序与整合为强；更替为弱：哈利勒与拉金被弑，纳西尔两度被废。', {
  'econ': ('A', "Cairo, the largest city west of China, the Karimi spice trade and al-Nasir's cadastre (1315): with Yuan China the richest economy of its age.", '开罗为中国以西最大城市，卡里米香料贸易与纳西尔土地清丈（1315年）：与元并为当世最富经济。', 'D2', 'cmp'),
  'mil': ('A', 'Took Acre (1291), beat the Ilkhans at Marj al-Saffar (1303) and held Syria: with the Yuan the strongest army of its age.', '取阿卡（1291年），于马吉·萨法尔败伊儿汗（1303年），保有叙利亚：与元并为当世最强之军。', 'D1', 'cmp'),
  'cult': ('A', "Qalawun's and al-Nasir's Cairo buildings, Ibn Taymiyya and al-Nuwayri's encyclopedia: Cairo the centre of Arabic learning, with Paris and Florence.", '嘉拉温与纳西尔之开罗建筑、伊本·泰米叶与努韦里之百科：开罗为阿拉伯学术中心，与巴黎、佛罗伦萨并列。', 'D3', 'cmp'),
  'tech': ('B', "The al-Nasiri canal (1311) and Damascus timekeeping and astrolabes (al-Mizzi): technique above the ordinary, without a lasting advantage.", '纳西尔运河（1311年）与大马士革之计时与星盘（米兹）：技术高于一般，而无持久优势。', 'D9', 'sciB'),
  'soc': ('B', "Qalawun's Mansuri hospital (1284) treated all comers free, and Cairo's grain markets were kept supplied: one foundation and its city.", '嘉拉温之曼苏里医院（1284年）免费收治一切病人，开罗粮市供给不断：一所设施及其城市。', 'D9', 'fact')},
  srcs=('mamluk_nasir_reigns', 'baybars_state'))
# ---- Central America
P('P02447-01', *HOUSE('a Culhua king over tributary towns of the southern Basin; the tributaries lie outside its own territory (G8.1).', '库尔瓦王统辖盆地南部纳贡城镇；附庸不在自有领土之内（G8.1）。'), {
  'mil': ('C', 'One of several Basin of Mexico powers beside Azcapotzalco and Xaltocan; its wars stayed within the Basin.', '与阿斯卡波察尔科、哈尔托坎并为墨西哥盆地数强之一；其战事限于盆地之内。', 'D1', 'lead'),
  'cult': ('C', 'Toltec descent gave its kings prestige: a label, not a work; no monument of its own recorded.', '托尔特克血统予其王以威望：属标签而非作品；未见自身之纪念建筑。', 'D3', 'lab')})
P('P02450-01', *HOUSE("K'iche' lords of the Kaweq, Nija'ib and Ajaw lineages shared power; no revolt recorded.", '卡韦克、尼哈伊卜与阿哈乌诸族共掌权力；未见叛乱。'), {
  'mil': ('B', "From Jakawitz the K'iche' conquered the central Guatemalan highlands: the leader of a region out of contact.", '基切人自哈卡维茨出发征服危地马拉中部高地：互不相通区域之首强。', 'D9', 'lead')})
# ---- South Asia
P('P00417-07', '', '', '', {
  'mil': ('C', 'Tributary to Delhi from 1311 and sacked in 1327; Ballāla III fought Madurai until killed (1343): the C row.', '1311年起向德里纳贡，1327年都城遭劫；巴拉拉三世与马杜赖交战至阵亡（1343年）：属C档。', 'D1', 'row')})
P('P00494-02', *HOUSE('Gajapati kings with feudatory chiefs; no revolt or broken succession recorded.', '象王与藩属诸首领共治；未见叛乱或继承断裂之记载。'), {
  'econ': ('C', 'Rice farming of the Odisha coast and temple estates; no trade or revenue above the ordinary recorded.', '奥里萨沿海稻作与神庙田产；未见高于一般之贸易或岁入。', 'D2', 'row'),
  'mil': ('C', 'Held its frontiers against Bengal and Delhi, though raided from Delhi (1324): the C row.', '于孟加拉与德里之间保其边境，然遭德里袭掠（1324年）：属C档。', 'D1', 'row'),
  'cult': ('B', "Vidyādhara's Ekāvalī on poetics and the temples at Puri and Simhachalam: one court's letters and building.", '维迪亚陀罗之《一串珠》诗学与布里、辛哈恰兰神庙：一廷之文学与营建。', 'D9', 'fact'),
  'tech': TEMPLE})
P('P00556-03', '0 0 0 - -', "Succession weak: the Bhonta and Tripura houses shared or fought for the throne; Integration weak: Patan's nobles ruled their town themselves.",
  '更替为弱：邦塔与特里普拉两家共治或争位；整合为弱：帕坦贵族自治其城。', {
  'cult': ('B', "Araniko's Newar workshop shaped Tibetan and Yuan Buddhist art: one craftsmen's school; the valley's own works below the era's great centres.", '阿尼哥之尼瓦尔匠作影响藏地与元代佛教艺术：一派匠人；谷地自身之作未及当世大中心。', 'D3', 'one'),
  'tech': ('B', 'Newar lost-wax bronze casting, sought by the Tibetan and Yuan courts: a craft above the ordinary, without a lasting advantage.', '尼瓦尔失蜡青铜铸造为藏地与元廷所求：工艺高于一般，而无持久优势。', 'D9', 'sciB')})
P('P00562-05', '+ + 0 - +', 'Order: revolts crushed after 1301; Administration: the land survey and market officers; Integration: Gujarat and Malwa annexed; Succession weak: Kafur\'s regency (1316).',
  '秩序：叛乱悉平；行政：土地丈量与市场官；整合：并古吉拉特与马尔瓦；更替为弱：卡富尔摄政。', {
  'mil': ('A', 'Beat five Mongol invasions (Kili 1299, Amroha 1305, the Ravi 1306) and reached Madurai (1311): with the Mamluks the only power to hold the Mongols.', '五败蒙古入侵（基利、阿姆罗哈、拉维河），兵至马杜赖（1311年）：与马穆鲁克并为能御蒙古之国。', 'D1', 'cmp'),
  'soc': ('C', 'Grain stores and fixed prices fed Delhi, but the land tax took half the harvest: ordinary on balance.', '粮仓与限价供养德里，然田赋取收成之半：大体一般。', 'D9', 'fact')},
  srcs=('alauddin_mongols',))
P('P00562-07', '- + 0 0 -', "Order weak: risings at Daulatabad, in Ma'bar, Bengal and Gujarat; Administration: governors and iqtas to Madurai; Integration weak: the south and Bengal lost.",
  '秩序为弱：德干、马巴尔、孟加拉与古吉拉特起事；行政：总督与伊克塔达于马杜赖；整合为弱：失南方。', {
  'econ': ('B', 'The largest revenue of India, though the token copper coinage (1329–1332) failed and the Doab revenue collapsed.', '印度最大之岁入，然代币铜钱（1329—1332年）失败，河间地赋税崩坏。', 'D9', 'fact'),
  'mil': ('B', "Took Warangal (1323) and Ma'bar, but lost Ma'bar (1335), Bengal (1338) and Daulatabad (1347): the height held under half the phase.", '取瓦朗加尔与马巴尔，然1335年后失马巴尔、孟加拉与德干：鼎盛不及阶段之半。', 'D1', 'most'),
  'cult': ('B', "Tughlaqabad, Ghiyath al-Din's tomb and Nizam al-Din's Chishti circle in Delhi: one court's patronage, above the ordinary.", '图格鲁卡巴德、吉亚斯丁陵与德里尼扎姆丁之契斯提派：一廷之赞助，高于一般。', 'D9', 'fact'),
  'soc': ('C', 'The Doab famine (1335–1342) followed raised taxes; seed loans and wells came late; no toll of a tenth measured.', '加税之后河间地饥荒（1335—1342年）；种子贷款与凿井迟至；未见十分之一之死亡统计。', 'D6', 'famC')},
  srcs=('tughluq_revolts',))
# ---- South Europe
P('P00176-22', '0 0 0 - -', 'Succession weak: the war of the two Andronikoi (1321–1328); Integration weak: Bithynia lost to the Ottomans and Thrace ravaged by the Catalans.',
  '更替为弱：两安德洛尼卡之战（1321—1328年）；整合为弱：失比提尼亚，色雷斯遭加泰罗尼亚人蹂躏。', {
  'cult': ('A', "Metochites, Planudes and the Chora mosaics; Planudes' and Moschopoulos' texts later taught Greek in Italy: with Paris and Cairo a centre of letters.", '梅托希特斯、普拉努德斯与卡里耶马赛克；其文本后为意大利习希腊语之教材：与巴黎、开罗并为学术中心。', 'D3', 'cmp'),
  'tech': ('B', "Chioniades' Persian astronomical tables and Gregoras' calendar proposal: science without a lasting advantage (the B row).", '基奥尼亚德斯所译波斯天文表与格里戈拉斯之历法改革议：科学而无持久优势（B档）。', 'D9', 'sciB')},
  srcs=('palaiologan_letters',))
P('P00497-04', '0 0 0 - 0', 'Succession weak: Milutin\'s war with Dragutin (1301–1312) and the contest of 1321–1322 among his sons.',
  '更替为弱：米卢廷与德拉古廷之战（1301—1312年）及1321—1322年诸子争位。', {
  'econ': ('B', "Saxon miners at Rudnik, Trepča and Novo Brdo and Milutin's silver coinage, sold through Ragusa: above the ordinary.", '萨克森矿工于鲁德尼克、特雷普恰与新布尔多采矿，米卢廷铸银币，经拉古萨出售：高于一般。', 'D9', 'fact'),
  'cult': ('B', "Gračanica, the Ljeviša and Milutin's other churches with Palaiologan painting: one court's patronage.", '格拉恰尼察、列维沙及米卢廷其他教堂，绘帕里奥洛格斯式壁画：一廷之赞助。', 'D9', 'fact')})
P('P00502-02', '- 0 0 0 0', 'Order weak: Simone Boccanegra raised by a popular rising (1339) and nobles in arms against the doges.',
  '秩序为弱：博卡内格拉由民众起事拥立（1339年），贵族武装反对总督。', {
  'econ': ('B', 'Caffa, Pera and Chios traded from the Black Sea to Bruges: with Venice the leading carriers, below Cairo.', '卡法、佩拉与希俄斯之贸易自黑海至布鲁日：与威尼斯并为首要航运者，未及开罗。', 'D9', 'fact'),
  'tech': ('B', 'Portolan charts and compass navigation at sea: technique above the ordinary, without a lasting advantage (the B row).', '波特兰海图与罗盘航海：技术高于一般，而无持久优势（B档）。', 'D9', 'sciB'),
  'soc': BD("The Black Death of 1348 killed perhaps a third or more of Genoa's people; the phase ran on to 1353.", '1348年黑死病致热那亚约三分之一以上人口死亡；阶段延至1353年。')},
  srcs=('black_death_toll',))
P('P00502-11', '- 0 0 - -', 'Order, Succession and Integration weak: Guelphs and Ghibellines at war, captains changed by force and the Rivieras divided.',
  '秩序、更替与整合皆弱：归尔甫派与吉伯林派交战，首领以武力更迭，两岸里维埃拉分裂。', {
  'econ': ('B', 'Caffa and Pera kept trading through the civil war: the trade of the leading carriers, below Venice and Cairo.', '卡法与佩拉于内战中贸易不辍：首要航运者之贸易，未及威尼斯与开罗。', 'D9', 'fact'),
  'tech': ('B', 'Portolan charts and compass navigation, as in the other Genoese phases: technique without a lasting advantage (the B row).', '波特兰海图与罗盘航海，同于热那亚其他阶段：技术而无持久优势（B档）。', 'D9', 'sciB')})
P('P00509-07', '- + + 0 0', 'Order weak: Black against White (1300–1304), exiles and burnings; Administration: the estimo and gabelles; Law: the Ordinances of Justice (1293).',
  '秩序为弱：黑白两派相争，流放与焚城；行政：估税与间接税；法令：《正义法规》（1293年）。', {
  'econ': ('A', "The Bardi and Peruzzi, Europe's largest banks, lent to England and Naples; 30,000 in the wool trade: with Venice the leading finance of its age.", '巴尔迪与佩鲁齐为欧洲最大银行，贷款英格兰与那不勒斯；毛织业从业三万人：与威尼斯并为当世金融之首。', 'D2', 'cmp'),
  'cult': ('A', "Dante's Commedia, Giotto's frescoes and Villani's chronicle set the course of Italian letters and European painting: with Paris the centre of letters in Europe.", '但丁《神曲》、乔托壁画与维拉尼编年史开意大利文学与欧洲绘画之先：与巴黎并为拉丁欧洲中心。', 'D3', 'cmp'),
  'tech': ('C', 'Double-entry books and bills of exchange are counted under Economy (G3.1): the ordinary toolkit of its age.', '复式记账与汇票计入经济（G3.1）：当世通行技术。', 'D4', 'g31')},
  srcs=('florence_supercompanies',))
P('P00517-05', '0 + + 0 0', 'Administration: the Biccherna accounts and the Tavola delle possessioni (1316–1320); Law: the vernacular statute of 1309–1310.',
  '行政：比凯尔纳账簿与《财产清册》（1316—1320年）；法令：1309—1310年俗语法典。', {
  'econ': ('B', "The Bonsignori's Gran Tavola banked for the papacy until 1298; then wool and the Via Francigena trade: above the ordinary.", '邦西尼奥里大银行为教廷理财至1298年；其后为羊毛与弗朗西斯大道之贸易：高于一般。', 'D9', 'fact'),
  'cult': ('B', "Duccio's Maestà (1311), Simone Martini and the Lorenzetti's Good Government: one city's school, below Florence's Giotto and Dante.", '杜乔《宝座圣母》（1311年）、西蒙内·马尔蒂尼与洛伦泽蒂《好政府》：一城之画派，未及乔托与但丁。', 'D3', 'one'),
  'soc': BD('The Black Death of 1348 cut the city from about 42,000 to 14,000; the Nine ruled on to 1355.', '1348年黑死病使城市人口自约四万二千降至一万四千；九人政府延续至1355年。')},
  srcs=('siena_nine_plague', 'black_death_toll'))
P('P00521-06', '- 0 0 0 -', 'Order and Integration weak: the Chiaramonte and Ventimiglia barons fought over the island and held its towns from the 1340s.',
  '秩序与整合为弱：基亚拉蒙特与文蒂米利亚贵族争夺全岛，自1340年代割据诸城。', {
  'soc': BD('The Black Death reached Messina first (1347) and killed perhaps a third, with the barons\' wars after it.', '黑死病首抵墨西拿（1347年），约三分之一人口死亡，其后又有贵族之战。')},
  srcs=('black_death_toll',))
P('P00528-08', '0 + 0 0 +', 'Administration: the royal inquests (1258–1288) and chancery; Integration: the Algarve held and no province lost.',
  '行政：王室调查（1258—1288年）与文书院；整合：据有阿尔加维，无省份丧失。', {
  'econ': ('B', "Lisbon's trade with Flanders and England, the merchants' insurance fund (1293) and Denis I's land clearing: above the ordinary.", '里斯本与佛兰德、英格兰之贸易，商人保险基金（1293年）与迪尼什一世之垦殖：高于一般。', 'D9', 'fact')})
P('P00533-08', '0 0 0 0 +', "Integration: Usora, Soli and Hum joined and held; the nobles kept their lands: one strong test.",
  '整合：并乌索拉、索利与胡姆而守之；诸贵族保有领地：仅一项为强。', {
  'econ': ('C', 'Silver and lead worked by Saxon miners and sold through Ragusa, the great mines opening only from the 1350s: below the B row.', '萨克森矿工采银铅，经拉古萨出售，大矿至1350年代方开：未及B档。', 'D2', 'row')})
P('P00539-05', '0 + + + 0', 'Administration: the chancery registers and bailiffs; Law: the Usatges, Furs and the Consulate of the Sea; Succession: 1285, 1291 and 1327 by rule.',
  '行政：文书院档册与执行官；法令：《惯例》、《法典》与海事法；更替：三次传位皆循规则。', {
  'econ': ('B', "Barcelona's consulates from Bruges to Alexandria and the Mediterranean grain and cloth trade: among the leaders, below Venice, Genoa and Cairo.", '巴塞罗那领事馆自布鲁日至亚历山大，经营地中海谷物与布匹：跻身前列，未及威尼斯、热那亚与开罗。', 'D2', 'peer'),
  'mil': ('B', "Lauria's fleets beat the Angevins and France (1283–1285), Sicily kept and Sardinia taken: first in the western Mediterranean, below the Mamluks or Yuan.", '劳里亚舰队击败安茹与法国（1283—1285年），保西西里、取撒丁：称雄西地中海，未及马穆鲁克与元。', 'D1', 'peer'),
  'tech': ('C', 'The Majorcan charts belong to Majorca; Catalan ships used the compass and portolans as others did (G3.1): the ordinary toolkit.', '马略卡海图属马略卡王国；加泰罗尼亚船只如他国使用罗盘与海图（G3.1）：通行技术。', 'D4', 'adopt')})
P('P00545-10', *HOUSE('a tsar with his boyar council; no revolt recorded, and his death at Velbazhd (1330) ends the phase.', '沙皇与贵族议会共治；未见叛乱，韦尔巴兹德之役沙皇阵亡（1330年）终结本阶段。'), {
  'mil': ('C', 'Velbazhd (1330), where the tsar fell, came at the end (G4.1); before it wars with Byzantium of mixed result.', '韦尔巴兹德之战（1330年）沙皇阵亡在阶段末（G4.1）；此前与拜占庭交战互有胜负。', 'D1', 'most')})
P('P00580-06', '- 0 0 - 0', 'Order and Succession weak: the Ashqilula held Málaga (1266–1279); sultans deposed or murdered in 1309, 1314, 1325 and 1333.',
  '秩序与更替为弱：阿什奇卢拉据马拉加（1266—1279年）；四位苏丹遭废或被弑。', {
  'mil': ('C', 'Held its own between Castile and the Marinids, Gibraltar retaken with Marinid help (1333): the C row.', '于卡斯蒂利亚与马林王朝之间自保，借马林王朝之助收复直布罗陀（1333年）：属C档。', 'D1', 'row'),
  'cult': ('B', "The Generalife (c. 1302) and Ibn al-Jayyab's court poetry: one court's work.", '赫内拉利费宫（约1302年）与伊本·贾亚布之宫廷诗：一廷之作。', 'D9', 'fact'),
  'tech': ANDT})
P('P00606-05', *HOUSE('the paréages of 1278 and 1288 set the co-lords\' shares; no revolt recorded.', '1278与1288年共治协议定两领主之份；未见叛乱。'), {
  'mil': PAT('A militia only; protected by its two co-lords, the bishop of Urgell and the count of Foix.', '仅有民兵；受两位共治领主乌赫尔主教与富瓦伯爵庇护。')})
P('P00608-02', *HOUSE("a claimant king's short phase; his defeat (1324) ends it.", '觊觎王位者之短阶段；其败（1324年）终结之。'), {
  'mil': ('C', 'His bid for Serbia failed at the end (1324, G4.1); no overrunning in the years before it.', '其争夺塞尔维亚之举失败在阶段末（1324年，G4.1）；此前未遭侵夺。', 'D1', 'most')})
P('P00609-06', '0 + 0 0 0', 'Administration: the Angevin registers, justiciars and royal revenue; the Guelph leadership is a label: one strong test.',
  '行政：安茹档册、政法官与王室岁入；归尔甫派领袖属标签：仅一项为强。', {
  'econ': ('B', 'Apulian grain sold through the Florentine banks and the port of Naples; the banks themselves are Florence\'s (G3).', '阿普利亚谷物经佛罗伦萨银行与那不勒斯港出售；银行本身归佛罗伦萨（G3）。', 'D9', 'fact'),
  'cult': ('B', "Robert's court drew Giotto (1328–1333) and examined Petrarch (1341); Boccaccio's youth there: one court's patronage.", '罗贝托宫廷延乔托（1328—1333年），并考核彼特拉克（1341年）；薄伽丘少年居此：一廷之赞助。', 'D3', 'one')})
P('P00725-09', *HOUSE('the Este as papal vicars (1329) ruled Ferrara and Modena through their household; no revolt recorded.', '埃斯特家族以教宗代理人身份（1329年）经家臣治理费拉拉与摩德纳；未见叛乱。'), {
  'soc': BD('The Black Death of 1348 killed perhaps a third or more in Modena and Ferrara; the phase ran on to 1352.', '1348年黑死病致摩德纳与费拉拉约三分之一以上人口死亡；阶段延至1352年。')},
  srcs=('black_death_toll',))
P('P02178-03', *HOUSE('the Carrara lords ruled under Venetian protection from 1337; Jacopo II\'s murder (1350) ends the phase.', '卡拉拉家族自1337年受威尼斯保护施治；雅各布二世遇刺（1350年）终结本阶段。'))
P('P02181-05', *HOUSE("Theodore I's Byzantine house ruled through vassals and towns; John II's wars were with neighbours.", '狄奥多尔一世之拜占庭王系经封臣与城镇施治；约翰二世之战皆与邻邦。'), {
  'soc': BD('The Black Death of 1348 and the plague of 1361 struck Piedmont, killing perhaps a third or more.', '1348年黑死病与1361年瘟疫袭皮埃蒙特，约三分之一以上人口死亡。')},
  srcs=('black_death_toll',))
P('P02182-03', '- 0 0 - 0', 'Order and Succession weak: Manfred V and Thomas II fought for the marquisate with Angevin and Savoyard help (1332–1341).',
  '秩序与更替为弱：曼弗雷德五世与托马索二世借安茹与萨伏依之力争夺侯国（1332—1341年）。', {
  'soc': BD('The Black Death of 1348 struck Piedmont, killing perhaps a third, after the civil war; the phase ran on to 1357.', '1348年黑死病袭皮埃蒙特，约三分之一人口死亡，此前有内战；阶段延至1357年。')},
  srcs=('black_death_toll',))
P('P02187-05', '0 0 0 - 0', 'Succession weak: Nicholas Orsini killed by his brother John (1323), John poisoned (1335); Arta balanced Constantinople and Naples.',
  '更替为弱：尼古拉为其弟约翰所杀（1323年），约翰被毒杀（1335年）；周旋于拜占庭与那不勒斯之间。', {
  'mil': ('C', 'Ioannina went over to Byzantium at the start (1318) and the rest to Andronikos III only at the end (1337–1338, G4.1).', '约阿尼纳于阶段初归拜占庭，其余至末期方失于安德洛尼卡三世（1337—1338年，G4.1）。', 'D1', 'most')})
P('P02190-02', *HOUSE('the Sanudo dukes held Naxos under Venetian protection through fief-holders.', '萨努多公爵在威尼斯保护下经封臣治理纳克索斯。'), {
  'mil': ('D', "Islands lost to Licario's Byzantine fleet (1270s) and Naxos raided by Umur of Aydin (1330s): repeatedly overrun.", '诸岛失于利卡里奥之拜占庭舰队（1270年代），纳克索斯遭艾登之乌穆尔袭掠（1330年代）：屡遭侵夺。', 'D9', 'fact')})
# ---- Southeast Asia
P('P00572-05', '0 + 0 + 0', 'Administration: examinations and the princes\' offices; Succession: the retired-emperor rule passed the throne in 1293, 1314 and 1329 without contest.',
  '行政：科举与宗室官署；更替：太上皇制使1293、1314、1329年传位无争。', {
  'econ': ('C', 'Red River rice and the Vân Đồn port trade; Ô and Lý (1306) came by a royal marriage: no trade above the ordinary.', '红河稻作与云屯港贸易；乌、里二州（1306年）得自王室联姻：贸易未逾一般。', 'D2', 'row'),
  'cult': ('B', 'Chữ Nôm poetry and the Trúc Lâm school, read within Đại Việt: forms of its own land, not taken up abroad.', '字喃诗歌与竹林禅派流行于大越境内：本国之式，未为他邦所采。', 'D3', 'local')})
# ---- West Asia
P('P00543-05', '0 0 0 - 0', 'Succession weak: rival atabegs of the house set up and removed by the Ilkhans; no other test can be read.',
  '更替为弱：家族中对立之阿塔伯格由伊儿汗立废；余项无从判读。', {
  'econ': ('C', 'Herding and farming in the Luristan highlands: an ordinary pastoral economy; no breakdown recorded.', '卢里斯坦高地之畜牧与农耕：一般游牧经济；未见崩坏。', 'D2', 'def'),
  'mil': PAT('Atabegs of Lesser Luristan held their land as Ilkhanid vassals, set up and removed by the khans.', '小卢里斯坦之阿塔伯格为伊儿汗附庸，由大汗立废。')})
P('P00548-06', *HOUSE("the High Court of barons and the Assizes; Peter I's murder (1369) falls at the end.", '男爵高等法院与《耶路撒冷法典》；彼得一世遇刺（1369年）在阶段末。'), {
  'soc': BD('The Black Death (1348) killed perhaps a third of the islanders, with plague again in 1363; Latin rule itself is no livelihood fact.', '黑死病（1348年）致岛民约三分之一死亡，1363年瘟疫再至；拉丁人统治本身非生计事实。')},
  srcs=('black_death_toll',))
P('P00598-02', '0 + + + 0', 'Administration: Ghazan\'s tax registers and fixed assessments; Law: his yarligh on courts and contracts; Succession: 1304 and 1316 without contest.',
  '行政：合赞之税册与定额；法令：其关于法庭与契约之札令；更替：1304与1316年继位无争。', {
  'cult': ('A', "Rashid al-Din's Jami al-tawarikh, the first world history, Persian painting from Chinese models and the Soltaniyeh dome: with Cairo and Yuan China a centre.", '拉施德丁《史集》为首部世界史，波斯绘画取法中国，并有苏丹尼耶圆顶：与开罗、元并为中心。', 'D3', 'cmp'),
  'tech': ('B', "Rashid al-Din's translations of Chinese medicine and agronomy (Tanksuqnama, 1313): science without a lasting advantage (the B row).", '拉施德丁译中国医学与农学（1313年）：科学而无持久优势（B档）；苏丹尼耶圆顶计入文化。', 'D9', 'sciB'),
  'soc': ('C', 'Ghazan\'s fixed taxes curbed the levies that had driven peasants from the land; no famine recorded: ordinary on balance.', '合赞定额税制抑制驱民离土之苛征；未见饥荒：大体一般。', 'D9', 'fact')})
P('P00635-03', '- 0 0 - 0', "Order and Succession weak: Mahmud Shah's sons fought for Shiraz, which the Chobanid Pir Husayn held (1339–1342); Mas'ud killed (1342).",
  '秩序与更替为弱：马哈茂德沙诸子争夺设拉子，乔班尼德据之（1339—1342年）；马苏德被杀。')
P('P01406-01', *HOUSE("kings of Mazandaran under the Ilkhans; Hasan II's murder (1349) ends the phase.", '伊儿汗治下之马赞德兰诸王；哈桑二世遇刺（1349年）终结本阶段。'), {
  'mil': PAT('Kings of Mazandaran held their land under Ilkhanid suzerainty and paid tribute.', '马赞德兰诸王臣属伊儿汗并纳贡。')})
P('P01412-03', '- 0 0 - -', 'Order, Succession and Integration weak: Constantine I and his brother Michael divided Imereti in war (1293–1327); Mingrelia and Guria went their own way.',
  '秩序、更替与整合皆弱：君士坦丁一世与其弟交战分治伊梅列季；明格列利亚与古里亚自行其是。')
P('P01943-04', *HOUSE('maliks of the house under Ilkhanid governors; no revolt recorded.', '伊儿汗总督之下之家族马利克；未见叛乱。'), {
  'econ': ('C', 'Herding and farming in the Fars highlands; no breakdown recorded: an ordinary pastoral economy.', '法尔斯高地之畜牧与农耕；未见崩坏：一般游牧经济。', 'D2', 'def'),
  'mil': PAT('Its maliks held Shabankara as Ilkhanid vassals until the Muzaffarids took it (1355).', '其诸马利克为伊儿汗附庸，至穆扎法尔王朝取之（1355年）。')})
P('P01949-03', '0 0 0 - 0', 'Succession weak: rival emirs of the Husaynid house set up and removed by Cairo; the fighting stayed inside the city.',
  '更替为弱：侯赛因家族对立埃米尔由开罗立废；争斗限于城内。', {
  'mil': PAT('Its emirs held Medina as Mamluk clients, appointed and removed from Cairo.', '其埃米尔为马穆鲁克之附庸，由开罗任免。')})
P('P01950-02', *HOUSE('a bey\'s house under Germiyanid protection; no revolt recorded.', '格尔米扬保护下之贝伊家族；未见叛乱。'), {
  'econ': ('C', 'Afyonkarahisar and a few towns; small is not broken (G2): no breakdown recorded.', '阿菲永卡拉希萨尔与数城；狭小不等于崩坏（G2）：未见崩坏。', 'D2', 'size'),
  'mil': PAT('Held Afyonkarahisar under Germiyanid protection until absorbed by Germiyan (1341).', '在格尔米扬保护下据有阿菲永卡拉希萨尔，后并入格尔米扬（1341年）。')})
P('P01953-01', *HOUSE("Inanj Bey's house under Germiyan; no revolt recorded.", '格尔米扬治下伊南奇贝伊家族；未见叛乱。'), {
  'econ': ('C', 'Denizli and its cotton cloth, praised by Ibn Battuta: small is not broken (G2); no breakdown recorded.', '代尼兹利及其棉布，伊本·白图泰称之：狭小不等于崩坏（G2）；未见崩坏。', 'D2', 'size'),
  'mil': PAT('Held Denizli under Germiyanid overlordship.', '在格尔米扬宗主权下据有代尼兹利。')})
P('P01955-01', *HOUSE("the bey's house with Chepni emirs on the Trebizond frontier; no revolt recorded.", '贝伊家族与切普尼诸埃米尔守特拉布宗边境；未见叛乱。'), {
  'econ': ('C', 'A small coastal beylik round Giresun; small is not broken (G2): no breakdown recorded.', '吉雷松一带之沿海小贝伊国；狭小不等于崩坏（G2）：未见崩坏。', 'D2', 'size')})
P('P01957-01', '0 0 0 - -', "Succession and Integration weak: Hajji Taghay's sons and amirs held Diyarbakır and Mosul each for himself.",
  '更替与整合为弱：哈吉·塔盖诸子与诸埃米尔各据迪亚巴克尔与摩苏尔。')
# ---- West Europe
P('P02088-07', '- 0 0 0 -', "Order weak: the coastal revolt (1323–1328) and Ghent's rule under Van Artevelde (1338–1345), the count in exile; Integration weak: Lille and Douai ceded (1312).",
  '秩序为弱：滨海起义（1323—1328年）与根特掌政，伯爵流亡；整合为弱：割里尔与杜埃。', {
  'econ': ('B', 'Bruges, the chief market of the north, with Venetian and Genoese galleys from 1314: the leading cloth towns of the north, below Italy and Cairo.', '布鲁日为北方首要市场，1314年起有威尼斯与热那亚商船：北方首要毛织城镇，未及意大利与开罗。', 'D2', 'peer'),
  'cult': ('B', "The Ypres Cloth Hall (1304) and Bruges' belfry: civic buildings above the ordinary, one region's works.", '伊普尔布匹会馆（1304年）与布鲁日钟楼：市政建筑高于一般，一地之作。', 'D9', 'fact'),
  'soc': ('C', 'The famine of 1315–1317 struck the towns (the Ypres burials of 1316); no toll of a tenth across the county recorded.', '1315—1317年饥荒袭诸城（1316年伊普尔之葬）；未见全伯国十分之一之死亡。', 'D9', 'fact')})

# ================================================================ THE REST, BY RULE (Governance cells other than C, and a few lines)
def Q(sid, tests, gov_en, gov_zh, cells=None, srcs=()):
    assert sid not in REST, sid
    REST[sid] = (tests, gov_en, gov_zh, cells or {}, srcs)
# Governance B or D read on the five tests
Q('P00283-11', '- 0 0 - 0', "Order and Succession weak: rival kings installed by Mamluk armies fought each other; Dongola's cathedral made a mosque (1317).",
  '秩序与更替为弱：马穆鲁克军所立之对立诸王相攻；栋古拉大教堂改为清真寺（1317年）。')
Q('P00301-07', '- 0 0 - 0', 'Order and Succession weak: the Dawudid and Idrisid lines at war; the Bilala killed four mais and took Njimi.',
  '秩序与更替为弱：达乌德与伊德里斯两支交战；比拉拉人杀四位麦依并取恩吉米。')
Q('P00317-14', '- 0 + 0 -', "Order and Integration weak: the Italian lands held by signori until Albornoz (1353–1367); Law: the Aegidian Constitutions (1357); the Camera's taxes are the Church's.",
  '秩序与整合为弱：意大利领地为诸领主所据；法令：《埃吉迪亚宪章》（1357年）；教廷之税属教会。')
Q('P00327-14', '0 + 0 0 0', 'Administration: provinces and officials described by Zhou Daguan (1296–1297); Siamese raids and lost provinces: one strong test.',
  '行政：周达观所记之州郡与官吏（1296—1297年）；暹罗侵扰，失诸州：仅一项为强。')
Q('P00497-07', '0 0 + 0 0', "Law: Dušan's Code (1349, 1354); the conquered Greek lands held through local lords: one strong test.",
  '法令：杜尚法典（1349、1354年）；所征希腊之地经地方领主统辖：仅一项为强。')
Q('P00516-10', '- 0 0 - 0', 'Order and Succession weak: Tver and Moscow fought for the grand-princely yarlyk, two Tver princes killed at the Horde (1318, 1325).',
  '秩序与更替为弱：特维尔与莫斯科争夺大公册封，两位特维尔王公于金帐被杀（1318、1325年）。')
Q('P00550-07', '- 0 0 - 0', "Order and Succession weak: Hethum II's brothers deposed one another (1293–1299); Leo III and Hethum murdered (1307).",
  '秩序与更替为弱：海屯二世诸弟相继废立（1293—1299年）；莱翁三世与海屯被弑（1307年）。')
Q('P00553-06', '- 0 0 - -', 'Order, Succession and Integration weak: Bolesław-Yury poisoned by the boyars (1340), Dedko\'s rule, and the land split between Poland and Lithuania.',
  '秩序、更替与整合皆弱：博莱斯瓦夫-尤里为贵族毒杀（1340年），杰德科掌政，国土为波兰与立陶宛所分。')
Q('P00560-05', '0 0 0 - 0', "Succession weak: the archons' civil war (1340–1349) made and unmade four rulers in the last decade; Alexios II's long reign before it.",
  '更替为弱：末十年贵族内战（1340—1349年）废立四主；此前阿历克塞二世长期在位。')
Q('P00574-08', '0 + 0 0 0', "Administration: Kebek's tümen districts and unified coinage (1321); Tarmashirin's fall (1334) ends the phase: one strong test.",
  '行政：怯别之万户区划与统一币制（1321年）；答儿麻失里之覆亡（1334年）终结本阶段：仅一项为强。')
Q('P00574-09', '- 0 0 - -', 'Order, Succession and Integration weak: eight khans in twelve years, tribal war, and Moghulistan in the east gone its own way.',
  '秩序、更替与整合皆弱：十二年八汗，部落交战，东部蒙兀儿斯坦自立。')
Q('P00577-04', '0 + 0 - 0', 'Administration: revenue registers and officials in the Tihama and the south; Succession weak: al-Mujahid deposed and restored in civil war (1322–1327).',
  '行政：帖哈麦与南方之税册与官吏；更替为弱：穆贾希德于内战中被废复立（1322—1327年）。')
Q('P00579-14', '- 0 0 - 0', 'Order and Succession weak: the minorities of Ferdinand IV and Alfonso XI (1295–1325) and the war of Peter I and Henry of Trastámara.',
  '秩序与更替为弱：斐迪南四世与阿方索十一世幼主期（1295—1325年）及佩德罗一世与恩里克之战。')
Q('P00586-05', '0 0 0 0 0', "Tests ordinary on balance: Mu'izz al-Din held Herat for forty years and ended the tribute (1349); a long reign is not a test.",
  '五项大体一般：穆伊兹丁据赫拉特四十年，1349年停纳贡；在位之久不属检验。')
Q('P00589-02', '0 0 0 - -', 'Succession and Integration weak: the Kashin and Kholm princes fought over Tver; Alexander killed at the Horde (1339).',
  '更替与整合为弱：卡申与霍尔姆王公争夺特维尔；亚历山大于金帐被杀（1339年）。')
Q('P00600-11', '+ 0 0 + 0', "Order: forty years without a Tatar raid on Moscow's lands (the great quiet); Succession: 1340 and 1353 by rule without contest.",
  '秩序：莫斯科领地四十年未遭鞑靼袭掠（大宁静）；更替：1340与1353年依规继位无争。')
Q('P00603-04', '0 0 0 - 0', 'Succession weak: El Temür and Bayan made and unmade emperors (1328–1333); Bayan suspended the examinations (1335).',
  '更替为弱：燕铁木儿与伯颜废立皇帝（1328—1333年）；伯颜停科举（1335年）。')
Q('P00605-03', '0 + 0 0 0', "Administration: James II's new towns, coinage and consulates; the other tests ordinary: one strong test.",
  '行政：海梅二世之新城、币制与领事馆；余项一般：仅一项为强。')
Q('P00617-03', '0 0 0 - -', 'Succession and Integration weak: Demir and Yakhshi Khan divided the beylik, which the Ottomans absorbed (1345–1346).',
  '更替与整合为弱：德米尔与亚赫希汗分治贝伊国，后为奥斯曼所并（1345—1346年）。')
Q('P00618-04', '0 0 + - 0', "Law: the Mangraisat code; Succession weak: Mangrai's sons fought over Chiang Mai (1311–1325).",
  '法令：《孟莱法典》；更替为弱：孟莱诸子争夺清迈（1311—1325年）。')
Q('P00621-05', '0 + 0 0 +', "Administration: Orhan's coinage (1326), kadis and timar grants; Integration: Bursa, Nicaea, Nicomedia and Karasi held under one house.",
  '行政：奥尔汗铸币（1326年）、法官与蒂玛尔封地；整合：布尔萨、尼西亚与卡拉西皆归一家。')
Q('P00634-02', '- - 0 0 -', "Order, Administration and Integration weak: rewards unpaid, rival land claims, and Takauji's revolt (1335) broke the restoration in three years.",
  '秩序、行政与整合皆弱：恩赏未行，土地争讼并起，足利尊氏起兵（1335年），中兴三年而败。')
Q('P00685-10', '0 + 0 0 +', "Administration: Visconti vicars and Azzone's statutes over the cities; Integration: Bergamo to Genoa held, Lodrisio's war (Parabiago, 1339) beaten.",
  '行政：维斯孔蒂代理官与阿佐内法令施于诸城；整合：自贝加莫至热那亚皆据有，平洛德里西奥之乱。')
Q('P02040-01', '0 + + 0 0', 'Administration: royal starostas and the salt-mine revenue; Law: the Wiślica and Piotrków statutes (c. 1346–1362).',
  '行政：王室总督与盐矿岁入；法令：维希利察与彼得库夫法规（约1346—1362年）。')
Q('P02042-05', '0 0 0 - -', 'Succession and Integration weak: Łokietek, Wenceslaus II and Henry of Głogów each held the duchy in turn (1296–1314).',
  '更替与整合为弱：瓦迪斯瓦夫、瓦茨拉夫二世与格沃古夫的亨利相继据有公国（1296—1314年）。')
Q('P02043-04', '0 0 0 0 -', "Integration weak: Masovia divided among Bolesław II's sons (1313), Płock, Czersk and Rawa each under its own duke.",
  '整合为弱：马佐夫舍分予博莱斯瓦夫二世诸子（1313年），普沃茨克、切尔斯克与拉瓦各有其公。')
Q('P02068-04', '0 + 0 0 0', 'Administration: the seneschal, the comital inquests (1252, 1278) and the accounts at Aix; the other tests ordinary: one strong test.',
  '行政：总管、伯爵调查（1252、1278年）与艾克斯之账簿；余项一般：仅一项为强。')
Q('P02070-04', '0 + 0 0 0', "Administration: the delphinal council and chambre des comptes; Humbert II's debts led to the sale to France (1349): one strong test.",
  '行政：王太子议会与审计院；亨贝尔二世之债务致售予法国（1349年）：仅一项为强。')
Q('P02138-05', '0 0 0 - 0', "Succession weak: the count's line ended and the county passed to the royal house (1322–1325) after his failed revolt.",
  '更替为弱：伯爵世系断绝，其叛乱失败后伯国归于王室（1322—1325年）。')
Q('P02180-05', '0 0 0 0 0', 'Tests ordinary on balance: Bertrand fought the rebel nobles of Friuli, who killed him (1350) at the phase\'s end.',
  '五项大体一般：贝特朗与弗留利叛乱贵族交战，后者于阶段末杀之（1350年）。')
# C lines that name a weakness, read on the tests
Q('P00199-10', '0 0 0 - 0', 'Succession weak: kingship contested within the Mac Murchadha kin and kings often killed.',
  '更替为弱：麦克默罗族内争夺王位，国王屡遭杀害。')
Q('P02079-06', '0 0 0 - 0', 'Succession weak: kingship contested within the Ó Néill kin and kings often killed.',
  '更替为弱：奥尼尔族内争夺王位，国王屡遭杀害。')
Q('P00511-06', '0 0 0 0 -', 'Integration weak: MacCarthy Reagh and Muskerry became lords of their own.',
  '整合为弱：麦卡锡·里与马斯克里成为自主领主。')
Q('P00341-12', '- 0 0 - -', "Order, Succession and Integration weak: the wars of 1306–1314 and 1332–1357, Edward Balliol's rival kingship and the south under English occupation.",
  '秩序、更替与整合皆弱：两度独立战争，巴利奥尔之对立王权，南部为英格兰占领。')
Q('P00574-07', '0 0 0 - 0', "Succession weak: Duwa's sons followed by kurultai and banquet murders, Esen Buqa against Kebek.",
  '更替为弱：都哇诸子经忽里勒台与宴中谋杀相继，也先不花与怯别相争。')
Q('P00581-07', '0 0 0 - 0', 'Succession weak: murder within the ruling house; the eight-year Marinid siege (1299–1307) is a war, not a test.',
  '更替为弱：王室内部谋杀；马林王朝八年之围（1299—1307年）属战事，非检验。')
Q('P00586-04', '0 0 0 - 0', 'Succession weak: rule confirmed by the Ilkhans and brothers quarrelling over Herat.',
  '更替为弱：统治由伊儿汗确认，兄弟争夺赫拉特。')
Q('P00616-05', '- 0 0 0 0', 'Order weak: the revolts of Rangga Lawe (1295), Sora (1300), Nambi (1316) and Kuti (1319).',
  '秩序为弱：朗加·拉韦、索拉、南比与库蒂相继叛乱（1295—1319年）。')
Q('P00628-03', '0 0 0 0 -', 'Integration weak: a de jure heir of Pagan with a weak hold on his vassals; Sagaing broke away (1315).',
  '整合为弱：名义上之蒲甘继承者，对附庸控制薄弱；实皆分离（1315年）。')
Q('P00611-05', '0 0 0 0 -', 'Integration weak: a loose federation of Martaban, Pegu and the Bassein delta.',
  '整合为弱：马达班、勃固与勃生三角洲之松散联盟。')
Q('P01371-06', '0 0 0 - 0', 'Limited evidence; Succession weak: rival princes fought for the throne before Delhi\'s conquest.',
  '证据有限；更替为弱：德里征服之前对立王子争位。')
Q('P01376-02', '0 0 0 - 0', 'Succession weak: rule through nobles and factions, the throne fought over until Shah Mir took it (1339).',
  '更替为弱：经贵族与派系统治，王位争夺至沙·米尔夺取（1339年）。')
Q('P01717-02', '0 0 0 - 0', "Succession weak: Firuz Shah's sons fought over the throne (1322–1324), which brought Delhi in.",
  '更替为弱：菲鲁兹沙诸子争夺王位（1322—1324年），引德里入侵。')
Q('P01960-01', '0 0 0 - 0', 'Succession weak: leaders chosen by force or by the dervish party; coins and taxes kept.',
  '更替为弱：首领由武力或苦修派推举；钱币与赋税照旧。')
Q('P02188-05', '0 0 0 - 0', 'Succession weak: princes made and unmade by Naples, Isabella\'s husbands in turn.',
  '更替为弱：亲王由那不勒斯立废，伊莎贝拉诸夫相继。')

SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z, k='size': ('C', e, z, 'D10', k)
T31 = lambda e, z, k='g31': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='most': ('C', e, z, 'D10', k)
BDR = lambda e, z: ('D', e, z, 'D10', 'bd')
VENAD = ('C', 'Swords and bows of the Nair militia: the ordinary toolkit of its age (matchlocks came only later).', '奈尔民兵之刀与弓：当世通行技术（火绳枪为后世之物）。', 'D10', 'fact')
REST_CELLS = {
 'P01390-04': {'tech': VENAD},
 'P01390-05': {'tech': VENAD},
 'P00585-05': {'tech': T31('The Sangkhalok kilns used glazing taken from Chinese and Khmer potters (G3.1): the ordinary toolkit of its age.', '宋加洛窑之施釉取法中国与高棉陶工（G3.1）：当世通行技术。', 'adopt'),
               'mil': MILC('Tributaries broke away and Lan Na took Tak, but the core was not overrun (§4.2 D).', '附庸离去，兰纳取达城，然核心未遭侵夺（§4.2 D）。', 'noD')},
 'P00289-07': {'mil': MILC('The king and his party were killed at Bubat (1357), at the phase\'s end (G4.1); no overrunning before it.', '国王与随从于布巴特被杀（1357年），在阶段末（G4.1）；此前未遭侵夺。')},
 'P00553-06': {'mil': MILC('Halych lost to Poland (1349) at the phase\'s end (G4.1); before it the boyars held the land.', '失哈利奇于波兰（1349年）在阶段末（G4.1）；此前由贵族据守。')},
 'P00569-02': {'mil': MILC('One Pandyan raid carried off the Tooth Relic (1284); one raid is not repeated overrunning (§4.2 D).', '一次潘迪亚入侵掠走佛牙（1284年）；一次入侵不属屡遭侵夺（§4.2 D）。', 'noD')},
 'P00589-02': {'mil': MILC('The Tatar raid of 1327–1328 opened the phase; Mikhail II fought Moscow with Lithuanian help only at its end.', '1327—1328年鞑靼袭击开启本阶段；米哈伊尔二世借立陶宛之助与莫斯科交战仅在末期。'),
               'econ': ECC('Ravaged by the Tatar raid that opened the phase (1327); Tver recovered under its princes: no lasting breakdown.', '开启本阶段之鞑靼袭击（1327年）使其残破；特维尔于诸王公治下恢复：未见持久崩坏。', 'most')},
 'P00605-02': {'mil': MILC("Peter IV's conquest (1343–1344) came at the end (G4.1); Palma held against Genoa before it.", '佩德罗四世之征服（1343—1344年）在阶段末（G4.1）；此前帕尔马抵御热那亚。')},
 'P00628-04': {'mil': ('C', 'The strife between Uzana I and Kyawswa is Governance; no foreign overrunning recorded (§4.2 D).', '乌赞纳一世与觉苏瓦之争属治理；未见外敌侵夺（§4.2 D）。', 'D10', 'civ')},
 'P01587-01': {'mil': MILC("Majapahit's conquest (1343) ended the phase (G4.1); no overrunning before it recorded.", '满者伯夷之征服（1343年）终结本阶段（G4.1）；此前未见侵夺。')},
 'P01591-04': {'mil': MILC("Ava's conquest (1406) came at the end (G4.1); the Launggyet kings held the valley before it.", '阿瓦之征服（1406年）在阶段末（G4.1）；此前朗吉特诸王据有河谷。')},
 'P00317-14': {'econ': ECC("The Avignon taxes are the Church's (G3); the Patrimony's farming and pilgrims, Rome decayed: ordinary.", '阿维尼翁之税属教会（G3）；教宗领地之农耕与朝圣，罗马衰败：一般。', 'g3'),
               'soc': BDR('The Black Death (1348) killed perhaps a third in Rome and the Patrimony, with Rome in decay without the curia.', '黑死病（1348年）致罗马与教宗领地约三分之一人口死亡，罗马无教廷而衰败。')},
 'P00579-14': {'soc': BDR('The Black Death (1348–1350), which killed Alfonso XI, took perhaps a third of the people.', '黑死病（1348—1350年）夺阿方索十一世之命，约三分之一人口死亡。')},
 'P02068-04': {'soc': BDR("The Black Death (1348) cut Provence's fiscal hearths by about a half or more.", '黑死病（1348年）使普罗旺斯纳税户减少约一半以上。')},
 'P02091-04': {'soc': BDR('The Black Death (1348–1349) killed perhaps a third or more in Burgundy, with English raids after it.', '黑死病（1348—1349年）致勃艮第约三分之一以上人口死亡，其后又遭英军袭掠。')},
 'P00341-12': {'soc': BDR('The Black Death (1349–1350) killed perhaps a third, on top of war in the Lowlands; the phase ran on to 1371.', '黑死病（1349—1350年）致约三分之一人口死亡，又有低地之战；阶段延至1371年。')},
 'P00551-05': {'soc': SOCC('The Black Death and the fire of 1348 fall at the phase\'s end (G4.1); no toll of a tenth before them.', '1348年黑死病与大火在阶段末（G4.1）；此前未见十分之一之死亡。', 'bdend')},
 'P00598-03': {'soc': SOCC('No plague toll in Iran in these years is recorded; the Black Death reached it after 1346: ordinary.', '此期伊朗未见瘟疫死亡记载；黑死病于1346年后方至：一般。')},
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

# The first part of E06 = phases with their mid-year from 1300 up to, not including, 1350
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 1300 <= (int(p["start"]) + int(p["end"])) / 2 < 1350
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1'))
assert len(SCOPE) == 186, len(SCOPE)
assert len(FIRST) == 57, len(FIRST)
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
    zh_parts = [f'{SES} {PART}（评分标准{RUBRIC}）：' + ('第一组，六项维度均对照E06阶梯及E05末段阶梯判读。' if first else
                '按规则处理（无A、S，不在前三十，无标签问题）：治理依五项检验，措辞改为世界参照；余项维持。')]
    if sid in RUNGS:
        en_parts.append('Ladder rung: a cell that differs from the ladder is listed for the M1d close (D7, D11).'); zh_parts.append('阶梯之一级：与阶梯不同之格列入M1d收尾（D7、D11）。')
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

