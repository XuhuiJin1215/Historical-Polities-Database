"""S398 — Stage M1c-3b: re-grade of the second half of ladder era E03 (phases with their mid-year from 220 up to,
not including, 500 CE) under rubric v4.0.

Scope (roadmap Stage M1, M1c; S393 D1-D12; S394; S397 D0 a: E03 in two sessions split at the mid-year 220 CE).
237 phases of E03 have their mid-year from 220 up to, not including, 500. One of them is a rubric anchor whose lines
are fixed in the rubric and are re-fixed with v4.1 at the M1c close (no. 16 P00152-07 Christian Aksum to Kaleb): it is
not touched here. So 236 rows.
First set, all six dimensions read against the E03 rungs: 87 phases (the four rungs of this half besides the anchor,
every phase in a top 30 at a snapshot year, every A or S cell, the label-screen cells). The other 149 follow by rule.
Every touched row records rubric 4.0 and a note naming the session, the Governance tests and G8.3 result, each changed
or re-worded cell with its decision (D-number) and reason, and the source keys (Xuhui's standing instruction, S379).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S398-M1c3b-E03b.md):
  D1  The four rungs of this half, against sources. The Sasanians under Shapur II and the Guptas under Chandragupta II
      (Social welfare A->B) on the ladder's grades; Goguryeo from 427 Military A->B as the ladder, and Technology B->C
      (an open rung: armoured cavalry and mountain fortresses are Military, G3.1); Teotihuacan on the ladder's grades
      (Economy and Culture A->B, Technology A->C) | b: Goguryeo Technology kept at B as the ladder has it.
  D2  Economy, the A test: A kept for the Sasanians (224-270, 309-379, 379-457), the Guptas (375-415, 415-455), Rome
      324-364 and Byzantium (395-457, 457-518); A->B for the Sasanians 270-309, Samudragupta, the Jin Taikang years,
      Northern Wei 471-494, Aksum 270-340, Zenobia, Gaiseric and Teotihuacan; Rome 284-305 B->A (the stored B measured
      Rome against its own earlier years, which G1 forbids) | b: the Taikang years kept at A, Rome 284-305 kept at B.
  D3  Military, the A test: A kept for Rome (274-284, 284-305, 324-364), the Sasanians (224-270, 309-379), the Guptas
      (330-375, 375-415), Attila, Gaiseric, the Hephthalites and Northern Wei under Taiwu; A->B for Himyar (2),
      Goguryeo (2), Tikal, Wei 249-266, Jin 266-280, Han-Zhao, Shi Le, Former Qin (2), Northern Wei 386-398, the
      Vandals in 429-439, Clovis, Harishena and Palmyra (2) | b: Former Qin 370-383 and Odaenathus kept at A.
  D4  Culture, the A test (and Iberia 284-363 B->C: a conversion without a work of the phase): A kept for Rome (324-364, 379-395), Byzantium 395-457, the Sasanians (224-270, 309-379),
      the Guptas (375-415, 415-455, 455-500) and Eastern Jin (347-373, 383-404, 404-420); A->B for Aksum 270-340, the
      Sasanians 379-457, Samudragupta, the Vakatakas (2), the Kadambas, the Ikshvakus, Later Qin, Northern Wei (2),
      Armenia 387-415 and Teotihuacan; B->C for stock lines without a fact of the phase
      | b: Ajanta (Harishena) and Kumarajiva's bureau (Later Qin) kept at A.
  D5  Technology: A kept for the Guptas 375-415 (rung); A->B for the Guptas 455-500 (Aryabhata: science at the end of
      the phase) and Byzantium 395-457 (one work); A->C for Teotihuacan (rung); B->C where the line is a military arm, a
      monument, a stock line or a received technique | b: Byzantium 395-457 kept at A.
  D6  Governance, first set: every line in the five-test form, grade by G8.3 | b: grades kept, lines re-worded only.
  D7  Social welfare: the Guptas 375-415 A->B (rung: one traveller's report) and 415-455 A->B; B needs a livelihood
      fact of most of the phase; D needs chronic famine, deaths of about a tenth or bondage of a large part | b: kept.
  D8  Wording by rule, grade unchanged: regional yardsticks re-worded to the world frame (the S397 pattern, widened for
      this half); A lines name their comparison; label and stock lines replaced by the phase's own fact.
  D9  The rest by rule (149 phases): Governance read on the five tests where it was not C, C lines marked as such, D8
      re-wordings; other cells kept; rows record rubric 4.0 | b: the rest keep grades and rubric version.
  D10 G4.6: no phase of this half is split here (documents only); Teotihuacan's 650 years go to the M1c close.
  D11 versioning and deferrals (documents only).
Run from the repo root:  python changes/S398_M1c3b_E03b.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S398'
PART = 'M1c-3b'
RUBRIC = '4.0'
TODAY = '2026-12-03'
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
DN = {'econ': ('Econ', '经济'), 'mil': ('Mil', '军事'), 'cult': ('Cult', '文化'), 'tech': ('Tech', '科技'),
      'gov': ('Gov', '治理'), 'soc': ('Soc', '民生')}
ZT = {'O': '秩', 'A': '行', 'L': '法', 'S': '更', 'I': '整'}
TESTS = re.compile(r'Order|Administration|Succession|Integration|Law:|[Tt]ests|no test|in name only')

# ---------------------------------------------------------------- reasons
RS = {
 'cmp': ('A test met; the line names the comparison (G7).', 'A的检验通过；理由写明比较对象（G7）。'),
 'reg': ('regional yardstick re-worded to the world frame (G1).', '区域标尺改写为世界参照（G1）。'),
 'peer': ('first among its neighbours or one of several rivals, not level with the leaders of its years (A test, 2).',
          '称雄邻近或与数强并立，未及当世领先者（A的检验第2项）。'),
 'one': ('rests on one trade, resource, reign, court, scholar, text or monument group: breadth not met (A test, 3).',
         '仅凭一项贸易、资源、一朝、一廷、一位学者、一部文献或一组建筑：广度未达（A的检验第3项）。'),
 'most': ('graded as it stood for most of its years; the height came briefly or at the end (G4.1).',
          '按多数年份之状况评定；高峰短暂或在末期（G4.1）。'),
 'g42': ('an achievement is credited to the phase in which it was made, not to a later or earlier one (G4.2).',
         '成就计入其完成之阶段，不计入前后阶段（G4.2）。'),
 'lab': ("label or stock line replaced by the phase's own fact (G10).", '以本阶段事实替换标签或套语（G10）。'),
 'g31': ('one fact, one dimension: a building, conquest, military arm, institution or scholar is credited where it belongs (G3.1).',
         '一事一维：建筑、征服、兵种、制度或学者各归其所属维度（G3.1）。'),
 'sci': ('science without a lasting economic or military edge is the Technology B row, not A (§4.4).',
         '科学成就而无持久之经济或军事优势者，属科技B档，非A（§4.4）。'),
 'adopt': ('a technique received from elsewhere and in ordinary use is C; B needs early mastery or an improvement of its own (§4.4).',
           '得自他处而属通行之技术为C；评B须率先掌握或自有改进（§4.4）。'),
 'row': ('read against the row as written; no fact carries the higher grade.', '依该档原文判读；无事实支持较高等级。'),
 'def': ('the ordinary literate culture or economy of its age is C, the default; no fact carries D (G1, G5).',
         '当世一般之书面文化或经济为C（默认）；无事实支持D（G1、G5）。'),
 'liv': ('B needs a livelihood fact of most of the phase (G9, G4.1); none above the ordinary.', '评B须有贯穿多数年份之生计事实（G9、G4.1）；未见高于一般者。'),
 'liva': ("A needs the row and more than one ruler's relief or one traveller's report (A test); a livelihood fact carries B.", '评A须合乎该档，且不止一君之赈济或一位旅人之记述（A的检验）；有生计事实，可评B。'),
 'livd': ('D needs chronic famine, deaths of about a tenth or bondage of a large part of the people (G9, G9.1, G9.2); not shown.',
          '评D须长期饥荒、约十分之一人口死亡或大部分人口处于人身依附（G9、G9.1、G9.2）；未见。'),
 'rung': ('ladder rung of E03, confirmed against sources.', 'E03阶梯基准，经来源核对。'),
 'rungl': ("ladder rung of E03: the ladder's grade applied, read against sources.", 'E03阶梯基准：依阶梯所定等级，经来源核对。'),
 'rungo': ('open ladder rung of E03 moved one grade: armoured cavalry and mountain fortresses are Military (G3.1), and no technique of its own is recorded; for the v4.1 amendment.',
           'E03开放阶梯基准调一级：铁甲骑兵与山城属军事（G3.1），未见自身之技术；留待v4.1修订。'),
 'rungc': ('graded with the E03 rung of the same state (the Sasanians under Shapur II, the Guptas under Chandragupta II, Goguryeo from 427): the same facts hold here.',
           '与同国之E03阶梯基准（沙普尔二世之萨珊、旃陀罗笈多二世之笈多、427年后之高句丽）同级：事实相同。'),
 'world': ('the whole toolkit is weighed in one world frame: no metal tools, draught animals or wheeled transport (G1, regions out of contact).',
           '在同一世界参照下衡量整体技术：无金属工具、役畜与轮式运输（G1，互不相通区域）。'),
 'tests': ('read on the five tests (G8.3).', '依五项检验判读（G8.3）。'),
}
SOURCES = [
 ('iranica_shapur_ii', 'Encyclopaedia Iranica, "Shapur II" (T. Daryaee); with Encyclopaedia Britannica, "Shapur II" (read through search extracts, S398)',
  'https://iranicaonline.org/articles/shapur-ii',
  'From 337-338 Shapur II besieged Nisibis three times in a war that favoured neither side; Amida was taken and its people deported (359); Julian reached Ctesiphon in 363 and died of wounds in the retreat; the treaty with Jovian (363) gave Shapur Nisibis, Singara and the lands beyond the Tigris, and Rome gave up Armenia. Independent source for S398 D1 (the Sasanians under Shapur II: Military A, Governance A).'),
 ('britannica_chandragupta_ii', 'Encyclopaedia Britannica, "Chandragupta II" (read through search extracts, S398)',
  'https://www.britannica.com/biography/Chandra-Gupta-II',
  'Chandragupta II (c. 380-c. 415) subjugated Gujarat, Saurashtra and Malwa with Ujjain between 388 and 409 and bound the Vakatakas by marriage; under him art, architecture and sculpture flourished and the cultural development of ancient India reached its climax; the pilgrim Faxian (405-411) praised the government and the free rest houses and the dispensing of charity and medicine. Independent source for S398 D1 (the Guptas under Chandragupta II: Military, Culture and Governance A; Social welfare B, one traveller\'s report).'),
 ('britannica_koguryo', 'Encyclopaedia Britannica, "Koguryo"; with World History Encyclopedia, "Goguryeo" and "Ancient Pyongyang" (M. Cartwright) (read through search extracts, S398)',
  'https://www.britannica.com/place/Koguryo',
  'At its peak Goguryeo ruled the northern half of the Korean peninsula, Liaodong and much of Manchuria; under Jangsu (413-491) the capital moved from Gungnae to Pyongyang (427), relations were kept with both Chinese courts, and Hanseong, the Baekje capital, was taken in 475 and King Gaero killed. Independent source for S398 D1 (Goguryeo from 427: Military B, first among its neighbours).'),
 ('met_teotihuacan', 'The Metropolitan Museum of Art, Heilbrunn Timeline of Art History, "Teotihuacan (ca. 100 BCE-800 CE)" and "Central America and Mexico, 1-500 A.D." (read through search extracts, S398)',
  'https://www.metmuseum.org/essays/teotihuacan',
  'Teotihuacan was the largest city of the ancient Americas: at its height about 400 CE it covered eight square miles with an estimated 125,000-200,000 residents; it controlled the nearby obsidian mines, laid out a gridded street system unique in Mesoamerica with apartment compounds (c. 250-550), and apparently sent a force into the Maya region at the end of the fourth century; the core monuments were burned about 550. Independent source for S398 D1 (Teotihuacan: Economy and Culture B, Technology C in the world frame).'),
]
RUNGS = {'P00158-07', 'P00173-05', 'P00141-02', 'P02431-01'}
ANCHORS = {'P00152-07'}                 # anchor 16 (Christian Aksum to Kaleb): re-fixed with rubric v4.1, not here
NAMEONLY = {'P01468-01'}                # Governance D by "institutions in name only" (G8.3)

TK = ': the ordinary toolkit of its age.'
TKZ = '，为当世通行技术。'
NOEV = ('Limited evidence; nothing places it above or below the ordinary.', '证据有限；无从判其高于或低于一般。')
NOEVT = ('Limited evidence; the ordinary toolkit of its age.', '证据有限；当世通行技术。')
ORD = ('Ordinary for the period.', '同期一般水平。')
NOADV = ('The ordinary toolkit of its age; no advance recorded.', '当世通行技术；未见创新记录。')
GREEK = ('Bronze and iron working, shipbuilding and stone building' + TK, '青铜与铁器、造船与石构' + TKZ)
HELD = ('Held its own; no campaign of note recorded.', '守土而已；未见重大战事记载。')
AGR = ('An ordinary agrarian economy with local exchange.', '一般农业经济，有地方交换。')
# D8: wording by rule for C cells (exact stored line -> new line)
STEP = ('Herding with tribute and raids: an ordinary pastoral economy.', '畜牧而兼贡赋与掠夺：一般游牧经济。')
STEPT = ('Horse, bow and felt tent' + TK, '马、弓与毡帐' + TKZ)
RULES = {
 ('cult', 'Ordinary output in the regional tradition.'): ('Churches or temples and letters in the common forms of its age; no work of note.', '教堂或神庙与文字循当世通行之式；无著名作品。'),
 ('econ', 'Ordinary mixed farming and pastoral economy of the Longxi region.'): ('Mixed farming and herding in Longxi: an ordinary economy.', '陇西农牧兼营：一般经济。'),
 ('econ', 'An ordinary steppe pastoral economy supplemented by raids and tribute.'): STEP,
 ('mil', 'Ordinary for the region and time.'): HELD,
 ('mil', 'Ordinary for the region and period.'): HELD,
 ('mil', 'Limited evidence; ordinary for the region and time.'): ('Limited evidence; no campaign of note recorded.', '证据有限；未见重大战事记载。'),
 ('mil', 'Conquered Southern Liang (414) but never threatened the larger regional powers.'): ('Conquered Southern Liang (414) but never threatened Northern Wei or Xia.', '灭南凉（414年），但无力挑战北魏与夏。'),
 ('econ', 'Ordinary for the region and time.'): AGR,
 ('tech', 'The standard technology of steppe peoples in its time.'): STEPT,
 ('tech', 'Mounted archery and felt-tent pastoralism of the steppe.'): STEPT,
 ('tech', 'The standard technology of north-west China in its time.'): NOADV,
 ('tech', 'Standard technology of the Indianised ports.'): ('Ships, brick and wet-rice farming' + TK, '舟船、砖构与水稻农耕' + TKZ),
 ('tech', 'Ocean-going ships and the delta canal network, comparable to other Indianised ports.'): ('Ocean-going ships and the delta canal network: the ordinary toolkit of the sea route.', '远洋船舶与三角洲运河网：海路通行之技术。'),
 ('tech', 'Limited evidence; standard technology of the coast.'): NOEVT,
 ('tech', 'Standard technology of the coast.'): NOADV,
 ('tech', 'Wet-rice farming, iron and boats: the ordinary technology of island Southeast Asia.'): ('Wet-rice farming, iron and boats' + TK, '水稻农耕、铁器与舟船' + TKZ),
 ('tech', 'Wet-rice farming, iron and brick building: the ordinary technology of mainland Southeast Asia.'): ('Wet-rice farming, iron and brick building' + TK, '水稻农耕、铁器与砖构' + TKZ),
 ('soc', 'Limited evidence; ordinary for the Sixteen Kingdoms period.'): NOEV,
 ('soc', 'Limited evidence; ordinary for steppe peoples of the period.'): NOEV,
 ('soc', 'Limited evidence; ordinary for steppe peoples.'): NOEV,
}

YARD = re.compile(r'^(Ordinary|ordinary|The usual technology|The standard technology|standard technology|the standard technology)\b[^;:]*$')
WIDE = re.compile(r'for its region|of its region|in its region|region and time|time and region|for the region|region and period|standard (in|for) |\bfor (Egypt|China|India|Europe|Africa)\b|Near East|technology of the region|for Greek (states|cities)|regional tradition|steppe people|Hellenistic Pontus|Pontic Greeks|Southeast Asia|Sixteen Kingdoms|steppe peoples|north-west China|Indianised ports|of the coast|regional powers|Longxi region', re.I)


def reword(dim, en):
    """D8: a C line that is only a regional yardstick becomes the world-frame default line."""
    if (dim, en) in RULES:
        return RULES[(dim, en)]
    if not WIDE.search(en):
        return None
    body = en[len('Limited evidence; '):] if en.startswith('Limited evidence; ') else en
    assert YARD.match(body), (dim, en)
    if en.startswith('Limited evidence; '):
        return NOEVT if dim == 'tech' else NOEV
    return NOADV if dim == 'tech' else ORD


# Governance C lines that carried a regional yardstick: the marked form by rule (D8, D9)
GOVC = {
 'Ordinary for its time.': ('All five tests ordinary: no strength or failure is recorded.', '五项皆属一般：未见突出之处或失败之记载。'),
 'Limited evidence; ordinary for the region and time.': ('Limited evidence; no test can be read (G5): known from the later chronicles only.', '证据有限；五项无从判读（G5）：仅见于后世史书。'),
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
AUTO = ('', '', '')   # Governance C line marked by rule ("Tests ordinary on balance" / "no test can be read"), or kept if in test form
SAYL = ('Flood irrigation as elsewhere in South Arabia; no work of its own recorded in these years.', '洪水灌溉同于南阿拉伯各地；此期未见自身之工程。')
SAYC = ('Temples and inscriptions in the common South Arabian forms; no work of its own is named.', '神庙与铭文循南阿拉伯通行之式；未见自身之作。')
MAYT = ('Corbel-vault masonry and the Long Count, shared by all Maya cities; no metal tools or draught animals.', '叠涩拱石构与长纪历为玛雅诸城所共有；无金属工具与役畜。')
# ================================================================ FIRST SET
# ---- Nile valley and the Horn
P('P00066-03', *AUTO)
P('P02233-03', *AUTO)
P('P00152-06', '+ + 0 0 0',
  'Order: no rival king or revolt is recorded; Administration: coinage in three metals and tribute from sub-kings; law, succession and integration cannot be read.',
  '秩序：未见争位或叛乱；行政：三种金属铸币，属王纳贡；法令、更替与整合无从判读。', {
  'econ': ('B', 'Gold coins from Endybis (c. 270) and the Red Sea trade through Adulis: a rich trading kingdom living on one route.',
           '恩迪比斯（约270年）始铸金币，经阿杜利斯营红海贸易：富庶商国，所恃仅一路。', 'D2', 'one'),
  'cult': ('B', 'Royal inscriptions in Greek and Geʿez and coins with Greek legends: a literate court, known beyond its neighbours.',
           '希腊文与吉兹文王室铭文，钱币用希腊文：有文之廷，声闻于邻境之外。', 'D4', 'peer'),
  'tech': ('B', 'Quarried, moved and raised single-stone stelae of up to 33 metres, among the largest monoliths ever attempted.',
           '采运并竖立独石巨碑，高者达33米，为史上最大独石之列。', 'D5', 'g31'),
  'soc': ('C', 'Limited evidence; a prosperous town at Aksum, nothing recorded of livelihoods elsewhere.',
          '证据有限；阿克苏姆城富庶，他处生计无记载。', 'D7', 'liv')})
# ---- South Asia: Sri Lanka
P('P00091-11', '0 + 0 0 0',
  "Administration: labour for Mahasena's sixteen tanks and canal was raised and directed; the other tests ordinary: one strong test.",
  '行政：摩诃斯那兴十六池与大渠，征调有方；余项一般：仅一项为强。', {
  'cult': ('B', 'The Tooth Relic was enshrined as the palladium of kingship and the Dipavamsa chronicle compiled.',
           '佛牙奉为王权之护国圣物，《岛史》编成。', 'D8', 'g31'),
  'tech': ('B', 'The Jetavana stupa of 122 metres, the tallest brick building of antiquity, and large dammed reservoirs.',
           '祇陀林佛塔高122米，为古代最高之砖构，并筑大型堰坝水库。', 'D8', 'cmp'),
  'soc': ('C', "Buddhadasa's physicians and village hospitals (Culavamsa) came in the last decades; before them nothing above the ordinary.",
          '佛陀陀娑置医与村落医馆（《小史》）在末数十年；此前未见高于一般者。', 'D7', 'most')})
# ---- The Caucasus and Armenia
P('P00109-08', *AUTO, cells={
  'cult': ('C', "Mirian III's conversion (c. 330s) began the Georgian church; no text or building of these years survives.",
           '米利安三世皈依（约330年代），格鲁吉亚教会自此始；此期无文献与建筑存世。', 'D4', 'row')})
P('P00109-09', *AUTO, cells={
  'cult': ('B', 'The Georgian script appears in inscriptions of about 430 and church building begins: a literature of its own started.',
           '格鲁吉亚字母见于约430年之铭文，教堂营造肇始：自有文学由此发端。', 'D8', 'lab')})
P('P01404-04', *AUTO, cells={
  'cult': ('B', 'Tiridates III made Christianity the religion of the state, the first ruler to do so; the see of Etchmiadzin founded.',
           '梯里达底三世立基督教为国教，为最早如此之君主；创埃奇米阿津主教座。', 'D8', 'lab')})
P('P01404-07', *AUTO, cells={
  'cult': ('B', "Mashtots' alphabet (c. 405) began Armenian letters; one invention, its translations and histories came in later decades.",
           '马什托茨创字母（约405年），亚美尼亚文学自此始；仅一项创制，译经与史著在其后数十年。', 'D4', 'one')})
# ---- South Arabia
P('P00135-07', *AUTO, cells={
  'cult': ('C', *SAYC, 'D4', 'lab'), 'tech': ('C', *SAYL, 'D5', 'lab')})
P('P00135-08', '+ 0 0 0 +',
  'Order: no civil war recorded after 300; Integration: Saba (c. 275) and Hadramawt (c. 300) brought under one crown and one titulature.',
  '秩序：300年后未见内战；整合：并萨巴（约275年）与哈德拉毛（约300年），同奉一王一号。', {
  'mil': ('B', 'Shammar Yuharish united South Arabia and sent armies into central Arabia: first in Arabia, far from the Roman or Persian level.',
          '沙马尔·尤哈里什统一南阿拉伯，遣军入阿拉伯中部：称雄半岛，远逊罗马、波斯。', 'D3', 'peer'),
  'cult': ('C', *SAYC, 'D4', 'lab'), 'tech': ('C', *SAYL, 'D5', 'lab')})
P('P00135-09', '+ 0 0 0 +',
  'Order: long reigns without recorded civil war until the 510s; Integration: Kinda client kings held Maʿadd for the crown.',
  '秩序：诸王久于其位，510年代以前未见内战；整合：以金达属王镇抚马阿德。', {
  'mil': ('B', 'Abu Karib campaigned in central Arabia and ruled Maʿadd through Kinda: first in Arabia, not level with Rome or Iran.',
          '阿布·卡里布用兵阿拉伯中部，借金达统马阿德：称雄半岛，未及罗马、伊朗。', 'D3', 'peer'),
  'tech': ('C', 'The Marib dam was repaired after its breaches (c. 450s); upkeep of an old work, no advance.',
           '马里卜坝决后重修（约450年代）：旧工之维护，无创新。', 'D5', 'lab')})
P('P01867-02', *AUTO, cells={
  'cult': ('C', *SAYC, 'D4', 'lab'), 'tech': ('C', *SAYL, 'D5', 'lab')})
P('P01870-03', *AUTO, cells={'tech': ('C', *SAYL, 'D5', 'lab')})
# ---- Korea and Japan: Goguryeo (rung: from the move to Pyongyang)
P('P00141-09', '+ 0 0 0 +',
  'Order: no revolt in thirty-six years; Integration: Baekje, Silla and Eastern Buyeo bound as tributaries (stele of 414).',
  '秩序：三十六年无叛；整合：百济、新罗、东扶余皆为属国（414年碑）。', {
  'mil': ('B', 'Subdued Baekje (396), routed Wa and Gaya (400), took Liaodong: hegemon of its neighbours, not a match for the era\'s first armies.',
          '降百济（396年），破倭与加耶（400年），取辽东：称雄邻近，未及当世最强之军。', 'D3', 'rungc'),
  'tech': ('C', 'Armoured cavalry and stone mountain fortresses are counted under Military; no technique of its own recorded.',
           '铁甲骑兵与石筑山城计入军事；未见自身之技术。', 'D5', 'g31')})
P('P00141-02', '+ + 0 0 +',
  "Order: Jangsu ruled to 491 without revolt; Administration: provinces under appointed governors (yoksal); Integration: the Han basin and Liaodong held for a century.",
  '秩序：长寿王在位至491年无叛；行政：诸部置褥萨；整合：汉江流域与辽东保有百年。', {
  'mil': ('B', 'Took Hanseong and killed the Baekje king (475), held the Han basin: hegemon of its neighbours, at peace with Northern Wei by tribute.',
          '陷汉城、杀百济王（475年），据汉江流域：称雄邻近，对北魏则朝贡以和。', 'D1', 'rungl'),
  'tech': ('C', 'Mountain fortresses and armoured cavalry are counted under Military; no technique of its own recorded.',
           '山城与铁甲骑兵计入军事；未见自身之技术。', 'D1', 'rungo')},
  srcs=('britannica_koguryo',))
P('P00160-03', *AUTO)
P('P00160-04', *AUTO, cells={
  'tech': ('C', 'Sue stoneware, iron working and horse riding were brought by craftsmen from Korea: techniques received, none of its own.',
           '须惠器、冶铁与骑乘皆由半岛工匠传入：承受之技术，非自创。', 'D5', 'adopt')})
P('P01396-02', *AUTO, cells={
  'tech': ('B', 'Bloomery iron cast in standard ingots, traded to the Chinese commanderies and Wa: ahead of its neighbours in iron.',
           '块炼铁制为定式铁铤，输往中国郡县与倭：冶铁领先邻近。', 'D8', 'g31')})
P('P01396-03', *AUTO, cells={
  'tech': ('B', 'Iron ingots and plate armour of its own make, supplied to Wa: ahead of its neighbours in iron.',
           '自制铁铤与板甲，供给倭国：冶铁领先邻近。', 'D8', 'g31')})
# ---- Rome
P('P00142-08', '0 0 0 - +',
  'Succession weak: four emperors in ten years, each killed by soldiers; Integration: Gaul and the East back under one government (274).',
  '更替为弱：十年四帝，皆死于军人之手；整合：高卢与东方复归一统（274年）。', {
  'mil': ('A', 'Probus cleared Gaul and the Danube, Carus took Ctesiphon (283): with Iran still one of the two strongest armies.',
          '普罗布斯肃清高卢与多瑙河，卡鲁斯克泰西封（283年）：与伊朗并为两大强军。', 'D3', 'cmp')})
P('P00142-09', '+ + + 0 +',
  'Order: usurpers in Britain and Egypt put down; Administration: a hundred provinces, twelve dioceses, a five-yearly census; Law: two codes of rescripts; Integration.',
  '秩序：平不列颠与埃及僭主；行政：百省十二大区，五年一度普查；法令：两部敕答汇编；整合为强。', {
  'econ': ('A', 'New gold and silver coins (294), a tax census and the cities and grain fleets of the whole Mediterranean: the largest economy of its day.',
           '新铸金银币（294年），普查定税，地中海全域之城市与粮运：当世最大之经济。', 'D2', 'cmp'),
  'mil': ('A', 'Galerius beat Narseh; the peace of Nisibis (298) took five provinces beyond the Tigris: the strongest army of its day.',
          '伽列里乌斯败纳塞赫，尼西比斯和约（298年）得底格里斯河外五省：当世最强之军。', 'D3', 'cmp')})
P('P00142-11', '0 + + - +',
  'Administration: prefectures and a salaried court service; Law: enforced; Integration held; Succession weak: the massacre of 337, civil wars in 340 and 350-353.',
  '行政：大区长官与有俸官僚；法令得行；整合不失；更替为弱：337年屠宗室，340、350—353内战。', {
  'econ': ('A', 'The gold solidus held its weight, Constantinople was built in six years, Egypt and Africa fed two capitals: the largest economy of its day.',
           '索里达金币足重，六年而成君士坦丁堡，埃及、阿非利加供养两都：当世最大之经济。', 'D2', 'cmp'),
  'mil': ('A', 'Field armies won on the Danube and at Strasbourg (357) and held Nisibis thrice; with Iran one of the two strongest, beaten in 363.',
          '野战军胜于多瑙河与斯特拉斯堡（357年），三守尼西比斯；与伊朗并为两强，363年败绩。', 'D3', 'cmp'),
  'cult': ('A', 'Nicaea (325), Eusebius, Athanasius and the first great basilicas: Christianity carried from here to Goths, Armenians and Aksum.',
           '尼西亚会议（325年）、优西比乌、亚他那修与首批大教堂：基督教由此传于哥特、亚美尼亚与阿克苏姆。', 'D4', 'cmp')})
P('P00142-13', '0 + + 0 0',
  'Administration and Law: the prefectures and courts worked; Order ordinary: two civil wars (388, 394); Integration ordinary: Goths settled under their own chiefs.',
  '行政与法令：大区与法庭运转；秩序一般：两度内战（388、394年）；整合一般：哥特人自领其众而居。', {
  'cult': ('A', 'Ambrose, Jerome and Gregory of Nazianzus wrote, and Nicene Christianity became law (380): with the Guptas the era\'s centre of letters.',
           '安布罗斯、哲罗姆、纳西昂的格里高利著述，尼西亚信经定为国法（380年）：与笈多并为当世文教中心。', 'D4', 'cmp')})
# ---- Byzantium
P('P00176-07', '+ + + + 0',
  'Order: no civil war in the East; Administration: a salaried service under civilian prefects; Law: the Theodosian Code (438); Succession: two orderly transfers.',
  '秩序：东部无内战；行政：文职长官领有俸官僚；法令：《狄奥多西法典》（438年）；更替：两度有序。', {
  'econ': ('A', 'The solidus stayed sound and Marcian left 100,000 pounds of gold: with Iran and the Guptas one of the richest states.',
           '索里达金币稳定，马尔西安遗黄金十万磅：与伊朗、笈多并为最富之国。', 'D2', 'cmp'),
  'cult': ('A', 'The Theodosian Code (438), a school of thirty-one chairs (425) and Chalcedon (451) set law and creed for East and West.',
           '《狄奥多西法典》（438年）、三十一席学府（425年）、卡尔西顿会议（451年）：东西法与信条所宗。', 'D4', 'cmp'),
  'tech': ('B', 'The triple land walls (413, rebuilt 447) with aqueducts and cisterns: Roman engineering kept at its best, one great work.',
           '三重陆墙（413年，447年重修）并引水渠与蓄水池：罗马工程保持高水准，然仅一大工程。', 'D5', 'one')})
P('P00176-08', '0 + + 0 0',
  'Administration: Anastasius\' tax and coinage reforms; Law: enforced; Order ordinary: Basiliscus (475), the Isaurian war, the revolt of Vitalian.',
  '行政：阿纳斯塔修斯改革税制、币制；法令得行；秩序一般：巴西利斯库斯、伊苏里亚之战、维塔利安之叛。', {
  'econ': ('A', 'Anastasius ended the chrysargyron (498), reformed the copper coinage and left 320,000 pounds of gold: the richest treasury of its day.',
           '阿纳斯塔修斯废金银税（498年），改革铜币，遗黄金三十二万磅：当世最富之国库。', 'D2', 'cmp')})
# ---- Western kingdoms
P('P00207-05', '+ + + 0 0',
  "Order: no revolt under Euric; Administration: Roman officials at Toulouse; Law: Euric's code (c. 475) and Alaric's Breviary (506).",
  '秩序：尤里克在位无叛；行政：用罗马官吏；法令：尤里克法典（约475年）、阿拉里克《节要》（506）。')
P('P00210-05', *AUTO, cells={
  'mil': ('B', 'Crossed to Africa, took Hippo and won Numidia by treaty (435) from a weakened West: one of several federate armies.',
          '渡海入非洲，取希波，以约得努米底亚（435年），时西部已衰：诸同盟军之一。', 'D3', 'peer'),
  'soc': ('C', 'Siege, flight and confiscations in the conquered provinces; no famine or death toll of about a tenth is recorded.',
          '所征诸省遭围城、流亡与籍没；未见饥荒或约十分之一人口死亡之记载。', 'D7', 'livd')})
P('P00210-06', '+ + 0 + 0',
  'Order: forty years without revolt; Administration: the Roman offices of Africa kept; Succession: seniority fixed by law and followed in 477.',
  '秩序：四十年无叛；行政：沿用阿非利加之罗马官制；更替：立长之法，477年依行。', {
  'econ': ('B', "Africa's grain, oil and red slip ware still went overseas: the richest western province, no longer feeding an empire.",
           '阿非利加之谷、油与红陶仍输海外：西部最富之省，然不复供养帝国。', 'D2', 'peer'),
  'mil': ('A', 'Sacked Rome (455) and destroyed the fleets of both empires (460, 468): the dominant navy of the Mediterranean.',
          '洗劫罗马（455年），歼东西两帝国舰队（460、468年）：地中海之海上霸主。', 'D3', 'cmp'),
  'tech': ('C', 'The war fleet and its fire ships are counted under Military; Roman building and farming kept, nothing added.',
           '舰队与火船计入军事；罗马之营造与农作沿用，无增益。', 'D5', 'g31')})
P('P00215-09', *AUTO, cells={
  'econ': ('C', 'Limited evidence; herding and farming in the hills, with no sign of breakdown.',
           '证据有限；山地畜牧与农耕，未见崩坏之迹。', 'D2', 'def')})
P('P00216-01', *AUTO, cells={
  'cult': ('D', 'No writing of their own; the gold of the Apahida graves is fine craft, with no text or monument.',
           '无自有文字；阿帕希达墓之金器工艺精良，然无文献与纪念建筑。', 'D4', 'lab')})
P('P00221-01', '+ + 0 0 0',
  'Order: thirteen years without revolt in Italy; Administration: the Roman prefecture, senate and tax offices kept at work.',
  '秩序：意大利十三年无叛；行政：罗马大区长官、元老院与税署照常运转。', {
  'mil': ('B', 'Took Dalmatia (481) and destroyed the Rugian kingdom on the Danube (487-488); beaten by Theoderic at the end.',
          '取达尔马提亚（481年），灭多瑙河畔之鲁吉王国（487—488年）；末年败于狄奥多里克。', 'D8', 'lab'),
  'tech': ('C', 'Roman building and waterworks were kept in repair; nothing added.', '罗马之营造与水利得以维修；无增益。', 'D5', 'row')})
P('P00225-04', '0 0 + 0 +',
  'Law: the Lex Salica issued; Integration: the rival Frankish kings removed, the Gallo-Roman cities and bishops kept in place.',
  '法令：颁《萨利克法》；整合：除法兰克诸王，高卢罗马之城邑与主教留任。', {
  'mil': ('B', 'Beat Syagrius (486), the Alamanni and the Visigoths at Vouillé (507): first among the kingdoms of Gaul, not beyond.',
          '败夏格里乌斯（486年）、阿勒曼尼人，武耶之战胜西哥特（507年）：称雄高卢诸国，未及其外。', 'D3', 'peer')})
P('P00229-04', *AUTO, cells={
  'cult': ('C', 'An Arian church with the Gothic Bible and script of Wulfila: a literate tradition received, nothing of its own.',
           '阿里乌派教会用乌尔菲拉之哥特文圣经与字母：承受书面传统，无自创。', 'D4', 'def')})
P('P00184-02', '+ 0 0 - +',
  'Order: no revolt under Attila; Integration: Gepid, Gothic and other kings obeyed him; Succession weak: Bleda killed (445).',
  '秩序：阿提拉之世无叛；整合：格皮德、哥特诸王听命；更替为弱：布列达被杀（445年）。', {
  'mil': ('A', 'Ravaged the Balkans to Thermopylae (447), drew tribute from Constantinople and invaded Gaul and Italy: a match for both empires.',
          '蹂躏巴尔干至温泉关（447年），受君士坦丁堡岁币，并入高卢与意大利：与东西两帝国相敌。', 'D3', 'cmp')})
# ---- Palmyra
P('P01890-01', '+ 0 0 - +',
  'Order: the East quiet under him; Integration: the Roman provinces from Cilicia to Arabia under one command; Succession weak: murdered (267).',
  '秩序：东方安定；整合：自奇里乞亚至阿拉伯诸省归一节制；更替为弱：267年遇刺。', {
  'mil': ('B', 'Drove Shapur I back and twice reached Ctesiphon with Roman and Palmyrene troops: one commander\'s seven years.',
          '率罗马与帕尔米拉之军逐沙普尔一世，两至泰西封：一将七年之功。', 'D3', 'one'),
  'tech': ('C', 'Cataphracts and archers are counted under Military; no technique of its own recorded.',
           '铁甲骑兵与弓手计入军事；未见自身之技术。', 'D5', 'g31')})
P('P01890-02', '0 + 0 0 +',
  'Administration: Roman governors and the mints of Antioch and Alexandria kept at work; Integration: Syria, Arabia and Egypt under one court.',
  '行政：罗马总督及安条克、亚历山大铸币厂照常；整合：叙利亚、阿拉伯与埃及同奉一廷。', {
  'econ': ('B', 'The caravan trade of Palmyra; Egypt and its grain were held for two years only.',
           '帕尔米拉之商队贸易；据埃及及其粮仅两年。', 'D2', 'most'),
  'mil': ('B', 'Took Arabia, Egypt and much of Asia Minor from a divided Rome (270-271), then lost every battle to Aurelian (272).',
          '乘罗马分裂取阿拉伯、埃及与小亚细亚大部（270—271年），继而屡败于奥勒良（272年）。', 'D3', 'peer'),
  'tech': ('C', 'Cataphracts and archers are counted under Military; no technique of its own recorded.',
           '铁甲骑兵与弓手计入军事；未见自身之技术。', 'D5', 'g31')})
P('P00162-01', *AUTO)
P('P00162-02', *AUTO)

# ---- The Sasanians (rung: Shapur II)
P('P00158-05', '+ + 0 + +',
  "Order: the Arsacid houses subdued; Administration: provinces under named governors (Shapur's inscription); Succession: two orderly transfers; Integration: sons as kings of the marches.",
  '秩序：安息旧族归服；行政：诸省置守（沙普尔铭文）；更替：两度有序；整合：以王子为边地之王。', {
  'econ': ('A', 'New royal cities (Bishapur, Gundeshapur), deported craftsmen and the Shushtar weirs: with Rome in crisis, the richest state of its day.',
           '营建王城（比沙普尔、贡迪沙普尔），徙置工匠，修舒什塔尔堰：罗马方乱，为当世最富之国。', 'D2', 'cmp'),
  'mil': ('A', 'Beat Gordian III, took Antioch and captured Valerian with his army (260): the strongest army of its day.',
          '败戈尔迪安三世，陷安条克，俘瓦勒良及其军（260年）：当世最强之军。', 'D3', 'cmp'),
  'cult': ('A', "The rock reliefs and trilingual inscription of Naqsh-e Rostam, and Mani's teaching, carried from here to Rome and China.",
           '纳克什·鲁斯塔姆之崖刻与三语铭文，并摩尼之教，由此西传罗马、东至中国。', 'D4', 'cmp'),
  'tech': ('B', 'The weir-bridge of Shushtar (Band-e Kaisar), built with Roman captives, watered Khuzestan: frontier engineering mastered early.',
           '舒什塔尔堰桥（凯撒堤），役罗马俘虏而成，灌溉胡齐斯坦：率先掌握前沿工程。', 'D8', 'g31'),
  'soc': ('B', 'New towns settled with deportees and newly watered land in Khuzestan; the estates stayed closed.',
          '新城安置徙民，胡齐斯坦新得灌溉；等级依旧封闭。', 'D8', 'lab')})
P('P00158-06', '0 0 0 - 0',
  'Succession weak: Narseh overthrew Bahram III (293) and the nobles killed or blinded Hormizd II\'s sons (309); the other tests ordinary.',
  '更替为弱：纳塞赫废巴赫拉姆三世（293年），贵族杀害或刺瞎霍尔木兹二世诸子（309年）；余项一般。', {
  'econ': ('B', 'Irrigated Mesopotamia and Khuzestan and the Gulf trade: a rich state, with five provinces lost to Rome (298).',
           '美索不达米亚与胡齐斯坦之灌溉农业，并波斯湾贸易：富国，然失五省于罗马（298年）。', 'D2', 'row'),
  'tech': ('B', 'The Khuzestan weirs and canals of Shapur I stayed in use: frontier works kept, none added in these years.',
           '沙普尔一世所修胡齐斯坦堰渠沿用：前沿工程得以保持，此期无增益。', 'D8', 'g42'),
  'soc': ('C', 'Nothing above the ordinary is recorded for these years of short reigns and a lost war.',
          '此期诸王短祚，对外战败，未见高于一般之记载。', 'D7', 'liv')})
P('P00158-07', '+ + 0 + +',
  'Order: no revolt in seventy years; Administration strong; Succession: the throne kept for a child-king sixteen years; Integration: Armenia and the Kushan east held.',
  '秩序：七十年无叛；行政为强；更替：为幼主守位十六年；整合：保有亚美尼亚与贵霜故地。', {
  'econ': ('A', 'Irrigated Khuzestan and Mesopotamia, silk workshops at Susa and Shushtar and the Gulf and overland trades: with Rome, the richest state.',
           '胡齐斯坦与美索不达米亚之灌溉农业，苏萨、舒什塔尔之丝织，并海陆商路：与罗马并为最富。', 'D1', 'rung'),
  'mil': ('A', 'Took Amida (359), wore out Julian\'s invasion and won Nisibis and the lands beyond the Tigris (363): the equal of Rome.',
          '克阿米达（359年），挫尤利安之师，得尼西比斯及底格里斯河外诸地（363年）：与罗马相敌。', 'D1', 'rung'),
  'cult': ('A', 'The Avesta was collected, and the royal hunting plates in silver set a court style followed from Armenia to Central Asia.',
           '《阿维斯塔》结集；王室狩猎纹银盘所立之宫廷样式，自亚美尼亚至中亚皆有追随。', 'D1', 'rung'),
  'tech': ('B', "Khuzestan's weirs and canals and the silk workshops of Susa and Shushtar: ahead of the ordinary, not at the frontier.",
           '胡齐斯坦之堰渠，并苏萨、舒什塔尔之丝织作坊：领先一般，未至前沿。', 'D1', 'rung'),
  'soc': ('B', 'Towns and irrigated land grew in Khuzestan and Mesopotamia; Christians were persecuted for forty years (from 339).',
          '胡齐斯坦与美索不达米亚之城镇、灌田增长；迫害基督徒四十年（339年起）。', 'D1', 'rung')},
  srcs=('iranica_shapur_ii',))
P('P00158-08', '0 + 0 - +',
  'Administration: the tax and mint offices worked; Integration: Armenia made a province (428); Succession weak: three kings killed or deposed (383-399).',
  '行政：赋税与铸币运转；整合：亚美尼亚改行省（428年）；更替为弱：383—399年三王被杀或被废。', {
  'econ': ('A', 'The irrigated lowlands, the silk workshops and silver drachms current from Arabia to Central Asia: with Byzantium and the Guptas, the richest.',
           '低地灌溉农业、丝织作坊，银币通行于阿拉伯至中亚：与拜占庭、笈多并为最富。', 'D2', 'rungc'),
  'cult': ('B', 'The Church of the East was organised at Seleucia-Ctesiphon (410) and court silver went on; no work of note is named.',
           '东方教会于塞琉西亚—泰西封立制（410年），宫廷银器不绝；未见著名作品。', 'D4', 'row'),
  'tech': ('B', 'The Khuzestan weirs and the silk workshops stayed at work: frontier works kept, none added.',
           '胡齐斯坦之堰与丝织作坊运转如常：前沿工程得以保持，无增益。', 'D8', 'g42'),
  'soc': ('C', 'A long peace with Rome and toleration under Yazdegerd I; no livelihood fact above the ordinary is recorded.',
          '与罗马久和，伊嗣俟一世宽容异教；未见高于一般之生计记载。', 'D7', 'liv')})
P('P00158-09', '0 0 0 - -',
  'Succession weak: Peroz killed (484), Balash and Kavad deposed (488, 496); Integration weak: the east lost and tribute paid to the Hephthalites.',
  '更替为弱：卑路斯战死（484年），巴拉什、卡瓦德被废（488、496年）；整合为弱：失东境，贡嚈哒。', {
  'tech': ('B', 'The Khuzestan weirs and the silk workshops stayed at work: frontier works kept, none added.',
           '胡齐斯坦之堰与丝织作坊运转如常：前沿工程得以保持，无增益。', 'D8', 'g42')})
# ---- The Guptas (rung: Chandragupta II)
P('P00173-04', '+ + 0 0 +',
  'Order: no revolt recorded; Administration: the court officers named on the Allahabad pillar; Integration: the Ganges plain ruled directly, a ring of tributaries beyond.',
  '秩序：未见叛乱；行政：安拉阿巴德柱铭所列廷臣；整合：恒河平原直辖，外环属国。', {
  'econ': ('B', 'Gold coins of several types and the farms of the Ganges plain; the western ports were not yet held.',
           '金币数式，恒河平原之农业；西部港口尚未取得。', 'D2', 'most'),
  'mil': ('A', 'Uprooted nine kings of the north and marched to Kanchi (Allahabad pillar): the first army of South Asia, on the scale of the era\'s leaders.',
          '灭北方九王，远征建志（安拉阿巴德柱铭）：南亚第一之军，规模与当世领先者相当。', 'D3', 'cmp'),
  'cult': ('B', "Harisena's Sanskrit eulogy and a king shown as poet and lute-player on his coins: one court, before the great works.",
           '诃梨先那之梵文颂辞，钱币上之诗人、奏琴之王：一廷之盛，名作尚在其后。', 'D4', 'one'),
  'tech': ('C', 'The die-struck gold coins are counted under Economy; no technique of its own recorded.',
           '模铸金币计入经济；未见自身之技术。', 'D5', 'g31'),
  'soc': ('C', 'Limited evidence; a settled farming country, no relief or provision recorded.',
          '证据有限；农业安定，未见赈济或公共供给之记载。', 'D7', 'liv')})
P('P00173-05', '+ + + 0 +',
  'Order and Law: safe roads, light penalties, no registers of households (Faxian); Administration: provinces and districts under appointed officers; Integration: the western satrapies absorbed.',
  '秩序与法令：道路安宁、刑罚轻、民不户籍（法显）；行政：州县置官；整合：并西部诸萨特拉普。', {
  'econ': ('A', 'Gold and new silver coinage, the Gujarat ports taken (by 409) and rich towns seen by Faxian: with Rome and Iran, the richest.',
           '金币并新铸银币，取古吉拉特诸港（409年前），法显见其城邑殷富：与罗马、伊朗并为最富。', 'D1', 'rung'),
  'mil': ('A', 'Conquered Malwa, Gujarat and Saurashtra (388-409), ending the Western Satraps: the first army of South Asia.',
          '征服摩腊婆、古吉拉特与索拉什特拉（388—409年），灭西萨特拉普：南亚第一之军。', 'D1', 'rung'),
  'cult': ('A', "The age of Kalidasa and the Udayagiri caves: classical Sanskrit letters and Gupta sculpture, the model from Central Asia to Java.",
           '迦梨陀娑之世与乌达耶吉里石窟：古典梵文文学与笈多雕刻，自中亚至爪哇皆以为范式。', 'D1', 'rung'),
  'tech': ('A', 'The Delhi iron pillar, six tonnes of forge-welded iron that does not rust, and place-value numerals: at the world frontier.',
           '德里铁柱重六吨，锻接而成，千年不锈，并位值记数法：居世界前沿。', 'D1', 'rung'),
  'soc': ('B', "Free hospitals and houses of charity at Pataliputra and light taxes, on the report of one traveller (Faxian, 405-411).",
          '华氏城有施医药之福德医舍，赋税轻，然仅据一位旅人之记述（法显，405—411年）。', 'D1', 'rungl')},
  srcs=('britannica_chandragupta_ii',))
P('P00173-06', '+ + 0 + +',
  'Order: forty years of peace before the Pushyamitra war; Administration: district boards registering land sales (Damodarpur plates); Succession orderly; Integration: governors from Bengal to Saurashtra.',
  '秩序：四十年太平；行政：县署登记田土买卖（达摩达尔普尔铜版）；更替有序；整合：东西边州皆置守。', {
  'econ': ('A', 'The largest Gupta gold coinage, the Gujarat ports and guilds such as the silk-weavers of Mandasor (436): with Byzantium and Iran, the richest.',
           '笈多金币以此朝为最多，据古吉拉特诸港，有曼德索尔丝织行会（436年）：与拜占庭、伊朗并为最富。', 'D2', 'rungc'),
  'cult': ('A', 'Gupta sculpture at Mathura and Sarnath and Sanskrit court poetry at their height; Nalanda is traditionally founded now.',
           '秣菟罗、鹿野苑之笈多雕刻与梵文宫廷诗达于极盛；相传那烂陀寺创于此时。', 'D4', 'rungc'),
  'tech': ('B', 'The iron working and place-value numerals of the previous reign stayed in use: frontier techniques kept, none added.',
           '前朝之冶铁与位值记数沿用：前沿技术得以保持，无增益。', 'D8', 'g42'),
  'soc': ('B', 'Forty years of peace, with guild and charity endowments recorded in the grants; no report like Faxian\'s for these years.',
          '太平四十年，赐地文书载有行会与慈善捐施；此期无如法显之记述。', 'D7', 'liva')})
P('P00173-07', '0 + 0 - -',
  'Administration: the district offices still issued plates under Budhagupta; Succession weak: disputed after Skandagupta; Integration weak: Saurashtra and Malwa lost.',
  '行政：佛陀笈多之世县署仍颁铜版；更替为弱：塞建陀笈多身后争位；整合为弱：失索拉什特拉与摩腊婆。', {
  'cult': ('A', 'The Sarnath Buddhas (dated 473-476) and the Deogarh temple: Gupta sculpture at its classic form, the model beyond India.',
           '鹿野苑佛像（473—476年纪年）与代奥加尔神庙：笈多雕刻之典范，为印度以外所宗。', 'D4', 'cmp'),
  'tech': ('B', "Aryabhata's Aryabhatiya (499): place-value arithmetic, sines and a rotating earth; science of the first rank, at the phase's end.",
           '阿耶波多《阿里亚哈塔历书》（499年）：位值算术、正弦与地动之说；一流之科学，然在期末。', 'D5', 'sci'),
  'soc': ('C', 'The Huna wars and a debased coinage; the Nalanda endowments are counted under Culture.',
          '匈那之战与金币贬值；那烂陀之捐施计入文化。', 'D7', 'liv')})
# ---- India: the Deccan and the south
P('P00148-04', *AUTO)
P('P00149-03', *AUTO)
P('P00159-04', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): Pravarasena I is known from the Puranas and his descendants\' grants.',
  '证据有限；五项无从判读（G5）：钵罗婆罗犀那一世仅见于往世书及后嗣赐地文书。')
P('P00159-06', '+ + 0 + 0',
  "Order: no war in these years; Administration: grants issued in regular form through the regency; Succession: the regent's sons followed in turn.",
  '秩序：此期无战事；行政：摄政期间赐地文书格式如常；更替：摄政之诸子相继。', {
  'cult': ('B', 'The Prakrit epic Setubandha, ascribed to Pravarasena II, and the Ramtek temples: one court and one text.',
           '俗语史诗《架桥记》（传为钵罗婆罗犀那二世作）与拉姆泰克诸庙：一廷一书。', 'D4', 'one'),
  'tech': ('C', 'The stone temples of Mansar and Ramtek are counted under Culture; no technique of its own recorded.',
           '曼萨尔与拉姆泰克之石庙计入文化；未见自身之技术。', 'D5', 'g31')})
P('P01678-02', '0 + 0 0 0',
  'Administration: the minister Varahadeva and feudatories governed for the king; the other tests cannot be read: one strong test.',
  '行政：大臣伐罗诃提婆及诸藩代王治事；余项无从判读：仅一项为强。', {
  'mil': ('B', "Harishena's sway from Malwa to Kalinga and Kuntala is claimed in one minister's inscription: first in the Deccan, not beyond.",
          '诃梨先那威及摩腊婆、羯陵伽与恭多罗，仅见于一大臣之铭文：称雄德干，未及其外。', 'D3', 'peer'),
  'cult': ('B', 'The painted caves of Ajanta (XVI, XVII, XIX), work of the first rank: one monument group in one generation.',
           '阿旃陀彩绘石窟（第16、17、19窟），第一流之作：一代人所成之一组建筑。', 'D4', 'one'),
  'tech': ('C', 'The rock-cut halls of Ajanta are counted under Culture; no technique of its own recorded.',
           '阿旃陀石窟计入文化；未见自身之技术。', 'D5', 'g31')})
P('P00163-04', '0 + 0 0 0',
  'Administration: charters naming officers and tax immunities; the other tests cannot be read: one strong test.',
  '行政：铜版文书列有官吏与免税；余项无从判读：仅一项为强。', {
  'econ': ('C', 'Limited evidence; farming and coastal trade in Tondaimandalam, nothing above the ordinary recorded.',
           '证据有限；东代曼达拉姆之农业与沿海贸易，未见高于一般者。', 'D2', 'row')})
P('P00178-02', '0 + 0 0 0',
  'Administration: grants in regular form and Kannada used in a record (Halmidi); the south went to a branch line: one strong test.',
  '行政：赐地文书格式如常，并以卡纳达语记事（哈尔米迪）；南部分属支系：仅一项为强。', {
  'cult': ('B', 'The Halmidi inscription (c. 450), the oldest in Kannada, and the Talagunda eulogy: two inscriptions, no work beyond them.',
           '哈尔米迪铭文（约450年）为最早之卡纳达语铭文，并塔拉贡达颂辞：仅此二铭，别无他作。', 'D4', 'one')})
P('P01679-01', *AUTO, cells={
  'cult': ('B', "Nagarjunakonda's stupas, monasteries and narrative reliefs: one city's art, known from Sri Lanka to Gandhara.",
           '龙树山之佛塔、僧院与叙事浮雕：一城之艺术，声闻于斯里兰卡至犍陀罗。', 'D4', 'one'),
  'tech': ('C', 'The planned city and its stepped arena are counted under Culture; no technique of its own recorded.',
           '城市规划与阶梯式竞技场计入文化；未见自身之技术。', 'D5', 'g31')})
P('P01681-01', *AUTO)
P('P01682-01', *AUTO)
P('P01666-02', *AUTO)
P('P01667-02', *AUTO)
# ---- Central Asia and the Tarim
P('P00211-02', *AUTO, cells={
  'mil': ('A', 'Captured Peroz twice, killed him and destroyed his army (484) and drew Sasanian tribute: a match for one of the two great armies.',
          '两俘卑路斯，终杀之并歼其军（484年），受萨珊岁币：与当世两大强军之一相敌。', 'D3', 'cmp')})
P('P01473-02', *AUTO)
P('P01474-02', *AUTO)
# ---- Southeast Asia
P('P00150-04', *AUTO)
P('P00150-06', *AUTO)
P('P00197-01', *AUTO, cells={
  'tech': ('C', 'Brick walls round some 1,400 hectares with moats and tanks: scale, in the ordinary brick and water techniques of its age.',
           '砖城周约1400公顷，有濠与水池：规模宏大，技术则为当世通行之砖构与水利。', 'D5', 'g31')})
# ---- Mesoamerica (rung: Teotihuacan)
P('P02431-01', '+ + 0 0 0',
  'Order: an unwalled city of 100,000 held for centuries; Administration: one street grid and standard compounds; succession and law cannot be read.',
  '秩序：十万人之城不设城墙，数百年安然；行政：全城同一街网与定式院落；更替与法令无从判读。', {
  'econ': ('B', "The obsidian workshops and the Americas' largest city, trading across Mesoamerica: the richest of a region that held no world leader.",
           '黑曜石作坊与美洲最大之城，贸易遍及中美洲：所在区域无世界领先者，为其首富。', 'D1', 'rungl'),
  'cult': ('B', "The pyramids, murals and talud-tablero style were Mesoamerica's model; no script able to carry literature or law.",
           '金字塔、壁画与斜坡—立板式为中美洲之范式；无足以载文学、法律之文字。', 'D1', 'rungl'),
  'tech': ('C', 'A gridded city in stone and lime plaster, built without metal tools, draught animals, wheeled transport or a working script.',
           '以石与石灰建成棋盘式城市，然无金属工具、役畜、轮式运输与成熟文字。', 'D1', 'world')},
  srcs=('met_teotihuacan',))
P('P02432-02', '0 0 0 0 +',
  'Integration: outlying valleys held through secondary centres; the other tests cannot be read from archaeology: one strong test.',
  '整合：以次级中心控制外围诸谷；余项无从据考古判读：仅一项为强。')
P('P00151-02', '0 0 0 + +',
  "Succession: Yax Nuun Ayiin's line passed from father to son through the fifth century; Integration: Uaxactun and Río Azul ruled by its lords.",
  '更替：亚克斯·努恩·艾因一系五世纪间父子相承；整合：瓦哈克通与里奥阿苏尔由其贵族统治。', {
  'mil': ('B', 'Hegemon of the central Peten after a Teotihuacan-backed takeover (378); beaten by Caracol and Kaan in 562.',
          '378年经特奥蒂瓦坎扶立后称霸佩滕中部；562年败于卡拉科尔与卡安。', 'D3', 'peer'),
  'cult': ('B', 'Stela 31 (445) and painted tombs: full Maya writing and portraiture, the leading court of the lowlands.',
           '31号石碑（445年）与彩绘墓葬：成熟之玛雅文字与肖像，为低地诸廷之首。', 'D8', 'lab'),
  'tech': ('C', *MAYT, 'D5', 'world')})
P('P00196-04', *AUTO, cells={
  'cult': ('B', 'The captive stairway of Dzibanche, the earliest record of the Snake kings\' conquests.',
           '齐班切之俘虏阶梯，为蛇王征伐之最早记录。', 'D8', 'lab'),
  'tech': ('C', *MAYT, 'D5', 'world')})
P('P02433-01', *AUTO, cells={
  'cult': ('C', 'Limited evidence; few monuments of the early dynasty survive at Caracol.',
           '证据有限；卡拉科尔早期王朝之碑刻存世无多。', 'D4', 'lab'),
  'tech': ('C', *MAYT, 'D5', 'world')})

# ---- China: Wei and Western Jin
P('P00154-03', '0 + 0 - 0',
  'Administration: the nine-rank selection and the farm colonies worked; Succession weak: one emperor deposed (254), one killed (260).',
  '行政：九品中正与屯田运转；更替为弱：一帝被废（254年），一帝被弑（260年）。', {
  'mil': ('B', 'Crushed three risings at Shouchun and conquered Shu (263): the strongest of three rival states.',
          '平寿春三叛，灭蜀（263年）：三国鼎立中之最强者。', 'D3', 'peer')})
P('P00161-01', '+ + + 0 0',
  'Order: no revolt in the core; Administration: one service over the north and Sichuan; Law: the Taishi code (268).',
  '秩序：腹地无叛；行政：北方与四川同一官僚；法令：泰始律（268年）。', {
  'mil': ('B', 'Built the river fleets and armies that conquered Wu (279-280): the strongest of the rival states, untested beyond them.',
          '造舟师、集大军以灭吴（279—280年）：诸国中最强，未试于其外。', 'D3', 'peer')})
P('P00161-04', '+ + + 0 0',
  'Order: eleven years of peace; Administration: one registered empire and the land-allotment rules (280); Law: the Taishi code in force.',
  '秩序：十一年太平；行政：一统之户籍与占田课田之制（280年）；法令：泰始律施行。', {
  'econ': ('B', 'Peace and 2.46 million registered households (280); coin was scarce and taxes were paid in cloth and grain: behind Rome and Iran.',
           '太平，在籍二百四十六万户（280年）；钱币稀少，租调以绢粟：逊于罗马、伊朗。', 'D2', 'row'),
  'tech': ('B', "Huangfu Mi's acupuncture canon and Wang Shuhe's Pulse Classic: medicine clearly ahead of the ordinary.",
           '皇甫谧《针灸甲乙经》与王叔和《脉经》：医学明显领先于一般。', 'D8', 'g42')})
P('P00161-05', '- - 0 - -',
  'Order, Administration, Succession and Integration weak: eight princes fought for the regency for fifteen years and the provinces broke away.',
  '秩序、行政、更替与整合皆弱：八王争辅政十五年，州郡相继离析。')
# ---- The Sixteen Kingdoms
P('P00167-01', *AUTO, cells={
  'mil': ('B', 'Took Luoyang (311) and Chang\'an (316) from a Jin broken by its own civil wars: one of several rival armies.',
          '陷洛阳（311年）、长安（316年），时晋已毁于内战：并立诸军之一。', 'D3', 'peer')})
P('P00172-01', '+ + 0 0 0',
  'Order: the north plain held without revolt after 329; Administration: a census, tax rules and schools under Zhang Bin.',
  '秩序：329年后中原无叛；行政：张宾主政，括户、定租赋、立学。', {
  'mil': ('B', 'Destroyed Han-Zhao (329) and held most of the north: first among the northern states, checked by Jin on the Huai.',
          '灭前赵（329年），据北方大部：北方诸国之首，南阻于晋之淮上。', 'D3', 'peer')})
P('P00172-03', *AUTO)
P('P00180-04', '+ + + - 0',
  "Order: the five dukes' rising put down (368); Administration and Law: Wang Meng's courts bound the powerful; Succession weak: Fu Sheng's terror, the 357 coup.",
  '秩序：平五公之乱（368年）；行政与法令：王猛整饬吏治，法及权贵；更替为弱：苻生暴虐，357年政变。', {
  'mil': ('B', 'Held off Huan Wen (354) and destroyed Former Yan (370): first among the northern states.',
          '拒桓温（354年），灭前燕（370年）：北方诸国之首。', 'D3', 'peer')})
P('P00180-05', '+ + + 0 0',
  "Order: the north at peace; Administration and Law: Wang Meng's service and courts kept after his death (375); Integration ordinary: defeated princes kept commands.",
  '秩序：北方安定；行政与法令：王猛之吏治、法度于其身后（375年）仍行；整合一般：降王仍领兵。', {
  'mil': ('B', 'Conquered every northern state (370-376) and took Sichuan and Xiangyang; never beat Jin and broke at the Fei River (383).',
          '尽灭北方诸国（370—376年），取四川、襄阳；终未能胜晋，溃于淝水（383年）。', 'D3', 'peer')})
P('P00187-02', '+ 0 0 0 +',
  'Order: Guanzhong at peace for thirteen years; Integration: Western Qin and Later Liang submitted (400-401) and took governors.',
  '秩序：关中十三年安定；整合：西秦、后凉归附（400—401年），置守。', {
  'cult': ('B', "Kumarajiva's translation bureau at Chang'an (from 401) gave Chinese Buddhism its standard texts: one bureau in one reign.",
           '鸠摩罗什长安译场（401年起）为汉传佛教定下通行译本：一朝一译场。', 'D4', 'one')})
# ---- Eastern Jin
P('P00171-02', *AUTO, cells={
  'cult': ('A', "Wang Xizhi's Orchid Pavilion preface (353), Sun Chuo and Zhi Dun: Jiankang set calligraphy and letters for all East Asia.",
           '王羲之《兰亭集序》（353年）、孙绰、支遁：建康之书法与文学为东亚所宗。', 'D4', 'cmp')})
P('P00171-07', '- - 0 - -',
  "Order weak: Sun En's rising (399-402) and Huan Xuan's war; Administration, Succession and Integration weak: the court lost the provinces and the throne (403).",
  '秩序为弱：孙恩之乱（399—402年）、桓玄之战；行政、更替、整合皆弱：朝廷失州郡，403年失位。', {
  'cult': ('A', "Gu Kaizhi's painting, Huiyuan's community on Mount Lu and Faxian's journey (399): East Asia's centre of letters and Buddhist thought.",
           '顾恺之之画、慧远庐山僧团、法显西行（399年）：东亚文学与佛学之中心。', 'D4', 'cmp'),
  'soc': ('C', "Sun En's rising ravaged the coastal commanderies for three years; no famine or death toll of about a tenth is recorded for the realm.",
          '孙恩之乱蹂躏沿海诸郡三年；就全境而言未见饥荒或约十分之一人口死亡之记载。', 'D7', 'livd')})
P('P00171-08', '+ + 0 - +',
  'Order: Lu Xun put down (411); Administration: the residence registers revised (413); Integration: Sichuan retaken; Succession weak: Emperor An strangled (419).',
  '秩序：平卢循（411年）；行政：义熙土断（413年）；整合：复四川；更替为弱：安帝被缢（419年）。', {
  'cult': ('A', "Tao Yuanming's poetry, Xie Lingyun's first landscape verse and Faxian's Record (414): East Asia's centre of letters.",
           '陶渊明之诗、谢灵运早期山水诗、法显《佛国记》（414年）：东亚文学之中心。', 'D4', 'cmp')})
# ---- Northern Wei
P('P00190-05', *AUTO, cells={
  'mil': ('B', 'Crushed Later Yan at Canhe Slope (395) and took Hebei (396-398): first among the northern states.',
          '参合陂大破后燕（395年），取河北（396—398年）：北方诸国之首。', 'D3', 'peer')})
P('P00190-07', '+ + 0 0 +',
  "Order: no revolt in the core; Administration: Cui Hao's Chinese-style service; Integration: Xia, Northern Yan and Northern Liang made provinces.",
  '秩序：腹地无叛；行政：崔浩主持之汉式官僚；整合：夏、北燕、北凉之地改为州郡。', {
  'mil': ('A', 'Destroyed Xia, Northern Yan and Northern Liang and drove the Rouran across the Gobi (429): the first army of East Asia.',
          '灭夏、北燕、北凉，逐柔然于漠北（429年）：东亚第一之军。', 'D3', 'cmp')})
P('P00190-08', '+ + 0 - 0',
  'Order: Gai Wu\'s rising put down (446); Administration: one service over the north; Succession weak: Taiwu and his successor killed by a eunuch (452).',
  '秩序：平盖吴之乱（446年）；行政：北方同一官僚；更替为弱：太武帝及继立者为宦官所杀（452年）。', {
  'cult': ('B', 'The five colossal caves of Yungang (from 460), the first great Buddhist sculpture in China: one monument group.',
           '云冈昙曜五窟（460年起），中国首批大型佛教雕刻：一组建筑。', 'D4', 'one'),
  'tech': ('C', 'The Yungang caves are counted under Culture; no technique of its own recorded.',
           '云冈石窟计入文化；未见自身之技术。', 'D5', 'g31')})
P('P00190-09', '+ + + 0 +',
  'Order: peace at home; Administration: salaries for officials (484), the three-elders registers (486); Law: the code revised; Integration: equal fields bound households to the state.',
  '秩序：境内太平；行政：班禄（484年）、三长（486年）；法令：修订律令；整合：均田使编户直属国家。', {
  'econ': ('B', 'A recovering northern economy; the equal-field allotments (485) came late and are counted under Governance.',
           '北方经济恢复；均田制（485年）行于后期，计入治理。', 'D2', 'most'),
  'cult': ('B', 'The later Yungang caves and a court turning to Chinese learning: one monument group, the Luoyang works came after 494.',
           '云冈后期诸窟，朝廷转习汉学：一组建筑，洛阳诸作在494年后。', 'D4', 'one'),
  'tech': ('C', 'The Yungang caves are counted under Culture; no technique of its own recorded.',
           '云冈石窟计入文化；未见自身之技术。', 'D5', 'g31'),
  'soc': ('C', 'Land allotments and salaried officials eased the peasants\' burdens only from 485; ordinary before.',
          '均田与班禄减轻农民负担，然始于485年；此前属一般。', 'D7', 'most')})

# ================================================================ THE REST, BY RULE (Governance cells other than C)
Q('P00141-08', '0 + + 0 0',
  'Administration: the Taehak academy trained officials (372); Law: a code of statutes issued (373).',
  '行政：立太学以育官（372年）；法令：颁律令（373年）。')
Q('P00142-06', '- 0 0 - 0',
  'Order and Succession weak: nine emperors in twenty-five years, most killed by their troops, with civil war in most reigns.',
  '秩序与更替为弱：二十五年九帝，多死于其军，诸朝多有内战。')
Q('P00142-12', '+ + + 0 0',
  "Order: Procopius' revolt put down within a year (366); Administration and Law: the prefectures and courts worked under two brothers.",
  '秩序：普罗科匹乌斯之叛一年而平（366年）；行政与法令：兄弟二帝之下大区与法庭运转。')
Q('P00143-04', '+ 0 0 + 0',
  'Order: no revolt recorded; Succession: the throne passed from father to son from Geunchogo on.',
  '秩序：未见叛乱；更替：自近肖古王起父子相承。')
Q('P00152-05', '0 0 0 0 +',
  'Integration: sub-kings in Habashat and garrisons in western Yemen answered to the king; the other tests cannot be read: one strong test.',
  '整合：哈巴沙特诸属王及也门西部驻军听命于王；余项无从判读：仅一项为强。')
Q('P00154-01', '+ + + 0 0',
  'Order: no revolt in the core; Administration: the nine-rank selection (220) and the Secretariat; Law: the Wei code (229).',
  '秩序：腹地无叛；行政：九品中正（220年）与中书；法令：魏律（229年）。')
Q('P00156-01', '+ + + 0 0',
  "Order: the south pacified (225); Administration and Law: Zhuge Liang's strict and even rule and the Shu code.",
  '秩序：平定南中（225年）；行政与法令：诸葛亮治蜀严明公允，定蜀科。')
Q('P00157-02', '0 0 0 - 0',
  'Succession weak: the regents Zhuge Ke and Sun Chen killed and Sun Liang deposed (258); the commanderies kept working.',
  '更替为弱：辅政诸葛恪、孙綝先后被杀，孙亮被废（258年）；郡县运转如常。')
Q('P00157-03', '0 + - 0 0',
  "Administration: the commanderies and registers worked to the end; Law weak: Sun Hao's arbitrary executions.",
  '行政：郡县与户籍运转至亡；法令为弱：孙皓滥杀。')
Q('P00165-06', '0 0 0 - 0',
  'Succession weak: coups within the Yang house (334, 355, 356); the mountain core was held throughout.',
  '更替为弱：杨氏内部政变（334、355、356年）；山地腹心始终保有。')
Q('P00168-01', '+ 0 + 0 0',
  'Order: thirty years of peace in Sichuan; Law: few and lenient statutes, kept (Jin shu).',
  '秩序：蜀中三十年太平；法令：约法省刑而能行（《晋书》）。')
Q('P00168-03', '- 0 0 - 0',
  'Order and Succession weak: Li Ban killed (334), Li Shou marched on Chengdu (338), risings under Li Shi.',
  '秩序与更替为弱：李班被杀（334年），李寿举兵入成都（338年），李势之世叛乱迭起。')
Q('P00169-03', '- 0 0 - 0',
  'Order and Succession weak: five rulers killed or deposed in twenty-eight years, with armed rivals backed by Later Zhao.',
  '秩序与更替为弱：二十八年间五主被杀或被废，争位者引后赵之兵。')
Q('P00170-04', '+ + 0 + 0',
  'Order: Hexi at peace while the north fought; Administration: commanderies and schools kept; Succession: three orderly transfers.',
  '秩序：北方战乱而河西安定；行政：郡县与学校不废；更替：三度有序。')
Q('P00170-05', '0 0 0 - 0',
  "Succession weak: Zhang Zuo's usurpation (353) and the regents' killings to 363; the commanderies were held.",
  '更替为弱：张祚篡位（353年），辅政相杀至363年；郡县仍保有。')
Q('P00171-06', '+ + 0 0 0',
  "Order: no rising in these ten years; Administration: Xie An's court kept the great clans in balance and raised the Beifu army.",
  '秩序：十年无乱；行政：谢安辅政，调和大族，组建北府兵。')
Q('P00172-04', '- - 0 - -',
  'Order, Administration, Succession and Integration weak: four emperors in a year, the capital lost to Ran Min, the provinces to rivals.',
  '秩序、行政、更替与整合皆弱：一年四帝，邺城失于冉闵，州郡归于群雄。')
Q('P00173-01', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): known from the gold coins and later genealogies.',
  '证据有限；五项无从判读（G5）：仅见于金币与后世谱系。')
Q('P00174-03', '0 + 0 0 0',
  'Administration: taxes raised through officials attested by seals and bullae; the other tests ordinary: one strong test.',
  '行政：印章、封泥可证官吏征税；余项一般：仅一项为强。')
Q('P00177-01', '+ + 0 0 0',
  'Order: the Liaodong realm quiet after 336; Administration: Chinese-style offices and schools at Longcheng.',
  '秩序：336年后辽东安定；行政：龙城设汉式官署与学校。')
Q('P00177-04', '+ + 0 0 0',
  'Order: no revolt as the state moved into the plain; Administration: the Chinese-style offices extended to Hebei.',
  '秩序：入主中原之际无叛；行政：汉式官署推行于河北。')
Q('P00180-03', '- - 0 - -',
  'Order, Administration, Succession and Integration weak: the empire broke into rival states and two rulers were killed.',
  '秩序、行政、更替与整合皆弱：帝国分裂为诸国，二主被杀。')
Q('P00184-03', '- 0 0 - -',
  "Order, Succession and Integration weak: Attila's sons fought one another and the subject peoples broke away at the Nedao (454).",
  '秩序、更替与整合皆弱：阿提拉诸子相争，属部于涅达奥之战（454年）叛离。')
Q('P00185-01', '- 0 0 - 0',
  'Order and Succession weak: five rulers killed or deposed in 386 while the host marched east.',
  '秩序与更替为弱：386年东迁途中五主被杀或被废。')
Q('P00189-01', '- 0 0 - -',
  'Order, Succession and Integration weak: Southern and Northern Liang broke away (397) and three rulers were killed (400-401).',
  '秩序、更替与整合皆弱：南凉、北凉自立（397年），三主被杀（400—401年）。')
Q('P00190-06', '+ + 0 - +',
  'Order: the core quiet; Administration: a Chinese-style service; Integration: the tribes broken up and settled; Succession weak: Daowu killed by his son (409).',
  '秩序：腹地安定；行政：汉式官僚；整合：离散部落、分土定居；更替为弱：道武帝为子所弑（409年）。')
Q('P00191-03', '- 0 0 - -',
  'Order, Succession and Integration weak: nine emperors in twenty-one years, made or killed by generals; Gaul, Spain and Africa lost.',
  '秩序、更替与整合皆弱：二十一年九帝，废立生杀出于将帅；高卢、西班牙、阿非利加尽失。')
Q('P00194-01', '+ + 0 0 0',
  'Order: Dunhuang and Jiuquan at peace for twenty years; Administration: local gentry in office and schools kept.',
  '秩序：敦煌、酒泉二十年安定；行政：任用当地士族，学校不废。')
Q('P00200-04', '+ 0 0 0 +',
  'Order: no revolt in twenty-seven years; Integration: all Hexi to Dunhuang under one court after 421.',
  '秩序：二十七年无叛；整合：421年后河西至敦煌同奉一廷。')
Q('P00203-01', '+ 0 0 - 0',
  "Order: twenty years of peace under Feng Ba; Succession weak: Feng Hong seized the throne and killed Feng Ba's sons (430).",
  '秩序：冯跋之世二十年安定；更替为弱：冯弘夺位，杀冯跋诸子（430年）。')
Q('P00208-01', '+ + 0 0 0',
  "Order: thirty years of peace at home; Administration: Emperor Wen's audits of officials and registers.",
  '秩序：境内三十年太平；行政：文帝考课官吏、核查户籍。')
Q('P00224-01', '+ + 0 + 0',
  'Order: one rising, put down (486); Administration: the household registers checked; Succession: orderly from Gao to Wu.',
  '秩序：仅一乱，旋平（486年）；行政：检定户籍；更替：高帝传武帝有序。')
Q('P01451-01', '0 + 0 0 +',
  'Administration: markets overseen and an inspector posted at Ito (Wei zhi); Integration: some thirty states under one queen.',
  '行政：监市，于伊都置一大率（《魏志》）；整合：约三十国共立一女王。')
Q('P01468-01', '0 - - 0 -',
  'Administration, Law and Integration weak: "no laws and no corvée", the tribes met only for war (Wei shu).',
  '行政、法令与整合为弱：“无法令，又无徭赋”，诸部唯战时相聚（《魏书》）。')
Q('P01476-02', '0 0 0 - 0',
  'Succession weak: kings killed one another in the late second century (Hou Hanshu); little is recorded for the later centuries.',
  '更替为弱：二世纪末诸王相杀（《后汉书》）；其后数百年记载甚少。')
Q('P01477-02', '0 0 - 0 0',
  'Law: weak, a state "without laws" (Wei shu); a tributary of Former Liang and Former Qin, with no civil war recorded.',
  '法令：为弱，《魏书》称其“无法令”；先后臣属前凉、前秦，未见内战。')
Q('P01769-01', '- 0 0 - 0',
  'Order and Succession weak: six kings in twenty-six years while Dhatusena fought them from Ruhuna.',
  '秩序与更替为弱：二十六年六王，达都舍那据罗诃那与之相抗。')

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


# This half of E03 = phases with their mid-year from 220 up to, not including, 500 CE, without the anchor
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and 220 <= (int(p['start']) + int(p['end'])) / 2 < 500 and p['phase_id'] not in ANCHORS)
assert len(SCOPE) == 236, len(SCOPE)
assert len(FIRST) == 87, len(FIRST)
assert not (set(FIRST) & set(REST))
assert (set(FIRST) | set(REST)) <= set(SCOPE), sorted((set(FIRST) | set(REST)) - set(SCOPE))
assert RUNGS <= set(FIRST) and NAMEONLY <= set(REST)
ratings = {r['scope_id']: dict(r) for r in d.t['ratings']}
log = []
for sid in SCOPE:
    first = sid in FIRST
    tests, gov_en, gov_zh, cells, srcs = FIRST[sid] if first else REST.get(sid, ('', '', '', {}, ()))
    old = ratings[sid]
    assert old['rubric_version'] != RUBRIC, (sid, 'already on', RUBRIC)
    f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    en_parts = [f'{SES} {PART} (rubric {RUBRIC}): ' + ('first set, all six dimensions read against the E03 rungs.' if first else
                'read by rule (no A or S, outside the top 30, no label fault): Governance on the five tests, wording to the world frame; other cells kept.')]
    zh_parts = [f'{SES} {PART}（评分标准{RUBRIC}）：' + ('第一组，六项维度均对照E03阶梯判读。' if first else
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
            assert old[f'{dim}_why_en'] != l_en, (sid, dim, 'line unchanged')
            en_parts.append(f'{g_en} {grade} kept, line re-worded ({dn} a): {r_en}')
            zh_parts.append(f'{g_zh}{grade}维持，理由改写（{dn} a）：{r_zh}')
        log.append((sid, dim, a, grade, dn, 'first' if first else 'rest'))
        done.add(dim)
    # wording by rule (D8)
    for dim in DIMS:
        if dim in done or dim == 'gov':
            continue
        new_line = reword(dim, old[f'{dim}_why_en']) if old[dim] == 'C' else None
        if new_line:
            n_en, n_zh = new_line
            assert old[dim] == 'C', (sid, dim)
            f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = n_en, n_zh
            en_parts.append(f'{DN[dim][0]} C kept, line re-worded (D8 a): {RS["reg"][0]}')
            zh_parts.append(f'{DN[dim][1]}C维持，理由改写（D8 a）：{RS["reg"][1]}')
            log.append((sid, dim, 'C', 'C', 'D8', 'rule'))
    # Governance
    a = old['gov']
    dn = 'D1' if sid in RUNGS else ('D6' if first else 'D9')
    if tests:
        grade, tot = rule(tests, sid)
        f['gov'], f['gov_why_en'], f['gov_why_zh'] = grade, gov_en, gov_zh
    elif TESTS.search(old['gov_why_en']):
        grade, tot, tests = a, None, ''
    else:
        assert a == 'C', (sid, 'gov needs tests', a, old['gov_why_en'])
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
        how = ' (institutions in name only)' if sid in NAMEONLY else ''
        howz = '（机构名存实亡）' if sid in NAMEONLY else ''
        en_parts.append('Governance tests ' + ' '.join(f'{k}{v}' for k, v in zip('OALSI', t)) +
                        f' (+ strong, 0 ordinary, - weak; total {tot:+d}) -> {grade} by G8.3{how}.'.replace('total +0', 'total 0'))
        zh_parts.append('治理五项 ' + ' '.join(f'{ZT[k]}{v}' for k, v in zip('OALSI', t)) + f'（+强、0一般、-弱；合计{tot:+d}），按G8.3为{grade}{howz}。'.replace('合计+0', '合计0'))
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
