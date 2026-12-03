"""S231 — S3-G09-B1: antiquity and the early Middle Ages, the Holy Roman Empire (843–1806) and Bohemia.
Legacy polities checked, re-phased and sourced: the Hunnic Empire (P00184), the Avar Khaganate (P00256), Samo's Empire (P00272), Carantania
(P00285), Great Moravia (P00335), the Holy Roman Empire (P00338) and the Kingdom of Bohemia (P00355). Adds (S230 screening): the Kingdom of
Noricum, the Kingdom of the Marcomanni, the Kingdom of the Rugii, the Kingdom of the Thuringii and the Obotrite principality (two polities
under D1 a); tests: under D2 a, D3 a and D4 a the Agilolfing Duchy of Bavaria (763–787), the Kingdom of the Veleti and the Lutician
Federation are added; records (X0923–X0928): the Heruli (i4), Alamannia (i5_v3), the Duchy of Thuringia (i4), Nitra (i4), the stem duchies
(filter, R1 a) and Henry the Lion's duchies (i5_v1, D5 a). PROPOSED and APPLIED 2026-11-19 (S231; all a). Report notes/sessions/2026-11-19-S231-G09-B1.md.
Template: changes/S229_G08_B2.py (adds as in S228_G08_B1.py).

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Obotrites (C023): 'a' two polities: the principality of the Frankish annals (c. 789–844, Witzan to Gostomysl) and the Nakonid
     and Niklotid principality (c. 954–1160): the record breaks for more than a century (§3.3, S227 R1 a reading) and Nako's house is not
     attested as Witzan's | 'b' one polity c. 789–1160 (the annals' silence read as missing records; the confederation and its princes went on).
  D2 The Agilolfing Duchy of Bavaria (C015): 'a' a polity 763–787 (Tassilo III's own wars, synods and alliances after his desertion of 763,
     to his submission at the Lechfeld, 3 October 787; nominal start c. 555, nominal end 788) | 'b' recorded i5_v3 (a duchy of Francia
     whose duke had sworn vassalage in 757; his acts were a rebel vassal's).
  D3 The Veleti (C022): 'a' a polity c. 789–c. 823 (Dragowit; Liub, Milegast and Celadrag: a dated succession in the Royal Frankish Annals)
     | 'b' recorded i1 (paramount kings over the Wilzi tribes whose rule beyond their own tribe is not shown; Louis the Pious arbitrated 823).
  D4 The Lutici (C036): 'a' a polity 983–1057 (an assembly federation that made war and treaties for its tribes, S227 R2 a reading) | 'b'
     recorded non_polity (a cult league of tribes in temporary alliances).
  D5 Henry the Lion (C045; R1 a): 'a' recorded i5_v1 (F3 met by his investiture of the Wendish bishoprics from 1154, but his duchies were
     the king's to grant and to take: Conrad III's grant of 1142, Frederick I's of 1156 and the deprivation of 1180) | 'b' a polity 1154–1180.
  D6 Carantania's end (C021): 'a' c. 743 (Boruth's submission to Odilo of Bavaria: tribute, hostages and later princes raised by the
     Bavarians; nominal end 828) | 'b' 772 (Tassilo III's conquest) | 'c' 828 (legacy: the princes replaced by counts).
  D7 The Hunnic Empire's start (C007): 'a' c. 400 (Uldin, the first Hunnic ruler named in contemporary sources; Ammianus, writing c. 390,
     says the Huns had no kings; nominal start c. 370) | 'b' c. 370 (legacy).

Run from the repo root:  python changes/S231_G09_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S231')
DATE = '2026-11-19'
W = 'enwiki'
CE = 'reg.central_europe'
CLIO = 'cliopatria'
HUN, AVR, SAMO, CAR, GMO, HRE, BOH = 'P00184', 'P00256', 'P00272', 'P00285', 'P00335', 'P00338', 'P00355'
LEG = [HUN, AVR, SAMO, CAR, GMO, HRE, BOH]
ROME, WROME, ODO, FRA, HUNG, POL, AUS, SAX, BRA, BAV_EL, SWISS, BULG1, KUB = ('P00142', 'P00191', 'P00221', 'P00225', 'P00367', 'P00430', 'P00726',
                                                                          'P00659', 'P01436', 'P00823', 'P01430', 'P00293', 'P00274')
TAG = ('S3-G09-B1 (S231): ', 'S3-G09-B1（S231）：')

# ------------------------------------------------------------------ sources
(IMLADJOV, FRAUS, LOC_DE, HISTFILES_HUNS, WHE_AVARS, AEIOU_NOR, SASEL_KOS, OSU_NOR, ADB_MARBOD, RE_FEL, DB_IRMFRID, LZT_THUR,
 ELBE, AF_KARANT, NDB_TASSILO, BRIT_FRED, BOHEMIA_LUEBKE, CAS_TASSILO) = (
    'imladjov_hre_chronology', 'fraus_panovnici_ceskych_zemi', 'loc_country_study_germany', 'historyfiles_huns', 'whe_avars_bayan',
    'aeiou_regnum_noricum', 'sasel_kos_cincibilus', 'osu_herodotos_noricum', 'adb_marbod', 're_feletheus', 'db_irmfrid', 'lzt_thueringen_tabellen',
    'medieval_elbe_annals', 'austria_forum_karantanien', 'ndb_tassilo_iii', 'britannica_frederick_i', 'bohemia_luebke_liutizen', 'cejsh_tassilo_trial')
for args in [
        (IMLADJOV, 'I. Imladjov, chronology "Holy Roman Empire" (University of Michigan chronologies, archived at archive.org; read with the web fetch tool)',
         'https://archive.org/download/umich_edu-imladjov-chronologies/holy_roman_empire.pdf', DATE,
         'Read: the emperors and German kings 843–1806 with their reigns as kings and emperors (Otto I king 936, emperor 962–973; Henry IV king 1056, deposed 1105; '
         'Frederick III king 1440, emperor 1452–1493; Maximilian I emperor-elect 1508; Charles V 1519–1556; Ferdinand I king 1531/1556, emperor 1558–1564 … Francis II 1792–1806).'),
        (FRAUS, 'T. Mikeska, "Panovníci českých zemí", Dějepis pro 2. stupeň ZŠ (Nakladatelství Fraus, Plzeň 2012; Charles University, Faculty of Education; read with the web fetch tool)',
         'https://pages.pedf.cuni.cz/kddd/files/2015/03/panovnici-ceskych-zemi.pdf', DATE,
         'Read: Samo 623(4)–658(9); the Moravian rulers Mojmír I c. 830–846, Rastislav 846–870, Svatopluk 870–894, Mojmír II 894–907; the Bohemian rulers from '
         'Bořivoj I (c. 870–888) to Joseph II, with Vladivoj 1002–1003, Bolesław the Brave 1003–1004, Jaromír 1003, 1004–1012 and 1033–1034, George of Poděbrady '
         '1458–1471, Matthias Corvinus 1469–1490, Rudolf II 1576–1611, Matthias II 1611–1619 and Frederick of the Palatinate 1619–1620.'),
        (LOC_DE, 'Library of Congress, Federal Research Division, Germany: A Country Study (countrystudies.us; read through a search extract)', 'https://countrystudies.us/germany/7.htm', DATE,
         'Search extract: the election of Conrad I (r. 911–18), Duke of Franconia, as the first German king; his successor Henry I (r. 919–36), Duke of Saxony, designated his son Otto I.'),
        (HISTFILES_HUNS, 'The History Files, "Huns" king list (historyfiles.co.uk; read through a search extract)', 'https://www.historyfiles.co.uk/KingListsEurope/BarbarianHuns.htm', DATE,
         'Search extract: whether the Huns had a single overall leader before 374 is contested; Ammianus Marcellinus, writing c. 395, states that they had no kings and that each group was led by a "primate"; Uldin 390–410.'),
        (WHE_AVARS, 'World History Encyclopedia (J. J. Mark), "Avars" and "Bayan I" (worldhistory.org; read through search extracts)', 'https://www.worldhistory.org/Avars/', DATE,
         'Search extracts: Bayan I (r. 562/565–602) allied with Alboin to defeat the Gepids; the Lombards\' departure for Italy (568) let him found the empire on the plains of Pannonia, '
         'which lasted until 796, when the Avars were conquered by the Franks.'),
        (AEIOU_NOR, 'Austria-Forum, AEIOU Österreich-Lexikon, "Regnum Noricum" and "Noriker, Stamm" (austria-forum.org; read through search extracts)',
         'https://austria-forum.org/af/AEIOU/Regnum_Noricum', DATE,
         'Search extracts: the Regnum Noricum, the first proven political entity on the territory of today\'s Austria; from 170 BC King Cincibilus had friendly relations with the Romans '
         '(hospitium publicum); the Norican king Voccio married his sister to Ariovistus and supplied Caesar with 300 horsemen; Noricum annexed about 15 BC.'),
        (SASEL_KOS, 'M. Šašel Kos, article on Livy\'s account of the march of C. Cassius Longinus (171 BC) and the kingdom of Cincibilus, Arheološki vestnik (ZRC SAZU; read through a search extract)',
         'https://ojs.zrc-sazu.si/av/article/download/7885/7384/20495', DATE,
         'Search extract: envoys of Cincibilus, "a king of the Gauls", came before the senate in 170 BC, the king\'s brother complaining of Cassius\' plundering; the kingdom of Cincibilus '
         'and his brother (171–170) has generally been identified with the Norican kingdom.'),
        (OSU_NOR, 'Ohio State University, Herodotos project, "Noricum" (u.osu.edu/herodotos; read through a search extract)', 'https://u.osu.edu/herodotos/?p=634', DATE,
         'Search extract: the federation led by the Norici developed into a monarchy in the 2nd century BC; Norican embassies to Rome in 170 and 169 BC; annexed by Rome in 15 BC.'),
        (ADB_MARBOD, 'Allgemeine Deutsche Biographie, "Marbod (Maroboduus)" (deutsche-biographie.de; read through a search extract)', 'https://www.deutsche-biographie.de/sfz58008.html', DATE,
         'Search extract: king of the Marcomanni in Bohemia, came to power about 10 BC, overthrown AD 19, died at Ravenna; Velleius Paterculus, serving under Tiberius, '
         'reported his army of 70,000 foot and 4,000 horse trained on the Roman model; in AD 6 Tiberius resolved to attack him.'),
        (RE_FEL, 'Paulys Realencyclopädie der classischen Altertumswissenschaft, "Feletheus" (C. Benjamin, vol. VI,2, 1909; de.wikisource; read through a search extract)',
         'https://de.wikisource.org/wiki/RE:Feletheus', DATE,
         'Search extract: Feletheus, also called Feva (Eugippius, Vita S. Severini 8,1), king of the Rugii 475–487, son of Flaccitheus; his wife Giso.'),
        (DB_IRMFRID, 'Deutsche Biographie (NDB/ADB index), "Irmfrid (Herminafridus), König der Thüringer" (deutsche-biographie.de; read through search extracts)',
         'https://www.deutsche-biographie.de/gnd119444720.html', DATE,
         'Search extracts: son of King Bessinus; Theoderic gave him his niece Amalaberga in marriage about 510; the fighting with the Franks in 531/534 brought down the mighty '
         'kingdom of the Thuringians, which became part of the Frankish realm.'),
        (LZT_THUR, 'Landeszentrale für politische Bildung Thüringen, A. Stelzner, "Tabellen zur Geschichte Thüringens" (lztthueringen.de; read through a search extract)',
         'https://lztthueringen.de/', DATE,
         'Search extract: 531, the fall of the Thuringian kingdom under King Herminafrid through the victory of the Franks and Saxons, probably at Burgscheidungen on the Unstrut.'),
        (ELBE, 'L. Wolverton et al., "Slavs and Germans on the Frontier" (themedievalelbe.uoregon.edu, now medievalelbe.org), annal extracts on the Abodrites and the Wilzi (read through search extracts)',
         'https://medievalelbe.uoregon.edu/text/raids/211', DATE,
         'Search extracts (Royal Frankish Annals, Annals of Fulda): 789 the campaign into the land of the Wilzi with the Sorbs and Abodrites, "whose chieftain was Witzin"; 795 Witzin, '
         'king of the Abodrites, slain by the Saxons; 798 Thrasco, duke of the Abodrites; 819 King Sclaomir deposed and his kingdom given to Ceadrag, son of Thrasco; 844 Louis '
         'crushed the Abodrites, their king Goztomuizli killed, and had the land ruled by duces; 862 their dux Tabomuizli compelled to obedience; 810 and 812 the Wilzi.'),
        (AF_KARANT, 'Austria-Forum, "Borouth" and the web-book "Die Alpen" (diealpen00de2012isds; austria-forum.org; read through search extracts)', 'https://austria-forum.org/af/AustriaWiki/Borouth', DATE,
         'Search extracts: Borouth, about 740–750, the first Carantanian prince known by name, asked Duke Odilo of Bavaria for help against the Avars, which Odilo gave only against '
         'recognition of Bavarian and so Frankish overlordship and acceptance of Christianity; with that help the Avars were repelled "but the independence of Carantania was lost".'),
        (NDB_TASSILO, 'Neue Deutsche Biographie, "Tassilo III." (deutsche-biographie.de; read through a search extract)', 'https://www.deutsche-biographie.de/sfz74933.html', DATE,
         'Search extract: Tassilo ruled on his own from 756/57 without a formal act of installation or enfeoffment by Pippin III; married c. 763/65 Liutpirc, daughter of King Desiderius; '
         'his alleged desertion (harisliz) on Pippin\'s Aquitanian campaign of 763; in October 787 he submitted without a fight on the Lechfeld; deposed at Ingelheim (June 788).'),
        (BRIT_FRED, 'Encyclopaedia Britannica, "Frederick I, Holy Roman emperor" (read through a search extract)', 'https://www.britannica.com/biography/Frederick-I-Holy-Roman-emperor', DATE,
         'Search extract: the emperor left the dukedom of Saxony and Mecklenburg under Henry the Lion\'s control, and in 1154 the duke received the privilege of investing bishops in the colonial land east of the Elbe.'),
        (BOHEMIA_LUEBKE, 'Bohemia. Zeitschrift für Geschichte und Kultur der böhmischen Länder (bohemia-online.de), article on Magdeburg\'s eastern policy and the Lutici (read through a search extract)',
         'https://www.bohemia-online.de/index.php/bohemia/article/download/6582/10147/10141', DATE,
         'Search extract: the Lutici, who after the great Slav rising of 983 succeeded in imposing a kind of counter-model (libertas more Liutizio, as the chronicler called it).'),
        (CAS_TASSILO, 'Kwartalnik Prawa Publicznego (cejsh.icm.edu.pl), article on the show trial of Tassilo III (read through a search extract)',
         'https://cejsh.icm.edu.pl/cejsh/element/bwmeta1.element.ojs-doi-10_7206_kp_2080-1084_88/', DATE,
         'Search extract: before the trial Charlemagne isolated Tassilo in foreign and home affairs; in 787 he put him under his jurisdiction and made him his vassal; the charges of 788 were infidelitas and harisliz.')]:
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
for tid, lat, lon, qid, why in [('place.aachen', '50.776', '6.084', 'Q1017', ''), ('place.prague', '50.087', '14.421', 'Q1085', ''),
                                ('place.ratisbon', '49.017', '12.083', 'Q2978', ''), ('place.vienna', '48.208', '16.372', 'Q1741', ''),
                                ('place.veligrad', '48.816', '17.051', 'Q1017815', ' (Mikulčice)'),
                                ('place.karnburg', '46.683', '14.35', 'Q702126', ' (the municipality of Maria Saal, which contains Karnburg)')]:
    d.set_term('places', tid, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S231)' + why)
for kw in [dict(id='place.magdalensberg', en='Magdalensberg', zh='马格达伦斯贝格', modern_en='Magdalensberg, Carinthia', modern_zh='克恩滕州马格达伦斯贝格', country='AUT',
                lat='46.7', lon='14.433', wikidata='Q662478', note_en='Hilltop town of the Norican kings above the Zollfeld; Virunum, the Roman successor, lay below it',
                note_zh='诺里库姆诸王之山顶城镇，俯临措尔费尔德；其下为罗马之后继城市维鲁努姆'),
           dict(id='place.burgscheidungen', en='Burgscheidungen (Scithingi)', zh='布尔格沙伊东根（斯基廷吉）', modern_en='Burgscheidungen, Saxony-Anhalt', modern_zh='萨克森-安哈尔特州布尔格沙伊东根',
                country='DEU', lat='51.25', lon='11.65', wikidata='Q701285', note_en='Royal seat of the Thuringian kings on the Unstrut, taken by the Franks in 531',
                note_zh='翁斯特鲁特河畔图林根诸王之驻地，531年为法兰克人所取'),
           dict(id='place.mecklenburg_castle', en='Mecklenburg (Veligard)', zh='梅克伦堡（韦利加德）', modern_en='Dorf Mecklenburg, near Wismar', modern_zh='维斯马附近之多夫梅克伦堡',
                country='DEU', lat='53.85', lon='11.467', wikidata='Q263981', note_en='The great castle of the Obotrite princes (Michelenburg, 995), which gave its name to Mecklenburg',
                note_zh='奥博德里特诸侯之大城堡（米歇伦堡，995年），梅克伦堡因之得名')]:
    d.add_term('places', source=W, **kw)
for kw in [dict(id='eth.norican', en='Norici', zh='诺里库姆人', parent='eth.celtic_peoples', level='people', note_en='The Celtic people of the eastern Alps who led the Norican kingdom', note_zh='领导诺里库姆王国之东阿尔卑斯凯尔特人'),
           dict(id='eth.rugian', en='Rugii', zh='鲁吉人', parent='eth.germanic_peoples', level='people', note_en='East Germanic people of the 5th-century Danubian kingdom', note_zh='5世纪多瑙河王国之东日耳曼人'),
           dict(id='eth.thuringian', en='Thuringii', zh='图林根人', parent='eth.germanic_peoples', level='people', note_en='The Germanic people of the Thuringian kingdom and later of Thuringia', note_zh='图林根王国及其后图林根之日耳曼人'),
           dict(id='eth.bavarian', en='Bavarians (Baiuvarii)', zh='巴伐利亚人', parent='eth.germanic_peoples', level='people', note_en='The Baiuvarii of the early medieval duchy', note_zh='中世纪早期公国之巴伐利亚人'),
           dict(id='eth.polabian_slav', en='Polabian Slavs', zh='易北斯拉夫人', parent='eth.west_slav', level='people', note_en='The Slavs between the Elbe and the Oder: Obotrites, Veleti and Lutici, Sorbs', note_zh='易北河与奥得河之间之斯拉夫人：奥博德里特人、韦莱蒂人与柳蒂奇人、索布人')]:
    d.add_term('ethnic_groups', source=W, **kw)
d.add_term('religions', id='rel.celtic_polytheism', en='Celtic religion', zh='凯尔特宗教', parent='rel.european_pre_christian', level='tradition', source=W)
d.add_term('religions', id='rel.hussitism', en='Hussite (Utraquist) Christianity', zh='基督教（胡斯派／饼酒同领派）', parent='rel.christianity', level='branch', source=W,
           note_en='The Bohemian reformation church of the Compacts of Basel (1436), lawful beside the Catholic Church until 1620', note_zh='巴塞尔协约（1436年）之波希米亚改革教会，1620年前与天主教会同为合法')
d.add_term('languages', id='lang.old_high_german', en='Old High German', zh='古高地德语', parent='lang.germanic', level='language', iso639_3='goh', glottocode='oldh1241', source=W)
d.add_term('languages', id='lang.polabian', en='Polabian', zh='易北斯拉夫语', parent='lang.slavic', level='language', iso639_3='pox', glottocode='pola1255', source=W)

# ------------------------------------------------------------------ 1. polities, spans and phases
d.set_polity(HUN, enwiki='Huns', wikidata='Q45813', founder_en='Uldin', founder_zh='乌尔丁', source=W)
d.set_polity(AVR, enwiki='Pannonian Avars', wikidata='Q68962', source=W)
d.set_polity(SAMO, enwiki='', wikidata='Q149427', source=W)
d.set_polity(CAR, enwiki='Carantania', wikidata='Q501754', founder_en='', founder_zh='', evidence_tier='B', source=W)
d.set_polity(GMO, enwiki='Great Moravia', wikidata='Q193152', source=W)
d.set_polity(HRE, enwiki='Holy Roman Empire', wikidata='Q12548', source=W)
d.set_polity(BOH, enwiki='Kingdom of Bohemia', wikidata='Q42585', source=W)

# --- Hunnic Empire, c. 400–469 (D7 a)
H_EN = ('The Huns crossed the Volga and broke the Alans and the Greuthungi in the 370s (Ammianus, the contemporary witness, who says they had no kings but were led '
        'by their chief men); Balamber is known only from Jordanes (c. 551), who may have mistaken him. Uldin, who killed Gainas (400), raided Thrace (408) and served '
        'Stilicho against Radagaisus (406), is the first Hunnic ruler named in contemporary sources (D7 a). Charaton (412), Octar and Rugila (to 434), Bleda and Attila '
        '(434–445) and Attila alone (445–453) ruled the Hunnic realm, centred from the 420s on the Pannonian plain; Attila\'s sons lost the subject peoples at the Nedao (454). '
        'Ends 469 with Dengizich\'s death against the Romans; Ernak\'s Huns settled in the Dobruja. Nominal start: c. 370 (the Huns\' first appearance north of the Black Sea; '
        'no king is attested before Uldin). Evidence tier A (I4 v1.24): first contemporary record 400 (Zosimus after Eunapius and Olympiodorus: Uldin and Gainas).')
H_ZH = ('匈人于370年代渡伏尔加河，击破阿兰人与格鲁森尼人（同时代见证者阿米阿努斯称其无王，由首领统率）；巴拉姆贝尔仅见于约尔达内斯（约551年），或系误记。'
        '杀盖纳斯（400年）、劫掠色雷斯（408年）并助斯提利科抗拉达盖苏斯（406年）之乌尔丁为同时代史料首位载名之匈人统治者（D7 a）。卡拉顿（412年）、奥克塔尔与鲁吉拉（至434年）、'
        '布莱达与阿提拉（434—445年）及阿提拉独治（445—453年）统治匈人国家，420年代起以潘诺尼亚平原为中心；阿提拉诸子于内达奥河失去诸属民（454年）。止于469年邓吉兹克与罗马人交战身亡；'
        '埃尔纳克之匈人定居多布罗加。名义起始：约370年（匈人首次出现于黑海以北；乌尔丁之前无王可考）。证据等级A（I4 v1.24）：最早同时代记载为400年（佐西莫斯据欧纳皮乌斯与奥林匹奥多鲁斯：乌尔丁与盖纳斯）。')
SPN(HUN, 1, W + ';' + HISTFILES_HUNS, H_EN, H_ZH, certainty='disputed', start=400, end=469, start_precision='circa', end_precision='exact')
rp(HUN, [P(400, 434, 'Hunnic kings before Attila', '阿提拉之前之匈人诸王',
           'From Uldin (c. 400): raids on Thrace, Charaton\'s embassy with Olympiodorus (412), the move to the Pannonian plain and Rugila\'s treaty with the Eastern Romans, until Rugila\'s death (434).',
           '自乌尔丁（约400年）起：劫掠色雷斯，卡拉顿接待奥林匹奥多鲁斯使团（412年），移居潘诺尼亚平原，鲁吉拉与东罗马订约，至鲁吉拉去世（434年）止。'),
         P(434, 453, 'Bleda and Attila', '布莱达与阿提拉',
           'From the accession of Bleda and Attila (434): the treaty of Margus, the Balkan campaigns and the peace of Anatolius (447), the invasions of Gaul (451) and Italy (452), until Attila\'s death (453).',
           '自布莱达与阿提拉即位（434年）起：马古斯条约，巴尔干诸战与阿纳托利乌斯和约（447年），入侵高卢（451年）与意大利（452年），至阿提拉去世（453年）止。'),
         P(453, 469, 'Attila\'s sons', '阿提拉诸子',
           'From Attila\'s death (453): the revolt of the subject peoples and Ellac\'s defeat at the Nedao (454), Dengizich and Ernak, until Dengizich was killed by the Romans (469).',
           '自阿提拉去世（453年）起：属民叛乱与埃拉克败于内达奥河（454年），邓吉兹克与埃尔纳克，至邓吉兹克为罗马人所杀（469年）止。')],
   src=W + ';' + HISTFILES_HUNS)

# --- Avar Khaganate, c. 562–796
A_EN = ('The Avars reached the Black Sea steppe in the late 550s and sent their first embassy to Justinian (558); Bayan became their khagan about 562 and, with the Lombards, '
        'destroyed the Gepids (567), occupying the Carpathian Basin when the Lombards left for Italy (568). The khagans ruled the Slavs, Gepids and Bulgars of the basin and '
        'took tribute from Constantinople until the failed siege of 626, after which Samo\'s Slavs and Kubrat\'s Bulgars broke away. The names of the later khagans are '
        'unknown. Ends 796: after Charlemagne\'s campaigns (791) and the civil war in which the khagan and the jugurrus were killed (795), Pepin of Italy took the Ring and the '
        'Avars submitted; the later khagans (Theodore, Abraham, Isaac) were Frankish clients (I5 V1). Nominal start: 558 (the first Avar embassy to Justinian). Nominal end: 822 '
        '(the last mention of the Avars, at the assembly of Frankfurt). Evidence tier A (I4 v1.24): first contemporary record 562 (Menander Protector on Bayan).')
A_ZH = ('阿瓦尔人于550年代末抵黑海草原，首次遣使查士丁尼（558年）；拜扬约562年为可汗，与伦巴第人合灭格皮德人（567年），伦巴第人移往意大利后据喀尔巴阡盆地（568年）。'
        '诸可汗统治盆地内之斯拉夫人、格皮德人与保加尔人，并向君士坦丁堡征贡，至626年围城失败；其后萨莫之斯拉夫人与库布拉特之保加尔人相继脱离。后期诸可汗名讳不详。'
        '止于796年：查理曼出征（791年）及可汗与尤古鲁斯死于内战（795年）后，意大利的丕平攻破“圆环”，阿瓦尔人归降；其后诸可汗（特奥多尔、亚伯拉罕、伊萨克）为法兰克附庸（I5 V1）。'
        '名义起始：558年（阿瓦尔人首次遣使查士丁尼）。名义终止：822年（法兰克福会议上阿瓦尔人之最后记载）。证据等级A（I4 v1.24）：最早同时代记载为562年（护卫官米南德记拜扬）。')
SPN(AVR, 1, W + ';' + WHE_AVARS, A_EN, A_ZH, start=562, end=796, start_precision='circa', end_precision='exact')
rp(AVR, [P(562, 626, 'Bayan and his sons', '拜扬及其诸子',
           'From Bayan\'s accession (c. 562): the destruction of the Gepids, Sirmium (582), the Balkan wars and Byzantine tribute, until the failed siege of Constantinople (626).',
           '自拜扬即位（约562年）起：灭格皮德人，攻取锡尔米乌姆（582年），巴尔干诸战与拜占庭贡赋，至围攻君士坦丁堡失败（626年）止。'),
         P(626, 796, 'Khaganate in the Carpathian Basin', '喀尔巴阡盆地之汗国',
           'Long phase: no datable turning point divides it; historians use archaeological horizons (Middle and Late Avar). From the siege of 626: Samo\'s and Kubrat\'s revolts, the khaganate confined to the basin, until the Frankish conquest of the Ring (796).',
           '长阶段：其间无可断代之转折，史家以考古层位（中期与晚期阿瓦尔）划分。自626年围城起：萨莫与库布拉特之反叛，汗国局限于盆地，至法兰克人攻破“圆环”（796年）止。')],
   src=W + ';' + WHE_AVARS)

# --- Samo's Empire, 623–658
S_EN = ('Samo, a Frankish merchant, was chosen king by the Wends after leading them against the Avars (Fredegar, a contemporary: the 40th year of Chlothar II, 623/624) and '
        'reigned 35 years; he defeated Dagobert I at Wogastisburg (631) and took the Sorbs of Dervan into his realm. Its centre was probably in Moravia or Lower Austria. '
        'The realm did not outlast him (658). Evidence tier A (I4 v1.24): first contemporary record c. 660 (the Chronicle of Fredegar, written within the reign\'s lifetime). '
        'The enwiki article is about Samo himself, so no `enwiki` is set.')
S_ZH = ('法兰克商人萨莫率文德人抗阿瓦尔人后被推为国王（同时代之弗雷德加：克洛泰尔二世第40年，623/624年），在位35年；631年于沃加斯提斯堡败达戈贝尔特一世，并纳德尔万之索布人。'
        '其中心或在摩拉维亚或下奥地利。其国未能延续至其身后（658年）。证据等级A（I4 v1.24）：最早同时代记载为约660年（《弗雷德加编年史》）。英文维基条目为萨莫本人，故不设`enwiki`。')
SPN(SAMO, 1, W + ';' + FRAUS, S_EN, S_ZH, start=623, end=658, start_precision='circa', end_precision='circa')
rp(SAMO, [P(623, 658, 'Reign of Samo', '萨莫在位时期',
            'From Samo\'s election by the Wends (623/624): the war with the Avars, the victory over Dagobert I at Wogastisburg (631), until Samo\'s death (658).',
            '自萨莫为文德人推立（623/624年）起：抗阿瓦尔人之战，于沃加斯提斯堡胜达戈贝尔特一世（631年），至萨莫去世（658年）止。')], src=W + ';' + FRAUS)

# --- Carantania, c. 658–c. 743 (D6 a)
C_EN = ('The principality of the Alpine Slavs in Carinthia, which kept its independence when Samo\'s realm broke up (658); Paul the Deacon names the Slavs of "Carantanum" for '
        'the year 664. Valuk, "duke of the Wends" in Fredegar for 631, ruled a march within Samo\'s time and is not attested as a Carantanian prince (noted, not listed). '
        'About 740–743 Prince Boruth asked Duke Odilo of Bavaria for help against the Avars; Odilo gave it only against recognition of Bavarian and so Frankish overlordship '
        'and the conversion of the land: Boruth\'s son Cacatius and nephew Cheitmar went to Bavaria as hostages, were raised Christian and were sent back as princes "on the '
        'order of the Franks" (Conversio); Tassilo III suppressed the risings of 763–772. Ends c. 743 (D6 a, I5 V1 and V3; the Austria-Forum account: "the independence of '
        'Carantania was lost"). Nominal end: 828 (the native princes replaced by Frankish counts after Ljudevit\'s revolt). Evidence tier B (I4 v1.24): no contemporary '
        'record of the principality in the first half of its years (Paul the Deacon wrote c. 790, the Conversio c. 870).')
C_ZH = ('卡林西亚阿尔卑斯斯拉夫人之公国，萨莫之国瓦解时（658年）保持独立；助祭保罗记664年“卡兰塔努姆”之斯拉夫人。弗雷德加631年所记“文德人之公”瓦卢克统辖萨莫时期之边区，'
        '未见为卡兰塔尼亚公（入注，不列表）。约740—743年博鲁特公求巴伐利亚公奥迪洛援助以抗阿瓦尔人；奥迪洛以承认巴伐利亚进而法兰克之宗主权及该地皈依为条件：博鲁特之子卡卡提乌斯与侄海特马尔'
        '入巴伐利亚为质，受基督教教育，后“奉法兰克人之命”遣回为公（《皈依记》）；塔西洛三世镇压763—772年诸起事。约743年终（D6 a，I5 V1与V3；奥地利论坛：“卡兰塔尼亚之独立遂失”）。'
        '名义终止：828年（柳德维特起事后本土诸公为法兰克伯爵所代）。证据等级B（I4 v1.24）：其年限前半无同时代记载（助祭保罗约790年成书，《皈依记》约870年）。')
SPN(CAR, 1, W + ';' + AF_KARANT, C_EN, C_ZH, certainty='disputed', start=658, end=743, start_precision='circa', end_precision='circa')
rp(CAR, [P(658, 743, 'Carantanian principality', '卡兰塔尼亚公国',
           'From the break-up of Samo\'s realm (658): the Slavs of Carantanum against the Lombards of Friuli (664) and the Bavarians, Boruth\'s rule at Karnburg, until his submission to Odilo of Bavaria (c. 743).',
           '自萨莫之国瓦解（658年）起：卡兰塔努姆斯拉夫人与弗留利伦巴第人（664年）及巴伐利亚人之争，博鲁特于卡恩堡之统治，至其归附巴伐利亚之奥迪洛（约743年）止。')], src=W + ';' + AF_KARANT)

# --- Great Moravia, c. 833–907
G_EN = ('Mojmír I united the Moravians north of the Danube and drove Pribina from Nitra (c. 833); Louis the German installed Mojmír\'s nephew Rastislav (846), a choice within '
        'the house (investiture). Rastislav broke with the Franks and called the Byzantine mission of Constantine (Cyril) and Methodius (863); Svatopluk I handed him to the '
        'Franks (870), led the rising against the Frankish governors (871), made peace at Forchheim (874) and extended his rule over Bohemia, the Vistulans and Pannonia; the '
        'Annals of Fulda and Pope John VIII call him king. The Frankish occupation of 870–871 was resisted by Slavomir and held no full year (not a gap). After Svatopluk\'s '
        'death (894) Bohemia broke away (895), Svatopluk II rose against Mojmír II with Frankish help (898–899), and the Magyars destroyed the realm (last record 906; '
        'Pressburg, 907). Evidence tier A (I4 v1.24): first contemporary record 822 (Moravian envoys at Frankfurt; Mojmír in the Conversio and the Annals of Fulda, 846).')
G_ZH = ('莫伊米尔一世统一多瑙河以北之摩拉维亚人，并逐普里比纳出尼特拉（约833年）；日耳曼人路易立莫伊米尔之侄拉斯季斯拉夫（846年），为家族内之选择（册封）。拉斯季斯拉夫与法兰克人决裂，'
        '延请拜占庭之君士坦丁（西里尔）与美多德传教团（863年）；斯瓦托普卢克一世将其交与法兰克人（870年），领导反法兰克总督之起事（871年），于福希海姆媾和（874年），并将统治扩及波希米亚、'
        '维斯瓦人与潘诺尼亚；《富尔达编年史》与教宗约翰八世称其为王。870—871年法兰克占领遭斯拉沃米尔抵抗，未满一年（非中断）。斯瓦托普卢克去世（894年）后波希米亚脱离（895年），'
        '斯瓦托普卢克二世借法兰克之助反莫伊米尔二世（898—899年），马扎尔人灭其国（末次记载906年；普雷斯堡之战，907年）。证据等级A（I4 v1.24）：最早同时代记载为822年（摩拉维亚使节赴法兰克福；846年《皈依记》与《富尔达编年史》载莫伊米尔）。')
SPN(GMO, 1, W + ';' + FRAUS, G_EN, G_ZH, start=833, end=907, start_precision='circa', end_precision='circa')
rp(GMO, [P(833, 870, 'Mojmír I and Rastislav', '莫伊米尔一世与拉斯季斯拉夫',
           'From Mojmír I\'s conquest of Nitra (c. 833): Rastislav\'s break with the Franks and the mission of Cyril and Methodius (863), until Svatopluk handed Rastislav to the Franks (870).',
           '自莫伊米尔一世取尼特拉（约833年）起：拉斯季斯拉夫与法兰克人决裂及西里尔与美多德传教（863年），至斯瓦托普卢克将拉斯季斯拉夫交与法兰克人（870年）止。'),
         P(870, 894, 'Reign of Svatopluk I', '斯瓦托普卢克一世在位时期',
           'From Svatopluk\'s seizure of power (870): the rising of 871, the peace of Forchheim (874), Methodius\' archbishopric and the expansion over Bohemia and Pannonia, until Svatopluk\'s death (894).',
           '自斯瓦托普卢克掌权（870年）起：871年起事，福希海姆和约（874年），美多德任大主教，扩张至波希米亚与潘诺尼亚，至斯瓦托普卢克去世（894年）止。'),
         P(894, 907, 'Mojmír II and the Magyar conquest', '莫伊米尔二世与马扎尔人之征服',
           'From Mojmír II\'s accession (894): the loss of Bohemia (895), Svatopluk II\'s rising and the Bavarian wars, the new church province (900), until the Magyar conquest (Pressburg, 907).',
           '自莫伊米尔二世即位（894年）起：失去波希米亚（895年），斯瓦托普卢克二世起事与巴伐利亚战争，新教省（900年），至马扎尔人征服（普雷斯堡，907年）止。')],
   src=W + ';' + FRAUS)

# --- Holy Roman Empire (East Francia, the Kingdom of Germany), 843–1806
E_EN = ('Louis the German\'s share of the Treaty of Verdun (843), the Kingdom of the East Franks (Germany). After the Carolingians (911) the princes elected Conrad I and '
        'Henry I; Otto I, king since 936, was crowned emperor in Rome (962): one polity across the change of title (v1.7). Its kings held the kingdoms of Italy and (from 1032) '
        'Burgundy as emperors. The monarchy was elective: the princes chose the king, from the Golden Bull (1356) the seven electors; a change of house by election is the '
        'state\'s own process (§3.2), so the phases follow the conventional periods (Ottonians, Salians, Staufer, the Interregnum, the Golden Bull, the Imperial Reform of 1495, '
        'Augsburg, Westphalia). Members of the Empire that pass I5 are polities of their own (Bohemia from 1002, the electorates from 1356, Austria from 1453; R1 a, v1.54): the '
        'stem duchies of the 10th–12th centuries and the minor estates are `filter` (X0927). Ends 1806: Francis II abdicated and dissolved the Empire (6 August 1806). '
        'Evidence tier A (I4 v1.24): first contemporary record 843 (the Annals of St Bertin and of Fulda on the partition of Verdun).')
E_ZH = ('日耳曼人路易依凡尔登条约（843年）所得之份地，即东法兰克（德意志）王国。加洛林家族绝嗣后（911年）诸侯选立康拉德一世与亨利一世；936年即位之奥托一世于962年在罗马加冕为皇帝：'
        '称号变更前后为同一政权（v1.7）。其诸王以皇帝身份兼领意大利王国与（1032年起）勃艮第王国。君主制为选举制：由诸侯选王，金玺诏书（1356年）后由七大选帝侯选举；经选举更换家族为本国之程序'
        '（§3.2），故阶段依通行分期（奥托王朝、萨利安王朝、施陶芬王朝、大空位、金玺诏书、1495年帝国改革、奥格斯堡、威斯特伐利亚）。符合I5之帝国成员自为政权（1002年起之波希米亚，1356年起之诸选侯国，'
        '1453年起之奥地利；R1 a，v1.54）：10—12世纪之部族公国与小邦为`filter`（X0927）。止于1806年：弗朗茨二世退位并解散帝国（1806年8月6日）。证据等级A（I4 v1.24）：最早同时代记载为843年（《圣贝尔坦编年史》与《富尔达编年史》记凡尔登分治）。')
SPN(HRE, 1, W + ';' + IMLADJOV, E_EN, E_ZH, start=843, end=1806, start_precision='exact', end_precision='exact')
rp(HRE, [P(843, 911, 'East Frankish Carolingians', '东法兰克之加洛林王朝',
           'From the Treaty of Verdun (843): Louis the German and his sons, the brief reunion under Charles the Fat, Arnulf\'s imperial coronation (896), until Louis the Child\'s death (911).',
           '自凡尔登条约（843年）起：日耳曼人路易及其诸子，胖子查理之短暂重新统一，阿努尔夫加冕为皇帝（896年），至幼童路易去世（911年）止。'),
         P(911, 1024, 'Conrad I and the Ottonians', '康拉德一世与奥托王朝',
           'From Conrad I\'s election (911): Henry I, Otto I\'s victory at the Lechfeld (955) and imperial coronation (962), Otto II and Otto III, until Henry II\'s death (1024).',
           '自康拉德一世当选（911年）起：亨利一世，奥托一世莱希菲尔德之胜（955年）与加冕为皇帝（962年），奥托二世与奥托三世，至亨利二世去世（1024年）止。'),
         P(1024, 1125, 'Salian dynasty', '萨利安王朝',
           'From Conrad II\'s election (1024): Burgundy (1032), Henry III\'s church reform, the Investiture Controversy and Canossa (1077), the Concordat of Worms (1122), until Henry V\'s death (1125).',
           '自康拉德二世当选（1024年）起：勃艮第（1032年），亨利三世之教会改革，叙任权之争与卡诺莎（1077年），沃尔姆斯宗教协定（1122年），至亨利五世去世（1125年）止。'),
         P(1125, 1254, 'Lothair III and the Staufer', '洛泰尔三世与施陶芬王朝',
           'From Lothair III\'s election (1125): Conrad III, Frederick I and the Lombard League, Henry VI and Sicily, the double election of 1198, Frederick II, until Conrad IV\'s death (1254).',
           '自洛泰尔三世当选（1125年）起：康拉德三世，腓特烈一世与伦巴第同盟，亨利六世与西西里，1198年双重选举，腓特烈二世，至康拉德四世去世（1254年）止。'),
         P(1254, 1273, 'Great Interregnum', '大空位时期',
           'From Conrad IV\'s death (1254): William of Holland, the double election of Richard of Cornwall and Alfonso of Castile (1257), the princes\' leagues, until Rudolf of Habsburg\'s election (1273).',
           '自康拉德四世去世（1254年）起：荷兰的威廉，康沃尔的理查德与卡斯蒂利亚的阿方索之双重选举（1257年），诸侯同盟，至哈布斯堡的鲁道夫当选（1273年）止。'),
         P(1273, 1356, 'Kings of several houses', '多家族交替之诸王',
           'From Rudolf I\'s election (1273): the Habsburg, Nassau, Luxembourg and Wittelsbach kings, the Marchfeld (1278), Henry VII\'s and Louis IV\'s Italian journeys, until the Golden Bull (1356).',
           '自鲁道夫一世当选（1273年）起：哈布斯堡、拿骚、卢森堡与维特尔斯巴赫诸王，马希菲尔德之战（1278年），亨利七世与路易四世南下意大利，至金玺诏书（1356年）止。'),
         P(1356, 1495, 'Seven electors', '七选帝侯',
           'From the Golden Bull (1356): the seven electors, Charles IV\'s Prague, the Great Schism and Constance, the Hussite wars, the Habsburg emperors from 1438, until the Diet of Worms (1495).',
           '自金玺诏书（1356年）起：七大选帝侯，查理四世之布拉格，教会大分裂与康斯坦茨会议，胡斯战争，1438年起之哈布斯堡皇帝，至沃尔姆斯帝国议会（1495年）止。'),
         P(1495, 1555, 'Imperial Reform and Reformation', '帝国改革与宗教改革',
           'From the Diet of Worms (1495): the Perpetual Public Peace, the Imperial Chamber Court and the circles, Luther and the Peasants\' War, the Schmalkaldic War, until the Peace of Augsburg (1555).',
           '自沃尔姆斯帝国议会（1495年）起：永久和平令、帝国枢密法院与帝国行政区，路德与农民战争，施马尔卡尔登战争，至奥格斯堡和约（1555年）止。'),
         P(1555, 1648, 'Confessional age and the Thirty Years\' War', '教派时代与三十年战争',
           'From the Peace of Augsburg (1555): the confessional leagues, the Thirty Years\' War (1618), until the Peace of Westphalia (1648).',
           '自奥格斯堡和约（1555年）起：教派同盟，三十年战争（1618年），至威斯特伐利亚和约（1648年）止。'),
         P(1648, 1740, 'Empire after Westphalia', '威斯特伐利亚和约后之帝国',
           'From the Peace of Westphalia (1648): the perpetual diet at Regensburg (1663), the Turkish wars and the siege of Vienna (1683), the wars with France, the Pragmatic Sanction, until Charles VI\'s death (1740).',
           '自威斯特伐利亚和约（1648年）起：雷根斯堡常设帝国议会（1663年），对土耳其战争与维也纳之围（1683年），对法战争，国事诏书，至查理六世去世（1740年）止。'),
         P(1740, 1806, 'Austro-Prussian dualism and dissolution', '奥普二元对立与解体',
           'From the War of the Austrian Succession (1740): the Wittelsbach emperor Charles VII, the Seven Years\' War, the revolutionary wars and the Imperial Recess (1803), until the dissolution (1806).',
           '自奥地利王位继承战争（1740年）起：维特尔斯巴赫皇帝查理七世，七年战争，革命战争与帝国代表重要决议（1803年），至帝国解散（1806年）止。')],
   src=W + ';' + IMLADJOV)

# --- Kingdom of Bohemia (the Přemyslid duchy from c. 870), c. 870–1749
B_EN = ('Bořivoj I, the first historical Přemyslid duke (c. 870; baptised under Moravian influence), under Great Moravian overlordship until 895, when Spytihněv I '
        'and Vitislav did homage to Arnulf at Regensburg. Boleslaus I took Moravia and Silesia; Bolesław I of Poland held Prague from March 1003 to September 1004 (no '
        'full calendar year, and the Přemyslid claimants kept their claim under Henry II: noted, not cut). Royal title for Vratislaus II (1085) and Vladislaus II (1158), '
        'hereditary from Ottokar I (1198, Golden Bull of Sicily 1212): one polity (v1.19). Member of the Empire from 1002 and an elector (Golden Bull 1356) with its own '
        'succession (I5). After the Přemyslids (1306) the estates elected the kings (Luxembourg 1310, Habsburg 1437, George of Poděbrady 1458, Jagiellon 1471, Habsburg '
        '1526): an elective monarchy, its houses phases of one kingdom. The Hussite interregnum (1419–1436) and the estates\' revolt with Frederick V (1618–1620) are phases '
        '(rival kings of the same kingdom). From 1526 the Habsburgs ruled Bohemia as a separate kingdom with its own diet and Bohemian Court Chancellery (§3.2 v1.15); the '
        'Renewed Land Ordinance (1627) made the crown hereditary. Ends 1749: Maria Theresa dissolved the Bohemian Court Chancellery and merged its administration with '
        'Austria\'s (§3.2 v1.23, incorporation). Nominal end: 1918 (the kingdom within the Habsburg Monarchy and Austria-Hungary). Evidence tier A (I4 v1.24): first contemporary '
        'record 895 (the Annals of Fulda: the Bohemian dukes Spytihněv and Vitislav at Regensburg).')
B_ZH = ('博日沃伊一世为首位可考之普热米斯尔公爵（约870年；受摩拉维亚影响受洗），受大摩拉维亚宗主至895年，是年斯皮季赫涅夫一世与维蒂斯拉夫于雷根斯堡向阿努尔夫效忠。博列斯拉夫一世取摩拉维亚与西里西亚；'
        '波兰之博列斯瓦夫一世于1003年3月至1004年9月据有布拉格（不足一整个历年，且普热米斯尔诸觊觎者于亨利二世处保有其主张：入注，不切分）。弗拉蒂斯拉夫二世（1085年）与弗拉迪斯拉夫二世（1158年）'
        '获王号，奥托卡一世（1198年；1212年西西里金玺诏书）起世袭：同一政权（v1.19）。1002年起为帝国成员，金玺诏书（1356年）定为选帝侯，保有本国继承（I5）。普热米斯尔家族绝嗣后（1306年）'
        '由诸等级选王（卢森堡1310年，哈布斯堡1437年，波杰布拉德的乔治1458年，雅盖隆1471年，哈布斯堡1526年）：选举君主制，诸家族为同一王国之阶段。胡斯空位期（1419—1436年）与等级拥戴腓特烈五世之反叛'
        '（1618—1620年）为阶段（同一王国之对立国王）。1526年起哈布斯堡家族以单独王国统治波希米亚，保有本国议会与波希米亚宫廷总理府（§3.2 v1.15）；《新邦国法令》（1627年）定王位世袭。止于1749年：'
        '玛丽亚·特蕾西娅撤销波希米亚宫廷总理府，并入奥地利行政（§3.2 v1.23，并入）。名义终止：1918年（哈布斯堡君主国与奥匈帝国中之王国）。证据等级A（I4 v1.24）：最早同时代记载为895年'
        '（《富尔达编年史》：波希米亚公斯皮季赫涅夫与维蒂斯拉夫至雷根斯堡）。')
SPN(BOH, 1, W + ';' + FRAUS, B_EN, B_ZH, start=870, end=1749, start_precision='circa', end_precision='exact')
rp(BOH, [P(870, 1004, 'Early Přemyslid duchy', '普热米斯尔公国早期',
           'From Bořivoj I (c. 870): the homage at Regensburg (895), Wenceslaus, Boleslaus I and the bishopric of Prague (973), the succession crisis and Bolesław of Poland in Prague, until Jaromír\'s restoration (1004).',
           '自博日沃伊一世（约870年）起：雷根斯堡效忠（895年），瓦茨拉夫，博列斯拉夫一世与布拉格主教区（973年），继承危机与波兰之博列斯瓦夫据布拉格，至雅罗米尔复位（1004年）止。'),
         P(1004, 1085, 'Přemyslid duchy from Jaromír', '雅罗米尔以后之普热米斯尔公国',
           'From Jaromír\'s restoration (1004): Ulrich\'s conquest of Moravia, Bretislaus I and the seniority rule (1055), until Vratislaus II\'s royal coronation (1085).',
           '自雅罗米尔复位（1004年）起：乌尔里希征服摩拉维亚，布列季斯拉夫一世与长者继承法（1055年），至弗拉蒂斯拉夫二世加冕为王（1085年）止。'),
         P(1085, 1198, 'Dukes and the first crowns', '诸公与最初之王冠',
           'From Vratislaus II\'s coronation (1085): the struggles among the Přemyslids, Vladislaus II\'s crown (1158), Frederick I\'s interventions, until Ottokar I\'s hereditary kingship (1198).',
           '自弗拉蒂斯拉夫二世加冕（1085年）起：普热米斯尔家族内争，弗拉迪斯拉夫二世之王冠（1158年），腓特烈一世之干预，至奥托卡一世世袭王位（1198年）止。'),
         P(1198, 1306, 'Přemyslid kingdom', '普热米斯尔王国',
           'From Ottokar I\'s coronation (1198): the Golden Bull of Sicily (1212), German settlement and silver, Ottokar II\'s empire and the Marchfeld (1278), Wenceslaus II\'s Polish crown, until the line ended (1306).',
           '自奥托卡一世加冕（1198年）起：西西里金玺诏书（1212年），德意志移民与银矿，奥托卡二世之帝业与马希菲尔德之战（1278年），瓦茨拉夫二世之波兰王冠，至王系断绝（1306年）止。'),
         P(1306, 1346, 'Contested succession and John of Luxembourg', '继承之争与卢森堡的约翰',
           'From the end of the Přemyslids (1306): Rudolf of Habsburg and Henry of Carinthia, John of Luxembourg\'s election (1310), Silesia and Upper Lusatia, until his death at Crécy (1346).',
           '自普热米斯尔家族绝嗣（1306年）起：哈布斯堡的鲁道夫与卡林西亚的亨利，卢森堡的约翰当选（1310年），西里西亚与上卢萨蒂亚，至其战死于克雷西（1346年）止。'),
         P(1346, 1419, 'Charles IV and Wenceslaus IV', '查理四世与瓦茨拉夫四世',
           'From Charles IV\'s accession (1346): the archbishopric of Prague and the university (1348), the Golden Bull, Wenceslaus IV\'s conflicts with the lords, until his death and the Hussite rising (1419).',
           '自查理四世即位（1346年）起：布拉格大主教区与大学（1348年），金玺诏书，瓦茨拉夫四世与贵族之冲突，至其去世与胡斯派起义（1419年）止。'),
         P(1419, 1436, 'Hussite Revolution', '胡斯革命',
           'From the defenestration and Wenceslaus IV\'s death (1419): the crusades against the Hussites, Sigismund deposed by the diet of Čáslav (1421), Žižka and Prokop, Lipany (1434), until the Compacts of Basel (1436).',
           '自掷出窗外事件与瓦茨拉夫四世去世（1419年）起：讨伐胡斯派之十字军，恰斯拉夫议会废黜西吉斯蒙德（1421年），日什卡与普罗科普，利帕尼之战（1434年），至巴塞尔协约（1436年）止。'),
         P(1436, 1471, 'Utraquist kingdom and George of Poděbrady', '饼酒同领派王国与波杰布拉德的乔治',
           'From the Compacts of Basel (1436): Sigismund and Albert, the interregnum and Ladislaus the Posthumous, George of Poděbrady\'s election (1458) and the war with Matthias Corvinus, until George\'s death (1471).',
           '自巴塞尔协约（1436年）起：西吉斯蒙德与阿尔布雷希特，空位期与遗腹子拉迪斯劳斯，波杰布拉德的乔治当选（1458年）及与马加什·科尔温之战，至乔治去世（1471年）止。'),
         P(1471, 1526, 'Jagiellonian kingdom', '雅盖隆王国',
           'From Vladislaus II\'s election (1471): the peace of Olomouc (1479), the Kutná Hora religious peace (1485), the union with Hungary (1490), the Land Ordinance of 1500, until Louis II fell at Mohács (1526).',
           '自弗拉迪斯劳斯二世当选（1471年）起：奥洛穆茨和约（1479年），库特纳霍拉宗教和约（1485年），与匈牙利联合（1490年），1500年邦国法令，至路德维希二世战死于莫哈奇（1526年）止。'),
         P(1526, 1618, 'Habsburg kingdom of the estates', '哈布斯堡治下之等级王国',
           'From Ferdinand I\'s election (1526): the estates\' revolt of 1547, the Bohemian Confession (1575), Rudolf II\'s court at Prague and the Letter of Majesty (1609), until the defenestration of 1618.',
           '自斐迪南一世当选（1526年）起：1547年等级反抗，波希米亚信纲（1575年），鲁道夫二世之布拉格宫廷与《陛下诏书》（1609年），至1618年掷出窗外事件止。'),
         P(1618, 1620, 'Bohemian Revolt', '波希米亚起义',
           'From the defenestration of Prague (1618): the estates\' directors, the Bohemian Confederation and Frederick V\'s election (1619), until the battle of White Mountain (1620).',
           '自布拉格掷出窗外事件（1618年）起：等级之执政团，波希米亚邦联与腓特烈五世当选（1619年），至白山战役（1620年）止。'),
         P(1620, 1749, 'Kingdom after White Mountain', '白山战役后之王国',
           'From White Mountain (1620): the executions and confiscations, the Renewed Land Ordinance (1627) and re-Catholicisation, the Thirty Years\' War, the loss of Silesia (1742), until the chancellery was merged with Austria\'s (1749).',
           '自白山战役（1620年）起：处决与没收，《新邦国法令》（1627年）与重新天主教化，三十年战争，失去西里西亚（1742年），至宫廷总理府并入奥地利（1749年）止。')],
   src=W + ';' + FRAUS)

# --- adds (S230 screening; D1–D4 a)
def ADD(fields, spans, phases, src, why):
    return d.add_polity(fields={'region_id': CE, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)

N_EN = ('S230 C002. A Celtic kingdom of the eastern Alps, the Regnum Noricum, with its royal town on the Magdalensberg above the Zollfeld. Livy, from the Roman annals, '
        'names King Cincibilus, whose brother complained to the senate of Cassius Longinus\' plundering of his allies (170 BC), and the Norican embassies of 170–169 BC; '
        'the Cimbri defeated a Roman army at Noreia (113 BC); Caesar names King Voccio, whose sister married Ariovistus (c. 60 BC) and who sent 300 horsemen to Caesar (49 BC). '
        'The kingdom spread east to the Vienna basin after the Boii were defeated by the Dacians (c. 60–44 BC). Annexed by Rome after the Noricans joined the Pannonians in '
        'raiding Histria (16 BC): ruled by a prefect, then a province (Claudius). Start at the first attested king (I4 case note S49). Traditional (nominal) start: c. 400 BC '
        '(the Celtic settlement of the eastern Alps and the supposed foundation of the kingdom). Evidence tier A (I4 v1.24, borderline): first contemporary record 170 BC '
        '(Livy\'s annalistic account of the Norican embassy, from the senate\'s records; Caesar\'s own record of Voccio follows c. 58 BC).')
N_ZH = ('S230 C002。东阿尔卑斯之凯尔特王国“诺里库姆王国”，王城位于俯临措尔费尔德之马格达伦斯贝格。李维据罗马编年记载记辛奇比卢斯王，其弟向元老院控诉卡西乌斯·隆吉努斯劫掠其盟邦（前170年），'
        '及前170—169年诺里库姆使团；辛布里人于诺雷亚击败罗马军（前113年）；凯撒记沃基奥王，其妹嫁阿里奥维斯图斯（约前60年），并遣300骑兵助凯撒（前49年）。波伊人为达契亚人所败后（约前60—44年）'
        '王国东扩至维也纳盆地。诺里库姆人随潘诺尼亚人劫掠伊斯特里亚后为罗马吞并（前16年）：先由长官治理，后为行省（克劳狄乌斯）。起于首位可考之王（I4 S49案例）。传统（名义）起始：约前400年'
        '（凯尔特人定居东阿尔卑斯及传说中之建国）。证据等级A（I4 v1.24，临界）：最早同时代记载为前170年（李维据元老院记录所述诺里库姆使团；凯撒本人约前58年记沃基奥）。')
NOR = ADD({'evidence_tier': 'A', 'present_day_codes': 'AUT;SVN', 'name_en': 'Kingdom of Noricum', 'name_zh': '诺里库姆王国', 'enwiki': 'Noricum', 'wikidata': 'Q131434',
           'founder_en': '', 'founder_zh': ''},
          [SP(-170, -16, W + ';' + AEIOU_NOR + ';' + SASEL_KOS, N_EN, N_ZH, cert='disputed', sp='exact', ep='exact')],
          [P(-170, -60, 'Kingdom of Cincibilus\' successors', '辛奇比卢斯后继之王国',
             'From the embassy of King Cincibilus to Rome (170 BC): the hospitium with Rome, Norican iron and gold, the Cimbri at Noreia (113 BC), until the Boian war under Voccio (c. 60 BC).',
             '自辛奇比卢斯王遣使罗马（前170年）起：与罗马之宾友关系，诺里库姆之铁与金，辛布里人于诺雷亚（前113年），至沃基奥治下之波伊战争（约前60年）止。'),
           P(-60, -16, 'Voccio and the Roman alliance', '沃基奥与罗马同盟',
             'From the Boian siege of Noreia and Voccio\'s alliance with Ariovistus (c. 60 BC): expansion to the Danube, aid to Caesar (49 BC), until the Roman annexation (16 BC).',
             '自波伊人围攻诺雷亚及沃基奥与阿里奥维斯图斯结盟（约前60年）起：扩至多瑙河，援助凯撒（前49年），至罗马吞并（前16年）止。')],
          W + ';' + AEIOU_NOR, 'S230 C002 add')
M_EN = ('S230 C004. Maroboduus, a Marcomannic noble raised in Rome, became king of his people after their defeat by Drusus (c. 9 BC) and led them into Bohemia, where he built a '
        'kingdom with a royal seat and a league of Suebian peoples (Semnones, Langobardi, Lugii): Velleius Paterculus, who served under Tiberius, reports 70,000 foot and 4,000 '
        'horse trained on the Roman model, and Strabo the league. Tiberius\' two-pronged invasion (AD 6) was called off by the Pannonian revolt and a treaty recognised him as king; '
        'he stayed neutral in the war of Arminius (9, 14–16), lost the Semnones and Langobardi and fought Arminius indecisively (17). Catualda, a Marcomannic exile with Roman '
        'backing, took the royal seat (18/19) and was driven out by the Hermunduri (19); the Quadian Vannius, installed by Rome, followed (recorded i2_t3, X0889). The enwiki '
        'article is about the people. Evidence tier A (I4 v1.24): first contemporary record AD 6 (Velleius Paterculus, an officer in the campaign; Strabo, c. AD 18).')
M_ZH = ('S230 C004。在罗马长大之马科曼尼贵族马罗博杜斯于其族为德鲁苏斯所败后（约前9年）为王，率众入波希米亚，建有王都及苏维汇诸族（塞姆诺内斯人、伦巴第人、卢吉人）之同盟：'
        '曾随提比略作战之维莱伊乌斯·帕特尔库卢斯记其有按罗马方式训练之步兵七万、骑兵四千，斯特拉波记其同盟。提比略之两路进攻（6年）因潘诺尼亚叛乱而罢，订约承认其为王；'
        '其于阿米尼乌斯之战中（9、14—16年）中立，失塞姆诺内斯人与伦巴第人，并与阿米尼乌斯交战不分胜负（17年）。获罗马支持之马科曼尼流亡者卡图阿尔达夺其王都（18/19年），旋为赫尔蒙杜里人所逐（19年）；'
        '其后为罗马所立之夸迪人万尼乌斯（记为i2_t3，X0889）。英文维基条目为该民族。证据等级A（I4 v1.24）：最早同时代记载为6年（随军军官维莱伊乌斯·帕特尔库卢斯；斯特拉波，约18年）。')
MAR = ADD({'evidence_tier': 'A', 'present_day_codes': 'CZE;DEU', 'name_en': 'Kingdom of the Marcomanni', 'name_zh': '马科曼尼王国', 'enwiki': 'Marcomanni', 'wikidata': 'Q209851',
           'founder_en': 'Maroboduus', 'founder_zh': '马罗博杜斯'},
          [SP(-9, 19, W + ';' + ADB_MARBOD, M_EN, M_ZH, sp='circa', ep='exact')],
          [P(-9, 19, 'Kingdom of Maroboduus', '马罗博杜斯王国',
             'From Maroboduus\' kingship and the move into Bohemia (c. 9 BC): the Suebian league, Tiberius\' aborted invasion and the treaty (AD 6), the war with Arminius (17), until Catualda\'s fall (19).',
             '自马罗博杜斯为王并迁入波希米亚（约前9年）起：苏维汇同盟，提比略中止之进攻与和约（6年），与阿米尼乌斯之战（17年），至卡图阿尔达倒台（19年）止。')],
          W + ';' + ADB_MARBOD, 'S230 C004 add')
R_EN = ('S230 C011. After the Nedao (454) the Rugii held a kingdom north of the Danube in Lower Austria, opposite the Roman towns of Noricum, whose people paid them tribute. '
        'Eugippius\' Life of Severinus (511), by the saint\'s disciple who witnessed these years, names King Flaccitheus (by 467), his son Feletheus (Feva) with Queen Giso, and '
        'their son Frederick; the Fasti Vindobonenses record Odoacer\'s victory over King Feva (487). Feletheus supported Odoacer in 476, Odoacer destroyed the kingdom (487) and '
        'drove out Frederick (488), who joined Theoderic. Evidence tier A (I4 v1.24, borderline): first contemporary record 487 (the Fasti Vindobonenses); the Life of Severinus '
        '(511) is an eyewitness account of the whole reign list.')
R_ZH = ('内达奥河之战（454年）后鲁吉人据下奥地利多瑙河以北之王国，与诺里库姆诸罗马城镇隔河相对，城民向其纳贡。圣塞维里努斯之弟子、亲历其时之欧吉皮乌斯所撰《塞维里努斯传》（511年）'
        '记弗拉基特乌斯王（467年前已在位）、其子费莱特乌斯（费瓦）与王后吉索，及其子弗里德里克；《维也纳年表》记奥多亚克胜费瓦王（487年）。费莱特乌斯于476年支持奥多亚克，奥多亚克灭其国（487年）'
        '并逐弗里德里克（488年），后者投奔狄奥多里克。证据等级A（I4 v1.24，临界）：最早同时代记载为487年（《维也纳年表》）；《塞维里努斯传》（511年）为全部王系之亲历记述。')
RUG = ADD({'evidence_tier': 'A', 'present_day_codes': 'AUT', 'name_en': 'Kingdom of the Rugii', 'name_zh': '鲁吉人王国', 'enwiki': 'Rugiland', 'wikidata': 'Q872644',
           'founder_en': 'Flaccitheus', 'founder_zh': '弗拉基特乌斯'},
          [SP(467, 488, W + ';' + RE_FEL, R_EN, R_ZH, sp='circa', ep='exact')],
          [P(467, 488, 'Kings of the Rugii on the Danube', '多瑙河畔之鲁吉诸王',
             'From Flaccitheus\' kingdom (by 467): wars with the Ostrogoths, tribute from the towns of Noricum and Severinus\' mediation, Feletheus and Odoacer, until Odoacer\'s conquest (487–488).',
             '自弗拉基特乌斯之王国（467年前）起：与东哥特人之战，诺里库姆诸城之贡赋与塞维里努斯之调停，费莱特乌斯与奥多亚克，至奥多亚克征服（487—488年）止。')],
          W + ';' + RE_FEL, 'S230 C011 add')
T_EN = ('S230 C012. A kingdom of the Thuringii between the Harz and the Main, perhaps reaching the Danube, with its royal seat at Scithingi (Burgscheidungen) on the Unstrut. '
        'Theoderic\'s letter to King Hermanfrid with the gift of his niece Amalaberga (Cassiodorus, Variae 4.1, c. 507–511) is the contemporary record; Gregory of Tours names '
        'King Bisinus and his sons Baderic, Hermanfrid and Berthar, who shared the kingdom until Hermanfrid killed Berthar and, with Theuderic I\'s help, Baderic (529). After '
        'Theoderic\'s death the Franks of Theuderic and Chlothar defeated Hermanfrid on the Unstrut (531) and took the kingdom; Hermanfrid was killed at Zülpich (c. 534). '
        'Start at the first attested king, Bisinus (c. 480; Gregory\'s story of Childeric\'s exile with him c. 457–463 is doubted). Evidence tier A (I4 v1.24): first contemporary '
        'record c. 507 (Theoderic\'s letter, Variae 4.1).')
T_ZH = ('S230 C012。哈茨山与美因河之间之图林根王国，或南及多瑙河，王都位于翁斯特鲁特河畔之斯基廷吉（布尔格沙伊东根）。狄奥多里克致赫尔曼弗里德王并以其甥女阿马拉贝尔加许嫁之信'
        '（卡西奥多鲁斯《杂录》4.1，约507—511年）为同时代记载；图尔的格雷戈里记比西努斯王及其子巴德里克、赫尔曼弗里德与贝尔塔尔，三人分治王国，至赫尔曼弗里德杀贝尔塔尔并借提乌德里克一世之助杀巴德里克（529年）。'
        '狄奥多里克死后，提乌德里克与克洛泰尔之法兰克人于翁斯特鲁特河败赫尔曼弗里德（531年）并取其国；赫尔曼弗里德于聚尔皮希被杀（约534年）。起于首位可考之王比西努斯（约480年；格雷戈里所述希尔德里克约457—463年流亡其处之事存疑）。'
        '证据等级A（I4 v1.24）：最早同时代记载为约507年（狄奥多里克之信，《杂录》4.1）。')
THU = ADD({'evidence_tier': 'A', 'present_day_codes': 'DEU', 'name_en': 'Kingdom of the Thuringii', 'name_zh': '图林根王国', 'enwiki': 'Thuringi', 'wikidata': 'Q160892',
           'founder_en': 'Bisinus', 'founder_zh': '比西努斯'},
          [SP(480, 531, W + ';' + DB_IRMFRID + ';' + LZT_THUR, T_EN, T_ZH, cert='disputed', sp='circa', ep='exact')],
          [P(480, 531, 'Kings of the Thuringii', '图林根诸王',
             'From King Bisinus (c. 480): the alliance with Theoderic and the marriage of Amalaberga (c. 510), the shared rule of Bisinus\' sons and Hermanfrid\'s sole rule (529), until the Frankish victory on the Unstrut (531).',
             '自比西努斯王（约480年）起：与狄奥多里克结盟及阿马拉贝尔加之婚姻（约510年），比西努斯诸子分治与赫尔曼弗里德独治（529年），至法兰克人翁斯特鲁特河之胜（531年）止。')],
          W + ';' + DB_IRMFRID, 'S230 C012 add')
BV_EN = ('S230 C015 (test; D2 a). The Agilolfing dukes of the Bavarians held their duchy under the Merovingians (Garibald I, c. 555; Tassilo I installed by Childebert II, 591: '
         'I5 V1), and the Carolingian mayors imposed their candidates by war (Odilo 743). Tassilo III, installed as a child by Pippin within the house (748, investiture), swore '
         'vassalage at Compiègne (757) but left Pippin\'s Aquitanian campaign (763) and ruled on his own for twenty-four years: his own synods (Dingolfing, Neuching) and law, '
         'the marriage to Desiderius\' daughter Liutperga and the Lombard alliance, the conquest of Carantania (772), dealings with the pope and the Avars (I5 V1–V3, I1: '
         'nominal suzerainty). Charlemagne\'s armies forced his submission on the Lechfeld (3 October 787); he was deposed at Ingelheim (788). D2 a. Nominal start: c. 555 '
         '(Garibald I, the first Agilolfing duke). Nominal end: 788 (the deposition at Ingelheim). Evidence tier A (I4 v1.24): first contemporary record 763 (the Royal Frankish Annals).')
BV_ZH = ('S230 C015（检验；D2 a）。阿吉洛尔芬家族之巴伐利亚公于墨洛温王朝下领其公国（约555年加里巴尔德一世；591年希尔德贝尔特二世立塔西洛一世：I5 V1），加洛林宫相以武力扶立其人选（743年奥迪洛）。'
         '塔西洛三世幼年由丕平于家族内扶立（748年，册封），于贡比涅宣誓为附庸（757年），然于763年离开丕平之阿基坦战役，此后自主统治二十四年：自行召开宗教会议（丁戈尔芬、诺伊兴）并立法，'
         '娶德西德里乌斯之女柳特佩尔加并与伦巴第结盟，征服卡兰塔尼亚（772年），与教宗及阿瓦尔人往来（I5 V1—V3，I1：名义宗主）。查理曼之军迫其于莱希菲尔德归顺（787年10月3日）；788年于英格尔海姆被废。'
         'D2 a。名义起始：约555年（首位阿吉洛尔芬公爵加里巴尔德一世）。名义终止：788年（于英格尔海姆被废）。证据等级A（I4 v1.24）：最早同时代记载为763年（《法兰克王家编年史》）。')
BAV = ADD({'evidence_tier': 'A', 'present_day_codes': 'DEU;AUT;ITA', 'name_en': 'Duchy of Bavaria', 'name_zh': '巴伐利亚公国', 'qualifier_en': 'Agilolfing', 'qualifier_zh': '阿吉洛尔芬家族',
           'enwiki': 'Duchy of Bavaria', 'wikidata': '', 'founder_en': 'Tassilo III', 'founder_zh': '塔西洛三世'},
          [SP(763, 787, W + ';' + NDB_TASSILO + ';' + CAS_TASSILO, BV_EN, BV_ZH, sp='exact', ep='exact')],
          [P(763, 787, 'Reign of Tassilo III', '塔西洛三世在位时期',
             'From Tassilo III\'s desertion of Pippin\'s army (763): the Lombard marriage, the synods of Dingolfing and Neuching, the conquest of Carantania (772), until his submission on the Lechfeld (787).',
             '自塔西洛三世离开丕平之军（763年）起：伦巴第联姻，丁戈尔芬与诺伊兴宗教会议，征服卡兰塔尼亚（772年），至其于莱希菲尔德归顺（787年）止。')],
          W + ';' + NDB_TASSILO, 'S230 C015 test (D2 a: a polity 763–787)')
O1_EN = ('S230 C023 (D1 a). The Frankish annals name the princes of the Obotrites (Abodrites), Charlemagne\'s allies in the Saxon wars: Witzan, "king of the Abodrites", with '
         'the Frankish army against the Wilzi (789) and slain by the Saxons (795); Thrasco, who defeated the Nordliudi at Bornhöved (798), received Nordalbingia (804) and was '
         'killed by Godfred\'s men (809); Slavomir, deposed by a Frankish army (819), and Ceadrag, Thrasco\'s son, given the kingdom (investiture within the house); Gostomysl, '
         'killed when Louis the German crushed the Obotrites (844) and set duces over them. The Bavarian Geographer counts 53 civitates. Ends 844 (I5 V1: Louis\' duces). The '
         'record then breaks: Tabomuizl (862) appears as a subject dux, and no prince is named again until Nako (c. 954), who is not attested as Witzan\'s line, so the '
         'Nakonid principality is a polity of its own (D1 a; §3.3, S227 R1 a reading). The enwiki "Obotrites" article is set on the later principality. Evidence tier A (I4 v1.24): '
         'first contemporary record 789 (the Royal Frankish Annals: Witzan).')
O1_ZH = ('S230 C023（D1 a）。法兰克编年史载奥博德里特人（阿博德里特人）诸侯，为查理曼于萨克森战争中之盟友：“阿博德里特人之王”维灿随法兰克军讨伐维尔齐人（789年），795年为萨克森人所杀；'
         '特拉斯科于博恩赫弗德败北方萨克森人（798年），获北阿尔宾吉亚（804年），809年为戈德弗雷德之人所杀；斯拉沃米尔为法兰克军所废（819年），其王国授予特拉斯科之子切阿德拉格（家族内册封）；'
         '日耳曼人路易击溃奥博德里特人时戈斯托米斯尔被杀（844年），路易遂设公以治之。巴伐利亚地理志记其有53城。止于844年（I5 V1：路易所设之公）。其后记载中断：塔博米斯尔（862年）为臣属之公，'
         '直至纳科（约954年）始复有诸侯名讳，且未见与维灿同系，故纳科家族之公国自为一政权（D1 a；§3.3，S227 R1 a解读）。英文维基“奥博德里特人”条目设于后一公国。证据等级A（I4 v1.24）：'
         '最早同时代记载为789年（《法兰克王家编年史》：维灿）。')
OB1 = ADD({'evidence_tier': 'A', 'present_day_codes': 'DEU', 'name_en': 'Principality of the Obotrites', 'name_zh': '奥博德里特公国', 'qualifier_en': 'Carolingian era',
           'qualifier_zh': '加洛林时代', 'enwiki': '', 'wikidata': '', 'founder_en': 'Witzan', 'founder_zh': '维灿'},
          [SP(789, 844, W + ';' + ELBE, O1_EN, O1_ZH, sp='circa', ep='exact')],
          [P(789, 844, 'Obotrite princes of the Frankish annals', '法兰克编年史中之奥博德里特诸侯',
             'From Witzan\'s alliance with Charlemagne against the Wilzi (789): Bornhöved (798) and Nordalbingia, Godfred\'s destruction of Reric (808), Slavomir and Ceadrag, until Louis the German\'s conquest (844).',
             '自维灿与查理曼结盟讨伐维尔齐人（789年）起：博恩赫弗德之战（798年）与北阿尔宾吉亚，戈德弗雷德摧毁雷里克（808年），斯拉沃米尔与切阿德拉格，至日耳曼人路易征服（844年）止。')],
          W + ';' + ELBE, 'S230 C023 add (D1 a: the Carolingian-era principality)')
V_EN = ('S230 C022 (test; D3 a). The Royal Frankish Annals name the kings of the Wilzi (Veleti) between the Elbe and the Oder: Dragowit, "who far excelled the other petty '
        'kings of the Wilzi in nobility and age", submitted to Charlemagne at his civitas and gave hostages (789); the Wilzi joined Godfred against the Obotrites (808), took '
        'the Elbe fort of Hohbuoki (810) and gave hostages again (812); King Liub fell fighting the Obotrites, his son Milegast was deposed by the people for breaking custom, '
        'and his brother Celadrag was made king, Louis the Pious confirming the people\'s choice at Frankfurt (823: investiture). A dated succession in a contemporary record '
        '(I4; S227 R1 a reading); tribute and hostages are not a V1–V3 failure while the kings made their own wars. Ends with the record (c. 823); the Lutici of 983 are a '
        'polity of their own. Evidence tier A (I4 v1.24): first contemporary record 789 (the Royal Frankish Annals).')
V_ZH = ('S230 C022（检验；D3 a）。《法兰克王家编年史》载易北河与奥得河之间维尔齐人（韦莱蒂人）诸王：德拉戈维特“在出身与年岁上远超维尔齐人其他小王”，于其城下归顺查理曼并交人质（789年）；'
        '维尔齐人随戈德弗雷德攻奥博德里特人（808年），取易北河之霍布奥基堡（810年），复交人质（812年）；柳布王与奥博德里特人交战阵亡，其子米莱加斯特因违背习俗为人民所废，其弟切拉德拉格被立为王，'
        '虔诚者路易于法兰克福确认人民之选择（823年：册封）。同时代记载中有可断代之继承（I4；S227 R1 a解读）；诸王自行作战时，纳贡与人质不构成V1—V3之不符。随记载而终（约823年）；983年之柳蒂奇人另为一政权。'
        '证据等级A（I4 v1.24）：最早同时代记载为789年（《法兰克王家编年史》）。')
VEL = ADD({'evidence_tier': 'A', 'present_day_codes': 'DEU;POL', 'name_en': 'Kingdom of the Veleti', 'name_zh': '韦莱蒂王国', 'enwiki': 'Veleti', 'wikidata': 'Q697224',
           'founder_en': 'Dragowit', 'founder_zh': '德拉戈维特'},
          [SP(789, 823, W + ';' + ELBE, V_EN, V_ZH, cert='disputed', sp='circa', ep='circa')],
          [P(789, 823, 'Kings of the Wilzi', '维尔齐诸王',
             'From Dragowit\'s submission to Charlemagne (789): the alliance with Godfred against the Obotrites (808), the taking of Hohbuoki (810), until Celadrag\'s succession (823).',
             '自德拉戈维特归顺查理曼（789年）起：与戈德弗雷德结盟攻奥博德里特人（808年），夺取霍布奥基（810年），至切拉德拉格继位（823年）止。')],
          W + ';' + ELBE, 'S230 C022 test (D3 a: a polity c. 789–c. 823)')
O2_EN = ('S230 C023 (D1 a). Nako, prince of the Obotrites from Mecklenburg (Michelenburg), and his brother Stoigniew were defeated by Otto I on the Raxa (955); Nako took '
         'baptism and paid tribute to the Billung march. His sons Mstivoj and Mstidrag joined the Slav rising of 983 and burned Hamburg; Mstislav and Udo followed. Ratibor (1028) '
         'took the principality from the Nakonids; Gottschalk, Udo\'s son, returned with Danish help (1043), ruled a "kingdom of the Slavs" over the Wagrians, Polabians and '
         'Lutician tribes and founded bishoprics, until the pagan rising that killed him (1066). Kruto, a pagan prince, ruled to 1093; Gottschalk\'s son Henry killed him and '
         'reigned as "king" from Liubice (1093–1127), taking tribute from the Rani; after his sons\' deaths Lothair III granted the land to Canute Lavard (1129), Henry\'s kinsman '
         'through Mstivoj\'s daughter (investiture of a prince of the house). Niklot, prince of the Obotrites and of the Kessinians and Circipanians, took power after Canute\'s '
         'murder (1131), resisted the Wendish Crusade (1147) and fell fighting Henry the Lion (1160). Ends 1160: Henry the Lion set Saxon counts over Schwerin and the land. '
         'Nominal end: 1167 (Niklot\'s son Pribislav restored as Henry\'s vassal, Prince of Mecklenburg). Evidence tier A (I4 v1.24): first contemporary record 955 (Widukind of '
         'Corvey, writing c. 967–973: the Raxa).')
O2_ZH = ('S230 C023（D1 a）。驻梅克伦堡（米歇伦堡）之奥博德里特诸侯纳科及其弟斯托伊格涅夫于拉克萨河为奥托一世所败（955年）；纳科受洗并向比隆边区纳贡。其子姆斯季沃伊与姆斯季德拉格参加983年斯拉夫起义，'
         '焚汉堡；姆斯季斯拉夫与乌多相继。拉蒂博尔（1028年）自纳科家族夺取公国；乌多之子戈特沙尔克借丹麦之助回国（1043年），统治瓦格里亚人、易北人与柳蒂奇诸部之“斯拉夫王国”，并设主教区，'
         '至多神教起事杀之（1066年）。多神教诸侯克鲁托统治至1093年；戈特沙尔克之子亨利杀之，自利乌比采以“王”统治（1093—1127年），并向拉尼人征贡；其诸子死后洛泰尔三世将其地授予克努特·拉瓦尔德（1129年），'
         '后者经姆斯季沃伊之女为亨利之亲族（册封家族成员）。奥博德里特及凯西尼与齐尔奇帕尼之诸侯尼克洛特于克努特遇刺后掌权（1131年），抵御文德十字军（1147年），1160年与狮子亨利交战阵亡。'
         '止于1160年：狮子亨利设萨克森伯爵治什未林及其地。名义终止：1167年（尼克洛特之子普里比斯拉夫复为亨利之附庸，即梅克伦堡诸侯）。证据等级A（I4 v1.24）：最早同时代记载为955年'
         '（科尔维的维杜金德，约967—973年成书：拉克萨河之战）。')
OB2 = ADD({'evidence_tier': 'A', 'present_day_codes': 'DEU', 'name_en': 'Principality of the Obotrites', 'name_zh': '奥博德里特公国', 'qualifier_en': 'Nakonid era',
           'qualifier_zh': '纳科家族时代', 'enwiki': 'Obotrites', 'wikidata': 'Q156108', 'founder_en': 'Nako', 'founder_zh': '纳科'},
          [SP(954, 1160, W, O2_EN, O2_ZH, sp='circa', ep='exact')],
          [P(954, 1028, 'Nakonid princes', '纳科家族诸侯',
             'From Nako (c. 954): the Raxa (955), baptism and tribute, Mstivoj and the Slav rising (983), Mstislav and Udo, until Ratibor took the principality (1028).',
             '自纳科（约954年）起：拉克萨河之战（955年），受洗与纳贡，姆斯季沃伊与斯拉夫起义（983年），姆斯季斯拉夫与乌多，至拉蒂博尔夺取公国（1028年）止。'),
           P(1028, 1043, 'Ratibor', '拉蒂博尔',
             'From Ratibor\'s seizure of power (1028): wars with the Danes, until Gottschalk\'s return (1043).', '自拉蒂博尔掌权（1028年）起：与丹麦人之战，至戈特沙尔克归国（1043年）止。'),
           P(1043, 1066, 'Gottschalk\'s kingdom of the Slavs', '戈特沙尔克之斯拉夫王国',
             'From Gottschalk\'s return with Danish help (1043): rule over the Wagrians, Polabians and Lutician tribes, the bishoprics of Ratzeburg and Mecklenburg, until the pagan rising (1066).',
             '自戈特沙尔克借丹麦之助归国（1043年）起：统治瓦格里亚人、易北人与柳蒂奇诸部，设拉策堡与梅克伦堡主教区，至多神教起事（1066年）止。'),
           P(1066, 1093, 'Reign of Kruto', '克鲁托在位时期',
             'From the pagan rising and Kruto\'s rule (1066): the sack of Hamburg and Schleswig, until Kruto was killed by Gottschalk\'s son Henry (1093).',
             '自多神教起事与克鲁托统治（1066年）起：劫掠汉堡与石勒苏益格，至克鲁托为戈特沙尔克之子亨利所杀（1093年）止。'),
           P(1093, 1131, 'Henry and Canute Lavard', '亨利与克努特·拉瓦尔德',
             'From Henry\'s victory at Schmilau (1093): his kingdom at Liubice, tribute from the Rani, his sons\' war, Canute Lavard\'s lordship (1129), until Canute\'s murder (1131).',
             '自亨利施米劳之胜（1093年）起：其利乌比采王国，向拉尼人征贡，诸子之争，克努特·拉瓦尔德之统治（1129年），至克努特遇刺（1131年）止。'),
           P(1131, 1160, 'Reign of Niklot', '尼克洛特在位时期',
             'From Niklot\'s seizure of power (1131): rule over the Kessinians and Circipanians, Dobin and the Wendish Crusade (1147), until his death fighting Henry the Lion (1160).',
             '自尼克洛特掌权（1131年）起：统治凯西尼与齐尔奇帕尼，多宾与文德十字军（1147年），至其与狮子亨利交战阵亡（1160年）止。')],
          W, 'S230 C023 add (D1 a: the Nakonid and Niklotid principality)')
L_EN = ('S230 C036 (test; D4 a). The Lutician Federation of the Redarii, Circipani, Kessini and Tollensians, with its temple and assembly at Riedegost (Rethra), had no '
        'prince: Thietmar, a contemporary, describes assemblies that decided by consensus and fined dissenters. The Lutici led the Slav rising of 983 that destroyed the bishoprics '
        'of Havelberg and Brandenburg and German rule east of the Elbe, held off the annual campaigns of the Saxon princes and Mieszko I (985–997), and made an alliance with '
        'Henry II at Quedlinburg (1003) against Bolesław I of Poland, fighting in his wars to 1017. Under the S227 R2 a reading an assembly community that made law for the land '
        'and acted for it outside, with no overlord\'s officials, for about 25 years, is a polity. Ends 1057: the civil war between the Circipani and Kessini and the Redarii and '
        'Tollensians (1056–1057), in which the Obotrite Gottschalk and the Saxons intervened, broke the federation. No ruler rows (no office-holders are known). Evidence tier '
        'A (I4 v1.24): first contemporary record 983 (Thietmar of Merseburg).')
L_ZH = ('S230 C036（检验；D4 a）。由雷达里人、齐尔奇帕尼人、凯西尼人与托伦斯人组成之柳蒂奇联盟，神庙与集会设于里德戈斯特（雷特拉），无诸侯：同时代之蒂特马尔记其集会以共识决断并罚违者。'
        '柳蒂奇人领导983年斯拉夫起义，摧毁哈弗尔贝格与勃兰登堡主教区及易北河以东之德意志统治，抵御萨克森诸侯与梅什科一世之年年进攻（985—997年），并于奎德林堡与亨利二世结盟（1003年）'
        '以抗波兰之博列斯瓦夫一世，参战至1017年。依S227 R2 a解读，为其地立法并对外代表其地、无宗主官员治理、历时约25年之集会共同体为政权。止于1057年：齐尔奇帕尼人与凯西尼人对雷达里人与托伦斯人之内战'
        '（1056—1057年），奥博德里特之戈特沙尔克与萨克森人介入，联盟瓦解。无统治者行（无可考之职官）。证据等级A（I4 v1.24）：最早同时代记载为983年（梅泽堡的蒂特马尔）。')
LUT = ADD({'evidence_tier': 'A', 'present_day_codes': 'DEU', 'name_en': 'Lutician Federation', 'name_zh': '柳蒂奇联盟', 'enwiki': 'Lutici', 'wikidata': 'Q14652273',
           'founder_en': '', 'founder_zh': ''},
          [SP(983, 1057, W + ';' + BOHEMIA_LUEBKE, L_EN, L_ZH, sp='exact', ep='exact')],
          [P(983, 1057, 'Assembly federation of Rethra', '雷特拉集会联盟',
             'From the Slav rising (983): the wars with the Saxon princes and Poland, the alliance with Henry II (1003) and the wars against Bolesław I, until the civil war of 1056–1057.',
             '自斯拉夫起义（983年）起：与萨克森诸侯及波兰之战，与亨利二世结盟（1003年）及对博列斯瓦夫一世之战，至1056—1057年内战止。')],
          W + ';' + BOHEMIA_LUEBKE, 'S230 C036 test (D4 a: a polity 983–1057)')
ADDS = [NOR, MAR, RUG, THU, BAV, OB1, VEL, OB2, LUT]
assert ADDS == ['P02031', 'P02032', 'P02033', 'P02034', 'P02035', 'P02036', 'P02037', 'P02038', 'P02039'], ADDS
ALL = LEG + ADDS

# ------------------------------------------------------------------ 2. names
NAMES = [(NOR, 'official', 'Regnum Noricum', '诺里库姆王国', '', '', W, 'The Roman name of the kingdom', '罗马人对该王国之称呼'),
         (RUG, 'historiographic', 'Rugiland', '鲁吉兰', '', '', W, 'The Lombard and modern name of the Rugian land north of the Danube', '伦巴第人与今人对多瑙河以北鲁吉人之地之称呼'),
         (VEL, 'alternative', 'Kingdom of the Wilzi', '维尔齐王国', '', '', W, 'Wilzi, the Frankish name of the Veleti', '维尔齐，法兰克人对韦莱蒂人之称呼'),
         (MAR, 'historiographic', 'Kingdom of Maroboduus', '马罗博杜斯王国', '', '', W, 'After its founder', '以其建立者为名'),
         (HRE, 'historiographic', 'Holy Roman Empire of the German Nation', '德意志民族神圣罗马帝国', '1474', '1806', W,
          'The style used from the late 15th century (first in an imperial document of 1474)', '15世纪末起使用之称号（1474年首见于帝国文书）'),
         (BOH, 'historiographic', 'Lands of the Bohemian Crown', '波希米亚王冠领地', '1348', '1749', W, 'Charles IV\'s union of Bohemia, Moravia, Silesia and the Lusatias (1348)',
          '查理四世合波希米亚、摩拉维亚、西里西亚与卢萨蒂亚为一体（1348年）')]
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
    if rid and en is None:
        en = row(rid)['name_en']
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
def DEL(rid, why):
    assert row(rid)['polity_id'] in LEG
    d.delete_ruler(rid, reason=why, source=W); DROP.add(rid)
MON, RIV, EFF, REG = 'monarch', 'rival_claimant', 'effective_ruler', 'regent'
KING, EMP, QUEEN, KHAGAN, PRINCE, DUKE, REGT = 'title.king', 'title.emperor', 'title.queen', 'title.khagan', 'title.prince', 'title.duke_gongjue', 'title.regent_shezheng'
C, EX, FL = 'circa', 'exact', 'floruit'

# --- Hunnic Empire (enwiki "List of kings of the Huns" and the king articles; History Files)
LH = ('enwiki "List of kings of the Huns" and the king articles; The History Files, "Huns"', '英文维基“匈人君主列表”及诸王条目；History Files“匈人”')
SH = W + ';' + HISTFILES_HUNS
DEL('R003767', 'Balamber is known only from Jordanes (c. 551), possibly a confusion; before the span (D7 a); standards I4 case note S49 (rulers known only from legend are not entered)')
for rid, s, e, sp, ep, cert, xe, xz in [
        ('R003768', 400, 409, FL, FL, 'probable', 'fl. 400–409: killed Gainas (400), fought Radagaisus for Stilicho (406), raided Thrace (408); died before 412', '在位可考400—409年：杀盖纳斯（400年），为斯提利科抗拉达盖苏斯（406年），劫掠色雷斯（408年）；412年前卒'),
        ('R003769', 412, 412, FL, FL, 'probable', 'fl. 412: received Olympiodorus\' embassy as "the first of the kings"', '在位可考412年：以“诸王之首”接待奥林匹奥多鲁斯使团'),
        ('R003770', 420, 430, C, EX, 'probable', 'c. 420–430, co-ruler with his brother Rugila; died on campaign against the Burgundians (430)', '约420—430年，与其弟鲁吉拉共治；征勃艮第人时卒（430年）'),
        ('R003771', 420, 434, C, EX, 'probable', 'c. 420–434 (sole ruler from 430); treaty with the Eastern Romans', '约420—434年（430年起独治）；与东罗马订约'),
        ('R003772', 434, 445, EX, C, 'probable', '434–c. 445, co-ruler with his brother Attila, who had him killed', '434—约445年，与其弟阿提拉共治，为阿提拉所杀'),
        ('R003773', 434, 453, EX, EX, 'probable', '434–453 (sole ruler from c. 445)', '434—453年（约445年起独治）'),
        ('R003774', 453, 454, EX, EX, 'probable', '453–454, killed at the Nedao', '453—454年，战死于内达奥河'),
        ('R003775', 454, 469, EX, EX, 'probable', '454–469, killed fighting the Romans; his head was shown at Constantinople', '454—469年，与罗马人交战身亡，首级示于君士坦丁堡'),
        ('R003776', 454, 469, EX, C, 'probable', '454–after 469; led his Huns to the Dobruja', '454—469年后；率其匈人至多布罗加')]:
    R(HUN, rid, None, None, s, e, KING, MON, sp=sp, ep=ep, cert=cert, x_en=xe, x_zh=xz, src=SH, lst=LH)

# --- Avar Khaganate (enwiki "Pannonian Avars" list of known khagans, after Lukács; World History Encyclopedia)
LA = ('enwiki "Pannonian Avars" (list of known khagans)', '英文维基“潘诺尼亚阿瓦尔人”（已知可汗列表）')
R(AVR, 'R004675', 'Bayan I', '拜扬一世', 562, 602, KHAGAN, sp=C, x_en='c. 562–602 (Menander; Theophylact)', x_zh='约562—602年（米南德；狄奥菲拉克特）', src=W + ';' + WHE_AVARS, lst=LA)
R(AVR, 'R004676', 'Bayan II', '拜扬二世', 602, 617, KHAGAN, sp=C, ep=C, cert='disputed', x_en='c. 602–617; Bayan\'s son, whose name is not recorded (the name is a modern convention)', x_zh='约602—617年；拜扬之子，名讳不详（此名为今人约定）', lst=LA)
R(AVR, 'R004677', 'Bayan III', '拜扬三世', 617, 630, KHAGAN, sp=C, ep=C, cert='disputed', x_en='c. 617–630; khagan at the siege of Constantinople (626), name not recorded; the legacy row "Organa" was a Bulgar prince, Kubrat\'s uncle', x_zh='约617—630年；626年围君士坦丁堡之可汗，名讳不详；原行“奥尔加纳”乃保加尔首领、库布拉特之叔', lst=LA)

# --- Samo's Empire
R(SAMO, 'R004890', 'Samo', '萨莫', 623, 658, KING, sp=C, ep=C, x_en='623/624–658/659, chosen king by the Wends (Fredegar)', x_zh='623/624—658/659年，为文德人推立为王（弗雷德加）', src=W + ';' + FRAUS,
  lst=('enwiki "Samo"; Fraus, "Panovníci českých zemí"', '英文维基“萨莫”；Fraus《捷克诸邦君主》'))

# --- Carantania (D6 a: c. 658–c. 743)
LC = ('enwiki "Carantania" and "Boruth"; Austria-Forum, "Borouth"', '英文维基“卡兰塔尼亚”“博鲁特”；奥地利论坛“博鲁特”')
R(CAR, 'R005059', 'Boruth', '博鲁特', 740, 743, PRINCE, sp=C, ep=C, x_en='c. 740–c. 750, the first Carantanian prince known by name; row cut at his submission to Odilo (c. 743)', x_zh='约740—约750年，首位有名可考之卡兰塔尼亚公；本行止于其归附奥迪洛（约743年）',
  src=W + ';' + AF_KARANT, lst=LC)
DEL('R005058', 'Valuk, "duke of the Wends" (Fredegar, 631), ruled a march within Samo\'s time, before the span, and is not attested as a Carantanian prince (span note)')
for rid in ('R005060', 'R005061', 'R005062', 'R023924'):
    DEL(rid, 'prince under Bavarian and Frankish overlordship after Carantania\'s end (c. 743, D6 a): rulers of a dependent period are not listed (§3.3a)')

# --- Great Moravia (enwiki "Great Moravia" and the ruler articles; Fraus)
LG = ('enwiki "Great Moravia" and the ruler articles; Fraus, "Panovníci českých zemí"', '英文维基“大摩拉维亚”及诸君条目；Fraus《捷克诸邦君主》')
SG = W + ';' + FRAUS
R(GMO, 'R006157', None, None, 833, 846, DUKE, sp=C, x_en='c. 830–846; deposed by Louis the German', x_zh='约830—846年；为日耳曼人路易所废', src=SG, lst=LG)
R(GMO, 'R006158', None, None, 846, 870, DUKE, x_en='846–870; installed by Louis the German, handed to the Franks by Svatopluk and blinded', x_zh='846—870年；日耳曼人路易所立，为斯瓦托普卢克交与法兰克人并刺瞎', src=SG, lst=LG)
R(GMO, 'R006159', 'Svatopluk I', None, 870, 894, KING, x_en='870–894; called king (rex) by the Annals of Fulda and Pope John VIII (880); the legacy rows 870–885 (duke) and 885–894 (king) are merged', x_zh='870—894年；《富尔达编年史》与教宗约翰八世（880年）称其为王；原870—885年（公）与885—894年（王）两行合并', src=SG, lst=LG)
DEL('R006161', 'merged into R006159 (Svatopluk I, 870–894): no source dates a change of title in 885')
R(GMO, 'R006160', None, None, 871, 871, DUKE, RIV, x_en='871, a Mojmírid kinsman who led the rising against the Frankish governors while Svatopluk was a prisoner', x_zh='871年，斯瓦托普卢克被囚时领导反法兰克总督起事之莫伊米尔家族成员', src=W, lst=LG)
R(GMO, 'R006162', None, None, 894, 907, DUKE, ep=C, x_en='894–c. 906/907; last recorded 906', x_zh='894—约906/907年；末次记载906年', src=SG, lst=LG)
R(GMO, '', 'Svatopluk II', '斯瓦托普卢克二世', 895, 899, DUKE, RIV, sp=C, x_en='c. 895–899, prince of Nitra, rose against his brother Mojmír II with Bavarian help (898–899)', x_zh='约895—899年，尼特拉之公，借巴伐利亚之助反其兄莫伊米尔二世（898—899年）', lst=LG)

# --- Holy Roman Empire (enwiki "List of German monarchs"; Imladjov chronology; Library of Congress country study)
LE = ('enwiki "List of German monarchs"; Imladjov, "Holy Roman Empire" chronology', '英文维基“德意志君主列表”；Imladjov《神圣罗马帝国》年表')
SE = W + ';' + IMLADJOV
for rid, s, e, ti, xe, xz in [
        ('R006182', 843, 876, KING, '843–876, king of the East Franks from the Treaty of Verdun', '843—876年，凡尔登条约起为东法兰克王'),
        ('R006183', 876, 880, KING, '876–880, king in Bavaria (one of Louis the German\'s three heirs)', '876—880年，巴伐利亚王（日耳曼人路易三继承人之一）'),
        ('R006184', 876, 882, KING, '876–882, king in Saxony and Franconia, from 880 also in Bavaria', '876—882年，萨克森与法兰克尼亚王，880年起兼巴伐利亚'),
        ('R006185', 876, 887, KING, '876–887, king in Alemannia, of all East Francia from 882; emperor 881; deposed 887', '876—887年，阿勒曼尼亚王，882年起统领全东法兰克；881年为皇帝；887年被废'),
        ('R006186', 887, 899, KING, '887–899; crowned emperor in Rome (896)', '887—899年；896年于罗马加冕为皇帝'),
        ('R006187', 899, 911, KING, '899–911, the last East Frankish Carolingian', '899—911年，东法兰克末代加洛林君主'),
        ('R006188', 911, 918, KING, '911–918, elected by the princes (Library of Congress country study)', '911—918年，由诸侯选立（美国国会图书馆国别研究）'),
        ('R006189', 919, 936, KING, '919–936 (Library of Congress country study)', '919—936年（美国国会图书馆国别研究）'),
        ('R006190', 936, 962, KING, '936–962 as king; emperor from 2 February 962', '936—962年为王；962年2月2日起为皇帝'),
        ('R007256', 962, 973, EMP, '962–973', '962—973年'),
        ('R007257', 973, 983, EMP, '973–983 (co-emperor from 967)', '973—983年（967年起为共治皇帝）'),
        ('R023931', 983, 996, KING, '983–996 as king (a minor under Theophanu and Adelaide)', '983—996年为王（未成年，由狄奥法诺与阿德莱德摄政）'),
        ('R007258', 996, 1002, EMP, '996–1002', '996—1002年'),
        ('R007259', 1002, 1014, KING, '1002–1014 as king', '1002—1014年为王'), ('R007260', 1014, 1024, EMP, '1014–1024', '1014—1024年'),
        ('R007261', 1024, 1027, KING, '1024–1027 as king', '1024—1027年为王'), ('R007262', 1027, 1039, EMP, '1027–1039', '1027—1039年'),
        ('R007263', 1028, 1046, KING, '1028–1046 as king (co-king from 1028, sole from 1039)', '1028—1046年为王（1028年起共治，1039年起独治）'),
        ('R007264', 1046, 1056, EMP, '1046–1056', '1046—1056年'),
        ('R007265', 1056, 1084, KING, '1056–1084 as king; excommunicated and deposed by Gregory VII (1076, 1080)', '1056—1084年为王；为格列高利七世绝罚并废黜（1076、1080年）'),
        ('R007266', 1084, 1105, EMP, '1084–1105; forced to abdicate by his son (31 December 1105), died 1106 (the legacy row ended in 1106)', '1084—1105年；为其子所迫退位（1105年12月31日），1106年卒（原行止于1106年）'),
        ('R007267', 1099, 1111, KING, '1099–1111 as king (co-king from 1099, sole from 1105)', '1099—1111年为王（1099年起共治，1105年起独治）'),
        ('R007268', 1111, 1125, EMP, '1111–1125', '1111—1125年'),
        ('R007269', 1125, 1133, KING, '1125–1133 as king', '1125—1133年为王'), ('R007270', 1133, 1137, EMP, '1133–1137', '1133—1137年'),
        ('R007271', 1138, 1152, KING, '1138–1152, never crowned emperor', '1138—1152年，未加冕为皇帝'),
        ('R007272', 1152, 1155, KING, '1152–1155 as king', '1152—1155年为王'), ('R007273', 1155, 1190, EMP, '1155–1190', '1155—1190年'),
        ('R007274', 1169, 1191, KING, '1169–1191 as king (elected co-king 1169, sole from 1190; the legacy row began in 1190)', '1169—1191年为王（1169年当选共治，1190年起独治；原行始于1190年）'),
        ('R007275', 1191, 1197, EMP, '1191–1197', '1191—1197年'),
        ('R007276', 1198, 1208, KING, '1198–1208, Staufer king of the double election; murdered', '1198—1208年，双重选举之施陶芬王；遇刺'),
        ('R007277', 1198, 1209, KING, '1198–1209 as king (Welf rival of Philip)', '1198—1209年为王（腓力之韦尔夫对手）'),
        ('R007278', 1209, 1215, EMP, '1209–1215; deposed by the princes after Bouvines, died 1218', '1209—1215年；布汶之战后为诸侯所废，1218年卒'),
        ('R007279', 1212, 1220, KING, '1212–1220 as king (elected 1196, again 1211)', '1212—1220年为王（1196年当选，1211年再选）'),
        ('R007280', 1220, 1250, EMP, '1220–1250; deposed by Innocent IV at Lyon (1245)', '1220—1250年；1245年于里昂为英诺森四世所废'),
        ('R007281', 1247, 1256, KING, '1247–1256, elected against Frederick II and Conrad IV', '1247—1256年，当选以对抗腓特烈二世与康拉德四世'),
        ('R007282', 1237, 1254, KING, '1237–1254 (elected king 1237, sole claimant of the Staufer from 1250; the legacy row began in 1250)', '1237—1254年（1237年当选为王，1250年起为施陶芬家族唯一主张者；原行始于1250年）'),
        ('R007283', 1257, 1272, KING, '1257–1272, elected by four electors', '1257—1272年，由四位选帝侯选出'),
        ('R007284', 1273, 1291, KING, '1273–1291', '1273—1291年'),
        ('R007285', 1292, 1298, KING, '1292–1298; deposed by the electors (June 1298) and killed at Göllheim', '1292—1298年；为选帝侯所废（1298年6月），战死于格尔海姆'),
        ('R007286', 1298, 1308, KING, '1298–1308; murdered', '1298—1308年；遇刺'),
        ('R007287', 1308, 1312, KING, '1308–1312 as king', '1308—1312年为王'), ('R007288', 1312, 1313, EMP, '1312–1313', '1312—1313年'),
        ('R007289', 1314, 1328, KING, '1314–1328 as king (double election with Frederick the Fair)', '1314—1328年为王（与美男子腓特烈之双重选举）'),
        ('R007290', 1328, 1347, EMP, '1328–1347', '1328—1347年'),
        ('R007291', 1346, 1355, KING, '1346–1355 as king (elected against Louis IV)', '1346—1355年为王（当选以对抗路易四世）'), ('R007292', 1355, 1378, EMP, '1355–1378', '1355—1378年'),
        ('R007293', 1376, 1400, KING, '1376–1400 (elected in his father\'s lifetime 1376, sole from 1378; deposed by four electors 1400; the legacy row began in 1378)', '1376—1400年（1376年其父在世时当选，1378年起独治；1400年为四位选帝侯所废；原行始于1378年）'),
        ('R007294', 1400, 1410, KING, '1400–1410', '1400—1410年'),
        ('R007295', 1410, 1411, KING, '1410–1411, elected against Sigismund; died within months', '1410—1411年，当选以对抗西吉斯蒙德；数月后卒'),
        ('R007296', 1411, 1433, KING, '1411–1433 as king (elected 1410 and 1411)', '1411—1433年为王（1410与1411年两度当选）'), ('R007297', 1433, 1437, EMP, '1433–1437', '1433—1437年'),
        ('R007298', 1438, 1439, KING, '1438–1439', '1438—1439年'),
        ('R007299', 1440, 1452, KING, '1440–1452 as king', '1440—1452年为王'), ('R007300', 1452, 1493, EMP, '1452–1493, the last emperor crowned in Rome', '1452—1493年，末位于罗马加冕之皇帝'),
        ('R007301', 1486, 1508, KING, '1486–1508 as king (elected in his father\'s lifetime)', '1486—1508年为王（其父在世时当选）'),
        ('R007302', 1508, 1519, EMP, '1508–1519 (elected emperor, proclaimed at Trent without a papal coronation)', '1508—1519年（于特伦托宣布为当选皇帝，未经教宗加冕）'),
        ('R007303', 1519, 1556, EMP, '1519–1556 (elected 1519, crowned at Bologna 1530; abdicated 1556)', '1519—1556年（1519年当选，1530年于博洛尼亚加冕；1556年退位）'),
        ('R007304', 1531, 1558, KING, '1531–1558 as king of the Romans', '1531—1558年为罗马人的国王'), ('R007305', 1558, 1564, EMP, '1558–1564', '1558—1564年'),
        ('R007306', 1562, 1564, KING, '1562–1564 as king of the Romans', '1562—1564年为罗马人的国王'), ('R007307', 1564, 1576, EMP, '1564–1576', '1564—1576年'),
        ('R007308', 1575, 1576, KING, '1575–1576 as king of the Romans', '1575—1576年为罗马人的国王'), ('R007309', 1576, 1612, EMP, '1576–1612', '1576—1612年'),
        ('R007310', 1612, 1619, EMP, '1612–1619', '1612—1619年'), ('R007311', 1619, 1637, EMP, '1619–1637', '1619—1637年'),
        ('R007312', 1637, 1657, EMP, '1637–1657 (king of the Romans from 1636)', '1637—1657年（1636年起为罗马人的国王）'), ('R007313', 1658, 1705, EMP, '1658–1705', '1658—1705年'),
        ('R007314', 1705, 1711, EMP, '1705–1711', '1705—1711年'), ('R007315', 1711, 1740, EMP, '1711–1740', '1711—1740年'),
        ('R007316', 1742, 1745, EMP, '1742–1745, the Wittelsbach emperor of the War of the Austrian Succession', '1742—1745年，奥地利王位继承战争中之维特尔斯巴赫皇帝'),
        ('R007317', 1745, 1765, EMP, '1745–1765', '1745—1765年'), ('R007318', 1765, 1790, EMP, '1765–1790 (king of the Romans from 1764)', '1765—1790年（1764年起为罗马人的国王）'),
        ('R007319', 1790, 1792, EMP, '1790–1792', '1790—1792年'), ('R007320', 1792, 1806, EMP, '1792–1806; laid down the crown and dissolved the Empire (6 August 1806)', '1792—1806年；放弃皇冠并解散帝国（1806年8月6日）')]:
    src_ = SE + (';' + LOC_DE if rid in ('R006188', 'R006189') else '')
    R(HRE, rid, None, None, s, e, ti, x_en=xe, x_zh=xz, src=src_, lst=LE)
for en, zh, s, e, xe, xz in [
        ('Arnulf of Bavaria', '巴伐利亚的阿努尔夫', 919, 921, 'duke of Bavaria, proclaimed king by the Bavarians (919) until he submitted to Henry I (921)', '巴伐利亚公，919年为巴伐利亚人拥立为王，921年归顺亨利一世'),
        ('Rudolf of Rheinfelden', '莱茵费尔登的鲁道夫', 1077, 1080, 'anti-king elected at Forchheim (1077), killed at the Elster (1080)', '于福希海姆当选之对立国王（1077年），战死于埃尔斯特河（1080年）'),
        ('Hermann of Salm', '萨尔姆的赫尔曼', 1081, 1088, 'anti-king of the Saxon and papal party', '萨克森与教宗一派之对立国王'),
        ('Henry Raspe', '亨利·拉斯佩', 1246, 1247, 'landgrave of Thuringia, anti-king elected against Frederick II and Conrad IV', '图林根边地伯爵，当选以对抗腓特烈二世与康拉德四世之对立国王'),
        ('Alfonso X of Castile', '卡斯蒂利亚的阿方索十世', 1257, 1273, 'elected by three electors in the double election of 1257; never came to Germany', '1257年双重选举中由三位选帝侯选出；从未至德意志'),
        ('Frederick the Fair', '美男子腓特烈', 1314, 1330, 'Habsburg king of the double election of 1314, captured at Mühldorf (1322), co-king with Louis IV from 1325', '1314年双重选举之哈布斯堡王，米尔多夫被俘（1322年），1325年起与路易四世共治'),
        ('Günther of Schwarzburg', '施瓦茨堡的金特', 1349, 1349, 'elected by the Wittelsbach party against Charles IV (January–May 1349)', '维特尔斯巴赫一派选立以对抗查理四世（1349年1—5月）')]:
    R(HRE, '', en, zh, s, e, KING, RIV, x_en=xe, x_zh=xz, src=W, lst=LE)

# --- Kingdom of Bohemia (enwiki "List of Bohemian monarchs" and "List of heads of the Czech state"; Fraus)
LB = ('enwiki "List of Bohemian monarchs"; Fraus, "Panovníci českých zemí"', '英文维基“波希米亚君主列表”；Fraus《捷克诸邦君主》')
SB = W + ';' + FRAUS
for rid, s, e, ti, ro, sp, ep, cert, xe, xz in [
        ('R006488', 870, 883, DUKE, MON, C, C, 'probable', 'c. 870–c. 883; first historical Přemyslid (Fraus: c. 870–888); expelled in the pagan rising', '约870—约883年；首位可考之普热米斯尔家族成员（Fraus：约870—888年）；于多神教起事中被逐'),
        ('R006489', 883, 885, DUKE, MON, C, C, 'disputed', 'c. 883–c. 885, set up by the pagan opposition (Christian legend)', '约883—约885年，多神教反对派所立（基督教传说）'),
        ('R006490', 885, 889, DUKE, MON, C, C, 'probable', 'c. 885–888/889, restored', '约885—888/889年，复位'),
        ('R006491', 894, 915, DUKE, MON, EX, EX, 'probable', '894–915; did homage to Arnulf at Regensburg (895)', '894—915年；于雷根斯堡向阿努尔夫效忠（895年）'),
        ('R006492', 915, 921, DUKE, MON, EX, EX, 'probable', '915–921', '915—921年'),
        ('R006493', 921, 935, DUKE, MON, EX, EX, 'probable', '921/925–935 (Fraus 922(5)–929(35)); murdered by his brother', '921/925—935年（Fraus：922(5)—929(35)年）；为其弟所杀'),
        ('R006494', 935, 972, DUKE, MON, EX, EX, 'probable', '935–972 (Fraus 929(35)–972)', '935—972年（Fraus：929(35)—972年）'),
        ('R006495', 972, 999, DUKE, MON, EX, EX, 'probable', '972–999', '972—999年'),
        ('R006496', 999, 1002, DUKE, MON, EX, EX, 'probable', '999–1002, expelled by the nobles', '999—1002年，为贵族所逐'),
        ('R006497', 1002, 1003, DUKE, MON, EX, EX, 'probable', '1002–January 1003; invested by Henry II', '1002—1003年1月；受亨利二世册封'),
        ('R006498', 1003, 1003, DUKE, MON, EX, EX, 'probable', 'February–March 1003, restored by Bolesław I of Poland, who then had him blinded', '1003年2—3月，为波兰之博列斯瓦夫一世扶立复位，旋遭其刺瞎'),
        ('R006499', 1004, 1012, DUKE, MON, EX, EX, 'probable', '1004–1012, restored by Henry II\'s campaign (September 1004)', '1004—1012年，亨利二世出兵后复位（1004年9月）'),
        ('R006500', 1012, 1034, DUKE, MON, EX, EX, 'probable', '1012–1033 and again 1034 (Fraus)', '1012—1033年及1034年再立（Fraus）'),
        ('R006501', 1033, 1034, DUKE, MON, EX, EX, 'probable', '1033–1034 (Fraus; the legacy row read 1034–1035)', '1033—1034年（Fraus；原行为1034—1035年）'),
        ('R006502', 1034, 1055, DUKE, MON, EX, EX, 'probable', '1034/1035–1055; laid down the seniority rule', '1034/1035—1055年；定长者继承法'),
        ('R006503', 1055, 1061, DUKE, MON, EX, EX, 'probable', '1055–1061', '1055—1061年'),
        ('R006504', 1061, 1085, DUKE, MON, EX, EX, 'probable', '1061–1085 as duke', '1061—1085年为公'),
        ('R006505', 1085, 1092, KING, MON, EX, EX, 'probable', '1085–1092, king for life by Henry IV\'s grant (crowned 15 June 1085)', '1085—1092年，依亨利四世之授予为终身国王（1085年6月15日加冕）'),
        ('R006506', 1092, 1092, DUKE, MON, EX, EX, 'probable', '1092 (eight months)', '1092年（八个月）'),
        ('R006507', 1092, 1100, DUKE, MON, EX, EX, 'probable', '1092–1100', '1092—1100年'),
        ('R006508', 1100, 1107, DUKE, MON, EX, EX, 'probable', '1100/1101–1107', '1100/1101—1107年'),
        ('R006509', 1107, 1109, DUKE, MON, EX, EX, 'probable', '1107–1109', '1107—1109年'),
        ('R006510', 1109, 1117, DUKE, MON, EX, EX, 'probable', '1109–1117', '1109—1117年'),
        ('R006511', 1117, 1120, DUKE, MON, EX, EX, 'probable', '1117–1120, restored', '1117—1120年，复位'),
        ('R006512', 1120, 1125, DUKE, MON, EX, EX, 'probable', '1120–1125, restored', '1120—1125年，复位'),
        ('R006513', 1125, 1140, DUKE, MON, EX, EX, 'probable', '1125–1140; defeated Lothair III at Chlumec (1126)', '1125—1140年；于赫卢梅茨败洛泰尔三世（1126年）'),
        ('R006514', 1140, 1158, DUKE, MON, EX, EX, 'probable', '1140–1158 as duke', '1140—1158年为公'),
        ('R006515', 1158, 1172, KING, MON, EX, EX, 'probable', '1158–1172, king by Frederick I\'s grant; abdicated', '1158—1172年，依腓特烈一世之授予为王；退位'),
        ('R006516', 1172, 1173, DUKE, MON, EX, EX, 'probable', '1172–1173', '1172—1173年'),
        ('R006517', 1173, 1178, DUKE, MON, EX, EX, 'probable', '1173–1178', '1173—1178年'),
        ('R006518', 1178, 1189, DUKE, MON, EX, EX, 'probable', '1178–1189, restored', '1178—1189年，复位'),
        ('R006519', 1189, 1191, DUKE, MON, EX, EX, 'probable', '1189–1191', '1189—1191年'),
        ('R006520', 1191, 1192, DUKE, MON, EX, EX, 'probable', '1191–1192', '1191—1192年'),
        ('R006521', 1192, 1193, DUKE, MON, EX, EX, 'probable', '1192–1193', '1192—1193年'),
        ('R006522', 1193, 1197, DUKE, MON, EX, EX, 'probable', '1193–1197, bishop of Prague and duke', '1193—1197年，布拉格主教兼公'),
        ('R006523', 1197, 1197, DUKE, MON, EX, EX, 'probable', '1197, abdicated in favour of his brother', '1197年，让位于其兄'),
        ('R006524', 1197, 1198, DUKE, MON, EX, EX, 'probable', '1197–1198 as duke', '1197—1198年为公'),
        ('R009227', 1198, 1230, KING, MON, EX, EX, 'probable', '1198–1230, hereditary king (Golden Bull of Sicily, 1212)', '1198—1230年，世袭国王（西西里金玺诏书，1212年）'),
        ('R009228', 1230, 1253, KING, MON, EX, EX, 'probable', '1230–1253', '1230—1253年'),
        ('R009229', 1253, 1278, KING, MON, EX, EX, 'probable', '1253–1278, killed at the Marchfeld', '1253—1278年，战死于马希菲尔德'),
        ('R009230', 1278, 1305, KING, MON, EX, EX, 'probable', '1278–1305 (Fraus counts from 1283, the end of Otto of Brandenburg\'s regency); king of Poland from 1300', '1278—1305年（Fraus自1283年勃兰登堡的奥托摄政结束起算）；1300年起兼波兰王'),
        ('R009231', 1305, 1306, KING, MON, EX, EX, 'probable', '1305–1306, murdered at Olomouc; the last Přemyslid', '1305—1306年，于奥洛穆茨遇刺；末代普热米斯尔'),
        ('R009232', 1306, 1307, KING, MON, EX, EX, 'probable', '1306–1307', '1306—1307年'),
        ('R009233', 1307, 1310, KING, MON, EX, EX, 'probable', '1307–1310 (also briefly 1306); deposed', '1307—1310年（1306年亦曾短暂在位）；被废'),
        ('R009234', 1310, 1346, KING, MON, EX, EX, 'probable', '1310–1346, killed at Crécy', '1310—1346年，战死于克雷西'),
        ('R009235', 1346, 1378, KING, MON, EX, EX, 'probable', '1346–1378', '1346—1378年'),
        ('R009236', 1378, 1419, KING, MON, EX, EX, 'probable', '1378–1419', '1378—1419年'),
        ('R009237', 1419, 1437, KING, MON, EX, EX, 'probable', '1419–1437; crowned 1420 but deposed by the diet of Čáslav (1421) and recognised only in 1436 (Fraus: (1419) 1436–1437)', '1419—1437年；1420年加冕，然1421年为恰斯拉夫议会所废，1436年始获承认（Fraus：(1419) 1436—1437年）'),
        ('R009238', 1437, 1439, KING, MON, EX, EX, 'probable', '1437–1439', '1437—1439年'),
        ('R009239', 1453, 1457, KING, MON, EX, EX, 'probable', '1453–1457 (king from his birth, 1440; crowned 1453)', '1453—1457年（1440年出生即为王；1453年加冕）'),
        ('R009240', 1458, 1471, KING, MON, EX, EX, 'probable', '1458–1471, elected by the estates', '1458—1471年，由诸等级选立'),
        ('R009241', 1471, 1516, KING, MON, EX, EX, 'probable', '1471–1516; king of Hungary from 1490', '1471—1516年；1490年起兼匈牙利王'),
        ('R009242', 1516, 1526, KING, MON, EX, EX, 'probable', '1516–1526, killed at Mohács', '1516—1526年，战死于莫哈奇'),
        ('R009243', 1526, 1564, KING, MON, EX, EX, 'probable', '1526–1564, elected by the estates', '1526—1564年，由诸等级选立'),
        ('R009245', 1576, 1611, KING, MON, EX, EX, 'probable', '1576–1611; forced to cede Bohemia to his brother Matthias (the legacy row ended in 1612)', '1576—1611年；被迫将波希米亚让与其弟马提亚斯（原行止于1612年）'),
        ('R009246', 1611, 1619, KING, MON, EX, EX, 'probable', '1611–1619 (the legacy row began in 1612)', '1611—1619年（原行始于1612年）'),
        ('R009247', 1619, 1637, KING, MON, EX, EX, 'probable', 'Elected king-designate 1617; king 1619, deposed by the estates (1619), restored after White Mountain (1620)', '1617年当选为储君；1619年为王，同年为诸等级所废，白山战役后复位（1620年）'),
        ('R009248', 1619, 1620, KING, RIV, EX, EX, 'probable', 'Frederick V of the Palatinate, elected by the Bohemian Confederation, the "Winter King"', '普法尔茨的腓特烈五世，为波希米亚邦联所选立，“冬王”'),
        ('R023980', 1637, 1657, KING, MON, EX, EX, 'probable', '1637–1657 (crowned co-king 1627)', '1637—1657年（1627年加冕为共治国王）'),
        ('R023981', 1657, 1705, KING, MON, EX, EX, 'probable', '1657–1705', '1657—1705年'),
        ('R023982', 1705, 1711, KING, MON, EX, EX, 'probable', '1705–1711', '1705—1711年'),
        ('R023984', 1740, 1749, QUEEN, MON, EX, EX, 'probable', '1740–1780; row cut at the end of the kingdom\'s own chancellery (1749)', '1740—1780年；本行止于王国宫廷总理府撤销（1749年）'),
        ('R023985', 1741, 1743, KING, RIV, EX, EX, 'probable', 'Charles Albert of Bavaria, crowned king of Bohemia at Prague (1741), later Emperor Charles VII', '巴伐利亚的查理·阿尔布雷希特，1741年于布拉格加冕为波希米亚王，后为皇帝查理七世')]:
    R(BOH, rid, None, None, s, e, ti, ro, sp=sp, ep=ep, cert=cert, x_en=xe, x_zh=xz, src=SB, lst=LB)
R(BOH, 'R009244', 'Maximilian II', '马克西米利安二世', 1564, 1576, KING, x_en='1564–1576 (Fraus: Maxmilián II.; the legacy row named him Maximilian I)', x_zh='1564—1576年（Fraus：马克西米利安二世；原行称马克西米利安一世）', src=SB, lst=LB)
R(BOH, 'R023983', 'Charles II', '查理二世', 1711, 1740, KING, alt_en='Charles VI', alt_zh='查理六世', x_en='1711–1740; as emperor Charles VI', x_zh='1711—1740年；为皇帝查理六世', src=SB, lst=LB)
for en, zh, s, e, ti, ro, sp, ep, xe, xz in [
        ('Bolesław the Brave', '勇敢者博列斯瓦夫', 1003, 1004, DUKE, MON, EX, EX, 'duke of Poland, held Prague as duke of Bohemia (March 1003 – September 1004) until Henry II drove him out (Fraus)', '波兰公，以波希米亚公身份据有布拉格（1003年3月—1004年9月），至亨利二世逐之（Fraus）'),
        ('Otto the Tall', '高个子奥托', 1278, 1283, REGT, REG, EX, EX, 'Otto V, margrave of Brandenburg, regent for the young Wenceslaus II, whom he held captive (1278–1283)', '勃兰登堡边地伯爵奥托五世，为年幼之瓦茨拉夫二世摄政并将其囚禁（1278—1283年）'),
        ('Sigismund Korybut', '西吉斯蒙德·科里布特', 1422, 1427, REGT, RIV, EX, EX, 'Lithuanian prince called by the Hussites as regent for Vytautas (1422) and again by the Hussite estates (1424–1427)', '胡斯派延请之立陶宛王子，先为维陶塔斯之摄政（1422年），后为胡斯派等级再立（1424—1427年）'),
        ('George of Poděbrady', '波杰布拉德的乔治', 1452, 1458, REGT, REG, EX, EX, 'administrator of the land for Ladislaus the Posthumous (1452–1458), elected king in 1458', '为遗腹子拉迪斯劳斯任邦国总管（1452—1458年），1458年当选为王'),
        ('Matthias Corvinus', '马加什·科尔温', 1469, 1490, KING, RIV, EX, EX, 'king of Hungary, elected king of Bohemia by the Catholic lords at Olomouc (1469); held Moravia, Silesia and Lusatia by the peace of Olomouc (1479)', '匈牙利王，1469年于奥洛穆茨为天主教贵族选为波希米亚王；依奥洛穆茨和约（1479年）据摩拉维亚、西里西亚与卢萨蒂亚')]:
    R(BOH, '', en, zh, s, e, ti, ro, sp=sp, ep=ep, x_en=xe, x_zh=xz, src=SB if en in ('Bolesław the Brave', 'Matthias Corvinus') else W, lst=LB)

# --- adds
LN = ('enwiki "Noricum", "Voccio"; Austria-Forum AEIOU, "Regnum Noricum"', '英文维基“诺里库姆”“沃基奥”；奥地利论坛AEIOU“诺里库姆王国”')
R(NOR, '', 'Cincibilus', '辛奇比卢斯', -170, -170, KING, sp=FL, ep=FL, x_en='fl. 170 BC: his envoys and his brother before the Roman senate (Livy 43.5)', x_zh='在位可考前170年：其使节与其弟至罗马元老院（李维43.5）', src=W + ';' + AEIOU_NOR + ';' + SASEL_KOS, lst=LN)
R(NOR, '', 'Voccio', '沃基奥', -60, -49, KING, sp=FL, ep=FL, cert='disputed', x_en='fl. c. 60–49 BC: his sister married Ariovistus (Caesar, BG 1.53); the king who sent 300 horsemen to Caesar (49 BC) may be he (Alföldy)', x_zh='在位可考约前60—前49年：其妹嫁阿里奥维斯图斯（凯撒《高卢战记》1.53）；前49年遣300骑兵助凯撒之王或即其人（阿尔弗尔迪）', src=W + ';' + AEIOU_NOR, lst=LN)
LM = ('enwiki "Maroboduus", "Catualda"; Allgemeine Deutsche Biographie, "Marbod"', '英文维基“马罗博杜斯”“卡图阿尔达”；《德意志人物通志》“马罗博杜斯”')
R(MAR, '', 'Maroboduus', '马罗博杜斯', -9, 18, KING, sp=C, x_en='c. 9 BC – AD 18/19; deposed by Catualda, died at Ravenna (37)', x_zh='约前9年—18/19年；为卡图阿尔达所废，卒于拉文纳（37年）', src=W + ';' + ADB_MARBOD, lst=LM)
R(MAR, '', 'Catualda', '卡图阿尔达', 18, 19, KING, x_en='18/19–19, a Marcomannic exile backed by Drusus; driven out by Vibilius of the Hermunduri', x_zh='18/19—19年，获德鲁苏斯支持之马科曼尼流亡者；为赫尔蒙杜里人维比利乌斯所逐', lst=LM)
LR = ('enwiki "Rugiland" and the king articles; Pauly RE, "Feletheus"', '英文维基“鲁吉兰”及诸王条目；《保利古典学百科全书》“费莱特乌斯”')
R(RUG, '', 'Flaccitheus', '弗拉基特乌斯', 467, 475, KING, sp=C, ep=C, x_en='by 467 – c. 475 (Eugippius)', x_zh='467年前—约475年（欧吉皮乌斯）', lst=LR)
R(RUG, '', 'Feletheus', '费莱特乌斯', 475, 487, KING, sp=C, alt_en='Feva', alt_zh='费瓦', x_en='c. 475–487; captured by Odoacer and executed at Ravenna', x_zh='约475—487年；为奥多亚克所俘，于拉文纳处死', src=W + ';' + RE_FEL, lst=LR)
R(RUG, '', 'Frederick', '弗里德里克', 487, 488, KING, x_en='487–488, Feletheus\' son; driven out by Odoacer\'s brother Onoulphus, joined Theoderic', x_zh='487—488年，费莱特乌斯之子；为奥多亚克之弟奥努尔夫所逐，投奔狄奥多里克', lst=LR)
LT = ('enwiki "Thuringi", "Bisinus", "Hermanafrid", "Baderic"; Deutsche Biographie, "Irmfrid"', '英文维基“图林根人”“比西努斯”“赫尔曼弗里德”“巴德里克”；德意志人物志“赫尔曼弗里德”')
R(THU, '', 'Bisinus', '比西努斯', 480, 505, KING, sp=FL, ep=C, cert='disputed', x_en='fl. late 5th century, the first attested Thuringian king (Gregory of Tours; Venantius Fortunatus); died before c. 507', x_zh='在位可考5世纪末，首位可考之图林根王（图尔的格雷戈里；维南提乌斯·福图纳图斯）；约507年前卒', lst=LT)
R(THU, '', 'Baderic', '巴德里克', 505, 529, KING, sp=C, x_en='c. 505–529, co-king with his brothers; killed by Hermanfrid with Theuderic I\'s help', x_zh='约505—529年，与其兄弟共治；为赫尔曼弗里德借提乌德里克一世之助所杀', lst=LT)
R(THU, '', 'Berthar', '贝尔塔尔', 505, 529, KING, sp=C, ep=C, alt_en='Bertachar', alt_zh='贝尔塔哈尔', x_en='c. 505–c. 529, co-king; killed by Hermanfrid; father of Saint Radegund', x_zh='约505—约529年，共治之王；为赫尔曼弗里德所杀；圣拉德贡德之父', lst=LT)
R(THU, '', 'Hermanfrid', '赫尔曼弗里德', 507, 531, KING, sp=C, x_en='by 507–531, king in Theoderic\'s letter (Variae 4.1); sole king from 529; defeated on the Unstrut, killed at Zülpich (c. 534)', x_zh='507年前—531年，狄奥多里克信中称王（《杂录》4.1）；529年起独治；败于翁斯特鲁特河，于聚尔皮希被杀（约534年）', src=W + ';' + DB_IRMFRID, lst=LT)
R(BAV, '', 'Tassilo III', '塔西洛三世', 763, 787, DUKE, x_en='duke 748–788; independent from his desertion (763) to his submission on the Lechfeld (3 October 787)', x_zh='748—788年为公；自763年离军至787年10月3日于莱希菲尔德归顺为独立统治', src=W + ';' + NDB_TASSILO,
  lst=('enwiki "Tassilo III of Bavaria"; Neue Deutsche Biographie, "Tassilo III."', '英文维基“巴伐利亚的塔西洛三世”；《新德意志人物志》“塔西洛三世”'))
LO = ('enwiki "Obotrites" (list of Obotrite leaders) and the prince articles; Slavs and Germans on the Frontier (annal extracts)', '英文维基“奥博德里特人”（诸侯列表）及诸侯条目；《边疆上的斯拉夫人与日耳曼人》（编年史摘录）')
SO = W + ';' + ELBE
for en, zh, s, e, sp, ep, cert, xe, xz in [
        ('Witzan', '维灿', 789, 795, FL, EX, 'probable', 'fl. 782–795, "king of the Abodrites"; slain by the Saxons at the Elbe (795)', '在位可考782—795年，“阿博德里特人之王”；795年于易北河为萨克森人所杀'),
        ('Thrasco', '特拉斯科', 795, 809, EX, EX, 'probable', '795–809, "duke of the Abodrites"; Bornhöved (798); killed by Godfred\'s men', '795—809年，“阿博德里特人之公”；博恩赫弗德之战（798年）；为戈德弗雷德之人所杀'),
        ('Slavomir', '斯拉沃米尔', 810, 819, EX, EX, 'probable', '810–819; rose against the Franks (817), deposed by a Frankish army (819)', '810—819年；起兵反法兰克人（817年），为法兰克军所废（819年）'),
        ('Ceadrag', '切阿德拉格', 819, 826, EX, FL, 'probable', '819–after 826, Thrasco\'s son, given the kingdom by the Franks', '819—826年后，特拉斯科之子，由法兰克人授予王国'),
        ('Gostomysl', '戈斯托米斯尔', 844, 844, FL, EX, 'disputed', 'fl. 844, king killed when Louis the German crushed the Obotrites (Annals of Fulda)', '在位可考844年，日耳曼人路易击溃奥博德里特人时被杀之王（《富尔达编年史》）')]:
    R(OB1, '', en, zh, s, e, PRINCE, sp=sp, ep=ep, cert=cert, x_en=xe, x_zh=xz, src=SO, lst=LO)
LV = ('enwiki "Veleti", "Dragovit", "Liub", "Milegast", "Cealadragus"', '英文维基“韦莱蒂人”“德拉戈维特”“柳布”“米莱加斯特”“切拉德拉格”')
for en, zh, s, e, sp, ep, cert, xe, xz in [
        ('Dragowit', '德拉戈维特', 789, 810, FL, C, 'disputed', 'fl. 789, "rex Wiltzorum", submitted to Charlemagne; died c. 810 (enwiki)', '在位可考789年，“维尔齐人之王”，归顺查理曼；约810年卒（英文维基）'),
        ('Liub', '柳布', 810, 823, C, EX, 'disputed', 'c. 810–823, fell fighting the Obotrites', '约810—823年，与奥博德里特人交战阵亡'),
        ('Milegast', '米莱加斯特', 823, 823, EX, EX, 'probable', '823, deposed by the people for breaking custom', '823年，因违背习俗为人民所废'),
        ('Celadrag', '切拉德拉格', 823, 823, EX, FL, 'probable', 'from 823, confirmed by Louis the Pious at Frankfurt; end unknown', '823年起，虔诚者路易于法兰克福确认；终年不详')]:
    R(VEL, '', en, zh, s, e, KING, sp=sp, ep=ep, cert=cert, x_en=xe, x_zh=xz, src=W + (';' + ELBE if en == 'Dragowit' else ''), lst=LV)
LO2 = ('enwiki "Obotrites" (list of Obotrite leaders), "Nakonids" and the prince articles', '英文维基“奥博德里特人”（诸侯列表）、“纳科家族”及诸侯条目')
for en, zh, s, e, sp, ep, ro, cert, xe, xz in [
        ('Nako', '纳科', 954, 966, C, C, MON, 'probable', 'c. 954–c. 966; defeated on the Raxa (955) and baptised', '约954—约966年；败于拉克萨河（955年）并受洗'),
        ('Mstivoj', '姆斯季沃伊', 966, 995, C, C, MON, 'probable', 'c. 966–c. 995, Nako\'s son; led the Obotrites in the rising of 983', '约966—约995年，纳科之子；983年起义中率奥博德里特人'),
        ('Mstidrag', '姆斯季德拉格', 966, 995, C, C, MON, 'disputed', 'c. 966–c. 995, co-ruler with his brother Mstivoj', '约966—约995年，与其兄姆斯季沃伊共治'),
        ('Mstislav', '姆斯季斯拉夫', 995, 1018, C, EX, MON, 'probable', 'c. 995–1018, expelled in a pagan rising', '约995—1018年，于多神教起事中被逐'),
        ('Udo', '乌多', 1018, 1028, EX, EX, MON, 'disputed', '1018–1028, also called Pribignev; murdered', '1018—1028年，亦称普里比格涅夫；遇刺'),
        ('Ratibor', '拉蒂博尔', 1028, 1043, EX, EX, MON, 'probable', '1028–1043, killed fighting the Danes at Lyrskov Heath', '1028—1043年，于吕尔斯科夫荒原与丹麦人交战阵亡'),
        ('Gottschalk', '戈特沙尔克', 1043, 1066, EX, EX, MON, 'probable', '1043–1066, Udo\'s son; killed in the pagan rising at Lenzen', '1043—1066年，乌多之子；于伦岑之多神教起事中被杀'),
        ('Budivoj', '布迪沃伊', 1066, 1069, EX, EX, RIV, 'disputed', '1066–1069, Gottschalk\'s son, claimant against Kruto; killed at Plön', '1066—1069年，戈特沙尔克之子，与克鲁托争位；于普伦被杀'),
        ('Kruto', '克鲁托', 1066, 1093, EX, EX, MON, 'probable', '1066–1093, pagan prince from Wagria or Rügen; killed by Henry', '1066—1093年，出身瓦格里亚或吕根之多神教诸侯；为亨利所杀'),
        ('Henry', '亨利', 1093, 1127, EX, EX, MON, 'probable', '1093–1127, Gottschalk\'s son, "king of the Slavs" at Liubice (Helmold)', '1093—1127年，戈特沙尔克之子，利乌比采之“斯拉夫人之王”（赫尔莫尔德）'),
        ('Sviatopolk', '斯维亚托波尔克', 1127, 1129, EX, EX, MON, 'probable', '1127–1129, Henry\'s son, at first with his brother Canute; murdered', '1127—1129年，亨利之子，初与其弟克努特共治；遇刺'),
        ('Canute', '克努特', 1127, 1128, EX, EX, MON, 'disputed', '1127–1128, Henry\'s son, co-ruler with Sviatopolk; killed at Plön', '1127—1128年，亨利之子，与斯维亚托波尔克共治；于普伦被杀'),
        ('Canute Lavard', '克努特·拉瓦尔德', 1129, 1131, EX, EX, MON, 'probable', '1129–1131, Danish prince descended from Mstivoj, granted the Obotrite lordship by Lothair III (title knes); murdered', '1129—1131年，姆斯季沃伊之后裔丹麦王子，洛泰尔三世授予奥博德里特领地（称克涅兹）；遇刺'),
        ('Niklot', '尼克洛特', 1131, 1160, EX, EX, MON, 'probable', '1131–1160, prince of the Obotrites, Kessinians and Circipanians; killed fighting Henry the Lion', '1131—1160年，奥博德里特、凯西尼与齐尔奇帕尼之诸侯；与狮子亨利交战阵亡')]:
    R(OB2, '', en, zh, s, e, PRINCE, ro, sp=sp, ep=ep, cert=cert, x_en=xe, x_zh=xz, lst=LO2)

LEFT = LEG_RIDS - USED - DROP
assert not LEFT, sorted(LEFT)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T = 'false', 'true'
def att(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end']) if s['end'] else None) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo = max(a, s) if s is not None else a
        hi = (min(b, e) if e is not None else b) if b is not None else e
        if hi is None or lo <= hi:
            att(pid, attr, val, role, lo, '' if hi is None else hi, primary if first else F, nen, nzh, cert, src)
            first = False
N_ = None
PAG, SLAV, CATH, ARIAN, PROT, TENG, CELT, HUSS = ('rel.germanic_paganism', 'rel.slavic_paganism', 'rel.catholicism', 'rel.arianism', 'rel.protestantism', 'rel.tengrism',
                                                 'rel.celtic_polytheism', 'rel.hussitism')
# Hunnic Empire
A(HUN, 'government_type', 'gov.confed.tribal', '', N_, N_, T, 'A tribal confederation under one or two supreme kings ruling subject peoples (Goths, Gepids, Alans) through their own kings', '一至二位最高之王统辖诸属民（哥特人、格皮德人、阿兰人）之部落联盟，属民由其本族之王治理')
A(HUN, 'religion', TENG, 'official', N_, N_, T, 'Steppe religion of the Huns (shamans and diviners in Priscus); many subjects were Arian Christians', '匈人之草原宗教（普里斯库斯所记之萨满与占卜者）；诸属民多为阿利乌斯派基督徒', cert='disputed')
A(HUN, 'language', 'lang.hunnic', 'official', N_, N_, T, 'Hunnic (unclassified); Gothic and Latin were used at Attila\'s court (Priscus)', '匈人语（未分类）；阿提拉宫廷亦用哥特语与拉丁语（普里斯库斯）')
A(HUN, 'language', 'lang.gothic', 'official', N_, N_, F, 'Gothic, a lingua franca of the Hunnic realm (Priscus)', '哥特语，匈人国家之通用语（普里斯库斯）', cert='disputed')
A(HUN, 'ethnic_group', 'eth.hun', 'ruling', N_, N_, T, 'The Hunnic royal house and nobility', '匈人王族与贵族')
A(HUN, 'capital', 'place.attilas_court', 'seat', 434, 453, T, 'Attila\'s wooden palace on the Pannonian plain beyond the Danube, visited by Priscus (449); its site east of the Tisza is not known', '阿提拉于多瑙河以外潘诺尼亚平原之木制宫殿，普里斯库斯曾访（449年）；其位于蒂萨河以东之确址不详')
# Avar Khaganate
A(AVR, 'government_type', 'gov.confed.tribal', '', N_, N_, T, 'A khaganate: the khagan with the tudun, jugurrus and other dignitaries over Avar, Bulgar, Gepid and Slav groups', '可汗国：可汗与吐屯、尤古鲁斯等显贵统辖阿瓦尔、保加尔、格皮德与斯拉夫诸部')
A(AVR, 'religion', TENG, 'official', N_, N_, T, 'Steppe religion of the Avars until the Frankish conquest (the tudun\'s baptism, 796)', '阿瓦尔人之草原宗教，至法兰克征服（吐屯受洗，796年）')
A(AVR, 'language', 'lang.old_turkic', 'official', N_, N_, T, 'The Avar ruling language is unattested (Turkic or Mongolic titles: khagan, tudun); Slavic was widely spoken in the basin', '阿瓦尔统治语言无存（突厥或蒙古系称号：可汗、吐屯）；盆地内广泛使用斯拉夫语', cert='disputed')
A(AVR, 'ethnic_group', 'eth.pannovian_avar', 'ruling', N_, N_, T, 'Avars, with Kutrigur Bulgars, Gepids and Slavs among their subjects', '阿瓦尔人，属民中有库特里古尔保加尔人、格皮德人与斯拉夫人')
A(AVR, 'capital', 'place.pannonian_basin', 'seat', N_, N_, T, 'The khagan\'s Ring (hringum) between the Danube and the Tisza; its site is not identified', '多瑙河与蒂萨河之间可汗之“圆环”；其址未明')
# Samo
A(SAMO, 'government_type', 'gov.confed.tribal', '', N_, N_, T, 'A union of Slav tribes under an elected king (Fredegar)', '推选之王统领之斯拉夫部落联盟（弗雷德加）')
A(SAMO, 'religion', SLAV, 'official', N_, N_, T, 'Slavic paganism; Samo himself was a Frank, his Christianity uncertain', '斯拉夫多神教；萨莫本人为法兰克人，是否基督徒不明')
A(SAMO, 'language', 'lang.slavic', 'official', N_, N_, T, 'Early Slavic', '早期斯拉夫语')
A(SAMO, 'ethnic_group', 'eth.west_slav', 'ruling', N_, N_, T, 'Wends (Slavs), with a Frankish king', '文德人（斯拉夫人），国王为法兰克人')
d.delete_term('places', 'place.dowina', reason='Samo\'s capital is not recorded (Fredegar names only the fort Wogastisburg); the symbolic "Dowina" (Devín) row was removed', source=W)
# Carantania
A(CAR, 'government_type', 'gov.mon', '', N_, N_, T, 'A prince (knez) installed at the Prince\'s Stone in Karnburg, a rite recorded later', '于卡恩堡王公石上就位之公（克涅兹），其仪式见于后世记载')
A(CAR, 'religion', SLAV, 'official', N_, N_, T, 'Slavic paganism; Christianisation began after the submission to Bavaria', '斯拉夫多神教；归附巴伐利亚后始基督教化')
A(CAR, 'language', 'lang.slavic', 'official', N_, N_, T, 'Alpine Slavic, ancestral to Slovene', '阿尔卑斯斯拉夫语，斯洛文尼亚语之祖语')
A(CAR, 'ethnic_group', 'eth.slovene', 'ruling', N_, N_, T, 'The Carantanians, Alpine Slavs and ancestors of the Slovenes (the legacy row read West Slavs)', '卡兰塔尼亚人，阿尔卑斯斯拉夫人，斯洛文尼亚人之祖先（原行为西斯拉夫人）')
A(CAR, 'capital', 'place.karnburg', 'seat', N_, N_, T, 'Karnburg (Krnski grad) on the Zollfeld', '措尔费尔德之卡恩堡（克尔恩斯基格拉德）')
# Great Moravia
A(GMO, 'government_type', 'gov.mon', '', N_, N_, T, 'Princes of the Mojmírid house; Svatopluk I styled king', '莫伊米尔家族之公；斯瓦托普卢克一世称王')
A(GMO, 'religion', CATH, 'official', N_, N_, T, 'Christianity from Mojmír I\'s baptism (831), with the Slavonic liturgy of Cyril and Methodius (863–885) under Rome', '自莫伊米尔一世受洗（831年）起为基督教，西里尔与美多德之斯拉夫礼仪（863—885年）归罗马管辖')
A(GMO, 'language', 'lang.church_slavonic', 'liturgical', 863, 885, F, 'Old Church Slavonic in Glagolitic, the language of Methodius\' church', '格拉哥里字母书写之古教会斯拉夫语，美多德教会之语言')
A(GMO, 'language', 'lang.slavic', 'official', N_, N_, T, 'Early West Slavic of the Moravians', '摩拉维亚人之早期西斯拉夫语')
A(GMO, 'language', 'lang.latin', 'official', N_, N_, F, 'Latin of the Frankish clergy and the papal letters', '法兰克教士与教宗书信之拉丁语')
A(GMO, 'ethnic_group', 'eth.west_slav', 'ruling', N_, N_, T, 'Moravians', '摩拉维亚人')
A(GMO, 'capital', 'place.veligrad', 'seat', N_, N_, T, 'The principal fortified centre, probably Mikulčice ("Veligrad" in later tradition)', '主要设防中心，或即米库尔奇采（后世传说之“韦利格勒”）', cert='disputed')
# Holy Roman Empire
A(HRE, 'government_type', 'gov.mon.elective', '', N_, N_, T, 'Kings elected by the princes, from the Golden Bull (1356) by the seven (later eight to ten) electors, and crowned emperor', '诸王由诸侯选立，金玺诏书（1356年）起由七位（后为八至十位）选帝侯选出，并加冕为皇帝')
A(HRE, 'religion', CATH, 'official', N_, N_, T, 'Latin Christianity; the emperor as protector of the Roman church', '拉丁基督教；皇帝为罗马教会之保护者')
A(HRE, 'religion', PROT, 'official', 1555, N_, F, 'Lutheranism lawful for the estates from the Peace of Augsburg (1555), Calvinism from Westphalia (1648)', '奥格斯堡和约（1555年）起路德宗对诸等级合法，威斯特伐利亚和约（1648年）起加尔文宗亦然')
A(HRE, 'language', 'lang.latin', 'official', N_, N_, T, 'Latin, the language of the imperial chancery and the church', '拉丁语，帝国文书院与教会之语言')
A(HRE, 'language', 'lang.middle_high_german', 'official', 1235, 1500, F, 'German in the laws from the Mainz Landfriede (1235) and in the chancery from Louis IV', '自美因茨和平令（1235年）起法律用德语，路易四世起文书院用德语')
A(HRE, 'language', 'lang.german', 'official', 1500, N_, F, 'Early New High German and German, the language of the Diet and the courts', '早期新高地德语与德语，帝国议会与法院之语言')
A(HRE, 'ethnic_group', 'eth.frank', 'ruling', N_, 911, F, 'East Frankish Carolingians', '东法兰克之加洛林家族')
A(HRE, 'ethnic_group', 'eth.german', 'ruling', 911, N_, T, 'German princely houses (Conradines, Liudolfings, Salians, Staufer, Habsburg, Luxembourg, Wittelsbach)', '德意志诸侯家族（康拉德、柳多尔夫、萨利安、施陶芬、哈布斯堡、卢森堡、维特尔斯巴赫）')
A(HRE, 'capital', 'place.itinerant', 'seat', N_, 1438, T, 'No fixed capital: the kings travelled between palaces and bishoprics (Aachen, Frankfurt, Regensburg, Goslar …)', '无固定首都：诸王巡行于诸行宫与主教座之间（亚琛、法兰克福、雷根斯堡、戈斯拉尔……）')
A(HRE, 'capital', 'place.vienna', 'seat', 1438, N_, F, 'Vienna, the residence of most Habsburg emperors (Prague under Rudolf II, 1583–1612; Munich under Charles VII)', '维也纳，多数哈布斯堡皇帝之驻地（鲁道夫二世时为布拉格，1583—1612年；查理七世时为慕尼黑）')
A(HRE, 'capital', 'place.aachen', 'secondary', 936, 1531, F, 'Aachen, the coronation seat of the German kings (936–1531)', '亚琛，德意志诸王之加冕地（936—1531年）')
A(HRE, 'capital', 'place.prague', 'secondary', 1346, 1400, F, 'Prague, Charles IV\'s and Wenceslaus\' residence', '布拉格，查理四世与瓦茨拉夫之驻地')
A(HRE, 'capital', 'place.ratisbon', 'secondary', 1663, N_, F, 'Regensburg, seat of the Perpetual Diet (1663–1806)', '雷根斯堡，常设帝国议会所在地（1663—1806年）')
# Kingdom of Bohemia
A(BOH, 'government_type', 'gov.mon', '', N_, 1306, T, 'The Přemyslid dukes (seniority rule from 1055) and, from 1198, hereditary kings', '普热米斯尔家族诸公（1055年起长者继承），1198年起为世袭国王')
A(BOH, 'government_type', 'gov.mon.elective', '', 1306, 1620, F, 'Kings elected by the estates (1306, 1310, 1437, 1458, 1471, 1526, 1619)', '由诸等级选立之国王（1306、1310、1437、1458、1471、1526、1619年）')
A(BOH, 'government_type', 'gov.mon', '', 1620, N_, F, 'Hereditary Habsburg monarchy after White Mountain, confirmed by the Renewed Land Ordinance (1627)', '白山战役后之哈布斯堡世袭君主制，《新邦国法令》（1627年）确认之')
A(BOH, 'religion', CATH, 'official', N_, N_, T, 'Catholic Christianity; the bishopric of Prague (973), the archbishopric (1344)', '天主教；布拉格主教区（973年），大主教区（1344年）')
A(BOH, 'religion', HUSS, 'official', 1436, 1620, F, 'Utraquism, lawful beside the Catholic Church by the Compacts of Basel (1436) and the Kutná Hora peace (1485); Lutheran and Brethren churches under the Letter of Majesty (1609)', '饼酒同领派，依巴塞尔协约（1436年）与库特纳霍拉和约（1485年）与天主教会同为合法；《陛下诏书》（1609年）下之路德宗与弟兄会')
A(BOH, 'language', 'lang.latin', 'official', N_, N_, T, 'Latin, the language of the church and the chancery', '拉丁语，教会与文书院之语言')
A(BOH, 'language', 'lang.german', 'official', 1250, N_, F, 'German, used in the towns and the chancery from the 13th century, equal with Czech by the Renewed Land Ordinance (1627)', '德语，13世纪起用于城市与文书院，《新邦国法令》（1627年）定与捷克语平等')
A(BOH, 'language', 'lang.czech', 'official', 1400, N_, F, 'Czech in the land tables and the diet from the 15th century (sole official language of the land tables from 1495)', '15世纪起邦国登记簿与议会用捷克语（1495年起为邦国登记簿唯一官方语言）')
A(BOH, 'ethnic_group', 'eth.czech', 'ruling', N_, N_, T, 'The Přemyslids, then the Bohemian estates under kings of the Luxembourg, Habsburg, Poděbrady and Jagiellon houses', '普热米斯尔家族，其后为卢森堡、哈布斯堡、波杰布拉德与雅盖隆家族诸王下之波希米亚等级')
A(BOH, 'ethnic_group', 'eth.czech', 'majority', N_, N_, F, 'Czechs; Germans in the towns and border regions from the 13th-century settlement', '捷克人；13世纪移民后城市与边地有德意志人')
A(BOH, 'ethnic_group', 'eth.german', 'major', 1250, N_, F, 'Germans, perhaps a quarter to a third of the people of the Bohemian lands', '德意志人，约占波希米亚诸邦人口四分之一至三分之一', cert='disputed')
A(BOH, 'capital', 'place.prague', 'seat', N_, N_, T, 'Prague (the Habsburg kings resided in Vienna, except Rudolf II)', '布拉格（哈布斯堡诸王除鲁道夫二世外居于维也纳）')
# adds
A(NOR, 'government_type', 'gov.mon', '', N_, N_, T, 'A king over a federation of Celtic tribes whose chiefs kept their own coinage (Livy\'s comites of the king)', '统辖凯尔特部落联盟之王，诸首领各自铸币（李维所称王之“随从”）')
A(NOR, 'religion', CELT, 'official', N_, N_, T, 'Celtic religion (Noreia, Belenus)', '凯尔特宗教（诺雷亚女神、贝勒努斯）')
A(NOR, 'language', 'lang.celtic', 'official', N_, N_, T, 'Noric, a Celtic language known from a few inscriptions', '诺里库姆语，仅见于少数铭文之凯尔特语')
A(NOR, 'ethnic_group', 'eth.norican', 'ruling', N_, N_, T, 'The Norici, leading the Taurisci and other Alpine Celts', '诺里库姆人，统领陶里斯基人及其他阿尔卑斯凯尔特人')
A(NOR, 'capital', 'place.magdalensberg', 'seat', N_, N_, T, 'The royal town on the Magdalensberg (Noreia\'s site is unknown)', '马格达伦斯贝格之王城（诺雷亚之址不详）', cert='disputed')
A(MAR, 'government_type', 'gov.mon', '', N_, N_, T, 'A kingship with a royal seat and a standing army over a Suebian league (Velleius, Strabo)', '有王都与常备军、统辖苏维汇同盟之王权（维莱伊乌斯、斯特拉波）')
A(MAR, 'religion', PAG, 'official', N_, N_, T, 'Germanic paganism', '日耳曼多神教')
A(MAR, 'language', 'lang.suebi', 'official', N_, N_, T, 'Suebian (Germanic), unattested', '苏维汇语（日耳曼语），无存')
A(MAR, 'ethnic_group', 'eth.suebi', 'ruling', N_, N_, T, 'Marcomanni, a Suebian people', '马科曼尼人，苏维汇之一族')
A(RUG, 'government_type', 'gov.mon', '', N_, N_, T, 'Kings of a royal house (Flaccitheus\' line)', '王室世系之诸王（弗拉基特乌斯一系）')
A(RUG, 'religion', ARIAN, 'official', N_, N_, T, 'Arian Christianity (Eugippius: Queen Giso had Catholics rebaptised)', '阿利乌斯派基督教（欧吉皮乌斯：吉索王后令天主教徒再洗）')
A(RUG, 'language', 'lang.germanic', 'official', N_, N_, T, 'East Germanic, unattested', '东日耳曼语，无存')
A(RUG, 'ethnic_group', 'eth.rugian', 'ruling', N_, N_, T, 'Rugii, ruling Romans of the Noricum towns', '鲁吉人，统辖诺里库姆诸城之罗马人')
A(THU, 'government_type', 'gov.mon', '', N_, N_, T, 'Kings of one house, often sharing the kingdom among brothers', '同一家族之诸王，常由兄弟分治王国')
A(THU, 'religion', PAG, 'official', N_, N_, T, 'Germanic paganism; Christianity (Arian and Catholic) at the court', '日耳曼多神教；宫廷中有基督教（阿利乌斯派与天主教）')
A(THU, 'language', 'lang.germanic', 'official', N_, N_, T, 'West Germanic (Thuringian), unattested', '西日耳曼语（图林根语），无存')
A(THU, 'ethnic_group', 'eth.thuringian', 'ruling', N_, N_, T, 'Thuringii', '图林根人')
A(THU, 'capital', 'place.burgscheidungen', 'seat', N_, N_, T, 'Scithingi (Burgscheidungen) on the Unstrut', '翁斯特鲁特河畔之斯基廷吉（布尔格沙伊东根）')
A(BAV, 'government_type', 'gov.mon', '', N_, N_, T, 'An Agilolfing duke ruling with the Bavarian synods and assemblies (Lex Baiuvariorum)', '与巴伐利亚宗教会议及集会共治之阿吉洛尔芬公爵（《巴伐利亚法典》）')
A(BAV, 'religion', CATH, 'official', N_, N_, T, 'Catholic Christianity; the bishoprics of Salzburg, Regensburg, Freising and Passau (739)', '天主教；萨尔茨堡、雷根斯堡、弗赖辛与帕绍主教区（739年）')
A(BAV, 'language', 'lang.latin', 'official', N_, N_, T, 'Latin of the charters and synods', '特许状与宗教会议之拉丁语')
A(BAV, 'language', 'lang.old_high_german', 'official', N_, N_, F, 'Old High German (Bavarian)', '古高地德语（巴伐利亚方言）')
A(BAV, 'ethnic_group', 'eth.bavarian', 'ruling', N_, N_, T, 'Bavarians under the Agilolfings', '阿吉洛尔芬家族治下之巴伐利亚人')
A(BAV, 'capital', 'place.ratisbon', 'seat', N_, N_, T, 'Regensburg, the ducal seat', '雷根斯堡，公爵驻地')
for pid, gnen, gnzh in [(OB1, 'Princes (reges, duces) of the Obotrite confederation, allies of the Franks', '奥博德里特联盟之诸侯（王、公），法兰克人之盟友'),
                        (OB2, 'Princes of the Obotrites over the confederation of the Wagrians, Polabians and Warnabi', '统辖瓦格里亚人、易北人与瓦尔纳比人联盟之奥博德里特诸侯')]:
    A(pid, 'government_type', 'gov.mon', '', N_, N_, T, gnen, gnzh)
    A(pid, 'religion', SLAV, 'official', N_, N_, T, 'Slavic paganism', '斯拉夫多神教')
    A(pid, 'language', 'lang.polabian', 'official', N_, N_, T, 'Polabian (Obotrite) Slavic', '易北（奥博德里特）斯拉夫语')
    A(pid, 'ethnic_group', 'eth.polabian_slav', 'ruling', N_, N_, T, 'Obotrites', '奥博德里特人')
A(OB2, 'religion', CATH, 'official', 1043, 1066, F, 'Gottschalk\'s Christian kingdom with the bishoprics of Oldenburg, Ratzeburg and Mecklenburg', '戈特沙尔克之基督教王国，设奥尔登堡、拉策堡与梅克伦堡主教区')
A(OB2, 'religion', CATH, 'official', 1093, 1131, F, 'Henry\'s and Canute Lavard\'s Christian rule, Vicelin\'s mission', '亨利与克努特·拉瓦尔德之基督教统治，维采林之传教')
A(OB2, 'capital', 'place.mecklenburg_castle', 'seat', N_, 1093, T, 'Mecklenburg (Michelenburg), the princes\' castle', '梅克伦堡（米歇伦堡），诸侯之城堡')
A(VEL, 'government_type', 'gov.mon', '', N_, N_, T, 'A paramount king over the Wilzi tribes, chosen within one house by the people (823)', '统辖维尔齐诸部之最高之王，由人民于一家族内选立（823年）')
A(VEL, 'religion', SLAV, 'official', N_, N_, T, 'Slavic paganism', '斯拉夫多神教')
A(VEL, 'language', 'lang.polabian', 'official', N_, N_, T, 'Polabian Slavic', '易北斯拉夫语')
A(VEL, 'ethnic_group', 'eth.polabian_slav', 'ruling', N_, N_, T, 'Wilzi (Veleti)', '维尔齐人（韦莱蒂人）')
A(LUT, 'government_type', 'gov.rep.oligarchic', '', N_, N_, T, 'An assembly of the tribes\' nobles, priests and free men at Rethra, deciding by consensus, without a prince (Thietmar)', '雷特拉之诸部贵族、祭司与自由民集会，以共识决断，无诸侯（蒂特马尔）')
A(LUT, 'religion', SLAV, 'official', N_, N_, T, 'Slavic paganism; the temple of Svarozhich at Riedegost', '斯拉夫多神教；里德戈斯特之斯瓦罗日奇神庙')
A(LUT, 'language', 'lang.polabian', 'official', N_, N_, T, 'Polabian Slavic', '易北斯拉夫语')
A(LUT, 'ethnic_group', 'eth.polabian_slav', 'ruling', N_, N_, T, 'Redarii, Circipani, Kessini and Tollensians', '雷达里人、齐尔奇帕尼人、凯西尼人与托伦斯人')

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def M(a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh)
def G(a, ay, name, yrs, p, py, pm, pc, pen, pzh, aen='', azh=''):
    zy = yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, 'probable', p, py, pm, W, pc, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else '') + ' ' + pen,
             f'面积：Cliopatria“{name}”{zy}年多边形，{a:g}千平方公里。' + azh + pzh)
def DV(a, ay, p, py, pm, pc, aen, azh, pen, pzh):
    return M(a, ay, 'derived', CLIO, 'probable', p, py, pm, W, pc, aen + ' ' + pen, azh + pzh)
def ES(a, ay, p, py, pc, aen, azh, pen, pzh):
    return M(a, ay, 'estimate', W, 'disputed', p, py, 'estimate', W, pc, aen + ' ' + pen, azh + pzh)
EST = lambda yr, v, basis_en, basis_zh: (f'Population: estimate for {yr}, about {v} million ({basis_en}).', f'人口：{yr}年估计，约{v}百万（{basis_zh}）。')
yr_ = lambda y: f'{-y} BC' if y < 0 else str(y)
yz_ = lambda y: f'前{-y}' if y < 0 else str(y)
ESTX = lambda yr, v, basis_en, basis_zh: (f'Population: estimate for {yr_(yr)}, about {v} million ({basis_en}).', f'人口：{yz_(yr)}年估计，约{v}百万（{basis_zh}）。')
HRE_D = lambda y, a, comp_en, comp_zh: (f'Area: derived, Cliopatria\'s "(Holy Roman Empire)" composite for {y} ({comp_en}), less the Kingdom of Bohemia and the Teutonic Order (polities of their own): {a:g} thousand km².',
                                        f'面积：推算，Cliopatria {y}年“(神圣罗马帝国)”复合多边形（{comp_zh}），减去另为政权之波希米亚王国与条顿骑士团：{a:g}千平方公里。')
HRE_E = lambda y, a: (f'Area: estimate for {y}: the Empire\'s German, Burgundian and Austrian lands without the Bohemian crown lands and imperial Italy, about {a:g} thousand km² (Cliopatria draws only the minor estates as one layer after 1458).',
                      f'面积：{y}年估计：帝国之德意志、勃艮第与奥地利诸地，不含波希米亚王冠领地与帝国意大利，约{a:g}千平方公里（Cliopatria于1458年后仅将小邦绘为单一图层）。')
MEAS = {
    HUN: [G(1213.3, 420, 'Huns', '417–425', 0.8, 420, 'estimate', 'disputed', *EST(420, '0.8', 'the Huns and their subject peoples; no figure survives', '匈人及其属民；无存世数字')),
          G(1237.7, 445, 'Hunnic Empire', '443–450', 1.0, 445, 'estimate', 'disputed', *EST(445, '1.0', 'Attila\'s Huns, Goths, Gepids, Alans and others', '阿提拉之匈人、哥特人、格皮德人、阿兰人等')),
          G(828.5, 460, 'Hunnic Empire', '455–468', 0.4, 460, 'estimate', 'disputed', *EST(460, '0.4', 'after the loss of the subject peoples at the Nedao', '内达奥河之战失去诸属民之后'))],
    AVR: [G(959.2, 600, 'Avar Khaganate', '587–616', 1.0, 600, 'estimate', 'disputed', *EST(600, '1.0', 'Avars, Bulgars, Gepids and Slavs of the basin', '盆地内之阿瓦尔人、保加尔人、格皮德人与斯拉夫人')),
          G(254.6, 770, 'Avar Khaganate', '750–787', 0.5, 770, 'estimate', 'disputed', *EST(770, '0.5', 'the Carpathian Basin after the Bulgar and Slav secessions', '保加尔人与斯拉夫人脱离后之喀尔巴阡盆地'))],
    SAMO: [G(211.3, 645, 'Samo\'s Empire', '641–655', 0.5, 645, 'estimate', 'disputed', *EST(645, '0.5', 'the Wends of Bohemia, Moravia and Lower Austria', '波希米亚、摩拉维亚与下奥地利之文德人'))],
    CAR: [G(45.6, 700, 'Carantania', '661–740', 0.1, 700, 'estimate', 'disputed', *EST(700, '0.1', 'an Alpine principality', '阿尔卑斯山区公国'))],
    GMO: [G(156.7, 865, 'Great Moravia', '860–874', 0.5, 865, 'estimate', 'disputed', *EST(865, '0.5', 'Moravia and Nitra', '摩拉维亚与尼特拉')),
          G(282.5, 880, 'Great Moravia', '878–886', 1.0, 880, 'estimate', 'disputed', *EST(880, '1.0', 'with Bohemia, the Vistulans and Pannonia under Svatopluk', '斯瓦托普卢克治下含波希米亚、维斯瓦人与潘诺尼亚')),
          G(56.7, 896, 'Great Moravia', '896–897', 0.3, 896, 'estimate', 'disputed', *EST(896, '0.3', 'Moravia and Nitra after the loss of Bohemia and Pannonia', '失去波希米亚与潘诺尼亚后之摩拉维亚与尼特拉'))],
    HRE: [G(556.4, 890, 'East Franks', '887–891', 3.5, 900, 'estimate', 'disputed', *EST(900, '3.5', 'East Francia', '东法兰克')),
          G(724.8, 975, '(Holy Roman Empire)', '970–979', 7.0, 1000, 'estimate', 'disputed', *EST(1000, '7', 'Germany about 4 million and imperial Italy about 3', '德意志约4百万，帝国意大利约3百万')),
          G(894.5, 1080, '(Holy Roman Empire)', '1066–1093', 9.0, 1100, 'estimate', 'disputed', *EST(1100, '9', 'with Burgundy (Arles) from 1032', '1032年起含勃艮第（阿尔勒）')),
          G(874.0, 1160, 'Holy Roman Empire', '1152–1168', 12.0, 1200, 'estimate', 'disputed', *EST(1200, '12', 'German, Burgundian and Italian lands without Bohemia', '德意志、勃艮第与意大利诸地，不含波希米亚')),
          DV(756.2, 1265, 13.0, 1270, 'estimate', 'disputed', *HRE_D(1265, 756.2, '991.0', '991.0'), *EST(1270, '13', 'the German lands after the high medieval growth; imperial rule in Italy lapsed', '盛期中世纪增长后之德意志诸地；帝国在意大利之统治中断')),
          DV(780.7, 1300, 14.0, 1300, 'estimate', 'disputed', *HRE_D(1300, 780.7, '1,000.6', '1,000.6'), *EST(1300, '14', 'before the Black Death', '黑死病之前')),
          DV(761.4, 1400, 11.0, 1400, 'estimate', 'disputed', *HRE_D(1400, 761.4, '1,035.1; the Bohemian crown lands 129.1', '1,035.1；波希米亚王冠领地129.1'), *EST(1400, '11', 'after the Black Death', '黑死病之后')),
          ES(700, 1500, 13.0, 1500, 'disputed', *HRE_E(1500, 700), *EST(1500, '13', 'without the Bohemian crown lands', '不含波希米亚王冠领地')),
          ES(690, 1600, 16.0, 1600, 'disputed', *HRE_E(1600, 690), *EST(1600, '16', 'before the Thirty Years\' War, without the Bohemian crown lands', '三十年战争前，不含波希米亚王冠领地')),
          ES(640, 1700, 20.0, 1700, 'disputed', *HRE_E(1700, 640), *EST(1700, '20', 'enwiki after Wilson (2016): 23 million in 1700 with the Bohemian lands', '英文维基据威尔逊（2016年）：1700年含波希米亚诸邦23百万')),
          ES(680, 1790, 27.0, 1790, 'disputed', 'Area: estimate for 1790, the Empire with the Bohemian lands (part of Austria after 1749), about 680 thousand km².', '面积：1790年估计，帝国含波希米亚诸邦（1749年后属奥地利），约680千平方公里。',
             *EST(1790, '27', 'enwiki after Wilson (2016): 29 million in 1800', '英文维基据威尔逊（2016年）：1800年29百万'))],
    BOH: [G(127.0, 975, 'Duchy of Bohemia', '962–989', 0.6, 975, 'estimate', 'disputed', *EST(975, '0.6', 'Bohemia with Moravia and Silesia under Boleslaus II', '博列斯拉夫二世治下之波希米亚及摩拉维亚、西里西亚')),
          DV(103.9, 1050, 0.8, 1050, 'estimate', 'disputed', 'Area: derived, Cliopatria\'s "Duchy of Bohemia" 1000–1002 (81.1 thousand km²) with Moravia, conquered c. 1019–1029, as its "Margraviate of Moravia" (22.8): 103.9.',
             '面积：推算，Cliopatria“波希米亚公国”1000—1002年（81.1千平方公里）加约1019—1029年所征服之摩拉维亚，同其“摩拉维亚边区”（22.8）：103.9。', *EST(1050, '0.8', 'Bohemia and Moravia', '波希米亚与摩拉维亚')),
          DV(103.9, 1150, 1.0, 1150, 'estimate', 'disputed', 'Area: derived, Bohemia with Moravia as in the previous phase (103.9 thousand km²; Cliopatria draws no Bohemian polygon 1003–1201).',
             '面积：推算，波希米亚加摩拉维亚，同前一阶段（103.9千平方公里；Cliopatria于1003—1201年未绘波希米亚多边形）。', *EST(1150, '1.0', 'Bohemia and Moravia', '波希米亚与摩拉维亚')),
          G(107.5, 1300, 'Kingdom of Bohemia', '1294–1304', 1.8, 1300, 'estimate', 'disputed', *EST(1300, '1.8', 'Bohemia and Moravia after the German settlement', '德意志移民后之波希米亚与摩拉维亚')),
          G(125.5, 1340, 'Kingdom of Bohemia', '1333–1343', 2.8, 1340, 'estimate', 'disputed', *EST(1340, '2.8', 'with the Silesian duchies and Upper Lusatia', '含西里西亚诸公国与上卢萨蒂亚')),
          G(128.9, 1370, 'Kingdom of Bohemia', '1363–1374', 3.0, 1370, 'estimate', 'disputed', *EST(1370, '3.0', 'the lands of the Bohemian crown', '波希米亚王冠领地')),
          G(128.6, 1425, 'Kingdom of Bohemia', '1422–1428', 2.6, 1425, 'estimate', 'disputed', *EST(1425, '2.6', 'the lands of the Bohemian crown in the Hussite wars', '胡斯战争中之波希米亚王冠领地')),
          G(128.0, 1445, 'Kingdom of Bohemia', '1440–1449', 2.7, 1450, 'estimate', 'disputed', *EST(1450, '2.7', 'the lands of the Bohemian crown', '波希米亚王冠领地')),
          G(128.7, 1510, 'Kingdom of Bohemia', '1502–1525', 3.3, 1500, 'estimate', 'disputed', *EST(1500, '3.3', 'Bohemia about 1.5 million, Moravia, Silesia and the Lusatias', '波希米亚约1.5百万，加摩拉维亚、西里西亚与卢萨蒂亚')),
          DV(128.7, 1580, 3.8, 1580, 'estimate', 'disputed', 'Area: derived, the lands of the Bohemian crown as in Cliopatria\'s last polygon (1526–1528, 128.7 thousand km²).', '面积：推算，波希米亚王冠领地，同Cliopatria末一多边形（1526—1528年，128.7千平方公里）。',
             *EST(1580, '3.8', 'the lands of the Bohemian crown', '波希米亚王冠领地')),
          DV(128.7, 1619, 4.0, 1618, 'estimate', 'disputed', 'Area: derived, as in the previous phase (128.7 thousand km²).', '面积：推算，同前一阶段（128.7千平方公里）。',
             *EST(1618, '4.0', 'the lands of the Bohemian crown before the war', '战前之波希米亚王冠领地')),
          DV(117.7, 1700, 3.5, 1700, 'estimate', 'disputed', 'Area: derived, the crown lands without the Lusatias ceded to Saxony (1635): 128.7 less about 11 thousand km²; Silesia was lost in 1742.',
             '面积：推算，王冠领地减去割让萨克森之卢萨蒂亚（1635年）：128.7减约11千平方公里；西里西亚失于1742年。', *EST(1700, '3.5', 'after the war losses and recovery', '战争损失与恢复之后'))],
    NOR: [ES(40, -100, 0.18, -100, 'disputed', 'Area: estimate, the kingdom in Carinthia, Styria and the Alpine valleys, about 40 thousand km².', '面积：估计，克恩滕、施蒂利亚与阿尔卑斯诸谷之王国，约40千平方公里。', *ESTX(-100, '0.18', 'the Norican tribes', '诺里库姆诸部')),
          ES(60, -50, 0.28, -50, 'disputed', 'Area: estimate, after the expansion to the Danube and the Vienna basin, about 60 thousand km² (the later Roman province, about 65).', '面积：估计，扩至多瑙河与维也纳盆地后约60千平方公里（后之罗马行省约65）。', *ESTX(-50, '0.28', 'the Norican tribes', '诺里库姆诸部'))],
    MAR: [ES(80, 1, 0.4, 1, 'disputed', 'Area: estimate, Bohemia and its borders, about 80 thousand km² (the Suebian league beyond it is not counted).', '面积：估计，波希米亚及其周边约80千平方公里（其外之苏维汇同盟不计）。', *EST(1, '0.4', 'an army of 74,000 in Velleius', '维莱伊乌斯所记军队七万四千'))],
    RUG: [G(14.5, 477, 'Rugiland', '476–479', 0.05, 477, 'estimate', 'disputed', *EST(477, '0.05', 'the Rugii and the tributary Roman towns', '鲁吉人与纳贡之罗马城镇'))],
    THU: [G(40.6, 510, 'Kingdom of Thuringia', '476–522', 0.2, 510, 'estimate', 'disputed', *EST(510, '0.2', 'the Thuringian kingdom', '图林根王国'))],
    BAV: [G(122.3, 770, 'Bavarians', '750–774', 0.5, 770, 'estimate', 'disputed', *EST(770, '0.5', 'the duchy with its Slav borderlands', '公国及其斯拉夫边地'))],
    OB1: [G(15.4, 810, 'Obotrites', '806–813', 0.1, 810, 'estimate', 'disputed', *EST(810, '0.1', 'the Bavarian Geographer\'s 53 civitates', '巴伐利亚地理志之53城'))],
    VEL: [ES(32, 800, 0.12, 800, 'disputed', 'Area: estimate, the Wilzi lands between the Elbe, the Peene and the Oder, about 32 thousand km².', '面积：估计，易北河、佩讷河与奥得河之间维尔齐人之地，约32千平方公里。', *EST(800, '0.12', 'the Bavarian Geographer counts 95 civitates of the Wilzi', '巴伐利亚地理志记维尔齐人95城'))],
    OB2: [ES(18, 1000, 0.14, 1000, 'disputed', 'Area: estimate, the Obotrites, Wagrians and Polabians, about 18 thousand km² (Cliopatria\'s "Obotrites" 936–946: 15.1).', '面积：估计，奥博德里特人、瓦格里亚人与易北人之地约18千平方公里（Cliopatria“奥博德里特人”936—946年：15.1）。', *EST(1000, '0.14', 'the Obotrite confederation', '奥博德里特联盟')),
          ES(18, 1040, 0.16, 1040, 'disputed', 'Area: estimate, as before, about 18 thousand km².', '面积：估计，同前，约18千平方公里。', *EST(1040, '0.16', 'the Obotrite confederation', '奥博德里特联盟')),
          ES(30, 1060, 0.21, 1060, 'disputed', 'Area: estimate, with the Lutician tribes Gottschalk subdued, about 30 thousand km².', '面积：估计，含戈特沙尔克所征服之柳蒂奇诸部，约30千平方公里。', *EST(1060, '0.21', 'Gottschalk\'s kingdom', '戈特沙尔克之王国')),
          ES(21, 1080, 0.16, 1080, 'disputed', 'Area: estimate, about 21 thousand km².', '面积：估计，约21千平方公里。', *EST(1080, '0.16', 'Kruto\'s realm', '克鲁托之领地')),
          ES(25, 1110, 0.19, 1110, 'disputed', 'Area: estimate, Henry\'s kingdom with the tributary Rani, about 25 thousand km².', '面积：估计，亨利之王国含纳贡之拉尼人，约25千平方公里。', *EST(1110, '0.19', 'Henry\'s kingdom', '亨利之王国')),
          ES(26, 1150, 0.23, 1150, 'disputed', 'Area: estimate, Niklot\'s lands with the Kessinians and Circipanians, about 26 thousand km².', '面积：估计，尼克洛特之地含凯西尼与齐尔奇帕尼，约26千平方公里。', *EST(1150, '0.23', 'Niklot\'s realm', '尼克洛特之领地'))],
    LUT: [ES(25, 1000, 0.12, 1000, 'disputed', 'Area: estimate, the lands of the four core tribes between the Peene and the Havel, about 25 thousand km².', '面积：估计，佩讷河与哈弗尔河之间四核心部族之地，约25千平方公里。', *EST(1000, '0.12', 'the Lutician tribes', '柳蒂奇诸部'))]}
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
CI = dict(start_precision='circa', end_precision='circa')
EVS = [
    ('Battle of Noreia', '诺雷亚之战', 'evt.battle', -113, -113, [(NOR, 'party', ''), ('P00089', 'party', '')],
     'The Cimbri and Teutones, entering Noricum, destroyed the Roman army of Gnaeus Papirius Carbo sent to protect Rome\'s Norican allies.', '入侵诺里库姆之辛布里人与条顿人歼灭为保护罗马之诺里库姆盟友而来之格奈乌斯·帕皮里乌斯·卡尔博之罗马军。', {}),
    ('Boian siege of Noreia', '波伊人围攻诺雷亚', 'evt.siege', -60, -60, [(NOR, 'party', 'phase')],
     'The Boii, displaced by Burebista\'s Dacians, besieged Noreia; Voccio, allied with Ariovistus by marriage, drove them off and the kingdom spread to the Danube.', '为布雷比斯塔之达契亚人所逐之波伊人围攻诺雷亚；与阿里奥维斯图斯联姻结盟之沃基奥击退之，王国扩至多瑙河。', dict(source=W + ';' + AEIOU_NOR, **CI)),
    ('Roman annexation of Noricum', '罗马吞并诺里库姆', 'evt.annexation', -16, -16, [(NOR, 'party', 'end'), (ROME, 'party', '')],
     'After the Noricans joined the Pannonians in raiding Histria, Publius Silius Nerva defeated them and Augustus annexed the kingdom, first under a prefect.', '诺里库姆人随潘诺尼亚人劫掠伊斯特里亚后，普布利乌斯·西利乌斯·涅尔瓦败之，奥古斯都吞并其王国，初设长官治理。', dict(source=W + ';' + OSU_NOR)),
    ('Tiberius\' campaign against Maroboduus', '提比略讨伐马罗博杜斯', 'evt.war', 6, 6, [(MAR, 'party', ''), (ROME, 'party', '')],
     'Tiberius and Sentius Saturninus advanced on Bohemia from the Danube and the Rhine with twelve legions; the Pannonian revolt forced a treaty that recognised Maroboduus as king.', '提比略与森提乌斯·萨图尔尼努斯率十二军团自多瑙河与莱茵河进逼波希米亚；潘诺尼亚叛乱迫使双方订约，承认马罗博杜斯为王。', dict(source=W + ';' + ADB_MARBOD)),
    ('War of Arminius and Maroboduus', '阿米尼乌斯与马罗博杜斯之战', 'evt.war', 17, 17, [(MAR, 'party', '')],
     'Arminius\' Cherusci, joined by the Semnones and Langobardi, fought Maroboduus to an indecisive battle; he withdrew into Bohemia and appealed to Rome in vain.', '阿米尼乌斯之切鲁西人联合塞姆诺内斯人与伦巴第人与马罗博杜斯交战，胜负未决；后者退入波希米亚，求援于罗马未果。', {}),
    ('Battle of the Catalaunian Plains', '卡塔隆平原之战', 'evt.battle', 451, 451, [(HUN, 'party', ''), (WROME, 'party', '')],
     'Aetius with the Visigoths and other allies stopped Attila\'s invasion of Gaul near Châlons (June 451).', '埃提乌斯联合西哥特人等于沙隆附近阻止阿提拉入侵高卢（451年6月）。', {}),
    ('Battle of Nedao', '内达奥河之战', 'evt.battle', 454, 454, [(HUN, 'party', ''), ('P00216', 'party', '')],
     'The Gepids under Ardaric led the subject peoples to victory over Attila\'s sons in Pannonia; Ellac fell and the Hunnic realm broke up.', '格皮德人在阿尔达里克领导下率诸属民于潘诺尼亚战胜阿提拉诸子；埃拉克战死，匈人国家瓦解。', {}),
    ('Odoacer\'s war against the Rugii', '奥多亚克讨伐鲁吉人', 'evt.war', 487, 488, [(RUG, 'party', 'end'), (ODO, 'party', '')],
     'Odoacer crossed the Danube, defeated and captured King Feletheus (487) and sent his brother Onoulphus against Frederick (488); the Roman population of Noricum was evacuated to Italy.', '奥多亚克渡多瑙河，击败并俘获费莱特乌斯王（487年），遣其弟奥努尔夫讨弗里德里克（488年）；诺里库姆罗马居民撤往意大利。', dict(source=W + ';' + RE_FEL)),
    ('Battle of the Unstrut (531)', '翁斯特鲁特河之战（531年）', 'evt.battle', 531, 531, [(THU, 'party', 'end'), (FRA, 'party', '')],
     'The Frankish kings Theuderic I and Chlothar I, with Saxon help, defeated Hermanfrid on the Unstrut and took the royal seat of Scithingi; Thuringia became Frankish.', '法兰克王提乌德里克一世与克洛泰尔一世借萨克森人之助于翁斯特鲁特河败赫尔曼弗里德，取王都斯基廷吉；图林根归法兰克。', dict(source=W + ';' + LZT_THUR)),
    ('Avar siege of Constantinople (626)', '阿瓦尔人围攻君士坦丁堡（626年）', 'evt.siege', 626, 626, [(AVR, 'party', 'phase'), ('P00176', 'party', '')],
     'The khagan with Slavs and Bulgars, in concert with a Persian army, besieged Constantinople while Heraclius campaigned in Persia; the failure broke Avar prestige.', '可汗率斯拉夫人与保加尔人，并与波斯军呼应，于希拉克略远征波斯时围攻君士坦丁堡；其失败使阿瓦尔人威望大损。', {}),
    ('Battle of Wogastisburg', '沃加斯提斯堡之战', 'evt.battle', 631, 631, [(SAMO, 'party', ''), (FRA, 'party', '')],
     'Samo\'s Wends defeated the army of the Frankish king Dagobert I in a three-day battle (Fredegar).', '萨莫之文德人于三日之战中击败法兰克王达戈贝尔特一世之军（弗雷德加）。', {}),
    ('Boruth\'s submission to Bavaria', '博鲁特归附巴伐利亚', 'evt.treaty', 743, 743, [(CAR, 'party', 'end'), (FRA, 'party', '')],
     'Pressed by the Avars, Prince Boruth asked Duke Odilo of Bavaria for help; the Bavarians defeated the Avars and made the Carantanians tributary to the Frankish kings, taking Boruth\'s son and nephew as hostages.', '受阿瓦尔人逼迫之博鲁特公求巴伐利亚公奥迪洛援助；巴伐利亚人败阿瓦尔人，使卡兰塔尼亚人向法兰克王纳贡，并以博鲁特之子与侄为质。', dict(source=W + ';' + AF_KARANT, **CI)),
    ('Tassilo III\'s desertion', '塔西洛三世离军', 'evt.revolt', 763, 763, [(BAV, 'party', 'start'), (FRA, 'party', '')],
     'Tassilo III left Pippin\'s campaign in Aquitaine and returned to Bavaria (harisliz in the later charge); he then ruled without serving the Frankish king.', '塔西洛三世离开丕平之阿基坦战役返回巴伐利亚（后来罪名中之“弃军”）；此后统治而不再为法兰克王效力。', dict(source=W + ';' + NDB_TASSILO)),
    ('Bavarian conquest of Carantania', '巴伐利亚征服卡兰塔尼亚', 'evt.war', 772, 772, [(BAV, 'party', '')],
     'Tassilo III defeated the rebellious Carantanians and installed Prince Valtunk, completing the Bavarian hold on the eastern Alps.', '塔西洛三世击败叛乱之卡兰塔尼亚人，立瓦尔通克为公，完成巴伐利亚对东阿尔卑斯之控制。', {}),
    ('Submission of Tassilo III', '塔西洛三世归顺', 'evt.treaty', 787, 787, [(BAV, 'party', 'end'), (FRA, 'party', '')],
     'Surrounded by three Frankish armies, Tassilo III submitted to Charlemagne on the Lechfeld (3 October 787), renewed his oath and gave hostages; he was deposed at Ingelheim in 788.', '为三路法兰克军包围之塔西洛三世于莱希菲尔德归顺查理曼（787年10月3日），重申誓约并交人质；788年于英格尔海姆被废。', dict(source=W + ';' + NDB_TASSILO + ';' + CAS_TASSILO)),
    ('Charlemagne\'s campaign against the Wilzi', '查理曼讨伐维尔齐人', 'evt.war', 789, 789, [(VEL, 'party', 'start'), (OB1, 'party', 'start'), (FRA, 'party', '')],
     'Charlemagne crossed the Elbe with Frisians, Sorbs and the Obotrites of Witzan and reached the civitas of Dragowit, who submitted and gave hostages.', '查理曼率弗里斯兰人、索布人与维灿之奥博德里特人渡易北河，抵德拉戈维特之城，德拉戈维特归顺并交人质。', dict(source=W + ';' + ELBE)),
    ('Avar Wars', '阿瓦尔战争', 'evt.war', 791, 796, [(AVR, 'party', 'end'), (FRA, 'party', '')],
     'Charlemagne\'s campaign along the Danube (791), the Avar civil war (795) and Eric of Friuli\'s and Pepin\'s capture of the Ring (795–796) ended the khaganate.', '查理曼沿多瑙河出征（791年），阿瓦尔内战（795年），弗留利的埃里克与丕平攻破“圆环”（795—796年），汗国告终。', dict(source=W + ';' + WHE_AVARS)),
    ('Battle of Bornhöved (798)', '博恩赫弗德之战（798年）', 'evt.battle', 798, 798, [(OB1, 'party', ''), (FRA, 'party', '')],
     'Thrasco\'s Obotrites, with the Frankish envoy Eburis, defeated the Nordalbingian Saxons on the Sventanafeld; the Saxons\' land north of the Elbe went to the Obotrites (804).', '特拉斯科之奥博德里特人偕法兰克使者埃布里斯于斯文塔纳原野击败北阿尔宾吉亚萨克森人；易北河以北萨克森人之地归奥博德里特人（804年）。', dict(source=W + ';' + ELBE)),
    ('Louis the German\'s conquest of the Obotrites', '日耳曼人路易征服奥博德里特人', 'evt.war', 844, 844, [(OB1, 'party', 'end'), (HRE, 'party', '')],
     'Louis the German crushed the Obotrites, who were preparing to defect; their king Gostomysl was killed and Louis set duces over the land (Annals of Fulda).', '日耳曼人路易击溃欲叛之奥博德里特人；其王戈斯托米斯尔被杀，路易设公以治其地（《富尔达编年史》）。', dict(source=W + ';' + ELBE)),
    ('Treaty of Verdun', '凡尔登条约', 'evt.partition', 843, 843, [(FRA, 'party', 'end'), (HRE, 'party', 'start'), ('P00337', 'party', 'start')],
     'Louis the Pious\' sons divided the Frankish empire (August 843): Lothar took Middle Francia with the imperial title, Louis the German the east, Charles the Bald the west.', '虔诚者路易诸子分割法兰克帝国（843年8月）：洛泰尔得中法兰克及帝号，日耳曼人路易得东部，秃头查理得西部。', {}),
    ('Cyrillo-Methodian mission', '西里尔与美多德传教团', 'evt.conversion', 863, 885, [(GMO, 'party', '')],
     'At Rastislav\'s request the Byzantine emperor sent Constantine (Cyril) and Methodius, who brought the Glagolitic script and a Slavonic liturgy; Methodius was archbishop of Sirmium and Moravia until his death (885).', '应拉斯季斯拉夫之请，拜占庭皇帝遣君士坦丁（西里尔）与美多德至，带来格拉哥里字母与斯拉夫礼仪；美多德任锡尔米乌姆与摩拉维亚大主教至卒（885年）。', {}),
    ('Peace of Forchheim', '福希海姆和约', 'evt.treaty', 874, 874, [(GMO, 'party', ''), (HRE, 'party', '')],
     'Svatopluk I made peace with Louis the German, promising tribute and loyalty in return for the recognition of his rule.', '斯瓦托普卢克一世与日耳曼人路易媾和，许以贡赋与忠诚，换取对其统治之承认。', dict(source=W + ';' + FRAUS)),
    ('Battle of Pressburg', '普雷斯堡之战', 'evt.battle', 907, 907, [(GMO, 'party', 'end'), (HRE, 'party', ''), (HUNG, 'party', '')],
     'The Magyars destroyed a Bavarian army near Brezalauspurc (4 July 907); Great Moravia, last recorded in 906, had already fallen to them.', '马扎尔人于布雷扎劳斯普尔克附近歼灭巴伐利亚军（907年7月4日）；末次记载于906年之大摩拉维亚已为其所灭。', dict(**CI)),
    ('Battle of Lechfeld (955)', '莱希菲尔德之战（955年）', 'evt.battle', 955, 955, [(HRE, 'party', ''), (HUNG, 'party', ''), (BOH, 'party', '')],
     'Otto I, with a Bohemian contingent, defeated the Magyars near Augsburg (10 August 955), ending their raids into Germany.', '奥托一世率含波希米亚援军之军于奥格斯堡附近击败马扎尔人（955年8月10日），终结其对德意志之劫掠。', {}),
    ('Battle on the Raxa', '拉克萨河之战', 'evt.battle', 955, 955, [(OB2, 'party', ''), (HRE, 'party', '')],
     'Otto I defeated the Obotrites under Nako and Stoigniew on the Raxa (16 October 955); Stoigniew was beheaded and Nako accepted Christianity and tribute.', '奥托一世于拉克萨河击败纳科与斯托伊格涅夫所率奥博德里特人（955年10月16日）；斯托伊格涅夫被斩，纳科接受基督教并纳贡。', {}),
    ('Imperial coronation of Otto I', '奥托一世加冕为皇帝', 'evt.succession', 962, 962, [(HRE, 'party', '')],
     'Pope John XII crowned Otto I emperor in Rome (2 February 962); the imperial title stayed with the German kings.', '教宗约翰十二世于罗马为奥托一世加冕为皇帝（962年2月2日）；帝号此后归于德意志诸王。', dict(source=W + ';' + IMLADJOV)),
    ('Slavic revolt of 983', '983年斯拉夫起义', 'evt.revolt', 983, 983, [(LUT, 'party', 'start'), (OB2, 'party', ''), (HRE, 'party', '')],
     'The Lutici, joined by the Obotrites, destroyed the bishoprics of Havelberg and Brandenburg and German rule east of the Elbe (from 29 June 983); Mstivoj burned Hamburg.', '柳蒂奇人联合奥博德里特人摧毁哈弗尔贝格与勃兰登堡主教区及易北河以东之德意志统治（983年6月29日起）；姆斯季沃伊焚汉堡。', dict(source=W + ';' + BOHEMIA_LUEBKE)),
    ('Lutician alliance with Henry II', '柳蒂奇人与亨利二世结盟', 'evt.treaty', 1003, 1003, [(LUT, 'party', ''), (HRE, 'party', '')],
     'At Quedlinburg (Easter 1003) Henry II made an alliance with the pagan Lutici against Bolesław I of Poland; Lutician armies fought in his wars until 1017.', '亨利二世于奎德林堡（1003年复活节）与多神教之柳蒂奇人结盟以抗波兰之博列斯瓦夫一世；柳蒂奇军参与其战争至1017年。', {}),
    ('Lutician civil war', '柳蒂奇内战', 'evt.civil_war', 1056, 1057, [(LUT, 'party', 'end'), (OB2, 'party', '')],
     'The Circipani and Kessini fought the Redarii and Tollensians over the leadership of the federation; the Obotrite Gottschalk and the Saxons intervened and subdued the Circipani.', '齐尔奇帕尼人与凯西尼人为联盟领导权与雷达里人及托伦斯人交战；奥博德里特之戈特沙尔克与萨克森人介入，征服齐尔奇帕尼人。', {}),
    ('Concordat of Worms', '沃尔姆斯宗教协定', 'evt.treaty', 1122, 1122, [(HRE, 'party', '')],
     'Henry V and Pope Calixtus II ended the Investiture Controversy: the emperor gave up investiture with ring and staff but kept a part in the elections in Germany.', '亨利五世与教宗卡利克斯特二世终结叙任权之争：皇帝放弃以权戒与权杖授职，保留参与德意志主教选举之权。', {}),
    ('Wendish Crusade', '文德十字军', 'evt.war', 1147, 1147, [(OB2, 'party', ''), (HRE, 'party', '')],
     'Saxon, Danish and Polish crusaders attacked the Wends; Niklot held Dobin and the crusade achieved little.', '萨克森、丹麦与波兰十字军进攻文德人；尼克洛特守住多宾，十字军收效甚微。', {}),
    ('Henry the Lion\'s conquest of the Obotrites', '狮子亨利征服奥博德里特人', 'evt.war', 1160, 1160, [(OB2, 'party', 'end'), (HRE, 'party', '')],
     'Henry the Lion invaded with Danish help; Niklot was killed near Werle and Henry set Saxon counts over Schwerin and the Obotrite land.', '狮子亨利借丹麦之助入侵；尼克洛特于韦尔勒附近被杀，亨利设萨克森伯爵治什未林及奥博德里特之地。', dict(source=W + ';' + BRIT_FRED)),
    ('Great Interregnum', '大空位时期', 'evt.succession', 1254, 1273, [(HRE, 'party', 'phase')],
     'After Conrad IV\'s death no king held general recognition: William of Holland, then the double election of Richard of Cornwall and Alfonso of Castile (1257), until Rudolf of Habsburg (1273).', '康拉德四世死后无王获普遍承认：荷兰的威廉，继而康沃尔的理查德与卡斯蒂利亚的阿方索之双重选举（1257年），至哈布斯堡的鲁道夫（1273年）。', dict(source=W + ';' + IMLADJOV)),
    ('Battle on the Marchfeld', '马希菲尔德之战', 'evt.battle', 1278, 1278, [(BOH, 'party', ''), (HRE, 'party', ''), (HUNG, 'party', '')],
     'Rudolf of Habsburg, allied with Ladislaus IV of Hungary, defeated and killed Ottokar II of Bohemia at Dürnkrut (26 August 1278) and took Austria.', '哈布斯堡的鲁道夫联合匈牙利之拉迪斯劳斯四世于迪恩克鲁特击败并杀死波希米亚之奥托卡二世（1278年8月26日），夺取奥地利。', {}),
    ('Golden Bull of 1356', '1356年金玺诏书', 'evt.constitution', 1356, 1356, [(HRE, 'party', 'phase'), (BOH, 'party', ''), (SAX, 'party', ''), (BRA, 'party', '')],
     'Charles IV\'s law, issued at Nuremberg and Metz, fixed the election of the king by seven electors by majority and their privileges.', '查理四世于纽伦堡与梅斯颁布之法律，规定由七大选帝侯以多数选王并确立其特权。', {}),
    ('Hussite Wars', '胡斯战争', 'evt.war', 1419, 1434, [(BOH, 'party', 'phase'), (HRE, 'party', '')],
     'After the defenestration of Prague (1419) the Hussites defeated five crusades under Žižka and Prokop the Great and raided the neighbouring lands, until the Utraquist lords defeated the radicals at Lipany (1434).', '布拉格掷出窗外事件（1419年）后胡斯派在日什卡与大普罗科普率领下挫败五次十字军并袭扰邻邦，至饼酒同领派贵族于利帕尼击败激进派（1434年）。', {}),
    ('Compacts of Basel', '巴塞尔协约', 'evt.religious', 1436, 1436, [(BOH, 'party', 'phase')],
     'The Council of Basel and the Bohemian estates agreed the Compacts (proclaimed at Jihlava, 1436), allowing communion in both kinds; Sigismund was then accepted as king.', '巴塞尔公会议与波希米亚诸等级议定协约（1436年于伊赫拉瓦宣布），准许饼酒同领；西吉斯蒙德随即获承认为王。', {}),
    ('Diet of Worms (1495)', '沃尔姆斯帝国议会（1495年）', 'evt.reform', 1495, 1495, [(HRE, 'party', 'phase')],
     'Maximilian I and the estates proclaimed the Perpetual Public Peace and created the Imperial Chamber Court and the Common Penny, opening the Imperial Reform.', '马克西米利安一世与诸等级宣布永久和平令，设帝国枢密法院与普通芬尼税，开启帝国改革。', {}),
    ('Peace of Augsburg', '奥格斯堡和约', 'evt.treaty', 1555, 1555, [(HRE, 'party', 'phase')],
     'The Diet recognised Lutheranism beside Catholicism, letting each prince decide his land\'s religion (cuius regio, eius religio).', '帝国议会承认路德宗与天主教并存，由各诸侯决定其领地之宗教（教随国定）。', {}),
    ('Defenestration of Prague (1618)', '布拉格掷出窗外事件（1618年）', 'evt.revolt', 1618, 1618, [(BOH, 'party', 'phase')],
     'Protestant estates threw the royal governors Martinic and Slavata from a window of Prague Castle (23 May 1618) and set up a directory, starting the Bohemian Revolt.', '新教诸等级将王室总督马蒂尼茨与斯拉瓦塔掷出布拉格城堡窗外（1618年5月23日）并设执政团，波希米亚起义由此开始。', {}),
    ('Battle of White Mountain', '白山战役', 'evt.battle', 1620, 1620, [(BOH, 'party', 'phase'), (HRE, 'party', '')],
     'The armies of Ferdinand II and the Catholic League routed the Bohemian estates near Prague (8 November 1620); Frederick V fled.', '斐迪南二世与天主教同盟之军于布拉格附近击溃波希米亚诸等级（1620年11月8日）；腓特烈五世出逃。', {}),
    ('War of the Austrian Succession', '奥地利王位继承战争', 'evt.war', 1740, 1748, [(HRE, 'party', 'phase'), (BOH, 'party', ''), (AUS, 'party', ''), ('P00780', 'party', ''), (BAV_EL, 'party', ''), (SAX, 'party', '')],
     'Prussia\'s seizure of Silesia and the Bavarian claim to the Habsburg lands opened a European war; Charles Albert was crowned at Prague (1741) and elected emperor (1742); the peace of Aachen (1748) left Silesia to Prussia.', '普鲁士夺取西里西亚与巴伐利亚对哈布斯堡领地之主张引发欧洲大战；查理·阿尔布雷希特于布拉格加冕（1741年）并当选皇帝（1742年）；亚琛和约（1748年）将西里西亚留归普鲁士。', {})]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
d.link_event('E04049', HRE, 'party', 'phase', source=W)      # Peace of Westphalia (S228): opens the HRE phase 1648–1740
d.link_event('E04047', BOH, 'party', '', source=W)           # Thirty Years' War (S228): began in Bohemia
d.link_event('E03444', BOH, 'party', 'phase', source=W)      # Battle of Mohács: Louis II's death opens the Habsburg phase
d.link_event('E03995', OB1, 'party', '', source=W)           # Godfred's war with Charlemagne (S228): Reric destroyed (808)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
XR = []
XR.append(d.add_exclusion(name_en='Kingdom of the Heruli on the Middle Danube', name_zh='多瑙河中游之赫鲁利王国', start=454, end=508, start_precision='circa', end_precision='circa',
    outcome='i4', related_polity_id='', region_id=CE, source=W,
    reason_en='Tested (S230 C009): after the Nedao the Heruli held a kingdom north of the Danube until the Lombards destroyed it (c. 508; Procopius, Paul the Deacon), but only one king is named, '
              'Rodulf, Theoderic\'s "son by arms" (Variae 4.2): no two successive rulers or dated succession are recorded (I4, the S227 R1 a reading).',
    reason_zh='经检验（S230 C009）：内达奥河之战后赫鲁利人据多瑙河以北之王国，至伦巴第人灭之（约508年；普罗科匹厄斯、助祭保罗），然仅载一王罗道夫，即狄奥多里克之“义子”（《杂录》4.2）：'
              '无两代相继之王或可断代之继承（I4，S227 R1 a解读）。'))
XR.append(d.add_exclusion(name_en='Duchy of Alamannia under its own dukes', name_zh='自有诸公之阿勒曼尼亚公国', start=700, end=746, start_precision='circa', end_precision='exact',
    outcome='i5_v3', related_polity_id=FRA, region_id=CE, source=W,
    reason_en='Tested (S230 C014): the dukes Gotfrid (d. 709), Lantfrid (to 730) and Theudebald refused service to the Carolingian mayors and Lantfrid issued the Lex Alamannorum, but they '
              'acknowledged the Merovingian kings, made no treaties or wars outside Francia and fought only the mayors\' campaigns (709–712, 722–730, 742–746) as rebels within the realm, '
              'until the mayors\' judgment at Cannstatt (746): I5 V3. Alamannia\'s earlier kings (to 506) were recorded in S230.',
    reason_zh='经检验（S230 C014）：戈特弗里德（709年卒）、兰特弗里德（至730年）与特乌德巴尔德诸公拒为加洛林宫相效力，兰特弗里德颁《阿勒曼尼法典》，然其承认墨洛温诸王，未于法兰克之外缔约或作战，'
              '仅以国内叛乱者身份抗御宫相之征讨（709—712、722—730、742—746年），至宫相于坎施塔特之审判（746年）：I5 V3。阿勒曼尼亚早期诸王（至506年）已于S230记录。'))
XR.append(d.add_exclusion(name_en='Duchy of Thuringia under Radulf and the Hedenen', name_zh='拉杜尔夫与赫德内家族之图林根公国', start=631, end=717, start_precision='circa', end_precision='circa',
    outcome='i4', related_polity_id=FRA, region_id=CE, source=W,
    reason_en='Tested (S230 C019): Dagobert I made Radulf duke (c. 631); after defeating Sigebert III (641) Radulf "thought himself king in Thuringia" and allied with the Wends (Fredegar, '
              'a contemporary). His successor is not recorded: the Hedenen dukes at Würzburg (Heden I, Gozbert, Heden II, to c. 717) are known from charters as Frankish dukes and are '
              'not attested as his line, so no independent succession is recorded (I4, the S227 R1 a reading); I5 V1 for the Hedenen.',
    reason_zh='经检验（S230 C019）：达戈贝尔特一世立拉杜尔夫为公（约631年）；败西吉贝尔特三世（641年）后拉杜尔夫“自视为图林根之王”，并与文德人结盟（同时代之弗雷德加）。'
              '其继承者无载：维尔茨堡之赫德内家族诸公（赫登一世、戈茨贝尔特、赫登二世，至约717年）见于特许状，为法兰克之公，未见与其同系，故无独立继承之记载（I4，S227 R1 a解读）；赫德内家族则为I5 V1。'))
XR.append(d.add_exclusion(name_en='Principality of Nitra under Pribina', name_zh='普里比纳之尼特拉公国', start=825, end=833, start_precision='circa', end_precision='circa',
    outcome='i4', related_polity_id=GMO, region_id=CE, source=W,
    reason_en='Tested (S230 C024): the Conversio Bagoariorum et Carantanorum (c. 870) records Pribina, for whose church at Nitra the archbishop of Salzburg consecrated a church, and his '
              'expulsion by Mojmír I (c. 833). One ruler, in a later record, and whether Nitra was a principality of its own or a Moravian appanage is disputed: I4. Nitra 898–910 was '
              'an appanage of Great Moravia (crosswalk).',
    reason_zh='经检验（S230 C024）：《巴伐利亚人与卡兰塔尼亚人皈依记》（约870年）载普里比纳——萨尔茨堡大主教为其于尼特拉祝圣教堂——及其为莫伊米尔一世所逐（约833年）。仅一位统治者，见于后出记载，'
              '且尼特拉为独立公国抑或摩拉维亚封地尚有争议：I4。898—910年之尼特拉为大摩拉维亚之封地（见对照表）。'))
XR.append(d.add_exclusion(name_en='Stem duchies of East Francia and the duchies of the 10th–12th centuries', name_zh='东法兰克之部族公国及10—12世纪诸公国', start=907, end=1180, start_precision='circa', end_precision='exact',
    outcome='filter', related_polity_id=HRE, region_id=CE, source=W,
    reason_en='S230 C033, R1 a: the duchies of Saxony, Franconia, Bavaria, Swabia and Lotharingia, and the later duchies of the Kingdom of Germany, held no royal title or electoral vote, '
              'the HRE filter (I5 table; v1.54 case note). Arnulf of Bavaria made his own peace with the Magyars and was proclaimed king by his followers (919) but submitted to Henry I '
              '(921): he is a rival claimant of the kingdom (ruler row). F3 in the Empire needs other princes or estates as dependants for about 25 years: none of the stem dukes is shown '
              'to meet it; Henry the Lion is tested separately (X0928).',
    reason_zh='S230 C033，R1 a：萨克森、法兰克尼亚、巴伐利亚、施瓦本与洛林诸公国及德意志王国其后诸公国，均无王号或选帝侯票，属神圣罗马帝国过滤条件（I5表；v1.54案例）。巴伐利亚的阿努尔夫自与马扎尔人媾和，'
              '919年为其追随者拥立为王，然921年归顺亨利一世：为王国之对立君主（统治者行）。帝国中之F3须以其他诸侯或等级为附庸约25年：诸部族公爵均未见符合；狮子亨利另行检验（X0928）。'))
XR.append(d.add_exclusion(name_en='Henry the Lion\'s duchies of Saxony and Bavaria', name_zh='狮子亨利之萨克森与巴伐利亚公国', start=1142, end=1180, start_precision='exact', end_precision='exact',
    outcome='i5_v1', related_polity_id=HRE, region_id=CE, source=W + ';' + BRIT_FRED,
    reason_en='Tested (S230 C045; R1 a, D5 a): from 1154 Henry invested the bishops of Oldenburg (Lübeck), Ratzeburg and Schwerin (Britannica: the privilege of investing bishops in the '
              'colonial land east of the Elbe) and held the counts of Holstein and Schwerin as his vassals, so F3 is met; he made treaties on his own account (Gotland 1161, Novgorod, '
              'Valdemar I) and fought the Slavs and Danes. But his duchies were the king\'s to grant and to take: Conrad III took both from his father (1138) and returned Saxony to him '
              '(1142), Frederick I granted him Bavaria (1156) and the princes\' court deprived him of both (Gelnhausen, 1180). The duchy\'s holder was installed and removed by the '
              'overlord\'s process, not by its own succession (I5 V1). Under D5 b a polity 1154–1180.',
    reason_zh='经检验（S230 C045；R1 a，D5 a）：1154年起亨利册封奥尔登堡（吕贝克）、拉策堡与什未林主教（不列颠百科：于易北河以东殖民地册封主教之特权），并以荷尔斯泰因与什未林伯爵为附庸，故符合F3；'
              '其自行缔约（1161年哥得兰、诺夫哥罗德、瓦尔德马一世）并与斯拉夫人及丹麦人作战。然其公国由国王授予并收回：康拉德三世夺其父之二公国（1138年）并将萨克森还之（1142年），腓特烈一世授以巴伐利亚'
              '（1156年），诸侯法庭剥夺其二公国（盖尔恩豪森，1180年）。公国之主由宗主之程序设立与罢免，而非由其自身继承（I5 V1）。若取D5 b则1154—1180年为政权。'))
assert XR == ['X0923', 'X0924', 'X0925', 'X0926', 'X0927', 'X0928'], XR

# ------------------------------------------------------------------ 8. administrations (W10)
for kw in [
        dict(name_en='Roman province of Noricum (16 BC – 476)', name_zh='罗马诺里库姆行省（前16年—476年）', type='colony', start=-16, end=476, admin_polity_ids=ROME + ';' + WROME, native_polity_id=NOR,
             present_day_codes='AUT;SVN;DEU', wikidata='Q131434', source_extra=OSU_NOR,
             note_en='The Norican kingdom under a prefect and from Claudius a procuratorial province with its seat at Virunum; divided into Noricum Ripense and Mediterraneum (c. 296); the Roman population of the Danube towns was evacuated to Italy by Odoacer (488).',
             note_zh='长官治下之诺里库姆王国，克劳狄乌斯起为驻维鲁努姆之代理官行省；约296年分为河畔诺里库姆与内陆诺里库姆；多瑙河诸城之罗马居民于488年为奥多亚克撤往意大利。'),
        dict(name_en='Roman province of Pannonia (9 – 433)', name_zh='罗马潘诺尼亚行省（9—433年）', type='colony', start=9, end=433, admin_polity_ids=ROME + ';' + WROME,
             present_day_codes='HUN;AUT;HRV;SRB;SVN;SVK', wikidata='Q170138',
             note_en='The province formed after the Pannonian revolt (AD 9), divided into Upper and Lower Pannonia (c. 103) and later four provinces; Valeria and the Savia were ceded to the Huns by Aetius (433).',
             note_zh='潘诺尼亚叛乱（9年）后所设行省，约103年分为上、下潘诺尼亚，后为四省；瓦莱里亚与萨维亚于433年由埃提乌斯割与匈人。'),
        dict(name_en='Avar march under the Franks (796 – c. 828)', name_zh='法兰克治下之阿瓦尔边区（796—约828年）', type='client_state', start=796, end=828, end_precision='circa', admin_polity_ids=FRA, native_polity_id=AVR,
             present_day_codes='HUN;AUT', source_extra=WHE_AVARS,
             note_en='The Avars between the Danube and the Raab under client khagans and kapkhans (Theodore, Abraham, Isaac) after the fall of the Ring, until the Frankish reorganisation of the eastern marches (c. 828); last mentioned 822.',
             note_zh='“圆环”陷落后多瑙河与拉布河之间之阿瓦尔人，由附庸之可汗与卡普汗（特奥多尔、亚伯拉罕、伊萨克）统领，至法兰克改组东部边区（约828年）；末次记载822年。'),
        dict(name_en='Carantania under Bavaria and the Franks (c. 743 – 828)', name_zh='巴伐利亚与法兰克治下之卡兰塔尼亚（约743—828年）', type='client_state', start=743, end=828, start_precision='circa', admin_polity_ids=FRA, native_polity_id=CAR,
             present_day_codes='AUT;SVN', wikidata='Q501754', source_extra=AF_KARANT,
             note_en='Native princes (Cacatius, Cheitmar, Valtunk, Pribislav, Semika, Stojmir, Etgar) under Bavarian and, from 788, Frankish overlordship, with the Salzburg mission, until they were replaced by counts after Ljudevit\'s revolt (828).',
             note_zh='巴伐利亚、788年起法兰克宗主下之本土诸公（卡卡提乌斯、海特马尔、瓦尔通克、普里比斯拉夫、塞米卡、斯托伊米尔、埃特加尔），伴以萨尔茨堡之传教，至柳德维特起事后为伯爵所代（828年）。')]:
    extra = kw.pop('source_extra', '')
    if not kw.get('wikidata'):
        kw.pop('wikidata', None)
    d.add_administration(certainty='probable', source=W + (';' + extra if extra else ''), **kw)

# ------------------------------------------------------------------ 9. relations
for r in [x for x in d.t['relations'] if x['from_id'] == CAR and x['to_id'] == FRA]:
    d.delete_relation(CAR, FRA, r['type'], r['start'], reason='Carantania ends c. 743 (D6 a): the Frankish vassalage 788–828 and the merger of 828 fall after its span (administrations.csv)', source=W)
REL = [(CAR, FRA, 'merged_into', 743, '', 'Boruth\'s submission to Odilo of Bavaria made the Carantanians tributary to the Frankish kings (c. 743); counts from 828.', '博鲁特归附巴伐利亚之奥迪洛，使卡兰塔尼亚人向法兰克王纳贡（约743年）；828年起设伯爵。', 'probable'),
       (NOR, ROME, 'merged_into', -16, '', 'Annexed by Augustus after the raid on Histria (16 BC).', '劫掠伊斯特里亚后为奥古斯都吞并（前16年）。', 'probable'),
       (RUG, ODO, 'merged_into', 488, '', 'Odoacer destroyed the kingdom (487–488) and the Lombards settled Rugiland.', '奥多亚克灭其国（487—488年），伦巴第人入居鲁吉兰。', 'probable'),
       (THU, FRA, 'merged_into', 531, '', 'Conquered by Theuderic I and Chlothar I after the Unstrut (531).', '翁斯特鲁特河之战后为提乌德里克一世与克洛泰尔一世所征服（531年）。', 'probable'),
       (BAV, FRA, 'merged_into', 787, '', 'Tassilo III submitted on the Lechfeld (787) and was deposed (788); Bavaria under a Frankish prefect.', '塔西洛三世于莱希菲尔德归顺（787年）并被废（788年）；巴伐利亚由法兰克长官治理。', 'probable'),
       (OB1, FRA, 'vassal_of', 795, 843, 'Allies of the Franks; the Franks deposed Slavomir and gave the kingdom to Ceadrag (819).', '法兰克人之盟友；法兰克人废斯拉沃米尔而以王国授切阿德拉格（819年）。', 'probable'),
       (OB1, HRE, 'merged_into', 844, '', 'Louis the German set duces over the Obotrites (844).', '日耳曼人路易设公以治奥博德里特人（844年）。', 'probable'),
       (VEL, FRA, 'vassal_of', 789, 823, 'Dragowit gave hostages and tribute to Charlemagne (789); Louis the Pious confirmed Celadrag (823).', '德拉戈维特向查理曼交纳人质与贡赋（789年）；虔诚者路易确认切拉德拉格（823年）。', 'probable'),
       (OB2, HRE, 'vassal_of', 955, 983, 'Tributary to the Billung march after the Raxa until the Slav rising.', '拉克萨河之战后至斯拉夫起义向比隆边区纳贡。', 'probable'),
       (OB2, HRE, 'merged_into', 1160, '', 'Conquered by Henry the Lion (1160); Pribislav restored as his vassal (1167), the House of Mecklenburg.', '为狮子亨利征服（1160年）；普里比斯拉夫复为其附庸（1167年），即梅克伦堡家族。', 'probable'),
       (LUT, HRE, 'split_from', 983, '', 'The Slav rising of 983 ended German rule in the Northern and Billung marches.', '983年斯拉夫起义终结北方边区与比隆边区之德意志统治。', 'probable'),
       (HUN, AVR, 'succeeded_by', '', '', 'The Avars took the Huns\' Pannonian plain a century later (no continuity of house).', '一个世纪后阿瓦尔人据有匈人之潘诺尼亚平原（王室无承续）。', 'disputed')]
existing = {(r['from_id'], r['to_id'], r['type']) for r in d.t['relations']}
for f_, t_, typ, s, e, en, zh, cert in REL:
    if (f_, t_, typ) not in existing:
        d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-19) and flags (§7c)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(HUN, 'Huns', 'same', 'Q45813', 'Snapshots 106–425 (58.5 to 1,462.8 thousand km²); our span from c. 400 (date_check: Cliopatria starts long before the first king)', '快照106—425年（58.5至1,462.8千平方公里）；本库自约400年（date_check：Cliopatria远早于首位之王）')
CW(HUN, 'Hunnic Empire', 'same', 'Q45813', 'Snapshots 426–468 (828.5 to 1,913.3 thousand km²; 1,913 in 451 includes Gaul raided); 469–673 a 0.2 thousand km² remnant', '快照426—468年（828.5至1,913.3千平方公里；451年1,913含所劫掠之高卢）；469—673年为0.2千平方公里之残余')
CW(AVR, 'Avar Khaganate', 'same', 'Q68962', 'Snapshots 561–805 (146.0 to 1,022.3 thousand km²); our span 562–796 (date_check: end +9, the client khagans)', '快照561—805年（146.0至1,022.3千平方公里）；本库562—796年（date_check：止年晚9年，附庸可汗）')
CW(SAMO, 'Samo\'s Empire', 'same', 'Q149427', 'Snapshots 623–660 (188.5 to 211.4 thousand km²)', '快照623—660年（188.5至211.4千平方公里）')
CW(CAR, 'Carantania', 'same', 'Q501754', 'Snapshots 661–749 (45.4 to 45.6 thousand km²); our span ends c. 743 (D6 a; date_check: end +6)', '快照661—749年（45.4至45.6千平方公里）；本库止于约743年（D6 a；date_check：止年晚6年）')
CW(GMO, 'Great Moravia', 'same', 'Q193152', 'Snapshots 814–910 (20.9 to 282.5 thousand km²); our span from c. 833 (date_check: start −19, Cliopatria draws Moravia before Mojmír\'s union)', '快照814—910年（20.9至282.5千平方公里）；本库自约833年（date_check：起年早19年，Cliopatria于莫伊米尔统一前已绘摩拉维亚）')
CW(GMO, 'Nitra', 'contains', 'Q1072217', 'The appanage of Nitra 898–910 (26.6 thousand km²), counted to Great Moravia', '尼特拉封地898—910年（26.6千平方公里），计入大摩拉维亚')
CW(HRE, 'East Franks', 'same', 'Q153080', 'Snapshots 850–910 (430.3 to 730.9 thousand km²)', '快照850—910年（430.3至730.9千平方公里）')
CW(HRE, '(Allegiance of East Franks to Carolingian Empire)', 'composite', 'Q153080', 'Composite of East Francia with the Carolingian layers 850–921', '东法兰克与加洛林诸图层之复合体850—921年')
CW(HRE, 'Kingdom of Germany', 'same', 'Q175211', 'Snapshots 911–961 (307.4 to 736.9 thousand km²)', '快照911—961年（307.4至736.9千平方公里）')
CW(HRE, 'Holy Roman Empire', 'same', 'Q12548', 'Snapshots 962–1259 (646.7 to 913.7 thousand km²) and 1619–1621', '快照962—1259年（646.7至913.7千平方公里）及1619—1621年')
CW(HRE, '(Holy Roman Empire)', 'composite', 'Q12548', 'Composite 922–1806 with the princely layers; from 1459 it holds only the minor estates (150 to 350 thousand km²)', '复合体922—1806年，含诸侯图层；1459年起仅含小邦（150至350千平方公里）')
CW(HRE, 'Holy Roman Empire Minor States', 'contains', 'Q12548', 'The minor estates drawn as one layer 1260–1806 (filter, X0927)', '小邦绘为单一图层1260—1806年（filter，X0927）')
CW(BOH, 'Duchy of Bohemia', 'same', 'Q2162698', 'Snapshots 896–1002 (45.1 to 128.6 thousand km²); our span from c. 870 (date_check: start +26)', '快照896—1002年（45.1至128.6千平方公里）；本库自约870年（date_check：起年晚26年）')
CW(BOH, 'Kingdom of Bohemia', 'same', 'Q42585', 'Snapshots 1202–1528 (52.8 to 170.6 thousand km²); our span to 1749 (date_check: end −221, Cliopatria stops with the Habsburg union)', '快照1202—1528年（52.8至170.6千平方公里）；本库至1749年（date_check：止年早221年，Cliopatria止于哈布斯堡联合）')
CW(BOH, '(Kingdom of Bohemia)', 'composite', 'Q42585', 'Composite 1202–1528 with the crown lands', '复合体1202—1528年，含王冠领地')
CW(BOH, 'Margraviate of Moravia', 'contains', '', 'Moravia under its Luxembourg margraves 1385–1414 (22.8 thousand km²), counted to Bohemia', '卢森堡家族边地伯爵治下之摩拉维亚1385—1414年（22.8千平方公里），计入波希米亚')
for pid in (BOH, HRE):
    CW(pid, '(Vassalage of Kingdom of Bohemia to Holy Roman Empire)', 'composite', 'Q42585', 'Bohemia as an estate of the Empire 1202–1452 (I5: both polities)', '波希米亚作为帝国等级1202—1452年（I5：两政权）')
CW(BOH, '(Personal union of Kingdom of Bohemia with Kingdom of Poland)', 'composite', '', 'Wenceslaus II and III, 1305–1313 (U0023)', '瓦茨拉夫二世与三世，1305—1313年（U0023）')
CW(BOH, '(Personal union of Kingdom of Bohemia with Kingdom of Hungary)', 'composite', '', 'Vladislaus II, 1492–1518 (U0010)', '弗拉迪斯劳斯二世，1492—1518年（U0010）')
CW(BOH, '(Personal union of Kingdom of Hungary with Kingdom of Bohemia)', 'composite', '', 'Sigismund (1422–1439) and Louis II (1516–1528) (U0026, U0010)', '西吉斯蒙德（1422—1439年）与路德维希二世（1516—1528年）（U0026、U0010）')
CW(RUG, 'Rugiland', 'same', 'Q872644', 'Snapshots 455–489 (14.4 to 14.5 thousand km²); our span from c. 467 (date_check: start −12)', '快照455—489年（14.4至14.5千平方公里）；本库自约467年（date_check：起年早12年）')
CW(THU, 'Kingdom of Thuringia', 'same', 'Q268562', 'Snapshots 476–533 (40.6 thousand km²); the layer carries the Wikipedia link of Basina of Thuringia', '快照476—533年（40.6千平方公里）；图层所附维基链接为图林根的巴西娜')
CW(THU, 'Thuringian states', 'same', 'Q315010', 'Snapshot 469–475 (40.6 thousand km²), before the first attested king', '快照469—475年（40.6千平方公里），早于首位可考之王')
CW(BAV, 'Bavarians', 'same', 'Q13048507', 'Snapshots 540–787 (73.6 to 122.3 thousand km²); our polity only 763–787 (D2 a)', '快照540—787年（73.6至122.3千平方公里）；本库政权仅763—787年（D2 a）')
CW(OB1, 'Obotrites', 'same', 'Q156108', 'Snapshots 793–946 (11.7 to 15.4 thousand km²); our first principality ends 844 (D1 a), the second starts c. 954', '快照793—946年（11.7至15.4千平方公里）；本库首一公国止于844年（D1 a），第二公国约954年起')
FLAGS = [(HRE, 1300, 1430, 'Königsbanner 14Jh.svg', 'Banner of the King of the Romans', '罗马人的国王之旗', 'depicted', 'probable',
          'The black single-headed eagle on gold, the banner of the German king and emperor as depicted in the 14th century (enwiki "List of German flags").', '金底黑色单头鹰，14世纪所绘德意志国王与皇帝之旗（英文维基“德国旗帜列表”）。'),
         (HRE, 1430, 1806, 'Banner of the Holy Roman Emperor with haloes (1400-1806).svg', 'Imperial banner', '帝国之旗', 'depicted', 'probable',
          'The black double-headed eagle with haloes on gold, the emperor\'s banner and flag of the Empire from Sigismund\'s time to 1806 (enwiki "List of German flags").', '金底带光环之黑色双头鹰，自西吉斯蒙德时起至1806年皇帝之旗与帝国之旗（英文维基“德国旗帜列表”）。'),
         (BOH, 1270, 1749, 'Royal banner of the Kingdom of Bohemia (colorful).svg', 'Royal banner of Bohemia', '波希米亚王旗', 'depicted', 'probable',
          'The silver double-tailed lion on red, the arms of the kings of Bohemia; the oldest full-colour depiction is the Gozzoburg fresco at Krems (early 1270s) (enwiki "Flag of Bohemia").', '红底银色双尾狮，波希米亚诸王之纹章；最早之全彩描绘为克雷姆斯戈佐堡壁画（1270年代初）（英文维基“波希米亚旗”）。')]
for pid, s, e, f, en, zh, evd, cert, nen, nzh in FLAGS:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source=W, name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh,
               start_precision='circa' if evd == 'depicted' else '')

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# Anchors compared: #5 Kamakura and #6 Western Qin (ordinary medieval kingdoms), #12 Rouran and #13 Mongol Empire (steppe powers),
# #20 Roman Empire (the period's leading state), #21 Venice; Denmark and the Swedish kingdom (S228–S229) for the neighbourhood.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
LE = g('C', 'Limited evidence; ordinary for its region and time.', '证据有限；同时代本地区之一般水平。')
LD = g('D', 'Little evidence; a small tribal realm.', '证据甚少；小型部族政权。')
RT = {}
RT[HUN] = [
    CC(g('C', 'Pastoralism, plunder and Roman subsidies.', '游牧、劫掠与罗马岁币。'), g('B', 'Mounted archers; raided the Balkans (422).', '骑射手；劫掠巴尔干（422年）。'), LE, TC,
       g('C', 'Several kings sharing rule over tribes.', '数王分治诸部。'), OC),
    CC(g('B', 'Roman gold tribute up to 2,100 lb a year.', '罗马黄金岁贡每年至2100磅。'), g('A', 'Attila\'s armies invaded the Balkans, Gaul and Italy.', '阿提拉之军入侵巴尔干、高卢与意大利。'),
       g('C', 'A multi-ethnic court; Priscus\' account.', '多民族宫廷；普里斯库斯之记述。'), g('C', 'Siege engines learnt from Romans.', '向罗马人学得攻城器械。'),
       g('B', 'Attila\'s sole rule over many peoples.', '阿提拉独掌众族。'), OC),
    CC(g('D', 'Tribute lost after the Nedao.', '内达奥河之战后失去贡赋。'), g('C', 'Defeated by Goths and Romans.', '为哥特人与罗马人所败。'), LE, TC,
       g('D', 'Attila\'s sons divided and fought.', '阿提拉诸子分裂相争。'), OC)]
RT[AVR] = [
    CC(g('B', 'Byzantine tribute up to 120,000 solidi a year.', '拜占庭岁贡每年至12万索里达。'), g('A', 'Took Sirmium; raided to Constantinople.', '取锡尔米乌姆；劫掠直抵君士坦丁堡。'), LE,
       g('C', 'The stirrup brought to Europe.', '将马镫带入欧洲。'), g('B', 'A khaganate over Slavs, Bulgars and Gepids.', '统辖斯拉夫人、保加尔人与格皮德人之汗国。'), OC),
    CC(g('C', 'Tribute ceased; the Ring\'s hoard.', '贡赋断绝；“圆环”之宝藏。'), g('C', 'On the defensive; fell to the Franks.', '转入守势；亡于法兰克人。'),
       g('C', 'Griffin-and-tendril belt art.', '格里芬与卷草纹腰带艺术。'), TC, g('C', 'Khagan with jugurrus and tudun.', '可汗与玉古鲁斯、吐屯共治。'), OC)]
RT[SAMO] = [CC(LE, g('C', 'Beat Dagobert\'s Franks at Wogastisburg.', '于沃加斯提斯堡击败达戈贝尔特之法兰克人。'), LE, TC, g('D', 'A personal union of Slav tribes under Samo.', '萨莫个人统辖之斯拉夫部族联合。'), LE)]
RT[CAR] = [CC(LE, g('D', 'Needed Bavarian help against the Avars.', '抵御阿瓦尔人需巴伐利亚援助。'), LE, TC, g('C', 'Princes installed at the Prince\'s Stone.', '于公爵石上就位之诸公。'), LE)]
RT[GMO] = [
    CC(g('C', 'Hillforts, crafts and the Danube trade.', '山堡、手工业与多瑙河贸易。'), g('C', 'Fortified Mikulčice and Staré Město.', '设防之米库尔契采与旧城。'),
       g('B', 'Cyril and Methodius: Glagolitic script and Slavonic liturgy.', '西里尔与美多德：格拉哥里字母与斯拉夫礼仪。'), TC, g('C', 'Mojmírid princes under Frankish pressure.', '法兰克压力下之莫伊米尔家族诸公。'), OC),
    CC(g('B', 'Wealthy centres; silver and iron crafts.', '富庶中心；银器与铁器工艺。'), g('B', 'Svatopluk took Bohemia, Pannonia and Vistulans.', '斯瓦托普卢克取波希米亚、潘诺尼亚与维斯瓦人。'),
       g('B', 'Methodius\' archbishopric; Slavonic writing.', '美多德之大主教区；斯拉夫文献。'), TC, g('B', 'Svatopluk\'s kingdom, papal recognition (880).', '斯瓦托普卢克之王国，教宗承认（880年）。'), OC),
    CC(g('C', 'Losses to Magyars and East Francia.', '受马扎尔人与东法兰克之侵夺。'), g('D', 'Overrun by the Magyars.', '为马扎尔人所灭。'), OC, TC, g('D', 'Mojmír II fought his brother.', '莫伊米尔二世与其弟相争。'), OC)]
HRE_TECH = g('B', 'Mining, mills and town crafts spreading.', '矿业、磨坊与城镇手工业扩展。')
RT[HRE] = [
    CC(g('C', 'Agrarian; few towns east of the Rhine.', '农业为主；莱茵河以东城镇甚少。'), g('C', 'Magyar and Viking raids hard to stop.', '难以阻止马扎尔人与维京人之劫掠。'), OC, TC,
       g('C', 'Carolingian kings, then dukes rising.', '加洛林诸王，继而诸公崛起。'), OC),
    CC(g('B', 'Harz silver from Rammelsberg (c. 968).', '拉梅尔斯贝格之哈茨白银（约968年）。'), g('A', 'Lechfeld (955); Italy conquered.', '莱希菲尔德（955年）；征服意大利。'),
       g('B', 'Ottonian renaissance; Reichenau illumination.', '奥托文艺复兴；赖兴瑙泥金写本。'), TC, g('B', 'Imperial church system; empire renewed (962).', '帝国教会体系；复兴帝号（962年）。'), OC),
    CC(g('B', 'Towns and markets grow along the Rhine.', '莱茵河沿岸城镇与市场成长。'), g('B', 'Imperial armies in Italy and Burgundy.', '帝国军队在意大利与勃艮第。'),
       g('B', 'Speyer Cathedral; Romanesque building.', '施派尔大教堂；罗曼式建筑。'), TC, g('C', 'Investiture Controversy; Henry IV deposed.', '叙任权之争；亨利四世被废。'), OC),
    CC(g('B', 'Eastward settlement and new towns.', '东向殖民与新城。'), g('B', 'Barbarossa\'s Italian campaigns; crusades.', '巴巴罗萨之意大利战役；十字军。'),
       g('A', 'Minnesang, Nibelungenlied; Gothic Cologne begun.', '恋诗、《尼伯龙根之歌》；科隆哥特式大教堂奠基。'), HRE_TECH, g('B', 'Staufer rule; princes gain rights (1220, 1231).', '施陶芬统治；诸侯获权（1220、1231年）。'), OC),
    CC(g('B', 'Hanseatic and Rhenish town leagues.', '汉萨与莱茵城市同盟。'), g('D', 'No king with general recognition.', '无获普遍承认之王。'), OC, HRE_TECH,
       g('D', 'Great Interregnum: rival foreign kings.', '大空位时期：外国对立诸王。'), OC),
    CC(g('B', 'The Hansa; mining in Bohemia and Saxony.', '汉萨同盟；波希米亚与萨克森矿业。'), g('C', 'Kings fought for their houses\' lands.', '诸王为家族领地而战。'), g('B', 'Universities lacking until Prague (1348).', '至布拉格（1348年）始有大学。'), HRE_TECH,
       g('C', 'Elected kings of shifting houses.', '更替家族之选王。'), g('C', 'Black Death (1349) cut population.', '黑死病（1349年）使人口锐减。')),
    CC(g('A', 'Fuggers, Hansa and southern German trade.', '富格尔家族、汉萨与南德贸易。'), g('C', 'Lost wars to the Hussites and Swiss.', '败于胡斯派与瑞士人。'),
       g('A', 'Universities; Dürer and the humanists.', '诸大学；丢勒与人文主义者。'), g('A', 'Gutenberg\'s printing press (c. 1450).', '古登堡印刷术（约1450年）。'), g('C', 'Golden Bull electors; weak central power.', '金玺诏书之选帝侯；中央权力薄弱。'), OC),
    CC(g('A', 'Silver mining boom; Augsburg finance.', '银矿繁荣；奥格斯堡金融。'), g('B', 'Charles V\'s wars; Vienna held (1529).', '查理五世之战；维也纳守住（1529年）。'),
       g('A', 'Reformation; Luther\'s Bible; Holbein.', '宗教改革；路德圣经；霍尔拜因。'), g('A', 'Printing; Agricola\'s mining science.', '印刷术；阿格里科拉之矿冶学。'),
       g('B', 'Reichskammergericht and imperial circles.', '帝国枢密法院与帝国行政圈。'), g('C', 'Peasants\' War (1525).', '德意志农民战争（1525年）。')),
    CC(g('B', 'Trade shifting to the Atlantic.', '贸易转向大西洋。'), g('C', 'Religious leagues armed against each other.', '宗教同盟相互武装对峙。'),
       g('B', 'Kepler at Prague; Lutheran church music.', '开普勒在布拉格；路德宗教会音乐。'), g('A', 'Kepler\'s laws; Rudolfine science.', '开普勒定律；鲁道夫时代科学。'),
       g('C', 'Confessional deadlock in the Diet.', '帝国议会之教派僵局。'), g('D', 'Thirty Years\' War devastation.', '三十年战争之浩劫。')),
    CC(g('C', 'Slow recovery from the war.', '战后缓慢恢复。'), g('B', 'Turks repulsed at Vienna (1683).', '于维也纳击退土耳其人（1683年）。'),
       g('A', 'Leibniz, Bach and baroque palaces.', '莱布尼茨、巴赫与巴洛克宫殿。'), g('B', 'Leibniz; academies of science.', '莱布尼茨；科学院。'), g('C', 'Sovereign princes; the Perpetual Diet.', '主权诸侯；永久帝国议会。'), OC),
    CC(g('B', 'Cameralist growth; Saxon and Silesian industry.', '官房学下之增长；萨克森与西里西亚工业。'), g('B', 'Austria and Prussia, great powers inside it.', '奥地利与普鲁士为其内部之列强。'),
       g('S', 'Goethe, Kant, Mozart and Haydn.', '歌德、康德、莫扎特与海顿。'), g('B', 'Universities of Göttingen and Halle.', '哥廷根与哈雷诸大学。'),
       g('C', 'Austro-Prussian rivalry; a hollow empire.', '奥普对立；空洞之帝国。'), g('B', 'Enlightened reforms; Jewish emancipation begun.', '开明改革；犹太人解放开始。'))]
RT[BOH] = [
    CC(g('C', 'Prague\'s slave and silver trade.', '布拉格之奴隶与白银贸易。'), g('C', 'Přemyslid hillforts; Lechfeld contingent.', '普热米斯尔家族山堡；莱希菲尔德之援军。'), g('C', 'St Wenceslas; the bishopric of Prague (973).', '圣瓦茨拉夫；布拉格主教区（973年）。'), TC,
       g('C', 'Přemyslid dukes; Slavník rivals killed (995).', '普热米斯尔家族诸公；斯拉夫尼克对手被杀（995年）。'), OC),
    CC(OC, g('C', 'Břetislav I raided Gniezno (1039).', '布热季斯拉夫一世袭击格涅兹诺（1039年）。'), g('C', 'Sázava monastery; Slavonic liturgy.', '萨扎瓦修道院；斯拉夫礼仪。'), TC,
       g('C', 'Seniority law (1055); dynastic feuds.', '长子继承法（1055年）；王室纷争。'), OC),
    CC(OC, g('C', 'Contingents in imperial campaigns.', '参加帝国战役之援军。'), g('C', 'Cosmas\' Chronicle of the Czechs.', '科斯马斯之《捷克编年史》。'), TC, g('C', 'Royal titles personal; ducal strife.', '王号属个人；诸公争斗。'), OC),
    CC(g('A', 'Kutná Hora silver; German settlement.', '库特纳霍拉白银；德意志移民。'), g('B', 'Ottokar II ruled to the Adriatic.', '奥托卡二世统治至亚得里亚海。'), g('B', 'Royal towns and Gothic churches.', '王家城镇与哥特式教堂。'), HRE_TECH,
       g('B', 'Hereditary kingship (Golden Bull of Sicily, 1212).', '世袭王权（西西里金玺诏书，1212年）。'), OC),
    CC(g('B', 'Prague groschen (1300) continues.', '布拉格格罗申（1300年）延续。'), g('C', 'John of Luxembourg\'s foreign wars.', '卢森堡的约翰之对外战争。'), OC, HRE_TECH, g('C', 'Elected king bound by the nobles.', '受贵族制约之选王。'), OC),
    CC(g('A', 'Prague a European capital; New Town.', '布拉格为欧洲首都；新城。'), g('B', 'Charles IV gained Silesia, Lusatia, Brandenburg.', '查理四世得西里西亚、卢萨蒂亚、勃兰登堡。'),
       g('S', 'Charles University (1348); St Vitus Cathedral.', '查理大学（1348年）；圣维特大教堂。'), g('B', 'Charles Bridge; Parler\'s workshop.', '查理大桥；帕尔勒工坊。'), g('B', 'Charles IV\'s Golden Bull; capital of the Empire.', '查理四世之金玺诏书；帝国首都。'), OC),
    CC(g('C', 'War devastation; church lands seized.', '战争破坏；没收教会土地。'), g('A', 'Hussite wagon forts beat five crusades.', '胡斯派车堡挫败五次十字军。'),
       g('B', 'Hus, Czech hymns and religious debate.', '胡斯、捷克圣歌与宗教辩论。'), g('B', 'Early handguns (píšťala) and war wagons.', '早期手铳与战车。'), g('D', 'No accepted king; estates and towns rule.', '无获承认之王；诸等级与城市统治。'), g('C', 'Utraquist reform of the church.', '饼酒同领派之教会改革。')),
    CC(OC, g('C', 'Civil wars among the estates.', '诸等级间之内战。'), OC, TC, g('C', 'Short reigns, regency and George\'s election.', '短暂在位、摄政与乔治之当选。'), g('B', 'Religious peace of two confessions.', '两教派之宗教和平。')),
    CC(g('B', 'Silver at Jáchymov from 1516.', '1516年起亚希莫夫之白银。'), g('C', 'Defended against Matthias Corvinus.', '抵御马加什·科尔温。'), g('B', 'Late Gothic: Vladislav Hall.', '晚期哥特式：弗拉迪斯拉夫大厅。'), TC,
       g('C', 'Estates dominant under absent kings.', '国王不在、诸等级主导。'), OC),
    CC(g('A', 'Jáchymov thalers; trade at Prague.', '亚希莫夫塔勒；布拉格贸易。'), g('B', 'Habsburg wars against the Turks.', '哈布斯堡之抗土战争。'),
       g('A', 'Rudolf II\'s Prague: Kepler, Brahe, artists.', '鲁道夫二世之布拉格：开普勒、布拉赫与艺术家。'), g('A', 'Kepler and Brahe at Prague.', '开普勒与布拉赫在布拉格。'),
       g('C', 'Habsburg kings and powerful estates.', '哈布斯堡诸王与强势诸等级。'), g('B', 'Letter of Majesty (1609) for toleration.', '宽容诏书（1609年）。')),
    CC(OC, g('C', 'Estates\' army beaten at White Mountain.', '诸等级之军败于白山。'), OC, TC, g('D', 'Revolutionary estates elect Frederick V.', '革命之诸等级选立腓特烈五世。'), g('C', 'Confessional war begins.', '教派战争开始。')),
    CC(g('C', 'War losses, then baroque recovery.', '战争损失，继以巴洛克时期之恢复。'), g('C', 'Habsburg armies; Silesia lost (1742).', '哈布斯堡军队；失去西里西亚（1742年）。'),
       g('B', 'Baroque Prague; Dientzenhofer churches.', '巴洛克布拉格；丁岑霍费尔之教堂。'), TC, g('C', 'Renewed Land Ordinance; absolutist rule.', '《更新领地法令》；专制统治。'),
       g('D', 'Protestants expelled; serfdom tightened.', '驱逐新教徒；农奴制加紧。'))]
RT[NOR] = [
    CC(g('B', 'Norican iron and gold traded to Rome.', '诺里库姆之铁与金售往罗马。'), g('C', 'Relied on Rome against the Cimbri.', '倚仗罗马抵御辛布里人。'), g('C', 'Celtic oppida; Magdalensberg.', '凯尔特人城寨；马格达伦斯山。'),
       g('B', 'Noric steel famous in Rome.', '诺里库姆钢闻名罗马。'), g('C', 'A tribal kingdom under kings.', '诸王治下之部族王国。'), OC),
    CC(g('B', 'Magdalensberg emporium with Roman traders.', '马格达伦斯山商埠与罗马商人。'), g('C', 'Repulsed the Boii; sent cavalry to Caesar.', '击退波伊人；遣骑兵援凯撒。'), g('C', 'Coinage with royal names.', '铸有王名之钱币。'),
       g('B', 'Noric steel famous in Rome.', '诺里库姆钢闻名罗马。'), g('C', 'Kings allied by marriage to Ariovistus.', '与阿里奥维斯图斯联姻之诸王。'), OC)]
RT[MAR] = [CC(LE, g('B', '70,000 foot and 4,000 horse, Roman-style.', '罗马式步兵七万、骑兵四千。'), LE, TC, g('B', 'Maroboduus\' royal rule, unusual among Germans.', '马罗博杜斯之王权，于日耳曼人中罕见。'), OC)]
RT[RUG] = [CC(g('C', 'Tribute from Noricum\'s Roman towns.', '诺里库姆罗马城镇之贡赋。'), g('D', 'Destroyed by Odoacer.', '为奥多亚克所灭。'), g('C', 'St Severinus\' Life records the court.', '《圣塞维里努斯传》记其宫廷。'), TC, g('C', 'Arian kings at Krems.', '克雷姆斯之阿里乌派诸王。'), OC)]
RT[THU] = [CC(LE, g('C', 'Defeated by the Franks and Saxons.', '为法兰克人与萨克森人所败。'), LE, TC, g('C', 'Kings allied by marriage to Theoderic.', '与狄奥多里克联姻之诸王。'), LE)]
RT[BAV] = [CC(OC, g('C', 'Conquered Carantania (772).', '征服卡兰塔尼亚（772年）。'), g('B', 'Monasteries founded: Kremsmünster, Innichen.', '创建修道院：克雷姆斯明斯特、因尼兴。'), TC, g('C', 'Agilolfing duke under Frankish claims.', '法兰克主张下之阿吉洛尔芬公爵。'), OC)]
RT[OB1] = [CC(g('C', 'Reric\'s emporium until 808.', '808年前之雷里克商埠。'), g('C', 'Beat the Saxons at Bornhöved (798).', '于博恩赫弗德击败萨克森人（798年）。'), LE, TC, g('C', 'Princes made and unmade by the Franks.', '由法兰克人立废之诸公。'), LE)]
RT[VEL] = [CC(LE, g('C', 'Warred on the Obotrites; submitted to Franks.', '与奥博德里特人交战；归顺法兰克人。'), LE, TC, g('D', 'Loose tribal kingship; heirs disputed.', '松散之部族王权；继承有争议。'), LE)]
OBG = g('C', 'Slav princes amid Saxon and Danish pressure.', '萨克森与丹麦压力下之斯拉夫诸公。')
RT[OB2] = [
    CC(g('C', 'Baltic trade; silver hoards.', '波罗的海贸易；白银窖藏。'), g('C', 'Burned Hamburg (983).', '焚毁汉堡（983年）。'), LE, TC, OBG, OC),
    CC(OC, g('C', 'Wars with the Saxon dukes.', '与萨克森公爵交战。'), LE, TC, OBG, OC),
    CC(OC, g('C', 'Gottschalk subdued Lutician tribes.', '戈特沙尔克征服柳蒂奇诸部。'), g('C', 'Missions and new bishoprics.', '传教与新主教区。'), TC, g('C', 'Gottschalk\'s Christian kingdom.', '戈特沙尔克之基督教王国。'), OC),
    CC(OC, g('C', 'Kruto raided Holstein.', '克鲁托劫掠荷尔斯泰因。'), g('C', 'Pagan reaction; Christian clergy expelled.', '异教反扑；驱逐基督教神职人员。'), TC, g('C', 'Kruto\'s pagan rule.', '克鲁托之异教统治。'), OC),
    CC(g('C', 'Lübeck founded; tribute from the Rani.', '建立吕贝克；拉尼人纳贡。'), g('C', 'Henry used Saxon allies.', '亨利借助萨克森盟友。'), OC, TC, g('B', 'Henry\'s kingdom, the Wends\' strongest.', '亨利之王国，文德人中最强。'), OC),
    CC(OC, g('C', 'Niklot held Dobin (1147).', '尼克洛特守住多宾（1147年）。'), g('C', 'Pagan cults; missions resisted.', '异教崇拜；抵制传教。'), TC, OBG, OC)]
RT[LUT] = [CC(LE, g('B', 'Beat the Germans (983); fought Poland.', '击败德意志人（983年）；与波兰作战。'), g('C', 'Rethra temple of Svarožič.', '雷特拉之斯瓦罗日奇神庙。'), TC, g('C', 'Assemblies of tribes, no prince.', '诸部族大会，无君主。'), LE)]
RSRC = {pid: W for pid in ALL}
RSRC.update({HRE: W + ';' + IMLADJOV, BOH: W + ';' + FRAUS, NOR: W + ';' + AEIOU_NOR})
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
