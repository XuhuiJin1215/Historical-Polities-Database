"""S409 — Stage M1d-8: re-grade of the phases with their mid-year from 1225 up to, not including, 1300 (ladder era
E05, fourth session) under rubric v4.1.

Scope (roadmap Stage M1, M1d; S401 D0-D4 a). 279 phases have their mid-year from 1225 to 1299, none on 4.x; anchors 13
(the Mongol Empire 1227-1260) and 5 (Kamakura 1221-1274) are left for the M1d close (S401 D3), so 277 rows are
rewritten. First set, all six dimensions read: 91 phases (S401 list less the two anchors), one of them a ladder rung
(France 1226-1328). The other 186 follow by rule. Every touched row records rubric 4.1 and a note naming the session,
the Governance tests and the G8.3 result, each changed or re-worded cell with its decision and reason, and the source
keys (Xuhui's standing instruction, S379).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S409-M1d8-1225-1299.md):
  D1  Military, the A test: A kept for the Yuan under Kublai and the Mamluks under Baybars; A->B for first among
      neighbours (the Golden Horde, Kaidu, Castile, Nicaea, Genoa, the Pandyas x2, the Eastern Gangas, the Marinids,
      Kanem, Mali under Sakura); the Mamluks 1250-1260 B (Ain Jalut at the end, G4.1).
  D2  Economy: A kept for the Yuan and the Mamluks under Baybars; Southern Song 1234-1276 B->A; A->B for Bohemia,
      Florence, Genoa, Flanders, Champagne, Rum, the Pandyas and France (the ladder).
  D3  Culture: A kept for France; Southern Song 1234-1276 B->A (Zhu Xi's orthodoxy, Chan teachers to Japan); A->B for
      one court, work, monument or scholar, or forms read within their own land (Castile, Iceland, Rum, Cilicia, the
      Abbasids, Sukhothai, Ife, the Hoysalas, the Eastern Gangas, the Kakatiyas, the Seunas).
  D4  Technology: Southern Song 1234-1276 B->A; the Eastern Gangas A->B (Konark's iron beams); temples, castles,
      fortresses, the barid and received crafts B->C; science kept at B.
  D5  Governance, first set: every line in the five-test form, grade by G8.3 (France A, the Mamluks under Baybars A;
      England, the Tran and the Papal States from A).
  D6  Social welfare: the Latin states' D->C; the Acre and Antioch sacks at the phases' ends (G4.1); B needs a fact.
  D7  The rung: France 1226-1328 to the ladder (Economy A->B).
  D8  Long phases: no split; "Long phase:" notes for Manipur 1110-1467, Late Sican 1100-1375 and Tututepec 1115-1458.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (186 phases).
  D11 Versions and what waits (documents only).
Run from the repo root:  python changes/S409_M1d8_1225_1299.py   then  python scripts/validate.py
"""

import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S409'
PART = 'M1d-8'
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

# ================================================================ FIRST SET (91 phases)
TEMPLE = ('C', 'Stone temples are counted under Culture (G3.1): the ordinary toolkit of its age.', '石构神庙计入文化（G3.1）：当世通行技术。', 'D4', 'g31')
POLT = ('C', 'German-law settlement is Governance, not technique (G3.1): the ordinary toolkit of its age.', '德意志法殖民属治理，非技术（G3.1）：当世通行技术。', 'D4', 'g31')
LATSOC = ('C', 'No famine or death toll of about a tenth recorded; rule over other faiths is not a livelihood fact (G9).', '未见饥荒或约十分之一人口死亡；统治异教人口非生计事实（G9）。', 'D6', 'other')
ANDT = ('C', 'Andalusi building, paper and crafts were received forms (G3.1): the ordinary toolkit of its age.', '安达卢斯营建、造纸与工艺皆承自既有（G3.1）：当世通行技术。', 'D4', 'adopt')
IRANADOPT = ('C', 'Qanats, dams and paper were inherited (G3.1): the ordinary toolkit of its age.', '坎儿井、堤坝与造纸皆承自前代（G3.1）：当世通行技术。', 'D4', 'adopt')
HOUSE = lambda e, z: ('0 0 0 0 0', 'Tests ordinary on balance: ' + e, '五项大体一般：' + z)
PAT = lambda e, z: ('D', e, z, 'D1', 'patron')

# ---- Central Africa, Central Asia
P('P00301-06', *HOUSE('a mai ruling through fief-holders; the Fezzan held loosely and the Sao wars on the frontier.', '麦依经由封臣施治；费赞控制松弛，边地与萨奥人交战。'), {
  'mil': ('B', '40,000 horsemen and rule from Lake Chad to Waddan in the Fezzan: first in the central Sudan, not with the Mongols or Mamluks.', '骑兵四万，自乍得湖至费赞之瓦丹：称雄中苏丹，未及蒙古与马穆鲁克。', 'D1', 'peer')})
P('P00574-02', '0 + 0 0 0', "Administration: Mas'ud Beg ran the towns' revenues and coinage for Kaidu; khans of Chagatai set up by him: one strong test.",
  '行政：麻速忽为海都掌诸城赋税与铸币；察合台汗由其所立：仅一项为强。', {
  'mil': ('B', 'Kaidu and Duwa fought the Yuan from Almaliq to Karakorum for thirty years without a lasting conquest: one of several Mongol powers.', '海都与都哇自阿力麻里至哈剌和林与元交战三十年而无持久之征服：蒙古诸强之一。', 'D1', 'peer')})
# ---- Central Europe
P('P00338-10', '- 0 0 - -', 'Order, Succession and Integration weak: the double election of 1257, kings abroad, and princes and town leagues keeping the peace themselves.',
  '秩序、更替与整合皆弱：1257年双重选举，国王身在国外，诸侯与城市同盟自行维持治安。', {
  'mil': ('C', 'No imperial army took the field, but the lands were not overrun: princes and town leagues held their own.', '无帝国军队出征，然国土未遭侵夺：诸侯与城市同盟自保有余。', 'D1', 'noD'),
  'econ': ('B', 'Lübeck, Cologne and the Rhine towns traded from the Baltic to Flanders, their leagues guarding the roads.', '吕贝克、科隆与莱茵诸城贸易自波罗的海至佛兰德，其同盟护卫道路。', 'D9', 'fact'),
  'tech': ('C', 'Mills, mines and town crafts spread as they did across Europe: the ordinary toolkit of its age.', '磨坊、矿冶与城镇工艺之传布同于欧洲各地：当世通行技术。', 'D4', 'adopt')})
P('P00355-04', '0 + 0 + 0', 'Administration: royal towns, German-law settlement and the silver regale; Succession: four hereditary transfers (1230, 1253, 1278, 1305) without a break.',
  '行政：王室城镇、德意志法殖民与白银王权；更替：四次世袭交接未断（1230—1305年）。', {
  'econ': ('B', 'Jihlava and, from about 1300, Kutná Hora silver with German-law towns: one resource, below the leading economies of its age.', '伊赫拉瓦及约1300年起库特纳霍拉之白银与德意志法城镇：单一资源，未及当世领先经济。', 'D2', 'one'),
  'tech': ('C', 'Mining and town crafts came with German settlers, as across central Europe (G3.1): the ordinary toolkit of its age.', '矿冶与城镇工艺随德意志移民而来，同于中欧各地（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P02041-05', '0 + 0 0 0', "Administration: Kraków's German-law charter (1257) and the salt revenues; the Mongol raid of 1259 an invasion: one strong test.",
  '行政：克拉科夫德意志法特许状（1257年）与盐税；1259年蒙古袭掠属外侵：仅一项为强。', {
  'econ': ('C', 'Wieliczka and Bochnia salt, worked from the 1250s, beside farming twice burnt by the Mongols: one resource, below the B row.', '维利奇卡与博赫尼亚之盐自1250年代开采，农田两遭蒙古焚掠：单一资源，未及B档。', 'D2', 'row'),
  'tech': POLT})
P('P02041-06', '0 0 0 - 0', 'Succession weak: Kraków passed by force from Leszek to Henry Probus (1288), Przemysł II (1290) and Wenceslaus II (1291).',
  '更替为弱：克拉科夫以武力相继归亨利四世（1288年）、普热米斯尔二世（1290年）与瓦茨拉夫二世。', {'tech': POLT})
P('P02042-03', *HOUSE("the brothers' division of 1247 and the Statute of Kalisz (1264) for the Jews; wars with Brandenburg on the border.", '兄弟于1247年分治，并颁《卡利什法令》（1264年）保护犹太人；边境与勃兰登堡交战。'), {
  'cult': ('C', 'Letters and churches in the common forms of its age; the Statute of Kalisz is law, counted under Governance (G3.1).', '文字与教堂循当世通行之式；《卡利什法令》属法令，计入治理（G3.1）。', 'D9', 'law'),
  'tech': POLT})
P('P02042-04', *HOUSE('Pomerelia joined only in 1294; the crown of 1295 is a title and the murder of 1296 ends the phase.', '波美雷利亚迟至1294年方归附；1295年王冠属称号，1296年遇刺终结本阶段。'), {'tech': POLT})
P('P02044-03', '0 0 0 0 -', 'Integration weak: the partition of 1248 among the brothers, Wrocław, Legnica and Głogów each under its own duke.',
  '整合为弱：1248年兄弟分治，弗罗茨瓦夫、莱格尼察与格沃古夫各有其公。', {'tech': POLT})
P('P02045-02', *HOUSE("the regency of Viola, the dukes' wars with Bohemia and for Kraków; no civil war inside the duchy recorded.", '维奥拉摄政，诸公与波希米亚及为克拉科夫交战；公国境内未见内战。'), {'tech': POLT})
P('P02046-01', *HOUSE("Bolesław II's feuds with Wrocław (Stolec, 1277) were wars between duchies; the duchy held under its dukes.", '博莱斯瓦夫二世与弗罗茨瓦夫之争（1277年）属公国间之战；公国由其公爵治理。'), {'tech': POLT})
P('P02047-01', *HOUSE("Konrad I took Głogów in 1251 and held it with town charters; his wars were with neighbours.", '康拉德一世于1251年取格沃古夫，以城镇特许状治之；其战事皆与邻邦。'), {'tech': POLT})
P('P02047-02', *HOUSE("Henry III held Głogów, Ścinawa and Żagań and occupied Greater Poland (1306); no revolt at home recorded.", '亨利三世据格沃古夫、希奇纳瓦与扎甘，并占大波兰（1306年）；境内未见叛乱。'), {'tech': POLT})
P('P02048-01', *HOUSE('Bolko I built border castles and held his duchy against Bohemia and Brandenburg; no revolt recorded.', '博尔科一世筑边堡，守其公国以御波希米亚与勃兰登堡；未见叛乱。'), {'tech': POLT})
# ---- East Asia
P('P00519-04', '+ + + 0 0', "Order: no revolt inside the realm; Administration: examination bureaucracy and Jia Sidao's public fields (1263); Law: the code and its courts.",
  '秩序：境内无叛乱；行政：科举官僚与贾似道之公田法（1263年）；法令：律令与法庭。', {
  'econ': ('A', "Lin'an, the largest city of its age, Quanzhou's sea trade and paper money: ahead of Cairo and Europe despite wartime inflation.", '临安为当世最大城市，泉州海贸与纸币：虽有战时通胀，仍胜于开罗与欧洲。', 'D2', 'raise'),
  'cult': ('A', "Zhu Xi's teaching made orthodoxy (1241); Hangzhou's Chan houses trained Japan's Zen founders: with Paris a centre of its age.", '朱熹之学定为正统（1241年）；杭州禅寺培养日本禅宗开山：与巴黎并为当世中心。', 'D3', 'raise'),
  'tech': ('A', 'Fire lances and bombs, the Xiangyang defences, compass ships and printing: at the world frontier, as in 1162–1234.', '火枪、火炮、襄阳城防、罗盘海船与印刷：仍居世界前沿，同于1162—1234年。', 'D4', 'raise'),
  'soc': ('C', 'Relief and community granaries went on, set against war levies, paper-money inflation and the Sichuan devastation.', '赈济仓与社仓延续，然兵役、纸币通胀与四川之残破相抵。', 'D6', 'bal')},
  srcs=('lanxi_kencho_1253',))
P('P00603-01', '0 + 0 0 +', "Administration: the Central Secretariat, branch provinces and the census; Integration: the south (1279), Yunnan and Tibet held; Ariq Böke's war at the start.",
  '行政：中书省、行省与户口；整合：江南（1279年）、云南与吐蕃皆入版图；阿里不哥之战在初期。', {
  'econ': ('A', "Paper money, the Grand Canal to Dadu and Quanzhou's sea trade: with Cairo the richest economy of its years (Marco Polo).", '纸币、通大都之大运河与泉州海贸：与开罗并为当世最富经济（马可·波罗）。', 'D2', 'cmp'),
  'mil': ('A', 'Took Song (1276–1279), the largest conquest of its age: with the Mamluks the strongest power, though beaten in Japan and Java.', '灭宋（1276—1279年），当世最大之征服：与马穆鲁克并为最强，虽败于日本与爪哇。', 'D1', 'cmp'),
  'soc': ('C', 'Ever-normal and relief granaries kept; the four-class order is a label, not a livelihood fact (G9).', '常平仓与赈济仓沿置；四等人之制属标签，非生计事实（G9）。', 'D6', 'lab')})
# ---- East Europe
P('P00525-05', '0 0 + 0 0', "Law: written treaties (1264–1270) bound each prince to the city's terms; the veche and posadnik otherwise ordinary: one strong test.",
  '法令：成文条约（1264—1270年）约束各王公遵城邦之约；市民会议与市长余项一般：仅一项为强。')
P('P00553-05', '0 0 0 0 -', 'Integration weak: the realm shared among Leo, Shvarn and Vladimir Vasilkovich; the Horde\'s campaigns are an overlord\'s.',
  '整合为弱：国土分属列夫、什瓦尔恩与弗拉基米尔·瓦西里科维奇；金帐之征属宗主所为。', {
  'econ': ('B', 'Lviv and Volodymyr on the road from the Black Sea to Kraków, with German and Armenian merchants.', '利沃夫与弗拉基米尔居黑海至克拉科夫之商路，有德意志与亚美尼亚商人。', 'D9', 'fact')})
P('P00573-05', '0 0 0 - -', "Succession weak: Töde Möngke set aside (1287) and Tele Buqa killed (1291); Integration weak: Nogai's western ulus acted on its own.",
  '更替为弱：脱脱蒙哥被废（1287年），秃剌不花被杀（1291年）；整合为弱：那海之西部自行其是。', {
  'mil': ('B', 'Held the Ilkhans at the Caucasus and raided Poland and Hungary, the 1285 Hungarian raid lost: first in the Pontic grasslands, not with the Yuan.', '于高加索阻伊儿汗，袭波兰与匈牙利，1285年之役败北：称雄黑海北岸草原，未及元。', 'D1', 'peer'),
  'cult': ('C', "Berke's conversion and the embassies to Cairo are faith and diplomacy; no work of its own recorded.", '别儿哥改宗与遣使开罗属信仰与外交；未见自身之作。', 'D3', 'lab')},
  srcs=('golden_horde_1291',))
P('P02009-01', *HOUSE('a bishop with his chapter and vassals; the Sword Brothers held a third of the conquests.', '主教与其座堂教士及封臣共治；宝剑骑士团据征服地三分之一。'), {
  'econ': ('B', 'Riga, founded in 1201, the gateway of Gotland and German merchants to the Dvina trade.', '里加建于1201年，为哥得兰与德意志商人通达维纳河贸易之门户。', 'D9', 'fact')})
# ---- North Africa
P('P00578-05', '0 + 0 0 0', "Administration: diwans and a Tunis chancery on the Almohad model; tribal shaykhs kept wide autonomy: one strong test.",
  '行政：仿穆瓦希德之迪万与突尼斯文书院；部落谢赫保有大幅自主：仅一项为强。', {
  'econ': ('B', 'Tunis, a hub of trade with Genoa, Pisa, Venice and Aragon, whose consuls and fondacos it hosted.', '突尼斯为与热那亚、比萨、威尼斯及阿拉贡通商之枢纽，各邦设领事与商馆于此。', 'D9', 'reg'),
  'tech': ANDT,
  'soc': ('C', 'Order in Ifriqiya is not a livelihood fact; none above the ordinary recorded (G9.3).', '伊弗里基亚之安定非生计事实；未见高于一般者（G9.3）。', 'D6', 'liv')})
P('P00578-06', '- 0 0 - -', 'Order, Succession and Integration weak: Ibn Abi Umara\'s usurpation (1283–1284) and rival rulers at Tunis and Béjaïa (1285–1309).',
  '秩序、更替与整合皆弱：伊本·阿比·乌马拉篡位（1283年），突尼斯与贝贾亚分治。', {
  'econ': ('C', "Tunis's trade went on under Aragonese pressure and civil war; no fact above the ordinary recorded.", '突尼斯之贸易于阿拉贡施压与内战中延续；未见高于一般之事实。', 'D2', 'row'),
  'tech': ANDT})
P('P00587-05', *HOUSE('a sultan with tribal shaykhs and a new royal city at Fes el-Jdid (1276); no succession war recorded.', '苏丹与部落谢赫共治，新建王城新非斯（1276年）；未见争位之战。'), {
  'mil': ('B', 'Took Marrakesh (1269) and Sijilmasa (1274) and campaigned in Spain: first in north-west Africa, not with the Mamluks.', '取马拉喀什（1269年）与西吉尔马萨（1274年），出征西班牙：称雄西北非，未及马穆鲁克。', 'D1', 'peer')})
P('P00590-07', '- 0 0 - 0', 'Order and Succession weak: five rulers in ten years, Aybak (1257) and Qutuz (1260) murdered, war with the Syrian Ayyubids.',
  '秩序与更替为弱：十年五主，艾伊拜克（1257年）与忽都斯（1260年）相继遇害，与叙利亚阿尤布交战。', {
  'mil': ('B', 'Ain Jalut (1260) came at the very end (G4.1); before it, wars with the Syrian Ayyubids: first among its neighbours.', '艾因贾鲁特之战（1260年）在阶段之末（G4.1）；此前与叙利亚阿尤布交战：称雄邻近。', 'D1', 'most'),
  'econ': ('B', "Egypt's Nile farming and its Red Sea and Mediterranean trade went on under the new regime.", '埃及尼罗河农耕与红海、地中海贸易于新政权下延续。', 'D9', 'fact'),
  'cult': ('C', 'Ayyubid learning carried on is inherited prestige (G3); no work of the phase recorded.', '阿尤布学术之延续属余荫（G3）；本阶段未见新作。', 'D3', 'g3'),
  'tech': ('C', "Nile irrigation, glass, textiles and paper were Egypt's inherited crafts (G3.1): the ordinary toolkit of its age.", '尼罗河灌溉、玻璃、纺织与造纸为埃及承袭之工艺（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P00590-08', '+ + + 0 +', "Order: only Sinjar's claim to Damascus; Administration: the new barid and diwans; Law: four chief qadis (1265); Integration: Syria ruled from Cairo.",
  '秩序：仅辛贾尔争大马士革；行政：新驿传与迪万；法令：四大法官（1265年）；整合：开罗统辖叙利亚。', {
  'econ': ('A', 'The Karimi spice trade between India and the Mediterranean through Cairo: with the Yuan the richest trade of its years.', '经开罗连接印度与地中海之卡里米香料贸易：与元并为当世最富之贸易。', 'D2', 'cmp'),
  'mil': ('A', 'Beat the Mongols at Elbistan (1277) and took Antioch (1268) and the Crusader castles: with the Yuan the strongest power of its years.', '败蒙古于埃尔比斯坦（1277年），取安条克（1268年）与十字军诸堡：与元并为当世最强。', 'D1', 'cmp'),
  'tech': ('C', 'The barid with its pigeon post is administration, counted under Governance (G3.1): the ordinary toolkit of its age.', '驿传与信鸽属行政，计入治理（G3.1）：当世通行技术。', 'D4', 'g31')},
  srcs=('baybars_state',))
# ---- North Europe
P('P00356-09', '+ 0 + + 0', 'Order: peace after 1240; Law: the Landslov of Magnus VI (1274); Succession: by the law of 1260 in 1263, 1280 and 1299.',
  '秩序：1240年后太平；法令：《国法》（1274年）；更替：依1260年继承法三次交接。')
P('P00401-06', '- - 0 0 -', "Order, Administration and Integration weak: the Sturlung feuds (Örlygsstaðir, 1238), no executive, and chieftaincies under Haakon IV's agents.",
  '秩序、行政与整合皆弱：斯图鲁恩纷争（1238年），无执行机构，诸酋领受哈康四世代理控制。', {
  'econ': ('C', 'Farming and fishing with stockfish and wool sent to Norway; feuds, but no famine or breakdown recorded.', '农耕与渔业，鳕鱼干与羊毛输往挪威；虽有纷争，未见饥荒或崩坏。', 'D2', 'def'),
  'mil': ('C', "No foreign invasion; the battles were the chieftains' own, counted under Governance.", '未遭外侵；战事皆诸酋领之间，计入治理。', 'D1', 'noD'),
  'cult': ('B', "Snorri's Edda and Heimskringla and the sagas, read in Iceland and Norway, not taken up across a macro-region like Paris.", '斯诺里《埃达》与《挪威王列传》及萨迦，流行于冰岛与挪威，未如巴黎为一大区域所接受。', 'D3', 'local')})
# ---- South Asia
P('P00417-05', *HOUSE('hereditary kings with royal grants; a second capital at Kannanur Kuppam held the Kaveri country.', '世袭君主颁赐土地；坎纳努尔库帕姆之副都控制高韦里地区。'), {'tech': TEMPLE})
P('P00417-06', '0 0 0 0 -', 'Integration weak: the kingdom divided between Narasiṃha III at Dvārasamudra and Rāmanātha at Kannanur (1263–1295).',
  '整合为弱：王国分属德瓦拉萨穆德拉之那罗辛哈三世与坎纳努尔之罗摩那他（1263—1295年）。', {
  'econ': ('C', 'Temple lands and irrigated farming of southern Karnataka: an ordinary agrarian economy.', '南卡纳塔克之神庙田产与灌溉农耕：一般农业经济。', 'D2', 'lab'),
  'cult': ('B', 'The Chennakeśava temple at Somanathapura (1268): one monument in its own land\'s manner.', '索马纳塔普拉之羯舍婆神庙（1268年）：本土风格之单一建筑。', 'D3', 'one'),
  'tech': TEMPLE})
P('P00494-12', *HOUSE('feudatory chiefs under the Gajapati; the Bengal war fought abroad.', '伽阇钵底之下封臣共治；孟加拉之战在境外。'), {
  'econ': ('C', "Rice farming of coastal Odisha with its ports: no fact above the ordinary recorded.", '奥里萨沿海稻作与港口：未见高于一般之事实。', 'D2', 'row'),
  'mil': ('B', 'Took the war into Bengal and besieged Lakhnauti (1244–1245): first among its neighbours, not with the Mongols or Mamluks.', '进兵孟加拉，围勒克瑙蒂（1244—1245年）：称雄邻近，未及蒙古与马穆鲁克。', 'D1', 'peer'),
  'cult': ('B', 'The Sun Temple at Konark: one monument, in the Kalinga manner of its own land.', '科纳拉克太阳神庙：本土羯陵伽风格之单一建筑。', 'D3', 'one'),
  'tech': ('B', 'Forge-welded iron beams at Konark: engineering of note without a lasting economic or military advantage (the B row).', '科纳拉克之锻焊铁梁：工程可观，然无持久之经济或军事优势（B档）。', 'D4', 'sciB')})
P('P00540-02', '0 + 0 0 -', 'Administration: nāyaka holders of land for service; Integration weak: Ambadeva held the south-west in revolt for two decades.',
  '行政：纳亚卡以服役领地；整合为弱：安巴德瓦据西南叛乱二十年。', {
  'tech': ("C", "Warangal's walls are a fortress, counted under Military (G3.1): the ordinary toolkit of its age.", '瓦朗加尔城墙属要塞，计入军事（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00540-05', '0 + 0 0 +', 'Administration: nāyaka commanders holding land for service; Integration: the coastal Andhra lands held after conquest.',
  '行政：纳亚卡将领以服役领地；整合：征服后据有安得拉沿海。', {
  'econ': ('B', "Motupalli's charter promising foreign merchants safe trade and fixed dues, with diamonds and cloth for export.", '莫图帕利之特许状保障外商安全与定额税，钻石与布匹外销。', 'D9', 'fact'),
  'mil': ('B', 'Took the coastal Andhra lands from the Velanati chiefs and pressed the Seunas: first among its neighbours.', '自韦拉纳提诸酋夺取安得拉沿海并压制塞乌纳：称雄邻近。', 'D9', 'fact'),
  'cult': ('B', 'The Ramappa temple (1213): one monument in its own land\'s manner.', '拉马帕神庙（1213年）：本土风格之单一建筑。', 'D3', 'one'),
  'tech': ('C', 'Irrigation tanks such as Pakhal were common across south India (G3.1): the ordinary toolkit of its age.', '帕卡尔等灌溉蓄水池为南印度所通行（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P00546-06', *HOUSE("hereditary kings with royal grants; Siṃhaṇa's conquests held through feudatories.", '世袭君主颁赐土地；辛哈纳之征服经由封臣维持。'), {
  'econ': ('B', 'Devagiri, a trading capital on the routes between the western ports and the south.', '德瓦吉里为西部港口通往南方商路上之商业都城。', 'D9', 'reg'),
  'tech': ('C', "Changadeva's school (1207) taught Bhāskara II's received astronomy: the ordinary toolkit of its age (G3.1).", '昌加德瓦之学校（1207年）传授婆什迦罗二世既有之天文：当世通行技术（G3.1）。', 'D4', 'adopt')})
P('P00546-07', '0 + 0 0 0', "Administration: Hemādri's ministry of revenue and records; Alauddin's raid (1296) and the unpaid tribute: one strong test.",
  '行政：赫马德里掌赋税与簿籍；阿拉丁之袭（1296年）与欠贡：仅一项为强。', {
  'econ': ('B', "Devagiri's trade and treasure, enough to ransom the city with a vast sum in gold (1296).", '德瓦吉里之贸易与府库，足以巨额黄金赎城（1296年）。', 'D9', 'fact'),
  'cult': ('B', "Jñāneśvara's Marathi Jñāneśvarī (1290) and Hemādri's digest: works of its own land, not taken up beyond it.", '知者之马拉地语《知者经》（1290年）与赫马德里之法典汇编：本土之作，未及境外。', 'D3', 'local')})
P('P01371-04', '0 0 0 0 +', 'Integration: collateral princes ruled provinces under Madurai and the Chola country was held; the other tests ordinary.',
  '整合：旁系王子治诸省而统于马杜赖，并据朱罗故地；余项一般。', {
  'mil': ('B', 'Conquests from Sri Lanka to Nellore over the Kadavas, Hoysalas and Kakatiyas: first in south India, not with the Mongols or Mamluks.', '自斯里兰卡至内洛尔，胜卡达瓦、曷萨拉与卡卡提亚：称雄南印度，未及蒙古与马穆鲁克。', 'D1', 'peer'),
  'tech': TEMPLE})
P('P01371-05', '0 0 0 0 +', "Integration: crowned princes held provinces under the king at Madurai (Marco Polo's five brothers); the other tests ordinary.",
  '整合：受冕王子统诸省于马杜赖国王之下（马可·波罗所记五兄弟）；余项一般。', {
  'econ': ('B', "Marco Polo's Maabar: Mannar pearls and the Arab horse trade of Kayal, rich but one coast, below the Yuan or Cairo.", '马可·波罗之马八儿：马纳尔珍珠与卡亚尔之阿拉伯马贸易，富而限于一海岸，未及元与开罗。', 'D2', 'one'),
  'mil': ('B', 'Ended the Cholas, held the Hoysalas and took Sri Lanka and the Tooth Relic (1284): first in south India.', '终结朱罗，遏曷萨拉，取斯里兰卡与佛牙（1284年）：称雄南印度。', 'D1', 'peer'),
  'tech': TEMPLE})
P('P01734-01', *HOUSE('Bhati rawals ruling through clan nobles holding fiefs; the siege by Alauddin (c. 1299) ends the phase.', '帕蒂王经由领有封地之族中贵族施治；阿拉丁之围（约1299年）终结本阶段。'))
P('P01770-01', '0 0 - 0 0', "Law weak: lands seized and given to Magha's followers (Culavamsa); the other tests cannot be read beyond his long hold on Rajarata.",
  '法令为弱：没收土地分予摩伽部众（《小史》）；余项除其久据拉贾拉塔外无从判读。', {
  'econ': ('D', "Rajarata's tank-fed farming decayed as its people fled south-west (Culavamsa): a breakdown inside the phase.", '拉贾拉塔之蓄水池农耕随民众南逃而衰败（《小史》）：本阶段内之崩坏。', 'D9', 'fact'),
  'cult': ('C', 'Limited evidence; the Culavamsa records monasteries despoiled, but no work of the court is recorded.', '证据有限；《小史》记寺院遭劫，未见宫廷之作。', 'D3', 'row'),
  'soc': ('D', "Rajarata's people fled to the south-west and its tank country was abandoned: livelihoods lost by a large part (Culavamsa).", '拉贾拉塔居民南逃，蓄水池地带荒弃：大部分人口失其生计（《小史》）。', 'D6', 'lost')})
# ---- South Europe
P('P00176-06', '+ + 0 0 +', "Order: internal peace; Administration: John III's estates, granaries and treasury at Magnesia; Integration: Thrace and Macedonia joined (1246).",
  '秩序：境内太平；行政：约翰三世之皇庄、粮仓与马格尼西亚府库；整合：并入色雷斯与马其顿（1246年）。', {
  'mil': ('B', 'Took Thrace and Macedonia and won Pelagonia (1259): first among the Greek successor states, not with the Mongols.', '取色雷斯与马其顿，胜于佩拉戈尼亚（1259年）：称雄诸希腊继承国，未及蒙古。', 'D1', 'peer'),
  'soc': ('B', "John III's hospitals, poorhouses and stored grain, kept for most of the phase (1222–1254).", '约翰三世之医院、济贫院与储粮，维持本阶段多数年份（1222—1254年）。', 'D6', 'livup')})
P('P00317-13', '- + 0 0 -', 'Order weak: popes in Viterbo, Orvieto and Perugia and Frederick II\'s armies in the March; Integration weak; Administration: provincial rectors.',
  '秩序为弱：教宗居维泰博、奥尔维耶托与佩鲁贾，腓特烈二世之军入马尔凯；整合为弱；行政：设各省总督。', {
  'econ': ('C', "Church revenues from all Europe are the Church's, not the state's (G3); its own lands farmed and traded as usual.", '来自全欧之教会收入属教会而非国家（G3）；其自有领地之农商如常。', 'D2', 'g3')},
  srcs=('papal_residences_13c',))
P('P00497-03', '0 0 0 - 0', "Succession weak: Radoslav (1233) and Vladislav (1243) deposed by brothers and Uroš I by his son (1276); the church is the Church's (G3).",
  '更替为弱：拉多斯拉夫、弗拉迪斯拉夫为兄弟所废（1233、1243年），乌罗什一世为子所废。')
P('P00502-16', '0 0 0 - 0', "Succession weak: Boccanegra's captaincy overthrown (1262) and the Guelph return; the other tests ordinary.",
  '更替为弱：博卡内格拉之执政被推翻（1262年），归尔甫派复归；余项一般。', {
  'tech': ('C', 'Galley fleets are Military (G3.1); the first portolan charts date from about 1275 or later: the ordinary toolkit of its age.', '桨帆舰队属军事（G3.1）；最早之波特兰海图约在1275年后：当世通行技术。', 'D4', 'g31')})
P('P00502-17', *HOUSE('two noble captains of the people, Doria and Spinola, ruling with the councils; no civil war recorded.', '多里亚与斯皮诺拉两贵族执政，与议会共治；未见内战。'), {
  'econ': ('B', 'Caffa, Pera, Chios and the genovino: with Venice the Mediterranean\'s leading traders, below Cairo or the Yuan.', '卡法、佩拉、希俄斯与热那亚金币：与威尼斯并为地中海首要商邦，未及开罗与元。', 'D2', 'peer'),
  'mil': ('B', 'Crushed Pisa at Meloria (1284) and Venice at Curzola (1298): the first navy of the Mediterranean, a sea power of one sea.', '败比萨于梅洛里亚（1284年），败威尼斯于库尔佐拉（1298年）：地中海首要海军，一海之强。', 'D1', 'peer'),
  'tech': ('B', 'Portolan charts and the compass in Mediterranean sailing, and the Vivaldi voyage into the Atlantic (1291).', '地中海航行用波特兰海图与罗盘，并有维瓦尔迪兄弟之大西洋航行（1291年）。', 'D9', 'fact')})
P('P00509-06', '- 0 0 - 0', 'Order and Succession weak: the Ghibellines seized the city after Montaperti (1260) and the Guelphs by force in 1267.',
  '秩序与更替为弱：吉伯林派于蒙塔佩尔蒂之后夺城（1260年），归尔甫派于1267年以武力复归。', {
  'econ': ('B', 'The gold florin (1252), soon a trade coin across Europe, and its bankers: a monetary innovation, one city below Cairo or Hangzhou.', '金弗罗林（1252年）旋为全欧贸易币，兼有银行家：货币创新，一城未及开罗与杭州。', 'D2', 'one')})
P('P00545-07', *HOUSE('regencies for Kaliman I and Michael Asen; no civil war before 1256.', '为卡利曼一世与米哈伊尔·亚森摄政；1256年前未见内战。'), {
  'mil': PAT('Paid tribute to the Mongols (1242) and lost Thrace and Macedonia to Nicaea (1246).', '向蒙古纳贡（1242年），失色雷斯与马其顿于尼西亚（1246年）。')})
P('P00545-08', '- 0 0 - 0', "Order and Succession weak: Mitso and Rostislav against Constantine Tikh, and Ivaylo's rising (1277–1280) with rival tsars.",
  '秩序与更替为弱：米佐、罗斯季斯拉夫对抗君士坦丁·蒂赫，伊瓦伊洛起事（1277—1280年）。', {
  'mil': PAT('Mongol raids (1264, 1274) and Byzantium took the Black Sea ports: it survived between stronger neighbours.', '蒙古屡袭（1264、1274年），拜占庭夺黑海诸港：介于强邻之间以存。'),
  'soc': ('C', "Ivaylo's peasant rising and the Mongol raids; no famine or death toll of about a tenth recorded (G9).", '伊瓦伊洛农民起事与蒙古袭掠；未见饥荒或约十分之一人口死亡（G9）。', 'D6', 'livd')})
P('P00545-09', *HOUSE("George Terter elected by the boyars and fled in 1292; Nogai's vassalage is an overlord's (G8.1).", '格奥尔基·特尔特为贵族所推，1292年出奔；臣属那海属宗主关系（G8.1）。'), {
  'mil': PAT("Nogai's vassal from 1285, his son a hostage at the Horde: it survived under the Horde's patronage.", '自1285年为那海之附庸，其子质于金帐：依金帐庇护存续。')})
P('P00579-13', '0 + + - +', "Administration: the chancery and repartimientos; Law: the Fuero Real (1255); Integration: Andalusia resettled; Succession weak: Sancho's war on his father (1282).",
  '行政：文书院与分地；法令：《王室法》（1255年）；整合：安达卢西亚移民；更替为弱：桑乔反父。', {
  'mil': ('B', 'Took Córdoba (1236), Jaén, Seville (1248) and Murcia: the largest conquest by a Latin kingdom in its age, not with the Mongols or Mamluks.', '取科尔多瓦、哈恩、塞维利亚（1248年）与穆尔西亚：拉丁诸国最大之征服，未及蒙古与马穆鲁克。', 'D1', 'peer'),
  'cult': ('B', "Alfonso X's court: the Toledo translations, the Cantigas and the Partidas, one court whose law took force only in 1348.", '阿方索十世之宫廷：托莱多译作、《圣母歌集》与《七章法典》，一廷之作，其法1348年方生效。', 'D3', 'one')})
P('P00580-05', *HOUSE('Muhammad I ruled as a Castilian vassal by the treaty of Jaén; no revolt recorded until 1264.', '穆罕默德一世依哈恩条约为卡斯蒂利亚之封臣；1264年前未见叛乱。'), {'tech': ANDT})
P('P00685-07', '- 0 0 0 0', 'Order weak: nobles and the Credenza at war and the exiles\' raids; the della Torre succeeded one another without a break: total −1.',
  '秩序为弱：贵族与市民会议交战，流亡者袭扰；德拉·托雷家族相继而无中断：合计−1。')
P('P00685-08', '- 0 0 - 0', 'Order and Succession weak: Matteo Visconti driven out by the della Torre (1302) and the exiles\' wars; Desio (1277) opens the phase.',
  '秩序与更替为弱：马泰奥·维斯孔蒂为德拉·托雷所逐（1302年），流亡者交战不已。')
P('P02178-01', *HOUSE('podestà, anziani and councils of a commune; the wars with Venice and Cangrande were external.', '公社之执政官、长老与议会；与威尼斯及坎格兰德之战属外患。'), {
  'econ': ('B', "Padua's cloth and the Veneto's grain, with the university drawing students from across Europe.", '帕多瓦之毛织与威尼托之谷物，大学吸引全欧学子。', 'D9', 'fact')})
P('P02188-03', *HOUSE("barons with castles of their own; the prince's captivity (1259–1262) and three fortresses ceded to Byzantium.", '男爵各有城堡；亲王被俘（1259—1262年），三要塞割予拜占庭。'), {
  'mil': PAT("Lost Mystras, Monemvasia and Maina (1262) and fought the Byzantine Morea under Charles of Anjou's protection (1267).", '失米斯特拉斯、莫奈姆瓦夏与马尼（1262年），于安茹的查理庇护下与拜占庭摩里亚交战（1267年）。')})
P('P02191-01', *HOUSE('a rump empire under a Bulgarian overlord; John\'s submission (1242) ends the phase.', '保加利亚宗主下之残余帝国；约翰之臣服（1242年）终结本阶段。'), {
  'econ': ('B', "Thessalonica's fair and port, the largest city of the Balkans after Constantinople.", '塞萨洛尼基之集市与港口，为君士坦丁堡之外巴尔干最大城市。', 'D9', 'reg'),
  'mil': PAT('A Bulgarian vassal after Klokotnitsa (1230), submitting to Nicaea in 1242.', '克洛科特尼察之战（1230年）后为保加利亚附庸，1242年臣服尼西亚。')})
P('P02191-02', *HOUSE('despots under Nicaean suzerainty for four years; no revolt recorded.', '尼西亚宗主下之专制君主四年；未见叛乱。'), {
  'econ': ('B', "Thessalonica's port and fair, the largest Balkan market outside Constantinople.", '塞萨洛尼基之港口与集市，君士坦丁堡以外巴尔干最大之市场。', 'D9', 'reg'),
  'mil': PAT('Despots under Nicaean suzerainty until Vatatzes took the city (1246).', '于尼西亚宗主下为专制君主，至瓦塔泽斯取其城（1246年）。')})
# ---- Southeast Asia
P('P00572-02', '+ + 0 + 0', 'Order: internal peace; Administration: land registers and examinations; Succession: the retired-emperor system in 1258, 1278 and 1293.',
  '秩序：境内太平；行政：田籍与科举；更替：太上皇之制于1258、1278、1293年交接。', {
  'tech': ('C', 'Staked river channels and fire weapons are Military (G3.1): the ordinary toolkit of its age.', '河中木桩与火器属军事（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00585-04', *HOUSE('kingship over allied müang; the tributaries from Martaban to Luang Prabang lie outside its own territory (G8.1).', '统领诸盟邦孟；自马达班至琅勃拉邦之朝贡者不在其自有领土（G8.1）。'), {
  'cult': ('B', 'The Sukhothai script (c. 1283), later taken up in Lan Na and Lan Xang, and Theravada received from Sri Lanka: one kingdom\'s forms.', '素可泰文字（约1283年），后为兰纳与澜沧所用，并受斯里兰卡上座部：一国之文化形式。', 'D3', 'level'),
  'tech': ('C', 'High-fired kilns were a technique received from China (G3.1): the ordinary toolkit of its age.', '高温窑为得自中国之技术（G3.1）：当世通行技术。', 'D4', 'adopt')},
  srcs=('sukhothai_script',))
P('P01586-02', *HOUSE('Mauli kings over the river ports, with a regent at Grahi on the peninsula.', '茂里诸王统河港，并于半岛之猜耶设摄政。'))
# ---- West Africa
P('P00503-02', *HOUSE('a sacred king over the city; the dependent kingdoms lie outside its own territory (G8.1).', '神圣王统治本城；诸属国不在其自有领土（G8.1）。'), {
  'econ': ('B', 'Glass beads and cloth traded north to the Sahel and potsherd pavements over the city: the leading market of the West African forest.', '玻璃珠与布匹北销萨赫勒，城中铺陶片路面：西非森林地带首要市场。', 'D9', 'lead'),
  'cult': ('B', 'Naturalistic brass and terracotta heads, whose kingship and casting Benin, Owo and Ijebu took up: the leader of a region out of contact.', '写实铜像与陶像，其王制与铸造为贝宁、奥沃与伊杰布所承：互不相通区域之首。', 'D3', 'lead'),
  'tech': ('B', 'Glass made from local sand, the only primary glassmaking south of the Sahara, beside lost-wax brass casting.', '以本地砂料制玻璃，为撒哈拉以南唯一之原生玻璃制造，并有失蜡铸铜。', 'D9', 'fact'),
  'soc': ('C', "A city of 70,000–105,000 is a size, not a livelihood fact; none above the ordinary recorded (G9.3).", '七至十万人之城属规模，非生计事实；未见高于一般者（G9.3）。', 'D6', 'liv')})
P('P00582-06', '0 0 0 - 0', "Succession weak: the Keita restored after Sakura's death, then Muhammad lost at sea; Sakura's seizure (c. 1285) opens the phase.",
  '更替为弱：萨库拉死后凯塔复位，穆罕默德又殁于海上；萨库拉夺位（约1285年）开启本阶段。', {
  'mil': ('B', "Sakura's conquests from the Atlantic to the Niger bend: the leader of the western Sudan, not with the Mamluks or Mongols.", '萨库拉之征服自大西洋至尼日尔河湾：西苏丹之首，未及马穆鲁克与蒙古。', 'D1', 'lead')})
# ---- West Asia
P('P00445-10', '0 0 0 0 -', 'Integration weak: the realm split between Rusudan at Kutaisi and the two Davids as co-kings under the Mongols (1247).',
  '整合为弱：国土分属库塔伊西之鲁苏丹与蒙古治下两大卫共王（1247年）。', {
  'econ': ('C', 'Tribute and the census of 1254 weighed on farming; no famine or breakdown recorded after the conquest.', '贡赋与1254年户口加重农民负担；征服之后未见饥荒或崩坏。', 'D2', 'def'),
  'mil': PAT('A Mongol tributary from 1243, its armies serving in the Mongol campaigns.', '自1243年为蒙古之附庸，其军随蒙古出征。')})
P('P00445-11', '0 0 0 - -', 'Succession weak: kings set up and deposed by the Ilkhans and Demetrius II executed (1289); Integration weak: Samtskhe broke away (1266).',
  '更替为弱：国王由伊儿汗废立，德米特里二世被处死（1289年）；整合为弱：萨姆茨赫分离（1266年）。', {
  'mil': PAT("Ilkhanid vassals: kings deposed at the Ilkhan's will and Georgian troops in his wars.", '伊儿汗之附庸：国王由伊儿汗废立，格鲁吉亚军随其出征。')})
P('P00480-04', '- 0 0 - 0', "Order and Succession weak: Mahmud Qalhati's sons fought one another for the throne after his death.",
  '秩序与更替为弱：马哈茂德·卡尔哈蒂死后诸子相争王位。', {
  'econ': ('B', "Old Hormuz, Marco Polo's port for Indian spices, pearls and horses (1272, 1293), with Qalhat on the Omani coast.", '旧霍尔木兹为马可·波罗所记之香料、珍珠与马匹港口（1272、1293年），兼有阿曼之卡尔哈特。', 'D2', 'rowup')})
P('P00493-03', '0 + 0 - -', "Administration: the Pervane's diwan; Succession weak: rival joint sultans (1249–1262); Integration weak: the Turkmen frontier lost.",
  '行政：佩尔瓦内之迪万；更替为弱：共治苏丹相争（1249—1262年）；整合为弱：失土库曼边地。', {
  'econ': ('B', 'Caravan trade between Tabriz and the Mediterranean ports went on through Sivas and Konya under Mongol tribute.', '大不里士与地中海港口间之商队贸易，于蒙古贡赋下经锡瓦斯与科尼亚延续。', 'D9', 'fact'),
  'cult': ('B', 'Rumi composed the Masnavi at Konya: one scholar\'s work, its spread across the Persian-speaking lands later and beyond the state.', '鲁米于科尼亚撰《玛斯纳维》：一位学者之作，其传播波斯语诸地在后世且在国境之外。', 'D3', 'one')})
P('P00493-05', '0 + 0 0 +', 'Administration: a Persian chancery and state caravanserais; Integration: Erzincan (1228) and Erzurum (1230) annexed; the Babai revolt (1240) put down.',
  '行政：波斯文书院与官办客栈；整合：并埃尔津詹（1228年）与埃尔祖鲁姆（1230年）；平巴巴伊之乱。', {
  'econ': ('B', 'The caravanserai network and the ports of Antalya, Alanya and Sinop: first in Anatolia, below Cairo or Hangzhou.', '商旅客栈网与安塔利亚、阿兰亚、锡诺普诸港：称首安纳托利亚，未及开罗与杭州。', 'D2', 'peer'),
  'tech': ('C', 'Caravanserais are buildings and fortresses Military (G3.1): the ordinary toolkit of its age.', '商旅客栈属建筑，要塞属军事（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('C', 'The hospitals of Kayseri (1206) and Sivas (1217) were founded before the phase (G4.2); none of its own recorded.', '开塞利（1206年）与锡瓦斯（1217年）之医院建于本阶段之前（G4.2）；未见本期所建。', 'D6', 'g42')})
P('P00500-03', '- 0 0 - 0', 'Order and Succession weak: the War of the Antiochene Succession (1201–1219) and its Armenian rival prince (1216–1219).',
  '秩序与更替为弱：安条克继承战争（1201—1219年）及亚美尼亚扶立之对立亲王。', {
  'mil': PAT('Paid tribute to the Mongols from 1260 and leaned on Armenian help until Baybars took Antioch (1268).', '自1260年向蒙古纳贡，倚亚美尼亚之助，至拜巴尔斯取安条克（1268年）。'),
  'soc': ('C', 'The sack of Antioch (1268) ends the phase (G4.1); no famine or death toll of about a tenth before it.', '安条克之劫（1268年）在阶段之末（G4.1）；此前未见饥荒或约十分之一人口死亡。', 'D6', 'endD')})
P('P00501-06', '- 0 0 - -', 'Order, Succession and Integration weak: absentee kings, the War of the Lombards (1228–1243) and Jerusalem lost again (1244).',
  '秩序、更替与整合皆弱：国王缺位，伦巴第人之战（1228—1243年），耶路撒冷再失（1244年）。', {'soc': LATSOC})
P('P00501-07', '- 0 0 - -', "Order, Succession and Integration weak: Hugh III against Maria of Antioch, Charles of Anjou's bailli (1277–1286), communes and orders apart.",
  '秩序、更替与整合皆弱：休三世与玛丽亚争位，安茹查理之执政官（1277年起），公社与骑士团自治。', {
  'mil': PAT("Lost its castles to Baybars and Qalawun and lived on truces with Cairo until Acre fell (1291).", '诸堡失于拜巴尔斯与盖拉温，赖与开罗之停战以存，至阿卡陷落（1291年）。'),
  'soc': ('C', 'The fall of Acre (1291) ends the phase (G4.1); no famine or death toll of about a tenth before it.', '阿卡陷落（1291年）在阶段之末（G4.1）；此前未见饥荒或约十分之一人口死亡。', 'D6', 'endD')})
P('P00506-03', '- 0 0 - 0', "Order and Succession weak: Guy of Gibelet's revolts (1276–1282); the commune and the heiress as rival governments (1287–1289).",
  '秩序与更替为弱：吉布莱的居伊叛乱（1276—1282年）；公社与女继承人对立（1287年起）。', {
  'mil': PAT("Lived on truces with Qalawun and Genoese help until Tripoli fell (1289).", '赖与盖拉温之停战与热那亚之助以存，至的黎波里陷落（1289年）。'),
  'soc': ('C', 'The sack of Tripoli (1289) ends the phase (G4.1); no famine or death toll of about a tenth before it.', '的黎波里之劫（1289年）在阶段之末（G4.1）；此前未见饥荒或约十分之一人口死亡。', 'D6', 'endD')})
P('P00506-06', *HOUSE('ruled with Antioch by one prince from 1219; the succession war was fought over Antioch.', '自1219年与安条克同属一亲王；继承之战争夺者为安条克。'), {'soc': LATSOC})
P('P00529-02', *HOUSE('atabegs of one house under Mongol overlords; Yusuf Shah\'s revolt (1297) ends the phase.', '同族阿塔伯克统治于蒙古宗主之下；优素福沙之叛（1297年）终结本阶段。'), {
  'mil': PAT('Tributary of the Mongols and then the Ilkhans, its atabegs confirmed by them.', '先后向蒙古与伊儿汗纳贡，其阿塔伯克由其册立。')})
P('P00531-03', '- 0 0 - 0', "Order and Succession weak: four rulers in 1260–1264 and Saljuq Shah's revolt, crushed by the Ilkhans (1264).",
  '秩序与更替为弱：1260至1264年四易其主，塞尔柱沙叛乱为伊儿汗所平（1264年）。', {
  'mil': PAT('The Ilkhans put down Saljuq Shah (1264) and ruled Fars through Abish Khatun and her Mongol husband.', '伊儿汗平塞尔柱沙（1264年），经阿比什可敦及其蒙古丈夫统治法尔斯。')})
P('P00548-01', *HOUSE('a king over barons with castles of their own; the War of the Lombards in Cyprus (1229–1233) short.', '国王统领各有城堡之男爵；塞浦路斯之伦巴第人之战（1229—1233年）短暂。'), {'soc': LATSOC})
P('P00548-05', '0 0 0 - 0', "Succession weak: Amalric of Tyre's usurpation (1306–1310); the other tests ordinary.",
  '更替为弱：提尔的阿马尔里克篡位（1306—1310年）；余项一般。', {'soc': LATSOC})
P('P00550-02', '0 0 + 0 0', 'Law: the Assizes of Antioch in use with Western offices; the other tests ordinary: one strong test.',
  '法令：沿用《安条克法令》与西方官制；余项一般：仅一项为强。', {
  'cult': ('B', "Toros Roslin's illuminated gospels: one artist's work at the court of Hromkla.", '托罗斯·罗斯林之彩绘福音书：赫罗姆克拉宫廷一位画师之作。', 'D3', 'one')})
P('P00560-01', *HOUSE('emperors ruling with the archons; tribute to Rum and the Mongols is an overlord\'s (G8.1).', '皇帝与贵族共治；向罗姆与蒙古纳贡属宗主关系（G8.1）。'), {
  'mil': PAT('Tributary of Rum (1214) and of the Mongols (1243); Sinope regained and lost (1254–1265).', '向罗姆（1214年）与蒙古（1243年）纳贡；锡诺普得而复失（1254—1265年）。')})
P('P00571-02', *HOUSE("Kutlugh Turkan's long rule, Hajjaj's revolt and the rebels of 1295 and 1301; Öljaitü ended the line (1306).", '忽都鲁秃儿罕长期执政，哈贾吉之叛及1295、1301年之乱；1306年绝嗣。'), {
  'mil': PAT("Kerman's rulers confirmed and removed by the Ilkhans, who ended the line (1306).", '起儿漫之统治者由伊儿汗册立与废黜，终为其所灭（1306年）。')})
P('P01067-03', '- 0 0 - 0', 'Order and Succession weak: Mecca changed hands between Rajih with Rasulid troops and Ayyubid garrisons from Egypt.',
  '秩序与更替为弱：麦加于拉吉赫所率拉苏勒兵与埃及阿尤布守军之间数度易手。', {
  'mil': PAT('Held Mecca with a Rasulid army against Ayyubid garrisons, the city changing hands several times.', '借拉苏勒之军据麦加以抗阿尤布守军，城数度易手。')})
P('P01402-05', '0 + 0 0 0', 'Administration: viziers and diwans in Baghdad; orderly accessions (1226, 1242); the sack of 1258 ends the phase: one strong test.',
  '行政：巴格达之维齐尔与迪万；继位有序（1226、1242年）；1258年之劫终结本阶段：仅一项为强。', {
  'econ': ('B', "Baghdad's markets and the Tigris trade: still one of the great cities of its age until 1258.", '巴格达之市场与底格里斯河贸易：至1258年仍为当世大城之一。', 'D9', 'fact'),
  'cult': ('B', 'The Mustansiriya madrasa (1234), teaching all four schools: one foundation.', '穆斯坦绥里耶学院（1234年），兼授四派：一所学府。', 'D3', 'one'),
  'tech': IRANADOPT,
  'soc': ('B', "The Adudi hospital and the Mustansiriya's endowed hospital, kitchen and stipends served Baghdad throughout.", '阿杜迪医院与穆斯坦绥里耶附设之医院、膳食与津贴始终惠及巴格达。', 'D6', 'livup')})
P('P01922-02', *HOUSE("Badr al-Din Lu'lu' and his sons' shares under the Mongols; the rising of 1261 ends the phase.", '巴德尔丁·卢卢及其诸子于蒙古治下分领；1261年之起事终结本阶段。'), {
  'mil': PAT('A Mongol vassal from 1243; its rising was crushed and Mosul sacked (1262).', '自1243年为蒙古附庸；起事被镇压，摩苏尔遭劫（1262年）。')})
P('P01928-02', *HOUSE('the Divriği house under Rum and then the Mongols; no succession war recorded.', '迪夫里伊家族先后臣属罗姆与蒙古；未见争位之战。'), {
  'mil': PAT("Vassals of Rum and then of the Mongols, until the Ilkhanid blow (1277).", '先后为罗姆与蒙古之附庸，至伊儿汗之打击（1277年）。'),
  'tech': ('C', 'The Divriği complex is a building, counted under Culture (G3.1): the ordinary toolkit of its age.', '迪夫里伊建筑群属建筑，计入文化（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P01933-05', *HOUSE('the Mardin kings between the Ilkhans and the Mamluks; no succession war recorded.', '马尔丁诸王介于伊儿汗与马穆鲁克之间；未见争位之战。'), {
  'mil': PAT('Mardin\'s kings tributary to the Ilkhans, balancing them against the Mamluks.', '马尔丁诸王向伊儿汗纳贡，于其与马穆鲁克之间周旋。')})
P('P01940-01', *HOUSE("the house at Hisn Kayfa under the Ilkhans; al-Muwahhid's banishment (1267–c. 1274) was an overlord's act.", '希森凯伊法之家族臣属伊儿汗；穆瓦希德被逐（1267—约1274年）为宗主所为。'), {
  'mil': PAT('Ilkhanid vassals at Hisn Kayfa, al-Muwahhid banished by them (1267–c. 1274).', '希森凯伊法之伊儿汗附庸，穆瓦希德为其所逐（1267—约1274年）。')})
P('P01950-01', *HOUSE("the vizier's sons ruling Karahisar with march warriors; no civil war recorded.", '维齐尔诸子率边地武士治卡拉希萨尔；未见内战。'), {
  'mil': PAT("A lordship under the Seljuk vizier's patronage and the Ilkhans' overlordship.", '依塞尔柱维齐尔之庇护与伊儿汗之宗主权存续之领地。')})
P('P01958-02', *HOUSE("rulers of one house with their amirs in the Rustamdar highlands; Mongol overlordship is an overlord's (G8.1).", '同族统治者与其埃米尔治鲁斯塔姆达尔山地；蒙古宗主属宗主关系（G8.1）。'), {
  'econ': ('C', 'A small district of highland farming and castles; small is not broken: no breakdown recorded.', '山地农耕与城堡之小地区；狭小不等于崩坏：未见崩坏记载。', 'D2', 'size')})
# ---- West Europe
P('P00215-06', '0 + 0 - 0', 'Administration: a seneschal and dues raised to pay 25,000 marks; Succession weak: brothers imprisoned after Bryn Derwin (1255) and Dafydd\'s plot (1274).',
  '行政：设总管，征税付两万五千马克；更替为弱：1255年后囚禁兄弟，达菲德之谋（1274年）。', {
  'cult': ('B', "The court poets of Llywelyn's court; the Welsh lawbooks are law, counted under Governance.", '卢埃林宫廷之宫廷诗人；威尔士法典属法令，计入治理。', 'D9', 'law')})
P('P00339-05', '+ + + + +', 'Order: internal peace; Administration: baillis, enquêteurs and the Chambre des comptes; Law: the Parlement; Succession: orderly to 1328; Integration: Toulouse joined.',
  '秩序：太平；行政：执行官、巡察使与审计院；法令：高等法院；更替：至1328年有序；整合：并图卢兹。', {
  'econ': ('B', 'Paris, the largest city north of the Alps, and the gros tournois (1266): below Hangzhou and Cairo in wealth (the ladder).', '巴黎为阿尔卑斯以北最大城市，图尔大银币（1266年）：财富不及杭州与开罗（阶梯）。', 'D7', 'rung'),
  'cult': ('A', 'The Sorbonne (1257), the Sainte-Chapelle and Rayonnant Gothic, built from England to Cyprus: with Hangzhou a centre of its age.', '索邦（1257年）、圣礼拜堂与辐射式哥特，自英格兰至塞浦路斯皆仿建：与杭州并为当世中心。', 'D3', 'cmp'),
  'tech': ('B', 'Flying buttresses and iron-tied tracery, with water mills and windmills multiplying: Gothic engineering new in its age (the ladder).', '飞扶壁与铁箍窗棂，水磨与风车日增：当世新出之哥特工程（阶梯）。', 'D7', 'rung')})
P('P00487-08', '0 + + 0 0', "Administration: Exchequer, sheriffs and the Hundred Rolls; Law: Edward I's statutes and the common-law courts; the Barons' War (1264–1267) leaves Order ordinary.",
  '行政：财政署、郡守与百户区卷档；法令：爱德华一世成文法与普通法法庭；男爵战争使秩序仅属一般。', {
  'tech': ('B', "Roger Bacon's optics and Grosseteste's method at Oxford: science without a lasting advantage (the B row); castles are Military.", '罗杰·培根之光学与格罗斯泰斯特之方法：科学而无持久优势（B档）；城堡属军事。', 'D4', 'sciB')})
P('P02088-06', *HOUSE('the count against the town patriciates and the Avesnes succession war; the French conquest (1300) ends the phase.', '伯爵与城市显贵相争，阿韦讷继承之战；法国征服（1300年）终结本阶段。'), {
  'econ': ('B', 'Bruges, the chief market of northern Europe, with Italian merchants and the Hanse: the leading cloth towns of the north, below Cairo.', '布鲁日为北欧首要市场，意大利商人与汉萨云集：北方首要毛织城镇，未及开罗。', 'D2', 'peer'),
  'tech': ('C', 'Cloth finishing and the Damme harbour followed crafts in use across the Low Countries (G3.1): the ordinary toolkit of its age.', '毛呢整理与达默港之营建循低地诸邦通行之工艺（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P02090-04', '+ + 0 0 0', "Order: the count's safe-conduct of the fair roads after the succession war (1216–1222); Administration: baillis and the rolls of fiefs.",
  '秩序：继承之战（1216—1222年）后伯爵护送集市道路之通行；行政：执行官与封地登记册。', {
  'econ': ('B', 'The fairs of Troyes, Provins, Lagny and Bar at their height: one institution, below Hangzhou or Cairo.', '特鲁瓦、普罗万、拉尼与巴尔集市之盛：一项制度，未及杭州与开罗。', 'D2', 'one')})
P('P02091-03', '0 + + 0 0', 'Administration: baillis and a ducal council; Law: the ducal court of Beaune (jours généraux); the other tests ordinary.',
  '行政：执行官与公爵议会；法令：博讷之公爵法庭（总审日）；余项一般。')

# ================================================================ THE REST, BY RULE (Governance cells other than C, and a few lines)
def Q(sid, tests, gov_en, gov_zh, cells=None, srcs=()):
    assert sid not in REST, sid
    REST[sid] = (tests, gov_en, gov_zh, cells or {}, srcs)
# Governance B or D read on the five tests
Q('P00575-04', '- + + 0 0', 'Administration: commanderies under the grand master; Law: the Kulm charter (1233); Order weak: the Prussian risings of 1242 and 1260–1274.',
  '行政：骑士团辖区；法令：库尔姆特许状（1233年）；秩序为弱：普鲁士人屡次起事。')
Q('P02041-04', '- 0 0 - 0', 'Order and Succession weak: Kraków fought over by Conrad of Masovia and the Silesian dukes, and the Mongol rout of 1241.',
  '秩序与更替为弱：马佐夫舍的康拉德与西里西亚诸公争夺克拉科夫，1241年蒙古之败。')
Q('P00369-05', '- 0 0 - 0', 'Order and Succession weak: rival sultans deposed one another in turn until Ifat took the land.',
  '秩序与更替为弱：对立苏丹相继废立，至伊法特取其地。')
Q('P00527-05', '0 0 0 0 -', 'Integration weak: the south lost to the Amhara lords; Yekuno Amlak\'s seizure (1270) ends the phase.',
  '整合为弱：南方失于阿姆哈拉领主；耶库诺·阿姆拉克夺位（1270年）终结本阶段。')
Q('P00516-09', '- 0 0 - 0', 'Order and Succession weak: Andrei and Dmitry fought for the throne with Tatar armies (1281–1293), Dudenev\'s raid laying waste fourteen towns.',
  '秩序与更替为弱：安德烈与德米特里引鞑靼军争位（1281—1293年），杜坚涅夫之袭毁十四城。')
Q('P00520-09', '0 0 0 0 0', 'Tests ordinary on balance: princes put to death at the Horde (1270, 1308) were followed by their heirs; Kolomna lost to Moscow is Military.',
  '五项大体一般：王公于金帐被处死（1270、1308年）后由其继承人接位；失科洛姆纳于莫斯科属军事。')
Q('P00553-02', '0 0 0 0 +', "Integration: Galicia and Volhynia reunited after Yaroslav (1245); the royal title and papal diplomacy are labels: one strong test.",
  '整合：雅罗斯拉夫之战（1245年）后加利奇与沃伦重归一统；王号与教廷外交属标签：仅一项为强。')
Q('P00584-04', '0 0 0 0 +', "Integration: Mindaugas united the Lithuanian lands; the war with his nephews (1249–1251) and the crown are not tests: one strong test.",
  '整合：明道加斯统一立陶宛诸地；与诸侄之战（1249—1251年）及王冠不属检验：仅一项为强。')
Q('P02008-02', '0 + 0 0 0', 'Administration: commanderies and advocacies under the master; the Curonian and Semigallian risings after Durbe (1260): one strong test.',
  '行政：团长之下设辖区与司法区；杜尔贝之战（1260年）后库尔兰与瑟米加利亚起事：仅一项为强。')
Q('P00513-07', '- 0 0 - -', 'Order, Succession and Integration weak: rival caliphs at war (1227–1236) and Tunis, Tlemcen and al-Andalus broken away.',
  '秩序、更替与整合皆弱：对立哈里发交战（1227—1236年），突尼斯、特莱姆森与安达卢斯分离。')
Q('P00581-06', '0 0 0 0 0', "Tests ordinary on balance: a founder's long reign over the Zayyanid tribes; his long reign is a label, not a test.",
  '五项大体一般：开国君主长期统领扎亚尼部众；在位之久属标签，非检验。')
Q('P00562-17', '+ + 0 0 0', "Order: the Mewatis and the Doab bandits crushed; Administration: barid news-writers and the army muster office; Tughril's revolt put down.",
  '秩序：剿灭梅瓦特人与河间盗匪；行政：驿报官与军籍司；平定图格里勒之叛。')
Q('P00562-16', '0 0 0 - 0', 'Succession weak: the Forty made and unmade Raziya, Bahram and Mas\'ud (1236–1246); Balban kept order under Nasir al-Din Mahmud.',
  '更替为弱：四十贵族废立拉齐娅、巴赫拉姆与马苏德（1236—1246年）；此后巴尔班维持秩序。')
Q('P00333-11', '0 0 + 0 0', 'Law: the Fuero General of Navarre compiled; binding the king by oath is not a test (G8.1): one strong test.',
  '法令：编成《纳瓦拉通用法》；以誓约约束国王不属检验（G8.1）：仅一项为强。')
Q('P00609-04', '0 + 0 0 0', "Administration: Charles I's registers, justiciars and royal revenue; Conradin's invasion (1268) defeated: one strong test.",
  '行政：查理一世之档册、政法官与王室岁入；击退康拉丁之入侵（1268年）：仅一项为强。')
Q('P00702-08', '0 + + 0 0', "Administration: castellanies with yearly accounts; Law: Peter II's statutes; the other tests ordinary.",
  '行政：各堡区按年报账；法令：彼得二世之法令；余项一般。')
Q('P02171-02', '0 0 0 0 0', 'Tests ordinary on balance: a short phase opened by a faqih\'s coup (G8.1); nothing inside it recorded.',
  '五项大体一般：短阶段，由法学家之政变开启（G8.1）；其间未见记载。')
Q('P02171-03', '- 0 0 0 -', 'Order and Integration weak: Orihuela and Lorca in revolt against Zayyan in Murcia.',
  '秩序与整合为弱：奥里韦拉与洛尔卡反叛穆尔西亚之扎扬。')
Q('P00327-13', '0 0 0 + -', 'Succession: two long reigns without war; Integration weak: Champa freed (1220) and the upper Chao Phraya lost to Sukhothai.',
  '更替：两朝长治而无战事；整合为弱：占婆独立（1220年），湄南河上游失于素可泰。')
Q('P00572-01', '0 + + 0 0', 'Administration: land registers (1242) and examinations (1232, 1247); Law: the laws revised (1230); the other tests ordinary.',
  '行政：田籍（1242年）与科举（1232、1247年）；法令：修订律令（1230年）；余项一般。')
Q('P00618-03', '0 0 0 0 0', "Tests ordinary on balance: Mangrai's rule over the new müang; strong rule is a label, not a test.",
  '五项大体一般：孟莱统治新建诸孟；强人统治属标签，非检验。')
Q('P00577-01', '0 + 0 0 0', "Administration: a centralised fisc with walis in every city and the revenue registers of al-Muzaffar: one strong test.",
  '行政：中央财库，诸城设总督，并有穆扎法尔之税册：仅一项为强。')
Q('P00598-04', '0 + 0 0 0', "Administration: the Juvayni brothers' diwan and Persian viziers; the yasa and the khan's title are labels: one strong test.",
  '行政：志费尼兄弟主持迪万与波斯维齐尔；札撒与汗号属标签：仅一项为强。')
Q('P00598-05', '- - 0 - 0', "Order, Administration and Succession weak: four khans in thirteen years, two murdered, and Gaykhatu's failed paper money (1294).",
  '秩序、行政与更替皆弱：十三年四汗，二人遇害，乞合都纸币之败（1294年）。')
Q('P01945-05', '- 0 0 - 0', 'Order and Succession weak: rival imams divided the community and fought each other.',
  '秩序与更替为弱：对立伊玛目分裂教众，彼此交战。')
Q('P00341-03', '- 0 0 - -', 'Order, Succession and Integration weak: the interregnum, Balliol set up and deposed by Edward I, and the south under English occupation.',
  '秩序、更替与整合皆弱：王位空缺，巴利奥尔由爱德华一世立而复废，南部为英格兰占领。')
Q('P00341-11', '+ 0 0 + +', 'Order: peace inside the realm; Succession: 1214 and 1249 without contest; Integration: Argyll, Galloway and the Western Isles (1266) joined.',
  '秩序：太平；更替：1214、1249年继位无争；整合：并阿盖尔、加洛韦与西部群岛（1266年）。')
Q('P00510-05', '- 0 0 - -', 'Order, Succession and Integration weak: succession wars of the O\'Briens and Thomond granted to Thomas de Clare (1276).',
  '秩序、更替与整合皆弱：奥布赖恩家族争位，托蒙德封予托马斯·德·克莱尔（1276年）。')
Q('P02084-05', '0 + 0 0 0', 'Administration: the seneschal, bastides and the Gascon Rolls; the French occupations of 1294 and 1324 are wars: one strong test.',
  '行政：总管、新城与加斯科涅卷档；1294与1324年法国占领属战事：仅一项为强。')
Q('P02085-05', '0 + 0 0 0', "Administration: ducal officers and accounts from Peter Mauclerc on; the written custom came only about 1320: one strong test.",
  '行政：自彼得·莫克莱尔起之公爵官员与账簿；成文习惯法约1320年方出：仅一项为强。')
Q('P02090-05', '0 + + 0 0', 'Administration: the county\'s chancery kept beside royal officials; Law: the Grands Jours of Troyes; the other tests ordinary.',
  '行政：伯国文书院与王室官员并存；法令：特鲁瓦大审日；余项一般。')
Q('P00582-05', '0 0 0 0 +', "Integration: twelve kingdoms joined under one mansa; Khalifa's killing and Sakura's seizure (c. 1285) end the phase: one strong test.",
  '整合：十二王国合于一位曼萨；哈里发被杀与萨库拉夺位（约1285年）终结本阶段：仅一项为强。')
Q('P00199-09', '0 0 0 0 -', "Limited evidence; Integration weak: the plains lost to the colonists; the kingship poorly recorded.",
  '证据有限；整合为弱：平原失于殖民者；王统记载稀少。')
Q('P00458-04', '0 0 0 - 0', 'Succession weak: contested regencies for Benedetta and her heirs under Pisan pressure; the siege of Santa Igia (1258) ends the phase.',
  '更替为弱：贝内代塔及其继承人之摄政屡有争夺，受比萨压制；圣伊加之围（1258年）终结本阶段。')
# C lines that name a weakness, read on the tests
Q('P00574-06', '0 0 0 - 0', 'Succession weak: Alghu, Mubarak Shah and Baraq made and unmade amid the Toluid war (1260–1266).',
  '更替为弱：拖雷系内战中阿鲁忽、木八剌沙与八剌相继废立（1260—1266年）。')
Q('P00516-07', '0 0 0 - 0', 'Succession weak: Konstantin and Yuri fought for the throne to Lipitsa (1216); peace under Yuri II after 1218.',
  '更替为弱：康斯坦丁与尤里争位至利皮察之战（1216年）；1218年后尤里二世治下太平。')
Q('P00584-05', '0 0 0 - 0', 'Succession weak: Treniota and Vaišvilkas killed in turn (1264, 1267) before Traidenis held the throne.',
  '更替为弱：特列尼奥塔与瓦伊什维尔卡斯相继被杀（1264、1267年），后特赖德尼斯据位。')
Q('P02009-02', '- 0 0 0 0', 'Order weak: war with the Livonian Order from 1297 and the archbishop captured (1269): total −1.',
  '秩序为弱：自1297年与利沃尼亚骑士团交战，大主教被俘（1269年）：合计−1。')
Q('P00602-07', '0 0 0 - 0', "Succession weak: Yagbe'u Seyon's five sons each reigned a year in turn; a roving court.",
  '更替为弱：雅格贝乌·锡永之五子轮流各在位一年；朝廷巡行无定所。')
Q('P00521-04', '0 0 0 - 0', 'Succession weak: Manfred took the crown from the absent Conradin (1258); Benevento (1266) ends the phase.',
  '更替为弱：曼弗雷德夺远在异地之康拉丁之王冠（1258年）；贝内文托之战（1266年）终结本阶段。')
Q('P00609-05', '0 0 0 0 -', 'Integration weak: Sicily lost and Calabria raided; the captive Charles II ruled through regents (1284–1288).',
  '整合为弱：失西西里，卡拉布里亚遭袭；被俘之查理二世经摄政施治（1284—1288年）。')
Q('P00570-01', '0 0 0 - 0', 'Succession weak: Ken Arok, Anusapati and Tohjaya killed in turn (Pararaton).',
  '更替为弱：肯·阿罗、阿努萨帕蒂与托查亚相继被杀（《诸王志》）。')
Q('P00570-02', '0 0 0 0 0', "Tests ordinary on balance: Kertanegara's rule; Jayakatwang's revolt (1292) ends the phase.",
  '五项大体一般：格尔达纳卡拉之统治；查耶卡旺之叛（1292年）终结本阶段。')
Q('P02080-01', '0 0 0 - 0', 'Succession weak: kingship contested within the Ó Domhnaill kin and kings often killed.',
  '更替为弱：奥唐奈族内争夺王位，国王屡遭杀害。')
Q('P02082-09', '0 0 0 - 0', 'Succession weak: kingship contested within the royal kin and kings often killed; the Cantreds held of the crown.',
  '更替为弱：王族内争夺王位，国王屡遭杀害；诸坎特雷德领自王室。')

SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z, k='size': ('C', e, z, 'D10', k)
T31 = lambda e, z, k='g31': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='most': ('C', e, z, 'D10', k)
CASTLE = T31('Stone castles are fortresses, counted under Military (G3.1): the ordinary toolkit of its age.', '石堡属要塞，计入军事（G3.1）：当世通行技术。')
ANDR = ('C', ANDT[1], ANDT[2], 'D10', 'adopt')
REST_CELLS = {
 'P00601-01': {'cult': ('B', "The first Muslim court of the islands, with Malikussaleh's Arabic tombstone (1297).", '诸岛首个穆斯林宫廷，有马利克·萨利赫之阿拉伯文墓碑（1297年）。', 'D10', 'reg')},
 'P01523-01': {'soc': ('D', 'Coastal people forced to evacuate and ten thousand captured at Jindo (1271).', '沿岸居民被迫迁徙，珍岛被俘者万人（1271年）。', 'D10', 'lab')},
 'P00367-09': {'tech': CASTLE},
 'P00575-04': {'tech': T31('Brick castles are Military and Kulm-law towns Governance (G3.1): the ordinary toolkit of its age.', '砖堡属军事，库尔姆法城镇属治理（G3.1）：当世通行技术。')},
 'P02008-02': {'tech': CASTLE},
 'P02188-02': {'tech': T31('Chlemoutsi and Mystras are fortresses, counted under Military (G3.1): the ordinary toolkit of its age.', '克莱蒙齐与米斯特拉斯属要塞，计入军事（G3.1）：当世通行技术。')},
 'P00702-08': {'tech': T31("Master James's castles are fortresses, counted under Military (G3.1): the ordinary toolkit of its age.", '詹姆斯师傅所筑城堡属要塞，计入军事（G3.1）：当世通行技术。')},
 'P02171-01': {'tech': ANDR},
 'P00580-04': {'tech': ANDR},
 'P00327-13': {'tech': T31("Angkor's waterworks were inherited and kept up (G3.1): the ordinary toolkit of its age.", '吴哥水利承自前代而维护之（G3.1）：当世通行技术。', 'adopt')},
 'P00344-03': {'tech': T31('Inherited temple building and irrigation (G3.1): the ordinary toolkit of its age.', '承袭之神庙营建与灌溉（G3.1）：当世通行技术。', 'adopt')},
 'P00527-05': {'tech': T31('Rock-hewn churches are monuments and an older Ethiopian technique (G3.1): the ordinary toolkit of its age.', '岩凿教堂属纪念建筑，且为埃塞俄比亚旧有之技（G3.1）：当世通行技术。'),
               'cult': ('C', "Lalibela's churches belong to the phase that made them (G4.2); none of this phase's own is named.", '拉利贝拉诸教堂归于其营建之阶段（G4.2）；本期未见自身之作。', 'D10', 'g42')},
 'P02413-02': {'tech': T31('Arsenical-copper smelting carried on from Middle Sicán and pyramids are Culture (G3.1): the ordinary toolkit of its age.', '砷铜冶炼承自中期西坎，金字塔属文化（G3.1）：当世通行技术。', 'adopt')},
 'P01711-02': {'cult': ('C', "The Hammira Mahakavya was written about 1400 (G4.2); the Balvan inscription is an ordinary record.", '《哈米拉大诗》约作于1400年（G4.2）；巴尔万铭文属一般记录。', 'D10', 'g42')},
 'P02009-02': {'cult': ('C', "The metropolitan see is the Church's (G3); no work of the archbishops' own recorded.", '都主教区属教会（G3）；未见大主教自身之作。', 'D10', 'g3')},
 'P01710-02': {'mil': MILC('Held Jalor against Delhi until 1311: a fortress defended, the C row.', '守贾洛尔以抗德里至1311年：守城自保，属C档。', 'row')},
 'P01711-01': {'mil': MILC('Held Ranthambore against Delhi in 1248 and 1253: a fortress defended, the C row.', '1248与1253年守伦滕波尔以抗德里：守城自保，属C档。', 'row')},
 'P01713-01': {'mil': MILC('Held Narwar against the Delhi armies: a fortress defended, the C row.', '守纳尔瓦尔以抗德里之军：守城自保，属C档。', 'row')},
 'P00532-01': {'mil': MILC('No standing force, but no raid on the islands recorded: the D row needs repeated overrunning (§4.2 D).', '无常备军，然未见诸岛遭袭之记载：D档须屡遭侵夺（§4.2 D）。', 'noD')},
 'P00458-04': {'mil': MILC("Santa Igia's destruction (1258) ended the judicate (G4.1); before it Pisan interference, not conquest.", '圣伊加之毁（1258年）终结此法官国（G4.1）；此前为比萨干预，非征服。')},
 'P00521-04': {'mil': MILC('Benevento (1266) ended the phase (G4.1); Manfred held the kingdom against the pope before it.', '贝内文托之战（1266年）终结本阶段（G4.1）；此前曼弗雷德拒教宗而守其国。')},
 'P00605-01': {'mil': MILC("Aragon's seizure of the islands (1285) came at the end (G4.1); a vassal before it.", '阿拉贡夺取诸岛（1285年）在阶段末（G4.1）；此前为附庸。')},
 'P00496-03': {'mil': MILC('The surrender to the Mongols (1256) came at the end (G4.1); the castles held for most of the phase.', '向蒙古投降（1256年）在阶段末（G4.1）；诸堡于多数年份坚守。')},
 'P00520-09': {'econ': ECC('Old Ryazan was not rebuilt, but the principality farmed and traded from Pereyaslavl: no lasting breakdown (G2).', '旧梁赞未重建，然公国以佩列亚斯拉夫尔为中心农商如常：未见持久崩坏（G2）。')},
 'P00344-07': {'econ': ECC('Lower Burma lost is Military and revenue in religious hands Governance; no breakdown of farming recorded.', '失下缅甸属军事，岁入归于寺院属治理；未见农业崩坏。')},
 'P00199-09': {'econ': ECC('A hill-country economy after the plains were lost: small is not broken (G2).', '失平原后之山地经济：狭小不等于崩坏（G2）。')},
 'P02082-09': {'econ': ECC("The King's Cantreds held of the crown for rent: small is not broken (G2).", '诸坎特雷德领自王室而纳租：狭小不等于崩坏（G2）。')},
 'P00516-07': {'econ': ('C', 'Volga trade through Nizhny Novgorod (1221) and with the Bulgars beside farming: ordinary; prosperity is a label.', '经下诺夫哥罗德（1221年）及与保加尔人之伏尔加贸易兼以农耕：一般；繁荣属标签。', 'D10', 'lab')},
 'P00568-04': {'econ': ('B', "Gold and ivory sent down the Limpopo to Sofala and the coast towns, glass beads in return: the region's leader.", '黄金与象牙沿林波波河输往索法拉与沿海城镇，换回玻璃珠：该区域之首。', 'D10', 'lead'),
               'soc': SOCC('A divide between the hill elite and the commoners below is stratification, not famine or bondage (G9).', '山上精英与山下平民之分属阶层，非饥荒或人身依附（G9）。', 'rep')},
 'P02087-06': {'soc': SOCC('The Inquisition (1233) is repression; the war damage is not a death toll of about a tenth (G9, G9.2).', '宗教裁判所（1233年）属镇压；战争破坏未达约十分之一人口死亡（G9、G9.2）。', 'rep')},
 'P00559-02': {'soc': SOCC('Latin rule over Greek subjects is not a livelihood fact; no famine or toll of about a tenth recorded (G9).', '拉丁人统治希腊臣民非生计事实；未见饥荒或约十分之一人口死亡（G9）。', 'other')},
 'P00369-05': {'mil': MILC("Ifat's conquest (1285) came at the end (G4.1); before it the sultans fought each other.", '伊法特之征服（1285年）在阶段末（G4.1）；此前诸苏丹自相攻战。'),
               'soc': SOCC('The drought of 1272 killed many of the nobles; no famine of the people or toll of about a tenth recorded (G9.2).', '1272年旱灾致众多贵族死亡；未见民众饥荒或约十分之一人口死亡（G9.2）。')},
 'P00556-02': {'soc': ('C', "The 1255 earthquake killed about a third of the valley's people in the phase's last years (G4.1); none recorded before.", '1255年地震致谷地约三分之一人口死亡，在阶段末年（G4.1）；此前未见。', 'D10', 'most')},
 'P01390-03': {'tech': ('C', 'Swords and bows of the Nair militia: the ordinary toolkit of its age (matchlocks came only later).', '奈尔民兵之刀与弓：当世通行技术（火绳枪为后世之物）。', 'D10', 'fact')},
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

# This part of E05 = phases with their mid-year from 1225 up to, not including, 1300
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 1225 <= (int(p["start"]) + int(p["end"])) / 2 < 1300
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1'))
assert len(SCOPE) == 277, len(SCOPE)
assert len(FIRST) == 91, len(FIRST)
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

