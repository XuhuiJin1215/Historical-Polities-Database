"""S404 — Stage M1d-3: re-grade of the phases with their mid-year from 800 up to, not including, 920 (ladder era
E04, third session) under rubric v4.1.

Scope (roadmap Stage M1, M1d; S401 D0-D4 a). 253 phases have their mid-year from 800 to 919: one is already on 4.1
(Mutal 810-869, S403) and one is anchor 10 (the Abbasids 809-861), read as a rung but not touched (S401 D3 a); 251
rows are rewritten. First set, all six dimensions read: 58 phases (S401 list less anchor 10), one of them a ladder rung
(the Rashtrakutas 814-939). The other 193 follow by rule. Every touched row records rubric 4.1 and a note naming the
session, the Governance tests and the G8.3 result, each changed or re-worded cell with its decision and reason, and the
source keys (Xuhui's standing instruction, S379).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S404-M1d3-800-919.md):
  D1  Military, the A test: A kept for Bulgaria under Simeon (Achelous, Serbia held); A->B for one of several rivals
      or first among neighbours (Byzantium 867-963 on most of its years, Wessex (2), the Pratiharas, the Palas,
      the Aghlabids, the Abbasids 892-908, Ya'qub the Saffarid, the Tulunids 878-905); B->C for one victory or a
      defence.
  D2  Economy: Byzantium 820-867 and Tang 835-875 B->A (G1 at every grade); the Rashtrakutas, the Aghlabids 800-827
      and Sijilmasa A->B; B->C where no fact is above the ordinary; D->C for the Welsh kingdoms (G5).
  D3  Culture: A kept for Byzantium (2), Francia 800-843, Bulgaria under Simeon (Cyrillic), the Abbasids 861-908 and
      the Palas 774-845; A->B for one scholar, court, monument or a regional centre; B->C for received forms and
      stock lines.
  D4  Technology: A kept for Tang 835-875 and the Abbasids 861-870; A->B for the Abbasids 870-908; B->C for
      monuments, military works and received or inherited techniques.
  D5  Governance, first set: every line in the five-test form, grade by G8.3.
  D6  Social welfare: B needs a livelihood fact (G9.3); the Uyghurs D->C (the disaster came at the end).
  D7  The Rashtrakuta rung (814-939): Economy and Culture A->B to the ladder; Social welfare C (G9.3), differing.
  D8  Long phases (S401 D4): Alodia 580-1220, Wari 600-1000 and Srivijaya 835-990 kept whole (no datable turning
      point); "Long phase:" notes added for Haripunjaya, Wari and Tiwanaku.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (193 phases): Governance on the five tests where not C; Social welfare D without famine or a
      death toll of about a tenth -> C; Economy D without a breakdown -> C; rows record rubric 4.1.
  D11 Versions and what waits (documents only).
Run from the repo root:  python changes/S404_M1d3_800_919.py   then  python scripts/validate.py
"""

import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S404'
PART = 'M1d-3'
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

# ================================================================ FIRST SET (58 phases; anchor 10 left, S401 D3 a)
MAYG = ('Limited evidence; no test can be read (G5): its court is known only from royal inscriptions.', '证据有限；五项无从判读（G5）：本廷仅见于王室铭文。')
MT = ('C', *MAYT, 'D4', 'lab'); MC = ('C', *MAYC, 'D3', 'lab')
LONGSET = {'P00248-05', 'P02410-01', 'P00290-05'}   # S401 D4 split candidates, kept whole (D8 a)
NOEVE = ('C', 'Limited evidence; farming and herding with no sign of breakdown.', '证据有限；农牧为生，未见崩坏之迹。', 'D2', 'def')
INDE = lambda e, z: ('C', e, z, 'D2', 'row')
# ---- Byzantium, Bulgaria, Moravia
P('P00176-15', '0 + + 0 0',
  'Administration: themes and salaried officials under the logothetes; Law: Roman law in working courts; Succession ordinary: coups at both ends only.',
  '行政：军区制与诸部长官下之受俸官吏；法令：罗马法与运作之法庭；更替一般：政变仅在首尾。', {
  'econ': ('A', "The solidus and Constantinople's trade, the gold reserve kept intact through 842-856: with Baghdad and Chang'an the leading economies.", '索利都斯金币与君士坦丁堡之商贸，842至856年金储未减：与巴格达、长安并为领先经济。', 'D2', 'g1all'),
  'cult': ('A', "Photios, Leo the Mathematician and Cyril and Methodius's Slavonic mission (863): with Baghdad the centres of learning west of China.", '佛提乌、数学家利奥与西里尔、美多德之斯拉夫传教（863年）：与巴格达并为中国以西之学术中心。', 'D3', 'cmp'),
  'tech': ('B', "Leo the Mathematician's beacon telegraph from Cilicia to the capital: one invention, no lasting lead.", '数学家利奥自奇里乞亚至都城之烽火电报：一项发明，无持久领先。', 'D4', 'one'),
  'soc': ('B', "Constantinople's hospitals (xenones) and the Orphanotropheion; outside the capital no relief is recorded.", '君士坦丁堡之医院与孤儿院；都城以外未见赈济记载。', 'D6', 'lab')}, srcs=('theodora_reserve',))
P('P00176-16', '+ + + 0 +',
  'Order: no civil war; Administration: the Kletorologion (899) and tax registers; Law: the Basilika; Integration: themes from Italy to Chaldia.',
  '秩序：无内战；行政：官阶录（899年）与税册；法令：《巴西尔法典》；整合：自意大利至卡尔迪亚之军区。', {
  'econ': ('A', 'Constantinople and the guilds of the Book of the Eparch: with Baghdad and Córdoba the great markets west of China.', '君士坦丁堡与《市政官书》之行会：与巴格达、科尔多瓦并为中国以西之大市场。', 'D2', 'cmp'),
  'mil': ('B', 'Beaten at Achelous (917), Thessalonica sacked (904); the gains of Melitene (934) and Crete (961) came after 926.', '败于阿赫洛奥斯（917年），失塞萨洛尼基（904年）；梅利泰内与克里特之获皆在926年后。', 'D1', 'most'),
  'cult': ('A', 'Photios, Constantine VII and the conversion of Bulgaria and Serbia: with Baghdad and Córdoba a world centre of letters.', '佛提乌、君士坦丁七世与保加利亚、塞尔维亚之皈依：与巴格达、科尔多瓦并为世界文教中心。', 'D3', 'cmp'),
  'tech': ('C', 'Greek fire was inherited (672) and is Military; the Magnaura automata one court display (G3.1).', '希腊火承自672年且属军事；马格瑙拉宫之自动装置仅为一廷之陈设（G3.1）。', 'D4', 'g31'),
  'soc': ('B', "Romanos I's laws for the smallholders (922, 934) after the famine of 927-928; relief reached the core only.", '罗曼努斯一世于927至928年饥荒后颁保护小农之法（922、934年）；赈济仅及核心区。', 'D6', 'lab')})
P('P00293-06', '0 0 0 0 0', "Tests ordinary on balance: Simeon's court and the patriarchate (927); komites over the provinces; no test reads strong.", '五项大体一般：西美昂之廷与牧首区（927年）；诸省置伯爵；无一项可判为强。', {
  'econ': ('C', "Preslav's crafts and the fight over the Thessalonica market (894): an ordinary farming economy.", '普雷斯拉夫之手工业与塞萨洛尼基市场之争（894年）：一般农业经济。', 'D2', 'row'),
  'mil': ('A', 'Beat Byzantium at Achelous (917) and Katasyrtai and held Serbia: with Byzantium and the Abbasids a first power of its years.', '阿赫洛奥斯（917年）与卡塔西尔泰败拜占庭，据有塞尔维亚：与拜占庭、阿拔斯并为当世一流强权。', 'D1', 'cmp'),
  'cult': ('A', 'The Preslav school made Cyrillic (893), taken up by Serbs and Rus\': with Baghdad and Constantinople a centre of letters.', '普雷斯拉夫学派创西里尔字母（893年），为塞尔维亚人与罗斯所用：与巴格达、君士坦丁堡并为文教中心。', 'D3', 'cmp')},
  srcs=('preslav_cyrillic',))
P('P00335-02', '0 0 0 0 0', "Tests ordinary on balance: Svatopluk's rule over conquered tribes and papal recognition (880); no test reads strong.", '五项大体一般：斯瓦托普卢克统辖所征诸部，获教宗承认（880年）；无一项可判为强。', {
  'econ': ('C', 'Rich graves and silver and iron crafts at Mikulčice and Staré Město: an ordinary farming economy.', '米库尔奇采与斯塔雷梅斯托之富墓与银铁工艺：一般农业经济。', 'D2', 'row')})
# ---- Western Europe
P('P00209-06', *AUTO, cells={'econ': NOEVE})
P('P00214-06', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): joint kings known from the Llandaff charters, no disorder recorded.', '证据有限；五项无从判读（G5）：共治诸王仅见于兰达夫特许状，未见动乱记载。', {'econ': NOEVE})
P('P02074-02', '0 0 0 0 0', 'Limited evidence; no test can be read (G5): its kings are known from the Welsh annals only.', '证据有限；五项无从判读（G5）：诸王仅见于威尔士编年史。', {'econ': NOEVE})
P('P00225-09', '0 + + - +',
  'Administration: counts and missi; Law: capitularies; Integration: Ebro to Elbe held; Succession weak: Louis deposed (833), war in 840-843.',
  '行政：伯爵与巡按使；法令：敕令；整合：据埃布罗至易北；更替为弱：路易被废（833年）及其后内战。', {
  'econ': ('B', "The denier and Dorestad's North Sea trade: clearly above the ordinary, below Baghdad and Constantinople.", '德尼尔银币与多雷斯塔德之北海贸易：明显高于一般，逊于巴格达与君士坦丁堡。', 'D2', 'ladE'),
  'cult': ('A', 'Carolingian minuscule and the copied classics, Einhard and Hrabanus, taken up across western Europe: with Baghdad a centre of learning.', '加洛林小写体与所抄古典，艾因哈德与赫拉班，为西欧所用：与巴格达并为学术中心。', 'D3', 'cmp'),
  'tech': ('C', 'Water mills were Roman and the Saint Gall plan one drawing: the ordinary toolkit of its age.', '水磨承自罗马，圣加仑平面图仅一图：当世通行技术。', 'D4', 'adopt')})
P('P00235-08', '0 + 0 0 +', 'Administration: shires under ealdormen; Integration: Kent, Sussex and Essex held as a sub-kingdom for the heir; the other tests ordinary.', '行政：郡与郡长；整合：肯特、萨塞克斯与埃塞克斯为储君之附属王国；余项一般。', {
  'econ': ('C', 'Pennies from the Canterbury and London mints, a coinage received from Mercia: an ordinary farming kingdom.', '坎特伯雷与伦敦铸币所之便士，承自麦西亚：一般农业王国。', 'D2', 'adopt'),
  'mil': ('B', 'Ellendun (825) and Mercia taken (829), then lost; the Vikings fought at Aclea (851): hegemony among its neighbours.', '埃伦登之战（825年），取麦西亚（829年）旋失；阿克莱亚败维京人（851年）：称雄邻近。', 'D1', 'peer')})
P('P00235-09', '0 + + 0 0', "Administration: the Burghal Hidage assessment and the fyrd rota; Law: Alfred's code; Succession ordinary: Æthelwold's revolt (899-902) put down.", '行政：城堡征役册与民军轮番；法令：阿尔弗雷德法典；更替一般：埃塞尔沃尔德之叛（899年起）平定。', {
  'econ': ('C', 'The burhs became markets only slowly and the penny was received: an ordinary farming kingdom.', '城堡渐成市镇，便士承自他处：一般农业王国。', 'D2', 'row'),
  'mil': ('B', 'Edington (878) and the reconquest of the southern Danelaw (910-920): hegemony among its neighbours, no reach beyond Britain.', '埃丁顿之战（878年）与收复丹法区南部（910—920年）：称雄邻近，未及不列颠以外。', 'D1', 'peer'),
  'cult': ('B', "Alfred's translations and the Anglo-Saxon Chronicle: one court's programme, read within England.", '阿尔弗雷德之译著与《盎格鲁-撒克逊编年史》：一廷之业，行于英格兰之内。', 'D3', 'one'),
  'tech': ('C', 'The burh network and the navy are Military (G3.1); the ordinary toolkit of its age.', '城堡网与舰队属军事（G3.1）；当世通行技术。', 'D4', 'g31')})
P('P02089-01', '+ 0 0 0 0', 'Order: Richard the Justiciar kept peace in his counties (McKitterick); the other tests ordinary: one strong test.', '秩序：“司法者”理查使其诸伯领安宁（麦基特里克）；余项一般：仅一项为强。', {
  'mil': ('C', 'Beat the Norse at Chartres (911); otherwise held its own.', '沙特尔败诺斯人（911年）；此外守土而已。', 'D1', 'one'),
  'cult': ('C', 'Cluny (910) was founded by William of Aquitaine: not credited to the duchy (G3).', '克吕尼（910年）为阿基坦之威廉所建：不计入公国（G3）。', 'D3', 'attr')})
P('P02037-01', '0 0 0 - 0', 'Succession weak: heirs disputed the kingship (823); the other tests ordinary.', '更替为弱：继承人争位（823年）；余项一般。')
# ---- North Africa and Nubia
P('P00248-05', '0 0 0 0 0', "Tests ordinary on balance: provincial governors and vassal kings named by al-Aswani; no test reads strong.", '五项大体一般：阿斯瓦尼所记之省长与附庸王；无一项可判为强。', {
  'econ': ('C', 'Farming villages along the Blue and White Nile and some Red Sea trade: an ordinary farming economy.', '青、白尼罗河沿岸之农村，兼有红海贸易：一般农业经济。', 'D2', 'row'),
  'mil': ('C', "Al-Aswani's report of an army larger than Makuria's; no campaign is recorded.", '阿斯瓦尼称其军多于马库里亚；未见战事记载。', 'D1', 'row'),
  'cult': ('C', "Soba's churches 'full of gold' (al-Aswani): one city's churches in the common Nubian forms.", '索巴之教堂“满饰黄金”（阿斯瓦尼）：一城之教堂，循努比亚通行之式。', 'D3', 'one'),
  'soc': ('C', "Ibn Hawqal's and al-Aswani's praise of its plenty is not a livelihood fact (G9.3).", '伊本·豪卡勒与阿斯瓦尼称其富足，非生计事实（G9.3）。', 'D6', 'liv')})
P('P00283-08', '0 0 0 0 0', 'Tests ordinary on balance: George I renegotiated the baqt in Baghdad (836); Nobadia held under its eparch; no test reads strong.', '五项大体一般：乔治一世赴巴格达重订贡约（836年）；诺巴迪亚由总督统辖；无一项可判为强。', {
  'econ': ('C', 'The baqt reduced to every third year, and Nile farming: an ordinary farming economy.', '贡约改为三年一纳，尼罗河农耕：一般农业经济。', 'D2', 'row'),
  'tech': ('C', 'The saqia came from Egypt and the churches are Culture (G3.1).', '水车得自埃及，教堂属文化（G3.1）。', 'D4', 'adopt'),
  'soc': ('C', 'No livelihood fact is recorded: "the kingdom at its height" is a label (G9.3).', '未见生计事实：“国势鼎盛”乃标签（G9.3）。', 'D6', 'liv')})
P('P00320-01', '0 0 + 0 0', "Law: Ibadi qadis and a public treasury; the other tests ordinary: one strong test.", '法令：伊巴德派法官与公库；余项一般：仅一项为强。', {
  'soc': ('C', 'A mixed and tolerant city is not a livelihood fact (G9.3).', '城中诸族杂居相安，非生计事实（G9.3）。', 'D6', 'liv')})
P('P00320-02', '+ 0 0 0 0', "Order: Aflah's fifty years without revolt (Ibn al-Saghir); the other tests ordinary: one strong test.", '秩序：阿夫拉赫五十年无叛（伊本·萨吉尔）；余项一般：仅一项为强。', {
  'econ': ('B', "Tahert's markets at the northern end of the caravan road from the Sudan (Ibn al-Saghir): one city and route.", '塔赫尔特之市当苏丹商路北端（伊本·萨吉尔）：一城一路。', 'D9', 'lab'),
  'cult': ('B', 'Tahert a centre of Ibadi learning, its reach within the Ibadi communities of North Africa and Oman.', '塔赫尔特为伊巴德派学术中心，影响限于北非与阿曼之伊巴德社群。', 'D3', 'peer'),
  'soc': ('C', 'Christians and Kharijite sects living together is not a livelihood fact (G9.3).', '基督徒与哈瓦利吉诸派共处，非生计事实（G9.3）。', 'D6', 'liv')})
P('P00324-02', '0 0 0 0 -', 'Integration weak: appanages under the sons of Idris II at war with one another; the other tests ordinary.', '整合为弱：伊德里斯二世诸子分封而相攻；余项一般。', {
  'cult': ('B', 'The Qarawiyyin mosque founded at Fez (859): one foundation, its fame later.', '菲斯之卡鲁因清真寺创立（859年）：一处建置，声名在后。', 'D3', 'one')})
P('P00325-01', '- 0 0 0 0', 'Order weak: the jund revolts of Imran (809) and Mansur al-Tunbudhi (824-826); the other tests ordinary.', '秩序为弱：伊姆兰（809年）与曼苏尔·通布迪（824—826年）之军叛；余项一般。', {
  'econ': ('B', "Ifriqiya's grain and gold dinars, with the tribute to Baghdad paid: clearly above the ordinary, below Iraq and Egypt.", '伊弗里基亚之谷物与金第纳尔，并向巴格达纳贡：明显高于一般，逊于伊拉克与埃及。', 'D2', 'ladE'),
  'cult': ('C', 'The palace city of al-Abbasiyya: one foundation in the common forms.', '阿拔斯耶宫城：一处营建，循通行之式。', 'D3', 'one')})
P('P00325-02', '0 0 + 0 0', "Law: Sahnun's Maliki court at Kairouan (848-854); the other tests ordinary: one strong test.", '法令：萨赫农于凯鲁万之马立克派法庭（848—854年）；余项一般：仅一项为强。', {
  'econ': ('B', "Ifriqiya's grain and the trade with Sicily: clearly above the ordinary, below Iraq and Egypt.", '伊弗里基亚之谷物与对西西里之贸易：明显高于一般，逊于伊拉克与埃及。', 'D9', 'reg'),
  'mil': ('B', 'Took Palermo (831), Messina (843) and Enna (859) from Byzantium: hegemony in the central Mediterranean, one of several rivals.', '自拜占庭取巴勒莫（831年）、墨西拿（843年）与恩纳（859年）：称雄地中海中部，数强之一。', 'D1', 'peer'),
  'cult': ('B', 'The Great Mosque of Kairouan rebuilt (836, 862): one monument, the model for the mosques of North Africa.', '重建凯鲁万大清真寺（836、862年）：一处名迹，为北非清真寺之范式。', 'D3', 'one'),
  'tech': ('C', 'The Kairouan basins and the ribats used known techniques; the ribats are Military.', '凯鲁万蓄水池与里巴特沿用旧法；里巴特属军事。', 'D4', 'g31'),
  'soc': ('C', 'Prosperity in the towns is not a livelihood fact (G9.3).', '城镇繁荣非生计事实（G9.3）。', 'D6', 'liv')})
P('P00325-03', '0 0 - 0 0', "Law weak: Ibrahim II's killings of officials and his own household; the other tests ordinary.", '法令为弱：易卜拉欣二世滥杀官员与家人；余项一般。', {
  'cult': ('C', 'The palace city of Raqqada (876): one foundation in the common forms.', '拉卡达宫城（876年）：一处营建，循通行之式。', 'D3', 'one'),
  'tech': ('C', 'The Kairouan basins belong to the previous phase (G4.2); no technique of its own.', '凯鲁万蓄水池属前一阶段（G4.2）；未见自身之技术。', 'D4', 'g42')})
P('P00316-02', '- + 0 0 -', "Administration: the diwans and the emir's treasury at Córdoba; Order and Integration weak: the muwallad revolts and Ibn Hafsun's war after 880.", '行政：科尔多瓦之诸部与埃米尔国库；秩序与整合为弱：新穆斯林之叛与880年后伊本·哈夫松之战。', {
  'tech': ('C', 'Irrigation and new crops came from the east and are counted under Economy; coinage is Economy (G3.1).', '灌溉与新作物传自东方，计入经济；铸币属经济（G3.1）。', 'D4', 'adopt'),
  'soc': ('C', 'The martyrs of Córdoba were repression; the revolts left no death toll of about a tenth (G9).', '科尔多瓦殉道者属镇压；诸叛乱未见约十分之一人口死亡（G9）。', 'D6', 'rep')})
P('P02239-03', '0 0 0 - 0', 'Succession weak: the war among the Midrarids (867); the other tests ordinary.', '更替为弱：米德拉尔家族之争位战（867年）；余项一般。', {
  'econ': ('B', 'Sijilmasa, the northern end of the gold road: one city and route, below Cairo and Baghdad.', '西吉尔马萨为黄金之路北端：一城一路，逊于开罗与巴格达。', 'D2', 'one')})
P('P00354-01', '0 + 0 0 0', "Administration: Ibn Tulun took the fiscal offices from the caliph's agent and reformed the revenue; the other tests ordinary.", '行政：伊本·图伦夺哈里发委员之财权，整顿岁入；余项一般。', {
  'mil': ('C', 'Built a slave army and a fleet; no campaign beyond Egypt before 878.', '组建奴隶军与舰队；878年前未出埃及作战。', 'D1', 'row'),
  'tech': ('C', 'Nilometer irrigation, glass and textiles as before in Egypt: the ordinary toolkit of its age.', '尼罗尺灌溉、玻璃与纺织沿袭埃及旧法：当世通行技术。', 'D4', 'adopt')})
P('P00354-04', '0 0 0 - 0', 'Succession weak: Khumarawayh murdered (896) and his sons deposed by the officers; the other tests ordinary.', '更替为弱：胡马拉维被弑（896年），其子为将领所废；余项一般。', {
  'mil': ('B', 'Took Syria and won at al-Tawahin (885): hegemony among its neighbours.', '取叙利亚，塔瓦欣之战获胜（885年）：称雄邻近。', 'D1', 'peer'),
  'cult': ('C', "Khumarawayh's court at al-Qata'i: one court's display.", '胡马拉维于卡塔伊之宫廷：一廷之陈设。', 'D3', 'one'),
  'tech': ('C', 'Nilometer irrigation, glass and textiles as before in Egypt: the ordinary toolkit of its age.', '尼罗尺灌溉、玻璃与纺织沿袭埃及旧法：当世通行技术。', 'D4', 'adopt')})
# ---- West Asia: the Abbasids and the east
P('P00313-07', '- - 0 - -', 'Order, Administration, Succession and Integration weak: four caliphs made and killed by the Turkish guards, the siege of Baghdad (865).', '秩序、行政、更替与整合皆弱：四位哈里发为突厥禁军所立所杀，巴格达被围（865年）。', {
  'econ': ('B', 'Iraq still among the largest economies, though the treasury was empty and the revenues lapsed.', '伊拉克仍居最大经济体之列，然国库空虚，岁入中断。', 'D9', 'lab'),
  'cult': ('A', "Al-Kindi, al-Jahiz and Hunayn's translations in Baghdad: with Constantinople the world's first centre of learning.", '金迪、贾希兹与侯奈因之译述在巴格达：与君士坦丁堡并为世界首要学术中心。', 'D3', 'cmp'),
  'tech': ('A', "Lustre-glazed pottery, paper and the astronomy of Baghdad's scholars: with Tang at the world frontier.", '虹彩釉陶、纸与巴格达学者之天文：与唐并居世界前沿。', 'D4', 'cmp')})
P('P00313-08', '- + 0 0 -', "Administration: al-Muwaffaq's diwans paid an army through a 14-year war; Order and Integration weak: the Zanj in lower Iraq, Egypt and the east lost.", '行政：穆瓦法格之诸部支付十四年战事之军饷；秩序与整合为弱：僧祗据下伊拉克，埃及与东方丧失。', {
  'cult': ('A', 'Al-Tabari, Ibn Qutayba and al-Mubarrad in Baghdad: with Constantinople the world\'s first centre of learning.', '塔巴里、伊本·古太白与穆巴拉德在巴格达：与君士坦丁堡并为世界首要学术中心。', 'D3', 'cmp'),
  'tech': ('B', "Thabit ibn Qurra's mathematics and the lustre ware: science and one craft without a lasting economic lead.", '萨比特·伊本·古赖之数学与虹彩陶：科学与一项工艺，无持久之经济优势。', 'D4', 'row')})
P('P00313-09', '0 + 0 0 0', "Administration: al-Mu'tadid restored the diwans and moved the tax year (895); the other tests ordinary: one strong test.", '行政：穆阿台迪德整顿诸部并改定税年（895年）；余项一般：仅一项为强。', {
  'mil': ('B', "Retook the Jazira, Syria and Egypt (905), but beaten by the Qarmatians: one of several powers.", '收复贾兹拉、叙利亚与埃及（905年），然败于卡尔马特派：数强之一。', 'D1', 'peer'),
  'cult': ('A', 'Al-Tabari and the scholars of Baghdad: with Constantinople the world\'s first centre of learning.', '塔巴里与巴格达诸学者：与君士坦丁堡并为世界首要学术中心。', 'D3', 'cmp'),
  'tech': ('B', "Al-Battani's observations at Raqqa: science without a lasting economic lead; paper was received.", '巴塔尼于拉卡之观测：科学而无持久之经济优势；纸乃承袭。', 'D4', 'row'),
  'soc': ('B', "Baghdad's hospitals, waqfs and water supply: one city's foundations (A test, 3).", '巴格达之医院、瓦克夫与供水：一城之设施（A的检验第3项）。', 'D6', 'one')})
P('P00350-01', *AUTO, cells={
  'econ': ('C', 'Booty and the revenues of conquered Khurasan and Fars: no fact above the ordinary.', '战利品与所征呼罗珊、法尔斯之赋：无高于一般之事实。', 'D2', 'row'),
  'mil': ('B', "Took Herat, Fars and Nishapur, then was beaten by the caliph's army at Dayr al-Aqul (876): one of several powers.", '取赫拉特、法尔斯与内沙布尔，后于代尔阿古勒败于哈里发军（876年）：数强之一。', 'D1', 'peer')})
# ---- South Asia
P('P00314-02', '0 + 0 0 +',
  'Administration: rashtrapatis, vishayapatis and village headmen named in the grants; Integration: Gujarat to the Kaveri held for 125 years.',
  '行政：赐地铭文载国守、县守与村长；整合：自古吉拉特至高韦里河据有一百二十五年。', {
  'econ': ('B', "Sulaiman (851) named the Balhara among four great kings; the Konkan ports' Arab trade: clearly above the ordinary, below Baghdad.", '苏莱曼（851年）列巴拉哈拉为四大王之一，康坎诸港与阿拉伯通商：明显高于一般，逊于巴格达。', 'D2', 'rung'),
  'cult': ('B', "Kavirājamārga, Jinasena's Ādipurāṇa and the Ellora Jain caves: a centre whose reach stayed within India.", '《诗王道》、耆那森那之《初往世书》与埃洛拉耆那石窟：一方中心，影响限于印度。', 'D3', 'rung'),
  'soc': ('C', 'Patronage of learning across faiths is not a livelihood fact (G9.3).', '兼资诸教之学，非生计事实（G9.3）。', 'D6', 'liv')})
P('P00305-02', '0 0 0 0 0', 'Tests ordinary on balance: samantas held land under the king and grants; no test reads strong.', '五项大体一般：诸萨曼塔依王命与赐地领地；无一项可判为强。', {
  'mil': ('B', "Sulaiman's largest cavalry in India; Kannauj held against the Palas and the Arabs, lost to Indra III (916): one of three rivals.", '苏莱曼称其骑兵为印度之冠；守卡瑙季抗波罗与阿拉伯，916年失于因陀罗三世：三强之一。', 'D1', 'peer')})
P('P00312-05', '0 0 0 0 0', 'Tests ordinary on balance: samantas and a copper-plate chancery; no test reads strong.', '五项大体一般：诸萨曼塔与铜版文书；无一项可判为强。', {
  'mil': ('B', 'Dharmapala installed Chakrayudha at Kannauj, but lost to Nagabhata II and the Rashtrakutas: one of three rivals.', '达摩波罗立查克拉尤达于卡瑙季，然败于那伽跋多二世与罗湿陀罗拘陀：三强之一。', 'D1', 'peer'),
  'cult': ('A', 'Vikramaśilā and Somapura founded and the Pāla style carried to Tibet, Nepal and Java: with Baghdad and Chang\'an a centre.', '创超戒寺与苏摩普罗寺，波罗风格传至吐蕃、尼泊尔与爪哇：与巴格达、长安并为中心。', 'D3', 'cmp'),
  'soc': ('C', 'Royal patronage of monasteries and temples is not a livelihood fact (G9.3).', '王室资助寺院神庙，非生计事实（G9.3）。', 'D6', 'liv')})
P('P00312-06', '0 0 0 0 -', 'Integration weak: Harikela and Gauḍa broke away; the other tests ordinary.', '整合为弱：诃利鸡罗与高达分离；余项一般。', {
  'econ': ('C', 'Abbasid coins at Pāla sites: one find; an ordinary farming economy.', '波罗遗址出土阿拔斯钱币：一见而已；一般农业经济。', 'D2', 'row'),
  'cult': ('B', 'The Pāla school of bronzes and stone images at Nālandā and Vikramaśilā, carried to Tibet and Nepal.', '那烂陀与超戒寺之波罗派铜像与石像，传至吐蕃与尼泊尔。', 'D9', 'lab')})
P('P00268-02', '0 0 0 - 0', 'Succession weak: seven kings in a decade after 925, with rival claimants; the other tests ordinary.', '更替为弱：925年后十年七王，诸王位竞争者并起；余项一般。', {
  'econ': INDE('The Godavari and Krishna delta rice and the Komati guilds of Penugonda: an ordinary farming economy.', '戈达瓦里与克里希纳三角洲之稻作与佩努贡达之商会：一般农业经济。'),
  'mil': ('C', "Vijayāditya III's raids and Bhīma I's victories over Krishna II, between defeats: held its own.", '毗阇耶迭多三世之劫掠与毗摩一世胜克里希纳二世，胜负相间：守土而已。', 'D1', 'most'),
  'cult': ('C', "Draksharama and the first Telugu verse inscription (Pāṇḍaraṅga): within the delta only.", '达刹罗摩神庙与最早之泰卢固诗铭（潘达朗伽）：仅及三角洲。', 'D3', 'row')})
P('P00268-05', *AUTO, cells={
  'econ': INDE('The delta rice and coastal trade: an ordinary farming economy.', '三角洲稻作与沿海贸易：一般农业经济。'),
  'mil': ('C', "Vijayāditya II's long war with the Rāṣṭrakūṭas: held its own.", '毗阇耶迭多二世与罗湿陀罗拘陀之长期战争：守土而已。', 'D1', 'row'),
  'cult': ('C', 'The 108 Śiva temples credited to Vijayāditya II: a traditional count in the common forms.', '传为毗阇耶迭多二世所建之一百零八座湿婆庙：传统之数，循通行之式。', 'D3', 'lab')})
P('P01370-07', *AUTO, cells={
  'econ': INDE('Pearls and spices through Korkai and Vizhinjam: an ordinary farming and coastal economy.', '珍珠与香料经科凯与维津扬：一般农业与沿海经济。'),
  'cult': ('C', 'The Velvikudi grant and temples in the common Tamil forms.', '韦尔维库迪铜版与神庙循泰米尔通行之式。', 'D3', 'lab')})
P('P00332-02', *AUTO, cells={
  'mil': ('C', 'Recovered Kabul and held off the Saffarids and Samanids: held its own.', '收复喀布尔，抵御萨法尔与萨曼：守土而已。', 'D1', 'row'),
  'cult': ('C', 'Śaiva temples of the Salt Range in the common north Indian forms.', '盐岭湿婆庙循北印度通行之式。', 'D3', 'lab')})
P('P00349-01', '0 + 0 0 0', 'Administration: new revenue offices staffed by kāyasthas (Kalhana); the other tests ordinary: one strong test.', '行政：新设税务诸司，以书吏任之（卡尔哈纳）；余项一般：仅一项为强。', {
  'cult': ('B', "Ānandavardhana's Dhvanyāloka and the Avantipura temples: one scholar and one court, read across India.", '阿南达伐弹那之《韵光》与阿槃提补罗神庙：一位学者与一廷，传诵于印度。', 'D3', 'one'),
  'tech': ('C', "Suyya's drainage of the valley is counted under Economy (G3.1); otherwise the ordinary toolkit.", '苏耶疏浚河谷之功计入经济（G3.1）；此外为通行技术。', 'D4', 'g31')})
# ---- East Asia
P('P00266-08', '0 + 0 0 -', 'Administration: the salt commission and the two-tax system kept revenue flowing; Integration weak: the Hebei circuits under their own governors.', '行政：盐铁使与两税法维持岁入；整合为弱：河北诸镇自置节度使。', {
  'econ': ('A', 'Southern grain and salt revenue, flying money and the Arab quarters of Yangzhou and Guangzhou: with Abbasid Iraq the largest economies.', '南粮与盐利、飞钱，扬州、广州之蕃坊：与阿拔斯伊拉克并为最大经济体。', 'D2', 'g1all'),
  'tech': ('A', 'The Diamond Sutra (868), the oldest dated print, and the first gunpowder formulae: ahead of Baghdad and Constantinople.', '《金刚经》（868年）为最早纪年印本，及最早之火药配方：领先于巴格达与君士坦丁堡。', 'D4', 'cmp')},
  srcs=('tang_late_trade',))
P('P00265-08', '0 + 0 - 0', 'Administration: the great council and the Dunhuang registers; Succession weak: Ralpacan murdered (838) and Langdarma killed (842).', '行政：大论会议与敦煌户籍；更替为弱：赤祖德赞被弑（838年），朗达玛被杀（842年）。')
P('P00298-03', '0 + 0 0 +', 'Administration: five capitals, fifteen prefectures and sixty-two counties; Integration: the Mohe tribes brought under them by King Seon.', '行政：五京十五府六十二州；整合：宣王收靺鞨诸部入府州。', {
  'econ': ('C', 'Furs, horses and the trade with Japan; "the flourishing land in the east" is praise, not a fact.', '毛皮、马匹与对日贸易；“海东盛国”乃赞语，非事实。', 'D2', 'lab'),
  'mil': ('C', "King Seon's conquest of the northern Mohe (818-830); a century of peace followed until the Khitan (926).", '宣王征服北部靺鞨（818—830年）；此后百年无战，至契丹来攻（926年）。', 'D1', 'most'),
  'cult': ('C', 'Buddhist art and Chinese verse received from Tang and used as others used them.', '佛教艺术与汉诗承自唐，沿用如常。', 'D3', 'adopt')})
P('P00303-04', '0 + + 0 0', "Administration: the kageyushi and kebiishi; Law: the Kōnin kyakushiki (820); the other tests ordinary.", '行政：勘解由使与检非违使；法令：《弘仁格式》（820年）；余项一般。', {
  'cult': ('B', 'Saichō and Kūkai founded Tendai and Shingon and the court wrote Chinese verse: forms of its own, not spread abroad.', '最澄与空海创天台、真言二宗，朝廷作汉诗：自成一体，未传海外。', 'D3', 'peer')})
P('P00303-05', '0 0 + 0 0', 'Law: the Engishiki (927); Administration ordinary: the land allotments ended (902) and governors farmed the taxes.', '法令：《延喜式》（927年）；行政一般：班田停止（902年），国司包税。', {
  'cult': ('B', 'Kana and the Kokin Wakashū (905): a script and poetry of its own, read in Japan only.', '假名与《古今和歌集》（905年）：自有之文字与诗歌，仅行于日本。', 'D3', 'peer')})
P('P00307-05', '0 + 0 0 +', 'Administration: chief ministers, six boards and military registers (Man shu); Integration: the Bai and Yi of Yunnan held for eighty years.', '行政：清平官、六曹与兵籍（《蛮书》）；整合：辖云南白、彝诸族八十年。', {
  'cult': ('C', 'Buddhism and Chinese learning taught by Tang tutors: received forms.', '佛教与汉学由唐师传授：承受之形式。', 'D3', 'adopt'),
  'tech': ('C', 'Weaving and crafts taken with the Chengdu captives (829): received techniques.', '纺织与工艺得自成都俘虏（829年）：承受之技术。', 'D4', 'adopt')})
P('P00307-06', '0 0 0 - 0', 'Succession weak: Longshun murdered (897) and the throne seized by Zheng Maisi (902); the other tests ordinary.', '更替为弱：隆舜被弑（897年），郑买嗣篡位（902年）；余项一般。', {
  'cult': ('C', 'The Chongsheng pagoda belongs to the previous phase (G4.2); esoteric Buddhism as received.', '崇圣寺塔属前一阶段（G4.2）；密教乃承受。', 'D3', 'g42')})
P('P00308-05', '0 0 0 - 0', 'Succession weak: khagans murdered (832) and driven to suicide (839); the other tests ordinary.', '更替为弱：可汗被弑（832年），被迫自尽（839年）；余项一般。', {
  'cult': ('C', 'One trilingual inscription at Karabalgasun; Manichaeism was received.', '哈拉巴拉嘎斯一通三语碑；摩尼教乃承受。', 'D3', 'one'),
  'soc': ('C', 'The famine, epidemic and snows of 839-840 came at the end (G4.1); no death toll is recorded before.', '839至840年之饥荒、疫病与雪灾在末年（G4.1）；此前无死亡记载。', 'D6', 'most')})
P('P00365-03', *AUTO, cells={
  'econ': ('C', 'Tolls on the Hexi road and oasis farming: no fact above the ordinary.', '河西道之过税与绿洲农耕：无高于一般之事实。', 'D2', 'row'),
  'mil': ('C', 'Forced the Jinshan kingdom into subordination (911): one victory.', '迫金山国臣服（911年）：一胜而已。', 'D1', 'one')})
P('P01473-04', *AUTO, cells={
  'cult': ('C', 'Late Khotanese Buddhist texts (Dunhuang): its own script with internal reach.', '晚期于阗文佛典（敦煌）：自有文字，影响限于内部。', 'D3', 'row')})
P('P00378-03', '+ 0 0 0 0', "Order: Huainan pacified after the wars of 887-892; the other tests ordinary: one strong test.", '秩序：887至892年战后淮南安定；余项一般：仅一项为强。')
P('P00380-01', '+ + 0 0 0', 'Order: Sichuan held in peace after 897; Administration: offices staffed by Tang officials who fled to Shu; the other tests ordinary.', '秩序：897年后四川安定；行政：以避乱入蜀之唐官任职；余项一般。', {
  'soc': ('C', 'Order in Sichuan is counted under Governance; no livelihood fact is recorded (G9.3).', '四川之安定计入治理；未见生计事实（G9.3）。', 'D6', 'liv')})
P('P00382-01', '+ 0 0 0 0', 'Order: no revolt after Xu Wan (902); the other tests ordinary: one strong test.', '秩序：徐绾之乱（902年）后无叛；余项一般：仅一项为强。', {
  'cult': ('C', "Hangzhou's temples and literati in the common forms; Wuyue's Buddhist works came under Qian Chu.", '杭州寺院与文士循通行之式；吴越之佛教营建在钱俶时。', 'D3', 'g42')})
# ---- Southeast Asia
P('P00290-04', *AUTO, cells={
  'econ': ('A', 'The strait between India and China under Sailendra kings of Java and Sumatra: with Baghdad and Tang the hubs of sea trade.', '夏连特拉诸王据爪哇与苏门答腊，控印中之间海峡：与巴格达、唐并为海上贸易枢纽。', 'D2', 'cmp'),
  'cult': ('B', 'The Ligor inscription (775) and Buddhist learning; Borobudur is credited to Mataram, where it stands (G3).', '六坤碑（775年）与佛学；婆罗浮屠归于其所在之马打兰（G3）。', 'D3', 'attr'),
  'tech': ('C', 'Shipbuilding and seafaring inherited from the earlier strait trade: the ordinary toolkit.', '造船与航海承自前代海峡贸易：通行技术。', 'D4', 'adopt')})
P('P00290-05', *AUTO, cells={
  'econ': ('A', 'Zabaj of the Arab geographers, the strait between India and China: with Baghdad and Tang then Song the hubs of sea trade.', '阿拉伯地理学家所称之扎巴吉，控印中之间海峡：与巴格达及唐、宋并为海上贸易枢纽。', 'D2', 'cmp'),
  'cult': ('B', "Balaputradewa's monastery at Nālandā (860): one foundation abroad.", '巴拉普特拉德瓦于那烂陀所建之寺（860年）：海外一处建置。', 'D3', 'one'),
  'tech': ('C', 'Shipbuilding and seafaring inherited from the earlier strait trade: the ordinary toolkit.', '造船与航海承自前代海峡贸易：通行技术。', 'D4', 'adopt')})
P('P00306-06', '0 0 0 - 0', 'Succession weak: the disputed kingship of the 880s; the other tests ordinary.', '更替为弱：880年代王位之争；余项一般。', {
  'econ': ('C', 'Wet-rice farming of central Java with markets taxed under the sima charters: no fact above the ordinary.', '中爪哇水稻农耕，市集按免税地铭文纳税：无高于一般之事实。', 'D2', 'row'),
  'cult': ('B', 'Prambanan (856) and the Old Javanese Ramayana: one temple group and one poem, read in Java and Bali.', '普兰巴南（856年）与古爪哇语《罗摩衍那》：一组神庙与一部诗作，行于爪哇与巴厘。', 'D3', 'one'),
  'tech': ('C', 'Monumental stone building is counted under Culture (G3.1).', '巨石营建计入文化（G3.1）。', 'D4', 'g31')})
P('P01592-01', *AUTO, cells={
  'cult': ('B', 'Dvaravati Buddhist sculpture and wheels of the Law, followed by its Mon neighbours: a regional centre.', '堕罗钵底佛像与法轮为孟族邻邦所仿：区域中心。', 'D3', 'peer')})
P('P01593-01', *AUTO, cells={
  'cult': ('C', 'Buddhist art in the Dvaravati tradition, received from the south.', '佛教艺术循堕罗钵底传统，承自南方。', 'D3', 'adopt')})
# ---- The Americas (a region out of contact: Wari and Tiwanaku lead the Andes)
P('P02410-01', *AUTO, cells={
  'tech': ('C', 'Planned centres and early khipus, without iron, wheeled transport or a working script: the whole toolkit weighed.', '规划城镇与早期结绳，然无铁器、轮运与成熟文字：通盘衡量。', 'D4', 'world')})
P('P02411-01', *AUTO, cells={
  'cult': ('B', 'The Gateway of the Sun and the Staff God carried across the southern Andes: first of a region out of contact.', '太阳门与持杖神图像传遍南安第斯：互不相通区域之首。', 'D3', 'lead'),
  'tech': ('C', 'Raised fields are counted under Economy; stone masonry with copper cramps, without iron, wheels or script.', '台田计入经济；以铜榫砌石，然无铁器、车轮与文字。', 'D4', 'world')})
P('P02439-03', '0 0 0 0 0', MAYG[0], MAYG[1], {'cult': MC, 'tech': MT})

# ================================================================ THE REST, BY RULE (Governance cells other than C)
Q('P00139-04', '- 0 0 - -', "Order, Succession and Integration weak: Kim Heonchang's revolt (822), kings killed in succession fights, the provinces lost after 889.", '秩序、更替与整合皆弱：金宪昌之乱（822年），诸王死于争位，889年后诸州丧失。')
Q('P00242-05', '- 0 0 - 0', 'Order and Succession weak: kings repeatedly deposed or killed (Æthelred I murdered 796), until the Danes took York (867).', '秩序与更替为弱：诸王屡被废杀（埃塞尔雷德一世796年被弑），至丹麦人取约克（867年）。')
Q('P00247-04', '0 0 0 0 0', 'Tests ordinary on balance: Clann Cholmáin held the kingship of Tara in turn with Cenél nEógain; no test reads strong.', '五项大体一般：克兰·乔尔曼与欧根氏轮掌塔拉王位；无一项可判为强。')
Q('P00247-05', '0 0 0 0 0', 'Tests ordinary on balance: Flann Sinna king of Tara for 37 years, a long reign but no test strong.', '五项大体一般：弗兰·辛纳为塔拉王三十七年，在位虽久而无一项为强。')
Q('P00260-06', '0 0 0 - 0', 'Succession weak: the restored prince deposed within three years (900); the other tests ordinary.', '更替为弱：复位之亲王三年内被废（900年）；余项一般。')
Q('P00260-14', '- 0 0 - -', 'Order, Succession and Integration weak: civil war with the rival prince at Salerno, ending in the Divisio (849).', '秩序、更替与整合皆弱：与萨莱诺之对立亲王内战，终于分治（849年）。')
Q('P00266-09', '- - 0 0 -', 'Order, Administration and Integration weak: Huang Chao took Chang\'an (880) and the governors ruled their circuits as their own.', '秩序、行政与整合皆弱：黄巢陷长安（880年），节度使各据其镇。')
Q('P00266-10', '- - 0 0 -', 'Order, Administration and Integration weak: a puppet court under Zhu Quanzhong, who killed the ministers at Baima (905).', '秩序、行政与整合皆弱：朱全忠挟持之傀儡朝廷，白马驿尽杀朝臣（905年）。')
Q('P00280-03', '0 + + 0 0', "Administration: the bek's paid guard and customs at Atil; Law: seven judges for the realm's faiths (al-Mas'udi); the other tests ordinary.", '行政：伯克之受饷禁卫与阿的尔之关税；法令：为境内诸教设七名法官（马苏第）；余项一般。')
Q('P00293-04', '0 + + 0 0', "Administration: Omurtag's central government and komites; Law: Krum's written laws; the other tests ordinary.", '行政：奥穆尔塔格之中央政府与诸伯爵；法令：克鲁姆之成文法；余项一般。')
Q('P00293-05', '0 0 + 0 +', "Law: Boris's Court Law for the People; Integration: Bulgars and Slavs under one church and language; the other tests ordinary.", '法令：鲍里斯之《审判法》；整合：保加尔人与斯拉夫人归于同一教会与语言；余项一般。')
Q('P00317-07', '0 0 0 - -', 'Succession and Integration weak: popes murdered and deposed after 882, the lands held by the Roman nobles; Order ordinary for most years.', '更替与整合为弱：882年后教宗屡被杀废，领地为罗马贵族所据；多数年份秩序一般。')
Q('P00322-02', '- 0 0 - 0', 'Order and Succession weak: dynastic wars, with princes set up in turn by Bulgaria and Byzantium.', '秩序与更替为弱：王族内战，诸王由保加利亚与拜占庭轮番扶立。')
Q('P00324-05', '0 + 0 0 0', 'Administration: Fez founded as the seat of a court with governors; the other tests ordinary: one strong test.', '行政：建菲斯为王廷所在，置诸总督；余项一般：仅一项为强。')
Q('P00327-01', '0 0 0 0 +', 'Integration: Jayavarman II united the Khmer lands and ended Javanese overlordship (802); the other tests ordinary: one strong test.', '整合：阇耶跋摩二世统一高棉诸地，摆脱爪哇宗主（802年）；余项一般：仅一项为强。')
Q('P00329-01', '0 0 0 0 0', 'Tests ordinary on balance: amirs with dihqan support; the war of Nasr and Ismail (885-888) did not break the state.', '五项大体一般：埃米尔得德赫干支持；纳斯尔与伊斯玛仪之战（885—888年）未致国裂。')
Q('P00335-03', '- 0 0 - -', 'Order, Succession and Integration weak: Mojmír II at war with his brother as the Magyars overran the land.', '秩序、更替与整合皆弱：莫伊米尔二世与其弟交战，马扎尔人蹂躏全境。')
Q('P00345-01', '0 + 0 0 +', 'Administration: Chinese-style offices and the household registers of Dunhuang; Integration: eleven prefectures of Hexi held.', '行政：汉式官制与敦煌户籍；整合：据河西十一州。')
Q('P00345-04', '- 0 0 - 0', 'Order and Succession weak: two coups in four years (892, 894).', '秩序与更替为弱：四年两度政变（892、894年）。')
Q('P00346-04', '0 0 0 - 0', 'Succession weak: a usurping regent and a blinded prince; the other tests ordinary.', '更替为弱：摄政篡位，亲王被刺瞎；余项一般。')
Q('P00350-06', '- 0 0 - -', 'Order, Succession and Integration weak: rival heirs, amirs chosen by the army and the provinces lost to the Samanids.', '秩序、更替与整合皆弱：诸嗣相争，埃米尔由军队拥立，诸省失于萨曼。')
Q('P00352-01', '- 0 0 - 0', 'Order and Succession weak: two seizures of power in five years and an imperial deposition (866).', '秩序与更替为弱：五年两度夺权，并遭皇帝废黜（866年）。')
Q('P00360-05', '0 0 0 0 -', 'Integration weak: the patrimony divided among the branches of the house; the other tests ordinary.', '整合为弱：家产分属诸支；余项一般。')
Q('P00366-04', '- 0 0 - 0', 'Order and Succession weak: five mutinies in twenty years; Yang Zhicheng made himself an emperor\'s robes.', '秩序与更替为弱：二十年五次兵变；杨志诚私制衮服。')
Q('P00378-04', '0 + 0 0 0', "Administration: Song Qiqiu's taxes in silk and grain (921) and Xu Zhigao's land reforms; the other tests ordinary.", '行政：宋齐丘以绢粟代钱纳税（921年）与徐知诰之田制改革；余项一般。')
Q('P00381-01', '0 + 0 0 0', "Administration: Gao Yu's tea and coin policies; the other tests ordinary: one strong test.", '行政：高郁之茶与钱币政策；余项一般：仅一项为强。')
Q('P00384-01', '+ 0 0 0 0', "Order: Wang Shenzhi's reign without revolt; the other tests ordinary: one strong test.", '秩序：王审知在位无叛；余项一般：仅一项为强。')
Q('P00391-04', '0 + 0 0 0', 'Administration: northern literati employed in the offices of Lingnan; the other tests ordinary: one strong test.', '行政：以北方文士任岭南诸职；余项一般：仅一项为强。')
Q('P01597-01', '0 + 0 0 0', 'Administration: Khúc Hạo reorganised the districts and registers (907); the other tests ordinary: one strong test.', '行政：曲颢整顿乡甲与户籍（907年）；余项一般：仅一项为强。')
Q('P01689-01', '0 0 0 0 0', 'Tests ordinary on balance: hereditary emirs at Mansura keeping the caliphal offices; no test reads strong.', '五项大体一般：曼苏拉之世袭埃米尔沿用哈里发官制；无一项可判为强。')
Q('P02028-02', '- 0 0 - 0', 'Order and Succession weak: rival royal lines at war (812-827, 854).', '秩序与更替为弱：王系相争（812—827、854年）。')
Q('P02128-01', '0 + + 0 0', 'Administration: counts and missi under an active king; Law: his capitularies; the other tests ordinary.', '行政：勤政之王治下之伯爵与巡按使；法令：其敕令；余项一般。')
Q('P02128-03', '- 0 0 - -', 'Order, Succession and Integration weak: rival kings and emperors fought over the crown while the march lords ruled their own.', '秩序、更替与整合皆弱：诸王与皇帝争冠，边疆侯各自为政。')
Q('P01508-01', '- - - 0 0', 'Order, Administration and Law weak: lawsuits and offices settled by dice, and war with Qian Liu until the fall (896).', '秩序、行政与法令皆弱：讼事与官职以骰子决之，与钱镠交战至覆亡（896年）。')
Q('P00296-04', '0 0 0 0 0', 'Tests ordinary on balance: a nominal hegemony over the grasslands after 840, with no lasting administration.', '五项大体一般：840年后名义上称霸草原，未建持久之治理。')
Q('P01499-02', '- 0 0 - 0', 'Order and Succession weak: governors made and killed by the Yaya army (Shi Xiancheng, He Quanhao).', '秩序与更替为弱：节度使由牙军立废（史宪诚、何全皞）。')
Q('P01499-03', '- 0 0 - 0', 'Order and Succession weak: three mutinies in eighteen years; the army chose and killed governors.', '秩序与更替为弱：十八年三次兵变；牙军擅立擅杀节度使。')
SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
REST_CELLS = {
 'P00139-04': {'soc': SOCC('Famines are recorded in some years and the risings of 889 came at the end (G4.1); no death toll of about a tenth.', '若干年份有饥荒记载，889年之民变在末期（G4.1）；未见约十分之一人口死亡。')},
 'P00139-10': {'soc': SOCC('Civil war across the provinces, with no death toll or famine recorded.', '诸州内战，未见死亡数字或饥荒记载。')},
 'P00139-11': {'soc': SOCC('War on its borders, with no death toll or famine recorded.', '边境战事，未见死亡数字或饥荒记载。')},
 'P00266-10': {'soc': SOCC('War and dislocation across the north in three years, with no death toll recorded.', '三年间北方战乱流离，未见死亡数字记载。')},
 'P00260-14': {'soc': SOCC('Saracen raids and civil war, with no death toll or famine recorded.', '萨拉森人劫掠与内战，未见死亡数字或饥荒记载。')},
 'P00317-07': {'soc': SOCC('Saracen raids (846) and disorder in Rome, with no death toll or famine recorded.', '萨拉森人劫掠（846年）与罗马动乱，未见死亡数字或饥荒记载。')},
 'P00366-01': {'soc': SOCC("Hoarded coin and tattooed conscripts: repression and exactions, no famine or death toll of about a tenth.", '敛钱与黥面征兵：属镇压与苛敛，未见饥荒或约十分之一人口死亡。', 'rep')},
 'P01503-02': {'soc': SOCC('Harsh laws are repression; the famine came at the end (817), with no death toll recorded.', '严刑属镇压；饥荒在末年（817年），未见死亡数字。', 'rep')},
 'P01506-01': {'soc': SOCC('Merchants preying on the counties and 300 families killed: repression, not deaths of about a tenth.', '商人鱼肉州县，诛三百家：属镇压，非约十分之一人口死亡。', 'rep')},
 'P00379-05': {'soc': SOCC('The murders of Zhaozong (904) and of the court at Baima (905) are repression, not livelihoods.', '弑昭宗（904年）与白马驿之祸（905年）属镇压，非生计。', 'rep')},
 'P01514-01': {'soc': SOCC('Lived by burning and plunder of its neighbours; no famine or death toll of its own people recorded.', '以焚掠邻境为生；未见本境饥荒或死亡记载。'),
               'econ': ('C', 'Limited evidence; a prefecture held by one commander, with no sign of breakdown.', '证据有限；一将据一州，未见崩坏之迹。', 'D10', 'def')},
 'P02129-01': {'soc': SOCC('Frankish devastation and flight to the forts, with no death toll recorded.', '法兰克人蹂躏，民逃入堡垒，未见死亡数字记载。')},
 'P02128-03': {'soc': SOCC('Magyar raids and civil war, with no death toll or famine recorded.', '马扎尔人劫掠与内战，未见死亡数字或饥荒记载。')},
 'P00472-07': {'econ': ('C', 'Herding on five frontier prefectures, with horses and salt traded to the courts: an ordinary pastoral economy.', '边地五州畜牧，以马、盐与朝廷交易：一般游牧经济。', 'D10', 'def')},
 'P01504-01': {'econ': ('C', 'Salt and fish from its coast "suffice of themselves" (Xin Tangshu): an ordinary farming and coastal economy.', '“濒海，有鱼盐利自给”（《新唐书》）：一般农业与沿海经济。', 'D9', 'reg')},
 'P01782-02': {'econ': ('B', 'Caravan trade between the herders of the north and the caliphate through Kath and Gurganj.', '经柯提与玉龙杰赤，往来北方牧人与哈里发国之商队贸易。', 'D9', 'reg')},
 'P01510-01': {'econ': ('C', 'A small circuit that bought peace with silk, with no sign of breakdown.', '小镇以绢求和，未见崩坏之迹。', 'D10', 'def')},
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

# This part of E04 = phases with their mid-year from 800 up to, not including, 920
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 800 <= (int(p['start']) + int(p['end'])) / 2 < 920
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1'))
assert len(SCOPE) == 251, len(SCOPE)
assert len(FIRST) == 58, len(FIRST)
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
    en_parts = [f'{SES} {PART} (rubric {RUBRIC}): ' + ('first set, all six dimensions read against the E04 rungs (Tang 705-755, the Abbasids 809-861, Byzantium 963-1025, the Rashtrakutas 814-939, Francia, Mutal).' if first else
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
