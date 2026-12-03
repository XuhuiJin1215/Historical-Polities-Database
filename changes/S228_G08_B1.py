"""S228 — S3-G08-B1: the Viking Age, medieval Norway and Iceland, and the Kingdom of Denmark.
Legacy polities checked, re-phased and sourced: the medieval Kingdom of Norway (P00356), the Icelandic Commonwealth (P00401) and the
Kingdom of Denmark (P00409). Adds (S227 R1 a): the Kingdom of the Danes c. 777–c. 873; under D1 a and D2 a the Danish kingdom of the
House of Olof at Hedeby (c. 900–c. 936) and the kingdom of the Svear at Birka (c. 829–c. 854). Records (S227 R2 a, D3 a): Jämtland and
Greenland (i4). Denmark: the interregnum of 1332–1340 as a gap (D4 a) and the dependency gap of 29 August 1943 – 5 May 1945 (S227 R4 a).
PROPOSED 2026-11-19 (S228). Report notes/sessions/2026-11-19-S228-G08-B1.md. Template: changes/S226_G07_B8.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Danish kings at Hedeby (S227 C013): 'a' a polity c. 900–c. 936, tier B (Gnupa, "king" in Widukind for 934, and his son King Sigtrygg
     on the Sigtrygg runestones: two successive rulers in contemporary records, R1 a) | 'b' recorded i1 (a South Jutland lordship whose
     extent beyond Hedeby no contemporary record shows).
  D2 Kingdom of the Svear at Birka (S227 C009): 'a' a polity c. 829–c. 854, tier A borderline (Björn and Olof, kings of the Svear in
     Rimbert's Vita Ansgarii, written c. 865–876) | 'b' recorded i4 (one source, written after the span; Anund an exile).
  D3 Jämtland and Greenland (S227 C017, C019; R2 a): 'a' both recorded i4 (no contemporary record of their assemblies making law for the
     land and acting for it outside before 1178 and 1261) | 'b' Greenland added c. 985–1261 tier B (Jämtland i4 in both).
  D4 Denmark 1332–1340 (S227 C027): 'a' a gap: no king and the realm in the hands of the Holstein pledge-holders and Sweden; Valdemar IV,
     Christopher II's son, restored the same kingdom within 25 years (§3.3, §3.3a) | 'b' a phase (the Danish state never formally ended).

Run from the repo root:  python changes/S228_G08_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S228')
DATE = '2026-11-19'
W = 'enwiki'
NE = 'reg.north_europe'
CLIO = 'cliopatria'
NOR, ICE, DEN = 'P00356', 'P00401', 'P00409'
LEG = [NOR, ICE, DEN]
SWE, HRE, FRA, GRE, ENG_AD = 'P00432', 'P00338', 'P00225', 'P01073', 'P01428'
TAG = ('S3-G08-B1 (S228): ', 'S3-G08-B1（S228）：')

(DH_LIN, AU_MORT, BRIT_LMA, KONGEHUSET, SNL_NOR, LEX_NOR, SNL_872, ISLB, LEX_PM, FORDHAM_VA, UIB_RIMB, SNL_GNUPA, NATMUS_GRL,
 LHW_JAM, NATMUS_OCC, EHRI_DK, NSTN_IMSEN, ADAM_ICE) = (
    'danmarkshistorien_lineage', 'au_mortgaged_kingdom', 'brit_denmark_late_ma', 'kongehuset_lineage', 'snl_norges_monarker', 'lex_norges_regenter',
    'snl_25_aarstall', 'islendingabok_ws', 'lex_statsministre', 'fordham_vita_anskarii', 'uib_rimbertus', 'snl_gnupa', 'natmus_norse_greenland',
    'lokalhistoriewiki_jamtland', 'natmus_occupation', 'ehri_denmark', 'nstn_imsen_2015', 'wikisource_islendingabok_adam')
for args in [
        (DH_LIN, 'danmarkshistorien.dk (Aarhus University), "The royal lineage and prime ministers" (open online course, extra material; read with the web fetch tool)',
         'https://danmarkshistorien.dk/en/open-online-course/extra-material/the-royal-lineage-and-prime-ministers', DATE,
         'Read: the kings of Denmark from Sigfred (c. 770s), Godfred (before 804–810), Hemming (810–812), Horik I (813–854), Horik II (854–after 864), '
         'Sigfred and Halfdan (870s?), Gnupa and Sigtryg (–930s), Gorm the Old (930s–c. 958) to Frederik X (2024–), with the interregna 1332–1340 and '
         '1533–1534; the prime ministers from A. W. Moltke (1848–1852) to Mette Frederiksen (2019–), with the unity government 1943–1945.'),
        (AU_MORT, 'Aarhus University, Danish history open course, module 3 "The Late Middle Ages 1340–1523", "4. From mortgaged kingdom to regional great power" (read through a search extract)',
         'https://cas.au.dk/en/danish-history/modules/module-3-the-late-middle-ages-1340-1523/4-from-mortgaged-kingdom-to-regional-great-power', DATE,
         'Search extract: in 1340 almost the entire Danish kingdom was mortgaged to the Holstein counts, or to the king of Sweden in the case of the Skåne '
         'territories; Denmark had been kingless since 1332; after Niels Ebbesen killed Count Gerhard III, an agreement made Valdemar, a son of the last king, king of Denmark.'),
        (BRIT_LMA, 'Encyclopaedia Britannica, "Denmark: The Late Middle Ages" (read through a search extract)', 'https://www.britannica.com/place/Denmark/The-Late-Middle-Ages', DATE,
         'Search extract: after the death of Christopher in 1332 no new king was chosen; the counts of Holstein ruled the country until 1340.'),
        (KONGEHUSET, 'The Danish Royal House (kongehuset.dk), "The Royal Lineage" (read through a search extract)', 'https://www.kongehuset.dk/en/the-monarchy-in-denmark/the-royal-lineage/', DATE,
         'Search extract: the successive monarchs from Gorm the Old (936, d. 958) to Frederik X (since 2024); Margrethe II 1972–2024; Frederik IX 1947–1972.'),
        (SNL_NOR, 'Store norske leksikon, "Liste over Norges monarker" (read with the web fetch tool)', 'https://snl.no/Liste_over_Norges_monarker', DATE,
         'Read: the monarchs from Harald Hårfagre (c. 870–930) to Christian III (1537–1559), with the earls of Lade, the bagler kings Erling Steinvegg (1204–1207) '
         'and Filippus Simonsson (1207–1217), Sverre from 1177, the interregna under Sigurd Jonsson (1448–1449), Jon Smør (1481–1483) and the council (1523–1524, 1533–1537).'),
        (LEX_NOR, 'Den Store Danske (lex.dk), "Norges regenter" (read through a search extract)', 'https://lex.dk/Norges_regenter', DATE,
         'Search extract: c. 865–c. 932 Harald Hårfagre; c. 970–995 Danish rule: Håkon jarl (from c. 986 without Danish support); 1000–1015 Danish rule: the Lade earls '
         'Eirik and Svein; 1028–1029 Håkon Eiriksson; 1030–1035 Svein Knutsson; 1045–1066 Harald Hardråde.'),
        (SNL_872, 'Store norske leksikon, "25 viktige årstall i norsk historie" (read through a search extract)', 'https://snl.no/25_viktige_%C3%A5rstall_i_norsk_historie', DATE,
         'Search extract: 872 is the traditional year of the battle of Hafrsfjord, when Harald Hårfagre united Norway; the battle probably took place later (the 880s?), '
         'and the significance of the unification is somewhat exaggerated, but Harald is counted as the first king in the line.'),
        (ISLB, 'Ari Þorgilsson, Íslendingabók (c. 1122–1133), Wikisource English translation (read through search extracts; also the We Vikings translation, 2023)',
         'https://en.wikisource.org/wiki/Translation:%C3%8Dslendingab%C3%B3k', DATE,
         'Search extracts: Úlfljótr brought the first laws from Norway and the Alþingi was established on his counsel; Hrafn son of Hæingr took the lawspeakership after '
         'Úlfljótr and held it for twenty summers; Þórarinn succeeded him (the lawspeaker list continues to Ari\'s own time).'),
        (LEX_PM, 'Den Store Danske (lex.dk), "statsministre i Danmark" and "Danske regeringer 1848–1901" (read through search extracts)', 'https://lex.dk/statsministre_i_Danmark', DATE,
         'Search extracts: the prime ministers since 1848, when the Constituent Assembly met (the June Constitution of 1849); A. W. Moltke\'s March Ministry 22 March – 16 November 1848, '
         'then the November Ministry to 13 July 1851.'),
        (FORDHAM_VA, 'Rimbert, Vita Anskarii (Life of Anskar), trans. C. H. Robinson (1921), Internet Medieval Sourcebook, Fordham University (read through search extracts)',
         'https://sourcebooks.web.fordham.edu/basis/anskar.asp', DATE,
         'Search extracts: Ansgar\'s life by his companion and successor Rimbert; the Swedish king Björn requested missionaries (829) and Ansgar preached at Birka; on his '
         'second visit (c. 852) King Olof ruled at Birka; the Swedes\' raid on Courland (Seeburg, Apuole).'),
        (UIB_RIMB, 'Medieval Nordic Text Archive wiki, University of Bergen, "Rimbertus" (read through a search extract)', 'https://medieval.wiki.uib.no/Rimbertus', DATE,
         'Search extract: the Vita Anskarii was written after Ansgar\'s death in 865 and before the death of King Louis in 876.'),
        (SNL_GNUPA, 'Store norske leksikon, "Gnupa" (read through a search extract)', 'https://snl.no/Gnupa', DATE,
         'Search extract: Gnupa (d. c. 935) was a king in Jutland of Swedish descent; his father Olof conquered the land around Hedeby in South Jutland and founded a realm '
         'there; Gnupa married Astrid, daughter of a Jutish magnate, and ruled over parts of Jutland; the Hedeby runestone "Asfrid made these stones after Sigtryg, her and Gnupa\'s son".'),
        (NATMUS_GRL, 'National Museum of Denmark (natmus.dk), "Prehistory of Greenland: Norse" (read through a search extract)',
         'https://natmus.dk/organisation/forskning-og-kulturarv/nyere-tid-og-verdens-kulturer/etnografisk-samling/arktisk-forskning/prehistory-of-greenland/norse', DATE,
         'Search extract: in the landnám period elite farmers organised the trade; in 1261 the Norse settlements became affiliated to the Norwegian crown, which introduced '
         'the royal trade monopoly; the elite farmers apparently kept their central status after 1261.'),
        (LHW_JAM, 'lokalhistoriewiki.no, "Jamtland" (read through a search extract)', 'https://lokalhistoriewiki.no/wiki/Jamtland', DATE,
         'Search extract: Jämtland belonged to the Norwegian realm 1178–1645; when Sverre took it in 1178 it had for a time been a self-governing peasant republic without any real state administration.'),
        (NATMUS_OCC, 'National Museum of Denmark (en.natmus.dk), "German occupation (1940–1945)" (read through a search extract)',
         'https://en.natmus.dk/historical-knowledge/denmark/german-occupation-1940-1945/', DATE,
         'Search extract: Germany attacked Denmark on 9 April 1940; to stop the August unrest the Germans demanded the death penalty for sabotage, the government refused, '
         'the occupiers imposed a state of emergency and on 29 August 1943 the government ceased to function; the Germans disarmed the Danish army.'),
        (EHRI_DK, 'European Holocaust Research Infrastructure, country report "Denmark" (portal.ehri-project.eu; read through a search extract)', 'https://portal.ehri-project.eu/countries/dk', DATE,
         'Search extract: until 1943 the Danish government kept autonomy in domestic affairs; it resigned on 29 August 1943 and German authorities took direct control of the '
         'military and police, other parts of the administration remaining in Danish hands; the occupation ended in May 1945; before the war Denmark had 3.85 million people.'),
        (NSTN_IMSEN, 'Norwegian SciTech News (NTNU), "Medieval Norwegian realm comes under the microscope" (2015, on S. Imsen\'s project on the Norwegian tributary lands; read through search extracts)',
         'https://norwegianscitechnews.com/2015/08/medieval-norwegian-realm-comes-under-the-microscope/', DATE,
         'Search extracts: the Icelanders and the peoples of the other tributary lands paid taxes to the Norwegian king and were his subjects; Iceland\'s subjugation to the '
         'Norwegian king (1262) replaced its own rule; Jemtland was forced to accept the Norwegian king\'s rule as early as 1170 but became a full part of Norway only in 1570.'),
        (ADAM_ICE, 'Adam of Bremen, Gesta Hammaburgensis ecclesiae pontificum (c. 1075), book IV, on Iceland, as summarised by enwiki "Icelandic Commonwealth" and "Adam of Bremen"',
         'https://en.wikipedia.org/wiki/Icelandic_Commonwealth', DATE,
         'Adam (c. 1075) describes the Icelanders as having no king but the law (the first contemporary record of the Commonwealth, standards I4).')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SPN(pid, n, src, en, zh, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=(TAG[0] + en).strip(), note_zh=(TAG[1] + zh).strip(),
               drop_phases=True, **kw)
def SP(s, e, src, en, zh, cert='probable', sp='exact', ep='exact'):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': TAG[0] + en, 'note_zh': TAG[1] + zh}
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 0. vocabulary (coordinates, QIDs and zh titles from the enwiki API, 2026-11-19)
for tid, lat, lon, qid in [('place.copenhagen', '55.676', '12.568', 'Q1748'), ('place.roskilde', '55.65', '12.083', 'Q26563'),
                           ('place.niaross', '63.43', '10.393', 'Q25804'), ('place.oslo', '59.913', '10.739', 'Q585'),
                           ('place.ingvellir', '64.256', '-21.13', 'Q107370')]:
    d.set_term('places', tid, lat=lat, lon=lon, wikidata=qid, source=W,
               reason='coordinates and QID from the English Wikipedia API (S228)' + ('; hand point (the API gives no coordinates)' if tid == 'place.ingvellir' else ''))
d.add_term('places', id='place.hedeby', en='Hedeby', zh='海泽比', modern_en='Haithabu, near Schleswig', modern_zh='海塔布（石勒苏益格附近）', country='DEU', lat='54.491', lon='9.565', wikidata='Q165414',
           source=W, note_en='Viking Age trading town on the Schlei; seat of the Danish kings of the House of Olof (Sigtrygg runestones)', note_zh='施莱湾畔之维京时代商镇；奥洛夫家族丹麦诸王之驻地（西格特吕格如尼石）')
d.add_term('places', id='place.birka', en='Birka', zh='比尔卡', modern_en='Björkö, Lake Mälaren', modern_zh='梅拉伦湖比约克岛', country='SWE', lat='59.336', lon='17.545', wikidata='Q208177',
           source=W, note_en='Viking Age trading town on Björkö; the king\'s hall stood at Hovgården on neighbouring Adelsö', note_zh='比约克岛上之维京时代商镇；王之大厅位于邻近阿德尔岛之霍夫加登')
d.add_term('places', id='place.jelling', en='Jelling', zh='耶灵', modern_en='Jelling', modern_zh='耶灵', country='DNK', lat='55.756', lon='9.42', wikidata='Q835708',
           source=W, note_en='Royal seat of Gorm the Old and Harald Bluetooth (the Jelling stones and mounds); hand point (the API gives no coordinates)',
           note_zh='老戈姆与蓝牙哈拉尔之王居（耶灵石与土丘）；手工定点（API无坐标）')
d.add_term('places', id='place.bergen', en='Bergen', zh='卑尔根', modern_en='Bergen', modern_zh='卑尔根', country='NOR', lat='60.389', lon='5.33', wikidata='Q26793', source=W,
           note_en='Chief royal residence of Norway under Haakon IV and Magnus VI (13th century)', note_zh='哈康四世与马格努斯六世时期挪威之主要王居（13世纪）')

# ------------------------------------------------------------------ 1. polities, spans and phases
d.set_polity(NOR, enwiki='Kingdom of Norway (872–1397)', wikidata='Q2196956', founder_en='Harald Fairhair', founder_zh='金发王哈拉尔', source=W)
d.set_polity(ICE, enwiki='Icelandic Commonwealth', wikidata='Q62389', source=W)
d.set_polity(DEN, enwiki='Denmark', wikidata='Q35', source=W)

# --- medieval Norway, c. 872–1537
N_EN = ('Harald Fairhair\'s kingdom of western Norway, from the traditional date of his victory at Hafrsfjord (c. 872; modern work dates the battle to the 880s or later '
        'and his realm did not cover the whole country: SNL). The Danish overlordship and the earls of Lade (970–995, 1000–1015) and Cnut\'s rule (1028–1035) are '
        'phases (I5; Cnut was accepted at the thing). Iceland (1262–1264), Greenland (1261), the Faroes, Orkney and Shetland were tributary lands of the crown. From '
        '1319 it shared its kings with Sweden and from 1380 with Denmark, and in the Kalmar Union (1397–1533) with both, as a separate kingdom with its own council '
        'and law (§3.2 v1.15). Ends 1537: Christian III\'s accession charter (1536) declared Norway a Danish province, and the Norwegian council of the realm was '
        'abolished after Archbishop Olav Engelbrektsson fled (April 1537). Nominal end: 1814 (Norway remained a kingdom in name within Denmark–Norway until the '
        'Treaty of Kiel). Evidence tier A (I4 v1.24): first contemporary record c. 890 (Ohthere\'s account of Norway at King Alfred\'s court); the first Norwegian king '
        'named in a contemporary record is Eric Bloodaxe (coins struck at York, c. 948–954).')
N_ZH = ('金发王哈拉尔之西挪威王国，以其哈夫斯峡湾之战胜利之传统年份（约872年）为始（现代研究定此战于880年代或更晚，且其王国未及全境：《挪威大百科》）。丹麦宗主权与拉德伯爵统治'
        '（970—995年、1000—1015年）及克努特统治（1028—1035年）均为阶段（I5；克努特经庭会承认）。冰岛（1262—1264年）、格陵兰（1261年）、法罗群岛、奥克尼与设得兰为王室之纳贡属地。'
        '1319年起与瑞典、1380年起与丹麦共戴一君，卡尔马联合期间（1397—1533年）与两国共主，仍为保有本国参政院与法律之独立王国（§3.2 v1.15）。1537年终：克里斯蒂安三世之即位宪章'
        '（1536年）宣布挪威为丹麦行省，奥拉夫·恩格尔布雷克松大主教出逃（1537年4月）后挪威王国参政院被废。名义终止：1814年（挪威于丹麦—挪威中名义上仍为王国，至基尔条约止）。'
        '证据等级A（I4 v1.24）：最早同时代记载为约890年（奥塔尔于阿尔弗雷德王宫廷所述之挪威）；同时代记载中最早之挪威国王为血斧埃里克（约948—954年约克所铸钱币）。')
SPN(NOR, 1, W + ';' + SNL_872 + ';' + SNL_NOR, N_EN, N_ZH, certainty='disputed', start=872, end=1537, start_precision='circa', end_precision='exact')
rp(NOR, [P(872, 970, 'Fairhair kings', '金发王诸王',
           'From Hafrsfjord (traditionally c. 872): Harald Fairhair\'s kingdom on the western coast, Eric Bloodaxe, Haakon the Good and Harald Greycloak, until the Danish king Harald Bluetooth and Earl Haakon took the kingdom (c. 970).',
           '自哈夫斯峡湾之战（传统约872年）起：金发王哈拉尔之西海岸王国，血斧埃里克、善良者哈康与灰袍哈拉尔，至丹麦王蓝牙哈拉尔与哈康伯爵夺取王国（约970年）止。'),
         P(970, 1035, 'Lade earls, the two Olafs and Danish overlordship', '拉德伯爵、两位奥拉夫与丹麦宗主权',
           'From Earl Haakon\'s rule under Harald Bluetooth (c. 970): Olaf Tryggvason (995–1000), the earls Eric and Sweyn under Sweyn Forkbeard, Olaf II and Christianisation, Stiklestad (1030) and Cnut\'s rule, until Magnus the Good (1035).',
           '自哈康伯爵于蓝牙哈拉尔治下统治（约970年）起：奥拉夫·特里格维松（995—1000年），叉须王斯韦因治下之埃里克与斯韦因二伯爵，奥拉夫二世与基督教化，斯蒂克莱斯塔德之战（1030年）与克努特统治，至善良者马格努斯（1035年）止。'),
         P(1035, 1130, 'Consolidated kingdom', '王国之巩固',
           'From Magnus the Good (1035): Harald Hardrada (1046–1066) and Stamford Bridge, Olaf Kyrre\'s peace and towns, Magnus Barefoot in the Isles and the joint rule of his sons, until Sigurd the Crusader\'s death (1130).',
           '自善良者马格努斯（1035年）起：无情者哈拉尔（1046—1066年）与斯坦福桥之战，和平者奥拉夫之安定与城镇，赤脚马格努斯经略诸岛及其诸子共治，至十字军西居尔去世（1130年）止。'),
         P(1130, 1240, 'Civil war era', '内战时期',
           'From Sigurd\'s death (1130): rival kings and pretenders, the archbishopric of Nidaros (1152/53) and the succession law (1163), Sverre and the Birkebeiner against the Bagler, until Haakon IV defeated Duke Skule (1240).',
           '自西居尔去世（1130年）起：诸王与觊觎者相争，尼达罗斯大主教区（1152/53年）与继承法（1163年），斯韦雷与桦腿党对抗主教党，至哈康四世击败斯库莱公爵（1240年）止。'),
         P(1240, 1319, 'High medieval kingdom', '中世纪盛期王国',
           'From the end of the civil wars (1240): Haakon IV and Magnus the Law-mender, Greenland (1261) and Iceland (1262–1264) under the crown, the Treaty of Perth (1266) and the national law (1274), until Haakon V\'s death (1319).',
           '自内战结束（1240年）起：哈康四世与立法者马格努斯，格陵兰（1261年）与冰岛（1262—1264年）归于王室，珀斯条约（1266年）与全国法典（1274年），至哈康五世去世（1319年）止。'),
         P(1319, 1397, 'Unions and the Black Death', '共主联盟与黑死病',
           'From Magnus VII\'s accession (1319): the union with Sweden, the Black Death (1349) and the fall in population, Haakon VI and Olav IV, Margaret\'s regency, until the Kalmar coronation (1397).',
           '自马格努斯七世即位（1319年）起：与瑞典之联合，黑死病（1349年）与人口锐减，哈康六世与奥拉夫四世，玛格丽特摄政，至卡尔马加冕（1397年）止。'),
         P(1397, 1537, 'Kalmar Union and the council of the realm', '卡尔马联合与王国参政院',
           'From the Kalmar coronation (1397): kings elected in the union, the pledge of Orkney and Shetland (1468–1469), the council of the realm and Archbishop Olav Engelbrektsson, until the end of the council (1537).',
           '自卡尔马加冕（1397年）起：联合中选立之国王，奥克尼与设得兰之典押（1468—1469年），王国参政院与奥拉夫·恩格尔布雷克松大主教，至参政院终结（1537年）止。')],
   src=W + ';' + SNL_NOR)

# --- Icelandic Commonwealth, 930–1262
I_EN = ('The Althing was established (930) on Úlfljótr\'s counsel, with the laws he brought from Norway (Íslendingabók); the lawspeaker presided and the chieftains '
        '(goðar) held power without a king or any executive office (§2 R2 a: an assembly community making law for the whole island and acting for it). Ends 1262: by '
        'the Old Covenant (1262–1264) the Icelanders submitted to the king of Norway and became a tributary land of his realm (Imsen). Nominal end: 1264 (the last '
        'districts swore to the Old Covenant). Evidence tier A (I4 v1.24): first contemporary record c. 1075 (Adam of Bremen describes the Icelanders as having no king but the law).')
I_ZH = ('阿尔庭依乌尔夫柳特尔之议而立（930年），用其自挪威带来之法律（《冰岛人之书》）；法律宣讲者主持，诸酋长（戈迪）掌权，无国王亦无任何执行职位（§2 R2 a：为全岛立法并代表全岛对外之议会共同体）。'
        '1262年终：冰岛人依旧约（1262—1264年）臣服挪威国王，成为其王国之纳贡属地（伊姆森）。名义终止：1264年（最后诸区宣誓遵守旧约）。'
        '证据等级A（I4 v1.24）：最早同时代记载为约1075年（不来梅的亚当记冰岛人无王，唯以法律为王）。')
SPN(ICE, 1, W + ';' + ISLB + ';' + NSTN_IMSEN + ';' + ADAM_ICE, I_EN, I_ZH, start=930, end=1262, start_precision='exact', end_precision='exact')
rp(ICE, [P(930, 1000, 'Pagan commonwealth', '多神教时期之联邦',
           'From the founding of the Althing (930): the quarter courts (c. 965), the settlement of Greenland from Iceland (c. 985), until the Althing accepted Christianity (1000).',
           '自阿尔庭成立（930年）起：四区法庭（约965年），自冰岛移民格陵兰（约985年），至阿尔庭接受基督教（1000年）止。'),
         P(1000, 1118, 'Christian commonwealth', '基督教时期之联邦',
           'From the conversion (1000): the Fifth Court (c. 1005), the bishopric of Skálholt (1056) and the tithe law (1097), until the laws were written down (winter 1117–1118).',
           '自改宗（1000年）起：第五法庭（约1005年），斯卡尔霍尔特主教区（1056年）与什一税法（1097年），至法律成文（1117—1118年冬）止。'),
         P(1118, 1220, 'Written law and the saga age', '成文法与萨迦时代',
           'From the written laws (1118): Íslendingabók, the bishopric of Hólar\'s schools, the chieftaincies gathered by a few families, until the Sturlungs\' feuds opened the crisis (c. 1220).',
           '自法律成文（1118年）起：《冰岛人之书》，霍拉尔主教区之学校，酋长权集中于少数家族，至斯图鲁松家族之争端开启危机（约1220年）止。'),
         P(1220, 1262, 'Sturlung age', '斯图鲁松时代',
           'From Snorri Sturluson\'s second term as lawspeaker (1222) and the Sturlung feuds: Örlygsstaðir (1238), Haakon IV\'s agents, Gissur Þorvaldsson as earl, until the Old Covenant (1262).',
           '自斯诺里·斯图鲁松再任法律宣讲者（1222年）与斯图鲁松家族之争起：厄吕格斯塔济尔之战（1238年），哈康四世之代理人，基苏尔·托尔瓦尔德松受封伯爵，至旧约（1262年）止。')],
   src=W + ';' + ISLB)

# --- Kingdom of Denmark, c. 936–
D1_EN = ('Gorm the Old\'s kingdom, from Jelling (by c. 936). The kings of the Danes named in the Frankish annals 777–873 are a polity of their own (S227 R1 a, added in '
         'S228), and the House of Olof at Hedeby (c. 900–c. 936) another (D1 a); Gorm\'s house is not attested as theirs (§3.3). Cnut the Great ruled it with England '
         'and Norway (North Sea Empire, 1019–1035), personal unions (§3.2 v1.15). Ends 1332: after Christopher II\'s death no king was chosen; the realm was pledged to '
         'the counts of Holstein and Scania passed to Sweden (D4 a; Britannica; Aarhus University). Evidence tier A (I4 v1.24): first contemporary record c. 955 (the '
         'smaller Jelling stone raised by King Gorm).')
D1_ZH = ('老戈姆之王国，以耶灵为中心（约936年前已立）。777—873年法兰克编年史所载之丹麦人诸王另为一政权（S227 R1 a，S228新增），海泽比之奥洛夫家族（约900—约936年）亦另为一政权（D1 a）；'
         '戈姆家族未见与之同系之记载（§3.3）。克努特大帝兼领英格兰与挪威（北海帝国，1019—1035年），为共主联盟（§3.2 v1.15）。1332年终：克里斯托弗二世去世后未立新王；王国典押予荷尔斯泰因诸伯爵，'
         '斯堪尼亚归瑞典（D4 a；大英百科；奥胡斯大学）。证据等级A（I4 v1.24）：最早同时代记载为约955年（戈姆王所立之耶灵小石）。')
SPN(DEN, 1, W + ';' + DH_LIN + ';' + BRIT_LMA + ';' + AU_MORT, D1_EN, D1_ZH, start=936, end='', start_precision='circa', end_precision='')
D2_EN = ('After a gap (1332–1340: the interregnum, when the kingdom was pledged to the counts of Holstein and Scania held by Sweden), Valdemar IV, Christopher II\'s son, '
         'was made king by agreement with the Holstein counts (1340) and recovered the pledged lands: the same house and kingdom restored within eight years (§3.3). '
         'From 1397 its kings were also kings of Norway and, at times, of Sweden in the Kalmar Union, a personal union (§3.2 v1.15). Frederick I was elected after '
         'Christian II\'s deposition (1523), within the Oldenburg house. Norway was declared a Danish province (1536–1537) and governed from Copenhagen (Denmark–Norway); '
         'absolute monarchy from 1660 (a phase, v1.4). By the Treaty of Kiel (1814) Denmark ceded Norway to Sweden, a territorial loss of the same kingdom and house (§3.2). '
         'The king renounced absolute rule in March 1848 and the constitution of 5 June 1849 followed (constitutional monarchy, v1.4); Schleswig and Holstein were lost '
         'in 1864. Under German occupation (9 April 1940) the king, government, Rigsdag, courts and army stayed in office until 29 August 1943, when the government ceased '
         'to function under German martial law (S227 R4 a; National Museum of Denmark).')
D2_ZH = ('经中断（1332—1340年：空位期，王国典押予荷尔斯泰因诸伯爵，斯堪尼亚为瑞典所据）后，克里斯托弗二世之子瓦尔德马四世经与荷尔斯泰因诸伯爵协议立为国王（1340年），并收复典押之地：'
         '同一王室与王国于八年内恢复（§3.3）。1397年起其国王兼任挪威国王，并时而兼任瑞典国王，即卡尔马联合，为共主联盟（§3.2 v1.15）。克里斯蒂安二世被废后弗雷德里克一世当选（1523年），'
         '属奥尔登堡王室。挪威被宣布为丹麦行省（1536—1537年），由哥本哈根统治（丹麦—挪威）；1660年起为绝对君主制（阶段，v1.4）。依基尔条约（1814年）丹麦将挪威割让瑞典，'
         '为同一王国与王室之领土损失（§3.2）。国王于1848年3月放弃专制，1849年6月5日颁布宪法（君主立宪，v1.4）；1864年丧失石勒苏益格与荷尔斯泰因。德国占领（1940年4月9日）后，'
         '国王、政府、议会、法院与军队仍在任，至1943年8月29日政府于德国戒严下停止运作（S227 R4 a；丹麦国家博物馆）。')
D3_EN = ('After a dependency gap (1943–1945: German martial law from 29 August 1943; the permanent secretaries kept the administration under the occupation authority, '
         'S227 R4 a, T2), the Danish government returned at the liberation (Buhl\'s liberation government, 5 May 1945) under the same king and constitution (§3.3a). '
         'Constitution of 1953 (unicameral Folketing, female succession); Greenland integrated in 1953 (home rule 1979) and the Faroes self-governing from 1948, both '
         'inside the realm (X0877).')
D3_ZH = ('经依附中断（1943—1945年：1943年8月29日起德国戒严；各部常务次官于占领当局下维持行政，S227 R4 a，T2）后，丹麦政府于解放时恢复（布尔之解放政府，1945年5月5日），'
         '同一国王与宪法（§3.3a）。1953年宪法（一院制议会、女性继承）；格陵兰于1953年并入（1979年自治），法罗群岛1948年起自治，均在王国之内（X0877）。')
d.add_gap(DEN, last_year=1332, resume_year=1340, source=W + ';' + BRIT_LMA + ';' + AU_MORT, reason_en='D4 a: the interregnum 1332–1340',
          note_en=D2_EN, note_zh=D2_ZH)
d.add_gap(DEN, last_year=1943, resume_year=1945, source=W + ';' + NATMUS_OCC + ';' + EHRI_DK, reason_en='S227 R4 a: German martial law 29 August 1943 – 5 May 1945',
          note_en=D3_EN, note_zh=D3_ZH)
for n_, sp_, ep_ in ((2, 'exact', 'exact'), (3, 'exact', '')):
    s_ = [x for x in d.spans(DEN) if x['span_no'] == str(n_)][0]
    s_['start_precision'], s_['end_precision'], s_['certainty'] = sp_, ep_, 'probable'
s1 = [x for x in d.spans(DEN) if x['span_no'] == '1'][0]
s1['end_precision'] = 'exact'
rp(DEN, [P(936, 1042, 'Jelling dynasty and the North Sea Empire', '耶灵王朝与北海帝国',
           'From Gorm the Old (by c. 936): Harald Bluetooth\'s conversion (c. 965) and the ring fortresses, Sweyn Forkbeard\'s conquest of England (1013), Cnut the Great and Harthacnut, until Magnus the Good (1042).',
           '自老戈姆（约936年前）起：蓝牙哈拉尔改宗（约965年）与环形堡垒，叉须王斯韦因征服英格兰（1013年），克努特大帝与哈尔达克努特，至善良者马格努斯（1042年）止。'),
         P(1042, 1157, 'Estridsen kings and the civil wars', '埃斯特里德森诸王与内战',
           'From Magnus the Good (1042): Sweyn Estridsen and his five sons, the archbishopric of Lund (1103/04), the murder of Canute Lavard (1131) and the civil wars, until Grathe Heath (1157).',
           '自善良者马格努斯（1042年）起：斯韦因·埃斯特里德森及其五子，隆德大主教区（1103/04年），卡努特·拉瓦德遇害（1131年）与内战，至格拉特荒原之战（1157年）止。'),
         P(1157, 1241, 'Valdemarian age', '瓦尔德马时代',
           'From Valdemar I\'s sole rule (1157): Absalon, the Wendish crusades and Rügen (1168), Valdemar II\'s Baltic empire and Lindanise (1219), the defeat at Bornhöved (1227), until the Jutland Code and Valdemar II\'s death (1241).',
           '自瓦尔德马一世独治（1157年）起：阿布萨隆，文德十字军与吕根岛（1168年），瓦尔德马二世之波罗的海帝国与林达尼塞之战（1219年），博恩赫沃德之败（1227年），至日德兰法典与瓦尔德马二世去世（1241年）止。'),
         P(1241, 1332, 'Late Valdemarian kingdom and the pledges', '瓦尔德马王朝后期与王国典押',
           'From Eric IV (1241): the brothers\' feuds, the coronation charter of 1282, Eric VI\'s costly wars, Christopher II and the pledging of the realm, until his death (1332).',
           '自埃里克四世（1241年）起：兄弟争斗，1282年加冕宪章，埃里克六世耗资甚巨之战争，克里斯托弗二世与王国之典押，至其去世（1332年）止。'),
         P(1340, 1397, 'Valdemar IV and Margaret', '瓦尔德马四世与玛格丽特',
           'From Valdemar IV\'s accession (1340): the recovery of the pledged lands, the sale of Estonia (1346), Gotland (1361) and the Hanseatic war (Stralsund, 1370), Olaf II and Margaret, until the Kalmar coronation (1397).',
           '自瓦尔德马四世即位（1340年）起：收复典押之地，出售爱沙尼亚（1346年），哥得兰（1361年）与汉萨战争（施特拉尔松德，1370年），奥拉夫二世与玛格丽特，至卡尔马加冕（1397年）止。'),
         P(1397, 1523, 'Kalmar Union', '卡尔马联合',
           'From the Kalmar coronation (1397): Eric of Pomerania and the Sound Dues (c. 1429), Christopher of Bavaria, the Oldenburg kings (1448), the University of Copenhagen (1479), until Christian II\'s deposition (1523).',
           '自卡尔马加冕（1397年）起：波美拉尼亚的埃里克与松德海峡税（约1429年），巴伐利亚的克里斯托弗，奥尔登堡诸王（1448年），哥本哈根大学（1479年），至克里斯蒂安二世被废（1523年）止。'),
         P(1523, 1536, 'Frederick I and the Count\'s Feud', '弗雷德里克一世与伯爵之争',
           'From Frederick I\'s election (1523): the break with Sweden, the Lutheran preachers, the Count\'s Feud (1534–1536), until Christian III\'s victory and the Reformation (1536).',
           '自弗雷德里克一世当选（1523年）起：与瑞典决裂，路德宗布道者，伯爵之争（1534—1536年），至克里斯蒂安三世获胜与宗教改革（1536年）止。'),
         P(1536, 1660, 'Denmark–Norway under the council', '参政院治下之丹麦—挪威',
           'From the Reformation (1536): Norway made a province (1537), the Northern Seven Years\' War, Christian IV and the Thirty Years\' War, the losses at Brömsebro (1645) and Roskilde (1658), until absolutism (1660).',
           '自宗教改革（1536年）起：挪威成为行省（1537年），北方七年战争，克里斯蒂安四世与三十年战争，布伦瑟布鲁（1645年）与罗斯基勒（1658年）之丧地，至专制（1660年）止。'),
         P(1660, 1720, 'Early absolutism', '专制早期',
           'From the introduction of absolutism (1660): the Royal Law (1665), the Scanian War (1675–1679) and Christian V\'s Danish Law (1683), the Great Northern War, until the Peace of Frederiksborg (1720).',
           '自实行专制（1660年）起：《王法》（1665年），斯堪尼亚战争（1675—1679年）与克里斯蒂安五世《丹麦法》（1683年），大北方战争，至腓特烈堡和约（1720年）止。'),
         P(1720, 1814, 'Peace, reform and the Napoleonic wars', '和平、改革与拿破仑战争',
           'From the Peace of Frederiksborg (1720): Greenland\'s colonisation (1721), Struensee and the agrarian reforms (from 1788), the battles of Copenhagen (1801, 1807) and the alliance with France, until the Treaty of Kiel (1814).',
           '自腓特烈堡和约（1720年）起：格陵兰之殖民（1721年），施特林泽与农业改革（1788年起），哥本哈根之战（1801、1807年）与法国结盟，至基尔条约（1814年）止。'),
         P(1814, 1848, 'Late absolutism', '专制晚期',
           'From the Treaty of Kiel (1814): the state bankruptcy (1813) and recovery, the consultative provincial assemblies (1834), until the end of absolutism (March 1848).',
           '自基尔条约（1814年）起：国家破产（1813年）与恢复，咨议性省议会（1834年），至专制终结（1848年3月）止。'),
         P(1848, 1864, 'June Constitution and the Schleswig wars', '六月宪法与石勒苏益格战争',
           'From the March Ministry (1848): the First Schleswig War (1848–1851), the June Constitution (1849), the November Constitution (1863), until the defeat in the Second Schleswig War (1864).',
           '自三月内阁（1848年）起：第一次石勒苏益格战争（1848—1851年），六月宪法（1849年），十一月宪法（1863年），至第二次石勒苏益格战争战败（1864年）止。'),
         P(1864, 1901, 'Estrup era', '埃斯特鲁普时代',
           'From the peace of Vienna (1864): the revised constitution (1866), cooperatives and the farmers\' movement, Estrup\'s provisional laws (1885–1894), until the Change of System (1901).',
           '自维也纳和约（1864年）起：修订宪法（1866年），合作社与农民运动，埃斯特鲁普之临时法令（1885—1894年），至“体制变革”（1901年）止。'),
         P(1901, 1943, 'Parliamentary democracy and occupation', '议会民主与占领',
           'From the Change of System (1901): women\'s suffrage (1915), the reunion with North Schleswig (1920), the Kanslergade settlement (1933), the German occupation (1940), until the government ceased to function (29 August 1943).',
           '自“体制变革”（1901年）起：妇女选举权（1915年），与北石勒苏益格重新统一（1920年），坎斯勒街协议（1933年），德国占领（1940年），至政府停止运作（1943年8月29日）止。'),
         P(1945, 1973, 'Liberation and the welfare state', '解放与福利国家',
           'From the liberation (5 May 1945): NATO (1949), the constitution of 1953 and Greenland\'s integration, the universal welfare state under the Social Democrats, until accession to the European Communities (1973).',
           '自解放（1945年5月5日）起：北约（1949年），1953年宪法与格陵兰并入，社会民主党治下之普遍福利国家，至加入欧洲共同体（1973年）止。'),
         P(1973, '', 'European Communities and the modern kingdom', '欧洲共同体与现代王国',
           'From accession to the European Communities (1973): the oil crises, the Maastricht referendums (1992–1993), Greenland\'s home rule (1979) and self-government (2009), Margrethe II\'s abdication (2024).',
           '自加入欧洲共同体（1973年）起：石油危机，马斯特里赫特公投（1992—1993年），格陵兰自治（1979年）与自治政府（2009年），玛格丽特二世退位（2024年）。')],
   src=W + ';' + DH_LIN)

# --- adds
K_EN = ('S227 C005 (R1 a). The Royal Frankish Annals and their continuations name the kings of the Danes year by year: Sigfred, who sheltered Widukind (777) and '
        'exchanged envoys with Charlemagne (782, 798); Godfred (804–810), who built a rampart on the Danevirke line, moved the merchants of Reric to Hedeby (808) and '
        'fought the Franks; Hemming (810–812), who made peace on the Eider (811); the rival lines of Harald Klak and the sons of Godfred (812–827); Horik I (to 854) '
        'and Horik II (to after 864); and the brothers Sigfred and Halfdan, whose envoys met Louis the German in 873 (Aarhus University list). The record then falls '
        'silent until the 930s, and neither the Hedeby kings nor Gorm\'s house is attested as their line (§3.3). Span from the first annal entry (777) to the last (873). '
        'Evidence tier A (I4 v1.24): first contemporary record 777 (the Royal Frankish Annals: Widukind\'s flight to King Sigfred).')
K_ZH = ('S227 C005（R1 a）。《法兰克王家编年史》及其续编逐年记载丹麦人诸王：收留维杜金德（777年）并与查理曼互遣使节（782、798年）之西格弗雷德；于丹麦墙一线筑垒、迁雷里克商人至海泽比（808年）'
        '并与法兰克人交战之戈德弗雷德（804—810年）；于艾德河媾和（811年）之海明（810—812年）；哈拉尔·克拉克与戈德弗雷德诸子两系相争（812—827年）；霍里克一世（至854年）与霍里克二世（至864年后）；'
        '以及873年遣使会见日耳曼人路易之西格弗雷德与哈夫丹兄弟（奥胡斯大学王表）。其后记载中断至930年代，海泽比诸王与戈姆家族均未见与之同系（§3.3）。年限取首条（777年）至末条（873年）编年记载。'
        '证据等级A（I4 v1.24）：最早同时代记载为777年（《法兰克王家编年史》：维杜金德投奔西格弗雷德王）。')
DANES = d.add_polity(fields={'region_id': NE, 'evidence_tier': 'A', 'present_day_codes': 'DNK;DEU;SWE', 'name_en': 'Kingdom of the Danes', 'name_zh': '丹麦人王国',
                             'qualifier_en': 'Carolingian era', 'qualifier_zh': '加洛林时代', 'enwiki': 'List of Danish monarchs', 'wikidata': '',
                             'founder_en': 'Sigfred', 'founder_zh': '西格弗雷德'},
                     spans=[SP(777, 873, W + ';' + DH_LIN, K_EN, K_ZH, sp='circa', ep='circa')],
                     phases=[P(777, 810, 'Sigfred and Godfred', '西格弗雷德与戈德弗雷德',
                               'From Widukind\'s flight to King Sigfred (777): the Saxon wars on the border, Godfred\'s rampart, the destruction of Reric (808) and his attack on Frisia, until his murder (810).',
                               '自维杜金德投奔西格弗雷德王（777年）起：边境之萨克森战争，戈德弗雷德之壁垒，摧毁雷里克（808年）与进攻弗里斯兰，至其遇刺（810年）止。'),
                             P(810, 873, 'Godfred\'s heirs and Horik', '戈德弗雷德之继承者与霍里克',
                               'From Hemming\'s peace with Charlemagne (810–811): the war of the two lines, Harald Klak\'s baptism (826), Horik I\'s long reign and the raids on Francia, Horik II, until the last annal entry (873).',
                               '自海明与查理曼媾和（810—811年）起：两系之争，哈拉尔·克拉克受洗（826年），霍里克一世之长期统治与劫掠法兰克，霍里克二世，至最后一条编年记载（873年）止。')],
                     ratings={}, source=W + ';' + DH_LIN, reason_en=TAG[0] + 'S227 C005 (R1 a)')
H_EN = ('S227 C013 (test; D1 a). Adam of Bremen (c. 1075), from King Sweyn Estridsen, names Olof, who came from the Swedes after the Viking defeats of 891 and took the '
        'kingdom, and his sons Gyrd and Gnupa, then Sigtrygg. Two contemporary records name two successive kings: Widukind of Corvey names "Chnuba", king of the Danes, '
        'whom Henry I forced to pay tribute and be baptised (934), and the two Sigtrygg runestones at Hedeby (DR 2, DR 4), raised by Asfrid after "King Sigtrygg, her '
        'son and Gnupa\'s" (SNL; the Aarhus University list counts Gnupa and Sigtryg among the kings). R1 a: a polity of its own; its seat was Hedeby and its known '
        'realm South Jutland (SNL: "ruled over parts of Jutland"); Adam doubted that Denmark was one realm then. Ends c. 936, when Harthacnut\'s and Gorm\'s house '
        'displaced it. Evidence tier B (I4 v1.24): first contemporary record 934 (Widukind; the runestones c. 934–940), after the midpoint (borderline; the kings before '
        'Gnupa are known only from Adam\'s later account).')
H_ZH = ('S227 C013（检验；D1 a）。不来梅的亚当（约1075年）据斯韦因·埃斯特里德森王所述，记891年维京人败后自瑞典人处而来夺取王国之奥洛夫，其子吉尔德与格努帕，及西格特吕格。'
        '两种同时代记载载有两代相继之王：科尔维的维杜金德记“克努巴”为丹麦人之王，934年为亨利一世所迫纳贡受洗；海泽比之两块西格特吕格如尼石（DR 2、DR 4）由阿斯弗丽德为“西格特吕格王，'
        '她与格努帕之子”所立（《挪威大百科》；奥胡斯大学王表列格努帕与西格特吕格为王）。R1 a：自为一政权；其驻地为海泽比，已知领域为南日德兰（《挪威大百科》：“统治日德兰部分地区”）；'
        '亚当疑当时丹麦尚非一国。约936年终，为哈尔达克努特与戈姆家族所取代。证据等级B（I4 v1.24）：最早同时代记载为934年（维杜金德；如尼石约934—940年），晚于中点'
        '（临界；格努帕之前诸王仅见于亚当之后出记述）。')
HEDEBY = d.add_polity(fields={'region_id': NE, 'evidence_tier': 'B', 'present_day_codes': 'DEU;DNK', 'name_en': 'Kingdom of the Danes', 'name_zh': '丹麦人王国',
                              'qualifier_en': 'House of Olof', 'qualifier_zh': '奥洛夫家族', 'enwiki': 'Gyrd and Gnupa', 'wikidata': '',
                              'founder_en': 'Olof', 'founder_zh': '奥洛夫'},
                      spans=[SP(900, 936, W + ';' + SNL_GNUPA + ';' + DH_LIN, H_EN, H_ZH, cert='disputed', sp='circa', ep='circa')],
                      phases=[P(900, 936, 'House of Olof at Hedeby', '海泽比之奥洛夫家族',
                                'From Olof\'s conquest (c. 900, Adam of Bremen): Gyrd and Gnupa, Henry I\'s campaign and Gnupa\'s tribute and baptism (934), Sigtrygg, until Gorm\'s house took the kingdom (c. 936).',
                                '自奥洛夫征服（约900年，不来梅的亚当）起：吉尔德与格努帕，亨利一世之征讨与格努帕之纳贡受洗（934年），西格特吕格，至戈姆家族取得王国（约936年）止。')],
                      ratings={}, source=W + ';' + SNL_GNUPA, reason_en=TAG[0] + 'S227 C013 test (D1 a: a polity c. 900–c. 936)')
S_EN = ('S227 C009 (test; D2 a). Rimbert\'s Vita Ansgarii, written by Ansgar\'s companion between 865 and 876 (University of Bergen), names the kings of the Svear: '
        'Björn, at whose request Ansgar preached at Birka (829–830); Anund, an expelled king who came back against Birka with Danish help (c. 845); and Olof, who '
        'received Ansgar\'s second mission (c. 852), had the assembly allow the Christians, and led the Svear against the Curonians (Seeburg and Apuole, c. 854). '
        'R1 a: two successive kings in a near-contemporary record; the king\'s hall stood at Hovgården beside Birka and his realm lay around Lake Mälaren. Ends c. 854 '
        'with the record; Ring and his sons (c. 936, Adam of Bremen) and Eric the Victorious (Sweden, P00432, c. 970) are not attested as the same line. Evidence tier A '
        '(I4 v1.24, borderline): first contemporary record c. 870 (the Vita, by Ansgar\'s companion, within a generation of the reigns).')
S_ZH = ('S227 C009（检验；D2 a）。安斯加尔之同伴林贝特于865至876年间所撰《安斯加尔传》（卑尔根大学）载斯维阿人诸王：应其请求安斯加尔于比尔卡传教之比约恩（829—830年）；'
        '被逐后借丹麦人之助回攻比尔卡之阿农德（约845年）；接待安斯加尔第二次传教（约852年）、令议会许可基督徒、并率斯维阿人征讨库尔兰人（塞堡与阿普奥莱，约854年）之奥洛夫。'
        'R1 a：近同时代记载中两代相继之王；王之大厅位于比尔卡旁之霍夫加登，其领域环梅拉伦湖。约854年随记载而终；林格及其诸子（约936年，不来梅的亚当）与胜利者埃里克（瑞典，P00432，约970年）'
        '均未见与之同系。证据等级A（I4 v1.24，临界）：最早同时代记载为约870年（安斯加尔同伴所撰之传，距诸王在位不足一代）。')
SVEAR = d.add_polity(fields={'region_id': NE, 'evidence_tier': 'A', 'present_day_codes': 'SWE', 'name_en': 'Kingdom of the Svear', 'name_zh': '斯维阿王国',
                             'qualifier_en': 'Birka', 'qualifier_zh': '比尔卡', 'enwiki': 'Björn at Haugi', 'wikidata': '',
                             'founder_en': 'Björn', 'founder_zh': '比约恩'},
                     spans=[SP(829, 854, W + ';' + FORDHAM_VA + ';' + UIB_RIMB, S_EN, S_ZH, cert='disputed', sp='circa', ep='circa')],
                     phases=[P(829, 854, 'Kings of the Svear at Birka', '比尔卡之斯维阿诸王',
                               'From Ansgar\'s first mission to King Björn (829): the first church at Birka, Anund\'s attack with the Danes, Olof\'s assembly and the Courland expedition, until the record ends (c. 854).',
                               '自安斯加尔首次传教至比约恩王处（829年）起：比尔卡首座教堂，阿农德借丹麦人进攻，奥洛夫之议会与库尔兰远征，至记载终止（约854年）止。')],
                     ratings={}, source=W + ';' + FORDHAM_VA, reason_en=TAG[0] + 'S227 C009 test (D2 a: a polity c. 829–c. 854)')
ADDS = [DANES, HEDEBY, SVEAR]
assert ADDS == ['P02028', 'P02029', 'P02030'], ADDS
ALL = LEG + ADDS

# ------------------------------------------------------------------ 2. names
NAMES = [(ICE, 'historiographic', 'Old Icelandic Commonwealth', '古冰岛联邦', '', '', W, 'Þjóðveldið, "the commonwealth", in modern Icelandic historiography', '现代冰岛史学称“联邦”（Þjóðveldið）'),
         (DEN, 'official', 'Kingdom of Denmark', '丹麦王国', '', '', W, 'Kongeriget Danmark', '丹麦语国名'),
         (DANES, 'historiographic', 'Danish kingdom of the Godfredings', '戈德弗雷德家族之丹麦王国', '777', '873', W, 'After King Godfred, the best-known king of the house in the Frankish annals', '以法兰克编年史中最著名之戈德弗雷德王为名')]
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
KING, QUEEN, EARL, REGT, LAW, PM = 'title.king', 'title.queen', 'title.earl', 'title.regent_shezheng', 'title.lawspeaker', 'title.prime_minister_shouxiang'
T = 'true'
C = 'circa'
FL = 'floruit'

# --- Kingdom of the Danes (enwiki "List of Danish monarchs" (pre-Knýtlinga kings) and the king articles; Aarhus University list)
LK = ('enwiki "List of Danish monarchs" and the king articles; Aarhus University, "The royal lineage"', '英文维基“丹麦君主列表”及诸王条目；奥胡斯大学“王系”')
SK = W + ';' + DH_LIN
R(DANES, '', 'Sigfred', '西格弗雷德', 777, 798, KING, sp=FL, ep=FL, src=SK, lst=LK, x_en='king of the Danes in the Royal Frankish Annals from 777 (Widukind\'s refuge) to 798 (Charlemagne\'s envoy)', x_zh='《法兰克王家编年史》载其自777年（维杜金德避难）至798年（查理曼遣使）为丹麦人之王')
R(DANES, '', 'Godfred', '戈德弗雷德', 804, 810, KING, sp=C, src=SK, lst=LK, alt_en='Gudfred', alt_zh='古德弗雷德', x_en='king from at least 804 to his murder in 810; perhaps Sigfred\'s son', x_zh='至迟804年为王，810年遇刺；或为西格弗雷德之子')
R(DANES, '', 'Hemming', '海明', 810, 812, KING, src=SK, lst=LK, x_en='Godfred\'s nephew; peace with Charlemagne on the Eider (811); died 812', x_zh='戈德弗雷德之侄；于艾德河与查理曼媾和（811年）；812年卒')
R(DANES, '', 'Sigfred', '西格弗雷德', 812, 812, KING, RIV, src=SK, lst=LK, cert='disputed', x_en='Godfred\'s nephew, killed in 812 fighting Anulo for the throne', x_zh='戈德弗雷德之侄，812年与阿努洛争位战死')
R(DANES, '', 'Anulo', '阿努洛', 812, 812, KING, RIV, src=SK, lst=LK, cert='disputed', x_en='grandson or nephew of a King Harald; killed in the battle of 812, after which his brothers took the throne', x_zh='某哈拉尔王之孙或侄；812年战死，其兄弟随后取得王位')
R(DANES, '', 'Harald Klak', '哈拉尔·克拉克', 812, 813, KING, src=SK, lst=LK, x_en='joint king with his brother Reginfrid 812–813, driven out by the sons of Godfred', x_zh='812—813年与其兄弟雷金弗里德共治，为戈德弗雷德诸子所逐')
R(DANES, '', 'Reginfrid', '雷金弗里德', 812, 813, KING, src=SK, lst=LK, x_en='joint king 812–813; killed trying to regain the kingdom (814)', x_zh='812—813年共治；814年图复位战死')
R(DANES, '', 'Horik I', '霍里克一世', 813, 854, KING, src=SK, lst=LK, x_en='son of Godfred; joint king with his brothers from 813, sole king from c. 827 (Harald Klak shared the kingship 819–827); killed by his nephew Guttorm (854)', x_zh='戈德弗雷德之子；813年起与诸兄弟共治，约827年起独治（哈拉尔·克拉克于819—827年共享王位）；854年为其侄古托姆所杀')
R(DANES, '', 'Harald Klak', '哈拉尔·克拉克', 819, 827, KING, src=SK, lst=LK, x_en='restored with Frankish help as joint king beside the sons of Godfred; baptised at Ingelheim (826); expelled 827', x_zh='借法兰克之助复位，与戈德弗雷德诸子共治；826年于英格尔海姆受洗；827年被逐')
R(DANES, '', 'Horik II', '霍里克二世', 854, 864, KING, ep=C, src=SK, lst=LK, x_en='the surviving royal child after the civil war of 854; last mentioned 864', x_zh='854年内战后幸存之王族幼子；最后见载于864年')
R(DANES, '', 'Sigfred', '西格弗雷德', 873, 873, KING, sp=FL, ep=FL, src=SK, lst=LK, x_en='joint king with his brother Halfdan; his envoys met Louis the German at Easter 873', x_zh='与其兄弟哈夫丹共治；873年复活节遣使会见日耳曼人路易')
R(DANES, '', 'Halfdan', '哈夫丹', 873, 873, KING, sp=FL, ep=FL, src=SK, lst=LK, x_en='joint king with Sigfred; his envoys met Louis the German at Metz in August 873', x_zh='与西格弗雷德共治；873年8月遣使于梅斯会见日耳曼人路易')
# --- Hedeby kings (D1 a)
LH = ('enwiki "Gyrd and Gnupa", "Olof the Brash", "Sigtrygg Gnupasson", "Sigtrygg Runestones"; SNL "Gnupa"', '英文维基“吉尔德与格努帕”“鲁莽者奥洛夫”“西格特吕格·格努帕松”“西格特吕格如尼石”；《挪威大百科》“格努帕”')
SH = W + ';' + SNL_GNUPA
R(HEDEBY, '', 'Olof', '奥洛夫', 900, '', KING, sp=C, ep='unknown', cert='disputed', src=SH, lst=LH, alt_en='Olof the Brash', alt_zh='鲁莽者奥洛夫', x_en='known only from Adam of Bremen: came from the Swedes and conquered the kingdom after Helge (c. 900)', x_zh='仅见于不来梅的亚当：自瑞典人处而来，继赫尔格之后征服王国（约900年）')
R(HEDEBY, '', 'Gnupa', '格努帕', 934, 934, KING, sp=FL, ep=FL, src=SH + ';' + DH_LIN, lst=LH, x_en='son of Olof; joint king with his brother Gyrd (Adam); "Chnuba", king of the Danes, forced by Henry I to pay tribute and accept baptism in 934 (Widukind); named on both Sigtrygg runestones', x_zh='奥洛夫之子；与其兄弟吉尔德共治（亚当）；“克努巴”，丹麦人之王，934年为亨利一世所迫纳贡受洗（维杜金德）；见于两块西格特吕格如尼石')
R(HEDEBY, '', 'Sigtrygg', '西格特吕格', '', 934, KING, ep=C, cert='disputed', src=SH + ';' + DH_LIN, lst=LH, alt_en='Sigtrygg Gnupasson', alt_zh='西格特吕格·格努帕松', x_en='son of Gnupa and Asfrid, called king on the runestone DR 2 raised after his death; Adam puts his reign c. 909–915, the runestones and Widukind about 934', x_zh='格努帕与阿斯弗丽德之子，其死后所立如尼石DR 2称之为王；亚当置其在位于约909—915年，如尼石与维杜金德则在934年前后')
# --- Svear at Birka (D2 a)
LS = ('enwiki "Björn at Haugi", "Anund Uppsale", "Olof (Swedish king 852)"; Rimbert, Vita Ansgarii', '英文维基“霍吉的比约恩”“乌普萨拉的阿农德”“奥洛夫（852年瑞典王）”；林贝特《安斯加尔传》')
SS = W + ';' + FORDHAM_VA
R(SVEAR, '', 'Björn', '比约恩', 829, 830, KING, sp=FL, ep=FL, src=SS, lst=LS, alt_en='Björn at Haugi', alt_zh='霍吉的比约恩', x_en='king of the Svear who asked for missionaries and received Ansgar at Birka (829–830); the saga king Björn at Haugi may be the same man', x_zh='请求派遣传教士并于比尔卡接待安斯加尔之斯维阿王（829—830年）；萨迦中之霍吉的比约恩或即其人')
R(SVEAR, '', 'Anund', '阿农德', 845, 845, KING, RIV, sp=FL, ep=FL, cert='disputed', src=SS, lst=LS, x_en='a king expelled by the Svear, who returned with a Danish fleet against Birka and was bought off (Vita Ansgarii ch. 19; c. 845)', x_zh='为斯维阿人所逐之王，率丹麦舰队回攻比尔卡后受赎而去（《安斯加尔传》第19章；约845年）')
R(SVEAR, '', 'Olof', '奥洛夫', 852, 854, KING, sp=FL, ep=FL, src=SS, lst=LS, x_en='king at Birka at Ansgar\'s second visit (c. 852); led the expedition against the Curonians (Seeburg, Apuole)', x_zh='安斯加尔第二次来访时（约852年）为比尔卡之王；率军征讨库尔兰人（塞堡、阿普奥莱）')

# --- medieval Norway (enwiki "List of Norwegian monarchs"; SNL "Liste over Norges monarker")
LN = ('enwiki "List of Norwegian monarchs"; SNL "Liste over Norges monarker"', '英文维基“挪威君主列表”；《挪威大百科》“挪威君主列表”')
SN = W + ';' + SNL_NOR
for rid, en, zh, s, e, ti, ro, sp, ep, cert, ae, az, xe, xz in [
        ('R006525', 'Harald I', '哈拉尔一世', 872, 932, KING, MON, C, C, 'disputed', 'Harald Fairhair', '金发王哈拉尔', 'c. 872–932 (the saga chronology; SNL c. 870–930, Lex c. 865–c. 932)', '约872—932年（萨迦纪年；《挪威大百科》约870—930年，《丹麦大百科》约865—约932年）'),
        ('R006526', 'Eric I', '埃里克一世', 932, 934, KING, MON, C, C, 'disputed', 'Eric Bloodaxe', '血斧埃里克', 'c. 932–934; later king at York', '约932—934年；后为约克之王'),
        ('R006527', 'Haakon I', '哈康一世', 934, 960, KING, MON, C, C, 'disputed', 'Haakon the Good', '善良者哈康', 'c. 934–960/961', '约934—960/961年'),
        ('R006528', 'Harald II', '哈拉尔二世', 961, 970, KING, MON, C, C, 'probable', 'Harald Greycloak', '灰袍哈拉尔', 'c. 961–970, with his brothers, under the Danish king Harald Bluetooth (SNL)', '约961—970年，与诸兄弟共治，臣属丹麦王蓝牙哈拉尔（《挪威大百科》）'),
        ('R006529', 'Harald Bluetooth', '哈拉尔·蓝牙王', 970, 986, KING, MON, C, C, 'probable', '', '', 'king of Denmark, overlord of Norway (de jure) c. 970–986 through Earl Haakon (Lex: Danish rule c. 970–995, Haakon independent from c. 986)', '丹麦国王，经哈康伯爵为挪威宗主（法理）约970—986年（《丹麦大百科》：丹麦统治约970—995年，哈康约986年起自立）'),
        ('R006530', 'Haakon Sigurdsson', '哈康·西居尔德森', 970, 995, EARL, EFF, C, 'exact', 'probable', 'Haakon Jarl', '哈康伯爵', 'Earl of Lade, de facto ruler c. 970–995, under Harald Bluetooth to c. 986', '拉德伯爵，约970—995年实际统治者，约986年前臣属蓝牙哈拉尔'),
        ('R006531', 'Olaf I', '奥拉夫一世', 995, 1000, KING, MON, 'exact', 'exact', 'probable', 'Olaf Tryggvason', '奥拉夫·特里格维松', '995–1000 (fell at Svolder)', '995—1000年（战死于斯沃尔德）'),
        ('R006532', 'Sweyn Forkbeard', '斯韦因·叉须王', 1000, 1013, KING, MON, 'exact', 'exact', 'probable', '', '', 'king of Denmark, overlord of Norway (de jure) after Svolder, 1000–1013/14', '丹麦国王，斯沃尔德之战后为挪威宗主（法理），1000—1013/14年'),
        ('R006533', 'Eric Haakonsson', '埃里克·哈康森', 1000, 1015, EARL, EFF, 'exact', 'exact', 'probable', '', '', 'Earl of Lade, de facto ruler under the Danish king 1000–1015', '拉德伯爵，1000—1015年于丹麦王治下实际统治'),
        ('R006534', 'Sweyn Haakonsson', '斯韦因·哈康森', 1000, 1015, EARL, EFF, 'exact', 'exact', 'probable', '', '', 'Earl of Lade with his brother Eric, 1000–1015/16', '与其兄弟埃里克同为拉德伯爵，1000—1015/16年'),
        ('R006535', 'Olav II', '奥拉夫二世', 1015, 1028, KING, MON, 'exact', 'exact', 'probable', 'Saint Olaf', '圣奥拉夫', '1015–1028; fell at Stiklestad (1030)', '1015—1028年；战死于斯蒂克莱斯塔德（1030年）'),
        ('R006536', 'Haakon Ericsson', '哈康·埃里克森', 1028, 1029, EARL, EFF, 'exact', 'exact', 'probable', '', '', 'Earl of Lade, Cnut\'s regent in Norway 1028–1029', '拉德伯爵，1028—1029年为克努特驻挪威之摄政'),
        ('R006537', 'Cnut the Great', '克努特大帝', 1028, 1035, KING, MON, 'exact', 'exact', 'probable', '', '', 'king of England and Denmark, hailed king of Norway 1028 (U0021)', '英格兰与丹麦国王，1028年被拥为挪威国王（U0021）'),
        ('R006538', 'Sweyn Knutsson', '斯韦因·克努特松', 1030, 1035, KING, MON, 'exact', 'exact', 'probable', '', '', 'Cnut\'s son, under-king with his mother Ælfgifu 1030–1035', '克努特之子，1030—1035年与其母埃尔夫吉弗为副王'),
        ('R006539', 'Magnus I', '马格努斯一世', 1035, 1047, KING, MON, 'exact', 'exact', 'probable', 'Magnus the Good', '善良者马格努斯', '1035–1047; also king of Denmark 1042–1047 (U0018)', '1035—1047年；1042—1047年兼丹麦国王（U0018）'),
        ('R006540', 'Harald III', '哈拉尔三世', 1046, 1066, KING, MON, 'exact', 'exact', 'probable', 'Harald Hardrada', '无情者哈拉尔', 'joint king with Magnus from 1046 (SNL 1045), sole king 1047; fell at Stamford Bridge (1066)', '1046年（《挪威大百科》1045年）起与马格努斯共治，1047年独治；战死于斯坦福桥（1066年）'),
        ('R006541', 'Magnus II', '马格努斯二世', 1066, 1069, KING, MON, 'exact', 'exact', 'probable', '', '', '1066–1069, jointly with his brother Olaf from 1067', '1066—1069年，1067年起与其兄弟奥拉夫共治'),
        ('R006542', 'Olav III', '奥拉夫三世', 1067, 1093, KING, MON, 'exact', 'exact', 'probable', 'Olaf Kyrre', '和平者奥拉夫', '1067–1093', '1067—1093年'),
        ('R006543', 'Haakon Toresfostre', '哈康·托雷斯弗斯特尔', 1093, 1095, KING, MON, 'exact', 'exact', 'probable', '', '', 'joint king with his cousin Magnus III 1093–1095', '1093—1095年与其堂兄弟马格努斯三世共治'),
        ('R006544', 'Magnus III', '马格努斯三世', 1093, 1103, KING, MON, 'exact', 'exact', 'probable', 'Magnus Barefoot', '赤脚马格努斯', '1093–1103; fell in Ulster', '1093—1103年；战死于阿尔斯特'),
        ('R006545', 'Olav Magnusson', '奥拉夫·马格努松', 1103, 1115, KING, MON, 'exact', 'exact', 'probable', '', '', 'joint king with his brothers 1103–1115 (numbered Olav IV in some lists, a number the later Olav IV Haakonsson also bears)', '1103—1115年与诸兄弟共治（部分王表列为奥拉夫四世，与后来之奥拉夫四世·哈康松同号）'),
        ('R006546', 'Eystein I', '埃斯泰因一世', 1103, 1123, KING, MON, 'exact', 'exact', 'probable', '', '', 'joint king 1103–1123', '1103—1123年共治'),
        ('R006547', 'Sigurd I', '西居尔一世', 1103, 1130, KING, MON, 'exact', 'exact', 'probable', 'Sigurd the Crusader', '十字军西居尔', 'joint king 1103–1123, sole king to 1130', '1103—1123年共治，独治至1130年'),
        ('R006548', 'Magnus IV', '马格努斯四世', 1130, 1135, KING, MON, 'exact', 'exact', 'probable', 'Magnus the Blind', '盲者马格努斯', '1130–1135, deposed and blinded by Harald Gille', '1130—1135年，为哈拉尔·吉勒所废并刺瞎'),
        ('R006549', 'Harald IV', '哈拉尔四世', 1130, 1136, KING, MON, 'exact', 'exact', 'probable', 'Harald Gille', '哈拉尔·吉勒', '1130–1136, murdered by Sigurd Slembe', '1130—1136年，为西居尔·斯莱姆贝所杀'),
        ('R006550', 'Sigurd II', '西居尔二世', 1136, 1155, KING, MON, 'exact', 'exact', 'probable', 'Sigurd Munn', '西居尔·蒙', 'joint king 1136–1155', '1136—1155年共治'),
        ('R006551', 'Inge I', '英厄一世', 1136, 1161, KING, MON, 'exact', 'exact', 'probable', 'Inge the Hunchback', '驼背英厄', 'joint king 1136–1161', '1136—1161年共治'),
        ('R006552', 'Magnus Haraldsson', '马格努斯·哈拉尔松', 1142, 1145, KING, MON, 'exact', 'exact', 'probable', '', '', 'joint king 1142–1145 (sometimes numbered Magnus V, a number Magnus Erlingsson bears in the standard list)', '1142—1145年共治（有时列为马格努斯五世，标准王表以此号归马格努斯·埃林松）'),
        ('R006553', 'Eystein II', '埃斯泰因二世', 1142, 1157, KING, MON, 'exact', 'exact', 'probable', '', '', 'joint king 1142–1157', '1142—1157年共治'),
        ('R006554', 'Haakon II', '哈康二世', 1157, 1162, KING, MON, 'exact', 'exact', 'probable', 'Haakon the Broadshouldered', '宽肩哈康', '1157–1162', '1157—1162年'),
        ('R006555', 'Magnus V', '马格努斯五世', 1161, 1184, KING, MON, 'exact', 'exact', 'probable', 'Magnus Erlingsson', '马格努斯·埃林松', '1161–1184, crowned 1163/64; fell at Fimreite', '1161—1184年，1163/64年加冕；战死于菲姆雷特'),
        ('', 'Sverre', '斯韦雷', 1177, 1184, KING, RIV, 'exact', 'exact', 'probable', 'Sverre Sigurdsson', '斯韦雷·西居尔松', 'proclaimed king by the Birkebeiner (1177) against Magnus V, until Fimreite (1184) (SNL counts his reign from 1177)', '1177年为桦腿党拥立为王，与马格努斯五世对立，至菲姆雷特之战（1184年）（《挪威大百科》自1177年计其在位）'),
        ('R006556', 'Sverre', '斯韦雷', 1184, 1202, KING, MON, 'exact', 'exact', 'probable', 'Sverre Sigurdsson', '斯韦雷·西居尔松', 'sole king 1184–1202', '1184—1202年独治'),
        ('R006557', 'Haakon III', '哈康三世', 1202, 1204, KING, MON, 'exact', 'exact', 'probable', '', '', '1202–1204', '1202—1204年'),
        ('R006558', 'Guttorm', '古托姆', 1204, 1204, KING, MON, 'exact', 'exact', 'probable', '', '', 'child king, 1204', '1204年之幼王'),
        ('R006559', 'Inge II', '英厄二世', 1204, 1217, KING, MON, 'exact', 'exact', 'probable', '', '', '1204–1217', '1204—1217年'),
        ('', 'Erling Steinvegg', '埃林·斯泰因韦格', 1204, 1207, KING, RIV, 'exact', 'exact', 'probable', '', '', 'king of the Bagler party in the Viken region 1204–1207 (SNL)', '1204—1207年维肯地区主教党之王（《挪威大百科》）'),
        ('', 'Philip Simonsson', '菲利普·西蒙松', 1207, 1217, KING, RIV, 'exact', 'exact', 'probable', '', '', 'king of the Bagler party 1207–1217; by the settlement of Kvitsøy (1208) he ruled eastern Norway with the title of earl', '1207—1217年主教党之王；依奎特瑟协议（1208年）以伯爵之衔统治东挪威'),
        ('R006560', 'Haakon IV', '哈康四世', 1217, 1263, KING, MON, 'exact', 'exact', 'probable', 'Haakon the Old', '老哈康', '1217–1263', '1217—1263年'),
        ('R006561', 'Haakon the Young', '幼哈康', 1240, 1257, KING, MON, 'exact', 'exact', 'probable', '', '', 'co-king from 1240 to his death (1257)', '1240年起为共治王，至其去世（1257年）'),
        ('R006562', 'Magnus VI', '马格努斯六世', 1257, 1280, KING, MON, 'exact', 'exact', 'probable', 'Magnus the Law-mender', '立法者马格努斯', 'co-king from 1257, sole king 1263–1280 (SNL from 1263)', '1257年起为共治王，1263—1280年独治（《挪威大百科》自1263年计）'),
        ('R006563', 'Eric II', '埃里克二世', 1273, 1299, KING, MON, 'exact', 'exact', 'probable', '', '', 'co-king from 1273, sole king 1280–1299', '1273年起为共治王，1280—1299年独治'),
        ('R006564', 'Haakon V', '哈康五世', 1299, 1319, KING, MON, 'exact', 'exact', 'probable', '', '', '1299–1319', '1299—1319年'),
        ('R006565', 'Magnus VII', '马格努斯七世', 1319, 1355, KING, MON, 'exact', 'exact', 'probable', 'Magnus Eriksson', '马格努斯·埃里克松', 'also king of Sweden; ruled Norway 1319–1355, when he handed it to his son Haakon (titular king to 1374, SNL)', '兼瑞典国王；1319—1355年统治挪威，是年交予其子哈康（名义国王至1374年，《挪威大百科》）'),
        ('R006566', 'Haakon VI', '哈康六世', 1343, 1380, KING, MON, 'exact', 'exact', 'probable', '', '', 'king from 1343 (with his father to 1355; SNL from 1355)', '1343年起为王（至1355年与其父共治；《挪威大百科》自1355年计）'),
        ('R006567', 'Olav IV', '奥拉夫四世', 1380, 1387, KING, MON, 'exact', 'exact', 'probable', 'Olav Haakonsson', '奥拉夫·哈康松', '1380–1387; also king of Denmark (Olaf II, 1376–1387)', '1380—1387年；兼丹麦国王（奥拉夫二世，1376—1387年）'),
        ('R006568', 'Margaret I', '玛格丽特一世', 1388, 1412, QUEEN, MON, 'exact', 'exact', 'probable', '', '', 'elected "sovereign lady and rightful ruler" (2 February 1388) to her death (1412)', '1388年2月2日被推为“主权女主与合法统治者”，至其去世（1412年）'),
        ('R023936', 'Eric of Pomerania', '波美拉尼亚的埃里克', 1389, 1442, KING, MON, 'exact', 'exact', 'probable', 'Eric III', '埃里克三世', 'proclaimed king 1389, crowned at Kalmar 1397; deposed by the Norwegian council 1442', '1389年被立为王，1397年于卡尔马加冕；1442年为挪威参政院所废'),
        ('R023937', 'Christopher of Bavaria', '巴伐利亚的克里斯托弗', 1442, 1448, KING, MON, 'exact', 'exact', 'probable', '', '', '1442–1448', '1442—1448年'),
        ('', 'Sigurd Jonsson', '西居尔·荣松', 1448, 1449, REGT, REG, 'exact', 'exact', 'probable', '', '', 'regent (riksforstander) for the council in the interregnum after Christopher\'s death (January 1448 – November 1449)', '克里斯托弗去世后空位期间代表参政院之摄政（1448年1月—1449年11月）'),
        ('R023938', 'Charles I', '卡尔一世', 1449, 1450, KING, MON, 'exact', 'exact', 'probable', 'Charles Knutsson', '卡尔·克努特松', 'Karl Knutsson Bonde, king of Sweden (Charles VIII); elected 1449, gave up Norway to Christian I (1450)', '卡尔·克努特松·邦德，瑞典国王（卡尔八世）；1449年当选，1450年将挪威让予克里斯蒂安一世'),
        ('R023939', 'Christian I', '克里斯蒂安一世', 1450, 1481, KING, MON, 'exact', 'exact', 'probable', '', '', '1450–1481', '1450—1481年'),
        ('', 'Jon Svaleson Smør', '约恩·斯瓦莱松·斯默尔', 1481, 1483, REGT, REG, 'exact', 'exact', 'probable', '', '', 'regent (riksforstander) for the council in the interregnum 1481–1483', '1481—1483年空位期间代表参政院之摄政'),
        ('R023940', 'John', '约翰', 1483, 1513, KING, MON, 'exact', 'exact', 'probable', 'Hans', '汉斯', 'Hans; accepted in Norway by the Halmstad recess (1483)', '汉斯；依哈尔姆斯塔德协议（1483年）为挪威所接受'),
        ('R023941', 'Christian II', '克里斯蒂安二世', 1513, 1523, KING, MON, 'exact', 'exact', 'probable', '', '', '1513–1523 (deposed)', '1513—1523年（被废）'),
        ('R023942', 'Frederick I', '弗雷德里克一世', 1524, 1533, KING, MON, 'exact', 'exact', 'probable', '', '', 'accepted in Norway on 5 August 1524 after a council-ruled interregnum', '议会治理之空位期后，于1524年8月5日为挪威所接受'),
        ('R023943', 'Olav Engelbrektsson', '奥拉夫·恩格尔布雷克松', 1533, 1537, REGT, REG, 'exact', 'exact', 'probable', '', '', 'Archbishop of Nidaros, head of the council in the interregnum 1533–1537; fled 1 April 1537', '尼达罗斯大主教，1533—1537年空位期间领导参政院；1537年4月1日出逃')]:
    R(NOR, rid, en, zh, s, e, ti, ro, sp=sp, ep=ep, cert=cert, alt_en=ae, alt_zh=az, x_en=xe, x_zh=xz, src=SN, lst=LN)

# --- Icelandic Commonwealth: the lawspeakers (enwiki "Lawspeaker", list of Icelandic lawspeakers; Íslendingabók for the lawspeakers to Ari's time)
LI = ('enwiki "Lawspeaker" (list of Icelandic lawspeakers)', '英文维基“法律宣讲者”（冰岛法律宣讲者列表）')
LIA = ('enwiki "Lawspeaker" (list of Icelandic lawspeakers); Ari Þorgilsson, Íslendingabók', '英文维基“法律宣讲者”（冰岛法律宣讲者列表）；阿里·托吉尔松《冰岛人之书》')
ice = sorted(d.rulers(ICE), key=lambda r: (int(r['start']), r['ruler_id']))
for r in ice:
    s, e = int(r['start']), int(r['end'])
    early = s <= 1134
    kw = dict(src=W + (';' + ISLB if early else ''), lst=LIA if early else LI)
    if r['ruler_id'] == 'R006959':
        R(ICE, r['ruler_id'], r['name_en'], r['name_zh'], 930, 930, LAW, HG, sp=C, ep=C, cert='disputed',
          x_en='the first lawgiver, who brought the laws from Norway (Íslendingabók); his tenure is traditional', x_zh='自挪威带来法律之首位立法者（《冰岛人之书》）；其任期为传统所载', **kw)
    elif r['ruler_id'] in ('R006960', 'R006961'):
        R(ICE, r['ruler_id'], r['name_en'], r['name_zh'], s, e, LAW, HG, cert='disputed',
          x_en='twenty summers in Íslendingabók; scholars doubt the round terms of Úlfljótr\'s first two successors', x_zh='《冰岛人之书》记二十个夏季；学者疑乌尔夫柳特尔前两任继任者之整数任期', **kw)
    else:
        R(ICE, r['ruler_id'], r['name_en'], r['name_zh'], s, e, LAW, HG, x_en=f'{s}–{e}' if s != e else f'{s}', x_zh=f'{s}—{e}年' if s != e else f'{s}年', **kw)

# --- Kingdom of Denmark: monarchs (enwiki "List of Danish monarchs"; Aarhus University list; the Royal House)
LD = ('enwiki "List of Danish monarchs"; Aarhus University, "The royal lineage"', '英文维基“丹麦君主列表”；奥胡斯大学“王系”')
SD = W + ';' + DH_LIN
for rid, en, zh, s, e, ti, sp, ep, cert, xe, xz in [
        ('R007043', 'Gorm the Old', '老戈姆', 936, 958, KING, C, C, 'probable', 'king by c. 936 to 958/964 (Aarhus: 930s–c. 958; the Royal House: 936, d. 958)', '约936年前即位，至958/964年（奥胡斯：930年代—约958年；丹麦王室：936年，卒于958年）'),
        ('R007044', 'Harald I Bluetooth', '哈拉尔一世·蓝牙', 958, 986, KING, C, C, 'probable', 'c. 958–985/986; baptised c. 965 (Jelling stone)', '约958—985/986年；约965年受洗（耶灵石）'),
        ('R007045', 'Sweyn I Forkbeard', '斯韦因一世·叉须', 986, 1014, KING, C, 'exact', 'probable', 'c. 986–1014; conquered England (1013)', '约986—1014年；征服英格兰（1013年）'),
        ('R007046', 'Harald II', '哈拉尔二世', 1014, 1018, KING, 'exact', C, 'probable', '1014–c. 1018', '1014—约1018年'),
        ('R007047', 'Cnut the Great', '克努特大帝', 1019, 1035, KING, 'exact', 'exact', 'probable', '1019–1035 (Aarhus 1018); also king of England (1016) and Norway (1028) (U0021)', '1019—1035年（奥胡斯为1018年）；兼英格兰（1016年）与挪威（1028年）国王（U0021）'),
        ('R007048', 'Harthacnut', '哈尔达克努特', 1035, 1042, KING, 'exact', 'exact', 'probable', '1035–1042; also king of England 1040–1042 (U0022)', '1035—1042年；1040—1042年兼英格兰国王（U0022）'),
        ('R007049', 'Magnus the Good', '善良者马格努斯', 1042, 1047, KING, 'exact', 'exact', 'probable', 'king of Norway, of Denmark 1042–1047 (U0018)', '挪威国王，1042—1047年兼丹麦国王（U0018）'),
        ('R007050', 'Sweyn II', '斯韦因二世', 1047, 1076, KING, 'exact', 'exact', 'probable', 'Sweyn Estridsen, 1047–1076 (Aarhus 1074/76)', '斯韦因·埃斯特里德森，1047—1076年（奥胡斯为1074/76年）'),
        ('R007051', 'Harald III', '哈拉尔三世', 1076, 1080, KING, 'exact', 'exact', 'probable', 'Harald Hen, 1076–1080 (zhwiki and Aarhus give 1074 or 1076 for his accession)', '软磨石哈拉尔，1076—1080年（中文维基与奥胡斯作1074或1076年即位）'),
        ('R007052', 'Cnut IV', '克努特四世', 1080, 1086, KING, 'exact', 'exact', 'probable', 'Saint Cnut, murdered at Odense (1086)', '圣克努特，于欧登塞遇害（1086年）'),
        ('R007053', 'Olaf I', '奥拉夫一世', 1086, 1095, KING, 'exact', 'exact', 'probable', 'Olaf Hunger', '饥饿者奥拉夫'),
        ('R007054', 'Eric I', '埃里克一世', 1095, 1103, KING, 'exact', 'exact', 'probable', 'Eric Evergood; died on pilgrimage at Paphos (1103)', '永善者埃里克；朝圣途中卒于帕福斯（1103年）'),
        ('R007055', 'Niels', '尼尔斯', 1104, 1134, KING, 'exact', 'exact', 'probable', '1104–1134', '1104—1134年'),
        ('R007056', 'Eric II', '埃里克二世', 1134, 1137, KING, 'exact', 'exact', 'probable', 'Eric Emune', '难忘者埃里克'),
        ('R007057', 'Eric III', '埃里克三世', 1137, 1146, KING, 'exact', 'exact', 'probable', 'Eric Lamb; abdicated 1146', '羔羊埃里克；1146年退位'),
        ('R007058', 'Sweyn III', '斯韦因三世', 1146, 1157, KING, 'exact', 'exact', 'probable', 'Sweyn Grathe, joint and rival king 1146–1157', '斯韦因·格拉特，1146—1157年共治兼对立之王'),
        ('R007059', 'Cnut V', '克努特五世', 1146, 1157, KING, 'exact', 'exact', 'probable', 'joint and rival king 1146–1157, murdered at Roskilde', '1146—1157年共治兼对立之王，于罗斯基勒遇害'),
        ('R007060', 'Valdemar I', '瓦尔德马一世', 1154, 1182, KING, 'exact', 'exact', 'probable', 'Valdemar the Great; joint king from 1154, sole king 1157–1182', '大瓦尔德马；1154年起共治，1157—1182年独治'),
        ('R007061', 'Cnut VI', '克努特六世', 1170, 1202, KING, 'exact', 'exact', 'probable', 'co-king from 1170, sole king 1182–1202', '1170年起为共治王，1182—1202年独治'),
        ('R007062', 'Valdemar II', '瓦尔德马二世', 1202, 1241, KING, 'exact', 'exact', 'probable', 'Valdemar the Victorious', '胜利者瓦尔德马'),
        ('R007063', 'Valdemar the Young', '年幼者瓦尔德马', 1215, 1231, KING, 'exact', 'exact', 'probable', 'co-king 1215–1231', '1215—1231年共治王'),
        ('R007064', 'Eric IV', '埃里克四世', 1232, 1250, KING, 'exact', 'exact', 'probable', 'Eric Ploughpenny; co-king from 1232, sole king 1241–1250', '犁钱埃里克；1232年起共治，1241—1250年独治'),
        ('R007065', 'Abel', '亚伯', 1250, 1252, KING, 'exact', 'exact', 'probable', '1 November 1250 – 1252', '1250年11月1日—1252年'),
        ('R007066', 'Christopher I', '克里斯托弗一世', 1252, 1259, KING, 'exact', 'exact', 'probable', '25 December 1252 – 1259', '1252年12月25日—1259年'),
        ('R007067', 'Eric V', '埃里克五世', 1259, 1286, KING, 'exact', 'exact', 'probable', 'Eric Klipping, murdered 1286', '克利平埃里克，1286年遇害'),
        ('R007068', 'Eric VI', '埃里克六世', 1286, 1319, KING, 'exact', 'exact', 'probable', 'Eric Menved', '门韦德埃里克'),
        ('R007069', 'Christopher II', '克里斯托弗二世', 1320, 1326, KING, 'exact', 'exact', 'probable', '25 January 1320 – 1326 (deposed)', '1320年1月25日—1326年（被废）'),
        ('', 'Eric Christoffersen', '埃里克·克里斯托弗森', 1321, 1326, KING, 'exact', 'exact', 'probable', 'Christopher II\'s son, co-king 1321–1326 (deposed with his father)', '克里斯托弗二世之子，1321—1326年为共治王（与其父同被废）'),
        ('R007070', 'Valdemar III', '瓦尔德马三世', 1326, 1329, KING, 'exact', 'exact', 'probable', 'Duke of Schleswig, made king under Count Gerhard III\'s guardianship 1326–1329 (Aarhus 1326–1330)', '石勒苏益格公爵，于格哈德三世伯爵监护下为王，1326—1329年（奥胡斯为1326—1330年）'),
        ('R007071', 'Christopher II', '克里斯托弗二世', 1329, 1332, KING, 'exact', 'exact', 'probable', 'restored 1329 (Aarhus 1330), died 2 August 1332 with most of the kingdom pledged', '1329年复位（奥胡斯为1330年），1332年8月2日卒，时王国大部已典押'),
        ('', 'Eric Christoffersen', '埃里克·克里斯托弗森', 1329, 1331, KING, 'exact', C, 'probable', 'co-king again from 1329 to his death (late 1331 or early 1332)', '1329年起复为共治王，至其去世（1331年末或1332年初）'),
        ('R007072', 'Valdemar IV', '瓦尔德马四世', 1340, 1375, KING, 'exact', 'exact', 'probable', 'Valdemar Atterdag, 1340–1375 (enwiki 21 June 1340; zhwiki 22 April 1340)', '瓦尔德马·阿特达格，1340—1375年（英文维基1340年6月21日；中文维基1340年4月22日）'),
        ('R007073', 'Olaf II', '奥拉夫二世', 1376, 1387, KING, 'exact', 'exact', 'probable', '3 May 1376 – 1387; also king of Norway (Olav IV, 1380–1387)', '1376年5月3日—1387年；兼挪威国王（奥拉夫四世，1380—1387年）'),
        ('R007074', 'Margaret I', '玛格丽特一世', 1387, 1412, QUEEN, 'exact', 'exact', 'probable', 'ruler of Denmark 1387–1412 (de facto; "sovereign lady" from 1387)', '1387—1412年丹麦统治者（事实上；1387年起称“主权女主”）'),
        ('R013876', 'Eric of Pomerania', '波美拉尼亚的埃里克', 1396, 1439, KING, 'exact', 'exact', 'probable', 'elected king of Denmark 1396, crowned at Kalmar (1397); Margaret governed until her death (1412); deposed 1439 (Aarhus 1412–1439)', '1396年当选丹麦国王，1397年于卡尔马加冕；玛格丽特执政至其去世（1412年）；1439年被废（奥胡斯为1412—1439年）'),
        ('R013877', 'Christopher of Bavaria', '巴伐利亚的克里斯托弗', 1440, 1448, KING, 'exact', 'exact', 'probable', '9 April 1440 – 5/6 January 1448', '1440年4月9日—1448年1月5/6日'),
        ('R013878', 'Christian I', '克里斯蒂安一世', 1448, 1481, KING, 'exact', 'exact', 'probable', '1 September 1448 – 21 May 1481', '1448年9月1日—1481年5月21日'),
        ('R013879', 'John', '约翰', 1481, 1513, KING, 'exact', 'exact', 'probable', 'Hans, 21 May 1481 – 20 February 1513', '汉斯，1481年5月21日—1513年2月20日'),
        ('R013880', 'Christian II', '克里斯蒂安二世', 1513, 1523, KING, 'exact', 'exact', 'probable', '22 July 1513 – 20 January 1523 (deposed)', '1513年7月22日—1523年1月20日（被废）'),
        ('R015174', 'Frederick I', '弗雷德里克一世', 1523, 1533, KING, 'exact', 'exact', 'probable', '13 April 1523 – 10 April 1533; interregnum 1533–1534', '1523年4月13日—1533年4月10日；1533—1534年空位'),
        ('R015175', 'Christian III', '克里斯蒂安三世', 1534, 1559, KING, 'exact', 'exact', 'probable', '4 July 1534 – 1 January 1559', '1534年7月4日—1559年1月1日'),
        ('R015176', 'Frederick II', '弗雷德里克二世', 1559, 1588, KING, 'exact', 'exact', 'probable', '', ''),
        ('R015177', 'Christian IV', '克里斯蒂安四世', 1588, 1648, KING, 'exact', 'exact', 'probable', '4 April 1588 – 28 February 1648 (a regency council to 1596)', '1588年4月4日—1648年2月28日（摄政会议至1596年）'),
        ('R015178', 'Frederick III', '弗雷德里克三世', 1648, 1670, KING, 'exact', 'exact', 'probable', 'absolute and hereditary king from 1660', '1660年起为专制世袭君主'),
        ('R015179', 'Christian V', '克里斯蒂安五世', 1670, 1699, KING, 'exact', 'exact', 'probable', '', ''),
        ('R015180', 'Frederick IV', '弗雷德里克四世', 1699, 1730, KING, 'exact', 'exact', 'probable', '', ''),
        ('R015181', 'Christian VI', '克里斯蒂安六世', 1730, 1746, KING, 'exact', 'exact', 'probable', '', ''),
        ('R015182', 'Frederick V', '弗雷德里克五世', 1746, 1766, KING, 'exact', 'exact', 'probable', '', ''),
        ('R015183', 'Christian VII', '克里斯蒂安七世', 1766, 1808, KING, 'exact', 'exact', 'probable', 'mentally ill; Struensee (1770–1772) and Crown Prince Frederick (from 1784) governed', '患精神疾病；施特林泽（1770—1772年）与王储弗雷德里克（1784年起）执政'),
        ('R015184', 'Frederick VI', '弗雷德里克六世', 1808, 1839, KING, 'exact', 'exact', 'probable', '13 March 1808 – 3 December 1839', '1808年3月13日—1839年12月3日'),
        ('R016993', 'Christian VIII', '克里斯蒂安八世', 1839, 1848, KING, 'exact', 'exact', 'probable', '3 December 1839 – 20 January 1848; king of Norway in 1814 as Christian Frederick', '1839年12月3日—1848年1月20日；1814年以克里斯蒂安·弗雷德里克之名为挪威国王'),
        ('R016995', 'Frederick VII', '弗雷德里克七世', 1848, 1863, KING, 'exact', 'exact', 'probable', '20 January 1848 – 15 November 1863; renounced absolute rule (March 1848)', '1848年1月20日—1863年11月15日；放弃专制（1848年3月）'),
        ('R017004', 'Christian IX', '克里斯蒂安九世', 1863, 1906, KING, 'exact', 'exact', 'probable', '15 November 1863 – 29 January 1906 (House of Glücksburg)', '1863年11月15日—1906年1月29日（格吕克斯堡王室）'),
        ('R017015', 'Frederick VIII', '弗雷德里克八世', 1906, 1912, KING, 'exact', 'exact', 'probable', '', ''),
        ('R017020', 'Christian X', '克里斯蒂安十世', 1912, 1943, KING, 'exact', 'exact', 'probable', 'king from 14 May 1912; also king of Iceland 1918–1944; withdrew from his functions on 29 August 1943 (row cut at the dependency gap)', '1912年5月14日起为王；1918—1944年兼冰岛国王；1943年8月29日停止行使职权（本行止于依附中断）'),
        ('', 'Christian X', '克里斯蒂安十世', 1945, 1947, KING, 'exact', 'exact', 'probable', 'from the liberation (5 May 1945) to his death (20 April 1947)', '自解放（1945年5月5日）至其去世（1947年4月20日）'),
        ('R017032', 'Frederick IX', '弗雷德里克九世', 1947, 1972, KING, 'exact', 'exact', 'probable', '20 April 1947 – 14 January 1972', '1947年4月20日—1972年1月14日'),
        ('R017041', 'Margrethe II', '玛格丽特二世', 1972, 2024, QUEEN, 'exact', 'exact', 'probable', '14 January 1972 – 14 January 2024 (abdicated)', '1972年1月14日—2024年1月14日（退位）'),
        ('R017051', 'Frederik X', '弗雷德里克十世', 2024, '', KING, 'exact', '', 'probable', 'from 14 January 2024', '2024年1月14日起')]:
    R(DEN, rid, en, zh, s, e, ti, MON, sp=sp, ep=ep, cert=cert, x_en=xe, x_zh=xz, src=SD if int(s) < 1900 else W + ';' + DH_LIN + ';' + KONGEHUSET, lst=LD)
# heads of government (constitutional monarchy from March 1848, A.3); premierminister 1848–1855, konseilspræsident 1855–1918, statsminister from 1918
LP = ('enwiki "List of prime ministers of Denmark"; Aarhus University, "The royal lineage and prime ministers"', '英文维基“丹麦首相列表”；奥胡斯大学“王系与首相”')
SP_ = W + ';' + DH_LIN
for rid, en, zh, s, e, xe, xz in [
        ('R016994', 'Adam Wilhelm Moltke', '亚当·威廉·莫尔特克', 1848, 1852, '22 March 1848 – 27 January 1852 (the March Ministry, then the November Ministry); premierminister', '1848年3月22日—1852年1月27日（三月内阁，后为十一月内阁）；称premierminister'),
        ('R016996', 'Christian Albrecht Bluhme', '克里斯蒂安·阿尔布雷克特·布卢默', 1852, 1853, '27 January 1852 – 21 April 1853', '1852年1月27日—1853年4月21日'),
        ('R016997', 'Anders Sandøe Ørsted', '安德斯·桑德厄·奥尔斯特', 1853, 1854, '21 April 1853 – 12 December 1854', '1853年4月21日—1854年12月12日'),
        ('R016998', 'Peter Georg Bang', '彼得·格奥尔格·邦', 1854, 1856, '12 December 1854 – 18 October 1856; konseilspræsident from 1855', '1854年12月12日—1856年10月18日；1855年起称konseilspræsident'),
        ('R016999', 'Carl Christoffer Georg Andræ', '卡尔·克里斯托弗·格奥尔格·安德雷', 1856, 1857, '18 October 1856 – 13 May 1857', '1856年10月18日—1857年5月13日'),
        ('R017000', 'Carl Christian Hall', '卡尔·克里斯蒂安·哈尔', 1857, 1859, '13 May 1857 – 2 December 1859', '1857年5月13日—1859年12月2日'),
        ('R017001', 'Carl Edvard Rotwitt', '卡尔·爱德华·罗特维特', 1859, 1860, '2 December 1859 – 8 February 1860 (died in office; Blixen-Finecke acted for 16 days, not listed)', '1859年12月2日—1860年2月8日（卒于任上；布利克森-菲内克代理16日，不列）'),
        ('R017002', 'Carl Christian Hall', '卡尔·克里斯蒂安·哈尔', 1860, 1863, '24 February 1860 – 31 December 1863', '1860年2月24日—1863年12月31日'),
        ('R017003', 'Ditlev Gothard Monrad', '迪特列夫·戈哈德·蒙拉德', 1863, 1864, '31 December 1863 – 11 July 1864', '1863年12月31日—1864年7月11日'),
        ('R017005', 'Christian Albrecht Bluhme', '克里斯蒂安·阿尔布雷克特·布卢默', 1864, 1865, '11 July 1864 – 6 November 1865', '1864年7月11日—1865年11月6日'),
        ('R017006', 'Christian Emil Krag-Juel-Vind-Frijs', '克里斯蒂安·埃米尔·克拉格-尤尔-文德-弗里斯', 1865, 1870, '6 November 1865 – 28 May 1870', '1865年11月6日—1870年5月28日'),
        ('R017007', 'Ludvig Holstein-Holsteinborg', '路德维希·霍尔斯坦-霍尔斯坦堡', 1870, 1874, '28 May 1870 – 14 July 1874', '1870年5月28日—1874年7月14日'),
        ('R017008', 'Christen Andreas Fonnesbech', '克里斯滕·安德烈亚斯·冯纳斯贝克', 1874, 1875, '14 July 1874 – 11 June 1875', '1874年7月14日—1875年6月11日'),
        ('R017009', 'Jacob Brønnum Scavenius Estrup', '雅各布·布吕努姆·斯卡维纽斯·埃斯特鲁普', 1875, 1894, '11 June 1875 – 7 August 1894', '1875年6月11日—1894年8月7日'),
        ('R017010', 'Tage Reedtz-Thott', '塔格·里德茨-托特', 1894, 1897, '7 August 1894 – 23 May 1897', '1894年8月7日—1897年5月23日'),
        ('R017011', 'Hugo Egmont Hørring', '雨果·埃格蒙特·霍林', 1897, 1900, '23 May 1897 – 27 April 1900', '1897年5月23日—1900年4月27日'),
        ('R017012', 'Hannibal Sehested', '汉尼拔·塞赫斯特德', 1900, 1901, '27 April 1900 – 24 July 1901', '1900年4月27日—1901年7月24日'),
        ('R017013', 'Johan Henrik Deuntzer', '约翰·亨里克·东策尔', 1901, 1905, '24 July 1901 – 14 January 1905 (the Change of System)', '1901年7月24日—1905年1月14日（“体制变革”）'),
        ('R017014', 'Jens Christian Christensen', '延斯·克里斯蒂安·克里斯滕森', 1905, 1908, '14 January 1905 – 12 October 1908', '1905年1月14日—1908年10月12日'),
        ('R017016', 'Niels Neergaard', '尼尔斯·内加德', 1908, 1909, '12 October 1908 – 16 August 1909', '1908年10月12日—1909年8月16日'),
        ('R017017', 'Ludvig Holstein-Ledreborg', '路德维希·霍尔斯坦-莱德雷堡', 1909, 1909, '16 August – 28 October 1909', '1909年8月16日—10月28日'),
        ('R017018', 'Carl Theodor Zahle', '卡尔·特奥多尔·扎勒', 1909, 1910, '28 October 1909 – 5 July 1910', '1909年10月28日—1910年7月5日'),
        ('R017019', 'Klaus Berntsen', '克劳斯·贝恩森', 1910, 1913, '5 July 1910 – 21 June 1913', '1910年7月5日—1913年6月21日'),
        ('R017021', 'Carl Theodor Zahle', '卡尔·特奥多尔·扎勒', 1913, 1920, '21 June 1913 – 30 March 1920 (statsminister from 1918); dismissed in the Easter Crisis; Otto Liebe\'s caretaker cabinet (30 March – 5 April 1920) is not listed (under one month)',
         '1913年6月21日—1920年3月30日（1918年起称statsminister）；于复活节危机中被免；奥托·利伯之看守内阁（1920年3月30日—4月5日）未列（不足一月）'),
        ('R017022', 'Michael Pedersen Friis', '米凯尔·彼得森·弗里斯', 1920, 1920, 'caretaker cabinet, 5 April – 5 May 1920', '看守内阁，1920年4月5日—5月5日'),
        ('R017023', 'Niels Neergaard', '尼尔斯·内加德', 1920, 1924, '5 May 1920 – 23 April 1924', '1920年5月5日—1924年4月23日'),
        ('R017024', 'Thorvald Stauning', '托尔瓦尔德·斯陶宁', 1924, 1926, '23 April 1924 – 14 December 1926', '1924年4月23日—1926年12月14日'),
        ('R017025', 'Thomas Madsen-Mygdal', '托马斯·马德森-米格达尔', 1926, 1929, '14 December 1926 – 30 April 1929', '1926年12月14日—1929年4月30日'),
        ('R017026', 'Thorvald Stauning', '托尔瓦尔德·斯陶宁', 1929, 1942, '30 April 1929 – 3 May 1942 (died in office)', '1929年4月30日—1942年5月3日（卒于任上）'),
        ('R017027', 'Vilhelm Buhl', '维尔亥姆·布尔', 1942, 1942, '4 May – 9 November 1942', '1942年5月4日—11月9日'),
        ('R017028', 'Erik Scavenius', '埃里克·斯卡维纽斯', 1942, 1943, '9 November 1942 – 29 August 1943, when the government ceased to function', '1942年11月9日—1943年8月29日，是日政府停止运作'),
        ('R017029', 'Vilhelm Buhl', '维尔亥姆·布尔', 1945, 1945, 'the liberation government, 5 May – 7 November 1945', '解放政府，1945年5月5日—11月7日'),
        ('R017030', 'Knud Kristensen', '克努德·克里斯滕森', 1945, 1947, '7 November 1945 – 13 November 1947', '1945年11月7日—1947年11月13日'),
        ('R017031', 'Hans Hedtoft', '汉斯·赫德托夫特', 1947, 1950, '13 November 1947 – 30 October 1950', '1947年11月13日—1950年10月30日'),
        ('R017033', 'Erik Eriksen', '埃里克·埃里克森', 1950, 1953, '30 October 1950 – 30 September 1953', '1950年10月30日—1953年9月30日'),
        ('R017034', 'Hans Hedtoft', '汉斯·赫德托夫特', 1953, 1955, '30 September 1953 – 29 January 1955 (died in office)', '1953年9月30日—1955年1月29日（卒于任上）'),
        ('R017035', 'H. C. Hansen', 'H·C·汉森', 1955, 1960, '1 February 1955 – 19 February 1960 (died in office)', '1955年2月1日—1960年2月19日（卒于任上）'),
        ('R017036', 'Viggo Kampmann', '维戈·坎普曼', 1960, 1962, '21 February 1960 – 3 September 1962', '1960年2月21日—1962年9月3日'),
        ('R017037', 'Jens Otto Krag', '延斯·奥托·克拉格', 1962, 1968, '3 September 1962 – 2 February 1968', '1962年9月3日—1968年2月2日'),
        ('R017038', 'Hilmar Baunsgaard', '希尔马尔·包恩斯加德', 1968, 1971, '2 February 1968 – 11 October 1971', '1968年2月2日—1971年10月11日'),
        ('R017039', 'Jens Otto Krag', '延斯·奥托·克拉格', 1971, 1972, '11 October 1971 – 5 October 1972', '1971年10月11日—1972年10月5日'),
        ('R017040', 'Anker Jørgensen', '安克尔·约根森', 1972, 1973, '5 October 1972 – 19 December 1973', '1972年10月5日—1973年12月19日'),
        ('R017042', 'Poul Hartling', '保尔·哈特林', 1973, 1975, '19 December 1973 – 13 February 1975', '1973年12月19日—1975年2月13日'),
        ('R017043', 'Anker Jørgensen', '安克尔·约根森', 1975, 1982, '13 February 1975 – 10 September 1982', '1975年2月13日—1982年9月10日'),
        ('R017044', 'Poul Schlüter', '保尔·施吕特尔', 1982, 1993, '10 September 1982 – 25 January 1993', '1982年9月10日—1993年1月25日'),
        ('R017045', 'Poul Nyrup Rasmussen', '保尔·尼鲁普·拉斯穆森', 1993, 2001, '25 January 1993 – 27 November 2001', '1993年1月25日—2001年11月27日'),
        ('R017046', 'Anders Fogh Rasmussen', '安诺斯·弗格·拉斯穆森', 2001, 2009, '27 November 2001 – 5 April 2009', '2001年11月27日—2009年4月5日'),
        ('R017047', 'Lars Løkke Rasmussen', '拉尔斯·勒克·拉斯穆森', 2009, 2011, '5 April 2009 – 3 October 2011', '2009年4月5日—2011年10月3日'),
        ('R017048', 'Helle Thorning-Schmidt', '赫勒·托宁-施密特', 2011, 2015, '3 October 2011 – 28 June 2015', '2011年10月3日—2015年6月28日'),
        ('R017049', 'Lars Løkke Rasmussen', '拉尔斯·勒克·拉斯穆森', 2015, 2019, '28 June 2015 – 27 June 2019', '2015年6月28日—2019年6月27日'),
        ('R017050', 'Mette Frederiksen', '梅特·弗雷德里克森', 2019, '', 'from 27 June 2019; acting after the election of 24 March 2026 until her third cabinet (June 2026)', '2019年6月27日起；2026年3月24日大选后代理，至其第三届内阁（2026年6月）')]:
    R(DEN, rid, en, zh, s, e, PM, HG, x_en=xe, x_zh=xz, src=SP_, lst=LP)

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
PAG, CATH, PROT = 'rel.germanic_paganism', 'rel.catholicism', 'rel.protestantism'
# Kingdom of the Danes
A(DANES, 'government_type', 'gov.mon.absolute', '', 0, 0, T, 'Kings ruling with their kin and the assemblies; joint kingship among brothers and rival lines was common', '诸王与其亲族及议会共治；兄弟共治与诸系相争常见')
A(DANES, 'religion', PAG, 'official', 0, 0, T, 'Norse paganism; Harald Klak\'s baptism (826) and Ansgar\'s church at Hedeby (c. 850) left the kingdom pagan', '诺斯多神教；哈拉尔·克拉克受洗（826年）与安斯加尔于海泽比所建教堂（约850年）未改王国之多神教')
A(DANES, 'language', 'lang.old_norse', 'official', 0, 0, T, 'Old Norse (Old East Norse), written only in runes', '古诺斯语（古东诺斯语），仅以如尼文书写')
A(DANES, 'ethnic_group', 'eth.dane', 'ruling', 0, 0, T, 'Danes', '丹麦人')
A(DANES, 'capital', 'place.itinerant', 'seat', 0, 0, T, 'No fixed seat: the kings moved between their estates', '无固定驻地：诸王巡行于其庄园之间')
A(DANES, 'capital', 'place.hedeby', 'secondary', 808, 0, F, 'Hedeby, where Godfred moved the merchants of Reric (808)', '海泽比，戈德弗雷德迁雷里克商人至此（808年）')
# Hedeby kings
A(HEDEBY, 'government_type', 'gov.mon.absolute', '', 0, 0, T, 'Kings of the House of Olof, with joint rule of brothers (Adam of Bremen)', '奥洛夫家族诸王，兄弟共治（不来梅的亚当）')
A(HEDEBY, 'religion', PAG, 'official', 0, 0, T, 'Norse paganism; Gnupa accepted baptism under compulsion in 934', '诺斯多神教；格努帕于934年被迫受洗')
A(HEDEBY, 'language', 'lang.old_norse', 'official', 0, 0, T, 'Old Norse, in runes (the Sigtrygg stones)', '古诺斯语，以如尼文书写（西格特吕格石）')
A(HEDEBY, 'ethnic_group', 'eth.swede', 'ruling', 0, 0, T, 'A house said to have come from the Swedes (Adam of Bremen; SNL)', '据称来自瑞典人之家族（不来梅的亚当；《挪威大百科》）', cert='disputed', src=W + ';' + SNL_GNUPA)
A(HEDEBY, 'capital', 'place.hedeby', 'seat', 0, 0, T, 'Hedeby', '海泽比')
# Svear
A(SVEAR, 'government_type', 'gov.mon.absolute', '', 0, 0, T, 'A king who decided with the assembly of the people (Vita Ansgarii ch. 26–27)', '与人民议会共同决断之国王（《安斯加尔传》第26—27章）')
A(SVEAR, 'religion', PAG, 'official', 0, 0, T, 'Norse paganism; the assembly allowed Christian worship (c. 852)', '诺斯多神教；议会许可基督教礼拜（约852年）')
A(SVEAR, 'language', 'lang.old_norse', 'official', 0, 0, T, 'Old Norse, in runes', '古诺斯语，以如尼文书写')
A(SVEAR, 'ethnic_group', 'eth.swede', 'ruling', 0, 0, T, 'Svear (Swedes)', '斯维阿人（瑞典人）')
A(SVEAR, 'capital', 'place.birka', 'seat', 0, 0, T, 'Birka, with the king\'s hall at Hovgården on Adelsö', '比尔卡，王之大厅位于阿德尔岛霍夫加登')
# medieval Norway
A(NOR, 'government_type', 'gov.mon.absolute', '', 0, 1397, T, 'Kingship acclaimed at the things, often shared by brothers; the succession law of 1163 and the council (riksråd) from the 13th century', '于庭会受拥立之王权，常由兄弟共享；1163年继承法，13世纪起有参政院')
A(NOR, 'government_type', 'gov.mon.elective', '', 1397, 0, F, 'After Olav IV (1387) the council of the realm elected the kings of the union (1388, 1389, 1442, 1449–1450, 1483, 1524)', '奥拉夫四世（1387年）之后，王国参政院选立联合之诸王（1388、1389、1442、1449—1450、1483、1524年）')
A(NOR, 'religion', PAG, 'official', 0, 995, T, 'Norse paganism, restored by Earl Haakon (970–995)', '诺斯多神教，哈康伯爵（970—995年）复兴之')
A(NOR, 'religion', CATH, 'official', 995, 0, F, 'Christianity, imposed by Olaf I (995) and Olaf II (church law of Moster, 1024); the archbishopric of Nidaros from 1152/53', '基督教，奥拉夫一世（995年）与奥拉夫二世（莫斯特教会法，1024年）推行；1152/53年起设尼达罗斯大主教区')
A(NOR, 'language', 'lang.old_norse', 'official', 0, 0, T, 'Old Norwegian, the written language of the laws and the chancery (with Latin), until Danish replaced it in the 15th century', '古挪威语，法律与文书院之书面语（兼用拉丁语），至15世纪为丹麦语所取代')
A(NOR, 'ethnic_group', 'eth.norse', 'ruling', 0, 1387, T, 'Norwegian kings of the Fairhair, Hardrada and Sverre lines', '金发王、无情者与斯韦雷诸系之挪威国王')
A(NOR, 'ethnic_group', 'eth.dane', 'ruling', 1388, 0, F, 'Union kings from the Danish court (Margaret; the Pomeranian, Bavarian and Oldenburg kings; Charles Knutsson, a Swede, 1449–1450)', '来自丹麦宫廷之联合诸王（玛格丽特；波美拉尼亚、巴伐利亚与奥尔登堡诸王；卡尔·克努特松为瑞典人，1449—1450年）')
A(NOR, 'ethnic_group', 'eth.norwegian', 'predominant', 0, 0, F, 'Norwegians; Sámi in the north and interior', '挪威人；北部与内陆有萨米人')
A(NOR, 'capital', 'place.itinerant', 'seat', 0, 997, F, 'No fixed seat: the kings moved between royal estates (Avaldsnes, Alrekstad)', '无固定驻地：诸王巡行于王家庄园（阿瓦尔兹内斯、阿尔雷克斯塔）')
A(NOR, 'capital', 'place.niaross', 'seat', 997, 1217, F, 'Nidaros (Trondheim), founded by Olaf I (997)', '尼达罗斯（特隆赫姆），奥拉夫一世所建（997年）')
A(NOR, 'capital', 'place.bergen', 'seat', 1217, 1299, F, 'Bergen, the chief residence of Haakon IV and Magnus VI', '卑尔根，哈康四世与马格努斯六世之主要驻地')
A(NOR, 'capital', 'place.oslo', 'seat', 1299, 0, T, 'Oslo, Haakon V\'s seat (Akershus); the union kings mostly resided abroad', '奥斯陆，哈康五世之驻地（阿克斯胡斯）；联合诸王多居于国外')
# Icelandic Commonwealth
A(ICE, 'government_type', 'gov.rep.oligarchic', '', 0, 0, T, 'The Althing of the chieftains (goðar), with the lawspeaker as its only officer and no executive', '诸酋长（戈迪）之阿尔庭，法律宣讲者为唯一职官，无执行机构')
A(ICE, 'religion', PAG, 'official', 0, 1000, T, 'Norse paganism; the goðar held the temples', '诺斯多神教；戈迪掌管神庙')
A(ICE, 'religion', CATH, 'official', 1000, 0, F, 'Christianity, adopted by the Althing (1000); bishoprics of Skálholt (1056) and Hólar (1106)', '基督教，阿尔庭所采纳（1000年）；斯卡尔霍尔特（1056年）与霍拉尔（1106年）主教区')
A(ICE, 'language', 'lang.old_norse', 'official', 0, 0, T, 'Old Icelandic (Old Norse), written from the laws of 1117–1118', '古冰岛语（古诺斯语），自1117—1118年法律起成文')
A(ICE, 'ethnic_group', 'eth.icelander', 'predominant', 0, 0, T, 'Icelanders, descendants of Norse and Gaelic settlers', '冰岛人，诺斯与盖尔移民之后裔')
A(ICE, 'capital', 'place.ingvellir', 'seat', 0, 0, T, 'Þingvellir, where the Althing met every summer; there was no other seat of government', '辛格韦德利，阿尔庭每年夏季集会之地；别无政府驻地')
# Kingdom of Denmark
A(DEN, 'government_type', 'gov.mon.elective', '', 0, 1660, T, 'Kings chosen at the landsting and later by the council of the realm, usually the eldest son; coronation charters from 1282', '国王于地方议会、后由王国参政院选立，通常为长子；1282年起有加冕宪章')
A(DEN, 'government_type', 'gov.mon.absolute', '', 1660, 1848, F, 'Hereditary absolute monarchy from 1660 (the Royal Law, 1665)', '1660年起为世袭专制君主制（《王法》，1665年）')
A(DEN, 'government_type', 'gov.mon.constitutional', '', 1848, 0, F, 'Constitutional monarchy from the March Ministry (22 March 1848) and the June Constitution (1849); parliamentary government from 1901', '自三月内阁（1848年3月22日）与六月宪法（1849年）起为君主立宪制；1901年起议会制政府', src=W + ';' + LEX_PM)
A(DEN, 'religion', PAG, 'official', 0, 965, F, 'Norse paganism until Harald Bluetooth\'s baptism (c. 965)', '诺斯多神教，至蓝牙哈拉尔受洗（约965年）')
A(DEN, 'religion', CATH, 'official', 965, 1536, F, 'Catholic Christianity; the archbishopric of Lund from 1103/04', '天主教；1103/04年起设隆德大主教区')
A(DEN, 'religion', PROT, 'official', 1536, 0, T, 'Lutheran state church from the Reformation (1536); the Evangelical Lutheran Church is the established church under the constitution', '自宗教改革（1536年）起为路德宗国家教会；宪法规定福音路德教会为国教')
A(DEN, 'language', 'lang.latin', 'official', 965, 1397, F, 'Latin, the written language of the church and the chancery; Danish laws were written in Danish from the 13th century', '拉丁语，教会与文书院之书面语；13世纪起丹麦法律以丹麦语书写')
A(DEN, 'language', 'lang.danish', 'official', 1397, 0, T, 'Danish (German was also used in the chancery for the duchies and the army in the 18th century)', '丹麦语（18世纪公国文书与军队亦用德语）')
A(DEN, 'ethnic_group', 'eth.dane', 'ruling', 0, 0, T, 'The Jelling and Estridsen houses; from 1396 houses of German origin (Pomerania, Bavaria, Oldenburg 1448, Glücksburg 1863) ruling as Danish kings', '耶灵与埃斯特里德森王室；1396年起为德意志出身之王室（波美拉尼亚、巴伐利亚、奥尔登堡1448年、格吕克斯堡1863年）以丹麦国王身份统治')
A(DEN, 'ethnic_group', 'eth.dane', 'predominant', 0, 0, F, 'Danes; in Denmark–Norway (1537–1814) Norwegians were a large share of the king\'s subjects', '丹麦人；丹麦—挪威时期（1537—1814年）挪威人在国王臣民中占相当比例')
A(DEN, 'capital', 'place.jelling', 'seat', 0, 980, F, 'Jelling, the seat of Gorm and Harald Bluetooth', '耶灵，戈姆与蓝牙哈拉尔之驻地')
A(DEN, 'capital', 'place.roskilde', 'seat', 980, 1443, F, 'Roskilde, the royal seat from Harald Bluetooth\'s time', '罗斯基勒，蓝牙哈拉尔时起之王居')
A(DEN, 'capital', 'place.copenhagen', 'seat', 1443, 0, T, 'Copenhagen, the royal residence from 1443', '哥本哈根，1443年起之王居')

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
OKN, KD, DN = 'Old Kingdom of Norway', 'Kingdom of Denmark', 'Denmark-Norway'
MEAS = {
    DANES: [M(57.0, 800, 'estimate', W, 'disputed', 0.4, 800, 'estimate', W, 'disputed',
              'Area: estimate, Jutland, the islands and Scania (no Cliopatria polygon before 936; its "Kingdom of Denmark" of 936 measures 57.0 thousand km²). Population: estimate of about 0.3–0.5 million for Viking Age Denmark.',
              '面积：估计，日德兰、诸岛与斯堪尼亚（936年前无Cliopatria多边形；其936年“丹麦王国”为57.0千平方公里）。人口：维京时代丹麦约0.3—0.5百万之估计。'),
            M(57.0, 830, 'estimate', W, 'disputed', 0.4, 830, 'estimate', W, 'disputed',
              'Area: estimate as in the first phase (the kingdom\'s extent in the 9th century is uncertain). Population: estimate of about 0.3–0.5 million.',
              '面积：同前一阶段之估计（9世纪王国疆域不明）。人口：约0.3—0.5百万之估计。')],
    HEDEBY: [M(11.0, 934, 'estimate', W, 'disputed', 0.05, 934, 'estimate', W, 'disputed',
               'Area: estimate, South Jutland around Hedeby and Schleswig (SNL: "parts of Jutland"). Population: estimate, some tens of thousands.',
               '面积：估计，海泽比与石勒苏益格周围之南日德兰（《挪威大百科》：“日德兰部分地区”）。人口：估计，数万人。')],
    SVEAR: [M(27.0, 852, 'estimate', W, 'disputed', 0.1, 852, 'estimate', W, 'disputed',
              'Area: estimate, the lands around Lake Mälaren (Uppland, Södermanland and Västmanland, about 27 thousand km²; no Cliopatria polygon). Population: estimate, about 0.1 million.',
              '面积：估计，梅拉伦湖周围之地（乌普兰、南曼兰与西曼兰，约27千平方公里；无Cliopatria多边形）。人口：估计，约0.1百万。')],
    NOR: [G(282.3, 900, OKN, '875–969', 0.15, 900, 'estimate', 'disputed', *EST(900, '0.15', 'Viking Age Norway', '维京时代挪威')),
          G(294.6, 1020, OKN, '1015–1039', 0.2, 1020, 'estimate', 'disputed', *EST(1020, '0.2', 'about 0.15–0.25 million', '约0.15—0.25百万')),
          G(298.2, 1100, OKN, '1066–1187', 0.25, 1100, 'estimate', 'disputed', *EST(1100, '0.25', 'about 0.2–0.3 million', '约0.2—0.3百万')),
          G(311.0, 1200, OKN, '1188–1271', 0.3, 1200, 'estimate', 'disputed', *EST(1200, '0.3', 'about 0.25–0.35 million', '约0.25—0.35百万')),
          G(491.2, 1314, OKN, '1314–1325', 0.5, 1300, 'estimate', 'disputed', *EST(1300, '0.5', 'Norway about 0.35–0.55 million before the Black Death, with Iceland about 0.05 million', '黑死病前挪威约0.35—0.55百万，另冰岛约0.05百万'),
            'With Iceland and the tributary lands; Norse Greenland (8–26 thousand km²) is not drawn for these years.', '含冰岛与诸纳贡属地；此期格陵兰诺斯人定居区（8—26千平方公里）未绘。'),
          DV(528.3, 1370, 0.5, 1340, 'estimate', 'disputed', 'Area: Cliopatria "Old Kingdom of Norway" 1363–1394, 519.9 thousand km², with "Norse Greenland" 1363–1374, 8.4 thousand km² (528.3).',
             '面积：Cliopatria“旧挪威王国”1363—1394年519.9千平方公里，加“格陵兰诺斯人”1363—1374年8.4千平方公里（528.3）。', *EST(1340, '0.5', 'before the Black Death of 1349; perhaps a third to a half less after it', '1349年黑死病前；其后或减少三分之一至一半')),
          G(519.9, 1400, OKN, '1395–1401', 0.3, 1400, 'estimate', 'disputed', *EST(1400, '0.3', 'after the plagues, about 0.2–0.35 million with Iceland', '诸次瘟疫后，含冰岛约0.2—0.35百万'),
            'The last Norwegian polygon before Cliopatria\'s Kalmar Union composite; Orkney and Shetland were pledged to Scotland in 1468–1469.', 'Cliopatria卡尔马联合复合体前最后之挪威多边形；奥克尼与设得兰于1468—1469年典押予苏格兰。')],
    ICE: [G(112.1, 960, 'Icelandic Commonwealth', '936–1259', 0.04, 960, 'estimate', 'disputed', *EST(960, '0.04', 'at the end of the settlement period', '定居期末')),
          G(112.1, 1100, 'Icelandic Commonwealth', '936–1259', 0.05, 1100, 'estimate', 'disputed', *EST(1100, '0.05', 'from the count of farmers liable to the assembly tax under Bishop Gizurr (c. 1100), about 40–60 thousand', '据吉苏尔主教时期（约1100年）应缴议会税之农户数，约4—6万')),
          G(112.1, 1200, 'Icelandic Commonwealth', '936–1259', 0.06, 1200, 'estimate', 'disputed', *EST(1200, '0.06', 'about 50–70 thousand', '约5—7万')),
          G(112.1, 1250, 'Icelandic Commonwealth', '936–1259', 0.06, 1250, 'estimate', 'disputed', *EST(1250, '0.06', 'about 50–70 thousand', '约5—7万'))],
    DEN: [G(146.4, 1016, KD, '1015–1017', 0.6, 1030, 'estimate', 'disputed', *EST(1030, '0.6', 'Denmark with Scania and Halland, about 0.5–0.7 million', '丹麦含斯堪尼亚与哈兰，约0.5—0.7百万'),
            'Cnut\'s England (P01428) and Norway are counted to those polities.', '克努特之英格兰（P01428）与挪威计入各该政权。'),
          G(82.6, 1100, KD, '1056–1146', 0.8, 1150, 'estimate', 'disputed', *EST(1150, '0.8', 'about 0.7–0.9 million', '约0.7—0.9百万')),
          G(164.3, 1220, KD, '1220–1226', 1.0, 1230, 'estimate', 'disputed', *EST(1230, '1.0', 'about 0.9–1.1 million with Scania (the Danish Census Book of 1231)', '含斯堪尼亚约0.9—1.1百万（1231年《丹麦土地册》）'),
            'With Estonia and the North German conquests before Bornhöved (1227).', '含爱沙尼亚及博恩赫沃德之战（1227年）前所征北德之地。'),
          G(101.4, 1241, KD, '1236–1249', 1.0, 1300, 'estimate', 'disputed', *EST(1300, '1.0', 'about 0.9–1.1 million before the Black Death', '黑死病前约0.9—1.1百万')),
          G(95.8, 1396, KD, '1395–1401', 0.7, 1345, 'estimate', 'disputed', *EST(1345, '0.7', 'before the plague of 1349–1350, about 0.6–0.8 million in the recovered kingdom', '1349—1350年瘟疫前，收复之王国约0.6—0.8百万')),
          G(95.8, 1400, KD, '1395–1401', 0.7, 1500, 'estimate', 'disputed', *EST(1500, '0.7', 'about 0.6–0.8 million with Scania and Gotland', '含斯堪尼亚与哥得兰约0.6—0.8百万'),
            'Denmark\'s own lands; Norway and Sweden, in personal union, are counted to themselves (Cliopatria draws the Kalmar Union as a composite).', '丹麦本土；共主联盟中之挪威与瑞典各自计算（Cliopatria将卡尔马联合绘为复合体）。'),
          DV(95.8, 1530, 0.75, 1530, 'estimate', 'disputed', 'Area: derived, Denmark\'s own lands as in the last Cliopatria "Kingdom of Denmark" polygon (1395–1401, 95.8 thousand km²); its "Denmark-Norway" polygon of 1526 (612.4) includes Norway, a polity until 1537.',
             '面积：推算，丹麦本土，同Cliopatria最后之“丹麦王国”多边形（1395—1401年，95.8千平方公里）；其1526年“丹麦—挪威”多边形（612.4）含1537年前仍为政权之挪威。', *EST(1530, '0.75', 'Denmark with Scania, about 0.7–0.8 million', '丹麦含斯堪尼亚，约0.7—0.8百万')),
          G(634.3, 1627, DN, '1626–1628', 1.3, 1645, 'estimate', 'disputed', *EST(1645, '1.3', 'Denmark about 0.8 million with Scania, Norway about 0.45, Iceland and the Faroes about 0.05', '丹麦含斯堪尼亚约0.8百万，挪威约0.45，冰岛与法罗约0.05'),
            'Norway, Iceland and the Faroes are Danish provinces and dependencies in these years.', '此期挪威、冰岛与法罗为丹麦之行省与属地。'),
          G(535.3, 1715, DN, '1713–1717', 1.5, 1720, 'estimate', 'disputed', *EST(1720, '1.5', 'Denmark about 0.7 million after the loss of Scania, Norway about 0.6, Iceland and the Faroes about 0.05', '失斯堪尼亚后丹麦约0.7百万，挪威约0.6，冰岛与法罗约0.05')),
          DV(628.9, 1790, 1.86, 1801, 'census', 'probable', 'Area: Cliopatria "Denmark-Norway" 1775–1806, 526.4 thousand km², with its "Greenland" 1788–1804, 102.5 thousand km² (628.9).',
             '面积：Cliopatria“丹麦—挪威”1775—1806年526.4千平方公里，加其“格陵兰”1788—1804年102.5千平方公里（628.9）。',
             'Population: censuses of 1801, Denmark 0.93 million, Norway 0.88, Iceland 0.05 (1.86 million; the duchies of Schleswig and Holstein, about 0.6 million, are not counted).',
             '人口：1801年普查，丹麦0.93百万，挪威0.88，冰岛0.05（1.86百万；石勒苏益格与荷尔斯泰因二公国约0.6百万不计）。'),
          DV(284.9, 1840, 1.35, 1840, 'census', 'probable', 'Area: Cliopatria "Denmark-Norway" 1815–1847, 181.5 thousand km² (Denmark, Iceland and the Faroes), with its "Greenland" 1830–1845, 103.4 thousand km² (284.9).',
             '面积：Cliopatria“丹麦—挪威”1815—1847年181.5千平方公里（丹麦、冰岛与法罗），加其“格陵兰”1830—1845年103.4千平方公里（284.9）。',
             'Population: census of 1840, Denmark 1.28 million, with Iceland and the Faroes about 0.07 (1.35 million; the duchies not counted).', '人口：1840年普查，丹麦1.28百万，加冰岛与法罗约0.07（1.35百万；二公国不计）。'),
          DV(285.6, 1860, 1.68, 1860, 'census', 'probable', 'Area: Cliopatria "Denmark-Norway" 1853–1863, 181.5 thousand km², with its "Greenland" 1856–1884, 104.1 thousand km² (285.6).',
             '面积：Cliopatria“丹麦—挪威”1853—1863年181.5千平方公里，加其“格陵兰”1856—1884年104.1千平方公里（285.6）。',
             'Population: census of 1860, Denmark 1.61 million, with Iceland and the Faroes about 0.07 (1.68 million; Schleswig and Holstein not counted).', '人口：1860年普查，丹麦1.61百万，加冰岛与法罗约0.07（1.68百万；石勒苏益格与荷尔斯泰因不计）。'),
          DV(266.0, 1900, 2.54, 1901, 'census', 'probable', 'Area: Cliopatria "Denmark-Norway" 1864–1921, 160.3 thousand km², with its "Greenland" 1895–1907, 105.7 thousand km² (266.0).',
             '面积：Cliopatria“丹麦—挪威”1864—1921年160.3千平方公里，加其“格陵兰”1895—1907年105.7千平方公里（266.0）。',
             'Population: census of 1901, Denmark 2.45 million, with Iceland and the Faroes about 0.09 (2.54 million).', '人口：1901年普查，丹麦2.45百万，加冰岛与法罗约0.09（2.54百万）。'),
          DV(2273.2, 1936, 3.89, 1943, 'derived', 'probable', 'Area: Cliopatria "Denmark-Norway" 1936–1939, 53.1 thousand km², with its "Greenland" 1936–1939, 2,219.8 thousand km² (the whole island after the 1933 judgment on East Greenland; 2,273 in all, as Cliopatria\'s "Denmark" from 1946).',
             '面积：Cliopatria“丹麦—挪威”1936—1939年53.1千平方公里，加其“格陵兰”1936—1939年2,219.8千平方公里（1933年东格陵兰判决后之全岛；合计2,273，同Cliopatria 1946年起之“丹麦”）。',
             'Population: derived, census of 1940, 3.84 million (EHRI: 3.85 million before the war), with the Faroes and Greenland about 0.05 (3.89 million at the phase end).', '人口：推算，1940年普查3.84百万（EHRI：战前3.85百万），加法罗与格陵兰约0.05（阶段末3.89百万）。'),
          G(2273.2, 1960, 'Denmark', '1946–2023', 5.1, 1972, 'published', 'probable', 'Population: official figures, Denmark about 4.99 million in 1972, with the Faroes and Greenland about 0.09 (5.1 million).',
            '人口：官方数据，1972年丹麦约4.99百万，加法罗与格陵兰约0.09（5.1百万）。'),
          G(2273.2, 2024, 'Denmark', '2024', 6.1, 2026, 'published', 'probable', 'Population: official figures for 2026, Denmark about 6.0 million, with the Faroes and Greenland about 0.11 (6.1 million).',
            '人口：2026年官方数据，丹麦约6.0百万，加法罗与格陵兰约0.11（6.1百万）。')]}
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

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    # Kingdom of the Danes, Hedeby, Svear
    ('Godfred\'s war with Charlemagne', '戈德弗雷德与查理曼之战', 'evt.war', 804, 811, [(DANES, 'party', ''), (FRA, 'party', '')],
     'Godfred destroyed the Obotrite emporium of Reric (808), raided Frisia with 200 ships (810) and was murdered as Charlemagne gathered his army; his nephew Hemming made peace on the Eider (811).',
     '戈德弗雷德摧毁奥博德里特人之商埠雷里克（808年），以200艘船劫掠弗里斯兰（810年），于查理曼集结大军时遇刺；其侄海明于艾德河媾和（811年）。', dict(source=W + ';' + DH_LIN)),
    ('Baptism of Harald Klak', '哈拉尔·克拉克受洗', 'evt.conversion', 826, 826, [(DANES, 'party', ''), (FRA, 'party', '')],
     'The Danish king Harald Klak was baptised at Ingelheim with Louis the Pious as godfather (826); Ansgar went with him to Denmark, but Harald was expelled the next year.',
     '丹麦王哈拉尔·克拉克于英格尔海姆受洗，虔诚者路易为教父（826年）；安斯加尔随之赴丹麦，然哈拉尔翌年被逐。', {}),
    ('Ansgar\'s mission to Birka', '安斯加尔之比尔卡传教', 'evt.conversion', 829, 830, [(SVEAR, 'party', 'start')],
     'At King Björn\'s request Louis the Pious sent Ansgar to the Svear; he preached at Birka for half a year and the prefect Herigar built the first church (Vita Ansgarii).',
     '应比约恩王之请，虔诚者路易遣安斯加尔至斯维阿人处；其于比尔卡传教半年，长官赫里加尔建首座教堂（《安斯加尔传》）。', dict(source=W + ';' + FORDHAM_VA)),
    ('Olof\'s expedition to Courland', '奥洛夫之库尔兰远征', 'evt.invasion', 854, 854, [(SVEAR, 'party', 'end')],
     'King Olof led the Svear against the Curonians, burned Seeburg (Grobiņa) and besieged Apuole until it paid tribute (Vita Ansgarii ch. 30; c. 853–854), the last act of the Birka kings in the record.',
     '奥洛夫王率斯维阿人征讨库尔兰人，焚毁塞堡（格罗比尼亚），围阿普奥莱至其纳贡（《安斯加尔传》第30章；约853—854年），为记载中比尔卡诸王最后之举。', dict(source=W + ';' + FORDHAM_VA, start_precision='circa', end_precision='circa')),
    ('Henry I\'s campaign against the Danes', '亨利一世征讨丹麦人', 'evt.invasion', 934, 934, [(HRE, 'party', ''), (HEDEBY, 'party', '')],
     'The German king Henry I defeated the Danes and forced their king "Chnuba" (Gnupa) to pay tribute and accept baptism (Widukind of Corvey).',
     '德意志王亨利一世击败丹麦人，迫其王“克努巴”（格努帕）纳贡受洗（科尔维的维杜金德）。', dict(source=W + ';' + SNL_GNUPA)),
    # Norway
    ('Battle of Hafrsfjord', '哈夫斯峡湾之战', 'evt.battle', 872, 872, [(NOR, 'party', 'start')],
     'Harald Fairhair defeated the petty kings of the west coast at Hafrsfjord near Stavanger; 872 is the traditional date, modern work prefers the 880s or later (SNL).',
     '金发王哈拉尔于斯塔万格附近哈夫斯峡湾击败西海岸诸小王；872年为传统年份，现代研究多主张880年代或更晚（《挪威大百科》）。', dict(source=W + ';' + SNL_872, certainty='disputed', start_precision='circa', end_precision='circa')),
    ('Battle of Stiklestad', '斯蒂克莱斯塔德之战', 'evt.battle', 1030, 1030, [(NOR, 'party', '')],
     'Olaf II, returning from exile to retake Norway from Cnut, fell against a peasant army at Stiklestad (29 July 1030); his cult as Saint Olaf began within a year.',
     '流亡归来欲自克努特手中夺回挪威之奥拉夫二世，于斯蒂克莱斯塔德战死于农民军（1030年7月29日）；一年内即兴起圣奥拉夫崇拜。', {}),
    ('Norwegian civil wars', '挪威内战', 'evt.civil_war', 1130, 1240, [(NOR, 'party', 'phase')],
     'From the death of Sigurd the Crusader (1130) rival kings, pretenders and parties (Birkebeiner, Bagler, Ribbungs) fought for the crown until Haakon IV defeated Duke Skule Bårdsson (1240).',
     '自十字军西居尔去世（1130年）起，诸王、觊觎者与党派（桦腿党、主教党、里本党）争夺王位，至哈康四世击败斯库莱·巴尔德松公爵（1240年）止。', {}),
    ('Treaty of Perth', '珀斯条约', 'evt.treaty', 1266, 1266, [(NOR, 'party', ''), ('P00341', 'party', '')],
     'After the failed expedition of 1263 (Largs), Magnus VI ceded the Hebrides and the Isle of Man to Scotland for a payment, keeping Orkney and Shetland.',
     '1263年远征（拉格斯）失败后，马格努斯六世以金钱为偿将赫布里底群岛与马恩岛割让苏格兰，保留奥克尼与设得兰。', {}),
    ('Black Death in Norway', '挪威黑死病', 'evt.epidemic', 1349, 1350, [(NOR, 'party', '')],
     'The plague reached Bergen in 1349 and killed perhaps a third to a half of the population; later epidemics kept it low for over a century.',
     '瘟疫于1349年传至卑尔根，或致三分之一至一半人口死亡；其后诸疫使人口一个多世纪处于低位。', {}),
    ('Old Covenant', '旧约', 'evt.treaty', 1262, 1264, [(ICE, 'party', 'end'), (NOR, 'party', '')],
     'The Icelandic chieftains and districts swore allegiance and tribute to the king of Norway in return for peace, shipping and their own law (1262, the last districts 1264).',
     '冰岛诸酋长与诸区宣誓效忠并向挪威国王纳贡，以换取和平、航运与保有本地法律（1262年，最后诸区1264年）。', dict(source=W + ';' + NSTN_IMSEN)),
    ('Establishment of the Althing', '阿尔庭之成立', 'evt.constitution', 930, 930, [(ICE, 'party', 'start')],
     'The general assembly of the Icelanders was established at Þingvellir under the laws Úlfljótr brought from Norway (Íslendingabók).',
     '冰岛人之全体议会依乌尔夫柳特尔自挪威带来之法律于辛格韦德利成立（《冰岛人之书》）。', dict(source=W + ';' + ISLB)),
    ('Christianisation of Iceland', '冰岛基督教化', 'evt.conversion', 1000, 1000, [(ICE, 'party', 'phase')],
     'Under pressure from Olaf Tryggvason, the Althing accepted the lawspeaker Þorgeir\'s ruling that all Icelanders be baptised, with private pagan worship tolerated for a time.',
     '在奥拉夫·特里格维松之压力下，阿尔庭接受法律宣讲者托尔盖尔之裁决，所有冰岛人受洗，私下之多神崇拜暂获容忍。', dict(source=W + ';' + ISLB)),
    ('Writing of the Icelandic laws', '冰岛法律之成文', 'evt.constitution', 1117, 1118, [(ICE, 'party', 'phase')],
     'The Althing decided (1117) that the laws be written down in the winter at Hafliði Másson\'s farm; the code (Hafliðaskrá) was read at the Althing of 1118, the root of Grágás (Íslendingabók).',
     '阿尔庭决定（1117年）于冬季在哈夫利济·马松农庄将法律成文；该法典（《哈夫利济书》）于1118年阿尔庭宣读，为《灰鹅法》之本（《冰岛人之书》）。', dict(source=W + ';' + ISLB)),
    ('Age of the Sturlungs', '斯图鲁松时代', 'evt.civil_war', 1220, 1262, [(ICE, 'party', 'phase'), (NOR, 'affected', '')],
     'Feuds among the great families (Sturlungar, Haukdælir, Ásbirningar, Oddaverjar), with Haakon IV\'s agents, from Snorri Sturluson\'s pledge to the king (1220) to the Old Covenant (1262).',
     '诸大家族（斯图鲁松、豪克山谷、阿斯比尔宁、奥迪）相争，哈康四世之代理人介入，自斯诺里·斯图鲁松向国王效忠（1220年）至旧约（1262年）。', {}),
    ('Peace of Frederiksborg', '腓特烈堡和约', 'evt.treaty', 1720, 1720, [(DEN, 'party', 'phase'), (SWE, 'party', '')],
     'Denmark–Norway and Sweden made peace (3 July 1720), ending Denmark\'s part in the Great Northern War; Sweden gave up its exemption from the Sound Dues and Denmark kept the ducal part of Schleswig.',
     '丹麦—挪威与瑞典媾和（1720年7月3日），结束丹麦参与之大北方战争；瑞典放弃松德海峡税豁免，丹麦保有石勒苏益格之公爵领地。', {}),
    ('Kalmar Union', '卡尔马联合', 'evt.treaty', 1397, 1397, [(DEN, 'party', 'phase'), (NOR, 'party', 'phase'), (SWE, 'party', '')],
     'Eric of Pomerania was crowned king of Denmark, Norway and Sweden at Kalmar (17 June 1397) under Margaret\'s rule; each kingdom kept its own council and law (union U0029).',
     '波美拉尼亚的埃里克于卡尔马加冕为丹麦、挪威与瑞典国王（1397年6月17日），玛格丽特掌政；各国保有本国参政院与法律（联合U0029）。', {}),
    ('Norway made a Danish province', '挪威成为丹麦行省', 'evt.annexation', 1536, 1537, [(DEN, 'party', ''), (NOR, 'party', 'end')],
     'Christian III\'s accession charter (1536) declared that Norway should cease to be a kingdom and be a part of Denmark; the Norwegian council ended when Archbishop Olav Engelbrektsson fled (1 April 1537).',
     '克里斯蒂安三世之即位宪章（1536年）宣布挪威不再为王国而为丹麦之一部；奥拉夫·恩格尔布雷克松大主教出逃（1537年4月1日）后挪威参政院终结。', dict(source=W + ';' + SNL_NOR)),
    # Denmark
    ('Conversion of Harald Bluetooth', '蓝牙哈拉尔改宗', 'evt.conversion', 965, 965, [(DEN, 'party', '')],
     'Harald Bluetooth was baptised (c. 965) and, by the great Jelling stone, "made the Danes Christian".', '蓝牙哈拉尔受洗（约965年），据耶灵大石，“使丹麦人皈依基督”。', dict(start_precision='circa', end_precision='circa')),
    ('Danish conquest of England', '丹麦征服英格兰', 'evt.invasion', 1013, 1016, [(DEN, 'party', ''), ('P00235', 'party', ''), (ENG_AD, 'party', 'start')],
     'Sweyn Forkbeard conquered England (1013); after his death Cnut won the kingdom from Edmund Ironside (1016), founding the Anglo-Danish kingdom.',
     '叉须王斯韦因征服英格兰（1013年）；其死后克努特自刚勇者埃德蒙手中夺得王国（1016年），建立盎格鲁—丹麦王国。', {}),
    ('Battle of Grathe Heath', '格拉特荒原之战', 'evt.battle', 1157, 1157, [(DEN, 'party', 'phase')],
     'Valdemar I defeated and killed Sweyn III (23 October 1157), ending the civil wars and the joint kingship.', '瓦尔德马一世击败并杀死斯韦因三世（1157年10月23日），结束内战与共治。', {}),
    ('Battle of Lindanise', '林达尼塞之战', 'evt.battle', 1219, 1219, [(DEN, 'party', '')],
     'Valdemar II\'s crusading army defeated the Estonians at Lindanise (Tallinn, 15 June 1219), founding Danish Estonia (to 1346); the legend of the Dannebrog falling from the sky is set here.',
     '瓦尔德马二世之十字军于林达尼塞（塔林，1219年6月15日）击败爱沙尼亚人，建立丹属爱沙尼亚（至1346年）；丹麦国旗自天而降之传说即置于此战。', {}),
    ('Battle of Bornhöved (1227)', '博恩赫沃德之战（1227年）', 'evt.battle', 1227, 1227, [(DEN, 'party', '')],
     'A North German coalition defeated Valdemar II (22 July 1227), ending Danish rule south of the Eider except Rügen.', '北德联军击败瓦尔德马二世（1227年7月22日），终结丹麦于艾德河以南（吕根除外）之统治。', {}),
    ('Jutland Code', '日德兰法典', 'evt.constitution', 1241, 1241, [(DEN, 'party', 'phase')],
     'Valdemar II promulgated the Jutland Code at Vordingborg (March 1241), the law of Jutland and Funen until Christian V\'s Danish Law (1683).',
     '瓦尔德马二世于沃尔丁堡颁布日德兰法典（1241年3月），为日德兰与菲英之法律，至克里斯蒂安五世《丹麦法》（1683年）止。', {}),
    ('Restoration of Valdemar IV', '瓦尔德马四世复国', 'evt.restoration', 1340, 1340, [(DEN, 'party', 'start')],
     'After Niels Ebbesen killed Count Gerhard III (1 April 1340), the Holstein counts agreed to make Christopher II\'s son Valdemar king of Denmark (Aarhus University).',
     '尼尔斯·埃布森杀死格哈德三世伯爵（1340年4月1日）后，荷尔斯泰因诸伯爵同意立克里斯托弗二世之子瓦尔德马为丹麦国王（奥胡斯大学）。', dict(source=W + ';' + AU_MORT)),
    ('Treaty of Stralsund (1370)', '施特拉尔松德条约（1370年）', 'evt.treaty', 1370, 1370, [(DEN, 'party', '')],
     'Defeated by the Hanseatic towns, Valdemar IV granted them trading rights and the Scanian fortresses for fifteen years.', '为汉萨诸城所败，瓦尔德马四世予其贸易特权并将斯堪尼亚诸要塞交其掌管十五年。', {}),
    ('Stockholm Bloodbath', '斯德哥尔摩惨案', 'evt.mass_atrocity', 1520, 1520, [(DEN, 'party', ''), (SWE, 'party', '')],
     'After his coronation in Stockholm, Christian II had about 80–100 Swedish nobles and clergy executed (8–9 November 1520), provoking Gustav Vasa\'s rising.',
     '克里斯蒂安二世于斯德哥尔摩加冕后处决约80—100名瑞典贵族与教士（1520年11月8—9日），激起古斯塔夫·瓦萨之起义。', {}),
    ('Deposition of Christian II', '克里斯蒂安二世被废', 'evt.revolt', 1523, 1523, [(DEN, 'party', 'phase')],
     'The Jutland nobles and bishops renounced Christian II and offered the crown to his uncle Frederick of Holstein; Christian fled to the Netherlands (April 1523).',
     '日德兰贵族与主教弃克里斯蒂安二世而奉其叔荷尔斯泰因的弗雷德里克为王；克里斯蒂安逃往尼德兰（1523年4月）。', {}),
    ('Count\'s Feud', '伯爵之争', 'evt.civil_war', 1534, 1536, [(DEN, 'party', '')],
     'A civil war in which Count Christopher of Oldenburg, with Lübeck, fought for the deposed Christian II against Christian III, ending with the surrender of Copenhagen (July 1536) and the Reformation.',
     '奥尔登堡伯爵克里斯托弗联合吕贝克为被废之克里斯蒂安二世对抗克里斯蒂安三世之内战，以哥本哈根投降（1536年7月）与宗教改革告终。', {}),
    ('Danish Reformation', '丹麦宗教改革', 'evt.religious', 1536, 1537, [(DEN, 'party', 'phase')],
     'Christian III arrested the Catholic bishops (August 1536), confiscated church lands and introduced the Lutheran Church Ordinance (1537).', '克里斯蒂安三世逮捕天主教诸主教（1536年8月），没收教会土地，颁行路德宗教会条例（1537年）。', {}),
    ('Treaty of Roskilde', '罗斯基勒条约', 'evt.treaty', 1658, 1658, [(DEN, 'party', ''), (SWE, 'party', '')],
     'After Charles X Gustav crossed the frozen Belts, Denmark ceded Scania, Halland, Blekinge, Bornholm and Trøndelag to Sweden (26 February 1658); Bornholm and Trøndelag returned in 1660.',
     '卡尔十世古斯塔夫渡过冰封之贝尔特海峡后，丹麦将斯堪尼亚、哈兰、布莱金厄、博恩霍尔姆与特伦德拉格割让瑞典（1658年2月26日）；博恩霍尔姆与特伦德拉格于1660年归还。', {}),
    ('Introduction of absolutism in Denmark', '丹麦实行专制', 'evt.reform', 1660, 1660, [(DEN, 'party', 'phase')],
     'The estates made the crown hereditary and Frederick III absolute ruler (October 1660); the Royal Law (1665) fixed the absolute monarchy.', '诸等级使王位世袭并奉弗雷德里克三世为专制君主（1660年10月）；《王法》（1665年）确立专制君主制。', {}),
    ('Treaty of Kiel', '基尔条约', 'evt.treaty', 1814, 1814, [(DEN, 'party', 'phase'), (SWE, 'party', '')],
     'Frederick VI ceded Norway to the king of Sweden (14 January 1814), keeping Iceland, the Faroes and Greenland, and received Swedish Pomerania (exchanged for Lauenburg in 1815).',
     '弗雷德里克六世将挪威割让瑞典国王（1814年1月14日），保留冰岛、法罗与格陵兰，并获瑞属波美拉尼亚（1815年换为劳恩堡）。', {}),
    ('Constitution of Denmark (1849)', '丹麦宪法（1849年）', 'evt.constitution', 1849, 1849, [(DEN, 'party', '')],
     'The June Constitution (5 June 1849), drafted by the Constituent Assembly after the end of absolutism (March 1848), created a bicameral Rigsdag and civil liberties.', '六月宪法（1849年6月5日）由专制终结（1848年3月）后之制宪会议起草，设两院制议会与公民自由。', dict(source=W + ';' + LEX_PM)),
    ('First Schleswig War', '第一次石勒苏益格战争', 'evt.war', 1848, 1851, [(DEN, 'party', '')],
     'The Schleswig-Holstein rising backed by Prussia and the German Confederation against Denmark (1848–1851), ended by the London Protocol (1852) restoring the status quo.', '普鲁士与德意志邦联支持之石勒苏益格—荷尔斯泰因起义对抗丹麦（1848—1851年），以恢复原状之伦敦议定书（1852年）告终。', {}),
    ('Second Schleswig War', '第二次石勒苏益格战争', 'evt.war', 1864, 1864, [(DEN, 'party', 'phase'), ('P00780', 'party', '')],
     'Prussia and Austria defeated Denmark (Dybbøl, 18 April 1864); by the Treaty of Vienna Denmark gave up Schleswig, Holstein and Lauenburg.', '普鲁士与奥地利击败丹麦（迪伯尔，1864年4月18日）；依维也纳条约丹麦放弃石勒苏益格、荷尔斯泰因与劳恩堡。', {}),
    ('Change of System (Denmark)', '丹麦“体制变革”', 'evt.reform', 1901, 1901, [(DEN, 'party', 'phase')],
     'Christian IX appointed the Venstre government of Deuntzer (24 July 1901), accepting that governments answer to the Folketing majority.', '克里斯蒂安九世任命东策尔之左翼党政府（1901年7月24日），承认政府对下院多数负责。', {}),
    ('Reunification of North Schleswig', '北石勒苏益格重新统一', 'evt.annexation', 1920, 1920, [(DEN, 'party', '')],
     'After the plebiscites under the Treaty of Versailles, North Schleswig voted for Denmark and was reunited with it (15 June 1920).', '依凡尔赛条约举行公投后，北石勒苏益格投票归属丹麦并与之重新统一（1920年6月15日）。', {}),
    ('German invasion of Denmark (1940)', '德国入侵丹麦（1940年）', 'evt.invasion', 1940, 1940, [(DEN, 'party', ''), (GRE, 'party', '')],
     'German troops crossed the border on 9 April 1940 and the government capitulated within hours, staying in office under the "policy of cooperation" (National Museum of Denmark).',
     '德军于1940年4月9日越境，政府数小时内投降，并在“合作政策”下继续任职（丹麦国家博物馆）。', dict(source=W + ';' + NATMUS_OCC)),
    ('August 1943 crisis in Denmark', '丹麦1943年8月危机', 'evt.revolt', 1943, 1943, [(DEN, 'party', 'end'), (GRE, 'party', '')],
     'Strikes and riots (the August Uprising) led Germany to demand the death penalty for sabotage; the government refused and ceased to function on 29 August 1943, the Germans declared martial law and disarmed the army (Operation Safari).',
     '罢工与骚乱（八月起义）使德国要求对破坏行为处以死刑；政府拒绝并于1943年8月29日停止运作，德国宣布戒严并解除丹麦军队武装（萨法里行动）。', dict(source=W + ';' + NATMUS_OCC + ';' + EHRI_DK)),
    ('Liberation of Denmark', '丹麦解放', 'evt.restoration', 1945, 1945, [(DEN, 'party', 'start')],
     'The German forces in Denmark surrendered (4–5 May 1945) and Buhl\'s liberation government took office (Bornholm was occupied by Soviet troops until April 1946).', '驻丹麦德军投降（1945年5月4—5日），布尔之解放政府就职（博恩霍尔姆为苏军占领至1946年4月）。', dict(source=W + ';' + EHRI_DK)),
    ('Constitution of Denmark (1953)', '丹麦宪法（1953年）', 'evt.constitution', 1953, 1953, [(DEN, 'party', '')],
     'The Constitutional Act of 5 June 1953 abolished the Landsting, allowed female succession and made Greenland an integral part of the realm.', '1953年6月5日宪法废除上院，许可女性继承，并使格陵兰成为王国之组成部分。', {}),
    ('Danish accession to the European Communities', '丹麦加入欧洲共同体', 'evt.treaty', 1973, 1973, [(DEN, 'party', 'phase')],
     'Denmark joined the European Communities on 1 January 1973 after the referendum of October 1972 (63 per cent in favour); Greenland left in 1985.', '丹麦于1972年10月公投（63%赞成）后于1973年1月1日加入欧洲共同体；格陵兰于1985年退出。', {})]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
d.link_event('E03834', DEN, 'party', '', source=W)          # Great Northern War: Denmark–Norway 1700 and 1709–1720 (S223 event, linked, not duplicated)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
d.add_exclusion(name_en='Jämtland peasant republic (Jamtamót)', name_zh='耶姆特兰农民共和国（耶姆特集会）', start=947, end=1178, start_precision='circa', end_precision='exact',
                outcome='i4', related_polity_id=NOR, region_id=NE, source='enwiki;' + LHW_JAM + ';' + NSTN_IMSEN,
                reason_en='Tested (S227 C017; R2 a, D3 a): the Jamtamót on Frösön was Jämtland\'s assembly and the Frösö runestone (c. 1040s–1070s) records its conversion '
                          'under Austmaðr, but no contemporary record shows the assembly making law for the land and acting for it outside before Sverre\'s conquest (1178): '
                          'its "own law, currency and parliament" and its dealings with the Norwegian and Swedish kings are known from sagas and later tradition. Historians '
                          'describe a self-governing peasant community without any real state administration (lokalhistoriewiki.no); it was forced to accept the Norwegian '
                          'king c. 1170–1178 and belonged to the archdiocese of Uppsala (Imsen). Cliopatria draws "Jaemtland" 947–1187 (not crosswalked)',
                reason_zh='经检验（S227 C017；R2 a，D3 a）：弗勒瑟岛之耶姆特集会为耶姆特兰之议会，弗勒瑟如尼石（约1040—1070年代）记其于奥斯特马兹治下改宗，然无同时代记载显示该议会于斯韦雷征服（1178年）'
                          '前为全境立法并代表全境对外：其“自有法律、货币与议会”及与挪威、瑞典诸王之往来皆见于萨迦与后世传说。史家称之为无实际国家行政之自治农民共同体（lokalhistoriewiki.no）；'
                          '约1170—1178年被迫接受挪威国王，属乌普萨拉大主教区（伊姆森）。Cliopatria绘“耶姆特兰”947—1187年（未建对照）')
d.add_exclusion(name_en='Norse Greenland (the Eastern and Western Settlements and the assembly at Garðar)', name_zh='格陵兰诺斯人（东部与西部定居点及加尔达集会）', start=985, end=1261,
                start_precision='circa', end_precision='exact', outcome='i4', related_polity_id=NOR, region_id=NE, source='enwiki;' + NATMUS_GRL,
                reason_en='Tested (S227 C019; R2 a, D3 a): settled from Iceland under Erik the Red (c. 985), with a bishop at Garðar from 1126 and probable assembly sites at '
                          'Brattahlíð and Garðar; the Greenlanders submitted to the Norwegian crown in 1261. No laws, chronicles or annals of Norse Greenland survive and its '
                          'lawspeakers and chieftains are known only from the sagas; elite farmers organised the trade (National Museum of Denmark). Adam of Bremen (c. 1075) '
                          'and the bishops\' records name the land, not an assembly governing it, so the R2 test (an assembly making law for the land and acting for it) cannot '
                          'be shown from contemporary records. Under D3 b it is added for c. 985–1261 (tier B). Its land under the Norwegian crown is in administrations.csv; '
                          'Cliopatria\'s "Norse Greenland" (1072–1384) is not crosswalked (S228)',
                reason_zh='经检验（S227 C019；R2 a，D3 a）：红发埃里克率冰岛人移居（约985年），1126年起加尔达设主教，布拉塔赫利兹与加尔达或为集会地；格陵兰人于1261年臣服挪威王室。'
                          '格陵兰诺斯人无法律、编年或年代记传世，其法律宣讲者与酋长仅见于萨迦；精英农户组织贸易（丹麦国家博物馆）。不来梅的亚当（约1075年）与诸主教记录仅记其地，未记治理之议会，'
                          '故无法以同时代记载证明R2之检验（为全境立法并代表全境之议会）。若取D3 b，则以约985—1261年（等级B）增列。其归挪威王室之地记入administrations.csv；'
                          'Cliopatria之“格陵兰诺斯人”（1072—1384年）未建对照（S228）')

# ------------------------------------------------------------------ 8. administrations (W10)
for kw in [
        dict(name_en='Iceland under the Norwegian crown (1262–1537)', name_zh='挪威王室治下之冰岛（1262—1537年）', type='colony', start=1262, end=1537, admin_polity_ids=NOR,
             native_polity_id=ICE, present_day_codes='ISL', wikidata='',
             note_en='A tributary land of the Norwegian king from the Old Covenant (1262–1264), with its own law (Járnsíða 1271, Jónsbók 1281) and royal officials; with Norway in the Kalmar Union from 1397; passed to Denmark with Norway (1537).',
             note_zh='自旧约（1262—1264年）起为挪威国王之纳贡属地，有其本地法律（《铁侧书》1271年、《约恩书》1281年）与王室官员；1397年起随挪威入卡尔马联合；1537年随挪威归丹麦。'),
        dict(name_en='Iceland under the Danish crown (1537–1918)', name_zh='丹麦王室治下之冰岛（1537—1918年）', type='colony', start=1537, end=1918, admin_polity_ids=DEN,
             native_polity_id=ICE, present_day_codes='ISL', wikidata='',
             note_en='A Danish dependency after Norway\'s incorporation (1537), kept by Denmark at Kiel (1814), with home rule from 1904 (X0875), until the Kingdom of Iceland (P01080) in personal union (1 December 1918).',
             note_zh='挪威并入（1537年）后为丹麦属地，基尔条约（1814年）后仍归丹麦，1904年起自治（X0875），至1918年12月1日共主联盟下之冰岛王国（P01080）止。'),
        dict(name_en='Norway under Denmark (1537–1814)', name_zh='丹麦治下之挪威（1537—1814年）', type='colony', start=1537, end=1814, admin_polity_ids=DEN,
             native_polity_id=NOR, present_day_codes='NOR', wikidata='Q62651',
             note_en='Norway as a province of Denmark–Norway, governed from Copenhagen through a statholder (X0871), until the Treaty of Kiel and the Kingdom of Norway of 1814 (P00947).',
             note_zh='挪威为丹麦—挪威之行省，由哥本哈根经总督治理（X0871），至基尔条约与1814年挪威王国（P00947）止。'),
        dict(name_en='Faroe Islands under the Norwegian crown (1035–1537)', name_zh='挪威王室治下之法罗群岛（1035—1537年）', type='colony', start=1035, end=1537, admin_polity_ids=NOR,
             present_day_codes='DNK', wikidata='', start_precision='circa',
             note_en='Tributary to the Norwegian king from c. 1035 (X0869 for the chieftains before), with the Løgting; passed to Denmark with Norway.', note_zh='约1035年起向挪威国王纳贡（此前之首领见X0869），设洛格庭；随挪威归丹麦。'),
        dict(name_en='Faroe Islands under the Danish crown (1537–)', name_zh='丹麦王室治下之法罗群岛（1537年起）', type='colony', start=1537, end='', admin_polity_ids=DEN,
             present_day_codes='DNK', wikidata='Q4628',
             note_en='A Danish dependency (a county 1816–1948), self-governing within the realm from 1948 (X0877).', note_zh='丹麦属地（1816—1948年为郡），1948年起于王国内自治（X0877）。'),
        dict(name_en='Norse Greenland under the Norwegian crown (1261–c. 1410)', name_zh='挪威王室治下之格陵兰诺斯人定居区（1261—约1410年）', type='colony', start=1261, end=1410, admin_polity_ids=NOR,
             present_day_codes='DNK', wikidata='Q582948', end_precision='circa', source_extra=NATMUS_GRL,
             note_en='The Eastern and Western Settlements under the Norwegian crown and its trade monopoly from 1261 (National Museum of Denmark); the last written record of the Norse is a wedding at Hvalsey (1408).',
             note_zh='1261年起东部与西部定居点归挪威王室及其贸易专营（丹麦国家博物馆）；诺斯人最后之文字记录为赫瓦尔塞教堂之婚礼（1408年）。'),
        dict(name_en='Greenland under Denmark–Norway and Denmark (1721–)', name_zh='丹麦—挪威与丹麦治下之格陵兰（1721年起）', type='colony', start=1721, end='', admin_polity_ids=DEN,
             present_day_codes='DNK', wikidata='Q223',
             note_en='From Hans Egede\'s mission (1721) a Danish–Norwegian colony, kept by Denmark at Kiel (1814); integrated into the realm (1953), home rule (1979) and self-government (2009) (X0871, X0877).',
             note_zh='自汉斯·埃格德传教（1721年）起为丹麦—挪威殖民地，基尔条约（1814年）后仍归丹麦；1953年并入王国，1979年自治，2009年自治政府（X0871、X0877）。'),
        dict(name_en='German-occupied Denmark (1943–1945)', name_zh='德国占领之丹麦（1943—1945年）', type='military_occupation', start=1943, end=1945, admin_polity_ids=GRE,
             native_polity_id=DEN, present_day_codes='DNK', wikidata='', source_extra=NATMUS_OCC,
             note_en='German martial law and the Reich plenipotentiary Werner Best from 29 August 1943, with the Danish permanent secretaries running the administration, until the surrender of 4–5 May 1945 (S227 R4 a).',
             note_zh='1943年8月29日起德国戒严，帝国全权代表维尔纳·贝斯特掌权，丹麦各部常务次官维持行政，至1945年5月4—5日投降止（S227 R4 a）。')]:
    extra = kw.pop('source_extra', '')
    if not kw.get('wikidata'):
        kw.pop('wikidata')
    d.add_administration(certainty='probable', source=W + (';' + extra if extra else ''), **kw)
# (Denmark 1332–1340: the pledged lands were held by the counts of Holstein, not a polity in the data (G09), and Scania by Sweden (P00432, B2): no row.)

# Denmark–Iceland union (U0038): Denmark's membership cut at the dependency gap (Iceland became a republic on 17 June 1944, during the gap)
for um in d.t['union_members']:
    if um['union_id'] == 'U0038' and um['polity_id'] == DEN and um['end'] == '1944':
        um['end'] = '1943'; d._touch('union_members')
        d._note('set_union_member', 'U0038;' + DEN, 'end 1944 -> 1943 (Denmark\'s dependency gap 1943–1945, S227 R4 a; the union ended with the Icelandic republic, 17 June 1944)', W)

# ------------------------------------------------------------------ 9. relations
REL = [(HEDEBY, DEN, 'merged_into', 936, '', 'Harthacnut and Gorm the Old displaced the House of Olof (Adam of Bremen; Heimskringla: Gnupa defeated by Gorm).', '哈尔达克努特与老戈姆取代奥洛夫家族（不来梅的亚当；《挪威王列传》：格努帕为戈姆所败）。', 'disputed')]
existing = {(r['from_id'], r['to_id'], r['type']) for r in d.t['relations']}
for f_, t_, typ, s, e, en, zh, cert in REL:
    if (f_, t_, typ) not in existing:
        d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-19) and flags (§7c)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(NOR, 'Old Kingdom of Norway', 'same', 'Q202266', 'Snapshots 866–1401 (216.1 to 519.9 thousand km²; Iceland from 1272); Cliopatria ends at the Kalmar Union, our span at 1537 (date_check −136, explained)',
   '快照866—1401年（216.1至519.9千平方公里；1272年起含冰岛）；Cliopatria止于卡尔马联合，本库至1537年（date_check −136，已说明）')
CW(NOR, 'Kalmar Union', 'part', 'Q62623', 'The union of Denmark, Norway and Sweden 1402–1525, drawn as one layer with its composite "(Kalmar Union)" (S227 C028: the screen\'s match to the Iberian Union was wrong)', '1402—1525年丹麦、挪威与瑞典之复合体（S227 C028：筛查误配伊比利亚联合）')
CW(NOR, 'Norway-Denmark', 'part', 'Q62651', 'Magnus the Good\'s and Harald Hardrada\'s union with Denmark 1046–1055 (U0018); the layer carries Denmark–Norway\'s Wikidata item', '善良者马格努斯与无情者哈拉尔与丹麦之联合1046—1055年（U0018）；图层标注丹麦—挪威之维基数据条目')
CW(ICE, 'Icelandic Commonwealth', 'same', 'Q62389', 'Snapshots 936–1271 (112.1 thousand km²); Cliopatria ends with the lawspeakers\' office (1271), our span at the Old Covenant (1262)', '快照936—1271年（112.1千平方公里）；Cliopatria止于法律宣讲者职位终结（1271年），本库止于旧约（1262年）')
CW(DEN, 'Kingdom of Denmark', 'same', 'Q756617', 'Snapshots 936–1406 (57.0 to 164.3 thousand km²); a gap 1018–1055 (the North Sea and Norwegian unions); 1402–1406 a 0.1 thousand km² fragment', '快照936—1406年（57.0至164.3千平方公里）；1018—1055年缺（北海与挪威诸联合）；1402—1406年为0.1千平方公里之残片')
CW(DEN, '(Kingdom of Denmark)', 'composite', 'Q756617', 'Composite of Denmark with the "Danish Magnates" layer 1333–1351 (the interregnum pledge-holders)', '丹麦与“丹麦权贵”图层（1333—1351年，空位期典押持有者）之复合体')
CW(DEN, 'Kalmar Union', 'part', 'Q62623', 'The union of Denmark, Norway and Sweden 1402–1525, drawn as one layer', '1402—1525年丹麦、挪威与瑞典之联合，绘为单一图层')
CW(DEN, '(Kalmar Union)', 'composite', 'Q62623', 'Composite of the Kalmar Union with the "House of Oldenburg" layer 1450–1458', '卡尔马联合与“奥尔登堡王室”图层（1450—1458年）之复合体')
CW(DEN, 'Denmark-England', 'part', 'Q111953993', 'Harthacnut\'s union with England 1040–1045 (U0022)', '哈尔达克努特与英格兰之联合1040—1045年（U0022）')
CW(DEN, 'Denmark-Norway', 'same', 'Q62651', 'Snapshots 1526–1940 (634.3 at most, 1626–1628), with Norway, Iceland and the Faroes; to 1536 Norway is a polity of its own', '快照1526—1940年（最大634.3，1626—1628年），含挪威、冰岛与法罗；1536年前挪威另为政权')
CW(DEN, 'Greenland', 'contains', 'Q223', 'The Danish colony 1734–1940 (11.0 to 2,219.8 thousand km²; the whole island from 1936), counted to Denmark', '丹麦殖民地1734—1940年（11.0至2,219.8千平方公里；1936年起全岛），计入丹麦')
CW(DEN, 'Denmark', 'same', 'Q350186', 'Snapshots 1945–2024 (2,273.2 thousand km² with Greenland from 1946); the layer carries Q350186, not Denmark (Q35)', '快照1945—2024年（1946年起含格陵兰2,273.2千平方公里）；图层标注Q350186而非丹麦（Q35）')
FLAGS = [(DEN, 1370, 1943, 'Flag of Denmark.svg', 'Dannebrog', '丹麦国旗', 'depicted', 'probable',
          'The red banner with a white cross used by the kings of Denmark, attested from the 14th century (the Gelre Armorial, c. 1370s); the 1219 origin is a 16th-century legend; the proportions were fixed in 1748 (enwiki "Flag of Denmark"). Row cut at the dependency gap.',
          '丹麦国王所用之白十字红旗，14世纪起有据（格尔雷纹章集，约1370年代）；1219年起源说为16世纪传说；1748年规定比例（英文维基“丹麦国旗”）。本行止于依附中断。'),
         (DEN, 1945, '', 'Flag of Denmark.svg', 'Dannebrog', '丹麦国旗', 'official', 'probable',
          'The Dannebrog under the regulation of 1748 still in force (enwiki "Flag of Denmark").', '依仍有效之1748年规定之丹麦国旗（英文维基“丹麦国旗”）。')]
for pid, s, e, f, en, zh, evd, cert, nen, nzh in FLAGS:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source=W, name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh,
               start_precision='circa' if evd == 'depicted' else '')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #22 Dutch Republic and #21 Venice (small, rich
#     maritime states), #5 Kamakura and #6 Western Qin (ordinary medieval kingdoms), #23 United Kingdom (upper bound), #26 Ghana (typical current state); the
#     G07 Baltic states and Kievan Rus' (S218–S225) for the Baltic neighbourhood.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
LE = lambda: g('C', 'Limited evidence; ordinary for its region and time.', '证据有限；同时代本地区之一般水平。')
RT = {}
RT[DANES] = [CC(g('B', 'Hedeby and Ribe in the North Sea and Baltic trade; Godfred moved Reric\'s merchants to Hedeby.', '海泽比与里伯参与北海与波罗的海贸易；戈德弗雷德迁雷里克商人至海泽比。'),
                g('B', 'Godfred\'s fleet of 200 ships raided Frisia and faced down Charlemagne.', '戈德弗雷德以200艘船劫掠弗里斯兰并与查理曼对峙。'), LE(),
                g('B', 'The Danevirke earthworks and Viking longships.', '丹麦墙土垒与维京长船。'), LE(), LE()),
             CC(g('B', 'Hedeby a leading emporium of northern Europe; Viking silver flowing in.', '海泽比为北欧主要商埠之一；维京白银流入。'),
                g('B', 'Danish Vikings sacked Hamburg (845) and Paris (845) under Horik\'s reign.', '霍里克在位时丹麦维京人劫掠汉堡（845年）与巴黎（845年）。'), LE(), TC,
                g('D', 'Rival royal lines fought civil wars (812–827, 854).', '王族诸系相争内战（812—827、854年）。'), LE())]
RT[HEDEBY] = [CC(g('B', 'Hedeby, the largest Scandinavian town and trade hub of its time.', '海泽比为当时斯堪的纳维亚最大城镇与贸易枢纽。'),
                 g('D', 'Defeated by Henry I and made tributary (934).', '为亨利一世所败并纳贡（934年）。'), LE(), TC, LE(), LE())]
RT[SVEAR] = [CC(g('B', 'Birka, the Svear\'s emporium for the eastern trade in furs and silver.', '比尔卡为斯维阿人东方毛皮与白银贸易之商埠。'),
                g('C', 'Olof\'s fleet subdued the Curonians of Seeburg and Apuole.', '奥洛夫舰队征服塞堡与阿普奥莱之库尔兰人。'), LE(), TC,
                g('C', 'King and people\'s assembly decided together (Vita Ansgarii).', '国王与人民议会共同决断（《安斯加尔传》）。'), LE())]
RT[NOR] = [CC(OC, g('B', 'Viking fleets; Norwegians settled Iceland, the Faroes and the Scottish isles.', '维京舰队；挪威人移居冰岛、法罗与苏格兰诸岛。'),
              g('B', 'Skaldic poetry at Harald\'s court (Haraldskvæði).', '哈拉尔宫廷之吟唱诗（《哈拉尔颂》）。'), TC,
              g('C', 'A coastal kingdom held through the things and loyal chieftains.', '依靠庭会与忠诚酋长维系之沿海王国。'), LE()),
           CC(OC, g('B', 'Olaf Tryggvason\'s and Olaf II\'s fleets; but Danish overlords twice.', '奥拉夫·特里格维松与奥拉夫二世之舰队；然两度受制于丹麦宗主。'),
              g('B', 'Christianisation; the cult of Saint Olaf spread across the North.', '基督教化；圣奥拉夫崇拜遍及北欧。'), TC,
              g('C', 'Moster church law (1024); power shared with the Lade earls.', '莫斯特教会法（1024年）；与拉德伯爵分权。'), LE()),
           CC(g('C', 'Towns founded (Bergen, Oslo); trade in stockfish begins.', '建立城镇（卑尔根、奥斯陆）；鳕鱼干贸易兴起。'),
              g('B', 'Harald Hardrada invaded England (1066); Magnus Barefoot took the Isles.', '无情者哈拉尔入侵英格兰（1066年）；赤脚马格努斯取诸岛。'), OC, TC,
              g('C', 'Royal power consolidated; joint kingships kept peace to 1130.', '王权巩固；共治王维持和平至1130年。'), LE()),
           CC(g('C', 'Bergen\'s stockfish trade with England and Germany.', '卑尔根与英格兰及德意志之鳕鱼干贸易。'), g('C', 'Strength spent in civil wars.', '国力耗于内战。'),
              g('B', 'Nidaros cathedral and the kings\' sagas.', '尼达罗斯大教堂与诸王萨迦。'), TC,
              g('C', 'Succession law (1163) and the church\'s coronations amid civil war.', '内战中之继承法（1163年）与教会加冕。'), LE()),
           CC(g('B', 'Bergen a leading North Sea port; the Hanseatic Kontor from c. 1250–1360.', '卑尔根为北海重要港口；约1250—1360年设汉萨商馆。'),
              g('B', 'The crown\'s rule from Greenland to the Isles; the expedition of 1263.', '王权自格陵兰及于诸岛；1263年远征。'),
              g('B', 'King\'s Mirror and the translated romances at Haakon IV\'s court.', '《王者之镜》与哈康四世宫廷之翻译骑士文学。'), TC,
              g('B', 'Magnus VI\'s national law code (1274), one law for the realm.', '马格努斯六世之全国法典（1274年），全境一法。'), OC),
           CC(g('C', 'Hanseatic merchants dominated Bergen\'s trade.', '汉萨商人主导卑尔根贸易。'), g('C', 'No major wars; defence left to the union kings.', '无重大战事；防务交由联合诸王。'), OC, TC, OC,
              g('D', 'The Black Death killed perhaps a third to a half (1349).', '黑死病或致三分之一至一半人口死亡（1349年）。')),
           CC(g('C', 'Stockfish exports under Hanseatic control; farms deserted.', '鳕鱼干出口受汉萨控制；农庄荒废。'), g('C', 'Relied on the Danish king\'s forces.', '依赖丹麦国王之军力。'), OC, TC,
              g('C', 'Council of the realm ruled for absent union kings.', '王国参政院为不在国内之联合诸王理政。'), g('C', 'Population still below pre-plague levels.', '人口仍低于瘟疫前水平。'))]
RT[ICE] = [CC(g('D', 'Subsistence farming and fishing; few imports.', '自给之农牧与渔业；进口甚少。'), g('D', 'No army; chieftains\' followings only.', '无军队；仅有酋长之扈从。'), LE(), TC,
              g('B', 'The Althing, Europe\'s oldest national assembly, with quarter courts.', '阿尔庭为欧洲最古老之全国议会，设四区法庭。'), LE()),
           CC(g('D', 'Farming and homespun cloth (vaðmál) as currency.', '农牧业，以家织呢（瓦兹马尔）为货币。'), g('D', 'No army.', '无军队。'),
              g('B', 'Skaldic poets at the Norwegian and Danish courts.', '吟唱诗人服务于挪威与丹麦宫廷。'), TC,
              g('B', 'The Fifth Court and the tithe law (1097) by assembly decision.', '议会决定设第五法庭与什一税法（1097年）。'), OC),
           CC(g('D', 'Farming economy; dependent on Norwegian shipping.', '农牧经济；依赖挪威航运。'), g('D', 'No army.', '无军队。'),
              g('A', 'Íslendingabók, the First Grammatical Treatise and the early sagas.', '《冰岛人之书》、《第一语法论文》与早期萨迦。'), TC,
              g('B', 'Written law code (Grágás) of the commonwealth.', '联邦之成文法典（《灰鹅法》）。'), OC),
           CC(g('D', 'Farming economy strained by feud and dependence on Norway.', '农牧经济因仇杀与依赖挪威而困顿。'), g('D', 'Chieftains\' private armies fought each other.', '酋长私兵相互攻伐。'),
              g('A', 'Snorri Sturluson\'s Edda and Heimskringla; the sagas of Icelanders.', '斯诺里·斯图鲁松之《埃达》与《挪威王列传》；冰岛人萨迦。'), TC,
              g('D', 'Sturlung feuds broke the commonwealth.', '斯图鲁松家族之争使联邦崩坏。'), g('C', 'Feud violence, but no famine recorded.', '仇杀暴力，然无饥荒记载。'))]
RT[DEN] = [CC(g('B', 'Hedeby and the Viking trade; Danegeld from England.', '海泽比与维京贸易；来自英格兰之丹麦金。'),
              g('A', 'Conquered England (1013–1016); Cnut\'s North Sea Empire dominated the North.', '征服英格兰（1013—1016年）；克努特之北海帝国称雄北欧。'),
              g('B', 'Jelling stones; conversion of the Danes.', '耶灵石；丹麦人之皈依。'), g('B', 'Trelleborg ring fortresses and the Ravning bridge.', '特雷勒堡环形堡垒与拉夫宁桥。'),
              g('C', 'A unified kingdom with royal coinage from c. 995.', '统一王国，约995年起铸王家钱币。'), LE()),
           CC(g('C', 'Agrarian kingdom; towns and minting expanded.', '农业王国；城镇与铸币扩展。'), g('C', 'Wendish raids and civil wars.', '文德人劫掠与内战。'),
              g('B', 'Lund archbishopric (1103/04), metropolitan of the North.', '隆德大主教区（1103/04年），北欧之都主教区。'), TC,
              g('C', 'Civil wars among rival kings (1131–1157).', '诸王相争之内战（1131—1157年）。'), LE()),
           CC(g('B', 'Scania herring fairs, a European market; the Danish Census Book.', '斯堪尼亚鲱鱼市集为欧洲市场；《丹麦土地册》。'),
              g('A', 'Valdemar II\'s Baltic empire from Holstein to Estonia.', '瓦尔德马二世自荷尔斯泰因至爱沙尼亚之波罗的海帝国。'),
              g('B', 'Saxo\'s Gesta Danorum; brick cathedrals.', '萨克索《丹麦人事迹》；砖砌大教堂。'), TC,
              g('B', 'The provincial laws and the Jutland Code (1241).', '诸省法与日德兰法典（1241年）。'), OC),
           CC(g('C', 'Royal finances drained; lands pledged.', '王室财政枯竭；土地典押。'), g('C', 'Costly wars of Eric VI ended in debt.', '埃里克六世耗资之战以负债告终。'), OC, TC,
              g('D', 'Kings bound by charters, then the realm pledged away.', '诸王受宪章约束，继而王国典押殆尽。'), LE()),
           CC(g('C', 'Recovery of the pledged lands; the Hanseatic grip on trade.', '收复典押之地；汉萨控制贸易。'), g('B', 'Valdemar IV took Gotland (1361); Margaret won Sweden (1389).', '瓦尔德马四世取哥得兰（1361年）；玛格丽特赢得瑞典（1389年）。'), OC, TC,
              g('B', 'Valdemar IV rebuilt royal power; Margaret united three crowns.', '瓦尔德马四世重建王权；玛格丽特统合三国王冠。'), g('D', 'The Black Death (1349–1350).', '黑死病（1349—1350年）。')),
           CC(g('B', 'The Sound Dues from c. 1429 became a major revenue.', '约1429年起之松德海峡税成为重要收入。'), g('B', 'Leading power of the Kalmar Union.', '卡尔马联合之主导力量。'),
              g('C', 'University of Copenhagen (1479).', '哥本哈根大学（1479年）。'), TC, g('C', 'Union kings against nobles and Swedes.', '联合诸王对抗贵族与瑞典人。'), OC),
           CC(OC, g('C', 'Won the Count\'s Feud with Swedish help.', '借瑞典之助赢得伯爵之争。'), OC, TC, g('D', 'Civil war and an interregnum (1533–1534).', '内战与空位（1533—1534年）。'), OC),
           CC(g('B', 'The Sound Dues and grain and cattle exports.', '松德海峡税与粮食、牲畜出口。'), g('B', 'A strong navy; defeats by Sweden in 1645 and 1658.', '强大海军；1645与1658年败于瑞典。'),
              g('B', 'Tycho Brahe\'s observatory; Christian IV\'s buildings.', '第谷·布拉赫之天文台；克里斯蒂安四世之建筑。'), g('B', 'Tycho\'s Uraniborg instruments led European astronomy.', '第谷之乌拉尼堡仪器领先欧洲天文学。'),
              g('C', 'Aristocratic council government with coronation charters.', '加冕宪章约束下之贵族参政院政府。'), OC),
           CC(OC, g('B', 'Fought Sweden to a draw in the Scanian War.', '斯堪尼亚战争中与瑞典战成平局。'), OC, TC,
              g('B', 'Absolute monarchy with a uniform Danish Law (1683).', '颁行统一《丹麦法》（1683年）之专制君主制。'), OC),
           CC(g('B', 'Neutral shipping boom and the Asiatic Company.', '中立航运繁荣与亚洲公司。'), g('C', 'Lost the fleet to Britain (1807).', '舰队为英国所夺（1807年）。'),
              g('B', 'Holberg\'s comedies and the Enlightenment in Copenhagen.', '霍尔贝格之喜剧与哥本哈根启蒙运动。'), TC,
              g('B', 'Enlightened absolutism; abolition of adscription (1788).', '开明专制；废除农奴束缚（1788年）。'), g('C', 'Agrarian reforms improved peasant tenure.', '农业改革改善农民租佃。')),
           CC(g('C', 'State bankruptcy (1813) and slow recovery.', '国家破产（1813年）与缓慢恢复。'), g('D', 'A small army after the loss of the fleet.', '失舰队后之小规模军队。'),
              g('A', 'The Golden Age: Kierkegaard, Andersen, Thorvaldsen.', '黄金时代：克尔凯郭尔、安徒生、托瓦尔森。'), TC, OC,
              g('C', 'Compulsory schooling (1814).', '义务教育（1814年）。')),
           CC(g('C', 'Agricultural exports and early railways.', '农产品出口与早期铁路。'), g('C', 'Won the first Schleswig war, lost the second (1864).', '赢得第一次石勒苏益格战争，输掉第二次（1864年）。'),
              g('A', 'Golden Age continued; Grundtvig\'s folk high schools.', '黄金时代延续；格伦特维之民众高等学校。'), TC,
              g('B', 'The June Constitution (1849) and civil liberties.', '六月宪法（1849年）与公民自由。'), OC),
           CC(g('B', 'Cooperative dairies and bacon exports to Britain.', '合作社乳业与对英培根出口。'), g('D', 'Neutral; minimal forces after 1864.', '中立；1864年后军力甚微。'),
              g('B', 'Modern breakthrough in literature (Brandes).', '文学之现代突破（勃兰兑斯）。'), TC,
              g('C', 'Estrup\'s provisional laws overrode the Folketing.', '埃斯特鲁普之临时法令凌驾下院。'), g('B', 'Early old-age relief (1891) and cooperatives.', '早期养老救济（1891年）与合作社。')),
           CC(g('B', 'High-income agrarian economy; neutral trade in the First World War.', '高收入农业经济；一战中之中立贸易。'), g('D', 'Neutral; surrendered in hours (1940).', '中立；数小时内投降（1940年）。'),
              g('B', 'Niels Bohr\'s Copenhagen institute.', '尼尔斯·玻尔之哥本哈根研究所。'), g('B', 'Bohr\'s physics; Burmeister & Wain diesel ships.', '玻尔之物理学；B&W柴油船。'),
              g('A', 'Parliamentary democracy from 1901; women\'s suffrage (1915).', '1901年起议会民主；妇女选举权（1915年）。'), g('B', 'Social reform of 1933 (Steincke).', '1933年社会改革（施泰因克）。')),
           CC(g('A', 'Among the world\'s richest economies per head.', '人均跻身世界最富经济体之列。'), g('C', 'A small NATO member.', '北约小成员国。'), g('B', 'Danish design and architecture of world note.', '丹麦设计与建筑享誉世界。'),
              g('B', 'Maersk shipping, Novo insulin, wind power beginnings.', '马士基航运、诺和胰岛素、风电起步。'), g('A', 'Stable democracy with low corruption.', '稳定民主，腐败程度低。'),
              g('A', 'Universal welfare state with pensions and health care.', '具养老与医疗之普遍福利国家。')),
           CC(g('A', 'High-income economy; leader in shipping, pharmaceuticals and wind energy.', '高收入经济；航运、制药与风能领先。'), g('C', 'A small NATO member with missions abroad.', '参与海外任务之北约小成员国。'),
              g('B', 'Danish cinema, design and cuisine with global reach.', '丹麦电影、设计与美食影响全球。'), g('A', 'World leader in wind turbines (Vestas) and insulin.', '风机（维斯塔斯）与胰岛素之世界领先者。'),
              g('A', 'Least corrupt countries index leader; consensual governments.', '清廉指数居首；协商一致之政府。'),
              g('A', 'Universal welfare, flexicurity and among the highest life satisfaction.', '普遍福利、灵活保障，生活满意度居世界前列。'))]
RSRC = {DANES: W + ';' + DH_LIN, HEDEBY: W + ';' + SNL_GNUPA, SVEAR: W + ';' + FORDHAM_VA, NOR: W + ';' + SNL_NOR, ICE: W + ';' + ISLB, DEN: W + ';' + DH_LIN}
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
