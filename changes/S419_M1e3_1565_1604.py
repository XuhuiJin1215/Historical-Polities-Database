"""S419 — Stage M1e-3: re-grade of the phases with their mid-year from 1565 up to, not including, 1605 (ladder era
E07, third of eight M1e sessions) under rubric v4.3.

Scope (roadmap Stage M1, M1e; S416 D0-D5 a). 168 phases have their mid-year from 1565 to 1604; anchor 11 (the Ottomans
1451-1683) is left for the M1e close (S416 D2), so 167 rows are rewritten. First set, all six dimensions read: 46 phases
(the S416 list without the anchor), three of them ladder rungs (Bohemia 1526-1618, Saadi Morocco under al-Mansur,
Hideyoshi's Japan). The other 121 follow by rule. Every touched row records rubric 4.3 and a note naming the session,
the Governance tests and the G8.3 result, each changed or re-worded cell with its decision and reason, and the source
keys (Xuhui's standing instruction, S379). This file keeps the earlier sessions' rule tables (copied from
S418_M1e2_1530_1564.py) and adds its own.

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-04-S419-M1e3-1565-1604.md):
  D1  Military, the A test: A kept for Hideyoshi (with the Ottomans and Castile among the largest gun armies);
      A->B for Bayinnaung, Michael the Brave, al-Mansur (the rung), Beni Abbas and Ndongo; B->C where a defence was
      held or the height came at the end; D->C where civil war or an end-of-phase overrunning was read as Military;
      D with the patron or invader named (Moldavia, Kakheti and Kartli C->D).
  D2  Economy: A kept for the Habsburg Netherlands 1555-1581 (Antwerp); A->B for Songhai, al-Mansur, Golconda and
      Banten (one resource or first of a region); B->C and D->C by rule.
  D3  Culture: A kept for the Papal States, France and the Habsburg Netherlands 1555-1581; Geneva S->A; A->B for one
      court, city, book or literature (Bohemia, Austria, Ragusa, Songhai, Bijapur, Tuscany, the Palatinate, the
      Habsburg Netherlands 1581-1621, al-Mansur).
  D4  Technology: no A left (the Empire, Bohemia, the Habsburg Netherlands to B); B->C for guns, forts, crafts and art.
  D5  Governance, first set: every line in the five-test form, grade by G8.3 (France B->C, the Habsburg Netherlands
      1555-1581 C->D, al-Mansur A->B, Bayinnaung, Kongo, Austria and others B->C; Hungary, Kakheti, Eshaqvand D->C).
  D6  Social welfare: France C->D (the wars of religion), Saxony C->D (the Thirty Years' War), the Empire D kept;
      Hungary, Wallachia and the Safavids D->C; Songhai, Bijapur and Golconda B->C; Bohemia B kept (schools).
  D7  The rungs: Bohemia, Saadi Morocco and Hideyoshi's Japan to the ladder.
  D8  Long phases: no split; "Long phase:" notes for O'ahu and Ajuran.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (121 phases).
  D11 Versions: rows record 4.3.
Run from the repo root:  python changes/S419_M1e3_1565_1604.py   then  python scripts/validate.py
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

# ================================================================ FIRST SET (46 phases; anchor 11, the Ottomans, left for the close)
FIRST = {}
# ---- Africa
P('P00679-06', '0 0 0 0 0', 'Tests ordinary: titled nobles and royal governors of Soyo and Mbamba; Álvaro I and Álvaro II succeeded without war.',
  '五项皆属一般：受封贵族与索约、姆班巴之王命总督；阿尔瓦罗一世与二世继位无战事。', {
  'econ': ('B', 'Nzimbu shell money, raffia cloth and the slave trade through Luanda: first of west-central Africa, far below the leaders.', '贝币、酒椰布与经罗安达之奴隶贸易：中西非之首，远不及领先者。', 'D2', 'lead'),
  'mil': ('C', "The Jaga were driven out by Gouveia's Portuguese force (1571-1574); it held its own afterwards (§4.2 C).", '雅加人为古维亚所率葡萄牙军逐出（1571—1574年）；此后守土自保（§4.2 C）。', 'D1', 'held'),
  'cult': ('B', 'A cathedral at São Salvador (1596) and embassies to Rome: one court\'s Catholicism, not taken up by other peoples.', '圣萨尔瓦多主教座堂（1596年）与遣使罗马：一廷之天主教，未为他族所取。', 'D3', 'court'),
  'tech': ('C', 'Portuguese letters and schooling were received; raffia weaving and iron in common use (G3.1): the ordinary toolkit.', '葡萄牙文字与学校为传入；酒椰织造与铁器通行（G3.1）：当世通行技术。', 'D4', 'adopt'),
  'soc': ('C', 'The Jaga sack and famine (1568-1570) opened the phase; slaves sold to Luanda; no later toll of a tenth recorded.', '雅加之劫掠与饥荒（1568—1570年）开启本阶段；向罗安达售奴；此后未见十分之一之死亡。', 'D6', 'fact')})
P('P00705-04', '0 0 0 0 0', 'Tests ordinary: about fourteen provinces under royal chiefs; no strength or failure is recorded.',
  '五项皆属一般：约十四省由王族酋长治理；未见突出或失败之记载。', {
  'econ': ('B', "Gold sold to the Portuguese and coastal traders, who called Butua the 'mother of gold': one resource, B at most (S416 D5).", '黄金售予葡萄牙人与沿海商人，称布图阿为“黄金之母”：一项资源，至多B（S416 D5）。', 'D2', 'oneres'),
  'cult': ('B', 'The Khami terraces with chequer and herringbone walling: a distinctive monumental form of the plateau (§4.3 B).', '卡米之台地与棋盘纹、人字纹石墙：高原独特之纪念性形式（§4.3 B）。', 'D3', 'g31'),
  'tech': ('C', "Khami's dry-stone walling continued Great Zimbabwe's technique: a building art, credited under Culture (G3.1).", '卡米之干砌石墙承大津巴布韦之技法：属建筑艺术，计入文化（G3.1）。', 'D4', 'g31')})
P('P00731-05', '+ + 0 0 0', 'Order: a 33-year reign without revolt; Administration: Dawud\'s treasuries, archives and royal estates; the other tests ordinary.',
  '秩序：在位三十三年无叛乱；行政：达乌德之府库、档案与王田；余项一般。', {
  'econ': ('B', "Timbuktu's and Gao's trade and the royal estates: first of West Africa, not level with the world's leaders (the Songhai rung).", '廷巴克图与加奥之贸易及王田：西非之首，未及世界领先者（桑海阶梯）。', 'D2', 'peer'),
  'cult': ('B', "Timbuktu's scholars and libraries under royal patronage: one city's learning, a regional centre (A test, 3).", '王室赞助下廷巴克图之学者与藏书：一城之学，区域中心（A的检验第3项）。', 'D3', 'one'),
  'soc': ('C', 'Town prosperity is not a livelihood fact (G9.3); slaves worked the royal estates; no famine of a tenth recorded.', '城镇繁荣非生计事实（G9.3）；奴隶耕作王田；未见十分之一之饥荒。', 'D6', 'liv')})
P('P00766-07', '+ + 0 0 0', "Order: the pretender's rising (1595-1596) quickly crushed; Administration: a salaried standing army and the makhzan treasury; the rest ordinary.",
  '秩序：觊觎者之乱（1595—1596年）迅即平定；行政：领饷常备军与马赫赞府库；余项一般。', {
  'econ': ('B', 'Sous sugar and Saharan gold traded for English cloth and arms: an export economy above the ordinary, one boom (S416 D5).', '苏斯之糖与撒哈拉黄金换英国布匹与军械：高于一般之出口经济，一时之盛（S416 D5）。', 'D2', 'rungE7f'),
  'mil': ('B', 'Alcácer Quibir (1578) and Timbuktu taken across the Sahara (1591): first in north-west Africa, short of the Ottomans.', '马哈赞河之战（1578年）与越撒哈拉取廷巴克图（1591年）：西北非之首，不及奥斯曼。', 'D1', 'rungE7f'),
  'cult': ('B', "The El Badi palace and al-Mansur's court learning: one palace and one court (A test, 3; the ladder).", '巴迪宫与曼苏尔之宫廷学术：一宫一廷（A的检验第3项；阶梯）。', 'D3', 'rungE7f'),
  'tech': ('B', "The Sous sugar mills and refineries, briefly among the world's largest producers: technique above the ordinary (the ladder).", '苏斯之糖坊与精炼，一度跻身世界最大产地：技术高于一般（阶梯）。', 'D4', 'rungE7f'),
  'soc': ('C', "The plague of 1597-1601 killed at least 450,000, about a tenth, in the last years: graded on the earlier ones (G4.1).", '1597—1601年之疫至少致四十五万人死亡，约十分之一，在阶段末：按此前年份评定（G4.1）。', 'D6', 'cend')},
  srcs=('morocco_plague_1597',))
P('P00767-05', '0 + 0 0 0', "Administration: Ahmed Amokrane's khalifas over the districts and his signal towers; the other tests ordinary: one strong test.",
  '行政：艾哈迈德·阿穆克拉内设哈里发治诸区并建烽燧；余项一般：仅一项为强。', {
  'econ': ('C', "Tribute of the southern tribes is Military (G3.1); mountain farming and the Kalâa's crafts in the ordinary way.", '南方诸部之贡属军事（G3.1）；山地农耕与卡拉之手工业如常。', 'D2', 'conq'),
  'mil': ('B', "Beat the Algiers regency's army (1559) and pushed south to Touggourt: first among its neighbours (A test, 2).", '击败阿尔及尔摄政之军（1559年），南进至图古尔特：称雄邻近（A的检验第2项）。', 'D1', 'peer'),
  'tech': ('C', 'Firearms made at the Kalâa were a received craft used as others used it (G3.1): the ordinary toolkit.', '卡拉所造之火器乃传入之工艺，用如常（G3.1）：当世通行技术。', 'D4', 'adopt')})
P('P00801-06', '0 0 0 0 0', 'Tests ordinary: the ngola with his council and tributary sobas; no revolt or broken succession is recorded.',
  '五项皆属一般：恩戈拉与议会及纳贡之索巴；未见叛乱或继位中断。', {
  'econ': ('C', 'Coastal sobas lost to Luanda; farming and the slave trade in the ordinary way; no breakdown recorded.', '沿海索巴失于罗安达；农耕与奴隶贸易如常；未见崩坏。', 'D2', 'lab'),
  'mil': ('B', 'Twenty years against Portugal and the rout at the Lukala (1590) with Matamba: hegemony at home, not among the leaders.', '抗葡萄牙二十年，与马坦巴于卢卡拉大败葡军（1590年）：称雄本地，未及领先者。', 'D1', 'peer'),
  'tech': GUNS('Musketeers, field forts and war canoes', '火枪手、野战工事与战舟')})
# ---- The Americas
P('P02465-01', '0 0 0 0 +', 'Integration: some thirty Algonquian peoples paid tribute through their weroances; the other tests ordinary: one strong test.',
  '整合：约三十个阿尔冈昆部族经其首领纳贡；余项一般：仅一项为强。', {
  'mil': ('B', 'Conquests united some thirty peoples of tidewater Virginia under Wahunsenacawh: hegemony among its neighbours (§4.2 B).', '征服统合弗吉尼亚潮水地带约三十部于瓦洪森纳考之下：称雄邻近（§4.2 B）。', 'D1', 'fact')})
# ---- East Asia
P('P00807-02', '0 + + - +', 'Administration: the Taikō land survey (1583-1598); Law: the sword hunt and status edicts (1588-1591); Integration: all Japan (1590); Succession weak.',
  '行政：太阁检地（1583—1598年）；法令：刀狩与身份令；整合：统一全国（1590年）；更替为弱。', {
  'econ': ('B', "Iwami and Ikuno silver, Sakai's and Nagasaki's trade and the free markets: above the ordinary, short of the leaders.", '石见与生野之银、堺与长崎之贸易及乐市：高于一般，未及领先者。', 'D2', 'rungE7f'),
  'mil': ('A', 'Unified Japan (1590) and sent 158,000 men to Korea (1592): with the Ottomans and Castile among the largest gun armies of the age.', '统一日本（1590年），遣兵十五万八千入朝鲜（1592年）：与奥斯曼、卡斯蒂利亚同列最大火器军。', 'D1', 'cmp'),
  'cult': ('B', "Himeji, Kanō screens and Rikyū's wabi tea: Momoyama forms, not yet taken up abroad (the ladder).", '姬路城、狩野派屏风与利休之侘茶：桃山之形式，尚未为域外所取（阶梯）。', 'D3', 'rungE7f'),
  'tech': ('B', 'Arquebuses made in tens of thousands at Sakai and Kunitomo within fifty years of their arrival: early mastery of a frontier technique.', '火绳枪传入五十年内堺与国友造之以万计：率先掌握前沿技术。', 'D4', 'rungE7f'),
  'soc': ('C', "The status order is a label (G9); the Korean war's deaths fell in Korea; no famine of a tenth in Japan recorded.", '身份秩序属标签（G9）；朝鲜之役之死亡在朝鲜；日本未见十分之一之饥荒。', 'D6', 'rep')},
  srcs=('hideyoshi_kenchi',))
# ---- South Asia
GOVNB = 'Tests ordinary: revenue offices and governors as in its neighbours; '
P('P00750-04', '0 0 0 0 0', GOVNB + 'Murtaza I left power to his ministers in his last years.', GOVSTOCKZ + '穆尔塔扎一世晚年委政于大臣。', {
  'cult': ('B', "The Tarif-i Husain Shahi (c. 1565), among the first illustrated manuscripts of the sultanates' courts: one court's work.", '《侯赛因沙颂》（约1565年），诸苏丹宫廷最早之插图写本之一：一廷之作。', 'D3', 'court'),
  'tech': DECT, 'soc': SOCD})
P('P00750-05', '- 0 0 - -', 'Order, Succession and Integration weak: four sultans in twelve years, factional war, and Berar ceded to the Mughals (1596).',
  '秩序、更替与整合为弱：十二年四易苏丹，派系交战，贝拉尔割予莫卧儿（1596年）。', {
  'tech': DECT, 'soc': SOCD})
P('P00751-05', '0 0 0 0 0', GOVNB + 'Ibrahim II ruled 47 years after a regency.', GOVSTOCKZ + '易卜拉欣二世经摄政后在位四十七年。', {
  'cult': ('B', "Ibrahim II's Kitab-i Nauras, Firishta's history and the Ibrahim Rauza: one court's achievement, admired but not taken up widely.", '易卜拉欣二世《九情之书》、菲里施塔之史与易卜拉欣陵：一廷之成就，受称誉而未广为所取。', 'D3', 'court'),
  'tech': DECT,
  'soc': ('C', 'A prosperous capital is not a livelihood fact (G9.3); famine in the countryside named, no toll of a tenth recorded.', '都城富庶非生计事实（G9.3）；写明乡间饥荒，未见十分之一之死亡。', 'D6', 'liv')})
P('P00775-05', '0 0 0 0 0', GOVNB + 'Ibrahim ruled thirty years after his exile.', GOVSTOCKZ + '易卜拉欣流亡归国后在位三十年。', {
  'tech': DECT, 'soc': SOCD})
P('P00775-06', '0 0 0 0 0', GOVNB + 'Hyderabad founded (1591) as the new capital.', GOVSTOCKZ + '新建海得拉巴（1591年）为都。', {
  'econ': ('B', "The Kollur diamond mines are one resource (S416 D5); Masulipatnam's cloth trade to Europe grew only after 1606 (G4.1).", '科卢尔钻石矿为一项资源（S416 D5）；默苏利珀德姆布匹输欧兴于1606年后（G4.1）。', 'D2', 'oneres'),
  'tech': DECT,
  'soc': ('C', 'A prosperous Hyderabad is not a livelihood fact (G9.3); famine elsewhere named, no toll of a tenth recorded.', '海得拉巴之富庶非生计事实（G9.3）；写明他处饥荒，未见十分之一之死亡。', 'D6', 'liv')})
P('P01377-03', '+ 0 0 - 0', 'Order: Sulaiman kept the peace with Akbar; Succession weak: Bayazid murdered (1572) and Daud\'s war; one strong, one weak.',
  '秩序：苏莱曼与阿克巴相安；更替为弱：巴耶济德遇害（1572年）与达乌德之战；一强一弱。')
P('P01384-03', '0 0 0 0 0', 'Tests ordinary: the gyalpo with ministers and district governors; the Balti capture of Leh (c. 1594) is Military.',
  '五项皆属一般：国王与大臣及地方长官；巴尔蒂攻陷列城（约1594年）属军事。', {
  'mil': ('C', "Tsewang Namgyal's campaigns west and the Balti capture of Leh (c. 1594): overrun once, it held its own on balance.", '次旺朗杰西征与巴尔蒂攻陷列城（约1594年）：一度被陷，大体守土。', 'D1', 'noD'),
  'tech': ('C', 'Matchlocks and forts are Military (G3.1); building and crafts in common use: the ordinary toolkit of its age.', '火绳枪与城堡属军事（G3.1）；建筑与工艺通行：当世通行技术。', 'D4', 'g31')})
P('P01387-02', '0 0 0 0 0', 'Tests ordinary: kings ruled the city through pradhans and kajis; no revolt or broken succession is recorded.',
  '五项皆属一般：诸王经普拉丹与卡吉治城；未见叛乱或继位中断。', {
  'tech': ('C', 'Newar casting, brick and woodcarving are art, counted under Culture (G3.1): the ordinary toolkit of its age.', '尼瓦尔铸像、砖构与木雕属艺术，计入文化（G3.1）：当世通行技术。', 'D4', 'g31')})
# ---- Southeast Asia
P('P00649-02', '0 0 0 0 0', 'Tests ordinary: the three kings (Rajo Tigo Selo) over self-governing nagari are offices, not tests (G10).',
  '五项皆属一般：三王共治与自治之纳加里乃职制，非检验（G10）。', {
  'cult': ('B', 'The Minangkabau adat of the royal court, carried to the rantau and Negeri Sembilan: a distinctive form of its neighbourhood.', '米南佳保王廷之习惯法传至外围与森美兰：限于邻近之独特形式。', 'D3', 'row')})
P('P00746-03', '- 0 0 0 -', 'Order and Integration weak: Ava, Prome, Toungoo and Siam broke away and Pegu fell (1599).',
  '秩序与整合为弱：阿瓦、卑谬、东吁与暹罗相继脱离，勃固陷落（1599年）。', {
  'econ': ('C', 'Levies and failed wars emptied Lower Burma in the 1590s; the breakdown came at the end (G4.1).', '征发与败战使下缅甸于1590年代凋敝；崩坏在阶段末（G4.1）。', 'D2', 'most'),
  'tech': BURT})
P('P00746-05', '0 0 + 0 0', 'Law: the Dhammathat compilations and common weights and measures; vassal kings loyal to him alone are not tests (G8.1).',
  '法令：编订法典，统一度量衡；仅效忠其本人之属国诸王不计入检验（G8.1）。', {
  'mil': ('B', 'Took Ayutthaya (1564, 1569), Lan Na and Lan Xang with 60,000 men and Portuguese gunners: first among its neighbours, not with the Ottomans.', '以六万之众及葡萄牙炮手取阿瑜陀耶（1564、1569年）、兰纳与澜沧：称雄邻近，未及奥斯曼。', 'D1', 'peer'),
  'cult': ('B', 'Pagodas at Pegu and Buddhist missions to Ceylon: distinctive, widely known forms; the law codes are Governance (G3.1).', '勃固之佛塔与赴锡兰之佛教使团：独特而广为人知；法典属治理（G3.1）。', 'D3', 'law'),
  'tech': BURT}, srcs=('bayinnaung',))
P('P00800-04', '0 0 0 + 0', 'Succession: Hasanuddin to Maulana Yusuf (1570) by rule; the other tests ordinary: one strong test.',
  '更替：哈桑努丁传位毛拉纳·优素福（1570年）循规；余项一般：仅一项为强。', {'tech': JAVT})
P('P00800-05', '0 0 0 - 0', 'Succession weak: a child sultan, regencies and the Pailir war among the princes (1608-1609); the other tests ordinary.',
  '更替为弱：幼主、摄政相继及诸王子之派利尔之战（1608—1609年）；余项一般。', {
  'econ': ('B', 'Lampung pepper drew Chinese, Gujarati, Dutch and English ships: one export, B at most (S416 D5).', '楠榜胡椒吸引中国、古吉拉特、荷兰与英国船只：一项出口，至多B（S416 D5）。', 'D2', 'oneres'),
  'cult': ('C', 'A cosmopolitan port is a label (G10); the Great Mosque came before the phase (G4.2): no work of note.', '国际港口属标签（G10）；大清真寺建于本阶段之前（G4.2）：无著名作品。', 'D3', 'lab'),
  'tech': JAVT})
P('P01613-01', '', '', '', {'tech': JAVT})
# ---- West Asia: Arabia, Iran, the Caucasus
P('P00534-03', '- 0 0 - -', 'Order, Succession and Integration weak: kinsmen fought over Bahla and Maqniyat while the imams held the interior.',
  '秩序、更替与整合为弱：宗族争夺巴赫拉与马格尼亚特，伊玛目据内陆。', {
  'mil': ('C', 'The family wars over Bahla are Governance (G3.1); no outside power overran it (§4.2 D).', '争夺巴赫拉之家族战争属治理（G3.1）；未为外敌所侵夺（§4.2 D）。', 'D1', 'civ')})
P('P01067-11', '0 0 0 0 0', 'Tests ordinary: a sharif chosen from the house and confirmed by the Ottoman sultan; Abu Numayy II ruled 59 years.',
  '五项皆属一般：谢里夫出自本族，由奥斯曼苏丹认可；阿布·努麦二世在位五十九年。', {
  'cult': ('B', 'Ibn Hajar al-Haytami and Ali al-Qari taught at Mecca: a centre of learning; the Haram belongs to the pilgrimage (G3).', '伊本·哈杰尔·海塔米与阿里·卡里讲学于麦加：学术中心；禁寺属朝觐（G3）。', 'D3', 'g3')})
P('P00761-06', '- 0 0 - -', "Order, Succession and Integration weak: Ismail II's purges, the Qizilbash civil war and Khorasan's revolt for the young Abbas (1581).",
  '秩序、更替与整合为弱：伊斯玛仪二世之清洗、红头军内战与呼罗珊拥立幼主阿拔斯之叛（1581年）。', {
  'mil': ('D', 'The Ottomans took Shirvan, Georgia and Tabriz (1578-1585) and the Uzbeks raided Khorasan (§4.2 D: invaders named).', '奥斯曼取希尔万、格鲁吉亚与大不里士（1578—1585年），乌兹别克袭呼罗珊（§4.2 D）。', 'D1', 'overrun'),
  'cult': ('B', "Ismail II's Shahnama and the Qazvin painters Siyavush and Sadiqi Beg: one court's atelier (A test, 3).", '伊斯玛仪二世之《列王纪》与加兹温画家西亚武什、萨迪奇贝格：一廷之画坊（A的检验第3项）。', 'D3', 'court'),
  'soc': ('C', 'Civil war and the sack of Tabriz (1585) are named; no famine or toll of about a tenth recorded (G9.2).', '写明内战与大不里士之劫（1585年）；未见饥荒或约十分之一之死亡（G9.2）。', 'D6', 'notoll')})
P('P01963-05', '0 0 0 - 0', "Succession weak: Jamshid Khan's accession contested; he moved the capital to Rasht (1572-1573); Order did not fail.",
  '更替为弱：贾姆希德汗之继位有争；其迁都拉什特（1572—1573年）；秩序未失。', {
  'mil': PATRON('Held western Gilan under the Safavid shahs until Abbas I annexed it (1592)', '臣属萨法维诸沙据西吉兰，至1592年为阿拔斯一世所并')},
  srcs=('eshaqvand_gilan',))
P('P00735-09', '0 0 0 - 0', "Succession weak: Constantine killed his father Alexander II (1605); Alexander's thirty years were otherwise ordinary.",
  '更替为弱：康斯坦丁弑其父亚历山大二世（1605年）；亚历山大三十年之治余皆一般。', {
  'mil': PATRON('Paid tribute to the shah and the sultan in turn; Abbas I crushed it in 1614-1616', '先后向沙与苏丹纳贡；阿拔斯一世于1614—1616年摧破之'),
  'soc': ('C', "Abbas I's massacres and deportations (1614-1616) fell in the last years: graded on the earlier ones (G4.1, G9.2).", '阿拔斯一世之屠杀与迁徙（1614—1616年）在阶段末：按此前年份评定（G4.1、G9.2）。', 'D6', 'endK')},
  srcs=('kakheti_1614',))
P('P01968-02', '0 0 0 0 0', 'Tests ordinary: hereditary princes ruling over the nobility; no strength or failure is recorded.',
  '五项皆属一般：世袭王公统驭贵族；未见突出或失败之记载。', {
  'mil': PATRON('Paid tribute to the Ottomans, who took Gonio and Adjara (1547)', '向奥斯曼纳贡，后者取贡约与阿扎尔（1547年）')},
  srcs=('guria_ottoman',))
# ---- Central and Eastern Europe
P('P00338-14', '0 0 + 0 -', 'Law: the Augsburg peace (1555) upheld by the Chamber Court and the circles until 1618; Integration weak: princes armed in rival leagues.',
  '法令：奥格斯堡和约（1555年）经帝国法院与帝国行政区维持至1618年；整合为弱：诸侯分属对立同盟。', {
  'econ': ('B', 'The Frankfurt and Leipzig fairs, Augsburg bankers and Nuremberg crafts: clearly above the ordinary economy of the age.', '法兰克福与莱比锡集市、奥格斯堡银行家与纽伦堡工艺：明显高于当世一般经济。', 'D2', 'fact'),
  'mil': ('C', "The Empire's armies were raised only against the Turks; the Thirty Years' War was fought over it, not by it (G3.1).", '帝国之军仅为御土耳其而征集；三十年战争乃各方争于其境，非其出征（G3.1）。', 'D1', 'civ'),
  'cult': ('B', 'Lutheran hymnody from Praetorius to Schütz and the Frankfurt book fair: distinctive, widely known forms; Kepler is Technology.', '自普雷托里乌斯至许茨之路德派圣乐与法兰克福书展：独特而广为人知；开普勒计入科技。', 'D3', 'sciT'),
  'tech': ('B', "Mercator's projection (Duisburg, 1569) and Agricola's De re metallica (1556): above the ordinary; Kepler credited to Bohemia.", '墨卡托投影（1569年）与阿格里科拉《论矿冶》（1556年）：高于一般；开普勒计入波希米亚。', 'D4', 'sciB'),
  'soc': ('D', "The Thirty Years' War took about a fifth of the people of the Empire from 1618, and the phase ran on to 1648 (G9.2).", '三十年战争自1618年起致帝国约五分之一人口死亡，本阶段延续至1648年（G9.2）。', 'D6', 'ywar')},
  srcs=('saxony_30yw',))
P('P00355-07', '0 0 + 0 0', "Law: the land ordinances and Koldín's town code (1579) applied by the land courts; the other tests ordinary: one strong test.",
  '法令：邦法令与科尔丁城市法典（1579年）经邦法院施行；余项一般：仅一项为强。', {
  'econ': ('B', 'Jáchymov silver (the thaler) and Prague\'s trade: one mine and a capital, above the ordinary (S416 D5; the ladder).', '亚希莫夫白银（塔勒）与布拉格之贸易：一矿一都，高于一般（S416 D5；阶梯）。', 'D2', 'rungE7f'),
  'mil': ('C', "Bohemian levies served the Habsburgs' Turkish wars; no rival of its own beaten (§4.2 C; the ladder).", '波希米亚兵员随哈布斯堡御土耳其；未自击败对手（§4.2 C；阶梯）。', 'D1', 'rungE7f'),
  'cult': ('B', "Rudolf II's Prague court of Arcimboldo, Spranger and de Vries: one court's mannerism (G1, one court; the ladder).", '鲁道夫二世布拉格宫廷之阿尔钦博托、施普朗格与德弗里斯：一廷之风格主义（G1；阶梯）。', 'D3', 'rungE7f'),
  'tech': ('B', 'Brahe and Kepler at Prague (1599-1612) and the Rudolphine Tables: science without a lasting advantage (§4.4 B; the ladder).', '第谷与开普勒在布拉格（1599—1612年）及鲁道夫星表：科学而无持久优势（§4.4 B；阶梯）。', 'D4', 'rungE7f'),
  'soc': ('B', "Town schools under Prague University and the Unity of Brethren's required schooling spread reading widely (G9.3).", '布拉格大学所辖之城市学校与弟兄会之义务就学，使识字广布（G9.3）。', 'D6', 'fact')},
  srcs=('bohemia_schools',))
P('P00367-15', '0 0 0 - -', 'Succession weak: rival kings Ferdinand and John Zápolya (1526-1538); Integration weak: two-thirds of the kingdom lost to the Ottomans and Transylvania.',
  '更替为弱：斐迪南与扎波利亚两王并立（1526—1538年）；整合为弱：三分之二国土失于奥斯曼等。', {
  'econ': ('C', 'Cattle driven to Vienna, Nuremberg and Venice paid for the border forts: an ordinary export economy.', '牛群赶往维也纳、纽伦堡与威尼斯，以供边堡：一般之出口经济。', 'D2', 'lab'),
  'soc': ('C', 'The plain emptied in Ottoman Hungary, outside its territory (§7b); raids and the Long War named, no toll of a tenth recorded.', '平原之荒芜在奥斯曼所占之匈牙利，不在其境内（§7b）；写明袭掠与长期战争，未见十分之一之死亡。', 'D6', 'occ')})
P('P00633-04', '0 0 0 0 0', 'Tests ordinary: Michael ruled with the boyar council for eight years; his killing (1601) ends the phase.',
  '五项皆属一般：米哈伊与贵族议会共治八年；其遇害（1601年）为阶段之终。', {
  'econ': ('D', "Sinan Pasha's army burned Bucharest and Târgoviște (1595): devastation inside the phase (§4.1 D).", '锡南帕夏之军焚布加勒斯特与特尔戈维什泰（1595年）：阶段内之破坏（§4.1 D）。', 'D2', 'fact'),
  'mil': ('B', 'Călugăreni (1595) and the union with Transylvania (1599) and Moldavia (1600), lost within a year: first among its neighbours.', '卡卢格雷尼（1595年），并特兰西瓦尼亚（1599年）与摩尔达维亚（1600年），旋失：称雄邻近。', 'D1', 'peer'),
  'soc': ('C', "Michael's decree bound the peasants to the land; before 1800 bondage counts against B and A only (G9.1).", '米哈伊之令将农民束缚于土地；1800年前人身依附仅为评B、A之减分（G9.1）。', 'D6', 'bond')})
P('P00646-06', '- 0 0 - 0', 'Order and Succession weak: Despot (1561-1563) and Ioan the Terrible (1572-1574) seized and lost the throne by force.',
  '秩序与更替为弱：赫拉克利德（1561—1563年）与恐怖者扬（1572—1574年）以武力得失君位。', {
  'econ': ('C', 'The tribute to the Porte is Military (G3.1); farming and cattle exports in the ordinary way.', '向高门纳贡属军事（G3.1）；农耕与牛只出口如常。', 'D2', 'conq'),
  'mil': PATRON("Paid rising tribute to the Ottomans, who crushed Ioan's revolt (1574) and made and unmade its princes", '向奥斯曼纳贡日增，后者镇压扬之起事（1574年），立废其君')})
P('P00659-02', '0 + + 0 0', "Administration: Augustus's chamber, land surveys and domain accounts; Law: the Saxon Constitutions (1572); the other tests ordinary.",
  '行政：奥古斯特之财政院、测绘与领地账簿；法令：《萨克森法典》（1572年）；余项一般。', {
  'mil': ('C', 'Won the electorate at Mühlberg (1547) as the emperor\'s ally; overrun by both sides after 1631 (G4.1): held its own.', '米尔贝格（1547年）随皇帝得选侯之位；1631年后为双方蹂躏（G4.1）：守土自保。', 'D1', 'most'),
  'soc': ('D', "The Thirty Years' War cut Saxony's 1.5 million by about a third by 1645, and the phase ran on (G9.2).", '三十年战争至1645年使萨克森一百五十万人口减约三分之一，本阶段延续其后（G9.2）。', 'D6', 'ywar')},
  srcs=('saxony_30yw',))
P('P00726-02', '0 + 0 0 0', 'Administration: the Hofkammer (1527) and Court War Council (1556); the lands divided among three lines (1564); one strong test.',
  '行政：宫廷财政院（1527年）与宫廷军事院（1556年）；1564年领地分属三支；仅一项为强。', {
  'econ': ('B', 'Schwaz silver, Styrian iron and the Danube trade: above the ordinary economy of the age.', '施瓦茨白银、施蒂里亚铁与多瑙河贸易：高于当世一般经济。', 'D2', 'fact'),
  'mil': ('C', 'Held Vienna (1529) and the Hungarian frontier against the Ottomans; no main rival beaten (§4.2 C).', '守维也纳（1529年）与匈牙利边境以拒奥斯曼；未击败主要对手（§4.2 C）。', 'D1', 'held'),
  'cult': ('B', "The Ambras collection and the Vienna court; Rudolf's Prague is credited to Bohemia (G3.1): one court's patronage.", '阿姆布拉斯收藏与维也纳宫廷；鲁道夫之布拉格计入波希米亚（G3.1）：一廷之赞助。', 'D3', 'court'),
  'tech': ('C', "Kepler's laws were published at Prague, credited to Bohemia (G3.1); Schwaz mining in common use: the ordinary toolkit.", '开普勒定律刊于布拉格，计入波希米亚（G3.1）；施瓦茨采矿通行：当世通行技术。', 'D4', 'g31')})
P('P02055-03', '0 0 0 0 0', 'Tests ordinary: the church council and Calvinist ordinances of Frederick III; the Bohemian venture (1619) and its fall came at the end.',
  '五项皆属一般：腓特烈三世之教会议会与加尔文派法令；波希米亚之举（1619年）及其覆败在阶段末。', {
  'cult': ('B', 'The Heidelberg Catechism (1563), taken up by Reformed churches abroad, and the Bibliotheca Palatina: one book and one library.', '《海德堡要理问答》（1563年）为域外归正会所采用，与帕拉丁图书馆：一书一馆。', 'D3', 'one')})
P('P02056-01', '0 + + 0 0', 'Administration: the consistory, deacons and Hôpital général; Law: the civil edicts (1568); the Escalade (1602) beaten off.',
  '行政：长老法庭、执事与总济贫院；法令：民事法令（1568年）；击退攀城之袭（1602年）。', {
  'cult': ('A', "Calvin's Institutes and Academy (1559) sent Reformed ministers to France, Scotland, the Netherlands and Hungary: with Rome and Wittenberg a centre.", '加尔文《基督教要义》与学院（1559年）向法、苏、尼德兰与匈牙利输送牧师：与罗马、维滕堡同为中心。', 'D3', 'calv'),
  'tech': ('C', 'The Geneva presses printed for France and England with a technique received from elsewhere (G3.1): the ordinary toolkit.', '日内瓦印刷业为法、英两国印书，技术传自他处（G3.1）：当世通行技术。', 'D4', 'adopt')},
  srcs=('geneva_academy',))
# ---- Northern Europe
P('P00409-09', '0 + 0 0 0', 'Administration: the church ordinance (1537) put the parishes and their tithes under the crown; the other tests ordinary: one strong test.',
  '行政：教会法令（1537年）将教区及其什一税置于王室之下；余项一般：仅一项为强。', {
  'cult': ('B', "Christian III's Bible (1550) and Christian IV's Frederiksborg and Børsen: distinctive, widely known forms; Tycho is Technology.", '《克里斯蒂安三世圣经》（1550年）与腓特烈堡、交易所：独特而广为人知；第谷计入科技。', 'D3', 'sciT')})
# ---- Southern Europe
P('P00317-18', '0 + 0 0 +', "Administration: Sixtus V's fifteen congregations (1588) and the monti; Integration: Ferrara (1598) and Urbino (1631) absorbed; banditry crushed by 1590.",
  '行政：十五圣部（1588年）与公债；整合：并费拉拉（1598年）、乌尔比诺（1631年）；平盗。', {
  'cult': ('A', 'Palestrina, Caravaggio, Bernini and the Roman Baroque, taken up from Spain to Poland: with Venice and Antwerp a centre of the age.', '帕莱斯特里纳、卡拉瓦乔、贝尼尼与罗马巴洛克，为西班牙至波兰所取：与威尼斯、安特卫普同为当世中心。', 'D3', 'cmp'),
  'tech': ('B', 'The Gregorian calendar (1582), reckoned by Clavius and later used worldwide: science without an economic or military advantage.', '格里高利历（1582年），由克拉维乌斯推算，后为全世界所用：科学而无经济或军事优势。', 'D4', 'sciB'),
  'soc': ('C', "Banditry and the Inquisition are not livelihood facts; Bologna's plague of 1630 was under a tenth of the state (G9.2).", '盗匪与宗教裁判所非生计事实；1630年博洛尼亚之疫不及全邦十分之一（G9.2）。', 'D6', 'rep')},
  srcs=('sixtus_v',))
P('P00615-01', '0 0 0 0 0', 'Tests ordinary: captains regent chosen each half-year by the Great Council, as the statutes required.',
  '五项皆属一般：执政官依章程每半年由大议会选出。', {
  'mil': PATRON('A militia of a few hundred; its freedom kept under the protection of the dukes of Urbino', '民兵数百；其独立赖乌尔比诺公爵之保护')})
P('P00660-02', '+ 0 + + 0', 'Order: no revolt in 141 years; Law: the Statute and its courts; Succession: a rector chosen each month by the councils.',
  '秩序：141年间无叛乱；法令：章程与法庭；更替：议会每月选出执政官。', {
  'cult': ('B', "Držić's comedies and Gundulić's Osman, the summit of Croatian letters: a regional literature (A test, 2).", '德尔日奇之喜剧与贡杜利奇《奥斯曼》，克罗地亚文学之巅：区域文学（A的检验第2项）。', 'D3', 'level')})
P('P00788-07', '+ + 0 0 +', 'Order: no revolt after Siena\'s conquest; Administration: the Uffizi magistracies and the Pratica Segreta; Integration: the Sienese state held.',
  '秩序：征服锡耶纳后无叛乱；行政：乌菲兹诸署与枢密院；整合：锡耶纳之邦稳守。', {
  'cult': ('B', "Vasari's Uffizi, Giambologna and the Camerata, whose first operas (1598-1600) came at the end: one court's patronage.", '瓦萨里之乌菲兹、詹波隆那与卡梅拉塔，其最早之歌剧（1598—1600年）在阶段末：一廷之赞助。', 'D3', 'court'),
  'tech': ('B', 'Galileo at Pisa (1589-1592) and court mathematician from 1610: science without a lasting advantage (§4.4 B).', '伽利略任教比萨（1589—1592年），1610年起任宫廷数学家：科学而无持久优势（§4.4 B）。', 'D4', 'sciB')})
# ---- Western Europe
P('P00339-14', '- + 0 - 0', "Order weak: eight wars of religion (1562-1598) and the League's Paris; Succession weak: Henry III murdered (1589); Administration: Sully, intendants.",
  '秩序为弱：宗教战争（1562—1598年）；更替为弱：亨利三世遇刺（1589年）；行政：叙利理财。', {
  'mil': ('B', 'Bresse and Bugey taken from Savoy (1601) and Pinerolo (1631); Rocroi (1643) came at the end: hegemony among its neighbours.', '取布雷斯与比热（1601年）及皮内罗洛（1631年）；罗克鲁瓦（1643年）在阶段末：称雄邻近。', 'D1', 'fact'),
  'cult': ('A', "Montaigne's Essays, the Pléiade, the court ballet (1581) and Descartes, taken up across Europe: with Italy and Spain a centre.", '蒙田《随笔集》、七星诗社、宫廷芭蕾（1581年）与笛卡尔，为全欧所取：与意大利、西班牙同为中心。', 'D3', 'cmp'),
  'tech': ('B', "Viète's algebra (1591) and Descartes' analytic geometry (1637): science above the ordinary, without a lasting advantage.", '韦达之代数（1591年）与笛卡尔之解析几何（1637年）：高于一般之科学，无持久优势。', 'D4', 'sciB'),
  'soc': ('D', 'The wars of religion (1562-1598) killed two to four million of some 18 million, and the phase ran on to 1643 (G9.2).', '宗教战争（1562—1598年）致约一千八百万人中二至四百万死亡，阶段延续至1643年（G9.2）。', 'D6', 'relw')},
  srcs=('french_wars_toll',))
P('P00812-01', '0 0 0 - 0', "Succession weak: no accepted sovereign, Anjou's coup (1583) and Leicester's failure (1587); the States held the provinces.",
  '更替为弱：无公认之君主，安茹之政变（1583年）与莱斯特之失败（1587年）；三级会议仍守诸省。', {
  'mil': ('C', 'Held the river line, but Antwerp fell to Parma (1585): a defence held (§4.2 C).', '守住河防，然安特卫普失于帕尔马（1585年）：守土自保（§4.2 C）。', 'D1', 'held'),
  'cult': ('C', 'Leiden University (1575) came before the phase (G4.2); no work of these seven years of note.', '莱顿大学（1575年）建于本阶段之前（G4.2）；此七年无著名作品。', 'D3', 'g42'),
  'tech': ('B', "Stevin's decimal fractions (De Thiende, 1585): science above the ordinary, without a lasting advantage yet.", '斯泰芬之十进小数（《十分之一》，1585年）：高于一般之科学，尚无持久优势。', 'D4', 'sciB')})
P('P02097-06', '- 0 - 0 -', "Order weak: Holland and Zeeland in revolt from 1572; Law weak: the Council of Troubles' 7,000 sentences; Integration weak: provinces lost.",
  '秩序为弱：1572年起荷兰、泽兰叛；法令为弱：纷争委员会判罪约七千；整合为弱：诸省相继失守。', {
  'econ': ('A', "Antwerp, Europe's money and spice market until the Spanish Fury (1576): with Venice, Genoa and Seville the leading trade of the age.", '安特卫普，至西班牙之怒（1576年）为欧洲金融与香料市场：与威尼斯、热那亚、塞维利亚同为当世领先。', 'D2', 'cmp'),
  'mil': ('C', 'St Quentin and Gravelines (1557-1558) came at the start; the war on the rebels is Governance (G3.1).', '圣康坦与格拉沃利讷（1557—1558年）在阶段初；对叛军之战属治理（G3.1）。', 'D1', 'civ'),
  'cult': ('A', "Bruegel, the Antwerp painters and Plantin's Polyglot Bible (1568-1573), taken up across Europe: with Italy and Castile a centre.", '勃鲁盖尔、安特卫普画家与普朗坦《多语圣经》（1568—1573年），为全欧所取：与意、西并列。', 'D3', 'cmp'),
  'tech': ('B', "Ortelius's atlas (1570) and Plantin's press, the largest in Europe: frontier work without a lasting advantage; Mercator was at Duisburg.", '奥特柳斯地图集（1570年）与欧洲最大之普朗坦印坊：前沿而无持久优势；墨卡托在杜伊斯堡。', 'D4', 'sciB')},
  srcs=('council_troubles',))
P('P02097-07', '+ + 0 0 0', "Order: no revolt in the south after Antwerp's fall (1585); Administration: the collateral councils under the Archdukes; the rest ordinary.",
  '秩序：安特卫普陷落（1585年）后南方无叛乱；行政：大公治下沿用三院；余项一般。', {
  'mil': ('B', 'Farnese retook Flanders and Brabant (1579-1589) and Spinola Ostend (1604) with the Army of Flanders: pressed the Dutch Republic.', '法尔内塞收复佛兰德与布拉班特（1579—1589年），斯皮诺拉取奥斯坦德（1604年）：压制荷兰。', 'D1', 'fact'),
  'cult': ('B', 'Lipsius and the Plantin-Moretus press; Rubens came back only in 1608 (G4.1): a regional centre for most of the years.', '利普修斯与普朗坦—莫雷图斯印坊；鲁本斯迟至1608年方归（G4.1）：多数年份为区域中心。', 'D3', 'most'),
  'tech': ('C', 'Tapestry, printing and diamond cutting are crafts of the trade (G3.1); no technique of its own recorded in these years.', '挂毯、印刷与钻石切割属商贸之工艺（G3.1）；此期未见自身之技术。', 'D4', 'g31')})

# ================================================================ THE REST, BY RULE (Governance cells other than C, C lines naming a weakness, and a few lines)
REST = {}
def Q(sid, tests, gov_en, gov_zh, cells=None, srcs=()):
    assert sid not in REST, sid
    REST[sid] = (tests, gov_en, gov_zh, cells or {}, srcs)
# -- Governance read on the five tests
Q('P00341-15', '0 0 0 - 0', 'Succession weak: Mary deposed (1567) and two regents murdered; the Marian civil war ended in 1573; the other tests ordinary.',
  '更替为弱：玛丽被废（1567年），两位摄政遇害；玛丽派内战于1573年结束；余项一般。')
Q('P00432-04', '0 + 0 - 0', "Administration: Gustav's bailiffs and land registers; Succession weak: Eric XIV deposed (1568) and Sigismund ousted (1599).",
  '行政：执行官与土地簿册；更替为弱：埃里克十四世被废（1568年），西吉斯蒙德被逐（1599年）。')
Q('P00539-09', '0 0 0 0 0', "Tests ordinary: viceroys over the three kingdoms; the Germanías (1519-1523) and Zaragoza's rising (1591) put down.",
  '五项皆属一般：总督分治三国；兄弟会之乱（1519—1523年）与萨拉戈萨起事（1591年）皆平。')
Q('P00582-04', '0 0 0 0 -', 'Integration weak: a reduced court, and the realm divided after Mahmud IV (1610); the other tests ordinary.',
  '整合为弱：朝廷局促，马哈茂德四世后（1610年）国土分裂；余项一般。')
Q('P00600-16', '- 0 0 - -', "Order, Succession and Integration weak in 1604-1613: pretenders, rival tsars and a Polish garrison in Moscow; Godunov's years ordinary.",
  '1604—1613年秩序、更替与整合为弱：僭称者、对立之沙皇与波兰驻军莫斯科；戈东诺夫之年为一般。')
Q('P00602-13', '0 0 0 - -', 'Succession weak: wars after Sarsa Dengel (1597); Integration weak: the southern provinces lost to the Oromo.',
  '更替为弱：萨尔萨·丹格尔之后（1597年）争位之战；整合为弱：南方诸省失于奥罗莫人。')
Q('P00640-10', '0 0 0 0 -', "Integration weak: the nayakas drifted away after Talikota; Tirumala's regency at Penukonda held the core.",
  '整合为弱：塔利科塔后诸纳亚克离心；提鲁马拉于佩努孔达摄政，据守核心。')
Q('P00640-11', '0 0 0 0 -', 'Integration weak: the nayakas of Madurai, Tanjore and Gingee independent in practice; the other tests ordinary.',
  '整合为弱：马杜赖、坦焦尔与金吉诸纳亚克实已自立；余项一般。')
Q('P00658-03', '- - 0 - -', 'Order, Administration, Succession and Integration weak: a vacancy (1564-1576) and gongma without power while Tsang took Ü.',
  '秩序、行政、更替与整合为弱：空位（1564—1576年），贡玛无权，藏巴取卫。')
Q('P00663-08', '0 0 + 0 -', "Law: Tümen Khan's code (1576); Integration weak: the princes, Altan above all, acted on their own.",
  '法令：图们汗之法典（1576年）；整合为弱：诸王公，尤以俺答为甚，各自为政。')
Q('P00701-09', '- 0 0 - 0', 'Order and Succession weak: emirs of Harar overthrown in coups and killed in turn.',
  '秩序与更替为弱：哈勒尔诸埃米尔相继为政变所推翻并遇害。')
Q('P00702-14', '0 + + 0 0', 'Administration: Turin made the capital with a senate and a chamber of accounts; Law: Italian and French made the languages of law (1561).',
  '行政：以都灵为都，设元老院与审计院；法令：以意大利语与法语为法律语言（1561年）。')
Q('P00731-06', '- 0 0 - 0', 'Order and Succession weak: three askias in nine years and the civil war of 1588 against Balama al-Saddiq.',
  '秩序与更替为弱：九年三易阿斯基亚，1588年与巴拉马·萨迪克内战。')
Q('P00733-08', '+ 0 0 0 0', 'Order: Haqnazar reunited the hordes (1538-1580); the other tests ordinary: one strong test.',
  '秩序：哈克那扎尔重新统一诸部（1538—1580年）；余项一般：仅一项为强。')
Q('P00736-02', '0 0 0 0 -', 'Integration weak: the mirzas went over to Moscow after Isker fell (1582); the other tests ordinary.',
  '整合为弱：伊斯克尔陷落（1582年）后诸米尔扎投向莫斯科；余项一般。')
Q('P00738-02', '0 0 0 - 0', 'Succession weak: rulers murdered in succession; the other tests ordinary.',
  '更替为弱：统治者相继遇害；余项一般。')
Q('P00743-04', '+ 0 0 0 0', "Order: Panembahan Ratu's long, quiet reign from 1568; the other tests ordinary: one strong test.",
  '秩序：帕能巴汉·拉图自1568年起长期安定之治；余项一般：仅一项为强。')
Q('P00747-05', '0 0 0 0 0', 'Tests ordinary: Fala Raha governors over vassal islands do not count (G8.1); Babullah succeeded his murdered father without war.',
  '五项皆属一般：法拉拉哈总督所辖属岛不计（G8.1）；巴布拉继其遇害之父，未经战事。')
Q('P00749-03', '0 0 0 - 0', 'Succession weak: the regent Tufal Khan held the deposed king; the other tests ordinary.',
  '更替为弱：摄政图法尔汗挟持被废之王；余项一般。')
Q('P00753-05', '0 0 0 - 0', "Succession weak: kings deposed by kinsmen in turn under Bijapur's eye; Order did not fail.",
  '更替为弱：诸王相继为宗亲所废，比贾布尔旁观；秩序未失。')
Q('P00762-06', '0 + 0 0 +', 'Administration: governors appointed in place of the appanage princes; Integration: Herat and Khwarazm held; the other tests ordinary.',
  '行政：以任命之总督取代封地诸王；整合：据守赫拉特与花剌子模；余项一般。')
Q('P00770-05', '0 0 0 - 0', 'Succession weak only after 1618; Abdul Karim and Muhammad ruled 1560-1610 without civil war; the other tests ordinary.',
  '更替仅于1618年后为弱；阿卜杜·卡里木与穆罕默德于1560—1610年在位，无内战；余项一般。')
Q('P00780-01', '0 0 0 - 0', 'Succession weak: regencies for the incapable Albert Frederick from 1578; the other tests ordinary.',
  '更替为弱：1578年起为无能之阿尔布雷希特·弗里德里希摄政；余项一般。')
Q('P00783-03', '- + 0 0 -', 'Order weak: war with the restored Lê across the country; Administration: triennial examinations kept; Integration weak: the south lost.',
  '秩序为弱：与复辟之黎朝举国交战；行政：沿用三年一试；整合为弱：南方失守。')
Q('P00785-06', '0 0 0 0 -', "Integration weak: moving capitals and divided courts under Aceh's and Portugal's attacks; the other tests ordinary.",
  '整合为弱：在亚齐与葡萄牙攻击下迁都分廷；余项一般。')
Q('P00795-05', '0 0 0 0 0', "Tests ordinary: a new capital at Mboul and the electors' rules are offices, not tests (G10).",
  '五项皆属一般：新都姆布尔与选王者之规乃职制，非检验（G10）。')
Q('P00801-05', '0 0 0 0 0', 'Tests ordinary: the tendala, makota and great officers at Kabasa are offices; no test stands out (G10).',
  '五项皆属一般：卡巴萨之滕达拉、马科塔与诸大臣乃职位；无一项突出（G10）。')
Q('P00807-01', '0 + 0 0 +', 'Administration: land returns (sashidashi) and toll barriers abolished; Integration: central Japan held from Azuchi; murdered at Honnō-ji (1582).',
  '行政：指出检地，废关所；整合：自安土据守近畿；本能寺遇害（1582年）。')
Q('P01381-02', '0 0 0 - 0', 'Succession weak: brothers and nobles fought over the throne; the other tests ordinary.',
  '更替为弱：兄弟与贵族争夺王位；余项一般。')
Q('P01383-02', '- 0 - 0 -', 'Order weak: Kandyan risings; Law weak: nobles and monks executed at will; Integration weak: the highlands held only by force.',
  '秩序为弱：康提屡起；法令为弱：任意处决贵族与僧侣；整合为弱：山地仅以武力维持。')
Q('P01430-02', '0 0 0 0 -', 'Integration weak: the Diet split into Catholic and Reformed blocs (the Golden League, 1586); the other tests ordinary.',
  '整合为弱：议会分裂为天主教与归正宗两派（金色同盟，1586年）；余项一般。')
Q('P01436-03', '0 0 0 + 0', 'Succession: the house law of Gera (1598) fixed primogeniture; the other tests ordinary: one strong test.',
  '更替：格拉家法（1598年）确立长子继承；余项一般：仅一项为强。')
Q('P01538-02', '0 0 0 0 0', "Tests ordinary: the khan's court at Köke Khota; the disputed successions after 1607 came late.",
  '五项皆属一般：库库和屯之汗廷；1607年后之继位纷争为时已晚。')
Q('P01570-03', '+ + 0 0 0', "Order: no revolt in the Kantō domains; Administration: cadastral surveys and the retainers' register (1559).",
  '秩序：关东领内无叛乱；行政：检地与家臣役帐（1559年）。')
Q('P01573-02', '0 0 0 - 0', "Succession weak: the Otate war after Kenshin's death (1578-1579); the other tests ordinary.",
  '更替为弱：谦信死后之御馆之乱（1578—1579年）；余项一般。')
Q('P01578-02', '- 0 0 - -', 'Order, Succession and Integration weak: the Three Miyoshi fought Matsunaga in Kyoto and Awa went its own way.',
  '秩序、更替与整合为弱：三好三人众与松永战于京都，阿波自行其是。')
Q('P01580-02', '0 + 0 0 0', 'Administration: land grants re-registered (1553); the other tests ordinary: one strong test.',
  '行政：重新登录知行（1553年）；余项一般：仅一项为强。')
Q('P01581-02', '0 0 0 - 0', 'Succession weak: the succession war (1578-1580); the other tests ordinary.',
  '更替为弱：继位之战（1578—1580年）；余项一般。')
Q('P01612-01', '0 0 0 0 0', 'Tests ordinary: recognition as sultan by the east Javanese lords (1581) is a title, not a test (G10).',
  '五项皆属一般：东爪哇诸侯承认其为苏丹（1581年）乃称号，非检验（G10）。')
Q('P01612-02', '- 0 0 - 0', "Order and Succession weak: Arya Pangiri's usurpation, overthrown by Benawa and Mataram within three years.",
  '秩序与更替为弱：阿利亚·庞吉里篡位，三年内为贝纳瓦与马打蓝所推翻。')
Q('P01615-02', '0 0 0 0 0', "Tests ordinary: rebellions under Dalem Bekung, then Seganing's long reign without revolt.",
  '五项皆属一般：贝昆在位时有叛乱，继以塞加宁长期无乱之治。')
Q('P01629-02', '0 + 0 0 0', 'Administration: the offices of the tumailalang and the harbour-master sabannaraq; the other tests ordinary: one strong test.',
  '行政：设图迈拉朗与港务长萨班纳拉；余项一般：仅一项为强。')
Q('P01630-03', '0 0 0 - 0', 'Succession weak: a ruler murdered; council politics otherwise ordinary.',
  '更替为弱：一位统治者遇害；议事政治余皆一般。')
Q('P02011-01', '0 0 0 0 0', 'Tests ordinary: duke, Landtag and councillors are offices (G10); no strength or failure is recorded.',
  '五项皆属一般：公爵、邦议会与参议乃职位（G10）；未见突出或失败之记载。')
Q('P02079-08', '0 0 0 - 0', "Succession weak: Shane O'Neill's war for the title and English-backed rivals; the other tests ordinary.",
  '更替为弱：沙恩·奥尼尔争夺名号之战与英格兰扶植之对手；余项一般。')
Q('P02092-04', '0 0 0 0 0', 'Tests ordinary: ruled from Paris through a lieutenant; no revolt is recorded.',
  '五项皆属一般：自巴黎经代理人治理；未见叛乱之记载。')
Q('P02093-01', '+ 0 + 0 0', 'Order: no war inside the duchy; Law: bailliage courts and the customs of Lorraine codified (1594).',
  '秩序：公国境内无战事；法令：巴伊法庭与洛林习惯法之编纂（1594年）。')
Q('P02213-02', '- 0 0 - -', "Order, Succession and Integration weak: Sigismund Báthory's abdications, Michael's and Basta's occupations and rival princes.",
  '秩序、更替与整合为弱：西吉斯蒙德·巴托里屡次退位，米哈伊与巴斯塔相继占据，诸侯并立。')
Q('P02217-02', '0 0 0 0 0', 'Tests ordinary: governors and the senate ruled for an absent duke; no revolt is recorded.',
  '五项皆属一般：总督与元老院代不在之公爵治理；未见叛乱之记载。')

SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z, k='size': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='most': ('C', e, z, 'D10', k)
REST_CELLS = {
 'P00255-12': {'econ': ECC('Pratap forbade sowing on the open land to starve the Mughals; hill farming went on in the ordinary way.', '普拉塔普禁于平地播种以困莫卧儿；山地农耕如常。', 'fact'),
               'mil': MILC('Lost Chittor (1568) and Haldighati (1576); Pratap\'s hill war won back most of Mewar by 1597: held its own.', '失奇托尔（1568年）与哈尔迪加蒂（1576年）；普拉塔普至1597年收复大部：守土自保。', 'held'),
               'cult': ('C', 'Udaipur founded (1559) as a refuge capital; the Pratap legend is later fame, not a work of the phase (G4.2).', '乌代浦（1559年）建为避难之都；普拉塔普传说乃后世之名，非本阶段之作（G4.2）。', 'D10', 'g42'),
               'soc': SOCC("Akbar's massacre at Chittor (1568, some 30,000) is named, about 2 % of its people: under a tenth (G9.2).", '写明阿克巴于奇托尔之屠杀（1568年，约三万人），约占人口百分之二：不及十分之一（G9.2）。', 'notoll')},
 'P01538-02': {'econ': ('B', 'Eleven border markets with Ming and the town of Köke Khota made the Tümed a hub of the horse-and-silk trade.', '与明十一处马市及库库和屯城，使土默特成为马绢贸易之枢纽。', 'D9', 'reg')},
 'P00341-15': {'cult': ('B', "Knox's Reformation and Buchanan's Latin verse and histories, read across Europe: distinctive and widely known (§4.3 B).", '诺克斯之宗教改革与布坎南之拉丁诗与史著，为全欧所读：独特而广为人知（§4.3 B）。', 'D10', 'fact')},
 'P00445-15': {'mil': PATRON('Its kings set up and removed by the shahs; Tbilisi held by an Ottoman garrison (1578-1603)', '其王由沙立废；第比利斯为奥斯曼驻军所据（1578—1603年）'),
               'soc': ('D', "Abbas I's campaigns (1614-1617) killed up to 100,000 and deported 130,000-200,000 from Kartli and Kakheti; the phase ran on.", '阿拔斯一世之征伐（1614—1617年）于卡特利与卡赫季杀至十万人，掳十三万至二十万；阶段延续其后。', 'D10', 'deport')},
 'P00451-05': {'mil': MILC("Amina's conquests to Nupe and Kwararafa are known only from later tradition (G5): no campaign is dated.", '阿米娜远征努佩与夸拉拉法仅见于后世传说（G5）：无可定年之战役。', 'def')},
 'P00539-09': {'soc': ('D', "The expulsion of the Moriscos (1609-1614) carried off about a fifth of the Crown's people, a third of Valencia's; the phase ran on.", '驱逐摩里斯科人（1609—1614年）带走约五分之一人口、瓦伦西亚约三分之一；阶段延续其后。', 'D10', 'expel2')},
 'P00549-05': {'econ': ECC('A fishing town under Genoa; small or poor is not a breakdown (G2).', '热那亚治下之渔镇；狭小贫瘠不等于崩坏（G2）。'),
               'mil': PATRON("No forces beyond its walls; its liberty kept under Genoa's protection", '城墙之外无兵；其自由赖热那亚之庇护')},
 'P00576-07': {'econ': ECC('Losing Jodhpur to the Mughals is Military (G3.1); no famine or ruin of trade is recorded.', '失焦特布尔于莫卧儿属军事（G3.1）；未见饥荒或贸易崩溃之记载。', 'conq'),
               'mil': ('D', 'Akbar took Jodhpur (1564) and Chandrasen fought on from the hills until his death (§4.2 D: invader named).', '阿克巴取焦特布尔（1564年），钱德拉森据山抗战至死（§4.2 D：写明侵夺者）。', 'D10', 'overrun'),
               'soc': SOCC('War and flight are named; no famine or toll of about a tenth recorded (G9.2).', '写明战乱与流离；未见饥荒或约十分之一之死亡（G9.2）。', 'notoll')},
 'P00592-04': {'mil': MILC('Wars with the Oromo and the Portuguese held off inland: a defence held, known mostly from tradition (G5).', '与奥罗莫人交战，于内陆拒葡萄牙人：守土而已，多见于传说（G5）。', 'held'),
               'soc': SOCC('Oppressive levies in tradition are not a livelihood fact; no famine or toll of a tenth recorded (G9).', '传说中之苛捐非生计事实；未见十分之一之饥荒或死亡（G9）。', 'rep')},
 'P00600-16': {'mil': MILC('Won Ivangorod back from Sweden (1595); the Polish and Swedish occupation of 1610-1612 came at the end (G4.1).', '自瑞典收复伊万哥罗德（1595年）；波兰与瑞典之占领（1610—1612年）在阶段末（G4.1）。')},
 'P00602-13': {'soc': SOCC('The Oromo migrations displaced people; no famine or toll of about a tenth recorded (G9.2).', '奥罗莫人迁徙致民众流离；未见饥荒或约十分之一之死亡（G9.2）。', 'notoll')},
 'P00640-10': {'mil': ('D', 'Routed at Talikota by Bijapur, Ahmadnagar and Golconda, who sacked Vijayanagara for months (1565; §4.2 D: invaders named).', '于塔利科塔为比贾布尔等诸苏丹所败，都城遭劫数月（1565年；§4.2 D：写明侵夺者）。', 'D10', 'overrun'),
               'cult': ('C', 'Carrying the court to Penukonda is a label (G10): no work of these five years of note.', '迁廷佩努孔达属标签（G10）：此五年无著名作品。', 'D10', 'lab')},
 'P00640-11': {'econ': ECC('A reduced realm at Penukonda and Chandragiri; the Dutch came to Pulicat only in 1610 (G4.1).', '佩努孔达与金德拉吉里之残余疆域；荷兰人迟至1610年方至布利卡特（G4.1）。', 'most')},
 'P00710-07': {'econ': ECC("Its trade with Malacca and Siam declined before Portuguese and Chinese ships; Naha's tribute trade with Ming went on.", '其与马六甲、暹罗之贸易为葡萄牙与中国船所夺；那霸对明朝贡贸易如常。', 'fact'),
               'mil': MILC('Took Amami (1571); the Satsuma conquest (1609) came at the end (G4.1).', '取奄美（1571年）；萨摩之征服（1609年）在阶段末（G4.1）。')},
 'P00725-15': {'econ': ECC("A rich court is a label (G10); Ferrara's farming and crafts of an ordinary Italian state.", '富庶之宫廷属标签（G10）；费拉拉之农耕与工艺，为一般意大利邦国之经济。', 'lab'),
               'soc': SOCC('The Ferrara earthquake of 1570 is named; its deaths were far under a tenth (G9.2).', '写明1570年费拉拉地震；其死亡远不及十分之一（G9.2）。', 'notoll')},
 'P00731-06': {'econ': ECC('Trade cut by the loss of Taghaza and the civil war: an ordinary economy in these years.', '失塔加扎与内战使贸易受阻：此期为一般经济。', 'row')},
 'P00753-05': {'mil': PATRON("Under Bijapur's control from 1580 and annexed in 1619", '1580年起受比贾布尔控制，1619年被并')},
 'P00786-03': {'mil': MILC("Toppur (1616) came at the end (G4.1); Krishnappa's campaigns were local: held its own.", '托普尔之战（1616年）在阶段末（G4.1）；克里希纳帕之征战限于本地：守土自保。')},
 'P00795-05': {'mil': MILC('Danki (1549) won its independence, which opens the phase; Jolof was repulsed after: held its own (§4.2 C).', '丹基之战（1549年）赢得独立，即本阶段之始；此后击退若洛夫：守土自保（§4.2 C）。', 'held')},
 'P00801-05': {'econ': ECC('A capital of tens of thousands is a measure of size (G2); the slave trade began: an ordinary economy.', '数万人之都城乃规模之度（G2）；奴隶贸易初兴：一般经济。')},
 'P00807-01': {'tech': ('B', 'Arquebuses made in quantity at Kunitomo and Sakai within a generation of their arrival (1543): early mastery of a frontier technique.', '火绳枪传入（1543年）一代之内国友与堺即大量制造：率先掌握前沿技术。', 'D10', 'fact')},
 'P01383-02': {'cult': ('C', 'Temples destroyed and Sri Pada given to Shaiva priests are losses, not the D row (§4.3 D).', '毁寺与以圣足山予湿婆派祭司乃损失，非D档（§4.3 D）。', 'D10', 'row')},
 'P01390-07': {'mil': PATRON('Tributary to Vijayanagara after its defeat (1544)', '1544年战败后向毗奢耶那伽罗纳贡')},
 'P01422-04': {'mil': MILC('A militia behind its walls; never overrun or kept by tribute in these years (§4.2 D).', '城内民兵；此期未遭侵夺，亦未纳贡（§4.2 D）。', 'noD')},
 'P01577-02': {'econ': ('B', 'Portuguese trade at Funai and Hakata and ships sent to Luzon: a rich trade centre (§4.1 B).', '府内与博多之葡萄牙贸易及遣船吕宋：富庶之商贸中心（§4.1 B）。', 'D9', 'reg'),
               'cult': ('B', "The Jesuit college at Funai and the Tenshō embassy to Rome (1582): one court's patronage, known abroad.", '府内之耶稣会学院与天正遣欧使节（1582年）：一廷之赞助，闻于域外。', 'D10', 'court')},
 'P01578-02': {'cult': ('C', "Burning Tōdai-ji's hall (1567) is a loss, not the D row (§4.3 D asks for a mainly oral culture).", '焚毁东大寺大佛殿（1567年）乃损失，非D档（§4.3 D指以口述为主之文化）。', 'D10', 'row')},
 'P01579-03': {'mil': MILC('Ishiyama and the Kaga leagues held off Nobunaga for ten years and then fell: a defence held (§4.2 C).', '石山与加贺一揆拒信长十年而终陷：守土而已（§4.2 C）。', 'held'),
               'soc': SOCC('Followers of all ranks under arms are a political fact, not a livelihood fact (G9.3).', '各阶层信众皆执兵乃政治事实，非生计事实（G9.3）。', 'liv')},
 'P01580-02': {'mil': MILC("Masamune's conquests of the Sendō and Aizu (1585-1589) came at the end (G4.1).", '政宗征服仙道与会津（1585—1589年）在阶段末（G4.1）。')},
 'P01629-02': {'tech': ('C', 'Firearms, cannon and brick forts were received and made as others made them (G3.1): the ordinary toolkit.', '火器、火炮与砖堡皆传入，造法同于他处（G3.1）：当世通行技术。', 'D10', 'adopt')},
 'P01630-03': {'mil': MILC('Repelled Gowa and joined the Tellumpocco (1582): a defence held (§4.2 C).', '击退戈瓦，加入三国同盟（1582年）：守土而已（§4.2 C）。', 'held')},
 'P02052-03': {'soc': ('D', "The Thirty Years' War, the Swedish occupation and plague took well over a tenth of its people after 1631; the phase ran on.", '三十年战争、瑞典占领与瘟疫于1631年后致其人口逾十分之一死亡；阶段延续其后。', 'D10', 'ywar')},
 'P02079-08': {'mil': MILC("Clontibret (1595) and the Yellow Ford (1598) came in the Nine Years' War at the end, lost by 1603 (G4.1).", '克朗蒂布雷特（1595年）与黄浅滩（1598年）在阶段末之九年战争中，至1603年败亡（G4.1）。')},
 'P02213-01': {'mil': MILC("Held its ground between the Habsburgs and the Porte; Báthory's victories in Poland were Poland's (G3).", '周旋于哈布斯堡与高门之间以自守；巴托里在波兰之胜利属波兰（G3）。', 'held'),
               'soc': SOCC('Legal toleration of four religions is a law, not a livelihood fact (G9.3).', '四教合法共存乃法律，非生计事实（G9.3）。', 'liv')},
 'P02252-02': {'mil': MILC('Arquebusiers held the mountains against Algiers; Zwawa mercenaries served others (G3): held its own.', '火绳枪兵据山以拒阿尔及尔；兹瓦瓦雇佣兵为他人效力（G3）：守土自保。', 'held')},
 'P02374-01': {'mil': MILC('Shared the rout of the Portuguese at the Lukala (1590) with Ndongo: one battle, a defence held (§4.2 C).', '与恩东戈共败葡萄牙人于卢卡拉（1590年）：一战而已，守土自保（§4.2 C）。', 'held')},
 'P02470-02': {'mil': MILC('Few troops, yet held out against Mataram for six years; overrun only at the end (1636, G4.1).', '兵少，然抗马打蓝六年；迟至阶段末方陷（1636年，G4.1）。', 'noD'),
               'cult': ('B', 'The leading Islamic school of Java, granting legitimacy to rulers from Banten to Ternate: a regional centre (§4.3 B).', '爪哇首要之伊斯兰学府，为万丹至特尔纳特诸王授予正统：区域中心（§4.3 B）。', 'D9', 'reg')},
}
for _sid, _cells in REST_CELLS.items():
    if _sid in REST:
        t = REST[_sid]; REST[_sid] = (t[0], t[1], t[2], dict(t[3], **_cells), t[4])
    else:
        REST[_sid] = ('', '', '', _cells, ())
for _sid, _s in (('P00445-15', ('kakheti_1614',)), ('P00539-09', ('morisco_expulsion',)), ('P02052-03', ('saxony_30yw',))):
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

# The third session of E07 = phases with their mid-year from 1565 up to, not including, 1605 (anchor 11 left for the close)
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 1565 <= (int(p["start"]) + int(p["end"])) / 2 < 1605
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1', '4.2', '4.3'))
assert len(SCOPE) == 167, len(SCOPE)
assert len(FIRST) == 46 or PROBE, len(FIRST)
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


