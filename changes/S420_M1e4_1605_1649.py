"""S420 — Stage M1e-4: re-grade of the phases with their mid-year from 1605 up to, not including, 1650 (ladder era
E07, fourth of eight M1e sessions) under rubric v4.3.

Scope (roadmap Stage M1, M1e; S416 D0-D5 a). 189 phases have their mid-year from 1605 to 1649; anchor 8 (the Mughals
1556-1707) is left for the M1e close (S416 D2), so 188 rows are rewritten. First set, all six dimensions read: 62 phases
(the S416 list without the anchor), six of them ladder rungs (Kanem-Bornu 1570-1645, Ming 1572-1644, Ayutthaya
1584-1629, the Safavids under Abbas I, Poland-Lithuania 1569-1648, the Dutch Republic 1588-1648). The other 126 follow by
rule. Every touched row records rubric 4.3 and a note naming the session, the Governance tests and the G8.3 result, each
changed or re-worded cell with its decision and reason, and the source keys (Xuhui's standing instruction, S379). This
file keeps the earlier sessions' rule tables (copied from S419_M1e3_1565_1604.py) and adds its own.

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-04-S420-M1e4-1605-1649.md):
  D1  Military, the A test: A kept for Castile 1598-1665, Sweden, the Safavids under Abbas I and the Dutch; A->B for
      Kanem-Bornu, Ayutthaya, Poland-Lithuania (rungs), Matamba, Ahom, Aceh, Mataram, the Nguyen, Bavaria; B->C where a
      defence was held or the height came at the end; C->D with the patron or invader named.
  D2  Economy: Ming B->A (the rung); A kept for Golconda (diamonds and Masulipatnam's chintz), the Safavids x2, the
      Dutch S; A->B or C for one resource or plunder (Ayutthaya, Poland-Lithuania, Sale).
  D3  Culture: A kept for Ming, the Safavids under Abbas I, Castile, England, the Dutch, the Spanish Netherlands;
      A->B for one court, school or two artists (Kanem-Bornu, Bijapur, Madurai, Thanjavur, Poland-Lithuania, the
      Safavids 1629-1666, Lorraine).
  D4  Technology: A kept only for the Dutch; B->C for guns, forts, fleets and received crafts; science stays B.
  D5  Governance, first set: every line in the five-test form, grade by G8.3 (Venice B->A, Ahom A->C, Thalun A->B,
      many B->C on one strong test or a label).
  D6  Social welfare: Venice B->D (the plague of 1630-1631); Castile, Ming, Austria and Bavaria D kept by G9.2 reading 1;
      Ethiopia D->C; the Safavids 1629-1666, Ahom and Transylvania B->C.
  D7  The rungs: Kanem-Bornu, Ming, Ayutthaya (Technology C, for the close), Poland-Lithuania to the ladder; the
      Safavids under Abbas I and the Dutch at it.
  D8  Long phases: no split; "Long phase:" notes for the Hawaiian kingdom 1490-1725 and Maui 1500-1783.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (126 phases): Governance on the five tests; the Italian plagues of 1630-1631 and 1656-1657 read by
      G9.2 reading 1 (Tuscany, Parma, Naples, Genoa, Sardinia D; Sicily C).
  D11 Versions: rows record 4.3.
Run from the repo root:  python changes/S420_M1e4_1605_1649.py   then  python scripts/validate.py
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

# ---------------------------------------------------------------- S419 additions (M1e-3, era E07, rubric 4.3)
SES = 'S419'
PART = 'M1e-3'
RUBRIC = '4.3'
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
RUBRIC = '4.3'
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

# ================================================================ FIRST SET (62 phases; anchor 8, the Mughals, left for the close)
FIRST = {}
# ---- Africa
P('P00301-10', '0 + + 0 0', "Administration: Idris Alooma's appointed officials and standing musketeers; Law: qadi courts beside customary justice (Ibn Furtu); the rest ordinary.",
  '行政：伊德里斯委任官员并设常备火枪兵；法令：设卡迪法庭以辅习惯法（伊本·富尔图）；余项一般。', {
  'econ': ('B', "Ngazargamu's trade across the Sahara to Tripoli in slaves and horses: first of the central Sudan, below the world's leaders (the rung).", '加扎尔加穆经撒哈拉通的黎波里之奴隶与马匹贸易：中苏丹之首，未及世界领先者（阶梯）。', 'D2', 'rungE7f'),
  'mil': ('B', 'Turkish-trained musketeers and campaigns from Kano to the Bulala: first of the central Sudan, short of the Ottomans (the rung).', '土耳其教练之火枪兵，征战自卡诺至布拉拉：中苏丹之首，不及奥斯曼（阶梯）。', 'D1', 'rungE7f'),
  'cult': ('B', "Ibn Furtu's chronicles and Bornu's scholars: a centre of Islamic learning, not taken up across a macro-region (the rung).", '伊本·富尔图之编年史与博尔努学者：伊斯兰学术中心，未为一大区域所取（阶梯）。', 'D3', 'rungE7f'),
  'tech': ('C', 'Muskets and Turkish instructors were received and used as others used them (G3.1): the ordinary toolkit (the rung).', '火枪与土耳其教官皆为传入，用法同于他处（G3.1）：当世通行技术（阶梯）。', 'D4', 'rungE7f'),
  'soc': SOCK('Slaves raided from the south; drought and dearth named, no famine or toll of about a tenth recorded.', '自南方掳奴；写明旱灾与歉收，未见约十分之一之饥荒或死亡。')})
P('P00679-07', '0 0 0 - 0', 'Succession weak: six kings in nineteen years, Garcia I deposed and Ambrósio I killed (1631); the other tests ordinary.',
  '更替为弱：十九年六王，加西亚一世被废，安布罗西奥一世遇害（1631年）；余项一般。', {
  'econ': ('B', 'Nzimbu shell money, raffia cloth and copper traded through Luanda: first of west-central Africa, far below the leaders.', '贝币、酒椰布与铜经罗安达贸易：中西非之首，远不及领先者。', 'D2', 'lead'),
  'mil': ('C', 'Mbanda Kasi (1622) threw back a Portuguese invasion: one battle, a defence held (§4.2 C).', '姆班达卡西（1622年）击退葡萄牙入侵：一战而已，守土自保（§4.2 C）。', 'D1', 'held'),
  'cult': ('B', "Churches, a Jesuit college at São Salvador and the first Kikongo catechism (1624): one court's Catholicism.", '教堂、圣萨尔瓦多耶稣会学院与首部刚果语教义问答（1624年）：一廷之天主教。', 'D3', 'court'),
  'tech': ('C', 'Portuguese letters and schooling were received; raffia weaving and copper in common use (G3.1): the ordinary toolkit.', '葡萄牙文字与学校为传入；酒椰织造与铜器通行（G3.1）：当世通行技术。', 'D4', 'adopt'),
  'soc': SOCK('Nobles, free villagers and slaves sold to Luanda; no famine or toll of about a tenth recorded.', '贵族、自由村民与售往罗安达之奴隶；未见饥荒或约十分之一之死亡。')})
P('P00602-14', '- 0 0 0 -', "Order weak: risings of Yaqob's party, Yolyos (1617) and Lasta (1628-1632); Integration weak: the south lost to the Oromo.",
  '秩序为弱：雅各布党、约柳斯与拉斯塔（1628—1632年）相继起事；整合为弱：南方失于奥罗莫人。', {
  'mil': ('B', 'Beat the Oromo, Sennar (1619) and the Agaw: first among its neighbours, not level with the leaders (A test, 2).', '败奥罗莫人、森纳尔（1619年）与阿高人：称雄邻近，未及领先者（A的检验第2项）。', 'D1', 'peer'),
  'cult': ('B', "Páez's palace and churches at Gorgora and Ge'ez translations of Catholic works: distinctive, read within the empire (§4.3 B).", '派斯于戈尔戈拉所建宫殿与教堂及天主教著作之吉兹语译本：独特而限于境内（§4.3 B）。', 'D3', 'g31'),
  'tech': ('C', "Páez's two-storey stone palace is a building, credited under Culture; lime mortar was a received craft (G3.1).", '派斯之两层石宫属建筑，计入文化；石灰砂浆乃传入之工艺（G3.1）。', 'D4', 'g31'),
  'soc': ('C', 'The faith war is named, 8,000 peasants killed in 1632; no famine or toll of about a tenth recorded (G9.2).', '写明宗教战争（1632年八千农民被杀）；未见饥荒或约十分之一之死亡（G9.2）。', 'D6', 'livd')})
P('P00704-04', '0 0 0 0 0', 'Tests ordinary: Muzura ruled tributary polities through kin chiefs; no strength or failure is recorded.',
  '五项皆属一般：穆祖拉经亲族酋长统治纳贡诸邦；未见突出或失败之记载。', {
  'econ': ('B', 'Ivory and iron hoes sold down the Zambezi to the Portuguese: one trade, first among its neighbours (S416 D5).', '象牙与铁锄沿赞比西河售予葡萄牙人：一项贸易，称首邻近（S416 D5）。', 'D2', 'oneres'),
  'mil': ('B', 'Conquered Lundu (1622) and struck at Quelimane (1629): first among its neighbours, not among the leaders (A test, 2).', '征服伦杜（1622年），进袭克利马内（1629年）：称雄邻近，未及领先者（A的检验第2项）。', 'D1', 'peer')})
P('P00722-04', '0 0 0 0 0', 'Tests ordinary: a king with a small court and district chiefs; Benero killed in a revolt is named.',
  '五项皆属一般：国王与小朝廷及区酋；写明贝内罗死于叛乱。', {
  'cult': ('C', 'Churches and baptised kings are a label (G10): no work of its own is named.', '教堂与受洗之王属标签（G10）：未见自身之作。', 'D3', 'lab')})
P('P02355-01', '0 0 0 0 0', 'Tests ordinary: a sultan with a council of patrician lineages under the Portuguese customs house.',
  '五项皆属一般：苏丹与世家议会，受葡萄牙税关节制。', {
  'econ': ('B', "Ivory, gold and cloth through Pate's harbour: a rich trade centre (§4.1 B).", '象牙、黄金与布匹经帕泰港输运：富庶之商贸中心（§4.1 B）。', 'D2', 'fact'),
  'tech': ('C', 'Coral-stone mosques are Culture and dhows a received craft (G3.1): the ordinary toolkit.', '珊瑚石清真寺属文化，单桅帆船乃传入之工艺（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P02249-01', '0 0 0 0 -', "Integration weak: the kasbah's Hornacheros and the town fought in the 1630s; the elected diwan otherwise ordinary.",
  '整合为弱：1630年代卡斯巴之奥尔纳切罗人与城民相攻；民选迪万余项一般。', {
  'econ': ('C', "Corsair prizes and ransoms are raids, credited under Military (G3.1); the port's own trade was ordinary.", '海盗所获与赎金属劫掠，计入军事（G3.1）；港口本身贸易一般。', 'D2', 'conq'),
  'mil': ('B', 'Corsair raids reached Iceland (1627) and the Channel: reach above the ordinary, no fleet to match the powers (§4.2 B).', '海盗远袭冰岛（1627年）与英吉利海峡：投射超乎一般，然无可敌列强之舰队（§4.2 B）。', 'D1', 'peer'),
  'cult': ('C', 'Spanish-speaking Morisco settlers are a label (G10): no work of the republic is named.', '说西班牙语之摩里斯科移民属标签（G10）：未见本共和国之作。', 'D3', 'lab'),
  'tech': ('C', "Seafaring and the kasbah's walls are Military or received crafts (G3.1): the ordinary toolkit.", '航海与卡斯巴城墙属军事或传入之工艺（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('C', 'Feuds between the communities are political; no famine or toll of about a tenth recorded (G9).', '社群纷争属政治；未见饥荒或约十分之一之死亡（G9）。', 'D6', 'rep')})
P('P00801-02', '- 0 0 - -', 'Order weak: Kabasa sacked and the king fled to Kindonga; Succession weak: Njinga\'s claim contested; Integration weak: sobas went over to Portugal.',
  '秩序为弱：卡巴萨被劫，王逃至金东加；更替为弱：恩津加继位受争；整合为弱：索巴倒向葡萄牙。', {
  'econ': ('D', 'Kabasa sacked (1617-1621) and thousands carried off: a breakdown inside the phase (§4.1 D).', '卡巴萨遭劫（1617—1621年），数千人被掳：本阶段内崩坏（§4.1 D）。', 'D2', 'fact'),
  'mil': ('D', 'Portuguese and Imbangala armies sacked Kabasa and installed Hari a Kiluanje (§4.2 D: invaders named).', '葡萄牙与因班加拉军劫掠卡巴萨，扶立哈里（§4.2 D：写明侵夺者）。', 'D1', 'overrun'),
  'soc': SOCK('Slave raids for the Atlantic trade are named; bondage before 1800 is not D by itself, and no toll of a tenth is measured.', '写明为大西洋贸易之掳奴；1800年前人身依附本身不构成D，亦无十分之一死亡之计数。')})
P('P02374-02', '0 0 0 0 0', 'Tests ordinary: Njinga ruled Matamba and her Ndongo followers through Imbangala captains; no strength is recorded.',
  '五项皆属一般：恩津加经因班加拉将领统治马坦巴与恩东戈部众；未见突出之记载。', {
  'econ': ('C', 'Captives sold to the Dutch and Portuguese came from raids, credited under Military (G3.1): an ordinary economy.', '售予荷葡之俘虏得自劫掠，计入军事（G3.1）：一般经济。', 'D2', 'conq'),
  'mil': ('B', "Njinga's wars took Matamba and beat the Portuguese at Kombi (1647): first among her neighbours, not among the leaders.", '恩津加征战取马坦巴，于孔比败葡萄牙人（1647年）：称雄邻近，未及领先者。', 'D1', 'peer'),
  'cult': ('C', "The Capuchin mission came at the end and Njinga's fame is later legend (G4.2): no work of the phase.", '嘉布遣会传教在阶段末，恩津加之名乃后世传说（G4.2）：本阶段无著名作品。', 'D3', 'g42')})
P('P02262-03', '0 0 0 0 0', 'Tests ordinary: a dated king list at Katsina; the slaves sent to Bornu at each accession are tribute, Military (G3.1).',
  '五项皆属一般：卡齐纳有纪年王表；每逢即位向博尔努送奴乃贡赋，属军事（G3.1）。', {
  'econ': ('B', "The caravan trade grew at Kano's expense: a rich trade centre (§4.1 B).", '商队贸易渐夺卡诺之利：富庶之商贸中心（§4.1 B）。', 'D2', 'fact'),
  'cult': ('B', "Dan Marina's verse and the Katsina scholars: one city's learning, a regional centre (A test, 3).", '丹·马里纳之诗与卡齐纳学者：一城之学，区域中心（A的检验第3项）。', 'D3', 'one')})
# ---- The Americas
P('P02464-02', '0 0 0 0 0', 'Tests ordinary: a royal lineage held the kingship at Calos through the century; no failure is recorded.',
  '五项皆属一般：王族世守卡洛斯之王位；未见失败之记载。', {
  'soc': ('C', 'The slave raids that broke the kingdom came at the end (1704-1711, G4.1); no earlier toll of about a tenth recorded.', '致王国崩溃之掳奴袭击在阶段末（1704—1711年，G4.1）；此前未见约十分之一之死亡。', 'D6', 'endD')})
P('P02468-01', '0 0 0 0 0', "Tests ordinary: Canonicus and Miantonomi as joint chief sachems; Miantonomi's death (1643) did not break the people.",
  '五项皆属一般：卡诺尼克斯与米安托诺米共为大酋长；米安托诺米之死（1643年）未致部族分裂。', {
  'econ': ('B', 'Wampum from Narragansett Bay served as the money of the New England fur trade: first among its neighbours (G1).', '纳拉甘西特湾所产贝珠为新英格兰毛皮贸易之通货：称首邻近（G1）。', 'D2', 'lead'),
  'mil': ('B', 'The largest force of southern New England, unbroken by the Pequot War: first among its neighbours (A test, 2).', '新英格兰南部最大之武力，未为佩科特战争所损：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'soc': ('C', 'Spared the epidemic of 1616-1619; the smallpox of 1633 is named, no toll of about a tenth recorded.', '未遭1616—1619年之疫；写明1633年天花，未见约十分之一之死亡。', 'D6', 'notoll')})
# ---- East Asia
P('P00664-08', '0 + 0 0 0', "Administration: Zhang Juzheng's audits and the single-whip tax, though offices went unfilled under Wanli; Order weak only from 1628 (G4.1).",
  '行政：张居正考成法与一条鞭法，虽万历朝官缺不补；秩序仅自1628年后为弱（G4.1）。', {
  'econ': ('A', 'Jiangnan silk and porcelain drew much of the world\'s silver: with the Mughals and the Dutch, a leading economy of its age.', '江南丝绸与瓷器吸纳世界白银之大宗：与莫卧儿、荷兰并为当世领先之经济。', 'D2', 'rungE7f'),
  'mil': ('B', 'Won the wars in Ningxia, Korea (1592-1598) and Bozhou, then lost Liaodong from Sarhu (1619): B for most years (the rung).', '胜于宁夏、朝鲜（1592—1598年）与播州，后自萨尔浒（1619年）失辽东：多数年份为B。', 'D1', 'rungE7f'),
  'cult': ('A', 'Journey to the West, The Peony Pavilion and Dong Qichang\'s painting, read and copied from Korea to Japan: with Isfahan and Rome.', '《西游记》《牡丹亭》与董其昌之画，自朝鲜至日本传读仿效：与伊斯法罕、罗马并列。', 'D3', 'cmp'),
  'tech': ('B', "Li Shizhen's Bencao Gangmu (1596), Xu Guangqi's agronomy and the Tiangong Kaiwu (1637): science above the ordinary (§4.4 B).", '《本草纲目》（1596年）、徐光启农学与《天工开物》（1637年）：科学高于一般（§4.4 B）。', 'D4', 'sciB'),
  'soc': ('D', 'Famines, the epidemics of 1633-1644 in the north and the rebel wars killed millions; the phase ran on after they began.', '饥荒、1633—1644年北方疫病与流寇之战致数百万人死亡；阶段于其后延续。', 'D6', 'mingt')})
P('P00816-01', '+ + + + +', 'Order: peace after Osaka (1615); Administration and Law: magistrates and the Buke shohatto; Succession: Hidetada and Iemitsu by rule; Integration: alternate attendance.',
  '秩序：大阪（1615年）后太平；行政与法令：奉行与武家诸法度；更替：秀忠、家光依制；整合：参勤交代。', {
  'mil': ('B', 'Took Osaka from the Toyotomi (1615) with some 200,000 men and crushed Shimabara (1638): no foreign war, §4.2 B.', '以约二十万之众取大阪灭丰臣（1615年），平岛原（1638年）：无对外战争，§4.2 B。', 'D1', 'row'),
  'soc': ('C', "The Kan'ei famine (1640-1643) killed 50,000-100,000, under a tenth (G9.2); persecution of Christians is repression, not graded.", '宽永大饥荒（1640—1643年）死五万至十万，不及十分之一（G9.2）；迫害基督徒属镇压，不计入。', 'D6', 'notoll')},
  srcs=('kanei_famine',))
# ---- South Asia
P('P00750-03', '0 + 0 0 0', "Administration: Malik Ambar's survey and revenue settlement on measured land; Murtaza II a figurehead; the other tests ordinary.",
  '行政：马利克·安巴尔丈量土地定赋；穆尔塔扎二世徒具其名；余项一般。', {
  'econ': ('B', "Malik Ambar's settlement on measured land ended revenue farming: a notable fiscal innovation (§4.1 B).", '马利克·安巴尔按丈量田亩定赋，废包税：显著之财政创新（§4.1 B）。', 'D2', 'fact'),
  'mil': ('B', 'Guerrilla war held off the Mughals, and Bhatvadi (1624) beat the Mughals and Bijapur together: first among its neighbours.', '游击战拒莫卧儿，巴特瓦迪之役（1624年）败莫卧儿与比贾布尔联军：称雄邻近。', 'D1', 'peer'),
  'tech': DECT})
P('P00751-06', '0 0 0 0 0', "Tests ordinary: revenue offices and provincial governors; Shah Jahan's siege (1631) and the submission of 1636 did not break the state.",
  '五项皆属一般：税司与行省总督；沙贾汗之围（1631年）与臣服书（1636年）未致国裂。', {
  'econ': ('B', 'The cotton and pepper trade through Dabhol and Rajapur; conquest revenue is Military (G3.1): a rich economy below the leaders.', '棉布与胡椒经达博尔、拉贾普尔贸易；征服所得属军事（G3.1）：富庶之经济，未及领先者。', 'D2', 'g31'),
  'mil': ('B', 'Took the Nayak lands to Gingee (1649) after the Mughal peace: first among its southern neighbours, not among the leaders.', '与莫卧儿议和后南取纳亚克诸地至金吉（1649年）：称雄南方邻近，未及领先者。', 'D1', 'peer'),
  'cult': ('B', "The Gol Gumbaz and the court's painting: one court's works, not taken up by other peoples (A test, 3).", '戈尔古姆巴兹与宫廷绘画：一廷之作，未为他族所取（A的检验第3项）。', 'D3', 'court'),
  'tech': DECT,
  'soc': ('C', "The famine of 1630-1632 is named; no toll of about a tenth is recorded for Bijapur's own lands (G9.2).", '写明1630—1632年之大饥荒；比贾布尔境内未见约十分之一之死亡（G9.2）。', 'D6', 'notoll')})
P('P00775-07', '0 0 0 0 0', "Tests ordinary: revenue offices and provincial governors; tribute to the Mughals and Mir Jumla's Carnatic did not break the state.",
  '五项皆属一般：税司与行省总督；纳贡莫卧儿与米尔·朱姆拉自领卡纳提克未致国裂。', {
  'econ': ('A', "Kollur's diamonds and Masulipatnam's chintz, sold to Europe and Asia: with the Mughals' Gujarat and Bengal, a leading economy of its age.", '科卢尔钻石与默苏利珀德姆印花布销往欧亚：与莫卧儿之古吉拉特、孟加拉并为当世领先之经济。', 'D2', 'twoeco'),
  'mil': ('C', "Mir Jumla's Carnatic conquests, but tribute to the Mughals from 1636 and Hyderabad sacked (1656): held its own (§4.2 C).", '米尔·朱姆拉征服卡纳提克，然1636年起纳贡莫卧儿，海得拉巴遭劫（1656年）：守土自保。', 'D1', 'held'),
  'cult': ('B', 'The Qutb Shahi tombs, the buildings of Hyderabad and Telugu letters: distinctive and widely known (§4.3 B).', '库特卜沙希陵、海得拉巴诸建筑与泰卢固文学：独特而广为人知（§4.3 B）。', 'D3', 'fact'),
  'tech': DECT,
  'soc': ('C', 'The famine of 1630-1631 on the Coromandel coast is named; no toll of about a tenth recorded for the kingdom (G9.2).', '写明1630—1631年科罗曼德尔海岸之饥荒；全国未见约十分之一之死亡（G9.2）。', 'D6', 'notoll')})
P('P00786-04', '0 0 0 0 0', "Tests ordinary: the palayakkarars held the provinces; the break with Vijayanagara and Bijapur's tribute did not break the state.",
  '五项皆属一般：帕拉亚卡拉尔领诸省；脱离毗奢耶那伽罗与向比贾布尔纳贡未致国裂。', {
  'econ': ('C', "Revenues spent on buildings measure the court's means (G2); delta farming and coast trade in the ordinary way.", '以税入兴建乃宫廷财力之度（G2）；三角洲农耕与沿海贸易如常。', 'D2', 'size'),
  'mil': ('C', "Beat Mysore; Bijapur's invasions and tribute came late (1650s, G4.1): held its own.", '败迈索尔；比贾布尔之侵与纳贡在后期（1650年代，G4.1）：守土自保。', 'D1', 'held'),
  'cult': ('B', "The Tirumala Nayak Mahal and the Meenakshi temple halls: one court's buildings, not taken up by other peoples.", '提鲁马拉纳亚克宫与米纳克希神庙诸殿：一廷之建筑，未为他族所取。', 'D3', 'court')})
P('P00789-04', '0 0 0 0 0', 'Tests ordinary: Nayaka rule through palegars and ministers; Toppur (1616) and the Jaffna venture did not break the state.',
  '五项皆属一般：纳亚克经帕莱加尔与大臣统治；托普尔之败（1616年）与贾夫纳之役未致国裂。', {
  'econ': ('B', 'Kaveri delta rice and the Danish grant of Tranquebar (1620): intensive farming with trading towns (§4.1 B).', '高韦里三角洲稻作与特兰奎巴赐予丹麦（1620年）：集约农业与商埠（§4.1 B）。', 'D2', 'fact'),
  'cult': ('B', "Raghunatha's Telugu poetry and Govinda Dikshita's music theory: one court's works, not taken up by other peoples (A test, 3).", '拉古纳塔之泰卢固诗与戈文达·迪克希塔之乐论：一廷之作，未为他族所取（A的检验第3项）。', 'D3', 'court')})
P('P01380-06', '0 + 0 - +', 'Administration: khel registers of all adult males (1609); Integration: Kamrup held; Succession weak: kings deposed in 1641-1648 and 1670-1681.',
  '行政：凯尔簿册录成年男子（1609年）；整合：据卡姆鲁普；更替为弱：1641与1670年代诸王被废。', {
  'econ': ('C', 'The paik registers are Governance (G3.1); wet-rice farming with little money or trade: an ordinary economy.', '派克簿册属治理（G3.1）；水稻农耕，少用货币与贸易：一般经济。', 'D2', 'g31'),
  'mil': ('B', 'Threw back the Mughals at Samdhara and Saraighat (1671), though Mir Jumla held Garhgaon (1662-1663): first among its neighbours.', '于萨姆达拉与萨赖加特（1671年）击退莫卧儿，然米尔·朱姆拉曾据加尔冈（1662年）：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', 'The Buranji chronicles and Assamese at court: distinctive, read within the kingdom (§4.3 B).', '布兰吉编年史与阿萨姆语入朝：独特而限于境内（§4.3 B）。', 'D3', 'fact'),
  'tech': GUNS('River fleets, brick forts and guns', '河上舰队、砖堡与火器'),
  'soc': ('C', 'Paik service and the absorption of hill peoples are labour and policy, not livelihood facts (G9.3); no famine recorded.', '派克役与吸纳山民属劳役与政策，非生计事实（G9.3）；未见饥荒。', 'D6', 'liv')})
P('P01386-04', '0 0 0 0 0', 'Tests ordinary: Shivasimha ruled Kathmandu and his son Patan through pradhans and kajis; no failure is recorded.',
  '五项皆属一般：希瓦辛哈治加德满都，其子治帕坦，经普拉丹与卡吉；未见失败。', {
  'econ': ('B', 'The Tibet trade and silver coins struck for Lhasa: a rich trade centre (§4.1 B).', '西藏贸易与为拉萨铸银币：富庶之商贸中心（§4.1 B）。', 'D2', 'fact'),
  'mil': ('C', 'Took Patan from its noble houses (1597): one city taken, a local campaign (§4.2 C).', '自贵族手中取帕坦（1597年）：取一城，局部战事（§4.2 C）。', 'D1', 'row'),
  'cult': ('B', 'Newar temples, metalwork and woodcarving at Kathmandu and Patan: distinctive and widely known (§4.3 B).', '加德满都与帕坦之尼瓦尔神庙、金属与木雕：独特而广为人知（§4.3 B）。', 'D3', 'g31'),
  'tech': ('C', 'Metal-casting, brick and woodcarving are art, credited under Culture (G3.1): the ordinary toolkit.', '金属铸造、砖构与木雕属艺术，计入文化（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('B', 'Guthi trusts kept temples, rest-houses and water spouts: public works above the ordinary (§4.6 B).', '古蒂信托维护神庙、客舍与水嘴：公共工程高于一般（§4.6 B）。', 'D6', 'fact')})
P('P01743-02', '0 0 0 0 0', 'Tests ordinary: a hereditary raja with kajis and local chiefs; no strength or failure is recorded.',
  '五项皆属一般：世袭拉贾与卡吉、地方酋长；未见突出或失败之记载。', {
  'econ': ('C', 'Salt from Tibet bartered for hill grain: the transit trade of an ordinary hill economy (§4.1 C).', '以山地谷物易西藏之盐：一般山地经济之转口贸易（§4.1 C）。', 'D2', 'row'),
  'mil': ('B', 'Overlord of Lo and the Baise kingdoms of the western hills: first among its neighbours (A test, 2).', '为洛与西部山地拜塞诸国之宗主：称雄邻近（A的检验第2项）。', 'D1', 'peer')})
# ---- Southeast Asia
P('P00655-10', '+ + 0 - +', 'Order: the Burmese expelled; Administration: provinces under governors sent from the capital; Integration held; Succession weak: killings of 1610-1611 and 1628-1629.',
  '秩序：逐缅军；行政：诸省由京派总督治理；整合维持；更替为弱：1610与1628年之杀戮。', {
  'econ': ('B', 'Dutch, Japanese and Chinese ships at the capital: a rich entrepôt, first of the mainland, below the leaders (the rung).', '荷兰、日本与中国船舶云集京城：富庶之商港，中南半岛之首，未及领先者（阶梯）。', 'D2', 'rungE7f'),
  'mil': ('B', 'Naresuan beat Burma (Nong Sarai, 1593) and campaigned to Pegu and Cambodia: first among its neighbours (the rung).', '纳黎萱败缅甸（农萨莱，1593年），远征勃固与柬埔寨：称雄邻近（阶梯）。', 'D1', 'rungE7f'),
  'cult': ('B', "Court ceremony, letters and temples renewed after the wars: one court's works, B as the ladder has it.", '战后宫廷礼仪、文学与佛寺复兴：一廷之作，依阶梯为B。', 'D3', 'rungE7f'),
  'tech': ('C', "Portuguese and Japanese gunners, cast cannon and brick forts are Military (G3.1); the ladder's B is listed for the M1e close.", '葡萄牙与日本炮手、铸炮与砖堡属军事（G3.1）；阶梯之B列入M1e收尾。', 'D4', 'rungXe')})
P('P00708-09', '0 + 0 0 -', "Administration: examinations and the Trịnh's parallel offices; Integration weak: the south held by the Nguyễn and Cao Bằng by the Mạc.",
  '行政：科举与郑主府并行之官署；整合为弱：南方为阮氏所据，高平为莫氏所据。', {
  'mil': ('B', 'Recovered Thăng Long from the Mạc and fielded large armies with Western cannon: first among its neighbours, short of the leaders.', '自莫氏收复升龙，以西洋火炮统大军：称雄邻近，未及领先者。', 'D1', 'peer'),
  'cult': ('B', "Confucian examinations and Alexandre de Rhodes's romanised Vietnamese (1651): distinctive, of later reach (§4.3 B).", '儒学科举与罗历山之越南语罗马字（1651年）：独特，影响在后（§4.3 B）。', 'D3', 'fact'),
  'tech': GUNS('European cannon and ships bought or copied', '购入或仿制之欧式火炮与船舶')})
P('P00709-06', '0 0 0 0 0', "Tests ordinary: royal power held the coast to Chittagong; Min Khamaung's accession (1612) did not break the state.",
  '五项皆属一般：王权及于至吉大港之沿海；明卡茂继位（1612年）未致国裂。', {
  'econ': ('B', 'Rice exports to the Dutch and the port of Chittagong: a rich trade centre (§4.1 B); slave raids count under Military.', '向荷兰人输出稻米与吉大港之贸易：富庶之商贸中心（§4.1 B）；掳奴计入军事。', 'D2', 'fact'),
  'mil': ('B', 'Sacked Pegu (1599), held the coast to Chittagong and raided Bengal for captives: first among its neighbours (A test, 2).', '劫勃固（1599年），据至吉大港之沿海，袭孟加拉掠人：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'cult': ('B', "Bengali poetry at Thiri Thudhamma's court (Daulat Qazi) and the Mrauk-U temples: one court's works (A test, 3).", '提里·修达摩宫廷之孟加拉语诗（达乌拉特·卡齐）与谬杭佛寺：一廷之作（A的检验第3项）。', 'D3', 'court'),
  'tech': BURT})
P('P00723-06', '0 0 0 - 0', 'Succession weak: two royal lineages fought over the throne in quick changes; a Spanish garrison held the island from 1606.',
  '更替为弱：两王系争位，更迭频繁；1606年起西班牙驻军据岛。', {
  'econ': ('B', "Cloves of Tidore and Ternate, the world's only large source: one resource, B at most (S416 D5).", '蒂多雷与特尔纳特之丁香为世上唯一大宗产地：一项资源，至多B（S416 D5）。', 'D2', 'oneres')})
P('P00743-05', '0 0 0 0 0', "Tests ordinary: an old king under Mataram's overlordship; no revolt or broken succession is recorded.",
  '五项皆属一般：老王受马打蓝宗主；未见叛乱或继位中断。', {
  'mil': PATRON('A vassal of Mataram, fighting Sumedang and Ciamis at Agung\'s command (1618-1619)', '为马打蓝之附庸，奉阿贡之命征苏梅当与夏米斯（1618—1619年）'),
  'cult': ('B', "Islamic schooling at the court and Cirebon's batik and court arts: distinctive and widely known (§4.3 B).", '宫廷伊斯兰教育与井里汶蜡染及宫廷艺术：独特而广为人知（§4.3 B）。', 'D3', 'fact')})
P('P00747-06', '0 0 0 0 0', "Tests ordinary: Hamzah's gains in Sulawesi and Seram are vassal rule (G8.1); the island divided between Spanish and Dutch forts.",
  '五项皆属一般：哈姆扎于苏拉威西与斯兰之所得为附庸统治（G8.1）；本岛为西荷两国堡垒所分。', {
  'econ': ('B', "Cloves of Ternate and Tidore, the world's only large source, sold to the VOC: one resource, B at most (S416 D5).", '特尔纳特与蒂多雷之丁香为世上唯一大宗产地，售予东印度公司：一项资源，至多B（S416 D5）。', 'D2', 'oneres'),
  'mil': ('B', 'Hamzah extended its rule in Sulawesi and Seram (1627-1648) with Dutch help: first among its neighbours (A test, 2).', '哈姆扎借荷兰之助扩张于苏拉威西与斯兰（1627—1648年）：称雄邻近（A的检验第2项）。', 'D1', 'peer')})
P('P00755-05', '0 + + 0 0', "Administration: Iskandar Muda's appointed war chiefs over the uleebalang; Law: the Adat Meukuta Alam; the other tests ordinary.",
  '行政：伊斯坎达尔·穆达委任将领节制乌勒巴朗；法令：《默库塔阿拉姆习惯法》；余项一般。', {
  'mil': ('B', "Iskandar Muda's fleets took Pahang, Kedah and Sumatra's coasts, but lost before Malacca (1629): first among its neighbours.", '伊斯坎达尔·穆达之舰队取彭亨、吉打与苏门答腊沿海，然败于马六甲城下（1629年）：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', "Hamzah Fansuri's mystical verse and ar-Raniri's works: read in neighbouring courts, a regional centre (§4.3 B).", '哈姆扎·范苏里之神秘诗与拉尼里之著作：为邻近诸廷所读，区域中心（§4.3 B）。', 'D3', 'fact'),
  'tech': GUNS('Cannon cast with Ottoman gunners and great war galleys', '奥斯曼炮手协铸之火炮与大型战舰')})
P('P00800-06', '0 0 0 0 0', 'Tests ordinary: Abu al-Mafakhir and his regents; wide diplomacy is not one of the tests (G8).',
  '五项皆属一般：阿布·马法希尔与其摄政；广泛外交非检验项（G8）。', {
  'econ': ('B', "Pepper and Java's first large sugar plantations: an export economy above the ordinary (§4.1 B).", '胡椒与爪哇首批大型糖园：高于一般之出口经济（§4.1 B）。', 'D2', 'fact'),
  'mil': ('C', "Held off Batavia's blockades; Tanara (1650) came at the end (G4.1): a defence held (§4.2 C).", '抵御巴达维亚之封锁；塔纳拉之战（1650年）在阶段末（G4.1）：守土而已（§4.2 C）。', 'D1', 'held'),
  'cult': ('C', "The sultan's title from Mecca (1638) is a label (G10): no work of the court is named.", '得自麦加之苏丹称号（1638年）属标签（G10）：未见宫廷之作。', 'D3', 'lab'),
  'tech': JAVT})
P('P00810-05', '0 0 0 0 0', "Order ordinary: the risings of Pati (1627) and Giri (1636) crushed; the coastal bupatis held under Agung; no strength recorded.",
  '秩序一般：帕蒂（1627年）与吉里（1636年）之乱皆平；沿海诸布帕蒂受阿贡节制；未见突出。', {
  'econ': ('C', 'Tribute of the conquered ports is Military (G3.1); the coastal trade was ruined by the wars: an ordinary rice economy.', '所征港口之贡属军事（G3.1）；沿海贸易为战争所毁：一般稻作经济。', 'D2', 'conq'),
  'mil': ('B', 'Took Surabaya (1625), Madura and most of Java, but failed twice before Batavia (1628-1629): first among its neighbours.', '取泗水（1625年）、马都拉与爪哇大部，然两攻巴达维亚不克（1628—1629年）：称雄邻近。', 'D1', 'peer'),
  'cult': ('B', 'The Javanese calendar (1633) and the Imogiri royal tombs: distinctive, used within Java (§4.3 B).', '爪哇历（1633年）与伊莫吉里王陵：独特，行于爪哇境内（§4.3 B）。', 'D3', 'fact'),
  'tech': JAVT})
P('P00819-04', '0 0 0 0 0', 'Tests ordinary: an elected sultan and crown prince; no revolt or broken succession is recorded.',
  '五项皆属一般：推举之苏丹与王储；未见叛乱或继位中断。', {
  'econ': ('B', "Batang Hari pepper made it Sumatra's second port after Aceh (1616): one export, B at most (S416 D5).", '巴当哈里河之胡椒使其为苏门答腊仅次于亚齐之港（1616年）：一项出口，至多B。', 'D2', 'oneres')})
P('P00917-06', '+ + 0 0 0', 'Order: no revolt in Đàng Trong; Administration: tax registers and the military colonies of the south; the other tests ordinary.',
  '秩序：塘中无叛乱；行政：赋税簿册与南方屯田；余项一般。', {
  'econ': ('B', "Hội An's Chinese and Japanese trade paid for the war: a rich trade centre (§4.1 B).", '会安之中日贸易支撑战费：富庶之商贸中心（§4.1 B）。', 'D2', 'fact'),
  'mil': ('B', 'Beat seven Trịnh offensives from the Đồng Hới walls and pressed on Cambodia: first among its neighbours (A test, 2).', '据洞海城墙击退郑军七次进攻，并南逼柬埔寨：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'tech': ('C', 'The Phường Đúc foundry cast cannon with Portuguese help: a received craft for arms (G3.1).', '坊铸以葡萄牙人之助铸炮：传入之军工技艺（G3.1）。', 'D4', 'adopt')})
P('P01608-03', '0 0 0 - 0', 'Succession weak: Anaukpetlun killed by his son (1628); the other tests ordinary as the kingdom was rebuilt.',
  '更替为弱：阿那毕隆为其子所弑（1628年）；重建之际余项一般。', {
  'mil': ('B', 'Retook Syriam from de Brito (1613), the Shan states and Lan Na: first among its neighbours (A test, 2).', '自德布里托手中收复沙廉（1613年），并取掸邦与兰纳：称雄邻近（A的检验第2项）。', 'D1', 'peer')})
P('P01608-04', '+ + + 0 0', "Order: peace under Thalun; Administration: the revenue inquest of 1635 and appointed governors; Law: the court's law books; the rest ordinary.",
  '秩序：他隆在位太平；行政：1635年之户口调查与委任总督；法令：朝廷律书；余项一般。', {
  'econ': ('C', 'Farming recovered around Ava; prosperity is a label (G10): an ordinary economy.', '阿瓦一带农业恢复；繁荣属标签（G10）：一般经济。', 'D2', 'lab'),
  'cult': ('B', "Thalun's Kaunghmudaw pagoda and law books: distinctive works of one court (§4.3 B).", '他隆之贡慕陶佛塔与律书：一廷之独特作品（§4.3 B）。', 'D3', 'fact')})
P('P01629-03', '0 + 0 0 0', "Administration: Karaeng Matoaya's ministry and dated annals; the Bugis kingdoms are vassals (G8.1); the other tests ordinary.",
  '行政：马托阿亚之辅政与纪年编年史；布吉斯诸国为附庸（G8.1）；余项一般。', {
  'econ': ('B', 'Makassar, the free port of eastern Indonesia for spices, rice and cloth: a rich trade centre below the leaders (§4.1 B).', '望加锡为印尼东部香料、稻米与布匹之自由港：富庶之商贸中心，未及领先者（§4.1 B）。', 'D2', 'fact'),
  'tech': GUNS('Firearms, cannon and brick forts', '火器、火炮与砖堡')})
P('P01629-04', '0 + 0 0 0', "Administration: Pattingalloang's ministry and the dated annals; the other tests ordinary under the dual rule.",
  '行政：帕廷加隆辅政与纪年编年史；双王共治下余项一般。', {
  'econ': ('B', 'Makassar, the free port of eastern Indonesia against the VOC monopoly: a rich trade centre below the leaders (§4.1 B).', '望加锡为印尼东部抗衡东印度公司垄断之自由港：富庶之商贸中心，未及领先者（§4.1 B）。', 'D2', 'fact'),
  'cult': ('B', "Pattingalloang's library, translations and European globe: one scholar's learning (A test, 3).", '帕廷加隆之藏书、译著与欧洲地球仪：一学者之学（A的检验第3项）。', 'D3', 'one'),
  'tech': GUNS('Firearms, cannon and brick forts', '火器、火炮与砖堡')})
# ---- West Asia
P('P00721-06', '- 0 0 - 0', 'Order weak: feuds of the Al Watban and the Al Muqrin, Markhan killed (1653); Succession weak: short reigns ended by murder.',
  '秩序为弱：瓦特班与穆克林两支相攻，马尔汗被杀（1653年）；更替为弱：弑立相仍。', {
  'econ': SMALL('One oasis of dates and grain', '一片椰枣与谷物绿洲'),
  'mil': ('C', 'A small tribal force, never overrun or kept by tribute in these years (§4.2 D).', '部落小武力，此期未遭侵夺亦未纳贡（§4.2 D）。', 'D1', 'noD')})
P('P00730-05', '0 0 0 0 0', 'Tests ordinary: royal rule through the great noble houses; the wars with Mingrelia and Guria did not break the kingdom.',
  '五项皆属一般：经大贵族治国；与明格列利亚、古里亚之战未致国裂。', {
  'mil': PATRON('Under Ottoman overlordship from Amasya (1555), with Levan II of Mingrelia dominant over it', '阿马西亚和约（1555年）后受奥斯曼宗主，明格列利亚之列万二世凌驾其上')})
P('P00761-07', '+ + 0 + +', "Order: the Qizilbash revolts ended; Administration: crown provinces under ghulam governors; Succession: Safi by Abbas's designation (1629); Integration: Gilan to Hormuz held.",
  '秩序：红头军之乱平；行政：王领诸省由古拉姆总督治理；更替：萨菲依遗命继位；整合：吉兰至霍尔木兹。', {
  'econ': ('A', "The royal silk trade and Isfahan's bazaar: with the Mughals, Ming and the Dutch, a leading economy of its age.", '王室丝绸贸易与伊斯法罕巴扎：与莫卧儿、明、荷兰并为当世领先之经济。', 'D2', 'cmp'),
  'mil': ('A', 'Ghulam musketeers retook Tabriz (1603), Hormuz (1622) and Baghdad (1623): with the Ottomans and Mughals among the strongest.', '古拉姆火枪兵收复大不里士、霍尔木兹（1622年）与巴格达（1623年）：与奥斯曼、莫卧儿同列最强。', 'D1', 'cmp'),
  'cult': ('A', "Naqsh-e Jahan's mosques and Reza Abbasi's painting, taken up from Central Asia to India: a centre with Rome and Agra.", '伊斯法罕广场诸清真寺与礼萨·阿巴西之画，自中亚至印度皆取法：与罗马、阿格拉并列。', 'D3', 'cmp'),
  'tech': ('B', 'Court workshops of silk and carpet weaving, sought from Europe to India: crafts above the ordinary (the ladder).', '宫廷工坊之丝织与地毯，自欧洲至印度皆求购：工艺高于一般（阶梯）。', 'D4', 'rungE7f'),
  'soc': ('B', "Caravanserais, bridges and Isfahan's water channels built by the crown: public works above the ordinary (§4.6 B).", '王室所建商队驿站、桥梁与伊斯法罕水渠：公共工程高于一般（§4.6 B）。', 'D6', 'fact')})
P('P00761-08', '+ + 0 0 0', "Order: long peace after Zuhab (1639); Administration: Saru Taqi brought more provinces under the crown; Safi's purges of 1632 named.",
  '秩序：佐哈布和约（1639年）后长久太平；行政：萨鲁·塔基扩王领诸省；写明1632年之清洗。', {
  'econ': ('A', "The silk trade with the Dutch and English companies and Isfahan's market: with the Mughals and the Dutch, a leading economy.", '与荷英两公司之丝绸贸易及伊斯法罕市场：与莫卧儿、荷兰并为当世领先之经济。', 'D2', 'cmp'),
  'cult': ('B', "Mulla Sadra's and Mir Damad's School of Isfahan: one school of thought, read later in India and Iraq (A test, 3).", '穆拉·萨德拉与米尔·达马德之伊斯法罕学派：一学派，后为印度与伊拉克所读（A的检验第3项）。', 'D3', 'one'),
  'soc': ('C', 'Peace after Zuhab is not a livelihood fact (G9.3); no famine or toll of about a tenth recorded.', '佐哈布之后和平非生计事实（G9.3）；未见饥荒或约十分之一之死亡。', 'D6', 'liv')})
P('P01970-01', '0 0 0 0 0', 'Tests ordinary: hereditary princes over the nobility; independence from Mingrelia (c. 1615) won without breaking the house.',
  '五项皆属一般：世袭王公统领贵族；约1615年脱离明格列利亚而王室未裂。', {
  'cult': ('D', 'A mainly oral culture: no written work of the phase survives (§4.3 D).', '以口述文化为主：本阶段无书面作品传世（§4.3 D）。', 'D3', 'row')})
P('P01982-02', '0 0 0 0 0', 'Tests ordinary: emirs chosen within the house under Ottoman confirmation; the Ardalan occupation of Amadiya named.',
  '五项皆属一般：埃米尔由族内推选，经奥斯曼认可；写明阿尔达兰据阿马迪亚。', {
  'mil': PATRON('Ottoman vassals from Suleiman\'s time, Amadiya once held by Ardalan', '自苏莱曼时为奥斯曼附庸，阿马迪亚曾为阿尔达兰所据')})
# ---- Central and Eastern Europe
P('P00726-09', '- 0 0 0 0', "Order weak: the Bohemian estates' army before Vienna (1619) and the Upper Austrian peasants' war (1626); the other tests ordinary.",
  '秩序为弱：波希米亚等级军兵临维也纳（1619年），上奥地利农民战争（1626年）；余项一般。', {
  'mil': ('B', 'The imperial armies won White Mountain (1620) and beat Denmark (1626), then lost to Sweden: first among its neighbours.', '帝国军胜白山（1620年）、败丹麦（1626年），后负于瑞典：称雄邻近。', 'D1', 'peer'),
  'cult': ('C', 'Counter-Reformation churches and Jesuit schools in the common forms (G10): no work of note of the phase.', '反宗教改革之教堂与耶稣会学校循通行之式（G10）：本阶段无著名作品。', 'D3', 'lab'),
  'soc': ('D', "The Thirty Years' War reached its lands (1619, 1626, 1645) and the Empire lost a fifth of its people; the phase ran on.", '三十年战争及于其地（1619、1626、1645年），帝国约五分之一人口死亡；阶段延续其后。', 'D6', 'ywar2')},
  srcs=('thirty_years_toll',))
P('P00804-01', '0 0 + 0 +', "Law: the Crown Tribunal (1578) and the Third Lithuanian Statute (1588); Integration: the Union of Lublin held; Order ordinary: Zebrzydowski's rokosz.",
  '法令：王室法庭（1578年）与第三部立陶宛法典（1588年）；整合：卢布林联合维持；秩序一般。', {
  'econ': ('B', 'Grain from the Vistula to Amsterdam on serf labour: one export boom, B at most (S416 D5; the rung).', '维斯瓦河谷物以农奴之力输往阿姆斯特丹：一时之出口繁荣，至多B（S416 D5；阶梯）。', 'D2', 'rungE7f'),
  'mil': ('B', 'Kircholm (1605), Klushino (1610), Moscow taken and Khotyn held (1621): first among its neighbours, short of the leaders (the rung).', '基尔霍尔姆（1605年）、克卢希诺（1610年）、占莫斯科、守霍京：称雄邻近，未及领先者（阶梯）。', 'D1', 'rungE7f'),
  'cult': ('B', "The Warsaw Confederation's toleration, the Vilnius academy and Zamość: a Renaissance centre within its own lands (the rung).", '华沙联盟之宽容、维尔纽斯学院与扎莫希奇：文艺复兴之中心，影响限于本境（阶梯）。', 'D3', 'rungE7f'),
  'tech': ('B', "Sendivogius's chemistry (Novum Lumen Chymicum, 1604), read across Europe: science above the ordinary; hussars are Military (G3.1).", '森迪沃吉乌斯之化学（《化学新光》，1604年）为全欧所读：科学高于一般；翼骑兵属军事（G3.1）。', 'D4', 'sciB'),
  'soc': SOCK('Serfdom bound most peasants (G9.1); no famine or toll of about a tenth recorded before 1648.', '多数农民受农奴制约束（G9.1）；1648年前未见饥荒或约十分之一之死亡。')})
P('P00823-08', '0 + + 0 0', "Administration: Maximilian's privy council and treasury; Law: the Codex Maximilianeus (1616); the Swedish occupations did not break the state.",
  '行政：马克西米利安之枢密院与财库；法令：《马克西米利安法典》（1616年）；瑞典之占领未致国裂。', {
  'econ': ('D', 'The Swedish occupations (1632, 1646-1648) and the plague of 1634 ruined the land: a breakdown inside the phase (§4.1 D).', '瑞典之占领（1632、1646年起）与1634年之疫使土地荒废：本阶段内崩坏（§4.1 D）。', 'D2', 'fact'),
  'mil': ('B', "Tilly's Catholic League army won White Mountain, Stadtlohn and Lutter, then lost Breitenfeld (1631): first among its neighbours.", '蒂利之天主教联盟军胜白山、施塔特洛恩与卢特，后败于布赖滕费尔德（1631年）：称雄邻近。', 'D1', 'peer'),
  'cult': ('C', 'Counter-Reformation Munich in the common forms (G10): no work of note of the phase.', '反宗教改革之慕尼黑循通行之式（G10）：本阶段无著名作品。', 'D3', 'lab'),
  'soc': ('D', "The Swedes (1632, 1646-1648) and the plague of 1634 struck Bavaria; the Empire lost a fifth, and the phase ran on.", '瑞典军（1632、1646年起）与1634年之疫重创巴伐利亚；帝国失约五分之一人口，阶段延续。', 'D6', 'ywar2')},
  srcs=('thirty_years_toll',))
P('P00600-05', '0 + + 0 0', "Administration: the prikazy and the census of 1646; Law: the Ulozhenie (1649); Moscow's riots (1648, 1662) and Razin named, Order ordinary.",
  '行政：衙门与1646年户口调查；法令：《会典》（1649年）；莫斯科骚乱与拉辛之乱，秩序一般。', {
  'econ': ('B', 'Siberian furs with the Archangel trade and the great fairs: one export with growing fairs, B (S416 D5).', '西伯利亚毛皮、阿尔汉格尔斯克贸易与大集市：一项出口兼集市之兴，B（S416 D5）。', 'D2', 'oneres'),
  'soc': SOCK('Serfdom bound most peasants (G9.1); the plague of 1654-1655 is named, no toll of about a tenth recorded for the realm.', '多数农民受农奴制约束（G9.1）；写明1654—1655年之疫，全国未见约十分之一之死亡。')})
P('P00718-06', '0 0 0 - 0', "Succession weak: khans set up and deposed by the Porte, and Mehmed III's war on it (1624-1628); the other tests ordinary.",
  '更替为弱：可汗由高门废立，穆罕默德三世与之交战（1624—1628年）；余项一般。', {
  'econ': ('C', 'Raids and the Caffa slave market are plunder, credited under Military (G3.1); herding and farming in the ordinary way.', '劫掠与卡法奴隶市场属掠夺，计入军事（G3.1）；牧农如常。', 'D2', 'conq'),
  'cult': ('B', "Gazi II Giray's Turkic and Persian verse, read at Istanbul: one court's letters (A test, 3).", '加齐二世格来之突厥语与波斯语诗，传诵于伊斯坦布尔：一廷之文（A的检验第3项）。', 'D3', 'court')})
P('P00827-04', '0 0 0 0 0', 'Tests ordinary: taishis over the uluses under Kho Orluk and Daichin; no failure is recorded.',
  '五项皆属一般：和鄂尔勒克与书库尔岱青治下各台吉领兀鲁思；未见失败。', {
  'mil': ('B', 'Drove the Nogais from the Volga grasslands (1634) and raided Kabarda: first among its neighbours (A test, 2).', '逐诺盖人出伏尔加草原（1634年），进袭卡巴尔达：称雄邻近（A的检验第2项）。', 'D1', 'peer')})
# ---- Northern Europe
P('P00432-14', '+ + + + +', "Order: no revolt; Administration: Oxenstierna's colleges (1634); Law: the Svea Court of Appeal (1614); Succession by rule; Integration held.",
  '秩序：无乱；行政：院制（1634年）；法令：斯维亚上诉法院（1614年）；更替依制；整合维持。', {
  'econ': ('B', "Falun copper led Europe's output and Dutch capital built its ironworks: one resource with a second rising, B (S416 D5).", '法伦铜产冠于欧洲，荷兰资本兴建铁厂：一项资源兼另一项初兴，B（S416 D5）。', 'D2', 'oneres'),
  'mil': ('A', 'Gustav II Adolf won Breitenfeld (1631) and Charles X reached Copenhagen (1658): with Castile and France the strongest of its age.', '古斯塔夫二世胜布赖滕费尔德（1631年），卡尔十世逼哥本哈根（1658年）：与西、法同为最强。', 'D1', 'cmp'),
  'tech': ('C', 'Light field guns and drill are Military (G3.1); mining and ironworks with Walloon smiths were received crafts.', '轻型野战炮与操典属军事（G3.1）；采矿与铁工由瓦隆工匠传入。', 'D4', 'g31')})
# ---- Southern Europe
P('P00297-12', '+ + + + 0', 'Order: no revolt; Administration and Law: councils, magistracies and the Quarantie; Succession: doges elected by rule; Integration ordinary: the Uskoks named.',
  '秩序：无叛乱；行政与法令：诸议会、官署与四十人法庭；更替：总督依制选出；整合一般：写明乌斯科克人。', {
  'mil': ('C', 'Held Candia from 1645 and fought the Uskoks: a defence held for most of its years (§4.2 C).', '自1645年坚守坎迪亚，并与乌斯科克人交战：多数年份守土而已（§4.2 C）。', 'D1', 'held'),
  'cult': ('B', "Monteverdi at St Mark's and the first public opera house (1637): forms taken up later, B for most of the phase.", '蒙特威尔第执掌圣马可与首座公共歌剧院（1637年）：其式后为他处所取，多数年份为B。', 'D3', 'most'),
  'tech': ('B', "Galileo's telescope and Santorio's measurements at Padua, the Republic's university: science above the ordinary (§4.4 B).", '伽利略之望远镜与圣托里奥之测量，皆出自共和国之帕多瓦大学：科学高于一般（§4.4 B）。', 'D4', 'sciB'),
  'soc': ('D', 'The plague of 1630-1631 killed a third of Venice and 500,000-600,000 on the mainland; the phase ran on to 1669.', '1630—1631年之疫致威尼斯城三分之一、大陆领地五十至六十万人死亡；阶段延续至1669年。', 'D6', 'venp')},
  srcs=('italy_plague_1630',))
P('P00579-05', '0 0 0 0 0', "Tests ordinary: government by favourites and juntas; the revolts of Catalonia and Portugal (1640) lie outside Castile's territory (G8.1).",
  '五项皆属一般：宠臣与委员会执政；加泰罗尼亚与葡萄牙之叛（1640年）不在卡斯蒂利亚本土（G8.1）。', {
  'econ': ('C', 'Bankruptcies (1607, 1627, 1647) and vellón inflation beside the silver fleets: an ordinary economy on balance (§4.1 C).', '破产（1607、1627、1647年）与铜币通胀，然白银船队犹在：总体一般（§4.1 C）。', 'D2', 'row'),
  'mil': ('A', 'The Army of Flanders and the fleets held from Brazil to Breda until Rocroi (1643): with the Ottomans and Sweden the strongest.', '佛兰德斯军与舰队自巴西至布雷达，至罗克鲁瓦（1643年）方挫：与奥斯曼、瑞典同为最强。', 'D1', 'cmp'),
  'cult': ('A', 'Cervantes, Lope, Calderón and Velázquez, read and copied across Europe and the Americas: with Rome and Isfahan.', '塞万提斯、洛佩、卡尔德隆与委拉斯开兹，为欧洲与美洲所读所仿：与罗马、伊斯法罕并列。', 'D3', 'cmp'),
  'soc': ('D', "The plague of 1596-1601 killed about a tenth of Castile (MacKay), Seville's of 1647-1652 a quarter of the city; the phase ran on.", '1596年起之疫致卡斯蒂利亚约十分之一死亡（麦凯），塞维利亚1647年后死四分之一；阶段延续。', 'D6', 'casp')},
  srcs=('castile_plague_1596',))
P('P00633-09', '0 0 0 - 0', "Succession weak: princes raised and deposed at the Porte in quick succession; Gabriel Báthory's invasion (1610-1611) named.",
  '更替为弱：大公由高门迅速废立；写明加布里埃尔·巴托里之入侵（1610—1611年）。', {
  'econ': ('C', 'Tribute and the purchase of the throne are Military (G3.1); no famine or ruin of trade is recorded.', '贡赋与买位属军事（G3.1）；未见饥荒或贸易崩溃之记载。', 'D2', 'conq'),
  'mil': PATRON('A tributary of the Porte, invaded by Gabriel Báthory (1610-1611)', '向高门纳贡，曾遭加布里埃尔·巴托里入侵（1610—1611年）')})
P('P00646-07', '- 0 0 - 0', 'Order weak: the Magnate Wars brought Polish, Ottoman and Wallachian armies; Succession weak: the Movilă brothers and their sons fought for the throne.',
  '秩序为弱：豪族战争引来波兰、奥斯曼与瓦拉几亚之军；更替为弱：莫维勒兄弟及其子争位。', {
  'econ': ('C', 'Tribute and the purchase of the throne are Military (G3.1); no famine or ruin of trade is recorded.', '贡赋与买位属军事（G3.1）；未见饥荒或贸易崩溃之记载。', 'D2', 'conq'),
  'mil': PATRON('Installed by Zamoyski under Polish protection and overrun by Michael the Brave (1600)', '由扎莫伊斯基扶立而受波兰庇护，遭勇敢者米哈伊入侵（1600年）')})
P('P00787-01', '+ 0 + + 0', 'Order: Malta held from Valletta; Law: the statutes and chapters; Succession: grand masters elected by rule; the other tests ordinary.',
  '秩序：据瓦莱塔守马耳他；法令：章程与会议；更替：大团长依制选出；余项一般。', {
  'econ': ('C', "Corsairing is Military and Valletta's building Culture (G3.1); the island lived on imported grain: an ordinary economy.", '私掠属军事，瓦莱塔营建属文化（G3.1）；岛民仰赖进口粮食：一般经济。', 'D2', 'g31'),
  'tech': ('C', 'The Valletta bastions and the Cottonera lines are Military (G3.1): the ordinary toolkit beyond them.', '瓦莱塔棱堡与科托内拉防线属军事（G3.1）：此外为当世通行技术。', 'D4', 'g31')})
P('P02183-08', '- 0 0 - -', 'Order weak: the imperial siege and sack (1630); Succession weak: the Nevers claim contested; Integration weak: Montferrat fought over.',
  '秩序为弱：帝国军围城劫掠（1630年）；更替为弱：讷韦尔继承受争；整合为弱：蒙费拉为争夺之地。', {
  'mil': ('D', 'Imperial troops sacked Mantua (July 1630) while Spain and Savoy besieged Casale (§4.2 D: invaders named).', '帝国军劫掠曼托瓦（1630年7月），西班牙与萨伏依围卡萨莱（§4.2 D：写明侵夺者）。', 'D1', 'overrun'),
  'soc': ('D', 'The plague of 1630 and the imperial sack took a large share of the people: a short phase read on what it shows.', '1630年之疫与帝国军之劫掠致大量人口死亡：短阶段就其所见判读。', 'D6', 'itp')},
  srcs=('italy_plague_1630',))
P('P02213-04', '+ + 0 0 0', 'Order: peace under George I; Administration: princely domains and revenues managed; the 1657 Polish venture ended the phase.',
  '秩序：拉科齐一世在位太平；行政：经营王室领地与税收；1657年远征波兰终结本阶段。', {
  'econ': ('C', "A sound treasury from the Rákóczi estates measures the court's means (G2): mining and farming in the ordinary way.", '拉科齐领地之充实府库乃宫廷财力之度（G2）：采矿与农耕如常。', 'D2', 'size'),
  'mil': ('B', 'Won land in the Swedish alliance (Linz, 1645): first among its neighbours, not among the leaders (A test, 2).', '随瑞典结盟作战而得地（林茨和约，1645年）：称雄邻近，未及领先者（A的检验第2项）。', 'D1', 'peer'),
  'cult': ('B', 'Protestant colleges and presses, Comenius at Sárospatak (1650-1654): a centre of learning within its lands (§4.3 B).', '新教学院与印刷所，夸美纽斯讲学于沙罗什保陶克（1650年起）：境内之学术中心（§4.3 B）。', 'D3', 'fact'),
  'soc': ('C', 'Legal toleration of four received religions is a law, not a livelihood fact (G9.3).', '四教合法共存乃法律，非生计事实（G9.3）。', 'D6', 'liv')})
# ---- Western Europe
P('P00341-16', '- 0 0 0 0', "Order weak: the National Covenant (1638), the Bishops' Wars and Montrose's war (1644-1645); the Privy Council governed for an absent king.",
  '秩序为弱：民族盟约（1638年）、主教战争与蒙特罗斯之战；枢密院代缺席之王理政。', {
  'cult': ('B', "Drummond's verse and the universities of Aberdeen, St Andrews and Glasgow: distinctive learned culture (§4.3 B).", '德拉蒙德之诗与阿伯丁、圣安德鲁斯、格拉斯哥诸大学：独特之学术文化（§4.3 B）。', 'D3', 'fact'),
  'tech': ('B', "Napier's logarithms (1614), used across Europe for computation: science above the ordinary (§4.4 B).", '纳皮尔之对数（1614年），全欧用于计算：科学高于一般（§4.4 B）。', 'D4', 'sciT')})
P('P00487-04', '0 0 0 0 0', 'Tests ordinary: the Personal Rule (1629-1640) governed without parliament; civil war from 1642 came at the end (G4.1).',
  '五项皆属一般：亲政时期（1629—1640年）不召议会；1642年起之内战在阶段末（G4.1）。', {
  'cult': ('A', "The King James Bible, Bacon's philosophy and Jacobean drama, read across Europe: with Rome, Madrid and Amsterdam.", '钦定本圣经、培根之哲学与詹姆士一世时期戏剧，为全欧所读：与罗马、马德里、阿姆斯特丹并列。', 'D3', 'cmp')})
P('P00812-04', '+ + + 0 +', 'Order: no revolt after 1588; Administration: provincial taxes and the Wisselbank; Law: provincial courts; Integration: seven provinces held; the 1618 crisis settled.',
  '秩序：1588年后无乱；行政：各省税与汇兑银行；法令：各省法院；整合：七省维持，1618年危机得解。', {
  'econ': ('S', 'The Amsterdam Wisselbank (1609) and the VOC set the terms of trade from the Baltic to Japan: reach across civilisations.', '阿姆斯特丹汇兑银行（1609年）与东印度公司定波罗的海至日本之贸易规则：跨越文明。', 'D2', 'stest'),
  'mil': ('A', "Maurice's drilled army and fleets from Brazil to the Moluccas: with Spain and Sweden among the strongest.", '莫里斯之操练陆军与自巴西至摩鹿加之舰队：与西班牙、瑞典同列最强。', 'D1', 'cmp'),
  'cult': ('A', "Grotius's law, Hals and the young Rembrandt, and Dutch presses printing for all Europe: with Rome and Madrid.", '格劳秀斯之法学、哈尔斯与青年伦勃朗，及为全欧印书之荷兰书坊：与罗马、马德里并列。', 'D3', 'cmp'),
  'tech': ('A', 'The fluyt, wind-powered sawmills (1594) and the telescope (1608) gave a lasting edge in shipping: at the world frontier.', '福禄特船、风力锯木厂（1594年）与望远镜（1608年）带来航运上之持久优势：处世界前沿。', 'D4', 'cmp'),
  'soc': ('B', 'High literacy, town poor relief and orphanages in every city: livelihoods above the ordinary (§4.6 B).', '识字率高，各城有济贫与孤儿院：生计高于一般（§4.6 B）。', 'D6', 'fact')})
P('P02093-02', '0 0 0 0 0', 'Tests ordinary: the Estates set Nicole aside for Charles IV (1625), a contested transfer that did not break the duchy.',
  '五项皆属一般：等级会议废妮可而立查理四世（1625年），继承有争而公国未裂。', {
  'econ': ('C', "Prosperity before the war is a label (G10); salt, farming and Nancy's crafts in the ordinary way.", '战前之繁荣属标签（G10）；盐业、农耕与南锡之工艺如常。', 'D2', 'lab'),
  'mil': ('C', "Louis XIII's invasion (1632) and the fall of Nancy (1633) came at the end (G4.1).", '路易十三之入侵（1632年）与南锡陷落（1633年）在阶段末（G4.1）。', 'D1', 'most'),
  'cult': ('B', "Callot's etchings and La Tour's painting: two artists of one duchy, widely known, not a centre others took up (A test, 3).", '卡洛之蚀刻与拉图尔之画：一公国之二画家，名闻四方而非他人所宗之中心（A的检验第3项）。', 'D3', 'court')})
P('P02097-08', '0 0 0 0 0', 'Tests ordinary: governors-general for Madrid after Isabella (1633); the provinces held through the French war.',
  '五项皆属一般：伊莎贝拉之后（1633年）由总督代马德里治理；对法战争中诸省得保。', {
  'econ': ('B', 'Antwerp finance, Flemish linen and tapestry, though the Scheldt stayed closed: a rich economy below the leaders (§4.1 B).', '安特卫普金融、佛兰德斯亚麻与挂毯，虽斯海尔德河仍封：富庶之经济，未及领先者（§4.1 B）。', 'D2', 'fact'),
  'mil': ('C', "Breda (1625) was Spinola's Army of Flanders, credited to Castile (G3); the provinces held their ground (§4.2 C).", '布雷达（1625年）乃斯皮诺拉之佛兰德斯军，归于卡斯蒂利亚（G3）；诸省守土自保（§4.2 C）。', 'D1', 'g3'),
  'cult': ('A', 'Rubens, Van Dyck and Jordaens, whose Flemish Baroque was taken up from Madrid to London: with Rome and Amsterdam.', '鲁本斯、凡·戴克与约尔丹斯，其佛兰德斯巴洛克为马德里至伦敦所取法：与罗马、阿姆斯特丹并列。', 'D3', 'cmp')})

# ================================================================ THE REST, BY RULE (Governance cells other than C, C lines naming a weakness, and a few lines)
REST = {}
def Q(sid, tests, gov_en, gov_zh, cells=None, srcs=()):
    assert sid not in REST, sid
    REST[sid] = (tests, gov_en, gov_zh, cells or {}, srcs)
# -- Governance read on the five tests (B and D cells, and C lines naming a weakness)
Q('P00798-01', '0 + 0 + 0', 'Administration: titled governors rotated through the provinces; Succession: the heir passed through the provinces in turn; the rest ordinary.',
  '行政：受封总督轮治诸省；更替：储君依次历任诸省；余项一般。')
Q('P02251-01', '+ 0 0 + 0', 'Order: the deys held Tunis without revolt after 1591; Succession: Uthman Dey and Yusuf Dey ruled long and passed power in order.',
  '秩序：1591年后诸德伊据突尼斯无叛乱；更替：奥斯曼·德伊与优素福·德伊久在其位，权力有序交接。')
Q('P00806-01', '0 0 0 0 0', "Tests ordinary: Abipa's return to Oyo-Ile; a centralised government is a label (G10), and Odarawu's overthrow ended the phase.",
  '五项皆属一般：阿比帕重返老奥约；中央集权属标签（G10），奥达拉武被推翻终结本阶段。')
Q('P00711-09', '- 0 0 0 -', "Order weak: Matuzianhe's revolt; Integration weak: Barue and Manyika lost; the mutapa restored only with Portuguese musketeers.",
  '秩序为弱：马图齐安赫之叛；整合为弱：失巴鲁埃与曼伊卡；姆塔帕赖葡萄牙火枪兵方得复位。')
Q('P00766-08', '- 0 0 - -', "Order weak: rival sultans at Fez and Marrakesh and Abu Mahalli's rising; Succession and Integration weak: the realm split for 24 years.",
  '秩序为弱：非斯与马拉喀什对立之苏丹及阿布·马哈利之乱；更替与整合为弱：国土分裂二十四年。')
Q('P00766-09', '- 0 0 - -', "Order weak: Salé, Tazerwalt and the Dila'iya took the north; Succession weak: sultans murdered; Integration weak: rule shrank to Marrakesh.",
  '秩序为弱：萨累、塔泽瓦尔特与迪拉伊亚据北方；更替为弱：苏丹遇弑；整合为弱：统治缩至马拉喀什。')
Q('P00795-01', '0 0 0 - 0', 'Succession weak: damels killed or deposed in the 1670s and 1690s, late in the phase (G4.1); the other tests ordinary.',
  '更替为弱：1670与1690年代达梅尔被杀或被废，在阶段后期（G4.1）；余项一般。')
Q('P00803-03', '0 0 + 0 0', "Law: Karma Tenkyong's Sixteen Codes; the other tests ordinary under Gelug and Mongol pressure: one strong test (G8.3).",
  '法令：噶玛丹迥之十六法典；格鲁派与蒙古压力下余项一般：仅一项为强（G8.3）。')
Q('P00831-07', '0 + 0 0 +', 'Administration: the Six Ministries (1631) over the Eight Banners; Integration: Mongols and Han enrolled in banners; Succession settled in 1626 and 1643.',
  '行政：六部（1631年）统辖八旗；整合：蒙古与汉人编入旗籍；1626与1643年继位皆定。')
Q('P00835-04', '0 0 0 0 +', 'Integration: Kokonor, Kham and Tsang united under the Ganden Phodrang (1642); the other tests ordinary: one strong test.',
  '整合：青海、康区与后藏统于甘丹颇章（1642年）；余项一般：仅一项为强。')
Q('P00839-03', '- 0 0 - -', 'Order weak: Nanjing and Fuzhou lost within two years; Succession weak: rival courts of Longwu, Shaowu, Yongli and Lu; Integration weak.',
  '秩序为弱：两年内失南京与福州；更替为弱：隆武、绍武、永历与鲁王诸廷对立；整合为弱。', {
  'cult': ('C', 'Huang Zongxi, Gu Yanwu and Wang Fuzhi wrote their great works after the phase, under the Qing (G4.2).', '黄宗羲、顾炎武与王夫之之巨著皆成于本阶段之后、清朝治下（G4.2）。', 'D10', 'g42')})
Q('P00640-12', '- 0 0 - -', 'Order weak: civil war after Venkata II; Succession weak: Sriranga II murdered (1614); Integration weak: the nayakas went their own way.',
  '秩序为弱：文卡塔二世后之内战；更替为弱：斯里兰加二世遇害（1614年）；整合为弱：诸纳亚克自立。')
Q('P00690-04', '0 0 0 0 0', "Tests ordinary: Raja Wodeyar's new capital at Srirangapatna and low taxes are a label without a test (G10).",
  '五项皆属一般：拉贾·沃德亚尔迁都斯里兰加帕特纳及轻税属标签，无检验之实（G10）。')
Q('P00750-06', '- 0 0 - -', 'Order weak: Daulatabad surrendered (1633); Succession weak: Fath Khan murdered Burhan III; Integration weak: the forts lost to the Mughals.',
  '秩序为弱：道拉塔巴德投降（1633年）；更替为弱：法特汗弑布尔汉三世；整合为弱：诸堡失于莫卧儿。', {
  'econ': ('D', 'War and the great famine of 1630-1632 broke the economy inside the phase (§4.1 D).', '战争与1630—1632年之大饥荒使经济于本阶段内崩坏（§4.1 D）。', 'D9', 'fact')})
Q('P00765-03', '- 0 0 0 -', 'Order weak: wars among the poligars of Gingee and Chingleput; Integration weak: revenue farmers dealt with the Dutch on their own.',
  '秩序为弱：金吉与钦格尔普特诸波利加尔相攻；整合为弱：包税人自与荷兰人交易。')
Q('P00821-04', '0 + + 0 0', 'Administration: dzongs as the seats of district government; Law: the Tsa Yig code; the dual system of Je Khenpo and Desi set up.',
  '行政：宗堡为地方治所；法令：《察依》法典；确立杰堪布与第司之政教二元制。')
Q('P01741-03', '0 0 0 - 0', "Succession weak: disputes among the branches and Rani Gangadharalakshmi's regency; the other tests ordinary.",
  '更替为弱：诸支相争及甘加达拉拉克什米王后摄政；余项一般。')
Q('P00327-17', '- 0 0 - 0', 'Order weak: the Spanish-Cambodian war and kings installed from Ayutthaya; Succession weak: five kings in nine years.',
  '秩序为弱：西柬战争与阿瑜陀耶扶立之王；更替为弱：九年五王。')
Q('P00772-04', '0 + 0 0 +', 'Administration: royal shahbandars and the wax monopoly; Integration: Kudarat united the lower and upper valley and the coasts.',
  '行政：王室港务官与蜂蜡专营；整合：古达拉特统一上下河谷与沿海。')
Q('P00774-04', '0 0 0 + 0', "Succession: four queens followed each other in order until Raja Kuning's deposition (1651); the other tests ordinary: one strong test.",
  '更替：四女王依序相继，至拉惹昆宁被废（1651年）；余项一般：仅一项为强。')
Q('P00781-05', '0 0 0 0 0', 'Tests ordinary: the overlordship of Kotawaringin, Sukadana, Paser and Kutai is vassal rule (G8.1).',
  '五项皆属一般：对科塔瓦林京、苏卡达纳、帕塞尔与古戴之宗主属附庸统治（G8.1）。')
Q('P02471-02', '0 0 + + 0', 'Law: the Martabat Tujuh constitution (1610); Succession: sultans elected by the council of nobles under it; the rest ordinary.',
  '法令：《七级》宪章（1610年）；更替：苏丹依此由贵族议会推选；余项一般。')
Q('P00502-19', '+ 0 0 + 0', "Order: the 1576 constitution ended the nobles' feuds; Succession: doges elected every two years by rule; Vachero's plot (1628) failed.",
  '秩序：1576年宪制终结贵族之争；更替：总督每两年依制选出；瓦凯罗之谋（1628年）未成。')
Q('P02057-02', '- 0 0 0 -', "Order weak: faction war and Jenatsch's murders; Integration weak: the Valtellina lost to massacre and occupation (1620-1639).",
  '秩序为弱：派系战争与耶纳奇之谋杀；整合为弱：瓦尔泰利纳因屠杀与占领而失（1620—1639年）。')
Q('P00744-07', '- 0 0 - -', 'Order weak: civil war after 1619; Succession weak: the biy lost authority; Integration weak: uluses went over to Russia and the Kalmyks.',
  '秩序为弱：1619年后内战；更替为弱：比失其权威；整合为弱：诸兀鲁思归附俄国与卡尔梅克。')
Q('P00355-14', '- 0 0 - 0', "Order weak: the estates' revolt and war; Succession weak: Ferdinand deposed and Frederick V elected (1619).",
  '秩序为弱：等级起事与战争；更替为弱：废斐迪南而选腓特烈五世（1619年）。')
Q('P00440-05', '0 0 0 - 0', "Succession weak: short reigns and strife after Kutumbi; the other tests ordinary under Bornu's and the Jukun's pressure.",
  '更替为弱：库通比之后诸王短祚、纷争不息；博尔努与朱昆压迫下余项一般。')
Q('P00808-01', '0 0 0 - 0', 'Succession weak: imams overthrown in the feuds of the Harla and Arab factions; the other tests ordinary.',
  '更替为弱：哈尔拉派与阿拉伯派相争，伊玛目屡遭推翻；余项一般。')
Q('P00661-04', '0 0 0 - 0', "Succession weak: regencies and Giran Buri Jeleen's civil war over the throne; the other tests ordinary.",
  '更替为弱：摄政与吉兰·布里·杰林之争位内战；余项一般。')
Q('P02260-01', '0 0 0 - 0', 'Succession weak: askias deposed by their followers and by the pashas; the other tests ordinary.',
  '更替为弱：阿斯基亚为部众与帕夏所废；余项一般。')
Q('P02261-01', '0 0 0 - 0', 'Succession weak: pashas elected and deposed by the garrison factions; the other tests ordinary.',
  '更替为弱：帕夏由驻军派系推立与废黜；余项一般。')
Q('P00681-06', '0 0 0 - 0', "Succession weak: Gwanghaegun deposed in the Injo coup (1623) and Yi Gwal's revolt (1624); the other tests ordinary.",
  '更替为弱：仁祖反正废光海君（1623年），李适之乱（1624年）；余项一般。')
Q('P00657-04', '0 0 0 - 0', 'Succession weak: short reigns and court factions after Nokeo Koumane; the other tests ordinary.',
  '更替为弱：诺乔·古曼之后诸王短祚、朝中结党；余项一般。')
Q('P00665-05', '0 0 0 0 -', 'Integration weak: Sulu broke away and Luzon was lost to Spain; royal quarrels named; the other tests ordinary.',
  '整合为弱：苏禄脱离，吕宋失于西班牙；写明王室纷争；余项一般。')
Q('P02011-02', '0 0 0 - 0', 'Succession weak: Duke Wilhelm deposed by the Polish overlord (1616); the Formula regiminis (1617) then held.',
  '更替为弱：威廉公爵为波兰宗主所废（1616年）；其后《治理章程》（1617年）得以维持。')
Q('P00646-08', '0 0 0 - 0', 'Succession weak: the throne contested among the Movilă and Greek houses until Vasile Lupu (1634); the other tests ordinary.',
  '更替为弱：莫维勒家与希腊诸家争位，至瓦西里·卢普（1634年）；余项一般。')
Q('P02016-02', '0 0 0 0 -', 'Integration weak: the realm divided between the shamkhal and the krym-shamkhal; the other tests ordinary.',
  '整合为弱：国土分属沙姆哈尔与克里姆沙姆哈尔；余项一般。')
Q('P00733-09', '0 0 0 0 -', 'Integration weak: rival khans at Tashkent and in the grasslands until 1627; the other tests ordinary.',
  '整合为弱：至1627年塔什干与草原各有对立之汗；余项一般。')
Q('P00759-05', '0 0 0 - 0', "Succession weak: a Dulo faction against Sankre's house, and Bornu installed Aldawa Nanda (c. 1614); the other tests ordinary.",
  '更替为弱：杜洛一派与桑克雷家相争，博尔努扶立阿尔达瓦·南达（约1614年）；余项一般。')
Q('P01632-03', '- 0 0 0 0', 'Order weak: civil war before the move to Palopo (c. 1620); the other tests ordinary.',
  '秩序为弱：迁都帕洛波（约1620年）之前之内战；余项一般。')
Q('P00843-05', '0 0 0 - 0', 'Succession weak: short reigns; tribute to Mataram from 1641; the other tests ordinary.',
  '更替为弱：诸王短祚；1641年起向马打蓝纳贡；余项一般。')
Q('P00542-08', '0 0 0 - 0', 'Succession weak: short reigns after the father-to-son line ended (1641); the chiefs held trade and army.',
  '更替为弱：父子相承之系断绝（1641年）后诸王短祚；酋长掌贸易与军队。')
# -- Other cells read on the rules (grades and lines)
SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z, k='size': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='most': ('C', e, z, 'D10', k)
PATR = lambda e, z: ('D', e + ' (§4.2 D: patron named).', z + '（§4.2 D：写明宗主）。', 'D10', 'patron')
REST_CELLS = {
 'P00693-05': {'mil': ('D', 'Lost Wadai to its own rising and northern Darfur to the Keira (§4.2 D: invaders named).', '失瓦达伊于其自立，失达尔富尔北部于凯拉（§4.2 D：写明侵夺者）。', 'D10', 'overrun')},
 'P00766-08': {'soc': SOCC('Plague, famine and the Mahdist risings are named; no toll of about a tenth is recorded for these years (G9.2).', '写明瘟疫、饥荒与马赫迪派起事；此期未见约十分之一死亡之记载（G9.2）。', 'notoll')},
 'P02251-01': {'soc': SOCC('Land for the Andalusian refugees is policy, not a livelihood fact of most of the phase (G9.3); no famine recorded.', '安置安达卢斯难民属政策，非本阶段多数年份之生计事实（G9.3）；未见饥荒。', 'liv')},
 'P00806-01': {'econ': ECC('Farming, the trade to the north and salt from the coast: ordinary exchange (§4.1 C).', '农耕、北向贸易与沿海之盐：一般交换（§4.1 C）。', 'row')},
 'P02260-01': {'mil': MILC("Askia Nuh's guerrilla war held off the Moroccan musketeers: a defence held (§4.2 C).", '阿斯基亚·努赫之游击战拒摩洛哥火枪兵：守土而已（§4.2 C）。', 'held')},
 'P02261-01': {'tech': ('C', 'Firearms were received and used as others used them (G3.1): the ordinary toolkit.', '火器为传入，用法同于他处（G3.1）：当世通行技术。', 'D10', 'adopt')},
 'P02265-01': {'tech': ('C', 'The Tsoede bronzes are art, credited under Culture; glass beads a received craft (G3.1).', '措埃德青铜器属艺术，计入文化；玻璃珠乃传入之工艺（G3.1）。', 'D10', 'g31')},
 'P02287-02': {'mil': MILC('A traveller\'s "small but very warlike" (1620) is a phrase, not a campaign (G10).', '旅人所谓“小而极好战”（1620年）乃一语，非战役（G10）。', 'lab')},
 'P02453-02': {'mil': MILC("Killed Delgado's party and turned back the expeditions: a defence held (§4.2 C).", '杀德尔加多一行，击退远征：守土而已（§4.2 C）。', 'held')},
 'P02466-01': {'mil': MILC('Destroyed by the Haudenosaunee only at the end (1648-1649, G4.1).', '迟至阶段末方为豪德诺索尼所灭（1648—1649年，G4.1）。')},
 'P02467-01': {'soc': SOCC('The epidemic of 1616-1619 came before the phase (G4.2); no later toll of about a tenth is recorded.', '1616—1619年之疫在本阶段之前（G4.2）；此后未见约十分之一之死亡。', 'g42')},
 'P02465-02': {'econ': ('D', 'English raids burned its corn in the wars of 1622-1632 and 1644 and planters took its lands: a breakdown (§4.1 D).', '1622—1632与1644年之战中英人焚其玉米，种植园主夺其土地：崩坏（§4.1 D）。', 'D10', 'fact'),
               'soc': ('D', 'War and epidemic cut the Powhatan peoples far below their numbers of 1607: well over a tenth in the phase (G9.2).', '战争与疫病使波瓦坦诸部人口远低于1607年：本阶段逾十分之一（G9.2）。', 'D10', 'fall')},
 'P00663-09': {'soc': SOCC('War, flight and smallpox came in the last years (G4.1); no earlier toll of about a tenth is recorded.', '战乱、流离与天花在阶段末（G4.1）；此前未见约十分之一之死亡。', 'cend')},
 'P00681-06': {'mil': MILC("Yi Sun-sin's navy and Ming armies drove out Japan; the Manchus overran it in 1627 and at the end (1637): held its own.", '李舜臣之水师与明军逐日本；后金1627年及阶段末（1637年）入侵：守土自保。', 'held')},
 'P01554-01': {'mil': MILC('Besieged Guiyang ten months (1622) and lost: one siege, no main rival beaten (§4.2 C).', '围贵阳十月（1622年）而败：一围而已，未败主要对手（§4.2 C）。', 'held')},
 'P00765-03': {'mil': MILC('Defeated at Toppur (1616) at the start; Gingee fell to Bijapur only at the end (1649, G4.1).', '阶段之初败于托普尔（1616年）；迟至阶段末金吉方陷于比贾布尔（1649年，G4.1）。')},
 'P01741-03': {'mil': PATR('Under Portuguese protection throughout; it could not stop the Dutch conquest (1663)', '全程受葡萄牙庇护；无力阻荷兰之征服（1663年）')},
 'P00781-05': {'mil': MILC("Beat off the VOC's attack (1633): a defence held (§4.2 C).", '击退东印度公司之进攻（1633年）：守土而已（§4.2 C）。', 'held')},
 'P00785-07': {'mil': MILC('A junior ally in the Dutch siege of Malacca (1641); Jambi sacked Batu Sawar at the end (1673).', '荷兰围马六甲时之从属盟友（1641年）；阶段末占碑劫峇都沙瓦（1673年）。', 'held')},
 'P00783-04': {'econ': ECC('A mountain province at Cao Bằng; small or poor is not a breakdown (G2).', '高平之山地一省；狭小贫瘠不等于崩坏（G2）。'),
               'mil': PATR('Survived at Cao Bằng only under Ming and then Qing protection', '仅赖明清之庇护存于高平')},
 'P02096-02': {'mil': MILC('La Marfée (1641) came at the end (G4.1); a small principality under a royal garrison before it.', '马尔费之战（1641年）在阶段末（G4.1）；此前为驻有王军之小公国。')},
 'P00521-10': {'soc': SOCC('The plague of 1656 did not reach Sicily; revolts and war taxes are not a livelihood fact (G9).', '1656年之疫未及西西里；叛乱与战税非生计事实（G9）。', 'rep')},
 'P00788-08': {'soc': ('D', "The plague of 1630-1633 took a fifth to a quarter of the people of northern Italy and Tuscany; the phase ran on.", '1630—1633年之疫致意大利北部与托斯卡纳五分之一至四分之一人口死亡；阶段延续其后。', 'D10', 'itp')},
 'P00793-07': {'soc': ('D', 'The plague of 1630 killed half of Parma and a fifth to a quarter in northern Italy; the phase ran on to 1646.', '1630年之疫致帕尔马城半数、区域五分之一至四分之一人口死亡；阶段延续至1646年。', 'D10', 'itp')},
 'P01424-04': {'soc': ('D', 'The plague of 1656-1658 killed up to 1.25 million in the kingdom and about half of Naples; the phase ran on to 1700.', '1656—1658年之疫致王国至多一百二十五万、那不勒斯城约半数死亡；阶段延续至1700年。', 'D10', 'itp56')},
 'P00502-19': {'soc': ('D', 'The plague of 1656-1657 killed about half of Genoa, some 60,000; the phase ran on to 1684.', '1656—1657年之疫致热那亚城约半数、约六万人死亡；阶段延续至1684年。', 'D10', 'itp56')},
 'P02214-05': {'soc': ('D', 'The plague of 1652-1656 killed over half the people of northern Sardinia in its first wave; the phase ran on.', '1652—1656年之疫首波致撒丁岛北部逾半人口死亡；阶段延续其后。', 'D10', 'sard')},
 'P02217-03': {'soc': SOCC('The plague of 1630 came at the end (G4.1); no earlier toll of about a tenth is recorded.', '1630年之疫在阶段末（G4.1）；此前未见约十分之一之死亡。', 'cend')},
 'P02053-03': {'soc': ('D', "The Cologne War and the Thirty Years' War reached the electorate; the Empire lost a fifth, and the phase ran on.", '科隆战争与三十年战争及于选侯国；帝国失约五分之一人口，阶段延续其后。', 'D10', 'ywar2')},
 'P02054-03': {'soc': ('D', "Spanish, Swedish and French occupations in the Thirty Years' War, the Empire losing a fifth; the witch trials are repression.", '三十年战争中西班牙、瑞典与法国相继占领，帝国失约五分之一人口；猎巫属镇压。', 'D10', 'ywar2')},
 'P02057-02': {'soc': ('D', 'The plague of 1629-1631, which took a fifth to a quarter in northern Italy, and the wars of occupation struck it; the phase ran on.', '1629—1631年之疫（意大利北部五分之一至四分之一人口死亡）与占领之战波及其地；阶段延续其后。', 'D10', 'itp')},
 'P00542-08': {'cult': ('B', 'Brass plaques and court sculpture still cast for the oba: a distinctive art known abroad (§4.3 B).', '仍为奥巴铸造之铜牌与宫廷雕塑：闻于域外之独特艺术（§4.3 B）。', 'D10', 'fact')},
}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
for _sid, _s in (('P00788-08', ('italy_plague_1630',)), ('P00793-07', ('italy_plague_1630',)), ('P02217-03', ('italy_plague_1630',)),
                 ('P02057-02', ('italy_plague_1630',)), ('P01424-04', ('plague_1656',)), ('P00502-19', ('plague_1656',)),
                 ('P02214-05', ('plague_1656',)), ('P00521-10', ('plague_1656',)), ('P02053-03', ('thirty_years_toll',)),
                 ('P02054-03', ('thirty_years_toll',))):
    t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], t[3], _s)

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

# The fourth session of E07 = phases with their mid-year from 1605 up to, not including, 1650 (anchor 8 left for the close)
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 1605 <= (int(p["start"]) + int(p["end"])) / 2 < 1650
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1', '4.2', '4.3'))
assert len(SCOPE) == 188, len(SCOPE)
assert len(FIRST) == 62 or PROBE, len(FIRST)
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


