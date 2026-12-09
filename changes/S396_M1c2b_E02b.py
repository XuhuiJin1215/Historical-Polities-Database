"""S396 — Stage M1c-2b: re-grade of the second half of ladder era E02 (phases with their mid-year from 500 to 200 BCE)
under rubric v4.0.

Scope (roadmap Stage M1, M1c; S393 D1-D12; S394; S395 D0 a: E02 in two sessions split at the mid-year 500 BCE).
232 phases of E02 have their mid-year from 500 BCE up to, not including, 200 BCE. Three of them are rubric anchors
whose lines are fixed in the rubric and are re-fixed with v4.1 at the M1c close (no. 19 P00041-02 Athens 479-404,
no. 9 P00085-02 Achaemenid 522-404, no. 7 P00105-02 Ashoka): they are not touched here. So 229 rows.
First set, all six dimensions read against the E02 rungs: 103 phases (the six rungs of this half besides the anchors,
every phase in a top 30 at a snapshot year, every A or S cell, the label-screen cells). The other 126 follow by rule.
Every touched row records rubric 4.0 and a note naming the session, the Governance tests and G8.3 result, each changed
or re-worded cell with its decision (D-number) and reason, and the source keys (Xuhui's standing instruction, S379).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S396-M1c2b-E02b.md):
  D1  The six rungs of this half, against sources. Ladder confirmed: Qin 316-221 (Tech B->A), Ptolemy I and II
      (Mil A->B), Sparta 479-404 (Mil A->B), Carthage 308-264, Monte Alban I and the Kuru republic (kept; Governance of
      Carthage A on four strong tests, of Sparta B, of Qin and Ptolemy A) | b: Carthage 308-264 Governance B
      (Administration read as ordinary).
  D2  Economy, the A test: A kept for Qi 386-284, Qin 221-210, Carthage 340-308, the Achaemenids 404-330, Alexander,
      Chandragupta, the Seleucids (3) and Ptolemy 246-205; A->B for Carthage 480-409, 409-340 and 241-218, Philip II,
      Ma'in, the Bosporus 389-310 and Rhodes; B->C for Chu 506-401; D->C for Sparta 222-210 | b: Rhodes kept at A.
  D3  Military, the A test: A or S kept for Philip II, Alexander (S), Seleucus I, Antiochus III, Chandragupta, Qin
      221-210 and Carthage 218-201; A->B for Sparta 404-371, Wei 403-369, the Nanda, Ptolemy 246-205, Antigonus and
      Demetrius, Pyrrhus, Syracuse (3) and Boeotia 371-362; B->C where the line is a defence or a subject fleet
      (Athens 404-378, Tyre, Sidon, Arwad, Syracuse 214-212) | b: Wei 403-369 and the Nanda kept at A.
  D4  Culture, the A test: S kept for Lu (Confucius) and Alexander; A kept for Athens (3), Qi 386-284, Seleucus I and
      Ptolemy 246-205; A->B for Athens 510-479, Chu 401-278, Han 262-230, Qin 221-210, the Seleucids 281-188 (2),
      Rhodes, Syracuse (2), Croton, Cyrene and the Scythians; B->C where the line is a guest, a native who worked
      elsewhere, one inscription or a fact of another dimension (13); D->C for five Greek states graded D on a stock
      line | b: Chu 401-278 and Croton kept at A.
  D5  Technology: A kept for Dionysius I, Philip II, Alexander, Ptolemy 246-205 and Syracuse 275-212 (2); Qin 221-210
      B->A with the rung; A->B for Carthage 264-241 and Antigonus and Demetrius; Croton C->B (its physicians, G3.1);
      B->C where the line was a stock line, a building, an attribution or a fact counted under Military (16) | b: the
      Hellenistic and South Arabian stock lines kept at B.
  D6  Governance, first set: every line in the five-test form, grade by G8.3: A->B 8 (Athens 404-378, Zheng, Han
      375-323, Wei 403-369, Carthage 480-409, Seleucus I, Ptolemy 246-205, the Achaean League 251-198; A kept for
      Athens 510-479, 378-338 and 338-322, Qin 356-316 and 221-210, Rome 367-264, Chandragupta); B->C 12; D->C
      Macedonia 323-294 | b: grades kept, lines re-worded only.
  D7  Social welfare: B needs a livelihood fact (G9): B->C for Athens 510-479, Zheng, Alexander and Magas; D needs
      chronic famine, deaths of a tenth or bondage of a large part (G9, G9.1, G9.2): D->C for Song 318-286, Sparta
      404-371 and 222-210, Pherae (2), the Deinomenids and Agathocles | b: kept.
  D8  Wording by rule, grade unchanged: regional yardsticks re-worded to the world frame (the S395 pattern, widened
      for this half: "technology of the region", "Greek states", "Hellenistic kingdoms", "Hellenistic Near East",
      "Cypriot city-kingdoms", "of the central plain"); A lines name their comparison; label and stock lines replaced
      by the phase's own fact.
  D9  The rest by rule (126 phases): Governance read on the five tests where it was not C (24 cells: B->C 7, D->C 2,
      15 kept; four D by 'institutions in name only'), C lines marked as such, D8 re-wordings; other cells kept; rows
      record rubric 4.0 | b: the rest keep grades and rubric version.
  D10 G4.6: no phase of this half is split here (documents only). Qin 316-221 meets the rule's third test (first on
      the 300 BCE board on works and victories of 260-246): its split at 256 BCE is proposed for the M1c close | b: split
      now, in a change script of its own.
  D11 versioning and deferrals (documents only).
Run from the repo root:  python changes/S396_M1c2b_E02b.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S396'
PART = 'M1c-2b'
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
 'one': ('rests on one trade, resource, craft, scholar or work: breadth not met (A test, 3).',
         '仅凭一项贸易、资源、工艺、学者或作品：广度未达（A的检验第3项）。'),
 'most': ('graded as it stood for most of its years; the height came briefly or at the end (G4.1).',
          '按多数年份之状况评定；高峰短暂或在末期（G4.1）。'),
 'later': ('the works that made it a world centre were made in a later phase (G4.2).', '使其成为世界中心之作品成于后一阶段（G4.2）。'),
 'lab': ("label or stock line replaced by the phase's own fact (G10).", '以本阶段事实替换标签或套语（G10）。'),
 'g31': ('one fact, one dimension: a building, voyage, tactic, institution or scholar is credited where it belongs (G3.1).',
         '一事一维：建筑、航行、战术、制度或学者各归其所属维度（G3.1）。'),
 'sci': ("a scholar's science or technique is credited under Technology (G3.1): clearly ahead of the ordinary.",
         '学者之科学或技术成就计入科技（G3.1）：明显领先于一般。'),
 'g3': ('a guest, an attribution or a native who worked elsewhere is not its own creation (G3).', '客居者、托名之作或出仕他国之本国人非其自创（G3）。'),
 'row': ('read against the row as written; no fact carries the higher grade.', '依该档原文判读；无事实支持较高等级。'),
 'def': ('the ordinary literate culture or economy of its age is C, the default; no fact carries D (G1, G5).',
         '当世一般之书面文化或经济为C（默认）；无事实支持D（G1、G5）。'),
 'liv': ('B needs a livelihood fact (G9); none above the ordinary.', '评B须有生计事实（G9）；未见高于一般者。'),
 'livd': ('D needs chronic famine, deaths of about a tenth or bondage of a large part of the people (G9, G9.1, G9.2); not shown.',
          '评D须长期饥荒、约十分之一人口死亡或大部分人口处于人身依附（G9、G9.1、G9.2）；未见。'),
 'rung': ('ladder rung of E02, confirmed against sources.', 'E02阶梯基准，经来源核对。'),
 'rungc': ('at the level of the E02 rung Qin 316-221, whose engineering and state workshops it continued (A test).',
           '与E02阶梯基准秦（前316—前221年）同级，承其工程与官营作坊（A的检验）。'),
 'orig': ('origin credit: the later influence counts for the phase in which the work was made (G3, G4.2).', '原创之功：后世影响计入作品成书之阶段（G3、G4.2）。'),
 'tests': ('read on the five tests (G8.3).', '依五项检验判读（G8.3）。'),
}
SOURCES = [
 ('britannica_ptolemy_ii', 'Encyclopaedia Britannica, "Ptolemy II Philadelphus" (article and summary, read through search extracts, S396)',
  'https://www.britannica.com/biography/Ptolemy-II-Philadelphus',
  'Ptolemy II extended his power by skilful diplomacy, developed agriculture and commerce and made Alexandria a leading centre of the arts and sciences; his wars with the Seleucids and Antigonids weakened his influence in the Aegean, and he dealt with reverses through diplomacy. Independent source for S396 D1 (Ptolemy I and II: Military B, Economy and Culture A).'),
 ('aristotle_politics_2_11', 'Aristotle, Politics 2.11 (1272b-1273b), on the constitution of Carthage, trans. B. Jowett (Fordham Ancient History Sourcebook; read through search extracts, S396)',
  'https://sourcebooks.web.fordham.edu/ancient/aristotle-carthage.asp',
  'Many of the Carthaginian institutions are excellent; the common people remain loyal to the constitution; Carthage has never had a rebellion worth speaking of nor been under a tyrant; the Hundred and Four are elected by merit; but if the bulk of the subjects revolted there would be no way of restoring peace by legal methods. Independent source for S396 D1 and D6 (Carthage: Governance).'),
 ('britannica_peloponnesian_war', 'Encyclopaedia Britannica, "Peloponnesian War" (summary) and "Ancient Greek civilization: The Peloponnesian War" (read through search extracts, S396)',
  'https://www.britannica.com/event/Peloponnesian-War',
  'The Athenian navy was destroyed at Aegospotami (405) with Persian help; it was Persian intervention on the Spartan side that ultimately settled the outcome of the whole war. Independent source for S396 D1 (Sparta 479-404: Military B).'),
 ('ebsco_monte_alban', 'EBSCO Research Starters, "Zapotecs Build Monte Albán" and "Zapotec" (read through search extracts, S396)',
  'https://www.ebsco.com/research-starters/anthropology/zapotecs-build-monte-alban',
  'Monte Albán, founded by the Zapotecs about 500 BCE, was the first and largest urban centre of the Oaxaca valley; its first urban phase (Monte Albán I) runs to about 200-100 BCE; hieroglyphs and the ritual calendar were carved there. Independent source for S396 D1 (Monte Albán I).'),
 ('whe_warring_states', 'M. Cartwright, "Warring States Period", World History Encyclopedia (read through search extracts, S396); with S. Schneewind, An Outline History of East Asia to 1200, 3.5 "Iron and Water" (LibreTexts)',
  'https://www.worldhistory.org/Warring_States_Period/',
  "The conquest of Shu (316 BCE) gave Qin its fertile farmlands; iron tools, drained marshes and irrigation canals raised productivity; iron replaced bronze in weapons after about 400 BCE, and Qin was 'exceptionally apt' at taking up such techniques (Schneewind, citing Cotterell). Independent source for S396 D1 (Qin 316-221: Economy and Technology A)."),
]
SOURCES += [
 ('baoshan_guo_jue', 'Guo Jue, "The Baoshan Cemetery, Jingmen, Hubei Province" (Database of Religious History, UBC Library) and Hubei Provincial Museum, "Baoshan Chu Manuscripts" (read through search extracts, S396)',
  'https://open.library.ubc.ca/cIRcle/collections/52387/items/1.0416040',
  'Tomb 2 at Baoshan is that of Shao Tuo, an official at the court of King Huai of Chu; its bamboo slips include administrative documents of the Chu royal court and local governments of seven years (323-317 BCE); 196 of the 278 inscribed slips are official judicial documents. Independent source for S396 D6 (Chu 401-278: Administration and Law).'),
 ('polybius_30_31_rhodes', 'Polybius, Histories 30.31, as reported in T. Mommsen, History of Rome 3.10 (ellopos.net; read through a search extract, S396)',
  'https://www.ellopos.net/elpenor/rome/3-10-third-macedonian-war.asp?pg=45',
  'The Rhodian customs dues, which had produced 1,000,000 drachmae a year, sank to 150,000 soon after Rome made Delos a free port (167 BCE). Independent source for S396 D2 (Rhodes 323-188: Economy).'),
]
RUNGS = {'P00060-11', 'P00108-01', 'P00064-09', 'P00058-08', 'P02432-01', 'P00032-05'}
ANCHORS = {'P00041-02', 'P00085-02', 'P00105-02'}   # anchors 19, 9 and 7: re-fixed with rubric v4.1, not here
NAMEONLY = set()                                    # Governance D by "institutions in name only" (G8.3)
TK = ': the ordinary toolkit of its age.'
TKZ = '，为当世通行技术。'
NOEV = ('Limited evidence; nothing places it above or below the ordinary.', '证据有限；无从判其高于或低于一般。')
ORD = ('Ordinary for the period.', '同期一般水平。')
ZHOU = ('Bronze casting, chariots and rammed-earth walls' + TK, '青铜铸造、战车与夯土城垣' + TKZ)
ZHOUW = ('Iron tools, bronze weapons and rammed-earth walls' + TK, '铁制农具、青铜兵器与夯土城垣' + TKZ)
ZHOUL = ('Limited evidence; iron tools and bronze weapons, the ordinary toolkit of its age.', '证据有限；铁制农具与青铜兵器，为当世通行技术。')
NOADV = ('The ordinary toolkit of its age; no advance recorded.', '当世通行技术；未见创新记录。')
GREEK = ('Bronze and iron working, shipbuilding and stone building' + TK, '青铜与铁器、造船与石构' + TKZ)
RULES = {
 ('tech', 'The ordinary bronze and iron technology of the region.'): ('Bronze and iron working' + TK, '青铜与铁器工艺' + TKZ),
 ('tech', 'The standard technology of the Zhou states.'): ZHOUW,
 ('tech', 'The standard bronze technology of the Zhou states.'): ZHOU,
 ('tech', 'Limited evidence; the standard technology of the Zhou states.'): ZHOUL,
 ('tech', 'Limited evidence; the standard bronze technology of the Zhou states.'): ZHOUL,
 ('tech', 'The usual technology of its region.'): NOADV,
 ('tech', 'The usual technology of its region and time.'): NOADV,
 ('tech', 'The ordinary bronze and iron technology of the Greek cities.'): GREEK,
 ('tech', 'Ordinary for Greek states.'): GREEK,
 ('tech', 'Standard Egyptian techniques of the period.'): ('Bronze and iron tools, stone building and basin irrigation' + TK, '青铜与铁制工具、石构与漫灌' + TKZ),
 ('tech', 'Nile valley farming, iron and copper working of the period.'): ('Nile valley farming with iron and copper working' + TK, '尼罗河谷农耕与铁、铜工艺' + TKZ),
 ('tech', 'Iron Age Gangetic technology: iron tools, wet rice and the Northern Black Polished Ware.'): ('Iron tools, wet rice and the Northern Black Polished Ware' + TK, '铁器、水稻与北方黑色磨光陶' + TKZ),
 ('tech', 'Limited evidence; standard Gangetic technology.'): ('Limited evidence; iron tools and rice farming, the ordinary toolkit of its age.', '证据有限；铁器与稻作，为当世通行技术。'),
 ('tech', 'Limited evidence; the standard technology of the region.'): ('Limited evidence; the ordinary toolkit of its age.', '证据有限；当世通行技术。'),
 ('tech', 'Limited evidence; ordinary for the region and time.'): ('Limited evidence; the ordinary toolkit of its age.', '证据有限；当世通行技术。'),
 ('tech', 'Iron working, chariots and walled towns standard for the region.'): ('Iron working, chariots and walled towns' + TK, '铁器、战车与城墙' + TKZ),
 ('tech', 'Wet-rice farming, bronze and iron: the ordinary technology of the region.'): ('Wet-rice farming, bronze and iron' + TK, '水稻农耕、青铜与铁器' + TKZ),
 ('soc', 'Ordinary for the Zhou states; no recorded relief or unusual burdens.'): ('Ordinary for the period; no recorded relief or unusual burdens.', '同期一般水平；无特别之赈济或苛役记载。'),
 ('econ', 'An ordinary agrarian economy of its region.'): ('An ordinary agrarian economy with local exchange.', '一般农业经济，有地方交换。'),
 ('econ', 'An ordinary agrarian economy of the central plain.'): ('An ordinary agrarian economy with local exchange.', '一般农业经济，有地方交换。'),
}
for _line in ('Ordinary for the region.', 'Ordinary for the Hellenistic Near East.', 'Ordinary for Greek states.',
              'Ordinary for Greek cities.', 'Ordinary for Hellenistic kingdoms.', 'Ordinary for the Cypriot city-kingdoms.',
              'Ordinary for the Hellenistic and Parthian Near East.', 'Ordinary for the region and period.'):
    RULES[('soc', _line)] = ORD
for _dim in ('econ', 'mil', 'cult', 'soc'):
    for _line in ('Limited evidence; ordinary for a Zhou fief.', 'Limited evidence; ordinary for a Zhou state.',
                  'Limited evidence; ordinary for its region.', 'Limited evidence; ordinary for the region.',
                  'Limited evidence; ordinary for the region and time.'):
        RULES[(_dim, _line)] = NOEV
# Governance C lines that carried a regional yardstick: the marked form by rule (D8, D9)
GOVC = {
 'Limited evidence; ordinary for a Zhou state.': ('Limited evidence; no test can be read (G5): known mainly from its ruler list.', '证据有限；五项无从判读（G5）：所知多限于世系。'),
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
GRC = ('A Greek city with the ordinary cults and letters of its age; no work of note.', '希腊城邦，祭仪与文字同于当世一般；无著名作品。')
# ================================================================ FIRST SET
# ---- South Asia: the Kuru republic (rung)
P('P00032-05', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): a clan assembly under a chief called Koravya in the Buddhist texts.',
  '证据有限；五项无从判读（G5）：佛典所见为部族会议，其首称俱罗婆。')
# ---- Athens (anchor 19, 479-404, is not touched)
P('P00041-06', '0 + + + +',
  'Administration and Integration: demes, ten tribes and the Council of 500 bound Attica; Law: courts and ostracism; Succession: yearly offices by rule.',
  '行政与整合：德谟、十部落与五百人议事会统合阿提卡；法令：法庭与陶片放逐；更替：年任官职依规。', {
  'cult': ('B', 'Attic red-figure pottery sold from Etruria to the Black Sea; tragedy began with Phrynichus and Aeschylus, its great works after 479.',
           '阿提卡红绘陶器远销伊特鲁里亚至黑海；悲剧始于弗里尼库斯与埃斯库罗斯，杰作在前479年后。', 'D4', 'later'),
  'soc': ('C', 'Citizen rights were widened, a political fact; the Laurion silver of 483 went to the fleet: no livelihood fact above the ordinary.',
          '公民权扩大属政治事实；前483年劳里昂银矿之利用于造舰：未见高于一般之生计事实。', 'D7', 'liv')})
P('P00041-08', '0 0 + + +',
  'Law: the code revised (403-399) and the amnesty kept; Succession: offices by lot and vote; Integration: Eleusis rejoined (401); civil war in 403.',
  '法令：修订法典并守大赦；更替：抽签与选举任官；整合：前401年厄琉息斯复归；前403年有内战。', {
  'mil': ('C', "Disarmed in 404; the walls were rebuilt with Persian money after Conon's Persian fleet won at Cnidus (394).",
          '前404年被解除武装；科农率波斯舰队胜于克尼多斯（前394年）后，以波斯之资重筑长墙。', 'D3', 'row'),
  'cult': ('A', "Plato's Academy (387), Isocrates' school, Aristophanes, Lysias and Xenophon: the first centre of Greek letters, read from Sicily to Cyprus.",
           '柏拉图学园（前387年）、伊索克拉底学校、阿里斯托芬、吕西阿斯、色诺芬：希腊文坛之首。', 'D4', 'cmp'),
  'tech': ('C', 'The Long Walls and ship sheds were rebuilt from 393 with the techniques of the century before.',
           '前393年起以前世纪之技术重建长墙与船坞。', 'D5', 'row'),
  'soc': ('B', 'Assembly pay (c. 400) and jury pay supported poor citizens; the Thirty had killed some 1,500 in 404-403 (G9.2).',
          '公民大会与陪审津贴扶助贫民；三十僭主于前404—前403年杀约一千五百人（G9.2）。', 'D8', 'lab')})
P('P00041-09', '+ + + + 0',
  "Order: forty years without civil strife; Administration: Eubulus' theoric fund and tax groups; Law: courts and law-revision boards; Succession: offices by lot and vote.",
  '秩序：四十年无内争；行政：欧布洛斯之观剧基金与纳税团；法令：法庭与修法委员会；更替：抽签与选举任官。', {
  'cult': ('A', "Plato's Academy with Aristotle, Isocrates, Demosthenes and Praxiteles: the leading centre of thought and letters of the Mediterranean world.",
           '柏拉图学园与亚里士多德、伊索克拉底、德摩斯梯尼、普拉克西特列斯：地中海世界思想与文学之首要中心。', 'D4', 'cmp'),
  'tech': ('C', 'The largest fleet of Greece was built with the shipyards and techniques of the century before; no advance recorded.',
           '希腊最大之舰队仍以前世纪之船坞与技术建造；未见创新。', 'D5', 'row')})
P('P00041-10', '+ + + + 0',
  "Order: no civil strife; Administration: Lycurgus' twelve-year control of the finances; Law: courts and the ephebic law; Succession: offices by lot and vote.",
  '秩序：无内争；行政：吕库古掌财政十二年；法令：法庭与埃弗比法；更替：抽签与选举任官。', {
  'cult': ('A', "Aristotle's Lyceum (335), Demosthenes and Lycurgus' stone theatre of Dionysus: still the school of the Greek world.",
           '亚里士多德吕克昂（前335年）、德摩斯梯尼与吕库古所建狄奥尼索斯石剧场：仍为希腊世界之学府。', 'D4', 'cmp'),
  'tech': ('B', "Quadriremes and, by 324, quinqueremes entered the fleet soon after their invention in the west; Philo's naval arsenal.",
           '四列桨舰及五列桨舰（至前324年）于西方发明后不久即入列；菲隆所建军械库。', 'D8', 'lab')})
# ---- Chu
P('P00044-03', '0 + + 0 0',
  "Administration and Law: the Baoshan slips (323-317) hold judicial and administrative records of court and local offices; Wu Qi's reforms were undone in 381.",
  '行政与法令：包山楚简（前323—前317年）载朝廷与地方之司法、行政文书；吴起变法于前381年被废。', {
  'cult': ('B', "Qu Yuan's Li sao and the Chu ci songs, with Chu lacquer and silk painting: a distinctive tradition resting on one great poet.",
           '屈原《离骚》与楚辞诸篇，并楚地漆器、帛画：传统独特，然系于一位大诗人。', 'D4', 'one')},
  srcs=('baoshan_guo_jue',))
P('P00044-07', '0 + 0 0 0',
  "Administration: counties under appointed governors; Order ordinary: Ying fell to Wu (506), Lord Bai's revolt (479) put down; one strong test.",
  '行政：县置县公由王任命；秩序一般：前506年郢都陷于吴，前479年白公之乱平定；仅一项为强。', {
  'econ': ('C', 'Recovered after 506: farming of the middle Yangtze and Huai with bronze and lacquer workshops; the conquests count under Military.',
           '前506年后恢复：长江中游与淮域之农业，并青铜、漆器作坊；兼并计入军事。', 'D2', 'g31')})
# ---- Qi
P('P00045-09', '+ + 0 0 0',
  'Order: a century without civil war until 284; Administration: King Wei judged his magistrates by results (Jimo and E).',
  '秩序：百年无内战，至前284年；行政：齐威王以实绩考课守令（即墨、阿）。', {
  'econ': ('A', "Linzi, of 70,000 households by the Shiji's count, was among the world's largest cities; salt, iron, silk and knife money.",
           '临淄据《史记》七万户，为当世世界最大城市之一；盐、铁、丝帛与刀币。', 'D2', 'cmp'),
  'cult': ('A', 'The Jixia Academy kept Mencius, Xunzi, Zou Yan and Shen Dao on state stipends: with Athens, one of the two schools of the age.',
           '稷下学宫以国家俸禄养孟子、荀子、邹衍、慎到：与雅典并为当世两大学府。', 'D4', 'cmp'),
  'tech': ('C', "Large iron foundries and mints inside Linzi's walls: the ordinary toolkit at scale; the Kaogongji is only attributed to Qi.",
           '临淄城内有大型冶铁与铸币作坊：通行技术而规模大；《考工记》仅托名齐国。', 'D5', 'g3')})
# ---- small Zhou states
P('P00047-07', '0 0 0 - 0',
  "Succession weak: Marquis Zhao was killed by his ministers (491); the other tests ordinary under Wu's and then Chu's shadow.",
  '更替为弱：前491年蔡昭侯为大夫所杀；余项一般，先后托庇于吴、楚。', {
  'mil': ('D', 'Moved to Zhoulai to shelter under Wu (493); annexed by Chu without a recorded fight (447).',
          '前493年迁州来以依吴；前447年为楚所灭，未见抵抗记载。', 'D8', 'lab')})
P('P00048-09', '+ + 0 0 0',
  'Order: the state rebuilt after the occupation of 314; Administration: ministers recruited from all states, five commanderies set over the north-east.',
  '秩序：前314年被占后重建国家；行政：招贤于列国，东北置五郡。', {
  'cult': ('C', "King Zhao's Golden Terrace drew Zou Yan and other guests; no work of Yan's own is known.",
           '燕昭王筑黄金台招邹衍等客卿；未见燕国自身之著作。', 'D4', 'g3')})
P('P00049-08', '0 0 0 - -',
  'Succession and Integration weak: Dukes Zhao and Ai died in exile and the Three Huan held their own walled towns; order kept by the Jisun.',
  '更替与整合为弱：昭公、哀公皆卒于外，三桓各据其邑；季孙氏维持秩序。', {
  'cult': ('S', 'Confucius and his disciples at Qufu, with the Lu annals: a teaching later adopted across China, Korea, Japan and Vietnam (origin credit).',
           '孔子及其门人在曲阜，并鲁《春秋》：其学后为中、朝、日、越所共尊（原创之功）。', 'D4', 's')})
P('P00052-08', '0 0 0 0 0',
  "Tests ordinary on balance: a ducal court at Puyang under Wei's shadow; little is recorded.",
  '五项大体一般：濮阳之公室，处魏之卵翼下；记载甚少。', {
  'mil': ('D', "Lost its lands piecemeal to Zhao and Wei and survived as Wei's client.",
          '土地渐为赵、魏所夺，依附于魏而存。', 'D8', 'lab'),
  'cult': ('C', 'Wu Qi and Shang Yang were born in Wey but worked for Wei, Chu and Qin; no work of its own is known.',
           '吴起、商鞅生于卫而仕于魏、楚、秦；未见卫国自身之著作。', 'D4', 'g3')})
P('P00052-09', *AUTO, cells={
  'mil': ('D', 'Reduced to the single county of Puyang; Wei killed Lord Huai and set up its own client (254).',
          '仅存濮阳一县；前254年魏杀卫怀君而另立其附庸。', 'D8', 'lab')})
P('P00053-07', '0 0 0 - 0',
  "Succession weak: the Huang lineage's coup (469) and ministers who made and unmade dukes; the other tests ordinary.",
  '更替为弱：前469年皇氏之变，卿大夫废立国君；余项一般。', {
  'cult': ('C', 'The peace conference of 546 is diplomacy; Mozi and his followers served Song only by tradition: ordinary output.',
           '前546年弭兵之会属外交；墨子及其徒仕宋仅见于传说：成就一般。', 'D4', 'g3')})
P('P00053-09', '0 0 0 0 0',
  'Tests ordinary on balance: King Yan ruled for decades without a recorded revolt; the record that blackens him was written by his enemies.',
  '五项大体一般：宋王偃在位数十年未见叛乱；贬斥之记载出于敌国。', {
  'soc': ('C', "No famine or mass death is recorded; King Yan's tyranny is a hostile tradition, and the partition of 286 is the phase's end.",
          '未见饥荒或大规模死亡；宋王偃之暴出于敌国传说，前286年被瓜分为本阶段之终。', 'D7', 'livd')})
# ---- Sparta
P('P00058-08', '0 0 + + 0',
  'Law: ephors and elders tried even kings (Pausanias, Pleistoanax); Succession: two royal lines by rule; Order ordinary: the helot revolt of 464.',
  '法令：监察官与长老会可审国王；更替：两王系依规继承；秩序一般：前464年黑劳士起义。', {
  'mil': ('B', 'The best infantry of Greece and head of the Peloponnesian League; won the war at sea only with a fleet paid by Persia (407-405).',
          '希腊最强之步兵、伯罗奔尼撒同盟之首；海上取胜全赖波斯出资之舰队（前407—前405年）。', 'D1', 'rung')},
  srcs=('britannica_peloponnesian_war',))
P('P00058-09', '0 0 + + 0',
  "Law: the ephors' courts; Succession: two royal lines by rule, Pausanias tried and exiled (395); Order ordinary: Cinadon's plot (399) foiled.",
  '法令：监察官之审判；更替：两王系依规，保萨尼阿斯受审流亡；秩序一般：基那敦之谋被破。', {
  'mil': ('B', 'Hegemon of Greece with garrisons and harmosts; Agesilaus campaigned in Asia (396-394), but the sea was lost at Cnidus (394).',
          '以驻军与总督称霸希腊；阿格西劳斯远征亚洲（前396—前394年），然前394年克尼多斯之败失制海权。', 'D3', 'peer'),
  'soc': ('C', "Citizen numbers fell and helotage bound most people (G9.1: against B and A); Cinadon's plot shows the strain; no famine.",
          '公民人数下降，黑劳士制束缚多数人口（G9.1：不得评B、A）；基那敦之谋见其紧张；无饥荒。', 'D7', 'livd')})
P('P00058-14', '- 0 0 - 0',
  "Order weak: ephors murdered twice and Chilon's rising (220-219); Succession weak: no kings for three years, then Lycurgus bought the throne.",
  '秩序为弱：监察官两度被杀，奇隆举事（前220—前219年）；更替为弱：三年无王，继而吕库古贿得王位。', {
  'econ': ('C', "Cleomenes' land reform was undone and Messenia long lost; no breakdown is recorded after Antigonus' mild settlement.",
           '克列奥美涅斯之土地改革被废，美塞尼亚久失；安提柯宽大处置后未见经济崩坏。', 'D2', 'def'),
  'cult': ('C', GRC[0], GRC[1], 'D4', 'def'),
  'soc': ('C', "Cleomenes' land allotments were undone; no famine or mass death is recorded in these years.",
          '克列奥美涅斯所分份地被收回；此数年未见饥荒或大规模死亡。', 'D7', 'livd')})
P('P00058-15', *AUTO, cells={
  'cult': ('C', GRC[0], GRC[1], 'D4', 'def')})
# ---- Qin
P('P00060-03', '+ + + 0 +',
  'Order, Administration, Law and Integration strong: thirty-six commanderies under salaried officials, one code and one script from the Ordos to Lingnan.',
  '秩序、行政、法令、整合皆强：三十六郡置俸禄之官，法令、文字自河套至岭南划一。', {
  'econ': ('A', 'One coinage, one set of measures and trunk roads joined the former Warring States into one market: with Ptolemaic Egypt the largest of its day.',
           '统一货币、度量衡并修驰道，合战国故地为一市场：与托勒密埃及并为当世最大。', 'D2', 'cmp'),
  'mil': ('A', "Some 300,000 men by the Shiji's count cleared the Ordos (215) while other armies took Lingnan: no state of 215 BCE fielded two such expeditions.",
          '据《史记》三十万众收河套（前215年），别军取岭南：前215年无他国能同时兴此两役。', 'D3', 'cmp'),
  'cult': ('B', "The small seal script imposed across China and the Terracotta Army; the schools' books were burnt (213): distinctive forms, not a centre of letters.",
           '小篆颁行全国，兵马俑；前213年焚百家之书：形式独特，然非文教中心。', 'D4', 'one'),
  'tech': ('A', 'The Lingqu contour canal (214), cast-iron tools and crossbow locks of standard parts from marked state workshops: at the world frontier.',
           '灵渠越岭运河（前214年）、铸铁工具与官营作坊勒名之标准弩机：居世界前沿。', 'D5', 'rungc')})
P('P00060-10', '+ + + 0 +',
  "Order and Law: one penal code enforced even on the heir's tutors; Administration: 41 counties under appointed officials; Integration: households registered under the court.",
  '秩序与法令：刑法一断，太子师傅亦受刑；行政：四十一县置令丞；整合：户籍直属朝廷。')
P('P00060-11', '+ + + 0 +',
  'Administration and Law: the Shuihudi statutes show salaried officials, audits and written rules; Order and Integration: Shu and the conquests ruled as commanderies.',
  '行政与法令：睡虎地秦律见俸禄官吏、考校与成文规章；秩序与整合：蜀地及新得之地皆置郡。', {
  'econ': ('A', 'Dujiangyan (c. 256) and the Zhengguo Canal (246) made Sichuan and Guanzhong the richest granaries of China: level with Ptolemaic Egypt.',
           '都江堰（约前256年）与郑国渠（前246年）使蜀地、关中成为中国最富之粮仓：可与托勒密埃及并列。', 'D1', 'rung'),
  'mil': ('A', "Destroyed Zhao's field army at Changping (260) and conquered six states in ten years (230-221): with Maurya's, the strongest army of its age.",
          '长平之战（前260年）歼赵军主力，十年灭六国（前230—前221年）：与孔雀王朝并为当世最强之军。', 'D1', 'rung'),
  'tech': ('A', "Li Bing's Dujiangyan weir, still in use, the 300-li Zhengguo Canal, cast iron and state-made crossbow locks: at the world frontier.",
           '李冰都江堰至今沿用，郑国渠三百里，铸铁与官造弩机：居世界前沿。', 'D1', 'rung')},
  srcs=('whe_warring_states',))
# ---- Carthage
P('P00064-06', '+ 0 + 0 0',
  'Order: no revolt or tyrant (Aristotle); Law: the court of the Hundred and Four set over the generals; Magonid generals still led the state.',
  '秩序：无叛乱亦无僭主（亚里士多德）；法令：设一百零四人法庭以督诸将；马戈家族诸将仍主国政。', {
  'econ': ('B', 'The trade hub of the western Mediterranean; inland Africa was farmed only from the fourth century, and it struck no coin yet.',
           '西地中海之贸易枢纽；非洲内地至前四世纪方垦殖，此时尚未铸币。', 'D2', 'peer'),
  'cult': ('C', 'Punic letters, cults and tophet stelae of the Phoenician tradition: ordinary output; the voyages are counted under Technology.',
           '布匿文字、祭仪与托菲特石碑承腓尼基传统：成就一般；远航计入科技。', 'D4', 'g31'),
  'tech': ('B', "Hanno's and Himilco's Atlantic voyages show ocean-going ships and navigation beyond any Mediterranean rival.",
           '汉诺与希米尔科之大西洋远航，见其远洋船舶与航海超出地中海诸国。', 'D8', 'lab')},
  srcs=('aristotle_politics_2_11',))
P('P00064-07', '0 0 + + 0',
  'Law: the Hundred and Four judged the generals; Succession: command left the Magonids (396) without civil war; Order ordinary: Libyan revolts (396, 379).',
  '法令：一百零四人法庭审诸将；更替：兵权离马戈家族而无内战；秩序一般：利比亚人两度起事。', {
  'econ': ('B', 'Sicilian tribute, African grain and the first coinage (c. 410, to pay mercenaries); plagues and Libyan revolts checked it.',
           '西西里贡赋、非洲谷物与始铸之币（约前410年，以饷佣兵）；瘟疫与利比亚人起事为其所累。', 'D2', 'peer'),
  'cult': ('C', 'Punic art took up Greek forms after the Sicilian wars: ordinary output of the Phoenician tradition.',
           '西西里战后布匿艺术吸收希腊形式：腓尼基传统之一般成就。', 'D4', 'row'),
  'tech': ('B', 'Siege towers and rams took Selinus and Himera (409); the quadrireme is credited to Carthage by Aristotle.',
           '以攻城塔与撞槌取塞利努斯、希梅拉（前409年）；亚里士多德称四列桨舰创于迦太基。', 'D8', 'lab')},
  srcs=('aristotle_politics_2_11',))
P('P00064-08', '+ 0 + + 0',
  "Order: no rebellion or tyrant, by Aristotle; Law: the Hundred and Four; Succession: suffetes elected yearly; Bomilcar's coup failed (308).",
  '秩序：无叛乱亦无僭主（亚里士多德）；法令：一百零四人法庭；更替：苏菲特年选；波米尔卡政变失败。', {
  'econ': ('A', 'Diodorus describes irrigated estates, vineyards and herds across Cape Bon (310); with the sea trade, one of the richest cities of its age.',
           '狄奥多罗斯记邦角半岛之灌溉庄园、葡萄园与畜群（前310年）；并海上贸易，为当世最富城市之一。', 'D2', 'cmp'),
  'cult': ('C', "Punic letters and cults of the Phoenician tradition, with Greek art taken up: ordinary output; Mago's treatise is counted under Technology.",
           '布匿文字与祭仪承腓尼基传统，兼采希腊艺术：成就一般；马戈农书计入科技。', 'D4', 'g31'),
  'tech': ('B', "Estate farming with irrigation and tree crops, set out in Mago's treatise (its date is uncertain); the round war harbour is later.",
           '庄园农业兼用灌溉与果树，见于马戈农书（年代未定）；圆形军港为后世所建。', 'D8', 'lab')},
  srcs=('aristotle_politics_2_11',))
P('P00064-09', '+ + + + 0',
  'Order: no revolt or tyrant (Aristotle); Law: the Hundred and Four; Succession: suffetes elected yearly; Administration: state-guaranteed trade and regular tribute.',
  '秩序：无叛乱亦无僭主；法令：一百零四人法庭；更替：苏菲特年选；行政：官方担保贸易并常征贡赋。', {
  'econ': ('A', 'The tin and silver trade of the west, irrigated African estates and one of the largest cities of the Mediterranean: beside Alexandria in wealth.',
           '西方之锡、银贸易，非洲灌溉庄园，地中海最大城市之一：财富可与亚历山大里亚并列。', 'D1', 'rung'),
  'mil': ('B', "The first navy of the western sea held western Sicily against Agathocles and Pyrrhus (278-276); no wider dominance.",
          '西地中海第一之海军，守西西里西部以拒阿加托克利斯与皮洛士（前278—前276年）；无更广之霸权。', 'D1', 'rung'),
  'cult': ('B', 'Punic language, cults and crafts spread from Africa to Sardinia, western Sicily and Iberia: a regional sphere of its own.',
           '布匿语言、祭仪与工艺自非洲传至撒丁、西西里西部与伊比利亚：自成区域文化圈。', 'D1', 'rung'),
  'tech': ('B', 'Its quinquereme was the model Rome copied in 260 (Polybius); irrigated estate farming ahead of its neighbours.',
           '其五列桨舰为罗马于前260年所仿（波利比乌斯）；灌溉庄园农业领先邻近。', 'D1', 'rung'),
  'soc': ('B', 'Aristotle: the poor were regularly sent out to the subject towns and made well off; the fleet gave steady work.',
          '亚里士多德：常遣贫民往属城而致富；舰队提供稳定生计。', 'D8', 'lab')},
  srcs=('aristotle_politics_2_11',))
P('P00064-10', '+ 0 + + 0',
  'Order: no revolt at home through a war of twenty-three years; Law: failed generals tried and crucified; Succession: offices filled yearly by rule.',
  '秩序：二十三年战争中本土无叛；法令：败将受审并处十字架刑；更替：官职年选依规。', {
  'tech': ('B', 'Warships built in series from timbers marked for assembly (the Marsala wreck): one technique, soon matched by Rome.',
           '战舰以标记构件成批组装（马尔萨拉沉船）：仅此一技，旋为罗马所及。', 'D5', 'one')})
P('P00064-11', '0 0 + 0 -',
  "Integration weak: Libyans, Utica and Sardinia's garrison rose in the Mercenary War (241-238); the Barcids then ruled Iberia almost on their own account.",
  '整合为弱：佣兵战争中利比亚人、乌提卡与撒丁驻军皆叛；其后巴卡家族几自主治理伊比利亚。', {
  'econ': ('B', 'Lost Sicily and Sardinia and paid 4,400 talents; recovered through the silver mines of Iberia: one resource.',
           '失西西里与撒丁并赔款四千四百塔兰特；赖伊比利亚银矿恢复：仅凭一项资源。', 'D2', 'one'),
  'cult': ('B', 'Barcid city foundations (Akra Leuke, New Carthage) carried Punic culture into Iberia.',
           '巴卡家族建城（白堡、新迦太基），布匿文化传入伊比利亚。', 'D8', 'lab')})
P('P00064-12', '+ + 0 + 0',
  "Order: no revolt in Africa until Scipio landed; Administration: armies kept in Italy, Iberia and Sicily for seventeen years; Succession: offices by rule.",
  '秩序：西庇阿登陆前非洲无叛；行政：十七年间供养意大利、伊比利亚、西西里诸军；更替：官职依规。', {
  'mil': ('A', "Hannibal's army crossed the Alps and held the field in Italy for fifteen years (Cannae, 216): with Rome's, the strongest force of its age.",
          '汉尼拔军越阿尔卑斯山，在意大利驰骋十五年（前216年坎尼）：与罗马并为当世最强之军。', 'D3', 'cmp'),
  'cult': ('C', "Hannibal's Greek historians Silenus and Sosylus were guests; Punic letters as before: ordinary output.",
           '汉尼拔之希腊史家西勒努斯、索绪罗斯为客卿；布匿文字如旧：成就一般。', 'D4', 'g3'),
  'tech': ('C', 'War elephants and combined arms are counted under Military; shipbuilding and farming as before: the ordinary toolkit of its age.',
           '战象与诸兵种合成计入军事；造船与农业如旧：为当世通行技术。', 'D5', 'g31')})
# ---- Zheng, Kush, Avanti
P('P00065-02', '0 + + 0 0',
  "Law: the penal code cast in bronze (536) and Deng Xi's bamboo code (501); Administration: fields and levies registered; Zichan governed only 543-522.",
  '法令：前536年铸刑书，前501年用邓析竹刑；行政：田洫、丘赋有册；子产执政仅前543—前522年。', {
  'econ': ('B', 'A trading state between Jin and Chu: Zichan upheld the ducal covenant protecting merchants (526) and re-surveyed the fields.',
           '介于晋、楚之商业之国：子产守先君与商人之盟（前526年），并重定田界。', 'D8', 'lab'),
  'soc': ('C', 'Zichan left the village schools open and eased levies for twenty of the 120 years; nothing above the ordinary after 522.',
          '子产不毁乡校、宽其赋役，仅二十年（全阶段一百二十年）；前522年后未见高于一般者。', 'D7', 'most')})
P('P00066-10', '0 0 0 + 0',
  "Succession: long reigns confirmed by Amun's oracle at Napata; the royal stelae record raids on Meroë and rebels in the north: one strong test.",
  '更替：国王长期在位，经纳帕塔阿蒙神谕确认；王碑记麦罗埃遭袭与北方叛乱：仅一项为强。')
P('P00075-02', '0 0 0 - 0',
  'Succession weak: the people deposed Pālaka for Āryaka; the other tests cannot be read from the Buddhist and Puranic stories.',
  '更替为弱：民众废波罗迦而立阿利耶迦；余项于佛典与往世书故事中无从判读。')
# ---- Macedonia
P('P00078-03', '0 0 0 - 0',
  "Succession weak: both kings murdered (317, 310) and Cassander's sons at war (297-294); Order ordinary: Cassander held Macedon firmly for nineteen years.",
  '更替为弱：两王被弑，卡山德诸子相争；秩序一般：卡山德稳据马其顿十九年。', {
  'cult': ('B', 'Cassander founded Thessalonica and Cassandreia, and Euhemerus wrote at his court; Theophrastus taught at Athens, not here.',
           '卡山德建塞萨洛尼基与卡山德里亚，欧赫迈罗斯著书于其廷；泰奥弗拉斯托斯讲学于雅典而非此地。', 'D8', 'lab'),
  'tech': ('B', "The torsion artillery and siege towers of Philip's and Alexander's engineers stayed in service; new cities on grid plans.",
           '腓力、亚历山大工匠所创扭力炮与攻城塔仍在役；新城依方格规划。', 'D8', 'lab')})
P('P00078-07', '+ + 0 0 +',
  "Order and Integration: Upper Macedon's princes absorbed into court and army; Administration: populations resettled in new towns, royal pages trained for office.",
  '秩序与整合：上马其顿诸侯纳入宫廷与军队；行政：徙民实新城，训王室侍从以任官。', {
  'econ': ('B', 'Pangaion gold, about 1,000 talents a year, and new towns in Thrace: wealth from one resource.',
           '潘盖翁金矿岁入约千塔兰特，并于色雷斯建新城：财富系于一项资源。', 'D2', 'one'),
  'mil': ('A', 'The sarissa phalanx with cavalry and a siege train beat Athens and Thebes at Chaeronea (338): the army that then took Persia.',
          '萨里沙长矛方阵配骑兵与攻城部队，胜雅典、底比斯于喀罗尼亚（前338年）：其后灭波斯者即此军。', 'D3', 'cmp'),
  'tech': ('A', "Philip's engineers under Polyidus built the great siege tower (helepolis) and brought in torsion artillery (c. 340): the frontier of siegecraft, with a lasting advantage.",
           '腓力之工匠在波吕伊多斯主持下造大型攻城塔并引入扭力弩炮（约前340年）：攻城术之前沿，优势持久。', 'D5', 'cmp')})
P('P00078-08', '0 + 0 0 +',
  'Administration: Persian satrapies kept, with army, treasury and governor in separate hands; Integration: no province lost; satraps purged in 324.',
  '行政：沿用波斯行省，军、财、政分掌；整合：未失一省；前324年清洗诸总督。', {
  'econ': ('A', "The tax lands of Persia from Egypt to Bactria, with its hoarded treasure coined on one Attic standard: the largest revenue of its age.",
           '波斯自埃及至巴克特里亚之赋税地，并以阿提卡币制铸其府藏：当世最大之岁入。', 'D2', 'cmp'),
  'mil': ('S', 'Destroyed the Persian Empire in eight years and reached the Indus: conquest across three continents that reordered power from Greece to India.',
          '八年灭波斯帝国并抵印度河：跨三洲之征服，重定希腊至印度之权力格局。', 'D3', 's'),
  'cult': ('S', 'Some twenty Alexandrias and Greek settlers from Egypt to Bactria began the Hellenistic world, which lasted three centuries across several civilisations.',
           '自埃及至巴克特里亚建亚历山大城约二十座并徙希腊人：开希腊化世界，历三百年而跨数文明。', 'D4', 's'),
  'tech': ('A', "The causeway at Tyre (332) with catapult towers at its head, and artillery carried on campaign: siegecraft at the world frontier, built on Philip's engineers.",
           '推罗之役（前332年）筑堤并于堤端立弩炮塔，炮械随军：攻城术居世界前沿，承腓力之工匠。', 'D5', 'cmp'),
  'soc': ('C', 'The Susa marriages and new cities are not livelihood facts; the armies lived off the lands they crossed: nothing above the ordinary.',
          '苏萨集体婚礼与新城非生计事实；大军就地取食：未见高于一般者。', 'D7', 'liv')})
# ---- South Arabia and Persia (anchor 9, 522-404, is not touched)
P('P00083-06', *AUTO, cells={
  'econ': ('B', "A share of the incense trade and the irrigated oasis of Marib, though the caravan lead passed to Ma'in and Qataban.",
           '分享香料贸易，并有马里卜灌溉绿洲；然商队之首已归马因与卡塔班。', 'D8', 'lab'),
  'cult': ('B', 'The Awam temple of Almaqah at Marib drew pilgrims from across South Arabia; a long series of Sabaic inscriptions.',
           '马里卜之阿瓦姆神庙（阿尔马卡）吸引南阿拉伯各地朝圣者；萨巴铭文连绵不绝。', 'D8', 'lab'),
  'tech': ('B', 'The Marib dam and its sluices were kept working and rebuilt in these centuries: flood irrigation on a scale rare anywhere.',
           '马里卜大坝及其水闸于此数百年间持续运作并重修：洪水灌溉之规模举世罕见。', 'D8', 'lab')})
P('P00085-03', '0 + + - -',
  'Administration and Law strong as before; Integration weak: Egypt lost for sixty years; Succession weak: Bagoas poisoned two kings (338, 336).',
  '行政与法令如前为强；整合为弱：失埃及六十年；更替为弱：巴戈阿斯毒杀两王（前338、前336年）。', {
  'econ': ('A', 'The tribute of twenty satrapies and the daric: still the largest treasury of its age, some 180,000 talents found by Alexander.',
           '二十行省之贡赋与大流克金币：仍为当世最大之府库，亚历山大所得约十八万塔兰特。', 'D2', 'cmp')})
# ---- Rome
P('P00089-04', '0 0 + + 0',
  'Law: the Twelve Tables (451-449) published the law; Succession: yearly colleges of magistrates by rule; Order ordinary: secessions of the plebs.',
  '法令：十二表法（前451—前449年）公布法律；更替：年任同僚制官职依规；秩序一般：平民撤离运动。', {
  'cult': ('C', 'Latin letters had barely begun; the Twelve Tables are counted under Governance; temples and cults of the Italic and Etruscan kind.',
           '拉丁文学尚未起步；十二表法计入治理；神庙与祭仪同于意大利、伊特鲁里亚之俗。', 'D4', 'g31'),
  'tech': ('C', 'Iron tools, stone walls and drains (the Servian wall after 390)' + TK,
           '铁器、石墙与沟渠（前390年后之塞尔维乌斯城墙）' + TKZ, 'D8', 'reg')})
P('P00089-05', '+ 0 + + +',
  'Order: the last secession (287) ended by law; Law: praetors and published procedure; Succession: yearly magistrates; Integration: colonies and graded citizenship held Italy.',
  '秩序：末次撤离以立法告终；法令：裁判官与公开程序；更替：年任官职；整合：殖民地与分等公民权。')
# ---- Thrace, Magadha, the Three Jin
P('P00090-02', '- 0 0 - -',
  "Order, Succession and Integration weak: three kings divided the realm at Cotys' murder (360) and fought each other until Philip took each in turn.",
  '秩序、更替、整合皆弱：前360年科提斯被弑，三王分国相攻，终为腓力各个击破。')
P('P00092-03', '0 0 0 0 0',
  "Tests ordinary on balance: a second capital at Vesālī; Kalashoka's ten sons are said to have ruled jointly; little else is recorded.",
  '五项大体一般：以吠舍离为陪都；相传迦罗阿育十子共治；余事少有记载。', {
  'econ': ('B', 'Rice lands, river trade and the iron of south Bihar made Magadha the richest Ganges state: first in a region without a world leader.',
           '稻田、河运与南比哈尔之铁使摩揭陀为恒河诸国最富：所在区域无世界领先者，居其首。', 'D8', 'lab')})
P('P00094-03', *AUTO, cells={
  'cult': ('B', "Han Fei's essays, the summa of Legalist thought, were written here and read by the king of Qin: one scholar.",
           '韩非之文集法家之大成，成于此而为秦王所读：仅一位学者。', 'D4', 'one')})
P('P00094-06', '+ + 0 0 0',
  "Order and Administration strong under Marquis Zhao (362-333): Shen Buhai checked officials' results against their charges; old and new laws stayed in conflict (Han Fei).",
  '秩序与行政于韩昭侯时（前362—前333年）为强：申不害循名责实以课群臣；新旧法令相抵（韩非）。')
P('P00095-07', '0 + 0 0 0',
  'Administration: the king carried the cavalry reform against his uncle and court (307); the other tests ordinary: one strong test.',
  '行政：前307年赵武灵王排公子成与群臣之议而行胡服骑射；余项一般：仅一项为强。', {
  'tech': ('C', 'Trousers, belts and mounted archery were taken from the steppe (counted under Military); otherwise iron tools and bronze weapons, the ordinary toolkit.',
           '胡服与骑射取自草原（计入军事）；此外铁制农具与青铜兵器，为通行技术。', 'D5', 'g31')})
P('P00096-05', '+ + 0 0 0',
  "Order and Administration: Marquis Wen's ministers Li Kui, Ximen Bao and Wu Qi governed by appointment; the 'Canon of Laws' is doubted as a forgery.",
  '秩序与行政：魏文侯任李悝、西门豹、吴起分治；《法经》疑为后世伪托。', {
  'econ': ('B', "Li Kui's programme of intensive farming ('full use of the land') raised yields: the first state of China in wealth around 400.",
           '李悝“尽地力之教”提高产量：前400年前后为中国诸国之首富。', 'D8', 'g31'),
  'mil': ('B', "Wu Qi's picked infantry took Hexi from Qin: the best army among the Chinese states, hegemony among its neighbours.",
          '吴起之武卒夺秦河西：中国诸国中最强之军，称雄邻近。', 'D3', 'peer'),
  'soc': ('B', "Li Kui's level-price granaries bought grain in good years and sold in bad; Ximen Bao ended human sacrifice to the river at Ye.",
          '李悝平籴法丰年籴、歉年粜；西门豹于邺革除河伯娶妇。', 'D8', 'g31')})
P('P00096-07', *AUTO)
# ---- Illyria
P('P00097-01', *AUTO, cells={'cult': ('D', NOWR[0], NOWR[1], 'D8', 'lab')})
P('P00097-03', *AUTO, cells={'cult': ('D', NOWR[0], NOWR[1], 'D8', 'lab')})
# ---- India and Iran (anchor 7, Ashoka, is not touched)
P('P00102-03', '0 + 0 0 +',
  'Administration: regular taxes, coinage and standard measures filled a famous treasury; Integration: the Ganges kingdoms brought under one king.',
  '行政：常税、铸币与标准量器充实其著名府库；整合：恒河诸国归于一王。', {
  'mil': ('B', 'Greek reports give 200,000 foot and thousands of elephants, first on the Ganges; it met no power of the first rank: strength known by report.',
          '希腊人传其步兵二十万、战象数千，为恒河之首；未与一流强国交锋：军力仅见于传闻。', 'D3', 'peer')})
P('P00104-04', *AUTO, cells={
  'cult': ('C', 'Limited evidence; later tradition makes Ganzak a Zoroastrian centre, but nothing of these years survives.',
           '证据有限；后世传说以甘扎克为祆教中心，然此期无物存世。', 'D4', 'row')})
P('P00105-01', '+ + 0 + +',
  'Administration: city boards and district officers described by Megasthenes; Order and Integration: one rule from Bengal to Arachosia; Succession: Chandragupta to Bindusara unopposed.',
  '行政：麦加斯梯尼所记之城市委员会与地方官；秩序与整合：自孟加拉至阿拉霍西亚一统；更替：父子相承无争。', {
  'econ': ('A', 'State workshops, mines and the trunk road from Pāṭaliputra to Taxila, seen by Megasthenes: with the Seleucid and Ptolemaic kingdoms, a leading economy.',
           '麦加斯梯尼所见之官营作坊、矿山与华氏城至呾叉始罗之大道：与塞琉古、托勒密并为领先经济体。', 'D2', 'cmp'),
  'mil': ('A', 'Took the Nanda realm and the Indus lands and won Arachosia and Gedrosia from Seleucus I for 500 elephants: the equal of the Successors.',
          '取难陀故地与印度河流域，以五百战象自塞琉古一世得阿拉霍西亚与格德罗西亚：与继业者诸王相匹敌。', 'D3', 'cmp'),
  'tech': ('B', "Pāṭaliputra's timber rampart with 570 towers (Megasthenes) and the Sudarshana reservoir in Gujarat: works on a rare scale.",
           '华氏城木构城垣有塔五百七十（麦加斯梯尼），并古吉拉特之苏达尔沙那水库：工程规模罕见。', 'D8', 'g31')})
P('P00105-03', '0 0 0 - -',
  'Succession and Integration weak: the empire divided, six kings in forty-seven years, the north-west and south lost; the core held until 185.',
  '更替与整合为弱：帝国分治，四十七年六王，西北与南方尽失；核心区维持至前185年。')
# ---- Seleucids
P('P00106-01', '0 + 0 + +',
  'Administration: satrapies, mints and the Seleucid era; Succession: Antiochus made co-king (292); Integration: the upper satrapies held from Seleucia; Order ordinary: constant war.',
  '行政：行省、铸币厂与塞琉古纪元；更替：立安条克为共治王；整合：控上行省；秩序一般：战事不断。', {
  'econ': ('A', 'Babylonia, Syria and western Iran under one Attic-standard coinage, with Seleucia on the Tigris a new trade capital: a leading economy.',
           '巴比伦尼亚、叙利亚与伊朗西部通行阿提卡币制，底格里斯河畔塞琉西亚为新商都：领先经济体。', 'D2', 'cmp'),
  'mil': ('A', 'Won the east to the Jaxartes (311-303), then Ipsus (301) and Corupedium (281): the widest conquests of the Successors.',
          '东取至药杀水，继胜伊普苏斯（前301年）与库鲁佩狄翁（前281年）：继业者中征服最广。', 'D3', 'cmp'),
  'cult': ('A', 'Antioch, Seleucia on the Tigris and dozens of Greek cities from Syria to Bactria planted Greek civic culture across Asia (origin credit).',
           '安条克、底格里斯河畔塞琉西亚及叙利亚至巴克特里亚数十希腊城市，植希腊城邦文化于亚洲（原创之功）。', 'D4', 'orig'),
  'tech': ('B', 'Grid-planned city foundations on a scale not seen before, with the harbour works of Seleucia Pieria.',
           '方格规划之建城规模空前，并有塞琉西亚·皮埃里亚之港口工程。', 'D8', 'g31')})
P('P00106-05', '0 + 0 - -',
  'Administration strong: satraps, mints and city officials; Succession weak: the War of the Brothers (c. 241-236); Integration weak: Bactria, Parthia and Pergamon lost.',
  '行政为强：总督、铸币厂与城市官员；更替为弱：兄弟之战；整合为弱：失巴克特里亚、帕提亚与帕加马。', {
  'econ': ('A', 'Babylonia and Syria, with the Gulf and Royal Road trade to the Mediterranean, kept it among the richest states though Bactria and Parthia seceded.',
           '巴比伦尼亚与叙利亚，并波斯湾与御道通地中海之贸易，虽失巴克特里亚、帕提亚，仍居最富之列。', 'D2', 'cmp'),
  'cult': ('B', "Berossus' Babyloniaca and Aratus at court; Antioch was not yet a centre to set beside Alexandria.",
           '贝罗索斯《巴比伦尼亚志》与阿拉托斯居于宫廷；安条克尚不足与亚历山大里亚并列。', 'D4', 'peer')})
P('P00106-06', '+ + 0 0 +',
  'Order: Molon and Achaeus crushed; Administration: governors and high priests by province; Integration: the east and Coele-Syria recovered.',
  '秩序：平莫隆与阿凯奥斯；行政：各省置总督与大祭司；整合：收复东方与柯里叙利亚。', {
  'econ': ('A', "Babylonia, Syria and from 200 Coele-Syria, with the eastern tribute renewed (212-205): revenue beside Ptolemaic Egypt's until Apamea.",
           '巴比伦尼亚、叙利亚及前200年后之柯里叙利亚，东方贡赋复通：岁入可与托勒密埃及并列。', 'D2', 'cmp'),
  'mil': ('A', 'The eastern expedition to Bactria and India (212-205) and Panium (200): the first power of Asia, though beaten at Raphia and by Rome (190).',
          '东征巴克特里亚与印度，胜于帕尼翁（前200年）：亚洲第一强国，虽败于拉菲亚与罗马。', 'D3', 'cmp'),
  'cult': ('B', 'Euphorion at the library of Antioch and continued city foundations: a regional centre beside Alexandria and Pergamon.',
           '欧福里翁主安条克图书馆，建城不辍：区域中心，次于亚历山大里亚与帕加马。', 'D4', 'peer'),
  'tech': ('B', 'Babylonian mathematical astronomy went on at Babylon and Uruk under the kings; cataphracts and elephants are counted under Military.',
           '巴比伦数理天文学于巴比伦、乌鲁克在诸王治下延续；铁甲骑兵与战象计入军事。', 'D8', 'g31')})
# ---- Ptolemies
P('P00108-01', '+ + + + 0',
  "Order: no revolt in Egypt; Administration: nomes under the dioiketes' papyrus bureaucracy; Law: royal ordinances and courts; Succession: co-regency (285); Cyrenaica lost to Magas.",
  '秩序：埃及无叛；行政：诸州隶于财政大臣之纸草官僚；法令：王令与法庭；更替：前285年共治。', {
  'econ': ('A', "The grain of the Nile, royal monopolies and Alexandria's harbour: the wealthiest of the Successor kingdoms, by ancient and modern count.",
           '尼罗河之谷物、王室专营与亚历山大港：继业者诸国中最富，古今所计皆然。', 'D1', 'rung'),
  'mil': ('B', 'The largest fleet of the age held Cyprus and the Aegean islands, but lost at Cos and failed against Antigonids and Seleucids on land.',
          '当世最大之舰队据塞浦路斯与爱琴诸岛，然败于科斯，陆上不敌安提柯、塞琉古两朝。', 'D1', 'rung'),
  'cult': ('A', 'The Museum and Library under Zenodotus and Callimachus and the Septuagint made Alexandria the first centre of Greek letters.',
           '缪斯宫与图书馆（泽诺多托斯、卡利马科斯）及七十士译本，使亚历山大里亚成为希腊文学之首要中心。', 'D1', 'rung'),
  'tech': ('A', "Euclid's Elements, Herophilus' anatomy, Ctesibius' pumps and the Pharos, some 100 m high: the frontier of science and engineering.",
           '欧几里得《几何原本》、希罗菲卢斯之解剖、克特西比乌斯之泵与高约百米之法罗斯灯塔：科学与工程之前沿。', 'D1', 'rung')},
  srcs=('britannica_ptolemy_ii',))
P('P00108-04', '0 + + 0 0',
  "Administration and Law strong as before; Order ordinary: native unrest (245) and revolt from 217; Succession ordinary: Ptolemy IV's kin murdered (221).",
  '行政与法令如前为强；秩序一般：土著骚动，前217年后起事；更替一般：托勒密四世亲族被杀。', {
  'econ': ('A', 'Revenue at its height under Ptolemy III, with Cyrenaica regained and the Fayum settled: still the richest kingdom of the Mediterranean.',
           '托勒密三世时岁入最盛，复得昔兰尼加，法尤姆垦殖：仍为地中海最富之国。', 'D2', 'cmp'),
  'mil': ('B', 'Ptolemy III reached Babylon (246-245) and Raphia was won (217), but the fleet lost Andros and the island league: one of several rivals.',
          '托勒密三世兵抵巴比伦，前217年胜于拉菲亚，然舰队败于安德罗斯而失岛民同盟：数强之一。', 'D3', 'peer'),
  'cult': ('A', 'Callimachus, Apollonius of Rhodes and Aristophanes of Byzantium at the Library, and its daughter library at the Serapeum: the first centre of Greek letters.',
           '卡利马科斯、罗得岛之阿波罗尼奥斯、拜占庭之阿里斯托芬在图书馆，并设塞拉皮斯分馆：希腊文学之首要中心。', 'D4', 'cmp'),
  'tech': ('A', "Eratosthenes measured the earth's circumference; Ctesibius' and Philo's mechanics; the leap-year calendar of the Canopus decree (238): the frontier of science.",
           '埃拉托色尼测地球周长；克特西比乌斯与菲隆之机械学；卡诺普斯诏令（前238年）之闰年历法：科学之前沿。', 'D5', 'cmp'),
  'soc': ('B', "The Canopus decree (238) records grain bought abroad at the crown's cost in a year of low Nile.",
          '卡诺普斯诏令（前238年）载尼罗河水浅之年，王室出资购粮于外。', 'D8', 'lab')})
# ---- Anatolia, Iran, the steppe, Armenia
P('P00111-06', *AUTO)
P('P00116-01', *AUTO)
P('P00120-03', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): Touman is the first chanyu named, and only in the Chinese accounts.',
  '证据有限；五项无从判读（G5）：头曼为首位见于记载之单于，且仅见于汉文史料。')
P('P01400-01', *AUTO, cells={
  'cult': ('C', 'A few Greek and Aramaic inscriptions at Armavir: ordinary output.',
           '阿尔马维尔有希腊文与阿拉米文铭文数通：成就一般。', 'D4', 'one')})
# ---- Phoenicia under Persia
P('P01845-06', *AUTO, cells={
  'econ': ('B', 'Its own silver coinage, with purple, glass and the carrying trade of the Mediterranean: still a rich port under Persia.',
           '自铸银币，并有紫染、玻璃与地中海转运贸易：波斯治下仍为富港。', 'D8', 'lab'),
  'mil': ('C', 'Its ships served in the Persian fleet; alone, it held Alexander off for seven months and fell (332): a subject fleet and a defence.',
          '其舰隶波斯水师；独力拒亚历山大七月而陷（前332年）：属从属舰队与守御。', 'D3', 'row'),
  'tech': ('B', 'Tyrian purple dyeing and glass, and the sea walls that held Alexander for seven months.',
           '推罗紫染与玻璃工艺，其海上城垣拒亚历山大达七月。', 'D8', 'lab')})
P('P01847-03', *AUTO, cells={
  'mil': ('C', "Its triremes were the best of the Persian fleet, a subject's service; its own revolt ended in the burning of the city (c. 345).",
          '其三列桨舰为波斯水师之冠，属臣属之役；自身起事以城毁告终（约前345年）。', 'D3', 'row'),
  'tech': ('B', 'Sidonian glass and purple dye, and shipyards that built the fastest triremes of the Persian fleet.',
           '西顿玻璃与紫染，其船坞所造三列桨舰为波斯水师最速。', 'D8', 'lab')})
P('P01848-05', *AUTO, cells={
  'cult': ('C', "Yehawmilk's stele for the Lady of Byblos: one inscription in the common Phoenician tradition.",
           '耶哈米尔克献比布鲁斯女主之碑：腓尼基共同传统中之一通铭文。', 'D4', 'one')})
P('P01849-04', *AUTO, cells={
  'econ': ('B', 'Its own coinage and a mainland territory with Marathus and Sumur; a port of the Persian fleet.',
           '自铸钱币，并领大陆之马拉图斯与苏穆尔；为波斯水师之港。', 'D8', 'lab'),
  'mil': ('C', 'Its ships fought at Salamis in the Persian fleet: a subject fleet, with no campaign of its own.',
          '其舰随波斯水师战于萨拉米斯：属从属舰队，无自主之战役。', 'D3', 'row'),
  'tech': ('C', 'Shipbuilding and purple dye as in the other Phoenician ports; no work or advance of its own recorded.',
           '造船与紫染同于腓尼基诸港；未见自身之工程或创新。', 'D5', 'lab')})
# ---- Arabia
P('P01868-01', *AUTO, cells={
  'econ': ('B', 'The leading caravan state of the incense road, with traders at Dadan, in Egypt and on Delos: wealth from one trade.',
           '香料之路首要之商队国家，商人远至德丹、埃及与提洛岛：财富系于一项贸易。', 'D2', 'one'),
  'tech': ('C', SAYL[0], SAYL[1], 'D5', 'lab')})
P('P01869-03', '0 0 + 0 0',
  'Law: the market code of Timna cut on the gate obelisk; the other tests ordinary: one strong test.',
  '法令：提姆纳市场法刻于城门方碑；余项一般：仅一项为强。', {
  'tech': ('C', SAYL[0], SAYL[1], 'D5', 'lab')})
P('P01872-01', '0 + 0 0 0',
  'Administration: governors of the oases and decrees dated by the assembly (hajbal); the kings cannot even be dated: one strong test.',
  '行政：诸绿洲置总督，议会（hajbal）纪年颁令；诸王年代尚不可考：仅一项为强。')
# ---- the Scythians
P('P01999-01', *AUTO)
P('P01999-02', *AUTO, cells={
  'cult': ('B', 'The gold of Solokha and Chertomlyk, largely the work of Greek goldsmiths for Scythian patrons, and the animal style: famous within the steppe.',
           '索洛哈与切尔托姆雷克之金器多出希腊金匠之手而为斯基泰人所订，并动物纹风格：名于草原。', 'D4', 'peer')})
# ---- the Black Sea
P('P02001-03', *AUTO, cells={
  'econ': ('B', "Athens' chief grain supplier, with shipments of 400,000 medimni on record and duty-free loading: wealth from one trade.",
           '雅典首要之谷物供应者，有四十万麦斗之运量见于记载，免税装运：财富系于一项贸易。', 'D2', 'one')})
P('P02001-04', *AUTO)
P('P02003-01', *AUTO, cells={
  'cult': ('C', "A theatre and coinage of the common Greek kind; the citizens' oath is counted under Governance.",
           '剧场与铸币同于希腊一般；公民誓词计入治理。', 'D4', 'g31')})
# ---- mainland Greece
P('P02100-03', *AUTO, cells={
  'mil': ('B', 'Leuctra (371) broke Sparta and four invasions freed Messenia: hegemony in Greece for nine years, not beyond it.',
          '留克特拉（前371年）破斯巴达，四度南征解放美塞尼亚：称霸希腊九年，未及其外。', 'D3', 'peer'),
  'tech': ('C', "Epaminondas' oblique order is a tactic, counted under Military; arms and building of the common Greek kind.",
           '伊巴密浓达之斜线阵属战术，计入军事；兵器与营造同于希腊一般。', 'D5', 'g31')})
P('P02104-01', *AUTO, cells={
  'cult': ('C', GRC[0], GRC[1], 'D4', 'def'),
  'soc': ('C', 'No famine or mass death is recorded; rule rested on a paid army, which is not a livelihood fact (G9).',
          '未见饥荒或大规模死亡；统治依赖佣兵，非生计事实（G9）。', 'D7', 'livd')})
P('P02104-03', '- 0 0 - -',
  'Succession weak: four rulers murdered by their kin (370-358); Order and Integration weak: the Thessalian cities rose with Theban help.',
  '更替为弱：四位统治者为亲族所弑（前370—前358年）；秩序与整合为弱：色萨利诸城借底比斯之力起事。', {
  'cult': ('C', GRC[0], GRC[1], 'D4', 'def'),
  'soc': ('C', "Alexander massacred the citizens of Scotussa and Meliboea (367): grave, but well under a tenth of Thessaly's people (G9.2).",
          '亚历山大屠斯科图萨与墨利玻亚之民（前367年）：事重，然远不及色萨利人口十分之一（G9.2）。', 'D7', 'livd')})
# ---- the Successor kingdoms in Europe
P('P02110-01', *AUTO, cells={
  'mil': ('B', 'Won at Salamis (306) with the best fleet of the age, failed at Rhodes and lost Asia at Ipsus (301).',
          '以当世最强之舰队胜于萨拉米斯（前306年），攻罗得岛不克，伊普苏斯（前301年）一役尽失亚洲。', 'D3', 'most'),
  'tech': ('B', "Demetrius' siege tower at Rhodes and ships of fifteen and sixteen banks: the largest machines of the age, built on the common Macedonian art.",
           '德米特里攻罗得岛之攻城塔与十五、十六列桨巨舰：当世最大之器械，仍本于马其顿通行之术。', 'D5', 'peer')})
P('P02110-02', '- 0 0 - -',
  'Order, Succession and Integration weak: the Macedonians went over to Pyrrhus (288), Demetrius died a captive and his son held only garrisons.',
  '秩序、更替、整合皆弱：前288年马其顿人归皮洛士，德米特里被俘而死，其子仅保数处驻军。', {
  'tech': ('B', 'Demetrius laid down a fleet of 500 ships with fifteens and sixteens (288): shipbuilding at the limit of the age.',
           '前288年德米特里造舰五百，有十五、十六列桨者：造船达当世之极。', 'D8', 'lab')})
P('P02110-03', '+ 0 0 + 0',
  'Order: Macedon at peace within for fifty years; Succession: three transfers without strife, Antigonus III ruling as guardian for Philip V.',
  '秩序：马其顿境内五十年安定；更替：三度传位无争，安提柯三世以监护人摄政而待腓力五世。', {
  'tech': ('C', HELL[0], HELL[1], 'D5', 'lab')})
P('P02110-04', '0 + 0 0 0',
  'Administration: Philip V ruled by written ordinances (the army code, the letters to Larissa); the other tests ordinary: one strong test.',
  '行政：腓力五世以成文敕令治国（军律、致拉里萨书）；余项一般：仅一项为强。', {
  'tech': ('C', HELL[0], HELL[1], 'D5', 'lab')})
P('P02111-01', *AUTO, cells={
  'tech': ('C', HELL[0], HELL[1], 'D5', 'lab')})
P('P02111-02', '- 0 0 - -',
  'Order weak: the Gauls overran Macedon (279); Succession weak: four rulers in two years; Integration weak: Thrace and Asia fell away.',
  '秩序为弱：前279年高卢人蹂躏马其顿；更替为弱：两年四易其主；整合为弱：色雷斯与亚洲尽失。', {
  'cult': ('C', 'Limited evidence; the Greek letters and cults of Macedon and Thrace went on; nothing of note in four years.',
           '证据有限；马其顿与色雷斯之希腊文字、祭仪如旧；四年间无可称述。', 'D4', 'def'),
  'soc': ('D', "The Gauls plundered Macedon's countryside unopposed for two years; the people sheltered in the walled towns (Justin).",
          '高卢人劫掠马其顿乡野两年而无人能御；民众避入有墙之城（查士丁）。', 'D8', 'lab')})
P('P02112-04', *AUTO, cells={
  'mil': ('B', 'Beat Rome at Heraclea and Asculum and Carthage in Sicily, but could hold neither: victories without dominance.',
          '败罗马于赫拉克利亚、阿斯库伦，败迦太基于西西里，然皆不能守：有胜而无霸。', 'D3', 'peer'),
  'tech': ('C', 'The war elephants taken to Italy are counted under Military; the siege train of the common Hellenistic kind.',
           '携往意大利之战象计入军事；攻城器械同于希腊化诸国。', 'D5', 'g31')})
P('P02114-01', *AUTO)
P('P02114-02', '0 0 0 + 0',
  'Succession: generals elected yearly by rule; Order ordinary: debt strife and the law revision of Scopas and Dorimachus (205): one strong test.',
  '更替：将军年选依规；秩序一般：债务之争与斯科帕斯、多里马科斯修法（前205年）：仅一项为强。')
P('P02115-02', '0 0 + + 0',
  'Law: federal courts, one coinage and one set of measures; Succession: generals elected yearly; Integration ordinary: Corinth and Argos went over to Cleomenes (225).',
  '法令：同盟法庭，币制与度量衡划一；更替：将军年选；整合一般：科林斯、阿尔戈斯倒向克列奥美涅斯。')
P('P02116-02', '+ 0 0 + 0',
  'Order: no civil strife recorded in 135 years (Strabo praises its good order); Succession: boards of prytaneis changed by rule.',
  '秩序：一百三十五年未见内争（斯特拉波称其良治）；更替：主席团依规轮换。', {
  'econ': ('B', 'The hub of the grain and transit trade between Egypt, the Aegean and the Black Sea; harbour dues of a million drachmas: a regional centre.',
           '埃及、爱琴海与黑海间谷物与转运贸易之枢纽，港税达百万德拉克马：区域性富庶商贸中心。', 'D2', 'peer'),
  'cult': ('B', "The Colossus of Chares (c. 280), a school of bronze sculpture and Apollonius' Argonautica: a regional centre of art.",
           '卡瑞斯所造巨像（约前280年）、青铜雕塑流派与阿波罗尼奥斯《阿尔戈英雄纪》：区域性艺术中心。', 'D4', 'peer')},
  srcs=('polybius_30_31_rhodes',))
# ---- Illyrian kingdoms
P('P02118-01', *AUTO, cells={'cult': ('D', NOWR[0], NOWR[1], 'D8', 'lab')})
P('P02119-01', *AUTO, cells={'cult': ('D', NOWR[0], NOWR[1], 'D8', 'lab')})
# ---- Syracuse and the Greek west
P('P02122-01', *AUTO, cells={
  'mil': ('B', 'Won Himera (480) and Cumae (474) with the largest Greek army of the day: first in the Greek west, not beyond.',
          '以当时希腊最大之军胜于希梅拉（前480年）与库迈（前474年）：称雄希腊西部，未及其外。', 'D3', 'peer'),
  'cult': ('B', "Epicharmus' comedy and the temple of Athena were its own; Pindar, Aeschylus and Simonides came as paid guests (G3).",
           '埃庇卡摩斯之喜剧与雅典娜神庙为其自创；品达、埃斯库罗斯、西摩尼得斯皆受聘之客（G3）。', 'D4', 'g3'),
  'tech': ('C', 'Temples are counted under Culture and the fleet under Military; bronze, iron and stone building: the ordinary toolkit of its age.',
           '神庙计入文化，舰队计入军事；青铜、铁器与石构：为当世通行技术。', 'D5', 'g31'),
  'soc': ('C', 'Gelon moved or enslaved the people of four towns; no mass death is recorded, and bondage before 1800 counts against B, not as D (G9.1).',
          '革隆迁徙或奴役四城之民；未见大规模死亡，1800年前人身依附仅不得评B，不单独为D（G9.1）。', 'D7', 'livd')})
P('P02122-02', *AUTO, cells={
  'mil': ('B', 'Destroyed the Athenian expedition (413) with Spartan and Corinthian help and ruled the Sicels: first in Sicily, not beyond.',
          '得斯巴达、科林斯之助歼雅典远征军（前413年），并制西库尔人：称雄西西里，未及其外。', 'D3', 'peer')})
P('P02122-03', *AUTO, cells={
  'tech': ('A', 'The catapult was invented at Syracuse (399) and the quinquereme built there, with the Epipolae walls: the frontier of war engineering.',
           '弩炮创于叙拉古（前399年），五列桨舰亦造于此，并筑厄庇波莱城墙：军事工程之前沿。', 'D5', 'cmp')})
P('P02122-07', *AUTO, cells={
  'mil': ('B', 'Carried the war into Africa (310-307), the first to do so, but lost that army and made peace on the old terms.',
          '首度进兵非洲（前310—前307年），然全军覆没，仍以旧约媾和。', 'D3', 'peer'),
  'soc': ('C', 'Some 4,000 killed and 6,000 exiled in 317 and the poor of Segesta massacred (307): grave, but under a tenth of the people (G9.2).',
          '前317年杀约四千、逐六千，前307年屠塞杰斯塔贫民：事重，然不及人口十分之一（G9.2）。', 'D7', 'livd')})
P('P02122-09', '+ + 0 0 0',
  'Order: fifty-four years without revolt; Administration: the yearly register of farmers and the tithe contracts of the lex Hieronica.',
  '秩序：五十四年无叛；行政：希耶罗法之农户年册与什一税包收契约。', {
  'econ': ('B', 'Grain exports under the tithe law (lex Hieronica), later kept by Rome: a rich farming state, not a world hub.',
           '依什一税法（希耶罗法）出口谷物，后为罗马沿用：富庶之农业国，非世界枢纽。', 'D8', 'reg'),
  'cult': ('B', "Theocritus' bucolic poems and Hiero's great altar and theatre: one poet, who made his name at Alexandria.",
           '忒奥克里托斯之牧歌与希耶罗所建大祭坛、剧场：仅一位诗人，且成名于亚历山大里亚。', 'D4', 'one'),
  'tech': ('A', "Archimedes' mathematics and mechanics and the great ship Syracusia (c. 240), built by Archias of Corinth: with Alexandria, the frontier of science.",
           '阿基米德之数学与力学，并阿基亚斯所造巨舰叙拉古西亚号（约前240年）：与亚历山大里亚并为科学前沿。', 'D5', 'cmp'),
  'soc': ('B', 'A long peace kept the farms of eastern Sicily worked; Hiero had grain to give to Rome and to send to Egypt in a dearth.',
          '长期和平使西西里东部农田不废；希耶罗有余粮赠罗马，并于荒年运往埃及。', 'D8', 'lab')})
P('P02122-10', '- 0 0 - -',
  'Order and Succession weak: the royal house massacred (214), generals killed, Hippocrates and Epicydes seized power by mutiny; the cities split.',
  '秩序与更替为弱：前214年王族被屠，诸将遭杀，希波克拉底与埃庇库德斯借兵变夺权；诸城分裂。', {
  'mil': ('C', 'Held the walls for two years and fell by surprise (212): a defence, with its engines counted under Technology.',
          '守城两年，前212年遭奇袭而陷：属守御，其器械计入科技。', 'D3', 'g31'),
  'cult': ('C', "Archimedes' work is counted under Technology; otherwise the ordinary Greek letters of a city under siege.",
           '阿基米德之成就计入科技；此外为围城中一般之希腊文教。', 'D4', 'g31'),
  'tech': ('A', "Archimedes' catapults, cranes and claws held a Roman army and fleet off for two years (Polybius): engineering no state then matched.",
           '阿基米德之弩炮、起重机与铁爪拒罗马水陆之师两年（波利比乌斯）：当世无国可及之工程。', 'D5', 'cmp'),
  'soc': ('D', 'Siege, plague in the camps (212) and the sack: mass death in a two-year phase read on what it shows.',
          '围城、前212年营中大疫与城破遭劫：两年之阶段就其所见判读，死亡甚众。', 'D8', 'lab')})
P('P02124-01', '0 0 0 0 0',
  'Tests ordinary on balance: a council of a thousand led by the Pythagorean clubs for two generations; they ended in burning and exile (c. 450).',
  '五项大体一般：千人议事会由毕达哥拉斯社团主导两代；约前450年以焚屋与流亡告终。', {
  'cult': ('B', "Pythagoras' brotherhood taught number, music and the soul's rebirth here and across Magna Graecia: one school.",
           '毕达哥拉斯社团于此及大希腊传授数、乐与灵魂轮回：仅一学派。', 'D4', 'one'),
  'tech': ('B', 'The physicians of Croton, Democedes and Alcmaeon, were ranked first in Greece (Herodotus); Alcmaeon traced the senses to the brain.',
           '克罗顿之医者德谟凯德斯、阿尔克迈翁被推为希腊第一（希罗多德）；阿尔克迈翁溯感觉于脑。', 'D5', 'sci')})
P('P02126-02', '0 0 0 0 0',
  'Tests ordinary on balance: the assembly kept control at home but hired its commanders abroad (Archidamus, Alexander of Epirus, Cleonymus).',
  '五项大体一般：公民大会掌内政，统帅则聘自外邦（阿希达穆斯、伊庇鲁斯之亚历山大、克列奥尼穆斯）。', {
  'econ': ('B', 'Wool, purple dye and pottery exports and the best harbour of southern Italy paid for hired armies.',
           '羊毛、紫染与陶器出口，并南意大利最佳之港，足以供养佣兵。', 'D8', 'lab')})
# ---- North Africa
P('P02229-03', '0 0 0 - 0',
  'Succession weak: Arcesilaus III was murdered at Barca (c. 515) and the dynasty ended in revolution; the other tests ordinary.',
  '更替为弱：阿尔克西拉乌斯三世被弑于巴尔卡（约前515年），王朝终于革命；余项一般。', {
  'cult': ('B', 'The temple of Zeus, one of the largest Greek temples, and victories sung by Pindar, a paid guest (G3): a rich provincial court.',
           '宙斯神庙为希腊最大神庙之一；品达为其颂胜，然系受聘之客（G3）：富庶之地方宫廷。', 'D4', 'g3')})
P('P02230-01', '+ 0 0 0 0',
  'Order: twenty-seven quiet years after the rising of the Marmaridae (c. 274); the other tests ordinary: one strong test.',
  '秩序：马尔马里代人起事（约前274年）后二十七年安定；余项一般：仅一项为强。', {
  'tech': ('C', 'Greek building, minting and dry farming of the common kind; no advance of its own recorded.',
           '希腊式营造、铸币与旱作，皆属通行；未见自身之创新。', 'D5', 'lab'),
  'soc': ('C', 'A peaceful reign (Agatharchides) is not a livelihood fact; grain and silphium as before: nothing above the ordinary.',
          '治世安定（阿伽塔尔基德斯）非生计事实；谷物与罗盘草如旧：未见高于一般者。', 'D7', 'liv')})
P('P02230-02', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): Ecdelus and Demophanes drew up a federal constitution that lasted three years.',
  '证据有限；五项无从判读（G5）：埃克德卢斯与德摩法涅斯所定同盟宪制仅行三年。', {
  'tech': ('C', 'Greek building, minting and dry farming of the common kind; no advance of its own recorded.',
           '希腊式营造、铸币与旱作，皆属通行；未见自身之创新。', 'D5', 'lab')})
P('P02231-01', '0 0 0 0 0',
  'Tests ordinary on balance: Syphax ruled from Siga with his own coinage and treaties with Rome and Carthage; he was taken prisoner in 203.',
  '五项大体一般：西法克斯都锡加，自铸钱币并与罗马、迦太基订约；前203年被俘。')
# ---- Mesoamerica and the far west
P('P02432-01', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): archaeology shows a planned hilltop capital and a long struggle with Tilcajete.',
  '证据有限；五项无从判读（G5）：考古所见为规划之山顶都城，与蒂尔卡赫特长期相争。', {
  'econ': ('C', 'Maize farming of the Oaxaca valley fed a hilltop town of about 5,000 by 300 BCE; local exchange.',
           '瓦哈卡谷地之玉米农业，至前300年供养约五千人之山城；有地方交换。', 'D1', 'rung'),
  'cult': ('B', 'The Danzantes carvings and the first Zapotec glyphs with calendar dates: early writing in Mesoamerica, known within Oaxaca.',
           '“舞者”石刻与最早带历日之萨波特克文字：中美洲早期文字，行于瓦哈卡。', 'D1', 'rung'),
  'tech': ('C', 'No metal, wheel or draught animals; set against them, terraced building and a 260-day calendar count of its own (world frame).',
           '无金属、车轮与役畜；相抵者有台地营造与自创之二百六十日历法（世界参照）。', 'D1', 'rung')},
  srcs=('ebsco_monte_alban',))
P('P02478-01', *AUTO)
# ================================================================ THE REST, BY RULE (Governance cells other than C)
Q('P00038-05', '+ + 0 0 0',
  'Order and Administration: Goujian with Fan Li and Wen Zhong rebuilt people, stores and army over twenty years after the defeat of 494.',
  '秩序与行政：前494年败后，勾践与范蠡、文种二十年间生聚教训，重整民力、仓储与军队。')
Q('P00038-07', '- 0 0 - 0',
  'Succession weak: three kings murdered within a decade (376-365); Order weak: the court moved back to Wu amid the killings.',
  '更替为弱：十年间三王被弑（前376—前365年）；秩序为弱：弑乱之中迁都返吴。')
Q('P00048-08', '- 0 0 - 0',
  "Succession weak: King Kuai's abdication to his minister Zizhi (316); Order weak: civil war and Qi's occupation followed (314).",
  '更替为弱：前316年燕王哙让国于相子之；秩序为弱：继以内战与齐军入据（前314年）。')
Q('P00048-10', '0 - 0 0 -',
  'Administration and Integration weak: a court in flight held only Liaodong; order held there until Qin took it (222).',
  '行政与整合为弱：流亡之朝廷仅保辽东；当地秩序维持至前222年为秦所取。')
Q('P00050-07', '0 - 0 0 -',
  'Institutions in name only: the three families divided the state and its revenues between them; the dukes kept two towns.',
  '机构名存实亡：三家瓜分国土与赋入；晋公仅保二邑。')
Q('P00050-08', '0 - 0 0 -',
  'Institutions in name only: the dukes held Quwo and Jiang at the mercy of Han, Zhao and Wei.',
  '机构名存实亡：晋公仅保曲沃与绛，听命于韩、赵、魏。')
Q('P00060-09', '0 + 0 0 0',
  'Administration: households registered in groups of five (375), counties and markets set up; the other tests ordinary: one strong test.',
  '行政：前375年“为户籍相伍”，置县、设市；余项一般：仅一项为强。')
Q('P00067-05', '0 0 0 - 0',
  "Succession weak: Prince Zhao's war (520-516) and three kings in one year (441); the royal domain was otherwise quiet under Jin's protection.",
  '更替为弱：王子朝之乱（前520—前516年），前441年一岁三王；王畿在晋庇护下余时安定。')
Q('P00067-06', '0 - 0 0 -',
  'Institutions in name only: the king lodged with the dukes of Western and Eastern Zhou, who split the domain (367) and fought each other.',
  '机构名存实亡：周王寄居西周公、东周公之下，二公于前367年分王畿而相攻。')
Q('P00093-03', '+ + 0 0 0',
  'Order: eighteen quiet years, the invasion of 373 beaten off; Administration: the customs of Naukratis and Thonis taxed by decree for the temples.',
  '秩序：十八年安定，前373年击退入侵；行政：敕令以瑙克拉提斯与托尼斯关税供神庙。')
Q('P00093-04', '+ 0 0 0 0',
  'Order: seventeen years without revolt, the invasion of 351 beaten off; the other tests ordinary: one strong test.',
  '秩序：十七年无叛，前351年击退入侵；余项一般：仅一项为强。')
Q('P00094-04', '0 - 0 0 -',
  "Institutions in name only: King Cheng was kept at Xiang Yu's side, never ruled Han, and was killed (206).",
  '机构名存实亡：韩王成为项羽所留，未尝之国，前206年被杀。')
Q('P00096-06', '0 0 0 0 0',
  'Tests ordinary on balance: King Hui won a disputed succession (369) and held court at Daliang; leading the meetings of the states is diplomacy.',
  '五项大体一般：魏惠王于前369年争位得立，都大梁；主盟诸侯之会属外交。')
Q('P00114-03', '0 0 0 0 0',
  'Limited evidence; no test can be read (G5): the Diodotids are known from their coins and a few lines of Justin.',
  '证据有限；五项无从判读（G5）：狄奥多图斯父子仅见于钱币与查士丁数语。')
Q('P00121-01', '- 0 0 - -',
  'Order and Integration weak: the Eighteen Kingdoms fell apart within months; Succession weak: Xiang Yu had Emperor Yi killed (206).',
  '秩序与整合为弱：十八诸侯数月即散；更替为弱：前206年项羽使人杀义帝。')
Q('P01874-03', '0 + 0 0 0',
  "Administration: Evagoras rebuilt harbour, walls and fleet (Isocrates); after ten years' war with Persia he kept only Salamis: one strong test.",
  '行政：埃瓦戈拉斯重建港口、城墙与舰队（伊索克拉底）；与波斯十年战后仅保萨拉米斯：仅一项为强。')
Q('P02100-01', '0 + 0 + +',
  'Administration and Integration: eleven districts sent councillors, troops and taxes in proportion (the Oxyrhynchus historian); Succession: boeotarchs elected yearly.',
  '行政与整合：十一区按比例出议员、兵员与税赋（奥克西林库斯史家）；更替：彼奥提亚长官年选。')
Q('P02100-02', '0 0 0 + +',
  'Succession: seven boeotarchs elected yearly; Integration: the Boeotian cities joined again in one state with an assembly at Thebes.',
  '更替：七名彼奥提亚长官年选；整合：彼奥提亚诸城复合为一国，公民大会设于底比斯。')
Q('P02101-01', '0 0 + 0 +',
  'Law and Integration: common laws, citizenship, marriage and land rights across the member cities (Xenophon).',
  '法令与整合：成员诸城共法律、公民权、通婚与置产之权（色诺芬）。')
Q('P02101-02', '0 0 + 0 +',
  'Law and Integration: the league restored with its common laws and citizenship over some thirty cities; treaties made by the federal body.',
  '法令与整合：同盟复立，约三十城共法律与公民权；条约由同盟订立。')
Q('P02112-01', '0 0 + 0 0',
  'Law: kings and people exchanged oaths to rule by the laws, and yearly officials dated the decrees; Aeacides was deposed (317): one strong test.',
  '法令：国王与民众互誓依法而治，年任官员纪年颁令；前317年埃阿喀得斯被废：仅一项为强。')
Q('P02113-01', '0 0 0 + 0',
  'Succession: generals elected yearly by rule; the other tests ordinary; Phoenice fell to Illyrian raiders (230): one strong test.',
  '更替：将军年选依规；余项一般；前230年腓尼基城陷于伊利里亚人：仅一项为强。')
Q('P02115-01', '0 0 + + 0',
  'Law: one federal law for the member cities; Succession: two generals and a secretary by yearly rotation, one general from 255.',
  '法令：成员诸城共一同盟法；更替：两将军与一书记逐年轮任，前255年起设一将军。')
Q('P02122-05', '- 0 0 - -',
  'Order and Succession weak: five rulers in thirteen years, each by force; Integration weak: the Sicilian cities fell to their own tyrants.',
  '秩序与更替为弱：十三年五易其主，皆以武力；整合为弱：西西里诸城各归其僭主。')
NAMEONLY |= {'P00050-07', 'P00050-08', 'P00067-06', 'P00094-04'}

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


# This half of E02 = phases with their mid-year from 500 BCE up to, not including, 200 BCE, without the three anchors
SCOPE = sorted(p['phase_id'] for p in d.t['phases']
               if p['end'] and -500 <= (int(p['start']) + int(p['end'])) / 2 < -200 and p['phase_id'] not in ANCHORS)
assert len(SCOPE) == 229, len(SCOPE)
assert len(FIRST) == 103, len(FIRST)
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
            assert old[f'{dim}_why_en'] != l_en, (sid, dim, 'line unchanged')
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
