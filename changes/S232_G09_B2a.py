"""S232 — S3-G09-B2a: Poland to 1320 — the Piast state (960–1138) and the duchies of the fragmentation (R2 b).
B2 was split (Xuhui, 2026-11-19, S232): B2a = the Piast state and the duchies of 1138–1320 with all the lesser-duchy tests, Pomerelia,
Pomerania, Rügen and Miecław; B2b = the restored kingdom (1320) and the Commonwealth, the Teutonic Order and the three republics.
Legacy P00430 (Kingdom of Poland 960–1569) is split at 1320: the restored kingdom (P02040, 1320–1569) keeps its legacy phases, rulers,
unions and events for B2b; P00430 becomes 960–1138 (R2 b, standards v1.54) and is re-phased and sourced. Adds: the Duchy of Kraków
(1138–1320), Greater Poland (1138–1314, D7 a), Masovia (1138–1351, D1 a), Silesia (Wrocław, 1163–1327, D3 a), Pomerelia (1227–1294,
D6 a); under D2 a the Duchy of Opole and Racibórz (Upper Silesia, 1172–1281), Legnica (1248–1290), Głogów (1251–1331), Świdnica–Jawor
(1278–1368) and Kuyavia (1233–1320); under D4 a Pomerania (1138–1181). Records X0929–X0936. PROPOSED 2026-11-19 (S232).
Report notes/sessions/2026-11-19-S232-G09-B2a.md. Template: changes/S231_G09_B1.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Masovia's end (C043): 'a' 1351 (Siemowit III and Casimir I did homage to Casimir III on 13/18 September 1351; the Płock line was a
     Bohemian vassal from 1329; nominal end 1526) | 'b' 1526 (the homage of 1351 lapsed in 1370; Masovia as a polity to the extinction of
     its Piasts, with the fief years as phases).
  D2 The lesser Silesian and Kuyavian lines (C048, C053): 'a' a duchy formed at a partition is tested on its own line; the share holding the
     old ducal seat continues the duchy (Wrocław, Głogów, Świdnica, Inowrocław) and a share held by a line of its own for about 25 years
     with its own wars passes: Opole–Racibórz (1172–1281), Legnica (1248–1290), Głogów (1251–1331), Świdnica–Jawor (1278–1368), Kuyavia
     (1233–1320); shares vassalised or reunited within about 25 years are recorded | 'b' all of them recorded as appanages within the
     Silesian and Masovian lines (i5_v3).
  D3 Silesia's start (C044): 'a' 1163 (Władysław II's sons restored by Frederick I; 1138–1163 Silesia was held by the high dukes with
     Kraków; nominal start 1138) | 'b' 1138 (the testament's share, held by Władysław II and Bolesław IV as high dukes).
  D4 Pomerania 1138–1181 (C040): 'a' a polity (the Griffin dukes after Bolesław III's death, between Poland, Henry the Lion and Denmark,
     to the imperial enfeoffment at Lübeck) | 'b' recorded i5_v3 (vassals of the Polish high dukes, then of Henry the Lion).
  D5 Rügen (C039): 'a' recorded: the Rani before 1168 i4, the Wizlawid principality 1168–1325 i5_v3 (Danish vassals in the Danish kings'
     wars) | 'b' the principality a polity 1168–1325.
  D6 Pomerelia's end (C046): 'a' 1294 (Mestwin II's death; Przemysł II's direct rule; nominal end 1282, the Treaty of Kępno) | 'b' 1282.
  D7 Greater Poland's end (C042): 'a' 1314 (Władysław I took it and united it with Kraków) | 'b' 1320 (the coronation).

Run from the repo root:  python changes/S232_G09_B2a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S232')
DATE = '2026-11-19'
W = 'enwiki'
CE = 'reg.central_europe'
CLIO = 'cliopatria'
POL = 'P00430'
HRE, BOH, KIEV, DEN, MONG, HALV, TEUT, LITH, HUNG = 'P00338', 'P00355', 'P00358', 'P00409', 'P00561', 'P00553', 'P00575', 'P00584', 'P00367'
TAG = ('S3-G09-B2a (S232): ', 'S3-G09-B2a（S232）：')

# ------------------------------------------------------------------ sources
(BEJ, SESH, PTAK27, PTAK30, ZDP35, KMW93, UKSW51, KLEM21, SMOL16, GAPS, RAJ96, WSN81, AGAD, RESI, USZ81, JUREK96, ROCZW12) = (
    'bejrowski_testament', 'seshat_pl_piast_dyn_2', 'ptak_zjazdy_1327', 'ptak_glogow_1330', 'zdp_wroclaw_1335', 'kmw_mazowsze_1351',
    'uksw_masovia_1351', 'klemenski_bolko_ii', 'smolinski_swietopelk', 'gaps_swietopelk', 'rajman_mieszko_platonogi', 'wsn_opole_1281',
    'agad_lokietek_essay', 'resikom_greifen', 'usz_lubeck_1181', 'ug_glogow_1296', 'rw_opole_1238')
for args in [
        (BEJ, 'P. Bejrowski, "A testament that divided Poland for two centuries" (polishhistory.pl; read through a search extract, S230)', 'https://polishhistory.pl/', DATE,
         'Search extract: "Poland experienced a long period of regional disintegration (1138–1320)" after the testament of Bolesław III.'),
        (SESH, 'Seshat Global History Databank, polity "Piast Dynasty II" (pl_piast_dyn_2; seshat-db.com; read through a search extract, S230)', 'https://seshat-db.com/', DATE,
         'Search extract: Bolesław III\'s testament "divided Poland among his sons, granting them hereditary duchies"; the senioral principle was "soon broken".'),
        (PTAK27, 'M. J. Ptak, "Zjazdy książąt śląskich z 1327 roku", Acta Universitatis Wratislaviensis, Prawo 319 (2015) and the companion article on the Luxembourg policy in Silesia (repozytorium.uni.wroc.pl; read through search extracts)',
         'https://www.repozytorium.uni.wroc.pl/Content/119579/download', DATE,
         'Search extracts: the three assemblies of 1327 called by John of Luxembourg resulted in the vassalisation of the Upper Silesian dukes and the king\'s acquisition of full ducal '
         'rights in the Duchy of Wrocław from Henry VI, effective on his death; after Henry VI\'s death the Bohemian king became duke of Wrocław under the act of 1327.'),
        (PTAK30, 'M. J. Ptak, article on the Głogów line and the Bohemian fiefs, Acta Universitatis Wratislaviensis, Prawo 324 (2017) (repozytorium.uni.wroc.pl; read through a search extract)',
         'https://www.repozytorium.uni.wroc.pl/Content/96287/download', DATE,
         'Search extract: the Głogów brothers met at Zielona Góra (28 January 1330); the youngest, Przemko of Głogów, was still a free duke styling himself in November 1330 '
         '"heir of the Kingdom of Poland, duke of Silesia, lord of Głogów and Poznań".'),
        (ZDP35, 'Article on the Duchy of Wrocław under John of Luxembourg, Zeszyty / Studia (journals.us.edu.pl, zdp 8826; read through a search extract)',
         'https://journals.us.edu.pl/index.php/zdp/article/download/8826/6825', DATE,
         'Search extract: the unexpected death of Henry VI the Good on 24 November 1335 meant that, under the agreement of 6 April 1327, John of Luxembourg succeeded him in the Duchy of Wrocław; '
         'after Bolko I\'s death (1301) the guardians were the bishops of Wrocław and in 1303–1305 King Wenceslaus II.'),
        (KMW93, 'Komunikaty Mazursko-Warmińskie 1993 no. 4, pp. 495–509 (bazhum.muzhp.pl; read through a search extract)',
         'https://bazhum.muzhp.pl/media/texts/komunikaty-mazursko-warminskie/1993-numer-4/komunikaty_mazursko_warminskie-r1993-t-n4-s495-509.pdf', DATE,
         'Search extract: after the fragmentation Masovia did not join Łokietek\'s state; only his son Casimir the Great made the province a vassal in 1351, in practice only the part held by Siemowit and Casimir.'),
        (UKSW51, 'Studia (czasopisma.uksw.edu.pl, article 10645) on Siemowit III of Masovia (read through a search extract)', 'https://czasopisma.uksw.edu.pl/index.php/sc/article/download/10645/9780/20508', DATE,
         'Search extract: on 13 September 1351 the ducal brothers Siemowit III and Casimir I became vassals of the Polish king; with the king\'s death in November 1370 the situation of Siemowit III changed significantly, in line with earlier agreements.'),
        (KLEM21, 'M. A. Klemenski, "Książę świdnicko-jaworski Bolko II Mały a zakon cysterski", Rocznik Biblioteki Naukowej PAU i PAN 66 (2021), 11–22, and related articles (ejournals.eu; read through search extracts)',
         'https://ejournals.eu/en/journal/rbn-pau-pan/article/ksiaze-swidnicko-jaworski-bolko-ii-maly-a-zakon-cysterski', DATE,
         'Search extracts: Bolko II the Small, duke of Świdnica and Jawor, ruling from 1326 to 1368; when the Silesian dukes passed under the Luxembourg fiefs he acquired new territories and in 1368 left a powerful Duchy of Świdnica–Jawor.'),
        (SMOL16, 'Review of M. Smoliński, Świętopełk gdański (Poznań 2016), Historia Slavorum Occidentis 2019 (cejsh.icm.edu.pl; read through a search extract)',
         'https://cejsh.icm.edu.pl/cejsh/element/bwmeta1.element.ojs-doi-10_15804_hso190207/c/articles-1891027.pdf.pdf', DATE,
         'Search extract: Duke Świętopełk of Gdańsk was one of the most important figures of 13th-century Poland.'),
        (GAPS, 'Gdańsk Association of Tourist Guides (gaps.gda.pl), "Monument to Świętopełk the Great" (read through a search extract)', 'https://gaps.gda.pl/en/?p=5138', DATE,
         'Search extract: duke Świętopełk II, who ruled Gdańsk between 1227 and 1266.'),
        (RAJ96, 'J. Rajman, "Mieszko Plątonogi, pierwszy książę raciborsko-opolski (1173–1211)", Kwartalnik Historyczny 103 (1996) no. 1 (rcin.org.pl; read through a search extract)',
         'https://rcin.org.pl/ihpan//Content/4973/PDF/WA303_4032_KH103-r1996-R103-nr1_Kwartalnik-Historyczny_02_Rajman.pdf', DATE,
         'Search extract: Mieszko Plątonogi was the creator of the Duchy of Opole and Racibórz, whose rise fundamentally changed the relations between the Kraków land and Silesia.'),
        (WSN81, 'Article on the partition of the Duchy of Opole after 1281, Wieki Stare i Nowe (journals.us.edu.pl, WSN 18693; read through a search extract)', 'https://journals.us.edu.pl/index.php/WSN/article/view/18693/14186', DATE,
         'Search extract: the division into the Opole, Racibórz and Koźle–Bytom duchies (with Cieszyn) provided for the sons of Władysław of Opole, who died at the latest in early 1282.'),
        (AGAD, 'Archiwum Główne Akt Dawnych, essay on Władysław Łokietek and his family (agad.gov.pl/esej.pdf; read through a search extract)', 'https://agad.gov.pl/esej.pdf', DATE,
         'Search extract: Casimir I received Kuyavia from his father about 1230 as a hereditary duchy; after the death of Konrad I of Masovia (1247) he added the lands of Łęczyca and Sieradz; he died 14 December 1267.'),
        (RESI, 'Residenzen-Kommission, Akademie der Wissenschaften zu Göttingen, Höfe und Residenzen im spätmittelalterlichen Reich, "Greifen" (adw-goe.de PDF; read through a search extract)',
         'https://adw-goe.de/fileadmin/forschungsprojekte/resikom/dokumente/pdfs/HBI/A_Greifen.pdf', DATE,
         'Search extract: how far the dukes became formal vassals of the duke of Saxony after the defeat at Verchen (1164) is disputed; after his fall Bogislaw I appeared before Frederick I Barbarossa in the camp before Lübeck (1181).'),
        (USZ81, 'Article on the Slavs and the siege of Lübeck in 1181, Studia Maritima (wnus.usz.edu.pl, Szczecin University; read through a search extract)', 'https://wnus.usz.edu.pl/sm/file/article/view/20626.pdf', DATE,
         'Search extract: at the Lübeck camp Bogislaw I of Pomerania passed to the emperor\'s side and paid tribute to him; the literature debates the legal standing of the ducal title he obtained from Frederick I.'),
        (JUREK96, 'Article on the Krzywiń treaty and the succession of Przemysł II, Studia z Dziejów Średniowiecza (czasopisma.bg.ug.edu.pl, stzdsr 6269), after T. Jurek, Dziedzic Królestwa Polskiego. Książę głogowski Henryk (1274–1309) (read through a search extract)',
         'https://czasopisma.bg.ug.edu.pl/index.php/stzdsr/article/download/6269/5512', DATE,
         'Search extract: on 8 February 1296 King Przemysł II was murdered at Rogoźno by the margraves\' men; the margraves attacked northern Greater Poland and Duke Henry of Głogów occupied its south.'),
        (ROCZW12, 'Rocznik Wieluński 12 (2012), pp. 81–87 (bazhum.muzhp.pl; read through a search extract)', 'https://bazhum.muzhp.pl/media/texts/rocznik-wielunski/2012-tom-12/rocznik_wielunski-r2012-t12-s81-87.pdf', DATE,
         'Search extract: the heirs of Duke Casimir of Opole (d. 1229 or 1230), the widow Viola and her minor sons Mieszko and Władysław, were under Henry I\'s tutelage; Mieszko the Fat took over the Duchy of Opole and Racibórz by early 1239 at the latest.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='exact', ep='exact'):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': TAG[0] + en, 'note_zh': TAG[1] + zh}
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
def ADD(fields, spans, phases, src, why):
    return d.add_polity(fields={'region_id': CE, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)

# ------------------------------------------------------------------ 0. vocabulary (coordinates, QIDs and zh titles from the enwiki API, 2026-11-19)
for tid, lat, lon, qid in [('place.krakow', '50.061', '19.937', 'Q31487'), ('place.gniezno', '52.536', '17.596', 'Q51432'), ('place.warsaw', '52.23', '21.011', 'Q270')]:
    d.set_term('places', tid, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S232)')
PLACES = [('place.poznan', 'Poznań', '波兹南', 'POL', '52.408', '16.934', 'Q268', 'Seat of Mieszko I\'s state and of the dukes of Greater Poland', '梅什科一世国家及大波兰诸公之驻地'),
          ('place.plock', 'Płock', '普沃茨克', 'POL', '52.55', '19.7', 'Q104725', 'Seat of Władysław I Herman and of the dukes of Masovia', '瓦迪斯瓦夫一世·赫尔曼及马佐夫舍诸公之驻地'),
          ('place.wroclaw', 'Wrocław (Breslau)', '弗罗茨瓦夫（布雷斯劳）', 'POL', '51.11', '17.032', 'Q1799', 'Seat of the dukes of Silesia', '西里西亚诸公之驻地'),
          ('place.raciborz', 'Racibórz (Ratibor)', '拉齐布日', 'POL', '50.083', '18.233', 'Q25302', 'First seat of the dukes of Upper Silesia', '上西里西亚诸公之最初驻地'),
          ('place.opole', 'Opole (Oppeln)', '奥波莱', 'POL', '50.667', '17.924', 'Q92212', 'Seat of the dukes of Opole and Racibórz from 1202', '1202年起奥波莱和拉齐布日诸公之驻地'),
          ('place.legnica', 'Legnica (Liegnitz)', '莱格尼察', 'POL', '51.208', '16.16', 'Q106274', 'Seat of the dukes of Legnica', '莱格尼察诸公之驻地'),
          ('place.glogow', 'Głogów (Glogau)', '格沃古夫', 'POL', '51.659', '16.08', 'Q66013', 'Seat of the dukes of Głogów', '格沃古夫诸公之驻地'),
          ('place.jawor', 'Jawor (Jauer)', '亚沃尔', 'POL', '51.05', '16.2', 'Q731805', 'Seat of Bolko I the Strict until 1291 and of Henry I of Jawor', '严厉者博尔科一世（至1291年）及亚沃尔的亨里克一世之驻地'),
          ('place.swidnica', 'Świdnica (Schweidnitz)', '希维德尼察', 'POL', '50.85', '16.483', 'Q387396', 'Seat of the dukes of Świdnica', '希维德尼察诸公之驻地'),
          ('place.inowroclaw', 'Inowrocław', '伊诺弗罗茨瓦夫', 'POL', '52.793', '18.261', 'Q378821', 'Seat of the dukes of Kuyavia', '库亚维诸公之驻地'),
          ('place.gdansk', 'Gdańsk (Danzig)', '格但斯克', 'POL', '54.347', '18.645', 'Q1792', 'Seat of the dukes of Pomerelia', '波美雷利亚诸公之驻地'),
          ('place.szczecin', 'Szczecin (Stettin)', '什切青', 'POL', '53.432', '14.548', 'Q393', 'Seat of the Griffin dukes of Pomerania', '波美拉尼亚格里芬家族诸公之驻地'),
          ('place.demmin', 'Demmin', '代明', 'DEU', '53.905', '13.044', 'Q50960', 'Seat of the Griffin dukes in western Pomerania', '格里芬家族诸公于西波美拉尼亚之驻地')]
for tid, en, zh, cc, lat, lon, qid, nen, nzh in PLACES:
    d.add_term('places', id=tid, en=en, zh=zh, modern_en=en.split(' (')[0], modern_zh=zh.split('（')[0], country=cc, lat=lat, lon=lon, wikidata=qid,
               note_en=nen, note_zh=nzh, source=W)
d.add_term('ethnic_groups', id='eth.pomeranian', en='Pomeranians', zh='波美拉尼亚人', parent='eth.west_slav', level='people', source=W,
           note_en='The West Slavs between the Oder and the Vistula, ancestors of the Kashubians', note_zh='奥得河与维斯瓦河之间之西斯拉夫人，卡舒比人之祖先')
d.add_term('languages', id='lang.pomeranian', en='Pomeranian (Kashubian)', zh='波美拉尼亚语（卡舒比语）', parent='lang.slavic', level='language', iso639_3='csb', glottocode='kash1274', source=W)

# ------------------------------------------------------------------ 1. split of the legacy Kingdom of Poland at 1320 (R2 b)
REST = d.split(POL, 1320, new={'name_en': 'Kingdom of Poland', 'name_zh': '波兰王国', 'qualifier_en': 'Restored', 'qualifier_zh': '复兴',
                               'founder_en': 'Władysław I the Elbow-high', 'founder_zh': '瓦迪斯瓦夫一世', 'present_day_codes': 'POL;UKR',
                               'enwiki': '', 'wikidata': ''},
               link='', reason_en='R2 b (standards v1.54): the kingdom crowned at Kraków in 1320 is a new polity after 182 years of separate duchies; '
                                  'its legacy phases, rulers, unions and events stay with it for S3-G09-B2b',
               reason_zh='R2 b（标准v1.54）：1320年于克拉科夫加冕之王国，在分立诸公国182年之后为新政权；其原有阶段、统治者、联合与事件留待S3-G09-B2b', source=W)
assert REST == 'P02040', REST
d.add_relation(REST, POL, 'restoration_of', source=W + ';' + BEJ, certainty='probable',
               note_en='Władysław I\'s coronation at Kraków (20 January 1320) restored the kingdom after the fragmentation of 1138–1320.',
               note_zh='瓦迪斯瓦夫一世于克拉科夫加冕（1320年1月20日），在1138—1320年分裂之后复兴王国。')
for eid in [e['event_id'] for e in d.t['events'] if int(e['start']) >= 1320]:
    for ep in [x for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == POL]:
        ep['polity_id'] = REST
        d._touch('event_polities'); d._note('set_event_link', f'{eid};{POL}->{REST}', 'moved with the split at 1320 (B2b re-checks it)', W)
for r in [x for x in d.t['relations'] if x['to_id'] == POL and x['from_id'] in ('P00553', TEUT, 'P00780')] + \
         [x for x in d.t['relations'] if x['from_id'] == POL and x['to_id'] == 'P00804']:
    side = 'to_id' if r['to_id'] == POL else 'from_id'
    r[side] = REST
    d._touch('relations'); d._note('set_relation', f'{r["from_id"]}->{r["to_id"]}', f'{r["type"]} {r["start"]}: {POL} -> {REST} (split at 1320)', W)

# ------------------------------------------------------------------ 2. the Piast state, 960–1138 (P00430)
for pid in (POL,):
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
d.set_polity(POL, qualifier_en='Early Piast', qualifier_zh='早期皮雅斯特', enwiki='Civitas Schinesghe', wikidata='Q5124786', present_day_codes='POL;CZE;DEU', source=W)
PO_EN = ('Mieszko I (c. 960), the first historical Piast ruler, attested from 963 (Widukind); baptised 966; "Civitas Schinesghe" in the Dagome iudex (c. 991). '
         'The earlier Piasts (Siemowit, Lestek, Siemomysł) are known only from Gallus Anonymus (recorded i4, X0896). Bolesław I took Silesia, Lesser Poland and Pomerania, '
         'met Otto III at Gniezno (1000) and was crowned king (1025): one polity across the changes of title (v1.7). The crisis of 1031–1039 (Bezprym, the division '
         'among Mieszko II, Otto and Dytryk, the pagan reaction and Bretislaus I\'s invasion of 1038) is treated as continuous: Casimir I returned in 1039 and defeated '
         'Miecław\'s Masovia (1047, recorded i4). Bolesław II was crowned (1076) and exiled (1079); Władysław I Herman and Bolesław III, who ruled with Zbigniew to 1107 '
         'and reconquered Pomerania (1116–1122), followed. Ends 1138: Bolesław III\'s testament divided the realm among his sons in hereditary duchies under a high duke '
         'at Kraków (R2 b, standards v1.54: a partition among heirs ends the parent polity, as Kievan Rus\' in 1132). The kingdom crowned in 1320 is a new polity '
         '(P02040). Evidence tier A (I4 v1.24): first contemporary record 963 (Widukind of Corvey; Ibrahim ibn Yaqub c. 966).')
PO_ZH = ('梅什科一世（约960年）为首位可考之皮雅斯特统治者，963年起见于维杜金德记载；966年受洗；《达戈美法官》（约991年）称“斯赫涅兹诺国”。更早之皮雅斯特诸王（谢莫维特、莱谢克、谢莫梅斯尔）'
         '仅见于无名氏加卢斯（记为i4，X0896）。博莱斯瓦夫一世取西里西亚、小波兰与波美拉尼亚，于格涅兹诺会见奥托三世（1000年），1025年加冕为王：称号变更前后为同一政权（v1.7）。'
         '1031—1039年危机（别兹普里姆，梅什科二世、奥托与迪特里克分治，异教反动及1038年布热季斯拉夫一世入侵）视为连续：卡齐米日一世于1039年归国，并击败米埃茨瓦夫之马佐夫舍'
         '（1047年，记为i4）。博莱斯瓦夫二世加冕（1076年）后被逐（1079年）；其后为瓦迪斯瓦夫一世·赫尔曼与博莱斯瓦夫三世——后者至1107年与兹比格涅夫共治，并收复波美拉尼亚'
         '（1116—1122年）。止于1138年：博莱斯瓦夫三世之遗嘱将国土分予诸子为世袭公国，由驻克拉科夫之大公统领（R2 b，标准v1.54：继承人之间之分割终结母政权，同1132年之基辅罗斯）。'
         '1320年加冕之王国为另一政权（P02040）。证据等级A（I4 v1.24）：最早同时代记载为963年（科尔维的维杜金德；约966年之易卜拉欣·伊本·叶尔孤白）。')
d.set_span(POL, 1, end=1138, end_precision='exact', certainty='probable', source=W + ';' + BEJ + ';' + SESH, note_en=TAG[0] + PO_EN, note_zh=TAG[1] + PO_ZH, drop_phases=True)
rp(POL, [P(960, 992, 'Mieszko I\'s state', '梅什科一世之国',
           'From Mieszko I (c. 960): the baptism (966), the wars with Wichmann and the Bohemians, the conquest of Silesia and Lesser Poland, until his death (992).',
           '自梅什科一世（约960年）起：受洗（966年），与维希曼及波希米亚人之战，征服西里西亚与小波兰，至其去世（992年）止。'),
         P(992, 1039, 'Bolesław I and Mieszko II', '博莱斯瓦夫一世与梅什科二世',
           'From Bolesław I\'s accession (992): the Congress of Gniezno (1000), the wars with Henry II (1002–1018) and the Kiev expedition (1018), the coronations of 1025, Mieszko II\'s fall and the crisis, until Casimir I\'s return (1039).',
           '自博莱斯瓦夫一世即位（992年）起：格涅兹诺会议（1000年），与亨利二世之战（1002—1018年）及基辅远征（1018年），1025年之加冕，梅什科二世之败与危机，至卡齐米日一世归国（1039年）止。'),
         P(1039, 1079, 'Restoration under Casimir I and Bolesław II', '卡齐米日一世与博莱斯瓦夫二世之复兴',
           'From Casimir I\'s return (1039): the defeat of Miecław (1047), Kraków as the seat, Bolesław II\'s wars and coronation (1076), until his exile (1079).',
           '自卡齐米日一世归国（1039年）起：击败米埃茨瓦夫（1047年），以克拉科夫为驻地，博莱斯瓦夫二世之战事与加冕（1076年），至其被逐（1079年）止。'),
         P(1079, 1138, 'Władysław I Herman and Bolesław III', '瓦迪斯瓦夫一世·赫尔曼与博莱斯瓦夫三世',
           'From Władysław I Herman (1079): Sieciech\'s rule, the division with Zbigniew (1102–1107), Henry V\'s invasion (1109), the conquest of Pomerania (1116–1122), until Bolesław III\'s death and testament (1138).',
           '自瓦迪斯瓦夫一世·赫尔曼（1079年）起：谢切赫之专权，与兹比格涅夫之分治（1102—1107年），亨利五世入侵（1109年），征服波美拉尼亚（1116—1122年），至博莱斯瓦夫三世去世及其遗嘱（1138年）止。')],
   src=W + ';' + BEJ)

# ------------------------------------------------------------------ 3. adds (S230 screening; R2 b; D1–D7 a)
K_EN = ('S230 C041. The testament of Bolesław III (1138) gave the eldest son the Seniorate Province (Kraków, Sieradz, Łęczyca, eastern Greater Poland with Gniezno and Kalisz, '
        'and suzerainty over Pomerania) with the principate over his brothers\' hereditary duchies. Władysław II was expelled by his half-brothers (1146) and the province '
        'passed by seniority to Bolesław IV and Mieszko III, until the magnates of Lesser Poland raised Casimir II (1177); the assembly of Łęczyca (1180) made Kraków hereditary '
        'in his line. After Leszek the White was killed at Gąsawa (1227) the duchy passed between Piast lines: Władysław III Spindleshanks, Henry I and Henry II of Silesia, '
        'Konrad I of Masovia, Bolesław V the Chaste (1243–1279), Leszek the Black, Henry IV Probus, Przemysł II, Wenceslaus II and III of Bohemia (1291–1306) and Władysław I '
        'the Elbow-high (1306). Each ruler held it as duke of Kraków by his own claim and the magnates\' choice, with his own army and wars (V1–V3). Ends 1320: Władysław I was '
        'crowned king at Kraków, the start of the restored kingdom (P02040). Evidence tier A (I4 v1.24): first contemporary record 1138 (the testament, in Gallus\' successors and '
        'charters; Otto of Freising on the expulsion of 1146).')
K_ZH = ('S230 C041。博莱斯瓦夫三世之遗嘱（1138年）授长子以长子领（克拉科夫、谢拉兹、文奇察及含格涅兹诺与卡利什之大波兰东部，并宗主波美拉尼亚），统领诸弟之世袭公国。瓦迪斯瓦夫二世为诸异母弟所逐'
        '（1146年），该领依长幼次序传博莱斯瓦夫四世与梅什科三世，至小波兰权贵拥立卡齐米日二世（1177年）；文奇察会议（1180年）定克拉科夫由其一系世袭。莱谢克一世于加萨瓦被杀（1227年）后，'
        '公国辗转于皮雅斯特诸系之间：瓦迪斯瓦夫三世、西里西亚之亨里克一世与亨里克二世、马佐夫舍之康拉德一世、贞洁者博莱斯瓦夫五世（1243—1279年）、黑莱谢克、亨里克四世、普热梅斯瓦夫二世、'
        '波希米亚之瓦茨拉夫二世与三世（1291—1306年）及肘高者瓦迪斯瓦夫一世（1306年）。诸君皆以本人之继承权及权贵之推举为克拉科夫公，各有军队与战事（V1—V3）。止于1320年：瓦迪斯瓦夫一世于'
        '克拉科夫加冕为王，即复兴王国（P02040）之始。证据等级A（I4 v1.24）：最早同时代记载为1138年（遗嘱见于加卢斯之后继者及特许状；弗赖辛的奥托记1146年之驱逐）。')
KRK = ADD({'evidence_tier': 'A', 'present_day_codes': 'POL', 'name_en': 'Duchy of Kraków', 'name_zh': '克拉科夫公国', 'enwiki': 'Duchy of Kraków', 'wikidata': 'Q11750541',
           'founder_en': 'Władysław II the Exile', 'founder_zh': '瓦迪斯瓦夫二世', 'lineage_id': ''},
          [SP(1138, 1320, W + ';' + BEJ + ';' + SESH, K_EN, K_ZH)],
          [P(1138, 1146, 'Principate of Władysław II', '瓦迪斯瓦夫二世之大公统治',
             'From the testament (1138): Władysław II as high duke over his brothers, his war with them, until his expulsion (1146).', '自遗嘱（1138年）起：瓦迪斯瓦夫二世为大公统领诸弟，与诸弟交战，至其被逐（1146年）止。'),
           P(1146, 1177, 'Seniorate of Bolesław IV and Mieszko III', '博莱斯瓦夫四世与梅什科三世之长子领',
             'From Bolesław IV\'s seizure of Kraków (1146): Frederick I\'s campaign (1157), the return of Władysław\'s sons to Silesia (1163), Mieszko III\'s seniorate, until the revolt for Casimir II (1177).',
             '自博莱斯瓦夫四世夺取克拉科夫（1146年）起：腓特烈一世之远征（1157年），瓦迪斯瓦夫诸子返回西里西亚（1163年），梅什科三世之长子统治，至拥立卡齐米日二世之叛乱（1177年）止。'),
           P(1177, 1227, 'Casimir II and Leszek the White', '公正者卡齐米日二世与白莱谢克',
             'From Casimir II\'s accession (1177): the assembly of Łęczyca (1180), Mozgawa (1195), Leszek\'s wars with Mieszko III and Władysław III, Zawichost (1205), until Leszek\'s murder at Gąsawa (1227).',
             '自卡齐米日二世即位（1177年）起：文奇察会议（1180年），莫兹加瓦之战（1195年），莱谢克与梅什科三世及瓦迪斯瓦夫三世之争，扎维霍斯特之战（1205年），至莱谢克于加萨瓦遇害（1227年）止。'),
           P(1227, 1243, 'Contest for Kraków and the Mongol invasion', '克拉科夫之争与蒙古入侵',
             'From Gąsawa (1227): Władysław III, Konrad I and the Silesian Henries as dukes of Kraków, the Mongol invasion and Legnica (1241), until Bolesław V took Kraków (1243).',
             '自加萨瓦事件（1227年）起：瓦迪斯瓦夫三世、康拉德一世与西里西亚诸亨里克先后为克拉科夫公，蒙古入侵与莱格尼察之战（1241年），至博莱斯瓦夫五世取得克拉科夫（1243年）止。'),
           P(1243, 1279, 'Bolesław V the Chaste', '贞洁者博莱斯瓦夫五世',
             'From Bolesław V\'s recovery of Kraków (1243): the Mongol raid of 1259–1260, the town charter of Kraków (1257), the salt mines, until his death (1279).',
             '自博莱斯瓦夫五世收复克拉科夫（1243年）起：1259—1260年蒙古劫掠，克拉科夫建城特许状（1257年），盐矿，至其去世（1279年）止。'),
           P(1279, 1306, 'Leszek the Black, Henry Probus and the Bohemian kings', '黑莱谢克、亨里克四世与波希米亚诸王',
             'From Leszek the Black (1279): the Mongol raid of 1287, Henry IV Probus (1288), Przemysł II (1290), Wenceslaus II of Bohemia (1291) and his son, until Władysław I took Kraków (1306).',
             '自黑莱谢克（1279年）起：1287年蒙古劫掠，亨里克四世（1288年），普热梅斯瓦夫二世（1290年），波希米亚之瓦茨拉夫二世（1291年）及其子，至瓦迪斯瓦夫一世取得克拉科夫（1306年）止。'),
           P(1306, 1320, 'Władysław I the Elbow-high', '肘高者瓦迪斯瓦夫一世',
             'From Władysław I\'s entry into Kraków (1306): the loss of Pomerelia to the Teutonic Order (1308–1309), the revolt of Wójt Albert (1311–1312), Greater Poland (1314), until his coronation (1320).',
             '自瓦迪斯瓦夫一世入主克拉科夫（1306年）起：波美雷利亚失于条顿骑士团（1308—1309年），阿尔贝特市长之乱（1311—1312年），取大波兰（1314年），至其加冕（1320年）止。')],
          W + ';' + BEJ, 'S230 C041 add (R2 b)')
G_EN = ('S230 C042 (D7 a). Mieszko III the Old\'s share of the testament (1138), with Poznań; he added Gniezno and Kalisz (1181) and was high duke at Kraków (1173–1177, '
        '1191, 1198–1202). His son Władysław III Spindleshanks lost the duchy to his nephew Władysław Odonic (1229), whom Henry I the Bearded of Silesia displaced (1234–1239); '
        'Henry II ruled it to Legnica (1241). Odonic\'s sons Przemysł I and Bolesław the Pious recovered it; Bolesław issued the Statute of Kalisz (1264). Przemysł II united it '
        '(1279), took Pomerelia by the Treaty of Kępno (1282) and was crowned king at Gniezno (1295); after his murder (1296) Władysław I, Wenceslaus II of Bohemia (1300–1305) and '
        'Henry III of Głogów (1306–1309) and his sons contended for it. Ends 1314: Władysław I took it and united it with Kraków (D7 a). Kalisz (1193–1194, 1207–1229, 1247–1257) '
        'and Gniezno were shares within the line (recorded with the lesser duchies). Evidence tier A (I4 v1.24): first contemporary record 1138 (charters; Vincent Kadłubek, c. 1200).')
G_ZH = ('S230 C042（D7 a）。老梅什科三世依遗嘱（1138年）所得之份地，驻波兹南；1181年并入格涅兹诺与卡利什，并曾为克拉科夫大公（1173—1177、1191、1198—1202年）。其子瓦迪斯瓦夫三世失公国于其侄'
        '瓦迪斯瓦夫·奥东诺维茨（1229年），后者为西里西亚之大胡子亨里克一世所逐（1234—1239年）；亨里克二世统治至莱格尼察之战（1241年）。奥东诺维茨之子普热梅斯瓦夫一世与虔诚者博莱斯瓦夫收复之；'
        '博莱斯瓦夫颁布《卡利什法令》（1264年）。普热梅斯瓦夫二世统一之（1279年），依凯普诺条约取得波美雷利亚（1282年），1295年于格涅兹诺加冕为王；其遇害（1296年）后，瓦迪斯瓦夫一世、波希米亚之'
        '瓦茨拉夫二世（1300—1305年）及格沃古夫之亨里克三世（1306—1309年）与其诸子争夺之。止于1314年：瓦迪斯瓦夫一世取之并与克拉科夫合并（D7 a）。卡利什（1193—1194、1207—1229、1247—1257年）'
        '与格涅兹诺为家族内之份地（与次级诸公国一并记录）。证据等级A（I4 v1.24）：最早同时代记载为1138年（特许状；约1200年之文岑蒂·卡德乌贝克）。')
GPL = ADD({'evidence_tier': 'A', 'present_day_codes': 'POL', 'name_en': 'Duchy of Greater Poland', 'name_zh': '大波兰公国', 'enwiki': 'Duchy of Greater Poland', 'wikidata': 'Q1515009',
           'founder_en': 'Mieszko III the Old', 'founder_zh': '老梅什科三世', 'lineage_id': ''},
          [SP(1138, 1314, W + ';' + BEJ + ';' + JUREK96, G_EN, G_ZH)],
          [P(1138, 1202, 'Mieszko III the Old', '老梅什科三世',
             'From the testament (1138): Mieszko III\'s seniorate at Kraków (1173–1177), his expulsion by Odon (1179) and return (1181), Gniezno and Kalisz, until his death (1202).',
             '自遗嘱（1138年）起：梅什科三世于克拉科夫之长子统治（1173—1177年），为奥东所逐（1179年）及复归（1181年），格涅兹诺与卡利什，至其去世（1202年）止。'),
           P(1202, 1241, 'Władysław III, Odonic and the Silesian dukes', '瓦迪斯瓦夫三世、奥东诺维茨与西里西亚诸公',
             'From Władysław III Spindleshanks (1202): the rising of Władysław Odonic, Odonic\'s rule (1229), Henry I\'s and Henry II\'s occupation, until Legnica (1241).',
             '自瓦迪斯瓦夫三世（1202年）起：瓦迪斯瓦夫·奥东诺维茨起事，奥东诺维茨统治（1229年），亨里克一世与亨里克二世占据，至莱格尼察之战（1241年）止。'),
           P(1241, 1279, 'Przemysł I and Bolesław the Pious', '普热梅斯瓦夫一世与虔诚者博莱斯瓦夫',
             'From Odonic\'s sons\' recovery (1241): the division of 1247, the wars with Brandenburg over Santok, the Statute of Kalisz (1264), until Bolesław\'s death (1279).',
             '自奥东诺维茨诸子收复（1241年）起：1247年分治，与勃兰登堡争夺桑托克之战，《卡利什法令》（1264年），至博莱斯瓦夫去世（1279年）止。'),
           P(1279, 1296, 'Przemysł II', '普热梅斯瓦夫二世',
             'From Przemysł II\'s union of Greater Poland (1279): Kraków (1290–1291), the Treaty of Kępno and Pomerelia (1282, 1294), the coronation at Gniezno (1295), until his murder (1296).',
             '自普热梅斯瓦夫二世统一大波兰（1279年）起：克拉科夫（1290—1291年），凯普诺条约与波美雷利亚（1282、1294年），格涅兹诺加冕（1295年），至其遇害（1296年）止。'),
           P(1296, 1314, 'Contest for Greater Poland', '大波兰之争',
             'From Przemysł II\'s murder (1296): Władysław I and Henry of Głogów, Wenceslaus II\'s rule and coronation (1300), Henry and his sons (1306–1314), until Władysław I took it (1314).',
             '自普热梅斯瓦夫二世遇害（1296年）起：瓦迪斯瓦夫一世与格沃古夫之亨里克，瓦茨拉夫二世之统治与加冕（1300年），亨里克及其诸子（1306—1314年），至瓦迪斯瓦夫一世取之（1314年）止。')],
          W + ';' + JUREK96, 'S230 C042 add (R2 b; D7 a)')
M_EN = ('S230 C043 (D1 a). Bolesław IV the Curly\'s share of the testament (1138), with Płock and Kuyavia; it passed to his son Leszek (1173–1186), to Casimir II and to '
        'Casimir\'s son Konrad I (1194/1200–1247), who called in the Teutonic Order against the Prussians (1226–1230), gave Kuyavia to his son Casimir (1233; a duchy of its own '
        'under D2 a) and was twice duke of Kraków. Siemowit I (1248), Konrad II at Czersk and Bolesław II at Płock (1262/1275–1313) followed; Bolesław II\'s sons divided it (1313: '
        'Rawa, Czersk–Warsaw and Płock), and the Płock line did homage to John of Bohemia (1329). The duchy stayed outside the kingdom of 1320 with its own wars and treaties. '
        'Ends 1351: Siemowit III and Casimir I did homage to Casimir III (13 September 1351) and Płock reverted to the crown (D1 a); the fief lapsed on the king\'s death (1370) '
        'and was renewed in 1388, and the duchy was incorporated on the extinction of the Masovian Piasts (recorded i5_v3). Nominal end: 1526 (the death of Janusz III and the '
        'incorporation into the crown). Evidence tier A (I4 v1.24): first contemporary record 1138 (charters).')
M_ZH = ('S230 C043（D1 a）。卷发者博莱斯瓦夫四世依遗嘱（1138年）所得之份地，含普沃茨克与库亚维；传其子莱谢克（1173—1186年）、卡齐米日二世及其子康拉德一世（1194/1200—1247年）——后者召条顿骑士团'
        '讨伐普鲁士人（1226—1230年），以库亚维授其子卡齐米日（1233年；依D2 a另为一公国），两度为克拉科夫公。其后为谢莫维特一世（1248年）、驻切尔斯克之康拉德二世与驻普沃茨克之博莱斯瓦夫二世'
        '（1262/1275—1313年）；博莱斯瓦夫二世诸子分治之（1313年：拉瓦、切尔斯克—华沙与普沃茨克），普沃茨克一系向波希米亚之约翰效忠（1329年）。公国处于1320年王国之外，自有战事与条约。'
        '止于1351年：谢莫维特三世与卡齐米日一世向卡齐米日三世效忠（1351年9月13日），普沃茨克归于王室（D1 a）；此封建关系于国王去世（1370年）时失效，1388年重建，公国于马佐夫舍皮雅斯特绝嗣时'
        '并入王室（记为i5_v3）。名义终止：1526年（雅努什三世去世，公国并入王室）。证据等级A（I4 v1.24）：最早同时代记载为1138年（特许状）。')
MAS = ADD({'evidence_tier': 'A', 'present_day_codes': 'POL', 'name_en': 'Duchy of Masovia', 'name_zh': '马佐夫舍公国', 'enwiki': 'Duchy of Masovia', 'wikidata': 'Q2361927',
           'founder_en': 'Bolesław IV the Curly', 'founder_zh': '卷发者博莱斯瓦夫四世', 'lineage_id': ''},
          [SP(1138, 1351, W + ';' + KMW93 + ';' + UKSW51, M_EN, M_ZH)],
          [P(1138, 1194, 'Bolesław IV and his heirs', '博莱斯瓦夫四世及其继承者',
             'From the testament (1138): Bolesław IV\'s seniorate at Kraków (1146–1173), Frederick I\'s campaign (1157), Leszek\'s minority and Casimir II, until Casimir\'s death (1194).',
             '自遗嘱（1138年）起：博莱斯瓦夫四世于克拉科夫之长子统治（1146—1173年），腓特烈一世之远征（1157年），莱谢克幼年及卡齐米日二世，至卡齐米日去世（1194年）止。'),
           P(1194, 1247, 'Konrad I', '康拉德一世',
             'From the succession of Casimir II\'s sons (1194): Konrad I\'s Prussian wars, the call to the Teutonic Order (1226–1230), Kuyavia\'s grant to Casimir (1233), his rule at Kraków, until his death (1247).',
             '自卡齐米日二世诸子继位（1194年）起：康拉德一世之普鲁士战事，召条顿骑士团（1226—1230年），以库亚维授卡齐米日（1233年），统治克拉科夫，至其去世（1247年）止。'),
           P(1247, 1313, 'Siemowit I and his sons', '谢莫维特一世及其诸子',
             'From Konrad I\'s death (1247): Siemowit I, the Lithuanian raids, Konrad II at Czersk and Bolesław II at Płock, until Bolesław II\'s death (1313).',
             '自康拉德一世去世（1247年）起：谢莫维特一世，立陶宛人之劫掠，驻切尔斯克之康拉德二世与驻普沃茨克之博莱斯瓦夫二世，至博莱斯瓦夫二世去世（1313年）止。'),
           P(1313, 1351, 'Partition among Bolesław II\'s sons', '博莱斯瓦夫二世诸子之分治',
             'From the partition of 1313: Rawa, Czersk–Warsaw and Płock, Płock\'s homage to Bohemia (1329), Siemowit III\'s reunion, until the homage to Casimir III (1351).',
             '自1313年分治起：拉瓦、切尔斯克—华沙与普沃茨克，普沃茨克向波希米亚效忠（1329年），谢莫维特三世之统一，至向卡齐米日三世效忠（1351年）止。')],
          W + ';' + KMW93, 'S230 C043 add (R2 b; D1 a: to 1351)')
S_EN = ('S230 C044 (D3 a). Władysław II the Exile\'s share of the testament (1138), held with the seniorate and after his expulsion by Bolesław IV as high duke. Frederick I\'s '
        'campaign of 1157 forced Bolesław to restore it to Władysław\'s sons (1163): Bolesław I the Tall at Wrocław, his brother Mieszko Tanglefoot at Racibórz (1172; Upper '
        'Silesia, a duchy of its own under D2 a). Henry I the Bearded (1201–1238) and Henry II the Pious (1238–1241) were the strongest Piast princes, dukes also of Kraków and '
        'Greater Poland; Henry II fell at Legnica (1241). Bolesław II the Bald\'s brothers took Wrocław at the partition of 1248 (Legnica and Głogów duchies of their own under '
        'D2 a); Henry IV Probus (1270–1290) ruled Wrocław and Kraków; Henry V of Legnica (1290) and his son Henry VI the Good (1296) followed, under guardianship to 1311. The share '
        'with the seat of Wrocław continues the duchy at each partition (D2 a). Ends 1327: Henry VI did homage to John of Bohemia and made him his heir (6 April 1327). Nominal start: '
        '1138 (Władysław II\'s share of the testament). Nominal end: 1335 (Henry VI\'s death and Bohemian succession; Casimir III\'s renunciation at Trenčín). Evidence tier A (I4 v1.24): '
        'first contemporary record 1163 (charters; Vincent Kadłubek).')
S_ZH = ('S230 C044（D3 a）。流亡者瓦迪斯瓦夫二世依遗嘱（1138年）所得之份地，与长子领同为其所领，其被逐后由大公博莱斯瓦夫四世领有。腓特烈一世1157年之远征迫使博莱斯瓦夫将其还予瓦迪斯瓦夫诸子'
        '（1163年）：高个子博莱斯瓦夫一世驻弗罗茨瓦夫，其弟乱腿者梅什科驻拉齐布日（1172年；上西里西亚，依D2 a另为一公国）。大胡子亨里克一世（1201—1238年）与虔诚者亨里克二世（1238—1241年）'
        '为皮雅斯特诸侯中最强者，兼为克拉科夫与大波兰之公；亨里克二世战死于莱格尼察（1241年）。秃头博莱斯瓦夫二世之诸弟于1248年分割中取得弗罗茨瓦夫（莱格尼察与格沃古夫依D2 a另为公国）；'
        '亨里克四世（1270—1290年）统治弗罗茨瓦夫与克拉科夫；其后为莱格尼察之胖子亨里克五世（1290年）及其子善良者亨里克六世（1296年），1311年前受监护。每次分割时，持弗罗茨瓦夫驻地之份地延续公国'
        '（D2 a）。止于1327年：亨里克六世向波希米亚之约翰效忠并立其为继承人（1327年4月6日）。名义起始：1138年（瓦迪斯瓦夫二世依遗嘱所得之份地）。名义终止：1335年（亨里克六世去世，'
        '波希米亚继承；卡齐米日三世于特伦钦放弃）。证据等级A（I4 v1.24）：最早同时代记载为1163年（特许状；文岑蒂·卡德乌贝克）。')
SIL = ADD({'evidence_tier': 'A', 'present_day_codes': 'POL;CZE', 'name_en': 'Duchy of Silesia', 'name_zh': '西里西亚公国', 'enwiki': 'Duchy of Silesia', 'wikidata': 'Q568638',
           'founder_en': 'Bolesław I the Tall', 'founder_zh': '高个子博莱斯瓦夫一世', 'lineage_id': ''},
          [SP(1163, 1327, W + ';' + PTAK27 + ';' + ZDP35, S_EN, S_ZH)],
          [P(1163, 1201, 'Bolesław I the Tall', '高个子博莱斯瓦夫一世',
             'From the return of Władysław II\'s sons (1163): the partition with Mieszko Tanglefoot (1172), Jarosław\'s Opole and Konrad\'s Głogów, until Bolesław I\'s death (1201).',
             '自瓦迪斯瓦夫二世诸子返回（1163年）起：与乱腿者梅什科分治（1172年），雅罗斯瓦夫之奥波莱与康拉德之格沃古夫，至博莱斯瓦夫一世去世（1201年）止。'),
           P(1201, 1241, 'Henry I the Bearded and Henry II the Pious', '大胡子亨里克一世与虔诚者亨里克二世',
             'From Henry I\'s accession (1201): German settlement and town charters, Lubusz, Kraków (1232) and Greater Poland, Henry II, until the Mongol victory at Legnica (1241).',
             '自亨里克一世即位（1201年）起：德意志移民与城市特许状，卢布什，克拉科夫（1232年）与大波兰，亨里克二世，至蒙古人于莱格尼察获胜（1241年）止。'),
           P(1241, 1290, 'Partitions and Henry IV Probus', '分割与亨里克四世',
             'From Legnica (1241): Bolesław II the Bald, the partition of 1248, Henry III the White and Archbishop Władysław, Henry IV Probus at Wrocław and Kraków (1288), until his death (1290).',
             '自莱格尼察之战（1241年）起：秃头博莱斯瓦夫二世，1248年分割，白亨里克三世与瓦迪斯瓦夫大主教，亨里克四世统治弗罗茨瓦夫与克拉科夫（1288年），至其去世（1290年）止。'),
           P(1290, 1327, 'Henry V and Henry VI', '亨里克五世与亨里克六世',
             'From Henry V of Legnica\'s accession at Wrocław (1290): the losses to Bolko I and Bohemia, Henry VI\'s guardians, the partition with Legnica–Brzeg (1311), until the homage to John of Bohemia (1327).',
             '自莱格尼察之亨里克五世于弗罗茨瓦夫即位（1290年）起：失地于博尔科一世与波希米亚，亨里克六世之监护人，与莱格尼察—布热格分治（1311年），至向波希米亚之约翰效忠（1327年）止。')],
          W + ';' + PTAK27, 'S230 C044 add (R2 b; D3 a: from 1163)')

U_EN = ('S230 C053 (D2 a). Mieszko Tanglefoot, Władysław II\'s second son, received Racibórz at the partition of 1172 (Rajman: duke from 1173), Casimir II added the '
        'Lesser Polish castellanies of Bytom and Oświęcim (1177), and Mieszko took Opole on Jarosław\'s death (1202), creating the Duchy of Opole and Racibórz; he seized Kraków '
        '(1210–1211). His son Casimir I (1211–1230), Mieszko II the Fat (1230–1246, under Henry I\'s guardianship to c. 1238) and Władysław of Opole (1246–1281), who fought in the '
        'wars of Ottokar II and Rudolf of Habsburg and for Kraków, ruled it as a line of its own. Ends 1281: Władysław\'s four sons divided it (Opole, Racibórz, Bytom, Cieszyn; '
        'recorded, X0934). Evidence tier A (I4 v1.24): first contemporary record 1177 (Mieszko as "the younger duke" in a charter; the Kraków chapter annals).')
U_ZH = ('S230 C053（D2 a）。瓦迪斯瓦夫二世次子乱腿者梅什科于1172年分割中得拉齐布日（拉伊曼：1173年起为公），卡齐米日二世增予小波兰之比托姆与奥斯维辛堡区（1177年），梅什科于雅罗斯瓦夫死后取奥波莱'
        '（1202年），建奥波莱和拉齐布日公国；其曾夺取克拉科夫（1210—1211年）。其子卡齐米日一世（1211—1230年）、胖子梅什科二世（1230—1246年，约1238年前受亨里克一世监护）与奥波莱的瓦迪斯瓦夫'
        '（1246—1281年）——后者参与奥托卡二世与哈布斯堡的鲁道夫之战并争夺克拉科夫——以自有一系统治之。止于1281年：瓦迪斯瓦夫四子分之（奥波莱、拉齐布日、比托姆、切申；记录，X0934）。'
        '证据等级A（I4 v1.24）：最早同时代记载为1177年（特许状称梅什科为“年轻之公”；克拉科夫主教座堂编年史）。')
UPS = ADD({'evidence_tier': 'A', 'present_day_codes': 'POL;CZE', 'name_en': 'Duchy of Opole and Racibórz', 'name_zh': '奥波莱和拉齐布日公国', 'enwiki': 'Duchy of Opole and Racibórz',
           'wikidata': 'Q5311376', 'founder_en': 'Mieszko IV Tanglefoot', 'founder_zh': '乱腿者梅什科四世', 'lineage_id': ''},
          [SP(1172, 1281, W + ';' + RAJ96 + ';' + WSN81, U_EN, U_ZH, sp='circa')],
          [P(1172, 1230, 'Mieszko Tanglefoot and Casimir I', '乱腿者梅什科与卡齐米日一世',
             'From the partition of Silesia (1172): the Lesser Polish castellanies (1177), the union with Opole (1202), Mieszko\'s seizure of Kraków (1210–1211), Casimir I, until his death (1230).',
             '自西里西亚分割（1172年）起：小波兰诸堡区（1177年），与奥波莱合并（1202年），梅什科夺取克拉科夫（1210—1211年），卡齐米日一世，至其去世（1230年）止。'),
           P(1230, 1281, 'Mieszko II the Fat and Władysław of Opole', '胖子梅什科二世与奥波莱的瓦迪斯瓦夫',
             'From Casimir I\'s death (1230): Viola\'s and Henry I\'s guardianship, the Mongol invasion (1241), Władysław\'s wars with Bohemia and for Kraków, until his death (1281).',
             '自卡齐米日一世去世（1230年）起：维奥拉与亨里克一世之监护，蒙古入侵（1241年），瓦迪斯瓦夫与波希米亚之战及争夺克拉科夫，至其去世（1281年）止。')],
          W + ';' + RAJ96, 'S230 C053 test (D2 a: a polity 1172–1281)')
L_EN = ('S230 C053 (D2 a). At the partition of Henry II\'s inheritance (1248) the eldest son, Bolesław II the Bald, took Legnica, ceding Głogów to his brother Konrad (1251). '
        'He sold Lubusz to Brandenburg (1249), fought his brothers and the Wrocław dukes, captured Henry IV Probus (1277) and won at Stolec (1277); his son Henry V the Fat '
        'followed (1278), leaving Jawor to his brothers Bolko and Bernard (D2 a: Świdnica–Jawor). Ends 1290: Henry V succeeded Henry IV at Wrocław and united Legnica with the '
        'Duchy of Silesia; the Legnica–Brzeg duchies divided off in 1311 did homage to Bohemia in 1329 (recorded, X0935). Nominal end: 1675 (the extinction of the Legnica Piasts). '
        'Evidence tier A (I4 v1.24): first contemporary record 1248 (charters).')
L_ZH = ('S230 C053（D2 a）。亨里克二世遗产分割时（1248年），长子秃头博莱斯瓦夫二世取莱格尼察，并将格沃古夫让予其弟康拉德（1251年）。其将卢布什售予勃兰登堡（1249年），与诸弟及弗罗茨瓦夫诸公交战，'
        '俘亨里克四世（1277年）并于斯托莱茨获胜（1277年）；其子胖子亨里克五世继之（1278年），以亚沃尔予其弟博尔科与伯纳德（D2 a：希维德尼察—亚沃尔）。止于1290年：亨里克五世继亨里克四世为弗罗茨瓦夫公，'
        '将莱格尼察与西里西亚公国合一；1311年分出之莱格尼察—布热格诸公国于1329年向波希米亚效忠（记录，X0935）。名义终止：1675年（莱格尼察皮雅斯特绝嗣）。证据等级A（I4 v1.24）：最早同时代记载为1248年（特许状）。')
LEG = ADD({'evidence_tier': 'A', 'present_day_codes': 'POL', 'name_en': 'Duchy of Legnica', 'name_zh': '莱格尼察公国', 'enwiki': 'Duchy of Legnica', 'wikidata': 'Q570740',
           'founder_en': 'Bolesław II the Bald', 'founder_zh': '秃头博莱斯瓦夫二世', 'lineage_id': ''},
          [SP(1248, 1290, W + ';' + PTAK27, L_EN, L_ZH)],
          [P(1248, 1290, 'Bolesław II the Bald and Henry V the Fat', '秃头博莱斯瓦夫二世与胖子亨里克五世',
             'From the partition of 1248: the sale of Lubusz (1249), the wars with Wrocław and the battle of Stolec (1277), Henry V (1278), until his accession at Wrocław (1290).',
             '自1248年分割起：出售卢布什（1249年），与弗罗茨瓦夫之战及斯托莱茨之战（1277年），亨里克五世（1278年），至其于弗罗茨瓦夫即位（1290年）止。')],
          W + ';' + PTAK27, 'S230 C053 test (D2 a: a polity 1248–1290)')
GL_EN = ('S230 C053 (D2 a). Konrad I, Henry II\'s fourth son, forced his brother Bolesław II to cede Głogów (1251) and ruled it to 1274; his son Henry III of Głogów '
         '(1274–1309) took Ścinawa and Żagań, claimed Kraków and Greater Poland as "heir of the Kingdom of Poland", occupied southern Greater Poland after Przemysł II\'s murder '
         '(1296) and ruled most of it (1306–1309). At the partition among his sons (1312) the seat of Głogów stayed with their mother Matilda and from 1318 with Przemko II, who was '
         'still a free duke in 1330; Żagań, Oleśnica and Ścinawa did homage to Bohemia in 1329 (recorded, X0935). Ends 1331: on Przemko II\'s death John of Bohemia took Głogów. '
         'Evidence tier A (I4 v1.24): first contemporary record 1251 (charters).')
GL_ZH = ('S230 C053（D2 a）。亨里克二世四子康拉德一世迫其兄博莱斯瓦夫二世让出格沃古夫（1251年），统治至1274年；其子格沃古夫的亨里克三世（1274—1309年）取希齐纳瓦与扎甘，以“波兰王国继承人”自居争夺'
         '克拉科夫与大波兰，于普热梅斯瓦夫二世遇害后（1296年）占据大波兰南部，并统治其大部（1306—1309年）。其诸子分治时（1312年），格沃古夫驻地归其母玛蒂尔达，1318年起归普热姆科二世，后者至1330年'
         '仍为自由之公；扎甘、奥莱希尼察与希齐纳瓦于1329年向波希米亚效忠（记录，X0935）。止于1331年：普热姆科二世去世，波希米亚之约翰取格沃古夫。证据等级A（I4 v1.24）：最早同时代记载为1251年（特许状）。')
GLO = ADD({'evidence_tier': 'A', 'present_day_codes': 'POL', 'name_en': 'Duchy of Głogów', 'name_zh': '格沃古夫公国', 'enwiki': 'Duchy of Głogów', 'wikidata': 'Q684501',
           'founder_en': 'Konrad I of Głogów', 'founder_zh': '格沃古夫的康拉德一世', 'lineage_id': ''},
          [SP(1251, 1331, W + ';' + PTAK30 + ';' + JUREK96, GL_EN, GL_ZH)],
          [P(1251, 1274, 'Konrad I', '康拉德一世',
             'From Konrad I\'s seizure of Głogów (1251): the wars with Bolesław II and Brandenburg, the town charters, until his death (1274).', '自康拉德一世取得格沃古夫（1251年）起：与博莱斯瓦夫二世及勃兰登堡之战，城市特许状，至其去世（1274年）止。'),
           P(1274, 1309, 'Henry III of Głogów', '格沃古夫的亨里克三世',
             'From Henry III\'s accession (1274): Ścinawa and Żagań, the claim to Kraków (1290), the occupation of Greater Poland (1296, 1306), until his death (1309).',
             '自亨里克三世即位（1274年）起：希齐纳瓦与扎甘，争夺克拉科夫（1290年），占据大波兰（1296、1306年），至其去世（1309年）止。'),
           P(1309, 1331, 'Henry III\'s sons and Przemko II', '亨里克三世诸子与普热姆科二世',
             'From Henry III\'s death (1309): the loss of Greater Poland (1314), the partition of 1312, Matilda and Przemko II at Głogów, until Przemko\'s death and the Bohemian seizure (1331).',
             '自亨里克三世去世（1309年）起：失去大波兰（1314年），1312年分治，玛蒂尔达与普热姆科二世统治格沃古夫，至普热姆科去世及波希米亚夺取（1331年）止。')],
          W + ';' + PTAK30, 'S230 C053 test (D2 a: a polity 1251–1331)')
J_EN = ('S230 C053 (D2 a). Henry V\'s brothers Bolko I the Strict and Bernard received Jawor at their father Bolesław II\'s death (1278; the share was formed in 1274); '
        'Bolko I took Świdnica, Ziębice and Strzelin (1290–1291), was guardian of Wrocław (1296–1301) and built a fortress line against Bohemia. His sons ruled jointly under '
        'Hermann of Brandenburg (1301–1305) and divided the duchy (1312): Bernard and from 1326 his son Bolko II the Small at Świdnica, Henry I at Jawor (to 1346), Bolko at '
        'Ziebice (homage to Bohemia 1336). The Świdnica dukes never did homage to the Luxembourgs; Bolko II reunited Jawor (1346), held Lusatian and other lands and agreed the '
        'Bohemian succession by the marriage of his niece Anna to Charles IV (1353). Ends 1368 with Bolko II, the last independent Piast duke in Silesia. Nominal end: 1392 '
        '(the death of his widow Agnes and the passage to Bohemia). Evidence tier A (I4 v1.24): first contemporary record 1278 (charters).')
J_ZH = ('S230 C053（D2 a）。亨里克五世之弟严厉者博尔科一世与伯纳德于其父博莱斯瓦夫二世去世时（1278年；该份地成于1274年）得亚沃尔；博尔科一世取希维德尼察、津比采与斯切林（1290—1291年），'
        '为弗罗茨瓦夫之监护人（1296—1301年），并筑防线以御波希米亚。其诸子在勃兰登堡的赫尔曼监护下共治（1301—1305年），1312年分治：伯纳德及1326年起其子小博尔科二世驻希维德尼察，亨里克一世驻亚沃尔'
        '（至1346年），博尔科驻津比采（1336年向波希米亚效忠）。希维德尼察诸公从未向卢森堡家族效忠；博尔科二世复合亚沃尔（1346年），领有卢萨蒂亚等地，并以其侄女安娜嫁查理四世约定波希米亚继承'
        '（1353年）。止于1368年博尔科二世去世，其为西里西亚最后一位独立之皮雅斯特公。名义终止：1392年（其遗孀阿格尼丝去世，公国归波希米亚）。证据等级A（I4 v1.24）：最早同时代记载为1278年（特许状）。')
JAW = ADD({'evidence_tier': 'A', 'present_day_codes': 'POL', 'name_en': 'Duchy of Świdnica–Jawor', 'name_zh': '希维德尼察—亚沃尔公国', 'enwiki': 'Duchy of Jawor', 'wikidata': 'Q561204',
           'founder_en': 'Bolko I the Strict', 'founder_zh': '严厉者博尔科一世', 'lineage_id': ''},
          [SP(1278, 1368, W + ';' + KLEM21, J_EN, J_ZH)],
          [P(1278, 1301, 'Bolko I the Strict', '严厉者博尔科一世',
             'From the death of Bolesław II (1278): Bolko I at Jawor and from 1291 Świdnica, his guardianship of Wrocław (1296–1301), until his death (1301).',
             '自博莱斯瓦夫二世去世（1278年）起：博尔科一世驻亚沃尔、1291年起驻希维德尼察，监护弗罗茨瓦夫（1296—1301年），至其去世（1301年）止。'),
           P(1301, 1326, 'Bernard of Świdnica and Henry I of Jawor', '希维德尼察的伯纳德与亚沃尔的亨里克一世',
             'From Bolko I\'s death (1301): the Brandenburg guardianship, the partition of 1312, Henry I in Upper Lusatia (1319–1329), until Bernard\'s death (1326).',
             '自博尔科一世去世（1301年）起：勃兰登堡之监护，1312年分治，亨里克一世领上卢萨蒂亚（1319—1329年），至伯纳德去世（1326年）止。'),
           P(1326, 1368, 'Bolko II the Small', '小博尔科二世',
             'From Bolko II\'s accession (1326): the refusal of homage and John of Bohemia\'s siege (1345), the reunion with Jawor (1346), the succession treaty of 1353, until his death (1368).',
             '自博尔科二世即位（1326年）起：拒绝效忠及波希米亚之约翰之围攻（1345年），复合亚沃尔（1346年），1353年继承条约，至其去世（1368年）止。')],
          W + ';' + KLEM21, 'S230 C053 test (D2 a: a polity 1278–1368)')
KU_EN = ('S230 C048 (D2 a). Konrad I of Masovia gave Kuyavia to his second son Casimir I as a hereditary duchy (1233; Balzer and Powierski date the grant to 1230–1231); '
         'Casimir added Łęczyca and Sieradz on his father\'s death (1247), fought Bolesław the Pious over Ląd (1247–1261) and Świętopełk II, and died in 1267. At the partition '
         'among his sons the seat of Inowrocław passed to Ziemomysł (1267–1287) and his sons Leszek, Przemysł and Casimir, under their mother Salomea to 1294; Brześć, Łęczyca, '
         'Sieradz and Dobrzyń were shares of Władysław I and his brothers (recorded, X0933). Ends 1320: the Inowrocław dukes, nephews of Władysław I, supported him from 1306 and '
         'held their duchies as fiefs of the restored kingdom (recorded S230, X0897). Evidence tier A (I4 v1.24): first contemporary record 1233 (Casimir\'s charter for the '
         'Teutonic Order, 6 January 1233).')
KU_ZH = ('S230 C048（D2 a）。马佐夫舍之康拉德一世以库亚维授其次子卡齐米日一世为世袭公国（1233年；巴尔策与波维尔斯基定于1230—1231年）；卡齐米日于其父去世时（1247年）并入文奇察与谢拉兹，'
         '与虔诚者博莱斯瓦夫争夺翁德（1247—1261年）并与希维托佩乌克二世交战，1267年去世。其诸子分治时，伊诺弗罗茨瓦夫驻地归谢莫米斯尔（1267—1287年）及其子莱谢克、普热梅斯瓦夫与卡齐米日，'
         '1294年前由其母萨洛梅亚监护；布热希奇、文奇察、谢拉兹与多布任为瓦迪斯瓦夫一世及其诸兄弟之份地（记录，X0933）。止于1320年：伊诺弗罗茨瓦夫诸公为瓦迪斯瓦夫一世之侄，1306年起支持之，'
         '并以其公国为复兴王国之封地（S230已记录，X0897）。证据等级A（I4 v1.24）：最早同时代记载为1233年（卡齐米日致条顿骑士团之特许状，1233年1月6日）。')
KUY = ADD({'evidence_tier': 'A', 'present_day_codes': 'POL', 'name_en': 'Duchy of Kuyavia', 'name_zh': '库亚维公国', 'enwiki': 'Duchy of Kuyavia', 'wikidata': 'Q11750543',
           'founder_en': 'Casimir I of Kuyavia', 'founder_zh': '库亚维的卡齐米日一世', 'lineage_id': ''},
          [SP(1233, 1320, W + ';' + AGAD, KU_EN, KU_ZH)],
          [P(1233, 1267, 'Casimir I of Kuyavia', '库亚维的卡齐米日一世',
             'From Konrad I\'s grant (1233): Łęczyca and Sieradz (1247), the wars over Ląd and with Pomerelia and the Teutonic Order, until Casimir\'s death (1267).',
             '自康拉德一世之授予（1233年）起：文奇察与谢拉兹（1247年），争夺翁德及与波美雷利亚和条顿骑士团之战，至卡齐米日去世（1267年）止。'),
           P(1267, 1320, 'Ziemomysł and the Inowrocław line', '谢莫米斯尔与伊诺弗罗茨瓦夫一系',
             'From the partition of 1267: Ziemomysł at Inowrocław, Salomea\'s guardianship of his sons (1287–1294), the alliance with Władysław I (1306), until the kingdom of 1320.',
             '自1267年分治起：谢莫米斯尔驻伊诺弗罗茨瓦夫，萨洛梅亚监护其诸子（1287—1294年），与瓦迪斯瓦夫一世结盟（1306年），至1320年之王国止。')],
          W + ';' + AGAD, 'S230 C048 test (D2 a: a polity 1233–1320)')
PM_EN = ('S230 C046 (D6 a). The Samborides governed Pomerelia for the Polish dukes from Gdańsk (Sobiesław, Sambor I, Mestwin I, who was a Danish vassal 1210–1211). Świętopełk II, '
         'governor from c. 1215–1220, styled himself duke from 1227, when he joined in the ambush at Gąsawa that killed Leszek the White, and ruled Pomerelia as an independent '
         'duchy: Lübeck law for Gdańsk, wars with his brothers Sambor II and Ratibor, the Teutonic Order (1242–1253; Treaty of Christburg, 1249), the Pomeranian Griffins and '
         'Kuyavia. His sons Wartislaw II and Mestwin II fought each other (1266–1271), Mestwin with Brandenburg help; by the Treaty of Kępno (15 February 1282) he made Przemysł II of '
         'Greater Poland his heir and suzerain while keeping the rule. Ends 1294: Mestwin II died and Przemysł II took direct rule (D6 a). Nominal start: c. 1155 (the Samboride '
         'governors). Nominal end: 1282 (the Treaty of Kępno). A separate house outside the Piast lines (S230). Evidence tier A (I4 v1.24): first contemporary record 1227 (charters).')
PM_ZH = ('S230 C046（D6 a）。桑博尔家族自格但斯克为波兰诸公治理波美雷利亚（索别斯瓦夫、桑博尔一世、梅斯特温一世——后者1210—1211年为丹麦附庸）。约1215—1220年起为总督之希维托佩乌克二世自1227年'
         '称公——是年其参与加萨瓦伏击，杀白莱谢克——并以波美雷利亚为独立公国统治之：授格但斯克以吕贝克法，与其弟桑博尔二世及拉蒂博尔、条顿骑士团（1242—1253年；1249年克里斯特堡条约）、'
         '波美拉尼亚格里芬家族及库亚维交战。其子瓦尔齐斯瓦夫二世与梅斯特温二世相争（1266—1271年），梅斯特温借勃兰登堡之助；依凯普诺条约（1282年2月15日），其立大波兰之普热梅斯瓦夫二世为继承人与宗主，'
         '而自保统治。止于1294年：梅斯特温二世去世，普热梅斯瓦夫二世直接统治（D6 a）。名义起始：约1155年（桑博尔家族之总督）。名义终止：1282年（凯普诺条约）。皮雅斯特诸系以外之家族（S230）。'
         '证据等级A（I4 v1.24）：最早同时代记载为1227年（特许状）。')
PMR = ADD({'evidence_tier': 'A', 'present_day_codes': 'POL', 'name_en': 'Duchy of Pomerelia', 'name_zh': '波美雷利亚公国', 'enwiki': 'Duchy of Pomerelia', 'wikidata': 'Q107657892',
           'founder_en': 'Świętopełk II', 'founder_zh': '希维托佩乌克二世', 'lineage_id': ''},
          [SP(1227, 1294, W + ';' + GAPS + ';' + SMOL16, PM_EN, PM_ZH)],
          [P(1227, 1266, 'Świętopełk II', '希维托佩乌克二世',
             'From the ducal title and Gąsawa (1227): the wars with his brothers, the Teutonic Order (1242–1253) and the Griffins, until his death (1266).', '自称公及加萨瓦事件（1227年）起：与其诸弟、条顿骑士团（1242—1253年）及格里芬家族之战，至其去世（1266年）止。'),
           P(1266, 1294, 'Mestwin II', '梅斯特温二世',
             'From Świętopełk II\'s death (1266): the war of his sons, Brandenburg in Gdańsk (1271–1272), the Treaty of Kępno (1282), until Mestwin II\'s death (1294).',
             '自希维托佩乌克二世去世（1266年）起：其诸子之战，勃兰登堡占据格但斯克（1271—1272年），凯普诺条约（1282年），至梅斯特温二世去世（1294年）止。')],
          W + ';' + GAPS, 'S230 C046 add (D6 a: to 1294)')
PO2_EN = ('S230 C040 (D4 a). Wartislaw I of the Griffin house did homage and paid tribute to Bolesław III (1121–1122) and accepted Otto of Bamberg\'s missions (1124, 1128); his '
          'brother Ratibor I (c. 1135–1156) and his sons Bogislaw I and Casimir I ruled Pomerania from Szczecin and Demmin after Bolesław\'s death (1138) between the Polish high dukes, '
          'Albert the Bear, Henry the Lion and Denmark, with their own wars (the Wendish Crusade, 1147; Danish wars). Defeated at Verchen (1164) beside Pribislav of the Obotrites, '
          'they held their land of Henry the Lion (formal vassalage is disputed) and joined the Danes against Arkona (1168). Ends 1181: Frederick I enfeoffed Bogislaw I as duke of '
          'Slavia at Lübeck, making Pomerania a principality of the Empire, cut by the HRE filter (R1 a; recorded, X0932). Nominal start: c. 1121 (Wartislaw I\'s homage to Bolesław III). '
          'Nominal end: 1637 (the extinction of the Griffins). Evidence tier A (I4 v1.24): first contemporary record 1124 (the lives of Otto of Bamberg by Ebo and Herbord).')
PO2_ZH = ('S230 C040（D4 a）。格里芬家族之瓦尔齐斯瓦夫一世向博莱斯瓦夫三世效忠并纳贡（1121—1122年），接纳班贝格的奥托之传教（1124、1128年）；其弟拉蒂博尔一世（约1135—1156年）及其子波吉斯瓦夫一世与'
          '卡齐米日一世，于博莱斯瓦夫去世后（1138年）驻什切青与代明统治波美拉尼亚，周旋于波兰大公、大熊阿尔布雷希特、狮子亨利与丹麦之间，自有战事（文德十字军，1147年；对丹麦之战）。'
          '与奥博德里特之普里比斯拉夫并肩于韦尔兴战败（1164年）后，以其地受狮子亨利（正式附庸关系有争议），并随丹麦人攻阿尔科纳（1168年）。止于1181年：腓特烈一世于吕贝克封波吉斯瓦夫一世为'
          '斯拉维亚公，波美拉尼亚成为帝国诸侯国，为神圣罗马帝国过滤条件所排除（R1 a；记录，X0932）。名义起始：约1121年（瓦尔齐斯瓦夫一世向博莱斯瓦夫三世效忠）。名义终止：1637年（格里芬家族绝嗣）。'
          '证据等级A（I4 v1.24）：最早同时代记载为1124年（埃博与赫尔博德所撰班贝格的奥托传）。')
PMN = ADD({'evidence_tier': 'A', 'present_day_codes': 'POL;DEU', 'name_en': 'Duchy of Pomerania', 'name_zh': '波美拉尼亚公国', 'enwiki': 'Duchy of Pomerania', 'wikidata': 'Q696640',
           'founder_en': 'Ratibor I', 'founder_zh': '拉蒂博尔一世', 'lineage_id': ''},
          [SP(1138, 1181, W + ';' + RESI + ';' + USZ81, PO2_EN, PO2_ZH)],
          [P(1138, 1164, 'Ratibor I and the sons of Wartislaw', '拉蒂博尔一世与瓦尔齐斯瓦夫诸子',
             'From Bolesław III\'s death (1138): Ratibor I\'s raid on Konghelle (1135) and the Wendish Crusade (1147), Bogislaw I and Casimir I (1156), until Verchen (1164).',
             '自博莱斯瓦夫三世去世（1138年）起：拉蒂博尔一世劫掠孔赫勒（1135年）与文德十字军（1147年），波吉斯瓦夫一世与卡齐米日一世（1156年），至韦尔兴之战（1164年）止。'),
           P(1164, 1181, 'Under Henry the Lion', '狮子亨利治下',
             'From Verchen (1164): the duchy held of Henry the Lion, Arkona (1168), the Danish wars, until the enfeoffment at Lübeck (1181).', '自韦尔兴之战（1164年）起：公国受狮子亨利，阿尔科纳（1168年），对丹麦之战，至吕贝克之受封（1181年）止。')],
          W + ';' + RESI, 'S230 C040 test (D4 a: a polity 1138–1181)')
ADDS = [KRK, GPL, MAS, SIL, UPS, LEG, GLO, JAW, KUY, PMR, PMN]
assert ADDS == ['P02041', 'P02042', 'P02043', 'P02044', 'P02045', 'P02046', 'P02047', 'P02048', 'P02049', 'P02050', 'P02051'], ADDS
ALL = [POL] + ADDS

# personal union of Bohemia and Poland (U0023): Wenceslaus II and III held Kraków (1291–1306) and Greater Poland (1300–1305)
for r in [x for x in d.t['union_members'] if x['union_id'] == 'U0023' and x['polity_id'] == POL]:
    d._note('set_union_member', f'U0023;{POL}->{KRK}', f'{r["start"]}–{r["end"]} -> 1291–1306 (the Polish member is the Duchy of Kraków after the split, R2 b)', W)
    r.update({'polity_id': KRK, 'start': '1291', 'end': '1306', 'source': W})
    d._touch('union_members')
for r in [x for x in d.t['union_members'] if x['union_id'] == 'U0023' and x['polity_id'] == BOH and x['start'] == '1300']:
    d._note('set_union_member', f'U0023;{BOH}', '1300 -> 1291 (Wenceslaus II held Kraków from 1291)', W)
    r.update({'start': '1291', 'source': W}); d._touch('union_members')
d.add_union_member('U0023', GPL, 1300, 1305, 'Wenceslaus II, crowned king of Poland at Gniezno (1300)', '瓦茨拉夫二世，1300年于格涅兹诺加冕为波兰国王', source=W)

# ------------------------------------------------------------------ 4. names
NAMES = [(KRK, 'historiographic', 'Seniorate Province', '长子领', '1138', '1227', W, 'The province of the senior duke under the testament of 1138 (provincia senioratus)', '1138年遗嘱所定长公之领地'),
         (KRK, 'historiographic', 'Lesser Poland', '小波兰', '', '', W, 'The Kraków and Sandomierz lands (Małopolska)', '克拉科夫与桑多梅日诸地（小波兰）'),
         (PMR, 'alternative', 'Duchy of Gdańsk Pomerania', '格但斯克波美拉尼亚公国', '', '', W, 'After the seat of the dukes', '以诸公驻地为名'),
         (UPS, 'historiographic', 'Upper Silesia', '上西里西亚', '', '', W, 'The duchy covered most of Upper Silesia', '该公国涵盖上西里西亚大部'),
         (PMN, 'historiographic', 'Griffin Pomerania', '格里芬家族之波美拉尼亚', '', '', W, 'After the ruling house', '以统治家族为名')]
for pid, typ, en, zh, s, e, src, nen, nzh in NAMES:
    if any(r['polity_id'] == pid and r['name_type'] == typ and r['name_en'] == en for r in d.t['polity_names']):
        continue
    d.add_name(pid, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 5. RULERS
d.add_term('titles', id='title.duchess', en='Duchess', zh='女公爵', gender='f', source=W, note_en='A woman ruling a duchy in her own right or as dower', note_zh='以本人名义或作为寡妇产统治公国之女性')
USED, DROP = set(), set()
LEG_RIDS = {r['ruler_id'] for r in d.rulers(POL)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基'), acting='false'):
    if rid and zh is None:
        zh = row(rid)['name_zh']
    if rid and en is None:
        en = row(rid)['name_en']
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=(ep if e != '' else ''), is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        if row(rid)['polity_id'] != pid:
            assert rid in LEG_RIDS, rid
            d.move_rulers({rid}, pid, reason='the duchies of the fragmentation are polities of their own (R2 b)', source=W)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
MON, RIV, EFF, REG = 'monarch', 'rival_claimant', 'effective_ruler', 'regent'
KING, DUKE, HD, REGT, DSS = 'title.king', 'title.duke_gongjue', 'title.high_duke', 'title.regent_shezheng', 'title.duchess'
C, EX = 'circa', 'exact'
def RUN(pid, rows, src, lst):
    for x in rows:
        rid, en, zh, s, e, ti, ro, sp, ep, cert, xe, xz = x
        R(pid, rid, en, zh, s, e, ti, ro, sp=sp, ep=ep, cert=cert, x_en=xe, x_zh=xz, src=src, lst=lst)

# --- the Piast state (enwiki "List of Polish monarchs"; Bejrowski; Seshat)
RUN(POL, [
    ('R007321', 'Mieszko I', None, 960, 992, DUKE, MON, C, EX, 'probable', 'c. 960–25 May 992; attested from 963 (Widukind)', '约960—992年5月25日；963年起见于维杜金德记载'),
    ('R007322', 'Bolesław I the Brave', '勇敢者博莱斯瓦夫一世', 992, 1025, DUKE, MON, EX, EX, 'probable', '992–1025 as duke', '992—1025年为公'),
    ('R007323', 'Bolesław I the Brave', '勇敢者博莱斯瓦夫一世', 1025, 1025, KING, MON, EX, EX, 'probable', 'crowned king 18 April 1025, d. 17 June 1025', '1025年4月18日加冕为王，同年6月17日卒'),
    ('R007765', 'Mieszko II Lambert', '梅什科二世·兰贝特', 1025, 1031, KING, MON, EX, EX, 'probable', 'crowned 25 December 1025; expelled by Bezprym (1031)', '1025年12月25日加冕；1031年为别兹普里姆所逐'),
    ('R007766', 'Bezprym', None, 1031, 1032, DUKE, MON, EX, EX, 'probable', '1031–1032, with Kievan and imperial support; murdered', '1031—1032年，得基辅与帝国支持；遇刺'),
    ('R007767', 'Mieszko II Lambert', '梅什科二世·兰贝特', 1032, 1034, DUKE, MON, EX, EX, 'probable', '1032–1034, restored as duke, the realm divided with Otto and Dytryk until 1033', '1032—1034年，复位为公，1033年前与奥托及迪特里克分治'),
    ('', 'Otto Bolesławowic', '奥托·博莱斯瓦沃维茨', 1032, 1033, DUKE, MON, EX, EX, 'disputed', 'son of Bolesław I, ruler of a share in the division of 1032 (Thietmar\'s continuators; Wipo)', '博莱斯瓦夫一世之子，1032年分治时领有一份'),
    ('', 'Dytryk', '迪特里克', 1032, 1033, DUKE, MON, EX, EX, 'disputed', 'grandson of Mieszko I, ruler of a share in the division of 1032; expelled 1033', '梅什科一世之孙，1032年分治时领有一份；1033年被逐'),
    ('R007768', 'Casimir I the Restorer', '复兴者卡齐米日一世', 1039, 1058, DUKE, MON, EX, EX, 'probable', 'returned 1039 (enwiki 1034/1040–1058)', '1039年归国（英文维基：1034/1040—1058年）'),
    ('R023934', 'Bolesław II the Generous', '慷慨者博莱斯瓦夫二世', 1058, 1076, DUKE, MON, EX, EX, 'probable', '1058–1076 as duke', '1058—1076年为公'),
    ('R007769', 'Bolesław II the Generous', '慷慨者博莱斯瓦夫二世', 1076, 1079, KING, MON, EX, EX, 'probable', 'crowned 26 December 1076; exiled 1079 after the killing of Bishop Stanislaus', '1076年12月26日加冕；1079年主教斯坦尼斯瓦夫被杀后被逐'),
    ('R007770', 'Władysław I Herman', '瓦迪斯瓦夫一世·赫尔曼', 1079, 1102, DUKE, MON, EX, EX, 'probable', '1079–4 June 1102', '1079—1102年6月4日'),
    ('', 'Zbigniew', '兹比格涅夫', 1102, 1107, DUKE, MON, EX, EX, 'probable', 'elder son of Władysław I Herman, ruled the northern share with Masovia (1102–1107), expelled by Bolesław III', '瓦迪斯瓦夫一世·赫尔曼长子，领北部份地含马佐夫舍（1102—1107年），为博莱斯瓦夫三世所逐'),
    ('R007771', 'Bolesław III Wrymouth', '歪嘴博莱斯瓦夫三世', 1102, 1138, DUKE, MON, EX, EX, 'probable', '1102–28 October 1138; with Zbigniew to 1107', '1102—1138年10月28日；1107年前与兹比格涅夫分治')],
    W + ';' + BEJ, ('enwiki "List of Polish monarchs"', '英文维基“波兰君主列表”'))

# --- Duchy of Kraków (enwiki "List of Polish monarchs", fragmentation section; Bejrowski)
RUN(KRK, [
    ('R007772', 'Władysław II the Exile', '流亡者瓦迪斯瓦夫二世', 1138, 1146, HD, MON, EX, EX, 'probable', '1138–1146, deposed and exiled', '1138—1146年，被废并流亡'),
    ('R007773', 'Bolesław IV the Curly', '卷发者博莱斯瓦夫四世', 1146, 1173, HD, MON, EX, EX, 'probable', '1146–5 January 1173', '1146—1173年1月5日'),
    ('R007774', 'Mieszko III the Old', '老梅什科三世', 1173, 1177, HD, MON, EX, EX, 'probable', '1173–1177, deposed by the revolt for Casimir II; briefly again in 1191', '1173—1177年，为拥立卡齐米日二世之叛乱所废；1191年曾短暂复位'),
    ('R007775', 'Casimir II the Just', '公正者卡齐米日二世', 1177, 1194, HD, MON, EX, EX, 'probable', '1177–5 May 1194, interrupted by Mieszko III in 1191', '1177—1194年5月5日，1191年曾为梅什科三世所中断'),
    ('R007776', 'Leszek I the White', '白莱谢克一世', 1194, 1198, HD, MON, EX, EX, 'probable', '1194–1198, under his mother Helen\'s regency', '1194—1198年，由其母海伦摄政'),
    ('R007777', 'Mieszko III the Old', '老梅什科三世', 1198, 1202, HD, MON, EX, EX, 'probable', '1198–13 March 1202 by agreement with Leszek\'s regents (Leszek briefly restored in 1199)', '1198—1202年3月13日，依与莱谢克摄政者之协议（1199年莱谢克曾短暂复位）'),
    ('R007778', 'Władysław III Spindleshanks', '细腿瓦迪斯瓦夫三世', 1202, 1206, HD, MON, EX, EX, 'probable', '1202–1206, invited by the voivode Mikołaj', '1202—1206年，应督军米科瓦伊之邀'),
    ('R007779', 'Leszek I the White', '白莱谢克一世', 1206, 1210, HD, MON, EX, EX, 'probable', '1206–1210, restored', '1206—1210年，复位'),
    ('R007780', 'Mieszko IV Tanglefoot', '乱腿者梅什科四世', 1210, 1211, HD, MON, EX, EX, 'probable', '1210–16 May 1211, duke of Opole and Racibórz, seized Kraków', '1210—1211年5月16日，奥波莱和拉齐布日公，夺取克拉科夫'),
    ('R007781', 'Leszek I the White', '白莱谢克一世', 1211, 1227, HD, MON, EX, EX, 'probable', '1211–24 November 1227, restored; killed at Gąsawa', '1211—1227年11月24日，复位；于加萨瓦遇害'),
    ('R007782', 'Władysław III Spindleshanks', '细腿瓦迪斯瓦夫三世', 1228, 1231, HD, MON, EX, EX, 'probable', '1228–1231 by agreement with Leszek; Kraków administered for him by Henry I', '1228—1231年，依与莱谢克之协议；克拉科夫由亨里克一世代为管理'),
    ('R007783', 'Henry I the Bearded', '大胡子亨里克一世', 1231, 1238, HD, MON, EX, EX, 'probable', '1231–19 March 1238, duke of Silesia', '1231—1238年3月19日，西里西亚公'),
    ('R007784', 'Henry II the Pious', '虔诚者亨里克二世', 1238, 1241, HD, MON, EX, EX, 'probable', '1238–9 April 1241, killed at Legnica', '1238—1241年4月9日，战死于莱格尼察'),
    ('', 'Bolesław II the Bald', '秃头博莱斯瓦夫二世', 1241, 1241, HD, MON, EX, EX, 'disputed', 'held Kraków for some weeks after Legnica (1241)', '莱格尼察之战后据克拉科夫数周（1241年）'),
    ('', 'Konrad I of Masovia', '马佐夫舍的康拉德一世', 1241, 1243, HD, MON, EX, EX, 'probable', '1241–1243, duke of Masovia, expelled by Bolesław V', '1241—1243年，马佐夫舍公，为博莱斯瓦夫五世所逐'),
    ('R007785', 'Bolesław V the Chaste', '贞洁者博莱斯瓦夫五世', 1243, 1279, HD, MON, EX, EX, 'probable', '1243–7 December 1279 (duke of Sandomierz from 1232)', '1243—1279年12月7日（1232年起为桑多梅日公）'),
    ('R007786', 'Leszek II the Black', '黑莱谢克二世', 1279, 1288, HD, MON, EX, EX, 'probable', '1279–30 September 1288, adopted by Bolesław V', '1279—1288年9月30日，为博莱斯瓦夫五世所收养'),
    ('R007787', 'Henry IV Probus', '亨里克四世·普罗布斯', 1288, 1290, HD, MON, EX, EX, 'probable', '1288–23 June 1290, duke of Wrocław', '1288—1290年6月23日，弗罗茨瓦夫公'),
    ('R007788', 'Przemysł II', '普热梅斯瓦夫二世', 1290, 1291, HD, MON, EX, EX, 'probable', '1290–1291 under Henry IV\'s testament; ceded Kraków to Wenceslaus II', '1290—1291年，依亨里克四世之遗嘱；将克拉科夫让予瓦茨拉夫二世'),
    ('R007790', 'Wenceslaus II of Bohemia', '波希米亚的瓦茨拉夫二世', 1291, 1305, KING, MON, EX, EX, 'probable', 'duke of Kraków from 1291, crowned king of Poland at Gniezno (1300), d. 21 June 1305', '1291年起为克拉科夫公，1300年于格涅兹诺加冕为波兰国王，1305年6月21日卒'),
    ('R007791', 'Wenceslaus III of Bohemia', '波希米亚的瓦茨拉夫三世', 1305, 1306, KING, MON, EX, EX, 'probable', '1305–4 August 1306, uncrowned; assassinated at Olomouc', '1305—1306年8月4日，未加冕；于奥洛穆茨遇刺'),
    ('R023935', 'Władysław I the Elbow-high', '肘高者瓦迪斯瓦夫一世', 1306, 1320, HD, MON, EX, EX, 'probable', '1306–1320 as duke of Kraków; crowned king 20 January 1320', '1306—1320年为克拉科夫公；1320年1月20日加冕为王')],
    W + ';' + BEJ, ('enwiki "List of Polish monarchs"', '英文维基“波兰君主列表”'))

# --- Greater Poland (enwiki "Duchy of Greater Poland", list of dukes, and the ruler articles; Jurek)
RUN(GPL, [
    ('', 'Mieszko III the Old', '老梅什科三世', 1138, 1202, DUKE, MON, EX, EX, 'probable', '1138–13 March 1202; driven out by his son Odon 1179–1181', '1138—1202年3月13日；1179—1181年为其子奥东所逐'),
    ('', 'Odon of Poznań', '波兹南的奥东', 1179, 1181, DUKE, MON, EX, EX, 'probable', 'expelled his father from Poznań (1179–1181), afterwards duke south of the Obra (to 1194)', '逐其父出波兹南（1179—1181年），其后为奥布拉河以南之公（至1194年）'),
    ('', 'Władysław III Spindleshanks', '细腿瓦迪斯瓦夫三世', 1202, 1229, DUKE, MON, EX, EX, 'probable', '1202–1229, expelled by Władysław Odonic, d. 1231', '1202—1229年，为瓦迪斯瓦夫·奥东诺维茨所逐，1231年卒'),
    ('', 'Władysław Odonic', '瓦迪斯瓦夫·奥东诺维茨', 1229, 1239, DUKE, MON, EX, EX, 'probable', '1229–1239; Kalisz and Ujście from 1207/1216; reduced to Ujście by Henry I (1234–1238)', '1229—1239年；1207/1216年起领卡利什与乌伊希切；为亨里克一世压缩至乌伊希切（1234—1238年）'),
    ('', 'Henry I the Bearded', '大胡子亨里克一世', 1234, 1238, DUKE, EFF, EX, EX, 'probable', 'conquered most of Greater Poland from Odonic (1234–1238)', '自奥东诺维茨手中征服大波兰大部（1234—1238年）'),
    ('', 'Henry II the Pious', '虔诚者亨里克二世', 1238, 1241, DUKE, MON, EX, EX, 'probable', '1238–1241, ruled all Greater Poland after Odonic\'s death (1239)', '1238—1241年，奥东诺维茨死后（1239年）统治全大波兰'),
    ('', 'Przemysł I of Greater Poland', '大波兰的普热梅斯瓦夫一世', 1241, 1257, DUKE, MON, EX, EX, 'probable', '1241–4 June 1257, with his brother to 1247', '1241—1257年6月4日，1247年前与其弟共治'),
    ('', 'Bolesław the Pious', '虔诚者博莱斯瓦夫', 1241, 1279, DUKE, MON, EX, EX, 'probable', '1241–14 April 1279: with Przemysł I to 1247, Kalisz 1247–1257, all Greater Poland from 1257', '1241—1279年4月14日：1247年前与普热梅斯瓦夫一世共治，1247—1257年领卡利什，1257年起统治全大波兰'),
    ('', 'Przemysł II', '普热梅斯瓦夫二世', 1279, 1295, DUKE, MON, EX, EX, 'probable', 'duke of Greater Poland 1279–1295, of Pomerelia from 1294', '1279—1295年为大波兰公，1294年起兼波美雷利亚公'),
    ('R007789', 'Przemysł II', '普热梅斯瓦夫二世', 1295, 1296, KING, MON, EX, EX, 'probable', 'crowned king at Gniezno 26 June 1295; murdered at Rogoźno 8 February 1296', '1295年6月26日于格涅兹诺加冕为王；1296年2月8日于罗戈兹诺遇害'),
    ('', 'Władysław I the Elbow-high', '肘高者瓦迪斯瓦夫一世', 1296, 1300, DUKE, MON, EX, EX, 'probable', '1296–1300 by Przemysł II\'s settlement; Henry of Głogów held the south from 1296; expelled 1300', '1296—1300年，依普热梅斯瓦夫二世之安排；格沃古夫的亨里克1296年起据南部；1300年被逐'),
    ('', 'Henry III of Głogów', '格沃古夫的亨里克三世', 1296, 1306, DUKE, RIV, EX, EX, 'probable', 'occupied southern Greater Poland after Przemysł II\'s murder (Krzywiń treaty, 1296)', '普热梅斯瓦夫二世遇害后占据大波兰南部（克日维恩条约，1296年）'),
    ('', 'Wenceslaus II of Bohemia', '波希米亚的瓦茨拉夫二世', 1300, 1305, KING, MON, EX, EX, 'probable', 'king of Poland, crowned at Gniezno (1300)', '波兰国王，1300年于格涅兹诺加冕'),
    ('', 'Henry III of Głogów', '格沃古夫的亨里克三世', 1306, 1309, DUKE, MON, EX, EX, 'probable', '1306–3 December 1309, most of Greater Poland', '1306—1309年12月3日，统治大波兰大部'),
    ('', 'Henry IV the Faithful', '忠诚者亨里克四世', 1309, 1314, DUKE, MON, EX, EX, 'probable', 'with his brothers Konrad, Bolesław, John and Przemko, 1309–1314', '与其诸弟康拉德、博莱斯瓦夫、约翰及普热姆科共治，1309—1314年'),
    ('', 'Władysław I the Elbow-high', '肘高者瓦迪斯瓦夫一世', 1314, 1314, DUKE, MON, EX, EX, 'probable', 'took Greater Poland (1314) and united it with Kraków', '取得大波兰（1314年）并与克拉科夫合并')],
    W + ';' + JUREK96, ('enwiki "Duchy of Greater Poland" (list of dukes) and the ruler articles', '英文维基“大波兰公国”（诸公列表）及诸君条目'))

# --- Masovia (enwiki "Duke of Masovia", table of rulers; Komunikaty Mazursko-Warmińskie; UKSW)
RUN(MAS, [
    ('', 'Bolesław IV the Curly', '卷发者博莱斯瓦夫四世', 1138, 1173, DUKE, MON, EX, EX, 'probable', '1138–5 January 1173, high duke from 1146', '1138—1173年1月5日，1146年起为大公'),
    ('', 'Leszek of Masovia', '马佐夫舍的莱谢克', 1173, 1186, DUKE, MON, EX, EX, 'probable', '1173–1186, a minor under Casimir II\'s regency to 1176', '1173—1186年，1176年前未成年，由卡齐米日二世摄政'),
    ('', 'Casimir II the Just', '公正者卡齐米日二世', 1186, 1194, DUKE, MON, EX, EX, 'probable', '1186–1194, inherited Masovia from Leszek', '1186—1194年，继承莱谢克之马佐夫舍'),
    ('', 'Leszek I the White', '白莱谢克一世', 1194, 1200, DUKE, MON, EX, EX, 'probable', '1194–1200, jointly with his brother Konrad under their mother\'s regency', '1194—1200年，与其弟康拉德在其母摄政下共治'),
    ('', 'Konrad I of Masovia', '马佐夫舍的康拉德一世', 1194, 1247, DUKE, MON, EX, EX, 'probable', '1194–31 August 1247, sole duke from 1200', '1194—1247年8月31日，1200年起独治'),
    ('', 'Bolesław I of Masovia', '马佐夫舍的博莱斯瓦夫一世', 1247, 1248, DUKE, MON, EX, EX, 'probable', '1247–25 February 1248', '1247—1248年2月25日'),
    ('', 'Siemowit I of Masovia', '马佐夫舍的谢莫维特一世', 1248, 1262, DUKE, MON, EX, EX, 'probable', '1248–23 June 1262, killed by the Lithuanians', '1248—1262年6月23日，为立陶宛人所杀'),
    ('', 'Konrad II of Masovia', '马佐夫舍的康拉德二世', 1262, 1294, DUKE, MON, EX, EX, 'probable', '1262–21 December 1294, at Czersk; jointly with Bolesław II to 1275', '1262—1294年12月21日，驻切尔斯克；1275年前与博莱斯瓦夫二世共治'),
    ('', 'Bolesław II of Masovia', '马佐夫舍的博莱斯瓦夫二世', 1262, 1313, DUKE, MON, EX, EX, 'probable', '1262–20 April 1313, at Płock; all Masovia from 1294', '1262—1313年4月20日，驻普沃茨克；1294年起统治全马佐夫舍'),
    ('', 'Siemowit II of Masovia', '马佐夫舍的谢莫维特二世', 1313, 1345, DUKE, MON, EX, EX, 'probable', '1313–18 February 1345, at Rawa', '1313—1345年2月18日，驻拉瓦'),
    ('', 'Trojden I of Masovia', '马佐夫舍的特罗伊登一世', 1313, 1341, DUKE, MON, EX, EX, 'probable', '1313–13 March 1341, at Czersk and Warsaw', '1313—1341年3月13日，驻切尔斯克与华沙'),
    ('', 'Wenceslaus of Płock', '普沃茨克的瓦茨瓦夫', 1313, 1336, DUKE, MON, EX, EX, 'probable', '1313–23 May 1336, at Płock; vassal of John of Bohemia from 1329', '1313—1336年5月23日，驻普沃茨克；1329年起为波希米亚之约翰之附庸'),
    ('', 'Bolesław III of Płock', '普沃茨克的博莱斯瓦夫三世', 1336, 1351, DUKE, MON, EX, EX, 'probable', '1336–20 August 1351, at Płock; Płock reverted to the Polish crown on his death', '1336—1351年8月20日，驻普沃茨克；其死后普沃茨克归于波兰王室'),
    ('', 'Siemowit III of Masovia', '马佐夫舍的谢莫维特三世', 1341, 1351, DUKE, MON, EX, EX, 'probable', 'from 13 March 1341 at Warsaw; did homage to Casimir III (1351); d. 1381', '1341年3月13日起驻华沙；1351年向卡齐米日三世效忠；1381年卒'),
    ('', 'Casimir I of Warsaw', '华沙的卡齐米日一世', 1341, 1351, DUKE, MON, EX, EX, 'probable', 'from 1341 with his brother, at Rawa from 1345; did homage to Casimir III (1351); d. 1355', '1341年起与其兄共治，1345年起驻拉瓦；1351年向卡齐米日三世效忠；1355年卒')],
    W + ';' + KMW93 + ';' + UKSW51, ('enwiki "Duke of Masovia" (table of rulers)', '英文维基“马佐夫舍公”（统治者表）'))

# --- Silesia (Wrocław) (enwiki "Duchy of Silesia", "Duke of Silesia"; Ptak; Zeszyty on Wrocław 1335)
RUN(SIL, [
    ('', 'Bolesław I the Tall', '高个子博莱斯瓦夫一世', 1163, 1201, DUKE, MON, EX, EX, 'probable', '1163–8 December 1201, jointly with Mieszko to 1172', '1163—1201年12月8日，1172年前与梅什科共治'),
    ('', 'Henry I the Bearded', '大胡子亨里克一世', 1201, 1238, DUKE, MON, EX, EX, 'probable', '8 December 1201–19 March 1238; high duke at Kraków from 1231/1232', '1201年12月8日—1238年3月19日；1231/1232年起为克拉科夫大公'),
    ('', 'Henry II the Pious', '虔诚者亨里克二世', 1238, 1241, DUKE, MON, EX, EX, 'probable', '1238–9 April 1241, killed at Legnica', '1238—1241年4月9日，战死于莱格尼察'),
    ('', 'Bolesław II the Bald', '秃头博莱斯瓦夫二世', 1241, 1248, DUKE, MON, EX, EX, 'probable', '1241–1248 for himself and his brothers; duke of Legnica from 1248', '1241—1248年代表本人及诸弟统治；1248年起为莱格尼察公'),
    ('', 'Henry III the White', '白亨里克三世', 1248, 1266, DUKE, MON, EX, EX, 'probable', '1248–3 December 1266, jointly with Władysław', '1248—1266年12月3日，与瓦迪斯瓦夫共治'),
    ('', 'Władysław of Salzburg', '萨尔茨堡的瓦迪斯瓦夫', 1248, 1270, DUKE, MON, EX, EX, 'probable', '1248–1270, co-duke, archbishop of Salzburg from 1265; guardian of Henry IV', '1248—1270年，共治之公，1265年起为萨尔茨堡大主教；亨里克四世之监护人'),
    ('', 'Henry IV Probus', '亨里克四世·普罗布斯', 1266, 1290, DUKE, MON, EX, EX, 'probable', '1266–23 June 1290, under Władysław\'s guardianship to 1270; high duke at Kraków from 1288', '1266—1290年6月23日，1270年前受瓦迪斯瓦夫监护；1288年起为克拉科夫大公'),
    ('', 'Henry V the Fat', '胖子亨里克五世', 1290, 1296, DUKE, MON, EX, EX, 'probable', '1290–22 February 1296, also duke of Legnica', '1290—1296年2月22日，兼莱格尼察公'),
    ('', 'Henry VI the Good', '善良者亨里克六世', 1296, 1327, DUKE, MON, EX, EX, 'probable', 'from 22 February 1296 (with his brothers to 1311); homage to John of Bohemia 1327; d. 24 November 1335', '1296年2月22日起（1311年前与诸兄弟共治）；1327年向波希米亚之约翰效忠；1335年11月24日卒'),
    ('', 'Bolesław III the Generous', '慷慨者博莱斯瓦夫三世', 1296, 1311, DUKE, MON, EX, EX, 'probable', 'co-duke with his brothers 1296–1311, then duke of Legnica and Brzeg', '1296—1311年与诸兄弟共治，其后为莱格尼察与布热格公'),
    ('', 'Bolko I the Strict', '严厉者博尔科一世', 1296, 1301, REGT, REG, EX, EX, 'probable', 'guardian of Henry V\'s sons (tutor terre Wratislaviensis), 1296–1301', '亨里克五世诸子之监护人（弗罗茨瓦夫地之监护），1296—1301年'),
    ('', 'Wenceslaus II of Bohemia', '波希米亚的瓦茨拉夫二世', 1303, 1305, REGT, REG, EX, EX, 'probable', 'guardian through a starost, 1303–1305 (after the bishops of Wrocław)', '经由总督行使监护权，1303—1305年（继弗罗茨瓦夫诸主教之后）')],
    W + ';' + PTAK27 + ';' + ZDP35, ('enwiki "Duchy of Silesia" and "Duke of Silesia" (table of rulers)', '英文维基“西里西亚公国”与“西里西亚公”（统治者表）'))
# --- Opole and Racibórz
RUN(UPS, [
    ('', 'Mieszko IV Tanglefoot', '乱腿者梅什科四世', 1172, 1211, DUKE, MON, C, EX, 'probable', 'duke at Racibórz from 1172/1173, of Opole from 1202; high duke at Kraków 1210–1211; d. 16 May 1211', '1172/1173年起为拉齐布日公，1202年起兼奥波莱；1210—1211年为克拉科夫大公；1211年5月16日卒'),
    ('', 'Casimir I of Opole', '奥波莱的卡齐米日一世', 1211, 1230, DUKE, MON, EX, EX, 'probable', '1211–13 May 1230', '1211—1230年5月13日'),
    ('', 'Viola, Duchess of Opole', '奥波莱公爵夫人维奥拉', 1230, 1233, REGT, REG, EX, C, 'probable', 'regent for her sons, 1230–c. 1233', '其诸子之摄政，1230—约1233年'),
    ('', 'Henry I the Bearded', '大胡子亨里克一世', 1233, 1238, REGT, REG, C, C, 'probable', 'guardian of Casimir I\'s sons, c. 1233–1238', '卡齐米日一世诸子之监护人，约1233—1238年'),
    ('', 'Mieszko II the Fat', '胖子梅什科二世', 1230, 1246, DUKE, MON, EX, EX, 'probable', '1230–22 October 1246, ruling himself by 1239 at the latest', '1230—1246年10月22日，最迟1239年亲政'),
    ('', 'Władysław of Opole', '奥波莱的瓦迪斯瓦夫', 1246, 1281, DUKE, MON, EX, EX, 'probable', '1246–1281 (d. 1281 or early 1282)', '1246—1281年（卒于1281年或1282年初）')],
    W + ';' + RAJ96 + ';' + ROCZW12, ('enwiki "Duke of Silesia" (table of rulers) and "Duchy of Opole and Racibórz"', '英文维基“西里西亚公”（统治者表）与“奥波莱和拉齐布日公国”'))
RUN(LEG, [
    ('', 'Bolesław II the Bald', '秃头博莱斯瓦夫二世', 1248, 1278, DUKE, MON, EX, EX, 'probable', '1248–31 December 1278', '1248—1278年12月31日'),
    ('', 'Henry V the Fat', '胖子亨里克五世', 1278, 1290, DUKE, MON, EX, EX, 'probable', '1278–1290 at Legnica; duke of Wrocław from 1290', '1278—1290年驻莱格尼察；1290年起为弗罗茨瓦夫公')],
    W, ('enwiki "Duke of Silesia" (table of rulers) and "Duchy of Legnica"', '英文维基“西里西亚公”（统治者表）与“莱格尼察公国”'))
RUN(GLO, [
    ('', 'Konrad I of Głogów', '格沃古夫的康拉德一世', 1251, 1274, DUKE, MON, EX, EX, 'probable', '1251–6 August 1274', '1251—1274年8月6日'),
    ('', 'Henry III of Głogów', '格沃古夫的亨里克三世', 1274, 1309, DUKE, MON, EX, EX, 'probable', '1274–3 December 1309', '1274—1309年12月3日'),
    ('', 'Henry IV the Faithful', '忠诚者亨里克四世', 1309, 1312, DUKE, MON, EX, EX, 'probable', 'with his brothers 1309–1312; then duke of Żagań', '1309—1312年与诸弟共治；其后为扎甘公'),
    ('', 'Matilda of Brunswick-Lüneburg', '不伦瑞克-吕讷堡的玛蒂尔达', 1309, 1318, DSS, MON, EX, EX, 'probable', 'held Głogów as her dower, 1309–26 April 1318', '以寡妇产领有格沃古夫，1309—1318年4月26日'),
    ('', 'Przemko II of Głogów', '格沃古夫的普热姆科二世', 1318, 1331, DUKE, MON, EX, EX, 'probable', '1318–11 January 1331, still a free duke in 1330', '1318—1331年1月11日，至1330年仍为自由之公')],
    W + ';' + PTAK30, ('enwiki "Duchy of Głogów" and "Duke of Silesia" (table of rulers)', '英文维基“格沃古夫公国”与“西里西亚公”（统治者表）'))
RUN(JAW, [
    ('', 'Bolko I the Strict', '严厉者博尔科一世', 1278, 1301, DUKE, MON, EX, EX, 'probable', '31 December 1278–9 November 1301', '1278年12月31日—1301年11月9日'),
    ('', 'Bernard the Lightsome', '轻快者伯纳德', 1278, 1286, DUKE, MON, EX, EX, 'probable', 'co-duke at Lwówek, 1278–25 April 1286', '驻卢布韦克之共治公，1278—1286年4月25日'),
    ('', 'Hermann of Brandenburg', '勃兰登堡的赫尔曼', 1301, 1305, REGT, REG, EX, EX, 'probable', 'margrave, guardian of Bolko I\'s sons, 1301–1305', '边地伯爵，博尔科一世诸子之监护人，1301—1305年'),
    ('', 'Bernard of Świdnica', '希维德尼察的伯纳德', 1301, 1326, DUKE, MON, EX, EX, 'probable', '1301–6 May 1326, at Świdnica from 1312', '1301—1326年5月6日，1312年起驻希维德尼察'),
    ('', 'Henry I of Jawor', '亚沃尔的亨里克一世', 1301, 1346, DUKE, MON, EX, EX, 'probable', '1301–15 May 1346, at Jawor from 1312; Jawor reverted to Bolko II', '1301—1346年5月15日，1312年起驻亚沃尔；亚沃尔归于博尔科二世'),
    ('', 'Bolko II the Small', '小博尔科二世', 1326, 1368, DUKE, MON, EX, EX, 'probable', '6 May 1326–28 July 1368', '1326年5月6日—1368年7月28日'),
    ('', 'Henry II of Świdnica', '希维德尼察的亨里克二世', 1326, 1345, DUKE, MON, EX, EX, 'probable', 'co-duke with his brother Bolko II, 1326–28 June 1345', '与其兄博尔科二世共治，1326—1345年6月28日')],
    W + ';' + KLEM21, ('enwiki "Duke of Silesia" (table of rulers) and "Duchy of Jawor"', '英文维基“西里西亚公”（统治者表）与“亚沃尔公国”'))
RUN(KUY, [
    ('', 'Casimir I of Kuyavia', '库亚维的卡齐米日一世', 1233, 1267, DUKE, MON, EX, EX, 'probable', '1233 (c. 1230 in AGAD) –14 December 1267; Łęczyca and Sieradz from 1247', '1233年（AGAD：约1230年）—1267年12月14日；1247年起兼文奇察与谢拉兹'),
    ('', 'Ziemomysł of Kuyavia', '库亚维的谢莫米斯尔', 1267, 1287, DUKE, MON, EX, EX, 'probable', '14 December 1267–24 December 1287, at Inowrocław', '1267年12月14日—1287年12月24日，驻伊诺弗罗茨瓦夫'),
    ('', 'Salomea of Pomerelia', '波美雷利亚的萨洛梅亚', 1287, 1294, REGT, REG, EX, EX, 'probable', 'regent for her sons, 1287–1294', '其诸子之摄政，1287—1294年'),
    ('', 'Leszek of Inowrocław', '伊诺弗罗茨瓦夫的莱谢克', 1287, 1320, DUKE, MON, EX, EX, 'probable', 'from 24 December 1287 at Inowrocław (to 1320/1324)', '1287年12月24日起驻伊诺弗罗茨瓦夫（至1320/1324年）'),
    ('', 'Przemysł of Inowrocław', '伊诺弗罗茨瓦夫的普热梅斯瓦夫', 1287, 1320, DUKE, MON, EX, EX, 'probable', 'from 1287 with Leszek (Wyszogród), later at Inowrocław; d. 1339', '1287年起与莱谢克共治（维绍格鲁德），后驻伊诺弗罗茨瓦夫；1339年卒')],
    W + ';' + AGAD, ('enwiki "Duchy of Kuyavia", "Duchy of Inowrocław" and "Duke of Masovia" (table of rulers)', '英文维基“库亚维公国”“伊诺弗罗茨瓦夫公国”与“马佐夫舍公”（统治者表）'))
RUN(PMR, [
    ('', 'Świętopełk II', '希维托佩乌克二世', 1227, 1266, DUKE, MON, EX, EX, 'probable', 'governor from c. 1215–1220, dux from 1227; d. 11 January 1266', '约1215—1220年起为总督，1227年起称公；1266年1月11日卒'),
    ('', 'Wartislaw II of Gdańsk', '格但斯克的瓦尔齐斯瓦夫二世', 1266, 1271, DUKE, MON, EX, EX, 'probable', '1266–1271 at Gdańsk, expelled by Mestwin II and Brandenburg', '1266—1271年驻格但斯克，为梅斯特温二世与勃兰登堡所逐'),
    ('', 'Mestwin II', '梅斯特温二世', 1266, 1294, DUKE, MON, EX, EX, 'probable', '1266–25 December 1294 (at Świecie, all Pomerelia from 1271)', '1266—1294年12月25日（驻希维切，1271年起统治全波美雷利亚）')],
    W + ';' + GAPS, ('enwiki "Duchy of Pomerelia" and the duke articles', '英文维基“波美雷利亚公国”及诸公条目'))
RUN(PMN, [
    ('', 'Ratibor I', '拉蒂博尔一世', 1138, 1156, DUKE, MON, EX, EX, 'probable', 'c. 1135–1156, regent-duke for his nephews', '约1135—1156年，为其侄摄政之公'),
    ('', 'Bogislaw I', '波吉斯瓦夫一世', 1156, 1181, DUKE, MON, EX, EX, 'probable', 'from 1156 (with Casimir I); duke of Slavia from 1181; d. 18 March 1187', '1156年起（与卡齐米日一世共治）；1181年起为斯拉维亚公；1187年3月18日卒'),
    ('', 'Casimir I of Pomerania', '波美拉尼亚的卡齐米日一世', 1156, 1180, DUKE, MON, EX, EX, 'probable', '1156–1180, at Demmin; killed fighting Brandenburg', '1156—1180年，驻代明；与勃兰登堡交战阵亡')],
    W + ';' + RESI, ('enwiki "List of Pomeranian duchies and dukes" and the duke articles', '英文维基“波美拉尼亚公国与诸公列表”及诸公条目'))
LEFT = LEG_RIDS - USED - DROP
assert not LEFT, sorted(LEFT)

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == POL]:
    d.delete_attribute(POL, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T = 'false', 'true'
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    sp = d.spans(pid)[0]
    lo = s if s is not None else int(sp['start'])
    hi = e if e is not None else int(sp['end'])
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    d.add_attribute(pid, attr, val, role, start=lo, end=hi, is_primary=primary, source=src, **kw)
N_ = None
CATH, SLAV = 'rel.catholicism', 'rel.slavic_paganism'
PIAST = {POL, KRK, GPL, MAS, SIL, UPS, LEG, GLO, JAW, KUY}
for pid in PIAST:
    gnen, gnzh = {POL: ('Piast dukes and kings ruling by hereditary right, the realm divided among sons at times', '依世袭权统治之皮雅斯特诸公与诸王，国土时分予诸子'),
                  KRK: ('A duchy held by the senior Piast by the testament\'s seniority, from 1177 by the Lesser Polish line and by claim and the magnates\' choice', '依遗嘱长幼次序由长公领有之公国，1177年起由小波兰一系并依继承权与权贵推举领有')}.get(
                      pid, ('A hereditary Piast duchy, shared among brothers at times', '世袭之皮雅斯特公国，时由兄弟分治'))
    A(pid, 'government_type', 'gov.mon', '', N_, N_, T, gnen, gnzh)
    A(pid, 'language', 'lang.latin', 'official', N_, N_, T, 'Latin, the language of the charters and the church', '拉丁语，特许状与教会之语言')
    A(pid, 'language', 'lang.polish', 'predominant', N_, N_, F, 'Old Polish, the spoken language (the Henryków Book sentence, c. 1270)', '古波兰语，口语（约1270年《亨里库夫书》之句）')
    A(pid, 'ethnic_group', 'eth.pole', 'ruling', N_, N_, T, 'The Piast dynasty and the Polish magnates', '皮雅斯特王朝与波兰权贵')
A(POL, 'religion', SLAV, 'official', 960, 966, F, 'Slavic paganism before Mieszko I\'s baptism', '梅什科一世受洗前之斯拉夫多神教')
A(POL, 'religion', CATH, 'official', 966, N_, T, 'Latin Christianity from Mieszko I\'s baptism (966); the archbishopric of Gniezno (1000)', '自梅什科一世受洗（966年）起为拉丁基督教；格涅兹诺大主教区（1000年）')
for pid in PIAST - {POL}:
    A(pid, 'religion', CATH, 'official', N_, N_, T, 'Latin Christianity in the province of Gniezno (Wrocław, Płock, Kraków, Poznań and Włocławek bishoprics)', '格涅兹诺教省之拉丁基督教（弗罗茨瓦夫、普沃茨克、克拉科夫、波兹南与弗沃茨瓦韦克主教区）')
for pid in (SIL, LEG, GLO, JAW, UPS):
    gs = max(1220, int(d.spans(pid)[0]['start']))
    A(pid, 'language', 'lang.middle_high_german', 'major', gs, N_, F, 'German of the settlers and the towns under German law (Ostsiedlung)', '依德意志法之移民与城镇之德语（东向移民）')
    A(pid, 'ethnic_group', 'eth.german', 'major', gs, N_, F, 'German settlers in the towns and new villages', '城镇与新村中之德意志移民', cert='disputed')
A(POL, 'capital', 'place.gniezno', 'seat', 960, 1039, T, 'Gniezno and Poznań, the Piast strongholds of Greater Poland', '格涅兹诺与波兹南，大波兰之皮雅斯特要塞')
A(POL, 'capital', 'place.krakow', 'seat', 1039, N_, F, 'Kraków, Casimir I\'s seat after the destruction of Greater Poland (1038)', '克拉科夫，大波兰毁于1038年之后卡齐米日一世之驻地')
A(POL, 'capital', 'place.plock', 'secondary', 1079, N_, F, 'Płock, the residence of Władysław I Herman and the young Bolesław III', '普沃茨克，瓦迪斯瓦夫一世·赫尔曼及少年博莱斯瓦夫三世之驻地')
A(KRK, 'capital', 'place.krakow', 'seat', N_, N_, T, 'Kraków (Wawel)', '克拉科夫（瓦维尔）')
A(GPL, 'capital', 'place.poznan', 'seat', N_, N_, T, 'Poznań', '波兹南')
A(GPL, 'capital', 'place.gniezno', 'secondary', 1181, N_, F, 'Gniezno, the archiepiscopal seat and coronation place (1295, 1300)', '格涅兹诺，大主教座及加冕地（1295、1300年）')
A(MAS, 'capital', 'place.plock', 'seat', N_, N_, T, 'Płock (Czersk under Konrad II; Rawa, Czersk and Warsaw after 1313)', '普沃茨克（康拉德二世时为切尔斯克；1313年后为拉瓦、切尔斯克与华沙）')
A(MAS, 'capital', 'place.warsaw', 'secondary', 1313, N_, F, 'Warsaw, seat of Trojden I and Siemowit III', '华沙，特罗伊登一世与谢莫维特三世之驻地')
A(SIL, 'capital', 'place.wroclaw', 'seat', N_, N_, T, 'Wrocław', '弗罗茨瓦夫')
A(UPS, 'capital', 'place.raciborz', 'seat', N_, 1202, T, 'Racibórz', '拉齐布日')
A(UPS, 'capital', 'place.opole', 'seat', 1202, N_, F, 'Opole, from the union of 1202', '奥波莱，1202年合并起')
A(LEG, 'capital', 'place.legnica', 'seat', N_, N_, T, 'Legnica', '莱格尼察')
A(GLO, 'capital', 'place.glogow', 'seat', N_, N_, T, 'Głogów', '格沃古夫')
A(JAW, 'capital', 'place.jawor', 'seat', N_, 1291, T, 'Jawor', '亚沃尔')
A(JAW, 'capital', 'place.swidnica', 'seat', 1291, N_, F, 'Świdnica, Bolko I\'s seat from 1291', '希维德尼察，1291年起为博尔科一世之驻地')
A(KUY, 'capital', 'place.inowroclaw', 'seat', N_, N_, T, 'Inowrocław', '伊诺弗罗茨瓦夫')
for pid, cap, nen, nzh in [(PMR, 'place.gdansk', 'Gdańsk', '格但斯克'), (PMN, 'place.szczecin', 'Szczecin, with Demmin, Kamień and Wolin', '什切青，另有代明、卡缅与沃林')]:
    A(pid, 'government_type', 'gov.mon', '', N_, N_, T, 'Hereditary dukes of the Samboride house' if pid == PMR else 'Hereditary dukes of the Griffin house, often two brothers ruling jointly',
      '桑博尔家族之世袭诸公' if pid == PMR else '格里芬家族之世袭诸公，常由两兄弟共治')
    A(pid, 'religion', CATH, 'official', N_, N_, T, 'Latin Christianity (Oliva Abbey; the bishopric of Włocławek)' if pid == PMR else 'Latin Christianity from Otto of Bamberg\'s missions; the bishopric of Wolin–Kamień (1140)',
      '拉丁基督教（奥利瓦修道院；弗沃茨瓦韦克主教区）' if pid == PMR else '自班贝格的奥托传教起为拉丁基督教；沃林—卡缅主教区（1140年）')
    A(pid, 'language', 'lang.latin', 'official', N_, N_, T, 'Latin of the charters', '特许状之拉丁语')
    A(pid, 'language', 'lang.pomeranian', 'predominant', N_, N_, F, 'Pomeranian Slavic', '波美拉尼亚斯拉夫语')
    A(pid, 'ethnic_group', 'eth.pomeranian', 'ruling', N_, N_, T, 'Pomeranians', '波美拉尼亚人')
    A(pid, 'capital', cap, 'seat', N_, N_, T, nen, nzh)
for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == REST and x['attribute'] == 'capital']:
    if not any(y['is_primary'] == 'true' for y in d.t['polity_attributes'] if y['polity_id'] == REST and y['attribute'] == 'capital'):
        d.set_attribute(REST, 'capital', r['value_id'], r['role'], r['start'], is_primary='true', source=W,
                        reason='the split at 1320 left the restored kingdom\'s legacy capital row without a primary row (V8); B2b re-checks it')
A(PMN, 'capital', 'place.demmin', 'secondary', 1156, N_, F, 'Demmin, Casimir I\'s seat', '代明，卡齐米日一世之驻地')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def M(a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh)
def G(a, ay, name, yrs, p, py, pen, pzh, aen='', azh=''):
    zy = yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, 'probable', p, py, 'estimate', W, 'disputed', f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else '') + ' ' + pen,
             f'面积：Cliopatria“{name}”{zy}年多边形，{a:g}千平方公里。' + azh + pzh)
def DV(a, ay, p, py, aen, azh, pen, pzh):
    return M(a, ay, 'derived', CLIO, 'probable', p, py, 'estimate', W, 'disputed', aen + ' ' + pen, azh + pzh)
def ES(a, ay, p, py, aen, azh, pen, pzh):
    return M(a, ay, 'estimate', W, 'disputed', p, py, 'estimate', W, 'disputed', aen + ' ' + pen, azh + pzh)
EST = lambda yr, v, basis_en, basis_zh: (f'Population: estimate for {yr}, about {v} million ({basis_en}).', f'人口：{yr}年估计，约{v}百万（{basis_zh}）。')
AE = lambda yr, a, what_en, what_zh: (f'Area: estimate for {yr}, {what_en}, about {a:g} thousand km² (Cliopatria draws no usable polygon).',
                                      f'面积：{yr}年估计，{what_zh}，约{a:g}千平方公里（Cliopatria无可用多边形）。')
MEAS = {
    POL: [G(195.6, 985, 'Kingdom of Poland', '980–989', 1.0, 985, *EST(985, '1.0', 'the Polans and the conquered tribes; Gieysztor\'s order of magnitude', '波兰人及被征服诸部；吉耶什托尔之量级')),
          G(288.9, 1020, 'Kingdom of Poland', '1018–1027', 1.25, 1020, *EST(1020, '1.25', 'Bolesław I\'s realm with Lusatia and Red Ruthenia', '博莱斯瓦夫一世之国含卢萨蒂亚与红罗斯')),
          G(200.9, 1050, 'Kingdom of Poland', '1046–1055', 1.1, 1050, *EST(1050, '1.1', 'after the losses of the crisis', '危机损失之后')),
          G(256.3, 1130, 'Kingdom of Poland', '1126–1138', 1.4, 1130, *EST(1130, '1.4', 'with Pomerania under Bolesław III', '博莱斯瓦夫三世治下含波美拉尼亚'))],
    KRK: [ES(78, 1140, 0.45, 1140, *AE(1140, 78, 'the Seniorate Province (Kraków, Sieradz, Łęczyca, Gniezno and Kalisz)', '长子领（克拉科夫、谢拉兹、文奇察、格涅兹诺与卡利什）'),
             *EST(1140, '0.45', 'the senior province', '长子领')),
          ES(78, 1160, 0.5, 1160, *AE(1160, 78, 'the senior province as before', '长子领，同前'), *EST(1160, '0.5', 'the senior province', '长子领')),
          G(113.3, 1218, 'Duchy of Sandomierz', '1216–1219', 0.6, 1218, *EST(1218, '0.6', 'Lesser Poland', '小波兰'),
            aen='Cliopatria draws Kraków inside the Sandomierz layer while Leszek held both.', azh='莱谢克兼领二地时，Cliopatria将克拉科夫绘入桑多梅日图层。'),
          DV(82.7, 1235, 0.45, 1235, 'Area: derived, Cliopatria\'s Lesser Poland with Kraków (113.3 thousand km², 1216–1219) less Sandomierz, held separately by Bolesław V (30.6, 1227–1240): 82.7 thousand km².',
             '面积：推算，Cliopatria含克拉科夫之小波兰（113.3千平方公里，1216—1219年）减去博莱斯瓦夫五世另领之桑多梅日（30.6，1227—1240年）：82.7千平方公里。',
             *EST(1235, '0.45', 'Kraków without Sandomierz', '不含桑多梅日之克拉科夫')),
          G(112.9, 1260, 'Duchy of Sandomierz', '1250–1278', 0.6, 1260, *EST(1260, '0.6', 'Lesser Poland under Bolesław V', '博莱斯瓦夫五世治下之小波兰'),
            aen='Cliopatria draws Kraków inside the Sandomierz layer under Bolesław V.', azh='博莱斯瓦夫五世时，Cliopatria将克拉科夫绘入桑多梅日图层。'),
          DV(57.6, 1290, 0.5, 1290, 'Area: derived, Cliopatria\'s "Grand Duchy of Kraków" (26.9 thousand km²) and "Duchy of Sandomierz" (30.7) for 1285–1293: 57.6 thousand km².',
             '面积：推算，Cliopatria 1285—1293年“克拉科夫大公国”（26.9千平方公里）与“桑多梅日公国”（30.7）之和：57.6千平方公里。', *EST(1290, '0.5', 'Lesser Poland', '小波兰')),
          ES(76, 1310, 0.7, 1310, *AE(1310, 76, 'Lesser Poland with Władysław I\'s Sieradz, Łęczyca and Brześć', '小波兰加瓦迪斯瓦夫一世之谢拉兹、文奇察与布热希奇'), *EST(1310, '0.7', 'Władysław I\'s lands before Greater Poland', '取大波兰前瓦迪斯瓦夫一世之领地'))],
    GPL: [G(34.1, 1195, 'Duchy of Greater Poland', '1188–1201', 0.3, 1195, *EST(1195, '0.3', 'Greater Poland', '大波兰')),
          G(34.0, 1222, 'Duchy of Greater Poland', '1220–1226', 0.32, 1222, *EST(1222, '0.32', 'Greater Poland', '大波兰')),
          G(34.0, 1265, 'Duchy of Greater Poland', '1260–1271', 0.35, 1265, *EST(1265, '0.35', 'Greater Poland', '大波兰')),
          G(25.8, 1285, 'Duchy of Greater Poland', '1279–1293', 0.35, 1285, *EST(1285, '0.35', 'Greater Poland', '大波兰')),
          G(25.8, 1300, 'Duchy of Greater Poland', '1294–1304', 0.4, 1300, *EST(1300, '0.4', 'Greater Poland after the German settlement', '德意志移民后之大波兰'))],
    MAS: [G(35.9, 1140, 'Duchy of Masovia', '1139–1146', 0.2, 1140, *EST(1140, '0.2', 'Masovia with Kuyavia', '马佐夫舍含库亚维')),
          G(35.7, 1220, 'Duchy of Masovia', '1216–1226', 0.25, 1220, *EST(1220, '0.25', 'Masovia with Kuyavia and Łęczyca', '马佐夫舍含库亚维与文奇察')),
          G(31.4, 1270, 'Duchy of Masovia', '1260–1278', 0.25, 1270, *EST(1270, '0.25', 'Masovia', '马佐夫舍')),
          G(31.0, 1330, 'Duchy of Masovia', '1326–1332', 0.33, 1330, *EST(1330, '0.33', 'Masovia', '马佐夫舍'))],
    SIL: [G(29.0, 1195, 'Duchy of Silesia', '1188–1201', 0.25, 1195, *EST(1195, '0.25', 'Lower Silesia', '下西里西亚')),
          G(29.1, 1222, 'Duchy of Silesia', '1220–1226', 0.35, 1222, *EST(1222, '0.35', 'Lower Silesia with the early German settlement', '下西里西亚及早期德意志移民')),
          G(12.8, 1265, 'Duchy of Silesia', '1250–1278', 0.2, 1265, *EST(1265, '0.2', 'the Wrocław duchy after the partition of 1248', '1248年分割后之弗罗茨瓦夫公国')),
          G(19.1, 1300, 'Duchy of Silesia', '1294–1304', 0.3, 1300, *EST(1300, '0.3', 'Wrocław with Legnica', '弗罗茨瓦夫含莱格尼察'))],
    UPS: [G(12.7, 1220, 'Duchy of Opole', '1216–1235', 0.12, 1220, *EST(1220, '0.12', 'Upper Silesia', '上西里西亚')),
          G(13.0, 1260, 'Duchy of Opole', '1250–1271', 0.16, 1260, *EST(1260, '0.16', 'Upper Silesia', '上西里西亚'))],
    LEG: [ES(8.5, 1265, 0.09, 1265, *AE(1265, 8.5, 'the Legnica and Jawor lands', '莱格尼察与亚沃尔诸地'), *EST(1265, '0.09', 'the Legnica duchy', '莱格尼察公国'))],
    GLO: [G(15.8, 1255, 'Duchy of Głogów', '1250–1259', 0.1, 1255, *EST(1255, '0.1', 'the Głogów duchy', '格沃古夫公国')),
          G(13.2, 1307, 'Duchy of Głogów', '1305–1313', 0.15, 1307, *EST(1307, '0.15', 'Głogów with Ścinawa and Żagań', '格沃古夫含希齐纳瓦与扎甘')),
          ES(6.5, 1320, 0.06, 1320, *AE(1320, 6.5, 'the Głogów share after the partition of 1312', '1312年分治后之格沃古夫份地'), *EST(1320, '0.06', 'the Głogów share', '格沃古夫份地'))],
    JAW: [ES(6, 1290, 0.07, 1290, *AE(1290, 6, 'Jawor with Świdnica, Ziębice and Strzelin', '亚沃尔含希维德尼察、津比采与斯切林'), *EST(1290, '0.07', 'the duchy', '公国')),
          ES(7, 1310, 0.09, 1310, *AE(1310, 7, 'the Świdnica and Jawor lands', '希维德尼察与亚沃尔诸地'), *EST(1310, '0.09', 'the duchy', '公国')),
          ES(8.5, 1350, 0.11, 1350, *AE(1350, 8.5, 'Świdnica–Jawor reunited, without the Lusatian pledges', '复合之希维德尼察—亚沃尔，不含卢萨蒂亚抵押地'), *EST(1350, '0.11', 'the duchy', '公国'))],
    KUY: [ES(16.5, 1250, 0.12, 1250, *AE(1250, 16.5, 'Kuyavia with Łęczyca and Sieradz', '库亚维含文奇察与谢拉兹'), *EST(1250, '0.12', 'Casimir I\'s duchy', '卡齐米日一世之公国')),
          ES(4.5, 1290, 0.05, 1290, *AE(1290, 4.5, 'the Inowrocław share of Kuyavia', '库亚维之伊诺弗罗茨瓦夫份地'), *EST(1290, '0.05', 'the Inowrocław duchy', '伊诺弗罗茨瓦夫公国'))],
    PMR: [ES(18, 1250, 0.12, 1250, *AE(1250, 18, 'Pomerelia from the Łeba to the Vistula', '自韦巴河至维斯瓦河之波美雷利亚'), *EST(1250, '0.12', 'Pomerelia', '波美雷利亚')),
          ES(18.5, 1280, 0.15, 1280, *AE(1280, 18.5, 'Pomerelia with the Słupsk lands', '波美雷利亚含斯武普斯克诸地'), *EST(1280, '0.15', 'Pomerelia', '波美雷利亚'))],
    PMN: [G(29.3, 1150, 'Pomerania', '1139–1168', 0.15, 1150, *EST(1150, '0.15', 'Griffin Pomerania', '格里芬家族之波美拉尼亚')),
          G(26.8, 1178, 'Pomerania', '1177–1187', 0.16, 1178, *EST(1178, '0.16', 'Griffin Pomerania', '格里芬家族之波美拉尼亚'))]}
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

# ------------------------------------------------------------------ 8. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Baptism of Mieszko I', '梅什科一世受洗', 'evt.conversion', 966, 966, [(POL, 'party', '')],
     'Mieszko I accepted Latin Christianity, probably at Easter 966, after his marriage to Dobrawa of Bohemia; Bishop Jordan\'s mission followed (968).', '梅什科一世娶波希米亚之多布拉娃后接受拉丁基督教，或在966年复活节；约旦主教之传教随之（968年）。'),
    ('Congress of Gniezno', '格涅兹诺会议', 'evt.congress', 1000, 1000, [(POL, 'party', ''), (HRE, 'party', '')],
     'Otto III came to the tomb of St Adalbert at Gniezno (March 1000), honoured Bolesław I and founded the archbishopric of Gniezno with Kraków, Wrocław and Kołobrzeg.', '奥托三世至格涅兹诺圣阿达尔贝特之墓（1000年3月），礼遇博莱斯瓦夫一世，并设格涅兹诺大主教区，辖克拉科夫、弗罗茨瓦夫与科沃布热格。'),
    ('German–Polish War (1002–1018)', '德波战争（1002—1018年）', 'evt.war', 1002, 1018, [(POL, 'party', ''), (HRE, 'party', ''), (BOH, 'party', '')],
     'Bolesław I fought Henry II over Lusatia, Meissen and Bohemia in three wars, ended by the Peace of Bautzen (1018), which left him Lusatia and Milsko.', '博莱斯瓦夫一世与亨利二世三度争夺卢萨蒂亚、迈森与波希米亚，以包岑和约（1018年）告终，卢萨蒂亚与米尔斯科归之。'),
    ('Bolesław I\'s Kiev expedition', '博莱斯瓦夫一世之基辅远征', 'evt.war', 1018, 1018, [(POL, 'party', ''), (KIEV, 'party', '')],
     'Bolesław I took Kiev for his son-in-law Sviatopolk (August 1018) and annexed the Cherven towns.', '博莱斯瓦夫一世为其女婿斯维亚托波尔克夺取基辅（1018年8月），并取切尔文诸城。'),
    ('Coronation of Bolesław I', '博莱斯瓦夫一世加冕', 'evt.succession', 1025, 1025, [(POL, 'party', '')],
     'Bolesław I was crowned the first king of Poland at Gniezno (18 April 1025), two months before his death; Mieszko II was crowned at Christmas.', '博莱斯瓦夫一世于格涅兹诺加冕为首位波兰国王（1025年4月18日），两月后去世；梅什科二世于圣诞节加冕。'),
    ('Bretislaus I\'s invasion of Poland', '布热季斯拉夫一世入侵波兰', 'evt.invasion', 1038, 1038, [(POL, 'party', ''), (BOH, 'party', '')],
     'During the pagan reaction Bretislaus I of Bohemia sacked Gniezno and Poznań and carried off St Adalbert\'s relics; Casimir I returned with German help (1039).', '异教反动期间，波希米亚之布热季斯拉夫一世劫掠格涅兹诺与波兹南，掠走圣阿达尔贝特之圣骨；卡齐米日一世借德意志之助归国（1039年）。'),
    ('Casimir I\'s war with Miecław', '卡齐米日一世与米埃茨瓦夫之战', 'evt.war', 1041, 1047, [(POL, 'party', '')],
     'Casimir I, allied with Yaroslav the Wise, defeated the Masovian lord Miecław and his Pomeranian and Yotvingian allies (Pobiedziska 1041; 1047) and restored Masovia.', '卡齐米日一世联合智者雅罗斯拉夫，击败马佐夫舍领主米埃茨瓦夫及其波美拉尼亚与亚特维人盟友（1041年波别吉斯卡；1047年），收复马佐夫舍。'),
    ('Exile of Bolesław II', '博莱斯瓦夫二世被逐', 'evt.revolt', 1079, 1079, [(POL, 'party', '')],
     'After the execution of Bishop Stanislaus of Kraków the magnates drove Bolesław II into exile in Hungary; his brother Władysław I Herman took power.', '克拉科夫主教斯坦尼斯瓦夫被处死后，权贵逐博莱斯瓦夫二世至匈牙利；其弟瓦迪斯瓦夫一世·赫尔曼掌权。'),
    ('Battle of Hundsfeld', '犬野之战', 'evt.battle', 1109, 1109, [(POL, 'party', ''), (HRE, 'party', '')],
     'Henry V\'s invasion on Zbigniew\'s behalf failed before Głogów and Wrocław; Gallus\' account of a Polish victory at Psie Pole is disputed.', '亨利五世为兹比格涅夫入侵，于格沃古夫与弗罗茨瓦夫城下失利；加卢斯所记波兰人于犬野获胜之说存疑。', {'certainty': 'disputed'}),
    ('Polish conquest of Pomerania (1116–1122)', '波兰征服波美拉尼亚（1116—1122年）', 'evt.invasion', 1116, 1122, [(POL, 'party', '')],
     'Bolesław III subdued Pomerelia (1116) and western Pomerania with Szczecin (1121–1122); Wartislaw I did homage and paid tribute.', '博莱斯瓦夫三世征服波美雷利亚（1116年）及含什切青之西波美拉尼亚（1121—1122年）；瓦尔齐斯瓦夫一世效忠并纳贡。'),
    ('Testament of Bolesław III', '博莱斯瓦夫三世遗嘱', 'evt.partition', 1138, 1138, [(POL, 'party', 'end'), (KRK, 'party', 'start'), (GPL, 'party', 'start'), (MAS, 'party', 'start')],
     'Bolesław III\'s death (28 October 1138) put into force his division of Poland among his sons in hereditary duchies, with the Seniorate Province of Kraków and the principate for the eldest.', '博莱斯瓦夫三世去世（1138年10月28日），其将波兰分予诸子为世袭公国之遗嘱生效，长子得克拉科夫长子领与大公之位。', {'source': W + ';' + BEJ + ';' + SESH}),
    ('Frederick I\'s campaign in Poland', '腓特烈一世之波兰远征', 'evt.invasion', 1157, 1157, [(KRK, 'party', ''), (MAS, 'party', ''), (HRE, 'party', '')],
     'Frederick I invaded on behalf of Władysław II; at Krzyszkowo Bolesław IV did homage, paid tribute and promised to restore Silesia to Władysław\'s sons (done in 1163).', '腓特烈一世为瓦迪斯瓦夫二世入侵；博莱斯瓦夫四世于克日什科沃效忠、纳贡，并许将西里西亚还予瓦迪斯瓦夫诸子（1163年实现）。'),
    ('Battle of Verchen', '韦尔兴之战', 'evt.battle', 1164, 1164, [(PMN, 'party', 'phase'), (HRE, 'party', '')],
     'Henry the Lion\'s Saxons defeated Pribislav of the Obotrites and the Pomeranian dukes near Demmin (6 July 1164); the dukes kept their land under Henry.', '狮子亨利之萨克森军于代明附近击败奥博德里特之普里比斯拉夫与波美拉尼亚诸公（1164年7月6日）；诸公在亨利之下保有其地。'),
    ('Danish conquest of Arkona', '丹麦攻克阿尔科纳', 'evt.siege', 1168, 1168, [(DEN, 'party', ''), (PMN, 'party', '')],
     'Valdemar I of Denmark, with Pomeranian help, took the Rani temple fortress of Arkona and destroyed the idol of Svantevit; the Rani princes became Danish vassals.', '丹麦之瓦尔德马一世借波美拉尼亚之助攻克拉尼人神庙要塞阿尔科纳，毁斯万特维特神像；拉尼诸侯成为丹麦附庸。'),
    ('Partition of Silesia (1172)', '西里西亚分割（1172年）', 'evt.partition', 1172, 1172, [(SIL, 'party', ''), (UPS, 'party', 'start')],
     'Władysław II\'s sons divided Silesia: Bolesław I kept Wrocław, Mieszko Tanglefoot received Racibórz; Jarosław was given Opole.', '瓦迪斯瓦夫二世诸子分割西里西亚：博莱斯瓦夫一世保有弗罗茨瓦夫，乱腿者梅什科得拉齐布日；雅罗斯瓦夫得奥波莱。'),
    ('Assembly of Łęczyca (1180)', '文奇察会议（1180年）', 'evt.congress', 1180, 1180, [(KRK, 'party', ''), (MAS, 'party', '')],
     'Casimir II\'s assembly of bishops and magnates granted church privileges and made Kraków hereditary in his line, setting aside the seniority of the testament.', '卡齐米日二世召集主教与权贵会议，授教会特权，定克拉科夫由其一系世袭，搁置遗嘱之长幼原则。'),
    ('Enfeoffment of Pomerania at Lübeck', '波美拉尼亚于吕贝克受封', 'evt.treaty', 1181, 1181, [(PMN, 'party', 'end'), (HRE, 'party', '')],
     'In the camp before Lübeck Frederick I enfeoffed Bogislaw I as duke of Slavia, making Pomerania a principality of the Empire.', '腓特烈一世于吕贝克城外营中封波吉斯瓦夫一世为斯拉维亚公，波美拉尼亚成为帝国诸侯国。', {'source': W + ';' + RESI + ';' + USZ81}),
    ('Battle of Mozgawa', '莫兹加瓦之战', 'evt.battle', 1195, 1195, [(KRK, 'party', ''), (GPL, 'party', '')],
     'Mieszko III\'s attempt to take Kraków from the young Leszek the White was stopped on the Mozgawa (13 September 1195); his son Bolesław was killed.', '梅什科三世欲自少年白莱谢克手中夺取克拉科夫，于莫兹加瓦河受阻（1195年9月13日）；其子博莱斯瓦夫阵亡。'),
    ('Teutonic Order in the Chełmno Land', '条顿骑士团入海乌姆诺地区', 'evt.treaty', 1226, 1230, [(MAS, 'party', ''), (TEUT, 'party', '')],
     'Konrad I of Masovia invited the Teutonic Order against the Prussians (1226; the Golden Bull of Rimini) and ceded the Chełmno Land to it (Kruszwica, 1230).', '马佐夫舍之康拉德一世邀条顿骑士团讨伐普鲁士人（1226年；里米尼金玺诏书），并将海乌姆诺地区割予之（1230年克鲁什维察）。'),
    ('Gąsawa massacre', '加萨瓦事件', 'evt.assassination', 1227, 1227, [(KRK, 'party', 'phase'), (PMR, 'party', 'start'), (GPL, 'party', ''), (SIL, 'party', '')],
     'At an assembly of Piast dukes at Gąsawa (23–24 November 1227) Leszek the White was killed and Henry I wounded in an attack generally ascribed to Świętopełk of Pomerelia, who then ruled as an independent duke.', '皮雅斯特诸公于加萨瓦会议（1227年11月23—24日）遭袭，白莱谢克被杀，亨里克一世受伤，一般归咎于波美雷利亚之希维托佩乌克，其后以独立之公统治。', {'source': W + ';' + GAPS}),
    ('Battle of Legnica', '莱格尼察之战', 'evt.battle', 1241, 1241, [(SIL, 'party', 'phase'), (KRK, 'party', ''), (UPS, 'party', ''), (MONG, 'party', '')],
     'A Mongol army defeated Henry II the Pious with Silesian, Lesser Polish and Upper Silesian troops and Templars near Legnica (9 April 1241); Henry was killed.', '蒙古军于莱格尼察附近击败率西里西亚、小波兰与上西里西亚军队及圣殿骑士之虔诚者亨里克二世（1241年4月9日）；亨里克阵亡。'),
    ('Treaty of Christburg (1249)', '克里斯特堡条约（1249年）', 'evt.treaty', 1249, 1249, [(PMR, 'party', ''), (TEUT, 'party', '')],
     'A papal legate ended the war of Świętopełk II and the Prussians against the Teutonic Order and his brothers; the converted Prussians received rights.', '教宗特使终结希维托佩乌克二世及普鲁士人与条顿骑士团及其诸弟之战；皈依之普鲁士人获权利。'),
    ('Statute of Kalisz', '卡利什法令', 'evt.reform', 1264, 1264, [(GPL, 'party', '')],
     'Bolesław the Pious granted the Jews of Greater Poland a charter of protection (8 September 1264), later extended to the whole kingdom.', '虔诚者博莱斯瓦夫授大波兰犹太人以保护特许状（1264年9月8日），后推及全王国。'),
    ('Battle of Stolec', '斯托莱茨之战', 'evt.battle', 1277, 1277, [(LEG, 'party', ''), (SIL, 'party', '')],
     'Bolesław II the Bald of Legnica, holding Henry IV Probus captive, defeated the Wrocław army and its Głogów allies (24 April 1277).', '囚禁亨里克四世之莱格尼察秃头博莱斯瓦夫二世击败弗罗茨瓦夫军及其格沃古夫盟友（1277年4月24日）。'),
    ('Partition of the Duchy of Opole and Racibórz (1281)', '奥波莱和拉齐布日公国分割（1281年）', 'evt.partition', 1281, 1281, [(UPS, 'party', 'end')],
     'On Władysław of Opole\'s death his four sons divided the duchy into Opole, Racibórz, Bytom–Koźle and Cieszyn.', '奥波莱的瓦迪斯瓦夫去世，其四子将公国分为奥波莱、拉齐布日、比托姆—科兹莱与切申。', {'source': W + ';' + WSN81}),
    ('Treaty of Kępno', '凯普诺条约', 'evt.treaty', 1282, 1282, [(GPL, 'party', ''), (PMR, 'party', '')],
     'Mestwin II of Pomerelia made Przemysł II of Greater Poland his heir and suzerain (15 February 1282), keeping the rule for life.', '波美雷利亚之梅斯特温二世立大波兰之普热梅斯瓦夫二世为继承人与宗主（1282年2月15日），自保终身统治。'),
    ('Coronation of Przemysł II', '普热梅斯瓦夫二世加冕', 'evt.succession', 1295, 1295, [(GPL, 'party', '')],
     'Archbishop Jakub Świnka crowned Przemysł II king of Poland at Gniezno (26 June 1295), the first coronation since 1076; he was murdered at Rogoźno (8 February 1296).', '大主教雅库布·希文卡于格涅兹诺为普热梅斯瓦夫二世加冕为波兰国王（1295年6月26日），为1076年后首次加冕；其于罗戈兹诺遇害（1296年2月8日）。', {'source': W + ';' + JUREK96}),
    ('Coronation of Wenceslaus II at Gniezno', '瓦茨拉夫二世于格涅兹诺加冕', 'evt.succession', 1300, 1300, [(GPL, 'party', ''), (KRK, 'party', ''), (BOH, 'party', '')],
     'Wenceslaus II of Bohemia, duke of Kraków since 1291, took Greater Poland and was crowned king of Poland at Gniezno (1300).', '1291年起为克拉科夫公之波希米亚的瓦茨拉夫二世取得大波兰，1300年于格涅兹诺加冕为波兰国王。'),
    ('Silesian homages to John of Bohemia (1327)', '西里西亚诸公向波希米亚之约翰效忠（1327年）', 'evt.treaty', 1327, 1327, [(SIL, 'party', 'end'), (BOH, 'party', '')],
     'At three assemblies John of Luxembourg received the homage of the Upper Silesian dukes (February) and Henry VI of Wrocław\'s grant of the succession to his duchy (6 April 1327).', '卢森堡之约翰于三次会议上接受上西里西亚诸公之效忠（2月）及弗罗茨瓦夫之亨里克六世对其公国继承权之让与（1327年4月6日）。', {'source': W + ';' + PTAK27}),
    ('Bohemian seizure of Głogów (1331)', '波希米亚夺取格沃古夫（1331年）', 'evt.annexation', 1331, 1331, [(GLO, 'party', 'end'), (BOH, 'party', '')],
     'On the death of Przemko II, John of Bohemia took the Duchy of Głogów, against the claims of Przemko\'s brothers.', '普热姆科二世去世，波希米亚之约翰不顾其诸兄之继承要求，取格沃古夫公国。', {'source': W + ';' + PTAK30}),
    ('Masovian homage to Casimir III (1351)', '马佐夫舍向卡齐米日三世效忠（1351年）', 'evt.treaty', 1351, 1351, [(MAS, 'party', 'end')],
     'Siemowit III and Casimir I of Masovia became vassals of the Polish king (13 September 1351) and Płock reverted to the crown; the fief lapsed on Casimir III\'s death (1370).', '马佐夫舍之谢莫维特三世与卡齐米日一世成为波兰国王之附庸（1351年9月13日），普沃茨克归于王室；此封建关系于卡齐米日三世去世（1370年）时失效。', {'source': W + ';' + UKSW51 + ';' + KMW93})]
for en, zh, typ, s, e, links, nen, nzh, *kw in EVS:
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
d.link_event('E00576', KRK, 'party', '', source=W)      # Mongol invasion of Europe (1236–1242)
d.link_event('E00576', SIL, 'party', '', source=W)
for eid in ('E03706', 'E03710'):                         # Zawichost (1205) and Yaroslav (1245): Lesser Poland
    for ep in [x for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == POL]:
        ep['polity_id'] = KRK
        d._touch('event_polities'); d._note('set_event_link', f'{eid};{POL}->{KRK}', 'the Duchy of Kraków after the split (R2 b)', W)
d.link_event('E03706', MAS, 'party', '', source=W)      # Konrad I fought at Zawichost with Leszek

# ------------------------------------------------------------------ 9. records (exclusions.csv)
XR = []
def X(**kw):
    XR.append(d.add_exclusion(region_id=CE, **kw))
X(name_en='Miecław\'s state in Masovia', name_zh='马佐夫舍之米埃茨瓦夫国', start=1037, end=1047, start_precision='circa', end_precision='exact', outcome='i4', related_polity_id=POL, source=W,
  reason_en='Tested (S230 C038): Miecław, Mieszko II\'s cupbearer, held Masovia during the crisis of the 1030s with Pomeranian and Yotvingian allies until Casimir I and Yaroslav the Wise '
            'defeated him (1047). One ruler, known from Gallus Anonymus (c. 1115) and the Russian Primary Chronicle, with no successor and under about ten years (I4; I3).',
  reason_zh='经检验（S230 C038）：梅什科二世之司酒官米埃茨瓦夫于1030年代危机中据马佐夫舍，得波美拉尼亚人与亚特维人之助，至卡齐米日一世与智者雅罗斯拉夫败之（1047年）。仅一位统治者，'
            '见于无名氏加卢斯（约1115年）与《往年纪事》，无继承者且不足十年（I4；I3）。')
X(name_en='Rani of Rügen before the Danish conquest', name_zh='丹麦征服前吕根岛之拉尼人', start=1100, end=1168, start_precision='circa', end_precision='exact', outcome='i4', related_polity_id='', source=W,
  reason_en='Tested (S230 C039; D5 a): the Rani held Rügen with the temple of Svantevit at Arkona, whose priest Helmold (c. 1170) rated above their king, and raided Denmark; the only '
            'king named before 1168 is Tetzlav (Saxo Grammaticus, c. 1200, for 1164). No two successive rulers in a contemporary record (I4, the S227 R1 a reading).',
  reason_zh='经检验（S230 C039；D5 a）：拉尼人据吕根岛，阿尔科纳有斯万特维特神庙，赫尔莫尔德（约1170年）称其祭司之地位高于其王，并劫掠丹麦；1168年前唯一载名之王为泰茨拉夫（萨克索·格拉玛提库斯，约1200年，记1164年事）。'
            '同时代记载中无两代相继之统治者（I4，S227 R1 a解读）。')
X(name_en='Principality of Rügen under the Wizlawids', name_zh='维兹拉夫家族之吕根公国', start=1168, end=1325, start_precision='exact', end_precision='exact', outcome='i5_v3', related_polity_id=DEN, source=W,
  reason_en='Tested (S230 C039; D5 a): after the fall of Arkona (1168) Tetzlav, Jaromar I and the Wizlawid princes held Rügen and its mainland as vassals of the Danish kings, fought in '
            'their raids on Pomerania (1177–1185) and the Bay of Greifswald (1184), and later also held lands of Brandenburg and the Empire, until the line died out (1325) and Rügen '
            'passed to Pomerania-Wolgast. Their wars were their overlords\' (I5 V3). Under D5 b a polity 1168–1325.',
  reason_zh='经检验（S230 C039；D5 a）：阿尔科纳陷落（1168年）后，泰茨拉夫、雅罗马尔一世及维兹拉夫家族诸侯以丹麦国王附庸身份领有吕根岛及其大陆部分，参与其劫掠波美拉尼亚（1177—1185年）及格赖夫斯瓦尔德湾之战'
            '（1184年），后亦领勃兰登堡与帝国之封地，至其家族绝嗣（1325年），吕根归波美拉尼亚-沃尔加斯特。其战事乃宗主之战事（I5 V3）。若取D5 b则1168—1325年为政权。')
X(name_en='Duchy of Pomerania as a principality of the Empire', name_zh='作为帝国诸侯国之波美拉尼亚公国', start=1181, end=1637, start_precision='exact', end_precision='exact', outcome='filter',
  related_polity_id=HRE, source=W + ';' + RESI,
  reason_en='S230 C040, R1 a: from the enfeoffment at Lübeck (1181) the Griffin dukes held Pomerania as princes of the Empire without an electoral vote (a Danish vassal 1185–1227; '
            'divided into Wolgast and Stettin from 1295), until their extinction (1637): the HRE filter (I5 table; v1.54 case note). The years 1138–1181 are a polity (P02051, D4 a).',
  reason_zh='S230 C040，R1 a：自吕贝克受封（1181年）起，格里芬家族诸公以无选帝侯票之帝国诸侯身份领有波美拉尼亚（1185—1227年为丹麦附庸；1295年起分为沃尔加斯特与什切青），至其绝嗣（1637年）：'
            '属神圣罗马帝国过滤条件（I5表；v1.54案例）。1138—1181年为政权（P02051，D4 a）。')
X(name_en='Lesser duchies of the Piast lines (Sandomierz, Łęczyca, Sieradz, Kalisz, Gniezno, Brześć and Dobrzyń)', name_zh='皮雅斯特诸系之次级公国（桑多梅日、文奇察、谢拉兹、卡利什、格涅兹诺、布热希奇与多布任）',
  start=1146, end=1327, start_precision='exact', end_precision='exact', outcome='i5_v3', related_polity_id=KRK, source=W,
  reason_en='Tested (S230 C048; D2 a): appanages assigned and reassigned within one line (S184 R4 a): Sandomierz went with Kraków to the Lesser Polish line (Henry 1146–1166, Casimir II, '
            'Leszek\'s widow and Bolesław V to 1243); Łęczyca and Sieradz with Masovia and Kuyavia (Konrad I, Casimir I, Leszek the Black, Władysław I); Kalisz and Gniezno within Greater '
            'Poland (1181–1279); Brześć (Władysław I, 1267–1306) and Dobrzyń (Siemowit and his sons, 1267–1327, under Władysław I\'s guardianship from 1312) within the Kuyavian line. '
            'None was held by a line of its own for about 25 years with its own war (D2 a). Under D2 b all lesser lines are recorded so.',
  reason_zh='经检验（S230 C048；D2 a）：同一家系内分授与改授之封地（S184 R4 a）：桑多梅日随克拉科夫归小波兰一系（亨里克1146—1166年、卡齐米日二世、莱谢克遗孀及博莱斯瓦夫五世至1243年）；文奇察与谢拉兹'
            '随马佐夫舍与库亚维（康拉德一世、卡齐米日一世、黑莱谢克、瓦迪斯瓦夫一世）；卡利什与格涅兹诺属大波兰（1181—1279年）；布热希奇（瓦迪斯瓦夫一世，1267—1306年）与多布任（谢莫维特及其诸子，1267—1327年，'
            '1312年起受瓦迪斯瓦夫一世监护）属库亚维一系。无一由自有一系领有约25年并自有战事（D2 a）。若取D2 b，则所有次级诸系皆如此记录。')
X(name_en='Upper Silesian duchies after 1281 (Opole, Racibórz, Bytom–Koźle, Cieszyn)', name_zh='1281年后之上西里西亚诸公国（奥波莱、拉齐布日、比托姆—科兹莱、切申）', start=1281, end=1327,
  start_precision='exact', end_precision='exact', outcome='i5_v3', related_polity_id=BOH, source=W + ';' + WSN81 + ';' + PTAK27,
  reason_en='Tested (S230 C053; D2 a): Władysław of Opole\'s sons divided the duchy (1281); Casimir of Bytom did homage to Wenceslaus II of Bohemia (1289) and Bolko of Opole, Mieszko of '
            'Cieszyn and Przemysław of Racibórz allied with him as his vassals (1291–1292), serving in his wars for Kraków; all did homage to John of Bohemia in 1327. No lasting independent '
            'period of about 25 years (I5 V3).',
  reason_zh='经检验（S230 C053；D2 a）：奥波莱的瓦迪斯瓦夫诸子分其公国（1281年）；比托姆的卡齐米日向波希米亚之瓦茨拉夫二世效忠（1289年），奥波莱的博尔科、切申的梅什科与拉齐布日的普热梅斯瓦夫以其附庸身份与之结盟'
            '（1291—1292年），参与其争夺克拉科夫之战；1327年皆向波希米亚之约翰效忠。无约25年之持续独立时期（I5 V3）。')
X(name_en='Later Silesian partitions (Legnica–Brzeg 1311, Żagań, Oleśnica and Ścinawa 1312, Jawor 1312–1346, Ziębice 1322)', name_zh='其后之西里西亚分割（1311年莱格尼察—布热格，1312年扎甘、奥莱希尼察与希齐纳瓦，1312—1346年亚沃尔，1322年津比采）',
  start=1311, end=1346, start_precision='exact', end_precision='exact', outcome='i5_v3', related_polity_id=BOH, source=W + ';' + PTAK27 + ';' + PTAK30,
  reason_en='Tested (S230 C053; D2 a): the shares divided off from Wrocław (Legnica–Brzeg, 1311), Głogów (Żagań, Oleśnica, Ścinawa, 1312) and Świdnica (Ziębice, 1322) did homage to John '
            'of Bohemia in 1329–1336, within about 25 years (I5 V3); Henry I\'s Jawor (1312–1346) acted with Świdnica in the Wittelsbach alliance and reverted to Bolko II on his death, '
            'an appanage within the Świdnica line (S184 R4 a).',
  reason_zh='经检验（S230 C053；D2 a）：自弗罗茨瓦夫（莱格尼察—布热格，1311年）、格沃古夫（扎甘、奥莱希尼察、希齐纳瓦，1312年）与希维德尼察（津比采，1322年）分出之份地，于1329—1336年向波希米亚之约翰效忠，'
            '均在约25年之内（I5 V3）；亨里克一世之亚沃尔（1312—1346年）在维特尔斯巴赫同盟中与希维德尼察同进退，其死后归博尔科二世，为希维德尼察一系内之封地（S184 R4 a）。')
X(name_en='Duchy of Masovia as a fief of the Polish crown', name_zh='作为波兰王室封地之马佐夫舍公国', start=1351, end=1526, start_precision='exact', end_precision='exact', outcome='i5_v3', related_polity_id=REST,
  source=W + ';' + UKSW51 + ';' + KMW93,
  reason_en='S230 C043, D1 a: from the homage of 1351 the Masovian dukes held their lands of the Polish kings; the fief lapsed on Casimir III\'s death (1370) and Siemowit III ruled freely '
            'to 1381, his sons did homage to Władysław II Jagiełło (1388), fought in the kingdom\'s wars against the Teutonic Order (Grunwald, 1410) and held Bełz of the crown to 1462; '
            'the duchy was incorporated on Janusz III\'s death (1526). Under D1 b Masovia is a polity to 1526.',
  reason_zh='S230 C043，D1 a：自1351年效忠起，马佐夫舍诸公以其地受封于波兰国王；此封建关系于卡齐米日三世去世（1370年）时失效，谢莫维特三世自主统治至1381年，其诸子向瓦迪斯瓦夫二世·雅盖沃效忠（1388年），'
            '参与王国对条顿骑士团之战（格伦瓦尔德，1410年），并受封贝尔兹至1462年；公国于雅努什三世去世（1526年）时并入。若取D1 b则马佐夫舍为政权至1526年。')
assert XR == ['X0929', 'X0930', 'X0931', 'X0932', 'X0933', 'X0934', 'X0935', 'X0936'], XR

# ------------------------------------------------------------------ 10. administrations (W10)
for kw in [
        dict(name_en='Silesian duchies under the Bohemian crown (1327–1526)', name_zh='波希米亚王冠下之西里西亚诸公国（1327—1526年）', type='client_state', start=1327, end=1526, admin_polity_ids=BOH,
             native_polity_id=SIL, present_day_codes='POL;CZE', source_extra=PTAK27,
             note_en='The Piast duchies of Silesia as fiefs of the kings of Bohemia from the homages of 1327–1336 (Wrocław and Głogów in direct rule; Świdnica–Jawor from 1368/1392), '
                     'confirmed by Casimir III at Trenčín (1335) and Namysłów (1348); from 1526 under the Habsburgs as kings of Bohemia.',
             note_zh='自1327—1336年诸效忠起，西里西亚之皮雅斯特诸公国为波希米亚国王之封地（弗罗茨瓦夫与格沃古夫直辖；希维德尼察—亚沃尔自1368/1392年起），卡齐米日三世于特伦钦（1335年）与纳穆斯武夫（1348年）'
                     '确认之；1526年起归作为波希米亚国王之哈布斯堡家族。'),
        dict(name_en='Duchy of Masovia under the Polish crown (1351–1526)', name_zh='波兰王室下之马佐夫舍公国（1351—1526年）', type='client_state', start=1351, end=1526, admin_polity_ids=REST,
             native_polity_id=MAS, present_day_codes='POL', source_extra=UKSW51,
             note_en='The Masovian Piasts as vassals of the Polish kings (1351–1370, 1388–1526; free under Siemowit III 1370–1381), until the duchy\'s incorporation as the Masovian Voivodeship (1526).',
             note_zh='马佐夫舍皮雅斯特为波兰国王之附庸（1351—1370、1388—1526年；1370—1381年谢莫维特三世自主），至公国并为马佐夫舍省（1526年）。'),
        dict(name_en='Rügen under the Danish crown (1168–1325)', name_zh='丹麦王室下之吕根（1168—1325年）', type='client_state', start=1168, end=1325, admin_polity_ids=DEN,
             present_day_codes='DEU', wikidata='Q571428',
             note_en='The Wizlawid princes of Rügen as Danish vassals after the fall of Arkona (recorded i5_v3, X0931), until the line died out (1325).', note_zh='阿尔科纳陷落后作为丹麦附庸之维兹拉夫家族吕根诸侯（记为i5_v3，X0931），至其家族绝嗣（1325年）。')]:
    extra = kw.pop('source_extra', '')
    d.add_administration(certainty='probable', source=W + (';' + extra if extra else ''), **kw)

# ------------------------------------------------------------------ 11. relations
REL = [(KRK, POL, 'split_from', 1138, '', 'The Seniorate Province of the testament (1138).', '遗嘱所定之长子领（1138年）。', 'probable'),
       (GPL, POL, 'split_from', 1138, '', 'Mieszko III\'s share of the testament (1138).', '梅什科三世依遗嘱所得之份地（1138年）。', 'probable'),
       (MAS, POL, 'split_from', 1138, '', 'Bolesław IV\'s share of the testament (1138).', '博莱斯瓦夫四世依遗嘱所得之份地（1138年）。', 'probable'),
       (SIL, KRK, 'split_from', 1163, '', 'Restored to Władysław II\'s sons by Bolesław IV under Frederick I\'s settlement (1163).', '依腓特烈一世之安排，博莱斯瓦夫四世将其还予瓦迪斯瓦夫二世诸子（1163年）。', 'probable'),
       (UPS, SIL, 'split_from', 1172, '', 'Mieszko Tanglefoot\'s share at the partition of 1172.', '1172年分割中乱腿者梅什科之份地。', 'probable'),
       (LEG, SIL, 'split_from', 1248, '', 'Bolesław II the Bald\'s share at the partition of 1248.', '1248年分割中秃头博莱斯瓦夫二世之份地。', 'probable'),
       (GLO, LEG, 'split_from', 1251, '', 'Ceded to Konrad I by Bolesław II (1251).', '博莱斯瓦夫二世让予康拉德一世（1251年）。', 'probable'),
       (JAW, LEG, 'split_from', 1278, '', 'Bolko I\'s and Bernard\'s share on Bolesław II\'s death (1278).', '博莱斯瓦夫二世去世时博尔科一世与伯纳德之份地（1278年）。', 'probable'),
       (KUY, MAS, 'split_from', 1233, '', 'Granted by Konrad I to Casimir I as a hereditary duchy.', '康拉德一世授卡齐米日一世为世袭公国。', 'probable'),
       (PMR, KRK, 'split_from', 1227, '', 'Świętopełk II threw off the Polish dukes\' rule (1227).', '希维托佩乌克二世摆脱波兰诸公之统治（1227年）。', 'probable'),
       (LEG, SIL, 'merged_into', 1290, '', 'Henry V of Legnica succeeded at Wrocław and held both duchies (1290–1311).', '莱格尼察之亨里克五世继位弗罗茨瓦夫，兼领二公国（1290—1311年）。', 'probable'),
       (GPL, KRK, 'merged_into', 1314, '', 'Władysław I took Greater Poland (1314); crowned king of both in 1320.', '瓦迪斯瓦夫一世取大波兰（1314年）；1320年加冕为二地之王。', 'probable'),
       (PMR, GPL, 'merged_into', 1294, '', 'Przemysł II took direct rule under the Treaty of Kępno (1294).', '普热梅斯瓦夫二世依凯普诺条约直接统治（1294年）。', 'probable'),
       (KRK, REST, 'succeeded_by', 1320, '', 'Władysław I\'s coronation at Kraków (1320).', '瓦迪斯瓦夫一世于克拉科夫加冕（1320年）。', 'probable'),
       (KUY, REST, 'merged_into', 1320, '', 'The Inowrocław dukes held their duchies as fiefs of the restored kingdom.', '伊诺弗罗茨瓦夫诸公以其公国为复兴王国之封地。', 'probable'),
       (SIL, BOH, 'merged_into', 1327, '', 'Henry VI\'s homage and grant of the succession to John of Bohemia (1327), effective on his death (1335).', '亨里克六世向波希米亚之约翰效忠并让与继承权（1327年），于其去世时（1335年）生效。', 'probable'),
       (GLO, BOH, 'merged_into', 1331, '', 'John of Bohemia took Głogów on Przemko II\'s death (1331).', '普热姆科二世去世时波希米亚之约翰取格沃古夫（1331年）。', 'probable'),
       (JAW, BOH, 'merged_into', 1368, '', 'Passed to Bohemia under the treaty of 1353, after Agnes\' life rule (1392).', '依1353年条约，于阿格尼丝终身统治后（1392年）归波希米亚。', 'probable'),
       (PMN, HRE, 'member_of', 1181, '', 'Enfeoffed as an imperial principality at Lübeck (1181); filter thereafter (X0932).', '于吕贝克受封为帝国诸侯国（1181年）；此后为过滤条件所排除（X0932）。', 'probable'),
       (PMN, POL, 'split_from', 1138, '', 'Free of the Polish homage on Bolesław III\'s death (1138).', '博莱斯瓦夫三世去世时摆脱对波兰之效忠（1138年）。', 'probable')]
existing = {(r['from_id'], r['to_id'], r['type']) for r in d.t['relations']}
for f_, t_, typ, s, e, en, zh, cert in REL:
    if (f_, t_, typ) not in existing:
        d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, checked 2026-11-19); flags (§7c): none attested for B2a
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(POL, 'Kingdom of Poland', 'same', 'Q5124786', 'Snapshots 962–1138 (107.6 to 425.0 thousand km²); the layer\'s 1305–1449 snapshots belong to the restored kingdom (P02040)', '快照962—1138年（107.6至425.0千平方公里）；该图层1305—1449年之快照属复兴王国（P02040）')
CW(POL, '(Kingdom of Poland)', 'composite', 'Q5124786', 'Composite 962–1138 (same polygons); 1305–1449 the restored kingdom', '复合体962—1138年（多边形相同）；1305—1449年为复兴王国')
CW(KRK, 'Grand Duchy of Kraków', 'same', 'Q11750541', 'Snapshots 1279–1293 (26.8 to 26.9 thousand km²); Cliopatria draws the Kraków land inside the holder\'s duchy at other times', '快照1279—1293年（26.8至26.9千平方公里）；其他时期Cliopatria将克拉科夫地绘入领有者之公国')
CW(KRK, 'Duchy of Sandomierz', 'contains', 'Q16933165', 'Snapshots 1139–1304 (25.7 to 142.2 thousand km²), with Kraków while one duke held both (recorded with the lesser duchies, X0933)', '快照1139—1304年（25.7至142.2千平方公里），一公兼领时含克拉科夫（与次级诸公国一并记录，X0933）')
CW(GPL, 'Duchy of Greater Poland', 'same', 'Q1515009', 'Snapshots 1139–1304 (15.5 to 116.9 thousand km²; with the Kraków land 1177–1187, 1202–1205 and 1227–1235); our span to 1314', '快照1139—1304年（15.5至116.9千平方公里；1177—1187、1202—1205、1227—1235年含克拉科夫地）；本库至1314年')
CW(GPL, 'Duchy of Kalisz', 'contains', 'Q16570037', 'Snapshots 1210–1219 (2.8 thousand km²), a share within Greater Poland (X0933)', '快照1210—1219年（2.8千平方公里），大波兰内之份地（X0933）')
CW(GPL, 'Duchy of Kuyavia', 'contains', '', 'Snapshots 1188–1205 (6.5 to 6.8 thousand km²): Kuyavia held by Mieszko III\'s son Bolesław (1186–1195), before the duchy of 1233 (P02049)', '快照1188—1205年（6.5至6.8千平方公里）：梅什科三世之子博莱斯瓦夫领库亚维（1186—1195年），早于1233年之公国（P02049）')
CW(MAS, 'Duchy of Masovia', 'same', 'Q2361927', 'Snapshots 1139–1351 (25.9 to 166.5 thousand km²; with the Kraków land 1147–1176)', '快照1139—1351年（25.9至166.5千平方公里；1147—1176年含克拉科夫地）')
CW(MAS, 'Duchy of Łęczyca', 'contains', 'Q5311396', 'Snapshot 1139–1146 (8.8 thousand km²), Salomea\'s dower within Masovia', '快照1139—1146年（8.8千平方公里），马佐夫舍内萨洛梅亚之寡妇产')
CW(SIL, 'Duchy of Silesia', 'same', 'Q568638', 'Snapshots 1139–1304 (12.8 to 121.8 thousand km²); our span from 1163 (date_check: start −24, D3 a)', '快照1139—1304年（12.8至121.8千平方公里）；本库自1163年（date_check：起年早24年，D3 a）')
CW(SIL, 'Duchy of Wrocław', 'part', '', 'Snapshots 1169–1201 (5.9 to 12.6 thousand km²), the Wrocław land within the duchy', '快照1169—1201年（5.9至12.6千平方公里），公国内之弗罗茨瓦夫地')
CW(UPS, 'Duchy of Opole', 'same', 'Q5311376', 'Snapshots 1177–1284 (6.5 to 95.2 thousand km²; with the Kraków land 1210–1215); 1285–1304 the Opole duchy after the partition (X0934)', '快照1177—1284年（6.5至95.2千平方公里；1210—1215年含克拉科夫地）；1285—1304年为分割后之奥波莱公国（X0934）')
CW(LEG, 'Duchy of Legnica', 'same', 'Q570740', 'Snapshots 1279–1313 (2.4 thousand km², an undersized polygon); our span 1248–1290 (date_check), Legnica with Wrocław 1290–1311', '快照1279—1313年（2.4千平方公里，多边形偏小）；本库1248—1290年（date_check），1290—1311年莱格尼察与弗罗茨瓦夫合一')
CW(GLO, 'Duchy of Głogów', 'same', 'Q684501', 'Snapshots 1250–1313 (3.0 to 15.8 thousand km²)', '快照1250—1313年（3.0至15.8千平方公里）')
CW(JAW, 'Duchy of Jawor', 'same', 'Q561204', 'Snapshots 1279–1313 (1.1 to 3.6 thousand km², undersized polygons); our span to 1368 (date_check)', '快照1279—1313年（1.1至3.6千平方公里，多边形偏小）；本库至1368年（date_check）')
CW(PMN, 'Pomerania', 'same', 'Q696640', 'Snapshots 1139–1187 (26.7 to 29.3 thousand km²); our span ends 1181 (D4 a; date_check: end −6)', '快照1139—1187年（26.7至29.3千平方公里）；本库止于1181年（D4 a；date_check：止年早6年）')
for pid in (KRK, GPL, MAS, SIL):
    CW(pid, '(Duchies of Poland)', 'composite', '', 'Cliopatria\'s composite of the Polish duchies 1139–1304 (175.9 to 224.8 thousand km²)', 'Cliopatria之波兰诸公国复合体1139—1304年（175.9至224.8千平方公里）')

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: #5 Kamakura and #6 Western Qin (ordinary medieval kingdoms), the Holy Roman Empire and Bohemia (S231), Denmark and Sweden (S228–S229).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
DS_ = g('D', 'A small duchy among stronger neighbours.', '强邻之间之小公国。')
DG = g('C', 'Ducal rule with magnates and castellans.', '公爵与权贵及堡主共治。')
SET = g('B', 'German-law towns and villages founded.', '依德意志法建立城镇与村庄。')
RT = {}
RT[POL] = [CC(g('C', 'Slave and fur trade; silver hoards.', '奴隶与毛皮贸易；白银窖藏。'), g('B', 'Conquered Silesia and Lesser Poland.', '征服西里西亚与小波兰。'), g('C', 'Baptism and first churches.', '受洗与最早之教堂。'), TC,
              g('C', 'Retinue state of fortified centres.', '以设防中心为基础之扈从国家。'), OC),
           CC(OC, g('A', 'Bolesław I held off Henry II, took Kiev.', '博莱斯瓦夫一世抵御亨利二世，夺取基辅。'), g('B', 'Archbishopric of Gniezno; royal crown.', '格涅兹诺大主教区；王冠。'), TC,
              g('B', 'Royal coronation; retinue of thousands.', '王室加冕；数千扈从。'), g('C', 'Pagan reaction and revolt after 1031.', '1031年后之异教反动与起义。')),
           CC(OC, g('C', 'Recovered Silesia; Bolesław II\'s Kiev wars.', '收复西里西亚；博莱斯瓦夫二世之基辅战事。'), OC, TC, g('C', 'Restored rule from Kraków; Bolesław II crowned.', '自克拉科夫重建统治；博莱斯瓦夫二世加冕。'), OC),
           CC(OC, g('B', 'Repelled Henry V; conquered Pomerania.', '击退亨利五世；征服波美拉尼亚。'), g('B', 'Gallus Anonymus, first Polish chronicle.', '无名氏加卢斯，首部波兰编年史。'), TC, DG, OC)]
RT[KRK] = [CC(OC, OC, OC, TC, g('C', 'High duke resisted by his brothers.', '大公遭诸弟抵制。'), OC),
           CC(OC, g('C', 'Submitted to Frederick I (1157).', '向腓特烈一世屈服（1157年）。'), OC, TC, g('C', 'Seniority rule, contested.', '长幼继承原则，屡遭争夺。'), OC),
           CC(OC, OC, g('B', 'Kadłubek\'s chronicle; Cistercian houses.', '卡德乌贝克之编年史；熙笃会修院。'), TC, g('C', 'Łęczyca privileges; magnate influence.', '文奇察特权；权贵影响。'), OC),
           CC(OC, g('D', 'Routed by the Mongols (1241).', '为蒙古人所溃（1241年）。'), OC, TC, g('D', 'Kraków passed between rival lines.', '克拉科夫辗转于诸系之间。'), g('D', 'Mongol devastation.', '蒙古之蹂躏。')),
           CC(g('B', 'Wieliczka and Bochnia salt mines.', '维利奇卡与博赫尼亚盐矿。'), g('C', 'Mongol raids repeated (1259).', '蒙古一再劫掠（1259年）。'), OC, SET, DG, OC),
           CC(OC, OC, OC, SET, g('C', 'Rapid changes of ruler.', '统治者更迭频繁。'), OC),
           CC(OC, g('C', 'Lost Pomerelia to the Order.', '波美雷利亚失于骑士团。'), OC, TC, g('C', 'Reunification under one duke.', '一公之下之再统一。'), OC)]
RT[GPL] = [CC(OC, OC, OC, TC, DG, OC), CC(OC, g('C', 'Civil war; Silesian occupation.', '内战；西里西亚占领。'), OC, TC, g('D', 'Duchy contested and partitioned.', '公国遭争夺与分割。'), OC),
           CC(OC, g('C', 'Wars with Brandenburg over Santok.', '与勃兰登堡争夺桑托克之战。'), g('C', 'Statute of Kalisz (1264).', '《卡利什法令》（1264年）。'), SET, DG, OC),
           CC(OC, OC, g('C', 'Royal coronation at Gniezno (1295).', '格涅兹诺王室加冕（1295年）。'), SET, g('B', 'Przemysł II united Greater Poland and Pomerelia.', '普热梅斯瓦夫二世统一大波兰与波美雷利亚。'), OC),
           CC(OC, OC, OC, TC, g('D', 'Contested by three claimants.', '三方争夺。'), OC)]
RT[MAS] = [CC(OC, OC, OC, TC, DG, OC), CC(OC, g('C', 'Prussian raids; called in the Order.', '普鲁士人劫掠；召骑士团。'), OC, TC, DG, OC),
           CC(OC, g('C', 'Lithuanian raids; Siemowit I killed.', '立陶宛人劫掠；谢莫维特一世遇害。'), OC, TC, DS_, OC), CC(OC, OC, OC, TC, g('D', 'Divided among three brothers.', '三兄弟分治。'), OC)]
RT[SIL] = [CC(OC, OC, OC, TC, DG, OC),
           CC(g('B', 'Settlement, mining at Złotoryja, towns.', '移民、兹沃托雷亚采矿与城镇。'), g('B', 'Strongest Piast army until Legnica.', '莱格尼察之战前最强之皮雅斯特军队。'), g('B', 'Trzebnica; St Hedwig\'s foundations.', '切布尼察；圣海德维希之创建。'), SET,
              g('B', 'Henry I ruled three duchies.', '亨里克一世统治三公国。'), OC),
           CC(OC, OC, g('B', 'Henry IV\'s court and minnesang.', '亨里克四世之宫廷与恋歌。'), SET, g('C', 'Partitions among brothers.', '兄弟分治。'), OC),
           CC(g('B', 'Wrocław a Hanseatic trading city.', '弗罗茨瓦夫为汉萨商业城市。'), OC, OC, SET, g('C', 'Guardianships, then Bohemian vassalage.', '监护，继而为波希米亚附庸。'), OC)]
RT[UPS] = [CC(OC, g('C', 'Mieszko seized Kraków (1210).', '梅什科夺取克拉科夫（1210年）。'), OC, TC, DG, OC), CC(OC, OC, OC, SET, DG, OC)]
RT[LEG] = [CC(OC, g('C', 'Bolesław II\'s feuds; Stolec (1277).', '博莱斯瓦夫二世之争斗；斯托莱茨之战（1277年）。'), OC, SET, DS_, OC)]
RT[GLO] = [CC(OC, OC, OC, SET, DS_, OC), CC(OC, g('C', 'Henry III occupied Greater Poland.', '亨里克三世占据大波兰。'), OC, SET, DG, OC), CC(OC, OC, OC, TC, DS_, OC)]
RT[JAW] = [CC(OC, g('C', 'Bolko I\'s border castles.', '博尔科一世之边境城堡。'), g('C', 'Krzeszów abbey refounded.', '重建克热舒夫修道院。'), SET, DS_, OC), CC(OC, OC, OC, SET, DS_, OC),
           CC(OC, g('C', 'Withstood John of Bohemia (1345).', '抵御波希米亚之约翰（1345年）。'), g('C', 'Świdnica parish church; Bolko II\'s court.', '希维德尼察教区教堂；博尔科二世之宫廷。'), SET, DS_, OC)]
RT[KUY] = [CC(OC, OC, OC, TC, DS_, OC), CC(OC, OC, OC, TC, DS_, OC)]
RT[PMR] = [CC(g('C', 'Gdańsk trade on the Vistula.', '维斯瓦河上之格但斯克贸易。'), g('C', 'Fought the Teutonic Order.', '与条顿骑士团交战。'), g('C', 'Oliva Abbey.', '奥利瓦修道院。'), TC, DG, OC),
           CC(OC, OC, OC, TC, DS_, OC)]
RT[PMN] = [CC(OC, g('C', 'Raided Konghelle; resisted crusaders.', '劫掠孔赫勒；抵御十字军。'), g('C', 'Christianisation by Otto of Bamberg.', '班贝格的奥托之基督教化。'), TC, DG, OC), CC(OC, OC, OC, TC, DS_, OC)]
RSRC = {pid: W for pid in ALL}
RSRC.update({POL: W + ';' + BEJ, KRK: W + ';' + BEJ, SIL: W + ';' + PTAK27, MAS: W + ';' + KMW93})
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
