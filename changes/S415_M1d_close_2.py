"""S415 - Stage M1d close, part 2: the data questions of S414 section 8, under rubric 4.3.

Scope (roadmap Stage M1, M1d; S414 D12): the phases with their mid-year in 500-1499 (2,806 before this script).
Decisions (all a, Xuhui 2026-12-04, "All approved"; notes/sessions/2026-12-04-S415-M1d-close-2.md):
  D1  The Black Death: the 84 phases in force at its arrival in the lands it reached that ran on three or more years
      after it and were not D, read one by one. D where a source records the plague in the polity's lands and a toll
      of about a third is recorded for its region (Europe south and west of the lightly struck east-central zone, the
      Baltic, Rus' and the Golden Horde, the Maghrib); C, with the plague named, where a source says the polity was
      spared or lightly struck (Milan, Bohemia, Poland, Silesia, Hungary, Gaelic Ireland, small Pyrenean areas, the
      Bruges area) or where the plague is recorded without a regional toll (Asia Minor, Mecca, Yemen, Iraq) or not
      recorded at all (Iran, Arabia, the Caucasus, Nubia, Central Asia, Lithuania, Wallachia, the Isles).
  D2  Tolls measured only in a capital: read as a share of the polity's stored population (Florence 1400 about 5 %,
      Cairo 1429-1430 about 2 %): C stands; the lines give the share.
  D3  Justinian's plague: the first wave is D only where a contemporary source records mass death in the polity's own
      lands (Byzantium 518-565 and the Ostrogoths already D); the Visigoths' line re-worded; later waves by the
      existing rule; no grade change.
  D4  One court or school (G1 v4.2): the 43 Culture A cells outside rungs, S grades and S412-S413 read; 13 A->B.
  D5  G4.6: the Holy Roman Empire 1356-1495 (an E06 rung, third in 1375 on printing of about 1450) split at 1438
      (Albert II, the first of the continuous Habsburg kings); the rung keeps its ID on 1438-1495; the new phase
      1356-1438 is graded B C B C C C. France 1328-1453 kept whole (no single datable point: its Military and
      Governance moved down and up four times).
  D6  The label screen over M1d: the 94 regional lines re-worded to the world frame (grades unchanged), the Lombard
      short label given its fact, the three S lines given their reach.
  D7  Venice 1381-1508 area 64.2 thousand km2 (Cliopatria 1492-1501); Area stays D.
  D8  Rubric v4.3 (G9.2: the readings of D1-D3); every row this script writes records rubric 4.3. The documents are
      written after it by notes/scripts/s415_install_docs.py.
Every row's note names the session, each changed or re-worded cell with its decision and reason, and the source keys
(Xuhui's standing instruction, S379). Run from the repo root:  python changes/S415_M1d_close_2.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES, PART, RUBRIC, TODAY = 'S415', 'M1d close', '4.3', '2026-12-04'
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
DN = {'econ': ('Econ', '经济'), 'mil': ('Mil', '军事'), 'cult': ('Cult', '文化'), 'tech': ('Tech', '科技'),
      'gov': ('Gov', '治理'), 'soc': ('Soc', '民生')}

RS = {
 'bd_d': ('the Black Death reached the polity\'s lands and the phase ran on three or more years after it: about a tenth or more died, '
          'by the toll of its region where none is measured for the polity (G9.2 v4.3).',
          '黑死病及于本政权之地，阶段其后延续三年以上：死亡约十分之一以上；本政权无计数者依所在区域之死亡率（G9.2 v4.3）。'),
 'bd_spared': ('a source records the polity\'s lands as spared or lightly struck by the Black Death: C stands, the plague named (G9.2 v4.3).',
               '有来源记本政权之地未遭或轻遭黑死病：C维持，理由写明疫病（G9.2 v4.3）。'),
 'bd_notoll': ('the plague is recorded here but no toll of about a tenth in the polity or its region: C stands, the plague named (G9.2 v4.3).',
               '此地有疫病之记载，然本政权及所在区域皆无约十分之一之死亡记载：C维持，理由写明疫病（G9.2 v4.3）。'),
 'bd_none': ('no record of the Black Death or of a toll of about a tenth in these lands: C stands, the line says so (G9.2 v4.3).',
             '此地无黑死病或约十分之一死亡之记载：C维持，理由如实写明（G9.2 v4.3）。'),
 'cap': ('a toll measured only in the capital is read as a share of the polity\'s stored population: under a tenth, C stands (G9.2 v4.3, D2).',
         '仅于都城计数之死亡，按本政权所存人口折算比例：不足十分之一，C维持（G9.2 v4.3，D2）。'),
 'just': ('the first wave of Justinian\'s plague is D only where a contemporary source records mass death in the polity\'s lands; its toll '
          'outside Constantinople and Egypt is disputed (G9.2 v4.3, D3): C stands.',
          '查士丁尼瘟疫首波，唯有同时代来源记本政权之地大量死亡者方为D；君士坦丁堡与埃及以外之死亡率尚有争议（G9.2 v4.3，D3）：C维持。'),
 'court': ('one court, scholar, book, school or monument group is B at most; A needs forms that other courts and peoples took up across a '
           'macro-region (G1 v4.2, A test 3).',
           '单一宫廷、学者、典籍、学派或建筑群至多B；评A须其形式为一大区域内其他宫廷与民族所取法（G1 v4.2，A的检验第3项）。'),
 'reg': ('a regional yardstick re-worded to the world frame (G1); grade unchanged (label screen, D6).',
         '区域性标尺改为世界参照（G1）；等级不变（标签筛查，D6）。'),
 'reach': ('the S line names its reach (the S test, G1); grade not re-opened (label screen, D6).',
           'S之理由写明其影响范围（S的检验，G1）；等级不重议（标签筛查，D6）。'),
 'label': ('a line that was a bare label now names its fact (G10); grade unchanged (label screen, D6).',
           '原仅为标签之理由改写为事实（G10）；等级不变（标签筛查，D6）。'),
 'split': ('the line re-worded for the re-cut years of the phase (G4.6 split at 1438, D5).',
           '理由按拆分后之本阶段年代改写（G4.6于1438年拆分，D5）。'),
}

SOURCES = [
 ('s415_bd_europe', 'Britannica, "Black Death: cause and outbreak"; English Wikipedia, "Black Death in the Holy Roman Empire", '
  '"Black Death in Spain" and "Consequences of the Black Death"; A. F. O. da Silva, "Chronology, routes, and conditions for the '
  'spread of the plague in Portugal during the Black Death", Anais de Historia de Alem-Mar 22 (2021); A. Vadas, "The Black Death '
  'in the Kingdom of Hungary", Historical Studies on Central Europe 4 (2024); O. J. Benedictow, The Complete History of the Black '
  'Death (2021), chapters on Hungary, the Balkans and the State of the Teutonic Order; Emerging Infectious Diseases 19:9 (2013) '
  'on plague in Sardinia; Hrcak on Dubrovnik\'s plague years (read through search extracts, S415)',
  'https://www.britannica.com/event/Black-Death/Cause-and-outbreak',
  'From Kaffa the plague reached Sicily (1347), North Africa, Italy, Spain and France (1348), Austria, Hungary, Switzerland, '
  'Germany and the Low Countries (1349), and Scotland, Scandinavia and the Baltic countries (1350); Bern, Zurich, Basel and St '
  'Gallen in 1349; well documented in Navarre and Aragon, less in Castile, Portugal and Granada; Sardinia from 1348; Dubrovnik '
  '1348; the Teutonic Order could not use its victory at Streva (1348) because of the plague; deaths of about a third of Europe '
  'and of a half in many local studies of southern and western Europe. Source for S415 D1.'),
 ('s415_bd_spared', 'J. C. Mengel on the Black Death in Bohemia (Decameron Web, Brown University); English Wikipedia, "Black '
  'Death in Poland"; P. Guzowski on the Black Death in the Kingdom of Poland; L. Hunt et al. and J. McKay et al., textbook '
  'accounts of the Black Death, 1346-1353 (read through search extracts, S415)',
  'https://webhelper.brown.edu/decameron/plague/causes/mengel.php',
  'The first wave of 1347-1352 seems to have left Bohemia unscathed; Carpentier\'s map marks Milan, Nuremberg and Liege, small '
  'areas on both sides of the Pyrenees, parts of the Low Countries about Bruges and much of east-central Europe as spared or '
  'lightly struck; Milan suffered very little; Poland, reached in 1351, is held to have been minimally affected (stable grain '
  'prices, a 2019 study); plague is recorded in Silesia and the Order\'s Pomeranian towns; the impact in eastern Europe was far '
  'less than in the west. Source for S415 D1.'),
 ('s415_bd_east', 'English Wikipedia, "Black Death in Russia" and "Great Troubles"; S. Bogatyrev on Novgorod (Europe: A '
  'Literary History, University of Pennsylvania) (read through search extracts, S415)',
  'https://en.wikipedia.org/wiki/Black_Death_in_Russia',
  'The plague reached the Golden Horde in 1346 at the siege of Caffa (Vernadsky: 85,000 dead in the Crimea) and Sarai in '
  '1346-1347, spreading to all its towns; in Rus\' it broke out at Pskov in spring 1352, then Novgorod with a similar toll, and '
  'travelled south to the rest of Russia; Grand Prince Simeon the Proud and the metropolitan died of it in Moscow (1353). '
  'Source for S415 D1.'),
 ('s415_bd_mideast', 'English Wikipedia, "Black Death in the Middle East"; New World Encyclopedia, "Black Death"; Dergipark on '
  'the Smyrna crusades; C. M. Tresso on Ibn Battuta and the Black Death, JAIS 21 (2021) (read through search extracts, S415)',
  'https://en.wikipedia.org/wiki/Black_Death_in_the_Middle_East',
  'The Black Death was present in the Middle East 1347-1349, best described for the Mamluk lands and less for the Maghrib and '
  'Granada, while information on Iran and the Arabian Peninsula is lacking; Damascus lost 25-38 percent; it spread to Asia '
  'Minor; Mecca was infected in 1349, Mosul and Baghdad suffered in the same year, and Yemen in 1351 with al-Mujahid\'s return '
  'from Cairo; Humbert II left Smyrna in 1348 because of the plague. Source for S415 D1.'),
 ('s415_bd_ireland', 'M. Kelly, "\'Unheard-of mortality\': the Black Death in Ireland", History Ireland (read through a search '
  'extract, S415)', 'https://www.historyireland.com/unheard-of-mortality-the-black-death-in-ireland/',
  'The plague entered through the ports (Howth or Dalkey, Dublin, Drogheda, 1348) and was especially violent about the coastal '
  'towns; the Anglo-Irish colony was affected more extensively than Gaelic Ireland; it was recorded in Ulster and Connacht in '
  '1349 and in Mayo in 1350. Source for S415 D1 (the Gaelic kingdoms).'),
 ('s415_justinian', 'English Wikipedia, "Plague of Justinian"; L. Mordechai, M. Eisenberg et al., "The Justinianic Plague: an '
  'inconsequential pandemic?", PNAS 116 (2019); medieval.eu on the debate (read through search extracts, S415)',
  'https://doi.org/10.1073/pnas.1903797116',
  'The plague reached Egypt in 541, spread around the Mediterranean until 544 and persisted in northern Europe and Arabia until '
  '549; Procopius gives about a fifth of Constantinople; its presence is documented in Germany, Britain, France and Spain, but '
  'maximalists (Harper) and minimalists (Mordechai, Eisenberg) disagree on its toll outside the eastern capitals. Source for '
  'S415 D3.'),
 ('s415_empire', 'English Wikipedia, "Albert II of Germany" and "Johannes Gutenberg"; Britannica, "Germany from 1250 to 1493"; '
  'City of Mainz, "The 15th century in dates" (read through search extracts, S415)',
  'https://www.britannica.com/place/Germany/The-Habsburgs-and-the-imperial-office',
  'Albert of Habsburg, named by Sigismund, was elected King of the Romans on 18 March 1438 and died in October 1439; Frederick '
  'III followed (1440), and the crown stayed with the Habsburgs; Gutenberg\'s press was working in Mainz by 1450 and printed the '
  '42-line Bible in 1452-1455. Source for S415 D5 (the Empire split at 1438).'),
]
for sid, cit, url, note in SOURCES:
    d.add_source(sid, cit, url, TODAY, note)

# ------------------------------------------------------------------ cells: {phase: {dim: (grade, en, zh, D, reason, src)}}
CELLS = {}
def put(pid, dim, grade, en, zh, dn, rk, src):
    if dim in CELLS.setdefault(pid, {}):
        raise SystemExit(f'two edits for {pid} {dim}')
    CELLS[pid][dim] = (grade, en, zh, dn, rk, src)

# D1: the Black Death, D (23)
BD_D = {
 'P01430-04': ('The Black Death reached Bern, Zürich, Basel and St Gallen (1349), killing perhaps a third, as across the Empire; the phase ran on to 1353.',
               '黑死病及于伯尔尼、苏黎世、巴塞尔与圣加仑（1349年），死亡约三分之一；本阶段延至1353年。'),
 'P00575-05': ('The Black Death struck Prussia and its towns (1350), checking the war on Lithuania; perhaps a third died, as across northern Europe.',
               '黑死病袭普鲁士及其城镇（1350年），对立陶宛之战因而受阻；死亡约三分之一，与北欧同。'),
 'P02008-04': ('The Black Death reached the Baltic lands (1350), killing perhaps a third, as across northern Europe; the phase ran on to 1435.',
               '黑死病及于波罗的海诸地（1350年），死亡约三分之一，与北欧同；本阶段延至1435年。'),
 'P02009-03': ('The Black Death reached Riga and the Baltic lands (1350), killing perhaps a third, as across northern Europe; the phase ran on to 1393.',
               '黑死病及于里加与波罗的海诸地（1350年），死亡约三分之一，与北欧同；本阶段延至1393年。'),
 'P02010-01': ('The Black Death reached Dorpat and the Baltic lands (1350), killing perhaps a third, as across northern Europe; the phase ran on to 1379.',
               '黑死病及于多尔帕特与波罗的海诸地（1350年），死亡约三分之一，与北欧同；本阶段延至1379年。'),
 'P00600-11': ('The Black Death came from Pskov to Moscow (1353) and killed Simeon the Proud, his sons and the metropolitan; the chronicles record heavy deaths.',
               '黑死病自普斯科夫传至莫斯科（1353年），骄傲者西缅父子与都主教皆死；编年史记死者甚众。'),
 'P00589-02': ('The Black Death spread from Pskov and Novgorod across the Rus\' lands (1352-1353), with heavy deaths in the chronicles; the phase ran on to 1368.',
               '黑死病自普斯科夫遍传罗斯诸地（1352—1353年），编年史记死者甚众；本阶段延至1368年。'),
 'P00643-01': ('The Black Death spread from Pskov and Novgorod to Suzdal and the Rus\' lands (1352-1353), with heavy deaths; the phase ran on to 1365.',
               '黑死病自普斯科夫传至苏兹达尔与罗斯诸地（1352—1353年），死者甚众；本阶段延至1365年。'),
 'P00520-10': ('The Black Death spread from Pskov and Novgorod to Ryazan (1352-1353), with heavy deaths in the chronicles; the phase ran on to 1402.',
               '黑死病自普斯科夫传至梁赞（1352—1353年），编年史记死者甚众；本阶段延至1402年。'),
 'P00482-07': ('The Black Death spread across the Rus\' lands (1352-1353), with heavy deaths in the chronicles; plague struck Smolensk again in 1387.',
               '黑死病遍传罗斯诸地（1352—1353年），编年史记死者甚众；1387年疫病复袭斯摩棱斯克。'),
 'P00651-01': ('The Black Death broke out at Pskov in spring 1352, the first city of Rus\' it struck, killing many before reaching the countryside.',
               '黑死病于1352年春发于普斯科夫，为罗斯首遭之城，死者甚众，继而传入乡间。'),
 'P00573-07': ('The Black Death struck the Horde from 1346, at Caffa, Sarai and all its towns; Vernadsky put 85,000 dead in the Crimea alone.',
               '黑死病自1346年袭汗国，卡法、萨莱及诸城皆遭；维尔纳茨基估克里米亚一地死者八万五千。'),
 'P00528-08': ('The Black Death reached Portugal (1348), killing perhaps a third, as in Aragon and Navarre; the phase ran on to 1385.',
               '黑死病及于葡萄牙（1348年），死亡约三分之一，与阿拉贡、纳瓦拉同；本阶段延至1385年。'),
 'P00333-13': ('The Black Death of 1348 killed perhaps a third or more in Navarre\'s hearth registers (Berthe), after the famine of 1347.',
               '1348年黑死病，据纳瓦拉户籍（贝尔特）死亡约三分之一以上，前有1347年之饥荒。'),
 'P00549-01': ('The Black Death of 1348 struck the Ligurian coast as at Genoa, killing perhaps a third or more; the phase ran on to 1396.',
               '1348年黑死病袭利古里亚沿岸，与热那亚同，死亡约三分之一以上；本阶段延至1396年。'),
 'P02190-02': ('The Black Death reached the Aegean islands (1347-1348) with the Levant trade, killing perhaps a third; the phase ran on to 1383.',
               '黑死病随黎凡特贸易及于爱琴海诸岛（1347—1348年），死亡约三分之一；本阶段延至1383年。'),
 'P02193-01': ('The Black Death reached Greece and the Morea (1347-1348), killing perhaps a third; the phase ran on to 1355.',
               '黑死病及于希腊与摩里亚（1347—1348年），死亡约三分之一；本阶段延至1355年。'),
 'P00533-08': ('The Black Death spread from the Dalmatian coast (Dubrovnik, 1348) inland across the Balkans, killing perhaps a third; the phase ran on to 1353.',
               '黑死病自达尔马提亚沿岸（杜布罗夫尼克，1348年）入巴尔干，死亡约三分之一；本阶段至1353年。'),
 'P00497-07': ('The Black Death spread from the Dalmatian coast (Dubrovnik, 1348) inland across the Balkans, killing perhaps a third; the phase ran on to 1355.',
               '黑死病自达尔马提亚沿岸（杜布罗夫尼克，1348年）入巴尔干，死亡约三分之一；本阶段至1355年。'),
 'P02198-01': ('The Black Death reached the Black Sea coast from the Crimea (1347), as in Bulgaria, killing perhaps a third; the phase ran on to 1388.',
               '黑死病自克里米亚及于黑海沿岸（1347年），与保加利亚同，死亡约三分之一；本阶段延至1388年。'),
 'P02214-01': ('The Black Death reached Sardinia in 1348, when half died in many southern European towns; the phase ran on to 1353.',
               '黑死病于1348年及于撒丁岛，时南欧多城死者过半；本阶段延至1353年。'),
 'P00484-08': ('The Black Death reached Sardinia in 1348, when half died in many southern European towns; the phase ran on to 1353.',
               '黑死病于1348年及于撒丁岛，时南欧多城死者过半；本阶段延至1353年。'),
 'P00581-04': ('The Black Death struck the Maghrib in 1348, perhaps a third dying as at Tunis and Fez, early in this four-year phase.',
               '1348年黑死病袭马格里布，死亡约三分之一，与突尼斯、非斯同，在此四年阶段之初（短阶段）。'),
}
SRC_D = {'P00600-11': 's415_bd_east', 'P00589-02': 's415_bd_east', 'P00643-01': 's415_bd_east', 'P00520-10': 's415_bd_east',
         'P00482-07': 's415_bd_east', 'P00651-01': 's415_bd_east', 'P00573-07': 's415_bd_east', 'P00581-04': 's415_bd_mideast'}
for pid, (en, zh) in BD_D.items():
    put(pid, 'soc', 'D', en, zh, 'D1', 'bd_d', SRC_D.get(pid, 's415_bd_europe'))

# D1: the Black Death, C kept with the plague named or its absence stated (61)
G_IRL = ('The Black Death struck the colony\'s towns harder than Gaelic Ireland; no toll here is recorded: subsistence farming, dearth and raiding.',
         '黑死病于殖民城镇甚于盖尔人之爱尔兰；此地无死亡计数：自给农业，时有饥荒与劫掠。', 'bd_spared', 's415_bd_ireland')
G_PYR = ('Small Pyrenean areas were largely spared by the Black Death (Carpentier\'s map); no toll of a tenth recorded: ordinary.',
         '比利牛斯山区若干小区域基本未遭黑死病（卡尔庞捷之图）；未见十分之一死亡之记载：一般。', 'bd_spared', 's415_bd_spared')
G_ASIA = ('The Black Death reached Asia Minor (1347-1348), but no toll is recorded for the beylik or the region: ordinary (G9.2).',
          '黑死病及于小亚细亚（1347—1348年），然此侯国及其区域皆无死亡计数：一般（G9.2）。', 'bd_notoll', 's415_bd_mideast')
G_IRAN = ('Records of the Black Death in Iran are lacking, and no famine or toll of a tenth is recorded: ordinary (G9.2).',
          '伊朗之黑死病缺乏记载，亦无饥荒或十分之一死亡之记录：一般（G9.2）。', 'bd_none', 's415_bd_mideast')
G_ARAB = ('Records of the Black Death in Arabia are lacking, and no famine or toll of a tenth is recorded: ordinary (G9.2).',
          '阿拉伯半岛之黑死病缺乏记载，亦无饥荒或十分之一死亡之记录：一般（G9.2）。', 'bd_none', 's415_bd_mideast')
G_NONE = ('No toll of the Black Death is recorded in these lands, nor any famine of a tenth: ordinary (G9.2).',
          '此地无黑死病死亡之记载，亦无十分之一之饥荒：一般（G9.2）。', 'bd_none', 's415_bd_mideast')
G_NUBIA = ('The Black Death reached Upper Egypt (1349) but is not recorded in Nubia; no famine or toll of a tenth: ordinary.',
           '黑死病及于上埃及（1349年），然努比亚未见记载；亦无饥荒或十分之一死亡：一般。', 'bd_none', 's415_bd_mideast')
BD_C = {
 'P00199-10': G_IRL, 'P00510-02': G_IRL, 'P00511-06': G_IRL, 'P02079-06': G_IRL, 'P02080-01': G_IRL, 'P02082-10': G_IRL,
 'P02081-01': ('No record of the Black Death\'s toll in the Isles: subsistence farming, dearth and raiding, as elsewhere.',
               '群岛无黑死病死亡之记载：自给农业，时有饥荒与劫掠，与他处同。', 'bd_none', 's415_bd_ireland'),
 'P02092-01': G_PYR, 'P00606-05': G_PYR, 'P02146-04': G_PYR,
 'P02088-08': ('The area about Bruges was largely spared by the Black Death (Carpentier\'s map); the civil war is Governance: no toll of a tenth.',
               '布鲁日一带基本未遭黑死病（卡尔庞捷之图）；内战属治理：无十分之一死亡之记载。', 'bd_spared', 's415_bd_spared'),
 'P00685-10': ('Milan suffered very little in 1348, its gates closed (Hunt); no toll of a tenth in the state is recorded: ordinary.',
               '1348年米兰闭城，受害甚轻；全邦无十分之一死亡之记载：一般。', 'bd_spared', 's415_bd_spared'),
 'P00355-10': ('The Black Death of 1347-1352 seems to have left Bohemia unscathed (Mengel); no famine or toll of a tenth recorded: ordinary.',
               '1347—1352年黑死病似未及波希米亚（门格尔）；无饥荒或十分之一死亡之记载：一般。', 'bd_spared', 's415_bd_spared'),
 'P02040-01': ('Poland, reached only in 1351, was little touched by the Black Death, its grain prices steady; no toll of a tenth recorded.',
               '波兰1351年方遭黑死病，受害甚轻，粮价平稳；无十分之一死亡之记载。', 'bd_spared', 's415_bd_spared'),
 'P02048-03': ('Plague is recorded in Silesia, but east-central Europe was lightly struck by the Black Death; no toll of a tenth recorded.',
               '西里西亚有疫病之记载，然中东欧遭黑死病甚轻；无十分之一死亡之记载。', 'bd_spared', 's415_bd_spared'),
 'P00367-10': ('The Black Death reached Hungary (1349), but its sources are thin and east-central Europe was lightly struck; no toll of a tenth recorded.',
               '黑死病及于匈牙利（1349年），然史料稀少，中东欧受害较轻；无十分之一死亡之记载。', 'bd_spared', 's415_bd_spared'),
 'P00584-07': ('The Black Death is not recorded in Lithuania\'s lands; no famine or toll of a tenth, and no public provision: ordinary.',
               '立陶宛之地未见黑死病之记载；无饥荒或十分之一死亡，亦无公共救济：一般。', 'bd_none', 's415_bd_east'),
 'P00633-01': ('No record of the Black Death or of a famine toll of a tenth in Wallachia: ordinary for its time.',
               '瓦拉几亚无黑死病或十分之一饥荒死亡之记载：同时代一般水平。', 'bd_none', 's415_bd_europe'),
 'P00591-06': G_ASIA, 'P01955-01': G_ASIA, 'P00599-04': G_ASIA, 'P00621-05': G_ASIA, 'P00624-04': G_ASIA, 'P00632-05': G_ASIA,
 'P01953-02': G_ASIA, 'P00641-04': G_ASIA, 'P00614-02': G_ASIA, 'P00622-05': G_ASIA, 'P00637-04': G_ASIA, 'P00650-01': G_ASIA,
 'P01954-02': G_ASIA, 'P01956-01': G_ASIA,
 'P00625-02': ('Plague struck Smyrna in 1348 and drove off the crusaders, but no toll is recorded for the beylik: ordinary (G9.2).',
               '1348年疫病袭士麦那，十字军因而撤离，然此侯国无死亡计数：一般（G9.2）。', 'bd_notoll', 's415_bd_mideast'),
 'P01933-06': ('The Black Death struck Syria and Mesopotamia (1348-1349), but no toll is recorded for Mardin: ordinary (G9.2).',
               '黑死病袭叙利亚与两河流域（1348—1349年），然马尔丁无死亡计数：一般（G9.2）。', 'bd_notoll', 's415_bd_mideast'),
 'P01940-02': ('The Black Death struck Syria and Mesopotamia (1348-1349), but no toll is recorded for Hisn Kayfa: ordinary (G9.2).',
               '黑死病袭叙利亚与两河流域（1348—1349年），然希森凯伊法无死亡计数：一般（G9.2）。', 'bd_notoll', 's415_bd_mideast'),
 'P00550-08': ('The Black Death struck neighbouring Syria (1348), but no toll is recorded for Cilicia: ordinary (G9.2).',
               '黑死病袭邻近之叙利亚（1348年），然奇里乞亚无死亡计数：一般（G9.2）。', 'bd_notoll', 's415_bd_mideast'),
 'P00638-01': ('Mosul and Baghdad suffered plague in 1349, but no toll is recorded for the sultanate: ordinary (G9.2).',
               '1349年摩苏尔与巴格达遭疫，然本国无死亡计数：一般（G9.2）。', 'bd_notoll', 's415_bd_mideast'),
 'P01067-09': ('Plague reached Mecca with the pilgrims in 1349, but no toll is recorded: ordinary (G9.2).',
               '1349年疫病随朝觐者及于麦加，然无死亡计数：一般（G9.2）。', 'bd_notoll', 's415_bd_mideast'),
 'P00577-04': ('Plague reached Yemen in 1351 with al-Mujahid\'s return from Cairo, but no toll is recorded: ordinary (G9.2).',
               '1351年疫病随穆贾希德自开罗归国及于也门，然无死亡计数：一般（G9.2）。', 'bd_notoll', 's415_bd_mideast'),
 'P01945-06': G_ARAB, 'P01949-03': G_ARAB, 'P00534-01': G_ARAB, 'P00596-02': G_ARAB,
 'P01943-04': G_IRAN, 'P01958-03': G_IRAN, 'P00508-04': G_IRAN, 'P00583-04': G_IRAN, 'P00629-01': G_IRAN, 'P01959-01': G_IRAN,
 'P00635-04': G_IRAN, 'P00642-01': G_IRAN, 'P01960-02': G_IRAN, 'P00480-06': G_IRAN,
 'P00353-06': G_NONE, 'P00445-12': G_NONE, 'P01957-01': G_NONE, 'P00586-05': G_NONE, 'P00574-10': G_NONE,
 'P00248-03': G_NUBIA, 'P02228-01': G_NUBIA,
 'P00283-11': ('War and Arab migration; the Black Death reached Upper Egypt (1349) but is not recorded in Makuria: ordinary.',
               '战乱与阿拉伯人迁入；黑死病及于上埃及（1349年），然马库里亚未见记载：一般。', 'bd_none', 's415_bd_mideast'),
}
for pid, (en, zh, rk, src) in BD_C.items():
    put(pid, 'soc', 'C', en, zh, 'D1', rk, src)
assert len(BD_D) == 23 and len(BD_C) == 61 and not set(BD_D) & set(BD_C)

# D2: capital-only tolls (lines give the share; C stands)
put('P00509-09', 'soc', 'C', 'The plague of 1400 killed some 12,000 in the city, about 5 percent of the state\'s people: under a tenth (G9.2).',
    '1400年疫病城中死者约一万二千，约占全邦人口百分之五：不足十分之一（G9.2）。', 'D2', 'cap', 'enwiki')
put('P00590-10', 'soc', 'C', 'Cairo lost some 90,000 in the plague of 1429-1430 (Dols), about 2 percent of the realm\'s people: under a tenth (G9.2).',
    '1429—1430年疫病开罗死者约九万（多尔斯），约占全国人口百分之二：不足十分之一（G9.2）。', 'D2', 'cap', 'enwiki')
# D3: Justinian's plague
put('P00207-07', 'soc', 'C', 'War, and Justinian\'s plague reached Spain in the 540s; its toll is disputed and none is recorded for the kingdom (G9.2).',
    '战乱；查士丁尼瘟疫于540年代及于西班牙，其死亡率有争议，本国无计数（G9.2）。', 'D3', 'just', 's415_justinian')

# D4: one court or school (13 A->B)
COURT = {
 'P00233-01': ('Liu Xie\'s Wenxin diaolong, Zhong Rong\'s Shipin and Xiao Tong\'s circle: one court\'s criticism, read later across East Asia.',
               '刘勰《文心雕龙》、钟嵘《诗品》与萧统文学集团：一朝之文论，后传于东亚。'),
 'P00231-02': ('Harsha\'s plays and Bana\'s Harsacarita, with Chinese and Korean students at Nalanda, a Gupta foundation: one court\'s letters.',
               '戒日王之剧作与波那《戒日王传》，中、朝学子游学笈多所建之那烂陀：一宫廷之文学。'),
 'P00242-07': ('Bede\'s History and AD dating, later used across the West, and the Lindisfarne Gospels: one school\'s and one scholar\'s work.',
               '比德《英吉利教会史》与公元纪年，后为西方通用，及《林迪斯法恩福音书》：一学派一学者之作。'),
 'P01363-01': ('Fazang\'s Huayan school and Yijing\'s translations, taken up in Silla and Japan: one school and one translator in fifteen years.',
               '法藏华严宗与义净译经，传于新罗、日本：十五年间一学派一译家。'),
 'P00306-05': ('Borobudur, Kalasan and Sewu, the greatest Buddhist monuments of the age, with their style carried to Srivijaya: one monument group.',
               '婆罗浮屠、卡拉山与塞乌寺为当世最大佛教建筑，其风格传至室利佛逝：一组建筑。'),
 'P00313-09': ('Al-Tabari and Baghdad\'s scholars at work; his History came only in 915 (G4.2): one city\'s learning in these sixteen years.',
               '塔巴里与巴格达学者治学；其史书成于915年（G4.2）：此十六年间仅一城之学。'),
 'P00316-03': ('Madinat al-Zahra and al-Hakam II\'s library, reported at 400,000 volumes: one court\'s palace city and library.',
               '扎赫拉宫城与哈卡姆二世藏书，据称四十万卷：一宫廷之宫城与藏书。'),
 'P00410-01': ('Dong Yuan\'s landscapes, later the model of Chinese brush painting, and Feng Yansi\'s ci: one court\'s painters and poets.',
               '董源山水后为笔墨之范，冯延巳之词：一宫廷之画家与词人。'),
 'P00433-05': ('Firdawsi\'s Shahnameh, later read from Anatolia to India, al-Biruni\'s India and Unsuri: one court\'s poets and scholars.',
               '菲尔多西《列王纪》后传诵于安纳托利亚至印度，比鲁尼《印度志》与温苏里：一宫廷之诗人学者。'),
 'P00424-06': ('Vijñāneśvara\'s Mitākṣarā, later the inheritance law of most of India, and Bilhaṇa: one jurist\'s book and one court poet.',
               '《密塔娑罗》后为印度多数地区之继承法，与比尔诃那：一法学家之书与一宫廷诗人。'),
 'P00426-04': ('Huizong\'s painting academy and Along the River, followed in Goryeo and Jin: one court\'s painting in a 27-year phase.',
               '徽宗画院与《清明上河图》，为高丽、金所效：二十七年间一宫廷之绘画。'),
 'P00598-02': ('Rashid al-Din\'s Jami al-tawarikh, Persian painting from Chinese models and the Soltaniyeh dome: one vizier\'s workshop and one tomb.',
               '拉施特《史集》、仿中国画法之波斯绘画与苏丹尼耶穹顶：一宰相之书坊与一陵墓。'),
 'P00355-10': ('The first university of central Europe (1348), Parler\'s St Vitus and Hus\'s preaching: one court\'s foundations, above the ordinary.',
               '中欧首所大学（1348年）、帕尔莱尔之圣维特大教堂与胡斯布道：一宫廷之创设，高于一般。'),
}
for pid, (en, zh) in COURT.items():
    put(pid, 'cult', 'B', en, zh, 'D4', 'court', 'enwiki')

# D6: the label screen (lines above C; three S lines)
put('P00425-04', 'econ', 'B', 'Controlled the Sofala gold trade: rich on one resource, below Cairo and Song.',
    '控制索法拉黄金贸易：凭单一资源而富，未及开罗与宋。', 'D6', 'reg', 'enwiki')
put('P00225-07', 'mil', 'B', 'Beat the Umayyad raid at Tours (732) and subdued Frisia, Alamannia and Provence: first among its neighbours, below the caliphate.',
    '图尔之战（732年）挫倭马亚之袭，平弗里西亚、阿勒曼尼亚与普罗旺斯：称雄邻近，逊于哈里发国。', 'D6', 'reg', 'enwiki')
put('P00257-04', 'mil', 'B', 'Broke the Heruli (508) and moved into Pannonia (526): a rising power among its neighbours on the Danube.',
    '破赫鲁利人（508年），入潘诺尼亚（526年）：多瑙河畔诸邻中崛起之势力。', 'D6', 'label', 'enwiki')
put('P00207-09', 'cult', 'B', 'Isidore\'s Etymologiae, read from Spain to England and Germany for a thousand years: one scholar\'s work, breadth not met.',
    '伊西多尔《词源》自西班牙至英格兰、日耳曼传读千年：一人之作，广度未达。', 'D6', 'reg', 'enwiki')
put('P00225-06', 'cult', 'B', 'Luxeuil and the Irish-founded monasteries and Dagobert\'s Saint-Denis: monastic learning above the ordinary of its age.',
    '吕克瑟伊等爱尔兰人所建修院与达戈贝尔特之圣德尼：修院学术高于同时代一般。', 'D6', 'reg', 'enwiki')
put('P00225-09', 'cult', 'A', 'Carolingian minuscule and the copied classics, Einhard and Hrabanus, taken up from England to Italy: with Baghdad a centre of learning.',
    '加洛林小写体与所抄古典，艾因哈德与赫拉班，自英格兰至意大利所用：与巴格达并为学术中心。', 'D6', 'reg', 'enwiki')
put('P00232-02', 'cult', 'B', 'The first state south of the Sahara to adopt Islamic law; "Takrur" became the Arab name for West Africans.',
    '撒哈拉以南首个采行伊斯兰法之国；“塔克鲁尔”成为阿拉伯人对西非人之称。', 'D6', 'reg', 'enwiki')
put('P00266-05', 'cult', 'S', 'Tang law, script, Buddhism and poetry were adopted wholesale by Japan, Silla and Bohai: reach across a macro-region for a millennium.',
    '唐律、文字、佛教与诗歌为日本、新罗、渤海全面吸收：影响跨越大区域达千年。', 'D6', 'reach', 'enwiki')
put('P00313-02', 'econ', 'S', 'Baghdad was the centre of a trade and currency system from the Atlantic to China (dinar and dirham): reach across civilisations.',
    '巴格达为自大西洋至中国的贸易与货币体系中心（第纳尔、迪尔汗）：影响跨越诸文明。', 'D6', 'reach', 'enwiki')
put('P00313-02', 'cult', 'S', 'The House of Wisdom translated and extended Greek, Persian and Indian learning, passed on to Muslim and Latin scholars: reach across civilisations.',
    '智慧宫翻译并发展希腊、波斯、印度学术，传于穆斯林与拉丁学者：影响跨越诸文明。', 'D6', 'reach', 'enwiki')
put('P00561-02', 'mil', 'S', 'Conquests from Korea to Hungary and Baghdad (1258) reshaped the security of several civilisations: reach across continents.',
    '征服自高丽至匈牙利、巴格达（1258年），重塑多个文明安全格局：影响跨越诸大洲。', 'D6', 'reach', 'enwiki')

# D6: the regional C lines, by stock wording (scope: phases with their mid-year in 500-1499)
STOCK = {
 ('cult', 'Churches and monasteries in the regional style.'):
   ('Churches and monasteries in the common forms of its age; no work of note.', '教堂与修院循当世通行之式；无著名作品。'),
 ('cult', 'Ordinary for the Rus\' of its time.'):
   ('Churches and chronicles in the common forms of its age; no work of note.', '教堂与编年史循当世通行之式；无著名作品。'),
 ('cult', 'Ordinary output in the Arabic Islamic tradition.'):
   ('Mosques and Arabic letters in the common forms of its age; no work of note.', '清真寺与阿拉伯文字循当世通行之式；无著名作品。'),
 ('cult', 'Ordinary output in the Persianate Islamic tradition.'):
   ('Mosques and Persian letters in the common forms of its age; no work of note.', '清真寺与波斯文字循当世通行之式；无著名作品。'),
 ('soc', 'Ordinary for the medieval Caucasus.'):
   ('Farming and herding as elsewhere; no famine, toll of a tenth or public provision recorded: ordinary.', '农牧如常；未见饥荒、十分之一死亡或公共救济之记载：一般。'),
 ('tech', 'Boat building, iron and gold working: the ordinary technology of the island ports.'):
   ('Boat building, iron and gold working: the ordinary toolkit of its age.', '造船、冶铁与金工：当世通行技术。'),
 ('tech', 'Early Islamic Maghrebi farming, irrigation and building of the period.'):
   ('Irrigated farming, mills and mud-brick building: the ordinary toolkit of its age.', '灌溉农业、磨坊与土坯建筑：当世通行技术。'),
 ('tech', 'Irrigation, brick temples and bronze casting: the ordinary technology of the Burmese kingdoms.'):
   ('Irrigation, brick building and bronze casting: the ordinary toolkit of its age.', '灌溉、砖构与青铜铸造：当世通行技术。'),
 ('tech', 'Sahelian farming, herding, iron and cavalry of the period.'):
   ('Farming, herding and iron working: the ordinary toolkit of its age; cavalry is Military (G3.1).', '农牧与冶铁：当世通行技术；骑兵属军事（G3.1）。'),
 ('tech', 'Standard Rajput arms, cavalry and hill forts.'):
   ('The ordinary toolkit of its age; arms, cavalry and hill forts are Military (G3.1).', '当世通行技术；兵器、骑兵与山堡属军事（G3.1）。'),
 ('tech', 'Standard Sahelian iron, cavalry and earthen building of the period.'):
   ('Iron working and earthen building: the ordinary toolkit of its age; cavalry is Military (G3.1).', '冶铁与土构建筑：当世通行技术；骑兵属军事（G3.1）。'),
 ('tech', 'Standard Sudanic iron, cavalry, cotton weaving and earthen building of the period.'):
   ('Iron working, cotton weaving and earthen building: the ordinary toolkit of its age.', '冶铁、棉织与土构建筑：当世通行技术。'),
 ('tech', 'Temples in the Karnataka Dravida manner are counted under Culture (G3.1): the ordinary toolkit of its age.'):
   ('Temples are counted under Culture (G3.1); nothing beyond the ordinary toolkit of its age is recorded.', '神庙计入文化（G3.1）；未见高于当世通行技术之记载。'),
 ('tech', 'The usual technology of medieval Western Europe.'):
   ('The heavy plough, water mills and stone building: the ordinary toolkit of its age.', '重犁、水磨与石构建筑：当世通行技术。'),
 ('tech', 'Wet-rice irrigation and iron working: the ordinary technology of the uplands.'):
   ('Wet-rice irrigation and iron working: the ordinary toolkit of its age.', '水稻灌溉与冶铁：当世通行技术。'),
}
ph = {p['phase_id']: p for p in d.t['phases']}
def mid(pid):
    p = ph[pid]; return (int(p['start']) + int(p['end'])) / 2 if p['end'] else 9999
nstock = 0
for r in d.t['ratings']:
    pid = r['scope_id']
    if pid not in ph or not (500 <= mid(pid) < 1500):
        continue
    for dim in DIMS:
        k = (dim, r[f'{dim}_why_en'])
        if k in STOCK:
            assert r[dim] == 'C', (pid, dim)
            put(pid, dim, 'C', *STOCK[k], 'D6', 'reg', 'enwiki'); nstock += 1
assert nstock == 86, nstock

# ------------------------------------------------------------------ D5: the Empire split at 1438 (G4.6)
EMP_OLD, EMP = 'P00338-12', 'P00338'
d.set_phase(EMP_OLD, source='enwiki;s415_empire', reason='G4.6 split at 1438 (S415 D5 a)', start=1438,
            name_en='The first Habsburg emperors', name_zh='哈布斯堡初期诸帝',
            note_en='From the election of Albert II of Habsburg (1438): Frederick III (1440–1493) and his imperial coronation (1452), Gutenberg\'s press at Mainz (about 1450), the Hungarian conquest of Vienna (1485), Maximilian\'s election (1486), until the Diet of Worms (1495).',
            note_zh='自哈布斯堡之阿尔布雷希特二世当选（1438年）起：腓特烈三世（1440—1493年）及其加冕（1452年），美因茨之古腾堡印刷机（约1450年），匈牙利陷维也纳（1485年），马克西米利安当选（1486年），至沃尔姆斯帝国议会（1495年）止。')
d.set_measure(EMP_OLD, source='cliopatria', reason='phase re-cut to 1438-1495 (S415 D5 a)', area_kkm2='700.4', area_year='1440',
              population_year='1450',
              note_en='Area: derived, Cliopatria\'s "(Holy Roman Empire)" composite for 1440–1449 (897.3), less the Kingdom of Bohemia (128.1) and the Teutonic Order (68.8), polities of their own: 700.4 thousand km². Population: about 11 million, rough estimate as for 1400 (slow recovery after the plagues).',
              note_zh='面积：推算，Cliopatria 1440—1449年“(神圣罗马帝国)”复合多边形（897.3），减去另为政权之波希米亚王国（128.1）与条顿骑士团（68.8）：700.4千平方公里。人口：约11百万，粗略估计同1400年（疫后恢复迟缓）。')
row = {c: '' for c in d.cols['phases']}
NEWE = d.next_phase_id(EMP)
row.update({'phase_id': NEWE, 'polity_id': EMP, 'start': '1356', 'end': '1438',
            'name_en': 'The seven electors to Sigismund', 'name_zh': '七选帝侯至西吉斯蒙德',
            'note_en': 'From the Golden Bull (1356): the seven electors, Charles IV\'s Prague, the deposition of Wenceslaus (1400), the Great Schism and the Council of Constance (1414–1418), the Hussite wars, until Sigismund\'s death and the election of Albert II (1437–1438).',
            'note_zh': '自金玺诏书（1356年）起：七大选帝侯，查理四世之布拉格，废黜文策尔（1400年），教会大分裂与康斯坦茨会议（1414—1418年），胡斯战争，至西吉斯蒙德去世与阿尔布雷希特二世当选（1437—1438年）止。'})
d.t['phases'].append(row); d._touch('phases')
d._note('add_phase', NEWE, f'{d.label(EMP)}: 1356–1438 The seven electors to Sigismund (G4.6 split, {SES} D5 a)', 'enwiki;s415_empire')
d.set_measure(NEWE, source='cliopatria', reason=f'new phase ({SES} D5 a)', area_kkm2='761.4', area_year='1400', area_method='derived',
              area_source='cliopatria', area_certainty='probable', population_m='11', population_year='1400', population_method='estimate',
              population_source='enwiki', population_certainty='disputed',
              note_en='Area: derived, Cliopatria\'s "(Holy Roman Empire)" composite for 1400 (1,035.1; the Bohemian crown lands 129.1), less the Kingdom of Bohemia and the Teutonic Order (polities of their own): 761.4 thousand km². Population: estimate for 1400, about 11 million (after the Black Death).',
              note_zh='面积：推算，Cliopatria 1400年“(神圣罗马帝国)”复合多边形（1,035.1；波希米亚王冠领地129.1），减去另为政权之波希米亚王国与条顿骑士团：761.4千平方公里。人口：1400年估计，约11百万（黑死病之后）。')
for dim, (g, en, zh) in {
 'mil': ('C', 'Frederick III lost Vienna to Matthias Corvinus (1485) and the princes fought their own wars: no imperial army of note (§4.2 C).',
         '腓特烈三世失维也纳于马加什（1485年），诸侯各自为战：帝国无可称道之军（§4.2 C）。'),
 'cult': ('B', 'Nicholas of Cusa, Regiomontanus and new universities at Freiburg, Basel and Tübingen: above the ordinary, below Florence (the ladder).',
          '库萨的尼古拉、雷吉奥蒙塔努斯与弗莱堡、巴塞尔、图宾根诸新大学：高于一般，未及佛罗伦萨（阶梯）。'),
 'gov': ('C', 'Integration weak: princes and towns ran their own lands and feuds, Vienna lost (1485); the Reichskammergericht came only in 1495.',
         '整合为弱：诸侯与城市各治其地、私斗不绝，失维也纳（1485年）；帝国最高法院迟至1495年。'),
 'tech': ('A', 'Movable-type printing at Mainz (about 1450) and silver liquation from copper in the mines: at the world frontier with Ming, a lasting economic edge.',
          '美因茨之活字印刷（约1450年）与矿山银铜熔析法：与明并处世界前沿，经济优势持久。'),
}.items():
    put(EMP_OLD, dim, g, en, zh, 'D5', 'split', 'enwiki;s415_empire')
NEW_CELLS = {
 'econ': ('B', 'The Hanse at its height and the Nuremberg and Augsburg trade: rich, below Italy and Flanders (the ladder).',
          '汉萨同盟鼎盛，纽伦堡与奥格斯堡之贸易：富庶，未及意大利与佛兰德（阶梯）。'),
 'mil': ('C', 'Lost to the Swiss at Sempach (1386) and to the Hussites (1420-1431): no imperial army of note (§4.2 C).',
         '败于瑞士人于森帕赫（1386年）与胡斯派（1420—1431年）：帝国无可称道之军（§4.2 C）。'),
 'cult': ('B', 'The universities of Vienna, Heidelberg, Cologne and Leipzig and the Council of Constance: above the ordinary, below Florence (the ladder).',
          '维也纳、海德堡、科隆、莱比锡诸大学与康斯坦茨会议：高于一般，未及佛罗伦萨（阶梯）。'),
 'tech': ('C', 'Nuremberg\'s paper mill (1390) and town clocks were received crafts; printing came after the phase (G4.2): the ordinary toolkit.',
          '纽伦堡造纸坊（1390年）与城钟皆传入之技；印刷在本阶段之后（G4.2）：当世通行技术。'),
 'gov': ('C', 'Integration weak: princes, town leagues and feuds; Succession ordinary: Wenceslaus deposed (1400) without breaking the realm.',
         '整合为弱：诸侯、城市同盟与私斗；更替一般：废文策尔（1400年）而国未裂。'),
 'soc': ('C', 'Plague returned in waves after 1356, with no toll of a tenth recorded; no famine or public provision of note: ordinary.',
         '1356年后疫病屡发，未见十分之一死亡之记载；无饥荒，亦无可称道之公共救济：一般。'),
}

# ------------------------------------------------------------------ D7: Venice 1381-1508 area
d.set_measure('P00297-02', source='cliopatria', reason='Cliopatria peak in the phase (S415 D7 a; S414 section 8)', area_kkm2='64.2', area_year='1495',
              note_en='Area: about 64.2 thousand km² (Cliopatria "Republic of Venice" 1492–1501, with Cyprus), the peak of the phase; 52.6 in 1450. Population: about 1.5 million (the Terraferma, Dalmatia and the Stato da Màr); rough estimate.',
              note_zh='面积：约64.2千平方公里（Cliopatria“Republic of Venice”1492—1501年，含塞浦路斯），本阶段峰值；1450年为52.6。人口：约1.5百万（大陆领地、达尔马提亚与海上领地）；粗略估计。')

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
    zh = [f'{SES} M1d收尾第二部分（评分标准{RUBRIC}）：']
    srcs = []
    for dim in DIMS:
        if dim not in CELLS[sid]:
            continue
        g, l_en, l_zh, dn, rk, src = CELLS[sid][dim]
        a = old[dim]
        if dn in ('D6',) or rk in ('bd_spared', 'bd_notoll', 'bd_none', 'cap', 'just', 'split', 'reach'):
            pass
        assert old[f'{dim}_why_en'] != l_en, (sid, dim, 'line unchanged')
        if rk == 'bd_d': assert a in ('C', 'B'), (sid, a)
        if rk == 'court': assert a == 'A', (sid, a)
        if dn == 'D6' or rk in ('bd_spared', 'bd_notoll', 'bd_none', 'cap', 'just'): assert a == g, (sid, dim, a, g)
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = g, l_en, l_zh
        r_en, r_zh = RS[rk]; g_en, g_zh = DN[dim]
        if a != g:
            en.append(f'Changed {g_en} {a}->{g} ({dn} a): {r_en}'); zh.append(f'改{g_zh}{a}->{g}（{dn} a）：{r_zh}')
        else:
            en.append(f'{g_en} {g} kept, line re-worded ({dn} a): {r_en}'); zh.append(f'{g_zh}{g}维持，理由改写（{dn} a）：{r_zh}')
        log.append((sid, dim, a, g, dn))
        for s in src.split(';'):
            if s not in srcs: srcs.append(s)
    if sid == EMP_OLD:
        en.append('Phase re-cut to 1438-1495 by the G4.6 split at 1438 (D5 a): it ranked third in 1375 on printing of about 1450; the years 1356-1438 are ' + NEWE + '. Econ B and its line kept; Governance tests O0 A0 L0 S0 I- (total -1) -> C by G8.3.')
        zh.append(f'依G4.6于1438年拆分，本阶段改为1438—1495年（D5 a）：原于1375年凭约1450年之印刷居第三；1356—1438年为{NEWE}。经济B及其理由维持；治理五项 秩0 行0 法0 更0 整-（合计-1），按G8.3为C。')
    src = ';'.join(srcs)
    en.append(f'Other cells kept. Source: {src}.'); zh.append(f'其余各格维持。来源：{src}。')
    check_len(sid, f)
    f['note_en'] = old['note_en'] + ' ' + ' '.join(en)
    f['note_zh'] = old['note_zh'] + ''.join(zh)
    d.set_rating(sid, source=src, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    for q in ('dur', 'area', 'pop'):
        assert new[q] == old[q] or sid == EMP_OLD, (sid, q, old[q], new[q])

# the new Empire phase
f = {}
for dim, (g, e, z) in NEW_CELLS.items():
    f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = g, e, z
    log.append((NEWE, dim, '', g, 'D5'))
check_len(NEWE, f)
f['note_en'] = (f'{SES} {PART}, part 2 (rubric {RUBRIC}): new phase from the G4.6 split of the Holy Roman Empire at 1438 (D5 a); all six '
                'dimensions read against the E06 rungs. Governance tests O0 A0 L0 S0 I- (total -1) -> C by G8.3. Source: enwiki;s415_empire;cliopatria.')
f['note_zh'] = (f'{SES} M1d收尾第二部分（评分标准{RUBRIC}）：依G4.6于1438年拆分神圣罗马帝国所生之新阶段（D5 a）；六项维度均依E06阶梯判读。'
                '治理五项 秩0 行0 法0 更0 整-（合计-1），按G8.3为C。来源：enwiki;s415_empire;cliopatria。')
d.set_rating(NEWE, source='enwiki;s415_empire;cliopatria', rubric_version=RUBRIC, prompt_version='rating-v1', method='ai_assisted', rated_on=TODAY, **f)

ch = [x for x in log if x[2] and x[2] != x[3]]
print(f'{SES}: {len(CELLS)} rows rewritten, new phase {NEWE}; {len([x for x in log if x[2]])} cells re-read or re-worded; {len(ch)} grade changes')
from collections import Counter
print('  ', dict(Counter((x[1], x[2] + '->' + x[3]) for x in ch)))
d.save()
