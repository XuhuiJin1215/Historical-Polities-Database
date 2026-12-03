"""S236 — S3-G09-B4: Hungary to 1849, Austria to 1867 and Switzerland. Re-phases the Kingdom of Hungary (P00367), the Archduchy of
Austria and Austrian Empire (P00726), the Old Swiss Confederacy (P01430), the Swiss Confederation of 1803–1848 (P01431) and the federal
state (P01003); checks every legacy ruler row (the 178 federal presidents against two lists) and adds regents, rival kings and the heads of
government from the formal offices; adds the Republic of Geneva, the Free State of the Three Leagues and the Republic of the Seven Tithings
(R4 a) and Rákóczi's Confederated Estates (D1 a); tests Thököly, Neuchâtel, the lesser associates and the cantons; dated attributes,
per-phase measures, events, flags, administrations, crosswalk and ratings.
Kept as one batch by Xuhui (S236; about 51 phases against the W1 figure of ~45; ~300 ruler rows, ~40 to research).
PROPOSED 2026-11-19 (S236). Report notes/sessions/2026-11-19-S236-G09-B4.md. Template: changes/S235_G09_B3b.py (adds as in S234).

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Rákóczi's Confederated Estates (C086): 'a' a polity 1705–1711 (S217 R3 a: a new head-of-state office, the ruling prince with a senate,
     elected at Szécsény, and the dethronement at Ónod) | 'b' part of the Kingdom of Hungary (the estates kept the kingdom's name and laws).
  D2 Thököly's Principality of Upper Hungary (C084): 'a' recorded i2_t1 (an Ottoman vassal created by the sultan's ahdname, its war and
     diplomacy the Porte's; the Ottomans arrested Thököly in 1685) | 'b' a polity 1682–1685.
  D3 Start of the Three Leagues (C069): 'a' 1524 (the Bundesbrief, the common constitution; traditional start 1471 labelled) |
     'b' c. 1471 (joint diets from 1461, the Swabian War and the Valtellina conquest before 1524).
  D4 The Valais (C080): 'a' the Republic of the Seven Tithings from 1634 (the bishop's renunciation of the Carolina); the episcopal state
     before, a prince of the Empire, recorded filter | 'b' one polity from 1475 with the prince-bishops as heads to 1634.
  D5 Neuchâtel (C070): 'a' recorded i5_v3 (an associate under absentee princes, protected by the cantons; no war or treaty of its own) |
     'b' a polity 1707–1806 in personal union with Prussia.

Run from the repo root:  python changes/S236_G09_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S236')
DATE = '2026-11-19'
W = 'enwiki'
CE = 'reg.central_europe'
CLIO = 'cliopatria'
HUN, AUS, OSC, SC2, SWI = 'P00367', 'P00726', 'P01430', 'P01431', 'P01003'
HRE, BOH, OTT, FR1, FRE, PRU, POL, AH, PLC, BAV, SAX, RUS = ('P00338', 'P00355', 'P00621', 'P00904', 'P00920', 'P00780', 'P02040', 'P01028',
                                                           'P00804', 'P00823', 'P00659', 'P00600')
TAG = ('S3-G09-B4 (S236): ', 'S3-G09-B4（S236）：')

# ------------------------------------------------------------------ sources
THU, TAU, WSCH, CAMB, HNM, EBR, HLSD, HLSG, HLSJ, EB26, PARL, FOTWH, FOTWA = (
    'tacitus_hungary', 'tacitus_austria', 'worldstatesmen_switzerland', 'cambridge_schwarzenberg', 'hnm_kuruc_state', 'eb1911_rakoczy',
    'hls_drei_buende', 'hls_genf', 'hls_jost_landeshauptmann', 'eb1911_switzerland', 'parlament_ch_presidents', 'fotw_hungary', 'fotw_austria')
for args in [
        (THU, 'Ö. Martinsson, Tacitus Historical Atlas, "Kings and Princes of Hungary" (tacitus.nu; read with the web fetch tool, S236)',
         'https://www.tacitus.nu/historical-atlas/regents/centraleurope/hungary.htm', DATE,
         'The grand princes from c. 895 and the kings to 1918 with years, the anti-kings of 1162–1165 and Bethlen (1620–1622), the Zápolyas opposing the Habsburgs.'),
        (TAU, 'Ö. Martinsson, Tacitus Historical Atlas, "Regents of Austria" (tacitus.nu; read with the web fetch tool, S236)',
         'https://tacitus.nu/historical-atlas/regents/centraleurope/austria.htm', DATE,
         'Dukes, archdukes and emperors with years: Ladislaus 1440–1457, Albert VI 1457–1463, Frederick V 1457–1493, Rudolf 1576–1608, Matthias 1608–1619, Francis Stephen 1740–1765, Joseph II 1765–1790.'),
        (WSCH, 'B. Cahoon, WorldStatesmen.org, "Switzerland" (read in the built-in browser, S236)', 'https://www.worldstatesmen.org/Switzerland.html', DATE,
         'Chronology 1291–2001; the Landammänner der Schweiz 1803–1814, the presidents of the Diet 1814–1848 and the presidents of the Confederation from 20 November 1848 with exact dates (acting terms of 1867, 1870, 1881 and 1888); the flag unofficial from 12 September 1848, adopted 12 December 1889.'),
        (CAMB, 'Austrian History Yearbook, "Felix Schwarzenberg: military diplomat" (cambridge.org; read through a search extract, S236), with the enwiki list of minister-presidents',
         'https://www.cambridge.org/core/journals/austrian-history-yearbook/article/felix-schwarzenberg-military-diplomat/01078C4752136A2A5DFAC045D85B5F8C', DATE,
         'Search extract: Schwarzenberg minister-president from 21 November 1848 to 5 April 1852, presiding over a responsible council of ministers.'),
        (HNM, 'Hungarian National Museum, permanent exhibition guide (library.hungaricana.hu; read through a search extract, S236)',
         'https://library.hungaricana.hu/en/view/ORSZ_NEMZ_TortKiallVezet_3_18_19_sz_angol/?pg=10', DATE,
         'Search extract: the kuruc state evolved a structure of its own; at the Diet of Szécsény (1705) the allied Hungarian estates elected Rákóczi ruling prince; the Diet of Ónod (1707) proclaimed the dethronement of the Habsburgs.'),
        (EBR, 'Encyclopaedia Britannica (1911), "Rákóczy" (en.wikisource; read through a search extract, S236)', 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/R%C3%A1k%C3%B3czy', DATE,
         'Search extract: Francis II could put 100,000 men in the field (1705) and held a diet at Szécsény in September 1705 to settle the government of the country.'),
        (HLSD, 'Historisches Lexikon der Schweiz, "Drei Bünde" (hls-dhs-dss.ch; read through a search extract, S236)', 'https://hls-dhs-dss.ch/de/articles/026840', DATE,
         'Search extract: the three leagues integrated from 1450; the Bundesbrief of 23 September 1524 gave them a common constitution and the status of a republican free state, which lasted until 1798.'),
        (HLSG, 'Historisches Lexikon der Schweiz, "Genf (Kanton)" and "Genf (Gemeinde)" (hls-dhs-dss.ch; read through search extracts, S236)', 'https://hls-dhs-dss.ch/de/articles/007398', DATE,
         'Search extracts: 1534–1798 the Seigneurie and Republic of Geneva; 1798–1813 in the French department of Léman; a canton of the Confederation since 1815.'),
        (HLSJ, 'Historisches Lexikon der Schweiz, "Jost, Hildebrand" and "Landeshauptmann (Wallis)" (hls-dhs-dss.ch; read through search extracts, S236)', 'https://hls-dhs-dss.ch/de/articles/021481/2008-02-04/', DATE,
         'Search extracts: Bishop Jost had to confirm his renunciation of the Carolina in writing in 1634; the Landeshauptmann, elected by the Landrat, became the head of the tithings of the Republic of Valais.'),
        (EB26, 'Encyclopaedia Britannica (1911), "Switzerland" and "Grisons", vol. 26 (read through a search extract of the wikisource page, S236)', 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Grisons', DATE,
         'Search extract: the formal union of the three leagues dates only from 1524; documentary proof is wanting of the alleged meeting at Vazerol in 1471.'),
        (PARL, 'Swiss Parliament, "Election of the President of the Confederation" (parlament.ch; read with the web fetch tool, S236)',
         'https://www.parlament.ch/fr/über-das-parlament/archive/retrospective-des-elections/election-du-president', DATE,
         'The presidents of the Confederation 2000–2026 by administrative year.'),
        (FOTWH, 'Flags of the World, "Hungary" (crwflags.com; read through search extracts, S236)', 'https://crwflags.com/FOTW/Flags/hu.html', DATE,
         'Search extracts: the red-white-green tricolour first used in 1848–1849; the official flag in 1848–1849 and again from 1867.'),
        (FOTWA, 'Flags of the World, "Austro-Hungarian Empire: black-yellow Landesfarben" (crwflags.com; read through search extracts, S236)', 'https://crwflags.com/FoTW/FLAGS/ah-mon.html', DATE,
         'Search extracts: the black-yellow flag of the monarchy; black and yellow bicolours in use until 1786 at sea, and on land as the Austrian Landesfarben to 1918.')]:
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
for pl, lat, lon, qid in [('place.buda', '47.467', '19.05', 'Q193478'), ('place.esztergom', '47.786', '18.74', 'Q171353'),
                          ('place.bratislava', '48.144', '17.11', 'Q1780'), ('place.bern', '46.948', '7.448', 'Q70'), ('place.sion', '46.231', '7.359', 'Q68136')]:
    d.set_term('places', pl, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S236)')
for tid, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.visegrad', 'Visegrád', '维谢格拉德', 'Visegrád', '维谢格拉德', 'HUN', '47.785', '18.974', 'Q548097', 'Royal seat of the Angevin kings of Hungary (1323–1408)', '匈牙利安茹王朝诸王之驻地（1323—1408年）'),
        ('place.geneva', 'Geneva', '日内瓦', 'Geneva', '日内瓦', 'CHE', '46.202', '6.147', 'Q71', 'City-republic of Geneva', '日内瓦城市共和国'),
        ('place.chur', 'Chur', '库尔', 'Chur', '库尔', 'CHE', '46.85', '9.533', 'Q69007', 'Chief town of the League of God\'s House; the Bundstag of the Three Leagues met in turn at Chur, Ilanz and Davos', '神之家同盟之首府；三同盟议会轮流于库尔、伊兰茨与达沃斯召开'),
        ('place.baden_ch', 'Baden (Aargau)', '巴登（阿尔高）', 'Baden', '巴登', 'CHE', '47.467', '8.3', 'Q63939', 'Usual meeting place of the Diet of the Old Swiss Confederacy (1426–1712)', '旧瑞士邦联议会之常设会址（1426—1712年）'),
        ('place.frauenfeld', 'Frauenfeld', '弗劳恩费尔德', 'Frauenfeld', '弗劳恩费尔德', 'CHE', '47.55', '8.9', 'Q68120', 'Meeting place of the Diet of the Old Swiss Confederacy after the Toggenburg War (1712–1798)', '托根堡战争后旧瑞士邦联议会之会址（1712—1798年）')]:
    d.add_term('places', id=tid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, note_en=nen, note_zh=nzh, source=W)
for tid, en, zh, nen, nzh in [
        ('title.chairman_ministers_conference', 'Chairman of the Ministers\' Conference', '大臣会议主席',
         'Head of the Austrian ministers\' conference (Ministerkonferenz) in place of a minister-president, 1852–1867', '1852—1867年代替首相主持奥地利大臣会议者'),
        ('title.president_national_defence_committee', 'President of the Committee of National Defence', '国防委员会主席',
         'Head of the Hungarian Committee of National Defence, the revolutionary executive of October 1848 – May 1849', '匈牙利国防委员会主席，1848年10月至1849年5月之革命行政机构首脑'),
        ('title.ruling_prince', 'Ruling Prince', '执政亲王',
         'Vezérlő fejedelem: the elected head of Rákóczi\'s Confederated Estates of Hungary (1705–1711)', '“执政亲王”：拉科齐之匈牙利联合等级之民选首脑（1705—1711年）')]:
    d.add_term('titles', id=tid, en=en, zh=zh, gender='n', source=W, note_en=nen, note_zh=nzh)
MP, CMC, PNDC, PM, RP_ = 'title.minister_president', 'title.chairman_ministers_conference', 'title.president_national_defence_committee', 'title.prime_minister', 'title.ruling_prince'
KING, QUEEN, GP, ARCH, ARCHF, EMP, REGT, GOVP, LAND, PRES = ('title.king', 'title.queen', 'title.grand_prince', 'title.archduke', 'title.archduchess',
                                                            'title.emperor', 'title.regent', 'title.governor_president', 'title.landammann', 'title.president_lianbangzhuxi')

# ------------------------------------------------------------------ 1. polity fields and spans (notes refreshed; nominal years labelled, v1.44)
d.set_polity(HUN, source=W, enwiki='Kingdom of Hungary', wikidata='Q171150', present_day_codes='HUN;SVK;ROU;SRB;HRV;UKR;AUT')
d.set_polity(AUS, source=W, enwiki='Archduchy of Austria', wikidata='Q699964')
d.set_polity(OSC, source=W, enwiki='Old Swiss Confederacy', wikidata='Q435583')
d.set_polity(SWI, source=W, enwiki='Switzerland', wikidata='Q39')
d.set_span(HUN, 1, certainty='probable', source=W + ';' + THU, note_en=TAG[0] + (
    'S230 C031. The Magyar conquest of the Carpathian Basin under Árpád (c. 895): grand princes over a federation of tribes. Stephen I was crowned king '
    '(25 December 1000): one polity across the change of title (v1.7). After the Árpáds died out (1301) the kings were elected by the estates; after Mohács '
    '(1526) the diet elected both John Zápolya and Ferdinand I. Zápolya\'s Eastern Hungarian Kingdom (1526–1570) kept the kingdom\'s name, crown and diet and is '
    'part of this polity (S217 R3 a; the Zápolyas are rival kings in the ruler list); after the Treaty of Speyer (1570) it became the Principality of '
    'Transylvania (G11). The Habsburg kings ruled Royal Hungary, and after the reconquest (1686–1699) the whole kingdom, as a separate realm with its own diet, '
    'laws and customs border (hereditary from the Diet of 1687; Regnum Independens, Act X of 1790), in personal union with their other lands (§3.2 v1.15, '
    'U0028). Rákóczi\'s Confederated Estates (1705–1711) are a polity of their own (D1 a). The April Laws (1848) made it a constitutional monarchy with a '
    'responsible ministry. Ends 1849: after the declaration of independence (14 April 1849) and the surrender at Világos (13 August 1849) the constitution and '
    'the diet were suspended and Hungary was governed as provinces of the Austrian Empire until the Compromise of 1867 (Austria-Hungary). Evidence tier A.'), note_zh=TAG[1] + (
    'S230 C031。阿尔帕德率马扎尔人征服喀尔巴阡盆地（约895年）：大公统率部落联盟。伊什特万一世加冕为王（1000年12月25日）：称号变更前后为同一政权（v1.7）。阿尔帕德王朝绝嗣（1301年）后国王由'
    '等级会议选立；莫哈奇之战（1526年）后议会先后选立扎波利亚·亚诺什与斐迪南一世。扎波利亚之东匈牙利王国（1526—1570年）保留王国之名号、圣冠与议会，为本政权之一部分（S217 R3 a；扎波利亚父子'
    '于统治者列表中为对立国王）；施派尔条约（1570年）后成为特兰西瓦尼亚公国（G11）。哈布斯堡诸王统治王室匈牙利，收复（1686—1699年）后统治全国，其为保有本国议会、法律与关税边界之独立王国'
    '（1687年议会定为世袭；1790年第十号法律“独立王国”条款），与其诸领地为共主联合（§3.2 v1.15，U0028）。拉科齐之联合等级（1705—1711年）另为一政权（D1 a）。四月法律（1848年）使之成为'
    '设责任内阁之君主立宪国。止于1849年：独立宣言（1849年4月14日）与维拉戈什投降（1849年8月13日）后，宪法与议会被中止，匈牙利作为奥地利帝国诸省受治，至1867年妥协（奥匈帝国）止。证据等级A。'))
d.set_span(AUS, 1, certainty='probable', source=W + ';' + TAU, note_en=TAG[0] + (
    'S230 C067. The Habsburg duchy of Austria, raised to an archduchy when Emperor Frederick III confirmed the Privilegium Maius (6 January 1453); included from '
    'that year as the dominant house of the Empire (HRE filter, R1 a). Nominal start: 1156 (Duchy of Austria, Privilegium Minus; HRE filter). From 1526 the '
    'archdukes were also kings of Bohemia and Hungary (the Habsburg Monarchy, a union of crowns, v1.15, U0028); this entry stands for the Austrian hereditary '
    'lands and the dynasty\'s central government, with the Bohemian lands after their chancellery merged with the Austrian (1749), the Austrian Netherlands, '
    'the Italian lands, Transylvania and Galicia. Francis II proclaimed the Empire of Austria (11 August 1804): a change of title by the same state and house '
    '(v1.7). Hungary kept its own constitution until 1849 and was then governed as part of the empire. A constitutional monarchy 1848–1851 and from the '
    'February Patent (1861), neo-absolutist between. Ends 1867: the Austro-Hungarian Compromise created the dual monarchy (R1). Evidence tier A.'), note_zh=TAG[1] + (
    'S230 C067。哈布斯堡家族之奥地利公国，皇帝腓特烈三世确认《大特许状》（1453年1月6日）后升为大公国；作为帝国之主导王室自该年计入（神圣罗马帝国筛选，R1 a）。名义起始：1156年（奥地利公国，'
    '《小特许状》；神圣罗马帝国筛选）。1526年起大公兼任波希米亚与匈牙利国王（哈布斯堡君主国，王冠联合，v1.15，U0028）；本条目指奥地利世袭领地及王朝中央政府，含宫廷总理府合并（1749年）后之'
    '波希米亚诸领、奥属尼德兰、意大利诸领、特兰西瓦尼亚与加利西亚。弗朗茨二世宣布成立奥地利帝国（1804年8月11日）：同一国家与王室之称号变更（v1.7）。匈牙利保有本国宪法至1849年，其后作为帝国'
    '一部分受治。1848—1851年及二月特许令（1861年）后为君主立宪国，其间为新专制主义。止于1867年：奥匈折衷方案建立二元君主国（R1）。证据等级A。'))
d.set_span(OSC, 1, certainty='probable', source=W + ';' + WSCH, note_en=TAG[0] + (
    'S230 C055. The valley communities of Uri, Schwyz and Unterwalden concluded the Federal Charter (August 1291), the traditional founding document; joined by '
    'Lucerne, Zurich, Glarus, Zug and Bern (1332–1353) and by thirteen cantons by 1513, with allied associates. A confederation with a standing Diet '
    '(Tagsatzung), joint wars, treaties and common subject lands (I5 v1.12): it defeated the Habsburgs (Morgarten 1315, Sempach 1386) and Burgundy (1474–1477), '
    'was de facto independent of the Empire after the Swabian War (1499) and formally at Westphalia (1648). The cantons are members (R4 a, recorded i5_v3); the '
    'associates are tested singly (Geneva, the Three Leagues and the Valais are polities of their own). No head of state; no rulers are entered (A.3). Ends '
    '1798: the French invasion overthrew it and the Helvetic Republic was proclaimed (12 April 1798; a French client, not counted: I2 v1.22 T3, S62). Evidence tier A.'), note_zh=TAG[1] + (
    'S230 C055。乌里、施维茨与翁特瓦尔登诸谷地社区订立《联邦宪章》（1291年8月），为传统之建国文献；卢塞恩、苏黎世、格拉鲁斯、楚格与伯尔尼相继加入（1332—1353年），至1513年共十三州，另有盟邦。'
    '设常设议会（联邦议会）、共同作战、缔约并共管属地之邦联（I5 v1.12）：击败哈布斯堡家族（1315年莫尔加滕、1386年森帕赫）与勃艮第（1474—1477年），施瓦本战争（1499年）后事实上独立于帝国，'
    '威斯特伐利亚和约（1648年）正式独立。各州为成员（R4 a，记为i5_v3）；盟邦逐一检验（日内瓦、三同盟与瓦莱另为政权）。无国家元首；不录统治者（A.3）。止于1798年：法国入侵推翻邦联，海尔维第'
    '共和国成立（1798年4月12日；法国附庸国，不计入：I2 v1.22 T3，S62）。证据等级A。'))
d.set_span(SC2, 1, certainty='probable', source=W + ';' + WSCH, note_en=TAG[0] + (
    'S230 C090. Napoleon\'s Act of Mediation (19 February 1803, in force 10 March) abolished the Helvetic Republic and restored a confederation of 19 cantons '
    'with a Diet presided over by the Landammann der Schweiz, the chief magistrate of the year\'s directorial canton; Napoleon imposed the Act once as "Mediator" '
    'and bound the confederation by alliance and troop quotas, but the cantons chose their own governments: kept under I2 v1.22 T3 (S62). The Diet repealed the '
    'Act (29 December 1813); the Federal Treaty of 22 cantons (7 August 1815) followed, and the Congress of Vienna recognised permanent neutrality. A '
    'confederation with a standing Diet (I5 v1.12); no single head of state after 1813 (A.3). Ends 1848: after the Sonderbund War (November 1847) the Federal '
    'Constitution created the federal state (12 September 1848).'), note_zh=TAG[1] + (
    'S230 C090。拿破仑之《调停法》（1803年2月19日，3月10日生效）废除海尔维第共和国，恢复19州邦联，联邦议会由当年主持州首席行政长官“瑞士首席行政长官”主持；拿破仑以“调停者”身份一次性强加'
    '该法，并以同盟与兵额约束邦联，但各州自选政府：依I2 v1.22 T3保留（S62）。联邦议会废除该法（1813年12月29日），继以22州之《联邦条约》（1815年8月7日），维也纳会议承认其永久中立。设常设'
    '议会之邦联（I5 v1.12）；1813年后无单一国家元首（A.3）。止于1848年：分离联盟战争（1847年11月）后联邦宪法建立联邦国家（1848年9月12日）。'))
d.set_span(SWI, 1, certainty='probable', source=W + ';' + WSCH, note_en=TAG[0] + (
    'S230 C090. After the Sonderbund War (1847) the Diet adopted the Federal Constitution (12 September 1848, in force 16 November), which turned the confederation '
    'of cantons into a federal state (R1); revised constitutions of 1874 and 1999 (in force 1 January 2000). Its collective executive, the seven-member Federal '
    'Council, elects no head of state; the Federal Assembly elects one councillor each year as President of the Confederation, who chairs the council.'), note_zh=TAG[1] + (
    'S230 C090。分离联盟战争（1847年）后联邦议会通过联邦宪法（1848年9月12日，11月16日生效），将各州邦联改为联邦国家（R1）；1874年与1999年（2000年1月1日生效）修宪。其集体行政机构为七人'
    '联邦委员会，不设国家元首；联邦议会每年选一名委员任联邦主席，主持委员会。'))
for pid, typ, en, zh, s, e, nen, nzh in [
        (HUN, 'historiographic', 'Lands of the Crown of Saint Stephen', '圣伊什特万王冠领地', 1102, 1849, 'Hungary with Croatia-Slavonia and the dependent lands of the Holy Crown', '匈牙利连同克罗地亚-斯拉沃尼亚及圣冠所属诸地'),
        (OSC, 'historiographic', 'Old Swiss Confederacy', '旧瑞士邦联', 1291, 1798, 'The conventional English name; the polity\'s label', '英语通称；即本政权标签'),
        (SC2, 'historiographic', 'Mediation and Restoration Switzerland', '调停与复辟时期之瑞士', 1803, 1848, 'Swiss historiography divides the period into the Mediation (1803–1813), the Restoration and the Regeneration', '瑞士史学将此时期分为调停（1803—1813年）、复辟与再生'),
        (SWI, 'official', 'Swiss Confederation', '瑞士联邦', 1848, '', 'Confoederatio Helvetica (CH); the conventional name is Switzerland', '“海尔维第邦联”（CH）；通称瑞士')]:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. adds: Geneva, the Three Leagues, the Seven Tithings (R4 a) and Rákóczi's Confederated Estates (D1 a)
G_EN = ('S230 C074 (R4 a). The citizens\' councils, allied with Bern and Fribourg (1526), drove out the prince-bishop and the Savoyard vidomne; in October 1534 '
        'the councils declared the see vacant and claimed the sovereign rights (laws, war and peace, coinage), and the General Council adopted the Reformation '
        '(21 May 1536). An associate of the Swiss Confederacy, not a canton: it made its own treaties (the perpetual alliance with Zurich and Bern, 1584; the '
        'Treaty of Saint-Julien with Savoy after the Escalade, 1603) and kept its own garrison and diplomacy between France and Savoy. Ends 1798: under French '
        'economic and political pressure the councils requested annexation (15 April 1798); Geneva became the chief town of the French department of Léman. '
        'Evidence tier A.')
G_ZH = ('S230 C074（R4 a）。市民议会与伯尔尼、弗里堡结盟（1526年），逐出亲王主教及萨伏依之代理人；1534年10月议会宣布主教座空缺，自取主权（立法、宣战媾和、铸币），全体大会采纳宗教改革'
        '（1536年5月21日）。为瑞士邦联之盟邦而非一州：自行缔约（1584年与苏黎世、伯尔尼之永久同盟；攀城之役后与萨伏依订立1603年圣朱利安条约），于法国与萨伏依之间保有本国驻军与外交。止于1798年：'
        '迫于法国之经济与政治压力，议会请求并入法国（1798年4月15日）；日内瓦成为法国莱芒省首府。证据等级A。')
G2_EN = ('After a gap (1798–1813: annexed to France as the department of Léman), the Napoleonic garrison left (30 December 1813) and the old councils proclaimed '
         'the restoration of the Republic (31 December 1813; §3.3: the same institutions after 15 years). Ends 1815: the Diet admitted Geneva as a canton of the '
         'Swiss Confederation (19 May 1815; Federal Treaty of 7 August 1815).')
G2_ZH = ('经中断（1798—1813年：并入法国为莱芒省）后，拿破仑驻军撤离（1813年12月30日），旧议会宣布共和国复国（1813年12月31日；§3.3：相隔15年之同一制度）。止于1815年：联邦议会接纳日内瓦'
         '为瑞士邦联之一州（1815年5月19日；1815年8月7日联邦条约）。')
GEN = ADD({'evidence_tier': 'A', 'present_day_codes': 'CHE', 'name_en': 'Republic of Geneva', 'name_zh': '日内瓦共和国', 'enwiki': 'Republic of Geneva',
           'wikidata': 'Q23366230', 'founder_en': '', 'founder_zh': '', 'lineage_id': ''},
          [SP(1534, 1798, W + ';' + HLSG, G_EN, G_ZH), SP(1813, 1815, W + ';' + HLSG, G2_EN, G2_ZH, tag=False)],
          [P(1534, 1603, 'Reformation and Calvin\'s Geneva', '宗教改革与加尔文之日内瓦',
             'From the independence of 1534: the Reformation (1536), Calvin\'s Ecclesiastical Ordinances (1541) and Academy (1559), the Protestant refuge and the Savoyard threat, until the Escalade and the Treaty of Saint-Julien (1603).',
             '自1534年独立起：宗教改革（1536年），加尔文之《教会法规》（1541年）与日内瓦学院（1559年），新教避难所与萨伏依之威胁，至攀城之役与圣朱利安条约（1603年）止。'),
           P(1603, 1738, 'Patrician republic after Saint-Julien', '圣朱利安条约后之贵族共和国',
             'From the Treaty of Saint-Julien (1603): the Huguenot refuge after 1685, watchmaking and banking, the Little Council\'s oligarchy and Fatio\'s execution (1707), until the Mediation of 1738.',
             '自圣朱利安条约（1603年）起：1685年后之胡格诺派避难潮，制表与银行业，小议会之寡头统治与法蒂奥被处决（1707年），至1738年调停止。'),
           P(1738, 1792, 'Mediated constitution and the Enlightenment', '调停宪制与启蒙时代',
             'From the Règlement of the Mediation (1738): Rousseau and Voltaire, the disputes of citizens, burghers and natives, the revolution and restoration of 1782, until the revolution of December 1792.',
             '自1738年调停章程起：卢梭与伏尔泰，公民、市民与土著之争，1782年之革命与复辟，至1792年12月革命止。'),
           P(1792, 1798, 'Revolutionary republic', '革命共和国',
             'From the revolution of December 1792: equal rights for all inhabitants, the democratic constitution of 1794 and the Genevan Terror, until annexation by France (1798).',
             '自1792年12月革命起：全体居民平权，1794年民主宪法与日内瓦恐怖，至并入法国（1798年）止。'),
           P(1813, 1815, 'Restored republic', '复国之共和国',
             'From the restoration of 31 December 1813: the old councils and the Austrian presence, until admission to the Swiss Confederation (1815).',
             '自1813年12月31日复国起：旧议会与奥地利驻军，至加入瑞士邦联（1815年）止。')],
          W + ';' + HLSG, 'S230 C074 add (R4 a)')
L_EN = ('S230 C069 (R4 a; D3 a). The League of God\'s House (1367), the Grey League (1395/1424) and the League of the Ten Jurisdictions (1436) of old Raetia '
        'held joint diets from 1461, fought the Swabian War (Calven, 1499) and conquered the Valtellina, Bormio and Chiavenna (1512) together; the Bundesbrief of '
        '23 September 1524 gave them a common constitution with a Bundstag meeting in turn at Ilanz, Chur and Davos, and the Ilanz Articles (1524, 1526) ended the '
        'bishop of Chur\'s secular power. Traditional (nominal) start: 1471 (the alliance said to have been sworn at Vazerol; no document survives). An associate '
        'of the Swiss Confederacy and itself a confederation (I5 v1.12): it ruled its Italian subject lands and made treaties with France, Venice, Spain and '
        'Austria; in the Bündner Wirren (1620–1639) Austria, Spain and France occupied it in turn. It lost the Valtellina to the Cisalpine Republic (10 October '
        '1797). Ends 1799: after an Austrian occupation called in by the Leagues (1798), the French conquered the Grisons (March 1799) and incorporated it into the '
        'Helvetic Republic as the canton of Raetia (21 April 1799; HLS gives 1798). Evidence tier A.')
L_ZH = ('S230 C069（R4 a；D3 a）。古雷蒂亚之神之家同盟（1367年）、灰色同盟（1395/1424年）与十法区同盟（1436年）自1461年起举行联席会议，共同进行施瓦本战争（1499年卡尔文之役），并共同征服瓦尔泰利纳、'
        '博尔米奥与基亚文纳（1512年）；1524年9月23日联盟书予之共同宪章，设轮流于伊兰茨、库尔与达沃斯召开之同盟议会，伊兰茨条款（1524、1526年）终结库尔主教之世俗权力。传统（名义）起始：1471年'
        '（相传于瓦泽罗尔立盟；无文献存世）。为瑞士邦联之盟邦，其本身亦为邦联（I5 v1.12）：统治意大利属地，并与法国、威尼斯、西班牙与奥地利缔约；格劳宾登动乱（1620—1639年）中先后为奥地利、'
        '西班牙与法国占领。失瓦尔泰利纳于奇萨尔皮纳共和国（1797年10月10日）。止于1799年：经同盟招请之奥地利占领（1798年）后，法军征服格劳宾登（1799年3月），并入海尔维第共和国为雷蒂亚州'
        '（1799年4月21日；《瑞士历史辞典》作1798年）。证据等级A。')
LEA = ADD({'evidence_tier': 'A', 'present_day_codes': 'CHE;ITA', 'name_en': 'Free State of the Three Leagues', 'name_zh': '三同盟自由邦', 'enwiki': 'Three Leagues',
           'wikidata': 'Q672685', 'founder_en': '', 'founder_zh': '', 'lineage_id': ''},
          [SP(1524, 1799, W + ';' + HLSD + ';' + EB26, L_EN, L_ZH)],
          [P(1524, 1620, 'Free State and the subject lands', '自由邦与意大利属地',
             'From the Bundesbrief (1524): the Ilanz Articles and the Reformation, the communes\' rule over the Valtellina, Bormio and Chiavenna, the alliances with France and Venice, until the Valtellina massacre (1620).',
             '自联盟书（1524年）起：伊兰茨条款与宗教改革，诸公社统治瓦尔泰利纳、博尔米奥与基亚文纳，与法国、威尼斯结盟，至瓦尔泰利纳屠杀（1620年）止。'),
           P(1620, 1639, 'Bündner Wirren', '格劳宾登动乱',
             'From the Valtellina massacre (1620): Austrian and Spanish invasions, the French campaigns under Rohan, Jürg Jenatsch, until the capitulation of Milan restored the subject lands (1639).',
             '自瓦尔泰利纳屠杀（1620年）起：奥地利与西班牙入侵，罗昂率法军之战役，于尔格·耶纳奇，至米兰协定归还属地（1639年）止。'),
           P(1639, 1797, 'Restored Free State', '恢复之自由邦',
             'Long phase: no change of government type, territory or constitution between the capitulation of Milan (1639) and the loss of the Valtellina (1797): the communes\' rule, the Salis and Planta families, neutrality.',
             '长阶段：自米兰协定（1639年）至失去瓦尔泰利纳（1797年）之间政体、领土与宪制均无变更：公社统治，萨利斯与普兰塔家族，中立。'),
           P(1797, 1799, 'After the loss of the Valtellina', '失去瓦尔泰利纳之后',
             'From the annexation of the Valtellina, Bormio and Chiavenna to the Cisalpine Republic (1797): the refusal to join the Helvetic Republic and the Austrian occupation (1798), until the French conquest (1799).',
             '自瓦尔泰利纳、博尔米奥与基亚文纳并入奇萨尔皮纳共和国（1797年）起：拒绝加入海尔维第共和国与奥地利占领（1798年），至法军征服（1799年）止。')],
          W + ';' + HLSD, 'S230 C069 add (R4 a, D3 a)')
V_EN = ('S230 C080 (R4 a; D4 a). The seven tithings (Zenden) of the Upper Valais — Goms, Brig, Visp, Raron, Leuk, Sierre and Sion — had won rights from the '
        'prince-bishops of Sion since the 14th century and with the bishop conquered the Savoyard Lower Valais (1475, 1536), ruled thereafter as subject land; '
        'the Valais became an associate of the Confederacy (1416/1529). Nominal start: 1475 (the episcopal state with the tithings; the prince-bishop, count and '
        'prefect of the Empire, is cut by the HRE filter, D4 a). The tithings forced Bishop Hildebrand Jost to renounce the Carolina, the claimed Carolingian grant '
        'of temporal power (1613, 1628), confirmed in writing in 1634: from then a republic of the tithings under the Landrat and the elected Landeshauptmann, who '
        'conducted its diplomacy (alliances with the Catholic cantons, Savoy and France). The Landeshauptmann is not entered as a ruler: an elected chief '
        'magistrate presiding over the Landrat, as the Bürgermeister or Schultheiss of the cantons (A.3). Ends 1798: the Lower Valais rose and won equal status '
        '(February 1798) and the French invasion merged the Valais into the Helvetic Republic. Evidence tier A.')
V_ZH = ('S230 C080（R4 a；D4 a）。上瓦莱之七区——戈姆斯、布里格、菲斯普、拉龙、洛伊克、谢尔与锡永——自14世纪起自锡永亲王主教取得诸权，并与主教共同征服萨伏依所属之下瓦莱（1475、1536年），'
        '此后作为属地统治；瓦莱成为邦联之盟邦（1416/1529年）。名义起始：1475年（主教国与诸区；亲王主教为帝国伯爵兼长官，为神圣罗马帝国筛选所排除，D4 a）。诸区迫使主教希尔德布兰德·约斯特放弃'
        '“卡罗林”特许状（所称加洛林王朝授予之世俗权力）（1613、1628年），并于1634年书面确认：此后为由地方议会与民选首席长官统治之诸区共和国，后者主持外交（与天主教诸州、萨伏依及法国结盟）。'
        '首席长官不列为统治者：其为主持地方议会之民选首席行政官，同诸州之市长或执政（A.3）。止于1798年：下瓦莱起义取得平等地位（1798年2月），法国入侵将瓦莱并入海尔维第共和国。证据等级A。')
VAL = ADD({'evidence_tier': 'A', 'present_day_codes': 'CHE', 'name_en': 'Republic of the Seven Tithings', 'name_zh': '七区共和国', 'enwiki': 'Republic of the Seven Tithings',
           'wikidata': 'Q3456432', 'founder_en': '', 'founder_zh': '', 'lineage_id': ''},
          [SP(1634, 1798, W + ';' + HLSJ, V_EN, V_ZH)],
          [P(1634, 1798, 'Republic of the Seven Tithings', '七区共和国',
             'Long phase: no change of government type, territory or constitution from the renunciation of the Carolina (1634) to the end (1798): the Landrat and the Landeshauptmann, rule over Lower Valais, Stockalper\'s Simplon trade, until the Lower Valais revolt and the French invasion (1798).',
             '长阶段：自放弃“卡罗林”特许状（1634年）至终结（1798年）政体、领土与宪制均无变更：地方议会与首席长官，统治下瓦莱，施托卡尔珀之辛普朗贸易，至下瓦莱起义与法国入侵（1798年）止。')],
          W + ';' + HLSJ, 'S230 C080 add (R4 a, D4 a)')
R_EN = ('S230 C086 (D1 a). The kuruc rising under Francis II Rákóczi (from June 1703) held most of Hungary east and north of the Danube by late 1703. Nominal '
        'start: 1703 (the rising; the state order was proclaimed in 1705). The Diet of Szécsény (September 1705) formed the Confederated Estates of the Kingdom of '
        'Hungary and elected Rákóczi ruling prince (vezérlő fejedelem) with a 24-member senate, charged jointly with foreign affairs; the confederation kept its own '
        'army, copper coinage, administration and envoys (France, Russia, Sweden), and the Diet of Ónod dethroned the House of Habsburg (13 June 1707): a rival '
        'government proclaiming its own state order (S217 R3 a). Rákóczi was also elected Prince of Transylvania (1704; G11). Ends 1711: after Trenčín (1708) its '
        'territory shrank; Rákóczi left for Poland (21 February 1711) and his commander Károlyi concluded the Peace of Szatmár (29 April 1711; the army laid down '
        'its arms at Majtény, 1 May). Evidence tier A.')
R_ZH = ('S230 C086（D1 a）。拉科齐·费伦茨二世领导之库鲁茨起义（1703年6月起）至1703年末控制多瑙河以东以北之匈牙利大部。名义起始：1703年（起义；国家秩序于1705年宣布）。塞切尼议会（1705年9月）'
        '组成匈牙利王国联合等级，选拉科齐为执政亲王，设24人元老院，共掌外交；联合等级自有军队、铜币、行政与使节（法国、俄国、瑞典），奥诺德议会废黜哈布斯堡家族（1707年6月13日）：宣布自身国家秩序之'
        '对立政府（S217 R3 a）。拉科齐亦当选特兰西瓦尼亚亲王（1704年；G11）。止于1711年：特伦钦之役（1708年）后疆域缩减；拉科齐赴波兰（1711年2月21日），其将领卡罗伊订立萨特马尔和约（1711年4月29日；'
        '军队于5月1日在麦伊泰尼放下武器）。证据等级A。')
RAK = ADD({'evidence_tier': 'A', 'present_day_codes': 'HUN;SVK;ROU;UKR', 'name_en': 'Confederated Estates of Hungary', 'name_zh': '匈牙利联合等级',
           'enwiki': '', 'wikidata': '', 'founder_en': 'Francis II Rákóczi', 'founder_zh': '拉科齐·费伦茨二世', 'lineage_id': ''},
          [SP(1705, 1711, W + ';' + HNM + ';' + EBR, R_EN, R_ZH)],
          [P(1705, 1711, 'Rákóczi\'s ruling principality', '拉科齐之执政亲王国',
             'From the Diet of Szécsény (1705): the senate and the copper coinage, the dethronement at Ónod (1707), the defeat at Trenčín (1708), until the Peace of Szatmár (1711).',
             '自塞切尼议会（1705年）起：元老院与铜币，奥诺德废黜（1707年），特伦钦之败（1708年），至萨特马尔和约（1711年）止。')],
          W + ';' + HNM, 'S230 C086 add (D1 a)')
for pid, typ, en, zh, s, e, nen, nzh in [
        (GEN, 'official', 'Seigneurie and Republic of Geneva', '日内瓦领主国与共和国', 1534, 1798, 'Seigneurie de Genève, the official style (HLS)', '“日内瓦领主国”，正式称号（《瑞士历史辞典》）'),
        (LEA, 'historiographic', 'Grisons', '格劳宾登', 1524, 1799, 'Graubünden, from the Grey League; the later canton', '格劳宾登，得名于灰色同盟；后之州名'),
        (VAL, 'historiographic', 'Republic of Valais', '瓦莱共和国', 1634, 1798, 'The Landschaft Wallis; the later canton', '瓦莱地方；后之州名'),
        (RAK, 'historiographic', 'Kuruc state', '库鲁茨国', 1705, 1711, 'The Hungarian historiographic name (kuruc állam)', '匈牙利史学称谓')]:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)
d.add_relation(RAK, HUN, 'split_from', start=1705, certainty='certain', source=W + ';' + HNM,
               note_en='The Confederated Estates claimed the kingdom against Joseph I; the Peace of Szatmár (1711) returned the estates to the Habsburg king', note_zh='联合等级对约瑟夫一世争夺王国；萨特马尔和约（1711年）使诸等级重归哈布斯堡国王')

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words)
rp(HUN, [P(895, 955, 'Conquest and the raiding age', '征服与劫掠时代',
           'From the conquest of the Carpathian Basin under Árpád (c. 895): the victory at Pressburg (907) and raids across Europe, until the defeat on the Lechfeld (955).',
           '自阿尔帕德征服喀尔巴阡盆地（约895年）起：普雷斯堡之胜（907年）与遍及欧洲之劫掠，至莱希费尔德之败（955年）止。'),
         P(955, 1000, 'Taksony and Géza', '塔克绍尼与格扎',
           'From the Lechfeld (955): the end of the raids, Géza\'s consolidation of power and the first Christian missions, until Stephen\'s coronation (1000).',
           '自莱希费尔德之败（955年）起：劫掠终止，格扎集中权力与最早之基督教传教，至伊什特万加冕（1000年）止。'),
         P(1000, 1095, 'Stephen I and the early kingdom', '伊什特万一世与早期王国',
           'From Stephen I\'s coronation (1000): the counties and bishoprics, the pagan revolts and succession wars, Ladislaus I\'s laws and Croatia (1091), until Coloman\'s accession (1095).',
           '自伊什特万一世加冕（1000年）起：州郡与主教区，异教起义与继承战争，拉斯洛一世之法典与克罗地亚（1091年），至科洛曼即位（1095年）止。'),
         P(1095, 1241, 'Coloman to the Mongol invasion', '自科洛曼至蒙古入侵',
           'From Coloman\'s accession (1095): the union with Croatia (1102), Béla III\'s chancery and revenues, the Golden Bull (1222), until the Mongol invasion and Muhi (1241).',
           '自科洛曼即位（1095年）起：与克罗地亚联合（1102年），贝拉三世之文书院与岁入，金玺诏书（1222年），至蒙古入侵与穆希之战（1241年）止。'),
         P(1241, 1301, 'Rebuilding and the last Árpáds', '重建与末代阿尔帕德诸王',
           'From the Mongol invasion (1241): Béla IV\'s stone castles and settlers, the barons\' power under Ladislaus IV, until the Árpád line died out (1301).',
           '自蒙古入侵（1241年）起：贝拉四世之石堡与移民，拉斯洛四世时期之男爵势力，至阿尔帕德王朝绝嗣（1301年）止。'),
         P(1301, 1387, 'Angevin kings', '安茹王朝诸王',
           'From the end of the Árpáds (1301): the contested elections, Charles I\'s reforms and gold mines, Louis I\'s wars and the Polish union (1370), until Sigismund\'s coronation (1387).',
           '自阿尔帕德王朝终结（1301年）起：争议选举，查理一世之改革与金矿，路易一世之征战与波兰联合（1370年），至西吉斯蒙德加冕（1387年）止。'),
         P(1387, 1437, 'Reign of Sigismund', '西吉斯蒙德统治时期',
           'From Sigismund\'s coronation (1387): Nicopolis (1396), the barons\' leagues, the southern border defence and the imperial and Bohemian crowns, until his death (1437).',
           '自西吉斯蒙德加冕（1387年）起：尼科波利斯之战（1396年），男爵同盟，南境防御及帝国与波希米亚王冠，至其去世（1437年）止。'),
         P(1437, 1458, 'Habsburg and Jagiellonian kings and Hunyadi', '哈布斯堡与雅盖隆诸王及匈雅提',
           'From Albert\'s accession (1437): the double election of 1440, Varna (1444), John Hunyadi\'s regency and the relief of Belgrade (1456), until Matthias\'s election (1458).',
           '自阿尔布雷希特即位（1437年）起：1440年双重选举，瓦尔纳之战（1444年），匈雅提·亚诺什摄政与解贝尔格莱德之围（1456年），至马加什当选（1458年）止。'),
         P(1458, 1490, 'Reign of Matthias Corvinus', '马加什·科尔文统治时期',
           'From Matthias\'s election (1458): the Black Army and new taxes, the conquest of Moravia, Silesia and Vienna (1485), the Corvina library, until his death (1490).',
           '自马加什当选（1458年）起：黑军与新税，征服摩拉维亚、西里西亚与维也纳（1485年），科尔维纳图书馆，至其去世（1490年）止。'),
         P(1490, 1526, 'Jagiellonian kings to Mohács', '至莫哈奇之雅盖隆诸王',
           'From Vladislaus II\'s election (1490): the union with Bohemia, the Dózsa revolt (1514) and Werbőczy\'s Tripartitum, the fall of Belgrade (1521), until Mohács (1526).',
           '自弗拉迪斯拉夫二世当选（1490年）起：与波希米亚联合，多饶起义（1514年）与韦尔伯齐《三部法典》，贝尔格莱德陷落（1521年），至莫哈奇之战（1526年）止。'),
         P(1526, 1606, 'Partition and the Ottoman wars', '分裂与奥斯曼战争',
           'From Mohács (1526): the double election, the fall of Buda (1541) and the tripartition of the kingdom, the Long Turkish War, until Bocskai\'s Peace of Vienna and Zsitvatorok (1606).',
           '自莫哈奇之战（1526年）起：双重选举，布达陷落（1541年）与王国三分，长期战争，至博奇考伊之维也纳和约与日特瓦托罗克和约（1606年）止。'),
         P(1606, 1687, 'Royal Hungary', '王室匈牙利',
           'From the Peace of Vienna (1606): the estates\' constitution, the Counter-Reformation, the Wesselényi conspiracy and Thököly\'s rising, the recapture of Buda (1686), until the Diet of 1687 made the crown hereditary.',
           '自维也纳和约（1606年）起：等级宪制，反宗教改革，韦塞莱尼密谋与特克伊起义，收复布达（1686年），至1687年议会定王位为世袭止。'),
         P(1687, 1790, 'Reconquest and the Habsburg kingdom', '收复与哈布斯堡王国',
           'From the Diet of 1687: Karlowitz (1699), Rákóczi\'s war and Szatmár (1711), the Pragmatic Sanction (1723), resettlement, Maria Theresa and Joseph II, until the Diet of 1790.',
           '自1687年议会起：卡尔洛维茨和约（1699年），拉科齐战争与萨特马尔和约（1711年），国事诏书（1723年），移民再殖，玛丽亚·特蕾西娅与约瑟夫二世，至1790年议会止。'),
         P(1790, 1848, 'Diet of 1790 and the Reform Era', '1790年议会与改革时代',
           'From the Diet of 1790–1791 (Act X: a free and independent kingdom): the language and national revival, Széchenyi and the reform diets, Hungarian as official language (1844), until the April Laws (1848).',
           '自1790—1791年议会（第十号法律：自由独立之王国）起：语言与民族复兴，塞切尼与改革议会，匈牙利语为官方语言（1844年），至四月法律（1848年）止。'),
         P(1848, 1849, 'Revolution and war of independence', '革命与独立战争',
           'From the April Laws (1848): the Batthyány government, the war with Austria and Kossuth\'s Committee of National Defence, the declaration of independence (April 1849), until Világos (August 1849).',
           '自四月法律（1848年）起：包贾尼政府，对奥战争与科苏特之国防委员会，独立宣言（1849年4月），至维拉戈什投降（1849年8月）止。')],
   src=W + ';' + THU)
rp(AUS, [P(1453, 1526, 'Frederick III and Maximilian I', '腓特烈三世与马克西米利安一世',
           'From the archducal dignity (1453): Ladislaus the Posthumous, the brothers\' war, Matthias Corvinus in Vienna (1485–1490), Maximilian\'s Burgundian and Spanish marriages, until Mohács (1526).',
           '自大公尊位（1453年）起：遗腹子拉迪斯劳斯，兄弟之战，马加什·科尔文据维也纳（1485—1490年），马克西米利安之勃艮第与西班牙联姻，至莫哈奇之战（1526年）止。'),
         P(1526, 1618, 'Habsburg Monarchy to the Bohemian Revolt', '至波希米亚起义之哈布斯堡君主国',
           'From Mohács (1526): Ferdinand I\'s crowns of Bohemia and Hungary, the siege of Vienna (1529), the partition of 1564 and the Protestant estates, until the Defenestration of Prague (1618).',
           '自莫哈奇之战（1526年）起：斐迪南一世取得波希米亚与匈牙利王冠，维也纳之围（1529年），1564年分治与新教等级，至布拉格掷窗事件（1618年）止。'),
         P(1618, 1648, 'Thirty Years\' War', '三十年战争',
           'From the Defenestration of Prague (1618): Ferdinand II, White Mountain, Wallenstein and re-Catholicisation, the Swedish and French wars, until the Peace of Westphalia (1648).',
           '自布拉格掷窗事件（1618年）起：斐迪南二世，白山之战，华伦斯坦与再天主教化，瑞典与法国诸战，至威斯特伐利亚和约（1648年）止。'),
         P(1648, 1699, 'Leopold I and the Great Turkish War', '利奥波德一世与大土耳其战争',
           'From the Peace of Westphalia (1648): the standing army, the siege of Vienna (1683) and the Holy League\'s reconquest of Hungary, until the Treaty of Karlowitz (1699).',
           '自威斯特伐利亚和约（1648年）起：常备军，维也纳之围（1683年）与神圣同盟收复匈牙利，至卡尔洛维茨条约（1699年）止。'),
         P(1699, 1740, 'Monarchy of Joseph I and Charles VI', '约瑟夫一世与查理六世之君主国',
           'From the Treaty of Karlowitz (1699): the War of the Spanish Succession, the Netherlands and the Italian lands (1714), Passarowitz (1718), the Pragmatic Sanction (1713), until Charles VI\'s death (1740).',
           '自卡尔洛维茨条约（1699年）起：西班牙王位继承战争，尼德兰与意大利诸领（1714年），帕萨罗维茨和约（1718年），国事诏书（1713年），至查理六世去世（1740年）止。'),
         P(1740, 1780, 'Reign of Maria Theresa', '玛丽亚·特蕾西娅统治时期',
           'From Maria Theresa\'s accession (1740): the War of the Austrian Succession and the loss of Silesia, Haugwitz\'s reforms and the merger with Bohemia (1749), the Seven Years\' War, Galicia (1772), until her death (1780).',
           '自玛丽亚·特蕾西娅即位（1740年）起：奥地利王位继承战争与失去西里西亚，豪格维茨改革与并合波希米亚（1749年），七年战争，加利西亚（1772年），至其去世（1780年）止。'),
         P(1780, 1804, 'Joseph II and the Revolutionary Wars', '约瑟夫二世与法国革命战争',
           'From Joseph II\'s sole rule (1780): the Edict of Toleration and the serf patents, Leopold II, the wars with revolutionary France, until the Empire of Austria (1804).',
           '自约瑟夫二世独掌政权（1780年）起：宽容敕令与农奴特许令，利奥波德二世，对革命法国之战争，至奥地利帝国成立（1804年）止。'),
         P(1804, 1815, 'Empire of Austria and Napoleon', '奥地利帝国与拿破仑',
           'From the proclamation of the Empire (1804): Austerlitz and Pressburg (1805), the end of the Holy Roman Empire (1806), Wagram (1809), Metternich and the War of Liberation, until the Congress of Vienna (1815).',
           '自帝国宣告成立（1804年）起：奥斯特里茨与普雷斯堡和约（1805年），神圣罗马帝国终结（1806年），瓦格拉姆之战（1809年），梅特涅与解放战争，至维也纳会议（1815年）止。'),
         P(1815, 1848, 'Metternich era', '梅特涅时代',
           'From the Congress of Vienna (1815): the Holy Alliance and the presidency of the German Confederation, the Vormärz police state, the first railways, until the March revolution (1848).',
           '自维也纳会议（1815年）起：神圣同盟与德意志邦联主席，三月前之警察国家，最早之铁路，至三月革命（1848年）止。'),
         P(1848, 1851, 'Revolution and the constitutions', '革命与宪法',
           'From the March revolution (1848): the Kremsier parliament and the end of serfdom, Franz Joseph\'s accession, the March Constitution (1849) and the Hungarian war, until the Sylvester Patent (1851).',
           '自三月革命（1848年）起：克罗梅日什议会与废除农奴制，弗朗茨·约瑟夫即位，三月宪法（1849年）与匈牙利战争，至除夕特许令（1851年）止。'),
         P(1851, 1861, 'Neo-absolutism', '新专制主义',
           'From the Sylvester Patent (31 December 1851): Bach\'s centralised administration, the concordat (1855), Solferino and the loss of Lombardy (1859), until the February Patent (1861).',
           '自除夕特许令（1851年12月31日）起：巴赫之集权行政，政教协定（1855年），索尔费里诺之战与失去伦巴第（1859年），至二月特许令（1861年）止。'),
         P(1861, 1867, 'February Patent to the Compromise', '自二月特许令至折衷方案',
           'From the February Patent (1861): the Reichsrat and its suspension (1865), the war of 1866 and Königgrätz, until the Austro-Hungarian Compromise (1867).',
           '自二月特许令（1861年）起：帝国议会及其中止（1865年），1866年战争与柯尼希格雷茨之战，至奥匈折衷方案（1867年）止。')],
   src=W + ';' + TAU)
rp(OSC, [P(1291, 1353, 'Forest cantons and the first alliances', '森林三州与最初之同盟',
           'From the Federal Charter (1291): Morgarten (1315), the alliances with Lucerne (1332), Zurich, Glarus and Zug, until Bern\'s alliance (1353).',
           '自《联邦宪章》（1291年）起：莫尔加滕之战（1315年），与卢塞恩（1332年）、苏黎世、格拉鲁斯与楚格结盟，至伯尔尼结盟（1353年）止。'),
         P(1353, 1481, 'Eight cantons', '八州时代',
           'From Bern\'s alliance (1353): Sempach (1386), the conquest of Aargau (1415), the Old Zurich War, the Burgundian Wars (1474–1477), until the Covenant of Stans (1481).',
           '自伯尔尼结盟（1353年）起：森帕赫之战（1386年），征服阿尔高（1415年），旧苏黎世战争，勃艮第战争（1474—1477年），至施坦斯协定（1481年）止。'),
         P(1481, 1531, 'Thirteen cantons and the Reformation', '十三州与宗教改革',
           'From the Covenant of Stans (1481): Fribourg and Solothurn, the Swabian War (1499), Basel, Schaffhausen and Appenzell, Marignano (1515), Zwingli, until the Second War of Kappel (1531).',
           '自施坦斯协定（1481年）起：弗里堡与索洛图恩，施瓦本战争（1499年），巴塞尔、沙夫豪森与阿彭策尔，马里尼亚诺之战（1515年），茨温利，至第二次卡佩尔战争（1531年）止。'),
         P(1531, 1648, 'Confessional division', '教派分立',
           'From the Second Peace of Kappel (1531): the Catholic and Reformed blocs, Bern\'s conquest of Vaud (1536), the Golden League (1586), neutrality in the Thirty Years\' War, until the Peace of Westphalia (1648).',
           '自第二次卡佩尔和约（1531年）起：天主教与归正宗两大集团，伯尔尼征服沃州（1536年），黄金同盟（1586年），三十年战争中之中立，至威斯特伐利亚和约（1648年）止。'),
         P(1648, 1712, 'Peasants\' War and the Villmergen wars', '农民战争与菲尔梅根战争',
           'From the Peace of Westphalia (1648): the Peasants\' War (1653), the First War of Villmergen (1656), the Defensionale, until the Toggenburg War (1712).',
           '自威斯特伐利亚和约（1648年）起：农民战争（1653年），第一次菲尔梅根战争（1656年），联防条例，至托根堡战争（1712年）止。'),
         P(1712, 1798, 'Ancien Régime after Villmergen', '菲尔梅根战后之旧制度',
           'From the Peace of Aarau (1712): Protestant predominance in the common lands, patrician rule and the Enlightenment, until the French invasion (1798).',
           '自阿劳和约（1712年）起：新教在共管属地居优势，贵族统治与启蒙运动，至法国入侵（1798年）止。')],
   src=W + ';' + WSCH)
rp(SC2, [P(1803, 1813, 'Act of Mediation', '调停法时期',
           'From the Act of Mediation (1803): the nineteen cantons, the Landammann der Schweiz, the French alliance and troop levies, until the Diet repealed the Act (29 December 1813).',
           '自《调停法》（1803年）起：十九州，瑞士首席行政长官，对法同盟与兵员征集，至联邦议会废除该法（1813年12月29日）止。'),
         P(1813, 1830, 'Restoration', '复辟时期',
           'From the repeal of the Act (1813): the Long Diet, the Federal Treaty of 22 cantons (1815), neutrality recognised at Vienna, the patrician restoration, until the July Revolution (1830).',
           '自废除《调停法》（1813年）起：长议会，22州《联邦条约》（1815年），维也纳会议承认中立，贵族复辟，至七月革命（1830年）止。'),
         P(1830, 1848, 'Regeneration and the Sonderbund', '再生时期与分离联盟',
           'From the Regeneration (1830–1831): liberal cantonal constitutions, the partition of Basel (1833), the Sonderbund (1845) and its war (1847), until the Federal Constitution (1848).',
           '自再生运动（1830—1831年）起：自由派州宪法，巴塞尔分治（1833年），分离联盟（1845年）及其战争（1847年），至联邦宪法（1848年）止。')],
   src=W + ';' + WSCH)
rp(SWI, [P(1848, 1874, 'Founding of the federal state', '联邦国家之奠基',
           'From the Federal Constitution (1848): the Federal Council, Bern as federal city, the franc (1850), the railways and the Federal Polytechnic (1855), until the revised constitution (1874).',
           '自联邦宪法（1848年）起：联邦委员会，伯尔尼为联邦城市，法郎（1850年），铁路与联邦理工学院（1855年），至修订宪法（1874年）止。'),
         P(1874, 1914, 'Constitution of 1874 and industrialisation', '1874年宪法与工业化',
           'From the revised constitution (1874): the optional referendum, the Gotthard railway (1882), the popular initiative (1891) and the first Catholic Conservative federal councillor, until the First World War (1914).',
           '自修订宪法（1874年）起：任择性公投，圣哥达铁路（1882年），人民创制权（1891年）与首位天主教保守派联邦委员，至第一次世界大战（1914年）止。'),
         P(1914, 1945, 'World wars and the interwar years', '两次世界大战及其间',
           'From the mobilisation of 1914: armed neutrality, the general strike (1918), proportional representation (1919), the League of Nations at Geneva, the Second World War, until 1945.',
           '自1914年动员起：武装中立，总罢工（1918年），比例代表制（1919年），国际联盟设于日内瓦，第二次世界大战，至1945年止。'),
         P(1945, 2000, 'Postwar prosperity and the magic formula', '战后繁荣与“神奇公式”',
           'From the end of the war (1945): the old-age pension (1948), the magic formula (1959), women\'s suffrage (1971), the canton of Jura (1979), the EEA rejection (1992), until the new constitution (2000).',
           '自战争结束（1945年）起：养老保险（1948年），“神奇公式”（1959年），妇女选举权（1971年），汝拉州（1979年），拒绝欧洲经济区（1992年），至新宪法（2000年）止。'),
         P(2000, '', 'Constitution of 1999', '1999年宪法时期',
           'From the new Federal Constitution (in force 1 January 2000): UN membership (2002), the bilateral agreements with the European Union and Schengen (2008).',
           '自新联邦宪法（2000年1月1日生效）起：加入联合国（2002年），与欧盟之双边协定及申根（2008年）。')],
   src=W + ';' + WSCH)

# ------------------------------------------------------------------ 4. RULERS (every legacy row checked; enwiki lists with an independent list)
ALL_LEG = [HUN, AUS, SC2, SWI]
USED = set()
LEG_RIDS = {r['ruler_id'] for pid in ALL_LEG for r in d.rulers(pid)}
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
MON, REG, HOG, HOS, RIV = 'monarch', 'regent', 'head_of_government', 'head_of_state', 'rival_claimant'
def RUN(pid, rows, src, lst):
    for x in rows:
        rid, en, zh, s, e, ti, ro, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        src_ = kw.pop('src', src)
        R(pid, rid, en, zh, s, e, ti, ro, cert=cert, x_en=xe, x_zh=xz, src=src_, lst=lst, alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
C_ = {'sp': 'circa'}
CC_ = {'sp': 'circa', 'ep': 'circa'}

LHU = ('enwiki "List of Hungarian monarchs"', '英文维基“匈牙利君主列表”')
RUN(HUN, [
    ('R006674', 'Árpád', None, 895, 907, GP, MON, 'probable', 'c. 895 – c. 907, leader of the conquest', '约895—约907年，征服之领袖', CC_),
    ('R006675', 'Zoltán', None, 907, 947, GP, MON, 'disputed', 'c. 907 – c. 947; the order of the 10th-century grand princes rests on later chronicles', '约907—约947年；10世纪诸大公之次序据后世编年史', CC_),
    ('R006676', 'Fajsz', None, 947, 955, GP, MON, 'disputed', 'c. 947 – 955', '约947—955年', C_),
    ('R006677', 'Taksony', None, 955, 972, GP, MON, 'probable', 'c. 955 – c. 972', '约955—约972年', CC_),
    ('R006678', 'Géza', None, 972, 997, GP, MON, 'probable', 'c. 972 – 997; baptised, invited missionaries', '约972—997年；受洗，延请传教士', C_),
    ('R006679', 'Stephen', None, 997, 1000, GP, MON, 'probable', 'grand prince 997 – 25 December 1000, then king', '997年—1000年12月25日为大公，其后为国王'),
    ('R007493', 'Stephen I', None, 1000, 1038, KING, MON, 'probable', 'crowned 25 December 1000, d. 15 August 1038', '1000年12月25日加冕，1038年8月15日卒', 'Saint Stephen', '圣伊什特万'),
    ('R007494', 'Peter', None, 1038, 1041, KING, MON, 'probable', 'first reign, 15 August 1038 – September 1041', '第一次在位，1038年8月15日—1041年9月', 'Peter Orseolo', '奥尔塞奥洛·彼得'),
    ('R007495', 'Samuel Aba', None, 1041, 1044, KING, MON, 'probable', 'September 1041 – 5 July 1044 (Ménfő)', '1041年9月—1044年7月5日（门弗之战）'),
    ('R007496', 'Peter', None, 1044, 1046, KING, MON, 'probable', 'second reign, 5 July 1044 – 1046, restored by Henry III', '第二次在位，1044年7月5日—1046年，由亨利三世复立', 'Peter Orseolo', '奥尔塞奥洛·彼得'),
    ('R007497', 'Andrew I', None, 1046, 1060, KING, MON, 'probable', 'September 1046 – December 1060', '1046年9月—1060年12月'),
    ('R007498', 'Béla I', None, 1060, 1063, KING, MON, 'probable', '6 December 1060 – 11 September 1063', '1060年12月6日—1063年9月11日'),
    ('R007499', 'Solomon', None, 1063, 1074, KING, MON, 'probable', '11 September 1063 – 14 March 1074 (Mogyoród)', '1063年9月11日—1074年3月14日（莫焦罗德之战）'),
    ('R007500', 'Géza I', None, 1074, 1077, KING, MON, 'probable', '14 March 1074 – 25 April 1077', '1074年3月14日—1077年4月25日'),
    ('R007501', 'Ladislaus I', None, 1077, 1095, KING, MON, 'probable', '25 April 1077 – 29 July 1095; King of Croatia from 1091', '1077年4月25日—1095年7月29日；1091年起兼克罗地亚国王', 'Saint Ladislaus', '圣拉斯洛'),
    ('R007502', 'Coloman', None, 1095, 1116, KING, MON, 'probable', '29 July 1095 – 3 February 1116; crowned King of Croatia 1102', '1095年7月29日—1116年2月3日；1102年加冕为克罗地亚国王', 'Coloman the Learned', '博学者科洛曼'),
    ('R007503', 'Stephen II', None, 1116, 1131, KING, MON, 'probable', '3 February 1116 – 1 March 1131', '1116年2月3日—1131年3月1日'),
    ('R007504', 'Béla II', None, 1131, 1141, KING, MON, 'probable', '1 March 1131 – 13 February 1141', '1131年3月1日—1141年2月13日', 'Béla the Blind', '盲者贝拉'),
    ('R007505', 'Géza II', None, 1141, 1162, KING, MON, 'probable', '13 February 1141 – 31 May 1162', '1141年2月13日—1162年5月31日'),
    ('R007507', 'Stephen III', None, 1162, 1172, KING, MON, 'probable', '31 May 1162 – 4 March 1172, displaced by the anti-kings 1162–1165', '1162年5月31日—1172年3月4日，1162—1165年为对立国王所逐'),
    ('R007506', 'Ladislaus II', None, 1162, 1163, KING, RIV, 'probable', 'anti-king with Byzantine support, 31 July 1162 – 14 January 1163 (the legacy row had role monarch)', '拜占庭支持之对立国王，1162年7月31日—1163年1月14日（旧数据作君主）'),
    ('R007508', 'Stephen IV', None, 1163, 1165, KING, RIV, 'probable', 'anti-king, 27 January 1163 – 11 April 1165 (the legacy row had role monarch)', '对立国王，1163年1月27日—1165年4月11日（旧数据作君主）'),
    ('R007509', 'Béla III', None, 1172, 1196, KING, MON, 'probable', '4 March 1172 – 23 April 1196', '1172年3月4日—1196年4月23日'),
    ('R007510', 'Emeric', None, 1196, 1204, KING, MON, 'probable', '23 April 1196 – 30 November 1204', '1196年4月23日—1204年11月30日'),
    ('R007511', 'Ladislaus III', None, 1204, 1205, KING, MON, 'probable', '30 November 1204 – 7 May 1205, a child', '1204年11月30日—1205年5月7日，幼主'),
    ('R007512', 'Andrew II', None, 1205, 1235, KING, MON, 'probable', '7 May 1205 – 21 September 1235; issued the Golden Bull (1222)', '1205年5月7日—1235年9月21日；颁布金玺诏书（1222年）'),
    ('R007513', 'Béla IV', None, 1235, 1270, KING, MON, 'probable', '21 September 1235 – 3 May 1270', '1235年9月21日—1270年5月3日'),
    ('R007514', 'Stephen V', None, 1270, 1272, KING, MON, 'probable', '3 May 1270 – 6 August 1272', '1270年5月3日—1272年8月6日'),
    ('R007515', 'Ladislaus IV', None, 1272, 1290, KING, MON, 'probable', '6 August 1272 – 10 July 1290', '1272年8月6日—1290年7月10日', 'Ladislaus the Cuman', '库曼人拉斯洛'),
    ('R007516', 'Andrew III', None, 1290, 1301, KING, MON, 'probable', '10 July 1290 – 14 January 1301, the last Árpád', '1290年7月10日—1301年1月14日，末代阿尔帕德'),
    ('R007517', 'Wenceslaus', '瓦茨拉夫', 1301, 1305, KING, MON, 'probable', '27 August 1301 – 9 October 1305 (Wenceslaus III of Bohemia); crowned as Ladislaus', '1301年8月27日—1305年10月9日（即波希米亚之瓦茨拉夫三世）；以拉斯洛之名加冕', 'Wenceslaus III', '瓦茨拉夫三世'),
    ('R007518', 'Otto', None, 1305, 1307, KING, MON, 'probable', '9 October 1305 – 1307 (Otto III of Bavaria; crowned as Béla V)', '1305年10月9日—1307年（即巴伐利亚之奥托三世；以贝拉五世之名加冕）', 'Béla V', '贝拉五世'),
    ('R007519', 'Charles I', None, 1308, 1342, KING, MON, 'probable', 'elected 17 November 1308 (a claimant from 1301), d. 16 July 1342', '1308年11月17日当选（1301年起为王位争夺者），1342年7月16日卒', 'Charles Robert', '查理·罗伯特'),
    ('R007520', 'Louis I', None, 1342, 1382, KING, MON, 'probable', '16 July 1342 – 10 September 1382; King of Poland from 1370', '1342年7月16日—1382年9月10日；1370年起兼波兰国王', 'Louis the Great', '路易大王'),
    ('R007521', 'Mary', None, 1382, 1385, QUEEN, MON, 'probable', 'first reign, 10 September 1382 – December 1385', '第一次在位，1382年9月10日—1385年12月'),
    ('R007522', 'Charles II', None, 1385, 1386, KING, MON, 'probable', '31 December 1385 – 24 February 1386 (Charles III of Naples)', '1385年12月31日—1386年2月24日（即那不勒斯之查理三世）', 'Charles the Small', '矮子查理'),
    ('R007523', 'Mary', None, 1386, 1395, QUEEN, MON, 'probable', 'second reign, 24 February 1386 – 17 May 1395, with Sigismund from 1387', '第二次在位，1386年2月24日—1395年5月17日，1387年起与西吉斯蒙德共治'),
    ('R007524', 'Sigismund', None, 1387, 1437, KING, MON, 'probable', 'crowned 31 March 1387, d. 9 December 1437; Holy Roman Emperor and King of Bohemia', '1387年3月31日加冕，1437年12月9日卒；兼神圣罗马皇帝与波希米亚国王'),
    ('', 'Ladislaus of Naples', '那不勒斯的拉迪斯劳斯', 1403, 1403, KING, RIV, 'probable', 'anti-king crowned at Zadar (5 August 1403) by the rebel barons, 13 July – 7 November 1403', '叛乱男爵于扎达尔为其加冕之对立国王（1403年8月5日），1403年7月13日—11月7日'),
    ('R007525', 'Albert', None, 1437, 1439, KING, MON, 'probable', '18 December 1437 – 27 October 1439 (Albert V of Austria)', '1437年12月18日—1439年10月27日（即奥地利之阿尔布雷希特五世）'),
    ('R007526', 'Vladislaus I', None, 1440, 1444, KING, MON, 'probable', '17 July 1440 – 10 November 1444 (Władysław III of Poland), elected against the infant Ladislaus V; killed at Varna', '1440年7月17日—1444年11月10日（即波兰之瓦迪斯瓦夫三世），当选以对抗幼主拉斯洛五世；战死于瓦尔纳'),
    ('R007527', 'Ladislaus V', None, 1440, 1457, KING, MON, 'probable', 'crowned as an infant 15 May 1440, d. 23 November 1457; recognised generally from 1445', '1440年5月15日幼年加冕，1457年11月23日卒；1445年起普遍承认', 'Ladislaus the Posthumous', '遗腹子拉斯洛'),
    ('', 'John Hunyadi', '匈雅提·亚诺什', 1446, 1453, REGT, REG, 'probable', 'regent-governor (kormányzó) for Ladislaus V elected by the diet, 6 June 1446 – 1453', '议会选出之拉斯洛五世摄政总督，1446年6月6日—1453年'),
    ('R007528', 'Matthias Corvinus', None, 1458, 1490, KING, MON, 'probable', 'elected 24 January 1458, d. 6 April 1490', '1458年1月24日当选，1490年4月6日卒', 'Matthias I', '马加什一世'),
    ('R007529', 'Vladislaus II', None, 1490, 1516, KING, MON, 'probable', '15 July 1490 – 13 March 1516; also King of Bohemia', '1490年7月15日—1516年3月13日；兼波希米亚国王'),
    ('R007530', 'Louis II', None, 1516, 1526, KING, MON, 'probable', '13 March 1516 – 29 August 1526, killed at Mohács', '1516年3月13日—1526年8月29日，战死于莫哈奇'),
    ('R023978', 'John Zápolya', None, 1526, 1540, KING, RIV, 'probable', 'John I, elected and crowned with the Holy Crown 11 November 1526, d. 22 July 1540; king of the eastern kingdom against Ferdinand I (C072, part of this polity)', '约翰一世，1526年11月11日当选并以圣冠加冕，1540年7月22日卒；与斐迪南一世对立之东部王国国王（C072，本政权之一部分）', 'John I', '亚诺什一世'),
    ('R023962', 'Ferdinand I', None, 1526, 1564, KING, MON, 'probable', 'elected 17 December 1526, d. 25 July 1564', '1526年12月17日当选，1564年7月25日卒'),
    ('R023979', 'John Sigismund Zápolya', None, 1540, 1551, KING, RIV, 'probable', 'John II, first reign 13 September 1540 – 19 July 1551 (never crowned); the legacy row ran to 1570', '约翰二世，第一次在位1540年9月13日—1551年7月19日（未加冕）；旧数据作至1570年', 'John II', '亚诺什二世'),
    ('', 'John Sigismund Zápolya', '扎波利亚·亚诺什·西吉斯蒙德', 1556, 1570, KING, RIV, 'probable', 'John II, second reign 25 November 1556 – 1570; renounced the royal title at Speyer (1570)', '约翰二世，第二次在位1556年11月25日—1570年；依施派尔条约放弃王号（1570年）', 'John II', '亚诺什二世'),
    ('R023963', 'Maximilian', None, 1564, 1576, KING, MON, 'probable', '26 July 1564 – 12 October 1576 (Emperor Maximilian II)', '1564年7月26日—1576年10月12日（即皇帝马克西米利安二世）'),
    ('R023964', 'Rudolf', None, 1576, 1608, KING, MON, 'probable', '12 October 1576 – 26 June 1608, ceded Hungary to Matthias (Lieben)', '1576年10月12日—1608年6月26日，依利本条约将匈牙利让予马提亚斯'),
    ('R023965', 'Matthias II', None, 1608, 1619, KING, MON, 'probable', '26 June 1608 – 20 March 1619', '1608年6月26日—1619年3月20日'),
    ('R023966', 'Ferdinand II', None, 1619, 1637, KING, MON, 'probable', '20 March 1619 – 15 February 1637', '1619年3月20日—1637年2月15日'),
    ('', 'Gabriel Bethlen', '拜特伦·加博尔', 1620, 1621, KING, RIV, 'probable', 'Prince of Transylvania, elected king by the diet of Besztercebánya (25 August 1620), renounced at Nikolsburg (31 December 1621); never crowned', '特兰西瓦尼亚亲王，由班斯卡-比斯特里察议会选为国王（1620年8月25日），依尼科尔斯堡和约放弃（1621年12月31日）；未加冕'),
    ('R023967', 'Ferdinand III', None, 1637, 1657, KING, MON, 'probable', '15 February 1637 – 2 April 1657', '1637年2月15日—1657年4月2日'),
    ('R023968', 'Leopold I', None, 1657, 1705, KING, MON, 'probable', '2 April 1657 – 5 May 1705', '1657年4月2日—1705年5月5日'),
    ('R023969', 'Joseph I', None, 1705, 1711, KING, MON, 'probable', '5 May 1705 – 17 April 1711; dethroned by the Confederated Estates at Ónod (1707)', '1705年5月5日—1711年4月17日；奥诺德议会联合等级宣布废黜（1707年）'),
    ('R023970', 'Charles III', None, 1711, 1740, KING, MON, 'probable', '17 April 1711 – 20 October 1740 (Emperor Charles VI)', '1711年4月17日—1740年10月20日（即皇帝查理六世）'),
    ('R023975', 'Maria Theresa', None, 1740, 1780, QUEEN, MON, 'probable', '20 October 1740 – 29 November 1780, crowned "king" 25 June 1741', '1740年10月20日—1780年11月29日，1741年6月25日以“国王”加冕'),
    ('R023971', 'Joseph II', None, 1780, 1790, KING, MON, 'probable', '29 November 1780 – 20 February 1790, never crowned ("the hatted king")', '1780年11月29日—1790年2月20日，未加冕（“戴帽国王”）'),
    ('R023972', 'Leopold II', None, 1790, 1792, KING, MON, 'probable', '20 February 1790 – 1 March 1792', '1790年2月20日—1792年3月1日'),
    ('R023973', 'Francis I', None, 1792, 1835, KING, MON, 'probable', '1 March 1792 – 2 March 1835 (Emperor Francis)', '1792年3月1日—1835年3月2日（即皇帝弗朗茨）'),
    ('R023974', 'Ferdinand V', None, 1835, 1848, KING, MON, 'probable', '2 March 1835 – 2 December 1848, abdicated', '1835年3月2日—1848年12月2日，退位'),
    ('R023976', 'Francis Joseph I', None, 1848, 1849, KING, MON, 'probable', 'from 2 December 1848 by Austrian law; the diet refused to recognise him and dethroned the house (14 April 1849); crowned only in 1867', '依奥地利法律自1848年12月2日起；议会拒绝承认，并废黜王室（1849年4月14日）；至1867年方加冕'),
    ('R023977', 'Lajos Kossuth', None, 1849, 1849, GOVP, HOS, 'probable', 'Governor-President elected by the diet, 14 April – 11 August 1849', '议会选出之执政总督，1849年4月14日—8月11日'),
    ('', 'Lajos Batthyány', '包贾尼·拉约什', 1848, 1848, PM, HOG, 'probable', 'first prime minister under the April Laws, 17 March – 2 October 1848', '依四月法律之首任总理，1848年3月17日—10月2日'),
    ('', 'Lajos Kossuth', '科苏特·拉约什', 1848, 1849, PNDC, HOG, 'probable', 'President of the Committee of National Defence, 2 October 1848 – 2 May 1849; Récsey\'s royal appointment (3–7 October 1848) left out', '国防委员会主席，1848年10月2日—1849年5月2日；王室任命之雷切伊（1848年10月3—7日）不列'),
    ('', 'Bertalan Szemere', '塞迈雷·拜尔陶隆', 1849, 1849, PM, HOG, 'probable', '2 May – 11 August 1849; Görgei\'s dictatorship (11–13 August) left out', '1849年5月2日—8月11日；戈尔盖之独裁（8月11—13日）不列')],
    W + ';' + THU, LHU)

LAU = ('enwiki "List of rulers of Austria" and "List of minister-presidents of Austria"', '英文维基“奥地利统治者列表”与“奥地利首相列表”')
RUN(AUS, [
    ('R023932', 'Ladislaus the Posthumous', None, 1453, 1457, ARCH, MON, 'probable', 'Duke of Austria from birth (1440) under Frederick\'s guardianship to 1452; to 1457 here from the archducal dignity; also king of Bohemia and Hungary', '自出生（1440年）为奥地利公爵，至1452年由腓特烈监护；本库自大公尊位起至1457年；兼波希米亚与匈牙利国王'),
    ('R014377', 'Frederick V', None, 1457, 1493, ARCH, MON, 'probable', 'Emperor Frederick III; archduke in Inner Austria from 1453, in Austria from 1457 (shared with Albert VI to 1463), d. 19 August 1493', '即皇帝腓特烈三世；1453年起为内奥地利大公，1457年起统治奥地利（至1463年与阿尔布雷希特六世分治），1493年8月19日卒'),
    ('', 'Albert VI', '阿尔布雷希特六世', 1457, 1463, ARCH, MON, 'probable', 'shared the inheritance of Ladislaus with his brother: Upper Austria from 1458, Vienna and Lower Austria from 1462, d. 2 December 1463', '与其兄分得拉迪斯劳斯之遗产：1458年起领上奥地利，1462年起领维也纳与下奥地利，1463年12月2日卒', 'Albert the Prodigal', '挥霍者阿尔布雷希特'),
    ('', 'Matthias Corvinus', '马加什·科尔文', 1485, 1490, 'title.king', RIV, 'probable', 'King of Hungary; took Vienna (1 June 1485) and held Lower Austria and Styria claiming the archducal title, d. 6 April 1490', '匈牙利国王；攻取维也纳（1485年6月1日），据有下奥地利与施泰尔马克并自称大公，1490年4月6日卒'),
    ('R014378', 'Maximilian I', None, 1493, 1519, ARCH, MON, 'probable', '19 August 1493 – 12 January 1519; Holy Roman Emperor', '1493年8月19日—1519年1月12日；神圣罗马皇帝'),
    ('R014379', 'Charles I', None, 1519, 1521, ARCH, MON, 'probable', '12 January 1519 – 21 April 1521 (Emperor Charles V), ceded the Austrian lands to Ferdinand (Worms, Brussels 1522)', '1519年1月12日—1521年4月21日（即皇帝查理五世），将奥地利诸领让予斐迪南（沃尔姆斯、1522年布鲁塞尔）', 'Charles V', '查理五世'),
    ('R014380', 'Ferdinand I', None, 1521, 1564, ARCH, MON, 'probable', '21 April 1521 – 25 July 1564; king of Bohemia and Hungary from 1526, emperor from 1556', '1521年4月21日—1564年7月25日；1526年起兼波希米亚与匈牙利国王，1556年起为皇帝'),
    ('R014381', 'Maximilian II', None, 1564, 1576, ARCH, MON, 'probable', '25 July 1564 – 12 October 1576, archduke in Upper and Lower Austria (the partition of 1564)', '1564年7月25日—1576年10月12日，为上、下奥地利大公（1564年分治）'),
    ('R014382', 'Rudolf II', None, 1576, 1608, ARCH, MON, 'probable', '12 October 1576 – 1608, ceded Austria, Hungary and Moravia to Matthias (Treaty of Lieben, June 1608; the legacy row had 1612, his death)', '1576年10月12日—1608年，依利本条约（1608年6月）将奥地利、匈牙利与摩拉维亚让予马提亚斯（旧数据作1612年，即其卒年）'),
    ('R014383', 'Matthias', None, 1608, 1619, ARCH, MON, 'probable', '1608 – 20 March 1619 (the legacy row had 1612); emperor from 1612', '1608年—1619年3月20日（旧数据作1612年）；1612年起为皇帝'),
    ('R014384', 'Ferdinand II', None, 1619, 1637, ARCH, MON, 'probable', '20 March 1619 – 15 February 1637', '1619年3月20日—1637年2月15日'),
    ('R014385', 'Ferdinand III', None, 1637, 1657, ARCH, MON, 'probable', '15 February 1637 – 2 April 1657', '1637年2月15日—1657年4月2日'),
    ('R014386', 'Leopold I', None, 1657, 1705, ARCH, MON, 'probable', '2 April 1657 – 5 May 1705', '1657年4月2日—1705年5月5日'),
    ('R014387', 'Joseph I', None, 1705, 1711, ARCH, MON, 'probable', '5 May 1705 – 17 April 1711', '1705年5月5日—1711年4月17日'),
    ('R014388', 'Charles VI', None, 1711, 1740, ARCH, MON, 'probable', '17 April 1711 – 20 October 1740 (as archduke Charles III)', '1711年4月17日—1740年10月20日（作为大公为查理三世）'),
    ('R014389', 'Maria Theresa', None, 1740, 1780, ARCHF, MON, 'probable', '20 October 1740 – 29 November 1780', '1740年10月20日—1780年11月29日'),
    ('', 'Francis I Stephen', '弗朗茨一世·斯特凡', 1740, 1765, ARCH, MON, 'probable', 'co-regent of the Austrian lands with Maria Theresa from 21 November 1740, emperor from 1745, d. 18 August 1765', '自1740年11月21日起与玛丽亚·特蕾西娅共治奥地利诸领，1745年起为皇帝，1765年8月18日卒'),
    ('', 'Joseph II', '约瑟夫二世', 1765, 1780, ARCH, MON, 'probable', 'co-regent with his mother from 1765 (emperor from 1765)', '1765年起与其母共治（1765年起为皇帝）'),
    ('R014390', 'Joseph II', None, 1780, 1790, ARCH, MON, 'probable', 'sole ruler 29 November 1780 – 20 February 1790', '1780年11月29日—1790年2月20日独自统治'),
    ('R014391', 'Leopold II', None, 1790, 1792, ARCH, MON, 'probable', '20 February 1790 – 1 March 1792', '1790年2月20日—1792年3月1日'),
    ('R014392', 'Francis II', None, 1792, 1804, ARCH, MON, 'probable', '1 March 1792 – 11 August 1804 as archduke; Holy Roman Emperor 1792–1806', '1792年3月1日—1804年8月11日为大公；1792—1806年为神圣罗马皇帝', 'Francis I', '弗朗茨一世'),
    ('R016775', 'Francis I', None, 1804, 1835, EMP, MON, 'probable', 'Emperor of Austria 11 August 1804 – 2 March 1835', '1804年8月11日—1835年3月2日为奥地利皇帝', 'Francis II', '弗朗茨二世'),
    ('R016776', 'Ferdinand I', None, 1835, 1848, EMP, MON, 'probable', '2 March 1835 – 2 December 1848 (abdicated); the Secret State Conference governed for him', '1835年3月2日—1848年12月2日（退位）；由秘密国务会议代为施政', 'Ferdinand the Benevolent', '仁慈者斐迪南'),
    ('R016777', 'Franz Joseph I', None, 1848, 1867, EMP, MON, 'probable', 'from 2 December 1848 (to 1916; to 1867 here, the end of the polity)', '1848年12月2日起（至1916年；本库止于1867年政权终止）'),
    ('', 'Franz Anton von Kolowrat-Liebsteinsky', '弗朗茨·安东·冯·科洛弗拉特-利布施泰因斯基', 1848, 1848, MP, HOG, 'probable', 'first minister-president, 20 March – 19 April 1848; Metternich\'s state chancellorship before was a foreign-affairs office (left out)', '首任首相，1848年3月20日—4月19日；此前梅特涅之国务首相为外交职务（不列）'),
    ('', 'Karl Ludwig von Ficquelmont', '卡尔·路德维希·冯·菲克尔蒙', 1848, 1848, MP, HOG, 'probable', '19 April – 4 May 1848', '1848年4月19日—5月4日'),
    ('', 'Franz von Pillersdorf', '弗朗茨·冯·皮勒斯多夫', 1848, 1848, MP, HOG, 'probable', '4 May – 8 July 1848', '1848年5月4日—7月8日'),
    ('', 'Anton von Doblhoff-Dier', '安东·冯·多布尔霍夫-迪尔', 1848, 1848, MP, HOG, 'probable', '8 – 18 July 1848, a caretaker ministry (listed by enwiki as a term)', '1848年7月8—18日，看守内阁（英文维基列为一任）'),
    ('', 'Johann von Wessenberg-Ampringen', '约翰·冯·韦森贝格-安普林根', 1848, 1848, MP, HOG, 'probable', '18 July – 21 November 1848', '1848年7月18日—11月21日'),
    ('', 'Felix of Schwarzenberg', '费利克斯·楚·施瓦岑贝格', 1848, 1852, MP, HOG, 'probable', '21 November 1848 – his death on 5 April 1852', '1848年11月21日—1852年4月5日去世', {'src': W + ';' + CAMB}),
    ('', 'Karl Ferdinand von Buol', '卡尔·斐迪南·冯·布奥尔', 1852, 1859, CMC, HOG, 'probable', 'chaired the ministers\' conference, 11 April 1852 – 21 August 1859 (informal; no minister-president was appointed)', '主持大臣会议，1852年4月11日—1859年8月21日（非正式；未任命首相）'),
    ('', 'Johann Bernhard von Rechberg', '约翰·伯恩哈德·冯·雷希贝格', 1859, 1861, CMC, HOG, 'probable', '21 August 1859 – 4 February 1861', '1859年8月21日—1861年2月4日'),
    ('', 'Archduke Rainer Ferdinand', '赖纳·斐迪南大公', 1861, 1865, CMC, HOG, 'probable', '4 February 1861 – 26 June 1865', '1861年2月4日—1865年6月26日'),
    ('', 'Alexander von Mensdorff-Pouilly', '亚历山大·冯·门斯多夫-普伊', 1865, 1865, CMC, HOG, 'probable', '26 June – 27 July 1865', '1865年6月26日—7月27日'),
    ('', 'Richard Belcredi', '里夏德·贝尔克雷迪', 1865, 1867, CMC, HOG, 'probable', '27 July 1865 – 7 February 1867; suspended the February Patent', '1865年7月27日—1867年2月7日；中止二月特许令'),
    ('', 'Friedrich Ferdinand von Beust', '弗里德里希·斐迪南·冯·博伊斯特', 1867, 1867, CMC, HOG, 'probable', 'from 7 February 1867, negotiated the Compromise (to 30 December 1867; to 1867 here)', '1867年2月7日起，谈判折衷方案（至1867年12月30日；本库止于1867年）')],
    W + ';' + TAU, LAU)

LSC = ('enwiki "Landammann of Switzerland"', '英文维基“瑞士首席行政长官”')
for rid, s, canton_en, canton_zh, extra_en, extra_zh in [
        ('R023999', 1803, 'Fribourg', '弗里堡', 'from 10 March 1803', '1803年3月10日起'), ('R024000', 1804, 'Bern', '伯尔尼', '', ''),
        ('R024001', 1805, 'Solothurn', '索洛图恩', '', ''), ('R024002', 1806, 'Basel', '巴塞尔', '', ''), ('R024003', 1807, 'Zurich', '苏黎世', '', ''),
        ('R024004', 1808, 'Lucerne', '卢塞恩', '', ''), ('R024005', 1809, 'Fribourg', '弗里堡', '', ''), ('R024006', 1810, 'Bern', '伯尔尼', '', ''),
        ('R024007', 1811, 'Solothurn', '索洛图恩', '', ''), ('R024008', 1812, 'Basel', '巴塞尔', '', ''),
        ('R024009', 1813, 'Zurich', '苏黎世', 'to the repeal of the Act (29 December 1813); then president of the Diet', '至废除《调停法》（1813年12月29日）；其后为联邦议会主席')]:
    x = row(rid)
    R(SC2, rid, None, None, s, s, LAND, HOS, x_en=f'chief magistrate of the directorial canton ({canton_en}) for the year' + (f'; {extra_en}' if extra_en else ''),
      x_zh=f'当年主持州（{canton_zh}）之首席行政长官' + (f'；{extra_zh}' if extra_zh else ''), src=W + ';' + WSCH, lst=('WorldStatesmen', 'WorldStatesmen'))

LSW = ('enwiki "List of presidents of the Swiss Confederation"', '英文维基“瑞士联邦主席列表”')
FIX = {'R018482': ('Willi Ritschard', 'spelling corrected (the legacy row had Willy)', '更正拼写（旧数据作Willy）')}
for x in sorted(d.rulers(SWI), key=lambda r: (int(r['start']), r['ruler_id'])):
    rid = x['ruler_id']
    en, ex_en, ex_zh = FIX.get(rid, (x['name_en'], '', ''))
    yr_en = f'1 January – 31 December {x["start"]}' if x['start'] == x['end'] else (f'{x["start"]}–{x["end"]}' if x['end'] else f'from 1 January {x["start"]}')
    yr_zh = f'{x["start"]}年1月1日—12月31日' if x['start'] == x['end'] else (f'{x["start"]}—{x["end"]}年' if x['end'] else f'{x["start"]}年1月1日起')
    if rid == 'R018353':
        yr_en, yr_zh = '21 November 1848 – 31 December 1849, the first president', '1848年11月21日—1849年12月31日，首任主席'
    R(SWI, rid, en, x['name_zh'], x['start'], x['end'], PRES, HOS, x_en=yr_en + (f'; {ex_en}' if ex_en else ''), x_zh=yr_zh + (f'；{ex_zh}' if ex_zh else ''),
      src=W + ';' + WSCH + (';' + PARL if int(x['start']) >= 2000 else ''), lst=LSW)
DUBS_ZH = next(r['name_zh'] for r in d.rulers(SWI) if r['name_en'] == 'Jakob Dubs')
R(SWI, '', 'Jakob Dubs', DUBS_ZH, 1867, 1867, PRES, HOS, x_en='acting president for the last two months of 1867 after Fornerod resigned (31 October 1867; WorldStatesmen)',
  x_zh='福尔内罗德辞职（1867年10月31日）后于1867年最后两个月代理主席（WorldStatesmen）', src=W + ';' + WSCH, lst=('WorldStatesmen', 'WorldStatesmen'), acting='true')

R(RAK, '', 'Francis II Rákóczi', '拉科齐·费伦茨二世', 1705, 1711, RP_, MON, x_en='elected ruling prince at Szécsény (20 September 1705); left for Poland 21 February 1711; also elected Prince of Transylvania (1704)',
  x_zh='于塞切尼当选执政亲王（1705年9月20日）；1711年2月21日赴波兰；亦当选特兰西瓦尼亚亲王（1704年）', src=W + ';' + HNM + ';' + EBR, lst=('enwiki "Francis II Rákóczi"', '英文维基“拉科齐·费伦茨二世”'))
LEFT = LEG_RIDS - USED
assert not LEFT, sorted(LEFT)

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
ALL = [HUN, AUS, OSC, SC2, SWI, GEN, LEA, VAL, RAK]
for pid in [HUN, AUS, OSC, SC2, SWI]:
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
CATH, PROT, OFF, GT, REL, LANG, ETH, CAP = 'rel.catholicism', 'rel.protestantism', 'official', 'government_type', 'religion', 'language', 'ethnic_group', 'capital'
# Hungary
A(HUN, GT, 'gov.confed.tribal', '', N_, 1000, F, 'Grand princes of the Árpád house over a federation of seven Magyar tribes', '阿尔帕德家族大公统率之马扎尔七部落联盟')
A(HUN, GT, 'gov.mon', '', 1000, 1301, F, 'Christian kingdom of the Árpáds with royal counties; the Golden Bull (1222) and the diet from the 1290s', '阿尔帕德家族之基督教王国，设王室州；金玺诏书（1222年）与1290年代起之议会')
A(HUN, GT, 'gov.mon.elective', '', 1301, 1687, T, 'Kings elected or accepted by the estates (1301, 1440, 1458, 1490, 1526, 1608 and the Habsburg coronation diets)', '由等级会议选立或承认之国王（1301、1440、1458、1490、1526、1608年及哈布斯堡家族历次加冕议会）')
A(HUN, GT, 'gov.mon', '', 1687, 1848, F, 'Hereditary Habsburg kingship from the Diet of 1687 (female line from the Pragmatic Sanction, 1723), governed with the diet and the counties', '1687年议会起哈布斯堡家族世袭王位（国事诏书1723年起女系亦可继承），与议会及州共治')
A(HUN, GT, 'gov.mon.constitutional', '', 1848, N_, F, 'Constitutional monarchy under the April Laws with a ministry responsible to an elected diet; from 14 April 1849 a state without a king under a governor-president', '依四月法律之君主立宪国，内阁对民选议会负责；1849年4月14日起为执政总督治下之无君之国')
A(HUN, REL, 'rel.tengrism', OFF, N_, 1000, F, 'The traditional religion of the Magyars; Christian missions under Géza', '马扎尔人之传统宗教；格扎时期始有基督教传教')
A(HUN, REL, CATH, OFF, 1000, N_, T, 'Catholic kingdom from Stephen I; Protestants tolerated by the treaties of Vienna (1606) and Linz (1645) and the Edict of Toleration (1781)', '自伊什特万一世起为天主教王国；新教依维也纳和约（1606年）、林茨和约（1645年）与宽容敕令（1781年）得到容忍')
A(HUN, LANG, 'lang.old_hungarian', OFF, N_, 1000, F, 'Old Hungarian of the conquest era', '征服时代之古匈牙利语')
A(HUN, LANG, 'lang.latin', OFF, 1000, 1844, T, 'Latin, the language of law, the diet and administration until Act II of 1844', '拉丁语，法律、议会与行政之语言，至1844年第二号法律止')
A(HUN, LANG, 'lang.hungarian', OFF, 1844, N_, F, 'Hungarian made the official language (Act II of 1844)', '匈牙利语定为官方语言（1844年第二号法律）')
A(HUN, ETH, 'eth.magyar', 'ruling', N_, N_, T, 'Magyars; Slovaks, Croats, Romanians, Germans, Serbs and Ruthenians in the kingdom', '马扎尔人；王国内另有斯洛伐克人、克罗地亚人、罗马尼亚人、德意志人、塞尔维亚人与鲁塞尼亚人')
A(HUN, CAP, 'place.esztergom', 'seat', N_, 1256, F, 'Esztergom, the seat of Géza and the Árpád kings (with Székesfehérvár, the coronation city), until Béla IV moved to Buda', '埃斯泰尔戈姆，格扎与阿尔帕德诸王之驻地（另有加冕之城塞克什白堡），至贝拉四世迁往布达止')
A(HUN, CAP, 'place.buda', 'seat', 1256, 1323, F, 'Buda, the new castle of Béla IV', '布达，贝拉四世之新城堡')
A(HUN, CAP, 'place.visegrad', 'seat', 1323, 1408, F, 'Visegrád, the Angevin residence', '维谢格拉德，安茹王朝之驻地')
A(HUN, CAP, 'place.buda', 'seat', 1408, 1541, F, 'Buda, Sigismund\'s and Matthias\'s palace, until the Ottoman capture (1541)', '布达，西吉斯蒙德与马加什之王宫，至奥斯曼攻占（1541年）止')
A(HUN, CAP, 'place.bratislava', 'seat', 1536, 1783, T, 'Pozsony (Pressburg), the capital and coronation city of Royal Hungary', '波若尼（普雷斯堡），王室匈牙利之首都与加冕之城')
A(HUN, CAP, 'place.buda', 'seat', 1784, N_, F, 'Buda, the seat of the Lieutenancy Council from 1784; Pest-Buda in 1848, Debrecen January–May 1849', '布达，1784年起为总督府驻地；1848年为佩斯—布达，1849年1—5月为德布勒森')
# Austria
A(AUS, GT, 'gov.mon', '', N_, 1848, T, 'Hereditary archduchy (empire from 1804) with the provincial estates; absolutist from the 17th century', '世袭大公国（1804年起为帝国），设诸省等级会议；17世纪起行专制统治')
A(AUS, GT, 'gov.mon.constitutional', '', 1848, 1851, F, 'Constitutional monarchy: the Pillersdorf constitution (1848), the Kremsier Reichstag and the March Constitution (4 March 1849)', '君主立宪：皮勒斯多夫宪法（1848年），克罗梅日什帝国议会与三月宪法（1849年3月4日）')
A(AUS, GT, 'gov.mon.absolute', '', 1851, 1861, F, 'Neo-absolutism: the Sylvester Patent (31 December 1851) revoked the constitution', '新专制主义：除夕特许令（1851年12月31日）废止宪法')
A(AUS, GT, 'gov.mon.constitutional', '', 1861, N_, F, 'Constitutional monarchy under the February Patent (1861) with the Reichsrat; suspended September 1865 – 1867', '依二月特许令（1861年）设帝国议会之君主立宪国；1865年9月至1867年中止')
A(AUS, REL, CATH, OFF, N_, N_, T, 'Catholicism; Protestant estates until the Counter-Reformation; the Edict of Toleration (1781)', '天主教；反宗教改革前有新教等级；宽容敕令（1781年）')
A(AUS, LANG, 'lang.german', OFF, N_, N_, T, 'German, the language of the court and, from 1784, of the administration', '德语，宫廷语言，1784年起为行政语言')
A(AUS, LANG, 'lang.latin', OFF, N_, 1784, F, 'Latin of the church, the universities and the Hungarian and Bohemian chancelleries', '教会、大学及匈牙利与波希米亚宫廷总理府之拉丁语')
A(AUS, ETH, 'eth.german', 'ruling', N_, N_, T, 'Germans; Czechs, Poles, Ruthenians, Italians, Slovenes, Croats, Romanians and Hungarians in the wider monarchy', '德意志人；整个君主国内另有捷克人、波兰人、鲁塞尼亚人、意大利人、斯洛文尼亚人、克罗地亚人、罗马尼亚人与匈牙利人')
A(AUS, CAP, 'place.vienna', 'seat', N_, N_, T, 'Vienna (Frederick III also resided at Wiener Neustadt, Graz and Linz)', '维也纳（腓特烈三世亦驻维也纳新城、格拉茨与林茨）')
A(AUS, CAP, 'place.prague', 'secondary', 1583, 1612, F, 'Prague, Rudolf II\'s residence', '布拉格，鲁道夫二世之驻地')
# Old Swiss Confederacy, the Confederation of 1803–1848 and the federal state
A(OSC, GT, 'gov.rep', '', N_, N_, T, 'A confederation of cantons (rural Landsgemeinde democracies and patrician city republics) with a standing Diet and common subject lands', '各州（乡村全民大会民主州与贵族城市共和国）之邦联，设常设议会与共管属地')
A(OSC, REL, CATH, OFF, N_, N_, T, 'Catholicism; the official faith of the Catholic cantons after the Reformation', '天主教；宗教改革后为天主教诸州之官方信仰')
A(OSC, REL, PROT, OFF, 1528, N_, F, 'Reformed Protestantism, official in Zurich, Bern, Basel and Schaffhausen from 1525–1529', '归正宗新教，1525—1529年起为苏黎世、伯尔尼、巴塞尔与沙夫豪森之官方信仰')
A(OSC, LANG, 'lang.german', OFF, N_, N_, T, 'German (Swiss German); French in Fribourg and the subject lands of Vaud, Italian in the Ticino bailiwicks', '德语（瑞士德语）；弗里堡与沃州属地用法语，提契诺诸辖区用意大利语')
A(OSC, ETH, 'eth.swiss_german', 'ruling', N_, N_, T, 'German-speaking Swiss', '讲德语之瑞士人')
A(OSC, CAP, 'place.baden_ch', 'seat', 1426, 1712, T, 'Baden, the usual meeting place of the Diet; no capital', '巴登，议会之常设会址；无首都')
A(OSC, CAP, 'place.frauenfeld', 'seat', 1712, N_, F, 'Frauenfeld, the Diet\'s meeting place after 1712', '弗劳恩费尔德，1712年后之议会会址')
A(SC2, GT, 'gov.rep', '', N_, N_, T, 'A confederation of 19, from 1815 22, cantons with a Diet; the directorial canton (Vorort) rotated', '19州（1815年起22州）之邦联，设联邦议会；主持州轮流担任')
A(SC2, REL, CATH, OFF, N_, N_, T, 'Catholicism, official in the Catholic cantons', '天主教，天主教诸州之官方信仰')
A(SC2, REL, PROT, OFF, N_, N_, F, 'Reformed Protestantism, official in the Protestant cantons', '归正宗新教，新教诸州之官方信仰')
A(SC2, LANG, 'lang.german', OFF, N_, N_, T, 'German, with French and Italian in the new cantons (Vaud, Ticino, Geneva, Valais, Neuchâtel)', '德语；新设诸州（沃州、提契诺、日内瓦、瓦莱、纳沙泰尔）用法语与意大利语')
A(SC2, LANG, 'lang.french', OFF, N_, N_, F, 'French in Vaud, Geneva, Neuchâtel and the Lower Valais', '沃州、日内瓦、纳沙泰尔与下瓦莱用法语')
A(SC2, ETH, 'eth.swiss_german', 'ruling', N_, N_, T, 'Swiss of the German, French and Italian cantons', '德语、法语与意大利语诸州之瑞士人')
A(SWI, GT, 'gov.rep.directorial', '', N_, N_, T, 'Federal directorial republic: the seven-member Federal Council elected by the Federal Assembly; referendum (1874) and initiative (1891)', '联邦委员会制共和国：联邦议会选出七人联邦委员会；全民公投（1874年）与人民创制（1891年）')
A(SWI, LANG, 'lang.german', OFF, N_, N_, T, 'German, French and Italian national languages from 1848; Romansh a national language from 1938', '1848年起德语、法语与意大利语为国语；1938年起罗曼什语为国语')
A(SWI, LANG, 'lang.french', OFF, N_, N_, F, 'French, a national language from 1848', '法语，1848年起为国语')
A(SWI, LANG, 'lang.italian', OFF, N_, N_, F, 'Italian, a national language from 1848', '意大利语，1848年起为国语')
A(SWI, ETH, 'eth.swiss_german', 'ruling', N_, N_, T, 'Swiss of all language communities; German speakers the largest group', '各语言群体之瑞士人；讲德语者最多')
A(SWI, CAP, 'place.bern', 'seat', N_, N_, T, 'Bern, the federal city (Bundesstadt) from 28 November 1848', '伯尔尼，1848年11月28日起为联邦城市')
# Geneva, the Three Leagues, the Valais and the Confederated Estates
A(GEN, GT, 'gov.rep.oligarchic', '', N_, 1792, T, 'City republic governed by the Little Council, the Council of Two Hundred and four annual syndics, the General Council of citizens nominally sovereign', '由小议会、二百人议会与四名年任执政官治理之城市共和国，公民全体大会名义上拥有主权')
A(GEN, GT, 'gov.rep', '', 1792, 1798, F, 'Democratic republic: equal rights (1792) and the constitution of 5 February 1794', '民主共和国：平权（1792年）与1794年2月5日宪法')
A(GEN, GT, 'gov.rep.oligarchic', '', 1813, N_, F, 'The restored councils and syndics (1813–1815)', '复国之议会与执政官（1813—1815年）')
A(GEN, REL, CATH, OFF, N_, 1536, F, 'Catholicism, until the General Council adopted the Reformation (21 May 1536)', '天主教，至全体大会采纳宗教改革（1536年5月21日）止')
A(GEN, REL, PROT, OFF, 1536, N_, T, 'Reformed Protestantism (Calvinism), the state church', '归正宗新教（加尔文宗），国家教会')
A(GEN, LANG, 'lang.french', OFF, N_, N_, T, 'French (Franco-Provençal spoken)', '法语（口语为法兰克-普罗旺斯语）')
A(GEN, ETH, 'eth.french', 'ruling', N_, N_, T, 'French-speaking Genevans; Huguenot and Italian Protestant refugees', '讲法语之日内瓦人；胡格诺派与意大利新教难民')
A(GEN, CAP, 'place.geneva', 'seat', N_, N_, T, 'Geneva', '日内瓦')
A(LEA, GT, 'gov.rep', '', N_, N_, T, 'Federation of three leagues of self-governing communes; the Bundstag and referendums of the communes', '自治公社三同盟之联邦；同盟议会与公社公决')
A(LEA, REL, PROT, OFF, 1526, N_, T, 'Reformed Protestantism in most communes from the Ilanz Articles (1526)', '伊兰茨条款（1526年）起多数公社信奉归正宗新教')
A(LEA, REL, CATH, OFF, N_, N_, F, 'Catholicism in the Catholic communes and the subject lands; each commune chose its faith (1526)', '天主教诸公社与属地信奉天主教；各公社自择信仰（1526年）')
A(LEA, LANG, 'lang.german', OFF, N_, N_, T, 'German and Romansh; Italian in the southern valleys and the subject lands', '德语与罗曼什语；南部谷地与属地用意大利语')
A(LEA, LANG, 'lang.italian', OFF, N_, N_, F, 'Italian of the Valtellina, Bormio and Chiavenna and the southern valleys', '瓦尔泰利纳、博尔米奥、基亚文纳及南部谷地之意大利语')
A(LEA, ETH, 'eth.swiss_german', 'ruling', N_, N_, T, 'Romansh, German and Italian speakers of the Grisons', '格劳宾登讲罗曼什语、德语与意大利语者')
A(LEA, CAP, 'place.chur', 'seat', N_, N_, T, 'Chur (the Bundstag met in turn at Chur, Ilanz and Davos)', '库尔（同盟议会轮流于库尔、伊兰茨与达沃斯召开）')
A(VAL, GT, 'gov.rep', '', N_, N_, T, 'Federal republic of the seven tithings: the Landrat and the elected Landeshauptmann; the bishop kept only spiritual power', '七区联邦共和国：地方议会与民选首席长官；主教仅保有宗教权力')
A(VAL, REL, CATH, OFF, N_, N_, T, 'Catholicism; Protestants expelled in 1604 and 1655', '天主教；1604年与1655年驱逐新教徒')
A(VAL, LANG, 'lang.german', OFF, N_, N_, T, 'German of the Upper Valais; French in the subject Lower Valais', '上瓦莱之德语；属地下瓦莱用法语')
A(VAL, ETH, 'eth.swiss_german', 'ruling', N_, N_, T, 'German-speaking Upper Valaisans; French-speaking subjects in Lower Valais', '讲德语之上瓦莱人；下瓦莱有讲法语之属民')
A(VAL, CAP, 'place.sion', 'seat', N_, N_, T, 'Sion, the seat of the Landrat', '锡永，地方议会驻地')
A(RAK, GT, 'gov.mon.elective', '', N_, N_, T, 'Ruling prince elected by the confederated estates with a senate; the Diet of Ónod dethroned the Habsburgs (1707)', '联合等级选出之执政亲王，设元老院；奥诺德议会废黜哈布斯堡家族（1707年）')
A(RAK, REL, CATH, OFF, N_, N_, T, 'Catholic prince; the Diet of Szécsény guaranteed Protestant worship', '天主教亲王；塞切尼议会保障新教礼拜')
A(RAK, LANG, 'lang.latin', OFF, N_, N_, T, 'Latin of the diets and chancery; Hungarian in the manifestos', '议会与文书院之拉丁语；宣言用匈牙利语')
A(RAK, ETH, 'eth.magyar', 'ruling', N_, N_, T, 'Magyars, with Slovak and Ruthenian kurucs', '马扎尔人，另有斯洛伐克与鲁塞尼亚库鲁茨')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
for pid in [HUN, AUS, SWI]:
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
CEN = lambda yr, v, n_en, n_zh: (f'Population: census of {yr}, {v} ({n_en}).', f'人口：{yr}年普查，{v}人（{n_zh}）。')
HL = ('Hungary with Croatia-Slavonia, without Transylvania', '匈牙利连同克罗地亚-斯拉沃尼亚，不含特兰西瓦尼亚')
MEAS = {
    HUN: [G(261.5, 930, 'Principality of Hungary', '926–946', 0.4, 930, 'estimate', 'disputed', *EST(930, '0.4', RO[0], RO[1])),
          G(217.7, 970, 'Principality of Hungary', '960–979', 0.6, 970, 'estimate', 'disputed', *EST(970, '0.6', RO[0], RO[1])),
          G(271.9, 1050, 'Kingdom of Hungary', '1040–1065', 1.0, 1050, 'estimate', 'disputed', *EST(1050, '1.0', RO[0], RO[1])),
          G(361.5, 1225, 'Kingdom of Hungary', '1220–1235', 2.0, 1200, 'estimate', 'disputed', *EST(1200, '2.0', 'with Croatia; ' + RO[0], '含克罗地亚；' + RO[1])),
          G(349.4, 1265, 'Kingdom of Hungary', '1260–1271', 1.8, 1270, 'estimate', 'disputed', *EST(1270, '1.8', 'after the Mongol losses; ' + RO[0], '蒙古入侵损失之后；' + RO[1])),
          G(334.0, 1355, 'Kingdom of Hungary', '1352–1362', 2.5, 1350, 'estimate', 'disputed', *EST(1350, '2.5', RO[0], RO[1])),
          G(332.0, 1430, 'Kingdom of Hungary', '1422–1439', 3.0, 1430, 'estimate', 'disputed', *EST(1430, '3.0', RO[0], RO[1])),
          G(338.6, 1445, 'Kingdom of Hungary', '1440–1449', 3.1, 1450, 'estimate', 'disputed', *EST(1450, '3.1', RO[0], RO[1])),
          G(413.2, 1485, 'Kingdom of Hungary', '1482–1486', 3.5, 1490, 'estimate', 'disputed', *EST(1490, '3.5', 'the kingdom without the conquered lands; the usual estimate is 3–4 million', '不含征服之地；通常估计为3—4百万'), aen='With Matthias\'s conquests in Austria, Moravia and Silesia.', azh='含马加什于奥地利、摩拉维亚与西里西亚之征服地。'),
          G(337.5, 1500, 'Kingdom of Hungary', '1492–1520', 3.6, 1500, 'estimate', 'disputed', *EST(1500, '3.6', RO[0], RO[1])),
          G(121.5, 1543, 'Kingdom of Hungary', '1540–1546', 1.5, 1570, 'estimate', 'disputed', *EST(1570, '1.5', 'Royal Hungary; ' + RO[0], '王室匈牙利；' + RO[1]), aen='Royal Hungary after the fall of Buda.', azh='布达陷落后之王室匈牙利。'),
          E(*AE_(1650, '115', 'Royal Hungary with the Croatian remnant; Cliopatria draws only the Habsburg composite after 1546', '王室匈牙利连同克罗地亚残余；1546年后Cliopatria仅绘哈布斯堡合成实体'), 1.9, 1650, *EST(1650, '1.9', RO[0], RO[1])),
          E(*AE_(1750, '285', HL[0] + ', after Karlowitz and Passarowitz', HL[1] + '，卡尔洛维茨与帕萨罗维茨和约之后'), 6.5, 1787, *EST(1787, '6.5', 'from the census of 1784–1787; scope uncertain', '据1784—1787年人口普查；范围不详')),
          E(*AE_(1840, '290', HL[0] + ', with the Banat and the Military Frontier', HL[1] + '，含巴纳特与军政国境地带'), 11.0, 1840, *EST(1840, '11', RO[0], RO[1])),
          G(271.8, 1849, 'Hungarian Nationalists', '1849–1852', 13.2, 1849, 'estimate', 'disputed', *EST(1849, '13.2', 'with Transylvania, the land claimed by the revolutionary government', '含特兰西瓦尼亚，即革命政府所主张之地'))],
    AUS: [G(99.9, 1460, '(Habsburg Monarchy)', '1459–1462', 1.5, 1460, 'estimate', 'disputed', *EST(1460, '1.5', 'the hereditary lands; ' + RO[0], '世袭领地；' + RO[1])),
          E(*AE_(1600, '105', 'the hereditary lands; Cliopatria\'s "Habsburg Monarchy" (352 thousand km²) includes Bohemia and Royal Hungary', '世袭领地；Cliopatria“Habsburg Monarchy”（352千平方公里）含波希米亚与王室匈牙利'), 2.0, 1600, *EST(1600, '2.0', RO[0], RO[1])),
          E(*AE_(1640, '105', 'the hereditary lands', '世袭领地'), 1.9, 1640, *EST(1640, '1.9', 'after the war; ' + RO[0], '战后；' + RO[1])),
          E(*AE_(1690, '105', 'the hereditary lands', '世袭领地'), 2.3, 1690, *EST(1690, '2.3', RO[0], RO[1])),
          DV(360, 1720, 'Area: derived, Cliopatria\'s "Habsburg Monarchy" 1718–1720 (729.9 thousand km²) less Hungary with Croatia (about 290) and the Bohemian crown lands (about 80): the hereditary lands with the Netherlands, the Italian lands, Transylvania, the Banat and Serbia.',
             '面积：推算，Cliopatria 1718—1720年“Habsburg Monarchy”（729.9千平方公里）减匈牙利连同克罗地亚（约290）与波希米亚王冠领地（约80）：世袭领地连同尼德兰、意大利诸领、特兰西瓦尼亚、巴纳特与塞尔维亚。',
             9.0, 1720, *EST(1720, '9', RO[0], RO[1])),
          DV(284, 1765, 'Area: derived, Cliopatria\'s "Habsburg Monarchy" 1763–1768 (574.3 thousand km²) less Hungary with Croatia (about 290); Bohemia and Moravia included from 1749.',
             '面积：推算，Cliopatria 1763—1768年“Habsburg Monarchy”（574.3千平方公里）减匈牙利连同克罗地亚（约290）；1749年起含波希米亚与摩拉维亚。', 12.0, 1765, *EST(1765, '12', RO[0], RO[1])),
          DV(379, 1790, 'Area: derived, Cliopatria\'s "Habsburg Monarchy" 1780–1790 (669.0 thousand km²) less Hungary with Croatia (about 290); with Galicia (1772) and the Bukovina (1775).',
             '面积：推算，Cliopatria 1780—1790年“Habsburg Monarchy”（669.0千平方公里）减匈牙利连同克罗地亚（约290）；含加利西亚（1772年）与布科维纳（1775年）。', 15.0, 1790, *EST(1790, '15', RO[0], RO[1])),
          DV(368, 1807, 'Area: derived, Cliopatria\'s "Austrian Empire" 1806–1808 (657.6 thousand km²) less Hungary with Croatia (about 290).',
             '面积：推算，Cliopatria 1806—1808年“Austrian Empire”（657.6千平方公里）减匈牙利连同克罗地亚（约290）。', 14.0, 1807, *EST(1807, '14', RO[0], RO[1])),
          DV(402, 1820, 'Area: derived, Cliopatria\'s "Austrian Empire" 1820–1827 (691.8 thousand km²) less Hungary with Croatia (about 290); with Lombardy–Venetia and Dalmatia.',
             '面积：推算，Cliopatria 1820—1827年“Austrian Empire”（691.8千平方公里）减匈牙利连同克罗地亚（约290）；含伦巴第—威尼西亚与达尔马提亚。', 24.0, 1846, *EST(1846, '24', 'the empire\'s 37.4 million less the Hungarian lands', '帝国3740万减匈牙利诸地')),
          DV(694.2, 1850, 'Area: derived, Cliopatria\'s "Austrian Empire" 1853–1855 (694.2 thousand km²) assumed for 1850; its 1849–1852 polygon (423.1) leaves out Hungary, drawn as "Hungarian Nationalists".',
             '面积：推算，假定Cliopatria 1853—1855年“Austrian Empire”（694.2千平方公里）适用于1850年；其1849—1852年多边形（423.1）不含匈牙利（另绘为“Hungarian Nationalists”）。', 36.0, 1850, *EST(1850, '36', 'the census of 1850–1851, with Hungary', '1850—1851年人口普查，含匈牙利')),
          G(694.2, 1855, 'Austrian Empire', '1853–1855', 37.5, 1857, 'estimate', 'disputed', *EST(1857, '37.5', 'the census of 1857', '1857年人口普查')),
          G(657.9, 1865, 'Austrian Empire', '1864–1865', 35.0, 1865, 'estimate', 'disputed', *EST(1865, '35', 'after the loss of Lombardy', '失去伦巴第之后'))],
    OSC: [G(3.9, 1340, 'Swiss Confederation', '1333–1351', 0.05, 1340, 'estimate', 'disputed', *EST(1340, '0.05', 'the forest cantons and Lucerne; ' + RO[0], '森林三州与卢塞恩；' + RO[1])),
          G(17.1, 1470, 'Swiss Confederation', '1463–1474', 0.45, 1470, 'estimate', 'disputed', *EST(1470, '0.45', RO[0], RO[1])),
          G(38.4, 1520, 'Swiss Confederation', '1519–1525', 0.8, 1520, 'estimate', 'disputed', *EST(1520, '0.8', RO[0], RO[1])),
          G(43.8, 1620, 'Swiss Confederation', '1602–1631', 1.0, 1600, 'estimate', 'disputed', *EST(1600, '1.0', RO[0], RO[1]), aen='The polygon appears to include the associates.', azh='该多边形似含盟邦。'),
          G(43.8, 1680, 'Swiss Confederation', '1677–1690', 1.2, 1700, 'estimate', 'disputed', *EST(1700, '1.2', RO[0], RO[1])),
          G(43.8, 1760, 'Swiss Confederation', '1748–1779', 1.5, 1760, 'estimate', 'disputed', *EST(1760, '1.5', 'the Helvetic census of 1798 counted 1.66 million', '1798年海尔维第普查计166万'))],
    SC2: [G(34.7, 1806, 'Helvetic Republic', '1806–1810', 1.7, 1810, 'estimate', 'disputed', *EST(1810, '1.7', 'the Helvetic census of 1798 counted 1,664,832', '1798年海尔维第普查计1,664,832人'), aen='Cliopatria labels the Mediation confederation "Helvetic Republic" (1803–1814).', azh='Cliopatria将调停时期之邦联标为“Helvetic Republic”（1803—1814年）。'),
          G(40.2, 1820, 'Swiss Confederation', '1815–1847', 1.9, 1820, 'estimate', 'disputed', *EST(1820, '1.9', RO[0], RO[1])),
          G(40.2, 1840, 'Swiss Confederation', '1815–1847', 2.19, 1837, 'census', 'probable', *CEN(1837, '2,190,258', 'enwiki "Demographics of Switzerland"', '英文维基“瑞士人口”'))],
    SWI: [G(41.0, 1850, 'Swiss Confederation', '1849–1858', 2.393, 1850, 'census', 'probable', *CEN(1850, '2,392,740', 'enwiki "Demographics of Switzerland"', '英文维基“瑞士人口”')),
          G(41.2, 1900, 'Swiss Confederation', '1871–1914', 3.315, 1900, 'census', 'probable', *CEN(1900, '3,315,443', 'enwiki "Demographics of Switzerland"', '英文维基“瑞士人口”')),
          G(40.8, 1930, 'Swiss Confederation', '1919–1937', 4.066, 1930, 'census', 'probable', *CEN(1930, '4,066,400', 'enwiki "Demographics of Switzerland"', '英文维基“瑞士人口”')),
          G(40.7, 1970, 'Swiss Confederation', '1950–2023', 6.193, 1970, 'census', 'probable', *CEN(1970, '6,193,100', 'enwiki "Demographics of Switzerland"', '英文维基“瑞士人口”')),
          G(40.7, 2020, 'Swiss Confederation', '1950–2023', 8.67, 2020, 'published', 'probable', 'Population: 8,670,300 at the end of 2020 (enwiki "Demographics of Switzerland", after the Federal Statistical Office).', '人口：2020年末8,670,300人（英文维基“瑞士人口”，据联邦统计局）。')],
    GEN: [E(*AE_(1550, '0.25', 'the city and its mandements', '城市及其辖区'), 0.014, 1572, 'Population: about 14,000 by 1572 after the refugee peak of 1560 (enwiki).', '人口：1560年难民高峰后，至1572年约14,000人（英文维基）。', pm='published'),
          E(*AE_(1700, '0.25', 'the city and its mandements', '城市及其辖区'), 0.02, 1700, *EST(1700, '0.02', RO[0], RO[1])),
          E(*AE_(1760, '0.26', 'after the exchanges with France (1749) and Savoy (1754)', '与法国（1749年）及萨伏依（1754年）交换领土之后'), 0.025, 1780, *EST(1780, '0.025', RO[0], RO[1])),
          E(*AE_(1795, '0.26', 'as before', '同前'), 0.03, 1795, *EST(1795, '0.03', 'with the countryside; ' + RO[0], '含乡村；' + RO[1])),
          E(*AE_(1814, '0.25', 'before the cessions of 1815–1816', '1815—1816年割让之前'), 0.0487, 1814, 'Population: census of 1814, 48,671 (enwiki infobox).', '人口：1814年普查，48,671人（英文维基信息框）。', pm='census', pc='probable')],
    LEA: [E(*AE_(1600, '10.3', 'the three leagues (about 7.1) with the Valtellina, Bormio and Chiavenna (about 3.2); no Cliopatria polygon', '三同盟（约7.1）连同瓦尔泰利纳、博尔米奥与基亚文纳（约3.2）；Cliopatria无图'), 0.17, 1600, *EST(1600, '0.17', 'with the subject lands; ' + RO[0], '含属地；' + RO[1])),
          E(*AE_(1630, '10.3', 'as before, under occupation', '同前，被占领中'), 0.15, 1630, *EST(1630, '0.15', 'war and plague; ' + RO[0], '战争与瘟疫；' + RO[1])),
          E(*AE_(1750, '10.3', 'as before', '同前'), 0.2, 1750, *EST(1750, '0.2', RO[0], RO[1])),
          E(*AE_(1798, '7.1', 'the leagues without the Italian subject lands', '不含意大利属地之三同盟'), 0.075, 1798, *EST(1798, '0.075', RO[0], RO[1]))],
    VAL: [E(*AE_(1700, '5.2', 'Upper Valais with the subject Lower Valais, about the present canton; no Cliopatria polygon', '上瓦莱连同属地下瓦莱，约当今之州；Cliopatria无图'), 0.08, 1700, *EST(1700, '0.08', RO[0], RO[1]))],
    RAK: [E(*AE_(1706, '155', 'the kuruc-held counties at their height (1705–1706), roughly half the kingdom; no Cliopatria polygon', '库鲁茨控制诸州之极盛（1705—1706年），约王国之半；Cliopatria无图'), 2.3, 1706, *EST(1706, '2.3', RO[0], RO[1]))]}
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
mark('E04108', HUN, '')                                          # Battle of Pressburg (907)
mark('E04109', HUN, PH_)                                         # Lechfeld (955)
mark('E00576', HUN, PH_)                                         # Mongol invasion of Europe (Muhi, 1241)
mark('E03439', HUN, '')                                          # Nicopolis (1396)
mark('E03441', HUN, '')                                          # Varna (1444)
mark('E03444', HUN, PH_); mark('E03444', AUS, PH_)               # Mohács (1526)
mark('E03446', AUS, ''); mark('E03446', HUN, '')                 # Vienna (1683)
mark('E03447', AUS, PH_); mark('E03447', HUN, '')                # Karlowitz (1699)
mark('E04125', AUS, PH_)                                         # Defenestration of Prague (1618)
mark('E04047', AUS, PH_)                                         # Thirty Years' War
mark('E04049', AUS, PH_); mark('E04049', OSC, PH_)              # Peace of Westphalia
mark('E04126', AUS, '')                                          # White Mountain
mark('E04127', AUS, PH_); mark('E04127', HUN, '')                # War of the Austrian Succession
mark('E04221', HUN, '')                                          # Seven Years' War (Austria already linked)
mark('E04206', AUS, '')                                          # War of the Bavarian Succession
mark('E03839', AUS, '')                                          # Partitions of Poland
mark('E04224', AUS, '')                                          # Leipzig (1813)
mark('E04225', AUS, PH_); mark('E04225', SC2, '')                # Congress of Vienna
mark('E03843', AUS, '')                                          # Crimean War
mark('E04030', AUS, '')                                          # Second Schleswig War
mark('E04215', AUS, '')                                         # Austro-Prussian War
EVS = [
    ('Coronation of Stephen I', '伊什特万一世加冕', 'evt.succession', 1000, 1000, [(HUN, 'party', PH_)],
     'Grand Prince Stephen was crowned the first King of Hungary (25 December 1000 or 1 January 1001) with a crown sent by Pope Sylvester II, founding the Christian kingdom.',
     '大公伊什特万以教宗西尔维斯特二世所赐王冠加冕为首任匈牙利国王（1000年12月25日或1001年1月1日），建立基督教王国。'),
    ('Golden Bull of 1222', '1222年金玺诏书', 'evt.constitution', 1222, 1222, [(HUN, 'party', '')],
     'Andrew II granted the nobles and royal servants a charter of liberties, including the right to resist the king, the foundation of the Hungarian constitution.',
     '安德烈二世授予贵族与王室仆从之自由特许状，含反抗国王之权，为匈牙利宪制之基础。'),
    ('Long Turkish War', '长期战争（奥斯曼）', 'evt.war', 1593, 1606, [(HUN, 'party', ''), (AUS, 'party', ''), (OTT, 'party', '')],
     'The Habsburgs and their allies fought the Ottomans on the Hungarian frontier for thirteen years, ending with the Peace of Zsitvatorok (11 November 1606).',
     '哈布斯堡家族及其盟友于匈牙利边境与奥斯曼作战十三年，以日特瓦托罗克和约（1606年11月11日）告终。'),
    ('Peace of Vienna (1606)', '维也纳和约（1606年）', 'evt.treaty', 1606, 1606, [(HUN, 'party', PH_), (AUS, 'party', '')],
     'Archduke Matthias\'s treaty with Stephen Bocskai\'s insurgents (23 June 1606) guaranteed the Hungarian estates\' liberties and Protestant worship and recognised Bocskai as Prince of Transylvania.',
     '马提亚斯大公与博奇考伊·伊什特万起义者之条约（1606年6月23日）保障匈牙利等级之自由与新教礼拜，并承认博奇考伊为特兰西瓦尼亚亲王。'),
    ('Diet of Pressburg (1687)', '1687年普雷斯堡议会', 'evt.constitution', 1687, 1688, [(HUN, 'party', PH_)],
     'After the recapture of Buda the diet accepted the hereditary succession of the Habsburg male line and renounced the nobles\' right of resistance of the Golden Bull.',
     '收复布达后，议会接受哈布斯堡男系世袭继承，并放弃金玺诏书之贵族反抗权。'),
    ("Rákóczi's War of Independence", '拉科齐独立战争', 'evt.war', 1703, 1711, [(RAK, 'party', 'start'), (HUN, 'party', ''), (AUS, 'party', '')],
     'Francis II Rákóczi\'s kuruc rising against Habsburg rule (from June 1703); the Diet of Szécsény formed the Confederated Estates (1705) and the Diet of Ónod dethroned the Habsburgs (1707).',
     '拉科齐·费伦茨二世领导反哈布斯堡统治之库鲁茨起义（1703年6月起）；塞切尼议会组成联合等级（1705年），奥诺德议会废黜哈布斯堡家族（1707年）。', {'source': W + ';' + HNM}),
    ('Peace of Szatmár', '萨特马尔和约', 'evt.treaty', 1711, 1711, [(RAK, 'party', 'end'), (HUN, 'party', ''), (AUS, 'party', '')],
     'Sándor Károlyi for the confederates and János Pálffy for the Emperor agreed an amnesty and confirmation of the estates\' liberties (29 April 1711); the kuruc army surrendered at Majtény.',
     '卡罗伊·山多尔代表联合等级与帕尔菲·亚诺什代表皇帝议定大赦并确认等级自由（1711年4月29日）；库鲁茨军于麦伊泰尼投降。'),
    ('Diet of 1790–1791', '1790—1791年议会', 'evt.constitution', 1790, 1791, [(HUN, 'party', PH_)],
     'After Joseph II\'s death the diet restored the constitution; Act X of 1790 declared Hungary a free and independent kingdom governed by its own laws.',
     '约瑟夫二世去世后议会恢复宪制；1790年第十号法律宣布匈牙利为依本国法律治理之自由独立王国。'),
    ('Hungarian Revolution of 1848', '1848年匈牙利革命', 'evt.revolution', 1848, 1849, [(HUN, 'party', 'end'), (AUS, 'party', '')],
     'The April Laws created a responsible ministry (Batthyány); war with Austria followed, the diet declared independence (14 April 1849), and Russian intervention forced the surrender at Világos (13 August 1849).',
     '四月法律设立责任内阁（包贾尼）；继而对奥作战，议会宣布独立（1849年4月14日），俄国干涉迫使匈牙利于维拉戈什投降（1849年8月13日）。'),
    ('War of the Spanish Succession', '西班牙王位继承战争', 'evt.war', 1701, 1714, [(AUS, 'party', ''), ('P00339', 'party', ''), ('P00859', 'party', ''), (BAV, 'party', '')],
     'The Grand Alliance of the Emperor, Britain and the Dutch fought France and Bavaria over the Spanish inheritance; by Rastatt (1714) Austria gained the Spanish Netherlands, Milan, Naples and Sardinia.',
     '皇帝、英国与荷兰之大同盟与法国、巴伐利亚争夺西班牙遗产；依拉施塔特和约（1714年）奥地利获西属尼德兰、米兰、那不勒斯与撒丁。'),
    ('Proclamation of the Austrian Empire', '奥地利帝国宣告成立', 'evt.constitution', 1804, 1804, [(AUS, 'party', PH_)],
     'Francis II took the hereditary title Emperor of Austria for his lands (patent of 11 August 1804), two years before he laid down the Holy Roman crown (6 August 1806).',
     '弗朗茨二世为其诸领取世袭之奥地利皇帝称号（1804年8月11日诏书），两年后放弃神圣罗马皇冠（1806年8月6日）。'),
    ('Revolutions of 1848 in the Austrian Empire', '1848年奥地利帝国革命', 'evt.revolution', 1848, 1849, [(AUS, 'party', PH_), (HUN, 'party', '')],
     'The Vienna rising of 13 March 1848 drove out Metternich; a constituent Reichstag sat at Vienna and Kremsier, serfdom was abolished, and Franz Joseph succeeded (2 December 1848).',
     '1848年3月13日维也纳起义逐走梅特涅；制宪帝国议会于维也纳与克罗梅日什召开，农奴制被废除，弗朗茨·约瑟夫继位（1848年12月2日）。'),
    ('Sylvester Patent', '除夕特许令', 'evt.constitution', 1851, 1851, [(AUS, 'party', PH_)],
     'Franz Joseph\'s patents of 31 December 1851 revoked the March Constitution and began a decade of neo-absolutist rule.',
     '弗朗茨·约瑟夫1851年12月31日之诸特许令废止三月宪法，开始十年新专制统治。'),
    ('February Patent', '二月特许令', 'evt.constitution', 1861, 1861, [(AUS, 'party', PH_)],
     'The patent of 26 February 1861 set up a bicameral Reichsrat for the empire, ending neo-absolutism; it was suspended in 1865.',
     '1861年2月26日特许令为帝国设立两院制帝国议会，结束新专制主义；1865年中止。'),
    ('Austro-Hungarian Compromise of 1867', '1867年奥匈折衷方案', 'evt.constitution', 1867, 1867, [(AUS, 'party', 'end'), (AH, 'party', 'start')],
     'The Ausgleich restored Hungary\'s constitution with its own government (February 1867) and Franz Joseph\'s coronation (8 June), creating the dual monarchy of Austria-Hungary.',
     '折衷方案恢复匈牙利宪法并设本国政府（1867年2月），弗朗茨·约瑟夫加冕（6月8日），建立奥匈二元君主国。'),
    ('Federal Charter of 1291', '1291年联邦宪章', 'evt.treaty', 1291, 1291, [(OSC, 'party', 'start')],
     'Uri, Schwyz and Unterwalden renewed their alliance for mutual defence (early August 1291), later regarded as the founding document of the Confederacy.',
     '乌里、施维茨与翁特瓦尔登续订互保同盟（1291年8月初），后世视为邦联之建国文献。'),
    ('Alliance of Bern (1353)', '伯尔尼结盟（1353年）', 'evt.treaty', 1353, 1353, [(OSC, 'party', PH_)],
     'Bern concluded a perpetual alliance with the three forest cantons (6 March 1353), completing the confederation of the eight old cantons.',
     '伯尔尼与森林三州订立永久同盟（1353年3月6日），八个古州之邦联至此形成。'),
    ('Burgundian Wars', '勃艮第战争', 'evt.war', 1474, 1477, [(OSC, 'party', ''), (AUS, 'party', '')],
     'The Confederates and their allies defeated Charles the Bold at Grandson, Morat (1476) and Nancy (1477), where he was killed.',
     '邦联及其盟友于格朗松、穆尔滕（1476年）与南锡（1477年）击败大胆查理，后者战死南锡。'),
    ('Covenant of Stans', '施坦斯协定', 'evt.treaty', 1481, 1481, [(OSC, 'party', PH_)],
     'Mediated by Niklaus von Flüe, the cantons settled their quarrel over the Burgundian booty and admitted Fribourg and Solothurn (22 December 1481).',
     '经尼克劳斯·冯·弗吕调停，各州解决勃艮第战利品之争，并接纳弗里堡与索洛图恩（1481年12月22日）。'),
    ('Swabian War', '施瓦本战争', 'evt.war', 1499, 1499, [(OSC, 'party', ''), (HRE, 'party', '')],
     'The Confederates and the Grisons leagues defeated Maximilian I and the Swabian League (Calven, Dornach); the Peace of Basel (22 September 1499) freed them in practice from the Empire.',
     '邦联与三同盟击败马克西米利安一世及施瓦本同盟（卡尔文、多尔纳赫）；巴塞尔和约（1499年9月22日）使之事实上脱离帝国。'),
    ('Second War of Kappel', '第二次卡佩尔战争', 'evt.civil_war', 1531, 1531, [(OSC, 'party', PH_)],
     'The Catholic cantons defeated Zurich at Kappel, where Zwingli was killed (11 October 1531); the Second Peace of Kappel fixed the confessional division.',
     '天主教诸州于卡佩尔击败苏黎世，茨温利阵亡（1531年10月11日）；第二次卡佩尔和约确立教派分立。'),
    ('Toggenburg War', '托根堡战争', 'evt.civil_war', 1712, 1712, [(OSC, 'party', PH_)],
     'Zurich and Bern defeated the Catholic cantons at Villmergen (25 July 1712); the Peace of Aarau gave the Protestant cantons predominance in the common lands.',
     '苏黎世与伯尔尼于菲尔梅根击败天主教诸州（1712年7月25日）；阿劳和约使新教诸州于共管属地居优势。'),
    ('French invasion of Switzerland', '法国入侵瑞士', 'evt.invasion', 1798, 1799, [(OSC, 'party', 'end'), (VAL, 'party', 'end'), (LEA, 'affected', 'end'), (FR1, 'party', '')],
     'French armies overthrew the Confederacy (March 1798) and imposed the Helvetic Republic (12 April 1798); the Valais was merged into it and the Grisons conquered in March 1799.',
     '法军推翻邦联（1798年3月）并强立海尔维第共和国（1798年4月12日）；瓦莱并入其中，格劳宾登于1799年3月被征服。'),
    ('Act of Mediation', '调停法', 'evt.constitution', 1803, 1803, [(SC2, 'party', 'start'), (FR1, 'party', '')],
     'Napoleon\'s Act of Mediation (19 February 1803) dissolved the Helvetic Republic and restored a confederation of 19 cantons from 10 March 1803.',
     '拿破仑之《调停法》（1803年2月19日）解散海尔维第共和国，自1803年3月10日起恢复19州邦联。'),
    ('End of the Mediation', '调停时期之终结', 'evt.constitution', 1813, 1815, [(SC2, 'party', PH_), (GEN, 'party', '')],
     'The Diet repealed the Act of Mediation (29 December 1813); the Long Diet drew up the Federal Treaty of 22 cantons, including Geneva, the Valais and Neuchâtel (7 August 1815).',
     '联邦议会废除《调停法》（1813年12月29日）；长议会拟定含日内瓦、瓦莱与纳沙泰尔之22州《联邦条约》（1815年8月7日）。'),
    ('Regeneration (Switzerland)', '瑞士再生运动', 'evt.reform', 1830, 1831, [(SC2, 'party', PH_)],
     'After the July Revolution liberal movements won new representative constitutions in eleven cantons (1830–1831).',
     '七月革命后，自由派运动于十一个州赢得新代议制宪法（1830—1831年）。'),
    ('Sonderbund War', '分离联盟战争', 'evt.civil_war', 1847, 1847, [(SC2, 'party', '')],
     'The federal army under Dufour defeated the separate league of seven Catholic cantons in under four weeks (November 1847).',
     '杜福尔率联邦军队于不足四周内击败七个天主教州之分离联盟（1847年11月）。'),
    ('Swiss Federal Constitution of 1848', '1848年瑞士联邦宪法', 'evt.constitution', 1848, 1848, [(SC2, 'party', 'end'), (SWI, 'party', 'start')],
     'The Diet adopted the Federal Constitution (12 September 1848; in force 16 November), with a bicameral Federal Assembly and the Federal Council.',
     '联邦议会通过联邦宪法（1848年9月12日；11月16日生效），设两院制联邦议会与联邦委员会。'),
    ('Swiss Federal Constitution of 1874', '1874年瑞士联邦宪法', 'evt.constitution', 1874, 1874, [(SWI, 'party', PH_)],
     'The totally revised constitution (accepted 19 April 1874) strengthened the federation and introduced the optional legislative referendum.',
     '全面修订之宪法（1874年4月19日通过）加强联邦，并引入任择性立法公投。'),
    ('Switzerland in the world wars', '世界大战中之瑞士', 'evt.war', 1914, 1945, [(SWI, 'affected', PH_)],
     'Switzerland mobilised its army and stayed neutral in both world wars (1914–1918, 1939–1945), under General Wille and General Guisan.',
     '瑞士于两次世界大战（1914—1918、1939—1945年）中动员军队并保持中立，先后由维勒将军与吉桑将军统率。'),
    ('Swiss Federal Constitution of 1999', '1999年瑞士联邦宪法', 'evt.constitution', 1999, 2000, [(SWI, 'party', PH_)],
     'A new Federal Constitution, accepted by referendum on 18 April 1999, came into force on 1 January 2000.',
     '新联邦宪法于1999年4月18日经公投通过，2000年1月1日生效。'),
    ('Escalade and the Treaty of Saint-Julien', '攀城之役与圣朱利安条约', 'evt.treaty', 1602, 1603, [(GEN, 'party', PH_)],
     'Geneva repulsed Savoy\'s night attack (11–12 December 1602); the Treaty of Saint-Julien (21 July 1603) recognised the republic on equal terms.',
     '日内瓦击退萨伏依之夜袭（1602年12月11—12日）；圣朱利安条约（1603年7月21日）以平等地位承认共和国。'),
    ('Mediation of 1738 (Geneva)', '1738年调停（日内瓦）', 'evt.constitution', 1738, 1738, [(GEN, 'party', PH_)],
     'France, Zurich and Bern mediated Geneva\'s civil strife; the Règlement de l\'Illustre Médiation (8 May 1738) fixed the powers of the councils.',
     '法国、苏黎世与伯尔尼调停日内瓦内争；《显赫调停章程》（1738年5月8日）厘定各议会之权限。'),
    ('Genevan Revolution (1792)', '1792年日内瓦革命', 'evt.revolution', 1792, 1794, [(GEN, 'party', PH_)],
     'The égaliseurs took power (December 1792), granted equal rights to all inhabitants and adopted the democratic constitution of 5 February 1794.',
     '平等派掌权（1792年12月），授予全体居民平等权利，并通过1794年2月5日民主宪法。'),
    ('Annexation of Geneva by France', '法国吞并日内瓦', 'evt.annexation', 1798, 1798, [(GEN, 'party', 'end'), (FR1, 'party', '')],
     'Under economic and political pressure the councils requested union with France (15 April 1798); Geneva became the chief town of the department of Léman.',
     '迫于经济与政治压力，议会请求与法国合并（1798年4月15日）；日内瓦成为莱芒省首府。', {'source': W + ';' + HLSG}),
    ('Geneva joins the Swiss Confederation', '日内瓦加入瑞士邦联', 'evt.unification', 1815, 1815, [(GEN, 'party', 'end'), (SC2, 'party', '')],
     'The Diet admitted Geneva as the 22nd canton (19 May 1815); the Congress of Vienna enlarged its territory and guaranteed its neutrality.',
     '联邦议会接纳日内瓦为第22州（1815年5月19日）；维也纳会议扩大其领土并保障其中立。', {'source': W + ';' + HLSG}),
    ('Bundesbrief of the Three Leagues', '三同盟联盟书', 'evt.constitution', 1524, 1524, [(LEA, 'party', 'start')],
     'The federal charter of 23 September 1524 united the League of God\'s House, the Grey League and the League of the Ten Jurisdictions under a common Bundstag.',
     '1524年9月23日之联盟书将神之家同盟、灰色同盟与十法区同盟联合于共同之同盟议会之下。', {'source': W + ';' + HLSD}),
    ('Bündner Wirren', '格劳宾登动乱', 'evt.civil_war', 1620, 1639, [(LEA, 'party', PH_), (AUS, 'party', '')],
     'The Valtellina massacre of Protestants (July 1620) opened two decades of faction war and Austrian, Spanish and French occupations of the Grisons.',
     '瓦尔泰利纳新教徒屠杀（1620年7月）开启二十年之派系战争及奥地利、西班牙、法国对格劳宾登之占领。'),
    ('Capitulation of Milan (1639)', '米兰协定（1639年）', 'evt.treaty', 1639, 1639, [(LEA, 'party', PH_)],
     'Spain restored the Valtellina, Bormio and Chiavenna to the Three Leagues (3 September 1639) on condition that Catholicism alone be practised there.',
     '西班牙将瓦尔泰利纳、博尔米奥与基亚文纳归还三同盟（1639年9月3日），条件为当地仅许天主教。'),
    ('Loss of the Valtellina', '失去瓦尔泰利纳', 'evt.annexation', 1797, 1797, [(LEA, 'party', PH_)],
     'Napoleon detached the Valtellina, Bormio and Chiavenna from the Three Leagues and joined them to the Cisalpine Republic (10 October 1797).',
     '拿破仑将瓦尔泰利纳、博尔米奥与基亚文纳自三同盟分离，并入奇萨尔皮纳共和国（1797年10月10日）。'),
    ('Renunciation of the Carolina', '放弃“卡罗林”特许状', 'evt.constitution', 1634, 1634, [(VAL, 'party', 'start')],
     'Bishop Hildebrand Jost of Sion confirmed in writing his renunciation of the Carolina, the claimed grant of temporal power over the Valais, to the tithings (1634).',
     '锡永主教希尔德布兰德·约斯特书面确认向诸区放弃“卡罗林”特许状，即所称对瓦莱之世俗权力授予（1634年）。', {'source': W + ';' + HLSJ})]
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    links = [(p, r or 'affected', m) for p, r, m in links]
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)

# ------------------------------------------------------------------ 8. administrations (W10)
for kw in [
        dict(name_en='Ottoman Hungary (1541–1699)', name_zh='奥斯曼匈牙利（1541—1699年）', type='colony', start=1541, end=1699, admin_polity_ids=OTT, native_polity_id='',
             present_day_codes='HUN;SRB;ROU;HRV;SVK', wikidata='', source=W,
             note_en='Central and southern Hungary taken by the Ottomans after the fall of Buda (1541) and governed as the eyalets of Buda, Temesvár, Eger, Kanizsa, Várad and Uyvar (recorded i1, S230), until the reconquest confirmed at Karlowitz (1699).',
             note_zh='布达陷落（1541年）后奥斯曼所取之匈牙利中部与南部，设布达、泰梅什堡、埃格尔、考尼饶、瓦劳德与新堡诸省治理（记为i1，S230），至卡尔洛维茨和约确认收复（1699年）止。'),
        dict(name_en='Helvetic Republic (1798–1803)', name_zh='海尔维第共和国（1798—1803年）', type='client_state', start=1798, end=1803, admin_polity_ids=FR1, native_polity_id='',
             present_day_codes='CHE', wikidata='Q206696', source=W + ';' + WSCH,
             note_en='The unitary republic imposed by France on the former Confederacy and the Valais (1798) and the Grisons (1799), whose governments France replaced by coups (retired under I2 T3, S62), until the Act of Mediation (1803).',
             note_zh='法国强加于原邦联、瓦莱（1798年）与格劳宾登（1799年）之单一共和国，其政府屡经法国支持之政变更替（依I2 T3退役，S62），至《调停法》（1803年）止。'),
        dict(name_en='The Valais under France (1802–1813)', name_zh='法国治下之瓦莱（1802—1813年）', type='client_state', start=1802, end=1813, admin_polity_ids=FR1 + ';' + FRE, native_polity_id='',
             present_day_codes='CHE', wikidata='', source=W,
             note_en='Detached from the Helvetic Republic as the Rhodanic Republic under French protection (1802–1810), then annexed as the department of Simplon (1810–1813); occupied by Austria in December 1813 and admitted as a Swiss canton in 1815.',
             note_zh='自海尔维第共和国分出，为法国保护下之罗讷共和国（1802—1810年），继被吞并为辛普朗省（1810—1813年）；1813年12月为奥地利占领，1815年作为瑞士之州加入。'),
        dict(name_en='Geneva under France (1798–1813)', name_zh='法国治下之日内瓦（1798—1813年）', type='military_occupation', start=1798, end=1813, admin_polity_ids=FR1 + ';' + FRE, native_polity_id=GEN,
             present_day_codes='CHE', wikidata='', source=W + ';' + HLSG,
             note_en='Annexed by France (15 April 1798) and made the chief town of the department of Léman, until the French garrison left (30 December 1813).',
             note_zh='为法国吞并（1798年4月15日），设为莱芒省首府，至法国驻军撤离（1813年12月30日）止。')]:
    d.add_administration(certainty='probable', **kw)

# ------------------------------------------------------------------ 9. Cliopatria crosswalk (v0.21, checked 2026-11-19)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(HUN, 'Principality of Hungary', 'same', 'Q2899771', 'Snapshots 900–999 (172.9 to 281.0 thousand km²)', '快照900—999年（172.9至281.0千平方公里）')
CW(HUN, 'Kingdom of Hungary', 'same', 'Q171150', 'Snapshots 1000–1546 (121.5 to 466.3 thousand km²); none after 1546, when Cliopatria draws only the Habsburg composite (date_check: ours ends 1849)', '快照1000—1546年（121.5至466.3千平方公里）；1546年后无，Cliopatria仅绘哈布斯堡合成实体（date_check：本库止于1849年）')
CW(HUN, 'Eastern Hungarian Kingdom', 'part', 'Q625380', 'The Zápolyas\' kingdom, 1529–1571 (57.2 to 144.5 thousand km²), part of this polity (C072, S217 R3 a)', '扎波利亚父子之王国，1529—1571年（57.2至144.5千平方公里），为本政权之一部分（C072，S217 R3 a）')
CW(HUN, 'Hungarian Nationalists', 'same', 'Q28513', 'Snapshot 1849–1852 (271.8 thousand km²), the revolutionary state of 1849 (date_check: ours ends in August 1849; the 1956–1957 row is the revolution of 1956)', '快照1849—1852年（271.8千平方公里），即1849年革命国家（date_check：本库止于1849年8月；1956—1957年一行为1956年革命）')
CW(AUS, '(Habsburg Monarchy)', 'composite', 'Q66504140', 'The composite of the Habsburg lands, 1459–1805; this entry is its Austrian part', '哈布斯堡诸领之合成实体，1459—1805年；本条目为其奥地利部分')
CW(AUS, 'Habsburg Monarchy', 'part', 'Q66504140', 'Snapshots 1487–1805 (49.9 to 752.2 thousand km²): the hereditary lands to 1555, with Bohemia and Royal Hungary from 1556; ours leaves out Hungary and, to 1749, Bohemia', '快照1487—1805年（49.9至752.2千平方公里）：1555年前为世袭领地，1556年起含波希米亚与王室匈牙利；本库不含匈牙利及1749年前之波希米亚')
CW(AUS, 'Austrian Empire', 'part', 'Q131964', 'Snapshots 1806–1867 (423.1 to 810.6 thousand km²), with Hungary except 1849–1852; ours includes Hungary only from 1849', '快照1806—1867年（423.1至810.6千平方公里），除1849—1852年外含匈牙利；本库自1849年起方含匈牙利')
CW(OSC, 'Swiss Confederation', 'same', 'Q39', 'Snapshots 1294–1798 (2.9 to 46.6 thousand km²; the later polygons appear to include the associates); the layer resumes 1815–2024 for P01431 and P01003', '快照1294—1798年（2.9至46.6千平方公里；后期多边形似含盟邦）；该图层1815—2024年续为P01431与P01003')
CW(OSC, '(Allegiance of Swiss Confederation to Holy Roman Empire)', 'composite', 'Q39', 'Composite of the Confederacy within the Empire, 1326–1458', '帝国内之邦联合成实体，1326—1458年')
CW(SC2, 'Helvetic Republic', 'same', 'Q206696', 'Snapshots 1803–1814 (34.4 to 40.2 thousand km²) carry the Mediation confederation under the Helvetic Republic\'s name and QID (date_check); the 1799–1802 rows are the Helvetic Republic itself (retired, S62)', '快照1803—1814年（34.4至40.2千平方公里）以海尔维第共和国之名与QID表示调停时期之邦联（date_check）；1799—1802年各行为海尔维第共和国本身（已退役，S62）')
CW(SC2, 'Swiss Confederation', 'same', 'Q39', 'Snapshots 1815–1847 (40.2 thousand km²)', '快照1815—1847年（40.2千平方公里）')
CW(SWI, 'Swiss Confederation', 'same', 'Q39', 'Snapshots 1848–2024 (40.7 to 41.2 thousand km²)', '快照1848—2024年（40.7至41.2千平方公里）')

# ------------------------------------------------------------------ 10. flags (§7c)
for pid, s, e, f, ev_, en, zh, cert, nen, nzh, src in [
        (HUN, 1848, 1849, 'Flag of Hungary (1848-1849, 1867-1869).svg', 'official', 'Red-white-green tricolour of Hungary', '匈牙利红白绿三色旗', 'probable',
         'The tricolour made the national flag by Act XXI of 1848 and used by the revolutionary government (enwiki "Flag of Hungary"; Flags of the World). The medieval banners (the Árpád stripes, the royal arms) were royal standards and are not recorded.',
         '依1848年第二十一号法律定为国旗之三色旗，革命政府所用（英文维基“匈牙利国旗”；世界旗帜网）。中世纪诸旗帜（阿尔帕德条纹、王室纹章）为王室旗帜，不予记录。', W + ';' + FOTWH),
        (AUS, 1804, 1867, 'Flag of the Habsburg Monarchy.svg', 'attested', 'Black-yellow flag of Austria', '奥地利黑黄旗', 'probable',
         'The black-yellow bicolour approved as the civil flag of the Austrian Empire and used as its national flag (enwiki "Flag of the Habsburg monarchy"; Flags of the World). Earlier black-yellow banners with the eagle and the red-white-red colours of the archduchy were dynastic and are not recorded.',
         '获准为奥地利帝国民用旗并作国旗使用之黑黄双色旗（英文维基“哈布斯堡君主国旗帜”；世界旗帜网）。此前饰鹰之黑黄旗与大公国之红白红色为王朝旗帜，不予记录。', W + ';' + FOTWA),
        (SWI, 1848, '', 'Flag of Switzerland.svg', 'attested', 'Flag of Switzerland', '瑞士国旗', 'probable',
         'The white cross on red used as the federal flag from 1848 (unofficially) and adopted by law on 12 December 1889 (WorldStatesmen; enwiki "Flag of Switzerland").',
         '红底白十字，自1848年起（非正式）作联邦旗，1889年12月12日依法采用（WorldStatesmen；英文维基“瑞士国旗”）。', W + ';' + WSCH)]:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=ev_, source=src, name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. records (exclusions.csv)
XR = []
def X(**kw):
    XR.append(d.add_exclusion(region_id=CE, **kw))
X(name_en='Principality of Upper Hungary', name_zh='上匈牙利公国', start=1682, end=1685, start_precision='exact', end_precision='exact', outcome='i2_t1', related_polity_id=OTT, source=W,
  reason_en='Tested (S230 C084; D2 a): Imre Thököly, leader of the kuruc rising, was invested by Mehmed IV with an ahdname as ruler of the northern counties (19 November 1682) for an annual tribute of 20,000 gold pieces; he fought as the sultan\'s vassal at the siege of Vienna (1683), and his war and diplomacy followed the Porte\'s, which arrested him for negotiating with Leopold I (October 1685), ending the principality (I2 T1: another state conducted its foreign relations and war). Cliopatria "Principality of Upper Hungary" (1683–1686, 65.9 thousand km²). Under D2 b it is a polity 1682–1685.',
  reason_zh='经检验（S230 C084；D2 a）：库鲁茨起义领袖特克伊·伊姆雷受穆罕默德四世以敕书封为北部诸州之统治者（1682年11月19日），岁贡金币20,000枚；其以苏丹封臣身份参与维也纳之围（1683年），战与和皆从奥斯曼，奥斯曼因其与利奥波德一世议和而将之逮捕（1685年10月），公国遂亡（I2 T1：其外交与战争由他国主持）。Cliopatria“Principality of Upper Hungary”（1683—1686年，65.9千平方公里）。若取D2 b则为1682—1685年之政权。')
X(name_en='Principality of Neuchâtel', name_zh='纳沙泰尔公国', start=1504, end=1848, start_precision='exact', end_precision='exact', outcome='i5_v3', related_polity_id=OSC, source=W,
  reason_en='Tested (S230 C070; R4 a; D5 a): an associate of the Confederacy with its own estates and council of state, under absentee princes (Orléans-Longueville 1504–1707, the kings of Prussia 1707–1806 and 1814–1848, Berthier 1806–1814), protected by its combourgeoisies with Bern, Lucerne, Fribourg and Solothurn; it made no war or treaty of its own, stayed neutral in its princes\' wars and from 1815 was at once a Swiss canton and a Prussian principality, until the republican revolution (1 March 1848). Under D5 b it is a polity 1707–1806 in personal union with Prussia.',
  reason_zh='经检验（S230 C070；R4 a；D5 a）：邦联之盟邦，自有等级会议与国务会议，由远居之亲王统治（奥尔良-隆格维尔家族1504—1707年，普鲁士国王1707—1806年及1814—1848年，贝尔蒂埃1806—1814年），凭与伯尔尼、卢塞恩、弗里堡及索洛图恩之市民同盟受保护；不自行作战或缔约，于其亲王之战争中保持中立，1815年起兼为瑞士之州与普鲁士公国，至共和革命（1848年3月1日）止。若取D5 b则为1707—1806年与普鲁士共主邦联之政权。')
X(name_en='Lesser associates of the Swiss Confederacy', name_zh='瑞士邦联之次要盟邦', start=1451, end=1798, start_precision='circa', end_precision='exact', outcome='i5_v3', related_polity_id=OSC, source=W,
  reason_en='Tested (S230 C066; R4 a): the prince-abbey of St. Gallen (associate 1451) under its four protecting cantons, which fought the Toggenburg War (1712) on the Catholic side; the town of St. Gallen (1454); Biel, subject to the prince-bishop of Basel; Mulhouse (1515–1798, then annexed by France); and the village republic of Gersau under the protection of the forest cantons: none made its own war or treaties for about 25 years outside the Confederacy\'s (I5 v1.12 step 2).',
  reason_zh='经检验（S230 C066；R4 a）：圣加仑亲王修道院（1451年为盟邦）受四保护州庇护，于托根堡战争（1712年）中站在天主教一方；圣加仑城（1454年）；比尔，从属于巴塞尔亲王主教；米卢斯（1515—1798年，其后为法国吞并）；以及受森林三州保护之格尔绍村共和国：皆无约25年于邦联之外自行作战或缔约（I5 v1.12第2步）。')
X(name_en='Associates that were estates of the Empire (Rottweil, the Prince-Bishopric of Basel)', name_zh='身为帝国等级之盟邦（罗特韦尔、巴塞尔亲王主教国）', start=1463, end=1798, start_precision='exact', end_precision='exact', outcome='filter', related_polity_id=HRE, source=W,
  reason_en='S230 C066 (R1 a, R4 a): the imperial city of Rottweil (associate 1463/1519–1632) and the Prince-Bishopric of Basel (allied with the Catholic cantons 1579, 1655) remained estates of the Holy Roman Empire without an electoral vote: cut by the HRE filter.',
  reason_zh='S230 C066（R1 a，R4 a）：帝国城市罗特韦尔（1463/1519—1632年为盟邦）与巴塞尔亲王主教国（1579、1655年与天主教诸州结盟）仍为无选侯票之神圣罗马帝国等级：为神圣罗马帝国筛选所排除。')
X(name_en='Thirteen cantons of the Old Swiss Confederacy', name_zh='旧瑞士邦联之十三州', start=1291, end=1798, start_precision='exact', end_precision='exact', outcome='i5_v3', related_polity_id=OSC, source=W,
  reason_en='S230 C056 (R4 a, standards v1.54): Uri, Schwyz, Unterwalden, Lucerne, Zurich, Glarus, Zug, Bern, Fribourg, Solothurn, Basel, Schaffhausen and Appenzell were members of the Confederacy (I5 v1.12 step 2): their separate acts — Bern\'s conquest of Vaud (1536), Zurich\'s alliance with Austria in the Old Zurich War (1440–1446) — fell within the federal pacts or were civil wars of the confederation, and the Diet acted for all.',
  reason_zh='S230 C056（R4 a，标准v1.54）：乌里、施维茨、翁特瓦尔登、卢塞恩、苏黎世、格拉鲁斯、楚格、伯尔尼、弗里堡、索洛图恩、巴塞尔、沙夫豪森与阿彭策尔为邦联之成员（I5 v1.12第2步）：其各自行动——伯尔尼征服沃州（1536年）、旧苏黎世战争中苏黎世与奥地利结盟（1440—1446年）——皆在联邦盟约之内或属邦联内战，由联邦议会代表全体。')
X(name_en='Prince-Bishopric of Sion (episcopal Valais)', name_zh='锡永亲王主教国（主教治下之瓦莱）', start=999, end=1634, start_precision='circa', end_precision='exact', outcome='filter', related_polity_id=HRE, source=W + ';' + HLSJ,
  reason_en='Tested with the Valais (S230 C080; D4 a): from Rudolph III of Burgundy\'s grant of the county (c. 999) the bishops of Sion ruled the Upper Valais as counts and prefects of the Empire, a prince-bishopric without an electoral vote (HRE filter, R1 a), with the tithings increasingly sharing power in the Landrat; the Republic of the Seven Tithings counts from the bishop\'s renunciation of the Carolina (1634). Under D4 b the Valais is one polity from 1475 with the prince-bishops as heads.',
  reason_zh='随瓦莱一并检验（S230 C080；D4 a）：自勃艮第鲁道夫三世授予伯爵领（约999年）起，锡永主教以帝国伯爵兼长官身份统治上瓦莱，为无选侯票之亲王主教国（神圣罗马帝国筛选，R1 a），诸区于地方议会中渐分其权；七区共和国自主教放弃“卡罗林”特许状（1634年）起算。若取D4 b则瓦莱自1475年起为一政权，以亲王主教为首脑。')
assert XR == ['X0944', 'X0945', 'X0946', 'X0947', 'X0948', 'X0949'], XR

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: the HRE and Bohemia (S231), Poland (S232–S233), Bavaria and the Rhenish electorates (S234), Saxony and Prussia (S235);
# rubric §5: the Dutch Republic, the United Kingdom 1816–1870.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
LE = g('C', 'Limited evidence; runic script and steppe metalwork.', '证据有限；如尼文字与草原金属工艺。')
RT = {}
RT[HUN] = [
    CC(g('C', 'Pastoral economy; plunder and tribute from the raids.', '游牧经济；劫掠所得与贡赋。'), g('A', 'Mounted archers raided from Spain to Constantinople; crushed the Bavarians at Pressburg (907).', '骑射手劫掠远至西班牙与君士坦丁堡；普雷斯堡大败巴伐利亚人（907年）。'), LE, TC,
       g('C', 'Grand prince with tribal chiefs (gyula, horka).', '大公与部落首领（久洛、霍尔卡）共治。'), OC),
    CC(g('C', 'Settled farming spreading; the raid tribute ended.', '定居农耕扩展；劫掠贡赋断绝。'), g('C', 'Raids ended after the Lechfeld.', '莱希费尔德之败后劫掠终止。'), g('C', 'First Christian missions; Pannonhalma abbey (996).', '最早之基督教传教；潘诺恩哈尔姆修道院（996年）。'), TC,
       g('B', 'Géza crushed rival chiefs and built a princely domain.', '格扎压服敌对首领，建立大公领地。'), OC),
    CC(g('C', 'Royal estates and salt; coinage from Stephen I.', '王室庄园与盐；伊什特万一世始铸币。'), g('B', 'Repelled the German invasions (1030, 1051–1052); took Croatia.', '击退德意志入侵（1030、1051—1052年）；取克罗地亚。'), g('B', 'Bishoprics, Latin learning and Stephen\'s Admonitions.', '主教区、拉丁学术与伊什特万之《训诫》。'), TC,
       g('B', 'County system and the laws of Stephen and Ladislaus.', '州郡制度与伊什特万、拉斯洛之法典。'), OC),
    CC(g('B', 'Béla III\'s revenues rivalled the French king\'s; salt and silver.', '贝拉三世之岁入可比法王；盐与银。'), g('B', 'Wars for Croatia, Dalmatia and Galicia.', '争夺克罗地亚、达尔马提亚与加利西亚之战。'), g('B', 'Gesta Hungarorum; Romanesque and early Gothic churches.', '《匈牙利人事迹》；罗马式与早期哥特式教堂。'), TC,
       g('B', 'Béla III\'s chancery; the Golden Bull (1222).', '贝拉三世之文书院；金玺诏书（1222年）。'), OC),
    CC(g('C', 'Recovery after the Mongol devastation; new chartered towns.', '蒙古浩劫后之恢复；新特许城镇。'), g('C', 'Lost at Muhi; won the Marchfeld with Rudolf (1278).', '穆希之败；与鲁道夫共胜马希菲尔德（1278年）。'), OC,
       g('B', 'Stone castles built across the kingdom after 1241.', '1241年后全国兴建石堡。'), g('D', 'Barons and oligarchs eroded royal power.', '男爵与寡头侵蚀王权。'), g('D', 'Mongol massacres and famine killed a large share of the people.', '蒙古屠戮与饥荒致大量人口死亡。')),
    CC(g('A', 'Kremnica gold, about a third of Europe\'s output; the gold florin.', '克雷姆尼察金矿，约占欧洲产量三分之一；金弗罗林。'), g('B', 'Louis I\'s Neapolitan and Balkan campaigns.', '路易一世之那不勒斯与巴尔干远征。'), g('B', 'Pécs university (1367); the Illuminated Chronicle.', '佩奇大学（1367年）；《彩绘编年史》。'), TC,
       g('B', 'Charles I curbed the oligarchs; the honor office system.', '查理一世压制寡头；职田制度。'), OC),
    CC(g('B', 'Mining towns and trade; Buda grew.', '矿业城镇与贸易；布达扩展。'), g('C', 'Defeated at Nicopolis; held the southern border.', '尼科波利斯战败；守住南境。'), g('B', 'Sigismund\'s Buda palace; the first Hungarian Bible translation.', '西吉斯蒙德之布达宫；首部匈牙利语圣经译本。'), TC,
       g('C', 'Barons\' leagues and a king often abroad.', '男爵同盟；国王常居国外。'), OC),
    CC(g('C', 'War disrupted trade; mining continued.', '战争扰乱贸易；采矿延续。'), g('A', 'Hunyadi\'s long campaign (1443) and the relief of Belgrade (1456).', '匈雅提之长征（1443年）与解贝尔格莱德之围（1456年）。'), OC, TC,
       g('D', 'Double election, civil war and regency.', '双重选举、内战与摄政。'), OC),
    CC(g('B', 'Extraordinary taxes funded the state; mining.', '特别税支撑国家；采矿。'), g('A', 'The Black Army took Vienna (1485) and Moravia and held the Ottomans.', '黑军攻取维也纳（1485年）与摩拉维亚，抵御奥斯曼。'), g('A', 'Bibliotheca Corviniana; the Renaissance at Buda.', '科尔维纳图书馆；布达之文艺复兴。'),
       g('B', 'Renaissance building; printing at Buda (1473).', '文艺复兴建筑；布达印刷（1473年）。'), g('A', 'Matthias\'s central treasury and royal judiciary.', '马加什之中央财库与王室司法。'), OC),
    CC(g('C', 'Royal revenues collapsed; the nobles kept the taxes.', '王室岁入崩溃；贵族截留赋税。'), g('D', 'Lost Belgrade (1521) and the army at Mohács.', '失贝尔格莱德（1521年），莫哈奇全军覆没。'), g('B', 'Werbőczy\'s Tripartitum (1514); the Bakócz chapel.', '韦尔伯齐《三部法典》（1514年）；巴科茨礼拜堂。'), TC,
       g('D', 'Weak kings; the Dózsa revolt crushed.', '君主孱弱；镇压多饶起义。'), g('D', 'Perpetual serfdom imposed after 1514.', '1514年后强加永久农奴制。')),
    CC(g('C', 'Cattle exports to the west; a war economy.', '向西方出口牛只；战争经济。'), g('C', 'Border fortresses: Eger (1552), Szigetvár (1566).', '边境要塞：埃格尔（1552年）、锡盖特堡（1566年）。'), g('B', 'Protestant printing; Balassi\'s poetry; the Károli Bible (1590).', '新教印刷；鲍拉希之诗；卡罗伊圣经（1590年）。'), TC,
       g('D', 'Kingdom split three ways; governed from Vienna.', '王国三分；由维也纳治理。'), g('D', 'Ottoman wars depopulated the plain.', '奥斯曼战争使平原人口凋零。')),
    CC(g('C', 'Cattle and Tokaj wine trade.', '牛只与托卡伊葡萄酒贸易。'), g('C', 'Border warfare; Miklós Zrínyi\'s campaigns.', '边境战争；兹里尼·米克洛什之征战。'), g('B', 'Pázmány\'s Counter-Reformation; Nagyszombat university (1635).', '帕兹马尼之反宗教改革；特尔纳瓦大学（1635年）。'), TC,
       g('C', 'Diet and counties kept the estates\' constitution.', '议会与州保持等级宪制。'), OC),
    CC(g('C', 'Resettlement of the plain; agrarian exports.', '平原再殖；农产品出口。'), g('C', 'Hussars in the Habsburg wars; no army of its own.', '骠骑兵参与哈布斯堡诸战；无本国军队。'), g('B', 'Baroque churches; Esterházy patronage of Haydn.', '巴洛克教堂；埃斯泰尔哈齐家族资助海顿。'), TC,
       g('C', 'Diet and counties against Joseph II\'s centralisation.', '议会与州抵制约瑟夫二世之集权。'), g('C', 'The Urbarium (1767) fixed serf dues.', '地亩册（1767年）规定农奴负担。')),
    CC(g('B', 'Grain boom; the Chain Bridge and Danube steamships.', '谷物繁荣；链子桥与多瑙河汽船。'), g('C', 'No separate army; the noble levy of 1809.', '无独立军队；1809年贵族起兵。'), g('B', 'Language reform; the Hungarian Academy (1825); Vörösmarty and Petőfi.', '语言改革；匈牙利科学院（1825年）；弗勒什马尔蒂与裴多菲。'), TC,
       g('C', 'Reform diets under Viennese censorship.', '维也纳审查下之改革议会。'), OC),
    CC(g('C', 'Kossuth banknotes; a war economy.', '科苏特纸币；战争经济。'), g('B', 'The Honvéd army beat Austria in the spring campaign of 1849.', '国民军于1849年春季战役击败奥地利。'), g('B', 'Petőfi; the free press of March 1848.', '裴多菲；1848年3月之新闻自由。'), TC,
       g('B', 'April Laws: a responsible ministry and an elected diet.', '四月法律：责任内阁与民选议会。'), g('B', 'Emancipation of the serfs (1848).', '解放农奴（1848年）。'))]
RT[AUS] = [
    CC(g('B', 'Tyrolean silver and Fugger finance; Danube trade.', '蒂罗尔白银与富格尔金融；多瑙河贸易。'), g('C', 'Lost Vienna to Matthias (1485); Maximilian\'s Landsknechts.', '维也纳失于马加什（1485年）；马克西米利安之雇佣步兵。'), g('B', 'Vienna humanists; Dürer\'s work for Maximilian.', '维也纳人文学者；丢勒为马克西米利安所作。'),
       g('B', 'Innsbruck armourers and artillery.', '因斯布鲁克之铠甲与火炮。'), g('B', 'Maximilian\'s Hofkammer and administrative reforms.', '马克西米利安之宫廷财务署与行政改革。'), OC),
    CC(g('B', 'Mining and trade; Habsburg credit.', '采矿与贸易；哈布斯堡信贷。'), g('B', 'Held Vienna (1529) and the Hungarian frontier.', '守住维也纳（1529年）与匈牙利边境。'), g('A', 'Rudolf II\'s Prague: Kepler, Brahe and mannerist art.', '鲁道夫二世之布拉格：开普勒、第谷与风格主义艺术。'),
       g('B', 'Kepler\'s laws of planetary motion published at Prague (1609).', '开普勒于布拉格发表行星运动定律（1609年）。'), g('B', 'Aulic Council and Court War Council (1556).', '帝国宫廷参事院与宫廷军事会议（1556年）。'), OC),
    CC(g('C', 'War taxes and the coin debasement of 1619–1623.', '战争税与1619—1623年之劣币。'), g('B', 'White Mountain; Wallenstein\'s armies.', '白山之战；华伦斯坦之军。'), g('B', 'Counter-Reformation baroque.', '反宗教改革之巴洛克。'), TC,
       g('C', 'Forced re-Catholicisation of the hereditary lands.', '世袭领地之强制再天主教化。'), g('D', 'War and the expulsion of Protestants.', '战争与驱逐新教徒。')),
    CC(g('C', 'Recovery; mercantilist projects.', '恢复；重商主义规划。'), g('A', 'Relief of Vienna (1683) and the reconquest of Hungary (Zenta, 1697).', '解维也纳之围（1683年）与收复匈牙利（1697年森塔之战）。'), g('B', 'High baroque in Vienna.', '维也纳之盛期巴洛克。'), TC,
       g('B', 'A standing army and the Hofkammer finances.', '常备军与宫廷财务署财政。'), g('C', 'The plague of 1679.', '1679年瘟疫。')),
    CC(g('B', 'Ostend Company; Trieste free port (1719).', '奥斯坦德公司；的里雅斯特自由港（1719年）。'), g('A', 'Prince Eugene\'s victories: Blenheim, Turin, Belgrade (1717).', '欧根亲王之胜：布伦海姆、都灵、贝尔格莱德（1717年）。'), g('A', 'Fischer von Erlach and Hildebrandt: the Karlskirche, the Belvedere.', '菲舍尔·冯·埃拉赫与希尔德布兰特：卡尔教堂、美景宫。'), TC,
       g('B', 'The Pragmatic Sanction bound the lands together.', '国事诏书将诸领连为一体。'), OC),
    CC(g('B', 'Cameralist manufactures; an internal customs union.', '官房学派之手工工场；内部关税同盟。'), g('B', 'Lost Silesia but beat Prussia at Kolin (1757).', '失西里西亚，惟于科林击败普鲁士（1757年）。'), g('A', 'Gluck and Haydn; Schönbrunn.', '格鲁克与海顿；美泉宫。'), TC,
       g('A', 'Haugwitz\'s Directorium, the cadastre and the army reform.', '豪格维茨之总署、地籍与军制改革。'), g('B', 'General School Ordinance (1774); limits on labour dues.', '普通学校条例（1774年）；限制徭役。')),
    CC(g('B', 'Internal tolls abolished; manufactures.', '废除内部关税；手工工场。'), g('C', 'Beaten by France (Campo Formio 1797, Marengo 1800).', '败于法国（1797年坎波福尔米奥、1800年马伦戈）。'), g('S', 'Mozart and Haydn at Vienna created the classical style that defines Western music.', '莫扎特与海顿于维也纳创立定义西方音乐之古典风格。'), TC,
       g('A', 'Josephinism: toleration, serf patents and a unified bureaucracy.', '约瑟夫主义：宽容、农奴特许令与统一官僚体系。'), g('B', 'Personal serfdom abolished (1781); the General Hospital (1784).', '废除人身农奴制（1781年）；维也纳总医院（1784年）。')),
    CC(g('C', 'War, inflation and state bankruptcy (1811).', '战争、通胀与国家破产（1811年）。'), g('B', 'Lost Austerlitz and Wagram; won Aspern; shared Leipzig.', '奥斯特里茨与瓦格拉姆之败；阿斯珀恩之胜；共胜莱比锡。'), g('A', 'Beethoven\'s Vienna.', '贝多芬之维也纳。'), TC,
       g('B', 'The General Civil Code (1811).', '普通民法典（1811年）。'), OC),
    CC(g('B', 'Early railways (1837); Bohemian textiles.', '早期铁路（1837年）；波希米亚纺织业。'), g('B', 'Radetzky held Italy; the Confederation\'s leading power.', '拉德茨基守意大利；德意志邦联之主导强国。'), g('A', 'Schubert, the Biedermeier and the Burgtheater.', '舒伯特、毕德麦雅风格与城堡剧院。'),
       g('B', 'Vienna Polytechnic (1815); the first railways.', '维也纳理工学院（1815年）；最早之铁路。'), g('B', 'Metternich\'s stable but repressive police state.', '梅特涅稳定而压制之警察国家。'), OC),
    CC(g('C', 'Revolution disrupted trade.', '革命扰乱贸易。'), g('B', 'Radetzky won Custoza and Novara; Hungary crushed with Russian help.', '拉德茨基胜于库斯托扎与诺瓦拉；借俄国之助镇压匈牙利。'), g('B', 'Grillparzer; the free press of 1848.', '格里尔帕策；1848年新闻自由。'), TC,
       g('C', 'Constituent Reichstag; the March Constitution never applied.', '制宪帝国议会；三月宪法未曾实施。'), g('B', 'Peasant emancipation (1848).', '农民解放（1848年）。')),
    CC(g('B', 'Customs union with Hungary; railways and banks.', '与匈牙利之关税同盟；铁路与银行。'), g('C', 'Lost Lombardy at Solferino (1859).', '索尔费里诺之战失伦巴第（1859年）。'), g('B', 'The Ringstrasse begun (1857).', '环城大道开工（1857年）。'),
       g('B', 'The Semmering railway (1854).', '塞默灵铁路（1854年）。'), g('B', 'Bach\'s centralised bureaucracy and gendarmerie.', '巴赫之集权官僚与宪兵。'), OC),
    CC(g('B', 'Industrial growth; the Creditanstalt.', '工业增长；信贷银行。'), g('C', 'Lost to Prussia at Königgrätz (1866).', '柯尼希格雷茨败于普鲁士（1866年）。'), g('B', 'Vienna Opera; Johann Strauss.', '维也纳歌剧院；约翰·施特劳斯。'),
       g('B', 'Railway and engineering works.', '铁路与工程建设。'), g('C', 'Reichsrat suspended; the Compromise negotiated.', '帝国议会中止；谈判折衷方案。'), OC)]
RT[OSC] = [
    CC(g('C', 'Alpine pastoral economy; Gotthard transit.', '阿尔卑斯畜牧经济；圣哥达过境贸易。'), g('B', 'Defeated the Habsburgs at Morgarten (1315).', '于莫尔加滕击败哈布斯堡（1315年）。'), OC, TC, g('C', 'Valley communes under Landsgemeinden.', '全民大会治理之谷地公社。'), OC),
    CC(g('B', 'Urban trade; mercenary pay.', '城市贸易；雇佣兵饷。'), g('A', 'Pike infantry beat Austria (Sempach) and Burgundy (Grandson, Morat, Nancy).', '长矛步兵击败奥地利（森帕赫）与勃艮第（格朗松、穆尔滕、南锡）。'), OC, TC,
       g('C', 'Diet with common bailiwicks; the Priests\' Charter (1370).', '议会与共管辖区；《教士宪章》（1370年）。'), OC),
    CC(g('B', 'Mercenary contracts with France and the Pope.', '与法国及教宗之雇佣契约。'), g('A', 'Won the Swabian War and Novara (1513); lost Marignano (1515).', '赢得施瓦本战争与诺瓦拉之战（1513年）；败于马里尼亚诺（1515年）。'), g('A', 'Zwingli\'s Reformation; Basel printing, Erasmus and Holbein.', '茨温利之宗教改革；巴塞尔印刷、伊拉斯谟与霍尔拜因。'),
       g('B', 'Basel printing presses.', '巴塞尔印刷业。'), g('C', 'Stans Covenant; a Diet split by faith.', '施坦斯协定；因信仰分裂之议会。'), OC),
    CC(g('B', 'Huguenot crafts; textiles and banking.', '胡格诺派手工业；纺织与银行。'), g('C', 'Neutral abroad; Bern took Vaud (1536).', '对外中立；伯尔尼取沃州（1536年）。'), g('B', 'Bullinger\'s Zurich and Reformed theology.', '布林格之苏黎世与归正宗神学。'), TC,
       g('C', 'Diet paralysed by the confessional blocs.', '议会因教派集团而瘫痪。'), OC),
    CC(g('B', 'Textile putting-out industry.', '纺织外包工业。'), g('C', 'Peasants\' War and Villmergen; armed neutrality (the Defensionale).', '农民战争与菲尔梅根；武装中立（联防条例）。'), g('B', 'Merian\'s Topographia; baroque abbeys (Einsiedeln).', '梅里安之《地志》；巴洛克修道院（艾因西德伦）。'), TC,
       g('C', 'Patrician oligarchies; the Peasants\' War crushed.', '贵族寡头；镇压农民战争。'), OC),
    CC(g('A', 'Watchmaking, cotton and banking: among Europe\'s most industrial regions.', '制表、棉纺与银行：欧洲工业化程度最高地区之一。'), g('C', 'Swiss regiments abroad; no war at home.', '瑞士雇佣团驻外；本土无战事。'), g('A', 'The Bernoullis, Euler, Haller and Pestalozzi.', '伯努利家族、欧拉、哈勒与裴斯泰洛齐。'),
       g('B', 'Bernoulli and Euler mathematics; Swiss watch technology.', '伯努利与欧拉之数学；瑞士制表技术。'), g('C', 'Patrician rule in the cities; subject lands.', '城市贵族统治；属地。'), g('B', 'High literacy; Pestalozzi\'s schools.', '识字率高；裴斯泰洛齐之学校。'))]
RT[SC2] = [
    CC(g('C', 'The Continental System hurt trade.', '大陆封锁打击贸易。'), g('D', 'Troop levies for Napoleon (the Berezina).', '为拿破仑征兵（别列津纳河）。'), g('B', 'Pestalozzi\'s institute at Yverdon.', '裴斯泰洛齐于伊韦尔东之学校。'), TC, g('C', 'Act of Mediation; self-governing cantons.', '《调停法》；各州自治。'), OC),
    CC(g('B', 'Textile mechanisation; tourism begins.', '纺织机械化；旅游业兴起。'), g('C', 'Permanent neutrality recognised (1815).', '永久中立获承认（1815年）。'), g('B', 'Geneva science (de Candolle); the Romantic Alps.', '日内瓦科学（德康多勒）；浪漫主义之阿尔卑斯。'),
       g('B', 'Mechanised spinning mills.', '机械纺纱厂。'), g('C', 'Patrician restoration; a weak Diet.', '贵族复辟；议会软弱。'), OC),
    CC(g('A', 'Cotton, watches and silk: among Europe\'s most industrialised economies.', '棉纺、钟表与丝绸：欧洲工业化程度最高之经济体之一。'), g('C', 'The brief Sonderbund War (November 1847).', '短暂之分离联盟战争（1847年11月）。'), g('B', 'Universities of Zurich (1833) and Bern (1834).', '苏黎世大学（1833年）与伯尔尼大学（1834年）。'),
       g('B', 'Escher Wyss engineering works.', '埃舍尔·维斯机械厂。'), g('B', 'Liberal cantonal constitutions.', '自由派州宪法。'), g('B', 'Cantonal school laws; broad literacy.', '州教育法；普遍识字。'))]
RT[SWI] = [
    CC(g('A', 'Railways, banks (Credit Suisse 1856), watch and textile exports.', '铁路、银行（1856年瑞士信贷）、钟表与纺织品出口。'), g('C', 'Armed neutrality.', '武装中立。'), g('B', 'The Red Cross committee founded at Geneva (1863).', '红十字委员会于日内瓦创立（1863年）。'),
       g('B', 'Federal Polytechnic (1855).', '联邦理工学院（1855年）。'), g('A', 'Federal constitution; a stable collegial government.', '联邦宪法；稳定之合议制政府。'), g('B', 'Free primary schooling.', '免费初等教育。')),
    CC(g('A', 'Chemicals, machinery and banking; the Gotthard railway (1882).', '化工、机械与银行；圣哥达铁路（1882年）。'), g('C', 'Militia army; neutral.', '民兵军；中立。'), g('B', 'Burckhardt and Keller; international unions at Bern.', '布克哈特与凯勒；国际联盟机构设于伯尔尼。'),
       g('A', 'Einstein\'s papers at Bern (1905); Brown Boveri electrical engineering.', '爱因斯坦于伯尔尼之论文（1905年）；布朗勃法瑞电气工程。'), g('A', 'Referendum (1874) and popular initiative (1891).', '全民公投（1874年）与人民创制（1891年）。'), g('B', 'Federal Factory Act (1877).', '联邦工厂法（1877年）。')),
    CC(g('A', 'Banking and precision industry through both wars.', '两次大战期间之银行与精密工业。'), g('B', 'Armed neutrality and the national redoubt.', '武装中立与国家堡垒。'), g('B', 'The League of Nations at Geneva; Jung and Le Corbusier.', '国际联盟设于日内瓦；荣格与柯布西耶。'),
       g('A', 'Pharmaceutical research; Paul Müller\'s DDT (1939).', '制药研究；保罗·穆勒之滴滴涕（1939年）。'), g('A', 'Proportional representation (1919); concordance.', '比例代表制（1919年）；协和民主。'), g('B', 'The peace agreement in industry (1937).', '工业和平协定（1937年）。')),
    CC(g('A', 'Among the highest incomes in the world; banking and pharmaceuticals.', '收入居世界前列；银行与制药。'), g('C', 'Neutral militia army.', '中立之民兵军。'), g('A', 'Geneva as the UN\'s European seat; Dürrenmatt and Giacometti.', '日内瓦为联合国欧洲总部；迪伦马特与贾科梅蒂。'),
       g('A', 'CERN at Geneva, where the World Wide Web was invented (1989).', '日内瓦之欧洲核子研究中心，万维网于此发明（1989年）。'), g('A', 'The magic formula and direct democracy.', '“神奇公式”与直接民主。'), g('A', 'Old-age pension (1948); top human development.', '养老保险（1948年）；人类发展水平居前。')),
    CC(g('A', 'Global finance and pharmaceuticals; top competitiveness rankings.', '全球金融与制药；竞争力排名居前。'), g('C', 'Neutral; a small army.', '中立；小规模军队。'), g('A', 'Geneva diplomacy; Art Basel.', '日内瓦外交；巴塞尔艺术展。'),
       g('A', 'First in the Global Innovation Index; ETH research.', '全球创新指数居首；联邦理工学院研究。'), g('A', 'Stable direct democracy; low corruption.', '稳定之直接民主；廉洁。'), g('A', 'High life expectancy and universal health insurance.', '预期寿命高；全民医疗保险。'))]
RT[GEN] = [
    CC(g('B', 'Printing and refugee crafts.', '印刷与难民手工业。'), g('C', 'Survived Savoyard attacks; repulsed the Escalade.', '抵御萨伏依；击退攀城之役。'), g('S', 'Calvin\'s Institutes and Academy spread Reformed Christianity to Scotland, the Netherlands and America.', '加尔文之《基督教要义》与学院将归正宗传至苏格兰、尼德兰与美洲。'),
       g('B', 'Geneva printing presses.', '日内瓦印刷业。'), g('B', 'Ecclesiastical Ordinances and the Consistory.', '《教会法规》与宗教法庭。'), g('B', 'Consistory poor relief and schooling.', '宗教法庭之济贫与教育。')),
    CC(g('A', 'Watchmaking, banking and gilding.', '制表、银行与镀金业。'), g('C', 'Garrison and walls; no war.', '驻军与城墙；无战事。'), g('B', 'Protestant refuge and the Academy.', '新教避难所与学院。'), g('B', 'Watch and clock making.', '钟表制造。'), g('C', 'Oligarchy of the Little Council.', '小议会之寡头统治。'), g('B', 'Literacy and poor relief.', '识字与济贫。')),
    CC(g('A', 'Watchmaking employed a third of the men; banking for France.', '制表业雇用三分之一男子；为法国提供金融。'), g('C', 'Foreign troops restored order (1782).', '外国军队恢复秩序（1782年）。'), g('A', 'Rousseau\'s Social Contract; Voltaire at Ferney.', '卢梭之《社会契约论》；伏尔泰居费尔奈。'),
       g('B', 'Saussure\'s Alpine science.', '索绪尔之阿尔卑斯科学。'), g('C', 'Civil strife of citizens, burghers and natives.', '公民、市民与土著之内争。'), g('B', 'High literacy; public parks.', '识字率高；公共园林。')),
    CC(g('C', 'French embargo and crisis.', '法国禁运与危机。'), g('D', 'No defence against France.', '无力抵御法国。'), OC, TC, g('D', 'The Genevan Terror and revolutionary tribunals.', '日内瓦恐怖与革命法庭。'), g('C', 'Equal rights for all inhabitants (1792).', '全体居民平权（1792年）。')),
    CC(g('C', 'Recovery after the annexation.', '吞并后之恢复。'), g('D', 'Austrian troops; no army of its own.', '奥地利驻军；无本国军队。'), OC, TC, g('C', 'The old councils restored.', '恢复旧议会。'), OC)]
RT[LEA] = [
    CC(g('C', 'Alpine transit trade and Valtellina wine.', '阿尔卑斯过境贸易与瓦尔泰利纳葡萄酒。'), g('C', 'Held the Valtellina; mercenaries for France.', '守住瓦尔泰利纳；为法国提供雇佣兵。'), g('B', 'Ilanz Articles; the Romansh New Testament (1560).', '伊兰茨条款；罗曼什语新约（1560年）。'), TC,
       g('B', 'Communal democracy with referendums of the communes.', '公社公决之公社民主。'), OC),
    CC(g('D', 'War and occupation closed the passes.', '战争与占领阻断山口贸易。'), g('D', 'Occupied by Austria, Spain and France in turn.', '先后为奥地利、西班牙与法国占领。'), OC, TC, g('D', 'Faction war; Jenatsch\'s murders.', '派系战争；耶纳奇之谋杀。'), g('D', 'Massacre, plague and famine.', '屠杀、瘟疫与饥荒。')),
    CC(g('C', 'Transit trade and wine; Salis wealth.', '过境贸易与葡萄酒；萨利斯家族之财富。'), g('C', 'Neutral.', '中立。'), OC, TC, g('C', 'Family factions dominated the communes.', '家族派系操纵诸公社。'), OC),
    CC(g('D', 'Lost the Valtellina revenues.', '失去瓦尔泰利纳岁入。'), g('D', 'Occupied by Austria, then by France.', '先后为奥地利与法国占领。'), OC, TC, g('D', 'Pro-French and pro-Austrian factions.', '亲法与亲奥派系。'), OC)]
RT[VAL] = [CC(g('C', 'Simplon transit; Stockalper\'s trade empire.', '辛普朗过境贸易；施托卡尔珀之商业帝国。'), g('C', 'Neutral; mercenaries abroad.', '中立；海外雇佣兵。'), OC, TC, g('C', 'Landrat of the tithings; subject Lower Valais.', '诸区之地方议会；下瓦莱为属地。'), OC)]
RT[RAK] = [CC(g('D', 'Copper money inflated; war devastation.', '铜币贬值；战争破坏。'), g('B', 'Kuruc armies held most of Hungary (1704–1706).', '库鲁茨军控制匈牙利大部（1704—1706年）。'), g('B', 'Rákóczi\'s Confessions; kuruc songs.', '拉科齐之《忏悔录》；库鲁茨歌谣。'), TC,
              g('C', 'Senate and economic council; the Ónod dethronement.', '元老院与经济委员会；奥诺德废黜。'), g('D', 'Plague and war (1708–1711).', '瘟疫与战争（1708—1711年）。'))]
RSRC = {HUN: W + ';' + THU, AUS: W + ';' + TAU, OSC: W + ';' + WSCH, SC2: W + ';' + WSCH, SWI: W + ';' + WSCH, GEN: W + ';' + HLSG, LEA: W + ';' + HLSD, VAL: W + ';' + HLSJ, RAK: W + ';' + HNM}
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
print('adds:', GEN, LEA, VAL, RAK, 'records:', XR)
