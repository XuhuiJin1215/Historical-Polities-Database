"""S218 — S3-G07-B1: antiquity, the steppe and early Rus' to c. 1240 (East Europe, first batch).
Legacy polities checked, re-phased and sourced: Old Great Bulgaria (P00274), the Khazar Khaganate (P00280), Kievan Rus' (P00358), the Principality
of Polotsk (P00413). Adds (S217 screening C001, C005, C006, C008, C020, C021, C032): the Scythian Kingdom of the Pontic steppe, the Bosporan Kingdom (two polities, D1 b),
Chersonesus Taurica (D5 a), Scythia Minor in Crimea, Volga Bulgaria, Alania, the Principality of Minsk under Gleb Vseslavich (D6 a).
Recorded: the Greek poleis of the north Black Sea coast and Olbia (filter), Sindica, Ermanaric's Goths, the Kutrigurs and Utigurs, the Saragurs, Sabirs
and Onoghurs, the Rus' Khaganate, Tmutarakan (D8 a), the junior principalities of the Polotsk land before and after c. 1200, the Crimean Scythians after
Palakus and the Bosporus after 341.
APPLIED 2026-11-18 (D1 b, D2–D8 a; Xuhui). Report notes/sessions/2026-11-18-S218-G07-B1.md. Template: changes/S216_G06_B29b.py (helpers from S192_G06_B8.py).
East Europe Rules R1–R6 a (standards v1.52): R1 a (Rus' principalities tested singly before c. 1200, filtered after).

W11 (revised S199): decided D1 b (written and validated at application), D2–D8 a.
Decisions (see the report):
  D1 [decided b] Bosporan Kingdom 109–63 BCE: 'a' one polity with a dependency gap (Pontic rule after Paerisades V's cession; the Bosporus kept its cities and a king of
     its own under Machares, 80–65; Pharnaces II, Mithridates' son, confirmed by Pompey in 63) | 'b' two polities, the Spartocid kingdom (c. 480–109 BCE) and
     the Mithridatid–Tiberian-Julian kingdom (63 BCE – 341 CE).
  D2 Polemon I (14–8 BCE): 'a' a gap (an outsider, the king of Pontus, installed by Agrippa: V1) | 'b' no gap (he ruled as the reigning queen Dynamis' husband).
  D3 The Bosporus under Nero (63–68 CE): 'a' a gap (no royal coinage; the kingdom was attached to Moesia Inferior) | 'b' no gap (the annexation is disputed).
  D4 Alania's end: 'a' 1240 (the fall of Maghas; Kachir-Ukule c. 1237 the last king named) | 'b' c. 1200 (the kingdom "had largely ceased to function" by the
     early 13th century; Julian of Hungary, 1236: "as many princes as villages").
  D5 Chersonesus Taurica: 'a' added for c. 350–c. 250 BCE, while it held Kerkinitis and Kalos Limen as dependent poleis (F3) | 'b' recorded `filter`.
  D6 The junior principalities of the Polotsk land before c. 1200 (R1 a, the S184 R4 a reading): 'a' Minsk under Gleb Vseslavich (1101–1119) added: his own
     wars with his brothers of Polotsk and Drutsk, with Kiev and in Semigallia; the later Minsk line, Vitebsk, Drutsk and Izyaslavl, whose princes rotated
     through the senior seat of Polotsk at the call of its veche, recorded as members of the land | 'b' none added (all members of the land).
  D7 Polotsk spans: 'a' first span from c. 972 (Rogvolod, first attested in the events after Sviatoslav's death), the Kievan gap moved to 1129–1132 (the exile
     of 1129), new gaps 1069–1071 (Kievan princes after Vseslav's capture) and 1222–1232 (Smolensk) | 'b' the legacy spans (945–978, 1001–1127, 1132–1307).
  D8 Tmutarakan: 'a' recorded i5_v1 (Mstislav was appointed by Vladimir in 988; his realm of 1024–1036 was a share of the Rurikid patrimony inside Kievan Rus',
     S54 D2; the later princes were installed and expelled by the seniors) | 'b' Mstislav's principality of Tmutarakan and Chernigov (1024–1036) added.

Run from the repo root:  python changes/S218_G07_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S218')
DATE = '2026-11-18'
W = 'enwiki'
WR = 'enwiki;ruwiki'
EE = 'reg.east_europe'
CLIO = 'cliopatria'
OGB, KHZ, KR, POL = 'P00274', 'P00280', 'P00358', 'P00413'
LEG = [OGB, KHZ, KR, POL]
PON, ROMR, ROME, MAC, ACH, BYZ, AVAR, WTK, UMA, ABB, MONG, LITH, SMO, KIEV, BUL1, GEOK = (
    'P00112', 'P00089', 'P00142', 'P00078', 'P00085', 'P00176', 'P00256', 'P00264', 'P00286', 'P00313', 'P00561', 'P00584', 'P00482', 'P00523', 'P00293', 'P00445')
TAG = ('S3-G07-B1 (S218): ', 'S3-G07-B1（S218）：')
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')
T_B = ('Evidence tier B (I4 v1.24): ', '证据等级B（I4 v1.24）：')

EOU_BOS, EOU_POL, EOU_TMU, NWE_SVI, BRIT_SCY, WHC_CHE, HYP_KAL, VC_CRIM, IOSPE, OSP_VB, IR_ALAN, LEX_VOL = (
    'eou_bosporan_kingdom', 'eou_polatsk_principality', 'eou_tmutorokan_principality', 'nwe_sviatoslav_i', 'britannica_scythian', 'whc_chersonesus_greece_scythia',
    'hyperboreus_kalos_limen', 'voicecrimea_crimean_scythia', 'iospe_western_crimea', 'osprey_volga_bulgars_2013', 'iranica_alans', 'lex_dk_volodar_glebovitj')
for args in [
        (EOU_BOS, 'Encyclopedia of Ukraine, "Bosporan Kingdom" (read through a search extract)', 'https://www.encyclopediaofukraine.com/pages%5CB%5CO%5CBosporanKingdom.htm', DATE,
         'Search extract: threatened by the Scythians, Paerisades V decided c. 107 BC to seek the protection of Mithradates VI; the Scythians under Saumacus revolted and killed him; '
         'the revolt was put down by Diophantus and the Bosporan Kingdom was annexed by the Pontic Kingdom; after Mithradates\' defeat (63 BC) it came under Roman rule.'),
        (EOU_POL, 'Encyclopedia of Ukraine, "Polatsk principality" (1993; read through a search extract)', 'https://www.encyclopediaofukraine.com/pages%5CP%5CO%5CPolatskprincipality.htm', DATE,
         'Search extract: a principality founded in the 10th century; Iziaslav, son of Volodymyr and Rohnida, inherited it; thereafter it remained independent of Kyiv; in the second half '
         'of the 12th century it came under the domination of the princes of Smolensk; in the 13th century the Grand Duchy of Lithuania asserted control over Polatsk and annexed it in 1307.'),
        (EOU_TMU, 'Encyclopedia of Ukraine, "Tmutorokan principality" and "Mstyslav Volodymyrovych" (1993; read through search extracts)', 'https://www.encyclopediaofukraine.com/pages%5CT%5CM%5CTmutorokanprincipality.htm', DATE,
         'Search extracts: first mentioned under 988, when Volodymyr the Great granted the principality to his son Mstyslav (988–1036), who added Chernihiv in 1024 after defeating his brother '
         'at Lystven; at his death in 1036 it became part of the unified state of Yaroslav the Wise; Hlib, Rostyslav, Roman and Oleh Sviatoslavych later contested it; with Greek military '
         'support Oleh Sviatoslavych captured it.'),
        (NWE_SVI, 'New World Encyclopedia, "Sviatoslav I of Kiev" (read through a search extract)', 'https://newworldencyclopedia.org/entry/Sviatoslav_I_of_Kiev', DATE,
         'Search extract: the Khazar fortress of Sarkel was sacked by Sviatoslav c. 965; he subsequently (probably in 968 or 969) destroyed the Khazar capital of Atil.'),
        (BRIT_SCY, 'Encyclopaedia Britannica, "Scythian" (read through a search extract)', 'https://www.britannica.com/topic/Scythian', DATE,
         'Search extract: in 339 the ruler Ateas was killed at age 90 while fighting Philip II of Macedonia; the community was eventually destroyed in the 2nd century BCE, Palakus being the '
         'last sovereign whose name is preserved in history.'),
        (WHC_CHE, '"Chersonesus between Greece and Scythia", World History Connected (read through a search extract); the citizens\' oath IOSPE I² 401', 'https://distantreader.org/stacks/journals-ojs/whc/whc-4057.htm', DATE,
         'Search extract: the citizens\' promise "I will not betray Chersonesus, nor Kerkinitis nor Kalos Limen nor the other forts or the other territories the Chersonesites inhabit or have inhabited".'),
        (HYP_KAL, 'Article on Kalos Limen, Hyperboreus (read through a search extract)', 'https://judaica.ch/index.php/Hyperboreus/issue/download/1421/240', DATE,
         'Search extract: Kalos Limen was founded in the first quarter of the 4th century BC; from the end of the third quarter of the 4th century BC it was part of a powerful state centred on Chersonesos.'),
        (VC_CRIM, '"Who created the Crimean Scythia?", culture.voicecrimea.com.ua (read through a search extract)', 'https://culture.voicecrimea.com.ua/en/who-created-the-crimean-scythia/', DATE,
         'Search extract: between the 2nd and the 3rd third of the 3rd century BC most farmsteads of the chora of Chersonese in north-western Crimea were burnt down, and Chersonese lost almost '
         'the whole distant chora with Kalos Limen and Kerkinitis.'),
        (IOSPE, 'Inscriptions of the Northern Black Sea (IOSPE), "The region" (King\'s College London; read through a search extract)', 'https://iospe-os.kdl.kcl.ac.uk/corpus/region.html', DATE,
         'Search extract: heavily hellenized Scythians created their own kingdom in Crimea with its capital at Neapolis Scythica and dominated all of western Crimea except Chersonesos until '
         'Mithridates Eupator subdued both the Scythians and Chersonesos.'),
        (OSP_VB, 'V. Shpakovsky and D. Nicolle, Armies of the Volga Bulgars & Khanate of Kazan, 9th–16th Centuries (Osprey, 2013), p. 4 (read through a search extract)',
         'https://archive.org/download/Book_1982/', DATE,
         'Search extract: the Bulgars were subordinate to the Khazar Khanate until it collapsed in 965 after defeat by Sviatoslav; apart from tribute they were largely left to conduct their '
         'affairs independently, as described in 922 by Ibn Fadlan; initially Almish ruled over only one part of the people.'),
        (IR_ALAN, 'Encyclopaedia Iranica, "Alans" (read through a search extract)', 'https://www.iranicaonline.org/?p=5260', DATE,
         'Search extract: the history of the Alans divides into three periods, the second from the migrations to the Mongol invasion; the Alans adopted Christianity in the 10th century and an '
         'Alan episcopal see was created; Masʿūdī (10th century) says the Alan kingdom stretched from Daghestan to Abkhazia.'),
        (LEX_VOL, 'Den Store Danske (lex.dk), "Volodar Glebovitj" (read through a search extract)', 'https://lex.dk/Volodar_Glebovitj', DATE,
         'Search extract: Gleb Vseslavich died in captivity in Kiev on 13 September 1119; Vladimir Monomakh, trying to subdue the otherwise independent Polotsk princes, took Minsk from Gleb '
         'in 1119; Gleb\'s widow Anastasia Yaropolkovna died aged 84 in 1158.')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='circa', ep='circa', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(),
               note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': EE, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API, 2026-11-18)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.panticapaeum', 'Panticapaeum', '潘提卡彭', 'Kerch, Crimea', '克里米亚刻赤', 'UKR', '45.351', '36.469', 'Q906661', 'Capital of the Bosporan Kingdom on Mount Mithridates', '博斯普鲁斯王国之都，在米特里达梯山'),
        ('place.neapolis_scythica', 'Scythian Neapolis', '斯基泰尼亚波利斯', 'Simferopol, Crimea', '克里米亚辛菲罗波尔', 'UKR', '44.943', '34.121', 'Q2621094', 'Capital of the Scythian kingdom in Crimea (Skilurus and Palakus)', '克里米亚斯基泰王国之都（斯基卢罗斯与帕拉科斯）'),
        ('place.chersonesus', 'Chersonesus', '克森尼索', 'Sevastopol, Crimea', '克里米亚塞瓦斯托波尔', 'UKR', '44.612', '33.493', 'Q638445', 'Dorian polis of south-western Crimea, founded from Heraclea Pontica', '克里米亚西南之多里斯城邦，由本都赫拉克利亚所建'),
        ('place.bolghar', 'Bolghar', '保加尔', 'Bolgar, Tatarstan', '鞑靼斯坦保加尔', 'RUS', '54.979', '49.056', 'Q2486263', 'Seat of the emirs of Volga Bulgaria', '伏尔加保加利亚诸埃米尔之驻地'),
        ('place.bilar', 'Bilär', '比里阿耳', 'Bilyarsk, Tatarstan', '鞑靼斯坦比利亚尔斯克', 'RUS', '54.985', '50.398', 'Q2603563', 'The chief city of Volga Bulgaria in the 12th–13th centuries', '12—13世纪伏尔加保加利亚之首城'),
        ('place.maghas', 'Maghas', '马加斯', 'North Caucasus (site disputed)', '北高加索（遗址有争议）', 'RUS', '', '', '', 'Capital of Alania, destroyed by the Mongols in 1240; its site is disputed', '阿兰王国之都，1240年为蒙古所毁；遗址有争议'),
        ('place.kamianka', 'Kamianka', '卡缅卡', 'Kamianka-Dniprovska, Zaporizhzhia Oblast (Kamianka hillfort)', '扎波罗热州卡缅卡-第聂伯罗夫斯卡（卡缅卡古城）', 'UKR', '', '', '', 'Fortified seat of the Scythian kingdom from the late 5th century BCE', '前5世纪末起斯基泰王国之设防驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.kiev', '50.45', '30.523', 'Q1899'), ('place.minsk', '53.901', '27.559', 'Q2280'), ('place.polotsk', '55.483', '28.8', 'Q200797'),
                            ('place.phanagoria', '45.277', '36.966', 'Q1344411')):
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S218)')
d.add_term('languages', id='lang.scythian', en='Scythian', zh='斯基泰语', parent='lang.iranian', level='language', iso639_3='xsc', source=W,
           note_en='The Eastern Iranian language of the Scythians, known from names and glosses', note_zh='斯基泰人之东伊朗语，见于人名与注释')
d.add_term('languages', id='lang.alanic', en='Alanic', zh='阿兰语', parent='lang.iranian', level='language', iso639_3='xln', source=W,
           note_en='The Eastern Iranian language of the medieval Alans, ancestor of Ossetian (Zelenchuk inscription)', note_zh='中世纪阿兰人之东伊朗语，奥塞梯语之祖（泽连丘克铭文）')
d.add_term('languages', id='lang.khazar', en='Khazar', zh='可萨语', parent='lang.turkic', level='language', iso639_3='zkz', source=W,
           note_en='The Turkic language of the Khazars (probably Oghur); no texts survive', note_zh='可萨人之突厥语（或属乌古尔语支）；无文本存世')
d.add_term('religions', id='rel.scythian_religion', en='Scythian religion', zh='斯基泰宗教', parent='rel.iranian_religions', level='tradition', source=W,
           note_en='The Iranian religion of the Scythians (Tabiti, Papaios, Api; Herodotus IV)', note_zh='斯基泰人之伊朗宗教（塔比提、帕派奥斯、阿皮；希罗多德卷四）')
d.add_term('ethnic_groups', id='eth.scythian', en='Scythian', zh='斯基泰', parent='eth.iranian_peoples', level='people', source=W,
           note_en='The Iranian nomads of the Pontic steppe and their Royal Scythian kings', note_zh='黑海草原之伊朗游牧民及其王族斯基泰诸王')
d.add_term('ethnic_groups', id='eth.alan', en='Alan', zh='阿兰', parent='eth.iranian_peoples', level='people', source=W,
           note_en='The Iranian Alans of the North Caucasus, ancestors of the Ossetians', note_zh='北高加索之伊朗系阿兰人，奥塞梯人之祖')
d.add_term('ethnic_groups', id='eth.khazar', en='Khazar', zh='可萨', parent='eth.turkic', level='people', source=W,
           note_en='The Turkic Khazars and their ruling clans', note_zh='突厥系可萨人及其统治氏族')

# ------------------------------------------------------------------ 1. adds (S217 C001, C005, C006 (D5 a), C008, C020, C021, C032 (D6 a))
# --- Scythian Kingdom of the Pontic steppe (C001)
SC_EN = ('S217 C001 (tested). The kingdom of the Royal Scythians on the Pontic steppe, a tribal confederation under one supreme king (I5 v1.12): Herodotus (book IV) describes the '
         'Royal Scythians holding the other Scythians as their subjects, a high king with two junior kings, and the nomes of the kingdom. Starts c. 513 BCE with Idanthyrsus, who led the '
         'resistance to Darius I\'s campaign, the first king attested in events (S49 rule 2). Herodotus, writing within a generation, names Ariapeithes, his son Scyles and Scyles\' half-brother '
         'Octamasadas, two successive rulers in a contemporary record; Kamianka on the lower Dnieper became the royal seat in the late 5th century. Ateas (c. 360s–339) extended the kingdom to the '
         'Danube and Thrace and struck coins in his name; he fell against Philip II in 339 (Britannica). Agaros sent troops to the Bosporan civil war (310–309). Ends c. 250 BCE: the Sarmatian advance '
         'broke the kingdom in the first half of the 3rd century and Kamianka was abandoned (Cliopatria "Scythia" to 224 BCE; the Crimean kingdom of Skilurus is a separate polity). '
         'Traditional (nominal) start: c. 610 BCE (Spargapeithes, the first of Herodotus\' royal genealogy; Lycus, Gnurus and Saulius are names without dated events). '
         + T_A[0] + 'c. 430 BCE (Herodotus on Ariapeithes, Scyles and Octamasadas; a gold ring inscribed with Scyles\' name from Istria).')
SC_ZH = ('S217 C001（经检验）。黑海草原王族斯基泰人之王国，为一最高君主统领之部落联盟（I5 v1.12）：希罗多德（卷四）记王族斯基泰人以其余斯基泰人为属民，设一大王与二副王，并述王国诸州。'
         '以约前513年为始：伊丹图尔索斯领导抵抗大流士一世之远征，为首位见于事件之王（S49第2条）。一代之内著述之希罗多德载阿里阿佩忒斯、其子斯库勒斯及斯库勒斯之异母弟奥克塔马萨达斯，为同时代记载中两位相继之君；'
         '前5世纪末第聂伯河下游之卡缅卡成为王庭所在。阿忒阿斯（约前360年代—前339年）拓地至多瑙河与色雷斯，以己名铸币；前339年败亡于腓力二世（不列颠百科）。阿伽罗斯遣兵参与博斯普鲁斯内战（前310—前309年）。'
         '约前250年终：萨尔马提亚人之推进于前3世纪上半叶摧毁王国，卡缅卡被弃（Cliopatria“Scythia”至前224年；斯基卢罗斯之克里米亚王国另为一政体）。'
         '传统（名义）起始：约前610年（斯帕尔伽佩忒斯，希罗多德王系之首；吕科斯、格努罗斯与萨乌利奥斯仅有名而无纪年事件）。'
         + T_A[1] + '约前430年（希罗多德记阿里阿佩忒斯、斯库勒斯与奥克塔马萨达斯；伊斯特里亚出土刻斯库勒斯名之金戒）。')
SCY = add('scy', {'evidence_tier': 'A', 'present_day_codes': 'UKR;RUS;MDA', 'name_en': 'Scythian Kingdom', 'name_zh': '斯基泰王国', 'qualifier_en': 'Pontic steppe', 'qualifier_zh': '黑海草原',
                  'enwiki': 'Scythians', 'wikidata': 'Q131802', 'founder_en': '', 'founder_zh': ''},
          [SP(-513, -250, 'enwiki;' + BRIT_SCY, SC_EN, SC_ZH, cert='disputed')],
          [P(-513, -440, 'Idanthyrsus to Scyles', '伊丹图尔索斯至斯库勒斯',
             'From Darius I\'s campaign against Idanthyrsus (c. 513 BCE): the triple kingship of the Royal Scythians, Ariapeithes and Scyles, the war with the Thracians and the Sindi, until Scyles\' overthrow (c. 440 BCE).',
             '自大流士一世征伊丹图尔索斯（约前513年）起：王族斯基泰人之三王制，阿里阿佩忒斯与斯库勒斯，与色雷斯人及辛迪人之战，至斯库勒斯被废（约前440年）止。'),
           P(-440, -339, 'Octamasadas to Ateas', '奥克塔马萨达斯至阿忒阿斯',
             'From Octamasadas\' accession (c. 440 BCE): Kamianka as the royal seat, the great royal kurgans (Solokha, Chertomlyk), Ateas\' expansion to the Danube, until his death against Philip II (339 BCE).',
             '自奥克塔马萨达斯即位（约前440年）起：卡缅卡为王庭，大型王陵（索洛哈、切尔托姆雷克），阿忒阿斯拓地至多瑙河，至其败亡于腓力二世（前339年）止。'),
           P(-339, -250, 'The last kings', '末代诸王',
             'From Ateas\' death (339 BCE): Zopyrion\'s defeat at Olbia (331), Agaros in the Bosporan civil war (310), the Sarmatian advance, until the kingdom broke up (c. 250 BCE).',
             '自阿忒阿斯死（前339年）起：佐皮里昂败于奥尔比亚（前331年），阿伽罗斯参与博斯普鲁斯内战（前310年），萨尔马提亚人推进，至王国瓦解（约前250年）止。')],
          'enwiki;' + BRIT_SCY, TAG[0] + 'S217 C001 (two successive rulers in Herodotus; tribal confederation under one king, I5 v1.12)')

# --- Scythia Minor in Crimea (C008)
SM_EN = ('S217 C008. The Late Scythian kingdom in Crimea, whose kings at Scythian Neapolis styled themselves king of Scythia: it ruled the steppe and foothills of Crimea, the lower Dnieper and '
         'the lower Bug, and minted at Olbia; Hellenised and largely sedentary, it was not a continuation of the steppe kingdom of the 4th century (enwiki). Starts c. 150 BCE, when the kingdom '
         'with Neapolis as its capital was founded (the Scythians had taken Kerkinitis and Kalos Limen from Chersonesus in the 3rd century). Skilurus, named on his own coins, ruled all of western '
         'Crimea save Chersonesus (IOSPE); his son Palakus succeeded him. Ends c. 108 BCE: Diophantus, Mithridates VI\'s general, defeated Palakus and the Rhoxolani, took Neapolis and the '
         'Scythian fortresses and annexed them to Pontus; Palakus is the last Scythian king whose name survives (Britannica). The Crimean Scythians who later besieged Chersonesus (to the '
         'Roman campaign of Plautius Silvanus) and were destroyed by the Goths in the 3rd century CE have no named king (recorded). '
         + T_A[0] + 'c. 130 BCE (Skilurus\' coins; the Chersonesus decree for Diophantus names Palakus son of Skilurus).')
SM_ZH = ('S217 C008。克里米亚之晚期斯基泰王国，诸王居斯基泰尼亚波利斯，自称斯基泰王：统治克里米亚草原与山麓、第聂伯河下游与布格河下游，并于奥尔比亚铸币；已希腊化且多定居，并非前4世纪草原王国之延续（英文维基）。'
         '以约前150年为始：是年以尼亚波利斯为都之王国建立（斯基泰人已于前3世纪自克森尼索夺得克尔基尼提斯与卡洛斯利门）。见于己铸钱币之斯基卢罗斯统治除克森尼索外之整个西克里米亚（IOSPE）；其子帕拉科斯继位。'
         '约前108年终：米特里达梯六世之将狄奥芬托斯击败帕拉科斯与罗克索拉尼人，取尼亚波利斯与斯基泰诸要塞，并入本都；帕拉科斯为名字传世之最后一位斯基泰王（不列颠百科）。'
         '其后围攻克森尼索（至普劳提乌斯·西尔瓦努斯之罗马远征）、3世纪为哥特人所灭之克里米亚斯基泰人无具名之王（另行记录）。'
         + T_A[1] + '约前130年（斯基卢罗斯钱币；克森尼索纪念狄奥芬托斯之敕令载斯基卢罗斯之子帕拉科斯）。')
SMN = add('smn', {'evidence_tier': 'A', 'present_day_codes': 'UKR', 'name_en': 'Scythia Minor', 'name_zh': '小斯基泰', 'qualifier_en': 'Crimea', 'qualifier_zh': '克里米亚',
                  'enwiki': 'Scythia Minor (Crimea)', 'wikidata': 'Q16718949', 'founder_en': '', 'founder_zh': ''},
          [SP(-150, -108, 'enwiki;' + IOSPE + ';' + BRIT_SCY, SM_EN, SM_ZH, cert='disputed')],
          [P(-150, -108, 'Skilurus and Palakus', '斯基卢罗斯与帕拉科斯',
             'From the founding of the kingdom at Neapolis (c. 150 BCE): Skilurus\' rule over western Crimea and Olbia, the alliance with the Rhoxolani against Chersonesus, until Diophantus\' conquest (c. 108 BCE).',
             '自尼亚波利斯王国建立（约前150年）起：斯基卢罗斯统治西克里米亚与奥尔比亚，联罗克索拉尼人攻克森尼索，至狄奥芬托斯征服（约前108年）止。')],
          'enwiki;' + IOSPE, TAG[0] + 'S217 C008 (Skilurus and Palakus on coins and in the Diophantus decree)')

# --- Bosporan Kingdom (C005; D1 a, D2 a, D3 a)
BO_EN = ('S217 C005. The Bosporan Kingdom on the Cimmerian Bosporus (the Kerch Strait), ruled from Panticapaeum over the Greek cities of eastern Crimea and the Taman peninsula and the '
         'Sindi and Maeotians. Starts c. 480 BCE, when Archaeanax took power at Panticapaeum (Diodorus: his house ruled 42 years); Spartocus I founded the Spartocid dynasty in 438. The Spartocids, '
         '"archons of the Bosporus and Theodosia and kings of the Sindi and all the Maeotians", annexed Nymphaeum, Theodosia and Sindica (c. 380) and sold grain to Athens, which honoured Satyros I and '
         'Leukon I; from Spartocus III they styled themselves kings. Under Scythian pressure Paerisades V ceded the kingdom to Mithridates VI (c. 109), was killed in Saumakos\' rising and the kingdom was '
         'annexed to Pontus (Encyclopedia of Ukraine). Ends c. 109 BCE: the kingdom Pharnaces II received in 63 BCE is a new polity, under another house after a break of 46 years in which Pontus governed the Bosporus (§3.3; D1 b). The Spartocid list after 250 follows enwiki\'s king list; the articles on Paerisades IV and V give 150–125 and '
         '125–109. ' + T_A[0] + 'the early 4th century BCE (the Spartocids\' dedications and the Athenian honours for Satyros I and Leukon I); the Archaeanactids are known from Diodorus.')
BO_ZH = ('S217 C005。辛梅里安博斯普鲁斯（刻赤海峡）之博斯普鲁斯王国，以潘提卡彭为都，统辖克里米亚东部与塔曼半岛之希腊城市及辛迪人、迈俄提斯人。以约前480年为始：是年阿凯阿纳克斯于潘提卡彭掌权（狄奥多罗斯：其家统治42年）；'
         '前438年斯巴达科斯一世建斯巴达科斯王朝。斯巴达科斯诸王为“博斯普鲁斯与狄奥多西亚之执政官、辛迪人与全体迈俄提斯人之王”，兼并宁法昂、狄奥多西亚与辛迪卡（约前380年），并售谷于雅典，雅典表彰萨提罗斯一世与琉孔一世；'
         '自斯巴达科斯三世起称王。在斯基泰人压力下，派里萨德斯五世将王国让与米特里达梯六世（约前109年），死于绍马科斯起事，王国并入本都（《乌克兰百科全书》）。约前109年终：前63年法尔纳克二世所得之王国为另一政体，系本都统治博斯普鲁斯46年之后由另一王室所建（§3.3；D1 b）。'
         '前250年后之斯巴达科斯王表从英文维基王表；派里萨德斯四世与五世之条目作前150—前125年与前125—前109年。' + T_A[1] + '前4世纪初（斯巴达科斯诸王之献辞与雅典对萨提罗斯一世及琉孔一世之表彰）；阿凯阿纳克斯家见于狄奥多罗斯。')
BO2_EN = ('S217 C005 (D1 b). The Bosporan Kingdom of the Mithridatid and Tiberian-Julian kings, Roman client kings at Panticapaeum over the cities of the Kerch Strait, the Taman peninsula '
          'and the Maeotians. Starts in 63 BCE, when Pharnaces II, Mithridates VI\'s son, who had raised Panticapaeum against his father, was confirmed king of the Bosporus by Pompey; the Spartocid '
          'kingdom had ended c. 109 BCE and Pontus had governed the Bosporus since, through Mithridates\' sons as viceroys (Machares, 80–65): a new polity under another house (§3.3, D1 b; the '
          'Spartocid kingdom is a separate polity). Asander, Pharnaces\' general, married Dynamis and ruled from 47; Caesar\'s nominee Mithridates of Pergamon was killed by Asander (46). Ends in 15 BCE, '
          'after the usurper Scribonius was removed. ' + T_A[0] + '63–47 BCE (the royal coinage of Pharnaces II and Asander).')
BO2_ZH = ('S217 C005（D1 b）。米特里达梯家与提比略-尤利乌斯家诸王之博斯普鲁斯王国，以潘提卡彭为都，为罗马附庸王，统辖刻赤海峡诸城、塔曼半岛与迈俄提斯人。以前63年为始：是年米特里达梯六世之子、'
          '曾于潘提卡彭举兵反父之法尔纳克二世经庞培确认为博斯普鲁斯王；斯巴达科斯王国已于约前109年终结，此后本都经米特里达梯诸子为总督统治博斯普鲁斯（马卡雷斯，前80—前65年）：系另一王室所建之新政体'
          '（§3.3，D1 b；斯巴达科斯王国另为一政体）。法尔纳克之将阿桑德罗斯娶狄纳米斯，自前47年统治；凯撒所立之帕加马的米特里达梯为阿桑德罗斯所杀（前46年）。前15年篡位者斯克里伯尼乌斯被除后终。'
          + T_A[1] + '前63—前47年（法尔纳克二世与阿桑德罗斯之王室铸币）。')
BO3_EN = ('After a gap (15–8 BCE: Agrippa installed Polemon I of Pontus, an outsider, as king and husband of Dynamis: V1, D2 a), Aspurgus, son of Asander and Dynamis, defeated and killed '
          'Polemon (8 BCE) and was recognised by Augustus (king from 14 CE); his house, the Tiberian-Julian kings, ruled as Roman client kings. Caligula\'s grant to Polemon II (38) never took effect; '
          'Claudius deposed Mithridates III and installed his brother Cotys I (45/46, a choice within the house). Ends in 63 CE, when Nero attached the kingdom to Moesia Inferior (D3 a).')
BO3_ZH = ('经中断（前15—前8年：阿格里帕立本都之波勒蒙一世为王并为狄纳米斯之夫，乃外人，V1，D2 a）后，阿桑德罗斯与狄纳米斯之子阿斯普尔戈斯击杀波勒蒙（前8年），获奥古斯都承认（14年起称王）；'
          '其家即提比略-尤利乌斯诸王，为罗马附庸王。卡利古拉授波勒蒙二世（38年）未生效；克劳狄乌斯废米特里达梯三世，立其弟科提斯一世（45/46年，家族内之择立）。63年尼禄将王国并入下默西亚而终（D3 a）。')
BO4_EN = ('After a gap (63–68 CE: the kingdom attached to Moesia Inferior; no royal coinage, D3 a), Rhescuporis II restored the Tiberian-Julian kingship (68). Sauromates II and Rhescuporis III '
          'fought the steppe peoples; Gothic and Boran sea raids used the Bosporan fleet from the 250s. Ends c. 341 CE with Rhescuporis VI, the last king of the dynasty and of the royal coinage; '
          'later rulers are known singly (Douptounos c. 483; the Hunnic Gordas, 527; recorded).')
BO4_ZH = ('经中断（63—68年：王国并入下默西亚；无王室铸币，D3 a）后，赫斯库波里斯二世恢复提比略-尤利乌斯王统（68年）。绍罗马特斯二世与赫斯库波里斯三世与草原诸族交战；250年代起哥特人与波兰人以博斯普鲁斯舰队海上劫掠。'
          '约341年以该王朝及王室铸币之末王赫斯库波里斯六世终；其后之统治者仅零星可知（约483年之杜普图诺斯；527年之匈人戈尔达斯；另行记录）。')
BOS = add('bos', {'evidence_tier': 'A', 'present_day_codes': 'UKR;RUS', 'name_en': 'Bosporan Kingdom', 'name_zh': '博斯普鲁斯王国', 'qualifier_en': 'Spartocid', 'qualifier_zh': '斯巴达科斯王朝',
                  'enwiki': 'Bosporan Kingdom', 'wikidata': 'Q321371', 'founder_en': 'Archaeanax', 'founder_zh': '阿凯阿纳克斯'},
          [SP(-480, -109, 'enwiki;' + EOU_BOS, BO_EN, BO_ZH, sp='circa', ep='circa')],
          [P(-480, -438, 'The Archaeanactids', '阿凯阿纳克斯家',
             'From Archaeanax\' seizure of power at Panticapaeum (c. 480 BCE), when the Bosporan cities joined against the Scythians, until Spartocus I took the throne (438 BCE).',
             '自阿凯阿纳克斯于潘提卡彭掌权（约前480年），博斯普鲁斯诸城联合抗斯基泰人起，至斯巴达科斯一世即位（前438年）止。'),
           P(-438, -389, 'Spartocus I and Satyros I', '斯巴达科斯一世与萨提罗斯一世',
             'From Spartocus I\'s accession (438 BCE): the grain trade with Athens, the annexation of Nymphaeum and the war for Theodosia, until Satyros I died at its siege (389 BCE).',
             '自斯巴达科斯一世即位（前438年）起：与雅典之谷物贸易，兼并宁法昂，争夺狄奥多西亚之战，至萨提罗斯一世死于围城（前389年）止。'),
           P(-389, -310, 'Leukon I and Paerisades I', '琉孔一世与派里萨德斯一世',
             'From Leukon I\'s accession (389 BCE): Theodosia and Sindica annexed, the Maeotians subdued, Athenian honours and the grain privileges, until Paerisades I\'s death (311–310 BCE).',
             '自琉孔一世即位（前389年）起：兼并狄奥多西亚与辛迪卡，征服迈俄提斯人，雅典之表彰与谷物特权，至派里萨德斯一世死（前311—前310年）止。'),
           P(-310, -250, 'Eumelos to Paerisades II', '欧墨洛斯至派里萨德斯二世',
             'From the civil war of Paerisades I\'s sons (310–309 BCE): Eumelos\' wars against the pirates, Spartocus III as king, Paerisades II, until the decline after the mid-3rd century (c. 250 BCE).',
             '自派里萨德斯一世诸子内战（前310—前309年）起：欧墨洛斯讨海盗，斯巴达科斯三世称王，派里萨德斯二世，至3世纪中叶后之衰落（约前250年）止。'),
           P(-250, -109, 'The late Spartocids', '晚期斯巴达科斯诸王',
             'From the mid-3rd century BCE: Scythian and Sarmatian pressure, the regency of Hygiainon, queen Kamasarye and the last Paerisades, until Paerisades V ceded the kingdom to Mithridates VI (c. 109 BCE).',
             '自前3世纪中叶起：斯基泰人与萨尔马提亚人之压力，许吉埃农摄政，女王卡马萨里耶与末代诸派里萨德斯，至派里萨德斯五世将王国让与米特里达梯六世（约前109年）止。')],
          'enwiki;' + EOU_BOS, TAG[0] + 'S217 C005 (D1 b: the Spartocid kingdom to c. 109 BCE)')
BOS2 = add('bos2', {'evidence_tier': 'A', 'present_day_codes': 'UKR;RUS', 'name_en': 'Bosporan Kingdom', 'name_zh': '博斯普鲁斯王国', 'qualifier_en': 'Roman client', 'qualifier_zh': '罗马附庸',
                    'enwiki': '', 'wikidata': '', 'founder_en': 'Pharnaces II', 'founder_zh': '法尔纳克二世'},
          [SP(-63, -15, 'enwiki;' + EOU_BOS, BO2_EN, BO2_ZH, sp='exact', ep='circa'),
           SP(-8, 63, W, BO3_EN, BO3_ZH, sp='exact', ep='exact', cert='disputed', tag=False),
           SP(68, 341, W, BO4_EN, BO4_ZH, sp='exact', ep='circa', tag=False)],
          [P(-63, -15, 'Pharnaces II to Asander', '法尔纳克二世至阿桑德罗斯',
             'From Pompey\'s confirmation of Pharnaces II (63 BCE): his war in Pontus and defeat at Zela (47), Asander and Dynamis, until the usurpation of Scribonius was ended (15 BCE).',
             '自庞培确认法尔纳克二世（前63年）起：其于本都之战与泽拉之败（前47年），阿桑德罗斯与狄纳米斯，至斯克里伯尼乌斯之篡位结束（前15年）止。'),
           P(-8, 63, 'Aspurgus to Cotys I', '阿斯普尔戈斯至科提斯一世',
             'From Aspurgus\' victory over Polemon I (8 BCE): the Tiberian-Julian house as Roman client kings, Claudius\' war against Mithridates III (45–49), until the attachment to Moesia (63 CE).',
             '自阿斯普尔戈斯胜波勒蒙一世（前8年）起：提比略-尤利乌斯家为罗马附庸王，克劳狄乌斯讨米特里达梯三世之战（45—49年），至并入默西亚（63年）止。'),
           P(68, 154, 'Rhescuporis II to Rhoemetalces', '赫斯库波里斯二世至罗伊梅塔尔克斯',
             'From the restoration under Rhescuporis II (68 CE): Sauromates I and Cotys II, the Bosporus at its largest under Roman protection, until Eupator\'s accession (154 CE).',
             '自赫斯库波里斯二世复国（68年）起：绍罗马特斯一世与科提斯二世，罗马保护下博斯普鲁斯疆域最广，至欧帕托尔即位（154年）止。'),
           P(154, 255, 'Eupator to Rhescuporis V', '欧帕托尔至赫斯库波里斯五世',
             'From Eupator\'s accession (154 CE): Sauromates II\'s wars with the Scythians and Siraces, Rhescuporis III, the co-kings of the 230s and Rhescuporis V, until the Gothic and Boran sea raids began (255 CE).',
             '自欧帕托尔即位（154年）起：绍罗马特斯二世与斯基泰人及西拉克人之战，赫斯库波里斯三世，230年代之共治诸王与赫斯库波里斯五世，至哥特人与波兰人之海上劫掠开始（255年）止。'),
           P(255, 341, 'The Gothic raids to Rhescuporis VI', '自哥特劫掠至赫斯库波里斯六世',
             'From the Gothic and Boran raids with Bosporan ships (255–257 CE): the debased royal coinage, Teiranes, Theothorses and Rhadamsades, until the coinage ended with Rhescuporis VI (c. 341 CE).',
             '自哥特人与波兰人借博斯普鲁斯船只之劫掠（255—257年）起：劣化之王室铸币，泰拉内斯、提奥托尔塞斯与拉达姆萨德斯，至赫斯库波里斯六世时铸币终止（约341年）止。')],
          'enwiki;' + EOU_BOS, TAG[0] + 'S217 C005 (D1 b: new polity from 63 BCE; D2 a, D3 a gaps)')

# --- Chersonesus Taurica (C006 test; D5 a)
CH_EN = ('S217 C006 (tested; D5 a). The Dorian polis of Chersonesus in south-western Crimea, a democracy whose citizens swore to defend it (the oath IOSPE I² 401). Greek poleis pass '
         'only by F3 (v1.33): Chersonesus did while it held the poleis of Kerkinitis and Kalos Limen and the north-western Crimean plain as its dependants, which the oath names among the places '
         'the citizens swore not to betray. Starts c. 350 BCE, when Kerkinitis passed under Chersonesus (Kalos Limen from the third quarter of the 4th century; Hyperboreus); ends c. 250 BCE, '
         'when the Scythians burnt the farmsteads of the north-western chora and Chersonesus lost Kalos Limen and Kerkinitis (between the second and last third of the 3rd century; voicecrimea). '
         'Before and after these years the city is a polis without dependants (the filter); from c. 110 BCE it was under Mithridates VI and then Rome. No list of magistrates survives. '
         + T_A[0] + 'c. 300 BCE (the citizens\' oath naming Kerkinitis and Kalos Limen).')
CH_ZH = ('S217 C006（经检验；D5 a）。克里米亚西南之多里斯城邦克森尼索，为民主政体，公民宣誓护之（誓词IOSPE I² 401）。希腊城邦仅依F3通过（v1.33）：克森尼索以克尔基尼提斯与卡洛斯利门二城邦及西北克里米亚平原为属地期间通过，'
         '誓词将此等地方列于公民誓不背弃者之中。以约前350年为始：是时克尔基尼提斯归于克森尼索（卡洛斯利门自前4世纪第三个二十五年末起；Hyperboreus）；约前250年终：斯基泰人焚毁西北领地之农庄，克森尼索失卡洛斯利门与克尔基尼提斯（前3世纪第二至最后三分之一间；voicecrimea）。'
         '此前此后该城为无属地之城邦（不过滤筛）；约前110年起先后归米特里达梯六世与罗马。官员名录无存。' + T_A[1] + '约前300年（载克尔基尼提斯与卡洛斯利门之公民誓词）。')
CHE = add('che', {'evidence_tier': 'A', 'present_day_codes': 'UKR', 'name_en': 'Chersonesus', 'name_zh': '克森尼索', 'qualifier_en': 'Taurica', 'qualifier_zh': '陶里卡',
                  'enwiki': 'Chersonesus', 'wikidata': 'Q638445', 'founder_en': '', 'founder_zh': ''},
          [SP(-350, -250, 'enwiki;' + WHC_CHE + ';' + HYP_KAL + ';' + VC_CRIM, CH_EN, CH_ZH, cert='disputed')],
          [P(-350, -250, 'Chersonesus with Kerkinitis and Kalos Limen', '领有克尔基尼提斯与卡洛斯利门之克森尼索',
             'One phase: from the subordination of Kerkinitis (c. 350 BCE) through the allotment of the Heraclean peninsula and the north-western plain, until the loss of the distant chora to the Scythians (c. 250 BCE).',
             '单一阶段：自克尔基尼提斯归属（约前350年）起，经赫拉克利亚半岛与西北平原之分地，至远方领地失于斯基泰人（约前250年）止。')],
          'enwiki;' + WHC_CHE, TAG[0] + 'S217 C006 (F3: Kerkinitis and Kalos Limen as dependants; D5 a)')

# --- Volga Bulgaria (C020)
VB_EN = ('S217 C020. The emirate of the Volga Bulgars at the confluence of the Volga and the Kama, a multi-ethnic state of Bulgars, Finno-Ugric peoples and Slavs that controlled the trade '
         'between the Rus\', the Islamic world and the north. Starts c. 900: the unification of the Bulgar tribes appears to have begun in the late 9th century and the state emerges in the sources in '
         'the early 10th already of some size (enwiki). Its rulers paid tribute to the Khazars, who held a son of Almış hostage, but conducted their own affairs (Shpakovsky and Nicolle): Almış '
         'received Ibn Fadlan\'s embassy from the caliph al-Muqtadir and adopted Islam (922). The tribute ended with the fall of Khazaria (965). Bolghar and later Bilär were the chief cities; '
         'the emirate fought the Rus\' (985, 1088, 1184) and defeated the Mongols at the Samara Bend (1223). Ends in 1236, when the Mongols took Bilär and Bolghar. Rulers named in Ibn Fadlan '
         'and on coins (Almış, Mikail b. Jaʿfar, ʿAbdallah b. Mikail, Talib b. Ahmad, the two Muʾmins) are listed here; the later list (Shamgun to Ilham, 975–1236) rests on a later tradition '
         'and is not entered. ' + T_A[0] + '922 (Ibn Fadlan\'s Risala; the coins of Almış\' successors).')
VB_ZH = ('S217 C020。伏尔加河与卡马河汇流处伏尔加保加尔人之埃米尔国，由保加尔人、芬兰-乌戈尔诸族与斯拉夫人组成之多民族国家，控制罗斯、伊斯兰世界与北方之贸易。'
         '以约900年为始：保加尔诸部之统一似始于9世纪末，10世纪初此国初见史籍即已具规模（英文维基）。其君向可萨人纳贡，可萨人质阿勒米什之子，然自理其事（什帕科夫斯基与尼科尔）：阿勒米什接待哈里发穆格台迪尔所遣伊本·法德兰使团并改宗伊斯兰教（922年）。'
         '可萨覆亡（965年）后贡赋终止。保加尔城与后来之比里阿耳为首城；埃米尔国与罗斯交战（985、1088、1184年），并于萨马拉河曲击败蒙古（1223年）。1236年蒙古攻取比里阿耳与保加尔而终。'
         '伊本·法德兰与钱币所载之君（阿勒米什、米卡伊勒·本·贾法尔、阿卜杜拉·本·米卡伊勒、塔利卜·本·艾哈迈德、两位穆敏）列于此；后世名单（沙姆贡至伊勒哈姆，975—1236年）出于晚出传统，不予录入。'
         + T_A[1] + '922年（伊本·法德兰《游记》；阿勒米什继承者之钱币）。')
VBU = add('vbu', {'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Volga Bulgaria', 'name_zh': '伏尔加保加利亚', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Volga Bulgaria', 'wikidata': 'Q185488', 'founder_en': 'Almış', 'founder_zh': '阿勒米什'},
          [SP(900, 1236, 'enwiki;' + OSP_VB, VB_EN, VB_ZH, sp='circa', ep='exact')],
          [P(900, 965, 'Under Khazar overlordship', '可萨宗主治下',
             'From the unification of the Bulgar tribes (c. 900): tribute to the Khazars, Almış\' conversion and Ibn Fadlan\'s embassy (922), the first coinage, until Khazaria fell (965).',
             '自保加尔诸部统一（约900年）起：向可萨纳贡，阿勒米什改宗与伊本·法德兰使团（922年），首铸钱币，至可萨覆亡（965年）止。'),
           P(965, 1111, 'The independent emirate', '独立之埃米尔国',
             'From the fall of Khazaria (965): Bolghar and Suar, Vladimir\'s campaign and treaty (985), the Rus\' raids of the 11th century, until the early 12th century (1111), when the sources turn to the wars with Suzdal.',
             '自可萨覆亡（965年）起：保加尔城与苏瓦尔，弗拉基米尔之征伐与和约（985年），11世纪罗斯之劫掠，至12世纪初（1111年）史料转向与苏兹达尔之战止。'),
           P(1111, 1236, 'Bilär and the Mongol conquest', '比里阿耳与蒙古征服',
             'From the early 12th century: Bilär the chief city, the wars with Vladimir-Suzdal (1164, 1184), the victory at the Samara Bend (1223), until the Mongol conquest (1236).',
             '自12世纪初起：比里阿耳为首城，与弗拉基米尔-苏兹达尔之战（1164、1184年），萨马拉河曲之胜（1223年），至蒙古征服（1236年）止。')],
          'enwiki;' + OSP_VB, TAG[0] + 'S217 C020 (start c. 900; tribute to the Khazars passes V1–V3)')

# --- Alania (C021; D4 a)
AL_EN = ('S217 C021 (D4 a). The Christian kingdom of the Alans in the north-central Caucasus, from the upper Kuban to the Darial Pass, with its capital at Maghas (site disputed). Starts c. 900: '
         'it became independent of the Khazars in the late 9th century (enwiki), and Ibn Rusta (903–913) found its king a Christian; Patriarch Nicholas Mystikos wrote to its archbishop. Masʿūdī '
         'says the Alan king could muster 30,000 horsemen and that the kingdom stretched from Daghestan to Abkhazia (Iranica). David, exousiokrator of Alania, is named in the Senty church inscription '
         '(965); Urdur invaded Kakheti (1029) and Durgulel the Great allied with Georgia and Byzantium. From the 12th century the kingdom declined into rival lords (Julian of Hungary, 1236: "as many '
         'princes as villages"). Ends in 1240, when the Mongols took Maghas after a siege of three months (D4 a); Kachir-Ukule (c. 1237) is the last king named. '
         + T_A[0] + 'c. 903–913 (Ibn Rusta; the letters of Nicholas Mystikos, c. 914–916).')
AL_ZH = ('S217 C021（D4 a）。北高加索中部阿兰人之基督教王国，自库班河上游至达里亚尔山口，都马加斯（遗址有争议）。以约900年为始：9世纪末脱离可萨独立（英文维基），伊本·鲁斯塔（903—913年）记其王为基督徒；'
         '牧首尼古拉·米斯提科斯致书其大主教。马苏第称阿兰王可集骑兵三万，其国自达吉斯坦延至阿布哈兹（伊朗百科）。阿兰“统治者”大卫见于森蒂教堂铭文（965年）；乌尔杜尔入侵卡赫季（1029年），大杜尔古勒尔与格鲁吉亚及拜占庭结盟。'
         '12世纪起王国衰落，诸领主割据（匈牙利人尤利安，1236年：“王公之数与村庄相等”）。1240年蒙古围攻三月后取马加斯而终（D4 a）；卡奇尔-乌库莱（约1237年）为最后一位具名之王。'
         + T_A[1] + '约903—913年（伊本·鲁斯塔；尼古拉·米斯提科斯书信，约914—916年）。')
ALA = add('ala', {'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Alania', 'name_zh': '阿兰王国', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Alania', 'wikidata': 'Q1771706', 'founder_en': '', 'founder_zh': ''},
          [SP(900, 1240, 'enwiki;' + IR_ALAN, AL_EN, AL_ZH, sp='circa', ep='exact', cert='disputed')],
          [P(900, 965, 'Christianisation and the Khazar alliance', '基督教化与可萨同盟',
             'From independence and the king\'s baptism (c. 900): the Byzantine mission, the defeat by the Khazars and the marriage alliance (920s), the apostasy of c. 932, until the fall of Khazaria (965).',
             '自独立与国王受洗（约900年）起：拜占庭传教，败于可萨与联姻（920年代），约932年之背教，至可萨覆亡（965年）止。'),
           P(965, 1065, 'Urdur and Durgulel', '乌尔杜尔与杜尔古勒尔',
             'From the fall of Khazaria (965): the Senty and Zelenchuk churches, Urdur\'s war in Kakheti (1029), marriages with Georgia and Byzantium, until Durgulel\'s visit to Bagrat IV (1065).',
             '自可萨覆亡（965年）起：森蒂与泽连丘克诸教堂，乌尔杜尔之卡赫季之战（1029年），与格鲁吉亚及拜占庭联姻，至杜尔古勒尔访巴格拉特四世（1065年）止。'),
           P(1065, 1240, 'Georgian alliance and the Mongol conquest', '格鲁吉亚同盟与蒙古征服',
             'No datable turning point of Alania itself divides it. From Durgulel\'s alliance with Georgia (1065): Alan troops in Georgian service, David Soslan, the break-up into rival lords, the Mongol campaigns of 1222, until the fall of Maghas (1240).',
             '无阿兰本身可系年之转折。自杜尔古勒尔与格鲁吉亚结盟（1065年）起：阿兰军为格鲁吉亚效力，大卫·索斯兰，分裂为诸领主，1222年蒙古之征，至马加斯陷落（1240年）止。')],
          'enwiki;' + IR_ALAN, TAG[0] + 'S217 C021 (D4 a: end 1240)')

# --- Principality of Minsk under Gleb Vseslavich (C032 test; D6 a)
MI_EN = ('S217 C032 (tested; R1 a, D6 a). The principality of Gleb Vseslavich, who received Minsk in the division of 1101 among Vseslav of Polotsk\'s sons. Under the family-confederation reading '
         '(S184 R4 a) a branch that keeps its own succession, army and revenue and makes war on its own account is a polity of its own: Gleb fought his brothers Davyd of Polotsk and Roman of Drutsk, '
         'raided Semigallia (1106), withstood Kiev\'s sieges (1104, 1115–1116), burnt Slutsk and attacked Smolensk. Ends in 1119, when Mstislav, Vladimir Monomakh\'s son, took Minsk and carried '
         'Gleb to Kiev, where he died on 13 September 1119 (lex.dk). Minsk then passed under Kiev, with Gleb\'s widow probably ruling to 1158; his sons\' later principality (from 1146) belongs '
         'to the rotation of the Polotsk land (recorded). ' + T_A[0] + '1101–1119 (the Kievan chronicle\'s entries; Gleb\'s seal).')
MI_ZH = ('S217 C032（经检验；R1 a，D6 a）。格列布·弗谢斯拉维奇之公国，于1101年波洛茨克之弗谢斯拉夫诸子分地时得明斯克。依家族联合体解读（S184 R4 a），保有自身继承、军队与财源并自行作战之支系为独立政体：'
         '格列布与其兄弟波洛茨克之达维德及德鲁茨克之罗曼交战，劫掠塞米加利亚（1106年），抵御基辅之围（1104、1115—1116年），焚斯卢茨克并攻斯摩棱斯克。'
         '1119年弗拉基米尔·莫诺马赫之子姆斯季斯拉夫取明斯克，携格列布至基辅，格列布于1119年9月13日死于彼处（lex.dk），遂终。其后明斯克归基辅，格列布之遗孀或统治至1158年；其诸子后来之公国（1146年起）属波洛茨克土地之轮转（另行记录）。'
         + T_A[1] + '1101—1119年（基辅编年史诸条；格列布之印章）。')
MIN = add('min', {'evidence_tier': 'A', 'present_day_codes': 'BLR', 'name_en': 'Principality of Minsk', 'name_zh': '明斯克公国', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Principality of Minsk', 'wikidata': 'Q2662372', 'founder_en': 'Gleb Vseslavich', 'founder_zh': '格列布·弗谢斯拉维奇'},
          [SP(1101, 1119, 'enwiki;' + LEX_VOL, MI_EN, MI_ZH, sp='exact', ep='exact')],
          [P(1101, 1119, 'Gleb Vseslavich', '格列布·弗谢斯拉维奇',
             'From the division of the Polotsk land (1101): Gleb\'s wars with his brothers, with Kiev and in Semigallia, the peace of 1116, until Mstislav took Minsk (1119).',
             '自波洛茨克土地分割（1101年）起：格列布与其兄弟、与基辅及于塞米加利亚之战，1116年之和约，至姆斯季斯拉夫取明斯克（1119年）止。')],
          'enwiki;' + LEX_VOL, TAG[0] + 'S217 C032 (D6 a: own wars, S184 R4 a)')
ADDS = [SCY, SMN, BOS, BOS2, CHE, VBU, ALA, MIN]

# ------------------------------------------------------------------ 2. legacy polities: fields, spans and re-phasing
# --- Old Great Bulgaria (P00274)
d.set_polity(OGB, enwiki='Old Great Bulgaria', wikidata='Q191484', present_day_codes='RUS;UKR', source=W)
OG_EN = ('The Onogur-Bulgar realm of Kubrat of the Dulo clan on the western Pontic–Caspian steppe, a tribal confederation under one ruler that joined the Onogurs with Kutrigurs and Utigurs. '
         'Starts c. 632, when Kubrat united the tribes (Nikephoros: in 635 he revolted against the Avars and made a treaty with Heraclius, who named him patrician); the seat is presumed to have been '
         'Phanagoria. Kubrat died between 650 and 665; his eldest son Batbayan held the realm for three years. Ends c. 668: the Khazars subjugated Batbayan, and Kubrat\'s other sons led their '
         'followers to the Danube (Asparukh, the First Bulgarian Empire), Pannonia, Italy and the Volga. ' + T_A[0] + 'c. 650 (the rings of the Pereshchepina burial inscribed '
         '"of Khubratos" and "of Khubratos the patrician"); Nikephoros and Theophanes wrote in the late 8th and early 9th centuries.')
OG_ZH = ('杜洛氏库布拉特于西部庞廷-里海草原建立之乌诺古尔—保加尔国家，为一君主统领之部落联盟，合乌诺古尔人与库特利古尔人、乌提古尔人。以约632年为始：是年库布拉特统一诸部（尼基弗鲁斯：635年反阿瓦尔人并与希拉克略立约，受封显贵）；'
         '驻地推定为法纳戈里亚。库布拉特卒于650至665年间；长子巴特巴扬承其国三年。约668年终：可萨人征服巴特巴扬，库布拉特诸子率部迁往多瑙河（阿斯帕鲁赫，第一保加利亚帝国）、潘诺尼亚、意大利与伏尔加河。'
         + T_A[1] + '约650年（佩列谢皮纳墓出土刻“库布拉特之”与“显贵库布拉特之”之戒指）；尼基弗鲁斯与狄奥法内斯著述于8世纪末至9世纪初。')
SPN(OGB, 1, W, OG_EN, OG_ZH, start=632, end=668, start_precision='circa', end_precision='circa', certainty='disputed')
rp(OGB, [P(632, 668, 'Kubrat and Batbayan', '库布拉特与巴特巴扬',
           'One phase: from Kubrat\'s union of the tribes (c. 632) and his revolt against the Avars (635), through his death (650–665), until the Khazar conquest under Batbayan (c. 668).',
           '单一阶段：自库布拉特统一诸部（约632年）与反阿瓦尔人（635年）起，经其卒（650—665年），至巴特巴扬时可萨征服（约668年）止。')])

# --- Khazar Khaganate (P00280)
d.set_polity(KHZ, name_en='Khazar Khaganate', name_zh='可萨汗国', enwiki='Khazars', wikidata='Q173282', present_day_codes='RUS;UKR;KAZ', founder_en='', founder_zh='', source=W)
KH_EN = ('The khaganate of the Khazars on the lower Volga, the Don steppe, the eastern Crimea and the northern Caucasus, a successor of the Western Turkic Khaganate ruled by a sacral khagan of '
         'probably Ashina descent and, from the 8th century, by a bek (king) who held the day-to-day command. Starts c. 650, when the Khazars emerged from the break-up of the Western Turkic '
         'Khaganate (between 630 and 650) and fought the Arabs at Balanjar (652); they subjugated the Onogur-Bulgars c. 668. The Arab–Khazar wars ended with Marwan\'s campaign (737) and the '
         'khagan\'s brief submission; the Bulanid beks and the ruling elite adopted Judaism (c. 740–800); Atil on the Volga became the capital and Sarkel was built on the Don (c. 840). Ends in '
         '969: Sviatoslav of Kiev took Sarkel (c. 965) and destroyed Atil (968 or 969; New World Encyclopedia). Khazar remnants (David c. 986–988, Georgius Tzul of Kerch to 1016) are noted, '
         'not counted. ' + T_A[0] + 'c. 700 (the Armenian History of the Caucasian Albanians names the Khazars; Nikephoros and Theophanes, writing c. 780–815 from earlier records, give Busir in 704–705 and Bihar in 732).')
KH_ZH = ('可萨人之汗国，据伏尔加河下游、顿河草原、克里米亚东部与北高加索，为西突厥汗国之继承者，由或出阿史那氏之神圣可汗统治，8世纪起另有掌日常军政之伯克（国王）。'
         '以约650年为始：是时可萨人自西突厥汗国之瓦解（630至650年间）中兴起，并于巴兰贾尔与阿拉伯人交战（652年）；约668年征服乌诺古尔—保加尔人。阿拉伯—可萨战争以马尔万之征（737年）与可汗之短暂臣服告终；'
         '布兰家诸伯克及统治集团改宗犹太教（约740—800年）；伏尔加河畔之阿的尔成为都城，顿河畔筑萨克尔（约840年）。969年终：基辅之斯维亚托斯拉夫取萨克尔（约965年）并毁阿的尔（968或969年；新世界百科）。'
         '可萨残余（约986—988年之大卫，至1016年之刻赤的格奥尔吉乌斯·楚尔）附记，不计入。' + T_A[1] + '约700年（《高加索阿尔巴尼亚史》载可萨人；尼基弗鲁斯与狄奥法内斯约780—815年据早期记载记704—705年之布西尔与732年之比哈尔）。')
SPN(KHZ, 1, W + ';' + NWE_SVI, KH_EN, KH_ZH, start=650, end=969, start_precision='circa', end_precision='circa')
rp(KHZ, [P(650, 737, 'The Arab–Khazar wars', '阿拉伯—可萨战争',
           'From the khaganate\'s emergence (c. 650): Balanjar (652), the conquest of the Bulgars (c. 668), Busir and Justinian II, the wars across the Caucasus, until Marwan\'s campaign (737).',
           '自汗国兴起（约650年）起：巴兰贾尔之战（652年），征服保加尔人（约668年），布西尔与查士丁尼二世，越高加索之诸战，至马尔万之征（737年）止。'),
         P(737, 840, 'The Bulanid conversion', '布兰家改宗',
           'From Marwan\'s campaign (737): the bek Bulan and the conversion of the ruling elite to Judaism, Obadiah\'s reforms, the marriage of Tzitzak to Constantine V, until Sarkel was built (c. 840).',
           '自马尔万之征（737年）起：伯克布兰与统治集团改宗犹太教，奥巴迪亚之改革，齐查克嫁君士坦丁五世，至萨克尔筑成（约840年）止。'),
         P(840, 940, 'Atil and Sarkel', '阿的尔与萨克尔',
           'From the building of Sarkel (c. 840): the Kabar revolt and the Magyars, the Rus\' Caspian raids (913), the war with the Alans and Byzantium under Aaron II, until Joseph\'s accession (c. 940).',
           '自萨克尔筑成（约840年）起：卡巴尔人起事与马扎尔人，罗斯之里海劫掠（913年），亚伦二世时与阿兰及拜占庭之战，至约瑟即位（约940年）止。'),
         P(940, 969, 'Joseph and the fall', '约瑟与覆亡',
           'From Joseph\'s accession (c. 940): his letter to Hasdai ibn Shaprut, the loss of the Crimean and Volga tributaries, until Sviatoslav destroyed Sarkel and Atil (965–969).',
           '自约瑟即位（约940年）起：其致哈斯戴·伊本·沙普鲁特之书信，失克里米亚与伏尔加诸附庸，至斯维亚托斯拉夫毁萨克尔与阿的尔（965—969年）止。')], src=W + ';' + NWE_SVI)

# --- Kievan Rus' (P00358)
d.set_polity(KR, enwiki='Kievan Rus\'', wikidata='Q1108445', present_day_codes='UKR;RUS;BLR', source=W)
KR_EN = ('The Rus\' state of the Rurikid princes from Oleg\'s capture of Kiev (882, the Primary Chronicle\'s date), ruling the East Slavic and Finnic tribes along the route from the Varangians '
         'to the Greeks. Oleg and Igor made the treaties with Byzantium (907, 911, 944); Olga ruled for her son, and Sviatoslav destroyed Khazaria (965–969) and fought in Bulgaria. Vladimir I '
         'adopted Christianity (988); after the war of his sons Yaroslav ruled all Rus\' (1036–1054), with Mstislav holding the left bank of the Dnieper in 1024–1036 (recorded, D8 a). His sons '
         'shared the land under the senior prince of Kiev; Vseslav of Polotsk held Kiev in 1068–1069; the princes\' congress of Liubech (1097) confirmed their patrimonies. Ends in 1132 at the death '
         'of Mstislav I: the principalities were then de facto independent (S54 D2, as Francia 843); Kiev passed to the Principality of Kiev (P00523). '
         'Traditional (nominal) start: 862 (the calling of the Varangians under Rurik to Novgorod; Cliopatria\'s "Rus\'" 880–881). '
         + T_A[0] + '911 (the treaty with Byzantium, its text preserved in the Primary Chronicle); Constantine VII\'s De administrando imperio (c. 950) describes the Rus\' of Kiev.')
KR_ZH = ('留里克诸王公之罗斯国家，自奥列格攻取基辅起（882年，《往年纪事》纪年），统治“自瓦良格至希腊之路”沿线之东斯拉夫与芬兰诸部。奥列格与伊戈尔与拜占庭立约（907、911、944年）；奥尔加为子摄政，'
         '斯维亚托斯拉夫摧毁可萨（965—969年）并转战保加利亚。弗拉基米尔一世皈依基督教（988年）；诸子相争后雅罗斯拉夫统一全罗斯（1036—1054年），1024—1036年间姆斯季斯拉夫据第聂伯河左岸（另行记录，D8 a）。'
         '其诸子在基辅长公之下分领其地；1068—1069年波洛茨克之弗谢斯拉夫据基辅；柳别奇王公会议（1097年）确认各自世袭领地。1132年姆斯季斯拉夫一世卒而终：诸公国此后事实上独立（S54 D2，同法兰克843年）；基辅由基辅公国（P00523）继承。'
         '传统（名义）起始：862年（召留里克等瓦良格人至诺夫哥罗德；Cliopatria“Rus’”880—881年）。' + T_A[1] + '911年（与拜占庭之和约，其文本存于《往年纪事》）；君士坦丁七世《帝国行政论》（约950年）记基辅之罗斯人。')
SPN(KR, 1, W, KR_EN, KR_ZH, start=882, end=1132, start_precision='exact', end_precision='exact')
rp(KR, [P(882, 945, 'Oleg and Igor', '奥列格与伊戈尔',
          'From Oleg\'s capture of Kiev (882): the tribute of the Drevlians and Severians, the treaties with Byzantium (907, 911, 944), the Caspian raids, until Igor was killed by the Drevlians (945).',
          '自奥列格攻取基辅（882年）起：德列夫利安人与塞维利安人之贡赋，与拜占庭之和约（907、911、944年），里海劫掠，至伊戈尔为德列夫利安人所杀（945年）止。'),
        P(945, 980, 'Olga and Sviatoslav', '奥尔加与斯维亚托斯拉夫',
          'From Igor\'s death (945): Olga\'s regency and baptism (957), Sviatoslav\'s destruction of Khazaria and wars in Bulgaria (965–971), his death (972) and the war of his sons, until Vladimir took Kiev (980).',
          '自伊戈尔死（945年）起：奥尔加摄政与受洗（957年），斯维亚托斯拉夫摧毁可萨与转战保加利亚（965—971年），其死（972年）与诸子之争，至弗拉基米尔取基辅（980年）止。'),
        P(980, 1054, 'Vladimir I and Yaroslav', '弗拉基米尔一世与雅罗斯拉夫',
          'From Vladimir\'s capture of Kiev (980): the baptism of Rus\' (988), the war of his sons (1015–1019), Mstislav\'s left bank (1024–1036), the Russkaya Pravda and St Sophia, until Yaroslav\'s death (1054).',
          '自弗拉基米尔取基辅（980年）起：罗斯受洗（988年），诸子之争（1015—1019年），姆斯季斯拉夫据左岸（1024—1036年），《罗斯法典》与圣索菲亚大教堂，至雅罗斯拉夫卒（1054年）止。'),
        P(1054, 1093, 'The Yaroslavichi', '雅罗斯拉维奇诸王公',
          'From Yaroslav\'s death (1054): the triumvirate of his sons, the Cuman raids and the Kiev uprising (1068), Vseslav\'s year in Kiev, Iziaslav\'s exiles, until Vsevolod I\'s death (1093).',
          '自雅罗斯拉夫卒（1054年）起：其诸子三头共治，库曼人入侵与基辅起义（1068年），弗谢斯拉夫据基辅一年，伊贾斯拉夫之流亡，至弗谢沃洛德一世卒（1093年）止。'),
        P(1093, 1132, 'Liubech and Monomakh', '柳别奇会议与莫诺马赫',
          'From Sviatopolk II\'s accession (1093): the congress of Liubech (1097), the campaigns against the Cumans, Vladimir Monomakh (1113) and Mstislav I, until Mstislav\'s death (1132).',
          '自斯维亚托波尔克二世即位（1093年）起：柳别奇会议（1097年），讨库曼人诸役，弗拉基米尔·莫诺马赫（1113年）与姆斯季斯拉夫一世，至姆斯季斯拉夫卒（1132年）止。')])

# --- Principality of Polotsk (P00413; D7 a)
d.set_polity(POL, enwiki='Principality of Polotsk', wikidata='Q517333', founder_en='Rogvolod', founder_zh='罗格沃洛德', source=W)
PO_EN = ('The principality of Polotsk on the Western Dvina, in the land of the Polotsk Krivichs. Starts c. 972 with Rogvolod, a Varangian "from overseas", the first prince attested, '
         'courted by both Vladimir and Yaropolk in the war after Sviatoslav\'s death (D7 a; the Primary Chronicle tells it under 980). Ends in 978, when Vladimir took Polotsk, killed Rogvolod '
         'and married his daughter Rogneda. Traditional (nominal) start: 862 (the Primary Chronicle\'s first mention of Polotsk, assigned by Rurik to one of his men). '
         + T_A[0] + 'the late 11th century (the contemporary entries of the Primary Chronicle, compiled in the 1110s from earlier annals); the midpoint of its years falls '
         'in the 1140s, when the Kievan Chronicle\'s entries are contemporary (the Boris stones of a Polotsk prince are of the 12th century).')
PO_ZH = ('西德维纳河畔波洛茨克克里维奇人土地上之波洛茨克公国。以约972年为始：首位见于记载之王公罗格沃洛德为“自海外来”之瓦良格人，斯维亚托斯拉夫死后弗拉基米尔与雅罗波尔克相争时皆求其助（D7 a；《往年纪事》系于980年）。'
         '978年弗拉基米尔取波洛茨克，杀罗格沃洛德，娶其女罗格涅达而终。传统（名义）起始：862年（《往年纪事》首次提及波洛茨克，留里克以之授其部下）。'
         + T_A[1] + '11世纪末（《往年纪事》之同时代条目，1110年代据早期年代记汇编）；其年数之中点落于1140年代，是时基辅编年史之条目为同时代记载（波洛茨克王公之鲍里斯石刻属12世纪）。')
SPN(POL, 1, W + ';' + EOU_POL, PO_EN, PO_ZH, start=972, end=978, start_precision='circa', end_precision='exact', certainty='disputed')
d.set_span(POL, 2, end=1129, end_precision='exact', certainty='probable', source=W + ';ruwiki', drop_phases=True)
d.add_gap(POL, last_year=1069, resume_year=1071, source=W + ';ruwiki', reason_en='Iziaslav of Kiev installed his sons Mstislav and Sviatopolk in Polotsk (1069–1071; D7 a)')
d.add_gap(POL, last_year=1222, resume_year=1232, source=W + ';ruwiki', reason_en='Sviatoslav Mstislavich of Smolensk held Polotsk (1222–1232; D7 a)')
P2_EN = ('After a dependency gap (978–1001: Vladimir I installed his son Iziaslav, Rogneda\'s son, in Polotsk, c. 987–988), Iziaslav\'s line kept Polotsk after his death: his son Vseslav (1001) '
         'and Bryachislav (1003–1044), who fought Yaroslav for Novgorod (1021), held it as izgoi, excluded from the Kievan succession; Vseslav Bryachislavich (1044) raided Novgorod (1066). '
         'Ends in 1069: defeated on the Nemiga (1067) and seized at the peace talks, Vseslav was proclaimed prince of Kiev by its rising (1068–1069); on his flight Iziaslav installed his sons in Polotsk.')
P2_ZH = ('经依附中断（978—1001年：弗拉基米尔一世立其子即罗格涅达之子伊贾斯拉夫于波洛茨克，约987—988年）后，伊贾斯拉夫一系于其卒后保有波洛茨克：其子弗谢斯拉夫（1001年）与布里亚切斯拉夫（1003—1044年；1021年与雅罗斯拉夫争诺夫哥罗德），'
         '以被排除于基辅继承之外之“伊兹戈伊”身份世守之；弗谢斯拉夫·布里亚切斯拉维奇（1044年）劫掠诺夫哥罗德（1066年）。1069年终：弗谢斯拉夫败于涅米加河（1067年）并于和谈时被执，基辅起义拥之为基辅王公（1068—1069年）；其出奔后伊贾斯拉夫以诸子据波洛茨克。')
P3_EN = ('After a gap (1069–1071: Iziaslav\'s sons Mstislav and Sviatopolk held Polotsk), Vseslav recovered his city (1071) and ruled to his death (1101). His sons divided the land into six '
         'principalities (Minsk, Vitebsk, Drutsk, Izyaslavl …), with the senior seat at Polotsk (which son held it is disputed). Ends in 1129, when Mstislav I of Kiev, after the campaign of 1127, '
         'seized Davyd, Rostislav and Sviatoslav Vseslavich and exiled them to Byzantium and gave Polotsk to his son Iziaslav.')
P3_ZH = ('经中断（1069—1071年：伊贾斯拉夫之子姆斯季斯拉夫与斯维亚托波尔克据波洛茨克）后，弗谢斯拉夫收复其城（1071年），统治至卒（1101年）。其诸子将其地分为六公国（明斯克、维捷布斯克、德鲁茨克、伊贾斯拉夫尔等），'
         '长位在波洛茨克（何子据之有争议）。1129年终：基辅之姆斯季斯拉夫一世继1127年之征伐，执达维德、罗斯季斯拉夫与斯维亚托斯拉夫·弗谢斯拉维奇，流放至拜占庭，以波洛茨克授其子伊贾斯拉夫。')
P4_EN = ('After a gap (1129–1132: Mstislav I\'s sons ruled Polotsk), the Polotsk house returned on Mstislav\'s death (1132) and the Polotsk veche invited Vasilko Sviatoslavich. The lines of '
         'Vitebsk, Drutsk and Minsk then took the senior seat in turn at the call of the veche (1151, 1159, 1162), with Smolensk interfering (Encyclopedia of Ukraine); Vladimir (1186–1216) fought '
         'the Sword Brothers on the Dvina. Ends in 1222, when Smolensk took Polotsk and installed Sviatoslav Mstislavich.')
P4_ZH = ('经中断（1129—1132年：姆斯季斯拉夫一世之子统治波洛茨克）后，姆斯季斯拉夫卒（1132年）而波洛茨克王室复归，波洛茨克市民会议迎立瓦西尔科·斯维亚托斯拉维奇。其后维捷布斯克、德鲁茨克与明斯克诸系应市民会议之召轮流居长位（1151、1159、1162年），'
         '斯摩棱斯克屡加干预（《乌克兰百科全书》）；弗拉基米尔（1186—1216年）于德维纳河与宝剑骑士团交战。1222年斯摩棱斯克取波洛茨克、立斯维亚托斯拉夫·姆斯季斯拉维奇而终。')
P5_EN = ('After a gap (1222–1232: Sviatoslav Mstislavich of Smolensk held Polotsk), Bryachislav Vasilkovich of the Vitebsk line recovered it (1232). Lithuanian princes followed from the mid-13th '
         'century: Tautvilas, Mindaugas\' nephew and Bryachislav\'s son-in-law (by 1252), and Gerdenis; Constantine made treaties with Riga. Polotsk was Lithuania\'s ally and from c. 1240 its vassal. '
         'Ends in 1307, when the Grand Duchy of Lithuania annexed it and installed the Gediminid Voin (Encyclopedia of Ukraine). Nominal end: 1392 (the end of its separate princes under Lithuania).')
P5_ZH = ('经中断（1222—1232年：斯摩棱斯克之斯维亚托斯拉夫·姆斯季斯拉维奇据波洛茨克）后，维捷布斯克系之布里亚切斯拉夫·瓦西尔科维奇收复之（1232年）。13世纪中叶起立陶宛王公相继：明道加斯之侄、布里亚切斯拉夫之婿陶特维拉斯（不迟于1252年）与格尔德尼斯；'
         '康斯坦丁与里加立约。波洛茨克为立陶宛之盟邦，约1240年起为其附庸。1307年立陶宛大公国吞并之、立格迪米纳斯家之沃因而终（《乌克兰百科全书》）。名义终止：1392年（立陶宛治下其单独王公之终）。')
for n, en, zh, sp_ in ((2, P2_EN, P2_ZH, 'exact'), (3, P3_EN, P3_ZH, 'exact'), (4, P4_EN, P4_ZH, 'exact'), (5, P5_EN, P5_ZH, 'exact')):
    SPN(POL, n, W + ';ruwiki;' + EOU_POL, en, zh, tag=False, start_precision=sp_, end_precision='exact', certainty='probable')
rp(POL, [P(972, 978, 'Rogvolod', '罗格沃洛德',
           'The Varangian Rogvolod\'s principality (c. 972–978), between Yaropolk of Kiev and Vladimir of Novgorod, until Vladimir took Polotsk (978).',
           '瓦良格人罗格沃洛德之公国（约972—978年），处基辅之雅罗波尔克与诺夫哥罗德之弗拉基米尔之间，至弗拉基米尔取波洛茨克（978年）止。'),
         P(1001, 1044, 'Bryachislav', '布里亚切斯拉夫',
           'From Iziaslav\'s death (1001): Vseslav and Bryachislav, the sack of Novgorod and the war with Yaroslav (1021), the towns of Vitebsk and Usvyat, until Bryachislav\'s death (1044).',
           '自伊贾斯拉夫卒（1001年）起：弗谢斯拉夫与布里亚切斯拉夫，劫掠诺夫哥罗德与对雅罗斯拉夫之战（1021年），维捷布斯克与乌斯维亚特诸城，至布里亚切斯拉夫卒（1044年）止。'),
         P(1044, 1069, 'Vseslav before his capture', '被执以前之弗谢斯拉夫',
           'From Vseslav\'s accession (1044): St Sophia of Polotsk, the raid on Novgorod (1066), the Nemiga (1067), his captivity and year as prince of Kiev, until Iziaslav took Polotsk (1069).',
           '自弗谢斯拉夫即位（1044年）起：波洛茨克圣索菲亚教堂，劫掠诺夫哥罗德（1066年），涅米加河之战（1067年），其被囚与为基辅王公之一年，至伊贾斯拉夫取波洛茨克（1069年）止。'),
         P(1071, 1101, 'Vseslav restored', '弗谢斯拉夫复位',
           'From Vseslav\'s recovery of Polotsk (1071): wars with the Yaroslavichi and Vladimir Monomakh (1078–1085), until his death (1101).',
           '自弗谢斯拉夫收复波洛茨克（1071年）起：与雅罗斯拉维奇诸王公及弗拉基米尔·莫诺马赫之战（1078—1085年），至其卒（1101年）止。'),
         P(1101, 1129, 'The sons of Vseslav', '弗谢斯拉夫诸子',
           'From the division of 1101: the senior seat at Polotsk amid the six branches, Gleb of Minsk\'s wars, Mstislav I\'s campaign (1127), until the exile of the princes (1129).',
           '自1101年分地起：六支之中波洛茨克之长位，明斯克之格列布之诸战，姆斯季斯拉夫一世之征（1127年），至诸王公被流放（1129年）止。'),
         P(1132, 1186, 'The rotation of the lines', '诸系轮替',
           'From the return of the house (1132): the veche\'s choice among the Vitebsk, Drutsk and Minsk lines (1151, 1159, 1162), Smolensk\'s interference, until Vladimir\'s accession (1186).',
           '自王室复归（1132年）起：市民会议于维捷布斯克、德鲁茨克与明斯克诸系间之择立（1151、1159、1162年），斯摩棱斯克之干预，至弗拉基米尔即位（1186年）止。'),
         P(1186, 1222, 'Vladimir and the Livonian crusade', '弗拉基米尔与利沃尼亚十字军',
           'From Vladimir\'s accession (1186): the Dvina tributaries Koknese and Jersika, the founding of Riga (1201) and the wars with the Sword Brothers, until Smolensk took Polotsk (1222).',
           '自弗拉基米尔即位（1186年）起：德维纳河诸附庸科克内塞与耶尔西卡，里加建城（1201年）与对宝剑骑士团之战，至斯摩棱斯克取波洛茨克（1222年）止。'),
         P(1232, 1307, 'Bryachislav and the Lithuanian princes', '布里亚切斯拉夫与立陶宛诸王公',
           'From Bryachislav\'s recovery of Polotsk (1232): Lithuanian princes from Tautvilas, the treaties with Riga, vassalage to Lithuania, until the annexation (1307).',
           '自布里亚切斯拉夫收复波洛茨克（1232年）起：陶特维拉斯以降之立陶宛王公，与里加之条约，臣属立陶宛，至被吞并（1307年）止。')], src=W + ';ruwiki')

# ------------------------------------------------------------------ 2b. names
NAMES = [(KHZ, 'conventional', 'Khazaria', '可萨', '', '', 'The usual name of the country (enwiki; Cliopatria "Khazaria")', '该国之通称（英文维基；Cliopatria“Khazaria”）'),
         (OGB, 'alternative', 'Patria Onoguria', '乌诺古尔之地', '', '', 'The Latin name in Western medieval authors (enwiki)', '西方中世纪作者之拉丁名称（英文维基）'),
         (BOS, 'conventional', 'Cimmerian Bosporus', '辛梅里安博斯普鲁斯', '', '', 'The usual ancient name after the strait (enwiki; Cliopatria)', '依海峡而得之通行古称（英文维基；Cliopatria）'),
         (BOS2, 'conventional', 'Cimmerian Bosporus', '辛梅里安博斯普鲁斯', '', '', 'The usual ancient name after the strait (enwiki; Cliopatria)', '依海峡而得之通行古称（英文维基；Cliopatria）'),
         (VBU, 'alternative', 'Volga–Kama Bulgaria', '伏尔加—卡马保加利亚', '', '', 'Name used in modern historiography (enwiki)', '现代史学所用名称（英文维基）'),
         (ALA, 'alternative', 'Kingdom of the Alans', '阿兰人之王国', '', '', 'Descriptive name (enwiki)', '描述性名称（英文维基）'),
         (SCY, 'historiographic', 'Royal Scythians', '王族斯基泰人', '', '', 'Herodotus\' name for the ruling Scythians (enwiki)', '希罗多德对统治之斯基泰人之称呼（英文维基）'),
         (SMN, 'historiographic', 'Late Scythian kingdom', '晚期斯基泰王国', '', '', 'Name in modern archaeology (Late Scythian culture; enwiki)', '现代考古学所用名称（晚期斯基泰文化；英文维基）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
LEG_RIDS = {r['ruler_id'] for pid in LEG for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.king', role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基')):
    if e == '' and s != '':
        ep = 'unknown'
    if s == '' and e != '':
        sp = 'unknown'
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def FL(pid, en, zh, y, x_en='', x_zh='', cert='disputed', src=W, rid=None, title='title.king', role='monarch', y2=None, lst=('enwiki', '英文维基'), alt_en='', alt_zh=''):
    return R(pid, rid, en, zh, y, y if y2 is None else y2, title, role, sp='floruit', ep='floruit', cert=cert, x_en=x_en, x_zh=x_zh, src=src, lst=lst, alt_en=alt_en, alt_zh=alt_zh)
def DEL(rid, why, src=W):
    d.delete_ruler(rid, reason=why, source=src); DROP.add(rid)
EX = dict(sp='exact', ep='exact')

# --- Old Great Bulgaria (enwiki "Kubrat", "Batbayan")
LO = ('enwiki "Kubrat" and "Batbayan"', '英文维基“库布拉特”与“巴特巴扬”')
R(OGB, 'R004896', 'Kubrat', '库布拉特', 632, 665, 'title.khan_kehan', cert='disputed', lst=LO, x_en='of the Dulo clan; died between 650 and 665', x_zh='杜洛氏；卒于650至665年间')
R(OGB, 'R004897', 'Batbayan', '巴特巴扬', 665, 668, 'title.khan_kehan', cert='disputed', lst=LO, x_en='Kubrat\'s eldest son; ruled three years before the Khazar conquest', x_zh='库布拉特长子；可萨征服前在位三年')

# --- Khazar Khaganate (enwiki "List of Khazar rulers"): khagans as monarchs, the Bulanid beks as effective rulers (A.1 dual rule)
LK = ('enwiki "List of Khazar rulers"', '英文维基“可萨统治者列表”')
KG, KB, ER = 'title.khagan', 'title.khagan_bek', 'effective_ruler'
R(KHZ, 'R004930', 'Irbis', '伊里比斯', 650, 650, KG, sp='floruit', ep='floruit', cert='disputed', lst=LK, x_en='possibly Irbis Seguy of the Western Turks; doubtful', x_zh='或即西突厥之乙毗射匮；存疑')
R(KHZ, 'R004931', 'Busir', '布西尔', 690, 715, KG, cert='probable', lst=LK, alt_en='Busir Glavan', alt_zh='布西尔·格利亚万', x_en='sheltered Justinian II and gave him his sister Theodora (704–705)', x_zh='庇护查士丁尼二世并以其妹狄奥多拉嫁之（704—705年）')
R(KHZ, 'R004934', 'Barjik', '巴尔吉克', 715, 732, KG, lst=LK, x_en='commander in the Arab–Khazar war; 715–731/732', x_zh='阿拉伯—可萨战争之统帅；715—731/732年')
R(KHZ, 'R004936', 'Bihar', '比哈尔', 732, 732, KG, sp='floruit', ep='floruit', cert='disputed', lst=LK, x_en='father of Tzitzak, who married Constantine V (732)', x_zh='齐查克之父，齐查克嫁君士坦丁五世（732年）')
R(KHZ, 'R004937', 'Prisbit', '普里斯比特', 732, 735, 'title.regent_shezheng', 'regent', cert='disputed', lst=LK, x_en='a woman, possibly a regent, in the early 730s', x_zh='女性，或为730年代初之摄政')
R(KHZ, 'R004939', 'Baghatur', '巴加图尔', 760, 760, KG, sp='floruit', ep='floruit', cert='disputed', lst=LK, x_en='c. 760', x_zh='约760年')
R(KHZ, 'R004942', 'Tarkhan', '塔尔汗', 840, 849, KG, cert='disputed', lst=LK, x_en='"Tarkhan, king of the Khazars" in Arab sources of the 840s; possibly a general\'s title', x_zh='840年代阿拉伯史料所称“可萨王塔尔汗”；或为将军之衔')
R(KHZ, 'R004943', 'Zachariah', '撒迦利亚', 861, 861, KG, sp='floruit', ep='floruit', cert='disputed', lst=LK, x_en='c. 861', x_zh='约861年')
R(KHZ, 'R004932', 'Alp Tarkhan', '阿尔普·塔尔汗', 710, 710, KB, ER, sp='floruit', ep='floruit', cert='disputed', lst=LK, x_en='early 8th century; possibly a bek before the Bulanids', x_zh='8世纪初；或为布兰家以前之伯克')
R(KHZ, 'R004935', 'Tar\'mach', '塔尔马赫', 730, 730, KB, ER, sp='floruit', ep='floruit', cert='disputed', lst=LK, x_en='c. 730', x_zh='约730年')
R(KHZ, 'R004933', 'Hazer Tarkhan', '哈泽尔·塔尔汗', '', 737, KB, ER, cert='disputed', lst=LK, x_en='killed in Marwan\'s campaign (737)', x_zh='死于马尔万之征（737年）')
R(KHZ, 'R004938', 'Bulan', '布兰', 740, 740, KB, ER, sp='floruit', ep='floruit', cert='disputed', lst=LK, alt_en='Sabriel', alt_zh='萨布里埃尔', x_en='first of the Jewish beks (Joseph\'s Reply)', x_zh='首位犹太教伯克（约瑟复信）')
R(KHZ, 'R004940', 'Obadiah', '奥巴迪亚', 786, 809, KB, ER, cert='disputed', lst=LK, x_en='c. 786–809; reformed Khazar Judaism', x_zh='约786—809年；改革可萨犹太教')
R(KHZ, 'R004944', 'Aaron I', '亚伦一世', 900, 900, KB, ER, sp='floruit', ep='floruit', cert='disputed', lst=LK, x_en='c. 900', x_zh='约900年')
R(KHZ, 'R004945', 'Benjamin', '便雅悯', 920, 920, KB, ER, sp='floruit', ep='floruit', cert='disputed', lst=LK, x_en='c. 920; war with a Byzantine-led coalition (Schechter Letter)', x_zh='约920年；与拜占庭主导之联盟交战（谢克特信）')
R(KHZ, 'R004946', 'Aaron II', '亚伦二世', 928, 940, KB, ER, cert='disputed', lst=LK, x_en='late 920s – 940; defeated the Alans', x_zh='920年代末—940年；击败阿兰人')
R(KHZ, 'R004947', 'Joseph', '约瑟', 940, 965, KB, ER, ep='circa', lst=LK, x_en='940–965; wrote to Hasdai ibn Shaprut', x_zh='940—965年；致书哈斯戴·伊本·沙普鲁特')
DEL('R004941', 'Khan-Tuvan (c. 825–830) is a hypothesis of O. Pritsak from the Norse sagas (enwiki "List of Khazar rulers"), not a ruler in a record (S218)')

# --- Kievan Rus' (enwiki "Grand Prince of Kiev"; the tenures of 1015–1019 and 1068–1078 from the princes' articles)
LR = ('enwiki "Grand Prince of Kiev" (table) and the princes\' articles', '英文维基“基辅大公”（表）及诸王公条目')
PW, GP = 'title.prince_wanggong', 'title.grand_prince'
R(KR, 'R006579', 'Oleg', '奥列格', 882, 912, PW, sp='exact', ep='circa', cert='disputed', lst=LR, x_en='took Kiev in 882 (or 889); died 912, 922 or later', x_zh='882年（或889年）取基辅；卒于912年、922年或更晚')
R(KR, 'R006580', 'Igor', '伊戈尔', 912, 945, PW, **EX, lst=LR, x_en='killed by the Drevlians', x_zh='为德列夫利安人所杀')
R(KR, 'R006581', 'Olga', '奥尔加', 945, 962, 'title.regent_shezheng', 'regent', sp='exact', ep='circa', lst=LR, x_en='regent for her son Sviatoslav', x_zh='为其子斯维亚托斯拉夫摄政')
R(KR, 'R006582', 'Sviatoslav I', '斯维亚托斯拉夫一世', 962, 972, PW, sp='circa', ep='exact', lst=LR, x_en='prince from 945, ruling in person from c. 962; killed by the Pechenegs', x_zh='945年起为王公，约962年起亲政；为佩切涅格人所杀')
R(KR, 'R006583', 'Yaropolk I', '雅罗波尔克一世', 972, 980, PW, **EX, lst=LR)
R(KR, 'R006584', 'Vladimir I', '弗拉基米尔一世', 980, 1015, PW, **EX, lst=LR, alt_en='Vladimir the Great', alt_zh='弗拉基米尔大帝', x_en='baptised Rus\' (988)', x_zh='使罗斯受洗（988年）')
R(KR, 'R006585', 'Sviatopolk I', '斯维亚托波尔克一世', 1015, 1016, PW, **EX, lst=LR, x_en='first tenure, until Yaroslav\'s victory at Liubech', x_zh='第一次在位，至雅罗斯拉夫于柳别奇获胜')
R(KR, None, 'Yaroslav I', '雅罗斯拉夫一世', 1016, 1018, GP, **EX, lst=LR, alt_en='Yaroslav the Wise', alt_zh='智者雅罗斯拉夫', x_en='first tenure, until Sviatopolk and Bolesław I took Kiev', x_zh='第一次在位，至斯维亚托波尔克与博莱斯瓦夫一世取基辅')
R(KR, None, 'Sviatopolk I', '斯维亚托波尔克一世', 1018, 1019, PW, **EX, lst=LR, x_en='second tenure, with Polish troops', x_zh='第二次在位，借波兰军队')
R(KR, 'R006586', 'Yaroslav I', '雅罗斯拉夫一世', 1019, 1054, GP, **EX, lst=LR, alt_en='Yaroslav the Wise', alt_zh='智者雅罗斯拉夫', x_en='second tenure; Mstislav held the left bank 1024–1036', x_zh='第二次在位；1024—1036年姆斯季斯拉夫据左岸')
R(KR, 'R006587', 'Iziaslav I', '伊贾斯拉夫一世', 1054, 1068, GP, **EX, lst=LR, x_en='first tenure, until the Kiev uprising (14 September 1068)', x_zh='第一次在位，至基辅起义（1068年9月14日）')
R(KR, None, 'Vseslav', '弗谢斯拉夫', 1068, 1069, PW, **EX, lst=LR, alt_en='Vseslav of Polotsk', alt_zh='波洛茨克的弗谢斯拉夫', x_en='14 September 1068 – April 1069, raised by the Kiev uprising; prince of Polotsk', x_zh='1068年9月14日—1069年4月，由基辅起义拥立；波洛茨克王公')
R(KR, None, 'Iziaslav I', '伊贾斯拉夫一世', 1069, 1073, GP, **EX, lst=LR, x_en='second tenure, May 1069 – 22 March 1073, with Polish help', x_zh='第二次在位，1069年5月—1073年3月22日，借波兰之助')
R(KR, 'R006588', 'Sviatoslav II', '斯维亚托斯拉夫二世', 1073, 1076, GP, **EX, lst=LR)
R(KR, 'R006589', 'Vsevolod I', '弗谢沃洛德一世', 1076, 1077, GP, **EX, lst=LR, x_en='first tenure', x_zh='第一次在位')
R(KR, 'R006590', 'Iziaslav I', '伊贾斯拉夫一世', 1077, 1078, GP, **EX, lst=LR, x_en='third tenure; killed at Nezhatina Niva', x_zh='第三次在位；战死于涅扎季纳尼瓦')
R(KR, 'R006591', 'Vsevolod I', '弗谢沃洛德一世', 1078, 1093, GP, **EX, lst=LR, x_en='second tenure', x_zh='第二次在位')
R(KR, 'R006592', 'Sviatopolk II', '斯维亚托波尔克二世', 1093, 1113, GP, **EX, lst=LR)
R(KR, 'R006593', 'Vladimir II Monomakh', '弗拉基米尔二世·莫诺马赫', 1113, 1125, GP, **EX, lst=LR)
R(KR, 'R006594', 'Mstislav I', '姆斯季斯拉夫一世', 1125, 1132, GP, **EX, lst=LR, alt_en='Mstislav the Great', alt_zh='大姆斯季斯拉夫')

# --- Principality of Polotsk (ruwiki "Список князей полоцких"; enwiki "Prince of Polotsk"; D7 a)
LP = ('ruwiki "Список князей полоцких"; enwiki "Prince of Polotsk"', '俄文维基“波洛茨克王公列表”；英文维基“波洛茨克王公”')
SPO = 'ruwiki;enwiki'
R(POL, 'R007105', 'Rogvolod', '罗格沃洛德', 972, 978, PW, sp='circa', ep='exact', cert='disputed', src=SPO, lst=LP, x_en='a Varangian "from overseas"; killed by Vladimir', x_zh='“自海外来”之瓦良格人；为弗拉基米尔所杀')
R(POL, 'R007108', 'Vseslav Izyaslavich', '弗谢斯拉夫·伊贾斯拉维奇', 1001, 1003, PW, **EX, src=SPO, lst=LP)
R(POL, 'R007109', 'Bryachislav Izyaslavich', '布里亚切斯拉夫·伊贾斯拉维奇', 1003, 1044, PW, **EX, src=SPO, lst=LP)
R(POL, 'R007110', 'Vseslav Bryachislavich', '弗谢斯拉夫·布里亚切斯拉维奇', 1044, 1069, PW, **EX, src=SPO, lst=LP, alt_en='Vseslav the Seer', alt_zh='术士弗谢斯拉夫', x_en='first tenure; captive in Kiev 1067–1068 and its prince 1068–1069', x_zh='第一次在位；1067—1068年囚于基辅，1068—1069年为基辅王公')
R(POL, None, 'Vseslav Bryachislavich', '弗谢斯拉夫·布里亚切斯拉维奇', 1071, 1101, PW, **EX, src=SPO, lst=LP, alt_en='Vseslav the Seer', alt_zh='术士弗谢斯拉夫', x_en='second tenure, to his death (14 April 1101)', x_zh='第二次在位，至其卒（1101年4月14日）')
R(POL, 'R007111', 'Rogvolod-Boris Vseslavich', '罗格沃洛德-鲍里斯·弗谢斯拉维奇', 1101, 1128, PW, sp='exact', ep='exact', cert='disputed', src=SPO, lst=LP,
  x_en='which son held Polotsk after 1101 is disputed; ruwiki dates him 1127–1128', x_zh='1101年后何子据波洛茨克有争议；俄文维基作1127—1128年')
R(POL, None, 'Davyd Vseslavich', '达维德·弗谢斯拉维奇', 1128, 1129, PW, **EX, src=SPO, lst=LP, x_en='exiled to Byzantium (1129)', x_zh='被流放至拜占庭（1129年）')
DEL('R007114', 'Sviatopolk Mstislavich, Mstislav I\'s son, held Polotsk in 1132 as a Kievan appointee until the house returned (ruwiki); inside the gap 1129–1132 (D7 a; S218)', src=SPO)
R(POL, 'R007115', 'Vasilko Sviatoslavich', '瓦西尔科·斯维亚托斯拉维奇', 1132, 1144, PW, **EX, src=SPO, lst=LP, x_en='of the Vitebsk line', x_zh='维捷布斯克系')
R(POL, 'R007116', 'Rogvolod-Vasily Borisovich', '罗格沃洛德-瓦西里·鲍里索维奇', 1144, 1151, PW, **EX, src=SPO, lst=LP, x_en='first tenure; of the Drutsk line', x_zh='第一次在位；德鲁茨克系')
DEL('R007117', 'Gleb Rogvolodovich held Drutsk, not Polotsk, in 1151–1158; Polotsk was then held by Rostislav Glebovich (ruwiki list; S218)', src=SPO)
R(POL, None, 'Rostislav Glebovich', '罗斯季斯拉夫·格列博维奇', 1151, 1159, PW, **EX, src=SPO, lst=LP, x_en='of the Minsk line', x_zh='明斯克系')
R(POL, 'R007118', 'Rogvolod-Vasily Borisovich', '罗格沃洛德-瓦西里·鲍里索维奇', 1159, 1162, PW, **EX, src=SPO, lst=LP, x_en='second tenure', x_zh='第二次在位')
DEL('R007119', 'Gleb Rogvolodovich did not hold Polotsk in 1159–1162 (Rogvolod-Vasily did; ruwiki list; S218)', src=SPO)
DEL('R007120', 'Rogvolod III did not hold Polotsk in 1162–1170 (Vseslav Vasilkovich did, with Volodar Glebovich in 1167; ruwiki list; S218)', src=SPO)
DEL('R007121', 'Gleb Rogvolodovich did not hold Polotsk in 1170–1186 (Vseslav Vasilkovich and then Boris did; ruwiki list; S218)', src=SPO)
R(POL, None, 'Vseslav Vasilkovich', '弗谢斯拉夫·瓦西尔科维奇', 1162, 1167, PW, **EX, src=SPO, lst=LP, x_en='first tenure; of the Vitebsk line', x_zh='第一次在位；维捷布斯克系')
R(POL, None, 'Volodar Glebovich', '沃洛达尔·格列博维奇', 1167, 1167, PW, **EX, src=SPO, lst=LP, x_en='of the Minsk line', x_zh='明斯克系')
R(POL, None, 'Vseslav Vasilkovich', '弗谢斯拉夫·瓦西尔科维奇', 1167, 1180, PW, sp='exact', ep='circa', src=SPO, lst=LP, x_en='second tenure, to after 1180', x_zh='第二次在位，至1180年后')
R(POL, 'R007122', 'Boris', '鲍里斯', 1180, 1186, PW, sp='circa', ep='circa', cert='disputed', src=SPO, lst=LP, x_en='after 1180 – 1184/1186', x_zh='1180年后—1184/1186年')
R(POL, 'R007123', 'Vladimir', '弗拉基米尔', 1186, 1216, PW, sp='circa', ep='exact', src=SPO, lst=LP, x_en='of the Minsk line; fought the Sword Brothers', x_zh='明斯克系；与宝剑骑士团交战')
R(POL, 'R007124', 'Vasilko', '瓦西尔科', 1216, 1222, PW, sp='exact', ep='circa', cert='disputed', src=SPO, lst=LP, x_en='1216 – 1220s', x_zh='1216年—1220年代')
R(POL, 'R007125', 'Bryachislav Vasilkovich', '布里亚切斯拉夫·瓦西尔科维奇', 1232, 1248, PW, sp='exact', ep='circa', cert='disputed', src=SPO, lst=LP, x_en='to after 1241, before 1248; father-in-law of Alexander Nevsky', x_zh='至1241年后、1248年前；亚历山大·涅夫斯基之岳父')
R(POL, 'R007126', 'Tautvilas', '陶特维拉斯', 1252, 1263, PW, sp='circa', ep='exact', src=SPO, lst=LP, x_en='by 1252; nephew of Mindaugas, son-in-law of Bryachislav', x_zh='不迟于1252年；明道加斯之侄，布里亚切斯拉夫之婿')
R(POL, None, 'Gerdenis', '格尔德尼斯', 1264, 1267, PW, **EX, src=SPO, lst=LP, x_en='Lithuanian prince', x_zh='立陶宛王公')
R(POL, 'R007127', 'Constantine', '康斯坦丁', '', 1262, PW, ep='circa', cert='disputed', src=SPO, lst=LP, alt_en='Constantine the Armless', alt_zh='无臂康斯坦丁', x_en='first tenure, before 1262; probably Bryachislav\'s son', x_zh='第一次在位，1262年前；或为布里亚切斯拉夫之子')
R(POL, 'R007128', 'Constantine', '康斯坦丁', 1270, 1290, PW, cert='disputed', src=SPO, lst=LP, alt_en='Constantine the Armless', alt_zh='无臂康斯坦丁', x_en='second tenure, 1270s – c. 1290; treaties with Riga', x_zh='第二次在位，1270年代—约1290年；与里加立约')
DEL('R007129', 'Voin (Vainius), the Gediminid installed by Lithuania at the annexation of 1307, is the end of the polity, not its prince (S218)', src=SPO)

# --- Scythian Kingdom (enwiki "Scythians", kings' list; Britannica)
LS = ('enwiki "Scythians" (list of kings)', '英文维基“斯基泰人”（王表）')
FL(SCY, 'Idanthyrsus', '伊丹图尔索斯', -513, x_en='king who resisted Darius I (c. 513); enwiki: c. 530 – c. 510', x_zh='抵抗大流士一世之王（约前513年）；英文维基：约前530—约前510年')
R(SCY, None, 'Ariapeithes', '阿里阿佩忒斯', -490, -460, cert='disputed', lst=LS, x_en='Herodotus IV.76–78', x_zh='希罗多德卷四第76—78节')
R(SCY, None, 'Scyles', '斯库勒斯', -460, -450, cert='disputed', lst=LS, x_en='son of Ariapeithes; overthrown for his Greek ways (Herodotus IV.78–80)', x_zh='阿里阿佩忒斯之子；因慕希腊之俗被废（希罗多德卷四第78—80节）')
R(SCY, None, 'Octamasadas', '奥克塔马萨达斯', -450, -430, cert='disputed', lst=LS, x_en='half-brother of Scyles', x_zh='斯库勒斯之异母兄弟')
R(SCY, None, 'Ateas', '阿忒阿斯', -360, -339, sp='circa', ep='exact', src='enwiki;' + BRIT_SCY, lst=LS, x_en='c. 360s–339; killed fighting Philip II', x_zh='约前360年代—前339年；与腓力二世交战阵亡')
FL(SCY, 'Agaros', '阿伽罗斯', -310, x_en='sent troops to Satyros II in the Bosporan civil war (Diodorus)', x_zh='于博斯普鲁斯内战中遣兵助萨提罗斯二世（狄奥多罗斯）')

# --- Scythia Minor (enwiki "Skilurus", "Palacus")
LSM = ('enwiki "Skilurus" and "Palacus"', '英文维基“斯基卢罗斯”与“帕拉科斯”')
R(SMN, None, 'Skilurus', '斯基卢罗斯', '', -112, cert='disputed', lst=LSM, x_en='king of Scythia at Neapolis; coins struck at Olbia; died during the war with Mithridates VI', x_zh='尼亚波利斯之斯基泰王；于奥尔比亚铸币；卒于对米特里达梯六世之战中')
R(SMN, None, 'Palakus', '帕拉科斯', -112, -108, cert='disputed', lst=LSM, x_en='son of Skilurus; defeated by Diophantus', x_zh='斯基卢罗斯之子；为狄奥芬托斯所败')

# --- Bosporan Kingdom (enwiki "List of kings of the Cimmerian Bosporus"); archons to Eumelos, kings (basileus) from Spartocus III
LB = ('enwiki "List of kings of the Cimmerian Bosporus"', '英文维基“辛梅里安博斯普鲁斯诸王列表”')
AR, BA, BQ, RG = 'title.archon', 'title.basileus', 'title.basilissa', 'title.regent_shezheng'
FL(BOS, 'Archaeanax', '阿凯阿纳克斯', -480, title=AR, lst=LB, x_en='seized Panticapaeum c. 480; his successors are unnamed', x_zh='约前480年夺取潘提卡彭；其继承者佚名')
for en, zh, s, e, t, kw, xe, xz in [
        ('Spartocus I', '斯巴达科斯一世', -438, -433, AR, EX, 'founder of the Spartocid dynasty', '斯巴达科斯王朝之建立者'),
        ('Satyros I', '萨提罗斯一世', -433, -389, AR, EX, 'died at the siege of Theodosia', '死于狄奥多西亚之围'),
        ('Seleukos', '塞琉科斯', -433, -393, AR, {}, 'co-ruler with Satyros I', '与萨提罗斯一世共治'),
        ('Leukon I', '琉孔一世', -389, -349, AR, EX, 'annexed Theodosia and Sindica; honoured by Athens', '兼并狄奥多西亚与辛迪卡；受雅典表彰'),
        ('Gorgippos', '戈尔吉波斯', -389, -349, AR, {}, 'co-ruler with Leukon I, governor of Sindica', '与琉孔一世共治，辛迪卡总督'),
        ('Paerisades I', '派里萨德斯一世', -349, -311, AR, EX, '', ''),
        ('Spartocus II', '斯巴达科斯二世', -349, -344, AR, EX, 'co-ruler with Paerisades I', '与派里萨德斯一世共治'),
        ('Satyros II', '萨提罗斯二世', -311, -310, AR, EX, 'killed in the civil war with his brother Eumelos', '死于与其弟欧墨洛斯之内战'),
        ('Prytanis', '普律塔尼斯', -310, -309, AR, EX, '', ''),
        ('Eumelos', '欧墨洛斯', -309, -304, AR, EX, 'won the civil war; fought the pirates', '赢得内战；讨伐海盗'),
        ('Spartocus III', '斯巴达科斯三世', -304, -284, BA, EX, 'the first to take the royal title', '首位称王者'),
        ('Paerisades II', '派里萨德斯二世', -284, -250, BA, dict(sp='exact', ep='circa'), '', ''),
        ('Spartocus IV', '斯巴达科斯四世', -250, -240, BA, {}, '', ''),
        ('Leukon II', '琉孔二世', -240, -210, BA, {}, '', ''),
        ('Spartocus V', '斯巴达科斯五世', -200, -180, BA, {}, '', ''),
        ('Paerisades III', '派里萨德斯三世', -180, -170, BA, {}, 'enwiki "Paerisades IV Philometor": c. 180–150', '英文维基“派里萨德斯四世”：约前180—前150年'),
        ('Paerisades IV', '派里萨德斯四世', -170, -150, BA, {}, 'with Kamasarye, then alone; his article gives c. 150–125', '先与卡马萨里耶共治后独治；其条目作约前150—前125年'),
        ('Spartocus VI', '斯巴达科斯六世', -150, -140, BA, dict(cert='disputed'), 'existence uncertain', '存在与否不确定'),
        ('Paerisades V', '派里萨德斯五世', -140, -109, BA, dict(sp='circa', ep='circa'), 'ceded the kingdom to Mithridates VI; killed by Saumakos; his article gives 125–109', '将王国让与米特里达梯六世；为绍马科斯所杀；其条目作前125—前109年')]:
    R(BOS, None, en, zh, s, e, t, cert=kw.get('cert', 'probable'), sp=kw.get('sp', 'circa'), ep=kw.get('ep', 'circa'), lst=LB, x_en=xe, x_zh=xz)
R(BOS, None, 'Hygiainon', '许吉埃农', -210, -200, RG, 'regent', cert='disputed', lst=LB, x_en='archon, regent between Leukon II and Spartocus V', x_zh='执政官，琉孔二世与斯巴达科斯五世之间之摄政')
R(BOS, None, 'Kamasarye', '卡马萨里耶', -180, -160, BQ, cert='disputed', lst=LB, x_en='queen; wife of Paerisades III, later of Argotos', x_zh='女王；派里萨德斯三世之妻，后嫁阿尔戈托斯')
R(BOS2, None, 'Pharnaces II', '法尔纳克二世', -63, -47, BA, **EX, src='enwiki;' + EOU_BOS, lst=LB, x_en='son of Mithridates VI, confirmed by Pompey; defeated at Zela', x_zh='米特里达梯六世之子，经庞培确认；败于泽拉')
R(BOS2, None, 'Asander', '阿桑德罗斯', -47, -17, BA, sp='exact', ep='circa', lst=LB, x_en='archon, then king; Pharnaces\' general, husband of Dynamis', x_zh='先为执政官后称王；法尔纳克之将，狄纳米斯之夫')
R(BOS2, None, 'Dynamis', '狄纳米斯', -47, -15, BQ, sp='exact', ep='circa', lst=LB, x_en='daughter of Pharnaces II; queen with Asander, then Scribonius', x_zh='法尔纳克二世之女；与阿桑德罗斯、继与斯克里伯尼乌斯共为王')
R(BOS2, None, 'Mithridates of Pergamon', '帕加马的米特里达梯', -47, -46, BA, 'rival_claimant', cert='disputed', lst=LB, alt_en='Mithridates II', alt_zh='米特里达梯二世', x_en='Caesar\'s nominee, killed by Asander', x_zh='凯撒所立，为阿桑德罗斯所杀')
R(BOS2, None, 'Scribonius', '斯克里伯尼乌斯', -16, -15, BA, 'rival_claimant', cert='disputed', lst=LB, x_en='usurper who married Dynamis; killed by the Bosporans', x_zh='娶狄纳米斯之篡位者；为博斯普鲁斯人所杀')
R(BOS2, None, 'Dynamis', '狄纳米斯', -8, 8, BQ, cert='disputed', lst=LB, x_en='second reign after Polemon I\'s death, to c. 7/8 CE', x_zh='波勒蒙一世死后第二次在位，至约7/8年')
R(BOS2, None, 'Aspurgus', '阿斯普尔戈斯', -8, 38, BA, sp='circa', ep='exact', lst=LB, x_en='son of Asander and Dynamis; king from 14 CE with Roman recognition', x_zh='阿桑德罗斯与狄纳米斯之子；14年起获罗马承认称王')
R(BOS2, None, 'Mithridates III', '米特里达梯三世', 38, 45, BA, sp='circa', ep='circa', lst=LB, x_en='enwiki list 42–46; deposed by Claudius', x_zh='英文维基王表作42—46年；为克劳狄乌斯所废')
R(BOS2, None, 'Cotys I', '科提斯一世', 45, 63, BA, sp='circa', ep='exact', lst=LB, x_en='brother of Mithridates III, installed by Claudius; the list gives 46–78', x_zh='米特里达梯三世之弟，克劳狄乌斯所立；王表作46—78年')
for en, zh, s, e, kw, xe, xz in [
        ('Rhescuporis II', '赫斯库波里斯二世', 68, 93, {}, '', ''), ('Sauromates I', '绍罗马特斯一世', 93, 123, {}, '', ''), ('Cotys II', '科提斯二世', 123, 131, {}, '', ''),
        ('Rhoemetalces', '罗伊梅塔尔克斯', 131, 153, {}, '', ''), ('Eupator', '欧帕托尔', 154, 170, {}, '', ''),
        ('Sauromates II', '绍罗马特斯二世', 172, 210, {}, 'wars with the Scythians and Siraces', '与斯基泰人及西拉克人交战'), ('Rhescuporis III', '赫斯库波里斯三世', 211, 228, {}, '', ''),
        ('Cotys III', '科提斯三世', 228, 234, {}, '', ''), ('Sauromates III', '绍罗马特斯三世', 229, 232, {}, 'co-king', '共治之王'), ('Rhescuporis IV', '赫斯库波里斯四世', 233, 234, {}, '', ''),
        ('Ininthimeus', '伊宁提梅乌斯', 234, 239, {}, 'possibly not of the dynasty', '或非本王朝'), ('Rhescuporis V', '赫斯库波里斯五世', 240, 276, {}, '', ''),
        ('Pharsanzes', '法尔桑泽斯', 253, 254, dict(cert='disputed'), 'possibly not of the dynasty', '或非本王朝'), ('Teiranes', '泰拉内斯', 276, 278, {}, '', ''),
        ('Sauromates IV', '绍罗马特斯四世', 276, 276, dict(cert='disputed'), '', ''), ('Theothorses', '提奥托尔塞斯', 279, 309, {}, 'possibly not of the dynasty', '或非本王朝'),
        ('Rhadamsades', '拉达姆萨德斯', 309, 322, {}, 'possibly not of the dynasty', '或非本王朝'), ('Rhescuporis VI', '赫斯库波里斯六世', 314, 341, {}, 'the last king of the dynasty and its coinage', '本王朝及其铸币之末王')]:
    R(BOS2, None, en, zh, s, e, BA, cert=kw.get('cert', 'probable'), lst=LB, x_en=xe, x_zh=xz)

# --- Volga Bulgaria: only the rulers attested in contemporary records with a year (Ibn Fadlan; coins of the 940s)
LV = ('enwiki "List of rulers of Volga Bulgaria"', '英文维基“伏尔加保加利亚统治者列表”')
FL(VBU, 'Almış', '阿勒米什', 922, title='title.emir', src='enwiki;' + OSP_VB, lst=LV, cert='probable', x_en='iltäbär, then emir (Jaʿfar b. ʿAbdallah); received Ibn Fadlan (922)', x_zh='伊勒特伯尔，后称埃米尔（贾法尔·本·阿卜杜拉）；接待伊本·法德兰（922年）')
FL(VBU, 'Mikaʾil ibn Jaʿfar', '米卡伊勒·本·贾法尔', 945, title='title.emir', lst=LV, x_en='known from coins of the 940s', x_zh='见于940年代之钱币')

# --- Alania (enwiki "Alania", known rulers): floruits only
LA = ('enwiki "Alania" (known rulers)', '英文维基“阿兰王国”（已知统治者）')
FL(ALA, 'David', '大卫', 965, lst=LA, x_en='exousiokrator of Alania in the Senty church inscription, with Maria', x_zh='森蒂教堂铭文所载阿兰“统治者”，与玛利亚并列')
FL(ALA, 'Urdur', '乌尔杜尔', 1029, lst=LA, x_en='invaded Kakheti and fell against Kvirike III (Georgian chronicles)', x_zh='入侵卡赫季，战死于克维里凯三世之手（格鲁吉亚编年史）')
FL(ALA, 'Durgulel', '杜尔古勒尔', 1065, lst=LA, alt_en='Durgulel the Great', alt_zh='大杜尔古勒尔', x_en='visited Bagrat IV of Georgia (1065); possibly the Gabriel of the Byzantine seals', x_zh='访格鲁吉亚之巴格拉特四世（1065年）；或即拜占庭印章之加布里埃尔')
FL(ALA, 'Rosmik', '罗斯米克', 1107, lst=LA, x_en='fought for the Byzantines against the Normans in Epirus (c. 1107–1108)', x_zh='为拜占庭于伊庇鲁斯抗诺曼人（约1107—1108年）')
FL(ALA, 'Kachir-Ukule', '卡奇尔-乌库莱', 1237, lst=LA, x_en='last known ruler of the united kingdom (Rashid al-Din)', x_zh='统一王国最后一位已知统治者（拉施德丁）')

# --- Principality of Minsk
R(MIN, None, 'Gleb Vseslavich', '格列布·弗谢斯拉维奇', 1101, 1119, PW, **EX, src='enwiki;' + LEX_VOL, lst=('enwiki "Gleb Vseslavich"', '英文维基“格列布·弗谢斯拉维奇”'),
  x_en='died a prisoner in Kiev, 13 September 1119', x_zh='1119年9月13日囚死于基辅')
assert LEG_RIDS == (USED | DROP) & LEG_RIDS and not (LEG_RIDS - USED - DROP), sorted(LEG_RIDS - USED - DROP)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s or a), min(b, e or b)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
T, F = 'true', 'false'
# Old Great Bulgaria
A(OGB, 'government_type', 'gov.confed.tribal', '', 0, 0, T, 'Tribal confederation of Onogurs, Kutrigurs and Utigurs under the Dulo khan', '杜洛氏可汗统领之乌诺古尔、库特利古尔与乌提古尔部落联盟')
A(OGB, 'capital', 'place.phanagoria', 'seat', 0, 0, T, 'Phanagoria on the Taman peninsula, the presumed seat', '塔曼半岛之法纳戈里亚，推定之驻地', cert='disputed')
A(OGB, 'religion', 'rel.tengrism', 'official', 0, 0, T, 'Tengrism of the Bulgar elite; Kubrat\'s baptism at Constantinople is disputed', '保加尔精英之腾格里教；库布拉特于君士坦丁堡受洗之说有争议', cert='disputed')
A(OGB, 'language', 'lang.bulgar', 'official', 0, 0, T, 'Bulgar (Oghur Turkic)', '保加尔语（乌古尔突厥语）', cert='disputed')
A(OGB, 'ethnic_group', 'eth.bulgar', 'ruling', 0, 0, T, 'The Onogur-Bulgars of the Dulo clan', '杜洛氏之乌诺古尔—保加尔人')
# Khazar Khaganate
A(KHZ, 'government_type', 'gov.mon.dual', '', 0, 0, T, 'Dual kingship of a sacral khagan and a bek (king) holding the day-to-day command', '神圣可汗与掌日常军政之伯克（国王）之双王制')
A(KHZ, 'capital', 'place.atil', 'seat', 720, 0, T, 'Atil on the lower Volga, the capital from the 8th century; Balanjar and Samandar earlier', '伏尔加河下游之阿的尔，8世纪起为都；此前为巴兰贾尔与萨曼达尔', cert='disputed')
A(KHZ, 'religion', 'rel.tengrism', 'official', 0, 800, T, 'Tengrism, the religion of the khaganate before the conversion', '改宗以前汗国之腾格里教', cert='disputed')
A(KHZ, 'religion', 'rel.judaism', 'official', 740, 0, F, 'Judaism of the Bulanid beks and the ruling elite from c. 740–800; the scope of the conversion is disputed', '约740—800年起布兰家伯克与统治集团之犹太教；改宗之范围有争议', cert='disputed')
A(KHZ, 'language', 'lang.khazar', 'official', 0, 0, T, 'Khazar, probably an Oghur Turkic language; no texts survive', '可萨语，或属乌古尔突厥语；无文本存世', cert='disputed')
A(KHZ, 'ethnic_group', 'eth.khazar', 'ruling', 0, 0, T, 'The Khazars, with a ruling house probably of Ashina descent', '可萨人，统治家族或出阿史那氏')
# Kievan Rus'
A(KR, 'government_type', 'gov.mon', '', 0, 0, T, 'Monarchy of the Rurikid princes, from Yaroslav with collateral succession among his sons under the senior prince of Kiev', '留里克诸王公之君主制，雅罗斯拉夫以后其诸子于基辅长公之下行兄终弟及')
A(KR, 'capital', 'place.kiev', 'seat', 0, 0, T, 'Kiev', '基辅')
A(KR, 'religion', 'rel.slavic_paganism', 'official', 0, 988, T, 'Slavic and Norse paganism; Vladimir\'s pantheon (980)', '斯拉夫与北欧多神教；弗拉基米尔之神殿（980年）')
A(KR, 'religion', 'rel.eastern_orthodoxy', 'official', 988, 0, F, 'Eastern Orthodox Christianity from the baptism of Rus\' (988), under the metropolitan of Kiev', '自罗斯受洗（988年）起之东正教，隶基辅都主教')
A(KR, 'language', 'lang.old_east_slavic', 'official', 0, 0, T, 'Old East Slavic, the language of the treaties and the Russkaya Pravda', '古东斯拉夫语，和约与《罗斯法典》之语言')
A(KR, 'language', 'lang.church_slavonic', 'liturgical', 988, 0, F, 'Church Slavonic, the liturgical and literary language', '教会斯拉夫语，礼拜与文学语言')
A(KR, 'ethnic_group', 'eth.rus', 'ruling', 0, 0, T, 'The Rus\', a Varangian elite merging with the East Slavs', '罗斯人，与东斯拉夫人融合之瓦良格精英')
# Polotsk
A(POL, 'government_type', 'gov.mon', '', 0, 0, T, 'Monarchy of the Polotsk branch of the Rurikids, with a veche that chose among its lines in the 12th century', '留里克家波洛茨克支系之君主制，12世纪市民会议于诸系间择立')
A(POL, 'capital', 'place.polotsk', 'seat', 0, 0, T, 'Polotsk on the Western Dvina', '西德维纳河畔之波洛茨克')
A(POL, 'religion', 'rel.slavic_paganism', 'official', 0, 978, T, 'Pagan cults under Rogvolod', '罗格沃洛德时之多神崇拜', cert='disputed')
A(POL, 'religion', 'rel.eastern_orthodoxy', 'official', 1001, 0, F, 'Eastern Orthodox Christianity; the bishopric of Polotsk and St Sophia', '东正教；波洛茨克主教区与圣索菲亚教堂')
A(POL, 'language', 'lang.old_east_slavic', 'official', 0, 0, T, 'Old East Slavic', '古东斯拉夫语')
A(POL, 'ethnic_group', 'eth.rus', 'ruling', 1001, 0, T, 'The Rus\' princes of the Polotsk line', '波洛茨克系之罗斯王公')
A(POL, 'ethnic_group', 'eth.norse', 'ruling', 0, 978, F, 'Rogvolod, a Varangian "from overseas"', '“自海外来”之瓦良格人罗格沃洛德', cert='disputed')
# Scythian Kingdom
A(SCY, 'government_type', 'gov.confed.tribal', '', 0, 0, T, 'Tribal confederation under the king of the Royal Scythians, with two junior kings (Herodotus)', '王族斯基泰人之王统领之部落联盟，另有二副王（希罗多德）')
A(SCY, 'capital', 'place.kamianka', 'seat', -440, 0, T, 'Kamianka on the lower Dnieper, the royal seat from the late 5th century', '第聂伯河下游之卡缅卡，前5世纪末起为王庭', cert='disputed')
A(SCY, 'religion', 'rel.scythian_religion', 'official', 0, 0, T, 'The Scythian pantheon of Tabiti, Papaios and Api (Herodotus IV.59)', '塔比提、帕派奥斯与阿皮之斯基泰诸神（希罗多德卷四第59节）')
A(SCY, 'language', 'lang.scythian', 'official', 0, 0, T, 'Scythian (Eastern Iranian); Greek on Ateas\' coins', '斯基泰语（东伊朗语）；阿忒阿斯钱币用希腊文')
A(SCY, 'ethnic_group', 'eth.scythian', 'ruling', 0, 0, T, 'The Royal Scythians', '王族斯基泰人')
# Scythia Minor
A(SMN, 'government_type', 'gov.mon.absolute', '', 0, 0, T, 'Hellenistic-style kingship of the kings of Scythia at Neapolis', '尼亚波利斯斯基泰诸王之希腊化式王权')
A(SMN, 'capital', 'place.neapolis_scythica', 'seat', 0, 0, T, 'Scythian Neapolis (Simferopol)', '斯基泰尼亚波利斯（辛菲罗波尔）')
A(SMN, 'religion', 'rel.scythian_religion', 'official', 0, 0, T, 'Scythian cults beside Greek ones', '斯基泰崇拜与希腊崇拜并存', cert='disputed')
A(SMN, 'language', 'lang.scythian', 'official', 0, 0, T, 'Scythian; Greek on the royal coins and reliefs', '斯基泰语；王室钱币与浮雕用希腊文')
A(SMN, 'ethnic_group', 'eth.scythian', 'ruling', 0, 0, T, 'The Crimean Scythians, mixed with the Tauri', '与陶里人混合之克里米亚斯基泰人')
# Bosporan Kingdom
A(BOS, 'government_type', 'gov.mon.absolute', '', 0, 0, T, 'Archons of the Greek cities and kings of the native peoples, kings (basileis) from Spartocus III', '希腊诸城之执政官兼土著诸族之王，斯巴达科斯三世起称王（巴西琉斯）')
A(BOS, 'capital', 'place.panticapaeum', 'seat', 0, 0, T, 'Panticapaeum (Kerch)', '潘提卡彭（刻赤）')
A(BOS, 'religion', 'rel.ancient_greek_polytheism', 'official', 0, 0, T, 'Greek cults (Apollo Ietros, Aphrodite Apatouros) and the dynastic cult', '希腊崇拜（医神阿波罗、阿帕图罗斯阿佛洛狄忒）与王朝崇拜')
A(BOS, 'language', 'lang.ancient_greek', 'official', 0, 0, T, 'Greek, the language of the inscriptions and coins', '希腊语，铭文与钱币之语言')
A(BOS, 'ethnic_group', 'eth.greek', 'ruling', 0, 0, T, 'Greek-speaking Spartocid dynasty, of possibly Thracian origin', '操希腊语之斯巴达科斯王朝，或出色雷斯', cert='disputed')
# Bosporan Kingdom (Roman client)
A(BOS2, 'government_type', 'gov.mon.absolute', '', 0, 0, T, 'Kings (basileis), Roman client kings with the title friend of Caesar and of the Romans', '国王（巴西琉斯），罗马附庸王，号“凯撒与罗马人之友”')
A(BOS2, 'capital', 'place.panticapaeum', 'seat', 0, 0, T, 'Panticapaeum (Kerch)', '潘提卡彭（刻赤）')
A(BOS2, 'religion', 'rel.ancient_greek_polytheism', 'official', 0, 0, T, 'Greek cults, the imperial cult and the cult of the Most High God; a bishop of the Bosporus is attested at Nicaea (325)', '希腊崇拜、皇帝崇拜与至高神崇拜；尼西亚会议（325年）有博斯普鲁斯主教')
A(BOS2, 'language', 'lang.ancient_greek', 'official', 0, 0, T, 'Greek, the language of the inscriptions and coins', '希腊语，铭文与钱币之语言')
A(BOS2, 'ethnic_group', 'eth.greek', 'ruling', 0, 0, T, 'Greek-speaking dynasty of Mithridatid descent with Thracian and Iranian names (the Tiberian-Julian kings)', '操希腊语、出米特里达梯家之王朝，有色雷斯与伊朗名（提比略-尤利乌斯诸王）', cert='disputed')
# Chersonesus
A(CHE, 'government_type', 'gov.rep.classical_democracy', '', 0, 0, T, 'Democracy under the citizens\' oath; council and assembly', '公民誓词下之民主制；议事会与公民大会')
A(CHE, 'capital', 'place.chersonesus', 'seat', 0, 0, T, 'Chersonesus (Sevastopol)', '克森尼索（塞瓦斯托波尔）')
A(CHE, 'religion', 'rel.ancient_greek_polytheism', 'official', 0, 0, T, 'The Parthenos, the city\'s goddess, and the Greek gods', '城邦女神帕耳忒诺斯与希腊诸神')
A(CHE, 'language', 'lang.ancient_greek', 'official', 0, 0, T, 'Doric Greek', '多里斯希腊语')
A(CHE, 'ethnic_group', 'eth.greek', 'ruling', 0, 0, T, 'Dorian Greeks from Heraclea Pontica', '来自本都赫拉克利亚之多里斯希腊人')
# Volga Bulgaria
A(VBU, 'government_type', 'gov.mon.absolute', '', 0, 0, T, 'Emirate: the iltäbär of the Bulgars, emir from the conversion', '埃米尔国：保加尔人之伊勒特伯尔，改宗后称埃米尔')
A(VBU, 'capital', 'place.bolghar', 'seat', 0, 0, T, 'Bolghar, the seat of the emirs (Ibn Fadlan\'s camp lay nearby)', '保加尔城，诸埃米尔之驻地（伊本·法德兰之营地在其附近）')
A(VBU, 'capital', 'place.bilar', 'seat', 1111, 0, F, 'Bilär, the chief city in the 12th–13th centuries', '比里阿耳，12—13世纪之首城', cert='disputed')
A(VBU, 'religion', 'rel.tengrism', 'official', 0, 922, T, 'Tengrism before the conversion', '改宗以前之腾格里教')
A(VBU, 'religion', 'rel.sunni_islam', 'official', 922, 0, F, 'Sunni Islam from Almış\' conversion (922), with Abbasid recognition', '自阿勒米什改宗（922年）起之逊尼派伊斯兰教，获阿拔斯承认')
A(VBU, 'language', 'lang.bulgar', 'official', 0, 0, T, 'Bulgar (Oghur Turkic); Arabic on coins and in religion', '保加尔语（乌古尔突厥语）；钱币与宗教用阿拉伯语')
A(VBU, 'ethnic_group', 'eth.bulgar', 'ruling', 0, 0, T, 'The Volga Bulgars', '伏尔加保加尔人')
# Alania
A(ALA, 'government_type', 'gov.mon', '', 0, 0, T, 'Kingship over Alan lords and communities, weakening into rival lordships from the 12th century', '统辖阿兰诸领主与社群之王权，12世纪起衰为对立诸领')
A(ALA, 'capital', 'place.maghas', 'seat', 0, 0, T, 'Maghas, site disputed', '马加斯，遗址有争议', cert='disputed')
A(ALA, 'religion', 'rel.eastern_orthodoxy', 'official', 0, 0, T, 'Orthodox Christianity of the king and elite from the early 10th century (the see of Alania; an apostasy c. 932)', '10世纪初起国王与精英之东正教（阿兰教区；约932年背教）', cert='disputed')
A(ALA, 'language', 'lang.alanic', 'official', 0, 0, T, 'Alanic; Greek in church inscriptions', '阿兰语；教堂铭文用希腊文')
A(ALA, 'ethnic_group', 'eth.alan', 'ruling', 0, 0, T, 'The Alans', '阿兰人')
# Minsk
A(MIN, 'government_type', 'gov.mon', '', 0, 0, T, 'Principality of Gleb Vseslavich of the Polotsk branch', '波洛茨克支系格列布·弗谢斯拉维奇之公国')
A(MIN, 'capital', 'place.minsk', 'seat', 0, 0, T, 'Minsk (Mensk)', '明斯克（缅斯克）')
A(MIN, 'religion', 'rel.eastern_orthodoxy', 'official', 0, 0, T, 'Eastern Orthodox Christianity', '东正教')
A(MIN, 'language', 'lang.old_east_slavic', 'official', 0, 0, T, 'Old East Slavic', '古东斯拉夫语')
A(MIN, 'ethnic_group', 'eth.rus', 'ruling', 0, 0, T, 'The Rus\' princes of the Polotsk line', '波洛茨克系之罗斯王公')

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; no census or published total survives).', '人口：估计（数量级；无户口亦无已刊总数存世）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh, psrc=W):
    return (a, ay, am, asrc, ac, p, py, 'estimate', psrc, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    if ' BCE – ' in yrs:                               # a polygon running from BCE into CE, e.g. '63 BCE – 67 CE'
        b, c = yrs.split(' BCE – ')
        zy = '前' + b + '—' + c.replace(' CE', '')
    elif 'BCE' in yrs:
        zy = '前' + yrs.replace(' BCE', '').replace('–', '—前')
    else:
        zy = yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{zy}年多边形，{a:g}千平方公里。' + azh)
def DV(a, ay, p, aen, azh):
    return M(a, ay, 'derived', CLIO, 'disputed', p, ay, 'Area: derived: ' + aen, '面积：推算：' + azh)
MEAS = {
    OGB: [G(244.8, 650, 0.5, 'Old Great Bulgaria', '633–655', 'The polygon is 301.1 thousand km² in 656–673.', '656—673年多边形为301.1千平方公里。')],
    KHZ: [G(752.0, 700, 0.8, 'Khazaria', '682–723', 'After the conquest of the Bulgars; 467.4 thousand km² in 647–655.', '征服保加尔人以后；647—655年为467.4千平方公里。'),
          G(748.7, 790, 1.5, 'Khazaria', '778–813'),
          G(749.2, 880, 1.4, 'Khazaria', '875–887'),
          G(749.7, 955, 1.1, 'Khazaria', '947–959', 'Cliopatria keeps the extent to 969 and draws 319.9 thousand km² for 970–979 (date_check).', 'Cliopatria至969年维持此范围，970—979年绘为319.9千平方公里（date_check）。')],
    KR: [G(990.1, 930, 2.0, "Kievan Rus'", '922–969'),
         G(1104.6, 975, 2.5, "Kievan Rus'", '970–979'),
         G(1170.3, 1010, 3.5, "Kievan Rus'", '990–1017', 'Kiev had perhaps 36,000–50,000 inhabitants c. 1200 (enwiki).', '约1200年基辅或有3.6万至5万居民（英文维基）。'),
         G(1199.8, 1070, 4.5, "Kievan Rus'", '1040–1235'),
         G(1199.8, 1110, 5.4, "Kievan Rus'", '1040–1235', 'The polygon is kept unchanged to 1235 (date_check: the data ends at 1132).', '该多边形至1235年未变（date_check：本数据止于1132年）。')],
    POL: [E(80, 975, 0.12, 'smaller than the Polotsk land Cliopatria draws for 1056–1084 (104 thousand km²), before the Dvina and Berezina towns were added.', '小于Cliopatria 1056—1084年所绘波洛茨克土地（104千平方公里），时德维纳河与别列津纳河诸城尚未并入。'),
          G(104.0, 1040, 0.2, 'Principality of Polotsky', '1056–1084', 'Its earliest snapshot, applied to the phase.', '其最早之快照，用于本阶段。'),
          G(104.0, 1060, 0.25, 'Principality of Polotsky', '1056–1084'),
          G(133.0, 1090, 0.3, 'Principality of Polotsky', '1085–1110'),
          DV(80.3, 1110, 0.25, 'the Polotsk land (133.0 thousand km², Cliopatria 1085–1110) less Gleb\'s Minsk (52.7, Cliopatria "Principality of Minsk" 1111–1187).', '波洛茨克土地（133.0千平方公里，Cliopatria 1085—1110年）减格列布之明斯克（52.7，Cliopatria“Principality of Minsk”1111—1187年）。'),
          DV(133.0, 1160, 0.3, 'the Polotsk land with its member branches (Minsk, Vitebsk, Drutsk), as Cliopatria drew it for 1085–1110; Cliopatria has no Polotsk snapshot for 1111–1201.', '波洛茨克土地连同其成员支系（明斯克、维捷布斯克、德鲁茨克），按Cliopatria 1085—1110年所绘；Cliopatria于1111—1201年无波洛茨克快照。'),
          DV(133.0, 1200, 0.32, 'the Polotsk land with its member branches, as for 1132–1186; the Dvina tributaries Koknese and Jersika not added.', '波洛茨克土地连同其成员支系，同1132—1186年；德维纳河诸附庸科克内塞与耶尔西卡不计入。'),
          G(34.5, 1240, 0.1, 'Principality of Polotsky', '1216–1240', 'The senior principality alone; Minsk, Vitebsk and Drutsk are drawn apart.', '仅长位公国本身；明斯克、维捷布斯克与德鲁茨克另绘。')],
    SCY: [G(644.9, -500, 0.6, 'Scythia', '550–451 BCE', 'The polygon is 1,687.8 thousand km² for 650–551 BCE, before the first attested king.', '前650—前551年多边形为1,687.8千平方公里，早于首位见于记载之王。'),
          G(732.1, -400, 0.8, 'Scythia', '404–351 BCE'),
          G(365.4, -300, 0.5, 'Scythia', '350–226 BCE')],
    SMN: [E(35, -130, 0.14, 'the Crimean steppe and foothills (about 20 thousand km²) with the lower Dnieper and Bug.', '克里米亚草原与山麓（约20千平方公里）连同第聂伯河与布格河下游。')],
    BOS: [M(1.8, -450, 'estimate', CLIO, 'disputed', 0.04, -450, 'Area: estimate: about the 1.76 thousand km² that Cliopatria draws for the cities of the strait in 404–384 BCE.', '面积：估计：约为Cliopatria前404—前384年为海峡诸城所绘之1.76千平方公里。'),
          G(1.76, -400, 0.06, 'Cimmerian Bosporus', '404–384 BCE'),
          G(6.6, -350, 0.15, 'Cimmerian Bosporus', '366–231 BCE', 'After the annexation of Theodosia and Sindica.', '兼并狄奥多西亚与辛迪卡以后。'),
          G(6.6, -280, 0.17, 'Cimmerian Bosporus', '366–231 BCE'),
          G(24.8, -150, 0.19, 'Cimmerian Bosporus', '230–92 BCE')],
    BOS2: [G(24.8, -40, 0.18, 'Cimmerian Bosporus', '63 BCE – 67 CE'),
          G(24.8, 30, 0.21, 'Cimmerian Bosporus', '63 BCE – 67 CE'),
          G(40.0, 120, 0.26, 'Cimmerian Bosporus', '78–370'),
          G(40.0, 200, 0.27, 'Cimmerian Bosporus', '78–370'),
          G(40.0, 300, 0.19, 'Cimmerian Bosporus', '78–370', 'Cliopatria runs to 372 (date_check: the data ends at 341).', 'Cliopatria至372年（date_check：本数据止于341年）。')],
    CHE: [E(3.0, -300, 0.04, 'the Heraclean peninsula and the north-western plain with Kerkinitis and Kalos Limen.', '赫拉克利亚半岛与西北平原连同克尔基尼提斯与卡洛斯利门。')],
    VBU: [G(44.2, 930, 0.3, 'Volga Bulgaria', '682–1071', 'Cliopatria\'s polygon covers the core on the Volga and the Kama.', 'Cliopatria之多边形覆盖伏尔加河与卡马河之核心地区。'),
          G(44.2, 1050, 0.42, 'Volga Bulgaria', '682–1071'),
          G(43.3, 1180, 0.5, 'Volga Bulgaria', '1072–1226')],
    ALA: [E(41, 930, 0.31, 'the north-central Caucasus from the upper Kuban to the Darial Pass; Cliopatria has no Alania layer. Masʿūdī: 30,000 horsemen.', '北高加索中部，自库班河上游至达里亚尔山口；Cliopatria无阿兰图层。马苏第：骑兵三万。'),
          E(47, 1030, 0.34, 'as for 900–965, with the Kuban foothills at the kingdom\'s height.', '同900—965年，王国鼎盛时含库班山麓。'),
          E(38, 1150, 0.25, 'as for 900–965, the lords increasingly independent.', '同900—965年，诸领主日益自立。')],
    MIN: [G(52.7, 1115, 0.1, 'Principality of Minsk', '1111–1187')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
GRADED = LEG + ADDS
for pid in GRADED:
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
    ('Darius I\'s Scythian campaign', '大流士一世之斯基泰远征', 'evt.invasion', -513, -513, [(SCY, 'party', ''), (ACH, 'party', '')],
     'Darius I crossed the Bosporus and the Danube against the Scythians; Idanthyrsus retreated before him and the Persians withdrew (Herodotus IV).', '大流士一世渡博斯普鲁斯与多瑙河征斯基泰人；伊丹图尔索斯避战后退，波斯人撤还（希罗多德卷四）。', dict(start_precision='circa', end_precision='circa')),
    ('Battle of Ateas and Philip II', '阿忒阿斯与腓力二世之战', 'evt.battle', -339, -339, [(SCY, 'party', 'phase'), (MAC, 'party', '')],
     'Philip II defeated and killed the Scythian king Ateas in Dobruja (339 BCE); the Scythians lost their lands south of the Danube.', '腓力二世于多布罗加击败并杀斯基泰王阿忒阿斯（前339年）；斯基泰人失多瑙河以南之地。', dict(source='enwiki;' + BRIT_SCY)),
    ('Bosporan civil war', '博斯普鲁斯内战', 'evt.civil_war', -310, -309, [(BOS, 'party', 'phase'), (SCY, 'party', '')],
     'Paerisades I\'s sons fought for the throne; Satyros II, with the Scythian king Agaros, fell at the Thates river, and Eumelos prevailed over Prytanis (Diodorus XX).', '派里萨德斯一世诸子争位；萨提罗斯二世与斯基泰王阿伽罗斯联兵，战死于塔特斯河，欧墨洛斯胜普律塔尼斯（狄奥多罗斯卷二十）。', {}),
    ('Diophantus\' campaigns in Crimea', '狄奥芬托斯之克里米亚诸役', 'evt.war', -110, -107, [(SMN, 'party', 'end'), (PON, 'party', ''), (BOS, 'affected', 'end')],
     'Mithridates VI\'s general Diophantus defeated Palakus and the Rhoxolani, took Neapolis and the Scythian forts, and put down Saumakos\' rising at Panticapaeum (IOSPE I² 352).', '米特里达梯六世之将狄奥芬托斯击败帕拉科斯与罗克索拉尼人，取尼亚波利斯与斯基泰诸要塞，并平定潘提卡彭之绍马科斯起事（IOSPE I² 352）。', dict(start_precision='circa', end_precision='circa', source='enwiki;' + EOU_BOS)),
    ('Bosporan War (45–49)', '博斯普鲁斯战争（45—49年）', 'evt.war', 45, 49, [(BOS2, 'party', ''), (ROME, 'party', '')],
     'Claudius deposed Mithridates III and installed his brother Cotys I; Roman troops under Didius Gallus and the Aorsi defeated Mithridates and the Siraces (siege of Uspe).', '克劳狄乌斯废米特里达梯三世，立其弟科提斯一世；狄迪乌斯·加卢斯所率罗马军与奥尔西人击败米特里达梯与西拉克人（乌斯佩之围）。', {}),
    ('Gothic and Boran sea raids', '哥特人与波兰人之海上劫掠', 'evt.invasion', 255, 257, [(BOS2, 'affected', 'phase'), (ROME, 'affected', '')],
     'The Boranoi and Goths used Bosporan ships to raid Pityus, Trapezus and the coasts of the Black Sea (Zosimus).', '波兰人与哥特人借博斯普鲁斯船只劫掠皮提乌斯、特拉佩祖斯与黑海沿岸（佐西莫斯）。', {}),
    ('Kubrat\'s revolt against the Avars', '库布拉特反阿瓦尔人', 'evt.revolt', 635, 635, [(OGB, 'party', ''), (AVAR, 'party', '')],
     'Kubrat threw off Avar rule and made a treaty with Heraclius (Nikephoros).', '库布拉特摆脱阿瓦尔统治并与希拉克略立约（尼基弗鲁斯）。', dict(start_precision='circa', end_precision='circa')),
    ('Khazar conquest of Old Great Bulgaria', '可萨征服大保加利亚', 'evt.invasion', 668, 668, [(OGB, 'party', 'end'), (KHZ, 'party', '')],
     'The Khazars subjugated Batbayan; Kubrat\'s other sons led their followers west and north.', '可萨人征服巴特巴扬；库布拉特其余诸子率部西迁北徙。', dict(start_precision='circa', end_precision='circa')),
    ('Arab–Khazar wars', '阿拉伯—可萨战争', 'evt.war', 642, 799, [(KHZ, 'party', 'phase'), (UMA, 'party', ''), (ABB, 'party', '')],
     'Wars across the Caucasus from the first Arab raid (642) and Balanjar (652) to Marwan\'s campaign to the Volga (737) and the Khazar raid of 799.', '自阿拉伯首次袭击（642年）与巴兰贾尔之战（652年），至马尔万远征伏尔加河（737年）与799年可萨之袭，越高加索诸战。', {}),
    ('Sviatoslav\'s campaign against the Khazars', '斯维亚托斯拉夫征可萨', 'evt.war', 965, 969, [(KR, 'party', ''), (KHZ, 'party', 'end')],
     'Sviatoslav took Sarkel (c. 965), probably sacked Samandar, and destroyed Atil (968 or 969), ending the Khazar Khaganate.', '斯维亚托斯拉夫取萨克尔（约965年），或劫萨曼达尔，并毁阿的尔（968或969年），可萨汗国遂亡。', dict(source='enwiki;' + NWE_SVI)),
    ('Drevlian uprising (945)', '德列夫利安人起事（945年）', 'evt.revolt', 945, 946, [(KR, 'party', 'phase')],
     'The Drevlians killed Igor while he gathered tribute a second time (945); Olga took revenge, burnt Iskorosten (946) and reorganised the tribute.', '德列夫利安人于伊戈尔再次索贡时杀之（945年）；奥尔加复仇，焚伊斯科罗斯坚（946年），并整顿贡赋。', {}),
    ('Rus\'–Byzantine Treaty of 911', '911年罗斯—拜占庭和约', 'evt.treaty', 911, 911, [(KR, 'party', ''), (BYZ, 'party', '')],
     'Oleg\'s envoys concluded a treaty of peace and trade with Leo VI (2 September 911), its text preserved in the Primary Chronicle.', '奥列格之使节与利奥六世缔结和平通商条约（911年9月2日），其文本存于《往年纪事》。', {}),
    ('Christianization of Kievan Rus\'', '基辅罗斯基督教化', 'evt.conversion', 988, 988, [(KR, 'party', '')],
     'Vladimir I was baptised and ordered the people of Kiev baptised in the Dnieper (988), marrying the Byzantine princess Anna.', '弗拉基米尔一世受洗，并令基辅民众于第聂伯河受洗（988年），娶拜占庭公主安娜。', {}),
    ('Battle of Listven', '利斯特文之战', 'evt.battle', 1024, 1024, [(KR, 'party', '')],
     'Mstislav of Tmutarakan defeated Yaroslav near Chernigov; the brothers divided Rus\' along the Dnieper (1026) until Mstislav\'s death (1036).', '特穆塔拉坎之姆斯季斯拉夫于切尔尼戈夫附近击败雅罗斯拉夫；兄弟二人以第聂伯河分罗斯（1026年），至姆斯季斯拉夫卒（1036年）。', dict(source='enwiki;' + EOU_TMU)),
    ('Battle on the Nemiga River', '涅米加河之战', 'evt.battle', 1067, 1067, [(KR, 'party', ''), (POL, 'party', '')],
     'The Yaroslavichi burnt Minsk and defeated Vseslav of Polotsk on the Nemiga (3 March 1067); he was seized at the peace talks in June.', '雅罗斯拉维奇诸王公焚明斯克，于涅米加河击败波洛茨克之弗谢斯拉夫（1067年3月3日）；6月和谈时其被执。', dict(start_month='3', start_day='3')),
    ('Council of Liubech', '柳别奇会议', 'evt.congress', 1097, 1097, [(KR, 'party', '')],
     'The princes of Rus\' agreed at Liubech that each should hold his father\'s patrimony and join against the Cumans.', '罗斯诸王公于柳别奇议定各守其父之世袭领地，并联合抗库曼人。', {}),
    ('Gleb of Minsk\'s wars with Kiev', '明斯克之格列布对基辅之战', 'evt.war', 1104, 1119, [(MIN, 'party', 'end'), (KR, 'party', '')],
     'Kiev besieged Minsk (1104, 1116); Gleb burnt Slutsk and attacked Smolensk, and Mstislav took Minsk and carried Gleb to Kiev (1119).', '基辅围明斯克（1104、1116年）；格列布焚斯卢茨克并攻斯摩棱斯克，姆斯季斯拉夫取明斯克并携格列布至基辅（1119年）。', dict(source='enwiki;' + LEX_VOL)),
    ('Exile of the Polotsk princes', '波洛茨克诸王公被流放', 'evt.invasion', 1127, 1129, [(POL, 'party', 'end'), (KR, 'party', '')],
     'Mstislav I campaigned against Polotsk (1127) and in 1129 seized the sons of Vseslav and sent them to Byzantium, giving Polotsk to his son Iziaslav.', '姆斯季斯拉夫一世征波洛茨克（1127年），1129年执弗谢斯拉夫诸子送往拜占庭，以波洛茨克授其子伊贾斯拉夫。', dict(source='enwiki;ruwiki')),
    ('Smolensk conquest of Polotsk', '斯摩棱斯克取波洛茨克', 'evt.invasion', 1222, 1222, [(POL, 'party', 'end'), (SMO, 'party', '')],
     'The princes of Smolensk took Polotsk and installed Sviatoslav Mstislavich (1222–1232).', '斯摩棱斯克诸王公取波洛茨克，立斯维亚托斯拉夫·姆斯季斯拉维奇（1222—1232年）。', dict(source='ruwiki;enwiki')),
    ('Ibn Fadlan\'s embassy to the Volga Bulgars', '伊本·法德兰出使伏尔加保加尔人', 'evt.conversion', 921, 922, [(VBU, 'party', ''), (ABB, 'party', '')],
     'The caliph al-Muqtadir\'s embassy reached Almış (12 May 922); he adopted Islam and the name Jaʿfar, seeking help against the Khazars.', '哈里发穆格台迪尔之使团抵阿勒米什处（922年5月12日）；阿勒米什改宗伊斯兰教，取名贾法尔，以求援抗可萨。', dict(source='enwiki;' + OSP_VB)),
    ('Battle of Samara Bend', '萨马拉河曲之战', 'evt.battle', 1223, 1223, [(VBU, 'party', ''), (MONG, 'party', '')],
     'The Volga Bulgars ambushed the Mongol army of Jebe and Subutai returning from the Kalka.', '伏尔加保加尔人伏击自卡尔卡河返回之哲别与速不台蒙古军。', {})]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
d.link_event('E00576', VBU, 'party', 'end', source=W)
d.link_event('E00576', ALA, 'party', 'end', source=W)
d.link_event('E02928', BOS2, 'party', 'start', source=W)
d.link_event('E03030', KR, 'party', '', source=W)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
REC = [dict(name_en='Greek poleis of the north Black Sea coast', name_zh='黑海北岸希腊诸城邦', start=-550, end=300, outcome='filter', related_polity_id=BOS, source='enwiki',
            reason_en='Tested (S217 C003): Tyras, Nikonion, Kerkinitis, Theodosia, Phanagoria, Gorgippia, Tanais and the other poleis held no other poleis as dependants nor territory beyond their hinterland (v1.33: F3 only); Theodosia, Phanagoria and Gorgippia were absorbed by the Bosporan Kingdom, Kerkinitis and Kalos Limen by Chersonesus (S218)',
            reason_zh='经检验（S217 C003）：提拉斯、尼科尼昂、克尔基尼提斯、狄奥多西亚、法纳戈里亚、戈尔吉皮亚、塔纳伊斯等城邦既无属邦亦无其腹地以外之领土（v1.33：仅F3）；狄奥多西亚、法纳戈里亚与戈尔吉皮亚并入博斯普鲁斯王国，克尔基尼提斯与卡洛斯利门归克森尼索（S218）'),
       dict(name_en='Olbia Pontica', name_zh='奥尔比亚', start=-550, end=250, outcome='filter', related_polity_id=SCY, source='enwiki',
            reason_en='Tested (S217 C002): the Milesian polis on the Bug estuary had a large chora but no dependent poleis, and was under the protection of the Scythian kings (Scyles), later of Skilurus, the Getae and Rome; F3 not met (S218)',
            reason_zh='经检验（S217 C002）：布格河口之米利都城邦有广大领地而无属邦，先后受斯基泰诸王（斯库勒斯）、斯基卢罗斯、盖塔人与罗马之保护；不合F3（S218）'),
       dict(name_en='Sindica (Sindian kingdom)', name_zh='辛迪卡王国', start=-410, end=-380, outcome='i5_v3', related_polity_id=BOS, source='enwiki',
            reason_en='Tested (S217 C004): the kings Hecataeus (a dedication calls him king of the Sindi) and his son Octamasades are known only as dependants of the Bosporan rulers: Satyros I restored Hecataeus and married him to his daughter, and Leukon I defeated Octamasades and annexed Sindica (c. 380); no own external action (S218)',
            reason_zh='经检验（S217 C004）：国王赫卡泰俄斯（献辞称其为辛迪人之王）及其子奥克塔马萨德斯仅以博斯普鲁斯统治者之附庸见知：萨提罗斯一世复立赫卡泰俄斯并以女妻之，琉孔一世击败奥克塔马萨德斯并兼并辛迪卡（约前380年）；无自主之对外行动（S218）'),
       dict(name_en='Gothic realm of Ermanaric (Greuthungi)', name_zh='厄尔曼纳里克之哥特王国（格鲁森尼人）', start=375, end=376, outcome='i4', related_polity_id='', source='enwiki',
            reason_en='Tested (S217 C010): Ammianus, a contemporary, names Ermanaric and his successor Vithimiris, but only for the Hunnic attack of 375–376; Jordanes\' empire is a 6th-century compilation; one dated episode (the S128 case note asks for two dated years) (S218)',
            reason_zh='经检验（S217 C010）：同时代之阿米亚努斯载厄尔曼纳里克及其继承者维提米里斯，然仅见于375—376年匈人之攻；约达尼斯所述之帝国为6世纪之汇编；仅一纪年事件（S128案例注要求两个纪年年份）（S218）'),
       dict(name_en='Kutrigurs and Utigurs', name_zh='库特利古尔与乌提古尔诸部', start=530, end=576, outcome='non_polity', related_polity_id='', source='enwiki',
            reason_en='Tested (S217 C012): Byzantine writers name several Kutrigur chiefs at once (Sinnion, Chinialon, Zabergan) and Utigur leaders (Sandilch, Anagai) without a recorded succession or common government; the Utigurs fell under the Western Turks (576) (S218)',
            reason_zh='经检验（S217 C012）：拜占庭作者同时记若干库特利古尔首领（辛尼翁、奇尼亚隆、扎贝尔甘）与乌提古尔首领（桑迪尔赫、阿纳盖），无可考之继承或共同政府；乌提古尔人后归西突厥（576年）（S218）'),
       dict(name_en='Saragurs, Onoghurs and Sabirs', name_zh='萨拉古尔、乌诺古尔与萨比尔诸部', start=463, end=558, outcome='i4', related_polity_id='', source='enwiki',
            reason_en='Tested (S217 C012): the Saragur and Onoghur embassy of 463 and the Sabir queen Boa (527–528, widow of Balach) are single dated records (S218)',
            reason_zh='经检验（S217 C012）：463年萨拉古尔与乌诺古尔之使节及萨比尔女王博阿（527—528年，巴拉赫之遗孀）均为单一纪年记载（S218）'),
       dict(name_en='Rus\' Khaganate', name_zh='罗斯汗国', start=838, end=871, outcome='i4', related_polity_id='', source='enwiki',
            reason_en='Tested (S217 C016, the S128 case note): the Annales Bertiniani (839) and Louis II\'s letter (871) name a chaganus of the Rhos in two dated years, but the references give no agreed region (Ladoga and Novgorod, the upper Volga or the middle Dnieper) (S218)',
            reason_zh='经检验（S217 C016，S128案例注）：《圣伯丁年代记》（839年）与路易二世书信（871年）于两个纪年年份载“罗斯可汗”，然各参考书于其地域无共识（拉多加与诺夫哥罗德、伏尔加河上游或第聂伯河中游）（S218）'),
       dict(name_en='Tmutarakan (Mstislav\'s realm and the Chernigov appanage)', name_zh='特穆塔拉坎（姆斯季斯拉夫之领地与切尔尼戈夫分封领）', start=988, end=1094, outcome='i5_v1', related_polity_id=KR, source='enwiki;' + EOU_TMU,
            reason_en='Tested (S217 C023, R1 a; D8 a): Vladimir I gave Tmutarakan to his son Mstislav (988), who won the left bank at Listven (1024) and held it to 1036 as a share of the Rurikid patrimony within Kievan Rus\' (S54 D2), which returned to Yaroslav on his death; later princes (Gleb, Rostislav, Roman, Oleg) were installed and expelled by the seniors, Oleg with Byzantine help (1083–1094) (S218)',
            reason_zh='经检验（S217 C023，R1 a；D8 a）：弗拉基米尔一世以特穆塔拉坎授其子姆斯季斯拉夫（988年），姆斯季斯拉夫于利斯特文之战得左岸（1024年）并据之至1036年，为基辅罗斯内留里克家世袭之一分（S54 D2），其卒后归雅罗斯拉夫；其后诸王公（格列布、罗斯季斯拉夫、罗曼、奥列格）由诸长辈所立所逐，奥列格借拜占庭之助（1083—1094年）（S218）'),
       dict(name_en='Principalities of the Polotsk land before c. 1200 (Vitebsk, Drutsk, Izyaslavl; Minsk after 1146)', name_zh='约1200年前波洛茨克土地诸公国（维捷布斯克、德鲁茨克、伊贾斯拉夫尔；1146年后之明斯克）', start=1101, end=1200,
            outcome='i5_v1', related_polity_id=POL, source='enwiki;ruwiki',
            reason_en='Tested (S217 C032, R1 a; D6 a): branches of the Polotsk house whose princes took the senior seat of Polotsk in turn at the call of its veche (1132, 1151, 1159, 1162, 1167, 1186) and whose seats were reassigned within the land; Smolensk installed its princes in Vitebsk (1165–1167) and Drutsk; Gleb of Minsk (1101–1119) is a polity of its own (S218)',
            reason_zh='经检验（S217 C032，R1 a；D6 a）：波洛茨克王室诸支，其王公应市民会议之召轮流居波洛茨克长位（1132、1151、1159、1162、1167、1186年），其封地于土地内调换；斯摩棱斯克立其王公于维捷布斯克（1165—1167年）与德鲁茨克；明斯克之格列布（1101—1119年）另为一政体（S218）'),
       dict(name_en='Principality of Gorodno', name_zh='戈罗德诺公国', start=1116, end=1200, outcome='i5_v3', related_polity_id=KR, source='enwiki;ruwiki',
            reason_en='Tested (S217 C032, R1 a): the line of Vsevolod Davydovich, Vladimir Monomakh\'s son-in-law, held Gorodno as members of the Kievan and Volhynian system and fought in their princes\' wars, with no war or treaty of its own recorded (S218)',
            reason_zh='经检验（S217 C032，R1 a）：弗拉基米尔·莫诺马赫之婿弗谢沃洛德·达维多维奇一系以基辅与沃伦体系成员身份据戈罗德诺，参与其诸王公之战，无自身战事或条约可考（S218）'),
       dict(name_en='Junior principalities of the Polotsk land after c. 1200', name_zh='约1200年后波洛茨克土地诸小公国', start=1200, end=1407, outcome='filter', related_polity_id=POL, source='enwiki;ruwiki',
            reason_en='S217 C039 (R1 a: F1 from c. 1200): Minsk, Vitebsk, Drutsk, Izyaslavl, Logozhsk and the Latgalian tributaries Gertsike and Koknese had neither the grand-princely title nor the F3 hegemony; under Polotsk, the Order and Lithuania (S218)',
            reason_zh='S217 C039（R1 a：约1200年起适用F1）：明斯克、维捷布斯克、德鲁茨克、伊贾斯拉夫尔、洛戈伊斯克及拉特加尔附庸格尔西凯与科克内塞既无大公称号亦不合F3霸权；先后受波洛茨克、骑士团与立陶宛支配（S218）'),
       dict(name_en='Crimean Scythians after Palakus (Tauro-Scythians)', name_zh='帕拉科斯以后之克里米亚斯基泰人（陶里-斯基泰人）', start=-63, end=250, outcome='i4', related_polity_id=SMN, source='enwiki;' + IOSPE,
            reason_en='The Crimean Scythians regained strength after Mithridates\' death, besieged Chersonesus and were beaten by Plautius Silvanus; the Goths destroyed Neapolis in the 3rd century; no king after Palakus is named (S218)',
            reason_zh='米特里达梯死后克里米亚斯基泰人复振，围攻克森尼索，为普劳提乌斯·西尔瓦努斯所败；3世纪哥特人毁尼亚波利斯；帕拉科斯以后无具名之王（S218）'),
       dict(name_en='Bosporus after Rhescuporis VI', name_zh='赫斯库波里斯六世以后之博斯普鲁斯', start=342, end=527, outcome='i4', related_polity_id=BOS2, source='enwiki',
            reason_en='After the coinage ends (c. 341) the Bosporus passed under Sarmatians, Alans, Goths and Huns; only Douptounos (c. 483) and the Hunnic Gordas and Mugel (527) are named, singly, before Justinian I took it (S218)',
            reason_zh='铸币终止（约341年）后博斯普鲁斯先后归萨尔马提亚人、阿兰人、哥特人与匈人；查士丁尼一世取之以前仅零星见杜普图诺斯（约483年）与匈人戈尔达斯及穆格尔（527年）（S218）')]
for r in REC:
    d.add_exclusion(region_id=EE, start_precision='circa', end_precision='circa', **r)

# ------------------------------------------------------------------ 8. administrations (W10): none — the Bosporus in 109–63 BCE and 63–68 CE, Polotsk in 1069–1071,
#     1129–1132 and 1222–1232, and Minsk after 1119 lie in polities of the data (Pontus, Rome, Kievan Rus', Smolensk); the Late Scythian and Chersonesite lands passed to Pontus.

# ------------------------------------------------------------------ 9. relations
REL = [(OGB, AVAR, 'split_from', 635, '', 'Kubrat threw off Avar rule.', '库布拉特摆脱阿瓦尔统治。', 'probable'),
       (OGB, KHZ, 'merged_into', 668, '', 'Subjugated by the Khazars.', '为可萨人所征服。', 'probable'),
       (KHZ, WTK, 'split_from', 650, '', 'Emerged from the break-up of the Western Turkic Khaganate.', '自西突厥汗国之瓦解中兴起。', 'probable'),
       (VBU, KHZ, 'vassal_of', 900, 965, 'Tributary to the Khazars until the fall of Khazaria.', '向可萨纳贡至可萨覆亡。', 'probable'),
       (VBU, MONG, 'merged_into', 1236, '', 'Conquered by the Mongols.', '为蒙古所征服。', 'certain'),
       (ALA, MONG, 'merged_into', 1240, '', 'Conquered by the Mongols at the fall of Maghas.', '马加斯陷落，为蒙古所征服。', 'probable'),
       (SMN, PON, 'merged_into', -108, '', 'Annexed by Mithridates VI after Diophantus\' campaigns.', '狄奥芬托斯诸役后为米特里达梯六世所并。', 'probable'),
       (BOS, PON, 'merged_into', -109, '', 'Ceded by Paerisades V and annexed by Mithridates VI.', '派里萨德斯五世让出，为米特里达梯六世所并。', 'probable'),
       (BOS2, PON, 'split_from', -63, '', 'Pharnaces II\'s kingdom after his father\'s fall, confirmed by Pompey.', '其父败亡后法尔纳克二世之王国，经庞培确认。', 'probable'),
       (BOS2, ROMR, 'vassal_of', -63, -27, 'Client kings of Rome from Pompey\'s settlement.', '自庞培之安排起为罗马附庸王。', 'probable'),
       (BOS2, ROME, 'vassal_of', -27, 341, 'Client kings of the Roman emperors.', '罗马皇帝之附庸王。', 'probable'),
       (MIN, POL, 'split_from', 1101, '', 'Gleb Vseslavich\'s share in the division of the Polotsk land.', '格列布·弗谢斯拉维奇于波洛茨克土地分割中所得之份。', 'probable'),
       (MIN, KR, 'merged_into', 1119, '', 'Taken by Mstislav for Kiev.', '姆斯季斯拉夫为基辅所取。', 'probable'),
       (POL, LITH, 'vassal_of', 1240, 1307, 'Ally and vassal of the Grand Duchy of Lithuania before the annexation.', '被吞并前为立陶宛大公国之盟邦与附庸。', 'disputed')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-18); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(OGB, 'Old Great Bulgaria', 'same', 'Q191484', 'Snapshots 633–681 (244.8–301.1 thousand km²); the data has c. 632–668 (date_check: Cliopatria continues to 681)', '快照633—681年（244.8至301.1千平方公里）；本数据为约632—668年（date_check：Cliopatria延至681年）')
CW(KHZ, 'Khazaria', 'same', 'Q173282', 'Snapshots 630–979 (319.9–803.0 thousand km²); the data has c. 650–969 (date_check: Cliopatria starts 20 years earlier and runs to 979)', '快照630—979年（319.9至803.0千平方公里）；本数据为约650—969年（date_check：Cliopatria早20年起，延至979年）')
CW(KR, "Kievan Rus'", 'same', 'Q1108445', 'Snapshots 882–1240 (560.0–1,199.8 thousand km²); the data ends in 1132 (date_check: +108, S54 D2)', '快照882—1240年（560.0至1,199.8千平方公里）；本数据止于1132年（date_check：+108，S54 D2）')
CW(KR, "Rus'", 'part', 'Q1108445', 'One snapshot 880–881 (485.8 thousand km²) before Oleg\'s capture of Kiev: the traditional (nominal) start', '奥列格取基辅以前之单一快照880—881年（485.8千平方公里）：传统（名义）起始')
CW(POL, 'Principality of Polotsky', 'same', 'Q200797', 'Snapshots 1056–1110 and 1202–1249 (34.4–133.0 thousand km²); the data has c. 972–1307 with gaps (date_check: Cliopatria starts in 1056 and has no snapshot for 1111–1201)', '快照1056—1110年与1202—1249年（34.4至133.0千平方公里）；本数据为约972—1307年并有中断（date_check：Cliopatria始于1056年，1111—1201年无快照）')
CW(SCY, 'Scythia', 'same', 'Q131802', 'Snapshots 650–224 BCE (365.4–1,687.8 thousand km²); the data has c. 513–250 BCE (date_check: Cliopatria starts with the pre-dynastic 7th century)', '快照前650—前224年（365.4至1,687.8千平方公里）；本数据为约前513—前250年（date_check：Cliopatria始于王统以前之前7世纪）')
CW(BOS, 'Cimmerian Bosporus', 'part', 'Q321371', 'The Spartocid years (snapshots 404–92 BCE, 1.8–24.8 thousand km²) of Cliopatria\'s single layer to 372 CE; the data has c. 480–109 BCE (D1 b; date_check: Cliopatria keeps drawing to 92 BCE)', 'Cliopatria至372年单一图层中斯巴达科斯之年代（快照前404—前92年，1.8至24.8千平方公里）；本数据为约前480—前109年（D1 b；date_check：Cliopatria绘至前92年）')
CW(BOS2, 'Cimmerian Bosporus', 'part', 'Q321371', 'The years from 63 BCE (snapshots 63 BCE – 372 CE, 24.8–40.2 thousand km²) of Cliopatria\'s single layer; the data has 63 BCE – 341 CE with gaps 15–8 BCE and 63–68 CE (D1 b)', 'Cliopatria单一图层中前63年以后之年代（快照前63—372年，24.8至40.2千平方公里）；本数据为前63—341年，并有前15—前8年与63—68年之中断（D1 b）')
CW(VBU, 'Volga Bulgaria', 'same', 'Q185488', 'Snapshots 674–1235 (4.2–44.2 thousand km²); the data has c. 900–1236 (date_check: Cliopatria starts with Kotrag\'s legendary migration)', '快照674—1235年（4.2至44.2千平方公里）；本数据为约900—1236年（date_check：Cliopatria始于科特拉格之传说迁徙）')
CW(MIN, 'Principality of Minsk', 'part', 'Q2662372', 'Gleb\'s years (1101–1119) of Cliopatria\'s "Principality of Minsk" (1111–1313; 51.7–98.9 thousand km²)', 'Cliopatria“Principality of Minsk”（1111—1313年；51.7至98.9千平方公里）中格列布之年代（1101—1119年）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #19 Athens
#     (small and rich), #20 Roman Empire; steppe confederations default to C (G5) with B where a record shows more; for the region the Seleucids, Pontus and Cappadocia (S192–S193).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
SC = le('C', 'no record of public provision.', '无公共供给之记载。')
NOM_E = g('C', 'Pastoral wealth, tribute and trade with Byzantium.', '畜牧财富、贡赋与对拜占庭之贸易。')
RT = {}
RT[OGB] = [CC(NOM_E, g('B', 'Threw off Avar rule and united the Bulgar tribes.', '摆脱阿瓦尔统治，统一保加尔诸部。'), le('C', 'the Pereshchepina treasure.', '佩列谢皮纳宝藏。'), TC,
              le('D', 'a loose union that broke apart at Kubrat\'s death.', '松散之联盟，库布拉特死后瓦解。'), SC)]
RT[KHZ] = [CC(g('C', 'Tribute and steppe trade.', '贡赋与草原贸易。'), g('A', 'Held the Arabs at the Caucasus for a century.', '于高加索抵御阿拉伯人一个世纪。'), le('C', 'no Khazar texts survive.', '无可萨文献存世。'), TC,
              g('C', 'Khagan with tuduns over subject peoples.', '可汗经吐屯统治诸属民。'), SC),
           CC(g('B', 'Customs on the Volga trade with the caliphate.', '征收与哈里发国之伏尔加贸易关税。'), g('B', 'Dominant power of the Pontic steppe.', '黑海草原之霸主。'), g('B', 'Conversion of the elite to Judaism; religious tolerance.', '精英改宗犹太教；宗教宽容。'), TC,
              g('B', 'Dual kingship; judges for each faith at Atil.', '双王制；阿的尔设各宗教之法官。'), SC),
           CC(g('B', 'Atil a great market of the Volga route.', '阿的尔为伏尔加商路之大市场。'), g('C', 'Lost the Magyars and Volga Bulgars; brick fort at Sarkel.', '失马扎尔人与伏尔加保加尔人；萨克尔砖堡。'), le('C', 'Khazar runic inscriptions.', '可萨鲁尼文铭文。'), TC,
              g('B', 'Bek, khagan and paid guard corps.', '伯克、可汗与雇佣卫队。'), SC),
           CC(g('C', 'Trade declining as the Rus\' and Samanids rose.', '罗斯与萨曼兴起，贸易衰退。'), g('D', 'Destroyed by Sviatoslav.', '为斯维亚托斯拉夫所灭。'), le('C', 'Joseph\'s letter to Hasdai.', '约瑟致哈斯戴之书信。'), TC,
              g('C', 'Tributaries lost one by one.', '诸附庸相继失去。'), SC)]
RT[KR] = [CC(g('C', 'Tribute in furs and slaves; trade with Constantinople.', '毛皮与奴隶之贡赋；与君士坦丁堡贸易。'), g('B', 'Raids on Constantinople won trade treaties.', '袭击君士坦丁堡换得通商条约。'), le('C', 'pagan, with a few treaty texts.', '多神教时期，仅存若干和约文本。'), TC,
             g('C', 'Princes collecting tribute on the poliudie.', '王公巡行索贡。'), SC),
          CC(g('C', 'Tribute and the Byzantine trade.', '贡赋与拜占庭贸易。'), g('A', 'Destroyed Khazaria; campaigns to the Danube.', '摧毁可萨；远征至多瑙河。'), g('C', 'Olga\'s baptism; little writing.', '奥尔加受洗；文字甚少。'), TC,
             g('C', 'Olga\'s tribute reforms (pogosty).', '奥尔加之贡赋改革（征贡点）。'), SC),
          CC(g('B', 'Silver from trade; growing towns.', '贸易白银；城镇兴起。'), g('B', 'Defeated the Pechenegs (1036).', '击败佩切涅格人（1036年）。'), g('A', 'Christianisation, St Sophia, the first law code.', '基督教化、圣索菲亚教堂、第一部法典。'), TC,
             g('B', 'The Russkaya Pravda; bishoprics.', '《罗斯法典》；诸主教区。'), g('C', 'Church charity and monasteries.', '教会慈善与修道院。')),
          CC(g('B', 'Towns and crafts prospered.', '城镇与手工业繁荣。'), g('C', 'Defeated by the Cumans (1068).', '败于库曼人（1068年）。'), g('B', 'The Kiev Caves Monastery; chronicle writing.', '基辅洞窟修道院；编年史之撰写。'), TC,
             g('C', 'Triumvirate and disputes among brothers.', '三头共治与兄弟之争。'), g('C', 'Monastic charity.', '修道院之慈善。')),
          CC(g('B', 'Kiev among Europe\'s largest cities.', '基辅为欧洲最大城市之一。'), g('B', 'Joint campaigns broke the Cumans (1103–1111).', '联合远征击溃库曼人（1103—1111年）。'), g('A', 'The Primary Chronicle; Monomakh\'s Instruction.', '《往年纪事》；莫诺马赫之《训诫》。'), TC,
             g('B', 'Liubech and Monomakh\'s statute.', '柳别奇会议与莫诺马赫法规。'), g('C', 'Monomakh limited usury.', '莫诺马赫限制高利贷。'))]
RT[POL] = [CC(le('C', 'Dvina trade.', '德维纳河贸易。'), le('C', 'courted by both rivals.', '为相争双方所拉拢。'), le('C', 'no record.', '无记载。'), TC, le('C', 'one prince.', '仅一王公。'), SC),
           CC(g('C', 'Dvina trade to the Baltic.', '经德维纳河通波罗的海之贸易。'), g('C', 'Sacked Novgorod (1021).', '劫掠诺夫哥罗德（1021年）。'), le('C', 'early churches.', '早期教堂。'), TC,
              g('C', 'A hereditary line outside Kiev\'s succession.', '基辅继承之外之世袭系。'), SC),
           CC(g('C', 'Dvina trade.', '德维纳河贸易。'), g('C', 'Raided Novgorod; lost on the Nemiga.', '劫掠诺夫哥罗德；败于涅米加河。'), g('B', 'St Sophia of Polotsk.', '波洛茨克圣索菲亚教堂。'), TC,
              g('C', 'Vseslav\'s strong rule.', '弗谢斯拉夫之强势统治。'), SC),
           CC(g('C', 'Dvina trade.', '德维纳河贸易。'), g('C', 'Held off the Yaroslavichi.', '抵御雅罗斯拉维奇诸王公。'), le('C', 'no new record.', '无新记载。'), TC, g('C', 'Personal rule of Vseslav.', '弗谢斯拉夫之个人统治。'), SC),
           CC(g('C', 'Dvina trade.', '德维纳河贸易。'), g('D', 'Divided and defeated by Kiev.', '分裂并为基辅所败。'), le('C', 'no record.', '无记载。'), TC, g('D', 'Six branches; the senior seat disputed.', '六支分立；长位有争。'), SC),
           CC(g('C', 'Dvina trade with Gotland.', '与哥得兰之德维纳河贸易。'), g('C', 'Wars among the branches.', '诸支互战。'), g('B', 'Euphrosyne of Polotsk; the Boris stones.', '波洛茨克的叶夫罗西尼娅；鲍里斯石刻。'), TC,
              g('C', 'The veche chose among the lines.', '市民会议于诸系间择立。'), g('C', 'Euphrosyne\'s convents.', '叶夫罗西尼娅之修道院。')),
           CC(g('C', 'Trade with Riga and Gotland.', '与里加及哥得兰之贸易。'), g('D', 'Lost the lower Dvina to the Sword Brothers.', '德维纳河下游失于宝剑骑士团。'), le('C', 'no record.', '无记载。'), TC, g('C', 'Prince and veche.', '王公与市民会议。'), SC),
           CC(g('C', 'Trade treaties with Riga.', '与里加之通商条约。'), g('D', 'Dependent on Lithuanian arms.', '依赖立陶宛之武力。'), le('C', 'no record.', '无记载。'), TC, g('C', 'Lithuanian princes and the veche.', '立陶宛王公与市民会议。'), SC)]
RT[SCY] = [CC(NOM_E, g('B', 'Defeated Darius\' strategy by retreat.', '以退避挫败大流士之谋。'), g('B', 'The animal style and royal kurgans.', '动物风格艺术与王陵。'), TC,
              g('C', 'High king with two junior kings.', '一大王与二副王。'), SC),
           CC(g('B', 'Grain and slaves for the Greek cities; Kamianka.', '向希腊城市供应谷物与奴隶；卡缅卡。'), g('B', 'Ateas conquered to the Danube.', '阿忒阿斯拓地至多瑙河。'), g('A', 'Solokha and Chertomlyk gold.', '索洛哈与切尔托姆雷克之金器。'), TC,
              g('C', 'Ateas centralised the kingship.', '阿忒阿斯集中王权。'), SC),
           CC(NOM_E, g('D', 'Broken by Macedonians and Sarmatians.', '为马其顿人与萨尔马提亚人所破。'), le('C', 'few royal burials.', '王陵甚少。'), TC,
              le('C', 'kings named singly.', '诸王仅零星具名。'), SC)]
RT[SMN] = [CC(g('C', 'Farming and the Olbian mint.', '农耕与奥尔比亚铸币。'), g('C', 'Took western Crimea; lost to Diophantus.', '取西克里米亚；败于狄奥芬托斯。'), g('C', 'Neapolis reliefs and mausoleum.', '尼亚波利斯之浮雕与陵墓。'), TC,
              g('C', 'Hellenistic-style kingship.', '希腊化式王权。'), SC)]
GK = g('C', 'Hereditary rule over Greek cities and native peoples.', '世袭统治希腊城市与土著诸族。')
RT[BOS] = [CC(g('C', 'Grain export begins.', '谷物出口初兴。'), le('C', 'a league against the Scythians.', '抗斯基泰人之联盟。'), le('C', 'no record.', '无记载。'), TC, le('C', 'a ruling house.', '一统治家族。'), SC),
           CC(g('B', 'Grain trade with Athens.', '与雅典之谷物贸易。'), g('C', 'Took Nymphaeum; war for Theodosia.', '取宁法昂；争狄奥多西亚之战。'), g('C', 'Greek temples and coinage.', '希腊神庙与钱币。'), TC, GK, SC),
           CC(g('A', 'Athens\' chief grain supplier; tax privileges.', '雅典主要谷物供应者；免税特权。'), g('B', 'Subdued the Sindi and Maeotians.', '征服辛迪人与迈俄提斯人。'), g('B', 'Honoured in Athens; rich kurgans.', '受雅典表彰；富丽之古墓。'), TC, GK, SC),
           CC(g('B', 'Grain trade continues.', '谷物贸易延续。'), g('B', 'Eumelos cleared the Pontic pirates.', '欧墨洛斯清剿本都海盗。'), g('C', 'Greek arts in the regional style.', '地区风格之希腊艺术。'), TC, GK, SC),
           CC(g('C', 'Grain trade declined.', '谷物贸易衰退。'), g('D', 'Paid Scythian tribute; ceded the kingdom.', '向斯基泰人纳贡；让出王国。'), g('C', 'Ordinary for the Hellenistic Pontus.', '希腊化本都之一般水平。'), TC,
              g('C', 'Regency and a ceded throne.', '摄政与让出之王位。'), SC)]
RT[BOS2] = [CC(g('C', 'Recovering trade.', '贸易复苏。'), g('C', 'Pharnaces lost at Zela.', '法尔纳克败于泽拉。'), g('C', 'Ordinary for the Pontic Greeks.', '本都希腊人之一般水平。'), TC,
              g('D', 'Usurpations and Roman nominees.', '篡位与罗马所立之人。'), SC),
           CC(g('C', 'Grain and fish trade under Rome.', '罗马治下之谷物与鱼类贸易。'), g('C', 'Roman client wars against the Siraces.', '附庸罗马对西拉克人之战。'), g('C', 'Greek inscriptions and royal coinage.', '希腊文铭文与王室钱币。'), TC,
              g('C', 'Client kingship confirmed by Rome.', '经罗马确认之附庸王权。'), SC),
           CC(g('B', 'Prosperous trade; gold staters.', '贸易繁荣；金斯塔特币。'), g('C', 'Held the steppe with Roman help.', '借罗马之助抵御草原。'), g('C', 'Greek associations (thiasoi) and inscriptions.', '希腊社团与铭文。'), TC, GK, SC),
           CC(g('C', 'Trade with coinage debasing.', '贸易延续，钱币渐劣。'), g('C', 'Wars with the Scythians and Siraces.', '与斯基泰人及西拉克人交战。'), g('C', 'Greek inscriptions.', '希腊文铭文。'), TC, GK, SC),
           CC(g('D', 'Debased coinage; trade disrupted.', '钱币劣化；贸易中断。'), g('D', 'Fleet seized by Gothic raiders.', '舰队为哥特劫掠者所夺。'), le('C', 'late inscriptions; early Christianity.', '晚期铭文；早期基督教。'), TC,
              g('D', 'Kings possibly outside the dynasty.', '诸王或出王朝之外。'), SC)]
RT[CHE] = [CC(g('B', 'Wine and grain from the allotted chora.', '分地领地出产之葡萄酒与谷物。'), g('C', 'Walled city holding the north-west plain.', '据西北平原之设防城市。'), g('B', 'The democratic oath; theatre and coinage.', '民主誓词；剧场与钱币。'),
              g('C', 'Greek land survey of the Heraclean peninsula.', '赫拉克利亚半岛之希腊式土地测量。'), g('B', 'A stable democracy under oath.', '誓词约束下之稳定民主。'), SC)]
RT[VBU] = [CC(g('B', 'Furs and the Volga trade with the caliphate.', '毛皮与通哈里发国之伏尔加贸易。'), le('C', 'tributary to the Khazars.', '向可萨纳贡。'), g('C', 'Islam adopted; mosques.', '接受伊斯兰教；清真寺。'), TC,
              g('C', 'Emir over Bulgar tribes.', '埃米尔统辖保加尔诸部。'), SC),
           CC(g('B', 'Bolghar a hub of the fur and silver trade.', '保加尔城为毛皮与白银贸易枢纽。'), g('C', 'Held off Rus\' raids.', '抵御罗斯之劫掠。'), g('C', 'Islamic learning in the regional style.', '地区风格之伊斯兰学术。'), TC,
              le('C', 'emirs known from coins.', '诸埃米尔见于钱币。'), SC),
           CC(g('B', 'Bilär a large walled trading city.', '比里阿耳为大型设防商城。'), g('B', 'Defeated the Mongols at the Samara Bend.', '于萨马拉河曲击败蒙古。'), g('C', 'Islamic culture of the Volga.', '伏尔加之伊斯兰文化。'), TC,
              le('C', 'emirs\' names uncertain.', '诸埃米尔之名不确。'), SC)]
RT[ALA] = [CC(g('C', 'Control of the Darial route.', '控制达里亚尔商路。'), g('C', 'Defeated by the Khazars (920s).', '败于可萨（920年代）。'), g('C', 'Christianisation; a see of Alania.', '基督教化；阿兰教区。'), TC,
              le('C', 'king over Alan lords.', '国王统辖阿兰诸领主。'), SC),
           CC(g('C', 'Trade through the Darial Pass.', '经达里亚尔山口之贸易。'), g('B', 'Masʿūdī\'s 30,000 horsemen; raids into Arran.', '马苏第所载之三万骑兵；袭入阿兰。'), g('B', 'Zelenchuk and Senty churches.', '泽连丘克与森蒂诸教堂。'), TC,
              le('C', 'a royal house in the Georgian records.', '格鲁吉亚记载中之王室。'), SC),
           CC(g('C', 'Mountain trade routes.', '山地商路。'), g('D', 'Mercenaries abroad; fell to the Mongols.', '佣兵于外；亡于蒙古。'), le('C', 'Christianity waning.', '基督教衰微。'), TC,
              g('D', 'Rival lords "as many as villages".', '诸领主“多如村庄”。'), SC)]
RT[MIN] = [CC(g('C', 'Farming and river trade.', '农耕与河运贸易。'), g('C', 'Raided Semigallia; defeated by Kiev.', '劫掠塞米加利亚；败于基辅。'), le('C', 'no record.', '无记载。'), TC, g('C', 'One prince\'s rule.', '一王公之统治。'), SC)]
RSRC = {OGB: W, KHZ: W + ';' + NWE_SVI, KR: W, POL: WR + ';' + EOU_POL, SCY: W + ';' + BRIT_SCY, SMN: W + ';' + IOSPE, BOS: W + ';' + EOU_BOS, BOS2: W + ';' + EOU_BOS, CHE: W + ';' + WHC_CHE,
        VBU: W + ';' + OSP_VB, ALA: W + ';' + IR_ALAN, MIN: W + ';' + LEX_VOL}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
