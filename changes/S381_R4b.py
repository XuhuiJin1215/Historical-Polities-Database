"""S381 — Governance revision R4b: the problematic 1500-1914 cells of the S378 lists re-graded under rubric v3.1.

Scope (Xuhui, S380: two sessions, problematic entries only): the cells whose phase mid-year is 1500-1913 that fail a rule
check, as C10a scoped them: Governance D without a weak-Order fact, a grade resting on a regime label or an electoral form,
B with Order weak, A/S beside an Order or succession failure (269); Social welfare D on bondage before 1800 or on repression
alone (119). Cells listed only by the V-Dem capacity hint or as "check" wait for a later pass. Same method and note form as
S380; V-Dem v16 capacity (fiscal and merit percentiles, territory) cited as vdem_v16 where it decides (G6, v3.1).

Calls (W11: the a outcomes; see notes/sessions/2026-12-02-S381-R4b.md):
  D1  D without any disorder (tributaries, clients, rumps, regencies, divided houses without war) -> C.
  D2  D kept where Order is weak with total -2 or below, or institutions in name only.
  D3  D -> C where dictatorship, purges or factions show only in Law, Administration or Succession.
  D4  Regime-label lines read on the tests: most C kept; Joseon 1637-1724, the Hospitallers 1697-1798, Haiti 1811-1820,
      Greece 1832-1843, Egypt 1863-1878, Romania 1864-1866 C -> B; Costa Rica 1870-1882, Guatemala 1873-1885 and the
      Porfiriato D -> B.
  D5  Form-based A/B read on the tests: kept where the tests carry them; Wajo (two phases), Futa Jallon 1725-1751, Salé,
      Scotland 1689-1707, Heshun, Viye, Sicily 1812-1816, Mecklenburg 1848-1850, Reconstruction, Mexico 1867-1876, Serbia
      1903-1918 B -> C.
  D6  A/B flagged beside weak Order or low capacity: read on the tests with V-Dem; Denmark 1720-1814 B -> A; Mexico
      1911-1913 B -> D; Gia Long and Chulalongkorn A -> B; eighteen B -> C; the rest kept.
  D7  Social welfare: bondage-only and repression-only D -> C; the Boer republics' and Natalia's D kept on the exclusion of
      the African majority from land and livelihood (G9), and the 1899-1902 phases on the camp deaths.
  D8  Versioning and notes as S380 (rubric 3.1; notes name session, tests, rule result, decision and sources).
Run from the repo root:  python changes/S381_R4b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S381'
RUBRIC = '3.1'
TODAY = '2026-12-02'
SRC = 'enwiki'
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
ZT = {'O': '秩', 'A': '行', 'L': '法', 'S': '更', 'I': '整'}
DN = {'gov': ('Gov', '治理'), 'soc': ('Soc', '民生')}

# S381 R4b decisions: (scope_id, dim, tests, grade, line_en, line_zh, D, reason_en, reason_zh, src)
D = []
E, V = 'enwiki', 'enwiki;vdem_v16'
def g(sid, tests, grade, en, zh, dn, ren, rzh, src=E):
    D.append((sid, 'gov', tests, grade, en, zh, dn, ren, rzh, src))
def s(sid, grade, en, zh, dn, ren, rzh, src=E):
    D.append((sid, 'soc', '', grade, en, zh, dn, ren, rzh, src))

K = ('the line now names the deciding tests (G7).', '理由改写为起决定作用之检验（G7）。')
TRIB = ('All five tests ordinary: a tributary or client ruler kept his own court and lands; no civil war or rival ruler recorded.',
        '五项皆一般：朝贡或附庸之君保有本国朝廷与领地；无内战或对立君主之记录。')
R_TRIB = ('tributary or client status is not disorder; D needs Order weak (G8.3).', '朝贡或附庸地位并非失序；评D须秩序为弱（G8.3）。')
R_NOD = ('no civil war or rival ruler recorded; D needs Order weak (G8.3).', '无内战或对立君主之记录；评D须秩序为弱（G8.3）。')
R_LAB = ('a regime label is a form, not a test (G7); grade read on the tests.', '政体标签属形式而非检验（G7）；依检验评级。')
R_FORM = ('elections, councils or parliaments earn nothing as such (G8); grade read on the tests.', '选举、议会本身不计分（G8）；依检验评级。')
R_C = ('total within C on the tests; Order not weak, so not D (G8.3).', '依检验在C之内；秩序不弱，不评D（G8.3）。')
SIM = ('All five tests ordinary: a small court with its own administration; no revolt or broken succession recorded.',
       '五项皆一般：小朝廷自有行政；无叛乱或继承断裂之记录。')

# ---------------- Governance, 1500-1800
g('P00721-05', '0 0 0 0 0', 'C', 'Limited evidence; a town chief ruled Diriyah through kin and clients; no disorder recorded (G5).', '证据有限；镇长凭亲族与依附者治理迪里亚；未见失序（G5）。', 'D1', *R_NOD)
g('P00485-03', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P00639-03', '- - 0 - -', 'D', 'Order and integration weak: the Ōnin war and the warring daimyo; succession weak: shoguns expelled; the shogunate held little beyond Kyoto.', '秩序与整合弱：应仁之乱与诸大名混战；更替弱：将军屡遭驱逐；幕府号令不出京都。', 'D2', *K)
g('P01631-02', '0 0 0 + 0', 'C', 'Succession: the arung matoa chosen by the council by rule; other tests ordinary on scant evidence.', '更替：议会依制推选阿隆马托阿；他项证据稀少，皆为一般。', 'D5', *R_FORM)
g('P00616-09', '0 0 0 0 -', 'C', 'Integration weak: the north-coast ports and Demak broke away; the patih Udara governed for a figurehead king.', '整合弱：北岸港口与淡目自立；帕提·乌达拉代傀儡王执政。', 'D1', *R_NOD)
g('P00676-07', '- 0 0 - 0', 'D', 'Order and succession weak: a sultan poisoned (1508), the rival claimants\' war settled by Gujarat and Ahmadnagar armies.', '秩序与更替弱：苏丹遭毒杀（1508年），争位之战由古吉拉特与艾哈迈德讷格尔军队决定。', 'D2', *K)
g('P00695-06', '- 0 0 - 0', 'D', 'Order and succession weak: civil war against the Rajput minister Medini Rai; the sultan captured by Rana Sanga (1519).', '秩序与更替弱：与拉吉普大臣梅迪尼·拉伊内战；苏丹为拉纳·桑加所俘（1519年）。', 'D2', *K)
g('P00581-11', '- 0 0 - 0', 'D', 'Order and succession weak: rival princes backed by Spain and the Ottomans fought for Tlemcen.', '秩序与更替弱：西班牙与奥斯曼各扶持之王子争夺特莱姆森。', 'D2', *K)
g('P00685-18', '0 0 0 0 0', 'C', 'All five tests ordinary: Massimiliano held Milan under Swiss protection until Marignano (1515).', '五项皆一般：马西米利亚诺在瑞士人保护下据米兰至马里尼亚诺之战（1515年）。', 'D1', *R_TRIB)
g('P00569-07', '- 0 0 - -', 'D', 'Order, succession and integration weak: the Spoiling of Vijayabahu split Kotte into three warring kingdoms.', '秩序、更替与整合弱："维杰耶巴胡之劫"致科特分为三国相争。', 'D2', *K)
g('P00685-19', '- 0 0 0 -', 'D', 'Order and integration weak: imperial troops held Milan and besieged the duke in his castle (1526); years in exile.', '秩序与整合弱：帝国军据米兰，围公爵于城堡（1526年）；流亡多年。', 'D2', *K)
g('P00502-10', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P02057-01', '+ 0 0 + 0', 'B', 'Order: a century of peace among the communes; succession: offices filled by communal rule; the Valtellina held as subject land.', '秩序：诸公社百年安定；更替：依公社制度任官；瓦尔泰利纳为属地。', 'D5', 'Grade kept on Order and Succession; communal democracy earns nothing as such.', '依秩序与更替维持；公社民主本身不计分。')
g('P00289-04', '0 0 0 0 0', 'C', 'All five tests ordinary: the ports lost to Banten were taken by an enemy; no civil war recorded inside Sunda.', '五项皆一般：港口为万丹所夺属外敌；巽他境内无内战记录。', 'D1', 'losing ports to an enemy is not internal disorder; incompetent kings are a fact, not a test.', '失港于外敌并非内乱；君主昏庸属事实而非检验。')
g('P00602-12', '- - 0 0 -', 'D', 'Order, administration and integration weak: Ahmad Gragn held most of the realm; the emperor a fugitive in the mountains.', '秩序、行政与整合弱：格兰据有大部国土；皇帝逃亡山中。', 'D2', *K)
g('P00640-09', '0 + 0 - 0', 'C', 'Administration: nayaka revenue system; succession weak: civil war of 1542–1543, Rama Raya ruling through a captive king.', '行政：纳亚卡税收制度；更替弱：1542—1543年内战，罗摩·拉亚挟持国王执政。', 'D6', 'the civil war makes Succession weak; total 0, so C.', '内战致更替为弱；合计0，评C。')
g('P00787-06', '+ 0 + + 0', 'B', 'Order: Malta held through the Great Siege (1565); law: statutes and chapters; succession: grand masters elected by rule.', '秩序：大围攻（1565年）中守住马耳他；法令：章程与大会；更替：依制选大团长。', 'D5', 'Grade kept on Order, Law and Succession.', '依秩序、法令与更替维持。')
g('P00702-13', '- - 0 0 -', 'D', 'Institutions in name only: a government in exile while France held the duchy.', '机构名存实亡：法国占据公国，政府流亡在外。', 'D2', *K)
g('P01575-02', '0 - 0 0 -', 'C', 'Administration weak: loose organisation; integration weak: kokujin defected after the Shingūtō purge (1554); war with the Mōri external.', '行政弱：组织松散；整合弱：新宫党之诛（1554年）后国人离叛；与毛利之战属外敌。', 'D1', 'defections are Integration weak; total -2 but Order not weak: C (G8.3).', '离叛为整合弱；合计-2而秩序不弱，评C（G8.3）。')
g('P00784-02', '0 0 0 0 0', 'C', 'All five tests ordinary: Ratu Kalinyamat held Jepara after the Demak succession war and sent fleets against Malacca.', '五项皆一般：卡里尼亚玛女王于淡目继承战后据守哲帕拉，遣舰队攻马六甲。', 'D6', 'the Demak war opened the phase (G8.1); no strong test: total 0.', '淡目之战为阶段起点（G8.1）；无强项：合计0。')
g('P00793-06', '0 0 0 0 0', 'C', SIM[0], SIM[1], 'D4', *R_LAB)
g('P00445-15', '- 0 0 - 0', 'D', 'Order and succession weak: Simon I\'s war against the shah\'s king Daud Khan (1569–1578); kings set up and removed by Persia.', '秩序与更替弱：西蒙一世与沙阿所立之达乌德汗交战（1569—1578年）；波斯废立国王。', 'D2', *K)
g('P00517-10', '0 0 0 0 0', 'C', 'All five tests ordinary: the republic held Montalcino for four years under siege by an outside enemy.', '五项皆一般：共和国在外敌围困下据守蒙塔尔奇诺四年。', 'D1', 'a rump holding its remnant is C; the siege was external.', '残余之地自守评C；围困属外敌。')
g('P00576-07', '- 0 0 - -', 'D', 'Order and succession weak: Mughal-backed brothers held Marwar against Chandrasen, who lost Jodhpur and fought from the hills.', '秩序与更替弱：莫卧儿扶持其兄弟据马尔瓦尔，旃陀罗森失焦特布尔，转战山区。', 'D2', *K)
g('P00787-01', '+ 0 + + 0', 'B', 'Order: Malta held from Valletta; law: statutes and chapters; succession: grand masters elected by rule.', '秩序：以瓦莱塔据守马耳他；法令：章程与大会；更替：依制选大团长。', 'D5', 'Grade kept on Order, Law and Succession.', '依秩序、法令与更替维持。')
g('P00804-01', '0 0 + 0 +', 'B', 'Law: the Crown Tribunal (1578) and the Third Lithuanian Statute (1588); integration: the Union of Lublin held; order ordinary: Zebrzydowski\'s rokosz.', '法令：王室法院（1578年）与《立陶宛法典》（1588年）；整合：卢布林联合维持；秩序一般。', 'D5', 'Grade kept on Law and Integration; free election earns nothing as such.', '依法令与整合维持；自由选王本身不计分。')
g('P02213-01', '+ 0 + 0 0', 'B', 'Order: internal peace; law: the Diet\'s laws on the received religions upheld; princes chosen in 1571, 1576 and 1581 without war.', '秩序：境内安定；法令：议会关于法定宗教之法得以施行；1571、1576、1581年选王未致战事。', 'D5', 'Grade kept on Order and Law.', '依秩序与法令维持。')
g('P00664-08', '- 0 0 0 0', 'C', 'Order weak: Li Zicheng\'s and Zhang Xianzhong\'s risings from 1628; administration ordinary: Zhang Juzheng\'s single-whip reform; successions orderly.', '秩序弱：1628年起李自成、张献忠起事；行政一般：张居正一条鞭法；皇位传承有序。', 'D3', 'Order weak with total -1: C by G8.3; factional purges are not a test.', '秩序弱而合计-1：依G8.3评C；党争清洗非检验。')
g('P00578-04', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P02054-03', '- 0 0 0 -', 'D', 'Order and integration weak: Spanish, Swedish and French armies held the electorate; the elector captive (1635–1645).', '秩序与整合弱：西班牙、瑞典、法国军队占据选侯国；选侯被囚（1635—1645年）。', 'D2', *K)
g('P01631-03', '+ 0 0 + 0', 'B', 'Order: La Mungkace\'s forty years of peace; succession: council election by rule; the Tellumpocco alliance held.', '秩序：拉蒙卡切四十年安定；更替：议会依制推选；三国同盟维持。', 'D5', 'Grade kept on Order and Succession.', '依秩序与更替维持。')
g('P00812-04', '+ + + 0 +', 'A', 'Administration: provincial taxation and the Amsterdam Wisselbank; law: provincial courts; integration: seven provinces held; the 1618 crisis settled.', '行政：省级税收与阿姆斯特丹汇兑银行；法令：各省法院；整合：七省维持；1618年危机平息。', 'D5', 'four strong, none weak keep A; the 1618 crisis was settled without breaking the state (G8.1).', '四强无弱，维持A；1618年危机平息而国未裂（G8.1）。')
g('P00333-16', '0 0 0 0 0', 'C', 'All five tests ordinary: Lower Navarre governed for an absentee king of France; no revolt recorded.', '五项皆一般：下纳瓦拉由在外之法国国王遣官治理；无叛乱记录。', 'D1', *R_NOD)
g('P00793-07', '0 0 0 0 0', 'C', SIM[0], SIM[1], 'D4', *R_LAB)
g('P00663-09', '- - 0 0 -', 'D', 'Order and integration weak: Ligdan\'s war on the Khalkha and Tümed; the tribes went over to the Manchus; Ligdan fled west (1632).', '秩序与整合弱：林丹汗攻喀尔喀与土默特；诸部投后金；林丹西逃（1632年）。', 'D2', *K)
g('P02213-03', '+ + 0 0 0', 'B', 'Order: peace after 1613; administration: Bethlen\'s mines, trade monopolies and standing army.', '秩序：1613年后安定；行政：贝特伦之矿山、贸易专营与常备军。', 'D5', 'Grade kept on Order and Administration.', '依秩序与行政维持。')
g('P01631-04', '0 0 0 + 0', 'C', 'Succession: council election kept under Gowa\'s overlordship; other tests ordinary.', '更替：在戈瓦宗主下仍依制推选；他项一般。', 'D5', *R_FORM)
g('P01436-07', '- - 0 0 -', 'D', 'Order and integration weak: Swedish and imperial armies occupied the march; Cleves and Prussia held apart.', '秩序与整合弱：瑞典与帝国军队占据边区；克莱沃与普鲁士各自为政。', 'D2', *K)
g('P00355-08', '0 0 + 0 0', 'C', 'Law: the Renewed Land Ordinance (1627); order ordinary: Swedish invasions and peasant revolts (1680); administration under the Court Chancellery.', '法令：《修订地方法》（1627年）；秩序一般：瑞典入侵与农民起义（1680年）；宫廷枢密院行政。', 'D4', *R_LAB)
g('P02249-01', '0 0 0 0 -', 'C', 'Integration weak: the Hornacheros of the kasbah and the town fought each other in the 1630s; an elected diwan.', '整合弱：17世纪30年代卡斯巴之霍纳切罗人与城区相攻；推选议事会。', 'D5', *R_FORM)
g('P01390-08', '0 0 0 0 -', 'C', 'Integration weak: collateral branches and the Ettuvittil Pillamar held real power; no civil war recorded.', '整合弱：旁支与八家贵族掌实权；无内战记录。', 'D1', *R_NOD)
g('P02213-04', '+ + 0 0 0', 'B', 'Order: peace under George I; administration: princely domains and revenues managed; the 1657 Polish venture ended the phase.', '秩序：乔治一世时安定；行政：管理王室领地与收入；1657年波兰之役为阶段终点。', 'D5', 'Grade kept on Order and Administration.', '依秩序与行政维持。')
g('P00681-07', '+ + 0 0 0', 'B', 'Order: no internal war after 1637; administration: the Daedong tax extended nationwide (to 1708); law ordinary: factional purges.', '秩序：1637年后无内战；行政：大同法推行全国（至1708年）；法令一般：党争清洗。', 'D4', 'Order and Administration strong (Daedong reform); purges count only through Law.', '秩序与行政为强（大同法）；清洗仅经法令计入。')
g('P00837-01', '- - - 0 -', 'D', 'Administration weak: revenue by torturing officials for silver; order weak: Beijing lost within weeks; a flying court.', '行政弱：拷掠官员索银为财；秩序弱：数周即失北京；流动朝廷。', 'D2', *K)
g('P00838-01', '- - - 0 -', 'D', 'Order, administration and law weak: massacres of officials, gentry and examination candidates across Sichuan.', '秩序、行政与法令皆弱：屠戮四川官员、士绅与士子。', 'D2', *K)
g('P00705-05', '- 0 0 - 0', 'D', 'Order and succession weak: the mambo exiled and restored by outside forces after the civil war.', '秩序与更替弱：内战后曼博遭流放又由外力复位。', 'D2', *K)
g('P00793-08', '0 0 0 0 0', 'C', SIM[0], SIM[1], 'D4', *R_LAB)
g('P00808-04', '0 0 0 0 0', 'C', 'All five tests ordinary: the imam held the Aussa oasis; no civil war recorded.', '五项皆一般：伊玛目据奥萨绿洲；无内战记录。', 'D1', *R_NOD)
g('P00823-01', '+ 0 0 0 0', 'C', 'Order: internal peace and recovery after 1648; other tests ordinary; Blenheim (1704) external.', '秩序：1648年后境内安定与复苏；他项一般；布伦海姆之战（1704年）属外敌。', 'D4', *R_LAB)
g('P00743-06', '- - 0 - 0', 'D', 'Institutions in name only: the ruler executed by Mataram (1662) and his heirs held hostage; Cirebon without a resident sultan.', '机构名存实亡：君主为马打蓝所杀（1662年），继承人被扣为人质；井里汶无在位苏丹。', 'D2', *K)
g('P00704-05', '- - 0 - -', 'D', 'Institutions in name only: succession broke down, the capital abandoned, the confederacy dissolved.', '机构名存实亡：继承中断，都城被弃，联盟瓦解。', 'D2', *K)
g('P01615-04', '- 0 0 - -', 'D', 'Order, succession and integration weak: the realm fell apart in civil war on Dewa Agung\'s death.', '秩序、更替与整合弱：德瓦·阿贡死后国家陷于内战而分裂。', 'D2', *K)
g('P00847-01', '0 + 0 0 0', 'C', 'Administration: forts under commanders, revenue from the deshmukhs; other tests ordinary.', '行政：堡垒由守将统领，收入出自地方世袭税官；他项一般。', 'D4', *R_LAB)
g('P00839-05', '- - 0 0 -', 'D', 'Institutions in name only: a fugitive court in Burma, handed over to the Qing (1661).', '机构名存实亡：流亡缅甸之朝廷，1661年被交予清廷。', 'D2', *K)
g('P00768-09', '- 0 0 - 0', 'D', 'Order and succession weak: khans killed and replaced in quick turns, some chosen by Bukhara.', '秩序与更替弱：诸汗频遭杀戮更替，部分由布哈拉选立。', 'D2', *K)
g('P00579-06', '0 0 0 - 0', 'C', 'Succession weak: Don Juan José\'s marches on Madrid (1669, 1677); order held; the inheritance question unresolved.', '更替弱：唐胡安·何塞进军马德里（1669、1677年）；秩序维持；继承问题悬而未决。', 'D3', *R_C)
g('P00804-06', '0 - 0 0 0', 'C', 'Administration weak: Sejms broken by the liberum veto, taxes unvoted; order ordinary; elections of 1669 and 1674 by rule.', '行政弱：自由否决权致议会流产，赋税难议；秩序一般；1669、1674年依制选王。', 'D1', 'a paralysed Sejm is Administration weak; Order not weak, total -1.', '议会瘫痪为行政弱；秩序不弱，合计-1。')
g('P00808-05', '0 0 0 0 0', 'C', 'Limited evidence; imams with few recorded names; no disorder recorded (G5).', '证据有限；伊玛目多不知名；未见失序（G5）。', 'D1', *R_NOD)
g('P00679-10', '- - 0 - -', 'D', 'Order, succession and integration weak: rival kings at Kibangu, Mbula and Luvota; no common government until 1709.', '秩序、更替与整合弱：基班古、姆布拉、卢沃塔诸王并立；至1709年无统一政府。', 'D2', *K)
g('P02365-02', '0 0 0 0 0', 'C', 'All five tests ordinary: Andriamanetriarivo ruled the Sakalava of Menabe over the old institutions.', '五项皆一般：安德里亚马内特里亚里沃统治梅纳贝萨卡拉瓦人，沿用旧制。', 'D4', *R_LAB)
g('P00341-18', '0 0 + 0 0', 'C', 'Law: the Court of Session and Stair\'s Institutions; order ordinary: the 1689 rising and Glencoe (1692).', '法令：最高民事法院与斯泰尔《法学阶梯》；秩序一般：1689年起事与格伦科屠杀（1692年）。', 'D5', *R_FORM)
g('P00793-09', '0 0 0 0 0', 'C', SIM[0], SIM[1], 'D4', *R_LAB)
g('P00787-02', '+ 0 + + 0', 'B', 'Order: Malta held for a century; law: statutes and courts; succession: grand masters elected by rule until 1798.', '秩序：守马耳他百年；法令：章程与法庭；更替：至1798年依制选大团长。', 'D4', 'Order, Law and Succession strong, as the order\'s earlier phases; absolutism is a label.', '秩序、法令、更替为强，与骑士团前期一致；专制为标签。')
g('P00717-03', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P02337-02', '0 0 0 0 -', 'C', 'Integration weak: the nkobi lords outweighed the king; no civil war recorded.', '整合弱：恩科比领主势压国王；无内战记录。', 'D1', *R_NOD)
g('P00725-16', '- 0 0 0 0', 'C', 'Order weak: French occupation (1702–1707); a regency for the exiled duke; other tests ordinary.', '秩序弱：法军占领（1702—1707年）；摄政代流亡公爵；他项一般。', 'D1', 'Order weak with total -1: C by G8.3.', '秩序弱而合计-1：依G8.3评C。')
g('P00797-04', '0 0 0 0 0', 'C', 'All five tests ordinary: Akonno extended Akwamu to the Volta; divisions of the 1720s before the fall (1730).', '五项皆一般：阿科诺扩张阿克瓦木至沃尔特河；20年代内部分化，1730年覆亡。', 'D1', *R_NOD)
g('P00690-07', '0 0 0 - 0', 'C', 'Succession weak: the Dalavai brothers set kings aside and governed; order held.', '更替弱：达拉瓦伊兄弟废置国王而执政；秩序维持。', 'D1', 'ministers\' rule: total -1, C.', '权臣执政：合计-1，评C。')
g('P00782-07', '- 0 0 - -', 'D', 'Order and succession weak: succession wars (1707, 1712), Farrukhsiyar killed (1719); integration weak: the great provinces autonomous.', '秩序与更替弱：继承战争（1707、1712年），法鲁赫西亚尔被杀（1719年）；整合弱：诸大省自立。', 'D2', *K)
g('P00859-01', '0 + + + +', 'A', 'Administration: excise, the Bank of England and funded debt; law: courts; succession orderly (1714, 1727, 1760); order ordinary: Jacobite risings.', '行政：消费税、英格兰银行与国债；法令：法院；更替有序；秩序一般：詹姆斯党起事。', 'D5', 'four strong, none weak keep A; parliament earns nothing as such.', '四强无弱，维持A；议会本身不计分。')
g('P01730-03', '0 0 0 0 0', 'C', 'All five tests ordinary: an infant raja under regents; Bundela raids external.', '五项皆一般：幼主由摄政辅佐；本德拉人掠袭属外敌。', 'D1', *R_NOD)
g('P00721-04', '0 0 0 0 0', 'C', 'Limited evidence; a town chief over kin and clients until Muhammad ibn Saud (1744); no disorder recorded (G5).', '证据有限；镇长统领亲族与依附者至穆罕默德·伊本·沙特（1744年）；未见失序（G5）。', 'D1', *R_NOD)
g('P00762-09', '- 0 0 0 -', 'D', 'Order and integration weak: Uzbek chiefs besieged Bukhara and held the provinces; Balkh lost.', '秩序与整合弱：乌兹别克诸首领围布哈拉、据诸省；失巴尔赫。', 'D2', *K)
g('P00756-03', '0 0 0 - 0', 'C', 'Succession weak: court factions under Somashekara II to Virammaji; order held until Hyder Ali (1763).', '更替弱：索马谢卡拉二世至维拉玛吉时宫廷派系相争；秩序维持至海德尔·阿里（1763年）。', 'D1', *R_NOD)
g('P01799-01', '- 0 0 - 0', 'D', 'Order and succession weak: seven sultans in sixteen years, deposed by force.', '秩序与更替弱：十六年间七易苏丹，皆以武力废立。', 'D2', *K)
g('P00804-08', '- - 0 - 0', 'D', 'Order and succession weak: the War of the Polish Succession (1733–1735) between rival kings; administration weak: Sejms broken.', '秩序与更替弱：波兰王位继承战争（1733—1735年）二王相争；行政弱：议会流产。', 'D2', *K)
g('P00409-20', '+ + + + 0', 'A', 'Administration: reform ministries (V-Dem capacity 92nd pct); law: Danske Lov, adscription abolished (1788); order at home; successions orderly.', '行政：改革诸部（能力第92百分位）；法令：《丹麦法典》，废土地束缚（1788年）；安定有序。', 'D6', 'four strong, none weak give A; the 1807 bombardment was external.', '四强无弱，评A；1807年炮击属外敌。', V)
g('P00711-05', '- 0 0 - 0', 'D', 'Order and succession weak: the two houses alternated by force.', '秩序与更替弱：两王族以武力轮替。', 'D2', *K)
g('P00763-05', '0 0 - 0 0', 'C', 'Law weak: Badi IV\'s purges and confiscations; order held until the Hamaj regent deposed him (1762).', '法令弱：巴迪四世清洗与籍没；至哈马吉摄政废之（1762年）秩序维持。', 'D4', *R_LAB)
g('P01760-02', '- 0 0 - 0', 'D', 'Order and succession weak: rapid successions by fratricide.', '秩序与更替弱：兄弟相残，王位频易。', 'D2', *K)
g('P00862-02', '- 0 - - -', 'D', 'Order weak: Tahmasp II\'s rival court and Ottoman and Russian invasions; succession weak: Ashraf killed Mahmud (1725).', '秩序弱：塔赫马斯普二世另立朝廷，奥斯曼与俄国入侵；更替弱：阿什拉夫杀马哈茂德（1725年）。', 'D2', *K)
g('P00769-03', '- 0 0 - 0', 'D', 'Order and succession weak: satigis deposed in rapid succession under Moorish and French pressure.', '秩序与更替弱：摩尔人与法国人压力下萨提吉频遭废立。', 'D2', *K)
g('P00806-06', '0 0 - - 0', 'C', 'Succession weak: Bashorun Gaha forced Alaafins to suicide; law weak: his tyranny; order held, Dahomey tributary.', '更替弱：巴肖伦·加哈逼诸阿拉芬自尽；法令弱：其暴政；秩序维持，达荷美纳贡。', 'D3', *R_C)
g('P00875-01', '0 0 0 0 0', 'C', 'All five tests ordinary: the jihad founded a federation of nine diwe under an elected almamy.', '五项皆一般：圣战建立九省联邦，推选阿尔马米。', 'D5', *R_FORM)
g('P00810-09', '- 0 0 0 -', 'D', 'Order weak: the Chinese War sacked Kartasura (1742); integration weak: Mangkubumi\'s rising (1746).', '秩序弱：华人之役攻陷卡塔苏拉（1742年）；整合弱：芒库布米起事（1746年）。', 'D2', *K)
g('P00845-06', '- 0 0 - 0', 'D', 'Order and succession weak: seventeen reigns in thirty years, sultans made by the Bukhari army.', '秩序与更替弱：三十年间十七易君，苏丹由布哈里军拥立。', 'D2', *K)
g('P01618-03', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P00879-01', '0 0 - 0 0', 'C', 'Law weak: terror in the last years; order held until the revolts of 1744–1747; Nader killed (1747).', '法令弱：晚年恐怖统治；1744—1747年叛乱前秩序维持；纳迪尔被杀（1747年）。', 'D4', *R_LAB)
g('P01728-04', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P01746-06', '0 0 0 - 0', 'C', 'Succession weak: the Joshi ministers made and unmade rajas; Garhwal took Kumaon (1779).', '更替弱：乔希大臣废立国王；加尔瓦尔取库马翁（1779年）。', 'D1', *R_NOD)
g('P01753-01', '+ 0 0 0 0', 'C', 'Order: Suraj Mal held the Jat country and built Lohagarh; other tests ordinary.', '秩序：苏拉吉·马尔据贾特之地，筑洛哈加尔堡；他项一般。', 'D4', *R_LAB)
g('P00768-10', '- 0 0 - 0', 'D', 'Order and succession weak: khans summoned and expelled by the Uzbek begs.', '秩序与更替弱：乌兹别克诸伯克召立并驱逐诸汗。', 'D2', *K)
g('P01391-07', '- 0 0 - 0', 'D', 'Order and succession weak: fratricidal successions and Burmese-installed kings.', '秩序与更替弱：兄弟争位，缅甸扶立国王。', 'D2', *K)
g('P00879-02', '0 - 0 0 -', 'C', 'Administration and integration weak: a blind shah at Mashhad amid tribal chiefs; Mashhad held under Durrani protection.', '行政与整合弱：盲沙阿居马什哈德，部落首领环伺；在杜兰尼保护下据马什哈德。', 'D1', 'total -2 but Order not weak: C (G8.3).', '合计-2而秩序不弱，评C（G8.3）。')
g('P00730-08', '0 0 + - 0', 'C', 'Law: the slave trade banned (1759); succession weak: Solomon I deposed by Teimuraz (1765–1768); Ottomans repelled.', '法令：禁奴隶贸易（1759年）；更替弱：所罗门一世一度为泰穆拉兹所废；击退奥斯曼。', 'D4', *R_LAB)
g('P02176-01', '+ + 0 0 0', 'B', 'Order: the interior held by Paoli; administration: courts, a mint and taxes; Genoa held only the coastal towns.', '秩序：保利控制内陆；行政：法庭、铸币与赋税；热那亚仅据沿海城镇。', 'D5', 'Grade kept on Order and Administration; the constitution earns nothing as such.', '依秩序与行政维持；宪法本身不计分。')
g('P00530-07', '0 0 - 0 0', 'C', 'Law weak: Rayadhan III\'s erratic rule and forced conversions; order held until he was confined (1786).', '法令弱：拉亚丹三世反复无常，强迫改宗；至其被软禁（1786年）秩序维持。', 'D3', *R_C)
g('P00782-09', '- - 0 0 -', 'D', 'Institutions in name only: the emperor in exile at Allahabad; Delhi governed by an Afghan regent.', '机构名存实亡：皇帝流亡阿拉哈巴德；德里由阿富汗摄政治理。', 'D2', *K)
g('P02256-01', '0 0 0 0 0', 'C', 'All five tests ordinary: Ali Bey rose through the council of beys; purges count only through Law.', '五项皆一般：阿里贝依凭贝依会议崛起；清洗仅经法令计入。', 'D4', *R_LAB)
g('P01394-02', '0 0 0 0 0', 'C', 'All five tests ordinary: Malhar Rao held Indore through Maratha officers.', '五项皆一般：马尔哈尔·拉奥凭马拉塔官员据印多尔。', 'D4', *R_LAB)
g('P01734-06', '0 0 - 0 0', 'C', 'Law weak: the minister Salim Singh\'s exactions; order held.', '法令弱：大臣萨利姆·辛格苛敛；秩序维持。', 'D3', *R_C)
g('P01754-01', '0 0 0 + 0', 'C', 'Succession: primogeniture fixed by Ala Singh; other tests ordinary.', '更替：阿拉·辛格定长子继承；他项一般。', 'D4', *R_LAB)
g('P00864-03', '0 - 0 0 0', 'C', 'Administration weak: revenues assigned to the Company and private creditors; order held by Company troops.', '行政弱：税收抵押予公司与私人债主；凭公司军队维持秩序。', 'D1', 'dependence is Administration weak; Order not weak, total -1.', '依附为行政弱；秩序不弱，合计-1。')
g('P00793-12', '0 0 0 0 0', 'C', 'All five tests ordinary: Du Tillot\'s reforms, then a small court (V-Dem capacity 47th pct).', '五项皆一般：杜蒂约改革，后为小朝廷（V-Dem能力第47百分位）。', 'D4', *R_LAB, V)
g('P00467-04', '0 0 0 - 0', 'C', 'Succession weak: minors, regents and court broils; Maratha exactions external.', '更替弱：幼主、摄政与宫廷纷争；马拉塔勒索属外敌。', 'D1', *R_NOD)
g('P01385-02', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P00602-17', '- 0 0 - -', 'D', 'Order, succession and integration weak: emperors made and unmade by kingmakers; regional lords at war.', '秩序、更替与整合弱：拥立者废立皇帝；地方领主混战。', 'D2', *K)
g('P01638-01', '0 0 0 + 0', 'C', 'Succession: headmen elected every four months by rule; other tests ordinary.', '更替：每四月依制选首领；他项一般。', 'D5', *R_FORM)
g('P00897-04', '+ + 0 0 0', 'B', 'Order: the kongsi\'s mines and towns at peace; administration: officers, taxes and courts under Luo Fangbo.', '秩序：公司矿区与市镇安定；行政：罗芳伯治下设官、征税、理讼。', 'D5', 'Grade kept on Order and Administration.', '依秩序与行政维持。')
g('P01753-03', '0 0 0 0 0', 'C', 'All five tests ordinary: Ranjit Singh held Bharatpur, which withstood Lake\'s siege (1805).', '五项皆一般：兰吉特·辛格据巴拉特普尔，抵御莱克之围（1805年）。', 'D4', *R_LAB)
g('P01749-03', '0 0 0 0 0', 'C', 'All five tests ordinary: regents and queens governed Jammu under Sikh overlordship.', '五项皆一般：摄政与王后在锡克宗主下治查谟。', 'D1', *R_TRIB)
g('P01797-03', '0 0 0 - -', 'C', 'Succession and integration weak: sultans and clans opposed Vali Khan; Russia appointed rival khans.', '更替与整合弱：诸苏丹与氏族反对瓦里汗；俄国另立汗。', 'D1', 'total -2 but Order not weak: C (G8.3).', '合计-2而秩序不弱，评C（G8.3）。')
g('P00602-18', '- 0 0 - -', 'D', 'Order, succession and integration weak: puppet emperors beside Yejju regents; regional lords at war.', '秩序、更替与整合弱：叶朱摄政下傀儡皇帝；地方领主混战。', 'D2', *K)
g('P00732-09', '- 0 - 0 0', 'D', 'Order weak: Surat Singh\'s tyranny led to a general rising; law weak: arbitrary rule (EB 1911).', '秩序弱：苏拉特·辛格暴政引发全面起事；法令弱：专断统治（《大英百科》1911年）。', 'D2', *K)
g('P00798-03', '- - 0 - 0', 'D', 'Institutions in name only: no crowned Maloango for a century; regents and first-degree kings.', '机构名存实亡：百年未有加冕之马洛安戈；摄政与一等诸王。', 'D2', *K)
g('P00621-11', '0 + 0 - -', 'C', 'Administration: the Janissaries abolished (1826), census (1831); succession weak: Selim III deposed (1807); integration weak: Greece, Serbia, Egypt.', '行政：废禁卫军（1826年），普查（1831年）；更替弱：塞利姆三世被废；整合弱：希腊、埃及等。', 'D6', 'Succession and Integration weak: total -1, C.', '更替与整合弱：合计-1，评C。', V)
g('P02304-01', '0 0 0 - 0', 'C', 'Succession weak: fifteen years without a king; the town\'s houses kept order.', '更替弱：十五年无王；各家族维持市镇秩序。', 'D1', *R_NOD)
g('P00875-05', '- 0 0 - 0', 'D', 'Order and succession weak: Alfaya and Soriya almamys deposed each other by force.', '秩序与更替弱：阿尔法亚与索里亚两系阿尔马米以武力相废。', 'D2', *K)
g('P00327-07', '- 0 0 - 0', 'D', 'Order and succession weak: Ang Chan II\'s brothers rose with Siamese troops (1811–1812); Siam and Vietnam fought over the kingdom.', '秩序与更替弱：安赞二世诸弟借暹罗兵起事（1811—1812年）；暹越争夺其国。', 'D2', *K)
g('P02054-05', '0 0 0 0 0', 'C', 'All five tests ordinary: officials governed the right-bank remainder for an elector in exile.', '五项皆一般：选侯流亡，官员治理右岸余地。', 'D1', 'a rump governed in order is C.', '余地秩序维持者评C。')
g('P02263-04', '- 0 0 0 0', 'C', 'Order weak: Usman dan Fodio\'s jihad from 1804 ended with the fall of Alkalawa (1808); other tests ordinary.', '秩序弱：1804年起奥斯曼·丹·福迪奥圣战，以阿尔卡拉瓦陷落（1808年）告终；他项一般。', 'D4', 'Order weak with total -1: C; repression is not a test.', '秩序弱而合计-1：评C；镇压非检验。')
g('P00897-05', '+ + 0 0 0', 'B', 'Order: peace in the kongsi lands; administration: tiered officers and taxes under elected heads.', '秩序：公司地界安定；行政：推选之首领下设分级官员与赋税。', 'D5', 'Grade kept on Order and Administration.', '依秩序与行政维持。')
g('P02377-02', '0 0 0 + 0', 'C', 'Succession: kings elected by rule; tributary states held; other tests ordinary.', '更替：依制选王；属国维持；他项一般。', 'D5', *R_FORM)
g('P02265-04', '- 0 0 - -', 'D', 'Order, succession and integration weak: civil war divided the kingdom under Fulani kingmakers.', '秩序、更替与整合弱：内战分裂王国，富拉尼人左右王位。', 'D2', *K)
g('P00903-04', '0 0 0 0 -', 'C', 'Integration weak: princes as provincial governors, territory under state control about two-thirds (V-Dem); capacity middling (38th pct).', '整合弱：诸王子任省督，国家控制领土约三分之二（V-Dem）；能力居中（第38百分位）。', 'D6', 'Integration weak, no strong test: total -1, C.', '整合弱而无强项：合计-1，评C。', V)
g('P02057-04', '0 0 0 - 0', 'C', 'Succession weak: pro-French and pro-Austrian factions; the French invasion (1799) ended the phase.', '更替弱：亲法与亲奥派相争；法军入侵（1799年）为阶段终点。', 'D1', *R_NOD)
g('P00911-03', '0 0 0 0 0', 'C', 'All five tests ordinary: Ranjit Singh brought the misl chiefs into his service while uniting Punjab.', '五项皆一般：兰吉特·辛格统一旁遮普，收编诸米斯尔首领。', 'D4', *R_LAB)

# ---------------- Governance, 1800-1914 (V-Dem capacity index = mean of fiscal and merit percentiles; T = territory controlled)
g('P00681-09', '0 - 0 0 0', 'C', 'Administration weak: offices sold, tax administration corrupt; order ordinary: Hong Gyeong-rae\'s rising (1811); successions orderly.', '行政弱：卖官，三政紊乱；秩序一般：洪景来起事（1811年）；传承有序。', 'D3', 'consort-clan rule counts through Administration; Order not weak, total -1.', '外戚执政经行政计入；秩序不弱，合计-1。', V)
g('P00865-06', '0 0 0 - -', 'C', 'Succession and integration weak: famas in short succession, fiefs drifting away; no civil war recorded.', '更替与整合弱：法马频易，封地离散；无内战记录。', 'D1', 'total -2 but Order not weak: C (G8.3).', '合计-2而秩序不弱，评C（G8.3）。')
g('P00600-08', '+ 0 + 0 -', 'C', 'Law: the Digest of Laws (1832–1833); order at home, the Decembrists put down; integration weak: Polish rising (1830–1831); capacity 43rd pct.', '法令：《法律汇编》（1832年）；境内安定，平十二月党人；整合弱：波兰起义；能力第43百分位。', 'D6', 'total +1: C; the police state counts only through the tests.', '合计+1：评C；警察国家仅经检验计入。', V)
g('P00917-11', '+ + + 0 0', 'B', 'Order: the realm reunited and at peace; administration: land registers; law: the Gia Long code (1815); the north under a governor-general.', '秩序：国土重归统一而安定；行政：地簿；法令：《嘉隆律》（1815年）；北城由总镇治理。', 'D6', 'Integration ordinary (Bắc Thành under its own governor-general): +3, B.', '整合一般（北城由总镇自治）：+3，评B。', V)
g('P00679-13', '0 0 0 0 -', 'C', 'Integration weak: trading magnates drained royal authority; no civil war recorded.', '整合弱：贸易巨商削弱王权；无内战记录。', 'D1', *R_NOD)
g('P00895-09', '+ + + + 0', 'A', 'Administration: decennial census and federal courts; law: contracts and property secure; succession: every transfer by election; no civil war.', '行政：十年一次人口普查与联邦法院；法令：契约与财产有保障；更替：每次权力交接皆依选举；无内战。', 'D5', 'four strong, none weak keep A; elections count only through Succession.', '四强无弱，维持A；选举仅经更替计入。', V)
g('P00918-01', '0 0 0 0 0', 'C', 'All five tests ordinary: three years of an elector\'s rule before Napoleon\'s conquest.', '五项皆一般：拿破仑征服前选侯统治三年。', 'D4', *R_LAB)
g('P00726-05', '0 + + 0 0', 'B', 'Administration: capacity 94th pct (V-Dem); law: the General Civil Code (1811); the French occupations of Vienna external.', '行政：能力第94百分位（V-Dem）；法令：《普通民法典》（1811年）；法军占领维也纳属外敌。', 'D6', 'Grade kept on Administration and Law; war with France is not internal disorder.', '依行政与法令维持；对法战争并非内乱。', V)
g('P02260-03', '0 0 0 - -', 'C', 'Succession and integration weak: three askias dividing the realm with short reigns; no civil war recorded.', '更替与整合弱：三阿斯基亚分治，在位短暂；无内战记录。', 'D1', 'total -2 but Order not weak: C (G8.3).', '合计-2而秩序不弱，评C（G8.3）。')
g('P00660-06', '- - 0 0 -', 'D', 'Institutions in name only: the Senate under French command until the republic was abolished (1808).', '机构名存实亡：元老院受法军节制，至共和国被废（1808年）。', 'D2', *K)
g('P00894-02', '0 0 0 - 0', 'C', 'Succession weak: almamys made and unmade by the electors; order held.', '更替弱：选举人废立阿尔马米；秩序维持。', 'D1', *R_NOD)
g('P00933-06', '0 0 0 0 +', 'C', 'Integration: New Württemberg\'s lands joined to the kingdom; capacity 32nd pct; other tests ordinary.', '整合：新符腾堡并入王国；能力第32百分位；他项一般。', 'D4', *R_LAB, V)
g('P00528-14', '0 - 0 0 0', 'C', 'Administration weak: capacity 18th pct; the court governed from Rio while British officers ran Lisbon; the French invasions external.', '行政弱：能力第18百分位；朝廷在里约执政，英国军官治里斯本；法军入侵属外敌。', 'D1', 'foreign invasion is not internal disorder; total -1.', '外敌入侵并非内乱；合计-1。', V)
g('P00780-06', '+ + + + +', 'A', 'Administration: Stein–Hardenberg reforms, the Zollverein (1834); law: the Allgemeines Landrecht; order and succession unbroken to 1848.', '行政：施泰因—哈登贝格改革、关税同盟；法令：《普鲁士一般邦法》；至1848年秩序传承未断。', 'D6', 'five strong keep A; the V-Dem territory figure reflects the post-1815 partition coding, not disorder.', '五项皆强，维持A；V-Dem领土数值反映1815年后之编码，并非失序。', V)
g('P00899-05', '+ - 0 0 0', 'C', 'Order: stable kings, the Lao rising (1826–1828) put down; administration weak: capacity 15th pct.', '秩序：诸王安定，平老挝起事（1826—1828年）；行政弱：能力第15百分位。', 'D6', 'total 0: C.', '合计0：评C。', V)
g('P02267-05', '- 0 0 - 0', 'D', 'Order and succession weak: short reigns contested by arms.', '秩序与更替弱：在位短暂，以兵争位。', 'D2', *K)
g('P00792-08', '+ + 0 0 0', 'B', 'Order: the highlands at peace; administration: provincial governors, a trained army, written Malagasy and schools.', '秩序：高地安定；行政：省督、新式军队、马达加斯加文字与学校。', 'D6', 'Grade kept on Order and Administration; conquered coasts are beyond the core.', '依秩序与行政维持；所征沿海非核心。', V)
g('P00938-01', '- - 0 0 -', 'D', 'Order and integration weak: royalist risings and the 1812 earthquake broke the republic; capitulation at San Mateo.', '秩序与整合弱：保王派起事与1812年地震致共和国崩溃；圣马特奥投降。', 'D2', *K)
g('P00939-01', '0 + + 0 0', 'B', 'Administration: a working fiscal and plantation administration, the Citadelle built; law: the Code Henry (1812).', '行政：财政与种植园管理有效，筑城堡；法令：《亨利法典》（1812年）。', 'D4', 'Administration and Law strong; absolute monarchy is a label.', '行政与法令为强；绝对君主为标签。')
g('P00878-05', '0 0 0 0 0', 'C', 'All five tests ordinary: a parliament on the British model under British protection for four years.', '五项皆一般：英国保护下仿英式议会四年。', 'D5', *R_FORM)
g('P00918-06', '0 0 0 0 0', 'C', 'All five tests ordinary: the restored elector governed without a constitution; the riots of 1830 ended the phase.', '五项皆一般：复辟选侯无宪而治；1830年骚乱为阶段终点。', 'D1', *R_NOD)
g('P00950-01', '0 0 0 0 0', 'C', 'All five tests ordinary: two years of the sovereign prince under the 1814 constitution.', '五项皆一般：1814年宪法下主权亲王治国两年。', 'D6', *R_LAB, V)
g('P01433-01', '- - 0 0 -', 'D', 'Order and integration weak: the War to the Death; royalist armies held much of the country.', '秩序与整合弱：殊死之战；保王军据国土大半。', 'D2', *K)
g('P01984-01', '+ 0 0 0 0', 'C', 'Order: Mir Muhammad united Soran with a standing army and a mint; other tests ordinary.', '秩序：米尔·穆罕默德以常备军与铸币统一索兰；他项一般。', 'D4', *R_LAB)
g('P02419-01', '- - 0 0 -', 'D', 'Order and integration weak: civil war with the United Provinces and royalist risings.', '秩序与整合弱：与联合省内战，保王派起事。', 'D2', *K)
g('P00579-16', '0 - - 0 0', 'C', 'Administration weak: capacity 26th pct, a bankrupt treasury; law weak: persecution of liberals; pronunciamientos failed until 1820.', '行政弱：能力第26百分位，国库破产；法令弱：迫害自由派；1820年前政变皆败。', 'D3', 'total -2 but Order not weak: C (G8.3).', '合计-2而秩序不弱，评C（G8.3）。', V)
g('P00702-04', '0 0 + 0 0', 'C', 'Law: Charles Albert\'s codes (1837); revolts of 1821 and 1831 put down; capacity 66th pct.', '法令：卡洛·阿尔贝托诸法典（1837年）；平1821、1831年起事；能力第66百分位。', 'D4', *R_LAB, V)
g('P00725-04', '0 0 0 0 0', 'C', 'All five tests ordinary: the 1831 rising put down; capacity 60th pct.', '五项皆一般：平1831年起事；能力第60百分位。', 'D4', *R_LAB, V)
g('P00877-03', '0 0 0 0 0', 'C', SIM[0], SIM[1], 'D4', *R_LAB)
g('P00950-06', '+ + 0 0 0', 'B', 'Order: peace until the Belgian revolution (1830); administration: canals, the Société Générale and schools under William I.', '秩序：比利时革命（1830年）前安定；行政：威廉一世兴运河、通用公司与学校。', 'D6', 'Grade kept on Order and Administration; the 1830 revolt ends the phase (G8.1).', '依秩序与行政维持；1830年起事为阶段终点（G8.1）。', V)
g('P00952-04', '0 0 0 0 0', 'C', 'All five tests ordinary: the estates\' constitution of 1755 kept; capacity 53rd pct; no disorder.', '五项皆一般：沿用1755年等级宪法；能力第53百分位；无失序。', 'D1', *R_NOD, V)
g('P00953-05', '0 0 - 0 +', 'C', 'Integration: six districts added (1833); law weak: Miloš\'s arbitrary rule provoked risings (1825, 1835).', '整合：增六区（1833年）；法令弱：米洛什专断，引发起事（1825、1835年）。', 'D4', *R_LAB)
g('P02337-03', '0 0 0 0 -', 'C', 'Integration weak: the lords autonomous as royal prestige declined; Bobangi wars external.', '整合弱：王权衰微，领主自治；博班吉战争属外敌。', 'D1', *R_NOD)
g('P00892-12', '0 0 - - 0', 'C', 'Law and succession weak: Thapa and Pande ministers fell and were killed; order held; capacity 24th pct.', '法令与更替弱：塔帕与潘德诸相失势被杀；秩序维持；能力第24百分位。', 'D3', 'total -2 but Order not weak: C (G8.3).', '合计-2而秩序不弱，评C（G8.3）。', V)
g('P00836-07', '0 0 0 0 0', 'C', 'All five tests ordinary: the dewan governed while the Chogyal stayed in Tibet; British pressure external.', '五项皆一般：国王居西藏，由德万执政；英国压力属外部。', 'D1', *R_NOD)
g('P00951-01', '0 0 0 0 0', 'C', SIM[0], SIM[1], 'D4', *R_LAB)
g('P01800-01', '0 0 0 0 -', 'C', 'Integration weak: four brothers shared and disputed Kandahar; no civil war recorded.', '整合弱：四兄弟分治并相争坎大哈；无内战记录。', 'D1', *R_NOD)
g('P02291-03', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P00924-05', '+ + 0 0 0', 'B', 'Order: peasant revolts put down, the country held; administration: centralised revenue, monopolies, schools and a conscript army.', '秩序：平定农民起义，全境掌控；行政：集中财政、专营、学校与征兵军。', 'D6', 'Grade kept on Order and Administration; V-Dem territory counts Sudan and Syria.', '依秩序与行政维持；V-Dem领土数值含苏丹与叙利亚。', V)
g('P02420-01', '0 0 0 0 0', 'C', 'All five tests ordinary: an elected junta under provisional rules for two years.', '五项皆一般：推选之执政团依临时规章治理两年。', 'D4', *R_LAB)
g('P00579-18', '0 - - 0 0', 'C', 'Administration weak: capacity 22nd pct; law weak: purges of liberals; the Agraviados\' revolt (1827) put down.', '行政弱：能力第22百分位；法令弱：清洗自由派；平"不满者"起事（1827年）。', 'D3', 'total -2 but Order not weak: C (G8.3).', '合计-2而秩序不弱，评C（G8.3）。', V)
g('P02356-03', '- 0 0 - 0', 'D', 'Order and succession weak: succession quarrels and war with Said bin Sultan opened Fort Jesus to Oman.', '秩序与更替弱：继承之争与赛义德·本·苏尔坦之战致耶稣堡落入阿曼。', 'D2', *K)
g('P01640-03', '0 0 0 0 -', 'C', 'Integration weak: five districts acted on their own; no civil war recorded.', '整合弱：五县各自为政；无内战记录。', 'D1', *R_NOD)
g('P00960-03', '- 0 0 0 -', 'D', 'Order and integration weak: Córdova\'s revolt (1829) and Venezuela\'s secession broke Gran Colombia.', '秩序与整合弱：科尔多瓦起事（1829年）与委内瑞拉分离致大哥伦比亚瓦解。', 'D2', *K)
g('P00989-06', '+ 0 + 0 0', 'B', 'Order: eight years without revolt; law: the Santa Cruz codes (1831), the first in Spanish America.', '秩序：八年无叛乱；法令：圣克鲁斯诸法典（1831年），西属美洲之首。', 'D6', 'Grade kept on Order and Law.', '依秩序与法令维持。', V)
g('P00842-05', '- 0 0 - 0', 'D', 'Order and succession weak: the succession war and kingmaker indunas, ended by the Kololo conquest.', '秩序与更替弱：继承战争，权臣废立，终为科洛洛人征服。', 'D2', *K)
g('P02298-03', '0 0 0 - 0', 'C', 'Succession weak: strife with the Annie Pepple house; the king deported by the British (1854).', '更替弱：与安妮·佩普尔家族相争；国王为英人流放（1854年）。', 'D1', *R_NOD)
g('P00959-09', '+ 0 + + 0', 'B', 'Order: the Portalian state held; law: Bello\'s Civil Code (1855); succession: decennial presidencies; risings of 1851 and 1859 put down.', '秩序：波塔莱斯体制稳固；法令：贝略《民法典》（1855年）；更替：十年一任；平两次起事。', 'D5', 'Grade kept on Order, Law and Succession.', '依秩序、法令与更替维持。', V)
g('P00979-08', '0 + + 0 0', 'B', 'Administration: ministries, nomoi and courts built by the regency; law: codes of 1834; order ordinary: brigandage.', '行政：摄政建立诸部、州郡与法院；法令：1834年诸法典；秩序一般：盗匪。', 'D4', 'Administration and Law strong; absolutism is a label.', '行政与法令为强；专制为标签。', V)
g('P00844-03', '- - 0 - -', 'D', 'Institutions in name only: a headless state, the houses submitting one by one.', '机构名存实亡：国无首领，诸家族相继臣服。', 'D2', *K)
g('P00704-06', '- 0 0 - -', 'D', 'Order and succession weak: the title seized by force, the last Kalonga killed amid Yao and Ngoni raids.', '秩序与更替弱：王号以武力夺取，末代卡隆加于尧人与恩戈尼人袭扰中被杀。', 'D2', *K)
g('P00852-06', '0 0 - 0 0', 'C', 'Law weak: the constitution revoked (1837), the Göttingen Seven dismissed; order held.', '法令弱：废除宪法（1837年），解聘哥廷根七教授；秩序维持。', 'D1', *R_NOD, V)
g('P01002-04', '0 0 + 0 0', 'C', 'Law: the General Code (1841); order held; capacity 23rd pct; Morazán\'s invasion (1842) ended the phase.', '法令：《通用法典》（1841年）；秩序维持；能力第23百分位；莫拉桑入侵（1842年）为阶段终点。', 'D3', 'dictatorship is a label; total +1, C.', '独裁为标签；合计+1，评C。', V)
g('P00621-12', '0 0 + 0 -', 'C', 'Law: Tanzimat codes and the Mecelle; integration weak: Serbia and the Principalities autonomous, territory 60 % (V-Dem); capacity 37th pct.', '法令：坦志麦特诸法与《民法典》；整合弱：塞尔维亚与两公国自治，控制领土60%；能力第37百分位。', 'D6', 'total 0: C.', '合计0：评C。', V)
g('P00866-06', '- 0 0 - 0', 'D', 'Order and succession weak: faamas in rapid succession under tondjon leaders until al-Hajj Umar.', '秩序与更替弱：通戎首领左右下法马频易，至哈吉·乌马尔。', 'D2', *K)
g('P00964-05', '0 0 + 0 +', 'B', 'Law: the criminal (1830) and commercial (1850) codes; integration: the empire held together; order ordinary: Farrapos and Praieira revolts.', '法令：刑法典（1830年）与商法典（1850年）；整合：帝国统一；秩序一般：法拉波斯等起事。', 'D6', 'Grade kept on Law and Integration.', '依法令与整合维持。', V)
g('P00924-06', '+ 0 + 0 0', 'B', 'Order: internal peace under Abbas and Said; law: the land law of 1858; capacity 50th pct.', '秩序：阿拔斯与赛义德时境内安定；法令：1858年土地法；能力第50百分位。', 'D6', 'Grade kept on Order and Law; V-Dem territory counts the Sudan.', '依秩序与法令维持；V-Dem领土数值含苏丹。', V)
g('P00965-07', '0 0 0 0 +', 'C', 'Integration: Kandahar (1855) and Herat (1863) rejoined under sons as governors; capacity 50th pct.', '整合：坎大哈（1855年）与赫拉特（1863年）复归，诸子任总督；能力第50百分位。', 'D6', 'only Integration strong: total +1, C.', '仅整合为强：合计+1，评C。', V)
g('P01801-03', '0 0 0 0 0', 'C', 'All five tests ordinary: Murad Beg\'s heirs held Kunduz until Afghanistan took it (1859).', '五项皆一般：穆拉德伯克之后人据昆都士，至1859年为阿富汗所取。', 'D1', *R_NOD)
g('P00849-03', '0 0 0 0 -', 'C', 'Integration weak: the imamate divided; no civil war recorded.', '整合弱：伊玛目国分裂；无内战记录。', 'D1', *R_NOD)
g('P01010-05', '0 0 0 0 -', 'C', 'Integration weak: the Volksraad and Potgieter feuded; no civil war in the phase.', '整合弱：人民议会与波特吉特相争；本阶段无内战。', 'D1', *R_NOD)
g('P02289-04', '- 0 0 - 0', 'D', 'Order and succession weak: rapid changes of regime through the civil wars.', '秩序与更替弱：内战中政权频易。', 'D2', *K)
g('P00943-04', '0 + 0 0 0', 'C', 'Administration: capacity 88th pct (V-Dem); the duke driven out by the 1848 revolution, which ends the phase.', '行政：能力第88百分位（V-Dem）；1848年革命逐公爵，为阶段终点。', 'D1', 'the revolution is the phase boundary (G8.1); total +1.', '革命为阶段边界（G8.1）；合计+1。', V)
g('P00870-08', '0 + + + +', 'A', 'Administration and law: Cavour\'s reforms and the Siccardi laws; succession orderly (1849); integration: Italy unified (1859–1861).', '行政与法令：加富尔改革与西卡尔迪法；更替有序（1849年）；整合：统一意大利。', 'D5', 'four strong, none weak keep A; parliament earns nothing as such.', '四强无弱，维持A；议会本身不计分。')
g('P00895-10', '0 0 + + 0', 'B', 'Law: federal courts; succession: elections held by rule to 1860; order ordinary: Bleeding Kansas; secession ends the phase.', '法令：联邦法院；更替：至1860年依制选举；秩序一般：堪萨斯内乱；南方脱离为阶段终点。', 'D6', 'Grade kept on Law and Succession; secession is the phase boundary.', '依法令与更替维持；脱离为阶段边界。', V)
g('P00903-02', '+ 0 0 0 -', 'C', 'Order: the Babi risings put down, then decades of peace; integration weak: tribes beyond control, territory 68 % (V-Dem); capacity 30th pct.', '秩序：平巴布派起事，后数十年安定；整合弱：部落失控，控制领土68%（V-Dem）；能力第30百分位。', 'D6', 'total 0: C.', '合计0：评C。', V)
g('P00952-02', '0 0 0 0 0', 'C', 'All five tests ordinary: two years of an elected chamber before the estates returned.', '五项皆一般：民选议会两年，后等级会议复辟。', 'D5', *R_FORM, V)
g('P01001-01', '0 + + 0 0', 'B', 'Administration: capacity 86th pct (V-Dem); law: the codes; order ordinary: the June Days (1848); the 1851 coup ends the phase.', '行政：能力第86百分位；法令：诸法典；秩序一般：六月起义；1851年政变为阶段终点。', 'D6', 'Grade kept on Administration and Law.', '依行政与法令维持。', V)
g('P02363-02', '- 0 0 - -', 'D', 'Order, succession and integration weak: regents, a contested succession and the division of the kingdom.', '秩序、更替与整合弱：摄政、争位与王国分裂。', 'D2', *K)
g('P00943-03', '0 + - 0 0', 'C', 'Administration: capacity 87th pct; law weak: martial law under Charles III; his murder (1854) did not break the state.', '行政：能力第87百分位；法令弱：查理三世戒严；其遇刺（1854年）未致国裂。', 'D4', *R_LAB, V)
g('P01010-06', '0 - 0 0 -', 'C', 'Administration and integration weak: four commandants and a weak centre; no civil war in the phase.', '行政与整合弱：四司令官，中枢薄弱；本阶段无内战。', 'D1', 'total -2 but Order not weak: C (G8.3).', '合计-2而秩序不弱，评C（G8.3）。')
g('P00918-04', '0 - 0 0 0', 'C', 'Administration weak: officers resigned en masse in the 1850 crisis; federal troops restored the government.', '行政弱：1850年危机中官员集体辞职；联邦军队恢复政府。', 'D1', *R_NOD)
g('P00952-03', '0 0 0 0 0', 'C', 'All five tests ordinary: the estates\' constitution restored; capacity 49th pct; no disorder.', '五项皆一般：恢复等级宪法；能力第49百分位；无失序。', 'D1', *R_NOD, V)
g('P00964-03', '+ 0 0 + +', 'B', 'Order: no revolt after 1850; succession: ministries alternated by rule; integration: the whole empire held.', '秩序：1850年后无叛乱；更替：内阁依制轮替；整合：全境掌控。', 'D5', 'Grade kept on Order, Succession and Integration; capacity 60th pct.', '依秩序、更替与整合维持；能力第60百分位。', V)
g('P00899-06', '+ - 0 0 0', 'C', 'Order: internal peace; administration weak: capacity 21st pct; treaty diplomacy kept Siam independent.', '秩序：境内安定；行政弱：能力第21百分位；条约外交保全独立。', 'D6', 'total 0: C.', '合计0：评C。', V)
g('P00990-07', '+ 0 0 0 0', 'C', 'Order: Carrera pacified the country; capacity 72nd pct; succession to Cerna (1865) orderly.', '秩序：卡雷拉平定全国；能力第72百分位；1865年传位塞尔纳有序。', 'D3', 'dictatorship is a label; total +1.', '独裁为标签；合计+1。', V)
g('P00758-07', '- 0 0 - 0', 'D', 'Order and succession weak: eleven kings in 35 years, then the Chokwe incursions.', '秩序与更替弱：三十五年十一王，继以乔奎人侵入。', 'D2', *K)
g('P00788-06', '0 0 0 0 0', 'C', 'All five tests ordinary: capacity 74th pct; the 1859 revolution ends the phase.', '五项皆一般：能力第74百分位；1859年革命为阶段终点。', 'D4', *R_LAB, V)
g('P02392-01', '0 0 0 0 0', 'C', 'Limited evidence; a landdrost and a few hundred families; no disorder recorded (G5).', '证据有限；一名地方长官与数百户；未见失序（G5）。', 'D1', *R_NOD)
g('P00999-17', '0 - 0 0 0', 'C', 'Administration weak: capacity 26th pct; the Puebla risings put down; the Reform War began at the end.', '行政弱：能力第26百分位；平普埃布拉起事；改革战争始于末期。', 'D6', 'total -1: C; the constitution earns nothing as such.', '合计-1：评C；宪法本身不计分。', V)
g('P00986-09', '+ - 0 + -', 'C', 'Order and succession: peaceful four-year transfers; administration weak: capacity 22nd pct; integration weak: the Mosquito Coast outside control.', '秩序与更替：四年一任和平交接；行政弱：能力第22百分位；整合弱：莫斯基托海岸失控。', 'D6', 'total 0: C.', '合计0：评C。', V)
g('P00754-07', '- 0 0 0 -', 'D', 'Order and integration weak: Maba\'s jihad took most of the kingdom.', '秩序与整合弱：马巴圣战夺国土大半。', 'D2', *K)
g('P00845-10', '0 0 0 0 -', 'C', 'Integration weak: the bilad al-siba beyond control, territory 63 % (V-Dem); Hassan I\'s tax expeditions; Tetouan war external.', '整合弱："化外之地"失控，控制领土63%（V-Dem）；哈桑一世征税巡行；得土安之战属外敌。', 'D6', 'total -1: C.', '合计-1：评C。', V)
g('P00894-04', '0 0 0 0 0', 'C', 'All five tests ordinary: provinces lost to French annexation, an outside power.', '五项皆一般：诸省为法国吞并，属外力。', 'D1', 'losing land to an outside power is not internal disorder.', '失地于外力并非内乱。')
g('P00927-10', '0 0 0 0 0', 'C', 'All five tests ordinary: Salnave\'s rising (1865) put down; capacity 46th pct.', '五项皆一般：平萨尔纳夫起事（1865年）；能力第46百分位。', 'D4', *R_LAB, V)
g('P02267-06', '0 0 0 0 0', 'C', *TRIB, 'D1', *R_TRIB)
g('P00895-11', '- + 0 + -', 'C', 'Order and integration weak: the Confederacy\'s rival government; administration: income tax and national banks; succession: the 1864 election held.', '秩序与整合弱：南方邦联另立政府；行政：所得税与国民银行；更替：1864年如期选举。', 'D6', 'Order weak caps the grade at C (G8.3).', '秩序弱，至多评C（G8.3）。', V)
g('P00948-02', '+ 0 0 0 0', 'C', 'Order: fifty years of peace in a small principality; other tests ordinary.', '秩序：小公国五十年安定；他项一般。', 'D4', *R_LAB)
g('P00959-10', '+ 0 + + 0', 'B', 'Order: peace at home; law: the Civil Code; succession: presidents elected by rule; the 1891 civil war ends the phase.', '秩序：境内安定；法令：民法典；更替：依制选总统；1891年内战为阶段终点。', 'D5', 'Grade kept on Order, Law and Succession.', '依秩序、法令与更替维持。', V)
g('P00979-02', '0 0 0 + +', 'B', 'Succession: governments by parliamentary confidence (1875); integration: the Ionian Islands (1864) and Thessaly (1881) joined.', '更替：依议会信任组阁（1875年）；整合：并入伊奥尼亚群岛（1864年）与色萨利（1881年）。', 'D5', 'Grade kept on Succession and Integration.', '依更替与整合维持。', V)
g('P02311-04', '- - 0 0 -', 'D', 'Order and integration weak: the marabout wars; the king in exile at Bathurst.', '秩序与整合弱：马拉布战争；国王流亡巴瑟斯特。', 'D2', *K)
g('P00792-11', '+ 0 + 0 0', 'B', 'Order: Rainilaiarivony\'s stable government; law: the Code of 305 Articles (1881); ministries (1881).', '秩序：赖尼莱亚里沃尼政府稳定；法令：《三百零五条法典》（1881年）；设诸部（1881年）。', 'D6', 'Grade kept on Order and Law; V-Dem territory counts unconquered coasts.', '依秩序与法令维持；V-Dem领土数值含未征服之沿海。', V)
g('P00924-07', '+ 0 + 0 0', 'B', 'Order: internal peace; law: the Mixed Courts (1875); railways and the Suez Canal; debt brought foreign control (1876–1878).', '秩序：境内安定；法令：混合法庭（1875年）；铁路与苏伊士运河；债务致外国共管。', 'D4', 'Order and Law strong; absolutism is a label.', '秩序与法令为强；专制为标签。')
g('P00965-08', '- + 0 - 0', 'C', 'Order and succession weak: civil war with his brothers (1863–1868); administration: cabinet, standing army and post after 1869.', '秩序与更替弱：与诸兄弟内战（1863—1868年）；行政：1869年后设内阁、常备军与邮政。', 'D6', 'Order weak with total -1: C.', '秩序弱而合计-1：评C。', V)
g('P00842-06', '0 0 0 0 0', 'C', 'All five tests ordinary: Sipopa restored the kingship; despotism counts only through Law.', '五项皆一般：西波帕复辟王权；暴政仅经法令计入。', 'D4', *R_LAB)
g('P01027-06', '0 + + 0 0', 'B', 'Administration: the land reform (1864) and secularised monastic estates; law: the Civil Code (1865); two years read on what they show.', '行政：土地改革（1864年）与修道院地产收归国有；法令：民法典（1865年）；二年短阶段就所见判断。', 'D4', 'Administration and Law strong; rule by decree is a form.', '行政与法令为强；以敕令治国属形式。')
g('P01551-01', '- 0 0 - 0', 'D', 'Order and succession weak: four sultans in a year and a half, each killing his predecessor.', '秩序与更替弱：一年半四易苏丹，后者皆杀前者。', 'D2', *K)
g('P00895-12', '0 0 0 0 0', 'C', 'Order ordinary: paramilitary violence in the South; succession: the disputed 1876 election settled; capacity 47th pct.', '秩序一般：南方准军事暴力；更替：1876年争议选举得以解决；能力第47百分位。', 'D5', 'no strong test: total 0; elections earn nothing as such.', '无强项：合计0；选举本身不计分。', V)
g('P00971-09', '0 0 0 0 0', 'C', 'All five tests ordinary: Flores governed provisionally; the Paraguayan War external; his murder (1868) ends the phase.', '五项皆一般：弗洛雷斯临时执政；巴拉圭战争属外敌；其遇刺（1868年）为阶段终点。', 'D3', *R_LAB, V)
g('P00999-03', '0 - + 0 0', 'C', 'Law: the Civil Code (1870); administration weak: capacity 28th pct; the La Noria rising (1871) put down.', '法令：民法典（1870年）；行政弱：能力第28百分位；平拉诺里亚起事（1871年）。', 'D5', 'total 0: C.', '合计0：评C。', V)
g('P02373-02', '- 0 0 - 0', 'D', 'Order and succession weak: family quarrels and dethronings in the Zambezi wars.', '秩序与更替弱：赞比西战争中家族争斗与废立。', 'D2', *K)
g('P00602-20', '0 - 0 - -', 'C', 'Succession weak: civil war for the throne (1868–1872); integration weak: vassal kings of Shewa and Gojjam; administration weak: capacity 12th pct.', '更替弱：争位内战（1868—1872年）；整合弱：绍阿与戈贾姆附庸王；行政弱：能力第12百分位。', 'D6', 'total -3 but Order not weak: C (G8.3).', '合计-3而秩序不弱，评C（G8.3）。', V)
g('P00899-02', '0 + + 0 +', 'B', 'Administration: ministries (1892) and the monthon system; law: courts and the penal code (1908); integration: tributaries brought under governors.', '行政：设部（1892年）与省制；法令：法院与刑法典（1908年）；整合：属地改设总督。', 'D6', 'three strong (+3): B; order ordinary with the 1902 risings; capacity 21st pct.', '三强（+3）：评B；1902年起事，秩序一般；能力第21百分位。', V)
g('P00993-07', '- 0 0 - 0', 'D', 'Order and succession weak: regency and the succession war.', '秩序与更替弱：摄政与继承战争。', 'D2', *K)
g('P02361-04', '- 0 0 - -', 'D', 'Order, succession and integration weak: kings made and unmade from Mazinde; the kingdom split.', '秩序、更替与整合弱：自马津德废立国王；王国分裂。', 'D2', *K)
g('P01002-08', '+ + + 0 0', 'B', 'Order: no revolt after 1870; administration: railway and schools (capacity 70th pct); law: the 1871 constitution, death penalty abolished (1882).', '秩序：1870年后无叛乱；行政：铁路与学校（能力第70百分位）；法令：1871年宪法，废死刑。', 'D4', 'Order, Administration and Law strong; dictatorship is a label.', '秩序、行政与法令为强；独裁为标签。', V)
g('P01008-03', '0 + + 0 0', 'B', 'Administration and law: the French state and codes; eight months ended by Sedan.', '行政与法令：法国国家机器与诸法典；八个月后止于色当。', 'D5', 'Grade kept on Administration and Law.', '依行政与法令维持。')
g('P01342-17', '+ - + 0 0', 'C', 'Order: the civil wars ended; law: codes of 1873; administration weak: capacity 26th pct.', '秩序：结束内战；法令：1873年诸法典；行政弱：能力第26百分位。', 'D4', 'total +1: C; autocracy is a label.', '合计+1：评C；专制为标签。', V)
g('P02268-04', '- 0 0 - 0', 'D', 'Order and succession weak: seven kings in sixteen years, by war.', '秩序与更替弱：十六年七王，以战争相代。', 'D2', *K)
g('P00990-10', '+ + + 0 0', 'B', 'Order: the country held; administration: capacity 71st pct, roads and schools; law: the Civil Code (1877).', '秩序：全国掌控；行政：能力第71百分位，道路与学校；法令：民法典（1877年）。', 'D4', 'Order, Administration and Law strong; dictatorship is a label.', '秩序、行政与法令为强；独裁为标签。', V)
g('P01651-01', '- 0 0 - -', 'D', 'Order and succession weak: rival kings and the civil war of 1886–1889 under foreign interference.', '秩序与更替弱：诸王并立，1886—1889年内战，外国干涉。', 'D2', *K)
g('P01036-02', '- 0 0 0 -', 'D', 'Order and integration weak: the Carlists held a rival state in the north.', '秩序与整合弱：卡洛斯派于北方另立政权。', 'D2', *K)
g('P00621-13', '0 0 0 0 -', 'C', 'Integration weak: territory 55 % (V-Dem), Balkan risings; the parliament earns nothing as such; constitution suspended (1878).', '整合弱：控制领土55%（V-Dem），巴尔干起事；议会本身不计分；宪法中止（1878年）。', 'D6', 'total -1: C.', '合计-1：评C。', V)
g('P00999-04', '+ + 0 0 +', 'B', 'Order: the Pax Porfiriana; administration: Limantour\'s balanced budgets and railways; integration: territory 96 % (V-Dem).', '秩序：波菲里奥和平；行政：利曼图尔平衡预算与铁路；整合：控制领土96%（V-Dem）。', 'D4', 'Order, Administration and Integration strong; managed re-elections are a form.', '秩序、行政、整合为强；操纵连任属形式。', V)
g('P00894-06', '0 0 0 - -', 'C', 'Succession and integration weak: almamys rarely chosen, power with strongmen; no civil war recorded.', '更替与整合弱：阿尔马米罕选，权归强人；无内战记录。', 'D1', 'total -2 but Order not weak: C (G8.3).', '合计-2而秩序不弱，评C（G8.3）。')
g('P00853-03', '0 0 0 0 -', 'C', 'Integration weak: the clans drifting away; no civil war recorded.', '整合弱：诸氏族离散；无内战记录。', 'D1', *R_NOD)
g('P01011-02', '+ - + 0 0', 'C', 'Order: stable princely rule; law: the General Property Code (1888); administration weak: capacity 20th pct.', '秩序：亲王统治稳定；法令：《财产通则》（1888年）；行政弱：能力第20百分位。', 'D4', 'total +1: C.', '合计+1：评C。', V)
g('P02316-04', '0 0 0 0 -', 'C', 'Integration weak: subject peoples broke away; Samori\'s attacks external.', '整合弱：属民离叛；萨摩里进攻属外敌。', 'D1', *R_NOD)
g('P02300-04', '- - 0 - 0', 'D', 'Institutions in name only: a decade without a king; the Akassa raid (1895) ends the phase.', '机构名存实亡：十年无王；阿卡萨袭击（1895年）为阶段终点。', 'D2', *K)
g('P02400-02', '0 0 0 - 0', 'C', 'Succession weak: the succession quarrel; the Nama war and German treaties external.', '更替弱：继承之争；纳马战争与德国条约属外部。', 'D1', *R_NOD)
g('P01040-07', '0 0 - 0 0', 'C', 'Law weak: the constitution suspended; Russian generals governed; capacity 63rd pct; two years.', '法令弱：宪法中止；俄国将军执政；能力第63百分位；二年。', 'D1', *R_NOD, V)
g('P02312-02', '0 0 0 0 0', 'C', 'All five tests ordinary: Musa Molo ruled Fuladu, first behind the throne, then in his own name.', '五项皆一般：穆萨·莫洛治富拉杜，先居幕后，后自主。', 'D4', *R_LAB)
g('P02394-01', '- - 0 0 0', 'D', 'Administration weak: revenue by cattle raids; order weak: freebooters at war with the Barolong.', '行政弱：以劫掠牲畜为财；秩序弱：自由佣兵与巴罗隆人交战。', 'D2', *K)
g('P00947-05', '+ 0 + + 0', 'B', 'Order: peace; law: courts; succession: cabinets by parliamentary confidence from 1884.', '秩序：安定；法令：法院；更替：1884年起依议会信任组阁。', 'D5', 'Grade kept on Order, Law and Succession.', '依秩序、法令与更替维持。')
g('P02405-02', '0 0 0 - 0', 'C', 'Succession weak: two kings divided the kingdom; no civil war recorded.', '更替弱：二王分治；无内战记录。', 'D1', *R_NOD)
g('P01040-02', '0 + 0 - +', 'C', 'Administration: railways and ministries (capacity 61st pct); integration: Eastern Rumelia joined (1885); succession weak: the 1886 coup.', '行政：铁路与诸部（能力第61百分位）；整合：并东鲁米利亚（1885年）；更替弱：1886年政变。', 'D4', 'total +1: C.', '合计+1：评C。', V)
g('P02342-01', '0 - 0 0 -', 'C', 'Administration and integration weak: river posts run from Brussels; most of the claimed land outside control.', '行政与整合弱：由布鲁塞尔管理沿河据点；所主张之地大半失控。', 'D1', 'total -2 but Order not weak: C (G8.3).', '合计-2而秩序不弱，评C（G8.3）。')
g('P00758-08', '- 0 0 0 -', 'D', 'Order and integration weak: the Chokwe occupied the capital; the king in the countryside.', '秩序与整合弱：乔奎人占据都城；国王避居乡间。', 'D2', *K)
g('P00906-13', '0 0 0 0 0', 'C', 'All five tests ordinary: the Wilcox rising (1889) put down; the 1893 overthrow ends the phase.', '五项皆一般：平威尔科克斯起事（1889年）；1893年政变为阶段终点。', 'D1', 'disfranchisement is political, not a test; no civil war.', '剥夺选举权属政治事实而非检验；无内战。')
g('P01026-06', '+ - - 0 0', 'C', 'Order kept; administration weak: capacity 15th pct, debt; law weak: Heureaux\'s terror.', '秩序维持；行政弱：能力第15百分位，负债；法令弱：厄罗之恐怖。', 'D4', 'total -1: C.', '合计-1：评C。', V)
g('P00602-21', '+ 0 0 0 +', 'B', 'Order: internal peace under Menelik; integration: the south under governors; first ministries (1907).', '秩序：孟尼利克时境内安定；整合：南方设总督；首设诸部（1907年）。', 'D6', 'Grade kept on Order and Integration; capacity 12th pct offset by the new ministries.', '依秩序与整合维持；新设诸部抵能力第12百分位。', V)
g('P01013-06', '+ 0 + + 0', 'B', 'Order: a decade of peace; law: Roman-Dutch courts; succession: presidents elected by rule.', '秩序：十年安定；法令：罗马—荷兰法法院；更替：依制选总统。', 'D5', 'Grade kept on Order, Law and Succession.', '依秩序、法令与更替维持。')
g('P01046-06', '0 0 0 0 0', 'C', 'All five tests ordinary: the provisional government ruled by decree to the 1891 constitution; capacity 53rd pct.', '五项皆一般：临时政府以敕令治国至1891年宪法；能力第53百分位。', 'D1', *R_NOD, V)
g('P02376-04', '- 0 0 - 0', 'D', 'Order and succession weak: kings killed or contested under Portuguese pressure; the 1902 revolt.', '秩序与更替弱：葡萄牙压力下国王被杀或遭争夺；1902年起事。', 'D2', *K)
g('P02342-02', '- - - 0 0', 'D', 'Administration weak: revenue by rubber quotas and hostages; law weak: terror; order weak: Batetela mutinies (1895, 1897).', '行政弱：以橡胶配额与人质聚敛；法令弱：恐怖；秩序弱：巴特特拉兵变（1895、1897年）。', 'D2', *K)
g('P00759-09', '0 0 0 0 0', 'C', 'All five tests ordinary: the court held Mora after losing Doulo.', '五项皆一般：失杜洛后朝廷据守莫拉。', 'D1', 'a rump held in order is C.', '余地秩序维持者评C。')
g('P00681-04', '0 + 0 0 0', 'C', 'Administration: the Gwangmu land survey (1898–1904); other tests ordinary; capacity 32nd pct.', '行政：光武量田（1898—1904年）；他项一般；能力第32百分位。', 'D4', *R_LAB, V)
g('P00990-12', '+ 0 - 0 0', 'C', 'Order kept for 22 years; law weak: Estrada Cabrera\'s terror; capacity 34th pct.', '秩序维持二十二年；法令弱：埃斯特拉达·卡夫雷拉之恐怖；能力第34百分位。', 'D3', 'total 0: C.', '合计0：评C。', V)
g('P01041-04', '- - 0 0 -', 'D', 'Institutions in name only: the Khalifa\'s fugitive government in Kordofan.', '机构名存实亡：哈里发流亡科尔多凡之政府。', 'D2', *K)
g('P00953-04', '0 0 0 + 0', 'C', 'Succession: cabinets by parliamentary rule; the occupation (1915–1918) and the government at Corfu; capacity 49th pct.', '更替：依议会规则组阁；被占领（1915—1918年），政府迁科孚；能力第49百分位。', 'D5', 'total +1: C.', '合计+1：评C。', V)
g('P00974-06', '0 + + 0 0', 'B', 'Administration: capacity 71st pct; law: courts; the government at Sainte-Adresse during the occupation.', '行政：能力第71百分位；法令：法院；被占领期间政府驻圣阿德雷斯。', 'D6', 'Grade kept on Administration and Law; occupation is external.', '依行政与法令维持；被占领属外敌。', V)
g('P00999-18', '- - 0 0 0', 'D', 'Order weak: Zapata\'s and Orozco\'s risings, the Decena Trágica; administration weak: capacity 21st pct.', '秩序弱：萨帕塔与奥罗斯科起事，悲剧十日；行政弱：能力第21百分位。', 'D6', 'Order weak and total -2: D by G8.3; free elections earn nothing as such.', '秩序弱且合计-2：依G8.3评D；自由选举本身不计分。', V)

# ---------------- Social welfare (D7): the stored fact kept, the G9 reading added
s('P00722-01', 'C', 'Slave raiding and a slave-exporting economy; before 1800 this counts against B and A only (G9.1).',
  '掠奴与以奴隶输出为业之经济；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00367-14', 'C', 'Perpetual serfdom imposed after 1514; before 1800 this counts against B and A only (G9.1).',
  '1514年后强加永久农奴制；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02097-06', 'C', 'Executions, iconoclasm, sack of Antwerp and mass emigration; no famine or mass-death share recorded (G9, G9.2).',
  '处决、破坏圣像、洗劫安特卫普与大规模移民；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P00801-06', 'C', 'Slave raiding and sale to the Atlantic trade; before 1800 this counts against B and A only (G9.1).',
  '掠奴并售予大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P01970-01', 'C', 'Princes selling their own subjects as slaves; before 1800 this counts against B and A only (G9.1).',
  '诸公贩卖本国臣民为奴；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00722-04', 'C', 'Slave raiding and a slave-exporting economy; before 1800 this counts against B and A only (G9.1).',
  '掠奴与以奴隶输出为业之经济；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00801-02', 'C', 'Slave raiding and sale to the Atlantic trade; before 1800 this counts against B and A only (G9.1).',
  '掠奴并售予大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00717-02', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P01969-03', 'C', 'Princes selling their own subjects as slaves; before 1800 this counts against B and A only (G9.1).',
  '诸公贩卖本国臣民为奴；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00600-05', 'C', 'Serfdom bound most peasants to their lords; before 1800 this counts against B and A only (G9.1).',
  '农奴制将多数农民束缚于领主；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00355-08', 'C', 'Protestants expelled; serfdom tightened; before 1800 this counts against B and A only (G9.1).',
  '驱逐新教徒；农奴制加紧；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02375-01', 'C', 'Slave raiding and sale to the Atlantic trade; before 1800 this counts against B and A only (G9.1).',
  '掠奴并售予大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P01968-03', 'C', 'Princes selling their own subjects as slaves; before 1800 this counts against B and A only (G9.1).',
  '诸公贩卖本国臣民为奴；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02374-02', 'C', 'Slave raiding and sale to the Atlantic trade; before 1800 this counts against B and A only (G9.1).',
  '掠奴并售予大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00813-04', 'C', 'Harsh laws on Jews; the Mawza exile; no famine or mass-death share recorded (G9, G9.2).',
  '苛待犹太人；毛扎流放；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P00822-05', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00722-03', 'C', 'Slave raiding and a slave-exporting economy; before 1800 this counts against B and A only (G9.1).',
  '掠奴与以奴隶输出为业之经济；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00815-05', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02375-02', 'C', 'Slave raiding and sale to the Atlantic trade; before 1800 this counts against B and A only (G9.1).',
  '掠奴并售予大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P01969-04', 'C', 'Princes selling their own subjects as slaves; before 1800 this counts against B and A only (G9.1).',
  '诸公贩卖本国臣民为奴；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00806-05', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00730-06', 'C', 'Princes selling their own subjects as slaves; before 1800 this counts against B and A only (G9.1).',
  '诸公贩卖本国臣民为奴；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02365-01', 'C', 'Slave raids and slave trading; before 1800 this counts against B and A only (G9.1).',
  '掠奴与奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00768-09', 'C', 'Slave markets fed by Turkmen raids; before 1800 this counts against B and A only (G9.1).',
  '土库曼掠奴供给之奴隶市场；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02308-02', 'C', 'Wars, enslavement and refugees; before 1800 this counts against B and A only (G9.1).',
  '战乱、奴役与难民；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02374-03', 'C', 'Slave raiding and sale to the Atlantic trade; before 1800 this counts against B and A only (G9.1).',
  '掠奴并售予大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00679-09', 'C', 'Civil wars fed the Atlantic slave trade; before 1800 this counts against B and A only (G9.1).',
  '内战助长大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00809-02', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02338-02', 'C', 'Civil wars fed the Atlantic slave trade; before 1800 this counts against B and A only (G9.1).',
  '内战助长大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00680-04', 'C', 'Slave raiding and a slave-exporting economy; before 1800 this counts against B and A only (G9.1).',
  '掠奴与以奴隶输出为业之经济；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00797-02', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00679-10', 'C', 'Civil wars fed the Atlantic slave trade; before 1800 this counts against B and A only (G9.1).',
  '内战助长大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02299-01', 'C', 'Slave trading and house slavery; before 1800 this counts against B and A only (G9.1).',
  '奴隶贸易与商号奴隶制；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02375-03', 'C', 'Slave raiding and sale to the Atlantic trade; before 1800 this counts against B and A only (G9.1).',
  '掠奴并售予大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02374-04', 'C', 'Slave raiding and sale to the Atlantic trade; before 1800 this counts against B and A only (G9.1).',
  '掠奴并售予大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00600-06', 'C', 'Serfdom bound most peasants to their lords; before 1800 this counts against B and A only (G9.1).',
  '农奴制将多数农民束缚于领主；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02365-02', 'C', 'Slave raids and slave trading; before 1800 this counts against B and A only (G9.1).',
  '掠奴与奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02278-01', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00851-01', 'C', 'Slave raids and slave trading; before 1800 this counts against B and A only (G9.1).',
  '掠奴与奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00822-03', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00717-03', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P01970-02', 'C', 'Princes selling their own subjects as slaves; before 1800 this counts against B and A only (G9.1).',
  '诸公贩卖本国臣民为奴；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02293-01', 'C', 'Centre of the slave trade; before 1800 this counts against B and A only (G9.1).',
  '奴隶贸易中心；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02376-01', 'C', 'Slave raiding and sale to the Atlantic trade; before 1800 this counts against B and A only (G9.1).',
  '掠奴并售予大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00798-02', 'C', 'A slaving society; slaves sold to the Atlantic; before 1800 this counts against B and A only (G9.1).',
  '劫奴社会；奴隶售与大西洋；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00857-04', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00797-04', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00539-12', 'C', 'Sieges and repression; no famine or mass-death share recorded (G9, G9.2).',
  '围城与镇压；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P00809-04', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00792-06', 'C', 'Civil war and slave raids; before 1800 this counts against B and A only (G9.1).',
  '内战与掠奴；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00866-01', 'C', 'Constant slave raiding of neighbours; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '不断劫掠邻邦为奴；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02365-03', 'C', 'Slave raids and slave trading; before 1800 this counts against B and A only (G9.1).',
  '掠奴与奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02367-01', 'C', 'Slave raids and slave trading; before 1800 this counts against B and A only (G9.1).',
  '掠奴与奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00815-06', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P01802-02', 'C', 'Thousands of Chitralis enslaved; before 1800 this counts against B and A only (G9.1).',
  '数千吉德拉尔人被奴役；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00730-07', 'C', 'Princes selling their own subjects as slaves; before 1800 this counts against B and A only (G9.1).',
  '诸公贩卖本国臣民为奴；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00857-01', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00806-06', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00600-07', 'C', 'Serfdom bound most peasants to their lords; before 1800 this counts against B and A only (G9.1).',
  '农奴制将多数农民束缚于领主；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02279-02', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00797-05', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00851-04', 'C', 'Slave raids and slave trading; before 1800 this counts against B and A only (G9.1).',
  '掠奴与奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00815-07', 'C', 'Human sacrifice at the Customs; the slave trade; before 1800 this counts against B and A only (G9.1).',
  '大典之人祭；奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02277-02', 'C', 'Slaves paid as tribute to Asante; raiding of neighbours; before 1800 this counts against B and A only (G9.1).',
  '以奴隶向阿散蒂纳贡；劫掠邻邦；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02356-01', 'C', 'Slave trading and slave labour; before 1800 this counts against B and A only (G9.1).',
  '奴隶贸易与奴隶劳动；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00768-10', 'C', 'Slavery and Turkmen raids; before 1800 this counts against B and A only (G9.1).',
  '奴隶制与土库曼掠袭；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02367-02', 'C', 'Slave raids and slave trading; before 1800 this counts against B and A only (G9.1).',
  '掠奴与奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02375-04', 'C', 'Slave raiding and sale to the Atlantic trade; before 1800 this counts against B and A only (G9.1).',
  '掠奴并售予大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02377-01', 'C', 'Slave raiding and sale to the Atlantic trade; before 1800 this counts against B and A only (G9.1).',
  '掠奴并售予大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00875-04', 'C', 'Slave revolt of 1785; widespread enslavement; before 1800 this counts against B and A only (G9.1).',
  '1785年奴隶起义；奴役普遍；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00829-04', 'C', 'Constant slave raiding of neighbours; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '不断劫掠邻邦为奴；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00866-04', 'C', 'Constant slave raiding of neighbours; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '不断劫掠邻邦为奴；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02298-01', 'C', 'Slave trading and house slavery; before 1800 this counts against B and A only (G9.1).',
  '奴隶贸易与商号奴隶制；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02311-02', 'C', 'Slave trading and slavery; before 1800 this counts against B and A only (G9.1).',
  '奴隶贸易与奴隶制；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00768-06', 'C', 'Slavery and Turkmen raids; before 1800 this counts against B and A only (G9.1).',
  '奴隶制与土库曼掠袭；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00679-12', 'C', 'Civil wars fed the Atlantic slave trade; before 1800 this counts against B and A only (G9.1).',
  '内战助长大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00857-05', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00737-09', 'C', "Ehelepola's family executed; temple lands seized; no famine or mass-death share recorded (G9, G9.2).",
  '埃赫莱波拉家人被处决；寺田被夺；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P00866-02', 'C', 'Constant slave raiding of neighbours; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '不断劫掠邻邦为奴；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02374-05', 'C', 'Slave raiding and sale to the Atlantic trade; before 1800 this counts against B and A only (G9.1).',
  '掠奴并售予大西洋奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00602-17', 'C', "Mikael Sehul's terror at Gondar; no famine or mass-death share recorded (G9, G9.2).",
  '米凯尔·塞胡勒于贡德尔之恐怖统治；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P00806-07', 'C', 'Slave raiding and the Atlantic slave trade; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '劫掠奴隶与大西洋奴隶贸易；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00680-05', 'C', 'Slave raiding and a slave-exporting economy; before 1800 this counts against B and A only (G9.1).',
  '掠奴与以奴隶输出为业之经济；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00829-05', 'C', 'Constant slave raiding of neighbours; many enslaved; before 1800 this counts against B and A only (G9.1).',
  '不断劫掠邻邦为奴；被奴役者众；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00792-07', 'C', 'Slave exports to the coast; before 1800 this counts against B and A only (G9.1).',
  '向沿海输出奴隶；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P02367-03', 'C', 'Slave raids and slave trading; before 1800 this counts against B and A only (G9.1).',
  '掠奴与奴隶贸易；1800年前仅减B、A（G9.1）。', 'D7', 'bondage before 1800 counts against B and A only (G9.1); no mass-death share recorded (G9.2).', '1800年前人身依附仅减B、A（G9.1）；无大规模死亡比例（G9.2）。')
s('P00317-19', 'C', 'Repression, ghettos and banditry; no famine or mass-death share recorded (G9, G9.2).',
  '镇压、隔都与盗匪；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P00579-16', 'C', 'Repression of liberals; no famine or mass-death share recorded (G9, G9.2).',
  '镇压自由派；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P01800-01', 'C', 'Notorious for brutal punishments; no famine or mass-death share recorded (G9, G9.2).',
  '以酷刑著称；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P00528-18', 'C', 'Civil war and repression; no famine or mass-death share recorded (G9, G9.2).',
  '内战与镇压；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P02024-01', 'C', 'War and executions of opponents; no famine or mass-death share recorded (G9, G9.2).',
  '战争与处决反对者；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P02024-02', 'C', 'War and executions of opponents; no famine or mass-death share recorded (G9, G9.2).',
  '战争与处决反对者；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P00977-02', 'C', 'Political terror; no famine or mass-death share recorded (G9, G9.2).',
  '政治恐怖；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P00987-01', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P00987-02', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P01800-02', 'C', 'Flaying and live burial as punishments; no famine or mass-death share recorded (G9, G9.2).',
  '剥皮与活埋等刑罚；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P01010-05', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P00317-20', 'C', 'Repression after 1849; no famine or mass-death share recorded (G9, G9.2).',
  '1849年后之镇压；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P00956-02', 'C', 'Repression and isolation; no famine or mass-death share recorded (G9, G9.2).',
  '镇压与孤立；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P01004-01', 'C', 'Persecution of the mulatto elite; no famine or mass-death share recorded (G9, G9.2).',
  '迫害穆拉托精英；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P01010-06', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P01013-04', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P02392-01', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P02391-01', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P01010-07', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P00975-08', 'C', 'Non-Catholics excluded; no famine or mass-death share recorded (G9, G9.2).',
  '排斥非天主教徒；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P01010-08', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P01013-05', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P01551-02', 'C', 'The Sibos and remaining Manchus and Chinese persecuted and fleeced; no famine or mass-death share recorded (G9, G9.2).',
  '锡伯及残存满汉之民受迫害勒索；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P01036-02', 'C', 'Carlist war and repression; no famine or mass-death share recorded (G9, G9.2).',
  '卡洛斯派战争与镇压；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P01039-01', 'C', 'Forced conversions and brutal repression of revolts; no famine or mass-death share recorded (G9, G9.2).',
  '强迫改宗，残酷镇压叛乱；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P02393-01', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P01010-02', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P01044-01', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P01013-06', 'D', 'The African majority excluded from land and citizenship and bound by labour and pass laws (G9).',
  '非洲人多数被排斥于土地与公民权之外，受劳役与通行法约束（G9）。', 'D7', 'D kept on the exclusion of a large part of the people from land and livelihood (G9), not on repression as such.', '因大部分人口被排斥于土地与生计之外而维持D（G9），非因镇压本身。')
s('P01010-03', 'D', 'Concentration camps and scorched earth: tens of thousands died in the camps; the African majority excluded (G9, G9.2).',
  '集中营与焦土：数万人死于营中；非洲人多数受排斥（G9、G9.2）。', 'D7', 'D kept on camp deaths and the exclusion of the majority (G9, G9.2).', '因集中营死亡与多数人口受排斥维持D（G9、G9.2）。')
s('P01013-03', 'D', 'Concentration camps and scorched earth: tens of thousands died in the camps; the African majority excluded (G9, G9.2).',
  '集中营与焦土：数万人死于营中；非洲人多数受排斥（G9、G9.2）。', 'D7', 'D kept on camp deaths and the exclusion of the majority (G9, G9.2).', '因集中营死亡与多数人口受排斥维持D（G9、G9.2）。')
s('P00903-09', 'C', 'Repression of the constitutionalists; no famine or mass-death share recorded (G9, G9.2).',
  '镇压立宪派；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')
s('P00999-19', 'C', 'Repression and political murders; no famine or mass-death share recorded (G9, G9.2).',
  '镇压与政治谋杀；无饥荒或大规模死亡比例记录（G9、G9.2）。', 'D7', 'repression is not graded as such (G9); no famine or mass-death share recorded (G9.2).', '镇压本身不评（G9）；无饥荒或大规模死亡比例（G9.2）。')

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
    en_parts, zh_parts = [f'S381 R4b (rubric v3.1, docs/rating-rubric.md G8/G9).'], ['S381 R4b（评级标准v3.1，G8/G9）。']
    srcs = set()
    for (_, dim, tests, grade, l_en, l_zh, dn, r_en, r_zh, src) in sorted(by[sid], key=lambda x: x[1]):
        srcs.add(src)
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
    SRCS = ';'.join(sorted({k for x in srcs for k in x.split(';')}))
    en_parts.append(f'Source: {SRCS}.'); zh_parts.append(f'来源：{SRCS}。')
    note_en, note_zh = ' '.join(en_parts), ''.join(zh_parts)
    if old['note_en']:
        note_en = old['note_en'] + ' ' + note_en
    if old['note_zh']:
        note_zh = old['note_zh'] + note_zh
    f['note_en'], f['note_zh'] = note_en, note_zh
    d.set_rating(sid, source=SRCS, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    for q in ('dur', 'area', 'pop', 'econ', 'mil', 'cult', 'tech'):
        assert new[q] == old[q], (sid, q, old[q], new[q])

ch = [x for x in log if x[2] != x[3]]
print(f'S381: {len(log)} cells in {len(by)} phases re-read; {len(ch)} grade changes')
for sid, dim, a, b, dn, t in ch:
    print(f'  {sid} {dim}: {a} -> {b}  ({dn}) {t}')
d.save()
