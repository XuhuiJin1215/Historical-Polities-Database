"""S234 — S3-G09-B3a: the Rhenish electorates and Bavaria. Adds the Electorates of Mainz, Cologne and Trier and the Electoral Palatinate
(R1 a, standards v1.54); re-phases the Electorate (and Kingdom) of Bavaria (P00823); tests the Hanseatic League (C063), the medieval Duchy of
Schleswig (C051) and Holstein-Gottorp (C083); records the R1 group rows (C047, C052, C054). First half of B3 (split by Xuhui in S234: the
re-phased batch was ~57 phases against the W1 limit of ~45); Saxony, Brandenburg, Prussia and Hanover follow in B3b.
PROPOSED 2026-11-19 (S234). Report notes/sessions/2026-11-19-S234-G09-B3a.md. Template: changes/S233_G09_B2b.py (adds as in S232).

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 End of the three ecclesiastical electorates: 'a' 1803 (the Imperial Recess secularised them; each kept a right-bank remainder after
     the French conquest of the left bank, a final phase 1792/1794–1803) | 'b' end at the loss of the capital and the left bank (Mainz 1797,
     Cologne and Trier 1794), nominal end 1803.
  D2 The Palatinate 1623–1648: 'a' one polity with a gap (the same Simmern line restored at Westphalia after 25 years, §3.3) |
     'b' two polities, 1356–1623 and 1648–1777 (the vote of 1648 was a new, eighth electorate).
  D3 The Hanseatic League (C063): 'a' recorded non_polity (no standing executive, treasury or army; members subjects of their lords) |
     'b' a confederation polity c. 1356–1669 (I5 v1.12 step 1: the Diet waged war and made treaties).
  D4 Holstein-Gottorp's sovereign share of Schleswig (C083): 'a' recorded i5_v3 (the ducal shares were co-governed with the Danish king,
     Holstein stayed an imperial fief, and the duchy acted as Sweden's client) | 'b' a polity 1658–1713 with gaps 1675–1679 and 1684–1689.
  D5 The medieval Duchy of Schleswig (C051): 'a' recorded i5_v3 (a Danish fief; the dukes' wars with the kings were wars over the fief
     and the crown) | 'b' the Abel-line duchy a polity 1232–1375.

Run from the repo root:  python changes/S234_G09_B3a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S234')
DATE = '2026-11-19'
W = 'enwiki'
CE = 'reg.central_europe'
CLIO = 'cliopatria'
BAV = 'P00823'
HRE, AUS, FR1, FRE, DEN, SWE, PRU, SAX, HAN, GEMP = 'P00338', 'P00726', 'P00904', 'P00920', 'P00409', 'P00432', 'P00780', 'P00659', 'P00852', 'P01035'
TAG = ('S3-G09-B3a (S234): ', 'S3-G09-B3a（S234）：')

# ------------------------------------------------------------------ sources
CEM, CEC, RORG, KULA, RESID, TPAL, TBAV, HLB, STJB, FOTW = ('ce1913_mainz', 'ce1913_cologne', 'rulersorg_german_eccl', 'kuladig_trier_tombs',
    'residenzen_trier', 'tacitus_kurpfalz', 'tacitus_bavaria', 'hlb_foreign_ministry', 'statjb_reich_1882', 'fotw_bavaria_electorate')
for args in [
        (CEM, 'Catholic Encyclopedia (1913), "Mainz" (en.wikisource; read through the API, S234)', 'https://en.wikisource.org/wiki/Catholic_Encyclopedia_(1913)/Mainz', DATE,
         'The archbishops of Mainz with their years from Gerlach of Nassau (1346–71) to Erthal (1774–1802): the schism of 1371–1381, the Diocesan Feud of 1461–1463, the Swedish and French occupations of 1631–1648.'),
        (CEC, 'Catholic Encyclopedia (1913), "Cologne" (en.wikisource; read through the API, S234)', 'https://en.wikisource.org/wiki/Catholic_Encyclopedia_(1913)/Cologne', DATE,
         'The archbishops of Cologne with their years from Walram of Jülich (1332–49) to Clemens August (1723–61): Kuno of Falkenstein, Hermann of Wied, the Cologne War, the five Wittelsbach electors 1583–1761.'),
        (RORG, 'B. Cahoon, Rulers.org, "Germany: ecclesiastical states" (read with the web fetch tool, S234)', 'https://rulers.org/gereccl.html', DATE,
         'Archbishop-electors of Mainz from 1695, Trier from 1676 and Cologne from 1688 with exact dates; Trier and Cologne vacant from 1802 and 1801 to 27 April 1803.'),
        (KULA, 'KuLaDig (Landschaftsverband Rheinland), "Grabmäler der Erzbischöfe im Trierer Dom" (read through a search extract, S234)', 'https://www.kuladig.de/Objektansicht/Drucken/O-95505-20140630-2', DATE,
         'Search extract: the archbishops of Trier with their years, Balduin (1307–1354), Boemund II (1354–1362), Kuno II (1362–1388), Werner (1388–1418), Otto (1418–1430), Raban (1430–1439), Jakob I (1439–1456).'),
        (RESID, 'Höfe und Residenzen im spätmittelalterlichen Reich (Residenzenforschung 15.I, 2003), "Trier" (adw-goe.de PDF; read through a search extract, S234)',
         'https://adw-goe.de/fileadmin/forschungsprojekte/resikom/dokumente/pdfs/HBI/B_2_Trier.pdf', DATE,
         'Search extract: Kuno of Falkenstein (1362–88), Werner of Falkenstein (1388–1418) and Otto of Ziegenhain (1418–30) as archbishops-electors of Trier.'),
        (TPAL, 'Ö. Martinsson, Tacitus Historical Atlas, "Palatinate" (tacitus.nu; read with the web fetch tool, S234)', 'https://tacitus.nu/historical-atlas/regents/germany/pfalz1.htm', DATE,
         'Electors of the Palatinate 1329–1777 with years: Ruprecht I–III, the Heidelberg line to 1559, the Simmern line, "occupied by the Emperor" 1623–1628 and Maximilian 1628–1648, Karl Ludwig from 1648, the Neuburg line from 1685, Karl Theodor from 1742.'),
        (TBAV, 'Ö. Martinsson, Tacitus Historical Atlas, "Bavaria" (tacitus.nu; read with the web fetch tool, S234)', 'https://www.tacitus.nu/historical-atlas/regents/germany/bavaria.htm', DATE,
         'Rulers of Bavaria with years: Maximilian I 1597–1651, Ferdinand Maria 1651–1679, Maximilian II Emanuel 1679–1726, Karl Albrecht 1726–1745, Maximilian III Joseph 1745–1777, Karl Theodor 1777–1799, Maximilian I Joseph 1799–1825, Ludwig I, Maximilian II, Ludwig II.'),
        (HLB, 'Historisches Lexikon Bayerns, "State Ministry of Foreign Affairs" (historisches-lexikon-bayerns.de; read through a search extract, S234)',
         'https://www.historisches-lexikon-bayerns.de/Lexikon/EN:State_Ministry_of_Foreign_Affairs', DATE,
         'Search extract: the foreign ministers of Bavaria, with Pfordten (1849–1859), Schrenck (1859–1864) and Hohenlohe (1866–1870) holding the presidency of the Council of Ministers; Bray-Steinburg 1848–1849 and 1870–1871.'),
        (STJB, 'Statistisches Jahrbuch für das Deutsche Reich (1882), population of the German states (digi.bib.uni-mannheim.de; read through a search extract, S234)',
         'https://digi.bib.uni-mannheim.de/fileadmin/statjahrb/514401303_1882/pdf/514401303_0012.pdf', DATE,
         'Search extract: Bavaria 1864 4,807,440; 1867 4,824,421; 1871 4,863,450 inhabitants.'),
        (FOTW, 'Flags of the World, "Duchy and Electorate of Bavaria" and "Kingdom of Bavaria 1806–1918" (crwflags.com; read through search extracts, S234)',
         'https://crwflags.com/FOTW/flags/de-by_el.html', DATE,
         'Search extracts: the lozenged white-and-blue banner of the Wittelsbach arms used since 1337; an official flag for Bavaria adopted only in 1878, the earlier flags unofficial variants on the colours white and blue.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='exact', ep='exact', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
def ADD(fields, spans, phases, src, why):
    return d.add_polity(fields={'region_id': CE, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# ------------------------------------------------------------------ 0. vocabulary (coordinates, QIDs and zh titles from the English Wikipedia API, 2026-11-19)
d.set_term('places', 'place.munich', lat='48.138', lon='11.575', wikidata='Q1726', source=W, reason='coordinates and QID from the English Wikipedia API (S234)')
for tid, en, zh, lat, lon, qid, nen, nzh in [
        ('place.mainz', 'Mainz', '美因茨', '49.999', '8.274', 'Q1720', 'Seat of the archbishop-electors of Mainz', '美因茨大主教选帝侯之驻地'),
        ('place.aschaffenburg', 'Aschaffenburg', '阿沙芬堡', '49.967', '9.15', 'Q3942', 'Second residence of the electors of Mainz, their seat after the loss of Mainz (1797)', '美因茨选帝侯之第二驻地，失去美因茨后（1797年）为其驻地'),
        ('place.bonn', 'Bonn', '波恩', '50.735', '7.102', 'Q586', 'Residence of the archbishop-electors of Cologne', '科隆大主教选帝侯之驻地'),
        ('place.arnsberg', 'Arnsberg', '阿恩斯贝格', '51.4', '8.067', 'Q3896', 'Seat of the government of Electoral Cologne in the Duchy of Westphalia after 1794', '1794年后科隆选侯国于威斯特伐利亚公国之政府驻地'),
        ('place.trier', 'Trier', '特里尔', '49.757', '6.641', 'Q3138', 'Seat of the archbishop-electors of Trier', '特里尔大主教选帝侯之驻地'),
        ('place.koblenz', 'Koblenz (Ehrenbreitstein)', '科布伦茨（埃伦布赖特施泰因）', '50.36', '7.598', 'Q3104', 'Residence of the electors of Trier at Ehrenbreitstein and Koblenz from the 17th century', '17世纪起特里尔选帝侯于埃伦布赖特施泰因与科布伦茨之驻地'),
        ('place.heidelberg', 'Heidelberg', '海德堡', '49.417', '8.717', 'Q2966', 'Seat of the electors palatine', '普法尔茨选帝侯之驻地'),
        ('place.dusseldorf', 'Düsseldorf', '杜塞尔多夫', '51.226', '6.777', 'Q1718', 'Residence of Elector Palatine John William (1690–1716)', '普法尔茨选帝侯约翰·威廉之驻地（1690—1716年）'),
        ('place.mannheim', 'Mannheim', '曼海姆', '49.488', '8.466', 'Q2119', 'Seat of the electors palatine from 1720', '1720年起普法尔茨选帝侯之驻地')]:
    d.add_term('places', id=tid, en=en, zh=zh, modern_en=en.split(' (')[0], modern_zh=zh.split('（')[0], country='DEU', lat=lat, lon=lon, wikidata=qid,
               note_en=nen, note_zh=nzh, source=W)
d.add_term('titles', id='title.archbishop_elector', en='Archbishop-Elector', zh='大主教选帝侯', gender='m', source=W,
           note_en='An archbishop of Mainz, Cologne or Trier as prince-elector and temporal ruler of his electorate (Golden Bull, 1356)', note_zh='美因茨、科隆或特里尔大主教，兼为选帝侯及其选侯国之世俗统治者（1356年金玺诏书）')
d.add_term('titles', id='title.administrator_eccl', en='Administrator', zh='管理者', gender='n', source=W,
           note_en='A coadjutor or administrator governing an ecclesiastical principality in place of its prelate', note_zh='代替主教治理教会诸侯国之助理主教或管理者')

# ------------------------------------------------------------------ 1. Bavaria: polity fields and spans (notes refreshed; nominal years labelled, v1.44)
d.set_polity(BAV, source=W, enwiki='Electorate of Bavaria', wikidata='Q256961', present_day_codes='DEU;AUT')
B1_EN = ('S230 C078. Duke Maximilian I received the electoral dignity taken from the Palatinate (25 February 1623) in the Thirty Years\' War, with the Upper Palatinate '
         '(1628), confirmed at Westphalia (1648); the entry starts with it (HRE filter, R1 a, standards v1.54). Nominal start: 1180 (Otto of Wittelsbach invested with '
         'the Duchy of Bavaria; HRE filter). Ends 1704: after Blenheim the Treaty of Ilbersheim (7 November 1704) handed the electorate to Austrian administration; '
         'Max Emanuel stayed in the Netherlands under the imperial ban (1706). Evidence tier A (I4 v1.24).')
B1_ZH = ('S230 C078。马克西米利安一世公爵于三十年战争中获授自普法尔茨夺得之选帝侯资格（1623年2月25日），并得上普法尔茨（1628年），经威斯特伐利亚和约（1648年）确认；本条目自此起算'
         '（神圣罗马帝国筛选，R1 a，标准v1.54）。名义起始：1180年（维特尔斯巴赫的奥托受封巴伐利亚公国；神圣罗马帝国筛选）。止于1704年：布伦海姆战役后伊尔贝斯海姆条约（1704年11月7日）'
         '将选侯国交奥地利管理；马克西米利安·埃马努埃尔留居尼德兰并遭帝国禁令（1706年）。证据等级A（I4 v1.24）。')
d.set_span(BAV, 1, certainty='probable', source=W + ';' + TBAV, note_en=TAG[0] + B1_EN, note_zh=TAG[1] + B1_ZH)
B2_EN = ('After a gap (1704–1714: Austrian administration after Blenheim; the elector in exile and under the imperial ban), the Treaty of Baden (1714) restored Max '
         'Emanuel (§3.3: the same house and title, ten years). Charles Albert was emperor as Charles VII (1742–1745) while Austria occupied Bavaria (1742, 1743–1744; '
         'not a gap). In 1777 Charles Theodore of the Palatine line inherited Bavaria and the Palatinate merged into it (same house, §3.2). Maximilian IV Joseph took '
         'the title King of Bavaria (1 January 1806): a change of title of the same state and house (v1.7). The constitution of 1818 made it a constitutional '
         'monarchy. Ends 1871: Bavaria became a member state of the German Empire (with reserved rights); it continued as a kingdom to 1918.')
B2_ZH = ('经中断（1704—1714年：布伦海姆战役后奥地利管理；选帝侯流亡并遭帝国禁令）后，巴登条约（1714年）使马克西米利安·埃马努埃尔复位（§3.3：同一王室与称号，相隔十年）。'
         '卡尔·阿尔布雷希特为皇帝查理七世（1742—1745年），其间奥地利占领巴伐利亚（1742年、1743—1744年；不作中断）。1777年普法尔茨系之卡尔·特奥多尔继承巴伐利亚，普法尔茨并入'
         '（同一王室，§3.2）。马克西米利安四世·约瑟夫称巴伐利亚国王（1806年1月1日）：同一国家与王室之称号变更（v1.7）。1818年宪法使之成为君主立宪国。止于1871年：巴伐利亚成为'
         '德意志帝国成员邦（保有特别权利）；作为王国延续至1918年。')
d.set_span(BAV, 2, certainty='probable', source=W + ';' + TBAV, note_en=B2_EN, note_zh=B2_ZH)

# ------------------------------------------------------------------ 2. the four added electorates (R1 a)
M_EN = ('S230 C059. The archbishop of Mainz, first of the seven electors fixed by the Golden Bull (1356), arch-chancellor of Germany and president of the electoral '
        'college, ruled a scattered ecclesiastical principality (the Hochstift around Mainz and Aschaffenburg, the Eichsfeld and Erfurt) elected by the cathedral '
        'chapter. One polity through the schism of 1371–1381 and the Diocesan Feud of 1461–1463, after which Mainz lost its freedom (1462). Swedish (1631–1636) and '
        'French (1644–1648, 1688–1689) occupations did not end the electorate. The French took Mainz in October 1792 (the Republic of Mainz, 1793) and kept the left '
        'bank from 1797 (Campo Formio); the electors governed the right bank from Aschaffenburg. Ends 1803: the Imperial Recess (Reichsdeputationshauptschluss, 25 '
        'February 1803) secularised the electorate; Dalberg kept Aschaffenburg and the electoral dignity, transferred to Regensburg (recorded i2_t3, S230) (D1 a). '
        'Evidence tier A (I4 v1.24): first contemporary record 1356 (the Golden Bull).')
M_ZH = ('S230 C059。美因茨大主教为金玺诏书（1356年）所定七选帝侯之首，任德意志大宰相及选帝侯团主席，统治一由主教座堂圣职团选举之分散教会诸侯国（美因茨与阿沙芬堡周围之主教领地、'
        '艾希斯费尔德与埃尔福特）。1371—1381年分裂及1461—1463年美因茨教区之争期间政权如一，其后美因茨失去自治（1462年）。瑞典（1631—1636年）与法国（1644—1648、1688—1689年）'
        '占领未终止选侯国。法军于1792年10月取美因茨（美因茨共和国，1793年），1797年起据有莱茵河左岸（坎波福尔米奥和约）；选帝侯自阿沙芬堡治理右岸。止于1803年：帝国代表团会议'
        '决议（1803年2月25日）将选侯国世俗化；达尔贝格保有阿沙芬堡与选帝侯资格，后者移至雷根斯堡（记为i2_t3，S230）（D1 a）。证据等级A（I4 v1.24）：最早同时代记载为1356年（金玺诏书）。')
MAINZ = ADD({'evidence_tier': 'A', 'present_day_codes': 'DEU', 'name_en': 'Electorate of Mainz', 'name_zh': '美因茨选侯国', 'enwiki': 'Electorate of Mainz', 'wikidata': 'Q284667',
             'founder_en': 'Gerlach of Nassau', 'founder_zh': '拿骚的格拉赫', 'lineage_id': ''},
            [SP(1356, 1803, W + ';' + CEM + ';' + RORG, M_EN, M_ZH)],
            [P(1356, 1462, 'Electors to the fall of Mainz', '至美因茨陷落之诸选帝侯',
               'From the Golden Bull (1356): Gerlach and the schism of 1371–1381, the University of Erfurt (1392), the Diocesan Feud, until Adolf II stormed Mainz (1462).',
               '自金玺诏书（1356年）起：格拉赫与1371—1381年之分裂，埃尔福特大学（1392年），美因茨教区之争，至阿道夫二世攻取美因茨（1462年）止。'),
             P(1462, 1555, 'From the fall of Mainz to the Peace of Augsburg', '自美因茨陷落至奥格斯堡和约',
               'From the capture of Mainz (1462): the University of Mainz (1477), Berthold of Henneberg and the imperial reform, Albert of Brandenburg and the indulgence dispute, the Peasants\' War, until the Peace of Augsburg (1555).',
               '自攻取美因茨（1462年）起：美因茨大学（1477年），亨内贝格的贝特霍尔德与帝国改革，勃兰登堡的阿尔布雷希特与赎罪券之争，德意志农民战争，至奥格斯堡和约（1555年）止。'),
             P(1555, 1648, 'Counter-Reformation and the Thirty Years\' War', '反宗教改革与三十年战争',
               'From the Peace of Augsburg (1555): the Jesuits at Mainz, the recovery of the Eichsfeld, the Swedish occupation (1631–1636) and the French (1644–1648), until the Peace of Westphalia (1648).',
               '自奥格斯堡和约（1555年）起：耶稣会士入美因茨，收复艾希斯费尔德，瑞典占领（1631—1636年）与法国占领（1644—1648年），至威斯特伐利亚和约（1648年）止。'),
             P(1648, 1792, 'From Westphalia to the French Revolutionary Wars', '自威斯特伐利亚至法国大革命战争',
               'From the Peace of Westphalia (1648): Johann Philipp and Lothar Franz von Schönborn, the French occupation of 1688–1689, the baroque and the Enlightenment under Erthal, until the French took Mainz (1792).',
               '自威斯特伐利亚和约（1648年）起：约翰·菲利普与洛塔尔·弗朗茨·冯·申博恩，1688—1689年法国占领，巴洛克与埃尔塔尔治下之启蒙，至法军攻取美因茨（1792年）止。'),
             P(1792, 1803, 'French wars and the right-bank remainder', '法国战争与右岸余土',
               'From the French capture of Mainz (1792): the Republic of Mainz and the siege of 1793, the loss of the left bank (1797), government from Aschaffenburg, until the secularisation (1803).',
               '自法军攻取美因茨（1792年）起：美因茨共和国与1793年之围，失去左岸（1797年），自阿沙芬堡施政，至世俗化（1803年）止。')],
            W + ';' + CEM, 'S230 C059 add (R1 a)')
C_EN = ('S230 C060. The archbishop of Cologne, elector by the Golden Bull (1356) and arch-chancellor of Italy, ruled the Electorate (the Rhenish Erzstift with Bonn, '
        'the Duchy of Westphalia from 1180 and the Vest Recklinghausen) elected by the cathedral chapter; the city of Cologne was outside his rule (Worringen, 1288; a '
        'free imperial city from 1475). One polity through the Cologne War (1583–1588), the Wittelsbach secundogeniture (1583–1761) and Joseph Clemens\'s imperial ban '
        '(1702–1714). French troops took Bonn and Cologne in October 1794 and France annexed the left bank (1801); the government withdrew to Arnsberg. Ends 1803: the '
        'Imperial Recess gave the Duchy of Westphalia to Hesse-Darmstadt and the Vest to Arenberg; the see was vacant from 1801 (D1 a). Evidence tier A (I4 v1.24).')
C_ZH = ('S230 C060。科隆大主教依金玺诏书（1356年）为选帝侯及意大利大宰相，统治由主教座堂圣职团选举之选侯国（含波恩之莱茵主教领地、1180年起之威斯特伐利亚公国与雷克林豪森区）；'
        '科隆城不在其统治之下（沃林根之战，1288年；1475年起为帝国自由城市）。科隆战争（1583—1588年）、维特尔斯巴赫幼支世袭（1583—1761年）及约瑟夫·克莱门斯遭帝国禁令（1702—1714年）'
        '期间政权如一。法军于1794年10月取波恩与科隆，法国吞并左岸（1801年）；政府退至阿恩斯贝格。止于1803年：帝国代表团会议决议以威斯特伐利亚公国予黑森-达姆施塔特，雷克林豪森区予阿伦贝格；'
        '1801年起该教区出缺（D1 a）。证据等级A（I4 v1.24）。')
COL = ADD({'evidence_tier': 'A', 'present_day_codes': 'DEU', 'name_en': 'Electorate of Cologne', 'name_zh': '科隆选侯国', 'enwiki': 'Electorate of Cologne', 'wikidata': 'Q7904317',
           'founder_en': 'William of Gennep', 'founder_zh': '亨讷普的威廉', 'lineage_id': ''},
          [SP(1356, 1803, W + ';' + CEC + ';' + RORG, C_EN, C_ZH)],
          [P(1356, 1475, 'Electors to the siege of Neuss', '至诺伊斯之围之诸选帝侯',
             'From the Golden Bull (1356): Frederick of Saarwerden, Dietrich of Moers and the Soest Feud, Ruprecht of the Palatinate, until the siege of Neuss and the city\'s free status (1475).',
             '自金玺诏书（1356年）起：萨尔韦登的腓特烈，默尔斯的迪特里希与索斯特之争，普法尔茨的鲁普雷希特，至诺伊斯之围与科隆城获自由地位（1475年）止。'),
           P(1475, 1583, 'From Neuss to the Cologne War', '自诺伊斯至科隆战争',
             'From the siege of Neuss (1475): Hermann of Hesse, Hermann of Wied\'s attempted reformation and deposition (1546–1547), Salentin of Isenburg, until Gebhard Truchsess\'s conversion and the Cologne War (1583).',
             '自诺伊斯之围（1475年）起：黑森的赫尔曼，维德的赫尔曼之宗教改革尝试与被废（1546—1547年），伊森堡的萨伦廷，至格布哈特·特鲁克泽斯改宗与科隆战争（1583年）止。'),
           P(1583, 1688, 'Wittelsbach electors to 1688', '至1688年之维特尔斯巴赫选帝侯',
             'From Ernest of Bavaria\'s election (1583): the Cologne War, the papal nunciature, Ferdinand of Bavaria in the Thirty Years\' War, Maximilian Henry\'s French alliance, until the disputed election of 1688.',
             '自巴伐利亚的恩斯特当选（1583年）起：科隆战争，教廷大使馆，三十年战争中巴伐利亚的斐迪南，马克西米利安·海因里希之法国同盟，至1688年争议选举止。'),
           P(1688, 1794, 'From the election of 1688 to the French conquest', '自1688年选举至法国征服',
             'From the disputed election and the Nine Years\' War (1688): Joseph Clemens under the imperial ban (1702–1714), Clemens August\'s Brühl and Bonn, Maximilian Francis, until the French took Bonn (1794).',
             '自争议选举与九年战争（1688年）起：遭帝国禁令之约瑟夫·克莱门斯（1702—1714年），克莱门斯·奥古斯特之布吕尔与波恩，马克西米利安·弗朗茨，至法军取波恩（1794年）止。'),
           P(1794, 1803, 'Westphalian remainder', '威斯特伐利亚余土',
             'From the French conquest of the left bank (1794): government from Arnsberg over the Duchy of Westphalia and the Vest, the annexation of the left bank (1801) and the vacancy, until the secularisation (1803).',
             '自法国征服左岸（1794年）起：自阿恩斯贝格治理威斯特伐利亚公国与雷克林豪森区，左岸被吞并（1801年）与出缺，至世俗化（1803年）止。')],
          W + ';' + CEC, 'S230 C060 add (R1 a)')
T_EN = ('S230 C061. The archbishop of Trier, elector by the Golden Bull (1356) and arch-chancellor of Burgundy, ruled the Electorate along the Moselle between Trier and '
        'Koblenz, elected by the cathedral chapter; the residence moved to Ehrenbreitstein and Koblenz in the 17th century. One polity through the Manderscheid Feud '
        '(1430–1436), Sickingen\'s siege of Trier (1522), the Spanish and French occupations of the Thirty Years\' War (Sötern a prisoner 1635–1645) and the wars of '
        'Louis XIV. French troops took Trier (August 1794) and Koblenz (October 1794); Ehrenbreitstein held out to 1799 and the left bank was annexed (1801). Ends '
        '1803: the Imperial Recess gave the right-bank remainder to Nassau-Weilburg; Clemens Wenceslaus had resigned the see (1801/1802) (D1 a). Evidence tier A (I4 v1.24).')
T_ZH = ('S230 C061。特里尔大主教依金玺诏书（1356年）为选帝侯及勃艮第大宰相，统治特里尔与科布伦茨之间摩泽尔河沿岸之选侯国，由主教座堂圣职团选举；17世纪驻地迁往埃伦布赖特施泰因与科布伦茨。'
        '曼德沙伊德之争（1430—1436年）、济金根围攻特里尔（1522年）、三十年战争中西班牙与法国之占领（泽特恩1635—1645年被囚）及路易十四诸战期间政权如一。法军取特里尔（1794年8月）'
        '与科布伦茨（1794年10月）；埃伦布赖特施泰因坚守至1799年，左岸被吞并（1801年）。止于1803年：帝国代表团会议决议以右岸余土予拿骚-魏尔堡；克莱门斯·文策斯劳斯已辞去主教职'
        '（1801/1802年）（D1 a）。证据等级A（I4 v1.24）。')
TRI = ADD({'evidence_tier': 'A', 'present_day_codes': 'DEU', 'name_en': 'Electorate of Trier', 'name_zh': '特里尔选侯国', 'enwiki': 'Electorate of Trier', 'wikidata': 'Q1794352',
           'founder_en': 'Bohemond II of Saarbrücken', 'founder_zh': '萨尔布吕肯的博埃蒙德二世', 'lineage_id': ''},
          [SP(1356, 1803, W + ';' + KULA + ';' + RORG, T_EN, T_ZH)],
          [P(1356, 1456, 'Falkenstein electors and the Manderscheid Feud', '法尔肯施泰因诸选帝侯与曼德沙伊德之争',
             'From the Golden Bull (1356): Kuno and Werner of Falkenstein, Otto of Ziegenhain, the Manderscheid Feud (1430–1436) and Jakob of Sierck, until Johann of Baden\'s election (1456).',
             '自金玺诏书（1356年）起：法尔肯施泰因的库诺与维尔纳，齐根海因的奥托，曼德沙伊德之争（1430—1436年）与西尔克的雅各布，至巴登的约翰当选（1456年）止。'),
           P(1456, 1581, 'From Johann of Baden to Jakob of Eltz', '自巴登的约翰至埃尔茨的雅各布',
             'From Johann of Baden\'s election (1456): the University of Trier (1473), Sickingen\'s siege (1522), Richard of Greiffenklau and the defence against the Reformation, the subjection of the city (1580), until Johann of Schönenberg (1581).',
             '自巴登的约翰当选（1456年）起：特里尔大学（1473年），济金根之围（1522年），格赖芬克劳的理查德与抵制宗教改革，特里尔城被迫服从（1580年），至舍嫩贝格的约翰（1581年）止。'),
           P(1581, 1648, 'Counter-Reformation and the Thirty Years\' War', '反宗教改革与三十年战争',
             'From Johann of Schönenberg (1581): the witch trials (1581–1593), Sötern\'s French alliance, the Spanish and French occupations and his captivity (1635–1645), until the Peace of Westphalia (1648).',
             '自舍嫩贝格的约翰（1581年）起：猎巫审判（1581—1593年），泽特恩之法国同盟，西班牙与法国之占领及其被囚（1635—1645年），至威斯特伐利亚和约（1648年）止。'),
           P(1648, 1794, 'From Westphalia to the French conquest', '自威斯特伐利亚至法国征服',
             'From the Peace of Westphalia (1648): the French occupations of 1673–1675, 1684–1698, 1702–1714 and 1734–1737, the residence at Ehrenbreitstein and Koblenz, Clemens Wenceslaus, until the French took Trier and Koblenz (1794).',
             '自威斯特伐利亚和约（1648年）起：1673—1675、1684—1698、1702—1714与1734—1737年法国占领，埃伦布赖特施泰因与科布伦茨之驻地，克莱门斯·文策斯劳斯，至法军取特里尔与科布伦茨（1794年）止。'),
           P(1794, 1803, 'Right-bank remainder', '右岸余土',
             'From the French conquest (1794): the elector in exile, Ehrenbreitstein besieged until 1799, the annexation of the left bank (1801) and the resignation of the see, until the secularisation (1803).',
             '自法国征服（1794年）起：选帝侯流亡，埃伦布赖特施泰因被围至1799年，左岸被吞并（1801年）与辞去主教职，至世俗化（1803年）止。')],
          W + ';' + KULA, 'S230 C061 add (R1 a)')
PA_EN = ('S230 C062. The count palatine of the Rhine, first secular elector by the Golden Bull (1356) and imperial vicar, ruled the Lower Palatinate from Heidelberg and '
         'the Upper Palatinate from Amberg. Rupert III was king of the Romans (1400–1410); at his death the land was divided among his sons (1410), the Heidelberg line '
         'keeping the electorate. The Simmern line followed (1559) and made the Palatinate Calvinist (the Heidelberg Catechism, 1563). Frederick V\'s acceptance of '
         'the Bohemian crown (1619) and White Mountain (1620) led to the occupation of the Palatinate by Spanish and Bavarian troops and to the transfer of the '
         'electoral dignity and (1628) the Upper Palatinate to Bavaria (1623). Ends 1623 for the first span.')
PA_ZH = ('S230 C062。莱茵行宫伯爵依金玺诏书（1356年）为首位世俗选帝侯及帝国代理人，自海德堡统治下普法尔茨，自安贝格统治上普法尔茨。鲁普雷希特三世为罗马人国王（1400—1410年）；'
         '其去世后其地分予诸子（1410年），海德堡系保有选侯国。其后西默恩系继位（1559年），使普法尔茨改宗加尔文宗（海德堡要理问答，1563年）。腓特烈五世接受波希米亚王冠（1619年）'
         '及白山之战（1620年）导致普法尔茨为西班牙与巴伐利亚军队占领，选帝侯资格（1623年）与上普法尔茨（1628年）转予巴伐利亚。第一时段止于1623年。')
PB_EN = ('After a gap (1623–1648: Spanish and Bavarian occupation; Frederick V and his son in exile at The Hague), the Peace of Westphalia restored Charles Louis to the '
         'Lower Palatinate with a new, eighth electorate (§3.3: the same Simmern line, 25 years; D2 a). After the Simmern line (1685) the Catholic Neuburg line ruled '
         '(the Nine Years\' War devastated the land, 1688–1689; the court at Düsseldorf, then Mannheim from 1720), and from 1742 Charles Theodore of Sulzbach. Ends '
         '1777: Charles Theodore inherited Bavaria and the Palatine electorate merged into the Bavarian (the vote of 1648 lapsed). Evidence tier A (I4 v1.24).')
PB_ZH = ('经中断（1623—1648年：西班牙与巴伐利亚占领；腓特烈五世及其子流亡海牙）后，威斯特伐利亚和约以新设之第八选侯位使卡尔·路德维希复归下普法尔茨（§3.3：同一西默恩系，相隔25年；D2 a）。'
         '西默恩系绝嗣（1685年）后天主教之诺伊堡系统治（九年战争蹂躏其地，1688—1689年；宫廷驻杜塞尔多夫，1720年起驻曼海姆），1742年起苏尔茨巴赫之卡尔·特奥多尔。止于1777年：'
         '卡尔·特奥多尔继承巴伐利亚，普法尔茨选侯位并入巴伐利亚（1648年之选侯票失效）。证据等级A（I4 v1.24）。')
PAL = ADD({'evidence_tier': 'A', 'present_day_codes': 'DEU', 'name_en': 'Electoral Palatinate', 'name_zh': '普法尔茨选侯国', 'enwiki': 'Electoral Palatinate', 'wikidata': 'Q22880',
           'founder_en': 'Rupert I', 'founder_zh': '鲁普雷希特一世', 'lineage_id': ''},
          [SP(1356, 1623, W + ';' + TPAL, PA_EN, PA_ZH), SP(1648, 1777, W + ';' + TPAL, PB_EN, PB_ZH, tag=False)],
          [P(1356, 1410, 'Rupert I to Rupert III', '鲁普雷希特一世至三世',
             'From the Golden Bull (1356): Rupert I, the University of Heidelberg (1386), Rupert III as king of the Romans (1400), until his death and the partition (1410).',
             '自金玺诏书（1356年）起：鲁普雷希特一世，海德堡大学（1386年），鲁普雷希特三世为罗马人国王（1400年），至其去世与分治（1410年）止。'),
           P(1410, 1559, 'Heidelberg electors', '海德堡系选帝侯',
             'From the partition (1410): Frederick the Victorious, the Landshut War (1504–1505), the Peasants\' War, Otto Henry\'s Lutheran reformation, until the line died out (1559).',
             '自分治（1410年）起：胜利者腓特烈，兰茨胡特战争（1504—1505年），德意志农民战争，奥特海因里希之路德宗改革，至该系绝嗣（1559年）止。'),
           P(1559, 1623, 'Simmern electors and Calvinism', '西默恩系选帝侯与加尔文宗',
             'From Frederick III\'s accession (1559): the Heidelberg Catechism (1563), the Evangelical Union (1608), Frederick V\'s Bohemian crown and defeat, until the transfer of the electorate (1623).',
             '自腓特烈三世即位（1559年）起：海德堡要理问答（1563年），新教联盟（1608年），腓特烈五世之波希米亚王冠与战败，至选侯位转移（1623年）止。'),
           P(1648, 1685, 'Restored Simmern line', '复位之西默恩系',
             'From the Peace of Westphalia (1648): Charles Louis\'s reconstruction and immigration, the French wars of the 1670s, until Charles II died without heirs (1685).',
             '自威斯特伐利亚和约（1648年）起：卡尔·路德维希之重建与移民，1670年代法国诸战，至卡尔二世无嗣而终（1685年）止。'),
           P(1685, 1742, 'Neuburg electors', '诺伊堡系选帝侯',
             'From Philip William\'s accession (1685): the Nine Years\' War and the burning of Heidelberg (1689), John William at Düsseldorf, the move to Mannheim (1720), until Charles Philip\'s death (1742).',
             '自菲利普·威廉即位（1685年）起：九年战争与焚毁海德堡（1689年），驻杜塞尔多夫之约翰·威廉，迁往曼海姆（1720年），至卡尔·菲利普去世（1742年）止。'),
           P(1742, 1777, 'Charles Theodore at Mannheim', '曼海姆之卡尔·特奥多尔',
             'From Charles Theodore\'s accession (1742): the Mannheim court, its orchestra and academy, until he inherited Bavaria (1777).',
             '自卡尔·特奥多尔即位（1742年）起：曼海姆宫廷及其乐团与学院，至其继承巴伐利亚（1777年）止。')],
          W + ';' + TPAL, 'S230 C062 add (R1 a)')
NEW = [MAINZ, COL, TRI, PAL]
ALL = [BAV] + NEW
for pid, typ, en, zh, s, e, nen, nzh in [
        (MAINZ, 'historiographic', 'Kurmainz', '库尔美因茨', '', '', 'The German short name (Electoral Mainz)', '德语简称（选侯美因茨）'),
        (COL, 'historiographic', 'Kurköln', '库尔科隆', '', '', 'The German short name (Electoral Cologne)', '德语简称（选侯科隆）'),
        (TRI, 'historiographic', 'Kurtrier', '库尔特里尔', '', '', 'The German short name (Electoral Trier)', '德语简称（选侯特里尔）'),
        (PAL, 'historiographic', 'Kurpfalz', '库尔普法尔茨', '', '', 'The German short name (Electoral Palatinate)', '德语简称（选侯普法尔茨）')]:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. Bavaria re-phased (§1a; Ph7 names without evaluative words)
rp(BAV, [P(1623, 1648, 'Maximilian I and the Thirty Years\' War', '马克西米利安一世与三十年战争',
           'From the transfer of the electorate (1623): the Upper Palatinate (1628), the Swedish invasion (1632) and plague, until the Peace of Westphalia (1648).',
           '自选侯位转移（1623年）起：上普法尔茨（1628年），瑞典入侵（1632年）与瘟疫，至威斯特伐利亚和约（1648年）止。'),
         P(1648, 1704, 'From Westphalia to Blenheim', '自威斯特伐利亚至布伦海姆',
           'From the Peace of Westphalia (1648): Ferdinand Maria\'s reconstruction, Max Emanuel at Vienna (1683) and in the Netherlands, the War of the Spanish Succession, until Blenheim (1704).',
           '自威斯特伐利亚和约（1648年）起：斐迪南·玛丽亚之重建，马克西米利安·埃马努埃尔于维也纳（1683年）与尼德兰，西班牙王位继承战争，至布伦海姆战役（1704年）止。'),
         P(1714, 1745, 'Restoration and the imperial venture', '复位与皇位之争',
           'From the Treaty of Baden (1714): Max Emanuel restored, Charles Albert as Emperor Charles VII and the Austrian occupations, until the Peace of Füssen (1745).',
           '自巴登条约（1714年）起：马克西米利安·埃马努埃尔复位，卡尔·阿尔布雷希特为皇帝查理七世与奥地利占领，至菲森和约（1745年）止。'),
         P(1745, 1777, 'Maximilian III Joseph', '马克西米利安三世·约瑟夫',
           'From the Peace of Füssen (1745): neutrality, the Bavarian Academy of Sciences (1759), until the line died out (1777).',
           '自菲森和约（1745年）起：中立，巴伐利亚科学院（1759年），至该系绝嗣（1777年）止。'),
         P(1777, 1799, 'Union with the Palatinate', '与普法尔茨之合并',
           'From Charles Theodore\'s succession (1777): the Palatinate merged in, the War of the Bavarian Succession (1778–1779), the French wars on the Rhine, until his death (1799).',
           '自卡尔·特奥多尔继承（1777年）起：普法尔茨并入，巴伐利亚王位继承战争（1778—1779年），莱茵河之法国战争，至其去世（1799年）止。'),
         P(1799, 1818, 'Montgelas era and the kingdom', '蒙特格拉斯时代与王国',
           'From Maximilian IV Joseph\'s accession (1799): Montgelas\'s reforms, the gains of 1803–1810, the kingdom (1806) and the change of sides (1813), until the constitution (1818).',
           '自马克西米利安四世·约瑟夫即位（1799年）起：蒙特格拉斯之改革，1803—1810年之扩张，王国（1806年）与倒戈（1813年），至宪法（1818年）止。'),
         P(1818, 1848, 'Constitutional kingdom of Ludwig I', '路德维希一世之立宪王国',
           'From the constitution of 1818: the Landtag, Ludwig I\'s Munich, the Zollverein (1834), until his abdication in the revolution of 1848.',
           '自1818年宪法起：邦议会，路德维希一世之慕尼黑，关税同盟（1834年），至其于1848年革命中退位止。'),
         P(1848, 1871, 'Maximilian II and Ludwig II', '马克西米利安二世与路德维希二世',
           'From the revolution of 1848: the March ministries, Pfordten\'s third-Germany policy, the war of 1866 and the alliance with Prussia, until the German Empire (1871).',
           '自1848年革命起：三月内阁，普福尔滕之“第三德意志”政策，1866年战争与普鲁士同盟，至德意志帝国（1871年）止。')],
   src=W + ';' + TBAV)

# ------------------------------------------------------------------ 4. RULERS (every legacy row checked; enwiki lists with an independent list)
USED = set()
LEG_RIDS = {r['ruler_id'] for pid in ALL for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基'), acting='false'):
    if rid and zh is None:
        zh = row(rid)['name_zh']
    if rid and en is None:
        en = row(rid)['name_en']
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision='exact',
             end_precision='exact' if e != '' else '', is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED and rid in LEG_RIDS and row(rid)['polity_id'] == pid, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
MON, RIV, REG, HOG = 'monarch', 'rival_claimant', 'regent', 'head_of_government'
AE, EL, KING, ADM, QREG, CCM = 'title.archbishop_elector', 'title.elector', 'title.king', 'title.administrator_eccl', 'title.queen_regent', 'title.chairman_of_the_council_of_ministers'
def RUN(pid, rows, src, lst):
    for x in rows:
        rid, en, zh, s, e, ti, ro, cert, xe, xz, *alt = x
        R(pid, rid, en, zh, s, e, ti, ro, cert=cert, x_en=xe, x_zh=xz, src=src, lst=lst, alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '')

LM = ('enwiki "List of bishops and archbishops of Mainz"', '英文维基“美因茨主教与大主教列表”')
RUN(MAINZ, [
    ('', 'Gerlach of Nassau', '拿骚的格拉赫', 1356, 1371, AE, MON, 'probable', 'appointed 1346, in possession from 1353, d. 12 February 1371', '1346年受任，1353年起实际掌权，1371年2月12日卒'),
    ('', 'John of Luxembourg-Ligny', '卢森堡-利尼的约翰', 1371, 1373, AE, MON, 'probable', 'secured by Charles IV against the chapter\'s choice, d. 1373', '查理四世违圣职团之选而扶立，1373年卒'),
    ('', 'Louis of Meissen', '迈森的路德维希', 1374, 1381, AE, MON, 'disputed', 'papal appointee backed by Charles IV, held part of the see against Adolf of Nassau; abdicated Mainz 1381 (the list gives 1374–1379)', '为查理四世支持之教宗任命者，与拿骚的阿道夫争夺教区；1381年放弃美因茨（列表作1374—1379年）'),
    ('', 'Adolf I of Nassau', '拿骚的阿道夫一世', 1373, 1381, AE, RIV, 'disputed', 'the chapter\'s candidate in the schism, in possession of much of the see until the agreement of 1381', '分裂中圣职团之人选，至1381年协议前据有教区大部'),
    ('', 'Adolf I of Nassau', '拿骚的阿道夫一世', 1381, 1390, AE, MON, 'probable', 'sole archbishop from 1381, d. 6 February 1390; founded the University of Erfurt', '1381年起为唯一大主教，1390年2月6日卒；创立埃尔福特大学'),
    ('', 'Conrad II of Weinsberg', '魏因斯贝格的康拉德二世', 1390, 1396, AE, MON, 'probable', '1390–1396', '1390—1396年'),
    ('', 'Joffrid of Leiningen', '莱宁根的约夫里德', 1396, 1397, AE, RIV, 'disputed', 'elected by the chapter (1396), not confirmed; yielded to John of Nassau', '圣职团选出（1396年），未获批准；让位于拿骚的约翰'),
    ('', 'John II of Nassau', '拿骚的约翰二世', 1397, 1419, AE, MON, 'probable', 'appointed 26 January 1397, d. 23 September 1419; led the deposition of King Wenceslaus (1400)', '1397年1月26日受任，1419年9月23日卒；主导废黜文策尔国王（1400年）'),
    ('', 'Conrad III of Dhaun', '道恩的康拉德三世', 1419, 1434, AE, MON, 'probable', '1419–1434', '1419—1434年'),
    ('', 'Dietrich Schenk von Erbach', '迪特里希·申克·冯·埃尔巴赫', 1434, 1459, AE, MON, 'probable', '1434–1459', '1434—1459年'),
    ('', 'Diether von Isenburg', '迪特尔·冯·伊森堡', 1459, 1461, AE, MON, 'probable', 'elected 1459, deposed by Pius II (1461)', '1459年当选，1461年为庇护二世所废'),
    ('', 'Diether von Isenburg', '迪特尔·冯·伊森堡', 1461, 1463, AE, RIV, 'probable', 'held on against Adolf II in the Diocesan Feud until the peace of Zeilsheim (1463)', '于美因茨教区之争中与阿道夫二世相持，至蔡尔斯海姆和约（1463年）'),
    ('', 'Adolf II of Nassau', '拿骚的阿道夫二世', 1461, 1475, AE, MON, 'probable', 'appointed 1461, took Mainz 28 October 1462, d. 6 September 1475', '1461年受任，1462年10月28日攻取美因茨，1475年9月6日卒'),
    ('', 'Diether von Isenburg', '迪特尔·冯·伊森堡', 1475, 1482, AE, MON, 'probable', 'restored 1475, d. 1482; founded the University of Mainz (1477)', '1475年复位，1482年卒；创立美因茨大学（1477年）'),
    ('', 'Albert of Saxony', '萨克森的阿尔布雷希特', 1482, 1484, AE, MON, 'probable', 'administrator 1482–1484, a minor of the Wettin house', '1482—1484年为管理者，韦廷家族之未成年者'),
    ('', 'Berthold von Henneberg', '贝特霍尔德·冯·亨内贝格', 1484, 1504, AE, MON, 'probable', '1484–1504; leader of the imperial reform (1495)', '1484—1504年；帝国改革之领导者（1495年）'),
    ('', 'Jakob von Liebenstein', '雅各布·冯·利本施泰因', 1504, 1508, AE, MON, 'probable', '1504–1508', '1504—1508年'),
    ('', 'Uriel von Gemmingen', '乌里尔·冯·格明根', 1508, 1514, AE, MON, 'probable', '1508–1514', '1508—1514年'),
    ('', 'Albert of Brandenburg', '勃兰登堡的阿尔布雷希特', 1514, 1545, AE, MON, 'probable', '1514–1545, also archbishop of Magdeburg; the indulgence of 1517', '1514—1545年，兼马格德堡大主教；1517年赎罪券'),
    ('', 'Sebastian von Heusenstamm', '塞巴斯蒂安·冯·霍伊森施塔姆', 1545, 1555, AE, MON, 'probable', '1545–1555', '1545—1555年'),
    ('', 'Daniel Brendel von Homburg', '丹尼尔·布伦德尔·冯·洪堡', 1555, 1582, AE, MON, 'probable', '1555–1582; called the Jesuits to Mainz', '1555—1582年；召耶稣会士入美因茨'),
    ('', 'Wolfgang von Dalberg', '沃尔夫冈·冯·达尔贝格', 1582, 1601, AE, MON, 'probable', 'elected 20 April 1582, d. 5 April 1601', '1582年4月20日当选，1601年4月5日卒'),
    ('', 'Johann Adam von Bicken', '约翰·亚当·冯·比肯', 1601, 1604, AE, MON, 'probable', '1601–1604', '1601—1604年'),
    ('', 'Johann Schweikhard von Kronberg', '约翰·施魏克哈德·冯·克龙贝格', 1604, 1626, AE, MON, 'probable', '1604–1626', '1604—1626年'),
    ('', 'Georg Friedrich von Greiffenklau', '格奥尔格·弗里德里希·冯·格赖芬克劳', 1626, 1629, AE, MON, 'probable', '1626–1629', '1626—1629年'),
    ('', 'Anselm Casimir Wambold von Umstadt', '安塞尔姆·卡西米尔·万博尔德·冯·乌姆施塔特', 1629, 1647, AE, MON, 'probable', '1629–1647 (the Catholic Encyclopedia gives 1645); fled before Gustavus Adolphus (1631)', '1629—1647年（《天主教百科全书》作1645年）；于古斯塔夫·阿道夫前出逃（1631年）'),
    ('', 'Johann Philipp von Schönborn', '约翰·菲利普·冯·申博恩', 1647, 1673, AE, MON, 'probable', '1647–1673', '1647—1673年'),
    ('', 'Lothar Friedrich von Metternich-Burscheid', '洛塔尔·弗里德里希·冯·梅特涅-布尔沙伊德', 1673, 1675, AE, MON, 'probable', '1673–1675', '1673—1675年'),
    ('', 'Damian Hartard von der Leyen', '达米安·哈塔德·冯·德·莱恩', 1675, 1678, AE, MON, 'probable', '1675–1678', '1675—1678年'),
    ('', 'Karl Heinrich von Metternich-Winneburg', '卡尔·海因里希·冯·梅特涅-温讷堡', 1679, 1679, AE, MON, 'probable', 'January–September 1679', '1679年1—9月'),
    ('', 'Anselm Franz von Ingelheim', '安塞尔姆·弗朗茨·冯·英格尔海姆', 1679, 1695, AE, MON, 'probable', '1679 – 30 March 1695; surrendered Mainz to the French (1688)', '1679年—1695年3月30日；向法军交出美因茨（1688年）'),
    ('', 'Lothar Franz von Schönborn', '洛塔尔·弗朗茨·冯·申博恩', 1695, 1729, AE, MON, 'probable', '30 March 1695 – 30 January 1729', '1695年3月30日—1729年1月30日'),
    ('', 'Francis Louis of Palatinate-Neuburg', '普法尔茨-诺伊堡的弗朗茨·路德维希', 1729, 1732, AE, MON, 'probable', '7 April 1729 – 18 April 1732; also elector of Trier to 1729', '1729年4月7日—1732年4月18日；此前兼特里尔选帝侯至1729年'),
    ('', 'Philipp Karl von Eltz-Kempenich', '菲利普·卡尔·冯·埃尔茨-肯佩尼希', 1732, 1743, AE, MON, 'probable', '9 June 1732 – 20 March 1743', '1732年6月9日—1743年3月20日'),
    ('', 'Johann Friedrich Karl von Ostein', '约翰·弗里德里希·卡尔·冯·奥斯坦', 1743, 1763, AE, MON, 'probable', '22 April 1743 – 4 June 1763', '1743年4月22日—1763年6月4日'),
    ('', 'Emmerich Joseph von Breidbach zu Bürresheim', '埃梅里希·约瑟夫·冯·布赖特巴赫-比雷斯海姆', 1763, 1774, AE, MON, 'probable', '5 July 1763 – 11 June 1774', '1763年7月5日—1774年6月11日'),
    ('', 'Friedrich Karl Joseph von Erthal', '弗里德里希·卡尔·约瑟夫·冯·埃尔塔尔', 1774, 1802, AE, MON, 'probable', '18 July 1774 – 4 July 1802 (resigned, d. 25 July 1802)', '1774年7月18日—1802年7月4日（辞职，1802年7月25日卒）'),
    ('', 'Karl Theodor von Dalberg', '卡尔·特奥多尔·冯·达尔贝格', 1802, 1803, AE, MON, 'probable', 'from 4 July 1802 to the secularisation (1803); then prince-primate at Regensburg and Aschaffenburg (recorded i2_t3, S230)', '自1802年7月4日至世俗化（1803年）；其后为驻雷根斯堡与阿沙芬堡之首席亲王（记为i2_t3，S230）')],
    W + ';' + CEM + ';' + RORG, LM)

LC = ('enwiki "Archbishop of Cologne"', '英文维基“科隆大主教”')
RUN(COL, [
    ('', 'William of Gennep', '亨讷普的威廉', 1356, 1362, AE, MON, 'probable', 'archbishop 1349–1362, the first elector of Cologne under the Golden Bull', '1349—1362年为大主教，金玺诏书下首位科隆选帝侯'),
    ('', 'Adolf II of the Mark', '马克的阿道夫二世', 1363, 1363, AE, MON, 'probable', 'elected 1363, resigned within the year to become count of Cleves', '1363年当选，当年辞职改任克莱沃伯爵'),
    ('', 'Engelbert III of the Mark', '马克的恩格尔贝特三世', 1364, 1368, AE, MON, 'probable', '1364 – d. 25 August 1368 (the list gives 1369); Kuno of Falkenstein coadjutor from 1366', '1364年—1368年8月25日卒（列表作1369年）；1366年起法尔肯施泰因的库诺为助理主教'),
    ('', 'Kuno of Falkenstein', '法尔肯施泰因的库诺', 1366, 1371, ADM, REG, 'probable', 'coadjutor and administrator of Cologne 1366–1370/1371, also archbishop of Trier', '1366—1370/1371年为科隆助理主教与管理者，兼特里尔大主教'),
    ('', 'Frederick III of Saarwerden', '萨尔韦登的腓特烈三世', 1370, 1414, AE, MON, 'probable', 'elected 1370 (in possession 1372, the list\'s date), d. 1414', '1370年当选（1372年实际就任，即列表所载年份），1414年卒'),
    ('', 'Dietrich II of Moers', '默尔斯的迪特里希二世', 1414, 1463, AE, MON, 'probable', '1414–1463; lost Soest (Soest Feud, 1444–1449)', '1414—1463年；失去索斯特（索斯特之争，1444—1449年）'),
    ('', 'Ruprecht of the Palatinate', '普法尔茨的鲁普雷希特', 1463, 1480, AE, MON, 'probable', '1463–1480; a prisoner from 1478', '1463—1480年；1478年起被囚'),
    ('', 'Hermann IV of Hesse', '黑森的赫尔曼四世', 1480, 1508, AE, MON, 'probable', 'administrator from 1473, archbishop 1480–1508', '1473年起为管理者，1480—1508年为大主教'),
    ('', 'Philip II of Daun-Oberstein', '道恩-奥伯施泰因的菲利普二世', 1508, 1515, AE, MON, 'probable', '1508–1515', '1508—1515年'),
    ('', 'Hermann V of Wied', '维德的赫尔曼五世', 1515, 1547, AE, MON, 'probable', '1515–1547; suspended 1546 for his reformation, resigned 1547', '1515—1547年；1546年因推行宗教改革被停职，1547年辞职'),
    ('', 'Adolf III of Schauenburg', '绍姆堡的阿道夫三世', 1547, 1556, AE, MON, 'probable', 'coadjutor 1546, archbishop 1547–1556', '1546年为助理主教，1547—1556年为大主教'),
    ('', 'Anton of Schauenburg', '绍姆堡的安东', 1556, 1558, AE, MON, 'probable', '1556–1558', '1556—1558年'),
    ('', 'Gebhard I of Mansfeld', '曼斯费尔德的格布哈特一世', 1558, 1562, AE, MON, 'probable', '1558–1562', '1558—1562年'),
    ('', 'Frederick IV of Wied', '维德的腓特烈四世', 1562, 1567, AE, MON, 'probable', '1562–1567', '1562—1567年'),
    ('', 'Salentin of Isenburg', '伊森堡的萨伦廷', 1567, 1577, AE, MON, 'probable', '1567–1577, resigned to marry', '1567—1577年，为结婚而辞职'),
    ('', 'Gebhard Truchsess von Waldburg', '格布哈特·特鲁克泽斯·冯·瓦尔德堡', 1577, 1583, AE, MON, 'probable', 'elected 1577; converted to Calvinism (1582), deposed by the pope (April 1583)', '1577年当选；改宗加尔文宗（1582年），为教宗所废（1583年4月）'),
    ('', 'Gebhard Truchsess von Waldburg', '格布哈特·特鲁克泽斯·冯·瓦尔德堡', 1583, 1588, AE, RIV, 'probable', 'held part of the electorate with Dutch and Palatine help in the Cologne War until 1588', '科隆战争中借荷兰与普法尔茨之助据有选侯国一部，至1588年'),
    ('', 'Ernest of Bavaria', '巴伐利亚的恩斯特', 1583, 1612, AE, MON, 'probable', 'elected 23 May 1583, d. 1612; the first of five Wittelsbach electors', '1583年5月23日当选，1612年卒；五位维特尔斯巴赫选帝侯之首'),
    ('', 'Ferdinand of Bavaria', '巴伐利亚的斐迪南', 1612, 1650, AE, MON, 'probable', '1612–1650', '1612—1650年'),
    ('', 'Maximilian Henry of Bavaria', '巴伐利亚的马克西米利安·海因里希', 1650, 1688, AE, MON, 'probable', '1650 – d. 3 June 1688', '1650年—1688年6月3日卒'),
    ('', 'Wilhelm Egon von Fürstenberg', '威廉·埃贡·冯·菲尔斯滕贝格', 1688, 1689, AE, RIV, 'disputed', 'postulated by the chapter majority (July 1688), not confirmed by the pope; held Bonn with French troops until 1689', '为圣职团多数所推举（1688年7月），未获教宗批准；借法军据波恩至1689年'),
    ('', 'Joseph Clemens of Bavaria', '巴伐利亚的约瑟夫·克莱门斯', 1688, 1723, AE, MON, 'probable', '19 July 1688 – 12 November 1723; under the imperial ban and in exile 1702–1714', '1688年7月19日—1723年11月12日；1702—1714年遭帝国禁令流亡'),
    ('', 'Clemens August of Bavaria', '巴伐利亚的克莱门斯·奥古斯特', 1723, 1761, AE, MON, 'probable', '12 November 1723 – 6 February 1761', '1723年11月12日—1761年2月6日'),
    ('', 'Maximilian Frederick of Königsegg-Rothenfels', '柯尼希塞格-罗滕费尔斯的马克西米利安·弗里德里希', 1761, 1784, AE, MON, 'probable', '6 April 1761 – 15 April 1784', '1761年4月6日—1784年4月15日'),
    ('', 'Maximilian Francis of Austria', '奥地利的马克西米利安·弗朗茨', 1784, 1801, AE, MON, 'probable', '15 April 1784 – 27 July 1801; fled Bonn (1794); the see then vacant (Anton Viktor elected 1801 but never took office)', '1784年4月15日—1801年7月27日；逃离波恩（1794年）；其后出缺（安东·维克多1801年当选而未就任）')],
    W + ';' + CEC + ';' + RORG, LC)

LT = ('enwiki "Diocese of Trier"', '英文维基“特里尔教区”')
RUN(TRI, [
    ('', 'Bohemond II of Saarbrücken', '萨尔布吕肯的博埃蒙德二世', 1356, 1362, AE, MON, 'probable', 'archbishop 1354–1362, resigned', '1354—1362年为大主教，辞职'),
    ('', 'Kuno II of Falkenstein', '法尔肯施泰因的库诺二世', 1362, 1388, AE, MON, 'probable', '1362 – resigned 1388 (d. 21 May 1388)', '1362年—1388年辞职（1388年5月21日卒）'),
    ('', 'Werner of Falkenstein', '法尔肯施泰因的维尔纳', 1388, 1418, AE, MON, 'probable', '1388 – d. 4 October 1418', '1388年—1418年10月4日卒'),
    ('', 'Otto of Ziegenhain', '齐根海因的奥托', 1418, 1430, AE, MON, 'probable', 'elected 14 October 1418, d. 13 February 1430', '1418年10月14日当选，1430年2月13日卒'),
    ('', 'Raban of Helmstatt', '赫尔姆施塔特的拉班', 1430, 1438, AE, MON, 'probable', 'appointed by Martin V (May 1430), resigned 1438', '1430年5月为马丁五世任命，1438年辞职'),
    ('', 'Ulrich of Manderscheid', '曼德沙伊德的乌尔里希', 1430, 1436, AE, RIV, 'disputed', 'elected by part of the chapter (1430) and fought the papal appointee in the Manderscheid Feud until 1436', '为部分圣职团选出（1430年），于曼德沙伊德之争中对抗教宗任命者至1436年'),
    ('', 'Jakob I of Sierck', '西尔克的雅各布一世', 1439, 1456, AE, MON, 'probable', 'elected 19 May 1439, d. 28 May 1456', '1439年5月19日当选，1456年5月28日卒'),
    ('', 'John II of Baden', '巴登的约翰二世', 1456, 1503, AE, MON, 'probable', 'elected 21 June 1456, d. 9 February 1503', '1456年6月21日当选，1503年2月9日卒'),
    ('', 'Jakob II of Baden', '巴登的雅各布二世', 1503, 1511, AE, MON, 'probable', '9 February 1503 – 27 April 1511', '1503年2月9日—1511年4月27日'),
    ('', 'Richard of Greiffenklau', '格赖芬克劳的理查德', 1511, 1531, AE, MON, 'probable', 'elected 15 May 1511, d. 13 March 1531; defended Trier against Sickingen (1522)', '1511年5月15日当选，1531年3月13日卒；抵御济金根保卫特里尔（1522年）'),
    ('', 'Johann von Metzenhausen', '约翰·冯·梅岑豪森', 1531, 1540, AE, MON, 'probable', '27 March 1531 – 22 July 1540', '1531年3月27日—1540年7月22日'),
    ('', 'Johann Ludwig von Hagen', '约翰·路德维希·冯·哈根', 1540, 1547, AE, MON, 'probable', '9 August 1540 – 23 March 1547', '1540年8月9日—1547年3月23日'),
    ('', 'John of Isenburg', '伊森堡的约翰', 1547, 1556, AE, MON, 'probable', '20 April 1547 – 18 February 1556', '1547年4月20日—1556年2月18日'),
    ('', 'Johann von der Leyen', '约翰·冯·德·莱恩', 1556, 1567, AE, MON, 'probable', '25 April 1556 – 10 February 1567', '1556年4月25日—1567年2月10日'),
    ('', 'Jakob von Eltz', '雅各布·冯·埃尔茨', 1567, 1581, AE, MON, 'probable', '7 April 1567 – 4 June 1581', '1567年4月7日—1581年6月4日'),
    ('', 'Johann von Schönenberg', '约翰·冯·舍嫩贝格', 1581, 1599, AE, MON, 'probable', '31 July 1581 – 1 May 1599; the Trier witch trials', '1581年7月31日—1599年5月1日；特里尔猎巫审判'),
    ('', 'Lothar von Metternich', '洛塔尔·冯·梅特涅', 1599, 1623, AE, MON, 'probable', '7 August 1599 – 17 September 1623', '1599年8月7日—1623年9月17日'),
    ('', 'Philipp Christoph von Sötern', '菲利普·克里斯托夫·冯·泽特恩', 1623, 1652, AE, MON, 'probable', '25 September 1623 – 7 February 1652; a Spanish and imperial prisoner 1635–1645, the chapter governing', '1623年9月25日—1652年2月7日；1635—1645年为西班牙与帝国之囚，由圣职团施政'),
    ('', 'Karl Kaspar von der Leyen', '卡尔·卡斯帕·冯·德·莱恩', 1652, 1676, AE, MON, 'probable', 'coadjutor, succeeded 7 February 1652, d. 1 June 1676', '助理主教，1652年2月7日继任，1676年6月1日卒'),
    ('', 'Johann Hugo von Orsbeck', '约翰·胡戈·冯·奥尔斯贝克', 1676, 1711, AE, MON, 'probable', '1 June 1676 – 6 January 1711', '1676年6月1日—1711年1月6日'),
    ('', 'Charles Joseph of Lorraine', '洛林的卡尔·约瑟夫', 1711, 1715, AE, MON, 'probable', '6 January 1711 – 4 December 1715', '1711年1月6日—1715年12月4日'),
    ('', 'Francis Louis of Palatinate-Neuburg', '普法尔茨-诺伊堡的弗朗茨·路德维希', 1716, 1729, AE, MON, 'probable', '20 February 1716 – 1729, when he moved to Mainz', '1716年2月20日—1729年，是年转任美因茨'),
    ('', 'Franz Georg von Schönborn', '弗朗茨·格奥尔格·冯·申博恩', 1729, 1756, AE, MON, 'probable', '2 May 1729 – 18 January 1756', '1729年5月2日—1756年1月18日'),
    ('', 'Johann Philipp von Walderdorff', '约翰·菲利普·冯·瓦尔德多夫', 1756, 1768, AE, MON, 'probable', '18 January 1756 – 12 January 1768', '1756年1月18日—1768年1月12日'),
    ('', 'Clemens Wenceslaus of Saxony', '萨克森的克莱门斯·文策斯劳斯', 1768, 1802, AE, MON, 'probable', 'elected 10 February 1768; in exile from 1794; resigned the see (29 November 1801 in the list, 25 April 1802 in Rulers.org); vacant to 1803', '1768年2月10日当选；1794年起流亡；辞去主教职（列表作1801年11月29日，Rulers.org作1802年4月25日）；出缺至1803年')],
    W + ';' + KULA + ';' + RORG, LT)

LP = ('enwiki "List of counts palatine of the Rhine"', '英文维基“莱茵行宫伯爵列表”')
RUN(PAL, [
    ('', 'Rupert I', '鲁普雷希特一世', 1356, 1390, EL, MON, 'probable', 'count palatine from 1353, recognised as first elector palatine (January 1356), d. 16 February 1390', '1353年起为行宫伯爵，1356年1月获认为首位普法尔茨选帝侯，1390年2月16日卒', 'Rupert the Red', '红胡子鲁普雷希特'),
    ('', 'Rupert II', '鲁普雷希特二世', 1390, 1398, EL, MON, 'probable', '16 January 1390 – 6 January 1398', '1390年1月16日—1398年1月6日'),
    ('', 'Rupert III', '鲁普雷希特三世', 1398, 1410, EL, MON, 'probable', '6 January 1398 – 18 May 1410; king of the Romans from 1400', '1398年1月6日—1410年5月18日；1400年起为罗马人国王', 'Rupert of Germany', '德意志国王鲁普雷希特'),
    ('', 'Louis III', '路德维希三世', 1410, 1436, EL, MON, 'probable', '18 May 1410 – 30 December 1436; kept the electorate at the partition', '1410年5月18日—1436年12月30日；分治时保有选侯国', 'Louis the Bearded', '大胡子路德维希'),
    ('', 'Louis IV', '路德维希四世', 1436, 1449, EL, MON, 'probable', '30 December 1436 – 13 August 1449', '1436年12月30日—1449年8月13日'),
    ('', 'Otto I of Mosbach', '莫斯巴赫的奥托一世', 1436, 1442, 'title.regent', REG, 'probable', 'regent for Louis IV 1436–1442', '1436—1442年为路德维希四世摄政'),
    ('', 'Frederick I', '腓特烈一世', 1449, 1476, EL, MON, 'probable', 'regent for his nephew, then elector by arrogation (1451), to 12 December 1476', '先为其侄摄政，继以“收养承位”为选帝侯（1451年），至1476年12月12日', 'Frederick the Victorious', '胜利者腓特烈'),
    ('', 'Philip', '菲利普', 1476, 1508, EL, MON, 'probable', '12 December 1476 – 28 February 1508; lost lands in the Landshut War', '1476年12月12日—1508年2月28日；于兰茨胡特战争中失地', 'Philip the Upright', '正直者菲利普'),
    ('', 'Louis V', '路德维希五世', 1508, 1544, EL, MON, 'probable', '28 February 1508 – 16 March 1544', '1508年2月28日—1544年3月16日', 'Louis the Pacific', '和平者路德维希'),
    ('', 'Frederick II', '腓特烈二世', 1544, 1556, EL, MON, 'probable', '16 March 1544 – 26 December 1556', '1544年3月16日—1556年12月26日', 'Frederick the Wise', '智者腓特烈'),
    ('', 'Otto Henry', '奥特海因里希', 1556, 1559, EL, MON, 'probable', '26 December 1556 – 12 February 1559; introduced the Lutheran reformation', '1556年12月26日—1559年2月12日；推行路德宗改革'),
    ('', 'Frederick III', '腓特烈三世', 1559, 1576, EL, MON, 'probable', '12 February 1559 – 26 October 1576, of the Simmern line; the Heidelberg Catechism (1563)', '1559年2月12日—1576年10月26日，西默恩系；海德堡要理问答（1563年）', 'Frederick the Pious', '虔诚者腓特烈'),
    ('', 'Louis VI', '路德维希六世', 1576, 1583, EL, MON, 'probable', '26 October 1576 – 22 October 1583; restored Lutheranism', '1576年10月26日—1583年10月22日；恢复路德宗'),
    ('', 'Frederick IV', '腓特烈四世', 1583, 1610, EL, MON, 'probable', '22 October 1583 – 19 September 1610; founded the Evangelical Union (1608)', '1583年10月22日—1610年9月19日；创立新教联盟（1608年）'),
    ('', 'John Casimir', '约翰·卡西米尔', 1583, 1592, 'title.regent', REG, 'probable', 'regent for Frederick IV 1583–1592, restored Calvinism', '1583—1592年为腓特烈四世摄政，恢复加尔文宗'),
    ('', 'Frederick V', '腓特烈五世', 1610, 1623, EL, MON, 'probable', '19 September 1610 – deprived 23 February 1623; king of Bohemia 1619–1620; d. 1632 in exile', '1610年9月19日—1623年2月23日被褫夺；1619—1620年为波希米亚国王；1632年卒于流亡', 'the Winter King', '冬王'),
    ('', 'Charles I Louis', '卡尔一世·路德维希', 1648, 1680, EL, MON, 'probable', '24 October 1648 – 28 August 1680, restored at Westphalia', '1648年10月24日—1680年8月28日，依威斯特伐利亚和约复位', 'Charles Louis', '卡尔·路德维希'),
    ('', 'Charles II', '卡尔二世', 1680, 1685, EL, MON, 'probable', '28 August 1680 – 26 May 1685, the last of the Simmern line', '1680年8月28日—1685年5月26日，西默恩系末代'),
    ('', 'Philip William', '菲利普·威廉', 1685, 1690, EL, MON, 'probable', '26 May 1685 – 2 September 1690, of the Neuburg line', '1685年5月26日—1690年9月2日，诺伊堡系'),
    ('', 'John William', '约翰·威廉', 1690, 1716, EL, MON, 'probable', '2 September 1690 – 8 June 1716, residing at Düsseldorf', '1690年9月2日—1716年6月8日，驻杜塞尔多夫'),
    ('', 'Charles III Philip', '卡尔三世·菲利普', 1716, 1742, EL, MON, 'probable', '8 June 1716 – 31 December 1742; moved the court to Mannheim (1720)', '1716年6月8日—1742年12月31日；迁宫廷于曼海姆（1720年）'),
    ('', 'Charles Theodore', '卡尔·特奥多尔', 1742, 1777, EL, MON, 'probable', '31 December 1742 – 30 December 1777 as elector palatine, of the Sulzbach line; then elector of Bavaria (P00823)', '1742年12月31日—1777年12月30日为普法尔茨选帝侯，苏尔茨巴赫系；其后为巴伐利亚选帝侯（P00823）')],
    W + ';' + TPAL, LP)

LB = ('enwiki "List of rulers of Bavaria"', '英文维基“巴伐利亚统治者列表”')
RUN(BAV, [
    ('R015807', 'Maximilian I', None, 1623, 1651, EL, MON, 'probable', 'duke from 1597, elector from 25 February 1623, d. 27 September 1651', '1597年起为公爵，1623年2月25日起为选帝侯，1651年9月27日卒'),
    ('R015808', 'Ferdinand Maria', None, 1651, 1679, EL, MON, 'probable', '27 September 1651 – 26 May 1679', '1651年9月27日—1679年5月26日'),
    ('', 'Maria Anna of Austria', '奥地利的玛丽亚·安娜', 1651, 1654, QREG, REG, 'probable', 'regent for her son Ferdinand Maria 1651–1654, with Duke Albert VI', '1651—1654年与阿尔布雷希特六世公爵共为其子斐迪南·玛丽亚摄政'),
    ('R015809', 'Maximilian II Emanuel', None, 1679, 1704, EL, MON, 'probable', '26 May 1679 – 1704 (Ilbersheim); governor of the Spanish Netherlands 1692–1706', '1679年5月26日—1704年（伊尔贝斯海姆）；1692—1706年为西属尼德兰总督'),
    ('R023992', 'Maximilian II Emanuel', None, 1714, 1726, EL, MON, 'probable', 'restored by the Treaty of Baden (1714), d. 26 February 1726', '依巴登条约复位（1714年），1726年2月26日卒'),
    ('R015810', 'Charles Albert', '卡尔·阿尔布雷希特', 1726, 1745, EL, MON, 'probable', '26 February 1726 – 20 January 1745; Holy Roman Emperor as Charles VII from 1742', '1726年2月26日—1745年1月20日；1742年起为神圣罗马皇帝查理七世', 'Charles VII', '查理七世'),
    ('R015811', 'Maximilian III Joseph', None, 1745, 1777, EL, MON, 'probable', '20 January 1745 – 30 December 1777, the last of the Bavarian line', '1745年1月20日—1777年12月30日，巴伐利亚系末代'),
    ('R015812', 'Charles Theodore', '卡尔·特奥多尔', 1777, 1799, EL, MON, 'probable', '30 December 1777 – 16 February 1799; elector palatine from 1742', '1777年12月30日—1799年2月16日；1742年起为普法尔茨选帝侯'),
    ('R015813', 'Maximilian IV Joseph', None, 1799, 1806, EL, MON, 'probable', '16 February 1799 – 1 January 1806; then king as Maximilian I Joseph', '1799年2月16日—1806年1月1日；其后为国王马克西米利安一世·约瑟夫', 'Maximilian I Joseph', '马克西米利安一世·约瑟夫'),
    ('R016821', 'Maximilian I Joseph', None, 1806, 1825, KING, MON, 'probable', 'king from 1 January 1806, d. 13 October 1825', '1806年1月1日起为国王，1825年10月13日卒', 'Maximilian IV Joseph', '马克西米利安四世·约瑟夫'),
    ('R016822', 'Ludwig I', None, 1825, 1848, KING, MON, 'probable', '13 October 1825 – abdicated 20 March 1848', '1825年10月13日—1848年3月20日退位'),
    ('R016823', 'Maximilian II', '马克西米利安二世', 1848, 1864, KING, MON, 'probable', '20 March 1848 – 10 March 1864', '1848年3月20日—1864年3月10日'),
    ('R016824', 'Ludwig II', None, 1864, 1871, KING, MON, 'probable', 'from 10 March 1864 (to 1886; to 1871 here, the end of the polity)', '1864年3月10日起（至1886年；本库止于1871年政权终止）'),
    ('', 'Ludwig von der Pfordten', '路德维希·冯·德·普福尔滕', 1849, 1859, CCM, HOG, 'probable', 'chairman of the Council of Ministers from 22 December 1849 to 1 May 1859 (foreign minister from April 1849)', '1849年12月22日至1859年5月1日为部长会议主席（1849年4月起任外交大臣）'),
    ('', 'Karl von Schrenck von Notzing', '卡尔·冯·施伦克·冯·诺青', 1859, 1864, CCM, HOG, 'probable', '1 May 1859 – 4 October 1864', '1859年5月1日—1864年10月4日'),
    ('', 'Max von Neumayr', '马克斯·冯·诺伊迈尔', 1864, 1864, CCM, HOG, 'probable', '4 October – 4 December 1864', '1864年10月4日—12月4日'),
    ('', 'Ludwig von der Pfordten', '路德维希·冯·德·普福尔滕', 1864, 1866, CCM, HOG, 'probable', '4 December 1864 – 29 December 1866', '1864年12月4日—1866年12月29日'),
    ('', 'Chlodwig zu Hohenlohe-Schillingsfürst', '克洛德维希·楚·霍恩洛厄-希灵斯菲斯特', 1866, 1870, CCM, HOG, 'probable', '31 December 1866 – 7 March 1870', '1866年12月31日—1870年3月7日'),
    ('', 'Otto von Bray-Steinburg', '奥托·冯·布赖-施泰因堡', 1870, 1871, CCM, HOG, 'probable', '8 March 1870 – 25 June 1871', '1870年3月8日—1871年6月25日')],
    W + ';' + TBAV + ';' + HLB, LB)
LEFT = LEG_RIDS - USED
assert not LEFT, sorted(LEFT)

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
for pid in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    lo = s if s is not None else int(sps[0]['start'])
    hi = e if e is not None else (int(sps[-1]['end']) if sps[-1]['end'] else 9999)
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    parts = []
    for x in sps:                                              # clip to each span (a row never crosses a gap)
        a_, b_ = max(lo, int(x['start'])), min(hi, int(x['end']) if x['end'] else 9999)
        if a_ < b_ or (a_ == b_ and lo == hi):
            parts.append((a_, b_))
    best = max(parts, key=lambda q: q[1] - q[0])
    for a_, b_ in parts:
        d.add_attribute(pid, attr, val, role, start=a_, end='' if b_ == 9999 else b_, is_primary=primary if (a_, b_) == best else F, source=src, **kw)
CATH, PROT = 'rel.catholicism', 'rel.protestantism'
for pid, seat, seat_en, seat_zh in [(MAINZ, 'place.mainz', 'Mainz, the cathedral and electoral palace', '美因茨，主教座堂与选侯宫'),
                                    (COL, 'place.bonn', 'Bonn, residence of the electors from the late 13th century (permanent from 1597)', '波恩，13世纪末起为选帝侯驻地（1597年起常驻）'),
                                    (TRI, 'place.trier', 'Trier, the cathedral city', '特里尔，主教座堂所在城市')]:
    A(pid, 'government_type', 'gov.theocracy', '', N_, N_, T, 'Ecclesiastical principality: the archbishop elected by the cathedral chapter, bound by an election capitulation, as elector and prince', '教会诸侯国：大主教由主教座堂圣职团选出，受选举誓约约束，兼为选帝侯与诸侯')
    A(pid, 'religion', CATH, 'official', N_, N_, T, 'Catholicism; Protestant attempts (Hermann of Wied, Gebhard Truchsess at Cologne) defeated', '天主教；新教之尝试（科隆之维德的赫尔曼、格布哈特·特鲁克泽斯）均告失败')
    A(pid, 'language', 'lang.german', 'official', N_, N_, T, 'German of the chancery and the estates', '文书院与等级会议之德语')
    A(pid, 'language', 'lang.latin', 'official', N_, N_, F, 'Latin of the church and the charters', '教会与特许状之拉丁语')
    A(pid, 'ethnic_group', 'eth.german', 'ruling', N_, N_, T, 'Germans; the canons of the cathedral chapter drawn from the nobility and imperial knights', '德意志人；主教座堂圣职团成员出自贵族与帝国骑士')
A(MAINZ, 'capital', 'place.mainz', 'seat', N_, 1797, T, 'Mainz, the cathedral and the electoral palace', '美因茨，主教座堂与选侯宫')
A(MAINZ, 'capital', 'place.aschaffenburg', 'seat', 1797, N_, F, 'Aschaffenburg (Johannisburg), the second residence, the seat after the loss of the left bank', '阿沙芬堡（约翰尼斯堡宫），第二驻地，失去左岸后之驻地')
A(COL, 'capital', 'place.bonn', 'seat', N_, 1794, T, 'Bonn, residence of the electors from the late 13th century (permanent from 1597); Cologne, the cathedral city, was free', '波恩，13世纪末起为选帝侯驻地（1597年起常驻）；主教座堂所在之科隆为自由城市')
A(COL, 'capital', 'place.arnsberg', 'seat', 1794, N_, F, 'Arnsberg in the Duchy of Westphalia, seat of the government after the French conquest', '威斯特伐利亚公国之阿恩斯贝格，法国征服后之政府驻地')
A(TRI, 'capital', 'place.trier', 'seat', N_, 1629, F, 'Trier, the cathedral city, until the residence moved to the Rhine', '特里尔，主教座堂所在城市，至驻地迁往莱茵河畔止')
A(TRI, 'capital', 'place.koblenz', 'seat', 1629, 1794, T, 'Ehrenbreitstein (Philippsburg, 1629) and from 1786 the new palace at Koblenz', '埃伦布赖特施泰因（菲利普斯堡宫，1629年），1786年起为科布伦茨新宫')
# Palatinate
A(PAL, 'government_type', 'gov.mon', '', N_, N_, T, 'Hereditary electorate of the Wittelsbach counts palatine, with the estates of the Upper Palatinate', '维特尔斯巴赫行宫伯爵之世袭选侯国，上普法尔茨设等级会议')
A(PAL, 'religion', CATH, 'official', N_, 1556, T, 'Catholicism until Otto Henry\'s reformation', '天主教，至奥特海因里希之宗教改革止')
A(PAL, 'religion', PROT, 'official', 1556, 1623, F, 'Lutheran (1556–1563, 1576–1583) and Reformed (1563–1576, 1583–1623): the Heidelberg Catechism', '路德宗（1556—1563、1576—1583年）与归正宗（1563—1576、1583—1623年）：海德堡要理问答')
A(PAL, 'religion', PROT, 'official', 1648, 1685, F, 'Reformed under the restored Simmern line', '复位之西默恩系治下之归正宗')
A(PAL, 'religion', CATH, 'official', 1685, N_, F, 'Catholic electors of the Neuburg and Sulzbach lines; the Reformed majority protected by the Religious Declaration (1705)', '诺伊堡系与苏尔茨巴赫系之天主教选帝侯；归正宗多数受宗教宣言（1705年）保护')
A(PAL, 'language', 'lang.german', 'official', N_, N_, T, 'German', '德语')
A(PAL, 'ethnic_group', 'eth.german', 'ruling', N_, N_, T, 'Germans; Huguenot, Walloon and Mennonite settlers after the wars', '德意志人；战后有胡格诺派、瓦隆人与门诺派移民')
A(PAL, 'capital', 'place.heidelberg', 'seat', N_, 1690, T, 'Heidelberg, until the burning of 1689–1693', '海德堡，至1689—1693年被焚止')
A(PAL, 'capital', 'place.dusseldorf', 'seat', 1690, 1720, F, 'Düsseldorf, John William\'s residence', '杜塞尔多夫，约翰·威廉之驻地')
A(PAL, 'capital', 'place.mannheim', 'seat', 1720, N_, F, 'Mannheim, the new palace', '曼海姆，新宫')
# Bavaria
A(BAV, 'government_type', 'gov.mon', '', N_, 1704, T, 'Hereditary electorate; the estates (Landschaft) rarely summoned after 1669', '世袭选侯国；1669年后等级会议鲜有召集')
A(BAV, 'government_type', 'gov.mon', '', 1714, 1818, F, 'Hereditary electorate, from 1806 a kingdom; Montgelas\'s centralised state (1799–1817)', '世袭选侯国，1806年起为王国；蒙特格拉斯之集权国家（1799—1817年）')
A(BAV, 'government_type', 'gov.mon.constitutional', '', 1818, N_, F, 'Constitutional monarchy under the constitution of 26 May 1818 (two-chamber Landtag); a chairman of the Council of Ministers from 1849', '依1818年5月26日宪法之君主立宪国（两院制邦议会）；1849年起设部长会议主席')
A(BAV, 'religion', CATH, 'official', N_, N_, T, 'Catholicism; the Counter-Reformation state of Maximilian I', '天主教；马克西米利安一世之反宗教改革国家')
A(BAV, 'religion', PROT, 'minor', 1803, N_, F, 'Protestants of Franconia and Swabia, about a quarter after 1810; equal rights (1803, 1818)', '弗兰肯与施瓦本之新教徒，1810年后约占四分之一；平等权利（1803、1818年）', cert='disputed')
A(BAV, 'language', 'lang.german', 'official', N_, N_, T, 'German (Bavarian dialects)', '德语（巴伐利亚方言）')
A(BAV, 'language', 'lang.latin', 'official', N_, 1806, F, 'Latin of the church, university and imperial business', '教会、大学与帝国事务之拉丁语')
A(BAV, 'ethnic_group', 'eth.german', 'ruling', N_, N_, T, 'Germans (Bavarians, from 1803 also Franconians and Swabians)', '德意志人（巴伐利亚人，1803年起亦有弗兰肯人与施瓦本人）')
A(BAV, 'capital', 'place.munich', 'seat', N_, N_, T, 'Munich, the Residenz', '慕尼黑，王宫')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def MS(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, aen + ' ' + pen, azh + pzh)
GA = lambda name, yrs, a: (f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².', f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。')
def G(a, ay, name, yrs, p, py, pm, pc, pen, pzh, aen='', azh='', psrc=W):
    e_, z_ = GA(name, yrs, a)
    return MS(a, ay, 'gis', CLIO, 'probable', e_ + (' ' + aen if aen else ''), z_ + azh, p, py, pm, psrc, pc, pen, pzh)
def E(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return MS(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh)
EST = lambda yr, v, b_en, b_zh: (f'Population: estimate for {yr}, about {v} million ({b_en}).', f'人口：{yr}年估计，约{v}百万（{b_zh}）。')
AE_ = lambda yr, v, b_en, b_zh: (float(v), yr, f'Area: estimate for {yr}, about {v} thousand km² ({b_en}).', f'面积：{yr}年估计，约{v}千平方公里（{b_zh}）。')
MEAS = {
    MAINZ: [E(*AE_(1400, '7.2', 'the Hochstift around Mainz and Aschaffenburg with the Eichsfeld and Erfurt; no Cliopatria polygon', '美因茨与阿沙芬堡周围之主教领地，含艾希斯费尔德与埃尔福特；Cliopatria无多边形'), 0.2, 1400, *EST(1400, '0.2', 'rough order of magnitude', '粗略量级')),
            E(*AE_(1500, '7.5', 'as before, with the gains of 1462', '同前，含1462年所得'), 0.25, 1500, *EST(1500, '0.25', 'rough order of magnitude', '粗略量级')),
            E(*AE_(1600, '8.1', 'with the recovered Eichsfeld and Bergstrasse', '含收复之艾希斯费尔德与贝格施特拉瑟'), 0.3, 1600, *EST(1600, '0.3', 'before the Thirty Years\' War', '三十年战争前')),
            MS(8.3, 1780, 'published', W, 'probable', 'Area: about 3,200 square miles (8.3 thousand km²) at the end of the Empire (enwiki "List of bishops and archbishops of Mainz").', '面积：帝国末期约3,200平方英里（8.3千平方公里）（英文维基“美因茨主教与大主教列表”）。',
               0.336, 1760, 'published', W, 'probable', 'Population: 336,000 in 1760 (enwiki infobox).', '人口：1760年33.6万（英文维基信息框）。'),
            E(*AE_(1800, '5.3', 'the right bank only after the loss of the left bank (1797)', '失去左岸（1797年）后仅余右岸'), 0.2, 1800, *EST(1800, '0.2', 'the right-bank lands', '右岸诸地'))],
    COL: [E(*AE_(1400, '7', 'the Rhenish Erzstift with the Duchy of Westphalia and the Vest; no Cliopatria polygon', '莱茵主教领地含威斯特伐利亚公国与雷克林豪森区；Cliopatria无多边形'), 0.2, 1400, *EST(1400, '0.2', 'rough order of magnitude', '粗略量级')),
          E(*AE_(1550, '7', 'as before; the city of Cologne free from 1475', '同前；科隆城1475年起自由'), 0.25, 1550, *EST(1550, '0.25', 'rough order of magnitude', '粗略量级')),
          E(*AE_(1650, '7', 'as before', '同前'), 0.185, 1650, *EST(1650, '0.185', 'after the Cologne War and the Thirty Years\' War', '科隆战争与三十年战争之后')),
          E(*AE_(1750, '7', 'as before', '同前'), 0.3, 1750, *EST(1750, '0.3', 'rough order of magnitude', '粗略量级')),
          E(*AE_(1800, '4.5', 'the Duchy of Westphalia and the Vest Recklinghausen', '威斯特伐利亚公国与雷克林豪森区'), 0.15, 1800, *EST(1800, '0.15', 'the right-bank lands', '右岸诸地'))],
    TRI: [G(17.0, 1400, 'Electorate of Trier', '1363–1421', 0.215, 1400, 'estimate', 'disputed', *EST(1400, '0.215', 'rough order of magnitude', '粗略量级')),
          G(17.0, 1500, 'Electorate of Trier', '1459–1555', 0.25, 1500, 'estimate', 'disputed', *EST(1500, '0.25', 'rough order of magnitude', '粗略量级')),
          G(17.1, 1615, 'Electorate of Trier', '1612–1618', 0.25, 1615, 'estimate', 'disputed', *EST(1615, '0.25', 'before the Thirty Years\' War', '三十年战争前')),
          MS(17.1, 1700, 'derived', CLIO, 'disputed', 'Area: derived, Cliopatria\'s last "Electorate of Trier" polygon (1612–1618, 17.1 thousand km²) assumed unchanged; Cliopatria draws none after 1618.', '面积：推算，假定Cliopatria最后之“Electorate of Trier”多边形（1612—1618年，17.1千平方公里）不变；1618年后Cliopatria无图。',
             0.25, 1750, 'estimate', W, 'disputed', *EST(1750, '0.25', 'rough order of magnitude', '粗略量级')),
          E(*AE_(1800, '2.1', 'the right-bank remainder around Ehrenbreitstein and Montabaur', '埃伦布赖特施泰因与蒙塔鲍尔周围之右岸余土'), 0.05, 1800, *EST(1800, '0.05', 'the right-bank remainder', '右岸余土'))],
    PAL: [E(*AE_(1400, '15', 'the Lower Palatinate on the Rhine and the Upper Palatinate; no Cliopatria polygon', '莱茵河畔之下普法尔茨与上普法尔茨；Cliopatria无多边形'), 0.4, 1400, *EST(1400, '0.4', 'rough order of magnitude', '粗略量级')),
          E(*AE_(1500, '14', 'the electoral share after the partition of 1410, less the losses of the Landshut War (1505)', '1410年分治后选侯所得部分，减兰茨胡特战争（1505年）之损失'), 0.5, 1500, *EST(1500, '0.5', 'rough order of magnitude', '粗略量级')),
          E(*AE_(1600, '15.5', 'both Palatinates before the Thirty Years\' War', '三十年战争前之上下普法尔茨'), 0.6, 1600, *EST(1600, '0.6', 'before the Thirty Years\' War', '三十年战争前')),
          E(*AE_(1660, '8.2', 'the Lower Palatinate only; the Upper Palatinate stayed Bavarian', '仅下普法尔茨；上普法尔茨留属巴伐利亚'), 0.15, 1660, *EST(1660, '0.15', 'after the war losses', '战争损失之后')),
          E(*AE_(1700, '8.2', 'as before', '同前'), 0.25, 1700, *EST(1700, '0.25', 'after the Nine Years\' War', '九年战争之后')),
          E(*AE_(1760, '8.2', 'as before (Jülich and Berg were the elector\'s separate duchies)', '同前（于利希与贝格为选帝侯另领之公国）'), 0.3, 1760, *EST(1760, '0.3', 'rough order of magnitude', '粗略量级'))],
    BAV: [G(46.4, 1630, 'Duchy of Bavaria', '1626–1631', 1.0, 1630, 'estimate', 'disputed', *EST(1630, '1.0', 'Bavaria with the Upper Palatinate during the war; rough order of magnitude', '战时含上普法尔茨之巴伐利亚；粗略量级')),
          G(46.4, 1680, 'Duchy of Bavaria', '1636–1701', 1.0, 1680, 'estimate', 'disputed', *EST(1680, '1.0', 'recovering after the war', '战后恢复')),
          G(46.4, 1730, 'Duchy of Bavaria', '1706–1740', 1.1, 1730, 'estimate', 'disputed', *EST(1730, '1.1', 'rough order of magnitude', '粗略量级')),
          G(46.4, 1760, 'Duchy of Bavaria', '1752–1777', 1.2, 1771, 'estimate', 'disputed', *EST(1771, '1.2', 'the year of the first Bavarian census; rough order of magnitude', '巴伐利亚首次人口调查之年；粗略量级')),
          MS(70.6, 1785, 'derived', CLIO, 'disputed', 'Area: derived, Cliopatria\'s "Duchy of Bavaria" 1780–1790 (55.6 thousand km², Bavaria with the Upper Palatinate) and an estimate of 15 thousand km² for the Rhenish lands of the Palatine line, which Cliopatria does not draw: 70.6 thousand km².',
             '面积：推算，Cliopatria 1780—1790年“Duchy of Bavaria”（55.6千平方公里，巴伐利亚含上普法尔茨）加普法尔茨系莱茵诸地估计15千平方公里（Cliopatria未绘）：70.6千平方公里。',
             2.0, 1790, 'estimate', W, 'disputed', *EST(1790, '2.0', 'Bavaria with the Palatinate and Jülich-Berg; rough order of magnitude', '巴伐利亚含普法尔茨与于利希-贝格；粗略量级')),
          G(90.3, 1808, 'Kingdom of Bavaria', '1807–1808', 3.2, 1808, 'estimate', 'disputed', *EST(1808, '3.2', 'the enlarged kingdom with Tyrol; rough order of magnitude', '含蒂罗尔之扩大王国；粗略量级')),
          G(76.6, 1840, 'Kingdom of Bavaria', '1840–1848', 4.37, 1840, 'census', 'disputed', 'Population: census of 1840, about 4.37 million.', '人口：1840年普查，约437万。'),
          G(76.6, 1860, 'Kingdom of Bavaria', '1853–1863', 4.824, 1867, 'census', 'probable', 'Population: census of 3 December 1867, 4.824 million (Statistisches Jahrbuch für das Deutsche Reich, 1882).', '人口：1867年12月3日普查，482.4万（《德意志帝国统计年鉴》，1882年）。', psrc=STJB)]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 7. events (§4a): phase boundaries explained (V35); existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def mark(eid, pid, marks, role='party'):
    rows = [x for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid]
    if rows:
        for x in rows:
            if x['marks'] != marks:
                d._note('set_event_link', f'{eid};{pid}', f'marks {x["marks"] or "∅"} -> {marks}', W); x['marks'] = marks; d._touch('event_polities')
    else:
        d.link_event(eid, pid, role, marks, source=W)
PH_ = 'phase'
for pid in NEW:
    mark('E04120', pid, 'start')                                # Golden Bull of 1356
for pid in (MAINZ, COL, TRI, PAL, BAV):
    mark('E04047', pid, '')                                     # Thirty Years' War
mark('E04049', MAINZ, PH_); mark('E04049', TRI, PH_); mark('E04049', BAV, PH_); mark('E04049', PAL, 'start'); mark('E04049', COL, '')
mark('E04124', MAINZ, PH_)                                      # Peace of Augsburg
mark('E04126', PAL, '')                                        # White Mountain
mark('E04127', BAV, PH_)                                        # War of the Austrian Succession (1740–1748) marks 1745 with Füssen below
EVS = [
    ('Mainz Diocesan Feud', '美因茨教区之争', 'evt.war', 1461, 1463, [(MAINZ, 'party', PH_), (PAL, 'party', '')],
     'Pius II deposed Archbishop Diether of Isenburg and appointed Adolf of Nassau (1461); Diether, allied with Frederick the Victorious of the Palatinate, fought on until Adolf stormed Mainz (28 October 1462) and took away its freedom; peace of Zeilsheim (1463).',
     '庇护二世废黜大主教伊森堡的迪特尔并任命拿骚的阿道夫（1461年）；迪特尔与普法尔茨之胜利者腓特烈结盟继续作战，至阿道夫攻取美因茨（1462年10月28日）并剥夺其自由；蔡尔斯海姆和约（1463年）。', {'source': W + ';' + CEM}),
    ('Siege of Neuss (1474–1475)', '诺伊斯之围（1474—1475年）', 'evt.siege', 1474, 1475, [(COL, 'party', PH_)],
     'Charles the Bold besieged Neuss for the deposed Archbishop Ruprecht; the town held out with the Hessian administrator Hermann until the imperial army relieved it (1475), and Frederick III confirmed Cologne as a free imperial city.',
     '大胆查理为被废之大主教鲁普雷希特围攻诺伊斯；该城与黑森管理者赫尔曼坚守，至帝国军队解围（1475年），腓特烈三世确认科隆为帝国自由城市。'),
    ('Cologne War', '科隆战争', 'evt.war', 1583, 1588, [(COL, 'party', PH_)],
     'Archbishop Gebhard Truchsess von Waldburg converted to Calvinism and married; deposed (1583), he fought Ernest of Bavaria, the chapter\'s new elector, with Dutch and Palatine help until 1588.',
     '大主教格布哈特·特鲁克泽斯·冯·瓦尔德堡改宗加尔文宗并结婚；被废后（1583年），借荷兰与普法尔茨之助与圣职团新选之巴伐利亚的恩斯特作战至1588年。', {'source': W + ';' + CEC}),
    ('Nine Years\' War', '九年战争', 'evt.war', 1688, 1697, [(PAL, 'party', ''), (COL, 'party', PH_), (MAINZ, 'affected', ''), (TRI, 'affected', ''), (BAV, 'party', ''), (HRE, 'party', '')],
     'Louis XIV invaded the Rhineland over the Palatine succession and the Cologne election (1688); French troops burned Heidelberg, Mannheim and Speyer (1689) before the Peace of Ryswick (1697).',
     '路易十四因普法尔茨继承与科隆选举而入侵莱茵兰（1688年）；法军焚毁海德堡、曼海姆与施派尔（1689年），至里斯维克和约（1697年）。'),
    ('Partition of the Palatinate (1410)', '普法尔茨分治（1410年）', 'evt.partition', 1410, 1410, [(PAL, 'party', PH_)],
     'On the death of King Rupert (18 May 1410) his sons divided the Palatinate: Louis III kept the electorate with Heidelberg, Stephen received Simmern-Zweibrücken, John Neumarkt and Otto Mosbach.',
     '鲁普雷希特国王去世（1410年5月18日）后，其诸子分治普法尔茨：路德维希三世保有选侯国与海德堡，斯特凡得西默恩—茨魏布吕肯，约翰得诺伊马克特，奥托得莫斯巴赫。', {'source': W + ';' + TPAL}),
    ('Transfer of the Palatine electorate to Bavaria', '普法尔茨选侯位转予巴伐利亚', 'evt.succession', 1623, 1623, [(PAL, 'party', 'end'), (BAV, 'party', 'start')],
     'At the Diet of Regensburg Ferdinand II invested Duke Maximilian I of Bavaria with the electoral dignity taken from the outlawed Frederick V (25 February 1623); the Upper Palatinate followed (1628).',
     '雷根斯堡帝国议会上斐迪南二世以自遭褫夺之腓特烈五世处所取之选侯资格授予巴伐利亚公爵马克西米利安一世（1623年2月25日）；上普法尔茨随之（1628年）。'),
    ('Union of the Palatinate and Bavaria (1777)', '普法尔茨与巴伐利亚之合并（1777年）', 'evt.succession', 1777, 1777, [(PAL, 'party', 'end'), (BAV, 'party', PH_)],
     'On the death of Maximilian III Joseph (30 December 1777) Elector Palatine Charles Theodore inherited Bavaria under the Wittelsbach house treaties; the two electorates were united and the Palatine vote of 1648 lapsed.',
     '马克西米利安三世·约瑟夫去世（1777年12月30日）后，普法尔茨选帝侯卡尔·特奥多尔依维特尔斯巴赫家族条约继承巴伐利亚；两选侯国合一，1648年之普法尔茨选侯票失效。'),
    ('War of the Bavarian Succession', '巴伐利亚王位继承战争', 'evt.war', 1778, 1779, [(BAV, 'affected', ''), (AUS, 'party', ''), (PRU, 'party', ''), (SAX, 'party', '')],
     'Joseph II occupied Lower Bavaria under an agreement with Charles Theodore; Prussia and Saxony intervened in a war of manoeuvre until the Peace of Teschen (1779), which left Austria only the Innviertel.',
     '约瑟夫二世依与卡尔·特奥多尔之协议占领下巴伐利亚；普鲁士与萨克森以机动战干预，至特申和约（1779年），奥地利仅得因河区。'),
    ('Battle of Blenheim', '布伦海姆战役', 'evt.battle', 1704, 1704, [(BAV, 'party', 'end'), (AUS, 'party', '')],
     'Marlborough and Prince Eugene defeated the French and Bavarian army at Blindheim (13 August 1704); Bavaria passed to Austrian administration by the Treaty of Ilbersheim (7 November 1704).',
     '马尔伯勒与欧根亲王于布林德海姆击败法国与巴伐利亚联军（1704年8月13日）；依伊尔贝斯海姆条约（1704年11月7日）巴伐利亚交奥地利管理。'),
    ('Treaty of Baden (1714)', '巴登条约（1714年）', 'evt.treaty', 1714, 1714, [(BAV, 'party', 'start'), (COL, 'party', ''), (AUS, 'party', '')],
     'The peace between the Empire and France (7 September 1714) restored Max Emanuel of Bavaria and Joseph Clemens of Cologne to their electorates.', '帝国与法国之和约（1714年9月7日）使巴伐利亚的马克西米利安·埃马努埃尔与科隆的约瑟夫·克莱门斯复归其选侯国。'),
    ('Peace of Füssen', '菲森和约', 'evt.treaty', 1745, 1745, [(BAV, 'party', PH_), (AUS, 'party', '')],
     'Maximilian III Joseph renounced his father\'s claims to the Habsburg inheritance and promised his vote to Francis Stephen; Austria evacuated Bavaria (22 April 1745).', '马克西米利安三世·约瑟夫放弃其父对哈布斯堡遗产之主张，并承诺投票支持弗朗茨·斯特凡；奥地利撤出巴伐利亚（1745年4月22日）。'),
    ('French capture of Mainz (1792)', '法军攻取美因茨（1792年）', 'evt.invasion', 1792, 1793, [(MAINZ, 'party', PH_)],
     'Custine\'s army took Mainz without a fight (21 October 1792); the Rhenish-German National Convention proclaimed the Republic of Mainz (March 1793, recorded i3, S230) before the Prussian siege retook the city (July 1793).',
     '屈斯蒂纳之军不战而取美因茨（1792年10月21日）；莱茵—德意志国民公会宣布成立美因茨共和国（1793年3月，记为i3，S230），后普鲁士围城收复该城（1793年7月）。'),
    ('French conquest of the Rhineland (1794)', '法国征服莱茵兰（1794年）', 'evt.invasion', 1794, 1794, [(COL, 'party', PH_), (TRI, 'party', PH_), (MAINZ, 'affected', ''), (FR1, 'party', '')],
     'After Fleurus the French armies took Trier (9 August), Cologne and Bonn (October) and Koblenz (23 October 1794); the electors fled across the Rhine and France annexed the left bank at Lunéville (1801).',
     '弗勒吕斯战役后法军取特里尔（8月9日）、科隆与波恩（10月）及科布伦茨（1794年10月23日）；诸选帝侯逃过莱茵河，法国依吕内维尔和约吞并左岸（1801年）。'),
    ('German mediatisation (1803)', '德意志诸侯陪臣化（1803年）', 'evt.annexation', 1803, 1803, [(MAINZ, 'party', 'end'), (COL, 'party', 'end'), (TRI, 'party', 'end'), (BAV, 'party', ''), (HRE, 'party', '')],
     'The Imperial Recess (Reichsdeputationshauptschluss, 25 February 1803; ratified 27 April) secularised the ecclesiastical states and most free cities to compensate the princes who had lost land on the left bank of the Rhine.',
     '帝国代表团会议决议（1803年2月25日；4月27日批准）将教会诸邦与多数自由城市世俗化，以补偿在莱茵河左岸失地之诸侯。'),
    ('Bavarian Constitution of 1818', '1818年巴伐利亚宪法', 'evt.constitution', 1818, 1818, [(BAV, 'party', PH_)],
     'Maximilian I Joseph granted a constitution (26 May 1818) with a two-chamber Landtag, equality before the law and freedom of conscience.', '马克西米利安一世·约瑟夫颁布宪法（1818年5月26日），设两院制邦议会，规定法律面前平等与信仰自由。'),
    ('Revolution of 1848 in Bavaria', '1848年巴伐利亚革命', 'evt.revolution', 1848, 1849, [(BAV, 'party', PH_)],
     'Unrest over the Lola Montez affair and the March demands led Ludwig I to abdicate (20 March 1848); his son Maximilian II appointed liberal ministers, then turned to Pfordten (1849).', '劳拉·蒙特斯事件与三月要求引发动荡，路德维希一世退位（1848年3月20日）；其子马克西米利安二世任用自由派大臣，后转用普福尔滕（1849年）。'),
    ('Austro-Prussian War', '普奥战争', 'evt.war', 1866, 1866, [(BAV, 'party', ''), (AUS, 'party', ''), (PRU, 'party', ''), (SAX, 'party', ''), (HAN, 'party', '')],
     'Prussia defeated Austria and its German allies, among them Bavaria, Saxony and Hanover (June–August 1866); the Peace of Prague dissolved the German Confederation and Bavaria signed a secret alliance with Prussia.',
     '普鲁士击败奥地利及其德意志盟邦，其中有巴伐利亚、萨克森与汉诺威（1866年6—8月）；布拉格和约解散德意志邦联，巴伐利亚与普鲁士签订秘密同盟。'),
    ('Proclamation of the German Empire', '德意志帝国宣告成立', 'evt.unification', 1871, 1871, [(BAV, 'party', 'end'), (GEMP, 'party', '')],
     'The south German states joined the North German Confederation by the November treaties (1870); William I was proclaimed German Emperor at Versailles (18 January 1871) and the imperial constitution took effect (16 April 1871).',
     '南德诸邦依十一月条约（1870年）加入北德意志邦联；威廉一世于凡尔赛被宣布为德意志皇帝（1871年1月18日），帝国宪法生效（1871年4月16日）。')]
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    links = [(p, r or 'affected', m) for p, r, m in links]
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)

# ------------------------------------------------------------------ 8. relations
for pid, s, e in [(MAINZ, 1356, 1803), (COL, 1356, 1803), (TRI, 1356, 1803), (PAL, 1356, 1623), (PAL, 1648, 1777)]:
    d.add_relation(pid, HRE, 'member_of', start=s, end=e, certainty='certain', source=W, note_en='Elector', note_zh='选帝侯')
d.add_relation(PAL, BAV, 'merged_into', start=1777, certainty='certain', source=W + ';' + TPAL,
               note_en='Charles Theodore inherited Bavaria; the two electorates united and the Palatine vote lapsed', note_zh='卡尔·特奥多尔继承巴伐利亚；两选侯国合一，普法尔茨选侯票失效')

# ------------------------------------------------------------------ 9. records (exclusions.csv)
XR = []
def X(**kw):
    XR.append(d.add_exclusion(region_id=CE, **kw))
X(name_en='Princes of the Empire without an electoral vote (margraviates, duchies and landgraviates)', name_zh='无选侯票之帝国诸侯（边区、公国与伯爵领）', start=1156, end=1806,
  start_precision='circa', end_precision='exact', outcome='filter', related_polity_id=HRE, source=W,
  reason_en='S230 C047 (R1 a, standards v1.54): Ascanian Brandenburg before 1356, Wittelsbach Bavaria before 1623, Wettin Meissen and Thuringia, Brunswick-Lüneburg before 1692, Hesse, Württemberg, Baden and Hesse-Kassel before 1803, Mecklenburg, Holstein, and Austria, Styria, Carinthia and Tyrol before 1453 held no electoral vote or royal title and no other princes of the Empire as dependants: cut by the HRE filter; their later electorates and states count from the dignity (nominal starts in the spans). Cliopatria "Duchy of Styria", "House of Wittelsbach", "House of Habsburg", "House of Ascania", "House of Hohenstaufen" and "Margraviate of Brandenburg" before 1356.',
  reason_zh='S230 C047（R1 a，标准v1.54）：1356年前之阿斯坎尼亚勃兰登堡、1623年前之维特尔斯巴赫巴伐利亚、韦廷之迈森与图林根、1692年前之不伦瑞克—吕讷堡、1803年前之黑森、符腾堡、巴登与黑森—卡塞尔、梅克伦堡、荷尔斯泰因及1453年前之奥地利、施泰尔马克、克恩滕与蒂罗尔，皆无选侯票或王号，亦不以其他帝国诸侯为附庸：为神圣罗马帝国筛选所排除；其后之选侯国与诸邦自获该资格起算（名义起始见各时段）。')
X(name_en='Free imperial cities', name_zh='帝国自由城市', start=1236, end=1806, start_precision='circa', end_precision='exact', outcome='filter', related_polity_id=HRE, source=W,
  reason_en='S230 C052 (R1 a): Lübeck, Hamburg, Bremen, Cologne, Nuremberg, Augsburg, Frankfurt, Ulm, Regensburg and the other members of the Imperial Diet\'s college of cities held no electoral vote and no princes of the Empire as dependants: cut by the HRE filter under both R1 options. The Hanseatic League is recorded separately (D3).',
  reason_zh='S230 C052（R1 a）：吕贝克、汉堡、不来梅、科隆、纽伦堡、奥格斯堡、法兰克福、乌尔姆、雷根斯堡及帝国议会城市团其余成员无选侯票，亦不以帝国诸侯为附庸：R1两选项下皆为神圣罗马帝国筛选所排除。汉萨同盟另行记录（D3）。')
X(name_en='Holy Roman Empire minor states (Cliopatria layer)', name_zh='神圣罗马帝国小邦（Cliopatria图层）', start=1260, end=1806, start_precision='exact', end_precision='exact', outcome='filter', related_polity_id=HRE, source=CLIO,
  reason_en='S230 C054 (R1 a): Cliopatria draws the minor estates of the Empire as one layer ("Holy Roman Empire Minor States", 1260–1806); its units are cut by the HRE filter with the group rows above (crosswalked to the HRE, contains).',
  reason_zh='S230 C054（R1 a）：Cliopatria将帝国小邦绘为单一图层（“Holy Roman Empire Minor States”，1260—1806年）；其单位与上列组别一并为神圣罗马帝国筛选所排除（对照表中为神圣罗马帝国所包含）。')
X(name_en='Hanseatic League', name_zh='汉萨同盟', start=1356, end=1669, start_precision='circa', end_precision='exact', outcome='non_polity', related_polity_id=HRE, source=W,
  reason_en='Tested (S230 C063; D3 a) under I5 v1.12 step 1: the Diet of the Hanse towns (Hansetag, first general Diet 1356, last 1669) waged the war against Valdemar IV through the Confederation of Cologne (1367) and made the Peace of Stralsund (1370) and the Treaty of Utrecht (1474), but it met irregularly, had no standing executive, treasury, army or fixed membership (up to about 200 towns), and its towns remained subjects of their lords or imperial cities; outsiders dealt with Lübeck and the Kontore. A league of towns and merchants, not a confederation with standing common institutions. Under D3 b it is a polity c. 1356–1669.',
  reason_zh='依I5 v1.12第1步检验（S230 C063；D3 a）：汉萨城市大会（首届全体大会1356年，末届1669年）经科隆联盟（1367年）对瓦尔德马四世作战，并订立施特拉尔松德和约（1370年）与乌得勒支条约（1474年），但会期不定，无常设执行机构、财库、军队或固定成员（多至约200城），其城市仍为各领主之臣属或帝国城市；外方与吕贝克及各商站交涉。为城市与商人之同盟，而非具常设共同机构之邦联。若取D3 b则为约1356—1669年之政权。')
X(name_en='Duchy of Schleswig (the Abel line and the Holstein counts)', name_zh='石勒苏益格公国（阿贝尔系与荷尔斯泰因伯爵）', start=1232, end=1460, start_precision='exact', end_precision='exact', outcome='i5_v3', related_polity_id=DEN, source=W,
  reason_en='Tested (S230 C051; D5 a): the duchy was a Danish fief held by the line of King Abel (1232–1375), whose wars with the kings (1250s–1320s, Duke Valdemar briefly king as Valdemar III, 1326–1330) were contests over the fief and the Danish crown within the realm, and from 1386 by the Schauenburg counts of Holstein as a hereditary fief (the war with Eric of Pomerania, 1410–1435, was fought over the fief); the dukes did homage and had no foreign policy apart from the realm\'s. Under D5 b the Abel-line duchy is a polity 1232–1375.',
  reason_zh='经检验（S230 C051；D5 a）：该公国为丹麦封地，由阿贝尔国王一系据有（1232—1375年），其与诸王之战（1250年代—1320年代，瓦尔德马公爵一度为国王瓦尔德马三世，1326—1330年）乃王国内部对封地与丹麦王位之争；1386年起由绍恩堡家族之荷尔斯泰因伯爵作为世袭封地据有（与波美拉尼亚的埃里克之战，1410—1435年，亦为封地之争）；诸公行臣服礼，除王国外交外别无对外政策。若取D5 b则阿贝尔系公国为1232—1375年之政权。')
X(name_en='Holstein-Gottorp\'s sovereign share of Schleswig', name_zh='荷尔斯泰因—戈托普在石勒苏益格之主权部分', start=1658, end=1713, start_precision='exact', end_precision='exact', outcome='i5_v3', related_polity_id=DEN, source=W,
  reason_en='Tested (S230 C083; D4 a): the treaties of Roskilde (1658) and Copenhagen (1660) freed the Gottorp dukes\' scattered shares of Schleswig from Danish fealty, but the duchies stayed under a common government with the king (the joint rule over the nobility and the Landtag), Holstein, the larger part with Kiel, remained an imperial fief (HRE filter), and the dukes acted as Sweden\'s clients; Denmark dispossessed them in 1675–1679, 1684–1689 and from 1713 (Frederiksborg, 1720). Under D4 b Holstein-Gottorp is a polity 1658–1713 with gaps 1675–1679 and 1684–1689.',
  reason_zh='经检验（S230 C083；D4 a）：罗斯基勒条约（1658年）与哥本哈根条约（1660年）解除戈托普诸公在石勒苏益格之分散领地对丹麦之臣属，但两公国仍与国王共同治理（共管贵族与等级议会），较大之荷尔斯泰因部分（含基尔）仍为帝国封地（神圣罗马帝国筛选），诸公实为瑞典之附庸；丹麦于1675—1679、1684—1689年及1713年起剥夺其领地（腓特烈堡和约，1720年）。若取D4 b则荷尔斯泰因—戈托普为1658—1713年之政权，1675—1679与1684—1689年为中断。')
assert XR == ['X0938', 'X0939', 'X0940', 'X0941', 'X0942', 'X0943'], XR

# ------------------------------------------------------------------ 10. administrations (W10)
for kw in [
        dict(name_en='Austrian administration of Bavaria (1704–1714)', name_zh='奥地利管理巴伐利亚（1704—1714年）', type='military_occupation', start=1704, end=1714, admin_polity_ids=AUS, native_polity_id=BAV,
             present_day_codes='DEU', note_en='The imperial administration set up by the Treaty of Ilbersheim after Blenheim (7 November 1704), which crushed the peasant rising of 1705 (Sendling Christmas); Max Emanuel restored by the Treaty of Baden (1714).',
             note_zh='布伦海姆战役后依伊尔贝斯海姆条约（1704年11月7日）设立之帝国管理当局，镇压1705年农民起义（森德林血腥圣诞）；巴登条约（1714年）使马克西米利安·埃马努埃尔复位。'),
        dict(name_en='Occupation of the Palatinate (1621–1649)', name_zh='普法尔茨被占领（1621—1649年）', type='military_occupation', start=1621, end=1649, admin_polity_ids=BAV, native_polity_id=PAL,
             present_day_codes='DEU', note_en='Spanish troops held the Palatinate west of the Rhine and Bavarian troops the Upper Palatinate and Heidelberg (1622); the Upper Palatinate was annexed to Bavaria (1628); Swedish and French armies fought over the Rhine lands until the Westphalian settlement was carried out (1649).',
             note_zh='西班牙军队据莱茵河以西之普法尔茨，巴伐利亚军队据上普法尔茨与海德堡（1622年）；上普法尔茨并入巴伐利亚（1628年）；瑞典与法国军队争夺莱茵诸地，至威斯特伐利亚和约之执行（1649年）。'),
        dict(name_en='French-occupied Rhineland (1794–1814)', name_zh='法国占领之莱茵兰（1794—1814年）', type='military_occupation', start=1794, end=1814, admin_polity_ids=FR1 + ';' + FRE,
             present_day_codes='DEU', note_en='The left bank of the Rhine taken from the electorates of Mainz, Cologne and Trier, the Palatinate and the lesser estates, under military rule, then annexed (Lunéville, 1801) as the departments of Roer, Rhin-et-Moselle, Sarre and Mont-Tonnerre until the Allied advance of 1814.',
             note_zh='莱茵河左岸取自美因茨、科隆与特里尔诸选侯国、普法尔茨及小邦，先由军政管理，后被吞并（吕内维尔和约，1801年）为鲁尔、莱茵—摩泽尔、萨尔与雷山诸省，至1814年盟军推进止。')]:
    d.add_administration(certainty='probable', source=W, **kw)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-19)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(TRI, 'Electorate of Trier', 'same', 'Q1794352', 'Snapshots 1333–1618 (16.1 to 17.1 thousand km²); none after 1618; our span from 1356 (the Golden Bull)', '快照1333—1618年（16.1至17.1千平方公里）；1618年后无；本库自1356年（金玺诏书）')
CW(BAV, 'Duchy of Bavaria', 'same', 'Q47261', 'Snapshots 1260–1805 (26.0 to 97.2 thousand km²); ours from 1623 (the electoral dignity; nominal start 1180), the 1780–1805 polygons without the Rhenish Palatine lands', '快照1260—1805年（26.0至97.2千平方公里）；本库自1623年（选侯资格；名义起始1180年），1780—1805年多边形不含莱茵之普法尔茨诸地')
CW(BAV, 'Kingdom of Bavaria', 'same', 'Q154195', 'Snapshots 1806–1870 (71.4 to 90.3 thousand km²)', '快照1806—1870年（71.4至90.3千平方公里）')

# ------------------------------------------------------------------ 12. flags (§7c)
for fs_, fe_ in ((1623, 1704), (1714, 1806)):
  d.add_flag(BAV, start=fs_, end=fe_, commons_file='Flag of Bavaria (lozengy).svg', evidence='attested', source=W + ';' + FOTW, name_en='Lozenge banner of Bavaria', name_zh='巴伐利亚菱形旗',
           certainty='probable', note_en='The white-and-blue lozenged banner of the Wittelsbach arms, used since 1337 (Flags of the World); the electoral standard with the arms is a royal standard and not recorded. No row after 1806: the kingdom\'s flags were unofficial variants on white and blue until the decree of 1878.',
           note_zh='维特尔斯巴赫纹章之白蓝菱形旗，1337年起使用（世界旗帜网）；饰纹章之选侯旗为君主旗，不予记录。1806年后不设行：王国旗帜至1878年法令前为白蓝二色之非官方变体。')

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: the HRE and Bohemia (S231), the Teutonic Order and Poland (S232–S233), Sweden and Denmark (S228–S229).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
SM = g('D', 'A small army; relied on the Empire and allies.', '军队弱小；依靠帝国与盟友。')
RT = {}
RT[MAINZ] = [CC(g('B', 'Rhine tolls and the Mainz wine and grain trade.', '莱茵河关税与美因茨之酒粮贸易。'), SM, g('B', 'Erfurt university (1392); the printing press born at Mainz.', '埃尔福特大学（1392年）；印刷术诞生于美因茨。'),
                g('B', 'Gutenberg\'s press at Mainz (c. 1450).', '古腾堡于美因茨之印刷机（约1450年）。'), g('C', 'Chapter capitulations; schism and feud.', '圣职团誓约；分裂与争斗。'), OC),
             CC(OC, SM, g('B', 'University of Mainz (1477); Renaissance court.', '美因茨大学（1477年）；文艺复兴宫廷。'), TC, g('B', 'Berthold of Henneberg led imperial reform.', '亨内贝格的贝特霍尔德主导帝国改革。'), g('C', 'Peasants\' War of 1525.', '1525年农民战争。')),
             CC(g('D', 'Ruined by Swedish and French occupation.', '为瑞典与法国占领所毁。'), g('D', 'Occupied by Swedes and French.', '为瑞典人与法国人占领。'), g('C', 'Jesuit schools; Counter-Reformation.', '耶稣会学校；反宗教改革。'), TC,
                g('C', 'Arch-chancellery kept its imperial role.', '大宰相府保持其帝国职能。'), g('D', 'War, plague and witch trials.', '战争、瘟疫与猎巫审判。')),
             CC(g('C', 'Recovered trade; Rhine commerce.', '贸易恢复；莱茵商贸。'), SM, g('B', 'Schönborn baroque; Enlightenment university.', '申博恩巴洛克；启蒙大学。'), TC,
                g('B', 'Schönborn administration; a leading imperial broker.', '申博恩之行政；帝国首要调停者。'), OC),
             CC(g('D', 'War and loss of the left bank.', '战争与失去左岸。'), g('D', 'Mainz fell without a fight (1792).', '美因茨不战而陷（1792年）。'), OC, TC, g('D', 'Government in flight to Aschaffenburg.', '政府迁避阿沙芬堡。'), OC)]
RT[COL] = [CC(g('B', 'Rhine tolls; the richest archdiocese.', '莱茵河关税；最富之大主教区。'), g('C', 'Lost Soest; wars with neighbours.', '失索斯特；与邻邦交战。'), g('B', 'Cologne cathedral works; scholasticism.', '科隆主教座堂工程；经院哲学。'), TC,
              g('D', 'Debt; the elector captive (1478).', '债务；选帝侯被囚（1478年）。'), OC),
           CC(OC, SM, OC, TC, g('C', 'Reformation attempt and deposition.', '宗教改革尝试与被废。'), OC),
           CC(g('D', 'Cologne War and Thirty Years\' War devastation.', '科隆战争与三十年战争之破坏。'), g('C', 'Won the Cologne War with Bavarian aid.', '借巴伐利亚之助赢得科隆战争。'), g('B', 'Counter-Reformation; the nunciature.', '反宗教改革；教廷大使馆。'), TC,
              g('C', 'Wittelsbach secundogeniture; several sees.', '维特尔斯巴赫幼支世袭；兼领数教区。'), g('D', 'War, plague and witch trials.', '战争、瘟疫与猎巫审判。')),
           CC(OC, SM, g('A', 'Brühl palaces; Bonn court music, young Beethoven.', '布吕尔宫殿；波恩宫廷音乐，少年贝多芬。'), TC, g('C', 'Imperial ban and exile (1702–1714).', '帝国禁令与流亡（1702—1714年）。'), OC),
           CC(g('D', 'Rump lands after conquest.', '征服后之残余领地。'), g('D', 'Lost its capital without resistance.', '未抵抗即失首府。'), OC, TC, g('D', 'Exile government; vacancy.', '流亡政府；出缺。'), OC)]
RT[TRI] = [CC(OC, SM, g('B', 'Kuno\'s building; Moselle towns.', '库诺之营建；摩泽尔诸城。'), TC, g('B', 'Kuno built a compact territorial state.', '库诺建立紧凑之领土国家。'), OC),
           CC(OC, g('C', 'Held Trier against Sickingen (1522).', '抵御济金根保住特里尔（1522年）。'), g('B', 'University of Trier (1473).', '特里尔大学（1473年）。'), TC, g('C', 'Subdued the city of Trier (1580).', '迫特里尔城服从（1580年）。'), OC),
           CC(g('D', 'War and occupation ruined the land.', '战争与占领毁其土地。'), g('D', 'Occupied by Spain and France.', '为西班牙与法国占领。'), OC, TC, g('D', 'Elector captive 1635–1645.', '选帝侯1635—1645年被囚。'), g('D', 'Mass witch trials (1581–1593).', '大规模猎巫审判（1581—1593年）。')),
           CC(OC, g('D', 'Repeatedly occupied by France.', '屡为法国占领。'), g('B', 'Koblenz palace; Hontheim\'s Febronius.', '科布伦茨宫；洪特海姆之《费布罗尼乌斯》。'), TC, g('C', 'Ordinary ecclesiastical government.', '一般之教会政府。'), OC),
           CC(g('D', 'Only a remnant left.', '仅余残部。'), g('D', 'Ehrenbreitstein besieged and lost.', '埃伦布赖特施泰因被围而失。'), OC, TC, g('D', 'Elector in exile.', '选帝侯流亡。'), OC)]
RT[PAL] = [CC(g('B', 'Rhine tolls; Heidelberg growth.', '莱茵河关税；海德堡发展。'), g('C', 'Ordinary princely forces.', '一般之诸侯军力。'), g('B', 'Heidelberg University (1386).', '海德堡大学（1386年）。'), TC,
              g('B', 'Rupert III king of the Romans.', '鲁普雷希特三世为罗马人国王。'), OC),
           CC(OC, g('B', 'Frederick the Victorious at Seckenheim (1462).', '胜利者腓特烈于塞肯海姆获胜（1462年）。'), g('B', 'Heidelberg humanism; Ottheinrich building.', '海德堡人文主义；奥特海因里希宫殿。'), TC,
              g('C', 'Losses in the Landshut War.', '于兰茨胡特战争中失地。'), g('C', 'Peasants\' War of 1525.', '1525年农民战争。')),
           CC(OC, g('C', 'Led the Protestant Union; crushed in 1620.', '领导新教联盟；1620年覆灭。'), g('A', 'Heidelberg Catechism; Bibliotheca Palatina.', '海德堡要理问答；普法尔茨图书馆。'), TC,
              g('C', 'Calvinist reforms; ruinous Bohemian venture.', '加尔文宗改革；致败之波希米亚冒险。'), OC),
           CC(g('D', 'Land depopulated; slow rebuilding.', '人口凋零；重建缓慢。'), SM, OC, TC, g('C', 'Charles Louis\'s reconstruction.', '卡尔·路德维希之重建。'), g('C', 'Immigration and religious toleration.', '移民与宗教宽容。')),
           CC(g('D', 'French devastation of 1689.', '1689年法国之蹂躏。'), g('D', 'Overrun by France.', '为法国所席卷。'), g('B', 'Düsseldorf art collection.', '杜塞尔多夫艺术收藏。'), TC, g('C', 'Court absent at Düsseldorf.', '宫廷远驻杜塞尔多夫。'), g('D', 'Religious strife; emigration.', '宗教冲突；外迁。')),
           CC(OC, SM, g('A', 'Mannheim orchestra and academy.', '曼海姆乐团与学院。'), TC, g('C', 'Enlightened court government.', '开明宫廷政治。'), OC)]
RT[BAV] = [CC(g('D', 'War and plague losses.', '战争与瘟疫之损失。'), g('A', 'Led the Catholic League army (Tilly).', '统领天主教联盟军（蒂利）。'), g('B', 'Counter-Reformation Munich.', '反宗教改革之慕尼黑。'), TC,
              g('B', 'Maximilian\'s centralised state.', '马克西米利安之集权国家。'), g('D', 'Swedish invasion and plague.', '瑞典入侵与瘟疫。')),
           CC(OC, g('B', 'Max Emanuel at Vienna and Belgrade.', '马克西米利安·埃马努埃尔于维也纳与贝尔格莱德。'), g('B', 'Nymphenburg; baroque Munich.', '宁芬堡宫；巴洛克慕尼黑。'), TC, g('C', 'Absolutist rule; estates silenced.', '专制统治；等级会议沉寂。'), OC),
           CC(g('C', 'Debts of the imperial venture.', '皇位之争之债务。'), g('D', 'Overrun by Austria (1742–1745).', '为奥地利所席卷（1742—1745年）。'), g('B', 'Rococo; Cuvilliés.', '洛可可；屈维利耶。'), TC, g('C', 'Charles Albert briefly emperor.', '卡尔·阿尔布雷希特短暂为皇帝。'), OC),
           CC(OC, SM, g('B', 'Academy of Sciences (1759).', '科学院（1759年）。'), TC, g('C', 'Cautious reforms; Kreittmayr\'s codes.', '审慎改革；克赖特迈尔之法典。'), OC),
           CC(OC, g('C', 'War of the Bavarian Succession.', '巴伐利亚王位继承战争。'), g('B', 'Mannheim court moved to Munich.', '曼海姆宫廷迁至慕尼黑。'), TC, g('C', 'Unpopular absent ruler.', '不受欢迎之远居君主。'), OC),
           CC(g('B', 'Secularised lands; customs union of the realm.', '世俗化领地；境内关税统一。'), g('B', 'Napoleon\'s ally; then changed sides (1813).', '拿破仑之盟友；后倒戈（1813年）。'), OC, TC,
              g('A', 'Montgelas\'s reforms built a modern state.', '蒙特格拉斯之改革建立近代国家。'), g('B', 'Serfdom ended; schooling compulsory.', '废除农奴制；义务教育。')),
           CC(g('B', 'Zollverein (1834); canals and railways.', '关税同盟（1834年）；运河与铁路。'), OC, g('A', 'Ludwig I\'s Munich; university moved there.', '路德维希一世之慕尼黑；大学迁至该城。'), g('B', 'First German railway, Nuremberg–Fürth (1835).', '德意志首条铁路纽伦堡—菲尔特（1835年）。'),
              g('B', 'Constitution and Landtag.', '宪法与邦议会。'), OC),
           CC(g('B', 'Industry and railways grew.', '工业与铁路发展。'), g('C', 'Beaten in 1866.', '1866年战败。'), g('A', 'Wagner premieres; Munich arts and science.', '瓦格纳首演；慕尼黑艺术与科学。'), TC, g('B', 'Constitutional ministries.', '立宪内阁。'), g('B', 'Social and school reforms.', '社会与学校改革。'))]
RSRC = {MAINZ: W + ';' + CEM, COL: W + ';' + CEC, TRI: W + ';' + KULA, PAL: W + ';' + TPAL, BAV: W + ';' + TBAV}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print('new polities:', NEW)
