"""S235 — S3-G09-B3b: Saxony, Brandenburg, Prussia and Hanover. Re-phases the Electorate (and Kingdom) of Saxony (P00659), the Electorate of
Brandenburg (P01436), the Duchy and Kingdom of Prussia (P00780) and the Electorate (and Kingdom) of Hanover (P00852); checks every legacy ruler
row and adds regents and heads of government; dated attributes, per-phase measures, events, flags, administrations, crosswalk and ratings.
Second half of B3 (split by Xuhui in S234). No adds and no tests.
PROPOSED 2026-11-19 (S235). Report notes/sessions/2026-11-19-S235-G09-B3b.md. Template: changes/S234_G09_B3a.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Heads of government: 'a' from the creation of a formal office of minister-president or chairman of the ministry (Saxony 1831, Prussia
     1848, Hanover 1848), as Bavaria from 1849 (S234) | 'b' also the earlier chief or first ministers (Prussia 1702–1848, Hanover 1693–1848,
     Saxony's cabinet ministers before 1831).
  D2 The Duchy of Prussia 1525–1657: 'a' a polity from 1525 (own army, diet, coinage and much of its foreign policy under Polish suzerainty,
     as the Teutonic Order 1466–1525) | 'b' start 1657 (Treaty of Wehlau); 1525–1657 recorded i5_v3 as a Polish fief (as Schleswig, S234 D5).

Run from the repo root:  python changes/S235_G09_B3b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S235')
DATE = '2026-11-19'
W = 'enwiki'
CLIO = 'cliopatria'
SAX, BRA, PRU, HAN = 'P00659', 'P01436', 'P00780', 'P00852'
ALL = [SAX, BRA, PRU, HAN]
HRE, AUS, FRE, RUS, GBR, POL, GEMP, BAV = 'P00338', 'P00726', 'P00920', 'P00600', 'P00859', 'P00804', 'P01035', 'P00823'
TAG = ('S3-G09-B3b (S235): ', 'S3-G09-B3b（S235）：')

# ------------------------------------------------------------------ sources
TSAX, TBRA, WSG, WSH, FOTWP, FOTWS, FOTWH, STJB80 = ('tacitus_saxony', 'tacitus_brandenburg', 'worldstatesmen_german_states', 'worldstatesmen_hanover',
    'fotw_prussia_kingdom', 'fotw_saxony_kingdom', 'fotw_hanover_kingdom', 'statjb_reich_1880')
for args in [
        (TSAX, 'Ö. Martinsson, Tacitus Historical Atlas, "Regents of Saxony" (tacitus.nu; read with the web fetch tool, S235)', 'https://www.tacitus.nu/historical-atlas/regents/germany/saxony.htm', DATE,
         'Electors of Saxe-Wittenberg 1356–1422, the Wettin electors from 1423, the Ernestine and Albertine lines, the kings 1806–1873 with years.'),
        (TBRA, 'Ö. Martinsson, Tacitus Historical Atlas, "Brandenburg-Prussia" (tacitus.nu; read with the web fetch tool, S235)', 'https://tacitus.nu/historical-atlas/regents/germany/brandenburg.htm', DATE,
         'Margraves and electors of Brandenburg 1351–1701 (Wittelsbach, Luxembourg, Hohenzollern) and the kings of Prussia 1701–1888 with years.'),
        (WSG, 'B. Cahoon, WorldStatesmen.org, "German States before 1918" N–Q and R–Z (Prussia, Saxony; read in the built-in browser, S235)', 'https://www.worldstatesmen.org/German_States3.html', DATE,
         'Prussia: the ministers-president from 19 March 1848 with dates; Saxony: the chairmen of the Gesamtministerium from 1830 and the ministers-president from 1848, Prince Xavier regent 1763–1768.'),
        (WSH, 'B. Cahoon, WorldStatesmen.org, "German States before 1918" F–M, Hanover (read in the built-in browser, S235)', 'https://www.worldstatesmen.org/German_States2.html', DATE,
         'Hanover: electors and kings with exact dates (19 Dec 1692 – 20 Sep 1866), the French and Westphalian period 1803–1813, the governor-general (viceroy from 1831) 1816–1837, the first ministers 1693–1806 and the ministers-president from 28 March 1848.'),
        (FOTWP, 'Flags of the World, "Kingdom of Prussia 1701–1918" (crwflags.com; read through search extracts, S235)', 'https://crwflags.com/FoTW/FLAGS/de-pr701.html', DATE,
         'Search extracts: the state flags of the kingdom 1701–1750 and 1750–1801 (white with the crowned black eagle), the black-and-white civil flag; with enwiki "Flag of Prussia" for 1801–1803 and 1803–1892.'),
        (FOTWS, 'Flags of the World, "Kingdom of Saxony 1806–1918" and "Electorate of Saxony" (crwflags.com; read through search extracts, S235)', 'https://crwflags.com/fotw/Flags/de-sn815.html', DATE,
         'Search extracts: the black-and-yellow barry banner with the rue crown used from at least the 14th century until 1815; the white-green bicolour adopted by royal decree on 16 June 1815.'),
        (FOTWH, 'Flags of the World, "Hannover (Kingdom)" (crwflags.com; read through search extracts, S235)', 'https://crwflags.com/fotw/flags/de-ha_kd.html', DATE,
         'Search extracts: the white horse on red used by the house until 1727 (Grote 1863), unofficially to 1837; the yellow-white civil flag adopted 22 July 1837.'),
        (STJB80, 'Statistisches Jahrbuch für das Deutsche Reich (1880), population of the German states (digi.bib.uni-mannheim.de; read through a search extract, S235)',
         'https://digi.bib.uni-mannheim.de/fileadmin/statjahrb/514401303_1880/pdf/514401303_0008.pdf', DATE,
         'Search extract: the Kingdom of Saxony 1858 2,122,902; 1861 2,225,240; 1864 2,337,192; 1867 2,423,586 inhabitants.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the English Wikipedia API, 2026-11-19)
for pl, lat, lon, qid in [('place.dresden', '51.05', '13.74', 'Q1731'), ('place.berlin', '52.52', '13.405', 'Q64'), ('place.hanover', '52.367', '9.717', 'Q1715')]:
    d.set_term('places', pl, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S235)')
for tid, en, zh, lat, lon, qid, nen, nzh in [
        ('place.wittenberg', 'Wittenberg', '维滕贝格', '51.867', '12.648', 'Q6837', 'Residence of the Ascanian and Ernestine electors of Saxony', '阿斯坎尼家族与埃内斯特系萨克森选帝侯之驻地'),
        ('place.brandenburg_havel', 'Brandenburg an der Havel', '哈弗尔河畔勃兰登堡', '52.417', '12.533', 'Q3931', 'Old seat of the margraves of Brandenburg', '勃兰登堡边区伯之旧驻地')]:
    d.add_term('places', id=tid, en=en, zh=zh, modern_en=en, modern_zh=zh, country='DEU', lat=lat, lon=lon, wikidata=qid, note_en=nen, note_zh=nzh, source=W)
d.add_term('titles', id='title.minister_president', en='Minister-President', zh='首相', gender='n', source=W,
           note_en='Head of the ministry of a German state (Ministerpräsident; in Saxony 1831–1848 chairman of the Gesamtministerium)', note_zh='德意志邦国内阁之首脑（Ministerpräsident；萨克森1831—1848年称总内阁主席）')
MP, ELT, KING, DUKE, REGT, GG = 'title.minister_president', 'title.elector', 'title.king', 'title.duke_gongjue', 'title.regent', 'title.governor_general'

# ------------------------------------------------------------------ 1. polity fields and spans (notes refreshed; nominal years labelled, v1.44)
d.set_polity(SAX, source=W, enwiki='Electorate of Saxony', wikidata='Q156199')
d.set_polity(BRA, source=W, enwiki='Margraviate of Brandenburg', wikidata='Q148499')
d.set_polity(PRU, source=W, enwiki='Kingdom of Prussia', wikidata='Q27306')
d.set_polity(HAN, source=W, enwiki='Electorate of Hanover', wikidata='Q706018')

d.set_span(SAX, 1, certainty='probable', source=W + ';' + TSAX, note_en=TAG[0] + (
    'S230 C064. The Ascanian duchy of Saxe-Wittenberg, whose electoral vote was fixed by the Golden Bull (1356; HRE filter). Nominal start: 1296 (Duchy of '
    'Saxe-Wittenberg formed in the partition of the Ascanian Duchy of Saxony; HRE filter). When the Ascanian line died out (1422) Emperor Sigismund enfeoffed '
    'Frederick of Meissen (6 January 1423); the Wettin lands were partitioned at Leipzig (1485), the Ernestines keeping the electorate, and Charles V transferred '
    'it to the Albertine Maurice in the Capitulation of Wittenberg (1547). All are continuity of the electorate (§3.2). Frederick Augustus I (the Strong) was '
    'King of Poland (personal union 1697–1706, 1709–1763, U0034). Frederick Augustus III took the title King of Saxony (Peace of Posen, 11 December 1806): a '
    'change of title by the same state and house (v1.7); by Tilsit he was also Duke of Warsaw (1807–1813). Ends 1813: the king was taken prisoner after Leipzig '
    '(19 October 1813). Evidence tier A.'), note_zh=TAG[1] + (
    'S230 C064。阿斯坎尼家族之萨克森-维滕贝格公国，其选侯票由金玺诏书确定（1356年；神圣罗马帝国筛选）。名义起始：1296年（阿斯坎尼家族萨克森公国分治而成萨克森-维滕贝格公国；神圣罗马帝国筛选）。'
    '阿斯坎尼家系绝嗣（1422年）后皇帝西吉斯蒙德以之封授迈森的腓特烈（1423年1月6日）；韦廷家族领地于莱比锡分治（1485年），埃内斯特系保有选侯位，查理五世以维滕贝格投降协定（1547年）'
    '将其转予阿尔贝特系之莫里茨。均视为选侯国之延续（§3.2）。腓特烈·奥古斯特一世（强力王）兼任波兰国王（共主邦联1697—1706、1709—1763年，U0034）。腓特烈·奥古斯特三世称萨克森国王'
    '（1806年12月11日波森和约）：同一国家与王室之称号变更（v1.7）；依提尔西特条约兼任华沙公爵（1807—1813年）。止于1813年：莱比锡战役后国王被俘（1813年10月19日）。证据等级A。'))
d.set_span(SAX, 2, certainty='probable', source=W + ';' + WSG, note_en=(
    'After a gap (1813–1815: the king a prisoner after Leipzig; a Russian, then Prussian government-general), the Congress of Vienna returned Frederick Augustus I '
    '(June 1815) with two-fifths of the kingdom; the rest went to Prussia (§3.3: the same king, house and title, two years). The constitution of 4 September 1831 '
    'made it a constitutional monarchy with a ministry. Ends 1867: Saxony became a member state of the North German Confederation (constitution of 1 July 1867), '
    'later of the German Empire; it remained a kingdom until 1918.'), note_zh=(
    '经中断（1813—1815年：莱比锡战役后国王被俘；先后由俄国、普鲁士设总督府统治）后，维也纳会议使腓特烈·奥古斯特一世复位（1815年6月），保有王国五分之二，余地归普鲁士（§3.3：同一国王、'
    '王室与称号，相隔两年）。1831年9月4日宪法使之成为设内阁之君主立宪国。止于1867年：萨克森成为北德意志邦联成员邦（1867年7月1日宪法），后为德意志帝国成员邦；作为王国延续至1918年。'))
d.set_span(BRA, 1, certainty='probable', source=W + ';' + TBRA, note_en=TAG[0] + (
    'S230 C065. Margraviate of Brandenburg, counted from the Golden Bull (1356), which confirmed its margrave as a prince-elector (HRE filter, as Saxony). Nominal '
    'start: 1157 (Albert the Bear styled himself margrave of Brandenburg; HRE filter). Ruled by the Wittelsbachs, the Luxembourgs (from the Treaty of Fürstenwalde, '
    '1373; pawned to Jobst of Moravia 1388–1411) and from 1415 the Hohenzollerns, who moved the seat to Berlin (1417). From 1618 its electors were also dukes of '
    'Prussia, a separate state outside the Empire (personal union U0041, S63). Ends 1701: after Elector Frederick III was crowned King in Prussia (18 January 1701), '
    'Brandenburg was governed as part of the Prussian kingdom, though it remained an electorate of the Empire until 1806 (S63). Evidence tier A.'), note_zh=TAG[1] + (
    'S230 C065。勃兰登堡边区，自金玺诏书（1356年）确认其边区伯为选帝侯起算（神圣罗马帝国筛选，同萨克森）。名义起始：1157年（大熊阿尔布雷希特自称勃兰登堡边区伯；神圣罗马帝国筛选）。'
    '先后由维特尔斯巴赫家族、卢森堡家族（自1373年菲尔斯滕瓦尔德条约起；1388—1411年典押予摩拉维亚的约布斯特）及1415年起之霍亨索伦家族统治，后者迁驻柏林（1417年）。1618年起其选帝侯兼任'
    '帝国以外之普鲁士公爵（共主邦联U0041，S63）。止于1701年：选帝侯腓特烈三世加冕为“在普鲁士的国王”（1701年1月18日）后，勃兰登堡作为普鲁士王国之一部分治理，惟仍为帝国选侯国至1806年（S63）。证据等级A。'))
d.set_span(PRU, 1, certainty='probable', source=W + ';' + TBRA, note_en=TAG[0] + (
    'S230 C071. Albert of Brandenburg-Ansbach, the last grand master of the Teutonic Order in Prussia, secularised the order\'s state and did homage to Sigismund I '
    'as hereditary Duke of Prussia (Treaty of Kraków, 10 April 1525). The duchy was a Polish fief until the Treaty of Wehlau (19 September 1657) but kept its own '
    'army, coinage, diet and much of its foreign policy (I5, as the Teutonic Order 1466–1525; D2 a). From 1618 it was held by the electors of Brandenburg '
    '(Brandenburg-Prussia, personal union U0041 to 1701, S63). Elector Frederick III crowned himself King in Prussia at Königsberg (18 January 1701): a change of '
    'title by the same state and house (v1.7); King of Prussia from 1772. A constitutional monarchy from 1848 (constitution of 5 December 1848, revised 31 January '
    '1850). Ends 1867: Prussia became the leading member state of the North German Confederation (constitution of 1 July 1867), which took over its army command '
    'and foreign affairs; it remained a kingdom within the Confederation and the German Empire until 1918. Evidence tier A.'), note_zh=TAG[1] + (
    'S230 C071。条顿骑士团普鲁士末任大团长勃兰登堡-安斯巴赫的阿尔布雷希特将骑士团国世俗化，向西吉斯蒙德一世行臣服礼，受封世袭普鲁士公爵（1525年4月10日克拉科夫条约）。公国至韦劳条约'
    '（1657年9月19日）为波兰封地，但保有本国军队、铸币、等级议会与大部分外交（I5，同1466—1525年之条顿骑士团；D2 a）。1618年起由勃兰登堡选帝侯兼领（勃兰登堡-普鲁士，共主邦联U0041至1701年，'
    'S63）。选帝侯腓特烈三世于柯尼斯堡自加冕为“在普鲁士的国王”（1701年1月18日）：同一国家与王室之称号变更（v1.7）；1772年起称“普鲁士国王”。1848年起为君主立宪国（1848年12月5日宪法，'
    '1850年1月31日修订）。止于1867年：普鲁士成为北德意志邦联之主导成员邦（1867年7月1日宪法），邦联接掌其军队统率与外交；作为邦联与德意志帝国内之王国延续至1918年。证据等级A。'))
d.set_span(HAN, 1, certainty='probable', source=W + ';' + WSH, note_en=TAG[0] + (
    'S230 C085. Ernest Augustus of Brunswick-Lüneburg (Calenberg) received the ninth electoral dignity (19 December 1692; admitted to the electoral college 1708); '
    'the entry starts with it (HRE filter). Nominal start: 1235 (Duchy of Brunswick-Lüneburg created for Otto the Child; the electorate was formed from its Calenberg '
    'and Celle lines; HRE filter). Celle was inherited in 1705. From 1714 its electors were kings of Great Britain (personal union U0031) and governed through a '
    'ministry in Hanover. Known as the Electorate of Hanover. Ends 1803: France occupied the electorate and the Convention of Artlenburg disbanded its army '
    '(5 July 1803). Evidence tier A.'), note_zh=TAG[1] + (
    'S230 C085。不伦瑞克-吕讷堡（卡伦贝格）之恩斯特·奥古斯特获授第九个选帝侯资格（1692年12月19日；1708年获准加入选帝侯团）；本条目自此起算（神圣罗马帝国筛选）。名义起始：1235年'
    '（为“孩童”奥托设立不伦瑞克-吕讷堡公国；选侯国由其卡伦贝格与策勒两支合成；神圣罗马帝国筛选）。1705年继承策勒。1714年起其选帝侯兼任大不列颠国王（共主邦联U0031），经汉诺威之内阁施政。'
    '通称汉诺威选侯国。止于1803年：法国占领选侯国，阿尔滕堡协定解散其军队（1803年7月5日）。证据等级A。'))
d.set_span(HAN, 2, certainty='probable', source=W + ';' + WSH, note_en=(
    'After a gap (1803–1813: French occupation from the Convention of Artlenburg, Prussian occupation and annexation in 1806, French rule and from 1810 the Kingdom '
    'of Westphalia), the electorate was restored under George III after Leipzig (6 November 1813; §3.3: the same house and title, 10 years) and raised to the '
    'Kingdom of Hanover at the Congress of Vienna (12 October 1814; v1.7). Personal union with Britain until 1837, when Salic law gave the crown to Ernest Augustus. '
    'A ministry under a minister-president from 1848. Ends 1866: King George V sided with Austria; Prussia annexed the kingdom after Langensalza (20 September 1866).'),
    note_zh=('经中断（1803—1813年：自阿尔滕堡协定起之法国占领，1806年普鲁士占领并吞并，法国统治及1810年起之威斯特伐利亚王国）后，莱比锡战役后选侯国于乔治三世治下复国（1813年11月6日；'
    '§3.3：同一王室与称号，相隔10年），于维也纳会议升为汉诺威王国（1814年10月12日；v1.7）。与英国共主邦联至1837年，其后依萨利克法由恩斯特·奥古斯特继位。1848年起设首相领导之内阁。'
    '止于1866年：国王格奥尔格五世附奥地利；朗根萨尔察战役后王国为普鲁士吞并（1866年9月20日）。'))

for pid, typ, en, zh, s, e, nen, nzh in [
        (SAX, 'historiographic', 'Kursachsen', '库尔萨克森', 1356, 1806, 'The German short name (Electoral Saxony)', '德语简称（选侯萨克森）'),
        (BRA, 'official', 'Margraviate of Brandenburg', '勃兰登堡边区', 1356, 1701, 'The formal name; the electorate is the conventional name', '正式名称；选侯国为通称'),
        (BRA, 'historiographic', 'Kurbrandenburg', '库尔勃兰登堡', 1356, 1701, 'The German short name (Electoral Brandenburg)', '德语简称（选侯勃兰登堡）')]:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. re-phasing (§1a; Ph7 names without evaluative words)
rp(SAX, [P(1356, 1423, 'Ascanian Saxe-Wittenberg', '阿斯坎尼家族之萨克森-维滕贝格',
           'From the Golden Bull (1356): the Ascanian electors at Wittenberg, until the line died out and Sigismund enfeoffed the Wettins (1423).',
           '自金玺诏书（1356年）起：维滕贝格之阿斯坎尼家族选帝侯，至该系绝嗣、西吉斯蒙德以之封授韦廷家族（1423年）止。'),
         P(1423, 1485, 'Wettin electorate before the partition', '分治前之韦廷选侯国',
           'From Frederick the Warlike\'s investiture (1423): Meissen and Thuringia joined to the electorate, the Hussite Wars and the Saxon Fratricidal War, until the Leipzig partition (1485).',
           '自好战者腓特烈受封（1423年）起：迈森与图林根并入选侯国，胡斯战争与萨克森兄弟战争，至莱比锡分治（1485年）止。'),
         P(1485, 1547, 'Ernestine electorate and the Reformation', '埃内斯特系选侯国与宗教改革',
           'From the Leipzig partition (1485): Frederick the Wise, Luther at Wittenberg and the Lutheran church, the Schmalkaldic League, until Mühlberg and the Capitulation of Wittenberg (1547).',
           '自莱比锡分治（1485年）起：智者腓特烈，维滕贝格之路德与路德宗教会，施马尔卡尔登同盟，至米尔贝格战役与维滕贝格投降协定（1547年）止。'),
         P(1547, 1648, 'Albertine electorate to Westphalia', '至威斯特伐利亚之阿尔贝特系选侯国',
           'From the transfer of the electorate to Maurice (1547): Augustus\'s state-building, Lutheran orthodoxy, the Lusatias (1635) and the Thirty Years\' War, until the Peace of Westphalia (1648).',
           '自选侯位转予莫里茨（1547年）起：奥古斯特之国家建设，路德宗正统，卢萨蒂亚（1635年）与三十年战争，至威斯特伐利亚和约（1648年）止。'),
         P(1648, 1697, 'After the Thirty Years\' War', '三十年战争之后',
           'From the Peace of Westphalia (1648): reconstruction, the secundogenitures, a standing army (1682) and Vienna (1683), until Frederick Augustus I\'s election in Poland (1697).',
           '自威斯特伐利亚和约（1648年）起：重建，旁支分封，常备军（1682年）与维也纳之役（1683年），至腓特烈·奥古斯特一世当选波兰国王（1697年）止。'),
         P(1697, 1763, 'Union with Poland', '与波兰之联合',
           'From the Polish election (1697): Augustus the Strong and Augustus III, Dresden\'s baroque, the Great Northern War, the Silesian wars and the Prussian occupation, until Hubertusburg (1763).',
           '自波兰选举（1697年）起：强力王奥古斯特与奥古斯特三世，德累斯顿巴洛克，大北方战争，西里西亚诸战与普鲁士占领，至胡贝图斯堡和约（1763年）止。'),
         P(1763, 1813, 'Retablissement and the Napoleonic kingdom', '复兴与拿破仑时代之王国',
           'From the Peace of Hubertusburg (1763): the Retablissement reforms, neutrality, the kingdom (1806) and the Duchy of Warsaw, until the defeat at Leipzig (1813).',
           '自胡贝图斯堡和约（1763年）起：复兴改革，中立，王国（1806年）与华沙公国，至莱比锡战败（1813年）止。'),
         P(1815, 1831, 'The reduced kingdom', '缩减之王国',
           'From the Congress of Vienna (1815): the king restored with two-fifths of his lands, cabinet government, until the constitution of 1831.',
           '自维也纳会议（1815年）起：国王复位，保有五分之二领土，内阁统治，至1831年宪法止。'),
         P(1831, 1867, 'Constitutional kingdom', '立宪王国',
           'From the constitution of 1831: the Landtag and the ministry, industrialisation and railways, the May Uprising (1849), Beust\'s policy and the war of 1866, until the North German Confederation (1867).',
           '自1831年宪法起：邦议会与内阁，工业化与铁路，五月起义（1849年），博伊斯特之政策与1866年战争，至北德意志邦联（1867年）止。')],
   src=W + ';' + TSAX)
rp(BRA, [P(1356, 1373, 'Wittelsbach electors', '维特尔斯巴赫家族选帝侯',
           'From the Golden Bull (1356): Louis the Roman and Otto the Lazy, until Charles IV bought the march at Fürstenwalde (1373).',
           '自金玺诏书（1356年）起：罗马人路德维希与懒汉奥托，至查理四世于菲尔斯滕瓦尔德购得边区（1373年）止。'),
         P(1373, 1415, 'Luxembourg electors and the pawn', '卢森堡家族选帝侯与典押',
           'From the Treaty of Fürstenwalde (1373): Wenceslaus and Sigismund, the march pawned to Jobst of Moravia (1388–1411), until the Hohenzollern investiture (1415).',
           '自菲尔斯滕瓦尔德条约（1373年）起：瓦茨拉夫与西吉斯蒙德，边区典押予摩拉维亚的约布斯特（1388—1411年），至霍亨索伦家族受封（1415年）止。'),
         P(1415, 1539, 'Early Hohenzollern electorate', '霍亨索伦早期选侯国',
           'From the investiture of Frederick I (1415): the subjugation of the nobility, Berlin-Cölln as seat, the Dispositio Achillea (1473), until the Reformation (1539).',
           '自腓特烈一世受封（1415年）起：压制贵族，以柏林-科恩为驻地，阿喀琉斯处置令（1473年），至宗教改革（1539年）止。'),
         P(1539, 1618, 'Reformation and the inheritances', '宗教改革与继承',
           'From Joachim II\'s Reformation (1539): the Lutheran church, the co-enfeoffment with Prussia (1569) and the Jülich inheritance (1614), until the Prussian succession (1618).',
           '自约阿希姆二世之宗教改革（1539年）起：路德宗教会，与普鲁士之共同受封（1569年）与于利希继承（1614年），至继承普鲁士（1618年）止。'),
         P(1618, 1648, 'Brandenburg-Prussia and the Thirty Years\' War', '勃兰登堡-普鲁士与三十年战争',
           'From the Prussian succession (1618): George William between Sweden and the Emperor, the devastation of the march, until the Peace of Westphalia (1648).',
           '自继承普鲁士（1618年）起：格奥尔格·威廉周旋于瑞典与皇帝之间，边区遭蹂躏，至威斯特伐利亚和约（1648年）止。'),
         P(1648, 1701, 'From Westphalia to the crown', '自威斯特伐利亚至王冠',
           'From the Peace of Westphalia (1648): the Great Elector\'s standing army and central administration, Fehrbellin (1675), the Huguenots (1685), until the coronation of 1701.',
           '自威斯特伐利亚和约（1648年）起：大选帝侯之常备军与中央行政，费尔贝林战役（1675年），胡格诺派移民（1685年），至1701年加冕止。')],
   src=W + ';' + TBRA)
rp(PRU, [P(1525, 1618, 'Ducal Prussia under Albert\'s line', '阿尔布雷希特一系之普鲁士公国',
           'From the Treaty of Kraków (1525): the first Lutheran state, the University of Königsberg (1544), Albert Frederick\'s regencies, until the Brandenburg succession (1618).',
           '自克拉科夫条约（1525年）起：首个路德宗国家，柯尼斯堡大学（1544年），阿尔布雷希特·弗里德里希之摄政，至勃兰登堡继承（1618年）止。'),
         P(1618, 1657, 'Brandenburg-Prussia under Polish suzerainty', '波兰宗主权下之勃兰登堡-普鲁士',
           'From the Brandenburg succession (1618): the duchy held by the electors as a Polish fief, the Swedish wars, until the Treaty of Wehlau (1657).',
           '自勃兰登堡继承（1618年）起：选帝侯以波兰封地据有公国，瑞典诸战，至韦劳条约（1657年）止。'),
         P(1657, 1701, 'Sovereign duchy', '主权公国',
           'From the Treaty of Wehlau (1657): full sovereignty, the Great Elector\'s subjection of the Königsberg estates, until the coronation (1701).',
           '自韦劳条约（1657年）起：完全主权，大选帝侯压服柯尼斯堡等级会议，至加冕（1701年）止。'),
         P(1701, 1740, 'The early kingdom', '早期王国',
           'From the coronation at Königsberg (1701): Frederick I\'s court, the plague of 1709, Frederick William I\'s army and General Directory, until 1740.',
           '自柯尼斯堡加冕（1701年）起：腓特烈一世之宫廷，1709年瘟疫，腓特烈·威廉一世之军队与总执行局，至1740年止。'),
         P(1740, 1772, 'Frederick II and the Silesian wars', '腓特烈二世与西里西亚诸战',
           'From Frederick II\'s accession (1740): the conquest of Silesia, the Seven Years\' War and the retablissement, until the First Partition of Poland (1772).',
           '自腓特烈二世即位（1740年）起：征服西里西亚，七年战争与战后复兴，至第一次瓜分波兰（1772年）止。'),
         P(1772, 1807, 'Partitions of Poland and defeat', '瓜分波兰与战败',
           'From the First Partition (1772): West Prussia, the General Code (1794), the later partitions, neutrality and Jena (1806), until the Treaty of Tilsit (1807).',
           '自第一次瓜分（1772年）起：西普鲁士，普鲁士国家通用邦法（1794年），其后之瓜分，中立与耶拿战役（1806年），至提尔西特条约（1807年）止。'),
         P(1807, 1848, 'Reform and restoration', '改革与复辟',
           'From the Treaty of Tilsit (1807): the Stein–Hardenberg reforms, the War of Liberation, the Rhine provinces (1815) and the Zollverein (1834), until the March Revolution (1848).',
           '自提尔西特条约（1807年）起：施泰因—哈登贝格改革，解放战争，莱茵诸省（1815年）与关税同盟（1834年），至三月革命（1848年）止。'),
         P(1848, 1862, 'Early constitutional monarchy', '早期君主立宪',
           'From the March Revolution (1848): the ministers-president, the constitution of 1848/1850 and the three-class franchise, Olmütz (1850), until the army conflict (1862).',
           '自三月革命（1848年）起：首相，1848/1850年宪法与三级选举制，奥尔米茨协定（1850年），至军制冲突（1862年）止。'),
         P(1862, 1867, 'Bismarck and the wars of 1864 and 1866', '俾斯麦与1864、1866年诸战',
           'From Bismarck\'s appointment (1862): the constitutional conflict, the Danish and Austrian wars and the annexations of 1866, until the North German Confederation (1867).',
           '自俾斯麦受任（1862年）起：宪法冲突，对丹麦与奥地利之战及1866年之吞并，至北德意志邦联（1867年）止。')],
   src=W + ';' + TBRA)
rp(HAN, [P(1692, 1714, 'Electorate before the union', '联合前之选侯国',
           'From the ninth electorate (1692): Ernest Augustus and George Louis, Celle inherited (1705), until George Louis succeeded in Britain (1714).',
           '自第九选侯位（1692年）起：恩斯特·奥古斯特与格奥尔格·路德维希，继承策勒（1705年），至格奥尔格·路德维希继承英国王位（1714年）止。'),
         P(1714, 1803, 'Personal union with Great Britain', '与大不列颠之共主邦联',
           'From the Hanoverian succession (1714): rule through the privy council in Hanover, the University of Göttingen (1734), the Seven Years\' War, until the French occupation (1803).',
           '自汉诺威王朝继承英国王位（1714年）起：经汉诺威枢密院施政，哥廷根大学（1734年），七年战争，至法国占领（1803年）止。'),
         P(1813, 1837, 'Restored electorate and kingdom in union', '共主邦联下之复国选侯国与王国',
           'From the restoration after Leipzig (1813): the kingdom (1814), the Duke of Cambridge as governor-general, the Staatsgrundgesetz (1833), until the union ended (1837).',
           '自莱比锡战役后复国（1813年）起：王国（1814年），剑桥公爵任总督，国家基本法（1833年），至共主邦联终止（1837年）止。'),
         P(1837, 1848, 'Ernest Augustus and the constitutional conflict', '恩斯特·奥古斯特与宪法冲突',
           'From Ernest Augustus\'s accession (1837): the revocation of the constitution and the Göttingen Seven, the constitution of 1840, until the revolution of 1848.',
           '自恩斯特·奥古斯特即位（1837年）起：废止宪法与哥廷根七君子，1840年宪法，至1848年革命止。'),
         P(1848, 1866, 'Ministerial government to the annexation', '至被吞并之内阁政府',
           'From the March ministry (1848): the ministers-president, the Zollverein (1854), George V\'s reaction, until the war of 1866 and the Prussian annexation.',
           '自三月内阁（1848年）起：首相，关税同盟（1854年），格奥尔格五世之反动，至1866年战争与普鲁士吞并止。')],
   src=W + ';' + WSH)

# ------------------------------------------------------------------ 3. RULERS (every legacy row checked; enwiki lists with an independent list)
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
MON, REG, HOG, GGR = 'monarch', 'regent', 'head_of_government', 'governor_general'
def RUN(pid, rows, src, lst):
    for x in rows:
        rid, en, zh, s, e, ti, ro, cert, xe, xz, *alt = x
        R(pid, rid, en, zh, s, e, ti, ro, cert=cert, x_en=xe, x_zh=xz, src=src, lst=lst, alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '')

LS = ('enwiki "List of rulers of Saxony"', '英文维基“萨克森统治者列表”')
RUN(SAX, [
    ('R013455', 'Rudolf I', '鲁道夫一世', 1356, 1356, ELT, MON, 'probable', 'elector by the Golden Bull, d. 12 March 1356', '依金玺诏书为选帝侯，1356年3月12日卒'),
    ('R013456', 'Rudolf II', '鲁道夫二世', 1356, 1370, ELT, MON, 'probable', '12 March 1356 – 6 December 1370', '1356年3月12日—1370年12月6日', 'Rudolf the Blind', '盲者鲁道夫'),
    ('R013457', 'Wenceslaus I', '文策尔一世', 1370, 1388, ELT, MON, 'probable', '6 December 1370 – 15 May 1388', '1370年12月6日—1388年5月15日'),
    ('R013458', 'Rudolf III', '鲁道夫三世', 1388, 1419, ELT, MON, 'probable', '15 May 1388 – 11 June 1419', '1388年5月15日—1419年6月11日'),
    ('R013459', 'Albert III', '阿尔布雷希特三世', 1419, 1422, ELT, MON, 'probable', '11 June 1419 – 1422, the last Ascanian elector (the list numbers him Albert IV)', '1419年6月11日—1422年，末代阿斯坎尼家族选帝侯（列表作阿尔布雷希特四世）'),
    ('R013460', 'Frederick I', '腓特烈一世', 1423, 1428, ELT, MON, 'probable', 'invested 6 January 1423, d. 4 January 1428; margrave of Meissen', '1423年1月6日受封，1428年1月4日卒；迈森边区伯', 'Frederick the Warlike', '好战者腓特烈'),
    ('R013461', 'Frederick II', '腓特烈二世', 1428, 1464, ELT, MON, 'probable', '4 January 1428 – 7 September 1464; sole holder of the electorate, the lands shared with his brothers', '1428年1月4日—1464年9月7日；独掌选侯位，领地与诸弟共治', 'Frederick the Gentle', '温和者腓特烈'),
    ('R013462', 'Ernest', '恩斯特', 1464, 1486, ELT, MON, 'probable', '7 September 1464 – 26 August 1486; ruled jointly with his brother Albert until the partition of 1485', '1464年9月7日—1486年8月26日；与其弟阿尔布雷希特共治至1485年分治'),
    ('R013463', 'Frederick III', '腓特烈三世', 1486, 1525, ELT, MON, 'probable', '26 August 1486 – 5 May 1525; protector of Luther', '1486年8月26日—1525年5月5日；路德之保护者', 'Frederick the Wise', '智者腓特烈'),
    ('R013464', 'John', '约翰', 1525, 1532, ELT, MON, 'probable', '5 May 1525 – 16 August 1532', '1525年5月5日—1532年8月16日', 'John the Steadfast', '坚定者约翰'),
    ('R013465', 'John Frederick I', '约翰·腓特烈一世', 1532, 1547, ELT, MON, 'probable', '16 August 1532 – 19 May 1547 (Capitulation of Wittenberg)', '1532年8月16日—1547年5月19日（维滕贝格投降协定）', 'John Frederick the Magnanimous', '宽宏者约翰·腓特烈'),
    ('R013466', 'Maurice', '莫里茨', 1547, 1553, ELT, MON, 'probable', 'elector from 4 June 1547, d. 9 July 1553', '1547年6月4日起为选帝侯，1553年7月9日卒'),
    ('R013467', 'Augustus', '奥古斯特', 1553, 1586, ELT, MON, 'probable', '9 July 1553 – 11 February 1586', '1553年7月9日—1586年2月11日'),
    ('R013468', 'Christian I', '克里斯蒂安一世', 1586, 1591, ELT, MON, 'probable', '11 February 1586 – 25 September 1591', '1586年2月11日—1591年9月25日'),
    ('R013469', 'Christian II', '克里斯蒂安二世', 1591, 1611, ELT, MON, 'probable', '25 September 1591 – 23 June 1611; of age September 1601', '1591年9月25日—1611年6月23日；1601年9月成年'),
    ('', 'Frederick William I of Saxe-Weimar', '萨克森-魏玛的腓特烈·威廉一世', 1591, 1601, REGT, REG, 'probable', 'administrator of the electorate for the minor Christian II, with the electress dowager Sophie and John George of Brandenburg', '为未成年之克里斯蒂安二世管理选侯国，与选侯遗孀索菲及勃兰登堡的约翰·格奥尔格共同摄政'),
    ('R013470', 'John George I', '约翰·格奥尔格一世', 1611, 1656, ELT, MON, 'probable', '23 June 1611 – 8 October 1656', '1611年6月23日—1656年10月8日'),
    ('R013471', 'John George II', '约翰·格奥尔格二世', 1656, 1680, ELT, MON, 'probable', '8 October 1656 – 22 August 1680', '1656年10月8日—1680年8月22日'),
    ('R013472', 'John George III', '约翰·格奥尔格三世', 1680, 1691, ELT, MON, 'probable', '22 August 1680 – 12 September 1691', '1680年8月22日—1691年9月12日'),
    ('R013473', 'John George IV', '约翰·格奥尔格四世', 1691, 1694, ELT, MON, 'probable', '12 September 1691 – 27 April 1694', '1691年9月12日—1694年4月27日'),
    ('R013474', 'Frederick Augustus I', '腓特烈·奥古斯特一世', 1694, 1733, ELT, MON, 'probable', '27 April 1694 – 1 February 1733; King of Poland as Augustus II (1697–1706, 1709–1733)', '1694年4月27日—1733年2月1日；以奥古斯特二世为波兰国王（1697—1706、1709—1733年）', 'Augustus II the Strong', '强力王奥古斯特二世'),
    ('R013475', 'Frederick Augustus II', '腓特烈·奥古斯特二世', 1733, 1763, ELT, MON, 'probable', '1 February 1733 – 5 October 1763; King of Poland as Augustus III', '1733年2月1日—1763年10月5日；以奥古斯特三世为波兰国王', 'Augustus III', '奥古斯特三世'),
    ('R013476', 'Frederick Christian', '腓特烈·克里斯蒂安', 1763, 1763, ELT, MON, 'probable', '5 October – 17 December 1763', '1763年10月5日—12月17日'),
    ('R013477', 'Frederick Augustus III', '腓特烈·奥古斯特三世', 1763, 1806, ELT, MON, 'probable', '17 December 1763 – 20 December 1806 as elector; then king as Frederick Augustus I', '1763年12月17日—1806年12月20日为选帝侯；其后以腓特烈·奥古斯特一世为国王', 'Frederick Augustus I', '腓特烈·奥古斯特一世'),
    ('', 'Prince Xavier of Saxony', '萨克森亲王克萨韦尔', 1763, 1768, REGT, REG, 'probable', 'regent for Frederick Augustus III from 17 December 1763 to 15 September 1768, with the electress dowager Maria Antonia', '1763年12月17日至1768年9月15日与选侯遗孀玛丽亚·安东尼娅共为腓特烈·奥古斯特三世摄政'),
    ('R016825', 'Frederick Augustus I', '腓特烈·奥古斯特一世', 1806, 1813, KING, MON, 'probable', 'king from 20 December 1806 (WorldStatesmen: 11 December) to his capture after Leipzig (19 October 1813); Duke of Warsaw 1807–1813', '1806年12月20日（WorldStatesmen作12月11日）起为国王，至莱比锡战役后被俘（1813年10月19日）；1807—1813年兼华沙公爵', 'Frederick Augustus III', '腓特烈·奥古斯特三世'),
    ('R023993', 'Frederick Augustus I', '腓特烈·奥古斯特一世', 1815, 1827, KING, MON, 'probable', 'restored by the Congress of Vienna (June 1815), d. 5 May 1827', '依维也纳会议复位（1815年6月），1827年5月5日卒', 'Frederick Augustus III', '腓特烈·奥古斯特三世'),
    ('R016826', 'Anthony', '安东', 1827, 1836, KING, MON, 'probable', '5 May 1827 – 6 June 1836', '1827年5月5日—1836年6月6日', 'Anthony the Kind', '仁慈者安东'),
    ('', 'Frederick Augustus', '腓特烈·奥古斯特', 1830, 1836, REGT, REG, 'probable', 'Prince Co-Regent (Mitregent) with King Anthony from 1 September 1830; king as Frederick Augustus II from 1836', '1830年9月1日起为与安东国王共治之摄政亲王；1836年起以腓特烈·奥古斯特二世为国王'),
    ('R016827', 'Frederick Augustus II', '腓特烈·奥古斯特二世', 1836, 1854, KING, MON, 'probable', '6 June 1836 – 9 August 1854', '1836年6月6日—1854年8月9日'),
    ('R016828', 'John', '约翰', 1854, 1867, KING, MON, 'probable', 'from 9 August 1854 (to 1873; to 1867 here, the end of the polity)', '1854年8月9日起（至1873年；本库止于1867年政权终止）'),
    ('', 'Bernhard von Lindenau', '贝恩哈德·冯·林德瑙', 1831, 1843, MP, HOG, 'probable', 'chairman of the Gesamtministerium under the constitution from 1 December 1831 (head of the ministry from 13 September 1830, WorldStatesmen) to September 1843', '1831年12月1日起依宪法任总内阁主席（WorldStatesmen：1830年9月13日起领导内阁），至1843年9月'),
    ('', 'Julius Traugott von Könneritz', '尤利乌斯·特劳戈特·冯·克内里茨', 1843, 1848, MP, HOG, 'probable', 'chairman of the Gesamtministerium, September 1843 – 13 March 1848', '总内阁主席，1843年9月—1848年3月13日'),
    ('', 'Alexander Braun', '亚历山大·布劳恩', 1848, 1849, MP, HOG, 'probable', 'minister-president of the March ministry, 16 March 1848 – 24 February 1849', '三月内阁首相，1848年3月16日—1849年2月24日'),
    ('', 'Gustav Friedrich Held', '古斯塔夫·弗里德里希·黑尔德', 1849, 1849, MP, HOG, 'probable', '24 February – 2 May 1849', '1849年2月24日—5月2日'),
    ('', 'Ferdinand von Zschinsky', '斐迪南·冯·齐因斯基', 1849, 1858, MP, HOG, 'probable', '2 May 1849 – 28 October 1858; the May Uprising\'s provisional government (3–9 May 1849) left out', '1849年5月2日—1858年10月28日；五月起义之临时政府（1849年5月3—9日）不列'),
    ('', 'Friedrich Ferdinand von Beust', '弗里德里希·斐迪南·冯·博伊斯特', 1858, 1866, MP, HOG, 'probable', '28 October 1858 – 15 August 1866', '1858年10月28日—1866年8月15日'),
    ('', 'Johann Paul von Falkenstein', '约翰·保罗·冯·法尔肯施泰因', 1866, 1867, MP, HOG, 'probable', 'from October 1866 (to 1871; to 1867 here)', '1866年10月起（至1871年；本库止于1867年）')],
    W + ';' + TSAX + ';' + WSG, LS)

LBR = ('enwiki "List of margraves and electors of Brandenburg"', '英文维基“勃兰登堡边区伯与选帝侯列表”')
RUN(BRA, [
    ('R024232', 'Louis II', '路德维希二世', 1356, 1365, ELT, MON, 'probable', 'margrave from 1351 jointly with his brother Otto; elector by the Golden Bull; d. 17 May 1365', '1351年起与其弟奥托共为边区伯；依金玺诏书为选帝侯；1365年5月17日卒', 'Louis the Roman', '罗马人路德维希'),
    ('R024233', 'Otto V', '奥托五世', 1365, 1373, ELT, MON, 'probable', 'sole elector 1365–1373; sold Brandenburg to Charles IV (Treaty of Fürstenwalde, 1373)', '1365—1373年独任选帝侯；将勃兰登堡售予查理四世（1373年菲尔斯滕瓦尔德条约）', 'Otto the Lazy', '懒汉奥托'),
    ('R024234', 'Wenceslaus', '瓦茨拉夫', 1373, 1378, ELT, MON, 'probable', '2 October 1373 – 29 November 1378; a minor, the march administered by his father Charles IV', '1373年10月2日—1378年11月29日；未成年，边区由其父查理四世管理'),
    ('R024235', 'Sigismund', '西吉斯蒙德', 1378, 1388, ELT, MON, 'probable', '29 November 1378 – 1388; pawned the march to his cousin Jobst', '1378年11月29日—1388年；将边区典押予其堂兄约布斯特'),
    ('R024236', 'Jobst', '约布斯特', 1388, 1411, ELT, MON, 'probable', '1388 – 16 January 1411, holder of the march in pawn', '1388年—1411年1月16日，以典押据有边区', 'Jobst of Moravia', '摩拉维亚的约布斯特'),
    ('R024237', 'Sigismund', '西吉斯蒙德', 1411, 1415, ELT, MON, 'probable', '16 January 1411 – 30 April 1415, second tenure; Frederick of Hohenzollern governor from 1411', '1411年1月16日—1415年4月30日，第二任；1411年起霍亨索伦的腓特烈任总督'),
    ('R024238', 'Frederick I', '腓特烈一世', 1415, 1440, ELT, MON, 'probable', 'enfeoffed 30 April 1415 (invested 1417), d. 20 September 1440; left the margraviate to his son John 1426', '1415年4月30日受封（1417年授职），1440年9月20日卒；1426年将边区交其子约翰'),
    ('R024239', 'Frederick II', '腓特烈二世', 1440, 1471, ELT, MON, 'probable', '20 September 1440 – 10 February 1471 (the legacy row had 1470)', '1440年9月20日—1471年2月10日（旧数据作1470年）', 'Frederick Irontooth', '铁牙腓特烈'),
    ('R024240', 'Albert III', '阿尔布雷希特三世', 1471, 1486, ELT, MON, 'probable', '10 February 1471 – 11 March 1486 (the legacy row had 1470)', '1471年2月10日—1486年3月11日（旧数据作1470年）', 'Albert Achilles', '阿尔布雷希特·阿喀琉斯'),
    ('R024241', 'John', '约翰', 1486, 1499, ELT, MON, 'probable', '11 March 1486 – 9 January 1499', '1486年3月11日—1499年1月9日', 'John Cicero', '西塞罗约翰'),
    ('R024242', 'Joachim I', '约阿希姆一世', 1499, 1535, ELT, MON, 'probable', '9 January 1499 – 11 July 1535', '1499年1月9日—1535年7月11日', 'Joachim Nestor', '约阿希姆·涅斯托尔'),
    ('R024243', 'Joachim II', '约阿希姆二世', 1535, 1571, ELT, MON, 'probable', '11 July 1535 – 3 January 1571; introduced the Lutheran Reformation (1539)', '1535年7月11日—1571年1月3日；推行路德宗宗教改革（1539年）', 'Joachim Hector', '约阿希姆·赫克托尔'),
    ('R024244', 'John George', '约翰·格奥尔格', 1571, 1598, ELT, MON, 'probable', '3 January 1571 – 8 January 1598', '1571年1月3日—1598年1月8日'),
    ('R024245', 'Joachim Frederick', '约阿希姆·腓特烈', 1598, 1608, ELT, MON, 'probable', '8 January 1598 – 18 July 1608', '1598年1月8日—1608年7月18日'),
    ('R024246', 'John Sigismund', '约翰·西吉斯蒙德', 1608, 1619, ELT, MON, 'probable', '18 July 1608 – 3 November 1619 (abdicated); inherited the Duchy of Prussia (1618)', '1608年7月18日—1619年11月3日（退位）；继承普鲁士公国（1618年）'),
    ('R024247', 'George William', '格奥尔格·威廉', 1619, 1640, ELT, MON, 'probable', '3 November 1619 – 1 December 1640', '1619年11月3日—1640年12月1日'),
    ('R024248', 'Frederick William', '腓特烈·威廉', 1640, 1688, ELT, MON, 'probable', '1 December 1640 – 29 April 1688', '1640年12月1日—1688年4月29日', 'the Great Elector', '大选帝侯'),
    ('R024249', 'Frederick III', '腓特烈三世', 1688, 1701, ELT, MON, 'probable', 'from 29 April 1688; King in Prussia as Frederick I from 18 January 1701, elector until his death (1713)', '1688年4月29日起；1701年1月18日起以腓特烈一世为“在普鲁士的国王”，任选帝侯至去世（1713年）', 'Frederick I', '腓特烈一世')],
    W + ';' + TBRA, LBR)

LPR = ('enwiki "List of monarchs of Prussia"', '英文维基“普鲁士君主列表”')
RUN(PRU, [
    ('R015254', 'Albert', '阿尔布雷希特', 1525, 1568, DUKE, MON, 'probable', '10 April 1525 – 20 March 1568', '1525年4月10日—1568年3月20日'),
    ('R015255', 'Albert Frederick', '阿尔布雷希特·弗里德里希', 1568, 1618, DUKE, MON, 'probable', '20 March 1568 – 27 August 1618; mentally ill from 1572, under regents', '1568年3月20日—1618年8月27日；1572年起患精神疾病，由摄政治理'),
    ('', 'George Frederick of Brandenburg-Ansbach', '勃兰登堡-安斯巴赫的格奥尔格·弗里德里希', 1578, 1603, REGT, REG, 'probable', 'regent of Prussia from 1577/1578 to his death (25 April 1603)', '1577/1578年起为普鲁士摄政，至去世（1603年4月25日）'),
    ('', 'Joachim Frederick', '约阿希姆·腓特烈', 1605, 1608, REGT, REG, 'probable', 'Elector of Brandenburg; regent of Prussia by Sigismund III\'s agreement (1605) to his death (18 July 1608)', '勃兰登堡选帝侯；依西吉斯蒙德三世之协议（1605年）为普鲁士摄政，至去世（1608年7月18日）'),
    ('', 'John Sigismund', '约翰·西吉斯蒙德', 1611, 1618, REGT, REG, 'probable', 'Elector of Brandenburg; regent of Prussia by the Treaty of Warsaw (1611), duke from 1618', '勃兰登堡选帝侯；依华沙条约（1611年）为普鲁士摄政，1618年起为公爵'),
    ('R015256', 'John Sigismund', '约翰·西吉斯蒙德', 1618, 1619, DUKE, MON, 'probable', '27 August 1618 – 23 December 1619; also Elector of Brandenburg', '1618年8月27日—1619年12月23日；兼勃兰登堡选帝侯'),
    ('R015257', 'George William', '格奥尔格·威廉', 1619, 1640, DUKE, MON, 'probable', '23 December 1619 – 1 December 1640; also Elector of Brandenburg', '1619年12月23日—1640年12月1日；兼勃兰登堡选帝侯'),
    ('R015258', 'Frederick William', '腓特烈·威廉', 1640, 1688, DUKE, MON, 'probable', '1 December 1640 – 29 April 1688; sovereign duke from 1657', '1640年12月1日—1688年4月29日；1657年起为主权公爵', 'the Great Elector', '大选帝侯'),
    ('R015259', 'Frederick III', '腓特烈三世', 1688, 1701, DUKE, MON, 'probable', 'duke from 29 April 1688 to his coronation as king (18 January 1701)', '1688年4月29日起为公爵，至加冕为国王（1701年1月18日）', 'Frederick I', '腓特烈一世'),
    ('R016126', 'Frederick I', '腓特烈一世', 1701, 1713, KING, MON, 'probable', 'King in Prussia from 18 January 1701, d. 25 February 1713', '1701年1月18日起为“在普鲁士的国王”，1713年2月25日卒', 'Frederick III', '腓特烈三世'),
    ('R016127', 'Frederick William I', '腓特烈·威廉一世', 1713, 1740, KING, MON, 'probable', '25 February 1713 – 31 May 1740', '1713年2月25日—1740年5月31日', 'the Soldier King', '士兵国王'),
    ('R016128', 'Frederick II', '腓特烈二世', 1740, 1786, KING, MON, 'probable', '31 May 1740 – 17 August 1786; King of Prussia from 1772', '1740年5月31日—1786年8月17日；1772年起称普鲁士国王', 'Frederick the Great', '腓特烈大王'),
    ('R016129', 'Frederick William II', '腓特烈·威廉二世', 1786, 1797, KING, MON, 'probable', '17 August 1786 – 16 November 1797', '1786年8月17日—1797年11月16日'),
    ('R016130', 'Frederick William III', '腓特烈·威廉三世', 1797, 1840, KING, MON, 'probable', '16 November 1797 – 7 June 1840', '1797年11月16日—1840年6月7日'),
    ('R016131', 'Frederick William IV', '腓特烈·威廉四世', 1840, 1861, KING, MON, 'probable', '7 June 1840 – 2 January 1861; incapacitated from 1857', '1840年6月7日—1861年1月2日；1857年起丧失理政能力'),
    ('', 'William', '威廉', 1858, 1861, REGT, REG, 'probable', 'Prince of Prussia, regent for his brother from 7 October 1858; king from 2 January 1861', '普鲁士亲王，1858年10月7日起为其兄摄政；1861年1月2日起为国王'),
    ('R016132', 'William I', '威廉一世', 1861, 1867, KING, MON, 'probable', 'from 2 January 1861 (to 1888; to 1867 here, the end of the polity)', '1861年1月2日起（至1888年；本库止于1867年政权终止）'),
    ('', 'Adolf Heinrich von Arnim-Boitzenburg', '阿道夫·海因里希·冯·阿尼姆-博伊岑堡', 1848, 1848, MP, HOG, 'probable', 'first minister-president, 19–29 March 1848', '首任首相，1848年3月19—29日'),
    ('', 'Ludolf Camphausen', '卢多尔夫·康普豪森', 1848, 1848, MP, HOG, 'probable', '29 March – 20 June 1848', '1848年3月29日—6月20日'),
    ('', 'Rudolf von Auerswald', '鲁道夫·冯·奥尔斯瓦尔德', 1848, 1848, MP, HOG, 'probable', '25 June – 8 September 1848 (WorldStatesmen: to 21 September)', '1848年6月25日—9月8日（WorldStatesmen作至9月21日）'),
    ('', 'Ernst von Pfuel', '恩斯特·冯·普菲尔', 1848, 1848, MP, HOG, 'probable', '21 September – 1 November 1848', '1848年9月21日—11月1日'),
    ('', 'Friedrich Wilhelm von Brandenburg', '弗里德里希·威廉·冯·勃兰登堡', 1848, 1850, MP, HOG, 'probable', '2 November 1848 – his death on 6 November 1850; Ladenberg acting for under a month (left out)', '1848年11月2日—1850年11月6日去世；拉登贝格代理不足一月（不列）'),
    ('', 'Otto Theodor von Manteuffel', '奥托·特奥多尔·冯·曼陀菲尔', 1850, 1858, MP, HOG, 'probable', '9 December 1850 (WorldStatesmen: 19 December) – 6 November 1858', '1850年12月9日（WorldStatesmen作12月19日）—1858年11月6日'),
    ('', 'Karl Anton of Hohenzollern', '霍亨索伦的卡尔·安东', 1858, 1862, MP, HOG, 'probable', '6 November 1858 – 12 March 1862; the New Era ministry', '1858年11月6日—1862年3月12日；“新时代”内阁'),
    ('', 'Adolf zu Hohenlohe-Ingelfingen', '阿道夫·楚·霍恩洛厄-英格尔芬根', 1862, 1862, MP, HOG, 'probable', '17 March – 23 September 1862', '1862年3月17日—9月23日'),
    ('', 'Otto von Bismarck', '奥托·冯·俾斯麦', 1862, 1867, MP, HOG, 'probable', 'from 23 September 1862 (to 1873, again 1873–1890; to 1867 here)', '1862年9月23日起（至1873年，1873—1890年再任；本库止于1867年）')],
    W + ';' + TBRA + ';' + WSG, LPR)

LHA = ('enwiki "Electorate of Hanover" and "Kingdom of Hanover"', '英文维基“汉诺威选侯国”与“汉诺威王国”')
RUN(HAN, [
    ('R016104', 'Ernest Augustus', '恩斯特·奥古斯特', 1692, 1698, ELT, MON, 'probable', 'elector from 19 December 1692, d. 2 February 1698', '1692年12月19日起为选帝侯，1698年2月2日卒'),
    ('R016105', 'George I', '乔治一世', 1698, 1727, ELT, MON, 'probable', '2 February 1698 – 22 June 1727; King of Great Britain from 1714', '1698年2月2日—1727年6月22日；1714年起兼大不列颠国王', 'George Louis', '格奥尔格·路德维希'),
    ('R016106', 'George II', '乔治二世', 1727, 1760, ELT, MON, 'probable', '22 June 1727 – 25 October 1760', '1727年6月22日—1760年10月25日', 'George Augustus', '格奥尔格·奥古斯特'),
    ('R016107', 'George III', '乔治三世', 1760, 1803, ELT, MON, 'probable', 'from 25 October 1760; never recognised the Convention of Artlenburg (1803) or the loss of Hanover', '1760年10月25日起；始终未承认阿尔滕堡协定（1803年）与汉诺威之丧失'),
    ('R023994', 'George III', '乔治三世', 1813, 1814, ELT, MON, 'probable', 'restored as elector 6 November 1813; king from 12 October 1814', '1813年11月6日复为选帝侯；1814年10月12日起为国王'),
    ('R016987', 'George III', '乔治三世', 1814, 1820, KING, MON, 'probable', 'King of Hanover from 12 October 1814, d. 29 January 1820', '1814年10月12日起为汉诺威国王，1820年1月29日卒'),
    ('', 'George, Prince Regent', '摄政王乔治', 1813, 1820, REGT, REG, 'probable', 'regent for his father George III (Prince Regent in Britain from 1811) until his accession on 29 January 1820', '为其父乔治三世摄政（1811年起为英国摄政王），至1820年1月29日即位'),
    ('R016988', 'George IV', '乔治四世', 1820, 1830, KING, MON, 'probable', '29 January 1820 – 26 January 1830', '1820年1月29日—1830年1月26日'),
    ('R016989', 'William IV', '威廉四世', 1830, 1837, KING, MON, 'probable', '26 January 1830 – 20 June 1837', '1830年1月26日—1837年6月20日'),
    ('', 'Prince Adolphus, Duke of Cambridge', '剑桥公爵阿道弗斯王子', 1816, 1837, GG, GGR, 'probable', 'governor-general from 24 October 1816 (viceroy from 22 February 1831) to 20 June 1837; military governor from 1813', '1816年10月24日起任总督（1831年2月22日起称副王），至1837年6月20日；1813年起任军事总督'),
    ('R016990', 'Ernest Augustus', '恩斯特·奥古斯特', 1837, 1851, KING, MON, 'probable', '20 June 1837 – 18 November 1851', '1837年6月20日—1851年11月18日'),
    ('R016991', 'George V', '格奥尔格五世', 1851, 1866, KING, MON, 'probable', '18 November 1851 – 20 September 1866 (annexation); in exile from June 1866', '1851年11月18日—1866年9月20日（被吞并）；1866年6月起流亡'),
    ('', 'Alexander Levin von Bennigsen', '亚历山大·莱文·冯·本尼希森', 1848, 1850, MP, HOG, 'probable', 'minister-president 28 March 1848 – 28 October 1850', '1848年3月28日—1850年10月28日任首相'),
    ('', 'Alexander von Münchhausen', '亚历山大·冯·明希豪森', 1850, 1851, MP, HOG, 'probable', '28 October 1850 – 22 November 1851', '1850年10月28日—1851年11月22日'),
    ('', 'Eduard von Schele', '爱德华·冯·舍勒', 1851, 1853, MP, HOG, 'probable', '22 November 1851 – 21 November 1853', '1851年11月22日—1853年11月21日'),
    ('', 'Eduard von Lütcken', '爱德华·冯·吕特肯', 1853, 1855, MP, HOG, 'probable', '21 November 1853 – 29 July 1855', '1853年11月21日—1855年7月29日'),
    ('', 'Eduard von Kielmansegg', '爱德华·冯·基尔曼斯埃格', 1855, 1862, MP, HOG, 'probable', '29 July 1855 – 10 December 1862', '1855年7月29日—1862年12月10日'),
    ('', 'Wilhelm von Hammerstein-Loxten', '威廉·冯·哈默施泰因-洛克斯滕', 1862, 1865, MP, HOG, 'probable', '10 December 1862 – 21 October 1865', '1862年12月10日—1865年10月21日'),
    ('', 'Julius Bacmeister', '尤利乌斯·巴克迈斯特', 1865, 1866, MP, HOG, 'probable', '21 October 1865 – 28 June 1866', '1865年10月21日—1866年6月28日')],
    W + ';' + WSH, LHA)
LEFT = LEG_RIDS - USED
assert not LEFT, sorted(LEFT)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows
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
# Saxony
A(SAX, 'government_type', 'gov.mon', '', N_, 1831, T, 'Hereditary electorate (kingdom from 1806) with the estates (Landtag) of the electorate', '世袭选侯国（1806年起为王国），设选侯国等级会议')
A(SAX, 'government_type', 'gov.mon.constitutional', '', 1831, N_, F, 'Constitutional monarchy under the constitution of 4 September 1831 (two-chamber Landtag, a ministry under a chairman)', '依1831年9月4日宪法之君主立宪国（两院制邦议会，内阁设主席）')
A(SAX, 'religion', CATH, 'official', N_, 1527, F, 'Catholicism until the Lutheran church order and visitation of 1527', '天主教，至1527年路德宗教会条例与巡视止')
A(SAX, 'religion', PROT, 'official', 1527, N_, T, 'Lutheran state church from 1527; the electors and kings Catholic from Augustus the Strong\'s conversion (1697), the country Lutheran', '1527年起为路德宗国家教会；自强力王奥古斯特改宗（1697年）起选帝侯与国王为天主教徒，国家仍为路德宗')
A(SAX, 'language', 'lang.german', 'official', N_, N_, T, 'German (the Saxon chancery language)', '德语（萨克森文书院用语）')
A(SAX, 'language', 'lang.latin', 'official', N_, 1806, F, 'Latin of the church, the universities and imperial business', '教会、大学与帝国事务之拉丁语')
A(SAX, 'ethnic_group', 'eth.german', 'ruling', N_, N_, T, 'Germans; Sorbs in Lusatia (from 1635)', '德意志人；卢萨蒂亚（1635年起）有索布人')
A(SAX, 'capital', 'place.wittenberg', 'seat', N_, 1547, F, 'Wittenberg, the Ascanian and Ernestine residence (with Torgau)', '维滕贝格，阿斯坎尼家族与埃内斯特系之驻地（另有托尔高）')
A(SAX, 'capital', 'place.dresden', 'seat', 1547, N_, T, 'Dresden, the Albertine residence', '德累斯顿，阿尔贝特系之驻地')
# Brandenburg
A(BRA, 'government_type', 'gov.mon', '', N_, N_, T, 'Hereditary electorate (primogeniture by the Dispositio Achillea, 1473) with the estates of the march', '世袭选侯国（依1473年阿喀琉斯处置令行长子继承），设边区等级会议')
A(BRA, 'religion', CATH, 'official', N_, 1539, T, 'Catholicism until Joachim II\'s reformation', '天主教，至约阿希姆二世之宗教改革止')
A(BRA, 'religion', PROT, 'official', 1539, N_, F, 'Lutheran from 1539; the electors Reformed from John Sigismund\'s conversion (1613)', '1539年起为路德宗；自约翰·西吉斯蒙德改宗（1613年）起选帝侯为归正宗')
A(BRA, 'language', 'lang.german', 'official', N_, N_, T, 'German (Low German, then High German in the chancery)', '德语（低地德语，后文书院用高地德语）')
A(BRA, 'language', 'lang.latin', 'official', N_, N_, F, 'Latin of the church and the charters', '教会与特许状之拉丁语')
A(BRA, 'ethnic_group', 'eth.german', 'ruling', N_, N_, T, 'Germans; Huguenot settlers after the Edict of Potsdam (1685)', '德意志人；波茨坦敕令（1685年）后有胡格诺派移民')
A(BRA, 'capital', 'place.brandenburg_havel', 'seat', N_, 1417, F, 'Brandenburg an der Havel and Tangermünde (Charles IV\'s residence)', '哈弗尔河畔勃兰登堡与唐格明德（查理四世之驻地）')
A(BRA, 'capital', 'place.berlin', 'seat', 1417, N_, T, 'Berlin-Cölln, the Hohenzollern residence from 1417 (the palace from 1451)', '柏林-科恩，1417年起为霍亨索伦家族驻地（1451年起有宫殿）')
# Prussia
A(PRU, 'government_type', 'gov.mon', '', N_, 1848, T, 'Hereditary duchy with the Prussian estates; from 1701 an absolutist kingdom with the General Directory (1723)', '世袭公国，设普鲁士等级会议；1701年起为设总执行局（1723年）之专制王国')
A(PRU, 'government_type', 'gov.mon.constitutional', '', 1848, N_, F, 'Constitutional monarchy under the constitution of 1848/1850 (three-class franchise); a minister-president from March 1848', '依1848/1850年宪法之君主立宪国（三级选举制）；1848年3月起设首相')
A(PRU, 'religion', PROT, 'official', N_, N_, T, 'Lutheran from 1525; the kings Reformed, the Prussian Union of churches (1817)', '1525年起为路德宗；国王为归正宗，普鲁士联合教会（1817年）')
A(PRU, 'language', 'lang.german', 'official', N_, N_, T, 'German', '德语')
A(PRU, 'ethnic_group', 'eth.german', 'ruling', N_, N_, T, 'Germans; Poles, Lithuanians and Masurians in the east, Poles in the partition lands', '德意志人；东部有波兰人、立陶宛人与马祖里人，瓜分所得之地有波兰人')
A(PRU, 'capital', 'place.konigsberg', 'seat', N_, 1701, T, 'Königsberg, the ducal residence', '柯尼斯堡，公爵驻地')
A(PRU, 'capital', 'place.berlin', 'seat', 1701, N_, F, 'Berlin, the royal residence and seat of government', '柏林，王室驻地与政府所在')
# Hanover
A(HAN, 'government_type', 'gov.mon', '', N_, 1848, T, 'Hereditary electorate, from 1814 a kingdom; ruled through the privy council and from 1816 a governor-general; the constitutions of 1819, 1833 and 1840 kept the monarchic principle', '世袭选侯国，1814年起为王国；经枢密院及1816年起之总督施政；1819、1833与1840年诸宪法保留君主原则')
A(HAN, 'government_type', 'gov.mon.constitutional', '', 1848, N_, F, 'Constitutional monarchy with a ministry responsible to the estates under the law of 5 September 1848; curtailed by George V (1855)', '依1848年9月5日法律之君主立宪国，内阁对等级会议负责；为格奥尔格五世所削弱（1855年）')
A(HAN, 'religion', PROT, 'official', N_, N_, T, 'Lutheran state church; Catholic Hildesheim and Osnabrück after 1803/1815', '路德宗国家教会；1803/1815年后有天主教之希尔德斯海姆与奥斯纳布吕克')
A(HAN, 'language', 'lang.german', 'official', N_, N_, T, 'German (Low German spoken)', '德语（口语为低地德语）')
A(HAN, 'ethnic_group', 'eth.german', 'ruling', N_, N_, T, 'Germans', '德意志人')
A(HAN, 'capital', 'place.hanover', 'seat', N_, N_, T, 'Hanover, the Leineschloss', '汉诺威，莱讷宫')

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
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
def DV(a, ay, aen, azh, p, py, pen, pzh, pm='estimate', pc='disputed', psrc=W):
    return MS(a, ay, 'derived', CLIO, 'disputed', aen, azh, p, py, pm, psrc, pc, pen, pzh)
EST = lambda yr, v, b_en, b_zh: (f'Population: estimate for {yr}, about {v} million ({b_en}).', f'人口：{yr}年估计，约{v}百万（{b_zh}）。')
AE_ = lambda yr, v, b_en, b_zh: (float(v), yr, f'Area: estimate for {yr}, about {v} thousand km² ({b_en}).', f'面积：{yr}年估计，约{v}千平方公里（{b_zh}）。')
RO = ('rough order of magnitude', '粗略量级')
MEAS = {
    SAX: [G(5.5, 1400, 'Electorate of Saxony', '1385–1428', 0.13, 1400, 'estimate', 'disputed', *EST(1400, '0.13', 'the Saxe-Wittenberg duchy; ' + RO[0], '萨克森-维滕贝格公国；' + RO[1])),
          E(*AE_(1450, '38', 'Saxe-Wittenberg with Meissen and, from 1440, Thuringia, the Wettin lands before the partition; Cliopatria draws none 1429–1486', '萨克森-维滕贝格加迈森及1440年起之图林根，分治前之韦廷领地；Cliopatria于1429—1486年无图'), 0.4, 1450, *EST(1450, '0.4', RO[0], RO[1])),
          G(34.0, 1510, 'Electorate of Saxony', '1502–1528', 0.42, 1510, 'estimate', 'disputed', *EST(1510, '0.42', 'the Ernestine electorate; ' + RO[0], '埃内斯特系选侯国；' + RO[1])),
          G(25.8, 1600, 'Electorate of Saxony', '1588–1618', 1.0, 1600, 'estimate', 'disputed', *EST(1600, '1.0', 'before the Thirty Years\' War; ' + RO[0], '三十年战争前；' + RO[1])),
          G(35.2, 1670, 'Electorate of Saxony', '1648–1682', 1.2, 1680, 'estimate', 'disputed', *EST(1680, '1.2', 'with the Lusatias, recovering after the war', '含卢萨蒂亚，战后恢复')),
          G(32.7, 1698, 'Electorate of Saxony', '1683–1699', 1.7, 1755, 'estimate', 'disputed', *EST(1755, '1.7', 'before the Seven Years\' War; ' + RO[0], '七年战争前；' + RO[1])),
          G(33.4, 1780, 'Electorate of Saxony', '1763–1790', 2.0, 1800, 'estimate', 'disputed', *EST(1800, '2.0', RO[0], RO[1])),
          G(18.2, 1820, 'Kingdom of Saxony', '1820–1865', 1.4, 1825, 'estimate', 'disputed', *EST(1825, '1.4', 'the reduced kingdom (the published area is about 15 thousand km²)', '缩减之王国（公布面积约15千平方公里）')),
          G(18.2, 1860, 'Kingdom of Saxony', '1820–1865', 2.337, 1864, 'census', 'probable', 'Population: census of 3 December 1864, 2.337 million (Statistisches Jahrbuch für das Deutsche Reich, 1880).', '人口：1864年12月3日普查，233.7万（《德意志帝国统计年鉴》，1880年）。', psrc=STJB80)],
    BRA: [DV(80.5, 1360, 'Area: derived, Cliopatria\'s "Margraviate of Brandenburg" 1344–1351 (80.5 thousand km², with the Neumark and Lusatia) assumed unchanged; Cliopatria draws none 1352–1384.', '面积：推算，假定Cliopatria 1344—1351年“Margraviate of Brandenburg”（80.5千平方公里，含新马克与卢萨蒂亚）不变；Cliopatria于1352—1384年无图。',
             0.3, 1360, *EST(1360, '0.3', RO[0], RO[1])),
          G(42.1, 1390, 'Margraviate of Brandenburg', '1385–1394', 0.32, 1390, 'estimate', 'disputed', *EST(1390, '0.32', RO[0], RO[1])),
          MS(42.3, 1510, 'gis', CLIO, 'probable', GA('Electorate of Brandenburg', '1492–1528', 42.3)[0], GA('Electorate of Brandenburg', '1492–1528', 42.3)[1],
             0.4, 1535, 'published', W, 'probable', 'Population: about 400,000 in 1535 (enwiki "Margraviate of Brandenburg", which gives 26,000 km² for the area).', '人口：1535年约40万（英文维基“勃兰登堡边区”，其面积作2.6万平方公里）。'),
          G(44.2, 1600, 'Electorate of Brandenburg', '1588–1611', 0.6, 1600, 'estimate', 'disputed', *EST(1600, '0.6', 'before the Thirty Years\' War; ' + RO[0], '三十年战争前；' + RO[1])),
          DV(49.0, 1625, 'Area: derived, Cliopatria\'s "Brandenburg-Prussia" 1619–1625 (87.5 thousand km²) less the Duchy of Prussia (38.5): Brandenburg with Cleves, Mark and Ravensberg (1614).', '面积：推算，Cliopatria 1619—1625年“Brandenburg-Prussia”（87.5千平方公里）减普鲁士公国（38.5）：勃兰登堡含克莱沃、马克与拉文斯贝格（1614年）。',
             0.55, 1640, *EST(1640, '0.55', 'after the war losses; ' + RO[0], '战争损失之后；' + RO[1])),
          DV(86.3, 1700, 'Area: derived, Cliopatria\'s "Brandenburg-Prussia" 1700–1717 (124.8 thousand km²) less the Duchy of Prussia (38.5): Brandenburg with Pomerania, Magdeburg, Halberstadt, Minden and the Rhenish lands.', '面积：推算，Cliopatria 1700—1717年“Brandenburg-Prussia”（124.8千平方公里）减普鲁士公国（38.5）：勃兰登堡含波美拉尼亚、马格德堡、哈尔伯施塔特、明登与莱茵诸地。',
             1.0, 1700, *EST(1700, '1.0', RO[0], RO[1]))],
    PRU: [G(38.5, 1600, 'Duchy of Prussia', '1526–1611', 0.4, 1600, 'estimate', 'disputed', *EST(1600, '0.4', RO[0], RO[1])),
          DV(38.5, 1640, 'Area: derived, Cliopatria\'s last "Duchy of Prussia" polygon (1612–1618, 38.5 thousand km²) assumed unchanged to 1657.', '面积：推算，假定Cliopatria最后之“Duchy of Prussia”多边形（1612—1618年，38.5千平方公里）至1657年不变。',
             0.45, 1640, *EST(1640, '0.45', 'spared the Thirty Years\' War; ' + RO[0], '免于三十年战争；' + RO[1])),
          DV(38.6, 1680, 'Area: derived, Cliopatria\'s last "Duchy of Prussia" polygon (1612–1618, 38.5 thousand km²) with Lauenburg-Bütow and Draheim (1657).', '面积：推算，Cliopatria最后之“Duchy of Prussia”多边形（1612—1618年，38.5千平方公里）加劳恩堡-比托与德拉海姆（1657年）。',
             0.6, 1700, *EST(1700, '0.6', 'before the plague of 1709', '1709年瘟疫前')),
          G(128.5, 1720, 'Kingdom of Prussia', '1713–1720', 1.5, 1713, 'published', 'disputed', 'Population: 1.5 million in 1713 (enwiki infobox, after Dwyer 2001).', '人口：1713年150万（英文维基信息框，据Dwyer 2001）。'),
          G(171.6, 1750, 'Kingdom of Prussia', '1748–1756', 4.5, 1756, 'published', 'disputed', 'Population: 4.5 million in 1756 (enwiki infobox, after Knapton 1971).', '人口：1756年450万（英文维基信息框，据Knapton 1971）。'),
          G(312.8, 1800, 'Kingdom of Prussia', '1797–1802', 8.7, 1797, 'published', 'probable', 'Population: 8.7 million in 1797 (enwiki infobox, after Dwyer 2001).', '人口：1797年870万（英文维基信息框，据Dwyer 2001）。'),
          E(*AE_(1816, '278', 'the ten provinces of 1815; Cliopatria\'s polygons after 1806 are fragments', '1815年之十省；Cliopatria 1806年后多边形残缺'), 10.349, 1816, 'Population: census of 1816, 10,349,031 (enwiki infobox).', '人口：1816年普查，10,349,031人（英文维基信息框）。', pm='census', pc='probable'),
          E(*AE_(1850, '279', 'as before, with Hohenzollern (1850)', '同前，含霍亨索伦（1850年）'), 16.3, 1849, *EST(1849, '16.3', 'the census series', '人口普查序列')),
          E(*AE_(1864, '280', 'before the annexations of 1866', '1866年吞并前'), 19.3, 1864, *EST(1864, '19.3', 'the census of 1864', '1864年普查'))],
    HAN: [G(23.8, 1713, 'Electorate of Hanover', '1713–1720', 0.55, 1700, 'estimate', 'disputed', *EST(1700, '0.55', RO[0], RO[1])),
          G(31.8, 1785, 'Electorate of Hanover', '1775–1795', 0.9, 1790, 'estimate', 'disputed', *EST(1790, '0.9', RO[0], RO[1])),
          DV(38.3, 1820, 'Area: derived, Cliopatria\'s "Kingdom of Hanover" 1840–1841 (38.3 thousand km²) assumed unchanged since the Congress of Vienna.', '面积：推算，假定Cliopatria 1840—1841年“Kingdom of Hanover”（38.3千平方公里）自维也纳会议以来不变。',
             1.4, 1821, *EST(1821, '1.4', RO[0], RO[1])),
          G(38.3, 1840, 'Kingdom of Hanover', '1840–1841', 1.76, 1848, 'estimate', 'disputed', *EST(1848, '1.76', RO[0], RO[1])),
          G(38.5, 1855, 'Kingdom of Hanover', '1842–1863', 1.93, 1864, 'estimate', 'disputed', *EST(1864, '1.93', 'the census of 1864', '1864年普查'))]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 6. events (§4a): phase boundaries explained (V35); existing events linked, not duplicated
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
mark('E04120', SAX, 'start'); mark('E04120', BRA, 'start')      # Golden Bull
mark('E03758', PRU, 'start')                                     # Treaty of Kraków (1525)
mark('E04047', SAX, ''); mark('E04047', BRA, '')                # Thirty Years' War
mark('E04049', SAX, PH_); mark('E04049', BRA, PH_)              # Peace of Westphalia
mark('E04124', SAX, '')                                          # Peace of Augsburg
mark('E04121', SAX, '')                                          # Hussite Wars
mark('E03834', SAX, ''); mark('E03834', PRU, ''); mark('E03834', HAN, '')   # Great Northern War
mark('E04127', PRU, PH_)                                         # War of the Austrian Succession (the First Silesian War, 1740)
mark('E03839', PRU, PH_)                                         # Partitions of Poland (1772)
mark('E04215', HAN, 'end')                                       # Austro-Prussian War
EVS = [
    ('Wettin investiture with Saxony (1423)', '韦廷家族受封萨克森（1423年）', 'evt.succession', 1423, 1423, [(SAX, 'party', PH_)],
     'After the Ascanian electors of Saxe-Wittenberg died out (1422), Emperor Sigismund enfeoffed Frederick the Warlike, margrave of Meissen, with the duchy and the electoral vote (6 January 1423) for his help against the Hussites.',
     '萨克森-维滕贝格之阿斯坎尼家族选帝侯绝嗣（1422年）后，皇帝西吉斯蒙德因迈森边区伯好战者腓特烈助战胡斯派，以公国与选侯票封授之（1423年1月6日）。', {'source': W + ';' + TSAX}),
    ('Treaty of Leipzig (1485)', '莱比锡条约（1485年）', 'evt.partition', 1485, 1485, [(SAX, 'party', PH_)],
     'The brothers Ernest and Albert divided the Wettin lands (11 November 1485): Ernest kept the electorate with Wittenberg and most of Thuringia, Albert took Meissen with Dresden and Leipzig.',
     '恩斯特与阿尔布雷希特兄弟分割韦廷家族领地（1485年11月11日）：恩斯特保有选侯国、维滕贝格与图林根大部，阿尔布雷希特得含德累斯顿与莱比锡之迈森。', {'source': W + ';' + TSAX}),
    ('Capitulation of Wittenberg', '维滕贝格投降协定', 'evt.treaty', 1547, 1547, [(SAX, 'party', PH_)],
     'After his defeat at Mühlberg in the Schmalkaldic War, Elector John Frederick I surrendered the electoral dignity and half his lands (19 May 1547); Charles V invested the Albertine Maurice (4 June 1547).',
     '施马尔卡尔登战争中于米尔贝格战败后，选帝侯约翰·腓特烈一世交出选侯资格与半数领地（1547年5月19日）；查理五世授予阿尔贝特系之莫里茨（1547年6月4日）。'),
    ('Election of Augustus II as King of Poland', '奥古斯特二世当选波兰国王', 'evt.succession', 1697, 1697, [(SAX, 'party', PH_), (POL, 'party', '')],
     'Elector Frederick Augustus I converted to Catholicism and was elected King of Poland as Augustus II (crowned 15 September 1697), beginning the Saxon–Polish union.',
     '选帝侯腓特烈·奥古斯特一世改宗天主教，以奥古斯特二世当选波兰国王（1697年9月15日加冕），萨克森—波兰联合由此开始。'),
    ('Seven Years\' War', '七年战争', 'evt.war', 1756, 1763, [(PRU, 'party', ''), (SAX, 'party', ''), (HAN, 'party', ''), (AUS, 'party', ''), (GBR, 'party', '')],
     'Frederick II invaded Saxony (1756) and fought Austria, France, Russia and Sweden with British and Hanoverian support; Saxony was occupied throughout; peace of Hubertusburg (1763).',
     '腓特烈二世入侵萨克森（1756年），在英国与汉诺威支持下与奥地利、法国、俄国与瑞典作战；萨克森全程被占领；胡贝图斯堡和约（1763年）。'),
    ('Treaty of Hubertusburg', '胡贝图斯堡和约', 'evt.treaty', 1763, 1763, [(SAX, 'party', PH_), (PRU, 'party', ''), (AUS, 'party', '')],
     'The peace between Prussia, Austria and Saxony (15 February 1763) left Silesia to Prussia and restored Saxony, ruined by the war, to its elector.',
     '普鲁士、奥地利与萨克森之和约（1763年2月15日）将西里西亚留归普鲁士，并将饱受战祸之萨克森归还其选帝侯。'),
    ('Treaty of Tilsit', '提尔西特条约', 'evt.treaty', 1807, 1807, [(PRU, 'party', PH_), (SAX, 'party', ''), (RUS, 'party', ''), (FRE, 'party', '')],
     'After Jena and Friedland, Napoleon\'s treaties with Russia and Prussia (7 and 9 July 1807) took half of Prussia\'s territory for the Kingdom of Westphalia and the Duchy of Warsaw under the King of Saxony.',
     '耶拿与弗里德兰战役后，拿破仑与俄国、普鲁士之条约（1807年7月7日与9日）割取普鲁士半数领土，设威斯特伐利亚王国及由萨克森国王统治之华沙公国。'),
    ('Battle of Leipzig', '莱比锡战役', 'evt.battle', 1813, 1813, [(SAX, 'party', 'end'), (PRU, 'party', ''), (HAN, 'affected', 'start'), (RUS, 'party', ''), (AUS, 'party', ''), (FRE, 'party', '')],
     'The allied armies defeated Napoleon (16–19 October 1813); the King of Saxony was taken prisoner and the electorate of Hanover was restored (6 November 1813).',
     '盟军击败拿破仑（1813年10月16—19日）；萨克森国王被俘，汉诺威选侯国复国（1813年11月6日）。'),
    ('Congress of Vienna', '维也纳会议', 'evt.congress', 1814, 1815, [(SAX, 'party', 'start'), (PRU, 'party', ''), (HAN, 'party', ''), (AUS, 'party', ''), (RUS, 'party', '')],
     'The powers redrew Europe after Napoleon (September 1814 – 9 June 1815): Prussia took two-fifths of Saxony and the Rhine provinces, Saxony\'s king was restored, Hanover became a kingdom (12 October 1814).',
     '列强于拿破仑之后重划欧洲（1814年9月—1815年6月9日）：普鲁士取得萨克森五分之二与莱茵诸省，萨克森国王复位，汉诺威升为王国（1814年10月12日）。'),
    ('Saxon Constitution of 1831', '1831年萨克森宪法', 'evt.constitution', 1831, 1831, [(SAX, 'party', PH_)],
     'After the unrest of 1830 King Anthony and the co-regent Frederick Augustus granted a constitution (4 September 1831) with a two-chamber Landtag and a responsible ministry.',
     '1830年动荡后，安东国王与摄政亲王腓特烈·奥古斯特颁布宪法（1831年9月4日），设两院制邦议会与负责内阁。'),
    ('Treaty of Fürstenwalde', '菲尔斯滕瓦尔德条约', 'evt.treaty', 1373, 1373, [(BRA, 'party', PH_)],
     'Emperor Charles IV bought the march of Brandenburg from the Wittelsbach elector Otto V (18 August 1373) for his son Wenceslaus, attaching it to the Bohemian crown.',
     '皇帝查理四世向维特尔斯巴赫家族选帝侯奥托五世购得勃兰登堡边区（1373年8月18日）予其子瓦茨拉夫，附属于波希米亚王冠。'),
    ('Hohenzollern investiture with Brandenburg', '霍亨索伦家族受封勃兰登堡', 'evt.succession', 1415, 1415, [(BRA, 'party', PH_)],
     'At the Council of Constance King Sigismund enfeoffed Frederick of Hohenzollern, burgrave of Nuremberg and his governor in the march since 1411, with Brandenburg and the electoral dignity (30 April 1415).',
     '康斯坦茨公会议期间西吉斯蒙德国王以勃兰登堡及选侯资格封授纽伦堡城堡伯爵、1411年起任边区总督之霍亨索伦的腓特烈（1415年4月30日）。', {'source': W + ';' + TBRA}),
    ('Reformation in Brandenburg', '勃兰登堡宗教改革', 'evt.religious', 1539, 1540, [(BRA, 'party', PH_)],
     'Elector Joachim II took communion in both kinds at Spandau (1 November 1539) and issued a Lutheran church order (1540).',
     '选帝侯约阿希姆二世于施潘道领受饼酒二形圣餐（1539年11月1日），并颁布路德宗教会条例（1540年）。'),
    ('Brandenburg succession in Prussia', '勃兰登堡继承普鲁士', 'evt.succession', 1618, 1618, [(BRA, 'party', PH_), (PRU, 'party', PH_)],
     'On the death of Duke Albert Frederick (27 August 1618) Elector John Sigismund of Brandenburg, his son-in-law and co-enfeoffed heir, succeeded as Duke of Prussia under Polish suzerainty.',
     '公爵阿尔布雷希特·弗里德里希去世（1618年8月27日）后，其女婿及共同受封继承人勃兰登堡选帝侯约翰·西吉斯蒙德在波兰宗主权下继为普鲁士公爵。'),
    ('Treaty of Wehlau', '韦劳条约', 'evt.treaty', 1657, 1657, [(PRU, 'party', PH_), (POL, 'party', '')],
     'In the Second Northern War John II Casimir recognised Frederick William\'s full sovereignty over the Duchy of Prussia (19 September 1657) in return for his alliance; confirmed at Bromberg (1657) and Oliva (1660).',
     '第二次北方战争中约翰二世·卡齐米日承认腓特烈·威廉对普鲁士公国之完全主权（1657年9月19日），以换取其结盟；经布龙贝格（1657年）与奥利瓦（1660年）确认。'),
    ('Coronation of Frederick I in Prussia', '腓特烈一世于普鲁士加冕', 'evt.succession', 1701, 1701, [(BRA, 'party', 'end'), (PRU, 'party', PH_)],
     'With the Emperor\'s consent, Elector Frederick III crowned himself King in Prussia at Königsberg (18 January 1701); Brandenburg and the other Hohenzollern lands were thereafter governed as one kingdom.',
     '经皇帝同意，选帝侯腓特烈三世于柯尼斯堡自加冕为“在普鲁士的国王”（1701年1月18日）；此后勃兰登堡与霍亨索伦其余领地作为一个王国治理。'),
    ('German revolutions of 1848–1849', '1848—1849年德意志革命', 'evt.revolution', 1848, 1849, [(PRU, 'party', PH_), (HAN, 'party', PH_), (SAX, 'party', '')],
     'The March revolutions brought liberal ministries and constitutions to the German states (Berlin, 18 March 1848; Hanover, 20 March; Saxony, 16 March) and the Frankfurt Parliament; the Dresden May Uprising (1849) was crushed with Prussian troops.',
     '三月革命为德意志诸邦带来自由派内阁与宪法（柏林1848年3月18日；汉诺威3月20日；萨克森3月16日）及法兰克福议会；德累斯顿五月起义（1849年）为普鲁士军队镇压。'),
    ('Prussian constitutional conflict', '普鲁士宪法冲突', 'evt.reform', 1862, 1866, [(PRU, 'party', PH_)],
     'The Landtag refused the army reform budget; William I appointed Bismarck (23 September 1862), who governed without an approved budget until the indemnity law after the victory of 1866.',
     '邦议会拒绝军制改革预算；威廉一世任命俾斯麦（1862年9月23日），后者无批准预算而施政，至1866年胜利后之赔偿法止。'),
    ('Constitution of the North German Confederation', '北德意志邦联宪法', 'evt.constitution', 1867, 1867, [(PRU, 'party', 'end'), (SAX, 'party', 'end')],
     'The federal constitution in force from 1 July 1867 united Prussia and the states north of the Main under the Prussian king as federal president, with a Reichstag and a federal chancellor.',
     '1867年7月1日生效之联邦宪法将普鲁士与美因河以北诸邦联合于普鲁士国王（联邦主席）之下，设帝国议会与联邦首相。'),
    ('Hanover\'s ninth electorate', '汉诺威之第九选侯位', 'evt.succession', 1692, 1692, [(HAN, 'party', 'start'), (HRE, 'party', '')],
     'Leopold I created a ninth electorate for Duke Ernest Augustus of Brunswick-Lüneburg-Calenberg (19 December 1692) for his help in the Nine Years\' War; the electoral college admitted it in 1708.',
     '利奥波德一世因不伦瑞克-吕讷堡-卡伦贝格公爵恩斯特·奥古斯特于九年战争中之援助为其设第九选侯位（1692年12月19日）；选帝侯团于1708年接纳。', {'source': W + ';' + WSH}),
    ('Hanoverian succession', '汉诺威王朝继承', 'evt.succession', 1714, 1714, [(HAN, 'party', PH_), (GBR, 'party', '')],
     'Under the Act of Settlement Elector George Louis succeeded Queen Anne as King George I of Great Britain (1 August 1714), beginning the personal union.',
     '依王位继承法，选帝侯格奥尔格·路德维希继安妮女王为大不列颠国王乔治一世（1714年8月1日），共主邦联由此开始。'),
    ('Convention of Artlenburg', '阿尔滕堡协定', 'evt.treaty', 1803, 1803, [(HAN, 'party', 'end'), ('P00904', 'party', '')],
     'After the French invasion under Mortier the Hanoverian army capitulated and was disbanded (5 July 1803); France occupied the electorate.',
     '莫尔捷率法军入侵后，汉诺威军队投降并被解散（1803年7月5日）；法国占领选侯国。', {'source': W + ';' + WSH}),
    ('End of the personal union of Britain and Hanover', '英国与汉诺威共主邦联之终结', 'evt.succession', 1837, 1837, [(HAN, 'party', PH_), (GBR, 'party', '')],
     'On the death of William IV (20 June 1837) Victoria succeeded in Britain, but the semi-Salic law of Hanover gave its crown to her uncle Ernest Augustus, Duke of Cumberland.',
     '威廉四世去世（1837年6月20日）后维多利亚继承英国王位，惟汉诺威之半萨利克法将其王冠归于其叔坎伯兰公爵恩斯特·奥古斯特。')]
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    links = [(p, r or 'affected', m) for p, r, m in links]
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)

# ------------------------------------------------------------------ 7. unions (U0031: the restored electorate was in the union from 1813)
for x in d.t['union_members']:
    if x['union_id'] == 'U0031' and x['polity_id'] == HAN and x['start'] == '1814':
        d._note('set_union_member', f'U0031;{HAN}', 'start 1814 -> 1813 (George III restored as elector, 6 November 1813)', W)
        x['start'] = '1813'; d._touch('union_members')

# ------------------------------------------------------------------ 8. administrations (W10)
for kw in [
        dict(name_en='French and Westphalian rule over Hanover (1803–1813)', name_zh='法国与威斯特伐利亚统治汉诺威（1803—1813年）', type='military_occupation', start=1803, end=1813,
             admin_polity_ids='P00904;' + FRE + ';' + PRU, native_polity_id=HAN, present_day_codes='DEU',
             note_en='French occupation from the Convention of Artlenburg (1803), Prussian occupation and annexation (1805–1806), a French government-general (1806–1810), then the Kingdom of Westphalia and the French departments (1810–1813), until the allied advance (October 1813).',
             note_zh='自阿尔滕堡协定（1803年）起之法国占领，普鲁士占领并吞并（1805—1806年），法国总督府（1806—1810年），继为威斯特伐利亚王国与法国诸省（1810—1813年），至盟军推进（1813年10月）止。'),
        dict(name_en='Allied government-general of Saxony (1813–1815)', name_zh='盟国萨克森总督府（1813—1815年）', type='military_occupation', start=1813, end=1815,
             admin_polity_ids=RUS + ';' + PRU, native_polity_id=SAX, present_day_codes='DEU',
             note_en='After Leipzig the allies governed Saxony through a Russian government-general under Prince Repnin (October 1813 – November 1814), then a Prussian one, until the king\'s return under the Vienna settlement (June 1815).',
             note_zh='莱比锡战役后盟国经列普宁亲王领导之俄国总督府（1813年10月—1814年11月）、继以普鲁士总督府统治萨克森，至国王依维也纳协议返国（1815年6月）止。')]:
    d.add_administration(certainty='probable', source=W + ';' + WSH, **kw)

# ------------------------------------------------------------------ 9. Cliopatria crosswalk (v0.21, checked 2026-11-19)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(SAX, 'Electorate of Saxony', 'same', 'Q156199', 'Snapshots 1363–1805 (5.5 to 35.2 thousand km²): Saxe-Wittenberg to 1428, the Wettin electorate from 1487; none 1429–1486', '快照1363—1805年（5.5至35.2千平方公里）：至1428年为萨克森-维滕贝格，1487年起为韦廷选侯国；1429—1486年无')
CW(SAX, 'Kingdom of Saxony', 'same', 'Q153015', 'Snapshots 1806–1870 (18.2 to 34.1 thousand km²); ours ends 1867', '快照1806—1870年（18.2至34.1千平方公里）；本库止于1867年')
CW(BRA, 'Margraviate of Brandenburg', 'same', 'Q148499', 'Snapshots 1260–1414 (30.2 to 80.5 thousand km²); ours from 1356 (the Golden Bull; nominal start 1157)', '快照1260—1414年（30.2至80.5千平方公里）；本库自1356年（金玺诏书；名义起始1157年）')
CW(BRA, 'Electorate of Brandenburg', 'same', 'Q148499', 'Snapshots 1422–1618 (41.0 to 44.3 thousand km²)', '快照1422—1618年（41.0至44.3千平方公里）')
CW(BRA, 'Brandenburg-Prussia', 'part', 'Q157367', 'The composite of the personal union, 1619–1720 (to 124.8 thousand km²); Brandenburg is its larger part to 1701', '共主邦联之合成实体，1619—1720年（至124.8千平方公里）；1701年前勃兰登堡为其较大部分')
CW(PRU, 'Duchy of Prussia', 'same', 'Q153091', 'Snapshots 1526–1618 (38.5 thousand km²)', '快照1526—1618年（38.5千平方公里）')
CW(PRU, 'Brandenburg-Prussia', 'part', 'Q157367', 'The composite of the personal union, 1619–1720; the duchy is its Prussian part to 1701 (date_check: the 1718–1720 polygon is a 1.7 thousand km² fragment)', '共主邦联之合成实体，1619—1720年；1701年前公国为其普鲁士部分（date_check：1718—1720年多边形为1.7千平方公里残片）')
CW(PRU, 'Kingdom of Prussia', 'same', 'Q27306', 'Snapshots 1702–1806 (123.0 to 345.6 thousand km²); the 1807–1863 polygons are fragments of 0.1 to 1.8 thousand km² (date_check, not used)', '快照1702—1806年（123.0至345.6千平方公里）；1807—1863年多边形为0.1至1.8千平方公里残片（date_check，未用）')
CW(HAN, 'Electorate of Hanover', 'same', 'Q706018', 'Snapshots 1709–1802 (23.8 to 47.7 thousand km²; 1757–1762 with occupied lands); ours from 1692', '快照1709—1802年（23.8至47.7千平方公里；1757—1762年含占领地）；本库自1692年')
CW(HAN, 'Kingdom of Hanover', 'same', 'Q164079', 'Snapshots 1803–1865 (32.0 to 38.5 thousand km²); the 1803–1804 polygon falls in our gap (date_check)', '快照1803—1865年（32.0至38.5千平方公里）；1803—1804年多边形落在本库中断期（date_check）')

# ------------------------------------------------------------------ 10. flags (§7c)
for pid, s, e, f, ev_, en, zh, cert, nen, nzh, src in [
        (SAX, 1356, 1813, 'State flag of Saxony before 1815.svg', 'attested', 'Banner of the Saxon arms', '萨克森纹章旗', 'probable',
         'The barry black-and-yellow banner with the green rue crown of the Ascanian and Wettin arms, used from at least the 14th century until the decree of 16 June 1815 (Flags of the World).',
         '阿斯坎尼与韦廷家族纹章之黑黄横条带绿色芸香冠旗，至少自14世纪使用至1815年6月16日法令（世界旗帜网）。', W + ';' + FOTWS),
        (SAX, 1815, 1867, 'Flagge Königreich Sachsen (1815-1918).svg', 'official', 'White-green flag of Saxony', '萨克森白绿旗', 'probable',
         'The white-green bicolour adopted by royal decree on 16 June 1815 (Flags of the World, after Ströhl 1897).', '依1815年6月16日王室法令采用之白绿双色旗（世界旗帜网，据Ströhl 1897）。', W + ';' + FOTWS),
        (PRU, 1701, 1750, 'Flag of the Kingdom of Prussia (1701-1750).svg', 'attested', 'State flag of Prussia (1701)', '普鲁士国旗（1701年）', 'probable',
         'White with the crowned black eagle holding sceptre and orb (Flags of the World; enwiki "Flag of Prussia"). The duchy\'s flag before 1701 is not recorded (no sourced contemporary use).', '白底饰持权杖与宝球之加冕黑鹰（世界旗帜网；英文维基“普鲁士旗帜”）。1701年前公国旗帜不予记录（无可考之同时代使用）。', W + ';' + FOTWP),
        (PRU, 1750, 1801, 'Flag of the Kingdom of Prussia (1750-1801).svg', 'attested', 'State flag of Prussia (1750)', '普鲁士国旗（1750年）', 'probable',
         'White with the crowned black eagle with the FR cipher, sword and sceptre (Flags of the World; enwiki "Flag of Prussia").', '白底饰带FR花押、剑与权杖之加冕黑鹰（世界旗帜网；英文维基“普鲁士旗帜”）。', W + ';' + FOTWP),
        (PRU, 1801, 1803, 'Flag of the Kingdom of Prussia (1801-1803).svg', 'attested', 'State flag of Prussia (1801)', '普鲁士国旗（1801年）', 'disputed',
         'The state flag of 1801–1803 as given by enwiki "Flag of Prussia"; Flags of the World does not describe this design separately.', '依英文维基“普鲁士旗帜”之1801—1803年国旗；世界旗帜网未单独描述此式样。', W + ';' + FOTWP),
        (PRU, 1803, 1867, 'Flag of the Kingdom of Prussia (1803-1892).svg', 'attested', 'State flag of Prussia (1803)', '普鲁士国旗（1803年）', 'probable',
         'The state flag of 1803–1892 with the black eagle on white between narrow black bands (enwiki "Flag of Prussia"; Flags of the World); the black-and-white civil flag beside it is not the state version.', '1803—1892年国旗，白底黑鹰，上下饰窄黑条（英文维基“普鲁士旗帜”；世界旗帜网）；并行之黑白民用旗非国家版本。', W + ';' + FOTWP),
        (HAN, 1692, 1727, 'Flag of Hanover (1692).svg', 'attested', 'White horse banner of Hanover', '汉诺威白马旗', 'disputed',
         'The white horse on red used by the house until 1727 (Flags of the World, after Grote 1863); afterwards British flags with the horse and unofficial variants until 1837, not recorded.', '王室至1727年使用之红底白马旗（世界旗帜网，据Grote 1863）；其后为饰马之英国旗帜及至1837年之非官方变体，不予记录。', W + ';' + FOTWH),
        (HAN, 1837, 1866, 'Flag of Hanover 1837-1866.svg', 'official', 'Yellow-white flag of Hanover', '汉诺威黄白旗', 'probable',
         'The yellow-white flag adopted on 22 July 1837 after the end of the personal union (Flags of the World).', '共主邦联终止后于1837年7月22日采用之黄白旗（世界旗帜网）。', W + ';' + FOTWH)]:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=ev_, source=src, name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# Anchors compared: the HRE and Bohemia (S231), Poland (S232–S233), Bavaria and the Rhenish electorates (S234), Sweden and Denmark (S228–S229).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
RT = {}
RT[SAX] = [CC(g('C', 'A small Elbe duchy; Wittenberg market.', '易北河畔小公国；维滕贝格市场。'), g('C', 'Ordinary princely forces.', '一般之诸侯军力。'), OC, TC, g('C', 'Ascanian court; imperial office of arch-marshal.', '阿斯坎尼宫廷；帝国大元帅职。'), OC),
           CC(g('B', 'Erzgebirge silver; Leipzig fairs.', '厄尔士山银矿；莱比锡集市。'), g('C', 'Hussite raids; the Fratricidal War.', '胡斯派袭扰；兄弟战争。'), g('B', 'Leipzig University (1409).', '莱比锡大学（1409年）。'), TC, g('C', 'Joint rule of the brothers.', '兄弟共治。'), OC),
           CC(g('A', 'Schneeberg and Annaberg silver boom.', '施内贝格与安娜贝格银矿繁荣。'), g('C', 'Schmalkaldic League; defeat at Mühlberg.', '施马尔卡尔登同盟；米尔贝格战败。'), g('S', 'Luther\'s Wittenberg; Cranach; the Reformation.', '路德之维滕贝格；克拉纳赫；宗教改革。'), g('B', 'Mining and printing at Wittenberg.', '采矿与维滕贝格印刷。'),
              g('B', 'Lutheran church order; protector of Luther.', '路德宗教会条例；路德之保护者。'), g('B', 'Church visitations and schools.', '教会巡视与学校。')),
           CC(g('B', 'Mining, Leipzig trade; Augustus\'s domains.', '采矿，莱比锡贸易；奥古斯特之领地经营。'), g('C', 'Plundered in the Thirty Years\' War.', '三十年战争中遭劫掠。'), g('B', 'Dresden Kunstkammer; Lutheran orthodoxy.', '德累斯顿艺术珍品馆；路德宗正统。'), TC,
              g('B', 'Augustus\'s administration and codes.', '奥古斯特之行政与法典。'), g('C', 'War, plague and depopulation.', '战争、瘟疫与人口凋零。')),
           CC(g('C', 'Recovery after the war.', '战后恢复。'), g('B', 'Standing army (1682); at Vienna (1683).', '常备军（1682年）；参与维也纳之役（1683年）。'), g('B', 'Dresden court music (Schütz).', '德累斯顿宫廷音乐（许茨）。'), TC, g('C', 'Secundogenitures divided resources.', '旁支分封分散资源。'), OC),
           CC(g('B', 'Meissen porcelain; Leipzig fairs.', '迈森瓷器；莱比锡集市。'), g('C', 'Beaten by Sweden and Prussia.', '为瑞典与普鲁士所败。'), g('A', 'Dresden baroque; Bach at Leipzig.', '德累斯顿巴洛克；巴赫于莱比锡。'), g('B', 'European porcelain invented (1708).', '欧洲瓷器之发明（1708年）。'),
              g('C', 'Brühl\'s debts; absent kings in Poland.', '布吕尔之债务；国王远在波兰。'), g('C', 'Occupation and famine after 1756.', '1756年后之占领与饥荒。')),
           CC(g('B', 'Retablissement; early manufactures.', '复兴；早期手工工场。'), g('C', 'Napoleon\'s ally; Saxon contingents.', '拿破仑之盟友；萨克森分遣队。'), g('B', 'Freiberg Mining Academy (1765); Dresden arts.', '弗莱贝格矿业学院（1765年）；德累斯顿艺术。'), g('B', 'Mining science at Freiberg.', '弗莱贝格之矿业科学。'),
              g('C', 'Cautious reforms; neutrality.', '审慎改革；中立。'), OC),
           CC(g('B', 'Early industry in the Erzgebirge and Chemnitz.', '厄尔士山与开姆尼茨之早期工业。'), g('D', 'A small reduced army.', '缩减之小规模军队。'), g('B', 'Weber at Dresden; Leipzig publishing.', '韦伯于德累斯顿；莱比锡出版业。'), g('B', 'Textile machines; Chemnitz workshops.', '纺织机械；开姆尼茨工坊。'), g('C', 'Cabinet government before 1831.', '1831年前之内阁统治。'), OC),
           CC(g('A', 'Leading industrial state of Germany.', '德意志首要工业邦。'), g('C', 'Lost with Austria in 1866.', '1866年随奥地利战败。'), g('A', 'Wagner, Schumann, Semper at Dresden.', '瓦格纳、舒曼、森佩尔于德累斯顿。'), g('A', 'First long German railway, Leipzig–Dresden (1839).', '德意志首条长途铁路莱比锡—德累斯顿（1839年）。'),
              g('B', 'Constitution and ministries; 1849 rising crushed.', '宪法与内阁；1849年起义被镇压。'), g('B', 'Peasant emancipation (1832); schools.', '农民解放（1832年）；学校。'))]
RT[BRA] = [CC(g('D', 'A poor sandy march; Black Death losses.', '贫瘠沙土之边区；黑死病损失。'), g('C', 'The False Waldemar war.', '伪瓦尔德马战争。'), OC, TC, g('D', 'Absent Bavarian rulers; noble feuds.', '远居之巴伐利亚统治者；贵族私斗。'), OC),
           CC(g('C', 'Charles IV\'s Landbuch survey.', '查理四世之地产登记册。'), g('D', 'Robber barons; the pawn years.', '强盗骑士；典押岁月。'), OC, TC, g('D', 'Pawned and misgoverned.', '被典押且治理不善。'), g('D', 'Disorder and noble feuds.', '混乱与贵族私斗。')),
           CC(OC, g('C', 'Subdued the Quitzows with artillery.', '以火炮压服奎措家族。'), g('C', 'Frankfurt (Oder) university (1506).', '奥得河畔法兰克福大学（1506年）。'), TC, g('B', 'Primogeniture; Berlin as seat.', '长子继承；以柏林为驻地。'), OC),
           CC(OC, g('C', 'Ordinary princely forces.', '一般之诸侯军力。'), g('C', 'Lutheran church; Renaissance palace.', '路德宗教会；文艺复兴宫殿。'), TC, g('B', 'Inheritance treaties won Prussia and Cleves.', '继承条约赢得普鲁士与克莱沃。'), OC),
           CC(g('D', 'The march devastated by the war.', '边区遭战争蹂躏。'), g('D', 'Overrun by both sides.', '为双方军队所席卷。'), OC, TC, g('D', 'George William\'s weak neutrality.', '格奥尔格·威廉之软弱中立。'), g('D', 'Lost about half its people.', '失去约半数人口。')),
           CC(g('B', 'Canals and Huguenot crafts.', '运河与胡格诺派手工业。'), g('A', 'Standing army; Fehrbellin (1675).', '常备军；费尔贝林战役（1675年）。'), g('B', 'Berlin academy of arts (1696).', '柏林艺术学院（1696年）。'), TC,
              g('A', 'The Great Elector\'s central administration.', '大选帝侯之中央行政。'), g('B', 'Edict of Potsdam; religious toleration.', '波茨坦敕令；宗教宽容。'))]
RT[PRU] = [CC(OC, g('C', 'Ordinary ducal forces.', '一般之公国军力。'), g('B', 'Königsberg University (1544); Lutheran print.', '柯尼斯堡大学（1544年）；路德宗出版。'), TC, g('C', 'Regencies for an incapable duke.', '为无能公爵设摄政。'), OC),
           CC(g('C', 'Königsberg grain trade.', '柯尼斯堡谷物贸易。'), g('C', 'Drawn into the Swedish wars.', '卷入瑞典诸战。'), OC, TC, g('C', 'Estates strong; absent electors.', '等级会议强势；选帝侯远居。'), OC),
           CC(OC, g('B', 'Won sovereignty by switching sides.', '以倒戈赢得主权。'), OC, TC, g('B', 'Estates of Königsberg subdued.', '压服柯尼斯堡等级会议。'), OC),
           CC(g('B', 'Mercantilism; resettled East Prussia.', '重商主义；东普鲁士重新移民。'), g('A', 'Frederick William I\'s large army.', '腓特烈·威廉一世之庞大军队。'), g('B', 'Berlin Academy of Sciences (1700).', '柏林科学院（1700年）。'), TC,
              g('A', 'General Directory; a disciplined bureaucracy.', '总执行局；纪律严明之官僚体系。'), g('C', 'Plague of 1709; harsh discipline.', '1709年瘟疫；严苛纪律。')),
           CC(g('B', 'Silesia; canals and colonisation.', '西里西亚；运河与垦殖。'), g('S', 'Held off three great powers (1756–1763).', '抵御三大强国（1756—1763年）。'), g('A', 'Sanssouci; the Berlin Enlightenment.', '无忧宫；柏林启蒙运动。'), TC,
              g('A', 'Frederick II\'s enlightened absolutism.', '腓特烈二世之开明专制。'), g('B', 'Religious toleration; rural schools edict.', '宗教宽容；乡村学校敕令。')),
           CC(g('B', 'Growth; West Prussian trade.', '增长；西普鲁士贸易。'), g('C', 'Crushed at Jena–Auerstedt (1806).', '耶拿—奥尔施泰特惨败（1806年）。'), g('A', 'Kant at Königsberg; Berlin classicism.', '康德于柯尼斯堡；柏林古典主义。'), TC,
              g('B', 'General State Laws (1794).', '普鲁士国家通用邦法（1794年）。'), OC),
           CC(g('A', 'Zollverein; Rhine and Silesian industry.', '关税同盟；莱茵与西里西亚工业。'), g('A', 'Army reform; War of Liberation.', '军制改革；解放战争。'), g('A', 'Humboldt University (1810); Hegel, Schinkel.', '洪堡大学（1810年）；黑格尔、申克尔。'), g('B', 'Railways from 1838; Krupp.', '1838年起之铁路；克虏伯。'),
              g('A', 'Stein–Hardenberg reforms.', '施泰因—哈登贝格改革。'), g('A', 'Serfdom abolished; compulsory schooling.', '废除农奴制；义务教育。')),
           CC(g('A', 'Ruhr coal and iron; rapid industrialisation.', '鲁尔煤铁；迅速工业化。'), g('B', 'Humbled at Olmütz (1850).', '奥尔米茨协定受辱（1850年）。'), g('B', 'Berlin science and universities.', '柏林科学与大学。'), g('A', 'Railways, steel and machine works.', '铁路、钢铁与机械厂。'),
              g('B', 'Constitution with three-class franchise.', '带三级选举制之宪法。'), g('B', 'Mass schooling; social tension.', '大众教育；社会紧张。')),
           CC(g('A', 'Leading industrial power in Germany.', '德意志首要工业强国。'), g('S', 'Won the wars of 1864 and 1866.', '赢得1864与1866年诸战。'), g('B', 'Universities and science.', '大学与科学。'), g('A', 'Needle gun; railway mobilisation.', '针发枪；铁路动员。'),
              g('B', 'Bismarck ruled without a budget.', '俾斯麦无预算施政。'), OC)]
RT[HAN] = [CC(OC, g('C', 'Troops hired out in the Nine Years\' War.', '九年战争中出租军队。'), g('B', 'Leibniz at the Hanover court.', '莱布尼茨于汉诺威宫廷。'), TC, g('C', 'Ordinary princely government.', '一般之诸侯政府。'), OC),
           CC(OC, g('C', 'Hanoverian troops in British wars; Klosterzeven.', '汉诺威军队参与英国诸战；克洛斯特采文协定。'), g('A', 'Göttingen University (1734), a leading academy.', '哥廷根大学（1734年），首要学府。'), TC, g('C', 'Privy council of nobles; absent king.', '贵族枢密院；国王远居。'), OC),
           CC(OC, g('C', 'King\'s German Legion veterans.', '国王德意志军团老兵。'), g('B', 'Göttingen scholarship (Gauss).', '哥廷根学术（高斯）。'), TC, g('C', 'Governor-general; noble rule.', '总督；贵族统治。'), OC),
           CC(OC, g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。'), g('C', 'The Göttingen Seven dismissed (1837).', '哥廷根七君子遭解职（1837年）。'), TC, g('D', 'Constitution revoked by the king.', '国王废止宪法。'), OC),
           CC(g('B', 'Railways; joined the Zollverein (1854).', '铁路；加入关税同盟（1854年）。'), g('D', 'Defeated and annexed in 1866.', '1866年战败被吞并。'), OC, TC, g('C', 'George V\'s reaction against the ministers.', '格奥尔格五世对内阁之反动。'), OC)]
RSRC = {SAX: W + ';' + TSAX, BRA: W + ';' + TBRA, PRU: W + ';' + TBRA, HAN: W + ';' + WSH}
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

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print('phases:', {p: PH[p] for p in ALL})
