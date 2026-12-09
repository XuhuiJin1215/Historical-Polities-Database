"""S414 — Stage M1d close, part 1: rubric v4.2. The nine rubric anchors of ladder eras E04-E06 re-fixed against the
A test and the ladder, with the G4.6 splits of Venice (anchor 21) and Joseon (anchor 4).

Scope (roadmap Stage M1, M1d; S401 D1, D3, D4; S402-S413). The era sessions of M1d left the anchors untouched because
their grades and lines are fixed in the rubric (section 5) and change only by a rubric amendment. This script rewrites
their nine rating rows under rubric 4.2:
  no. 2  P00266-05 Tang, High Tang (705-755)             no. 13 P00561-02 Mongol Empire, Ogedei to Mongke (1227-1260)
  no. 3  P00426-02 Northern Song (997-1100)              no. 17 P00582-02 Mali Empire, Mansa Musa (1312-1389)
  no. 4  P00681-01 Joseon, re-cut to 1392-1506           no. 21 P00297-02 Venice, re-cut to 1381-1508
  no. 5  P00544-02 Kamakura, Hojo regency (1221-1274)    no. 25 P00715-02 Inca Empire, Huayna Capac (1493-1527)
  no. 10 P00313-02 Abbasid Caliphate (809-861)
and adds the two phases the splits make (Venice 1205-1381, Joseon 1506-1592), each graded on all six dimensions.
The documents of the amendment (docs/rating-rubric.md v4.2, docs/rating-ladder.md v4.2, docs/prompts/rating-v1.md,
RUBRIC_VERSION in scripts/build.py and the default in scripts/edit_ops.py) are written after it by
notes/scripts/s414_install_docs.py; the ladder amendments of E04-E06 are documents only (the data carry those grades
from S402-S413).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-04-S414-M1d-close-1.md):
  D3  Anchor 2, Tang 705-755: Technology B->A as the ladder (woodblock printing, Xing white porcelain, Yi Xing's
      escapement, 725) | b: Technology kept at B and the ladder amended back.
  D4  Anchor 17, Mali 1312-1389: Economy, Military, Culture A->B and Technology B->C as the ladder; Governance A->B
      (Administration ordinary: governors over tributary lords; Gao lost after 1360; +2); Social welfare B->C (G9.3:
      no livelihood fact) | b: Governance and Social welfare kept (the ladder's A and B).
  D5  Anchor 21, Venice: the phase of 1205-1508 split at 1381 (the Peace of Turin after Chioggia; G4.6); the anchor
      keeps its ID and name on 1381-1508, Culture A->B as the ladder (printing and Bellini fill only the last
      decades, G4.1); the new phase 1205-1381 is graded A B B B B D (the Black Death, G9.2) | b: kept whole with its
      "Long phase:" note, Culture B as the ladder.
  D6  Anchor 4, Joseon: the phase of 1392-1592 split at 1506 (the coup that put Jungjong on the throne; G4.6); the
      anchor keeps its ID, name and grades on 1392-1506 (Duration A->B by the age at phase end); the new phase
      1506-1592 is graded C C B C C C (the literati purges: Law weak) | b: kept whole with its note.
  D7  Anchor 13, Mongol Empire 1227-1260: Economy A->B (ortogh partnerships, the yam and paper money opened trade;
      the revenue was tribute from ruined lands, below Southern Song; the reading of Timur, S411) | b: A kept.
  D8  Anchor 5, Kamakura 1221-1274: Military B->C (the Jokyu War opened the phase; no war pressed a neighbour
      before the Mongol landing of 1274, G4.1) | b: B kept.
  D9  Anchor 25, Inca 1493-1527: B B B C B B, as read in S413 D11 | b: Social welfare A as the ladder.
  D10 Anchors 3 and 10 keep their grades; every A line of the nine names its comparison (G7), regional yardsticks go
      (G1) and lines that stood on another dimension's fact are rewritten (G3.1) | b: lines left.
  D11 Rows record rubric 4.2; the 3,907 rows of M1c-M1d stay on 4.0 or 4.1.
Governance lines in the five-test form; each row's note gives the tests. Every row's note names the session, each
changed or re-worded cell with its decision and reason, and the source keys (Xuhui's standing instruction, S379).
Run from the repo root:  python changes/S414_M1d_close_v42.py   then  python ../notes/scripts/s414_install_docs.py .
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S414'
PART = 'M1d close'
RUBRIC = '4.2'
TODAY = '2026-12-04'
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
DN = {'econ': ('Econ', '经济'), 'mil': ('Mil', '军事'), 'cult': ('Cult', '文化'), 'tech': ('Tech', '科技'),
      'gov': ('Gov', '治理'), 'soc': ('Soc', '民生')}
ZT = {'O': '秩', 'A': '行', 'L': '法', 'S': '更', 'I': '整'}

# ---------------------------------------------------------------- reasons
RS = {
 'cmp': ('the A line now names the comparison of the A test (G7).', 'A之理由写明A的检验所比较之对象（G7）。'),
 'reg': ('a regional yardstick re-worded to the world frame (G1).', '区域性标尺改为世界参照（G1）。'),
 'g31': ('the stored line stood on another dimension\'s fact (G3.1); the line now names the dimension\'s own facts.',
         '原理由所据实属他维度之事实（G3.1）；改写为本维度自身之事实。'),
 'date': ('the line re-dated to the phase\'s own years (G4.2).', '理由改以本阶段年代之事实（G4.2）。'),
 'split': ('the line re-worded for the re-cut years of the phase (G4.6 split).', '理由按拆分后之本阶段年代改写（G4.6拆分）。'),
 'tang_t': ('the ladder (E04): woodblock printing, Xing white porcelain and Yi Xing\'s escapement (725) stood at the '
            'world frontier with Constantinople, and silk and ceramics led the export trade; the stored B measured Tang '
            'against Song (G1).',
            '依阶梯（E04）：雕版印刷、邢窑白瓷与一行之擒纵机构（725年）与君士坦丁堡并居世界前沿，丝瓷为外销之首；原评B系以宋为参照（G1）。'),
 'mali_e': ('the ladder (E06): the gold trade put Mali clearly above ordinary; one resource and one route are not '
            'beside Cairo and Yuan China (A test 2, 3).',
            '依阶梯（E06）：黄金贸易使马里明显高于一般；恃一种资源一条商路，不能与开罗、元并列（A的检验第2、3项）。'),
 'mali_m': ('the ladder (E06): first in West Africa, not among the strongest powers of its age (A test 2).',
            '依阶梯（E06）：西非之首，非当世最强之列（A的检验第2项）。'),
 'mali_c': ('the ladder (E06): Timbuktu\'s learning was received from Cairo and Fez and spread along the Niger; '
            'a regional centre (A test 2).', '依阶梯（E06）：廷巴克图之学得自开罗与非斯而传于尼日尔河沿岸；区域中心（A的检验第2项）。'),
 'mali_t': ('the ladder (E06): earthen mosques are Culture (G3.1); nothing above the ordinary toolkit is recorded.',
            '依阶梯（E06）：土坯清真寺属文化（G3.1）；未见高于通行技术之记载。'),
 'mali_g': ('Administration read as ordinary: governors over tributary lords are the era\'s ordinary means (G8.2), and '
            'Integration ordinary: Gao lost after 1360 (G8.1, v4.1: strong needs positive evidence); +2 -> B by G8.3.',
            '行政判为一般：总督统辖纳贡诸侯为同时代一般之法（G8.2）；整合一般：1360年后失加奥（G8.1 v4.1：强须有正面证据）；合计+2，按G8.3为B。'),
 'mali_s': ('"prosperous trading cities" is no livelihood fact of most of the phase (G9.3), as for Aksum (S399 D3).',
            '“商城繁荣”非本阶段大部分年份之生计事实（G9.3），同阿克苏姆（S399 D3）。'),
 'ven_c': ('the ladder (E06): Bellini and the Aldine Press fall in the phase\'s last decades; for most of 1381-1508 '
           'Venice was a regional centre, below Florence (G4.1, A test 4).',
           '依阶梯（E06）：贝利尼与阿尔定出版社在本阶段末数十年；1381—1508年大部分年份为区域中心，不及佛罗伦萨（G4.1，A的检验第4项）。'),
 'mon_e': ('the ortogh partnerships, the yam and paper money are commercial innovations (B row), but the revenue was '
           'tribute from conquered and ruined lands, below Southern Song and Cairo; the reading of Timur (S411, G3.1).',
           '斡脱、驿站与纸钞属商业创新（B档），然财赋取自所征服残破之地之贡赋，不及南宋与开罗；同帖木儿之读法（S411，G3.1）。'),
 'kam_m': ('the Jokyu War of 1221 opened the phase; for most of its years no war pressed a neighbour, and the Mongol '
           'landing of 1274 falls at its end (G4.1): it held its own (the C row).',
           '承久之乱（1221年）开启本阶段；大部分年份无压制邻国之战，蒙古登陆（1274年）在阶段末（G4.1）：守土有余（C档）。'),
 'inca': ('as read in S413 D11 against the E06 rungs: first of the Andes, not level with Ming or the Ottomans; bronze '
          'and stone tools without iron, wheel or script (G1; the ladder).',
          '依S413 D11对E06阶梯之读法：安第斯之首，不及明与奥斯曼；用青铜与石器，无铁、车轮与文字（G1；阶梯）。'),
 'inca_s': ('as read in S413 D11: the storehouses are a livelihood fact (B), but no schooling beyond the nobles, so '
            'not the A row (§4.6, G9.3); the ladder\'s A is amended.',
            '依S413 D11：仓储为生计事实（B），而教育不及贵族以外，非A档（§4.6，G9.3）；阶梯之A改之。'),
}
SOURCES = [
 ('s414_tang_tech', 'English Wikipedia, "Yi Xing" and "Science and technology of the Tang dynasty"; Asia Society, '
  '"Science in the Tang and Song dynasties" (read through search extracts, S414)',
  'https://en.wikipedia.org/wiki/Science_and_technology_of_the_Tang_dynasty',
  'Yi Xing (683-727) and Liang Lingzan applied the earliest known escapement to a water-powered celestial globe (725); '
  'woodblock printing spread under the Tang, a printed dharani sutra of about 650-670 survives; Yi Xing\'s Dayan '
  'calendar and astrogeodetic survey. Source for S414 D3 (anchor 2, Tang 705-755: Technology A).'),
 ('s414_mongol_econ', 'English Wikipedia, "Society of the Mongol Empire", "Ortogh" and "Ogedei Khan"; World History '
  'Encyclopedia, "Ogedei Khan"; Medievalists.net on Mongol money (read through search extracts, S414)',
  'https://en.wikipedia.org/wiki/Ortogh',
  'Paper money authorised in 1227 and issued under Ogedei backed by silk; ortogh merchants given state silver at low '
  'interest and the use of the relay stations; Ogedei set regional tax bureaux; Karakorum needed hundreds of cartloads '
  'of food a day shipped in. Source for S414 D7 (anchor 13, Mongol Empire 1227-1260: Economy B).'),
 ('s414_mali_gov', 'S. Canos-Donnay, "The Empire of Mali", Oxford Research Encyclopedia of African History (2018); '
  'World History Encyclopedia, "Mali Empire"; South African History Online, "The Mali Empire (c. 1235-1600 CE)" '
  '(read through search extracts, S414)',
  'https://discovery.ucl.ac.uk/id/eprint/10070150/',
  'Ibn Battuta spent seven months in Mali (1352-1353) and saw the court\'s working; visitors noted justice and safe '
  'travel; the mansa delegated authority to provincial governors (farin) and local chiefs (kafu-tigi), a decentralised '
  'system. Source for S414 D4 (anchor 17, Mali 1312-1389: Governance B).'),
 ('s414_venice', 'G. Law, "Venice and the Terraferma" (in A. Gamberini and I. Lazzarini, eds, The Italian Renaissance '
  'State, Cambridge 2012); F. C. Lane via A History of the Crusades, vol. V; Statista (OECD/NBER series), "Population '
  'of the city of Venice 1050-1800"; History Walks Venice, the plague years; J. Stevens Crawshaw, "Plague and '
  'quarantine in early modern Italy" (2021); History Workshop, "Apocalypse then and now" (read through search '
  'extracts, S414)',
  'https://www.cambridge.org/core/books/italian-renaissance-state/venice-and-the-terraferma/498C1203078F9EEE3572AC42721F3D40',
  'In 1300 Venice had about 120,000 people, or 160,000 with the lagoon dogado, its only Italian territory then; the '
  'Black Death took about 40 percent of the city (estimates up to three-fifths), with waves in 1361, 1371, 1374, '
  '1390, 1400, 1423 and 1439; the Senate founded the first permanent plague hospital (the lazzaretto vecchio) in 1423, '
  'followed by Bergamo, Verona and Milan. Sources for S414 D5 (the Venice split at 1381; the new phase 1205-1381 '
  'Social welfare D; anchor 21 Social welfare B).'),
 ('s414_joseon', 'English Wikipedia, "Jungjong coup", "Korean literati purges", "Jungjong of Joseon", "Disturbance of '
  'the Three Ports" and "Im Kkeok-jeong" (read through search extracts, S414)',
  'https://en.wikipedia.org/wiki/Korean_literati_purges',
  'The coup of September 1506 deposed Yeonsangun and enthroned Jungjong; violent purges of officials in 1498, 1504, '
  '1519 and 1545; Japanese residents of the three ports rose in 1510 and were put down; Im Kkeok-jeong led a peasant '
  'rising in Hwanghae against heavy taxation (1559-1562). Source for S414 D6 (the Joseon split at 1506; the new phase '
  '1506-1592 Governance C).'),
]

# anchor: (number, era, phase, tests, {dim: (grade, line_en, line_zh, D-number, reason key)}, extra source keys, extra note)
A = [
 (2, 'E04', 'P00266-05', '+ + + 0 +', {
  'econ': ('A', 'Equal-field taxes, the Grand Canal, and Silk Road and Guangzhou trade: with the caliphate, the largest economy of its age.',
           '均田租庸调、大运河及丝路与广州之贸易：与阿拉伯帝国并为当世最大经济体。', 'D10', 'cmp'),
  'mil': ('A', 'Protectorates in the Tarim Basin and beyond the Pamirs until Talas (751): with the caliphate\'s, the strongest army of its age.',
          '安西、北庭都护府越葱岭，至怛罗斯之战（751年）：与阿拉伯帝国并为当世最强之军。', 'D10', 'cmp'),
  'tech': ('A', 'Woodblock printing, Xing white porcelain and Yi Xing\'s escapement (725): with Constantinople at the world frontier; silk and ceramics led export trade.',
           '雕版印刷、邢窑白瓷与一行之擒纵机构（725年）：与君士坦丁堡并居世界前沿；丝瓷为外销之首。', 'D3', 'tang_t'),
  'soc': ('A', 'Ever-normal and charity granaries, examinations open to commoners and a large registered peasantry: with Constantinople, the best provision of its age.',
          '常平仓、义仓赈济，科举向平民开放，编户众多：与君士坦丁堡并为当世民生最佳。', 'D10', 'cmp'),
  }, ('s414_tang_tech',), ''),
 (3, 'E05', 'P00426-02', '+ + + + 0', {
  'econ': ('A', 'Jiaozi, the first state paper money (1024), Kaifeng\'s markets and Song coin across East Asia: with Fatimid Cairo, the richest economy of its age.',
           '交子（1024年）为首种官方纸币，开封市肆繁盛，宋钱通行东亚：与法蒂玛之开罗并为当世最富经济体。', 'D10', 'cmp'),
  'cult': ('A', 'Neo-Confucian thought, printed classics and Song painting were taken up in Korea, Japan and Vietnam: with Cairo and Constantinople, a centre of its age.',
           '理学、刻本经籍与宋画为高丽、日本、越南所取：与开罗、君士坦丁堡并为当世文化中心。', 'D10', 'cmp'),
  'soc': ('A', 'Ever-normal and charity granaries, state pharmacies (1076) and prefectural schools (1044): the widest public provision of its age.',
          '常平仓、义仓，官药局（1076年）与州县学（1044年）：当世公共保障最广。', 'D10', 'cmp'),
  }, (), ''),
 (4, 'E06', 'P00681-01', '+ + + 0 +', {
  'econ': ('B', 'Sejong\'s land tax graded by fertility and harvest (1444) and the farming manual Nongsa jikseol (1429) raised yields; little commerce or coin.',
           '世宗按地力与年成分等之田税（1444年）与《农事直说》（1429年）提高产量；商业与货币薄弱。', 'D10', 'split'),
  'mil': ('C', 'Raided Tsushima (1419) and set the border on the Yalu and Tumen against Jurchen bands (1430s-1440s): it held its own.',
          '征对马岛（1419年），于鸭绿江、图们江设镇以御女真（1430—1440年代）：守土有余。', 'D10', 'split'),
  'gov': ('A', 'Law: Gyeongguk daejeon (1485); Administration: examination bureaucracy and land surveys; Order: Yi Si-ae\'s revolt (1467) put down; the 1453 coup left the state whole.',
          '法令：《经国大典》；行政：科举官僚与量田；秩序：平李施爱之乱（1467年）；1453年政变未裂国。', 'D6', 'split'),
  }, ('s414_joseon', 'cliopatria'), 'Phase re-cut to 1392-1506 by the G4.6 split at 1506 (D6 a); Duration follows the age at the new end.'),
 (5, 'E05', 'P00544-02', '+ 0 + + 0', {
  'mil': ('C', 'Won the Jokyu War (1221) that opened the phase, then waged no war abroad until the Mongol landing (1274): it held its own.',
          '承久之乱（1221年）开启本阶段，此后至蒙古登陆（1274年）无对外之战：守土有余。', 'D8', 'kam_m'),
  'cult': ('B', 'Dogen\'s Zen, Shinran\'s and Nichiren\'s new schools and Kamakura temple sculpture: distinctive, little taken up abroad.',
           '道元之禅、亲鸾与日莲之新宗派及镰仓寺院雕塑：独具特色，外传甚少。', 'D10', 'date'),
  'tech': ('C', 'Building, printing and Seto ceramics on received Song techniques: the ordinary toolkit of its age.',
           '建筑、印刷与濑户窑沿用宋之技术：当世通行技术。', 'D10', 'reg'),
  }, (), ''),
 (10, 'E04', 'P00313-02', '0 + + - +', {
  'mil': ('B', 'Sacked Amorium (838) and crushed Babak\'s revolt (837), with no lasting conquest: first among its neighbours.',
          '攻陷阿莫里乌姆（838年），平定巴巴克之乱（837年），而无持久征服：称雄邻近。', 'D10', 'reg'),
  'tech': ('A', 'Paper mills, al-Khwarizmi\'s algebra and al-Ma\'mun\'s observatories (828-830): with Tang at the world frontier; paper carried records and books.',
           '造纸作坊、花拉子米代数与马蒙之天文台（828—830年）：与唐并居世界前沿；纸张行于公文与书业。', 'D10', 'cmp'),
  'soc': ('A', 'Bimaristan hospitals, urban water supply and waqf endowments: with Tang\'s granaries, the best provision of its age.',
          '比马里斯坦医院、城市供水与瓦克夫基金：与唐之仓储并为当世民生最佳。', 'D10', 'cmp'),
  }, (), ''),
 (13, 'E05', 'P00561-02', '+ + 0 - +', {
  'econ': ('B', 'Ortogh partnerships, the yam and paper money (1227) opened Eurasian trade, but revenue was tribute from ruined lands, below Southern Song.',
           '斡脱合伙、驿站与纸钞（1227年）开通欧亚贸易，然财赋取自残破之地之贡赋，不及南宋。', 'D7', 'mon_e'),
  'tech': ('C', 'Deported Chinese and Persian craftsmen worked as before; siege engines are Military (G3.1): the ordinary toolkit of its age.',
           '掳来之汉地与波斯工匠沿用旧法；攻城器械属军事（G3.1）：当世通行技术。', 'D10', 'g31'),
  }, ('s414_mongol_econ',), ''),
 (17, 'E06', 'P00582-02', '+ 0 + 0 0', {
  'econ': ('B', 'Gold of Bambuk and Bure and the Saharan trade through Timbuktu; Musa\'s hajj (1324) lowered Cairo\'s gold price; below Cairo and Yuan China.',
           '掌控班布克与布雷之金及经廷巴克图之撒哈拉贸易；穆萨朝觐（1324年）压低开罗金价；不及开罗与元。', 'D4', 'mali_e'),
  'mil': ('B', 'Held lands from the Atlantic to Gao, about 2,000 km, with a large army: first in West Africa, not beside the Mamluks or Delhi.',
          '据有自大西洋至加奥约两千公里之地，兵众：西非之首，不及马穆鲁克与德里。', 'D4', 'mali_m'),
  'cult': ('B', 'Timbuktu\'s mosques and Maliki scholars spread Islamic learning along the Niger, with forms received from Cairo and Fez.',
           '廷巴克图清真寺与马立克派学者传伊斯兰学术于尼日尔河沿岸，其制得自开罗与非斯。', 'D4', 'mali_c'),
  'tech': ('C', 'Earthen mosques such as the Djinguereber are Culture (G3.1); iron, weaving and caravans as elsewhere: the ordinary toolkit.',
           '津加里贝尔等土坯清真寺属文化（G3.1）；冶铁、纺织与商队如常：当世通行技术。', 'D4', 'mali_t'),
  'gov': ('B', 'Order and Law: Ibn Battuta found roads safe and injustice punished (1352); Administration ordinary: farin governors over tributary lords; Gao lost after 1360.',
          '秩序与法令：伊本·白图泰见路安、恶必惩（1352年）；行政一般：总督辖纳贡诸侯；1360年后失加奥。', 'D4', 'mali_g'),
  'soc': ('C', 'Limited evidence; prosperous trading towns and safe roads, no livelihood fact of most people recorded (G9.3).',
          '证据有限；商城繁荣、道路安全，多数民众生计未见记载（G9.3）。', 'D4', 'mali_s'),
  }, ('s414_mali_gov',), ''),
 (21, 'E06', 'P00297-02', '+ + + + 0', {
  'econ': ('A', 'The gold ducat, the Rialto and state galley convoys to Alexandria, Beirut and Flanders: with Florence and Cairo, the leading trade economy of its age.',
           '杜卡特金币、里亚尔托与赴亚历山大、贝鲁特、佛兰德之官营商船队：与佛罗伦萨、开罗并为当世贸易之首。', 'D5', 'cmp'),
  'mil': ('B', 'Took Padua, Verona and Friuli (1404-1420) and fought the Ottomans to 1479, losing Negroponte (1470): first among its neighbours.',
          '取帕多瓦、维罗纳、弗留利（1404—1420年），抗奥斯曼至1479年，失内格罗蓬特：称雄邻近。', 'D5', 'split'),
  'cult': ('B', 'Bellini\'s painting and the Aldine Press (1494) reached Europe in the phase\'s last decades; for most of its years a regional centre.',
           '贝利尼之画与阿尔定出版社（1494年）于本阶段末数十年影响欧洲；大部分年份为区域中心。', 'D5', 'ven_c'),
  'tech': ('B', 'The Arsenal built galleys from standard parts and Murano made clear cristallo glass (about 1450): technique beyond the ordinary of its age.',
           '兵工厂以标准部件造桨帆船，穆拉诺制透明水晶玻璃（约1450年）：技术高于当世一般。', 'D5', 'split'),
  'gov': ('A', 'Succession: orderly doge elections; Administration and Law: salaried magistracies, the estimo and courts; Order: no rising at home; Terraferma cities kept their statutes.',
          '更替：总督选举有序；行政与法令：领薪官职、财产估册与法庭；秩序：本土无叛乱；大陆诸城保留其法规。', 'D5', 'split'),
  'soc': ('B', 'Grain office stocks fed the city, and the lazzaretto (1423), the first permanent plague hospital, guarded health; less in the colonies.',
          '粮政局储粮供应全城，隔离医院（1423年）为首座常设防疫医院；海外领地较弱。', 'D5', 'split'),
  }, ('s414_venice', 'cliopatria'), 'Phase re-cut to 1381-1508 by the G4.6 split at 1381 (D5 a).'),
 (25, 'E06', 'P00715-02', '+ + 0 0 +', {
  'econ': ('B', 'Terraces, storehouses and the labour tax fed a large surplus from Quito to Chile: first of the Andes, not level with Ming or the Ottomans.',
           '梯田、仓储与徭役自基多至智利供养丰厚剩余：安第斯之首，不及明与奥斯曼。', 'D9', 'inca'),
  'mil': ('B', 'Huayna Capac\'s northern wars took the Quito highlands and Tumebamba, with bronze and stone arms: first of the Andes (the ladder).',
          '瓦伊纳·卡帕克北伐取基多高原与图梅班巴，用青铜与石制兵器：安第斯之首（阶梯）。', 'D9', 'inca'),
  'cult': ('B', 'Quechua and the sun cult spread across the Andes and Tumebamba built as a second Cusco; no script (the ladder).',
           '克丘亚语与太阳神崇拜推行于安第斯，建图梅班巴为第二库斯科；无文字（阶梯）。', 'D9', 'inca'),
  'tech': ('C', 'Roads, terracing, rope bridges and khipu records beside bronze and stone tools, without iron, wheel or script (G1; the ladder).',
           '道路、梯田、索桥与结绳记事，而用青铜与石器，无铁、车轮与文字（G1；阶梯）。', 'D9', 'inca'),
  'soc': ('B', 'Storehouses (qollqa) fed labourers, soldiers and the needy in bad years; no schooling beyond the nobles, so not the A row.',
          '仓储（库尔卡）于荒年供养役夫、士兵与贫弱；教育不及贵族以外，故非A档。', 'D9', 'inca_s'),
  }, (), ''),
]

# the two new phases (D5, D6): (polity, start, end, names, notes, measures, tests, cells)
NEW = [
 dict(pid='P00297', start=1205, end=1381, dn='D5',
      name_en='The Stato da Màr and the wars with Genoa', name_zh='海上领地与对热那亚诸战',
      note_en='Long phase: no later turning point moved two grades, so it is kept whole. From Pietro Ziani\'s accession (1205): the Stato da Màr from Crete to Negroponte, the Serrata (1297), the Black Death (1348), the loss of Dalmatia (1358) and the wars with Genoa, until the Peace of Turin after Chioggia (1381).',
      note_zh='长阶段：其后无使两维度升降一级之转折，故保持完整。自彼得罗·贾尼即位（1205年）起：自克里特至内格罗蓬特之海上领地，大议会封闭（1297年），黑死病（1348年），失达尔马提亚（1358年）与对热那亚诸战，至基奥贾之战后之都灵和约（1381年）止。',
      measure=dict(area_kkm2='22', area_year='1212', area_method='gis', area_source='cliopatria', area_certainty='probable',
                   population_m='0.4', population_year='1300', population_method='estimate', population_source='s414_venice', population_certainty='disputed',
                   note_en='Area: about 22.0 thousand km² (Cliopatria "Republic of Venice" 1210–1215: the dogado, Crete, Negroponte, Coron and Modon, Dalmatia). Population: about 0.4 million (the city about 120,000 and the dogado about 40,000 in 1300, with Crete and the other colonies); rough estimate. V29: checked against P01779-02 (the Kingdom of Bukhara, an unrelated estimate that rounds to the same figures).',
                   note_zh='面积：约22.0千平方公里（Cliopatria“Republic of Venice”1210–1215年：潟湖公国、克里特、内格罗蓬特、科罗尼与莫东、达尔马提亚）。人口：约0.4百万（1300年城中约12万、潟湖公国约4万，另加克里特等殖民地）；粗略估计。V29：已与P01779-02（安国，无关之估计，取整后数字相同）核对。'),
      tests='+ + + + -', src='enwiki;cliopatria;s414_venice;britannica_venice',
      cells={
       'econ': ('A', 'Crete, Negroponte and the Levant trade, the gold ducat (1284) and the Rialto: with Genoa and Cairo, the leading trade economy of its age.',
                '克里特、内格罗蓬特与黎凡特贸易，杜卡特金币（1284年）与里亚尔托：与热那亚、开罗并为当世贸易之首。'),
       'mil': ('B', 'A navy matched only by Genoa\'s held Crete and the Aegean ports; lost at Curzola (1298) and survived Chioggia (1380).',
               '海军唯热那亚可匹，据克里特与爱琴海诸港；败于库尔佐拉（1298年），基奥贾（1380年）得存。'),
       'cult': ('B', 'San Marco\'s mosaics, the Ducal Palace (from 1340) and Marco Polo\'s book (1298): distinctive and widely known, little taken up abroad.',
                '圣马可教堂马赛克、总督宫（1340年起）与马可·波罗之书（1298年）：独特而广为人知，外传甚少。'),
       'tech': ('B', 'Murano\'s glass guild (1291) with early spectacle lenses, and the Arsenal enlarged (about 1320): technique beyond the ordinary of its age.',
                '穆拉诺玻璃行会（1291年）与早期眼镜镜片，兵工厂扩建（约1320年）：技术高于当世一般。'),
       'gov': ('B', 'Order, Administration, Law, Succession strong: the Serrata (1297), plots of 1310 and 1355 crushed; Integration weak: Cretan revolts, Dalmatia lost (1358).',
               '四项强：封闭大议会（1297年），平1310、1355年谋叛；整合弱：克里特屡叛，失达尔马提亚。'),
       'soc': ('D', 'The Black Death (1348) killed between two-fifths and three-fifths of the city, with a new wave in 1361: far above a tenth (G9.2).',
               '黑死病（1348年）致城中五分之二至五分之三人口死亡，1361年复发：远逾十分之一（G9.2）。'),
      }),
 dict(pid='P00681', start=1506, end=1592, dn='D6',
      name_en='From the Jungjong coup to the Japanese invasion', name_zh='中宗反正至壬辰倭乱',
      note_en='From the coup that put Jungjong on the throne (1506): the riot of the three ports (1510), Jo Gwang-jo\'s reforms and the purge of 1519, the purge of 1545, Im Kkeok-jeong\'s revolt (1559–1562), the private academies and the split of the officials into factions (1575), until the Japanese invasion (1592).',
      note_zh='自中宗反正（1506年）起：三浦倭乱（1510年），赵光祖改革与己卯士祸（1519年），乙巳士祸（1545年），林巨正之乱（1559—1562年），书院兴起与东西分党（1575年），至壬辰倭乱（1592年）止。',
      measure=dict(area_kkm2='235.6', area_year='1550', area_method='gis', area_source='cliopatria', area_certainty='probable',
                   population_m='10', population_year='1590', population_method='estimate', population_source='enwiki', population_certainty='disputed',
                   note_en='Cliopatria (gis): 1516–1571 snapshot. Population: about 10 million by 1590, as Lee Young-hoon\'s series implies (5.55 million in 1392, 18.38 million in 1810; enwiki 9.2 million in 1500); rough estimate near the B/C line.',
                   note_zh='Cliopatria（gis）：1516—1571年快照。人口：依李荣薰之序列（1392年555万，1810年1838万；英文维基1500年920万）推算1590年前后约1000万；粗略估计，近B/C分界。'),
      tests='0 0 - 0 +', src='enwiki;cliopatria;s414_joseon',
      cells={
       'econ': ('C', 'Tribute in kind paid through brokers and army service commuted to a cloth levy: an ordinary agrarian economy with little coin.',
                '贡物经防纳之人代纳，军役折为纳布：一般农业经济，少用货币。'),
       'mil': ('C', 'Put down the three ports\' riot (1510) and the Eulmyo raid (1555); service turned into a cloth levy and the army decayed.',
               '平定三浦倭乱（1510年）与乙卯倭变（1555年）；军役渐成纳布，兵备废弛。'),
       'cult': ('B', 'Yi Hwang and Yi I set Korean Neo-Confucian thought, taught in private academies from Baegundong (1543): a regional centre of learning.',
                '李滉、李珥奠定朝鲜性理学，自白云洞书院（1543年）起于书院讲授：区域性学术中心。'),
       'tech': ('C', 'The ordinary toolkit of its age; no advance recorded after Sejong\'s.', '当世通行技术；世宗以后未见新进。'),
       'gov': ('C', 'Law weak: the purges of 1519 and 1545 killed or exiled officials at will; Integration strong; Order ordinary: Im Kkeok-jeong\'s revolt (1559-1562).',
               '法令弱：己卯、乙巳士祸（1519、1545年）任意诛逐官员；整合强；秩序一般：林巨正之乱。'),
       'soc': ('C', 'Ordinary for its time: hereditary slaves a large share of the people (G9.1); no famine toll of a tenth recorded.',
               '同时代一般：世袭奴婢占人口甚多（G9.1）；未见十分之一人口之饥荒死亡记载。'),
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

# ---------------------------------------------------------------- D5, D6: the splits (G4.6)
d.link_event('E05040', 'P00297', 'party', 'phase', 'The Peace of Turin (1381) ends the phase of the Stato da Màr and the wars with Genoa.',
             '都灵和约（1381年）结束海上领地与对热那亚诸战之阶段。', source='enwiki;britannica_venice')
d.set_phase('P00297-02', source='enwiki;s414_venice', reason='G4.6 split at 1381 (S414 D5 a)', start=1381,
            note_en='From the Peace of Turin (1381) after the War of Chioggia: Durrës (1392) and Athens (1395), the Terraferma from Padua, Vicenza and Verona (1404–1405) to Friuli (1420) and Bergamo, the Ottoman war (1463–1479), Cyprus (1489), until the League of Cambrai (1508). Rubric anchor no. 21.',
            note_zh='自基奥贾之战后之都灵和约（1381年）起：都拉佐（1392年）与雅典（1395年），自帕多瓦、维琴察、维罗纳（1404—1405年）至弗留利（1420年）与贝加莫之大陆领地，对奥斯曼之战（1463—1479年），塞浦路斯（1489年），至康布雷同盟（1508年）止。评级锚点第21号。')
d.set_phase('P00681-01', source='enwiki;s414_joseon', reason='G4.6 split at 1506 (S414 D6 a)', end=1506,
            note_en='From Yi Seonggye\'s accession (1392): Hanseong (1394), the strifes of the princes, Sejong\'s reign (1418–1450) with Hangul (1443), the Gyeyu coup (1453), the Gyeongguk daejeon (1485) and Yeonsangun\'s purges (1498, 1504), until the coup that put Jungjong on the throne (1506). Rubric anchor #4.',
            note_zh='自李成桂即位（1392年）起：定都汉城（1394年），王子之乱，世宗朝（1418—1450年）创训民正音（1443年），癸酉靖难（1453年），颁《经国大典》（1485年），燕山君之士祸（1498、1504年），至中宗反正（1506年）止。评级标尺锚点4。')
d.set_measure('P00681-01', source='cliopatria', reason='phase re-cut to 1392-1506 (S414 D6 a)', area_kkm2='232.9', area_year='1450',
              note_en='Cliopatria (gis): 1440–1515 snapshot (Joseon reached the Yalu and Tumen in the 1440s). Population: enwiki 9.2 million (1500); Lee Young-hoon\'s series (5.55 million in 1392, 18.38 million in 1810) gives about 9 million by 1500.',
              note_zh='Cliopatria（gis）：1440—1515年快照（1440年代拓至鸭绿江、图们江）。人口：英文维基作920万（1500年）；李荣薰之序列（1392年555万，1810年1838万）推算1500年前后约900万。')
NEWID = {}
for n in NEW:
    row = {c: '' for c in d.cols['phases']}
    row.update({'phase_id': d.next_phase_id(n['pid']), 'polity_id': n['pid'], 'start': str(n['start']), 'end': str(n['end']),
                'name_en': n['name_en'], 'name_zh': n['name_zh'], 'note_en': n['note_en'], 'note_zh': n['note_zh']})
    d.t['phases'].append(row); d._touch('phases')
    d._note('add_phase', row['phase_id'], f'{d.label(n["pid"])}: {n["start"]}–{n["end"]} {n["name_en"]} (G4.6 split, {SES} {n["dn"]} a)', n['src'])
    NEWID[n['pid']] = row['phase_id']
    d.set_measure(row['phase_id'], source=n['src'], reason=f'new phase ({SES} {n["dn"]} a)', **n['measure'])

# ---------------------------------------------------------------- the nine anchors
ratings = {r['scope_id']: dict(r) for r in d.t['ratings']}
log = []
assert len(A) == 9
for num, era, sid, tests, cells, srcs, extra in A:
    old = ratings[sid]
    assert old['rubric_version'] == '3.1' and (f'Rubric anchor no. {num} ' in old['note_en'] or f'anchor no. {num}' in old['note_en']), (sid, old['rubric_version'])
    f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    grade, tot = rule(tests)
    en = [f'{SES} {PART}, part 1 (rubric {RUBRIC}): anchor no. {num} re-fixed against the A test and the ladder (era {era}); '
          f'grades and lines as in docs/rating-rubric.md section 5, v4.2.']
    zh = [f'{SES} M1d收尾第一部分（评分标准{RUBRIC}）：锚定政权第{num}号依A的检验与阶梯（{era}时代）重定；等级与理由见docs/rating-rubric.md第5节（v4.2）。']
    if extra:
        en.append(extra)
        zh.append({'P00681-01': '依G4.6于1506年拆分，本阶段改为1392—1506年（D6 a）；存续按新终年之年龄。',
                   'P00297-02': '依G4.6于1381年拆分，本阶段改为1381—1508年（D5 a）。'}[sid])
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
            assert sid in ('P00681-01', 'P00297-02'), (sid, q)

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
                    f'{n["end"] if n["pid"] == "P00297" else n["start"]} ({n["dn"]} a); all six dimensions read against the E05 and E06 rungs. {t_en} Source: {n["src"]}.')
    f['note_zh'] = (f'{SES} M1d收尾第一部分（评分标准{RUBRIC}）：依G4.6于{n["end"] if n["pid"] == "P00297" else n["start"]}年拆分所生之新阶段（{n["dn"]} a）；'
                    f'六项维度均依E05、E06阶梯判读。{t_zh}来源：{n["src"]}。')
    d.set_rating(sid, source=n['src'], rubric_version=RUBRIC, prompt_version='rating-v1', method='ai_assisted', rated_on=TODAY, **f)

# ---------------------------------------------------------------- D2: two rung lines that pointed to this close
RUNGLINES = {
 'P00621-08': ('Cannon were cast and used as others used them and are Military (G3.1): the ordinary toolkit of its age.',
               '火炮之铸造与使用同于他国，且属军事（G3.1）：当世通行技术。'),
 'P00578-02': ('Andalusi building, paper and crafts were received techniques (G3.1): the ordinary toolkit of its age.',
               '安达卢斯式建筑、造纸与手工皆传入之技（G3.1）：当世通行技术。'),
}
for sid, (l_en, l_zh) in RUNGLINES.items():
    old = next(dict(r) for r in d.t['ratings'] if r['scope_id'] == sid)
    assert old['tech'] == 'C' and 'M1d close' in old['tech_why_en'], sid
    f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    f['tech_why_en'], f['tech_why_zh'] = l_en, l_zh
    check_len(sid, f)
    f['note_en'] = old['note_en'] + (f' {SES} {PART}, part 1: Tech C kept, line re-worded (D2 a): the ladder of E06 now has C '
                                     'for this rung, so the line no longer points to the close. Other cells and the rubric version unchanged.')
    f['note_zh'] = old['note_zh'] + f'{SES} M1d收尾第一部分：科技C维持，理由改写（D2 a）：E06阶梯此级今作C，理由不再指向收尾。其余各格与评分标准版本不变。'
    d.set_rating(sid, source='enwiki', rubric_version=old['rubric_version'],
                 prompt_version=old['prompt_version'], method=old['method'], rated_on=old['rated_on'], **f)
    log.append((sid, 'tech', 'C', 'C', 'D2'))

ch = [x for x in log if x[2] and x[2] != x[3]]
print(f'{SES}: {len(A)} anchor rows rewritten, {len(NEW)} new phases ({", ".join(NEWID.values())}); '
      f'{len([x for x in log if x[2]])} anchor cells re-read or re-worded; {len(ch)} grade changes')
for sid, dim, a, b, dn in ch:
    print(f'  {sid} {dim}: {a} -> {b}  ({dn})')
d.save()
