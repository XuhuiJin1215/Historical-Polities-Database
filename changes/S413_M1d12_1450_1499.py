"""S413 — Stage M1d-12: re-grade of the phases with their mid-year from 1450 up to, not including, 1500 (ladder era
E06, fourth and last session) under rubric v4.1.

Scope (roadmap Stage M1, M1d; S401 D0-D4 a). 212 phases have their mid-year from 1450 to 1499, none on 4.x. Anchor 4
(Joseon 1392-1592, mid-year 1492) is left for the M1d close with its G4.6 question (S401 D3, D4), so 211 rows are
rewritten. First set, all six dimensions read: 76 phases (the S401 list without the anchor), four of them ladder rungs
(Ming 1449-1521, Florence 1434-1494, the Inca 1438-1493, the Aztecs 1469-1502). The other 135 follow by rule. Anchor 25
(the Inca 1493-1527, mid-year 1510) is read with E06 as a rung (S401 D2); its proposed grades go to the M1d close in the
report (S401 D3), and no row of it changes here. Every touched row records rubric 4.1 and a note naming the session,
the Governance tests and the G8.3 result, each changed or re-worded cell with its decision and reason, and the source
keys (Xuhui's standing instruction, S379). This file keeps the earlier sessions' rule tables and adds its own.

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-04-S413-M1d12-1450-1499.md):
  D1  Military, the A test: A kept for Castile 1474-1516 (Granada, Naples; with the Ottomans and France); A->B for
      Hungary under Matthias, Gujarat, the Gajapatis, Moldavia, Skanderbeg, the Le, Jolof, Songhai, the Inca and the
      Aztecs; B->C where the fame was won in others' service, at the end, or in a drawn war; D kept with the patron named.
  D2  Economy: A for Ming 1449-1521 (the ladder), Florence, Gujarat, Milan x2, Malacca 1488-1511 and Burgundy 1467-1477
      with their comparisons; A->B for Vijayanagara, Kozhikode, Ragusa, Castile, Malacca 1459-1488, the Inca and the
      Aztecs; B->C for labels and tribute (G3.1, G10).
  D3  Culture: A for Ming 1449-1521 (the ladder), Florence, the Timurids under Husayn Bayqara and Burgundy 1467-1477;
      A->B for one court, one scholar or one book (Hungary, the Mamluks, Mewar, Malwa, Urbino, Ferrara, Mantua, Naples,
      Milan 1476-1499, the Papal States, Castile, Ethiopia, Malacca x2, Burgundy 1477-1506, the Inca, the Aztecs).
  D4  Technology: no A; Ming 1449-1521 C->B (the ladder: porcelain); B->C for forts, guns, fleets, buildings and
      received crafts.
  D5  Governance, first set: every line in the five-test form, grade by G8.3 (A kept for Castile and the Le; A->B for
      Hungary, Ayutthaya, Malacca 1459-1488 and Burgundy 1467-1477; Ming 1449-1521 C->B, the ladder).
  D6  Social welfare: Castile D->C (the expulsion of 1492 under a tenth); Ming 1449-1521 C->B (mobility, the ladder);
      the Aztecs B (schools); labels and lone foundations are not B.
  D7  The rungs: Ming 1449-1521, Florence 1434-1494, the Inca 1438-1493 and the Aztecs 1469-1502 to the ladder.
  D8  Long phases and splits: no split (the ladder's Inca split at 1471 not proposed: see the report); the four phases
      over 150 years already carry a "Long phase:" note; Joseon left with anchor 4.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (135 phases).
  D11 Versions and what waits (documents only): anchor 25 read as an E06 rung, its grades proposed for the close.
Run from the repo root:  python changes/S413_M1d12_1450_1499.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S413'
PART = 'M1d-12'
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

# ================================================================ FIRST SET (76 phases; anchor 4, Joseon, left for the close)
# ---- Central America (region out of contact: B goes to its leader, the Triple Alliance)
P('P00623-02', '0 + 0 0 +', 'Administration: officials for each task under the cazonci (Relación de Michoacán); Integration: Otomí and Matlatzinca settlers held the frontier.',
  '行政：卡宗齐之下各司其职之官（《米却肯纪事》）；整合：奥托米与马特拉津卡移民戍守边疆。', {
  'econ': ('C', 'Tribute, markets and copper goods; the region\'s richest economy was the Triple Alliance: an ordinary economy (G1).', '贡赋、市场与铜器；本区域首富为三城同盟：一般经济（G1）。', 'D2', 'lead'),
  'mil': ('B', 'Beat the Triple Alliance\'s army (1479) and held a fortified frontier: hegemony in west Mexico, below the era\'s strongest.', '击败三城同盟之军（1479年），据守设防边疆：称雄墨西哥西部，未及当世最强。', 'D1', 'peer'),
  'cult': ('C', 'The yácatas of Tzintzuntzan, one city\'s temple platforms, without a script; B in the region goes to the Triple Alliance (G1).', '钦聪灿之亚卡塔台基乃一城之神庙，无文字；区域之B归三城同盟（G1）。', 'D3', 'lead'),
  'tech': ('C', 'Copper and bronze working, the best in Mexico, beside stone tools, no wheel, draught animals or script (G1).', '铜与青铜工艺为墨西哥之冠，然仍用石器，无车轮、役畜与文字（G1）。', 'D4', 'world'),
  'soc': ('C', 'Limited evidence; no famine or toll of about a tenth recorded among the farmers and frontier settlers.', '证据有限；农户与边疆移民中未见饥荒或约十分之一之死亡。', 'D9', 'lab')})
P('P00707-04', '0 + + 0 0', "Administration: calpixque collectors and tribute registers for 38 provinces; Law: Moctezuma I's laws and the judges of the tecalli; subject cities kept their rulers.",
  '行政：征贡官与三十八省贡册；法令：蒙特祖马一世之法与法庭之审判官；属城保留其君。', {
  'econ': ('B', "Tenochtitlan's chinampas and the Tlatelolco market, the largest of the Americas: first of the Americas, below Ming and Venice (the ladder).", '特诺奇蒂特兰之浮田与特拉特洛尔科市场为美洲之最：美洲之首，未及明与威尼斯（阶梯）。', 'D2', 'oos'),
  'mil': ('B', "Ahuitzotl's conquests to Soconusco, but Axayacatl routed by the Purépecha (1479): first in Mexico, with arms of stone (the ladder).", '阿维索特尔征至索科努斯科，然阿萨亚卡特尔败于普雷佩查（1479年）：墨西哥之首，兵器为石（阶梯）。', 'D1', 'oos'),
  'cult': ('B', 'The Templo Mayor enlarged (1487) and Nahuatl poetry: the model of central Mexico, not taken up beyond it (the ladder).', '大神庙扩建（1487年）与纳瓦特尔诗歌：墨西哥中部之楷模，未传至区域以外（阶梯）。', 'D3', 'oos'),
  'tech': WORLD,
  'soc': ('B', 'A telpochcalli school in every calpolli for commoner boys, the calmecac for nobles: schooling above the ordinary of its age.', '各街区设青年之家教平民子弟，贵族入卡尔梅卡克：教育高于当世一般。', 'D6', 'school')},
  srcs=('aztec_schools',))
# ---- Central Asia
P('P00666-06', '0 + 0 0 -', "Administration: Nava'i's keeping of the seal and the diwan of Herat; Integration weak: Badi al-Zaman and his brothers in revolt from 1497.",
  '行政：纳瓦依掌印与赫拉特之迪万；整合为弱：巴迪·扎曼诸子自1497年起反叛。', {
  'econ': ('B', "Herat's bazaars, workshops and caravan trade: rich, below Ming, Cairo and Venice (the ladder's Timurid rung).", '赫拉特之市集、工坊与商队贸易：富庶，未及明、开罗与威尼斯（阶梯帖木儿一级）。', 'D2', 'ladE6'),
  'cult': ('A', "Nava'i's Chagatai poetry, Jami and Bihzad's painting: models for Ottoman, Safavid, Uzbek and Mughal letters and art, with Florence and Ming.", '纳瓦依之察合台诗、贾米与比赫扎德之画：奥斯曼、萨法维、乌兹别克与莫卧儿所宗，与佛罗伦萨、明并列。', 'D3', 'cmp'),
  'soc': ('B', "Nava'i's endowed madrasas, the Shifa'iyya hospital and baths in Herat: schooling and care above the ordinary in the capital.", '纳瓦依于赫拉特捐建经学院、希法医院与浴场：都城之教育与济助高于一般。', 'D6', 'livup')})
P('P01791-01', '0 0 0 0 -', "Integration weak: Khoja Ahrar and the amirs held the sultan's lands as their own; Herat and the Moghuls beyond his reach.",
  '整合为弱：和卓阿赫拉尔与诸埃米尔视苏丹之地如己有；赫拉特与蒙兀儿非其所能及。', {
  'econ': ('C', "Samarkand and Bukhara on the caravan routes and Khoja Ahrar's estates; no trade above the ordinary recorded (G10).", '撒马尔罕与布哈拉居商路，和卓阿赫拉尔广有田产；未见超乎一般之贸易（G10）。', 'D2', 'lab'),
  'cult': ('C', "Khoja Ahrar's Naqshbandi circle at Samarkand; its madrasas were Ulugh Beg's (G4.2): no work of the phase of note.", '撒马尔罕和卓阿赫拉尔之纳克什班迪门人；经学院为兀鲁伯所建（G4.2）：本期无著名之作。', 'D3', 'g42')})
# ---- Central Europe
P('P00367-13', '0 + + 0 0', 'Administration: the treasury reform of 1467 ended noble exemptions; Law: the Decretum Maius (1486); a Transylvanian revolt (1467) put down.',
  '行政：1467年财政改革废贵族豁免；法令：《大法令》（1486年）；1467年特兰西瓦尼亚之乱平定。', {
  'econ': ('B', 'Kremnica gold and the copper of the Slovak mines, taxed by the new treasury: above the ordinary, below Italy and Flanders.', '克雷姆尼察之金与斯洛伐克诸矿之铜，由新国库征税：高于一般，未及意大利与佛兰德。', 'D2', 'ladE6'),
  'mil': ('B', 'The Black Army, about 28,000, took Moravia, Silesia and Vienna (1485) and held the Ottomans: hegemony among neighbours, below the Ottomans.', '黑军约两万八千，取摩拉维亚、西里西亚与维也纳（1485年），抗衡奥斯曼：称雄邻近，未及奥斯曼。', 'D1', 'peer'),
  'cult': ('B', "The Bibliotheca Corviniana and Italian masters at Buda: one court's Renaissance, above the ordinary.", '科维努斯图书馆与布达之意大利匠师：一廷之文艺复兴，高于一般。', 'D3', 'court'),
  'tech': ('C', "Printing at Buda (1473) was a received technique and Buda's palaces are Culture (G3.1): the ordinary toolkit of its age.", '布达印刷（1473年）为传入之技术，布达宫殿属文化（G3.1）：当世通行技术。', 'D4', 'adopt')},
  srcs=('matthias_reforms',))
P('P00575-07', '0 0 0 0 0', 'Tests ordinary: the grand master ruled from Königsberg as a Polish vassal (1466); no civil war or broken succession recorded.',
  '五项皆属一般：大团长以波兰附庸之身治于柯尼斯堡（1466年）；未见内战或继承断裂。', {
  'mil': PATRON('A Polish fief after the Second Peace of Thorn (1466), beaten again in 1519-1521', '第二次托伦和约（1466年）后为波兰封臣，1519—1521年再败')})
# ---- East Africa
P('P00425-07', '- 0 0 - -', 'Order, Succession and Integration weak: emirs made and unmade sultans, a pretender fought the throne and the mainland governors broke away.',
  '秩序、更替与整合为弱：埃米尔废立苏丹，觊觎者争位，大陆诸总督自立。', {
  'econ': ('C', 'The Sofala gold trade declining and tribute paid to Vasco da Gama (1502): no trade above the ordinary.', '索法拉黄金贸易衰退，1502年向达伽马纳贡：无超乎一般之贸易。', 'D2', 'row'),
  'mil': PATRON('Paid tribute to Vasco da Gama under his guns (1502) and was taken by Almeida (1505)', '于达伽马炮口下纳贡（1502年），1505年为阿尔梅达所占'),
  'cult': ('C', 'Mosques and Arabic learning in the common forms of East African ports; no Swahili writing of these years survives (G10).', '清真寺与阿拉伯语学问循东非诸港通行之式；此期无斯瓦希里文献传世（G10）。', 'D3', 'lab'),
  'tech': ('C', 'Coral-stone building is Culture and the dhow a received craft (G3.1): the ordinary toolkit of its age.', '珊瑚石建筑属文化，独桅帆船乃传承之船（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00602-10', '0 + 0 0 +', 'Administration: royal officials in place of hereditary governors; Integration: Gomit (1445) and Adal\'s tribute kept the south; purges of nobles and monks.',
  '行政：以王命官员取代世袭总督；整合：戈米特之捷（1445年）与阿达尔之贡使南方归附；清洗贵族与修士。', {
  'econ': ('C', 'Tribute of the south is Military (G3.1); plough farming and royal markets: an ordinary economy.', '南方之贡赋属军事（G3.1）；犁耕与王家市场：一般经济。', 'D2', 'conq'),
  'mil': ('B', "Destroyed Badlay's army at Gomit (1445) and made Adal tributary: hegemony in the Horn, below the era's strongest.", '戈米特之战（1445年）歼巴德莱之军，令阿达尔纳贡：称雄非洲之角，未及当世最强。', 'D1', 'peer'),
  'cult': ('B', "Zara Yaqob's Mats'hafa Berhan, the councils and the envoys to Florence (1441): one church's letters, not taken up abroad.", '扎拉·雅各布之《光明之书》、诸会议与遣使佛罗伦萨（1441年）：一国教会之文，未传于外。', 'D3', 'local')})
# ---- East Asia
P('P00664-06', '0 + + 0 +', 'Administration: Yellow Registers, the Censorate and examined officials; Law: the Ming Code and Wenxing tiaoli (1500); Integration: the 1510-1519 risings put down.',
  '行政：黄册、都察院与科举官僚；法令：《大明律》与《问刑条例》；整合：1510—1519年诸乱皆平。', {
  'econ': ('A', 'Silver taxes, Jiangnan cotton and silk and Jingdezhen ware: the largest integrated market of its age, with Venice and Cairo (the ladder).', '白银纳税、江南棉丝与景德镇瓷：当世最大之统一市场，与威尼斯、开罗并列（阶梯）。', 'D2', 'rung'),
  'mil': ('B', 'Held Beijing after Tumu (1449), struck the Mongol camps at Hongyanchi (1473) and the Jianzhou Jurchens: above the ordinary, below the Ottomans.', '土木之变后守北京（1449年），红盐池（1473年）捣蒙古营帐，征建州女真：高于一般，未及奥斯曼。', 'D1', 'rung'),
  'cult': ('A', "Wu school painting and Ming forms taken up in Joseon, Japan (Sesshū in China, 1467-1469) and Đại Việt: with Florence and Herat.", '吴门画派与明之典范为朝鲜、日本（雪舟1467年入明）与大越所取：与佛罗伦萨、赫拉特并列。', 'D3', 'rung'),
  'tech': ('B', 'Jingdezhen porcelain, unmatched anywhere, with Chenghua doucai enamels (1465-1487): one field at the frontier, without the earlier ships (the ladder).', '景德镇瓷天下无匹，成化斗彩（1465—1487年）：一域居前沿，已无前期之宝船（阶梯）。', 'D4', 'rung'),
  'soc': ('B', 'Examinations drew about half their graduates from families without degree holders (Ho), with county and community schools: mobility above the ordinary.', '科举及第者约半数出自无功名之家（何炳棣），兼有府县学与社学：上升通道高于一般。', 'D6', 'mob')},
  srcs=('ming_1449_1521',))
# ---- East Europe
P('P00718-04', '0 0 0 0 0', "Tests ordinary: Meñli Giray deposed (1476) and restored under Ottoman suzerainty (1478); the beys' council shared rule.",
  '五项皆属一般：明里·格莱被废（1476年），于奥斯曼宗主下复位（1478年）；贝伊议会共治。', {
  'econ': ('C', "Caffa was Ottoman from 1475 (G3); herding, raids and the captive trade are Military and herding (G3.1): an ordinary economy.", '卡法自1475年属奥斯曼（G3）；畜牧、劫掠与俘虏贸易属军事与畜牧（G3.1）：一般经济。', 'D2', 'g3'),
  'mil': ('B', 'Destroyed the Great Horde (1502) and raided Poland and Lithuania to Kiev (1482): hegemony over the Black Sea grasslands, below the Ottomans.', '灭大帐汗国（1502年），掠波兰、立陶宛至基辅（1482年）：称雄黑海草原，未及奥斯曼。', 'D1', 'peer')})
P('P02008-05', '0 0 0 0 -', "Integration weak: the bishops and the towns of the Confederation each governed themselves; the war with Riga (1481-1491) filled ten of ninety years (G4.1).",
  '整合为弱：联邦之主教与城市各自为政；与里加之战（1481—1491年）仅占九十年之十（G4.1）。', {
  'econ': ('C', "Riga, Reval and Dorpat were self-governing Hanse towns (G3); the Order's estates sold grain: an ordinary economy.", '里加、雷瓦尔与多尔帕特为自治之汉萨城市（G3）；骑士团庄园输出谷物：一般经济。', 'D2', 'g3'),
  'mil': ('C', "Plettenberg's wins at Seritsa and Smolino (1501-1502) kept the border against Moscow: held its own (§4.2 C).", '普勒滕贝格塞里察与斯莫利诺之捷（1501—1502年）守住边界：守土自保（§4.2 C）。', 'D1', 'held'),
  'tech': CASTLE1})
# ---- North Africa
P('P00590-11', '0 0 0 0 0', "Tests ordinary: Qaitbay ruled 28 years, but mamluk riots and confiscations recurred; Syria held and the succession passed in 1496.",
  '五项皆属一般：卡特巴伊在位二十八年，然马穆鲁克兵变与籍没时起；叙利亚未失，1496年传位。', {
  'econ': ('B', "The spice trade through Alexandria and Jidda with Venice: above the ordinary, below Venice and Ming, under fiscal strain.", '经亚历山大与吉达与威尼斯之香料贸易：高于一般，未及威尼斯与明，财政拮据。', 'D2', 'ladE6'),
  'mil': ('B', 'Beat the Ottomans at Adana (1486) and Ağaçayırı (1488): hegemony in Syria and Cilicia, below the era\'s strongest.', '于阿达纳（1486年）与阿加恰伊尔（1488年）胜奥斯曼：称雄叙利亚与奇里乞亚，未及当世最强。', 'D1', 'peer'),
  'cult': ('B', "Qaitbay's mosques and madrasas and al-Suyuti's works: one patron and one scholar, above the ordinary, below Florence and Herat.", '卡特巴伊之清真寺与经学院及苏尤提之作：一位赞助人与一位学者，高于一般，未及佛罗伦萨与赫拉特。', 'D3', 'one'),
  'tech': EGYT})
# ---- South Africa
P('P00705-01', '0 0 0 0 0', 'Tests ordinary: a Torwa king at Khami with provincial chiefs and tributaries; no revolt recorded before the Mutapa war.',
  '五项皆属一般：卡米之托尔瓦王统领各省酋长与附庸；穆塔帕之战以前未见叛乱。', {
  'econ': ('C', 'Gold, cattle and copper traded through Mutapa and the coast: an ordinary economy for its age.', '黄金、牛与铜经穆塔帕与海岸交易：当世一般经济。', 'D2', 'row'),
  'cult': ('B', "Khami's terraced stone enclosures with chequer-pattern walls: one capital's distinctive building, above the ordinary.", '卡米之阶台石垣与方格纹墙：一都独特之营建，高于一般。', 'D3', 'g31'),
  'tech': ('C', "Mortarless stone walling is credited under Culture (G3.1): iron and cattle, the ordinary toolkit of its age.", '无灰浆石墙计入文化（G3.1）：铁器与畜牛，当世通行技术。', 'D4', 'g31')})
P('P00711-06', '0 0 0 0 0', 'Tests ordinary: Mutota and Matope ruled through vassal kings of Barue, Teve and Manyika, outside its own administration (G8.1).',
  '五项皆属一般：穆托塔与马托佩经巴鲁埃、特韦、马尼卡诸附庸王统治，不在自有行政之内（G8.1）。', {
  'econ': ('B', 'Gold and ivory sent to Sofala and the Zambezi fairs: first of southern Africa, below the era\'s leaders.', '黄金与象牙输往索法拉与赞比西集市：南部非洲之首，未及当世领先者。', 'D9', 'reg'),
  'mil': ('B', "Matope's conquests of the Tavara and Tonga lands to the Zambezi valley: hegemony among neighbours.", '马托佩征服塔瓦拉与通加之地至赞比西河谷：称雄邻近。', 'D9', 'fact'),
  'tech': ('C', 'Few stone enclosures and iron, cattle and gold-panning in common use: the ordinary toolkit of its age.', '石垣寥寥，铁器、畜牛与淘金皆通行：当世通行技术。', 'D4', 'adopt')})
P('P00711-07', '- 0 0 - 0', 'Order and Succession weak: Changamire killed the king and 21 sons and held the throne until killed in turn (1494).',
  '秩序与更替为弱：昌加米雷杀国王及其二十一子，据位至1494年被杀。', {
  'econ': ('B', 'Gold and ivory still sent to Sofala and the Zambezi fairs in the four years: first of southern Africa, below the leaders.', '四年间黄金与象牙仍输往索法拉与赞比西集市：南部非洲之首，未及领先者。', 'D9', 'reg'),
  'tech': ('C', 'Few stone enclosures and iron, cattle and gold-panning in common use: the ordinary toolkit of its age.', '石垣寥寥，铁器、畜牛与淘金皆通行：当世通行技术。', 'D4', 'adopt')})
# ---- South America (region out of contact)
P('P00715-01', '0 + 0 0 +', 'Administration: the decimal hierarchy and khipu census; Integration: mitma resettlement and the roads held the conquests; Law ordinary: custom under inspectors.',
  '行政：十进制官僚与结绳户口；整合：迁民与驿道维系所征之地；法令一般：督察之下行习惯法。', {
  'econ': ('B', 'Terraces, storehouses and the labour tax fed a large surplus: first of the Andes, not level with Ming or Venice (the ladder).', '梯田、仓储与劳役税产出丰厚剩余：安第斯之首，未及明与威尼斯（阶梯）。', 'D2', 'oos'),
  'mil': ('B', 'Conquered the Andes from Quito to central Chile, Chimor included (c. 1470), with bronze and stone arms: first of the Andes (the ladder).', '以青铜与石兵征服自基多至智利中部之安第斯，奇穆亦在其中（约1470年）：安第斯之首（阶梯）。', 'D1', 'oos'),
  'cult': ('B', "Cusco rebuilt, Sacsayhuamán and the sun cult, with Quechua spread by conquest: the Andes' model, without a script (the ladder).", '重建库斯科、萨克塞瓦曼与太阳崇拜，克丘亚语随征服而传：安第斯之典范，无文字（阶梯）。', 'D3', 'oos'),
  'tech': ('C', 'Roads, terracing and khipu records beside bronze and stone tools, no iron, wheel or script (G1; the ladder).', '驿道、梯田与结绳记录，然用青铜与石器，无铁器、车轮与文字（G1；阶梯）。', 'D4', 'world'),
  'soc': ('B', 'Storehouses (qollqa) along the roads fed labourers, soldiers and the needy in bad years: relief above the ordinary.', '沿驿道之仓储供养役夫、兵士与荒年之贫者：赈济高于一般。', 'D9', 'fact')})
# ---- South Asia
P('P00255-10', '0 0 0 - 0', 'Succession weak: Kumbha murdered by his son Udaysimha (1468), who was driven out by Raimal (1473).',
  '更替为弱：昆巴为其子乌代辛格所弑（1468年），后者为赖马尔所逐（1473年）。', {
  'econ': ('B', "Zawar's silver, lead and zinc mines and the trade between Gujarat and Hindustan: above the ordinary.", '扎瓦尔之银、铅、锌矿与古吉拉特、印度斯坦间之贸易：高于一般。', 'D9', 'fact'),
  'mil': ('B', 'Kumbha beat Mahmud Khalji of Malwa and the Gujarat sultans and held Mewar: hegemony among its neighbours.', '昆巴败马尔瓦之马哈茂德·卡尔吉与古吉拉特诸苏丹，保有梅瓦尔：称雄拉其普特诸邦。', 'D9', 'fact'),
  'cult': ('B', "Kumbha's Vijay Stambha, the Ranakpur temple and his music treatises: one realm's art and letters, not taken up beyond its neighbours.", '昆巴之胜利塔、拉纳克普尔神庙与乐论：一国之艺文，未传至邻邦以外。', 'D3', 'local'),
  'tech': ('C', 'Kumbhalgarh and the other forts are Military (G3.1): the ordinary toolkit of its age.', '昆巴尔格尔等城堡属军事（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00562-12', '0 0 0 0 -', 'Integration weak: the Afghan clan chiefs held their lands as peers of the sultan; Jaunpur annexed (1479).',
  '整合为弱：阿富汗诸氏族首领与苏丹分庭抗礼，各据其地；兼并江布尔（1479年）。', {
  'mil': ('B', 'Beat the Sharqis and annexed Jaunpur (1479) after a generation of war: hegemony in the Ganges plain.', '历一代之战败夏尔基王朝，兼并江布尔（1479年）：称雄恒河平原。', 'D9', 'fact')})
P('P00640-06', '0 0 0 - 0', 'Succession weak: the attempt on Deva Raya II (1443) and Virupaksha II murdered (1485); revenue worked through the nayaka lords.',
  '更替为弱：德瓦·拉亚二世遇刺未遂（1443年），维鲁帕克沙二世被弑（1485年）；赋税经纳亚卡征收。', {
  'econ': ('B', "Vijayanagara, admired by Abdur Razzaq and Conti, with ports on both coasts: first city of South India, below Ming, Cairo and Venice.", '阿卜杜·拉扎克与康蒂所称羡之毗奢耶那伽罗，两岸皆有港口：南印度第一城，未及明、开罗与威尼斯。', 'D2', 'peer'),
  'mil': ('C', 'Deva Raya II held the Bahmanis (1443), but the Gajapatis took the east coast to Kanchi (1463-1464): most years losses (G4.1).', '德瓦·拉亚二世抵巴赫曼尼（1443年），然伽贾帕提取东岸至甘吉：多数年份失地（G4.1）。', 'D1', 'most'),
  'cult': ('B', "Srinatha's Telugu poetry and the temples of Hampi: one realm's letters and building, above the ordinary.", '室利那陀之泰卢固诗与亨比诸庙：一国之文与营建，高于一般。', 'D9', 'fact'),
  'soc': ('C', 'A rich capital is not a livelihood fact (G9.3); famine and war at the margins, no toll of a tenth recorded.', '都城富庶非生计事实（G9.3）；边地有饥荒与战事，未见十分之一之死亡。', 'D6', 'liv')})
P('P00656-06', '0 + 0 0 0', 'Administration: mint towns and frontier governors such as Khan Jahan Ali; the other tests ordinary: one strong test.',
  '行政：铸币诸城与汗·贾汉·阿里等边疆总督；余项一般：仅一项为强。', {
  'econ': ('B', 'Rice, cotton cloth and river trade, with silver tankas struck at many mints: first of eastern India, below Cambay.', '稻米、棉布与河运贸易，多处铸造银坦卡：东印度之首，未及坎贝。', 'D9', 'fact'),
  'cult': ('B', "Gaur's mosques and the Sixty Dome Mosque at Bagerhat, with Bengali poets at court: one realm's building and letters.", '高尔诸清真寺与巴格哈特六十圆顶清真寺，宫廷有孟加拉诗人：一国之营建与文学。', 'D9', 'fact')})
P('P00656-07', '- 0 0 - 0', 'Order and Succession weak: four sultans in seven years, raised and killed by the palace guards.',
  '秩序与更替为弱：七年四易苏丹，皆为宫廷卫队所立所杀。', {
  'econ': ('B', 'Rice, cotton cloth and silver tankas struck at many mints, unbroken in the seven years: first of eastern India, below Cambay.', '稻米、棉布与多处所铸银坦卡，七年间未断：东印度之首，未及坎贝。', 'D9', 'fact')})
P('P00683-02', '+ + 0 0 0', 'Order: 53 years without revolt; Administration: crown districts (khalisa) under thanas and the tribute circuits (mulkgiri).',
  '秩序：五十三年无叛乱；行政：王领诸县设塔纳，并巡行征贡。', {
  'econ': ('A', 'Cambay\'s cloth reached from Aden to Malacca; "Malacca cannot live without Cambay" (Pires): a hub of the Indian Ocean, with Malacca and Venice.', '坎贝之布远达亚丁与满剌加；皮雷斯谓“满剌加不可无坎贝”：印度洋之枢纽，与满剌加、威尼斯并列。', 'D2', 'cmp'),
  'mil': ('B', 'Took Junagadh (1472) and Champaner (1484) and kept a fleet at Diu: hegemony over Saurashtra and its neighbours, below the Ottomans.', '取朱纳格特（1472年）与尚帕内尔（1484年），驻舰队于第乌：称雄索拉什特拉及邻邦，未及奥斯曼。', 'D1', 'peer'),
  'cult': ('B', "Champaner's mosques and the Adalaj stepwell: one realm's building, above the ordinary.", '尚帕内尔诸清真寺与阿达拉杰阶梯井：一国之营建，高于一般。', 'D9', 'fact'),
  'tech': GUNS('Artillery, the war fleet and the forts', '火炮、战舰与城堡')},
  srcs=('pires_cambay',))
P('P00695-04', '0 0 0 0 0', 'Tests ordinary: Mahmud Khalji took the throne (1436, the phase boundary) and kept Mandu without revolt; the campaigns were abroad.',
  '五项皆属一般：马哈茂德·卡尔吉夺位（1436年，为阶段边界），据曼杜无叛乱；征战皆在境外。', {
  'econ': ('C', "Mandu's markets on a fertile plateau; no trade above the ordinary is recorded (G10).", '肥沃高原上之曼杜市集；未见超乎一般之贸易（G10）。', 'D2', 'lab'),
  'mil': ('B', 'Campaigns against Delhi, Mewar, Gujarat and the Bahmanis, with Kherla and Ajmer taken: hegemony among neighbours.', '征德里、梅瓦尔、古吉拉特与巴赫曼尼，取凯尔拉与阿杰梅尔：称雄邻近。', 'D9', 'fact'),
  'cult': ('B', "Mandu's Ashrafi Mahal madrasa and the Jain Kalpa Sutra painted there (1439): one realm's building and art.", '曼杜之阿什拉菲宫经学院与当地所绘耆那《劫波经》（1439年）：一国之营建与艺术。', 'D9', 'fact')})
P('P00695-05', '0 0 0 - 0', 'Succession weak: Ghiyas-ud-Din gave power to his son, who poisoned him (1500) after a fight with his brother.',
  '更替为弱：吉亚斯丁将权柄交予其子，其子与兄弟相争后鸩父（1500年）。', {
  'econ': ('C', "Peace at Mandu; no trade or craft above the ordinary is recorded (G10).", '曼杜太平；未见超乎一般之贸易或工艺（G10）。', 'D2', 'lab'),
  'cult': ('B', 'The Nimat Nama, a landmark of Indian painting: one book, above the ordinary.', '《美食书》为印度绘画之里程碑：一部书，高于一般。', 'D3', 'one')})
P('P00713-01', '0 0 0 0 0', "Tests ordinary: Kapilendra's feudatories were bound to supply troops; the 1435 seizure opened the phase.",
  '五项皆属一般：卡皮伦德拉之封臣负出兵之责；1435年之夺位开启本阶段。', {
  'econ': ('C', "Lower taxes, the Puri temple economy and coastal trade: an ordinary economy.", '减税、普里神庙经济与沿海贸易：一般经济。', 'D2', 'row'),
  'mil': ('B', 'Campaigns from Bengal to Tiruchirappalli; took Rajahmundry and Kondavidu: hegemony in eastern India, below the Ottomans.', '自孟加拉征至蒂鲁吉拉帕利；取拉贾蒙德里与孔达维杜：称雄印度东部，未及奥斯曼。', 'D1', 'peer'),
  'cult': ('B', "Sarala Das's Odia Mahabharata and the Jagannath cult: one realm's letters and worship, above the ordinary.", '萨拉拉·达斯之奥里亚语《摩诃婆罗多》与贾格纳特崇拜：一国之文与信仰，高于一般。', 'D9', 'fact')})
P('P00713-02', '0 0 0 - 0', 'Succession weak: Purushottama fought his brother Hamvira for the throne after 1467.',
  '更替为弱：1467年后普鲁肖塔马与其兄哈姆维拉争位。', {
  'econ': ('C', 'The Puri temple economy and coastal trade: an ordinary economy.', '普里神庙经济与沿海贸易：一般经济。', 'D2', 'row'),
  'mil': ('B', "Won the civil war and recovered the Godavari-Krishna doab from the Bahmanis: hegemony among neighbours.", '赢得内战，自巴赫曼尼收复戈达瓦里—克里希纳河间地：称雄邻近。', 'D9', 'fact'),
  'cult': ('C', "Jagannath patronage and court poetry in the forms of the age; the Odia Mahabharata belongs to the previous phase (G4.2).", '贾格纳特之奉祀与宫廷诗循当世之式；奥里亚语《摩诃婆罗多》属前一阶段（G4.2）。', 'D3', 'g42')})
P('P01385-05', '0 + 0 0 0', 'Administration: the Shahbandar Koya ran the port and its customs under hereditary ministers; the other tests ordinary.',
  '行政：港务长科亚在世袭诸大臣之下掌港口与关税；余项一般。', {
  'econ': ('B', "Calicut, the chief pepper market, called at by the Ming fleets (1405-1433): one port, below Cambay and Malacca.", '卡利卡特为首要胡椒市场，明舰队曾至（1405—1433年）：一港而已，未及坎贝与满剌加。', 'D2', 'one'),
  'mil': ('B', 'Subjugated Cochin and the Valluvanad lands: hegemony on the Malabar coast.', '降服柯钦与瓦卢瓦纳德之地：称雄马拉巴尔海岸。', 'D9', 'fact'),
  'cult': ('B', 'The Revathi Pattathanam assembly of scholars at Tali: one court\'s learning, above the ordinary.', '塔利之雷瓦蒂学者大会：一廷之学，高于一般。', 'D9', 'fact'),
  'soc': ('C', 'No famine or toll of about a tenth recorded; caste strata and matrilineal houses are labels, not livelihood facts (G9).', '未见饥荒或约十分之一之死亡；种姓与母系家族属标签，非生计事实（G9）。', 'D9', 'lab')})
# ---- South Europe
P('P00317-16', '0 0 0 0 -', 'Integration weak: the Romagna vicars ruled their own cities; Eugene IV\'s flight from Rome (1434) and the baronial feuds did not last (G4.1).',
  '整合为弱：罗马涅诸代理各据其城；尤金四世出奔（1434年）与贵族私斗皆未持久（G4.1）。', {
  'econ': ('B', 'The Tolfa alum monopoly (1462) and the revenues of the Curia: a notable fiscal resource, above the ordinary.', '托尔法明矾专营（1462年）与教廷岁入：显著之财源，高于一般。', 'D9', 'fact'),
  'cult': ('B', "Nicholas V's library and the Sistine Chapel walls (1481-1482) by Florentine and Umbrian masters: patronage; Rome led only after 1500.", '尼古拉五世之图书馆与西斯廷壁画（1481年起）出自外来画师：赞助而已；罗马领先在1500年后。', 'D3', 'court')})
P('P00502-07', '- 0 0 - 0', 'Order and Succession weak: the rising against France (1461), then doges deposed in turn until Milan took the city (1464).',
  '秩序与更替为弱：1461年反法起事，其后总督接连被废，至1464年米兰取城。', {
  'econ': ('B', 'The Casa di San Giorgio and Genoese bankers abroad despite the loss of Caffa (1475 later): above the ordinary.', '圣乔治银行与海外热那亚银行家，虽卡法其后失陷（1475年）：高于一般。', 'D9', 'fact'),
  'tech': ('C', 'Carracks and portolan charts were the city\'s inherited craft, used across Atlantic Europe (G3.1): the ordinary toolkit of its age.', '卡拉克船与航海图乃本城承传之技艺，大西洋欧洲皆用（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P00502-08', '- 0 0 - 0', 'Order and Succession weak: Battista Fregoso deposed by his uncle Paolo (1483), who gave the city to Milan (1488).',
  '秩序与更替为弱：巴蒂斯塔·弗雷戈索为其叔保罗所废（1483年），后者将城交予米兰（1488年）。', {
  'econ': ('B', 'The Casa di San Giorgio and Genoese bankers in Seville and Lisbon: above the ordinary.', '圣乔治银行与驻塞维利亚、里斯本之热那亚银行家：高于一般。', 'D9', 'fact'),
  'tech': ('C', 'Carracks and portolan charts were the city\'s inherited craft, used across Atlantic Europe (G3.1): the ordinary toolkit of its age.', '卡拉克船与航海图乃本城承传之技艺，大西洋欧洲皆用（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P00509-02', '+ + 0 0 0', 'Order: the Pazzi conspiracy (1478) failed, no revolt held the city; Administration: the catasto renewed (1458, 1470).',
  '秩序：帕齐阴谋（1478年）失败，城中无叛乱；行政：重订土地清册（1458、1470年）。', {
  'econ': ('A', 'The Medici Bank, the largest of Europe, with branches from London and Bruges to Rome, and the cloth trade: with Venice and Flanders the richest.', '美第奇银行为欧洲最大，分号自伦敦、布鲁日至罗马，兼营呢绒：与威尼斯、佛兰德同为最富。', 'D2', 'rung'),
  'mil': ('C', 'Hired condottieri and allies in the Italian wars, beaten at Poggio Imperiale (1479): held its own (§4.2 C).', '意大利诸战雇佣兵与盟友，败于波焦帝国（1479年）：守土自保（§4.2 C）。', 'D1', 'held'),
  'cult': ('A', 'Botticelli, Ficino\'s Platonic Academy and Alberti: forms and thought taken up across Europe, with Ming and Herat (the ladder).', '波提切利、菲奇诺之柏拉图学园与阿尔伯蒂：形式与思想为欧洲所取，与明、赫拉特并列（阶梯）。', 'D3', 'rung'),
  'tech': ('B', "Brunelleschi's hoisting machines for the dome's lantern (from 1446) and Toscanelli's gnomon (1475): engineering above the ordinary.", '布鲁内莱斯基为穹顶灯亭所造起重机（1446年起）与托斯卡内利之日晷（1475年）：工程高于一般。', 'D4', 'rung'),
  'soc': ('C', 'The Innocenti foundling hospital (1445) and the confraternities: one city\'s charity, ordinary for its age (G9.3).', '育婴堂（1445年）与诸善会：一城之济助，当世一般（G9.3）。', 'D9', 'fact')},
  srcs=('medici_bank',))
P('P00533-12', '0 0 0 0 0', 'All five tests ordinary: a tributary ruler kept his own court and lands; no civil war or rival ruler recorded.',
  '五项皆属一般：纳贡之君保有其廷与其地；未见内战或对立君主之记载。', {
  'econ': ('B', "Srebrenica's silver and lead mines and the Ragusan trade: among Europe's main silver sources, above the ordinary.", '斯雷布雷尼察之银铅矿与拉古萨贸易：欧洲主要银源之一，高于一般。', 'D9', 'fact'),
  'mil': PATRON('Paid tribute to the Ottomans, who took the kingdom in 1463', '向奥斯曼纳贡，1463年为其所灭')})
P('P00579-03', '+ + + 0 +', 'Order: the Hermandad, the civil war ended (1479); Administration: councils and corregidores; Law: the Montalvo code (1484); Integration: Granada.',
  '秩序：圣兄弟会，内战终结（1479年）；行政：诸会议与代理官；法令：蒙塔尔沃法典；整合：格拉纳达。', {
  'econ': ('B', 'Mesta wool for Flanders and the trade of Burgos and Seville; American wealth came after 1500 (G4.1): below Venice and Ming.', '梅斯塔羊毛销往佛兰德，布尔戈斯与塞维利亚之贸易；美洲财富在1500年后（G4.1）：未及威尼斯与明。', 'D2', 'most'),
  'mil': ('A', 'Took Granada (1492), the Canaries and Naples (Cerignola, 1503): among the strongest of its age, with the Ottomans and France.', '取格拉纳达（1492年）、加那利与那不勒斯（1503年）：当世最强之列，与奥斯曼、法国并列。', 'D1', 'cmp'),
  'cult': ('B', "Nebrija's grammar (1492) and La Celestina (1499) came late; Castilian letters were taken up abroad after the phase (G4.1).", '内夫里哈之语法（1492年）与《塞莱斯蒂娜》（1499年）在后期；外邦取法在本阶段之后（G4.1）。', 'D3', 'most'),
  'soc': ('C', 'The expulsion of 1492 drove out some 40,000-100,000 Jews, well under a tenth; no famine or toll of a tenth recorded (G9.2).', '1492年驱逐犹太人约四万至十万，远不足十分之一；未见饥荒或十分之一之死亡（G9.2）。', 'D6', 'expel')},
  srcs=('spain_expulsion_1492',))
P('P00580-10', '0 0 0 - 0', "Succession weak: Abu l-Hasan Ali against his brother al-Zagal and then his son Boabdil (1482).",
  '更替为弱：阿布·哈桑·阿里先与其弟扎加尔、继与其子布阿卜迪勒（1482年）相争。', {
  'tech': ANDT})
P('P00580-11', '- 0 0 - -', 'Order, Succession and Integration weak: Abu l-Hasan, al-Zagal and Boabdil fought each other while Castile took the cities one by one.',
  '秩序、更替与整合为弱：阿布·哈桑、扎加尔与布阿卜迪勒相攻，卡斯蒂利亚逐城攻取。', {
  'mil': ('D', 'Lost Alhama (1482), Ronda (1485) and Málaga (1487) to the Catholic Monarchs\' artillery and fell (1492): repeatedly overrun.', '阿拉马（1482年）、龙达（1485年）、马拉加（1487年）相继失陷，1492年亡：屡遭侵夺。', 'D9', 'fact'),
  'tech': ANDT})
P('P00646-02', '+ 0 0 0 0', 'Order: Stephen held the boyars in check for 47 years after 1457; the other tests ordinary: one strong test.',
  '秩序：1457年后斯特凡压制贵族四十七年；余项一般：仅一项为强。', {
  'econ': ('C', 'Transit trade through Kilia and Cetatea Albă until their loss (1484) and herding: an ordinary economy.', '经基利亚与白城之过境贸易至1484年失之，兼以畜牧：一般经济。', 'D2', 'row'),
  'mil': ('B', 'Won at Baia (1467), Vaslui (1475) and Codrii Cosminului (1497), but lost Kilia and Cetatea Albă: hegemony among neighbours.', '胜于巴亚（1467年）、瓦斯卢伊（1475年）与科德里（1497年），然失基利亚与白城：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', "Putna (1466-1469), Voroneț (1488) and Stephen's other churches: one realm's building, above the ordinary.", '普特纳（1466—1469年）、沃罗内茨（1488年）与斯特凡诸教堂：一国之营建，高于一般。', 'D9', 'fact')})
P('P00660-04', '+ 0 + + 0', 'Order: no revolt recorded; Law: the Statute and its courts; Succession: a rector chosen each month by the councils without a break.',
  '秩序：未见叛乱；法令：城市法及其法庭；更替：议会每月选任执政官，从未中断。', {
  'econ': ('B', 'A leading carrier of the Ottoman Balkan trade with privileged access to the Black Sea: one city-port, below Venice.', '奥斯曼巴尔干贸易之主要承运者，享黑海特权：一城一港，未及威尼斯。', 'D2', 'one'),
  'cult': ('B', 'Ragusan humanism and the first vernacular poets (Menčetić, Držić): one city\'s letters, above the ordinary.', '拉古萨人文主义与首批俗语诗人（门切蒂奇、德尔日奇）：一城之文，高于一般。', 'D9', 'fact')})
P('P00669-05', '0 0 0 0 0', 'All five tests ordinary: a tributary ruler kept his own court and lands; no civil war or rival ruler recorded.',
  '五项皆属一般：纳贡之君保有其廷与其地；未见内战或对立君主之记载。', {
  'mil': PATRON('Paid tribute to the Ottomans and lost Novo Brdo (1455) before the fall of Smederevo (1459)', '向奥斯曼纳贡，新布尔多（1455年）先失，斯梅代雷沃终陷（1459年）')})
P('P00685-16', '+ + 0 0 0', 'Order: Lombardy held without revolt until the assassination of 1476; Administration: the ducal councils and resident ambassadors.',
  '秩序：至1476年遇刺前伦巴第无叛乱；行政：公爵议会与常驻使节。', {
  'econ': ('A', "Silk and armour crafts, irrigated Lombard farming and the Martesana canal: with Venice and Florence among the richest of its age.", '丝织与甲胄工艺、伦巴第灌溉农业与马尔泰萨纳运河：与威尼斯、佛罗伦萨同为当世最富。', 'D2', 'cmp'),
  'mil': ('B', 'A standing army and Genoa taken (1464): hegemony in northern Italy, below the Ottomans and France.', '常备军，取热那亚（1464年）：称雄意大利北部，未及奥斯曼与法国。', 'D9', 'fact'),
  'cult': ('B', "Filarete's Ospedale Maggiore and the Sforza court: one court's building, above the ordinary.", '菲拉雷特之大医院与斯福尔扎宫廷：一廷之营建，高于一般。', 'D9', 'fact'),
  'tech': ('B', 'The Martesana canal (1457-1471) with its pound locks: engineering above the ordinary.', '马尔泰萨纳运河（1457—1471年）及其船闸：工程高于一般。', 'D9', 'fact')})
P('P00685-17', '0 0 0 - 0', 'Succession weak: Ludovico took the regency from Bona (1480) and the duchy from his nephew (1494); the French took Milan at the end.',
  '更替为弱：卢多维科自博纳夺摄政（1480年），自其侄夺公国（1494年）；阶段末法军取米兰。', {
  'econ': ('A', "Silk, armour and irrigated Lombard farming: with Venice and Florence among the richest economies of its age.", '丝织、甲胄与伦巴第灌溉农业：与威尼斯、佛罗伦萨同为当世最富之经济。', 'D2', 'cmp'),
  'cult': ('B', "Leonardo's Last Supper and Bramante at Ludovico's court: one court's patronage, above the ordinary.", '卢多维科宫廷之达·芬奇《最后的晚餐》与布拉曼特：一廷之赞助，高于一般。', 'D3', 'court'),
  'tech': ('B', "Leonardo's mitre lock gates on the Navigli and his engineering for the duke: technique above the ordinary.", '达·芬奇于运河所设人字闸门及其为公爵之工程：技术高于一般。', 'D9', 'fact')})
P('P00719-07', '+ 0 0 0 0', 'Order: Federico ruled 38 years without revolt; the other tests ordinary: one strong test.',
  '秩序：费德里科在位三十八年无叛乱；余项一般：仅一项为强。', {
  'econ': ('C', "Hill farming; Federico's condotta fees were his own contracts: an ordinary economy (G3).", '山地农业；费德里科之佣兵酬金乃其个人合约：一般经济（G3）。', 'D2', 'svc'),
  'mil': ('C', "Federico's fame as a captain was won in others' service (G3); Urbino's own arms held its own.", '费德里科之将名得于为他国效力（G3）；乌尔比诺本国之军守土而已。', 'D1', 'svc'),
  'cult': ('B', "The Palazzo Ducale, Piero della Francesca and the ducal library: one court's patronage, above the ordinary.", '公爵宫、皮耶罗·德拉·弗朗切斯卡与公爵图书馆：一廷之赞助，高于一般。', 'D3', 'court'),
  'tech': CASTLE1})
P('P00725-13', '+ 0 0 0 0', "Order: Ercole held Ferrara against Niccolò's coup (1476); the other tests ordinary; the Polesine lost in the war of 1482-1484.",
  '秩序：埃尔科莱挫败尼科洛之政变（1476年）；余项一般；1482—1484年之战失波莱西内。', {
  'econ': ('C', 'A court city on the Po with farming and river trade; no trade above the ordinary is recorded (G10).', '波河畔之宫廷城市，农耕与河运；未见超乎一般之贸易（G10）。', 'D2', 'lab'),
  'cult': ('B', "Josquin, Boiardo's Orlando innamorato and the Ferrarese painters at Ercole's court: one court's patronage.", '若斯坎、博亚尔多《热恋的罗兰》与费拉拉画家：一廷之赞助。', 'D3', 'court'),
  'tech': ('C', "Rossetti's Addizione Erculea is town planning, credited under Culture (G3.1): the ordinary toolkit.", '罗塞蒂之“埃尔科莱扩城”为城市规划，计入文化（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00729-02', '- 0 0 - -', 'Order, Succession and Integration weak: four kings in seven years, the barons with the French, the kingdom twice overrun.',
  '秩序、更替与整合为弱：七年四王，贵族附法，王国两度沦陷。', {
  'mil': ('D', 'Overrun by Charles VIII (1495) and partitioned by Louis XII and Ferdinand (1501): repeatedly overrun.', '为查理八世所占（1495年），复为路易十二与斐迪南瓜分（1501年）：屡遭侵夺。', 'D9', 'fact')})
P('P00729-03', '0 + 0 0 0', "Administration: the Sommaria reorganised and the hearth tax (focatico, 1443) counted the households; the barons kept their lands.",
  '行政：重整审计院，以户税（1443年）清点户口；贵族保有其地。', {
  'mil': ('C', "The kingdom was won before the phase (1442); the Tuscan wars of 1447-1454 ended without gains (§4.2 C).", '王国得于本阶段之前（1442年）；1447—1454年托斯卡纳之战无所得（§4.2 C）。', 'D1', 'most'),
  'cult': ('B', 'The humanist court of Valla and Panormita: one court\'s patronage, above the ordinary.', '瓦拉与帕诺尔米塔之人文宫廷：一廷之赞助，高于一般。', 'D3', 'court')})
P('P00787-05', '+ 0 + + 0', 'Order: Rhodes held through the sieges of 1444 and 1480; Law: the statutes codified (1489); Succession: grand masters elected by rule.',
  '秩序：罗得岛历1444、1480年两围而不失；法令：编订会规（1489年）；更替：大团长依规选立。', {
  'econ': ('B', 'Responsions from the commanderies across Europe and the Levant trade of Rhodes: above the ordinary.', '欧洲各地分团之贡金与罗得岛之黎凡特贸易：高于一般。', 'D9', 'fact'),
  'mil': ('B', 'Repelled the Mamluks (1444) and Mehmed II (1480): one island held against the strongest powers.', '击退马穆鲁克（1444年）与穆罕默德二世（1480年）：以一岛抗当世强国。', 'D9', 'fact'),
  'cult': ('B', "The Street of the Knights and the grand master's palace: one city's building, above the ordinary.", '骑士街与大团长宫：一城之营建，高于一般。', 'D9', 'fact'),
  'tech': CASTLE1})
P('P02183-04', '+ 0 0 0 0', 'Order: Ludovico and Federico ruled 40 years without revolt; the other tests ordinary: one strong test.',
  '秩序：卢多维科与费德里科在位四十年无叛乱；余项一般：仅一项为强。', {
  'cult': ('B', "Mantegna's Camera degli Sposi and Alberti's churches: one court's patronage, above the ordinary.", '曼特尼亚之婚礼堂与阿尔伯蒂之教堂：一廷之赞助，高于一般。', 'D3', 'court')})
P('P02194-03', '0 0 0 0 0', 'Tests ordinary: a small court on Cephalonia and Zakynthos; the loss of the Epirote lands came at the start of the phase.',
  '五项皆属一般：凯法洛尼亚与扎金索斯之小朝廷；伊庇鲁斯之失在阶段之初。', {
  'mil': PATRON('Held the islands under Venetian protection until the Ottoman conquest (1479)', '在威尼斯保护下守诸岛，至奥斯曼征服（1479年）')})
P('P02197-01', '- 0 0 - -', 'Order and Succession weak: the brothers\' war (1458-1460); Integration weak: the Albanian revolt (1453-1454).',
  '秩序与更替为弱：兄弟之战（1458—1460年）；整合为弱：阿尔巴尼亚人起事（1453年）。', {
  'mil': PATRON('Paid tribute to the Ottomans, who took the Morea in 1460', '向奥斯曼纳贡，1460年摩里亚为其所取'),
  'cult': ('C', "Mystras's learning belongs to Plethon, who died in 1452 (G4.2); nothing of note in these years.", '米斯特拉斯之学属卜列东，其人卒于1452年（G4.2）；此数年无著名之作。', 'D3', 'g42')})
P('P02202-01', '0 0 0 0 0', 'Tests ordinary: Herceg Stjepan ruled with his magnates; the quarrel with his son Vladislav (1451) was settled.',
  '五项皆属一般：赫尔采格·斯捷潘与诸贵族共治；与其子弗拉迪斯拉夫之争（1451年）得以平息。', {
  'econ': ('C', "Salt and caravan customs at Novi and the Ragusan trade: an ordinary economy.", '新海尔采格之盐与商队关税及拉古萨贸易：一般经济。', 'D2', 'row')})
P('P02202-02', '0 0 0 0 0', 'All five tests ordinary: a tributary ruler kept his own court and lands; no civil war or rival ruler recorded.',
  '五项皆属一般：纳贡之君保有其廷与其地；未见内战或对立君主之记载。', {
  'mil': PATRON('Paid tribute to the Ottomans and lost the duchy piece by piece until 1482', '向奥斯曼纳贡，公国逐步丧失至1482年')})
P('P02210-02', '0 0 0 0 0', "Tests ordinary: Skanderbeg ruled through his kin and the clan heads of the League of Lezhë under Neapolitan suzerainty.",
  '五项皆属一般：斯坎德培在那不勒斯宗主下经其亲族与莱什联盟诸氏族首领统治。', {
  'mil': ('B', 'A quarter century of victories over Ottoman armies in the Albanian mountains: hegemony in his lands, below the Ottomans.', '于阿尔巴尼亚山地屡败奥斯曼之军二十余年：称雄其地，未及奥斯曼。', 'D1', 'peer'),
  'soc': ('C', 'Yearly invasions laid the countryside waste, but no toll of about a tenth is measured (G9.2).', '年年来犯，乡野残破，然未见约十分之一之死亡（G9.2）。', 'D6', 'livd')})
# ---- Southeast Asia
P('P00601-03', '0 0 0 - 0', 'Succession weak: rapid and contested successions after Zain al-Abidin.',
  '更替为弱：宰因·阿比丁之后继承频仍且多争夺。', {
  'cult': ('C', 'A seat of Islamic learning earlier (G4.2); in these years its scholars and court follow Malacca\'s forms.', '昔为伊斯兰学问之所（G4.2）；此期学者与宫廷循满剌加之式。', 'D3', 'g42'),
  'soc': ('C', 'No famine or toll of about a tenth recorded; nobles, commoners and slaves under adat and sharia.', '未见饥荒或约十分之一之死亡；贵族、平民与奴仆依习惯法与教法而居。', 'D9', 'lab')})
P('P00655-07', '0 + + 0 +', 'Administration: the ministries (chatusadom) and sakdina ranks; Law: the Palatine Law; Integration: Sukhothai absorbed into the provinces.',
  '行政：四柱大臣与萨迪纳等级；法令：宫廷法；整合：素可泰并入诸省。', {
  'econ': ('B', 'Rice surplus and junk trade with Ming, Malacca and Ryukyu: first port of the mainland, below Malacca.', '稻米有余，帆船与明、满剌加、琉球通商：大陆东南亚第一港，未及满剌加。', 'D9', 'fact'),
  'mil': ('C', "The thirty years' war with Lan Na ended in a draw; no lasting conquest (§4.2 C).", '与兰纳三十年之战未分胜负；无持久之征服（§4.2 C）。', 'D1', 'held'),
  'cult': ('B', 'The Mahachat Khamluang (1482) and court literature: one realm\'s letters, above the ordinary.', '《大世赋》（1482年）与宫廷文学：一国之文，高于一般。', 'D9', 'fact'),
  'tech': ('C', 'Wet-rice irrigation, brick temples and bronze casting ' + TK2[0], '水稻灌溉、砖砌佛寺与青铜铸造' + TK2[1], 'D9', 'reg'),
  'soc': TEA})
P('P00697-06', '0 + + 0 0', "Administration: Tun Perak's bendaharaship and the port officers (shahbandars); Law: the Undang-Undang Melaka and the maritime laws.",
  '行政：敦·佩拉之首相府与诸港务长；法令：《马六甲法典》与《海事法》。', {
  'econ': ('B', 'The rising entrepôt of the Straits for Indian cloth, spices and Chinese goods: first of the Straits, below Cambay and Venice (G4.1).', '海峡新兴之转口港，聚印度布、香料与中国货：海峡之首，未及坎贝与威尼斯（G4.1）。', 'D2', 'peer'),
  'cult': ('B', 'Malay letters in Jawi and Islamic learning spread the Malacca court model along the Straits: within its own neighbourhood.', '爪夷文马来文学与伊斯兰学问使满剌加宫廷之制传遍海峡：限于邻近。', 'D3', 'local')})
P('P00697-07', '0 + - 0 0', 'Administration: the bendaharas and shahbandars ran the port; Law weak: Mahmud executed the bendahara Tun Mutahir and his kin (1510).',
  '行政：首相与港务长治理港口；法令为弱：马哈茂德诛首相敦·穆塔希尔及其族（1510年）。', {
  'econ': ('A', 'Pires counted traders of 84 languages; the hinge of trade between India and China, with Cambay and Venice among the hubs of its age.', '皮雷斯计有八十四种语言之商人；印度与中国贸易之枢纽，与坎贝、威尼斯同为当世枢纽。', 'D2', 'cmp'),
  'cult': ('B', 'Hikayat and court letters in Malay: read along the Straits, not on a level with the era\'s great centres.', '马来文传记与宫廷文学：通行海峡，未及当世大中心。', 'D3', 'level')},
  srcs=('pires_cambay',))
P('P00708-06', '+ + + 0 +', 'Order: internal peace; Administration: 13 circuits under examined officials; Law: the Hồng Đức code (1483); Integration: Quảng Nam settled.',
  '秩序：境内太平；行政：十三道由科举官治理；法令：《洪德法典》（1483年）；整合：经营广南。', {
  'econ': ('B', 'Hồng Đức land registers, dikes and new settlement in Quảng Nam: intensive farming above the ordinary.', '洪德地簿、堤防与广南新垦：集约农业高于一般。', 'D9', 'reg'),
  'mil': ('B', 'Took Vijaya (1471) and invaded Lan Xang (1479-1480): hegemony among neighbours, below Ming and the Ottomans.', '取毗阇耶（1471年），侵澜沧（1479—1480年）：称雄邻近，未及明与奥斯曼。', 'D1', 'peer'),
  'tech': ('C', 'Firearms are Military (G3.1) and the Hồng Đức maps administrative records: the ordinary toolkit of its age.', '火器属军事（G3.1），洪德地图乃行政之图：当世通行技术。', 'D4', 'g31'),
  'soc': ('B', 'Triennial examinations from 1463 opened office to commoners, and the code kept daughters\' shares of property: mobility above the ordinary.', '1463年起三年一试，平民可入仕，法典保女儿之分产：上升通道高于一般。', 'D9', 'fact')},
  srcs=('le_thanh_tong',))
P('P00709-04', '0 0 0 - 0', 'Succession weak: Ba Saw Nyo killed by his son (1482) and weak kings after him.',
  '更替为弱：巴梭纽为其子所弑（1482年），其后诸王孱弱。', {
  'econ': ('B', "Chittagong's port trade with Bengal and the Bay: above the ordinary.", '吉大港与孟加拉及孟加拉湾之贸易：高于一般。', 'D9', 'fact'),
  'mil': ('B', 'Took Chittagong from Bengal (1459) and held it: hegemony among neighbours.', '自孟加拉取吉大港（1459年）并守之：称雄邻近。', 'D9', 'fact'),
  'cult': ('C', 'Buddhist and Islamic court forms of the age; no work of its own of note (G10).', '佛教与伊斯兰之宫廷形式循当世之式；无自身之著名作品（G10）。', 'D3', 'lab')})
P('P00723-01', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): a kolano turned sultan, known from Portuguese and later accounts.',
  '证据有限；五项无从判读（G5）：由科拉诺改称苏丹，见于葡萄牙及后世记载。', {
  'econ': ('B', "With Ternate the world's only source of cloves: above the ordinary.", '与特尔纳特同为世界唯一丁香产地：高于一般。', 'D9', 'fact')})
P('P00741-01', '0 0 0 0 0', 'Tests ordinary: Raden Patah ruled with the ulama as qadi and mufti; the north-coast ports kept their own lords.',
  '五项皆属一般：拉登·帕塔与乌理玛（为法官与教法官）共治；北岸诸港各有其主。', {
  'econ': ('B', 'Rice exports to Malacca; the most populous port of Java (Pires): above the ordinary.', '稻米输往满剌加；爪哇人口最多之港（皮雷斯）：高于一般。', 'D9', 'fact'),
  'tech': GUNS('Bronze cannon, firearms and fortified ports', '青铜炮、火器与设防港口')})
# ---- West Africa
P('P00542-06', '0 + 0 0 +', "Administration: Ewuare's palace associations and town chiefs; Integration: the conquered Edo lands under appointed chiefs.",
  '行政：埃瓦雷之宫廷诸会与城镇酋长；整合：所征埃多之地由委任酋长治理。', {
  'econ': ('B', 'Pepper, ivory and cloth, with the Portuguese trade from 1485: above the ordinary.', '胡椒、象牙与布，1485年起与葡萄牙通商：高于一般。', 'D9', 'fact'),
  'mil': ('B', "Ewuare's and Ozolua's conquests of the Edo lands: hegemony among neighbours.", '埃瓦雷与奥佐卢阿征服埃多之地：称雄邻近。', 'D9', 'fact'),
  'tech': ('C', 'The rampart and moat are Military and lost-wax casting was the craft of Ife (G3.1): the ordinary toolkit of its age.', '城垣与壕沟属军事，失蜡铸造承自伊费（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('C', 'The guilds and the walled capital are not livelihood facts beyond the ordinary (G9.3); no famine or toll recorded.', '行会与城垣之都非高于一般之生计事实（G9.3）；未见饥荒或大规模死亡。', 'D6', 'liv')})
P('P00661-02', '0 0 0 - 0', 'Succession weak: five claimants in a generation of succession wars.',
  '更替为弱：一代之间五人争位。', {
  'econ': ('C', 'Horses bought from the Portuguese and the Gambia routes: an ordinary economy.', '购马于葡萄牙人，据冈比亚商路：一般经济。', 'D2', 'row'),
  'mil': ('B', 'Conquered Namandirou and the north-bank Gambia states: hegemony among neighbours.', '征服纳曼迪鲁与冈比亚河北岸诸邦：称雄邻近。', 'D1', 'peer'),
  'soc': ('C', 'No famine or toll of about a tenth recorded; castes and slaves are labels without a measured share (G9).', '未见饥荒或约十分之一之死亡；种姓与奴仆属标签，未见所占比例（G9）。', 'D9', 'lab')})
P('P00731-01', '0 0 0 0 0', 'All five tests ordinary: Sonni Ali took Timbuktu (1468) and Djenné (1473); little organisation of the conquests; Sonni Baru deposed (1493).',
  '五项皆属一般：索尼·阿里取廷巴克图与杰内；所征之地少有经营；索尼·巴鲁被废（1493年）。', {
  'mil': ('B', "Sonni Ali's cavalry and river fleet conquered the Niger bend from Djenné to Dendi: hegemony in West Africa, below the Ottomans.", '索尼·阿里之骑兵与河上舰队征服自杰内至丹迪之尼日尔河曲：称雄西非，未及奥斯曼。', 'D1', 'peer'),
  'tech': ('C', 'Dykes, canals and the river fleet: works in the common techniques of their age; the fleet is Military (G3.1).', '堤坝、运河与河上舰队：循当世通行技术之工程；舰队属军事（G3.1）。', 'D4', 'g31')})
# ---- West Asia
P('P00445-14', '- 0 0 - -', 'Order, Succession and Integration weak: the civil war of George VIII, Bagrat and Qvarqvare; the kingdom divided (1490).',
  '秩序、更替与整合为弱：乔治八世、巴格拉特与夸尔夸雷相战；王国分裂（1490年）。')
P('P00480-07', '0 0 0 - 0', 'Succession weak: brothers blinded and kings deposed by the viziers; Order held for most of the years (G4.1).',
  '更替为弱：兄弟被刺瞎，国王为维齐尔所废；多数年份秩序未失（G4.1）。', {
  'econ': ('B', 'The great emporium of the Gulf and the trade with India: one island port, above the ordinary.', '海湾之大商埠与对印度之贸易：一岛一港，高于一般。', 'D9', 'fact'),
  'mil': ('C', "Albuquerque's conquest (1507) came near the end (G4.1); no earlier overrunning recorded.", '阿尔布克尔克之征服（1507年）在阶段之末（G4.1）；此前未见侵夺。', 'D1', 'most')})
P('P00534-02', '- 0 0 - 0', 'Order and Succession weak: the imams of the interior against the Nabhani kings, rival claimants and short reigns.',
  '秩序与更替为弱：内地伊玛目与纳卜哈尼王对峙，觊觎者并起，在位短促。', {
  'tech': ('C', "Bahla's fort is Military and the aflaj were older works (G3.1): the ordinary toolkit of its age.", '巴赫拉堡属军事，法拉吉水渠为前代之作（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00543-07', '0 0 0 0 0', 'Tests ordinary: rule through the house and its military household; no civil war recorded.',
  '五项皆属一般：经家族与其军事家臣统治；未见内战。', {
  'econ': SMALL('Herding in the Lur highlands', '卢尔高地之畜牧')})
P('P00548-03', '- 0 0 - 0', 'Order and Succession weak: the civil war of Charlotte and James II, decided by Mamluk troops (1460-1464).',
  '秩序与更替为弱：夏洛特与詹姆斯二世之内战，由马穆鲁克军裁决（1460—1464年）。', {
  'mil': PATRON('Paid tribute to the Mamluks after Khirokitia (1426)', '希罗基蒂亚之战（1426年）后向马穆鲁克纳贡'),
  'soc': ('C', 'Rule over other faiths is not a livelihood fact (G9); sugar estates with serfs, no famine or toll of a tenth recorded.', '统治异教之民非生计事实（G9）；甘蔗庄园役使农奴，未见饥荒或十分之一之死亡。', 'D6', 'other')})
P('P00641-06', '0 0 0 - 0', 'Succession weak: brothers backed by Cairo and Istanbul fought for the throne; Order held for most of the years.',
  '更替为弱：开罗与伊斯坦布尔所支持之兄弟争位；多数年份秩序未失。')
P('P00674-08', '- 0 0 - -', 'Order, Succession and Integration weak: Ya\'qub\'s heirs fought each other and the emirs held the provinces until Ismail came.',
  '秩序、更替与整合为弱：叶尔孤白诸子相攻，诸埃米尔据各省，至伊斯玛仪来。', {
  'mil': ('D', "Lost at Sharur (1501) and Hamadan (1503) to Ismail, who took Tabriz: repeatedly overrun.", '败于沙鲁尔（1501年）与哈马丹（1503年），伊斯玛仪取大不里士：屡遭侵夺。', 'D9', 'fact')})
P('P00687-06', '0 0 0 0 0', 'Tests ordinary: rule through the house and the tribal emirs of the Cilician plain.',
  '五项皆属一般：经家族与奇里乞亚平原之部落埃米尔统治。', {
  'mil': PATRON('Survived as a buffer under the Mamluks, then the Ottomans', '先后在马穆鲁克与奥斯曼之下为缓冲而存')})
P('P01067-10', '0 0 0 0 0', 'Tests ordinary: a sharif chosen from the house and confirmed by the Mamluk sultan.',
  '五项皆属一般：谢里夫由本家推选，经马穆鲁克苏丹认可。', {
  'cult': ('C', 'The haram and its scholars are hosted, not created by the sharifate (G3): ordinary output of its own.', '禁寺及其学者乃寄寓其地，非谢里夫国所创（G3）：自身之作一般。', 'D3', 'g3')})
P('P01962-03', '- 0 0 - 0', "Order and Succession weak: the Mar'ashi branches fought each other for Sari and Amol under Turkmen overlords.",
  '秩序与更替为弱：马尔阿什诸支于土库曼宗主之下争夺萨里与阿莫勒。', {
  'mil': PATRON('Survived under the Qara Qoyunlu and Aq Qoyunlu', '于黑羊、白羊王朝之下存续')})
P('P01965-01', '0 0 0 - 0', 'Succession weak: contested successions in the Kojur branch; Order held in the castles (G8.1).',
  '更替为弱：库朱尔支继承多争；诸堡秩序未失（G8.1）。', {
  'econ': SMALL('A highland district with a few castles', '有数座城堡之高地一隅'),
  'mil': PATRON('Survived under the Timurids and Aq Qoyunlu', '于帖木儿王朝与白羊王朝之下存续')})
P('P01966-01', '0 0 0 - 0', 'Succession weak: contested successions in the Nur branch; Order held in the castles (G8.1).',
  '更替为弱：努尔支继承多争；诸堡秩序未失（G8.1）。', {
  'econ': SMALL('A highland district with a few castles', '有数座城堡之高地一隅'),
  'mil': PATRON('Survived under the Timurids and Aq Qoyunlu', '于帖木儿王朝与白羊王朝之下存续')})
# ---- West Europe
P('P02097-03', '0 + + 0 0', 'Administration: a chamber of accounts at Mechelen (1473); Law: the Parlement of Mechelen as supreme court; Ghent and Liège risings put down.',
  '行政：梅赫伦审计院（1473年）；法令：梅赫伦高等法院为最高法庭；根特与列日之乱平定。', {
  'econ': ('A', 'Bruges and Antwerp, Flemish cloth and the Hanseatic, Italian and English trade: with Venice and Florence among the richest of its age.', '布鲁日与安特卫普、佛兰德呢绒及汉萨、意大利、英格兰贸易：与威尼斯、佛罗伦萨同为当世最富。', 'D2', 'cmp'),
  'mil': ('B', 'Standing companies of ordnance and a great artillery train, but Neuss failed (1475) and the Swiss routed it: hegemony among neighbours.', '常备敕令连与庞大炮队，然围诺伊斯不下（1475年），终为瑞士所败：称雄邻近。', 'D9', 'fact'),
  'cult': ('A', 'Memling and Van der Goes and the Burgundian court ceremonial, later taken up by the Habsburgs: with Florence among the great centres.', '梅姆林、凡·德·古斯与勃艮第宫廷礼仪，后为哈布斯堡所承：与佛罗伦萨同为大中心。', 'D3', 'cmp'),
  'tech': ('C', "Holland's drainage mills and the Flemish looms were inherited from the previous phase (G4.2): the ordinary toolkit of its age.", '荷兰排水风车与佛兰德织机承自前一阶段（G4.2）：当世通行技术。', 'D4', 'g42'),
  'soc': ('C', 'Heavy war taxes; no famine or toll of about a tenth recorded in its own lands (Liège was a protected see).', '战税繁重；自有领土未见饥荒或约十分之一之死亡（列日为受保护之主教领）。', 'D9', 'fact')},
  srcs=('burgundy_mechelen',))
P('P02097-04', '0 0 0 0 -', 'Integration weak: the Great Privilege (1477) and the Flemish revolts (1483-1485, 1487-1492); Order held for most of the years (G4.1).',
  '整合为弱：《大特权》（1477年）与佛兰德两度起事（1483—1492年）；多数年份秩序未失。', {
  'cult': ('B', "Bosch at 's-Hertogenbosch and the Franco-Flemish singers, most of whom served abroad (G3): above the ordinary.", '斯海尔托亨博斯之博斯与法兰德斯乐派，后者多服务于外邦（G3）：高于一般。', 'D3', 'g3'),
  'tech': ('C', 'No technique of its own recorded in these years; the drainage mills and looms were inherited (G4.2): the ordinary toolkit.', '此期未见自身之技术；排水风车与织机皆承前代（G4.2）：当世通行技术。', 'D4', 'g42')},
  srcs=('burgundy_mechelen',))

# ================================================================ THE REST, BY RULE (Governance cells other than C, C lines naming a weakness, and a few lines)
def Q(sid, tests, gov_en, gov_zh, cells=None, srcs=()):
    assert sid not in REST, sid
    REST[sid] = (tests, gov_en, gov_zh, cells or {}, srcs)
# -- B and D lines read on the five tests
Q('P00539-08', '+ 0 + 0 0', 'Order: peace in the Crown after the Catalan war; Law: the Sentence of Guadalupe (1486) settled the remença peasants\' tenures.',
  '秩序：加泰罗尼亚战后王国太平；法令：瓜达卢佩裁决（1486年）定雷门萨农之地权。')
Q('P00581-10', '0 0 0 0 0', 'Tests ordinary: long reigns under Hafsid suzerainty; a long reign is not a test (G10); Oran fell to Spain at the end (1509).',
  '五项皆属一般：哈夫斯宗主下在位长久；在位长久非检验（G10）；末年奥兰失于西班牙（1509年）。')
Q('P00584-11', '0 0 + 0 0', "Law: Casimir's code (1468) for the grand duchy; the other tests ordinary: one strong test.",
  '法令：卡齐米日法典（1468年）行于大公国；余项一般：仅一项为强。')
Q('P00584-12', '0 0 0 0 -', 'Integration weak: the Chernihiv and Novhorod-Siverskyi princes went over to Moscow (1500) with a third of the land.',
  '整合为弱：切尔尼戈夫与诺夫哥罗德—谢韦尔斯基诸公投奔莫斯科（1500年），携去三分之一之地。')
Q('P00600-14', '0 + + 0 +', 'Administration: service estates (pomestie) and governors; Law: the Sudebnik (1497); Integration: Novgorod, Tver and Pskov under Moscow\'s governors.',
  '行政：服役封地与总督；法令：《律书》（1497年）；整合：诺夫哥罗德、特维尔、普斯科夫归总督治理。')
Q('P00648-05', '0 + 0 0 -', "Administration: Gawan's eight provinces and audits; Integration weak: the governors took their provinces after his execution (1481).",
  '行政：加万之八省与审计；整合为弱：其被处死（1481年）后诸总督各据其省。')
Q('P00651-03', '0 0 + 0 0', 'Law: the Pskov Judicial Charter; the other tests ordinary: one strong test.',
  '法令：《普斯科夫审判法》；余项一般：仅一项为强。')
Q('P00666-05', '+ 0 0 0 0', "Order: Abu Sa'id reunited Transoxiana and Khorasan (1459) with his sons in appanages; the other tests ordinary: one strong test.",
  '秩序：卜撒因统一河中与呼罗珊（1459年），诸子分封；余项一般：仅一项为强。')
Q('P00674-06', '0 + + 0 0', "Administration and Law: Uzun Hasan's qanun-names fixed the taxes of the provinces, kept by the Ottomans in eastern Anatolia.",
  '行政与法令：乌宗·哈桑之法令定各省赋税，为奥斯曼在东安纳托利亚沿用。')
Q('P00710-06', '+ + 0 0 +', 'Order: no revolt after 1477; Administration: court ranks and the priestesses organised; Integration: the lords (aji) moved to Shuri and disarmed.',
  '秩序：1477年后无叛乱；行政：定宫廷品阶，整编神女；整合：按司迁居首里并解除武装。')
Q('P00716-06', '0 0 0 - 0', 'Succession weak: Mahmud killed his father Ulugh Muhammad (1445) to take the throne.',
  '更替为弱：马哈茂德弑其父兀鲁·穆罕默德（1445年）而夺位。')
Q('P00718-01', '0 0 0 - 0', "Succession weak: Hacı Giray's sons fought for the throne after 1466.",
  '更替为弱：1466年后哈吉·格莱诸子争位。')
Q('P00725-12', '+ 0 0 0 0', 'Order: Leonello and Borso ruled 30 years without revolt; ducal titles are not a test (G10).',
  '秩序：莱昂内洛与博尔索在位三十年无叛乱；公爵称号非检验（G10）。')
Q('P00726-01', '0 + 0 0 0', "Administration: Maximilian's Hofkammer and the Innsbruck government; Vienna under Hungary (1485-1490); one strong test.",
  '行政：马克西米利安之宫廷财务院与因斯布鲁克政府；维也纳属匈牙利（1485—1490年）；仅一项为强。')
Q('P00729-01', '- + 0 0 0', "Order weak: the barons' wars of 1459-1462 and 1485-1487; Administration: Ferrante's fiscal and customs offices.",
  '秩序为弱：1459—1462年与1485—1487年贵族之乱；行政：费兰特之财政与关税机构。')
Q('P01436-02', '0 0 0 + 0', 'Succession: primogeniture fixed by the Dispositio Achillea (1473); the other tests ordinary: one strong test.',
  '更替：《阿基里斯处分令》（1473年）定长子继承；余项一般：仅一项为强。')
Q('P01574-01', '0 0 + 0 0', 'Law: the Ōuchi-ke kabegaki, an early domain code; the other tests ordinary: one strong test.',
  '法令：《大内家壁书》，早期之领国法；余项一般：仅一项为强。')
Q('P02040-05', '+ 0 0 + +', 'Order: no civil war; Succession: the elections of 1492 and 1501 by rule; Integration: Royal Prussia joined (1466).',
  '秩序：无内战；更替：1492、1501年依规选立；整合：王室普鲁士并入（1466年）。')
Q('P02445-03', '0 + 0 0 0', 'Administration: governors in the conquered towns; the other tests ordinary: one strong test.',
  '行政：被征服诸城设总督；余项一般：仅一项为强。')
Q('P02448-02', '0 0 0 0 0', 'Tests ordinary: a council of the four lords of Tlaxcallan and its teteuctin; no civil war recorded.',
  '五项皆属一般：特拉斯卡拉四领主与诸贵人之议会；未见内战。')
Q('P00333-14', '- 0 0 - -', "Order, Succession and Integration weak: John II kept the crown from Charles of Viana; the Agramont and Beaumont factions at war.",
  '秩序、更替与整合为弱：胡安二世拒不传位于维亚纳的卡洛斯；阿格拉蒙与博蒙两派相战。')
Q('P00432-03', '- 0 0 - 0', "Order and Succession weak: Engelbrekt's rising (1434) and the wars of union kings and regents to the Stockholm Bloodbath (1520).",
  '秩序与更替为弱：恩格尔布雷克特起义（1434年）与联合诸王、摄政相战至斯德哥尔摩惨案（1520年）。')
Q('P00525-08', '0 0 0 0 -', 'Integration weak: the boyar factions split between Moscow and Lithuania and the Dvina lands were lost (1471).',
  '整合为弱：贵族派系分附莫斯科与立陶宛，失德维纳之地（1471年）。')
Q('P00587-10', '0 0 - 0 0', 'Law weak: Abd al-Haqq II massacred the Wattasid viziers (1459); Order held until the Fez revolt that ended the phase (G8.1).',
  '法令为弱：阿卜杜·哈克二世屠戮瓦塔斯维齐尔（1459年）；非斯起事前秩序未失，起事为阶段终点。')
Q('P00657-07', '- 0 0 - 0', 'Order and Succession weak: kings murdered, seven short reigns under Maha Devi and an interregnum (1438-1441).',
  '秩序与更替为弱：国王被弑，摩诃提毗主政下七王短祚，空位期（1438—1441年）。')
Q('P00663-07', '- 0 0 - -', 'Order, Succession and Integration weak: short-lived khans raised by the chiefs and an interregnum (1466-1475).',
  '秩序、更替与整合为弱：诸首领所立之汗旋立旋废，空位期（1466—1475年）。')
Q('P00678-06', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): a Ming-backed leader at Hami, killed by Ahmad Alaq of Turpan (1488).',
  '证据有限；五项无从判读（G5）：明所扶持之哈密首领，为吐鲁番阿黑麻所杀（1488年）。')
Q('P00706-02', '0 0 0 0 -', 'Integration weak: Kerei and Janibek led their tribes away (the Kazakhs); the khan\'s son killed by a rival.',
  '整合为弱：克烈与贾尼别克率部离去（哈萨克）；汗子为对手所杀。')
Q('P02146-05', '0 0 0 0 0', 'Tests ordinary: the count sided against John II in the Catalan war and lost the county at the end (1487).',
  '五项皆属一般：伯爵于加泰罗尼亚战争中反胡安二世，阶段末失其伯国（1487年）。')
Q('P00618-06', '+ 0 0 0 0', 'Order: Tilokaraj held Lan Na 46 years; his seizure from his father (1441) opened the phase (G8.1): one strong test.',
  '秩序：帝洛迦王治兰纳四十六年；其自父夺位（1441年）为阶段起点（G8.1）：仅一项为强。')
Q('P02212-01', '- 0 0 0 -', 'Order and Integration weak: clan warfare and a weak central power.',
  '秩序与整合为弱：氏族相战，中央孱弱。')
# -- C lines naming a weakness
Q('P00355-12', '0 0 0 - 0', "Succession weak: an interregnum after 1439, a minor king and George of Poděbrady's election (1458) against Catholic lords.",
  '更替为弱：1439年后空位，幼主在位，波杰布拉德的伊日当选（1458年）而天主教贵族反对。')
Q('P00355-13', '0 0 0 0 -', 'Integration weak: Moravia, Silesia and Lusatia held by Matthias until 1490; the estates ruled under absent kings.',
  '整合为弱：摩拉维亚、西里西亚与卢萨蒂亚为马加什所据至1490年；国王不在，诸等级执政。')
Q('P00532-07', '0 0 0 - 0', 'Succession weak: frequent depositions within the house, with councils ruling in the interregna.',
  '更替为弱：王族内屡有废立，空位期由议会执政。')
Q('P00582-03', '0 0 0 0 -', 'Integration weak: Timbuktu, Walata and the Sahel lost; the mansas sought Portuguese help against their rivals.',
  '整合为弱：失廷巴克图、瓦拉塔与萨赫勒；曼萨求葡萄牙援助以抗对手。')
Q('P00602-11', '0 0 0 0 0', 'Tests ordinary: minors reigned (1478, 1508) under the regency of Empress Eleni; no succession war.',
  '五项皆属一般：幼主在位（1478、1508年），由埃莱尼皇后摄政；无继承战争。')
Q('P00616-08', '0 0 0 - 0', 'Succession weak: short reigns and an interregnum (1453-1456).',
  '更替为弱：在位短促，空位期（1453—1456年）。')
Q('P00633-07', '0 0 0 - 0', 'Succession weak: the throne contested among the houses of the Drăculești and Dănești, each backed from outside.',
  '更替为弱：德拉库列什蒂与丹内什蒂两家争位，各有外援。')
Q('P00640-07', '0 0 0 - 0', 'Succession weak: the Saluva generals ruled through boy kings, and the Tuluva usurpation ended the phase (1505).',
  '更替为弱：萨鲁瓦诸将借幼主统治，图卢瓦篡位终结本阶段（1505年）。')
Q('P00658-04', '0 0 0 0 -', 'Integration weak: Tsang lost to the Rinpungpa ministers, who acted as regents in Ü.',
  '整合为弱：藏地失于仁蚌巴诸臣，其后于卫地摄政。')
Q('P00659-09', '0 0 0 - 0', 'Succession weak: the Fratricidal War of the brothers (1446-1451); most years at peace (G4.1).',
  '更替为弱：兄弟之战（1446—1451年）；多数年份太平（G4.1）。')
Q('P00662-05', '0 0 0 0 -', 'Integration weak: Prome, Toungoo and the Shan states rose against each new king.',
  '整合为弱：卑谬、东吁与掸邦于每位新王即位时起事。')
Q('P00682-02', '0 0 0 - 0', 'Succession weak: fratricide (1458) and nobles changing sides to Delhi.',
  '更替为弱：兄弟相残（1458年），贵族改附德里。')
Q('P00682-04', '0 0 0 0 -', 'Integration weak: Husain Shah held only Bihar after losing Jaunpur to Bahlul Lodi.',
  '整合为弱：侯赛因沙失江布尔于巴赫卢勒·洛迪后，仅保比哈尔。')
Q('P00701-05', '0 0 0 0 -', 'Integration weak: a tributary sultan opposed by his own emirs.',
  '整合为弱：纳贡之苏丹为其埃米尔所反对。')
Q('P00740-01', '0 0 0 0 -', 'Integration weak: Muhammad al-Shaykh held northern Morocco only; Marrakesh and the south outside his rule.',
  '整合为弱：穆罕默德·谢赫仅据摩洛哥北部；马拉喀什与南方不在其治下。')
Q('P01605-02', '0 0 0 0 -', 'Integration weak: Mengmi lost to a Ming partition (1484).',
  '整合为弱：孟密因明之分割而失（1484年）。')
Q('P02012-02', '0 0 0 - 0', 'Succession weak: princely feuds over the throne of Mangup.',
  '更替为弱：诸王公争夺曼古普之位。')
Q('P02079-07', '0 0 0 - 0', 'Succession weak: kingship contested within the royal kin; kings often killed.',
  '更替为弱：王族内争夺王位，国王屡遭杀害。')
Q('P02081-02', '0 0 0 - 0', 'Succession weak: feuds within Clann Domhnaill; the lordship forfeited to the Scottish crown (1493).',
  '更替为弱：麦克唐纳家族内讧；领地被苏格兰王室没收（1493年）。')
Q('P01793-01', '0 0 0 - 0', "Succession weak: Tambal's usurpation against the young Babur.",
  '更替为弱：坦巴尔篡夺少年巴布尔之位。')

SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z, k='size': ('C', e, z, 'D10', k)
T31 = lambda e, z, k='g31': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='most': ('C', e, z, 'D10', k)
REST_CELLS = {
 'P02445-03': {'tech': ('C', 'Lost-wax casting beside stone tools, no wheel, draught animals or working script (G1).', '失蜡铸造之外仍用石器，无车轮、役畜与成熟文字（G1）。', 'D10', 'world'),
               'soc': SOCC('Commoners owning luxuries is not a livelihood fact of most years (G9.3): ordinary.', '平民拥有奢侈品非贯穿多数年份之生计事实（G9.3）：一般。', 'liv')},
 'P00706-04': {'mil': ('B', "Beat the Timurids' forces and took the Syr Darya towns; Abu Sa'id paid him tribute: hegemony among neighbours.", '败帖木儿军，取锡尔河诸城；卜撒因向其纳贡：称雄邻近。', 'D9', 'reg')},
 'P02448-02': {'soc': SOCC('Otomí refugees settled on the frontier is not a livelihood fact (G9.3); no famine or toll recorded.', '奥托米难民戍边非生计事实（G9.3）；未见饥荒或大规模死亡。', 'liv')},
 'P00355-12': {'soc': SOCC('The peace of the two confessions is not a livelihood fact (G9.3); no famine or toll of a tenth recorded.', '两教并存之和平非生计事实（G9.3）；未见饥荒或十分之一之死亡。', 'liv')},
 'P00726-01': {'tech': T31('Innsbruck armour and artillery are Military (G3.1): the ordinary toolkit of its age.', '因斯布鲁克之甲胄与火炮属军事（G3.1）：当世通行技术。')},
 'P00633-07': {'tech': T31('The press of 1508 was brought from Venice and used as there (G3.1): the ordinary toolkit of its age.', '1508年之印刷机得自威尼斯，用法如常（G3.1）：当世通行技术。', 'adopt')},
 'P02203-02': {'tech': T31('The Cetinje press (1493) was brought from Venice and used as there (G3.1): the ordinary toolkit.', '采蒂涅印刷所（1493年）之机得自威尼斯，用法如常（G3.1）：当世通行技术。', 'adopt')},
 'P00587-10': {'mil': MILC('No overrunning of its lands before the Fez revolt of 1465, which ended the phase (G4.1).', '1465年非斯起事终结本阶段以前，未见其地遭侵夺（G4.1）。', 'noD'),
               'soc': SOCC('The Fez revolt is Governance; no famine or toll of about a tenth recorded (G9).', '非斯起事属治理；未见饥荒或约十分之一之死亡（G9）。')},
 'P00333-14': {'mil': MILC('The war of the king and his heir is civil strife, read under Governance (G3.1).', '国王与储君之战属内乱，计入治理（G3.1）。', 'civ'),
               'soc': SOCC('Factional war is Governance; no famine or toll of about a tenth recorded (G9).', '派系之战属治理；未见饥荒或约十分之一之死亡（G9）。')},
 'P00333-15': {'mil': MILC("Upper Navarre fell to Ferdinand II only in 1512, at the end (G4.1).", '上纳瓦拉迟至1512年方失于斐迪南二世，在阶段末（G4.1）。')},
 'P00549-04': {'econ': ECC('Fishing and a little trade on one bay; small is not a breakdown (G2).', '一湾之渔业与少许贸易；狭小不等于崩坏（G2）。'),
               'mil': PATRON('Under Genoese, Milanese and French protection, raided by Spanish and Savoyard fleets', '受热那亚、米兰与法国保护，屡遭西班牙与萨伏依舰队袭掠')},
 'P02184-04': {'econ': ECC('One city and its contado; small is not a breakdown (G2).', '一城及其郊野；狭小不等于崩坏（G2）。')},
 'P00657-07': {'mil': MILC('Kings murdered and an interregnum are Governance; the Đại Việt invasion (1479) came at the end (G4.1).', '国王被弑与空位属治理；大越入侵（1479年）在阶段末（G4.1）。', 'civ')},
 'P00532-07': {'mil': MILC('The Portuguese wars came after 1500, at the end of a long phase (G4.1).', '与葡萄牙之战在1500年后，为长阶段之末（G4.1）。')},
 'P02098-02': {'mil': MILC('Held the rock against Savoy (1438-1441); no overrunning recorded (§4.2 D).', '抵御萨伏依守住岩堡（1438—1441年）；未见侵夺（§4.2 D）。', 'noD'),
               'cult': ('C', 'A castle town of a few thousand; small is not D (§4.3 D asks for a mainly oral culture).', '数千人之堡镇；狭小不等于D（§4.3 D指以口述为主之文化）。', 'D10', 'size')},
 'P01567-01': {'soc': SOCC('Thirty years of war in the Kantō, but no famine or toll of about a tenth measured (G9.2).', '关东战事三十年，然未见饥荒或约十分之一之死亡（G9.2）。')},
 'P00702-12': {'mil': MILC('Lower Valais lost (1475) and Vaud taken by Bern only at the end (1536); no repeated overrunning (§4.2 D).', '失下瓦莱（1475年），沃州迟至阶段末为伯尔尼所取（1536年）；未见屡遭侵夺（§4.2 D）。', 'noD')},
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

# The fourth session of E06 = phases with their mid-year from 1450 up to, not including, 1500 (anchor 4 left out)
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 1450 <= (int(p["start"]) + int(p["end"])) / 2 < 1500
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1'))
assert len(SCOPE) == 211, len(SCOPE)
assert len(FIRST) == 76 or PROBE, len(FIRST)
FS = {r['phase_id'] for r in __import__('csv').DictReader(open(os.path.join('..', 'notes', 'review', 'S401-M1d-first-set.csv'), encoding='utf-8-sig')) if r['first_set'] == 'True'}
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
    zh_parts = [f'{SES} {PART}（评分标准{RUBRIC}）：' + ('第一组，六项维度均对照E06阶梯判读。' if first else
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

