"""S397 — Stage M1c-3a: re-grade of the first half of ladder era E03 (phases with their mid-year from 200 BCE up to,
not including, 220 CE) under rubric v4.0.

Scope (roadmap Stage M1, M1c; S393 D1-D12; S394; S397 D0 a: E03 in two sessions split at the mid-year 220 CE).
243 phases of E03 have their mid-year from 200 BCE up to, not including, 220 CE. Two of them are rubric anchors whose
lines are fixed in the rubric and are re-fixed with v4.1 at the M1c close (no. 1 P00124-02 Western Han under Emperor
Wu, no. 20 P00142-01 the Roman Principate): they are not touched here. So 241 rows.
First set, all six dimensions read against the E03 rungs: 109 phases (the six rungs of this half besides the anchors,
every phase in a top 30 at a snapshot year, every A or S cell, the label-screen cells). The other 132 follow by rule.
Every touched row records rubric 4.0 and a note naming the session, the Governance tests and G8.3 result, each changed
or re-worded cell with its decision (D-number) and reason, and the source keys (Xuhui's standing instruction, S379).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S397-M1c3a-E03a.md):
  D0  E03 in two sessions split at the mid-year 220 CE (243 and 237 phases) | b: three sessions.
  D1  The six rungs of this half, against sources. Ladder confirmed for the Xiongnu under Modu, Parthia under
      Mithridates II (Econ A->B, Gov A->B), Eastern Han 88-146 (Econ B->A, Gov C->B), the Kushans from Kanishka
      (Mil A->B) and the later Indo-Parthians. Two rungs differ from the ladder: Parthia's Technology B->C (an open
      rung: cataphracts and horse archery are Military, G3.1) and Himyar 25 BCE-120, Economy A->B as the ladder but
      Culture and Technology B->C (stock lines of the South Arabian tradition, no fact of its own)
      | b: Parthia Technology and Himyar Culture and Technology kept at B as the ladder has them.
  D2  Economy, the A test: A kept for Western Han 180-141 and 87-49, Eastern Han 57-88, Rome 133-82, 72-49, 180-193 and
      193-235, the Kushans from Kanishka and Pergamon (2); Eastern Han 88-146 B->A with the rung; A->B for Rome 264-133,
      Parthia (4), the early Kushans, the Nabataeans (2), Carthage 201-149, Numidia 148-118, Eucratides and Rhodes
      188-168; B->C where the line was a conquest, a palace or one reign (Tigranes, the Sabaean revival, Kalinga)
      | b: Pergamon lowered to B as Rhodes was.
  D3  Military, the A test: S kept for Rome 72-49; A kept for Western Han 87-49, Eastern Han 88-146, Rome 133-82, 49-44,
      44-27 and 193-235, the Xiongnu under Modu, Parthia 171-124, 124-90 and 57-2 BCE; Rome 264-133 S->A (the order
      across the Mediterranean dates from 201 and 168: G4.1); A->B for the Kushans (2), Mithridates VI, Tigranes,
      Jugurtha and the Euthydemids; B->C where the line is a defence, auxiliaries, another power's expedition or one
      victory | b: Rome 264-133 kept at S.
  D4  Culture, the A test: A kept for Western Han 87-49 and 49-1, Eastern Han 57-88 and 88-146, Rome 72-49, 49-44, 44-27,
      180-193 and 193-235, the Kushans from Kanishka and Pergamon under Eumenes II; A->B for Rome 264-133, the Jian'an
      court, Menander, Eucratides, Cleopatra, Rhodes (2), the Nabataeans and the Western Satraps (one circle, one text,
      one monument group or a regional school); B->C for stock or label lines without a fact of the phase; the stock D
      line of the steppe and Balkan peoples replaced by each phase's own fact (Andriscus' Macedon D->C)
      | b: Jian'an and Rhodes 168-43 kept at A.
  D5  Technology: A kept for Eastern Han 88-146 (rung) and Rome 180-193 and 193-235; Rhodes 168-43 (Hipparchus: science
      without an economic or military edge is the B row) and Caesar's calendar (one thing) A->B; B->C where the line is a monument, a military arm, a stock line or an adopted technique
      (Parthia 7, the Ptolemies 4, South Arabia 7 and others); the Han phases beside the rungs stay at B, each on its own
      advance | b: Western Han 87-49 and Eastern Han 25-88 raised to A with the rungs.
  D6  Governance, first set: every line in the five-test form, grade by G8.3 | b: grades kept, lines re-worded only.
  D7  Social welfare: A needs the row with more than one ruler's relief (Wen and Jing A->B); B needs a livelihood fact of
      most of the phase (G9, G4.1); D needs chronic famine, deaths of about a tenth or bondage of a large part
      (the Xiongnu civil war, the Triumvirate, Andriscus D->C) | b: kept.
  D8  Wording by rule, grade unchanged: regional yardsticks re-worded to the world frame (the S396 pattern, widened for
      this half: "Hellenistic and Parthian Near East", "late antique Near East", "regional tradition", "of the steppe
      people", "mainland Southeast Asia", "for its region and time"); A lines name their comparison; label and stock
      lines replaced by the phase's own fact.
  D9  The rest by rule (132 phases): Governance read on the five tests where it was not C, C lines marked as such, D8
      re-wordings; other cells kept; rows record rubric 4.0 | b: the rest keep grades and rubric version.
  D10 G4.6: no phase of this half is split here (documents only).
  D11 versioning and deferrals (documents only).
Run from the repo root:  python changes/S397_M1c3a_E03a.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S397'
PART = 'M1c-3a'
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
 's': ('S test met: the row, a reach across civilisations and a lasting effect; the line names the reach (G1).',
       'S的检验通过：合乎该档、辐射跨文明且影响持久；理由写明辐射范围（G1）。'),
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
 'sci': ("a scholar's science or technique is credited under Technology (G3.1): clearly ahead of the ordinary.",
         '学者之科学或技术成就计入科技（G3.1）：明显领先于一般。'),
 'g3': ('a guest, an attribution or a native who worked elsewhere is not its own creation (G3).', '客居者、托名之作或出仕他国之本国人非其自创（G3）。'),
 'row': ('read against the row as written; no fact carries the higher grade.', '依该档原文判读；无事实支持较高等级。'),
 'def': ('the ordinary literate culture or economy of its age is C, the default; no fact carries D (G1, G5).',
         '当世一般之书面文化或经济为C（默认）；无事实支持D（G1、G5）。'),
 'liv': ('B needs a livelihood fact of most of the phase (G9, G4.1); none above the ordinary.', '评B须有贯穿多数年份之生计事实（G9、G4.1）；未见高于一般者。'),
 'liva': ("A needs the row and more than one ruler's relief (A test); a livelihood fact carries B.", '评A须合乎该档且不止一君之赈济（A的检验）；有生计事实，可评B。'),
 'livd': ('D needs chronic famine, deaths of about a tenth or bondage of a large part of the people (G9, G9.1, G9.2); not shown.',
          '评D须长期饥荒、约十分之一人口死亡或大部分人口处于人身依附（G9、G9.1、G9.2）；未见。'),
 'rung': ('ladder rung of E03, confirmed against sources.', 'E03阶梯基准，经来源核对。'),
 'rungd': ('ladder rung of E03, read against sources: differs from the ladder (stock line, no fact of its own); for the v4.1 amendment.',
           'E03阶梯基准，经来源核对：与阶梯不同（原为套语，无本国事实）；留待v4.1修订。'),
 'rungo': ('open ladder rung of E03 moved one grade: cataphracts and horse archery are Military (G3.1), and no technique of its own is recorded; for the v4.1 amendment.',
           'E03开放阶梯基准调一级：铁甲骑兵与骑射属军事（G3.1），未见自身之技术；留待v4.1修订。'),
 'rungc': ('graded with the E03 rung of the same state (the Parthians under Mithridates II, the Kushans from Kanishka): the same facts hold here.',
           '与同国之E03阶梯基准（米特里达梯二世之帕提亚、迦腻色伽以后之贵霜）同级：事实相同。'),
 'tests': ('read on the five tests (G8.3).', '依五项检验判读（G8.3）。'),
}
SOURCES = [
 ('britannica_mesopotamia_parthian', 'Encyclopaedia Britannica, "Mesopotamia: The Parthian period" and "Mithradates II" (read through search extracts, S397)',
  'https://www.britannica.com/place/Mesopotamia-historical-region-Asia/The-Parthian-period',
  'Mithradates II (from c. 124 BCE) recovered all Mesopotamia and conquered Characene (122 or 121); Dura-Europus was Parthian by 113; in 95 Tigranes II was placed on the Armenian throne by his Parthian overlord, and Adiabene, Gordyene and Osroene gave allegiance; he recovered the eastern provinces from the Saka; first contacts with Rome under Sulla. Independent source for S397 D1 (Parthia under Mithridates II: Military A, Governance B).'),
 ('uw_silkroad_xiongnu', 'University of Washington, Silk Road Seattle, "The Xiongnu" (exhibit essay); with Education About Asia, "China Versus the Barbarians: The First Century of Han-Xiongnu Relations" (read through search extracts, S397)',
  'https://depts.washington.edu/silkroad/exhibit/xiongnu/essay.html',
  'After the Han emperor was surrounded near Pingcheng (200 BCE) the Han court kept marriage ties with the shanyu and paid an annual tribute of silk, wine, rice and other foodstuffs (the heqin peace, formalised two years later). Independent source for S397 D1 (the Xiongnu under Modu: Military A, Economy B).'),
 ('periplus_schoff', 'The Periplus of the Erythraean Sea, trans. W. H. Schoff (1912), chs. 16, 21-24 and 31 (University of Washington, Silk Road Seattle; read through search extracts, S397); with J. Tejada, "The coasts of Arabia in the geographical literature of Roman times" (University of Haifa)',
  'https://depts.washington.edu/silkroad/texts/periplus/periplus.html',
  'Charibael at Saphar is lawful king of two peoples, the Homerites and the Sabaites, and a friend of the emperors through embassies and gifts; the port of Muza trades with the Azanian coast as far as Rhapta, which the Mapharitic chief holds under an ancient right. Independent source for S397 D1 (Himyar 25 BCE-120: Economy B, Governance B).'),
 ('britannica_kushan', 'Encyclopaedia Britannica, "Kushan dynasty" (read through search extracts, S397); with the Metropolitan Museum of Art, Heilbrunn Timeline, "Kushan Empire (ca. second century B.C.-third century A.D.)"',
  'https://www.britannica.com/topic/Kushan-dynasty',
  'Under Kaniska I and his successors the Kushan kingdom reached its height; it was acknowledged as one of the four great Eurasian powers of its time with China, Rome and Parthia; the Kushans became affluent through trade, particularly with Rome, as their large issues of gold coins show; they were instrumental in spreading Buddhism in Central Asia and China and in developing Mahayana Buddhism and the Gandhara and Mathura schools of art. Independent source for S397 D1 (the Kushans from Kanishka: Economy and Culture A).'),
 ('decrespigny_later_han', 'R. de Crespigny, A Biographical Dictionary of Later Han to the Three Kingdoms (23-220 AD) (Brill, 2007), "Chronology of Later Han" and "A Short History of the Later Han Dynasty" (Brill Chinese Reference Shelf; read through search extracts, S397)',
  'https://ll-chinesereferenceshelf.brillonline.com/dictionary-han/prelims/sim-200005',
  'The Northern Xiongnu regime was destroyed by Dou Xian in 89-92; Ban Chao was proclaimed Protector-General of the Western Regions; the Dowager Deng controlled the government from 106 to 121; withdrawal from the Western Regions was ordered in 107 and a mutiny in the north-west grew into the Qiang rebellion; Guangwu restored most of the structures of Former Han. Independent source for S397 D1 and D6 (Eastern Han 88-146: Military A, Governance B).'),
 ('iranica_gondophares', 'Encyclopaedia Iranica, "Gondophares" and "Indo-Parthian dynasty" (read through search extracts, S397)',
  'https://www.iranicaonline.org/articles/gondophares',
  'Gondophares (20-46 CE) set up an Indo-Parthian realm in the former Indo-Scythia which survived until about 60 CE; coins of his successors Abdagases, Orthagnes and Pacores and of minor rulers are widely spread; local rulers and the Kushan prince Kujula Kadphises competed for Gandhara. Independent source for S397 D1 (the later Indo-Parthians: the ordinary state).'),
]
RUNGS = {'P00120-04', 'P00116-05', 'P00135-05', 'P00145-02', 'P00147-05', 'P00148-05'}
ANCHORS = {'P00124-02', 'P00142-01'}   # anchors 1 and 20: re-fixed with rubric v4.1, not here
NAMEONLY = set()                        # Governance D by "institutions in name only" (G8.3)
TK = ': the ordinary toolkit of its age.'
TKZ = '，为当世通行技术。'
NOEV = ('Limited evidence; nothing places it above or below the ordinary.', '证据有限；无从判其高于或低于一般。')
NOEVT = ('Limited evidence; the ordinary toolkit of its age.', '证据有限；当世通行技术。')
ORD = ('Ordinary for the period.', '同期一般水平。')
NOADV = ('The ordinary toolkit of its age; no advance recorded.', '当世通行技术；未见创新记录。')
GREEK = ('Bronze and iron working, shipbuilding and stone building' + TK, '青铜与铁器、造船与石构' + TKZ)
HELLC = ('Temples and coinage in the common Greek and Iranian forms; no work of note.', '神庙与钱币循希腊、伊朗通行之式；无著名作品。')
HELLG = ('Greek cities with the ordinary cults and letters of their age; no work of note.', '希腊城邦，祭仪与文字同于当世一般；无著名作品。')
HELD = ('Held its own; no campaign of note recorded.', '守土而已；未见重大战事记载。')
AGR = ('An ordinary agrarian economy with local exchange.', '一般农业经济，有地方交换。')
# D8: wording by rule for C cells (exact stored line -> new line)
RULES = {
 ('tech', 'The ordinary bronze and iron technology of the region.'): ('Bronze and iron working' + TK, '青铜与铁器工艺' + TKZ),
 ('tech', 'Wet-rice farming, bronze and iron: the ordinary technology of the region.'): ('Wet-rice farming, bronze and iron' + TK, '水稻农耕、青铜与铁器' + TKZ),
 ('tech', 'Wet-rice farming, iron and brick building: the ordinary technology of mainland Southeast Asia.'): ('Wet-rice farming, iron and brick building' + TK, '水稻农耕、铁器与砖构' + TKZ),
 ('tech', 'Limited evidence; wet-rice farming and canal digging in the delta, standard for the region.'): ('Limited evidence; wet-rice farming and canal digging in the delta, the ordinary toolkit of its age.', '证据有限；三角洲之水稻农耕与开渠，为当世通行技术。'),
 ('tech', 'Ordinary for Greek states.'): GREEK,
 ('soc', 'Ordinary for its region; no recorded relief or unusual burdens.'): ('Ordinary for the period; no recorded relief or unusual burdens.', '同期一般水平；无特别之赈济或苛役记载。'),
 ('soc', 'Ordinary for a steppe people.'): ORD,
 ('econ', 'An ordinary agrarian economy of its region.'): AGR,
 ('econ', 'Ordinary for the region and time.'): ('Tank-fed rice farming with local exchange: an ordinary agrarian economy.', '水塘灌溉之稻作，有地方交换：一般农业经济。'),
 ('cult', 'Ordinary for the region and time.'): ('Buddhist monasteries in the common tradition; no work of note in these years.', '佛寺循通行传统；此期无著名作品。'),
 ('mil', 'Ordinary for the region and time.'): HELD,
 ('mil', 'Ordinary for its region and time.'): HELD,
 ('cult', 'Temples and coinage in the regional tradition.'): HELLC,
 ('cult', 'Ordinary output in the regional tradition.'): HELLC,
 ('cult', 'Ordinary for the Hellenistic Pontus.'): HELLG,
 ('cult', 'Ordinary for the Pontic Greeks.'): HELLG,
 ('cult', 'Ordinary for its region.'): ('Han and Yue forms side by side; no work of note recorded.', '汉越之制并行；未见著名作品。'),
}
YARD = re.compile(r'^(Ordinary|ordinary|The usual technology|The standard technology|standard technology|the standard technology)\b[^;:]*$')
WIDE = re.compile(r'for its region|of its region|in its region|region and time|time and region|for the region|region and period|standard (in|for) |\bfor (Egypt|China|India|Europe|Africa)\b|Near East|technology of the region|for Greek (states|cities)|regional tradition|steppe people|Hellenistic Pontus|Pontic Greeks|Southeast Asia', re.I)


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
HELL = ('Siege train and warships of the common Hellenistic kind; no advance of its own recorded.', '攻城器械与战舰同于希腊化诸国；未见自身之创新。')
NOWR = ('No writing of its own; known only from Greek and Roman authors.', '无自有文字；仅见于希腊、罗马作者之记载。')
PARTT = ('Cataphract armour and the horse-archer count under Military; irrigation and building as elsewhere in Iran.', '铁甲骑兵与骑射计入军事；灌溉与营造同于伊朗各地。')
PTOLT = ('Basin irrigation, the water screw and minting as before; no advance is named in these years.', '漫灌、螺旋提水器与铸币如旧；此期未见创新。')
# ================================================================ FIRST SET
# ---- Central Asia: Greco-Bactria and the Yuezhi
P('P00114-04', '+ + 0 0 0',
  'Order: the Euthydemids held Bactria for fifty years; Administration: satraps in Sogdia and Ferghana and treasury records at Ai-Khanoum.',
  '秩序：欧西德谟家族据巴克特里亚五十年；行政：粟特、费尔干纳置总督，阿伊哈努姆有库藏文书。', {
  'mil': ('B', "Withstood Antiochus III's two-year siege of Bactra and conquered Arachosia and Gandhara: first in Central Asia, not beyond.",
          '拒安条克三世围巴克特拉两年，并取阿拉霍西亚与犍陀罗：称雄中亚，未及其外。', 'D3', 'peer')})
P('P00114-05', '0 + 0 0 -',
  'Administration: treasury records at Ai-Khanoum; Integration weak: the western satrapies went to Parthia and rival Euthydemid kings held the south.',
  '行政：阿伊哈努姆有库藏文书；整合为弱：西部诸省失于帕提亚，欧西德谟系诸王割据南部。', {
  'econ': ('B', "The twenty-stater gold piece, the largest ancient coin, and Ai-Khanoum's treasury: a rich kingdom of the Oxus oases.",
           '二十斯塔特金币为古代最大之币，并阿伊哈努姆之库藏：阿姆河绿洲之富国。', 'D2', 'one'),
  'cult': ('B', 'Ai-Khanoum had a theatre, gymnasium and library in Greek style: a Greek city culture received, not spread to others.',
           '阿伊哈努姆有希腊式剧场、体育馆与藏书：承袭希腊城市文化，未传于他族。', 'D4', 'peer'),
  'tech': ('C', 'The great gold coin and city building are counted under Economy and Culture; no technique of its own recorded.',
           '大金币与城市营造分计入经济与文化；未见自身之技术。', 'D5', 'g31')})
P('P01773-01', *AUTO)
P('P01773-03', *AUTO)
# ---- Central Europe
P('P02031-02', *AUTO)
# ---- The steppe: the Xiongnu (rung) and the Xianbei
P('P00120-04', '+ 0 0 0 +',
  'Order: three chanyus ruled unchallenged for eighty years; Integration: the Left and Right Wise Kings held the tribes from Manchuria to the Tarim.',
  '秩序：三代单于八十年无人挑战；整合：左右贤王统辖自辽东至塔里木诸部。', {
  'econ': ('B', 'Yearly Han silk, wine and grain under the heqin treaties from 198 BCE, with levies on the Tarim oases.',
           '前198年起依和亲之约岁得汉之丝帛、酒、粮，并征敛塔里木诸绿洲。', 'D1', 'rung'),
  'mil': ('A', 'Surrounded the Han emperor at Baideng (200 BCE), drove out the Yuezhi, drew Han tribute for sixty years: a match for Han in the field.',
          '白登围汉帝（前200年），逐月氏，受汉岁币六十年：野战与汉相敌。', 'D1', 'rung'),
  'cult': ('D', 'No script of its own; orders and treaties were kept by word of mouth, the letters to Han written by Chinese defectors.',
           '无自有文字；号令约束皆以言语，致汉之书出于降人之手。', 'D1', 'rung')},
  srcs=('uw_silkroad_xiongnu',))
P('P00120-05', '0 0 0 0 -',
  'Integration weak: the Wusun, Dingling and Wuhuan rose against it (72-71 BCE) and Hexi was lost; chanyus followed one another without war until 60.',
  '整合为弱：乌孙、丁零、乌桓并起（前72—前71年），河西已失；前60年以前单于相继无战。', {
  'cult': ('D', 'No script of its own; known from the Han histories and from felt, gold and bronze work in its graves.',
           '无自有文字；见于汉史，并墓中之毡、金与青铜器。', 'D4', 'lab')})
P('P00120-06', '- 0 0 - -',
  'Order, Succession and Integration weak: five chanyus at once (57 BCE), then Huhanye and Zhizhi split the people north and south.',
  '秩序、更替与整合皆弱：五单于并立（前57年），继而呼韩邪、郅支分其众为南北。', {
  'cult': ('D', 'No script of its own; the rival courts are known only through their dealings with Han.',
           '无自有文字；并立诸庭仅见于与汉往来之记载。', 'D4', 'lab'),
  'soc': ('C', 'Herds and people were split between rival chanyus; no famine or mass death is recorded in these years.',
          '部众牲畜分属并立之单于；此数年未见饥荒或大规模死亡。', 'D7', 'livd')})
P('P00120-07', '0 0 0 + 0',
  "Succession: Huhanye's sons followed one another by his rule, brother to brother, for eighty years; the other tests ordinary: one strong test.",
  '更替：呼韩邪诸子依其遗约兄终弟及凡八十年；余项一般：仅一项为强。', {
  'cult': ('D', 'No script of its own; the tombs of Noin-Ula hold Han silk and lacquer beside steppe felt: borrowed luxury.',
           '无自有文字；诺彦乌拉墓出汉之丝、漆与草原毡毯：奢华得自外来。', 'D4', 'lab')})
P('P00120-08', *AUTO, cells={
  'cult': ('D', 'No script of its own; a court in flight, known from Han reports of its envoys and defeats.',
           '无自有文字；流徙之庭，仅见于汉人所记其使节与败绩。', 'D4', 'lab')})
P('P01398-01', *AUTO, cells={
  'cult': ('D', 'No script of its own; Tanshihuai refused Han titles and a princess, and left no monument.',
           '无自有文字；檀石槐拒汉之封号与和亲，未留纪念物。', 'D4', 'lab')})
# ---- Western Han (anchor 1, the reign of Emperor Wu, is not touched)
P('P00124-04', *AUTO, cells={
  'tech': ('B', 'The cast-iron tools and state workshops of Qin stayed in use: frontier techniques kept, none added in these years.',
           '秦之铸铁工具与官营作坊沿用：前沿技术得以保持，此期未有增益。', 'D8', 'g31')})
P('P00124-05', '+ + + + 0',
  'Order: the Seven Kingdoms put down in three months (154); Administration and Law: registers, statutes, mutilation ended (167); Succession: two orderly transfers.',
  '秩序：七国之乱三月而平；行政与法令：户籍、律令，除肉刑（前167年）；更替：两度有序。', {
  'econ': ('A', 'Full granaries, strings of cash rotting in the treasury (Shiji) and a land tax of one-thirtieth: with Ptolemaic Egypt the richest state of its day.',
           '太仓之粟陈陈相因，贯朽不可校（《史记》），田租三十税一：与托勒密埃及并为当世最富。', 'D2', 'cmp'),
  'tech': ('B', 'Large private ironworks cast tools in moulds; the hemp-paper map of Fangmatan (c. 179-141 BCE) is the oldest paper known.',
           '民营大铁冶以范铸器；放马滩麻纸地图（约前179—前141年）为已知最早之纸。', 'D8', 'lab'),
  'soc': ('B', 'The lowest land tax of the dynasty, grain and cloth for the aged and thirty years of peace; no schools or relief granaries yet.',
          '田租为两汉最轻，赐高年粟帛，三十年无大战；尚无学校与常平仓。', 'D7', 'liva')})
P('P00124-06', '+ + + 0 +',
  "Order and Law: no revolt, statutes enforced; Administration: Xuan graded his governors by results; Integration: the Protectorate of the Western Regions (60 BCE).",
  '秩序与法令：无叛乱，律令行；行政：宣帝综核名实以考课守相；整合：置西域都护（前60年）。', {
  'econ': ('A', 'Some fifty million people, state iron and salt works and the Hexi and Tarim roads open: with Rome the largest economy of its day.',
           '人口约五千万，盐铁官营，河西与西域道通：与罗马并为当世最大之经济。', 'D2', 'cmp'),
  'mil': ('A', 'Broke the Xiongnu with the Wusun (71 BCE), set a Protector-General over the Tarim (60), received the chanyu (51): with Rome, the first army.',
          '联乌孙破匈奴（前71年），置西域都护（前60年），单于来朝（前51年）：与罗马并为最强之军。', 'D3', 'cmp'),
  'cult': ('A', "The Stone Canal council (51 BCE) settled the classics' readings and Huan Kuan recorded the salt and iron debate: East Asia's centre of letters.",
           '石渠阁会议（前51年）论定五经异同，桓宽录盐铁之议：东亚文教之中心。', 'D4', 'cmp'),
  'soc': ('A', 'Ever-normal granaries (54 BCE), repeated tax remissions and commandery schools feeding the recommendation system: among the best provision of its day.',
          '常平仓（前54年）、屡蠲租赋、郡国学校通于察举：当世最善之民生供给之一。', 'D7', 'cmp')})
P('P00124-07', '+ + 0 0 +',
  'Order: no civil war; Administration: 130,000 salaried officials and yearly registers kept working under weak emperors; Integration: the commanderies and the Protectorate held.',
  '秩序：无内战；行政：吏员十三万、岁上计簿，主弱而政不废；整合：郡国与西域都护皆守。', {
  'cult': ('A', 'Liu Xiang and Liu Xin catalogued the imperial library, Yang Xiong wrote, and the Academy taught 3,000 students: with Rome the era\'s centre of letters.',
           '刘向、刘歆校录中秘书，扬雄著述，太学弟子三千：与罗马并为当世文教中心。', 'D4', 'cmp')})
# ---- Eastern Han
P('P00147-01', '+ + + 0 +',
  'Order: peace inside his lands; Administration: the land survey of 39; Law: edicts freeing slaves enforced; Integration: all China back under commanderies by 36.',
  '秩序：境内安定；行政：度田（39年）、并省县邑；法令：免奴婢诏得行；整合：至36年天下复归郡县。')
P('P00147-04', '+ + + + +',
  'Order: thirty years without revolt; Administration and Law: registers, statutes eased under Zhang; Succession: two orderly transfers; Integration: the Ailao submitted (69).',
  '秩序：三十年无叛；行政与法令：户籍完备，章帝宽刑；更替：两度有序；整合：哀牢内附（69年）。', {
  'econ': ('A', 'The registered population rose to 43 million by 88 and Luoyang neared half a million: with Rome one of the two largest economies.',
           '至88年在籍人口增至四千三百万，洛阳近五十万：与罗马并为两大经济。', 'D2', 'cmp'),
  'cult': ('A', "Ban Gu's Hanshu, Wang Chong's Lunheng and the White Tiger Hall debates (79); Buddhism reached the court: East Asia's centre of letters.",
           '班固《汉书》、王充《论衡》、白虎观之议（79年）；佛教入于宫廷：东亚文教之中心。', 'D4', 'cmp')})
P('P00147-05', '0 + + 0 +',
  'Administration, Law and Integration: registers (53 million, 105), statutes and commanderies kept working under child emperors; Order ordinary: the Qiang war (107-118).',
  '行政、法令与整合：户籍、律令、郡县于幼主之世运转如常；秩序一般：羌乱（107—118年）。', {
  'econ': ('A', 'Fifty-three million registered people (105) and Luoyang of some 500,000: with Rome one of the two largest economies; the Qiang war drained the treasury.',
           '在籍五千三百万（105年），洛阳约五十万：与罗马并为两大经济；羌乱耗竭国库。', 'D1', 'rung'),
  'mil': ('A', 'Destroyed the Northern Xiongnu state (89-91); Ban Chao, then Ban Yong (from 123), held the Tarim: with Rome, the strongest army.',
          '灭北匈奴（89—91年）；班超、班勇（123年起）先后定西域：与罗马并为最强之军。', 'D1', 'rung'),
  'cult': ('A', "Xu Shen's Shuowen dictionary (100), Ban Zhao's completion of the Hanshu and Zhang Heng's rhapsodies: East Asia's centre of letters.",
           '许慎《说文解字》（100年）、班昭续成《汉书》、张衡之赋：东亚文教之中心。', 'D1', 'rung'),
  'tech': ('A', "Cai Lun's bark-and-rag paper (105) and Zhang Heng's water-driven armillary sphere and seismoscope (132): at the world frontier.",
           '蔡伦以树皮、敝布造纸（105年），张衡造水运浑象与地动仪（132年）：居世界前沿。', 'D1', 'rung')},
  srcs=('decrespigny_later_han',))
P('P00147-03', '- + 0 0 -',
  "Order and Integration weak: warlords held the south and west; Administration: Cao Cao's farm colonies (196) and appointment by ability in the north.",
  '秩序与整合为弱：南方、西方为群雄所据；行政：曹操于北方屯田（196年）、唯才是举。', {
  'cult': ('B', "Jian'an poetry: the three Caos and the Seven Masters at Ye, the model of later Chinese verse: one court's circle in a ruined land.",
           '建安文学：三曹与七子聚于邺，为后世诗歌所宗：残破之世一廷之文士。', 'D4', 'one')})
P('P01457-01', '0 0 0 0 0',
  'Tests ordinary on balance: Peng Chong held Yuyang and Ji for two years; his murder by household slaves (29) ended the state.',
  '五项大体一般：彭宠据渔阳、蓟二年；29年为家奴所杀，其国遂亡。')
P('P01447-01', *AUTO)
P('P00141-05', *AUTO, cells={
  'soc': ('C', "Gogukcheon's grain-loan law came in 194, at the phase's end; before it nothing above the ordinary is recorded.",
          '故国川王赈贷法行于194年，已届阶段之末；此前未见高于一般者。', 'D7', 'most')})
# ---- Pontic steppe
P('P02001-05', *AUTO, cells={
  'mil': ('D', 'Paid tribute to the Scythians of Crimea; unable to resist them, Paerisades V handed his realm to Mithridates VI (c. 109 BCE).',
          '向克里米亚斯基泰人纳贡；无力抵御，派里萨德斯五世举国让于米特里达梯六世（约前109年）。', 'D8', 'lab')})
P('P02002-03', *AUTO)
# ---- North Africa: Carthage
P('P00064-13', '+ + 0 + 0',
  "Order: fifty years of peace at home; Administration: Hannibal's audit (196) paid the indemnity without new taxes; Succession: yearly suffetes and judges.",
  '秩序：国内五十年安定；行政：汉尼拔清查财政（前196年），不加税而偿赔款；更替：苏菲特与法官年选。', {
  'econ': ('B', 'Offered to pay off the fifty-year indemnity in 191 and exported grain: a rich farming city that had lost its trade empire.',
           '前191年请一次偿清五十年赔款，并输出谷物：富庶之农业城邦，已失其贸易帝国。', 'D2', 'peer'),
  'cult': ('C', 'Punic letters and libraries went on (the books were given to the Numidian kings in 146); no work of these years is known.',
           '布匿文书与藏书如故（前146年书籍归努米底亚诸王）；未见此期之著作。', 'D4', 'row'),
  'tech': ('B', 'The circular war harbour with sheds for some 220 ships (Appian) dates from these years: harbour engineering of more than local note.',
           '环形军港设船棚约二百二十（阿庇安），建于此期：港口工程超出地方水平。', 'D8', 'lab')})
P('P00064-14', '0 0 0 - 0',
  'Succession weak: Hasdrubal had his rival killed in the senate house and ruled by terror; the city obeyed its commanders to the end.',
  '更替为弱：哈斯德鲁巴于元老院杀其政敌，以威制众；全城听命于将帅至终。', {
  'econ': ('D', "Blockaded by land and, from 147, by Scipio's mole across the harbour mouth: trade and food supply cut.",
           '陆路被围，前147年起西庇阿筑堤封港：贸易与粮道断绝。', 'D8', 'lab'),
  'tech': ('C', 'A fleet and a new harbour mouth were improvised with known techniques during the siege.',
           '围城中以旧有技术赶造舰队、另开港口。', 'D5', 'row')})
# ---- Kush
P('P00066-11', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): rulers are known from pyramids and a few inscriptions; no revolt or break is recorded.',
  '证据有限；五项无从判读（G5）：君主仅见于金字塔与少数铭文；未见叛乱或中断。', {
  'tech': ('C', 'Iron smelting at Meroë on a large scale: the ordinary toolkit of its age.',
           '麦罗埃大规模冶铁：为当世通行技术。', 'D5', 'row')})
P('P00066-12', '0 + 0 0 0',
  'Administration: a viceroy (pesto) and officials in Lower Nubia named in Meroitic texts; the record is otherwise thin: one strong test.',
  '行政：麦罗埃文所见下努比亚总督（pesto）与属官；此外记载甚少：仅一项为强。', {
  'mil': ('C', 'Raided Roman Egypt and, after Napata was sacked, won a peace without tribute (21 BCE); no later war is recorded in 270 years.',
          '袭罗马埃及，纳帕塔被毁后议和而免贡（前21年）；此后二百七十年未见战事。', 'D3', 'most'),
  'tech': ('C', 'Iron smelting, the ox-driven water wheel taken from Egypt and hafir reservoirs: adopted and adapted, the ordinary toolkit.',
           '冶铁、得自埃及之牛转水车与哈菲尔蓄水池：采用并改造，为通行技术。', 'D5', 'row'),
  'soc': ('C', "Natakamani's building is one reign in three centuries; no livelihood fact above the ordinary is recorded.",
          '纳塔卡玛尼之营建仅三百年中一朝；未见高于一般之生计事实。', 'D7', 'liv')})
# ---- The Ptolemies
P('P00108-05', '- + 0 0 -',
  'Order and Integration weak: Upper Egypt under native pharaohs for twenty years, Coele-Syria lost; Administration: nome officials and tax registers worked in the north.',
  '秩序与整合为弱：上埃及归本土法老二十年，柯里叙利亚失守；行政：北方州官与税册运转如常。', {
  'tech': ('B', "Apollonius of Perga's Conics and Eratosthenes' last years at the Museum: mathematics still ahead of the ordinary, amid revolt.",
           '佩尔格之阿波罗尼奥斯著《圆锥曲线论》，埃拉托色尼晚年仍在缪斯宫：叛乱之中数学仍领先于一般。', 'D5', 'sci')})
P('P00108-06', '0 + + - 0',
  "Administration and Law: nome officials, registers and the two court systems worked; Succession weak: the brothers' quarrel split off Cyrene (163).",
  '行政与法令：州官、籍册与两套法庭运转；更替为弱：兄弟相争，昔兰尼分出（前163年）。', {
  'tech': ('C', PTOLT[0], PTOLT[1], 'D5', 'lab')})
P('P00108-07', '- + + 0 0',
  'Order weak: civil war between Ptolemy VIII and Cleopatra II (132-124); Administration and Law: the registers worked and the amnesty decree of 118 restored titles.',
  '秩序为弱：托勒密八世与克娄巴特拉二世内战；行政与法令：籍册运转，前118年大赦令复其产权。', {
  'tech': ('C', 'The scholars were driven from Alexandria (145); irrigation and minting as before, no advance named.',
           '学者被逐出亚历山大里亚（前145年）；灌溉与铸币如旧，未见创新。', 'D5', 'lab')})
P('P00108-08', '0 + 0 - -',
  'Administration: the registers worked; Succession weak: mother and sons drove each other out; Integration weak: Cyrenaica willed away (96), Thebes sacked (88).',
  '行政：籍册运转；更替为弱：母子兄弟相逐；整合为弱：昔兰尼加遗赠于外，底比斯被毁（前88年）。', {
  'tech': ('C', PTOLT[0], PTOLT[1], 'D5', 'lab')})
P('P00108-09', '0 + 0 - -',
  'Administration: the registers worked; Succession weak: the king was driven out (58) and restored by a Roman army (55); Integration weak: Cyprus lost.',
  '行政：籍册运转；更替为弱：国王被逐（前58年），赖罗马军复位（前55年）；整合为弱：失塞浦路斯。', {
  'tech': ('C', PTOLT[0], PTOLT[1], 'D5', 'lab')})
P('P00108-10', '+ + 0 0 0',
  'Order: seventeen quiet years after the Alexandrian War (47); Administration: royal decrees and grain from the royal stores in the dearth of 43-41.',
  '秩序：亚历山大里亚战争（前47年）后十七年安定；行政：王令通行，前43—前41年荒歉时开王仓放粮。', {
  'cult': ('B', 'The Museum taught on and the temple of Dendera was built; Sosigenes\' calendar is counted under Technology: one of several Greek centres.',
           '缪斯宫讲学不辍，丹德拉神庙兴建；索西琴尼之历法计入科技：希腊诸中心之一。', 'D4', 'g31'),
  'tech': ('B', 'Sosigenes of Alexandria worked out the solar calendar that Caesar adopted (46 BCE): astronomy of more than local importance.',
           '亚历山大里亚之索西琴尼推定太阳历，为恺撒采用（前46年）：天文学超出地方水平。', 'D5', 'sci')})
# ---- Numidia and the Garamantes
P('P00123-01', '+ 0 0 0 +',
  'Order: fifty-five years without revolt; Integration: Massylii and Masaesyli joined under one king from the Moulouya to Cyrenaica.',
  '秩序：五十五年无叛；整合：马西利与马塞西利合于一王，自穆卢耶河至昔兰尼加。', {
  'econ': ('B', 'Masinissa turned herders into farmers (Polybius) and shipped grain to Rome and Delos.',
           '马西尼萨使牧民转事农耕（波利比乌斯），并运谷至罗马与提洛。', 'D8', 'reg'),
  'mil': ('B', "Rome's ally at Zama (202); took the coast towns and Great Plains from Carthage piece by piece under Rome's cover.",
          '扎马之役（前202年）为罗马之盟；借罗马之势逐步夺迦太基沿海诸城与大平原。', 'D8', 'reg'),
  'soc': ('C', 'The settling of herders as farmers is counted under Economy; no other livelihood fact is recorded.',
          '牧民定居务农已计入经济；未见其他生计事实。', 'D7', 'g31')})
P('P00123-02', '+ 0 0 0 0',
  'Order: thirty years of peace under Micipsa; the other tests ordinary: one strong test.',
  '秩序：米西普萨在位三十年安定；余项一般：仅一项为强。', {
  'econ': ('B', 'Grain sent to Roman armies and Italian traders settled at Cirta: a rich farming kingdom, not a hub.',
           '以谷物供罗马军，意大利商人居于锡尔塔：富庶之农业王国，非枢纽。', 'D2', 'peer'),
  'mil': ('C', 'Sent archers, slingers and elephants to the Roman armies in Spain; no war of its own.',
          '遣弓手、投石手与战象助罗马军于西班牙；无自身之战事。', 'D3', 'row'),
  'soc': ('C', 'Greek learning at court is counted under Culture; no livelihood fact above the ordinary is recorded.',
          '宫廷之希腊学术计入文化；未见高于一般之生计事实。', 'D7', 'g31')})
P('P00123-05', '0 0 0 - 0',
  'Succession weak: Hiempsal and Adherbal were murdered and the kingdom was divided (116); Jugurtha then kept his army and people for seven years.',
  '更替为弱：希延普萨尔、阿德赫巴尔相继被杀，国土被分（前116年）；此后朱古达统其军民七年。', {
  'mil': ('B', 'Jugurtha held off Roman armies for seven years by mobile war and bribery, then lost: a strong defence, not a leading power.',
          '朱古达以游击与贿赂拒罗马军七年，终败：防御有力，非领先之强权。', 'D3', 'peer')})
P('P00123-07', '0 0 0 0 0',
  "Tests ordinary on balance: Hiempsal II was restored by Pompey (81) and passed the throne to Juba I; little is recorded of the kingdom's working.",
  '五项大体一般：希延普萨尔二世赖庞培复位（前81年），传位于朱巴一世；其国政记载甚少。', {
  'mil': ('C', "Juba I destroyed Curio's legions on the Bagradas (49), one victory; his army was swept away at Thapsus (46).",
          '朱巴一世于巴格拉达斯河歼库里奥军团（前49年），仅此一胜；前46年塔普苏斯之役全军溃散。', 'D3', 'one'),
  'cult': ('C', "Hiempsal II's Punic books are known from one line of Sallust; no work survives.",
           '希延普萨尔二世之布匿文书仅见于撒路斯提乌斯一语；无作品传世。', 'D4', 'one')})
P('P02233-02', *AUTO, cells={
  'mil': ('C', 'The march to Agisymba was a Roman expedition (Julius Maternus) which the Garamantian king joined; raids of its own.',
          '远至阿吉辛巴之行系罗马人（尤利乌斯·马特努斯）之远征，加拉曼特王随行；自身仅有劫掠。', 'D3', 'row')})
# ---- South Asia
P('P00091-09', *AUTO, cells={
  'econ': ('B', 'A rice surplus in the dry zone and trade at the port of Mantai with India and the Roman world.',
           '旱区稻米有余，曼泰港与印度、罗马世界通商。', 'D8', 'g31')})
P('P00099-01', *AUTO)
P('P00110-04', *AUTO)
P('P00115-04', *AUTO)
P('P00125-01', *AUTO, cells={
  'tech': ('C', 'Town planning at Sirkap and portrait coins are counted under Culture and Economy; no technique of its own recorded.',
           '锡尔卡普之城市规划与肖像钱币分计入文化与经济；未见自身之技术。', 'D5', 'g31')})
P('P00125-03', *AUTO)
P('P00125-04', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): Menander is known from coins, a line of Strabo and the later Milindapañha.',
  '证据有限；五项无从判读（G5）：米南德仅见于钱币、斯特拉波一语及后出之《弥兰陀王问经》。', {
  'cult': ('B', 'Coins with the Buddhist wheel; the Milindapañha dialogue about him was written later: a king remembered, not a centre of letters.',
           '钱币有法轮；记其问答之《弥兰陀王问经》成书于后：为人所记之君，非文教中心。', 'D4', 'one'),
  'tech': ('C', 'Town planning at Sirkap and portrait coins are counted under Culture and Economy; no technique of its own recorded.',
           '锡尔卡普之城市规划与肖像钱币分计入文化与经济；未见自身之技术。', 'D5', 'g31')})
P('P00132-04', '0 0 0 0 0',
  'Tests ordinary on balance: the Hāthigumphā record shows officials and tax remissions under Kharavela alone; nothing is known before or after him.',
  '五项大体一般：象窟铭文所见官吏与蠲税仅限迦罗卫罗一朝；其前后皆无所知。', {
  'econ': ('C', "A canal extended and taxes remitted in Kharavela's thirteen recorded years; for the rest of 250 years nothing is known.",
           '迦罗卫罗有记载之十三年间展渠、蠲税；二百五十年之余皆无所知。', 'D2', 'most'),
  'mil': ('C', "Kharavela's campaigns against Magadha and the south fill thirteen years of 250; otherwise no war is recorded.",
          '迦罗卫罗征摩揭陀与南方仅二百五十年中十三年；此外未见战事。', 'D3', 'most')})
P('P00134-01', *AUTO, cells={
  'tech': ('C', 'Rock-cut caves and the Sanchi gateways are counted under Culture; iron tools and rice farming, the ordinary toolkit.',
           '石窟与桑奇塔门计入文化；铁器与稻作，为通行技术。', 'D5', 'g31')})
P('P00134-04', *AUTO)
P('P00136-04', *AUTO)
P('P00145-02', '0 0 0 0 -',
  'Integration weak: rival kings in Arachosia, Sakastan and Sindh after Gondophares; the Indian provinces went to the Kushans.',
  '整合为弱：冈多法勒斯之后阿拉霍西亚、塞斯坦与信德诸王并立；印度诸省归于贵霜。',
  srcs=('iranica_gondophares',))
P('P00148-01', '0 0 0 + +',
  'Succession: three transfers from father to son (Rabatak inscription); Integration: Bactria, Gandhara and Mathura held under satraps.',
  '更替：父子相承三传（罗巴塔克铭文）；整合：以总督统巴克特里亚、犍陀罗与秣菟罗。', {
  'econ': ('B', 'Held the roads from Bactria to the Indus ports; gold coinage and the height of the Roman trade came only under Vima Kadphises.',
           '控巴克特里亚至印度河诸港之道；金币与罗马贸易之盛至阎膏珍时方有。', 'D2', 'most'),
  'mil': ('B', 'Conquered Gandhara, the Punjab and Mathura from Sakas and Indo-Parthians; an army sent against Ban Chao (90) failed.',
          '取犍陀罗、旁遮普与秣菟罗于塞人、印度—帕提亚；90年遣军攻班超，无功而还。', 'D3', 'rungc'),
  'tech': ('C', 'Gold minting and the dynastic shrines are counted under Economy and Culture; no technique of its own recorded.',
           '铸金币与王朝神祠分计入经济与文化；未见自身之技术。', 'D5', 'g31')})
P('P00148-05', '+ 0 0 + +',
  'Order: a century without recorded civil war; Succession: Kanishka, Huvishka and Vasudeva in turn; Integration: satraps from Bactria to Mathura, Bactrian the language of rule.',
  '秩序：百年未见内战；更替：三王相继有序；整合：自巴克特里亚至秣菟罗置总督，以巴克特里亚语行政。', {
  'econ': ('A', 'Gold dinars in large issues, Roman, Indian and Chinese goods at Begram: the hub between Rome, Parthia and Han, one of four great powers.',
           '大量发行金币，贝格拉姆出罗马、印度、中国之货：罗马、帕提亚与汉之间枢纽，四大强国之一。', 'D1', 'rung'),
  'mil': ('B', "Kanishka's record claims the Ganges cities as far as Pataliputra; no rival of Rome's or Han's rank was beaten: arms regional.",
          '迦腻色伽铭文称有恒河诸城远至华氏城；未尝击败罗马、汉一级之敌：兵威限于区域。', 'D1', 'rung'),
  'cult': ('A', "The Gandhara and Mathura schools made the first Buddha images; Kushan monks carried Mahayana texts to Luoyang: with Rome and Han, a world centre.",
           '犍陀罗与秣菟罗两派始造佛像；贵霜僧人携大乘经至洛阳：与罗马、汉并为世界中心。', 'D1', 'rung'),
  'tech': ('B', "The Caraka medical compendium is linked by tradition to Kanishka's court; canals widened the Bactrian oases.",
           '相传《遮罗迦本集》出于迦腻色伽之廷；开渠拓展巴克特里亚绿洲。', 'D1', 'rung')},
  srcs=('britannica_kushan',))
P('P00149-01', *AUTO)
P('P00149-02', '+ + 0 0 0',
  'Order: a century of unbroken satrapal rule; Administration: the Junagadh record names a governor and a dam rebuilt without forced labour or new taxes.',
  '秩序：总督统治百年不断；行政：朱纳格特铭文载地方长官重修水坝，不征徭役、不加赋税。', {
  'econ': ('B', 'Dated silver coinage for two centuries and the port of Barygaza: a rich trading state of western India.',
           '纪年银币行用两百年，并有婆卢羯车港：西印度富庶之贸易国。', 'D8', 'g31'),
  'cult': ('B', "Rudradaman's Junagadh inscription (c. 150), the first long record in classical Sanskrit prose: one text.",
           '楼陀罗达曼朱纳格特铭文（约150年）为最早之长篇古典梵文散文：仅此一篇。', 'D4', 'one'),
  'tech': ('C', 'The Sudarśana dam was a Mauryan work repaired after a storm; no technique of its own recorded.',
           '善见湖坝为孔雀王朝旧工，风暴后重修；未见自身之技术。', 'D5', 'g42')})
P('P01372-01', *AUTO, cells={
  'tech': ('C', 'The rock-cut halls at Nasik are counted under Culture; no technique of its own recorded.',
           '纳西克石窟计入文化；未见自身之技术。', 'D5', 'g31')})
P('P01666-01', *AUTO)
P('P01671-01', *AUTO)
# ---- Rome (anchor 20, the Principate, is not touched)
P('P00089-02', '+ + + + +',
  'Order: no civil strife for 130 years; Administration: the five-yearly census; Law: praetors\' courts; Succession: yearly magistrates; Integration: Italy held even after Cannae.',
  '秩序：百三十年无内争；行政：五年一度户口调查；法令：裁判官法庭；更替：官职年选；整合：意大利不离。', {
  'econ': ('B', 'The denarius (211) and, after 201, Spanish silver and eastern booty; for its first sixty years a farming state at war.',
           '第纳尔银币（前211年），前201年后得西班牙之银与东方战利；前六十年为征战中之农业国。', 'D2', 'most'),
  'mil': ('A', 'Beat Carthage twice, then Macedon (168) and the Seleucids (190): order across the Mediterranean from 201, after sixty years of struggle.',
          '两败迦太基，继破马其顿（前168年）与塞琉古（前190年）：苦战六十年后，前201年起号令地中海。', 'D3', 'most'),
  'cult': ('B', 'Plautus, Ennius, Terence and Cato founded Latin letters on Greek models: read in Italy, not yet beyond.',
           '普劳图斯、恩尼乌斯、泰伦提乌斯与加图依希腊范式奠立拉丁文学：行于意大利，尚未及外。', 'D4', 'peer')})
P('P00089-06', '- + 0 - 0',
  "Order weak: the Gracchi killed, the Social War (91-87), Sulla's and Marius' marches on Rome; Succession weak: consulships seized by force; Administration: the provinces worked.",
  '秩序为弱：格拉古兄弟被杀，同盟战争，苏拉、马略进军罗马；更替为弱：以武力夺执政官；行政：行省运转。', {
  'econ': ('A', "Italy was the centre of Mediterranean trade and Asia's taxes were farmed from Rome: with Han China the richest economy of its day.",
           '意大利为地中海贸易中心，亚细亚税赋由罗马包收：与汉并为当世最富。', 'D2', 'cmp'),
  'mil': ('A', "Marius' legions destroyed Jugurtha, the Cimbri and Teutones; Sulla beat Mithridates in Greece: with Han, the first army of its day.",
          '马略军团灭朱古达、辛布里与条顿人；苏拉于希腊败米特里达梯：与汉并为当世最强之军。', 'D3', 'cmp')})
P('P00089-08', '0 + 0 0 +',
  "Administration: provinces taxed and armies paid from Spain to Syria; Integration: all Italy enrolled as citizens (70); Order ordinary: riots in Rome, the provinces quiet.",
  '行政：自西班牙至叙利亚征税养军；整合：全意大利登记为公民；秩序一般：罗马城骚乱，行省安定。', {
  'econ': ('A', "Pompey's eastern settlement nearly doubled the revenue; Delos, Puteoli and Ostia: with Han China the richest economy of its day.",
           '庞培东方之处置使岁入几近倍增；提洛、普特奥利与奥斯提亚：与汉并为当世最富。', 'D2', 'cmp'),
  'mil': ('S', 'Pompey cleared the sea of pirates in three months (67) and annexed Syria; Caesar conquered Gaul: one command from the Atlantic to the Euphrates.',
          '庞培三月肃清海盗（前67年），并叙利亚；恺撒征服高卢：一令行于大西洋至幼发拉底河。', 'D3', 's'),
  'cult': ('A', "Cicero, Lucretius, Catullus and Caesar: Latin prose and verse that the West read for two thousand years (origin credit).",
           '西塞罗、卢克莱修、卡图卢斯与恺撒：拉丁散文与诗歌，西方诵读两千年（原创之功）。', 'D4', 'cmp')})
P('P00089-09', '- + + 0 0',
  'Order weak: civil war across the empire from 49 to 45; Administration and Law: the calendar, grain rolls, courts and town charters reformed and enforced.',
  '秩序为弱：前49—前45年帝国全境内战；行政与法令：历法、粮册、法庭与市镇章程之改革得以施行。', {
  'mil': ('A', "Won at Pharsalus, Thapsus and Munda on three continents in four years: no army of the day matched Caesar's veterans.",
          '四年间胜于法萨卢斯、塔普苏斯与蒙达，转战三洲：当世无军可敌恺撒之老兵。', 'D3', 'cmp'),
  'cult': ('A', "Caesar's Commentaries, Sallust, Varro and Cicero's philosophical works (45-44): with Han, the era's centre of letters.",
           '恺撒《战记》、撒路斯提乌斯、瓦罗及西塞罗哲学诸篇（前45—前44年）：与汉并为当世文教中心。', 'D4', 'cmp'),
  'tech': ('B', 'The Julian calendar (46), worked out by Sosigenes and used in Europe for 1,600 years: one reform.',
           '儒略历（前46年）由索西琴尼推定，欧洲行用一千六百年：仅此一项。', 'D5', 'one')})
P('P00089-10', '- + - 0 0',
  'Order weak: civil wars in 44-42, 41-40, 36 and 32-30; Law weak: proscriptions and confiscations; Administration: taxes raised and veterans settled.',
  '秩序为弱：前44至前30年四度内战；法令为弱：公敌宣告与没收；行政：征税与安置老兵如常。', {
  'mil': ('A', 'Forty legions and two fleets fought at Philippi and Actium; Ventidius drove the Parthians from Syria (39-38); Egypt annexed (30).',
          '四十军团与两支舰队战于腓立比、亚克兴；文提狄乌斯逐帕提亚人出叙利亚；前30年并埃及。', 'D3', 'cmp'),
  'cult': ('A', "Virgil's Eclogues and Georgics, Horace's Satires and Epodes, Sallust's histories: with Han, the era's centre of letters.",
           '维吉尔《牧歌》《农事诗》、贺拉斯《讽刺诗》《长短句》、撒路斯提乌斯史著：与汉并为当世文教中心。', 'D4', 'cmp'),
  'soc': ('C', 'Some 2,300 proscribed, eighteen towns\' land seized for veterans and dearth in Rome under blockade: grave, but far under a tenth (G9.2).',
          '公敌宣告约二千三百人，夺十八城之地以授老兵，罗马被封锁而乏食：事重，然远不及十分之一（G9.2）。', 'D7', 'livd')})
P('P00142-04', '0 + + 0 +',
  'Administration and Law: governors, jurists and the tax system worked; Integration: no province lost; Succession ordinary: the wars of 193 did not break the state.',
  '行政与法令：总督、法学家与税制运转；整合：未失一省；更替一般：193年之争未使国家分裂。', {
  'econ': ('A', 'One currency and sea trade from Britain to Egypt, Rome a city of a million: with Han in collapse, the largest economy of the day.',
           '一种货币，海上贸易自不列颠至埃及，罗马城百万人口：汉既崩坏，为当世最大之经济。', 'D2', 'cmp'),
  'cult': ('A', 'The jurist Cervidius Scaevola taught at Rome and Lucian wrote his last works: Latin law and Greek letters read from Britain to Syria.',
           '法学家斯凯沃拉讲学于罗马，琉善成其晚作：拉丁法学与希腊文学行于不列颠至叙利亚。', 'D4', 'cmp'),
  'tech': ('A', "Galen's anatomy and medicine at Rome, concrete vaulting and geared water-mills: with China the frontier of its day.",
           '盖伦于罗马之解剖与医学，混凝土拱顶与齿轮水磨：与中国并居当世前沿。', 'D5', 'cmp')})
P('P00142-05', '0 + + - +',
  "Administration and Law: jurists as prefects, citizenship for all the free (212); Integration: no province lost; Succession weak: four emperors murdered (211-222).",
  '行政与法令：法学家任近卫长官，自由民皆得公民权（212年）；整合：未失一省；更替为弱：四帝被杀。', {
  'econ': ('A', 'Mediterranean trade under one currency, though pay rises debased the denarius: with Han gone, the largest economy of the day.',
           '一种货币下之地中海贸易，虽因增饷而银币贬值：汉既亡，为当世最大之经济。', 'D2', 'cmp'),
  'mil': ('A', 'Severus sacked Ctesiphon (198), added Mesopotamia and campaigned in Scotland: thirty-three legions, the first army of the day.',
          '塞维鲁破泰西封（198年），增设美索不达米亚行省，并征苏格兰：三十三军团，当世最强之军。', 'D3', 'cmp'),
  'cult': ('A', 'Papinian, Ulpian and Paul wrote the classics of Roman law, later the core of the Digest: read wherever Roman law ran.',
           '帕比尼安、乌尔比安与保罗著罗马法之经典，后为《学说汇纂》之核心：凡行罗马法处皆读之。', 'D4', 'cmp'),
  'tech': ('A', 'Concrete vaults over the Baths of Caracalla, window glass and geared water-mills: with China the frontier of building and mechanics.',
           '卡拉卡拉浴场之混凝土拱顶、窗玻璃与齿轮水磨：与中国并居营造与机械之前沿。', 'D5', 'cmp')})
# ---- The Balkans and the Aegean
P('P00097-02', *AUTO, cells={
  'cult': ('D', 'No writing in Illyrian; coins with Greek legends at Scodra and Lissus, otherwise known only from Greek and Roman authors.',
           '无伊利里亚文字；斯科德拉、利苏斯钱币用希腊文，余仅见于希腊、罗马作者。', 'D8', 'lab')})
P('P00117-03', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): its kings are named only in Macedonian and Roman war reports.',
  '证据有限；五项无从判读（G5）：其王仅见于马其顿、罗马之战报。', {
  'cult': ('D', NOWR[0], NOWR[1], 'D8', 'lab')})
P('P00117-04', *AUTO, cells={
  'cult': ('D', 'No writing of its own; after 167 even the names of its leaders are lost.',
           '无自有文字；前167年后其首领之名亦不传。', 'D8', 'lab')})
P('P00129-03', '0 0 0 0 +',
  'Integration: the Geto-Dacian peoples joined under one king from the Tisza to the Black Sea; it broke into four parts at his murder.',
  '整合：盖塔—达契亚诸部合于一王，自蒂萨河至黑海；其被弑后裂为四。')
P('P00129-04', '+ 0 0 0 +',
  'Order and Integration: the Dacian kingdoms reunited and held through two Roman wars, nobles and forts obeying until 106.',
  '秩序与整合：达契亚诸国复合，历两次罗马战争而不散，贵族与诸堡听命至106年。', {
  'tech': ('C', 'The forts were strengthened with engineers and engines lent by Rome under the peace of 89: adopted, not its own.',
           '依89年和约，罗马借予工匠与器械以固其堡：系采用，非自创。', 'D5', 'row')})
P('P02110-05', '+ + 0 0 0',
  'Order: no revolt in thirty years; Administration: Philip V reopened mines, raised harbour dues and moved settlers to rebuild the population.',
  '秩序：三十年无叛；行政：腓力五世重开矿山、增港税、徙民以实户口。', {
  'tech': ('C', HELL[0], HELL[1], 'D5', 'lab')})
P('P02115-03', '0 0 + + 0',
  'Law: one federal law, coinage and measures; Succession: a general elected yearly; Order ordinary: Sparta and Messene seceded and were forced back.',
  '法令：同盟法、钱币与度量衡划一；更替：将军年选；秩序一般：斯巴达、美塞尼脱盟而被迫复归。', {
  'cult': ('C', 'Polybius, its statesman, wrote his Histories as a hostage in Rome (G3); no other work of note.',
           '其政治家波利比乌斯为质于罗马而著《历史》（G3）；别无著名作品。', 'D4', 'g3')})
P('P02116-03', '+ + + + -',
  'Order, Administration, Law and Succession: no civil strife, sea law and courts, yearly prytaneis; Integration weak: Lycia in revolt throughout.',
  '秩序、行政、法令与更替：无内争，有海法与法庭，主席团年任；整合为弱：吕基亚始终叛乱。', {
  'econ': ('B', 'Harbour dues of a million drachmas a year (Polybius) and tribute from Caria and Lycia: the rich hub of Aegean trade.',
           '港税岁入百万德拉克马（波利比乌斯），并卡里亚、吕基亚之贡：爱琴海贸易之富庶枢纽。', 'D2', 'peer'),
  'mil': ('B', 'The best fleet of the Aegean policed piracy; on land it fought Lycian revolts for years without ending them.',
          '爱琴海最精之舰队巡剿海盗；陆上与吕基亚叛者相持多年而未能平定。', 'D8', 'lab'),
  'cult': ('B', 'A leading school of Hellenistic sculpture and of rhetoric: a regional centre of art and learning.',
           '希腊化雕塑与修辞之重要学派：区域性之艺术与学术中心。', 'D4', 'one'),
  'tech': ('B', 'Fast warships and dockyards closed to outsiders (Strabo): ship-building clearly ahead of the ordinary.',
           '战舰迅捷，船坞禁外人入内（斯特拉波）：造船明显领先于一般。', 'D8', 'reg'),
  'soc': ('C', 'The rich fed the poor by custom (Strabo); the Lycian subjects were in revolt: ordinary on balance.',
          '富者依俗赡养贫民（斯特拉波）；吕基亚属民叛乱：总体一般。', 'D8', 'lab')},
  srcs=('polybius_30_31_rhodes',))
P('P02116-04', '+ 0 + + 0',
  'Order: no civil strife in 125 years; Law: courts and sea law that Rome later borrowed; Succession: magistrates by yearly rule.',
  '秩序：一百二十五年无内争；法令：法庭与海法，后为罗马所采；更替：官职依规年任。', {
  'cult': ('B', 'Molon taught Cicero and Caesar rhetoric and Posidonius drew Roman pupils: a regional school of learning, as the B row has it.',
           '莫隆授西塞罗、恺撒修辞，波西多尼乌斯门下多罗马人：区域性学府，合于B档。', 'D4', 'peer'),
  'tech': ('B', 'Hipparchus observed at Rhodes (to c. 127 BCE): trigonometry, precession and a star catalogue; science without a lasting economic or military edge.',
           '喜帕恰斯观测于罗得岛（至约前127年）：三角学、岁差与星表；有科学而无持久之经济或军事优势。', 'D5', 'row')})
P('P02121-01', '0 0 0 0 0',
  'Tests ordinary on balance: Andriscus was accepted across Macedon and ruled it for a year; the phase is read on what it shows.',
  '五项大体一般：安德里斯库斯为马其顿全境所奉，在位一年；本阶段就其所见判读。', {
  'econ': ('C', 'One year of war in a land whose mines had reopened in 158; no breakdown is recorded.',
           '战事仅一年，其矿山已于前158年重开；未见经济崩坏。', 'D2', 'def'),
  'cult': ('C', 'A Greek kingdom with the ordinary cults and letters of its age; no work in its one year.',
           '希腊王国，祭仪与文字同于当世一般；一年之间无作品。', 'D4', 'def'),
  'soc': ('C', 'Opponents were killed or exiled; no famine or mass death is recorded.',
          '政敌被杀或流放；未见饥荒或大规模死亡。', 'D7', 'livd')})
P('P02478-02', *AUTO)
# ---- South Arabia
P('P00083-02', *AUTO, cells={'tech': ('C', SAYL[0], SAYL[1], 'D5', 'lab')})
P('P00135-04', *AUTO, cells={'tech': ('C', SAYL[0], SAYL[1], 'D5', 'lab')})
P('P00135-05', '0 + 0 0 +',
  'Administration: customs at Muza and a governor over the Azanian ports (Periplus); Integration: Himyar, Saba and Ma\'afir under one lawful king.',
  '行政：穆扎设关，并遣官治阿扎尼亚诸港（《周航记》）；整合：希木叶尔、赛伯邑与马阿菲尔同奉一合法之王。', {
  'econ': ('B', 'Muza traded myrrh and held the Azanian coast as far as Rhapta (Periplus): first in South Arabia, a link in the trade, not its hub.',
           '穆扎输出没药，并领阿扎尼亚海岸远至拉普塔（《周航记》）：南阿拉伯之首，为贸易之一环而非枢纽。', 'D1', 'rung'),
  'mil': ('B', 'Took Saba (c. 25 BCE) and ruled both peoples under one king, as the Periplus found them.',
          '约前25年取赛伯邑，以一王统两族，如《周航记》所见。', 'D1', 'rung'),
  'cult': ('C', 'Sabaic inscriptions and temples in the common South Arabian forms, dated by an era of its own; no work of note.',
           '赛伯邑文铭刻与神庙循南阿拉伯通行之式，用自有纪元；无著名作品。', 'D1', 'rungd'),
  'tech': ('C', 'Terraced highland farming with cisterns and small dams, as elsewhere in South Arabia; no work of its own recorded.',
           '高地梯田并蓄水池、小坝，同于南阿拉伯各地；未见自身之工程。', 'D1', 'rungd')},
  srcs=('periplus_schoff',))
P('P00135-06', *AUTO, cells={
  'cult': ('C', 'Sabaic inscriptions and temples in the common South Arabian forms; no work of note.',
           '赛伯邑文铭刻与神庙循南阿拉伯通行之式；无著名作品。', 'D4', 'row'),
  'tech': ('C', SAYL[0], SAYL[1], 'D5', 'lab')})
P('P01867-01', *AUTO, cells={
  'econ': ('C', 'New coinage at Marib and Sanaa; the Ghumdan palace is counted under Culture.',
           '马里卜与萨那新铸钱币；雾木丹宫计入文化。', 'D2', 'g31'),
  'cult': ('B', 'The many-storeyed Ghumdan palace at Sanaa, famed in later Arabic letters, and royal dedications at the Awwam temple.',
           '萨那之多层雾木丹宫为后世阿拉伯文学所称，并有阿瓦姆神庙之王室献铭。', 'D8', 'lab'),
  'tech': ('C', SAYL[0], SAYL[1], 'D5', 'lab')})
P('P01869-04', *AUTO, cells={'tech': ('C', SAYL[0], SAYL[1], 'D5', 'lab')})
P('P01870-02', *AUTO, cells={'tech': ('C', SAYL[0], SAYL[1], 'D5', 'lab')})
# ---- Anatolia, Armenia and the Levant
P('P00104-05', *AUTO, cells={
  'cult': ('C', 'The fire temple of Ganzak is attested only later (G4.2); nothing of these years is known.',
           '甘扎克火庙之记载晚出（G4.2）；此期无所知。', 'D4', 'g42')})
P('P00111-07', '+ + 0 + 0',
  'Order: no revolt in the old kingdom; Administration: governors over the lands won in 188 and a closed coinage; Succession: brother followed brother without strife.',
  '秩序：故地无叛；行政：前188年所得之地置总督，行封闭币制；更替：兄终弟及而无争。', {
  'econ': ('A', 'Silver mines, textiles, parchment and, after 188, the revenues of western Asia Minor, later Rome\'s richest province: with Egypt, the richest kingdom.',
           '银矿、织物、羊皮纸，前188年后并小亚细亚西部之赋（后为罗马最富之省）：与埃及并为最富之王国。', 'D2', 'cmp'),
  'cult': ('A', 'The Great Altar, a school of sculpture and a library of 200,000 rolls (Plutarch): with Alexandria one of the two centres of Greek learning.',
           '大祭坛、雕塑学派与藏书二十万卷之图书馆（普鲁塔克）：与亚历山大里亚并为希腊学术两大中心。', 'D4', 'cmp'),
  'tech': ('B', 'A pressure pipeline carried water to the citadel across a valley by siphon; parchment was made for books.',
           '以压力管道借虹吸越谷引水上卫城；制羊皮纸以为书。', 'D8', 'lab')})
P('P00111-03', '+ + 0 0 0',
  "Order: quiet until Aristonicus' rising (133); Administration: governors and the royal coinage as under Eumenes II.",
  '秩序：安定至阿里斯托尼库斯起事（前133年）；行政：总督与王室币制一如欧迈尼斯二世时。', {
  'econ': ('A', "Attalus III's treasure and royal lands, left to Rome (133), paid for the Gracchan programme: still with Egypt the richest kingdom.",
           '阿塔罗斯三世之库藏与王田遗赠罗马（前133年），足供格拉古之政：仍与埃及并为最富之王国。', 'D2', 'cmp'),
  'tech': ('C', 'The citadel pipeline was built under Eumenes II (G4.2); no advance is named in these years.',
           '卫城引水管道建于欧迈尼斯二世时（G4.2）；此期未见创新。', 'D5', 'g42')})
P('P00112-02', '0 + 0 0 +',
  'Administration: governors, garrisons and seventy-five treasuries (Strabo); Integration: Colchis, the Bosporus and Lesser Armenia held for forty years.',
  '行政：总督、戍军与七十五处府库（斯特拉波）；整合：科尔基斯、博斯普鲁斯与小亚美尼亚保有四十年。', {
  'mil': ('B', 'Overran Asia and Greece (88) with a large fleet, then lost three wars to smaller Roman armies: first round the Black Sea, not beyond.',
          '前88年以大舰队席卷亚细亚与希腊，继而三败于兵力较少之罗马军：称雄黑海，未及其外。', 'D3', 'peer'),
  'cult': ('C', 'Fine Greek portrait coins and a court of many tongues; no work of letters of its own survives.',
           '希腊式肖像钱币精美，宫廷通多种语言；无自身之文学作品传世。', 'D4', 'lab'),
  'tech': ('B', "Crateuas, the king's physician, drew an illustrated herbal, and the king's antidotes were studied by Pompey's doctors: pharmacology of note.",
           '御医克拉泰夫阿斯绘本草图谱，国王之解毒方为庞培之医者所研习：药学可称。', 'D5', 'sci')})
P('P00130-06', *AUTO, cells={
  'tech': ('C', 'The colossi and tumulus of Nemrut Dağ are counted under Culture; no technique of its own recorded.',
           '内姆鲁特山之巨像与陵冢计入文化；未见自身之技术。', 'D5', 'g31')})
P('P00131-02', *AUTO, cells={
  'econ': ('B', 'A temple city on the steppe road between Nisibis and Ctesiphon, rich in offerings and caravan dues.',
           '尼西比斯至泰西封草原道上之神庙城，富于供献与商队之税。', 'D8', 'lab'),
  'mil': ('C', "Held its walls against Trajan (117): a defence, without campaigns of its own.",
          '守城拒图拉真（117年）：属守御，无自身之征战。', 'D3', 'row'),
  'tech': ('C', 'The double walls are counted under Military; building in stone and brick as elsewhere in Mesopotamia.',
           '双重城墙计入军事；砖石营造同于两河各地。', 'D5', 'g31')})
P('P00131-04', *AUTO, cells={
  'econ': ('B', 'Severus coveted the treasures of its Sun temple (Dio): a rich caravan and pilgrim city.',
           '塞维鲁垂涎其太阳神庙之宝藏（狄奥）：富庶之商队与朝圣之城。', 'D8', 'lab'),
  'mil': ('C', 'Held its walls against Severus twice (198-199) and against Ardashir: a defence, without campaigns of its own.',
          '两拒塞维鲁（198—199年），又拒阿尔达希尔：属守御，无自身之征战。', 'D3', 'row'),
  'tech': ('C', 'The double walls are counted under Military; building in stone and brick as elsewhere in Mesopotamia.',
           '双重城墙计入军事；砖石营造同于两河各地。', 'D5', 'g31')})
P('P00137-04', '+ 0 0 0 0',
  'Order: thirty years without revolt until his son rose (66); the other tests ordinary under vassal kings: one strong test.',
  '秩序：三十年无叛，至前66年其子起事；余项一般，倚附庸诸王：仅一项为强。', {
  'econ': ('C', 'The Syrian cities were held for fourteen years and counted under Military; Tigranocerta was peopled by deportation.',
           '据叙利亚诸城十四年，计入军事；提格兰诺塞塔之民系强徙而来。', 'D2', 'g31'),
  'mil': ('B', 'Conquered from the Caspian to Syria (95-70); two great armies were routed by Lucullus\' small force (69-68): first among its neighbours.',
          '前95—前70年拓地自里海至叙利亚；两支大军为卢库卢斯之寡兵所溃（前69—前68年）：称雄一方。', 'D3', 'peer'),
  'cult': ('C', 'Tigranocerta was built with deported Greeks and hired actors (G3); no work of its own is known.',
           '提格兰诺塞塔以强徙之希腊人与雇来之伶人营建（G3）；未见自身之作品。', 'D4', 'g3')})
P('P00137-05', *AUTO)
P('P01401-06', *AUTO)
P('P01883-01', '0 0 + + +',
  'Law: federal courts with judges chosen by the league; Succession: a Lyciarch elected yearly; Integration: twenty-three cities voting by size (Strabo).',
  '法令：同盟法庭，法官由同盟选任；更替：同盟长年选；整合：二十三城按大小分配票数（斯特拉波）。')
P('P01884-03', *AUTO)
P('P01886-01', *AUTO, cells={
  'econ': ('B', 'Charax at the head of the Gulf struck its own silver from Hyspaosines (c. 127 BCE): the port between Babylonia and India.',
           '海湾北端之查拉克斯自希斯帕奥西尼斯起自铸银币（约前127年）：巴比伦尼亚与印度间之港。', 'D8', 'lab')})
P('P01886-02', *AUTO, cells={
  'econ': ('B', 'Pearls and Indian goods went up the rivers from Charax; an unbroken royal coinage.',
           '珍珠与印度货物自查拉克斯溯河而上；王室铸币不断。', 'D8', 'lab')})
P('P01886-03', *AUTO, cells={
  'econ': ('B', 'Palmyrene merchants kept agents at Charax and Forat for the sea trade with India, as their inscriptions record.',
           '帕尔米拉商人于查拉克斯、福拉特设代理以通印度海贸，见于其铭文。', 'D8', 'lab')})
P('P01888-02', *AUTO)
# ---- Parthia (rung: Mithridates II)
P('P00116-04', '0 0 0 + 0',
  'Succession: four kings of the house followed without war; Babylonia was newly won and briefly lost to Hyspaosines (127): one strong test.',
  '更替：王族四君相继无战；巴比伦尼亚新得，前127年一度失于希斯帕奥西尼斯：仅一项为强。', {
  'econ': ('B', "Seleucia on the Tigris and Babylonia's irrigated land came under Parthian rule from 141 BCE: rich provinces newly won.",
           '前141年起底格里斯河畔塞琉西亚与巴比伦尼亚灌溉之地归帕提亚：新得之富庶行省。', 'D2', 'g31'),
  'mil': ('A', 'Took Media and Babylonia and destroyed the army of Antiochus VII (129), ending Seleucid rule in the east: with Rome and Han, a first-rank army.',
          '取米底、巴比伦尼亚，歼安条克七世之军（前129年），终结塞琉古之东方统治：与罗马、汉同列一流之军。', 'D3', 'cmp'),
  'cult': ('B', 'The ivory rhytons and Greek-style statues of Old Nisa; kings styled "Philhellene" on a Greek coinage.',
           '旧尼萨之象牙来通与希腊式雕像；诸王于希腊文钱币上自称“爱希腊者”。', 'D8', 'lab'),
  'tech': ('C', PARTT[0], PARTT[1], 'D5', 'g31')})
P('P00116-05', '+ 0 0 0 +',
  'Order: thirty years without revolt, the Arab raids on Babylonia stopped; Integration: Characene, Armenia, Adiabene, Gordyene and Osroene bound as vassals.',
  '秩序：三十年无叛，阿拉伯人劫掠之患止；整合：查拉塞尼、亚美尼亚、阿迪亚贝尼、奥斯若恩等皆为附庸。', {
  'econ': ('B', "Tolls on the caravans between the Han envoys' road and Syria, with Babylonia's farms: a transit economy under vassal kings.",
           '征汉使之道至叙利亚间商队之税，并巴比伦尼亚之农：附庸诸王之下之过境经济。', 'D1', 'rung'),
  'mil': ('A', 'Recovered the east from the Saka, made Armenia a vassal and met Sulla on the Euphrates as an equal: with Rome and Han, first-rank.',
          '自塞人手中收复东境，使亚美尼亚为附庸，与苏拉会于幼发拉底河而礼相敌：与罗马、汉同列一流之军。', 'D1', 'rung'),
  'cult': ('B', 'First king to wear the Iranian tiara on his coins and to carve a relief at Behistun: a court style known within Iran.',
           '首位于钱币上戴伊朗高冠、并于贝希斯敦刻浮雕之王：宫廷风格行于伊朗。', 'D1', 'rung'),
  'tech': ('C', PARTT[0], PARTT[1], 'D1', 'rungo')},
  srcs=('britannica_mesopotamia_parthian',))
P('P00116-06', '0 0 0 - -',
  'Succession weak: rival kings from 91; Integration weak: seventy valleys, Atropatene and Gordyene went to Tigranes II.',
  '更替为弱：前91年起诸王并立；整合为弱：七十河谷、阿特罗帕特尼与戈尔迪耶尼归于提格兰二世。', {
  'cult': ('C', 'Coins in a debased Greek style; no work or monument of these years is known.',
           '钱币之希腊风格渐衰；未见此期之作品或纪念物。', 'D4', 'lab'),
  'tech': ('C', PARTT[0], PARTT[1], 'D5', 'g31')})
P('P00116-07', '0 0 0 - 0',
  'Succession weak: Orodes II and Phraates IV each took the throne by killing kin, and Tiridates twice drove Phraates out.',
  '更替为弱：奥罗德斯二世、弗拉特斯四世皆弑亲而立，提里达梯两度逐弗拉特斯。', {
  'econ': ('B', 'Ctesiphon and Seleucia taxed the silk caravans between Han and Syria: a rich transit economy, as under Mithridates II.',
           '泰西封与塞琉西亚征汉与叙利亚间丝绸商队之税：富庶之过境经济，如米特里达梯二世时。', 'D2', 'rungc'),
  'mil': ('A', "Destroyed Crassus' seven legions at Carrhae (53), overran Syria (40) and beat off Antony (36): the one power to defeat Roman field armies.",
          '卡莱之役歼克拉苏七军团（前53年），席卷叙利亚，击退安东尼（前36年）：唯一能败罗马野战军之强权。', 'D3', 'cmp'),
  'cult': ('B', "Orodes' court heard Euripides in Greek (53 BCE), and Babylon's scribes still kept their astronomical diaries.",
           '奥罗德斯之廷以希腊语演欧里庇得斯（前53年），巴比伦书吏仍续记天文日志。', 'D8', 'lab'),
  'tech': ('C', PARTT[0], PARTT[1], 'D5', 'g31')})
P('P00116-08', '0 0 0 - -',
  'Succession weak: kings sent from Rome and rivals unseated each other; Integration weak: Seleucia ruled itself in revolt for seven years (35-42).',
  '更替为弱：自罗马遣归之王与诸竞争者互相废立；整合为弱：塞琉西亚叛而自治七年（35—42年）。', {
  'econ': ('B', 'The caravan trade with Han China went on through the civil wars: a rich transit economy, as under Mithridates II.',
           '与汉之商队贸易历内战而不绝：富庶之过境经济，如米特里达梯二世时。', 'D2', 'rungc'),
  'cult': ('C', "Greek city life went on at Seleucia; no work or monument of the court is known.",
           '塞琉西亚之希腊城市生活如故；未见宫廷之作品或纪念物。', 'D4', 'lab'),
  'tech': ('C', PARTT[0], PARTT[1], 'D5', 'g31')})
P('P00116-09', '0 0 0 - 0',
  'Succession weak: from 105 Pacorus II, Osroes I and Vologases III reigned side by side as rivals; Vologases I had ruled unchallenged.',
  '更替为弱：105年起帕科罗斯二世、奥斯罗埃斯一世与沃洛加西斯三世并立；此前沃洛加西斯一世无人挑战。', {
  'econ': ('B', 'Trade with Rome, India and China (Gan Ying reached the Gulf, 97): a rich transit economy, as under Mithridates II.',
           '与罗马、印度、中国通商（甘英97年至海湾）：富庶之过境经济，如米特里达梯二世时。', 'D2', 'rungc'),
  'cult': ('B', 'Vologases I put Parthian script on the coins and, by Zoroastrian tradition, had the Avesta texts gathered.',
           '沃洛加西斯一世于钱币上用帕提亚文，据祆教传说曾命搜集《阿维斯塔》。', 'D8', 'lab'),
  'tech': ('C', PARTT[0], PARTT[1], 'D5', 'g31')})
P('P00116-10', '0 0 0 - 0',
  'Succession weak: the brothers Vologases VI and Artabanus IV fought for the throne from 213; Vologases IV had ruled for forty-four years.',
  '更替为弱：213年起沃洛加西斯六世与阿尔达班四世兄弟争位；沃洛加西斯四世曾在位四十四年。', {
  'cult': ('C', 'Coins with Parthian legends; no work or monument of the court is known in these years.',
           '钱币用帕提亚文；未见此期宫廷之作品或纪念物。', 'D4', 'lab'),
  'tech': ('C', PARTT[0], PARTT[1], 'D5', 'g31')})
# ---- The Nabataeans
P('P00126-02', '+ 0 + 0 0',
  'Order: forty-eight quiet years under Aretas IV; Law: the Hegra tomb deeds cite fines and copies lodged in the temple archive.',
  '秩序：阿雷塔斯四世在位四十八年安定；法令：赫格拉墓契载罚则，副本存于神庙档案。', {
  'econ': ('B', 'Petra and Hegra lived on the incense caravans from South Arabia to Gaza: one trade, richly taxed.',
           '佩特拉与赫格拉仰赖南阿拉伯至加沙之香料商队：仅一项贸易，征税甚丰。', 'D2', 'one'),
  'cult': ('B', 'The rock-cut tomb fronts of Petra and Hegra and a script that later gave rise to Arabic writing: distinctive forms, known in its neighbourhood.',
           '佩特拉与赫格拉之崖墓立面，及后来衍生阿拉伯字母之文字：形式独特，行于邻近。', 'D4', 'peer')})
P('P00126-03', *AUTO, cells={
  'tech': ('B', 'Dams, cisterns and runoff terraces carried farming into the Negev and the Hauran.',
           '筑坝、凿池并修径流梯田，使农耕拓入内盖夫与豪兰。', 'D8', 'lab')})
P('P00126-04', *AUTO, cells={
  'econ': ('B', 'The incense caravans at their height and Damascus held (85-72): one trade, richly taxed.',
           '香料商队极盛，并据大马士革（前85—前72年）：仅一项贸易，征税甚丰。', 'D2', 'one')})
# ================================================================ THE REST, BY RULE (Governance cells other than C)
Q('P00114-06', '- 0 0 0 -',
  'Order and Integration weak: Sogdia and Ai-Khanoum lost to the nomads, rival kings holding parts of southern Bactria.',
  '秩序与整合为弱：粟特与阿伊哈努姆失于游牧人，诸王分据巴克特里亚南部。')
Q('P01774-02', '0 0 0 - -',
  'Succession and Integration weak: two rival kunmi divided the people and murders were settled by Han envoys.',
  '更替与整合为弱：大小昆弥分其民而相争，弑杀之事由汉使裁决。')
Q('P02032-01', '+ 0 0 0 0',
  'Order: Maroboduus ruled for twenty-seven years without revolt until Catualda drove him out (19): one strong test.',
  '秩序：马罗博杜斯在位二十七年无叛，至19年为卡图阿尔达所逐：仅一项为强。')
Q('P00122-03', '0 0 0 - 0',
  'Succession weak: Lü Jia killed the child king and the queen mother (112); before that Zhao Mo and Zhao Yingqi ruled in order.',
  '更替为弱：前112年吕嘉杀幼主与太后；此前赵眜、赵婴齐相继有序。')
Q('P00122-04', '0 + 0 0 +',
  'Administration: the Qin commanderies and counties kept; Integration: Han settlers and Yue chiefs under one court.',
  '行政：沿用秦之郡县；整合：汉人与越人首领同奉一廷。')
Q('P00122-05', '+ + 0 0 +',
  'Order: forty-six years without revolt; Administration: commanderies and counties; Integration: Minyue, Western Ou and Luo bound as dependants.',
  '秩序：四十六年无叛；行政：郡县之制；整合：役属闽越、西瓯与骆。')
Q('P00144-01', '- - - 0 -',
  'Order weak: risings from 17; Administration and Law weak: offices renamed, salaries unpaid, coinage and land laws reversed; Integration weak: the Western Regions lost.',
  '秩序为弱：17年起群起；行政与法令为弱：屡易官名、吏禄不给、币制与田制反复；整合为弱：失西域。')
Q('P00147-06', '0 + 0 0 +',
  'Administration: the registers still counted 56 million (157) and taxed the empire; Integration: the commanderies held until 184.',
  '行政：157年户籍仍载五千六百万，赋税通行；整合：郡县保有至184年。')
Q('P00147-08', '- - 0 - -',
  'Order, Administration, Succession and Integration weak: an emperor deposed, the court held hostage, the provinces under warlords.',
  '秩序、行政、更替与整合皆弱：皇帝被废，朝廷受挟，州郡归于军阀。')
Q('P01439-01', '- 0 0 0 -',
  'Order and Integration weak: generals feuded at court and the commanders in the provinces broke away within two years.',
  '秩序与整合为弱：诸将争于朝，州郡将帅两年间相继自立。')
Q('P00091-07', '0 0 0 - 0',
  'Succession weak: a run of poisoned kings at the end (48-44 BCE); Vattagamani and his heirs had ruled in order before.',
  '更替为弱：末期（前48—前44年）诸王相继被毒杀；此前伐多伽摩尼及其嗣有序。')
Q('P01768-01', '- 0 0 - 0',
  'Order and Succession weak: five rulers in fourteen years, each killed by the next.',
  '秩序与更替为弱：十四年五易其主，皆为后继者所杀。')
Q('P02002-01', '0 0 0 - 0',
  'Succession weak: Asander killed Pharnaces (47) and Scribonius usurped (17); between them Asander ruled for thirty years.',
  '更替为弱：阿桑德杀法尔纳克斯（前47年），斯克里波尼乌斯篡位（前17年）；其间阿桑德在位三十年。')
Q('P00106-04', '- 0 0 - -',
  'Order, Succession and Integration weak: rival kings at war for most of these years; Judaea, Commagene and the cities broke away.',
  '秩序、更替与整合皆弱：诸王相攻几无宁岁；犹太、科马基尼与诸城相继自立。')
Q('P00133-01', '+ 0 0 0 +',
  'Order: thirty-eight years without civil war; Integration: Idumaea and Samaria absorbed, the Idumaeans brought under Jewish law.',
  '秩序：三十八年无内战；整合：并以土买与撒马利亚，以土买人归于犹太律法。')
Q('P00137-03', '0 + 0 0 +',
  'Administration: boundary stones of Artaxias marked village lands; Integration: the Armenian districts joined in one speech (Strabo).',
  '行政：阿尔塔什斯之界石划定村社田土；整合：亚美尼亚诸区合为同一语言（斯特拉波）。')
Q('P01883-02', '0 0 + + +',
  'Law: federal courts; Succession: a Lyciarch elected yearly; Integration: the cities voting by size as before.',
  '法令：同盟法庭；更替：同盟长年选；整合：诸城按大小投票如故。')
Q('P02113-02', '0 0 0 + -',
  'Succession: generals elected yearly; Integration weak: the Molossians went over to Perseus (170) and the league split.',
  '更替：将军年选；整合为弱：前170年摩罗西亚人投珀尔修斯，同盟分裂。')
Q('P00134-05', '0 + 0 0 0',
  'Administration: districts (āhāras) under appointed officers and registered land grants; the other tests ordinary: one strong test.',
  '行政：诸区（āhāra）置官，赐地有登记；余项一般：仅一项为强。', {
  'tech': ('C', 'The rock-cut halls of Karla and Nashik are counted under Culture; no technique of its own recorded.',
           '卡尔拉与纳西克石窟计入文化；未见自身之技术。', 'D5', 'g31')})
# rest phases that reach a top twelve once their neighbours are re-graded: the cell that carried them is read
Q('P00134-03', *AUTO, cells={
  'tech': ('C', 'The Amaravati limestone reliefs are counted under Culture; no technique of its own recorded.',
           '阿马拉瓦蒂石灰岩浮雕计入文化；未见自身之技术。', 'D5', 'g31')})
Q('P00125-05', *AUTO, cells={
  'tech': ('C', 'Town planning at Sirkap and portrait coins are counted under Culture and Economy; no technique of its own recorded.',
           '锡尔卡普之城市规划与肖像钱币分计入文化与经济；未见自身之技术。', 'D5', 'g31')})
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


# This half of E03 = phases with their mid-year from 200 BCE up to, not including, 220 CE, without the two anchors
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and -200 <= (int(p['start']) + int(p['end'])) / 2 < 220 and p['phase_id'] not in ANCHORS)
assert len(SCOPE) == 241, len(SCOPE)
assert len(FIRST) == 109, len(FIRST)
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
