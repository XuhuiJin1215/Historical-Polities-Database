"""S425 — Stage M1e close, part 1: rubric v4.4. The four rubric anchors of ladder eras E07-E08 re-fixed against the
A test and the ladder, with the G4.6 splits of the Ottoman (anchor 11) and Mughal (anchor 8) phases.

Scope (roadmap Stage M1, M1e; S416 D1, D2, D3; S417-S424). The era sessions of M1e left the anchors untouched because
their grades and lines are fixed in the rubric (section 5) and change only by a rubric amendment. This script rewrites
their four rating rows under rubric 4.4:
  no. 8  P00782-02 Mughal Empire, re-cut to 1556-1658      no. 18 P00542-07 Kingdom of Benin (1504-1606)
  no. 11 P00621-02 Ottoman Empire, re-cut to 1451-1566     no. 22 P00812-02 Dutch Republic (1648-1713)
and adds the two phases the splits make (Ottoman 1566-1683, Mughal 1658-1707), each graded on all six dimensions.
The documents of the amendment (docs/rating-rubric.md v4.4, docs/rating-ladder.md v4.4, docs/prompts/rating-v1.md,
RUBRIC_VERSION in scripts/build.py, the default in scripts/edit_ops.py, the reviewed V28 warning of the Mughal anchor)
are written after it by notes/scripts/s425_install_docs.py; the ladder amendments of E07-E08 are documents only (the
data carry those grades from S417-S424).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-04-S425-M1e-close-1.md):
  D3  Anchor 11, Ottoman: the phase of 1451-1683 split at 1566 (Suleiman's death; G4.6: first on every board
      1500-1675, and Military, Governance and Social welfare move at a datable point); the anchor keeps its ID on
      1451-1566 as "Mehmed II to Suleiman I"; the new phase 1566-1683 is graded A A A C C C | b: kept whole.
  D4  Anchor 11 grades A S A B A B kept; every line rewritten: the A lines name their comparison, the S line its
      reach, the law moved out of Culture (section 4.3), Technology on Piri Reis's charts (science, the B row; guns
      are Military, G3.1) | b: Technology C (the charts as one work, received gunnery).
  D5  Anchor 8, Mughal: the phase of 1556-1707 split at 1658 (Aurangzeb's accession; G4.6: first or second
      1575-1700, and Culture and Governance move at a datable point); the anchor keeps its ID on 1556-1658 as
      "Akbar to Shah Jahan"; the new phase 1658-1707 is graded A A B B B C | b: kept whole.
  D6  Anchor 8 grades A A A B A C: Social welfare B->C (the Deccan famine of 1630-1632, up to 7.4 million in
      Gujarat and the Deccan, about a twentieth of the empire, read as a share as Austria's Bohemia in S423; no
      livelihood fact for most years, G9.3); Area A->B by the re-cut measure (2.87 million km2 in 1640-1647)
      | b: Social welfare B kept.
  D7  Anchor 18, Benin: Technology B->C (brass casting came from Ife and the plaques are art, G3.1; the walls are
      defences); Social welfare B->C (limited evidence, G9.3); Governance B kept on the tests + + 0 0 0 (the
      contested accessions of the old line lie outside the phase: Esigie's war with Arhuaran opened it) | b: B, B.
  D8  Anchor 22, Dutch Republic: grades S A A A A B kept; Grotius (1625) and the fluyt (1590s) credited to the
      phase of 1588-1648 (G4.2), the lines rewritten on the phase's own facts; Social welfare B (bondage in the
      colonies counts against A, G9.1) | b: Social welfare A (the highest wages and urban literacy of the age).
  D10 Rows record rubric 4.4; the 5,457 rows of M1c-M1e stay on 4.0-4.3.
Governance lines in the five-test form; each row's note gives the tests. Every row's note names the session, each
changed or re-worded cell with its decision and reason, and the source keys (Xuhui's standing instruction, S379).
Run from the repo root:  python changes/S425_M1e_close_v44.py   then  python ../notes/scripts/s425_install_docs.py .
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S425'
PART = 'M1e close'
RUBRIC = '4.4'
TODAY = '2026-12-04'
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
DN = {'econ': ('Econ', '经济'), 'mil': ('Mil', '军事'), 'cult': ('Cult', '文化'), 'tech': ('Tech', '科技'),
      'gov': ('Gov', '治理'), 'soc': ('Soc', '民生')}
ZT = {'O': '秩', 'A': '行', 'L': '法', 'S': '更', 'I': '整'}

# ---------------------------------------------------------------- reasons
RS = {
 'cmp': ('the A line now names the comparison of the A test (G7).', 'A之理由写明A的检验所比较之对象（G7）。'),
 'reach': ('the S line names its reach across continents (the S test, G1; applied in S374 and not re-opened).',
           'S之理由写明其跨大洲之影响范围（S的检验，G1；S374已检验，不再重开）。'),
 'g31': ('the stored line stood on another dimension\'s fact (G3.1); the line now names the dimension\'s own facts.',
         '原理由所据实属他维度之事实（G3.1）；改写为本维度自身之事实。'),
 'split': ('the line re-worded for the re-cut years of the phase (G4.6 split).', '理由按拆分后之本阶段年代改写（G4.6拆分）。'),
 'date': ('the stored line named facts of another phase (G4.2); the line now names the phase\'s own facts.',
          '原理由所举为他阶段之事实（G4.2）；改写为本阶段自身之事实。'),
 'law': ('Suleiman\'s kanun is law, an institution (section 4.3: Governance), and was counted there; Culture now rests on '
         'architecture and the court arts taken up across the provinces and beyond.',
         '苏莱曼法典属制度（第4.3节：计入治理），已于治理计入；文化改据建筑与宫廷艺术为各省及境外所取法。'),
 'ott_t': ('guns and siege works are Military (G3.1); Piri Reis\'s world map (1513) and sailing manual (1521), copied over '
           'forty times, are science of more than local importance without a lasting economic advantage: the B row.',
           '火炮与攻城属军事（G3.1）；皮里·雷斯之世界地图（1513年）与航海书（1521年，传抄四十余本）为超出本地意义之科学，而无持久经济优势：B档。'),
 'mug_s': ('the Deccan famine of 1630-1632 killed up to 7.4 million in Gujarat and the Deccan, about a twentieth of the empire '
           '(G9.2: B at most); read as a share, as Austria\'s Bohemia (S423); "prosperous cities" is no livelihood fact (G9.3).',
           '1630—1632年德干饥荒致古吉拉特与德干至多七百四十万人死，约占帝国二十分之一（G9.2：至多B）；按比例判读，同奥地利之波希米亚（S423）；“城市繁荣”非生计事实（G9.3）。'),
 'mug_t': ('artillery is Military (G3.1); cotton printing and dyeing, sought from Europe to Japan, carry the B row.',
           '火炮属军事（G3.1）；棉布印染行销自欧洲至日本，足当B档。'),
 'ben_t': ('lost-wax brass casting came by tradition from Ife and the plaques are art, credited under Culture; the walls are '
           'defences (G3.1): the ordinary toolkit.',
           '失蜡铸铜相传得自伊费，铜牌属艺术，计入文化；城墙属防御（G3.1）：当世通行技术。'),
 'ben_g': ('read on the five tests: Order and Administration strong (palace and town chiefs under the Oba), the other three '
           'ordinary; the "contested accessions" of the stored line lie outside the phase (Esigie\'s war with Arhuaran '
           'opened it, G8.1): +2 -> B.',
           '按五项检验：秩序与行政为强（奥巴之下宫廷与城镇酋长），余三项一般；原理由之“王位争夺”在本阶段之外（埃西吉与阿鲁阿兰之战开启本阶段，G8.1）：合计+2，为B。'),
 'ben_s': ('a planned capital and guilds are no livelihood fact of most people (G9.3): C with limited evidence.',
           '都城规划与行会非多数民众之生计事实（G9.3）：证据有限，为C。'),
 'dut_s': ('poor relief, wages and literacy carry B; bondage in the Cape, Ceylon and Suriname, inside the stored territory, '
           'counts against A (G9.1).',
           '济贫、工资与识字足当B；开普、锡兰与苏里南之奴役在所存疆域之内，为评A之减分项（G9.1）。'),
}
SOURCES = [
 ('s425_ottoman', 'English Wikipedia, "Transformation of the Ottoman Empire", "Celali rebellions" and "Demographics of the '
  'Ottoman Empire"; Encyclopaedia Britannica, "The decline of the Ottoman Empire, 1566-1807"; B. Tezcan, The Second '
  'Ottoman Empire (Cambridge 2010), introduction; Metropolitan Museum of Art, "The Greater Ottoman Empire, 1600-1800" '
  '(read through search extracts, S425)',
  'https://en.wikipedia.org/wiki/Transformation_of_the_Ottoman_Empire',
  'Inflation from the later sixteenth century; Osman II overthrown and killed in a Janissary rising (1622); of the ten '
  'reigns of 1603-1703 six ended in dethronement; the Celali risings in Anatolia 1590-1610 and 1622-1659; population '
  'about 11.7 million (1520), 15 million (1566), 30 million (1683); Istanbul the largest city of western Asia or Europe '
  'and Cairo the entrepot of Yemeni coffee. Source for S425 D3 (the Ottoman split at 1566) and D4.'),
 ('s425_piri_reis', 'English Wikipedia, "Piri Reis map"; The Public Domain Review, "The Maps of Piri Reis"; Harvard CHS, '
  'P. Emiralioglu, "Cartography and the Ottoman Imperial Project in the Sixteenth Century" (read through search '
  'extracts, S425)',
  'https://en.wikipedia.org/wiki/Piri_Reis_map',
  'Piri Reis compiled a world map in 1513 and completed the Kitab-i Bahriye in 1521 (revised 1526), dedicated to '
  'Suleiman; more than forty copies of the book survive. Source for S425 D4 (anchor 11 Technology B).'),
 ('s425_mughal', 'Encyclopaedia Britannica, "Aurangzeb" and "India: Aurangzeb"; Metropolitan Museum of Art, "The Art of '
  'the Mughals after 1600"; English Wikipedia, "Deccan famine of 1630-1632"; S. Moosvi, "Estimating Indian population, '
  '1601", Population 39 (1984) (read through search extracts, S425)',
  'https://en.wikipedia.org/wiki/Deccan_famine_of_1630%E2%80%931632',
  'Aurangzeb took the throne in the war of succession of 1658 and spent the last 25 years of his reign in the Deccan, '
  'taking Bijapur (1686) and Golconda (1687) without subduing the Marathas; his reign saw the decline of Mughal patronage '
  'of the arts, and in 1680 he banned music and painting from his court, artists moving to Rajput and provincial courts; '
  'the Deccan famine of 1630-1632 killed about three million in Gujarat and up to 7.4 million in the region; India about '
  '145 million in 1601, about 100 million within the empire. Source for S425 D5 and D6.'),
 ('s425_benin', 'EBSCO Research Starters, "Decline of Benin"; Encyclopaedia Britannica, "Benin (historical kingdom)"; '
  'English Wikipedia, "Orhogbua" and "Ehengbuda"; Museum of Archaeology and Anthropology, Cambridge, "Kingdom of Benin" '
  '(read through search extracts, S425)',
  'https://www.britannica.com/place/Benin-historical-kingdom-West-Africa',
  'Before 1640 Benin was centrally governed by its king with a royally appointed administration (three orders of '
  'chiefs: uzama, town chiefs and palace chiefs); Orhogbua (c. 1550) and Ehengbuda (c. 1578) each succeeded as eldest '
  'son; struggles over succession and civil wars followed in the seventeenth century, after Ehengbuda\'s death. '
  'Source for S425 D7 (anchor 18).'),
 ('s425_huygens', 'History of Information, "Huygens invents the pendulum clock"; APS News, "June 16, 1657: Christiaan '
  'Huygens patents the first pendulum clock"; Smithsonian, Time and Navigation (read through search extracts, S425)',
  'https://www.aps.org/apsnews/2017/06/huygens-patents-first-pendulum-clock',
  'Huygens built the first pendulum clock at the end of 1656 (made by Salomon Coster, patented 1657), cutting the '
  'daily error from about fifteen minutes to fifteen seconds; the balance spring followed in 1675. Source for S425 D8 '
  '(anchor 22 Technology A).'),
]

# anchor: (number, era, phase, tests, {dim: (grade, line_en, line_zh, D-number, reason key)}, extra source keys, extra note)
A = [
 (11, 'E07', 'P00621-02', '+ + + 0 +', {
  'econ': ('A', 'Istanbul, largest city of Europe and western Asia, Egypt\'s grain and the Levant and Red Sea spice routes: with Ming, a leading economy.',
           '伊斯坦布尔为欧洲与西亚最大城市，兼埃及之粮与黎凡特、红海香料商路：与明并为当世领先经济。', 'D4', 'cmp'),
  'mil': ('S', 'Constantinople (1453), Cairo (1517), Mohács (1526), Vienna besieged (1529), Preveza (1538), fleets to Diu: arms across three continents.',
          '取君士坦丁堡与开罗，胜莫哈奇与普雷韦扎，围维也纳（1529年），舰队远至第乌：兵锋及于三洲。', 'D4', 'reach'),
  'cult': ('A', 'Sinan\'s Süleymaniye (1557), Iznik tiles and the court style, taken up from the Balkans to Cairo and the Crimea: with Safavid Iran and Italy.',
           '锡南之苏莱曼尼耶寺（1557年）、伊兹尼克瓷与宫廷风格，自巴尔干至开罗皆取法：与萨法维、意大利并列。', 'D4', 'law'),
  'tech': ('B', 'Piri Reis\'s world map (1513) and sailing manual (1521), copied over forty times: science above the ordinary; guns are Military.',
           '皮里·雷斯之世界地图（1513年）与航海书（1521年）传抄四十余本：科学高于一般；火炮属军事。', 'D4', 'ott_t'),
  'gov': ('A', 'Administration: devshirme officials and tahrir registers; Law: kanunnames and kadi courts; Order and Integration: Balkans to Egypt held; Succession contested, unbroken.',
          '行政：德夫希尔梅官员与户地册籍；法令：法典与卡迪法庭；秩序与整合：巴尔干至埃及皆守；更替有争而未裂。', 'D4', 'split'),
  'soc': ('B', 'Imarets fed students, travellers and the poor, and Istanbul\'s grain was provisioned at fixed prices: better in towns than the countryside.',
          '济贫厨房供养学子、旅人与贫者，伊斯坦布尔粮食官定价供应：城镇优于乡村。', 'D4', 'split'),
  }, ('s425_ottoman', 's425_piri_reis', 'cliopatria'), 'Phase re-cut to 1451-1566 and renamed by the G4.6 split at 1566 (D3 a).'),
 (8, 'E07', 'P00782-02', '+ + + 0 +', {
  'econ': ('A', 'Gujarat and Bengal cottons drew the world\'s silver into the rupee and the zabt land revenue: with Ming, the largest economy of its age.',
           '古吉拉特与孟加拉棉布吸纳世界白银，铸为卢比，纳为扎布特田赋：与明并为当世最大经济体。', 'D5', 'cmp'),
  'mil': ('A', 'Akbar took Gujarat, Bengal, Kashmir and Kandahar (1573-1595) with a mansabdari army; Shah Jahan bound the Deccan (1636): with the Ottomans.',
          '阿克巴以曼萨布达尔军取古吉拉特、孟加拉、克什米尔与坎大哈；沙贾汗制德干（1636年）：与奥斯曼并列。', 'D5', 'cmp'),
  'cult': ('A', 'Fatehpur Sikri, the Taj Mahal (1632-1653) and the court ateliers\' painting, taken up by Rajput and Deccani courts: with Isfahan and Istanbul.',
           '西格里城、泰姬陵（1632—1653年）与宫廷画坊之画，为拉其普特、德干诸宫廷取法：与伊斯法罕并列。', 'D5', 'cmp'),
  'tech': ('B', 'Gujarat and Bengal cotton printing and dyeing, sought from Europe to Japan: crafts above the ordinary; artillery is Military (G3.1).',
           '古吉拉特与孟加拉之棉布印染，自欧洲至日本皆求购：工艺高于一般；火炮属军事（G3.1）。', 'D5', 'mug_t'),
  'gov': ('A', 'Administration: mansab ranks and the zabt survey; Law: qazi courts; Integration: Rajput houses in imperial service; succession wars left the empire whole.',
          '行政：曼萨布品级与扎布特丈量；法令：卡齐法庭；整合：拉其普特诸家入仕帝国；继承战争未裂帝国。', 'D5', 'split'),
  'soc': ('C', 'The Deccan famine (1630-1632) killed up to 7.4 million in Gujarat and the Deccan, about a twentieth of the empire; no lasting livelihood fact.',
          '德干饥荒（1630—1632年）致古吉拉特与德干至多740万人死，约帝国二十分之一；无持久生计事实。', 'D6', 'mug_s'),
  }, ('s425_mughal', 'cliopatria'), 'Phase re-cut to 1556-1658 and renamed by the G4.6 split at 1658 (D5 a); Area follows the re-cut measure.'),
 (18, 'E07', 'P00542-07', '+ + 0 0 0', {
  'econ': ('B', 'Pepper, ivory and cloth sold to the Portuguese at Ughoton for brass manillas, with cloth traded along the coast: above the ordinary of its age.',
           '于乌戈顿售胡椒、象牙与布匹予葡萄牙人换铜环币，布匹沿海贸易：高于当世一般。', 'D7', 'g31'),
  'mil': ('B', 'Defeated the Igala (1515-1516) and ruled from the Niger delta to the Lagos lagoon: first among its neighbours.',
          '败伊加拉（1515—1516年），据有自尼日尔三角洲至拉各斯潟湖之地：称雄邻近。', 'D7', 'split'),
  'tech': ('C', 'Brass casting by lost wax came by tradition from Ife and the plaques are art (G3.1); the walls are defences: the ordinary toolkit.',
           '失蜡铸铜相传得自伊费，铜牌属艺术（G3.1）；城墙属防御：当世通行技术。', 'D7', 'ben_t'),
  'gov': ('B', 'Order and Administration: palace and town chiefs appointed by the Oba ran a centralised kingdom; Succession: eldest sons followed (about 1550, 1578).',
          '秩序与行政：奥巴任命宫廷与城镇酋长，治理集中之王国；更替：长子相继（约1550、1578年）。', 'D7', 'ben_g'),
  'soc': ('C', 'Limited evidence; a planned capital with craft guilds, and no livelihood fact of most people recorded (G9.3).',
          '证据有限；都城规划有序、有工匠行会，多数民众生计未见记载（G9.3）。', 'D7', 'ben_s'),
  }, ('s425_benin',), ''),
 (22, 'E08', 'P00812-02', '+ + + 0 +', {
  'econ': ('S', 'The Bank of Amsterdam, the VOC\'s Asian trade and Amsterdam\'s staple market set the terms of trade and credit across Europe and Asia.',
           '阿姆斯特丹银行、东印度公司之亚洲贸易与阿姆斯特丹货栈市场，主导自欧洲至亚洲之贸易与信贷。', 'D8', 'reach'),
  'mil': ('A', 'Won at the Medway (1667), held off France and England (1672-1674), bases from the Cape to Batavia: among the strongest powers of its age.',
          '胜于梅德韦（1667年），抗法英联军（1672—1674年），基地自开普至巴达维亚：当世最强之列。', 'D8', 'cmp'),
  'cult': ('A', 'Rembrandt, Vermeer, Spinoza and the Amsterdam presses that printed Bayle and Locke for Europe: with France, a cultural centre of its age.',
           '伦勃朗、维米尔、斯宾诺莎，及为欧洲刊印培尔与洛克之阿姆斯特丹书坊：与法国并为当世文化中心。', 'D8', 'date'),
  'tech': ('A', 'Huygens\'s pendulum clock (1656), the Zaan wind-driven mills and shipyards, Leeuwenhoek\'s microscopes: with England at the frontier, to economic advantage.',
           '惠更斯摆钟（1656年）、赞河风力工坊与船厂、列文虎克显微镜：与英国并居前沿，兼得经济之利。', 'D8', 'date'),
  'gov': ('A', 'Administration and Law: the provincial States, the excise and courts; Order: no civil war, the riots of 1672 aside; Integration: the Union held.',
          '行政与法令：各省议会、消费税与法庭；秩序：除1672年骚乱外无内战；整合：联省维持。', 'D8', 'cmp'),
  'soc': ('B', 'Deacons\' poor relief, orphanages and Europe\'s highest wages and urban literacy; bondage in the colonies counts against A (G9.1).',
          '执事济贫、孤儿院与欧洲最高之工资及城市识字率；殖民地之奴役为评A之减分项（G9.1）。', 'D8', 'dut_s'),
  }, ('s425_huygens',), ''),
]

# the two new phases (D3, D5): (polity, start, end, names, notes, measures, tests, cells)
NEW = [
 dict(pid='P00621', start=1566, end=1683, dn='D3',
      name_en='Selim II to Mehmed IV', name_zh='塞利姆二世至穆罕默德四世',
      note_en='From the accession of Selim II (1566): Cyprus (1571) and Lepanto, the debased coin (1585–1586), the Long War (1593–1606), the Celali risings, the killing of Osman II (1622), Murad IV\'s Baghdad (1638), the Cretan War (1645–1669) and the Köprülü viziers, until the second siege of Vienna (1683).',
      note_zh='自塞利姆二世即位（1566年）起：塞浦路斯（1571年）与勒班陀，货币贬值（1585—1586年），长期战争（1593—1606年），杰拉里之乱，奥斯曼二世被弑（1622年），穆拉德四世复巴格达（1638年），克里特战争（1645—1669年）与柯普吕律诸维齐尔，至第二次围维也纳（1683年）止。',
      measure=dict(area_kkm2='4254.5', area_year='1590', area_method='gis', area_source='cliopatria', area_certainty='probable',
                   population_m='25', population_year='1590', population_method='estimate', population_source='enwiki', population_certainty='disputed',
                   note_en='Area: Cliopatria polygon "Ottoman Empire" 1588–1594, 4254.5 thousand km² (the measure the phase of 1451–1683 carried before the G4.6 split at 1566). Population: estimate (the Ottoman lands had about 15 million in 1566 and perhaps 30 million by 1683; enwiki "Demographics of the Ottoman Empire").',
                   note_zh='面积：Cliopatria“Ottoman Empire”1588—1594年多边形，4254.5千平方公里（1566年依G4.6拆分前1451—1683年阶段所载之数）。人口：估计（奥斯曼领土1566年约1500万，1683年或达3000万；英文维基“Demographics of the Ottoman Empire”）。'),
      tests='0 + + - 0', src='enwiki;cliopatria;s425_ottoman', era='E07',
      cells={
       'econ': ('A', 'Istanbul, Cairo\'s coffee and spice entrepôt and Bursa silk, though the coin was debased (1585): with the Mughals and Ming, a leading economy.',
                '伊斯坦布尔、开罗之咖啡香料货栈与布尔萨丝绸，虽货币贬值（1585年）：与莫卧儿、明并为领先经济。'),
       'mil': ('A', 'Took Cyprus (1571), Crete (1669) and Podolia (1672), held the Long War to a draw: with the Habsburgs and Safavids, among the strongest powers.',
               '取塞浦路斯（1571年）、克里特（1669年）与波多里亚，长期战争相持：与哈布斯堡并为最强之列。'),
       'cult': ('A', 'The Selimiye (1575) and Sultan Ahmed (1616) mosques set the domed plan from Bosnia to Cairo: with Isfahan and Agra, a centre of its age.',
                '塞利米耶（1575年）与艾哈迈德（1616年）清真寺之穹顶形制行至波斯尼亚与开罗：与伊斯法罕并列。'),
       'tech': ('C', 'Taqi al-Din\'s observatory (1577) was razed in 1580 and no Turkish press was set up; guns are Military: the ordinary toolkit.',
                '塔基丁之天文台（1577年）于1580年被毁，未设土耳其文印刷；火炮属军事：当世通行技术。'),
       'gov': ('C', 'Administration and Law: registers and kadi courts; Succession weak: Osman II killed (1622), Ibrahim deposed (1648); Order ordinary: the Celali risings.',
               '行政法令：册籍与卡迪法庭；更替弱：奥斯曼二世被弑（1622年）、易卜拉欣被废；秩序一般：杰拉里之乱。'),
       'soc': ('C', 'The Celali risings (1590-1610, 1622-1659) drove peasants from Anatolian villages; imarets fed the towns; no toll of a tenth recorded.',
               '杰拉里之乱（1590—1610、1622—1659年）使安纳托利亚农民离村；城有济贫所；死不及一成。'),
      }),
 dict(pid='P00782', start=1658, end=1707, dn='D5',
      name_en='Aurangzeb', name_zh='奥朗则布',
      note_en='From Aurangzeb\'s accession after the war of succession (1658): the Assam war (1662–1671), the Jat, Satnami and Rajput risings (1669–1681), the ban on music and painting at court (1680), the conquest of Bijapur and Golconda (1686–1687) and the Maratha war, until his death (1707).',
      note_zh='自奥朗则布于继承战争后即位（1658年）起：阿萨姆之战（1662—1671年），贾特、萨特纳米与拉其普特诸乱（1669—1681年），宫廷禁乐禁画（1680年），征服比贾布尔与戈尔康达（1686—1687年）及马拉塔战争，至其卒（1707年）止。',
      measure=dict(area_kkm2='3760.2', area_year='1702', area_method='gis', area_source='cliopatria', area_certainty='disputed',
                   population_m='150', population_year='1702', population_method='estimate', population_source='enwiki', population_certainty='disputed',
                   note_en='Area: Cliopatria (Mughal Empire) polygon 1700–1705 CE, 3760.2 thousand km² (the measure the phase of 1556–1707 carried before the G4.6 split at 1658). Population: estimate for the Mughal realm after the modern reconstructions cited by enwiki (India c. 110–150 million in 1600–1700; disputed).',
                   note_zh='面积：Cliopatria（Mughal Empire）1700—1705年多边形，3760.2千平方公里（1658年依G4.6拆分前1556—1707年阶段所载之数）。人口：依英文维基所引近人重建对莫卧儿疆域之估计（1600—1700年印度约1.1—1.5亿；有争议）。'),
      tests='0 + + 0 0', src='enwiki;cliopatria;s425_mughal', era='E08',
      cells={
       'econ': ('A', 'Bengal and Gujarat cottons for the Dutch and English companies and the silver rupee: with Qing, the largest economy of its age.',
                '孟加拉与古吉拉特棉布供荷英公司，银卢比通行：与清并为当世最大经济体。'),
       'mil': ('A', 'Took Bijapur (1686) and Golconda (1687), the empire\'s widest extent, though the Maratha war ran on to 1707: with Qing and France.',
               '取比贾布尔（1686年）与戈尔康达（1687年），疆域最广，马拉塔之战延至1707年：与清、法并列。'),
       'cult': ('B', 'The Badshahi (1673) and Pearl mosques; the court banned music and painting (1680), and its artists moved to Rajput courts.',
                '巴德沙希（1673年）与珍珠清真寺；宫廷禁乐禁画（1680年），画师转投拉其普特诸宫廷。'),
       'tech': ('B', 'Bengal muslins and Gujarat calicoes, the companies\' chief cargo to Europe: crafts above the ordinary; artillery is Military (G3.1).',
                '孟加拉细布与古吉拉特印花布为诸公司运往欧洲之大宗：工艺高于一般；火炮属军事（G3.1）。'),
       'gov': ('B', 'Law and Administration: Fatawa-e-Alamgiri, qazis and revenue records; Order ordinary: Jat, Satnami and Rajput risings; Integration ordinary: Maratha resistance.',
               '法令与行政：《阿拉姆吉尔法典》、卡齐与田赋簿籍；秩序一般：贾特、拉其普特诸乱；整合一般：马拉塔抵抗。'),
       'soc': ('C', 'Ordinary for its time: the Deccan wars of 1681-1707 wasted the plateau; no toll of a tenth of the empire recorded.',
               '同时代一般：1681—1707年德干诸战残破高原；未见帝国十分之一人口死亡之记载。'),
      }),
]

def rule(tests):
    t = tests.split(); tot = sum({'+': 1, '0': 0, '-': -1}[c] for c in t); weak = t.count('-')
    if tot >= 4 and weak == 0: return 'A', tot
    if tot >= 2 and t[0] != '-': return 'B', tot
    if t[0] == '-' and tot <= -2: return 'D', tot
    return 'C', tot

def tests_line(tests, tot, grade):
    t = tests.split()
    return ('Governance tests ' + ' '.join(f'{k}{v}' for k, v in zip('OALSI', t)) +
            f' (+ strong, 0 ordinary, - weak; total {tot:+d}) -> {grade} by G8.3.'.replace('total +0', 'total 0'),
            '治理五项 ' + ' '.join(f'{ZT[k]}{v}' for k, v in zip('OALSI', t)) +
            f'（+强、0一般、-弱；合计{tot:+d}），按G8.3为{grade}。'.replace('合计+0', '合计0'))

def check_len(sid, f):
    for dim in DIMS:
        assert len(f[f'{dim}_why_en'].split()) <= 25, (sid, dim, len(f[f'{dim}_why_en'].split()), f[f'{dim}_why_en'])
        assert len(f[f'{dim}_why_zh']) <= 50, (sid, dim, len(f[f'{dim}_why_zh']), f[f'{dim}_why_zh'])

for sid, cit, url, note in SOURCES:
    d.add_source(sid, cit, url, TODAY, note)

# ---------------------------------------------------------------- D3, D5: the splits (G4.6)
d.set_phase('P00621-02', source='enwiki;s425_ottoman', reason='G4.6 split at 1566 (S425 D3 a)', end=1566,
            name_en='Mehmed II to Suleiman I', name_zh='穆罕默德二世至苏莱曼一世',
            note_en='From Mehmed II\'s second reign (1451): Constantinople (1453), Selim I\'s conquest of Syria and Egypt (1516–1517), Suleiman\'s Belgrade, Rhodes, Mohács and the first siege of Vienna (1529), Baghdad (1534) and Preveza (1538), until his death at Szigetvár (1566). Rubric anchor no. 11.',
            note_zh='自穆罕默德二世第二次在位（1451年）起：君士坦丁堡（1453年），塞利姆一世征服叙利亚与埃及（1516—1517年），苏莱曼取贝尔格莱德、罗得岛，胜莫哈奇，首次围维也纳（1529年），取巴格达（1534年），胜普雷韦扎（1538年），至其卒于锡盖特堡（1566年）止。评级锚点第11号。')
d.set_measure('P00621-02', source='cliopatria;s425_ottoman', reason='phase re-cut to 1451-1566 (S425 D3 a)',
              area_kkm2='3691.3', area_year='1560', area_method='gis', area_source='cliopatria', area_certainty='probable',
              population_m='15', population_year='1566', population_method='estimate', population_source='s425_ottoman', population_certainty='disputed',
              note_en='Area: Cliopatria polygon "Ottoman Empire" 1556–1563, 3691.3 thousand km² (peak of 1451–1566). Population: about 15 million in 1566 (enwiki "Demographics of the Ottoman Empire": 11.7 million in 1520, after Barkan\'s registers); estimate.',
              note_zh='面积：Cliopatria“Ottoman Empire”1556—1563年多边形，3691.3千平方公里（1451—1566年之峰值）。人口：1566年约1500万（英文维基“Demographics of the Ottoman Empire”：依巴尔坎之册籍，1520年1170万）；估计。')
d.set_phase('P00782-02', source='enwiki;s425_mughal', reason='G4.6 split at 1658 (S425 D5 a)', end=1658,
            name_en='Akbar to Shah Jahan', name_zh='阿克巴至沙贾汗',
            note_en='From the accession of Akbar (1556): the mansabdari and the zabt survey, the conquests of Gujarat, Bengal and Kashmir, Jahangir, and Shah Jahan with the Taj Mahal and the Deccan famine (1630–1632), until the war of succession that put Aurangzeb on the throne (1658). Rubric anchor no. 8.',
            note_zh='自阿克巴即位（1556年）起：曼萨布达尔制与扎布特丈量，征服古吉拉特、孟加拉与克什米尔，贾汉吉尔，沙贾汗建泰姬陵及德干饥荒（1630—1632年），至继承战争立奥朗则布（1658年）止。评级锚点第8号。')
d.set_measure('P00782-02', source='cliopatria;s425_mughal', reason='phase re-cut to 1556-1658 (S425 D5 a)',
              area_kkm2='2871.6', area_year='1645', area_method='gis', area_source='cliopatria', area_certainty='probable',
              population_m='120', population_year='1650', population_method='estimate', population_source='s425_mughal', population_certainty='disputed',
              note_en='Area: Cliopatria polygon "Mughal Empire" 1640–1647, 2871.6 thousand km² (peak of 1556–1658; the empire reached 3.2 million km² only after 1658). Population: about 120 million in 1650 (Moosvi: India about 145 million in 1601, about 100 million within the empire, which then grew into the Deccan); rough estimate.',
              note_zh='面积：Cliopatria“Mughal Empire”1640—1647年多边形，2871.6千平方公里（1556—1658年之峰值；1658年后方达320万平方公里）。人口：1650年约1.2亿（穆斯维：1601年全印约1.45亿，帝国境内约1亿，其后拓入德干）；粗略估计。')
NEWID = {}
for n in NEW:
    row = {c: '' for c in d.cols['phases']}
    row.update({'phase_id': d.next_phase_id(n['pid']), 'polity_id': n['pid'], 'start': str(n['start']), 'end': str(n['end']),
                'name_en': n['name_en'], 'name_zh': n['name_zh'], 'note_en': n['note_en'], 'note_zh': n['note_zh']})
    d.t['phases'].append(row); d._touch('phases')
    d._note('add_phase', row['phase_id'], f'{d.label(n["pid"])}: {n["start"]}–{n["end"]} {n["name_en"]} (G4.6 split, {SES} {n["dn"]} a)', n['src'])
    NEWID[n['pid']] = row['phase_id']
    d.set_measure(row['phase_id'], source=n['src'], reason=f'new phase ({SES} {n["dn"]} a)', **n['measure'])

# ---------------------------------------------------------------- the four anchors
ratings = {r['scope_id']: dict(r) for r in d.t['ratings']}
log = []
assert len(A) == 4
for num, era, sid, tests, cells, srcs, extra in A:
    old = ratings[sid]
    assert old['rubric_version'] == '3.1' and f'Rubric anchor no. {num} ' in old['note_en'], (sid, old['rubric_version'])
    f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    grade, tot = rule(tests)
    en = [f'{SES} {PART}, part 1 (rubric {RUBRIC}): anchor no. {num} re-fixed against the A test and the ladder (era {era}); '
          f'grades and lines as in docs/rating-rubric.md section 5, v4.4.']
    zh = [f'{SES} M1e收尾第一部分（评分标准{RUBRIC}）：锚定政权第{num}号依A的检验与阶梯（{era}时代）重定；等级与理由见docs/rating-rubric.md第5节（v4.4）。']
    if extra:
        en.append(extra)
        zh.append({'P00621-02': '依G4.6于1566年拆分，本阶段改为1451—1566年并更名（D3 a）。',
                   'P00782-02': '依G4.6于1658年拆分，本阶段改为1556—1658年并更名（D5 a）；面积按新测之数。'}[sid])
    for dim, (g, l_en, l_zh, dn, rkey) in cells.items():
        r_en, r_zh = RS[rkey]
        a = old[dim]
        assert old[f'{dim}_why_en'] != l_en, (sid, dim, 'line unchanged')
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = g, l_en, l_zh
        g_en, g_zh = DN[dim]
        if a != g:
            en.append(f'Changed {g_en} {a}->{g} ({dn} a): {r_en}')
            zh.append(f'改{g_zh}{a}->{g}（{dn} a）：{r_zh}')
        else:
            en.append(f'{g_en} {g} kept, line re-worded ({dn} a): {r_en}')
            zh.append(f'{g_zh}{g}维持，理由改写（{dn} a）：{r_zh}')
        log.append((sid, dim, a, g, dn))
    assert grade == f['gov'], (sid, grade, f['gov'])
    t_en, t_zh = tests_line(tests, tot, grade)
    en.append(t_en + ('' if 'gov' in cells else ' Gov and its line kept (S379).'))
    zh.append(t_zh + ('' if 'gov' in cells else '治理及其理由维持（S379）。'))
    kept = [x for x in DIMS if x not in cells and x != 'gov']
    if kept:
        en.append('Kept with their lines: ' + ', '.join(DN[x][0] for x in kept) + '.')
        zh.append('等级与理由均维持：' + '、'.join(DN[x][1] for x in kept) + '。')
    src = 'enwiki' + ''.join(';' + s for s in srcs)
    en.append(f'Source: {src}.'); zh.append(f'来源：{src}。')
    check_len(sid, f)
    f['note_en'] = old['note_en'] + ' ' + ' '.join(en)
    f['note_zh'] = old['note_zh'] + ''.join(zh)
    d.set_rating(sid, source=src, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    for q in ('dur', 'area', 'pop'):
        if new[q] != old[q]:
            print(f'  {sid} {q}: {old[q]} -> {new[q]} (re-cut phase)')
            assert sid in ('P00621-02', 'P00782-02'), (sid, q)

# ---------------------------------------------------------------- the two new phases
for n in NEW:
    sid = NEWID[n['pid']]
    grade, tot = rule(n['tests'])
    assert grade == n['cells']['gov'][0], (sid, grade)
    f = {}
    for dim, (g, e, z) in n['cells'].items():
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = g, e, z
        log.append((sid, dim, '', g, n['dn']))
    check_len(sid, f)
    t_en, t_zh = tests_line(n['tests'], tot, grade)
    f['note_en'] = (f'{SES} {PART}, part 1 (rubric {RUBRIC}): new phase from the G4.6 split of {d.label(n["pid"])} at '
                    f'{n["start"]} ({n["dn"]} a); all six dimensions read against the {n["era"]} rungs. {t_en} Source: {n["src"]}.')
    f['note_zh'] = (f'{SES} M1e收尾第一部分（评分标准{RUBRIC}）：依G4.6于{n["start"]}年拆分所生之新阶段（{n["dn"]} a）；'
                    f'六项维度均依{n["era"]}阶梯判读。{t_zh}来源：{n["src"]}。')
    d.set_rating(sid, source=n['src'], rubric_version=RUBRIC, prompt_version='rating-v1', method='ai_assisted', rated_on=TODAY, **f)

ch = [x for x in log if x[2] and x[2] != x[3]]
print(f'{SES}: {len(A)} anchor rows rewritten, {len(NEW)} new phases ({", ".join(NEWID.values())}); '
      f'{len([x for x in log if x[2]])} anchor cells re-read or re-worded; {len(ch)} grade changes')
for sid, dim, a, b, dn in ch:
    print(f'  {sid} {dim}: {a} -> {b}  ({dn})')
d.save()
