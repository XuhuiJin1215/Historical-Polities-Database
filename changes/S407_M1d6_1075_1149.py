"""S407 — Stage M1d-6: re-grade of the phases with their mid-year from 1075 up to, not including, 1150 (ladder era
E05, second session) under rubric v4.1.

Scope (roadmap Stage M1, M1d; S401 D0-D4 a). 252 phases have their mid-year from 1075 to 1149, none on 4.x and no
anchor among them, so 252 rows are rewritten. First set, all six dimensions read: 70 phases (S401 list), two of them
ladder rungs (the Seljuks under Malik-Shah 1072-1092, Cahokia 1050-1200). The other 182 follow by rule. Every touched
row records rubric 4.1 and a note naming the session, the Governance tests and the G8.3 result, each changed or
re-worded cell with its decision and reason, and the source keys (Xuhui's standing instruction, S379).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S407-M1d6-1075-1149.md):
  D1  Military, the A test: A kept for Byzantium 1081-1185, the Seljuks 1072-1092 (rung) and Jin 1115-1135; A->B for
      first among neighbours (Georgia, the Western Chalukyas, the Eastern Gangas, the Chaulukyas, Aragon, the
      Almoravids 1086-1106, Qara Khitai: Qatwan came at the end).
  D2  Economy: A kept with a named comparison for Byzantium 1081-1185, Northern Song 1100-1127 and the Cholas
      1070-1122; A->B for the Seljuk rung (ladder), Cambodia, the Almoravids (2) and the Hammadid port.
  D3  Culture: A kept for Byzantium, the Seljuks, Northern Song 1100-1127, France 1108-1180 and the Western Chalukyas
      (the Mitakshara); A->B (13) for one court, work or monument group or forms read within their own land.
  D4  Technology: Northern Song 1100-1127 B->A (compass, Yingzao fashi); B->C for buildings, arms and received crafts.
  D5  Governance, first set: every line in the five-test form, grade by G8.3 (Papal States 1059-1122 A->D).
  D6  Social welfare: Northern Song 1100-1127 C->B (Huizong's hospitals and poorhouses); B->C without a livelihood
      fact; D->C for the Latin states (rule over other faiths is not a livelihood fact).
  D7  The rungs: the Seljuks 1072-1092 to the ladder (B A A B A B); Cahokia 1050-1200 to the ladder (C C B C B C).
  D8  Long phases: no split; "Long phase:" notes for Chimor 900-1345 and Haripunjaya 1000-1292.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (182 phases).
  D11 Versions and what waits (documents only).
Run from the repo root:  python changes/S407_M1d6_1075_1149.py   then  python scripts/validate.py
"""

import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S407'
PART = 'M1d-6'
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

# ================================================================ FIRST SET (70 phases)
TEMPLE = ('C', 'Stone temples are counted under Culture (G3.1): the ordinary toolkit of its age.', '石构神庙计入文化（G3.1）：当世通行技术。', 'D4', 'g31')
LATSOC = ('C', 'No famine or death toll of about a tenth recorded; rule over other faiths is not a livelihood fact (G9).', '未见饥荒或约十分之一人口死亡；统治异教人口非生计事实（G9）。', 'D6', 'other')
LATGOV = ('0 0 0 0 0', 'Tests ordinary on balance: a prince ruling through barons with castles of their own and the Italian quarters.',
          '五项大体一般：诸侯经由自有城堡之男爵与意大利商区施治。')
ANDT = ('C', 'Andalusi building, paper and crafts were received forms (G3.1): the ordinary toolkit of its age.', '安达卢斯营建、造纸与工艺皆承自既有（G3.1）：当世通行技术。', 'D4', 'adopt')
SICT = ('C', 'Arab irrigation, citrus and silk were received from earlier Sicily (G3.1): the ordinary toolkit of its age.', '阿拉伯灌溉、柑橘与丝绸承自前代西西里（G3.1）：当世通行技术。', 'D4', 'adopt')
SICS = ('C', 'Toleration of Muslims, Greeks and Jews is not a livelihood fact; none above the ordinary recorded (G9.3).', '宽容穆斯林、希腊人与犹太人非生计事实；未见高于一般者（G9.3）。', 'D6', 'liv')
FEUD = ('Tests ordinary on balance: hereditary kings with feudatory chiefs; no revolt or succession war recorded.', '五项大体一般：世袭君主与封臣共治；未见叛乱或争位之战。')

# ---- Central Asia
P('P00336-04', '0 0 0 0 0', 'Tests ordinary on balance: Hasanid khans shared the realm as appanages; Seljuk overlordship from 1089.',
  '五项大体一般：哈桑系诸汗分封治国；1089年起奉塞尔柱为宗主。', {
  'cult': ('B', "The Kutadgu Bilig (1069) and Kashgari's Turkic dictionary: one court's works, not with Cairo, Baghdad or Song.", '《福乐智慧》（1069年）与喀什噶里之突厥语词典：一廷之作，未及开罗、巴格达或宋。', 'D3', 'one')})
P('P00433-06', '+ 0 0 - 0', "Order: Ibrahim's forty years of peace (1059-1099); Succession weak: four sultans deposed or killed in 1040-1059.",
  '秩序：易卜拉欣四十年之和平（1059—1099年）；更替为弱：1040—1059年四苏丹被废或被杀。', {
  'econ': ('C', 'Tribute from Indian raids is not productivity or trade (§4.1); no fact above the ordinary is recorded.', '印度劫掠之贡赋非生产或贸易（§4.1）；未见高于一般之事实。', 'D2', 'row')})
P('P00515-01', '0 0 0 0 0', 'Tests ordinary on balance: Yelü Dashi ruled through Liao titles and the khans he subdued, who kept their thrones.',
  '五项大体一般：耶律大石以辽之官号与所服诸汗施治，诸汗仍保其位。', {
  'mil': ('B', 'Took Balasagun and the Kara-Khanid lands; Qatwan (1141) came at the very end (G4.1).', '取八剌沙衮与喀喇汗诸地；卡特万之战（1141年）在阶段末（G4.1）。', 'D1', 'most')})
# ---- Central Europe
P('P02038-05', '0 0 0 0 0', 'Tests ordinary on balance: Henry ruled the Wends from Old Lübeck with Saxon allies; murdered heirs ended the line.',
  '五项大体一般：亨利以旧吕贝克为中心、借萨克森之助统治文德人；继嗣遇害而绝。')
# ---- East Asia
P('P00303-08', '0 0 0 0 -', "Integration weak: the Northern Fujiwara held Mutsu as their own; the retired emperors' office and the court ordinary otherwise.",
  '整合为弱：奥州藤原氏据陆奥自治；上皇院厅与朝廷余项一般。', {
  'cult': ('B', "The Genji scrolls and Chūson-ji's Golden Hall (1124), not taken up by other peoples in these years.", '《源氏物语绘卷》与中尊寺金色堂（1124年），此期未为他族所接受。', 'D3', 'local')})
P('P00392-07', '0 + 0 0 0', "Administration: Munjong's salaried offices and the land-grant system of 1076; the revolts of Yi Ja-gyeom (1126) and Myocheong (1135) put down.",
  '行政：文宗之俸禄官制与1076年田柴科；李资谦（1126年）与妙清（1135年）之乱平定。', {
  'tech': ('C', 'Celadon is counted under Culture (G3.1) and Tripitaka printing was received: the ordinary toolkit of its age.', '青瓷计入文化（G3.1），大藏经刊刻承自他处：当世通行技术。', 'D4', 'g31')})
P('P00411-07', '0 0 0 - 0', 'Succession weak: the Gao chancellors set up and controlled the kings; no war inside the kingdom recorded.',
  '更替为弱：高氏相国拥立并挟制国王；国内未见战事。', {
  'cult': ('C', 'Buddhist temples and steles in the common forms of its age; no work of its own of note.', '佛寺与碑刻循当世通行之式；无著名之作。', 'D3', 'adopt')})
P('P00426-04', '0 + 0 0 0', "Administration: state schools, poorhouses and hospitals in every prefecture; Order ordinary: Fang La's rising (1120-1121) put down.",
  '行政：各州皆设官学、居养院与安济坊；秩序一般：方腊起事（1120—1121年）被平。', {
  'econ': ('A', 'Kaifeng above a million people, paper money and nationwide trade: the largest economy of 1100, ahead of Cairo.', '开封逾百万人，纸币与全国贸易：1100年世界最大经济体，胜于开罗。', 'D2', 'cmp'),
  'mil': ('C', 'Gains against Xia (1104-1119) for most of the phase; the Jin invasions of 1125-1127 came at the end (G4.1).', '多数年份对夏有所斩获（1104—1119年）；金之入侵在阶段末（G4.1）。', 'D1', 'most'),
  'cult': ('A', "Huizong's painting academy and Along the River, followed in Goryeo and Jin: with Byzantium and the Seljuks a centre.", '徽宗画院与《清明上河图》，为高丽与金所效法：与拜占庭、塞尔柱并为中心。', 'D3', 'cmp'),
  'tech': ('A', "The mariner's compass recorded (1119), the Yingzao fashi (1103) and printed books: ahead of every other state.", '航海罗盘见载（1119年），《营造法式》（1103年）与刻本书籍：领先于各国。', 'D4', 'raise'),
  'soc': ('B', "Huizong's poorhouses, hospitals (1102) and paupers' cemeteries in every prefecture; Fang La's rising below a tenth.", '徽宗之居养院、安济坊（1102年）与漏泽园遍于诸州；方腊之乱死者不及十分之一。', 'D6', 'livup')},
  srcs=('huizong_welfare',))
P('P00507-04', '0 + 0 0 0', 'Administration: households registered in mengan-mouke units, then Liao and Song offices in the south; one strong test.',
  '行政：户口编入猛安谋克，南面沿用辽宋官制；仅一项为强。', {
  'mil': ('A', 'Destroyed Liao (1125) and took Kaifeng (1127) within twelve years: with the Seljuks the strongest power of its years.', '十二年内灭辽（1125年）并取开封（1127年）：与塞尔柱并为当世最强。', 'D1', 'cmp'),
  'soc': ('C', 'No famine or death toll of about a tenth recorded inside its lands; the deportations of 1127 took the court and captives.', '境内未见饥荒或约十分之一人口死亡；1127年所掳为宋宫室与俘虏。', 'D6', 'livd')},
  srcs=('jingkang_1127',))
P('P01534-01', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): Wuman chiefs known only from Song records of the horse road.',
  '证据有限；五项无从判读（G5）：乌蛮酋长仅见于宋人马道之记载。')
# ---- East Europe
P('P00358-08', '0 0 + 0 0', "Law: Monomakh's statute added to the Russkaya Pravda; Order ordinary: the princes' wars after Liubech (1097-1100).",
  '法令：莫诺马赫法规增入《罗斯法典》；秩序一般：柳别奇会盟后诸王公之战（1097—1100年）。', {
  'cult': ('B', "The Primary Chronicle and Monomakh's Instruction, read within Rus' only (A test, 2).", '《往年纪事》与莫诺马赫《训诫》，仅流传于罗斯境内（A的检验第2项）。', 'D3', 'local')})
# ---- North Africa
P('P00385-08', '+ + 0 0 0', "Order: Badr al-Jamali ended the regiments' war (1074); Administration: provinces re-surveyed and taxed under the viziers.",
  '秩序：巴德尔·贾马利结束诸军之战（1074年）；行政：诸省经维齐尔重新清丈征税。', {
  'tech': ('C', 'Nile irrigation, glass, textiles and paper were inherited crafts of Egypt (G3.1): the ordinary toolkit of its age.', '尼罗河灌溉、玻璃、织物与纸皆埃及承袭之工艺（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P00455-02', '0 0 0 0 0', "Tests ordinary on balance: al-Nasir moved the court to Béjaïa and held the land to the Qal'a; the towns of Ifriqiya only recognised him.",
  '五项大体一般：纳绥尔迁都贝贾亚，据至卡拉之地；伊夫里基亚诸城仅表臣服。', {
  'econ': ('B', "Béjaïa's port and Mediterranean trade: one port, not with Cairo or Song (A test, 3).", '贝贾亚港与地中海贸易：一港而已，未及开罗或宋（A的检验第3项）。', 'D2', 'one')})
P('P00478-02', '+ 0 0 0 +', 'Order: the taifa wars of al-Andalus ended; Integration: Morocco and al-Andalus under governors of one emir.',
  '秩序：安达卢斯诸小王国之战终结；整合：摩洛哥与安达卢斯由一埃米尔之总督治理。', {
  'econ': ('B', 'The Almoravid gold dinar was taken up from Castile to the Mediterranean, but trade and towns below Song and Cairo.', '穆拉比特金第纳尔通行于卡斯蒂利亚至地中海，然贸易与城市逊于宋与开罗。', 'D2', 'ladE5'),
  'mil': ('B', 'Sagrajas (1086) and the annexation of the taifas: first in the far west, not with the leaders (ladder).', '萨格拉哈斯（1086年）并吞并诸小王国：称雄极西，未及领先者（阶梯）。', 'D1', 'ladE5'),
  'cult': ('B', 'Andalusi letters and building carried to Marrakesh and Fez: forms spread within the empire (A test, 2).', '安达卢斯之文学与营建传至马拉喀什与非斯：仅传播于帝国境内（A的检验第2项）。', 'D3', 'local'),
  'tech': ANDT,
  'soc': ('C', 'Order restored is not a livelihood fact; none above the ordinary recorded (G9.3).', '恢复秩序非生计事实；未见高于一般者（G9.3）。', 'D6', 'liv')})
P('P00478-03', '0 0 0 0 -', 'Integration weak: the Almohads held the High Atlas from 1121 and al-Andalus rose in 1144; Order ordinary until the last years.',
  '整合为弱：1121年起穆瓦希德据高阿特拉斯，1144年安达卢斯起事；末年前秩序一般。', {
  'econ': ('B', 'Marrakesh, Fez and the Andalusi towns with the gold dinar, below Song and Cairo (ladder).', '马拉喀什、非斯与安达卢斯诸城，兼行金第纳尔，逊于宋与开罗（阶梯）。', 'D2', 'ladE5'),
  'cult': ('B', 'The Qubba Ba\'adiyyin and the enlarged Qarawiyyin: one monument group (A test, 3).', '巴迪因圆顶亭与扩建之卡拉维因：一组建筑而已（A的检验第3项）。', 'D3', 'one'),
  'tech': ANDT})
# ---- North America (rung)
P('P02462-01', '+ + 0 0 0', 'Order: no palisade or sign of war before the late 12th century; Administration: labour for Monks Mound and the Grand Plaza organised by plan.',
  '秩序：十二世纪末前无木栅与战事迹象；行政：按规划组织劳力营建僧侣丘与大广场。', {
  'econ': ('C', 'Maize farming of 10,000-20,000 people and exchange without metal, draught animals or wheels: C in the world frame.', '一至二万人之玉米农耕与交换，无金属、役畜与车轮：于世界参照为C。', 'D2', 'rung'),
  'cult': ('B', 'Monks Mound, woodhenges and the Mississippian symbols spread across eastern North America: the region\'s leader.', '僧侣丘、木阵与密西西比符号传遍北美东部：该区域之首。', 'D3', 'rung'),
  'tech': ('C', 'Hand-carried earthworks without metal tools, wheels or script: the whole toolkit weighed in one world frame.', '无金属工具、车轮与文字，全凭人力运土筑丘：于同一世界参照通盘衡量。', 'D4', 'world')},
  srcs=('cahokia_scale',))
# ---- North Europe
P('P00432-09', '- 0 0 - 0', 'Order and Succession weak: rival kings and the pagan reaction (Blot-Sweyn) contested the kingdom.',
  '秩序与更替为弱：诸王相争，异教复辟（布洛特-斯韦恩）争夺王国。', {
  'mil': ('C', 'The wars were among its own claimants; no foreign overrunning recorded (§4.2 D).', '战事出于本国争位者之间；未见外敌侵夺（§4.2 D）。', 'D1', 'def')})
# ---- South Asia
P('P00312-08', '0 0 0 0 -', 'Limited evidence; Integration weak: Rāmapāla regained Varendra only with the armies of his samantas.',
  '证据有限；整合为弱：罗摩波罗仅凭诸萨曼塔之军收复瓦伦德拉。', {
  'econ': ('C', 'Tax remission and new cultivation (Rāmacarita) are one ruler\'s measures; no fact above the ordinary.', '减税与垦殖（《罗摩传》）为一君之举；未见高于一般之事实。', 'D2', 'row')})
P('P00312-09', '0 0 0 0 -', 'Limited evidence; Integration weak: provinces lost to feudatories and to the Senas and Gangas.',
  '证据有限；整合为弱：诸省落入封臣及犀那、恒伽之手。', {
  'cult': ('C', 'Monasteries endowed by earlier kings; no work of the phase is named (G4.2).', '佛寺多为前王所施；未见本期之作（G4.2）。', 'D3', 'g42')})
P('P00334-05', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): hereditary kings with feudatory chiefs.',
  '证据有限；五项无从判读（G5）：世袭君主与封臣共治。', {'tech': TEMPLE})
P('P00342-09', '+ + 0 0 0', 'Order: no revolt in fifty years; Administration: the land resurvey of 1086 and village assemblies; Lanka and Vengi lost at the edges.',
  '秩序：五十年无叛；行政：1086年土地重测与村议会；边地失兰卡与文吉。', {
  'econ': ('A', 'Tolls abolished, guild trade from Kerala to Song and an embassy (1077): with Song and Cairo a hub of Indian Ocean trade.', '废关税，行会贸易西至喀拉拉东达宋，遣使（1077年）：与宋、开罗并为印度洋贸易枢纽。', 'D2', 'cmp'),
  'tech': ('C', 'Temples are counted under Culture and the tanks were inherited (G3.1): the ordinary toolkit of its age.', '神庙计入文化，蓄水池承自前代（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('C', 'Temple and guild life is not a livelihood fact; the hospital of 1069 fell in the phase before (G9.3).', '神庙与行会生活非生计事实；1069年之医院属前一阶段（G9.3）。', 'D6', 'liv')})
P('P00415-02', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): hereditary kings with feudatory chiefs; Dhara lost only at the end (1135-1136).',
  '证据有限；五项无从判读（G5）：世袭君主与封臣共治；陀罗城至末年方失（1135—1136年）。', {'tech': TEMPLE})
P('P00424-06', '0 0 0 0 0', 'Tests ordinary on balance: Vikramāditya took the throne from his brother (1076) and held his feudatories; the Hoysalas rose late.',
  '五项大体一般：超日王六世夺兄位（1076年）并制驭封臣；曷萨拉后期方起。', {
  'mil': ('B', 'Held the plateau from the Kaveri to the Narmada against the Cholas and Paramaras: first among its neighbours.', '自高韦里河至纳尔默达河据守高原，抗朱罗与帕拉马拉：称雄邻近。', 'D1', 'peer'),
  'cult': ('A', "Vijñāneśvara's Mitākṣarā, later the inheritance law of most of India, and Bilhaṇa: with Paris and Cairo a centre.", '毗若那湿伐罗之《密塔娑罗》，后为印度大部继承法之准，兼毗尔诃那：与巴黎、开罗并为中心。', 'D3', 'cmp'),
  'tech': ('C', 'Temples in the Karnataka Dravida manner are counted under Culture (G3.1): the ordinary toolkit of its age.', '卡纳塔克达罗毗荼式神庙计入文化（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('B', 'Endowed agrahara colleges with free board for students at Balligavi and elsewhere, through most of the reign.', '巴利加维等地之婆罗门村学院供给学生食宿，贯穿多数年份。', 'D6', 'lab')},
  srcs=('mitakshara_kalyani',))
P('P00494-10', '0 0 0 0 0', 'Tests ordinary on balance: a reign of seventy years through feudatories and grants; Utkala conquered and held.',
  '五项大体一般：在位七十年，经封臣与赐地施治；征服并据有乌特卡拉。', {
  'econ': ('C', 'Agrarian Odisha with the ports of the Kalinga coast; no fact above the ordinary recorded.', '奥里萨农耕与羯陵伽沿海诸港；未见高于一般之事实。', 'D2', 'row'),
  'mil': ('B', 'Conquered Utkala and fought the Palas, Cholas and Kalachuris: first among its neighbours.', '征服乌特卡拉，与波罗、朱罗及迦拉丘里交战：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', 'The Jagannātha temple at Puri: one monument (A test, 3).', '布里之贾格纳特神庙：一座建筑而已（A的检验第3项）。', 'D3', 'one'),
  'tech': ('C', 'The rekha deul towers are counted under Culture (G3.1): the ordinary toolkit of its age.', '曲线塔式神殿计入文化（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P01374-05', '0 0 0 0 0', "Tests ordinary on balance: feudatories from Nadol to Abu held; Kumarapala's contested accession (1143) settled.",
  '五项大体一般：自纳多尔至阿布之封臣皆服；鸠摩罗波罗即位之争（1143年）平定。', {
  'mil': ('B', 'Annexed Malwa and Saurashtra and pressed the Chahamanas: first among its neighbours.', '吞并摩腊婆与索拉什特拉，压制查哈马纳：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', "Hemachandra's grammar, lexicons and histories: one scholar's work at one court (A test, 3).", '金月之语法、辞书与史著：一廷一学者之作（A的检验第3项）。', 'D3', 'one'),
  'tech': TEMPLE})
P('P01375-02', '0 0 0 0 0', 'Tests ordinary on balance: kings ruling through feudatories and land grants; the Ghaznavids held off at the edge.',
  '五项大体一般：君主经封臣与赐地施治；于边境抵御伽色尼。')
P('P01376-04', '- 0 0 - -', 'Order, Succession and Integration weak: damara lords in revolt, kings murdered or deposed (Kalhaṇa).',
  '秩序、更替与整合皆弱：达马拉领主叛乱，诸王被弑或被废（迦尔诃那所记）。', {
  'cult': ('B', "Kalhaṇa's Rājataraṅgiṇī (1148-1149): one work, the model of Kashmiri history (A test, 3).", '迦尔诃那《王河》（1148—1149年）：一部著作，克什米尔史学之范（A的检验第3项）。', 'D3', 'one')})
P('P01703-01', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): hereditary kings issuing land grants from Vikramapura.',
  '证据有限；五项无从判读（G5）：世袭君主自毗讫罗摩补罗颁赐土地。')
# ---- South Europe
P('P00176-20', '+ + 0 0 0', "Order: no civil war from 1081 to 1180; Administration: Alexios' coinage and tax reform (1092-1109); Andronikos' coup (1182) at the end.",
  '秩序：1081至1180年无内战；行政：阿莱克修斯改革币制与税制；安德罗尼卡政变在末年。', {
  'econ': ('A', "The hyperpyron (1092) and Constantinople's markets: with Song and Cairo among the richest economies of 1100.", '海佩伦金币（1092年）与君士坦丁堡市场：与宋、开罗并为1100年最富经济体。', 'D2', 'cmp'),
  'mil': ('A', 'Pechenegs destroyed (1091), Normans and Hungarians beaten, Antioch made vassal: with the Seljuks and Jin a first power.', '歼佩切涅格（1091年），败诺曼与匈牙利，使安条克称臣：与塞尔柱、金并为一流。', 'D1', 'cmp'),
  'cult': ('A', 'The Alexiad and Komnenian painting, followed in Rus\', Serbia and Norman Sicily: with Song and the Seljuks a centre.', '《阿莱克修斯传》与科穆宁绘画，为罗斯、塞尔维亚与诺曼西西里所效法：与宋、塞尔柱并为中心。', 'D3', 'cmp'),
  'tech': ('C', 'Greek fire was inherited and the hospital is counted under Social welfare (G3.1): the ordinary toolkit of its age.', '希腊火承自前代，医院计入民生（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('B', "The Pantokrator hospital (1136), fifty beds in five wards with physicians, and Alexios' orphanage at Constantinople.", '潘托克拉托医院（1136年）五病区五十床配医师，兼阿莱克修斯于君士坦丁堡之孤儿院。', 'D6', 'lab')},
  srcs=('pantokrator_typikon',))
P('P00297-09', '+ 0 0 + 0', 'Order: no revolt in the city until 1172; Succession: every doge elected by the known rule; the councils took shape.',
  '秩序：1172年前城中无乱；更替：历任总督皆依成规选出；诸议会渐成。', {
  'tech': ('C', 'Galley fleets and the Arsenal (1104) are counted under Military (G3.1): the ordinary toolkit of its age.', '桨帆船队与兵工厂（1104年）计入军事（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00304-11', '0 0 0 - 0', "Succession weak: Urraca's war with her husband Alfonso the Battler and her son's party (1110-1126); Order ordinary before it.",
  '更替为弱：乌拉卡与其夫阿方索一世及其子之党相争（1110—1126年）；此前秩序一般。')
P('P00304-12', '0 0 0 0 0', "Tests ordinary on balance: Alfonso VII's overlordship of the other Christian kings counts as vassalage, not in the tests (G8.1).",
  '五项大体一般：阿方索七世对其他基督教诸王之宗主地位属附庸，不计入各项检验（G8.1）。')
P('P00317-11', '- 0 0 - -', 'Order, Succession and Integration weak: the antipope Clement III held Rome against the popes (1084-1098); Rome sacked (1084).',
  '秩序、更替与整合皆弱：对立教宗克雷芒三世据罗马（1084—1098年）；罗马遭劫（1084年）。', {},
  srcs=('clement_iii_rome',))
P('P00461-05', '0 0 0 0 0', 'Tests ordinary on balance: the largest taifa, paying parias to Castile from 1076 until the Almoravids deposed al-Mu\'tamid (1091).',
  '五项大体一般：最大之泰法，1076年起向卡斯蒂利亚纳贡，至穆拉比特废穆阿台米德（1091年）。')
P('P00470-03', '0 0 0 0 0', 'Tests ordinary on balance: three kings in turn without a succession dispute; Alfonso I\'s will of 1131 at the end.',
  '五项大体一般：三王相继而无争位；阿方索一世1131年之遗嘱在末年。', {
  'mil': ('B', 'Took Huesca (1096) and Zaragoza (1118) and won at Cutanda: first among its neighbours, defeated at Fraga (1134).', '取韦斯卡（1096年）与萨拉戈萨（1118年），胜于库坦达：称雄邻近，败于弗拉加（1134年）。', 'D1', 'peer')})
P('P00489-02', '+ + 0 0 +', 'Order: peace in Sicily; Administration: the diwan with Greek and Arab officials (Christodoulos, George of Antioch); Integration: three faiths under one count.',
  '秩序：西西里安定；行政：希腊与阿拉伯官员主持之迪万；整合：三教之民统于一伯爵。', {'tech': SICT, 'soc': SICS})
P('P00489-03', '+ + 0 0 +', 'Order: the conquest completed and no revolt; Administration: the Arab diwan kept with Greek officials; Integration: Muslims, Greeks and Latins held.',
  '秩序：征服完成而无叛；行政：沿用阿拉伯迪万并任希腊官员；整合：穆斯林、希腊人与拉丁人皆服。', {'tech': SICT, 'soc': SICS})
P('P00489-04', '0 + 0 0 0', 'Administration: the Sicilian diwan extended to Apulia; Order ordinary: the Apulian barons and the papal league in arms (1127-1128).',
  '行政：西西里迪万推及阿普利亚；秩序一般：阿普利亚诸男爵与教宗联盟起兵（1127—1128年）。', {'tech': SICT, 'soc': SICS})
P('P00502-14', '0 0 0 0 0', 'Tests ordinary on balance: consuls elected yearly by the Compagna; noble factions fought in the city in the 1160s.',
  '五项大体一般：公社每年选举执政官；1160年代贵族派系于城中相斗。', {
  'tech': ('C', 'Galley fleets are counted under Military and portolan charts came later (G3.1, G4.2): the ordinary toolkit.', '桨帆船队计入军事，波特兰海图出于后世（G3.1、G4.2）：当世通行技术。', 'D4', 'g31')})
P('P02130-02', '0 0 0 0 0', 'Tests ordinary on balance: vassal princes in Raška and Bosnia lie outside its own territory (G8.1).',
  '五项大体一般：拉什卡与波斯尼亚之属王在其自有领土之外（G8.1）。')
# ---- Southeast Asia
P('P00327-11', '0 + 0 - +', 'Administration: officials and temple estates under the king; Integration: Lopburi and the Khorat plateau held; Succession weak: usurpations of 1080 and 1113.',
  '行政：官员与神庙产业统于王；整合：据华富里与呵叻高原；更替为弱：1080与1113年篡位。', {
  'econ': ('B', 'A dense rice economy that paid for Angkor Wat, below Song and Cairo in trade and towns (ladder).', '稠密稻作经济供建吴哥窟，贸易与城市逊于宋与开罗（阶梯）。', 'D2', 'ladE5'),
  'cult': ('B', 'Angkor Wat and Phimai: monuments within its own lands, little taken up abroad (ladder).', '吴哥窟与披迈：建于本国境内，少为他国所效法（阶梯）。', 'D3', 'ladE5')})
P('P00344-05', '0 0 0 - +', "Integration: the Mon country of Lower Burma held; Succession weak: Narathu killed his father and brother (1167).",
  '整合：据下缅甸孟人之地；更替为弱：那罗都弑父及兄（1167年）。', {
  'cult': ('B', 'The Ananda temple and the Myazedi inscription in four languages: forms read within its own land.', '阿难陀寺与四语妙齐提碑：影响限于本土。', 'D3', 'local'),
  'tech': ('C', 'Vaulted brick temples are counted under Culture (G3.1): the ordinary toolkit of its age.', '砖拱神庙计入文化（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00447-04', '+ + 0 0 0', 'Order: internal peace; Administration: the first civil examinations (1075) and the national academy (1076).',
  '秩序：国内安定；行政：首开科举（1075年）并设国子监（1076年）。', {
  'tech': ('C', 'River dikes on the Red River were the ordinary flood works of rice deltas: the ordinary toolkit of its age.', '红河堤防为稻作三角洲通行之防洪工程：当世通行技术。', 'D4', 'adopt')})
# ---- West Asia
P('P00434-02', '0 0 0 0 0', 'Tests ordinary on balance: hereditary kings with princes holding their own lands under Seljuk overlordship.',
  '五项大体一般：世袭国王与自有领地之诸侯，奉塞尔柱为宗主。', {
  'mil': ('D', 'Paid tribute to the Seljuks and lost Lori: survives by tribute (§4.2 D).', '向塞尔柱纳贡并失洛里：依纳贡存续（§4.2 D）。', 'D1', 'patron')})
P('P00445-08', '+ + 0 0 +', "Order: David IV broke the great nobles (1103); Administration: the chancellor-archbishop's court; Integration: Kakheti, Tbilisi and Ani held.",
  '秩序：大卫四世压服大贵族（1103年）；行政：宰相大主教之朝廷；整合：据卡赫季、第比利斯与阿尼。', {
  'mil': ('B', 'Didgori (1121) and the Seljuk amirs driven out: first among its neighbours, not with the leaders.', '迪德戈里之战（1121年）逐塞尔柱诸埃米尔：称雄邻近，未及领先者。', 'D1', 'peer')})
P('P00460-02', '- 0 0 - 0', "Order and Succession weak: Sa'id al-Ahwal fought his way back to Zabid against the Sulayhids and rival claimants.",
  '秩序与更替为弱：赛义德·艾赫瓦勒与苏莱希德及其他争位者交战而返扎比德。')
P('P00468-05', '0 0 0 0 0', "Tests ordinary on balance: Nasr II ruled Sistan for six decades under Seljuk overlordship.",
  '五项大体一般：纳斯尔二世在塞尔柱宗主下治锡斯坦六十年。', {
  'mil': ('D', "Held Sistan as Sanjar's vassal and was captured fighting for him at Qatwan (1141).", '以桑贾尔之藩属据锡斯坦，为其战于卡特万而被俘（1141年）。', 'D1', 'patron')})
P('P00471-02', '+ + + 0 +', "Order: Qavurt beaten (1074), then internal peace; Administration: Nizam al-Mulk's diwans and iqta; Law: qadis and the sultan's grievance court; Integration: Transoxiana to Syria.",
  '秩序：1074年后国内安定；行政：尼扎姆之迪万与伊克塔；法令：法官与申诉庭；整合：河中至叙利亚。', {
  'econ': ('B', 'Caravanserais and trade from Transoxiana to Syria, below Song and Cairo in wealth (ladder).', '自河中至叙利亚之商队客栈与贸易，财富逊于宋与开罗（阶梯）。', 'D2', 'rung'),
  'mil': ('A', 'Supreme from Kashgar\'s borders to Syria, Antioch taken (1084), Transoxiana subdued (1089): with Song\'s rivals the first power.', '自喀什噶尔边界至叙利亚称雄，取安条克（1084年），服河中（1089年）：当世一流。', 'D1', 'cmp'),
  'cult': ('A', 'Omar Khayyam, al-Ghazali and the Nizamiyya madrasas copied across Islam: with Song and Constantinople a centre.', '海亚姆、安萨里与尼扎米亚学院为伊斯兰各地所仿：与宋、君士坦丁堡并为中心。', 'D3', 'cmp'),
  'soc': ('B', 'The Nizamiyya madrasas kept students and teachers on endowed stipends at Baghdad, Nishapur and other cities.', '尼扎米亚学院以捐产供养巴格达、内沙布尔等城之师生。', 'D6', 'lab')},
  srcs=('nizam_mulk_seljuk',))
P('P00471-06', '- 0 0 - -', 'Order, Succession and Integration weak: Berkyaruq and Muhammad Tapar at war; Syria and Anatolia lost to princes and Crusaders.',
  '秩序、更替与整合皆弱：巴尔基雅鲁克与穆罕默德·塔帕尔交战；叙利亚与安纳托利亚落入诸侯与十字军之手。', {
  'econ': ('C', 'Trade going on through the wars is not a fact above the ordinary (§4.1).', '战乱中贸易照常，非高于一般之事实（§4.1）。', 'D2', 'row')})
P('P00495-04', '0 0 0 0 0', 'Tests ordinary on balance: two brothers shared Aden, the port and the town, under the Sulayhid queen.',
  '五项大体一般：兄弟二人分治亚丁之港与城，奉苏莱希德女王。', {
  'mil': ('D', 'Paid part of Aden\'s revenue to the Sulayhid queen Arwa as her vassals.', '以藩属之身向苏莱希德女王阿尔瓦缴纳亚丁部分岁入。', 'D1', 'patron')})
P('P00495-05', '- 0 0 - 0', 'Order and Succession weak: the two branches of the house fought over Aden until Saba\' united it.',
  '秩序与更替为弱：家族两支争夺亚丁，至萨巴始统一。')
P('P00500-01', *LATGOV, {'soc': LATSOC})
P('P00500-04', '0 0 0 - 0', "Succession weak: Alice's bids for power (1130, 1132, 1135) against the regents; order held in the principality.",
  '更替为弱：艾丽斯三度争权（1130、1132、1135年）；公国秩序维持。', {
  'mil': ('D', 'Lost its army at Ager Sanguinis (1119) and survived under the kings of Jerusalem as regents.', '于血地之战丧师（1119年），赖耶路撒冷国王摄政而存。', 'D1', 'patron'),
  'soc': LATSOC})
P('P00500-05', *LATGOV, {'soc': LATSOC})
P('P00501-01', '0 0 0 + 0', 'Succession: Baldwin I (1100) and Baldwin II (1118) chosen by the known rule without a break; the other tests ordinary.',
  '更替：鲍德温一世（1100年）与二世（1118年）依成规继立而无断裂；余项一般。', {
  'cult': ('C', 'The Holy Sepulchre was older and its pilgrims the Church\'s (G3); no work of its own of note in these years.', '圣墓教堂早已有之，朝圣属教会（G3）；此期无著名之作。', 'D3', 'g3'),
  'soc': LATSOC})
P('P00506-04', *LATGOV, {'soc': LATSOC})
P('P00506-05', *LATGOV, {'soc': LATSOC})
P('P00518-01', '0 0 0 0 0', 'Tests ordinary on balance: a military household and governors in Mosul and Aleppo; Zangi murdered (1146) at the end.',
  '五项大体一般：摩苏尔与阿勒颇由军事家臣与总督治理；赞吉遇刺（1146年）在末年。', {
  'mil': ('B', 'Took Aleppo (1128), Hama and Edessa (1144): hegemony among its neighbours.', '取阿勒颇（1128年）、哈马与埃德萨（1144年）：称雄邻近。', 'D1', 'reg')})
P('P01408-02', '0 0 0 0 0', 'Tests ordinary on balance: Toghtekin governed Damascus as atabeg for twenty-four years between the Crusaders and the Seljuks.',
  '五项大体一般：图格特金以阿塔伯克治大马士革二十四年，周旋于十字军与塞尔柱之间。')
P('P01408-03', '0 0 0 - 0', 'Succession weak: rulers murdered (1135, 1139) and a regent governed; Unur held Damascus: Order ordinary.',
  '更替为弱：诸主被弑（1135、1139年），由摄政主政；乌努尔保大马士革：秩序一般。')
P('P01943-02', '0 0 0 0 0', 'Tests ordinary on balance: Kurdish chiefs held their highlands under Seljuk governors.',
  '五项大体一般：库尔德诸首领在塞尔柱总督下据其高地。', {
  'econ': ('C', 'Highland herding and farming with no breakdown recorded: an ordinary pastoral economy.', '高地畜牧与农耕，未见崩坏记载：一般游牧经济。', 'D2', 'def')})
P('P01945-03', '- - 0 - -', 'Institutions in name only: no imam for seventy years; sharifian lords held their fortresses under Sulayhid sway.',
  '机构名存实亡：七十年无伊玛目；诸谢里夫在苏莱希德势力下各据堡垒。', {
  'econ': ('C', 'Herding and small oases with no breakdown recorded: an ordinary pastoral economy.', '畜牧与小绿洲，未见崩坏记载：一般游牧经济。', 'D2', 'def'),
  'mil': ('D', 'The sharifs held their fortresses under the Sulayhids\' sway.', '诸谢里夫在苏莱希德势力下据守堡垒。', 'D1', 'patron')})
P('P01946-01', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): sharifs of the house ruling the northern Tihama from Harad.',
  '证据有限；五项无从判读（G5）：家族诸谢里夫自哈拉德治北帖哈麦。', {
  'mil': ('C', 'Limited evidence; the sharifs held the northern Tihama, with no conquest of it recorded.', '证据有限；诸谢里夫据北帖哈麦，未见被征服之记载。', 'D1', 'def')})
P('P01947-01', '- 0 0 - 0', 'Order and Succession weak: two lines of the house in turn, with rival claimants contesting Sana\'a.',
  '秩序与更替为弱：家族两支相继，争位者争夺萨那。')
P('P01958-01', '0 0 0 0 0', 'Tests ordinary on balance: ustandars ruling their district and castles under the Seljuks and Bavandids.',
  '五项大体一般：乌斯坦达尔在塞尔柱与巴万德治下统其辖区与城堡。', {
  'econ': ('C', 'A mountain district of farming and herding with no breakdown recorded: an ordinary economy.', '山区农牧，未见崩坏记载：一般经济。', 'D2', 'def')})
# ---- Western Europe
P('P00339-11', '0 0 0 0 -', 'Integration weak: Aquitaine passed to Henry II (1152) and the great vassals ruled their own lands; Order ordinary in the demesne.',
  '整合为弱：阿基坦归亨利二世（1152年），诸大封臣自治其地；王领秩序一般。', {
  'cult': ('A', 'Gothic begun at Saint-Denis and the Paris schools (Abelard, Peter Lombard) drawing students from England to Italy: with Cairo a centre.', '圣但尼首创哥特式，巴黎学校（阿伯拉尔、彼得·伦巴第）吸引自英格兰至意大利之学子：与开罗并为中心。', 'D3', 'cmp'),
  'tech': ('C', 'The rib vaults of Saint-Denis are counted under Culture with Gothic (G3.1): the ordinary toolkit of its age.', '圣但尼之肋拱随哥特式计入文化（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00487-06', '0 + + - +', 'Administration: Domesday (1086) and the Exchequer; Law: royal justices in eyre; Integration: England and Normandy held; Succession weak: the Anarchy.',
  '行政：末日审判书与财政署；法令：巡回法官；整合：兼领英格兰与诺曼底；更替为弱：无政府时期。')
P('P02084-02', '0 0 0 0 0', 'Tests ordinary on balance: dukes ruling through counts and castellans with their own courts.',
  '五项大体一般：公爵经由自有法庭之伯爵与城堡主施治。', {
  'cult': ('B', 'William IX, the first troubadour, wrote in the last third of the phase; Poitevin Romanesque (G4.1).', '首位游吟诗人威廉九世之作在阶段最后三分之一；普瓦图罗马式（G4.1）。', 'D3', 'most')})
P('P02087-04', '0 0 0 0 0', 'Tests ordinary on balance: counts over powerful viscounts (Trencavel) and towns with consuls (1152).',
  '五项大体一般：伯爵统辖强大之子爵（特朗卡维尔）与设执政官之城镇（1152年）。', {
  'cult': ('B', "The courts of Raymond V, a centre of troubadour poetry: one court (A test, 3).", '雷蒙五世之廷为游吟诗歌中心：一廷而已（A的检验第3项）。', 'D3', 'one')})
P('P02090-02', '0 0 0 0 0', 'Tests ordinary on balance: counts ruling through castellans with their own courts; wars with Louis VI and Louis VII.',
  '五项大体一般：伯爵经由自有法庭之城堡主施治；与路易六世、七世交战。', {
  'cult': ('B', 'Clairvaux and the Templars were the Church\'s orders, not the count\'s (G3); Troyes\'s schools beside them.', '明谷与圣殿骑士团属教会之修会，非伯爵所有（G3）；另有特鲁瓦之学校。', 'D3', 'g3')})

SOURCES.append(('jingkang_1127', 'enwiki "Jingkang incident" and "Jin-Song wars"; Encyclopaedia Britannica, "Jingkang Incident" (read through search extracts, S407)',
  'https://en.wikipedia.org/wiki/Jingkang_incident',
  'The Jin besieged Kaifeng in 1126 and again in 1126-1127, took Huizong, Qinzong, the imperial family and court officials north to the Jin capital, and forced ransoms on the city; the civilians outside the imperial quarter were left after paying. No death toll of the conquest as a share of the people is given. Source for S407 D6 (Jin 1115-1135 Social welfare C).'))

# ================================================================ THE REST, BY RULE (Governance cells other than C, and a few lines)
Q('P00247-03', '- 0 0 - -', 'Order, Succession and Integration weak: kings deposed and set up by outside kings, the kingdom partitioned.',
  '秩序、更替与整合皆弱：诸王为外来君主所废立，王国遭瓜分。')
Q('P00303-07', '0 + 0 0 0', "Administration: Go-Sanjō's records office (1069) audited estate titles; the other tests ordinary: one strong test.",
  '行政：后三条天皇设记录所（1069年）清查庄园文书；余项一般：仅一项为强。')
Q('P00326-03', '0 0 + 0 +', 'Law: the Usatges of Barcelona compiled; Integration: Aragon, Tortosa and Lleida held with each realm\'s institutions.',
  '法令：编成《巴塞罗那惯例法》；整合：兼领阿拉贡、托尔托萨与莱里达，各存其制。')
Q('P00326-07', '0 0 0 - 0', 'Succession weak: Berenguer Ramon II killed his twin (1082) and a guardianship was contested; no war over the county recorded.',
  '更替为弱：贝伦格尔·拉蒙二世杀其孪生兄（1082年），监护权相争；未见伯国内战。')
Q('P00326-08', '0 0 0 0 +', 'Integration: Besalú and Cerdanya joined and Provence held; the other tests ordinary: one strong test.',
  '整合：并入贝萨卢与塞尔达尼亚，兼领普罗旺斯；余项一般：仅一项为强。')
Q('P00328-07', '- 0 0 - 0', 'Order and Succession weak: rival kings fought until Coloman of Hungary conquered the kingdom.',
  '秩序与更替为弱：诸王相争，至匈牙利科洛曼征服王国。')
Q('P00411-06', '0 0 0 0 0', "Tests ordinary on balance: the king's murder (1080) opened the phase; the Gao chancellors governed without war.",
  '五项大体一般：国王遇弑（1080年）开启本阶段；高氏相国主政而无战事。')
Q('P00413-02', '0 0 0 - -', 'Succession and Integration weak: six branches held the appanages and disputed the senior seat; Order ordinary.',
  '更替与整合为弱：六支分据封地，争夺长位；秩序一般。')
Q('P00439-04', '- 0 0 - 0', 'Order and Succession weak: rival princes under rival Seljuk patrons, Mosul lost to Kerbogha.',
  '秩序与更替为弱：诸王公各依塞尔柱庇护者相争，摩苏尔失于凯尔博加。')
Q('P00446-05', '0 0 0 - 0', "Succession weak: the brothers' war of 1068; heavy exactions are not a test; no later civil war recorded.",
  '更替为弱：1068年兄弟之争；苛敛不属检验；此后未见内战。')
Q('P00470-05', '0 0 0 0 +', 'Integration: Zaragoza, Tortosa and Lleida held under each realm\'s institutions; the other tests ordinary: one strong test.',
  '整合：据萨拉戈萨、托尔托萨与莱里达，各存其制；余项一般：仅一项为强。')
Q('P00483-04', '- 0 0 - -', 'Order, Succession and Integration weak: Rajarata, Ruhuna and Dakkhinadesa under rival kings of one house.',
  '秩序、更替与整合皆弱：拉惹罗陀、卢呼纳与达基纳德沙分属同宗之对立诸王。')
Q('P00486-08', '0 0 0 0 0', "Tests ordinary on balance: Alfonso VII's imperial overlordship rested on vassal kings, who do not count (G8.1).",
  '五项大体一般：阿方索七世之帝号宗主依附属诸王，属王不计入检验（G8.1）。')
Q('P00488-01', '0 0 0 0 0', 'Tests ordinary on balance: imperial titles and two capitals are labels; conquests by war, no administration recorded.',
  '五项大体一般：帝号与两都属标签；以战征服，未见行政记载。')
Q('P00493-04', '- - 0 - 0', 'Order, Administration and Succession weak: Suleiman killed (1086) and his son a captive until 1092; revenue by raids.',
  '秩序、行政与更替为弱：苏莱曼战死（1086年），其子被拘至1092年；以劫掠取财。')
Q('P00496-04', '+ 0 + 0 +', "Order: discipline in the castles; Law: Hasan's strict law, enforced even on his sons; Integration: castles in Iran and Syria under one command.",
  '秩序：诸堡纪律严明；法令：哈桑执法严峻，及于其子；整合：伊朗与叙利亚诸堡统于一令。')
Q('P00513-04', '0 + - 0 0', "Administration: the councils of Ten and Fifty; Law weak: the purge (tamyiz) of 1128 killed many followers.",
  '行政：十人与五十人议会；法令为弱：1128年之清洗杀戮众多追随者。')
Q('P01519-01', '- - 0 0 -', 'Order, Administration and Integration weak: rival water-fort leaders with no fiscal system, who defected in 1135.',
  '秩序、行政与整合皆弱：诸水寨首领各自为政，无财政之制，1135年相继降宋。')
Q('P01522-01', '- - 0 - 0', 'Order, Administration and Succession weak: its leaders killed one another; no king or settled government.',
  '秩序、行政与更替皆弱：首领自相残杀；无君主亦无定制。')
Q('P01531-03', '0 0 0 - -', 'Succession and Integration weak: strife among the chiefs and secession; harsh rule is not a test. Order ordinary.',
  '更替与整合为弱：诸酋相争，部众离散；暴政不属检验。秩序一般。')
Q('P02073-04', '- 0 0 - 0', 'Order and Succession weak: four rulers in 28 years, Caradog killed at Mynydd Carn (1081).',
  '秩序与更替为弱：二十八年间四主，卡拉多格战死于米尼兹卡恩（1081年）。')
Q('P02082-07', '0 0 0 0 0', 'Tests ordinary on balance: the high kings partitioned Munster and Mide as overkings; vassal kings do not count (G8.1).',
  '五项大体一般：至高王瓜分芒斯特与米斯，属王不计入检验（G8.1）。')
Q('P02130-03', '- 0 0 - 0', 'Order and Succession weak: chronic succession wars within the house.',
  '秩序与更替为弱：家族内争位之战不绝。')
Q('P02136-04', '- 0 0 0 -', 'Order and Integration weak: the barons rose and ducal authority fell apart (Britannica).',
  '秩序与整合为弱：诸男爵起兵，公爵权威瓦解（据《大英百科》）。')
Q('P02240-01', '0 0 0 0 0', 'Tests ordinary on balance: a shaykh with a council of notables ruling one city.',
  '五项大体一般：一谢赫与名流议会治一城。')

SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z: ('C', e, z, 'D10', 'def')
T31 = lambda e, z, k='g31': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='def': ('C', e, z, 'D10', k)
REST_CELLS = {
 'P01531-03': {'soc': SOCC('Feuds among the chiefs and the loss to Song (1099-1104), with no famine or death toll of about a tenth.', '诸酋相争，1099—1104年失于宋，未见饥荒或约十分之一人口死亡。')},
 'P00470-04': {'mil': MILC('Zaragoza was held by Alfonso VII for two years and returned: one loss, recovered (§4.2 D).', '萨拉戈萨为阿方索七世据二年后归还：一失而复得（§4.2 D）。')},
 'P01532-04': {'mil': MILC('One king killed in a Karakhanid invasion, not repeated overrunning (§4.2 D).', '一王死于喀喇汗之入侵，非屡遭侵夺（§4.2 D）。')},
 'P01909-03': {'econ': ECC('Kapan and the fortresses were lost to conquest, which is Military; no breakdown of the economy recorded.', '卡潘与诸堡失于征服，属军事；未见经济崩坏之记载。')},
 'P00496-04': {'econ': ECC('Irrigated castle valleys with levies; no breakdown recorded: an ordinary agrarian economy.', '诸堡山谷灌溉农耕并征赋，未见崩坏：一般农业经济。'),
               'tech': T31('Fortresses and their cisterns are counted under Military (G3.1): the ordinary toolkit of its age.', '堡垒及其蓄水池计入军事（G3.1）：当世通行技术。')},
 'P00496-05': {'econ': ECC('Irrigated castle valleys with levies; no breakdown recorded: an ordinary agrarian economy.', '诸堡山谷灌溉农耕并征赋，未见崩坏：一般农业经济。')},
 'P00499-04': {'econ': ECC('A remnant west of the Euphrates; its losses were Military, with no breakdown of farming recorded.', '幼发拉底河以西之残余；所失属军事，未见农业崩坏记载。')},
 'P01519-01': {'econ': ECC('Farming in high water and fighting in low; no breakdown or famine recorded.', '水涨则耕、水落则战；未见崩坏或饥荒记载。')},
 'P00373-01': {'tech': T31("Canals and metalwork without iron, wheels or script; Sicán led the region's metalwork (G1, regions out of contact).", '运河与金属工艺而无铁、车轮与文字；该区域金工以西坎为首（G1，互不相通区域）。', 'lead')},
 'P02082-07': {'tech': T31('Stone castles and Shannon bridges serve war and are counted under Military (G3.1).', '石堡与香农河桥梁用于战事，计入军事（G3.1）。')},
 'P00409-16': {'cult': ('C', "Lund's archbishopric is a Church institution (G3); no work of its own of note in these years.", '隆德大主教区属教会制度（G3）；此期无著名之作。', 'D10', 'g3')},
 'P02070-01': {'cult': ('C', 'The Grande Chartreuse is a Church order\'s house, not the counts\' (G3); no work of its own of note.', '大沙特勒兹为修会之院，非伯爵所有（G3）；无著名之作。', 'D10', 'g3')},
 'P02136-04': {'cult': ('C', "Salerno's medical school is counted under Technology (G3.1); no other work of note.", '萨莱诺医学院计入科技（G3.1）；别无著名之作。', 'D10', 'g31'),
               'tech': ('B', "Salerno's medical school with Constantine the African's translations: medicine above the ordinary of its age.", '萨莱诺医学院与非洲人康斯坦丁之译著：医学高于当世一般。', 'D10', 'g31')},
 'P02085-03': {'cult': ('B', 'The Breton lais, carried by Breton harpers to French and Anglo-Norman courts; Abelard worked at Paris (G3).', '布列塔尼短歌由竖琴手传至法兰西与盎格鲁-诺曼宫廷；阿伯拉尔之业在巴黎（G3）。', 'D10', 'g3')},
 'P01586-01': {'cult': ('B', 'Muaro Jambi, a Buddhist temple complex of some 3,900 hectares on the Batang Hari: one monument group.', '穆阿拉占碑，巴当哈里河畔约三千九百公顷之佛寺群：一组建筑而已。', 'D10', 'reg')},
 'P02240-01': {'soc': ('C', 'Security and safe passage (Ibn Khaldun) are order, not a livelihood fact; none above the ordinary (G9.3).', '治安与通行安全（伊本·赫勒敦所记）属秩序，非生计事实；未见高于一般者（G9.3）。', 'D10', 'liv')},
 'P02445-01': {'cult': ('C', 'The codices that tell of Eight Deer were painted later (G4.2); no work of the phase itself recorded.', '记载八鹿之抄本绘于后世（G4.2）；未见本期之作。', 'D10', 'g42')},
}
# ---- D9: wording faults found by the label screen (grade unchanged)
WORD = {
 'P00392-07': {'econ': ('B', 'Song merchant ships traded at Byeongnando, the port of the capital Gaegyeong, through most of the phase.', '宋商船于都城开京之港碧澜渡贸易，贯穿多数年份。', 'D9', 'lab')},
 'P00489-02': {'econ': ('B', "Palermo's port linked Ifriqiya, Italy and the Levant, and Sicilian grain and silk were exported.", '巴勒莫港连通伊夫里基亚、意大利与黎凡特，输出西西里谷物与丝绸。', 'D9', 'lab')},
 'P01408-02': {'econ': ('B', 'Damascus, with its markets, crafts and caravans to Iraq and Egypt: a rich city between Crusader and Seljuk lands.', '大马士革市集、工艺兴盛，商队通伊拉克与埃及：十字军与塞尔柱间之富城。', 'D9', 'lab')},
 'P01408-03': {'econ': ('B', 'Damascus, with its markets, crafts and caravans to Iraq and Egypt: a rich city between Crusader and Zengid lands.', '大马士革市集、工艺兴盛，商队通伊拉克与埃及：十字军与赞吉间之富城。', 'D9', 'lab')},
 'P02130-02': {'mil': ('B', 'Bodin took Raška and Bosnia and set his own men over them as princes (1083-1084): hegemony among neighbours.', '博丁取拉什卡与波斯尼亚，以亲信为两地之君（1083—1084年）：称雄邻近。', 'D9', 'lab')},
 'P00461-05': {'cult': ('B', "Al-Mu'tamid's court of poets, with Ibn Zaydun and Ibn Ammar: one court (A test, 3).", '穆阿台米德之诗人宫廷，伊本·宰敦与伊本·阿马尔在焉：一廷而已（A的检验第3项）。', 'D9', 'one')},
}
for _sid, _cells in WORD.items():
    t = FIRST[_sid]; FIRST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
Q('P00477-05', '0 0 0 0 0', 'Tests ordinary on balance: Tamim held Mahdia and won back some of the towns lost after the Hilalian invasion.',
  '五项大体一般：塔米姆据马赫迪耶，收复希拉勒入侵后所失之部分城镇。')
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

# This part of E05 = phases with their mid-year from 1075 up to, not including, 1150
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 1075 <= (int(p["start"]) + int(p["end"])) / 2 < 1150
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1'))
assert len(SCOPE) == 252, len(SCOPE)
assert len(FIRST) == 70, len(FIRST)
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
