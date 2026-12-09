"""S426 - Stage M1e close, part 2: the data questions of S425 section 8, under rubric 4.5.

Scope (roadmap Stage M1, M1e; S425 D12): the phases with their mid-year in 1500-1799 (1,546 before this script).
Decisions (D0-D13 all a, Xuhui 2026-12-04, "All approved"; notes/sessions/2026-12-04-S426-M1e-close-2.md):
  D1  G9.2 reading 6, the regional reach: a member or neighbour is D where a source records the catastrophe in its own
      lands (by name, or a named region that plainly holds them), a toll of about a tenth is recorded for that region and
      the phase ran on three years; a toll recorded for the polity's own lands decides over the regional one; a source
      saying the lands were lightly struck makes C; a large state struck in one province is read as a share.
  D2  The Thirty Years' War: Bohemia 1620-1749 C->D; the members' D lines on their own lands; C with the war named.
  D3  The Italian plagues: lines name the plague or its absence.
  D4  The Ming-Qing transition: C named for Later Jin and Tungning; the short D phases given the transition's toll.
  D5  The Deluge and the north: the Cossack Hetmanate by reading 6; Courland C (the famine recorded for Estonia and Livonia).
  D6  Saxony on its own losses in the occupation and the famine of 1770-1772.
  D7  India: Bikaner (the Chalisa famine in Rajputana) and Nawanagar (the Gujarat famine of 1630-1632) by reading 6;
      Gwalior and the Marathas named C.
  D8  Overseas territory (reading 4): Britain 1763-1801 Social welfare B->D (the Bengal famine of 1769-1770 inside the
      stored territory); England, the Commonwealth, Portugal, France and Denmark-Norway name their overseas or Irish tolls.
  D9  The D lines without a toll: a toll found and named (Joseon, Russia, Transylvania); the short phases filled by a
      catastrophe keep D (Shun, Xi, the Southern Ming, Transylvania 1657-1661); C where only a capital's or no share is
      recorded (the judgement cells of D14-D15).
  D10 The US phases C kept (no row written); G9.1 written into the rubric (a fifth bars B before 1800).
  D11 Culture A: the Directory A->B; England 1689-1707 kept A with its breadth named.
  D13 Rubric v4.5; every row this script writes records rubric 4.5. The documents are written after it by
      notes/scripts/s426_install_docs.py.
Judgement cells found in the work (D14-D18, all a, Xuhui 2026-12-04, "All approved"): Adal and Benin D->C, Bukhara D kept (D14, D15); Cologne D->C
(D16); the Burgundian State C by share (D17); the Cossack Hetmanate's three phases D (D18).
Every row's note names the session, each changed or re-worded cell with its decision and reason, and the source keys
(Xuhui's standing instruction, S379). Run from the repo root:  python changes/S426_M1e_close_2.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES, PART, RUBRIC, TODAY = 'S426', 'M1e close', '4.5', '2026-12-04'
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
DN = {'econ': ('Econ', '经济'), 'mil': ('Mil', '军事'), 'cult': ('Cult', '文化'), 'tech': ('Tech', '科技'),
      'gov': ('Gov', '治理'), 'soc': ('Soc', '民生')}

RS = {
 'r6d': ('the catastrophe is recorded in the polity\'s lands and its region lost about a tenth or more; no lower toll of its own is '
         'recorded, and the phase ran on three years (G9.2 reading 6).',
         '灾变有及于本政权之地之记载，其区域死亡约十分之一以上；未见本政权较低之死亡记载，阶段其后延续三年以上（G9.2读法六）。'),
 'r6c': ('the catastrophe is not recorded in the polity\'s lands, a source says they were lightly struck, or it fell at the phase\'s '
         'end: C, the event named (G9.2 reading 6, G4.1).',
         '灾变无及于本政权之地之记载，或有来源记其轻遭，或事在阶段末：C，并写明其事（G9.2读法六，G4.1）。'),
 'own': ('the polity\'s own recorded toll is named (G9.2 reading 6); grade unchanged.',
         '写明本政权自身之死亡记载（G9.2读法六）；等级不变。'),
 'share': ('a province or a capital is read as a share of the polity\'s stored population (G9.2 reading 2): under a tenth, C.',
           '一省或都城之死亡按本政权所存人口折算（G9.2读法二）：不足十分之一，C。'),
 'over': ('deaths inside the stored overseas territory count against the stored population (G9.2 reading 4).',
          '所存海外领地内之死亡按所存人口计（G9.2读法四）。'),
 'toll': ('the toll of the catastrophe is now named from a source (G9.2); grade unchanged.',
          '灾变之死亡今据来源写明（G9.2）；等级不变。'),
 'short': ('a short phase filled by the catastrophe is read on what it shows (G9.2, S421); grade unchanged, the toll named.',
           '为灾变所充满之短阶段按其所见判读（G9.2，S421）；等级不变，写明死亡。'),
 'notoll': ('D needs a toll of about a tenth, chronic famine or bondage of a large part of the people (G9.3); none is recorded '
            'beyond a capital or without a share.',
            '评D须有约十分之一之死亡、长期饥荒或大部分人口之人身依附（G9.3）；所记仅及都城或无比例。'),
 'court': ('one court, city or school is B at most; A needs forms other courts and peoples took up (G1 v4.4, A test 3); learning '
           'that is science counts under Technology (G3.1).',
           '单一宫廷、城市或学派至多B；评A须其形式为他国所取法（G1 v4.4，A的检验第3项）；属科学之学术计入科技（G3.1）。'),
 'breadth': ('the A line names its breadth (A test 3, G1 v4.4); grade unchanged.',
             'A之理由写明其广度（A的检验第3项，G1 v4.4）；等级不变。'),
}

SOURCES = [
 ('s426_tyw', 'Hoover Institution chapter "Rebellion and Catastrophe" on the Bohemian crownlands; English Wikipedia, "Lands of '
  'the Bohemian Crown (1526-1648)"; Britannica, "History of Europe: War"; History Learning Site, "Population and the Thirty '
  'Years War"; Geneawiki, "Histoire de la province de Franche-Comte" (read through search extracts, S426)',
  'https://www.hoover.org/sites/default/files/uploads/documents/0817944915_68.pdf',
  'Bohemia fell from about 1,700,000 before 1618 to about 950,000 at mid-century, Moravia from about 900,000 to 600,000, losses '
  'of about a third; the devastation was patchy and northwestern Germany was little affected; Lower Saxony lost about 10 % and '
  'Pomerania 50 %; the Free County of Burgundy counted 405,000-410,000 in 1614 and about 215,000 in 1657. Source for S426 D2.'),
 ('s426_ukraine', 'English Wikipedia, "Khmelnytsky Uprising", "The Ruin (Ukrainian history)" and "Great Expulsion (Ukraine)" '
  '(read through search extracts, S426)', 'https://en.wikipedia.org/wiki/The_Ruin_(Ukrainian_history)',
  'The uprising (1648-1657) and the Ruin (1657-1687) brought continuous war, civil strife and foreign intervention to the '
  'Hetmanate\'s lands; the 1681 Treaty of Bakhchisaray left the lands between the Boh and the Dnieper uninhabited. Source for '
  'S426 D5 and D18 (with the Commonwealth\'s toll of 1648-1660 stored in S421).'),
 ('s426_north', 'Tuna (Estonian National Archives), articles on the Great Famine of 1695-1697 in Estland and Livland; English '
  'Wikipedia, "Great Famine of Estonia" (read through search extracts, S426)', 'https://tuna.ra.ee/en/?p=3851',
  'The famine of 1695-1697 killed 60,000-80,000 in the Estonian territory (about a sixth; Liiv: a fifth, 70,000-75,000) and '
  'about a fifth of Swedish Estonia and Livonia; the sources name Estland and Livland, not Courland. Source for S426 D5.'),
 ('s426_india', 'English Wikipedia, "Chalisa famine" and "Deccan famine of 1630-1632"; University of Exeter, "Famine and '
  'Dearth" map of Peter Mundy\'s journey (read through search extracts, S426)', 'https://en.wikipedia.org/wiki/Chalisa_famine',
  'The Chalisa famine (1783-1784) affected the Delhi territories, present-day Uttar Pradesh, eastern Punjab, Rajputana and '
  'Kashmir; up to 11 million may have died in the two famines of 1782-1784; the famine of 1630-1632 struck the Deccan, Khandesh '
  'and Gujarat, about three million dying in Gujarat in 1631. Source for S426 D7.'),
 ('s426_bengal', 'English Wikipedia, "Great Bengal famine of 1770"; M. McLane, Land and Local Kingship in Eighteenth-Century '
  'Bengal (Cambridge), ch. 10 (read through search extracts, S426)', 'https://en.wikipedia.org/wiki/Bengal_famine_of_1770',
  'Seven to ten million died in conventional estimates, a quarter to a third of the presidency; Hastings\'s report of 1772 gave '
  'a third; some scholars think these figures exaggerated (at least 1 million); McLane: between a sixth and a third of the '
  'population. Source for S426 D8.'),
 ('s426_east', 'A History of Transylvania (Hungarian Electronic Library, MEK 03407), chapters on demographic change; English '
  'Wikipedia, "Russian famine of 1601-1603"; Journal article "Postwar Pines" on post-Imjin Korea (Cambridge) (read through '
  'search extracts, S426)', 'https://mek.oszk.hu/03400/03407/html/205.html',
  'About half of Transylvania\'s population perished in the Fifteen Years\' War; in 1658-1661 Evliya Celebi saw county-sized '
  'tracts burned and captives in groups of 3,000-8,000; the Russian famine of 1601-1603 killed perhaps two million, about a '
  'third; about 20 % of Korea\'s people died or were abducted in the Imjin War. Source for S426 D9.'),
 ('s426_africa_asia', 'English Wikipedia, "Famines in Ethiopia"; P. Ben-Amos Girshick and J. Thornton, "Civil war in the Kingdom '
  'of Benin, 1689-1721", Journal of African History 42 (2001); Encyclopaedia Iranica, "Central Asia vii" (Bregel) (read through '
  'search extracts, S426)', 'https://www.iranicaonline.org/articles/central-asia-vii/',
  'Harar\'s famine of 1567-1570 came with plague and the Oromo expansion and killed Emir Nur; van Nyendael (1699-1701) found '
  'Benin City sacked and reduced to a mere village; under Abu\'l-Fayz rural and urban people fled, Samarkand was entirely '
  'abandoned and only two quarters of Bukhara were inhabited. Source for S426 D9, D14, D15.'),
]
for sid, cit, url, note in SOURCES:
    d.add_source(sid, cit, url, TODAY, note)

# ------------------------------------------------------------------ cells: {phase: {dim: (grade, en, zh, D, reason, src)}}
CELLS = {}
def put(pid, dim, grade, en, zh, dn, rk, src):
    if dim in CELLS.setdefault(pid, {}):
        raise SystemExit(f'two edits for {pid} {dim}')
    CELLS[pid][dim] = (grade, en, zh, dn, rk, src)

S = 'soc'
# D2 the Thirty Years' War
put('P00355-08', S, 'D', 'The Thirty Years\' War cut Bohemia from about 1.7 million to 950,000 and Moravia by a third; the phase ran on (G9.2).',
    '三十年战争使波希米亚由约一百七十万减至九十五万，摩拉维亚减三分之一；阶段其后延续（G9.2）。', 'D2', 'r6d', 's426_tyw')
put('P00726-09', S, 'D', 'The war reached the hereditary lands (1619, 1626, 1645) in a region that lost a fifth; no lower toll of their own is recorded.',
    '战事及于世袭领地（1619、1626、1645年），所在区域失五分之一人口；未见本地较低之死亡记载。', 'D2', 'own', 's426_tyw')
put('P00823-08', S, 'D', 'The Swedes (1632, 1646-1648) and the plague of 1634 struck Bavaria in a region that lost a fifth; no lower own toll recorded.',
    '瑞典军（1632、1646—1648）与1634年之疫重创巴伐利亚；区域失五分之一，本地无较低记载。', 'D2', 'own', 's426_tyw')
put('P02054-03', S, 'D', 'Spanish, Swedish and French occupations struck the electorate in a region that lost a fifth; no lower own toll recorded.',
    '西班牙、瑞典与法国相继占领本选侯国，所在区域失五分之一；未见本地较低之死亡记载。', 'D2', 'own', 's426_tyw')
put('P02097-08', S, 'C', 'The Free County fell from about 405,000 (1614) to 215,000 (1657), some 9 % of the state\'s 2.1 million: read as a share.',
    '弗朗什孔泰由40.5万（1614）减至21.5万（1657），约全邦210万之百分之九：按比例判读。', 'D17', 'share', 's426_tyw')
put('P00409-09', S, 'C', 'Imperial and Swedish armies occupied Jutland (1627-1629, 1643-1645); no toll of a tenth of the realm is recorded (G9.2).',
    '帝国与瑞典军占日德兰（1627—1629、1643—1645）；未见全国十分之一之死亡（G9.2）。', 'D2', 'r6c', 's426_tyw')
put('P00780-08', S, 'C', 'The Thirty Years\' War largely passed Ducal Prussia by; the Tatar raid of 1656-1657 came at the phase\'s end (G4.1).',
    '三十年战争大体未及普鲁士公国；1656—1657年鞑靼之掠在阶段末（G4.1）。', 'D2', 'r6c', 's426_tyw')
put('P02055-03', S, 'C', 'The war reached the Palatinate in 1620-1623, at the phase\'s end (G4.1); no earlier toll of a tenth is recorded.',
    '战事于1620—1623年及于普法尔茨，在阶段末（G4.1）；此前未见十分之一之死亡记载。', 'D2', 'r6c', 's426_tyw')
put('P02093-02', S, 'C', 'Lorraine\'s ruin by the war began only in the phase\'s last years (1633-1634) and fell mostly after it (G4.1, G4.2).',
    '洛林为战争所毁始于阶段最末数年（1633—1634年），大半在其后（G4.1，G4.2）。', 'D2', 'r6c', 's426_tyw')
put('P01430-02', S, 'C', 'The Confederacy stayed out of the Thirty Years\' War; no famine or toll of a tenth is recorded (G9.2).',
    '邦联未卷入三十年战争；未见饥荒或十分之一之死亡记载（G9.2）。', 'D2', 'r6c', 's426_tyw')
put('P02053-03', S, 'C', 'Northwestern Germany was little struck in the Thirty Years\' War; the Cologne War\'s toll is unmeasured (G9.2 reading 6).',
    '三十年战争中德意志西北部受害甚轻；科隆战争之死亡未有计数（G9.2读法六）。', 'D16', 'r6c', 's426_tyw')
# D3 the Italian plagues
put('P01422-02', S, 'C', 'No toll of about a tenth of the republic is recorded in the plagues of 1630 or 1656 (G9.2).',
    '1630与1656年之疫，未见本共和国约十分之一之死亡记载（G9.2）。', 'D3', 'r6c', 'enwiki')
put('P02183-09', S, 'C', 'The plague and sack of 1630 fell in the previous phase (G4.2); no later toll of a tenth is recorded.',
    '1630年之疫与劫掠属前一阶段（G4.2）；其后未见十分之一之死亡记载。', 'D3', 'r6c', 'enwiki')
put('P00317-03', S, 'C', 'Rome\'s plague of 1656-1657 was a toll in the capital, a small share of the state (G9.2 reading 2); no famine of a tenth.',
    '1656—1657年罗马之疫为都城之死亡，占全国之比甚小（G9.2读法二）；无十分之一之饥荒。', 'D3', 'share', 'enwiki')
# D4 the Ming-Qing transition
put('P00831-07', S, 'C', 'The killing and enslavement of Liaodong\'s Han in the 1620s are named; no toll of a tenth of its people is measured (G9.2).',
    '1620年代辽东汉人遭屠杀与奴役，写明其事；未见其人口十分之一之死亡计数（G9.2）。', 'D4', 'r6c', 'enwiki')
put('P00826-02', S, 'C', 'The Qing coastal evacuation emptied the mainland shore, outside its lands; no toll of a tenth is recorded on Taiwan (G9.2).',
    '清迁界令清空大陆沿海，在其疆域之外；台湾未见十分之一之死亡记载（G9.2）。', 'D4', 'r6c', 'enwiki')
for pid, en, zh in [
 ('P00837-01', 'The rebel wars, famine and the sack of Beijing fill this short phase; the transition killed well over a tenth (G9.2, S421).',
  '民变战乱、饥荒与北京遭劫充满此短阶段；鼎革之际死亡远逾十分之一（G9.2，S421）。'),
 ('P00838-01', 'Massacres and war depopulated Sichuan in this short phase; the transition killed well over a tenth (G9.2, S421).',
  '此短阶段中屠杀与战乱使四川人口锐减；鼎革之际死亡远逾十分之一（G9.2，S421）。'),
 ('P00839-04', 'War across the south-west fills the phase; the Ming-Qing transition killed well over a tenth of China\'s people (G9.2, S421).',
  '西南战乱充满此阶段；明清鼎革死亡远逾全国人口十分之一（G9.2，S421）。'),
 ('P00839-05', 'War and the flight to Burma fill the phase; the Ming-Qing transition killed well over a tenth (G9.2, S421).',
  '战乱与奔缅充满此阶段；明清鼎革死亡远逾十分之一（G9.2，S421）。')]:
    put(pid, S, 'D', en, zh, 'D4', 'short', 'enwiki')
# D5 the Deluge and the north
put('P02013-01', S, 'D', 'Khmelnytsky\'s war, famine and plague ravaged its lands; the wars of 1648-1660 cost the region about a third (G9.2 reading 6).',
    '赫梅利尼茨基之战、饥荒与疫病蹂躏其地；1648—1660年诸战使区域失约三分之一（G9.2读法六）。', 'D18', 'r6d', 's426_ukraine')
put('P02013-02', S, 'D', 'The Russo-Polish war and Tatar raids went on in its lands; the wars of 1648-1660 cost the region about a third (G9.2).',
    '俄波战争与鞑靼之掠在其地延续；1648—1660年诸战使该区域失约三分之一（G9.2）。', 'D18', 'r6d', 's426_ukraine')
put('P02013-03', S, 'D', 'The Ruin emptied the Right Bank by war, flight and Tatar raids; by 1681 its south was left uninhabited (G9.2 reading 6).',
    '“大败坏”之战乱、逃亡与鞑靼之掠使右岸荒芜；至1681年其南部已无人居（G9.2读法六）。', 'D18', 'r6d', 's426_ukraine')
put('P02011-05', S, 'C', 'The famine of 1695-1697 is recorded for Estonia and Livonia, not Courland; serfdom, no public provision (G9.2 reading 6).',
    '1695—1697年饥荒记于爱沙尼亚与利沃尼亚，未及库尔兰；农奴制，无公共保障（G9.2读法六）。', 'D5', 'r6c', 's426_north')
# D6 Saxony
put('P00659-12', S, 'C', 'The Prussian occupation and sieges of 1756-1763 are named; no toll of a tenth of Saxony is recorded (G9.2 reading 6).',
    '1756—1763年普鲁士之占领与围城，写明其事；未见萨克森十分之一之死亡记载（G9.2读法六）。', 'D6', 'r6c', 'enwiki')
put('P00659-13', S, 'C', 'The famine of 1770-1772 is named; no toll of a tenth of Saxony is recorded (G9.2 reading 6).',
    '1770—1772年之饥荒，写明其事；未见萨克森十分之一之死亡记载（G9.2读法六）。', 'D6', 'r6c', 'enwiki')
# D7 India
put('P00732-08', S, 'D', 'The Chalisa famine (1783-1784) struck Rajputana, Bikaner\'s lands among them, with up to 11 million dead; the phase ran on (G9.2).',
    '1783—1784年恰利萨饥荒及于拉杰普塔纳与比卡内尔，死者多至一千一百万；阶段延续（G9.2）。', 'D7', 'r6d', 's426_india')
put('P01726-02', S, 'D', 'The famine of 1630-1632 killed some three million in Gujarat, Halar among its lands, and the phase ran on (G9.2 reading 6).',
    '1630—1632年饥荒致古吉拉特约三百万人死亡，哈拉尔在其中；阶段其后延续（G9.2读法六）。', 'D7', 'r6d', 's426_india')
put('P01393-03', S, 'C', 'The Chalisa famine struck the lands about Delhi and Agra, which Scindia ruled only from 1784; no toll for his own lands (G9.2).',
    '恰利萨饥荒及于德里与阿格拉一带，辛迪亚至1784年方据其地；其本领地无死亡记载（G9.2）。', 'D7', 'r6c', 's426_india')
put('P00847-03', S, 'C', 'The Chalisa famine struck the north, outside most of the confederacy\'s lands; no toll of a tenth is recorded (G9.2 reading 6).',
    '恰利萨饥荒及于北方，在联盟大部疆域之外；未见十分之一之死亡记载（G9.2读法六）。', 'D7', 'r6c', 's426_india')
# D8 overseas territory
put('P00859-02', S, 'D', 'The Bengal famine of 1769-1770 killed a sixth to a third of Company Bengal, about a fifth of the stored people (G9.2 reading 4).',
    '1769—1770年饥荒致公司孟加拉六分之一至三分之一死亡，约为所存人口五分之一（G9.2读法四）。', 'D8', 'over', 's426_bengal')
put('P00487-04', S, 'C', 'The Irish rising (1641) and the civil wars from 1642 are named; no toll of a tenth of England and Ireland recorded (G9.2).',
    '1641年爱尔兰起事与1642年起之内战写明；未见英、爱十分之一之死亡记载（G9.2）。', 'D8', 'over', 'enwiki')
put('P01429-01', S, 'C', 'The conquest of Ireland with plague and famine (1649-1653) is named; Ireland was under a fifth of the whole, its loss under a tenth.',
    '征服爱尔兰及其疫病与饥荒（1649—1653年）写明；爱尔兰不足全国五分之一，损失不足十分之一。', 'D8', 'share', 'enwiki')
for pid in ('P00528-10', 'P00528-11', 'P00528-13'):
    put(pid, S, 'C', 'No toll of a tenth is recorded in Portugal, Brazil or the posts inside the stored territory (G9.2 reading 4).',
        '葡萄牙、巴西及所存疆域内诸据点，皆未见十分之一之死亡记载（G9.2读法四）。', 'D8', 'over', 'enwiki')
put('P00339-08', S, 'C', 'No famine or toll of a tenth is recorded at home or in New France and the islands (G9.2 reading 4); dearth in bad years.',
    '本土与新法兰西及诸岛皆未见饥荒或十分之一之死亡（G9.2读法四）；荒年歉收。', 'D8', 'over', 'enwiki')
put('P00409-20', S, 'C', 'Agrarian reforms improved tenure; Iceland\'s famine of 1783-1785 killed about a fifth of Iceland, under 1 % of the realm (G9.2).',
    '农业改革改善租佃；1783—1785年冰岛饥荒致冰岛约五分之一死亡，不足全国百分之一（G9.2）。', 'D8', 'share', 'enwiki')
# D9 the D lines without a toll
put('P00681-06', S, 'D', 'About a fifth of the people died or were taken in the Imjin War (1592-1598); the Manchu invasions followed; the phase ran on (G9.2).',
    '壬辰战争（1592—1598年）中约五分之一人口死亡或被掳；其后满洲入侵；阶段延续（G9.2）。', 'D9', 'toll', 's426_east')
put('P00600-16', S, 'D', 'The famine of 1601-1603 killed perhaps two million, a third of the people, and the Troubles followed; the phase ran on (G9.2).',
    '1601—1603年饥荒或致二百万人死亡，约三分之一，其后大动乱；阶段延续（G9.2）。', 'D9', 'toll', 's426_east')
put('P02213-02', S, 'D', 'About half the people perished in the Long War and its occupations (A History of Transylvania); the phase is filled by it (G9.2).',
    '长期战争及诸占领中约半数人口死亡（《特兰西瓦尼亚史》）；此阶段为其所充满（G9.2）。', 'D9', 'toll', 's426_east')
put('P02213-05', S, 'D', 'The invasions of 1658-1661 burned county-sized tracts and took captives by the thousand (Evliya): a short phase filled by them (G9.2).',
    '1658—1661年之入侵焚毁大如一州之地，掳人以千计（艾弗里亚）：此短阶段为其所充满（G9.2）。', 'D9', 'short', 's426_east')
put('P00762-09', S, 'D', 'Famine, invasion and civil war left Samarkand abandoned and two quarters of Bukhara inhabited (Bregel): D kept (G9.2).',
    '饥荒、入侵与内战使撒马尔罕全城荒弃，布哈拉仅余两坊有人居（布雷格尔）：D维持（G9.2）。', 'D15', 'toll', 's426_africa_asia')
put('P00701-09', S, 'C', 'The famine and plague of 1567-1570 in Harar, with the Oromo wars, are named; no share of the people is recorded (G9.3).',
    '1567—1570年哈勒尔之饥荒与疫病，及奥罗莫战争，写明其事；未见人口比例之记载（G9.3）。', 'D14', 'notoll', 's426_africa_asia')
put('P00542-09', S, 'C', 'The civil war reduced Benin City to a village (van Nyendael, 1701): a capital\'s loss, no share of the kingdom recorded (G9.2).',
    '内战使贝宁城沦为村落（范宁达尔，1701年）：都城之损失，未见全国比例之记载（G9.2）。', 'D14', 'notoll', 's426_africa_asia')
# D11 Culture
put('P00904-02', 'cult', 'B', 'The Institut de France (1795) and David\'s school; the Egyptian scholars\' work is science (G3.1): four years, forms not yet taken up.',
    '法兰西学会（1795年）与达维德画派；埃及学者之业属科学（G3.1）：仅四年，形式未为他国取法。', 'D11', 'court', 'enwiki')
put('P00487-13', 'cult', 'A', 'Locke\'s Two Treatises and Essay, Purcell\'s operas and Wren\'s St Paul\'s, taken up across Europe: with France a centre.',
    '洛克之《政府论》与《人类理解论》、珀塞尔之歌剧及雷恩之圣保罗大教堂，为全欧所取法：与法国同为中心。', 'D11', 'breadth', 'enwiki')

# ------------------------------------------------------------------ write the rows
def check_len(sid, f):
    for dim in DIMS:
        assert len(f[f'{dim}_why_en'].split()) <= 25, (sid, dim, len(f[f'{dim}_why_en'].split()), f[f'{dim}_why_en'])
        assert len(f[f'{dim}_why_zh']) <= 50, (sid, dim, len(f[f'{dim}_why_zh']), f[f'{dim}_why_zh'])
ratings = {r['scope_id']: dict(r) for r in d.t['ratings']}
log = []
for sid in sorted(CELLS):
    old = ratings[sid]
    f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    en = [f'{SES} {PART}, part 2 (rubric {RUBRIC}):']
    zh = [f'{SES} M1e收尾第二部分（评分标准{RUBRIC}）：']
    srcs = []
    for dim in DIMS:
        if dim not in CELLS[sid]:
            continue
        g, l_en, l_zh, dn, rk, src = CELLS[sid][dim]
        a = old[dim]
        assert old[f'{dim}_why_en'] != l_en, (sid, dim, 'line unchanged')
        if rk in ('own', 'toll', 'short', 'breadth'): assert a == g, (sid, dim, a, g)
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = g, l_en, l_zh
        r_en, r_zh = RS[rk]; g_en, g_zh = DN[dim]
        if a != g:
            en.append(f'Changed {g_en} {a}->{g} ({dn} a): {r_en}'); zh.append(f'改{g_zh}{a}->{g}（{dn} a）：{r_zh}')
        else:
            en.append(f'{g_en} {g} kept, line re-worded ({dn} a): {r_en}'); zh.append(f'{g_zh}{g}维持，理由改写（{dn} a）：{r_zh}')
        log.append((sid, dim, a, g, dn))
        for s in src.split(';'):
            if s not in srcs: srcs.append(s)
    src = ';'.join(srcs)
    en.append(f'Other cells kept. Source: {src}.'); zh.append(f'其余各格维持。来源：{src}。')
    check_len(sid, f)
    f['note_en'] = (old['note_en'] + ' ' if old['note_en'] else '') + ' '.join(en)
    f['note_zh'] = old['note_zh'] + ''.join(zh)
    d.set_rating(sid, source=src, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    for q in ('dur', 'area', 'pop'):
        assert new[q] == old[q], (sid, q, old[q], new[q])

ch = [x for x in log if x[2] != x[3]]
print(f'{SES}: {len(CELLS)} rows rewritten; {len(log)} cells re-read or re-worded; {len(ch)} grade changes')
from collections import Counter
print('  ', dict(Counter((x[1], x[2] + '->' + x[3]) for x in ch)))
d.save()
