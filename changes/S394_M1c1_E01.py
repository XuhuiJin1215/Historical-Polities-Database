"""S394 — Stage M1c-1: re-grade of ladder era E01 (phases with most of their years before 1000 BCE) under rubric v4.0.

Scope (roadmap Stage M1, M1c; S393 D1-D12; Xuhui, S394: M1c in three sessions, one per ladder era). 158 phases of 71
polities fall in E01. First set, all six dimensions read against the E01 rungs: 75 phases (the rungs, every phase in a
top 30 at a snapshot year, every A or S cell, the label-screen cells). The other 81 phases follow by rule. Not touched:
the two anchor rows P00002-01 (no. 14) and P00005-01 (no. 15), whose lines are fixed in the rubric and are re-fixed with
rubric v4.1 at the end of M1c, and P00043-04 (Early Western Zhou), an E02 rung read with E02.
Every touched row records rubric 4.0 and a note naming the session, the Governance tests and G8.3 result, each changed
or re-worded cell with its decision (D-number) and reason, and the source keys (Xuhui's standing instruction, S379).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S394-M1c1-E01.md):
  D1  The nine E01 rungs besides anchor 14: ladder grades confirmed against sources (Shulgi Mil A->B; Hammurabi Econ and
      Mil A->B; Hatti at Kadesh Cult A->B; Late Shang Tech B->A; Kassite Babylon Mil B->C). Read on the five tests,
      two Governance grades move off the ladder's stored values: Hammurabi A->B (+3), Mycenae B->C (+1) | b: both kept.
  D2  Economy, the A test: A kept for Late Uruk, the Fifth Dynasty, Akkad (2), Ur III (2), the Twelfth Dynasty (2) and
      the Nineteenth Dynasty; Assur 1974-1880, Alashiya and Dilmun A->B (one trade or one resource); four B->C where the
      line was booty, a label or an inherited fact | b: the three trading states kept at A.
  D3  Military, the A test: A kept for Akkad (2), Egypt 1550-1479 and the Nineteenth Dynasty, Hatti 1350-1295 and
      Tiglath-Pileser I; A->B for Yamhad, Shamshi-Adad I, the Old Hittite kingdom, Mitanni, Assyria 1305-1206, Elam
      (Shimashki, Shutrukids); the last Hittite kings and Alashiya 1220-1180 B->C; Kassite Babylon 1216-1155 D->C
      (G4.1) | b: Mitanni and Assyria 1305-1206 kept at A.
  D4  Culture, the A test: A kept for Late Uruk, the Fifth Dynasty, Akkad (2), Ur-Nammu, the Twelfth Dynasty (2), the
      Amarna period, the Nineteenth Dynasty and Neopalatial Knossos; the Thirteenth Dynasty B->C | b: Knossos A->B.
  D5  Technology: Late Uruk S kept (writing credited once, here); B->C where the line was a building, a label or a
      commercial practice (Assur, Dilmun, Gonur, Pylos, Thebes) | b: Late Uruk writing moved to Culture (Tech A, Cult S).
  D6  Governance, first set: every line in the five-test form, grade by G8.3: A->B 4 (Naram-Sin, Ur-Nammu, early Twelfth
      Dynasty, Nineteenth Dynasty; Hammurabi under D1), B->C 11 (Mycenae under D1) | b: grades kept, lines re-worded only.
  D7  Social welfare: B needs a livelihood fact (G9): five B->C | b: kept.
  D8  Wording by rule, grade unchanged: regional yardsticks in stock Technology lines and others re-worded to the world
      frame; A lines name their comparison; label and stock lines replaced by the phase's own fact.
  D9  The rest by rule (81 phases): Governance read on the five tests (B->C 11, D->C 1), C lines marked as such, D8
      re-wordings; other cells kept; rows record rubric 4.0 | b: the rest keep grades and rubric version.
  D10 G4.6: no E01 phase is split (documents only) | D11 versioning and deferrals (documents only).
Run from the repo root:  python changes/S394_M1c1_E01.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S394'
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
 'one': ('rests on one trade, resource or victory: breadth not met (A test, 3).', '仅凭一项贸易、资源或一役：广度未达（A的检验第3项）。'),
 'most': ('graded as it stood for most of its years; the height or the fall came at the end (G4.1).', '按多数年份之状况评定；高峰或败亡在末期（G4.1）。'),
 'lab': ("label or stock line replaced by the phase's own fact (G10).", '以本阶段事实替换标签或套语（G10）。'),
 'g31': ('a building, booty or a commercial practice is credited in its own dimension (G3.1).', '建筑、战利品或商业做法归入所属维度（G3.1）。'),
 'own': ('measured against the world of its years, not its own past (G1).', '以当世世界为参照，不与自身既往相比（G1）。'),
 'row': ('read against the row as written; no fact carries the higher grade.', '依该档原文判读；无事实支持较高等级。'),
 'liv': ('B needs a livelihood fact (G9); none above the ordinary.', '评B须有生计事实（G9）；未见高于一般者。'),
 'rung': ('ladder rung of E01, confirmed against sources.', 'E01阶梯基准，经来源核对。'),
 'src': ('stored fact corrected from the source.', '据来源更正原载事实。'),
 'tests': ('read on the five tests (G8.3).', '依五项检验判读（G8.3）。'),
 'stest': ('S test met: the row, reach across civilisations, a lasting effect; writing is credited once, here (G3.1).',
           'S的检验通过：标准、跨文明之辐射、持久影响；文字仅在此项计一次（G3.1）。'),
}
SOURCES = [
 ('britannica_hammurabi', 'Encyclopaedia Britannica, "Hammurabi" (J. Renger; read through a search extract, S394)',
  'https://www.britannica.com/biography/Hammurabi',
  'For almost twenty years no significant warlike activity; the last fourteen years overshadowed by continuous warfare; Larsa taken in 1763 BCE. Independent source for S394 D1 (Economy and Military B on most of the phase).'),
 ('met_shang_zhou_bronze', 'The Metropolitan Museum of Art, Heilbrunn Timeline of Art History, "Shang and Zhou Dynasties: The Bronze Age of China" (read through a search extract, S394)',
  'https://www.metmuseum.org/toah/hd/shzh/hd_shzh.htm',
  'The piece-mould method was most likely the only one used in China until the end of the Shang; it allowed sharp, intricate designs. Independent source for S394 D1 (Late Shang Technology A).'),
 ('cah_assyria_babylonia_1200_1000', 'D. J. Wiseman, "Assyria and Babylonia, c. 1200-1000 B.C.", Cambridge Ancient History II.2, ch. XXXI (read through a search extract, S394)',
  'https://www.cambridge.org/core/books/cambridge-ancient-history/assyria-and-babylonia-c-12001000-bc/',
  'Tukulti-Ninurta I carried Kashtiliash off in fetters to Ashur and installed governors in Babylonia for seven years (Chronicle P). Independent source for S394 D1 (Kassite Babylon Military C).'),
]
RUNGS = {'P00008-01', 'P00012-02', 'P00022-05', 'P00017-08', 'P00019-04', 'P00020-02', 'P01662-01', 'P02106-01', 'P00026-10'}
SKIP = {'P00002-01', 'P00005-01', 'P00043-04'}
TK = ': the ordinary toolkit of its age.'
TKZ = '，为当世通行技术。'
RULES = {
 ('tech', 'Bronze-casting, irrigation and brick building standard in Mesopotamia.'): ('Bronze-casting, irrigation and brick building' + TK, '青铜铸造、灌溉与砖构' + TKZ),
 ('tech', 'Bronze-casting, irrigation and brick building standard in Sumer.'): ('Bronze-casting, irrigation and brick building' + TK, '青铜铸造、灌溉与砖构' + TKZ),
 ('tech', 'Bronze-working, chariots and fortification standard for the region.'): ('Bronze-working, chariots and fortification' + TK, '青铜冶炼、战车与筑城' + TKZ),
 ('tech', 'Standard Egyptian techniques of the period.'): ('Copper and bronze tools, stone building and basin irrigation' + TK, '铜与青铜工具、石构与漫灌' + TKZ),
 ('tech', 'Iron and bronze working, chariots and fortification standard for the region.'): ('Iron and bronze working, chariots and fortification' + TK, '铁器与青铜冶炼、战车与筑城' + TKZ),
 ('tech', 'Iron working, chariots and walled towns standard for the region.'): ('Iron working, chariots and walled towns' + TK, '铁器、战车与城墙' + TKZ),
 ('tech', 'Ordinary for the region and time.'): ('The ordinary toolkit of its age; no advance recorded.', '当世通行技术；未见创新记录。'),
 ('soc', 'Ordinary for the region and period.'): ('Ordinary for the period.', '同期一般水平。'),
 ('soc', 'Limited evidence; ordinary for the region.'): ('Limited evidence; nothing places it above or below the ordinary.', '证据有限；无从判其高于或低于一般。'),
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
# ---- Egypt
P('P00002-02', '+ + 0 + +',
  'Order and Integration: the valley united without revolt for 150 years; Administration: viziers and the Abusir temple accounts; Succession: nine orderly reigns.',
  '秩序与整合：全河谷一百五十年无叛乱；行政：维齐尔与阿布西尔神庙账簿；更替：九王有序相承。', {
  'econ': ('A', "Still the largest surplus of its age, beside Sumer's city-states and Ebla: royal estates, temple endowments, state trade to Punt and Byblos.",
           '仍为当世最大之剩余，苏美尔诸城邦与埃卜拉不及：王室庄园、神庙田产、赴蓬特与比布鲁斯之官营贸易。', 'D2', 'cmp'),
  'cult': ('A', 'The Pyramid Texts, the oldest large religious corpus, sun temples and relief art: with Sumer one of the two literate centres of its age.',
           '金字塔铭文为最古之大型宗教文献，另有太阳神庙与浮雕艺术：与苏美尔并为当世两大书写文化中心。', 'D4', 'cmp'),
  'tech': ('B', "Stone building, seagoing ships for Byblos and Punt and papyrus records: ahead of the era's ordinary toolkit, below Giza's masonry.",
           '石构建筑、赴比布鲁斯与蓬特之海船及纸草文书：领先当世通行技术，惟石工不及吉萨。', 'D8', 'own'),
  'soc': ('B', 'State granaries and rations for temple and building workers (Abusir papyri); little evidence beyond the Memphite core.',
          '国家粮仓并配给神庙与工程劳力（阿布西尔纸草）；孟菲斯核心区以外证据甚少。', 'D8', 'lab')})
P('P00010-05', '+ + 0 0 0',
  'Order: the valley reunited and at peace after 2055; Administration: vizier and treasury restored at Thebes; the other tests ordinary.',
  '秩序：前2055年后全河谷重归统一而安定；行政：底比斯重设维齐尔与国库；余项一般。', {
  'soc': ('C', 'Order returned after the famines of the divided years; no evidence of provision above the ordinary.',
          '分裂时期饥荒之后秩序恢复；未见高于一般之保障。', 'D7', 'liv')})
P('P00010-06', '+ + 0 + 0',
  'Order and Administration strong: the bureaucracy of Itjtawy and re-surveyed nomes; Succession: co-regencies secured each transfer; Integration ordinary: hereditary nomarchs.',
  '秩序与行政为强：伊塔威之官僚体系与重新勘界之诺姆；更替：共治确保每次传位；整合一般：诺姆长世袭。', {
  'econ': ('A', 'Nubian gold, the Sinai mines and the Byblos trade under state control: the richest economy of its age, with no rival of its size.',
           '努比亚黄金、西奈矿场与比布鲁斯贸易皆由国家掌控：当世最富之经济体，无同等规模之对手。', 'D2', 'cmp'),
  'cult': ('A', "Sinuhe and the wisdom texts made Middle Egyptian the classical language; Byblos' rulers wrote in hieroglyphs: a leading culture beside Babylonia.",
           '《辛努海》与教谕文学使中埃及语成为古典语言；比布鲁斯君主以象形文字书写：与巴比伦尼亚并为领先文化。', 'D4', 'cmp'),
  'tech': ('B', 'Faiyum canal works begun under Senusret II; mining expeditions and brick fortresses in Lower Nubia.',
           '辛努塞尔特二世始修法尤姆水利；遣队采矿，并于下努比亚筑砖构要塞。', 'D8', 'g31')})
P('P00010-07', '+ + 0 + +',
  "Administration and Integration: Senusret III's reform curbed the nomarchs and ran the provinces from the centre; Order: internal peace; Succession: orderly, by co-regency.",
  '行政与整合：辛努塞尔特三世改革裁抑诺姆长，诸省归中央直辖；秩序：境内安定；更替：以共治有序相承。', {
  'econ': ('A', 'The Faiyum reclaimed for farming and Nubian gold secured by the Semna forts: the richest economy of its age, with no rival of its size.',
           '开垦法尤姆为农田，塞姆纳诸要塞保障努比亚黄金：当世最富之经济体，无同等规模之对手。', 'D2', 'cmp'),
  'cult': ('A', "Senusret III's portrait statues and the classical literature copied in schools; Egyptian style at Byblos: a leading culture beside Babylonia.",
           '辛努塞尔特三世之写实雕像与学校传抄之古典文学；比布鲁斯行埃及风格：与巴比伦尼亚并为领先文化。', 'D4', 'cmp')})
P('P00010-08', '0 + 0 - 0',
  "Administration: the viziers' office ran unbroken; Succession weak: some thirty kings in 77 years; Order ordinary.",
  '行政：维齐尔一职相承不断；更替为弱：七十七年间约三十王；秩序一般。', {
  'cult': ('C', 'Middle Kingdom forms in statuary and letters continued with little new work.',
           '雕塑与文学沿袭中王国旧式，少有新作。', 'D4', 'lab'),
  'soc': ('C', 'No famine recorded and the state stores still worked; no evidence of provision above the ordinary.',
          '未见饥荒记录，国家仓储仍运作；未见高于一般之保障。', 'D7', 'liv')})
P('P00022-01', '+ + 0 + 0',
  'Order: the country reunited and at peace; Administration: the vizier and the new viceroy of Kush; Succession: four orderly transfers.',
  '秩序：国家重归统一而安定；行政：维齐尔与新设之库施总督；更替：四次有序传位。', {
  'mil': ('A', 'Drove out the Hyksos, destroyed Kerma and reached the Euphrates under Thutmose I: no army of its age campaigned as far.',
          '驱逐希克索斯，灭凯尔迈，图特摩斯一世兵抵幼发拉底河：当世无他军远征及此。', 'D3', 'cmp'),
  'soc': ('C', 'Order returned and temples were rebuilt after the reunification; no evidence of provision above the ordinary.',
          '统一后秩序恢复、神庙重建；未见高于一般之保障。', 'D7', 'liv')})
P('P00022-05', '+ + 0 + +',
  'Order: internal peace; Administration: two viziers and the Duties of the Vizier; Succession: four orderly transfers; Integration: Kush under a viceroy, Canaan under governors.',
  '秩序：境内安定；行政：两维齐尔与《维齐尔职责》；更替：四次有序传位；整合：库施设总督，迦南置长官。', {
  'econ': ('A', 'Nubian gold, Levantine tribute and the Punt trade; the other great kings wrote to Amenhotep III for gold: the richest state of its age.',
           '努比亚黄金、黎凡特贡赋与蓬特贸易；诸大王致书阿蒙霍特普三世求金：当世最富之国。', 'D1', 'rung'),
  'mil': ('A', "Thutmose III's seventeen campaigns took the Levant to the Euphrates; Nubia held to the Fourth Cataract: the strongest army of its age.",
          '图特摩斯三世十七次远征取黎凡特至幼发拉底河；据努比亚至第四瀑布：当世最强之军。', 'D1', 'rung'),
  'cult': ('A', 'Karnak, Luxor and Deir el-Bahari; Egyptian art and scarabs copied across the Levant and Nubia: the leading cultural centre of its age.',
           '卡纳克、卢克索与代尔巴赫里；埃及艺术与圣甲虫印为黎凡特、努比亚所仿：当世首要之文化中心。', 'D1', 'rung'),
  'tech': ('B', 'Glass-making from about 1500, the Karnak water clock and seagoing ships for the Punt voyage.',
           '约前1500年起制玻璃，卡纳克水钟，以及远航蓬特之海船。', 'D1', 'rung'),
  'soc': ('B', 'State and temple granaries; the Deir el-Medina workmen housed and paid in grain; little evidence for the villages.',
          '国家与神庙粮仓；代尔麦地那工匠有居所并以粮支薪；乡村证据甚少。', 'D1', 'rung')})
P('P00022-06', '0 0 0 0 0',
  "Tests ordinary on balance: temple estates disrupted, then restored; Horemheb's edict against officials' abuses; four transfers without war.",
  '五项大体一般：神庙田产先废后复；霍朗赫布颁令惩治官吏之弊；四次传位未起战事。', {
  'cult': ('A', "Amarna art, the Hymn to the Aten and Tutankhamun's tomb goods; Egyptian style still the model in the Levant: a leading centre beside Babylon.",
           '阿马尔那艺术、《阿吞颂诗》与图坦卡蒙墓葬器物；黎凡特仍以埃及风格为范：与巴比伦并为领先中心。', 'D4', 'cmp'),
  'tech': ('B', 'Glass and faience workshops at Akhetaten; standard talatat blocks sped building.',
           '埃赫塔吞设玻璃与彩陶作坊；规格划一之小石块加快营建。', 'D8', 'g31')})
P('P00022-07', '+ + 0 - +',
  "Order, Administration and Integration strong through Ramesses II's 66 years; Succession weak: Amenmesse's rival kingship split the country after 1203.",
  '拉美西斯二世在位六十六年间秩序、行政、整合皆强；更替为弱：前1203年后阿蒙麦西斯称王，国家分裂。', {
  'econ': ('A', 'Nubian gold, the Delta estates of Pi-Ramesses and grain shipped to famine-struck Hatti: the richest state of its age.',
           '努比亚黄金、培尔-拉美西斯之三角洲田庄，并运粮接济饥荒之赫梯：当世最富之国。', 'D2', 'cmp'),
  'mil': ('A', 'Held Canaan and Nubia, met Hatti as an equal at Kadesh, beat the Libyans and Sea Peoples: with Hatti the strongest power of its age.',
          '据有迦南与努比亚，卡迭石之役与赫梯势均，并击败利比亚人与海上民族：与赫梯并为当世最强。', 'D3', 'cmp'),
  'cult': ('A', "Abu Simbel, the Ramesseum and the Late Egyptian stories; Egyptian style ruled Canaan's art: a leading centre beside Babylon and Shang.",
           '阿布辛贝、拉美西斯祭庙与新埃及语故事；迦南艺术以埃及风格为宗：与巴比伦、商并为领先中心。', 'D4', 'cmp'),
  'tech': ('B', 'Bronze foundries and chariot workshops at Pi-Ramesses; glass and faience industries.',
           '培尔-拉美西斯设青铜铸坊与战车作坊；另有玻璃与彩陶手工业。', 'D8', 'g31')})
# ---- Akkad, Ur III
P('P00003-01', '0 + 0 0 0',
  'Administration: Akkadian governors and royal estates in the conquered cities; Order and Integration ordinary: Sumer rose at each accession and was put down.',
  '行政：于所征服诸城置阿卡德总督与王室田庄；秩序与整合一般：每逢新王即位苏美尔辄叛，旋被平定。', {
  'econ': ('A', "Ships from Meluhha, Magan and Dilmun at Akkad's quay; tribute of Mari, Ebla and Elam: with Egypt the richest state of its age.",
           '麦路哈、马干与迪尔蒙之船泊于阿卡德码头；马里、埃卜拉、埃兰纳贡：与埃及并为当世最富之国。', 'D2', 'cmp'),
  'mil': ('A', "Sargon's standing force of 5,400 campaigned from Elam to the Cedar Forest: no army of its age reached as far.",
          '萨尔贡常备军五千四百人，自埃兰征至雪松林：当世无他军所及如此之远。', 'D3', 'cmp'),
  'cult': ('A', "Akkadian became the written language of the Near East; Enheduanna's hymns: with Egypt the leading literate culture of its age.",
           '阿卡德语成为近东书面语；恩赫杜安娜之颂诗：与埃及并为当世领先之书写文化。', 'D4', 'cmp')})
P('P00003-04', '0 + 0 + 0',
  'Administration: standard accounts, measures and year names across the empire; Succession orderly; Order ordinary: the Great Revolt, then Gutian raids.',
  '行政：全国账簿、度量与年名划一；更替有序；秩序一般：先有大叛乱，后有古提人侵扰。', {
  'econ': ('A', "Standard measures and state accounts across the empire, Magan's copper and the Gulf trade: with Egypt the richest state of its age.",
           '全国度量划一、国家记账，马干之铜与海湾贸易：与埃及并为当世最富之国。', 'D2', 'cmp'),
  'mil': ('A', 'Naram-Sin put down the Great Revolt in nine battles and campaigned from Magan to the Taurus: the strongest army of its age.',
          '纳拉姆辛九战平定大叛乱，并自马干征至陶鲁斯山：当世最强之军。', 'D3', 'cmp'),
  'cult': ('A', 'The Victory Stele and the deified king set models of Mesopotamian art and kingship; with Egypt the leading culture of its age.',
           '胜利石碑与君主神化为美索不达米亚艺术与王权立范；与埃及并为当世领先文化。', 'D4', 'cmp')})
P('P00003-05', '- - 0 - -',
  'Order and Succession weak: four rival kings in three years; Integration weak: the provinces lost to Gutians, Elam and the cities.',
  '秩序与更替为弱：三年间四王并争；整合为弱：诸省失于古提人、埃兰与各城。', {
  'econ': ('D', 'The provinces and their tribute lost and the Gulf trade cut; Akkad shrank to its own district amid famine.',
           '诸省及其贡赋尽失，海湾贸易断绝；阿卡德缩至本城一隅，且逢饥荒。', 'D8', 'lab')})
P('P00008-04', '+ + + 0 0',
  'Order: Sumer and Akkad pacified; Administration: provinces under appointed ensis, weights and measures fixed; Law: the Code of Ur-Nammu.',
  '秩序：苏美尔与阿卡德平定；行政：诸省由任命之恩西治理，度量衡划一；法令：《乌尔纳姆法典》。', {
  'econ': ('A', 'Canals redug, the Magan trade restored and weights fixed by the king: southern Mesopotamia reunited was the richest economy of its age.',
           '重浚运河，恢复马干贸易，国王厘定砝码：重归统一之南美索不达米亚为当世最富之经济体。', 'D2', 'cmp'),
  'cult': ('A', 'The oldest surviving law code, the ziggurat of Ur and a revival of Sumerian letters: the leading literate culture of its age.',
           '现存最古之法典、乌尔塔庙与苏美尔文学之复兴：当世领先之书写文化。', 'D4', 'cmp'),
  'tech': ('B', 'Standard mina weights and measures; canal and brick building organised on a state scale.',
           '划一之米那砝码与量器；运河与砖构工程以国家规模组织。', 'D8', 'g31'),
  'soc': ('B', 'Barley, oil and wool rations for state workers and canals redug; evidence beyond the institutions is thin.',
          '国家劳工配给大麦、油与羊毛，并重浚运河；机构以外证据甚少。', 'D8', 'lab')})
P('P00008-01', '+ + + 0 +',
  "Order: internal peace; Administration: provinces, military governors and uniform accounts; Law: Ur-Nammu's code and court records; Integration: core and periphery taxed in rotation.",
  '秩序：境内安定；行政：诸省、军事总督与划一账簿；法令：法典与庭审记录；整合：核心与边区轮流纳赋。', {
  'econ': ('A', "The bala rotation and Puzrish-Dagan's livestock depot; some 120,000 accounts survive: the most closely managed surplus of its age.",
           '巴拉轮值赋役与普兹瑞什达干牲畜集散中心；存世账目约十二万件：当世管理最严密之剩余。', 'D1', 'rung'),
  'mil': ('B', 'Campaigns nearly every year into the western Zagros, Simurrum destroyed nine times; a defensive wall: hegemony over neighbours, not long-range conquest.',
          '几乎年年出兵扎格罗斯西麓，九毁西穆鲁姆；筑防御长墙：称雄邻近，而非远程征服。', 'D1', 'rung'),
  'cult': ('A', 'Royal hymns and the scribal schools fixed the Sumerian canon copied for centuries: the leading literate culture of its age.',
           '王室颂诗与书吏学校确立苏美尔经典，传抄数百年：当世领先之书写文化。', 'D1', 'rung')},
  srcs=())
P('P00008-02', '+ + + + 0',
  'Order: internal peace; Administration: the provincial accounts continue unbroken; Law: courts recorded; Succession: two orderly transfers.',
  '秩序：境内安定；行政：诸省账目延续不断；法令：庭审有录；更替：两次有序传位。', {
  'econ': ('A', 'The redistributive system at its fullest; the archives of Umma, Girsu and Puzrish-Dagan at their peak: still the richest economy of its age.',
           '再分配体系臻于极盛；温马、吉尔苏与普兹瑞什达干档案最为丰富：仍为当世最富之经济体。', 'D2', 'cmp')})
# ---- Babylonia, Assyria, Syria, Anatolia
P('P00011-01', '0 + + + 0',
  "Administration: Ur III offices and governors kept; Law: Lipit-Ishtar's code; Succession: five orderly reigns.",
  '行政：沿用乌尔第三王朝官制与总督；法令：《里皮特伊什塔法典》；更替：五王有序相承。')
P('P00012-02', '+ + + 0 0',
  "Order: internal peace; Administration: governors answering the king's letters; Law: the code and royal judges; Integration untested: the conquests came after 1763.",
  '秩序：境内安定；行政：总督奉国王书信行事；法令：法典与王室法官；整合未经考验：征服在前1763年后。', {
  'econ': ('B', 'One Mesopotamian kingdom among several until 1763; only then the canals and trade of Sumer and Akkad under one king.',
           '前1763年以前仅为美索不达米亚诸国之一；此后苏美尔与阿卡德之运河与贸易方归一王。', 'D1', 'rung'),
  'mil': ('B', 'No major war for some twenty years; Larsa, Eshnunna and Mari fell only in 1763-1761: hegemony won at the end of the reign.',
          '约二十年无大战；拉尔萨、埃什努那、马里至前1763至前1761年方陷：霸权成于在位末期。', 'D1', 'rung'),
  'cult': ('A', 'The law code and Old Babylonian, the classical form of Akkadian copied from Syria to Elam: the leading literate culture of its age.',
           '法典与古巴比伦语，后者为阿卡德语之古典形式，自叙利亚至埃兰皆传抄：当世领先之书写文化。', 'D1', 'rung'),
  'soc': ('B', 'Debt-cancelling edicts and new canals for the southern cities; evidence beyond the towns is thin.',
          '颁令免债，并为南方诸城开新运河；城镇以外证据甚少。', 'D1', 'rung')},
  srcs=('britannica_hammurabi',))
P('P00013-04', '0 0 0 + +',
  'Succession: three orderly reigns; Integration: vassal kings from the coast to the Euphrates held for generations; the other tests ordinary.',
  '更替：三王有序相承；整合：自海岸至幼发拉底河之附庸诸王数代臣服；余项一般。', {
  'mil': ('B', 'Twenty kings followed Yarim-Lim, more than any rival; troops sent to Babylon: first among peers, no conquest beyond Syria.',
          '追随雅瑞姆利姆者二十王，多于任何对手；曾遣军助巴比伦：同侪之首，未征服叙利亚以外。', 'D3', 'peer')})
P('P00017-04', '0 0 + - 0',
  'Law: the first Hittite law collection; Succession weak: Mursili I murdered and four bloody seizures of the throne after him.',
  '法令：首部赫梯法律汇编；更替为弱：穆尔西里一世遇弑，其后四度血腥夺位。', {
  'mil': ('B', "Hattusili I and Mursili I took Halab and raided Babylon (1595); after Mursili's murder the conquests were lost for two generations.",
          '哈图西里一世与穆尔西里一世取哈拉布、袭巴比伦（前1595年）；穆尔西里遇弑后所得之地尽失两代。', 'D3', 'most')})
P('P00017-05', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): obscure kings and short reigns, treaties in place of wars.',
  '证据有限；五项无从判读（G5）：诸王事迹不详、在位短促，以条约代战争。')
P('P00017-06', '0 + 0 0 0',
  'Administration: written instructions for frontier governors and the Maşat letters; Order and Integration ordinary: the heartland overrun about 1360.',
  '行政：有致边防长官之成文训令与马沙特书信；秩序与整合一般：约前1360年腹地遭蹂躏。')
P('P00017-07', '0 + + 0 +',
  'Administration and Law: archives, revised laws and written treaties; Integration: Syria held through viceroys at Carchemish and Aleppo.',
  '行政与法令：档案、修订之法律与成文条约；整合：以卡赫美什与阿勒颇之副王镇抚叙利亚。', {
  'mil': ('A', "Destroyed Mitanni, took Syria as far as Kadesh from Egypt's sphere and conquered Arzawa: with Egypt the strongest power of its age.",
          '灭米坦尼，夺埃及势力范围内之叙利亚至卡迭石，并征服阿尔扎瓦：与埃及并为当世最强。', 'D3', 'cmp')})
P('P00017-08', '0 + + 0 +',
  'Administration and Law: archives, laws and the 1259 treaty with Egypt; Integration: Syria under Carchemish; Succession ordinary: Urhi-Teshub deposed, the state held.',
  '行政与法令：档案、法律与前1259年对埃及和约；整合：卡赫美什镇叙利亚；更替一般：废君而国不乱。', {
  'mil': ('A', 'Held Kadesh and Amurru against Ramesses II in the largest chariot battle known: the equal of Egypt in arms.',
          '于已知最大之战车会战中拒拉美西斯二世，保有卡迭石与阿穆鲁：军力与埃及相匹。', 'D1', 'rung'),
  'cult': ('B', "Yazılıkaya's reliefs and royal archives in four languages; cuneiform and cults were borrowed: influence within Anatolia and north Syria.",
           '亚泽勒卡亚浮雕与四种语言之王室档案；楔形文字与祭仪皆属借用：影响限于安纳托利亚与北叙利亚。', 'D1', 'rung')})
P('P00017-09', '0 0 0 0 -',
  'Integration weak: Tarhuntassa a rival kingdom and vassals breaking away; the other tests ordinary until the fall.',
  '整合为弱：塔尔浑塔沙自立为敌国，附庸纷纷离叛；余项至亡国前一般。', {
  'mil': ('C', 'Sea victories off Alashiya, but the capital was abandoned and the state fell about 1180.',
          '于阿拉西亚海域获胜，然都城弃守，约前1180年国亡。', 'D3', 'most')})
P('P00020-04', *AUTO)
P('P00020-02', '0 + 0 0 +',
  "Administration: the Nippur governors' archives and kudurru land grants; Integration: all Babylonia one kingdom for generations; Succession ordinary: the 1333 coup.",
  '行政：尼普尔长官档案与界碑赐地；整合：全巴比伦尼亚数代为一国；更替一般：前1333年政变。', {
  'mil': ('C', 'Kurigalzu II owed his throne to Assyria and fought it at Sugagu; Kashtiliash IV was captured by Tukulti-Ninurta I (1225).',
          '库瑞伽尔祖二世赖亚述得位，后与之战于苏伽古；卡什提里亚什四世为亚述王所俘（前1225年）。', 'D1', 'rung'),
  'cult': ('A', 'Babylonian was the diplomatic language from Egypt to Hatti and its literature was put in standard form: a great centre beside Egypt.',
           '巴比伦语为自埃及至赫梯之外交语言，其文学亦定为标准本：与埃及并为大中心。', 'D1', 'rung')},
  srcs=('cah_assyria_babylonia_1200_1000',))
P('P00020-03', '0 0 0 0 0',
  "Tests ordinary on balance: the dynasty restored after the Assyrian occupation ruled through governors until Elam's conquest.",
  '五项大体一般：亚述占领结束后王朝复立，以总督治国，直至埃兰征服。', {
  'mil': ('C', 'Adad-shuma-usur threw off Assyria and defeated its king; Babylon fell to Elam only in the last years (1158-1155).',
          '阿达德舒马乌粟尔摆脱亚述并败其王；巴比伦至末年（前1158至前1155年）方陷于埃兰。', 'D3', 'most')},
  srcs=('cah_assyria_babylonia_1200_1000',))
P('P00023-02', '0 0 0 0 +',
  'Integration: vassal kings from Alalakh to Arrapha held for a century; the other tests unread: no archive of its own survives.',
  '整合：自阿拉拉赫至阿拉法之附庸诸王臣服百年；余项无从判读：本国档案无存。', {
  'mil': ('B', 'Overlord from Alalakh to Arrapha and sacked Assur, but Thutmose III beat its allies at Megiddo and crossed the Euphrates.',
          '称霸自阿拉拉赫至阿拉法，并洗劫阿舒尔；然图特摩斯三世于美吉多败其盟军，且渡幼发拉底河。', 'D3', 'peer')})
P('P00024-01', *AUTO)
P('P00026-09', *AUTO, cells={
  'econ': ('C', 'Limited evidence; a small city-state that walled in a new quarter; farming and local trade.',
           '证据有限；小城邦，筑墙围入新城区；以农耕与地方贸易为生。', 'D2', 'lab')})
P('P00026-10', '0 0 0 0 0',
  "Tests ordinary on balance: its own kings and border treaties with Babylon under Mitanni's overlordship.",
  '五项大体一般：于米坦尼宗主权下自有其王，并与巴比伦订界约。')
P('P00026-12', '+ + 0 + 0',
  'Order: internal peace; Administration: provinces under governors, the Dur-Katlimmu archive; Succession: three long reigns from father to son.',
  '秩序：境内安定；行政：诸省置总督，有杜尔卡特利姆档案；更替：三王久在位，父子相承。', {
  'econ': ('B', 'State farms worked by deportees in the Khabur provinces; tin and textile trade; tribute of Hanigalbat.',
           '哈布尔诸省以徙民耕作国有农庄；锡与织物贸易；哈尼加尔巴特纳贡。', 'D8', 'g31'),
  'mil': ('B', 'Conquered Hanigalbat step by step; the height came late: Nihriya won against Hatti (c. 1237) and Babylon taken (1225).',
          '逐步征服哈尼加尔巴特；高峰在后：尼赫里亚胜赫梯（约前1237年），取巴比伦（前1225年）。', 'D3', 'most')})
P('P00026-13', '0 0 0 - 0',
  "Succession weak: Tukulti-Ninurta I murdered and three seizures of the throne; steadier under Ashur-dan I's 46 years.",
  '更替为弱：图库尔提尼努尔塔一世遇弑，其后三度夺位；阿舒尔丹一世在位四十六年间渐稳。')
P('P00026-14', '0 + + + 0',
  'Administration: provincial governors and eponym lists; Law: the palace decrees and law tablets compiled; Succession: two orderly transfers.',
  '行政：诸省总督与名年官表；法令：编定宫廷敕令与法律泥板；更替：两次有序传位。', {
  'econ': ('C', 'An agrarian core with tribute and booty from the campaigns; famine and Aramaean inroads in the 1080s.',
           '以农业核心区为本，另有征战所得贡赋与战利品；前1080年代遭饥荒与阿拉米人侵入。', 'D2', 'g31'),
  'mil': ('A', 'Tiglath-Pileser I marched to Lake Van, the Mediterranean and Babylon, crossing the Euphrates 28 times: no army of its age matched it.',
          '提格拉特帕拉沙尔一世兵至凡湖、地中海与巴比伦，二十八渡幼发拉底河：当世无军可匹。', 'D3', 'cmp')})
P('P01827-01', '+ + 0 0 0',
  'Order and Administration strong: two sons as viceroys directed by letter, troops counted by census; Integration ordinary: it fell apart at his death.',
  '秩序与行政为强：二子为副王，以书信节制，兵员按籍点校；整合一般：其死后国即瓦解。', {
  'mil': ('B', 'Took Assur, Mari and Arrapha and raised armies of tens of thousands, but Yamhad and Eshnunna stood: first among rival kings.',
          '取阿舒尔、马里与阿拉法，兴兵数万，然延哈德与埃什努那屹立：诸王并争中居首。', 'D3', 'peer')})
P('P01834-01', '0 0 0 0 +',
  'Integration: Hazor and Amurru followed Qatna as vassals; the other tests ordinary or unread.',
  '整合：夏琐与阿穆鲁臣属卡特纳；余项一般或无从判读。')
P('P01835-01', '0 0 0 0 0',
  'Tests ordinary on balance: kings known from parity treaties with Hatti; no disorder recorded.',
  '五项大体一般：诸王见于与赫梯之对等条约；未见失序记录。')
# ---- Sumer and neighbours
P('P01809-02', *AUTO)
P('P01812-02', *AUTO, cells={
  'econ': ('C', "The Gulf trade continued on a thinner record than under the Royal Cemetery kings; Mesannepada's lapis bead reached Mari.",
           '海湾贸易延续，然记录少于王陵诸王之时；麦桑尼帕达之青金石珠远至马里。', 'D2', 'own')})
P('P01813-02', '0 + 0 + 0',
  "Administration: Girsu's temple estates and accounts; Succession: five rulers of one house in order; the other tests ordinary.",
  '行政：吉尔苏神庙田产与账目；更替：一家五君有序相承；余项一般。')
P('P01815-01', *AUTO)
P('P01816-01', *AUTO)
P('P01817-01', *AUTO)
P('P01818-03', *AUTO)
P('P01820-01', *AUTO)
P('P01822-01', '0 + 0 0 0',
  'Administration: accounts, sealings and standard ration bowls; no ruler or event is recorded, so the other tests are unread.',
  '行政：账目、封泥与规格划一之配给碗；君主与事件皆无记录，余项无从判读。', {
  'econ': ('A', 'The largest city of its age (some 250 ha) with colonies and trade from Susa to Anatolia: no economy of its time matched it.',
           '当世最大之城（约二百五十公顷），殖民点与贸易自苏萨达安纳托利亚：当时无经济体可匹。', 'D2', 'cmp'),
  'cult': ('A', 'Monumental temples, cone mosaics and cylinder-seal art copied from Susa to Egypt: the one great centre of its age.',
           '大型神庙、锥饰镶嵌与滚筒印章艺术，自苏萨至埃及皆仿：当世唯一之大中心。', 'D4', 'cmp'),
  'tech': ('S', 'Proto-cuneiform bookkeeping, the first writing, spread across the Near East and was used for 3,000 years; the fast wheel and cylinder seal.',
           '原始楔形文字记账为最早之文字，传遍近东，沿用三千年；另有快轮与滚筒印章。', 'D5', 'stest')})
P('P01824-01', *AUTO)
P('P01824-03', '0 0 + + 0',
  'Law: the Laws of Eshnunna with fixed prices and penalties; Succession: father to son; the other tests ordinary.',
  '法令：《埃什努那法典》定物价与罚则；更替：父子相承；余项一般。', {
  'soc': ('C', 'Prices for barley and oil fixed in the laws; no evidence of livelihoods above the ordinary.',
          '法典定大麦与油之价；未见生计高于一般之证据。', 'D7', 'liv')})
P('P01826-01', *AUTO)
P('P01826-02', '0 + + + 0',
  "Administration: City Hall and yearly eponyms; Law: the City's verdicts and written statutes; Succession: three orderly reigns.",
  '行政：市政厅与逐年名年官；法令：城邦判决与成文规章；更替：三王有序相承。', {
  'econ': ('B', 'The Kanesh trade in tin and textiles ran on merchant houses, credit and joint-stock funds: a commercial innovation in one small city.',
           '卡内什之锡与织物贸易赖商家、信贷与合股基金运作：一小城之商业创新。', 'D2', 'one'),
  'tech': ('C', 'Clay-tablet accounts and donkey caravans' + TK,
           '泥板账目与驴队商旅' + TKZ, 'D5', 'g31'),
  'soc': ('B', 'Merchants and their wives wrote their own letters: literacy beyond the scribes; evidence for the poor is thin.',
          '商人及其妻皆亲笔作书：识字不限于书吏；贫者之证据甚少。', 'D8', 'lab')})
P('P01826-03', '0 + + 0 0',
  "Administration: City Hall and eponyms continued; Law: the City's verdicts; the other tests ordinary.",
  '行政：市政厅与名年官延续；法令：城邦判决；余项一般。', {
  'econ': ('B', 'The Kanesh trade ran at full scale until the colony burned (c. 1835), then resumed on a smaller footing.',
           '卡内什贸易全盛至商站焚毁（约前1835年），其后以较小规模恢复。', 'D8', 'lab'),
  'soc': ('B', 'Merchant families still wrote their own letters and contracts until the colony burned (c. 1835).',
          '至商站焚毁（约前1835年）前，商人家族仍亲笔书写信函与契约。', 'D8', 'lab')})
P('P01828-02', '0 + 0 0 0',
  'Administration: a palace archive of some 450 tablets on the management of resources; the other tests unread.',
  '行政：宫廷档案约四百五十件，记物资管理；余项无从判读。')
P('P01829-01', *AUTO, cells={
  'mil': ('B', "Under Ur's pressure for decades; then Kindattu sacked Ur (2004) and carried off its king: one great victory.",
          '受乌尔压制数十年；其后金达图破乌尔（前2004年），虏其王而去：仅此一大胜。', 'D3', 'one')})
P('P01829-04', *AUTO)
P('P01830-03', *AUTO)
P('P01830-04', '0 0 0 + 0',
  'Succession: father, son and brother in order; the other tests ordinary: Babylonia was held only briefly through a governor.',
  '更替：父、子、弟依次相承；余项一般：仅短暂以总督据有巴比伦尼亚。', {
  'econ': ('C', "Susiana's farms and highland trade; the booty of Babylonia was a windfall, not a lasting revenue.",
           '苏西亚纳之农田与高地贸易；巴比伦尼亚之战利品乃一时横财，非长久岁入。', 'D2', 'g31'),
  'mil': ('B', 'Conquered Babylonia and ended the Kassites (1155), raided to the Diyala; then beaten by Nebuchadnezzar I: hegemony over its neighbours.',
          '征服巴比伦尼亚、灭加喜特（前1155年），兵掠迪亚拉；后为尼布甲尼撒一世所败：称雄邻近。', 'D3', 'peer')})
P('P01836-01', *AUTO, cells={
  'econ': ('B', 'Copper for the eastern Mediterranean, hundreds of talents sent to Egypt: rich on a single resource.',
           '供铜于东地中海，输埃及者数百塔兰特：富于单一资源。', 'D2', 'one'),
  'tech': ('B', 'Copper smelted in bulk and cast in standard oxhide ingots shipped across the Mediterranean.',
           '大量炼铜，铸为规格划一之牛皮形铜锭，运销地中海各地。', 'D8', 'lab')})
P('P01836-02', *AUTO, cells={
  'mil': ('C', 'Its ships met the Hittite fleet and lost; the king had earlier been seized by Tudhaliya IV.',
          '其船队与赫梯水师交战而败；此前其王已为图达里亚四世所擒。', 'D3', 'src'),
  'tech': ('B', 'Copper smelting and oxhide ingots continued; bronze workshops at Enkomi.',
           '炼铜与牛皮形铜锭延续；恩科米设青铜作坊。', 'D8', 'lab')})
P('P01873-01', *AUTO, cells={
  'econ': ('B', 'Entrepot of the Gulf between Mesopotamia, Magan and Meluhha, with its own weights and seals: rich on one trade.',
           '海湾转口港，介于美索不达米亚、马干与麦路哈之间，自有砝码与印章：富于一项贸易。', 'D2', 'one'),
  'tech': ('C', 'Stone-built temple and tombs, spring-fed date gardens' + TK,
           '石构神庙与陵墓、泉水灌溉之椰枣园' + TKZ, 'D5', 'g31')})
# ---- East, South and Central Asia
P('P00009-01', *AUTO)
P('P00019-01', '0 0 0 0 0',
  'Tests ordinary by default: no administrative writing survives; rule ran through royal lineages and allied centres.',
  '五项默认一般：无行政文书存世；统治赖王族宗支与同盟据点。')
P('P00019-04', '+ 0 0 + 0',
  'Order: the Anyang core at peace for 250 years; Succession: nine kings by a known rule; Administration ordinary: officials known from oracle bones only.',
  '秩序：安阳核心区二百五十年安定；更替：九王依成规相承；行政一般：职官仅见于甲骨。', {
  'cult': ('A', 'The oracle-bone script, ancestor of the writing used across East Asia, and the ritual bronze art: a great centre beside Egypt and Babylon.',
           '甲骨文为东亚通行文字之祖，另有青铜礼器艺术：与埃及、巴比伦并为大中心。', 'D1', 'rung'),
  'tech': ('A', 'Piece-mould casting in sections, unmatched anywhere: the 833 kg Houmuwu ding is the heaviest bronze of the ancient world; chariots from about 1200.',
           '分范合铸之法举世无匹：后母戊鼎重八百三十三公斤，为古代世界最重之青铜器；约前1200年起有战车。', 'D1', 'rung')},
  srcs=('met_shang_zhou_bronze',))
P('P01442-01', '0 + 0 0 0',
  'Administration: labour raised for a 290-ha walled city and eleven dams; the other tests cannot be read without texts.',
  '行政：征发劳力筑二百九十公顷之城与十一座水坝；无文字，余项无从判读。', {
  'mil': ('C', 'Limited evidence; jade axes in elite graves, no campaigns known.',
          '证据有限；贵族墓出玉钺，未见征战。', 'D8', 'reg'),
  'soc': ('C', 'Limited evidence; no sign of famine or of provision beyond the elite.',
          '证据有限；未见饥荒，亦未见惠及贵族以外之保障。', 'D8', 'reg')})
P('P01443-01', '0 0 0 0 0',
  'Tests ordinary or unread: a ranked society with a walled elite precinct, overthrown by violence at its end.',
  '五项一般或无从判读：等级分明之社会，有城垣围护之贵族区，末期毁于暴力。', {
  'econ': ('C', 'Limited evidence; millet farming with craft quarters inside the walls.',
           '证据有限；以粟作农业为本，城内有手工业区。', 'D8', 'reg'),
  'mil': ('C', 'Limited evidence; a walled town, sacked at its end.',
          '证据有限；有城垣之聚落，末期遭毁。', 'D8', 'reg'),
  'soc': ('C', 'Limited evidence; rich and poor graves sharply divided.',
          '证据有限；墓葬贫富悬殊。', 'D8', 'reg')})
P('P01662-01', '0 + 0 0 0',
  'Administration: standard weights, sealings and maintained drains; no palace or named ruler; the other tests unread.',
  '行政：砝码划一、封泥与维护良好之排水系统；无宫殿，君主无名；余项无从判读。')
P('P01663-01', '0 + 0 0 0',
  'Administration: standard weights and sealings, walled craft quarters; no palace or named ruler; the other tests unread.',
  '行政：砝码划一、封泥与有墙之手工业区；无宫殿，君主无名；余项无从判读。')
P('P01664-01', '0 + 0 0 0',
  'Administration: reservoirs and walls built and kept to one plan; no palace or named ruler; the other tests unread.',
  '行政：蓄水池与城墙依统一规划修筑维护；无宫殿，君主无名；余项无从判读。')
P('P01665-01', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): seals and standard weights; no palace or named ruler.',
  '证据有限；五项无从判读（G5）：有印章与标准砝码；无宫殿，君主无名。', {
  'econ': ('C', 'A trade centre with bead-making and standard chert weights; modest surplus.',
           '贸易中心，有珠饰制作与标准燧石砝码；剩余有限。', 'D8', 'reg')})
P('P01772-01', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): sealings show administration; no ruler named.',
  '证据有限；五项无从判读（G5）：封泥可见行政运作；君主无名。', {
  'tech': ('C', 'Bronze casting, stamp seals and oasis irrigation' + TK,
           '青铜铸造、平印与绿洲灌溉' + TKZ, 'D5', 'row'),
  'soc': ('C', 'Limited evidence; an oasis centre with a rich necropolis; nothing above or below the ordinary.',
          '证据有限；绿洲中心，有富厚之墓地；无从判其高于或低于一般。', 'D8', 'reg')})
# ---- Aegean, Nubia
P('P02105-01', '0 + 0 0 +',
  'Administration: assessed taxes and sixteen districts in the Linear B archive; Integration: two provinces under governors and deputies.',
  '行政：线形文字B档案载定额赋税与十六区；整合：两省各置长官与副官。', {
  'tech': ('C', 'Linear B accounts, tholos tombs and palace workshops' + TK,
           '线形文字B账目、圆顶墓与宫廷作坊' + TKZ, 'D5', 'g31')})
P('P02106-01', '0 + 0 0 0',
  'Administration: a palace with Linear B records; no archive of its districts survives; the other tests unread.',
  '行政：宫殿有线形文字B记录；辖区档案无存；余项无从判读。')
P('P02107-01', '0 + 0 0 +',
  "Administration: the Kadmeion's Linear B archive; Integration: tablets name places in Boeotia and Euboea under the palace.",
  '行政：卡德米亚之线形文字B档案；整合：泥板载维奥蒂亚与优卑亚诸地属宫殿管辖。', {
  'tech': ('C', 'Palace workshops for ivory, gold and lapis lazuli' + TK,
           '宫廷象牙、黄金与青金石作坊' + TKZ, 'D5', 'g31')})
P('P02108-01', '0 + 0 0 0',
  'Administration: Linear A accounts and sealings in the palace and villas; rulers and events unknown, so the other tests are unread.',
  '行政：宫殿与别墅有线形文字A账目与封泥；君主与事件不详，余项无从判读。', {
  'cult': ('A', 'Minoan fresco painters worked at Avaris, Kabri and Alalakh; the Mycenaeans took over its art and script: a leading centre of its age.',
           '米诺斯壁画师作画于阿瓦利斯、卡布里与阿拉拉赫；迈锡尼人承其艺术与文字：当世领先中心。', 'D4', 'cmp')})
P('P02226-01', *AUTO)
P('P02226-03', '0 0 0 0 +',
  'Integration: Egyptian officials at Buhen served the ruler of Kush for a century; the other tests unread without texts.',
  '整合：布亨之埃及官员事库施君主达百年；无文字，余项无从判读。')

# ================================================================ THE REST, BY RULE (Governance cells other than C)
Q('P00001-01', '0 + 0 0 +',
  'Administration: treasury, seal-bearers and the biennial royal tour; Integration: the valley and Delta held united for two centuries.',
  '行政：国库、掌印官与两年一度之王巡；整合：河谷与三角洲统一达两百年。')
Q('P00002-04', '0 + 0 0 0',
  "Administration: Weni's commissions and the governor of Upper Egypt; Succession ordinary: Teti's murder and a harem plot; nomarchs rising.",
  '行政：乌尼奉使与上埃及长官；更替一般：特提遇弑并有后宫阴谋；诺姆长势起。', {
  'soc': ('C', 'No famine recorded before Pepi II; no evidence of provision above the ordinary.',
          '佩皮二世以前未见饥荒；未见高于一般之保障。', 'D7', 'liv')})
Q('P00004-01', '- - 0 - -',
  'Order and Integration weak: the cities kept their own rulers; Succession weak: twenty-one kings in some ninety years; little administration.',
  '秩序与整合为弱：各城自有其君；更替为弱：约九十年间二十一王；行政几无。')
Q('P00012-04', '- + + 0 -',
  'Administration and Law kept in the north; Order and Integration weak: the southern revolt of 1742-1736 and the loss of the Sealand.',
  '北方行政与法令尚存；秩序与整合为弱：前1742至前1736年南方叛乱，海地丧失。')
Q('P00013-05', '0 0 0 + 0',
  'Succession: four reigns in order; Integration ordinary: Alalakh drifted away; the other tests unread.',
  '更替：四王有序相承；整合一般：阿拉拉赫渐离；余项无从判读。')
Q('P00014-01', '0 0 0 - 0',
  'Limited evidence; Succession weak: some fifty very short reigns in the Turin list; no disorder is otherwise recorded.',
  '证据有限；更替为弱：都灵王表载约五十王在位极短；此外未见失序记录。')
Q('P00020-05', '0 + 0 0 +',
  'Administration: provinces under governors, land grants on kudurrus; Integration: the Sealand conquered and Babylonia made one kingdom.',
  '行政：诸省置总督，界碑记赐地；整合：征服海地，巴比伦尼亚合为一国。')
Q('P00023-03', '- 0 0 - -',
  'Order and Succession weak: a king murdered and rival kings; Integration weak: Syria and the east lost before the fall.',
  '秩序与更替为弱：国王遇弑，诸王并立；整合为弱：亡国前叙利亚与东部尽失。')
Q('P00024-02', '0 0 0 0 0',
  'Tests ordinary or unread: Tarhuntaradu led the Arzawa lands and wrote to Egypt; no archive of its own survives.',
  '五项一般或无从判读：塔尔浑塔拉杜统领阿尔扎瓦诸地，并致书埃及；本国档案无存。')
Q('P00026-07', '- 0 0 - 0',
  'Order and Succession weak: seven usurpers seized the throne within a few years.',
  '秩序与更替为弱：数年间七人篡位。')
Q('P00026-11', '0 + 0 + 0',
  'Administration: eponym officials and the first provinces; Succession: three reigns from father to son.',
  '行政：名年官与初设之行省；更替：三王父子相承。')
Q('P01813-03', '0 + + - 0',
  "Administration: the Girsu archive; Law: Urukagina's reforms; Succession weak: Lugalanda deposed; the city then fell to Lugalzagesi.",
  '行政：吉尔苏档案；法令：乌鲁卡基那改革；更替为弱：卢伽尔安达被废；其城后陷于卢伽尔扎吉西。')
Q('P01814-02', '+ + 0 + 0',
  "Order: Lagash at peace beside the Gutians; Administration: labour and imports organised for the temples; Succession: Gudea's house in order.",
  '秩序：拉伽什与古提人相安；行政：为神庙组织劳力与输入；更替：古地亚一家有序相承。')
Q('P01819-01', '0 + 0 + +',
  'Administration: a vizier, the palace archive and some 11,700 dependants; Succession: three reigns in order; Integration: treaty-bound client towns.',
  '行政：维齐尔、宫廷档案与约一万一千七百名属员；更替：三王有序相承；整合：以条约约束附庸城镇。')
Q('P01823-03', '+ + 0 0 0',
  "Order: thirty years' peace in the south; Administration: crown land and canals run by royal officials.",
  '秩序：南方三十年安定；行政：王室官员管理王田与运河。')
Q('P01825-02', '0 + 0 0 0',
  'Administration: district governors, census and the palace archive of 20,000 tablets; Order ordinary: the Yaminite revolt put down.',
  '行政：区域长官、户口点校与宫廷档案两万件；秩序一般：亚米尼特人叛乱被平定。')
Q('P01829-02', '0 0 0 + +',
  "Succession: the sukkalmah's co-rulers took office in turn; Integration: Susa and the highlands held together for two centuries.",
  '更替：苏卡尔马赫之共治者依次继位；整合：苏萨与高地合治两百年。')
Q('P01829-03', '0 0 0 + +',
  'Succession and Integration as before: sukkalmah and sukkals governed lowland and highland together and took office in turn.',
  '更替与整合如前：苏卡尔马赫与诸苏卡尔合治低地与高地，并依次继位。')
Q('P01832-01', '0 0 0 0 0',
  "Limited evidence; no test can be read (G5): a 'great ruler' in the Kanesh texts.",
  '证据有限；五项无从判读（G5）：卡内什文书称其君为“大君”。')
Q('P01833-01', '0 0 0 0 0',
  "Tests ordinary or unread: Anitta's conquests are known from one text; nothing shows how he governed.",
  '五项一般或无从判读：阿尼塔之征服仅见于一篇文献；其如何治理无从得知。')
Q('P01837-02', '0 + 0 0 0',
  'Administration: provincial governors and land grants on kudurrus; the other tests ordinary.',
  '行政：诸省总督与界碑赐地；余项一般。')
Q('P01854-01', '0 0 0 0 0',
  "Limited evidence; no test can be read (G5): a continuous royal line; Melid's lords at first dependent, then kings themselves.",
  '证据有限；五项无从判读（G5）：王统相承不断；马拉提亚之君初为附庸，后自称王。')
Q('P02109-01', '0 + 0 0 +',
  'Administration: the largest Linear B archive, some 100,000 sheep recorded; Integration: places across central and western Crete under the palace.',
  '行政：最大之线形文字B档案，载羊约十万只；整合：克里特中西部诸地属宫殿管辖。')
Q('P02226-02', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): a royal town with large tumuli; no text shows how it governed.',
  '证据有限；五项无从判读（G5）：王城有大型坟丘；无文字可见其治理。')

# ================================================================ APPLY
for sid, cit, url, note in SOURCES:
    d.add_source(sid, cit, url, TODAY, note)


def rule(tests):
    t = tests.split(); tot = sum({'+': 1, '0': 0, '-': -1}[c] for c in t); weak = t.count('-')
    if tot >= 4 and weak == 0: return 'A', tot
    if tot >= 2 and t[0] != '-': return 'B', tot
    if t[0] == '-' and tot <= -2: return 'D', tot
    return 'C', tot


# E01 = phases with most of their years before 1000 BCE (mid-year below -1000; no open phase qualifies)
E01 = sorted(p['phase_id'] for p in d.t['phases'] if p['end'] and (int(p['start']) + int(p['end'])) / 2 < -1000)
assert len(E01) == 158, len(E01)
assert not (set(FIRST) & set(REST)) and not ((set(FIRST) | set(REST)) & SKIP)
assert (set(FIRST) | set(REST) | SKIP) <= set(E01), sorted((set(FIRST) | set(REST) | SKIP) - set(E01))
ratings = {r['scope_id']: dict(r) for r in d.t['ratings']}
log = []
for sid in sorted(E01):
    if sid in SKIP:
        continue
    first = sid in FIRST
    tests, gov_en, gov_zh, cells, srcs = FIRST[sid] if first else REST.get(sid, ('', '', '', {}, ()))
    old = ratings[sid]
    f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    en_parts = [f'{SES} M1c-1 (rubric {RUBRIC}): ' + ('first set, all six dimensions read against the E01 rungs.' if first else
                'read by rule (no A or S, outside the top 30, no label fault): Governance on the five tests, wording to the world frame; other cells kept.')]
    zh_parts = [f'{SES} M1c-1（评分标准{RUBRIC}）：' + ('第一组，六项维度均对照E01阶梯判读。' if first else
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
        if o_en.startswith('Limited evidence; '):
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
print(f'{SES}: {len(E01) - len(SKIP)} rows rewritten; {len(log)} cells re-read or re-worded; {len(ch)} grade changes')
for sid, dim, a, b, dn, kind in ch:
    print(f'  {sid} {dim}: {a} -> {b}  ({dn}, {kind})')
d.save()
