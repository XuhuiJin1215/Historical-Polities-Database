"""S380 — Governance revision R4a: the pre-1500 cells of the S378 lists re-graded under rubric v3.1.

Scope (roadmap "Stage 3 close", R4a; S378 D1, D3-D6; S379 D9 and Xuhui's standing instruction): the 290 cells of
notes/review/S378-R2-gov-screen.csv and -soc-screen.csv whose phase mid-year is before 1500 (Governance up/down/check 256,
re-wording 10, Social welfare 28; the four anchor cells already settled in S379 are left as they are). Each Governance cell
is read on the five tests (G8: O A L S I, + strong, 0 ordinary, - weak) and graded by G8.3; each Social welfare cell on G9,
G9.1 and G9.2. Every touched row records rubric_version 3.1 and a note naming the session, the tests and total, the G8.3
result and the decision (D-number) behind the kept or changed grade, with the source key.

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-02-S380-R4a.md):
  D1  D without any disorder (tributaries, vassals, small duchies, rump courts holding their remnant, personal unions,
      foreign wars) -> C | b: D kept where the polity was a tributary or rump.
  D2  "Limited evidence" with D -> C (G5) | b: D kept.
  D3  D kept where Order is weak (civil war, rival rulers, repeated seizures) with total -2 or below, or institutions in
      name only; D -> C where tyranny or purges show only in Law or Succession | b: all listed D kept.
  D4  Regime-label lines read on the tests: C kept for most; Corinth (Cypselids), the Peisistratids, the Deinomenids and
      Dionysius I C -> B; Goryeo's Ganghwa court C -> D | b: all kept at C.
  D5  Form-based A/B (democracy, election, parliament) read on the tests: kept where the tests carry them; Rhodes, the
      Arcadian League, the Visigoths 589-642, Tir Eoghain (two phases), Novgorod 1304-1348, Sicily 1282-1302 B -> C;
      Leon 1157-1230 A -> B | b: kept.
  D6  B/A beside a disorder word: Carolingian, Norman England, Zhao, Justinian, Philip II kept; Pala, Cambodia, Hungary,
      Epirus 1215-1230, Ayutthaya B -> C | b: kept.
  D7  Re-worded consistent lines, grade checked: Jin 678-636 and Goguryeo 642-668 B -> C, Ming 1402-1449 B -> A; others
      kept | b: lines re-worded, grades kept.
  D8  Social welfare: bondage-only and repression-only D -> C (G9, G9.1); Zheng 619-621 D kept on the siege famine (G9.2);
      Tang 649-690 A and Syracuse 344-317 B kept | b: Kuchlug's Qara Khitai kept at D (burned harvests).
  D9  Versioning and notes: rubric 3.1 on every touched row; notes in the S379 form (documents only).
Run from the repo root:  python changes/S380_R4a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S380'
RUBRIC = '3.1'
TODAY = '2026-12-02'
SRC = 'enwiki'
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
ZT = {'O': '秩', 'A': '行', 'L': '法', 'S': '更', 'I': '整'}
DN = {'gov': ('Gov', '治理'), 'soc': ('Soc', '民生')}

# S380 R4a decisions: (scope_id, dim, tests 'O A L S I' or '' for soc, grade, line_en, line_zh, D, reason_en, reason_zh)
# Shared lines
SMALL = ('All five tests ordinary: the duchy held under its own dukes; no civil war or broken succession recorded.',
         '五项皆一般：公国由本支公爵治理；无内战或继承断裂之记录。')
LIM = ('Limited evidence; rulers known mainly from genealogies or lists; no disorder recorded (G5).',
       '证据有限；统治者多仅见于谱系或王表；未见失序记录（G5）。')
TRIB = ('All five tests ordinary: a tributary ruler kept his own court and lands; no civil war or rival ruler recorded.',
        '五项皆一般：朝贡之君保有本国朝廷与领地；无内战或对立君主之记录。')
R_TRIB = ('tributary or vassal status is not disorder; D needs Order weak (G8.3).', '朝贡或附庸地位并非失序；评D须秩序为弱（G8.3）。')
R_SMALL = ('a small state among stronger neighbours is not disorder; D needs Order weak (G8.3).', '小国处强邻之间并非失序；评D须秩序为弱（G8.3）。')
R_LIM = ('Limited evidence with D: C unless evidence points down (G5).', '证据有限而评D：无向下证据者评C（G5）。')
R_BOND = ('bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).',
          '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
R_REPR = ('repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).',
          '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')

D = []
def g(sid, tests, grade, en, zh, dn, ren, rzh):
    D.append((sid, 'gov', tests, grade, en, zh, dn, ren, rzh))
def s(sid, grade, en, zh, dn, ren, rzh):
    D.append((sid, 'soc', '', grade, en, zh, dn, ren, rzh))
K = ('the line now names the deciding tests (G7).', '理由改写为起决定作用之检验（G7）。')

# ---------------- before 0
g('P00004-03', '- - 0 - -', 'D', 'Order and integration weak: Lagash and Uruk independent; succession weak: reigns of one to seven years; little administration.',
  '秩序与整合弱：拉格什、乌鲁克自立；更替弱：在位一至七年；行政薄弱。', 'D3', *K)
g('P01821-03', '0 0 0 0 0', 'C', 'All five tests ordinary: Puzur-Inshushinak united Susa and the highlands; inscriptions in Akkadian and Linear Elamite.',
  '五项皆一般：普祖尔-因舒希纳克统一苏萨与高地；有阿卡德文与线形埃兰文铭文。', 'D4', 'a conqueror\'s rule is a form, not a test; all tests ordinary.', '征服者统治属形式而非检验；五项皆一般。')
g('P00008-03', '- - 0 0 -', 'D', 'Order and integration weak: Ishbi-Erra of Isin and the provinces broke away; administration weak: provincial records stop; Ur fell (2004).',
  '秩序与整合弱：伊辛之伊什比-埃拉与诸省脱离；行政弱：行省档案中断；乌尔陷落（前2004年）。', 'D3', *K)
g('P01837-04', '- - 0 - 0', 'D', 'Order weak: Aramean and Sutean raids wrecked temples; succession weak: three short dynasties in fifty years.',
  '秩序弱：阿拉米人与苏提人劫掠毁庙；更替弱：五十年间三个短命王朝。', 'D3', *K)
g('P01837-07', '- - 0 - -', 'D', 'Order, succession and integration weak: years with no king (Babylonian Chronicle); Chaldean tribes held the south.',
  '秩序、更替与整合皆弱：数年无王（巴比伦编年史）；南部为迦勒底部落所据。', 'D3', *K)
s('P00058-05', 'C', 'Helotage of the conquered Messenians counts against B and A (G9.1); citizens fed from allotted estates.',
  '征服之美塞尼亚人沦为黑劳士，减B、A（G9.1）；公民赖分配份地为生。', 'D8', *R_BOND)
g('P01869-02', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P01870-01', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
s('P00041-01', 'C', 'Debt bondage of the hektemoroi counts against B and A (G9.1); no famine recorded.',
  '六一农之债务奴役减B、A（G9.1）；无饥荒记录。', 'D8', *R_BOND)
g('P00050-05', '0 + 0 - +', 'C', 'Administration and integration: ministers outside the ducal kin, conquests held; succession weak: two child dukes killed (651), Duke Hui by Qin.',
  '行政与整合：任用公族以外之卿，所并之地得守；更替弱：651年二幼君被杀，惠公赖秦得立。', 'D7',
  'the 651 killings and Duke Hui\'s Qin-backed accession make Succession weak; total +1.', '651年弑君与惠公借秦得立，更替为弱；合计+1。')
s('P00058-06', 'C', 'Helots far outnumbered citizens: bondage counts against B and A (G9.1); Spartiates fed from helot-worked lots.',
  '黑劳士远多于公民：人身依附减B、A（G9.1）；斯巴达人赖黑劳士耕种之份地为生。', 'D8', *R_BOND)
g('P02103-01', '+ + 0 0 0', 'B', 'Order: seventy years without civil strife; administration: harbour and market dues, the Diolkos built; Corinth among the richest Greek cities.',
  '秩序：七十年无内乱；行政：港口与市场税，修建迪奥尔科斯拖道；科林斯跻身希腊最富城邦。', 'D4',
  'Order and Administration strong (Periander\'s Diolkos, harbour dues); tyranny is a form, not a reason.', '秩序与行政为强（佩里安德之拖道、港税）；僭主制属形式，非理由。')
g('P00057-09', '- 0 0 - 0', 'D', 'Order and succession weak: Egypt and Babylon set up and removed kings (609, 597); Jerusalem besieged twice.',
  '秩序与更替弱：埃及与巴比伦废立国王（前609、前597年）；耶路撒冷两度被围。', 'D3', *K)
s('P00058-07', 'C', 'Helotage and the krypteia: bondage counts against B and A (G9.1); no famine or mass-death share recorded.',
  '黑劳士制与秘密警察：人身依附减B、A（G9.1）；无饥荒或大规模死亡比例。', 'D8', *R_BOND)
g('P00041-05', '+ + + 0 0', 'B', 'Order: peace in Attica; administration: a tithe on produce funding farm loans; law: Solon\'s laws kept, travelling judges.',
  '秩序：阿提卡安定；行政：征收产物什一税以贷农；法令：沿用梭伦法，设巡回法官。', 'D4',
  'Order, Administration and Law strong (Pisistratus\' produce tax and rural judges, enwiki); tyranny is a form, not a reason.',
  '秩序、行政与法令为强（庇西特拉图之产物税与乡村法官，enwiki）；僭主制属形式，非理由。')
g('P00041-06', '+ + + + +', 'A', 'Administration and integration: demes, ten tribes and the Council of 500 bound Attica; law: courts, ostracism; annual offices filled by rule.',
  '行政与整合：德莫、十部落与五百人议事会统合阿提卡；法令：法庭与陶片放逐；年度官职依制更替。', 'D5',
  'Grade kept on the tests: four strong, none weak; democracy itself earns nothing.', '依检验维持：五项为强、无弱者；民主制本身不计分。')
g('P02125-01', '0 0 0 0 0', 'C', 'All five tests ordinary: Anaxilas held Rhegium and Zancle (Messana) without recorded revolt.',
  '五项皆一般：阿纳克西拉斯据有利基翁与赞克勒（墨西拿），未见叛乱记录。', 'D4', 'a tyranny is a form, not a test; all tests ordinary.', '僭主制属形式而非检验；五项皆一般。')
g('P02122-01', '+ 0 0 0 +', 'B', 'Order: Gelon and Hieron ruled unchallenged; integration: Gela, Camarina and Megara joined to Syracuse, Aetna founded; victories at Himera and Cumae.',
  '秩序：格隆、希伦统治稳固；整合：格拉、卡马里纳、麦加拉并入叙拉古，建埃特纳；胜于希墨拉与库迈。', 'D4',
  'Order and Integration strong; the tyranny is a form, not a reason.', '秩序与整合为强；僭主制属形式，非理由。')
g('P02122-02', '+ 0 + 0 0', 'B', 'Order: the Athenian siege beaten off (415–413); law: Diocles\' written code; transfers of office by rule until 405.',
  '秩序：击退雅典围攻（前415—前413年）；法令：狄奥克勒斯成文法典；405年前官职依制更替。', 'D5',
  'Grade kept on Order and Law; democracy itself earns nothing.', '依秩序与法令维持；民主制本身不计分。')
g('P02116-01', '0 0 0 - +', 'C', 'Integration: Lindos, Ialysos and Kameiros united in one city (408); succession weak: revolutions of 395 and 391.',
  '整合：林多斯、伊阿利索斯、卡米罗斯合为一城（前408年）；更替弱：前395、前391年两度政变。', 'D5',
  'the revolutions of 395 and 391 make Succession weak; total 0; democracy earns nothing.', '前395、前391年政变，更替为弱；合计0；民主制不计分。')
g('P02122-03', '+ + - 0 +', 'B', 'Order: the revolt of 404 crushed, then 37 years\' rule; administration: arsenal and fleet financed; law weak: confiscations; integration: much of Sicily.',
  '秩序：平前404年之叛，治37年；行政：财政养武库舰队；法令弱：籍没；整合：据西西里大部。', 'D4',
  'Order, Administration and Integration strong, Law weak: +2 with one weak gives B; tyranny is a form.', '秩序、行政、整合为强，法令为弱：+2而一项弱，评B；僭主制属形式。')
g('P02104-01', '0 0 0 0 0', 'C', 'All five tests ordinary: Lycophron and Jason held Pherae and built a strong army; wars with Larissa\'s aristocrats were external.',
  '五项皆一般：吕哥弗隆与伊阿宋据费莱、建强军；与拉里萨贵族之战属对外。', 'D1',
  'war with neighbouring aristocrats is not disorder at home; D needs Order weak (G8.3).', '与邻邦贵族交战并非本国失序；评D须秩序为弱（G8.3）。')
g('P00050-08', '- - 0 0 -', 'D', 'Institutions in name only: the dukes held Quwo and Jiang at the mercy of Han, Zhao and Wei.',
  '机构名存实亡：晋公仅据曲沃、绛，仰韩、赵、魏鼻息。', 'D3', *K)
g('P02126-01', '+ 0 0 + 0', 'B', 'Order: Taras at peace and leading the Italiote League; succession: Archytas re-elected strategos seven times by rule.',
  '秩序：塔拉斯安定并领导意大利希腊同盟；更替：阿尔基塔斯依制七度当选将军。', 'D5', 'Grade kept on Order and Succession; democracy itself earns nothing.', '依秩序与更替维持；民主制本身不计分。')
s('P00058-08', 'C', 'Helot revolt after the earthquake of 464: losses below a tenth of the people; helotage counts against B and A (G9.1).',
  '464年地震后黑劳士起义：损失不及人口十分之一；黑劳士制减B、A（G9.1）。', 'D8', *R_BOND)
s('P00058-10', 'C', 'About 1,500 Spartiates; helots of Laconia count against B and A (G9.1); Messenia freed (369).',
  '斯巴达人约1500；拉科尼亚黑劳士减B、A（G9.1）；美塞尼亚获解放（前369年）。', 'D8', *R_BOND)
g('P02100-03', '+ 0 0 0 +', 'B', 'Order: Boeotia held under the boeotarchs; integration: the cities joined in one federal state; nine years read on what they show.',
  '秩序：维奥蒂亚在维奥蒂亚长官治下安定；整合：诸城合为联邦；九年短阶段就所见判断。', 'D5', 'Grade kept on Order and Integration; the federal form earns nothing.', '依秩序与整合维持；联邦形式不计分。')
g('P02102-01', '0 0 0 0 -', 'C', 'Integration weak: the league split over the Olympia funds; its cities fought on both sides at Mantinea (362).',
  '整合弱：同盟因奥林匹亚财款分裂；曼提尼亚之战（前362年）诸城分属两方。', 'D5',
  'the split of 363 and Mantinea make Integration weak; federal democracy earns nothing.', '前363年分裂与曼提尼亚之战，整合为弱；联邦民主不计分。')
g('P02003-01', '+ + 0 0 0', 'B', 'Administration: the chora divided into regular allotments; order: a century without recorded strife; the citizens\' oath to the laws.',
  '行政：城郊土地划为整齐份地；秩序：百年未见内乱；公民誓守法律。', 'D5', 'Grade kept on Order and Administration; the oath is a fact, not the reason.', '依秩序与行政维持；誓言为事实而非理由。')
g('P00052-09', '0 0 0 0 0', 'C', 'All five tests ordinary: a small court at Puyang under Wei\'s shadow; no civil war recorded.',
  '五项皆一般：濮阳小朝廷处魏之阴影下；无内战记录。', 'D1', *R_SMALL)
g('P02122-06', '0 + + 0 0', 'B', 'Administration: 60,000 settlers given land; law: the laws restored and revised; order ordinary: stasis under the Six Hundred.',
  '行政：授田六万移民；法令：恢复并修订法律；秩序一般：六百人寡头时期内争。', 'D5', 'Grade kept on Administration and Law; democracy itself earns nothing.', '依行政与法令维持；民主制本身不计分。')
s('P02122-06', 'B', 'Land for 60,000 settlers revived the Sicilian towns after decades of war.',
  '授田六万移民，复兴久经战乱之西西里城镇。', 'D8', 'Grade kept on the livelihood fact (resettlement and land).', '依生计事实（移民授田）维持。')
g('P02114-01', '+ 0 0 + +', 'B', 'Order: no recorded civil strife; succession: annual strategoi elected by rule; integration: communities from Delphi to Thermopylae joined by sympoliteia.',
  '秩序：未见内乱；更替：每年依制选将军；整合：自德尔斐至温泉关诸邦以共同公民权并入。', 'D5', 'Grade kept on Order, Succession and Integration.', '依秩序、更替与整合维持。')
g('P02122-07', '0 0 0 0 0', 'C', 'All five tests ordinary: Agathocles held Syracuse through war with Carthage and the exiles; no successor named (289).',
  '五项皆一般：阿加托克利斯历与迦太基及流亡者之战据守叙拉古；未立继承人（前289年）。', 'D4', 'personal rule is a form, not a test; all tests ordinary.', '个人统治属形式而非检验；五项皆一般。')
g('P02110-01', '0 0 0 0 -', 'C', 'Integration weak: Asia lost after Ipsus (301); Demetrius a king without a land until 294.',
  '整合弱：伊普苏斯之战（前301年）后失亚洲；德米特里至前294年为无地之王。', 'D4', 'personal rule is a form, not a test.', '个人统治属形式而非检验。')
g('P02111-01', '0 + 0 - 0', 'C', 'Administration: regular heavy taxes, Lysimachia founded; succession weak: the heir Agathocles killed (283), cities defected.',
  '行政：常赋虽重而有序，建吕西马基亚；更替弱：杀太子阿加托克利斯（前283年），诸城叛离。', 'D4', 'all within C on the tests; purges count only through Succession.', '依检验在C之内；清洗仅经更替计入。')
g('P00095-08', '0 + + 0 0', 'B', 'Administration and law: Zhao She collected tax even from Lord Pingyuan\'s household; the Shaqiu crisis (295) settled.',
  '行政与法令：赵奢收租不避平原君家；沙丘之乱（前295年）平息。', 'D6',
  'the Shaqiu crisis was settled without breaking the state (ordinary, G8.1); Order not weak.', '沙丘之乱平息而国未裂（一般，G8.1）；秩序不弱。')
g('P02122-08', '- 0 0 - -', 'D', 'Order and succession weak: rival tyrants held Ortygia and the city; integration weak: the Mamertines seized Messana.',
  '秩序与更替弱：对立僭主分据奥提伽与城区；整合弱：马麦丁人夺墨西拿。', 'D3', *K)
g('P02112-03', '0 0 0 0 0', 'C', 'All five tests ordinary: Pyrrhus held Epirus and half of Macedon until Lysimachus drove him out (284).',
  '五项皆一般：皮洛士据伊庇鲁斯与马其顿之半，至前284年为吕西马库斯所逐。', 'D4', 'personal rule is a form, not a test.', '个人统治属形式而非检验。')
g('P02112-04', '0 0 0 0 -', 'C', 'Order at home ordinary under regents; integration weak: the Sicilian cities turned against Pyrrhus\' demands.',
  '本土秩序一般，由摄政治理；整合弱：西西里诸城不堪皮洛士苛索而反。', 'D4', 'an absent king is a fact, not a test.', '国王在外属事实而非检验。')
g('P02126-03', '0 0 - - 0', 'C', 'Law and succession weak: Pyrrhus\' garrison overrode the city\'s laws and offices; order held until Milo surrendered the citadel (272).',
  '法令与更替弱：皮洛士驻军凌驾城邦法律与官职；至米洛献城（前272年）秩序尚存。', 'D1',
  'a foreign garrison is not civil war; total -2 but Order not weak: C (G8.3).', '外国驻军并非内战；合计-2而秩序不弱，评C（G8.3）。')
g('P02112-05', '0 0 0 0 0', 'C', 'All five tests ordinary: two years\' second kingship in Macedon; no revolt recorded at home.',
  '五项皆一般：再领马其顿两年；本土无叛乱记录。', 'D4', 'personal rule is a form, not a test.', '个人统治属形式而非检验。')
g('P00095-09', '0 - 0 0 0', 'C', 'Administration weak: a court in exile at Dai; order held in Dai beside Yan until Qin\'s conquest (222).',
  '行政弱：代地流亡朝廷；与燕为伍，代地秩序维持至秦灭（前222年）。', 'D1',
  'a rump court holding its remnant in peace is C; foreign conquest is not internal disorder.', '残余朝廷安守余地者评C；外敌征服并非内乱。')
g('P00058-13', '0 + 0 0 0', 'C', 'Administration: land redistributed into lots, perioeci enfranchised, army reformed; a short phase ended at Sellasia (222).',
  '行政：重分份地，授庇里阿西人公民权，改革军队；短阶段止于塞拉西亚（前222年）。', 'D4', 'autocracy is a form, not a test; total +1.', '专制属形式而非检验；合计+1。')
s('P00060-03', 'C', 'Forced labour on walls, roads and tombs counts against B and A (G9.1); no mass-death share recorded.',
  '长城、驰道、陵墓之强迫劳役减B、A（G9.1）；无大规模死亡比例记录。', 'D8', *R_BOND)
g('P00058-15', '0 0 - 0 0', 'C', 'Law weak: Nabis confiscated and exiled the wealthy; order held at home; he freed helots and walled Sparta.',
  '法令弱：纳比斯籍没并放逐富人；本国秩序维持；解放黑劳士并筑城墙。', 'D4',
  'violence against the rich counts only through Law; Order not weak, so not D.', '对富人之暴力仅经法令计入；秩序不弱，不评D。')
g('P00060-12', '- - - - -', 'D', 'Order and integration weak: Chen Sheng\'s rising and the six states\' revival; succession weak: Zhao Gao forced the emperor\'s suicide (207).',
  '秩序与整合弱：陈胜起义，六国复起；更替弱：赵高逼二世自尽（前207年）。', 'D3', *K)
g('P00124-04', '0 + + 0 0', 'B', 'Administration: commanderies and registers under Xiao He; law: the Ernian statutes (186 BCE); order ordinary: the kings\' revolts suppressed.',
  '行政：萧何主郡县与户籍；法令：《二年律令》（前186年）；秩序一般：异姓王叛乱被平。', 'D7', *K)
g('P00117-04', '0 0 0 0 0', 'C', 'Limited evidence; the Dardani without recorded kings; no disorder recorded (G5).',
  '证据有限；达尔达尼亚人无王名记录；未见失序（G5）。', 'D2', *R_LIM)
g('P00103-09', '- 0 0 - 0', 'D', 'Order and succession weak: two kings at once, Pontus and Bithynia installing rivals; six years read on what they show.',
  '秩序与更替弱：二王并立，本都与比提尼亚各立其君；六年短阶段就所见判断。', 'D3', *K)
g('P00120-08', '0 - 0 0 -', 'C', 'Integration weak: tribes defected to Han and the Xianbei; administration weak for the steppe; no civil war inside the remnant.',
  '整合弱：诸部降汉或投鲜卑；行政于草原亦弱；残余部众无内战。', 'D1',
  'defections are Integration weak; total -2 but Order not weak: C (G8.3).', '部众叛离为整合弱；合计-2而秩序不弱，评C（G8.3）。')
g('P01452-01', '- - 0 0 -', 'D', 'Order weak: famine in Huainan, bandit captains refused him; officers deserted; integration weak: allies broke away.',
  '秩序弱：淮南饥荒，盗帅拒之；将吏离散；整合弱：盟友离叛。', 'D3', *K)
g('P01477-01', '0 0 0 0 0', 'C', 'Limited evidence; an oasis kingdom under the Long kings; the Jin shu notes guards without ranks, no disorder (G5).',
  '证据有限；龙氏治下绿洲王国；《晋书》言卫士无等级，未见失序（G5）。', 'D2', *R_LIM)
g('P02002-05', '0 0 0 0 0', 'C', 'Limited evidence; kings possibly outside the dynasty; coinage continued through the Gothic raids (G5).',
  '证据有限；诸王或非王族；哥特劫掠期间铸币不辍（G5）。', 'D2', *R_LIM)
s('P00157-03', 'C', 'Heavy levies for the move to Wuchang; no famine or mass-death share recorded.',
  '迁都武昌，赋役沉重；无饥荒或大规模死亡比例记录。', 'D8', *R_REPR)
g('P00161-03', '- - 0 - -', 'D', 'Order and integration weak: the Five Barbarians\' risings; Luoyang sacked (311), the emperor captured; Chang\'an fell (316).',
  '秩序与整合弱：五胡起兵；洛阳陷落（311年），皇帝被俘；长安陷落（316年）。', 'D3', *K)
g('P00172-03', '0 0 - - 0', 'C', 'Order held across North China; law weak: arbitrary executions; succession weak: princes Shi Xuan and Shi Tao killed (348).',
  '秩序维持于华北；法令弱：滥杀；更替弱：石宣、石韬相残（348年）。', 'D3',
  'tyranny counts through Law and Succession; Order not weak, so C, not D (G8.3).', '暴政经法令与更替计入；秩序不弱，评C而非D（G8.3）。')
g('P01477-02', '0 0 - 0 0', 'C', 'Law weak: the Wei shu calls it a state "without laws"; a tributary of Former Liang and Former Qin; no civil war recorded.',
  '法令弱：《魏书》称其"无纲维"；先后臣属前凉、前秦；无内战记录。', 'D1', *R_TRIB)
g('P01450-03', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P00179-01', '- - 0 0 -', 'D', 'Order weak: war with the Shi remnants, massacres of the Jie, famine; integration weak: Xiangguo held by rivals.',
  '秩序弱：与石氏残部交战，屠杀羯人，饥荒；整合弱：襄国为对手所据。', 'D3', *K)
g('P00186-04', '- 0 - - 0', 'D', 'Order and succession weak: Murong Bao (398), Murong Sheng (401) and Murong Xi (407) killed in coups; law weak: Murong Xi\'s terror.',
  '秩序与更替弱：慕容宝、慕容盛、慕容熙相继死于政变（398—407年）；法令弱：熙之暴虐。', 'D3', *K)
g('P00215-09', '0 0 0 0 0', 'C', *LIM, 'D2', *R_LIM)
g('P00204-02', '0 0 0 - 0', 'C', 'Succession weak: rival kings after 456 until Remismund reunited the Suebi; then limited evidence for a century.',
  '更替弱：456年后诸王并立，至雷米斯蒙德重归统一；其后百年证据有限。', 'D2',
  'rival kings for about a decade, then no records: total -1, C (G5, G8.3).', '约十年诸王并立，其后无记录：合计-1，评C（G5、G8.3）。')
g('P00208-04', '- 0 - - 0', 'D', 'Order weak: revolts of Gui Yang (474) and Shen Youzhi (477); succession weak: Liu Yu killed (477); law weak: princes purged.',
  '秩序弱：桂阳王（474年）、沈攸之（477年）起兵；更替弱：刘昱被杀（477年）；法令弱：屠戮宗室。', 'D3', *K)
g('P00191-05', '0 0 0 0 0', 'C', 'All five tests ordinary: Nepos held Dalmatia from Salona; his claim to Italy was on paper only.',
  '五项皆一般：尼波斯据萨罗纳治达尔马提亚；对意大利之主张仅属名义。', 'D1',
  'a paper claim is not territory (G8.1); Dalmatia was held in order.', '名义主张不计领土（G8.1）；达尔马提亚秩序维持。')
g('P00223-01', '0 0 0 0 0', 'C', *LIM, 'D2', *R_LIM)
g('P00224-02', '- 0 - - 0', 'D', 'Order weak: revolts of Chen Xianda (499) and Cui Huijing (500), Xiao Yan\'s siege of Jiankang; law and succession weak: purges.',
  '秩序弱：陈显达（499年）、崔慧景（500年）起兵，萧衍围建康；法令与更替弱：屠戮。', 'D3', *K)
s('P00224-02', 'C', 'Civil war and the siege of Jiankang (501); no famine or mass-death share recorded.',
  '内战及建康之围（501年）；无饥荒或大规模死亡比例记录。', 'D8', *R_REPR)
g('P00176-09', '0 + + + +', 'A', 'Law: the Corpus Juris Civilis; administration: prefectures and fiscal reform; succession orderly (518, 527); order ordinary: the Nika riots (532).',
  '法令：《民法大全》；行政：大区与财政改革；更替有序（518、527年）；秩序一般：尼卡暴动。', 'D6',
  'the Nika riots make Order ordinary, not weak; four strong and none weak keep A.', '尼卡暴动使秩序为一般而非弱；四强无弱，维持A。')
g('P00238-01', '0 0 + 0 -', 'C', 'Law: the Linzhi code (541); integration weak: Hou Jing defected with Henan (547); Gao Huan ruled through a puppet emperor.',
  '法令：《麟趾格》（541年）；整合弱：侯景以河南叛（547年）；高欢挟傀儡皇帝执政。', 'D4', 'military rule is a form, not a test; total 0.', '军人执政属形式而非检验；合计0。')
for sid in ('P02074-01', 'P02075-01', 'P00242-01', 'P00214-01', 'P02072-01'):
    g(sid, '0 0 0 0 0', 'C', *LIM, 'D2', *R_LIM)
g('P01478-01', '0 - - 0 0', 'C', 'Administration and law weak: "no order in the state" (Sui shu); kings set up by Tang and the Turks from outside.',
  '行政与法令弱："国无纲维"（《隋书》）；国王由唐与突厥自外扶立。', 'D1',
  'outside installation is tributary status, not civil war; total -2 but Order not weak: C.', '外力扶立属附庸而非内战；合计-2而秩序不弱，评C。')
g('P00176-10', '0 + 0 - -', 'C', 'Administration: Maurice\'s exarchates; succession weak: Phocas\' coup (602); integration weak: Avars and Slavs in the Balkans.',
  '行政：莫里斯设总督区；更替弱：福卡斯政变（602年）；整合弱：阿瓦尔人与斯拉夫人入据巴尔干。', 'D7', *K)
g('P00254-02', '0 0 0 0 0', 'C', 'All five tests ordinary: Huainan won (573) and lost (579); Chen Shuling\'s attack (582) settled; Sui conquest external.',
  '五项皆一般：得淮南（573年）复失（579年）；陈叔陵之变（582年）平息；隋灭陈属外敌。', 'D1',
  'neglect of government is a fact, not disorder; D needs Order weak (G8.3).', '怠政属事实而非失序；评D须秩序为弱（G8.3）。')
g('P00253-02', '0 + + 0 0', 'B', 'Administration: fubing militia, Northern Qi absorbed (577); law: the Zhou code; order ordinary: Yuchi Jiong\'s revolt (580) crushed.',
  '行政：府兵，并北齐（577年）；法令：周律；秩序一般：尉迟迥之乱（580年）被平。', 'D7', *K)
g('P00207-09', '0 0 + - +', 'C', 'Law: councils of Toledo; integration: the last Byzantines expelled (625); succession weak: kings deposed in 603, 610, 631 and 642.',
  '法令：托莱多会议；整合：逐尽拜占庭人（625年）；更替弱：603、610、631、642年废王。', 'D5',
  'four depositions make Succession weak; total +1; royal election is a form.', '四次废立，更替为弱；合计+1；推举王位属形式。')
g('P00209-04', '0 0 0 0 0', 'C', *LIM, 'D2', *R_LIM)
g('P01487-01', '0 0 0 - 0', 'C', 'Succession weak: Xiao Xian killed his chief generals and lost their troops; the middle Yangtze held until Tang (621).',
  '更替弱：萧铣诛杀大将，失其部众；长江中游据守至唐（621年）。', 'D4', 'purges count through Succession; total -1.', '清洗经更替计入；合计-1。')
s('P01483-01', 'D', 'Tang siege famine at Luoyang (620–621): people sifted dirt for food; most households perished.',
  '唐围洛阳（620—621年）致饥：民掘土觅食，户口十亡八九。', 'D8',
  'D kept on mass deaths, not on the punishments (G9.2): the siege famine emptied Luoyang (enwiki "Battle of Hulao").',
  '因大规模死亡维持D，而非因刑罚（G9.2）：围城饥荒致洛阳空虚（enwiki "Battle of Hulao"）。')
g('P01493-01', '0 0 0 0 0', 'C', 'All five tests ordinary: Xu Yuanlang ruled through local strongmen for two years before Tang retook Shandong.',
  '五项皆一般：徐圆朗凭地方豪强统治两年，后唐复山东。', 'D4', 'rule through strongmen is a form, not a test.', '凭豪强统治属形式而非检验。')
g('P00272-01', '0 0 0 0 0', 'C', 'All five tests ordinary: Samo held the Slav tribes together for 35 years and beat the Franks at Wogastisburg (631).',
  '五项皆一般：萨摩凝聚斯拉夫诸部三十五年，631年败法兰克人于沃加斯提斯堡。', 'D1',
  'a personal union of tribes is a form; no disorder recorded, so not D.', '部落个人联合属形式；未见失序，不评D。')
g('P00274-01', '0 0 0 0 0', 'C', *LIM, 'D2', *R_LIM)
g('P00215-11', '0 0 0 0 0', 'C', *LIM, 'D2', *R_LIM)
g('P00164-07', '- 0 0 0 -', 'D', 'Order weak: the pro-Tibetan chancellor\'s coup (641) put down by Tang troops; integration weak: chiefs defected to Tibet before 663.',
  '秩序弱：亲吐蕃宰相政变（641年）赖唐军平定；整合弱：663年前诸部投吐蕃。', 'D3', *K)
g('P00141-10', '+ 0 0 - -', 'C', 'Order held against Tang (645, 661); succession and integration weak: his sons\' feud (666) sent Namsaeng to Tang and twelve forts to Silla.',
  '秩序：抵御唐军（645、661年）；更替与整合弱：诸子相争（666年），男生投唐，十二城归新罗。', 'D7',
  'the 666 feud split the state: Succession and Integration weak, total -1; dictatorship is a form.', '666年诸子相争致国裂：更替与整合为弱，合计-1；独裁属形式。')
s('P00266-02', 'B', 'Registered households grew from 3.8 to over 6 million; ever-normal granaries and relief.',
  '著籍户由三百八十万增至六百余万；常平仓与赈济。', 'D8', 'Grade kept on the livelihood facts; court purges are not graded (G9).', '依生计事实维持；宫廷清洗不计（G9）。')
g('P02075-02', '0 0 0 0 0', 'C', *LIM, 'D2', *R_LIM)
s('P00207-11', 'C', 'Enslavement of the Jews (694) counts against B and A (G9.1); famine and plague recorded without a share.',
  '694年奴役犹太人减B、A（G9.1）；饥荒与瘟疫有记而无比例。', 'D8', *R_BOND)
g('P00236-06', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P02075-03', '0 0 0 0 0', 'C', *LIM, 'D2', *R_LIM)
g('P00209-05', '0 0 0 0 0', 'C', 'Limited evidence; the Pillar of Eliseg records land recovered from the English; no disorder recorded (G5).',
  '证据有限；埃利塞格石柱记从英格兰人手中收复土地；未见失序（G5）。', 'D2', *R_LIM)
g('P00258-03', '- 0 0 - 0', 'D', 'Order and succession weak: Transamund II rebelled, was deposed (739), killed Hilderic (740) and was deposed again (742).',
  '秩序与更替弱：特拉萨蒙德二世叛乱被废（739年），杀希尔德里克（740年），再遭废黜（742年）。', 'D3', *K)
g('P00214-06', '0 0 0 0 0', 'C', 'Limited evidence; joint kings known from charters; no disorder recorded (G5).',
  '证据有限；共治诸王见于特许状；未见失序（G5）。', 'D2', *R_LIM)
g('P02073-01', '0 0 0 0 0', 'C', *LIM, 'D2', *R_LIM)
g('P02237-01', '0 0 0 - 0', 'C', 'Order held against Berber revolts until 755; succession weak: Abd al-Rahman killed by his brothers (755), the heirs fought on.',
  '秩序：至755年平定柏柏尔叛乱；更替弱：阿卜杜·拉赫曼为兄弟所杀（755年），诸子续战。', 'D4', 'a family autocracy is a form; total -1.', '家族专制属形式；合计-1。')
g('P00312-04', '+ 0 0 0 0', 'C', 'Order: Gopala ended the anarchy (matsyanyaya); other tests ordinary on scant evidence; election by chiefs earns nothing.',
  '秩序：瞿波罗终结"鱼的法则"之乱；他项证据稀少，皆为一般；诸首领推举不计分。', 'D6',
  'only Order strong: total +1; election is a form.', '仅秩序为强：合计+1；推举属形式。')
g('P00271-06', '0 0 - - 0', 'C', 'Succession weak: struggles among Lalitaditya\'s sons; law weak: Jayapida\'s exactions in his last decade.',
  '更替弱：拉利塔迪蒂亚诸子相争；法令弱：贾亚皮达晚年苛敛。', 'D7', *K)
g('P02079-02', '0 0 0 + 0', 'C', 'Succession: the kingship of Tara alternated with Clann Cholmáin by rule; order ordinary: Viking wars.',
  '更替：塔拉王位依例与科尔曼氏轮替；秩序一般：维京战争。', 'D5', 'only Succession strong: total +1; alternation is a rule, not a capacity.', '仅更替为强：合计+1；轮替为规则而非能力。')
g('P01899-01', '+ 0 + + 0', 'B', 'Order: sixty years of peace; law: qadis and the Ibadi ulama; succession: imams chosen by rule.',
  '秩序：六十年安定；法令：卡迪与伊巴德派学者；更替：伊玛目依制推选。', 'D5', 'Grade kept on Order, Law and Succession; the elective form earns nothing.', '依秩序、法令与更替维持；推选形式不计分。')
g('P00225-09', '0 + + - +', 'B', 'Administration and law: counts, missi dominici, capitularies; integration: Ebro to Elbe held; succession weak: Louis deposed (833), war 840–843.',
  '行政与法令：伯爵、钦差、法令集；整合：埃布罗河至易北河；更替弱：路易被废，840—843年内战。', 'D6',
  'the revolts and the war of 840-843 read as Succession weak, Order ordinary (as the Abbasid anchor); +2 keeps B.',
  '叛乱与840—843年内战读作更替弱、秩序一般（同阿拔斯锚点）；+2维持B。')
s('P02131-01', 'C', 'Slave raids fell on lands abroad (Military); Christian subjects not shown in famine or bondage shares.',
  '劫掠奴隶在境外（计入军事）；基督徒臣民无饥荒或人身依附比例记录。', 'D8', *R_BOND)
s('P02133-01', 'C', 'Slave raids fell on lands abroad (Military); no famine or mass-death share in Bari.',
  '劫掠奴隶在境外（计入军事）；巴里无饥荒或大规模死亡比例记录。', 'D8', *R_BOND)
g('P00209-06', '0 0 0 0 0', 'C', 'All five tests ordinary: Powys held peacefully with Gwynedd by Rhodri Mawr and his kin.',
  '五项皆一般：罗德里大王及其族人和平兼领波伊斯与圭内斯。', 'D1', 'a personal union is not disorder; D needs Order weak (G8.3).', '个人联合并非失序；评D须秩序为弱（G8.3）。')
g('P00350-01', '0 + 0 0 0', 'C', 'Administration: a treasury paying the army at regular reviews; Sistan to Fars conquered; other tests ordinary.',
  '行政：国库按期校阅发饷；征服自锡斯坦至法尔斯；他项一般。', 'D4', 'a soldier-founder\'s rule is a form; total +1.', '武人开国属形式；合计+1。')
g('P00366-06', '- 0 0 - 0', 'D', 'Order and succession weak: four takeovers by force in twenty-two years.',
  '秩序与更替弱：二十二年间四次武力夺权。', 'D3', *K)
s('P02131-02', 'C', 'Slave trade from the Aegean raids fell on lands abroad (Military); no famine or bondage share in Crete.',
  '爱琴海劫掠之奴隶贸易在境外（计入军事）；克里特无饥荒或人身依附比例。', 'D8', *R_BOND)
s('P00379-04', 'C', 'Tattooed conscripts and constant war against Qin Zongquan; no famine or mass-death share recorded in Xuanwu.',
  '黥面士卒，与秦宗权连年交战；宣武境内无饥荒或大规模死亡比例记录。', 'D8', *R_REPR)
g('P01507-01', '- - - 0 -', 'D', 'Administration weak: revenue by plunder; order and integration weak: his armies ravaged his own Henan lands.',
  '行政弱：以劫掠为财；秩序与整合弱：其军蹂躏所据河南之地。', 'D3', *K)
g('P00327-09', '0 + 0 - 0', 'C', 'Administration: royal officials and temple estates; succession weak: the Koh Ker court (928–944) and the war of 1002–1006.',
  '行政：王室官吏与寺院庄园；更替弱：贡开朝廷（928—944年）与1002—1006年内战。', 'D6',
  'contested successions make Succession weak; total 0, so C.', '王位争夺，更替为弱；合计0，评C。')
g('P00139-10', '- - 0 0 -', 'D', 'Order and integration weak: peasant risings (889) and the states of Gyeon Hwon and Gung Ye; the king held only the capital region.',
  '秩序与整合弱：889年农民起义，甄萱、弓裔立国；王权仅及京畿。', 'D3', *K)
g('P01508-01', '- - - 0 0', 'D', 'Law and administration weak: lawsuits and offices settled by dice; order weak: war with Qian Liu until the fall (896).',
  '法令与行政弱：诉讼与授官掷骰决之；秩序弱：与钱镠交战至覆亡（896年）。', 'D3', *K)
s('P01508-01', 'C', 'Clan executions at Yuezhou; no famine or mass-death share recorded for the territory.',
  '越州族诛；境内无饥荒或大规模死亡比例记录。', 'D8', *R_REPR)
g('P00366-01', '- 0 - - 0', 'D', 'Order and succession weak: Liu Shouguang imprisoned his father (907) and fought his brother; law weak: rule by terror.',
  '秩序与更替弱：刘守光囚父（907年），与兄交战；法令弱：恐怖统治。', 'D3', *K)
g('P00375-03', '0 + - 0 0', 'C', 'Administration: Gwangpyeongseong and nineteen offices; law weak: Gung Ye\'s purges, his queen and sons killed (915); order held.',
  '行政：设广评省等十九官署；法令弱：弓裔滥杀，杀王后与二子（915年）；秩序维持。', 'D3',
  'terror counts through Law; Order not weak, so C, not D (G8.3).', '恐怖经法令计入；秩序不弱，评C而非D（G8.3）。')
s('P00375-03', 'C', 'Heavy levies and terror at court; no famine or mass-death share recorded.',
  '赋役沉重，宫廷恐怖；无饥荒或大规模死亡比例记录。', 'D8', *R_REPR)
g('P00342-05', '+ + 0 0 0', 'B', 'Administration: Uttaramerur inscriptions set written rules for village assemblies; order: no internal war before Takkolam (949).',
  '行政：乌塔拉梅鲁尔铭文为村社议会定成文规则；秩序：塔科拉姆之战（949年）前无内战。', 'D5',
  'Grade kept on Order and Administration (local rules reaching the village); elections themselves earn nothing.', '依秩序与行政（规则及于村社）维持；选举本身不计分。')
g('P01510-01', '0 0 - 0 0', 'C', 'Law weak: officers purged on a sorcerer\'s word; order held in Yiwu for twenty years.',
  '法令弱：听巫者之言诛戮将校；义武秩序维持二十年。', 'D3', 'purges count through Law; Order not weak, so not D.', '清洗经法令计入；秩序不弱，不评D。')
for sid in ('P01514-01', 'P01515-01', 'P01516-01', 'P01517-01'):
    g(sid, '0 0 0 0 0', 'C', 'Limited evidence; a prefecture held by one commander; no revolt or succession test recorded (G5).',
      '证据有限；一将据一州；未见叛乱或继承之检验（G5）。', 'D4', 'rule through personal networks is a form, not a test.', '凭个人网络统治属形式而非检验。')
g('P00395-04', '+ 0 0 0 0', 'C', 'Order: Hedong held and Hebei won after Luzhou (908); the Hebei governors kept their circuits; other tests ordinary.',
  '秩序：潞州之战（908年）后据河东、取河北；河北节度使各守其镇；他项一般。', 'D4', 'military rule is a form; total +1.', '军人统治属形式；合计+1。')
g('P00387-01', '0 0 0 0 0', 'C', 'All five tests ordinary: Michael held Zachlumia for twenty-five years between Bulgaria and Byzantium.',
  '五项皆一般：米哈伊尔处保加利亚与拜占庭之间治扎胡姆列二十五年。', 'D4', 'personal rule is a form, not a test.', '个人统治属形式而非检验。')
g('P00139-11', '- - 0 0 -', 'D', 'Order and integration weak: Later Baekje and Goryeo held most of the land; Gyeongju sacked and the king killed (927).',
  '秩序与整合弱：后百济与高丽据有大部；庆州遭洗劫，国王被杀（927年）。', 'D3', *K)
g('P01903-03', '- 0 0 - 0', 'D', 'Order and succession weak: Daylamite commanders made and unmade the Alid rulers.',
  '秩序与更替弱：代拉姆将领废立阿里派统治者。', 'D3', *K)
g('P00324-06', '- 0 0 0 -', 'D', 'Order and integration weak: Fez lost to the Miknasa; al-Hajjam\'s restoration (925–927) failed; the emirs held only the Rif.',
  '秩序与整合弱：非斯失于米克纳萨；哈贾姆复国（925—927年）失败；仅据里夫。', 'D3', *K)
g('P01510-02', '0 0 - 0 0', 'C', 'Law weak: "killings every day" in the siege of 928–929; order held for most of the phase as a Later Tang vassal.',
  '法令弱：928—929年围城中"日有杀戮"；阶段大部为后唐附庸，秩序维持。', 'D3', 'one year of siege terror counts through Law; Order not weak.', '一年围城之恐怖经法令计入；秩序不弱。')
g('P00139-12', '- - 0 0 -', 'D', 'Institutions in name only: a king installed by Gyeon Hwon ruling the capital alone until he surrendered to Goryeo (935).',
  '机构名存实亡：甄萱所立之王仅治京城，至935年降高丽。', 'D3', *K)
g('P00322-03', '0 0 0 0 0', 'C', 'All five tests ordinary: Časlav restored Serbia and held the župans for three decades.',
  '五项皆一般：查斯拉夫复兴塞尔维亚，统辖诸茹潘三十年。', 'D4', 'personal rule is a form, not a test.', '个人统治属形式而非检验。')
g('P00399-01', '0 0 - 0 0', 'C', 'Law weak: Yang Ganzhen\'s harsh rule; order held until Duan Siping\'s rising ended the phase (937).',
  '法令弱：杨干贞苛政；段思平起兵（937年）前秩序维持。', 'D3', 'harsh rule counts through Law; the rising is the phase boundary (G8.1).', '苛政经法令计入；起兵为阶段边界（G8.1）。')
g('P00402-01', '0 0 0 0 0', 'C', 'All five tests ordinary: Mardavij conquered Jibal and held it; his murder (935) ends the phase.',
  '五项皆一般：马尔达维吉征服吉巴勒并据守；其遇刺（935年）为阶段终点。', 'D3', 'his murder is the phase boundary (G8.1); D needs Order weak.', '遇刺为阶段边界（G8.1）；评D须秩序为弱。')
g('P00404-05', '0 - 0 0 -', 'C', 'Administration and integration weak: counts and bishops ruled, Rudolph III gave counties away; no civil war recorded.',
  '行政与整合弱：伯爵与主教自治，鲁道夫三世以伯爵领相赠；无内战记录。', 'D1',
  'feudal fragmentation is Integration weak; total -2 but Order not weak: C (G8.3).', '封建分立为整合弱；合计-2而秩序不弱，评C（G8.3）。')
g('P00209-07', '- 0 0 - 0', 'D', 'Order and succession weak: Powys passed by force among outside kings of Gwynedd and Deheubarth.',
  '秩序与更替弱：波伊斯在圭内斯、德赫巴斯外来诸王间以武力易手。', 'D3', *K)
g('P00215-03', '- 0 0 - 0', 'D', 'Order and succession weak: the throne seized repeatedly by outsiders (942–1081).',
  '秩序与更替弱：王位屡为外人夺取（942—1081年）。', 'D3', *K)
g('P00391-02', '0 - - - 0', 'C', 'Administration weak: eunuch government; law weak: cruel punishments; succession weak: Liu Sheng killed Liu Bin and his brothers.',
  '行政弱：宦官执政；法令弱：酷刑；更替弱：刘晟弑刘玢并诛诸弟。', 'D3', 'total -3 but Order not weak: C by G8.3.', '合计-3而秩序不弱：依G8.3评C。')
s('P00391-02', 'C', 'Heavy taxes and forced pearl-diving; no famine or mass-death share recorded.',
  '赋税繁重，强迫采珠；无饥荒或大规模死亡比例记录。', 'D8', *R_REPR)
s('P00414-01', 'C', 'Execution for petty theft under Su Fengji; no famine or mass-death share recorded.',
  '苏逢吉治下小窃处死；无饥荒或大规模死亡比例记录。', 'D8', *R_REPR)
g('P01426-03', '- 0 0 - 0', 'D', 'Order and succession weak: Eric expelled (948) and returned (952), Olaf between; kings changed by force every few years.',
  '秩序与更替弱：埃里克被逐（948年）又复归（952年），奥拉夫居间；数年一易其主。', 'D3', *K)
g('P01533-02', '0 - 0 0 0', 'C', 'Administration weak: tribal chiefs with little regular administration; a court governor driven out; no civil war recorded.',
  '行政弱：部落首领，常规行政薄弱；朝廷所遣知州被逐；无内战记录。', 'D1', 'tribal politics read as the steppe anchor (Rouran C); Order not weak.', '部落政治参照草原锚点（柔然C）；秩序不弱。')
g('P00367-02', '0 0 0 0 +', 'C', 'Integration: Géza crushed rival chiefs and built a princely domain; other tests ordinary; Koppány\'s revolt (997) put down.',
  '整合：盖萨击败诸首领，建立大公领地；他项一般；科帕尼之乱（997年）被平。', 'D6', 'only Integration strong: total +1.', '仅整合为强：合计+1。')
g('P00317-09', '- 0 0 - 0', 'D', 'Order and succession weak: popes made and unmade by Roman houses; three rival popes deposed at Sutri (1046).',
  '秩序与更替弱：罗马豪族废立教宗；苏特里会议（1046年）废三位对立教宗。', 'D3', *K)
g('P00383-05', '0 0 0 0 0', 'C', 'All five tests ordinary: the kingdom shared among three brothers by agreement; no civil war recorded.',
  '五项皆一般：三兄弟依约分治；无内战记录。', 'D1', 'a shared kingship is a rule, not disorder.', '分治为规则而非失序。')
g('P00293-08', '0 0 0 0 0', 'C', 'All five tests ordinary: the Cometopuli held western Bulgaria against Byzantium.',
  '五项皆一般：科梅托普利兄弟据保加利亚西部抗拜占庭。', 'D4', 'military rule is a form, not a test.', '军人统治属形式而非检验。')
g('P01518-02', '0 0 0 0 0', 'C', 'Limited evidence; a change of house (976) and weak princes after 989; no civil war recorded (G5).',
  '证据有限；976年易姓，989年后诸王孱弱；无内战记录（G5）。', 'D2', *R_LIM)
g('P00346-05', '- 0 0 - 0', 'D', 'Order and succession weak: Manso of Amalfi seized Salerno (981) and was expelled by the citizens (983).',
  '秩序与更替弱：阿马尔菲之曼索夺萨莱诺（981年），复为市民所逐（983年）。', 'D3', *K)
g('P00339-10', '0 - 0 + -', 'C', 'Succession: heirs crowned in their fathers\' lifetimes, unbroken; administration and integration weak: the great fiefs ruled themselves.',
  '更替：太子生前加冕，传承不断；行政与整合弱：诸大封邑自治。', 'D1',
  'weak kingship is Integration weak, not disorder; total -1.', '王权衰弱为整合弱而非失序；合计-1。')
g('P00364-04', '0 0 0 0 0', 'C', *LIM, 'D2', *R_LIM)
g('P00293-09', '0 0 0 - 0', 'C', 'Succession weak: Gavril Radomir killed by Ivan Vladislav (1015); order held through the Byzantine war until 1018.',
  '更替弱：伊万·弗拉迪斯拉夫杀加夫里尔·拉多米尔（1015年）；拜占庭战争中秩序维持至1018年。', 'D7', *K)
g('P00394-06', '- 0 0 - 0', 'D', 'Order and succession weak: the throne seized repeatedly by outsiders (999–1063).',
  '秩序与更替弱：王位屡为外人夺取（999—1063年）。', 'D3', *K)
g('P01531-01', '0 0 0 - -', 'C', 'Succession weak: regents Li Lichen and Zongge made and moved the boy tsenpo; integration weak: the people "did not adhere".',
  '更替弱：李立遵、温逋奇挟幼主迁徙；整合弱：部众"不附"。', 'D1', 'regents\' rivalry: total -2 but Order not weak, so C.', '权臣相争：合计-2而秩序不弱，评C。')
g('P00316-05', '- - - - -', 'D', 'Order and succession weak: caliphs made and unmade by armies; Córdoba sacked (1013); integration weak: the taifas broke away.',
  '秩序与更替弱：军队废立哈里发；科尔多瓦遭洗劫（1013年）；整合弱：诸泰法自立。', 'D3', *K)
g('P00436-02', '+ 0 0 0 0', 'C', 'Order: Nasr al-Dawla\'s fifty years without internal war at Mayyafariqin and Amid; other tests ordinary.',
  '秩序：纳斯尔·道拉治迈亚法里斤与阿米德五十年无内战；他项一般。', 'D4', 'personal rule is a form; total +1.', '个人统治属形式；合计+1。')
g('P00359-03', '- 0 0 - -', 'D', 'Order and succession weak: Smbat III and Ashot IV divided the kingdom and fought; Ani willed to Byzantium.',
  '秩序与更替弱：斯姆巴特三世与阿绍特四世分国相争；阿尼遗赠拜占庭。', 'D3', *K)
g('P01521-01', '- - 0 0 -', 'D', 'Order weak: its own garrisons refused it, and an officer opened the gates of Liaoyang within a year.',
  '秩序弱：所属戍军拒附，一年内部将开辽阳城门。', 'D3', *K)
s('P02136-02', 'C', 'Harsh conquest of Calabria; no famine or mass-death share recorded.',
  '征服卡拉布里亚手段严酷；无饥荒或大规模死亡比例记录。', 'D8', *R_REPR)
g('P00214-04', '0 0 0 0 0', 'C', 'All five tests ordinary: a shrinking kingship under Norman pressure; no civil war recorded inside Gwent.',
  '五项皆一般：诺曼人压迫下王权日蹙；格温特境内无内战记录。', 'D1', 'outside pressure is not internal disorder.', '外部压力并非内乱。')
g('P00487-06', '0 + + - +', 'B', 'Administration: Domesday and the Exchequer; law: royal justices in eyre; integration: England and Normandy; succession weak: the Anarchy (1138–1153).',
  '行政：末日审判书、财务署；法令：巡回法官；整合：英格兰与诺曼底；更替弱：无政府时期。', 'D6',
  'the Anarchy read as Succession weak, Order ordinary (as the Abbasid anchor); +2 keeps B.', '无政府时期读作更替弱、秩序一般（同阿拔斯锚点）；+2维持B。')
g('P01945-03', '- - 0 - -', 'D', 'Institutions in name only: no imam for seventy years; sharifian lords held their fortresses under Sulayhid sway.',
  '机构名存实亡：七十年无伊玛目；谢里夫诸领主各据堡垒，受苏莱希压制。', 'D3', *K)
g('P00413-06', '0 0 0 0 0', 'C', 'All five tests ordinary: Vseslav held Polotsk for thirty years against Kiev.',
  '五项皆一般：弗谢斯拉夫据波洛茨克抗基辅三十年。', 'D4', 'personal rule is a form, not a test.', '个人统治属形式而非检验。')
g('P01930-01', '0 0 0 0 0', 'C', 'All five tests ordinary: Philaretos held Cilicia and Melitene against Michael VII and the Seljuks.',
  '五项皆一般：菲拉雷托斯据奇里乞亚与梅利泰内，抗米海尔七世与塞尔柱人。', 'D4', 'a general\'s rule is a form, not a test.', '将军统治属形式而非检验。')
g('P00448-03', '0 0 0 0 0', 'C', 'All five tests ordinary: Abu Bakr ruled Valencia for a decade between Toledo, Zaragoza and Castile.',
  '五项皆一般：阿布·伯克尔处托莱多、萨拉戈萨与卡斯蒂利亚之间治巴伦西亚十年。', 'D1', *R_SMALL)
g('P00469-04', '- 0 0 - -', 'D', 'Order and succession weak: Toledo rose against al-Qadir (1080) and took al-Mutawakkil; he returned only with Castile\'s army.',
  '秩序与更替弱：托莱多起事逐卡迪尔（1080年），迎穆塔瓦基勒；卡迪尔赖卡斯蒂利亚军方得复位。', 'D3', *K)
g('P01931-01', '0 0 0 0 0', 'C', 'All five tests ordinary: Çaka held Smyrna and a fleet until his murder (1092).',
  '五项皆一般：察卡据士麦那并拥舰队，至1092年遇刺。', 'D7', *K)
g('P02151-02', '0 0 0 0 0', 'C', 'All five tests ordinary: regents ruled Lleida for a minor until the Almoravids; no civil war recorded.',
  '五项皆一般：摄政为幼主治莱里达至穆拉比特人至；无内战记录。', 'D1', 'regencies are a fact, not disorder.', '摄政属事实而非失序。')
g('P02079-04', '0 0 0 - 0', 'C', 'Succession weak: Muirchertach Mac Lochlainn killed in revolt (1166) and the Ó Néill contested the kingship; overlordship of the north.',
  '更替弱：米尔赫塔赫·麦克洛赫兰于叛乱中被杀（1166年），奥尼尔氏争夺王位；北方霸主。', 'D5', 'contested kingship makes Succession weak; total -1.', '王位争夺，更替为弱；合计-1。')
g('P01420-02', '0 0 0 - 0', 'C', 'Succession weak: Richard II expelled (1091) and restored by Norman siege (1098); order held thereafter.',
  '更替弱：理查二世被逐（1091年），诺曼人围城复位（1098年）；其后秩序维持。', 'D1', 'one expulsion and restoration: total -1, C.', '一逐一复：合计-1，评C。')
g('P02164-01', '0 0 0 0 0', 'C', 'All five tests ordinary: El Cid and Jimena held Valencia for eight years against the Almoravids.',
  '五项皆一般：熙德与希梅娜据巴伦西亚抗穆拉比特人八年。', 'D4', 'a conqueror\'s rule is a form, not a test.', '征服者统治属形式而非检验。')
g('P01915-02', '- 0 0 - 0', 'D', 'Order and succession weak: fratricide on accession (1113), the regent Lulu killed (1117), Nizaris and militias in Aleppo.',
  '秩序与更替弱：即位杀弟（1113年），摄政卢卢被杀（1117年），阿勒颇有尼查里派与民兵。', 'D3', *K)
g('P00426-04', '0 0 0 0 0', 'C', 'Order ordinary: Fang La\'s rising (1120–1121) crushed; administration working under Cai Jing; the fall of Kaifeng (1127) external.',
  '秩序一般：方腊起事（1120—1121年）被平；蔡京时行政运转；开封陷落（1127年）属外敌。', 'D1',
  'misrule and levies are facts, not disorder; Order not weak, so C.', '弊政与花石纲属事实而非失序；秩序不弱，评C。')
g('P00390-04', '- 0 0 - -', 'D', 'Order and integration weak: the Jurchen rising (1114); succession weak: Yelü Chun\'s rival court at Yanjing (1122).',
  '秩序与整合弱：女真起兵（1114年）；更替弱：耶律淳于燕京另立朝廷（1122年）。', 'D3', *K)
g('P01934-01', '0 0 0 0 0', 'C', 'All five tests ordinary: Balak held Kharput and Aleppo and captured Baldwin II (1123).',
  '五项皆一般：巴拉克据哈尔普特与阿勒颇，俘鲍德温二世（1123年）。', 'D4', 'an emir\'s rule is a form, not a test.', '埃米尔统治属形式而非检验。')
g('P00500-04', '0 0 0 - 0', 'C', 'Succession weak: Alice\'s bids for power (1130, 1132, 1135) against the regents; order held in the principality.',
  '更替弱：艾丽斯屡谋夺权（1130、1132、1135年）；公国秩序维持。', 'D1', 'regencies are not disorder; total -1.', '摄政并非失序；合计-1。')
g('P00460-03', '0 0 0 - 0', 'C', 'Succession weak: viziers poisoned or deposed kings; administration held under the vizier Surur (to 1156).',
  '更替弱：宰相毒杀或废立国王；苏鲁尔为相时（至1156年）行政维持。', 'D1', 'viziers\' regencies: total -1, C.', '宰相摄政：合计-1，评C。')
g('P01420-04', '0 0 0 0 0', 'C', 'All five tests ordinary: a vassal prince who joined the revolt against Roger II and lost his principality (1135).',
  '五项皆一般：附庸之君参与反罗杰二世之乱，失其公国（1135年）。', 'D1', 'war with an overlord is not internal disorder.', '与宗主交战并非内乱。')
g('P00287-09', '0 0 0 0 0', 'C', 'All five tests ordinary: Duke Sergius VII held Naples through Roger II\'s siege; the nobles governed after his death (1137).',
  '五项皆一般：塞尔吉乌斯七世历罗杰二世之围守那不勒斯；其死后（1137年）贵族共治。', 'D1', 'war with an overlord is not internal disorder.', '与宗主交战并非内乱。')
g('P00333-09', '0 0 0 0 0', 'C', 'All five tests ordinary: García Ramírez restored Navarre as Alfonso VII\'s vassal and held it 23 years.',
  '五项皆一般：加西亚·拉米雷斯以阿方索七世附庸身份复国，治二十三年。', 'D1', *R_TRIB)
g('P00336-05', '0 0 0 0 -', 'C', 'Integration weak: separate khans at Khotan; the Kashgar khans tributary to the Qara Khitai.',
  '整合弱：于阗另有可汗；喀什噶尔可汗臣属西辽。', 'D1', *R_TRIB)
g('P00470-04', '0 0 0 - -', 'C', 'Succession weak: Alfonso I\'s will set aside, Navarre separated; integration weak: Zaragoza held by Alfonso VII (1134–1136).',
  '更替弱：阿方索一世遗嘱被弃，纳瓦拉分立；整合弱：萨拉戈萨为阿方索七世所据（1134—1136年）。', 'D1',
  'a succession crisis: total -2 but Order not weak, so C.', '继承危机：合计-2而秩序不弱，评C。')
g('P00507-05', '0 + + - 0', 'C', 'Administration: Tang–Song ministries (1138); law: the Huangtong code (1145); succession weak: Xizong murdered (1149), Hailing killed (1161).',
  '行政：仿唐宋设省部（1138年）；法令：《皇统制》；更替弱：熙宗被弑（1149年），海陵被杀。', 'D4', 'purges count through Succession; total +1.', '清洗经更替计入；合计+1。')
g('P02134-05', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P01420-03', '0 0 0 0 0', 'C', 'All five tests ordinary: Robert II restored by Lothair II\'s army and expelled again by Roger II (1139).',
  '五项皆一般：罗伯特二世赖洛泰尔二世之军复位，1139年再为罗杰二世所逐。', 'D1', 'war with an overlord is not internal disorder.', '与宗主交战并非内乱。')
g('P01532-05', '0 0 0 0 -', 'C', 'Integration weak: Guge and Purang divided, outside rulers in parts; limited evidence otherwise (G5).',
  '整合弱：古格与普兰分立，部分为外人所统；其余证据有限（G5）。', 'D2', *R_LIM)
g('P00490-04', '- 0 0 - -', 'D', 'Order and succession weak: the meliks of Sivas, Malatya and Kayseri fought over the inheritance; integration weak: the realm split.',
  '秩序与更替弱：锡瓦斯、马拉蒂亚、开塞利诸梅利克争夺遗产；整合弱：国土分裂。', 'D3', *K)
g('P00499-04', '0 0 0 0 0', 'C', 'All five tests ordinary: Joscelin II held Turbessel for six years after Edessa fell; Zengid war external.',
  '五项皆一般：埃德萨陷落后约瑟林二世据图尔贝塞尔六年；与赞吉王朝之战属外敌。', 'D1', 'losing land to an enemy is not internal disorder.', '失地于外敌并非内乱。')
g('P02165-01', '- 0 0 - 0', 'D', 'Order and succession weak: soldiers made and unmade rulers at Murcia and Valencia within two years.',
  '秩序与更替弱：两年之内士兵在穆尔西亚与巴伦西亚废立统治者。', 'D3', *K)
g('P00523-05', '- 0 0 - -', 'D', 'Order and succession weak: over twenty changes of prince in 23 years, ended by the sack of Kiev (1169).',
  '秩序与更替弱：二十三年间易主二十余次，以基辅遭洗劫（1169年）告终。', 'D3', *K)
g('P02165-02', '+ 0 0 0 0', 'C', 'Order: Ibn Mardanish held Murcia and Valencia for 25 years against the Almohads; his dinars circulated widely.',
  '秩序：伊本·马尔达尼什据穆尔西亚与巴伦西亚抗穆瓦希德二十五年；其第纳尔流通甚广。', 'D4', 'personal rule is a form; total +1.', '个人统治属形式；合计+1。')
g('P00304-05', '0 + + 0 0', 'B', 'Administration: towns founded with fueros, moneda forera granted (1202); law: the Decreta of 1188 guaranteed due process.',
  '行政：设城授特许状，1202年议定铸币税；法令：1188年《敕令》保障正当程序。', 'D5',
  'Administration and Law strong give B; the Cortes as a form earn nothing, so not A.', '行政与法令为强，评B；议会形式本身不计分，故非A。')
g('P00471-04', '0 0 0 - -', 'C', 'Succession weak: puppet sultans, Tughril III against Qizil Arslan; integration weak: provinces under atabegs; the Eldiguzids governed.',
  '更替弱：傀儡苏丹，图格里勒三世与克孜勒相争；整合弱：诸省归阿塔伯克；伊尔德尼兹家族执政。', 'D3',
  'atabeg rule kept order: total -2 but Order not weak, so C.', '阿塔伯克执政而秩序维持：合计-2而秩序不弱，评C。')
g('P00522-05', '- - 0 - -', 'D', 'Institutions in name only: no khan was chosen; the clans drifted apart under Yesügei.',
  '机构名存实亡：未立可汗；也速该时诸氏族离散。', 'D3', *K)
g('P02051-02', '0 0 0 0 0', 'C', *SMALL, 'D1', *R_SMALL)
g('P01536-02', '- 0 0 - 0', 'D', 'Order and succession weak: Toghrul expelled three times by kinsmen and restored by outside help.',
  '秩序与更替弱：脱斡邻勒三度为族人所逐，借外力复位。', 'D3', *K)
s('P00392-08', 'C', 'Slave and peasant risings (Mangi and Mangsoi, 1176) count against B and A (G9.1); no mass-death share recorded.',
  '奴婢与农民起事（亡伊、亡所伊，1176年）减B、A（G9.1）；无大规模死亡比例记录。', 'D8', *R_BOND)
g('P01376-05', '- 0 0 - -', 'D', 'Order and succession weak: kings driven out by officials and Damara lords; integration weak: a shrinking realm.',
  '秩序与更替弱：国王为大臣与达玛拉领主所逐；整合弱：国土日蹙。', 'D3', *K)
g('P01912-03', '0 0 0 0 -', 'C', 'Integration weak: Damascus and Homs lost to Saladin; regents in Aleppo; Aleppo passed among cousins (1181–1183).',
  '整合弱：大马士革、霍姆斯失于萨拉丁；阿勒颇由摄政主事，后于堂兄弟间转手（1181—1183年）。', 'D1', 'regents and losses to a rival: total -1, C.', '摄政与失地：合计-1，评C。')
g('P00339-12', '+ + + 0 +', 'A', 'Administration: baillis, sénéchaux, a permanent archive and accounts (1202); law: royal justice; integration: Normandy and Anjou held; order at home.',
  '行政：巴伊、塞内夏尔、常设档案与账目（1202年）；法令：王室司法；整合：据诺曼底与安茹；本土安定。', 'D6',
  'conquest is no disorder at home; four strong, none weak keep A.', '征服并非本土失序；四强无弱，维持A。')
g('P01929-02', '- 0 0 - 0', 'D', 'Order and succession weak: mamluk beys succeeded by force (1185–1207).',
  '秩序与更替弱：马穆鲁克诸贝依以武力相继（1185—1207年）。', 'D3', *K)
g('P00483-02', '- 0 0 - 0', 'D', 'Order and succession weak: after Nissanka Malla twelve rulers in nineteen years, set up by generals.',
  '秩序与更替弱：尼散卡·马拉之后十九年十二君，皆由将领拥立。', 'D3', *K)
g('P02087-05', '- 0 0 0 -', 'D', 'Order and integration weak: the count could not hold his vassals; the crusaders took most of the county (1209–1215).',
  '秩序与整合弱：伯爵不能统驭封臣；十字军夺伯爵领大半（1209—1215年）。', 'D3', *K)
g('P00392-09', '0 + 0 0 0', 'C', 'Administration: the Kyojong Dogam and Jeongbang ran government; order ordinary: revolts of 1198 and 1202 put down.',
  '行政：教定都监与政房主政；秩序一般：1198、1202年叛乱被平。', 'D4', 'a hereditary military regime is a form; total +1.', '世袭武人政权属形式；合计+1。')
g('P01390-03', '0 0 0 0 0', 'C', *LIM, 'D2', *R_LIM)
g('P00523-03', '- 0 0 - 0', 'D', 'Order and succession weak: princes installed by outside powers after the sack of 1203, until the Mongol sack (1240).',
  '秩序与更替弱：1203年遭洗劫后诸公由外力扶立，至蒙古洗劫（1240年）。', 'D3', *K)
g('P00553-01', '- 0 0 - -', 'D', 'Order and succession weak: boyars, Hungary and Poland disposed of Halych; rival princes for thirty years.',
  '秩序与更替弱：贵族与匈牙利、波兰左右加利奇；三十年间诸王公相争。', 'D3', *K)
g('P02188-02', '+ 0 + + 0', 'B', 'Order: half a century of peace in the Morea; law: the Assizes of Romania; succession orderly (1229, 1246).',
  '秩序：摩里亚半世纪安定；法令：《罗马尼亚法典》；更替有序（1229、1246年）。', 'D5', 'Grade kept on Order, Law and Succession; the parliament earns nothing as such.', '依秩序、法令与更替维持；议会本身不计分。')
g('P00537-03', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
s('P00515-04', 'C', 'Kuchlug burned Kashgar\'s harvests and billeted troops on households; no famine share recorded (G9.2).',
  '屈出律焚喀什噶尔庄稼，驻军于民户；无饥荒比例记录（G9.2）。', 'D8',
  'persecution is not graded as such (G9); the burned harvests lack a death share for D.', '迫害本身不评（G9）；焚毁庄稼而无死亡比例，不足评D。')
g('P02187-02', '0 0 + 0 0', 'C', 'Law: Byzantine courts under Demetrios Chomatenos; Thessalonica taken (1224); captured at Klokotnitsa (1230).',
  '法令：霍马提诺斯主持之拜占庭法庭；取塞萨洛尼基（1224年）；克洛科特尼察被俘（1230年）。', 'D6', 'rivalry with Nicaea is external; only Law strong, total +1.', '与尼西亚之争属对外；仅法令为强，合计+1。')
g('P00487-08', '0 + + + +', 'A', 'Administration: Exchequer, sheriffs, Hundred Rolls; law: Edward I\'s statutes; Wales integrated (1284); order ordinary: the Barons\' War.',
  '行政：财务署、郡守、百户区卷宗；法令：爱德华一世诸法令；并威尔士（1284年）；秩序一般：男爵战争。', 'D5',
  'four strong, none weak keep A; parliament earns nothing as such.', '四强无弱，维持A；议会本身不计分。')
g('P00559-02', '- - 0 0 -', 'D', 'Institutions in name only: relics pawned, the emperor years abroad begging; only Constantinople held; barons assaulted the court (1228).',
  '机构名存实亡：典当圣物，皇帝多年在西方乞援；仅守君士坦丁堡；1228年贵族凌辱宫廷。', 'D3', *K)
g('P00492-03', '- - 0 0 -', 'D', 'Administration weak: a wandering court living on conquest; order and integration weak: no settled territory before the Mongols.',
  '行政弱：流动朝廷以征掠为生；秩序与整合弱：蒙古追击下无固定领土。', 'D3', *K)
g('P00392-10', '- 0 0 - 0', 'D', 'Order weak: Mongol armies over the mainland while the court held Ganghwa; succession weak: coups of 1258 and 1268.',
  '秩序弱：蒙古军纵横本土，朝廷困守江华；更替弱：1258、1268年政变。', 'D4',
  'by the tests, not the label: Order and Succession weak give -2 (Kim Jun\'s coups 1258 and 1268, enwiki).',
  '依检验而非标签：秩序与更替弱，合计-2（金俊1258、1268年政变，enwiki）。')
g('P02049-01', '0 0 0 0 0', 'C', *SMALL, 'D1', *R_SMALL)
g('P00466-04', '0 0 0 0 0', 'C', 'All five tests ordinary: Adelasia ruled through her husbands; the judicate broke up only at her death (1259).',
  '五项皆一般：阿德拉西娅经其丈夫治理；至其死（1259年）司法区方解体。', 'D1', 'rule through husbands is a fact, not disorder.', '经丈夫治理属事实而非失序。')
g('P00463-02', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P00367-09', '- 0 0 - -', 'D', 'Order weak: Béla IV against Stephen (1264–1266), oligarchs\' wars; succession weak: Ladislaus IV murdered (1290); integration weak.',
  '秩序弱：贝拉四世与斯蒂芬交战，寡头混战；更替弱：拉斯洛四世被杀（1290年）；整合弱。', 'D3', *K)
g('P00409-18', '- 0 0 - -', 'D', 'Order and succession weak: Eric IV (1250) and Eric V (1286) murdered, Christopher II deposed; integration weak: the realm pledged (1332).',
  '秩序与更替弱：埃里克四世、五世被杀，克里斯托弗二世被废；整合弱：国土典押（1332年）。', 'D3', *K)
g('P00537-02', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P02043-03', '0 0 0 0 0', 'C', *SMALL, 'D1', *R_SMALL)
g('P00513-08', '0 0 0 - 0', 'C', 'Succession weak: Abu Dabbus overthrew al-Murtada (1266); the remnant around Marrakesh held until the Marinids (1269).',
  '更替弱：阿布·达布斯推翻穆尔塔达（1266年）；马拉喀什余地据守至马林王朝（1269年）。', 'D1', 'a rump held in order is C; total -1.', '残余之地秩序维持，评C；合计-1。')
g('P02046-01', '0 0 0 0 0', 'C', *SMALL, 'D1', *R_SMALL)
g('P00533-07', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P02047-01', '0 0 0 0 0', 'C', *SMALL, 'D1', *R_SMALL)
g('P02050-02', '0 0 0 0 0', 'C', *SMALL, 'D1', *R_SMALL)
g('P02049-02', '0 0 0 0 0', 'C', *SMALL, 'D1', *R_SMALL)
g('P00248-03', '0 0 0 0 0', 'C', 'Limited evidence; a rump state around Soba; no disorder recorded (G5).',
  '证据有限；索巴周围之残余国家；未见失序（G5）。', 'D2', *R_LIM)
g('P00506-03', '- 0 0 - 0', 'D', 'Order and succession weak: Guy of Gibelet\'s revolts (1276–1282); the commune and the heiress as rival governments (1287–1289).',
  '秩序与更替弱：吉布莱的居伊叛乱（1276—1282年）；公社与女继承人对立（1287年起）。', 'D3', *K)
g('P01523-01', '- - 0 0 -', 'D', 'Order weak: a rebel regime at war with Goryeo and the Mongols; administration weak: offices without settled rule.',
  '秩序弱：叛乱政权与高丽、蒙古交战；行政弱：设官而无定制。', 'D3', *K)
g('P00519-05', '- - 0 0 -', 'D', 'Institutions in name only: a court of child emperors at sea with no territory held.',
  '机构名存实亡：幼帝朝廷漂泊海上，无寸土可守。', 'D3', *K)
g('P02048-01', '0 0 0 0 0', 'C', 'All five tests ordinary: Bolko I built castles and held his duchy against Bohemia and Brandenburg.',
  '五项皆一般：博尔科一世筑城，守公国以抗波希米亚与勃兰登堡。', 'D1', *R_SMALL)
g('P00521-05', '0 + 0 0 0', 'C', 'Administration: the inherited justiciars and secrezia; the parliament chose Frederick III (1296); war with the Angevins external.',
  '行政：沿袭之政法官与财务署；议会推举腓特烈三世（1296年）；与安茹之战属对外。', 'D5', 'only Administration strong: total +1; election by parliament is a form.', '仅行政为强：合计+1；议会推举属形式。')
g('P00333-12', '0 0 0 0 0', 'C', 'All five tests ordinary: absentee French kings ruled through governors; no revolt recorded in the phase.',
  '五项皆一般：法国国王在外，经总督治理；本阶段无叛乱记录。', 'D1', 'absentee rule is a fact, not disorder.', '国王在外属事实而非失序。')
g('P00441-03', '0 0 0 - 0', 'C', 'Succession weak: Ugolino\'s fall (1288) and Uguccione\'s expulsion (1316); outside captains between.',
  '更替弱：乌戈利诺倒台（1288年），乌古乔内被逐（1316年）；其间由外来首领执政。', 'D1', 'two seizures in 32 years: total -1, C.', '三十二年两次夺权：合计-1，评C。')
g('P00344-07', '- - 0 - -', 'D', 'Order and integration weak: Martaban, Pegu and Arakan broke away after the Mongol invasion; succession weak: Kyawswa deposed (1297).',
  '秩序与整合弱：蒙古入侵后马达班、勃固、阿拉干自立；更替弱：觉苏瓦被废（1297年）。', 'D3', *K)
g('P02048-02', '0 0 0 0 0', 'C', *SMALL, 'D1', *R_SMALL)
g('P00525-06', '0 0 0 0 0', 'C', 'All five tests ordinary: boyar government and elected posadniks, veche brawls; the northern lands paid tribute.',
  '五项皆一般：贵族执政，选举市长，市民大会时有斗殴；北方诸地纳贡。', 'D5', 'elections earn nothing; no strong test: total 0.', '选举不计分；无强项：合计0。')
g('P02047-03', '0 0 0 0 0', 'C', *SMALL, 'D1', *R_SMALL)
g('P00787-03', '0 + + 0 0', 'B', 'Administration: responsions from priories across Europe; law: statutes and chapters; the 1317 revolt against Villaret settled (1319).',
  '行政：欧洲各修道分团上缴岁贡；法令：章程与大会；1317年反维拉雷之变于1319年平息。', 'D5',
  'Grade kept on Administration and Law; the 1317 schism was settled without breaking the order (ordinary, G8.1).', '依行政与法令维持；1317年分裂平息而未致国裂（一般，G8.1）。')
g('P02178-02', '0 0 0 0 0', 'C', 'All five tests ordinary: the Carraresi and imperial vicars held Padua through the wars with Verona.',
  '五项皆一般：卡拉拉家族与帝国代理人历与维罗纳之战据守帕多瓦。', 'D1', 'war with Verona is external, not disorder.', '与维罗纳之战属对外而非失序。')
g('P00628-04', '0 0 0 0 -', 'C', 'Integration weak: little control over Toungoo and Prome; the regency kept order in the core.',
  '整合弱：对东吁、卑谬控制甚弱；摄政维持核心区秩序。', 'D1', 'loose control of provinces is Integration weak, not disorder.', '对行省控制松弛为整合弱而非失序。')
g('P02048-03', '0 0 0 0 0', 'C', 'All five tests ordinary: Bolko II kept his duchy independent of Bohemia until his death (1368).',
  '五项皆一般：博尔科二世至死（1368年）保持公国独立于波希米亚。', 'D1', *R_SMALL)
g('P00630-02', '0 0 0 - 0', 'C', 'Succession weak: the regent Nanda Pakyan made and unmade kings; the Maw raids (1359, 1364) external.',
  '更替弱：摄政南达·巴克延废立国王；孟卯掠袭（1359、1364年）属外敌。', 'D1', 'court rule: total -1, C.', '权臣执政：合计-1，评C。')
g('P00636-01', '- - - - 0', 'D', 'Order and succession weak: sultans murdered in turn; administration weak: no coinage 1345–1356; law weak: Damghani\'s massacres.',
  '秩序与更替弱：苏丹相继被杀；行政弱：1345—1356年无铸币；法令弱：达姆加尼屠杀。', 'D3', *K)
g('P00569-08', '0 0 0 0 -', 'C', 'Integration weak: kings at Gampola, Rayigama and Kotte beside the Alagakkonara ministers, who repelled Jaffna\'s invasion.',
  '整合弱：甘波罗、拉伊伽马、科特诸王并存，阿拉加科纳拉大臣击退贾夫纳入侵。', 'D1', 'strong ministers are a fact, not disorder.', '权臣属事实而非失序。')
g('P00572-06', '0 0 0 0 0', 'C', 'All five tests ordinary: Ngô Bệ\'s rising in Hải Dương contained; misrule at court ignored remonstrance.',
  '五项皆一般：海阳吴陛起事被遏；朝政废弛不纳谏。', 'D1', 'misrule is a fact, not disorder; D needs Order weak.', '弊政属事实而非失序；评D须秩序为弱。')
g('P00509-08', '0 + 0 - 0', 'C', 'Administration: the Monte public debt (1345) and the estimo; succession weak: regimes overturned in 1378 and 1382.',
  '行政：公共债务"蒙特"（1345年）与财产估税；更替弱：1378、1382年政权更迭。', 'D3',
  'the Ciompi revolt counts through Succession; Order not weak, total 0, so C.', '梳毛工起义经更替计入；秩序不弱，合计0，评C。')
g('P00642-01', '0 0 - 0 0', 'C', 'Law weak: Malek Ashraf\'s arbitrary confiscations drove subjects to flee; order held until Jani Beg\'s invasion (1357).',
  '法令弱：马利克·阿什拉夫任意籍没，民多逃亡；秩序维持至札尼别入侵（1357年）。', 'D3', 'cruelty counts through Law; Order not weak, so C.', '暴虐经法令计入；秩序不弱，评C。')
g('P00655-05', '0 0 + - -', 'C', 'Law: laws issued from 1351 kept in the Three Seals Code; succession weak: coups of 1370 and 1388; integration weak: rival houses.',
  '法令：1351年起所颁法律存于《三印法典》；更替弱：1370、1388年政变；整合弱：诸王族相争。', 'D6', 'contested successions: total -1, C.', '王位争夺：合计-1，评C。')
g('P01524-01', '- 0 0 - 0', 'D', 'Order and succession weak: Ni Wenjun\'s coup (1357) and Chen Youliang\'s seizure; Xu an emperor in name only.',
  '秩序与更替弱：倪文俊政变（1357年），陈友谅专权；徐寿辉徒有帝号。', 'D3', *K)
g('P01527-01', '0 0 0 0 0', 'C', 'All five tests ordinary: Zhang Shicheng held the Suzhou region for fourteen years; a lax court, no revolt.',
  '五项皆一般：张士诚据苏州地区十四年；朝政松弛，无叛乱。', 'D1', 'a lax court is a fact, not disorder.', '朝政松弛属事实而非失序。')
g('P00497-06', '- 0 0 - -', 'D', 'Order and succession weak: Simeon Uroš\'s rival empire (1356–1359); integration weak: great lords held the provinces.',
  '秩序与更替弱：西蒙·乌罗什另立帝国（1356—1359年）；整合弱：大领主割据诸省。', 'D3', *K)
g('P01526-01', '- - 0 0 -', 'D', 'Institutions in name only: "its commands were not obeyed" (Ming shi); generals Liu Futong\'s equals.',
  '机构名存实亡："号令不行"（《明史》）；诸将与刘福通平起平坐。', 'D3', *K)
g('P02204-01', '0 0 0 0 0', 'C', 'All five tests ordinary: a Byzantine-style court held Valona and Kanina under the Komnenos Asen.',
  '五项皆一般：科穆宁·阿森家族以拜占庭式朝廷据发罗拉与卡尼纳。', 'D4', 'a despot\'s court is a form, not a test.', '专制君主之朝廷属形式而非检验。')
g('P02053-01', '0 0 0 0 -', 'C', 'Integration weak: Soest seceded in the Soest Feud (1444–1449); debt; the city of Cologne outside the elector\'s rule.',
  '整合弱：索斯特之争（1444—1449年）中索斯特脱离；负债；科隆城不归选侯管辖。', 'D1', 'debt and one lost town: total -1, C.', '负债与失一城：合计-1，评C。')
g('P00587-08', '- 0 0 - 0', 'D', 'Order and succession weak: viziers and Granada made and murdered sultans from 1358 to 1420.',
  '秩序与更替弱：1358至1420年宰相与格拉纳达废立并弑杀苏丹。', 'D3', *K)
s('P02195-01', 'C', 'Repression in Ioannina and raids by Albanian clans; no famine or mass-death share recorded.',
  '约阿尼纳之镇压与阿尔巴尼亚部族袭扰；无饥荒或大规模死亡比例记录。', 'D8', *R_REPR)
g('P00647-04', '0 0 0 0 0', 'C', 'All five tests ordinary: Qamar-ud-din\'s usurpation opened the phase; the Dughlats held Moghulistan through Timur\'s raids.',
  '五项皆一般：怯马鲁丁篡位为阶段起点；杜格拉特家族历帖木儿袭扰据守蒙兀儿斯坦。', 'D3', 'the usurpation is the phase boundary (G8.1); Timur\'s raids were external.', '篡位为阶段边界（G8.1）；帖木儿袭扰属外敌。')
g('P00545-12', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P01436-01', '- - 0 0 -', 'D', 'Order weak: robber barons such as the Quitzows feuded across the march; administration weak: margraves absent, the land pawned.',
  '秩序弱：奎佐家族等强盗骑士横行边区；行政弱：边伯在外，国土典押。', 'D3', *K)
g('P02188-07', '0 0 0 0 0', 'C', 'All five tests ordinary: the Navarrese Company governed Achaea and its captain became prince (1396).',
  '五项皆一般：纳瓦拉佣兵团治理亚该亚，其首领于1396年成为亲王。', 'D1', 'rule by a company is a form, not disorder.', '佣兵团统治属形式而非失序。')
g('P00533-10', '- 0 0 - -', 'D', 'Order and succession weak: Ostoja deposed (1404) and restored (1409), Tvrtko II as rival king; magnates held the provinces.',
  '秩序与更替弱：奥斯托亚被废（1404年）又复位（1409年），特弗尔特科二世另立；大贵族割据。', 'D3', *K)
g('P00482-03', '0 0 0 0 0', 'C', 'All five tests ordinary: Yury held Smolensk three years against Lithuanian sieges until the boyars opened the gates.',
  '五项皆一般：尤里历立陶宛围攻守斯摩棱斯克三年，至贵族开城。', 'D1', 'foreign sieges are external; the surrender is the phase boundary.', '外敌围城属对外；献城为阶段边界。')
g('P00664-05', '+ + + + 0', 'A', 'Administration: Grand Secretariat, Yellow Registers; law: the Da Ming lü; order at home; succession orderly (1424, 1425, 1435); Jiaozhi lost.',
  '行政：内阁与黄册；法令：《大明律》；境内安定；更替有序（1424、1425、1435年）；交趾失守。', 'D7',
  'four strong, none weak (Guizhou made a province 1413; Jiaozhi lost 1427: Integration ordinary) give A.',
  '四强无弱（1413年设贵州布政司；1427年失交趾：整合一般），评A。')
g('P00176-25', '0 0 0 0 0', 'C', 'All five tests ordinary: Manuel II governed the city and the Morea despotate, built the Hexamilion; the 1422 siege external.',
  '五项皆一般：曼努埃尔二世治都城与摩里亚专制领，筑六里墙；1422年之围属外敌。', 'D4', 'monarchy is a form, not a test.', '君主制属形式而非检验。')
g('P00484-03', '0 0 0 0 0', 'C', 'All five tests ordinary: Arborea held from Oristano for an absent judge until the sale to Aragon (1420).',
  '五项皆一般：法官在外，奥里斯塔诺据守阿尔博雷亚至售予阿拉贡（1420年）。', 'D1', 'an absent ruler is a fact, not disorder.', '君主在外属事实而非失序。')
g('P00643-04', '0 0 0 0 0', 'C', 'All five tests ordinary: Daniil held the principality three years by the khan\'s patent until Moscow returned (1414).',
  '五项皆一般：达尼伊尔凭汗之诏书据公国三年，至莫斯科复归（1414年）。', 'D1', *R_TRIB)
g('P00355-11', '- 0 0 - -', 'D', 'Order and succession weak: no accepted king; Hussite wars with crusades and Hussite factions fighting each other.',
  '秩序与更替弱：无公认之王；胡斯战争中十字军入侵，胡斯派自相攻战。', 'D3', *K)
g('P00787-05', '+ 0 + + 0', 'B', 'Order: Rhodes held through the sieges of 1444 and 1480; law: statutes codified (1489); succession: grand masters elected by rule.',
  '秩序：历1444、1480年之围守罗得岛；法令：章程编纂（1489年）；更替：依制选大团长。', 'D5', 'Grade kept on Order, Law and Succession.', '依秩序、法令与更替维持。')
g('P00176-26', '0 0 0 0 0', 'C', 'All five tests ordinary: the despots united the Morea; Demetrios\' attack (1442) failed; the Union of Florence divided the court.',
  '五项皆一般：诸专制君主统一摩里亚；德米特里奥斯之攻（1442年）失败；佛罗伦萨合并令宫廷分裂。', 'D4', 'monarchy is a form, not a test.', '君主制属形式而非检验。')
s('P00602-10', 'C', 'Persecution of dissenting monks and nobles; no famine or mass-death share recorded.',
  '迫害异见修士与贵族；无饥荒或大规模死亡比例记录。', 'D8', *R_REPR)
for sid in ('P02195-04', 'P02196-03', 'P00669-05', 'P00533-12', 'P02202-02'):
    g(sid, '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P00702-12', '0 0 0 0 0', 'C', 'All five tests ordinary: regencies and minors under Yolande and others; the French occupation (1536) external.',
  '五项皆一般：约兰德等摄政与幼主；法国占领（1536年）属外敌。', 'D1', 'regencies are a fact, not disorder.', '摄政属事实而非失序。')
g('P01631-01', '0 0 0 0 0', 'C', 'All five tests ordinary: the batara ruled Wajo; the assembly deposed the last (1474), ending the phase.',
  '五项皆一般：巴塔拉治瓦乔；末代为会议所废（1474年），阶段终。', 'D7', *K)
g('P02197-01', '- 0 0 - -', 'D', 'Order and succession weak: the brothers\' war (1458–1460); integration weak: the Albanian revolt (1453–1454).',
  '秩序与更替弱：兄弟交战（1458—1460年）；整合弱：阿尔巴尼亚人起事（1453—1454年）。', 'D3', *K)
g('P00589-07', '0 0 0 0 0', 'C', 'All five tests ordinary: Tver kept its own court until Moscow\'s conquest (1485); boyars defected at the end.',
  '五项皆一般：特维尔保有朝廷至莫斯科征服（1485年）；末年贵族投奔莫斯科。', 'D1', 'conquest by Moscow is the phase boundary.', '为莫斯科征服为阶段边界。')
g('P00731-01', '0 0 0 0 0', 'C', 'All five tests ordinary: Sonni Ali took Timbuktu (1468) and Djenné (1473); little organisation of the conquests; Sonni Baru deposed (1493).',
  '五项皆一般：松尼·阿里取廷巴克图与杰内；征服地少有建制；松尼·巴鲁被废（1493年）。', 'D4', 'a conqueror\'s rule is a form, not a test.', '征服者统治属形式而非检验。')
g('P01794-01', '+ 0 0 0 0', 'C', 'Order: Ulugh Beg Kabuli held Kabul and Ghazni for 33 years; other tests ordinary.',
  '秩序：兀鲁伯·喀布里据喀布尔与加兹尼三十三年；他项一般。', 'D4', 'personal rule is a form; total +1.', '个人统治属形式；合计+1。')
g('P00701-06', '- 0 0 - 0', 'D', 'Order and succession weak: emirs fought the sultans; five sultans in two years (1518–1520).',
  '秩序与更替弱：诸埃米尔与苏丹相争；两年五易苏丹（1518—1520年）。', 'D3', *K)
g('P00333-15', '- 0 0 0 -', 'D', 'Order and integration weak: Agramont and Beaumont factions at war; the Count of Lerín\'s rebellion.',
  '秩序与整合弱：阿格拉蒙与博蒙两派交战；莱林伯爵叛乱。', 'D3', *K)
g('P00714-04', '0 0 0 0 0', 'C', 'All five tests ordinary: Donyo Dorje held most of Ü-Tsang but left no lasting institutions.',
  '五项皆一般：顿约多吉据卫藏大部，然未立持久制度。', 'D4', 'near-absolute authority is a form, not a test.', '近乎专断之权属形式而非检验。')
s('P00580-11', 'C', 'Málaga\'s people enslaved (1487) and war losses, under a tenth of the people: C (G9.1, G9.2).',
  '马拉加居民遭奴役（1487年）及战争损失，不及人口十分之一：评C（G9.1、G9.2）。', 'D8', *R_BOND)
g('P00678-07', '0 0 0 0 0', 'C', 'All five tests ordinary: Šamba installed by the Ming (1492) and carried off by Turfan within a year.',
  '五项皆一般：陕巴由明扶立（1492年），一年内为吐鲁番掳去。', 'D1', 'capture by Turfan is external; two years read on what they show.', '为吐鲁番掳去属外敌；二年短阶段就所见判断。')
g('P01791-02', '- 0 0 - -', 'D', 'Order and succession weak: princes and amirs fought over Samarkand, Babur taking it twice (1497, 1500).',
  '秩序与更替弱：诸王子与埃米尔争夺撒马尔罕，巴布尔两度得之（1497、1500年）。', 'D3', *K)


def rule(t):
    t = t.split(); tot = sum({'+': 1, '0': 0, '-': -1}[c] for c in t)
    if t[0] == '-':
        return 'D' if tot <= -2 else 'C'
    if tot >= 4 and t.count('-') == 0:
        return 'A'
    return 'B' if tot >= 2 else 'C'


by = {}
for row in D:
    by.setdefault(row[0], []).append(row)

log = []
for sid in sorted(by):
    old = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    assert old['rubric_version'] != RUBRIC, (sid, 'already 3.1')
    f = {k: old[k] for k in DIMS}
    for k in DIMS:
        f[f'{k}_why_en'], f[f'{k}_why_zh'] = old[f'{k}_why_en'], old[f'{k}_why_zh']
    en_parts, zh_parts = [f'S380 R4a (rubric v3.1, docs/rating-rubric.md G8/G9).'], ['S380 R4a（评级标准v3.1，G8/G9）。']
    for (_, dim, tests, grade, l_en, l_zh, dn, r_en, r_zh) in sorted(by[sid], key=lambda x: x[1]):
        assert len(l_en.split()) <= 25 and len(l_zh) <= 50, (sid, dim)
        a, b = old[dim], grade
        verb_en = 'Changed' if a != b else 'Kept'
        if dim == 'gov':
            t = tests.split(); tot = sum({'+': 1, '0': 0, '-': -1}[c] for c in t)
            r = rule(tests)
            assert grade == r or (grade == 'D' and 'name only' in l_en), (sid, tests, r, grade)
            extra = '' if grade == r else ' (D by "institutions in name only")'
            extra_zh = '' if grade == r else '（据"机构名存实亡"评D）'
            en_parts.append('Governance tests ' + ' '.join(f'{k}{v}' for k, v in zip('OALSI', t)) +
                            f' (+ strong, 0 ordinary, - weak; total {tot:+d}) -> {r} by G8.3{extra}.')
            zh_parts.append('治理五项 ' + ' '.join(f'{ZT[k]}{v}' for k, v in zip('OALSI', t)) +
                            f'（+强、0一般、-弱；合计{tot:+d}），按G8.3为{r}{extra_zh}。')
        else:
            en_parts.append('Social welfare read on G9 (livelihoods), G9.1 and G9.2.')
            zh_parts.append('民生依G9（生计）、G9.1、G9.2判读。')
        g_en, g_zh = DN[dim]
        tr = f'{a}->{b}' if a != b else b
        en_parts.append(f'{verb_en} {g_en} {tr} ({dn} a): {r_en}')
        zh_parts.append(f"{'改' if a != b else '维持'}{g_zh}{tr}（{dn} a）：{r_zh}")
        log.append((sid, dim, a, b, dn, tests))
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = grade, l_en, l_zh
    en_parts.append(f'Source: {SRC}.'); zh_parts.append(f'来源：{SRC}。')
    note_en, note_zh = ' '.join(en_parts), ''.join(zh_parts)
    if old['note_en']:
        note_en = old['note_en'] + ' ' + note_en
    if old['note_zh']:
        note_zh = old['note_zh'] + note_zh
    f['note_en'], f['note_zh'] = note_en, note_zh
    d.set_rating(sid, source=SRC, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    for q in ('dur', 'area', 'pop', 'econ', 'mil', 'cult', 'tech'):
        assert new[q] == old[q], (sid, q, old[q], new[q])

ch = [x for x in log if x[2] != x[3]]
print(f'S380: {len(log)} cells in {len(by)} phases re-read; {len(ch)} grade changes')
for sid, dim, a, b, dn, t in ch:
    print(f'  {sid} {dim}: {a} -> {b}  ({dn}) {t}')
d.save()
