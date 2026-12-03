"""S237 — S3-G09-B5: the German states 1803–1871 (R3 d), Liechtenstein, Austria-Hungary and the German Empire. Re-phases the Electorate of
Hesse (P00918), the Grand Duchy of Baden (P00929), the Kingdom of Württemberg (P00933), the Principality of Liechtenstein (P00869, now from
1866 under R3 d), the Duchy of Nassau (P00928), the Grand Duchy of Hesse (P00930), the Grand Duchy of Mecklenburg-Schwerin (P00952),
Austria-Hungary (P01028) and the German Empire (P01035); checks every legacy ruler row and adds regents and the heads of government from the
formal offices; adds the Duchy of Brunswick (R3 d); tests the Free City of Kraków and the Schleswig-Holstein government of 1848–1851; records
the one-vote states of the German Confederation; dated attributes, per-phase measures, events, flags, administrations, crosswalk and ratings.
PROPOSED 2026-11-19 (S237). Report notes/sessions/2026-11-19-S237-G09-B5.md. Template: changes/S236_G09_B4.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Free City of Kraków (C100): 'a' recorded i2_t2 (the residents of the three protecting powers oversaw its government; the powers
     imposed the constitution of 1833, controlled the police and occupied it 1836–1841) | 'b' a polity 1815–1846.
  D2 Schleswig-Holstein 1848–1851 (C104): 'a' recorded i3 (a provisional government ruling the existing duchies in the name of their duke,
     the Danish king, not a proclaimed state) | 'b' a polity 1848–1851.
  D3 Heads of government of Austria-Hungary: 'a' the heads of the two governments (Austrian minister-presidents and Hungarian prime
     ministers) | 'b' none (no common head of government; the joint council of ministers was chaired by the common foreign minister).

Run from the repo root:  python changes/S237_G09_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S237')
DATE = '2026-11-19'
W = 'enwiki'
CE = 'reg.central_europe'
CLIO = 'cliopatria'
HKA, BAD, WUE, LIE, NAS, HDA, MEC, AH, GER = 'P00918', 'P00929', 'P00933', 'P00869', 'P00928', 'P00930', 'P00952', 'P01028', 'P01035'
HRE, AUS, PRU, SAX, HAN, BAV, DEN, RUS, OTT, FRE, FR2, SRB, GRE = ('P00338', 'P00726', 'P00780', 'P00659', 'P00852', 'P00823', 'P00409',
                                                                 'P00600', 'P00621', 'P00920', 'P01008', 'P00953', 'P01073')
TAG = ('S3-G09-B5 (S237): ', 'S3-G09-B5（S237）：')

# ------------------------------------------------------------------ sources
WSG, WSA, WSH, WSL, LUSA, DZK, EJK, EB24, CHS = ('worldstatesmen_german_states_b5', 'worldstatesmen_austria', 'worldstatesmen_hungary',
                                                  'worldstatesmen_liechtenstein', 'liechtensteinusa_2025', 'dzieje_krakow', 'ejournals_krakow',
                                                  'eb1911_schleswig_holstein', 'chastain_schleswig_holstein')
for args in [
        (WSG, 'B. Cahoon, WorldStatesmen.org, "German States before 1918" parts 1–4 (read in the built-in browser, S237)', 'https://www.worldstatesmen.org/German_States1.html', DATE,
         'Rulers, regents and chief ministers of Baden, Brunswick, Hesse-Kassel, Hesse-Darmstadt, Mecklenburg-Schwerin, Nassau and Württemberg with exact dates; the formal titles of the chairmen of the ministries (Vorsitzender des Gesamtministeriums, Dirigierender Staatsminister, Präsident des Staatsministeriums).'),
        (WSA, 'B. Cahoon, WorldStatesmen.org, "Austria" (read in the built-in browser, S237)', 'https://www.worldstatesmen.org/Austria.html', DATE,
         'Minister-presidents of Austria 1867–1918 with exact dates and acting terms (Holzgethan, Stremayr, Kielmansegg, Wittek, Georgi).'),
        (WSH, 'B. Cahoon, WorldStatesmen.org, "Hungary" (read in the built-in browser, S237)', 'https://www.worldstatesmen.org/Hungary.htm', DATE,
         'Prime ministers of Hungary from 10 March 1867 (Andrássy) to Károlyi (31 October 1918) with exact dates.'),
        (WSL, 'B. Cahoon, WorldStatesmen.org, "Liechtenstein" (read in the built-in browser, S237)', 'https://www.worldstatesmen.org/Liechtenstein.htm', DATE,
         'Landesverweser 1861–1921, the President of the Provisional Executive Committee (7 November – 13 December 1918) and the heads of the princely government from 5 October 1921, with acting terms.'),
        (LUSA, 'Embassy of Liechtenstein in Washington, "Liechtenstein has New Parliament and Prime Minister" (liechtensteinusa.org; read through a search extract, S237)', 'https://www.liechtensteinusa.org/news/liechtenstein-has-new-parliament-and-prime-minister', DATE,
         'Search extract: Hereditary Prince Alois swore in Brigitte Haas as head of government at Vaduz Castle on 10 April 2025.'),
        (DZK, 'dzieje.pl, "Wolne Miasto Kraków" (read through a search extract, S237)', 'https://dzieje.pl/node/41548', DATE,
         'Search extract: in 1833 the protecting powers imposed a new constitution that reduced the inhabitants\' influence to a minimum, and three years later the Austrian occupation began.'),
        (EJK, 'Krakowskie Studia z Historii Państwa i Prawa, "The Free City of Kraków in the Regional Security Policies of its Neighbouring States" (ejournals.eu; read through a search extract, S237)', 'https://ejournals.eu/en/journal/kshpp/article/the-free-city-of-krakow-in-the-regional-security-policies-of-its-neighbouring-states', DATE,
         'Search extract: the representatives of the protecting powers influenced the reorganisation of the city\'s administration, police, militia and judiciary; the legal and factual dependence of the state on the partitioning powers. M. Mataniak (BRGÖ 2020): the republic had no foreign policy of its own.'),
        (EB24, 'Encyclopaedia Britannica (1911), "Schleswig-Holstein Question", vol. 24 p. 337 (wikisource page; read through a search extract, S237)', 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Schleswig-Holstein_Question', DATE,
         'Search extract: a provisional government established at Kiel; the federal diet recognised it on 12 April 1848 and commissioned Prussia to enforce its decrees; the truce of 10 July 1849 put Schleswig under a mixed commission.'),
        (CHS, 'J. Chastain (ed.), Encyclopedia of 1848 Revolutions, "Schleswig-Holstein" (ohio.edu; read through a search extract, S237)', 'https://sites.ohio.edu/chastain/rz/sleswig.htm', DATE,
         'Search extract: the estates of Schleswig and Holstein set up a provisional government on 24 March 1848; after the 1850 campaign the government abdicated on 1 February 1851.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='exact', ep='exact', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# ------------------------------------------------------------------ 0. vocabulary (coordinates, QIDs and zh titles from the English Wikipedia API, 2026-11-19)
for pl, lat, lon, qid in [('place.budapest', '47.492', '19.051', 'Q1781'), ('place.darmstadt', '49.872', '8.653', 'Q2973'), ('place.karlsruhe', '49.009', '8.404', 'Q1040'),
                          ('place.kassel', '51.316', '9.498', 'Q2865'), ('place.schwerin', '53.633', '11.417', 'Q1709'), ('place.stuttgart', '48.778', '9.18', 'Q1022'),
                          ('place.vaduz', '47.141', '9.522', 'Q1844'), ('place.wiesbaden', '50.083', '8.24', 'Q1721')]:
    d.set_term('places', pl, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S237)')
for tid, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.braunschweig', 'Brunswick', '不伦瑞克', 'Braunschweig', '不伦瑞克', 'DEU', '52.267', '10.517', 'Q2773', 'Capital of the Duchy of Brunswick', '不伦瑞克公国之首府'),
        ('place.weilburg', 'Weilburg', '魏尔堡', 'Weilburg', '魏尔堡', 'DEU', '50.483', '8.25', 'Q573599', 'Residence of the princes of Nassau-Weilburg; seat of the ducal government of Nassau 1806–1816', '拿骚-魏尔堡亲王之驻地；1806—1816年拿骚公国政府驻地')]:
    d.add_term('places', id=tid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, note_en=nen, note_zh=nzh, source=W)
for tid, en, zh, nen, nzh in [
        ('title.landesverweser', 'Landesverweser', '执政长官',
         'Head of the princely government of Liechtenstein, appointed by the prince (1861–1921); the title is kept in German', '列支敦士登亲王任命之亲王政府首脑（1861—1921年）；保留德语原称'),
        ('title.chairman_provisional_executive_committee', 'Chairman of the Provisional Executive Committee', '临时执行委员会主席',
         'Head of the committee of the Landtag that replaced the Landesverweser in Liechtenstein, 7 November – 13 December 1918', '1918年11月7日—12月13日取代列支敦士登执政长官之议会委员会主席')]:
    d.add_term('titles', id=tid, en=en, zh=zh, gender='n', source=W, note_en=nen, note_zh=nzh)
MP, PM, CH, LV, PEC = 'title.minister_president', 'title.prime_minister', 'title.chancellor', 'title.landesverweser', 'title.chairman_provisional_executive_committee'
KING, ELEC, GD, DUKE, PRINCE, EMP, REGT, REGN = ('title.king', 'title.elector', 'title.grand_duke', 'title.duke_gongjue', 'title.prince', 'title.emperor',
                                                'title.regent', 'title.regent_shezheng')

# ------------------------------------------------------------------ 1. polity fields and spans (notes refreshed; nominal years labelled, v1.44)
d.set_polity(HKA, source=W, enwiki='Electorate of Hesse', wikidata='Q529605')
d.set_polity(BAD, source=W, enwiki='Grand Duchy of Baden', wikidata='Q186320')
d.set_polity(WUE, source=W, enwiki='Kingdom of Württemberg', wikidata='Q159631')
d.set_polity(LIE, source=W, enwiki='Liechtenstein', wikidata='Q347')
d.set_polity(NAS, source=W, enwiki='Duchy of Nassau', wikidata='Q836680')
d.set_polity(HDA, source=W, enwiki='Grand Duchy of Hesse', wikidata='Q20135')
d.set_polity(MEC, source=W, enwiki='Grand Duchy of Mecklenburg-Schwerin', wikidata='Q158445')
d.set_polity(AH, source=W, enwiki='Austria-Hungary', wikidata='Q28513')
d.set_polity(GER, source=W, enwiki='German Empire', wikidata='Q43287')

d.set_span(HKA, 1, certainty='probable', source=W + ';' + WSG, note_en=TAG[0] + (
    'S230 C089 (R3 d). Landgrave William IX of Hesse-Kassel was raised to elector by the Imperial Recess (27 April 1803); the entry starts with it '
    '(HRE filter). Nominal start: 1567 (the Landgraviate of Hesse-Kassel formed in the partition of Hesse; HRE filter). Ends 1806: neutral in the war of '
    '1806, the electorate was occupied by France (1 November 1806) and declared abolished (4 November).'), note_zh=TAG[1] + (
    'S230 C089（R3 d）。黑森-卡塞尔方伯威廉九世依帝国代表重要决议（1803年4月27日）晋为选帝侯；本条目自此起算（神圣罗马帝国筛选）。名义起始：1567年（黑森分割时成立之黑森-卡塞尔方伯国；神圣罗马帝国筛选）。'
    '止于1806年：于1806年战争中中立之选侯国为法国占领（1806年11月1日），并被宣布废除（11月4日）。'))
d.set_span(HKA, 2, certainty='probable', source=W + ';' + WSG, note_en=(
    'After a gap (1806–1813: French occupation and annexation to the Kingdom of Westphalia, 1807; the elector in exile), William I returned to Kassel '
    '(21 November 1813) after Leipzig (§3.3: the same elector and title, seven years). He kept the electoral title after the Empire had ended: three '
    'votes in the plenary of the German Confederation (R3 d). The constitution of 5 January 1831 was suspended by Hassenpflug\'s decrees and the federal '
    'execution (1850–1851) and restored in 1862. Ends 1866: the elector sided with Austria; Prussia occupied the electorate (19 June) and annexed it '
    '(20 September 1866).'), note_zh=(
    '经中断（1806—1813年：法国占领，1807年并入威斯特伐利亚王国；选帝侯流亡）后，莱比锡之役后威廉一世重返卡塞尔（1813年11月21日；§3.3：同一选帝侯与称号，相隔七年）。帝国终结后仍保留选帝侯称号：'
    '于德意志邦联全体会议有三票（R3 d）。1831年1月5日宪法为哈森普夫卢格之法令与邦联执行（1850—1851年）中止，1862年恢复。止于1866年：选帝侯站在奥地利一方；普鲁士占领选侯国（6月19日）并将之吞并（1866年9月20日）。'))
d.set_span(BAD, 1, certainty='probable', source=W + ';' + WSG, note_en=TAG[0] + (
    'S230 C089 (R3 d). Margrave Charles Frederick, who had reunited Baden (1771), was raised to elector by the Imperial Recess (1803); the entry starts '
    'with it (HRE filter). Nominal start: 1112 (Hermann II first styled Margrave of Baden; HRE filter). Grand duchy on joining the Confederation of the '
    'Rhine (1806; v1.7), more than doubled by the mediatisations; three plenary votes in the German Confederation (R3 d); constitution of 1818. The '
    'revolution of May–June 1849 drove the grand duke out until Prussian troops restored him. Ends 1871: Baden became a member state of the German '
    'Empire.'), note_zh=TAG[1] + (
    'S230 C089（R3 d）。1771年统一巴登之边伯卡尔·弗里德里希依帝国代表重要决议（1803年）晋为选帝侯；本条目自此起算（神圣罗马帝国筛选）。名义起始：1112年（赫尔曼二世始称巴登边伯；神圣罗马帝国筛选）。'
    '加入莱茵邦联时成为大公国（1806年；v1.7），经陪臣化领土增加一倍以上；于德意志邦联全体会议有三票（R3 d）；1818年宪法。1849年5—6月革命逐出大公，至普鲁士军队使之复位。止于1871年：巴登成为德意志帝国之成员邦。'))
d.set_span(WUE, 1, certainty='probable', source=W + ';' + WSG, note_en=TAG[0] + (
    'S230 C089 (R3 d). Duke Frederick II was raised to elector by the Imperial Recess (1803); the entry starts with it (HRE filter, as Hesse). Nominal '
    'start: 1495 (the Duchy of Württemberg created at the Diet of Worms; HRE filter). King from 1 January 1806 with sovereignty in the Confederation of the '
    'Rhine (v1.7); four plenary votes in the German Confederation (R3 d); constitution of 25 September 1819. Ends 1871: Württemberg became a member state '
    'of the German Empire.'), note_zh=TAG[1] + (
    'S230 C089（R3 d）。腓特烈二世公爵依帝国代表重要决议（1803年）晋为选帝侯；本条目自此起算（神圣罗马帝国筛选，同黑森）。名义起始：1495年（沃尔姆斯帝国议会设立符腾堡公国；神圣罗马帝国筛选）。'
    '1806年1月1日称王，于莱茵邦联中享有主权（v1.7）；于德意志邦联全体会议有四票（R3 d）；1819年9月25日宪法。止于1871年：符腾堡成为德意志帝国之成员邦。'))
d.set_span(NAS, 1, certainty='probable', source=W + ';' + WSG, note_en=TAG[0] + (
    'S230 C093 (R3 d). Nassau-Usingen and Nassau-Weilburg joined the Confederation of the Rhine (12 July 1806) and were united as a sovereign duchy '
    '(30 August 1806), ruled jointly by Duke Frederick Augustus and Prince Frederick William until 1816. Nominal start: 1806 (formed then; the Nassau '
    'counties of the Empire were cut by the HRE filter). Two plenary votes in the German Confederation, leading the 13th curia (R3 d); the constitution of '
    '1–2 September 1814 was the first in Germany. Ends 1866: Duke Adolphe sided with Austria; Prussia occupied the duchy and annexed it (20 September '
    '1866); he became Grand Duke of Luxembourg in 1890.'), note_zh=TAG[1] + (
    'S230 C093（R3 d）。拿骚-乌辛根与拿骚-魏尔堡加入莱茵邦联（1806年7月12日），合为主权公国（1806年8月30日），至1816年由腓特烈·奥古斯特公爵与腓特烈·威廉亲王共治。名义起始：1806年（于此时成立；'
    '帝国内之拿骚诸伯国为神圣罗马帝国筛选所排除）。于德意志邦联全体会议有两票，主持第十三联合票组（R3 d）；1814年9月1—2日宪法为德意志首部宪法。止于1866年：阿道夫公爵站在奥地利一方；普鲁士占领并吞并该公国'
    '（1866年9月20日）；阿道夫于1890年成为卢森堡大公。'))
d.set_span(HDA, 1, certainty='probable', source=W + ';' + WSG, note_en=TAG[0] + (
    'S230 C089 (R3 d). Landgrave Louis X of Hesse-Darmstadt became sovereign grand duke (Louis I) on joining the Confederation of the Rhine (August 1806). '
    'Nominal start: 1567 (the Landgraviate of Hesse-Darmstadt formed in the partition of Hesse; HRE filter). Three plenary votes in the German '
    'Confederation (R3 d); constitution of 17 December 1820. Its province of Upper Hesse belonged to the North German Confederation (1867–1870); the state '
    'itself joined the Empire in 1871. Ends 1871: Hesse became a member state of the German Empire.'), note_zh=TAG[1] + (
    'S230 C089（R3 d）。黑森-达姆施塔特方伯路易十世加入莱茵邦联时成为主权大公（路易一世，1806年8月）。名义起始：1567年（黑森分割时成立之黑森-达姆施塔特方伯国；神圣罗马帝国筛选）。'
    '于德意志邦联全体会议有三票（R3 d）；1820年12月17日宪法。其上黑森省属北德意志邦联（1867—1870年）；该邦本身于1871年加入帝国。止于1871年：黑森成为德意志帝国之成员邦。'))
d.set_span(MEC, 1, certainty='probable', source=W + ';' + WSG, note_en=TAG[0] + (
    'S230 C094 (R3 d). Duke Frederick Francis I became sovereign when the Empire ended (August 1806); the entry starts then (HRE filter: no electoral '
    'vote). Nominal start: 1701 (the Duchy of Mecklenburg-Schwerin formed by the Treaty of Hamburg; HRE filter). The French occupation (December 1806 – '
    'July 1807) lasted under a year; Confederation of the Rhine from 1808; grand duke at the Congress of Vienna (1815; v1.7); two plenary votes in the '
    'German Confederation (R3 d). The estates\' constitution of 1755 was replaced by the state constitution of 1849 and restored by the Freienwalde '
    'arbitration (1850). Ends 1867: Mecklenburg-Schwerin became a member state of the North German Confederation (constitution of 1 July 1867).'), note_zh=TAG[1] + (
    'S230 C094（R3 d）。帝国终结时（1806年8月）弗里德里希·弗朗茨一世公爵取得主权；本条目自此起算（神圣罗马帝国筛选：无选侯票）。名义起始：1701年（汉堡条约设立梅克伦堡-什未林公国；神圣罗马帝国筛选）。'
    '法国占领（1806年12月—1807年7月）不足一年；1808年起属莱茵邦联；维也纳会议时称大公（1815年；v1.7）；于德意志邦联全体会议有两票（R3 d）。1755年等级宪制为1849年邦宪法取代，后经弗赖恩瓦尔德仲裁（1850年）恢复。'
    '止于1867年：梅克伦堡-什未林成为北德意志邦联之成员邦（1867年7月1日宪法）。'))
d.set_span(AH, 1, certainty='probable', source=W + ';' + WSA + ';' + WSH, note_en=TAG[0] + (
    'S230 C106. The Austro-Hungarian Compromise (1867) restored the Kingdom of Hungary with its own parliament and government (Andrássy from February 1867; '
    'Francis Joseph crowned at Buda, 8 June 1867) and joined it with the Austrian lands (Cisleithania, with its own Reichsrat and minister-president) in a '
    'real union with a common monarch, army, foreign policy and finances under common ministers and the delegations (R1); one polity, not two (§3.2). '
    'Bosnia and Herzegovina was occupied (1878) and annexed (1908). Ends 1918: the monarchy dissolved in October–November 1918 as the national councils '
    'took power; Charles I renounced participation in government in Austria (11 November) and Hungary (13 November).'), note_zh=TAG[1] + (
    'S230 C106。奥匈折衷方案（1867年）恢复匈牙利王国，使其自有议会与政府（安德拉希自1867年2月起；弗朗茨·约瑟夫于1867年6月8日在布达加冕），并与奥地利诸领（内莱塔尼亚，自有帝国议会与首相）结为'
    '共同君主、军队、外交与财政之政合国，由共同大臣与代表团主持（R1）；为一个政权而非两个（§3.2）。1878年占领、1908年吞并波斯尼亚与黑塞哥维那。止于1918年：1918年10—11月各民族委员会掌权，君主国解体；'
    '卡尔一世放弃参与奥地利（11月11日）与匈牙利（11月13日）之政务。'))
d.set_span(GER, 1, certainty='probable', source=W, note_en=TAG[0] + (
    'S230 C106. The North German Confederation, a federal state under Prussian leadership formed after the Austro-Prussian War, received its constitution '
    'on 1 July 1867; the King of Prussia held the federal presidency and Bismarck was Federal Chancellor. When Baden, Hesse, Württemberg and Bavaria joined '
    'during the Franco-Prussian War, the constitution of 1 January 1871 renamed it German Empire and the king took the title German Emperor (proclaimed at '
    'Versailles, 18 January 1871): the same state (v1.7, §3.2). Alsace-Lorraine annexed (1871); colonies from 1884 (administrations). Ends 1918: the '
    'November Revolution proclaimed the republic (9 November) and Wilhelm II abdicated.'), note_zh=TAG[1] + (
    'S230 C106。北德意志邦联为普奥战争后于普鲁士主导下成立之联邦国家，1867年7月1日宪法生效；普鲁士国王掌邦联主席，俾斯麦为邦联首相。普法战争中巴登、黑森、符腾堡与巴伐利亚加入，1871年1月1日宪法'
    '更名为德意志帝国，国王称德意志皇帝（1871年1月18日于凡尔赛宣告）：同一国家（v1.7，§3.2）。1871年吞并阿尔萨斯-洛林；1884年起拥有殖民地（见属地表）。止于1918年：十一月革命宣布共和（11月9日），威廉二世退位。'))

# Liechtenstein from 1866 (R3 d): the two princes before 1866 are left out (HRE and R3 filters)
LEGL = {r['ruler_id']: r for r in d.rulers(LIE)}
for rid in ('R016266', 'R016267'):
    assert LEGL[rid]['end'] in ('1836', '1858'), rid
    d.delete_ruler(rid, reason='Liechtenstein counted from 1866 under R3 d (one plenary vote in the German Confederation); the prince reigned only before then (S237)', source=W)
d.set_span(LIE, 1, start=1866, certainty='probable', source=W + ';' + WSL, note_en=TAG[0] + (
    'S230 C095 (R3 d). Emperor Charles VI united the lordships of Vaduz and Schellenberg as the Imperial Principality of Liechtenstein for Anton Florian '
    '(23 January 1719); its princes lived in Vienna and first visited it in 1842. As a member of the Empire without an electoral vote, then of the '
    'Confederation of the Rhine (1806) and of the German Confederation with one plenary vote (16th curia), it is cut by the filters until the Confederation '
    'dissolved after the Austro-Prussian War (Peace of Prague, 23 August 1866), when it stayed sovereign. Nominal start: 1719 / 1806 (the imperial '
    'principality; sovereignty in the Confederation of the Rhine; HRE and R3 filters). It abolished its army (1868), kept a customs union with Austria '
    '(1852–1919) and has one with Switzerland (from 1923); Switzerland represents it abroad on its behalf (agency, not I2 T1). Constitution of 5 October '
    '1921; Prince Franz Joseph II was the first to reside in Vaduz (1938); member of the United Nations (1990) and the EEA (1995).'), note_zh=TAG[1] + (
    'S230 C095（R3 d）。皇帝查理六世将瓦杜兹与申嫩贝格两领合为列支敦士登帝国公国，封予安东·弗洛里安（1719年1月23日）；其亲王居于维也纳，1842年始首次到访。作为无选侯票之帝国成员，继为莱茵邦联（1806年）'
    '及德意志邦联之成员（于全体会议有一票，第十六联合票组），为筛选所排除，至普奥战争后邦联解散（布拉格和约，1866年8月23日），仍保有主权。名义起始：1719年/1806年（帝国公国；于莱茵邦联取得主权；'
    '神圣罗马帝国筛选与R3筛选）。1868年废除军队，1852—1919年与奥地利结成关税同盟，1923年起与瑞士结成关税同盟；瑞士代其处理对外事务（代理关系，非I2 T1）。1921年10月5日宪法；弗朗茨·约瑟夫二世亲王为首位'
    '定居瓦杜兹者（1938年）；1990年加入联合国，1995年加入欧洲经济区。'))
for pid, typ, en, zh, s, e, nen, nzh in [
        (NAS, 'official', 'Duchy of Nassau', '拿骚公国', 1806, 1866, 'Herzogtum Nassau', '“拿骚公国”'),
        (HDA, 'official', 'Grand Duchy of Hesse and by Rhine', '黑森与莱茵大公国', 1816, 1871, 'Großherzogtum Hessen und bei Rhein, the style from 7 July 1816', '“黑森与莱茵大公国”，1816年7月7日起之称号'),
        (AH, 'conventional', 'Austria-Hungary', '奥匈帝国', 1867, 1918, 'The conventional name; officially the Austro-Hungarian Monarchy', '通称；正式名称为奥匈君主国'),
        (LIE, 'official', 'Principality of Liechtenstein', '列支敦士登公国', 1866, '', 'Fürstentum Liechtenstein', '“列支敦士登公国”')]:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. add: the Duchy of Brunswick (R3 d)
B_EN = ('S230 C098 (R3 d). The Principality of Brunswick-Wolfenbüttel, a Welf principality of the Empire without an electoral vote, was annexed to the '
        'Kingdom of Westphalia (1807) while Duke Frederick William, "the Black Duke", fought Napoleon from exile; after Leipzig he was restored (6 November '
        '1813; he returned on 22 December). Nominal start: 1269 (the Principality of Wolfenbüttel formed in the partition of the Welf lands; HRE filter). The '
        'Congress of Vienna recognised the sovereign Duchy of Brunswick, with two plenary votes in the German Confederation, sharing the 13th curia with '
        'Nassau (R3 d). Duke Charles II, under the regency of the British prince regent George to 1823, was deposed by the revolution of September 1830; '
        'his brother William governed from then, as duke from 20 April 1831, and granted the New Landschaftsordnung (12 October 1832). Ends 1867: Brunswick '
        'became a member state of the North German Confederation (constitution of 1 July 1867), the end used for Saxony and Mecklenburg. Evidence tier A.')
B_ZH = ('S230 C098（R3 d）。不伦瑞克-沃尔芬比特尔公国为无选侯票之韦尔夫家族帝国公国，1807年并入威斯特伐利亚王国，“黑公爵”弗里德里希·威廉流亡中与拿破仑作战；莱比锡之役后复位（1813年11月6日；12月22日返国）。'
        '名义起始：1269年（韦尔夫家族领地分割时成立之沃尔芬比特尔公国；神圣罗马帝国筛选）。维也纳会议承认主权之不伦瑞克公国，于德意志邦联全体会议有两票，与拿骚共组第十三联合票组（R3 d）。'
        '卡尔二世公爵至1823年由英国摄政王乔治摄政，1830年9月为革命所废；其弟威廉自此执政，1831年4月20日起为公爵，并颁布《新邦议会法》（1832年10月12日）。止于1867年：不伦瑞克成为北德意志邦联之成员邦'
        '（1867年7月1日宪法），与萨克森、梅克伦堡同一终点。证据等级A。')
BRU = d.add_polity(fields={'region_id': CE, 'evidence_tier': 'A', 'present_day_codes': 'DEU', 'name_en': 'Duchy of Brunswick', 'name_zh': '不伦瑞克公国',
                           'enwiki': 'Duchy of Brunswick', 'wikidata': 'Q326029', 'founder_en': 'Frederick William', 'founder_zh': '弗里德里希·威廉', 'lineage_id': ''},
                   spans=[SP(1813, 1867, W + ';' + WSG, B_EN, B_ZH)],
                   phases=[P(1813, 1832, 'Restored duchy and Charles II', '复国之公国与卡尔二世',
                             'From the restoration after Leipzig (1813): the Black Duke\'s death at Quatre Bras (1815), the British regency, Charles II\'s personal rule and his overthrow (1830), until the New Landschaftsordnung (1832).',
                             '自莱比锡之役后复国（1813年）起：黑公爵战死于四臂村（1815年），英国摄政，卡尔二世亲政及其被推翻（1830年），至《新邦议会法》（1832年）止。'),
                           P(1832, 1867, 'Duke William and the constitution of 1832', '威廉公爵与1832年宪制',
                             'From the New Landschaftsordnung (1832): the Zollverein (1844), the revolution of 1848, railways and industry, neutrality in 1866, until the North German Confederation (1867).',
                             '自《新邦议会法》（1832年）起：关税同盟（1844年），1848年革命，铁路与工业，1866年中立，至北德意志邦联（1867年）止。')],
                   ratings={}, source=W + ';' + WSG, reason_en=TAG[0] + 'S230 C098 add (R3 d)')
d.add_name(BRU, 'official', 'Duchy of Brunswick', '不伦瑞克公国', start=1813, end=1867, source=W, note_en='Herzogtum Braunschweig', note_zh='“不伦瑞克公国”')
d.add_relation(BRU, GER, 'merged_into', start=1867, certainty='certain', source=W, note_en='Member state of the North German Confederation (1867) and the German Empire', note_zh='北德意志邦联（1867年）与德意志帝国之成员邦')

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words)
rp(HKA, [P(1803, 1806, 'Electorate under the Empire', '帝国治下之选侯国',
           'From the electoral dignity (1803): neutrality in the war of the Third Coalition, until the French occupation (1806).',
           '自获选帝侯尊位（1803年）起：于第三次反法同盟战争中中立，至法国占领（1806年）止。'),
         P(1813, 1831, 'Restored electorate', '复国之选侯国',
           'From William I\'s return (1813): the restoration of the old order, the elector\'s absolutism and the unrest of 1830, until the constitution of 1831.',
           '自威廉一世返国（1813年）起：恢复旧秩序，选帝侯之专制与1830年骚乱，至1831年宪法止。'),
         P(1831, 1850, 'Constitution of 1831', '1831年宪制',
           'From the constitution of 5 January 1831: Frederick William\'s co-regency, the Motz ministry, the March ministry of 1848, until Hassenpflug\'s return and the crisis of 1850.',
           '自1831年1月5日宪法起：腓特烈·威廉之共同摄政，莫茨内阁，1848年三月内阁，至哈森普夫卢格复出与1850年危机止。'),
         P(1850, 1866, 'Hesse crisis and the last elector', '黑森危机与末代选帝侯',
           'From the constitutional crisis of 1850: the federal execution and Olmütz, the constitutions of 1852 and 1862, until the Prussian annexation (1866).',
           '自1850年宪法危机起：邦联执行与奥尔米茨协定，1852年与1862年宪法，至普鲁士吞并（1866年）止。')], W + ';' + WSG)
rp(BAD, [P(1803, 1806, 'Electorate of Baden', '巴登选侯国',
           'From the electoral dignity and the mediatisations of 1803: the Breisgau and Ortenau gained (1805), until the grand duchy (1806).',
           '自获选帝侯尊位与1803年陪臣化起：取得布赖斯高与奥滕瑙（1805年），至成为大公国（1806年）止。'),
         P(1806, 1818, 'Grand duchy of the Confederation of the Rhine', '莱茵邦联之大公国',
           'From the Confederation of the Rhine (1806): Reitzenstein\'s administrative reforms and the Code Napoléon (1810), the change of sides (1813), until the constitution (1818).',
           '自莱茵邦联（1806年）起：赖岑施泰因之行政改革与《拿破仑法典》（1810年），倒戈（1813年），至宪法（1818年）止。'),
         P(1818, 1849, 'Constitutional grand duchy', '立宪大公国',
           'From the constitution of 22 August 1818: the liberal Landtag, the Zollverein (1836), the Hecker rising (1848), until the revolution of 1849.',
           '自1818年8月22日宪法起：自由派邦议会，关税同盟（1836年），黑克尔起义（1848年），至1849年革命止。'),
         P(1849, 1871, 'Restoration and the liberal era', '复辟与自由主义时期',
           'From the suppression of the revolution (1849): the Prussian occupation, Frederick I\'s liberal ministries from 1860, the war of 1866, until the German Empire (1871).',
           '自镇压革命（1849年）起：普鲁士占领，1860年起腓特烈一世之自由派内阁，1866年战争，至德意志帝国（1871年）止。')], W + ';' + WSG)
rp(WUE, [P(1803, 1806, 'Electorate of Württemberg', '符腾堡选侯国',
           'From the electoral dignity (1803): Frederick\'s conflict with the estates and the alliance with France (1805), until the kingdom (1806).',
           '自获选帝侯尊位（1803年）起：腓特烈与等级会议之冲突及与法国结盟（1805年），至称王（1806年）止。'),
         P(1806, 1819, 'Napoleonic kingdom', '拿破仑时代之王国',
           'From the kingdom (1806): the estates abolished, the mediatised lands absorbed, the Russian campaign (1812) and the change of sides (1813), until the constitution (1819).',
           '自称王（1806年）起：废除等级会议，并吞陪臣化领地，俄国战役（1812年）与倒戈（1813年），至宪法（1819年）止。'),
         P(1819, 1848, 'Constitutional kingdom under William I', '威廉一世之立宪王国',
           'From the constitution of 25 September 1819: agrarian reform, the Hohenheim academy, the Zollverein (1834), until the March ministry (1848).',
           '自1819年9月25日宪法起：农业改革，霍恩海姆学院，关税同盟（1834年），至三月内阁（1848年）止。'),
         P(1848, 1871, 'Revolution, reaction and the road to 1871', '革命、反动与通往1871年之路',
           'From the March ministry (1848): the rump parliament at Stuttgart (1849), the Linden ministry, the war of 1866, until the German Empire (1871).',
           '自三月内阁（1848年）起：斯图加特残余议会（1849年），林登内阁，1866年战争，至德意志帝国（1871年）止。')], W + ';' + WSG)
rp(LIE, [P(1866, 1921, 'Sovereign principality and the Austrian customs union', '主权公国与奥地利关税同盟',
           'From the end of the German Confederation (1866): the army abolished (1868), the Landesverweser under absentee princes, the break with Austria (1918–1919), until the constitution (1921).',
           '自德意志邦联终结（1866年）起：废除军队（1868年），远居之亲王治下之执政长官，与奥地利分离（1918—1919年），至宪法（1921年）止。'),
         P(1921, 1938, 'Constitution of 1921 and the Swiss customs union', '1921年宪法与瑞士关税同盟',
           'From the constitution of 5 October 1921: the customs treaty with Switzerland (1923), the Swiss franc, the Rhine flood (1927), until Franz Joseph II\'s accession (1938).',
           '自1921年10月5日宪法起：与瑞士之关税条约（1923年），瑞士法郎，莱茵河洪灾（1927年），至弗朗茨·约瑟夫二世即位（1938年）止。'),
         P(1938, 1990, 'Franz Joseph II and postwar growth', '弗朗茨·约瑟夫二世与战后增长',
           'From Franz Joseph II\'s accession and residence in Vaduz (1938): neutrality in the war, industry and finance, women\'s suffrage (1984), until membership of the United Nations (1990).',
           '自弗朗茨·约瑟夫二世即位并定居瓦杜兹（1938年）起：战时中立，工业与金融，妇女选举权（1984年），至加入联合国（1990年）止。'),
         P(1990, 2003, 'United Nations and the EEA', '联合国与欧洲经济区',
           'From membership of the United Nations (1990): the EEA (1995), the dispute over the prince\'s powers, until the constitutional referendum of 2003.',
           '自加入联合国（1990年）起：欧洲经济区（1995年），亲王权力之争，至2003年宪法公投止。'),
         P(2003, '', 'Revised constitution and Alois\'s deputyship', '修订宪法与阿洛伊斯代行',
           'From the constitutional referendum of 2003: Hereditary Prince Alois\'s deputyship (2004), the Schengen area (2011), the first woman head of government (2025).',
           '自2003年宪法公投起：世子阿洛伊斯代行（2004年），申根区（2011年），首位女性政府首脑（2025年）。')], W + ';' + WSL)
rp(NAS, [P(1806, 1814, 'Duchy of the Confederation of the Rhine', '莱茵邦联之公国',
           'From the union of the two Nassau lines (1806): Marschall\'s and Gagern\'s administration, serfdom abolished (1812), the change of sides (1813), until the constitution (1814).',
           '自拿骚两系合并（1806年）起：马沙尔与加格恩之治理，废除农奴制（1812年），倒戈（1813年），至宪法（1814年）止。'),
         P(1814, 1848, 'Constitutional duchy', '立宪公国',
           'From the constitution of 1–2 September 1814: Duke William\'s rule, the dispute over the domains, the Zollverein (1836), until the March ministry (1848).',
           '自1814年9月1—2日宪法起：威廉公爵之统治，王室领地之争，关税同盟（1836年），至三月内阁（1848年）止。'),
         P(1848, 1866, 'Revolution and reaction', '革命与反动',
           'From the March ministry (1848): Hergenhahn\'s liberal government, the reaction under Wittgenstein, until the Prussian annexation (1866).',
           '自三月内阁（1848年）起：黑根哈恩之自由派政府，维特根施泰因治下之反动，至普鲁士吞并（1866年）止。')], W + ';' + WSG)
rp(HDA, [P(1806, 1820, 'Grand duchy of the Confederation of the Rhine', '莱茵邦联之大公国',
           'From the grand duchy (1806): the mediatisations, Westphalia gained and exchanged, Rhenish Hesse gained (1816), until the constitution (1820).',
           '自成为大公国（1806年）起：陪臣化，取得并交换威斯特伐利亚，取得莱茵黑森（1816年），至宪法（1820年）止。'),
         P(1820, 1848, 'Constitutional grand duchy', '立宪大公国',
           'From the constitution of 17 December 1820: the customs union with Prussia (1828), du Thil\'s ministry, until the March ministry of Gagern (1848).',
           '自1820年12月17日宪法起：与普鲁士之关税同盟（1828年），杜·蒂尔内阁，至加格恩之三月内阁（1848年）止。'),
         P(1848, 1871, 'Revolution and the Dalwigk era', '革命与达尔维克时期',
           'From the March ministry (1848): Dalwigk\'s anti-Prussian ministry from 1850, the war of 1866, until the German Empire (1871).',
           '自三月内阁（1848年）起：1850年起达尔维克之反普鲁士内阁，1866年战争，至德意志帝国（1871年）止。')], W + ';' + WSG)
rp(MEC, [P(1806, 1815, 'Sovereign duchy', '主权公国',
           'From sovereignty at the end of the Empire (1806): the French occupation (1806–1807), the Confederation of the Rhine (1808), the first to leave it (1813), until the grand-ducal title (1815).',
           '自帝国终结时取得主权（1806年）起：法国占领（1806—1807年），莱茵邦联（1808年），率先退出（1813年），至获大公称号（1815年）止。'),
         P(1815, 1848, 'Grand duchy under the estates', '等级宪制下之大公国',
           'From the Congress of Vienna (1815): the estates\' constitution of 1755, serfdom abolished (1820), until the revolution (1848).',
           '自维也纳会议（1815年）起：1755年等级宪制，废除农奴制（1820年），至革命（1848年）止。'),
         P(1848, 1850, 'Revolutionary constitution', '革命宪制',
           'From the revolution (1848): the elected chamber and the state constitution of 10 October 1849, until the Freienwalde arbitration (1850).',
           '自革命（1848年）起：民选议院与1849年10月10日邦宪法，至弗赖恩瓦尔德仲裁（1850年）止。'),
         P(1850, 1867, 'Restored estates\' constitution', '恢复之等级宪制',
           'From the Freienwalde arbitration (1850): the old estates restored, the Oertzen ministry, Prussia\'s ally in 1866, until the North German Confederation (1867).',
           '自弗赖恩瓦尔德仲裁（1850年）起：恢复旧等级会议，厄尔岑内阁，1866年为普鲁士之盟国，至北德意志邦联（1867年）止。')], W + ';' + WSG)
rp(AH, [P(1867, 1878, 'Compromise and the liberal era', '折衷方案与自由主义时期',
          'From the Compromise (1867): the December constitution, the liberal ministries in Vienna and Deák\'s party in Budapest, the crash of 1873, until the Congress of Berlin (1878).',
          '自折衷方案（1867年）起：十二月宪法，维也纳之自由派内阁与布达佩斯之戴阿克党，1873年股灾，至柏林会议（1878年）止。'),
        P(1878, 1908, 'Occupation of Bosnia and the Taaffe and Tisza years', '占领波斯尼亚与塔费、蒂萨时期',
          'From the Congress of Berlin (1878): the occupation of Bosnia, the Dual Alliance (1879), Taaffe\'s iron ring and Kálmán Tisza, universal male suffrage in Austria (1907), until the annexation of Bosnia (1908).',
          '自柏林会议（1878年）起：占领波斯尼亚，德奥同盟（1879年），塔费之“铁环”与蒂萨·卡尔曼，奥地利男子普选（1907年），至吞并波斯尼亚（1908年）止。'),
        P(1908, 1914, 'Annexation of Bosnia and the Balkan crises', '吞并波斯尼亚与巴尔干危机',
          'From the annexation of Bosnia (1908): the Balkan Wars (1912–1913), the Sarajevo assassination, until the outbreak of war (1914).',
          '自吞并波斯尼亚（1908年）起：巴尔干战争（1912—1913年），萨拉热窝刺杀，至战争爆发（1914年）止。'),
        P(1914, 1918, 'First World War', '第一次世界大战',
          'From the declaration of war on Serbia (1914): the Galician and Italian fronts, Charles I\'s accession (1916), until the dissolution of the monarchy (1918).',
          '自对塞尔维亚宣战（1914年）起：加利西亚与意大利战线，卡尔一世即位（1916年），至君主国解体（1918年）止。')], W + ';' + WSA + ';' + WSH)
rp(GER, [P(1867, 1871, 'North German Confederation', '北德意志邦联',
           'From the federal constitution (1867): the Reichstag elected by universal male suffrage, the customs parliament, the Franco-Prussian War, until the Empire (1871).',
           '自邦联宪法（1867年）起：男子普选之帝国议会，关税议会，普法战争，至帝国（1871年）止。'),
         P(1871, 1890, 'Bismarck\'s Empire', '俾斯麦之帝国',
           'From the proclamation of the Empire (1871): the Kulturkampf, the anti-socialist laws and social insurance, the alliance system and the first colonies, until Bismarck\'s dismissal (1890).',
           '自宣告成立帝国（1871年）起：文化斗争，反社会党人法与社会保险，同盟体系与首批殖民地，至俾斯麦去职（1890年）止。'),
         P(1890, 1914, 'Wilhelmine Empire', '威廉二世之帝国',
           'From Bismarck\'s dismissal (1890): the "New Course", naval building and Weltpolitik, industrial and scientific growth, until the outbreak of war (1914).',
           '自俾斯麦去职（1890年）起：“新路线”，建设海军与世界政策，工业与科学之增长，至战争爆发（1914年）止。'),
         P(1914, 1918, 'First World War', '第一次世界大战',
           'From the outbreak of war (1914): the Western and Eastern Fronts, the Supreme Army Command\'s dominance, Brest-Litovsk, until the November Revolution (1918).',
           '自战争爆发（1914年）起：西线与东线，最高陆军指挥部专权，布列斯特-立陶夫斯克和约，至十一月革命（1918年）止。')], W)
PH[BRU] = [p['phase_id'] for p in sorted(d.phases(BRU), key=lambda x: int(x['start']))]

# ------------------------------------------------------------------ 4. RULERS (every legacy row checked; enwiki lists with an independent list)
ALL_LEG = [HKA, BAD, WUE, LIE, NAS, HDA, MEC, AH, GER]
USED = {'R016266', 'R016267'}
LEG_RIDS = {r['ruler_id'] for pid in ALL_LEG for r in d.rulers(pid)} | USED
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基'),
      acting='false', sp='exact', ep=None):
    if rid and zh is None:
        zh = row(rid)['name_zh']
    if rid and en is None:
        en = row(rid)['name_en']
    if ep is None:
        ep = 'exact' if e != '' else ''
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp,
             end_precision=ep, is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED and rid in LEG_RIDS and row(rid)['polity_id'] == pid, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
MON, REG, HOG = 'monarch', 'regent', 'head_of_government'
def RUN(pid, rows, src, lst):
    for x in rows:
        rid, en, zh, s, e, ti, ro, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        src_ = kw.pop('src', src)
        R(pid, rid, en, zh, s, e, ti, ro, cert=cert, x_en=xe, x_zh=xz, src=src_, lst=lst, alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
ACT = {'acting': 'true'}
WSL_ = ('WorldStatesmen "German States"', 'WorldStatesmen“德意志诸邦”')

# Electorate of Hesse
RUN(HKA, [
    ('R016769', 'William I', None, 1803, 1806, ELEC, MON, 'probable', 'Landgrave William IX from 1785; elector 15 May 1803; in exile from 1 November 1806', '1785年起为方伯威廉九世；1803年5月15日为选帝侯；1806年11月1日起流亡'),
    ('R016770', 'William I', None, 1813, 1821, ELEC, MON, 'probable', 'restored 30 October 1813 (returned 21 November), d. 27 February 1821', '1813年10月30日复位（11月21日返国），1821年2月27日卒'),
    ('R016771', 'William II', None, 1821, 1847, ELEC, MON, 'probable', '27 February 1821 – 20 November 1847; withdrew to Hanau and left the government to his son from 30 September 1831', '1821年2月27日—1847年11月20日；1831年9月30日起退居哈瑙，将政务交其子'),
    ('', 'Frederick William', '腓特烈·威廉', 1831, 1847, REGT, REG, 'probable', 'co-regent (Mitregent) for his father, 30 September 1831 – 20 November 1847', '其父之共同摄政，1831年9月30日—1847年11月20日'),
    ('R016772', 'Frederick William', None, 1847, 1866, ELEC, MON, 'probable', '20 November 1847 – 20 September 1866 (Prussian prisoner from 23 June 1866), d. 1875', '1847年11月20日—1866年9月20日（1866年6月23日起为普鲁士囚禁），1875年卒', 'Frederick William I', '腓特烈·威廉一世'),
    ('', 'Georg August von Schmerfeld', '格奥尔格·奥古斯特·冯·施默费尔德', 1821, 1823, MP, HOG, 'probable', 'first chairman of the General Ministry (Vorsitzender des Gesamtstaatsministeriums) from 1821, to 21 December 1823; president of the government from 1813', '1821年起为首任总内阁主席，至1823年12月21日；1813年起为政府主席'),
    ('', 'Friedrich Ludwig von Witzleben', '弗里德里希·路德维希·冯·维茨莱本', 1823, 1830, MP, HOG, 'probable', '1823 – 16 March 1830', '1823年—1830年3月16日'),
    ('', 'Johann Friedrich von Schmincke', '约翰·弗里德里希·冯·施明克', 1830, 1830, MP, HOG, 'probable', '1830 – 20 July 1830', '1830年—1830年7月20日'),
    ('', 'Ferdinand Schenck zu Schweinsberg', '斐迪南·申克·楚·施魏因斯贝格', 1830, 1831, MP, HOG, 'probable', '3 December 1830 – 16 October 1831', '1830年12月3日—1831年10月16日'),
    ('', 'Johann Christian Wiederhold', '约翰·克里斯蒂安·维德霍尔德', 1831, 1832, MP, HOG, 'probable', '16 October 1831 – 10 February 1832', '1831年10月16日—1832年2月10日'),
    ('', 'Gerhard Heinrich von Motz', '格哈德·海因里希·冯·莫茨', 1832, 1848, MP, HOG, 'probable', 'February 1832 – 10 March 1848 (provisional to February 1834)', '1832年2月—1848年3月10日（至1834年2月为临时）'),
    ('', 'Moritz Ernst von Baumbach', '莫里茨·恩斯特·冯·鲍姆巴赫', 1848, 1850, MP, HOG, 'probable', 'March ministry, 11 March 1848 – 22 February 1850', '三月内阁，1848年3月11日—1850年2月22日'),
    ('', 'Ludwig Hassenpflug', '路德维希·哈森普夫卢格', 1850, 1855, MP, HOG, 'probable', '22 February 1850 – 16 October 1855; his decrees provoked the crisis of 1850', '1850年2月22日—1855年10月16日；其法令引发1850年危机'),
    ('', 'Leopold Scheffer', '莱奥波德·舍费尔', 1856, 1859, MP, HOG, 'probable', 'February 1856 – May 1859', '1856年2月—1859年5月'),
    ('', 'Conrad Abée', '康拉德·阿贝', 1859, 1862, MP, HOG, 'probable', 'first term, 5 May 1859 – 21 June 1862', '第一任，1859年5月5日—1862年6月21日'),
    ('', 'Jacob von Dehn-Rotfelser', '雅各布·冯·德恩-罗特费尔泽', 1862, 1863, MP, HOG, 'probable', '1862 – 1863', '1862—1863年'),
    ('', 'Conrad Abée', '康拉德·阿贝', 1863, 1866, MP, HOG, 'probable', 'second term, 11 February 1863 – 20 June 1866', '第二任，1863年2月11日—1866年6月20日')],
    W + ';' + WSG, WSL_)
# Baden
RUN(BAD, [
    ('R023996', 'Charles Frederick', None, 1803, 1806, ELEC, MON, 'probable', 'Margrave from 1738 (of all Baden from 1771); elector 27 April 1803; grand duke 1806', '1738年起为边伯（1771年起统治全巴登）；1803年4月27日为选帝侯；1806年为大公'),
    ('R016812', 'Charles Frederick', None, 1806, 1811, GD, MON, 'probable', 'grand duke 25 July 1806 – 10 June 1811', '1806年7月25日—1811年6月10日为大公'),
    ('R016813', 'Charles', None, 1811, 1818, GD, MON, 'probable', '10 June 1811 – 8 December 1818; granted the constitution (22 August 1818)', '1811年6月10日—1818年12月8日；颁布宪法（1818年8月22日）'),
    ('R016814', 'Louis I', None, 1818, 1830, GD, MON, 'probable', '8 December 1818 – 30 March 1830', '1818年12月8日—1830年3月30日'),
    ('R016815', 'Leopold', None, 1830, 1852, GD, MON, 'probable', '30 March 1830 – 24 April 1852; fled the revolution, 13 May – 19 August 1849', '1830年3月30日—1852年4月24日；1849年5月13日—8月19日因革命出逃'),
    ('R016816', 'Louis II', None, 1852, 1856, GD, MON, 'probable', '24 April 1852 – 5 September 1856, incapable of ruling; his brother governed as regent and took the grand-ducal title in 1856 (Louis II d. 1858; the legacy row ran to 1858)', '1852年4月24日—1856年9月5日，无力执政；其弟以摄政身份施政，1856年取得大公称号（路德维希二世卒于1858年；旧数据作至1858年）'),
    ('', 'Frederick', '弗里德里希', 1852, 1856, REGT, REG, 'probable', 'regent for his brother Louis II, 24 April 1852 – 5 September 1856', '其兄路德维希二世之摄政，1852年4月24日—1856年9月5日'),
    ('R016817', 'Frederick I', None, 1856, 1871, GD, MON, 'probable', 'grand duke from 5 September 1856 (the legacy row had 1858), to 1907; to 1871 here', '1856年9月5日起为大公（旧数据作1858年），至1907年；本库止于1871年'),
    ('', 'Friedrich Adolf Klüber', '弗里德里希·阿道夫·克吕伯', 1849, 1850, MP, HOG, 'probable', 'President of the Ministry (Präsident des Ministeriums) after the revolution, 1 July 1849 – 26 October 1850', '革命后之内阁主席，1849年7月1日—1850年10月26日'),
    ('', 'Ludwig Rüdt von Collenberg-Bödigheim', '路德维希·吕特·冯·科伦贝格-伯迪希海姆', 1850, 1856, MP, HOG, 'probable', '26 October 1850 – 19 May 1856', '1850年10月26日—1856年5月19日'),
    ('', 'Franz von Stengel', '弗朗茨·冯·施滕格尔', 1856, 1860, MP, HOG, 'probable', '19 May 1856 – 2 April 1860', '1856年5月19日—1860年4月2日'),
    ('', 'Anton Stabel', '安东·施塔贝尔', 1860, 1866, MP, HOG, 'probable', '3 April 1860 – 27 July 1866 (styled Ministerpräsident from 2 May 1861)', '1860年4月3日—1866年7月27日（1861年5月2日起称首相）'),
    ('', 'Karl Mathy', '卡尔·马蒂', 1866, 1868, MP, HOG, 'probable', '28 July 1866 – 3 February 1868', '1866年7月28日—1868年2月3日'),
    ('', 'Julius Jolly', '尤利乌斯·约利', 1868, 1871, MP, HOG, 'probable', 'from 12 February 1868 (to 1876; to 1871 here)', '1868年2月12日起（至1876年；本库止于1871年）')],
    W + ';' + WSG, WSL_)
# Württemberg
RUN(WUE, [
    ('R023995', 'Frederick I', None, 1803, 1806, ELEC, MON, 'probable', 'Duke Frederick II from 1797; elector 1803; king 1 January 1806', '1797年起为公爵腓特烈二世；1803年为选帝侯；1806年1月1日称王'),
    ('R016829', 'Frederick I', None, 1806, 1816, KING, MON, 'probable', 'king 1 January 1806 – 30 October 1816', '1806年1月1日—1816年10月30日为国王'),
    ('R016830', 'William I', None, 1816, 1864, KING, MON, 'probable', '30 October 1816 – 25 June 1864', '1816年10月30日—1864年6月25日'),
    ('R016831', 'Charles I', None, 1864, 1871, KING, MON, 'probable', 'from 25 June 1864 (to 1891; to 1871 here)', '1864年6月25日起（至1891年；本库止于1871年）'),
    ('', 'Hans Otto von der Lühe', '汉斯·奥托·冯·德尔吕厄', 1817, 1821, MP, HOG, 'probable', 'first President of the Privy Council and the Ministry of State, 18 November 1817 – 29 July 1821', '首任枢密院暨国务部主席，1817年11月18日—1821年7月29日'),
    ('', 'Christian Friedrich von Otto', '克里斯蒂安·弗里德里希·冯·奥托', 1821, 1831, MP, HOG, 'probable', '29 July 1821 – 15 November 1831', '1821年7月29日—1831年11月15日'),
    ('', 'Paul von Maucler', '保罗·冯·毛克勒', 1831, 1848, MP, HOG, 'probable', '15 November 1831 – 9 March 1848', '1831年11月15日—1848年3月9日'),
    ('', 'Friedrich Römer', '弗里德里希·勒默尔', 1848, 1849, MP, HOG, 'probable', 'March ministry, 9 March 1848 – 28 October 1849', '三月内阁，1848年3月9日—1849年10月28日'),
    ('', 'Johannes von Schlayer', '约翰内斯·冯·施莱尔', 1849, 1850, MP, HOG, 'probable', '28 October 1849 – 2 July 1850', '1849年10月28日—1850年7月2日'),
    ('', 'Joseph von Linden', '约瑟夫·冯·林登', 1850, 1864, MP, HOG, 'probable', '2 July 1850 – 21 September 1864', '1850年7月2日—1864年9月21日'),
    ('', 'Karl von Varnbüler', '卡尔·冯·瓦恩比勒', 1864, 1870, MP, HOG, 'probable', '21 September 1864 – 31 August 1870', '1864年9月21日—1870年8月31日'),
    ('', 'Adolf von Taube', '阿道夫·冯·陶贝', 1870, 1871, MP, HOG, 'probable', 'acting, 31 August 1870 – 9 January 1871', '代理，1870年8月31日—1871年1月9日', ACT),
    ('', 'August von Wächter', '奥古斯特·冯·韦希特尔', 1871, 1871, MP, HOG, 'probable', 'from 9 January 1871 (to 1876; to 1871 here)', '1871年1月9日起（至1876年；本库止于1871年）')],
    W + ';' + WSG, WSL_)
# Liechtenstein
LLI = ('enwiki "List of monarchs of Liechtenstein" and "List of heads of government of Liechtenstein"', '英文维基“列支敦士登君主列表”与“列支敦士登政府首脑列表”')
RUN(LIE, [
    ('R016268', 'Johann II', None, 1866, 1929, PRINCE, MON, 'probable', 'prince from 12 November 1858, counted here from 1866 (R3 d); d. 11 February 1929', '1858年11月12日起为亲王，本库自1866年起算（R3 d）；1929年2月11日卒', 'Johann the Good', '善良的约翰'),
    ('R016269', 'Franz I', None, 1929, 1938, PRINCE, MON, 'probable', '11 February 1929 – 25 July 1938', '1929年2月11日—1938年7月25日'),
    ('R016270', 'Franz Joseph II', None, 1938, 1989, PRINCE, MON, 'probable', '25 July 1938 – 13 November 1989; the first prince to live in Vaduz; Hans-Adam his deputy from 26 August 1984', '1938年7月25日—1989年11月13日；首位居于瓦杜兹之亲王；1984年8月26日起汉斯-亚当为其代行'),
    ('R016271', 'Hans-Adam II', None, 1989, '', PRINCE, MON, 'probable', 'from 13 November 1989', '1989年11月13日起'),
    ('', 'Alois', '阿洛伊斯', 2004, '', REGN, REG, 'probable', 'Hereditary Prince; exercises the sovereign\'s powers as his father\'s deputy (Stellvertreter) from 15 August 2004', '世子；2004年8月15日起作为其父之代行行使君主权力', 'Hereditary Prince Alois', '阿洛伊斯世子'),
    ('', 'Karl Haus von Hausen', '卡尔·豪斯·冯·豪森', 1866, 1884, LV, HOG, 'probable', 'Landesverweser from April 1861 (counted here from 1866) to 23 September 1884', '1861年4月起为执政长官（本库自1866年起算），至1884年9月23日'),
    ('', 'Carl von In der Maur', '卡尔·冯·因德尔毛尔', 1884, 1892, LV, HOG, 'probable', 'first term, 23 September 1884 – 5 September 1892', '第一任，1884年9月23日—1892年9月5日'),
    ('', 'Friedrich Stellwag von Carion', '弗里德里希·施特尔瓦格·冯·卡里翁', 1892, 1896, LV, HOG, 'probable', '5 September 1892 – 24 October 1896', '1892年9月5日—1896年10月24日'),
    ('', 'Carl von In der Maur', '卡尔·冯·因德尔毛尔', 1897, 1913, LV, HOG, 'probable', 'second term, 4 January 1897 (WorldStatesmen: 30 October 1896) – 11 December 1913', '第二任，1897年1月4日（WorldStatesmen作1896年10月30日）—1913年12月11日'),
    ('', 'Josef Ospelt', '约瑟夫·奥斯佩尔特', 1913, 1914, LV, HOG, 'probable', 'acting, 11 December 1913 – 1 April 1914', '代理，1913年12月11日—1914年4月1日', ACT),
    ('', 'Leopold von Imhof', '莱奥波德·冯·伊姆霍夫', 1914, 1918, LV, HOG, 'probable', '1 April 1914 – 7 November 1918, when the Landtag replaced him by a provisional committee', '1914年4月1日—1918年11月7日，是日邦议会以临时委员会取代之'),
    ('', 'Martin Ritter', '马丁·里特尔', 1918, 1918, PEC, HOG, 'probable', '7 November – 13 December 1918 (WorldStatesmen; enwiki to 7 December)', '1918年11月7日—12月13日（WorldStatesmen；英文维基作至12月7日）'),
    ('', 'Prince Karl Aloys', '卡尔·阿洛伊斯亲王', 1918, 1920, LV, HOG, 'probable', '13 December 1918 – 15 September 1920', '1918年12月13日—1920年9月15日', 'Karl Aloys of Liechtenstein', '列支敦士登的卡尔·阿洛伊斯'),
    ('', 'Josef Peer', '约瑟夫·佩尔', 1920, 1921, LV, HOG, 'probable', '15 September 1920 – 23 March 1921', '1920年9月15日—1921年3月23日'),
    ('', 'Josef Ospelt', '约瑟夫·奥斯佩尔特', 1921, 1921, LV, HOG, 'probable', 'Landesverweser from 23 March 1921 (acting for Peer to 4 April) until the constitution of 5 October 1921', '1921年3月23日起为执政长官（至4月4日代理佩尔），至1921年10月5日宪法'),
    ('', 'Josef Ospelt', '约瑟夫·奥斯佩尔特', 1921, 1922, PM, HOG, 'probable', 'first head of government (Regierungschef), 5 October 1921 – 4 May 1922; Feger\'s and Gubelmann\'s acting terms (May–June 1922, under a month) left out', '首任政府首脑，1921年10月5日—1922年5月4日；费格与古贝尔曼之代理（1922年5—6月，不足一个月）不列'),
    ('', 'Gustav Schädler', '古斯塔夫·舍德勒', 1922, 1928, PM, HOG, 'probable', '10 June 1922 – 24 June 1928', '1922年6月10日—1928年6月24日'),
    ('', 'Prince Alfred', '阿尔弗雷德亲王', 1928, 1928, PM, HOG, 'probable', 'acting, 24 June – 4 August 1928', '代理，1928年6月24日—8月4日', 'Alfred of Liechtenstein', '列支敦士登的阿尔弗雷德', ACT),
    ('', 'Josef Hoop', '约瑟夫·霍普', 1928, 1945, PM, HOG, 'probable', '4 August 1928 – 3 September 1945', '1928年8月4日—1945年9月3日'),
    ('', 'Alexander Frick', '亚历山大·弗里克', 1945, 1962, PM, HOG, 'probable', '3 September 1945 – 16 July 1962', '1945年9月3日—1962年7月16日'),
    ('', 'Gerard Batliner', '格拉德·巴特利纳', 1962, 1970, PM, HOG, 'probable', '16 July 1962 – 18 March 1970', '1962年7月16日—1970年3月18日'),
    ('', 'Alfred Hilbe', '阿尔弗雷德·希尔贝', 1970, 1974, PM, HOG, 'probable', '18 March 1970 – 27 March 1974', '1970年3月18日—1974年3月27日'),
    ('', 'Walter Kieber', '瓦尔特·基伯', 1974, 1978, PM, HOG, 'probable', '27 March 1974 – 26 April 1978', '1974年3月27日—1978年4月26日'),
    ('', 'Hans Brunhart', '汉斯·布伦哈特', 1978, 1993, PM, HOG, 'probable', '26 April 1978 – 26 May 1993', '1978年4月26日—1993年5月26日'),
    ('', 'Markus Büchel', '马库斯·比歇尔', 1993, 1993, PM, HOG, 'probable', '26 May – 15 December 1993', '1993年5月26日—12月15日'),
    ('', 'Mario Frick', '马里奥·弗里克', 1993, 2001, PM, HOG, 'probable', '15 December 1993 – 5 April 2001', '1993年12月15日—2001年4月5日'),
    ('', 'Otmar Hasler', '奥特马尔·哈斯勒', 2001, 2009, PM, HOG, 'probable', '5 April 2001 – 25 March 2009', '2001年4月5日—2009年3月25日'),
    ('', 'Klaus Tschütscher', '克劳斯·楚切尔', 2009, 2013, PM, HOG, 'probable', '25 March 2009 – 27 March 2013', '2009年3月25日—2013年3月27日'),
    ('', 'Adrian Hasler', '阿德里安·哈斯勒', 2013, 2021, PM, HOG, 'probable', '27 March 2013 – 25 March 2021', '2013年3月27日—2021年3月25日'),
    ('', 'Daniel Risch', '丹尼尔·里施', 2021, 2025, PM, HOG, 'probable', '25 March 2021 – 10 April 2025', '2021年3月25日—2025年4月10日'),
    ('', 'Brigitte Haas', '布丽吉特·哈斯', 2025, '', PM, HOG, 'probable', 'from 10 April 2025, the first woman in the office (checked on the web, 2026-11-19)', '2025年4月10日起，首位女性任此职（2026年11月19日网上核对）', {'src': W + ';' + WSL + ';' + LUSA})],
    W + ';' + WSL, LLI)
# Nassau
RUN(NAS, [
    ('R016809', 'Frederick Augustus', None, 1806, 1816, DUKE, MON, 'probable', 'Prince of Nassau-Usingen, duke 30 August 1806 – 24 March 1816, ruling jointly with Frederick William of Nassau-Weilburg', '拿骚-乌辛根亲王，1806年8月30日—1816年3月24日为公爵，与拿骚-魏尔堡之腓特烈·威廉共治'),
    ('', 'Frederick William', '腓特烈·威廉', 1806, 1816, PRINCE, MON, 'probable', 'Prince of Nassau-Weilburg, joint ruler of the duchy 30 August 1806 – 9 January 1816 under the union treaty', '拿骚-魏尔堡亲王，依合并条约于1806年8月30日—1816年1月9日共治公国'),
    ('R016810', 'William', None, 1816, 1839, DUKE, MON, 'probable', '9 January 1816 (sole duke from 24 March) – 20 August 1839', '1816年1月9日（3月24日起为唯一公爵）—1839年8月20日'),
    ('R016811', 'Adolphe', None, 1839, 1866, DUKE, MON, 'probable', '20 August 1839 – 20 September 1866 (fled 14 July 1866); Grand Duke of Luxembourg 1890–1905', '1839年8月20日—1866年9月20日（1866年7月14日出逃）；1890—1905年为卢森堡大公'),
    ('', 'Ernst Marschall von Bieberstein', '恩斯特·马沙尔·冯·比伯施泰因', 1815, 1834, MP, HOG, 'probable', 'Directing Minister of State (Dirigierender Staatsminister) from January 1815 to 22 January 1834; joint minister of state with Hans von Gagern from 1806', '1815年1月起为首席国务大臣，至1834年1月22日；1806年起与汉斯·冯·加格恩同为国务大臣'),
    ('', 'Carl Wilderich von Walderdorff', '卡尔·威尔德里希·冯·瓦尔德多夫', 1834, 1842, MP, HOG, 'probable', '3 July 1834 – 19 July 1842', '1834年7月3日—1842年7月19日'),
    ('', 'Friedrich von Bock und Hermsdorf', '弗里德里希·冯·博克-赫尔姆斯多夫', 1842, 1843, MP, HOG, 'probable', 'acting, 1842 – 1843', '代理，1842—1843年', ACT),
    ('', 'Emil von Dungern', '埃米尔·冯·敦格恩', 1843, 1848, MP, HOG, 'probable', '3 December 1843 – April 1848', '1843年12月3日—1848年4月'),
    ('', 'August Hergenhahn', '奥古斯特·黑根哈恩', 1848, 1849, MP, HOG, 'probable', 'March ministry, 16 April 1848 – 11 June 1849; his acting term under Prussian occupation (September–December 1866) left out', '三月内阁，1848年4月16日—1849年6月11日；普鲁士占领下之代理（1866年9—12月）不列'),
    ('', 'Friedrich von Wintzingerode', '弗里德里希·冯·温青格罗德', 1849, 1852, MP, HOG, 'probable', '11 June 1849 – 7 February 1852', '1849年6月11日—1852年2月7日'),
    ('', 'August zu Sayn-Wittgenstein-Berleburg', '奥古斯特·楚·赛恩-维特根施泰因-贝勒堡', 1852, 1866, MP, HOG, 'probable', '7 February 1852 – 31 July 1866', '1852年2月7日—1866年7月31日')],
    W + ';' + WSG, WSL_)
# Hesse-Darmstadt
RUN(HDA, [
    ('R016818', 'Louis I', None, 1806, 1830, GD, MON, 'probable', 'Landgrave Louis X from 1790; grand duke 13 August 1806 – 6 April 1830', '1790年起为方伯路易十世；1806年8月13日—1830年4月6日为大公'),
    ('R016819', 'Louis II', None, 1830, 1848, GD, MON, 'probable', '6 April 1830 – 16 June 1848; his son co-regent from 5 March 1848', '1830年4月6日—1848年6月16日；1848年3月5日起其子为共同摄政'),
    ('R016820', 'Louis III', None, 1848, 1871, GD, MON, 'probable', '16 June 1848 (co-regent from 5 March) to 1877; to 1871 here', '1848年6月16日（3月5日起为共同摄政）至1877年；本库止于1871年'),
    ('', 'Karl von Grolman', '卡尔·冯·格罗尔曼', 1821, 1829, MP, HOG, 'probable', 'first chairman of the General Ministry (Vorsitzender des Gesamtministeriums), 28 May 1821 – 14 February 1829', '首任总内阁主席，1821年5月28日—1829年2月14日'),
    ('', 'Karl du Bos du Thil', '卡尔·杜·博斯·杜·蒂尔', 1829, 1848, MP, HOG, 'probable', 'February 1829 – 5 March 1848', '1829年2月—1848年3月5日'),
    ('', 'Heinrich von Gagern', '海因里希·冯·加格恩', 1848, 1848, MP, HOG, 'probable', 'Ministerpräsident, 5 March – 2 June 1848; then president of the Frankfurt National Assembly', '首相，1848年3月5日—6月2日；其后任法兰克福国民议会议长'),
    ('', 'Carl Wilhelm Zimmermann', '卡尔·威廉·齐默尔曼', 1848, 1848, MP, HOG, 'probable', '2 June – 16 July 1848', '1848年6月2日—7月16日'),
    ('', 'Heinrich Karl Jaup', '海因里希·卡尔·约普', 1848, 1850, MP, HOG, 'probable', '16 July 1848 – 1 June 1850', '1848年7月16日—1850年6月1日'),
    ('', 'Reinhard von Dalwigk', '赖因哈德·冯·达尔维克', 1850, 1871, MP, HOG, 'probable', '1 June 1850 – 6 April 1871', '1850年6月1日—1871年4月6日')],
    W + ';' + WSG, WSL_)
# Mecklenburg-Schwerin
RUN(MEC, [
    ('R023997', 'Frederick Francis I', None, 1806, 1815, DUKE, MON, 'probable', 'duke from 1785; sovereign from 1806; in exile during the French occupation (December 1806 – July 1807); grand duke 14 June 1815', '1785年起为公爵；1806年起享有主权；法国占领期间流亡（1806年12月—1807年7月）；1815年6月14日为大公'),
    ('R017130', 'Frederick Francis I', None, 1815, 1837, GD, MON, 'probable', 'grand duke 14 June 1815 – 1 February 1837', '1815年6月14日—1837年2月1日为大公'),
    ('R017131', 'Paul Frederick', None, 1837, 1842, GD, MON, 'probable', '1 February 1837 – 7 March 1842', '1837年2月1日—1842年3月7日'),
    ('R017132', 'Frederick Francis II', None, 1842, 1867, GD, MON, 'probable', 'from 7 March 1842 (to 1883; to 1867 here)', '1842年3月7日起（至1883年；本库止于1867年）'),
    ('', 'Ludwig von Lützow', '路德维希·冯·吕措', 1849, 1850, MP, HOG, 'probable', 'first President of the General Ministry (Präsident des Gesamtministeriums), 10 October 1849 – 12 April 1850; first minister from 1840', '首任总内阁主席，1849年10月10日—1850年4月12日；1840年起为首席大臣'),
    ('', 'Hans Adolf Karl von Bülow', '汉斯·阿道夫·卡尔·冯·比洛', 1850, 1858, MP, HOG, 'probable', '12 April 1850 – 1 July 1858 (President of the State Ministry from 4 April 1853)', '1850年4月12日—1858年7月1日（1853年4月4日起为国务部主席）'),
    ('', 'Jasper von Oertzen', '雅斯珀·冯·厄尔岑', 1858, 1867, MP, HOG, 'probable', 'from 1 July 1858 (to 30 June 1869; to 1867 here)', '1858年7月1日起（至1869年6月30日；本库止于1867年）')],
    W + ';' + WSG, WSL_)
# Duchy of Brunswick
RUN(BRU, [
    ('', 'Frederick William', '弗里德里希·威廉', 1813, 1815, DUKE, MON, 'probable', 'duke from 1806, prevented from taking office; restored 6 November 1813, killed at Quatre Bras 16 June 1815', '1806年起为公爵而未能就位；1813年11月6日复位，1815年6月16日战死于四臂村', 'the Black Duke', '黑公爵'),
    ('', 'Charles II', '卡尔二世', 1815, 1830, DUKE, MON, 'probable', '16 June 1815 – 7 September 1830, when the revolution drove him out; declared unfit to rule 20 April 1831', '1815年6月16日—1830年9月7日，是日为革命所逐；1831年4月20日被宣布不适于统治'),
    ('', 'George', '乔治', 1815, 1823, REGT, REG, 'probable', 'regent for Charles II as Prince Regent and, from 1820, King George IV of the United Kingdom and Hanover, 16 June 1815 – 30 October 1823', '以英国摄政王（1820年起为英国与汉诺威国王乔治四世）身份为卡尔二世摄政，1815年6月16日—1823年10月30日', 'George IV', '乔治四世'),
    ('', 'William', '威廉', 1830, 1867, DUKE, MON, 'probable', 'took over the government after the revolution (September 1830), regent and from 20 April 1831 duke, to 1884; to 1867 here', '革命后接掌政务（1830年9月），初为摄政，1831年4月20日起为公爵，至1884年；本库止于1867年'),
    ('', 'Karl von der Schulenburg-Wolfsburg', '卡尔·冯·德尔舒伦堡-沃尔夫斯堡', 1813, 1814, MP, HOG, 'probable', 'chairman of the Government Commission, 27 December 1813 – March 1814', '政府委员会主席，1813年12月27日—1814年3月'),
    ('', 'Karl Friedrich Mens', '卡尔·弗里德里希·门斯', 1814, 1815, MP, HOG, 'probable', 'Directing Minister (Dirigierender Minister), March 1814 – 1815', '首席大臣，1814年3月—1815年'),
    ('', 'Karl von der Schulenburg-Wolfsburg', '卡尔·冯·德尔舒伦堡-沃尔夫斯堡', 1815, 1818, MP, HOG, 'probable', '21 October 1815 – 25 December 1818; the office vacant to January 1820', '1815年10月21日—1818年12月25日；此后至1820年1月空缺'),
    ('', 'Johann August Ernst von Alvensleben', '约翰·奥古斯特·恩斯特·冯·阿尔文斯莱本', 1820, 1823, MP, HOG, 'probable', 'January 1820 – 30 October 1823', '1820年1月—1823年10月30日'),
    ('', 'Wilhelm von Schmidt-Phiseldeck', '威廉·冯·施密特-菲泽尔德克', 1823, 1826, MP, HOG, 'probable', '30 October 1823 – 17 October 1826', '1823年10月30日—1826年10月17日'),
    ('', 'Gottfried Philipp von Bülow', '戈特弗里德·菲利普·冯·比洛', 1826, 1830, MP, HOG, 'probable', 'acting, 17 October 1826 – 16 October 1830', '代理，1826年10月17日—1830年10月16日', ACT),
    ('', 'Werner von Veltheim', '维尔纳·冯·费尔特海姆', 1830, 1832, MP, HOG, 'probable', '16 October 1830 – 31 December 1832; WorldStatesmen lists no directing minister 1833–1842', '1830年10月16日—1832年12月31日；WorldStatesmen未列1833—1842年之首席大臣'),
    ('', 'Werner von Veltheim', '维尔纳·冯·费尔特海姆', 1843, 1848, MP, HOG, 'probable', 'Minister of State, 31 January 1843 – 16 March 1848; Koch\'s six days (March 1848) left out', '国务大臣，1843年1月31日—1848年3月16日；科赫之六日任期（1848年3月）不列'),
    ('', 'Wilhelm von Schleinitz', '威廉·冯·施莱尼茨', 1848, 1856, MP, HOG, 'probable', '22 March 1848 – 3 November 1856', '1848年3月22日—1856年11月3日'),
    ('', 'August von Geyso', '奥古斯特·冯·盖索', 1856, 1861, MP, HOG, 'probable', '3 November 1856 – 26 November 1861', '1856年11月3日—1861年11月26日'),
    ('', 'Asche von Campe', '阿舍·冯·坎佩', 1861, 1867, MP, HOG, 'probable', 'from 1 December 1861 (to 1874; to 1867 here)', '1861年12月1日起（至1874年；本库止于1867年）')],
    W + ';' + WSG, ('enwiki "Duchy of Brunswick" and WorldStatesmen "German States"', '英文维基“不伦瑞克公国”与WorldStatesmen“德意志诸邦”'))
# Austria-Hungary: the monarchs, and the heads of the two governments (D3 a)
LAH = ('enwiki "List of minister-presidents of Austria" and "List of prime ministers of Hungary"', '英文维基“奥地利首相列表”与“匈牙利总理列表”')
RUN(AH, [
    ('R018848', 'Franz Joseph I', None, 1867, 1916, EMP, MON, 'probable', 'Emperor of Austria from 1848; King of Hungary, crowned 8 June 1867; d. 21 November 1916', '1848年起为奥地利皇帝；匈牙利国王，1867年6月8日加冕；1916年11月21日卒'),
    ('R018849', 'Charles I', None, 1916, 1918, EMP, MON, 'probable', '21 November 1916 – 11 November 1918 (Hungary 13 November); as King of Hungary Charles IV', '1916年11月21日—1918年11月11日（匈牙利为11月13日）；作为匈牙利国王为卡尔四世', 'Charles IV', '卡尔四世')],
    W + ';' + WSA, ('enwiki "List of rulers of Austria"', '英文维基“奥地利统治者列表”'))
A_ = 'Minister-President of Austria (Cisleithania), '
A_Z = '奥地利（内莱塔尼亚）首相，'
H_ = 'Prime Minister of Hungary, '
H_Z = '匈牙利总理，'
AHG = [
    ('Friedrich Ferdinand von Beust', '弗里德里希·斐迪南·冯·博伊斯特', 1867, 1867, '7 February – 30 December 1867; also common foreign minister to 1871', '1867年2月7日—12月30日；兼共同外交大臣至1871年', 'A'),
    ('Karl von Auersperg', '卡尔·冯·奥尔施佩格', 1867, 1868, '30 December 1867 – 24 September 1868', '1867年12月30日—1868年9月24日', 'A'),
    ('Eduard Taaffe', '爱德华·塔费', 1868, 1870, 'first term, 24 September 1868 – 15 January 1870 (acting to April 1869)', '第一任，1868年9月24日—1870年1月15日（至1869年4月为代理）', 'A'),
    ('Ignaz von Plener', '伊格纳茨·冯·普勒纳', 1870, 1870, '15 January – 1 February 1870', '1870年1月15日—2月1日', 'A'),
    ('Leopold Hasner von Artha', '莱奥波德·哈斯纳·冯·阿尔塔', 1870, 1870, '1 February – 12 April 1870', '1870年2月1日—4月12日', 'A'),
    ('Alfred Józef Potocki', '阿尔弗雷德·约瑟夫·波托茨基', 1870, 1871, '12 April 1870 – 6 February 1871', '1870年4月12日—1871年2月6日', 'A'),
    ('Karl Sigmund von Hohenwart', '卡尔·西格蒙德·冯·霍恩瓦特', 1871, 1871, '6 February – 30 October 1871; Holzgethan\'s acting term (26 days) left out', '1871年2月6日—10月30日；霍尔茨格坦之代理（26日）不列', 'A'),
    ('Adolf von Auersperg', '阿道夫·冯·奥尔施佩格', 1871, 1879, '25 November 1871 – 15 February 1879', '1871年11月25日—1879年2月15日', 'A'),
    ('Karl von Stremayr', '卡尔·冯·施特雷迈尔', 1879, 1879, 'acting, 15 February – 12 August 1879', '代理，1879年2月15日—8月12日', 'Aa'),
    ('Eduard Taaffe', '爱德华·塔费', 1879, 1893, 'second term, 12 August 1879 – 11 November 1893', '第二任，1879年8月12日—1893年11月11日', 'A'),
    ('Alfred III of Windisch-Grätz', '阿尔弗雷德三世·楚·温迪施-格雷茨', 1893, 1895, '11 November 1893 – 19 June 1895', '1893年11月11日—1895年6月19日', 'A'),
    ('Erich von Kielmansegg', '埃里希·冯·基尔曼斯埃格', 1895, 1895, 'acting, 19 June – 30 September 1895', '代理，1895年6月19日—9月30日', 'Aa'),
    ('Kasimir Felix Badeni', '卡齐米日·费利克斯·巴德尼', 1895, 1897, '30 September 1895 – 30 November 1897', '1895年9月30日—1897年11月30日', 'A'),
    ('Paul Gautsch von Frankenthurn', '保罗·高奇·冯·弗兰肯图恩', 1897, 1898, 'first term, 30 November 1897 – 5 March 1898', '第一任，1897年11月30日—1898年3月5日', 'A'),
    ('Franz von Thun und Hohenstein', '弗朗茨·冯·图恩-霍恩施泰因', 1898, 1899, '5 March 1898 – 2 October 1899', '1898年3月5日—1899年10月2日', 'A'),
    ('Manfred von Clary-Aldringen', '曼弗雷德·冯·克拉里-阿尔德林根', 1899, 1899, '2 October – 21 December 1899; Wittek\'s acting term (28 days) left out', '1899年10月2日—12月21日；维特克之代理（28日）不列', 'A'),
    ('Ernest von Koerber', '恩斯特·冯·克尔伯', 1900, 1904, 'first term, 18 January 1900 – 31 December 1904', '第一任，1900年1月18日—1904年12月31日', 'A'),
    ('Paul Gautsch von Frankenthurn', '保罗·高奇·冯·弗兰肯图恩', 1904, 1906, 'second term, 31 December 1904 (WorldStatesmen; enwiki misprints 1904 for the start) – 2 May 1906', '第二任，1904年12月31日（WorldStatesmen）—1906年5月2日', 'A'),
    ('Konrad zu Hohenlohe-Schillingsfürst', '康拉德·楚·霍恩洛厄-希灵斯菲斯特', 1906, 1906, '2 May – 2 June 1906', '1906年5月2日—6月2日', 'A'),
    ('Max Wladimir von Beck', '马克斯·弗拉基米尔·冯·贝克', 1906, 1908, '2 June 1906 – 15 November 1908; universal male suffrage (1907)', '1906年6月2日—1908年11月15日；男子普选（1907年）', 'A'),
    ('Richard von Bienerth-Schmerling', '里夏德·冯·比纳特-施默林', 1908, 1911, '15 November 1908 – 28 June 1911', '1908年11月15日—1911年6月28日', 'A'),
    ('Paul Gautsch von Frankenthurn', '保罗·高奇·冯·弗兰肯图恩', 1911, 1911, 'third term, 28 June – 3 November 1911', '第三任，1911年6月28日—11月3日', 'A'),
    ('Karl von Stürgkh', '卡尔·冯·施蒂尔格克', 1911, 1916, '3 November 1911 – 21 October 1916 (assassinated); Georgi\'s acting week left out', '1911年11月3日—1916年10月21日（遇刺）；格奥尔吉之代理一周不列', 'A'),
    ('Ernest von Koerber', '恩斯特·冯·克尔伯', 1916, 1916, 'second term, 28 October – 20 December 1916', '第二任，1916年10月28日—12月20日', 'A'),
    ('Heinrich Clam-Martinic', '海因里希·克拉姆-马丁尼茨', 1916, 1917, '20 December 1916 – 23 June 1917', '1916年12月20日—1917年6月23日', 'A'),
    ('Ernst Seidler von Feuchtenegg', '恩斯特·赛德勒·冯·福伊希滕埃格', 1917, 1918, '23 June 1917 – 27 July 1918', '1917年6月23日—1918年7月27日', 'A'),
    ('Max Hussarek von Heinlein', '马克斯·胡萨雷克·冯·海因莱因', 1918, 1918, '27 July – 27 October 1918', '1918年7月27日—10月27日', 'A'),
    ('Heinrich Lammasch', '海因里希·拉马施', 1918, 1918, '27 October – 11 November 1918, the last', '1918年10月27日—11月11日，末任', 'A'),
    ('Gyula Andrássy', '安德拉希·久洛', 1867, 1871, '17 February 1867 (sworn 10 March per WorldStatesmen) – 14 November 1871; common foreign minister 1871–1879', '1867年2月17日（据WorldStatesmen 3月10日就职）—1871年11月14日；1871—1879年任共同外交大臣', 'H'),
    ('Menyhért Lónyay', '洛尼奥伊·门海尔特', 1871, 1872, '14 November 1871 – 4 December 1872', '1871年11月14日—1872年12月4日', 'H'),
    ('József Szlávy', '斯拉维·约瑟夫', 1872, 1874, '4 December 1872 – 21 March 1874', '1872年12月4日—1874年3月21日', 'H'),
    ('István Bittó', '比托·伊什特万', 1874, 1875, '21 March 1874 – 2 March 1875', '1874年3月21日—1875年3月2日', 'H'),
    ('Béla Wenckheim', '文克海姆·贝拉', 1875, 1875, '2 March – 20 October 1875', '1875年3月2日—10月20日', 'H'),
    ('Kálmán Tisza', '蒂萨·卡尔曼', 1875, 1890, '20 October 1875 – 13 March 1890', '1875年10月20日—1890年3月13日', 'H'),
    ('Gyula Szapáry', '萨帕里·久洛', 1890, 1892, '13 March 1890 – 17 November 1892', '1890年3月13日—1892年11月17日', 'H'),
    ('Sándor Wekerle', '韦凯尔莱·山多尔', 1892, 1895, 'first term, 17 November 1892 – 14 January 1895', '第一任，1892年11月17日—1895年1月14日', 'H'),
    ('Dezső Bánffy', '班菲·德热', 1895, 1899, '14 January 1895 – 26 February 1899', '1895年1月14日—1899年2月26日', 'H'),
    ('Kálmán Széll', '塞尔·卡尔曼', 1899, 1903, '26 February 1899 – 27 June 1903', '1899年2月26日—1903年6月27日', 'H'),
    ('Károly Khuen-Héderváry', '库恩-海代尔瓦里·卡罗伊', 1903, 1903, 'first term, 27 June – 3 November 1903', '第一任，1903年6月27日—11月3日', 'H'),
    ('István Tisza', '蒂萨·伊什特万', 1903, 1905, 'first term, 3 November 1903 – 18 June 1905', '第一任，1903年11月3日—1905年6月18日', 'H'),
    ('Géza Fejérváry', '费耶尔瓦里·盖佐', 1905, 1906, '18 June 1905 – 8 April 1906, a non-parliamentary government', '1905年6月18日—1906年4月8日，非议会政府', 'H'),
    ('Sándor Wekerle', '韦凯尔莱·山多尔', 1906, 1910, 'second term, 8 April 1906 – 17 January 1910', '第二任，1906年4月8日—1910年1月17日', 'H'),
    ('Károly Khuen-Héderváry', '库恩-海代尔瓦里·卡罗伊', 1910, 1912, 'second term, 17 January 1910 – 22 April 1912', '第二任，1910年1月17日—1912年4月22日', 'H'),
    ('László Lukács', '卢卡奇·拉斯洛', 1912, 1913, '22 April 1912 – 10 June 1913', '1912年4月22日—1913年6月10日', 'H'),
    ('István Tisza', '蒂萨·伊什特万', 1913, 1917, 'second term, 10 June 1913 – 15 June 1917', '第二任，1913年6月10日—1917年6月15日', 'H'),
    ('Móric Esterházy', '埃斯泰尔哈齐·莫里茨', 1917, 1917, '15 June – 20 August 1917', '1917年6月15日—8月20日', 'H'),
    ('Sándor Wekerle', '韦凯尔莱·山多尔', 1917, 1918, 'third term, 20 August 1917 – 30 October 1918; Hadik\'s one day left out', '第三任，1917年8月20日—1918年10月30日；哈迪克之一日任期不列', 'H'),
    ('Mihály Károlyi', '卡罗伊·米哈伊', 1918, 1918, 'appointed by Charles IV, 31 October – 16 November 1918, then head of the People\'s Republic (B6)', '卡尔四世任命，1918年10月31日—11月16日，其后为人民共和国首脑（B6）', 'H')]
for en, zh, s, e, xe, xz, k in AHG:
    if k.startswith('A'):
        R(AH, '', en, zh, s, e, MP, HOG, x_en=A_ + xe, x_zh=A_Z + xz, src=W + ';' + WSA, lst=LAH, acting='true' if k == 'Aa' else 'false')
    else:
        R(AH, '', en, zh, s, e, PM, HOG, x_en=H_ + xe, x_zh=H_Z + xz, src=W + ';' + WSH, lst=LAH)
# German Empire
LGE = ('enwiki "List of chancellors of Germany"', '英文维基“德国总理列表”')
RUN(GER, [
    ('R019102', 'Wilhelm I', None, 1867, 1888, EMP, MON, 'probable', 'King of Prussia; holder of the federal presidency (Bundespräsidium) from 1 July 1867, German Emperor from 1 January 1871 (proclaimed 18 January); d. 9 March 1888', '普鲁士国王；1867年7月1日起掌邦联主席，1871年1月1日起为德意志皇帝（1月18日宣告）；1888年3月9日卒'),
    ('R019103', 'Frederick III', None, 1888, 1888, EMP, MON, 'probable', '9 March – 15 June 1888', '1888年3月9日—6月15日'),
    ('R019104', 'Wilhelm II', None, 1888, 1918, EMP, MON, 'probable', '15 June 1888 – 9 November 1918 (abdication announced; signed 28 November)', '1888年6月15日—1918年11月9日（宣布退位；11月28日签署）'),
    ('', 'Otto von Bismarck', '奥托·冯·俾斯麦', 1867, 1871, CH, HOG, 'probable', 'Federal Chancellor of the North German Confederation, 1 July 1867 – 21 March 1871', '北德意志邦联首相，1867年7月1日—1871年3月21日'),
    ('', 'Otto von Bismarck', '奥托·冯·俾斯麦', 1871, 1890, CH, HOG, 'probable', 'Reich Chancellor, 21 March 1871 – 20 March 1890', '帝国首相，1871年3月21日—1890年3月20日'),
    ('', 'Leo von Caprivi', '列奥·冯·卡普里维', 1890, 1894, CH, HOG, 'probable', '20 March 1890 – 26 October 1894', '1890年3月20日—1894年10月26日'),
    ('', 'Chlodwig zu Hohenlohe-Schillingsfürst', '克洛德维希·楚·霍恩洛厄-希灵斯菲斯特', 1894, 1900, CH, HOG, 'probable', '29 October 1894 – 17 October 1900', '1894年10月29日—1900年10月17日'),
    ('', 'Bernhard von Bülow', '伯恩哈德·冯·比洛', 1900, 1909, CH, HOG, 'probable', '17 October 1900 – 14 July 1909', '1900年10月17日—1909年7月14日'),
    ('', 'Theobald von Bethmann Hollweg', '特奥巴尔德·冯·贝特曼-霍尔维格', 1909, 1917, CH, HOG, 'probable', '14 July 1909 – 13 July 1917', '1909年7月14日—1917年7月13日'),
    ('', 'Georg Michaelis', '格奥尔格·米夏埃利斯', 1917, 1917, CH, HOG, 'probable', '14 July – 1 November 1917', '1917年7月14日—11月1日'),
    ('', 'Georg von Hertling', '格奥尔格·冯·赫特林', 1917, 1918, CH, HOG, 'probable', '1 November 1917 – 30 September 1918', '1917年11月1日—1918年9月30日'),
    ('', 'Max von Baden', '马克斯·冯·巴登', 1918, 1918, CH, HOG, 'probable', '3 October – 9 November 1918; handed the office to Ebert (B6, the German Reich)', '1918年10月3日—11月9日；将职务交予艾伯特（B6，德国）', 'Prince Maximilian of Baden', '巴登亲王马克西米利安')],
    W + ';' + WSG, LGE)
LEFT = LEG_RIDS - USED
assert not LEFT, sorted(LEFT)

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
ALL = [HKA, BAD, WUE, LIE, NAS, HDA, MEC, AH, GER, BRU]
for pid in ALL_LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    lo = s if s is not None else int(sps[0]['start'])
    hi = e if e is not None else (int(sps[-1]['end']) if sps[-1]['end'] else 9999)
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    parts = []
    for x in sps:
        a_, b_ = max(lo, int(x['start'])), min(hi, int(x['end']) if x['end'] else 9999)
        if a_ < b_ or (a_ == b_ and lo == hi):
            parts.append((a_, b_))
    best = max(parts, key=lambda q: q[1] - q[0])
    for a_, b_ in parts:
        d.add_attribute(pid, attr, val, role, start=a_, end='' if b_ == 9999 else b_, is_primary=primary if (a_, b_) == best else F, source=src, **kw)
CATH, PROT, OFF, GTY, REL, LANG, ETH, CAP = 'rel.catholicism', 'rel.protestantism', 'official', 'government_type', 'religion', 'language', 'ethnic_group', 'capital'
MONA, CONS = 'gov.mon', 'gov.mon.constitutional'
GERM = ('Germans', '德意志人')
def STD(pid, rel, rel_en, rel_zh, cap, cap_en, cap_zh, rel2=None):
    A(pid, REL, rel, OFF, N_, N_, T, rel_en, rel_zh)
    if rel2:
        A(pid, REL, rel2[0], OFF, N_, N_, F, rel2[1], rel2[2])
    A(pid, LANG, 'lang.german', OFF, N_, N_, T, 'German', '德语')
    A(pid, ETH, 'eth.german', 'ruling', N_, N_, T, *GERM)
    A(pid, CAP, cap, 'seat', N_, N_, T, cap_en, cap_zh)
A(HKA, GTY, MONA, '', N_, 1831, T, 'Elector ruling without a constitution; the estates not summoned after 1815', '选帝侯无宪法统治；1815年后未召集等级会议')
A(HKA, GTY, CONS, '', 1831, N_, F, 'Constitution of 5 January 1831 with a single-chamber Landtag; suspended 1850–1862 (Hassenpflug\'s decrees, the constitution of 1852)', '1831年1月5日宪法，设一院制邦议会；1850—1862年中止（哈森普夫卢格之法令，1852年宪法）')
STD(HKA, PROT, 'Reformed and Lutheran Protestantism, the state church', '归正宗与路德宗新教，国家教会', 'place.kassel', 'Kassel', '卡塞尔', (CATH, 'Catholicism in Fulda and the lands gained in 1803–1815', '富尔达及1803—1815年所得诸地之天主教'))
A(BAD, GTY, MONA, '', N_, 1818, F, 'Elector, then grand duke with a centralised bureaucracy', '选帝侯，继为大公，行集权官僚统治')
A(BAD, GTY, CONS, '', 1818, N_, T, 'Constitution of 22 August 1818 with a bicameral Landtag; the revolutionary republic of May–June 1849 noted', '1818年8月22日宪法，设两院制邦议会；1849年5—6月之革命共和国见注')
STD(BAD, CATH, 'Catholicism, the faith of about two-thirds after 1803 (the Protestant grand dukes ruled a Catholic majority); Protestant union church (1821)', '天主教，1803年后约三分之二人口之信仰（新教大公统治天主教多数）；新教联合教会（1821年）', 'place.karlsruhe', 'Karlsruhe', '卡尔斯鲁厄', (PROT, 'Protestantism, the ruling house and the old margraviate', '新教，统治家族与旧边伯国'))
A(WUE, GTY, MONA, '', N_, 1806, F, 'Duke and elector with the old estates\' constitution (the Tübingen treaty), abolished 30 December 1805', '公爵兼选帝侯，保有旧等级宪制（图宾根条约），1805年12月30日废除')
A(WUE, GTY, 'gov.mon.absolute', '', 1806, 1819, F, 'Frederick I\'s absolute kingdom without estates', '腓特烈一世无等级会议之专制王国')
A(WUE, GTY, CONS, '', 1819, N_, T, 'Constitution of 25 September 1819, agreed with the estates, with a bicameral Landtag', '1819年9月25日与等级会议议定之宪法，设两院制邦议会')
STD(WUE, PROT, 'Lutheran Protestantism, the state church', '路德宗新教，国家教会', 'place.stuttgart', 'Stuttgart', '斯图加特', (CATH, 'Catholicism in the lands gained after 1803, about a third of the people', '1803年后所得诸地之天主教，约三分之一人口'))
A(LIE, GTY, CONS, '', N_, N_, T, 'Constitutional monarchy: the constitution of 1862 with a Landtag; the constitution of 5 October 1921 on a monarchic and democratic-parliamentary basis, revised by referendum (2003)', '君主立宪：1862年宪法设邦议会；1921年10月5日宪法以君主与民主议会为基础，2003年经公投修订')
STD(LIE, CATH, 'Catholicism, the state church', '天主教，国家教会', 'place.vaduz', 'Vaduz (the princes resided in Vienna until 1938)', '瓦杜兹（亲王至1938年居于维也纳）')
A(NAS, GTY, MONA, '', N_, 1814, F, 'Duchy under joint rulers with a centralised administration', '共治之公国，行集权行政')
A(NAS, GTY, CONS, '', 1814, N_, T, 'Constitution of 1–2 September 1814, the first in Germany, with a bicameral Landtag (first met 1818)', '1814年9月1—2日宪法，德意志首部宪法，设两院制邦议会（1818年首次开会）')
STD(NAS, PROT, 'Protestantism; the Nassau Union church (1817)', '新教；拿骚联合教会（1817年）', 'place.wiesbaden', 'Wiesbaden from 1816 (Weilburg and Biebrich before)', '1816年起为威斯巴登（此前为魏尔堡与比布里希）', (CATH, 'Catholicism, nearly half the people (the former electorates\' lands)', '天主教，近半人口（前选侯国诸领）'))
A(NAS, CAP, 'place.weilburg', 'secondary', 1806, 1816, F, 'Weilburg, the residence of the Weilburg line', '魏尔堡，魏尔堡系之驻地')
A(HDA, GTY, MONA, '', N_, 1820, F, 'Grand duke ruling without a constitution', '大公无宪法统治')
A(HDA, GTY, CONS, '', 1820, N_, T, 'Constitution of 17 December 1820 with a bicameral Landtag', '1820年12月17日宪法，设两院制邦议会')
STD(HDA, PROT, 'Lutheran and Reformed Protestantism; the Protestant church of Hesse', '路德宗与归正宗新教；黑森新教教会', 'place.darmstadt', 'Darmstadt', '达姆施塔特', (CATH, 'Catholicism in Rhenish Hesse and the former Mainz lands', '莱茵黑森及前美因茨诸领之天主教'))
A(MEC, GTY, MONA, '', N_, 1848, T, 'Duke and grand duke ruling with the estates (Ritterschaft and Landschaft) under the constitutional settlement of 1755', '公爵与大公依1755年宪制协定与等级会议（骑士与地方代表）共治')
A(MEC, GTY, CONS, '', 1848, 1850, F, 'The elected chamber and the state constitution of 10 October 1849, annulled by the Freienwalde arbitration (1850)', '民选议院与1849年10月10日邦宪法，为弗赖恩瓦尔德仲裁（1850年）所废')
A(MEC, GTY, MONA, '', 1850, N_, F, 'The estates\' constitution of 1755 restored', '恢复1755年等级宪制')
STD(MEC, PROT, 'Lutheran Protestantism, the state church', '路德宗新教，国家教会', 'place.schwerin', 'Schwerin (Ludwigslust the residence 1764–1837)', '什未林（1764—1837年驻路德维希斯卢斯特）')
A(BRU, GTY, MONA, '', N_, 1832, F, 'Duke with the old estates; Charles II refused to confirm the constitution of 1820', '公爵与旧等级会议共治；卡尔二世拒绝确认1820年宪法')
A(BRU, GTY, CONS, '', 1832, N_, T, 'New Landschaftsordnung of 12 October 1832 with a unicameral assembly', '1832年10月12日《新邦议会法》，设一院制议会')
STD(BRU, PROT, 'Lutheran Protestantism, the state church', '路德宗新教，国家教会', 'place.braunschweig', 'Brunswick', '不伦瑞克')
A(AH, GTY, CONS, '', N_, N_, T, 'Constitutional dual monarchy: the Austrian December constitution (1867) with the Reichsrat and the Hungarian April Laws restored with the Diet; common affairs under the delegations', '立宪二元君主国：奥地利十二月宪法（1867年）与帝国议会，恢复匈牙利四月法律与国会；共同事务由代表团主持')
A(AH, REL, CATH, OFF, N_, N_, T, 'Catholicism, the dynasty\'s faith; Protestant, Orthodox, Jewish and (from 1878) Muslim communities recognised', '天主教，王朝之信仰；承认新教、东正教、犹太教及（1878年起）伊斯兰教社团')
A(AH, LANG, 'lang.german', OFF, N_, N_, T, 'German, the language of the common army and the Austrian administration', '德语，共同军队与奥地利行政之语言')
A(AH, LANG, 'lang.hungarian', OFF, N_, N_, F, 'Hungarian, the state language of the Kingdom of Hungary; Czech, Polish, Croatian and other languages in their crown lands', '匈牙利语，匈牙利王国之国语；捷克语、波兰语、克罗地亚语等用于各自王领')
A(AH, ETH, 'eth.german', 'ruling', N_, N_, T, 'Germans and Magyars; Czechs, Poles, Ruthenians, Romanians, Croats, Serbs, Slovaks, Slovenes and Italians', '德意志人与马扎尔人；另有捷克人、波兰人、鲁塞尼亚人、罗马尼亚人、克罗地亚人、塞尔维亚人、斯洛伐克人、斯洛文尼亚人与意大利人')
A(AH, ETH, 'eth.magyar', 'ruling', N_, N_, F, 'Magyars, the leading nation of the Hungarian half', '马扎尔人，匈牙利一半之主导民族')
A(AH, CAP, 'place.vienna', 'seat', N_, N_, T, 'Vienna, the imperial residence and seat of the common ministries', '维也纳，皇居与共同各部驻地')
A(AH, CAP, 'place.budapest', 'secondary', N_, N_, F, 'Budapest (united 1873), the Hungarian capital', '布达佩斯（1873年合并），匈牙利首都')
A(GER, GTY, CONS, '', N_, N_, T, 'Federal constitutional monarchy: the King of Prussia as president and from 1871 German Emperor, the Bundesrat of the states and the Reichstag elected by universal male suffrage; the chancellor answerable to the emperor', '联邦君主立宪国：普鲁士国王为主席，1871年起为德意志皇帝；各邦之联邦议会与男子普选之帝国议会；首相对皇帝负责')
A(GER, REL, PROT, OFF, N_, N_, T, 'Protestantism, about two-thirds; no federal state church', '新教，约三分之二人口；无联邦国家教会')
A(GER, REL, CATH, OFF, N_, N_, F, 'Catholicism, about a third; the Kulturkampf (1871–1878)', '天主教，约三分之一人口；文化斗争（1871—1878年）')
A(GER, LANG, 'lang.german', OFF, N_, N_, T, 'German; Polish, Danish and French in the border provinces', '德语；边境诸省有波兰语、丹麦语与法语')
A(GER, ETH, 'eth.german', 'ruling', N_, N_, T, 'Germans; Poles, Danes, Alsatians and Lithuanians', '德意志人；另有波兰人、丹麦人、阿尔萨斯人与立陶宛人')
A(GER, CAP, 'place.berlin', 'seat', N_, N_, T, 'Berlin', '柏林')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
for pid in ALL_LEG:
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
RO = ('rough order of magnitude', '粗略量级')
LA = ('Area: 160 km² (published).', '面积：160平方公里（公布数）。')
MEAS = {
    HKA: [G(12.4, 1804, 'Electorate of Hesse', '1803–1804', 0.55, 1805, 'estimate', 'disputed', *EST(1805, '0.55', RO[0], RO[1])),
          G(10.5, 1817, 'Electorate of Hesse', '1815–1819', 0.6, 1820, 'estimate', 'disputed', *EST(1820, '0.6', RO[0], RO[1])),
          G(13.8, 1835, 'Electorate of Hesse', '1820–1839', 0.7, 1840, 'estimate', 'disputed', *EST(1840, '0.7', RO[0], RO[1]), aen='Cliopatria\'s larger polygon from 1820 seems to include Schaumburg and Hanau exclaves drawn together.', azh='Cliopatria 1820年起之较大多边形似将绍姆堡与哈瑙飞地合绘。'),
          G(13.7, 1855, 'Electorate of Hesse', '1840–1865', 0.74, 1864, 'estimate', 'disputed', *EST(1864, '0.74', RO[0], RO[1]))],
    BAD: [G(7.4, 1804, 'Electorate of Baden', '1803–1804', 0.45, 1804, 'estimate', 'disputed', *EST(1804, '0.45', 'after the gains of 1803; enwiki gives 210,000 for the old margraviate', '1803年得地之后；英文维基所列210,000为旧边伯国')),
          G(14.0, 1815, 'Grand Duchy of Baden', '1815–1819', 0.95, 1810, 'estimate', 'disputed', *EST(1810, '0.95', RO[0], RO[1])),
          G(14.2, 1830, 'Grand Duchy of Baden', '1820–1848', 1.2, 1830, 'estimate', 'disputed', *EST(1830, '1.2', RO[0], RO[1])),
          G(14.2, 1860, 'Grand Duchy of Baden', '1853–1869', 1.43, 1864, 'estimate', 'disputed', *EST(1864, '1.43', RO[0], RO[1]))],
    WUE: [G(9.9, 1804, 'Electorate of Württemberg', '1803–1804', 0.65, 1804, 'estimate', 'disputed', *EST(1804, '0.65', RO[0], RO[1])),
          G(16.9, 1812, 'Kingdom of Württemberg', '1811–1869', 1.38, 1812, 'published', 'probable', 'Population: 1,379,501 in 1812 (enwiki infobox).', '人口：1812年1,379,501人（英文维基信息框）。'),
          G(16.9, 1835, 'Kingdom of Württemberg', '1811–1869', 1.6, 1835, 'estimate', 'disputed', *EST(1835, '1.6', RO[0], RO[1])),
          G(16.9, 1860, 'Kingdom of Württemberg', '1811–1869', 1.75, 1861, 'estimate', 'disputed', *EST(1861, '1.75', RO[0], RO[1]))],
    LIE: [E(0.16, 1870, *LA, 0.008, 1870, *EST(1870, '0.008', RO[0], RO[1]), am='published', ac='probable'),
          E(0.16, 1930, *LA, 0.0107, 1930, *EST(1930, '0.011', RO[0], RO[1]), am='published', ac='probable'),
          E(0.16, 1960, *LA, 0.0165, 1960, *EST(1960, '0.017', RO[0], RO[1]), am='published', ac='probable'),
          E(0.16, 1995, *LA, 0.031, 1995, *EST(1995, '0.031', 'about 31,000', '约31,000人'), am='published', ac='probable', pc='probable'),
          E(0.16, 2024, *LA, 0.04, 2024, *EST(2024, '0.040', 'about 40,000', '约40,000人'), am='published', ac='probable', pc='probable')],
    NAS: [G(5.1, 1807, 'Duchy of Nassau', '1807–1808', 0.27, 1807, 'estimate', 'disputed', *EST(1807, '0.27', RO[0], RO[1]), aen='Cliopatria\'s Nassau polygons of 1806–1814 swing between 5.1 and 16.9 thousand km²; the 1807–1808 value is used.', azh='Cliopatria 1806—1814年拿骚多边形于5.1至16.9千平方公里间波动；采用1807—1808年数值。'),
          G(5.8, 1830, 'Duchy of Nassau', '1820–1864', 0.37, 1830, 'estimate', 'disputed', *EST(1830, '0.37', RO[0], RO[1])),
          G(5.8, 1860, 'Duchy of Nassau', '1820–1864', 0.47, 1864, 'estimate', 'disputed', *EST(1864, '0.47', RO[0], RO[1]))],
    HDA: [G(8.5, 1815, 'Grand Duchy of Hesse', '1815–1819', 0.546, 1806, 'published', 'probable', 'Population: 546,000 in 1806 (enwiki infobox).', '人口：1806年546,000人（英文维基信息框）。'),
          G(10.6, 1830, 'Grand Duchy of Hesse', '1820–1848', 0.72, 1830, 'estimate', 'disputed', *EST(1830, '0.72', RO[0], RO[1])),
          G(10.6, 1860, 'Grand Duchy of Hesse', '1853–1865', 0.85, 1864, 'estimate', 'disputed', *EST(1864, '0.85', RO[0], RO[1]))],
    MEC: [G(11.2, 1812, 'Duchy of Mecklenburg', '1812–1813', 0.3, 1810, 'estimate', 'disputed', *EST(1810, '0.3', RO[0], RO[1])),
          G(11.3, 1830, 'Duchy of Mecklenburg', '1820–1833', 0.45, 1830, 'estimate', 'disputed', *EST(1830, '0.45', RO[0], RO[1])),
          G(11.3, 1849, 'Duchy of Mecklenburg', '1836–1862', 0.53, 1849, 'estimate', 'disputed', *EST(1849, '0.53', RO[0], RO[1])),
          G(11.3, 1860, 'Duchy of Mecklenburg', '1836–1862', 0.55, 1864, 'estimate', 'disputed', *EST(1864, '0.55', RO[0], RO[1]))],
    BRU: [G(4.7, 1825, 'Duchy of Brunswick', '1820–1839', 0.24, 1825, 'estimate', 'disputed', *EST(1825, '0.24', RO[0], RO[1])),
          G(4.8, 1850, 'Duchy of Brunswick', '1840–1863', 0.28, 1855, 'estimate', 'disputed', *EST(1855, '0.28', RO[0], RO[1]))],
    AH: [G(623.1, 1875, 'Austria-Hungary', '1873–1879', 35.8, 1869, 'estimate', 'probable', *EST(1869, '35.8', 'the census of 1869, both halves', '1869年人口普查，两半合计')),
         E(626.4, 1890, 'Area: derived, Cliopatria\'s "Austria-Hungary" 1880–1899 (677.6 thousand km²) less occupied Bosnia and Herzegovina (about 51.2), which counts to nobody while occupied (§7b, administrations).',
           '面积：推算，Cliopatria 1880—1899年“Austria-Hungary”（677.6千平方公里）减被占领之波斯尼亚与黑塞哥维那（约51.2），占领期间不计入任何政权（§7b，见属地表）。',
           41.2, 1890, *EST(1890, '41.2', 'the census of 1890 without Bosnia', '1890年人口普查，不含波斯尼亚'), am='derived', ac='probable', asrc=CLIO, pc='probable'),
         G(677.9, 1909, 'Austria-Hungary', '1905–1910', 51.39, 1910, 'published', 'probable', 'Population: 51,390,223 in 1910, with Bosnia and Herzegovina (enwiki infobox).', '人口：1910年51,390,223人，含波斯尼亚与黑塞哥维那（英文维基信息框）。'),
         G(673.6, 1914, 'Austria-Hungary', '1912–1914', 52.0, 1914, 'estimate', 'disputed', *EST(1914, '52', RO[0], RO[1]), aen='Later polygons (1916–1918) include occupied Serbia, Montenegro, Romania and Venetia.', azh='其后（1916—1918年）多边形含被占领之塞尔维亚、黑山、罗马尼亚与威尼托。')],
    GER: [G(365.1, 1868, 'North German Confederation', '1868–1869', 30.0, 1867, 'estimate', 'disputed', *EST(1867, '30', RO[0], RO[1]), aen='Without the southern states.', azh='不含南德诸邦。'),
          E(540.9, 1871, 'Area: 540,858 km² (published, enwiki infobox), the European territory with Alsace-Lorraine; Cliopatria adds the colonies from 1884.', '面积：540,858平方公里（公布数，英文维基信息框），欧洲领土含阿尔萨斯-洛林；Cliopatria自1884年起加入殖民地。',
            41.06, 1871, 'Population: census of 1871, 41,058,792 (enwiki infobox).', '人口：1871年普查，41,058,792人（英文维基信息框）。', am='published', ac='probable', pm='census', pc='probable'),
          E(540.9, 1900, 'Area: 540,858 km² (published), the European territory.', '面积：540,858平方公里（公布数），欧洲领土。',
            64.93, 1910, 'Population: census of 1910, 64,925,993 (enwiki infobox).', '人口：1910年普查，64,925,993人（英文维基信息框）。', am='published', ac='probable', pm='census', pc='probable'),
          E(540.9, 1914, 'Area: 540,858 km² (published), the European territory; occupied lands in the east (1915–1918) count to nobody (administrations).', '面积：540,858平方公里（公布数），欧洲领土；东方被占领地区（1915—1918年）不计入任何政权（见属地表）。',
            67.8, 1914, *EST(1914, '67.8', RO[0], RO[1]), am='published', ac='probable')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[6]) <= (e if e < 9000 else 2026), (sid, s, e, v[1], v[6])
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
for pid in (HKA, BAD, WUE):
    mark('E04212', pid, 'start')                                 # German mediatisation (Imperial Recess, 1803)
mark('E04224', HKA, ''); mark('E04224', BRU, 'start')            # Battle of Leipzig (1813)
mark('E04225', MEC, PH_); mark('E04225', BRU, '')                # Congress of Vienna
for pid in (WUE, NAS, HDA, MEC):
    mark('E04233', pid, PH_)                                     # German revolutions of 1848–1849
mark('E04233', HKA, ''); mark('E04233', BAD, ''); mark('E04233', BRU, '')
for pid in (HKA, NAS):
    mark('E04215', pid, 'end')                                   # Austro-Prussian War (1866)
for pid in (BAD, WUE, HDA, LIE):
    mark('E04215', pid, '')
mark('E04235', GER, 'start'); mark('E04235', MEC, 'end'); mark('E04235', BRU, 'end')   # North German constitution (1867)
mark('E04216', GER, PH_)                                         # Proclamation of the German Empire (1871)
for pid in (BAD, WUE, HDA):
    mark('E04216', pid, 'end')
mark('E04254', AH, 'start')                                      # Austro-Hungarian Compromise (1867)
EVS = [
    ('Confederation of the Rhine', '莱茵邦联成立', 'evt.treaty', 1806, 1806, [(BAD, 'party', PH_), (WUE, 'party', PH_), (NAS, 'party', 'start'), (HDA, 'party', 'start'), (HRE, 'affected', ''), (FRE, 'party', '')],
     'Sixteen German princes signed the Act of Confederation in Paris (12 July 1806), left the Empire and became sovereign allies of France under Napoleon as protector.',
     '十六位德意志诸侯于巴黎签署《邦联条例》（1806年7月12日），脱离帝国，成为以拿破仑为保护人之法国主权盟邦。'),
    ('Dissolution of the Holy Roman Empire', '神圣罗马帝国解体', 'evt.independence', 1806, 1806, [(HRE, 'party', 'end'), (MEC, 'party', 'start'), (AUS, 'party', '')],
     'Francis II laid down the imperial crown and released the estates from their duties (6 August 1806); the remaining princes became sovereign.',
     '弗朗茨二世放弃皇冠并解除诸等级之义务（1806年8月6日）；其余诸侯取得主权。'),
    ('Nassau constitution of 1814', '1814年拿骚宪法', 'evt.constitution', 1814, 1814, [(NAS, 'party', PH_)],
     'Dukes Frederick Augustus and William granted a constitution with a bicameral assembly (1–2 September 1814), the first in a German state.',
     '腓特烈·奥古斯特公爵与威廉公爵颁布设两院制议会之宪法（1814年9月1—2日），为德意志诸邦之首部宪法。'),
    ('Baden constitution of 1818', '1818年巴登宪法', 'evt.constitution', 1818, 1818, [(BAD, 'party', PH_)],
     'Grand Duke Charles granted a constitution with a bicameral Landtag (22 August 1818), one of the most liberal in Germany.',
     '卡尔大公颁布设两院制邦议会之宪法（1818年8月22日），为德意志最自由之宪法之一。'),
    ('Württemberg constitution of 1819', '1819年符腾堡宪法', 'evt.constitution', 1819, 1819, [(WUE, 'party', PH_)],
     'King William I and the estates agreed a constitution with a bicameral Landtag (25 September 1819).',
     '国王威廉一世与等级会议议定设两院制邦议会之宪法（1819年9月25日）。'),
    ('Hesse-Darmstadt constitution of 1820', '1820年黑森-达姆施塔特宪法', 'evt.constitution', 1820, 1820, [(HDA, 'party', PH_)],
     'Grand Duke Louis I granted a constitution with a bicameral Landtag (17 December 1820).',
     '路易一世大公颁布设两院制邦议会之宪法（1820年12月17日）。'),
    ('Brunswick revolution of 1830', '1830年不伦瑞克革命', 'evt.revolution', 1830, 1830, [(BRU, 'party', '')],
     'Crowds stormed and burned the ducal palace (7 September 1830); Duke Charles II fled and his brother William took over the government.',
     '民众冲入并焚毁公爵宫殿（1830年9月7日）；卡尔二世公爵出逃，其弟威廉接掌政务。'),
    ('Hesse-Kassel constitution of 1831', '1831年黑森-卡塞尔宪法', 'evt.constitution', 1831, 1831, [(HKA, 'party', PH_)],
     'After the unrest of 1830 Elector William II granted a constitution with a single-chamber Landtag (5 January 1831).',
     '1830年骚乱后选帝侯威廉二世颁布设一院制邦议会之宪法（1831年1月5日）。'),
    ('Brunswick New Landschaftsordnung', '不伦瑞克《新邦议会法》', 'evt.constitution', 1832, 1832, [(BRU, 'party', PH_)],
     'Duke William and the estates agreed the New Landschaftsordnung (12 October 1832), a constitution with a single assembly.',
     '威廉公爵与等级会议议定《新邦议会法》（1832年10月12日），为设一院制议会之宪法。'),
    ('Baden Revolution of 1849', '1849年巴登革命', 'evt.revolution', 1849, 1849, [(BAD, 'party', PH_), (PRU, 'party', '')],
     'The army mutinied and the grand duke fled (May 1849); the revolutionary government proclaimed a republic until Prussian troops defeated it (Rastatt, 23 July 1849).',
     '军队哗变，大公出逃（1849年5月）；革命政府宣布共和，至普鲁士军队将之击败（拉施塔特，1849年7月23日）。'),
    ('Hesse-Kassel constitutional crisis of 1850', '1850年黑森-卡塞尔宪法危机', 'evt.constitution', 1850, 1851, [(HKA, 'party', PH_), (PRU, 'party', ''), (AUS, 'party', '')],
     'Hassenpflug\'s decrees against the Landtag (1850) led to a federal execution backed by Austria; Prussia backed down at Olmütz (29 November 1850).',
     '哈森普夫卢格针对邦议会之法令（1850年）导致奥地利支持之邦联执行；普鲁士于奥尔米茨让步（1850年11月29日）。'),
    ('Freienwalde arbitration', '弗赖恩瓦尔德仲裁', 'evt.constitution', 1850, 1850, [(MEC, 'party', PH_)],
     'A federal arbitration court at Freienwalde annulled Mecklenburg-Schwerin\'s state constitution of 1849 and restored the estates\' constitution of 1755 (11 September 1850).',
     '弗赖恩瓦尔德邦联仲裁法庭废除梅克伦堡-什未林1849年邦宪法，恢复1755年等级宪制（1850年9月11日）。'),
    ('Peace of Prague (1866)', '布拉格和约（1866年）', 'evt.treaty', 1866, 1866, [(LIE, 'party', 'start'), (PRU, 'party', ''), (AUS, 'party', '')],
     'Austria accepted the dissolution of the German Confederation and a new organisation of Germany without it (23 August 1866); Liechtenstein, outside the North German Confederation, stayed sovereign.',
     '奥地利接受德意志邦联解散及排除奥地利之德意志新组织（1866年8月23日）；列支敦士登未入北德意志邦联，保持主权。'),
    ('Franco-Prussian War', '普法战争', 'evt.war', 1870, 1871, [(GER, 'party', ''), (FR2, 'party', 'end'), (BAD, 'party', ''), (WUE, 'party', ''), (HDA, 'party', ''), (BAV, 'party', '')],
     'The North German Confederation and the southern states defeated France (Sedan, 1 September 1870; Paris, January 1871); Alsace-Lorraine was annexed by the Treaty of Frankfurt (10 May 1871).',
     '北德意志邦联与南德诸邦击败法国（色当，1870年9月1日；巴黎，1871年1月）；依法兰克福条约（1871年5月10日）吞并阿尔萨斯-洛林。'),
    ('Dismissal of Bismarck', '俾斯麦去职', 'evt.succession', 1890, 1890, [(GER, 'party', PH_)],
     'Wilhelm II forced Bismarck to resign as chancellor (20 March 1890) and appointed Caprivi; the "New Course" followed.',
     '威廉二世迫使俾斯麦辞去首相（1890年3月20日），任命卡普里维；继以“新路线”。'),
    ('Germany in the First World War', '第一次世界大战中之德国', 'evt.war', 1914, 1918, [(GER, 'party', PH_), (AH, 'party', '')],
     'Germany declared war on Russia and France (August 1914) and fought on two fronts until the armistice of Compiègne (11 November 1918).',
     '德国对俄国与法国宣战（1914年8月），两线作战，至贡比涅停战（1918年11月11日）。'),
    ('German Revolution of 1918', '1918年德国革命', 'evt.revolution', 1918, 1918, [(GER, 'party', 'end')],
     'The Kiel mutiny spread to the cities; Scheidemann proclaimed the republic (9 November 1918) and Wilhelm II abdicated and went into exile.',
     '基尔兵变蔓延至各城市；谢德曼宣布共和（1918年11月9日），威廉二世退位并流亡。'),
    ('Congress of Berlin (1878)', '柏林会议（1878年）', 'evt.congress', 1878, 1878, [(AH, 'party', PH_), (GER, 'party', ''), (OTT, 'party', ''), (RUS, 'party', ''), (SRB, 'affected', '')],
     'The powers revised the Treaty of San Stefano (13 June – 13 July 1878): Serbia, Montenegro and Romania became independent and Austria-Hungary received the right to occupy Bosnia and Herzegovina.',
     '列强修订圣斯特凡诺条约（1878年6月13日—7月13日）：塞尔维亚、黑山与罗马尼亚独立，奥匈帝国获占领波斯尼亚与黑塞哥维那之权。'),
    ('Bosnian annexation crisis', '波斯尼亚吞并危机', 'evt.annexation', 1908, 1909, [(AH, 'party', PH_), (OTT, 'affected', ''), (SRB, 'affected', ''), (RUS, 'party', '')],
     'Austria-Hungary annexed Bosnia and Herzegovina (6 October 1908); the Ottomans accepted compensation and Russia and Serbia backed down (March 1909).',
     '奥匈帝国吞并波斯尼亚与黑塞哥维那（1908年10月6日）；奥斯曼接受补偿，俄国与塞尔维亚让步（1909年3月）。'),
    ('Austria-Hungary in the First World War', '第一次世界大战中之奥匈帝国', 'evt.war', 1914, 1918, [(AH, 'party', PH_), (SRB, 'party', '')],
     'After the Sarajevo assassination Austria-Hungary declared war on Serbia (28 July 1914) and fought Russia, Italy and Romania until the armistice of Villa Giusti (3 November 1918).',
     '萨拉热窝刺杀后奥匈帝国对塞尔维亚宣战（1914年7月28日），与俄国、意大利、罗马尼亚作战，至朱斯蒂别墅停战（1918年11月3日）。'),
    ('Dissolution of Austria-Hungary', '奥匈帝国解体', 'evt.independence', 1918, 1918, [(AH, 'party', 'end')],
     'National councils took power in Prague, Zagreb, Kraków, Budapest and Vienna (October 1918); Charles I renounced participation in government (11 and 13 November 1918).',
     '各民族委员会于布拉格、萨格勒布、克拉科夫、布达佩斯与维也纳掌权（1918年10月）；卡尔一世放弃参与政务（1918年11月11日与13日）。'),
    ('Liechtenstein abolishes its army', '列支敦士登废除军队', 'evt.reform', 1868, 1868, [(LIE, 'party', '')],
     'After the war of 1866, in which its contingent saw no fighting, Liechtenstein disbanded its army (12 February 1868).',
     '1866年战争中其部队未经战斗，战后列支敦士登解散军队（1868年2月12日）。'),
    ('Liechtenstein constitution of 1921', '1921年列支敦士登宪法', 'evt.constitution', 1921, 1921, [(LIE, 'party', PH_)],
     'Prince Johann II granted a constitution sharing sovereignty between the prince and the people, with a government responsible to both (5 October 1921).',
     '约翰二世亲王颁布由亲王与人民分享主权、政府对双方负责之宪法（1921年10月5日）。'),
    ('Accession of Franz Joseph II', '弗朗茨·约瑟夫二世即位', 'evt.succession', 1938, 1938, [(LIE, 'party', PH_)],
     'Franz Joseph II succeeded his great-uncle Franz I (25 July 1938) and became the first prince to live in Liechtenstein.',
     '弗朗茨·约瑟夫二世继其叔祖弗朗茨一世即位（1938年7月25日），为首位居于列支敦士登之亲王。'),
    ('Liechtenstein joins the United Nations', '列支敦士登加入联合国', 'evt.treaty', 1990, 1990, [(LIE, 'party', PH_)],
     'Liechtenstein was admitted to the United Nations (18 September 1990); it joined the European Economic Area in 1995.',
     '列支敦士登获准加入联合国（1990年9月18日）；1995年加入欧洲经济区。'),
    ('Liechtenstein constitutional referendum of 2003', '2003年列支敦士登宪法公投', 'evt.constitution', 2003, 2003, [(LIE, 'party', PH_)],
     'Voters approved Prince Hans-Adam II\'s revision of the constitution (16 March 2003), confirming the prince\'s powers to dismiss the government and veto laws.',
     '选民通过汉斯-亚当二世亲王之修宪案（2003年3月16日），确认亲王解散政府与否决法律之权。')]
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    links = [(p, r or 'affected', m) for p, r, m in links]
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)

# ------------------------------------------------------------------ 8. administrations (W10)
for kw in [
        dict(name_en='Kingdom of Westphalia (1807–1813)', name_zh='威斯特伐利亚王国（1807—1813年）', type='client_state', start=1807, end=1813, admin_polity_ids=FRE, native_polity_id=HKA,
             present_day_codes='DEU', wikidata='Q153015', source=W + ';' + WSG,
             note_en='Napoleon\'s kingdom for Jérôme Bonaparte (recorded i2_t3, S230 X0907), formed from Hesse-Kassel, Brunswick-Wolfenbüttel, the Prussian lands west of the Elbe and part of Hanover; dissolved after Leipzig (1813).',
             note_zh='拿破仑为热罗姆·波拿巴所设之王国（记为i2_t3，S230 X0907），由黑森-卡塞尔、不伦瑞克-沃尔芬比特尔、普鲁士易北河以西诸领与汉诺威一部组成；莱比锡之役后解散（1813年）。'),
        dict(name_en='Free City of Kraków (1815–1846)', name_zh='克拉科夫自由市（1815—1846年）', type='client_state', start=1815, end=1846, admin_polity_ids=AUS + ';' + PRU + ';' + RUS, native_polity_id='',
             present_day_codes='POL', wikidata='Q501303', source=W + ';' + DZK + ';' + EJK,
             note_en='The city republic created by the Congress of Vienna under the protection of Austria, Prussia and Russia, whose residents oversaw its government (recorded i2_t2, D1 a); the powers imposed the constitution of 1833 and Austria occupied it 1836–1841, until Austria annexed it (16 November 1846).',
             note_zh='维也纳会议所设、受奥地利、普鲁士与俄国保护之城市共和国，三国驻扎官监督其政府（记为i2_t2，D1 a）；三国强加1833年宪法，奥地利于1836—1841年占领之，至奥地利将之吞并（1846年11月16日）。'),
        dict(name_en='Austro-Hungarian occupation of Bosnia and Herzegovina (1878–1908)', name_zh='奥匈占领波斯尼亚与黑塞哥维那（1878—1908年）', type='military_occupation', start=1878, end=1908, admin_polity_ids=AH, native_polity_id='',
             present_day_codes='BIH', wikidata='', source=W,
             note_en='Occupied under the mandate of the Congress of Berlin (1878) and governed by the common finance ministry under nominal Ottoman sovereignty, until the annexation (1908).',
             note_zh='依柏林会议之授权（1878年）占领，由共同财政部治理，名义上仍属奥斯曼主权，至吞并（1908年）止。')]:
    d.add_administration(certainty='probable', **kw)

# ------------------------------------------------------------------ 9. Cliopatria crosswalk (v0.21, checked 2026-11-19)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(HKA, 'Electorate of Hesse', 'same', 'Q529605', 'Snapshots 1803–1805 and 1814–1867 (10.5 to 13.8 thousand km²); the 1866–1867 sliver of 0.3 is after the annexation (date_check)', '快照1803—1805年与1814—1867年（10.5至13.8千平方公里）；1866—1867年0.3之碎片在吞并之后（date_check）')
CW(BAD, 'Electorate of Baden', 'same', 'Q186320', 'Snapshots 1803–1805 (7.4 thousand km²)', '快照1803—1805年（7.4千平方公里）')
CW(BAD, 'Grand Duchy of Baden', 'same', 'Q186320', 'Snapshots 1806–1870 except 1849–1852 (13.5 to 14.4 thousand km²)', '快照1806—1870年，1849—1852年除外（13.5至14.4千平方公里）')
CW(BAD, 'Republic of Baden', 'part', 'Q2140962', 'Snapshot 1849–1852 (17.7 thousand km²): the revolutionary republic of May–June 1849, part of this polity (date_check: it lasted about six weeks)', '快照1849—1852年（17.7千平方公里）：1849年5—6月之革命共和国，为本政权之一部分（date_check：仅存约六周）')
CW(WUE, 'Electorate of Württemberg', 'same', 'Q159631', 'Snapshots 1803–1805 (9.9 to 10.0 thousand km²)', '快照1803—1805年（9.9至10.0千平方公里）')
CW(WUE, 'Kingdom of Württemberg', 'same', 'Q159631', 'Snapshots 1806–1870 (16.9 thousand km²)', '快照1806—1870年（16.9千平方公里）')
CW(LIE, 'Principality of Liechtenstein', 'same', 'Q347', 'Snapshots 1721–1814 (0.1 thousand km²), none later (date_check: ours starts 1866 under R3 d)', '快照1721—1814年（0.1千平方公里），其后无（date_check：本库依R3 d自1866年起算）')
CW(NAS, 'Duchy of Nassau', 'same', 'Q836680', 'Snapshots 1806–1865 (5.1 to 16.9 thousand km²; the larger polygons of 1806 and 1809–1813 seem to include neighbouring lands)', '快照1806—1865年（5.1至16.9千平方公里；1806年与1809—1813年之较大多边形似含邻地）')
CW(HDA, 'Grand Duchy of Hesse', 'same', 'Q20135', 'Snapshots 1806–1870 (7.4 to 20.2 thousand km²)', '快照1806—1870年（7.4至20.2千平方公里）')
CW(MEC, 'Duchy of Mecklenburg', 'same', 'Q158445', 'Snapshots 1806–1870 (10.9 to 11.3 thousand km²), Mecklenburg-Schwerin under its older name (date_check: ours ends 1867)', '快照1806—1870年（10.9至11.3千平方公里），以旧称表示梅克伦堡-什未林（date_check：本库止于1867年）')
CW(BRU, 'Duchy of Brunswick', 'same', 'Q326029', 'Snapshots 1814–1870 (4.2 to 4.9 thousand km²) (date_check: ours ends 1867)', '快照1814—1870年（4.2至4.9千平方公里）（date_check：本库止于1867年）')
CW(AH, 'Austria-Hungary', 'same', 'Q28513', 'Snapshots 1868–1918 (592.3 to 931.8 thousand km²; with occupied Bosnia from 1880 and occupied lands 1916–1918)', '快照1868—1918年（592.3至931.8千平方公里；1880年起含被占领之波斯尼亚，1916—1918年含被占领地区）')
CW(GER, 'North German Confederation', 'same', 'Q150981', 'Snapshots 1868–1870 (365.1 to 449.1 thousand km²)', '快照1868—1870年（365.1至449.1千平方公里）')
CW(GER, 'German Empire', 'same', 'Q43287', 'Snapshots 1871–1919 (518.3 to 1424.1 thousand km²; with the colonies from 1884 and the eastern occupations in 1918)', '快照1871—1919年（518.3至1424.1千平方公里；1884年起含殖民地，1918年含东方被占领地区）')

# ------------------------------------------------------------------ 10. flags (§7c)
for pid, s, e, f, ev_, en, zh, cert, nen, nzh in [
        (GER, 1867, 1918, 'Flag of the German Empire.svg', 'official', 'Black-white-red flag', '黑白红旗', 'probable',
         'The black-white-red tricolour adopted by the North German Confederation (1867) and kept by the Empire as its national and merchant flag (enwiki "Flag of Germany").',
         '北德意志邦联采用（1867年）、帝国沿用为国旗与商船旗之黑白红三色旗（英文维基“德国国旗”）。'),
        (AH, 1869, 1918, 'Flag of Austria-Hungary (1869-1918).svg', 'attested', 'Civil ensign of Austria-Hungary', '奥匈帝国商船旗', 'probable',
         'The monarchy had no common national flag; the civil ensign of 1869 combining the Austrian and Hungarian colours was the nearest (enwiki "Flags of Austria-Hungary").',
         '君主国无共同国旗；1869年合奥地利与匈牙利色彩之商船旗最为接近（英文维基“奥匈帝国旗帜”）。'),
        (LIE, 1866, 1921, 'Flag of Liechtenstein (1852–1921).svg', 'attested', 'Blue-red flag of Liechtenstein', '列支敦士登蓝红旗', 'probable',
         'The blue-red livery colours used from 1852 (enwiki "Flag of Liechtenstein").', '1852年起使用之蓝红家族色（英文维基“列支敦士登国旗”）。'),
        (LIE, 1921, 1937, 'Flag of Liechtenstein (1921–1937).svg', 'official', 'Flag of Liechtenstein (1921)', '列支敦士登国旗（1921年）', 'probable',
         'Blue and red made the national colours by the constitution of 1921 (enwiki "Flag of Liechtenstein").', '1921年宪法定蓝红为国色（英文维基“列支敦士登国旗”）。'),
        (LIE, 1937, 1982, 'Flag of Liechtenstein (1937–1982).svg', 'official', 'Flag of Liechtenstein with the crown (1937)', '列支敦士登冠冕旗（1937年）', 'probable',
         'The princely hat added in 1937 after the flag was found identical to Haiti\'s at the 1936 Olympics (enwiki "Flag of Liechtenstein").', '1936年奥运会发现与海地国旗相同后，于1937年加入亲王冠（英文维基“列支敦士登国旗”）。'),
        (LIE, 1982, '', 'Flag of Liechtenstein.svg', 'official', 'Flag of Liechtenstein', '列支敦士登国旗', 'probable',
         'The present design of the crown fixed by law in 1982 (enwiki "Flag of Liechtenstein").', '1982年依法确定冠冕之现行图案（英文维基“列支敦士登国旗”）。'),
        (HKA, 1813, 1866, 'Flag of Hesse.svg', 'attested', 'Red-white flag of Hesse', '黑森红白旗', 'disputed',
         'The red and white colours of the Hessian lion used as the electorate\'s flag (enwiki "Electorate of Hesse").', '黑森狮之红白色作为选侯国旗帜（英文维基“黑森选侯国”）。'),
        (BAD, 1806, 1871, 'Flag of the Grand Duchy of Baden.svg', 'attested', 'Red-yellow-red flag of Baden', '巴登红黄红旗', 'disputed',
         'The red and yellow colours of Baden used as the grand duchy\'s flag (enwiki "Grand Duchy of Baden").', '巴登之红黄色作为大公国旗帜（英文维基“巴登大公国”）。'),
        (WUE, 1817, 1871, 'Flagge Königreich Württemberg.svg', 'attested', 'Black-red flag of Württemberg', '符腾堡黑红旗', 'probable',
         'The black-red colours of the kingdom from 1817 (enwiki "Kingdom of Württemberg").', '1817年起王国之黑红色（英文维基“符腾堡王国”）。'),
        (NAS, 1806, 1866, 'Flagge Herzogtum Nassau (1806-1866).svg', 'attested', 'Blue-orange flag of Nassau', '拿骚蓝橙旗', 'probable',
         'The blue and orange colours of the duchy (enwiki "Duchy of Nassau").', '公国之蓝橙色（英文维基“拿骚公国”）。'),
        (HDA, 1806, 1871, 'Flagge Großherzogtum Hessen ohne Wappen.svg', 'attested', 'Red-white flag of Hesse-Darmstadt', '黑森-达姆施塔特红白旗', 'disputed',
         'The red and white colours used as the grand duchy\'s flag (enwiki "Grand Duchy of Hesse").', '红白色作为大公国旗帜（英文维基“黑森大公国”）。'),
        (MEC, 1863, 1867, 'Flagge Großherzogtümer Mecklenburg.svg', 'official', 'Blue-yellow-red flag of Mecklenburg', '梅克伦堡蓝黄红旗', 'probable',
         'The blue-yellow-red tricolour of the Mecklenburg grand duchies from 1863 (enwiki "Flag of Mecklenburg-Western Pomerania").', '1863年起梅克伦堡诸大公国之蓝黄红三色旗（英文维基“梅克伦堡-前波美拉尼亚州旗”）。'),
        (BRU, 1813, 1867, 'Flagge Herzogtum Braunschweig.svg', 'attested', 'Blue-yellow flag of Brunswick', '不伦瑞克蓝黄旗', 'probable',
         'The blue and yellow colours of the duchy (enwiki "Duchy of Brunswick").', '公国之蓝黄色（英文维基“不伦瑞克公国”）。')]:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=ev_, source=W, name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. records (exclusions.csv)
XR = []
def X(**kw):
    XR.append(d.add_exclusion(region_id=CE, **kw))
X(name_en='Grand duchies with one plenary vote (Mecklenburg-Strelitz, Oldenburg, Saxe-Weimar-Eisenach)', name_zh='全体会议仅一票之大公国（梅克伦堡-施特雷利茨、奥尔登堡、萨克森-魏玛-艾森纳赫）',
  start=1806, end=1867, start_precision='exact', end_precision='exact', outcome='filter', related_polity_id=GER, source=W + ';' + WSG,
  reason_en='S230 C096 (R3 d, standards v1.54): grand dukes from the Congress of Vienna (Oldenburg used the title from 1829) with one plenary vote each in the German Confederation, cut by the filter; all joined the North German Confederation (1867), the related polity. Under R3 b they would be added.',
  reason_zh='S230 C096（R3 d，标准v1.54）：维也纳会议时称大公（奥尔登堡1829年起用此称号），于德意志邦联全体会议各仅一票，为筛选所排除；皆于1867年加入北德意志邦联（相关政权）。若取R3 b则予增列。')
X(name_en='Duchies, principalities and free cities of the German Confederation with one plenary vote', name_zh='德意志邦联全体会议仅一票之公国、侯国与自由市',
  start=1806, end=1867, start_precision='exact', end_precision='exact', outcome='filter', related_polity_id=GER, source=W + ';' + WSG,
  reason_en='S230 C097 (R3 d): the Saxon duchies, Anhalt, Schwarzburg, Reuss, Lippe, Schaumburg-Lippe, Waldeck, Hohenzollern, Hesse-Homburg and the free cities of Frankfurt, Hamburg, Bremen and Lübeck, each with one plenary vote and sharing curial votes (Federal Act arts. 4 and 6): cut by the filter. Most joined the North German Confederation (1867); Frankfurt, Hesse-Homburg and the Hohenzollern principalities (1850) went to Prussia. Under R3 c each would be tested singly on V1–V3.',
  reason_zh='S230 C097（R3 d）：萨克森诸公国、安哈尔特、施瓦茨堡、罗伊斯、利珀、绍姆堡-利珀、瓦尔德克、霍亨索伦、黑森-洪堡及法兰克福、汉堡、不来梅、吕贝克诸自由市，于全体会议各仅一票并共用联合票（《邦联条例》第4、6条）：为筛选所排除。多数于1867年加入北德意志邦联；法兰克福、黑森-洪堡与霍亨索伦诸侯国（1850年）归普鲁士。若取R3 c则逐一依V1—V3检验。')
X(name_en='Free City of Kraków', name_zh='克拉科夫自由市', start=1815, end=1846, start_precision='exact', end_precision='exact', outcome='i2_t2', related_polity_id=AUS, source=W + ';' + DZK + ';' + EJK,
  reason_en='Tested (S230 C100; D1 a): the Congress of Vienna made Kraków a "free, independent and strictly neutral" city under the protection of Austria, Prussia and Russia (treaty of 3 May 1815), with its own senate, assembly and courts, but the residents of the three powers, as the organising committee and then the conference of residents, oversaw its government and police; it had no foreign policy of its own. After the November Uprising the powers imposed the constitution of 1833, took over the police and made the president\'s election subject to their approval; Austria occupied it 1836–1841 and annexed it after the rising of 1846 (16 November 1846). I2 T2: foreign control machinery with reserved powers over its government. Cliopatria "Free City of Krakow" (1815–1845, 1.6 thousand km²). Under D1 b it is a polity 1815–1846.',
  reason_zh='经检验（S230 C100；D1 a）：维也纳会议使克拉科夫成为受奥地利、普鲁士与俄国保护之“自由、独立且严格中立”之城（1815年5月3日条约），自有元老院、议会与法院，惟三国驻扎官先以组织委员会、后以驻扎官会议监督其政府与警察；其无自身外交。十一月起义后三国强加1833年宪法，接管警察，并使其主席之选举须经三国批准；奥地利于1836—1841年占领之，并于1846年起义后将之吞并（1846年11月16日）。I2 T2：外国控制机构对其政府保留权力。Cliopatria“Free City of Krakow”（1815—1845年，1.6千平方公里）。若取D1 b则为1815—1846年之政权。')
X(name_en='Schleswig-Holstein provisional government and Statthalterschaft', name_zh='石勒苏益格—荷尔斯泰因临时政府与总督府', start=1848, end=1851, start_precision='exact', end_precision='exact', outcome='i3', related_polity_id=DEN, source=W + ';' + EB24 + ';' + CHS,
  reason_en='Tested (S230 C104; D2 a): the provisional government proclaimed at Kiel (24 March 1848) ruled Holstein and most of Schleswig with its own army in the name of their duke, the Danish king, said to be "not free"; the federal diet recognised it (12 April 1848) and Prussian and federal troops fought for it; a Statthalterschaft followed (1849), the duchies\' assembly adopted a basic law (15 September 1848), until the defeat at Isstedt (1850), the abdication of the government (1 February 1851) and the disbanding of its army (1 April 1851). It governed the existing duchies within the German Confederation and did not proclaim a state of its own (I3 as read in S151 R6 a; I1 for a government acting for the reigning duke). Cliopatria "Duchy of Holstein" (1848–1852, 20.1 thousand km²). Under D2 b it is a polity 1848–1851.',
  reason_zh='经检验（S230 C104；D2 a）：基尔宣布成立之临时政府（1848年3月24日）以其公爵即丹麦国王“失去自由”为名，率自有军队统治荷尔斯泰因与石勒苏益格大部；邦联议会承认之（1848年4月12日），普鲁士与邦联军队为之作战；继以总督府（1849年），两公国议会通过基本法（1848年9月15日），至伊斯泰兹之败（1850年）、政府退位（1851年2月1日）与军队解散（1851年4月1日）。其于德意志邦联内治理既有之公国，未宣布自身国家（I3，依S151 R6 a之解读；代在位公爵行事之政府适用I1）。Cliopatria“Duchy of Holstein”（1848—1852年，20.1千平方公里）。若取D2 b则为1848—1851年之政权。')
assert XR == ['X0950', 'X0951', 'X0952', 'X0953'], XR

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Prussia, Saxony and Hanover (S235), Bavaria (S234), Austria and Switzerland (S236); rubric §5: the United Kingdom 1816–1870.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
SMIL = g('C', 'A small contingent in the federal army.', '邦联军中之小规模部队。')
RT = {}
RT[HKA] = [
    CC(g('C', 'Agrarian; the elector\'s fortune from hiring out soldiers.', '农业；选帝侯靠出租士兵致富。'), g('C', 'Neutral in 1806; occupied without a fight.', '1806年中立；未战而被占领。'), OC, TC, g('C', 'Absolute elector.', '专制之选帝侯。'), OC),
    CC(g('C', 'Agrarian; customs union with Prussia only from 1831.', '农业；1831年始与普鲁士结关税同盟。'), SMIL, g('B', 'The Brothers Grimm at Kassel.', '格林兄弟在卡塞尔。'), TC, g('D', 'Reaction; old order restored, no constitution.', '反动；恢复旧秩序，无宪法。'), OC),
    CC(g('C', 'Zollverein from 1831; slow growth.', '1831年起入关税同盟；增长缓慢。'), SMIL, OC, TC, g('B', 'Constitution of 1831, among the most liberal.', '1831年宪法，属最自由者之一。'), OC),
    CC(g('C', 'Railways; slow industrialisation.', '铁路；工业化缓慢。'), g('D', 'Sided with Austria; annexed without resistance (1866).', '站在奥地利一方；未抵抗即被吞并（1866年）。'), OC, TC, g('D', 'Constitutional crisis and federal execution.', '宪法危机与邦联执行。'), OC)]
RT[BAD] = [
    CC(OC, g('C', 'Allied to France; small army.', '与法国结盟；军队规模小。'), OC, TC, g('B', 'Charles Frederick\'s enlightened administration.', '卡尔·弗里德里希之开明治理。'), OC),
    CC(g('C', 'War levies; the territory doubled.', '战争征敛；领土倍增。'), g('C', 'Contingents in Napoleon\'s campaigns.', '参与拿破仑诸战役之部队。'), OC, TC, g('B', 'Reitzenstein\'s reforms; the Badisches Landrecht (1810).', '赖岑施泰因之改革；《巴登邦法》（1810年）。'), OC),
    CC(g('B', 'Zollverein; Rhine trade; Mannheim and Karlsruhe grew.', '关税同盟；莱茵贸易；曼海姆与卡尔斯鲁厄扩展。'), SMIL, g('B', 'Heidelberg university; liberal press.', '海德堡大学；自由派报刊。'), g('B', 'Drais\'s running machine (1817); Tulla\'s Rhine correction.', '德赖斯之自行车雏形（1817年）；图拉之莱茵河整治。'),
       g('A', 'A leading liberal constitution and active Landtag.', '领先之自由宪法与活跃邦议会。'), OC),
    CC(g('B', 'Railways and industry; BASF at Mannheim (1865).', '铁路与工业；巴斯夫设于曼海姆（1865年）。'), g('C', 'Defeated in 1849 and 1866.', '1849年与1866年战败。'), g('B', 'Heidelberg science (Bunsen, Kirchhoff).', '海德堡科学（本生、基尔霍夫）。'), g('B', 'Spectroscopy at Heidelberg (1859).', '海德堡之光谱学（1859年）。'),
       g('B', 'Liberal ministries; civil rights for Jews (1862).', '自由派内阁；犹太人获公民权（1862年）。'), OC)]
RT[WUE] = [
    CC(OC, g('C', 'Allied to France (1805).', '与法国结盟（1805年）。'), OC, TC, g('C', 'Conflict with the estates.', '与等级会议之冲突。'), OC),
    CC(g('C', 'War levies and the famine year of 1816.', '战争征敛与1816年饥荒。'), g('C', 'Lost most of its army in Russia (1812).', '于俄国损失大部军队（1812年）。'), g('B', 'Schiller\'s and Hegel\'s Swabia; Tübingen.', '席勒与黑格尔之施瓦本；图宾根。'), TC, g('C', 'Frederick I\'s absolutism.', '腓特烈一世之专制。'), g('C', 'Famine and emigration.', '饥荒与移民。')),
    CC(g('B', 'Agrarian reform; Zollverein (1834).', '农业改革；关税同盟（1834年）。'), SMIL, g('B', 'Uhland and the Swabian poets.', '乌兰德与施瓦本诗人。'), g('B', 'Hohenheim agricultural academy.', '霍恩海姆农业学院。'), g('B', 'Constitution of 1819 and a working Landtag.', '1819年宪法与运作中之邦议会。'), OC),
    CC(g('B', 'Railways; engineering and textiles.', '铁路；机械与纺织。'), g('C', 'Fought on Austria\'s side in 1866.', '1866年站在奥地利一方作战。'), OC, g('B', 'Machine-building at Esslingen.', '埃斯林根之机械制造。'), g('C', 'Reaction under Linden.', '林登治下之反动。'), OC)]
RT[LIE] = [
    CC(g('C', 'Small farming economy; emigration.', '小农经济；移民外流。'), g('D', 'Army abolished in 1868.', '1868年废除军队。'), OC, TC, g('C', 'Absentee princes; the 1862 constitution.', '远居之亲王；1862年宪法。'), OC),
    CC(g('C', 'Swiss customs union; postage stamps.', '瑞士关税同盟；邮票。'), g('D', 'No army.', '无军队。'), OC, TC, g('B', 'Constitution of 1921 with a responsible government.', '1921年宪法与负责政府。'), OC),
    CC(g('A', 'Industry and finance made it one of the richest states.', '工业与金融使之跻身最富国家之列。'), g('D', 'No army; neutral.', '无军队；中立。'), OC, g('B', 'Precision industry (Hilti, Ivoclar).', '精密工业（喜利得、义获嘉）。'), g('B', 'Stable coalition governments.', '稳定之联合政府。'), g('B', 'Welfare and schooling expanded; women\'s suffrage late (1984).', '福利与教育扩展；妇女选举权迟至1984年。')),
    CC(g('A', 'Among the highest incomes in the world.', '收入居世界最高之列。'), g('D', 'No army.', '无军队。'), OC, g('B', 'High-precision manufacturing.', '高精密制造业。'), g('B', 'UN and EEA membership; stable government.', '加入联合国与欧洲经济区；政府稳定。'), g('A', 'High living standards and social security.', '生活水平与社会保障高。')),
    CC(g('A', 'Among the highest incomes in the world.', '收入居世界最高之列。'), g('D', 'No army.', '无军队。'), OC, g('B', 'High-precision manufacturing.', '高精密制造业。'), g('B', 'Stable; strong princely veto.', '稳定；亲王否决权强。'), g('A', 'High life expectancy and social security.', '预期寿命与社会保障高。'))]
RT[NAS] = [
    CC(OC, g('C', 'Contingents for Napoleon.', '为拿破仑提供部队。'), OC, TC, g('B', 'Serfdom abolished (1812); unified administration.', '废除农奴制（1812年）；统一行政。'), OC),
    CC(g('C', 'Spa towns and Rhine wine.', '温泉城镇与莱茵葡萄酒。'), SMIL, OC, TC, g('B', 'The first German constitution (1814).', '德意志首部宪法（1814年）。'), g('B', 'Simultaneous schools (1817).', '跨教派学校（1817年）。')),
    CC(g('C', 'Mining and spas.', '采矿与温泉。'), g('D', 'Sided with Austria; annexed (1866).', '站在奥地利一方；被吞并（1866年）。'), OC, TC, g('C', 'Reaction under Wittgenstein.', '维特根施泰因治下之反动。'), OC)]
RT[HDA] = [
    CC(OC, g('C', 'Contingents for Napoleon.', '为拿破仑提供部队。'), OC, TC, g('C', 'Grand duke without a constitution.', '无宪法之大公。'), OC),
    CC(g('B', 'Customs union with Prussia (1828); Rhine trade.', '与普鲁士之关税同盟（1828年）；莱茵贸易。'), SMIL, g('B', 'Giessen: Liebig\'s laboratory.', '吉森：李比希之实验室。'), g('B', 'Liebig\'s agricultural chemistry.', '李比希之农业化学。'), g('C', 'Constitution of 1820; du Thil\'s conservative rule.', '1820年宪法；杜·蒂尔之保守统治。'), OC),
    CC(g('B', 'Railways; Mainz and Offenbach industry.', '铁路；美因茨与奥芬巴赫工业。'), g('C', 'Sided with Austria in 1866.', '1866年站在奥地利一方。'), OC, TC, g('C', 'Dalwigk\'s anti-Prussian conservatism.', '达尔维克之反普鲁士保守主义。'), OC)]
RT[MEC] = [
    CC(OC, g('C', 'Occupied by France (1806–1807).', '为法国占领（1806—1807年）。'), OC, TC, g('C', 'Duke and estates.', '公爵与等级会议。'), OC),
    CC(g('C', 'Grain estates of the nobility.', '贵族之谷物庄园。'), SMIL, OC, TC, g('D', 'Feudal estates\' constitution of 1755.', '1755年封建等级宪制。'), g('D', 'Landless peasants after the abolition of serfdom (1820).', '废除农奴制（1820年）后之无地农民。')),
    CC(g('C', 'Grain estates.', '谷物庄园。'), SMIL, OC, TC, g('B', 'An elected chamber and a modern constitution.', '民选议院与现代宪法。'), OC),
    CC(g('C', 'Grain estates; emigration.', '谷物庄园；移民外流。'), SMIL, OC, TC, g('D', 'Estates\' constitution restored; no parliament.', '恢复等级宪制；无议会。'), g('D', 'Heavy emigration of the rural poor.', '农村贫民大量外迁。'))]
RT[BRU] = [
    CC(OC, g('B', 'The Black Brunswickers at Quatre Bras and Waterloo.', '黑色不伦瑞克军于四臂村与滑铁卢。'), OC, TC, g('D', 'Charles II\'s misrule and overthrow.', '卡尔二世之暴政及其被推翻。'), OC),
    CC(g('B', 'The first German state railway (1838); sugar industry.', '德意志首条国营铁路（1838年）；制糖业。'), SMIL, OC, g('B', 'State railway Brunswick–Wolfenbüttel (1838).', '不伦瑞克—沃尔芬比特尔国营铁路（1838年）。'), g('B', 'Constitution of 1832.', '1832年宪法。'), OC)]
RT[AH] = [
    CC(g('B', 'Railways and the Gründerzeit boom; the crash of 1873.', '铁路与创业时期繁荣；1873年股灾。'), g('C', 'No war; army rebuilt after 1866.', '无战事；1866年后重建军队。'), g('A', 'Brahms, Bruckner and Johann Strauss in Vienna.', '勃拉姆斯、布鲁克纳与约翰·施特劳斯在维也纳。'), g('B', 'Vienna\'s Ringstrasse and railways.', '维也纳环城大道与铁路。'),
       g('B', 'Constitutional dualism; liberal reforms.', '宪政二元体制；自由主义改革。'), g('B', 'Universal schooling (1869).', '普及教育（1869年）。')),
    CC(g('B', 'Industrial growth in Bohemia; Budapest milling.', '波希米亚工业增长；布达佩斯磨粉业。'), g('B', 'Occupied Bosnia; the Dual Alliance.', '占领波斯尼亚；德奥同盟。'), g('S', 'Vienna 1900: Freud, Mahler, Klimt and the Secession shaped modern culture.', '1900年之维也纳：弗洛伊德、马勒、克里姆特与分离派塑造现代文化。'),
       g('B', 'Electrification and engineering (Škoda).', '电气化与机械工业（斯柯达）。'), g('C', 'Nationality conflicts paralysed the Reichsrat.', '民族冲突使帝国议会瘫痪。'), g('B', 'Social insurance in Austria (1887–1888).', '奥地利社会保险（1887—1888年）。')),
    CC(g('B', 'Industrial growth; agrarian Hungary.', '工业增长；农业之匈牙利。'), g('C', 'Annexed Bosnia without war.', '未经战争吞并波斯尼亚。'), g('A', 'Schoenberg, Kafka and Wittgenstein\'s generation.', '勋伯格、卡夫卡与维特根斯坦一代。'), TC,
       g('C', 'Obstruction in both parliaments.', '两国议会皆受阻挠。'), OC),
    CC(g('D', 'War economy; famine in Vienna (1917–1918).', '战争经济；维也纳饥荒（1917—1918年）。'), g('D', 'Defeats in Galicia and Serbia; collapse in 1918.', '加利西亚与塞尔维亚之败；1918年崩溃。'), OC, TC, g('D', 'Reichsrat suspended to 1917; dissolution.', '帝国议会中止至1917年；解体。'), g('D', 'Hunger and mass casualties.', '饥饿与大量伤亡。'))]
RT[GER] = [
    CC(g('A', 'Customs parliament and rapid industrial growth.', '关税议会与快速工业增长。'), g('S', 'Defeated France, a great power, in six months (1870–1871).', '六个月内击败法国这一强国（1870—1871年）。'), g('A', 'Wagner, Brahms and German scholarship.', '瓦格纳、勃拉姆斯与德意志学术。'), g('A', 'Krupp steel; chemistry and engineering.', '克虏伯钢铁；化学与工程。'),
       g('A', 'Federal constitution with universal male suffrage.', '设男子普选之联邦宪法。'), g('B', 'Freedom of movement and trade.', '迁徙与营业自由。')),
    CC(g('A', 'Second industrial economy of Europe; the mark (1873).', '欧洲第二大工业经济体；马克（1873年）。'), g('A', 'The strongest army in Europe; peace kept.', '欧洲最强陆军；维持和平。'), g('A', 'Nietzsche, Wagner\'s Bayreuth, Ranke.', '尼采、瓦格纳之拜罗伊特、兰克。'), g('A', 'Siemens, Benz\'s motor car (1886), Koch\'s bacteriology.', '西门子、本茨汽车（1886年）、科赫之细菌学。'),
       g('A', 'Bismarck\'s federal state and Reich institutions.', '俾斯麦之联邦国家与帝国制度。'), g('S', 'The first national social insurance (1883–1889), copied worldwide.', '首个全国社会保险（1883—1889年），为世界仿效。')),
    CC(g('A', 'Europe\'s largest industrial economy by 1913.', '1913年为欧洲最大工业经济体。'), g('A', 'Army and the second-largest navy.', '陆军与世界第二大海军。'), g('A', 'Thomas Mann, Max Weber, expressionism.', '托马斯·曼、马克斯·韦伯、表现主义。'),
       g('S', 'World lead in chemistry, physics and electrical industry: Röntgen, Planck, Haber–Bosch.', '化学、物理与电气工业领先世界：伦琴、普朗克、哈伯-博施法。'), g('B', 'Reichstag and rule of law; personal rule of Wilhelm II.', '帝国议会与法治；威廉二世之亲政。'), g('A', 'Social insurance, schooling and public health.', '社会保险、教育与公共卫生。')),
    CC(g('D', 'Blockade and war economy; the turnip winter.', '封锁与战争经济；芜菁之冬。'), g('A', 'Fought a coalition of great powers for four years; defeated.', '与列强联盟作战四年；战败。'), OC, g('A', 'Chemical warfare, U-boats and aircraft.', '化学战、潜艇与飞机。'),
       g('D', 'Military dictatorship of the Supreme Army Command.', '最高陆军指挥部之军事独裁。'), g('D', 'Famine and two million dead.', '饥荒与两百万人死亡。'))]
RSRC = {HKA: W + ';' + WSG, BAD: W + ';' + WSG, WUE: W + ';' + WSG, LIE: W + ';' + WSL, NAS: W + ';' + WSG, HDA: W + ';' + WSG, MEC: W + ';' + WSG,
        BRU: W + ';' + WSG, AH: W + ';' + WSA + ';' + WSH, GER: W}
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

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print('phases:', {p: PH.get(p) for p in ALL})
print('adds:', BRU, 'records:', XR)
