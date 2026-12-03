"""S229 — S3-G08-B2: the Kingdom of Sweden, Norway from 1814, Finland, the Kingdom of Iceland and Iceland; G08 close.
Legacy polities checked, re-phased and sourced: Sweden (P00432), the Kingdom of Norway 1814– (P00947; gap 10 June 1940 – November 1944,
S227 R4 a revised), Finland (P01069), the Kingdom of Iceland (P01080) and Iceland (P01109). Records: the Grand Duchy of Finland (S227 R3 a,
i2_t1); under D1 a Gotland (i5_v3) and under D2 a the dukes' realm of 1310–1318 (i5_v1). Fetch fix from S228 (wikidata on P02029–P02030,
enwiki on P02028–P02030). PROPOSED 2026-11-19 (S229). Report notes/sessions/2026-11-19-S229-G08-B2.md. Template: changes/S228_G08_B1.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Gotland (S227 C020; R2 a): 'a' recorded i5_v3: the Gutnish assembly made the island's law and its merchants' peace with Henry the Lion
     (1161) and Novgorod, but war and the levy belonged to the Swedish king, to whom Gotland paid tribute and owed ships from at least c. 890
     (Wulfstan: "subject to the Svear") | 'b' a polity c. 1161–1288 (the Artlenburg charter to Magnus III's settlement of the civil war), tier A.
  D2 The dukes' realm 1310–1318 (S227 C026): 'a' recorded i5_v1: Eric and Valdemar held their shares of the kingdom from the crown by the
     peace of Helsingborg (1310), under Birger as king, without a succession of their own (both died in 1318; Eric's son was elected to the
     whole kingdom in 1319): a phase of Sweden's civil war | 'b' a polity 1310–1318 (Eric's composite duchy with its own wars and treaties).

Run from the repo root:  python changes/S229_G08_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S229')
DATE = '2026-11-19'
W = 'enwiki'
NE = 'reg.north_europe'
CLIO = 'cliopatria'
SWE, NORW, FIN, ISK, ISL = 'P00432', 'P00947', 'P01069', 'P01080', 'P01109'
LEG = [SWE, NORW, FIN, ISK, ISL]
NOR_MED, ICE_CW, DEN = 'P00356', 'P00401', 'P00409'
RUS, USSR, GRE, HRE, UK, USA_, PLC = 'P00600', 'P01087', 'P01073', 'P00338', 'P00859', 'P00895', 'P00804'
TAG = ('S3-G08-B2 (S229): ', 'S3-G08-B2（S229）：')

# ------------------------------------------------------------------ 0. fetch fix (S228 fetch, 2026-11-19): enwiki only for an article about the polity itself
for pid in ('P02029', 'P02030'):
    d.set_polity(pid, wikidata='', source=W)
for pid in ('P02028', 'P02029', 'P02030'):
    d.set_polity(pid, enwiki='', source=W)
d._note('fetch_fix', 'P02028;P02029;P02030', 'S228 fetch: fetch_wikidata.py stored person items (Q881222 Gyrd and Gnupa, Q879088 Björn at Haugi) and found a list '
        'redirect for P02028; wikidata cleared and enwiki emptied (no article about these kingdoms; enwiki only for an article about the polity itself)', W)

# ------------------------------------------------------------------ sources
(HIST_SE, LEX_SE, RIKSDAG_GOV, REGJ_KONGE, REGJ_FORST, SNL_PM, VN_GOV, PRES_FI, ARCH_FI, ARCH_IS, ALTH_RAD, AP_HARALD, RIKSDAG_2026,
 PEEL_GUTA, ELLMERS_ARTL, NSTN_JANMAYEN, SVALBARD_MUS, UWP_FINNMARK, NEMOSKVA_GDF, CAMB_GDF, LEX_SE_HIST) = (
    'historiska_swedish_monarchs', 'lex_sveriges_regenter', 'riksdagen_regeringar_1876', 'regjeringen_konge_1814', 'regjeringen_forstestatsrad',
    'snl_norges_statsministre', 'valtioneuvosto_governments', 'presidentti_former_presidents', 'archontology_finland_hos', 'archontology_iceland_hos',
    'althingi_radherrar_1904', 'ap_harald_v_2026', 'riksdagen_pm_vote_2026', 'peel_guta_lag_2009', 'ellmers_artlenburg', 'nstn_jan_mayen_2016',
    'svalbard_museum_ww2', 'uwp_liberation_finnmark', 'nemoskva_grand_duchy_2023', 'cambridge_asee_finland', 'lex_sveriges_historie_800_1523')
for args in [
        (HIST_SE, 'Swedish History Museum (historiska.se), "List of Swedish monarchs" (read with the web fetch tool)', 'https://historiska.se/en/list-of-swedish-monarchs/', DATE,
         'Read: the Munsö, Stenkil, Sverker and Erik, Folkung (Bjälbo) lines, the union rulers, native kings and regents (riksföreståndare) 1389–1523, '
         'and the houses from Vasa to Bernadotte, with reign years (Birger jarl 1248–1266, Mats Kettilmundsson 1318–1319, Kol and Burislev 1167–1173, '
         'the Oxenstierna, Tott, Vasa and Trolle regents of 1448–1512).'),
        (LEX_SE, 'Den Store Danske (lex.dk), "Sveriges regenter" (read through a search extract)', 'https://lex.dk/Sveriges_regenter', DATE,
         'Search extract: a list of Swedish kings, ruling queens and regents (rigsforstandere) with their years, from Erik Sejrssæl (d. c. 995) and Olof Skötkonung (c. 995–c. 1022).'),
        (LEX_SE_HIST, 'Den Store Danske (lex.dk), "Sveriges historie 800–1523" (read through a search extract)', 'https://lex.dk/Sveriges_historie_800-1523', DATE,
         'Search extract: the oldest known rulers are Erik Sejrssæl (d. c. 995) and Olof Skötkonung (995–1021/1022, on coins); Birger jarl, de facto regent, '
         'had his son Valdemar made king (1250); in 1306 Birger was captured by his brothers (Håtuna) and released only when he recognised Erik and Valdemar as regents.'),
        (RIKSDAG_GOV, 'Sveriges riksdag (riksdagen.se), "Tidigare regeringsbildningar och statsministrar" (read through a search extract); regeringen.se, "Statsministerämbetet" (2026)',
         'https://www.riksdagen.se/sv/sa-funkar-riksdagen/demokrati/regeringsbildning-hosten-2021/', DATE,
         'Search extracts: since 1876 Sweden has had 35 prime ministers and 53 governments, listed with their years (De Geer d.ä. 1876–1880, Posse 1880–1883 …); '
         'the office was created on 20 March 1876 by a reform of the Instrument of Government of 1809.'),
        (REGJ_KONGE, 'Government of Norway (regjeringen.no), "Norway\'s Monarch since 1814" (read through search extracts)',
         'https://www.regjeringen.no/en/the-government/previous-governments/historiske-artikler/offices/the-establishing-of-the-norwegian-state/norways-monarch-since-1814/id449228', DATE,
         'Search extracts: Prince Christian Frederik regent 19 February – 19 May 1814; King Christian Frederik 19 May – 10 October 1814 (abdication accepted 4 November); '
         'Carl XIII 4 November 1814 – 5 February 1818; Carl XIV Johan to 8 March 1844; Oscar I to 8 July 1859; Carl XV to 18 September 1872; Oscar II to 7 June 1905 '
         '(the Storting declared he had ceased to act as king; he renounced the throne 26 October 1905); Haakon VII 18 November 1905 – 21 September 1957; Olav V to 17 January 1991.'),
        (REGJ_FORST, 'Government of Norway (regjeringen.no), "Førstestatsråd i Christiania (Oslo) 1814–1873" and "Statsrådet under unionen med Sverige" (read through search extracts)',
         'https://www.regjeringen.no/no/om-regjeringa/tidligere-regjeringer-og-historie/historiske-artikler/embeter/forstestatsrad-1814-1873/id426159/', DATE,
         'Search extracts: from 1814 to 1873 Norway\'s prime minister sat with the Norwegian section of the council in Stockholm; when there was no statholder (1829–1836, '
         '1856–1861) or in his absence, the senior councillor in Christiania led the government as first minister; Frederik Stang was first minister from 1861 and became '
         'prime minister in Christiania when the statholder\'s office was abolished (1873).'),
        (SNL_PM, 'Store norske leksikon, "Liste over Norges statsministre" (read through a search extract)', 'https://snl.no/Liste_over_Norges_statsministre', DATE,
         'Search extract: the heads of the Norwegian government from 1814 to the present; until 1873 the head of government was the chairman of the government (in Stockholm the prime minister).'),
        (VN_GOV, 'Finnish Government (valtioneuvosto.fi), "Governments and ministers" database (read through search extracts)', 'https://valtioneuvosto.fi/en/governments-and-ministers/governments', DATE,
         'Search extracts: every government since 1917 with its prime minister and dates, from Svinhufvud (Chairman of the Senate, 27.11.1917 – 27.5.1918) and Paasikivi; '
         'e.g. Kallio IV 7.10.1936 – 15.2.1937.'),
        (PRES_FI, 'Office of the President of the Republic of Finland (presidentti.fi), "Former Presidents of the Republic of Finland" (read through search extracts)', 'https://presidentti.fi/en/former-presidents', DATE,
         'Search extracts: Ståhlberg 1919–1925, Relander 1925–1931, Svinhufvud 1931–1937, Kallio 1937–1940, Ryti 1940–1944, Mannerheim 1944–1946 … ; the two regents '
         'Svinhufvud and Mannerheim before the first president (verkkouutiset.fi).'),
        (ARCH_FI, 'Archontology.org, "Finland: Heads of State: 1919–2024" (read through a search extract)', 'https://archontology.org/nations/finland/00_1919_td_s.php', DATE,
         'Search extract: Ståhlberg 26 July 1919 – 1 March 1925; Relander 1 March 1925 – 1 March 1931; Svinhufvud 1 March 1931 – 1 March 1937; Ryti 19/21 December 1940 – '
         '1 August 1944; Mannerheim 4 August 1944 – 4 March 1946.'),
        (ARCH_IS, 'Archontology.org, "Iceland: Heads of State: 1944–2025" (read through a search extract)', 'https://archontology.org/nations/iceland/00_1944_td_s.php', DATE,
         'Search extract: Sveinn Björnsson 17 June 1944 – 25 January 1952; Ásgeir Ásgeirsson 1 August 1952 – 31 July 1968; Kristján Eldjárn 1968–1980; Vigdís Finnbogadóttir '
         '1980–1996; Ólafur Ragnar Grímsson 1996–2016; Guðni Th. Jóhannesson 2016–2024; Halla Tómasdóttir from 1 August 2024.'),
        (ALTH_RAD, 'Alþingi (althingi.is), "Ráðherrar og ráðuneyti frá 1904", and Stjórnarráð Íslands (stjornarradid.is), "Sögulegt yfirlit" and "Ráðherrabústaðir" (read through search extracts)',
         'https://www.stjornarradid.is/raduneyti/forsaetisraduneytid/sogulegt-yfirlit/', DATE,
         'Search extracts: Jón Magnússon formed the first Icelandic cabinet in 1917 and was the first to bear the title of prime minister; the prime ministers Jón Þorláksson '
         '1926–27, Tryggvi Þórhallsson 1927–32, Ásgeir Ásgeirsson 1932–34 and Hermann Jónasson 1934–42; the list of ministers and cabinets since 1904 is kept by the Althing.'),
        (AP_HARALD, 'Associated Press (via NPR, OPB and others), "Norway\'s King Harald V dies at 89 and his son becomes King Haakon VIII", 28 August 2026; The Local Norway, succession timeline',
         'https://www.opb.org/article/2026/08/28/norway-s-king-harald-v-dies-at-89-and-his-son-becomes-king-haakon-viii/', DATE,
         'Search extracts: Harald V died at Rikshospitalet, Oslo, at 06:35 on 28 August 2026; he had reigned since 17 January 1991; his son succeeded automatically and took the name Haakon VIII.'),
        (RIKSDAG_2026, 'Sveriges riksdag, "No to Elisabeth Thand Ringqvist (Cen) as Prime Minister" (3 November 2026), with Reuters and The Local reports of 17 September – 16 November 2026',
         'https://www.riksdagen.se/en/news/articles/2026/nov/3/no-to-elisabeth-thand-ringqvist-cen-as-prime_cms6afacb7c-be00-432a-b75e-37e169872323en/', DATE,
         'Search extracts: after the election of 13 September 2026 (176–173 seats for the centre-left bloc) Ulf Kristersson asked to be dismissed (17 September) and leads a '
         'caretaker government; the Riksdag rejected Magdalena Andersson (15 October) and Elisabeth Thand Ringqvist (3 November); the Speaker then asked Kristersson to explore a government.'),
        (PEEL_GUTA, 'C. Peel (ed. and trans.), Guta lag and Guta saga: the law and history of the Gotlanders (Viking Society for Northern Research, 2009), introduction (read through search extracts)',
         'https://www.vsnrweb-publications.org.uk/', DATE,
         'Search extracts (S227): Gotland had its own law and administrative system and was more or less independent, keeping its provincial law until 1645; the Guta saga '
         'describes a voluntary agreement with the Swedish king: a fixed tribute and seven ships for the levy, in return for his peace.'),
        (ELLMERS_ARTL, 'D. Ellmers, "Wie verlässlich ist das Artlenburg-Privileg überliefert?", Hansische Geschichtsblätter (read through search extracts)', 'https://journals.ub.uni-frankfurt.de/', DATE,
         'Search extracts (S227): the privilege of 1161, by which Henry the Lion confirmed peace and rights between the Germans and the Gotlanders, is genuine in substance.'),
        (NSTN_JANMAYEN, 'Norwegian SciTech News (NTNU), on Jan Mayen in the Second World War (2016; read through a search extract)', 'https://norwegianscitechnews.com/', DATE,
         'Search extract (S227): Jan Mayen was "the only part of the Kingdom of Norway that the exiled government in London had full control over" (a weather station with a small garrison from 1941).'),
        (SVALBARD_MUS, 'Svalbard Museum, the Second World War on Svalbard (read through a search extract)', 'https://svalbardmuseum.no/', DATE,
         'Search extract (S227): after the evacuation of 1941 and the failed landing of May 1942, a Norwegian garrison of 60–120 men held the Isfjorden area to the end of the war.'),
        (UWP_FINNMARK, 'University of Washington Press book excerpt on the liberation of Finnmark (muse.jhu.edu; read through a search extract)', 'https://muse.jhu.edu/', DATE,
         'Search extract (S227): Norwegian troops reached Kirkenes on 10 November 1944 with a military mission to re-establish civil administration in liberated East Finnmark.'),
        (NEMOSKVA_GDF, 'Interview on the Grand Duchy of Finland (nemoskva.net, 2023; read through a search extract)', 'https://nemoskva.net/', DATE,
         'Search extract (S227): the Grand Duchy had its own Diet, Senate and laws under the emperor as grand duke; foreign policy and war belonged to the empire.'),
        (CAMB_GDF, 'American Slavic and East European Review (Cambridge University Press), article on Finland\'s autonomy and Russification (read through a search extract)', 'https://www.cambridge.org/', DATE,
         'Search extract (S227): from 1899 the imperial government "had done all it could to destroy the effective autonomy" of Finland.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SPN(pid, n, src, en, zh, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=(TAG[0] + en).strip(), note_zh=(TAG[1] + zh).strip(),
               drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ vocabulary (coordinates, QIDs and zh titles from the enwiki API, 2026-11-19)
for tid, lat, lon, qid in [('place.stockholm', '59.329', '18.069', 'Q1754'), ('place.uppsala', '59.897', '17.629', 'Q433032'),
                           ('place.helsinki', '60.171', '24.938', 'Q1757'), ('place.reykjavik', '64.146', '-21.942', 'Q1764')]:
    d.set_term('places', tid, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S229)')
d.add_term('places', id='place.sigtuna', en='Sigtuna', zh='锡格蒂纳', modern_en='Sigtuna', modern_zh='锡格蒂纳', country='SWE', lat='59.617', lon='17.717', wikidata='Q3183470',
           source=W, note_en='Royal town founded c. 980 under Eric the Victorious; Olof Skötkonung\'s mint (c. 995)', note_zh='约980年胜利者埃里克时所建之王家城镇；奥洛夫·斯科特科农之铸币地（约995年）')
d.add_term('places', id='place.vaasa', en='Vaasa', zh='瓦萨', modern_en='Vaasa (Vasa)', modern_zh='瓦萨', country='FIN', lat='63.1', lon='21.617', wikidata='Q125080',
           source=W, note_en='Seat of the Finnish Senate during the civil war (January–May 1918)', note_zh='内战期间芬兰参政院所在地（1918年1—5月）')

# ------------------------------------------------------------------ 1. polities, spans and phases
d.set_polity(SWE, enwiki='Sweden', wikidata='Q34', founder_en='Eric the Victorious', founder_zh='胜利者埃里克', present_day_codes='SWE;FIN', source=W)
d.set_polity(NORW, enwiki='Norway', wikidata='Q20', founder_en='Christian Frederick', founder_zh='克里斯蒂安·弗雷德里克', source=W)
d.set_polity(FIN, enwiki='Finland', wikidata='Q33', source=W)
d.set_polity(ISK, enwiki='Kingdom of Iceland', wikidata='Q62567', source=W)
d.set_polity(ISL, enwiki='Iceland', wikidata='Q189', source=W)

# --- Kingdom of Sweden, c. 970–
S_EN = ('The kingdom of the Svear from Eric the Victorious (c. 970), whose son Olof Skötkonung (c. 995–1022) struck the first Swedish coins at Sigtuna and '
        'ruled both the Svear and the Götar (historiska.se; lex.dk). The kings at Birka of the 9th century are a polity of their own (P02030, S228 D2 a); Ring and his '
        'sons (c. 936) are not attested as Eric\'s house (§3.3). Kings were elected at the Mora stone until the Västerås hereditary settlement (1544); the rival houses '
        'of Sverker and Eric (1130–1250) and the Folkung kings follow without a break. The peace of Helsingborg (1310) divided the realm between King Birger and his '
        'brothers until 1318: a phase (D2 a, X0884). Shared kings with Norway (1319–1343, 1362–1364) and the Kalmar Union with Denmark and Norway (1397–1523) were '
        'personal unions (§3.2 v1.15; U0019, U0029): Sweden kept its own council, law and administration and was often ruled by its own regents (riksföreståndare). '
        'Gustav Vasa, regent from 1521 and king from 6 June 1523, ended the union; the Reformation followed (1527). Absolute monarchy 1680–1718 and 1772–1809; the Age '
        'of Liberty (1719–1772) and the Instrument of Government of 1809 are constitutional phases (v1.4). Finland, part of the realm from the 13th century, was ceded to '
        'Russia (1809; Grand Duchy, X0885, R3 a); Norway was in personal union with Sweden 1814–1905 (U0035). Evidence tier A (I4 v1.24): first contemporary record '
        'c. 995 (Olof\'s coins struck at Sigtuna).')
S_ZH = ('自胜利者埃里克（约970年）起之斯维阿王国；其子奥洛夫·斯科特科农（约995—1022年）于锡格蒂纳铸造首批瑞典钱币，并统治斯维阿人与约塔人（瑞典历史博物馆；《丹麦大百科》）。'
        '9世纪比尔卡诸王另为一政权（P02030，S228 D2 a）；林格及其诸子（约936年）未见属埃里克家族（§3.3）。至韦斯特罗斯世袭协议（1544年）前国王于莫拉石选立；斯韦尔克与埃里克两家'
        '（1130—1250年）及福尔孔王朝相继而无中断。赫尔辛堡和约（1310年）将王国分予比耶尔王与其诸弟至1318年：为阶段（D2 a，X0884）。与挪威共主（1319—1343、1362—1364年）及与丹麦、挪威之'
        '卡尔马联合（1397—1523年）为共主联盟（§3.2 v1.15；U0019、U0029）：瑞典保有本国参政院、法律与行政，并常由本国摄政（riksföreståndare）治理。1521年起摄政、1523年6月6日即位之'
        '古斯塔夫·瓦萨终结联合，继而宗教改革（1527年）。1680—1718年与1772—1809年为专制君主制；自由时代（1719—1772年）与1809年政府组织法时期为立宪阶段（v1.4）。13世纪起属王国之芬兰'
        '于1809年割让俄国（大公国，X0885，R3 a）；1814—1905年挪威与瑞典为共主联盟（U0035）。证据等级A（I4 v1.24）：最早同时代记载为约995年（奥洛夫于锡格蒂纳所铸钱币）。')
SPN(SWE, 1, W + ';' + HIST_SE + ';' + LEX_SE_HIST, S_EN, S_ZH, certainty='probable', start=970, end='', start_precision='circa', end_precision='')
rp(SWE, [P(970, 1060, 'Munsö kings', '蒙瑟王朝诸王',
           'From Eric the Victorious (c. 970): Olof Skötkonung\'s baptism and coinage at Sigtuna, Anund Jacob and the battle of the Helgeå (1026), until Emund the Old\'s death (1060).',
           '自胜利者埃里克（约970年）起：奥洛夫·斯科特科农受洗并于锡格蒂纳铸币，阿农德·雅各布与黑尔格河之战（1026年），至老人埃蒙德去世（1060年）止。'),
         P(1060, 1130, 'Stenkil kings and rivals', '斯滕基尔王朝诸王与争位者',
           'From Stenkil (c. 1060): pagan reaction and rival kings, Inge the Elder, the end of the temple at Uppsala, Philip and Inge the Younger, until the struggles of the 1120s.',
           '自斯滕基尔（约1060年）起：多神教反扑与诸争位之王，年长者英厄，乌普萨拉神庙之终结，菲利普与年幼者英厄，至1120年代之纷争止。'),
         P(1130, 1250, 'Houses of Sverker and Eric', '斯韦尔克与埃里克两家',
           'From Sverker the Elder (c. 1130): the alternating kings of the two houses, the archbishopric of Uppsala (1164), the crusade to Finland, until Eric XI\'s death (1250).',
           '自年长者斯韦尔克（约1130年）起：两家国王交替，乌普萨拉大主教区（1164年），芬兰十字军，至埃里克十一世去世（1250年）止。'),
         P(1250, 1319, 'Folkung kings', '福尔孔王朝诸王',
           'From Valdemar\'s election under Birger jarl (1250): Stockholm, Magnus Barnlock\'s Alsnö statute (1280), Birger and the dukes, the division of 1310 and the Nyköping Banquet (1317), until Magnus Eriksson\'s election (1319).',
           '自瓦尔德马于比耶尔伯爵治下当选（1250年）起：斯德哥尔摩，马格努斯·拉都拉斯之阿尔斯诺法令（1280年），比耶尔与诸公爵，1310年之分治与尼雪平宴会（1317年），至马格努斯·埃里克松当选（1319年）止。'),
         P(1319, 1389, 'Magnus Eriksson and Albert of Mecklenburg', '马格努斯·埃里克松与梅克伦堡的阿尔布雷克特',
           'From Magnus Eriksson\'s election (1319): the union with Norway, the Treaty of Nöteborg (1323), the national law code (c. 1350), the Black Death, Albert of Mecklenburg, until his defeat at Åsle (1389).',
           '自马格努斯·埃里克松当选（1319年）起：与挪威之联合，诺特堡条约（1323年），全国法典（约1350年），黑死病，梅克伦堡的阿尔布雷克特，至其于奥斯勒战败（1389年）止。'),
         P(1389, 1523, 'Kalmar Union and the regents', '卡尔马联合与摄政时期',
           'From Margaret\'s recognition (1389): the union kings, Engelbrekt\'s rising (1434), Charles VIII, the Sture regents, the Stockholm Bloodbath (1520), until Gustav Vasa\'s election (6 June 1523).',
           '自玛格丽特获承认（1389年）起：联合诸王，恩格尔布雷克特起义（1434年），卡尔八世，斯图雷家族摄政，斯德哥尔摩惨案（1520年），至古斯塔夫·瓦萨当选（1523年6月6日）止。'),
         P(1523, 1544, 'Gustav Vasa\'s elected kingdom', '古斯塔夫·瓦萨之选立王国',
           'From Gustav Vasa\'s election (1523): the Riksdag of Västerås and the Reformation (1527), the Count\'s Feud, Dacke\'s rising, until the crown was made hereditary (Västerås, 1544).',
           '自古斯塔夫·瓦萨当选（1523年）起：韦斯特罗斯议会与宗教改革（1527年），伯爵之争，达克起义，至王位定为世袭（韦斯特罗斯，1544年）止。'),
         P(1544, 1611, 'Hereditary Vasa kingdom', '瓦萨世袭王国',
           'From the hereditary settlement (1544): Eric XIV and the Northern Seven Years\' War, Estonia (1561), John III, Sigismund\'s union with Poland, the Uppsala synod (1593) and Charles IX, until Gustav II Adolf (1611).',
           '自世袭协议（1544年）起：埃里克十四世与北方七年战争，爱沙尼亚（1561年），约翰三世，西吉斯蒙德与波兰之联合，乌普萨拉宗教会议（1593年）与卡尔九世，至古斯塔夫二世·阿道夫（1611年）止。'),
         P(1611, 1680, 'Rise of the great power', '大国之崛起',
           'From Gustav II Adolf (1611): Ingria and Livonia, the Thirty Years\' War and Westphalia (1648), Christina, Charles X\'s wars and Roskilde (1658), until the absolutist Riksdag (1680).',
           '自古斯塔夫二世·阿道夫（1611年）起：英格里亚与立窝尼亚，三十年战争与威斯特伐利亚和约（1648年），克里斯蒂娜，卡尔十世之战争与罗斯基勒条约（1658年），至专制之议会（1680年）止。'),
         P(1680, 1718, 'Caroline absolutism', '卡尔王朝专制',
           'From the Riksdag of 1680: Charles XI\'s reduction and allotment army, Charles XII and the Great Northern War, Poltava (1709), until the king\'s death at Fredriksten (1718).',
           '自1680年议会起：卡尔十一世之收回土地与分配兵制，卡尔十二世与大北方战争，波尔塔瓦之战（1709年），至国王战死于弗雷德里克斯滕（1718年）止。'),
         P(1718, 1772, 'Age of Liberty', '自由时代',
           'From Charles XII\'s death (1718): the Instrument of Government of 1719, the peace of Nystad (1721), the Hats and Caps in the Riksdag, until Gustav III\'s coup (1772).',
           '自卡尔十二世去世（1718年）起：1719年政府组织法，尼斯塔德和约（1721年），议会中之礼帽党与便帽党，至古斯塔夫三世政变（1772年）止。'),
         P(1772, 1809, 'Gustavian absolutism', '古斯塔夫专制',
           'From Gustav III\'s coup (1772): the Act of Union and Security (1789), the Russo-Swedish War of 1788–1790, Gustav IV Adolf and the Finnish War, until the loss of Finland and the coup of 1809.',
           '自古斯塔夫三世政变（1772年）起：联合与安全法（1789年），1788—1790年俄瑞战争，古斯塔夫四世·阿道夫与芬兰战争，至失去芬兰与1809年政变止。'),
         P(1809, 1866, 'Instrument of Government of 1809', '1809年政府组织法时期',
           'From the Instrument of Government (6 June 1809): Bernadotte as crown prince, the union with Norway (1814), the liberal reforms of Charles XV, until the Riksdag of the Estates gave way (1866).',
           '自政府组织法（1809年6月6日）起：贝尔纳多特为王储，与挪威之联合（1814年），卡尔十五世之自由改革，至等级议会让位（1866年）止。'),
         P(1866, 1917, 'Bicameral Riksdag and industrialisation', '两院制议会与工业化',
           'From the Riksdag reform (1866): emigration and industry, the Social Democrats (1889), the end of the union with Norway (1905), universal male suffrage (1909), until parliamentary government (Edén, 1917).',
           '自议会改革（1866年）起：移民与工业，社会民主党（1889年），与挪威联合之终结（1905年），男子普选（1909年），至议会制政府（埃登，1917年）止。'),
         P(1917, 1975, 'Parliamentary democracy and the welfare state', '议会民主与福利国家',
           'From parliamentary government (1917): universal suffrage (1921), the Social Democratic decades under Hansson and Erlander, neutrality in the Second World War, until the new Instrument of Government took effect (1975).',
           '自议会制政府（1917年）起：普选（1921年），汉森与埃兰德之社会民主党数十年，第二次世界大战中之中立，至新政府组织法生效（1975年）止。'),
         P(1975, 1995, 'Instrument of Government of 1974', '1974年政府组织法时期',
           'From the Instrument of Government (1 January 1975), which left the king a ceremonial role: Palme\'s murder (1986), the banking crisis (1990–1994), until accession to the European Union (1995).',
           '自政府组织法（1975年1月1日）起，国王仅保留礼仪职能：帕尔梅遇刺（1986年），银行危机（1990—1994年），至加入欧洲联盟（1995年）止。'),
         P(1995, '', 'European Union member', '欧洲联盟成员国',
           'From accession to the European Union (1 January 1995): the end of non-alignment and NATO membership (2024), the caretaker government after the election of 2026.',
           '自加入欧洲联盟（1995年1月1日）起：不结盟之终结与加入北约（2024年），2026年大选后之看守政府。')],
   src=W + ';' + HIST_SE)

# --- Kingdom of Norway, 1814– (gap 10 June 1940 – November 1944)
N1_EN = ('Denmark ceded Norway to Sweden at Kiel (14 January 1814); Prince Christian Frederick declared himself regent (19 February), the assembly at Eidsvoll adopted '
         'the constitution and elected him king (17 May 1814). After the short war with Sweden and the Convention of Moss (14 August) the Storting elected Charles XIII '
         'king (4 November 1814): two kingdoms under one king, with Norway\'s own constitution, government, Storting, army and finances, and foreign affairs conducted '
         'jointly through the Swedish foreign minister (§3.2 v1.15, U0035; not I2 T1, S227 R3 a). The Storting declared the union dissolved on 7 June 1905 and '
         'elected Haakon VII (18 November 1905). The restoration of the medieval kingdom (P00356) after 277 years is a new polity (§3.3). Ends with the span on 10 June '
         '1940, when the king and government left Tromsø for London: the German occupation authority held the country (X0879), and the government in exile held only '
         'outposts without a population to govern (Jan Mayen, the Svalbard garrison: S227 R4 a revised, §3.3a). Evidence tier A (I4 v1.24).')
N1_ZH = ('丹麦于基尔将挪威割让瑞典（1814年1月14日）；克里斯蒂安·弗雷德里克亲王自立为摄政（2月19日），埃兹沃尔会议通过宪法并选其为王（1814年5月17日）。经与瑞典之短暂战争及莫斯协定'
         '（8月14日）后，议会选卡尔十三世为王（1814年11月4日）：一君二国，挪威保有本国宪法、政府、议会、军队与财政，外交经瑞典外交大臣共同处理（§3.2 v1.15，U0035；非I2 T1，S227 R3 a）。'
         '1905年6月7日议会宣布解除联合，并选哈康七世为王（1905年11月18日）。中世纪王国（P00356）于277年后之恢复为新政权（§3.3）。本时段止于1940年6月10日国王与政府离开特罗姆瑟赴伦敦：'
         '德国占领当局控制全国（X0879），流亡政府仅据有无人口可治之前哨（扬马延、斯瓦尔巴驻军：S227 R4 a修订，§3.3a）。证据等级A（I4 v1.24）。')
N2_EN = ('After a gap (1940–1944: German occupation; the government in London held no populated territory, §3.3a), Norwegian troops and a military mission to '
         're-establish civil administration entered liberated East Finnmark (Kirkenes, 10 November 1944): the same king, constitution and government, restored within '
         'four years (§3.3, S227 R4 a revised). The rest of the country was liberated in May 1945 and the government returned (7 June 1945). NATO founding member (1949); '
         'membership of the European Communities rejected in referendums (1972, 1994). Harald V died on 28 August 2026 and Haakon VIII succeeded.')
N2_ZH = ('经中断（1940—1944年：德国占领；伦敦政府未据有任何有人口之领土，§3.3a）后，挪威军队与恢复民政之军事使团进入解放之东芬马克（希尔克内斯，1944年11月10日）：同一国王、宪法与政府，'
         '于四年内恢复（§3.3，S227 R4 a修订）。全国其余地区于1945年5月解放，政府返国（1945年6月7日）。北约创始成员国（1949年）；两度公投否决加入欧洲共同体（1972、1994年）。'
         '哈拉尔五世于2026年8月28日去世，哈康八世继位。')
SPN(NORW, 1, W + ';' + REGJ_KONGE, N1_EN, N1_ZH, start=1814, end='', start_precision='exact', end_precision='')
d.add_gap(NORW, last_year=1940, resume_year=1944, source=W + ';' + NSTN_JANMAYEN + ';' + SVALBARD_MUS + ';' + UWP_FINNMARK,
          reason_en='S227 R4 a revised: German occupation 10 June 1940 – November 1944 (the exile government held only outposts)', note_en=N2_EN, note_zh=N2_ZH)
for n_, sp_, ep_ in ((1, 'exact', 'exact'), (2, 'exact', '')):
    s_ = [x for x in d.spans(NORW) if x['span_no'] == str(n_)][0]
    s_['start_precision'], s_['end_precision'], s_['certainty'] = sp_, ep_, 'probable'
rp(NORW, [P(1814, 1884, 'Union with Sweden under official government', '与瑞典联合下之官僚政府时期',
            'From the Eidsvoll constitution (1814): the union with Sweden (4 November 1814), the officials\' government and the statholders, the abolition of the statholder\'s office (1873), until parliamentary government (Sverdrup, 1884).',
            '自埃兹沃尔宪法（1814年）起：与瑞典之联合（1814年11月4日），官员政府与总督，废除总督职（1873年），至议会制政府（斯韦尔德鲁普，1884年）止。'),
          P(1884, 1905, 'Parliamentary government in the union', '联合中之议会制政府',
            'From Sverdrup\'s government (1884): parties, the consular dispute, the pure flag (1899), until the dissolution of the union (7 June 1905).',
            '自斯韦尔德鲁普政府（1884年）起：政党，领事之争，纯国旗（1899年），至联合解散（1905年6月7日）止。'),
          P(1905, 1940, 'Independent kingdom', '独立王国',
            'From the dissolution of the union (1905): Haakon VII, women\'s suffrage (1913), neutrality in the First World War, Svalbard (1925), until the German invasion and the government\'s departure (10 June 1940).',
            '自联合解散（1905年）起：哈康七世，妇女选举权（1913年），第一次世界大战中之中立，斯瓦尔巴（1925年），至德国入侵与政府出走（1940年6月10日）止。'),
          P(1944, 1972, 'Liberation, NATO and reconstruction', '解放、北约与重建',
            'From the liberation of East Finnmark (November 1944): the return of the government (1945), NATO (1949), the Labour governments of Gerhardsen, the first oil find (1969), until the referendum on the European Communities (1972).',
            '自东芬马克解放（1944年11月）起：政府返国（1945年），北约（1949年），格哈德森之工党政府，首次发现石油（1969年），至欧洲共同体公投（1972年）止。'),
          P(1972, '', 'Oil state and welfare state', '石油国家与福利国家',
            'From the referendum of 1972: North Sea oil and the petroleum fund (1990), the second rejection of the European Union (1994), the 22 July attacks (2011), Haakon VIII (2026).',
            '自1972年公投起：北海石油与石油基金（1990年），第二次否决欧洲联盟（1994年），7·22袭击（2011年），哈康八世（2026年）。')],
   src=W + ';' + REGJ_KONGE)

# --- Finland, 1917–
F_EN = ('Finland, from the Senate\'s declaration of independence (6 December 1917; recognised by Soviet Russia on 4 January 1918). The Grand Duchy (1809–1917, X0885) failed '
        'I2 T1 under the Russian emperor (S227 R3 a; recorded in this batch). Civil war January–May 1918, the White Senate governing from Vaasa (the Red government, '
        'X0876, I3). Until the Constitution Act of 17 July 1919 the form of state was unsettled: supreme power lay with the Senate and the Parliament, then with the '
        'regents Svinhufvud (May–December 1918) and Mannerheim; Frederick Charles of Hesse, elected king (9 October 1918), renounced the crown (14 December 1918) without '
        'reigning (a phase, S53 D11). Republic from 1919. The Winter War (1939–1940), the Continuation War (1941–1944) and the Lapland War (1944–1945) left the state and '
        'its government in place; the Allied Control Commission (1944–1947) supervised the armistice: not a gap (T2). EU member 1995, NATO 2023. Evidence tier A (I4 v1.24).')
F_ZH = ('芬兰，自参政院宣布独立（1917年12月6日；1918年1月4日获苏俄承认）起。大公国（1809—1917年）于俄国皇帝治下不符I2 T1（S227 R3 a；本批次记录）。1918年1—5月内战，白军参政院'
        '于瓦萨施政（红色政府，X0876，I3）。至1919年7月17日宪法前国体未定：最高权力先属参政院与议会，继属摄政斯温胡武德（1918年5—12月）与曼纳海姆；当选国王之黑森的弗里德里希·卡尔'
        '（1918年10月9日）未即位即放弃王位（1918年12月14日）（阶段，S53 D11）。1919年起为共和国。冬季战争（1939—1940年）、继续战争（1941—1944年）与拉普兰战争（1944—1945年）中国家与政府'
        '均存续；盟国管制委员会（1944—1947年）监督停战：非中断（T2）。1995年加入欧盟，2023年加入北约。证据等级A（I4 v1.24）。')
SPN(FIN, 1, W + ';' + VN_GOV, F_EN, F_ZH, start=1917, end='', start_precision='exact', end_precision='')
rp(FIN, [P(1917, 1919, 'Independence, civil war and regency', '独立、内战与摄政',
           'From the declaration of independence (6 December 1917): the civil war (1918), the regency and the elected king who never reigned, until the Constitution Act (17 July 1919).',
           '自宣布独立（1917年12月6日）起：内战（1918年），摄政与未即位之当选国王，至宪法（1919年7月17日）止。'),
         P(1919, 1939, 'Interwar republic', '两次大战间之共和国',
           'From the Constitution Act (1919): Ståhlberg, the Treaty of Tartu (1920), the Åland settlement (1921), prohibition, the Lapua movement and the Mäntsälä rebellion (1932), until the Winter War (30 November 1939).',
           '自宪法（1919年）起：斯托尔贝里，塔尔图条约（1920年），奥兰协议（1921年），禁酒，拉普阿运动与门察莱叛乱（1932年），至冬季战争（1939年11月30日）止。'),
         P(1939, 1944, 'Wars with the Soviet Union', '与苏联之战争',
           'From the Soviet attack (1939): the Winter War and the Moscow Peace (1940), the Continuation War beside Germany (1941–1944), until the Moscow Armistice (19 September 1944).',
           '自苏联进攻（1939年）起：冬季战争与莫斯科和约（1940年），与德国并肩之继续战争（1941—1944年），至莫斯科停战（1944年9月19日）止。'),
         P(1944, 1956, 'Armistice and the Paasikivi line', '停战与巴锡基维路线',
           'From the armistice (1944): the Lapland War, the Allied Control Commission, war reparations, the Paris peace (1947) and the treaty with the USSR (1948), until Kekkonen\'s presidency (1956).',
           '自停战（1944年）起：拉普兰战争，盟国管制委员会，战争赔款，巴黎和约（1947年）与对苏条约（1948年），至凯科宁就任总统（1956年）止。'),
         P(1956, 1982, 'Kekkonen era', '凯科宁时代',
           'From Kekkonen\'s election (1956): neutrality and the Soviet relationship, industrialisation and the welfare state, EFTA association (1961), the CSCE in Helsinki (1975), until his resignation (1982).',
           '自凯科宁当选（1956年）起：中立与对苏关系，工业化与福利国家，联系EFTA（1961年），赫尔辛基欧安会（1975年），至其辞职（1982年）止。'),
         P(1982, 1995, 'Koivisto era and the end of the Cold War', '科伊维斯托时代与冷战结束',
           'From Koivisto\'s presidency (1982): the end of the Soviet Union and of the 1948 treaty (1992), the depression of the early 1990s, until accession to the European Union (1995).',
           '自科伊维斯托就任总统（1982年）起：苏联与1948年条约之终结（1992年），1990年代初之经济萧条，至加入欧洲联盟（1995年）止。'),
         P(1995, '', 'European Union member', '欧洲联盟成员国',
           'From accession to the European Union (1 January 1995): the euro (1999/2002), the constitution of 2000 (a parliamentary system), NATO membership (4 April 2023).',
           '自加入欧洲联盟（1995年1月1日）起：欧元（1999/2002年），2000年宪法（议会制），加入北约（2023年4月4日）。')],
   src=W + ';' + VN_GOV)

# --- Kingdom of Iceland, 1918–1944
K_EN = ('Kingdom of Iceland, a sovereign state in personal union with Denmark under the Danish–Icelandic Act of Union (1 December 1918). Denmark conducted its foreign '
        'affairs on its behalf as agent (Act of Union art. 7: treaties did not bind Iceland without its consent; I2 T1 "not T1", S62). After the German occupation of '
        'Denmark the Althing assumed the king\'s powers (10 April 1940) and named Sveinn Björnsson regent (17 June 1941); the British occupation (10 May 1940; American '
        'forces by agreement from 1941) left the Icelandic government in office. Ends at the proclamation of the republic (17 June 1944), P01109. Evidence tier A (I4 v1.24).')
K_ZH = ('冰岛王国，依丹麦—冰岛联合法（1918年12月1日）与丹麦共主之主权国家。丹麦以代理人身份为其办理外交（联合法第7条：条约未经冰岛同意不约束冰岛；I2 T1“非T1”，S62）。德国占领丹麦后，'
        '阿尔庭接掌国王权力（1940年4月10日）并任命斯韦因·比约恩松为摄政（1941年6月17日）；英国占领（1940年5月10日；1941年起依协议由美军驻守）未改冰岛政府之在任。止于共和国宣告（1944年6月17日），P01109。证据等级A（I4 v1.24）。')
SPN(ISK, 1, W + ';' + ALTH_RAD, K_EN, K_ZH, start=1918, end=1944, start_precision='exact', end_precision='exact')
rp(ISK, [P(1918, 1940, 'Kingdom under the Act of Union', '联合法下之王国',
           'From the Act of Union (1 December 1918): the Supreme Court (1920), the Althing\'s millennium (1930), the depression and the Progressive governments, until the German occupation of Denmark (April 1940).',
           '自联合法（1918年12月1日）起：最高法院（1920年），阿尔庭千年纪念（1930年），经济萧条与进步党政府，至德国占领丹麦（1940年4月）止。'),
         P(1940, 1944, 'Occupation and the regency', '占领与摄政',
           'From the Althing\'s assumption of the royal power (10 April 1940): the British and American occupation, the regent Sveinn Björnsson (1941), the referendum of May 1944, until the republic (17 June 1944).',
           '自阿尔庭接掌王权（1940年4月10日）起：英美占领，摄政斯韦因·比约恩松（1941年），1944年5月公投，至共和国（1944年6月17日）止。')],
   src=W + ';' + ALTH_RAD)

# --- Iceland (republic), 1944–
L_EN = ('Republic of Iceland, proclaimed at Þingvellir on 17 June 1944 after the referendum of May 1944 ended the union with Denmark. The British and American '
        'occupation (1940–1945, by agreement from 1941) left the Icelandic government in place: not a gap. NATO founding member (1949) without armed forces of its own; '
        'the defence agreement with the United States (1951–2006); EEA member (1994). Evidence tier A (I4 v1.24).')
L_ZH = ('冰岛共和国，1944年5月公投终结与丹麦之联合后，于1944年6月17日在辛格韦德利宣告成立。英美占领（1940—1945年，1941年起依协议）未改冰岛政府之在任：非中断。北约创始成员国（1949年），'
        '无本国军队；与美国之防务协定（1951—2006年）；欧洲经济区成员（1994年）。证据等级A（I4 v1.24）。')
SPN(ISL, 1, W + ';' + ARCH_IS, L_EN, L_ZH, start=1944, end='', start_precision='exact', end_precision='')
rp(ISL, [P(1944, 1958, 'Early republic', '共和国初期',
           'From the proclamation (17 June 1944): the American base question, NATO (1949), the defence agreement (1951), the Marshall Plan, until the first Cod War (1958).',
           '自宣告成立（1944年6月17日）起：美军基地问题，北约（1949年），防务协定（1951年），马歇尔计划，至第一次鳕鱼战争（1958年）止。'),
         P(1958, 1976, 'Cod Wars', '鳕鱼战争时期',
           'From the 12-mile limit and the first Cod War (1958): the Westman Islands eruption (1973), the 200-mile limit, until the last Cod War ended (Oslo agreement, 1976).',
           '自12海里界限与第一次鳕鱼战争（1958年）起：韦斯特曼纳群岛火山喷发（1973年），200海里界限，至最后一次鳕鱼战争结束（奥斯陆协议，1976年）止。'),
         P(1976, 1994, 'Fisheries state', '渔业国家',
           'From the end of the Cod Wars (1976): Vigdís Finnbogadóttir (1980), the fishing quota system (1984), the Reykjavík summit (1986), until the European Economic Area (1994).',
           '自鳕鱼战争结束（1976年）起：维格迪丝·芬博加多蒂尔（1980年），渔业配额制度（1984年），雷克雅未克峰会（1986年），至欧洲经济区（1994年）止。'),
         P(1994, 2008, 'European Economic Area and the banking boom', '欧洲经济区与银行业扩张',
           'From the EEA (1994): Schengen (2001), privatised banks expanding abroad, the end of the American base (2006), until the banking collapse (October 2008).',
           '自欧洲经济区（1994年）起：申根（2001年），私有化银行向海外扩张，美军基地撤离（2006年），至银行崩溃（2008年10月）止。'),
         P(2008, '', 'Crisis and recovery', '危机与复苏',
           'From the banking collapse (2008): the EU application (2009–2015), tourism and recovery, the Reykjanes eruptions (from 2021), Kristrún Frostadóttir\'s government (2024).',
           '自银行崩溃（2008年）起：申请加入欧盟（2009—2015年），旅游与复苏，雷恰内斯火山喷发（2021年起），克里斯特伦·弗罗斯塔多蒂尔政府（2024年）。')],
   src=W + ';' + ARCH_IS)

# ------------------------------------------------------------------ 2. names
NAMES = [(SWE, 'official', 'Kingdom of Sweden', '瑞典王国', '', '', W, 'Konungariket Sverige', '瑞典语国名'),
         (SWE, 'historiographic', 'Swedish Empire', '瑞典帝国', '1611', '1721', W, 'Stormaktstiden, "the Era of Great Power", in Swedish historiography', '瑞典史学称“大国时代”（Stormaktstiden）')]
for pid, typ, en, zh, s, e, src, nen, nzh in NAMES:
    if any(r['polity_id'] == pid and r['name_type'] == typ and r['name_en'] == en for r in d.t['polity_names']):
        continue
    d.add_name(pid, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
LEG_RIDS = {r['ruler_id'] for pid in LEG for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基'), acting='false'):
    if rid and zh is None:
        zh = row(rid)['name_zh']
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=(ep if e != '' else ('unknown' if ep == 'unknown' else '')), is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
MON, RIV, EFF, REG, HS, HG = 'monarch', 'rival_claimant', 'effective_ruler', 'regent', 'head_of_state', 'head_of_government'
KING, QUEEN, EARL, REGT, PMS, PMZ, PRES = 'title.king', 'title.queen', 'title.earl', 'title.regent_shezheng', 'title.prime_minister_shouxiang', 'title.prime_minister', 'title.president'
T = 'true'
C = 'circa'
EX = 'exact'

# --- Kingdom of Sweden: monarchs and regents (enwiki "List of Swedish monarchs"; Swedish History Museum list)
LS = ('enwiki "List of Swedish monarchs"; Swedish History Museum, "List of Swedish monarchs"', '英文维基“瑞典君主列表”；瑞典历史博物馆“瑞典君主列表”')
SS = W + ';' + HIST_SE
for rid, en, zh, s, e, ti, ro, sp, ep, cert, ae, az, xe, xz in [
        ('R007326', 'Eric the Victorious', None, 970, 995, KING, MON, C, C, 'probable', '', '', 'c. 970–c. 995; the first king of whom anything definite is known (lex.dk: d. c. 995)', '约970—约995年；首位有确切记载之国王（《丹麦大百科》：约995年卒）'),
        ('R007327', 'Olof Skötkonung', None, 995, 1022, KING, MON, C, C, 'probable', '', '', 'c. 995–1022; first coins at Sigtuna, king of the Svear and the Götar', '约995—1022年；于锡格蒂纳铸首批钱币，斯维阿人与约塔人之王'),
        ('R007328', 'Anund Jacob', None, 1022, 1050, KING, MON, C, C, 'probable', '', '', 'c. 1022–c. 1050', '约1022—约1050年'),
        ('R007329', 'Emund the Old', None, 1050, 1060, KING, MON, C, EX, 'probable', '', '', 'c. 1050–1060; last of the House of Munsö', '约1050—1060年；蒙瑟家族末王'),
        ('R007330', 'Stenkil', None, 1060, 1066, KING, MON, C, EX, 'probable', '', '', 'c. 1060–1066 (Adam of Bremen); two pretenders named Eric fought over the throne after his death', '约1060—1066年（不来梅的亚当）；其死后两位名为埃里克之觊觎者争位'),
        ('R007331', 'Halsten', None, 1067, 1070, KING, MON, C, C, 'disputed', '', '', 'Stenkil\'s son; 1067–1070 and perhaps 1079–1081 (historiska.se); enwiki c. 1066–1068', '斯滕基尔之子；1067—1070年，或1079—1081年复位（瑞典历史博物馆）；英文维基约1066—1068年'),
        ('R007332', 'Anund from Russia', None, 1070, 1075, KING, MON, C, C, 'disputed', 'Anund Gårdske', '加尔兹克的阿农德', 'elected after Halsten\'s deposition, recorded only by Adam of Bremen; 1070–1075 (historiska.se), enwiki c. 1068–1076', '哈尔斯滕被废后当选，仅见于不来梅的亚当；1070—1075年（瑞典历史博物馆），英文维基约1068—1076年'),
        ('', 'Håkan the Red', '红发霍坎', 1070, 1079, KING, MON, C, C, 'disputed', 'Håkan Röde', '霍坎·罗德', '1070–1079 (historiska.se); enwiki "1070s (?)"', '1070—1079年（瑞典历史博物馆）；英文维基“1070年代（?）”'),
        ('R007333', 'Inge the Elder', None, 1079, 1105, KING, MON, C, C, 'probable', 'Inge I', '英厄一世', 'Stenkil\'s son; 1079–1105 (historiska.se), enwiki c. 1078–1112, expelled for some years by Blot-Sweyn', '斯滕基尔之子；1079—1105年（瑞典历史博物馆），英文维基约1078—1112年，曾为血祭斯韦恩逐出数年'),
        ('', 'Sweyn', '斯韦恩', 1081, 1083, KING, RIV, C, C, 'disputed', 'Blot-Sven', '血祭斯韦恩', 'Blot-Sweyn, a pagan usurper for three years in the 1080s (historiska.se; enwiki c. 1081–1083)', '血祭斯韦恩，1080年代篡位三年之多神教徒（瑞典历史博物馆；英文维基约1081—1083年）'),
        ('R007334', 'Philip', None, 1105, 1118, KING, MON, C, EX, 'probable', 'Philip Halstensson', '菲利普·哈尔斯滕松', 'Halsten\'s son; 1105–1118 (historiska.se), enwiki c. 1100–1118, at first co-ruler with Inge the Elder', '哈尔斯滕之子；1105—1118年（瑞典历史博物馆），英文维基约1100—1118年，初与年长者英厄共治'),
        ('R007335', 'Inge the Younger', None, 1110, 1125, KING, MON, C, C, 'probable', 'Inge II', '英厄二世', 'Halsten\'s son; 1110–1125, co-ruler with Philip to 1118 (historiska.se; enwiki c. 1118–1125/1130)', '哈尔斯滕之子；1110—1125年，1118年前与菲利普共治（瑞典历史博物馆；英文维基约1118—1125/1130年）'),
        ('', 'Ragnvald Knaphövde', '拉格瓦尔德·克纳普赫夫德', 1125, 1126, KING, MON, C, C, 'disputed', '', '', 'briefly king in the 1120s, killed by the Västergötland men (Västgötalagen)', '1120年代短暂为王，为西约特兰人所杀（《西约特兰法》）'),
        ('R007336', 'Magnus I the Strong', None, 1125, 1130, KING, RIV, C, C, 'disputed', 'Magnus Nilsson', '马格努斯·尼尔松', 'Danish prince, a claimant in Götaland in the 1120s (Saxo; status disputed)', '丹麦王子，1120年代于约塔兰称王（萨克索；地位存疑）'),
        ('R007337', 'Sverker I the Elder', None, 1130, 1156, KING, MON, C, EX, 'probable', 'Sverker I', '斯韦尔克一世', 'c. 1130 – 25 December 1156 (murdered)', '约1130年—1156年12月25日（遇害）'),
        ('R007338', 'Eric the Holy', None, 1157, 1160, KING, MON, C, EX, 'probable', 'Eric IX', '埃里克九世', 'c. 1157 – 18 May 1160 (historiska.se from 1150)', '约1157年—1160年5月18日（瑞典历史博物馆作1150年起）'),
        ('R007339', 'Charles VII', None, 1157, 1167, KING, MON, C, EX, 'probable', 'Charles Sverkersson', '卡尔·斯韦尔克松', 'king in Västergötland from c. 1157, of all Sweden 1161 – 12 April 1167', '约1157年起为西约特兰之王，1161年—1167年4月12日为全瑞典之王'),
        ('R007340', 'Magnus II', None, 1160, 1161, KING, MON, EX, EX, 'probable', 'Magnus Henriksson', '马格努斯·亨里克松', '18 May 1160 – 1161, after murdering Eric IX', '1160年5月18日—1161年，弑埃里克九世后'),
        ('R007341', 'Canute I', None, 1167, 1196, KING, MON, EX, EX, 'probable', 'Knut Eriksson', '克努特·埃里克松', '12 April 1167 – 1196', '1167年4月12日—1196年'),
        ('', 'Kol', '科尔', 1167, 1173, KING, RIV, C, C, 'disputed', '', '', 'with Burislev, son of Sverker I, rival king in Östergötland 1167–1173 (historiska.se; enwiki "1170s")', '与布里斯列夫同为斯韦尔克一世之子，1167—1173年东约特兰之对立王（瑞典历史博物馆；英文维基“1170年代”）'),
        ('', 'Burislev', '布里斯列夫', 1167, 1173, KING, RIV, C, C, 'disputed', 'Boleslaw', '博莱斯瓦夫', 'with Kol, rival king 1167–1173 (historiska.se)', '与科尔同为1167—1173年之对立王（瑞典历史博物馆）'),
        ('R007342', 'Sverker II the Younger', None, 1196, 1208, KING, MON, EX, EX, 'probable', 'Sverker II', '斯韦尔克二世', '1196–1208, deposed after the battle of Lena', '1196—1208年，莱纳之战后被废'),
        ('R007343', 'Eric the Survivor', None, 1208, 1216, KING, MON, EX, EX, 'probable', 'Eric X', '埃里克十世', '1208 – 10 April 1216', '1208年—1216年4月10日'),
        ('R007344', 'John I', None, 1216, 1222, KING, MON, EX, EX, 'probable', 'John Sverkersson', '约翰·斯韦尔克松', '10 April 1216 – 10 March 1222', '1216年4月10日—1222年3月10日'),
        ('R007345', 'Eric the Lisp and Lame', None, 1222, 1229, KING, MON, EX, EX, 'probable', 'Eric XI', '埃里克十一世', 'first reign, March 1222 – 1229 (deposed)', '第一次在位，1222年3月—1229年（被废）'),
        ('R007346', 'Canute II the Tall', None, 1229, 1234, KING, MON, EX, EX, 'probable', 'Canute II', '克努特二世', '1229–1234', '1229—1234年'),
        ('R007347', 'Eric the Lisp and Lame', None, 1234, 1250, KING, MON, EX, EX, 'probable', 'Eric XI', '埃里克十一世', 'second reign, 1234 – 2 February 1250', '第二次在位，1234年—1250年2月2日'),
        ('', 'Birger jarl', '比耶尔伯爵', 1248, 1266, EARL, EFF, EX, EX, 'probable', 'Birger Magnusson', '比耶尔·马格努松', 'jarl of the realm from 1248, ruling for his son Valdemar from 1250 until his death (1266) (historiska.se; lex.dk)', '1248年起为王国伯爵，1250年起为其子瓦尔德马执政至去世（1266年）（瑞典历史博物馆；《丹麦大百科》）'),
        ('R007348', 'Valdemar', None, 1250, 1275, KING, MON, EX, EX, 'probable', 'Valdemar Birgersson', '瓦尔德马·比耶尔松', '1250 – 22 July 1275 (deposed by his brother)', '1250年—1275年7月22日（为其弟所废）'),
        ('R007349', 'Magnus III', None, 1275, 1290, KING, MON, EX, EX, 'probable', 'Magnus Barnlock', '马格努斯·拉都拉斯', '22 July 1275 – 18 December 1290; Alsnö statute (1280)', '1275年7月22日—1290年12月18日；阿尔斯诺法令（1280年）'),
        ('R007350', 'Birger', None, 1290, 1318, KING, MON, EX, EX, 'probable', 'Birger Magnusson', '比耶尔·马格努松', '18 December 1290 – March/April 1318, under the marshal Torkel Knutsson to 1298; the realm divided with his brothers 1310–1318 (D2 a)', '1290年12月18日—1318年3/4月，1298年前由元帅托克尔·克努特松辅政；1310—1318年与其诸弟分治王国（D2 a）'),
        ('', 'Mats Kettilmundsson', '马茨·克蒂尔蒙德松', 1318, 1319, REGT, REG, EX, EX, 'probable', '', '', 'regent (riksföreståndare) after Birger\'s flight until Magnus Eriksson\'s election, 1318–1319 (historiska.se); enwiki names the regency of Duchess Ingeborg', '比耶尔出逃后至马格努斯·埃里克松当选之摄政（riksföreståndare），1318—1319年（瑞典历史博物馆）；英文维基称英厄堡公爵夫人摄政'),
        ('R007351', 'Magnus IV', None, 1319, 1364, KING, MON, EX, EX, 'probable', 'Magnus Eriksson', '马格努斯·埃里克松', '8 July 1319 – 15 February 1364, under a regency council to 1332; also king of Norway (1319–1343)', '1319年7月8日—1364年2月15日，1332年前由摄政会议辅政；兼挪威国王（1319—1343年）'),
        ('R007352', 'Eric XII', None, 1356, 1359, KING, MON, EX, EX, 'probable', 'Eric Magnusson', '埃里克·马格努松', '17 October 1356 – 20 June 1359, first against his father, then co-king', '1356年10月17日—1359年6月20日，先与其父对立，后共治'),
        ('R007353', 'Håkan', None, 1362, 1364, KING, MON, EX, EX, 'probable', 'Haakon Magnusson', '哈康·马格努松', '15 February 1362 – 15 February 1364, co-king with his father; king of Norway as Haakon VI', '1362年2月15日—1364年2月15日，与其父共治；即挪威国王哈康六世'),
        ('R007354', 'Albert of Mecklenburg', None, 1364, 1389, KING, MON, EX, EX, 'probable', '', '', '15 February 1364 – 24 February 1389 (defeated at Åsle); historiska.se from 1363', '1364年2月15日—1389年2月24日（于奥斯勒战败）；瑞典历史博物馆作1363年起'),
        ('R007355', 'Margaret I', None, 1389, 1412, QUEEN, MON, EX, EX, 'probable', '', '', '24 February 1389 – 28 October 1412, "sovereign lady"; ruled for Eric of Pomerania from 1396', '1389年2月24日—1412年10月28日，“主权女主”；1396年起代波美拉尼亚的埃里克执政'),
        ('R023944', 'Eric of Pomerania', None, 1396, 1439, KING, MON, EX, EX, 'probable', 'Eric XIII', '埃里克十三世', '23 July 1396 – 24 September 1439 (deposed by the council); historiska.se breaks his reign at Engelbrekt\'s rising (1435–1436)', '1396年7月23日—1439年9月24日（为参政院所废）；瑞典历史博物馆以恩格尔布雷克特起义（1435—1436年）为中断'),
        ('R023945', 'Engelbrekt Engelbrektsson', None, 1435, 1436, REGT, REG, EX, EX, 'probable', '', '', 'captain of the realm (rikshövitsman) chosen at Arboga (1435), murdered 1436 (historiska.se)', '于阿尔博加推举之王国统帅（rikshövitsman）（1435年），1436年遇害（瑞典历史博物馆）'),
        ('R023946', 'Karl Knutsson Bonde', None, 1438, 1440, REGT, REG, EX, EX, 'probable', '', '', 'regent October 1438 – autumn 1440 (later Charles VIII)', '1438年10月—1440年秋为摄政（后为卡尔八世）'),
        ('R023947', 'Christopher of Bavaria', None, 1441, 1448, KING, MON, EX, EX, 'probable', '', '', 'autumn 1441 – 6 January 1448 (historiska.se from 1440)', '1441年秋—1448年1月6日（瑞典历史博物馆作1440年起）'),
        ('', 'Bengt Jönsson Oxenstierna', '本特·约恩松·乌克森谢纳', 1448, 1448, REGT, REG, EX, EX, 'probable', '', '', 'regent with his brother Nils, January – 20 June 1448', '与其弟尼尔斯同为摄政，1448年1月—6月20日'),
        ('', 'Nils Jönsson Oxenstierna', '尼尔斯·约恩松·乌克森谢纳', 1448, 1448, REGT, REG, EX, EX, 'probable', '', '', 'regent with his brother Bengt, January – 20 June 1448', '与其兄本特同为摄政，1448年1月—6月20日'),
        ('R023948', 'Charles VIII', None, 1448, 1457, KING, MON, EX, EX, 'probable', 'Karl Knutsson Bonde', '卡尔·克努特松·邦德', 'first reign, 20 June 1448 – 24 February 1457; also king of Norway 1449–1450 (U0030)', '第一次在位，1448年6月20日—1457年2月24日；1449—1450年兼挪威国王（U0030）'),
        ('', 'Jöns Bengtsson Oxenstierna', '约恩斯·本特松·乌克森谢纳', 1457, 1457, REGT, REG, EX, EX, 'probable', '', '', 'archbishop of Uppsala; first regency with Erik Axelsson Tott, March – 23 June 1457', '乌普萨拉大主教；与埃里克·阿克塞尔松·托特第一次摄政，1457年3月—6月23日'),
        ('', 'Erik Axelsson Tott', '埃里克·阿克塞尔松·托特', 1457, 1457, REGT, REG, EX, EX, 'probable', '', '', 'first regency with Archbishop Jöns Bengtsson, March – 23 June 1457', '与约恩斯·本特松大主教第一次摄政，1457年3月—6月23日'),
        ('R023949', 'Christian I', None, 1457, 1464, KING, MON, EX, EX, 'probable', '', '', '23 June 1457 – 23 June 1464; king of Denmark and Norway', '1457年6月23日—1464年6月23日；丹麦与挪威国王'),
        ('', 'Kettil Karlsson Vasa', '克蒂尔·卡尔松·瓦萨', 1464, 1465, REGT, REG, EX, EX, 'probable', '', '', 'bishop of Linköping; regent 26 December 1464 – 11 August 1465 (died)', '林雪平主教；1464年12月26日—1465年8月11日为摄政（卒）'),
        ('R023950', 'Charles VIII', None, 1464, 1465, KING, MON, EX, EX, 'probable', 'Karl Knutsson Bonde', '卡尔·克努特松·邦德', 'second reign, 9 August 1464 – 30 January 1465', '第二次在位，1464年8月9日—1465年1月30日'),
        ('', 'Jöns Bengtsson Oxenstierna', '约恩斯·本特松·乌克森谢纳', 1465, 1466, REGT, REG, EX, EX, 'probable', '', '', 'second regency, 11 August 1465 – 18 October 1466', '第二次摄政，1465年8月11日—1466年10月18日'),
        ('', 'Erik Axelsson Tott', '埃里克·阿克塞尔松·托特', 1466, 1467, REGT, REG, EX, EX, 'probable', '', '', 'second regency, 18 October 1466 – 12 November 1467', '第二次摄政，1466年10月18日—1467年11月12日'),
        ('R023951', 'Charles VIII', None, 1467, 1470, KING, MON, EX, EX, 'probable', 'Karl Knutsson Bonde', '卡尔·克努特松·邦德', 'third reign, 12 November 1467 – 15 May 1470', '第三次在位，1467年11月12日—1470年5月15日'),
        ('R023952', 'Sten Sture the Elder', None, 1470, 1497, REGT, REG, EX, EX, 'probable', '', '', 'first regency, 16 May 1470 – 6 October 1497', '第一次摄政，1470年5月16日—1497年10月6日'),
        ('R023953', 'John II', '约翰二世', 1497, 1501, KING, MON, EX, EX, 'probable', 'Hans', '汉斯', '6 October 1497 – 1 August 1501; king of Denmark and Norway', '1497年10月6日—1501年8月1日；丹麦与挪威国王'),
        ('R023954', 'Sten Sture the Elder', None, 1501, 1503, REGT, REG, EX, EX, 'probable', '', '', 'second regency, 12 November 1501 – 14 December 1503', '第二次摄政，1501年11月12日—1503年12月14日'),
        ('R023955', 'Svante Nilsson', None, 1504, 1512, REGT, REG, EX, EX, 'probable', 'Svante Sture', '斯万特·斯图雷', '21 January 1504 – 2 January 1512 (historiska.se 1504–1511)', '1504年1月21日—1512年1月2日（瑞典历史博物馆作1504—1511年）'),
        ('', 'Eric Trolle', '埃里克·特罗勒', 1512, 1512, REGT, REG, EX, EX, 'probable', '', '', 'regent January – 23 July 1512', '1512年1月—7月23日为摄政'),
        ('R023956', 'Sten Sture the Younger', None, 1512, 1520, REGT, REG, EX, EX, 'probable', '', '', '23 July 1512 – 3 February 1520, mortally wounded at Bogesund', '1512年7月23日—1520年2月3日，于博格松德受致命伤'),
        ('R023957', 'Christian II', None, 1520, 1521, KING, MON, EX, EX, 'probable', '', '', '1 November 1520 – 23 August 1521 (the Stockholm Bloodbath, 8 November 1520); historiska.se to 1523', '1520年11月1日—1521年8月23日（斯德哥尔摩惨案，1520年11月8日）；瑞典历史博物馆作至1523年'),
        ('R023958', 'Gustav Vasa', None, 1521, 1523, REGT, REG, EX, EX, 'probable', '', '', 'regent 23 August 1521 – 6 June 1523 during the war of liberation', '解放战争期间之摄政，1521年8月23日—1523年6月6日'),
        ('R015185', 'Gustav I', None, 1523, 1560, KING, MON, EX, EX, 'probable', 'Gustav Vasa', '古斯塔夫·瓦萨', '6 June 1523 – 29 September 1560', '1523年6月6日—1560年9月29日'),
        ('R015186', 'Eric XIV', None, 1560, 1569, KING, MON, EX, EX, 'probable', '', '', '29 September 1560 – 26 January 1569 (deposed by his brothers in September 1568; historiska.se to 1568)', '1560年9月29日—1569年1月26日（1568年9月为其诸弟所废；瑞典历史博物馆作至1568年）'),
        ('R015187', 'John III', None, 1569, 1592, KING, MON, EX, EX, 'probable', '', '', '26 January 1569 – 17 November 1592', '1569年1月26日—1592年11月17日'),
        ('R015188', 'Sigismund', None, 1592, 1599, KING, MON, EX, EX, 'probable', '', '', '17 November 1592 – 24 July 1599 (deposed); king of Poland (U0032)', '1592年11月17日—1599年7月24日（被废）；波兰国王（U0032）'),
        ('R015189', 'Charles IX', None, 1599, 1604, REGT, REG, EX, EX, 'probable', 'Duke Charles', '卡尔公爵', 'regent 24 July 1599 – 22 March 1604', '1599年7月24日—1604年3月22日为摄政'),
        ('R015190', 'Charles IX', None, 1604, 1611, KING, MON, EX, EX, 'probable', '', '', '22 March 1604 – 30 October 1611', '1604年3月22日—1611年10月30日'),
        ('R015191', 'Gustav II Adolf', None, 1611, 1632, KING, MON, EX, EX, 'probable', 'Gustavus Adolphus', '古斯塔夫·阿道夫', '30 October 1611 – 6 November 1632 (fell at Lützen)', '1611年10月30日—1632年11月6日（战死于吕岑）'),
        ('R015192', 'Christina', None, 1632, 1654, QUEEN, MON, EX, EX, 'probable', '', '', '6 November 1632 – 6 June 1654 (abdicated); regency under Axel Oxenstierna to 1644', '1632年11月6日—1654年6月6日（退位）；1644年前由阿克塞尔·乌克森谢纳摄政'),
        ('R015193', 'Charles X Gustav', None, 1654, 1660, KING, MON, EX, EX, 'probable', '', '', '6 June 1654 – 13 February 1660', '1654年6月6日—1660年2月13日'),
        ('R015194', 'Charles XI', None, 1660, 1697, KING, MON, EX, EX, 'probable', '', '', '13 February 1660 – 5 April 1697; regency to 1672; absolute from 1680', '1660年2月13日—1697年4月5日；1672年前摄政；1680年起专制'),
        ('R015195', 'Charles XII', None, 1697, 1718, KING, MON, EX, EX, 'probable', '', '', '5 April 1697 – 30 November 1718 (fell at Fredriksten)', '1697年4月5日—1718年11月30日（战死于弗雷德里克斯滕）'),
        ('', 'Ulrika Eleonora', '乌尔里卡·埃莉诺拉', 1718, 1719, REGT, REG, EX, EX, 'probable', '', '', 'regent as princess, 30 November 1718 – 23 January 1719', '以公主身份摄政，1718年11月30日—1719年1月23日'),
        ('R015196', 'Ulrika Eleonora', None, 1719, 1720, QUEEN, MON, EX, EX, 'probable', '', '', '23 January 1719 – 24 March 1720 (abdicated in favour of her husband)', '1719年1月23日—1720年3月24日（让位于其夫）'),
        ('R015197', 'Frederick I', None, 1720, 1751, KING, MON, EX, EX, 'probable', '', '', '24 March 1720 – 25 March 1751; also landgrave of Hesse-Kassel', '1720年3月24日—1751年3月25日；兼黑森-卡塞尔伯爵'),
        ('R015198', 'Adolf Frederick', None, 1751, 1771, KING, MON, EX, EX, 'probable', '', '', '25 March 1751 – 12 February 1771', '1751年3月25日—1771年2月12日'),
        ('R015199', 'Gustav III', None, 1771, 1792, KING, MON, EX, EX, 'probable', '', '', '12 February 1771 – 29 March 1792 (shot at a masquerade); coup of 19 August 1772', '1771年2月12日—1792年3月29日（于化装舞会遇刺）；1772年8月19日政变'),
        ('R015200', 'Gustav IV Adolf', None, 1792, 1809, KING, MON, EX, EX, 'probable', '', '', '29 March 1792 – 10 May 1809 (arrested in the coup of 13 March 1809, deposed by the Riksdag); regency to 1796', '1792年3月29日—1809年5月10日（1809年3月13日政变中被捕，议会废黜）；1796年前摄政'),
        ('R015201', 'Charles XIII', None, 1809, 1818, KING, MON, EX, EX, 'probable', '', '', '6 June 1809 – 5 February 1818 (regent from 10 May 1809); also king of Norway from 1814', '1809年6月6日—1818年2月5日（1809年5月10日起摄政）；1814年起兼挪威国王'),
        ('R015202', 'Charles XIV John', None, 1818, 1844, KING, MON, EX, EX, 'probable', 'Jean-Baptiste Bernadotte', '让-巴蒂斯特·贝尔纳多特', '5 February 1818 – 8 March 1844; crown prince and effective ruler from 1810', '1818年2月5日—1844年3月8日；1810年起为王储并实际执政'),
        ('R015203', 'Oscar I', None, 1844, 1859, KING, MON, EX, EX, 'probable', '', '', '8 March 1844 – 8 July 1859', '1844年3月8日—1859年7月8日'),
        ('R015204', 'Charles XV', None, 1859, 1872, KING, MON, EX, EX, 'probable', '', '', '8 July 1859 – 18 September 1872', '1859年7月8日—1872年9月18日'),
        ('R015205', 'Oscar II', None, 1872, 1907, KING, MON, EX, EX, 'probable', '', '', '18 September 1872 – 8 December 1907; king of Norway to 1905', '1872年9月18日—1907年12月8日；1905年前兼挪威国王'),
        ('R015219', 'Gustaf V', None, 1907, 1950, KING, MON, EX, EX, 'probable', '', '', '8 December 1907 – 29 October 1950', '1907年12月8日—1950年10月29日'),
        ('R015239', 'Gustaf VI Adolf', None, 1950, 1973, KING, MON, EX, EX, 'probable', '', '', '29 October 1950 – 15 September 1973', '1950年10月29日—1973年9月15日'),
        ('R015241', 'Carl XVI Gustaf', None, 1973, '', KING, MON, EX, '', 'probable', '', '', 'from 15 September 1973; a ceremonial head of state under the Instrument of Government of 1974', '1973年9月15日起；依1974年政府组织法为礼仪性国家元首')]:
    R(SWE, rid, en, zh, s, e, ti, ro, sp=sp, ep=ep, cert=cert, alt_en=ae, alt_zh=az, x_en=xe, x_zh=xz, src=SS, lst=LS)

# heads of government (A.3: constitutional monarchy; the office of prime minister from 20 March 1876)
LSP = ('enwiki "List of prime ministers of Sweden"; Sveriges riksdag, list of governments since 1876', '英文维基“瑞典首相列表”；瑞典议会“1876年以来历届政府”')
SSP = W + ';' + RIKSDAG_GOV
for rid, s, e, xe, xz in [
        ('R015206', 1876, 1880, '20 March 1876 – 19 April 1880, the first prime minister', '1876年3月20日—1880年4月19日，首任首相'),
        ('R015207', 1880, 1883, '19 April 1880 – 13 June 1883', '1880年4月19日—1883年6月13日'),
        ('R015208', 1883, 1884, '13 June 1883 – 16 May 1884', '1883年6月13日—1884年5月16日'),
        ('R015209', 1884, 1888, '16 May 1884 – 6 February 1888', '1884年5月16日—1888年2月6日'),
        ('R015210', 1888, 1889, '6 February 1888 – 12 October 1889', '1888年2月6日—1889年10月12日'),
        ('R015211', 1889, 1891, '12 October 1889 – 10 July 1891', '1889年10月12日—1891年7月10日'),
        ('R015212', 1891, 1900, '10 July 1891 – 12 September 1900', '1891年7月10日—1900年9月12日'),
        ('R015213', 1900, 1902, '12 September 1900 – 5 July 1902', '1900年9月12日—1902年7月5日'),
        ('R015214', 1902, 1905, '5 July 1902 – 13 April 1905', '1902年7月5日—1905年4月13日'),
        ('R015215', 1905, 1905, '13 April – 2 August 1905', '1905年4月13日—8月2日'),
        ('R015216', 1905, 1905, '2 August – 7 November 1905, the government of the dissolution of the union', '1905年8月2日—11月7日，联合解散时之政府'),
        ('R015217', 1905, 1906, '7 November 1905 – 29 May 1906', '1905年11月7日—1906年5月29日'),
        ('R015218', 1906, 1911, '29 May 1906 – 7 October 1911', '1906年5月29日—1911年10月7日'),
        ('R015220', 1911, 1914, '7 October 1911 – 17 February 1914 (resigned in the courtyard crisis)', '1911年10月7日—1914年2月17日（于王宫庭院危机中辞职）'),
        ('R015221', 1914, 1917, '17 February 1914 – 30 March 1917', '1914年2月17日—1917年3月30日'),
        ('R015222', 1917, 1917, '30 March – 19 October 1917', '1917年3月30日—10月19日'),
        ('R015223', 1917, 1920, '19 October 1917 – 10 March 1920; parliamentary government', '1917年10月19日—1920年3月10日；议会制政府'),
        ('R015224', 1920, 1920, '10 March – 27 October 1920', '1920年3月10日—10月27日'),
        ('R015225', 1920, 1921, '27 October 1920 – 23 February 1921', '1920年10月27日—1921年2月23日'),
        ('R015226', 1921, 1921, '23 February – 13 October 1921', '1921年2月23日—10月13日'),
        ('R015227', 1921, 1923, '13 October 1921 – 19 April 1923', '1921年10月13日—1923年4月19日'),
        ('R015228', 1923, 1924, '19 April 1923 – 18 October 1924', '1923年4月19日—1924年10月18日'),
        ('R015229', 1924, 1925, '18 October 1924 – 24 January 1925', '1924年10月18日—1925年1月24日'),
        ('R015230', 1925, 1926, '24 January 1925 – 7 June 1926', '1925年1月24日—1926年6月7日'),
        ('R015231', 1926, 1928, '7 June 1926 – 2 October 1928', '1926年6月7日—1928年10月2日'),
        ('R015232', 1928, 1930, '2 October 1928 – 7 June 1930', '1928年10月2日—1930年6月7日'),
        ('R015233', 1930, 1932, '7 June 1930 – 6 August 1932', '1930年6月7日—1932年8月6日'),
        ('R015234', 1932, 1932, '6 August – 24 September 1932', '1932年8月6日—9月24日'),
        ('R015235', 1932, 1936, '24 September 1932 – 19 June 1936', '1932年9月24日—1936年6月19日'),
        ('R015236', 1936, 1936, '19 June – 28 September 1936', '1936年6月19日—9月28日'),
        ('R015237', 1936, 1946, '28 September 1936 – 6 October 1946 (died in office; Östen Undén acted for five days)', '1936年9月28日—1946年10月6日（卒于任上；厄斯滕·温登代理五日）'),
        ('R015238', 1946, 1969, '11 October 1946 – 14 October 1969', '1946年10月11日—1969年10月14日'),
        ('R015240', 1969, 1976, '14 October 1969 – 8 October 1976 (the legacy row ended in 1973)', '1969年10月14日—1976年10月8日（原行止于1973年）'),
        ('R015242', 1976, 1978, '8 October 1976 – 18 October 1978', '1976年10月8日—1978年10月18日'),
        ('R015243', 1978, 1979, '18 October 1978 – 12 October 1979', '1978年10月18日—1979年10月12日'),
        ('R015244', 1979, 1982, '12 October 1979 – 8 October 1982', '1979年10月12日—1982年10月8日'),
        ('R015245', 1982, 1986, '8 October 1982 – 28 February 1986 (murdered)', '1982年10月8日—1986年2月28日（遇刺）'),
        ('R015246', 1986, 1991, '28 February 1986 (acting, confirmed 12 March) – 4 October 1991', '1986年2月28日（代理，3月12日获确认）—1991年10月4日'),
        ('R015247', 1991, 1994, '4 October 1991 – 7 October 1994', '1991年10月4日—1994年10月7日'),
        ('R015248', 1994, 1996, '7 October 1994 – 22 March 1996', '1994年10月7日—1996年3月22日'),
        ('R015249', 1996, 2006, '22 March 1996 – 6 October 2006', '1996年3月22日—2006年10月6日'),
        ('R015250', 2006, 2014, '6 October 2006 – 3 October 2014', '2006年10月6日—2014年10月3日'),
        ('R015251', 2014, 2021, '3 October 2014 – 30 November 2021', '2014年10月3日—2021年11月30日'),
        ('R015252', 2021, 2022, '30 November 2021 – 18 October 2022', '2021年11月30日—2022年10月18日'),
        ('R015253', 2022, '', 'from 18 October 2022; caretaker after asking to be dismissed (17 September 2026) following the election of 13 September 2026; the Riksdag rejected two other candidates (15 October, 3 November 2026)',
         '2022年10月18日起；2026年9月13日大选后请辞（9月17日），任看守首相；议会否决另两名人选（2026年10月15日、11月3日）')]:
    r_ = row(rid)
    src_ = SSP + (';' + RIKSDAG_2026 if rid == 'R015253' else '')
    R(SWE, rid, r_['name_en'], r_['name_zh'], s, e, PMS, HG, x_en=xe, x_zh=xz, src=src_, lst=LSP)

# --- Kingdom of Norway 1814–: monarchs (regjeringen.no, "Norway's Monarch since 1814"; Norwegian regnal numbers)
LN = ('enwiki "List of Norwegian monarchs"; Government of Norway, "Norway\'s Monarch since 1814"', '英文维基“挪威君主列表”；挪威政府“1814年以来挪威君主”')
SN = W + ';' + REGJ_KONGE
for rid, en, zh, s, e, ti, ro, ae, az, xe, xz, extra in [
        ('', 'Christian Frederick', '克里斯蒂安·弗雷德里克', 1814, 1814, REGT, REG, '', '', 'regent 19 February – 19 May 1814', '1814年2月19日—5月19日为摄政', ''),
        ('R017052', 'Christian Frederick', '克里斯蒂安·弗雷德里克', 1814, 1814, KING, MON, 'Christian VIII', '克里斯蒂安八世', 'king 19 May – 10 October 1814 (left Norway; abdication accepted 4 November); later Christian VIII of Denmark', '1814年5月19日—10月10日为王（离开挪威；11月4日议会接受退位）；后为丹麦克里斯蒂安八世', ''),
        ('R017055', 'Charles II', '卡尔二世', 1814, 1818, KING, MON, 'Charles XIII', '卡尔十三世', '4 November 1814 – 5 February 1818; Charles XIII of Sweden (U0035)', '1814年11月4日—1818年2月5日；即瑞典卡尔十三世（U0035）', ''),
        ('R017057', 'Charles III John', '卡尔三世·约翰', 1818, 1844, KING, MON, 'Charles XIV John', '卡尔十四世·约翰', '5 February 1818 – 8 March 1844; Charles XIV John of Sweden', '1818年2月5日—1844年3月8日；即瑞典卡尔十四世·约翰', ''),
        ('R017060', 'Oscar I', None, 1844, 1859, KING, MON, '', '', '8 March 1844 – 8 July 1859', '1844年3月8日—1859年7月8日', ''),
        ('R017063', 'Charles IV', '卡尔四世', 1859, 1872, KING, MON, 'Charles XV', '卡尔十五世', '8 July 1859 – 18 September 1872; Charles XV of Sweden', '1859年7月8日—1872年9月18日；即瑞典卡尔十五世', ''),
        ('R017065', 'Oscar II', None, 1872, 1905, KING, MON, '', '', '18 September 1872 – 7 June 1905, when the Storting declared that he had ceased to act as king (he renounced the throne on 26 October 1905)', '1872年9月18日—1905年6月7日，是日议会宣布其已停止行使国王职能（1905年10月26日放弃王位）', ''),
        ('R017077', 'Haakon VII', None, 1905, 1940, KING, MON, '', '', 'from 18 November 1905; left Tromsø for London on 7 June 1940 (row cut at the gap)', '1905年11月18日起；1940年6月7日离开特罗姆瑟赴伦敦（本行止于中断）', ''),
        ('', 'Haakon VII', '哈康七世', 1944, 1957, KING, MON, '', '', 'from the restoration of Norwegian administration in East Finnmark (November 1944; returned to Oslo 7 June 1945) to his death (21 September 1957)', '自东芬马克恢复挪威行政（1944年11月；1945年6月7日返回奥斯陆）至其去世（1957年9月21日）', ''),
        ('R017097', 'Olav V', None, 1957, 1991, KING, MON, '', '', '21 September 1957 – 17 January 1991', '1957年9月21日—1991年1月17日', ''),
        ('R017109', 'Harald V', None, 1991, 2026, KING, MON, '', '', '17 January 1991 – 28 August 2026 (died at Rikshospitalet, Oslo)', '1991年1月17日—2026年8月28日（卒于奥斯陆国立医院）', AP_HARALD),
        ('', 'Haakon VIII', '哈康八世', 2026, '', KING, MON, '', '', 'from 28 August 2026; regent during his father\'s last illness', '2026年8月28日起；其父病重期间曾摄政', AP_HARALD)]:
    R(NORW, rid, en, zh, s, e, ti, ro, alt_en=ae, alt_zh=az, x_en=xe, x_zh=xz, ep='' if e == '' else EX, src=SN + (';' + extra if extra else ''), lst=LN)
# heads of government: first ministers in Christiania 1814–1873 (the data's reading since Stage 1), prime ministers in Christiania 1873–1905, prime ministers from 1905
LNP = ('enwiki "List of prime ministers of Norway"; SNL "Liste over Norges statsministre"', '英文维基“挪威首相列表”；《挪威大百科》“挪威首相列表”')
SNP = W + ';' + SNL_PM
for rid, s, e, sp, ep, xe, xz in [
        ('R017053', 1814, 1814, EX, EX, 'first minister (førstestatsråd) of the Council of State in Christiania, 1814', '1814年克里斯蒂安尼亚国务会议之首席大臣（førstestatsråd）'),
        ('R017054', 1814, 1815, EX, EX, 'first minister in Christiania 1814–1815', '1814—1815年克里斯蒂安尼亚首席大臣'),
        ('R017056', 1815, 1822, EX, EX, 'first minister in Christiania 1815–1822 (prime minister in Stockholm 1822–1827)', '1815—1822年克里斯蒂安尼亚首席大臣（1822—1827年驻斯德哥尔摩首相）'),
        ('R017058', 1822, 1836, EX, EX, 'first minister in Christiania 1822–1836', '1822—1836年克里斯蒂安尼亚首席大臣'),
        ('R017059', 1836, 1855, EX, EX, 'first minister in Christiania 1836–1855', '1836—1855年克里斯蒂安尼亚首席大臣'),
        ('R017061', 1856, 1858, EX, EX, 'first minister in Christiania 1856–1858', '1856—1858年克里斯蒂安尼亚首席大臣'),
        ('R017062', 1858, 1861, EX, EX, 'first minister in Christiania 1858–1861', '1858—1861年克里斯蒂安尼亚首席大臣'),
        ('R017064', 1861, 1880, EX, EX, 'first minister 1861–1873, then the first prime minister in Christiania 1873–1880 (regjeringen.no)', '1861—1873年为首席大臣，1873—1880年为首位驻克里斯蒂安尼亚首相（挪威政府）'),
        ('R017066', 1880, 1884, EX, EX, '1880–1884, impeached', '1880—1884年，遭弹劾'),
        ('R017067', 1884, 1884, EX, EX, 'April–June 1884', '1884年4—6月'),
        ('R017068', 1884, 1889, EX, EX, '1884–1889, the first parliamentary government', '1884—1889年，首届议会制政府'),
        ('R017069', 1889, 1891, EX, EX, '1889–1891', '1889—1891年'),
        ('R017070', 1891, 1893, EX, EX, '1891–1893', '1891—1893年'),
        ('R017071', 1893, 1895, EX, EX, '1893–1895', '1893—1895年'),
        ('R017072', 1895, 1898, EX, EX, '1895–1898', '1895—1898年'),
        ('R017073', 1898, 1902, EX, EX, '1898–1902', '1898—1902年'),
        ('R017074', 1902, 1903, EX, EX, '1902–1903', '1902—1903年'),
        ('R017075', 1903, 1905, EX, EX, '1903 – 11 March 1905', '1903年—1905年3月11日'),
        ('R017076', 1905, 1907, EX, EX, '11 March 1905 – 23 October 1907; led the dissolution of the union', '1905年3月11日—1907年10月23日；主导联合解散'),
        ('R017078', 1907, 1908, EX, EX, '23 October 1907 – 19 March 1908', '1907年10月23日—1908年3月19日'),
        ('R017079', 1908, 1910, EX, EX, '19 March 1908 – 2 February 1910', '1908年3月19日—1910年2月2日'),
        ('R017080', 1910, 1912, EX, EX, '2 February 1910 – 20 February 1912', '1910年2月2日—1912年2月20日'),
        ('R017081', 1912, 1913, EX, EX, '20 February 1912 – 31 January 1913', '1912年2月20日—1913年1月31日'),
        ('R017082', 1913, 1920, EX, EX, '31 January 1913 – 21 June 1920', '1913年1月31日—1920年6月21日'),
        ('R017083', 1920, 1921, EX, EX, '21 June 1920 – 22 June 1921', '1920年6月21日—1921年6月22日'),
        ('R017084', 1921, 1923, EX, EX, '22 June 1921 – 6 March 1923', '1921年6月22日—1923年3月6日'),
        ('R017085', 1923, 1923, EX, EX, '6 March – 23 May 1923 (died in office)', '1923年3月6日—5月23日（卒于任上）'),
        ('R017086', 1923, 1924, EX, EX, '30 May 1923 – 25 July 1924', '1923年5月30日—1924年7月25日'),
        ('R017087', 1924, 1926, EX, EX, '25 July 1924 – 5 March 1926', '1924年7月25日—1926年3月5日'),
        ('R017088', 1926, 1928, EX, EX, '5 March 1926 – 28 January 1928 (Hornsrud\'s Labour government of 18 days, not listed, A.3)', '1926年3月5日—1928年1月28日（霍恩斯鲁德为期18日之工党政府未列，A.3）'),
        ('R017089', 1928, 1931, EX, EX, '15 February 1928 – 12 May 1931', '1928年2月15日—1931年5月12日'),
        ('R017090', 1931, 1932, EX, EX, '12 May 1931 – 5 March 1932 (died in office)', '1931年5月12日—1932年3月5日（卒于任上）'),
        ('R017091', 1932, 1933, EX, EX, '14 March 1932 – 3 March 1933', '1932年3月14日—1933年3月3日'),
        ('R017092', 1933, 1935, EX, EX, '3 March 1933 – 20 March 1935', '1933年3月3日—1935年3月20日'),
        ('R017093', 1935, 1940, EX, EX, 'from 20 March 1935; in exile in London from June 1940 (row cut at the gap)', '1935年3月20日起；1940年6月起流亡伦敦（本行止于中断）')]:
    R(NORW, rid, row(rid)['name_en'], row(rid)['name_zh'], s, e, PMS, HG, sp=sp, ep=ep, x_en=xe, x_zh=xz, src=SNP + (';' + REGJ_FORST if s < 1880 else ''), lst=LNP)
R(NORW, '', 'Johan Nygaardsvold', '约翰·尼加德斯沃尔', 1944, 1945, PMS, HG, x_en='from the restoration of Norwegian administration in East Finnmark (November 1944) to 25 June 1945', x_zh='自东芬马克恢复挪威行政（1944年11月）至1945年6月25日', src=SNP, lst=LNP)
for rid, s, e, xe, xz in [
        ('R017094', 1945, 1951, '25 June 1945 – 19 November 1951', '1945年6月25日—1951年11月19日'),
        ('R017095', 1951, 1955, '19 November 1951 – 22 January 1955', '1951年11月19日—1955年1月22日'),
        ('R017096', 1955, 1963, '22 January 1955 – 28 August 1963 (Lyng\'s government of 28 days, not listed, A.3)', '1955年1月22日—1963年8月28日（林格为期28日之政府未列，A.3）'),
        ('R017098', 1963, 1965, '25 September 1963 – 12 October 1965', '1963年9月25日—1965年10月12日'),
        ('R017099', 1965, 1971, '12 October 1965 – 17 March 1971', '1965年10月12日—1971年3月17日'),
        ('R017100', 1971, 1972, '17 March 1971 – 18 October 1972', '1971年3月17日—1972年10月18日'),
        ('R017101', 1972, 1973, '18 October 1972 – 16 October 1973', '1972年10月18日—1973年10月16日'),
        ('R017102', 1973, 1976, '16 October 1973 – 15 January 1976', '1973年10月16日—1976年1月15日'),
        ('R017103', 1976, 1981, '15 January 1976 – 4 February 1981', '1976年1月15日—1981年2月4日'),
        ('R017104', 1981, 1981, '4 February – 14 October 1981', '1981年2月4日—10月14日'),
        ('R017105', 1981, 1986, '14 October 1981 – 9 May 1986', '1981年10月14日—1986年5月9日'),
        ('R017106', 1986, 1989, '9 May 1986 – 16 October 1989', '1986年5月9日—1989年10月16日'),
        ('R017107', 1989, 1990, '16 October 1989 – 3 November 1990', '1989年10月16日—1990年11月3日'),
        ('R017108', 1990, 1996, '3 November 1990 – 25 October 1996', '1990年11月3日—1996年10月25日'),
        ('R017110', 1996, 1997, '25 October 1996 – 17 October 1997', '1996年10月25日—1997年10月17日'),
        ('R017111', 1997, 2000, '17 October 1997 – 17 March 2000', '1997年10月17日—2000年3月17日'),
        ('R017112', 2000, 2001, '17 March 2000 – 19 October 2001', '2000年3月17日—2001年10月19日'),
        ('R017113', 2001, 2005, '19 October 2001 – 17 October 2005', '2001年10月19日—2005年10月17日'),
        ('R017114', 2005, 2013, '17 October 2005 – 16 October 2013', '2005年10月17日—2013年10月16日'),
        ('R017115', 2013, 2021, '16 October 2013 – 14 October 2021', '2013年10月16日—2021年10月14日'),
        ('R017116', 2021, '', 'from 14 October 2021; continued after the election of September 2025', '2021年10月14日起；2025年9月大选后连任')]:
    R(NORW, rid, row(rid)['name_en'], row(rid)['name_zh'], s, e, PMS, HG, ep='' if e == '' else EX, x_en=xe, x_zh=xz, src=SNP, lst=LNP)

# --- Finland: regents, presidents, prime ministers (enwiki lists; the Finnish Government database; the Office of the President)
LFP = ('enwiki "List of prime ministers of Finland"; Finnish Government, "Governments and ministers"', '英文维基“芬兰总理列表”；芬兰政府“历届政府与部长”')
LFH = ('enwiki "List of presidents of Finland"; Office of the President, "Former Presidents"', '英文维基“芬兰总统列表”；芬兰总统府“历任总统”')
SFP, SFH = W + ';' + VN_GOV, W + ';' + PRES_FI + ';' + ARCH_FI
for rid, s, e, xe, xz in [
        ('R024022', 1918, 1918, 'regent 18 May – 12 December 1918, holding supreme power under the Instrument of Government of 1772', '1918年5月18日—12月12日为摄政，依1772年政府组织法掌最高权力'),
        ('R024023', 1918, 1919, 'regent 12 December 1918 – 26 July 1919; confirmed the republican Constitution Act (17 July 1919)', '1918年12月12日—1919年7月26日为摄政；批准共和宪法（1919年7月17日）')]:
    R(FIN, rid, row(rid)['name_en'], row(rid)['name_zh'], s, e, REGT, REG, x_en=xe, x_zh=xz, src=SFH, lst=LFH)
for rid, s, e, xe, xz in [
        ('R019769', 1919, 1925, '26 July 1919 – 2 March 1925', '1919年7月26日—1925年3月2日'),
        ('R019778', 1925, 1931, '2 March 1925 – 2 March 1931', '1925年3月2日—1931年3月2日'),
        ('R019786', 1931, 1937, '2 March 1931 – 1 March 1937', '1931年3月2日—1937年3月1日'),
        ('R019790', 1937, 1940, '1 March 1937 – 19 December 1940 (resigned for ill health and died the same day)', '1937年3月1日—1940年12月19日（因病辞职，同日去世）'),
        ('R019792', 1940, 1944, '19 December 1940 – 4 August 1944 (resigned)', '1940年12月19日—1944年8月4日（辞职）'),
        ('R019797', 1944, 1946, '4 August 1944 – 11 March 1946 (resigned)', '1944年8月4日—1946年3月11日（辞职）'),
        ('R019800', 1946, 1956, '11 March 1946 – 1 March 1956', '1946年3月11日—1956年3月1日'),
        ('R019807', 1956, 1982, '1 March 1956 – 27 January 1982 (resigned)', '1956年3月1日—1982年1月27日（辞职）'),
        ('R019830', 1982, 1994, '27 January 1982 – 1 March 1994', '1982年1月27日—1994年3月1日'),
        ('R019833', 1994, 2000, '1 March 1994 – 1 March 2000', '1994年3月1日—2000年3月1日'),
        ('R019835', 2000, 2012, '1 March 2000 – 1 March 2012', '2000年3月1日—2012年3月1日'),
        ('R019840', 2012, 2024, '1 March 2012 – 1 March 2024', '2012年3月1日—2024年3月1日'),
        ('R019846', 2024, '', 'from 1 March 2024', '2024年3月1日起')]:
    R(FIN, rid, row(rid)['name_en'], row(rid)['name_zh'], s, e, PRES, HS, ep='' if e == '' else EX, x_en=xe, x_zh=xz, src=SFH, lst=LFH)
FPM = [('R019764', 1917, 1918, '27 November 1917 – 27 May 1918, as Chairman of the Senate; the Senate declared independence (6 December 1917)', '1917年11月27日—1918年5月27日，任参政院主席；参政院宣布独立（1917年12月6日）'),
       ('R019765', 1918, 1918, '27 May – 27 November 1918', '1918年5月27日—11月27日'),
       ('R019766', 1918, 1919, '27 November 1918 – 17 April 1919', '1918年11月27日—1919年4月17日'),
       ('R019767', 1919, 1919, '17 April – 15 August 1919', '1919年4月17日—8月15日'),
       ('R019768', 1919, 1920, '15 August 1919 – 15 March 1920', '1919年8月15日—1920年3月15日'),
       ('R019770', 1920, 1921, '15 March 1920 – 9 April 1921', '1920年3月15日—1921年4月9日'),
       ('R019771', 1921, 1922, '9 April 1921 – 2 June 1922', '1921年4月9日—1922年6月2日'),
       ('R019772', 1922, 1922, '2 June – 14 November 1922 (caretaker)', '1922年6月2日—11月14日（看守）'),
       ('R019773', 1922, 1924, '14 November 1922 – 18 January 1924', '1922年11月14日—1924年1月18日'),
       ('R019774', 1924, 1924, '18 January – 31 May 1924 (caretaker)', '1924年1月18日—5月31日（看守）'),
       ('R019775', 1924, 1925, '31 May 1924 – 31 March 1925', '1924年5月31日—1925年3月31日'),
       ('R019776', 1925, 1925, '31 March – 31 December 1925', '1925年3月31日—12月31日'),
       ('R019777', 1925, 1926, '31 December 1925 – 13 December 1926', '1925年12月31日—1926年12月13日'),
       ('R019779', 1926, 1927, '13 December 1926 – 17 December 1927', '1926年12月13日—1927年12月17日'),
       ('R019780', 1927, 1928, '17 December 1927 – 22 December 1928', '1927年12月17日—1928年12月22日'),
       ('R019781', 1928, 1929, '22 December 1928 – 16 August 1929', '1928年12月22日—1929年8月16日'),
       ('R019782', 1929, 1930, '16 August 1929 – 4 July 1930', '1929年8月16日—1930年7月4日'),
       ('R019783', 1930, 1931, '4 July 1930 – 18 February 1931', '1930年7月4日—1931年2月18日'),
       ('R019784', 1931, 1931, 'interim prime minister 18 February – 21 March 1931', '1931年2月18日—3月21日为临时总理'),
       ('R019785', 1931, 1932, '21 March 1931 – 14 December 1932', '1931年3月21日—1932年12月14日'),
       ('R019787', 1932, 1936, '14 December 1932 – 7 October 1936', '1932年12月14日—1936年10月7日'),
       ('R019788', 1936, 1937, '7 October 1936 – 17 February 1937 (Holsti\'s interim of 24 days not listed, A.3)', '1936年10月7日—1937年2月17日（霍尔斯蒂24日之临时任期未列，A.3）'),
       ('R019789', 1937, 1939, '12 March 1937 – 1 December 1939', '1937年3月12日—1939年12月1日'),
       ('R019791', 1939, 1940, '1 December 1939 – 19 December 1940 (Walden\'s interim of 17 days not listed)', '1939年12月1日—1940年12月19日（瓦尔登17日之临时任期未列）'),
       ('R019793', 1941, 1943, '4 January 1941 – 5 March 1943', '1941年1月4日—1943年3月5日'),
       ('R019794', 1943, 1944, '5 March 1943 – 8 August 1944', '1943年3月5日—1944年8月8日'),
       ('R019795', 1944, 1944, '8 August – 21 September 1944; concluded the Moscow Armistice', '1944年8月8日—9月21日；缔结莫斯科停战协定'),
       ('R019796', 1944, 1944, '21 September – 17 November 1944', '1944年9月21日—11月17日'),
       ('R019798', 1944, 1946, '17 November 1944 – 9 March 1946', '1944年11月17日—1946年3月9日'),
       ('R019799', 1946, 1948, '26 March 1946 – 29 July 1948', '1946年3月26日—1948年7月29日'),
       ('R019801', 1948, 1950, '29 July 1948 – 17 March 1950', '1948年7月29日—1950年3月17日'),
       ('R019802', 1950, 1953, '17 March 1950 – 17 November 1953', '1950年3月17日—1953年11月17日'),
       ('R019803', 1953, 1954, '17 November 1953 – 5 May 1954 (caretaker)', '1953年11月17日—1954年5月5日（看守）'),
       ('R019804', 1954, 1954, '5 May – 20 October 1954', '1954年5月5日—10月20日'),
       ('R019805', 1954, 1956, '20 October 1954 – 3 March 1956', '1954年10月20日—1956年3月3日'),
       ('R019806', 1956, 1957, '3 March 1956 – 27 May 1957', '1956年3月3日—1957年5月27日'),
       ('R019808', 1957, 1957, '27 May – 29 November 1957', '1957年5月27日—11月29日'),
       ('R019809', 1957, 1958, '29 November 1957 – 26 April 1958 (caretaker)', '1957年11月29日—1958年4月26日（看守）'),
       ('R019810', 1958, 1958, '26 April – 29 August 1958 (caretaker)', '1958年4月26日—8月29日（看守）'),
       ('R019811', 1958, 1959, '29 August 1958 – 13 January 1959', '1958年8月29日—1959年1月13日'),
       ('R019812', 1959, 1961, '13 January 1959 – 3 July 1961', '1959年1月13日—1961年7月3日'),
       ('R019813', 1961, 1962, '14 July 1961 – 13 April 1962', '1961年7月14日—1962年4月13日'),
       ('R019814', 1962, 1963, '13 April 1962 – 18 December 1963', '1962年4月13日—1963年12月18日'),
       ('R019815', 1963, 1964, '18 December 1963 – 12 September 1964 (caretaker)', '1963年12月18日—1964年9月12日（看守）'),
       ('R019816', 1964, 1966, '12 September 1964 – 27 May 1966', '1964年9月12日—1966年5月27日'),
       ('R019817', 1966, 1968, '27 May 1966 – 22 March 1968', '1966年5月27日—1968年3月22日'),
       ('R019818', 1968, 1970, '22 March 1968 – 14 May 1970', '1968年3月22日—1970年5月14日'),
       ('R019819', 1970, 1970, '14 May – 15 July 1970 (caretaker)', '1970年5月14日—7月15日（看守）'),
       ('R019820', 1970, 1971, '15 July 1970 – 29 October 1971', '1970年7月15日—1971年10月29日'),
       ('R019821', 1971, 1972, '29 October 1971 – 23 February 1972 (caretaker)', '1971年10月29日—1972年2月23日（看守）'),
       ('R019822', 1972, 1972, '23 February – 4 September 1972', '1972年2月23日—9月4日'),
       ('R019823', 1972, 1975, '4 September 1972 – 13 June 1975', '1972年9月4日—1975年6月13日'),
       ('R019824', 1975, 1975, '13 June – 30 November 1975 (caretaker)', '1975年6月13日—11月30日（看守）'),
       ('R019825', 1975, 1977, '30 November 1975 – 15 May 1977', '1975年11月30日—1977年5月15日'),
       ('R019826', 1977, 1979, '15 May 1977 – 26 May 1979', '1977年5月15日—1979年5月26日'),
       ('R019827', 1979, 1981, '26 May 1979 – 27 October 1981', '1979年5月26日—1981年10月27日'),
       ('R019828', 1981, 1982, 'interim prime minister 27 October 1981 – 19 February 1982', '1981年10月27日—1982年2月19日为临时总理'),
       ('R019829', 1982, 1987, '19 February 1982 – 30 April 1987', '1982年2月19日—1987年4月30日'),
       ('R019831', 1987, 1991, '30 April 1987 – 26 April 1991', '1987年4月30日—1991年4月26日'),
       ('R019832', 1991, 1995, '26 April 1991 – 13 April 1995', '1991年4月26日—1995年4月13日'),
       ('R019834', 1995, 2003, '13 April 1995 – 17 April 2003', '1995年4月13日—2003年4月17日'),
       ('R019836', 2003, 2003, '17 April – 24 June 2003', '2003年4月17日—6月24日'),
       ('R019837', 2003, 2010, '24 June 2003 – 22 June 2010', '2003年6月24日—2010年6月22日'),
       ('R019838', 2010, 2011, '22 June 2010 – 22 June 2011', '2010年6月22日—2011年6月22日'),
       ('R019839', 2011, 2014, '22 June 2011 – 24 June 2014', '2011年6月22日—2014年6月24日'),
       ('R019841', 2014, 2015, '24 June 2014 – 29 May 2015', '2014年6月24日—2015年5月29日'),
       ('R019842', 2015, 2019, '29 May 2015 – 6 June 2019', '2015年5月29日—2019年6月6日'),
       ('R019843', 2019, 2019, '6 June – 10 December 2019', '2019年6月6日—12月10日'),
       ('R019844', 2019, 2023, '10 December 2019 – 20 June 2023', '2019年12月10日—2023年6月20日'),
       ('R019845', 2023, '', 'from 20 June 2023', '2023年6月20日起')]
for rid, s, e, xe, xz in FPM:
    R(FIN, rid, row(rid)['name_en'], row(rid)['name_zh'], s, e, PMZ, HG, ep='' if e == '' else EX, x_en=xe, x_zh=xz, src=SFP, lst=LFP,
      acting=T if rid in ('R019784', 'R019828') else 'false')

# --- Kingdom of Iceland: king, regent, prime ministers
LIP = ('enwiki "List of prime ministers of Iceland"; Alþingi, ministers since 1904', '英文维基“冰岛首相列表”；冰岛议会“1904年以来部长”')
SIP = W + ';' + ALTH_RAD
R(ISK, 'R019988', 'Christian X', None, 1918, 1944, 'title.king', MON, x_en='king of Iceland under the Act of Union, 1 December 1918 – 17 June 1944; from 10 April 1940 the Althing exercised his powers', x_zh='依联合法为冰岛国王，1918年12月1日—1944年6月17日；1940年4月10日起其权力由阿尔庭行使', src=W + ';' + ARCH_IS, lst=('enwiki "Christian X"; "Kingdom of Iceland"', '英文维基“克里斯蒂安十世”“冰岛王国”'))
R(ISK, 'R024024', 'Sveinn Björnsson', None, 1941, 1944, REGT, REG, x_en='regent 17 June 1941 – 17 June 1944, elected by the Althing; then the first president (P01109)', x_zh='1941年6月17日—1944年6月17日为摄政，由阿尔庭选出；其后为首任总统（P01109）', src=W + ';' + ARCH_IS, lst=('enwiki "Sveinn Björnsson"', '英文维基“斯韦因·比约恩松”'))
for rid, s, e, xe, xz in [
        ('R019987', 1918, 1922, 'prime minister from 4 January 1917; in the kingdom from 1 December 1918 to 7 March 1922', '1917年1月4日起任首相；王国时期自1918年12月1日至1922年3月7日'),
        ('R019989', 1922, 1924, '7 March 1922 – 22 March 1924', '1922年3月7日—1924年3月22日'),
        ('R019990', 1924, 1926, '22 March 1924 – 23 June 1926 (died in office; Magnús Guðmundsson acted for 15 days, not listed)', '1924年3月22日—1926年6月23日（卒于任上；马格努斯·古兹蒙松代理15日，未列）'),
        ('R019991', 1926, 1927, '8 July 1926 – 28 August 1927', '1926年7月8日—1927年8月28日'),
        ('R019992', 1927, 1932, '28 August 1927 – 3 June 1932', '1927年8月28日—1932年6月3日'),
        ('R019993', 1932, 1934, '3 June 1932 – 28 July 1934', '1932年6月3日—1934年7月28日'),
        ('R019994', 1934, 1942, '28 July 1934 – 16 May 1942', '1934年7月28日—1942年5月16日'),
        ('R019995', 1942, 1942, '16 May – 16 December 1942', '1942年5月16日—12月16日'),
        ('R019996', 1942, 1944, '16 December 1942 – 17 June 1944, a non-parliamentary government (continued in the republic to 21 October 1944)', '1942年12月16日—1944年6月17日，非议会政府（共和国时期延续至1944年10月21日）')]:
    R(ISK, rid, row(rid)['name_en'], row(rid)['name_zh'], s, e, PMS, HG, x_en=xe, x_zh=xz, src=SIP, lst=LIP)

# --- Iceland (republic): presidents and prime ministers
LIH = ('enwiki "President of Iceland"', '英文维基“冰岛总统”')
for rid, s, e, xe, xz in [
        ('R020595', 1944, 1952, '17 June 1944 – 25 January 1952 (died in office)', '1944年6月17日—1952年1月25日（卒于任上）'),
        ('R020599', 1952, 1968, '1 August 1952 – 31 July 1968', '1952年8月1日—1968年7月31日'),
        ('R020605', 1968, 1980, '1 August 1968 – 31 July 1980', '1968年8月1日—1980年7月31日'),
        ('R020612', 1980, 1996, '1 August 1980 – 31 July 1996; the first woman elected head of state', '1980年8月1日—1996年7月31日；首位民选女性国家元首'),
        ('R020617', 1996, 2016, '1 August 1996 – 31 July 2016', '1996年8月1日—2016年7月31日'),
        ('R020623', 2016, 2024, '1 August 2016 – 31 July 2024', '2016年8月1日—2024年7月31日'),
        ('R020627', 2024, '', 'from 1 August 2024', '2024年8月1日起')]:
    R(ISL, rid, row(rid)['name_en'], row(rid)['name_zh'], s, e, PRES, HS, ep='' if e == '' else EX, x_en=xe, x_zh=xz, src=W + ';' + ARCH_IS, lst=LIH)
for rid, s, e, xe, xz in [
        ('R020593', 1944, 1944, 'from the republic (17 June) to 21 October 1944, continuing from the kingdom', '自共和国成立（6月17日）至1944年10月21日，延续王国时期之任期'),
        ('R020594', 1944, 1947, '21 October 1944 – 4 February 1947', '1944年10月21日—1947年2月4日'),
        ('R020596', 1947, 1949, '4 February 1947 – 6 December 1949', '1947年2月4日—1949年12月6日'),
        ('R020597', 1949, 1950, '6 December 1949 – 14 March 1950', '1949年12月6日—1950年3月14日'),
        ('R020598', 1950, 1953, '14 March 1950 – 11 September 1953', '1950年3月14日—1953年9月11日'),
        ('R020600', 1953, 1956, '11 September 1953 – 24 July 1956', '1953年9月11日—1956年7月24日'),
        ('R020601', 1956, 1958, '24 July 1956 – 23 December 1958', '1956年7月24日—1958年12月23日'),
        ('R020602', 1958, 1959, '23 December 1958 – 20 November 1959', '1958年12月23日—1959年11月20日'),
        ('R020603', 1959, 1963, '20 November 1959 – 14 November 1963; Bjarni Benediktsson acted 8 September – 31 December 1961', '1959年11月20日—1963年11月14日；1961年9月8日—12月31日由比亚尼·贝内迪克特松代理'),
        ('R020604', 1963, 1970, '14 November 1963 – 10 July 1970 (died in a fire at Þingvellir)', '1963年11月14日—1970年7月10日（于辛格韦德利火灾中罹难）'),
        ('R020606', 1970, 1971, '10 July 1970 (acting, appointed 10 October) – 14 July 1971', '1970年7月10日（代理，10月10日正式任命）—1971年7月14日'),
        ('R020607', 1971, 1974, '14 July 1971 – 28 August 1974', '1971年7月14日—1974年8月28日'),
        ('R020608', 1974, 1978, '28 August 1974 – 1 September 1978', '1974年8月28日—1978年9月1日'),
        ('R020609', 1978, 1979, '1 September 1978 – 15 October 1979', '1978年9月1日—1979年10月15日'),
        ('R020610', 1979, 1980, '15 October 1979 – 8 February 1980', '1979年10月15日—1980年2月8日'),
        ('R020611', 1980, 1983, '8 February 1980 – 26 May 1983', '1980年2月8日—1983年5月26日'),
        ('R020613', 1983, 1987, '26 May 1983 – 8 July 1987', '1983年5月26日—1987年7月8日'),
        ('R020614', 1987, 1988, '8 July 1987 – 28 September 1988', '1987年7月8日—1988年9月28日'),
        ('R020615', 1988, 1991, '28 September 1988 – 30 April 1991', '1988年9月28日—1991年4月30日'),
        ('R020616', 1991, 2004, '30 April 1991 – 15 September 2004', '1991年4月30日—2004年9月15日'),
        ('R020618', 2004, 2006, '15 September 2004 – 15 June 2006', '2004年9月15日—2006年6月15日'),
        ('R020619', 2006, 2009, '15 June 2006 – 1 February 2009', '2006年6月15日—2009年2月1日'),
        ('R020620', 2009, 2013, '1 February 2009 – 23 May 2013', '2009年2月1日—2013年5月23日'),
        ('R020621', 2013, 2016, '23 May 2013 – 7 April 2016', '2013年5月23日—2016年4月7日'),
        ('R020622', 2016, 2017, '7 April 2016 – 11 January 2017', '2016年4月7日—2017年1月11日'),
        ('R020624', 2017, 2017, '11 January – 30 November 2017', '2017年1月11日—11月30日'),
        ('R020625', 2017, 2024, '30 November 2017 – 9 April 2024', '2017年11月30日—2024年4月9日'),
        ('R020626', 2024, 2024, '9 April – 21 December 2024', '2024年4月9日—12月21日'),
        ('R020628', 2024, '', 'from 21 December 2024', '2024年12月21日起')]:
    R(ISL, rid, row(rid)['name_en'], row(rid)['name_zh'], s, e, PMZ, HG, ep='' if e == '' else EX, x_en=xe, x_zh=xz, src=W + ';' + ALTH_RAD, lst=LIP)
R(ISL, '', 'Bjarni Benediktsson', '比亚尼·贝内迪克特松', 1961, 1961, PMZ, HG, x_en='acting prime minister 8 September – 31 December 1961 during Ólafur Thors\'s illness', x_zh='1961年9月8日—12月31日奥拉福尔·托尔斯患病期间代理总理', src=W + ';' + ALTH_RAD, lst=LIP, acting=T)

LEFT = LEG_RIDS - USED - DROP
assert not LEFT, sorted(LEFT)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F = 'false'
def att(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end']) if s['end'] else None) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo = max(a, s or a)
        hi = (min(b, e) if e else b) if b is not None else (e or None)
        if hi is None or lo <= hi:
            att(pid, attr, val, role, lo, '' if hi is None else hi, primary if first else F, nen, nzh, cert, src)
            first = False
PAG, CATH, PROT, ORTH = 'rel.germanic_paganism', 'rel.catholicism', 'rel.protestantism', 'rel.eastern_orthodoxy'
# Sweden
A(SWE, 'government_type', 'gov.mon.elective', '', 0, 1544, T, 'Kings chosen at the Mora stone and later by the council and estates (Magnus Eriksson\'s law, c. 1350); Gustav Vasa elected 1523', '国王于莫拉石、后由参政院与等级选立（马格努斯·埃里克松法典，约1350年）；古斯塔夫·瓦萨于1523年当选')
A(SWE, 'government_type', 'gov.mon', '', 1544, 1680, F, 'Hereditary monarchy from the Västerås settlement (1544), with the council of the realm and the Riksdag of the Estates', '自韦斯特罗斯协议（1544年）起为世袭君主制，有王国参政院与等级议会')
A(SWE, 'government_type', 'gov.mon.absolute', '', 1680, 1718, F, 'Absolute monarchy declared by the Riksdag of 1680 and 1693', '1680年与1693年议会宣布之专制君主制')
A(SWE, 'government_type', 'gov.mon.constitutional', '', 1718, 1772, F, 'Age of Liberty: the Riksdag of the Estates and the council held power under the Instrument of Government of 1719/1720', '自由时代：依1719/1720年政府组织法由等级议会与参政院掌权')
A(SWE, 'government_type', 'gov.mon.absolute', '', 1772, 1809, F, 'Gustav III\'s coup (1772) and the Act of Union and Security (1789) restored royal autocracy', '古斯塔夫三世政变（1772年）与联合与安全法（1789年）恢复君主专制')
A(SWE, 'government_type', 'gov.mon.constitutional', '', 1809, 0, F, 'Constitutional monarchy under the Instruments of Government of 1809 and 1974; parliamentary government from 1917', '依1809年与1974年政府组织法之君主立宪制；1917年起议会制政府')
A(SWE, 'religion', PAG, 'official', 0, 1000, F, 'Norse paganism; the temple at Uppsala until the late 11th century', '诺斯多神教；乌普萨拉神庙存至11世纪末')
A(SWE, 'religion', CATH, 'official', 1000, 1527, F, 'Catholic Christianity from Olof Skötkonung\'s baptism (c. 1008); the archbishopric of Uppsala from 1164', '自奥洛夫·斯科特科农受洗（约1008年）起为天主教；1164年起设乌普萨拉大主教区')
A(SWE, 'religion', PROT, 'official', 1527, 0, T, 'Lutheran from the Riksdag of Västerås (1527) and the Uppsala synod (1593); state church until 2000', '自韦斯特罗斯议会（1527年）与乌普萨拉宗教会议（1593年）起为路德宗；2000年前为国教')
A(SWE, 'language', 'lang.old_norse', 'official', 0, 1225, F, 'Old Norse (Old East Norse), written in runes; Latin in the church', '古诺斯语（古东诺斯语），以如尼文书写；教会用拉丁语')
A(SWE, 'language', 'lang.latin', 'official', 1000, 1523, F, 'Latin, the language of the church and of royal charters', '拉丁语，教会与王室特许状之语言')
A(SWE, 'language', 'lang.swedish', 'official', 1225, 0, T, 'Swedish, the language of the provincial laws (Västgötalagen, c. 1225) and of the realm', '瑞典语，诸省法（《西约特兰法》，约1225年）与王国之语言')
A(SWE, 'language', 'lang.finnish', 'official', 1250, 1809, F, 'Finnish, the majority language of Finland under Swedish rule (written from the 16th century)', '芬兰语，瑞典统治下芬兰之多数语言（16世纪起成文）')
A(SWE, 'ethnic_group', 'eth.swede', 'ruling', 0, 0, T, 'Swedish houses to 1364; then Mecklenburg, the union kings, the Vasa, Palatinate-Zweibrücken, Hesse, Holstein-Gottorp and Bernadotte (French-born) kings ruling as Swedish kings', '1364年前为瑞典本土家族；其后梅克伦堡、联合诸王、瓦萨、普法尔茨-茨魏布吕肯、黑森、荷尔斯泰因-戈托普与贝尔纳多特（法国出身）诸王以瑞典国王身份统治')
A(SWE, 'ethnic_group', 'eth.swede', 'predominant', 0, 0, F, 'Swedes; Finns (Finland to 1809) and Sámi in the north', '瑞典人；芬兰人（1809年前之芬兰）与北部之萨米人')
A(SWE, 'ethnic_group', 'eth.finn', 'major', 1250, 1809, F, 'Finns, about a quarter of the realm\'s people until the loss of Finland (1809)', '芬兰人，失去芬兰（1809年）前约占王国人口四分之一')
A(SWE, 'capital', 'place.itinerant', 'seat', 0, 1250, F, 'No fixed seat: the kings moved between royal estates (Uppsala öd)', '无固定驻地：诸王巡行于王家庄园（乌普萨拉王田）')
A(SWE, 'capital', 'place.uppsala', 'symbolic', 0, 1250, F, 'Old Uppsala, the cult centre and assembly place of the Svear', '老乌普萨拉，斯维阿人之祭祀中心与集会地')
A(SWE, 'capital', 'place.sigtuna', 'secondary', 0, 1100, F, 'Sigtuna, the royal town and mint of Eric and Olof', '锡格蒂纳，埃里克与奥洛夫之王家城镇与铸币地')
A(SWE, 'capital', 'place.stockholm', 'seat', 1250, 0, T, 'Stockholm, founded under Birger jarl (c. 1250) and the chief royal seat; the capital from Gustav Vasa\'s reign', '斯德哥尔摩，比耶尔伯爵时（约1250年）所建，为主要王居；古斯塔夫·瓦萨时起为首都')
# Norway 1814–
A(NORW, 'government_type', 'gov.mon.constitutional', '', 0, 0, T, 'Constitutional monarchy under the Eidsvoll constitution (1814); parliamentary government from 1884', '依埃兹沃尔宪法（1814年）之君主立宪制；1884年起议会制政府')
A(NORW, 'religion', PROT, 'official', 0, 0, T, 'The Evangelical Lutheran state church; separated from the state as the Church of Norway (2017)', '福音路德宗国教会；2017年作为挪威教会与国家分离')
A(NORW, 'language', 'lang.danish', 'official', 0, 1907, F, 'Dano-Norwegian, the written language until the spelling reform of 1907 began Riksmål/Bokmål', '丹麦—挪威书面语，至1907年拼写改革开启国语/书面挪威语')
A(NORW, 'language', 'lang.norwegian', 'official', 1885, 0, T, 'Norwegian: Landsmål/Nynorsk recognised equal by the Storting (1885), Riksmål/Bokmål from 1907; Sámi official in the Sámi areas (1992)', '挪威语：议会承认乡土语/新挪威语地位平等（1885年），1907年起国语/书面挪威语；萨米语于萨米地区为官方语言（1992年）')
A(NORW, 'ethnic_group', 'eth.norwegian', 'ruling', 0, 0, T, 'Norwegian governments; the union kings were Swedish (Bernadotte), Haakon VII a Danish prince elected king', '挪威政府；联合诸王为瑞典人（贝尔纳多特），哈康七世为当选为王之丹麦王子')
A(NORW, 'ethnic_group', 'eth.norwegian', 'predominant', 0, 0, F, 'Norwegians; Sámi and Kven minorities', '挪威人；萨米与克文少数民族')
A(NORW, 'capital', 'place.oslo', 'seat', 0, 0, T, 'Christiania (Kristiania; Oslo from 1925); the union kings resided mainly in Stockholm; the government sat in London 1940–1945', '克里斯蒂安尼亚（1925年起称奥斯陆）；联合诸王主要居于斯德哥尔摩；1940—1945年政府驻伦敦')
# Finland
A(FIN, 'government_type', 'gov.provisional', '', 0, 1919, T, 'The Senate and Parliament, then the regents, under the Instrument of Government of 1772 until the form of state was settled', '国体确定前，依1772年政府组织法由参政院与议会、继由摄政执政')
A(FIN, 'government_type', 'gov.rep.semi_presidential', '', 1919, 0, F, 'Republic under the Constitution Act of 1919 with a strong president; the constitution of 2000 moved it towards parliamentary government', '依1919年宪法之共和国，总统权力强大；2000年宪法转向议会制')
A(FIN, 'religion', PROT, 'official', 0, 0, T, 'The Evangelical Lutheran Church of Finland, a national church beside the Orthodox Church (both with official status)', '芬兰福音路德教会为国家教会，与东正教会同具官方地位')
A(FIN, 'religion', ORTH, 'official', 0, 0, F, 'The Finnish Orthodox Church, the second national church (1918)', '芬兰东正教会，第二国家教会（1918年）')
A(FIN, 'language', 'lang.finnish', 'official', 0, 0, T, 'Finnish, official with Swedish (Constitution Act of 1919)', '芬兰语，与瑞典语同为官方语言（1919年宪法）')
A(FIN, 'language', 'lang.swedish', 'official', 0, 0, F, 'Swedish, the second national language', '瑞典语，第二国家语言')
A(FIN, 'ethnic_group', 'eth.finn', 'ruling', 0, 0, T, 'Finnish governments, with the Swedish-speaking minority prominent in the early decades', '芬兰政府，早期数十年瑞典语少数群体地位突出')
A(FIN, 'ethnic_group', 'eth.finn', 'predominant', 0, 0, F, 'Finns; Swedish-speaking Finns (about 11 per cent in 1920, 5 per cent today) and Sámi', '芬兰人；瑞典语芬兰人（1920年约11%，今约5%）与萨米人')
A(FIN, 'capital', 'place.helsinki', 'seat', 0, 0, T, 'Helsinki', '赫尔辛基')
A(FIN, 'capital', 'place.vaasa', 'secondary', 1918, 1918, F, 'Vaasa, the seat of the White Senate during the civil war (January–May 1918)', '瓦萨，内战期间白军参政院所在地（1918年1—5月）')
# Kingdom of Iceland and Iceland
for pid, gov, gnen, gnzh in [(ISK, 'gov.mon.constitutional', 'Constitutional monarchy in personal union with Denmark under the constitution of 1920', '依1920年宪法与丹麦共主之君主立宪制'),
                              (ISL, 'gov.rep.parliamentary', 'Parliamentary republic under the constitution of 1944, with a directly elected president', '依1944年宪法之议会共和制，总统直选')]:
    A(pid, 'government_type', gov, '', 0, 0, T, gnen, gnzh)
    A(pid, 'religion', PROT, 'official', 0, 0, T, 'The Evangelical Lutheran national church (Þjóðkirkjan)', '福音路德宗国家教会')
    A(pid, 'language', 'lang.icelandic', 'official', 0, 0, T, 'Icelandic', '冰岛语')
    A(pid, 'ethnic_group', 'eth.icelander', 'ruling', 0, 0, T, 'Icelandic governments (the king was Danish to 1944)' if pid == ISK else 'Icelandic governments', '冰岛政府（1944年前国王为丹麦人）' if pid == ISK else '冰岛政府')
    A(pid, 'ethnic_group', 'eth.icelander', 'predominant', 0, 0, F, 'Icelanders', '冰岛人')
    A(pid, 'capital', 'place.reykjavik', 'seat', 0, 0, T, 'Reykjavík', '雷克雅未克')

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def M(a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh)
def G(a, ay, name, yrs, p, py, pm, pc, pen, pzh, aen='', azh=''):
    zy = yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, 'probable', p, py, pm, W, pc, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km² (with inland waters).' + (' ' + aen if aen else '') + ' ' + pen,
             f'面积：Cliopatria“{name}”{zy}年多边形，{a:g}千平方公里（含内陆水域）。' + azh + pzh)
def DV(a, ay, p, py, pm, pc, aen, azh, pen, pzh):
    return M(a, ay, 'derived', CLIO, 'probable', p, py, pm, W, pc, aen + ' ' + pen, azh + pzh)
EST = lambda yr, v, basis_en, basis_zh: (f'Population: estimate for {yr}, about {v} million ({basis_en}).', f'人口：{yr}年估计，约{v}百万（{basis_zh}）。')
CEN = lambda yr, v, basis_en, basis_zh: (f'Population: {basis_en} {yr}, {v} million.', f'人口：{yr}年{basis_zh}，{v}百万。')
KS, SE, UKSN, KN, RF, KI, RI = 'Kingdom of Sweden', 'Swedish Empire', 'United Kingdoms of Sweden and Norway', 'Kingdom of Norway', 'Republic of Finland', 'Kingdom of Iceland', 'Republic of Iceland'
SWE_DER = ('Area: derived, Sweden within its borders after 1809 as Cliopatria\'s "Kingdom of Sweden" 1905–1907 (458.4 thousand km²); its "United Kingdoms of Sweden and Norway" 1815–1904 (804.3) includes Norway, a polity of its own.',
           '面积：推算，1809年后之瑞典疆域，同Cliopatria“瑞典王国”1905—1907年（458.4千平方公里）；其“瑞典—挪威联合王国”1815—1904年（804.3）含另为政权之挪威。')
MEAS = {
    SWE: [G(145.6, 1020, KS, '1015–1027', 0.4, 1020, 'estimate', 'disputed', *EST(1020, '0.4', 'Svealand and Götaland, about 0.3–0.5 million', '斯维阿兰与约塔兰，约0.3—0.5百万')),
          G(145.6, 1100, KS, '1056–1205', 0.5, 1100, 'estimate', 'disputed', *EST(1100, '0.5', 'about 0.4–0.6 million', '约0.4—0.6百万')),
          G(146.6, 1230, KS, '1220–1249', 0.6, 1230, 'estimate', 'disputed', *EST(1230, '0.6', 'about 0.5–0.7 million; Finland only in part', '约0.5—0.7百万；芬兰仅部分')),
          G(198.8, 1300, KS, '1294–1313', 0.9, 1300, 'estimate', 'disputed', *EST(1300, '0.9', 'Sweden about 0.7 million and southwestern Finland before the Black Death', '黑死病前瑞典约0.7百万加芬兰西南部'),
            'Cliopatria\'s polygons draw only part of the Norrland coast and of Finland in these years.', '此期Cliopatria多边形仅绘诺尔兰沿岸与芬兰之一部。'),
          G(376.1, 1350, KS, '1344–1374', 1.0, 1345, 'estimate', 'disputed', *EST(1345, '1.0', 'Sweden with Finland before the Black Death of 1350', '1350年黑死病前瑞典含芬兰'),
            'With Finland and Scania (held 1332–1360).', '含芬兰与斯堪尼亚（1332—1360年据有）。'),
          G(455.9, 1510, KS, '1502–1520', 0.9, 1500, 'estimate', 'disputed', *EST(1500, '0.9', 'Sweden about 0.65 million and Finland about 0.25', '瑞典约0.65百万，芬兰约0.25'),
            'Cliopatria draws Sweden inside its Kalmar Union composite 1402–1501 and 1521–1525; the 1502–1520 polygon is the Sture regents\' Sweden with Finland.', 'Cliopatria于1402—1501年与1521—1525年将瑞典并入卡尔马联合复合体；1502—1520年多边形为斯图雷摄政时期含芬兰之瑞典。'),
          G(673.1, 1530, KS, '1526–1563', 1.0, 1530, 'estimate', 'disputed', *EST(1530, '1.0', 'Sweden about 0.75 million and Finland about 0.3', '瑞典约0.75百万，芬兰约0.3')),
          G(716.3, 1600, KS, '1595–1611', 1.25, 1600, 'estimate', 'disputed', *EST(1600, '1.25', 'Sweden about 0.9 million, Finland about 0.35, with Estonia', '瑞典约0.9百万，芬兰约0.35，含爱沙尼亚'),
            'With Estonia (from 1561).', '含爱沙尼亚（1561年起）。'),
          G(1024.8, 1633, SE, '1632–1635', 2.5, 1660, 'estimate', 'disputed', *EST(1660, '2.5', 'Sweden and Finland about 1.6 million with the Baltic and German provinces', '瑞典与芬兰约1.6百万，加波罗的海与德意志诸省'),
            'The greatest extent, with the Baltic provinces and the occupied German lands during the Thirty Years\' War.', '最大疆域，含波罗的海诸省与三十年战争中所占德意志之地。'),
          G(919.1, 1690, SE, '1683–1701', 2.5, 1700, 'estimate', 'disputed', *EST(1700, '2.5', 'Sweden 1.4 million, Finland 0.4, the Baltic and German provinces about 0.7', '瑞典1.4百万，芬兰0.4，波罗的海与德意志诸省约0.7')),
          G(790.0, 1750, SE, '1744–1761', 2.3, 1750, 'census', 'probable', 'Population: Tabellverket 1750, Sweden 1.78 million with Finland about 0.42, and Swedish Pomerania (2.3 million).', '人口：1750年人口统计署，瑞典1.78百万加芬兰约0.42及瑞典属波美拉尼亚（2.3百万）。'),
          G(790.0, 1790, SE, '1763–1808', 3.2, 1800, 'census', 'probable', 'Population: Tabellverket 1800, Sweden 2.35 million with Finland about 0.83 (3.2 million).', '人口：1800年人口统计署，瑞典2.35百万加芬兰约0.83（3.2百万）。'),
          DV(458.4, 1840, 3.14, 1840, 'census', 'probable', *SWE_DER, *CEN(1840, '3.14', 'census of', '普查')),
          DV(458.4, 1900, 5.14, 1900, 'census', 'probable', *SWE_DER, *CEN(1900, '5.14', 'census of', '普查')),
          G(458.4, 1950, KS, '1945–2023', 7.04, 1950, 'census', 'probable', *CEN(1950, '7.04', 'official figure for', '官方数据')),
          G(458.4, 1990, KS, '1945–2023', 8.59, 1990, 'census', 'probable', *CEN(1990, '8.59', 'official figure for', '官方数据')),
          G(458.4, 2024, KS, '2024', 10.61, 2025, 'published', 'probable', *CEN(2025, '10.61', 'official figure for', '官方数据'))],
    NORW: [G(346.3, 1814, KN, '1814', 1.49, 1855, 'census', 'probable', *CEN(1855, '1.49', 'census of', '普查'),
             'Cliopatria draws Norway 1815–1904 only inside its union layer (804.3 thousand km² with Sweden).', 'Cliopatria仅于联合图层内绘1815—1904年之挪威（含瑞典804.3千平方公里）。'),
           DV(346.3, 1900, 2.24, 1900, 'census', 'probable', 'Area: derived, as Cliopatria\'s "Kingdom of Norway" of 1814 and 1905–1921 (346.3 thousand km²).', '面积：推算，同Cliopatria 1814年及1905—1921年“挪威王国”（346.3千平方公里）。',
              *CEN(1900, '2.24', 'census of', '普查')),
           G(420.7, 1930, KN, '1926–1931', 2.81, 1930, 'census', 'probable', *CEN(1930, '2.81', 'census of', '普查'), 'With Svalbard (from 1925) and Jan Mayen.', '含斯瓦尔巴（1925年起）与扬马延。'),
           G(420.7, 1960, KN, '1945–2023', 3.59, 1960, 'census', 'probable', *CEN(1960, '3.59', 'census of', '普查')),
           G(420.7, 2024, KN, '2024', 5.59, 2025, 'published', 'probable', *CEN(2025, '5.59', 'official figure for', '官方数据'))],
    FIN: [G(376.5, 1918, RF, '1918–1919', 3.1, 1918, 'estimate', 'probable', *EST(1918, '3.1', 'Statistics Finland series', '芬兰统计局数据')),
          G(376.7, 1930, RF, '1920–1939', 3.46, 1930, 'census', 'probable', *CEN(1930, '3.46', 'official figure for', '官方数据'), 'With Petsamo (1920–1944).', '含佩琴加（1920—1944年）。'),
          G(346.1, 1940, RF, '1940–1941', 3.7, 1940, 'census', 'probable', *CEN(1940, '3.70', 'official figure for', '官方数据'),
            'After the cessions of the Moscow Peace (1940); the East Karelian lands occupied 1941–1944 (Cliopatria 1942–1943, 447.7) were a military occupation.', '莫斯科和约（1940年）割地后；1941—1944年所占东卡累利阿（Cliopatria 1942—1943年447.7）为军事占领。'),
          G(337.2, 1950, RF, '1945–2023', 4.03, 1950, 'census', 'probable', *CEN(1950, '4.03', 'official figure for', '官方数据')),
          G(337.2, 1970, RF, '1945–2023', 4.6, 1970, 'census', 'probable', *CEN(1970, '4.60', 'official figure for', '官方数据')),
          G(337.2, 1990, RF, '1945–2023', 5.0, 1990, 'census', 'probable', *CEN(1990, '5.00', 'official figure for', '官方数据')),
          G(337.2, 2024, RF, '2024', 5.65, 2025, 'published', 'probable', *CEN(2025, '5.65', 'official figure for', '官方数据'))],
    ISK: [G(112.1, 1930, KI, '1918–1938', 0.11, 1930, 'census', 'probable', *CEN(1930, '0.106', 'official figure for', '官方数据')),
          DV(112.1, 1942, 0.12, 1940, 'census', 'probable', 'Area: derived, as Cliopatria\'s "Kingdom of Iceland" (1918–1939, 112.1 thousand km²).', '面积：推算，同Cliopatria“冰岛王国”（1918—1939年，112.1千平方公里）。',
             *CEN(1940, '0.120', 'official figure for', '官方数据'))],
    ISL: [G(112.1, 1950, RI, '1946–2023', 0.14, 1950, 'census', 'probable', *CEN(1950, '0.141', 'official figure for', '官方数据')),
          G(112.1, 1970, RI, '1946–2023', 0.2, 1970, 'census', 'probable', *CEN(1970, '0.204', 'official figure for', '官方数据')),
          G(112.1, 1990, RI, '1946–2023', 0.25, 1990, 'census', 'probable', *CEN(1990, '0.254', 'official figure for', '官方数据')),
          G(112.1, 2000, RI, '1946–2023', 0.28, 2000, 'census', 'probable', *CEN(2000, '0.279', 'official figure for', '官方数据')),
          G(112.1, 2024, RI, '2024', 0.38, 2024, 'published', 'probable', *CEN(2024, '0.384', 'official figure for', '官方数据'))]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in LEG:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    # Sweden
    ('Baptism of Olof Skötkonung', '奥洛夫·斯科特科农受洗', 'evt.conversion', 1008, 1008, [(SWE, 'party', '')],
     'Olof Skötkonung, the first Christian king of Sweden, was baptised (traditionally at Husaby, c. 1008); the temple at Uppsala survived until the late 11th century.',
     '瑞典首位基督徒国王奥洛夫·斯科特科农受洗（传统上于胡萨比，约1008年）；乌普萨拉神庙存至11世纪末。', dict(source=W + ';' + HIST_SE, start_precision='circa', end_precision='circa')),
    ('Battle of the Helgeå', '黑尔格河之战', 'evt.battle', 1026, 1026, [(SWE, 'party', ''), (DEN, 'party', ''), (NOR_MED, 'party', '')],
     'Anund Jacob of Sweden and Olaf II of Norway fought Cnut the Great at the Helgeå in Scania; Cnut kept Denmark and soon took Norway (1028).',
     '瑞典之阿农德·雅各布与挪威之奥拉夫二世于斯堪尼亚黑尔格河与克努特大帝交战；克努特保住丹麦，不久夺取挪威（1028年）。', dict(start_precision='circa', end_precision='circa')),
    ('Nyköping Banquet', '尼雪平宴会', 'evt.succession', 1317, 1318, [(SWE, 'party', '')],
     'King Birger seized his brothers, the dukes Eric and Valdemar, at Nyköping (10–11 December 1317); they died in prison, their followers drove Birger out (1318) and elected Eric\'s son Magnus (1319).',
     '比耶尔王于尼雪平拘捕其弟埃里克与瓦尔德马二公爵（1317年12月10—11日）；二人死于狱中，其追随者逐比耶尔（1318年）并选埃里克之子马格努斯为王（1319年）。', {}),
    ('Black Death in Sweden', '瑞典黑死病', 'evt.epidemic', 1350, 1351, [(SWE, 'party', '')],
     'The plague reached Sweden in 1350 and killed perhaps a third of the population; the recovery took more than a century.', '瘟疫于1350年传入瑞典，或致三分之一人口死亡；恢复历时一个多世纪。', {}),
    ('Engelbrekt rebellion', '恩格尔布雷克特起义', 'evt.revolt', 1434, 1436, [(SWE, 'party', ''), (DEN, 'party', '')],
     'The miners of Bergslagen under Engelbrekt Engelbrektsson rose against Eric of Pomerania\'s bailiffs; the Arboga meeting (1435) chose Engelbrekt captain of the realm; he was murdered in 1436 (X0873).',
     '贝里斯拉根矿工在恩格尔布雷克特·恩格尔布雷克松领导下反抗波美拉尼亚的埃里克之地方官；阿尔博加会议（1435年）推举其为王国统帅；1436年遇害（X0873）。', {}),
    ('Swedish War of Liberation', '瑞典解放战争', 'evt.independence', 1521, 1523, [(SWE, 'party', ''), (DEN, 'party', '')],
     'After the Stockholm Bloodbath Gustav Vasa raised Dalarna against Christian II, was chosen regent (1521) and king at Strängnäs (6 June 1523); Stockholm fell on 17 June 1523 and the Kalmar Union ended.',
     '斯德哥尔摩惨案后古斯塔夫·瓦萨于达拉纳起兵反克里斯蒂安二世，1521年获选摄政，1523年6月6日于斯特兰奈斯即位；斯德哥尔摩于1523年6月17日陷落，卡尔马联合终结。', dict(source=W + ';' + HIST_SE)),
    ('Riksdag of Västerås (1527)', '韦斯特罗斯议会（1527年）', 'evt.religious', 1527, 1527, [(SWE, 'party', '')],
     'The Riksdag gave the crown the church\'s estates and freed it from Rome, opening the Lutheran Reformation in Sweden (confirmed at the Uppsala synod, 1593).',
     '议会将教会产业划归王室并脱离罗马，开启瑞典路德宗宗教改革（1593年乌普萨拉宗教会议确认）。', {}),
    ('Hereditary settlement of Västerås', '韦斯特罗斯世袭协议', 'evt.constitution', 1544, 1544, [(SWE, 'party', 'phase')],
     'The Riksdag at Västerås made the crown hereditary in Gustav Vasa\'s house (the succession pact of 1544), ending the elective kingship.',
     '韦斯特罗斯议会定王位于古斯塔夫·瓦萨家族世袭（1544年继承协定），终结选立王制。', {}),
    ('Northern Seven Years\' War', '北方七年战争', 'evt.war', 1563, 1570, [(SWE, 'party', ''), (DEN, 'party', '')],
     'Eric XIV fought Frederick II of Denmark, Lübeck and Poland for the Baltic trade and the three crowns; the Peace of Stettin (1570) restored the status quo.',
     '埃里克十四世为争夺波罗的海贸易与三王冠与丹麦弗雷德里克二世、吕贝克及波兰交战；什切青和约（1570年）恢复原状。', {}),
    ('Thirty Years\' War', '三十年战争', 'evt.war', 1618, 1648, [(HRE, 'party', ''), (SWE, 'party', ''), (DEN, 'party', '')],
     'The war in the Empire, which Denmark entered (1625–1629) and Sweden under Gustav II Adolf joined in 1630 (Breitenfeld 1631, Lützen 1632), ending with the Peace of Westphalia.',
     '帝国境内之战争，丹麦于1625—1629年参战，瑞典于1630年在古斯塔夫二世·阿道夫率领下加入（布赖滕费尔德1631年、吕岑1632年），以威斯特伐利亚和约告终。', {}),
    ('Treaty of Brömsebro (1645)', '布伦瑟布鲁条约（1645年）', 'evt.treaty', 1645, 1645, [(SWE, 'party', ''), (DEN, 'party', '')],
     'After the Torstenson War Denmark ceded Gotland, Ösel, Jämtland and Härjedalen and pledged Halland to Sweden, and freed Swedish ships from the Sound Dues.',
     '托尔斯滕松战争后丹麦将哥得兰、厄塞尔、耶姆特兰与海里耶达伦割让瑞典，典押哈兰，并免瑞典船只缴纳松德海峡税。', {}),
    ('Peace of Westphalia', '威斯特伐利亚和约', 'evt.treaty', 1648, 1648, [(HRE, 'party', ''), (SWE, 'party', '')],
     'The treaties of Osnabrück and Münster ended the Thirty Years\' War; Sweden gained Western Pomerania, Wismar and Bremen-Verden as fiefs of the Empire.',
     '奥斯纳布吕克与明斯特条约结束三十年战争；瑞典获得西波美拉尼亚、维斯马与不来梅-费尔登，作为帝国封地。', {}),
    ('Scanian War', '斯堪尼亚战争', 'evt.war', 1675, 1679, [(SWE, 'party', ''), (DEN, 'party', '')],
     'Denmark tried to retake Scania while Sweden fought Brandenburg as France\'s ally (Lund 1676); the peace of Lund (1679) left the borders unchanged.',
     '丹麦试图收复斯堪尼亚，瑞典则作为法国盟友与勃兰登堡交战（隆德之战1676年）；隆德和约（1679年）维持边界不变。', {}),
    ('Riksdag of 1680', '1680年议会', 'evt.constitution', 1680, 1680, [(SWE, 'party', 'phase')],
     'The Riksdag approved the great reduction of crown lands and declared the king responsible only to God, establishing Charles XI\'s absolute monarchy.',
     '议会批准大规模收回王室土地，并宣布国王仅对上帝负责，确立卡尔十一世之专制君主制。', {}),
    ('Instrument of Government (1719)', '政府组织法（1719年）', 'evt.constitution', 1719, 1720, [(SWE, 'party', '')],
     'After Charles XII\'s death the Riksdag ended absolutism; the Instruments of Government of 1719 and 1720 put power in the Estates and the council (the Age of Liberty).',
     '卡尔十二世死后议会终结专制；1719年与1720年政府组织法将权力交予等级议会与参政院（自由时代）。', {}),
    ('Treaty of Nystad', '尼斯塔德条约', 'evt.treaty', 1721, 1721, [(SWE, 'party', ''), (RUS, 'party', '')],
     'Sweden ceded Livonia, Estonia, Ingria and part of Karelia to Russia, ending the Great Northern War (E03834) and its great-power age.',
     '瑞典将立窝尼亚、爱沙尼亚、英格里亚与卡累利阿一部割让俄国，结束大北方战争（E03834）及其大国时代。', {}),
    ('Revolution of 1772', '1772年政变', 'evt.coup', 1772, 1772, [(SWE, 'party', 'phase')],
     'Gustav III\'s bloodless coup (19 August 1772) ended the Age of Liberty; the Act of Union and Security (1789) made him nearly absolute.',
     '古斯塔夫三世之不流血政变（1772年8月19日）终结自由时代；联合与安全法（1789年）使其近乎专制。', {}),
    ('Finnish War', '芬兰战争', 'evt.war', 1808, 1809, [(SWE, 'party', ''), (RUS, 'party', '')],
     'Russia, allied with Napoleon, conquered Finland from Sweden; the defeat led to the coup against Gustav IV Adolf (13 March 1809).',
     '与拿破仑结盟之俄国自瑞典手中征服芬兰；战败导致推翻古斯塔夫四世·阿道夫之政变（1809年3月13日）。', {}),
    ('Treaty of Fredrikshamn', '弗雷德里克港条约', 'evt.treaty', 1809, 1809, [(SWE, 'party', ''), (RUS, 'party', '')],
     'Sweden ceded Finland and the Åland Islands to Russia (17 September 1809); Finland became a grand duchy under the emperor (S227 R3 a).',
     '瑞典将芬兰与奥兰群岛割让俄国（1809年9月17日）；芬兰成为皇帝治下之大公国（S227 R3 a）。', {}),
    ('Instrument of Government (1809)', '政府组织法（1809年）', 'evt.constitution', 1809, 1809, [(SWE, 'party', 'phase')],
     'The constitution of 6 June 1809 divided power between the king and the Riksdag; it stayed in force until 1974.', '1809年6月6日宪法在国王与议会间划分权力；施行至1974年。', {}),
    ('Swedish–Norwegian War (1814)', '瑞典—挪威战争（1814年）', 'evt.war', 1814, 1814, [(SWE, 'party', ''), (NORW, 'party', '')],
     'Crown Prince Charles John invaded Norway (26 July 1814); the Convention of Moss (14 August) kept the Eidsvoll constitution in exchange for a union under the Swedish king.',
     '王储卡尔·约翰入侵挪威（1814年7月26日）；莫斯协定（8月14日）以接受瑞典国王为联合之君换取保留埃兹沃尔宪法。', dict(source=W + ';' + REGJ_KONGE)),
    ('Riksdag reform of 1866', '1866年议会改革', 'evt.reform', 1866, 1866, [(SWE, 'party', 'phase')],
     'Louis De Geer\'s reform replaced the Riksdag of the Estates with a bicameral parliament.', '路易斯·德吉尔之改革以两院制议会取代等级议会。', {}),
    ('Introduction of parliamentarism in Norway', '挪威议会制之确立', 'evt.reform', 1884, 1884, [(NORW, 'party', 'phase')],
     'The Court of Impeachment removed Selmer\'s government (February 1884) and Oscar II appointed Johan Sverdrup, leader of the Storting majority (26 June 1884).',
     '弹劾法庭罢免塞尔默政府（1884年2月），奥斯卡二世任命议会多数领袖约翰·斯韦尔德鲁普（1884年6月26日）。', dict(source=W + ';' + SNL_PM)),
    ('Dissolution of the union between Norway and Sweden', '挪威与瑞典联合之解散', 'evt.independence', 1905, 1905, [(NORW, 'party', 'phase'), (SWE, 'party', '')],
     'The Storting declared on 7 June 1905 that Oscar II had ceased to act as king of Norway; a referendum (13 August) and the Karlstad agreement led Sweden to recognise the dissolution (26 October).',
     '1905年6月7日挪威议会宣布奥斯卡二世已停止行使挪威国王职能；经公投（8月13日）与卡尔斯塔德协议，瑞典承认联合解散（10月26日）。', dict(source=W + ';' + REGJ_KONGE)),
    ('Breakthrough of parliamentarism in Sweden', '瑞典议会制之确立', 'evt.reform', 1917, 1917, [(SWE, 'party', 'phase')],
     'After the election of 1917 Gustaf V had to appoint Nils Edén\'s Liberal–Social Democratic government from the Riksdag majority (19 October 1917): parliamentary government in practice.',
     '1917年大选后古斯塔夫五世不得不依议会多数任命尼尔斯·埃登之自由党—社会民主党政府（1917年10月19日）：事实上之议会制政府。', dict(source=W + ';' + RIKSDAG_GOV)),
    ('Instrument of Government (1974)', '政府组织法（1974年）', 'evt.constitution', 1975, 1975, [(SWE, 'party', 'phase')],
     'The new constitution, in force from 1 January 1975, made parliamentary government law and left the king a ceremonial role.', '新宪法自1975年1月1日起施行，将议会制入法，国王仅保留礼仪职能。', {}),
    ('1995 enlargement of the European Union', '1995年欧盟扩大', 'evt.treaty', 1995, 1995, [(SWE, 'party', 'phase'), (FIN, 'party', 'phase')],
     'Sweden, Finland and Austria joined the European Union on 1 January 1995 after referendums in 1994; Norway\'s voters rejected membership.', '瑞典、芬兰与奥地利经1994年公投后于1995年1月1日加入欧洲联盟；挪威选民否决加入。', {}),
    ('Finnish accession to NATO', '芬兰加入北约', 'evt.treaty', 2023, 2023, [(FIN, 'party', '')],
     'Finland joined NATO on 4 April 2023, applying after the Russian invasion of Ukraine (May 2022).', '芬兰于2023年4月4日加入北约，系俄罗斯入侵乌克兰后（2022年5月）提出申请。', {}),
    ('Swedish accession to NATO', '瑞典加入北约', 'evt.treaty', 2024, 2024, [(SWE, 'party', '')],
     'Sweden joined NATO on 7 March 2024, ending its policy of non-alignment.', '瑞典于2024年3月7日加入北约，结束不结盟政策。', {}),
    # Norway
    ('Constitution of Norway', '挪威宪法', 'evt.constitution', 1814, 1814, [(NORW, 'party', 'start')],
     'The constituent assembly at Eidsvoll signed the constitution on 17 May 1814 and elected Christian Frederick king; revised on 4 November 1814 for the union with Sweden.',
     '埃兹沃尔制宪会议于1814年5月17日签署宪法并选克里斯蒂安·弗雷德里克为王；1814年11月4日为与瑞典联合而修订。', dict(source=W + ';' + REGJ_KONGE)),
    ('German invasion of Norway', '德国入侵挪威', 'evt.invasion', 1940, 1940, [(GRE, 'party', ''), (NORW, 'party', 'end')],
     'Germany invaded Norway on 9 April 1940; after two months of fighting the king and government left Tromsø for London (7 June) and the army in the north capitulated (10 June).',
     '德国于1940年4月9日入侵挪威；经两个月战斗，国王与政府离开特罗姆瑟赴伦敦（6月7日），北部军队投降（6月10日）。', dict(source=W + ';' + NSTN_JANMAYEN)),
    ('Liberation of Finnmark', '芬马克解放', 'evt.restoration', 1944, 1945, [(USSR, 'party', ''), (NORW, 'party', 'start')],
     'The Red Army entered Norway on 25 October 1944; Norwegian troops and a military mission reached Kirkenes on 10 November and restored Norwegian administration in East Finnmark, while the Germans burned the rest of Finnmark in retreat.',
     '红军于1944年10月25日进入挪威；挪威军队与军事使团于11月10日抵达希尔克内斯，在东芬马克恢复挪威行政，德军撤退时焚毁芬马克其余地区。', dict(source=W + ';' + UWP_FINNMARK)),
    ('Founding of NATO', '北约成立', 'evt.treaty', 1949, 1949, [(NORW, 'party', ''), (ISL, 'party', ''), (DEN, 'party', ''), (UK, 'party', ''), (USA_, 'party', '')],
     'The North Atlantic Treaty was signed in Washington on 4 April 1949 by twelve founding members, among them Norway, Denmark and Iceland.', '1949年4月4日十二个创始成员国于华盛顿签署北大西洋公约，其中包括挪威、丹麦与冰岛。', {}),
    ('Norwegian European Communities referendum (1972)', '挪威欧洲共同体公投（1972年）', 'evt.election', 1972, 1972, [(NORW, 'party', 'phase')],
     'On 24–25 September 1972, 53.5 per cent of voters rejected membership of the European Communities; Bratteli\'s government resigned.', '1972年9月24—25日，53.5%之选民否决加入欧洲共同体；布拉特利政府辞职。', {}),
    ('European Economic Area', '欧洲经济区', 'evt.treaty', 1994, 1994, [(NORW, 'party', ''), (ISL, 'party', 'phase')],
     'The EEA Agreement entered into force on 1 January 1994, joining Norway and Iceland (with Liechtenstein from 1995) to the EU\'s internal market.', '欧洲经济区协定于1994年1月1日生效，使挪威与冰岛（1995年起另有列支敦士登）加入欧盟内部市场。', {}),
    # Finland
    ('Finnish Declaration of Independence', '芬兰独立宣言', 'evt.independence', 1917, 1917, [(FIN, 'party', 'start')],
     'The Senate under Svinhufvud declared Finland independent and Parliament approved it on 6 December 1917; Soviet Russia recognised it on 4 January 1918.',
     '斯温胡武德领导之参政院宣布芬兰独立，议会于1917年12月6日批准；苏俄于1918年1月4日承认。', dict(source=W + ';' + VN_GOV)),
    ('Finnish Civil War', '芬兰内战', 'evt.civil_war', 1918, 1918, [(FIN, 'party', '')],
     'The Reds of the People\'s Delegation (X0876) fought the Senate\'s White army under Mannerheim from 27 January to 15 May 1918; German troops helped take Helsinki; about 36,000 died, many in prison camps.',
     '人民代表团之红军（X0876）与曼纳海姆指挥之参政院白军于1918年1月27日至5月15日交战；德军助取赫尔辛基；约3.6万人死亡，多死于战俘营。', {}),
    ('Constitution Act of Finland (1919)', '芬兰宪法（1919年）', 'evt.constitution', 1919, 1919, [(FIN, 'party', 'phase')],
     'Confirmed by the regent Mannerheim on 17 July 1919, it made Finland a republic with a strong president; Ståhlberg was elected the first president (25 July).',
     '摄政曼纳海姆于1919年7月17日批准，使芬兰成为总统权力强大之共和国；斯托尔贝里当选首任总统（7月25日）。', {}),
    ('Continuation War', '继续战争', 'evt.war', 1941, 1944, [(FIN, 'party', ''), (USSR, 'party', ''), (GRE, 'party', '')],
     'Finland fought the Soviet Union beside Germany from 25 June 1941, retook the lands ceded in 1940 and occupied East Karelia, until the Soviet offensive of 1944 and the armistice (19 September 1944).',
     '芬兰自1941年6月25日起与德国并肩对苏作战，收复1940年割地并占领东卡累利阿，至1944年苏军攻势与停战（1944年9月19日）止。', {}),
    ('Moscow Armistice', '莫斯科停战协定', 'evt.treaty', 1944, 1944, [(FIN, 'party', 'phase'), (USSR, 'party', '')],
     'Finland accepted the 1940 border, ceded Petsamo, leased Porkkala and undertook to expel the German troops (19 September 1944), under an Allied Control Commission.',
     '芬兰接受1940年边界，割让佩琴加，租让波卡拉，并承诺驱逐德军（1944年9月19日），由盟国管制委员会监督。', {}),
    ('Lapland War', '拉普兰战争', 'evt.war', 1944, 1945, [(FIN, 'party', ''), (GRE, 'party', '')],
     'Under the armistice Finland drove the German 20th Mountain Army out of Lapland (September 1944 – April 1945); the Germans burned Rovaniemi and much of the north.',
     '依停战协定芬兰将德国第20山地集团军逐出拉普兰（1944年9月—1945年4月）；德军焚毁罗瓦涅米及北部大片地区。', {}),
    ('Paris Peace Treaty with Finland', '对芬兰巴黎和约', 'evt.treaty', 1947, 1947, [(FIN, 'party', ''), (USSR, 'party', '')],
     'Signed on 10 February 1947, it confirmed the armistice cessions, war reparations and limits on Finland\'s forces.', '1947年2月10日签署，确认停战割地、战争赔款与对芬兰军力之限制。', {}),
    ('Finno-Soviet Treaty of 1948', '1948年芬苏条约', 'evt.treaty', 1948, 1948, [(FIN, 'party', ''), (USSR, 'party', '')],
     'The Agreement of Friendship, Cooperation and Mutual Assistance (6 April 1948) bound Finland to resist an attack through its territory and shaped its neutrality until 1992.',
     '友好合作互助协定（1948年4月6日）规定芬兰须抵御经其领土之进攻，并塑造其中立至1992年。', {}),
    # Iceland
    ('Danish–Icelandic Act of Union', '丹麦—冰岛联合法', 'evt.treaty', 1918, 1918, [(ISK, 'party', 'start'), (DEN, 'party', '')],
     'In force on 1 December 1918, it made Iceland a sovereign kingdom in personal union with Denmark, open to revision after 25 years.', '1918年12月1日生效，使冰岛成为与丹麦共主之主权王国，25年后可修订。', dict(source=W + ';' + ALTH_RAD)),
    ('Invasion of Iceland', '入侵冰岛', 'evt.invasion', 1940, 1940, [(UK, 'party', ''), (ISK, 'party', 'phase')],
     'British forces landed at Reykjavík on 10 May 1940, a month after the Althing had assumed the king\'s powers; American forces replaced them by agreement from July 1941.',
     '英军于1940年5月10日在雷克雅未克登陆，时阿尔庭接掌王权方一月；1941年7月起依协议由美军接替。', {}),
    ('Proclamation of the Icelandic republic', '冰岛共和国宣告成立', 'evt.independence', 1944, 1944, [(ISK, 'party', 'end'), (ISL, 'party', 'start')],
     'After a referendum (20–23 May 1944) the Althing ended the union with Denmark and proclaimed the republic at Þingvellir on 17 June 1944; Sveinn Björnsson became president.',
     '经公投（1944年5月20—23日）后，阿尔庭终结与丹麦之联合，并于1944年6月17日在辛格韦德利宣告共和国成立；斯韦因·比约恩松任总统。', dict(source=W + ';' + ARCH_IS)),
    ('Cod Wars', '鳕鱼战争', 'evt.war', 1958, 1976, [(ISL, 'party', 'phase'), (UK, 'party', '')],
     'Three confrontations (1958–1961, 1972–1973, 1975–1976) with British trawlers and warships as Iceland extended its fishing limits to 12, 50 and 200 nautical miles; the Oslo agreement (1976) accepted the 200-mile limit.',
     '冰岛将渔区扩至12、50与200海里期间与英国拖网渔船及军舰之三次对峙（1958—1961、1972—1973、1975—1976年）；奥斯陆协议（1976年）接受200海里界限。', {}),
    ('Icelandic financial crisis', '冰岛金融危机', 'evt.economic_crisis', 2008, 2011, [(ISL, 'party', 'phase')],
     'The three big banks collapsed in October 2008; the krona fell, capital controls were imposed and the government fell (January 2009).', '三大银行于2008年10月倒闭；克朗暴跌，实施资本管制，政府倒台（2009年1月）。', {})]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
d.link_event('E04027', NORW, 'party', '', source=W)          # Treaty of Kiel (S228): Denmark ceded Norway to Sweden
d.link_event('E03947', FIN, 'party', '', source=W)          # German–Soviet War (S226): the Continuation War was fought beside it
for ep in d.t['event_polities']:                             # Winter War (S226): marks the start of Finland's war phase
    if ep['event_id'] == 'E03946' and ep['polity_id'] == FIN and ep['marks'] != 'phase':
        ep['marks'] = 'phase'; d._touch('event_polities')
        d._note('set_event_link', 'E03946;' + FIN, 'marks ∅ -> phase (the Winter War opens the phase 1939–1944)', W)
#          # German–Soviet War (S226): the Continuation War was fought beside it

# ------------------------------------------------------------------ 7. records (exclusions.csv)
XG = d.add_exclusion(name_en='Gotland (the Gutnish farmers\' community and its assembly)', name_zh='哥得兰（古特农民共同体及其议会）', start=1000, end=1361, start_precision='circa', end_precision='exact',
                outcome='i5_v3', related_polity_id=SWE, region_id=NE, source=W + ';' + PEEL_GUTA + ';' + ELLMERS_ARTL,
                reason_en='Tested (S227 C020; R2 a, D1 a): the Gutnalþing made the island\'s law (Guta lag, c. 1220) and its farmers and merchants concluded their own peace with Henry the Lion '
                          '(the Artlenburg privilege, 1161, genuine in substance: Ellmers) and with Novgorod. But Wulfstan (c. 890) already counted Gotland "subject to the Svear"; the Guta saga\'s '
                          'own account of the agreement gives the Swedish king a fixed tribute and seven ships for his levy (Peel), and the Torsätra runestone records the king\'s tribute '
                          'collectors; war belonged to the Swedish crown and Magnus III imposed the settlement of the Visby–countryside war (1288). Its outward acts were a merchant community\'s, '
                          'not war and treaties of a state (I5 V3, S217 reading of service in the overlord\'s levy); Visby was governed apart from the assembly. Under D1 b a polity c. 1161–1288. '
                          'Danish from Valdemar IV\'s conquest (1361) to 1645.',
                reason_zh='经检验（S227 C020；R2 a，D1 a）：古特议会制定全岛法律（《古特法》，约1220年），其农民与商人自与狮子亨利（阿特伦堡特许状，1161年，内容属实：埃尔默斯）及诺夫哥罗德缔结和约。'
                          '然沃尔夫斯坦（约890年）已称哥得兰“臣属斯维阿人”；《古特萨迦》自述之协议使瑞典国王获固定贡赋及征兵之七艘船（皮尔），托尔瑟特拉如尼石亦记国王之收贡者；战争属瑞典王室，'
                          '马格努斯三世强加维斯比与乡村之战之和解（1288年）。其对外行为为商人共同体之所为，非国家之战争与条约（I5 V3，S217对随宗主征兵之解读）；维斯比与议会分治。若取D1 b则约1161—1288年为政权。'
                          '瓦尔德马四世征服（1361年）后至1645年属丹麦。')
XD = d.add_exclusion(name_en='Realm of Dukes Eric and Valdemar after the peace of Helsingborg', name_zh='赫尔辛堡和约后埃里克与瓦尔德马二公爵之领地', start=1310, end=1318, start_precision='exact', end_precision='exact',
                outcome='i5_v1', related_polity_id=SWE, region_id=NE, source=W + ';' + LEX_SE_HIST,
                reason_en='Tested (S227 C026; D2 a): by the peace of Helsingborg (1310) Sweden was divided between King Birger and his brothers; Duke Eric held Västergötland, Dalsland, Värmland '
                          'and Kalmar with northern Halland from Denmark and Kungahälla from Norway, married Haakon V\'s daughter (1312) and made war and treaties with Norway and Denmark; '
                          'Valdemar held Uppland and Finland. The dukes held their shares from the crown (their duchies granted in 1284 and 1302), recognised Birger as king, and had no succession '
                          'of their own: both died after the Nyköping Banquet (1317–1318) and Eric\'s son Magnus was elected to the whole kingdom (1319). A phase of Sweden\'s civil war '
                          '(the S184 R4 a appanage reading; the S128 partition reading does not apply, since Birger kept the crown). Under D2 b a polity 1310–1318.',
                reason_zh='经检验（S227 C026；D2 a）：依赫尔辛堡和约（1310年）瑞典由比耶尔王与其诸弟分治；埃里克公爵据西约特兰、达尔斯兰、韦姆兰与卡尔马，并有丹麦所封北哈兰与挪威所予孔加海拉，'
                          '娶哈康五世之女（1312年），与挪威、丹麦交战缔约；瓦尔德马据乌普兰与芬兰。二公爵之份地受自王室（其公国封于1284与1302年），承认比耶尔为王，且无自身之继承：二人皆死于尼雪平宴会后'
                          '（1317—1318年），埃里克之子马格努斯被选为全国之王（1319年）。为瑞典内战之阶段（S184 R4 a封地解读；比耶尔保有王冠，故不适用S128分割解读）。若取D2 b则1310—1318年为政权。')
XF = d.add_exclusion(name_en='Grand Duchy of Finland', name_zh='芬兰大公国', start=1809, end=1917, start_precision='exact', end_precision='exact',
                outcome='i2_t1', related_polity_id=RUS, region_id=NE, source=W + ';' + NEMOSKVA_GDF + ';' + CAMB_GDF,
                reason_en='S227 C031, R3 a: an autonomous grand duchy with its own Diet (from 1863 regularly), Senate, laws, customs border, currency (1860) and, 1878–1901, army, whose grand duke '
                          'was the Russian emperor. Foreign relations and war were the empire\'s, and the emperor named the governor-general and the senators: another state conducted its foreign '
                          'relations, not as an agent (Iceland 1918) and not as the common business of two kingdoms with their own ministers (Norway 1814–1905), so it fails I2 T1. From 1899 '
                          'the February Manifesto and Russification curtailed its autonomy. Its land is in administrations.csv; Finland (P01069) from 6 December 1917.',
                reason_zh='S227 C031，R3 a：自治大公国，有本国议会（1863年起定期召开）、参政院、法律、关税边界、货币（1860年）及1878—1901年之军队，其大公为俄国皇帝。外交与战争属帝国，皇帝任命总督与参政员：'
                          '其外交由他国办理，既非代理（1918年冰岛），亦非两国各有大臣之共同事务（1814—1905年挪威），故不符I2 T1。1899年起二月宣言与俄罗斯化削弱其自治。其地记入administrations.csv；'
                          '芬兰（P01069）自1917年12月6日起。')

assert (XG, XD, XF) == ('X0883', 'X0884', 'X0885'), (XG, XD, XF)

# ------------------------------------------------------------------ 8. administrations (W10)
for kw in [
        dict(name_en='Finland under the Swedish crown (c. 1249–1809)', name_zh='瑞典王室治下之芬兰（约1249—1809年）', type='colony', start=1249, end=1809, start_precision='circa',
             admin_polity_ids=SWE, native_polity_id=FIN, present_day_codes='FIN', wikidata='Q12375230',
             note_en='The eastern part of the Swedish realm from the crusades of the 13th century (Tavastia c. 1249, Karelia 1293), with its bishop at Turku and representatives in the Riksdag; a grand duchy in title from 1581; ceded to Russia at Fredrikshamn (1809) (X0871).',
             note_zh='自13世纪十字军（约1249年塔瓦斯提亚，1293年卡累利阿）起为瑞典王国东部，主教驻图尔库，于议会有代表；1581年起名义上为大公国；依弗雷德里克港条约（1809年）割让俄国（X0871）。'),
        dict(name_en='Grand Duchy of Finland (1809–1917)', name_zh='芬兰大公国（1809—1917年）', type='colony', start=1809, end=1917, admin_polity_ids=RUS, native_polity_id=FIN,
             present_day_codes='FIN;RUS', wikidata='Q62633', source_extra=NEMOSKVA_GDF,
             note_en='An autonomous grand duchy of the Russian Empire, the emperor as grand duke (S227 R3 a, i2_t1 record), with its own Diet, Senate, laws and currency; Russification from 1899; until the declaration of independence (6 December 1917).',
             note_zh='俄罗斯帝国之自治大公国，皇帝兼大公（S227 R3 a，i2_t1记录），有本国议会、参政院、法律与货币；1899年起俄罗斯化；至宣布独立（1917年12月6日）止。'),
        dict(name_en='Reichskommissariat Norwegen (1940–1945)', name_zh='挪威帝国专员辖区（1940—1945年）', type='military_occupation', start=1940, end=1945, admin_polity_ids=GRE, native_polity_id=NORW,
             present_day_codes='NOR', wikidata='Q335200', source_extra=NSTN_JANMAYEN,
             note_en='German occupation under the Reich Commissioner Josef Terboven (from 25 September 1940), with Quisling\'s government from 1942 (X0879), until the surrender of 8 May 1945; East Finnmark returned to Norwegian administration from November 1944.',
             note_zh='德国占领，由帝国专员约瑟夫·特博文治理（1940年9月25日起），1942年起有吉斯林政府（X0879），至1945年5月8日投降止；东芬马克自1944年11月起恢复挪威行政。'),
        dict(name_en='New Sweden (1638–1655)', name_zh='新瑞典（1638—1655年）', type='colony', start=1638, end=1655, admin_polity_ids=SWE, present_day_codes='USA', wikidata='Q322187',
             note_en='The Swedish colony on the Delaware River (Fort Christina), taken by the Dutch of New Netherland in 1655.', note_zh='特拉华河畔之瑞典殖民地（克里斯蒂娜堡），1655年为新尼德兰之荷兰人所取。'),
        dict(name_en='Swedish Gold Coast (1650–1663)', name_zh='瑞典黄金海岸（1650—1663年）', type='colony', start=1650, end=1663, admin_polity_ids=SWE, present_day_codes='GHA', wikidata='Q769320',
             note_en='Trading forts of the Swedish Africa Company (Carolusborg at Cape Coast), lost to the Danes and the Dutch.', note_zh='瑞典非洲公司之贸易堡垒（海岸角之卡罗卢斯堡），后失于丹麦人与荷兰人。'),
        dict(name_en='Saint Barthélemy under Sweden (1784–1878)', name_zh='瑞典治下之圣巴泰勒米（1784—1878年）', type='colony', start=1784, end=1878, admin_polity_ids=SWE, present_day_codes='FRA', wikidata='Q25362',
             note_en='The Caribbean island bought from France (1784) and sold back to it (1878); its free port was Gustavia.', note_zh='自法国购得（1784年）又售回（1878年）之加勒比岛屿；其自由港为古斯塔维亚。')]:
    extra = kw.pop('source_extra', '')
    if not kw.get('wikidata'):
        kw.pop('wikidata', None)
    d.add_administration(certainty='probable', source=W + (';' + extra if extra else ''), **kw)

# ------------------------------------------------------------------ 9. Cliopatria crosswalk (v0.21, checked 2026-11-19) and flags (§7c)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(SWE, 'Kingdom of Sweden', 'same', 'Q34', 'Snapshots 980–1401, 1502–1520, 1526–1611 and 1905–2024 (27.9 to 732.5 thousand km²); Cliopatria starts in 980, the data c. 970 (date_check −10)', '快照980—1401、1502—1520、1526—1611与1905—2024年（27.9至732.5千平方公里）；Cliopatria始于980年，本库约970年（date_check −10）')
CW(SWE, 'Swedish Empire', 'same', 'Q215443', 'Snapshots 1612–1814 (460.4 to 1,024.8 thousand km²), with Finland, the Baltic provinces and the German possessions', '快照1612—1814年（460.4至1,024.8千平方公里），含芬兰、波罗的海诸省与德意志属地')
CW(SWE, 'United Kingdoms of Sweden and Norway', 'part', 'Q62589', 'The union of 1815–1904 drawn as one layer (804.3 thousand km²); Sweden and Norway are separate polities in personal union (U0035)', '1815—1904年之联合绘为单一图层（804.3千平方公里）；瑞典与挪威为共主联盟中之两政权（U0035）')
CW(SWE, 'Kalmar Union', 'part', 'Q62623', 'The union of Denmark, Norway and Sweden 1402–1525, drawn as one layer (Sweden without it 1502–1520)', '1402—1525年丹麦、挪威与瑞典之联合，绘为单一图层（1502—1520年瑞典除外）')
CW(SWE, '(Kalmar Union)', 'composite', 'Q62623', 'Composite of the Kalmar Union with the "House of Oldenburg" layer 1450–1458', '卡尔马联合与“奥尔登堡王室”图层（1450—1458年）之复合体')
for pid in (SWE, NOR_MED):
    CW(pid, '(Personal union of Kingdom of Sweden with Old Kingdom of Norway)', 'composite', 'Q314457', 'Magnus Eriksson\'s personal union 1326–1362 (U0019)', '马格努斯·埃里克松之共主联盟1326—1362年（U0019）')
    CW(pid, '(Personal union of Old Kingdom of Norway with Kingdom of Sweden)', 'composite', 'Q313015', 'Haakon VI\'s personal union 1363–1374', '哈康六世之共主联盟1363—1374年')
for pid in (SWE, DEN):
    CW(pid, '(Personal union of Kingdom of Denmark with Kingdom of Sweden)', 'composite', 'Q202266', 'Margaret I\'s rule over Denmark and Sweden 1395–1401 (U0020); the layer carries the Wikidata item of medieval Norway', '玛格丽特一世兼治丹麦与瑞典1395—1401年（U0020）；图层标注中世纪挪威之维基数据条目')
for pid in (DEN, NOR_MED):
    CW(pid, '(Personal union of Kingdom of Denmark with Old Kingdom of Norway)', 'composite', '', 'Olaf II\'s and Margaret I\'s union of Denmark and Norway 1385–1401', '奥拉夫二世与玛格丽特一世之丹麦—挪威联合1385—1401年')
CW(SWE, 'New Sweden', 'contains', 'Q322187', 'The Swedish colony on the Delaware 1640–1658 (2.8 thousand km²), counted to Sweden (administrations.csv)', '1640—1658年特拉华河畔瑞典殖民地（2.8千平方公里），计入瑞典（administrations.csv）')
CW(NORW, 'Kingdom of Norway', 'same', 'Q20', 'Snapshots 1814 and 1905–2024 (346.3 to 462.6 thousand km²; Svalbard from 1926, Erik the Red\'s Land claimed 1932–1935; a 0.4 thousand km² remnant 1941–1944); 1815–1904 inside the union layer', '快照1814年与1905—2024年（346.3至462.6千平方公里；1926年起含斯瓦尔巴，1932—1935年主张红发埃里克之地；1941—1944年为0.4千平方公里之残片）；1815—1904年在联合图层内')
CW(NORW, 'United Kingdoms of Sweden and Norway', 'part', 'Q62589', 'The union of 1815–1904 drawn as one layer (U0035)', '1815—1904年之联合绘为单一图层（U0035）')
CW(FIN, 'Republic of Finland', 'same', 'Q33', 'Snapshots 1918–2024 (337.2 to 447.7 thousand km²; 1942–1943 with occupied East Karelia)', '快照1918—2024年（337.2至447.7千平方公里；1942—1943年含所占东卡累利阿）')
CW(ISK, 'Kingdom of Iceland', 'same', 'Q62567', 'Snapshots 1918–1939 (112.1 thousand km²); our span to 1944 (date_check: end 5 years later)', '快照1918—1939年（112.1千平方公里）；本库至1944年（date_check：止年晚5年）')
CW(ISL, 'Republic of Iceland', 'same', 'Q189', 'Snapshots 1946–2024 (112.1 thousand km²); our span from 1944 (date_check: start 2 years earlier)', '快照1946—2024年（112.1千平方公里）；本库自1944年（date_check：起年早2年）')
FLAGS = [(SWE, 1562, 1844, 'Flag of Sweden (pre-1906).svg', 'Flag of Sweden', '瑞典国旗', 'depicted', 'probable',
          'The blue flag with a yellow cross, attested on ships and fortresses from the 16th century (the royal instruction of 1562; regulated for ships in 1663) (enwiki "Flag of Sweden").',
          '蓝底黄十字旗，16世纪起见于船只与要塞（1562年王室指令；1663年规定船旗）（英文维基“瑞典国旗”）。'),
         (SWE, 1844, 1905, 'Swedish norwegian union flag.svg', 'Flag of Sweden with the union mark', '带联合标志之瑞典国旗', 'official', 'probable',
          'The civil ensign and flag with the union mark of Sweden and Norway in the canton (royal order of 1844), removed on 1 November 1905.', '左上角带瑞典—挪威联合标志之民用旗与国旗（1844年王令），1905年11月1日取消。'),
         (SWE, 1905, 1906, 'Flag of Sweden (pre-1906).svg', 'Flag of Sweden', '瑞典国旗', 'official', 'probable', 'The pure flag after the end of the union, before the flag law of 1906.', '联合终结后至1906年国旗法前之纯国旗。'),
         (SWE, 1906, '', 'Flag of Sweden.svg', 'Flag of Sweden', '瑞典国旗', 'official', 'probable', 'Defined by the Flag Act of 22 June 1906 (enwiki "Flag of Sweden").', '依1906年6月22日国旗法规定（英文维基“瑞典国旗”）。'),
         (NORW, 1814, 1821, 'Flag of the Kingdom of Norway (1814).svg', 'Flag of Norway (1814)', '挪威国旗（1814年）', 'official', 'probable',
          'The Dannebrog with the Norwegian lion in the canton, decreed by Christian Frederick (27 February 1814) and used to 1821 (enwiki "Flag of Norway").', '左上角带挪威狮之丹麦国旗，克里斯蒂安·弗雷德里克颁令（1814年2月27日），用至1821年（英文维基“挪威国旗”）。'),
         (NORW, 1821, 1844, 'Flag of Norway (1821–1844).svg', 'Flag of Norway', '挪威国旗', 'official', 'probable',
          'The red flag with a blue Nordic cross bordered white, adopted by the Storting (1821); at sea in the south only under the Swedish-Norwegian merchant flag until 1838.', '红底白边蓝色北欧十字旗，议会采纳（1821年）；1838年前南方海域仅用瑞典—挪威商船旗。'),
         (NORW, 1844, 1899, 'Norge-Unionsflagg-1844.svg', 'Flag of Norway with the union mark', '带联合标志之挪威国旗', 'official', 'probable',
          'The flag with the union mark in the canton (1844); the Storting restored the pure flag for merchant ships in 1899.', '左上角带联合标志之国旗（1844年）；议会于1899年恢复商船用纯国旗。'),
         (NORW, 1899, 1940, 'Flag of Norway.svg', 'Flag of Norway', '挪威国旗', 'official', 'probable', 'The pure flag (merchant flag from 1899, all uses from 1905). Row cut at the gap.', '纯国旗（1899年起为商船旗，1905年起通用）。本行止于中断。'),
         (NORW, 1944, '', 'Flag of Norway.svg', 'Flag of Norway', '挪威国旗', 'official', 'probable', 'The pure flag, unchanged since 1899.', '纯国旗，1899年以来未变。'),
         (FIN, 1918, '', 'Flag of Finland.svg', 'Flag of Finland', '芬兰国旗', 'official', 'probable',
          'The blue cross on white, adopted by law on 29 May 1918 (the red lion flag was used in the first months of independence) (enwiki "Flag of Finland").', '白底蓝十字旗，依1918年5月29日法律采用（独立初数月曾用红底狮旗）（英文维基“芬兰国旗”）。'),
         (ISK, 1918, 1944, 'Flag of Iceland.svg', 'Flag of Iceland', '冰岛国旗', 'official', 'probable',
          'The red cross bordered white on blue, the national flag from 1915 and the state flag of the kingdom from 1 December 1918 (enwiki "Flag of Iceland").', '蓝底白边红十字旗，1915年起为国民旗，1918年12月1日起为王国国旗（英文维基“冰岛国旗”）。'),
         (ISL, 1944, '', 'Flag of Iceland.svg', 'Flag of Iceland', '冰岛国旗', 'official', 'probable', 'Confirmed by the flag law of 17 June 1944.', '依1944年6月17日国旗法确认。')]
for pid, s, e, f, en, zh, evd, cert, nen, nzh in FLAGS:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source=W, name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh,
               start_precision='circa' if evd == 'depicted' else '')

# ------------------------------------------------------------------ 10. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #23 United Kingdom (upper bound), #22 Dutch Republic
#     (a small early-modern power), #24 USSR (the Swedish Empire's Russian rival), #26 Ghana (typical current state), #5 Kamakura and #6 Western Qin
#     (ordinary medieval kingdoms); Denmark (S228) and the G07 Baltic states for the neighbourhood.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
LE = lambda: g('C', 'Limited evidence; ordinary for its region and time.', '证据有限；同时代本地区之一般水平。')
RT = {}
RT[SWE] = [
    CC(g('C', 'Birka\'s successor Sigtuna; eastern Viking trade and silver.', '比尔卡之后继锡格蒂纳；东方维京贸易与白银。'), g('C', 'Raids east; the Helgeå against Cnut (1026).', '东方劫掠；黑尔格河对抗克努特（1026年）。'),
       g('C', 'Runestones; the first coins and churches.', '如尼石；首批钱币与教堂。'), TC, g('C', 'Kingship over Svear and Götar, contested.', '对斯维阿人与约塔人之王权，仍有争夺。'), LE()),
    CC(OC, g('D', 'Rival kings and pagan reaction.', '诸王相争与多神教反扑。'), OC, TC, g('D', 'Short contested reigns; succession unsettled.', '在位短暂且受争夺；继承不定。'), LE()),
    CC(OC, g('C', 'Crusade to Finland; civil wars between houses.', '芬兰十字军；两家之内战。'), g('C', 'Uppsala archbishopric (1164); first provincial laws.', '乌普萨拉大主教区（1164年）；首批省法。'), TC,
       g('D', 'Alternating murdered kings of two houses.', '两家国王交替且屡遭杀害。'), OC),
    CC(g('C', 'Stockholm founded; Bergslagen iron and copper.', '建斯德哥尔摩；贝里斯拉根之铁与铜。'), g('C', 'Karelia taken (1293); dukes\' civil war.', '取卡累利阿（1293年）；诸公爵内战。'), OC, TC,
       g('C', 'Alsnö statute and a council; the realm divided 1310–1318.', '阿尔斯诺法令与参政院；1310—1318年王国分治。'), OC),
    CC(g('C', 'Copper and iron exports via Lübeck.', '经吕贝克出口铜与铁。'), OC, g('B', 'Magnus Eriksson\'s national law; Saint Bridget.', '马格努斯·埃里克松全国法典；圣布丽吉特。'), TC,
       g('C', 'One law for the realm, but kings deposed.', '全国一法，然国王屡遭废黜。'), g('D', 'The Black Death killed perhaps a third (1350).', '黑死病或致三分之一人口死亡（1350年）。')),
    CC(g('C', 'Mining under Hanseatic dominance.', '汉萨主导下之采矿业。'), g('C', 'Peasant armies of the regents against Danish kings.', '摄政之农民军对抗丹麦国王。'),
       g('C', 'Uppsala University (1477).', '乌普萨拉大学（1477年）。'), TC, g('D', 'Union kings against regents; Stockholm Bloodbath.', '联合诸王与摄政相争；斯德哥尔摩惨案。'), OC),
    CC(OC, g('C', 'Won independence; put down Dacke\'s rising.', '赢得独立；镇压达克起义。'), g('C', 'Swedish Bible (1541).', '瑞典语圣经（1541年）。'), TC,
       g('B', 'Gustav Vasa\'s centralised crown and church.', '古斯塔夫·瓦萨之集权王室与教会。'), OC),
    CC(g('C', 'Copper and iron; state finances strained.', '铜与铁；国家财政紧张。'), g('B', 'Took Estonia; long wars with Denmark and Russia.', '取爱沙尼亚；与丹麦及俄国长期交战。'), OC, TC,
       g('C', 'Royal strife: Eric XIV deposed, Sigismund ousted.', '王室纷争：埃里克十四世被废，西吉斯蒙德被逐。'), OC),
    CC(g('B', 'Falun copper led European output; Dutch capital.', '法伦铜产量居欧洲之首；荷兰资本。'), g('A', 'Gustav II Adolf\'s army decided the Thirty Years\' War.', '古斯塔夫二世·阿道夫之军队左右三十年战争。'),
       g('B', 'Universities at Tartu and Lund; Baroque palaces.', '塔尔图与隆德大学；巴洛克宫殿。'), g('B', 'Military reforms: mobile field artillery.', '军事改革：机动野战炮。'),
       g('A', 'Oxenstierna\'s colleges, a model state administration.', '乌克森谢纳之院制，堪称典范之国家行政。'), OC),
    CC(g('C', 'Wartime finances; famine of 1695–1697.', '战时财政；1695—1697年饥荒。'), g('A', 'Allotment army; victories to Narva, ruin at Poltava.', '分配兵制；纳尔瓦之胜，波尔塔瓦之败。'), OC,
       g('B', 'Polhem\'s engineering; the Karlskrona naval base.', '波尔海姆之工程；卡尔斯克鲁纳海军基地。'), g('B', 'Absolutist reduction restored crown finances.', '专制之收回土地恢复王室财政。'),
       g('D', 'Great famine and war losses.', '大饥荒与战争损失。')),
    CC(g('B', 'East India Company; iron exports led Europe.', '东印度公司；铁出口居欧洲之首。'), g('C', 'Lost wars with Russia (1741–1743).', '对俄战争失利（1741—1743年）。'),
       g('A', 'Linnaeus, Celsius and the Academy of Sciences.', '林奈、摄尔修斯与科学院。'), g('B', 'Linnaean science; Swedish ironworks.', '林奈科学；瑞典铁厂。'),
       g('B', 'Riksdag government; press freedom act (1766).', '议会政府；出版自由法（1766年）。'), OC),
    CC(OC, g('C', 'Svensksund (1790), but Finland lost (1809).', '斯文斯克松德之胜（1790年），然失芬兰（1809年）。'), g('B', 'Gustavian culture; the Swedish Academy (1786).', '古斯塔夫文化；瑞典学院（1786年）。'), TC,
       g('C', 'Royal autocracy ended by a coup.', '王室专制以政变告终。'), OC),
    CC(g('C', 'Agrarian; emigration began; enclosure reforms.', '农业经济；移民开始；圈地改革。'), g('D', 'Peace since 1814; small forces.', '1814年以来和平；军力有限。'), OC, TC,
       g('B', 'Stable constitution of 1809; local self-government (1862).', '稳定之1809年宪法；地方自治（1862年）。'), g('C', 'Compulsory schooling (1842).', '义务教育（1842年）。')),
    CC(g('B', 'Rapid industrialisation: iron ore, timber, engineering.', '迅速工业化：铁矿、木材、机械。'), g('D', 'Neutral; peaceful end of the Norwegian union.', '中立；与挪威联合和平终结。'),
       g('B', 'Strindberg, Lagerlöf; the Nobel Prizes (1901).', '斯特林堡、拉格洛夫；诺贝尔奖（1901年）。'), g('B', 'Inventions: dynamite, the separator, the telephone industry.', '发明：炸药、分离器、电话工业。'),
       g('B', 'Male suffrage (1909) and parties.', '男子普选（1909年）与政党。'), g('C', 'Mass emigration; pensions law (1913).', '大规模移民；养老金法（1913年）。')),
    CC(g('A', 'Volvo, SKF, Ericsson; among the richest by 1970.', '沃尔沃、SKF、爱立信；至1970年跻身最富国家之列。'), g('B', 'Armed neutrality; one of Europe\'s strongest air forces.', '武装中立；欧洲最强空军之一。'),
       g('B', 'Bergman\'s films; Swedish design.', '伯格曼之电影；瑞典设计。'), g('A', 'Saab jets, Ericsson and Scania; high R&D.', '萨博喷气机、爱立信与斯堪尼亚；研发投入高。'),
       g('A', 'Stable consensual democracy; universal suffrage (1921).', '稳定之协商民主；普选（1921年）。'), g('A', 'The model welfare state (folkhemmet).', '典范福利国家（人民之家）。')),
    CC(g('B', 'High income; crisis of 1990–1994.', '高收入；1990—1994年危机。'), g('B', 'Large conscript forces and a domestic arms industry.', '大规模征兵军队与本国军工。'), g('B', 'ABBA and Swedish pop; Astrid Lindgren.', 'ABBA与瑞典流行音乐；阿斯特丽德·林格伦。'),
       g('A', 'Ericsson mobile telephony; IKEA, Tetra Pak.', '爱立信移动通信；宜家、利乐。'), g('A', 'Parliamentary democracy under the 1974 constitution.', '1974年宪法下之议会民主。'),
       g('A', 'Universal welfare with high equality.', '高度平等之普遍福利。')),
    CC(g('A', 'High-income economy; Spotify, Volvo, Ericsson.', '高收入经济；Spotify、沃尔沃、爱立信。'), g('C', 'NATO member from 2024 with a rebuilt defence.', '2024年起为北约成员，重建防务。'),
       g('B', 'Global music, literature and design.', '全球性之音乐、文学与设计。'), g('A', 'Leader in telecoms, life sciences and green steel.', '电信、生命科学与绿色钢铁领先。'),
       g('A', 'Low corruption; peaceful changes of government.', '腐败程度低；政府和平更替。'), g('A', 'Universal welfare and high life expectancy.', '普遍福利与高预期寿命。'))]
RT[NORW] = [
    CC(g('C', 'Timber, fish and shipping; poor farmland.', '木材、渔业与航运；耕地贫瘠。'), g('D', 'Small army in the union.', '联合中之小规模军队。'), g('B', 'National romanticism: Wergeland, Ibsen.', '民族浪漫主义：韦格朗、易卜生。'), TC,
       g('B', 'The liberal Eidsvoll constitution.', '自由主义之埃兹沃尔宪法。'), OC),
    CC(g('B', 'One of the largest merchant fleets.', '世界最大商船队之一。'), g('D', 'Small forces; the union quarrel.', '军力有限；联合之争。'), g('A', 'Ibsen, Grieg, Munch, Hamsun.', '易卜生、格里格、蒙克、汉姆生。'), TC,
       g('B', 'Parliamentary government from 1884.', '1884年起议会制政府。'), g('C', 'Mass emigration to America.', '大规模移民美洲。')),
    CC(g('B', 'Hydropower and Norsk Hydro; shipping.', '水电与挪威海德鲁；航运。'), g('D', 'Neutral; overrun in two months (1940).', '中立；两个月内被占领（1940年）。'), g('B', 'Nansen and Amundsen; Undset\'s Nobel prize.', '南森与阿蒙森；温塞特获诺贝尔奖。'),
       g('B', 'Hydroelectric and electrochemical industry.', '水电与电化学工业。'), g('A', 'Early women\'s suffrage (1913); stable democracy.', '较早之妇女选举权（1913年）；稳定民主。'), OC),
    CC(g('B', 'Reconstruction; the first oil find (1969).', '重建；首次发现石油（1969年）。'), g('C', 'NATO founder with a small force.', '北约创始国，军力有限。'), OC, TC,
       g('A', 'Stable Labour-led democracy.', '工党主导之稳定民主。'), g('A', 'Universal welfare state built.', '建成普遍福利国家。')),
    CC(g('S', 'Oil wealth and the world\'s largest sovereign fund.', '石油财富与世界最大主权基金。'), g('C', 'A small NATO member.', '北约小成员国。'), g('B', 'Norwegian literature and design abroad.', '挪威文学与设计享誉海外。'),
       g('A', 'Offshore engineering and electric cars.', '海上工程与电动汽车。'), g('A', 'Among the most stable democracies.', '最稳定民主国家之一。'), g('S', 'Top of the Human Development Index.', '人类发展指数居首。'))]
RT[FIN] = [
    CC(g('D', 'Wartime collapse and famine.', '战时崩溃与饥荒。'), g('C', 'Won the civil war with German help.', '借德国之助赢得内战。'), OC, TC, g('D', 'Civil war and unsettled form of state.', '内战与国体未定。'),
       g('D', 'About 36,000 dead, many in prison camps.', '约3.6万人死亡，多死于战俘营。')),
    CC(g('C', 'Timber and paper exports.', '木材与纸张出口。'), g('C', 'Civil guard and a small army.', '民卫队与小规模军队。'), g('B', 'Sibelius, Aalto, Sillanpää.', '西贝柳斯、阿尔托、西兰帕。'), TC,
       g('B', 'Democracy survived the Lapua movement.', '民主挺过拉普阿运动。'), OC),
    CC(g('C', 'War economy and rationing.', '战时经济与配给。'), g('A', 'Held off the Soviet Union in two wars.', '于两场战争中顶住苏联。'), OC, TC, g('B', 'Democracy kept in wartime.', '战时保持民主。'),
       g('D', 'Heavy losses and 400,000 evacuees.', '损失惨重，40万人撤离。')),
    CC(g('C', 'War reparations paid in industrial goods.', '以工业品支付战争赔款。'), g('D', 'Treaty limits on its forces.', '条约限制其军力。'), OC, TC,
       g('B', 'Democracy kept under Soviet pressure.', '苏联压力下保持民主。'), g('C', 'Karelian evacuees resettled.', '安置卡累利阿撤离者。')),
    CC(g('B', 'Industrialisation; trade with East and West.', '工业化；与东西方贸易。'), g('C', 'Neutral; conscript defence.', '中立；征兵制防务。'), g('B', 'Design (Marimekko, Iittala); Moomins.', '设计（玛丽美歌、伊塔拉）；姆明。'),
       g('B', 'Nokia and the forest industry.', '诺基亚与森林工业。'), g('C', 'Kekkonen\'s long, Soviet-leaning presidency.', '凯科宁之长期亲苏总统任期。'), g('B', 'Nordic welfare state built.', '建成北欧福利国家。')),
    CC(g('B', 'High income, then the 1990s depression.', '高收入，继而1990年代萧条。'), g('C', 'Neutral; conscript defence.', '中立；征兵制防务。'), OC, g('B', 'Nokia\'s rise; Linux (1991).', '诺基亚之崛起；Linux（1991年）。'),
       g('A', 'Stable democracy after Kekkonen.', '凯科宁之后之稳定民主。'), g('A', 'Comprehensive welfare state.', '全面福利国家。')),
    CC(g('A', 'High-income economy; Nokia, gaming, forest industry.', '高收入经济；诺基亚、游戏、森林工业。'), g('C', 'Large reserve army; NATO from 2023.', '大规模预备役；2023年起为北约成员。'), OC,
       g('A', 'Mobile networks, education and digital services.', '移动网络、教育与数字服务。'), g('A', 'Least corrupt; consensual coalitions.', '最清廉之列；协商联合政府。'), g('A', 'Universal welfare; top happiness rankings.', '普遍福利；幸福指数居首。'))]
RT[ISK] = [
    CC(g('C', 'Fisheries and trawlers; the depression hit hard.', '渔业与拖网渔船；受萧条重创。'), g('D', 'No armed forces; perpetual neutrality.', '无武装力量；永久中立。'), g('B', 'Laxness; the Althing millennium (1930).', '拉克斯内斯；阿尔庭千年纪念（1930年）。'), TC,
       g('B', 'Parliamentary democracy under the 1920 constitution.', '1920年宪法下之议会民主。'), OC),
    CC(g('B', 'Wartime boom from Allied spending.', '盟军开支带来战时繁荣。'), g('D', 'No armed forces; occupied by Britain and the US.', '无武装力量；为英美所占。'), OC, TC,
       g('C', 'Althing held royal power; non-parliamentary cabinet.', '阿尔庭掌王权；非议会内阁。'), OC)]
RT[ISL] = [
    CC(g('C', 'Fisheries and Marshall aid.', '渔业与马歇尔援助。'), g('D', 'No armed forces; a US base from 1951.', '无武装力量；1951年起有美军基地。'), OC, TC, g('B', 'Stable parliamentary republic.', '稳定之议会共和国。'), OC),
    CC(g('B', 'Fisheries boom with wider limits.', '渔区扩大带来渔业繁荣。'), g('D', 'No armed forces; coastguard in the Cod Wars.', '无武装力量；鳕鱼战争中之海岸警卫队。'), g('B', 'Laxness\'s Nobel prize (1955).', '拉克斯内斯获诺贝尔奖（1955年）。'), TC,
       g('B', 'Stable parliamentary republic.', '稳定之议会共和国。'), g('B', 'Welfare and health services expanded.', '福利与卫生服务扩展。')),
    CC(g('B', 'Fisheries with quotas; high income.', '配额制渔业；高收入。'), g('D', 'No armed forces.', '无武装力量。'), OC, TC, g('A', 'First elected woman head of state (1980).', '首位民选女性国家元首（1980年）。'),
       g('A', 'High life expectancy; Nordic welfare.', '高预期寿命；北欧福利。')),
    CC(g('A', 'Banking boom and high income.', '银行业繁荣与高收入。'), g('D', 'No armed forces; US base closed (2006).', '无武装力量；美军基地关闭（2006年）。'), g('B', 'Björk and Icelandic music abroad.', '比约克与冰岛音乐享誉海外。'),
       g('B', 'Geothermal energy and genetics (deCODE).', '地热能源与遗传学（deCODE）。'), g('A', 'Stable parliamentary republic.', '稳定之议会共和国。'), g('A', 'Nordic welfare and high life expectancy.', '北欧福利与高预期寿命。')),
    CC(g('B', 'Bank collapse, then tourism-led recovery.', '银行崩溃，继以旅游带动复苏。'), g('D', 'No armed forces.', '无武装力量。'), g('B', 'Icelandic crime fiction, film and music.', '冰岛犯罪小说、电影与音乐。'),
       g('B', 'Geothermal power and green data centres.', '地热发电与绿色数据中心。'), g('A', 'Democracy reformed after 2008; top in gender equality.', '2008年后改革之民主；性别平等居首。'), g('A', 'Universal welfare; very high life expectancy.', '普遍福利；预期寿命极高。'))]
RSRC = {SWE: W + ';' + HIST_SE, NORW: W + ';' + REGJ_KONGE, FIN: W + ';' + VN_GOV, ISK: W + ';' + ALTH_RAD, ISL: W + ';' + ARCH_IS}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in LEG:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 11. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in LEG:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
