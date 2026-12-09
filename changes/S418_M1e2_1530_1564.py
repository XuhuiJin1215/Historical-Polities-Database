"""S418 — Stage M1e-2: re-grade of the phases with their mid-year from 1530 up to, not including, 1565 (ladder era
E07, second of eight M1e sessions) under rubric v4.3.

Scope (roadmap Stage M1, M1e; S416 D0-D5 a). 170 phases have their mid-year from 1530 to 1564; Joseon 1506-1592
(P00681-11) is already on rubric 4.2 (S414) and anchor 18 (Benin 1504-1606) is left for the M1e close (S416 D2), so 168
rows are rewritten. First set, all six dimensions read: 65 phases (the S416 list without the anchor), three of them
ladder rungs (Portugal 1495-1580, Castile 1516-1598, Tudor England). The other 103 follow by rule. Every touched row
records rubric 4.3 and a note naming the session, the Governance tests and the G8.3 result, each changed or re-worded
cell with its decision and reason, and the source keys (Xuhui's standing instruction, S379). This file keeps the
earlier sessions' rule tables (copied from S417_M1e1_1500_1529.py) and adds its own.

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-04-S418-M1e2-1530-1564.md):
  D1  Military, the A test: A kept for Portugal 1495-1580 (the Indian Ocean navy); S kept for Castile 1516-1598;
      A->B for Sher Shah, Babur and Humayun, Adal, the Saadians, Great Fulo, Kebbi, Koch, Toungoo and the Crimean
      Khanate; B->C where a defence was held, the arms were another's or the height came at the end; D with the patron
      or invader named (the Iranian and Georgian vassals, Wallachia C->D).
  D2  Economy: A kept for Castile, Portugal, Ming 1521-1572, Genoa and the Habsburg Netherlands, each with its
      comparison; A->B for Sher Shah (an innovation, not a leading economy), Vijayanagara and Poland (one export);
      B->C for tribute, booty, labels and one coinage; D->C for small; C->D for the Sur famine of 1555-1556.
  D3  Culture: A kept for Castile, England, Venice, the Safavids under Tahmasp and the Habsburg Netherlands; Ming
      1521-1572 B->A (the large-state rule; the E06 and E07 Ming rungs); A->B for one court, poet, movement or style
      (Portugal, Vijayanagara, Koch, Lan Xang, Poland, Lithuania, Modena, Tuscany).
  D4  Technology: A kept for Portugal (ocean navigation); Ming C->B; B->C for guns, forts, fleets, buildings and
      received crafts; science stays B (Copernicus, Gemma Frisius, Gilbert).
  D5  Governance, first set: every line in the five-test form, grade by G8.3 (Venice, Castile, England A on +4;
      Sher Shah A->B on +3; the Habsburg Netherlands A->B on +3; Ming C->B on +3).
  D6  Social welfare: Castile 1516-1598 C->D (the cocoliztli of 1545-1548 in New Spain, S416 D4; the ladder's C for
      the close); Ming C->B (granaries and examinations); Portugal C (Lisbon 1569 by the capital-only reading);
      the Sur division D kept (famine); Siena 1525-1555 D->C (the siege at the end); Vijayanagara B->C.
  D7  The rungs: Portugal 1495-1580 and Tudor England to the ladder; Castile 1516-1598 to the ladder except
      Social welfare D.
  D8  Long phases: no split; Dagbon and Tio already carry their "Long phase:" notes.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (103 phases).
  D11 Versions: rows record 4.3.
Run from the repo root:  python changes/S418_M1e2_1530_1564.py   then  python scripts/validate.py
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



# ---------------------------------------------------------------- S418 additions (M1e-2, era E07, rubric 4.3)
SES = 'S418'
PART = 'M1e-2'
RUBRIC = '4.3'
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

# ================================================================ FIRST SET (65 phases; anchor 18, Benin, left for the close)
FIRST = {}
# ---- Central and East Africa
P('P00679-05', '0 0 0 - 0', 'Succession weak: Diogo I took the throne in 1545 and the kings of 1561-1568 were killed or contested; the other tests ordinary.',
  '更替为弱：迪奥戈一世于1545年夺位，1561—1568年诸王或被杀或遭争夺；余项一般。', {
  'econ': ('B', "Nzimbu shells, raffia cloth and the trade through Mpinda: first of west-central Africa, far below the era's leaders.", '贝币、酒椰布与经姆平达之贸易：中西非之首，远不及当世领先者。', 'D2', 'lead'),
  'mil': ('C', 'Wars with the Tio held to a draw; the Jaga invasion of 1568 came at the end (G4.1).', '与蒂奥之战未分胜负；1568年雅加入侵在阶段末（G4.1）。', 'D1', 'most'),
  'cult': ('B', "Churches, letters to Lisbon and Rome and a court Catholicism at Mbanza Kongo: one court's, not taken up by other peoples.", '教堂、致里斯本与罗马之书信及姆班扎刚果之宫廷天主教：一廷之事，未为他族所取。', 'D3', 'court'),
  'tech': ('C', 'Portuguese letters were received; raffia weaving and iron in common use (G3.1): the ordinary toolkit of its age.', '葡萄牙文字为传入；酒椰织造与铁器通行（G3.1）：当世通行技术。', 'D4', 'adopt'),
  'soc': ('C', 'Slaves sold through Mpinda; no famine or toll of about a tenth recorded before the Jaga (G9.1, G9.2).', '经姆平达外销奴隶；雅加入侵前未见饥荒或约十分之一之死亡（G9.1、G9.2）。', 'D6', 'fact')})
P('P00420-03', '0 0 0 0 0', "Tests ordinary: Muzaffarid sultans ruled the town in alliance with the Ajuran; alliance and tribute are not tests (G8.1).",
  '五项皆属一般：穆扎法尔诸苏丹与阿朱兰结盟治城；结盟与纳贡非检验（G8.1）。', {
  'econ': ('B', 'Benadir cloth sold to Egypt and Arabia and Gujarati ships at the port: a rich regional trade centre (§4.1 B).', '贝纳迪尔布销往埃及与阿拉伯，古吉拉特船舶云集：富庶之区域商贸中心（§4.1 B）。', 'D2', 'row'),
  'mil': ('C', 'Held its walls against the Portuguese, who bombarded the town (1542) without taking it.', '据城以拒葡萄牙人，后者炮击（1542年）而未能下。', 'D9', 'held'),
  'cult': ('C', 'Coinage is Economy (G3.1); Islamic learning in the common forms of the Benadir towns: no work of note.', '铸币属经济（G3.1）；伊斯兰学问循沿海通行之式：无著名作品。', 'D3', 'g31'),
  'tech': ('C', 'Coral-stone houses are building, counted under Culture (G3.1): the ordinary toolkit of its age.', '珊瑚石屋属建筑，计入文化（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00701-07', '0 0 0 0 0', 'Tests ordinary: Imam Ahmad ruled through the Walashma sultan and held the highlands by garrisons for fourteen years.',
  '五项皆属一般：伊玛目艾哈迈德借瓦拉什玛苏丹治国，以驻军据高原十四年。', {
  'mil': ('B', "Won Shimbra Kure (1529) and overran most of Abyssinia with Ottoman matchlocks; beaten at Wayna Daga (1543): first of the Horn only.", '胜希姆布拉库雷（1529年），以奥斯曼火枪席卷阿比西尼亚；败瓦伊纳达加（1543年）：称雄非洲之角。', 'D1', 'peer'),
  'econ': ('C', 'Plunder and tribute from the highlands are Military (G3.1); Harar and Zeila trade in the ordinary way.', '取自高原之掠夺与贡赋属军事（G3.1）；哈勒尔与泽拉贸易如常。', 'D9', 'conq'),
  'cult': ('B', "Arab Faqih's Futuh al-Habasha, the chronicle of the war: one work (A test, 3).", '阿拉伯法基赫之《阿比西尼亚征服记》，记此战之史书：仅一部作品（A的检验第3项）。', 'D9', 'one'),
  'tech': ('C', 'Matchlocks and cannon from the Ottomans are Military and received (G3.1): the ordinary toolkit of its age.', '得自奥斯曼之火绳枪与火炮属军事，且为传入（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('C', 'Massacres and forced conversions in the occupied lands are recorded without a toll of about a tenth (G9, G9.2).', '占领区有屠杀与强迫改宗之记载，然无约十分之一死亡之计数（G9、G9.2）。', 'D6', 'notoll')})
# ---- North Africa
P('P00767-04', '0 0 0 0 0', 'Tests ordinary: Abdelaziz ruled the Kalâa and the Bibans through tribal assemblies.',
  '五项皆属一般：阿卜杜勒阿齐兹经部落会议治卡拉阿与比班山区。', {
  'econ': ('C', 'Arms workshops are Military (G3.1); hill farming and one fortified town: an ordinary economy (§4.1 C).', '兵器工坊属军事（G3.1）；山地农耕与一座设防城镇：一般经济（§4.1 C）。', 'D2', 'g31'),
  'mil': ('C', 'Beat off Algiers in 1550 and 1553: held its own (§4.2 C).', '于1550与1553年击退阿尔及尔：守土自保（§4.2 C）。', 'D1', 'held'),
  'cult': ('C', 'Crafts brought by Andalusi and Jewish refugees are not a centre of letters or art (G10).', '安达卢斯与犹太难民带来之工艺，非文学艺术之中心（G10）。', 'D3', 'lab'),
  'tech': ('C', 'Firearms and cannon made after Ottoman and Spanish models are Military and received (G3.1).', '仿奥斯曼与西班牙式所造之火器与火炮属军事，且为传入（G3.1）。', 'D4', 'g31')})
P('P00766-05', '0 0 0 - 0', 'Succession weak: the brothers Ahmad al-Araj and Muhammad al-Shaykh shared, then fought over the throne (1540s).',
  '更替为弱：兄弟艾哈迈德·阿拉吉与穆罕默德·谢赫先共治，后于1540年代争位。', {
  'econ': ('B', 'Sugar mills of the Sous exporting to Europe and the Marrakesh caravan trade: one export boom is B at most.', '苏斯糖坊出口欧洲及马拉喀什商队贸易：单一出口繁荣至多为B。', 'D2', 'oneres'),
  'mil': ('B', 'Took Agadir from the Portuguese (1541) and beat the Wattasids: first in north-west Africa, not in the world.', '自葡萄牙人手中夺取阿加迪尔（1541年），击败瓦塔斯王朝：马格里布之首，非世界之首。', 'D1', 'peer'),
  'cult': ('C', 'Marrakesh restored as a capital is a label (G10); no work of the phase of note.', '马拉喀什复为都城属标签（G10）；本期无著名之作。', 'D3', 'lab'),
  'tech': ('C', 'Firearms are Military and sugar mills received (G3.1): the ordinary toolkit of its age.', '火器属军事，糖坊为传入（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('C', "The brothers' war is Governance (G9); no famine or toll of about a tenth recorded.", '兄弟之战属治理（G9）；未见饥荒或约十分之一之死亡。', 'D6', 'rep')})
P('P00578-10', '- 0 0 - -', "Order weak: Kairouan in revolt and Spanish and Ottoman wars; Succession weak: Hasan deposed by his son (1542); Integration weak: Tripoli lost (1551).",
  '秩序为弱：凯鲁万叛，西奥交战；更替为弱：哈桑为子所废（1542年）；整合为弱：失的黎波里。', {
  'mil': ('D', 'Restored by Charles V (1535) and kept by the Spanish garrison of La Goulette (§4.2 D: patron named).', '由查理五世复立（1535年），赖拉古莱特之西班牙驻军存续（§4.2 D：写明庇护者）。', 'D1', 'patron'),
  'soc': ('C', 'The Kairouan revolt is Governance (G9); no famine or toll of about a tenth recorded.', '凯鲁万之乱属治理（G9）；未见饥荒或约十分之一之死亡。', 'D6', 'rep')})
P('P00766-06', '0 0 0 - +', 'Integration: all Morocco under one makhzan from Fez (1549); Succession weak: Muhammad al-Shaykh murdered (1557) and the war of 1576.',
  '整合：自非斯统全摩洛哥（1549年）；更替为弱：谢赫遇刺（1557年），1576年争位之战。', {
  'econ': ('B', 'Sugar exports and the Saharan gold trade: one export boom is B at most (S416 D5).', '蔗糖出口与撒哈拉黄金贸易：单一出口繁荣至多为B（S416 D5）。', 'D2', 'oneres'),
  'mil': ('B', 'Threw back the Ottomans of Algiers (Fez retaken, 1554) and held Tlemcen in check: first in north-west Africa.', '击退阿尔及尔之奥斯曼人（1554年收复非斯），牵制特莱姆森：马格里布之首。', 'D1', 'peer'),
  'cult': ('B', "The Mouassine mosque, the Ben Youssef madrasa rebuilt and the first Saadian tombs: distinctive monuments of its own land.", '穆阿西内清真寺、重建之本·优素福经学院与最初之萨阿德陵墓：本土之独特建筑。', 'D9', 'row'),
  'tech': ('C', 'Firearms are Military and sugar mills received (G3.1): the ordinary toolkit of its age.', '火器属军事，糖坊为传入（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('C', 'Succession murders are Governance (G9); no famine or toll of about a tenth recorded.', '继位之谋杀属治理（G9）；未见饥荒或约十分之一之死亡。', 'D6', 'rep')})
# ---- Southern Africa
P('P00711-08', '0 0 0 0 0', 'Tests ordinary: the Dare council and officers of state are titles (G10); Torwa and Uteve broke away when the phase opened.',
  '五项皆属一般：达雷议会与诸大臣为名号（G10）；托尔瓦与乌特韦于阶段之初已分离。', {
  'econ': ('B', "Gold and ivory sold to the traders of Sofala and the Portuguese: first of the Zambezi plateau, far below the era's leaders.", '向索法拉商人与葡萄牙人出售黄金与象牙：赞比西高原之首，远不及当世领先者。', 'D2', 'lead'),
  'mil': ('C', "Barreto's expedition (1569-1573) failed by disease and the Shona levies: held its own (§4.2 C).", '巴雷托远征（1569—1573年）因疫病与绍纳民兵而败：守土自保（§4.2 C）。', 'D1', 'held'),
  'cult': ('C', 'The mhondoro cult and royal ancestor rites in the common forms of the plateau: no work taken up beyond it.', '姆洪多罗崇拜与王室祖灵祭祀循高原通行之式：未传及外。', 'D3', 'local'),
  'tech': ('C', 'Mortarless walling was received from Great Zimbabwe and is building (G3.1, G4.2): the ordinary toolkit of its age.', '干砌石墙承自大津巴布韦，且属建筑（G3.1、G4.2）：当世通行技术。', 'D4', 'adopt')})
# ---- West Africa
P('P00769-05', '0 0 0 0 0', 'Tests ordinary: the satigi approved by the batu Fuuta; no strength or failure is recorded.',
  '五项皆属一般：萨提吉由富塔议会认可；未见突出之处或失败之记载。', {
  'econ': ('C', 'Tribute from conquered states is Military (G3.1); gold, hides and horses traded in the ordinary way.', '被征服诸国之贡赋属军事（G3.1）；黄金、皮革与马匹之交易如常。', 'D2', 'conq'),
  'mil': ('B', "Conquered Futa Toro and broke Jolof's hold on the valley: hegemony among its neighbours.", '征服富塔托罗，打破乔洛夫对河谷之控制：称雄邻近。', 'D1', 'peer'),
  'soc': ('C', 'No famine or toll of about a tenth recorded; castes and slaves are noted, not graded as such (G9.1).', '未见饥荒或约十分之一之死亡；种姓与奴隶仅作记录，不单独定级（G9.1）。', 'D9', 'lab')})
P('P02264-01', '0 0 0 0 0', "Tests ordinary: Kanta's officers (Kokani, Inname, Galadima) are titles (G10); the realm did not outlast him.",
  '五项皆属一般：坎塔之诸官为名号（G10）；其国未能久于其身。', {
  'econ': ('C', 'Tribute from Hausaland, Yauri and Aïr is Military (G3.1): an ordinary savanna economy.', '豪萨诸邦、尧里与阿伊尔之贡赋属军事（G3.1）：一般草原经济。', 'D2', 'conq'),
  'mil': ('B', 'Beat Songhai (1516) and Bornu and held Hausaland: hegemony among its neighbours.', '击败桑海（1516年）与博尔努，据有豪萨地区：称雄邻近。', 'D1', 'peer'),
  'tech': ('C', 'The walls of Surame and walled towns are Military (G3.1): the ordinary toolkit of its age.', '苏拉梅城墙与诸设防城镇属军事（G3.1）：当世通行技术。', 'D4', 'g31')})
# ---- The Americas
P('P02461-01', '0 0 0 0 0', 'Tests ordinary: a king chosen by the maroons of the palenque held them together for six years.',
  '五项皆属一般：逃奴寨所推之王维系六年。', {
  'econ': ('C', 'Forest farming and raids on the Panama road; small or poor is not a breakdown (G2).', '林中农耕与劫掠巴拿马道路；狭小贫瘠不等于崩坏（G2）。', 'D2', 'size'),
  'tech': ('C', 'Limited evidence; iron tools and arms taken from the Spaniards: nothing places it below the ordinary (G5).', '证据有限；取自西班牙人之铁器与兵器：无从判其低于一般（G5）。', 'D4', 'def'),
  'soc': ('C', 'Escape from slavery is a political fact; no famine or toll of about a tenth recorded (G9).', '逃离奴役属政治事实；未见饥荒或约十分之一之死亡（G9）。', 'D9', 'lab')})
P('P00715-03', '- 0 0 - -', "Order, Succession and Integration weak: Huáscar and Atahualpa fought a civil war (1529-1532) and the north and south split.",
  '秩序、更替与整合为弱：瓦斯卡尔与阿塔瓦尔帕内战（1529—1532年），南北分裂。', {
  'econ': ('C', 'The storehouses and roads of the earlier reigns, drawn on by both armies in the civil war (G4.2, G4.3).', '前代之仓储与道路，内战中为两军所用（G4.2、G4.3）。', 'D2', 'decl'),
  'mil': ('C', "Atahualpa's armies won the civil war (1532); Pizarro's 168 men took him at Cajamarca only at the end (G4.1).", '阿塔瓦尔帕之军赢得内战（1532年）；皮萨罗百六十八人于卡哈马卡擒之，事在阶段末（G4.1）。', 'D1', 'most'),
  'cult': ('C', 'The imperial culture of the earlier reigns was inherited, not made in these six years (G3, G4.3).', '帝国文化承自前代，非此六年所创（G3、G4.3）。', 'D3', 'g3'),
  'tech': ('C', 'Roads and storehouses were older works; bronze and stone arms, no iron or working script (G1, G4.2).', '道路与仓储乃前代之作；青铜与石制兵器，无铁器与成熟文字（G1、G4.2）。', 'D4', 'world'),
  'soc': ('D', 'Smallpox killed Huayna Capac and many in the Andes about 1527; the civil war followed and the phase ran on.', '天花约1527年致瓦伊纳·卡帕克及安第斯多人死亡；内战继之，阶段延续。', 'D6', 'contact')})
# ---- East Asia
P('P00664-07', '0 + + 0 +', 'Administration: registers kept and the Single Whip begun in the provinces (1560s); Law: the Ming Code enforced; Integration: all provinces held.',
  '行政：户籍照常，一条鞭法始行于诸省（1560年代）；法令：《大明律》照行；整合：诸省皆守。', {
  'econ': ('A', 'Japanese and American silver drawn in, Jiangnan silk and cotton, ports opened (1567): with the Ottomans the largest market of the age.', '吸纳日本与美洲白银，江南丝棉，隆庆开海（1567年）：与奥斯曼同为当世最大市场。', 'D2', 'cmp'),
  'mil': ('C', "Altan Khan burned Beijing's suburbs (1550) and the wokou raided until Qi Jiguang beat them (1560s): held its own.", '俺答汗焚京郊（1550年），倭寇为患至戚继光平之（1560年代）：守土自保。', 'D9', 'held'),
  'cult': ('A', 'The novels printed from 1522 and Wei Liangfu\'s kunqu, taken up across East Asia: with Italy and the Ottomans a centre of the age.', '1522年起刊行之章回小说与魏良辅之昆曲，为东亚各国所取：与意大利、奥斯曼同为当世中心。', 'D3', 'large'),
  'tech': ('B', "Li Shizhen's Bencao gangmu (compiled from 1552) and Jingdezhen's overglaze enamels, matched nowhere abroad: above the ordinary.", '李时珍《本草纲目》（1552年始撰）与景德镇釉上彩，域外无可匹敌：高于一般。', 'D4', 'large'),
  'soc': ('B', 'County granaries and examinations drawing about half their graduates from families without degree holders (G9.3); the 1556 earthquake under a tenth.', '县仓与科举，及第者约半数出自无功名之家（G9.3）；1556年地震之死亡不足十分之一。', 'D6', 'mob')},
  srcs=('ming_1522_kunqu', 'ming_1449_1521'))
# ---- South Asia
P('P01386-03', '0 0 0 0 0', 'Tests ordinary: kings ruled the city through pradhans and kajis; the valley split among three kingdoms when the phase opened.',
  '五项皆属一般：诸王经普拉丹与卡吉治城；河谷于阶段之初分为三国。', {
  'econ': ('B', 'Entrepôt of the Tibet trade, minting the silver coins Tibet used: a rich regional trade centre (§4.1 B).', '西藏贸易之转口地，铸西藏所用之银币：富庶之区域商贸中心（§4.1 B）。', 'D9', 'row'),
  'mil': ('C', 'Held the city against Bhaktapur and Patan and the Palpa raid (1524): held its own (§4.2 C).', '守城以拒巴克塔普尔、帕坦及帕尔帕之袭（1524年）：守土自保（§4.2 C）。', 'D9', 'held'),
  'tech': ('C', 'Newar casting and woodcarving are art, counted under Culture (G3.1); brick building in common use.', '尼瓦尔铸像与木雕属艺术，计入文化（G3.1）；砖构通行。', 'D4', 'g31'),
  'soc': ('B', 'Guthi trusts kept temples, rest-houses and stone water spouts working for the townspeople (G9.3).', '古提信托维持神庙、客舍与石砌水口，供市民使用（G9.3）。', 'D9', 'fact')})
P('P01734-04', '0 0 0 0 0', 'Tests ordinary: kings ruled through clan nobles holding fiefs; no strength or failure is recorded.',
  '五项皆属一般：诸王经领有封地之氏族贵族治国；未见突出之处或失败之记载。', {
  'econ': ('C', 'Levies on the caravans through the Thar; one toll is not a rich economy (§4.1 C).', '征塔尔沙漠商队之税；一项关税不足为富庶（§4.1 C）。', 'D2', 'row'),
  'mil': ('C', 'Held the fort against Humayun (1541): held its own (§4.2 C).', '守城堡以拒胡马雍（1541年）：守土自保（§4.2 C）。', 'D9', 'held'),
  'cult': ('C', "The fort's Jain temples were mostly built before the phase (G4.2): no work of the phase of note.", '城堡内耆那教神庙多建于本阶段之前（G4.2）：本期无著名之作。', 'D3', 'g42'),
  'soc': SOCD})
P('P01385-06', '0 0 0 0 0', 'Tests ordinary: the Zamorins ruled through ministers and naduvazhi chiefs; Cochin and Tanur sided with Portugal.',
  '五项皆属一般：扎莫林经大臣与地方首领治国；科钦与塔努尔附葡萄牙。', {
  'econ': ('B', 'Malabar pepper and ginger run past the Portuguese passes to the Red Sea: a rich regional trade centre (§4.1 B).', '马拉巴尔胡椒与生姜绕过葡萄牙通行证运往红海：富庶之区域商贸中心（§4.1 B）。', 'D9', 'row'),
  'mil': ('C', 'The Kunjali fleets raided Portuguese shipping, but the Chaliyam fort (1531) stood until the end (1571, G4.1).', '昆贾利舰队袭葡萄牙船只，然查利亚姆要塞（1531年）至阶段末（1571年）方下（G4.1）。', 'D1', 'most'),
  'cult': ('B', "Zainuddin's Tuhfat al-Mujahidin, the history of the Portuguese wars: one work (A test, 3).", '宰努丁之《圣战者之礼》，记葡萄牙战事之史书：仅一部作品（A的检验第3项）。', 'D9', 'one'),
  'tech': GUNS('Swords, bows and matchlocks', '刀、弓与火绳枪'),
  'soc': SOCD})
P('P00775-04', '0 0 0 - 0', 'Succession weak: Jamshid had his father Quli murdered (1543) and blinded his brother; the other tests ordinary.',
  '更替为弱：贾姆希德使人弑其父库利（1543年），并刺瞎其弟；余项一般。', {
  'mil': ('B', 'Conquered Telingana and the Gajapati lands to the coast: hegemony among its neighbours.', '征服特伦甘纳及至海岸之加贾帕蒂之地：称雄邻近。', 'D9', 'peer'),
  'cult': ('C', 'A Persianate Shia court is a label (G10); the great Qutb Shahi works came after 1550 (G4.2).', '波斯化什叶派宫廷属标签（G10）；顾特卜王朝之名作在1550年之后（G4.2）。', 'D3', 'lab'),
  'tech': DECT, 'soc': SOCD})
P('P00565-06', '0 0 0 0 0', "Tests ordinary: Cankili I held the kingdom through the Portuguese wars; no strength or failure is recorded.",
  '五项皆属一般：坎基利一世于葡萄牙战事中保全王国；未见突出之处或失败之记载。', {
  'soc': ('C', 'The killing of some 600 Catholic Paravas at Mannar (1544) was well under a tenth of the people (G9.2).', '马纳尔约六百名天主教帕拉瓦人遇害（1544年），远不及人口十分之一（G9.2）。', 'D6', 'livd')})
P('P00782-05', '0 0 0 0 -', 'Integration weak: Kabul and the Punjab held by Kamran as an appanage; the other tests ordinary.',
  '整合为弱：喀布尔与旁遮普为卡姆兰之封地；余项一般。', {
  'econ': ('B', 'The Doab, Agra and Lahore: intensive farming with dense towns (§4.1 B); revenue assigned, not yet surveyed.', '河间地、阿格拉与拉合尔：集约农业与密集城镇（§4.1 B）；税收分封，未经丈量。', 'D9', 'row'),
  'mil': ('B', 'Field guns and matchlocks won Panipat and Khanwa; lost Hindustan to Sher Shah (1539-1540): hegemony among neighbours.', '野战炮与火绳枪胜于帕尼帕特与坎瓦；终于1539—1540年失印度斯坦于舍尔沙：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', "Babur's Turki memoirs and a Timurid court: one court's work (A test, 3).", '巴布尔之突厥语回忆录与帖木儿式宫廷：一廷之作（A的检验第3项）。', 'D9', 'court'),
  'tech': GUNS('Ottoman-style field guns and wagon laagers', '奥斯曼式野战炮与车阵'),
  'soc': SOCD})
P('P00640-09', '0 + 0 - 0', 'Administration: the nayaka revenue system; Succession weak: the civil war of 1542-1543 and Rama Raya ruling through a captive king.',
  '行政：纳亚卡税制；更替为弱：1542—1543年内战，罗摩·罗阇挟持国王执政。', {
  'econ': ('B', "Hampi's bazaars and the horse and cloth trade (Nunes): a rich regional centre below Ming and the Ottomans.", '亨比之市集与马匹、布匹贸易（努内斯）：富庶之区域中心，不及明与奥斯曼。', 'D2', 'peer'),
  'mil': ('B', 'Rama Raya played off the sultanates for two decades until Talikota (1565): hegemony among neighbours.', '罗摩·罗阇离间诸苏丹国二十年，至塔利科塔（1565年）：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', "Telugu and Kannada letters and the Vitthala temple: one court's forms, within its own lands (A test, 2-3).", '泰卢固与卡纳达文学及维塔拉神庙：一廷之式，限于本土（A的检验第2、3项）。', 'D3', 'court'),
  'tech': ('C', 'Tanks and temples are building (G3.1); its artillery was received: the ordinary toolkit of its age.', '水塘与神庙属建筑（G3.1）；其火炮为传入：当世通行技术。', 'D4', 'g31'),
  'soc': ('C', 'A rich capital is not a livelihood fact of the realm (G9.3); no famine or toll of about a tenth recorded.', '都城富庶非全国之生计事实（G9.3）；未见饥荒或约十分之一之死亡。', 'D6', 'liv')})
P('P00749-02', '0 0 0 0 0', 'Tests ordinary: revenue offices and governors as in its neighbours; the nobles held the power.',
  '五项皆属一般：税司与总督同于邻邦；权在贵族。', {'soc': SOCD})
P('P00751-04', '0 0 0 0 0', 'Tests ordinary: revenue offices and governors as in its neighbours; Ibrahim I and Ali I succeeded by rule.',
  '五项皆属一般：税司与总督同于邻邦；易卜拉欣一世与阿里一世依制继位。', {
  'econ': ('B', 'Bijapur city, the Konkan ports and the horse trade: a rich regional centre (§4.1 B).', '比贾布尔城、康坎诸港与马匹贸易：富庶之区域中心（§4.1 B）。', 'D9', 'row'),
  'mil': ('B', 'Shared the victory of Talikota (1565) and conquered the Karnatak: hegemony among its neighbours.', '共享塔利科塔之胜（1565年），征服卡纳塔克：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', "Ali I's Jama Masjid and the city walls: distinctive monuments of its own land.", '阿里一世之聚礼清真寺与城墙：本土之独特建筑。', 'D9', 'row'),
  'tech': DECT, 'soc': SOCD})
P('P00683-03', '- 0 0 - -', 'Order, Succession and Integration weak: puppet sultans and the nobles dividing the provinces until Akbar came (1573).',
  '秩序、更替与整合为弱：傀儡苏丹，诸贵族瓜分诸省，至阿克巴到来（1573年）。', {
  'econ': ('B', 'Cambay, Surat and Ahmedabad cloth still traded with the Red Sea and Malacca under Portuguese passes: a rich regional centre.', '坎贝、苏拉特与艾哈迈达巴德之布匹仍凭葡萄牙通行证通红海与马六甲：富庶之区域中心。', 'D9', 'row'),
  'tech': GUNS('Artillery, a war fleet and forts', '火炮、战舰与城堡'),
  'soc': ('C', "The nobles' strife is Governance (G9); no famine or toll of about a tenth recorded.", '贵族之争属治理（G9）；未见饥荒或约十分之一之死亡。', 'D6', 'rep')})
P('P00791-01', '+ + 0 0 +', 'Order: safe roads under local liability; Administration: 47 sarkars, measured revenue and pattas; Integration: Bengal to the Indus held.',
  '秩序：道路安全，地方负责；行政：四十七萨尔卡尔，丈量田赋并发田契；整合：自孟加拉至印度河皆守。', {
  'econ': ('B', 'The silver rupiya and revenue on measured land: a notable fiscal and monetary innovation (§4.1 B), not yet a leading economy.', '银卢比与按丈量田亩征税：显著之财政与货币创新（§4.1 B），尚非领先经济。', 'D2', 'row'),
  'mil': ('B', 'Drove the Mughals from India and took Malwa, Marwar and Kalinjar: hegemony in north India, not with the world\'s strongest.', '逐莫卧儿出印度，取马尔瓦、马尔瓦尔与卡林贾尔：称雄北印度，未及世界最强。', 'D1', 'peer'),
  'cult': ('B', 'The tomb at Sasaram and the Qila-i-Kuhna mosque: one patron\'s buildings (A test, 3).', '萨萨拉姆陵墓与古堡清真寺：一位赞助人之建筑（A的检验第3项）。', 'D9', 'one'),
  'tech': ('C', 'Rohtas fort is Military and roads and sarais Governance (G3.1): the ordinary toolkit of its age.', '罗赫塔斯堡属军事，道路与驿站属治理（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('B', 'About 1,700 sarais with food and water for travellers of every faith on the trunk roads (G9.3).', '干道上约一千七百座驿站，为各教旅人供食与水（G9.3）。', 'D9', 'fact')},
  srcs=('sher_shah_admin',))
P('P00771-07', '0 0 0 0 0', "Tests ordinary: ministers, Chilarai's provinces and a standing army are titles and arms (G10); no test stands out.",
  '五项皆属一般：大臣、奇拉莱之辖地与常备军为名号与兵力（G10）；无一项突出。', {
  'econ': ('C', 'Silver coins from 1555 and the Gohain Kamal Ali road: one coinage is not a rich economy (§4.1 C).', '1555年起铸银币与戈海因·卡马尔堤道：一种铸币不足为富庶（§4.1 C）。', 'D2', 'row'),
  'mil': ('B', 'Chilarai took Garhgaon (1563) and made Manipur, Jaintia and Tripura pay tribute: hegemony among its neighbours.', '奇拉莱攻取加尔冈（1563年），使曼尼普尔、贾因蒂亚与特里普拉纳贡：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', "Sankardev's Ekasarana movement and the court's Assamese writing: one movement, within its own lands (A test, 2-3).", '商卡德夫之一皈依运动与宫廷阿萨姆语文学：一项运动，限于本土（A的检验第2、3项）。', 'D3', 'one'),
  'soc': ('C', 'No famine or toll of about a tenth recorded; nothing above the ordinary is named (G9.3).', '未见饥荒或约十分之一之死亡；未见高于一般之事实（G9.3）。', 'D9', 'fact')})
P('P00791-02', '0 + + 0 0', "Administration: salaried troops and Islam Shah's written regulations sent to every sarkar; Law: the regulations enforced; revolts crushed.",
  '行政：领饷之军与伊斯兰沙颁至各萨尔卡尔之成文条例；法令：条例照行；叛乱被平。', {
  'econ': ('B', 'The Doab and the trunk-road trade under one coinage: intensive farming with dense towns (§4.1 B).', '河间地与干道贸易通行一币：集约农业与密集城镇（§4.1 B）。', 'D9', 'row'),
  'mil': ('C', 'The Niazi and Khawas Khan risings are Governance (G3.1); held the Punjab frontier: held its own.', '尼亚齐与哈瓦斯汗之乱属治理（G3.1）；据守旁遮普边境：守土自保。', 'D1', 'civ'),
  'cult': ('C', "Jayasi's Padmavat (1540) was written under Sher Shah (G4.2): no work of the phase of note.", '贾亚西之《帕德马瓦特》（1540年）成于舍尔沙时（G4.2）：本期无著名之作。', 'D3', 'g42'),
  'tech': GUNS('Frontier forts such as Mankot', '曼科特等边堡'),
  'soc': ('C', 'No famine or toll of about a tenth recorded before 1554; the sarais are a predecessor\'s work (G3).', '1554年前未见饥荒或约十分之一之死亡；驿站乃前代之功（G3）。', 'D9', 'g3')})
P('P00791-03', '- 0 0 - -', 'Order, Succession and Integration weak: four rival sultans divided the empire (1554-1556).',
  '秩序、更替与整合为弱：四苏丹分立，瓜分帝国（1554—1556年）。', {
  'econ': ('D', 'The famine of 1555-1556 around Agra and Delhi and the civil war: a breakdown inside the phase (§4.1 D).', '1555—1556年阿格拉与德里一带之饥荒及内战：阶段内之崩坏（§4.1 D）。', 'D2', 'famshort'),
  'mil': ('C', "Hemu won some twenty battles for Adil; the Mughal return (1555-1556) came at the end (G4.1).", '赫穆为阿迪勒连胜二十余战；莫卧儿之复归（1555—1556年）在阶段末（G4.1）。', 'D1', 'most'),
  'soc': ('D', 'The famine of 1555-1556 around Agra and Delhi, with the civil war, fills a three-year phase (G9.3).', '1555—1556年阿格拉与德里之饥荒与内战，即此三年阶段之全部（G9.3）。', 'D6', 'famshort')},
  srcs=('sher_shah_admin',))
P('P01377-02', '0 0 0 - 0', 'Succession weak: three sultans in ten years, the first killed by Hemu (1555); the other tests ordinary.',
  '更替为弱：十年三易苏丹，首位为赫穆所杀（1555年）；余项一般。', {
  'econ': ('B', 'Rice, cotton cloth and the river trade, with silver tankas struck at many mints: intensive farming with dense towns.', '稻米、棉布与河运贸易，多处造币厂铸银坦卡：集约农业与密集城镇。', 'D9', 'row')})
# ---- Southeast Asia
P('P00665-04', '0 0 0 0 0', "Tests ordinary: the wazirs and nobles governed the coasts in the sultan's name; no test stands out.",
  '五项皆属一般：诸瓦齐尔与贵族以苏丹之名治沿海；无一项突出。', {
  'econ': ('B', 'Entrepôt for Chinese and Malay traders after Malacca fell (1511); Pigafetta counted 25,000 hearths: a regional trade centre.', '马六甲陷落（1511年）后为华人与马来商人之转口港；皮加费塔记二万五千户：区域商贸中心。', 'D9', 'row'),
  'mil': ('B', 'Fleets that set up Maynila and held the coasts of Borneo: hegemony among its neighbours.', '舰队扶立马尼拉，据守婆罗洲沿岸：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', 'Brunei spread Islam to Sulu and Luzon: a regional centre whose influence stayed in its own seas.', '文莱传伊斯兰教至苏禄与吕宋：区域中心，影响限于其所在海域。', 'D9', 'row')})
P('P00741-02', '0 0 0 0 0', 'Tests ordinary: vassal adipati and marriage ties held the north coast; Trenggana died in the field (1546).',
  '五项皆属一般：附庸阿迪帕蒂与联姻维系北岸；特伦加纳卒于军中（1546年）。', {
  'econ': ('B', "Java's leading port in the trade from Malacca to Maluku, despite the fleet lost in 1513: a regional trade centre.", '马六甲至马鲁古贸易中爪哇之首港，虽1513年失一舰队：区域商贸中心。', 'D9', 'row'),
  'mil': ('B', 'Took Banten, Sunda Kelapa and Tuban, failed at Malacca and Pasuruan: hegemony among its neighbours.', '取万丹、巽他格拉巴与图班，败于马六甲与巴苏鲁安：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', 'The Wali Songo spread Islam across Java and its ports: a regional centre of its own seas.', '九贤传伊斯兰教于爪哇及诸港：其所在海域之区域中心。', 'D9', 'row'),
  'tech': JAVT})
P('P00723-05', '0 0 0 0 0', 'Tests ordinary: the Spanish alliance is diplomacy, not a test; no strength or failure is recorded.',
  '五项皆属一般：与西班牙结盟属外交，非检验；未见突出之处或失败之记载。', {
  'econ': ('B', "With Ternate the world's main source of cloves: one export is B at most (S416 D5).", '与特尔纳特同为世界丁香之主要产地：单一出口至多为B（S416 D5）。', 'D2', 'oneres')})
P('P00747-04', '0 0 0 - 0', 'Succession weak: child sultans, and the Portuguese deposed and exiled Tabariji (1535); the other tests ordinary.',
  '更替为弱：幼主相继，葡萄牙人废黜并流放塔巴里吉（1535年）；余项一般。', {
  'econ': ('B', "With Tidore the world's main source of cloves: one export is B at most (S416 D5).", '与蒂多雷同为世界丁香之主要产地：单一出口至多为B（S416 D5）。', 'D2', 'oneres'),
  'mil': ('C', 'Took Jailolo (1551) with Portuguese help while the Portuguese fort ruled the capital: held its own (§4.2 C).', '借葡萄牙之助取贾伊洛洛（1551年），而葡萄牙要塞控制都城：守土自保（§4.2 C）。', 'D1', 'held')})
P('P00662-03', '- 0 0 - -', 'Order, Succession and Integration weak: Thohanbwa killed (1542) and the Shan confederation divided.',
  '秩序、更替与整合为弱：思洪发遇害（1542年），掸邦联盟分裂。', {
  'cult': ('C', "Thohanbwa's killing of monks is repression, not the D row (§4.3 D asks for a mainly oral culture).", '思洪发杀僧属镇压，非D档（§4.3 D指以口述为主之文化）。', 'D3', 'row')})
P('P00746-04', '0 0 0 0 0', 'Tests ordinary: Mon officials kept in post; the realm fell apart at his death (1550).',
  '五项皆属一般：留用孟族官员；其死（1550年）国即瓦解。', {
  'econ': ('B', 'Pegu, Martaban and the delta ports taken over (1539-1541): a rich regional trade centre (§4.1 B).', '接收勃固、马达班与三角洲诸港（1539—1541年）：富庶之区域商贸中心（§4.1 B）。', 'D9', 'row'),
  'mil': ('B', 'Conquered Hanthawaddy, Prome and Pagan; failed at Mrauk-U (1546) and Ayutthaya (1548): hegemony among neighbours.', '征服汉达瓦底、卑谬与蒲甘；败于妙乌（1546年）与阿瑜陀耶（1548年）：称雄邻近。', 'D1', 'peer'),
  'cult': ('C', 'A coronation at Pagan and patronage of Mon and Burman rites are labels (G10): no work of note.', '于蒲甘加冕，兼奉孟、缅礼俗，皆属标签（G10）：无著名作品。', 'D3', 'lab'),
  'tech': BURT})
P('P00709-05', '0 0 0 0 0', 'Tests ordinary: strong kings and a fortified capital are labels (G10); no test stands out.',
  '五项皆属一般：强主与设防都城属标签（G10）；无一项突出。', {
  'econ': ('B', 'Chittagong and the Bay of Bengal trade with Portuguese partners: a regional trade centre (§4.1 B).', '吉大港与孟加拉湾贸易，与葡萄牙人合作：区域商贸中心（§4.1 B）。', 'D9', 'row'),
  'mil': ('B', 'Repelled Toungoo twice (1545-1547) and raided Bengal and Tripura: hegemony among its neighbours.', '两度击退东吁（1545—1547年），袭孟加拉与特里普拉：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', 'The Shitthaung and Dukkanthein temples: distinctive monuments of its own land.', '释迦牟尼像塔寺与都甘丁寺：本土之独特建筑。', 'D9', 'row'),
  'tech': BURT})
P('P00745-02', '0 0 0 0 0', 'Tests ordinary: a small kingdom held its city under Ava until the Toungoo siege at the end (1542).',
  '五项皆属一般：小国据其城，臣属阿瓦，至阶段末东吁围城（1542年）。', {
  'mil': PATRON('A vassal of the Shan kings of Ava, taken by Toungoo after a siege (1542)', '臣属阿瓦掸族诸王，东吁围城而下（1542年）')})
P('P00755-04', '0 0 0 - 0', 'Succession weak: the orangkaya deposed and killed sultans in the 1570s and 1580s; the other tests ordinary.',
  '更替为弱：1570至1580年代奥朗卡亚废杀苏丹；余项一般。', {
  'econ': ('B', 'A leading pepper port shipping to the Red Sea past the Portuguese: a rich regional trade centre (§4.1 B).', '主要胡椒港，避开葡萄牙人运往红海：富庶之区域商贸中心（§4.1 B）。', 'D9', 'row'),
  'mil': ('B', 'Ottoman-aided sieges of Malacca failed, but Aru and Johor were taken: hegemony among its neighbours.', '奥斯曼援助之围攻马六甲未果，然取阿鲁与柔佛：称雄邻近。', 'D9', 'peer'),
  'cult': ('C', "Islamic learning in the common forms; Aceh's great scholars wrote after 1580 (G4.2).", '伊斯兰学问循通行之式；亚齐大学者著述在1580年后（G4.2）。', 'D3', 'g42'),
  'tech': GUNS('Cannon cast with Ottoman gunners and large war galleys', '与奥斯曼炮手所铸之炮及大型战舰')})
P('P00741-03', '- 0 0 - -', 'Order, Succession and Integration weak: Sunan Prawata and his rivals murdered in turn and the vassals broke away.',
  '秩序、更替与整合为弱：苏南·普拉瓦塔与诸对手相继遇刺，附庸离散。', {
  'mil': ('C', 'The succession war is Governance (G3.1); no outside power overran the realm (§4.2 D).', '继承之战属治理（G3.1）；未遭外敌侵夺（§4.2 D）。', 'D1', 'civ')})
P('P00655-09', '0 0 0 0 0', 'Tests ordinary: Maha Chakkraphat came by the coup of 1548 (the boundary); vassalage to Burma from 1564 is not a test.',
  '五项皆属一般：摩诃·查克拉帕因1548年政变即位（为阶段边界）；1564年起臣属缅甸非检验。', {
  'econ': ('B', "Ayutthaya's junk trade with China, Japan and the Portuguese: a rich regional entrepôt (§4.1 B).", '阿瑜陀耶与中国、日本及葡萄牙之帆船贸易：富庶之区域转口港（§4.1 B）。', 'D9', 'row'),
  'mil': ('C', 'Held off Tabinshwehti (1548), but became a Burmese vassal (1564) and lost the capital at the end (1569, G4.1).', '击退莽瑞体（1548年），然1564年臣属缅甸，阶段末失都（1569年，G4.1）。', 'D9', 'most'),
  'cult': ('C', 'A court culture under one king is a label (G10): no work of the phase of note.', '一王之宫廷文化属标签（G10）：本期无著名之作。', 'D3', 'lab'),
  'tech': GUNS('Firearms, foreign gunners and brick forts', '火器、外国炮手与砖构要塞')})
P('P00657-08', '0 0 0 0 0', 'Tests ordinary: Setthathirath reigned by rule and a regency followed; no test stands out.',
  '五项皆属一般：塞塔提腊依制在位，其后摄政；无一项突出。', {
  'mil': ('C', 'Vientiane taken by Bayinnaung (1565) and won back by war in the hills: held its own (§4.2 C).', '万象为莽应龙所取（1565年），以山地之战收复：守土自保（§4.2 C）。', 'D1', 'held'),
  'cult': ('B', "That Luang, Haw Phra Kaew and Wat Xieng Thong: one court's temples, within its own lands (A test, 2-3).", '塔銮、玉佛寺与香通寺：一廷之寺庙，限于本土（A的检验第2、3项）。', 'D3', 'court')})
P('P00784-02', '0 0 0 0 0', 'All five tests ordinary: Ratu Kalinyamat held Jepara after the Demak succession war and sent fleets against Malacca.',
  '五项皆属一般：卡利尼亚玛女王于淡目继承战后据贾帕拉，遣舰队攻马六甲。', {
  'mil': ('C', 'Fleets of 40 and 300 ships against Malacca (1551, 1574) both failed: held its own (§4.2 C).', '以四十艘与三百艘战船攻马六甲（1551、1574年），皆败：守土自保（§4.2 C）。', 'D1', 'held'),
  'tech': JAVT})
# ---- West Asia: Caspian and Zagros principalities, Georgia, Iran
P('P00543-03', '0 0 0 - 0', "Succession weak: rival claimants among the valis, with the Safavid overlord intervening; the other tests ordinary.",
  '更替为弱：诸瓦利争位，萨法维宗主干预；余项一般。', {
  'econ': ('C', 'Herding and hill farming in Luristan; small or poor is not a breakdown (G2).', '洛雷斯坦之畜牧与山地农耕；狭小贫瘠不等于崩坏（G2）。', 'D2', 'size'),
  'mil': PATRON('Ruled under the Safavid shahs, who confirmed and removed its valis', '臣属萨法维诸沙，瓦利由其认可与罢免')})
P('P01962-04', '0 0 0 - 0', 'Succession weak: contested successions and short reigns under Safavid oversight; the other tests ordinary.',
  '更替为弱：继承屡争、在位短暂，受萨法维监督；余项一般。', {
  'mil': PATRON('Ruled Mazandaran under the Safavid shahs, who set up and removed its rulers', '臣属萨法维诸沙治马赞德兰，统治者由其立废')})
P('P00667-03', '0 0 0 0 0', "Tests ordinary: rule through the ruler's house and its amirs in eastern Gilan.",
  '五项皆属一般：经统治家族及其埃米尔治东吉兰。', {
  'mil': PATRON('Held eastern Gilan under the Safavid shahs until annexed (1592)', '臣属萨法维诸沙据东吉兰，至1592年被并')})
P('P01966-02', '0 0 0 - 0', 'Succession weak: contested successions and short reigns; the other tests ordinary.',
  '更替为弱：继承屡争、在位短暂；余项一般。', {
  'econ': ('C', 'A small district of Rostamdar and a few castles; small or poor is not a breakdown (G2).', '罗斯塔姆达尔之一小区及数座城堡；狭小贫瘠不等于崩坏（G2）。', 'D2', 'size'),
  'mil': PATRON('Held Nur under the Safavid shahs until annexed (1594)', '臣属萨法维诸沙据努尔，至1594年被并')})
P('P01965-02', '0 0 0 0 0', "Tests ordinary: rule through the ruler's house and its amirs.",
  '五项皆属一般：经统治家族及其埃米尔治国。', {
  'econ': ('C', 'A small district of Rostamdar and a few castles; small or poor is not a breakdown (G2).', '罗斯塔姆达尔之一小区及数座城堡；狭小贫瘠不等于崩坏（G2）。', 'D2', 'size'),
  'mil': PATRON('Held Kojur under the Safavid shahs until annexed (1596)', '臣属萨法维诸沙据科朱尔，至1596年被并')})
P('P01963-04', '0 0 0 0 0', "Tests ordinary: Amira Shahrukh ruled through his house and its amirs for six years.",
  '五项皆属一般：阿米拉·沙鲁赫经其家族与埃米尔治国六年。', {
  'econ': ('C', 'A small district of Gilan and a few castles; small or poor is not a breakdown (G2).', '吉兰之一小区及数座城堡；狭小贫瘠不等于崩坏（G2）。', 'D2', 'size'),
  'mil': PATRON('Ruled under Tahmasp I, who had Amira Shahrukh executed (1550)', '臣属塔赫玛斯普一世，后者处死阿米拉·沙鲁赫（1550年）')})
P('P01967-03', '0 0 0 0 0', 'Tests ordinary: royal rule through the great noble houses of Samtskhe.',
  '五项皆属一般：经萨姆茨赫之大贵族世家治国。', {
  'mil': PATRON('Partitioned between Ottoman and Safavid overlords at Amasya (1555)', '阿马西亚（1555年）后分属奥斯曼与萨法维宗主')})
P('P00761-05', '0 0 0 0 0', "Tests ordinary: the Qizilbash civil war (1524-1533) and Alqas's revolt (1547) against the order after Amasya (1555); Baghdad lost.",
  '五项一般：红头军内战（1524—1533年）与阿尔卡斯之叛，抵阿马西亚后之安定；失巴格达。', {
  'econ': ('B', 'Gilan silk exported to the Ottomans and Venice and a stable fisc: clearly above the ordinary (§4.1 B).', '吉兰生丝出口奥斯曼与威尼斯，财政稳定：明显高于一般（§4.1 B）。', 'D9', 'row'),
  'mil': ('B', 'Held off four Ottoman invasions by scorched earth and kept Azerbaijan at Amasya (1555): the leading power of Iran.', '以焦土御奥斯曼四次入侵，阿马西亚和约（1555年）保阿塞拜疆：伊朗之首强。', 'D9', 'peer'),
  'cult': ('A', "The Shahnama of Shah Tahmasp and the atelier whose painters founded Mughal painting: with Italy and the Ottomans.", '《塔赫玛斯普沙王书》及其画坊之画师开创莫卧儿绘画：与意大利、奥斯曼并列。', 'D3', 'cmp')},
  srcs=('safavid_painters',))
# ---- Central and Eastern Europe
P('P02040-06', '0 0 + + 0', "Law: Nihil novi (1505) and Łaski's statutes (1506); Succession: Sigismund II elected in his father's lifetime (1529); the other tests ordinary.",
  '法令：《无新法》（1505年）与瓦斯基法典；更替：齐格蒙特二世于父在时当选（1529年）。', {
  'econ': ('B', 'The Baltic grain boom through Gdańsk: one export boom is B at most (S416 D5; the ladder\'s Poland-Lithuania).', '经格但斯克之波罗的海谷物繁荣：单一出口繁荣至多为B（S416 D5；阶梯之波兰立陶宛）。', 'D2', 'oneres'),
  'mil': ('B', 'Obertyn (1531) over Moldavia and Orsha (1514) with Lithuania: hegemony among its neighbours.', '奥贝尔廷胜摩尔达维亚（1531年），与立陶宛同胜奥尔沙（1514年）：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', "The Renaissance Wawel and Rej's Polish letters: regional forms (A test, 2); Copernicus is credited under Technology (G3.1).", '文艺复兴之瓦维尔与雷伊之波兰文学：区域之式（A的检验第2项）；哥白尼计入科技（G3.1）。', 'D3', 'sciT'),
  'tech': ('B', "Copernicus's De revolutionibus (1543): science of the first rank without a lasting economic or military advantage (§4.4 B).", '哥白尼《天体运行论》（1543年）：一流科学，然无持久之经济或军事优势（§4.4 B）。', 'D4', 'sciB'),
  'soc': ('C', 'Serfdom tightened by the statutes of 1520 counts against B (G9.1, before 1800); no famine of a tenth recorded.', '1520年法令加强农奴制，计为评B之减项（G9.1，1800年前）；未见十分之一之饥荒。', 'D6', 'fact')})
P('P00584-13', '0 + + 0 0', 'Administration: the Volok survey measured the crown lands (1557); Law: the Statutes of 1529 and 1566 and the land courts; the other tests ordinary.',
  '行政：沃洛克丈量王室土地（1557年）；法令：1529与1566年法典及地方法院；余项一般。', {
  'econ': ('B', 'Grain to Riga and Königsberg and the Volok reform of holdings: a notable fiscal and agrarian innovation (§4.1 B).', '谷物运往里加与柯尼斯堡，沃洛克土地改革：显著之财政与农业创新（§4.1 B）。', 'D9', 'row'),
  'mil': ('C', 'Won Orsha (1514) but lost Smolensk (1514) and Polotsk (1563) to Moscow: held its own (§4.2 C).', '胜于奥尔沙（1514年），然失斯摩棱斯克（1514年）与波洛茨克（1563年）于莫斯科：守土自保。', 'D1', 'held'),
  'cult': ('B', "Skaryna's Ruthenian Bible (1517-1525) and Renaissance Vilnius: a regional centre; the Statutes are Law (G3.1).", '斯卡里纳之鲁塞尼亚语圣经（1517—1525年）与维尔纽斯：区域中心；法典属法令（G3.1）。', 'D3', 'law'),
  'tech': ('C', 'Printing presses at Vilnius (1522) were received (G3.1): the ordinary toolkit of its age.', '维尔纽斯印刷所（1522年）为传入（G3.1）：当世通行技术。', 'D4', 'adopt'),
  'soc': ('C', 'Serfdom spread with the Volok reform (G9.1, before 1800); no famine or toll of about a tenth recorded.', '农奴制随沃洛克改革扩展（G9.1，1800年前）；未见饥荒或约十分之一之死亡。', 'D9', 'fact')})
P('P00718-05', '0 0 0 - 0', 'Succession weak: Sahib Giray deposed and killed (1551) at Ottoman order; the other tests ordinary.',
  '更替为弱：萨希卜·格莱奉奥斯曼之命被废杀（1551年）；余项一般。', {
  'econ': ('C', 'Slave raids and tribute from Moscow and Poland are booty and Military (G3.1): an ordinary pastoral economy.', '奴隶劫掠与莫斯科、波兰之贡赋属掠夺与军事（G3.1）：一般游牧经济。', 'D2', 'booty'),
  'mil': ('B', 'Burned Moscow (1571) and raided Muscovy and Poland yearly: the strongest raiding power north of the Black Sea, not of the world.', '焚莫斯科（1571年），岁袭俄波：黑海以北劫掠之最强者，非世界之最强。', 'D1', 'peer'),
  'cult': ('B', 'The Bakhchysarai palace and its mosques: distinctive monuments of its own land.', '巴赫奇萨赖宫及其清真寺：本土之独特建筑。', 'D9', 'row'),
  'soc': ('C', 'Captives taken abroad count under Military (G9.2); waqf charity in the common forms; no famine of a tenth.', '掳自境外之人计入军事（G9.2）；瓦合甫施济循通行之式；未见十分之一之饥荒。', 'D9', 'fact')})
P('P00600-15', '0 + + 0 0', 'Administration: the prikazy and the guba reform; Law: the Sudebnik of 1550; Integration ordinary: Kazan held, the realm split by the oprichnina.',
  '行政：衙门制与刑事区改革；法令：1550年《律书》；整合一般：据喀山，然特辖制分裂国土。', {
  'econ': ('C', 'The Volga route and the White Sea trade with England, against the ruin of the 1570s: ordinary on balance.', '伏尔加商路与白海对英贸易，抵1570年代之凋敝：大体一般。', 'D2', 'row'),
  'mil': ('B', 'Took Kazan (1552) and Astrakhan (1556) but lost the Livonian War: hegemony among its neighbours.', '取喀山（1552年）与阿斯特拉罕（1556年），然输利沃尼亚战争：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', "St Basil's Cathedral and the Moscow Apostol (1564): distinctive works of its own land.", '圣瓦西里大教堂与莫斯科《使徒行传》（1564年）：本土之独特作品。', 'D9', 'row'),
  'soc': ('C', 'The famine and plague of 1570-1571 and the sack of Novgorod are named; no toll of about a tenth is measured (G9.2).', '1570—1571年饥荒与瘟疫及诺夫哥罗德之劫皆写明；无约十分之一死亡之计数（G9.2）。', 'D6', 'notoll')})
# ---- Southern Europe
P('P00528-09', '+ 0 + 0 0', 'Order: no revolt in the realm; Law: the Manueline Ordinances (1512-1521), in force overseas; the crisis of 1578-1580 is the boundary.',
  '秩序：境内无叛乱；法令：《曼努埃尔法令集》（1512—1521年）行于海外；1578年之危机为边界。', {
  'econ': ('A', "The Cape route, the Estado da Índia's spice trade through Lisbon and Brazil sugar: with Castile and the Ottomans the leading trade of the age.", '好望角航路、葡属印度经里斯本之香料贸易与巴西蔗糖：与卡斯蒂利亚、奥斯曼同为当世领先之贸易。', 'D7', 'cmp'),
  'mil': ('A', "Won Diu (1509) and held Goa, Malacca and Hormuz from Lisbon: the strongest navy of the Indian Ocean; Alcácer Quibir at the end.", '胜于第乌（1509年），自里斯本据果阿、马六甲与霍尔木兹：印度洋最强海军；阿尔卡塞尔基比尔在阶段末。', 'D7', 'cmp'),
  'cult': ('B', "Camões's Lusiads (1572) and the Manueline style: one poet and one style, regional in the phase (A test, 3).", '卡蒙斯《卢济塔尼亚人之歌》（1572年）与曼努埃尔式：一诗人一风格，影响限于区域（A的检验第3项）。', 'D7', 'rungE7'),
  'tech': ('A', 'Ocean navigation, latitude sailing and the charts of the Casa da Índia, ahead of all but Castile: a lasting naval and trading advantage.', '远洋航海、纬度航法与印度商馆之海图，除卡斯蒂利亚外无出其右：持久之海军与贸易优势。', 'D7', 'cmp'),
  'soc': ('C', 'The Lisbon plague of 1569 killed 50,000-60,000, about 4 % of the realm, measured in the capital (G9.2 reading 2).', '1569年里斯本瘟疫死五至六万，约占全国百分之四，仅于都城计数（G9.2读法二）。', 'D6', 'cap2')},
  srcs=('lisbon_plague_1569',))
P('P00725-14', '0 0 0 0 -', 'Integration weak: Modena and Reggio held by the popes (1510-1523); the other tests ordinary.',
  '整合为弱：摩德纳与雷焦为教皇所据（1510—1523年）；余项一般。', {
  'econ': ('C', 'A rich court is a label (G10); the Po farming and Ferrara trade of an ordinary Italian state.', '富庶之宫廷属标签（G10）；波河农耕与费拉拉贸易，为一般意大利邦国之经济。', 'D2', 'lab'),
  'mil': ('B', "Alfonso's guns sank the Venetian fleet at Polesella (1509) and won Ravenna (1512): hegemony among its neighbours.", '阿方索之炮于波莱塞拉击沉威尼斯舰队（1509年），胜于拉文纳（1512年）：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', "Ariosto's Orlando furioso and Titian's and Dosso's works for Alfonso: one court's patronage (A test, 3).", '阿里奥斯托《疯狂的罗兰》与提香、多索为阿方索所作：一廷之赞助（A的检验第3项）。', 'D3', 'court'),
  'tech': GUNS("Alfonso I's foundry and guns", '阿方索一世之铸炮场与火炮')})
P('P00297-11', '+ + + + 0', 'Order: no revolt in Venice; Administration: Senate, rectors and fiscal offices; Law: the courts; Succession: doges elected by rule.',
  '秩序：威尼斯无叛乱；行政：元老院、地方长官与财政司；法令：诸法院；更替：总督依制选举。', {
  'econ': ('B', "The Levant spice trade revived after 1550, Europe's largest presses and the Arsenal: rich, below Antwerp and Genoa.", '1550年后黎凡特香料贸易复兴，欧洲最大之印刷业与兵工厂：富庶，然不及安特卫普与热那亚。', 'D9', 'row'),
  'mil': ('C', 'Lost at Agnadello (1509) and Preveza (1538) and won back the Terraferma by diplomacy; Lepanto came at the end (G4.1).', '败于阿尼亚代洛（1509年）与普雷韦扎（1538年），以外交收复本土；勒班陀在阶段末（G4.1）。', 'D1', 'most'),
  'cult': ('A', 'Titian, Tintoretto and Palladio, whose painting and villas were taken up across Europe: with Rome and Antwerp.', '提香、丁托列托与帕拉第奥，其绘画与别墅为全欧所取：与罗马、安特卫普并列。', 'D3', 'cmp'),
  'tech': ('C', "The Arsenal's assembly and Murano's cristallo came before 1509 (G4.2); printing was received: the ordinary toolkit.", '兵工厂之装配与穆拉诺水晶玻璃皆在1509年前（G4.2）；印刷为传入：当世通行技术。', 'D4', 'g42'),
  'soc': ('B', "The Grain Office, the Scuole Grandi and the plague hospitals kept the city's poor fed and nursed (G9.3).", '粮食局、大兄弟会与瘟疫医院供养并照护城中贫民（G9.3）。', 'D9', 'fact')})
P('P00579-04', '0 + + + +', 'Administration: the councils, corregidores and letrados; Law: the audiencias and the Nueva Recopilación (1567); Succession by rule; Integration: the Indies held.',
  '行政：诸议会与市政长官；法令：检审法院与《新编法典》（1567年）；更替循制；整合：据西印度。', {
  'econ': ('A', "American silver through Seville's monopoly, Castilian wool and the Medina fairs: with the Ottomans and Ming the leading economies.", '美洲白银经塞维利亚专营，卡斯蒂利亚羊毛与梅迪纳集市：与奥斯曼、明同为领先经济。', 'D7', 'cmp'),
  'mil': ('S', 'The tercios from Pavia to Saint-Quentin, the conquests of Mexico and Peru and the Manila galleons: power across three continents, lasting.', '自帕维亚至圣康坦之西班牙方阵、征服墨西哥与秘鲁及马尼拉大帆船：跨三大洲之持久力量。', 'D7', 'stest'),
  'cult': ('A', 'The School of Salamanca, the Escorial and the Golden Age letters, taken up from Italy to the Netherlands and across the Americas.', '萨拉曼卡学派、埃斯科里亚尔与黄金世纪文学，自意大利至尼德兰及美洲皆取之。', 'D7', 'cmp'),
  'tech': ('B', "Medina's patio amalgamation of silver (Pachuca, 1554), used in the American mines for three centuries: above the ordinary (§4.4 B).", '梅迪纳之汞齐提银法（帕丘卡，1554年），通行西属美洲三百年：高于一般（§4.4 B）。', 'D7', 'fact'),
  'soc': ('D', 'The cocoliztli of 1545-1548 killed 5-15 million in New Spain, inside its stored territory; another wave in 1576-1578.', '1545—1548年科科利兹特利致新西班牙五百至一千五百万人死，在其疆域之内；1576年再发。', 'D6', 'cocol')},
  srcs=('cocoliztli_1545', 'patio_process'))
P('P00633-08', '- 0 0 - 0', 'Order weak: princes overthrown by force again and again; Succession weak: the throne bought and lost at the Porte; Integration ordinary.',
  '秩序为弱：君主屡遭武力推翻；更替为弱：王位于高门买卖得失；整合一般。', {
  'econ': ('C', 'Grain, cattle and salt; the rising Ottoman tribute is Military (G3.1), not a breakdown (§4.1 D).', '谷物、牲畜与盐；递增之奥斯曼贡赋属军事（G3.1），非崩坏（§4.1 D）。', 'D2', 'g31'),
  'mil': ('D', 'Princes set up and removed by the Ottoman sultans, with tribute rising (§4.2 D: patron named).', '君主由奥斯曼苏丹立废，贡赋递增（§4.2 D：写明庇护者）。', 'D1', 'vassD'),
  'cult': ('C', *CULC, 'D9', 'lab')})
P('P00517-09', '- 0 0 - 0', 'Order weak: the tumults of 1525-1527 and the expulsion of the Spanish garrison (1552); Succession weak: governments overturned by force.',
  '秩序为弱：1525—1527年之骚乱与驱逐西班牙驻军（1552年）；更替为弱：政府屡遭武力推翻。', {
  'cult': ('C', "Beccafumi worked in Siena to 1551: one painter (A test, 3); no school taken up abroad.", '贝卡富米至1551年在锡耶纳作画：一画家（A的检验第3项）；无为外邦所取之画派。', 'D3', 'one'),
  'soc': ('C', 'The famine of the siege (1554-1555) fell at the phase\'s end: graded on its earlier years (G4.1, G9.2).', '围城之饥荒（1554—1555年）在阶段末：按此前年份评定（G4.1、G9.2）。', 'D6', 'bdend')},
  srcs=('siena_siege_1555',))
P('P00502-18', '0 0 0 + -', 'Succession: doges elected for two-year terms by rule (1528); Integration weak: the Corsican revolt (1553-1559) with French help.',
  '更替：总督依制选任两年（1528年）；整合为弱：科西嘉在法国援助下叛乱（1553—1559年）。', {
  'econ': ('A', "Genoese bankers financed the Spanish crown and ran the Besançon fairs: with Antwerp the money market of Europe.", '热那亚银行家为西班牙王室融资并主持贝桑松集市：与安特卫普同为欧洲金融中心。', 'D2', 'cmp'),
  'mil': ('C', "Andrea Doria's galleys served Charles V under contract: his career, not the republic's arms (G3).", '安德烈亚·多里亚之桨帆船按约为查理五世效力：乃其个人之事业，非共和国之兵（G3）。', 'D1', 'svc'),
  'cult': ('B', "The Strada Nuova palaces and Galeazzo Alessi's buildings: distinctive works of its own city.", '新街诸宫与加莱亚佐·阿莱西之建筑：本城之独特作品。', 'D9', 'row'),
  'tech': ('C', 'Galleys are Military and portolan charts received (G3.1): the ordinary toolkit of its age.', '桨帆船属军事，波特兰海图为传入（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00788-01', '+ + 0 0 0', "Order: no revolt after Montemurlo (1537); Administration: Cosimo I's magistracies and the census of 1551; the other tests ordinary.",
  '秩序：蒙特穆尔洛（1537年）后无叛乱；行政：科西莫一世之诸司与1551年人口普查；余项一般。', {
  'econ': ('B', 'Florentine banking and wool and the new port of Livorno: a rich regional centre (§4.1 B).', '佛罗伦萨银行业与毛纺及新港利沃诺：富庶之区域中心（§4.1 B）。', 'D9', 'row'),
  'mil': ('B', 'Conquered Siena (1555) with imperial troops; Montemurlo was a civil war (G3.1): hegemony among neighbours.', '借帝国之兵征服锡耶纳（1555年）；蒙特穆尔洛为内战（G3.1）：称雄邻近。', 'D9', 'peer'),
  'cult': ('B', "Bronzino, Cellini and Vasari's Lives and Uffizi: one court's patronage (A test, 3).", '布龙齐诺、切利尼与瓦萨里之《名人传》与乌菲齐：一廷之赞助（A的检验第3项）。', 'D3', 'court')})
P('P02190-06', '0 0 0 0 0', 'All five tests ordinary: a feudal principality with a small court under Ottoman overlordship.',
  '五项皆属一般：奥斯曼宗主下之封建小邦，宫廷甚小。', {
  'mil': PATRON('Paid tribute to the Ottomans after Barbarossa took its islands (1537)', '巴巴罗萨取其诸岛（1537年）后向奥斯曼纳贡')})
P('P00793-01', '- 0 0 - -', 'Order, Succession and Integration weak: Pier Luigi murdered (1547) and Piacenza seized by the imperial governor of Milan.',
  '秩序、更替与整合为弱：皮耶尔·路易吉遇刺（1547年），皮亚琴察为米兰帝国总督所占。', {
  'mil': PATRON('Made by the pope for his son; Piacenza seized by Ferrante Gonzaga for Charles V (1547)', '教皇为其子所立；皮亚琴察为费兰特·贡扎加代查理五世所占（1547年）')})
# ---- Western Europe
P('P00487-11', '+ + + 0 +', 'Order: risings put down within months; Administration: the Privy Council and JPs; Law: common-law courts; Integration: Wales united (1536-1543).',
  '秩序：叛乱数月即平；行政：枢密院与治安法官；法令：普通法院；整合：并威尔士（1536年起）。', {
  'econ': ('B', 'Broadcloth through Antwerp and the Muscovy Company (1555): clearly above the ordinary, below Antwerp and Genoa.', '经安特卫普之宽幅呢与莫斯科公司（1555年）：明显高于一般，不及安特卫普与热那亚。', 'D7', 'row'),
  'mil': ('B', 'Won Flodden (1513) and Pinkie (1547), built a royal navy and beat the Armada (1588): hegemony among its neighbours.', '胜于弗洛登（1513年）与平基（1547年），建王家海军，败无敌舰队（1588年）：称雄邻近。', 'D7', 'peer'),
  'cult': ('A', 'The Book of Common Prayer, the English Bible and the Elizabethan stage, taken up wherever English spread: with Italy and Spain.', '《公祷书》、英文圣经与伊丽莎白时代戏剧，随英语传播而为各地所取：与意大利、西班牙并列。', 'D7', 'cmp'),
  'tech': ('B', "Race-built galleons are Military (G3.1); Gilbert's De magnete (1600) and Dee's navigation: science above the ordinary.", '低舷快速帆船属军事（G3.1）；吉尔伯特《论磁》（1600年）与迪伊之航海学：高于一般之科学。', 'D7', 'sciB'),
  'soc': ('B', 'Parish relief from 1536, registers of the poor (1552) and a compulsory poor rate (1572) (G9.3).', '1536年起之教区救济、贫民登记（1552年）与强制济贫税（1572年）（G9.3）。', 'D7', 'fact')},
  srcs=('tudor_poor_laws',))
P('P02097-05', '0 + + 0 +', 'Administration: the collateral councils of State, Privy and Finances (1531); Law: the Great Council of Mechelen; Integration: Friesland to Guelders joined (1524-1543).',
  '行政：国务、枢密、财政三院（1531年）；法令：梅赫伦大议会；整合：并弗里斯兰至海尔德兰。', {
  'econ': ('A', 'Antwerp, the spice, copper and money market of Europe: with Venice, Genoa and Seville the leading trade of the age.', '安特卫普，欧洲之香料、铜与金融市场：与威尼斯、热那亚、塞维利亚同为当世领先之贸易。', 'D2', 'cmp'),
  'mil': ('B', 'Guelders conquered (1543) and the frontier held against France with imperial armies: hegemony among its neighbours.', '征服海尔德兰（1543年），借帝国军队守御法国边境：称雄邻近。', 'D9', 'peer'),
  'cult': ('A', 'Erasmus at Leuven and the Antwerp painters and presses, taken up across Europe: with Italy and the Empire.', '鲁汶之伊拉斯谟与安特卫普之画家与印刷业，为全欧所取：与意大利、帝国并列。', 'D3', 'cmp'),
  'tech': ('B', "Gemma Frisius's triangulation (1533), his globes with Mercator and Vesalius's anatomy: science above the ordinary.", '赫马·弗里修斯之三角测量（1533年）、与墨卡托合制之地球仪及维萨里之解剖学：高于一般之科学。', 'D4', 'sciB'),
  'soc': ('B', "Ypres's reformed poor relief (1525) and Vives's plan for Bruges (1526), taken up by Low Countries towns (G9.3).", '伊普尔改革济贫（1525年）与比韦斯为布鲁日之方案（1526年），为低地诸城所取（G9.3）。', 'D9', 'fact')},
  srcs=('habsburg_nl_1531',))

# ================================================================ THE REST, BY RULE (Governance cells other than C, C lines naming a weakness, and a few lines)
REST = {}
def Q(sid, tests, gov_en, gov_zh, cells=None, srcs=()):
    assert sid not in REST, sid
    REST[sid] = (tests, gov_en, gov_zh, cells or {}, srcs)
# -- Governance read on the five tests
Q('P00740-05', '- 0 0 - -', 'Order, Succession and Integration weak: a captive sultan (1545), regencies, and the south lost to the Saadians.',
  '秩序、更替与整合为弱：苏丹被俘（1545年），摄政相继，南部失于萨阿德王朝。')
Q('P00754-04', '0 0 0 0 +', 'Integration: the Mbey and the lands to the Gambia held under loyal families; the other tests ordinary: one strong test.',
  '整合：姆贝及至冈比亚河诸地由忠诚家族据守；余项一般：仅一项为强。')
Q('P00731-04', '0 0 0 - 0', 'Succession weak: four askias in twenty years by coups and purges; the other tests ordinary.',
  '更替为弱：二十年间四易阿斯基亚，皆由政变与清洗；余项一般。')
Q('P02464-01', '0 0 0 0 0', 'Tests ordinary: a king beside a war leader and a priest are offices, not tests (G10).',
  '五项皆属一般：国王与军事首领、祭司并立，乃职位而非检验（G10）。')
Q('P00768-01', '- 0 0 - -', 'Order, Succession and Integration weak: the Arabshahid princes fought one another and Bukhara invaded repeatedly.',
  '秩序、更替与整合为弱：阿拉卜沙诸王子相攻，布哈拉屡次入侵。')
Q('P01532-07', '0 0 0 0 -', "Integration weak: the commanders' revolt and Ladakh's conquest came at the end (1630); the other tests ordinary.",
  '整合为弱：将领之叛与拉达克之征服在阶段末（1630年）；余项一般。')
Q('P00714-05', '- 0 0 0 -', 'Order weak: driven from Lhasa (1517) and the Samdrubtse governor revolted (1557); Integration weak.',
  '秩序为弱：被逐出拉萨（1517年），桑珠孜总督叛（1557年）；整合为弱。')
Q('P01580-01', '0 0 + - 0', 'Law: the Jinkaishū (1536), a 171-article house law; Succession weak: the Tenbun war between Tanemune and his son (1542-1548).',
  '法令：《尘芥集》（1536年），百七十一条家法；更替为弱：稙宗父子之天文之乱（1542年起）。')
Q('P01570-02', '0 + 0 0 0', 'Administration: cadastral surveys and seal orders across Musashi; the other tests ordinary: one strong test.',
  '行政：武藏全境之检地与印判状；余项一般：仅一项为强。')
Q('P01574-03', '- 0 0 - 0', "Order weak: Sue Harukata's coup (1551) killed Yoshitaka; Succession weak: a puppet head from Ōtomo.",
  '秩序为弱：陶晴贤之政变（1551年）弑义隆；更替为弱：自大友迎傀儡家督。')
Q('P01579-02', '0 0 0 0 0', 'Tests ordinary: the Hongan-ji governed Kaga from afar through its Gobō; rule by a temple is a label (G10).',
  '五项皆属一般：本愿寺经御坊遥治加贺；以寺治国属标签（G10）。')
Q('P01571-02', '0 0 + 0 -', 'Law: additions to the Imagawa kana mokuroku (1553); Integration weak: Mikawa lost to Ieyasu after Okehazama (1560).',
  '法令：《今川假名目录》追加（1553年）；整合为弱：桶狭间（1560年）后三河失于家康。')
Q('P01572-02', '+ 0 + 0 0', 'Order: no revolt in Kai under Shingen; Law: the Kōshū hatto no shidai (1547); the other tests ordinary.',
  '秩序：信玄治下甲斐无叛乱；法令：《甲州法度之次第》（1547年）；余项一般。')
Q('P00748-03', '- 0 0 - -', 'Order, Succession and Integration weak: the khanate divided between Shah Khan and Muhammad.',
  '秩序、更替与整合为弱：汗国分裂于沙汗与穆罕默德之间。')
Q('P01578-01', '0 0 0 0 0', 'Tests ordinary: ending the kanrei system and ruling from its own castles is a change of regime (G10); no test stands out.',
  '五项皆属一般：废管领、据己城以治属政权更迭（G10）；无一项突出。')
Q('P01380-05', '0 + 0 0 0', 'Administration: the new Borpatrogohain office and frontier governors; the other tests ordinary: one strong test.',
  '行政：新设大帕特拉戈海因及边境总督；余项一般：仅一项为强。')
Q('P00467-03', '- 0 0 - 0', "Order weak: Prithviraj's sons fought one another; Succession weak: poisonings and usurpations.",
  '秩序为弱：普里特维拉吉诸子相攻；更替为弱：毒杀与篡位相继。')
Q('P00576-06', '0 0 0 0 0', 'Tests ordinary: Maldeo ruled a large realm through his nobles, who left him before Sammel (1544).',
  '五项皆属一般：马尔德奥经贵族治广土，萨梅尔之战（1544年）前贵族离去。')
Q('P00782-06', '- 0 0 0 -', 'Order weak: Kamran took Kabul three times (1545-1553); Integration weak: the princes held their own lands.',
  '秩序为弱：卡姆兰三据喀布尔（1545—1553年）；整合为弱：诸王子各据其地。')
Q('P00713-05', '0 0 0 - 0', 'Succession weak: the Bhoi kings killed rival heirs and set up a puppet; the other tests ordinary.',
  '更替为弱：博伊诸王杀对立嗣子，立傀儡；余项一般。')
Q('P01381-07', '- 0 0 - -', 'Order, Succession and Integration weak: puppet sultans set up by rival noble houses at war.',
  '秩序、更替与整合为弱：交战之贵族世家所立之傀儡苏丹。')
Q('P01379-01', '0 - 0 0 0', 'Administration weak: Baz Bahadur left the army and revenue to his officers; the other tests ordinary.',
  '行政为弱：巴兹·巴哈杜尔将军队与税收委之于官员；余项一般。')
Q('P00713-06', '0 0 0 0 -', 'Integration weak: the usurper Mukunda Deva faced a rebel feudatory; the other tests ordinary.',
  '整合为弱：篡位者穆昆达·德瓦面对叛乱封臣；余项一般。')
Q('P00327-16', '0 0 0 - 0', "Succession weak: Sdach Korn's usurpation and civil war (1512-1525) before Ang Chan I; the other tests ordinary.",
  '更替为弱：斯达·恭篡位与内战（1512—1525年），至安赞一世；余项一般。')
Q('P00774-01', '0 0 0 - 0', 'Succession weak: rulers murdered in succession struggles; the other tests ordinary.',
  '更替为弱：统治者于继承之争中遇害；余项一般。')
Q('P01606-02', '0 0 0 - 0', 'Succession weak: Sawlon murdered and the confederation divided; the other tests ordinary.',
  '更替为弱：思伦遇刺，联盟分裂；余项一般。')
Q('P00618-08', '- 0 0 - -', 'Order, Succession and Integration weak: depositions, a foreign king (1546-1551) and an interregnum.',
  '秩序、更替与整合为弱：屡废国王，外国君主（1546—1551年），继以空位。')
Q('P00783-01', '0 + 0 0 -', 'Administration: the bureaucracy and triennial examinations kept from the Lê; Integration weak: the south lost to the Lê loyalists (1533).',
  '行政：沿用黎朝官僚与三年一试；整合为弱：南方失于黎朝复辟派（1533年）。')
Q('P00611-04', '- 0 0 0 -', "Order and Integration weak: a claimant's revolt held Pegu alone for two years.",
  '秩序与整合为弱：一位争位者之叛乱仅据勃固两年。')
Q('P02008-06', '0 0 0 0 -', 'Integration weak: the towns and bishoprics went their own way after the Reformation; the other tests ordinary.',
  '整合为弱：宗教改革后诸城与诸主教区各行其是；余项一般。')
Q('P00734-04', '- 0 0 - 0', 'Order and Succession weak: rival khans fought for the city.',
  '秩序与更替为弱：诸汗争城。')
Q('P00716-05', '0 0 0 - 0', 'Succession weak: pro-Moscow and pro-Crimean factions set up and drove out khans; the other tests ordinary.',
  '更替为弱：亲莫斯科与亲克里米亚之派系立逐诸汗；余项一般。')
Q('P00432-13', '0 + 0 0 0', "Administration: the crown took the church's lands and set bailiffs over the provinces; Dacke's rising (1542-1543) put down: one strong test.",
  '行政：王室收教会土地，诸省设执行官；达克之乱（1542—1543年）被平：仅一项为强。')
Q('P02183-06', '0 0 0 0 -', 'Integration weak: Casale and Montferrat resisted the Gonzaga governors; the other tests ordinary.',
  '整合为弱：卡萨莱与蒙费拉托抗拒贡扎加之总督；余项一般。')
Q('P02080-03', '0 0 0 - 0', 'Succession weak: kingship contested within the O\'Donnell kin and kings often killed.',
  '更替为弱：王位于奥唐奈宗族内争夺，国王常遭杀害。')

SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z, k='size': ('C', e, z, 'D10', k)
T31 = lambda e, z, k='g31': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='most': ('C', e, z, 'D10', k)
REST_CELLS = {
 'P00602-12': {'cult': ('C', 'Churches and manuscripts burnt are losses, not the D row (§4.3 D asks for a mainly oral culture).', '教堂与写本遭焚为损失，非D档（§4.3 D指以口述为主之文化）。', 'D10', 'row'),
               'soc': SOCC('Massacres and forced conversions in the occupied provinces are recorded without a toll of about a tenth (G9.2).', '被占诸省有屠杀与强迫改宗之记载，然无约十分之一死亡之计数（G9.2）。', 'notoll')},
 'P00701-08': {'tech': T31('The walls of Harar (Nur, 1550s) are Military and building (G3.1): the ordinary toolkit of its age.', '哈勒尔城墙（努尔，1550年代）属军事与建筑（G3.1）：当世通行技术。')},
 'P00740-05': {'econ': ECC('A war economy is a label (G10); Fez and its farmland in the ordinary way.', '战时经济属标签（G10）；非斯及其农田如常。', 'lab'),
               'mil': ('D', 'Beaten by the Saadians at Wadi al-Abid (1536) and Derna (1545), the sultan taken (§4.2 D: invader named).', '败于萨阿德王朝于阿比德河（1536年）与德尔纳（1545年），苏丹被俘（§4.2 D：写明侵夺者）。', 'D10', 'overrun'),
               'soc': SOCC('The war with the Saadians is named; no famine or toll of about a tenth recorded (G9).', '写明与萨阿德王朝之战；未见饥荒或约十分之一之死亡（G9）。', 'notoll')},
 'P02262-02': {'econ': ECC("Leather and cloth sold to Agadez and the north: an ordinary savanna market town (§4.1 C).", '皮革与布匹销往阿加德兹与北方：一般草原市镇（§4.1 C）。', 'row'),
               'cult': ('C', 'Judges sent from Timbuktu are received learning (G3): no work of its own of note.', '自廷巴克图所派之法官为传入之学问（G3）：本身无著名之作。', 'D10', 'g3')},
 'P00731-04': {'cult': ('B', "Timbuktu's Sankore scholars kept teaching and writing under the askias: a regional centre of learning.", '廷巴克图桑科尔学者在诸阿斯基亚治下继续讲学著述：区域学术中心。', 'D9', 'row')},
 'P02464-01': {'mil': MILC('Repelled Ponce de León (1513, 1521): held its own against the invaders (§4.2 C).', '击退庞塞·德莱昂（1513、1521年）：守土以拒入侵者（§4.2 C）。', 'held'),
               'cult': ('C', 'The Key Marco carvings and shell mounds were older works (G4.2): no work of the phase of note.', '基马可木雕与贝冢乃前代之作（G4.2）：本期无著名之作。', 'D10', 'g42')},
 'P01432-01': {'econ': ECC('Raids from the montaña; small or poor is not a breakdown (G2).', '自山林出击劫掠；狭小贫瘠不等于崩坏（G2）。'),
               'soc': SOCC("Manco's war and flight to Vilcabamba are named; no toll of about a tenth in its lands is recorded (G9.2).", '写明曼科之战与避走比尔卡班巴；本境无约十分之一死亡之记载（G9.2）。', 'notoll')},
 'P01432-02': {'econ': ECC('A small forest province; small or poor is not a breakdown (G2).', '林中小省；狭小贫瘠不等于崩坏（G2）。'),
               'mil': MILC('A small army held Vilcabamba; it fell to Toledo only in 1572 (G4.1, §4.2 D).', '小军据守比尔卡班巴；迟至1572年方为托莱多所陷（G4.1、§4.2 D）。', 'noD')},
 'P01532-07': {'mil': MILC('Conquered by Ladakh only at the end (1630, G4.1).', '迟至阶段末方为拉达克所征服（1630年，G4.1）。'),
               'soc': SOCC('The quarrel over the Jesuit mission is politics, not livelihoods (G9); no famine of a tenth recorded.', '围绕耶稣会传教之争属政治，非生计（G9）；未见十分之一之饥荒。', 'rep')},
 'P00770-04': {'cult': ('B', "The Twelve Muqam assembled at Abdurashid's court: a distinctive form of its own land; the Tarikh-i Rashidi was written in Kashmir (G3).", '阿卜杜拉希德宫廷整理十二木卡姆：本土之独特形式；《拉失德史》成于克什米尔（G3）。', 'D10', 'attr')},
 'P01574-03': {'mil': MILC('Failed at Toda (1543); the coup and the Mōri conquest (1557) are Governance and the end (G4.1).', '败于富田（1543年）；政变与毛利之征服（1557年）属治理并在阶段末（G4.1）。', 'civ'),
               'cult': ('C', 'Hosting Xavier and Kyoto courtiers is not a work of its own (G3); no work of the phase of note.', '接待沙勿略与京都公卿非自身之作（G3）；本期无著名之作。', 'D10', 'g3')},
 'P01579-02': {'soc': SOCC('Commoners in the leagues and temple-town privileges are political facts, not livelihood facts (G9.3).', '平民参与一揆与寺内町特权属政治事实，非生计事实（G9.3）。', 'liv')},
 'P01538-01': {'cult': ('C', 'Chinese and White Lotus refugees at Hohhot; the Tibetan Buddhist conversion came after 1571 (G4.2).', '汉人与白莲教徒避居呼和浩特；皈依藏传佛教在1571年后（G4.2）。', 'D9', 'g42')},
 'P00748-03': {'mil': MILC('The war between the brothers is Governance (G3.1); conquered by Yarkent only at the end (1570, G4.1).', '兄弟之战属治理（G3.1）；迟至阶段末方为叶尔羌所征服（1570年，G4.1）。', 'civ')},
 'P01578-01': {'cult': ('C', 'Renga patronage and tolerating the first missions are one court\'s taste, not works of its own (G3, G10).', '赞助连歌、容许早期传教乃一廷之好，非自身之作（G3、G10）。', 'D10', 'lab')},
 'P01576-01': {'econ': ECC('The Iwami silver mine came only in 1562, at the end (G4.1): an ordinary economy before it.', '石见银山迟至1562年方得，在阶段末（G4.1）：此前为一般经济。', 'most')},
 'P01380-05': {'econ': ECC('Chutia smiths and artisans absorbed: crafts in common use, an ordinary economy (§4.1 C).', '吸收楚蒂亚铁匠与工匠：工艺通行，一般经济（§4.1 C）。', 'row'),
               'cult': ('C', 'Hindu titles and Vaishnava patronage beside the Ahom cult are labels (G10): no work of note.', '阿洪崇拜之外兼用印度教尊号、赞助毗湿奴派属标签（G10）：无著名作品。', 'D10', 'lab')},
 'P00576-06': {'econ': ECC("Revenue of a wide realm is a measure of size (G2); caravan routes through the Thar in the ordinary way.", '广土之税入乃规模之度（G2）；塔尔沙漠商路如常。', 'size')},
 'P01378-01': {'mil': MILC('Submitted to Sher Shah without battle (1542) at the end (G4.1); held Malwa before.', '阶段末（1542年）不战而降舍尔沙（G4.1）；此前据马尔瓦。')},
 'P00782-06': {'mil': MILC("Kabul won back with Safavid troops (1545) and Delhi only at the end (1555, G4.1): held its own.", '借萨法维之兵收复喀布尔（1545年），德里迟至阶段末（1555年，G4.1）：守土自保。', 'most'),
               'cult': ('B', "Mir Sayyid Ali and Abd al-Samad joined Humayun's court: one court's atelier, the seed of Mughal painting (A test, 3).", '米尔·赛义德·阿里与阿卜杜·萨马德入胡马雍宫廷：一廷之画坊，莫卧儿绘画之始（A的检验第3项）。', 'D10', 'court')},
 'P01728-02': {'econ': ECC("Garha's wealth and elephants are known from the Mughal booty (Akbarnama): plunder is not productivity (§4.1).", '加尔哈之财富与战象见于莫卧儿之战利品（《阿克巴本纪》）：掠获非生产力（§4.1）。', 'booty')},
 'P00713-06': {'mil': MILC('Overrun by the Karrani army under Kalapahad only at the end (1568, G4.1).', '迟至阶段末方为卡拉帕哈德所率之卡拉尼军所侵夺（1568年，G4.1）。')},
 'P00153-23': {'econ': ECC("Panduranga's ports traded with Malay, Portuguese and Chinese ships: an ordinary economy (§4.1 C).", '潘杜兰加诸港与马来、葡萄牙及中国船通商：一般经济（§4.1 C）。', 'row')},
 'P02471-01': {'tech': T31('The walled kraton of Wolio is Military (G3.1); boat building in common use: the ordinary toolkit of its age.', '沃利奥之围墙王城属军事（G3.1）；造船通行：当世通行技术。')},
 'P00618-08': {'mil': MILC('Fell to Bayinnaung only at the end (1558, G4.1); the foreign king of 1546-1551 is Governance.', '迟至阶段末方为莽应龙所陷（1558年，G4.1）；1546—1551年之外国君主属治理。')},
 'P01634-03': {'econ': ECC('Limited evidence; its trade passed through Aceh and Johor: small or poor is not a breakdown (G2).', '证据有限；其贸易经亚齐与柔佛：狭小贫瘠不等于崩坏（G2）。', 'def')},
 'P00783-01': {'cult': ('C', 'Triennial examinations are Governance (G3.1); Mạc ceramics are trade: no work of letters of note.', '三年一试属治理（G3.1）；莫朝陶瓷属贸易：无著名文学作品。', 'D10', 'g31')},
 'P01627-02': {'mil': MILC('Katarabumi resisted Ternate and the Portuguese from a fort until 1551, the end: held its own (G4.1).', '卡塔拉布米据堡抗特尔纳特与葡萄牙人至1551年阶段末：守土自保（G4.1）。', 'held')},
 'P02008-06': {'mil': MILC('Collapsed in the Livonian War only at the end (Ergeme, 1560; G4.1).', '迟至阶段末方于利沃尼亚战争中崩溃（埃尔格梅，1560年；G4.1）。')},
 'P00716-05': {'econ': ECC("The Volga trade, drawn to Moscow's fairs: crafts and jewellery in the ordinary way (§4.1 C).", '伏尔加贸易为莫斯科集市所夺：工艺与首饰如常（§4.1 C）。', 'row')},
 'P01424-03': {'econ': ECC('A capital of some 200,000 is a measure of size (G2); grain and silk under heavy taxes: an ordinary economy.', '约二十万人之都城乃规模之度（G2）；谷物与丝绸，赋税沉重：一般经济。', 'size'),
               'cult': ('B', "The first conservatories of music (Santa Maria di Loreto, 1537) and Toledo's city works: a regional centre.", '最早之音乐学院（洛雷托圣母院，1537年）与托莱多之城市工程：区域中心。', 'D9', 'row')},
 'P00719-04': {'mil': MILC("Francesco Maria I commanded Venice's army: his career, not the duchy's arms (G3).", '弗朗切斯科·马里亚一世统率威尼斯军：乃其个人事业，非公国之兵（G3）。', 'svc')},
 'P00787-06': {'tech': T31('Bastioned fortification is Military (G3.1): the ordinary toolkit of its age.', '棱堡筑城属军事（G3.1）：当世通行技术。')},
 'P01422-03': {'mil': MILC('A militia and imperial protection; never overrun (§4.2 D asks for overrunning or a patron).', '民兵与帝国保护；未遭侵夺（§4.2 D指遭侵夺或赖庇护者）。', 'noD')},
 'P02183-06': {'econ': ECC('A rich court is a label (G10); wool and Po farming of an ordinary Italian state.', '富庶之宫廷属标签（G10）；毛纺与波河农耕，为一般意大利邦国之经济。', 'lab')},
 'P02217-01': {'soc': SOCC('War, plague and lost revenue are named; no toll of about a tenth for the duchy is recorded (G9.2).', '写明战乱、瘟疫与税入损失；公国无约十分之一死亡之记载（G9.2）。', 'notoll')},
 'P00702-13': {'mil': ('D', 'France held the duchy from 1536 to 1559; the duke kept only Nice, Aosta and Vercelli (§4.2 D: invader named).', '法国占据公国（1536—1559年）；公爵仅保尼斯、奥斯塔与韦尔切利（§4.2 D：写明侵夺者）。', 'D10', 'overrun'),
               'soc': SOCC('War and occupation are named; no famine or toll of about a tenth recorded (G9.2).', '写明战乱与占领；未见饥荒或约十分之一之死亡（G9.2）。', 'notoll')},
 'P00517-10': {'econ': ECC('A rump of hill towns around Montalcino; small or poor is not a breakdown (G2).', '蒙塔尔奇诺周围之残余山镇；狭小贫瘠不等于崩坏（G2）。'),
               'soc': SOCC('Refugees from the siege of Siena are named; no famine or toll of about a tenth recorded in Montalcino (G9.2).', '写明锡耶纳围城之难民；蒙塔尔奇诺无饥荒或约十分之一死亡之记载（G9.2）。', 'notoll')},
}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
for _sid in ('P00517-10',):
    t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], t[3], ('siena_siege_1555',))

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

# The second session of E07 = phases with their mid-year from 1530 up to, not including, 1565 (anchor 18 left for the close; Joseon 1506-1592 already on 4.2)
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 1530 <= (int(p["start"]) + int(p["end"])) / 2 < 1565
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1', '4.2', '4.3'))
assert len(SCOPE) == 168, len(SCOPE)
assert len(FIRST) == 65 or PROBE, len(FIRST)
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


