"""S417 — Stage M1e-1: re-grade of the phases with their mid-year from 1500 up to, not including, 1530 (ladder era
E07, first of eight M1e sessions) under rubric v4.3.

Scope (roadmap Stage M1, M1e; S416 D0-D5 a). 160 phases have their mid-year from 1500 to 1529; anchor 25 (the Inca
1493-1527) is already on rubric 4.2 (S414) and stays out, so 159 rows are rewritten. First set, all six dimensions read:
48 phases (the S416 list without the anchor), one of them a ladder rung (Songhai under Askia Muhammad, open). The other
111 follow by rule. No other anchor falls in the scope. Every touched row records rubric 4.3 and a note naming the
session, the Governance tests and the G8.3 result, each changed or re-worded cell with its decision and reason, and the
source keys (Xuhui's standing instruction, S379). This file keeps the earlier sessions' rule tables (copied from
S413_M1d12_1450_1499.py) and adds its own.

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-04-S417-M1e1-1500-1529.md):
  D1  Military, the A test: A kept for France 1453-1562 only; A->B for Songhai, Shaybani, Mewar, Vijayanagara, the
      Safavids under Ismail, the Swiss, Kuku and the Aztecs under Moctezuma II; B->C where the arms were another's,
      the war drawn or the fame won in others' pay; D kept with the patron or the invader named.
  D2  Economy: A kept for Gujarat (Pires) and the Holy Roman Empire (silver, Fugger finance and Nuremberg crafts);
      A->B for Songhai, Kano, Vijayanagara, Ayutthaya, the Aztecs and Saxony (one mine, S416 D5); B->C for labels.
  D3  Culture: A kept for the Empire, France, Florence 1494-1512 and the Papal States (the High Renaissance and the
      Reformation taken up across Europe); Saxony S->A (the S test: one civilisation in the phase); A->B for one court,
      one poet, one movement or one art form (Songhai, Kongo, Vijayanagara, Bengal, the Gajapatis, Gwalior, Hanthawaddy,
      Lan Na, the Swiss, Moldavia, Mantua, the Aztecs x2).
  D4  Technology: A kept for the Empire (silver liquation and mine pumps); the Purepecha A->C (world frame); B->C for
      forts, guns, fleets, buildings and received crafts.
  D5  Governance, first set: every line in the five-test form, grade by G8.3 (France A on +5; Songhai, Sikandar Lodi
      and Moctezuma II B; B->C for 17 on one strong test or labels).
  D6  Social welfare: the S416 D4 reading of contact epidemics (the Purepecha 1520-1530 and the Kaqchikel C->D; the
      Aztecs 1519-1521 D kept as a short phase); Florence 1527-1532 D->C (a toll measured in the city, reading 2);
      Milan 1521-1535 D->C (no toll recorded); Vijayanagara, Saxony and the Haudenosaunee B->C (G9.3).
  D7  The rung: Songhai under Askia Muhammad to the ladder (B B B C B B).
  D8  Long phases: a "Long phase:" note for Kaua'i 1350-1650; no split.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (111 phases).
  D11 Versions: rows record 4.3.
Run from the repo root:  python changes/S417_M1e1_1500_1529.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S417'
PART = 'M1e-1'
RUBRIC = '4.3'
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
RUBRIC = '4.3'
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

# ================================================================ FIRST SET (48 phases; anchor 25, the Inca 1493-1527, already on 4.2)
# ---- Central Africa
P('P00301-09', '0 0 0 0 +', 'Integration: Kanem retaken from the Bulala (c. 1507) and held; the other tests ordinary in a thin record (G8.1): one strong test.',
  '整合：约1507年自布拉拉收复加涅姆并据守；余项于稀少史料中为一般（G8.1）：仅一项为强。', {
  'cult': ('C', 'Kanuri and Islamic learning at court in the common forms; the caliph title taken by Ali Gaji is a label (G10).', '宫廷之卡努里语与伊斯兰学问循通行之式；阿里·加吉所称哈里发为标签（G10）。', 'D3', 'lab'),
  'tech': ('C', 'Farming, herding and iron; cavalry is Military (G3.1): the ordinary toolkit of its age.', '农牧与铁器；骑兵属军事（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00679-04', '0 + 0 0 0', 'Administration: provincial governors served terms set by the king; Succession: Afonso won the war of 1506 without a split (G8.1): one strong test.',
  '行政：诸省总督任期由国王定；更替：阿丰索于1506年之战中胜出而国未裂（G8.1）：仅一项为强。', {
  'econ': ('B', "Nzimbu shells from the royal fishery at Luanda, raffia cloth and the Mpinda trade: first of west-central Africa, far below the era's leaders.", '罗安达王家渔场之贝币、酒椰布与姆平达贸易：中西非之首，远不及当世领先者。', 'D2', 'lead'),
  'mil': ('B', 'Archers and shield infantry kept Kongo the leading power of west-central Africa, with Portuguese help in 1506: hegemony among neighbours.', '弓手与盾兵使刚果称雄中西非，1506年得葡萄牙之助：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', "Afonso I's church, schools at Mbanza Kongo and letters to Lisbon and Rome: one court's Catholic letters, not taken up by other peoples.", '阿丰索一世之教会、姆班扎刚果之学校与致里斯本、罗马之书信：一廷之天主教文教，未为他族所取。', 'D3', 'court'),
  'tech': ('C', 'Portuguese letters and building were received; raffia weaving and iron in common use (G3.1): the ordinary toolkit of its age.', '葡萄牙文字与营建为传入；酒椰织造与铁器通行（G3.1）：当世通行技术。', 'D4', 'adopt'),
  'soc': ('C', 'Slaves sold through Mpinda, which Afonso protested in 1526; no famine or toll of about a tenth recorded (G9.1).', '经姆平达外销奴隶，阿丰索1526年抗议之；未见饥荒或约十分之一之死亡（G9.1）。', 'D6', 'fact')},
  srcs=('kongo_afonso',))
# ---- North Africa
P('P02252-01', '0 0 0 0 0', "Tests ordinary: Ahmed ou el Kadhi's house led the Kabyle tribes from Kuku and held Algiers for some years after 1520.",
  '五项皆属一般：艾哈迈德·乌·卡迪家族自库库领卡比利亚诸部，1520年后据阿尔及尔数年。', {
  'mil': ('B', "Beat Hayreddin's corsair army (1520) and held Algiers for some years: one victory, hegemony among neighbours only (A test, 3).", '败海雷丁之海盗军（1520年），据阿尔及尔数年：一胜而已，仅称雄邻近（A的检验第3项）。', 'D1', 'one'),
  'cult': ('C', *NOEV, 'D9', 'lab'),
  'tech': ('C', 'Hill farming and stone villages' + TK, '山地农耕与石构村落' + TKZ, 'D4', 'reg')})
# ---- West Africa
P('P00440-04', '0 0 0 0 0', "Tests ordinary: Rumfa's council of nine, eunuch officials and al-Maghili's Islamic law were the era's ordinary court government (G8.2).",
  '五项皆属一般：伦法九人议事会、宦官官员与马吉利之伊斯兰法皆当世寻常朝廷之制（G8.2）。', {
  'econ': ('B', 'Kurmi market and the caravan trade made Kano a leading city of the central Sudan, below Cairo, Venice and Ming.', '库尔米市场与商队贸易使卡诺居中苏丹前列：区域之首，不及开罗、威尼斯与明。', 'D2', 'peer'),
  'mil': ('C', 'Long wars with Katsina without decision, and tribute to Songhai reported by Leo Africanus: held its own (§4.2 C).', '与卡齐纳久战无果，利奥·阿非利加努斯记其向桑海纳贡：守土自保（§4.2 C）。', 'D1', 'held'),
  'tech': ('C', 'Iron, cotton weaving and dyeing and earthen building' + TK, '铁器、棉织染色与夯土建筑' + TKZ, 'D4', 'reg'),
  'soc': ('C', 'Servile estates count against B and A before 1800 (G9.1); no famine or toll of about a tenth recorded.', '奴役庄园于1800年前仅减B、A（G9.1）；未见饥荒或约十分之一之死亡。', 'D6', 'fact')},
  srcs=('songhai_leo_1526',))
P('P00731-02', '0 + 0 0 +', 'Administration: appointed governors and offices of the fleet and treasury; Integration: the Niger from Dendi to Masina held; his deposition (1529) ends the phase.',
  '行政：委任诸省长与舰队、财政诸职；整合：自登迪至马西纳之尼日尔河据守；1529年被废为阶段之终。', {
  'econ': ('B', 'Gold, salt and slaves from Taghaza to the Hausa markets: first of West Africa, below the Ottomans, Venice and Ming (the ladder).', '自塔加扎至豪萨市场之金、盐与奴隶贸易：西非之首，不及奥斯曼、威尼斯与明（阶梯）。', 'D7', 'rungE7'),
  'mil': ('B', 'A standing army and Niger fleet took Agadez and pressed the Mossi and Hausaland: first in West Africa, below the Ottomans (the ladder).', '常备军与尼日尔河舰队取阿加德兹，压制莫西与豪萨：西非之首，不及奥斯曼（阶梯）。', 'D7', 'rungE7'),
  'cult': ('B', "Timbuktu's Sankoré scholars, kept at the king's cost (Leo Africanus): a centre of Maliki learning in West Africa, not beyond it (the ladder).", '廷巴克图桑科雷学者由王供养（利奥·阿非利加努斯）：西非马立克派学术中心，未及其外（阶梯）。', 'D7', 'rungE7'),
  'tech': ('C', 'Iron, river craft and earthen building' + TK, '铁器、河船与夯土建筑' + TKZ, 'D4', 'reg'),
  'soc': ('B', "Leo Africanus: Timbuktu's judges, teachers and scholars paid by the king, food brought by canoe fleets; royal estates' slaves count against A (G9.1).", '利奥·阿非利加努斯：廷巴克图法官、教师与学者由王供养，粮以舟队运至；王庄奴隶减A（G9.1）。', 'D7', 'rungE7')},
  srcs=('songhai_leo_1526',))
# ---- Central America (regions out of contact: B goes to the Triple Alliance)
P('P00623-03', '0 0 0 0 0', "Tests ordinary: Tangáxuan II kept his court at Tzintzuntzan under Spanish overlordship until Nuño de Guzmán burned him (1530).",
  '五项皆属一般：坦加苏安二世于西班牙宗主下保有钦聪灿之廷，至1530年为努尼奥·德·古斯曼焚杀。', {
  'mil': PATRON('Tangáxuan II submitted to Cortés without battle (1522) and was burned by Nuño de Guzmán (1530)', '坦加苏安二世未战而降科尔特斯（1522年），1530年为古斯曼焚杀'),
  'tech': ('C', 'Copper, bronze and silver working, the best in Mexico, beside stone tools, with no wheel, draught animals or iron (G1).', '铜、青铜与银工为墨西哥之冠，然仍用石器，无车轮、役畜与铁（G1）。', 'D4', 'world'),
  'soc': ('D', 'Smallpox reached Michoacán in 1520 and killed the cazonci Zuangua; the 1520 epidemic took about a third of central Mexico (disputed).', '1520年天花传入米却肯，卡宗齐苏安加死；是年疫病约夺墨西哥中部三分之一人口（有争议）。', 'D6', 'contact')},
  srcs=('smallpox_1520_mexico',))
P('P00707-03', '0 0 0 0 -', 'Integration weak: subject cities and Texcoco\'s princes went over to Cortés; Succession ordinary: Cuitláhuac and Cuauhtémoc chosen by the council (G8.1).',
  '整合为弱：属城与特斯科科诸王子投科尔特斯；更替一般：奎特拉瓦克与夸乌特莫克由议会推立（G8.1）。', {
  'mil': ('C', 'Drove the Spaniards out on the Noche Triste (1520), then lost Tenochtitlan after a 93-day siege (1521) at the end (G4.1).', '悲痛之夜（1520年）逐出西班牙人，后于阶段末经93日之围失特诺奇蒂特兰（1521年，G4.1）。', 'D1', 'most'),
  'cult': ('B', 'Codices, Nahuatl poetry and sculpture of central Mexico, not taken up beyond it (the ladder\'s E06 Aztec rung).', '墨西哥中部之抄本、纳瓦特尔诗歌与雕刻，未传及其外（E06阶梯三城同盟一级）。', 'D3', 'oosE7'),
  'tech': WORLD,
  'soc': ('D', 'Smallpox (1520) and the famine of the 93-day siege fill this two-year phase: a short phase read on what it shows.', '天花（1520年）与93日围城之饥荒即此两年阶段之全部：短阶段就其所见判读。', 'D6', 'short')},
  srcs=('smallpox_1520_mexico',))
P('P00707-05', '0 + + 0 0', "Administration: calpixque collectors and tribute registers for the provinces; Law: Moctezuma II's ordinances and judges; subject cities kept their rulers.",
  '行政：征贡官与诸省贡册；法令：蒙特祖马二世之法令与审判官；属城保留其君。', {
  'econ': ('B', "Tlatelolco's market and the chinampas, the largest of the Americas: first of the Americas, below Ming and Venice (the ladder's E06 rung).", '特拉特洛尔科市场与浮田为美洲之最：美洲之首，不及明与威尼斯（E06阶梯）。', 'D2', 'oosE7'),
  'mil': ('B', 'Wars on every frontier, but Tlaxcala and the Purépecha never subdued: first in Mexico, with arms of stone (the ladder\'s E06 rung).', '诸边皆战，然特拉斯卡拉与普雷佩查终未降服：墨西哥之首，兵器为石（E06阶梯）。', 'D1', 'oosE7'),
  'cult': ('B', 'Codices, Nahuatl poetry and Templo Mayor sculpture: the model of central Mexico, not taken up beyond it (the ladder\'s E06 rung).', '抄本、纳瓦特尔诗歌与大神庙雕刻：墨西哥中部之楷模，未传及其外（E06阶梯）。', 'D3', 'oosE7'),
  'tech': WORLD,
  'soc': ('B', 'A telpochcalli school in every calpolli for commoner boys, as under Ahuitzotl: schooling above the ordinary of its age.', '各街区设青年之家教平民子弟，一如阿维索特尔时：教育高于当世一般。', 'D6', 'school')},
  srcs=('aztec_schools',))
P('P02449-02', '0 0 0 0 0', 'Tests ordinary: Cosijoeza ruled from Zaachila with his son at Tehuantepec; no strength or failure recorded.',
  '五项皆属一般：科西霍埃萨治于萨奇拉，其子镇特万特佩克；未见突出或失败。', {
  'econ': ('C', "Salt, gold and cochineal of the Isthmus; the region's richest economy was the Triple Alliance: an ordinary economy (G1).", '地峡之盐、金与胭脂虫；区域首富为三城同盟：一般经济（G1）。', 'D2', 'lead'),
  'mil': ('C', "Held Guiengola against Ahuitzotl's siege and made peace by marriage: held its own (§4.2 C).", '坚守吉恩戈拉抵御阿维索特尔之围，以联姻议和：守土自保（§4.2 C）。', 'D1', 'held'),
  'tech': WORLD,
  'soc': ('C', 'Smallpox reached Oaxaca only at the end (1520-1521); nobles over farmers is a label, not a livelihood fact (G9).', '天花至阶段末方及瓦哈卡（1520—1521年）；贵族居农户之上属标签，非生计事实（G9）。', 'D6', 'cend')})
# ---- Central Asia
P('P00762-04', '0 0 0 0 -', 'Integration weak: Khorasan and Khwarazm held only a few years by Uzbek chiefs in appanage; Shaybani killed at Merv (1510) ends the phase.',
  '整合为弱：呼罗珊与花剌子模仅由乌兹别克诸首领分封据守数年；1510年昔班尼战死梅尔夫为阶段之终。', {
  'econ': ('B', "Shaybani's coin reform (1507) unified the silver tanga across Samarkand, Bukhara and Herat: a notable monetary measure (§4.1 B).", '昔班尼1507年币制改革统一撒马尔罕、布哈拉与赫拉特之银币：显著之货币措施（§4.1 B）。', 'D2', 'fact'),
  'mil': ('B', "Took Transoxiana, Khwarazm and Herat (1500-1507) from Babur and the Timurids, then fell to Ismail at Merv (1510): below the era's strongest.", '自巴布尔与帖木儿诸王取河中、花剌子模与赫拉特，1510年败亡于梅尔夫：不及当世最强。', 'D1', 'peer')})
# ---- South Asia
P('P00255-11', '0 0 0 - 0', 'Succession weak: Vikramaditya murdered by Banbir (1536), who usurped the throne; Order ordinary: Sanga held the nobles (G8.1).',
  '更替为弱：维克拉马蒂亚为班比尔所弑（1536年），后者篡位；秩序一般：桑伽驾驭诸贵族（G8.1）。', {
  'econ': ('C', 'The plunder of Ahmedabad (1520) is Military (G3.1); farm and pasture revenue: an ordinary economy.', '劫掠艾哈迈达巴德（1520年）属军事（G3.1）；农牧税收：一般经济。', 'D2', 'conq'),
  'mil': ('B', "Sanga beat Malwa (Gagron, 1519), Gujarat and Ibrahim Lodi, then lost Khanwa (1527) to Babur: hegemony among neighbours, below the era's strongest.", '桑伽败摩腊婆（1519年）、古吉拉特与易卜拉欣·洛迪，1527年坎瓦败于巴布尔：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', "Mirabai's bhakti songs, made at Chittor and later sung across north India: one poet's work (A test, 3).", '米拉拜之虔信诗歌作于奇托尔，后传唱北印度：一人之作（A的检验第3项）。', 'D3', 'one'),
  'tech': ('C', *RAJT, 'D4', 'g31'),
  'soc': ('C', 'No famine or toll of about a tenth recorded; the sack of Chittor (1535) came near the end (G4.1).', '未见饥荒或约十分之一之死亡；奇托尔之陷（1535年）近阶段之末（G4.1）。', 'D6', 'fact')})
P('P00562-13', '0 + 0 0 +', "Administration: the iqta holders' accounts audited; Integration: Bihar taken from the Sharqis (1495) and Jaunpur's revolts put down.",
  '行政：审计伊克塔持有者之账目；整合：自沙尔基取比哈尔（1495年），平江布尔之乱。', {
  'cult': ('B', 'Persian taught to Hindu scribes and the Ma\'dan al-Shifa (1512) at court: a regional centre of learning (§4.3 B).', '印度教书吏习波斯文，宫廷成《治疗之源》（1512年）：区域性学术中心（§4.3 B）。', 'D3', 'fact')})
P('P00640-08', '+ 0 0 0 0', 'Order: Krishnadevaraya put down the Ummattur chief (1512) and kept the peace; Integration ordinary: nayakas held their lands for service.',
  '秩序：克里希纳德瓦拉亚平乌马图尔首领（1512年），境内安定；整合一般：纳亚卡以服役领地。', {
  'econ': ('B', 'Paes compared the city to Rome for size; diamonds and the horse trade: first of South India, below Ming, the Ottomans and Gujarat.', '派斯称其城大如罗马；钻石与马匹贸易：南印度之首，不及明、奥斯曼与古吉拉特。', 'D2', 'peer'),
  'mil': ('B', 'Took Raichur (1520) and the Gajapati forts to Kondavidu (1513-1519): hegemony in the peninsula, below the Ottomans and Safavids.', '取赖丘尔（1520年）及至孔达维杜之羯陵伽诸堡：称雄半岛，不及奥斯曼与萨法维。', 'D1', 'peer'),
  'cult': ('B', "Krishnadevaraya's Amuktamalyada and court poets, and the raya gopurams: models in South India, not beyond it (A test, 2).", '克里希纳德瓦拉亚之《阿穆克塔马利亚达》与宫廷诗人、王门塔：南印度之典范，未及其外（A的检验第2项）。', 'D3', 'local'),
  'tech': ('C', 'Tanks and channels were older forms and the forts are Military (G3.1): the ordinary toolkit of its age.', '蓄水池与渠道皆旧式，城防属军事（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('C', "Paes's cheap grain in the capital is not a livelihood fact of the realm (G9.3); no famine of a tenth recorded.", '派斯所记都城粮贱非全境之生计事实（G9.3）；未见十分之一之饥荒死亡。', 'D6', 'liv')})
P('P00648-07', '- 0 0 - -', 'Order, Succession and Integration weak: the Barids set up and murdered sultans while the provinces were sultanates of their own.',
  '秩序、更替与整合为弱：巴里德家族废立并弑杀苏丹，诸省自成苏丹国。', {
  'mil': PATRON('Kept as a figure by the Barid regents of Bidar while Bijapur and Golconda took its lands', '为比德尔之巴里德摄政立为傀儡，比贾布尔与戈尔康达分取其地')})
P('P00656-08', '+ 0 0 0 0', 'Order: Husain Shah ended the Habshi coups (1494) and reigned 25 years without revolt; the other tests ordinary: one strong test.',
  '秩序：侯赛因·沙结束哈布希政变（1494年），在位二十五年无叛乱；余项一般：仅一项为强。', {
  'cult': ('B', "Chaitanya's movement born at Nabadwip, Kavindra's Bengali Mahabharata and the Sona mosques: Bengal's own forms, not taken up across a macro-region.", '柴坦尼亚运动兴于纳巴德维普，卡温德拉之孟加拉语《摩诃婆罗多》与金色清真寺：孟加拉自有之形式。', 'D3', 'local')})
P('P00683-05', '0 0 0 - 0', 'Succession weak: Sikandar murdered and Mahmud II deposed within months of 1526 before Bahadur took the throne.',
  '更替为弱：1526年数月间锡坎达尔遇弑、马哈茂德二世被废，巴哈杜尔始登位。', {
  'econ': ('A', "Cambay's two arms to Aden and Malacca (Pires), with Gujarat's cloth: with Venice, Cairo and Ming among the era's leading trade economies.", '坎贝两臂伸至亚丁与马六甲（皮雷斯），兼古吉拉特布匹：与威尼斯、开罗、明同列当世贸易领先者。', 'D2', 'cmp'),
  'cult': ('B', "Champaner's Jami Masjid (1513) and the Ahmedabad style of stone mosques: a regional school of building.", '尚帕内尔聚礼清真寺（1513年）与艾哈迈达巴德石构清真寺之式：区域性营建流派。', 'D3', 'g42'),
  'tech': GUNS('Artillery, the war fleet and great forts', '火炮、战舰与大型城堡')},
  srcs=('pires_cambay',))
P('P00713-04', '0 0 0 0 -', "Integration weak: the lands south of the Godavari lost to Vijayanagara (1513-1519) and Golconda; the king's devotion is not a test (G10).",
  '整合为弱：戈达瓦里河以南失于毗奢耶那伽罗与戈尔康达；君主虔信非检验（G10）。', {
  'econ': ('C', "Puri's temple economy and coastal ports; temple towns are a label (G10): an ordinary agrarian economy.", '普里之神庙经济与沿海港口；神庙城镇属标签（G10）：一般农业经济。', 'D2', 'lab'),
  'cult': ('B', "Chaitanya at Puri from 1510 under Prataparudra's patronage: Gaudiya Vaishnavism spread in eastern India, not across a macro-region.", '柴坦尼亚自1510年居普里，受普拉塔帕鲁德拉护持：高迪亚毗湿奴派传于东印度，未及一大区域。', 'D3', 'local')})
DECC = ('0 0 0 0 0', "Tests ordinary: revenue offices and governors were the era's ordinary means (G8.2); power leaned on the nobles.",
        '五项皆属一般：税务机构与总督为当世寻常之制（G8.2）；权力倚重贵族。')
P('P00749-01', *DECC)
P('P00750-01', *DECC, {
  'cult': ('C', 'A Persian court at the new city of Ahmadnagar (1494); the Farah Bagh is later (G4.2): no work of note in the phase.', '新城艾哈迈德讷格尔（1494年）之波斯式宫廷；法拉园为后世所建（G4.2）：本期无著名之作。', 'D3', 'g42'),
  'tech': GUNS('Artillery and great forts', '火炮与大型城堡')})
P('P00751-01', *DECC, {
  'cult': ('C', "Yusuf Adil Shah's Persian Shia court; Bijapur's great buildings came later (G4.2): no work of note in the phase.", '优素福·阿迪勒·沙之波斯式什叶派宫廷；比贾布尔之大型建筑为后世所建（G4.2）：本期无著名之作。', 'D3', 'g42'),
  'tech': GUNS('Artillery and great forts', '火炮与大型城堡')})
P('P01384-02', '0 0 0 0 0', 'Tests ordinary: Bhagan united Upper and Lower Ladakh (c. 1460), which opens the phase; ministers and district governors as elsewhere.',
  '五项皆属一般：约1460年巴甘统一上下拉达克，为阶段之始；大臣与地方长官同于他处。', {
  'econ': ('C', "Leh's transit trade and pashmina sold to Kashmir: one export, an ordinary economy (S416 D5; §4.1 C).", '列城之转口贸易与售予克什米尔之羊绒：单一出口，一般经济（S416 D5；§4.1 C）。', 'D2', 'oneres'),
  'mil': ('C', 'The Yarkand raid of Mirza Haidar (1532) came late in a 95-year phase: no repeated overrunning (§4.2 D, G4.1).', '米尔扎·海达尔之叶尔羌军入侵（1532年）在九十五年阶段之末段：未屡遭侵夺（G4.1）。', 'D1', 'noD'),
  'cult': ('C', 'Monasteries and murals in the common Tibetan Buddhist forms; the Ladakh Chronicles were compiled later (G4.2).', '寺院与壁画循藏传佛教通行之式；《拉达克王统记》编于后世（G4.2）。', 'D3', 'g42'),
  'tech': ('C', 'Forts and matchlocks are Military (G3.1); terraced barley and mud-brick building: the ordinary toolkit of its age.', '堡垒与火绳枪属军事（G3.1）；梯田青稞与泥砖建筑：当世通行技术。', 'D4', 'g31')})
P('P01714-02', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): Man Singh ruled through Tomar kin and chiefs.',
  '证据有限；五项无从判读（G5）：曼·辛格依托马尔宗族与首领统治。', {
  'mil': ('C', 'Held Gwalior against Sikandar Lodi (1505-1506) and lost it to Ibrahim Lodi at the end (1518): held its own (§4.2 C).', '据瓜廖尔抗西坎达尔·洛迪（1505—1506年），1518年失于易卜拉欣·洛迪：守土自保。', 'D1', 'held'),
  'cult': ('B', "Man Singh's Manakutuhala and the Gwalior dhrupad, later taken up at the Mughal court: one court's music (A test, 3).", '曼·辛格之《曼氏乐论》与瓜廖尔德鲁帕德，后为莫卧儿宫廷所取：一廷之乐（A的检验第3项）。', 'D3', 'court'),
  'tech': ('C', "The Man Mandir's tiled palace is Culture (G3.1): the ordinary toolkit of its age.", '曼宫之釉砖宫殿属文化（G3.1）：当世通行技术。', 'D4', 'g31')})
# ---- Southeast Asia
P('P00611-03', '0 0 0 0 0', "Tests ordinary: the long reigns of Dhammazedi and Binnya Ran II are not a test (G10); no civil war recorded before Toungoo's invasion (1534).",
  '五项皆属一般：达摩悉提与频耶兰二世在位长久非检验（G10）；东吁入侵（1534年）前未见内战。', {
  'econ': ('B', 'Pegu, Martaban and Bassein shipped rice, lac and rubies to Malacca: a rich regional trade, below Gujarat and Ming.', '勃固、马达班与勃生输米、紫胶与红宝石至马六甲：富庶之区域贸易，不及古吉拉特与明。', 'D2', 'fact'),
  'cult': ('B', "Dhammazedi's Kalyani ordinations (1476) reshaped the Sangha of Lower Burma: a regional reform, not taken up across a macro-region.", '达摩悉提之迦梨耶尼授戒（1476年）重塑下缅甸僧团：区域性改革，未及一大区域。', 'D3', 'local')})
P('P00618-07', '0 0 0 0 0', 'Tests ordinary: the reigns of Yot Chiang Rai (deposed 1495) and Kaeo passed by the nobles\' choice; stable reigns are not a test (G10).',
  '五项皆属一般：尤清莱（1495年被废）与盖奥之更替出于贵族推立；安定在位非检验（G10）。', {
  'econ': ('C', 'Prosperous trade and temple building are labels (G10); wet-rice farming and the river trade: an ordinary economy.', '贸易繁荣与广建佛寺属标签（G10）；水稻农耕与河运贸易：一般经济。', 'D2', 'lab'),
  'cult': ('B', "Ratanapañña's Jinakalamali (1516) and Pali learning at Chiang Mai: a regional centre, one school (A test, 3).", '拉达纳般若之《胜者时鬘》（1516年）与清迈之巴利学：区域中心，一学派而已（A的检验第3项）。', 'D3', 'one')})
P('P00655-08', '0 + 0 - 0', 'Administration: the manpower registers of Ramathibodi II (1518); Succession weak: the child king killed (1534) and Worawongsathirat\'s usurpation (1548).',
  '行政：拉玛铁菩提二世之丁籍（1518年）；更替为弱：幼主遇害（1534年），1548年篡位。', {
  'econ': ('B', 'Ayutthaya traded with the Portuguese (from 1511), China and Persia: a rich port, first on the mainland, below Gujarat and Ming.', '阿瑜陀耶与葡萄牙（1511年起）、中国及波斯通商：富庶港口，大陆东南亚之首，不及古吉拉特与明。', 'D2', 'peer'),
  'mil': ('C', 'Wars with Lan Na (1507-1515) without lasting gain; the Burmese invasion came at the end (1548): held its own (§4.2 C).', '与兰纳之战（1507—1515年）无持久之获；缅军入侵在阶段末（1548年）：守土自保。', 'D1', 'held'),
  'tech': GUNS('Portuguese-served guns, cast cannon and brick walls', '葡萄牙炮手之火器、铸炮与砖城')})
P('P00747-01', '0 0 0 0 0', 'Tests ordinary: the sultan ruled with the bobato council; no strength or failure recorded.',
  '五项皆属一般：苏丹与诸头人议事共治；未见突出或失败。', {
  'cult': ('C', 'Islam taken up at court, Zainal Abidin having studied at Giri (c. 1495); no work of note: the first sultanate is a label (G10).', '宫廷改宗伊斯兰，扎伊纳尔·阿比丁曾学于吉里（约1495年）；无著名作品：首个苏丹国属标签（G10）。', 'D3', 'lab')})
# ---- West Asia
P('P00583-03', '- 0 0 - -', 'Order, Succession and Integration weak: the house driven from Sistan by rivals and restored by the Safavids, with rival claimants.',
  '秩序、更替与整合为弱：家族为敌所逐出锡斯坦，赖萨法维复国，兼有争位者。', {
  'econ': ('C', 'Limited evidence; Helmand oasis farming in Sistan; war is recorded but no breakdown measured (§4.1 D).', '证据有限；锡斯坦赫尔曼德绿洲农耕；有战事记载而未见崩坏之实（§4.1 D）。', 'D2', 'def'),
  'mil': PATRON('A vassal of the Timurids of Herat, then of the Safavids from 1510', '先为赫拉特帖木儿诸王之附庸，1510年后附萨法维')})
P('P00703-05', '- 0 0 - -', "Order, Succession and Integration weak: after Muqrin's death (1521) kinsmen fought over the remaining oases.",
  '秩序、更替与整合为弱：穆格林死（1521年）后诸族人争夺余下绿洲。', {
  'mil': ('D', 'Bahrain taken by the Portuguese and Hormuz (1521) with Muqrin killed; the rest overrun by 1526 (§4.2 D).', '巴林为葡萄牙与霍尔木兹所夺，穆格林战死（1521年）；余地至1526年尽失（§4.2 D）。', 'D1', 'overrun')})
P('P00721-05', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): a town chief ruled Diriyah through kin and clients.',
  '证据有限；五项无从判读（G5）：镇长凭亲族与依附者治理迪里亚。', {
  'econ': SMALL('One oasis of dates and grain', '一绿洲之椰枣与谷物'),
  'mil': ('C', 'A small tribal force with no overrunning recorded (§4.2 D asks for repeated overrunning or a patron).', '弱小部落武装，未见被侵夺之记载（§4.2 D须屡遭侵夺或依庇护）。', 'D1', 'noD'),
  'cult': ('C', *NOEV, 'D3', 'lab')})
P('P00727-03', '- 0 0 - -', 'Order, Succession and Integration weak: the Mamluks took Zabid (1517) and rival Tahirids held Aden and a few forts until the Ottomans (1538).',
  '秩序、更替与整合为弱：马穆鲁克取扎比德（1517年），诸塔希尔对立者守亚丁与数堡至1538年。', {
  'econ': SMALL('Aden and a few fortresses', '亚丁与数座堡垒'),
  'mil': ('D', "The Mamluks took Zabid and the highlands (1517), the Zaydis San'a, the Ottomans Aden (1538) (§4.2 D).", '马穆鲁克取扎比德与高地（1517年），栽德派取萨那，奥斯曼取亚丁（1538年）（§4.2 D）。', 'D1', 'overrun')})
P('P00761-04', '0 0 0 0 +', 'Integration: Iran from Tabriz to Herat and Baghdad (1508) under one court and the new Twelver faith; the other tests ordinary (G8.2).',
  '整合：自大不里士至赫拉特与巴格达（1508年）统于一廷与新立之十二伊玛目派；余项一般（G8.2）。', {
  'econ': ('B', "Tabriz's silk and caravan trade revived under one realm from the Gulf to the Caucasus: above the ordinary, below the Ottomans.", '大不里士之丝绸与商队贸易于自海湾至高加索之一国内复兴：高于一般，不及奥斯曼。', 'D2', 'fact'),
  'mil': ('B', "Took Iran and Iraq (1501-1510) and killed Shaybani at Merv, but lost Chaldiran (1514) to Ottoman guns: below the era's strongest.", '取伊朗与伊拉克，于梅尔夫杀昔班尼，然1514年查尔迪兰败于奥斯曼火炮：不及当世最强。', 'D1', 'peer'),
  'tech': ('C', 'Guns are Military (G3.1); qanat farming, silk weaving and tile building: the ordinary toolkit of its age.', '火器属军事（G3.1）；坎儿井农耕、丝织与瓷砖营建：当世通行技术。', 'D4', 'g31'),
  'soc': ('C', 'Forced conversion is not graded as such (G9); no famine or toll of about a tenth recorded.', '强迫改宗本身不计入民生（G9）；未见饥荒或约十分之一之死亡。', 'D6', 'rep')})
# ---- Central Europe
P('P00338-13', '0 0 + 0 -', 'Law: the Perpetual Peace and Chamber Court (1495) and the Carolina code (1532); Integration weak: princely rule and the confessional split.',
  '法令：永久和平令与帝国法院（1495年）、《加洛林纳法典》；整合为弱：诸侯自治，教派分裂。', {
  'econ': ('A', "Central European silver at its peak, Fugger finance at Augsburg and Nuremberg's metal crafts: with Venice, Antwerp and Ming among the leading economies.", '中欧白银达于顶峰，奥格斯堡富格尔之金融与纽伦堡金属工艺：与威尼斯、安特卫普、明同列领先经济。', 'D2', 'cmp'),
  'mil': ('B', "Landsknecht infantry and the defence of Vienna (1529); Charles V's wars were fought with Spanish money and troops (G3).", '雇佣步兵与维也纳之守（1529年）；查理五世之战以西班牙之财与兵进行（G3）。', 'D1', 'g3'),
  'cult': ('A', "Dürer's prints and Luther's German Bible (1522-1534), taken up across northern and central Europe: with Rome and Florence a centre of its age.", '丢勒之版画与路德之德文圣经（1522—1534年），为北欧与中欧所取：与罗马、佛罗伦萨同为当世中心。', 'D3', 'cmp'),
  'tech': ('A', "Saiger liquation of silver from copper and water-driven mine pumps at the world frontier, giving Europe's silver lead before Potosí.", '以熔析法自铜中提银与水力矿井泵居世界前沿，使中欧白银领先于波托西之前。', 'D4', 'cmp'),
  'soc': ('C', "The Peasants' War (1524-1525) killed up to 100,000 of some 13 million, under a tenth (G9.2).", '农民战争（1524—1525年）死者至多十万，于约一千三百万人中不足十分之一（G9.2）。', 'D6', 'notoll')},
  srcs=('central_european_silver', 'peasants_war_1525'))
P('P00659-10', '0 + 0 0 0', "Administration: the church visitations (1527-1529) and the consistory put the parishes under the elector's officials: one strong test.",
  '行政：教会巡视（1527—1529年）与宗教法院使诸教区归选侯官员：仅一项为强。', {
  'econ': ('B', 'The Schneeberg silver boom, one mining field shared with the Albertines: one mine is B at most (S416 D5).', '施内贝格银矿之繁荣，与阿尔布雷希特系共有之一矿区：单一矿产至多B（S416 D5）。', 'D2', 'oneres'),
  'cult': ('A', "Luther's Wittenberg and Cranach: the Reformation taken up across northern Europe to Hungary; within one civilisation in the phase, so not the S test (G1).", '路德之维滕贝格与克拉纳赫：宗教改革为北欧以至匈牙利所取；本阶段限于一文明，故未达S（G1）。', 'D3', 'sone'),
  'tech': ('C', "Wittenberg's presses were a received craft (G3.1); the Erzgebirge mining technique is credited to the Empire's phase (G3).", '维滕贝格印刷为传入之工艺（G3.1）；厄尔士山采矿技术计入帝国之阶段（G3）。', 'D4', 'adopt'),
  'soc': ('C', "Melanchthon's school order (1528) came in the last third (G9.3, G4.1); the Peasants' War in Thuringia (1525) under a tenth.", '梅兰希通学校条例（1528年）在阶段末三分之一（G9.3）；图林根农民战争死亡不足十分之一。', 'D6', 'liv')},
  srcs=('peasants_war_1525', 'central_european_silver'))
P('P01430-06', '0 0 0 0 -', 'Integration weak: each canton sovereign and the Diet split by faith, ending in the Kappel wars (1529, 1531).',
  '整合为弱：各州自主，议会因信仰分裂，终至卡佩尔之战（1529、1531年）。', {
  'econ': ('C', "Cattle and cheese exports and mercenary pay; service in others' armies is Military (G3.1): an ordinary economy.", '牛与奶酪输出及雇佣兵饷；为他国服役属军事（G3.1）：一般经济。', 'D2', 'conq'),
  'mil': ('B', "Europe's best pike, winners of the Swabian War (1499) and Novara (1513), beaten at Marignano (1515): below France and the Habsburgs.", '欧洲最佳长枪兵，胜施瓦本战争与诺瓦拉（1513年），败于马里尼亚诺（1515年）：不及法与哈布斯堡。', 'D1', 'peer'),
  'cult': ('B', "Zwingli's Zürich reform and Erasmus's Basel editions: a centre of the Reformation; the Reformed churches spread from Geneva later (G4.2).", '茨温利之苏黎世改革与伊拉斯谟之巴塞尔刊本：宗教改革之一中心；改革宗诸教会后自日内瓦传布（G4.2）。', 'D3', 'g42'),
  'tech': ('C', "Basel's presses were a received craft (G3.1): the ordinary toolkit of its age.", '巴塞尔印刷为传入之工艺（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P02052-02', '0 0 0 0 0', "Tests ordinary: Berthold's imperial reform was the Empire's, not the electorate's (G3); the Peasants' War (1525) passed in weeks.",
  '五项皆属一般：贝特霍尔德之帝国改革属帝国而非选侯国（G3）；农民战争（1525年）数周即平。', {
  'mil': ('C', 'No overrunning before the margrave Albert Alcibiades burned its lands (1552) at the end (G4.1; §4.2 D).', '边伯阿尔布雷希特·亚西比德焚其地（1552年）在阶段末，此前未遭侵夺（G4.1；§4.2 D）。', 'D1', 'noD'),
  'cult': ('B', "The University of Mainz (1477) and Albrecht of Brandenburg's patronage of Grünewald and Cranach: a regional centre (§4.3 B).", '美因茨大学（1477年）与阿尔布雷希特大主教赞助格吕内瓦尔德、克拉纳赫：区域中心。', 'D3', 'fact'),
  'soc': ('C', "The Peasants' War (1525) passed without a toll of about a tenth (G9.2).", '农民战争（1525年）未致约十分之一之死亡（G9.2）。', 'D6', 'notoll')},
  srcs=('peasants_war_1525',))
P('P02053-02', '0 0 0 0 0', "Tests ordinary: Hermann of Wied's reform attempt ended in his deposition (1547) without civil war; the city of Cologne was free (G3).",
  '五项皆属一般：赫尔曼·冯·维德改革之试以被废（1547年）告终，未致内战；科隆城为自由市（G3）。', {
  'mil': ('C', 'Neuss withstood Charles the Bold (1474-1475) at the start; no overrunning before the Cologne War (G4.1; §4.2 D).', '诺伊斯于阶段之初抵御大胆查理（1474—1475年）；科隆战争前未遭侵夺（G4.1；§4.2 D）。', 'D1', 'noD')})
# ---- East Europe
P('P00734-02', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): the khans ruled under Nogai influence.',
  '证据有限；五项无从判读（G5）：诸汗受诺盖左右。', {
  'econ': ('C', 'Volga delta fishing and the transit trade; the slave market lived on raids (G3.1): an ordinary economy.', '伏尔加三角洲之渔业与过境贸易；奴隶市场赖劫掠（G3.1）：一般经济。', 'D2', 'conq')})
# ---- South Europe
P('P00317-17', '0 + 0 0 0', "Administration: the Apostolic Camera's treasurers in the provinces; Integration ordinary: Julius II retook Bologna (1506) and Perugia, but Bologna rose (1511).",
  '行政：宗座财务院司库驻诸省；整合一般：尤利乌斯二世收复博洛尼亚与佩鲁贾，然博洛尼亚1511年复叛。', {
  'econ': ('B', "Tolfa alum, Europe's chief source, and Chigi's Roman bank; the Church's dues are not the state's economy (G3, G8.1).", '托尔法明矾为欧洲主要来源，兼基吉之罗马银行；教会之收入非国家之经济（G3、G8.1）。', 'D2', 'g3'),
  'cult': ('A', "Bramante's St Peter's, the Sistine ceiling and Raphael's Stanze: the High Renaissance, taken up across Europe, with Florence.", '布拉曼特之圣彼得、西斯廷天顶画与拉斐尔诸室：文艺复兴盛期，为全欧所取，与佛罗伦萨并列。', 'D3', 'cmp'),
  'tech': ('C', "Bramante's domes are Culture (G3.1); Rome's presses a received craft: the ordinary toolkit of its age.", '布拉曼特之穹顶属文化（G3.1）；罗马印刷为传入之工艺：当世通行技术。', 'D4', 'g31'),
  'soc': ('C', 'Nepotism is not a livelihood fact (G9); the Sack and plague of 1527 came at the end (G4.1).', '裙带非生计事实（G9）；1527年之劫掠与瘟疫在阶段末（G4.1）。', 'D6', 'rep')})
GENT = ('C', 'Galley fleets are Military (G3.1); portolan charts in the common Mediterranean forms: the ordinary toolkit of its age.', '桨帆船队属军事（G3.1）；波特兰海图循地中海通行之式：当世通行技术。', 'D4', 'g31')
P('P00502-09', '- 0 0 - 0', 'Order and Succession weak: the Fregoso and Adorno factions fought for the dogeship and Giano Fregoso was driven out (1513).',
  '秩序与更替为弱：弗雷戈索与阿多尔诺两派争夺总督之位，贾诺·弗雷戈索被逐（1513年）。', {
  'econ': ('B', "The Casa di San Giorgio's bank and loans to the warring powers: a notable financial house, below Venice and Antwerp.", '圣乔治银行及其对交战诸国之贷款：显著之金融机构，不及威尼斯与安特卫普。', 'D2', 'fact'),
  'mil': PATRON('Held by the Holy League after the French were expelled (1512), French again from 1515', '1512年逐法军后为神圣同盟所据，1515年复归法国'),
  'cult': ('C', *CULC, 'D3', 'lab'),
  'tech': GENT})
P('P00502-10', '0 0 0 0 0', 'Tests ordinary: Antoniotto Adorno ruled under imperial protection after the sack of 1522; no civil war inside the phase.',
  '五项皆属一般：1522年城破后安东尼奥托·阿多尔诺于帝国保护下执政；阶段内无内战。', {
  'mil': PATRON("Sacked by the imperial army (1522) and then held under Charles V's protection", '为帝国军所洗劫（1522年），此后受查理五世保护'),
  'cult': ('C', *CULC, 'D3', 'lab'),
  'tech': GENT})
P('P00509-10', '0 0 0 0 -', 'Integration weak: Pisa in revolt for fifteen years (1494-1509); the Great Council and Soderini\'s life office (1502) worked by rule.',
  '整合为弱：比萨叛离十五年（1494—1509年）；大议会与索德里尼之终身旗手（1502年）循制运作。', {
  'econ': ('B', 'Wool and silk cloth and the banks after the Medici failure (1494): above the ordinary, below Venice and Antwerp.', '美第奇倒台（1494年）后之毛丝织造与银行：高于一般，不及威尼斯与安特卫普。', 'D2', 'fact'),
  'cult': ('A', "Michelangelo's David, Leonardo's and Michelangelo's battle cartoons, Raphael's Florentine years: with Rome, the school of Europe's painters.", '米开朗基罗《大卫》、达·芬奇与米开朗基罗之战争图稿、拉斐尔：与罗马同为欧洲画家之学校。', 'D3', 'cmp')})
P('P00509-12', '0 0 0 0 -', "Integration weak: Volterra, Arezzo and the contado lost to the imperial army; the restored republic's councils worked through the siege.",
  '整合为弱：沃尔泰拉、阿雷佐与郊野失于帝国军；复建之共和国诸议会于围城中照常运作。', {
  'econ': ('D', 'Plague (1527-1528) and the eleven-month siege and blockade (1529-1530) filled most of the phase and broke trade (§4.1 D).', '瘟疫（1527—1528年）与十一月之围城封锁（1529—1530年）占阶段大半，商贸崩坏。', 'D2', 'row'),
  'cult': ('C', *CULC, 'D3', 'lab'),
  'soc': ('C', "Plague and the siege took 20-25% of the city (1527-1531), about 5% of the state's 0.33 million (G9.2 reading 2).", '瘟疫与围城致城中两成至两成半死亡（1527—1531年），约当全邦三十三万人之百分之五。', 'D6', 'cap2')},
  srcs=('florence_epidemic_1527',))
P('P00606-06', '0 0 0 0 0', "Tests ordinary: the Consell de la Terra, the co-princes' courts and the foc i lloc tax; no strength or failure recorded.",
  '五项皆属一般：土地议会、两共治君主之法庭与户税；未见突出或失败。', {
  'mil': ('C', 'A militia only, never overrun; its defence lay with the co-princes, its own rulers (§4.2 D).', '仅有民兵，未遭侵夺；其防务在于两共治君主，即其君主（§4.2 D）。', 'D1', 'noD'),
  'cult': ('C', 'Romanesque parish churches and Catalan letters in the common forms; no work of note.', '罗马式教区教堂与加泰罗尼亚文字循通行之式；无著名作品。', 'D3', 'lab')})
P('P00646-05', '0 0 0 0 0', "Tests ordinary: princes of the house chosen with the boyar council; no civil war recorded before Suleiman's campaign (1538).",
  '五项皆属一般：王族之君与大贵族会议共推；苏莱曼远征（1538年）前未见内战。', {
  'mil': ('C', 'Tribute to the Ottomans from 1503; Rareș won in Transylvania (1529) but lost Obertyn (1531): held its own until 1538.', '1503年起纳贡奥斯曼；拉雷什胜于特兰西瓦尼亚，败于奥贝廷（1531年）：守土至1538年。', 'D1', 'held'),
  'cult': ('B', 'The painted churches of Bukovina (Humor 1530, Moldovița 1532): a unique form, not taken up by other peoples (A test, 2).', '布科维纳彩绘教堂（胡摩尔1530年、摩尔多维察1532年）：独特之形式，未为他族所取。', 'D3', 'local')})
P('P00685-19', '- 0 0 0 -', 'Order and Integration weak: imperial troops held Milan and besieged the duke in his castle (1526); years in exile before 1529.',
  '秩序与整合为弱：帝国军据米兰，围公爵于城堡（1526年）；1529年前流亡多年。', {
  'econ': ('D', 'War across Lombardy (1521-1529), the plague of 1524 and the famine years: fields empty in 1529 (Carew) (§4.1 D).', '伦巴第战事（1521—1529年）、1524年瘟疫与饥年：1529年田野荒芜（卡鲁）。', 'D2', 'row'),
  'mil': PATRON('Besieged and occupied by imperial armies; Francesco II restored by Charles V (1529)', '为帝国军所围并占领；1529年查理五世使弗朗切斯科二世复位'),
  'cult': ('C', *CULC, 'D3', 'lab'),
  'soc': ('C', 'Plague (1524) and famine (1527-1529) recorded without a toll of about a tenth for the duchy (G9.2 reading 1).', '有瘟疫（1524年）与饥荒（1527—1529年）之记载，然公国无约十分之一死亡之计数。', 'D6', 'notoll')},
  srcs=('lombardy_1520s',))
P('P02183-05', '0 0 0 0 0', 'Tests ordinary: Francesco II and Federico II succeeded by rule (1519); an able court is not a test (G10).',
  '五项皆属一般：弗朗切斯科二世与费德里科二世循制相继（1519年）；宫廷能干非检验（G10）。', {
  'econ': ('C', 'Wool and farming of a small duchy; a rich court is not a fact of the economy (G10).', '小公国之羊毛与农业；宫廷富庶非经济之事实（G10）。', 'D2', 'lab'),
  'mil': ('C', "Francesco II led the League at Fornovo (1495) in others' pay: Mantua itself held its own (§4.2 C).", '弗朗切斯科二世受雇统同盟军战于福尔诺沃（1495年）：曼托瓦本身守土自保（§4.2 C）。', 'D1', 'svc'),
  'cult': ('B', "Isabella d'Este's studiolo, Mantegna and Giulio Romano's Palazzo Te: one court's patronage (A test, 3).", '伊莎贝拉·德·埃斯特之书房、曼特尼亚与朱利奥·罗马诺之德泰宫：一廷之赞助（A的检验第3项）。', 'D3', 'court')})
P('P02216-01', '0 0 + 0 0', "Law: Louis XII's Senate of Milan (1499) as the supreme court; Ludovico's return (1500) put down: one strong test.",
  '法令：路易十二设米兰元老院（1499年）为最高法院；1500年卢多维科复返被平：仅一项为强。', {
  'mil': ('C', "The French royal army held the duchy until the Swiss drove it out (1512): the arms were France's (G3).", '法国王军据有公国，至1512年为瑞士人所逐：其兵为法国之兵（G3）。', 'D1', 'g3')})
# ---- West Europe
P('P00339-13', '+ + + + +', 'Order: peace after 1453; Administration: permanent taille and élus; Law: customs codified from 1454; Succession by rule; Integration: Burgundy, Provence, Brittany held.',
  '秩序：1453年后安定；行政：常设人头税；法令：编纂习惯法；更替循制；整合：勃艮第、布列塔尼据守。', {
  'mil': ('A', 'The 1494 artillery train, the gendarmerie and Marignano (1515): with the Habsburgs and Ottomans the strongest powers of its age.', '1494年之炮兵辎重、重骑兵与马里尼亚诺（1515年）：与哈布斯堡、奥斯曼同为当世最强。', 'D1', 'cmp'),
  'cult': ('A', 'Chambord, the Fontainebleau school, Rabelais and the Collège royal: forms taken up across northern Europe, with Italy and the Empire.', '香波堡、枫丹白露画派、拉伯雷与王家学院：其形式为北欧所取，与意大利、帝国并列。', 'D3', 'cmp'),
  'tech': GUNS('The artillery train and the first bastions', '炮兵辎重与早期棱堡')})

# ================================================================ THE REST, BY RULE (Governance cells other than C, C lines naming a weakness, and a few lines)
def Q(sid, tests, gov_en, gov_zh, cells=None, srcs=()):
    assert sid not in REST, sid
    REST[sid] = (tests, gov_en, gov_zh, cells or {}, srcs)
# -- Governance read on the five tests
Q('P00578-09', '0 0 0 0 -', 'Integration weak: Béjaïa and Tripoli lost to Spain (1510) and Algiers to the corsairs; the sultans held Tunis.',
  '整合为弱：贝贾亚与的黎波里失于西班牙（1510年），阿尔及尔失于海盗；诸苏丹仅守突尼斯。')
Q('P00590-06', '0 0 - - 0', "Succession weak: five sultans in 1496-1501; Law weak: al-Ghawri's confiscations; Order held under al-Ghawri (1501-1516).",
  '更替为弱：1496—1501年五易苏丹；法令为弱：古里之抄没；古里在位时秩序得保。')
Q('P00740-04', '0 0 0 0 -', 'Integration weak: the lords of the north and of Marrakesh ruled their own lands; the sultan held Fez.',
  '整合为弱：北方诸领主与马拉喀什各治其地；苏丹仅据非斯。')
Q('P00661-03', '0 0 0 0 -', 'Integration weak: the coastal vassals turned to the Portuguese trade and broke away by 1549.',
  '整合为弱：沿海诸附庸转向葡萄牙贸易，至1549年相继脱离。')
Q('P02287-01', '0 0 0 0 0', 'Tests ordinary: the Awujale beside the Osugbo council; checks on the king are not a test (G10).',
  '五项皆属一般：阿乌贾莱与奥苏格博议会并立；对君主之制衡非检验（G10）。')
Q('P02463-01', '+ 0 0 + +', 'Order: peace among the Five Nations under the Great Law; Succession: clan mothers chose the sachems by rule; Integration: the League held.',
  '秩序：五族依《和平大法》相安；更替：氏族母亲依制推选酋长；整合：联盟长存。')
Q('P00733-07', '- 0 0 - -', 'Order, Succession and Integration weak: after Qasim (1518) rival khans fought and the hordes split.',
  '秩序、更替与整合为弱：卡西姆（1518年）后诸汗相争，诸部分裂。')
Q('P00663-04', '0 0 0 0 +', 'Integration: Dayan Khan reunited the six tümens (1510) under his sons; the other tests ordinary: one strong test.',
  '整合：达延汗统一六万户（1510年）并分封诸子；余项一般：仅一项为强。')
Q('P00678-08', '- 0 0 - -', 'Order, Succession and Integration weak: kings set up and restored by the Ming while Turpan took Hami by turns.',
  '秩序、更替与整合为弱：国王由明扶立复立，吐鲁番屡据哈密。')
Q('P00689-06', '0 0 0 - -', 'Succession and Integration weak: the four tribes under changing leaders after Esen; no civil war over much of the land recorded.',
  '更替与整合为弱：也先后四部首领更迭；未见大范围内战之记载。')
Q('P01567-02', '- 0 0 - -', 'Order, Succession and Integration weak: the Eishō disturbance split the house and the Oyumi kubō ruled as a rival (1518-1538).',
  '秩序、更替与整合为弱：永正之乱分裂家族，小弓公方自立对峙（1518—1538年）。')
Q('P01568-02', '- 0 0 - -', 'Order weak: the Chōkyō war with the Ōgigayatsu (1487-1505); Succession weak: disputes of 1510-1512 and 1531; Integration weak.',
  '秩序为弱：与扇谷之长享之乱（1487—1505年）；更替为弱：家督屡争；整合为弱。')
Q('P01569-02', '- 0 0 0 -', 'Order weak: the Chōkyō war (1487-1505); Integration weak: retainers went over to the Hōjō; weak heads are a label (G10).',
  '秩序为弱：长享之乱（1487—1505年）；整合为弱：家臣投北条；家主孱弱属标签（G10）。')
Q('P01570-01', '0 + 0 0 0', 'Administration: a land survey (1506) and the tiger seal for orders (1518); the other tests ordinary: one strong test.',
  '行政：检地（1506年）与虎印判（1518年）；余项一般：仅一项为强。')
Q('P01571-01', '0 0 + 0 0', 'Law: the Imagawa kana mokuroku (1526), an early domain code; the other tests ordinary: one strong test.',
  '法令：《今川假名目录》（1526年），早期分国法；余项一般：仅一项为强。')
Q('P01575-01', '0 0 0 0 -', 'Integration weak: the kokujin of the provinces kept their lands and changed sides.',
  '整合为弱：诸国国人保有领地，屡易其主。')
Q('P01579-01', '0 0 0 0 0', 'Tests ordinary: leagues of kokujin and temple followers governed Kaga for 43 years; rule without a lord is a label (G10).',
  '五项皆属一般：国人与门徒之一揆治加贺四十三年；无领主之治属标签（G10）。')
Q('P00736-01', '0 0 0 - 0', 'Succession weak: the Taibugid khans contested by Shaybanid rivals.',
  '更替为弱：泰布加诸汗受昔班系争夺。')
Q('P00562-14', '- 0 0 - -', 'Order, Succession and Integration weak: Jalal Khan proclaimed at Jaunpur (1517), Bihar seceded and Daulat Khan called in Babur.',
  '秩序、更替与整合为弱：贾拉勒汗于江布尔称王（1517年），比哈尔自立，道拉特汗引巴布尔入。')
Q('P00648-06', '- 0 0 - -', 'Order, Succession and Integration weak: Bijapur, Ahmadnagar, Berar and Golconda broke away while the Barids held a puppet king.',
  '秩序、更替与整合为弱：比贾布尔、艾哈迈德讷格尔、贝拉尔与戈尔康达相继自立，巴里德家族挟傀儡君主。')
Q('P01381-06', '- 0 0 - -', 'Order, Succession and Integration weak: noble factions set up and deposed sultans again and again.',
  '秩序、更替与整合为弱：贵族派系屡废立苏丹。')
Q('P00289-08', '0 0 0 0 0', "Tests ordinary: Sri Baduga's remembered reign is a label (G10); the treaty with Portugal (1522) is diplomacy, not a test.",
  '五项皆属一般：斯里·巴杜加之盛世记忆属标签（G10）；与葡萄牙订约（1522年）属外交，非检验。')
Q('P00657-02', '0 0 0 0 0', "Tests ordinary: Photisarath's ban on the phi cults is religion, not a test (G10); reigns passed by rule.",
  '五项皆属一般：波提沙拉禁鬼神崇拜属宗教，非检验（G10）；王位循制相传。')
Q('P00662-06', '- 0 0 0 -', 'Order and Integration weak: Prome and Toungoo broke away (1482, 1510) and rebels reached the capital.',
  '秩序与整合为弱：卑谬与东吁自立（1482、1510年），叛军逼近都城。')
Q('P00708-07', '- 0 0 - -', "Order, Succession and Integration weak: the coups of 1509 and 1516, Trần Cảo's rising (1516) and Mạc Đăng Dung's rise.",
  '秩序、更替与整合为弱：1509与1516年之政变、陈暠之乱（1516年）与莫登庸之崛起。')
Q('P00746-01', '0 0 0 0 0', "Tests ordinary: refugees from Ava's wars settled under Mingyi Nyo; a refuge is not a test (G10).",
  '五项皆属一般：阿瓦战乱之难民归于明吉瑜；避难之地非检验（G10）。')
Q('P00409-06', '- 0 0 - 0', "Order weak: the Count's Feud (1534-1536); Succession weak: the interregnum of 1533-1534.",
  '秩序为弱：伯爵之争（1534—1536年）；更替为弱：1533—1534年之空位。')
Q('P00367-14', '- - + 0 0', "Order weak: the Dózsa war (1514); Administration weak: the treasury bankrupt, the nobles keeping the taxes; Law: Werbőczy's Tripartitum (1514).",
  '秩序为弱：多饶之乱（1514年）；行政为弱：国库破产，贵族截税；法令：韦尔伯齐《三部法典》。')
Q('P00716-04', '0 0 0 - 0', 'Succession weak: Sahib Giray left (1524) and Safa Giray was driven out by the nobles (1531).',
  '更替为弱：萨希卜·格莱出走（1524年），萨法·格莱为贵族所逐（1531年）。')
Q('P00510-03', '0 0 0 - 0', "Succession weak: kingship contested within the O'Brien kin and kings often killed.",
  '更替为弱：王位于奥布莱恩宗族内争夺，国王常遭杀害。')
Q('P02085-08', '0 0 0 0 0', 'Tests ordinary: the Estates and Parlement kept under the French crown, with privileges confirmed in 1532.',
  '五项皆属一般：法国王权下保留三级会议与高等法院，1532年确认特权。')
Q('P02092-03', '0 0 + 0 0', 'Law: the sovereign council (1519) and the Fors in Occitan; the other tests ordinary: one strong test.',
  '法令：主权议会（1519年）与奥克语之习惯法；余项一般：仅一项为强。')
Q('P00695-06', '- 0 0 - 0', 'Order and Succession weak: civil war against the minister Medini Rai and the sultan captured by Rana Sanga (1519).',
  '秩序与更替为弱：与大臣梅迪尼·拉伊内战，苏丹为拉纳·桑伽所俘（1519年）。')
Q('P02098-03', '0 0 0 - 0', 'Succession weak: Jean II murdered by his brother (1505) and Lucien by his nephew (1523).',
  '更替为弱：让二世为其弟所杀（1505年），吕西安为其侄所杀（1523年）。')

SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z, k='size': ('C', e, z, 'D10', k)
T31 = lambda e, z, k='g31': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='most': ('C', e, z, 'D10', k)
NOCONTACT = SOCC('No contact epidemic recorded in Muisca lands before the conquest (1537); no famine of a tenth recorded.', '征服（1537年）前穆伊斯卡之地未见接触性疫病记载；未见十分之一之饥荒死亡。', 'notoll')
REST_CELLS = {
 'P00485-03': {'econ': ECC('Pearls and the Red Sea transit; sacked in 1465 and by the Portuguese, not in most years (G4.1).', '珍珠与红海转运；1465年与葡萄牙人两遭劫掠，非多数年份（G4.1）。', 'most')},
 'P00578-09': {'soc': SOCC('Tribal risings are Governance (G9); no famine or toll of about a tenth recorded.', '部落之乱属治理（G9）；未见饥荒或约十分之一之死亡。', 'rep')},
 'P00590-06': {'mil': MILC('Diu (1509) was a fleet lost abroad; Egypt and Syria fell only at the end (1516-1517, G4.1).', '第乌（1509年）乃海外失一舰队；埃及与叙利亚迟至阶段末方失（1516—1517年，G4.1）。')},
 'P00740-04': {'cult': ('C', "Fez's madrasas were Marinid work (G4.2) and Leo Africanus wrote in Rome (G3): no work of the phase of note.", '非斯诸经学院为马林王朝所建（G4.2），利奥·阿非利加努斯著书于罗马（G3）：本期无著名之作。', 'D10', 'g42')},
 'P00766-04': {'mil': MILC('Harried the Portuguese forts of the Sous and Safi without taking one before 1541: held its own (§4.2 C).', '袭扰苏斯与萨菲之葡萄牙要塞，1541年前未下一城：守土自保（§4.2 C）。', 'held'),
               'cult': ('C', *NOEV, 'D9', 'lab')},
 'P00661-03': {'mil': MILC('A large army on paper, but the coastal vassals slipped away: held its own at best (§4.2 C).', '名义上兵多，然沿海诸附庸相继脱离：至多守土自保（§4.2 C）。', 'held')},
 'P02262-01': {'econ': ECC('A walled market town at the caravan crossroads near iron workings: an ordinary economy (§4.1 C).', '近铁矿、居商路交汇之设防市镇：一般经济（§4.1 C）。', 'row')},
 'P02287-01': {'tech': T31("Sungbo's Eredo was dug about 800-1000 (G4.2): the ordinary toolkit of its age.", '松博之埃雷多约掘于800—1000年（G4.2）：当世通行技术。', 'g42')},
 'P02426-01': {'econ': ECC('Mountain refuge farming and raids; small or poor is not a breakdown (G2).', '山中避难地农业与劫掠；狭小贫瘠不等于崩坏（G2）。'),
               'soc': SOCC('The smallpox of 1518-1519 struck Hispaniola before the revolt; no toll in the refuge recorded (G9.2).', '1518—1519年天花袭伊斯帕尼奥拉在起事之前；避难地无死亡计数（G9.2）。', 'notoll')},
 'P02451-02': {'cult': ('C', "Iximche's temples in the common highland Maya forms; the Annals were written after 1571 (G4.2).", '伊希姆切之神庙循高地玛雅通行之式；《年鉴》成书于1571年后（G4.2）。', 'D10', 'g42'),
               'soc': ('D', 'The Annals record the plague of 1520 killing many in Kaqchikel lands; the phase ran on to 1524.', '《年鉴》记1520年瘟疫于卡克奇克尔之地多所杀伤；阶段延续至1524年。', 'D6', 'contact')},
 'P02463-01': {'mil': MILC('Limited evidence; war parties against the Hurons and Algonquians: held its own (§4.2 C).', '证据有限；对休伦与阿尔冈昆之战队：守土自保（§4.2 C）。', 'held'),
               'cult': ('C', 'The Great Law is Governance (G3.1); the Condolence rite and wampum: no work taken up beyond the League.', '《和平大法》属治理（G3.1）；吊唁仪式与贝珠：未传及联盟之外。', 'D10', 'g31'),
               'soc': SOCC('Clan mothers choosing sachems is Governance, not a livelihood fact (G9.3); no famine or epidemic recorded before 1609.', '氏族母亲推选酋长属治理，非生计事实（G9.3）；1609年前未见饥荒或疫病记载。', 'liv')},
 'P02414-02': {'mil': MILC("Fell to Jiménez de Quesada's 200 Spaniards only at the end (1537, G4.1).", '迟至阶段末方为希门尼斯·德·克萨达之二百西班牙人所灭（1537年，G4.1）。'),
               'soc': NOCONTACT},
 'P02415-01': {'soc': NOCONTACT},
 'P00733-07': {'mil': MILC('Qasim held the grasslands to the Urals until 1518; the civil wars after are Governance, and the Nogais and Moghuls beat his heirs (G4.1).', '卡西姆据草原至1518年；其后内战属治理，诺盖与蒙兀儿败其后嗣（G4.1）。')},
 'P00639-03': {'econ': ECC('Sakai, Iwami silver and the Portuguese trade lay in daimyo and merchant hands (G3); the shogunate lived on Kyoto tolls.', '堺、石见银与葡萄牙贸易在大名与商人之手（G3）；幕府赖京都关钱。', 'g3'),
               'mil': ('D', 'Shoguns driven from Kyoto by the Hosokawa and Miyoshi and restored by Ōuchi arms (1508) (§4.2 D: patron named).', '将军为细川与三好逐出京都，赖大内之兵复位（1508年）（§4.2 D：写明庇护者）。', 'D10', 'patron'),
               'tech': T31('Cupellation (1533) and the Tanegashima guns (1543) were received techniques used in daimyo lands (G3.1, G3).', '灰吹法（1533年）与种子岛铳（1543年）为传入之技术，行于大名领内（G3.1、G3）。', 'adopt'),
               'soc': SOCC('Famines and war recorded without a measured toll of about a tenth (G9.2); peasant leagues are Governance.', '有饥荒与战乱之记载，然无约十分之一死亡之计数（G9.2）；一揆属治理。', 'notoll')},
 'P01567-02': {'mil': MILC('The Eishō split and the Oyumi rival are Governance (G3.1); reliance on the Hōjō came after 1538 (G4.1).', '永正之分裂与小弓对立属治理（G3.1）；倚赖北条在1538年后（G4.1）。', 'civ')},
 'P01572-01': {'soc': SOCC("Famines in Kai are recorded without a toll of about a tenth (G9.2); Nobutora's expulsion is Governance.", '甲斐有饥荒之记载，然无约十分之一死亡之计数（G9.2）；信虎被逐属治理。', 'notoll')},
 'P01573-01': {'soc': SOCC('Civil war in Echigo is Governance; no famine or toll of about a tenth recorded (G9).', '越后内战属治理；未见饥荒或约十分之一之死亡（G9）。', 'rep')},
 'P01579-01': {'soc': SOCC('Commoners sitting in the leagues is a political fact, not a livelihood fact (G9, G9.3).', '平民参与一揆属政治事实，非生计事实（G9、G9.3）。', 'liv')},
 'P00648-06': {'mil': MILC("The provinces' secession is Governance (G3.1); no outside power overran the realm (§4.2 D).", '诸省自立属治理（G3.1）；未遭外敌侵夺（§4.2 D）。', 'civ'),
               'cult': ('C', "Bidar's court culture was inherited prestige (G3): no work of the phase of note.", '比德尔宫廷文化乃承袭之余荫（G3）：本期无著名之作。', 'D10', 'g3')},
 'P00694-07': {'econ': ECC("Silver tankas and the rice of eastern Bengal's lowlands: an ordinary agrarian economy (§4.1 C).", '银坦卡与东孟加拉低地之稻米：一般农业经济（§4.1 C）。', 'row')},
 'P01719-02': {'econ': ECC('Smiths and artisans prized by the Ahom victors: crafts in common use, an ordinary economy.', '为阿洪胜利者所重之铁匠与工匠：工艺通行，一般经济。', 'row'),
               'tech': T31('Hand-cannon and great guns are Military and received (G3.1): the ordinary toolkit of its age.', '手铳与巨炮属军事，且为传入（G3.1）：当世通行技术。')},
 'P00738-05': {'mil': MILC('Repelled Ligor (1500) once and joined the fight against the Portuguese: held its own (§4.2 C).', '击退六坤一次（1500年），参与抗葡：守土自保（§4.2 C）。', 'held')},
 'P00657-02': {'mil': MILC('The Đại Việt sack (1479) opened the phase; later wars with Lan Na drawn: held its own (§4.2 C).', '大越之劫（1479年）开启本阶段；其后与兰纳之战未分胜负：守土自保（§4.2 C）。', 'held')},
 'P00708-07': {'cult': ('C', 'Court letters continued older forms (G3): no work of the phase of note.', '宫廷文学承袭旧式（G3）：本期无著名之作。', 'D10', 'g3')},
 'P00728-01': {'cult': ('C', 'Islamic law is Governance and the founding a label (G3.1, G10); no work of note.', '伊斯兰法属治理，立国属标签（G3.1、G10）；无著名作品。', 'D10', 'lab')},
 'P00367-14': {'mil': MILC('Belgrade (1521) and Mohács (1526) fell only at the end (G4.1); the southern forts held before.', '贝尔格莱德（1521年）与莫哈奇（1526年）之失皆在阶段末（G4.1）；此前南方诸堡得守。'),
               'cult': ('B', 'The Bakócz chapel at Esztergom (1507), a Renaissance work; the Tripartitum is Law, under Governance (G3.1).', '埃斯泰尔戈姆之巴科茨礼拜堂（1507年），文艺复兴之作；《三部法典》属法令，计入治理（G3.1）。', 'D10', 'g31')},
 'P00716-04': {'econ': ECC("The Volga trade, drawn away to Moscow's Makaryev fair (1524): an ordinary economy (§4.1 C).", '伏尔加贸易为莫斯科之马卡里耶夫集市（1524年）所夺：一般经济（§4.1 C）。', 'row')},
 'P02010-03': {'econ': ECC('One trade treaty with Pskov (1474) is not a rich economy (G10): an ordinary economy.', '与普斯科夫之一纸贸易条约（1474年）非富庶之证（G10）：一般经济。', 'lab'),
               'mil': MILC('Fell to Ivan IV only at the end (1558, G4.1).', '迟至阶段末方为伊凡四世所陷（1558年，G4.1）。')},
 'P01424-02': {'mil': MILC("The Great Captain's victories (1503) were Spain's and opened the phase (G3): held its own after.", '大将军之胜（1503年）属西班牙且开启本阶段（G3）：此后守土自保。', 'g3')},
 'P02175-01': {'soc': SOCC('Famine and war damage under the blockade, but no toll of about a tenth recorded (G9.2).', '封锁下有饥荒与战祸，然无约十分之一死亡之计数（G9.2）。', 'notoll')},
 'P00510-03': {'mil': MILC('Raids on Ormond and Leinster and defeat at Knockdoe (1504): held its own (§4.2 C).', '袭奥蒙德与伦斯特，诺克多之战败北（1504年）：守土自保（§4.2 C）。', 'held')},
 'P00676-07': {'econ': ('B', 'Burhanpur textiles and the route inland from Surat: a rich regional trade centre (§4.1 B).', '布尔汉布尔纺织与自苏拉特入内陆之商路：富庶之区域商贸中心（§4.1 B）。', 'D9', 'reg')},
 'P02470-01': {'mil': MILC("Mataram's six-year war on Giri came after the phase (G4.2); no overrunning in it (§4.2 D).", '马打兰对吉里之六年战争在本阶段之后（G4.2）；阶段内未遭侵夺（§4.2 D）。', 'noD'),
               'cult': ('B', "Sunan Giri's school, where rulers of Ternate and other ports sought Islam and legitimation: a centre of its own seas.", '苏南·吉里之学府，特尔纳特等港之君于此求教与受认可：其所在海域之中心。', 'D9', 'reg')},
 'P02098-03': {'cult': ('C', 'A castle town of a few thousand; small is not D (§4.3 D asks for a mainly oral culture).', '数千人之堡镇；狭小不等于D（§4.3 D指以口述为主之文化）。', 'D10', 'size')},
}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
for _sid in ('P02451-02',):
    t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], t[3], ('kaqchikel_plague_1520',))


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

# The first session of E07 = phases with their mid-year from 1500 up to, not including, 1530 (anchor 25 already on 4.2)
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 1500 <= (int(p["start"]) + int(p["end"])) / 2 < 1530
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1', '4.2', '4.3'))
assert len(SCOPE) == 159, len(SCOPE)
assert len(FIRST) == 48 or PROBE, len(FIRST)
FS = {r['phase_id'] for r in __import__('csv').DictReader(open(os.path.join('..', 'notes', 'review', 'S416-M1e-first-set.csv'), encoding='utf-8-sig')) if r['first_set'] == 'True'}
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
        en_parts.append('Ladder rung of E07, read to the ladder (D7 a); the ladder is closed at the M1e close.'); zh_parts.append('E07阶梯之一级，依阶梯判读（D7 a）；阶梯于M1e收尾时定稿。')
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


