"""S412 — Stage M1d-11: re-grade of the phases with their mid-year from 1400 up to, not including, 1450 (ladder era
E06, third session) under rubric v4.1.

Scope (roadmap Stage M1, M1d; S401 D0-D4 a). 211 phases have their mid-year from 1400 to 1449, none on 4.x and no
anchor among them, so all 211 rows are rewritten. First set, all six dimensions read: 85 phases (the S401 list), seven
of them ladder rungs (Ming 1402-1449, the Timurids under Shah Rukh, the Holy Roman Empire 1356-1495, Portugal
1385-1495, the Ottomans 1413-1451, Burgundy under Philip the Good, the Hafsids 1370-1488). The other 126 follow by
rule. Every touched row records rubric 4.1 and a note naming the session, the Governance tests and the G8.3 result,
each changed or re-worded cell with its decision and reason, and the source keys (Xuhui's standing instruction, S379).
This file keeps the earlier sessions' rule tables (RULES, WIDE, RS) and adds its own.

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-04-S412-M1d11-1400-1449.md):
  D1  Military, the A test: A kept for Ming 1402-1449 and the Ottomans 1413-1451 (the ladder); A->B for the Hussites,
      Poland, Lithuania, Hungary 1437-1458, the Swiss, the Mamluks, the Oirats under Esen, Ayutthaya, the Lam Son Le,
      Skanderbeg and the K'iche' (hegemony among neighbours or one victory); B->C for Zaachila, Majapahit and Genoa
      1435-1458; D->C where the overrunning came at the end or was civil war; D kept with the patron named.
  D2  Economy: Ming B->A (the ladder); Florence 1382-1434 B->A (banking and cloth, with Venice and Bruges); A->B for
      the Timurids, the Empire, Novgorod, Chimor and Malacca; B->C for Lithuania, Jaisalmer, the Swiss and the K'iche';
      D->C for small or poor states without a recorded breakdown.
  D3  Culture: A kept for Ming, the Timurids, Florence 1382-1434 and Burgundy under Philip the Good (painting and music
      taken up across Latin Europe; one grade above the ladder's open rung); A->B for the Empire, Novgorod, the
      Hafsids, Aragon, Jaunpur, Kashmir, the Le, Byzantium 1424-1453 and Burgundy 1384-1419.
  D4  Technology: A for Ming (the ladder: treasure ships and porcelain), A kept for the Empire (printing and mining)
      and Portugal (ocean navigation); B->C for buildings, castles, guns, war wagons and received crafts; the Ottoman and
      Hafsid rungs C (differ from the ladder, for the M1d close).
  D5  Governance, first set: every line in the five-test form, grade by G8.3.
  D6  Social welfare and plague: the S410/S411 D6 rule; Novgorod D (the Black Death of 1352); Byzantium 1424-1453 D
      (60,000 carried off from the Morea, 1446); Ming B (the ladder); the 1400 plague in Florence and the 1430 plague
      in Cairo named but measured only in the capital (C, listed for the close); labels are not D.
  D7  The rungs: Ming, the Timurids, the Empire and Portugal to the ladder; the Ottomans and the Hafsids Technology C,
      Burgundy Culture A (open rung moved one grade): listed for the M1d close.
  D8  Long phases: the two over 150 years (Waalo, Sine) already carry a "Long phase:" note; no split.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (126 phases).
  D11 Versions and what waits (documents only).
Run from the repo root:  python changes/S412_M1d11_1400_1449.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S412'
PART = 'M1d-11'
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

# ================================================================ FIRST SET (85 phases)
# ---- Central America (region out of contact: B goes to the region's leader, the Tepanecs to 1428, then the Triple Alliance)
P('P02449-01', *HOUSE('a coqui with nobles at Zaachila; no revolt or broken succession recorded.', '萨奇拉之君与贵族共治；未见叛乱或继承断裂。'), {
  'mil': ('C', 'Wars with Mixtec and Zapotec neighbours, then Mexica pressure; B in the region goes to its leaders, the Tepanecs and the Triple Alliance.', '与米斯特克、萨波特克邻邦交战，后受墨西卡所迫；区域之B归其首强特帕内克与三城同盟。', 'D1', 'lead'),
  'tech': WORLD, 'soc': MESO})
P('P02450-02', '0 0 0 0 0', "Tests ordinary: four ruling lineages shared the offices under the ajpop; the Kaqchikel break of about 1470 came at the end (G4.1).",
  '五项皆属一般：四大家族于君主之下分掌官职；约1470年卡克奇克尔分离在阶段末（G4.1）。', {
  'econ': ('C', "Highland maize and the cacao of Soconusco taken as tribute; tribute is Military (G3.1): an ordinary economy.", '高地玉米与所征索科努斯科之可可；贡赋属军事（G3.1）：一般经济。', 'D2', 'conq'),
  'mil': ('B', "K'iq'ab's conquests from the highlands to Soconusco: hegemony in the Guatemalan highlands, below the era's strongest.", '基卡布征服自高地至索科努斯科：称雄危地马拉高地，未及当世最强。', 'D1', 'peer'),
  'cult': ('B', "Q'umarkaj's temples and the K'iche' traditions later written down as the Popol Vuh: one realm's letters, above the ordinary.", '库马尔卡赫之神庙与后录为《波波尔·乌》之基切传统：一国之文，高于一般。', 'D9', 'fact'),
  'tech': WORLD, 'soc': MESO})
# ---- Central Asia
P('P00666-02', '+ + 0 0 0', 'Order: Khorasan and Transoxiana at peace after 1409; Administration: the Persian diwan and sharia courts in place of the yasa; the other tests ordinary.',
  '秩序：1409年后呼罗珊与河中太平；行政：波斯式迪万与教法法庭取代札撒；余项一般。', {
  'econ': ('B', 'Herat and Samarkand on the caravan routes, with embassies and trade to Ming: rich, below Ming and Cairo (the ladder).', '赫拉特与撒马尔罕居商路，与明通使通商：富庶，未及明与开罗（阶梯）。', 'D2', 'ladE6'),
  'mil': ('B', 'Shah Rukh beat the Qara Qoyunlu three times (1421-1435) and kept western Iran tributary: below the Ottomans and Ming.', '沙哈鲁三败黑羊王朝（1421—1435年），使西伊朗纳贡：未及奥斯曼与明。', 'D1', 'peer'),
  'cult': ('A', "Baysunghur's Shahnameh, Herat painting and Ulugh Beg's madrasa: models for Ottoman, Safavid and Mughal art, with Florence and Ming.", '拜松古尔之《列王纪》、赫拉特画派与兀鲁伯经学院：奥斯曼、萨法维、莫卧儿所宗，与佛罗伦萨、明并列。', 'D3', 'cmp'),
  'tech': ('B', "Ulugh Beg's observatory and star catalogue (Zij-i Sultani, 1437): science of more than local reach without a lasting economic edge.", '兀鲁伯天文台与星表（《苏丹历数书》，1437年）：影响超出本地之科学，无持久经济优势。', 'D4', 'sciB'),
  'soc': ('B', "Gawhar Shad's and the princes' endowed madrasas and hospices in Herat and Samarkand: schooling and care above the ordinary.", '高哈尔·沙德与诸王于赫拉特、撒马尔罕捐建之经学院与道堂：教育与济助高于一般。', 'D6', 'livup')})
P('P00666-04', '- 0 0 - -', "Order, Succession and Integration weak: Abdal-Latif killed his father Ulugh Beg (1449) and was killed; Abu Sa'id and Babur split the realm.",
  '秩序、更替与整合为弱：阿卜杜·拉提夫弑父兀鲁伯（1449年）旋被杀；卜撒因与巴布尔分据。', {
  'econ': ('C', 'Samarkand and Herat changed hands four times; no trade above the ordinary is recorded in these years.', '撒马尔罕与赫拉特四度易手；此数年未见超乎一般之贸易记载。', 'D2', 'row'),
  'cult': ('C', "Ulugh Beg's madrasa and observatory belong to the previous phase (G4.2); he was murdered in 1449.", '兀鲁伯之经学院与天文台属前一阶段（G4.2）；其人1449年遇害。', 'D3', 'g42'),
  'tech': ('C', "The observatory's work belongs to the previous phase (G4.2): the ordinary toolkit of its age.", '天文台之成就属前一阶段（G4.2）：当世通行技术。', 'D4', 'g42')})
# ---- Central Europe
P('P00338-12', '0 0 0 0 -', 'Integration weak: princes and towns ran their own lands and feuds; the Golden Bull fixed elections; the Reichskammergericht came only in 1495.',
  '整合为弱：诸侯与城市各治其地、私斗不绝；《金玺诏书》定选举；帝国最高法院迟至1495年。', {
  'econ': ('B', 'The Hanse, the south German towns and the silver and copper mines: rich, below Italy and Flanders (the ladder).', '汉萨、南德诸城与银铜矿：富庶，未及意大利与佛兰德（阶梯）。', 'D2', 'ladE6'),
  'mil': ('C', 'Lost to the Hussites (1420-1431) and the Swiss: no imperial army of note (§4.2 C).', '败于胡斯派（1420—1431年）与瑞士人：帝国无可称道之军（§4.2 C）。', 'D1', 'row'),
  'cult': ('B', 'The universities of Vienna, Heidelberg, Cologne and Leipzig and Nicholas of Cusa: above the ordinary, below Florence (the ladder).', '维也纳、海德堡、科隆、莱比锡诸大学与库萨的尼古拉：高于一般，未及佛罗伦萨（阶梯）。', 'D3', 'ladE6'),
  'tech': ('A', 'Movable-type printing (c. 1450) and the liquation of silver from copper in the mines: at the world frontier with Ming, a lasting economic edge.', '活字印刷（约1450年）与矿山银铜熔析法：与明并处世界前沿，经济优势持久。', 'D4', 'cmp')})
P('P00355-11', '- 0 0 - -', 'Order, Succession and Integration weak: no accepted king until 1436, Taborites against Utraquists (Lipany, 1434), Moravia and Silesia apart.',
  '秩序、更替与整合为弱：至1436年无公认之王，塔博尔派与圣杯派相战（1434年），摩拉维亚另立。', {
  'mil': ('B', "Žižka's wagon forts and handguns beat five crusades (1420-1431) and raided to the Baltic (1433): hegemony among neighbours, below the Ottomans.", '日什卡之车堡与手铳五败十字军（1420—1431年），远袭至波罗的海：称雄邻近，未及奥斯曼。', 'D1', 'peer'),
  'cult': ('B', 'The Four Articles of Prague, Czech hymns and Utraquist theology: a reformed church read beyond Bohemia, above the ordinary.', '《布拉格四条款》、捷克语圣歌与圣杯派神学：改革之教会流传境外，高于一般。', 'D9', 'fact'),
  'tech': GUNS('Wagon forts and handguns', '车堡与手铳'),
  'soc': ('C', 'No famine or toll of about a tenth recorded in the wars; the Utraquist church reform is not a livelihood fact (G9).', '战中未见饥荒或约十分之一之死亡；圣杯派改革非生计事实（G9）。', 'D6', 'livd')},
  srcs=('hussite_crusades',))
P('P00367-11', '0 0 0 0 -', 'Integration weak: Dalmatia sold to Venice (1409) and lost by 1420; the barons\' revolts of 1401-1403 were put down.',
  '整合为弱：达尔马提亚售予威尼斯（1409年），至1420年尽失；1401—1403年贵族之乱平定。')
P('P00367-12', '- 0 0 - -', 'Order, Succession and Integration weak: civil war over the double election (1440-1442), a child king abroad, Jiskra\'s Hussites holding Upper Hungary.',
  '秩序、更替与整合为弱：双王之争致内战（1440—1442年），幼主在外，伊斯克拉之胡斯派据上匈牙利。', {
  'mil': ('B', "Hunyadi's victories of 1442-1443 and Belgrade (1456) against Varna (1444) and Kosovo (1448): held the Ottomans, below them in arms.", '匈雅提1442—1443年诸捷与守贝尔格莱德（1456年），然败于瓦尔纳、科索沃：抗衡不及奥斯曼。', 'D1', 'peer')})
P('P00575-06', '- 0 0 - -', 'Order, Succession and Integration weak: Plauen deposed (1413), the Prussian Confederation (1440) rising with the towns (1454), Danzig and Thorn lost.',
  '秩序、更替与整合为弱：普劳恩被废（1413年），普鲁士同盟与诸城起事（1454年），失但泽、托伦。', {
  'soc': ('C', 'The Hunger War (1414) brought famine and plague and the war of 1454-1466 laid Prussia waste; no toll of a tenth is measured (G9.2).', '饥饿战争（1414年）致饥荒瘟疫，十三年战争蹂躏普鲁士；未见十分之一之死亡（G9.2）。', 'D6', 'livd')},
  srcs=('teutonic_wars_1414',))
P('P01430-05', '0 0 0 0 0', "Tests ordinary: a diet of eight cantons with common bailiwicks and the Priests' Charter (1370); the Old Zürich War (1440-1450) was settled.",
  '五项皆属一般：八州议会、共管领地与《教士宪章》（1370年）；旧苏黎世战争终获调解。', {
  'econ': ('C', 'Alpine herding, Gotthard transit and town crafts; mercenary pay came mostly after 1474: an ordinary economy.', '阿尔卑斯畜牧、圣哥达过境与城镇手工；佣兵之酬多在1474年后：一般经济。', 'D2', 'row'),
  'mil': ('B', 'Sempach (1386), Näfels (1388) and Aargau taken (1415): hegemony over the Habsburgs; the Burgundian victories came at the end (G4.1).', '森帕赫、奈费尔斯之捷与取阿尔高（1415年）：压制哈布斯堡；勃艮第诸捷在阶段末（G4.1）。', 'D1', 'most')})
P('P02040-04', '+ 0 + 0 0', 'Order: no civil war in the kingdom; Law: the privileges of Jedlnia and Kraków (1430-1433) bound royal justice; Lithuania is its own polity.',
  '秩序：王国内无内战；法令：耶德尔尼亚与克拉科夫特权（1430—1433年）约束王法；立陶宛另为一国。', {
  'mil': ('B', "Grunwald (1410) broke the Order's field army, but Marienburg held: one great victory, hegemony among neighbours, below the Ottomans.", '格伦瓦尔德（1410年）击溃骑士团野战军，然马林堡未下：一大捷，称雄邻近，未及奥斯曼。', 'D1', 'one'),
  'cult': ('B', "Kraków University refounded (1400) and Paweł Włodkowic's case against the Order at Constance (1415): above the ordinary.", '克拉科夫大学重建（1400年）与弗沃德科维茨于康斯坦茨之辩（1415年）：高于一般。', 'D9', 'fact')})
P('P02052-01', '0 0 0 - 0', 'Succession weak: rival archbishops in the schism (1373-1381) and the feud of 1461; chapter capitulations bound each elector.',
  '更替为弱：教会分裂时两大主教并立（1373—1381年）与1461年之争；教士团约章约束选侯。', {
  'mil': ('C', 'A small army and alliances; no overrunning of its lands before the feud of 1461-1462 at the end (G4.1).', '兵少，赖盟友；阶段末1461—1462年之争以前，未见其地遭侵夺（G4.1）。', 'D1', 'noD'),
  'cult': ('B', "Erfurt University (1392) in the elector's town: one institution's learning, above the ordinary.", '选侯治下埃尔福特大学（1392年）：一所学府，高于一般。', 'D9', 'fact'),
  'tech': ('C', "Gutenberg printed in the Free City of Mainz, outside the elector's rule until 1462 (G3): the ordinary toolkit of its age.", '古腾堡于美因茨自由市印书，该城至1462年不属选侯（G3）：当世通行技术。', 'D4', 'freecity')},
  srcs=('mainz_free_city',))
P('P02054-01', '0 + 0 - 0', 'Administration: Kuno and Werner set up offices (Ämter) and redeemed pledged lands; Succession weak: the Manderscheid feud (1430-1437).',
  '行政：库诺与维尔纳设官署、赎回典押之地；更替为弱：曼德沙伊德之争（1430—1437年）。', {
  'mil': ('C', 'A small army and alliances; no overrunning of its lands recorded (§4.2 D).', '兵少，赖盟友；未见其地遭侵夺（§4.2 D）。', 'D1', 'noD'),
  'cult': ('C', "Kuno's castles and the Moselle towns in the common forms of their age; no work of note (G10).", '库诺之城堡与摩泽尔河诸城循当世通行之式；无著名作品（G10）。', 'D3', 'lab')})
# ---- East Africa
P('P00425-06', '0 0 0 - 0', 'Succession weak: a Zanzibari-backed pretender (1440s) and viziers making and unmaking sultans from 1454.',
  '更替为弱：桑给巴尔所立之觊觎者（1440年代）与1454年后维齐尔废立苏丹。', {
  'cult': ('B', "The Great Mosque's domed extension rebuilt in coral stone in the fifteenth century: one city's building, above the ordinary.", '大清真寺圆顶扩建部分于十五世纪以珊瑚石重建：一城之营建，高于一般。', 'D9', 'fact'),
  'tech': ('C', 'Coral-stone building is Culture and the dhow a received craft (G3.1): the ordinary toolkit of its age.', '珊瑚石建筑属文化，独桅帆船乃传承之船（G3.1）：当世通行技术。', 'D4', 'g31')})
# ---- East Asia
P('P00639-02', '0 0 0 0 -', 'Integration weak: the Kantō kubō rose (1438) and Kyūshū held aloof; Yoshinori murdered (1441), but the succession passed by rule.',
  '整合为弱：关东公方起兵（1438年），九州自行其是；义教遇刺（1441年），继承仍循规。')
P('P00664-05', '+ + + + 0', 'Order: peace at home after 1402; Administration: Grand Secretariat and Yellow Registers; Law: the Da Ming lü; Succession: 1424, 1425, 1435 by rule.',
  '秩序：1402年后境内太平；行政：内阁与黄册；法令：《大明律》；更替：三次传位循规。', {
  'econ': ('A', "The Grand Canal restored (1415), Jingdezhen's export porcelain and the tribute trade: the largest market of its age, with Cairo and Venice.", '大运河重开（1415年）、景德镇外销瓷与朝贡贸易：当世最大市场，与开罗、威尼斯并列。', 'D2', 'rung'),
  'mil': ('A', 'Five Mongolian campaigns, Vietnam held (1407-1427) and fleets to Africa: among the strongest with the Ottomans; Tumu (1449) at the end.', '五征漠北，据交趾二十年（1407—1427年），舰队远至非洲：与奥斯曼并为最强；土木之变在阶段末。', 'D1', 'rung'),
  'cult': ('A', 'The Yongle Encyclopedia (1408), the Forbidden City (1420) and Xuande porcelain, taken up across East Asia, with Florence and Herat.', '《永乐大典》（1408年）、紫禁城（1420年）与宣德瓷，为东亚所宗，与佛罗伦萨、赫拉特并列。', 'D3', 'cmp'),
  'tech': ('A', 'Treasure ships far larger than any others afloat, sailing to East Africa (1405-1433), and Jingdezhen porcelain: at the world frontier, a lasting export edge.', '宝船远大于当世诸船，远航东非（1405—1433年），景德镇瓷：处世界前沿，外销优势持久。', 'D4', 'rung'),
  'soc': ('B', 'Preparedness granaries in the counties, tax remissions after the war of 1399-1402 and county schools feeding the examinations: relief above the ordinary.', '各县预备仓、靖难后蠲免赋税与县学供科举：赈济高于一般。', 'D6', 'rung')},
  srcs=('ming_yongle_1402',))
P('P00689-05', '0 0 0 - 0', 'Succession weak: Esen killed the khan Toghtoa Buqa (1452), took the title (1453) and was killed by his own chiefs (1454).',
  '更替为弱：也先杀脱脱不花汗（1452年），自立为汗（1453年），为部下所杀（1454年）。', {
  'mil': ('B', 'Esen ruled from Hami to the Jurchens and took the Ming emperor at Tumu (1449), but failed before Beijing: one great victory, below Ming.', '也先控制自哈密至女真，土木堡擒明帝（1449年），然攻北京不克：一大捷，未及明。', 'D1', 'one')})
# ---- East Europe
P('P00525-07', '0 0 + 0 0', "Law: the Novgorod Judicial Charter and the veche's courts; Order ordinary, with riots at the veche (1418); the Dvina lands disputed with Moscow.",
  '法令：《诺夫哥罗德审判法》与大会法庭；大会时有骚乱（1418年）；德维纳之地与莫斯科相争。', {
  'econ': ('B', "The Hanseatic Peterhof, furs and silver ingots: the richest city of Rus', below Bruges and Venice.", '汉萨彼得霍夫商站、毛皮与银锭：罗斯首富之城，未及布鲁日与威尼斯。', 'D2', 'peer'),
  'cult': ('B', "Theophanes the Greek's frescoes (1378) and townspeople writing on birch bark: one city's art and letters, above the ordinary.", '希腊人费奥凡之壁画（1378年）与市民之桦树皮书信：一城之艺文，高于一般。', 'D3', 'one'),
  'soc': ('D', 'The Black Death reached Pskov and Novgorod in 1352, early in the phase; the chronicles record heavy deaths (G9.2; S410 D6).', '黑死病于1352年及于普斯科夫与诺夫哥罗德，在本阶段之初；编年史载死者甚众（G9.2）。', 'D6', 'bdrus')})
P('P00584-09', '+ 0 0 0 +', "Order: the cousins' war ended (1392) and no revolt followed; Integration: appanage princes replaced by Vytautas's governors in Kyiv and Polotsk.",
  '秩序：堂兄弟之争止（1392年），其后无乱；整合：维陶塔斯以总督取代基辅、波洛茨克之封王。', {
  'econ': ('C', 'Magdeburg rights for Vilnius and other towns and a Black Sea outlet; forest goods and grain: an ordinary economy.', '维尔纽斯等城获马格德堡法，有黑海出海口；林产与谷物：一般经济。', 'D2', 'row'),
  'mil': ('B', 'Grunwald (1410) with Poland, but the Vorskla lost to Edigu (1399): hegemony among neighbours, below the Ottomans.', '与波兰共胜格伦瓦尔德（1410年），然沃尔斯克拉河败于也迪古（1399年）：称雄邻近，未及奥斯曼。', 'D1', 'peer'),
  'cult': ('C', 'Vilnius cathedral rebuilt and churches founded in the common forms of the age; no work of note.', '重建维尔纽斯主教座堂、兴建教堂，循当世通行之式；无著名作品。', 'D3', 'lab'),
  'soc': RUSSOC})
# ---- North Africa
P('P00578-02', '+ 0 0 0 +', 'Order: Ifriqiya at peace under Abu al-Abbas and Abu Faris; Integration: Bougie, Constantine, Tripoli and the Jarid reunited (1370-1431).',
  '秩序：两位苏丹治下国内太平；整合：重统贝贾亚、君士坦丁、的黎波里与杰里德（1370—1431年）。', {
  'econ': ('B', "Tunis's trade with Venice, Genoa and Catalonia and Abu Faris's corsair revenue: first of north-west Africa, below Cairo and Venice.", '突尼斯与威尼斯、热那亚、加泰罗尼亚之贸易及阿布·法里斯之私掠收入：西北非之首，未及开罗与威尼斯。', 'D2', 'peer'),
  'mil': ('B', 'Repelled the Mahdia crusade (1390), took Tripoli and held Tlemcen as tributary (1424): hegemony among neighbours.', '击退马赫迪耶十字军（1390年），取的黎波里，使特莱姆森纳贡（1424年）：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', "Ibn Khaldun revised the Muqaddima in Tunis (1378-1382): one scholar's work, below Cairo (the ladder).", '伊本·赫勒敦于突尼斯修订《历史绪论》（1378—1382年）：一人之作，未及开罗（阶梯）。', 'D3', 'one'),
  'tech': ('C', "Andalusi building, paper and crafts were received techniques (G3.1); the ladder's B is listed for the M1d close.", '安达卢斯式建筑、造纸与手工皆传入之技（G3.1）；阶梯之B列入M1d收尾。', 'D7', 'rungX'),
  'soc': ('B', 'Abu Faris founded a hospital, a library and many zawiya hostels and abolished uncanonical taxes: relief above the ordinary.', '阿布·法里斯建医院、图书馆与诸多扎维亚客舍，并废非法之税：济助高于一般。', 'D6', 'livup')},
  srcs=('hafsid_abufaris',))
P('P00590-10', '0 0 0 - 0', 'Succession weak: emirs raised and deposed sultans at each death (1412, 1421, 1438, 1453, 1461); the bureaucracy and the Syrian provinces held.',
  '更替为弱：每逢君丧诸埃米尔即废立苏丹（1412—1461年凡五次）；官僚与叙利亚诸省未失。', {
  'econ': ('B', "Barsbay's state monopoly on pepper (1429) and the spice trade through Jidda: above the ordinary, below Ming and Venice.", '巴尔斯拜之胡椒官营（1429年）与经吉达之香料贸易：高于一般，未及明与威尼斯。', 'D2', 'row'),
  'mil': ('B', 'Made Cyprus tributary (1426), but failed at Rhodes (1440-1444): hegemony in the eastern Mediterranean, below the Ottomans.', '使塞浦路斯称臣（1426年），然攻罗得岛无功（1440—1444年）：称雄东地中海，未及奥斯曼。', 'D1', 'peer'),
  'cult': ('B', "Ibn Hajar's Fath al-Bari and al-Maqrizi's histories: Cairo still a centre of Sunni learning, below Florence and Herat.", '伊本·哈杰尔之《真主之开启》与马克里齐之史著：开罗仍为逊尼学术中心，未及佛罗伦萨与赫拉特。', 'D3', 'peer'),
  'tech': EGYT,
  'soc': ('C', 'Cairo lost some 90,000 in the plague of 1429-1430 (Dols), with more in 1438 and 1460; no toll for the whole realm is measured (D6).', '1429—1430年之疫开罗死约九万（多尔斯），1438、1460年复疫；未见全境之统计（D6）。', 'D6', 'capital')},
  srcs=('cairo_plague_1430',))
# ---- South America (region out of contact)
P('P00373-04', '0 0 0 0 +', 'Integration: the conquered valleys held through provincial centres at Farfán and Manchán; the other tests ordinary: one strong test.',
  '整合：以法尔凡、曼昌等省治控制所征诸谷；余项一般：仅一项为强。', {
  'econ': ('B', "Intervalley canals on the north coast and Chan Chan's metal workshops: the richest economy of the Andes before the Inca, below the world's leaders.", '跨谷水渠灌溉北岸，昌昌金属作坊：印加之前安第斯首富，未及世界领先者。', 'D2', 'lead'),
  'tech': ('C', 'Canals and arsenical bronze, without iron, the wheel, draught animals or writing: the toolkit weighed in one world frame (G1).', '有水渠与砷青铜，而无铁、车轮、役畜与文字：通盘以世界衡量（G1）。', 'D4', 'world'),
  'soc': ('C', 'Moving craftsmen to Chan Chan is a policy, not a livelihood fact; no famine or toll of a tenth recorded (G9).', '迁工匠于昌昌属政令，非生计事实；未见饥荒或十分之一之死亡（G9）。', 'D6', 'rep')})
# ---- South Asia
P('P00556-04', '0 0 + 0 0', "Law: Jayasthiti Malla's code of castes, land and offices; his three sons ruled jointly (1395-1428): one strong test.",
  '法令：贾亚斯提提·马拉之种姓、土地与官职法典；三子共治（1395—1428年）：仅一项为强。', {
  'tech': ('C', 'Newar temples are Culture and metal casting an inherited craft (G3.1): the ordinary toolkit of its age.', '尼瓦尔神庙属文化，金属铸造乃承袭之艺（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00565-02', *HOUSE('Aryacakravarti kings at Nallur under the suzerainty of Vijayanagara; no revolt or broken succession recorded.', '阿利耶查克拉瓦蒂王居纳卢尔，奉毗奢耶那伽罗为宗主；未见叛乱或继承断裂。'), {
  'mil': PATRON('Tributary to Vijayanagara; Kotte took the kingdom in 1450', '为毗奢耶那伽罗之纳贡属国；1450年为科特所取')})
P('P00640-05', '0 + 0 - 0', "Administration: revenue offices and nayaka governors; Succession weak: Harihara II's sons fought for the throne (1404-1406).",
  '行政：税务官署与纳亚卡总督；更替为弱：诃利诃罗二世诸子争位（1404—1406年）。')
P('P00648-02', '0 0 0 0 0', 'Tests ordinary: the Dakhni and foreign (Afaqi) nobles feuded at court, with the killing of the foreigners after Chakan (1446); no province was lost.',
  '五项皆属一般：德干派与外来派在朝相争，查坎之役后屠外来派（1446年）；未失一省。', {
  'econ': ('B', 'Bidar a great capital with bidri metalwork and Persian trade through Chaul and Dabhol: above the ordinary.', '比德尔为大都，有比德里金属器与经乔尔、达波尔之波斯贸易：高于一般。', 'D9', 'reg')})
P('P00648-04', '0 0 0 0 0', "Tests ordinary: Firuz Shah's long reign after the coup that opened the phase; Ahmad Shah took the throne from Firuz's son at its end (1422).",
  '五项皆属一般：开启本阶段之政变后菲鲁兹沙长期在位；阶段末艾哈迈德沙自菲鲁兹之子夺位（1422年）。')
P('P00656-05', '0 0 0 - 0', "Succession weak: Raja Ganesha's seizure of power and his son Jalaluddin's rule; the Ilyas Shahi line restored in 1435.",
  '更替为弱：罗阇甘尼沙夺权与其子贾拉勒丁之统治；1435年伊利亚斯沙希王系复辟。')
P('P00682-01', '0 0 0 0 0', "Tests ordinary: revenue officials and iqtas on the Delhi model; Ibrahim Shah's reign of 38 years with no revolt recorded.",
  '五项皆属一般：仿德里设税官与伊克塔；易卜拉欣沙在位三十八年，未见叛乱记载。', {
  'cult': ('B', "The Atala (1408) and Jhanjhri mosques in the Sharqi style and Jaunpur's colleges: a court centre, below Herat and Cairo.", '阿塔拉（1408年）与姜吉里清真寺之沙尔基式及江普尔诸学院：一廷之中心，未及赫拉特与开罗。', 'D3', 'peer')})
P('P00683-01', '0 + 0 0 0', "Administration: Ahmad Shah's crown lands under salaried officers; the tributary chiefs lie outside its own territory (G8.1): one strong test.",
  '行政：艾哈迈德沙之王田由领俸官员管理；纳贡诸酋不在自有领土之内（G8.1）：仅一项为强。')
P('P01381-05', '+ + 0 0 0', "Order: fifty years without revolt; Administration: Zain al-Abidin's land settlement and revenue reforms; the Brahmans recalled to office.",
  '秩序：五十年无叛乱；行政：宰因·阿比丁之田赋整顿与税制改革；召回婆罗门任职。', {
  'cult': ('B', 'Persian versions of the Mahabharata and Rajatarangini and the chronicles of Jonaraja and Srivara: a court centre, below Herat.', '《摩诃婆罗多》与《王河》之波斯文译本及约纳拉贾、室利瓦拉之史书：一廷之中心，未及赫拉特。', 'D3', 'peer'),
  'tech': ('C', 'Paper, shawl and papier-mâché crafts brought from Central Asia are received techniques and canals the ordinary toolkit (G3.1).', '自中亚引入之造纸、披肩与纸浆工艺属传入之技，水渠为通行技术（G3.1）。', 'D4', 'adopt')})
P('P01734-03', *HOUSE('kings ruling through clan nobles holding fiefs; no revolt or broken succession recorded.', '国王经领有采邑之宗族贵族统治；未见叛乱或继承断裂。'), {
  'econ': ('C', 'Caravan tolls of a desert fort between Sind and Gujarat: an ordinary economy.', '信德与古吉拉特之间沙漠堡城之商队通行税：一般经济。', 'D2', 'row')})
# ---- South Europe
P('P00176-25', '0 0 0 0 0', 'All five tests ordinary: Manuel II governed the city and the Morea despotate, built the Hexamilion; the 1422 siege external.',
  '五项皆属一般：曼努埃尔二世统治都城与摩里亚专制国，筑六里墙；1422年之围属外患。', {
  'econ': SMALL('Constantinople and the Morea traded through Venetian and Genoese hands', '君士坦丁堡与摩里亚之贸易经威尼斯、热那亚人之手')})
P('P00176-26', '0 0 0 0 0', "All five tests ordinary: the despots united the Morea; Demetrios' attack (1442) failed; the Union of Florence divided the court.",
  '五项皆属一般：专制公统一摩里亚；德米特里奥斯之攻（1442年）未成；佛罗伦萨合一分裂朝廷。', {
  'econ': SMALL('Tribute to the sultan and a shrunken capital trading through Venice and Genoa', '向苏丹纳贡，都城萎缩，贸易经威尼斯与热那亚'),
  'mil': PATRON('The Morea overrun through the Hexamilion (1423, 1431, 1446) and tribute paid to the sultan; Constantinople fell (1453)', '摩里亚屡遭侵夺，向苏丹纳贡；都城陷落（1453年）'),
  'cult': ('B', 'Plethon at Mistra and Bessarion carried Greek learning to Florence (1438-1439): two scholars\' work, taken up in Italy mostly after 1453.', '卜列东与贝萨里翁携希腊学术至佛罗伦萨（1438—1439年）：二人之业，意大利多于1453年后承之。', 'D3', 'one'),
  'tech': ('C', 'The Theodosian walls were old work and its few cannon received (G3.1): the ordinary toolkit of its age.', '狄奥多西城墙乃前代所筑，少量火炮系传入（G3.1）：当世通行技术。', 'D9', 'lab'),
  'soc': ('D', 'Murad II carried off some 60,000 captives from the Morea (1446), well over a tenth of its people (G9.2); the sack of 1453 ended it.', '穆拉德二世自摩里亚掳走约六万人（1446年），远逾十分之一（G9.2）；1453年之劫终之。', 'D6', 'deport')},
  srcs=('morea_1446',))
P('P00441-05', '- 0 0 - 0', 'Order and Succession weak: the city rose against its Visconti lord (1405) and Gambacorta sold it to Florence under siege (1406).',
  '秩序与更替为弱：城民起事反维斯孔蒂（1405年），甘巴科尔塔于围城中售之于佛罗伦萨（1406年）。')
P('P00502-05', '- 0 0 - 0', 'Order and Succession weak: factional risings and doges deposed until the city gave itself to Milan (1421).',
  '秩序与更替为弱：派系起事，总督屡遭废黜，至城邦归附米兰（1421年）。', {
  'tech': ('B', "Carracks of several hundred tons and Battista Beccari's portolan charts (1426, 1435): navigation above the ordinary.", '数百吨之卡拉克船与贝卡里之波特兰海图（1426、1435年）：航海高于一般。', 'D4', 'fact')})
P('P00502-06', '- 0 0 - 0', 'Order and Succession weak: Adorno and Fregoso doges overthrown in turn; the city gave itself to France (1458).',
  '秩序与更替为弱：阿多尔诺与弗雷戈索两家总督迭遭推翻；城邦归附法国（1458年）。', {
  'mil': ('C', 'Ponza (1435) took Alfonso V captive, but Aragon blockaded the city (1454-1458) and Pera fell (1453): one victory.', '蓬扎海战擒阿方索五世（1435年），然阿拉贡封锁城邦（1454—1458年），佩拉失陷：一胜而已。', 'D1', 'one'),
  'tech': ('B', "Carracks and Genoese charts and pilots in demand across the Mediterranean and Atlantic: navigation above the ordinary.", '卡拉克船与热那亚海图、领航员为地中海与大西洋所倚：航海高于一般。', 'D4', 'fact')})
P('P00509-09', '+ + 0 0 0', 'Order: no revolt from 1382 to 1433; Administration: the catasto of 1427 registered the households of the city and its territory; Pisa held.',
  '秩序：1382至1433年无叛乱；行政：1427年地籍登记全城及属地之户；保有比萨。', {
  'econ': ('A', 'Wool cloth and the Medici and Alberti banks across Europe, the florin the standard coin: with Venice and Bruges among the richest.', '毛呢与美第奇、阿尔贝蒂银行遍布欧洲，弗罗林为通行之币：与威尼斯、布鲁日并为最富。', 'D2', 'raise'),
  'cult': ('A', "Brunelleschi, Donatello, Masaccio and Bruni's civic humanism: the source of the Renaissance across Europe, with Ming and Herat.", '布鲁内莱斯基、多纳泰罗、马萨乔与布鲁尼之公民人文主义：文艺复兴之源，与明、赫拉特并列。', 'D3', 'cmp'),
  'soc': ('C', 'The plague of 1400 killed some 12,000 in the city, a fifth; no toll for the whole territory is measured (D6).', '1400年之疫城中死约一万二千人，五分之一；未见全境之死亡统计（D6）。', 'D6', 'capital')},
  srcs=('florence_plague_1400',))
P('P00528-02', '+ 0 + 0 0', 'Order: internal peace but for Alfarrobeira (1449); Law: the Ordenações Afonsinas (1446), the first complete code of the realm.',
  '秩序：除阿尔法罗贝拉之役（1449年）外境内太平；法令：《阿方索法典》（1446年），首部完整法典。', {
  'econ': ('B', 'Madeira sugar from the 1440s, the Azores and the first Guinea gold: above the ordinary, below Venice and Florence.', '1440年代起之马德拉蔗糖、亚速尔与最早之几内亚黄金：高于一般，未及威尼斯与佛罗伦萨。', 'D2', 'fact'),
  'mil': ('B', 'Aljubarrota (1385) and Ceuta (1415), but Tangier lost (1437): hegemony among neighbours, below the Ottomans.', '阿尔茹巴罗塔（1385年）与休达（1415年），然丹吉尔之役败（1437年）：称雄邻近，未及奥斯曼。', 'D1', 'peer'),
  'cult': ('B', "Fernão Lopes's chronicles and the Batalha monastery: one realm's letters and building, above the ordinary.", '费尔南·洛佩斯之编年史与巴塔利亚修道院：一国之文与营建，高于一般。', 'D3', 'fact'),
  'tech': ('A', 'The caravel and Atlantic wind-and-current sailing past Bojador (1434) to Guinea: at the world frontier with Ming, opening ocean trade.', '卡拉维尔船与驾驭大西洋风流之术，越博哈多尔角（1434年）至几内亚：与明并处世界前沿，开远洋贸易。', 'D4', 'cmp')},
  srcs=('portugal_aviz',))
P('P00533-10', '- 0 0 - -', 'Order and succession weak: Ostoja deposed (1404) and restored (1409), Tvrtko II as rival king; magnates held the provinces.',
  '秩序与更替为弱：奥斯托亚被废（1404年）复立（1409年），特弗尔特科二世对立称王；豪族据诸省。')
P('P00533-11', '0 0 0 0 -', 'Integration weak: Sandalj Hranić and Stjepan Vukčić held Hum and the south as their own; Tvrtko II paid the Ottomans tribute.',
  '整合为弱：桑达利·赫拉尼奇与斯捷潘·武克契奇据洪姆及南部为己有；特弗尔特科二世向奥斯曼纳贡。')
P('P00539-07', '0 0 + 0 0', 'Law: the Corts, the Generalitat and the Consulate of the Sea; Alfonso V ruled from Naples (1442-1458); the civil war of 1462-1472 came late (G4.1).',
  '法令：议会、常设代表团与《海事法》；阿方索五世居那不勒斯；1462年起之内战在后期（G4.1）。', {
  'cult': ('B', "Ausiàs March's poetry and Martorell's Tirant lo Blanc: Valencia's golden age of letters, read within Iberia.", '奥西亚斯·马尔克之诗与马托雷尔之《白骑士蒂朗》：瓦伦西亚文学黄金时代，流传限于伊比利亚。', 'D3', 'local'),
  'soc': ('C', 'The remença risings and the civil war of 1462-1472 came late; no famine or toll of about a tenth recorded (G9.2).', '依附农起事与1462—1472年内战在阶段后期；未见饥荒或约十分之一之死亡（G9.2）。', 'D6', 'livd')})
P('P00579-02', '0 0 0 - 0', 'Succession weak: the Infantes of Aragon fought Álvaro de Luna (Olmedo, 1445) and nobles crowned a rival king (1465).',
  '更替为弱：阿拉贡诸王子与卢纳相战（奥尔梅多，1445年），贵族另立对立之王（1465年）。', {
  'econ': ('B', 'Merino wool shipped from Burgos and Bilbao to Flanders and the trade of Seville: above the ordinary.', '美利奴羊毛自布尔戈斯、毕尔巴鄂运往佛兰德，并有塞维利亚之贸易：高于一般。', 'D2', 'fact'),
  'soc': ('C', 'The pogroms of 1391 killed thousands of Jews, well under a tenth of the people; no famine recorded (G9.2).', '1391年之屠杀死犹太人数千，远不及十分之一；未见饥荒（G9.2）。', 'D6', 'livd')})
P('P00580-08', '0 0 0 0 0', 'Tests ordinary: Muhammad VII and Yusuf III succeeded peacefully; one palace coup (1392).',
  '五项皆属一般：穆罕默德七世与优素福三世和平继位；一次宫廷政变（1392年）。', {
  'tech': ('C', 'Silk weaving, glazed ceramics and irrigation were inherited Andalusi crafts (G3.1): the ordinary toolkit of its age.', '丝织、釉陶与灌溉皆承袭之安达卢斯工艺（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P00580-09', '- 0 0 - 0', 'Order and Succession weak: Muhammad IX deposed and restored four times, Castile backing pretenders and the Banu Sarraj.',
  '秩序与更替为弱：穆罕默德九世四度被废复立，卡斯蒂利亚扶植觊觎者与塞拉吉家族。', {
  'tech': ('C', 'Silk weaving, glazed ceramics and irrigation were inherited crafts (G3.1): the ordinary toolkit of its age.', '丝织、釉陶与灌溉皆承袭之工艺（G3.1）：当世通行技术。', 'D4', 'adopt'),
  'soc': ('C', 'Noble factions are Governance; no famine or toll of about a tenth recorded (G9).', '贵族派系属治理；未见饥荒或约十分之一之死亡（G9）。', 'D6', 'rep')})
P('P00609-03', '- 0 0 - -', 'Order, Succession and Integration weak: Sforza and Braccio fought for Joanna II, who adopted Alfonso (1421) and then Louis III; barons held the provinces.',
  '秩序、更替与整合为弱：斯福尔扎与布拉乔相争，女王先后收养阿方索与路易三世；诸男爵据有诸省。')
P('P00609-09', '- 0 0 - -', 'Order, Succession and Integration weak: René captive in Burgundy (1435-1438) while Alfonso of Aragon conquered the kingdom.',
  '秩序、更替与整合为弱：勒内被囚于勃艮第（1435—1438年），阿拉贡之阿方索征服王国。')
P('P00669-04', '0 0 0 0 0', 'Tests ordinary: Đurađ held the magnates and the mining towns until the Ottoman conquest of 1439.',
  '五项皆属一般：久拉吉控制豪族与矿城，至1439年奥斯曼征服。', {
  'mil': PATRON('Tribute to the sultan, then Murad II took Smederevo (1439) and held the despotate until 1444', '向苏丹纳贡，后穆拉德二世取斯梅代雷沃（1439年），据之至1444年'),
  'tech': GUNS('The fortress of Smederevo and its walls', '斯梅代雷沃要塞及其城墙')})
P('P00685-15', '- 0 0 - -', "Order, Succession and Integration weak: rival factions, Pavia and Lodi seceding, and Sforza's siege ending the republic (1450).",
  '秩序、更替与整合为弱：派系相争，帕维亚与洛迪分离，斯福尔扎之围终结共和（1450年）。')
P('P02188-08', '0 0 0 0 0', 'Tests ordinary: Navarrese captains and then Centurione Zaccaria ruled with a small court.',
  '五项皆属一般：纳瓦拉佣兵首领，后为岑图里奥内·扎卡里亚，以小廷统治。', {
  'mil': ('D', 'The Byzantine despots took its towns piece by piece until Centurione surrendered (1430): repeatedly overrun.', '拜占庭专制公逐步夺其城镇，至岑图里奥内投降（1430年）：屡遭侵夺。', 'D1', 'lab')})
P('P02195-04', '0 0 0 0 0', 'All five tests ordinary: a tributary ruler kept his own court and lands; no civil war or rival ruler recorded.',
  '五项皆属一般：纳贡之主保有其廷与领地；未见内战或对立之主。', {
  'mil': PATRON('An Ottoman tributary after Ioannina surrendered (1430), left with Arta', '约阿尼纳投降（1430年）后为奥斯曼纳贡属国，仅余阿尔塔')})
P('P02196-03', '0 0 0 0 0', 'All five tests ordinary: a tributary ruler kept his own court and lands; no civil war or rival ruler recorded.',
  '五项皆属一般：纳贡之主保有其廷与领地；未见内战或对立之主。', {
  'mil': PATRON('Tributary to the Ottomans, with Thebes taken by Constantine and returned by Murad II (1444-1446)', '向奥斯曼纳贡，底比斯为君士坦丁所取后又归还（1444—1446年）')})
P('P02208-03', '- 0 0 - 0', 'Order and Succession weak: the Shpata heirs fought each other until Carlo Tocco took Arta (1416).',
  '秩序与更替为弱：什帕塔诸继承人相争，至卡洛·托科取阿尔塔（1416年）。', {
  'mil': ('D', 'Lost Arta to Carlo Tocco (1416) after years of war with Ioannina: could not defend its territory.', '与约阿尼纳交战多年后失阿尔塔于卡洛·托科（1416年）：无力守土。', 'D1', 'lab')})
P('P02210-01', '0 0 0 0 0', 'Tests ordinary: Skanderbeg captain of the League of Lezhë; the Dukagjini left the league (1450).',
  '五项皆属一般：斯坎德培为莱什联盟统帅；杜卡吉尼家族退出联盟（1450年）。', {
  'mil': ('B', 'Skanderbeg beat larger Ottoman armies (Torvioll 1444, Otonetë 1446) and held Krujë (1450): held the Ottomans, below them in arms.', '斯坎德培屡败兵力占优之奥斯曼军（1444、1446年），守住克鲁亚（1450年）：抗衡而不及奥斯曼。', 'D1', 'peer')})
# ---- Southeast Asia
P('P00601-05', *HOUSE('Queen Nahrasiyah reigned to 1428 under Ming protection; no revolt recorded.', '女王纳赫拉西亚在明之庇护下在位至1428年；未见叛乱。'))
P('P00616-07', '0 0 0 - 0', "Succession weak: Bhre Wirabhumi's claim led to the Regreg war (1404-1406), won by Wikramawardhana; the other tests ordinary.",
  '更替为弱：维拉布米争位致雷格雷格之战（1404—1406年），维克拉马瓦尔达纳胜；余项一般。', {
  'mil': ('C', 'Singapura sacked (1398), but the Regreg war and Palembang lost to Chinese freebooters: held its own (§4.2 C).', '劫掠新加坡拉（1398年），然有雷格雷格之战，巨港落入华人海寇之手：守土而已（§4.2 C）。', 'D1', 'held'),
  'cult': ('C', 'Court rites and terracotta at Trowulan in the common forms; no work of the phase is named (G10).', '特罗武兰之宫廷礼仪与陶塑循通行之式；未见本阶段之作品（G10）。', 'D3', 'lab'),
  'tech': GUNS('Bronze cetbang guns, with brick building under Culture,', '青铜火炮，砖构另计文化，')})
P('P00655-06', '0 0 0 - +', 'Integration: Sukhothai absorbed (1438); Succession weak: Ai Phraya and Yi Phraya killed each other in a duel for the throne (1424).',
  '整合：并苏可泰（1438年）；更替为弱：艾帕耶与伊帕耶争位决斗同死（1424年）。', {
  'mil': ('B', 'Took Angkor (1431) and absorbed Sukhothai (1438): hegemony among neighbours, below the Ottomans and Ming.', '攻取吴哥（1431年），并苏可泰（1438年）：称雄邻近，未及奥斯曼与明。', 'D1', 'peer')})
P('P00657-06', '0 + 0 0 0', "Administration: Samsenthai's census of 1376 counted the men of the müang; his reign ended in peace (1416): one strong test.",
  '行政：桑森泰1376年之户口清查统计诸勐丁口；其朝以太平终（1416年）：仅一项为强。', {
  'cult': ('C', 'Buddhist monasteries founded at Luang Prabang in the common Theravada forms; no work of note.', '于琅勃拉邦兴建上座部寺院，循通行之式；无著名作品。', 'D3', 'lab')})
P('P00697-05', '0 + 0 - 0', 'Administration: bendahara, temenggung and harbour masters under the sultan; Succession weak: Muzaffar Shah took the throne in the coup of 1445.',
  '行政：苏丹之下设宰相、警务大臣与港务官；更替为弱：穆扎法尔沙于1445年政变登位。', {
  'econ': ('B', 'A rising entrepôt for Gujarati, Chinese and Javanese ships under Ming protection: first of the straits, below Venice and Cairo.', '在明庇护下兴起之转口港，聚古吉拉特、中国与爪哇船舶：海峡之首，未及威尼斯与开罗。', 'D2', 'peer')})
P('P00708-04', '0 0 0 0 0', 'Tests ordinary: Lê Lợi\'s war council under a nominal Trần emperor; a short phase read on what it shows (G8.1).',
  '五项皆属一般：黎利之军中会议奉名义上之陈帝；短阶段就其所见判读（G8.1）。', {
  'mil': ('B', 'Destroyed the Ming armies at Tốt Động (1426) and Chi Lăng (1427) and freed Đại Việt: two victories over Ming, without wider reach.', '于卒洞（1426年）与支棱（1427年）歼明军，光复大越：两胜明军，然无更远之投射。', 'D1', 'one')})
P('P00708-05', '0 + 0 - 0', "Administration: new central offices and the examinations of 1442; Succession weak: Thái Tông's sudden death (1442) and Nghi Dân's coup (1459).",
  '行政：新设中央官署与1442年科举；更替为弱：太宗暴卒（1442年）与宜民政变（1459年）。', {
  'cult': ('B', "Nguyễn Trãi's Bình Ngô đại cáo (1428), a declaration of independence: one work, read within Đại Việt.", '阮廌之《平吴大诰》（1428年），独立之宣言：一部之作，流传限于大越。', 'D3', 'one')})
# ---- West Africa
P('P00582-07', '0 0 0 - -', 'Succession weak: palace coups and a powerful kankoro-sigui; Integration weak: Gao lost and Timbuktu taken by the Tuareg (1433).',
  '更替为弱：宫廷政变与权重之宫相；整合为弱：失加奥，廷巴克图为图阿雷格所取（1433年）。')
# ---- West Asia
P('P00508-05', '0 0 0 - 0', 'Limited evidence; Succession weak: rival claimants backed by the Timurid overlords.',
  '证据有限；更替为弱：对立之继承者各有帖木儿宗主扶植。', {
  'econ': SMALL('Herding and farming in the Zagros highlands', '扎格罗斯高地之畜牧与农耕'),
  'mil': PATRON('A tributary of the Timurids, ruling by their leave', '为帖木儿王朝纳贡属国，赖其许可统治')})
P('P00560-03', '0 0 0 - 0', 'Succession weak: John IV had his father Alexios IV killed (1429); the city held its own until 1461.',
  '更替为弱：约翰四世使人杀其父阿莱克修斯四世（1429年）；城邦自保至1461年。', {
  'mil': PATRON('Tributary first to Timur and then to the Ottomans', '先后向帖木儿与奥斯曼纳贡')})
P('P00577-06', '- 0 0 - -', 'Order, Succession and Integration weak: slave regiments made and unmade sultans; the Tahirids took the south.',
  '秩序、更替与整合为弱：奴隶军团废立苏丹；塔希尔家族取南部。', {
  'mil': ('C', 'Slave-soldier revolts are Order (G3.1); no foreign overrunning before the Tahirids took Aden (1454) at the end.', '奴隶兵变属秩序（G3.1）；阶段末塔希尔家族取亚丁（1454年）以前未遭外敌侵夺。', 'D1', 'civ'),
  'soc': ('C', 'Plague and disorder are named, but no famine or toll of about a tenth is recorded (G9.2).', '有瘟疫与动乱之记载，然未见饥荒或约十分之一之死亡（G9.2）。', 'D6', 'livd')})
P('P00583-05', *HOUSE('the house and its military household under Timurid suzerainty; no revolt recorded.', '王族及其亲军奉帖木儿王朝为宗主；未见叛乱。'), {
  'mil': PATRON('A tributary of the Timurids after Timur sacked Sistan (1383)', '帖木儿劫掠锡斯坦（1383年）后为其纳贡属国')})
P('P00599-03', *HOUSE("the bey's house and the march warriors; no revolt recorded.", '贝伊家族与边地武士；未见叛乱。'), {
  'mil': PATRON('Restored by Timur (1402) and annexed by the Ottomans (1424)', '由帖木儿复立（1402年），为奥斯曼所并（1424年）')})
P('P00621-07', '- 0 0 - -', "Order, Succession and Integration weak: four sons of Bayezid fought for eleven years; the Anatolian beyliks restored by Timur.",
  '秩序、更替与整合为弱：巴耶济德四子相争十一年；安纳托利亚诸贝伊国由帖木儿复立。', {
  'mil': ('C', "Ankara (1402) opened the phase; the princes' war is Governance (G3.1), and their armies still held the Balkans.", '安卡拉之役（1402年）开启本阶段；诸王子之战属治理（G3.1），其军仍守巴尔干。', 'D1', 'civ'),
  'soc': ('C', "No famine or toll of about a tenth recorded; Bedreddin's revolt came in 1416, after the phase.", '未见饥荒或约十分之一之死亡；贝德雷丁之乱在1416年，已在本阶段之后。', 'D6', 'livd')})
P('P00621-08', '0 + 0 0 +', 'Administration: timar registers (from 1431) and the Porte rebuilt; Integration: Aydin, Menteşe, Teke and Germiyan reabsorbed (1414-1429).',
  '行政：蒂马尔册籍（1431年起）与朝廷重建；整合：重并艾登、门特谢、特凯与格尔米扬。', {
  'econ': ('B', "Bursa's silk and spice trade and the beyliks' revenues reunited: above the ordinary, below Venice and Cairo.", '布尔萨之丝绸与香料贸易，诸贝伊国之岁入重归：高于一般，未及威尼斯与开罗。', 'D2', 'fact'),
  'mil': ('A', 'Varna (1444) and Kosovo (1448) won against crusades led by Hungary, the Morea broken (1446): among the strongest of its age, with Ming.', '瓦尔纳（1444年）与科索沃（1448年）大败匈牙利所领十字军，破摩里亚：与明并为当世最强。', 'D1', 'cmp'),
  'cult': ('B', "Bursa's Green Mosque and Edirne's Üç Şerefeli mosque, with the first Ottoman chronicles: above the ordinary.", '布尔萨绿色清真寺与埃迪尔内三阳台清真寺，及最早之奥斯曼编年史：高于一般。', 'D3', 'fact'),
  'tech': ('C', "Cannon were cast and used as others used them and are Military (G3.1); the ladder's B is listed for the M1d close.", '火炮之铸造与使用同于他国，且属军事（G3.1）；阶梯之B列入M1d收尾。', 'D7', 'rungX')})
P('P00622-03', *HOUSE("Yakub II ruled with the march warriors until the Ottomans took him (1411); no revolt recorded.", '雅库布二世与边地武士共治，至为奥斯曼所擒（1411年）；未见叛乱。'), {
  'mil': PATRON('Restored by Timur (1402) and under Ottoman pressure', '由帖木儿复立（1402年），受奥斯曼压迫')})
P('P00622-04', *HOUSE("Yakub II ruled as an Ottoman vassal and left the beylik to Murad II (1429).", '雅库布二世为奥斯曼附庸，将贝伊国遗赠穆拉德二世（1429年）。'), {
  'mil': PATRON('An Ottoman vassal until the bequest of 1429', '为奥斯曼附庸，至1429年遗赠')})
P('P00626-03', *HOUSE('the house, its slave troops and tribal allies; no revolt recorded.', '王族、奴隶兵与部落盟友；未见叛乱。'), {
  'mil': PATRON('Tributary to the kings of Hormuz', '向霍尔木兹王纳贡')})
P('P00638-04', '- 0 0 - -', 'Order, Succession and Integration weak: Sultan Ahmad killed (1410), Baghdad lost, rival princes in Shushtar and Basra.',
  '秩序、更替与整合为弱：苏丹艾哈迈德被杀（1410年），失巴格达，舒什塔尔与巴士拉诸王子相争。', {
  'mil': ('D', 'Lost Baghdad to the Qara Qoyunlu (1410) and survived in lower Iraq at their sufferance: could not defend its territory.', '失巴格达于黑羊王朝（1410年），赖其容忍苟存于下伊拉克：无力守土。', 'D1', 'lab')})
P('P00672-08', '- 0 0 - 0', 'Order and Succession weak: three Timurid invasions, and Iskandar killed by his son (1438).',
  '秩序与更替为弱：帖木儿王朝三度来侵，伊斯坎达尔为其子所杀（1438年）。', {
  'mil': PATRON('Beaten by Shah Rukh three times (1421, 1429, 1435) and made tributary', '三败于沙哈鲁（1421、1429、1435年），被迫纳贡')})
P('P00674-05', '- 0 0 - -', "Order, Succession and Integration weak: Qara Osman's sons fought each other for twenty years.",
  '秩序、更替与整合为弱：卡拉·奥斯曼诸子相争二十年。')
P('P00687-05', *HOUSE("the ruler's house and the Turkmen emirs at Adana; no revolt recorded.", '统治家族与阿达纳之土库曼埃米尔；未见叛乱。'), {
  'mil': PATRON("Na'ibs of Adana appointed by Cairo", '为开罗所任命之阿达纳总督')})
P('P01410-01', *HOUSE("Kiya Husayn I and his house at Firuzkuh; no revolt recorded.", '基亚·侯赛因一世及其家族居菲鲁兹库赫；未见叛乱。'), {
  'econ': SMALL('A small district and a few castles', '一小区域与数座城堡'),
  'mil': PATRON('Held Firuzkuh under Timurid suzerainty', '在帖木儿王朝宗主权下据菲鲁兹库赫')})
P('P01954-03', *HOUSE("Orhan and Khidr Shah ruled with the march warriors; no revolt recorded.", '奥尔汗与希德尔沙与边地武士共治；未见叛乱。'), {
  'mil': PATRON('Restored by Timur (1402) and annexed by Mehmed I (1410)', '由帖木儿复立（1402年），为穆罕默德一世所并（1410年）')})
P('P01955-03', *HOUSE('Hacı Emir II and his house; no revolt recorded.', '哈吉·埃米尔二世及其家族；未见叛乱。'), {
  'econ': SMALL('A small district and a few towns', '一小区域与数座城镇'),
  'mil': PATRON('Restored by Timur and absorbed by the Ottomans (1427)', '由帖木儿复立，为奥斯曼所并（1427年）')})
P('P01956-02', '0 0 0 - 0', 'Limited evidence; Succession weak: Mahmud and Hasan restored by Timur, then the house divided.',
  '证据有限；更替为弱：马哈茂德与哈桑由帖木儿复立，其后家族分裂。', {
  'econ': SMALL('A small district and a few towns', '一小区域与数座城镇'),
  'mil': PATRON('Restored by Timur and absorbed by the Ottomans (1428)', '由帖木儿复立，为奥斯曼所并（1428年）')})
P('P01958-05', *HOUSE('Kayumarth I ruled 48 years from Nur; no revolt recorded.', '卡尤马尔斯一世自努尔统治四十八年；未见叛乱。'), {
  'econ': SMALL('A small district and a few castles', '一小区域与数座城堡')})
P('P01962-02', '- 0 0 - 0', "Order and Succession weak: the Sari and Amol branches of the house fought for Mazandaran.",
  '秩序与更替为弱：萨里与阿莫勒两支为马赞德兰相争。', {
  'mil': PATRON("Restored under Shah Rukh's suzerainty", '在沙哈鲁宗主权下复立')})
# ---- West Europe
P('P02085-07', '+ + + 0 0', "Order: ducal peace from 1381 to the Mad War; Administration: the hearth census of 1426-1443; Law: the ducal Parlement and the written custom.",
  '秩序：1381年起公国太平；行政：1426—1443年之户口清查；法令：公国高等法院与成文习惯法。', srcs=('brittany_feux_1426',))
P('P02097-01', '+ + 0 0 0', 'Order: Flanders at peace after Ghent submitted (1385); Administration: chambers of accounts at Dijon and Lille (1386).',
  '秩序：根特归顺（1385年）后佛兰德太平；行政：第戎与里尔之审计院（1386年）。', {
  'econ': ('A', 'Flemish cloth and Bruges, the great market of northern Europe: with Venice and Florence among the richest of its age.', '佛兰德呢绒与北欧大市场布鲁日：与威尼斯、佛罗伦萨并为当世最富。', 'D2', 'cmp'),
  'cult': ('B', "Claus Sluter's Well of Moses at Champmol and Philip the Bold's patronage: one court's art, below Florence.", '克劳斯·斯吕特之尚莫尔“摩西之井”与勇敢者腓力之赞助：一廷之艺，未及佛罗伦萨。', 'D3', 'one'),
  'tech': ('C', 'No technique of its own is named; Flemish crafts were the ordinary toolkit of its age (G10).', '未见自身之技术；佛兰德工艺为当世通行（G10）。', 'D4', 'lab')})
P('P02097-02', '0 + + 0 0', 'Administration: chambers of accounts and a common coinage (1433); Law: the Great Council as court of appeal; each province kept its own estates.',
  '行政：审计院与统一币制（1433年）；法令：大议会为上诉法庭；各省仍保有其议会。', {
  'econ': ('A', 'Bruges and Antwerp, hub of Hanseatic, Italian and English trade: with Venice and Florence among the richest of its age.', '布鲁日与安特卫普为汉萨、意大利与英格兰贸易枢纽：与威尼斯、佛罗伦萨并为当世最富。', 'D2', 'cmp'),
  'mil': ('B', 'Ally of England, then arbiter of France at Arras (1435), with a great artillery train: hegemony among neighbours.', '先为英格兰之盟，后于阿拉斯（1435年）裁决法国之事，拥大型炮队：称雄邻近。', 'D1', 'peer'),
  'cult': ('A', 'Van Eyck and Rogier, with Dufay and Binchois: painting and music taken up from Naples and Milan to Castile, with Florence.', '凡·艾克与罗希尔，及迪费与班舒瓦：其画与乐为那不勒斯、米兰至卡斯蒂利亚所承，与佛罗伦萨并列。', 'D7', 'rungup'),
  'tech': ('B', "Holland's drainage mills and polders (Burgundian from 1433) and the Flemish looms: technique above the ordinary, as the ladder.", '荷兰之排水风车与圩田（1433年归勃艮第）及佛兰德织机：技术高于一般，同阶梯。', 'D4', 'rung')},
  srcs=('burgundy_painting',))

# ================================================================ THE REST, BY RULE (Governance cells other than C, C lines naming a weakness, and a few lines)
def Q(sid, tests, gov_en, gov_zh, cells=None, srcs=()):
    assert sid not in REST, sid
    REST[sid] = (tests, gov_en, gov_zh, cells or {}, srcs)
Q('P00301-08', '- 0 0 - -', 'Order, Succession and Integration weak: some fifteen mais in rapid succession, many killed, and the court driven from Kanem to Bornu.',
  '秩序、更替与整合为弱：约十五位迈相继速替，多人被杀，朝廷自加涅姆迁往博尔努。')
Q('P00707-01', '0 + + 0 0', "Administration: calpixque tribute collectors in the subject towns; Law: Moctezuma I's laws for nobles and commoners; the allies shared tribute.",
  '行政：属城设征贡官；法令：蒙特祖马一世为贵族与平民立法；三城分享贡赋。')
Q('P02444-02', '0 0 0 - 0', 'Succession weak: Maxtla seized the throne from his brother (1426) and fell to the Triple Alliance (1428).',
  '更替为弱：马斯特拉自其弟夺位（1426年），旋亡于三城同盟（1428年）。')
Q('P00602-09', '0 0 0 - 0', "Succession weak: five emperors in five years after Yeshaq's death (1429-1434).",
  '更替为弱：耶沙克死后五年间五易其帝（1429—1434年）。')
Q('P00701-04', '0 0 0 0 0', 'Tests ordinary: the brothers Jamal ad-Din and Badlay succeeded in turn at Dakkar; no revolt recorded.',
  '五项皆属一般：贾迈勒丁与巴德莱兄弟于达卡尔相继；未见叛乱。')
Q('P00647-05', '0 0 0 0 -', 'Integration weak: khans dependent on the Dughlat amirs, who held Kashgar as their own.',
  '整合为弱：汗依附杜格拉特埃米尔，后者据喀什噶尔为己有。')
Q('P00647-06', '0 0 0 - 0', 'Succession weak: Esen Buqa against his brother Yunus, who was backed by the Timurids.',
  '更替为弱：也先不花与其弟羽奴思相争，后者有帖木儿王朝支持。')
Q('P00663-03', '- 0 0 - -', 'Order, Succession and Integration weak: khans raised and killed by the Oirat and eastern chiefs.',
  '秩序、更替与整合为弱：诸汗为瓦剌与东部诸首领所立所杀。')
Q('P00710-05', '0 0 0 - 0', 'Succession weak: the Shiro-Furi disturbance (1453) and the coup that ended the First Shō (1469).',
  '更替为弱：志鲁布里之乱（1453年）与终结第一尚氏之政变（1469年）。')
Q('P01441-01', '- 0 0 - 0', 'Order and Succession weak: rival claimants and the murder of Ōōso (1413).',
  '秩序与更替为弱：对立之继承者与汪应祖遇弑（1413年）。')
Q('P00573-10', '0 0 0 - 0', 'Succession weak: Edigu made and unmade khans; the realm held together until his death (1419).',
  '更替为弱：也迪古废立诸汗；至其死（1419年）国家未裂。')
Q('P00573-11', '- 0 0 - -', 'Order, Succession and Integration weak: rival khans, with Crimea and Kazan breaking away.',
  '秩序、更替与整合为弱：诸汗并立，克里米亚与喀山分离。')
Q('P00584-10', '- 0 0 - -', 'Order, Succession and Integration weak: Švitrigaila against Sigismund Kęstutaitis, the Ruthenian lands divided; Sigismund murdered (1440).',
  '秩序、更替与整合为弱：斯维特里盖拉与齐格蒙塔斯相争，鲁塞尼亚之地分裂；齐格蒙塔斯遇刺（1440年）。')
Q('P00589-06', '0 0 0 0 +', 'Integration: Ivan and Boris absorbed the appanages of Kashin and Kholm; the other tests ordinary: one strong test.',
  '整合：伊凡与鲍里斯并卡申与霍尔姆诸封邑；余项一般：仅一项为强。')
Q('P00600-13', '- 0 0 - 0', 'Order and Succession weak: Yury and his sons fought Vasily II for the throne (1425-1453), taking Moscow and blinding him (1446).',
  '秩序与更替为弱：尤里父子与瓦西里二世争位（1425—1453年），夺莫斯科并刺瞎之（1446年）。')
Q('P00651-02', '0 0 0 0 0', "Tests ordinary: self-government by the veche beside Moscow's governor; no revolt recorded.",
  '五项皆属一般：市民大会自治，与莫斯科所派总督并存；未见叛乱。')
Q('P00581-09', '- 0 0 - 0', 'Order and Succession weak: short reigns and civil war, sultans set up by Fez and Tunis.',
  '秩序与更替为弱：在位短促，内战不息，苏丹由非斯与突尼斯所立。')
Q('P00562-09', '- - 0 0 -', 'Order, Administration and Integration weak: a nominal sultan beside the regent Mallu Iqbal, revenue gone with the provinces.',
  '秩序、行政与整合为弱：名义苏丹与摄政马卢·伊克巴勒并立，诸省既失，岁入随之而尽。')
Q('P00562-19', '0 0 0 - 0', 'Succession weak: Mubarak Shah murdered by his nobles (1434); rule through factions in the Doab.',
  '更替为弱：穆巴拉克沙为贵族所弑（1434年）；经派系统治河间地。')
Q('P00569-05', '0 0 0 0 0', 'Tests ordinary: a reign of 55 years; Jaffna (1450) and the Vanni came under the crown only late in it.',
  '五项皆属一般：在位五十五年；贾夫纳（1450年）与万尼迟至后期方归王权。')
Q('P00656-04', '0 0 0 - 0', 'Succession weak: Raja Ganesha made and unmade sultans (1409-1414).',
  '更替为弱：罗阇甘尼沙废立苏丹（1409—1414年）。')
Q('P00660-01', '+ 0 + + 0', 'Order: no revolt recorded; Law: the Statute of 1272 and its courts; Succession: a rector chosen each month by the councils.',
  '秩序：未见叛乱；法令：1272年《城市法》及其法庭；更替：议会每月选任执政官。')
Q('P00633-02', '0 0 0 - 0', 'Succession weak: Vlad I held the throne against Mircea (1394-1397).',
  '更替为弱：弗拉德一世与米尔恰争位（1394—1397年）。')
Q('P00633-06', '- 0 0 - 0', 'Order and Succession weak: civil war between the Drăculești and the Dănești.',
  '秩序与更替为弱：德拉库列什蒂与丹内什蒂两家内战。')
Q('P00646-01', '0 0 0 - 0', "Succession weak: Alexander the Good's sons fought for the throne (1432-1456).",
  '更替为弱：善良的亚历山大诸子争位（1432—1456年）。')
Q('P00685-13', '- 0 0 - -', 'Order, Succession and Integration weak: a minor duke, his captains seizing the cities, Giovanni Maria murdered (1412).',
  '秩序、更替与整合为弱：幼主在位，诸将各据城市，乔万尼·马里亚遇刺（1412年）。')
Q('P00685-14', '+ + 0 0 0', 'Order: Lombardy held without revolt after 1421; Administration: the ducal council and chancery ran the reconquered cities.',
  '秩序：1421年后伦巴第无叛乱；行政：公爵议会与文书院治理收复诸城。')
Q('P00702-11', '0 + + 0 0', 'Administration and Law: the Statuta Sabaudiae (1430) set offices, courts and procedure for the whole duchy.',
  '行政与法令：《萨伏依法令》（1430年）为全公国定官职、法庭与程序。')
Q('P00725-11', '+ 0 0 0 +', 'Order: Niccolò III ruled 48 years without revolt; Integration: Ferrara, Modena and Reggio held together.',
  '秩序：尼科洛三世在位四十八年无叛乱；整合：费拉拉、摩德纳与雷焦合而治之。')
Q('P02180-07', '- 0 0 - 0', 'Order and Succession weak: disputed patriarchs and civil war, then the Venetian conquest (1418-1420).',
  '秩序与更替为弱：宗主教之争与内战，继以威尼斯征服（1418—1420年）。')
Q('P02209-01', '- 0 0 0 -', 'Order and Integration weak: clan warfare and a weak central power.',
  '秩序与整合为弱：氏族相战，中央孱弱。')
Q('P00153-22', '0 0 0 - 0', 'Succession weak: war among the princes from the 1440s.',
  '更替为弱：1440年代起诸王子相战。')
Q('P00585-08', '0 0 0 0 0', 'Tests ordinary: the succession war opened the phase (G8.1); Borommapan ruled under Ayutthaya to 1438.',
  '五项皆属一般：继承之战开启本阶段（G8.1）；波隆玛班在阿瑜陀耶之下统治至1438年。')
Q('P00611-07', '0 0 0 0 +', 'Integration: Razadarit united the three Mon regions; the other tests ordinary: one strong test.',
  '整合：罗娑陀利统一孟人三区；余项一般：仅一项为强。')
Q('P00611-08', '0 0 0 - 0', 'Succession weak: succession crises of 1446-1454.',
  '更替为弱：1446—1454年继承危机。')
Q('P00662-01', '0 0 0 0 -', 'Integration weak: the war with Pegu exhausted the kingdom and its vassals were restless.',
  '整合为弱：与勃固之战耗尽国力，诸附庸不安。')
Q('P00691-01', '0 + 0 0 0', 'Administration: a census, limits on landholding and examinations; the Ming conquest (1406-1407) ended it: one strong test.',
  '行政：清查户口、限田与科举；明之征服（1406—1407年）终之：仅一项为强。')
Q('P01610-03', '- 0 0 - 0', 'Order and Succession weak: succession wars decided by outside armies.',
  '秩序与更替为弱：继承之战由外军裁决。')
Q('P01945-07', '- 0 0 - -', 'Order, Succession and Integration weak: rival imams divided the highlands.',
  '秩序、更替与整合为弱：诸伊玛目并立，分割高地。')
Q('P00591-04', '0 0 0 - 0', "Succession weak: a divided house and short reigns after Timur's restoration.",
  '更替为弱：帖木儿复立之后家族分裂，在位短促。')
Q('P00341-13', '0 0 0 - -', 'Succession weak: long minorities and James I captive, then murdered (1437); Integration weak: the Douglases and the Lords of the Isles.',
  '更替为弱：幼主频仍，詹姆斯一世被俘后遇弑（1437年）；整合为弱：道格拉斯家族与群岛领主。')
Q('P00487-10', '0 0 0 - 0', 'Succession weak: kings deposed in 1461, 1470, 1471 and 1483 by magnate factions; Order held for most of the years (G4.1).',
  '更替为弱：1461、1470、1471、1483年国王为权贵派系所废；多数年份秩序未失（G4.1）。')
Q('P02080-02', '0 0 0 - 0', 'Succession weak: kingship contested within the royal kin; kings often killed.',
  '更替为弱：王族内争夺王位，国王屡遭杀害。')
Q('P02092-02', '+ 0 + 0 0', 'Order: no war in Béarn under the Foix lords; Law: the Fors of Béarn and the Estates; Pau the capital (1464).',
  '秩序：富瓦诸领主治下贝阿恩无战事；法令：《贝阿恩习惯法》与三级会议；以波城为都（1464年）。')

SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z, k='size': ('C', e, z, 'D10', k)
T31 = lambda e, z, k='g31': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='most': ('C', e, z, 'D10', k)
REST_CELLS = {
 'P00707-01': {'tech': T31('Aqueducts and causeways are Culture, and the stone toolkit lacked metal tools and draught animals (G3.1, G1).', '引水渠与堤道属文化，石器工具无金属与役畜（G3.1、G1）。', 'world')},
 'P02444-02': {'econ': ECC('The tribute of the Basin is Military (G3.1); maize and lake trade: an ordinary economy.', '盆地之贡赋属军事（G3.1）；玉米与湖上贸易：一般经济。', 'conq')},
 'P00701-04': {'cult': ('B', 'Its sultans remembered as warrior saints, their wars told in Cairo by al-Maqrizi: above the ordinary.', '其苏丹被奉为战士圣徒，其战事为开罗之马克里齐所记：高于一般。', 'D9', 'reg')},
 'P00710-04': {'econ': ('B', "Shō Hashi's trade with China, Japan, Korea, Siam and Malacca: an entrepôt above the ordinary.", '尚巴志与中国、日本、朝鲜、暹罗、满剌加通商：转口贸易高于一般。', 'D9', 'reg')},
 'P00710-05': {'econ': ('B', 'An entrepôt between China, Japan, Korea, Siam and Malacca: above the ordinary.', '中国、日本、朝鲜、暹罗与满剌加之间之转口港：高于一般。', 'D9', 'reg')},
 'P00719-06': {'mil': MILC("Its lords' service as condottieri for others is their own career, not Urbino's arms (G3).", '其君主为他国佣兵队长，乃个人之业，非乌尔比诺之军力（G3）。', 'svc')},
 'P02183-03': {'mil': MILC("Gianfrancesco's command of Venice's armies is his own career, not Mantua's arms (G3).", '贾恩弗朗切斯科统率威尼斯之军，乃个人之业，非曼托瓦之军力（G3）。', 'svc')},
 'P02184-02': {'mil': MILC("Its lords' service as condottieri for others is their own career, not Rimini's arms (G3).", '其君主为他国佣兵队长，乃个人之业，非里米尼之军力（G3）。', 'svc')},
 'P02184-03': {'mil': MILC("Sigismondo's service as condottiere for others is his own career, not Rimini's arms (G3).", '西吉斯蒙多为他国佣兵队长，乃个人之业，非里米尼之军力（G3）。', 'svc'),
               'tech': T31("Castel Sismondo is a fortress and Valturio's De re militari a military manual (G3.1): the ordinary toolkit.", '西斯蒙多城堡属要塞，瓦尔图里奥《论军事》乃兵书（G3.1）：当世通行技术。')},
 'P00440-02': {'tech': T31('Quilted armour, iron helmets and mail are a military arm received from the north (G3.1): the ordinary toolkit.', '棉甲、铁盔与锁子甲属自北方传入之军备（G3.1）：当世通行技术。')},
 'P00199-11': {'mil': MILC("Art Óg withstood Richard II's expeditions (1394-1399): held its own (§4.2 C).", '阿尔特·奥格抵御理查二世两次远征（1394—1399年）：守土自保（§4.2 C）。', 'held')},
 'P02098-01': {'cult': ('C', 'A castle town of a few thousand; small is not D (§4.3 D asks for a mainly oral culture).', '数千人之堡镇；狭小不等于D（§4.3 D指以口述为主之文化）。', 'D10', 'size'),
               'mil': MILC('Lost the rock to Milan (1428) at the end (G4.1); no earlier overrunning recorded.', '阶段末失岩堡于米兰（1428年）（G4.1）；此前未见侵夺。')},
 'P00685-13': {'soc': SOCC('Disorder is Governance; plague is named without a toll of about a tenth (G9.2).', '动乱属治理；有瘟疫而未见约十分之一之死亡（G9.2）。')},
 'P02180-07': {'mil': MILC("Venice's conquest (1418-1420) came at the end (G4.1); the civil war is Governance.", '威尼斯之征服（1418—1420年）在阶段末（G4.1）；内战属治理。')},
 'P00691-01': {'tech': T31("Hồ Nguyên Trừng's guns and the Tây Đô citadel are Military (G3.1): the ordinary toolkit.", '胡元澄之火器与西都城属军事（G3.1）：当世通行技术。'),
               'mil': MILC("Took Champa's northern provinces (1402); the Ming conquest of 1406-1407 came at the end (G4.1).", '取占城北部诸州（1402年）；明之征服（1406—1407年）在阶段末（G4.1）。')},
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

# The third session of E06 = phases with their mid-year from 1400 up to, not including, 1450
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 1400 <= (int(p["start"]) + int(p["end"])) / 2 < 1450
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1'))
assert len(SCOPE) == 211, len(SCOPE)
assert len(FIRST) == 85 or PROBE, len(FIRST)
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

