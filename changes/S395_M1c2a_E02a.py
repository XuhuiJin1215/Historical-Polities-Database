"""S395 — Stage M1c-2a: re-grade of the first half of ladder era E02 (phases with their mid-year from 1000 to 500 BCE)
under rubric v4.0.

Scope (roadmap Stage M1, M1c; S393 D1-D12; S394; Xuhui, S395 D0 a: E02 in two sessions, 1000-500 BCE and 500-200 BCE).
233 phases of E02 have their mid-year before 500 BCE; with them P00043-04 (Early Western Zhou, an E02 rung whose
mid-year falls in E01, left by S394): 234 rows. First set, all six dimensions read against the E02 rungs: 89 phases
(the five rungs of this half, every phase in a top 30 at a snapshot year, every A or S cell, the label-screen cells).
The other 145 phases follow by rule. No anchor falls in this half (anchors 7, 9 and 19 are in M1c-2b).
Every touched row records rubric 4.0 and a note naming the session, the Governance tests and G8.3 result, each changed
or re-worded cell with its decision (D-number) and reason, and the source keys (Xuhui's standing instruction, S379).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S395-M1c2a-E02a.md):
  D1  The five rungs of this half, against sources. Ladder confirmed for Tyre 878-750 (Mil B->C), Sheba 685-450 (Econ and
      Mil A->B), Kuru (kept), Assyria 705-669 Culture A->B and Early Western Zhou Econ and Tech C->B. Off the ladder,
      each by one grade on an open rung: Assyria 705-669 Economy stays A (ladder B) and Early Western Zhou Military
      stays A (ladder B). Read on the five tests, the ladder's stored Governance B becomes C for Sheba 685-450 and
      Kuru (+1 each: one test read, as Mycenae in S394) | b: the ladder's grades for all four.
  D2  Economy, the A test: A kept for Tyre 878-701, Assyria 745-631, Saite Egypt 664-525 and Nebuchadnezzar's Babylon;
      A->B for Lydia (2), Corinth, Sybaris, Carthage 550-480, Kush 712-671, Qi under Duke Huan and Cyrus' Persia;
      B->C where the line was size or a stock line (Hamath 800-738, Arwad (2), Wu); Middle Western Zhou
      C->B with the rung | b: Lydia under Croesus and Carthage kept at A.
  D3  Military, the A test: A kept for Assyria 859-824 and 745-631, Nebuchadnezzar II and Cyrus II; A->B for Assyria
      934-859 (G4.1), Hazael, Urartu 785-735, Alyattes, Cyaxares, Nabopolassar, Piye, Carthage 550-480, Jin 636-497 and
      Sparta 550-479; B->C where the line is a defence or a subject fleet (Tyre (2), Sidon, Arwad, Hamath, Bit Adini)
      | b: Jin and Cyaxares kept at A.
  D4  Culture, the A test: A kept for Middle Western Zhou, Ashurbanipal, Nebuchadnezzar's Babylon and Judah 697-609
      (origin credit, G4.2); A->B for Psamtik I and Corinth; B->C where the line is one inscription, the common Luwian
      form, a guest or an inherited rite (16 cells) | b: Judah 697-609 A->B (the reform came in the last third).
  D5  Technology: B->C where the line was a building, coinage, a stock line or a craft without an advance (Alyattes,
      Phrygia, Kush 712-671, Psamtik I, Amasis, Sidon 575-539, Arwad (2), Qataban (2), Hadramawt); the royal
      foundries of Middle Western Zhou C->B with the rung | b: the South Arabian and Phoenician stock lines kept.
  D6  Governance, first set: every line in the five-test form, grade by G8.3: A->B 4 (Assyria 745-705 and 669-631,
      Psamtik I, Qi under Duke Huan); B->C 15; Cai 543-531 D->C | b: grades kept, lines re-worded only.
  D7  Social welfare: B needs a livelihood fact (G9): B->C for Kush 712-671, Psamtik I, Necho II to Apries and Qi under
      Duke Huan; Amasis kept on Herodotus' harvests | b: kept.
  D8  Wording by rule, grade unchanged: regional yardsticks in stock lines re-worded to the world frame (the wider
      pattern, widened again for "Zhou fief", "Zhou states", "Greek cities", "Gangetic"); A lines name their comparison;
      label and stock lines replaced by the phase's own fact.
  D9  The rest by rule (145 phases): Governance read on the five tests where it was not C (24 cells: B->C 7, D->C 2,
      15 kept), C lines marked as such, D8 re-wordings; other cells kept; rows record rubric 4.0 | b: the rest keep
      grades and rubric version.
  D10 G4.6: no phase of this half is split (documents only) | D11 versioning and deferrals (documents only).
Run from the repo root:  python changes/S395_M1c2a_E02a.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S395'
PART = 'M1c-2a'
RUBRIC = '4.0'
TODAY = '2026-12-03'
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
DN = {'econ': ('Econ', '经济'), 'mil': ('Mil', '军事'), 'cult': ('Cult', '文化'), 'tech': ('Tech', '科技'),
      'gov': ('Gov', '治理'), 'soc': ('Soc', '民生')}
ZT = {'O': '秩', 'A': '行', 'L': '法', 'S': '更', 'I': '整'}
TESTS = re.compile(r'Order|Administration|Succession|Integration|Law:|[Tt]ests|no test')

# ---------------------------------------------------------------- reasons
RS = {
 'cmp': ('A test met; the line names the comparison (G7).', 'A的检验通过；理由写明比较对象（G7）。'),
 'reg': ('regional yardstick re-worded to the world frame (G1).', '区域标尺改写为世界参照（G1）。'),
 'peer': ('first among its neighbours, not level with the leaders of its years (A test, 2).', '称雄邻近而未及当世领先者（A的检验第2项）。'),
 'one': ('rests on one trade, resource, craft or work: breadth not met (A test, 3).', '仅凭一项贸易、资源、工艺或作品：广度未达（A的检验第3项）。'),
 'most': ('graded as it stood for most of its years; the height or the fall came at the end (G4.1).', '按多数年份之状况评定；高峰或败亡在末期（G4.1）。'),
 'lab': ("label or stock line replaced by the phase's own fact (G10).", '以本阶段事实替换标签或套语（G10）。'),
 'g31': ('a building, tribute, coinage or an institution is credited in its own dimension (G3.1).', '建筑、贡赋、铸币或制度归入所属维度（G3.1）。'),
 'g3': ('a guest, an attribution or an inherited rite is not its own creation (G3).', '客居者、托名之作或承袭之礼非其自创（G3）。'),
 'row': ('read against the row as written; no fact carries the higher grade.', '依该档原文判读；无事实支持较高等级。'),
 'liv': ('B needs a livelihood fact (G9); none above the ordinary.', '评B须有生计事实（G9）；未见高于一般者。'),
 'rung': ('ladder rung of E02, confirmed against sources.', 'E02阶梯基准，经来源核对。'),
 'off': ('ladder rung of E02; read against sources, one grade off the ladder on an open rung (S393 D8): for the v4.1 amendment.',
         'E02阶梯基准；经来源核对，于未定基准上偏离阶梯一级（S393 D8）：留待v4.1修订。'),
 'orig': ('origin credit: the later influence counts for the phase in which the work was made (G3, G4.2).', '原创之功：后世影响计入作品成书之阶段（G3、G4.2）。'),
 'tests': ('read on the five tests (G8.3).', '依五项检验判读（G8.3）。'),
}
SOURCES = [
 ('britannica_nineveh', 'Encyclopaedia Britannica, "Nineveh" (read through search extracts, S395)',
  'https://www.britannica.com/place/Nineveh-ancient-city-Iraq',
  "Sennacherib made Nineveh a magnificent city (c. 700 BCE): about 700 hectares within a wall of about 12 km, eighteen canals from the hills and the aqueduct at Jerwan. Independent source for S395 D1 (Assyria 705-669 Economy and Technology A)."),
 ('britannica_sabaeans', 'Encyclopaedia Britannica, "Sabaean" and "Sabaʾ" (read through search extracts, S395)',
  'https://www.britannica.com/topic/Sabaean-people',
  "Karibʾil Watar left a long record of victories over most of Yemen, above all Awsan; the great Maʾrib dam, on which Sabaean farming depended, and the main temples date from this period; a rich trade in spices. Independent source for S395 D1 (Sheba 685-450 Economy and Military B)."),
 ('britannica_tyre', 'Encyclopaedia Britannica, "Tyre" (read through a search extract, S395)',
  'https://www.britannica.com/place/Tyre',
  'Tyre surpassed Sidon as a trade centre, with commercial relations in all parts of the Mediterranean; colonists from Tyre founded Carthage in the 9th century BCE. Independent source for S395 D1 (Tyre 878-750 Economy A).'),
 ('britannica_zhou', 'Encyclopaedia Britannica, "Zhou dynasty" (read through a search extract, S395)',
  'https://www.britannica.com/topic/Zhou-dynasty',
  'The rebellion after the conquest was put down in three years of fighting; feudal states were then created to keep order and the hold of the king. Independent source for S395 D1 (Early Western Zhou Military and Governance).'),
]
RUNGS = {'P00026-20', 'P01845-02', 'P00083-05', 'P00043-04', 'P00032-04'}
EXTRA = {'P00043-04'}          # the E02 rung whose mid-year falls in E01 (left by S394)
TK = ': the ordinary toolkit of its age.'
TKZ = '，为当世通行技术。'
NOEV = ('Limited evidence; nothing places it above or below the ordinary.', '证据有限；无从判其高于或低于一般。')
ZHOU = ('Bronze casting, chariots and rammed-earth walls' + TK, '青铜铸造、战车与夯土城垣' + TKZ)
ZHOUL = ('Limited evidence; bronze casting and chariots, the ordinary toolkit of its age.', '证据有限；青铜铸造与战车，为当世通行技术。')
RULES = {
 ('tech', 'Iron working, chariots and walled towns standard for the region.'): ('Iron working, chariots and walled towns' + TK, '铁器、战车与城墙' + TKZ),
 ('tech', 'Iron and bronze working, chariots and fortification standard for the region.'): ('Iron and bronze working, chariots and fortification' + TK, '铁器与青铜冶炼、战车与筑城' + TKZ),
 ('tech', 'The standard technology of the Zhou states.'): ZHOU,
 ('tech', 'The standard bronze technology of the Zhou states.'): ZHOU,
 ('tech', 'Limited evidence; the standard bronze technology of the Zhou states.'): ZHOUL,
 ('tech', 'Limited evidence; the standard technology of the Zhou states.'): ZHOUL,
 ('tech', 'The standard bronze technology of its time and region.'): ('Bronze casting and chariots' + TK, '青铜铸造与战车' + TKZ),
 ('tech', 'The ordinary bronze and iron technology of the Greek cities.'): ('Bronze and iron working, shipbuilding and stone building' + TK, '青铜与铁器、造船与石构' + TKZ),
 ('tech', 'The ordinary bronze and iron technology of the region.'): ('Bronze and iron working' + TK, '青铜与铁器工艺' + TKZ),
 ('tech', 'Standard Egyptian techniques of the period.'): ('Bronze and some iron tools, stone building and basin irrigation' + TK, '青铜与少量铁制工具、石构与漫灌' + TKZ),
 ('tech', 'Nile valley farming, iron and copper working of the period.'): ('Nile valley farming with iron and copper working' + TK, '尼罗河谷农耕与铁、铜工艺' + TKZ),
 ('tech', 'Iron Age Gangetic technology: iron tools, wet rice and the Northern Black Polished Ware.'): ('Iron tools, wet rice and the Northern Black Polished Ware' + TK, '铁器、水稻与北方黑色磨光陶' + TKZ),
 ('tech', 'Limited evidence; standard Gangetic technology.'): ('Limited evidence; iron tools and rice farming, the ordinary toolkit of its age.', '证据有限；铁器与稻作，为当世通行技术。'),
 ('tech', 'The usual technology of its region.'): ('The ordinary toolkit of its age; no advance recorded.', '当世通行技术；未见创新记录。'),
 ('tech', 'Limited evidence; the standard technology of the region.'): ('Limited evidence; the ordinary toolkit of its age.', '证据有限；当世通行技术。'),
 ('soc', 'Ordinary for the Zhou states; no recorded relief or unusual burdens.'): ('Ordinary for the period; no recorded relief or unusual burdens.', '同期一般水平；无特别之赈济或苛役记载。'),
 ('soc', 'Ordinary for the region and period.'): ('Ordinary for the period.', '同期一般水平。'),
 ('econ', 'An ordinary agrarian economy of its region.'): ('An ordinary agrarian economy with local exchange.', '一般农业经济，有地方交换。'),
}
for _dim in ('econ', 'mil', 'cult', 'soc'):
    for _line in ('Limited evidence; ordinary for a Zhou fief.', 'Limited evidence; ordinary for a Zhou state.',
                  'Limited evidence; ordinary for its region.', 'Limited evidence; ordinary for the region.'):
        RULES[(_dim, _line)] = NOEV
# Governance C lines that carried a regional yardstick or a bare label: the marked form by rule (D8, D9)
GOVC = {
 'Limited evidence; ordinary for a Zhou state.': ('Limited evidence; no test can be read (G5): known mainly from its ruler list.', '证据有限；五项无从判读（G5）：所知多限于世系。'),
}

FIRST = {}
def P(sid, tests, gov_en, gov_zh, cells=None, srcs=()):
    assert sid not in FIRST, sid
    FIRST[sid] = (tests, gov_en, gov_zh, cells or {}, srcs)
REST = {}
def Q(sid, tests, gov_en, gov_zh, cells=None):
    assert sid not in REST, sid
    REST[sid] = (tests, gov_en, gov_zh, cells or {}, ())
AUTO = ('', '', '')   # Governance C line marked by rule ("Tests ordinary on balance" / "no test can be read")
# ================================================================ FIRST SET
# ---- Assyria
P('P00026-16', '+ + 0 + 0',
  'Order: the heartland at peace; Administration: provinces restored under governors, Kalhu built as capital; Succession: three transfers from father to son.',
  '秩序：腹地安定；行政：复设诸省置总督，营建卡尔胡为都；更替：三度父子相承。', {
  'econ': ('B', "Kalhu rebuilt with a canal from the Zab and settlers from the west; the Khabur and Euphrates farmlands recovered.",
           '重建卡尔胡，引扎卜河水开渠，徙西方之民实之；哈布尔河与幼发拉底河农地复垦。', 'D8', 'g31'),
  'mil': ('B', "Fifty years of reconquest near home; Ashurnasirpal II reached the Mediterranean only in the last third of the phase.",
          '五十年收复近畿失地；阿舒尔纳西尔帕二世抵地中海已在本阶段后三分之一。', 'D3', 'most'),
  'tech': ('B', "Wheeled battering rams and siege towers on Ashurnasirpal II's reliefs; riders beside the chariots.",
           '阿舒尔纳西尔帕二世浮雕所见之轮式攻城槌与攻城塔；骑兵与战车并用。', 'D8', 'lab')})
P('P00026-17', '+ + 0 - 0',
  "Order and Administration strong for thirty years: annual musters, provinces to the Euphrates; Succession weak: Ashur-danin-pal's revolt of 27 cities (826-820).",
  '秩序与行政三十年为强：岁岁征发，设省至幼发拉底河；更替为弱：前826年王子叛，二十七城应之。', {
  'econ': ('B', 'The Euphrates crossing held at Til Barsip opened the metals and timber of Syria; the arsenal and stores of Kalhu.',
           '据提尔巴尔西普控幼发拉底河渡口，通叙利亚金属与木材；卡尔胡设武库与仓储。', 'D8', 'g31'),
  'mil': ('A', 'Campaigned almost every year from Cilicia to the Zagros and met twelve kings at Qarqar (853): the strongest army of its age.',
          '几乎岁岁出征，自奇里乞亚至扎格罗斯，卡尔卡尔之役（前853年）敌十二王：当世最强之军。', 'D3', 'cmp'),
  'tech': ('B', 'Mounted archers, battering rams and pontoon crossings of the Euphrates shown on the Balawat gates.',
           '巴拉瓦特门饰所见之骑射、攻城槌与幼发拉底河浮桥。', 'D8', 'lab')})
P('P00026-18', '0 0 0 0 -',
  'Integration weak: magnates such as Shamshi-ilu ruled the border provinces almost as kings; the other tests ordinary.',
  '整合为弱：沙姆希伊鲁等权臣治边省几如国王；余项一般。')
P('P00026-19', '0 + + 0 +',
  "Administration: small provinces under appointed governors and the royal post; Law: contracts and courts at Kalhu; Integration: Syria and Babylonia made provinces.",
  '行政：析置小省、任命总督并设驿传；法令：卡尔胡契约与庭审；整合：叙利亚、巴比伦尼亚设省。', {
  'econ': ('A', 'From the 730s the taxes of Syria, the Phoenician ports and Babylonia fed one treasury: the richest state of its age.',
           '前730年代起，叙利亚、腓尼基诸港与巴比伦尼亚之赋税归于一库：当世最富之国。', 'D2', 'cmp'),
  'mil': ('A', 'A standing army took Damascus, Babylon and Samaria and beat Urartu at home: no force of its age matched it.',
          '常备军取大马士革、巴比伦与撒马利亚，并败乌拉尔图于其本土：当世无可匹敌。', 'D3', 'cmp'),
  'tech': ('B', 'Siege ramps, sapping and battering rams; iron tools and weapons issued on a mass scale (the Dur-Sharrukin iron store).',
           '攻城坡道、坑道作业与攻城槌；铁制工具与兵器大量配发（杜尔沙鲁金铁库）。', 'D8', 'lab')})
P('P00026-20', '+ + + 0 +',
  "Order: provinces quiet after 701; Administration: governors' letters, the royal post; Law: Nineveh's contracts and courts; Integration: Levant and Egypt held; the 681 murder settled.",
  '秩序：前701年后诸省安定；行政：总督奏报与驿传；法令：尼尼微契约庭审；整合：据黎凡特、埃及。', {
  'econ': ('A', 'Nineveh, some 700 hectares fed by eighteen canals, was the largest city of its age; provincial taxes from the Levant to the Zagros.',
           '尼尼微城约七百公顷，十八渠供水，为当世最大之城；诸省赋税自黎凡特至扎格罗斯。', 'D1', 'off'),
  'mil': ('A', "Took Judah's towns, destroyed Babylon (689) and conquered Egypt (671): the largest empire yet seen and the first army of its age.",
          '取犹大诸城，毁巴比伦（前689年），征服埃及（前671年）：前所未有之大帝国，当世第一之军。', 'D1', 'rung'),
  'cult': ('B', "The Southwest Palace and the Lachish reliefs; Assyrian court art copied in Urartu and later Persia, its letters still Babylon's.",
           '西南宫与拉吉浮雕；亚述宫廷艺术为乌拉尔图及后之波斯所仿，其文学仍宗巴比伦。', 'D1', 'rung'),
  'tech': ('A', 'The Jerwan aqueduct of two million dressed stones on a 50-km canal, the oldest known; siege engineering unmatched anywhere.',
           '杰尔万渡槽用凿石二百万块，接五十公里长渠，为已知最古者；攻城工程举世无匹。', 'D1', 'rung')},
  srcs=('britannica_nineveh',))
P('P00026-21', '0 + + 0 0',
  "Administration and Law: governors' letters and Nineveh's legal archive; Order and Integration ordinary: Egypt lost (c. 655), four years of civil war with Babylon (652-648).",
  '行政与法令：总督奏报与尼尼微法律档案；秩序与整合一般：约前655年失埃及，与巴比伦内战四年。', {
  'econ': ('A', "Nineveh still the largest city and the Fertile Crescent's taxes in one treasury: the richest state of its age, beside Saite Egypt.",
           '尼尼微仍为最大之城，肥沃新月之赋税归于一库：当世最富之国，可与赛斯埃及并列。', 'D2', 'cmp'),
  'mil': ('A', 'Sacked Thebes (663) and Susa (646) and won the war with Babylon: still the first army of its age.',
          '洗劫底比斯（前663年）与苏萨（前646年），并胜巴比伦之战：仍为当世第一之军。', 'D3', 'cmp'),
  'cult': ('A', "The Nineveh library gathered the cuneiform canon and the lion-hunt reliefs crowned Assyrian art: a leading centre beside Egypt.",
           '尼尼微图书馆汇集楔形文字经典，猎狮浮雕为亚述艺术之巅：与埃及并为领先中心。', 'D4', 'cmp')})
# ---- the Levant, Anatolia, Iran, Babylonia, Arabia
P('P00027-04', '0 0 0 0 0',
  'Tests ordinary on balance: tributary kings with a palace at Busayra; no revolt recorded after 711.',
  '五项大体一般：纳贡之王居布赛拉宫；前711年后未见叛乱。', {
  'econ': ('B', 'The Arabian caravan road to Gaza and copper working enriched Busayra under the Assyrian peace.',
           '通往加沙之阿拉伯商道与铜业，于亚述治下使布赛拉富庶。', 'D8', 'lab')})
P('P00028-05', *AUTO, cells={
  'cult': ('C', 'The Mesha stele, one royal inscription in the common Canaanite tradition.',
           '米沙石碑，为迦南共同传统中之一篇王室铭文。', 'D4', 'one')})
P('P00030-02', '0 0 0 0 +',
  'Integration: Phrygians and Mushki under one king as far as the Halys; the other tests unread: no archive survives.',
  '整合：弗里吉亚人与穆什基人同属一王，境至哈里斯河；余项无从判读：档案无存。', {
  'econ': ('B', "Gordion's textile and bronze workshops and the rich burial of Tumulus MM; its wealth was proverbial among the Greeks.",
           '戈尔迪翁之纺织与青铜作坊，MM大墓随葬丰厚；其富为希腊人所艳称。', 'D8', 'lab'),
  'tech': ('C', 'Fine bronze and inlaid woodwork and a timber tomb chamber: skilled crafts within the ordinary toolkit of its age.',
           '精美青铜器、镶嵌木器与木构墓室：工艺精巧，仍属当世通行技术。', 'D5', 'g31')})
P('P00031-05', '+ 0 0 0 +',
  'Order: internal peace after the Cimmerians were expelled; Integration: Phrygia and the Greek coast held as tributaries; the other tests ordinary.',
  '秩序：驱逐辛梅里安人后境内安定；整合：弗里吉亚与希腊沿海诸城臣服纳贡；余项一般。', {
  'econ': ('B', 'The first electrum coins and the gold of the Pactolus: a monetary innovation in one rich kingdom, below Babylon and Egypt.',
           '首铸琥珀金币，并有帕克托罗斯河之金：一富国之货币创新，不及巴比伦与埃及。', 'D2', 'one'),
  'mil': ('B', 'Drove out the Cimmerians, took Smyrna and fought Media to a draw at the Halys (585): first in Anatolia.',
          '驱逐辛梅里安人，取士麦那，与米底战于哈里斯河而和（前585年）：称雄安纳托利亚。', 'D3', 'peer'),
  'tech': ('C', 'Electrum working of its age; the coinage itself is credited under Economy.',
           '当世之琥珀金工艺；铸币一事计入经济。', 'D5', 'g31')})
P('P00031-06', '+ + 0 0 +',
  'Order: internal peace; Administration: regular tribute laid on the Greek cities; Integration: all peoples west of the Halys held until 547.',
  '秩序：境内安定；行政：向希腊诸城征收常贡；整合：哈里斯河以西诸族至前547年皆臣服。', {
  'econ': ('B', "The first gold and silver coinage and the tribute of Ionia: proverbial wealth in one kingdom, below Babylon and Egypt.",
           '首创金银双本位币，并收爱奥尼亚之贡：一国之富名闻遐迩，仍不及巴比伦与埃及。', 'D2', 'one'),
  'tech': ('B', 'The Sardis refinery parted gold from silver by cementation, the first known, making coins of pure metal possible.',
           '萨迪斯精炼作坊以渗碳法分离金银，为已知最早者，纯金银币由此可铸。', 'D8', 'lab')})
P('P00033-04', '0 0 0 0 +',
  'Integration: vassal kings from Gath to the Euphrates bend held through his reign; the other tests ordinary.',
  '整合：自迦特至幼发拉底河湾之附庸诸王终其世臣服；余项一般。', {
  'econ': ('B', 'The Ghouta oasis and the caravan roads from Arabia to the Euphrates; trading quarters abroad since Ben-Hadad I.',
           '古塔绿洲与自阿拉伯至幼发拉底河之商道；自本哈达德一世起于外邦设市。', 'D8', 'g31'),
  'mil': ('B', 'Withstood Shalmaneser III twice and took Gilead and Gath: master of the southern Levant, not a match for Assyria.',
          '两拒沙尔马那塞尔三世，取基列与迦特：称雄南黎凡特，而非亚述之敌。', 'D3', 'peer'),
  'cult': ('C', 'The Tel Dan stele and booty inscriptions in Aramaic: royal texts in the common tradition.',
           '但丘石碑与阿拉姆语战利品铭文：共同传统中之王室文字。', 'D4', 'one')})
P('P00056-02', '0 + 0 + 0',
  'Administration: deliveries from royal estates recorded on the Samaria ostraca; Succession: four transfers from father to son.',
  '行政：撒马利亚陶片所记王室田庄之输纳；更替：四度父子相承。')
P('P00057-07', '0 + 0 + 0',
  'Administration: a royal supply system of stamped storage jars across Judah; Succession: an orderly transfer; Order ordinary: the country overrun in 701.',
  '行政：遍及犹大之王室印记储罐供给体系；更替：传位有序；秩序一般：前701年国土遭蹂躏。')
P('P00057-08', '+ + 0 0 0',
  "Order: half a century of peace under Manasseh; Administration: stamped jars and Josiah's centralisation; Succession ordinary: Amon murdered (640), the line restored.",
  '秩序：玛拿西治下半世纪安定；行政：印记储罐与约西亚集权；更替一般：亚们遇弑（前640年），王统旋复。', {
  'econ': ('B', 'Jerusalem at its largest and the Beersheba valley trading with Arabia under the Assyrian peace.',
           '耶路撒冷规模最盛，别是巴谷地于亚述治下与阿拉伯通商。', 'D8', 'lab'),
  'cult': ('A', "Deuteronomy and Josiah's reform (622), the core of the Hebrew Bible, later taken up across the world: beside Babylon and Egypt in its age.",
           '《申命记》与约西亚改革（前622年）为希伯来圣经之核心，后世传遍天下：与巴比伦、埃及并为当世中心。', 'D4', 'orig')})
P('P00061-01', '0 + 0 + +',
  'Administration: provinces under governors, canals and fortresses built by the crown; Succession: orderly, by co-regency; Integration: the highlands held from Tushpa.',
  '行政：诸省置总督，王室开渠筑塞；更替：以共治有序相承；整合：自图什帕统御高原。')
P('P00061-02', '0 + 0 + 0',
  'Administration: provinces under governors, Erebuni and its granaries; Succession orderly; Integration ordinary: northern Syria lost in 743.',
  '行政：诸省置总督，建埃瑞布尼城及其粮仓；更替有序；整合一般：前743年失北叙利亚。', {
  'mil': ('B', 'Conquests to Lake Sevan and hegemony over northern Syria, ended by Tiglath-Pileser III in 743: first in the highlands.',
          '拓地至塞凡湖并称霸北叙利亚，前743年为提格拉特帕拉沙尔三世所终结：称雄高原。', 'D3', 'peer')})
P('P00071-02', *AUTO, cells={
  'mil': ('B', "Took Assur and, with Babylon, Nineveh (612); a regular army on the Assyrian model; its own organisation is little known.",
          '取阿舒尔，并与巴比伦共克尼尼微（前612年）；仿亚述建常备军；其自身组织所知甚少。', 'D3', 'peer')})
P('P00082-01', '0 + 0 0 0',
  'Administration: native kingship and temple administration restored; Order ordinary: ten years of war for the cities of Babylonia.',
  '行政：恢复本土王权与神庙管理；秩序一般：为争巴比伦尼亚诸城而战十年。', {
  'mil': ('B', 'Ten years to free Babylonia; Assyria fell with Median help (614-609) and Carchemish was won only in 605.',
          '十年方复巴比伦尼亚；借米底之力灭亚述（前614至前609年），至前605年始胜于卡赫美什。', 'D3', 'most')})
P('P00082-02', '+ + + 0 0',
  'Order: one brief revolt (595) in 43 years; Administration: governors and temple archives; Law: contracts and courts well attested; Integration ordinary: Judah and Tyre rebelled.',
  '秩序：四十三年仅一短叛；行政：总督与神庙档案；法令：契约庭审俱存；整合一般：犹大、推罗叛。', {
  'econ': ('A', "Babylon was the largest city of its age; Babylonia's farming and temple estates grew as never before: with Egypt the richest state.",
           '巴比伦为当世最大之城；巴比伦尼亚农业与神庙田产空前增长：与埃及并为最富之国。', 'D2', 'cmp'),
  'mil': ('A', "Beat Egypt at Carchemish (605), took Jerusalem (597, 587) and all the Levant: the first army of its age.",
          '卡赫美什败埃及（前605年），取耶路撒冷（前597、前587年）并尽有黎凡特：当世第一之军。', 'D3', 'cmp'),
  'cult': ('A', "The Ishtar Gate, the Processional Way and Etemenanki; Babylon's learning and cults were the model of the Near East: a leading centre beside Egypt.",
           '伊什塔尔门、游行大道与埃特曼安吉塔庙；巴比伦之学术与祭仪为近东所宗：与埃及并为领先中心。', 'D4', 'cmp')})
P('P00083-04', '0 0 0 0 +',
  "Integration: the mukarribs joined the Sabaean communities in one commonwealth; the other tests unread: only building and war inscriptions survive.",
  '整合：穆卡里卜联合萨巴诸部为一共同体；余项无从判读：仅存营建与战事铭文。', {
  'econ': ('B', "Incense caravans reached Assyria, where Yitha'amar's gift is recorded (715); irrigated farming in the Marib oasis.",
           '乳香商队北抵亚述，其地载有耶萨阿玛之贡（前715年）；马里卜绿洲行灌溉农业。', 'D8', 'lab'),
  'tech': ('B', 'The first stone sluices and earth dam at Marib, turning the seasonal flood onto the oasis fields.',
           '马里卜始建石闸与土坝，引季节洪水灌溉绿洲田地。', 'D8', 'lab')})
P('P00083-05', '0 0 0 0 +',
  "Integration: Awsan's lands, the Jawf, Qataban and Hadramawt held for two centuries; the other tests unread: only building and war inscriptions survive.",
  '整合：奥桑故地、焦夫、卡塔班与哈德拉毛臣服两百年；余项无从判读：仅存营建与战事铭文。', {
  'econ': ('B', 'Incense tolls and the fields of the Marib dam made it rich, well above the ordinary; first in South Arabia, not in the world.',
           '乳香关税与马里卜坝之农田使其富庶，远高于一般；南阿拉伯之首，而非天下之首。', 'D1', 'rung'),
  'mil': ('B', "Karib'il Watar destroyed Awsan and subdued the Jawf and Najran: hegemony over South Arabia, no reach beyond it.",
          '卡里卜伊勒·瓦塔尔灭奥桑，降焦夫与奈季兰：称霸南阿拉伯，兵威不出其外。', 'D1', 'rung'),
  'tech': ('B', 'The great Marib dam, some 580 metres of faced earth with stone sluices, completed under these kings.',
           '马里卜大坝长约五百八十米，土筑石护并设石闸，成于此诸王之世。', 'D1', 'rung')},
  srcs=('britannica_sabaeans', 'arbach_schiettecatte_2021_saba'))
P('P00085-01', '0 + 0 + +',
  "Administration: satraps over the conquered kingdoms; Succession: Cyrus to Cambyses in order; Integration: Lydia held after Pactyes' revolt and Babylon through its own elites.",
  '行政：于所征服诸国置总督；更替：居鲁士传冈比西斯有序；整合：平叛后仍据吕底亚，借旧族治巴比伦。', {
  'econ': ('B', "The treasure of Sardis and Babylon was taken, but tribute was by gift, not yet fixed: an imperial revenue came only with Darius.",
           '尽取萨迪斯与巴比伦之府库，然贡赋尚为馈献而无定额：帝国岁入至大流士始成。', 'D2', 'g31'),
  'mil': ('A', 'Conquered Media, Lydia, Babylon and Egypt within 25 years: no army of its age stood against it.',
          '二十五年间征服米底、吕底亚、巴比伦与埃及：当世无军可当。', 'D3', 'cmp'),
  'soc': ('C', 'Ordinary for the period; deported peoples were allowed home (the Cyrus Cylinder).',
          '同期一般水平；被迁诸族获准还乡（居鲁士圆柱）。', 'D8', 'lab')})
# ---- Phoenicia and Philistia
P('P01845-01', *AUTO, cells={
  'econ': ('B', "Hiram I shipped cedar and craftsmen to Jerusalem for wheat and oil and joined its Red Sea voyages (1 Kings).",
           '希兰一世输雪松与工匠至耶路撒冷以易麦、油，并同航红海（《列王纪上》）。', 'D8', 'lab'),
  'tech': ('B', "Seagoing cedar ships, murex purple dye and the bronze casting of Hiram's craftsmen, sought by neighbouring kings.",
           '雪松海船、骨螺紫染与希兰工匠之青铜铸造，为邻国君主所求。', 'D8', 'lab')})
P('P01845-02', '0 0 0 + +',
  "Succession: three transfers from father to son (Menander's king list); Integration: Sidon joined to Tyre under one king, Kition settled as its colony.",
  '更替：三度父子相承（米南德王表）；整合：西顿并入推罗同奉一王，基提翁为其殖民地。', {
  'econ': ('A', 'Trade and colonies from Kition to Carthage and the silver of Sardinia and Spain: the leading trade network of its age.',
           '商贸与殖民地自基提翁至迦太基，并得撒丁与西班牙之银：当世首要之贸易网络。', 'D1', 'rung'),
  'mil': ('C', 'A fleet guarded the trade, but Tyre paid tribute to Ashurnasirpal II and Shalmaneser III rather than fight.',
          '舰队护商，然推罗向阿舒尔纳西尔帕二世与沙尔马那塞尔三世纳贡而不战。', 'D1', 'rung'),
  'tech': ('B', 'Deep-sea ships for the voyage to Tarshish, purple dye works and ivory and metal crafts sold across the Mediterranean.',
           '远航他施之深海船、紫染作坊，以及行销地中海之牙雕与金属工艺。', 'D1', 'rung')},
  srcs=('britannica_tyre',))
P('P01845-03', '0 0 0 0 0',
  "Tests ordinary on balance: kings under Assyrian customs officers; Kition and Sidon wavered, and Luli fled to Cyprus in 701.",
  '五项大体一般：诸王受亚述税吏节制；基提翁与西顿离贰，卢利于前701年奔塞浦路斯。', {
  'econ': ('A', "Spain's silver and colonies from Cyprus to Gadir at their height: still the leading sea trade of its age, beside Assyria's land empire.",
           '西班牙之银与自塞浦路斯至加的斯之殖民地臻于极盛：仍为当世首要之海上贸易，与亚述陆上帝国并列。', 'D2', 'cmp'),
  'mil': ('C', 'Withstood a five-year blockade by Shalmaneser V on its island; held its own without pressing any neighbour.',
          '据岛抵御沙尔马那塞尔五世五年封锁；自保有余，未能压制邻邦。', 'D3', 'row'),
  'tech': ('B', "Two-banked warships with rams, shown on Sennacherib's reliefs of Luli's flight; purple dye and glass.",
           '带撞角之双层桨战船，见于辛那赫里布所刻卢利出奔浮雕；另有紫染与玻璃。', 'D8', 'lab')})
P('P01845-04', *AUTO, cells={
  'mil': ('C', 'Withstood Nebuchadnezzar II for thirteen years on its island, having lost Sidon and the mainland in 701.',
          '据岛抵御尼布甲尼撒二世十三年，而西顿与大陆属地已于前701年丧失。', 'D3', 'row'),
  'tech': ('B', "Ships of fir, cedar and oak with crews from several cities, as Ezekiel lists them; purple dye works.",
           '以松、雪松与橡木造船，船员来自数城，如《以西结书》所列；设紫染作坊。', 'D8', 'lab')})
P('P01847-01', *AUTO, cells={
  'econ': ('B', "A port of Babylon's western trade again after its ruin in 677; purple cloth and glassware.",
           '前677年毁城后复为巴比伦西方贸易之港；产紫布与玻璃器。', 'D8', 'lab'),
  'cult': ('C', "Tabnit's reused Egyptian sarcophagus with a short curse text: the common Phoenician tradition.",
           '塔布尼特借用埃及石棺，刻短篇诅咒铭文：腓尼基共同传统。', 'D4', 'row'),
  'tech': ('C', 'Shipbuilding, dyeing and glass as in the other Phoenician ports; no work of its own recorded in these years.',
           '造船、染色与玻璃同于腓尼基诸港；此期未见自身之创制。', 'D5', 'lab')})
P('P01847-02', '0 0 0 + 0',
  "Succession: the house of Eshmunazar passed the throne through a regency without a break; the other tests unread: royal inscriptions only.",
  '更替：埃什穆纳扎尔王室经摄政而传位不绝；余项无从判读：仅存王室铭文。', {
  'econ': ('B', "Persia's chief naval port; the grain lands of Dor and Joppa added by the king's grant (Eshmunazar II's inscription).",
           '波斯首要之军港；获王赐多尔与约帕之粮地（埃什穆纳扎尔二世铭文）。', 'D8', 'lab'),
  'mil': ('C', "The best ships in Xerxes' navy (Herodotus), but in an overlord's service: no force or conquest of its own.",
          '薛西斯舰队中最佳之船（希罗多德），然效命于宗主：无自主之军力与征服。', 'D3', 'row'),
  'tech': ('B', 'Triremes among the first in the East, the fastest in the Persian fleet; glass and purple works.',
           '东方最早之三列桨战船之一，为波斯舰队中最速者；另有玻璃与紫染作坊。', 'D8', 'lab')})
P('P01848-03', *AUTO)
P('P01849-02', *AUTO, cells={
  'econ': ('C', 'Limited evidence; an island port with farms on the mainland opposite.',
           '证据有限；岛上港口，对岸大陆有农地。', 'D2', 'lab'),
  'mil': ('C', 'Two hundred men at Qarqar (853) and a small fleet; tribute to Assyria.',
          '卡尔卡尔之役（前853年）出兵二百，并有小型舰队；向亚述纳贡。', 'D3', 'row'),
  'tech': ('C', 'Shipbuilding as in the other Phoenician ports; no work of its own recorded.',
           '造船同于腓尼基诸港；未见自身之创制。', 'D5', 'lab')})
P('P01849-03', *AUTO, cells={
  'econ': ('C', 'Limited evidence; an island port whose king drew ships away from the Assyrian harbour to his own.',
           '证据有限；岛上港口，其王曾引商船舍亚述口岸而泊己港。', 'D2', 'lab'),
  'tech': ('C', 'Shipbuilding as in the other Phoenician ports; no work of its own recorded.',
           '造船同于腓尼基诸港；未见自身之创制。', 'D5', 'lab')})
P('P01853-01', *AUTO, cells={
  'econ': ('B', 'Over a hundred olive presses made oil on an industrial scale for the Assyrian market.',
           '橄榄榨油作坊逾百，为亚述市场作规模化生产。', 'D8', 'reg'),
  'cult': ('C', "Ikausu's temple dedication, one royal inscription in the common tradition.",
           '伊考苏之神庙献辞，为共同传统中之一篇王室铭文。', 'D4', 'one')})
# ---- the Syro-Hittite states
P('P01854-02', *AUTO, cells={
  'econ': ('B', "Tolls of the main Euphrates crossing; Sangara's tribute to Assyria ran to gold, tin, bronze and ivory.",
           '收幼发拉底河主要渡口之税；桑伽拉向亚述纳贡，有金、锡、青铜与象牙。', 'D8', 'lab')})
P('P01854-03', *AUTO)
P('P01855-03', *AUTO)
LUW = 'Luwian royal inscriptions and reliefs of the form shared by all the Syro-Hittite courts: ordinary output.'
LUWZ = '卢维语王室铭文与浮雕，形制同于叙利亚—赫梯诸廷：成就一般。'
P('P01856-01', *AUTO, cells={'cult': ('C', LUW, LUWZ, 'D4', 'lab')})
P('P01856-02', *AUTO, cells={'cult': ('C', LUW, LUWZ, 'D4', 'lab')})
P('P01857-02', *AUTO, cells={'cult': ('C', LUW, LUWZ, 'D4', 'lab')})
P('P01858-01', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): a wide successor kingdom of Hatti known from a few inscriptions.',
  '证据有限；五项无从判读（G5）：赫梯之后继大国，仅见于数篇铭文。')
P('P01858-02', *AUTO, cells={'cult': ('C', LUW, LUWZ, 'D4', 'lab')})
P('P01859-01', *AUTO, cells={'cult': ('C', LUW, LUWZ, 'D4', 'lab')})
P('P01859-02', '0 0 0 0 0',
  "Tests ordinary on balance: Zakkur, a usurper, held Hamath and Lu'ash together.",
  '五项大体一般：篡位者扎库尔兼领哈马与卢阿什。', {
  'econ': ('C', "Orontes farming with local trade; the union with Lu'ash added land, not a new trade.",
           '奥龙特斯河农业与地方贸易；并卢阿什仅增土地，未添新贸易。', 'D2', 'row'),
  'mil': ('C', 'Withstood the siege of Hazrach by a league of kings: a defence, without conquests.',
          '于哈兹拉克抵御诸王联军围攻：守土而已，未有拓地。', 'D3', 'row'),
  'cult': ('C', 'The Zakkur stele, one royal inscription in Aramaic in the common tradition.',
           '扎库尔石碑，为共同传统中之一篇阿拉姆语王室铭文。', 'D4', 'one')})
P('P01860-02', *AUTO)
P('P01861-02', *AUTO, cells={
  'cult': ('C', "Panamuwa I's Hadad statue with its Samalian text: one monument in the common tradition.",
           '帕纳穆瓦一世之哈达德像及其萨马尔语铭文：共同传统中之一件纪念物。', 'D4', 'one')})
P('P01862-01', *AUTO, cells={
  'mil': ('C', 'Held out for years against Ashurnasirpal II and Shalmaneser III, then fell (856): a defence, without conquests.',
          '抵御阿舒尔纳西尔帕二世与沙尔马那塞尔三世多年，终亡（前856年）：守土而已，未有拓地。', 'D3', 'row'),
  'cult': ('C', LUW, LUWZ, 'D4', 'lab')})
P('P01864-02', '0 0 0 0 +',
  'Integration: the lesser kings of Tabal acknowledged a Great King for a decade; the other tests unread.',
  '整合：塔巴尔诸小王十年间奉一“大王”；余项无从判读。', {
  'cult': ('C', LUW, LUWZ, 'D4', 'lab')})
# ---- South Arabia
SAYL = ('Flood irrigation as elsewhere in South Arabia; no work of its own recorded in these years.', '洪水灌溉同于南阿拉伯各地；此期未见自身之工程。')
P('P01869-01', *AUTO, cells={
  'econ': ('B', 'Timna stood on the incense road and taxed the caravans; irrigated farming in the Wadi Bayhan.',
           '提姆纳当乳香之路，征商队之税；拜汉谷地行灌溉农业。', 'D8', 'lab'),
  'tech': ('C', SAYL[0], SAYL[1], 'D5', 'lab')})
P('P01869-02', *AUTO, cells={
  'econ': ('B', "Caravan tolls at Timna and the Wadi Bayhan's irrigated fields, under Saba's overlordship.",
           '提姆纳商队之税与拜汉谷地灌溉田，受萨巴宗主权节制。', 'D8', 'lab'),
  'tech': ('C', SAYL[0], SAYL[1], 'D5', 'lab')})
P('P01870-01', *AUTO, cells={
  'econ': ('B', 'The land where frankincense grew; Shabwa collected the resin for the caravans north.',
           '乳香产地；沙卜瓦集香料以供北上商队。', 'D8', 'lab'),
  'tech': ('C', SAYL[0], SAYL[1], 'D5', 'lab')})
P('P01871-01', *AUTO, cells={
  'econ': ('B', "Held the southern coast and its ports until Karib'il's conquest; a partner in Saba's incense trade.",
           '据南部海岸及其港口，至卡里卜伊勒征服为止；与萨巴共营乳香贸易。', 'D8', 'lab'),
  'tech': ('B', 'Flood irrigation of some seven thousand hectares in the Wadi Markha.',
           '于马尔哈谷地以洪水灌溉约七千公顷。', 'D8', 'lab')})
# ---- Egypt, Kush, Carthage
P('P00064-05', '0 0 0 + +',
  'Succession: command passed within the Magonid house without a break; Integration: the Phoenician towns of Sardinia, Sicily and Africa held (the treaty of 509).',
  '更替：统帅之位于马戈家族内相承不绝；整合：统御撒丁、西西里与非洲之腓尼基诸城，见于前509年条约。', {
  'econ': ('B', 'Closed the western seas to rivals by treaty (509) and drew on Sardinia and Spain: first in the West, where no world leader stood.',
           '以条约（前509年）闭西方海域于对手，并取资于撒丁与西班牙：称雄西方，而其地并无世界领先者。', 'D2', 'peer'),
  'mil': ('B', "With the Etruscans drove the Phocaeans from Corsica (c. 540) and took Sardinia's coasts; beaten at Himera (480).",
          '与伊特鲁里亚人逐福基亚人出科西嘉（约前540年），并取撒丁沿海；前480年败于希梅拉。', 'D3', 'peer'),
  'tech': ('B', 'A war fleet of penteconters, then triremes, with harbour works: early mastery of the newest shipbuilding.',
           '战舰初为五十桨船，继为三列桨船，并筑港口：率先掌握最新造船术。', 'D8', 'lab')})
P('P00066-05', '0 0 0 + 0',
  "Succession: Piye to Shabaka in order; Integration ordinary: the northern kings kept their towns as vassals and Tefnakht's house rose again.",
  '更替：皮耶传沙巴卡有序；整合一般：北方诸王仍据其城为附庸，特夫纳赫特一族复起。', {
  'mil': ('B', 'Piye took Hermopolis and Memphis and received the northern kings (728): victory over a divided Egypt, then he went home.',
          '皮耶克赫尔莫波利斯与孟菲斯，受北方诸王之降（前728年）：胜于分裂之埃及，旋即南归。', 'D3', 'peer')})
P('P00066-06', '+ + 0 + 0',
  'Order: Egypt at peace for forty years; Administration: Egyptian officials at Memphis and Thebes; Succession: two orderly transfers; Integration ordinary: Delta princes kept their towns.',
  '秩序：埃及安定四十年；行政：孟菲斯、底比斯用埃及官吏；更替：两度有序传位；整合一般：三角洲诸侯自守。', {
  'econ': ('B', "Egypt's grain and Nubia's gold under one crown, but the Delta princes kept their own revenues: below Assyria.",
           '埃及之粮与努比亚之金同归一冠，然三角洲诸侯自留岁入：不及亚述。', 'D2', 'peer'),
  'tech': ('C', 'Egyptian stone building carried to Kawa and Jebel Barkal: the ordinary toolkit of its age (buildings are credited under Culture).',
           '埃及石构建筑传至卡瓦与博尔戈尔山：当世通行技术（建筑计入文化）。', 'D5', 'g31'),
  'soc': ('C', "One great flood and harvest in Taharqa's sixth year; no evidence of provision above the ordinary.",
          '塔哈尔卡六年一度大水丰收；未见高于一般之保障。', 'D7', 'liv')})
P('P00066-08', '0 0 0 + 0',
  "Succession: kings chosen by the army and Amun's oracle, as Aspelta's election stela records; the other tests unread.",
  '更替：国王由军队与阿蒙神谕推选，见阿斯佩尔塔选立碑；余项无从判读。')
P('P00077-02', '+ + 0 0 +',
  "Order: internal peace for over forty years; Administration: yearly declarations to the nomarchs, Greek trade confined to Naukratis; Integration: Egypt and Cyprus held.",
  '秩序：境内安定四十余年；行政：岁向州长申报生计，希腊贸易限于瑙克拉提斯；整合：据有埃及与塞浦路斯。', {
  'econ': ('A', "Herodotus counts Egypt at its most prosperous under Amasis; Naukratis the gate of Greek trade: with Babylon the richest state of its age.",
           '希罗多德称阿玛西斯治下埃及最为富庶；瑙克拉提斯为希腊贸易门户：与巴比伦并为当世最富之国。', 'D2', 'cmp'),
  'tech': ('C', 'Monolithic shrines moved from Elephantine to Sais: skilled stone working within the ordinary toolkit of its age.',
           '整石神龛自象岛运至赛斯：石工精巧，仍属当世通行技术。', 'D5', 'g31'),
  'soc': ('B', 'Herodotus reports the best harvests and the most towns under Amasis; evidence beyond his account is thin.',
          '希罗多德载阿玛西斯时收成最丰、城镇最多；此外证据甚少。', 'D7', 'lab')})
P('P00077-03', '+ + 0 0 +',
  "Order: the country at peace once reunited (656); Administration: central offices restored, demotic for records; Integration: Thebes held through Nitocris' adoption, Delta chiefs subdued.",
  '秩序：前656年统一后安定；行政：重建中央官署，文书用世俗体；整合：以公主过继控底比斯，平三角洲。', {
  'econ': ('A', "Egypt's grain under one crown again and Greek trade through Naukratis: with Assyria the richest state of its age.",
           '埃及之粮复归一冠，希腊贸易经瑙克拉提斯：与亚述并为当世最富之国。', 'D2', 'cmp'),
  'cult': ('B', "A revival of Old and Middle Kingdom models in sculpture and relief; demotic script: admired, but a return to its own past.",
           '雕塑与浮雕复兴古王国、中王国范式；世俗体文字：虽受称赏，实为回归自身之往昔。', 'D4', 'row'),
  'tech': ('C', 'Hard-stone carving of high finish: skilled work within the ordinary toolkit of its age (demotic is credited under Culture).',
           '硬石雕刻极精：工艺精巧，仍属当世通行技术（世俗体文字计入文化）。', 'D5', 'g31'),
  'soc': ('C', 'Peace returned after the Assyrian wars; no evidence of provision above the ordinary.',
          '亚述战祸之后重归安定；未见高于一般之保障。', 'D7', 'liv')})
P('P00077-04', '0 + 0 + +',
  'Administration: fleets and garrisons kept on both seas; Succession: two transfers in order; Integration: Egypt held; Order ordinary: the Elephantine mutiny, civil war in 570.',
  '行政：两海皆置舰队与戍军；更替：两度有序传位；整合：全埃及在握；秩序一般：象岛戍军哗变，末年内战。', {
  'econ': ('A', "Egypt's grain, Greek trade at Naukratis and fleets on both seas: with Babylon the richest state of its age.",
           '埃及之粮、瑙克拉提斯之希腊贸易与两海舰队：与巴比伦并为当世最富之国。', 'D2', 'cmp'),
  'tech': ('B', 'Triremes built for both seas and a canal begun from the Nile to the Red Sea: early mastery of the newest shipbuilding.',
           '为两海造三列桨战船，并始凿尼罗河至红海之运河：率先掌握最新造船术。', 'D8', 'lab'),
  'soc': ('C', 'Egypt fed itself as usual; no evidence of provision above the ordinary.',
          '埃及粮食自给如常；未见高于一般之保障。', 'D7', 'liv')})
# ---- South Asia
P('P00032-04', '0 0 0 0 +',
  "Integration: the Bharata and Puru tribes joined in one realm for centuries; court officers (ratnins) and tribute (bali) were the era's ordinary means.",
  '整合：婆罗多与补卢诸部合为一国达数百年；设“宝官”、征贡（bali）乃当世常制。', {
  'cult': ('A', 'Collected the Vedas and made the śrauta ritual, the base of Brahmanism: with Zhou China the great canon-making culture of its age (Witzel).',
           '编集吠陀并创制天启祭仪，为婆罗门教之基：与周并为当世造就经典之大文化（维策尔）。', 'D1', 'rung')},
  srcs=('witzel1995',))
P('P00036-02', *AUTO)
P('P00079-04', *AUTO)
P('P00084-04', '+ 0 + 0 +',
  'Order: concord praised by the Buddha; Law: assemblies met regularly and kept the old Vajjian rules; Integration: the league held until Magadha broke it.',
  '秩序：和合为佛陀所称；法令：定期集会并遵跋耆旧法；整合：诸族之盟维系不坠，至摩揭陀离间之。')
P('P00087-04', '+ + 0 0 +',
  'Order: internal peace; Administration: grades of high officers (mahāmātras) and village headmen; Integration: Aṅga held under a viceroy; Succession ordinary: a parricide, the state held.',
  '秩序：境内安定；行政：诸等大臣与村长；整合：鸯伽由副王镇守；更替一般：虽有弑父，国不乱。')
# ---- Greece and Italy
P('P00041-04', '- 0 + 0 0',
  "Law: Solon's written laws and a court of appeal; Order weak: years without an archon, Damasias, and Peisistratus' two seizures of power.",
  '法令：梭伦成文法与上诉法庭；秩序为弱：数年无执政官，达马西亚斯恋栈，庇西特拉图两度夺权。')
P('P00058-07', '+ 0 + 0 +',
  "Order: no civil strife, the helots held down; Law: the Lycurgan rules enforced by the ephors; Integration: Messenia held; Succession ordinary: Demaratus deposed (491).",
  '秩序：无内乱，黑劳士受制；法令：监察官行来库古之制；整合：据美塞尼亚；更替一般：德玛拉托斯被废。', {
  'mil': ('B', 'The best infantry of Greece led the Peloponnesian League and the allies at Plataea (479): hegemony among its neighbours.',
          '希腊最精之步兵，主盟伯罗奔尼撒同盟，并于普拉提亚（前479年）统率盟军：称雄邻近。', 'D3', 'peer')})
P('P02103-01', '+ + 0 0 +',
  "Order: seventy years without civil strife; Administration: harbour and market dues, the diolkos built; Integration: colonies ruled by the tyrants' sons.",
  '秩序：七十年无内乱；行政：征港口与市场税，筑拖船道；整合：诸殖民地由僭主之子治理。', {
  'econ': ('B', 'Pottery sold from Italy to Egypt and the dues of two harbours: the richest Greek city, below Egypt and Babylon.',
           '陶器行销自意大利至埃及，并收两港之税：希腊最富之城，不及埃及与巴比伦。', 'D2', 'peer'),
  'cult': ('B', "Corinthian vases led the Greek market, with early stone temples and Arion's dithyramb: a leading Greek centre, not yet a world one.",
           '科林斯陶瓶冠于希腊市场，并有早期石构神庙与阿里翁之酒神颂：希腊之领先中心，尚非世界中心。', 'D4', 'peer'),
  'tech': ('B', 'The first triremes in Greece (Thucydides), terracotta roof tiles and the paved diolkos across the Isthmus.',
           '希腊最早之三列桨战船（修昔底德）、陶瓦屋顶与横越地峡之石铺拖船道。', 'D8', 'lab')})
P('P02123-01', '0 0 0 0 +',
  'Integration: four peoples and twenty-five subject towns held for a century; Order ordinary until the coup of Telys (510).',
  '整合：统御四族二十五城达百年；秩序一般，至忒吕斯政变（前510年）。', {
  'econ': ('B', 'Fertile plain, a busy port and the overland trade to Etruria: the richest Greek city of Italy, not a world leader.',
           '平原肥沃、港口繁忙，并有通伊特鲁里亚之陆路贸易：意大利最富之希腊城，而非世界领先者。', 'D2', 'peer')})
# ---- East Asia
P('P00039-04', '0 + 0 0 0',
  'Administration: Wu Zixu laid out the new capital and reorganised the army; the other tests ordinary in a reign of nineteen years.',
  '行政：伍子胥规划新都并整军；在位十九年间余项一般。', {
  'econ': ('C', 'Rice farming and fishing of the lower Yangtze; the new walled capital is credited under Governance.',
           '长江下游稻作与渔业；新筑都城计入治理。', 'D2', 'g31'),
  'cult': ('C', 'Bronzes with bird-script inscriptions; the Art of War is only attributed to Sun Wu and was written later.',
           '青铜器有鸟篆铭文；《孙子兵法》仅托名孙武，成书在后。', 'D4', 'g3')})
P('P00043-02', '0 + 0 0 -',
  "Administration: appointment inscriptions continue, King Xuan's count of the people; Integration weak: the lords went their own way; King Li expelled (842).",
  '行政：册命金文仍续，宣王料民；整合为弱：诸侯各行其是；厉王被逐（前842年）。')
P('P00043-04', '+ 0 0 + +',
  'Order: peace once the Three Guards were crushed; Succession: three transfers, the regency handed back; Integration: kin states planted across the plain stayed loyal.',
  '秩序：三监既平而天下安；更替：三度传位，摄政归政；整合：分封于中原之宗亲诸国皆效忠。', {
  'econ': ('B', 'Royal foundries at Luoyang and the Zhou plain; farming colonies planted across the North China plain.',
           '洛阳与周原设王室铸铜作坊；农业封国遍布华北平原。', 'D1', 'rung'),
  'mil': ('A', 'Conquered Shang, crushed the Three Guards in three years and campaigned from Shandong to the Han: no power of its age matched it.',
          '克商，三年平三监，用兵东至山东、南及汉水：当世无可匹敌。', 'D1', 'off'),
  'cult': ('A', 'The Mandate of Heaven and the oldest layers of the Documents and Odes: with Vedic India the great canon-making culture of its age.',
           '天命观与《尚书》《诗经》最古之篇：与吠陀印度并为当世造就经典之大文化。', 'D1', 'rung'),
  'tech': ('B', "Piece-mould casting kept at Shang's level, the most complex of its age, now with long cast inscriptions.",
           '块范铸造保持商代水平，为当世最繁复者，且铸有长篇铭文。', 'D1', 'rung')},
  srcs=('britannica_zhou',))
P('P00043-05', '+ + 0 0 0',
  'Order: no internal war; Administration: offices granted by written appointment at court (ceming); Succession ordinary: King Xiao set aside the heir, the lords restored him.',
  '秩序：无内战；行政：于朝廷以册命授官；更替一般：孝王越次而立，诸侯复立太子。', {
  'econ': ('B', 'Land exchanged for goods and valued in cowries (the Qiu Wei bronzes); royal foundries at full output.',
           '以货易田、以贝计值（裘卫诸器）；王室铸铜作坊产量充盈。', 'D2', 'row'),
  'cult': ('A', 'The ritual reform fixed bronze sets and music, and hymns of the Odes took shape: with Vedic India the great canon-making culture of its age.',
           '礼制改革定青铜礼器组合与乐制，《诗经》颂诗成形：与吠陀印度并为当世造就经典之大文化。', 'D4', 'cmp'),
  'tech': ('B', 'Royal foundries cast matched sets by the piece-mould method, still the most complex casting of its age.',
           '王室作坊以块范法铸成套礼器，仍为当世最繁复之铸造。', 'D5', 'row')})
P('P00044-01', *AUTO)
P('P00045-01', *AUTO)
P('P00045-06', '+ + 0 0 0',
  'Order: forty years of internal peace; Administration: the capital and country put in districts with officials and levies (Guoyu); the other tests ordinary.',
  '秩序：境内安定四十年；行政：参国伍鄙，设官定赋（《国语》）；余项一般。', {
  'econ': ('B', 'Salt, fishing and trade made Qi the richest Zhou state; the monopolies are credited to Guan Zhong only by later texts.',
           '鱼盐与商贸使齐为诸侯中最富；官山海之制仅见于后世托名管仲之书。', 'D2', 'peer'),
  'soc': ('C', 'Granaries and price policy are credited to Guan Zhong only by the later Guanzi; no contemporary livelihood fact.',
          '仓廪与轻重之术仅见于后出之《管子》；无当时生计事实。', 'D7', 'liv')})
P('P00045-08', *AUTO)
P('P00046-01', *AUTO)
P('P00046-04', *AUTO, cells={
  'mil': ('D', 'Overrun by Wu (489) and annexed by Chu (479); it fought no campaign of its own.',
          '前489年为吴所侵，前479年为楚所灭；未尝自主用兵。', 'D8', 'lab')})
P('P00046-05', *AUTO, cells={
  'mil': ('D', 'Annexed by Chu in 598 and again in 534; it fought no campaign of its own.',
          '前598年与前534年两度为楚所并；未尝自主用兵。', 'D8', 'lab')})
P('P00047-01', *AUTO)
P('P00047-05', '0 0 0 0 0',
  "Tests ordinary on balance: a parricide reigned twelve years under Chu's shadow; no civil war recorded.",
  '五项大体一般：弑父者在位十二年，仰楚鼻息；未见内战。', {
  'mil': ('D', 'Chu killed its marquis at a banquet and took Cai without a fight (531).',
          '楚于宴上杀蔡侯，不战而取蔡（前531年）。', 'D8', 'lab')})
P('P00048-01', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): a distant fief known mainly from its ruler list.',
  '证据有限；五项无从判读（G5）：僻远封国，所知多限于世系。')
P('P00049-04', *AUTO)
P('P00050-01', *AUTO)
P('P00050-02', '0 + 0 - 0',
  'Administration: three armies under six ministers, counties under appointed officers; Succession weak: Dukes Ling (607) and Li (573) killed by ministers.',
  '行政：三军六卿，县置大夫；更替为弱：灵公（前607年）、厉公（前573年）皆为卿大夫所弑。', {
  'mil': ('B', 'Beat Chu at Chengpu (632) and Yanling (575) and led the Zhou states: hegemony among its neighbours.',
          '城濮（前632年）、鄢陵（前575年）两败楚，主盟诸侯：称雄邻近。', 'D3', 'peer')})
P('P00051-01', *AUTO)
P('P00052-04', '0 0 0 + 0',
  "Succession: two transfers in order after Duke Wu's 55 years; the other tests unread: his good rule is known from later praise only.",
  '更替：武公在位五十五年后两度有序传位；余项无从判读：其善政仅见于后世称誉。')
P('P00052-07', *AUTO, cells={
  'cult': ('C', 'Confucius stayed in Wey for years as a guest; no school or work of its own is recorded.',
           '孔子客居卫国多年；未见本国之学派与著作。', 'D4', 'g3')})
P('P00053-01', *AUTO, cells={
  'cult': ('C', 'Kept the Shang ancestral sacrifices as heirs of the former dynasty: an inherited rite with ordinary output.',
           '以前朝后裔奉商之先祀：承袭之礼，成就一般。', 'D4', 'g3')})
P('P01455-02', *AUTO)

# ================================================================ THE REST, BY RULE (Governance cells other than C)
Q('P00026-06', '- 0 0 - -',
  'Order and Succession weak: three claimants and civil war after 631; Integration weak: Babylonia lost, then Assur, Nineveh and Harran.',
  '秩序与更替为弱：前631年后三人争位而内战；整合为弱：先失巴比伦尼亚，继失阿舒尔、尼尼微与哈兰。')
Q('P00033-02', '0 0 0 0 0',
  "Limited evidence; no test can be read (G5): Hadadezer's lead of the Qarqar coalition is a military fact.",
  '证据有限；五项无从判读（G5）：哈达德埃泽尔主盟卡尔卡尔联军属军事。')
Q('P00040-02', '0 0 0 + +',
  "Succession: four transfers in order; Integration: Thebes held through the king's sons as high priests; the other tests ordinary.",
  '更替：四度有序传位；整合：以王子任大祭司而控底比斯；余项一般。')
Q('P00040-03', '0 0 0 0 -',
  'Integration weak: Upper Egypt lost and the Great Chiefs of the Ma ruled their own towns; no civil war in the Tanite kingdom itself.',
  '整合为弱：失上埃及，玛之大酋各治其城；塔尼斯王国本身未见内战。')
Q('P00044-05', '0 + 0 - +',
  'Administration: conquered states ruled as counties under appointed governors; Integration: the Han valley held; Succession weak: two kings killed by kinsmen (672, 626).',
  '行政：灭国置县，任命县公；整合：据有汉水流域；更替为弱：两王为亲族所弑（前672、前626年）。')
Q('P00044-06', '0 + 0 - +',
  'Administration: a chief minister (lingyin) and counties; Integration: the south held; Succession weak: King Ling overthrown by his brothers (529).',
  '行政：设令尹与诸县；整合：统御南方；更替为弱：灵王为诸弟所覆（前529年）。')
Q('P00050-04', '- 0 0 - -',
  'Order, Succession and Integration weak: Quwo killed or deposed five rulers of the senior line in a war of 67 years.',
  '秩序、更替与整合皆弱：曲沃于六十七年之战中弑逐大宗五君。')
Q('P00051-06', '- 0 0 - 0',
  'Order and Succession weak: two dukes murdered in turn (510, 506) after Song had seized Duke Dao.',
  '秩序与更替为弱：宋执悼公后，两君相继被弑（前510、前506年）。')
Q('P00052-05', '- 0 0 - 0',
  "Order and Succession weak: Zhouyu's regicide (719) and Duke Hui driven out for eight years (696-688).",
  '秩序与更替为弱：州吁弑君（前719年），惠公出奔八年（前696至前688年）。')
Q('P00056-04', '0 + 0 + 0',
  'Administration: Samaria built as capital and royal works at Megiddo, Hazor and Jezreel; Succession: three transfers in order.',
  '行政：营建撒马利亚为都，并于米吉多、夏琐与耶斯列兴王室工程；更替：三度有序传位。')
Q('P00056-05', '- 0 0 - 0',
  'Order and Succession weak: four kings murdered in ten years.',
  '秩序与更替为弱：十年间四王遇弑。')
Q('P00058-05', '0 0 + 0 0',
  'Law: the Great Rhetra fixed kings, elders and assembly; Order ordinary: the Messenian revolt and the Partheniai; evidence is legendary.',
  '法令：《大瑞特拉》定国王、长老与公民大会之制；秩序一般：美塞尼亚之叛与“处女之子”之谋；多据传说。')
Q('P00058-06', '+ 0 + 0 +',
  'Order: no civil strife; Law: the ephors enforced the common training and messes; Integration: Messenia held.',
  '秩序：无内乱；法令：监察官执行共同训练与公餐之制；整合：据有美塞尼亚。')
Q('P00060-06', '0 + 0 0 +',
  'Administration: the first counties (Gui and Ji, 688) under appointed officers; Integration: the Rong lands of the Wei valley held.',
  '行政：始置邽、冀二县（前688年），任命官吏；整合：据有渭水流域戎地。')
Q('P00060-07', '+ + 0 0 +',
  'Order: internal peace; Administration: ministers recruited from other states, such as Baili Xi; Integration: twelve Rong states annexed and held.',
  '秩序：境内安定；行政：延揽百里奚等客卿；整合：并戎十二国而守之。')
Q('P00061-06', '+ + 0 + 0',
  "Order: peace with Assyria and at home; Administration: Rusa II's fortress cities as provincial stores and offices; Succession: orderly.",
  '秩序：与亚述言和，境内安定；行政：鲁萨二世诸要塞城为各省仓储与官署；更替有序。')
Q('P00063-01', '- 0 0 - -',
  'Order weak: a decade of civil war in the Thebaid (Chronicle of Prince Osorkon); Succession and Integration weak: rival kings.',
  '秩序为弱：底比斯地区内战十年（《奥索尔孔王子纪事》）；更替与整合为弱：诸王并立。')
Q('P00065-05', '0 0 0 + +',
  "Succession: Duke Wu to Duke Zhuang in order; Integration: the lands of Kuai and Eastern Guo held; Order ordinary: Gongshu Duan's revolt (722) put down.",
  '更替：武公传庄公有序；整合：据有郐与东虢新地；秩序一般：共叔段之乱（前722年）旋平。')
Q('P00065-06', '- 0 0 - 0',
  'Order and Succession weak: four rulers in twenty years, made and unmade by ministers.',
  '秩序与更替为弱：二十年间四君，废立皆出于权臣。')
Q('P00068-03', '0 0 - 0 +',
  'Law weak: senators killed and the Senate not consulted, by tradition; Integration: leadership of the Latins; no civil war before the expulsion.',
  '法令为弱：相传诛杀元老且不咨元老院；整合：主盟拉丁诸城；被逐前未见内战。')
Q('P01455-01', '0 0 0 0 +',
  'Integration: many Huaiyi and Dongyi states followed Xu for a century; the other tests unread: no records of its own.',
  '整合：淮夷、东夷诸国从徐百年；余项无从判读：无自身记载。')
Q('P01841-05', '- 0 0 - -',
  'Order, Succession and Integration weak: rival kings set up by Assyria and civil war until the sack of Susa.',
  '秩序、更替与整合皆弱：亚述所立诸王并争，内战直至苏萨被劫。')
Q('P01860-03', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): the lead of a northern Syrian league is a military fact.',
  '证据有限；五项无从判读（G5）：主盟北叙利亚联盟属军事。')
Q('P02229-02', '0 0 + 0 0',
  "Law: Demonax's written constitution of three tribes; Order ordinary: Arcesilaus III's attempt to undo it brought civil strife.",
  '法令：德谟纳克斯所立三部落成文宪制；秩序一般：阿尔克西拉乌斯三世图翻案而起内争。')

# ================================================================ APPLY
for sid, cit, url, note in SOURCES:
    d.add_source(sid, cit, url, TODAY, note)


def rule(tests):
    t = tests.split(); tot = sum({'+': 1, '0': 0, '-': -1}[c] for c in t); weak = t.count('-')
    if tot >= 4 and weak == 0: return 'A', tot
    if tot >= 2 and t[0] != '-': return 'B', tot
    if t[0] == '-' and tot <= -2: return 'D', tot
    return 'C', tot


# This half of E02 = phases with their mid-year from 1000 BCE up to, not including, 500 BCE, and the rung left by S394
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and -1000 <= (int(p['start']) + int(p['end'])) / 2 < -500) + sorted(EXTRA)
SCOPE = sorted(SCOPE)
assert len(SCOPE) == 234, len(SCOPE)
assert not (set(FIRST) & set(REST))
assert (set(FIRST) | set(REST)) <= set(SCOPE), sorted((set(FIRST) | set(REST)) - set(SCOPE))
ratings = {r['scope_id']: dict(r) for r in d.t['ratings']}
log = []
for sid in SCOPE:
    first = sid in FIRST
    tests, gov_en, gov_zh, cells, srcs = FIRST[sid] if first else REST.get(sid, ('', '', '', {}, ()))
    old = ratings[sid]
    assert old['rubric_version'] != RUBRIC, (sid, 'already on', RUBRIC)
    f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    en_parts = [f'{SES} {PART} (rubric {RUBRIC}): ' + ('first set, all six dimensions read against the E02 rungs.' if first else
                'read by rule (no A or S, outside the top 30, no label fault): Governance on the five tests, wording to the world frame; other cells kept.')]
    zh_parts = [f'{SES} {PART}（评分标准{RUBRIC}）：' + ('第一组，六项维度均对照E02阶梯判读。' if first else
                '按规则处理（无A、S，不在前三十，无标签问题）：治理依五项检验，措辞改为世界参照；余项维持。')]
    done = set()
    # explicit cells
    for dim, (grade, l_en, l_zh, dn, rkey) in cells.items():
        r_en, r_zh = RS[rkey] if isinstance(rkey, str) else rkey
        a = old[dim]
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = grade, l_en, l_zh
        g_en, g_zh = DN[dim]
        if a != grade:
            en_parts.append(f'Changed {g_en} {a}->{grade} ({dn} a): {r_en}')
            zh_parts.append(f'改{g_zh}{a}->{grade}（{dn} a）：{r_zh}')
        else:
            en_parts.append(f'{g_en} {grade} kept, line re-worded ({dn} a): {r_en}')
            zh_parts.append(f'{g_zh}{grade}维持，理由改写（{dn} a）：{r_zh}')
        log.append((sid, dim, a, grade, dn, 'first' if first else 'rest'))
        done.add(dim)
    # wording by rule (D8)
    for dim in DIMS:
        if dim in done or dim == 'gov':
            continue
        key = (dim, old[f'{dim}_why_en'])
        if key in RULES:
            n_en, n_zh = RULES[key]
            assert old[dim] == 'C', (sid, dim)
            f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = n_en, n_zh
            en_parts.append(f'{DN[dim][0]} C kept, line re-worded (D8 a): {RS["reg"][0]}')
            zh_parts.append(f'{DN[dim][1]}C维持，理由改写（D8 a）：{RS["reg"][1]}')
            log.append((sid, dim, 'C', 'C', 'D8', 'rule'))
    # Governance
    a = old['gov']
    dn = 'D1' if sid in RUNGS else ('D6' if first else 'D9')
    if tests:
        grade, tot = rule(tests)
        f['gov'], f['gov_why_en'], f['gov_why_zh'] = grade, gov_en, gov_zh
    elif TESTS.search(old['gov_why_en']):
        grade, tot, tests = a, None, ''
    else:
        assert a == 'C', (sid, 'gov needs tests', a)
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
        assert len(f[f'{dim}_why_en'].split()) <= 25, (sid, dim, len(f[f'{dim}_why_en'].split()), f[f'{dim}_why_en'])
        assert len(f[f'{dim}_why_zh']) <= 50, (sid, dim, len(f[f'{dim}_why_zh']), f[f'{dim}_why_zh'])
        assert f[f'{dim}_why_en'] and f[f'{dim}_why_zh'], (sid, dim)
    note_en, note_zh = ' '.join(en_parts), ''.join(zh_parts)
    if old['note_en']: note_en = old['note_en'] + ' ' + note_en
    if old['note_zh']: note_zh = old['note_zh'] + note_zh
    f['note_en'], f['note_zh'] = note_en, note_zh
    d.set_rating(sid, source=src, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    for q in ('dur', 'area', 'pop'):
        assert new[q] == old[q], (sid, q, old[q], new[q])

ch = [x for x in log if x[2] != x[3]]
print(f'{SES}: {len(SCOPE)} rows rewritten; {len(log)} cells re-read or re-worded; {len(ch)} grade changes')
for sid, dim, a, b, dn, kind in ch:
    print(f'  {sid} {dim}: {a} -> {b}  ({dn}, {kind})')
d.save()
