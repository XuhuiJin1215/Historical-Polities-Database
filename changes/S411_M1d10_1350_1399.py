"""S411 — Stage M1d-10: re-grade of the phases with their mid-year from 1350 up to, not including, 1400 (ladder era
E06, second session) under rubric v4.1.

Scope (roadmap Stage M1, M1d; S401 D0-D4 a). 240 phases have their mid-year from 1350 to 1399, none on 4.x. Two of
them are anchors, Mali 1312-1389 (no. 17) and Venice 1205-1508 (no. 21), left for the M1d close (S401 D3), so 238 rows
are rewritten. First set, all six dimensions read: 83 phases (the S401 list without the two anchors), one of them a
ladder rung (Great Zimbabwe 1250-1450). The other 155 follow by rule. Every touched row records rubric 4.1 and a note
naming the session, the Governance tests and the G8.3 result, each changed or re-worded cell with its decision and
reason, and the source keys (Xuhui's standing instruction, S379). This file keeps the earlier sessions' rule tables
(RULES, WIDE, RS) and adds its own.

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-04-S411-M1d10-1350-1399.md):
  D1  Military, the A test: Timur S kept (undefeated, the Golden Horde broken for good); A kept for Ming under Hongwu and
      the Ottomans 1362-1402 (Kosovo, Nicopolis); A->B for Lithuania, the Teutonic Order, Ethiopia, Milan, Champa,
      Majapahit and England 1307-1399 (G4.1); Aquitaine A->C (the victories were England's); D->C at a phase's end.
  D2  Economy: A kept for Milan 1385-1402; A->B for Timur (wealth of conquest), Bohemia, the Teutonic Order, Mogadishu
      and Majapahit; Ming under Hongwu kept at B (sea ban, failing notes); C->B for the Mamluks 1341-1382 and Aragon.
  D3  Culture: A kept for Timur, Bohemia 1346-1419 and the Mamluks 1341-1382; A->B for Ethiopia, the Hafsids, Tlemcen,
      the Marinids, the Mamluks 1382-1412, Aragon, Granada, Sukhothai, Samudera Pasai and Majapahit.
  D4  Technology: no A (Great Zimbabwe A->C, the rung); B->C for buildings, castles, military arms and received crafts.
  D5  Governance, first set: every line in the five-test form, grade by G8.3 (the Teutonic Order A kept on +5).
  D6  Social welfare and plague: the Black Death inside a phase that ran on after it is D (S410 D6); a later wave
      counts only where a toll of about a tenth in the polity is recorded (England 1361-1362); labels are not D.
  D7  The rungs: Great Zimbabwe to the ladder, but Social welfare C (the ladder's D rests on a label), for the M1d close.
  D8  Long phases: the Venice split (S401 D4) left for the M1d close with anchor 21; a "Long phase:" note for the
      Saudeleur dynasty 1100-1628; the other six over 150 years already have one.
  D9  Wording by rule, grade unchanged.
  D10 The rest by rule (155 phases).
  D11 Versions and what waits (documents only).
Run from the repo root:  python changes/S411_M1d10_1350_1399.py   then  python scripts/validate.py
"""


import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S411'
PART = 'M1d-10'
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

# ================================================================ FIRST SET (83 phases)
# ---- Central America (region out of contact: B goes to the region's leader, Azcapotzalco under Tezozomoc)
P('P00623-01', *HOUSE("three lords of the lake seats at Pátzcuaro, Ihuatzio and Tzintzuntzan; no revolt or broken succession recorded.", '帕茨夸罗、伊瓦齐奥与钦聪灿三湖畔之主共治；未见叛乱或继承断裂。'), {
  'mil': ('C', "Tariácuri united the Pátzcuaro lake lordships; the great conquests came after 1440, beyond the phase's most years (G4.1).", '塔里亚库里统一帕茨夸罗湖诸领；大规模征服在1440年后，不在本阶段多数年份（G4.1）。', 'D1', 'lead'),
  'soc': MESO})
P('P02444-01', '0 0 0 0 0', "Tests ordinary: Tezozomoc ruled Azcapotzalco through his sons as tlatoque of conquered towns; the tributaries lie outside its own territory (G8.1).",
  '五项皆属一般：特索索莫克以诸子为所征城镇之主统治；附庸不在自有领土之内（G8.1）。', {
  'mil': ('B', "Tezozomoc's Tepanecs took Culhuacan, Xaltocan and Tetzcoco's allies: the leading power of central Mexico, a region out of contact.", '特索索莫克之特帕内克人取库尔瓦坎、哈尔托坎及特斯科科诸盟：中美洲首强，属互不相通区域。', 'D1', 'lead'),
  'soc': MESO})
P('P02446-01', '0 0 0 0 0', 'Tests ordinary: the Acolhua tlatoani at Tetzcoco ruled through allied town lords; tributaries lie outside its own territory (G8.1).',
  '五项皆属一般：特斯科科之阿科尔瓦王经盟邦城主统治；附庸不在自有领土之内（G8.1）。', {
  'mil': ('C', "One of several Basin powers, fighting Azcapotzalco until Tezozomoc's war of 1414-1418 ended it.", '盆地数强之一，与阿斯卡波察尔科交战，至1414—1418年特索索莫克之战而亡。', 'D1', 'lead'),
  'soc': MESO})
P('P02448-01', '0 0 0 0 0', 'Tests ordinary: a council of teteuctin under the lords of the four altepetl; no revolt or broken succession recorded.',
  '五项皆属一般：四城邦之主下设贵族议会；未见叛乱或继承断裂。', {
  'mil': ('C', 'Held its valley against its neighbours; its wars stayed in the Puebla-Tlaxcala valley (§4.2 C).', '于邻邦间守其河谷；战事限于普埃布拉—特拉斯卡拉谷地（§4.2 C）。', 'D1', 'lead'),
  'soc': MESO})
# ---- Central Asia
P('P00666-01', '0 0 0 0 -', 'Integration weak: conquered Iran, Khwarazm and Iraq revolted and were retaken, held through appanage princes; the other tests ordinary.',
  '整合为弱：所征伊朗、花剌子模与伊拉克屡叛屡平，以宗王封地维系；余项一般。', {
  'econ': ('B', "Samarkand's caravan trade and the craftsmen carried off from Damascus and Delhi: wealth of conquest, below Ming and Cairo.", '撒马尔罕之商队贸易与掳自大马士革、德里之工匠：征服之财，未及明与开罗。', 'D2', 'conq'),
  'mil': ('S', 'Undefeated, the strongest army of its age: broke the Golden Horde for good (1395), sacked Delhi and took Bayezid at Ankara (1402).', '未尝败绩，当世最强之军：破金帐使之不复振（1395年），掠德里，擒巴耶济德（1402年）。', 'D1', 'stest'),
  'cult': ('A', 'Bibi Khanym, Shah-i Zinda and the Yasavi shrine: Timurid building taken up by Ottomans, Safavids and Mughals, with Florence and Cairo.', '比比哈努姆、沙赫静达与亚萨维陵：帖木儿式建筑为奥斯曼、萨法维、莫卧儿所承，与佛罗伦萨、开罗并列。', 'D3', 'cmp'),
  'tech': ('C', 'Tiled domes are Culture and siege trains Military (G3.1): the ordinary toolkit of its age.', '彩砖穹顶属文化，攻城器械属军事（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('C', 'Massacres of the towns that resisted (Isfahan, 1387) fell mostly outside its own lands; no toll of a tenth in its realm measured.', '屠戮抗命之城（伊斯法罕，1387年）多在其自有领土之外；未见境内十分之一之死亡。', 'D9', 'fact')},
  srcs=('timur_campaigns',))
# ---- Central Europe
P('P00355-10', '0 0 0 - 0', "Succession weak: Wenceslaus IV imprisoned by his lords (1394, 1402) and deposed as king of the Romans (1400); the Golden Bull is the Empire's.",
  '更替为弱：瓦茨拉夫四世两度为贵族所囚，1400年被废德意志王位；《金玺诏书》属帝国。', {
  'econ': ('B', "Prague's New Town (1348), Kutná Hora silver and the Prague groschen: above the ordinary, below Italy and Flanders.", '布拉格新城（1348年）、库特纳霍拉白银与布拉格格罗申：高于一般，未及意大利与佛兰德。', 'D2', 'peer'),
  'mil': ('C', 'Silesia, Lusatia and Brandenburg came by treaty, marriage and purchase; Wenceslaus lost the field to his lords.', '西里西亚、卢萨蒂亚与勃兰登堡得自条约、婚姻与购买；瓦茨拉夫败于本国贵族。', 'D1', 'buy'),
  'cult': ('A', "The first university of central Europe (1348), Parler's St Vitus and Hus's preaching: with Paris and Florence, a centre of learning north of the Alps.", '中欧首所大学（1348年）、帕尔勒之圣维特与胡斯之布道：与巴黎、佛罗伦萨并为拉丁欧洲中心。', 'D3', 'cmp'),
  'tech': ('C', "The Charles Bridge and Parler's vaults are Culture (G3.1): the ordinary toolkit of its age.", '查理大桥与帕尔勒之拱顶属文化（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': ('C', 'No famine or plague toll of about a tenth recorded in Bohemia in these years: ordinary.', '此期波希米亚未见饥荒或约十分之一之瘟疫死亡：一般。', 'D9', 'fact')},
  srcs=('prague_charles',))
P('P00575-05', '+ + + + +', "Order and Integration: Prussia and Pomerelia at peace; Administration: inventories and written accounts in every castle; Law: Kulm law; Succession: masters elected by rule.",
  '秩序与整合：普鲁士与波美雷利亚太平；行政：各堡清册与账簿；法令：库尔姆法；更替：团长依规选举。', {
  'econ': ('B', 'Grain and amber through Danzig, Elbing and Thorn in the Hanse: the leading Baltic grain land, below Italy and Flanders.', '谷物与琥珀经但泽、埃尔宾、托伦入汉萨：波罗的海首要产粮地，未及意大利与佛兰德。', 'D2', 'peer'),
  'mil': ('B', 'Yearly campaigns into Lithuania with guests from all Europe and Gotland taken (1398): hegemony on the Baltic, below the era\'s strongest.', '年年征立陶宛，欧洲各地骑士来援，取哥得兰（1398年）：称雄波罗的海，未及当世最强。', 'D1', 'peer'),
  'tech': CASTLE1},
  srcs=('teutonic_kniprode',))
# ---- East Africa
P('P00420-02', *HOUSE('sultans with a council of the leading lineages; no revolt or broken succession recorded.', '苏丹与诸大族议会共治；未见叛乱或继承断裂。'), {
  'econ': ('B', "Its own coinage, cloth sold to Egypt and Ibn Battuta's busy port (1331): first of the northern coast, below Cairo and Quanzhou.", '自铸钱币，布匹销埃及，伊本·白图泰所见繁忙之港（1331年）：北岸之首，未及开罗与泉州。', 'D2', 'peer'),
  'cult': ('B', 'The Fakhr al-Din mosque (1269) and the qadis and jurists Ibn Battuta met: one city\'s learning and building.', '法赫鲁丁清真寺（1269年）与伊本·白图泰所遇之法官学者：一城之学与营建。', 'D9', 'fact'),
  'tech': ('C', 'Coral-stone building is Culture and toob benadir cloth Economy (G3.1): the ordinary toolkit of its age.', '珊瑚石建筑属文化，贝纳迪尔布属经济（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00602-08', '0 0 0 0 +', 'Integration: Ifat, Hadiya, Damot and Gojjam held under appointed governors and the royal camp; the other tests ordinary: one strong test.',
  '整合：伊法特、哈迪亚、达莫特与戈贾姆由委任总督与御营统辖；余项一般：仅一项为强。', {
  'econ': ('C', 'Plough farming and the trade of the conquered sultanates, whose tribute is Military (G3.1): an ordinary economy.', '犁耕农业与所征诸苏丹国之贸易，其贡赋属军事（G3.1）：一般经济。', 'D2', 'conq'),
  'mil': ('B', 'Amda Seyon conquered Ifat, Hadiya, Damot and Gojjam (1316-1332): hegemony in the Horn, below the era\'s strongest.', '阿姆达·塞永征服伊法特、哈迪亚、达莫特与戈贾姆（1316—1332年）：称雄非洲之角，未及当世最强。', 'D1', 'peer'),
  'cult': ('B', 'The Kebra Nagast and the monastic revival of Ewostatewos and Dabra Libanos: one realm\'s letters, not taken up abroad.', '《诸王荣耀》与埃沃斯塔特沃斯、德卜勒利巴诺斯之修院复兴：一国之文，未为外邦所承。', 'D3', 'level'),
  'soc': ('C', 'No famine or toll of about a tenth recorded; gult tribute to lords and church is a tenure, not a livelihood fact.', '未见饥荒或约十分之一人口死亡；向领主与教会纳古尔特贡属地权，非生计事实。', 'D9', 'fact')})
P('P00604-03', '0 0 0 0 0', "Limited evidence; tests ordinary: Sa'ad ad-Din II ruled to his death at Zeila (1403); no revolt or rival recorded.",
  '证据有限；五项皆属一般：萨阿德丁二世统治至死于泽拉（1403年）；未见叛乱或对立者。', {
  'soc': ('C', 'Ethiopian campaigns ravaged its lowlands, but no famine or toll of about a tenth is recorded (G9.2).', '埃塞俄比亚之征伐蹂躏其低地，然未见饥荒或约十分之一之死亡（G9.2）。', 'D6', 'livd')})
# ---- East Asia
P('P00664-01', '+ + - 0 +', "Order: peace from 1368 to the Jingnan war; Administration: Yellow Registers and fish-scale registers; Law weak: purges of 1380 and 1393; Integration: Yunnan.",
  '秩序：1368年至靖难之役太平；行政：黄册与鱼鳞图册；法令为弱：胡蓝两大案；整合：云南、辽东。', {
  'econ': ('B', '60 million registered (1393) and abandoned land restored, but private sea trade banned (1371) and the paper notes failing: above the ordinary.', '1393年登籍约六千万，复垦荒田，然禁私人海贸（1371年），纸钞贬值：高于一般。', 'D2', 'row'),
  'mil': ('A', 'Drove the Yuan from China, won at Buir Lake (1388) and took Yunnan (1382): with Timur the strongest army of its age.', '逐元出中原，捕鱼儿海大捷（1388年），取云南（1382年）：与帖木儿并为当世最强之军。', 'D1', 'cmp'),
  'cult': ('B', "Song Lian's histories, Gao Qi's poetry and the Yuan History (1370): above the ordinary; the great Ming forms came later.", '宋濂史学、高启诗与《元史》（1370年）：高于一般；明代之大成在其后。', 'D9', 'fact'),
  'tech': ('B', 'Imperial kilns at Jingdezhen (1369) and bronze hand-guns cast by the thousand: craft above the ordinary.', '景德镇御窑（1369年）与成千铸造之铜手铳：工艺高于一般。', 'D4', 'rowup'),
  'soc': ('B', 'Land for the landless, tax remissions and village relief granaries through most of the reign: above the ordinary.', '授无地者以田，蠲免赋税，乡设预备仓，贯穿其世：高于一般。', 'D9', 'fact')},
  srcs=('ming_hongwu',))
# ---- East Europe
P('P00584-07', '0 0 0 0 0', 'Tests ordinary: Algirdas and Kęstutis shared rule without strife; Ruthenian lands held by appanage princes of the house.',
  '五项皆属一般：阿尔吉尔达斯与凯斯图提斯共治无争；罗斯诸地由宗室分封王公据守。', {
  'econ': ('C', 'Furs, wax and the trade of small Ruthenian towns: no economy above the ordinary recorded.', '毛皮、蜂蜡与罗斯小城之贸易：未见高于一般之经济。', 'D2', 'row'),
  'mil': ('B', 'Blue Waters (1362) and Kiev taken, three marches on Moscow (1368-1372): hegemony in eastern Europe, below the era\'s strongest.', '蓝水之战（1362年）取基辅，三攻莫斯科（1368—1372年）：称雄东欧，未及当世最强。', 'D1', 'peer'),
  'soc': ('C', 'No famine or toll of about a tenth recorded; no public provision either: ordinary.', '未见饥荒或约十分之一人口死亡；亦无公共保障：一般。', 'D9', 'fact')})
P('P00589-05', '0 0 0 0 0', "Tests ordinary: Mikhail held Tver for thirty years under the khan's patent; the patent of 1382 is a label.",
  '五项皆属一般：米哈伊尔凭可汗册封据特维尔三十年；1382年之册封属名号。', {
  'mil': ('C', 'Fought Moscow with Lithuanian help and lost: the treaty of 1375 made him Dmitry\'s younger brother (§4.2 C).', '借立陶宛之助与莫斯科交战而败：1375年和约使之为德米特里之弟（§4.2 C）。', 'D1', 'held'),
  'soc': RUSSOC})
P('P00600-12', '0 0 0 + +', 'Succession: Dmitry passed the grand principality to Vasily I by testament (1389); Integration: Nizhny Novgorod and Murom annexed (1392).',
  '更替：德米特里以遗嘱传大公位于瓦西里一世（1389年）；整合：并下诺夫哥罗德与穆罗姆（1392年）。', {
  'econ': ('C', "The grand prince's lands grew by purchase and war; no trade or revenue above the ordinary recorded.", '大公领地以购买与战争扩大；未见高于一般之贸易或岁入。', 'D2', 'row'),
  'mil': ('B', 'Beat Tver (1375) and Mamai at Kulikovo (1380), though Tokhtamysh burned Moscow (1382): hegemony among the Rus\'.', '败特维尔（1375年）与马麦于库利科沃（1380年），虽遭脱脱迷失焚城（1382年）：称雄罗斯。', 'D9', 'fact'),
  'soc': RUSSOC})
P('P02008-04', '0 + 0 0 0', 'Administration: commanderies and advocacies under the master, with Estonia bought from Denmark (1346); quarrels with Riga\'s archbishop: one strong test.',
  '行政：团长之下设辖区与司法区，购得爱沙尼亚（1346年）；与里加大主教相争：仅一项为强。', {
  'econ': ('C', 'Grain and furs went out through Reval and Riga, whose Hanse trade was the towns\' own (G3): the Order\'s economy ordinary.', '谷物与毛皮经雷瓦尔与里加输出，汉萨贸易属诸城（G3）：骑士团自身经济一般。', 'D2', 'g3'),
  'mil': ('C', 'Wars with Lithuania and Pskov fought beside the Prussian Order: one of several rivals (§4.2 C).', '与普鲁士骑士团并肩与立陶宛、普斯科夫交战：数强之一（§4.2 C）。', 'D1', 'peer'),
  'tech': ('C', 'Castles are Military and its guns came from the Hanse towns (G3.1): the ordinary toolkit of its age.', '城堡属军事，火器得自汉萨诸城（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': RUSSOC})
# ---- North Africa
P('P00248-03', '', '', '', {
  'mil': ('D', 'Lost its northern lands piecemeal to the Arab tribes moving up the Nile; the rump held only the country round Soba.', '北方之地为溯尼罗河而上之阿拉伯部落渐次侵夺；残余仅守索巴周边。', 'D1', 'fact')})
P('P00578-08', '- 0 0 - -', 'Order, Succession and Integration weak: the Marinids held Tunis (1347-1350, 1357); the chamberlain Ibn Tafragin made sultans while Bougie and Constantine went their own way.',
  '秩序、更替与整合皆弱：马林王朝两据突尼斯；侍从长伊本·塔弗拉金立废苏丹，布日伊与君士坦丁自立。', {
  'econ': ('C', "Tunis' trade with Aragon and Italy went on through plague and occupation: an ordinary economy.", '突尼斯与阿拉贡、意大利之贸易历疫病与占领而未绝：一般经济。', 'D9', 'fact'),
  'mil': ('D', 'Tunis taken twice by the Marinids (1347, 1357): repeatedly overrun.', '突尼斯两度为马林王朝所取（1347、1357年）：屡遭侵夺。', 'D9', 'fact'),
  'cult': ('B', "The Zaytuna school and Ibn Arafa's teaching; Ibn Khaldun's youth here is not his work: one city's learning.", '宰图纳学校与伊本·阿拉法之讲学；伊本·赫勒敦少年居此非其著述：一城之学。', 'D3', 'one'),
  'tech': ANDT,
  'soc': BD('The Black Death struck Tunis in 1348 and killed both of Ibn Khaldun\'s parents; the phase ran on to 1370.', '1348年黑死病袭突尼斯，伊本·赫勒敦父母皆殁；阶段延至1370年。')},
  srcs=('black_death_toll',))
P('P00581-08', '- 0 0 - 0', 'Order and Succession weak: Tlemcen lost to Marinid armies three times; Abu Hammu deposed by his son (1387) and killed (1389).',
  '秩序与更替为弱：特莱姆森三度失于马林之军；阿布·哈穆为其子所废（1387年），后被杀（1389年）。', {
  'mil': ('C', 'Lost Tlemcen to the Marinids and won it back each time with the Arab tribes: holds its own (§4.2 C).', '特莱姆森屡失于马林王朝，皆借阿拉伯部落收复：守土自保（§4.2 C）。', 'D9', 'fact'),
  'cult': ('B', "Abu Hammu II's mirror for princes and Yahya Ibn Khaldun's history of the dynasty: one court's letters.", '阿布·哈穆二世之君鉴与叶海亚·伊本·赫勒敦之王朝史：一廷之文。', 'D3', 'one')})
P('P00587-08', '- 0 0 - -', 'Order, Succession and Integration weak: viziers and Granada made and murdered sultans from 1358 to 1420; Ceuta lost (1415).',
  '秩序、更替与整合皆弱：1358至1420年维齐尔与格拉纳达立废并弑苏丹；失休达（1415年）。', {
  'cult': ('B', 'Ibn Khaldun and Ibn al-Khatib at the Fez court: two scholars formed elsewhere, one court\'s patronage.', '伊本·赫勒敦与伊本·哈提卜在非斯宫廷：二人皆学成于他处，一廷之赞助。', 'D3', 'one'),
  'soc': ('C', 'No famine or toll of about a tenth recorded in these years; raids by Arab tribes: ordinary.', '此期未见饥荒或约十分之一人口死亡；阿拉伯部落之袭扰：一般。', 'D9', 'fact')})
P('P00590-03', '0 0 0 - 0', 'Succession weak: about a dozen sons and grandsons of al-Nasir raised and deposed by the emirs (1341-1382); the bureaucracy kept working.',
  '更替为弱：纳西尔子孙约十余人为诸埃米尔所立废（1341—1382年）；官僚机构照常运作。', {
  'econ': ('B', "Cairo still the largest city west of China and the Karimi spice trade went on after the plague: above the ordinary.", '开罗仍为中国以西最大城市，疫后卡里米香料贸易未绝：高于一般。', 'D2', 'g1all'),
  'mil': ('B', 'Took Sis and ended Cilicia (1375), but Peter of Cyprus sacked Alexandria (1365): first among its neighbours.', '取西斯，灭奇里乞亚（1375年），然塞浦路斯彼得劫亚历山大（1365年）：称雄邻近。', 'D9', 'fact'),
  'cult': ('A', "The Sultan Hasan madrasa, Ibn Kathir's history and al-Safadi's dictionary: with Florence, Cairo and Damascus taught learning from Morocco to India.", '苏丹哈桑经学院、伊本·凯西尔之史与萨法迪之辞典：与佛罗伦萨并列，开罗与大马士革为远至印度之学术中心。', 'D3', 'cmp'),
  'tech': EGYT,
  'soc': BD('The Black Death (1347-1349) killed perhaps a third or more in Egypt and Syria; the phase ran on to 1382.', '黑死病（1347—1349年）致埃及与叙利亚约三分之一以上人口死亡；阶段延至1382年。')},
  srcs=('black_death_toll',))
P('P00590-09', '- 0 0 - 0', "Order and Succession weak: Mintash and Yalbugha deposed Barquq (1389-1390); Faraj's emirs fought civil wars (1405-1412) and deposed him once.",
  '秩序与更替为弱：明塔什等废巴尔库克（1389年）；法赖吉之埃米尔内战，一度废之（1405年）。', {
  'mil': ('C', "Barquq stood off Timur (1394-1395); Timur's sack of Aleppo and Damascus (1400-1401) came late in the phase (G4.1).", '巴尔库克抵御帖木儿（1394—1395年）；帖木儿劫阿勒颇与大马士革在阶段后期（1400年）。', 'D1', 'most'),
  'cult': ('B', "Ibn Khaldun, formed in Tunis and Fez, taught and judged in Cairo; al-Maqrizi's great works came after 1412.", '伊本·赫勒敦学成于马格里布，在开罗讲学任法官；马克里齐之巨著成于1412年后。', 'D3', 'g42'),
  'tech': EGYT,
  'soc': ('D', "The famine and plague of 1403-1404 emptied Egyptian villages and Timur's armies killed thousands at Damascus: deaths of a tenth or more.", '1403—1404年饥荒与瘟疫使埃及村落空虚，帖木儿之军屠大马士革数千人：死亡约十分之一以上。', 'D9', 'plague')})
# ---- South Africa (rung)
P('P00593-04', '', '', '', {
  'econ': ('B', 'Gold and ivory sent down to Sofala and Kilwa for the Indian Ocean trade: the richest state of southern Africa, below the leaders.', '金与象牙经索法拉、基尔瓦入印度洋贸易：南部非洲最富之国，未及当世领先者。', 'D7', 'rung'),
  'tech': ('C', 'The dry-stone walls are one monument, credited under Culture (G3.1); iron and gold working: the ordinary toolkit of its age.', '干砌石墙为单一建筑，计入文化（G3.1）；冶铁与金器：当世通行技术。', 'D7', 'rungT'),
  'soc': ('C', 'No famine, toll of a tenth or bondage recorded; a rigid three-tier class structure is a label, not a livelihood fact (G9).', '未见饥荒、十分之一之死亡或人身依附；三层阶级属标签，非生计事实（G9）。', 'D7', 'rungC')})

# ---- South Asia
P('P00494-03', '0 0 0 - 0', 'Limited evidence; Succession weak: a weakened court whose last king fell to the coup of Kapilendra (1434).',
  '证据有限；更替为弱：朝廷衰弱，末王为迦毗连陀罗政变所推翻（1434年）。', {
  'econ': ('C', 'Rice farming of the Odisha coast and the Jagannātha temple estates: no trade or revenue above the ordinary recorded.', '奥里萨沿海稻作与贾格纳特神庙田产：未见高于一般之贸易或岁入。', 'D2', 'row'),
  'cult': ('B', 'The Jagannātha cult at Puri, Sanskrit court letters and the first Odia writing: a regional centre.', '普里之贾格纳特信仰、梵文宫廷文学与最早之奥里亚文：区域中心。', 'D9', 'fact'),
  })
P('P00565-04', *HOUSE('two seats, Nallur and Puttalam in the pearling season; no revolt or broken succession recorded.', '两处治所：纳卢尔与采珠季之普塔勒姆；未见叛乱或继承断裂。'), {
  'econ': ('B', 'The pearl fisheries and a fleet of a hundred ships seen by Ibn Battuta (1344): one resource, above the ordinary.', '采珠业与伊本·白图泰所见百艘之船队（1344年）：单一资源，高于一般。', 'D9', 'fact'),
  'mil': ('B', 'The southern Sinhalese rulers paid it tribute and its fleets held the pearl banks: first among its neighbours.', '南方僧伽罗诸王向其纳贡，其船队据有采珠场：称雄邻近。', 'D9', 'fact'),
  'cult': ('C', 'Tamil Saiva temples and letters in the common forms of its age; no work of note.', '泰米尔湿婆派神庙与文字循当世通行之式；无著名作品。', 'D9', 'reg'),
  })
P('P00656-01', '0 + 0 0 +', 'Administration: iqta governors, mint towns and a standing army; Integration: Lakhnauti, Satgaon and Sonargaon united (1352) and held.',
  '行政：伊克塔总督、铸币之城与常备军；整合：统一拉克瑙蒂、萨特冈与索纳尔冈（1352年）并保有之。', {
  'tech': ('C', 'Brick mosques are Culture; arms and river boats: the ordinary toolkit of its age.', '砖构清真寺属文化；兵器与河船：当世通行技术。', 'D9', 'reg')})
# ---- South Europe
P('P00502-04', '- 0 0 - -', 'Order, Succession and Integration weak: risings in 1383 and 1390-1394, ten doges deposed or fled, and the city given to France (1396).',
  '秩序、更替与整合皆弱：1383与1390—1394年起事，十位总督或废或逃，城归法国（1396年）。', {
  'cult': ('C', 'Churches and letters in the common forms of its age; no work of note.', '教堂与文字循当世通行之式；无著名作品。', 'D9', 'lab'),
  'tech': ('B', "Genoese portolan charts and the great carracks of the Black Sea and Flanders runs: seamanship above the ordinary, without a lasting advantage.", '热那亚之波特兰海图与黑海、佛兰德航线之大型卡拉克船：航海高于一般，而无持久优势。', 'D9', 'sciB')})
P('P00517-06', '- 0 0 - 0', 'Order and Succession weak: the Twelve, the Reformers and the Priors each took power by coup (1355, 1368, 1385).',
  '秩序与更替为弱：十二人、改革派与执政团皆以政变掌权（1355、1368、1385年）。', {
  'cult': ('B', "Catherine of Siena's letters and Dialogue: one writer's work, above the ordinary.", '锡耶纳的凯瑟琳之书信与《对话》：一人之作，高于一般。', 'D9', 'fact'),
  'soc': NOW('The Black Death fell before the phase; plague returned in 1363 and 1374 with famine, but no toll of a tenth is measured.', '黑死病在本阶段前；1363、1374年疫病复发并有饥荒，然未见十分之一之死亡统计。')},
  srcs=('pestis_secunda_1361',))
P('P00521-07', '- 0 0 - -', 'Order, Succession and Integration weak: Maria abducted (1379), the island split among four baronial vicars until the Aragonese war of 1392-1398.',
  '秩序、更替与整合皆弱：玛丽亚遭劫（1379年），全岛分属四大贵族，至阿拉贡之战（1392年）。', {
  'econ': ('C', 'Grain still went out through Palermo and Messina; royal revenue lost to the vicars is Governance: ordinary.', '谷物仍经巴勒莫与墨西拿输出；王室岁入落入代理之手属治理：一般。', 'D2', 'size'),
  'mil': ('D', 'The vicars divided the island, and an Aragonese fleet landed the Martins (1392), who fought the barons to 1398.', '代理分据全岛，阿拉贡舰队送马丁父子登陆（1392年），与贵族交战至1398年。', 'D9', 'fact'),
  'soc': ('C', 'No famine or toll of about a tenth recorded; the division of the island is Governance, not a livelihood fact.', '未见饥荒或约十分之一人口死亡；全岛分裂属治理，非生计事实。', 'D6', 'livd')})
P('P00533-04', '+ 0 0 0 0', 'Order: Tvrtko, crowned in 1377, held the magnates in check to his death (1391); the other tests ordinary: one strong test.',
  '秩序：特夫尔特科1377年加冕，至1391年去世制衡诸大贵族；余项一般：仅一项为强。', {
  'econ': ('B', 'Srebrenica silver and lead sold through Ragusa: one resource, above the ordinary.', '斯雷布雷尼察之银铅经拉古萨售出：单一资源，高于一般。', 'D9', 'fact')})
P('P00533-09', '- 0 0 0 0', 'Order weak: the magnates drove Tvrtko out (1366) and he regained Bosnia with Hungarian help (1367).',
  '秩序为弱：诸大贵族逐特夫尔特科（1366年），借匈牙利之助复得波斯尼亚（1367年）。', {
  'econ': ('B', 'Srebrenica silver and lead sold through Ragusa: one resource, above the ordinary.', '斯雷布雷尼察之银铅经拉古萨售出：单一资源，高于一般。', 'D9', 'fact'),
  'mil': ('C', "Held off Louis of Hungary's invasion (1363) and won back Hum: holds its own.", '抵御匈牙利路易之入侵（1363年），收复胡姆：守土自保。', 'D9', 'fact')})
P('P00539-06', '0 + + 0 0', "Administration: the Generalitat (1359) and Peter IV's ordinances for his household and offices; Law: the Usatges and the Consulate of the Sea in force.",
  '行政：总议会（1359年）与佩德罗四世之宫廷与官职条例；法令：《惯例集》与《海事法典》施行。', {
  'econ': ('B', 'Barcelona and Valencia in the Mediterranean trade, the censal debt and the Taula de Canvi (1401): above the ordinary.', '巴塞罗那与瓦伦西亚之地中海贸易、年金公债与兑换银行（1401年）：高于一般。', 'D2', 'rowup'),
  'mil': ('C', 'Held its own against Castile in the War of the Two Peters (1356-1375); Sardinia lost largely to Arborea.', '于两佩德罗之战中与卡斯蒂利亚相持（1356—1375年）；撒丁岛大半失于阿博雷亚。', 'D1', 'held'),
  'cult': ('B', 'Catalan Gothic, Bernat Metge and Eiximenis: one realm\'s letters and building, not on a level with Florence or Paris.', '加泰罗尼亚哥特、梅特赫与埃希梅尼斯：一国之文与营建，未及佛罗伦萨与巴黎。', 'D3', 'level'),
  'soc': BD('The Black Death (1348) killed perhaps a third or more, and the pogroms of 1391 struck the Jewish quarters; the phase ran on to 1412.', '黑死病（1348年）致约三分之一以上人口死亡，1391年又有屠犹之祸；阶段延至1412年。')},
  srcs=('black_death_toll',))
P('P00545-11', '0 0 0 0 -', 'Integration weak: Vidin under Ivan Sratsimir from 1356 and Dobruja under its own despots.',
  '整合为弱：1356年起维丁归伊万·斯拉齐米尔，多布罗加自有专制公。', {
  'econ': ('C', 'Grain and herding; the Black Sea ports belonged to Dobruja and the Genoese: an ordinary economy.', '谷物与畜牧；黑海诸港属多布罗加与热那亚人：一般经济。', 'D2', 'row'),
  'mil': ('C', 'Wars with Byzantium, Serbia and Hungary, holding its core; Ottoman pressure grew only at the end.', '与拜占庭、塞尔维亚、匈牙利交战，保有核心；奥斯曼之压迫至末期方甚。', 'D9', 'fact'),
  'cult': ('B', "The Tarnovo school's translations and the Ivan Alexander Gospels (1355): above the ordinary, within the Slavonic churches.", '特尔诺沃学派之译著与《伊万·亚历山大福音书》（1355年）：高于一般，限于斯拉夫教会。', 'D9', 'fact'),
  'soc': BD('The Black Death reached Bulgaria from the Black Sea (1347-1348); the phase ran on to 1371.', '黑死病自黑海传入保加利亚（1347—1348年）；阶段延至1371年。')},
  srcs=('black_death_toll',))
P('P00545-12', '', '', '', {
  'mil': ('D', "Murad I's vassal from 1376; Tarnovo taken (1393) and Shishman killed (1395).", '1376年起为穆拉德一世之附庸；特尔诺沃陷落（1393年），希什曼被杀（1395年）。', 'D9', 'fact')})
P('P00580-07', '0 0 0 - 0', 'Succession weak: Yusuf I murdered (1354), Muhammad V deposed by Ismail II (1359), who was murdered (1360), and restored (1362).',
  '更替为弱：优素福一世遇弑（1354年），穆罕默德五世被废（1359年），篡位者遇弑，1362年复位。', {
  'cult': ('B', "The Court of the Lions and Ibn al-Khatib's and Ibn Zamrak's verse on its walls: one court's palace and poets.", '狮子院及刻于其壁之伊本·哈提卜与伊本·扎姆拉克诗作：一廷之宫与诗人。', 'D3', 'one'),
  'tech': ANDT,
  'soc': BD('The Black Death (1348-1349) killed the vizier Ibn al-Jayyab and drew plague treatises from Granada and Almería; the phase ran on to 1391.', '黑死病（1348—1349年）夺维齐尔伊本·贾亚卜之命，两地医家皆有疫论；阶段延至1391年。')},
  srcs=('granada_plague', 'black_death_toll'))
P('P00609-07', '- 0 0 - -', 'Order, Succession and Integration weak: Andrew murdered (1345), Hungarian invasions (1348, 1350) and baronial war until Charles of Durazzo took the throne.',
  '秩序、更替与整合皆弱：安德烈遇弑（1345年），匈牙利两度入侵，贵族交战至都拉佐夺位（1381年）。', {
  'econ': ('C', 'Grain, silk and the Florentine banks\' trade went on through the wars; no lasting breakdown recorded: ordinary.', '谷物、丝绸与佛罗伦萨银行之贸易历战乱未绝；未见持久崩坏：一般。', 'D2', 'row'),
  'mil': ('D', 'Louis of Hungary took Naples twice (1348, 1350) and Joanna fled to Provence: repeatedly overrun.', '匈牙利路易两度取那不勒斯（1348、1350年），乔安娜出奔普罗旺斯：屡遭侵夺。', 'D9', 'fact'),
  'soc': BD('The Black Death (1348) killed perhaps a third or more, amid the Hungarian war; the phase ran on to 1381.', '黑死病（1348年）致约三分之一以上人口死亡，又逢匈牙利之战；阶段延至1381年。')},
  srcs=('black_death_toll',))
P('P00609-08', '- 0 0 - -', 'Order, Succession and Integration weak: Charles III murdered in Hungary (1386); Louis II of Anjou held Naples against Ladislaus (1387-1399).',
  '秩序、更替与整合皆弱：查理三世遇弑于匈牙利（1386年）；安茹的路易二世据那不勒斯相抗至1399年。', {
  'mil': ('C', "Ladislaus' conquest of Rome and central Italy (1408-1414) came in the phase's last years (G4.1); before it a war over its own throne.", '拉迪斯拉斯取罗马与意大利中部（1408—1414年）在阶段末年（G4.1）；此前为王位内战。', 'D1', 'most')})
P('P00669-01', *HOUSE("Lazar ruled with the magnates' assent and held Moravian Serbia to his death at Kosovo (1389).", '拉扎尔得诸大贵族认可，统治摩拉瓦塞尔维亚至科索沃阵亡（1389年）。'), {
  'econ': ('B', 'Novo Brdo silver, among the richest mines of Europe, sold through Ragusa: one resource, above the ordinary.', '新布尔多白银为欧洲最富矿之一，经拉古萨售出：单一资源，高于一般。', 'D9', 'fact'),
  'mil': ('B', 'Beat the Ottomans at Pločnik (1386) and fought Murad to a standstill at Kosovo (1389): above the ordinary.', '于普洛奇尼克败奥斯曼（1386年），于科索沃与穆拉德相持（1389年）：高于一般。', 'D9', 'fact')})
P('P00685-12', '+ + 0 0 +', 'Order: no revolt after the coup of 1385; Administration: the Council of State and a central treasury; Integration: Verona to Siena held under vicars.',
  '秩序：1385年政变后无叛乱；行政：国务会议与中央财库；整合：自维罗纳至锡耶纳由代理统辖。', {
  'econ': ('A', 'Lombard cloth, fustian and armour and the largest revenue of any Italian prince: with Venice and Florence among the richest economies of Europe.', '伦巴第毛呢、粗斜纹布与盔甲，岁入冠于意大利诸君：与威尼斯、佛罗伦萨并为欧洲最富。', 'D2', 'cmp'),
  'mil': ('B', 'Took Verona, Padua, Pisa, Siena and Bologna (1387-1402): hegemony in Italy, below the era\'s strongest.', '取维罗纳、帕多瓦、比萨、锡耶纳与博洛尼亚（1387—1402年）：称雄意大利，未及当世最强。', 'D1', 'peer'),
  'cult': ('B', "The Duomo (1386), the Certosa of Pavia (1396) and the Visconti library: above the ordinary, below Florence.", '米兰大教堂（1386年）、帕维亚修道院（1396年）与维斯孔蒂藏书：高于一般，未及佛罗伦萨。', 'D9', 'fact'),
  'tech': ('C', 'The Duomo\'s Gothic is Culture (G3.1): the ordinary toolkit of its age.', '大教堂之哥特式属文化（G3.1）：当世通行技术。', 'D4', 'g31')})
P('P00702-10', '0 + 0 0 0', 'Administration: the chambre des comptes at Chambéry and councils at Chambéry and Turin; the other tests ordinary: one strong test.',
  '行政：尚贝里审计院及尚贝里与都灵之议会；余项一般：仅一项为强。', {
  'soc': BD('The Black Death (1348) struck Savoy and Piedmont, followed by famine; the phase ran on to 1391.', '黑死病（1348年）袭萨伏依与皮埃蒙特，继以饥荒；阶段延至1391年。')},
  srcs=('black_death_toll',))
P('P00787-04', '0 + 0 - 0', "Administration: the convent's langues and the responsions of Europe's commanderies; Succession weak: rival masters in the Western Schism (1383-1395).",
  '行政：骑士团诸语区与欧洲各分团之上缴；更替为弱：西方教会大分裂中对立大团长（1383—1395年）。', {
  'econ': ('C', "The commanderies' responsions came from Europe (G3); Rhodes' own trade and farming were ordinary.", '分团上缴来自欧洲（G3）；罗得岛自身之贸易与农耕一般。', 'D2', 'g3'),
  'tech': CASTLE1,
  'soc': BD('The Black Death reached Rhodes with the Levant trade (1347-1348); the phase ran on to 1421.', '黑死病随黎凡特贸易传至罗得岛（1347—1348年）；阶段延至1421年。')},
  srcs=('black_death_toll',))
P('P02177-03', '- 0 0 - 0', 'Order and Succession weak: Fregnano\'s rising (1354), Cangrande II killed by his brother Cansignorio (1359), Antonio\'s murder of Bartolomeo (1381).',
  '秩序与更替为弱：弗雷尼亚诺起事（1354年），坎格兰德二世为弟所杀，1381年兄弟相杀。', {
  'cult': ('B', 'Castelvecchio and the Scaliger tombs of Cansignorio: one city\'s works, above the ordinary.', '老城堡与坎西尼奥里奥之斯卡利杰里墓：一城之作，高于一般。', 'D9', 'fact'),
  'soc': BD('The Black Death (1348) killed perhaps a third or more in Verona; the phase ran on to 1387.', '黑死病（1348年）致维罗纳约三分之一以上人口死亡；阶段延至1387年。')},
  srcs=('black_death_toll',))
P('P02180-06', '0 0 + 0 0', 'Law: the Constitutions of the Patria (1366) in the parliament; the nobles had killed the patriarch Bertrand (1350): one strong test.',
  '法令：议会颁行《祖国宪章》（1366年）；诸贵族曾杀宗主教贝特朗（1350年）：仅一项为强。', {
  'soc': NOW('The Black Death and the earthquake of 1348 fell before the phase; later waves named, no toll of a tenth measured.', '黑死病与1348年地震在本阶段前；后续疫情写明，未见十分之一之死亡。')},
  srcs=('pestis_secunda_1361',))
P('P02183-01', *HOUSE('the Gonzaga ruled through a family signoria and a small court; no revolt recorded.', '贡扎加家族以家族僭主制与小朝廷统治；未见叛乱。'), {
  'soc': BD('The Black Death (1348) killed perhaps a third or more in Mantua and Reggio; the phase ran on to 1369.', '黑死病（1348年）致曼托瓦与雷焦约三分之一以上人口死亡；阶段延至1369年。')},
  srcs=('black_death_toll',))
P('P02184-01', *HOUSE('the Malatesta ruled Rimini as papal vicars from 1355; no revolt recorded.', '马拉泰斯塔家族自1355年为教宗代理治里米尼；未见叛乱。'), {
  'mil': ('C', 'Its lords fought as hired captains for others; Rimini itself held its own in local wars.', '其君主为他邦雇佣统兵；里米尼本身于地方战事中守土自保。', 'D1', 'svc'),
  'soc': NOW('The Black Death fell before the phase; later waves named, no toll of about a tenth in it recorded.', '黑死病在本阶段前；后续疫情写明，未见约十分之一之死亡。')},
  srcs=('pestis_secunda_1361',))
P('P02187-06', '', '', '', {
  'soc': NOW('A three-year phase after the Black Death; no famine or toll of about a tenth recorded in it.', '黑死病后之三年阶段；其间未见饥荒或约十分之一之死亡。')})
P('P02188-06', '', '', '', {
  'cult': ('B', 'The Chronicle of the Morea, written in Greek and French versions: one work, above the ordinary.', '《摩里亚编年史》，有希腊文与法文本：一部作品，高于一般。', 'D9', 'fact'),
  'soc': BD('The Black Death reached the Morea (1347-1348); the phase ran on to 1383.', '黑死病传至摩里亚（1347—1348年）；阶段延至1383年。')},
  srcs=('black_death_toll',))
P('P02193-02', '', '', '', {
  'soc': NOW('The Black Death fell before the phase; later waves named, no toll of about a tenth in it recorded.', '黑死病在本阶段前；后续疫情写明，未见约十分之一之死亡。')})
P('P02205-02', '0 0 0 - -', 'Succession and Integration weak: Theodore II and his kin divided Berat, held under Ottoman suzerainty after Kosovo.',
  '更替与整合为弱：特奥多尔二世及其族人分据培拉特，科索沃后受奥斯曼宗主权。', {
  'mil': PAT('An Ottoman tributary after Kosovo (1389), its lords serving the sultan: survives under a patron.', '科索沃（1389年）后为奥斯曼之纳贡者，其君主为苏丹效力：依庇护存续。')})
P('P02214-02', '- 0 0 0 -', 'Order and Integration weak: Arborea held most of the island as a rival government; the first parliament (1355) met at Cagliari.',
  '秩序与整合为弱：阿博雷亚作为对立政权据有全岛大半；首届议会（1355年）于卡利亚里召开。', {
  'econ': ('C', 'Cagliari and Alghero kept their trade; a small territory is not a breakdown (G2): ordinary.', '卡利亚里与阿尔盖罗之贸易仍在；疆域狭小不等于崩坏（G2）：一般。', 'D2', 'size'),
  'mil': ('D', 'Reduced to Cagliari and Alghero by Arborea (1365-1392): repeatedly overrun.', '为阿博雷亚压缩至卡利亚里与阿尔盖罗（1365—1392年）：屡遭侵夺。', 'D9', 'fact'),
  'soc': NOW('The Black Death fell before the phase; war and later waves named, no toll of about a tenth recorded.', '黑死病在本阶段前；战事与后续疫情写明，未见约十分之一之死亡。')})

# ---- Southeast Asia
P('P00153-21', *HOUSE('Po Binasuor held power alone, and Champa fell apart at his death (1390).', '制蓬峩独揽大权，其死后（1390年）占城分崩。'), {
  'mil': ('B', 'Po Binasuor sacked Thăng Long (1371, 1377-1378) and regained the lost provinces: hegemony against its neighbour, below the era\'s strongest.', '制蓬峩劫升龙（1371、1377—1378年），收复失地：称雄邻近，未及当世最强。', 'D1', 'peer')})
P('P00572-06', '', '', '', {
  'cult': ('B', "Chu Văn An's teaching of the classics and the Confucian scholars at court: above the ordinary, within its own land.", '朱文安之经学讲授与朝中儒臣：高于一般，限于本国。', 'D9', 'fact')})
P('P00572-08', '0 + 0 - 0', "Administration: Hồ Quý Ly's paper money (1396) and limits on estates (1397); Succession weak: Trần Phế Đế deposed and killed (1388).",
  '行政：胡季犛之纸币（1396年）与限田（1397年）；更替为弱：陈废帝被废并遇害（1388年）。', {
  'mil': ('D', 'Thăng Long sacked by Chế Bồng Nga in 1371, 1377-1378 and 1383: repeatedly overrun.', '升龙于1371、1377—1378、1383年为制蓬峩所劫：屡遭侵夺。', 'D9', 'fact'),
  'cult': ('B', 'Confucian scholarship and early Nôm writing at court: above the ordinary, within its own land.', '儒学与宫廷早期字喃写作：高于一般，限于本国。', 'D9', 'fact')})
P('P00585-06', '0 0 0 0 -', 'Integration weak: the vassal towns broke away while Li Thai ruled from Si Satchanalai and Phitsanulok.',
  '整合为弱：李泰治于西萨查纳莱与彭世洛之际，附庸诸城离去。', {
  'mil': ('C', 'One Ayutthaya invasion (1349) and no repeated overrunning recorded: holds its own (§4.2 D).', '阿瑜陀耶一次入侵（1349年），未见屡遭侵夺：守土自保（§4.2 D）。', 'D1', 'noD'),
  'cult': ('B', "Li Thai's Traibhumikatha, the founding text of Thai Buddhist cosmology: one work, read across the Tai lands only.", '李泰之《三界经》为泰国佛教宇宙论之奠基之作：一部作品，仅流布于泰人诸邦。', 'D3', 'one')})
P('P00585-07', '', '', '', {
  'mil': PAT("Submitted to Ayutthaya (1378) and ruled as its tributary: survives under a patron.", '臣服阿瑜陀耶（1378年），为其纳贡之国：依庇护存续。')})
P('P00601-04', '0 0 + 0 0', "Law: qadis and Shafi'i jurists at the court Ibn Battuta saw (1345-1346); the other tests ordinary: one strong test.",
  '法令：伊本·白图泰所见宫廷之法官与沙斐仪派学者（1345—1346年）；余项一般：仅一项为强。', {
  'cult': ('B', "A centre of Shafi'i learning from which Islam spread to Malacca and the archipelago: first of the Malay ports, not a world centre.", '沙斐仪派学术中心，伊斯兰教由此传至马六甲与群岛：区域之首，非世界中心。', 'D3', 'peer')})
P('P00616-06', '+ + + 0 0', "Order: the Sadeng and Keta rising put down (1331); Administration: the council of ministers and the bhre governors; Law: the Kutaramanawa code.",
  '秩序：平定萨登与克塔之乱（1331年）；行政：大臣会议与诸布雷总督；法令：《库塔拉玛纳瓦》法典。', {
  'econ': ('B', 'Java\'s rice and its tributaries\' spice and sandalwood through Tuban and Gresik: first of the islands, below Ming and Cairo.', '爪哇之稻米与诸属邦之香料、檀香经杜板、锦石贸易：群岛之首，未及明与开罗。', 'D2', 'peer'),
  'mil': ('B', "Gajah Mada's fleets took Bali (1343) and Palembang (1377); 98 tributaries listed: hegemony in the archipelago.", '加查·马达之舰队取巴厘（1343年）与巨港（1377年），录九十八属邦：称雄群岛。', 'D1', 'peer'),
  'cult': ('B', "The Nagarakretagama (1365), Sutasoma and Trowulan's brick temples: a regional centre whose forms lived on in Bali.", '《爪哇史颂》（1365年）、《苏多梭玛》与特罗乌兰砖构神庙：区域中心，其形式传于巴厘。', 'D3', 'peer'),
  'tech': ('C', 'The cetbang guns copied Chinese pieces and brick building was received (G3.1): the ordinary toolkit of its age.', '火铳仿中国之器，砖构亦承自既有（G3.1）：当世通行技术。', 'D4', 'adopt')},
  srcs=('majapahit_court',))
P('P00618-05', '0 0 0 - 0', "Succession weak: Sam Fang Kaen's brother fought him for the throne with Chinese help (1401-1402); Saen Muang Ma's peace before it.",
  '更替为弱：三方坎之弟借中国之助与之争位（1401—1402年）；此前有森勐玛之太平。', {
  'econ': ('C', 'Rice farming and caravan trade with Yunnan: no surplus or trade above the ordinary recorded.', '稻作与通云南之商队贸易：未见高于一般之剩余或贸易。', 'D2', 'row')})
P('P00662-04', '+ 0 0 0 0', 'Order: Thado Minbya reunited Upper Burma and ended the Shan raids within it; the other tests ordinary: one strong test.',
  '秩序：他拖弥婆耶重统上缅甸，平其境内掸人之扰；余项一般：仅一项为强。', {})
# ---- West Asia
P('P00480-06', *HOUSE("the house of Turan Shah ruled through its amirs; no revolt or broken succession recorded.", '图兰沙家族经其埃米尔统治；未见叛乱或继承断裂。'), {
  'econ': ('B', "Hormuz, the entrepôt of the Gulf for horses, pearls and Indian cloth: one port's trade, above the ordinary.", '霍尔木兹为海湾马匹、珍珠与印度布匹之转口港：一港之贸易，高于一般。', 'D9', 'fact'),
  'mil': PAT('Paid tribute to the Muzaffarids and then to Timur\'s sons: survives under a patron.', '先后向穆扎法尔王朝及帖木儿诸子纳贡：依庇护存续。')})
P('P00543-06', '', '', '', {
  'econ': ('C', 'Herding and farming in the Lur highlands; a small territory is not a breakdown (G2): ordinary.', '卢尔山地之畜牧与农耕；疆域狭小不等于崩坏（G2）：一般。', 'D2', 'size'),
  'mil': PAT('Laid waste by Timur (1386) and held as his tributary: survives under a patron.', '为帖木儿所蹂躏（1386年），为其纳贡之属：依庇护存续。')})
P('P00548-07', '0 0 0 0 -', 'Integration weak: Famagusta held by Genoa from 1373; the barons kept castles of their own.',
  '整合为弱：1373年起法马古斯塔为热那亚所据；诸男爵各有城堡。', {
  'soc': LATSOC})
P('P00583-04', '0 0 0 - 0', "Succession weak: rival claimants within the house and an overlord's interventions in Sistan.",
  '更替为弱：家族内对立之觊觎者与宗主对锡斯坦之干预。', {})
P('P00596-02', '0 0 0 - 0', 'Succession weak: rival claimants and short reigns among the Usfurid emirs.',
  '更替为弱：乌斯富尔埃米尔之间对立觊觎者与短暂统治。', {
  'mil': PAT('An emirate under Hormuz, paying it tribute: survives under a patron.', '受霍尔木兹统辖并纳贡之埃米尔国：依庇护存续。')})
P('P00614-04', '', '', '', {
  'mil': PAT('Bayezid I took Kastamonu (1392) and Isfendiyar held Sinop as his vassal: survives under a patron.', '巴耶济德一世取卡斯塔莫努（1392年），伊斯芬迪亚尔以附庸据锡诺普：依庇护存续。')})
P('P00621-06', '+ + 0 0 +', "Order: only Savcı's revolt (1385) inside the realm; Administration: timar registers and the beylerbeyi of Rumelia and Anatolia; Integration: Balkan and Anatolian lands held.",
  '秩序：境内仅萨夫哲之叛（1385年）；行政：蒂玛尔名册与两大总督区；整合：保有巴尔干与安纳托利亚。', {
  'econ': ('B', "Bursa's silk and caravan trade and the Balkan land revenue: above the ordinary.", '布尔萨之丝绸与商队贸易及巴尔干之田赋：高于一般。', 'D9', 'fact'),
  'mil': ('A', 'Kosovo (1389) and Nicopolis (1396), routing a crusade from Hungary, France and Germany: with Timur and Ming the strongest armies of its age.', '科索沃（1389年）与尼科波利斯（1396年）击溃匈、法、德之十字军：与帖木儿、明并为当世最强之军。', 'D1', 'cmp')})
P('P00624-05', '', '', '', {
  'mil': PAT('Sold its western lands to Murad I (1374) and lived under Ottoman suzerainty: survives under a patron.', '将西部领地售予穆拉德一世（1374年），受奥斯曼宗主权：依庇护存续。')})
P('P00629-02', '- 0 0 - -', 'Order, Succession and Integration weak: Shah Shuja fought his brother Shah Mahmud, who took Shiraz with Jalayirid help (1364-1366).',
  '秩序、更替与整合皆弱：沙·舒贾与其弟交战，其弟借札剌亦儿之助取设拉子（1364—1366年）。', {
  'cult': ('B', "Hafiz's ghazals at the Shiraz court and the Shiraz school of painting: one court's letters, above the ordinary.", '哈菲兹在设拉子宫廷之抒情诗与设拉子画派：一廷之文，高于一般。', 'D9', 'fact')})
P('P00629-05', '- 0 0 - -', "Order, Succession and Integration weak: the princes fought each other under Timur's suzerainty until he killed them (1393).",
  '秩序、更替与整合皆弱：诸王子于帖木儿宗主权下相攻，终为其所杀（1393年）。', {
  'mil': PAT("Held its cities as Timur's vassals from 1384: survives under a patron.", '1384年起以帖木儿附庸之身据守诸城：依庇护存续。')})
P('P00637-05', '- 0 0 - -', 'Order, Succession and Integration weak: the emirs acted on their own under the boy sultan Ali until Kadi Burhan al-Din took power (1381).',
  '秩序、更替与整合皆弱：幼主阿里之下诸埃米尔各行其是，至卡迪·布尔汉丁掌权（1381年）。', {})
P('P00638-05', '- 0 0 - -', 'Order, Succession and Integration weak: Ahmad killed his brother Husayn (1382), lost Tabriz and Baghdad to Timur and the Turkmens.',
  '秩序、更替与整合皆弱：艾哈迈德杀其兄侯赛因（1382年），失大不里士与巴格达于帖木儿与土库曼人。', {
  'mil': ('D', 'Baghdad taken by Timur (1393, 1401) and Tabriz lost: repeatedly overrun.', '巴格达两度为帖木儿所取（1393、1401年），失大不里士：屡遭侵夺。', 'D9', 'fact')})
P('P00650-02', '', '', '', {
  'mil': PAT("Mutahharten held Erzincan as Timur's vassal, then under the Ottomans: survives under a patron.", '穆塔哈尔滕先以帖木儿附庸据埃尔津詹，后归奥斯曼：依庇护存续。')})
P('P01067-09', '- 0 0 - 0', 'Order and Succession weak: rival sharifs fought for Mecca and the Mamluks installed and removed them.',
  '秩序与更替为弱：诸谢里夫争夺麦加，马穆鲁克立废之。', {
  'cult': ('C', "The Haram's learning is the Muslim world's, hosted rather than created by the sharifs (G3): ordinary.", '禁寺之学属整个伊斯兰世界，谢里夫寄托而非创造（G3）：一般。', 'D3', 'g3')})
P('P01413-01', '- 0 0 - 0', 'Order and Succession weak: civil war and coups between the western Georgian princes (1387-1392).',
  '秩序与更替为弱：西格鲁吉亚诸王公间之内战与政变（1387—1392年）。', {})
P('P01413-02', '- 0 0 - 0', 'Order and Succession weak: civil war and coups between the western Georgian princes (1396-1401).',
  '秩序与更替为弱：西格鲁吉亚诸王公间之内战与政变（1396—1401年）。', {})
P('P01933-06', '', '', '', {
  'mil': PAT('Paid tribute to Timur and then to the Qara Qoyunlu at Mardin: survives under a patron.', '于马尔丁先后向帖木儿与黑羊王朝纳贡：依庇护存续。')})
P('P01953-02', '', '', '', {
  'econ': ('C', 'A small district and a few towns; a small territory is not a breakdown (G2): ordinary.', '一小郡与数城；疆域狭小不等于崩坏（G2）：一般。', 'D2', 'size'),
  'mil': PAT('Held its district under the Eretnids and then Karaman: survives under a patron.', '先后于埃雷特纳与卡拉曼治下据其郡：依庇护存续。')})
P('P01955-02', '', '', '', {
  'econ': ('C', 'A small district and a few towns; a small territory is not a breakdown (G2): ordinary.', '一小郡与数城；疆域狭小不等于崩坏（G2）：一般。', 'D2', 'size')})
P('P01956-01', '', '', '', {
  'econ': ('C', 'A small district and a few towns; a small territory is not a breakdown (G2): ordinary.', '一小郡与数城；疆域狭小不等于崩坏（G2）：一般。', 'D2', 'size')})
P('P01958-04', '0 0 0 - 0', 'Succession weak: a contested succession in a four-year phase under Timur\'s shadow.',
  '更替为弱：四年阶段中继承有争，处帖木儿之威下。', {
  'econ': ('C', 'A small district and a few castles; a small territory is not a breakdown (G2): ordinary.', '一小郡与数座城堡；疆域狭小不等于崩坏（G2）：一般。', 'D2', 'size'),
  'mil': PAT("Held its castles under Timur's suzerainty: survives under a patron.", '于帖木儿宗主权下据守诸堡：依庇护存续。')})
# ---- West Europe
P('P00339-06', '0 + 0 - -', 'Administration: the aides and hearth taxes from 1360; Succession weak: two kings of France (1422-1453); Integration weak: Burgundy and Brittany apart.',
  '行政：1360年起补助税与户税；更替为弱：1422年后两王并立；整合为弱：勃艮第、布列塔尼自立。', {
  'mil': ('B', "Charles V and du Guesclin won back most of the English lands (1369-1380) and the final wars ended at Castillon (1453): above the ordinary.", '查理五世与迪盖克兰收复英占之地大半（1369—1380年），终战于卡斯蒂永（1453年）：高于一般。', 'D9', 'fact'),
  'tech': ('C', "The Bureau brothers' artillery came in the phase's last years and guns are Military (G3.1): the ordinary toolkit of its age.", '比罗兄弟之火炮在阶段末年，火炮属军事（G3.1）：当世通行技术。', 'D4', 'g31'),
  'soc': BD('The Black Death (1348) killed perhaps a third or more, followed by the routiers and the Jacquerie (1358); the phase ran on to 1453.', '黑死病（1348年）致约三分之一以上死亡，继以游兵与扎克雷起义（1358年）；阶段延至1453年。')},
  srcs=('black_death_toll',))
P('P00487-09', '0 + + - 0', 'Administration: the Exchequer, wool customs and justices of the peace; Law: the common-law courts and Statute of Treasons; Succession weak: Edward II deposed (1327).',
  '行政：财政署、羊毛关税与治安法官；法令：普通法法院与《叛逆法》；更替为弱：1327年废爱德华二世。', {
  'mil': ('B', "Longbow armies won Crécy (1346) and Poitiers (1356), but Bannockburn (1314) and the losses after 1369 frame them: hegemony for part of the phase.", '长弓军胜克雷西与普瓦捷，然前有班诺克本之败（1314年），后有1369年后之失地：仅部分年份称雄。', 'D1', 'most'),
  'tech': ('B', "The Oxford Calculators' mean-speed theorem and Wallingford's astronomical clock (1327-1336): science above the ordinary, without a lasting advantage.", '牛津计算者之平均速度定理与沃灵福德之天文钟（1327—1336年）：科学高于一般，而无持久优势。', 'D9', 'sciB'),
  'soc': ('D', 'The Black Death (1348-1349) killed about a third and the pestis secunda (1361-1362) about a fifth: deaths of a tenth or more.', '黑死病致约三分之一死亡，1361—1362年复疫又约五分之一：死亡逾十分之一。', 'D6', 'wave')},
  srcs=('black_death_toll', 'pestis_secunda_1361'))
P('P02084-06', '0 0 0 0 -', 'Integration weak: most of the duchy lost to France after 1369; Bordeaux and the coast held to 1453.',
  '整合为弱：1369年后公国大半失于法国；波尔多与沿海保至1453年。', {
  'mil': ('C', "The Black Prince's victories (1356, 1367) were England's armies; for most of its years the duchy only held the Bordelais (G4.1).", '黑太子之胜（1356、1367年）属英格兰之军；多数年份公国仅保波尔多一带（G4.1）。', 'D1', 'g3'),
  'cult': ('C', "The Black Prince's court at Bordeaux lasted a decade (1362-1372): no work of the duchy's own for most of its years.", '黑太子之波尔多宫廷仅存十年（1362—1372年）：多数年份无公国自身之作。', 'D3', 'most'),
  'soc': BD('The Black Death (1348) struck Bordeaux, followed by chevauchées and routiers; the phase ran on to 1453.', '黑死病（1348年）袭波尔多，继以骑行劫掠与游兵；阶段延至1453年。')},
  srcs=('black_death_toll',))
P('P02085-06', '- 0 0 - -', 'Order, Succession and Integration weak: Blois and Montfort fought as rival dukes, backed by France and England, until Auray (1364).',
  '秩序、更替与整合皆弱：布卢瓦与蒙福尔作为对立公爵交战，分得法、英支持，至欧赖之战（1364年）。', {
  'econ': ('D', 'Two decades of sieges and burnings across the duchy: a breakdown inside the phase.', '二十年围城与焚掠遍及公国：阶段内之崩坏。', 'D9', 'fact')})

# ================================================================ THE REST, BY RULE (Governance cells other than C, C lines naming a weakness, and a few lines)
def Q(sid, tests, gov_en, gov_zh, cells=None, srcs=()):
    assert sid not in REST, sid
    REST[sid] = (tests, gov_en, gov_zh, cells or {}, srcs)
# Governance B or D read on the five tests
Q('P00176-23', '- 0 0 - -', "Order, Succession and Integration weak: the civil wars of 1341-1347 and 1352-1357, the Zealots' Thessalonica (1342-1350) and Serbian conquests.",
  '秩序、更替与整合皆弱：1341—1347与1352—1357年内战，狂热派据塞城，塞尔维亚侵占。')
Q('P00176-24', '- 0 0 - -', "Order, Succession and Integration weak: Andronikos IV's civil war (1373-1379), emperors made by Ottoman favour, the Morea held apart.",
  '秩序、更替与整合皆弱：安德洛尼卡四世内战（1373—1379年），皇帝由奥斯曼所立，摩里亚分治。')
Q('P00317-15', '- 0 0 - -', 'Order, Succession and Integration weak: rival popes from 1378, and the Patrimony\'s towns under signori and Neapolitan troops.',
  '秩序、更替与整合皆弱：1378年起对立教宗，教宗领地诸城落入领主与那不勒斯军之手。')
Q('P00409-13', '0 + 0 0 +', 'Administration: the pawned provinces redeemed and royal castles retaken by Valdemar IV; Integration: Scania and Gotland regained (1360-1361).',
  '行政：瓦尔德马四世赎回典押之省，收复王室城堡；整合：收复斯堪尼亚与哥得兰（1360—1361年）。')
Q('P00443-05', '0 0 0 0 0', "Tests ordinary: the Cocom and the lords of the northern lineages ruled jointly from walled Mayapan; the Xiu revolt came at the end (1441).",
  '五项皆属一般：科科姆与北方诸族之主于有城墙之玛雅潘共治；修族之叛在阶段末（1441年）。')
Q('P00445-12', '+ 0 + 0 0', "Order: George V expelled the Mongol garrisons and kept the peace to 1346; Law: his codes for the crown and for the mountain peoples.",
  '秩序：乔治五世逐蒙古驻军，至1346年境内太平；法令：其王室法典与山民法典。')
Q('P00484-10', '0 0 + 0 0', 'Law: the Carta de Logu (1392), in force until 1827; the war with Aragon is external: one strong test.',
  '法令：《土地宪章》（1392年），施行至1827年；与阿拉贡之战属外患：仅一项为强。')
Q('P00520-10', '0 0 0 0 0', "Tests ordinary: Oleg held Ryazan for fifty years between Mamai, Lithuania and Moscow; balancing powers is diplomacy, not a test.",
  '五项皆属一般：奥列格据梁赞五十年，周旋于马麦、立陶宛与莫斯科之间；外交周旋不属检验。')
Q('P00550-08', '- 0 0 - -', 'Order, Succession and Integration weak: Constantine III and IV killed by the barons, and the plain and Sis lost to the Mamluks (1375).',
  '秩序、更替与整合皆弱：君士坦丁三世与四世为男爵所杀，平原与西斯失于马穆鲁克（1375年）。')
Q('P00562-08', '+ + + 0 -', "Order: no rising in the core for 37 years; Administration and Law: revenue reform and a code against torture; Integration weak: Bengal lost, iqtas hereditary.",
  '秩序：核心区三十七年无起事；行政与法令：税制改革与禁酷刑之令；整合为弱：失孟加拉，伊克塔世袭。')
Q('P00562-18', '- 0 0 - -', 'Order, Succession and Integration weak: two rival sultans at Delhi and Firuzabad (1394-1398), the provinces gone to Jaunpur, Malwa and Gujarat.',
  '秩序、更替与整合皆弱：德里与菲鲁扎巴德两苏丹并立（1394—1398年），诸省归江普尔、马尔瓦等。')
Q('P00572-07', '0 0 0 - 0', 'Succession weak: Dương Nhật Lễ, raised from outside the Trần line, was deposed and killed by the Trần princes within a year.',
  '更替为弱：杨日礼出自陈氏之外，不及一年即为陈氏诸王所废杀。')
Q('P00573-07', '+ 0 0 - +', "Order: no civil war until 1357; Integration: Khwarazm and the Volga towns held; Succession weak: Jani Beg killed his brothers; his son killed him.",
  '秩序：至1357年无内战；整合：保有花剌子模与伏尔加诸城；更替为弱：札尼别杀兄弟，后为其子所杀。')
Q('P00573-08', '- 0 0 - -', "Order, Succession and Integration weak: over twenty khans in twenty years, Mamai's puppets in the west and rival khans at Sarai.",
  '秩序、更替与整合皆弱：二十年间二十余汗，西部为马麦之傀儡，萨莱另有对立之汗。')
Q('P00573-09', '0 0 0 0 +', 'Integration: the White and Blue Hordes reunited under one khan (1378-1380); the other tests ordinary: one strong test.',
  '整合：白帐与蓝帐重归一汗（1378—1380年）；余项一般：仅一项为强。')
Q('P00574-05', '- 0 0 - 0', 'Order and Succession weak: Husayn and Timur fought each other and the Moghuls for Transoxiana, each setting up khans.',
  '秩序与更替为弱：忽辛与帖木儿彼此并与蒙兀儿人争夺河中，各立可汗。')
Q('P00599-05', '0 0 0 - -', 'Succession and Integration weak: a divided house and short reigns; Order not weak.',
  '更替与整合为弱：家族分裂，统治短暂；秩序未失。')
Q('P00603-03', '- 0 0 - -', "Order, Succession and Integration weak: the Red Turban risings from 1351, Bolad Temür's war with Köke Temür, and the south lost to rebels.",
  '秩序、更替与整合皆弱：1351年起红巾之乱，孛罗帖木儿与扩廓帖木儿相争于朝，南方失于诸起事政权。')
Q('P00640-04', '0 0 0 0 +', 'Integration: the Hoysala lands and Madurai (1371) held by the royal brothers and their nayakas; the other tests ordinary: one strong test.',
  '整合：曷萨拉故地与马杜赖（1371年）由王室兄弟与纳亚卡统辖；余项一般：仅一项为强。')
Q('P00648-01', '0 + 0 - +', "Administration: four tarafs under governors and Muhammad I's offices; Integration: Gulbarga to Telangana held; Succession weak: Mujahid and Daud murdered (1378).",
  '行政：四省总督与穆罕默德一世之官制；整合：自古尔伯加至泰伦加纳；更替为弱：1378年两王遇弑。', {
  'econ': ('B', "Gulbarga's mint and the revenue of the Raichur doab and Telangana's tribute towns: above the ordinary.", '古尔伯加之铸币与赖久尔河间地及泰伦加纳纳贡诸城之岁入：高于一般。', 'D9', 'reg')})
Q('P00651-01', '0 0 + 0 0', 'Law: the Pskov Judicial Charter (1397); veche and posadniks with Lithuanian princes hired as commanders: one strong test.',
  '法令：《普斯科夫审判法》（1397年）；市民大会与市长，雇立陶宛王公为统帅：仅一项为强。')
Q('P00652-01', '0 0 0 - 0', "Succession weak: Afrasiyab seized Amol from the Bavandids (1349) and was killed by Mir-i Buzurg's sayyids (1359).",
  '更替为弱：阿夫拉西亚卜夺阿莫勒于巴万德家族（1349年），后为马尔阿什赛义德所杀（1359年）。')
Q('P00657-05', '0 0 0 0 +', "Integration: Fa Ngum's müang from Sipsong Panna to the Khorat plateau held under one king until his deposition (1372).",
  '整合：法昂之诸勐自西双版纳至呵叻高原归于一王，至其被废（1372年）。')
Q('P00658-01', '+ + + 0 0', "Order: Central Tibet held after the Sakya's fall (1354); Administration: dzong forts under appointed governors; Law: Changchub Gyaltsen's code.",
  '秩序：萨迦倒台（1354年）后据有卫藏；行政：宗堡由委任宗本统辖；法令：绛曲坚赞之法典。')
Q('P00664-04', '0 + 0 0 +', 'Administration: Confucian advisers, granaries and military farms at Nanjing; Integration: Jiangnan and the Yangtze held through the wars.',
  '行政：儒臣、仓廪与屯田于南京；整合：战乱中保有江南与长江一线。')
Q('P01380-03', '- 0 0 - 0', 'Order and Succession weak: two regicides and three interregna without a king (1364-1369, 1376-1380, 1389-1397).',
  '秩序与更替为弱：两度弑君，三度无君（1364—1369、1376—1380、1389—1397年）。')
Q('P01436-06', '- - 0 0 0', 'Order and Administration weak: absent Wittelsbach margraves, noble feuds and the castles pawned.',
  '秩序与行政为弱：维特尔斯巴赫边疆伯不在，贵族私斗，城堡典押。')
Q('P01960-02', '- 0 0 - 0', 'Order and Succession weak: eight leaders in eighteen years, most of them murdered.',
  '秩序与更替为弱：十八年八位首领，多数遇害。')
Q('P02055-01', '0 + 0 0 0', 'Administration: the Rupertine Constitution (1395) made the electoral lands indivisible; the other tests ordinary: one strong test.',
  '行政：《鲁佩特宪章》（1395年）定选侯领地不可分割；余项一般：仅一项为强。')
Q('P02082-10', '- 0 0 - -', 'Order, Succession and Integration weak: rival kings set up by the Burkes and the septs after Athenry (1316).',
  '秩序、更替与整合皆弱：阿森赖之战（1316年）后伯克家族与诸氏族另立对立之王。')
Q('P02092-01', '+ + 0 0 0', 'Order: Fébus kept Béarn at peace and out of the war; Administration: the census of hearths (1385), his own courts and coinage.',
  '秩序：费布斯使贝阿恩太平并置身战外；行政：户口普查（1385年）及自设法庭与铸币。')
Q('P02207-01', '- 0 0 0 -', 'Order and Integration weak: Albanian clan war with Epirus and the Serbs; the clans held the land, not a court.',
  '秩序与整合为弱：阿尔巴尼亚氏族与伊庇鲁斯及塞尔维亚人交战；地归诸氏族，不归朝廷。')
Q('P02208-01', '- 0 0 0 -', 'Order and Integration weak: Albanian clan war with Epirus and the Serbs; the clans held the land, not a court.',
  '秩序与整合为弱：阿尔巴尼亚氏族与伊庇鲁斯及塞尔维亚人交战；地归诸氏族，不归朝廷。')
# C lines that name a weakness, read on the tests
Q('P00574-10', '0 0 0 - 0', 'Succession weak: Qazaghan made and unmade figurehead khans and was murdered (1358).',
  '更替为弱：合赞立废傀儡可汗，终遇害（1358年）。')
Q('P00586-03', '0 0 0 0 -', 'Integration weak: the lands split with his stepbrother at Sarakhs; nobles courted Timur.',
  '整合为弱：与其异母弟分据萨拉赫斯；诸贵族投靠帖木儿。')
Q('P01789-01', '0 0 0 - 0', 'Succession weak: short reigns and murders among the khans at Sighnaq.',
  '更替为弱：昔格纳黑诸汗统治短暂，屡有谋杀。')
Q('P02040-03', '0 0 0 - 0', 'Succession weak: an absent king and the interregnum war in Greater Poland (1382-1384).',
  '更替为弱：国王常年不在，大波兰空位期之战（1382—1384年）。')
Q('P00392-04', '0 0 0 - 0', "Succession weak: Gongmin murdered (1374) and U raised by Yi In-im; Sin Don's land reform undone.",
  '更替为弱：恭愍王遇弑（1374年），李仁任立禑王；辛旽之田制改革废止。')
Q('P00392-11', '0 0 0 - 0', 'Succession weak: Yi Seong-gye deposed U (1388) and Chang (1389) and raised Gongyang.',
  '更替为弱：李成桂废禑王（1388年）与昌王（1389年），立恭让王。')
Q('P00634-01', '0 0 0 0 -', 'Integration weak: a court at Yoshino whose generals held only a few provinces; the war was with its Muromachi rival.',
  '整合为弱：吉野朝廷之将仅据数国；战事在与室町之对立。')
Q('P00639-01', '- 0 0 0 -', 'Order and Integration weak: the Kannō disturbance (1350-1352) split the shogunate, and provincial governors held their provinces as their own.',
  '秩序与整合为弱：观应扰乱（1350—1352年）分裂幕府，守护据其国如私有。')
Q('P00647-01', '0 0 0 - 0', 'Succession weak: khans raised and unmade by the Dughlat amirs.',
  '更替为弱：可汗由朵豁剌惕埃米尔立废。')
Q('P01525-01', '0 0 0 0 -', 'Integration weak: a working central government, but regional commanders often defected to Zhu.',
  '整合为弱：中枢运转，然地方将领屡降朱元璋。')
Q('P01528-01', '0 0 0 - 0', 'Succession weak: factional killings under the boy emperor Ming Sheng.',
  '更替为弱：幼主明升在位时派系相杀。')
Q('P00584-08', '- 0 0 - 0', 'Order and Succession weak: Jogaila against Kęstutis (1381-1382), Kęstutis killed, then the war with Vytautas (1389-1392).',
  '秩序与更替为弱：约盖拉与凯斯图提斯相争，后者被杀（1382年），继以维陶塔斯之战。')
Q('P00643-02', '0 0 0 - 0', 'Succession weak: Dmitry and Boris disputed the throne; Moscow and the Horde decided it.',
  '更替为弱：德米特里与鲍里斯争位；由莫斯科与金帐裁定。')
Q('P00432-12', '0 0 + - 0', "Law: Magnus Eriksson's national law (c. 1350); Succession weak: Magnus deposed (1364) for Albert of Mecklenburg.",
  '法令：马格努斯之全国法典（约1350年）；更替为弱：马格努斯被废（1364年），改立梅克伦堡家。', {
  'cult': ('B', "Saint Birgitta's Revelations and her order, confirmed in 1370 and spread across Europe: one saint's work, above the ordinary.", '圣比尔吉塔之《启示录》及其修会，1370年获准，流布欧洲：一位圣徒之作，高于一般。', 'D9', 'fact')})
Q('P00597-01', '0 0 0 - 0', 'Succession weak: rule through nobles and factions, the succession often fought over.',
  '更替为弱：经贵族与派系统治，继承屡生争夺。')
Q('P00327-04', '0 0 0 - 0', 'Succession weak: chronicle successions disputed and broken by the Siamese occupations of Angkor (1352-1357, 1393-1394).',
  '更替为弱：编年史所载继承有争，并为暹罗占领吴哥所断（1352—1357、1393—1394年）。')
Q('P00611-06', '0 0 0 0 -', 'Integration weak: weak control of the delta regions; the capital moved to Pegu.',
  '整合为弱：对三角洲诸地控制薄弱；迁都勃固。')
Q('P00628-02', '0 0 0 0 -', 'Integration weak: brief central authority under Kyawswa I, then the vassals went their own way.',
  '整合为弱：觉苏瓦一世时短暂集权，其后附庸各行其是。')
Q('P01604-02', '0 0 0 - 0', 'Succession weak: ranked officials under the saopha, and a coup in 1397.',
  '更替为弱：召法之下设品级官员，1397年政变。')
Q('P01610-02', '0 0 0 - 0', "Succession weak: kings of Nan poisoned on Ayutthaya's order.",
  '更替为弱：难国诸王奉阿瑜陀耶之命遭毒杀。')
Q('P00510-02', '0 0 0 - 0', 'Succession weak: kingship contested within the royal kin and kings often killed.',
  '更替为弱：王族内争夺王位，国王屡遭杀害。')
Q('P02088-08', '- 0 0 0 0', 'Order weak: the town risings of 1348-1349 and the Ghent war (1379-1385), with Louis of Male driven from Bruges.',
  '秩序为弱：1348—1349年城镇起事与根特之战（1379—1385年），路易被逐出布鲁日。')
Q('P00685-11', '0 0 0 0 0', 'Tests ordinary: Bernabò at Milan and Galeazzo II at Pavia divided the cities but kept the state whole until the coup of 1385.',
  '五项皆属一般：贝尔纳博据米兰、加莱亚佐二世据帕维亚，分治诸城而国未裂，至1385年政变。')
Q('P00633-01', '0 0 0 - 0', 'Succession weak: the throne contested among the houses with the boyar council.',
  '更替为弱：诸家族与贵族议会争夺王位。')
Q('P02195-01', '- 0 0 0 0', 'Order weak: Thomas Preljubović at war with the Albanian clans around Ioannina until his murder (1384).',
  '秩序为弱：托马斯·普雷柳博维奇与约阿尼纳周边阿尔巴尼亚氏族交战，至其遇刺（1384年）。')

SOCC = lambda e, z, k='livd': ('C', e, z, 'D10', k)
ECC = lambda e, z, k='size': ('C', e, z, 'D10', k)
T31 = lambda e, z, k='g31': ('C', e, z, 'D10', k)
MILC = lambda e, z, k='most': ('C', e, z, 'D10', k)
REST_CELLS = {
 'P00562-08': {'econ': ('B', "Firuz's new towns (Hisar, Jaunpur, Firuzabad), gardens about Delhi and the revenue of the Doab: above the ordinary.", '菲鲁兹所建新城（希萨尔、江普尔、菲鲁扎巴德）、德里周边园林与河间地之岁入：高于一般。', 'D10', 'fact'),
               'tech': ('B', 'Canals from the Yamuna and Sutlej (1355) watered the Hisar country: engineering above the ordinary.', '引朱木拿河与萨特莱杰河之渠（1355年）灌溉希萨尔：工程高于一般。', 'D10', 'fact')},
 'P00392-04': {'cult': ('B', 'Neo-Confucian scholars Yi Saek and Jeong Mong-ju at the Seonggyungwan: above the ordinary; the metal type is Technology (G3.1).', '李穑、郑梦周等性理学者于成均馆：高于一般；金属活字属科技（G3.1）。', 'D10', 'g31')},
 'P02092-01': {'tech': T31('The castles of Montaner, Pau and Orthez are fortresses, counted under Military: the ordinary toolkit of its age.', '蒙塔内、波城与奥尔泰兹之城堡属要塞，计入军事：当世通行技术。')},
 'P00586-03': {'mil': MILC('Herat fell to Timur without a battle (1381) at the phase\'s end (G4.1); no overrunning before it.', '赫拉特于阶段末不战而降帖木儿（1381年）（G4.1）；此前未遭侵夺。')},
 'P00620-02': {'mil': MILC("The sack of 1398 came at the phase's end (G4.1); no overrunning before it recorded.", '1398年之劫在阶段末（G4.1）；此前未见侵夺。')},
 'P00581-04': {'mil': MILC("Abu Inan's conquest (1352) ended the phase (G4.1); no overrunning before it.", '阿布·伊南之征服（1352年）终结本阶段（G4.1）；此前未遭侵夺。')},
 'P00574-05': {'mil': MILC('One defeat by the Moghuls at the Mire (1365), with Samarkand held: not repeated overrunning (§4.2 D).', '于泥泞之战一败于蒙兀儿人（1365年），然守住撒马尔罕：非屡遭侵夺（§4.2 D）。', 'noD')},
 'P00497-06': {'mil': MILC("The Maritsa (1371) came at the phase's end and was fought by Mrnjavčević's army (G4.1).", '马里查河之战（1371年）在阶段末，由姆尔尼亚夫切维奇之军所战（G4.1）。')},
 'P00441-12': {'mil': MILC("The sale to Milan (1399) came at the phase's end (G4.1); before it Pisa held its own.", '售予米兰（1399年）在阶段末（G4.1）；此前比萨守土自保。')},
 'P01436-06': {'econ': ECC('A sandy march with the Black Death\'s losses; no breakdown beyond the ordinary recorded (G2).', '沙地边区，有黑死病之损；未见超乎一般之崩坏（G2）。')},
 'P02082-10': {'econ': ECC('A small lordship after the losses at Athenry; a small territory is not a breakdown (G2).', '阿森赖之败后为一小领地；疆域狭小不等于崩坏（G2）。')},
 'P01734-02': {'econ': ECC("The fort lay deserted for some years after Alauddin's sack (1299), which opened the phase; it was resettled (G4.1).", '阿拉丁之劫（1299年）开启本阶段后城堡荒废数年，后复居（G4.1）。', 'most'),
               'soc': SOCC("The jauhar and depopulation followed the sack that opened the phase; graded on most of its years (G4.1).", '殉节与人口流散在开启本阶段之劫后；按多数年份评定（G4.1）。', 'most')},
 'P01436-01': {'soc': SOCC('Robber barons and noble feuds are Order; no famine or toll of about a tenth recorded.', '强盗贵族与私斗属秩序；未见饥荒或约十分之一之死亡。', 'rep')},
 'P01525-01': {'soc': SOCC("Founded by murder, its generals went over to Zhu: politics, not a livelihood fact (G9).", '以弑立国，诸将降朱：属政治，非生计事实（G9）。', 'rep')},
 'P01524-01': {'soc': SOCC('Killings of officials and the murder of the emperor are politics, not a livelihood fact; no toll of a tenth recorded.', '杀官吏、弑皇帝属政治，非生计事实；未见十分之一之死亡。', 'rep')},
 'P00317-15': {'soc': SOCC('Schism and war are Governance; poverty in Rome without a toll or famine is not D (G9).', '分裂与战事属治理；罗马贫困而无死亡或饥荒统计者不评D（G9）。', 'rep')},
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

# The second session of E06 = phases with their mid-year from 1350 up to, not including, 1400
RV = {r['scope_id']: r['rubric_version'] for r in d.t['ratings']}
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 1350 <= (int(p["start"]) + int(p["end"])) / 2 < 1400
               and p['phase_id'] not in ANCHORS and RV[p['phase_id']] not in ('4.0', '4.1'))
assert len(SCOPE) == 238, len(SCOPE)
assert len(FIRST) == 83 or PROBE, len(FIRST)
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

