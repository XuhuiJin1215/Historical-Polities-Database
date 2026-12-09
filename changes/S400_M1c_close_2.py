"""S400 — Stage M1c close, part 2: the data questions carried from M1c (S396 D10-D11, S398, S399 section 8).

Scope (roadmap Stage M1, M1c; S399 D0 a and D7 a; Xuhui in S400: "All approved" for D0-D3 of the figures:
one session; G4.6 for the thirteen long phases that hold top places, notes for the rest; Qin split at 256 BCE;
Macedonia split at 310 BCE). Every touched rating row records rubric 4.1 and a note naming the session, each
changed or re-worded cell with its decision (D-number) and reason, the Governance tests where read, and the source
keys (Xuhui's standing instruction, S379).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S400-M1c-close-2.md):
  D2  Qin 316-221 split at 256 BCE (the Zhou royal domain annexed; Dujiangyan begun c. 256). P00060-11 keeps the
      later years 256-221 (the E02 rung, grades kept); the new phase P00060-13 (316-256) is graded E B M A C C T B
      G A S C; area from Cliopatria (277-231 BCE), population by the Qin density rule (S87 D8).
  D3  Macedonia 323-294 split at 310 BCE (Alexander IV murdered; the Argead line ends). P00078-03 keeps 323-310 with
      the empire's measures (Governance C->D: the Successors' wars, two kings murdered, the satraps independent;
      Technology B->C: torsion artillery is Military, G3.1); new phase 310-294 (Cassander and his sons).
  D4  Rome 367-264 split at 338 BCE (the settlement of the Latin War). P00089-05 keeps 338-264 with its grades; new
      phase 367-338 graded C C C C B C | b: no split.
  D5  Teotihuacan 100 BCE-550 split at 1 and 250 CE (Cowgill's Patlachique and Tzacualli growth; the apartment
      compounds from c. 250): P02431-01 keeps 250-550 (the E03 rung, grades kept); Monte Albán II-III (100 BCE-800)
      split at 200 and 500 (Periods II, IIIA, IIIB-IV) | b: one split each.
  D6  Long phases: a "Long phase:" note on the 25 phases over 150 years without one (and on the new pieces over 150
      years); graded on most of their years (G4.1): the Early Pandyas and the Early Cholas Military B->C (one victory
      in six or seven centuries) | b: Military kept at B.
  D7  Technology by rubric G3.1 v4.1: Syracuse 275-214 A->B (one scholar's science, breadth), Syracuse 214-212 A->B
      with Military C->B (Archimedes' engines are Military), Ptolemy 246-205 A->B (Ctesibius worked under Ptolemy II,
      G4.2; Eratosthenes is science), Rhodes 323-188 B->C (naval engineering is Military) | b: Syracuse 275-214 kept A.
  D8  Evidence pairs: Israel under the house of Jehu Military B->C (Hazael's hold for half the phase); the Diodotids
      Culture and Technology B->C (received forms); Hazael's Damascus and the Nanda kept | b: no change.
  D9  S398's list: Rome 260-274 and the Western Empire 395-425 Governance C->D on the tests; the Shapur II rung
      Technology B->C (the Shushtar weir is Shapur I's, G4.2) and Social welfare B->C (no livelihood fact, G9.3);
      Funan and East Asia unchanged | b: the Shapur II rung kept.
  D10 Label screen: 30 regional C lines re-worded by rule; the 5 Illyrian stock lines given their own facts (D kept);
      11 A lines name a world comparison (grades kept).
  D11 Count check at 300 and 250 BCE: named and kept (documents only).
  D12 Versions: touched rows record 4.1; the ladder amended by notes/scripts/s400_install_docs.py.
Run from the repo root:  python changes/S400_M1c_close_2.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S400'
PART = 'M1c close-2'
RUBRIC = '4.1'
TODAY = '2026-12-03'
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
DN = {'econ': ('Econ', '经济'), 'mil': ('Mil', '军事'), 'cult': ('Cult', '文化'), 'tech': ('Tech', '科技'),
      'gov': ('Gov', '治理'), 'soc': ('Soc', '民生')}
ZT = {'O': '秩', 'A': '行', 'L': '法', 'S': '更', 'I': '整'}

RS = {
 'cmp': ('A test met; the line now names its world comparison (G7, G1: a culture area is a region).',
         'A的检验通过；理由改写明世界比较对象（G7；G1：文化圈亦属区域）。'),
 'reg': ('regional yardstick re-worded to the world frame (G1).', '区域标尺改写为世界参照（G1）。'),
 'lab': ("stock line replaced by the phase's own fact (G10); grade kept: no script of its own, as for other non-literate states.",
         '以本阶段事实替换套语（G10）；等级维持：无自身文字，与其他无文字政权同。'),
 'one': ('rests on one scholar or one work: breadth not met (A test, 3).', '仅凭一位学者或一项成就：广度未达（A的检验第3项）。'),
 'sci': ('science without a lasting economic or military edge is the Technology B row (G3.1 v4.1, §4.4).',
         '科学成就而无持久之经济或军事优势者，属科技B档（G3.1 v4.1，§4.4）。'),
 'arm': ('a military arm or siege engine is Military, not Technology (G3.1 v4.1).', '兵种与攻守器械计入军事，不计科技（G3.1 v4.1）。'),
 'armup': ("the engines that held the city are Military (G3.1 v4.1): a two-year defence against Rome's army and fleet is above the ordinary.",
           '守城之器械属军事（G3.1 v4.1）：拒罗马水陆之师两年，高于一般。'),
 'g42': ('an achievement is credited to the phase in which it was made (G4.2).', '成就计入其完成之阶段（G4.2）。'),
 'recv': ('a technique or form received from elsewhere and used as others used it is the ordinary (G3.1 v4.1).',
          '自外传入而沿用如常之技术或形式为一般（G3.1 v4.1）。'),
 'most': ('graded on most of its years (G4.1): one victory or a half of the phase does not carry B.',
          '按多数年份评定（G4.1）：一役之胜或半个阶段不足以评B。'),
 'liv': ('Social welfare above C needs a named livelihood fact of most of the phase (G9.3 v4.1); none is recorded.',
         '民生高于C须有贯穿多数年份之具名生计事实（G9.3 v4.1）；未见。'),
 'tests': ('read on the five tests (G8.3).', '依五项检验判读（G8.3）。'),
 'split': ('phase re-cut (G4.6); lines follow the facts of its own years.', '阶段重划（G4.6）；理由依本阶段之事实。'),
 'new': ('new phase from a split under G4.6; all six dimensions read.', '依G4.6拆分所得之新阶段；六项维度均判读。'),
 'lead': ("a region out of contact: B goes to the region's leader (G1); on its own years this phase did not lead its region.",
          '互不相通之区域：B属区域之首强（G1）；按本阶段年份，其未居区域之首。'),
}

SOURCES = [
 ('sichuan_museum_dujiangyan', 'Sichuan Museum, "China\'s 2000-year-old irrigation system that\'s still in use today" (Google Arts & Culture); with Encyclopaedia Britannica and enwiki "Dujiangyan" (read through search extracts, S400)',
  'https://artsandculture.google.com/story/china-s-2000-year-old-irrigation-system-that-s-still-in-use-today-sichuan-museum/8AVRiJGumXdeJg',
  'The Dujiangyan works were built late in the reign of King Zhao(xiang) of Qin, about 256-251 BCE, by the governor Li Bing, and turned the Chengdu plain into a "land of abundance"; Qin took the Zhou royal domain in 256 BCE (enwiki, "Qin\'s wars of unification"). Independent source for S400 D2 (the Qin split at 256 BCE).'),
 ('livius_alexander_iv', 'Livius.org, "Alexander IV" and "Cassander" (J. Lendering); with Encyclopaedia Britannica, "Alexander IV" (read through search extracts, S400)',
  'https://www.livius.org/articles/person/alexander-iv/',
  'The peace of 311 left the Successors in power until Alexander IV came of age; Alexander IV (323-310) was killed with Roxane on Cassander\'s orders in 310/309, ending the Argead line; Cassander took the royal title only about 305 and ruled Macedonia until his death in 297. Independent source for S400 D3 (the Macedonia split at 310 BCE).'),
 ('historyofwar_latin_war', 'J. Rickard, "Latin War, 340-338 BC", HistoryOfWar.org; with the Thayer edition of Klio 11 on the settlement of 338 (read through search extracts, S400)',
  'https://www.historyofwar.org/articles/wars_latin_war_340-38.html',
  'The Latin War of 340-338 was a major step towards Roman control of the peninsula and changed Rome\'s relations with its former Latin allies; the settlement of 338 dissolved the Latin League and marks a change in Rome\'s method of creating tribes and colonies. Independent source for S400 D4 (the Rome split at 338 BCE).'),
 ('cowgill_teotihuacan', 'G. L. Cowgill, Ancient Teotihuacan: Early Urbanism in Central Mexico (Cambridge 2015), chapters 4-5; and "State and society at Teotihuacan", Annual Review of Anthropology 26 (1997) (read through search extracts and abstracts, S400)',
  'https://www.cambridge.org/core/books/ancient-teotihuacan/teotihuacan-supremacy-in-the-basin-of-mexico-1100-ce/509147AFA7A70A5A2FA8C9B0913F1668',
  'In the Patlachique phase (c. 100-1 BCE) Teotihuacan grew from almost nothing to perhaps 20,000 people over 6-8 km2, with little monumental building; in the Tzacualli phase (c. 1-100 CE) it reached about 20 km2 and 60,000-80,000 people; afterwards its area changed little and its population grew more slowly. Independent source for S400 D5 (the Teotihuacan splits).'),
 ('britannica_shapur_i', 'Encyclopaedia Britannica, "Shapur I" and "Shushtar" (read through search extracts, S400)',
  'https://www.britannica.com/biography/Shapur-I',
  'Shapur I (d. 272) built the dam at Shushtar, the Band-e Qeysar, with the Roman engineers and prisoners taken with Valerian in 260. Independent source for S400 D9 (the Shapur II rung: the Shushtar weir belongs to Shapur I\'s phase, G4.2).'),
 ('britannica_ctesibius', 'Encyclopaedia Britannica, "Ctesibius of Alexandria"; with the British Museum, force pump 1892,0517.1 (read through search extracts, S400)',
  'https://www.britannica.com/biography/Ctesibius-of-Alexandria',
  'Ctesibius flourished about 270 BCE and worked under the patronage of Ptolemy II; the force pump, the water organ and the improved water clock are his. Independent source for S400 D7 (Ptolemaic Technology 246-205: Ctesibius belongs to the previous phase, G4.2).'),
 ('whe_archimedes', 'World History Encyclopedia, "Archimedes" (J. J. Mark) and "Syracusia"; with the J. Paul Getty Museum, "Eureka! The Discoveries of Archimedes" (read through search extracts, S400)',
  'https://www.worldhistory.org/Archimedes/',
  'Archimedes (c. 287-212) worked for Hiero II as engineer; he is credited with the water screw and the lever, designed the great ship Syracusia, sent to Ptolemy III, and devised catapults and claws that defended Syracuse against Rome until the city fell in 212. Independent source for S400 D7 (Syracuse Technology B, the engines under Military).'),
 ('bible_2kings_13', '2 Kings 10:32-33 and 13:3-7, 22-25 (Hebrew Bible; read in standard translations, S400)',
  'https://www.biblehub.com/afv/2_kings/13.htm',
  'Hazael took Gilead and Bashan from Jehu and oppressed Israel all the days of Jehoahaz, leaving him fifty horsemen, ten chariots and ten thousand foot; Joash beat Ben-Hadad three times and recovered the cities, and Jeroboam II restored the borders. A narrative source of the seventh-sixth century; with the Tel Dan stele it is the record of S400 D8 (Israel under the house of Jehu, Military C).'),
]

# ============================================================ phase structure
def add_phase(pid, start, end, name_en, name_zh, note_en, note_zh):
    row = {c: '' for c in d.cols['phases']}
    row.update({'phase_id': d.next_phase_id(pid), 'polity_id': pid, 'start': str(start), 'end': str(end),
                'name_en': name_en, 'name_zh': name_zh, 'note_en': note_en, 'note_zh': note_zh})
    d.t['phases'].append(row); d._touch('phases')
    d._note('add_phase', row['phase_id'], f'{d.label(pid)}: {start}–{end} {name_en} (G4.6 split, {SES})', SRC_SPLIT[pid])
    return row['phase_id']

SRC_SPLIT = {'P00060': 'enwiki;sichuan_museum_dujiangyan', 'P00078': 'enwiki;livius_alexander_iv',
             'P00089': 'enwiki;historyofwar_latin_war', 'P02431': 'enwiki;cowgill_teotihuacan;met_teotihuacan',
             'P02432': 'enwiki;ebsco_monte_alban;cliopatria'}

# ============================================================ ratings
def gov_rule(tests):
    t = tests.split(); tot = sum({'+': 1, '0': 0, '-': -1}[c] for c in t); weak = t.count('-')
    if tot >= 4 and weak == 0: return 'A', tot
    if tot >= 2 and t[0] != '-': return 'B', tot
    if t[0] == '-' and tot <= -2: return 'D', tot
    return 'C', tot

ROWS = {}     # sid -> dict(cells={dim: (grade, en, zh, dn, rkey)}, tests, srcs, head)
def R(sid, cells, srcs=(), head='', tests=None):
    ROWS[sid] = dict(cells=cells, srcs=srcs, head=head, tests=tests)

for sid, cit, url, note in SOURCES:
    d.add_source(sid, cit, url, TODAY, note)

# ---------------- D2 Qin
d.set_phase('P00060-11', source=SRC_SPLIT['P00060'], reason='G4.6 split at 256 BCE (S400 D2 a)', start=-256,
            name_en='From the fall of Zhou', name_zh='灭周以后',
            note_en="From the annexation of the Zhou royal domain (256 BCE): the Dujiangyan works (c. 256-251), the Zhengguo Canal (246), the Lüshi chunqiu (239) and the wars of unification (230–221 BCE).",
            note_zh='自并周王畿（前256年）起：修都江堰（约前256—前251年），开郑国渠（前246年），编《吕氏春秋》（前239年），统一战争（前230—前221年）。')
_l = next(x for x in d.t['event_polities'] if x['event_id'] == 'E00020' and x['polity_id'] == 'P00060')
d.link_event('E00020', 'P00060', _l['role'], 'phase', _l['note_en'], _l['note_zh'], source=SRC_SPLIT['P00060'])
QIN_E = add_phase('P00060', -316, -256, 'From the conquest of Ba and Shu', '灭巴蜀以后',
    "From the conquest of Ba and Shu (316 BCE): Hanzhong taken (312), victory at Yique (293), the sack of Ying (278), Li Bing's governorship of Shu and Changping (260), until the end of the Zhou royal house (256).",
    '自灭巴蜀（前316年）起：取汉中（前312年），伊阙之战（前293年），拔郢（前278年），李冰守蜀，长平之战（前260年），至周室亡（前256年）止。')
d.set_measure(QIN_E, source='cliopatria;seshat', reason='new phase (S400 D2 a)',
    area_kkm2='714.5', area_year='-260', area_method='gis', area_source='cliopatria', area_certainty='disputed',
    population_m='11.432', population_year='-260', population_method='derived', population_source='seshat;cliopatria',
    population_certainty='disputed',
    note_en='Area: about 714.5 thousand km² (Cliopatria "Qin" 277–231 BCE: Guanzhong, Longxi, Ba, Shu, Hanzhong, Hedong and Nanjun). Population derived: 714.5 thousand km² × 16/km² (the Qin density rule, S87 D8) = 11.432 M; rough.',
    note_zh='面积：约714.5千平方公里（Cliopatria“Qin”前277—前231年：关中、陇西、巴、蜀、汉中、河东与南郡）。人口为推算：714.5千平方公里×每平方公里16人（秦人口密度规则，S87 D8）＝11.432百万；粗略。')
R(QIN_E, {
 'econ': ('B', "Shang Yang's land grants and the granaries of Shu and Nanjun fed the armies; Dujiangyan came only at the phase's end.",
          '商鞅授田，蜀与南郡之仓廪供军；都江堰至阶段之末方兴。', 'D2', 'new'),
 'mil': ('A', 'Won at Yique (293), sacked Ying (278) and destroyed Zhao at Changping (260): with the Successors and Maurya, the strongest army of its age.',
         '胜于伊阙（前293年），拔郢（前278年），长平破赵（前260年）：与继业诸国、孔雀并为当世劲旅。', 'D2', 'new'),
 'cult': ('C', 'Legalist government without a work of its own in these years; the Lüshi chunqiu came in 239.',
          '法家之治，此期无自身著作；《吕氏春秋》成于前239年。', 'D2', 'new'),
 'tech': ('B', 'Cast-iron tools in mass use and the plank roads through the Qinling to Shu: ahead of the ordinary, not yet the great works.',
          '铸铁农具广用，秦岭栈道通蜀：领先一般，大工程尚未兴。', 'D2', 'new'),
 'gov': ('', 'Administration and Law: counties, merit ranks and written statutes; Order and Integration: Ba, Shu and Nanjun ruled as commanderies.',
         '行政与法令：县制、军功爵与成文律令；秩序与整合：巴、蜀、南郡皆置郡而治。', 'D2', 'tests'),
 'soc': ('C', 'Heavy levies and mass conscription; no livelihood fact above the ordinary is recorded.',
         '赋役繁重，举国征兵；未见高于一般之生计记载。', 'D2', 'new'),
}, srcs=('whe_warring_states', 'sichuan_museum_dujiangyan', 'cliopatria'), tests='+ + + 0 +',
   head='new phase P00060-13 from the split of Qin 316-221 at 256 BCE (D2 a).')
R('P00060-11', {
 'mil': ('A', 'Conquered Han, Zhao, Wei, Chu, Yan and Qi in ten years (230-221): with Rome and the Maurya, the strongest army of its age.',
         '十年间（前230—前221年）灭韩、赵、魏、楚、燕、齐：与罗马、孔雀并为当世最强之军。', 'D2', 'split'),
 'tech': ('A', "Li Bing's Dujiangyan weir, still in use, the 300-li Zhengguo Canal and cast-iron tools in mass use: with Ptolemaic Egypt, the world frontier.",
          '李冰都江堰今犹在用，郑国渠三百里，铸铁农具广用：与托勒密埃及并为世界前沿。', 'D2', 'split'),
}, srcs=('whe_warring_states', 'sichuan_museum_dujiangyan'),
   head='phase re-cut to 256-221 BCE (D2 a); the E02 rung, grades kept.')

# ---------------- D3 Macedonia
d.set_phase('P00078-03', source=SRC_SPLIT['P00078'], reason='G4.6 split at 310 BCE (S400 D3 a)', end=-310,
            name_en='The regencies', name_zh='摄政时期',
            note_en="From Alexander's death (323): the regencies of Perdiccas, Antipater and Polyperchon for Philip III and Alexander IV, the Lamian War, the wars of the Successors and the murder of Philip III (317), until Cassander had Alexander IV killed (310).",
            note_zh='自亚历山大之死（前323年）起：佩尔狄卡斯、安提帕特与波利伯孔为腓力三世与亚历山大四世摄政，拉米亚战争，继业者战争，腓力三世遇害（前317年），至卡山德杀亚历山大四世（前310年）止。')
MAC_L = add_phase('P00078', -310, -294, 'Cassander and his sons', '卡山德及其诸子',
    "From the murder of Alexander IV (310): Cassander's rule over Macedon and Greece, his royal title (305), the coalition of Ipsus (301), the war of his sons (297–294), until Demetrius killed Alexander V (294).",
    '自亚历山大四世遇害（前310年）起：卡山德统治马其顿与希腊，称王（前305年），伊普苏斯之同盟（前301年），诸子之争（前297—前294年），至德米特里杀亚历山大五世（前294年）止。')
d.set_measure(MAC_L, source='cliopatria', reason='new phase (S400 D3 a)',
    area_kkm2='151.3', area_year='-300', area_method='gis', area_source='cliopatria', area_certainty='disputed',
    population_m='2', population_year='-300', population_method='estimate', population_source='enwiki', population_certainty='disputed',
    note_en='Area: about 151.3 thousand km² (Cliopatria "Macedonian Empire" 301–292 BCE: Macedonia, Thessaly and the Greek garrisons; the polygon may include some of Demetrius\' holdings). Population: about 2 million (Macedonia, Thessaly and the garrisoned cities); rough estimate.',
    note_zh='面积：约151.3千平方公里（Cliopatria“Macedonian Empire”前301—前292年：马其顿、色萨利与希腊驻防诸城；或含德米特里部分领地）。人口：约2百万（马其顿、色萨利与驻防诸城）；粗略估计。')
R('P00078-03', {
 'econ': ('B', "Alexander's treasuries at Susa and Cyinda paid the regents' and Successors' armies.",
          '亚历山大于苏萨与昆达之府库供摄政与继业诸军。', 'D3', 'split'),
 'mil': ('B', 'Won the Lamian War (322); the regents then fought one another and the satraps: one of several rival armies.',
         '胜拉米亚战争（前322年）；其后摄政与诸总督相攻：数强之一。', 'D3', 'split'),
 'cult': ('B', 'Cassander founded Cassandreia (316) and Thessalonica (315) and rebuilt Thebes (316).',
          '卡山德建卡山德里亚（前316年）与塞萨洛尼基（前315年），重建底比斯（前316年）。', 'D3', 'split'),
 'tech': ('C', 'Torsion artillery and siege towers are counted under Military; new cities on the common Greek grid.',
          '扭力弩炮与攻城塔计入军事；新城循希腊通行之棋盘式。', 'D3', 'arm'),
 'gov': ('', 'Order, Succession and Integration weak: three wars of the Successors, Philip III murdered (317), the satraps ruling for themselves.',
         '秩序、更替与整合皆弱：继业者三度交战，腓力三世遇害（前317年），诸总督各自为政。', 'D3', 'tests'),
 'soc': ('C', 'No livelihood fact above or below the ordinary is recorded.', '未见高于或低于一般之生计记载。', 'D3', 'liv'),
}, srcs=('livius_alexander_iv', 'cliopatria'), tests='- 0 0 - -',
   head='phase re-cut to 323-310 BCE (D3 a); the empire under the regents.')
R(MAC_L, {
 'econ': ('C', "Macedon's mines and timber and the new ports of Thessalonica and Cassandreia: an ordinary economy of its age.",
          '马其顿之矿产、木材与塞萨洛尼基、卡山德里亚新港：当世一般之经济。', 'D3', 'new'),
 'mil': ('B', 'Held Greece against Demetrius and joined the coalition that won at Ipsus (301): one of several rival armies.',
         '拒德米特里以保希腊，并预伊普苏斯（前301年）之胜盟：数强之一。', 'D3', 'new'),
 'cult': ('C', "Euhemerus wrote his Sacred History at Cassander's court; little else is recorded.",
          '欧赫墨罗斯于卡山德宫廷著《圣史》；此外记载甚少。', 'D3', 'new'),
 'tech': ('C', 'Phalanx, torsion artillery and walled cities: the ordinary toolkit of the Greek kingdoms of its age.',
          '方阵、扭力弩炮与城墙：当世通行技术。', 'D3', 'new'),
 'gov': ('', 'Order: Cassander held Macedon firmly to 297; Succession weak: his sons fought and killed their mother (297-294).',
         '秩序：卡山德稳据马其顿至前297年；更替为弱：其子相争并弑母（前297—前294年）。', 'D3', 'tests'),
 'soc': ('C', 'No livelihood fact above or below the ordinary is recorded.', '未见高于或低于一般之生计记载。', 'D3', 'new'),
}, srcs=('livius_alexander_iv', 'cliopatria'), tests='+ 0 0 - 0',
   head='new phase from the split of Macedonia 323-294 at 310 BCE (D3 a).')

# ---------------- D4 Rome
d.set_phase('P00089-05', source=SRC_SPLIT['P00089'], reason='G4.6 split at 338 BCE (S400 D4 a)', start=-338,
            note_en='From the settlement of the Latin War (338), which dissolved the Latin League: the Samnite Wars, the Via Appia (312), the Lex Hortensia (287) and the Pyrrhic War, until the First Punic War (264).',
            note_zh='自拉丁战争之安排（前338年）解散拉丁同盟起：萨莫奈战争，阿庇乌斯大道（前312年），霍滕西乌斯法（前287年）与皮洛士战争，至第一次布匿战争（前264年）止。')
ROM_E = add_phase('P00089', -367, -338, 'From the Licinio-Sextian laws', '李锡尼—塞克斯提乌斯法以后',
    'From the Licinio-Sextian laws (367), which restored the consulship and opened it to plebeians: the praetorship, wars with the Gauls, Tibur and Tarquinii, the first Samnite war (343–341) and the Latin War, until its settlement (338).',
    '自恢复执政官并向平民开放之李锡尼—塞克斯提乌斯法（前367年）起：设裁判官，与高卢人、提布尔、塔尔奎尼战，第一次萨莫奈战争（前343—前341年）与拉丁战争，至其安排（前338年）止。')
d.set_measure(ROM_E, source='enwiki;scheidel_roman_population', reason='new phase (S400 D4 a)',
    area_kkm2='1.9', area_year='-340', area_method='estimate', area_source='enwiki', area_certainty='disputed',
    population_m='0.2', population_year='-340', population_method='estimate', population_source='enwiki;scheidel_roman_population',
    population_certainty='disputed',
    note_en='Area: about 1.9 thousand km² (the ager Romanus with Veii and the Pomptine tribes of 358; Cliopatria\'s "Roman Republic" to 338 BCE (1.1) leaves out Veii); rough estimate. Population: about 0.2 million (Rome and its territory); rough estimate.',
    note_zh='面积：约1.9千平方公里（罗马公地，含维爱与前358年之蓬普廷诸部落；Cliopatria“Roman Republic”至前338年之1.1未计维爱）；粗略估计。人口：约0.2百万（罗马及其领土）；粗略估计。')
R(ROM_E, {
 'econ': ('C', 'Farming of Latium and the Pomptine land; Rome struck no coins before about 300.', '拉丁姆与蓬普廷之农耕；约前300年前罗马未铸币。', 'D4', 'new'),
 'mil': ('C', 'Beat the Gauls, Tibur and Tarquinii and won the Latin War (340-338): a power of central Italy.',
         '败高卢人、提布尔与塔尔奎尼，胜拉丁战争（前340—前338年）：意大利中部之一强。', 'D4', 'new'),
 'cult': ('C', 'Latin letters and the Twelve Tables in the common forms of its age; no work of note.', '拉丁文字与十二表法循当世通行之式；无著名作品。', 'D4', 'new'),
 'tech': ('C', 'Walls, temples and roads of Latium: the ordinary toolkit of its age.', '拉丁姆之城墙、神庙与道路：当世通行技术。', 'D4', 'new'),
 'gov': ('', 'Law: the praetorship (367) for justice; Succession: two consuls a year, one open to plebeians; Order: the orders still contested.',
         '法令：设裁判官司法（前367年）；更替：每年二执政官，其一许平民任之；秩序：等级之争未息。', 'D4', 'tests'),
 'soc': ('C', 'Debt relief and a cap on public land under the laws of 367; debt bondage (nexum) still in force.',
         '前367年之法减债并限公地；债务奴役（nexum）仍存。', 'D4', 'new'),
}, srcs=('historyofwar_latin_war', 'scheidel_roman_population'), tests='0 0 + + 0',
   head='new phase from the split of Rome 367-264 at 338 BCE (D4 a).')
R('P00089-05', {
 'mil': ('B', 'Conquered peninsular Italy in the Samnite Wars and against Pyrrhus: first in Italy, below the Seleucids, the Ptolemies and Qin.',
         '萨莫奈战争与皮洛士战争中征服意大利半岛：称雄意大利，逊于塞琉古、托勒密与秦。', 'D4', 'reg'),
}, srcs=('historyofwar_latin_war',), head='phase re-cut to 338-264 BCE (D4 a); grades kept.')

# ---------------- D5 Teotihuacan and Monte Albán
d.set_phase('P02431-01', source=SRC_SPLIT['P02431'], reason='G4.6 split at 1 and 250 CE (S400 D5 a)', start=250,
            name_en='The apartment-compound city', name_zh='公寓院落之城',
            note_en='Long phase: no datable turning point between the apartment compounds and the burning of the centre. From the Tlamimilolpa phase (c. 250): the apartment compounds, the foreign barrios, the reach to the Maya lowlands (378) and the Xolalpan city, until the burning of the centre (c. 550).',
            note_zh='长阶段：自公寓院落至中心被焚间无可定年之转折。自特拉米米洛尔帕期（约250年）起：公寓院落，外族街区，远及玛雅低地（378年），索拉尔潘期之城，至中心被焚（约550年）止。')
TEO_1 = add_phase('P02431', -100, 1, 'The Patlachique town', '帕特拉奇克期之城镇',
    'From the growth of the settlement (c. 100 BCE): the Patlachique phase, in which Teotihuacan grew from almost nothing to a town of perhaps 20,000 on 6–8 km², with little monumental building, until the Tzacualli phase (c. 1 CE).',
    '自聚落兴起（约前100年）起：帕特拉奇克期，特奥蒂瓦坎自几无人烟增至约二万人、六至八平方公里之城镇，少有纪念性建筑，至察夸利期（约公元1年）止。')
TEO_2 = add_phase('P02431', 1, 250, 'The ceremonial core', '礼仪中心之营建',
    'From the Tzacualli phase (c. 1 CE): the city of 60,000–80,000 on about 20 km², the Street of the Dead, the Pyramids of the Sun and Moon and the Feathered Serpent Pyramid (c. 150–250), through the Miccaotli phase, until the apartment compounds (c. 250).',
    '自察夸利期（约公元1年）起：六至八万人、约二十平方公里之城，亡灵大道，太阳与月亮金字塔及羽蛇神金字塔（约150—250年），历米考特利期，至公寓院落（约250年）止。')
for sid, ay, py, pm, en_p, zh_p in [
        (TEO_1, '-50', '-1', '0.02', 'about 0.02 million (the town of perhaps 20,000 at the end of the Patlachique phase (Cowgill)); rough estimate.',
         '约0.02百万（帕特拉奇克期末约二万人之城镇（考吉尔））；粗略估计。'),
        (TEO_2, '100', '250', '0.1', 'about 0.1 million (the city of 60,000–80,000 by about 100 CE and still growing (Cowgill), with its valley); rough estimate.',
         '约0.1百万（约公元100年六至八万人且续增之城（考吉尔）及其谷地）；粗略估计。')]:
    d.set_measure(sid, source='cliopatria;cowgill_teotihuacan', reason='new phase (S400 D5 a)',
        area_kkm2='5.8', area_year=ay, area_method='gis', area_source='cliopatria', area_certainty='disputed',
        population_m=pm, population_year=py, population_method='estimate', population_source='cowgill_teotihuacan', population_certainty='disputed',
        note_en='Area: about 5.8 thousand km² (Cliopatria\'s "Teotihuacan" from −50, 5,784 km²). Population: ' + en_p,
        note_zh='面积：约5.8千平方公里（Cliopatria“Teotihuacan”前50年起，5,784平方公里）。人口：' + zh_p)
R(TEO_1, {
 'econ': ('C', 'A farming town of perhaps 20,000 drawing settlers from the Basin of Mexico (Cowgill).', '约二万人之农耕城镇，吸纳墨西哥盆地移民（考吉尔）。', 'D5', 'new'),
 'mil': ('C', 'Limited evidence; no campaign of note recorded.', '证据有限；未见重大战事记载。', 'D5', 'new'),
 'cult': ('C', 'Little monumental building yet (Cowgill); no work of note.', '尚少纪念性建筑（考吉尔）；无著名作品。', 'D5', 'new'),
 'tech': ('C', 'Stone tools, maize farming and adobe building, without metal, draught animals or wheels.', '石器、玉米农耕与土坯建筑，无金属、役畜与车轮。', 'D5', 'new'),
 'gov': ('', 'Limited evidence; no test can be read (G5): a growing town known from survey sherds.', '证据有限；五项无从判读（G5）：仅凭调查陶片所知之新兴城镇。', 'D5', 'tests'),
 'soc': ('C', 'Limited evidence; nothing places it above or below the ordinary.', '证据有限；无从判其高于或低于一般。', 'D5', 'new'),
}, srcs=('cowgill_teotihuacan', 'met_teotihuacan', 'cliopatria'), tests='0 0 0 0 0',
   head='new phase from the split of Teotihuacan 100 BCE-550 at 1 CE (D5 a).')
R(TEO_2, {
 'econ': ('B', 'The obsidian workshops and a city of 60,000-80,000, the largest of the Americas: the richest of a region that held no world leader.',
          '黑曜石作坊与六至八万人之城，为美洲最大：所在区域无世界领先者，为其首富。', 'D5', 'new'),
 'mil': ('C', 'Limited evidence; no conquest recorded before the reach to the Maya lowlands in 378.', '证据有限；378年远及玛雅低地以前未见征服。', 'D5', 'new'),
 'cult': ('B', 'The Pyramids of the Sun and Moon and the Feathered Serpent Pyramid (c. 150-250): the model of later Mesoamerica; no literature.',
          '太阳、月亮金字塔与羽蛇神金字塔（约150—250年）：后世中美洲之范式；无文学。', 'D5', 'new'),
 'tech': ('C', 'Monumental building in stone and rubble without metal tools, draught animals, wheels or a working script.', '以石与碎石营建巨构，然无金属工具、役畜、车轮与成熟文字。', 'D5', 'new'),
 'gov': ('', 'Order: an unwalled city that grew fourfold; Administration: the Street of the Dead and one orientation for the whole city.',
         '秩序：不设城墙之城扩大四倍；行政：亡灵大道与全城统一之方位。', 'D5', 'tests'),
 'soc': ('C', 'Limited evidence; some 200 people sacrificed at the Feathered Serpent Pyramid.', '证据有限；羽蛇神金字塔献祭约二百人。', 'D5', 'new'),
}, srcs=('cowgill_teotihuacan', 'met_teotihuacan', 'cliopatria'), tests='+ + 0 0 0',
   head='new phase from the split of Teotihuacan 100 BCE-550 at 1 and 250 CE (D5 a).')
R('P02431-01', {
 'cult': ('B', 'Painted apartment compounds and the talud-tablero style copied as far as Tikal and Kaminaljuyu: Mesoamerica\'s model; no literature.',
          '彩绘公寓院落与斜坡—立板式远播蒂卡尔与卡米纳尔胡尤：中美洲之范式；无文学。', 'D5', 'g42'),
}, srcs=('cowgill_teotihuacan', 'met_teotihuacan'), head='phase re-cut to 250-550 (D5 a); the E03 rung, grades kept; the pyramids go to 1-250 (G4.2).')

d.set_phase('P02432-02', source=SRC_SPLIT['P02432'], reason='G4.6 split at 200 and 500 (S400 D5 a)', end=200,
            name_en='The Zapotec expansion (Monte Albán II)', name_zh='萨波特克之扩张（阿尔班山第二期）',
            note_en='Long phase: Period II is one ceramic period, without a datable turning point inside it. From Period II (c. 100 BCE): the conquest of Cuicatlán and the highlands named on Building J and the fortified hill city, until the Classic Period III (c. 200).',
            note_zh='长阶段：第二期为一陶器期，期内无可定年之转折。自第二期（约前100年）起：征服奎卡特兰及J号建筑所载高地诸地，山城设防，至古典第三期（约200年）止。')
MA_3A = add_phase('P02432', 200, 500, 'The Classic city (Monte Albán IIIA)', '古典期之城（阿尔班山第三期A）',
    'Long phase: Period IIIA is one ceramic period, without a datable turning point inside it. From Period III (c. 200): the Main Plaza at its full size, the outer provinces given up, the ties to Teotihuacan recorded on the South Platform, until Period IIIB (c. 500).',
    '长阶段：第三期A为一陶器期，期内无可定年之转折。自第三期（约200年）起：中央广场臻于全盛，外围诸省放弃，与特奥蒂瓦坎之往来载于南台，至第三期B（约500年）止。')
MA_3B = add_phase('P02432', 500, 800, 'The late Classic city (Monte Albán IIIB–IV)', '古典晚期之城（阿尔班山第三期B至第四期）',
    'Long phase: Periods IIIB and IV are dated only roughly, without a datable turning point between them. From Period IIIB (c. 500): the city at its largest, about 25,000 people, its painted tombs and urns, the decline after about 700, until its abandonment (c. 800).',
    '长阶段：第三期B与第四期仅可约略定年，其间无可定年之转折。自第三期B（约500年）起：城市最盛，约二万五千人，彩绘墓葬与陶瓮，约700年后衰落，至其废弃（约800年）止。')
for sid, ay, py, pm, en_p, zh_p in [
        ('P02432-02', '100', '100', '0.1', 'about 0.1 million (Monte Albán and the valley in Period II); rough estimate.', '约0.1百万（第二期之阿尔班山与谷地）；粗略估计。'),
        (MA_3A, '400', '400', '0.12', 'about 0.12 million (Monte Albán and the valley in Period IIIA); rough estimate.', '约0.12百万（第三期A之阿尔班山与谷地）；粗略估计。'),
        (MA_3B, '550', '600', '0.15', 'about 0.15 million (Monte Albán of about 25,000 and the valley); rough estimate.', '约0.15百万（约二万五千人之阿尔班山与谷地）；粗略估计。')]:
    d.set_measure(sid, source='cliopatria;ebsco_monte_alban', reason='phase re-cut (S400 D5 a)',
        area_kkm2='69.4', area_year=ay, area_method='gis', area_source='cliopatria', area_certainty='disputed',
        population_m=pm, population_year=py, population_method='estimate', population_source='enwiki;ebsco_monte_alban', population_certainty='disputed',
        note_en='Area: about 69.4 thousand km² (Cliopatria\'s "Zapotec Civilization" of the same years, 69,434 km²). Population: ' + en_p,
        note_zh='面积：约69.4千平方公里（Cliopatria同期“Zapotec Civilization”，69,434平方公里）。人口：' + zh_p)
R('P02432-02', {'econ': ('C', 'Tribute from the conquered provinces of a valley state; Teotihuacan, not Monte Albán, led the region from about 1 CE.',
                        '贡赋来自谷地国家所征服之省份；约公元1年后领先本区域者为特奥蒂瓦坎，非阿尔班山。', 'D5', 'lead')},
  srcs=('ebsco_monte_alban', 'cowgill_teotihuacan', 'cliopatria'), head='phase re-cut to 100 BCE-200 CE (D5 a); graded on its own years.')
R(MA_3A, {
 'econ': ('C', 'Tribute of the Valley of Oaxaca after the outer provinces were given up: an ordinary economy of its age.', '外围诸省放弃后，仅得瓦哈卡谷地之贡赋：当世一般之经济。', 'D5', 'new'),
 'mil': ('C', 'No conquest recorded; the provinces of Period II were given up.', '未见征服记载；第二期诸省已放弃。', 'D5', 'new'),
 'cult': ('B', 'Glyphic stelae of the South Platform, effigy urns and the first painted tombs: the Zapotec script and calendar in use.',
          '南台之象形文字石碑、人像陶瓮与早期彩绘墓：萨波特克文字与历法通行。', 'D5', 'new'),
 'tech': ('C', 'The ordinary toolkit of its age; no advance recorded.', '当世通行技术；未见创新记录。', 'D5', 'new'),
 'gov': ('', 'Integration: the valley held from one capital; the other tests cannot be read from archaeology.', '整合：谷地统于一都；余项无从据考古判读。', 'D5', 'tests'),
 'soc': ('C', 'Limited evidence; archaeology only.', '证据有限；仅有考古证据。', 'D5', 'new'),
}, srcs=('ebsco_monte_alban', 'cliopatria'), tests='0 0 0 0 +', head='new phase from the split of Monte Albán II-III at 200 and 500 (D5 a).')
R(MA_3B, {
 'econ': ('C', 'A city of about 25,000 living on the valley\'s farms and tribute: an ordinary economy of its age.', '约二万五千人之城，赖谷地农耕与贡赋：当世一般之经济。', 'D5', 'new'),
 'mil': ('C', 'No conquest recorded; a hilltop capital among rival valley centres.', '未见征服记载；山顶都城与谷地诸中心并立。', 'D5', 'new'),
 'cult': ('B', 'The painted tombs (Tomb 104) and effigy urns of Zapotec art, with glyphic texts.', '萨波特克艺术之彩绘墓（104号墓）与人像陶瓮，附象形文字。', 'D5', 'new'),
 'tech': ('C', 'The ordinary toolkit of its age; no advance recorded.', '当世通行技术；未见创新记录。', 'D5', 'new'),
 'gov': ('', 'Integration: the valley held from one capital to about 700, then lost to rival centres; the other tests cannot be read.', '整合：约700年前谷地统于一都，其后为诸中心所分；余项无从判读。', 'D5', 'tests'),
 'soc': ('C', 'Limited evidence; archaeology only.', '证据有限；仅有考古证据。', 'D5', 'new'),
}, srcs=('ebsco_monte_alban', 'cliopatria'), tests='0 0 0 0 0', head='new phase from the split of Monte Albán II-III at 200 and 500 (D5 a).')

# ---------------- D6 Long phases: notes; Pandyas and Cholas
MJ = ('Long phase: the Puranic and Buddhist lists date no turning point inside the kingdom; it is graded on most of its years. ',
      '长阶段：往世书与佛典名录未载国内可定年之转折；按多数年份评分。')
INDUS = ('Long phase: the mature Harappan sub-phases are dated only to a century or two and mark no change of the polity; it is graded on most of its years. ',
         '长阶段：成熟哈拉帕期之分期仅可定至一二百年，不标志政权之变；按多数年份评分。')
ARCH = ('Long phase: its archaeological sub-phases are dated only roughly and mark no datable change of the polity; it is graded on most of its years. ',
        '长阶段：其考古分期仅可约略定年，不标志政权可定年之变；按多数年份评分。')
HAN = ('Long phase: known only from Chinese records, which date no turning point before the submission to Han; it is graded on most of its years. ',
       '长阶段：仅见于中国史籍，归汉之前未载可定年之转折；按多数年份评分。')
LONG = {
 'P00009-01': ('Long phase: the traditional dynasty has no datable turning point; it is graded on most of its years. ', '长阶段：传统所称之夏无可定年之转折；按多数年份评分。'),
 'P00025-03': MJ, 'P00034-04': MJ, 'P00035-03': MJ, 'P00072-04': MJ, 'P00074-04': MJ, 'P00076-04': MJ, 'P00079-04': MJ, 'P00081-04': MJ,
 'P00032-04': ('Long phase: the decline after the Śālva defeat cannot be dated (Witzel); the phase is graded on most of its years, the Vedic canon by origin credit. ',
               '长阶段：败于沙尔瓦以后之衰落无从定年（维策尔）；按多数年份评分，吠陀经典依起源归属。'),
 'P00032-05': MJ, 'P00036-03': MJ,
 'P00036-02': ('Long phase: the Vedic kingdom has no datable turning point before the change of government (c. 500); it is graded on most of its years. ',
               '长阶段：政体改变（约前500年）以前，吠陀王国无可定年之转折；按多数年份评分。'),
 'P01442-01': ARCH, 'P01443-01': ARCH, 'P01772-01': ARCH, 'P02432-01': ARCH,
 'P01662-01': INDUS, 'P01663-01': INDUS, 'P01664-01': INDUS, 'P01665-01': INDUS,
 'P01447-01': HAN, 'P01448-01': HAN,
}
for pid, (en, zh) in LONG.items():
    p = next(x for x in d.t['phases'] if x['phase_id'] == pid)
    assert 'Long phase:' not in p['note_en'], pid
    d.set_phase(pid, source='enwiki', reason='Long phase note (G4.6; S400 D6 a)', note_en=en + p['note_en'], note_zh=zh + p['note_zh'])

R('P00099-01', {'mil': ('C', "Nedunjeliyan II's victory at Talaiyalanganam over the Chola, the Chera and five chiefs: one battle in seven centuries.",
                        '内顿切利扬二世于塔莱亚兰加南胜朱罗、哲罗及五首领：七百年中之一役。', 'D6', 'most')},
  srcs=(), head='long phase graded on most of its years (G4.1, G4.6).')
R('P00110-04', {'mil': ('C', "Karikala's victory at Venni over the Chera and the Pandya: one battle in six centuries.",
                        '卡里卡拉于文尼胜哲罗与潘地亚：六百年中之一役。', 'D6', 'most')},
  srcs=(), head='long phase graded on most of its years (G4.1, G4.6).')

# ---------------- D7 Technology
R('P02122-09', {'tech': ('B', "Archimedes' mathematics and mechanics, his water screw and the great ship Syracusia (c. 240): one scholar's science, not a state's lasting edge.",
                         '阿基米德之数学与力学、螺旋提水器与巨舰叙拉古西亚号（约前240年）：一人之学，非国家持久之优势。', 'D7', 'one')},
  srcs=('whe_archimedes',), head='Technology read by G3.1 v4.1 beside Rhodes.')
R('P02122-10', {
 'mil': ('B', "Archimedes' catapults, cranes and claws held a Roman army and fleet off for two years (Polybius), until surprise took the city (212).",
         '阿基米德之弩炮、起重机与铁爪拒罗马水陆之师两年（波利比乌斯），前212年遭奇袭而陷。', 'D7', 'armup'),
 'tech': ('B', "Archimedes' mechanics: the science behind the engines, which are counted under Military.", '阿基米德之力学：器械背后之学理；器械本身计入军事。', 'D7', 'arm'),
 'cult': ('C', "Archimedes' work is counted under Technology and Military; otherwise the ordinary Greek letters of a city under siege.",
          '阿基米德之成就计入科技与军事；此外为围城中一般之希腊文教。', 'D7', 'arm'),
}, srcs=('whe_archimedes',), head='Technology and Military read by G3.1 v4.1.')
R('P00108-04', {'tech': ('B', "Eratosthenes measured the earth's circumference and Philo wrote on mechanics; the Canopus calendar (238) went unused: science without an edge.",
                         '埃拉托色尼测地球周长，菲隆著机械学；卡诺普斯历法（前238年）未行：科学而无实效之优势。', 'D7', 'sci'),
                'econ': ('A', 'Revenue at its height under Ptolemy III, with Cyrenaica regained and the Fayum settled: with Qin, the richest state of its age.',
                         '托勒密三世时岁入最盛，复得昔兰尼加，法尤姆垦殖：与秦并为当世最富。', 'D10', 'cmp')},
  srcs=('britannica_ctesibius',), head='Technology read by G3.1 v4.1 (Ctesibius worked under Ptolemy II, G4.2).')
R('P02116-02', {'tech': ('C', "Naval engineering and the defence against Demetrius' siege towers (305-304) are counted under Military; no technique of its own.",
                         '海军工程与305—304年拒德米特里攻城塔之守御计入军事；无自身之技术。', 'D7', 'arm')},
  srcs=(), head='Technology read by G3.1 v4.1.')

# ---------------- D8 Evidence pairs
R('P00056-02', {'mil': ('C', "Hazael took Gilead and left Jehoahaz fifty horsemen and ten chariots; Joash and Jeroboam II won the land back after 800.",
                        '哈薛夺基列，约哈斯仅余马兵五十、战车十乘；约阿施与耶罗波安二世于前800年后收复。', 'D8', 'most')},
  srcs=('bible_2kings_13',), head='read beside Hazael\'s Damascus (evidence asymmetry).')
R('P00114-03', {
 'cult': ('C', 'Greek civic buildings and portrait coins in the common Greek forms of its age; no work of its own.', '希腊式公共建筑与肖像钱币循当世希腊通行之式；无自身作品。', 'D8', 'recv'),
 'tech': ('C', 'Fortification, minting and canal irrigation received from the Achaemenid and Greek tradition: the ordinary toolkit of its age.',
          '筑城、铸币与渠灌承自阿契美尼德与希腊传统：当世通行技术。', 'D8', 'recv'),
}, srcs=('whe_bactria',), head='read beside the Nanda (evidence asymmetry).')

# ---------------- D9 S398 list
R('P00142-07', {'gov': ('', 'Order, Succession and Integration weak: Gallienus and Claudius II died within two years, and Gaul and Palmyra broke away until 273-274.',
                        '秩序、更替与整合皆弱：伽利埃努斯与克劳狄二世二年间相继而亡，高卢与帕尔米拉分立至273—274年。', 'D9', 'tests')},
  srcs=(), tests='- 0 0 - -', head='Governance re-read on the five tests (S398 list).')
R('P00191-04', {'gov': ('', 'Order and Integration weak: Rome sacked (410), usurpers in Britain and Gaul, and Goths, Vandals and Sueves settled in Gaul and Spain.',
                        '秩序与整合为弱：罗马遭劫（410年），不列颠、高卢迭有篡立，哥特、汪达尔、苏维汇人据高卢、西班牙。', 'D9', 'tests')},
  srcs=(), tests='- 0 0 0 -', head='Governance re-read on the five tests (S398 list).')
R('P00158-07', {
 'tech': ('C', "The Shushtar weir is Shapur I's work; silk weaving by settled captives was a received craft: the ordinary toolkit of its age.",
          '舒什塔尔堰为沙普尔一世所建；安置俘虏之丝织为传入之工艺：当世通行技术。', 'D9', 'g42'),
 'soc': ('C', 'No livelihood fact of the phase above the ordinary is recorded.', '未见本阶段高于一般之生计记载。', 'D9', 'liv'),
}, srcs=('britannica_shapur_i', 'iranica_shapur_ii'), head='the E03 rung re-read on its thin cells (S398 list); the ladder amended (v4.1).')

# ---------------- D10 Label screen: A lines with a world comparison; Illyrian stock lines
A_LINES = {
 'P00124-06': ('cult', 'The Stone Canal council (51 BCE) fixed the classics and Huan Kuan recorded the salt and iron debate: with Rome, the leading literate culture.',
               '石渠阁会议（前51年）定经义，桓宽录盐铁之议：与罗马并为当世文教之首。'),
 'P00147-04': ('cult', "Ban Gu's Hanshu, Wang Chong's Lunheng and the White Tiger Hall debates (79); Buddhism reached the court: with Rome, the leading literate culture.",
               '班固《汉书》、王充《论衡》与白虎观会议（79年）；佛教入宫廷：与罗马并为当世文教之首。'),
 'P00147-05': ('cult', "Xu Shen's Shuowen dictionary (100), Ban Zhao's completion of the Hanshu and Zhang Heng's rhapsodies: with Rome, the leading literate culture of its age.",
               '许慎《说文》（100年）、班昭续成《汉书》与张衡之赋：与罗马并为当世文教之首。'),
 'P00171-02': ('cult', "Wang Xizhi's Orchid Pavilion preface (353), Sun Chuo and Zhi Dun: with Rome and Sasanian Iran, one of the three great literate courts.",
               '王羲之《兰亭序》（353年）、孙绰与支遁：与罗马、萨珊并为当世三大文教宫廷。'),
 'P00171-07': ('cult', "Gu Kaizhi's painting, Huiyuan's community on Mount Lu and Faxian's journey (399): with the Gupta court, the leading centre of letters and Buddhist thought.",
               '顾恺之之画、慧远庐山僧团与法显西行（399年）：与笈多宫廷并为当世文教与佛学之首。'),
 'P00171-08': ('cult', "Tao Yuanming's poetry, Xie Lingyun's first landscape verse and Faxian's Record (414): with the Gupta court, the leading centre of letters of its age.",
               '陶渊明之诗、谢灵运首创山水诗与法显《佛国记》（414年）：与笈多宫廷并为当世文教之首。'),
 'P00108-01': ('econ', "The grain of the Nile, royal monopolies and Alexandria's harbour: with Qin and the Maurya, the richest state of its age.",
               '尼罗河之谷物、王室专营与亚历山大港：与秦、孔雀并为当世最富，古今之估皆然。'),
 'P00106-01': ('mil', 'Won the east to the Jaxartes (311-303), then Ipsus (301) and Corupedium (281): with the Maurya and Qin, the strongest army of its age.',
               '东取至药杀水，胜于伊普苏斯（前301年）与库鲁佩迪安（前281年）：与孔雀、秦并为当世劲旅。'),
 'P00089-10': ('mil', 'Forty legions and two fleets fought at Philippi and Actium; Ventidius drove the Parthians from Syria (39-38): no army of its age was larger.',
               '四十军团与两支舰队战于腓立比、亚克兴；文提狄乌斯逐帕提亚人出叙利亚：当世无更大之军。'),
 'P00041-09': ('cult', "Plato's Academy with Aristotle, Isocrates, Demosthenes and Praxiteles: with the Hundred Schools of the Chinese states, the leading centre of thought of its age.",
               '柏拉图学园与亚里士多德、伊索克拉底、德摩斯梯尼、普拉克西特列斯：与中国诸子百家并为当世思想之首。'),
 'P00173-06': ('cult', 'Gupta sculpture at Mathura and Sarnath and Sanskrit court poetry; Nalanda traditionally founded: with Byzantium and Jin, a leading literate culture.',
               '秣菟罗、鹿野苑之笈多雕刻与梵文宫廷诗；相传创那烂陀寺：与拜占庭、晋并为当世文教之首。'),
}
for sid, (dim, en, zh) in A_LINES.items():
    R(sid, {dim: ('A', en, zh, 'D10', 'cmp')}, srcs=(), head='label screen: A line names its world comparison.')
STOCK = {
 'P00097-01': ('No writing of its own; Agron\'s kingdom and its fleet of lembi are known only from Polybius and other Greek authors.',
               '无自身文字；阿格隆之国及其轻舟舰队仅见于波利比乌斯等希腊作者。'),
 'P00097-03': ('No writing of its own; Teuta\'s raids and the First Illyrian War are known only from Polybius and Appian.',
               '无自身文字；特乌塔之劫掠与第一次伊利里亚战争仅见于波利比乌斯与阿庇安。'),
 'P00117-03': ('No writing of its own; Longarus, Bato and Monunius appear only in Polybius and Livy.', '无自身文字；隆加鲁斯、巴托与莫努尼乌斯仅见于波利比乌斯与李维。'),
 'P02118-01': ('No writing of its own; Bardylis is known only from Diodorus and other Greek authors.', '无自身文字；巴尔迪利斯仅见于狄奥多罗斯等希腊作者。'),
 'P02119-01': ('No writing of its own; Glaukias appears only in Greek authors, as guardian of the young Pyrrhus.', '无自身文字；格劳基亚斯仅见于希腊作者，为幼年皮洛士之监护者。'),
}
for sid, (en, zh) in STOCK.items():
    R(sid, {'cult': ('D', en, zh, 'D10', 'lab')}, srcs=(), head='label screen: stock line.')

# D10 wording by rule (C cells): exact stored line -> new line
RULES = {
 ('econ', 'An ordinary agrarian economy of the central plain.'): ('Millet and wheat farming with local exchange: an ordinary agrarian economy.', '粟麦农耕，有地方交换：一般农业经济。'),
 ('cult', 'Temples and coinage in the regional tradition.'): ('Temples and coinage in the common forms of its age; no work of note.', '神庙与钱币循当世通行之式；无著名作品。'),
 ('soc', 'Ordinary for the Cypriot city-kingdoms.'): ('No livelihood fact above or below the ordinary is recorded.', '未见高于或低于一般之生计记载。'),
}

# ================================================================ APPLY ratings
ratings = {r['scope_id']: dict(r) for r in d.t['ratings']}
phases = {p['phase_id']: p for p in d.t['phases']}
mid = {pid: (int(p['start']) + int(p['end'])) / 2 for pid, p in phases.items() if p['end']}
SCOPE_M1C = {pid for pid, m in mid.items() if m < 500}
for (dim, line), new in RULES.items():
    for sid in sorted(SCOPE_M1C):
        o = ratings.get(sid)
        if o and o[dim + '_why_en'] == line:
            assert o[dim] == 'C', (sid, dim)
            ROWS.setdefault(sid, dict(cells={}, srcs=(), head='label screen: wording by rule.', tests=None))
            ROWS[sid]['cells'][dim] = ('C', new[0], new[1], 'D10', 'reg')
n_rule = sum(1 for s in ROWS.values() for c in s['cells'].values() if c[4] == 'reg' and c[3] == 'D10')
assert n_rule == 30, n_rule

log = []
FAULTS = []
for sid in sorted(ROWS):
    spec = ROWS[sid]
    old = ratings.get(sid)
    f = {}
    if old:
        f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    en_parts = [f'{SES} {PART} (rubric {RUBRIC}): {spec["head"]}']
    zh_parts = [f'{SES} M1c收尾第二部分（评分标准{RUBRIC}）：']
    for dim, (grade, l_en, l_zh, dn, rkey) in spec['cells'].items():
        r_en, r_zh = RS[rkey]
        a = old[dim] if old else ''
        if dim == 'gov':
            grade, tot = gov_rule(spec['tests'])
            t = spec['tests'].split()
            en_parts.append('Governance tests ' + ' '.join(f'{k}{v}' for k, v in zip('OALSI', t)) +
                            f' (+ strong, 0 ordinary, - weak; total {tot:+d}) -> {grade} by G8.3.'.replace('total +0', 'total 0'))
            zh_parts.append('治理五项 ' + ' '.join(f'{ZT[k]}{v}' for k, v in zip('OALSI', t)) + f'（+强、0一般、-弱；合计{tot:+d}），按G8.3为{grade}。'.replace('合计+0', '合计0'))
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = grade, l_en, l_zh
        g_en, g_zh = DN[dim]
        if not old:
            en_parts.append(f'{g_en} {grade} ({dn} a): {r_en}'); zh_parts.append(f'{g_zh}{grade}（{dn} a）：{r_zh}')
        elif a != grade:
            en_parts.append(f'Changed {g_en} {a}->{grade} ({dn} a): {r_en}'); zh_parts.append(f'改{g_zh}{a}->{grade}（{dn} a）：{r_zh}')
        else:
            assert old[f'{dim}_why_en'] != l_en, (sid, dim, 'line unchanged')
            en_parts.append(f'{g_en} {grade} kept, line re-worded ({dn} a): {r_en}'); zh_parts.append(f'{g_zh}{grade}维持，理由改写（{dn} a）：{r_zh}')
        log.append((sid, dim, a or '-', grade, dn))
    if not spec['cells']:
        en_parts.append('Grades and lines kept.'); zh_parts.append('等级与理由维持。')
    src = 'enwiki' + ''.join(';' + s for s in spec['srcs'])
    en_parts.append(f'Source: {src}.'); zh_parts.append(f'来源：{src}。')
    for dim in DIMS:
        assert f.get(dim), (sid, dim, 'grade missing')
        if len(f[f'{dim}_why_en'].split()) > 25: FAULTS.append((sid, dim, 'en', len(f[f'{dim}_why_en'].split())))
        if len(f[f'{dim}_why_zh']) > 50: FAULTS.append((sid, dim, 'zh', len(f[f'{dim}_why_zh'])))
    note_en, note_zh = ' '.join(en_parts), ''.join(zh_parts)
    if old and old['note_en']: note_en = old['note_en'] + ' ' + note_en
    if old and old['note_zh']: note_zh = old['note_zh'] + note_zh
    f['note_en'], f['note_zh'] = note_en, note_zh
    d.set_rating(sid, source=src, rubric_version=RUBRIC, prompt_version=(old['prompt_version'] if old else '') or 'rating-v1',
                 method='ai_assisted', rated_on=TODAY, **f)

assert not FAULTS, FAULTS
ch = [x for x in log if x[2] != x[3]]
print(f'{SES}: {len(ROWS)} rating rows written ({sum(1 for s in ROWS if s not in ratings)} new); {len(log)} cells; {len(ch)} grade changes or new grades')
for x in ch:
    print('  ', *x)
d.save()
