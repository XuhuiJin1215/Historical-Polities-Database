"""S287 — S3-G12-B3: Nubia to c. 1500 — the Kingdom of Kush (P00066), Nobatia (P00212), Makuria (P00283) and Alodia (P00248); the
Kingdom of Kerma added (S284 C004); the Blemmyes, the Beja kingdoms, the Banu Kanz, the Daju, Dotawo and al-Abwab tested (S284 C032,
C042, C047, C051, C052, C055). Standards v1.59.
Every ruler row checked against the English Wikipedia lists ("List of monarchs of Kush", "List of rulers of Makuria", "List of monarchs
of Kerma") and the infoboxes and texts of the king and kingdom articles, read in the built-in browser (2026-11-24), and against an
independent list: the Leipzig Egyptological Institute's "Chronologie Kuschitisch" and the Metropolitan Museum's "List of Rulers of
Ancient Sudan" for Kush; the History Files king lists for Nobatia, Makuria, Dotawo and Alodia; the Egyptian records (the Buhen stela of
Ka, the execration texts through Cooper's study) for Kerma. Most Nubian reigns are dated by generation: floruit rows in list order.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, three added polities (Kerma; D2 a the Blemmyan
kingdom; D3 a al-Abwab), a personal union (Moses of Makuria and Alodia), relations, crosswalk (Cliopatria v0.21, cloned 2026-11-24), one
depicted flag (Makuria, Book of Knowledge c. 1350) and ratings (rubric v2.1; no anchor in the batch). No administrations (W10: the land
passes from polity to polity; Egyptian Nubia under the New Kingdom and the Ptolemies is inside those polities).
PROPOSED 2026-11-24 (S287). Report notes/sessions/2026-11-24-S287-G12-B3.md. Template: changes/S286_G12_B2.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Kerma's start (S284 C004): 'a' c. 2000 BCE (Middle Kerma: Kush first named in Egyptian records under Senusret I, a fortified royal
     town; Early Kerma in the span note) | 'b' c. 2500 BCE (the screening's date, Early Kerma).
  D2 The Blemmyan kingdom in Lower Nubia, c. 394–450 (S284 C032): 'a' added (successive kings Tamal, Isemne, Degou, Phonen in their own
     Greek and Meroitic inscriptions and letters; Talmis taken 394; own war and treaty with Nobatia) | 'b' recorded i4 (Török: no
     centralised kingdom, several tribal "states").
  D3 Al-Abwab (S284 C055): 'a' added, 1268/69–c. 1367 (independent of Alodia, king Adur in dated Arabic records 1276–1292, own war and
     diplomacy with Makuria and the Mamluks; the span ends at the last record, foreign-records note v1.42) | 'b' recorded i1 (a province
     of Alodia whose relation to Soba after 1268 is unknown).
  D4 The order of the Twenty-fifth Dynasty kings: 'a' the traditional order Piye, Shabaka, Shebitku (UCL, the Met; the order on which
     the applied S286 events rest: Shabaka took Lower Egypt c. 712), certainty disputed | 'b' the revised order Piye, Shebitku, Shabaka
     (enwiki list and infoboxes, Leipzig; Payraudeau), with E06008 re-dated.
Run from the repo root:  python changes/S287_G12_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S287')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
KUSH, NOB, MAK, ALO = 'P00066', 'P00212', 'P00283', 'P00248'
NK, MAM, FAT, AKS, ROM, TUN, RAS = 'P00022', 'P00590', 'P00385', 'P00152', 'P00142', 'P00693', 'P00273'
TAG = ('S3-G12-B3 (S287): ', 'S3-G12-B3（S287）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI = 'circa'
KG, QU, RU = 'title.king', 'title.queen', 'title.ruler'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    KL=('enwiki_kush_monarchs_g12b3', 'English Wikipedia, "List of monarchs of Kush" (rendered tables: Middle Napatan, Late Napatan Phases I–IV, '
        'Meroitic), "Kingdom of Kush" (infobox and text), and the infoboxes of the linked king articles (Alara, Kashta, Piye, Shebitku, Shabaka, '
        'Taharqa, Tantamani, Harsiotef, Nastasen, Arakamani, Amanirenas, Natakamani, Teqorideamani) (read through the API in the built-in browser, S287)',
        'https://en.wikipedia.org/wiki/List_of_monarchs_of_Kush',
        'Middle Napatan period 780–656 BCE from Alara; Late Napatan 656–270 (burials at Napata; the capital moved to Meroë, infobox 591 BC); '
        'Meroitic period 270 BCE–350 CE (royal burials at Meroë from Arakamani). The list follows Emberling (2023) and puts Shebitku (716–702) '
        'before Shabaka (702–690); the infoboxes give Piye 744–714, Shebitku 714–705, Shabaka 705–690 (Payraudeau). Teqorideamani became king in '
        '249 (Philae graffito). The kingdom ended c. 350 (infobox; Aksumite capture of Meroë 330).'),
    MK=('enwiki_makuria_rulers_g12b3', 'English Wikipedia, "List of rulers of Makuria" (rendered table), "Makuria" (infobox and history), '
        '"Nobatia", "Alodia", "Dotawo", "Moses of Makuria", "David of Makuria", "Mashkouda", "Kudanbes", "Siti (king)", "Joel of Dotawo", '
        '"Silko", "Aburni", "Phonen", "Longinus (missionary)" (read through the API in the built-in browser, S287)',
        'https://en.wikipedia.org/wiki/List_of_rulers_of_Makuria',
        'Makuria formed in the 5th century, its court moving from Napata to Dongola in the late 5th century; converted c. 568 (Chalcedonian); '
        'annexed Nobatia in the 620s–640s; the Baqt with the Arabs 652; Miaphysite under Merkurios (697–c. 722); Kyriakos c. 747–768; Georgios I\'s '
        'embassy to Baghdad 835–836; Fatimid embassy of al-Aswani 969; Ayyubid war 1172–1175; Mamluk interventions from 1276; civil war 1365 and '
        'the court at Gebel Adda; Dotawo is the indigenous name of the same kingdom (scholarly consensus by 2022); last king Joel (fl. 1463–1484), '
        'perhaps Queen Gaua (c. 1520). Nobatia: founded c. 400, Silko\'s victory over the Blemmyes, converted 543, annexed by Makuria. Alodia: first '
        'mentioned 569, converted 580, capital Soba, kings Eusebius and Stephanos (Ibn Hawqal), David, Basil and Paul (12th century); Moses king of '
        'both kingdoms before 1186; al-Abwab independent from 1268/69; Soba fallen by c. 1500.'),
    KE=('enwiki_kerma_g12b3', 'English Wikipedia, "Kerma culture" (the Kingdom of Kerma), "List of monarchs of Kerma", "Buhen" (read through the API '
        'in the built-in browser, S287)', 'https://en.wikipedia.org/wiki/Kerma_culture',
        'Early Kerma 2500–2000 BC (a fortified village), Middle Kerma 2000–1750 (a fortified town of 3 ha), Classic Kerma 1750–1500 (25 ha, royal '
        'tumuli, the Western Deffufa); the Egyptian forts of Lower Nubia taken in the Second Intermediate Period; Thutmose I destroyed Kerma and '
        'annexed Nubia c. 1504 BC. Rulers in the execration texts: Kaa (c. 1900), Teriahi (c. 1880), Awawa (c. 1870), Utatrerses (c. 1850); Nedjeh on '
        'a Buhen stela.'),
    NB=('enwiki_nubia_tests_g12b3', 'English Wikipedia, "Blemmyes", "Kingdom of al-Abwab", "Banu Kanz", "Beja kingdoms", "Daju kingdom" (full '
        'text through the API in the built-in browser, S287)', 'https://en.wikipedia.org/wiki/Kingdom_of_al-Abwab',
        'The Blemmyes occupied Lower Nubia by the late 4th century and had kings (Tamal, Isemne, Degou, Phonen c. 450, Pokatimne, Kharakhen, '
        'Barakhia) with phylarchs under them, capital Kalabsha (Talmis); Török doubts one centralised kingdom. Al-Abwab, Alodia\'s northern '
        'province, independent from 1268/69; King Adur 1276–1292; last mentioned 1367. Banu Kanz: Fatimid frontier emirs of Aswan from 1006 under '
        'the governor of Qus; driven into Maris 1174; Kanz al-Dawla king of Makuria 1318–1328; displaced by the Hawwara c. 1412. Beja kingdoms: six '
        'named by al-Yaqubi (9th century). Daju: known from later oral traditions and Arab notices from 1154.'),
    LZ=('leipzig_kush_chronology', 'Universität Leipzig, Ägyptologisches Institut, "2 – Chronologie Kuschitisch" (PDF; web fetch, S287)',
        'https://www.gko.uni-leipzig.de/fileadmin/Fakult%C3%A4t_GKR/%C3%84gyptologisches_Institut/Dokumente/2_-_Chronologie_Kuschitisch.pdf',
        'Independent list for Kush: Alara −776 to −756; Kaschta −756 to −744; Piye −744 to −714; Schebitku −714 to −705; Schabaka −704 to −690; '
        'Taharqa −690 to −664; Tanutamun −664 to −655; the Napatan kings by century (Aspelta early 6th, Harsijotef early 4th, Nastaseñ c. −350, '
        'the "Neo-Ramessides" Aktisanes, Aryamani, Arikepiankhiqo); Sabrakamani 2nd third of the 3rd century; the Meroitic kings by century '
        '(Teqoridemani from 248/9, Yesebokheamani end of the 3rd century).'),
    MT=('met_rulers_ancient_sudan', 'The Metropolitan Museum of Art, Heilbrunn Timeline of Art History, "List of Rulers of Ancient Sudan" (web fetch, '
        'S287)', 'https://www.metmuseum.org/toah/hd/sudan/hd_sudan.htm',
        'Independent list for Kush in the traditional order: Alara 785–760, Kashta 760–747, Piye 747–712, Shabaqo 712–698, Shebitqo 698–690, '
        'Taharqo 690–664, Tanwetamani 664–653, Atlanersa 653–643, Senkamanisken 643–623, Anlaman 623–593, Aspelta 593–568, Irike-Amanote 425–400, '
        'Harsiyotf 400–365, Nastasen 320–310; Arkamani 275–250, Arnekhamani 225–175, Shanakdakheto 170–150, Taneyidamani 100–75, Teriteqas '
        '50–1 BC, Amanitore 1–50 AD.'),
    HF=('historyfiles_nubia', 'The History Files, "Kingdoms of Nubia" (AfricaSudan.htm: Nobatia and Makuria), "Kingdom of Dotawo" '
        '(AfricaSudanDotawo.htm), "Kingdom of Alodia" (AfricaSudanAlodia.htm) (web fetch, S287)',
        'https://www.historyfiles.co.uk/KingListsAfrica/AfricaSudan.htm',
        'Independent (secondary) lists: Nobatia c. 350–c. 590 (Silko fl. c. 536–555, Eirpanome c. 559–c. 590, Tokiltoeton fl. 574/577); Makuria '
        '(an older reconstruction: Qalidurut 651–652, Merkurios c. 697–c. 722, Zacharias III c. 822–c. 854, Georgios I c. 872–892, Georgios IV 1130–1171, '
        'Moise Georgios 1171–1210, David 1268–1276, Shakanda 1276–c. 1277, Barak 1279–1286, Samamun 1286–1293, Amai 1304–1305, Kudanbes 1305–1312, '
        'Kanz al-Dawla 1320–1323 and 1323–?); Dotawo (Moses George fl. c. 1144 … Siti fl. c. 1334, Nasr fl. c. 1397, Djoel fl. c. 1484); Alodia '
        'c. 570–c. 1480 (an unnamed king fl. 580, Eusebius c. 943–958, Stephen c. 958–969, Ador fl. c. 1270).'),
    BK=('buhen_stela_ka', 'Stela of the official Ka from Buhen, Kerma Classique / Seventeenth Dynasty (British Museum Sudan exhibition, '
        'ancient-egypt.co.uk; search extract, S287)', 'https://www.ancient-egypt.co.uk/bm_egyptian/pages/bm%20sudan%20exhibition,%20jan-05%20085.htm',
        '"I was a valiant servant of the ruler of Kush. I washed my feet in the waters of Kush in the following of the ruler Nedjeh": Buhen and '
        'the fortresses of Wawat were occupied by Kush, and their Egyptian officials served its ruler.'),
    CO=('cooper_kerma_rulers', 'J. Cooper, on the rulers of Kush in the Egyptian execration texts and the Eastern Desert inscriptions '
        '(austriaca.at, Austrian Academy of Sciences; search extract, S287)', 'https://austriaca.at/0xc1aa5576%200x003a4408.pdf',
        'The rulers of Kush and their Egyptian administrators at Buhen in the late Middle Kingdom and Second Intermediate Period (Kerma moyen); '
        'the ruler of Kush Teriahi of the execration texts recorded in the Eastern Desert. Independent source for the Kerma kings.'),
    HD=('mittsag_blemmyes', 'Article on the Blemmyes in Late Antique Nubia, Der Antike Sudan (MittSAG), journals.ub.uni-heidelberg.de (search extract, '
        'S287)', 'https://journals.ub.uni-heidelberg.de/index.php/mittsag/article/view/85851/80226',
        'In 394 Epiphanius of Salamis described the Blemmyes as having taken Talmis (Kalabsha) and its neighbourhood with the emerald mines; '
        '"the power of the Blemmyan king extended from the Phoinikon (el-Laqeita), through Khiris, Taphis (Taifa), Talmis (Kalabsha) to Prima '
        '(Qasr Ibrim)"; the Mandulis temple inscriptions at Kalabsha. Independent source for D2.'),
    AB=('academia_al_abwab', 'Article on al-Abwab as the border of Makuria and Alodia in the Arabic sources (academia.edu 3222060; search extract, S287)', 'https://www.academia.edu/3222060',
        'Al-Abwab described in the Arabic sources as a district of Alodia with its own ruler, the northern province of Alodia, and an independent '
        'kingdom; a refuge for Makurian kings fleeing the Mamluks, who were sometimes handed over. Independent source for D3.'),
    BC=('bmcr_2015_01_31_obluski', 'Bryn Mawr Classical Review 2015.01.31, review of A. Obłuski, The Rise of Nobadia (2014) (search extract, S287)',
        'https://bmcr.brynmawr.edu/?p=36700',
        '"There is no political gap between Meroe and the three new kingdoms"; "lacking population figures for medieval Nubia, Obłuski uses '
        'settlement area instead". Basis for the statement that every Nubian population figure here is a rough estimate.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRCK = ';'.join((W, KL, LZ, MT))
SRCM = ';'.join((W, MK, HF))
SRCE = ';'.join((W, KE, BK, CO))
SRCB = ';'.join((W, NB, HD))
SRCA = ';'.join((W, NB, MK, AB))
POPS = ';'.join((W, BC))

# ------------------------------------------------------------------ vocabulary: places, languages, ethnic groups
for pid_, f_ in [('place.kerma', dict(en='Kerma', zh='克尔玛', note_en='Capital of the kingdom of Kush of the Kerma culture, with the Western Deffufa and the royal tumuli',
                                      note_zh='克尔玛文化之库施王国都城，有西德富法与王室墓冢', modern_en='Kerma', modern_zh='克尔玛', lat='19.6008', lon='30.4097', wikidata='Q1107569')),
                 ('place.meroe', dict(en='Meroë', zh='麦罗埃', note_en='Royal city of Kush from the 6th century BCE and its burial place from c. 270 BCE',
                                      note_zh='前6世纪起库施之王城，约前270年起为其王陵所在', modern_en='Begarawiyah', modern_zh='贝加拉维亚', lat='16.9333', lon='33.7264', wikidata='Q5780')),
                 ('place.gebel_adda', dict(en='Gebel Adda', zh='盖贝勒阿达', note_en='Daw, the seat of the kings of Dotawo after 1365; now under Lake Nasser',
                                           note_zh='道，1365年后多塔沃诸王之驻地；今没于纳赛尔湖', modern_en='Gebel Adda (Lake Nasser)', modern_zh='盖贝勒阿达（纳赛尔湖）',
                                           lat='22.2971', lon='31.6369', wikidata='Q1496812')),
                 ('place.talmis', dict(en='Talmis', zh='塔尔米斯', note_en='Kalabsha in Lower Nubia, the temple of Mandulis and seat of the Blemmyan kings (hand point at the old site)',
                                       note_zh='下努比亚之卡拉布沙，曼杜利斯神庙所在，布伦米诸王之驻地（旧址手定坐标）', modern_en='Kalabsha (flooded; temple moved to New Kalabsha)',
                                       modern_zh='卡拉布沙（已淹没；神庙迁至新卡拉布沙）', lat='23.55', lon='32.87'))]:
    d.add_term('places', id=pid_, country='EGY' if pid_ in ('place.gebel_adda', 'place.talmis') else 'SDN', source=W, **f_)
for pid_, f_ in [('place.napata', dict(lat='18.53', lon='31.84', wikidata='Q743282', modern_en='Karima (Jebel Barkal)', modern_zh='卡里迈（博尔戈尔山）',
                                       note_en='Royal city of Kush at Jebel Barkal, seat of the kings to the 6th century BCE and their coronation and burial place',
                                       note_zh='库施王城，位于博尔戈尔山，至前6世纪为诸王驻地，亦为其加冕与葬地')),
                 ('place.faras', dict(lat='22.2', lon='31.4666', wikidata='Q584387', modern_en='Faras (flooded, near the Sudan–Egypt border)', modern_zh='法拉斯（已淹没，近苏丹—埃及边界）',
                                      note_en='Pakhoras, capital of Nobatia and later seat of the eparch of Nobatia', note_zh='帕霍拉斯，诺巴提亚都城，后为诺巴提亚总督驻地')),
                 ('place.old_dongola', dict(lat='18.2231', lon='30.7439', wikidata='Q433112', modern_en='Old Dongola', modern_zh='旧栋古拉',
                                            note_en='Dongola, capital of Makuria from the late 5th century to 1365', note_zh='栋古拉，5世纪末至1365年马库里亚之都城')),
                 ('place.soba', dict(lat='15.53', lon='32.68', modern_en='Soba East, near Khartoum', modern_zh='喀土穆附近之东索巴',
                                     note_en='Capital of Alodia on the Blue Nile (hand point)', note_zh='阿勒底亚都城，位于青尼罗河畔（手定坐标）'))]:
    d.set_term('places', pid_, source=W, reason='coordinates, modern name and note checked (S287)', **f_)
d.add_term('languages', id='lang.meroitic', en='Meroitic', zh='麦罗埃语', note_en='The language of Kush, written in the Meroitic hieroglyphic and cursive scripts from the 2nd century BCE; '
           'classification debated (Eastern Sudanic proposed)', note_zh='库施之语言，前2世纪起以麦罗埃象形与草书文字书写；归属有争议（或谓东苏丹语支）', level='language',
           iso639_3='xmr', glottocode='mero1237', source=W)
d.add_term('languages', id='lang.beja', en='Beja', zh='贝扎语', parent='lang.cushitic', note_en='Cushitic language of the Eastern Desert; Blemmyan is taken as an early form of it (Rilly)',
           note_zh='东部沙漠之库希特语；布伦米语视为其早期形式（里利）', level='language', iso639_3='bej', glottocode='beja1238', source=W)
d.add_term('ethnic_groups', id='eth.blemmyes', en='Blemmyes', zh='布伦米人', note_en='Nomadic people of the Eastern Desert between the Nile and the Red Sea, generally identified as ancestors of the Beja',
           note_zh='尼罗河与红海间东部沙漠之游牧民族，一般认为是贝扎人之祖先', level='people', source=W)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        r = short
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 1. labels, spans, fields
assert [(s['start'], s['end']) for s in d.spans(KUSH)] == [('-780', '350')]
assert [(s['start'], s['end']) for s in d.spans(NOB)] == [('400', '650')]
assert [(s['start'], s['end']) for s in d.spans(MAK)] == [('450', '1500')]
assert [(s['start'], s['end']) for s in d.spans(ALO)] == [('550', '1500')]
d.set_polity(KUSH, source=SRCK, enwiki='Kingdom of Kush', wikidata='Q241790', present_day_codes='SDN;EGY')
d.set_polity(NOB, source=SRCM, enwiki='Nobatia', wikidata='Q568523', present_day_codes='SDN;EGY')
d.set_polity(MAK, source=SRCM, enwiki='Makuria', wikidata='Q829356', present_day_codes='SDN;EGY', founder_en='', founder_zh='')
d.set_polity(ALO, source=SRCM, enwiki='Alodia', wikidata='Q449639', founder_en='', founder_zh='')
d.set_span(KUSH, 1, start_precision=CI, end_precision=CI, certainty=PR, source=SRCK,
           note_en=TAG[0] + 'The Kingdom of Kush from Alara (c. 780 BCE), the earliest named king, whom his successors honoured as the dynasty\'s '
           'founder; the unnamed Napatan chiefs of the El-Kurru tombs (c. 1070–780, the "Early Napatan period") came before him and are not counted, '
           'as no ruler is named. Kashta took Upper Egypt and Piye and his successors ruled all Egypt as its Twenty-fifth Dynasty (c. 730–656) from '
           'Napata and Memphis; after the loss of Egypt the kings resided at Napata and from the 6th century at Meroë (burials there from c. 270). '
           'One kingdom throughout under one royal house and its kin (succession passed through brothers and the female line, and several Meroitic '
           'rulers had non-royal fathers): no Ph2 house changes are recorded. Ends with the kingdom\'s collapse in the mid-4th century CE, when the '
           'Nubians had overrun the Nile valley and Aksum campaigned to the Atbara (the Ezana stone); Nobatia, Makuria and Alodia followed. Reigns '
           'after Aspelta are dated by generation (floruit rows).',
           note_zh=TAG[1] + '库施王国，自阿拉拉（约前780年）起；阿拉拉为最早具名之王，后继者尊为王朝始祖；其前埃尔库鲁墓地之无名纳帕塔首领（约前1070—前780年，“早期纳帕塔时期”）'
           '无具名统治者，不计入。卡施塔取得上埃及，皮耶及其后继者以埃及第二十五王朝统治全埃及（约前730—前656年），居纳帕塔与孟菲斯；失埃及后诸王居纳帕塔，前6世纪起居麦罗埃'
           '（约前270年起葬于此）。始终为同一王室及其亲族之王国（王位经兄弟与母系相传，若干麦罗埃统治者之父非王族）：无可记之Ph2王室更替。以4世纪中叶王国瓦解终：时努比亚人已遍据'
           '尼罗河谷，阿克苏姆远征至阿特巴拉河（埃扎纳碑）；其后为诺巴提亚、马库里亚与阿勒底亚。阿斯佩尔塔以后之在位年代按世代推定（可考年份行）。')
d.set_span(NOB, 1, end='630', start_precision=CI, end_precision=CI, certainty=DI, source=SRCM,
           note_en=TAG[0] + 'Nobatia (Nobadia) in Lower Nubia, formed in the former Meroitic province of Akine around 400 (the Ballana culture, with royal '
           'tombs at Qustul and Ballana; "no political gap between Meroe and the three new kingdoms", Obłuski). Its kings Silko and Aburni defeated '
           'the Blemmyes (c. 450) and took Talmis; the capital was Pakhoras (Faras). Converted to Miaphysite Christianity in 543. Annexed by Makuria '
           'under unknown circumstances, most likely in the 620s–640s after the Sasanian occupation of Egypt (the Arab sources of 641–652 know only one '
           'Christian state; Nobatia was annexed by 707 at the latest): the end is put c. 630 (S34: 650, century). Thereafter the eparchate of Nobatia '
           'inside Makuria. Dates disputed.',
           note_zh=TAG[1] + '下努比亚之诺巴提亚（诺巴迪亚），约400年形成于麦罗埃旧阿基内省（巴拉纳文化，库斯图尔与巴拉纳有王陵；“麦罗埃与三新王国之间并无政治断层”，奥布乌斯基）。'
           '其王西尔科与阿布尔尼击败布伦米人（约450年），取塔尔米斯；都帕霍拉斯（法拉斯）。543年改宗基督一性论。为马库里亚所兼并，详情不明，最可能在萨珊占领埃及之后之620—640年代'
           '（641—652年之阿拉伯史料仅知一基督教国家；至迟707年已被兼并）：止年定为约630年（S34：650年，世纪精度）。此后为马库里亚境内之诺巴提亚总督辖区。年代有争议。')
d.set_span(MAK, 1, start_precision='century', end_precision=CI, certainty=DI, source=SRCM,
           note_en=TAG[0] + 'Makuria (al-Muqurra; in its own documents Dotawo), the Nubian kingdom between the Third Cataract and the great bend, formed in '
           'the 5th century from the Napatan region after the fall of Kush; its court moved from Napata to the new fortress of Dongola in the late 5th '
           'century. Converted c. 568 (Chalcedonian, Miaphysite from Merkurios c. 700); annexed Nobatia (c. 630); repelled the Arabs at Dongola and '
           'made the Baqt (652). Nobatia stayed an eparchate under it; the king Moses ruled Alodia too in personal union (before 1186). From 1276 the '
           'Mamluk sultans repeatedly installed or removed kings, but always princes of the house (Mashkouda, Barshanbu, Kanz ad-Dawla through the '
           'female line), and the kingdom kept its own administration: the Rus model (S30), so no break; Kanz ad-Dawla of the Banu Kanz reigned '
           '1318–1328 as king. After the civil war of 1365 the court moved to Daw (Gebel Adda) and the kingdom held Lower Nubia (capital lost, territory '
           'held: not a gap, §3.3a); "Dotawo" is the kingdom\'s own name throughout (S287: tested, the same polity). Last known king Joel (fl. '
           '1463–1484); Qaitbay\'s Mamluks probably took Lower Nubia before 1496 and the Funj held Dongola by 1504, so the end is put c. 1500 (Queen '
           'Gaua, c. 1520 in de Barros, and the 17th-century Qasqash are noted, not counted). Dates disputed.',
           note_zh=TAG[1] + '马库里亚（穆古拉；其自身文书称多塔沃），介于第三瀑布与尼罗河大弯之间之努比亚王国，库施衰亡后于5世纪自纳帕塔地区形成；5世纪末朝廷自纳帕塔迁至新建之栋古拉'
           '堡。约568年改宗（迦克墩派，约700年墨库里奥斯起为一性论）；兼并诺巴提亚（约630年）；于栋古拉击退阿拉伯人并订立《巴克特》（652年）。诺巴提亚为其下之总督辖区；国王摩西'
           '兼领阿勒底亚（1186年前），为共主邦联。1276年起马穆鲁克苏丹屡次废立国王，然所立皆王室成员（马什库达、巴尔尚布、经母系之坎兹·道拉），王国保有自身行政：依罗斯模式'
           '（S30），不构成中断；巴努坎兹之坎兹·道拉于1318—1328年为王。1365年内战后朝廷迁道（盖贝勒阿达），王国据下努比亚（失都而据地，不构成中断，§3.3a）；“多塔沃”始终为'
           '王国之自称（S287：经检验，为同一政体）。末位可考之王约埃尔（约1463—1484年）；盖特贝之马穆鲁克或于1496年前取下努比亚，丰吉人1504年已据栋古拉，故止年定为约1500年'
           '（德巴罗斯所记约1520年之女王高娃与17世纪之卡斯卡斯仅记于此，不计入）。年代有争议。')
d.set_span(ALO, 1, start_precision=CI, end_precision=CI, certainty=DI, source=SRCM,
           note_en=TAG[0] + 'Alodia (Alwa) on the Blue and White Nile with its capital at Soba, formed after the fall of Kush from regional centres (the '
           'El-Hobagi tumuli); its formation was complete by the mid-6th century and John of Ephesus first names it in 569, when its king asked for '
           'a bishop; converted in 580 by Longinus. Its peak in the 9th–12th centuries (al-Yaqubi, Ibn Hawqal, al-Aswani: larger and stronger than '
           'Makuria); kings named by Ibn Hawqal (Eusebius, Stephanos) and in 12th-century letters (Basil, Paul); Moses ruled it with Makuria (before '
           '1186). Declined from the 12th century (the Damadim invasion of 1220); its northern province al-Abwab was an independent kingdom from '
           '1268/69 (S287 D3 a); Arab tribes settled the Gezira and Butana in the 14th–15th centuries. Soba had fallen to the Arabs of Abdallah '
           'Jammah or the Funj by c. 1500, the end. The legacy founder "Eirpanome" was a king of Nobatia (the Dendur inscription), not of Alodia, and '
           'is removed; no founder is known. Dates disputed.',
           note_zh=TAG[1] + '青、白尼罗河上之阿勒底亚（阿尔瓦），都索巴，库施衰亡后由地区中心（埃尔霍巴吉墓冢）形成；6世纪中叶已成形，以弗所之约翰于569年首次提及，时其王请派主教；'
           '580年由隆吉努斯使之改宗。9—12世纪为其盛期（雅古比、伊本·豪卡勒、阿斯瓦尼：大于且强于马库里亚）；伊本·豪卡勒记其王（优西比乌、斯蒂法诺斯），12世纪书信记其王'
           '（巴西尔、保罗）；摩西兼领本国与马库里亚（1186年前）。12世纪起衰落（1220年达马迪姆入侵）；其北部阿布瓦卜省自1268/69年起为独立王国（S287 D3 a）；14—15世纪阿拉伯部落'
           '定居杰济拉与布塔纳。约1500年索巴已陷于阿卜杜拉·贾马之阿拉伯人或丰吉人，为其终。旧数据之开国者“埃尔帕诺梅”为诺巴提亚之王（丹铎铭文），非阿勒底亚之王，删去；开国者不详。'
           '年代有争议。')

# ------------------------------------------------------------------ 1b. added polities: Kerma (S284 C004, D1 a), the Blemmyan kingdom (D2 a), al-Abwab (D3 a)
KER = d.add_polity(
    fields=dict(name_en='Kingdom of Kerma', name_zh='克尔玛王国', region_id='reg.north_africa', present_day_codes='SDN;EGY', founder_en='', founder_zh='',
                evidence_tier='A', enwiki='Kerma culture', wikidata='Q1739282'),
    spans=[dict(start=-2000, end=-1504, start_precision=CI, end_precision=CI, certainty=DI, source=SRCE,
                note_en=TAG[0] + 'The kingdom of Kush centred on Kerma at the Third Cataract (S284 C004, D1 a). The town grew from the fortified village of '
                'Early Kerma (c. 2500–2000, in this note only: no ruler and no record of a state) into a walled royal town in Middle Kerma (from c. 2000), '
                'when Egyptian records first name Kush (under Senusret I) and the execration texts name its rulers Kaa, Teriahi, Awawa and Utatrerses '
                '(c. 1900–1850). Against the Egyptian fortresses at the Second Cataract it held Upper Nubia; in Classic Kerma (from c. 1750) the town '
                'reached 25 ha with the Western Deffufa and royal tumuli of hundreds of sacrifices, absorbed the kingdom of Sai, took the fortresses of '
                'Lower Nubia (the ruler Nedjeh served by the Egyptian officials of Buhen) and raided Upper Egypt (the tomb of Sobeknakht at Elkab), allied '
                'with the Hyksos. Ends with Thutmose I\'s conquest (c. 1504). Evidence tier A (I4 v1.24): the execration texts name its rulers within the '
                'first half of its years (midpoint 1750). Dates disputed.',
                note_zh=TAG[1] + '以第三瀑布之克尔玛为中心之库施王国（S284 C004，D1 a）。城自早期克尔玛之设防村落（约前2500—前2000年，仅记于此：无统治者亦无国家之记载）发展为中期'
                '克尔玛之有城墙王城（约前2000年起），时埃及记载首次称库施（塞索斯特里斯一世时），诅咒文书记其统治者卡阿、特里阿希、阿瓦瓦与乌塔特雷尔塞斯（约前1900—前1850年）。'
                '与第二瀑布之埃及要塞对峙而据上努比亚；古典克尔玛期（约前1750年起）城达25公顷，有西德富法与殉葬数百人之王室墓冢，并吞赛伊王国，取下努比亚诸要塞（布亨之埃及官员'
                '事其统治者内杰赫），袭掠上埃及（埃尔卡布之索贝克纳赫特墓），与希克索斯结盟。以图特摩斯一世之征服（约前1504年）终。证据等级A（I4 v1.24）：诅咒文书于其前半期'
                '（中点前1750年）已记其统治者。年代有争议。')],
    phases=[P(-2000, -1860, 'The Middle Kerma kingdom', '中期克尔玛王国',
              'From the rise of the walled royal town (c. 2000): Kush first named in Egyptian records, the Egyptian forts of Senusret I in Lower Nubia, '
              'the rulers of the execration texts, until Senusret III\'s frontier at Semna (c. 1860).',
              '自有城墙王城兴起（约前2000年）起：埃及记载首称库施，塞索斯特里斯一世于下努比亚筑堡，诅咒文书所记诸统治者，至塞索斯特里斯三世立塞姆纳边界（约前1860年）止。'),
            P(-1860, -1650, 'Kerma against the Egyptian frontier', '与埃及边界对峙之克尔玛',
              'From Senusret III\'s conquest of Lower Nubia to Semna (c. 1860; Ph3: the frontier fixed against Kush): trade through the forts, the growth of '
              'Kerma and its absorption of Sai, until Kush took the forts of Lower Nubia (c. 1650).',
              '自塞索斯特里斯三世征服下努比亚至塞姆纳（约前1860年；Ph3：针对库施之边界确立）起：经要塞之贸易，克尔玛之成长并吞赛伊，至库施取得下努比亚诸要塞（约前1650年）止。',
              long_=('no datable turning point between Senusret III\'s frontier and Kush\'s taking of the forts; the Classic Kerma period (from c. 1750) is an archaeological, not a political, division', '塞索斯特里斯三世之边界与库施取得诸要塞之间无可定年之转折；古典克尔玛期（约前1750年起）为考古分期而非政治分期')),
            P(-1650, -1504, 'Classic Kerma: Kush from Elephantine to the Fourth Cataract', '古典克尔玛：自象岛至第四瀑布之库施',
              'From the occupation of the Lower Nubian fortresses (c. 1650; Ph3: territorial expansion): Nedjeh served by the Egyptians of Buhen, the '
              'raid into Upper Egypt, the alliance with the Hyksos, the great tumuli and the Western Deffufa, until Thutmose I destroyed Kerma (c. 1504).',
              '自占领下努比亚诸要塞（约前1650年；Ph3：领土扩张）起：布亨之埃及人事内杰赫，袭掠上埃及，与希克索斯结盟，巨型墓冢与西德富法，至图特摩斯一世毁克尔玛（约前1504年）止。')],
    ratings={}, source=SRCE, reason_en='S284 C004 added (D1 a: from c. 2000); rulers in the execration texts and the Buhen stela')
BLE = d.add_polity(
    fields=dict(name_en='Blemmyan kingdom of Lower Nubia', name_zh='下努比亚布伦米王国', region_id='reg.north_africa', present_day_codes='EGY;SDN',
                founder_en='', founder_zh='', evidence_tier='A', enwiki='Blemmyes', wikidata='Q934374'),
    spans=[dict(start=394, end=450, start_precision=CI, end_precision=CI, certainty=DI, source=SRCB,
                note_en=TAG[0] + 'The kingdom of the Blemmyes in Lower Nubia (S284 C032, D2 a). The Blemmyes of the Eastern Desert, who had raided the '
                'Thebaid since the 3rd century and received a Roman stipend under Diocletian\'s settlement (298), took Talmis (Kalabsha) and its '
                'neighbourhood with the emerald mines by 394 (Epiphanius); their king\'s power reached from the Phoinikon through Taphis and Talmis to '
                'Prima (Qasr Ibrim). Successive kings — Tamal, Isemne, Degou and Phonen — appear in their own Greek and Meroitic inscriptions at Kalabsha '
                'and in letters, with phylarchs of the tribes under them, court officials and scribes, and they taxed and granted exemptions. Ends when the '
                'Nobatian kings Silko and Aburni drove them from the Nile valley (c. 450; Phonen\'s letter to Aburni asks in vain for the lost lands). '
                'Török doubts one centralised kingdom ("several tribal states"); the succession of kings at Talmis passes the I4 reading of two successive '
                'rulers (S184 R3 a). Later Blemmyan kings in the Thebaid (Kharakhen, Barakhia, early 6th century) are outside the span. Evidence tier A '
                '(I4 v1.24). Dates disputed.',
                note_zh=TAG[1] + '下努比亚之布伦米王国（S284 C032，D2 a）。东部沙漠之布伦米人自3世纪起袭掠底比斯地区，于戴克里先之安排（298年）下受罗马年金，394年前已取塔尔米斯'
                '（卡拉布沙）及其周边与祖母绿矿（伊皮法尼乌斯）；其王之权力自弗尼孔经塔菲斯、塔尔米斯至普里马（伊布里姆堡）。相继诸王——塔马尔、伊塞姆内、德古与弗嫩——见于其自身'
                '在卡拉布沙之希腊文与麦罗埃文铭文及书信，其下有各部族之部落长、廷臣与书吏，并征税、免税。以诺巴提亚王西尔科与阿布尔尼将其逐出尼罗河谷（约450年）终；弗嫩致阿布尔尼'
                '之信徒然求还失地。托洛克疑其并非统一王国（“数个部落国家”）；塔尔米斯诸王相继，合于相继二王之I4读法（S184 R3 a）。底比斯地区之后期布伦米王（哈拉亨、巴拉基亚，6世纪初）'
                '在本政体年代之外。证据等级A（I4 v1.24）。年代有争议。')],
    phases=[P(394, 450, 'The Blemmyan kings at Talmis', '塔尔米斯之布伦米诸王',
              'From the taking of Talmis (by 394): the kings and phylarchs at Kalabsha, the temples of Mandulis and Isis of Philae, the wars with the '
              'Nobatae, until Silko and Aburni drove them out (c. 450).', '自取塔尔米斯（394年前）起：卡拉布沙之诸王与部落长，曼杜利斯与菲莱伊西斯神庙，与诺巴泰人之战，'
              '至西尔科与阿布尔尼将其逐出（约450年）止。')],
    ratings={}, source=SRCB, reason_en='D2 a (S287): S284 C032 tested; successive kings in their own inscriptions, own war with Nobatia')
ABW = d.add_polity(
    fields=dict(name_en='Kingdom of al-Abwab', name_zh='阿布瓦卜王国', region_id='reg.north_africa', present_day_codes='SDN', founder_en='', founder_zh='',
                evidence_tier='A', enwiki='Kingdom of al-Abwab', wikidata='Q424856'),
    spans=[dict(start=1268, end=1367, start_precision=CI, end_precision=CI, certainty=DI, source=SRCA,
                note_en=TAG[0] + 'Al-Abwab ("the Gates"), the northernmost province of Alodia between Abu Hamad and the Atbara, governed under the Alodian '
                'king by an appointed official, appears as an independent kingdom from 1268/69, when David of Makuria banished his uncle Murtashkara\'s sons '
                'there (S284 C055, D3 a). Its king Adur, in Mamluk sources dated 1276, 1286, 1290 and 1292, defeated and handed over David to Baybars (1276), '
                'sent embassies with an elephant and a giraffe, warred on the Makurian claimant Any and on a king of the south; another king handed over '
                'Kudanbes (1316) and supplied a Mamluk army (1317). The span runs from the first to the last record (1367: Arab shaykhs residing in al-Abwab), '
                'as the foreign-records note (v1.42) directs; Christian pottery suggests that the kingdom lasted into the 15th century, and the Funj held the '
                'region under Amara Dunqas (1504–1533/34). Evidence tier A (I4 v1.24). Dates disputed.',
                note_zh=TAG[1] + '阿布瓦卜（“诸门”），阿勒底亚最北之省，介于阿布哈迈德与阿特巴拉河之间，由阿勒底亚王委派之官员治理；1268/69年起以独立王国出现，时马库里亚之大卫流放其舅'
                '穆尔塔什卡拉之诸子于此（S284 C055，D3 a）。其王阿杜尔见于马穆鲁克史料之1276、1286、1290与1292年，击败大卫并将其交予拜巴尔斯（1276年），遣使献象与长颈鹿，征讨马库里亚'
                '之觊觎者阿尼及南方一王；另一王交出库丹贝斯（1316年）并供给马穆鲁克军（1317年）。依外国记载注（v1.42），年代自最早至最晚之记载（1367年：阿拉伯酋长居于阿布瓦卜）；'
                '基督教陶器显示王国或延至15世纪，阿马拉·敦卡斯（1504—1533/34年）时其地归丰吉。证据等级A（I4 v1.24）。年代有争议。')],
    phases=[P(1268, 1367, 'The kingdom of al-Abwab', '阿布瓦卜王国',
              'From the secession from Alodia (1268/69): Adur\'s alliance with the Mamluks against Makuria, the refuge and surrender of the Makurian kings, '
              'the Mamluk army of 1317, the Arab migration, until the last record (1367).', '自脱离阿勒底亚（1268/69年）起：阿杜尔与马穆鲁克结盟对抗马库里亚，马库里亚诸王之避难与被交出，'
              '1317年之马穆鲁克军，阿拉伯人迁入，至最后之记载（1367年）止。')],
    ratings={}, source=SRCA, reason_en='D3 a (S287): S284 C055 tested; king Adur in dated Arabic records 1276–1292, own war and diplomacy')
NEW = (KER, BLE, ABW)
ALL = (KUSH, NOB, MAK, ALO, KER, BLE, ABW)
SRC = {KUSH: SRCK, NOB: SRCM, MAK: SRCM, ALO: SRCM, KER: SRCE, BLE: SRCB, ABW: SRCA}

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[KUSH] = d.rephase(KUSH, [
    P(-780, -730, 'The Napatan kingdom of Alara and Kashta', '阿拉拉与卡施塔之纳帕塔王国',
      'From Alara (c. 780): the unification of Kush around Napata and the cult of Amun of Jebel Barkal, Kashta\'s claim to Upper Egypt and his '
      'daughter Amenirdis at Thebes, Piye\'s accession (c. 747), until the Kushite takeover of Thebes (c. 730).',
      '自阿拉拉（约前780年）起：以纳帕塔与博尔戈尔山阿蒙崇拜统一库施，卡施塔主张上埃及并以其女阿蒙尼尔迪斯立于底比斯，皮耶即位（约前747年），至库施人取得底比斯（约前730年）止。'),
    P(-730, -712, 'Piye\'s overlordship of Egypt', '皮耶对埃及之宗主统治',
      'From the takeover of Thebes (c. 730; Ph3: Upper Egypt added): Piye\'s campaign against Tefnakht\'s coalition and the submission of the northern '
      'kings and chiefs (728), who kept their towns as vassals, until Shabaka took Lower Egypt (c. 712).',
      '自取得底比斯（约前730年；Ph3：并入上埃及）起：皮耶征讨特夫纳克特联军，北方诸王与酋长臣服（前728年）并以附庸保有其城，至沙巴卡取得下埃及（约前712年）止。'),
    P(-712, -671, 'The Kushite empire over Egypt', '统治埃及之库施帝国',
      'From the conquest of Lower Egypt (c. 712; Ph3): Egypt and Kush under one king from Memphis and Napata, the intervention in Judah against '
      'Sennacherib (701), Taharqa\'s building at Karnak, Kawa and Jebel Barkal, until Esarhaddon took Memphis (671).',
      '自征服下埃及（约前712年；Ph3）起：埃及与库施归一王，居孟菲斯与纳帕塔，于犹大对抗辛那赫里布（前701年），塔哈尔卡于卡纳克、卡瓦与博尔戈尔山之营建，至以撒哈顿取孟菲斯（前671年）止。'),
    P(-671, -656, 'The Assyrian wars and the loss of Egypt', '亚述战争与失去埃及',
      'From the loss of Memphis (671; Ph3): Taharqa\'s recovery and second defeat (667), Tantamani\'s reconquest and the sack of Thebes by Ashurbanipal '
      '(663), Upper Egypt still dating by Tantamani\'s years, until Thebes went over to Psamtik I (656).',
      '自失孟菲斯（前671年；Ph3）起：塔哈尔卡之收复与再败（前667年），坦塔马尼之再征服与亚述巴尼拔洗劫底比斯（前663年），上埃及仍以坦塔马尼纪年，至底比斯归附普萨美提克一世（前656年）止。'),
    P(-656, -591, 'The Napatan kingdom after Egypt', '失埃及后之纳帕塔王国',
      'From the loss of Upper Egypt (656; Ph3): the kings Atlanersa to Aspelta at Napata, the coronation journey to Meroë, Napata and Kawa, '
      'Psamtik II\'s campaign to Napata (593), until the royal residence moved to Meroë (c. 591).',
      '自失上埃及（前656年；Ph3）起：阿特拉内尔萨至阿斯佩尔塔诸王居纳帕塔，赴麦罗埃、纳帕塔与卡瓦之加冕巡行，普萨美提克二世远征纳帕塔（前593年），至王居迁麦罗埃（约前591年）止。'),
    P(-591, -404, 'The Late Napatan kingdom', '晚期纳帕塔王国',
      'From the move of the royal residence to Meroë (c. 591; Ph3: a new capital): kings known mostly from their pyramids at Nuri, burials still at '
      'Napata, the Persian claims on "Kush" and Cambyses\' failed expedition, Amanineteyerike\'s revived Egyptian titles, until Harsiotef\'s accession (c. 404).',
      '自王居迁麦罗埃（约前591年；Ph3：新都）起：诸王多仅知于努里之金字塔，仍葬纳帕塔，波斯对“库施”之主张与冈比西斯远征之失败，阿马尼内特耶里克复用埃及王衔，至哈尔西奥泰夫即位（约前404年）止。',
      long_=('the kings of this period are known from their tombs and dated by generation; no datable turning point is recorded between the move to Meroë and Harsiotef',
             '本期诸王仅知于其墓葬，按世代推定；迁麦罗埃与哈尔西奥泰夫之间无可定年之转折')),
    P(-404, -270, 'Harsiotef, Nastasen and the last Napatan kings', '哈尔西奥泰夫、纳斯塔森与末代纳帕塔诸王',
      'From Harsiotef\'s accession (c. 404): his reign of at least 35 years and wars against the Meded and Rehrehs, Nastasen\'s campaigns, the '
      '"Neo-Ramesside" kings Aktisanes to Sabrakamani, until the royal burials moved to Meroë under Arakamani (c. 270).',
      '自哈尔西奥泰夫即位（约前404年）起：其至少35年之统治及对梅德德与雷赫雷斯人之战，纳斯塔森之征战，“新拉美西斯”诸王自阿克提萨奈斯至萨布拉卡马尼，至阿拉卡马尼时王陵迁麦罗埃（约前270年）止。'),
    P(-270, -25, 'The early Meroitic kingdom', '早期麦罗埃王国',
      'From Arakamani\'s burial at Meroë (c. 270; Ph3: the court\'s centre at Meroë): contacts with the Ptolemies, Arnekhamani\'s Lion Temple at '
      'Musawwarat, Arqamani\'s hold on Lower Nubia during the Theban revolt (c. 207–186), the first ruling queen Nahirqo and the first texts in '
      'Meroitic, until the war with Rome (25).',
      '自阿拉卡马尼葬于麦罗埃（约前270年；Ph3：朝廷中心在麦罗埃）起：与托勒密王朝之往来，阿尔内哈马尼之穆萨瓦拉特狮神庙，底比斯起事时阿尔卡马尼据下努比亚（约前207—前186年），'
      '首位女王纳希尔库与最早之麦罗埃文文献，至与罗马之战（前25年）止。',
      long_=('the Meroitic reigns are dated by generation; the one datable territorial episode, Lower Nubia held during the Theban revolt (c. 207–186), was '
             'brief and is in the note', '麦罗埃诸王按世代推定；唯一可定年之领土事件，即底比斯起事时据下努比亚（约前207—前186年），为时短暂，记于注中')),
    P(-25, 249, 'The classic Meroitic kingdom', '古典麦罗埃王国',
      'From the war with Rome (25; Ph3: the frontier with Roman Egypt): Amanirenas\' war and the treaty of Samos (21/20), Amanishakheto, Natakamani and '
      'Amanitore\'s temples at Naqa and Meroë, Nero\'s explorers, the Meroitic rulers of the 2nd and 3rd centuries, until Teqorideamani\'s accession (249).',
      '自与罗马之战（前25年；Ph3：与罗马埃及之边界）起：阿曼尼雷纳斯之战与萨摩斯和约（前21/20年），阿马尼沙赫托，纳塔卡马尼与阿马尼托雷于纳卡与麦罗埃之神庙，尼禄之探险者，'
      '2—3世纪之麦罗埃诸王，至特科里德阿马尼即位（249年）止。',
      long_=('the reigns between the Roman treaty and Teqorideamani are dated only by generation, with no datable turning point; 249 is the first securely dated accession',
             '罗马和约至特科里德阿马尼之间诸王仅按世代推定，无可定年之转折；249年为首个确切可定年之即位')),
    P(249, 350, 'Late Meroitic Kush', '晚期麦罗埃库施',
      'From Teqorideamani\'s accession (249): the last pyramids at Meroë, the Roman withdrawal from the Dodekaschoinos (298) in favour of the Nobatae '
      'and Blemmyes, the Nubian settlement of the valley, the Aksumite campaigns, until the kingdom\'s collapse (c. 350).',
      '自特科里德阿马尼即位（249年）起：麦罗埃最后之金字塔，罗马撤出十二里地（298年）而让予诺巴泰人与布伦米人，努比亚人定居河谷，阿克苏姆之征战，至王国瓦解（约350年）止。')],
    source=SRCK, reason='re-phased (§1a)')
PH[NOB] = d.rephase(NOB, [
    P(400, 543, 'The pagan kingdom of Nobatia', '诺巴提亚之异教王国',
      'From the kingdom\'s formation in Akine (c. 400): the royal tombs of Qustul and Ballana, the Isis cult of Philae, the wars with the Blemmyes and '
      'Silko\'s victory at Talmis, the capital at Pakhoras, until the conversion (543).',
      '自王国形成于阿基内（约400年）起：库斯图尔与巴拉纳之王陵，菲莱之伊西斯崇拜，与布伦米人之战及西尔科于塔尔米斯之胜，都帕霍拉斯，至改宗（543年）止。'),
    P(543, 630, 'The Christian kingdom of Nobatia', '诺巴提亚之基督教王国',
      'From the conversion by Julian\'s mission (543; Ph3: a new state religion): Longinus\' church at Faras and the mission to Alodia (569–580), the '
      'temples turned into churches (Dendur under Eirpanome), until the annexation by Makuria (c. 630).',
      '自尤利安传教团使之改宗（543年；Ph3：新国教）起：隆吉努斯于法拉斯建堂并向阿勒底亚传教（569—580年），神庙改为教堂（埃尔帕诺梅时之丹铎），至为马库里亚兼并（约630年）止。')],
    source=SRCM, reason='re-phased (§1a)')
PH[MAK] = d.rephase(MAK, [
    P(450, 568, 'The pagan kingdom of Makuria', '马库里亚之异教王国',
      'From the kingdom\'s formation in the Napatan region (5th century): the elite tumuli of el-Zuma and Tanqasi, the move of the court to the new '
      'fortress of Dongola, the Byzantine contacts, until the conversion (c. 568).',
      '自王国形成于纳帕塔地区（5世纪）起：埃尔祖马与坦卡西之贵族墓冢，朝廷迁至新建之栋古拉堡，与拜占庭之往来，至改宗（约568年）止。'),
    P(568, 630, 'The Chalcedonian kingdom', '迦克墩派王国',
      'From the conversion (c. 568; Ph3: a new state religion): the Chalcedonian church, the embassy to Constantinople with a giraffe (573), the forts '
      'against Alodia, until the annexation of Nobatia (c. 630).', '自改宗（约568年；Ph3：新国教）起：迦克墩派教会，献长颈鹿之使团赴君士坦丁堡（573年），防御阿勒底亚之要塞，'
      '至兼并诺巴提亚（约630年）止。'),
    P(630, 747, 'Makuria and Nobatia united', '马库里亚与诺巴提亚之统一',
      'From the annexation of Nobatia (c. 630; Ph3: territory doubled): the Arab invasions repelled at Dongola (641/42, 652) and the Baqt, Merkurios\' '
      'reorganisation and the Miaphysite church, the abdication of Zacharias and the short reigns after him, until Kyriakos seized the throne (c. 747).',
      '自兼并诺巴提亚（约630年；Ph3：领土倍增）起：于栋古拉击退阿拉伯入侵（641/42、652年）并订《巴克特》，墨库里奥斯之改组与一性论教会，扎哈里亚斯之逊位及其后之短暂诸王，'
      '至基里亚科斯夺位（约747年）止。'),
    P(747, 835, 'Kyriakos and his successors', '基里亚科斯及其后继者',
      'From Kyriakos\' accession (c. 747): the campaign into Upper Egypt for the imprisoned patriarch (c. 748), the Umayyad princes refused asylum (750), '
      'Du Huan\'s visit, Ioannes\' suspension of the Baqt, until his death and the Abbasid demand for arrears (835).',
      '自基里亚科斯即位（约747年）起：为被囚之宗主教远征上埃及（约748年），拒倭马亚王子避难（750年），杜环之访，约安内斯停付《巴克特》，至其卒与阿拔斯索偿欠款（835年）止。'),
    P(835, 969, 'From the embassy to Baghdad to the Fatimids', '自出使巴格达至法蒂玛时代',
      'From the Abbasid demand (835; Ph3: the Baqt renegotiated): Georgios I\'s embassy to Baghdad and the triennial Baqt (836), the Cruciform Church and '
      'the Throne Hall of Dongola, the wars with al-Umari\'s miners, the raids into Ikhshidid Egypt (951–964), until the Fatimid embassy (969).',
      '自阿拔斯之索偿（835年；Ph3：重订《巴克特》）起：乔治奥斯一世出使巴格达并改为三年一付（836年），栋古拉之十字形教堂与王座厅，与奥马里矿工之战，袭掠伊赫希德埃及'
      '（951—964年），至法蒂玛之使节（969年）止。'),
    P(969, 1172, 'Peace with Fatimid Egypt', '与法蒂玛埃及之和平',
      'From al-Aswani\'s embassy (969; Ph3: the Baqt renewed with the Fatimids): peace and trade with Egypt, the Banu Kanz on the frontier, the union of '
      'the royal houses with Alodia, the "Nubisation" of the church and court in the 11th century, until the war with Saladin (1172).',
      '自阿斯瓦尼出使（969年；Ph3：与法蒂玛重订《巴克特》）起：与埃及之和平与贸易，边境之巴努坎兹，与阿勒底亚王室之联合，11世纪教会与朝廷之“努比亚化”，至与萨拉丁之战（1172年）止。',
      long_=('two centuries of peace with Fatimid Egypt without a datable turning point; the cultural changes of the 11th century are not datable to a year',
             '与法蒂玛埃及两百年和平，无可定年之转折；11世纪之文化变革无法定于某年')),
    P(1172, 1276, 'The Ayyubid war and late independence', '阿尤布战争与晚期独立',
      'From the sack of Aswan and Turan-Shah\'s invasion (1172–1173; Ph3: war with Egypt): the battle at Adindan (1175), Moses\' rule over Makuria and '
      'Alodia, a century of peace, David\'s seizure of the throne and his attacks on Aidhab and Aswan, until the Mamluk conquest of Dongola (1276).',
      '自洗劫阿斯旺与图兰沙入侵（1172—1173年；Ph3：与埃及交战）起：阿丁丹之役（1175年），摩西兼治马库里亚与阿勒底亚，百年和平，大卫夺位并攻艾达布与阿斯旺，至马穆鲁克攻取栋古拉（1276年）止。'),
    P(1276, 1365, 'Makuria under the Mamluk interventions', '马穆鲁克干预下之马库里亚',
      'From Baybars\' victory at Dongola (1276; Ph3: a Mamluk vassal): kings installed and deposed by the sultans, Barshanbu\'s conversion of the '
      'cathedral into a mosque (1317), the Banu Kanz king Kanz ad-Dawla, Siti\'s restoration of Christianity, until the civil war and the fall of Dongola (1365).',
      '自拜巴尔斯于栋古拉获胜（1276年；Ph3：沦为马穆鲁克附庸）起：诸王为苏丹所立所废，巴尔尚布改主教座堂为清真寺（1317年），巴努坎兹之王坎兹·道拉，西提恢复基督教，'
      '至内战与栋古拉陷落（1365年）止。'),
    P(1365, 1500, 'Dotawo at Gebel Adda', '盖贝勒阿达之多塔沃',
      'From the civil war of 1365 (Ph3: the capital lost): the court at Daw (Gebel Adda), Lower Nubia held, the eparch of Nobatia at Qasr Ibrim, '
      'Joel king of Dotawo (1463–1484), until the Mamluk and Funj conquests (c. 1500).',
      '自1365年内战（Ph3：失都）起：朝廷居道（盖贝勒阿达），据下努比亚，伊布里姆堡之诺巴提亚总督，多塔沃王约埃尔（1463—1484年），至马穆鲁克与丰吉之征服（约1500年）止。')],
    source=SRCM, reason='re-phased (§1a)')
PH[ALO] = d.rephase(ALO, [
    P(550, 580, 'The pagan kingdom of Alodia', '阿勒底亚之异教王国',
      'From the kingdom\'s formation at Soba (mid-6th century): the first record by John of Ephesus (569) and the king\'s request for a bishop, until '
      'Longinus baptised the king (580).', '自王国形成于索巴（6世纪中叶）起：以弗所之约翰首次记载（569年）与国王请派主教，至隆吉努斯为国王施洗（580年）止。'),
    P(580, 1220, 'The Christian kingdom of Alodia', '阿勒底亚之基督教王国',
      'From the conversion (580; Ph3: a new state religion): Soba\'s churches and palace, the trade to the Red Sea, Arabia and beyond, the vassal '
      'king of the Gash, the descriptions of al-Yaqubi, Ibn Hawqal and al-Aswani (larger and stronger than Makuria), the kings Eusebius and Stephanos, '
      'Moses\' personal union with Makuria (before 1186), until the Damadim invasion (1220).',
      '自改宗（580年；Ph3：新国教）起：索巴之教堂与王宫，通往红海、阿拉伯及更远之贸易，加什之附庸王，雅古比、伊本·豪卡勒与阿斯瓦尼之记述（大于且强于马库里亚），国王优西比乌与'
      '斯蒂法诺斯，摩西与马库里亚之共主邦联（1186年前），至达马迪姆入侵（1220年）止。',
      long_=('the kingdom is known from a few travellers\' accounts and has no datable turning point between the conversion and the Damadim invasion',
             '王国仅知于少数旅行者之记述，改宗与达马迪姆入侵之间无可定年之转折')),
    P(1220, 1268, 'Alodia after the Damadim invasion', '达马迪姆入侵后之阿勒底亚',
      'From the Damadim invasion (1220; Ph3: Soba sacked): the shrinking town, the churches destroyed and rebuilt, until the northern province '
      'al-Abwab broke away (1268/69).', '自达马迪姆入侵（1220年；Ph3：索巴遭劫）起：城市萎缩，教堂被毁而重建，至北部阿布瓦卜省分离（1268/69年）止。'),
    P(1268, 1500, 'The southern rump of Alodia', '阿勒底亚之南部残余',
      'From the loss of al-Abwab (1268/69; Ph3): new capitals at Waylula and Kusha in the Arab accounts, the Arab tribes of the Butana and Gezira paying '
      'tribute and then taking the land, the founding of Arbaji (1474), until the fall of Soba (c. 1500).',
      '自失阿布瓦卜（1268/69年；Ph3）起：阿拉伯记述中之新都韦卢拉与库沙，布塔纳与杰济拉之阿拉伯部落先纳贡后据其地，阿尔巴吉之建（1474年），至索巴陷落（约1500年）止。',
      long_=('the rump kingdom is known only from scattered Arabic and later Sudanese notices; no datable turning point is recorded',
             '残余王国仅知于零散之阿拉伯与后世苏丹记载；无可定年之转折'))],
    source=SRCM, reason='re-phased (§1a)')
for p_ in NEW:
    PH[p_] = [x['phase_id'] for x in sorted(d.phases(p_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = 0
def _n(lst, ind, x):
    en = f'enwiki list: {lst[0]}; {ind[0]}' + (f'. {x[0]}' if x[0] else '')
    zh = f'英文维基列表：{lst[1]}；{ind[1]}' + (f'。{x[1]}' if x[1] else '')
    return en, zh
def R(pid_, rid, name, zh, s, e, cert, lst, ind, x=('', ''), title=KG, alt=None, src=None, sp=None, ep=None):
    """rid None = add; e None = floruit row (end unknown)."""
    global N_SET, N_ADD
    nen, nzh = _n(lst, ind, x)
    if e is None:
        sp_, ep_, e_ = (sp or 'floruit'), (ep or 'unknown'), ''
    else:
        sp_, ep_, e_ = (sp or CI), (ep or CI), str(e)
    f = dict(start=str(s), end=e_, start_precision=sp_, end_precision=ep_, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh)
    if alt:
        f.update(alt_name_en=alt[0], alt_name_zh=alt[1])
    if rid:
        r_ = next(x_ for x_ in d.t['rulers'] if x_['ruler_id'] == rid)
        assert r_['polity_id'] == pid_, (rid, pid_)
        d.set_ruler(rid, source=src or SRC[pid_], name_en=name, name_zh=zh, title_id=title, **f)
        N_SET += 1
    else:
        d.add_ruler(pid_, source=src or SRC[pid_], role='monarch', title_id=title, name_en=name, name_zh=zh, **f)
        N_ADD += 1

# --- Kush: 10 legacy rows, 59 added (enwiki list; Leipzig; the Met)
assert len(d.rulers(KUSH)) == 10
LZ_ = lambda en, zh: (f'Leipzig: {en}', f'莱比锡：{zh}')
LM_ = lambda en, zh: (f'Leipzig and the Met: {en}', f'莱比锡与大都会博物馆：{zh}')
D4N = ('D4 a: the traditional order Piye, Shabaka, Shebitku (UCL, the Met), on which the applied S286 events rest; the enwiki list and infoboxes and '
       'Leipzig put Shebitku first (Piye 744–714, Shebitku 714–705, Shabaka 705–690; Payraudeau)', 'D4 a：采传统次序皮耶、沙巴卡、谢比特库（UCL、大都会博物馆），'
       '已应用之S286事件以此为据；英文维基列表、信息框与莱比锡置谢比特库于前（皮耶前744—前714年，谢比特库前714—前705年，沙巴卡前705—前690年；帕罗多）')
R(KUSH, 'R001235', 'Alara', '阿拉拉', -780, -760, PR, ('c. 780–760 (traditional)', '约前780—前760年（传统）'), LM_('−776 to −756; 785–760', '前776—前756年；前785—前760年'),
  ('No contemporary record; named in his daughter Tabiry\'s funerary inscription and honoured as founder', '无同时代记载；见于其女塔比丽之墓志，被尊为始祖'))
R(KUSH, 'R001236', 'Kashta', '卡施塔', -760, -747, PR, ('c. 760–747', '约前760—前747年'), LM_('−756 to −744; 760–747', '前756—前744年；前760—前747年'),
  ('Took Upper Egypt and proclaimed himself pharaoh', '取得上埃及并称法老'))
R(KUSH, 'R001237', 'Piye', '皮耶', -747, -716, PR, ('c. 747–716 (infobox 744–714)', '约前747—前716年（信息框前744—前714年）'),
  LM_('−744 to −714; 747–712', '前744—前714年；前747—前712年'), ('Conquered Egypt; UCL 747–716', '征服埃及；UCL前747—前716年'), alt=('Piankhi', '皮安希'))
R(KUSH, 'R001239', 'Shabaka', '沙巴卡', -716, -702, DI, ('702–690, after Shebitku (infobox 705–690)', '前702—前690年，在谢比特库之后（信息框前705—前690年）'),
  LM_('−704 to −690 after Shebitku; 712–698 before him', '前704—前690年，在谢比特库之后；前712—前698年，在其之前'), (D4N[0] + '; UCL 716–702', D4N[1] + '；UCL前716—前702年'),
  alt=('Shabaqo', '沙巴科'))
R(KUSH, 'R001238', 'Shebitku', '谢比特库', -702, -690, DI, ('716–702, before Shabaka (infobox 714–705)', '前716—前702年，在沙巴卡之前（信息框前714—前705年）'),
  LM_('−714 to −705 before Shabaka; 698–690 after him', '前714—前705年，在沙巴卡之前；前698—前690年，在其之后'), (D4N[0] + '; UCL 702–690', D4N[1] + '；UCL前702—前690年'),
  alt=('Shabataka', '沙巴塔卡'))
R(KUSH, 'R001240', 'Taharqa', '塔哈尔卡', -690, -664, C, ('690–664', '前690—前664年'), LM_('−690 to −664; 690–664', '前690—前664年；前690—前664年'))
R(KUSH, 'R001241', 'Tantamani', '坦塔马尼', -664, -653, PR, ('664–after 656 (infobox: pharaoh to 656, king of Napata to 653)', '前664—前656年后（信息框：法老至前656年，纳帕塔王至前653年）'),
  LM_('−664 to −655; 664–653', '前664—前655年；前664—前653年'), alt=('Tanutamun', '塔努塔蒙'))
LN = [  # Late Napatan: (name, zh, s, e or None, list_en, list_zh, ind_en, ind_zh, alt)
    ('Atlanersa', '阿特拉内尔萨', -653, -643, '2nd half of the 7th century BCE', '前7世纪下半叶', 'c. −650; Met 653–643', '约前650年；大都会博物馆前653—前643年', None),
    ('Senkamanisken', '森卡马尼斯肯', -643, -623, '2nd half of the 7th century BCE', '前7世纪下半叶', 'no date; Met 643–623', '无年代；大都会博物馆前643—前623年', None),
    ('Anlamani', '安拉马尼', -623, -593, 'late 7th century BCE', '前7世纪末', 'no date; Met 623–593', '无年代；大都会博物馆前623—前593年', ('Anlaman', '安拉曼')),
    ('Aspelta', '阿斯佩尔塔', -593, -568, 'early 6th century BCE; king at Psamtik II\'s war (593)', '前6世纪初；普萨美提克二世之战（前593年）时在位', 'early 6th century; Met 593–568', '6世纪初；大都会博物馆前593—前568年', None),
    ('Aramatle-qo', '阿拉马特勒库', -560, None, '2nd quarter of the 6th century BCE', '前6世纪第二个四分之一', '2nd quarter of the 6th century', '6世纪第二个四分之一', None),
    ('Malonaqen', '马洛纳肯', -555, None, '1st half of the 6th century BCE', '前6世纪上半叶', '6th century', '6世纪', None),
    ('Analmaye', '阿纳尔马耶', -545, None, 'middle of the 6th century BCE', '前6世纪中叶', '6th century', '6世纪', None),
    ('Amaninatakilebte', '阿马尼纳塔基勒布特', -535, None, '2nd half of the 6th century BCE', '前6世纪下半叶', '6th century', '6世纪', None),
    ('Piankhariten', '皮安哈里滕', -525, None, '2nd half of the 6th century BCE (?)', '前6世纪下半叶（？）', 'not listed', '未列', None),
    ('Karkamani', '卡尔卡马尼', -515, None, '2nd half of the 6th century BCE', '前6世纪下半叶', '6th century', '6世纪', None),
    ('Amaniastabarqa', '阿马尼阿斯塔巴尔卡', -505, None, 'late 6th century BCE', '前6世纪末', '6th century', '6世纪', None),
    ('Siaspiqa', '西亚斯皮卡', -490, None, 'early 5th century BCE', '前5世纪初', 'early 5th century', '5世纪初', None),
    ('Nasakhma', '纳萨赫马', -475, None, '1st half of the 5th century BCE', '前5世纪上半叶', '5th century', '5世纪', None),
    ('Malewiebamani', '马莱维耶巴马尼', -455, None, 'middle 5th century BCE', '前5世纪中叶', '5th century', '5世纪', None),
    ('Talakhamani', '塔拉哈马尼', -440, None, '2nd half of the 5th century BCE', '前5世纪下半叶', '5th century', '5世纪', None),
    ('Amanineteyerike', '阿马尼内特耶里克', -425, None, '2nd half of the 5th century BCE', '前5世纪下半叶', '5th century; Met (Irike-Amanote) 425–400', '5世纪；大都会博物馆（伊里克—阿马诺特）前425—前400年', ('Irike-Amanote', '伊里克—阿马诺特')),
    ('Baskakeren', '巴斯卡克伦', -410, None, 'late 5th century BCE', '前5世纪末', '5th century', '5世纪', None)]
for nm, zh, s, e, le, lzh, ie, izh, alt in LN:
    R(KUSH, None, nm, zh, s, e, DI, (le, lzh), LZ_(ie, izh), alt=alt)
R(KUSH, 'R001242', 'Harsiotef', '哈尔西奥泰夫', -404, -369, PR, ('early 4th century BCE, c. 400–360; reigned at least 35 years (infobox c. 404–369)', '前4世纪初，约前400—前360年；在位至少35年（信息框约前404—前369年）'),
  LZ_('early 4th century; Met 400–365', '4世纪初；大都会博物馆前400—前365年'))
for nm, zh, s, le, lzh, ie, izh in [
        ('Akhraten', '阿赫拉滕', -350, '2nd half of the 4th century BCE (fl. c. 340)', '前4世纪下半叶（约前340年可考）', '4th century', '4世纪'),
        ('Amanibakhi', '阿马尼巴希', -340, '2nd half of the 4th century BCE (?)', '前4世纪下半叶（？）', '4th century', '4世纪')]:
    R(KUSH, None, nm, zh, s, None, DI, (le, lzh), LZ_(ie, izh), x=('Piankalara (?), the unused pyramid Kur. 1, is not entered', '皮安卡拉拉（？）之未使用金字塔Kur. 1不录入') if nm == 'Akhraten' else ('', ''))
R(KUSH, 'R001243', 'Nastasen', '纳斯塔森', -335, -310, PR, ('last third of the 4th century BCE (infobox 335–315/310)', '前4世纪最后三分之一（信息框前335—前315/310年）'),
  LZ_('c. −350; Met 320–310', '约前350年；大都会博物馆前320—前310年'))
for nm, zh, s, le, lzh, ie, izh, x in [
        ('Aktisanes', '阿克提萨奈斯', -305, 'late 4th century BCE; named by Hecataeus of Abdera', '前4世纪末；见于阿布德拉之赫卡泰奥斯', 'late 4th century ("Neo-Ramessides")', '4世纪末（“新拉美西斯”）', ('', '')),
        ('Aryamani', '阿里亚马尼', -300, 'late 4th/early 3rd century BCE', '前4世纪末／前3世纪初', '"Neo-Ramessides"', '“新拉美西斯”',
         ('Kash…amani, known from a fragmentary cartouche between Aktisanes and Sabrakamani, is not entered', '卡什……阿马尼仅见于残缺王名圈，介于阿克提萨奈斯与萨布拉卡马尼之间，不录入')),
        ('Arikepiankhiqo', '阿里克皮安希库', -290, 'late 4th/early 3rd century BCE; named by his successor', '前4世纪末／前3世纪初；见于其继承者之铭文', '"Neo-Ramessides"', '“新拉美西斯”', ('', '')),
        ('Sabrakamani', '萨布拉卡马尼', -280, '1st half of the 3rd century BCE', '前3世纪上半叶', '2nd third of the 3rd century', '3世纪第二个三分之一', ('', ''))]:
    R(KUSH, None, nm, zh, s, None, DI, (le, lzh), LZ_(ie, izh), x=x)
R(KUSH, None, 'Arakamani', '阿拉卡马尼', -270, -250, DI, ('c. 270–middle 3rd century BCE; the first king buried at Meroë', '约前270年至前3世纪中叶；首位葬于麦罗埃之王'),
  LZ_('3rd century (Ergamenes I); Met 275–250', '3世纪（厄尔加美涅斯一世）；大都会博物馆前275—前250年'), alt=('Ergamenes I', '厄尔加美涅斯一世'))
for nm, zh, s, le, lzh, ie, izh in [('Amanislo', '阿马尼斯洛', -248, 'middle 3rd century BCE', '前3世纪中叶', '3rd century', '3世纪'),
                                    ('Amantekha', '阿曼特哈', -242, '2nd half of the 3rd century BCE', '前3世纪下半叶', '3rd century', '3世纪')]:
    R(KUSH, None, nm, zh, s, None, DI, (le, lzh), LZ_(ie, izh))
R(KUSH, None, 'Arnekhamani', '阿尔内哈马尼', -240, -215, DI, ('2nd half of the 3rd century BCE (c. 240–215)', '前3世纪下半叶（约前240—前215年）'),
  LZ_('3rd century; Met 225–175', '3世纪；大都会博物馆前225—前175年'))
R(KUSH, None, 'Arqamani', '阿尔卡马尼', -215, -190, DI, ('late 3rd–early 2nd century BCE; reconquered the Triakontaschoinos', '前3世纪末—前2世纪初；收复三十里地'),
  LZ_('end of the 3rd century (Ergamenes II)', '3世纪末（厄尔加美涅斯二世）'), alt=('Ergamenes II', '厄尔加美涅斯二世'))
MER = [('Adikhalamani', '阿迪哈拉马尼', -185, '1st half of the 2nd century BCE; contemporary of Ptolemy V', '前2世纪上半叶；与托勒密五世同时', '2nd century', '2世纪', KG),
       ('Tabirqo', '塔比尔库', -175, '1st half of the 2nd century BCE', '前2世纪上半叶', '2nd century', '2世纪', KG),
       ('Nahirqo', '纳希尔库', -160, 'middle 2nd century BCE; the earliest known ruling queen', '前2世纪中叶；已知最早之女王', 'not listed', '未列', QU),
       ('Tanyidamani', '坦伊达马尼', -140, '2nd half of the 2nd century BCE; the earliest monumental texts in Meroitic', '前2世纪下半叶；最早之麦罗埃文纪念性铭文', 'early 1st century; Met 100–75', '1世纪初；大都会博物馆前100—前75年', KG),
       ('Pakhedateqo', '帕赫达特库', -100, 'end of the 2nd–1st half of the 1st century BCE', '前2世纪末—前1世纪上半叶', 'not listed', '未列', KG),
       ('Naqyrinsan', '纳基林桑', -75, '1st half of the 1st century BCE', '前1世纪上半叶', 'no date', '无年代', KG),
       ('Teriteqas', '特里特卡斯', -45, 'late 1st century BCE; contemporary of Cleopatra VII and Augustus', '前1世纪末；与克娄巴特拉七世及奥古斯都同时', '1st century; Met 50–1', '1世纪；大都会博物馆前50—前1年', KG)]
for nm, zh, s, le, lzh, ie, izh, ti in MER:
    R(KUSH, None, nm, zh, s, None, DI, (le, lzh), LZ_(ie, izh), title=ti)
R(KUSH, 'R001244', 'Amanirenas', '阿曼尼雷纳斯', -40, -10, DI, ('end of the 1st century BCE–beginning of the 1st century CE; kandake under Teriteqas, then qore; defended Kush against Rome (infobox c. 40–10)',
  '前1世纪末—1世纪初；特里特卡斯时为坎迪斯，后为君主；抵御罗马（信息框约前40—前10年）'), LZ_('1st century, after Teriteqas', '1世纪，在特里特卡斯之后'), title=QU)
MER2 = [('Amanishakheto', '阿马尼沙赫托', 5, 'early 1st century CE', '1世纪初', 'no date', '无年代', QU),
        ('Shanakdakhete', '沙纳克达赫特', 20, '1st half of the 1st century CE (formerly placed three centuries earlier)', '1世纪上半叶（旧说早三百年）', '2nd century BCE (older placing); Met 170–150 BC', '前2世纪（旧排序）；大都会博物馆前170—前150年', QU),
        ('Nawidemak', '纳维德马克', 30, '1st half of the 1st century CE (?)', '1世纪上半叶（？）', '1st century', '1世纪', QU),
        ('Amanikhabale', '阿马尼哈巴勒', 40, '1st half of the 1st century CE (?)', '1世纪上半叶（？）', '1st century', '1世纪', KG),
        ('Natakamani', '纳塔卡马尼', 50, 'middle 1st century CE, co-regent with his mother Amanitore', '1世纪中叶，与其母阿马尼托雷共治', '2nd half of the 1st century', '1世纪下半叶', KG),
        ('Amanitore', '阿马尼托雷', 50, 'middle 1st century CE, kandake co-regent with Natakamani', '1世纪中叶，与纳塔卡马尼共治之坎迪斯', 'Met 1–50 AD', '大都会博物馆1—50年', QU),
        ('Shorkaror', '绍尔卡罗尔', 75, '2nd half of the 1st century CE', '1世纪下半叶', 'no date', '无年代', KG),
        ('Amanikhareqerem', '阿马尼哈雷克雷姆', 90, 'end of the 1st century CE', '1世纪末', 'end of the 1st century', '1世纪末', KG),
        ('Amanitenmemide', '阿马尼滕梅米德', 110, 'end of the 1st–1st half of the 2nd century CE', '1世纪末—2世纪上半叶', 'to the mid-2nd century', '至2世纪中叶', KG),
        ('Amanikhatashan', '阿马尼哈塔善', 140, 'middle 2nd century CE (?)', '2世纪中叶（？）', 'to the mid-2nd century', '至2世纪中叶', QU),
        ('Tarekeniwal', '塔雷克尼瓦尔', 160, '2nd half of the 2nd century CE', '2世纪下半叶', 'no date', '无年代', KG),
        ('Amanikhalika', '阿马尼哈利卡', 170, '2nd half of the 2nd century CE (?), wife of Tarekeniwal', '2世纪下半叶（？），塔雷克尼瓦尔之妻', 'not listed', '未列', QU),
        ('Aritenyesbokhe', '阿里滕耶斯博赫', 180, '2nd half of the 2nd century CE', '2世纪下半叶', 'no date', '无年代', KG),
        ('Amanitaraqide', '阿马尼塔拉基德', 195, 'end of the 2nd century CE (?); position debated', '2世纪末（？）；位置有争议', 'no date (placed after Natakamani)', '无年代（置于纳塔卡马尼之后）', KG),
        ('Amanikhedolo', '阿马尼赫多洛', 210, '1st half of the 3rd century CE (?)', '3世纪上半叶（？）', 'not listed', '未列', KG),
        ('Takideamani', '塔基德阿马尼', 220, '1st half of the 3rd century CE', '3世纪上半叶', 'no date', '无年代', KG),
        ('Mashadakhel', '马沙达赫勒', 235, '1st half of the 3rd century CE (?); gender not known', '3世纪上半叶（？）；性别不详', 'not listed', '未列', KG)]
for nm, zh, s, le, lzh, ie, izh, ti in MER2:
    R(KUSH, None, nm, zh, s, None, DI, (le, lzh), LZ_(ie, izh), title=ti)
R(KUSH, None, 'Teqorideamani', '特科里德阿马尼', 249, None, PR, ('2nd half of the 3rd century CE; king from 249 (Philae graffito; infobox c. 253)', '3世纪下半叶；249年起为王（菲莱涂鸦；信息框约253年）'),
  LZ_('from 248/9', '248/9年起'))
for nm, zh, s, le, lzh, ie, izh, ti in [
        ('Tamelerdeamani', '塔梅勒德阿马尼', 265, '2nd half of the 3rd century CE; younger half-brother of Teqorideamani', '3世纪下半叶；特科里德阿马尼之异父弟', 'no date', '无年代', KG),
        ('Talakhidamani', '塔拉希达马尼', 290, 'end of the 3rd/1st half of the 4th century CE (?)', '3世纪末／4世纪上半叶（？）', 'not listed', '未列', KG),
        ('Aryesbokhe', '阿里耶斯博赫', 300, 'end of the 3rd/1st half of the 4th century CE (?)', '3世纪末／4世纪上半叶（？）', 'no date', '无年代', KG),
        ('Yesebokheamani', '耶塞博赫阿马尼', 305, 'end of the 3rd/1st half of the 4th century CE (?); perhaps after 298', '3世纪末／4世纪上半叶（？）；或在298年后', 'end of the 3rd century', '3世纪末', KG),
        ('Patrapeamani', '帕特拉佩阿马尼', 325, '1st half of the 4th century CE', '4世纪上半叶', 'not listed', '未列', QU),
        ('Amanipilade', '阿马尼皮拉德', 345, 'middle 4th century CE', '4世纪中叶', 'not listed (an unnamed ruler c. 330–370)', '未列（约330—370年之无名统治者）', QU)]:
    R(KUSH, None, nm, zh, s, None, DI, (le, lzh), LZ_(ie, izh), title=ti,
      x=('Two rulers known only from fragmentary names ("…k…", "…p…niñ") are not entered', '仅存残名之二统治者（“……k……”“……p……niñ”）不录入') if nm == 'Patrapeamani' else ('', ''))

# --- Kerma: 5 rows (List of monarchs of Kerma; Cooper; the Buhen stela of Ka)
for nm, zh, s, le, lzh, ie, izh, x in [
        ('Kaa', '卡阿', -1900, 'c. 1900 BCE (execration texts)', '约前1900年（诅咒文书）', 'Cooper: ruler of Kush in the execration texts', '库珀：诅咒文书中之库施统治者', ('', '')),
        ('Teriahi', '特里阿希', -1880, 'c. 1880 BCE, son of Kaa', '约前1880年，卡阿之子', 'Cooper: the ruler of Kush Teriahi of the execration texts, also recorded in the Eastern Desert', '库珀：诅咒文书中之库施统治者特里阿希，亦见于东部沙漠', ('', '')),
        ('Awawa', '阿瓦瓦', -1870, 'c. 1870 BCE, son of Kaa', '约前1870年，卡阿之子', 'History Files: fl. c. 1850, a powerful king at Kerma', 'History Files：约前1850年可考，克尔玛之强王', ('', '')),
        ('Utatrerses', '乌塔特雷尔塞斯', -1850, 'c. 1850 BCE, son of Awawa', '约前1850年，阿瓦瓦之子', 'Cooper: execration texts', '库珀：诅咒文书', ('The name is restored ("[Uterer]ses")', '名为复原（“[Uterer]ses”）')),
        ('Nedjeh', '内杰赫', -1600, 'not listed; "Buhen" article: a Nubian ruler Nedjeh on a Buhen stela', '未列；“布亨”条：布亨碑所记之努比亚统治者内杰赫', 'Buhen stela of Ka: "the ruler of Kush … the ruler Nedjeh"; History Files fl. c. 1650', '布亨卡氏碑：“库施之统治者……统治者内杰赫”；History Files约前1650年可考', ('', ''))]:
    R(KER, None, nm, zh, s, None, DI, (le, lzh), (ie, izh), x=x, title=RU)

# --- Nobatia: 1 legacy row, 3 added (enwiki articles; History Files)
HN = lambda en, zh: (f'History Files: {en}', f'History Files：{zh}')
R(NOB, 'R004150', 'Silko', '西尔科', 450, None, DI, ('"Silko": king of Nobatia, 5th century (infobox); defeated the Blemmyes (Kalabsha inscription)', '“西尔科”：诺巴提亚王，5世纪（信息框）；击败布伦米人（卡拉布沙铭文）'),
  HN('fl. c. 536–555', '约536—555年可考'), ('Dates disputed: mid-5th century (Phonen\'s letter names him with Aburni) or c. 540', '年代有争议：5世纪中叶（弗嫩之信与阿布尔尼并提）或约540年'))
R(NOB, None, 'Aburni', '阿布尔尼', 450, None, DI, ('"Aburni": king around 450, successor of Silko (Phonen\'s letter, Qasr Ibrim)', '“阿布尔尼”：约450年在位，西尔科之继承者（弗嫩之信，伊布里姆堡）'),
  HN('not listed', '未列'), alt=('Abourni', '阿布尔尼'))
R(NOB, None, 'Eirpanome', '埃尔帕诺梅', 559, None, PR, ('"Nobatia": the Dendur inscription of the temple\'s conversion into a church under king Eirpanome (mid-6th century)', '“诺巴提亚”：埃尔帕诺梅王时丹铎神庙改为教堂之铭文（6世纪中叶）'),
  HN('c. 559–c. 590', '约559—约590年'))
R(NOB, None, 'Tokiltoeton', '托基尔托埃通', 577, None, PR, ('not in the article; listed on the talk page after Dijkstra (c. 577)', '条目未载；讨论页据戴克斯特拉列于约577年'), HN('fl. 574/577', '574/577年可考'))

# --- Makuria: 35 legacy rows, 8 added (List of rulers of Makuria; History Files)
assert len(d.rulers(MAK)) == 35
MK_ = [  # (rid, name, zh, s, e or None, cert, list_en, list_zh, hf_en, hf_zh, x_en, x_zh, alt)
    ('R004985', 'Qalidurut', '卡利杜鲁特', 651, None, PR, 'fl. 651/652; the Second Battle of Dongola and the Baqt', '651/652年可考；第二次栋古拉之战与《巴克特》', '651–652', '651—652年', '', '', None),
    ('R004986', 'Zacharias', '扎哈里亚斯', 652, 696, DI, '651 or 653–696, son of Qalidurut', '651或653—696年，卡利杜鲁特之子', 'Zacharias I c. 645–655 (before Qalidurut)', '扎哈里亚斯一世约645—655年（在卡利杜鲁特之前）', '', '', None),
    ('R004987', 'Merkurios', '墨库里奥斯', 697, 722, PR, '697–c. 722 (infobox the same); "a New Constantine"', '697—约722年（信息框同）；“新君士坦丁”', 'c. 697–c. 722', '约697—约722年', '', '', ('Merkourios', '墨尔库里奥斯')),
    (None, 'Zacharias I', '扎哈里亚斯一世', 722, 722, DI, 'c. 722, son of Merkurios; abdicated for a religious life', '约722年，墨库里奥斯之子；逊位修道', 'Zacharias II c. 738–c. 744', '扎哈里亚斯二世约738—约744年', '', '', None),
    (None, 'Simon', '西蒙', 722, None, DI, 'c. 722–mid-8th century, chosen by Zacharias', '约722年至8世纪中叶，为扎哈里亚斯所择', 'c. 744–c. 748', '约744—约748年', '', '', None),
    (None, 'Abraham', '亚伯拉罕', 740, None, DI, 'mid-8th century; deposed by Zacharias and exiled', '8世纪中叶；为扎哈里亚斯所废并流放', 'c. 748–c. 760', '约748—约760年', '', '', None),
    (None, 'Markos', '马尔科斯', 745, None, DI, 'mid-8th century; appointed by Zacharias, assassinated', '8世纪中叶；为扎哈里亚斯所立，遇刺', 'c. 760', '约760年', '', '', None),
    ('R004988', 'Kyriakos', '基里亚科斯', 747, 768, PR, 'c. 747–768', '约747—768年', 'Cyriacus I c. 722–c. 738', '居里亚库斯一世约722—约738年', '', '', None),
    ('R004989', 'Chaël', '哈埃尔', 785, 804, DI, 'c. 785/794–804/813', '约785/794—804/813年', 'Mikael c. 790–c. 810', '米哈埃尔约790—约810年', '', '', ('Mikhael', '米哈埃尔')),
    ('R004990', 'Ioannes', '约安内斯', 822, 835, DI, 'c. 800–c. 820; "Makuria": died 835, when the Abbasids demanded the arrears', '约800—约820年；“马库里亚”：卒于835年，时阿拔斯索偿欠款', 'c. 810–c. 822', '约810—约822年', '', '', None),
    ('R004991', 'Zacharias III', '扎哈里亚斯三世', 835, 856, PR, 'c. 835–856/859/866, son of Ioannes', '约835—856/859/866年，约安内斯之子', 'c. 822–c. 854 (with an interruption c. 831)', '约822—约854年（约831年中断）', '', '', None),
    ('R004992', 'Georgios I', '乔治奥斯一世', 856, 887, PR, 'c. 856–887 (infobox the same), son of Zacharias III', '约856—887年（信息框同），扎哈里亚斯三世之子', 'c. 872–892', '约872—892年', '', '', None),
    ('R004993', 'Zacharias IV', '扎哈里亚斯四世', 916, 930, DI, '916/917–930, son of Georgios I', '916/917—930年，乔治奥斯一世之子', 'c. 958–c. 969', '约958—约969年', '', '', None),
    ('R004994', 'Kabil', '卡比尔', 943, None, DI, 'c. 943; "Kabil" also recorded as the title of the Nubian kings', '约943年；“卡比尔”亦为努比亚王之称号', 'Kubri ibn Surun c. 943–c. 958', '库布里·伊本·苏伦约943—约958年', '', '', None),
    ('R004995', 'Georgios II', '乔治奥斯二世', 969, 1002, PR, '969–c. 1002', '969—约1002年', 'c. 969–c. 980', '约969—约980年', '"Makuria" calls the king who received al-Aswani in 969 Georgios III', '“马库里亚”条称969年接见阿斯瓦尼之王为乔治奥斯三世', None),
    ('R004996', 'Raphael', '拉斐尔', 1002, 1006, DI, '1000–c. 1006', '1000—约1006年', 'Rafael c. 999–c. 1030', '拉斐尔约999—约1030年', 'Start moved from 1000 to 1002 to follow Georgios II', '始年自1000年移至1002年以接乔治奥斯二世', None),
    ('R004997', 'Stephanos', '斯蒂法诺斯', 1027, None, DI, 'c. 1027', '约1027年', 'not listed', '未列', '', '', None),
    ('R004998', 'Solomon', '所罗门', 1077, 1079, PR, '1077–1079/1080; restored matrilineal succession', '1077—1079/1080年；恢复母系继承', '1080–1089', '1080—1089年', '', '', None),
    ('R004999', 'Georgios III', '乔治奥斯三世', 1079, None, DI, 'c. 1079/1080', '约1079/1080年', 'George III c. 1030–1080', '乔治三世约1030—1080年', '', '', None),
    ('R005000', 'Basil', '巴西尔', 1089, None, DI, 'c. 1089', '约1089年', 'Basileios 1089–1130', '巴西利奥斯1089—1130年', '', '', ('Basileios', '巴西利奥斯')),
    ('R005001', 'Georgios V', '乔治奥斯五世', 1130, 1155, PR, '1130–1158, son of Basil', '1130—1158年，巴西尔之子', 'George IV 1130–1171', '乔治四世1130—1171年', 'Retired to Egypt in 1154; Moses took the throne in 1155 (end moved from 1158)', '1154年退居埃及；摩西1155年登基（止年自1158年移前）', None),
    ('R005002', 'Moses', '摩西', 1155, 1199, PR, '1155–1199 (infobox 1155–c. 1198); nephew of Georgios V; also king of Alodia before 1186', '1155—1199年（信息框1155—约1198年）；乔治奥斯五世之甥；1186年前兼为阿勒底亚王',
     'Moise Georgios 1171–1210', '摩西·乔治奥斯1171—1210年', 'King of both kingdoms in personal union (U-row)', '兼两国之王，为共主邦联（联合行）', None),
    (None, 'Georgios VI', '乔治奥斯六世', 1200, None, DI, 'nephew of Moses (co-king in Makuria before 1186)', '摩西之甥（1186年前为马库里亚共治王）', 'not listed', '未列', '', '', None),
    (None, 'Basil II', '巴西尔二世', 1210, None, DI, 'brother of Georgios VI', '乔治奥斯六世之弟', 'Dotawo: Basil fl. c. 1199', '多塔沃：巴西尔约1199年可考', '', '', None),
    ('R005003', 'Murtashkara', '穆尔塔什卡拉', 1268, 1268, DI, 'c. 1268/9; usurped by his nephew David', '约1268/9年；为其甥大卫所篡', 'not listed (Yahya 1210–1268)', '未列（叶海亚1210—1268年）', '', '', None),
    ('R005004', 'David', '大卫', 1268, 1276, PR, '1268/9–4 June 1276 (infobox the same)', '1268/9年—1276年6月4日（信息框同）', 'David I 1268–1274, David II 1274–1276', '大卫一世1268—1274年，大卫二世1274—1276年', '', '', None),
    ('R005005', 'Mashkouda', '马什库达', 1276, 1279, PR, '4 June 1276–c. 1279; installed by Baybars', '1276年6月4日—约1279年；拜巴尔斯所立', 'Shakanda 1276–c. 1277, Masqadat c. 1277–1279', '沙坎达1276—约1277年，马斯卡达特约1277—1279年', '', '', None),
    ('R005006', 'Barak', '巴拉克', 1279, 1286, DI, 'c. 1279', '约1279年', '1279–1286', '1279—1286年', 'End set at Simamon\'s accession', '止年定于西马蒙即位', None),
    ('R005007', 'Simamon', '西马蒙', 1286, 1287, DI, 'c. 1286–1287/88; deposed for his nephew (1287/88–1288, not entered: unnamed)', '约1286—1287/88年；为其侄所代（1287/88—1288年，无名不录）', 'Samamun 1286–1288', '萨马蒙1286—1288年', '', '', None),
    ('R005008', 'Simamon', '西马蒙', 1288, 1289, DI, 'c. 1288–c. 1289 (restored)', '约1288—约1289年（复位）', 'restored, no date', '复位，无年代', '', '', None),
    ('R005009', 'Budamma', '布达玛', 1289, 1290, DI, 'c. 1289–c. 1290, nephew of David', '约1289—约1290年，大卫之甥', 'unnamed ruler 1290', '无名统治者1290年', '', '', None),
    ('R005010', 'Simamon', '西马蒙', 1290, 1295, DI, 'c. 1290–1295 (restored again)', '约1290—1295年（再复位）', '1290–1293', '1290—1293年', '', '', None),
    ('R005011', 'Ayay', '阿亚伊', 1304, 1311, DI, 'c. 1304/5–1311; brother of David', '约1304/5—1311年；大卫之弟', 'Amai 1304–1305', '阿迈1304—1305年', '', '', ('Amai', '阿迈')),
    ('R005012', 'Kudanbes', '库丹贝斯', 1311, 1316, PR, '1311–1316 (infobox the same); brother of David', '1311—1316年（信息框同）；大卫之弟', '1305–1312', '1305—1312年', '', '', ('Karanbas', '卡兰巴斯')),
    ('R005013', 'Abdallah Barshanbu', '阿卜杜拉·巴尔尚布', 1316, 1317, PR, '1316–1317; the first Muslim king, installed by an-Nasir Muhammad', '1316—1317年；首位穆斯林王，纳赛尔·穆罕默德所立', 'Bershambo 1312/15–1320', '贝尔尚博1312/15—1320年', '', '', None),
    (None, 'Abram', '亚伯兰', 1317, 1318, DI, 'late 1317 or early 1318; ruled three days', '1317年末或1318年初；在位三日', 'Ibrahim 1323, three days', '易卜拉欣1323年，三日', 'Entered although his reign was shorter than a month: a king, not an acting ruler (A.2)', '在位虽不足一月仍录入：为国王而非代理（A.2）', None),
    ('R005014', 'Kanz ad-Dawla Muhammad', '坎兹·道拉·穆罕默德', 1318, 1323, PR, '1318–1323; Muslim nephew of Kudanbes, chief of the Banu Kanz', '1318—1323年；库丹贝斯之穆斯林甥，巴努坎兹首领', '1320–1323', '1320—1323年', '', '', None),
    ('R005015', 'Kudanbes', '库丹贝斯', 1323, 1324, PR, '1323–1324 (restored)', '1323—1324年（复位）', 'Kerembes 1323', '凯伦贝斯1323年', '', '', None),
    ('R005016', 'Kanz ad-Dawla Muhammad', '坎兹·道拉·穆罕默德', 1324, 1328, DI, '1324–c. 1328 (restored)', '1324—约1328年（复位）', '1323–?', '1323年—？', '', '', None),
    ('R005017', 'Siti', '西提', 1331, 1333, PR, 'c. 1331–1333 (infobox c. 1331–after 1333); restored Christianity', '约1331—1333年（信息框约1331年—1333年后）；恢复基督教', 'Dotawo: fl. c. 1334', '多塔沃：约1334年可考', '', '', None),
    (None, 'Paper', '帕佩尔', 1350, None, DI, 'c. 14th century, king of Dongola (Tungul)', '约14世纪，栋古拉王', 'not listed', '未列', '', '', None),
    ('R005018', 'Nasir', '纳西尔', 1397, None, PR, 'c. 1397; Mamluk vassal, last ruler around Dongola', '约1397年；马穆鲁克附庸，栋古拉一带末位统治者', 'Dotawo: Nasr fl. c. 1397', '多塔沃：纳斯尔约1397年可考', '', '', None),
    ('R023777', 'Joel', '约埃尔', 1463, 1484, PR, 'c. 1484, "King of Dotawo" at Gebel Adda; the article: fl. 1463–1484', '约1484年，盖贝勒阿达之“多塔沃王”；条目：1463—1484年可考', 'Dotawo: Djoel fl. c. 1484', '多塔沃：焦埃尔约1484年可考', '', '', None)]
for rid, nm, zh, s, e, cert, le, lzh, he, hzh, xe, xz, alt in MK_:
    R(MAK, rid, nm, zh, s, e, cert, (le, lzh), HN(he, hzh), x=(xe, xz), alt=alt)

# --- Alodia: 6 rows added (the article "Alodia"; History Files)
for nm, zh, s, e, cert, le, lzh, he, hzh, xe, xz in [
        ('David', '大卫', 900, None, DI, 'known from a tombstone at Soba, once dated 999–1015, now 9th or 10th century', '见于索巴墓碑，旧定999—1015年，今定9或10世纪', 'not listed', '未列', '', ''),
        ('Eusebius', '优西比乌', 950, None, PR, 'ruling when Ibn Hawqal arrived (mid-10th century)', '伊本·豪卡勒到访时在位（10世纪中叶）', 'Eusebius c. 943–958', '优西比乌约943—958年', '', ''),
        ('Stephanos', '斯蒂法诺斯', 958, None, PR, 'nephew and successor of Eusebius (Ibn Hawqal)', '优西比乌之甥与继承者（伊本·豪卡勒）', 'Stephen c. 958–969', '斯蒂芬约958—969年', '', ''),
        ('Basil', '巴西尔', 1140, None, DI, 'named in 12th-century Arabic letters from Qasr Ibrim', '见于伊布里姆堡之12世纪阿拉伯文书信', 'not listed', '未列', 'Order with Paul unknown', '与保罗之先后不详'),
        ('Paul', '保罗', 1150, None, DI, 'named in 12th-century letters; "Moses of Makuria": Moses\' father, king of Alodia in 1154', '见于12世纪书信；“马库里亚之摩西”条：摩西之父，1154年为阿勒底亚王', 'not listed', '未列', '', '')]:
    R(ALO, None, nm, zh, s, e, cert, (le, lzh), HN(he, hzh), x=(xe, xz))
R(ALO, None, 'Moses', '摩西', 1186, 1198, DI, ('"Moses of Makuria": succeeded his father as king of Alodia at an unknown time before 1186 and ruled both kingdoms', '“马库里亚之摩西”条：1186年前某时继其父为阿勒底亚王，兼治两国'),
  HN('not listed (Makuria: Moise Georgios 1171–1210)', '未列（马库里亚：摩西·乔治奥斯1171—1210年）'), ('Also king of Makuria (1155–1199); the personal union is a U-row; the start is the first record of his double title (1186)', '亦为马库里亚王（1155—1199年）；共主邦联见联合行；始年为其兼衔之首次记载（1186年）'))

# --- the Blemmyan kingdom (D2 a): 4 rows; al-Abwab (D3 a): 1 row
for nm, zh, s, le, lzh, ie, izh in [
        ('Tamal', '塔马尔', 400, 'Tamal (early 4th or 5th century)', '塔马尔（4世纪初或5世纪）', 'MittSAG: the Blemmyan kings in the Kalabsha inscriptions', 'MittSAG：卡拉布沙铭文中之布伦米诸王'),
        ('Isemne', '伊塞姆内', 415, 'Isemne, after Tamal', '伊塞姆内，在塔马尔之后', 'MittSAG: Kalabsha inscriptions', 'MittSAG：卡拉布沙铭文'),
        ('Degou', '德古', 430, 'Degou, after Isemne', '德古，在伊塞姆内之后', 'MittSAG: Kalabsha inscriptions', 'MittSAG：卡拉布沙铭文'),
        ('Phonen', '弗嫩', 450, 'Phonen (c. 450): his letter to Aburni found at Qasr Ibrim', '弗嫩（约450年）：其致阿布尔尼之信出于伊布里姆堡', 'Rea 1979 (ZPE 34): the letter of Phonen to Aburni', '雷亚1979年（ZPE 34）：弗嫩致阿布尔尼之信')]:
    R(BLE, None, nm, zh, s, None, DI, (le, lzh), (ie, izh),
      x=('Pokatimne, Kharakhen and Barakhia, later in the list, are not entered (after the span or undated)', '列表中其后之波卡提姆内、哈拉亨与巴拉基亚不录入（在本政体年代之后或无年代）') if nm == 'Phonen' else ('', ''))
R(ABW, None, 'Adur', '阿杜尔', 1276, 1292, PR, ('"Kingdom of al-Abwab": king Adur, fl. 1276–1292 (al-Mufaddal, al-Nuwayri)', '“阿布瓦卜王国”：国王阿杜尔，1276—1292年可考（穆法达勒、努韦里）'),
  ('History Files (Alodia): Ador fl. c. 1270', 'History Files（阿勒底亚）：阿多尔约1270年可考'), sp='floruit', ep=CI)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
ATT = [
    # Kush
    (KUSH, 'government_type', 'gov.mon.absolute', '', -780, 350, 'Divine kingship on the Egyptian model, the king chosen within the royal kin and crowned at Napata, Kawa and Meroë; the queen mother and the kandake held high rank', '埃及式神圣王权，国王于王族亲属中选立，于纳帕塔、卡瓦与麦罗埃加冕；王太后与坎迪斯地位崇高', C),
    (KUSH, 'language', 'lang.egyptian', 'official', -780, -170, 'Egyptian in hieroglyphs for royal inscriptions and temples', '王室铭文与神庙以象形文字书写埃及语', C),
    (KUSH, 'language', 'lang.meroitic', 'official', -170, 350, 'Meroitic in its own hieroglyphic and cursive scripts from Tanyidamani\'s reign', '自坦伊达马尼时起以自身象形与草书文字书写麦罗埃语', C),
    (KUSH, 'language', 'lang.meroitic', 'predominant', -780, 350, 'Meroitic, the spoken language of Kush', '麦罗埃语，库施之口语', PR),
    (KUSH, 'religion', 'rel.ancient_egyptian_religion', 'official', -780, 350, 'Amun of Jebel Barkal and the Egyptian gods, with Kushite gods (Apedamak, Sebiumeker) prominent in Meroitic times', '博尔戈尔山之阿蒙与埃及诸神，麦罗埃时期库施神祇（阿佩德马克、塞比乌梅克）地位显著', C),
    (KUSH, 'ethnic_group', 'eth.nubian', 'ruling', -780, 350, 'The Kushite royal house; Nubian-speaking peoples settled the valley in its last centuries', '库施王室；其最后数世纪努比亚语诸民族定居河谷', PR),
    # Nobatia
    (NOB, 'government_type', 'gov.mon.absolute', '', 400, 630, 'Kings (basiliskos) of the Nobatae over Lower Nubia', '诺巴泰人之王（巴西利斯科斯）统治下努比亚', PR),
    (NOB, 'language', 'lang.ancient_greek', 'official', 400, 630, 'Greek, the language of Silko\'s inscription and the royal letters', '希腊语，西尔科铭文与王室书信所用', PR),
    (NOB, 'language', 'lang.old_nubian', 'predominant', 400, 630, 'Nubian (Nobiin), the spoken language', '努比亚语（诺比因语），口语', PR),
    (NOB, 'religion', 'rel.ancient_egyptian_religion', 'official', 400, 543, 'The Isis cult of Philae and the gods of the Lower Nubian temples', '菲莱之伊西斯崇拜与下努比亚神庙诸神', PR),
    (NOB, 'religion', 'rel.oriental_orthodoxy', 'official', 543, 630, 'Miaphysite Christianity from Julian\'s mission (543)', '自尤利安传教团（543年）起之基督一性论', C),
    (NOB, 'ethnic_group', 'eth.nubian', 'ruling', 400, 630, 'The Nobatae', '诺巴泰人', C),
    # Makuria
    (MAK, 'government_type', 'gov.mon.absolute', '', 450, 1500, 'A king succeeded by his sister\'s son, with the eparch of Nobatia and other officials of Byzantine title; from 1276 under Mamluk pressure', '国王由其姊妹之子继承，诺巴提亚总督等官员用拜占庭头衔；1276年起受马穆鲁克压力', PR),
    (MAK, 'language', 'lang.old_nubian', 'official', 450, 1500, 'Old Nubian, written in the Coptic alphabet from the 8th century and the court\'s language after the 11th-century "Nubisation"', '古努比亚语，8世纪起以科普特字母书写，11世纪“努比亚化”后为宫廷语言', PR),
    (MAK, 'language', 'lang.ancient_greek', 'liturgical', 568, 1500, 'Greek in the church and in royal titles', '希腊语用于教会与王衔', C),
    (MAK, 'religion', 'rel.african_traditional', 'official', 450, 568, 'Nubian religion before the conversion (the infobox: animism)', '改宗前之努比亚宗教（信息框：万物有灵）', DI),
    (MAK, 'religion', 'rel.eastern_orthodoxy', 'official', 568, 700, 'Chalcedonian Christianity from the conversion (John of Biclar)', '改宗起之迦克墩派基督教（比克拉之约翰）', PR),
    (MAK, 'religion', 'rel.oriental_orthodoxy', 'official', 700, 1500, 'Coptic (Miaphysite) Christianity from Merkurios; Barshanbu\'s Islam (1316–1331) did not last', '自墨库里奥斯起之科普特（一性论）基督教；巴尔尚布之伊斯兰教（1316—1331年）未能持久', PR),
    (MAK, 'ethnic_group', 'eth.nubian', 'ruling', 450, 1500, 'The Nubian royal house (the Banu Kanz kings of 1318–1328 descended from it through the female line)', '努比亚王室（1318—1328年之巴努坎兹诸王经母系出自此）', C),
    # Alodia
    (ALO, 'government_type', 'gov.mon.absolute', '', 550, 1500, 'A powerful king with provincial governors he appointed and vassal kings (the Gash)', '强有力之国王，任命地方总督，并有附庸王（加什）', PR),
    (ALO, 'language', 'lang.old_nubian', 'official', 550, 1500, 'Nubian (an Alodian dialect) beside Greek', '努比亚语（阿勒底亚方言），与希腊语并用', DI),
    (ALO, 'language', 'lang.ancient_greek', 'liturgical', 580, 1500, 'Greek in the church', '希腊语用于教会', PR),
    (ALO, 'religion', 'rel.african_traditional', 'official', 550, 580, 'Nubian religion before the conversion', '改宗前之努比亚宗教', DI),
    (ALO, 'religion', 'rel.oriental_orthodoxy', 'official', 580, 1500, 'Miaphysite Christianity from Longinus\' mission (580)', '自隆吉努斯传教（580年）起之基督一性论', C),
    (ALO, 'ethnic_group', 'eth.nubian', 'ruling', 550, 1500, 'Nubians; a multi-ethnic state with Beja and other peoples (Ibn Hawqal)', '努比亚人；含贝扎等族之多民族国家（伊本·豪卡勒）', PR),
    # Kerma
    (KER, 'government_type', 'gov.mon.absolute', '', -2000, -1504, 'A centralised kingship with royal tumuli, sacrificed retainers and cattle tribute', '集权王权，有王室墓冢、殉葬侍从与牛之贡献', PR),
    (KER, 'religion', 'rel.african_traditional', 'official', -2000, -1504, 'The Kerma religion (the deffufa temples, animal cults of rams, lions and winged beasts)', '克尔玛宗教（德富法神庙，公羊、狮与有翼兽之动物崇拜）', DI),
    (KER, 'ethnic_group', 'eth.nubian', 'ruling', -2000, -1504, 'The people of Kush (the Kerma culture); their language is unknown (Eastern Sudanic or Cushitic proposed)', '库施之民（克尔玛文化）；其语言不详（或谓东苏丹语支或库希特语族）', DI),
    # the Blemmyan kingdom
    (BLE, 'government_type', 'gov.confed.tribal', '', 394, 450, 'Kings over the phylarchs of separate tribes, with court officials and scribes; they taxed and granted exemptions', '诸王统辖各部族之部落长，有廷臣与书吏；征税并免税', PR),
    (BLE, 'language', 'lang.ancient_greek', 'official', 394, 450, 'Greek in the royal letters and inscriptions (with Meroitic at Kalabsha)', '王室书信与铭文用希腊语（卡拉布沙亦用麦罗埃语）', PR),
    (BLE, 'language', 'lang.beja', 'predominant', 394, 450, 'Blemmyan, an early form of Beja (Rilly)', '布伦米语，贝扎语之早期形式（里利）', DI),
    (BLE, 'religion', 'rel.ancient_egyptian_religion', 'official', 394, 450, 'Isis of Philae and Mandulis of Kalabsha', '菲莱之伊西斯与卡拉布沙之曼杜利斯', C),
    (BLE, 'ethnic_group', 'eth.blemmyes', 'ruling', 394, 450, 'The Blemmyes', '布伦米人', C),
    # al-Abwab
    (ABW, 'government_type', 'gov.mon.absolute', '', 1268, 1367, 'A king (Adur) who made war and treaties with Makuria and the Mamluks', '与马库里亚及马穆鲁克交战议和之国王（阿杜尔）', PR),
    (ABW, 'language', 'lang.old_nubian', 'predominant', 1268, 1367, 'Nubian', '努比亚语', DI),
    (ABW, 'religion', 'rel.oriental_orthodoxy', 'official', 1268, 1367, 'Christian by al-Qalqashandi\'s account and the pottery; King Adur was probably a Muslim', '据盖勒格尚迪之记述与陶器为基督教；国王阿杜尔或为穆斯林', DI),
    (ABW, 'ethnic_group', 'eth.nubian', 'ruling', 1268, 1367, 'Nubians, with Arab tribes settling from the 14th century', '努比亚人，14世纪起有阿拉伯部落定居', PR)]
for pid_, attr, val, role, s, e, nen, nzh, cert in ATT:
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert)
CAP = [(KUSH, 'place.napata', 'seat', -780, -712, 'Napata at Jebel Barkal, with the royal cemetery of El-Kurru', '博尔戈尔山之纳帕塔，有埃尔库鲁王陵', C),
       (KUSH, 'place.memphis', 'seat', -712, -671, 'Memphis, the residence of the Twenty-fifth Dynasty kings in Egypt (Shebitku moved there)', '孟菲斯，第二十五王朝诸王在埃及之居所（谢比特库迁此）', PR),
       (KUSH, 'place.napata', 'secondary', -712, -671, 'Napata, the coronation and burial city', '纳帕塔，加冕与埋葬之城', C),
       (KUSH, 'place.napata', 'seat', -671, -591, 'Napata, after the loss of Egypt', '纳帕塔，失埃及之后', C),
       (KUSH, 'place.meroe', 'seat', -591, 350, 'Meroë, the royal residence from the 6th century BCE (the infobox: 591 BC) and the royal cemetery from c. 270', '麦罗埃，前6世纪起为王居（信息框：前591年），约前270年起为王陵', PR),
       (KUSH, 'place.napata', 'secondary', -591, -270, 'Napata, where the kings were crowned and buried (Nuri)', '纳帕塔，诸王加冕与埋葬（努里）之地', C),
       (NOB, 'place.faras', 'seat', 450, 630, 'Pakhoras (Faras), the capital from Silko\'s time', '帕霍拉斯（法拉斯），西尔科时起为都城', PR),
       (MAK, 'place.napata', 'seat', 450, 500, 'The Napata region, the power base before the court moved to Dongola', '纳帕塔地区，朝廷迁栋古拉前之权力根基', DI),
       (MAK, 'place.old_dongola', 'seat', 500, 1365, 'Dongola, founded as the royal fortress in the late 5th century', '栋古拉，5世纪末作为王堡而建', C),
       (MAK, 'place.gebel_adda', 'seat', 1365, 1500, 'Daw (probably Gebel Adda) after the civil war of 1365', '1365年内战后之道（或即盖贝勒阿达）', PR),
       (ALO, 'place.soba', 'seat', 550, 1500, 'Soba; in the 13th–14th centuries Arab writers name capitals Waylula and Kusha', '索巴；13—14世纪阿拉伯作者称其都为韦卢拉与库沙', PR),
       (KER, 'place.kerma', 'seat', -2000, -1504, 'Kerma', '克尔玛', C),
       (BLE, 'place.talmis', 'seat', 394, 450, 'Talmis (Kalabsha), the Blemmyan capital', '塔尔米斯（卡拉布沙），布伦米都城', PR)]
for pid_, pl, role, s, e, nen, nzh, cert in CAP:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (KUSH, 'historiographic', 'Napatan kingdom', '纳帕塔王国', -780, -270, 'The Middle and Late Napatan periods (burials at Napata)', '中、晚期纳帕塔时期（葬于纳帕塔）'),
        (KUSH, 'historiographic', 'Twenty-fifth Dynasty of Egypt', '埃及第二十五王朝', -730, -656, 'The Kushite kings as pharaohs of Egypt', '库施诸王为埃及法老'),
        (KUSH, 'historiographic', 'Kingdom of Meroë', '麦罗埃王国', -270, 350, 'The Meroitic period (burials at Meroë); Greek writers\' "Aethiopia"', '麦罗埃时期（葬于麦罗埃）；希腊作者所谓“埃塞俄比亚”'),
        (NOB, 'alternative', 'Nobadia', '诺巴迪亚', 400, 630, 'Greek Nobadia; Old Nubian Migin', '希腊语诺巴迪亚；古努比亚语米金'),
        (MAK, 'official', 'Dotawo', '多塔沃', 1186, 1500, 'The kingdom\'s own name in Old Nubian documents from the 1180s to the 1490s (S287: the same polity, S284 C052)', '1180年代至1490年代古努比亚语文书中之王国自称（S287：同一政体，S284 C052）'),
        (MAK, 'alternative', 'al-Muqurra', '穆古拉', 652, 1500, 'The Arabic name', '阿拉伯语名'),
        (MAK, 'historiographic', 'Kingdom of Dongola', '栋古拉王国', 500, 1365, 'After the capital', '因都城而名'),
        (ALO, 'alternative', 'Alwa', '阿尔瓦', 550, 1500, 'Arabic ʿAlwa; Old Nubian Aroua', '阿拉伯语阿尔瓦；古努比亚语阿鲁阿'),
        (KER, 'historiographic', 'Kush', '库施', -2000, -1504, 'The Egyptian name of the kingdom; Kerma is the modern name of its capital', '王国之埃及称谓；克尔玛为其都城之今名')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
EGY, UEG = 93.3, 30
K8 = ('Cliopatria "Kingdom of Kush" −800 to −701 (the Nile valley from the Second Cataract to the Butana with its deserts)', 'Cliopatria“Kingdom of Kush”前800—前701年（自第二瀑布至布塔纳之尼罗河谷及其沙漠）')
K6 = ('Cliopatria "Kingdom of Kush" −630 to 337, one polygon for the whole Late Napatan and Meroitic kingdom', 'Cliopatria“Kingdom of Kush”前630—337年，晚期纳帕塔与麦罗埃王国共用一多边形')
NP = ('no population figure is known for ancient or medieval Nubia (Obłuski, BMCR 2015.01.31); scaled to the settled valley', '古代与中世纪努比亚无人口数据（奥布乌斯基，BMCR 2015.01.31）；按定居河谷推算')
KUSH_A, KUSH_A6 = 336.7, 336.4
def kd(add, en, zh, yr):
    return (round(KUSH_A + add, 1), yr, 'derived', ';'.join((CLIO, W)), PR, f'derived: Kush {KUSH_A:g} ({K8[0]}) plus {en}', f'推算：库施{KUSH_A:g}（{K8[1]}）加{zh}')
MEAS = {}
MEAS[KUSH] = [(KUSH_A, -760, 'gis', CLIO, PR, *K8, 0.8, -760, 'estimate', POPS, DI, *NP),
              (*kd(UEG, 'Upper Egypt (30, the S286 basis for the Theban kingdom)', '上埃及（30，S286底比斯王国之基准）', -720),
               2.1, -720, 'derived', ';'.join((POPS, 'snape_population_butzer')), DI, 'Kush about 0.8 plus Upper Egypt about 1.3 (the S286 estimate)', '库施约0.8加上埃及约1.3（S286之估计）'),
              (*kd(EGY, f'Egypt proper ({EGY:g}, the B1 basis)', f'埃及本土（{EGY:g}，B1基准）', -700),
               4.7, -700, 'derived', ';'.join((POPS, 'snape_population_butzer')), DI, 'Kush about 0.8 plus Egypt 3.9 (linear between Butzer\'s 2.9 million in 1250 BC and 4.9 in 150 BC, through Snape)',
               '库施约0.8加埃及3.9（据斯内普，于布策尔前1250年之290万与前150年之490万间线性插值）'),
              (*kd(UEG, 'Upper Egypt (30), held through Thebes until 656', '上埃及（30），经底比斯据至前656年', -665),
               2.2, -665, 'derived', ';'.join((POPS, 'snape_population_butzer')), DI, 'Kush about 0.8 plus Upper Egypt about 1.4 (35% of the interpolated Butzer figure)', '库施约0.8加上埃及约1.4（布策尔插值之35%）'),
              (KUSH_A6, -630, 'gis', CLIO, PR, *K6, 0.8, -630, 'estimate', POPS, DI, *NP),
              (KUSH_A6, -500, 'gis', CLIO, PR, *K6, 0.8, -500, 'estimate', POPS, DI, *NP),
              (KUSH_A6, -350, 'gis', CLIO, PR, *K6, 0.8, -350, 'estimate', POPS, DI, *NP),
              (KUSH_A6, -150, 'gis', CLIO, PR, *K6, 1.0, -150, 'estimate', POPS, DI, NP[0] + '; the Meroitic growth of the Butana and the saqia', NP[1] + '；麦罗埃时期布塔纳之发展与水车'),
              (KUSH_A6, 50, 'gis', CLIO, PR, *K6, 1.0, 50, 'estimate', POPS, DI, NP[0] + '; the Meroitic growth of the Butana and the saqia', NP[1] + '；麦罗埃时期布塔纳之发展与水车'),
              (KUSH_A6, 300, 'gis', CLIO, DI, K6[0] + '; the kingdom was shrinking to the Butana', K6[1] + '；王国已缩至布塔纳', 0.8, 300, 'estimate', POPS, DI, *NP)]
MEAS[KER] = [(40, -1950, 'estimate', SRCE, DI, 'Upper Nubia from the Third Cataract to the Dongola reach; no Cliopatria layer', '自第三瀑布至栋古拉河段之上努比亚；Cliopatria无图层',
              0.1, -1950, 'estimate', POPS, DI, *NP),
             (40, -1750, 'estimate', SRCE, DI, 'Upper Nubia from Sai to the Fourth Cataract, with the Egyptian frontier at Semna', '自赛伊至第四瀑布之上努比亚，埃及边界在塞姆纳',
              0.15, -1750, 'estimate', POPS, DI, *NP),
             (80, -1575, 'estimate', SRCE, DI, 'the valley from Elephantine to beyond the Fourth Cataract ("as extensive as Egypt" in length)', '自象岛至第四瀑布以远之河谷（长度“与埃及相当”）',
              0.25, -1575, 'estimate', POPS, DI, *NP)]
MAK_A, MAK_A0 = 212.6, 65.3
M6 = ('Cliopatria "Makuria" 656–1406 (with Nobatia, from the First to beyond the Fourth Cataract)', 'Cliopatria“Makuria”656—1406年（含诺巴提亚，自第一瀑布至第四瀑布以远）')
M0 = ('Cliopatria "Makuria" 347–655, before the union with Nobatia', 'Cliopatria“Makuria”347—655年，与诺巴提亚合并之前')
MEAS[MAK] = [(MAK_A0, 500, 'gis', CLIO, PR, *M0, 0.3, 500, 'estimate', POPS, DI, *NP),
             (MAK_A0, 600, 'gis', CLIO, PR, *M0, 0.35, 600, 'estimate', POPS, DI, *NP),
             (MAK_A, 680, 'gis', CLIO, PR, *M6, 0.6, 680, 'estimate', POPS, DI, NP[0] + '; with Nobatia', NP[1] + '；含诺巴提亚'),
             (MAK_A, 800, 'gis', CLIO, PR, *M6, 0.6, 800, 'estimate', POPS, DI, NP[0] + '; with Nobatia', NP[1] + '；含诺巴提亚'),
             (MAK_A, 900, 'gis', CLIO, PR, *M6, 0.7, 900, 'estimate', POPS, DI, NP[0] + '; the 9th–11th-century peak', NP[1] + '；9—11世纪之盛期'),
             (MAK_A, 1050, 'gis', CLIO, PR, *M6, 0.7, 1050, 'estimate', POPS, DI, NP[0] + '; the 9th–11th-century peak', NP[1] + '；9—11世纪之盛期'),
             (MAK_A, 1200, 'gis', CLIO, PR, *M6, 0.6, 1200, 'estimate', POPS, DI, NP[0] + '; Lower Nubia ravaged in 1172–1175', NP[1] + '；下努比亚于1172—1175年遭蹂躏'),
             (MAK_A, 1300, 'gis', CLIO, DI, *M6, 0.5, 1300, 'estimate', POPS, DI, NP[0] + '; the Mamluk wars and the Arab migrations', NP[1] + '；马穆鲁克战争与阿拉伯人迁入'),
             (60, 1400, 'estimate', SRCM, DI, 'Lower Nubia from Gebel Adda to the Second Cataract; Cliopatria keeps the whole kingdom (212.6) to 1506', '自盖贝勒阿达至第二瀑布之下努比亚；Cliopatria至1506年仍绘整个王国（212.6）',
              0.2, 1400, 'estimate', POPS, DI, *NP)]
N6 = ('Cliopatria "Nobatia" 347–655 (Lower Nubia with its deserts)', 'Cliopatria“Nobatia”347—655年（下努比亚及其沙漠）')
MEAS[NOB] = [(147.5, 500, 'gis', CLIO, PR, *N6, 0.1, 500, 'estimate', POPS, DI, *NP),
             (147.5, 600, 'gis', CLIO, PR, *N6, 0.12, 600, 'estimate', POPS, DI, *NP)]
A6 = ('Cliopatria "Alodia" 347–1506 (the Gezira and the Butana)', 'Cliopatria“Alodia”347—1506年（杰济拉与布塔纳）')
MEAS[ALO] = [(123.8, 570, 'gis', CLIO, PR, *A6, 0.4, 570, 'estimate', POPS, DI, *NP),
             (123.8, 900, 'gis', CLIO, PR, *A6, 0.5, 900, 'estimate', POPS, DI, NP[0] + '; "an uninterrupted chain of villages" (Ibn Hawqal)', NP[1] + '；“村落连绵不绝”（伊本·豪卡勒）'),
             (123.8, 1250, 'gis', CLIO, DI, *A6, 0.4, 1250, 'estimate', POPS, DI, *NP),
             (80, 1400, 'estimate', SRCM, DI, 'without al-Abwab in the north; Cliopatria keeps the whole kingdom (123.8) to 1506', '不含北部之阿布瓦卜；Cliopatria至1506年仍绘整个王国（123.8）',
              0.3, 1400, 'estimate', POPS, DI, *NP)]
MEAS[BLE] = [(20, 420, 'estimate', SRCB, DI, 'the Nile valley from the Phoinikon to Prima (Qasr Ibrim); no Cliopatria layer', '自弗尼孔至普里马（伊布里姆堡）之尼罗河谷；Cliopatria无图层',
              0.05, 420, 'estimate', POPS, DI, *NP)]
MEAS[ABW] = [(40, 1300, 'estimate', SRCA, DI, 'the valley between Abu Hamad and the Atbara; no Cliopatria layer', '阿布哈迈德与阿特巴拉河之间之河谷；Cliopatria无图层',
              0.1, 1300, 'estimate', POPS, DI, *NP)]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OURS = set()
for pid_ in ALL:
    for m_ in [r for r in d.t['measures'] if r['scope_id'] == pid_]:
        d.delete_measure(m_['scope_id'], reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer and estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层与估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
D26, AYY, ABB = 'P00077', 'P00541', 'P00313'
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision=CI, end_precision=CI, note_en=nen, note_zh=nzh,
                              source=src, links=links, **kw))
for eid, pid_, role, mk in [('E06006', KUSH, 'party', PH_), ('E06008', KUSH, 'party', PH_), ('E02796', KUSH, 'affected', PH_), ('E06010', KUSH, 'affected', PH_),
                            ('E05988', KER, 'affected', PH_)]:
    d.link_event(eid, pid_, role, mk, source=SRCK if pid_ == KUSH else SRCE)
ev('Unification of Kush under Alara', '阿拉拉统一库施', 'evt.unification', -780, -780, [(KUSH, 'party', ST_)],
   'Alara, the first named king of Kush, united the Napatan chiefdoms around Jebel Barkal; his successors honoured him as the founder of the dynasty.',
   '库施首位具名之王阿拉拉以博尔戈尔山为中心统一纳帕塔诸酋邦；其后继者尊之为王朝始祖。', SRCK, place_id='place.napata', certainty=DI)
ev('Psamtik II\'s campaign against Kush', '普萨美提克二世远征库施', 'evt.invasion', -593, -593, [(D26, 'party', ''), (KUSH, 'affected', '')],
   'Psamtik II\'s army, with Greek and Carian mercenaries who left graffiti at Abu Simbel, marched to Napata under Aspelta.',
   '普萨美提克二世之军（其希腊与卡里亚雇佣兵于阿布辛拜勒留有涂鸦）于阿斯佩尔塔时进抵纳帕塔。', SRCK)
ev('Transfer of the Kushite royal residence to Meroë', '库施王居迁至麦罗埃', 'evt.reform', -591, -591, [(KUSH, 'party', PH_)],
   'After the Egyptian raid on Napata the kings made Meroë their residence, while burials and coronations continued at Napata.',
   '埃及袭掠纳帕塔后诸王以麦罗埃为居所，然葬礼与加冕仍在纳帕塔。', SRCK, place_id='place.meroe', certainty=DI)
ev('Accession of Harsiotef', '哈尔西奥泰夫即位', 'evt.succession', -404, -404, [(KUSH, 'party', PH_)],
   'Harsiotef began a reign of at least 35 years, recorded on his stela at Jebel Barkal with wars against desert peoples.',
   '哈尔西奥泰夫开始其至少35年之统治，其博尔戈尔山碑记载对沙漠民族之战。', SRCK, certainty=DI)
ev('Royal burials moved to Meroë', '王陵迁至麦罗埃', 'evt.reform', -270, -270, [(KUSH, 'party', PH_)],
   'Arakamani (Ergamenes I) was buried at Meroë, the first king not buried at Napata; Greek writers knew him as a king who broke with the priests.',
   '阿拉卡马尼（厄尔加美涅斯一世）葬于麦罗埃，为首位不葬纳帕塔之王；希腊作者记其与祭司决裂。', SRCK, place_id='place.meroe', certainty=DI)
ev('Meroitic–Roman war', '麦罗埃—罗马战争', 'evt.war', -25, -21, [(KUSH, 'party', PH_), (ROM, 'party', '')],
   'Kushite forces under the kandake took Syene and Philae; Petronius raided to Napata; peace at Samos gave up the Roman tribute and fixed the border.',
   '坎迪斯所率库施军攻取赛伊尼与菲莱；佩特罗尼乌斯袭至纳帕塔；萨摩斯之和约免除对罗马之贡赋并定边界。', SRCK)
ev('Accession of Teqorideamani', '特科里德阿马尼即位', 'evt.succession', 249, 249, [(KUSH, 'party', PH_)],
   'A graffito at Philae dates Teqorideamani\'s accession to 249, the first securely dated Meroitic reign of the late period.',
   '菲莱之涂鸦定特科里德阿马尼即位于249年，为晚期首个确切可定年之麦罗埃王。', SRCK)
ev('Aksumite campaign in Nubia', '阿克苏姆远征努比亚', 'evt.invasion', 350, 350, [(AKS, 'party', ''), (KUSH, 'affected', EN_)],
   'Ezana of Aksum defeated the Nubians and marched to the confluence of the Nile and the Atbara, plundering Kushite towns; Kush disappeared from the record.',
   '阿克苏姆之埃扎纳击败努比亚人，进至尼罗河与阿特巴拉河之汇流处，劫掠库施城镇；库施自此不见于记载。', SRCK, certainty=DI)
ev('Rise of the kingdom of Kush at Kerma', '库施王国兴起于克尔玛', 'evt.unification', -2000, -2000, [(KER, 'party', ST_)],
   'Kerma grew into a walled royal town ruling Upper Nubia; Egyptian records begin to name the land of Kush.',
   '克尔玛发展为统治上努比亚之有城墙王城；埃及记载开始称库施之地。', SRCE, place_id='place.kerma', certainty=DI)
ev('Kushite occupation of the Lower Nubian fortresses', '库施占领下努比亚诸要塞', 'evt.annexation', -1650, -1650, [(KER, 'party', PH_)],
   'As Egyptian control collapsed, Kerma took the forts of Wawat; their Egyptian garrisons, such as the family of Ka at Buhen, served the ruler of Kush.',
   '埃及控制瓦解，克尔玛取瓦瓦特诸要塞；其埃及守军，如布亨之卡氏家族，改事库施统治者。', SRCE, certainty=DI)
ev('Kushite raid into Upper Egypt', '库施袭掠上埃及', 'evt.invasion', -1575, -1575, [(KER, 'party', ''), (NK, 'affected', '')],
   'An army of Kush with Medjay and Puntite allies struck deep into Upper Egypt, as told in the tomb of Sobeknakht II at Elkab.',
   '库施军偕梅贾与蓬特盟友深入上埃及，事见埃尔卡布之索贝克纳赫特二世墓。', SRCE, certainty=DI)
ev('Thutmose I\'s conquest of Kerma', '图特摩斯一世征服克尔玛', 'evt.invasion', -1504, -1504, [(NK, 'party', ''), (KER, 'affected', EN_)],
   'Thutmose I destroyed Kerma and set his frontier at Kurgus beyond the Fourth Cataract; Nubia became an Egyptian province under the viceroy of Kush.',
   '图特摩斯一世毁克尔玛，立界于第四瀑布以远之库尔古斯；努比亚成为库施总督治下之埃及行省。', SRCE)
ev('Blemmyan occupation of Talmis', '布伦米人占领塔尔米斯', 'evt.invasion', 394, 394, [(BLE, 'party', ST_)],
   'By 394 the Blemmyes held Talmis (Kalabsha) and its neighbourhood with the emerald mines of the Eastern Desert (Epiphanius of Salamis).',
   '至394年布伦米人已据塔尔米斯（卡拉布沙）及其周边与东部沙漠之祖母绿矿（萨拉米斯之伊皮法尼乌斯）。', SRCB, place_id='place.talmis', certainty=DI)
ev('Silko\'s victory over the Blemmyes', '西尔科战胜布伦米人', 'evt.war', 450, 450, [(NOB, 'party', ''), (BLE, 'affected', EN_)],
   'Silko, "kinglet of the Nobatae and all the Ethiopians", fought the Blemmyes three times, took Talmis and Taphis and drove them into the Eastern Desert.',
   '西尔科，“诺巴泰人及全埃塞俄比亚人之小王”，三战布伦米人，取塔尔米斯与塔菲斯，将其逐入东部沙漠。', SRCB, place_id='place.talmis', certainty=DI)
ev('Conversion of Nobatia', '诺巴提亚改宗', 'evt.conversion', 543, 543, [(NOB, 'party', PH_)],
   'The Miaphysite mission of Julian, sent by Empress Theodora, converted the king of Nobatia (John of Ephesus).',
   '狄奥多拉皇后所遣尤利安之一性论传教团使诺巴提亚王改宗（以弗所之约翰）。', SRCM, certainty=C)
ev('Conversion of Makuria', '马库里亚改宗', 'evt.conversion', 568, 568, [(MAK, 'party', PH_)],
   'Makuria "received the faith of Christ" in its Chalcedonian form (John of Biclar); a Makurian embassy reached Constantinople in 573.',
   '马库里亚以迦克墩派形式“接受基督之信仰”（比克拉之约翰）；573年马库里亚使团抵君士坦丁堡。', SRCM)
ev('Conversion of Alodia', '阿勒底亚改宗', 'evt.conversion', 580, 580, [(ALO, 'party', PH_), (NOB, 'party', '')],
   'At the king of Alodia\'s request Longinus, bishop of Nobatia, travelled south and baptised the king, his family and the nobles.',
   '应阿勒底亚王之请，诺巴提亚主教隆吉努斯南行，为国王、王室与贵族施洗。', SRCM, certainty=C)
ev('Union of Nobatia with Makuria', '诺巴提亚并入马库里亚', 'evt.annexation', 630, 630, [(MAK, 'party', PH_), (NOB, 'affected', EN_)],
   'Weakened by the fall of Egypt to the Sasanians, Nobatia passed to Makuria; it remained a separate eparchate governed from Faras and Qasr Ibrim.',
   '诺巴提亚因埃及陷于萨珊而衰弱，归于马库里亚；其仍为独立之总督辖区，自法拉斯与伊布里姆堡治理。', SRCM, certainty=DI)
ev('Siege of Dongola and the Baqt', '栋古拉之围与《巴克特》', 'evt.treaty', 652, 652, [(MAK, 'party', ''), (RAS, 'party', '')],
   'Abd Allah ibn Sa\'d besieged Dongola but could not take the citadel; he and King Qalidurut agreed the Baqt, a truce with an annual exchange of goods.',
   '阿卜杜拉·伊本·萨阿德围栋古拉而不能克其内城；其与卡利杜鲁特王订立《巴克特》，为每年交换物资之休战协定。', SRCM, place_id='place.old_dongola')
ev('Accession of Kyriakos', '基里亚科斯即位', 'evt.succession', 747, 747, [(MAK, 'party', PH_)],
   'After the short reigns that followed Zacharias\' abdication, Kyriakos took the throne and soon led a campaign into Egypt for the imprisoned patriarch.',
   '扎哈里亚斯逊位后诸王短暂，基里亚科斯登基，旋为被囚之宗主教远征埃及。', SRCM, certainty=DI)
ev('Georgios I\'s embassy to Baghdad', '乔治奥斯一世出使巴格达', 'evt.treaty', 835, 836, [(MAK, 'party', PH_), (ABB, 'party', '')],
   'Faced with a demand for fourteen years of arrears, Zacharias III sent his crowned son Georgios to the caliph, who remitted the debt and made the Baqt triennial.',
   '面对十四年欠款之索偿，扎哈里亚斯三世遣已加冕之子乔治奥斯赴哈里发处，哈里发免其欠款并改《巴克特》为三年一付。', SRCM)
ev('Al-Aswani\'s embassy to Makuria', '阿斯瓦尼出使马库里亚', 'evt.treaty', 969, 969, [(MAK, 'party', PH_), (FAT, 'party', '')],
   'The Fatimid envoy Ibn Salim al-Aswani obtained the renewal of the Baqt; the king refused to convert to Islam.', '法蒂玛使节伊本·萨利姆·阿斯瓦尼使《巴克特》得以续订；国王拒绝改信伊斯兰教。', SRCM)
ev('Ayyubid–Makurian war', '阿尤布—马库里亚战争', 'evt.war', 1172, 1175, [(MAK, 'party', PH_), (AYY, 'party', '')],
   'Nubians sacked Aswan; Turan-Shah took Qasr Ibrim (1173) and its Kurdish garrison raided Lower Nubia until the confrontation at Adindan (1175).',
   '努比亚人洗劫阿斯旺；图兰沙攻取伊布里姆堡（1173年），其库尔德守军袭掠下努比亚，至阿丁丹对峙（1175年）。', SRCM)
ev('Battle of Dongola (1276)', '栋古拉之战（1276年）', 'evt.battle', 1276, 1276, [(MAK, 'affected', PH_), (MAM, 'party', ''), (ABW, 'party', '')],
   'Baybars\' army defeated King David at Dongola and installed Mashkouda as a vassal; Adur of al-Abwab captured the fleeing David and handed him over.',
   '拜巴尔斯之军于栋古拉击败大卫王，立马什库达为附庸；阿布瓦卜之阿杜尔擒获出逃之大卫并将其交出。', SRCM, place_id='place.old_dongola', certainty=C)
ev('Makurian civil war of 1365–1366', '1365—1366年马库里亚内战', 'evt.civil_war', 1365, 1366, [(MAK, 'party', PH_), (MAM, 'party', '')],
   'Rival claimants with the Banu Kanz and the Banu Ikrima fought over Dongola, which was devastated; the court moved to Daw (Gebel Adda).',
   '与巴努坎兹及巴努伊克里马结盟之对立觊觎者争夺栋古拉，城遭毁；朝廷迁至道（盖贝勒阿达）。', SRCM)
ev('Damadim invasion of Alodia', '达马迪姆入侵阿勒底亚', 'evt.invasion', 1220, 1220, [(ALO, 'affected', PH_)],
   'A people from the south called the Damadim attacked Nubia (Ibn Sa\'id); Soba may have been taken and damaged.', '南方之达马迪姆人进攻努比亚（伊本·赛义德）；索巴或遭攻陷与破坏。', SRCM, certainty=DI)
ev('Secession of al-Abwab', '阿布瓦卜分离', 'evt.independence', 1268, 1268, [(ABW, 'party', ST_), (ALO, 'affected', PH_)],
   'Alodia\'s northern province al-Abwab appears as an independent kingdom, where David of Makuria banished his uncle\'s sons.', '阿勒底亚北部之阿布瓦卜省以独立王国出现，马库里亚之大卫流放其舅诸子于此。', SRCA, certainty=DI)
ev('Fall of Soba', '索巴陷落', 'evt.invasion', 1500, 1500, [(ALO, 'affected', EN_)],
   'Soba, already largely ruined, fell to the Arabs of Abdallah Jammah or to the Funj, ending Alodia; the Funj founded their sultanate at Sennar.',
   '已大半荒废之索巴陷于阿卜杜拉·贾马之阿拉伯人或丰吉人，阿勒底亚告终；丰吉人于森纳尔建苏丹国。', SRCM, place_id='place.soba', certainty=DI)

# ------------------------------------------------------------------ 8. records (exclusions.csv): S284 C042, C047, C051
X_NEW = []
def X(**kw):
    X_NEW.append(d.add_exclusion(region_id='reg.north_africa', start_precision=CI, end_precision=CI, **kw))
X(name_en='Beja kingdoms of the Eastern Desert (Naqis, Baqlin, Bazin, Jarin, Qita\'a; 9th–11th centuries)', name_zh='东部沙漠之贝扎诸王国（纳基斯、巴克林、巴津、贾林、齐塔阿；9—11世纪）',
  start=830, end=1100, outcome='i4', related_polity_id=ALO, source=SRCB,
  reason_en='Tested (S284 C042): six kingdoms between Aswan and the Eritrean lowlands named by al-Yaqubi (c. 890), each with a king, one at war with Alodia; '
  'no king is named in two dated years and no region is agreed for each, so they fail the foreign-records note (v1.42) and are i4; the Eritrean '
  'kingdoms (Naqis, Tankish) and the later Belew go to G15 (S287)',
  reason_zh='检验（S284 C042）：雅古比（约890年）所记阿斯旺至厄立特里亚低地间之六王国，各有其王，其一与阿勒底亚交战；无一王见于两个可定年之年份，各国亦无公认地域，'
  '故不合外国记载注（v1.42），记为i4；厄立特里亚诸国（纳基斯、坦基什）与其后之贝卢归G15（S287）')
X(name_en='Banu Kanz, the Kanz al-Dawla emirs of Aswan and Maris (c. 1006–1412)', name_zh='巴努坎兹，阿斯旺与马里斯之坎兹·道拉埃米尔（约1006—1412年）',
  start=1006, end=1412, outcome='i5_v3', related_polity_id=FAT, source=SRCB,
  reason_en='Tested (S284 C047): the frontier emirs held Aswan, Wadi Allaqi and the mines with the hereditary title Kanz al-Dawla granted by the Fatimids '
  '(1006), but reported to the governor of Qus and acted for the caliphs in tax, trade and diplomacy (I5 V3); after their revolt failed (1174) they '
  'lived in Maris under Makuria, and their chief Kanz ad-Dawla reigned as king of Makuria 1318–1328 (rows of P00283); after 1365 they were raiding '
  'tribes until the Hawwara replaced them. The earlier mining principality of al-Umari (c. 855–880), which twice defeated Ibn Tulun, had a single '
  'ruler and no succession (i4) (S287)',
  reason_zh='检验（S284 C047）：边境埃米尔以法蒂玛所授（1006年）之世袭称号坎兹·道拉据阿斯旺、阿拉基干河与矿区，然受库斯总督节制，为哈里发办理税收、贸易与外交（I5 V3）；'
  '起事失败（1174年）后居马库里亚治下之马里斯，其首领坎兹·道拉于1318—1328年为马库里亚王（P00283之行）；1365年后为劫掠部落，至为豪瓦拉人取代。此前奥马里之矿区政权'
  '（约855—880年）两败伊本·图伦，然仅一主而无继承（i4）（S287）')
X(name_en='Daju kingdom of Darfur (c. 1150–1450)', name_zh='达尔富尔之达朱王国（约1150—1450年）', start=1150, end=1450, outcome='i4', related_polity_id=TUN, source=SRCB,
  reason_en='Tested (S284 C051): the kings (Gitar or Kosbur, Umar Kassifuroge, Ahmad al-Daj) are known only from traditions recorded in the 19th–20th '
  'centuries; the Arab notices from al-Idrisi (1154) to al-Maqrizi name a people with two towns, not a ruler in two dated years: i4 (foreign-records '
  'note v1.42; no tier B without a dated record). The Tunjur (P00693) followed (S287)',
  reason_zh='检验（S284 C051）：其王（吉塔尔或科斯布尔、乌马尔·卡西富罗格、艾哈迈德·达吉）仅知于19—20世纪所录之传说；自伊德里西（1154年）至马克里齐之阿拉伯记载仅记一有两城之民族，'
  '无王见于两个可定年之年份：i4（外国记载注v1.42；无可定年之记载则无B级）。其后为通朱尔（P00693）（S287）')

# ------------------------------------------------------------------ 9. relations, the personal union; administrations (W10): none
d.delete_relation(NOB, MAK, 'merged_into', '', reason='re-entered with its year (c. 630)', source=SRCM)
for f_, t_, typ, s_, e_, cert, nen, nzh in [
        (KER, NK, 'merged_into', -1504, '', PR, 'Thutmose I destroyed Kerma and annexed Nubia', '图特摩斯一世毁克尔玛并吞努比亚'),
        (BLE, NOB, 'merged_into', 450, '', DI, 'Silko and Aburni took Talmis and drove the Blemmyes into the desert', '西尔科与阿布尔尼取塔尔米斯并将布伦米人逐入沙漠'),
        (NOB, MAK, 'merged_into', 630, '', DI, 'Annexed under unknown circumstances; an eparchate of Makuria thereafter', '在不明情况下被兼并；此后为马库里亚之总督辖区'),
        (ABW, ALO, 'split_from', 1268, '', DI, 'The northern province became an independent kingdom', '北部省份成为独立王国'),
        (MAK, MAM, 'vassal_of', 1276, 1365, DI, 'Mashkouda swore fealty to Baybars; the sultans installed and deposed kings until the civil war', '马什库达向拜巴尔斯宣誓效忠；内战前诸苏丹废立国王')]:
    d.add_relation(f_, t_, typ, start=s_, end=e_, certainty=cert, source=SRC[f_], note_en=nen, note_zh=nzh)
UNI = d.add_union('Makuria and Alodia under Moses', '摩西治下之马库里亚—阿勒底亚联合', [(MAK, 1186, 1198), (ALO, 1186, 1198)], source=SRCM,
                  note_en='Moses, king of Makuria from 1155 and son of King Paul of Alodia, succeeded his father in Alodia before 1186, when he styled himself '
                  '"king of Alodia, Makuria, Nobadia …", and ruled both kingdoms until c. 1198; earlier unions of the two royal houses (al-Masudi, Ibn Hawqal) '
                  'are not dated',
                  note_zh='摩西自1155年为马库里亚王，系阿勒底亚王保罗之子，1186年前继其父为阿勒底亚王，是年自称“阿勒底亚、马库里亚、诺巴迪亚……之王”，兼治两国至约1198年；'
                  '两王室此前之联合（马苏迪、伊本·豪卡勒）无确年')

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24); flags (§7c)
for pid_, name, rel_, q, nen, nzh in [
        (KUSH, 'Kingdom of Kush', 'same', 'Q241790', 'Snapshots −1000 to 346 (336.4–336.7 thousand km²; 563.2 for −700 to −676 with the Egyptian deserts); the data has c. 780 BCE–350 CE (date_check: the layer starts with the Early Napatan period)',
         '快照前1000—346年（33.64万—33.67万平方公里；前700—前676年含埃及沙漠为56.32万）；本数据为约前780—350年（date_check：图层始于早期纳帕塔时期）'),
        (NOB, 'Nobatia', 'same', 'Q568523', 'Snapshots 347–655 (147.5 thousand km²); the data has c. 400–630 (date_check)', '快照347—655年（14.75万平方公里）；本数据为约400—630年（date_check）'),
        (MAK, 'Makuria', 'same', 'Q829356', 'Snapshots 347–1414 (65.3 thousand km² to 655, 212.6 from 656 with Nobatia; none 1279–1293)', '快照347—1414年（至655年为6.53万平方公里，656年起含诺巴提亚为21.26万；1279—1293年无）'),
        (MAK, 'Makuria Kingdom', 'same', 'Q829356', 'Snapshots 1415–1518 (212.6–240.9 thousand km²): the kingdom after 1365 drawn at its old extent and beyond 1500 (date_check)',
         '快照1415—1518年（21.26万—24.09万平方公里）：1365年后之王国仍按旧疆绘制并延至1500年后（date_check）'),
        (ALO, 'Alodia', 'same', 'Q449639', 'Snapshots 347–1506 (123.8 thousand km²); the data has c. 550–1500 (date_check)', '快照347—1506年（12.38万平方公里）；本数据为约550—1500年（date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)
d.add_flag(MAK, start=1276, end=1365, commons_file='The flag of the \'Kingdom of Dongola\' (Makuria) in the "Book of all kingdoms" (C. 1350).svg', evidence='depicted',
           source=SRCM, name_en='Flag of the Kingdom of Dongola (Book of Knowledge of All Kingdoms)', name_zh='栋古拉王国旗（《万国知识之书》）', certainty=DI,
           note_en='The banner the Castilian "Book of Knowledge of All Kingdoms" (c. 1350) gives to the "kingdom of Dongola"; dated to the kingdom\'s years at Dongola under the Mamluk interventions',
           note_zh='卡斯蒂利亚《万国知识之书》（约1350年）所绘“栋古拉王国”之旗；定于王国居栋古拉、受马穆鲁克干预之年代')

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with anchors no. 9 (Achaemenid Empire), 14 (Old Kingdom) and 15 (Eighth Dynasty) and with S285–S286.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
NT = g('C', 'Nile valley farming, iron and copper working of the period.', '当时尼罗河谷之农耕与铁、铜工艺。')
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
RT = {
  KUSH: [CC(g('C', 'Gold, cattle and Nile trade of Napata.', '纳帕塔之黄金、牛与尼罗河贸易。'), g('B', 'United Kush and took Upper Egypt.', '统一库施并取得上埃及。'),
            g('B', 'The Amun cult of Jebel Barkal and the El-Kurru tombs.', '博尔戈尔山阿蒙崇拜与埃尔库鲁王陵。'), NT, g('C', 'A royal house with kin succession.', '亲族继承之王室。'), OR),
         CC(g('B', 'Upper Egypt\'s revenue added to Kush.', '上埃及财源并入库施。'), g('A', 'Piye conquered Egypt and received the northern kings\' submission.', '皮耶征服埃及，受北方诸王臣服。'),
            g('B', 'The Victory Stela and the Jebel Barkal temple.', '胜利碑与博尔戈尔山神庙。'), NT, g('B', 'Overlordship through vassal kings and the God\'s Wife.', '经附庸王与神妻施行宗主统治。'), OR),
         CC(g('A', 'Egypt\'s grain and Nubia\'s gold under one crown.', '埃及谷物与努比亚黄金归于一王。'), g('B', 'Held Egypt for forty years; lost Memphis to Assyria.', '据埃及四十年；孟菲斯失于亚述。'),
            g('A', 'Taharqa\'s building at Karnak, Kawa and Jebel Barkal; an archaising revival.', '塔哈尔卡于卡纳克、卡瓦与博尔戈尔山之营建；复古复兴。'), g('B', 'Egyptian monumental building in Nubia.', '努比亚之埃及式纪念性营建。'),
            g('B', 'Kings ruling Egypt and Kush through Egyptian officials.', '诸王经埃及官员统治埃及与库施。'), g('B', 'Prosperity under Taharqa.', '塔哈尔卡时之繁荣。')),
         CC(g('B', 'Upper Egypt\'s revenue until 656.', '至前656年仍有上埃及财源。'), g('C', 'Repeated defeats by Assyria; Thebes sacked.', '屡败于亚述；底比斯遭劫。'),
            g('B', 'Taharqa\'s pyramid at Nuri.', '塔哈尔卡之努里金字塔。'), NT, g('C', 'Rule in Egypt reduced to Thebes.', '在埃及之统治仅余底比斯。'), g('C', 'War in Egypt.', '埃及之战乱。')),
         CC(g('C', 'Kush without Egypt\'s revenue.', '失埃及财源之库施。'), g('C', 'Napata raided by Psamtik II.', '纳帕塔遭普萨美提克二世袭掠。'),
            g('B', 'Aspelta\'s monuments and the Nuri pyramids.', '阿斯佩尔塔之纪念物与努里金字塔。'), NT, g('B', 'Coronation journeys across the kingdom.', '遍及王国之加冕巡行。'), OR),
         CC(L('a Nile and Butana economy.', '尼罗河与布塔纳经济。'), L('no recorded wars.', '无战事记载。'), g('C', 'Pyramids at Nuri.', '努里之金字塔。'), NT, L('kings known from tombs.', '诸王仅知于墓葬。'), L('ordinary for the period.', '同期一般水平。')),
         CC(g('C', 'Nile and Butana economy.', '尼罗河与布塔纳经济。'), g('B', 'Harsiotef and Nastasen\'s campaigns.', '哈尔西奥泰夫与纳斯塔森之征战。'),
            g('C', 'Royal stelae at Jebel Barkal.', '博尔戈尔山之王室碑铭。'), NT, g('B', 'Long, well-recorded reigns.', '长期且记载完备之统治。'), OR),
         CC(g('B', 'Iron working and trade with Ptolemaic Egypt.', '冶铁与对托勒密埃及之贸易。'), g('C', 'Lower Nubia briefly held.', '短暂据下努比亚。'),
            g('B', 'The Lion Temple of Musawwarat and the Meroitic script.', '穆萨瓦拉特狮神庙与麦罗埃文字。'), g('B', 'Iron smelting at Meroë.', '麦罗埃之冶铁。'),
            g('B', 'A stable monarchy with ruling queens.', '有女王之稳定君主制。'), OR),
         CC(g('B', 'The saqia, iron and the Red Sea and Egyptian trade.', '水车、铁与红海及埃及贸易。'), g('B', 'Fought Rome to a favourable peace.', '与罗马交战而得有利之和约。'),
            g('A', 'The temples of Naqa, the Meroë pyramids and Meroitic writing.', '纳卡神庙、麦罗埃金字塔与麦罗埃文字。'), g('B', 'Iron smelting and hafir reservoirs.', '冶铁与蓄水池。'),
            g('B', 'Kings and kandakes ruling the valley and the Butana.', '国王与坎迪斯统治河谷与布塔纳。'), g('B', 'Prosperity under Natakamani.', '纳塔卡马尼时之繁荣。')),
         CC(L('a shrinking economy.', '萎缩之经济。'), g('C', 'Pressed by Nubians, Blemmyes and Aksum.', '受努比亚人、布伦米人与阿克苏姆之压迫。'), g('C', 'The last pyramids.', '最后之金字塔。'), NT,
            g('C', 'A declining monarchy.', '衰落中之君主制。'), L('ordinary for the period.', '同期一般水平。'))],
  KER: [CC(L('cattle, farming and trade with Egypt.', '牧牛、农耕与对埃及贸易。'), L('a fortified royal town.', '设防之王城。'), L('early tumuli.', '早期墓冢。'), g('C', 'Copper working and Kerma pottery.', '铜工艺与克尔玛陶器。'),
           L('rulers known from Egyptian texts.', '统治者仅知于埃及文献。'), L('ordinary for the period.', '同期一般水平。')),
        CC(g('B', 'Trade in gold, ivory and cattle through the forts.', '经要塞之黄金、象牙与牛贸易。'), g('C', 'Held Upper Nubia against Egypt.', '与埃及对峙而据上努比亚。'), g('B', 'The growing royal cemetery.', '日益扩大之王陵。'),
           g('C', 'Fine Kerma pottery and copper working.', '精美克尔玛陶器与铜工艺。'), g('B', 'A centralised kingship over Upper Nubia.', '对上努比亚之集权王权。'), OR),
        CC(g('B', 'Wealth from Nubian gold and the Egyptian forts.', '努比亚黄金与埃及要塞之财富。'), g('B', 'Took Lower Nubia and raided Upper Egypt.', '取下努比亚并袭掠上埃及。'),
           g('B', 'The Western Deffufa and the great tumuli.', '西德富法与巨型墓冢。'), g('C', 'Mudbrick monumental building.', '泥砖纪念性建筑。'), g('B', 'A centralised kingdom using Egyptian officials.', '任用埃及官员之集权王国。'),
           g('C', 'Mass sacrifice at royal burials.', '王室葬礼之大规模殉葬。'))],
  NOB: [CC(L('a Lower Nubian valley economy.', '下努比亚河谷经济。'), g('B', 'Defeated the Blemmyes and took Talmis.', '击败布伦米人并取塔尔米斯。'), g('C', 'The royal tombs of Qustul and Ballana.', '库斯图尔与巴拉纳王陵。'), NT,
           g('C', 'Kings of the Nobatae.', '诺巴泰人之王。'), OR),
        CC(g('C', 'Trade with Byzantine Egypt.', '与拜占庭埃及之贸易。'), L('no recorded wars.', '无战事记载。'), g('B', 'The first churches at Faras and Qasr Ibrim.', '法拉斯与伊布里姆堡之最早教堂。'), NT,
           g('C', 'A Christian monarchy.', '基督教君主制。'), OR)],
  MAK: [CC(L('a Nile valley economy.', '尼罗河谷经济。'), L('no recorded wars.', '无战事记载。'), L('elite tumuli.', '贵族墓冢。'), NT, L('a forming kingdom.', '形成中之王国。'), L('ordinary for the period.', '同期一般水平。')),
        CC(g('C', 'Trade with Byzantium.', '与拜占庭之贸易。'), g('C', 'Forts against Alodia.', '防御阿勒底亚之要塞。'), g('B', 'Churches at Dongola and an embassy to Constantinople.', '栋古拉之教堂与出使君士坦丁堡。'), NT,
           g('C', 'A king at Dongola.', '居栋古拉之国王。'), OR),
        CC(g('B', 'The Baqt exchange with Egypt.', '与埃及之《巴克特》交换。'), g('A', 'Twice repelled the Arab armies at Dongola.', '两度于栋古拉击退阿拉伯军。'),
           g('B', 'Merkurios\' church reforms and the Ghazali monastery.', '墨库里奥斯之教会改革与加扎利修道院。'), g('B', 'Skilled archers and fortified towns.', '精良弓手与设防城镇。'), g('B', 'Merkurios reorganised the united kingdom.', '墨库里奥斯改组统一王国。'), OR),
        CC(g('B', 'The Baqt trade and Lower Nubian farming.', '《巴克特》贸易与下努比亚农耕。'), g('B', 'Kyriakos\' campaign into Egypt.', '基里亚科斯远征埃及。'), g('B', 'Churches and the Faras paintings.', '教堂与法拉斯壁画。'), NT,
           g('C', 'Succession strife after Zacharias.', '扎哈里亚斯之后之继承纷争。'), OR),
        CC(g('B', 'A reduced, triennial Baqt and trade.', '减为三年一付之《巴克特》与贸易。'), g('B', 'Raids on Ikhshidid Egypt; al-Umari defeated.', '袭掠伊赫希德埃及；击败奥马里。'),
           g('A', 'The Cruciform Church, the Throne Hall and the Faras cathedral paintings.', '十字形教堂、王座厅与法拉斯主教座堂壁画。'), g('B', 'Large brick churches and the saqia.', '大型砖构教堂与水车。'),
           g('B', 'A king who negotiated with the caliph.', '与哈里发谈判之国王。'), g('B', 'The kingdom at its height.', '王国之鼎盛。')),
        CC(g('B', 'Peaceful trade with Fatimid Egypt.', '与法蒂玛埃及之和平贸易。'), g('C', 'No major wars.', '无重大战事。'), g('A', 'Old Nubian literacy, Banganarti and the Faras murals.', '古努比亚文书写、班加纳尔提与法拉斯壁画。'), NT,
           g('B', 'A stable monarchy with dynastic ties to Alodia.', '与阿勒底亚有王室联系之稳定君主制。'), g('B', 'Peace and prosperity.', '和平与繁荣。')),
        CC(g('C', 'Lower Nubia ravaged, then a century of peace.', '下努比亚遭蹂躏，后有百年和平。'), g('B', 'Sacked Aswan and faced down the Ayyubids at Adindan.', '洗劫阿斯旺并于阿丁丹逼退阿尤布军。'),
           g('B', 'Churches and royal art continued.', '教堂与王室艺术延续。'), NT, g('B', 'Moses ruled Makuria and Alodia.', '摩西兼治马库里亚与阿勒底亚。'), OR),
        CC(g('C', 'Tribute and war damage.', '贡赋与战争破坏。'), g('D', 'Repeatedly defeated and occupied by Mamluk armies.', '屡为马穆鲁克军所败与占领。'), g('C', 'The cathedral turned into a mosque.', '主教座堂改为清真寺。'), NT,
           g('D', 'Kings installed and deposed by the sultans.', '诸王为苏丹所立所废。'), g('C', 'War, Arab migration and conversions.', '战乱、阿拉伯人迁入与改宗。')),
        CC(L('a reduced Lower Nubian economy.', '萎缩之下努比亚经济。'), L('no recorded wars after 1366.', '1366年后无战事记载。'), g('C', 'Old Nubian documents of Qasr Ibrim and Gebel Adda.', '伊布里姆堡与盖贝勒阿达之古努比亚语文书。'), NT,
           g('C', 'A rump kingdom with vassal kings.', '有附庸王之残余王国。'), L('ordinary for the period.', '同期一般水平。'))],
  ALO: [CC(L('a Blue Nile economy.', '青尼罗河经济。'), L('no recorded wars.', '无战事记载。'), L('few monuments.', '纪念物甚少。'), NT, L('a king at Soba.', '居索巴之国王。'), L('ordinary for the period.', '同期一般水平。')),
        CC(g('B', 'Farming villages and trade from the Red Sea to Asia.', '农村与自红海至亚洲之贸易。'), g('B', 'A larger army than Makuria (al-Aswani).', '军队大于马库里亚（阿斯瓦尼）。'),
           g('B', 'Soba\'s churches "full of gold".', '索巴“满是黄金”之教堂。'), NT, g('B', 'Provincial governors and vassal kings.', '地方总督与附庸王。'), g('B', 'Prosperity reported by Ibn Hawqal.', '伊本·豪卡勒所记之繁荣。')),
        CC(L('a declining town.', '衰落之城市。'), g('C', 'Invaded by the Damadim.', '遭达马迪姆入侵。'), g('C', 'Churches destroyed and rebuilt.', '教堂被毁而重建。'), NT, L('a weakened kingdom.', '衰弱之王国。'), L('ordinary for the period.', '同期一般水平。')),
        CC(L('a shrinking economy.', '萎缩之经济。'), g('D', 'Lost land to the Arab tribes.', '土地失于阿拉伯部落。'), L('few monuments.', '纪念物甚少。'), NT, g('D', 'A rump state around Soba.', '索巴周边之残余国家。'), L('ordinary for the period.', '同期一般水平。'))],
  BLE: [CC(L('a valley and desert economy with the emerald mines.', '河谷与沙漠经济，有祖母绿矿。'), g('C', 'Raided the Thebaid; lost Talmis to the Nobatae.', '袭掠底比斯地区；塔尔米斯失于诺巴泰人。'),
           g('C', 'Kalabsha inscriptions and the Isis cult of Philae.', '卡拉布沙铭文与菲莱伊西斯崇拜。'), NT, g('C', 'Kings over tribal phylarchs.', '统辖部落长之诸王。'), L('ordinary for the period.', '同期一般水平。'))],
  ABW: [CC(L('a valley economy.', '河谷经济。'), g('C', 'Captured David and fought Makurian claimants.', '擒大卫并征讨马库里亚觊觎者。'), L('Christian pottery only.', '仅有基督教陶器。'), NT,
           g('C', 'A king treating with the Mamluks.', '与马穆鲁克交涉之国王。'), L('ordinary for the period.', '同期一般水平。'))]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        assert grade_ in ('S', 'A', 'B', 'C', 'D'), (sid, dim, grade_)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_NEW, '| union', UNI)
