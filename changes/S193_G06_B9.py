"""S193 — S3-G06-B9: Anatolian kingdoms and the Parthian world (Bithynia, Pergamon, Pontus, Parthia, the Hasmoneans, Hatra; adds Osroene,
Adiabene, Characene, Elymais, Persis, Palmyra, and the tests of Ituraea and Emesa), c. 376 BCE – 273 CE.
APPLIED 2026-11-17 with D1–D8 all a (Xuhui: "All approved"). Report notes/sessions/2026-11-17-S193-G06-B9.md. Template: changes/S192_G06_B8.py.
West Asia Rules R1–R8 (standards v1.51). Batch size: about 50 phases (as B8, Xuhui's choice there), over the W1 guide of about 45.

Switches (recommendation first; see the report):
  D1 Bithynia's start: 'a' c. 376 BCE (Bas, the first ruler with a dated reign; the Bithynian princes held their land against the Persian satraps and
     Alexander's general Calas; Zipoetes I's royal title of 297 is a phase, v1.19) | 'b' 297 BCE (the royal title and the Bithynian era; legacy).
  D2 Pontus' start: 'a' 302 BCE (Mithridates I holds Cimiata on his own after his father's death; the royal title of 281 is a phase, v1.19) |
     'b' 281 BCE (the royal title; legacy).
  D3 Pergamon's end: 'a' 129 BCE (Aristonicus, who claimed to be a son of Eumenes II, held part of the kingdom as Eumenes III until his capture;
     losing the capital while holding territory is not an end, §3.3a) | 'b' 133 BCE (Attalus III's bequest; Aristonicus' rising recorded non_polity).
  D4 The Hasmoneans 40–37 BCE: 'a' a second span (Antigonus II, son of Aristobulus II, king and high priest with Parthian backing: foreign backing
     of a prince of the house is investiture; gap 63–40, Roman rule through Hyrcanus II) | 'b' the end stays at 63 (Antigonus recorded).
  D5 Elymais under the Arsacid line (from c. 75 CE): 'a' a phase (no source records a conquest; Orodes II took the Kamnaskirid name) |
     'b' a new polity (an external house replacing the Kamnaskirids, R2).
  D6 Ituraea and Emesa under Pompey's settlement (tests S184 C108, C112): 'a' added for the years before Antony removed their rulers (Ituraea
     c. 85–36 BCE, Emesa c. 64–31 BCE: Pompey's confirmation is investiture) | 'b' recorded i5_v1 (Roman client princes from 64/63).
  D7 Palmyra's start: 'a' 260 CE (Odaenathus' own army, revenue and wars against Persia; his Roman titles are nominal suzerainty, I1) |
     'b' 270 CE (Zenobia's break with Rome; Odaenathus recorded i1).
  D8 Persis' start: 'a' c. 150 BCE (Wiesehöfer: the frataraka were Seleucid governors until Vahbarz or Wadfradad won independence as Seleucid power
     waned) | 'b' c. 205 BCE (the earlier reading: independence between Antiochus III's visit, 205, and Noumenios' war, by 189).

Run from the repo root:  python changes/S193_G06_B9.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8')
SW = {k: os.environ.get(f'S193_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7, A8 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S193')
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
BIT, PER, PON, PAR, HAS, HAT = 'P01401', 'P00111', 'P00112', 'P00116', 'P00133', 'P00131'
SEL, MAC, ROMR, ROME, ARM, SAS, ATR, NAB, CAP = 'P00106', 'P00078', 'P00089', 'P00142', 'P00137', 'P00158', 'P00104', 'P00126', 'P00103'
LEG = [BIT, PER, PON, PAR, HAS, HAT]
TAG = ('S3-G06-B9 (S193): ', 'S3-G06-B9（S193）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')

LARS, IRFR, IREL, IRAD, ECIZ, IRAB, LATT, JEH, LHAS, ATB, DGRN, LMP, RHM, IRHA, LPAL, BRZE, BROD, LVAB, HNCH, HERM, LBDE, IRCH = (
    'livius_arsacids', 'iranica_frataraka', 'iranica_elymais', 'iranica_adiabene', 'encyclopedia_com_izates_ii', 'iranica_abgar',
    'livius_attalids', 'jewish_encyclopedia_hasmoneans', 'livius_hasmonaeans', 'attalus_bithynia', 'dgrb_nicomedes_i', 'livius_mithridates_i_pontus',
    'rhm_kings_of_pontus', 'iranica_hatra', 'livius_palmyra_4', 'britannica_zenobia', 'britannica_odaenathus', 'livius_vaballathus',
    'head_hn_chalcis', 'herman_iturean_coins', 'lexham_emesa', 'iranica_characene')

# ------------------------------------------------------------------ sources (independent sources read 2026-11-17, all through search extracts)
for args in [
        (LARS, 'Livius.org, "Arsacids" (king list after Assar 2011; read through a search extract)', 'https://livius.org/articles/misc/parthian-empire/arsacids', DATE,
         'Read through a search extract: Arsaces I 247–211, Arsaces II 211–185, Phriapatius 185–170, Arsaces IV 170–168, Phraates I 168–165, Mithradates I 165–132, Phraates II 132–127, Bagasis 127–126, Artabanus I 126–122 … Vologases V 191–208, Vologases VI 208–226?, Artabanus IV 214–224; the end of this loosely organized empire came in 224 CE, when the last Arsacid king was defeated by one of his vassals.'),
        (IRFR, 'J. Wiesehöfer, "Frataraka", Encyclopaedia Iranica X/2 (2000) (read through a search extract)', 'https://www.iranicaonline.org/articles/frataraka/', DATE,
         'Read through a search extract: on their coins the fratarakā stressed their ties to the Achaemenid kings but did not claim power outside Persis; they did not wear the upright tiara or call themselves great kings; Baydād wears the royal tiara on his first series and then the loose tiara of satraps.'),
        (IREL, 'J. F. Hansman, "Elymais", Encyclopaedia Iranica VIII/4 (1998) (read through search extracts)', 'https://www.iranicaonline.org/articles/elymais', DATE,
         'Read through search extracts: Le Rider suggests that in about 147 B.C.E., a period of weakened Seleucid control, the Elymaean king Kamnaskires I took possession of Susiana and replaced Alexander Balas at Susa; Arsacid forces then occupied Seleucia on the Hedyphon and Socrates (Strabo 16.1.18); the Elymaean leader Pittit was defeated by the generals of Hyspaosines.'),
        (IRAD, 'D. Sellwood, "Adiabene", and J. F. Hansman, "Arbela", Encyclopaedia Iranica I/5, II/3 (read through search extracts)', 'https://www.iranicaonline.org/articles/adiabene', DATE,
         'Read through search extracts: the earliest king of this reconstituted territory of whom we have record is a certain Izates; he was succeeded in about A.D. 30 by Monobazus I; Izates II offered Artabanus II refuge in Arbela (37); in 62 Vologases assisted Monobazus II in repelling an invasion of Adiabene by Nero\'s appointee Tigranes (Dio 62.20).'),
        (ECIZ, 'Encyclopaedia Judaica (encyclopedia.com), "Izates II" and "Adiabene" (read through search extracts)', 'https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/izates-ii', DATE,
         'Read through search extracts: Izates II, king of Adiabene (c. 35–60 C.E.), educated at the court of Abinergaos of Mesene; restored the deposed Parthian king Artabanus and was granted Nisibis; on his death he bequeathed the throne to his brother Monobaz II.'),
        (IRAB, 'J. B. Segal, "Abgar", Encyclopaedia Iranica I/2 (1982), i. General and ii. Historical survey (read through search extracts)', 'https://iranicaonline.org/articles/abgar-dynasty-of-edessa-2nd-century-bc-to-3rd-century-ad', DATE,
         'Read through search extracts: king list Maʿnu III Saflul 23–4; Abgar V 4 B.C.–A.D. 7; Maʿnu IV 7–13; Abgar V again 13–50; Maʿnu V 50–57; Maʿnu VI 57–71; Abgar VI 71–91; interregnum 91–109; Abgar VII 109–16; interregnum 116–18; Yalur and Parthamaspat 118–22; Parthamaspat alone 122–23; Maʿnu VII 123–39; Maʿnu VIII 139–63; Waʾel 163–65; Maʿnu VIII again 165–77; Abgar VIII 177–212; Abgar IX 212–14; Maʿnu IX 214–40; Abgar X Frahad 240–42. The first king to appear in historical records was Abgar I, an ally of Tigranes in 69 B.C.; Maʿnu VIII was replaced by Waʾel, who struck coins with the portrait of the Parthian king.'),
        (LATT, 'Livius.org, "Attalids" (read through a search extract)', 'https://livius.org/dynasty/attalids', DATE,
         'Read through a search extract: the Hellenistic dynasty that ruled Pergamon between 283 and 129 BCE: Philetaerus 283–263, Eumenes I 263–241, Attalus I Soter 241–197, Eumenes II Soter 197–159, Attalus II Philadelphus 159–138, Attalus III Philometor 138–133, Eumenes III Aristonicus 133–129.'),
        (JEH, 'Jewish Encyclopedia (1906), "Hasmoneans" (read through search extracts)', 'https://www.jewishencyclopedia.com/articles/7319-hasmoneans', DATE,
         'Read through search extracts: after the capture of Hyrcanus by the Parthians, Antigonus, a son of Aristobulus, became king (40–37); his Hebrew name was Mattathias, and he bore the double title of king and high priest; after Herod\'s victory over Antigonus and his execution in Antioch by order of Antony, the rule of the Hasmonean dynasty was ended.'),
        (LHAS, 'Livius.org, "Hasmonaeans" (read through a search extract)', 'https://www.livius.org/dynasty/hasmonaeans/', DATE,
         'Read through a search extract: Jewish dynasty, ruled Judaea between 152 and 37 BCE, first as high priests, later as kings: Judas 167–161, Jonathan 161–143, Simon 143–134, John Hyrcanus I 134–104, Aristobulus I 104–103, Alexander Jannaeus 103–76, Salome Alexandra 76–67, Aristobulus II 67–63, Hyrcanus II 63–40, Antigonus 40–37; Pompey took Jerusalem in 63.'),
        (ATB, 'attalus.org, "Bithynia in ancient sources" (chronological index; read through a search extract)', 'https://www.attalus.org/names/b/bithynia.html', DATE,
         'Read through a search extract: 297 the start of the local eras of Bithynia and Bosporus; 279 death of Zipoetes of Bithynia, succeeded by his son Nicomedes; 90 Nicomedes restored to the throne of Bithynia and Ariobarzanes to that of Cappadocia; 88 the Romans abandon Bithynia after M\'. Aquillius is defeated; 74 Nicomedes of Bithynia dies, leaving his kingdom to the Romans.'),
        (DGRN, 'W. Smith (ed.), Dictionary of Greek and Roman Biography and Mythology, "Nicomedes I" and "Bas" (Perseus; read through search extracts)', 'https://cts.perseids.org/read/pdlrefwk/viaf88890045/003/perseus-eng1/N.nicomedes_i_1', DATE,
         'Read through search extracts: Nicomedes I, king of Bithynia, eldest son of Zipoetes, succeeded him in 278 (Memnon 20); he turned his Gaulish auxiliaries against his brother Zipoetes, whom he defeated and put to death, reuniting Bithynia; Bas defeated Calas, a general of Alexander, and maintained the independence of Bithynia (Memnon 12).'),
        (LMP, 'Livius.org, "Mithridates I of Pontus" (read through a search extract)', 'https://livius.org/articles/person/mithridates-i-of-pontus', DATE,
         'Read through a search extract: Mithridates I Ktistes, first king of Pontus (r. 281–266 BCE); the beginning of his career is mentioned by Diodorus of Sicily.'),
        (RHM, 'B. C. McGing, "The Kings of Pontus: Some Problems of Identity and Date", Rheinisches Museum 129 (1986) (journals.ub.uni-koeln.de; read through a search extract)', 'https://journals.ub.uni-koeln.de/index.php/rhm/article/download/10398/10616/21723', DATE,
         'Read through a search extract: Mithridates (302–266), at some stage proclaiming himself king Mithridates I Ctistes, founder of the kingdom of Pontus and of the line of Pontic kings (Diodorus 20.111.4; Plutarch, Demetrius 4).'),
        (IRHA, 'Encyclopaedia Iranica, "Hatra" (read through search extracts)', 'https://iranicaonline.org/articles/hatra', DATE,
         'Read through search extracts: Hatra was an independent small kingdom ruled by local dynasts or (later) kings subordinate to the Parthian king of kings; it seems to have been the seat of a local dynasty since the 1st century C.E.; Septimius besieged it twice (193 and 197) without achieving anything; Ardašīr I besieged it in vain in the 220s; Latin dedications of 235 show Roman troops there.'),
        (LPAL, 'Livius.org, "Palmyra (4)" (read through search extracts)', 'https://www.livius.org/articles/place/palmyra/palmyra-4/', DATE,
         'Read through search extracts: Gallienus accepted Odaenathus as dux Romanorum and corrector totius Orientis; he is also called rex regum; the titles are less important than the fact that Gallienus allowed his ally to command Roman troops; as successor his son Vaballathus was recognized, with Zenobia as regent; in 272 Aurelian captured Palmyra.'),
        (BRZE, 'Encyclopaedia Britannica, "Zenobia" (read through a search extract)', 'https://www.britannica.com/biography/Zenobia', DATE,
         'Read through a search extract: queen of Palmyra from 267 or 268 to 272; she conquered several of Rome\'s eastern provinces before she was subjugated by Aurelian; unlike Odaenathus, she was not content to remain a Roman client; the Palmyrenes revolted again in 273 and the Romans recaptured and destroyed the city.'),
        (BROD, 'Encyclopaedia Britannica, "Septimius Odaenathus" (read through a search extract)', 'https://www.britannica.com/biography/Septimius-Odaenathus', DATE,
         'Read through a search extract: when Valerian was captured by Shāpūr I (260), Odaenathus remained loyal to the Romans; after defeating the usurper Quietus at Emesa, Gallienus gave him the title corrector totius Orientis; he styled himself king of Palmyra and eventually king of kings; from 262 he drove the Persians from Mesopotamia and Osroene.'),
        (LVAB, 'Livius.org, "Vaballathus" (read through a search extract)', 'https://www.livius.org/articles/person/vaballathus/', DATE,
         'Read through a search extract: 267 assassination of Odaenathus, Vaballathus recognized as his successor (rex regum, corrector totius Orientis, dux Romanorum), Zenobia regent; 269 Palmyra breaks with Rome; spring 272 Vaballathus uses full imperial titles; summer 272 defeated and captured by Aurelian.'),
        (HNCH, 'B. V. Head, Historia Numorum (1887), "Chalcis sub Libano" (Heidelberg digital edition; read through a search extract)', 'https://digi.ub.uni-heidelberg.de/diglit/head1887/0739/text_ocr', DATE,
         'Read through a search extract: Chalcis, Heliopolis, the plain of Marsyas and Ituraea constituted a tetrarchy governed from the time of Pompey to Claudius by tetrarchs descended from Mennaeus; Ptolemy son of Mennaeus, c. 85–40 B.C., coins as tetrarch and high priest; Lysanias I, his son, succeeded him and was put to death by Cleopatra, 36 B.C.'),
        (HERM, 'D. Herman, "The Coins of the Itureans", Israel Numismatic Research (read through a search extract)', 'https://www.lockwoodonlinejournals.com/index.php/inr/article/view/2553', DATE,
         'Read through a search extract: the Itureans formed a tetrarchy in Lebanon in the first century BCE and minted coins during the reigns of Ptolemy son of Mennaios (85–40 BCE), Lysanias (40–36 BCE) and Zenodorus (30–20 BCE).'),
        (LBDE, 'Lexham Bible Dictionary, "Emesa" (biblia.com, after R. D. Sullivan, "The Dynasty of Emesa"; read through a search extract)', 'https://biblia.com/books/lbd/article/EMESA%25245FPLACE.EMESA%25245FAND%25245FROME', DATE,
         'Read through a search extract: Sampsigeramus I assumed the throne around 69 BC and seems to have ruled, to varying degrees with his son Iamblichus I, into the mid-40s BC (Strabo 16.2.10); Iamblichus I supported Caesar in 47 but later joined Caecilius Bassus.'),
        (IRCH, 'J. Hansman, "Characene and Charax", Encyclopaedia Iranica V/4 (1991) (read through a search extract)', 'https://www.iranicaonline.org/?p=7558', DATE,
         'Read through a search extract: following the annexation of the Nabatean kingdom by Rome in 106 C.E. the Palmyrenes enjoyed a practical monopoly of the Gulf trade; the centre of commerce within the kingdom of Mesene appears gradually to have moved south.')]:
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

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.nicomedia', 'Nicomedia', '尼科米底亚', 'İzmit, Kocaeli', '科贾埃利省伊兹密特', 'TUR', '40.763', '29.918', 'Q209349', 'Capital founded by Nicomedes I of Bithynia (c. 264 BCE)', '比提尼亚尼科美德一世所建之都（约前264年）'),
        ('place.sinope', 'Sinope', '锡诺普', 'Sinop', '锡诺普', 'TUR', '42.027', '35.151', 'Q599416', 'The Pontic capital from Pharnaces I (183 BCE)', '法尔纳克一世以来之本都都城（前183年）'),
        ('place.nisa_parthia', 'Nisa (Mithradatkert)', '尼萨（米特拉达特克尔特）', 'Bagyr, near Ashgabat', '阿什哈巴德附近之巴吉尔', 'TKM', '37.967', '58.195', 'Q854672', 'Early Arsacid royal seat with the royal tombs', '早期阿萨息斯王室驻地与王陵'),
        ('place.hecatompylos', 'Hecatompylos', '赫卡通皮洛斯', 'Shahr-e Qumis, Semnan', '塞姆南省库米斯古城', 'IRN', '35.951', '54.113', 'Q1518300', 'The first Parthian capital', '帕提亚最初之都城'),
        ('place.arbela', 'Arbela', '阿尔贝拉', 'Erbil', '埃尔比勒', 'IRQ', '36.191', '44.009', 'Q132754', 'Capital of Adiabene', '阿迪亚贝内之都'),
        ('place.charax_spasinou', 'Charax Spasinou', '斯帕西努查拉克斯', 'Jabal Khayabir, near Qurna, Basra', '巴士拉省古尔奈附近之哈亚比尔丘', 'IRQ', '30.895', '47.578', 'Q1063054', 'Capital of Characene, rebuilt by Hyspaosines', '查拉塞内之都，许斯帕奥西内斯重建'),
        ('place.istakhr', 'Istakhr', '伊斯塔赫尔', 'Istakhr, near Marvdasht, Fars', '法尔斯省马尔乌达什特附近之伊斯塔赫尔', 'IRN', '29.981', '52.909', 'Q862251', 'Seat of the kings of Persis', '波西斯诸王之驻地'),
        ('place.palmyra', 'Palmyra', '帕尔米拉', 'Tadmur, Homs Governorate', '霍姆斯省泰德穆尔', 'SYR', '34.551', '38.268', 'Q5747', 'The caravan city of the Syrian desert, seat of Odaenathus and Zenobia', '叙利亚沙漠之商队城市，奥登纳图斯与芝诺比娅之驻地'),
        ('place.chalcis_libanum', 'Chalcis', '哈尔基斯', 'Anjar, Beqaa', '贝卡省安杰尔', 'LBN', '33.726', '35.93', 'Q60977', 'Chalcis sub Libano, seat of the Ituraean tetrarchs (Anjar is the usual identification)', '黎巴嫩山下之哈尔基斯，伊图利亚四分领主之驻地（通常比定为安杰尔）'),
        ('place.emesa', 'Emesa', '埃美萨', 'Homs', '霍姆斯', 'SYR', '34.731', '36.709', 'Q131301', 'Seat of the Emesene priest-kings from Iamblichus I', '扬布利科斯一世以来埃美萨祭司王之驻地')]:
    if pid_ in ('place.chalcis_libanum', 'place.emesa') and not A6:
        continue  # used only by the D6 a adds
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.amaseia', '40.65', '35.833', 'Q170532'), ('place.ctesiphon', '33.094', '44.581', 'Q192541'), ('place.edessa', '37.15', '38.782', 'Q1190403'),
                            ('place.hatra', '35.588', '42.718', 'Q466614'), ('place.pergamon', '39.133', '27.184', 'Q18986')):
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S193)')
d.add_term('languages', id='lang.old_syriac', en='Old Syriac', zh='古叙利亚语', parent='lang.aramaic', level='language', iso639_3='', source=W,
           note_en='The Aramaic of Edessa in the inscriptions of the Abgarid kingdom (from 6 CE), later Classical Syriac (ISO syc covers the classical language)',
           note_zh='阿布加尔王国铭文所用之埃德萨阿拉姆语（自6年起），后为古典叙利亚语（ISO syc指古典语言）')
d.add_term('languages', id='lang.palmyrene_aramaic', en='Palmyrene Aramaic', zh='帕尔米拉阿拉姆语', parent='lang.aramaic', level='language', iso639_3='', source=W,
           note_en='The Aramaic of the Palmyrene inscriptions (1st century BCE – 3rd century CE)', note_zh='帕尔米拉铭文之阿拉姆语（前1世纪—3世纪）')
d.add_term('titles', id='title.marya', en='Lord (mārē)', zh='主（马雷）', gender='m', source=W,
           note_en='Aramaic mry\', "lord", the title of the early rulers of Hatra before they took the royal title (mlk) c. 176 CE', note_zh='阿拉姆语mry\'（“主”），哈特拉早期统治者约176年称王（mlk）以前之称号')
if A6:
    d.add_term('titles', id='title.tetrarch', en='Tetrarch', zh='四分领主', gender='m', source=W,
               note_en='A Hellenistic and Roman title of a ruler of a principality (the Ituraean tetrarchs of Chalcis)', note_zh='希腊化与罗马时期一公国统治者之称号（哈尔基斯之伊图利亚四分领主）')

# ------------------------------------------------------------------ 1. adds (S184 C101, C105, C106, C107, C115, C117; tests C108, C112 under D6)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
PV = ('A Parthian vassal kingdom: it kept its own house, army, revenue and wars (I5 V1–V3); the Arsacid king\'s confirmation is investiture. ',
      '帕提亚之附庸王国：保有本家王位继承、军队、财政与战事（I5 V1—V3）；阿萨息斯王之确认属授封。')

# --- Osroene (C106)
OS1_EN = ('S184 C106. The kingdom of Edessa (Urhay) and Osroene, ruled by the Abgarid house, of Nabataean Arab origin, between Rome, Armenia and Parthia. Starts c. 132 BCE with Aryu, '
          'the first king in the Edessene king list, as Seleucid power east of the Euphrates collapsed. Abgar I was Tigranes\' ally (69); Abgar II guided Crassus to Carrhae (53). '
          'Abgar V Ukkama (4 BCE – 50 CE, with a break 7–13) is the king of the Abgar legend. Iranica\'s list has an interregnum in 91–109 with no ruler known; no foreign rule is recorded '
          'in those years, so they are not a gap. Ends the first span in 116, when Trajan\'s general Lusius Quietus sacked Edessa after Abgar VII\'s defection. '
          + PV[0] + T_A[0] + 'Abgar I in the Roman accounts of 69 BCE (Segal) and the Edessene king list kept in the Chronicle of Zuqnin.')
OS1_ZH = ('S184 C106。埃德萨（乌尔海）与奥斯若恩王国，由纳巴泰阿拉伯出身之阿布加尔家统治，介于罗马、亚美尼亚与帕提亚之间。以约前132年埃德萨王表之首王阿里尤为始，时塞琉古于幼发拉底河以东之势力崩溃。'
          '阿布加尔一世为提格兰之盟友（前69年）；阿布加尔二世为克拉苏引路至卡莱（前53年）。阿布加尔五世“乌卡马”（前4—50年，7—13年间中断）即阿布加尔传说之王。'
          '伊朗百科全书之王表于91—109年有空位，无知名统治者；其间未见外族统治，故不作中断。116年阿布加尔七世背盟后，图拉真之将卢西乌斯·奎埃图斯屠掠埃德萨，第一存续区间终止。'
          + PV[1] + T_A[1] + '公元前69年罗马记载中之阿布加尔一世（西格尔）及祖克宁编年史所存之埃德萨王表。')
OS2_EN = ('After a gap (116–123 CE: Trajan\'s sack of Edessa; Yalur and the Parthian prince Parthamaspates were set up by Rome, an outsider installed by the overlord, V1), Ma\'nu VII, '
          'son of Ezad and brother of Abgar VII, returned as king (123): the same house and kingship after seven years (§3.3). Ends the span in 163, when the Parthians replaced Ma\'nu VIII '
          'with Wa\'el son of Sahru, who struck coins with Vologases IV\'s portrait (Segal).')
OS2_ZH = ('经中断（116—123年：图拉真屠掠埃德萨；罗马扶立亚卢尔与帕提亚王子帕尔塔马斯帕特斯，为宗主所立之外人，V1）后，埃扎德之子、阿布加尔七世之弟马努七世复为王（123年）：'
          '同一王室与王权于七年后恢复（§3.3）。163年帕提亚以萨赫鲁之子瓦埃勒取代马努八世，瓦埃勒铸币用沃洛加西斯四世之像（西格尔），此存续区间终止。')
OS3_EN = ('After a gap (163–165 CE: Wa\'el, installed by the Parthians from outside the house, V1), the Romans of Lucius Verus restored Ma\'nu VIII (165), the same king (§3.3). '
          'Abgar VIII the Great (177–212) ruled as Rome\'s ally; tradition makes him the first Christian king. Ends in 214, when Caracalla deposed Abgar IX Severus and made Edessa a '
          'colonia. Nominal end: 242 (Ma\'nu IX and Abgar X, kings in name only; recorded i5_v1).')
OS3_ZH = ('经中断（163—165年：帕提亚所立之王室外人瓦埃勒，V1）后，卢西乌斯·维鲁斯之罗马军复立马努八世（165年），同一君主（§3.3）。阿布加尔八世大王（177—212年）为罗马之盟友，'
          '传说为首位基督徒国王。214年卡拉卡拉废阿布加尔九世“塞维鲁”，以埃德萨为殖民市而终。名义终止：242年（马努九世与阿布加尔十世仅具王名；记为i5_v1）。')
OSR = add('osr', {'evidence_tier': 'A', 'present_day_codes': 'TUR;SYR', 'name_en': 'Osroene', 'name_zh': '奥斯若恩', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Osroene', 'wikidata': 'Q237234', 'founder_en': 'Aryu', 'founder_zh': '阿里尤'},
          [SP(-132, 116, 'enwiki;' + IRAB, OS1_EN, OS1_ZH, ep='exact'), SP(123, 163, 'enwiki;' + IRAB, OS2_EN, OS2_ZH, tag=False, sp='exact', ep='exact'),
           SP(165, 214, 'enwiki;' + IRAB, OS3_EN, OS3_ZH, tag=False, sp='exact', ep='exact')],
          [P(-132, -52, 'Early Abgarid kings', '早期阿布加尔诸王',
             'From Aryu (c. 132 BCE): the kings of Edessa between the Seleucid collapse, Tigranes II and Parthia, Abgar I and Abgar II, until Ma\'nu II\'s accession after the interregnum of 53–52 BCE.',
             '自阿里尤（约前132年）起：塞琉古崩溃、提格兰二世与帕提亚之间之埃德萨诸王，阿布加尔一世与二世，至前53—前52年空位后马努二世即位止。'),
           P(-52, 50, 'Ma\'nu II to Abgar V', '马努二世至阿布加尔五世',
             'From Ma\'nu II\'s accession (52 BCE): Parthian alliance, the short reigns of the 20s BCE and Abgar V Ukkama, until Abgar V\'s death (50 CE).',
             '自马努二世即位（前52年）起：与帕提亚结盟，前1世纪20年代诸短命之王与阿布加尔五世“乌卡马”，至阿布加尔五世卒（50年）止。'),
           P(50, 116, 'Ma\'nu V to Abgar VII', '马努五世至阿布加尔七世',
             'From Ma\'nu V\'s accession (50 CE): Ma\'nu VI and Abgar VI, the interregnum of 91–109 and Abgar VII, who bought his throne from Parthia, until Trajan\'s sack of Edessa (116).',
             '自马努五世即位（50年）起：马努六世与阿布加尔六世，91—109年空位，向帕提亚买得王位之阿布加尔七世，至图拉真屠掠埃德萨（116年）止。'),
           P(123, 163, 'Ma\'nu VII and Ma\'nu VIII', '马努七世与马努八世',
             'The whole second span: from Ma\'nu VII\'s return (123 CE) until the Parthians replaced Ma\'nu VIII with Wa\'el (163).',
             '第二存续区间全部：自马努七世复位（123年）起，至帕提亚以瓦埃勒取代马努八世（163年）止。'),
           P(165, 214, 'Ma\'nu VIII restored and Abgar VIII', '马努八世复位与阿布加尔八世',
             'The whole third span: from the Roman restoration of Ma\'nu VIII (165 CE): Abgar VIII the Great as Rome\'s ally, until Caracalla deposed Abgar IX (214).',
             '第三存续区间全部：自罗马复立马努八世（165年）起：阿布加尔八世大王为罗马盟友，至卡拉卡拉废阿布加尔九世（214年）止。')],
          'enwiki;' + IRAB, TAG[0] + 'S184 C106 (the Edessene king list; Segal)')

# --- Adiabene (C115)
AD_EN = ('S184 C115. The kingdom of Adiabene round Arbela (Erbil) on the upper Tigris, a Parthian vassal. Starts c. 30 BCE with the line of Izates I, the first king of a succession '
         'known from Josephus (Artaxares, deposed shortly before and named in Augustus\' Res Gestae, is entered; an unnamed king allied with Tigranes in 69 and the coins of Abdissares in the '
         '2nd century BCE are noted). Queen Helena and her son Izates II (c. 30–55 CE) adopted Judaism; Izates II restored Artabanus II and received Nisibis; Monobazus II repelled Tigranes '
         'VI (62). Ends in 116, when Trajan conquered Adiabene and made it part of the province of Assyria; Meharaspes is the last king known. ' + PV[0] + 'Later kings (195, 231–237, 260) '
         'are known one at a time and are recorded i4. ' + T_A[0] + 'Augustus\' Res Gestae (14 CE; Artaxares) and Josephus\' Antiquities (93 CE).')
AD_ZH = ('S184 C115。底格里斯河上游以阿尔贝拉（埃尔比勒）为中心之阿迪亚贝内王国，为帕提亚附庸。以约前30年伊扎特斯一世一系为始，其相继见于约瑟夫斯（稍前被废、名见奥古斯都《功业录》之阿尔塔克萨雷斯列入；'
         '前69年与提格兰结盟之无名王与前2世纪阿卜迪萨雷斯之钱币附记）。王后海伦娜与其子伊扎特斯二世（约30—55年）改宗犹太教；伊扎特斯二世助阿尔达班二世复位而得尼西比斯；莫诺巴佐斯二世击退提格兰六世（62年）。'
         '116年图拉真征服阿迪亚贝内、并入亚述行省而终；梅哈拉斯佩斯为所知末王。' + PV[1] + '其后诸王（195年、231—237年、260年）各仅一见，记为i4。' + T_A[1] + '奥古斯都《功业录》（14年；阿尔塔克萨雷斯）与约瑟夫斯《犹太古史》（93年）。')
ADI = add('adi', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Adiabene', 'name_zh': '阿迪亚贝内', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Adiabene', 'wikidata': 'Q149747', 'founder_en': 'Izates I', 'founder_zh': '伊扎特斯一世'},
          [SP(-30, 116, 'enwiki;' + IRAD + ';' + ECIZ, AD_EN, AD_ZH, ep='exact')],
          [P(-30, 30, 'Izates I and Monobazus I', '伊扎特斯一世与莫诺巴佐斯一世',
             'From Izates I (c. 30 BCE): a Parthian vassal kingdom at Arbela under Izates I and Monobazus I, until Izates II\'s accession (c. 30 CE).',
             '自伊扎特斯一世（约前30年）起：伊扎特斯一世与莫诺巴佐斯一世治下以阿尔贝拉为都之帕提亚附庸王国，至伊扎特斯二世即位（约30年）止。'),
           P(30, 116, 'Izates II to Meharaspes', '伊扎特斯二世至梅哈拉斯佩斯',
             'From Izates II\'s accession (c. 30 CE): the royal conversion to Judaism, Nisibis granted by Artabanus II, Monobazus II against Tigranes VI (62), until Trajan\'s conquest (116).',
             '自伊扎特斯二世即位（约30年）起：王室改宗犹太教，阿尔达班二世授以尼西比斯，莫诺巴佐斯二世抗提格兰六世（62年），至图拉真征服（116年）止。')],
          'enwiki;' + IRAD, TAG[0] + 'S184 C115 (Josephus; Res Gestae)')

# --- Characene (C107)
CH_EN = ('S184 C107. The kingdom of Characene (Mesene) at the head of the Gulf, with its capital at Charax Spasinou. Hyspaosines, a Seleucid satrap, held the province on his own from '
         'c. 141 BCE as Seleucid power fell, took the royal title and briefly Babylon (127) and died in 124 (Babylonian astronomical diaries). The kings that followed, with Greek coins, were '
         'Parthian vassals with their own wars (against Elymais) and trade; Mithridates II\'s coins at Charax after 124 show a Parthian interval whose length is not clear (no gap is entered). '
         'Abinergaos I sheltered Izates of Adiabene. Ends c. 117 CE: Attambelos VII submitted to Trajan (116), and from c. 131 the throne was held by Parthian princes set up by the '
         'Arsacid kings (Meredates, expelled by Vologases IV in 151, and the line Vologases appointed), recorded i5_v1. ' + PV[0] + T_A[0] + 'the Babylonian astronomical diaries (Hyspaosines, '
         '127–124) and the royal coins.')
CH_ZH = ('S184 C107。海湾之首之查拉塞内（梅塞内）王国，都斯帕西努查拉克斯。塞琉古总督许斯帕奥西内斯于约前141年塞琉古衰落之际自据其省，称王，一度取巴比伦（前127年），前124年卒（巴比伦天文日志）。'
         '其后诸王铸希腊文钱币，为帕提亚附庸而自有战事（攻埃利迈斯）与贸易；前124年后查拉克斯有米特里达梯二世之钱币，示帕提亚一度统治，然时长不明（不设中断）。阿比内尔加奥斯一世庇护阿迪亚贝内之伊扎特斯。'
         '约117年终止：阿塔姆贝洛斯七世降于图拉真（116年），约131年起王位由阿萨息斯诸王所立之帕提亚王子据有（梅雷达特斯，151年为沃洛加西斯四世所逐，及其所立之一系），记为i5_v1。'
         + PV[1] + T_A[1] + '巴比伦天文日志（许斯帕奥西内斯，前127—前124年）与王室钱币。')
CHA = add('cha', {'evidence_tier': 'A', 'present_day_codes': 'IRQ;KWT', 'name_en': 'Characene', 'name_zh': '查拉塞内', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Characene', 'wikidata': 'Q1062946', 'founder_en': 'Hyspaosines', 'founder_zh': '许斯帕奥西内斯'},
          [SP(-141, 117, 'enwiki;' + IRCH, CH_EN, CH_ZH, cert='disputed')],
          [P(-141, -49, 'Hyspaosines to Tiraios II', '许斯帕奥西内斯至提赖奥斯二世',
             'From Hyspaosines\' rule on his own (c. 141 BCE): the royal title and the capture of Babylon (127), Apodakos, Tiraios I and II as Parthian vassals, until Artabazos I\'s accession (49 BCE).',
             '自许斯帕奥西内斯自据其省（约前141年）起：称王并取巴比伦（前127年），阿波达科斯、提赖奥斯一世与二世为帕提亚附庸，至阿尔塔巴佐斯一世即位（前49年）止。'),
           P(-49, 54, 'Artabazos I to Attambelos III', '阿尔塔巴佐斯一世至阿塔姆贝洛斯三世',
             'From Artabazos I\'s accession (49 BCE): Attambelos I and II, Abinergaos I and the Gulf trade, until Attambelos IV\'s accession (54 CE).',
             '自阿尔塔巴佐斯一世即位（前49年）起：阿塔姆贝洛斯一世与二世、阿比内尔加奥斯一世与海湾贸易，至阿塔姆贝洛斯四世即位（54年）止。'),
           P(54, 117, 'Attambelos IV to Attambelos VII', '阿塔姆贝洛斯四世至阿塔姆贝洛斯七世',
             'From Attambelos IV\'s accession (54 CE): Orabazes II, Pakoros and the later Attambelids, until Attambelos VII submitted to Trajan (116) and the line ended (c. 117).',
             '自阿塔姆贝洛斯四世即位（54年）起：奥拉巴泽斯二世、帕科罗斯与后期阿塔姆贝洛斯诸王，至阿塔姆贝洛斯七世降于图拉真（116年）、本系告终（约117年）止。')],
          'enwiki;' + IRCH, TAG[0] + 'S184 C107 (coins; the Babylonian diaries)')

# --- Elymais (C105): the first Kamnaskirid kingdom, and the kingdom from c. 82 BCE (D5)
E1_EN = ('S184 C105 (first kingdom). The Kamnaskirid kingdom of Elymais in the Zagros north of Khuzestan. Starts c. 147 BCE, when Kamnaskires I took Susiana and replaced Alexander '
         'Balas at Susa (Le Rider, Hansman). Mithridates I of Parthia occupied Seleucia on the Hedyphon and Socrates (c. 139/138); Okkonapses and Tigraios struck coins as kings against '
         'the Parthians. Ends c. 132 BCE with Tigraios\' defeat; the later risings of Darius Soter (c. 129) and Pittit (125–124) are recorded i3. The Kamnaskirid return of c. 82 BCE came '
         'after about fifty years and is a separate polity (§3.3: more than 25 years). ' + T_A[0] + 'the coins of Kamnaskires I and II and the Babylonian astronomical diaries.')
E1_ZH = ('S184 C105（第一王国）。胡齐斯坦以北扎格罗斯山区之卡姆纳斯基雷斯家埃利迈斯王国。以约前147年卡姆纳斯基雷斯一世取苏西亚那、于苏萨取代亚历山大·巴拉斯为始（勒里德、汉斯曼）。'
         '帕提亚之米特里达梯一世占领赫迪丰河畔塞琉西亚与苏格拉底城（约前139/138年）；奥科纳普塞斯与提格赖奥斯以王号铸币抗帕提亚。约前132年提格赖奥斯败亡而终；其后大流士“救主”（约前129年）与皮提特（前125—前124年）之起事记为i3。'
         '约前82年卡姆纳斯基雷斯家之复起在约五十年后，为另一政权（§3.3：逾25年）。' + T_A[1] + '卡姆纳斯基雷斯一世、二世之钱币与巴比伦天文日志。')
EL1 = add('el1', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Elymais', 'name_zh': '埃利迈斯', 'qualifier_en': 'first Kamnaskirid kingdom', 'qualifier_zh': '卡姆纳斯基雷斯家第一王国',
                  'enwiki': 'Elymais', 'wikidata': '', 'founder_en': 'Kamnaskires I', 'founder_zh': '卡姆纳斯基雷斯一世'},
          [SP(-147, -132, 'enwiki;' + IREL, E1_EN, E1_ZH, cert='disputed')],
          [P(-147, -132, 'Kamnaskires I to Tigraios', '卡姆纳斯基雷斯一世至提格赖奥斯',
             'The whole span: from Kamnaskires I\'s capture of Susa (c. 147 BCE): Kamnaskires II, the Parthian occupation of the Elymaean cities and the kings who fought it, until Tigraios\' defeat (c. 132 BCE).',
             '存续区间全部：自卡姆纳斯基雷斯一世取苏萨（约前147年）起：卡姆纳斯基雷斯二世，帕提亚占领埃利迈斯诸城及抗之诸王，至提格赖奥斯败亡（约前132年）止。')],
          'enwiki;' + IREL, TAG[0] + 'S184 C105 (the first Kamnaskirid kingdom; more than 25 years before the second)')
EL_ARS = ('the Arsacid line from Orodes I (late 1st century CE), a cadet branch of the Parthian house that replaced the Kamnaskirids (Rezakhani); ',
          '奥罗德斯一世（1世纪末）以来之阿萨息斯一系，即取代卡姆纳斯基雷斯家之帕提亚王室旁支（雷扎哈尼）；')
E2_EN = ('S184 C105. The kingdom of Elymais restored by the Kamnaskirid house c. 82 BCE (the coins of Kamnaskires III and Queen Anzaze, 82–75), a Parthian vassal with its own coinage '
         'and wars (it lost Susa to Parthia but kept the highlands). ' + ('Kamnaskires IV–VI followed; then ' + EL_ARS[0] + 'a phase: no source records a conquest, and Orodes II took the '
         'Kamnaskirid name (S193 D5 a). Ends in 221/222 CE, when Ardashir I conquered Elymais (Orodes V the last king). ' if A5 else
         'Kamnaskires IV–VI followed. Ends c. 75 CE, when ' + EL_ARS[0] + 'took the throne: an external house, a separate polity (S193 D5 b). ')
         + 'Kings known only by century (Kamnaskires IV–VI, Orodes I–III, Phraates, Osroes, Abar-Basi, Khwasak, Orodes V) are named here and not entered (A.2). ' + PV[0]
         + T_A[0] + 'the coins of Kamnaskires III and Anzaze (82–75 BCE).')
E2_ZH = ('S184 C105。约前82年卡姆纳斯基雷斯家复建之埃利迈斯王国（卡姆纳斯基雷斯三世与王后安扎泽之钱币，前82—前75年），为帕提亚附庸而自有钱币与战事（苏萨失于帕提亚，然保有山区）。'
         + ('其后为卡姆纳斯基雷斯四世至六世；继而' + EL_ARS[1] + '为一阶段：无记载言其征服，且奥罗德斯二世袭卡姆纳斯基雷斯之名（S193 D5 a）。221/222年阿尔达希尔一世征服埃利迈斯而终（末王奥罗德斯五世）。' if A5 else
            '其后为卡姆纳斯基雷斯四世至六世。约75年' + EL_ARS[1] + '即位而终：外来王室，另为一政权（S193 D5 b）。')
         + '仅知世纪之诸王（卡姆纳斯基雷斯四世至六世、奥罗德斯一世至三世、弗拉特斯、奥斯罗伊斯、阿巴尔-巴西、赫瓦萨克、奥罗德斯五世）列名于此而不入表（A.2）。' + PV[1]
         + T_A[1] + '卡姆纳斯基雷斯三世与安扎泽之钱币（前82—前75年）。')
E2_PH = [P(-82, 75, 'Kamnaskirid kings', '卡姆纳斯基雷斯家诸王',
           'From the return of the Kamnaskirids (c. 82 BCE): Kamnaskires III and Anzaze and their successors as Parthian vassals, until the Arsacid line of Orodes I (c. 75 CE).',
           '自卡姆纳斯基雷斯家复起（约前82年）起：卡姆纳斯基雷斯三世与安扎泽及其后继者为帕提亚附庸，至奥罗德斯一世之阿萨息斯一系（约75年）止。')]
ELY = add('ely', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Elymais', 'name_zh': '埃利迈斯', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Elymais', 'wikidata': 'Q1275158', 'founder_en': 'Kamnaskires III', 'founder_zh': '卡姆纳斯基雷斯三世'},
          [SP(-82, 221 if A5 else 75, 'enwiki;' + IREL, E2_EN, E2_ZH, cert='disputed')],
          E2_PH + ([P(75, 221, 'Arsacid kings', '阿萨息斯家诸王',
                      'From the Arsacid line of Orodes I (c. 75 CE): Orodes II to Orodes V with Greek and Aramaic coin legends and the reliefs of Tang-e Sarvak, until Ardashir I\'s conquest (221/222).',
                      '自奥罗德斯一世之阿萨息斯一系（约75年）起：奥罗德斯二世至五世，钱币用希腊文与阿拉姆文，坦格萨尔瓦克浮雕，至阿尔达希尔一世征服（221/222年）止。')] if A5 else []),
          'enwiki;' + IREL, TAG[0] + 'S184 C105 (coins of Kamnaskires III and Anzaze)')
if not A5:
    E3_EN = ('S193 D5 b. The kingdom of Elymais under ' + EL_ARS[0] + 'from c. 75 CE: an external house replacing the Kamnaskirids, a new polity (R2). Orodes II took the name Kamnaskires-Orodes; '
             'Orodes IV is dated from c. 165/170; the reliefs of Tang-e Sarvak belong to this line. Ends in 221/222, when Ardashir I conquered Elymais. ' + PV[0]
             + T_A[0] + 'the coins of Orodes I with Greek and Aramaic legends.')
    E3_ZH = ('S193 D5 b。约75年起' + EL_ARS[1] + '治下之埃利迈斯王国：外来王室取代卡姆纳斯基雷斯家，为新政权（R2）。奥罗德斯二世称卡姆纳斯基雷斯-奥罗德斯；奥罗德斯四世约自165/170年；坦格萨尔瓦克浮雕属此系。'
             '221/222年阿尔达希尔一世征服埃利迈斯而终。' + PV[1] + T_A[1] + '奥罗德斯一世之希腊文与阿拉姆文钱币。')
    EL3 = add('el3', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Elymais', 'name_zh': '埃利迈斯', 'qualifier_en': 'Arsacid', 'qualifier_zh': '阿萨息斯家',
                      'enwiki': 'Elymais', 'wikidata': '', 'founder_en': 'Orodes I', 'founder_zh': '奥罗德斯一世'},
              [SP(75, 221, 'enwiki;' + IREL, E3_EN, E3_ZH, cert='disputed')],
              [P(75, 221, 'Arsacid kings', '阿萨息斯家诸王',
                 'The whole span: from Orodes I (c. 75 CE) to Ardashir I\'s conquest (221/222).', '存续区间全部：自奥罗德斯一世（约75年）至阿尔达希尔一世征服（221/222年）。')],
              'enwiki;' + IREL, TAG[0] + 'S193 D5 b: the Arsacid kingdom of Elymais as a new polity')
else:
    EL3 = None

# --- Persis (C101; D8)
PS_START = -150 if A8 else -205
PS_EN = ('S184 C101. The kingdom of Persis (Pārs) round Istakhr and Persepolis, ruled first by the frataraka ("governors", whose coins stress their ties to the Achaemenids, Iranica) and '
         'then by kings (MLK) who were Parthian vassals. ' + (
         'Starts c. 150 BCE: Wiesehöfer dates the frataraka to the late 3rd and early 2nd centuries as Seleucid representatives, with independence won by Vahbarz or Wadfradad as Seleucid '
         'power waned (S193 D8 a). Nominal start: c. 295 BCE (the first frataraka, Baydad, under the Seleucids; the earlier chronology puts their independence c. 205–189). ' if A8 else
         'Starts c. 205 BCE: independence between Antiochus III\'s peaceful visit to Antiochia in Persis (205) and Noumenios\' war against the Persians (by 189) (S193 D8 b). '
         'Nominal start: c. 295 BCE (the first frataraka, Baydad, under the Seleucids). ')
         + 'Mithridates I of Parthia took Persis c. 140 and left the dynasts in office (Strabo); Darayan I (after 132) is the first to call himself king. The house kept its own succession '
         '(father-and-son coin legends) to Vahshir II. Ends c. 210 CE, when Pabag of Khir, the Sasanian, overthrew the Bazrangid house (205/6) and his son Shapur ruled Persis: a new house, '
         'whose state is the Sasanian Empire (treated in B10). Kings known only by century (Wadfradad III, Darayan II, Ardakhshir II, Vahshir I, Pakur I–II, Nambed, Napad, Wadfradad IV, '
         'Manchihr I–III, Ardakhshir III–IV) are named here and not entered (A.2). ' + PV[0] + T_A[0] + 'the frataraka and royal coins with Aramaic legends (from the start).')
PS_ZH = ('S184 C101。以伊斯塔赫尔与波斯波利斯为中心之波西斯（帕尔斯）王国，先由“弗拉塔拉卡”（总督；其钱币强调与阿契美尼德之联系，伊朗百科全书）统治，后由帕提亚附庸之王（MLK）统治。' + (
         '以约前150年为始：维泽霍费尔定弗拉塔拉卡于前3世纪末至前2世纪初为塞琉古之代表，塞琉古势衰之际由瓦赫巴尔兹或瓦德弗拉达德取得独立（S193 D8 a）。名义起始：约前295年（首位弗拉塔拉卡巴伊达德，在塞琉古治下；旧年代学定其独立于约前205—前189年）。' if A8 else
         '以约前205年为始：独立于安条克三世和平巡视波西斯之安条克城（前205年）与努墨尼奥斯攻波斯人之战（不晚于前189年）之间（S193 D8 b）。名义起始：约前295年（首位弗拉塔拉卡巴伊达德，在塞琉古治下）。')
         + '帕提亚之米特里达梯一世约前140年取波西斯而留其王侯（斯特拉波）；达拉扬一世（前132年后）首称王。王室自有继承（钱币铭文载父子相承）至瓦赫希尔二世。'
         '约210年终止：希尔之萨珊家帕巴格推翻巴兹朗吉德家（205/6年），其子沙普尔统治波西斯：新王室，其国即萨珊帝国（于B10处理）。'
         '仅知世纪之诸王（瓦德弗拉达德三世、达拉扬二世、阿尔达希尔二世、瓦赫希尔一世、帕库尔一世与二世、南贝德、纳帕德、瓦德弗拉达德四世、曼奇赫尔一世至三世、阿尔达希尔三世与四世）列名于此而不入表（A.2）。'
         + PV[1] + T_A[1] + '弗拉塔拉卡与诸王之阿拉姆文钱币（自始即有）。')
PRS = add('prs', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Persis', 'name_zh': '波西斯', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Kings of Persis', 'wikidata': 'Q60792532', 'founder_en': '', 'founder_zh': ''},
          [SP(PS_START, 210, 'enwiki;' + IRFR, PS_EN, PS_ZH, cert='disputed')],
          [P(PS_START, -132, 'The frataraka', '弗拉塔拉卡',
             f'From the frataraka\'s independence (c. {-PS_START} BCE): Wadfradad and his successors, the Parthian conquest (c. 140) that left them in office, until Darayan I took the royal title (after 132 BCE).',
             f'自弗拉塔拉卡独立（约前{-PS_START}年）起：瓦德弗拉达德及其后继者，帕提亚征服（约前140年）而留其职，至达拉扬一世称王（前132年后）止。'),
           P(-132, 210, 'Kings of Persis', '波西斯诸王',
             'From Darayan I\'s royal title (after 132 BCE): the Darayanid and Bazrangid kings under the Parthians, known mainly from their coins, until Pabag\'s revolt and Shapur\'s rule (c. 205–210 CE).',
             '自达拉扬一世称王（前132年后）起：帕提亚治下之达拉扬家与巴兹朗吉德家诸王，主要见于钱币，至帕巴格起事与沙普尔统治（约205—210年）止。')],
          'enwiki;' + IRFR, TAG[0] + 'S184 C101 (D8: the frataraka\'s independence)')

# --- Palmyra (C117; D7)
PA_START = 260 if A7 else 270
PL_EN = ('S184 C117. The Palmyrene state of Septimius Odaenathus and his heirs. ' + (
         'Starts in 260 CE: after Shapur I captured Valerian, Odaenathus raised his own army, defeated the Persians on the Euphrates (260) and the usurper Quietus at Emesa (261) and drove the '
         'Persians from Mesopotamia (262–266); Gallienus made him dux and corrector totius Orientis and he styled himself king of kings (Livius, Britannica). His Roman titles are nominal '
         'suzerainty: he commanded his own forces and the revenue of the East (I1) (S193 D7 a). ' if A7 else
         'Starts in 270 CE, when Zenobia\'s forces took Egypt and Asia Minor and Palmyra broke with Rome (S193 D7 b). Nominal start: 260 (Odaenathus\' command of the East as Rome\'s '
         'corrector, recorded i1). ') + 'After Odaenathus\' murder (267) his son Vaballathus took his titles with Zenobia as regent; she conquered Egypt (270) and much of Asia Minor, and '
         'in 272 Vaballathus took the title Augustus. Aurelian captured Palmyra and Zenobia (272); ends in 273, when he crushed the revolt of Septimius Antiochus and destroyed the city. '
         + T_A[0] + 'the Palmyrene and Greek inscriptions of Odaenathus and the coins of Vaballathus.')
PL_ZH = ('S184 C117。塞普蒂米乌斯·奥登纳图斯及其后嗣之帕尔米拉国家。' + (
         '以260年为始：沙普尔一世俘瓦勒良后，奥登纳图斯自募大军，于幼发拉底河败波斯（260年），于埃美萨败篡位者奎埃图斯（261年），并逐波斯出美索不达米亚（262—266年）；加里恩努斯授以统帅与“全东方匡正者”之号，其自称万王之王（Livius、不列颠百科）。'
         '其罗马称号属名义宗主：其自统军队并掌东方财赋（I1）（S193 D7 a）。' if A7 else
         '以270年为始：时芝诺比娅之军取埃及与小亚细亚，帕尔米拉与罗马决裂（S193 D7 b）。名义起始：260年（奥登纳图斯以罗马匡正者之身份统辖东方，记为i1）。')
         + '奥登纳图斯遇刺（267年）后，其子瓦巴拉图斯袭其称号，芝诺比娅摄政；芝诺比娅征服埃及（270年）与小亚细亚大部，272年瓦巴拉图斯称奥古斯都。奥勒良攻陷帕尔米拉并擒芝诺比娅（272年）；'
         '273年其平定塞普蒂米乌斯·安条克之叛并毁其城而终。' + T_A[1] + '奥登纳图斯之帕尔米拉文与希腊文铭文及瓦巴拉图斯之钱币。')
PL_PH = ([P(260, 267, 'Odaenathus', '奥登纳图斯',
            'From Odaenathus\' victory over the Persians (260 CE): Quietus defeated (261), the Persian wars of 262–266 and the title king of kings, until his murder (267).',
            '自奥登纳图斯败波斯（260年）起：败奎埃图斯（261年），262—266年对波斯之战与万王之王称号，至其遇刺（267年）止。')] if A7 else []) + [
         P(267 if A7 else 270, 273, 'Zenobia and Vaballathus', '芝诺比娅与瓦巴拉图斯',
           ('From Vaballathus\' succession under Zenobia\'s regency (267 CE): ' if A7 else 'From the break with Rome (270 CE): ')
           + 'the conquest of Egypt and Asia Minor, Vaballathus Augustus (272), Aurelian\'s war and Septimius Antiochus\' revolt, until the destruction of Palmyra (273).',
           ('自瓦巴拉图斯在芝诺比娅摄政下继位（267年）起：' if A7 else '自与罗马决裂（270年）起：') + '征服埃及与小亚细亚，瓦巴拉图斯称奥古斯都（272年），奥勒良之战与塞普蒂米乌斯·安条克之叛，至帕尔米拉被毁（273年）止。')]
PAL = add('pal', {'evidence_tier': 'A', 'present_day_codes': 'SYR;TUR;EGY;IRQ;JOR;LBN;ISR', 'name_en': 'Palmyrene Empire', 'name_zh': '帕尔米拉帝国', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Palmyrene Empire', 'wikidata': 'Q877875', 'founder_en': 'Odaenathus' if A7 else 'Zenobia', 'founder_zh': '奥登纳图斯' if A7 else '芝诺比娅'},
          [SP(PA_START, 273, 'enwiki;' + LPAL + ';' + BROD, PL_EN, PL_ZH, sp='exact', ep='exact')],
          PL_PH, 'enwiki;' + LPAL, TAG[0] + 'S184 C117 (D7: the start)')

# --- Ituraea and Emesa (tests C108, C112; D6)
if A6:
    IT_EN = ('S184 C108 (tested; S193 D6 a). The Ituraean principality of Chalcis in the Beqaa and the Lebanon, ruled by Ptolemy son of Mennaeus (c. 85–40 BCE), who raided Damascus and '
             'paid Pompey a thousand talents to keep his realm (63): confirmation by the overlord is investiture (V1), and he kept his army and his own wars. His son Lysanias (40–36) '
             'backed the Hasmonean Antigonus with the Parthians. Ends in 36 BCE, when Antony put Lysanias to death and gave his lands to Cleopatra (removal at will, V1). Zenodorus, who '
             'leased the remnant (c. 30–20), and the later Herodian tetrarchs of Chalcis are not counted. ' + T_A[0] + 'the coins of Ptolemy, "tetrarch and high priest" (Head; Herman).')
    IT_ZH = ('S184 C108（检验；S193 D6 a）。贝卡谷地与黎巴嫩山之伊图利亚哈尔基斯公国，统治者为门奈俄斯之子托勒密（约前85—前40年），其侵扰大马士革，并向庞培纳千塔兰特以保其国（前63年）：宗主之确认属授封（V1），且其保有军队与自身战事。'
             '其子吕萨尼亚斯（前40—前36年）随帕提亚扶持哈斯蒙尼之安提柯。前36年安东尼处死吕萨尼亚斯并以其地予克娄巴特拉而终（随意罢黜，V1）。租佃残余领地之芝诺多罗斯（约前30—前20年）与后来哈尔基斯之希律家四分领主不计。'
             + T_A[1] + '托勒密之钱币（“四分领主兼大祭司”，黑德；赫尔曼）。')
    ITU = add('itu', {'evidence_tier': 'A', 'present_day_codes': 'LBN;SYR', 'name_en': 'Ituraea', 'name_zh': '伊图利亚', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Iturea', 'wikidata': 'Q1514777', 'founder_en': 'Ptolemy son of Mennaeus', 'founder_zh': '门奈俄斯之子托勒密'},
              [SP(-85, -36, 'enwiki;' + HNCH + ';' + HERM, IT_EN, IT_ZH, ep='exact')],
              [P(-85, -36, 'Ptolemy son of Mennaeus and Lysanias', '门奈俄斯之子托勒密与吕萨尼亚斯',
                 'The whole span: from Ptolemy\'s rule at Chalcis (c. 85 BCE): Pompey\'s settlement (63) and Lysanias\' alliance with Antigonus, until Antony executed Lysanias (36 BCE).',
                 '存续区间全部：自托勒密统治哈尔基斯（约前85年）起：庞培之安排（前63年）与吕萨尼亚斯联安提柯，至安东尼处死吕萨尼亚斯（前36年）止。')],
              'enwiki;' + HNCH, TAG[0] + 'S184 C108 tested (S193 D6 a)')
    EM_EN = ('S184 C112 (tested; S193 D6 a). The kingdom of the Emesene priest-kings (Sampsigeramids) at Arethusa and Emesa on the Orontes. Sampsigeramus I, son of Azizus, ruled from '
             'c. 69 BCE in the last Seleucid years and seized Antiochus XIII (c. 64); Pompey confirmed him (investiture, V1). Starts c. 64 BCE, the first year of his rule with a dated record. '
             'His son Iamblichus I (from c. 48), Cicero\'s "phylarch of the Arabs", fought for Caesar at Alexandria (47) and then with Caecilius Bassus. Ends in 31 BCE, when Antony had '
             'Iamblichus tortured to death and set up his brother Alexander (removal and appointment at will, V1). Iamblichus II, restored by Augustus (20 BCE), and his successors to 72 CE '
             'are kings given and taken away by Rome and are not counted. Nominal end: 72 CE (Sohaemus, the last king). ' + T_A[0] + 'Cicero\'s letters (51 BCE; Iamblichus) and Strabo.')
    EM_ZH = ('S184 C112（检验；S193 D6 a）。奥龙特斯河畔阿瑞图萨与埃美萨之埃美萨祭司王国（桑普西格拉莫斯家）。阿齐佐斯之子桑普西格拉莫斯一世约前69年起于塞琉古末年统治，并擒安条克十三世（约前64年）；庞培确认之（授封，V1）。'
             '以约前64年其统治首见纪年记载之年为始。其子扬布利科斯一世（约前48年起）即西塞罗所称“阿拉伯人之族长”，于亚历山大里亚为凯撒而战（前47年），后附凯奇利乌斯·巴苏斯。'
             '前31年安东尼酷刑处死扬布利科斯而立其弟亚历山大（随意废立，V1）而终。前20年为奥古斯都复立之扬布利科斯二世及其至72年之后继者，皆为罗马所予夺之王，不计。名义终止：72年（末王索海穆斯）。'
             + T_A[1] + '西塞罗书信（前51年；扬布利科斯）与斯特拉波。')
    EMS = add('ems', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Emesa', 'name_zh': '埃美萨', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Emesene dynasty', 'wikidata': 'Q3139438', 'founder_en': 'Sampsigeramus I', 'founder_zh': '桑普西格拉莫斯一世'},
              [SP(-64, -31, 'enwiki;' + LBDE, EM_EN, EM_ZH, ep='exact')],
              [P(-64, -31, 'Sampsigeramus I and Iamblichus I', '桑普西格拉莫斯一世与扬布利科斯一世',
                 'The whole span: from Sampsigeramus I\'s rule under Pompey\'s settlement (c. 64 BCE): Iamblichus I in Caesar\'s Alexandrian war and with Bassus, until Antony had him killed (31 BCE).',
                 '存续区间全部：自庞培安排下桑普西格拉莫斯一世之统治（约前64年）起：扬布利科斯一世参与凯撒之亚历山大里亚战争并附巴苏斯，至安东尼杀之（前31年）止。')],
              'enwiki;' + LBDE, TAG[0] + 'S184 C112 tested (S193 D6 a)')
else:
    ITU = EMS = None

# ------------------------------------------------------------------ 1b. names
NAMES = [(OSR, 'alternative', 'Kingdom of Edessa', '埃德萨王国', '', '', 'After its capital (Syriac Urhay)', '依其都城（叙利亚语乌尔海）'),
         (CHA, 'alternative', 'Mesene', '梅塞内', '', '', 'The older name of the region (Aramaic Mayshan)', '该地区之旧称（阿拉姆语迈山）'),
         (PRS, 'official', 'Pārs', '帕尔斯', '', '', 'The Persian name of the land (prs on the coins of the kings)', '其地之波斯语名（诸王钱币作prs）'),
         (PAL, 'conventional', 'Palmyra', '帕尔米拉', '', '', 'After its city (Aramaic Tadmor)', '依其城（阿拉姆语泰德莫尔）'),
         (PAR, 'historiographic', 'Arsacid Empire', '阿萨息斯帝国', '', '', 'After the ruling house', '依其王室'),
         (PER, 'historiographic', 'Attalid kingdom', '阿塔罗斯王国', '', '', 'After the ruling house', '依其王室'),
         (HAS, 'conventional', 'Hasmonean Judea', '哈斯蒙尼犹太', '', '', 'The usual name for the Hasmonean state', '哈斯蒙尼国家之通称'),
         (HAT, 'official', 'Araba', '阿拉巴', '', '', 'The kings\' title "king of Araba" (mlk\' d-\'rb) in the inscriptions', '铭文中诸王称“阿拉巴之王”')]
if ITU:
    NAMES.append((ITU, 'alternative', 'Chalcis', '哈尔基斯', '', '', 'After its seat, Chalcis sub Libano', '依其驻地黎巴嫩山下之哈尔基斯'))
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=(TAG[0] if tag else '') + en, note_zh=(TAG[1] if tag else '') + zh, drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Kingdom of Bithynia (P01401; D1)
BI_EN = ('The kingdom of the Thracian Bithynians in north-western Anatolia. ' + (
         'Starts c. 376 BCE with Bas, son of Boteiras, the first ruler with a dated reign (Memnon: 50 years); the Bithynian princes kept their land against the Persian satraps (Xenophon) and '
         'Bas defeated Alexander\'s general Calas (c. 327), keeping Bithynia independent (S193 D1 a). Zipoetes I (c. 326–278) fought Lysimachus and took the royal title in 297, the epoch of '
         'the Bithynian era: an elevation of title, a phase (v1.19). Traditional (nominal) start: c. 435 BCE (Doedalsus of Astacus and Boteiras, known only from Memnon and Strabo). ' if A1 else
         'Starts in 297 BCE, when Zipoetes I took the royal title, the epoch of the Bithynian era (S193 D1 b). Nominal start: c. 376 BCE (Bas, prince of the Bithynians, who defeated '
         'Alexander\'s general Calas; his father Boteiras and Doedalsus are known only from Memnon). ')
         + 'Nicomedes I brought the Galatians into Asia (278) and founded Nicomedia (c. 264); Prusias I fought Pergamon, Heraclea and Byzantium; Prusias II lost a war with Pergamon '
         '(156–154) and was overthrown by his son Nicomedes II with Roman and Attalid help (149). Mithridates VI drove out Nicomedes IV in 90 (restored in 89, less than a year, not a '
         'gap) and again in 88. ' + T_A[0] + 'the coins and Greek decrees of Nicomedes I (from c. 278).')
BI_ZH = ('安纳托利亚西北色雷斯系比提尼亚人之王国。' + (
         '以约前376年波特伊拉斯之子巴斯为始，其为首位在位年代可考之统治者（门农：五十年）；比提尼亚诸王侯拒波斯总督而保其地（色诺芬），巴斯败亚历山大之将卡拉斯（约前327年），保比提尼亚之独立（S193 D1 a）。'
         '齐波伊特斯一世（约前326—前278年）抗利西马科斯，前297年称王，即比提尼亚纪元之元年：称号升格，为一阶段（v1.19）。传统（名义）起始：约前435年（阿斯塔科斯之多伊达尔索斯与波特伊拉斯，仅见于门农与斯特拉波）。' if A1 else
         '以前297年齐波伊特斯一世称王为始，即比提尼亚纪元之元年（S193 D1 b）。名义起始：约前376年（比提尼亚王侯巴斯，败亚历山大之将卡拉斯；其父波特伊拉斯与多伊达尔索斯仅见于门农）。')
         + '尼科美德一世引加拉太人入亚细亚（前278年），建尼科米底亚（约前264年）；普鲁西亚斯一世与帕加马、赫拉克利亚、拜占庭交战；普鲁西亚斯二世与帕加马战败（前156—前154年），为其子尼科美德二世借罗马与阿塔罗斯家之助推翻（前149年）。'
         '米特里达梯六世于前90年逐尼科美德四世（前89年复位，不足一年，不作中断），前88年再逐之。' + T_A[1] + '尼科美德一世之钱币与希腊文法令（约前278年起）。')
BI2_EN = ('After a gap (88–85 BCE: the First Mithridatic War; Pontus held Bithynia), the peace of Dardanus (85) restored Nicomedes IV, the same king (§3.3). Ends in 74 BCE, when '
          'Nicomedes IV died and left his kingdom to Rome, which made it a province.')
BI2_ZH = '经中断（前88—前85年：第一次米特里达梯战争；本都据比提尼亚）后，达达诺斯和约（前85年）使尼科美德四世复位，同一君主（§3.3）。前74年尼科美德四世卒，遗国于罗马，罗马设为行省而终。'
d.set_polity(BIT, enwiki='Kingdom of Bithynia', wikidata='Q3762571', founder_en='Bas' if A1 else 'Zipoetes I', founder_zh='巴斯' if A1 else '齐波伊特斯一世', source=W + ';' + DGRN)
SPN(BIT, 1, 'enwiki;' + DGRN + ';' + ATB, BI_EN, BI_ZH, start=-376 if A1 else -297, end=-88, start_precision='circa' if A1 else 'exact', end_precision='exact', certainty='disputed' if A1 else 'probable')
SPN(BIT, 2, 'enwiki;' + ATB, BI2_EN, BI2_ZH, tag=False, start=-85, end=-74, start_precision='exact', end_precision='exact')
BI_PH = ([P(-376, -326, 'Bas', '巴斯',
            'From Bas\' accession (c. 376 BCE): the Bithynian princes against the Persian satraps and the defeat of Alexander\'s general Calas (c. 327), until Zipoetes I\'s accession (c. 326 BCE).',
            '自巴斯即位（约前376年）起：比提尼亚王侯抗波斯总督，败亚历山大之将卡拉斯（约前327年），至齐波伊特斯一世即位（约前326年）止。'),
          P(-326, -278, 'Zipoetes I', '齐波伊特斯一世',
            'From Zipoetes I\'s accession (c. 326 BCE): wars with Lysimachus and Heraclea, the royal title and the Bithynian era (297), until his death (278 BCE).',
            '自齐波伊特斯一世即位（约前326年）起：与利西马科斯及赫拉克利亚交战，称王并立比提尼亚纪元（前297年），至其卒（前278年）止。')] if A1 else
         [P(-297, -278, 'Zipoetes I', '齐波伊特斯一世',
            'From Zipoetes I\'s royal title (297 BCE): the Bithynian era and the wars with Lysimachus and Antiochus I, until his death (278 BCE).',
            '自齐波伊特斯一世称王（前297年）起：比提尼亚纪元，与利西马科斯及安条克一世交战，至其卒（前278年）止。')]) + [
         P(-278, -228, 'Nicomedes I and Ziaelas', '尼科美德一世与齐埃拉斯',
           'From Nicomedes I\'s accession (278 BCE): the Galatians brought into Asia, the founding of Nicomedia (c. 264) and Ziaelas\' recovery of the throne, until Prusias I\'s accession (228 BCE).',
           '自尼科美德一世即位（前278年）起：引加拉太人入亚细亚，建尼科米底亚（约前264年），齐埃拉斯夺回王位，至普鲁西亚斯一世即位（前228年）止。'),
         P(-228, -149, 'Prusias I and Prusias II', '普鲁西亚斯一世与二世',
           'From Prusias I\'s accession (228 BCE): wars with Byzantium, Heraclea and Pergamon, Hannibal at the court, Prusias II\'s defeat by Pergamon (154), until Nicomedes II overthrew his father (149 BCE).',
           '自普鲁西亚斯一世即位（前228年）起：与拜占庭、赫拉克利亚、帕加马交战，汉尼拔居宫廷，普鲁西亚斯二世败于帕加马（前154年），至尼科美德二世推翻其父（前149年）止。'),
         P(-149, -88, 'Nicomedes II to Nicomedes IV', '尼科美德二世至四世',
           'From Nicomedes II\'s accession (149 BCE): alliance with Rome, Nicomedes III in Paphlagonia and Cappadocia, Nicomedes IV expelled by Mithridates VI (90, 88), until the Pontic occupation (88 BCE).',
           '自尼科美德二世即位（前149年）起：与罗马结盟，尼科美德三世争帕夫拉戈尼亚与卡帕多西亚，尼科美德四世为米特里达梯六世所逐（前90、前88年），至本都占领（前88年）止。'),
         P(-85, -74, 'Nicomedes IV restored', '尼科美德四世复位',
           'The whole second span: from Nicomedes IV\'s restoration by the peace of Dardanus (85 BCE) until his death and bequest to Rome (74 BCE).',
           '第二存续区间全部：自达达诺斯和约使尼科美德四世复位（前85年）起，至其卒并遗国于罗马（前74年）止。')]
rp(BIT, BI_PH, src='enwiki;' + DGRN)

# Kingdom of Pergamon (P00111; D3)
PE_EN = ('The kingdom of the Attalid house at Pergamon. Starts in 282 BCE, when Philetaerus, Lysimachus\' commander of the fortress and its treasure, went over to Seleucus; he and '
         'Eumenes I ruled as dynasts under nominal Seleucid suzerainty with their own army, revenue and wars (the Galatians; Eumenes I defeated Antiochus I near Sardis, 261). Attalus I took '
         'the royal title after his victory over the Galatians (c. 238); Eumenes II gained most of Seleucid Asia Minor at Apamea (188) and built the Great Altar. Attalus III bequeathed the '
         'kingdom to Rome (133). ' + ('Aristonicus, who claimed to be a son of Eumenes II, took the name Eumenes III and held part of the kingdom against Rome until his capture; '
         'ends in 129 BCE (losing the capital while holding territory is not an end, §3.3a; S193 D3 a). ' if A3 else
         'Ends in 133 BCE with the bequest; the rising of Aristonicus (Eumenes III, 133–129), who did not hold Pergamon and whose descent is uncertain, is recorded non_polity (S193 D3 b). '
         'Nominal end: 129 BCE (Aristonicus\' capture and the province of Asia). ') + T_A[0] + 'the coins and inscriptions of Philetaerus (from c. 280).')
PE_ZH = ('帕加马阿塔罗斯家之王国。以前282年为始：时利西马科斯所任之要塞与宝库守将菲莱泰罗斯转投塞琉古；其与欧迈尼斯一世以王侯之身份名奉塞琉古为宗主，而自有军队、财政与战事（加拉太人；欧迈尼斯一世于萨第斯附近败安条克一世，前261年）。'
         '阿塔罗斯一世败加拉太人后称王（约前238年）；欧迈尼斯二世于阿帕米亚和约（前188年）得塞琉古小亚细亚之大部，建大祭坛。阿塔罗斯三世遗国于罗马（前133年）。'
         + ('自称欧迈尼斯二世之子之阿里斯东尼科斯号欧迈尼斯三世，据王国一部抗罗马，至其被擒；前129年终止（失都城而仍据领土不作终止，§3.3a；S193 D3 a）。' if A3 else
            '前133年以遗赠而终；阿里斯东尼科斯（欧迈尼斯三世，前133—前129年）之起事未据帕加马且其世系不明，记为non_polity（S193 D3 b）。名义终止：前129年（阿里斯东尼科斯被擒，设亚细亚行省）。')
         + T_A[1] + '菲莱泰罗斯之钱币与铭文（约前280年起）。')
PE_END = -129 if A3 else -133
d.set_polity(PER, enwiki='Kingdom of Pergamon', wikidata='Q2022162', founder_en='Philetaerus', founder_zh='菲莱泰罗斯', source=W + ';' + LATT)
SPN(PER, 1, 'enwiki;' + LATT, PE_EN, PE_ZH, start=-282, end=PE_END, start_precision='exact', end_precision='exact', certainty='disputed' if A3 else 'probable')
rp(PER, [P(-282, -263, 'Philetaerus', '菲莱泰罗斯',
           'From Philetaerus\' defection from Lysimachus (282 BCE): a dynast at Pergamon under nominal Seleucid suzerainty, aid to Cyzicus against the Galatians, until his death (263 BCE).',
           '自菲莱泰罗斯背弃利西马科斯（前282年）起：名奉塞琉古之帕加马王侯，助基齐库斯抗加拉太人，至其卒（前263年）止。'),
         P(-263, -241, 'Eumenes I', '欧迈尼斯一世',
           'From Eumenes I\'s accession (263 BCE): the victory over Antiochus I near Sardis (261), garrisons and coins with Philetaerus\' portrait, until his death (241 BCE).',
           '自欧迈尼斯一世即位（前263年）起：于萨第斯附近败安条克一世（前261年），设戍并铸菲莱泰罗斯像之钱币，至其卒（前241年）止。'),
         P(-241, -197, 'Attalus I', '阿塔罗斯一世',
           'From Attalus I\'s accession (241 BCE): the victory over the Galatians and the royal title (c. 238), wars with Antiochus Hierax and Achaeus, alliance with Rome, until his death (197 BCE).',
           '自阿塔罗斯一世即位（前241年）起：败加拉太人并称王（约前238年），与安条克·希拉克斯及阿凯厄斯交战，与罗马结盟，至其卒（前197年）止。'),
         P(-197, -159, 'Eumenes II', '欧迈尼斯二世',
           'From Eumenes II\'s accession (197 BCE): Magnesia and the peace of Apamea (188), the Great Altar and the library, wars with Prusias I and Pharnaces I, until his death (159 BCE).',
           '自欧迈尼斯二世即位（前197年）起：马格尼西亚之战与阿帕米亚和约（前188年），大祭坛与图书馆，与普鲁西亚斯一世及法尔纳克一世交战，至其卒（前159年）止。'),
         P(-159, PE_END, 'Attalus II and Attalus III', '阿塔罗斯二世与三世',
           'From Attalus II\'s accession (159 BCE): the war with Prusias II (156–154), Attalus III and his bequest to Rome (133)' + (', and Aristonicus\' war until his capture (129 BCE).' if A3 else ' (133 BCE).'),
           '自阿塔罗斯二世即位（前159年）起：与普鲁西亚斯二世交战（前156—前154年），阿塔罗斯三世遗国于罗马（前133年）' + ('，阿里斯东尼科斯之战至其被擒（前129年）止。' if A3 else '止。'))],
   src='enwiki;' + LATT)

# Kingdom of Pontus (P00112; D2)
PO_START = -302 if A2 else -281
PO_EN = ('The kingdom of the Mithridatic house, Persian nobles of Cius, in northern Anatolia. ' + (
         'Starts in 302 BCE, when Mithridates, warned by Demetrius that Antigonus meant to kill him after his father\'s death, fled to Cimiata in Paphlagonia and built a realm of his own '
         '(Diodorus 20.111.4; McGing: "Mithridates (302–266), at some stage proclaiming himself king"); his royal title of 281 is a phase (v1.19) (S193 D2 a). ' if A2 else
         'Starts in 281 BCE, when Mithridates I took the royal title (S193 D2 b). Nominal start: 302 BCE (Mithridates\' flight to Cimiata after his father\'s death). ')
         + 'Pharnaces I took Sinope (183) and made it the capital; Mithridates V extended the kingdom into Paphlagonia and Galatia; Mithridates VI conquered Colchis, the Crimea and Lesser '
         'Armenia, overran Roman Asia and Greece (89–85) and fought Rome three times. Ends in 63 BCE with his death at Panticapaeum after Pompey\'s victory; Pompey made the western half '
         'part of the province of Bithynia and Pontus. Nominal end: 62 CE (Polemon II, the last of the kings Rome set up in the eastern half; recorded i5_v1). '
         + T_A[0] + 'the coins of Mithridates III and the inscriptions of the Pontic kings (3rd century BCE).')
PO_ZH = ('安纳托利亚北部米特里达梯家之王国，其家为基奥斯之波斯贵族。' + (
         '以前302年为始：时米特里达梯之父被杀，德米特里警之以安提柯欲杀之，乃奔帕夫拉戈尼亚之基米亚塔，自建一国（狄奥多罗斯20.111.4；麦金：“米特里达梯（前302—前266年），于某时自称国王”）；其前281年称王为一阶段（v1.19）（S193 D2 a）。' if A2 else
         '以前281年米特里达梯一世称王为始（S193 D2 b）。名义起始：前302年（米特里达梯于其父死后奔基米亚塔）。')
         + '法尔纳克一世取锡诺普（前183年）并定为都城；米特里达梯五世拓地至帕夫拉戈尼亚与加拉太；米特里达梯六世征服科尔基斯、克里米亚与小亚美尼亚，席卷罗马之亚细亚与希腊（前89—前85年），三度与罗马交战。'
         '前63年庞培胜后其死于潘提卡派翁而终；庞培以西半部入比提尼亚与本都行省。名义终止：62年（波勒蒙二世，罗马于东半部所立诸王之末；记为i5_v1）。' + T_A[1] + '米特里达梯三世之钱币与本都诸王之铭文（前3世纪）。')
d.set_polity(PON, enwiki='Kingdom of Pontus', wikidata='Q7380487', founder_en='Mithridates I', founder_zh='米特里达梯一世', present_day_codes='TUR;GEO;UKR', source=W + ';' + RHM)
SPN(PON, 1, 'enwiki;' + RHM + ';' + LMP, PO_EN, PO_ZH, start=PO_START, end=-63, start_precision='exact', end_precision='exact')
rp(PON, [P(PO_START, -266, 'Mithridates I', '米特里达梯一世',
           ('From Mithridates\' flight to Cimiata (302 BCE): ' if A2 else 'From the royal title (281 BCE): ') + 'a realm in inland Pontus and Paphlagonia, the royal title (281) and the Galatian alliance, until his death (266 BCE).',
           ('自米特里达梯奔基米亚塔（前302年）起：' if A2 else '自称王（前281年）起：') + '据本都内陆与帕夫拉戈尼亚之国，称王（前281年）并联加拉太人，至其卒（前266年）止。'),
         P(-266, -185, 'Ariobarzanes to Mithridates III', '阿里奥巴尔扎尼斯至米特里达梯三世',
           'From Ariobarzanes\' accession (266 BCE): marriages into the Seleucid house, Mithridates II and III at Amaseia, until Pharnaces I\'s accession (c. 185 BCE).',
           '自阿里奥巴尔扎尼斯即位（前266年）起：与塞琉古王室联姻，米特里达梯二世与三世都阿马西亚，至法尔纳克一世即位（约前185年）止。'),
         P(-185, -120, 'Pharnaces I to Mithridates V', '法尔纳克一世至米特里达梯五世',
           'From Pharnaces I\'s accession (c. 185 BCE): the capture of Sinope (183) and the war of 183–179, Mithridates IV and Laodice, Mithridates V in Paphlagonia, until his murder (120 BCE).',
           '自法尔纳克一世即位（约前185年）起：取锡诺普（前183年）与前183—前179年之战，米特里达梯四世与拉俄狄刻，米特里达梯五世据帕夫拉戈尼亚，至其遇刺（前120年）止。'),
         P(-120, -63, 'Mithridates VI', '米特里达梯六世',
           'From Mithridates VI\'s accession (120 BCE): Colchis and the Crimea, the three Mithridatic Wars (89–85, 83–81, 73–63) and the Asiatic Vespers, until his death (63 BCE).',
           '自米特里达梯六世即位（前120年）起：科尔基斯与克里米亚，三次米特里达梯战争（前89—前85、前83—前81、前73—前63年）与亚细亚晚祷，至其死（前63年）止。')],
   src='enwiki;' + RHM)

# Parthian Empire (P00116)
PA_EN = ('The empire of the Arsacid house. Starts c. 247 BCE, the epoch of the Arsacid era, when Arsaces I, chief of the Parni, was proclaimed king at Asaak; he took Parthia from the '
         'satrap Andragoras (c. 238). Mithridates I conquered Media (148) and Babylonia (141); Mithridates II took the title king of kings and held the Euphrates against Rome. The empire '
         'defeated Crassus at Carrhae (53) and Antony (36), and Rome sacked Ctesiphon three times (116, 165, 198). Rival kings of the house were frequent; the vassal kings kept their own '
         'thrones. Ends in 224 CE, when Ardashir I, king of Persis, defeated and killed Artabanus IV at Hormozdgan; Vologases VI\'s coins at Seleucia run to c. 228 (noted). The data '
         'follows Sellwood\'s chronology (enwiki "List of monarchs of Parthia"); Assar\'s differs by up to seven years in the 2nd century BCE (Livius). '
         + T_A[0] + 'Babylonian astronomical diaries and the Arsacid coins (from Arsaces I).')
PA_ZH = ('阿萨息斯家之帝国。以约前247年即阿萨息斯纪元之元年为始：帕尼人首领阿尔沙克一世于阿萨克称王；其自总督安德拉戈拉斯手中取帕提亚（约前238年）。米特里达梯一世征服米底（前148年）与巴比伦尼亚（前141年）；'
         '米特里达梯二世称万王之王，于幼发拉底河拒罗马。帝国于卡莱败克拉苏（前53年），又败安东尼（前36年）；罗马三度劫泰西封（116、165、198年）。王室中对立之王屡见；诸附庸王保有其王位。'
         '224年波西斯王阿尔达希尔一世于霍尔木兹甘败杀阿尔达班四世而终；沃洛加西斯六世于塞琉西亚之钱币延至约228年（附记）。本数据依塞尔伍德之年代（英文维基“帕提亚君主列表”）；阿萨尔之年代于前2世纪相差至七年（Livius）。'
         + T_A[1] + '巴比伦天文日志与阿萨息斯钱币（自阿尔沙克一世起）。')
d.set_polity(PAR, enwiki='Parthian Empire', wikidata='Q1986139', founder_en='Arsaces I', founder_zh='阿尔沙克一世', present_day_codes='IRN;IRQ;TKM;AFG;ARM', source=W + ';' + LARS)
SPN(PAR, 1, 'enwiki;' + LARS, PA_EN, PA_ZH, start=-247, end=224, start_precision='circa', end_precision='exact')
rp(PAR, [P(-247, -171, 'Arsaces I to Phraates I', '阿尔沙克一世至弗拉特斯一世',
           'From Arsaces I\'s proclamation (c. 247 BCE): the conquest of Parthia and Hyrcania, Antiochus III\'s expedition (209) and a regional kingdom in north-eastern Iran, until Mithridates I\'s accession (171 BCE).',
           '自阿尔沙克一世称王（约前247年）起：征服帕提亚与赫卡尼亚，安条克三世东征（前209年），伊朗东北之地区王国，至米特里达梯一世即位（前171年）止。'),
         P(-171, -124, 'Mithridates I to Artabanus I', '米特里达梯一世至阿尔达班一世',
           'From Mithridates I\'s accession (171 BCE): the conquest of Media (148) and Babylonia (141), the defeat of Antiochus VII (129) and the wars with the Saka in which Phraates II and Artabanus I fell, until Mithridates II\'s accession (124 BCE).',
           '自米特里达梯一世即位（前171年）起：征服米底（前148年）与巴比伦尼亚（前141年），败安条克七世（前129年），与塞种人交战而弗拉特斯二世、阿尔达班一世相继阵亡，至米特里达梯二世即位（前124年）止。'),
         P(-124, -90, 'Mithridates II', '米特里达梯二世',
           'From Mithridates II\'s accession (124 BCE): the Saka subdued, Armenia and the Mesopotamian kingdoms made vassals, the title king of kings and the first treaty with Rome (96), until Orodes I\'s accession (90 BCE).',
           '自米特里达梯二世即位（前124年）起：降服塞种，以亚美尼亚与美索不达米亚诸国为附庸，称万王之王，与罗马首订约（前96年），至奥罗德斯一世即位（前90年）止。'),
         P(-90, -57, 'Orodes I to Phraates III', '奥罗德斯一世至弗拉特斯三世',
           'From Orodes I\'s accession (90 BCE): rival kings, Sinatruces\' return with the Saka, Tigranes II\'s conquests at Parthia\'s expense and Phraates III\'s dealings with Pompey, until his murder (57 BCE).',
           '自奥罗德斯一世即位（前90年）起：诸王对立，西纳特鲁西斯借塞种复位，提格兰二世侵夺帕提亚之地，弗拉特斯三世与庞培交涉，至其遇害（前57年）止。'),
         P(-57, -2, 'Orodes II and Phraates IV', '奥罗德斯二世与弗拉特斯四世',
           'From the accession of Orodes II and Mithridates IV (57 BCE): Carrhae (53), the invasion of Syria (40), Antony\'s defeat (36) and Augustus\' settlement (20), until Phraates V\'s accession (2 BCE).',
           '自奥罗德斯二世与米特里达梯四世即位（前57年）起：卡莱之战（前53年），入侵叙利亚（前40年），败安东尼（前36年）与奥古斯都之协议（前20年），至弗拉特斯五世即位（前2年）止。'),
         P(-2, 51, 'Phraates V to Vonones II', '弗拉特斯五世至沃诺内斯二世',
           'From Phraates V\'s and Musa\'s accession (2 BCE): Roman-raised pretenders, Artabanus II\'s long reign and the war of Vardanes I and Gotarzes II, until Vologases I\'s accession (51 CE).',
           '自弗拉特斯五世与穆萨即位（前2年）起：罗马所养之觊觎者，阿尔达班二世长期在位，瓦尔达尼斯一世与古达尔兹二世之争，至沃洛加西斯一世即位（51年）止。'),
         P(51, 147, 'Vologases I to Vologases III', '沃洛加西斯一世至三世',
           'From Vologases I\'s accession (51 CE): the Armenian war and the settlement of Rhandeia (63), the long reign of Pacorus II, Trajan\'s capture of Ctesiphon (116) and the rival kings, until Vologases IV\'s accession (147).',
           '自沃洛加西斯一世即位（51年）起：亚美尼亚战争与兰代亚协议（63年），帕科鲁斯二世长期在位，图拉真攻取泰西封（116年）与诸对立之王，至沃洛加西斯四世即位（147年）止。'),
         P(147, 224, 'Vologases IV to Artabanus IV', '沃洛加西斯四世至阿尔达班四世',
           'From Vologases IV\'s accession (147 CE): the war with Lucius Verus and the sack of Ctesiphon (165), Severus\' sack (198), the war of Vologases VI and Artabanus IV, until Hormozdgan (224).',
           '自沃洛加西斯四世即位（147年）起：与卢西乌斯·维鲁斯之战及泰西封被劫（165年），塞维鲁之劫掠（198年），沃洛加西斯六世与阿尔达班四世之争，至霍尔木兹甘之战（224年）止。')],
   src='enwiki;' + LARS)

# Hasmonean Kingdom (P00133; D4)
HA_EN = ('The Jewish state of the Hasmonean house in Judea. Starts in 142 BCE, when Demetrius II freed Judea from tribute and Simon, Jonathan\'s brother, became high priest, commander and '
         'ethnarch, confirmed as hereditary by the Great Assembly (140); the documents of Judea were dated by his years ("the yoke of the Gentiles was removed", 1 Maccabees 13.41). '
         'Nominal start: 167 BCE (the Maccabean revolt; Judas and Jonathan, leaders of the revolt and from 152 Seleucid-appointed high priests). Antiochus VII besieged Jerusalem and made '
         'Judea tributary again (134–129); John Hyrcanus conquered Idumea and Samaria; Aristobulus I took the royal title (104); Alexander Jannaeus held almost all Palestine. The civil war '
         'of Hyrcanus II and Aristobulus II brought in Pompey, who took Jerusalem (63) and left Hyrcanus II high priest without the royal title under Roman control. '
         + ('Ends the first span in 63 BCE. ' if A4 else 'Ends in 63 BCE. Nominal end: 37 BCE (Antigonus II, king with Parthian backing 40–37, recorded; S193 D4 b). ')
         + T_A[0] + 'the coins of John Hyrcanus I and Alexander Jannaeus and 1 Maccabees (written c. 100 BCE).')
HA_ZH = ('犹太之哈斯蒙尼家犹太国家。以前142年为始：时德米特里二世免犹太之贡，约拿单之兄西门为大祭司、统帅与族长，大会议确认其世袭（前140年）；犹太文书以其年纪年（“外邦人之轭除去了”，《马加比一书》13:41）。'
         '名义起始：前167年（马加比起义；起义领袖犹大与约拿单，约拿单自前152年为塞琉古所任之大祭司）。安条克七世围耶路撒冷，复使犹太纳贡（前134—前129年）；约翰·许尔堪征服以土买与撒马利亚；阿里斯托布鲁斯一世称王（前104年）；亚历山大·雅内乌斯据巴勒斯坦几乎全境。'
         '许尔堪二世与阿里斯托布鲁斯二世之内战引来庞培，其取耶路撒冷（前63年），使许尔堪二世为大祭司而去王号，受罗马控制。'
         + ('第一存续区间于前63年终止。' if A4 else '前63年终止。名义终止：前37年（安提柯二世，前40—前37年借帕提亚之力称王，已记录；S193 D4 b）。')
         + T_A[1] + '约翰·许尔堪一世与亚历山大·雅内乌斯之钱币及《马加比一书》（约前100年成书）。')
HA2_EN = ('After a gap (63–40 BCE: Roman rule; Hyrcanus II as high priest and, from 47, ethnarch under Roman control, recorded i2_t2), the Parthian invasion of Syria put Antigonus II '
          'Mattathias, son of Aristobulus II, on the throne in Jerusalem as king and high priest (40): a prince of the house, so the foreign backing is investiture, with the same title '
          'after 23 years (§3.3; S193 D4 a). Ends in 37 BCE, when Herod and Sosius took Jerusalem and Antony had Antigonus executed.')
HA2_ZH = ('经中断（前63—前40年：罗马统治；许尔堪二世为大祭司，自前47年为族长，受罗马控制，记为i2_t2）后，帕提亚入侵叙利亚，立阿里斯托布鲁斯二世之子安提柯二世·马塔提亚斯于耶路撒冷为王兼大祭司（前40年）：'
          '王室成员，故外力扶持属授封，同一称号于23年后恢复（§3.3；S193 D4 a）。前37年希律与索西乌斯取耶路撒冷，安东尼处死安提柯而终。')
d.set_polity(HAS, enwiki='Hasmonean Judea', wikidata='Q10359001', founder_en='Simon Thassi', founder_zh='西门·塔西', present_day_codes='ISR;PSE;JOR', source=W + ';' + LHAS)
SPN(HAS, 1, 'enwiki;' + LHAS + ';' + JEH, HA_EN, HA_ZH, start=-142, end=-63, start_precision='exact', end_precision='exact')
HA_PH = [P(-142, -104, 'Simon and John Hyrcanus I', '西门与约翰·许尔堪一世',
           'From Simon\'s high priesthood and freedom from tribute (142 BCE): the hereditary office (140), Antiochus VII\'s siege (134–132), John Hyrcanus\' conquests of Idumea and Samaria, until Aristobulus I\'s accession (104 BCE).',
           '自西门任大祭司并免贡（前142年）起：职位世袭（前140年），安条克七世围城（前134—前132年），约翰·许尔堪征服以土买与撒马利亚，至阿里斯托布鲁斯一世即位（前104年）止。'),
         P(-104, -76, 'Aristobulus I and Alexander Jannaeus', '阿里斯托布鲁斯一世与亚历山大·雅内乌斯',
           'From Aristobulus I\'s accession and royal title (104 BCE): the conquest of Galilee, Alexander Jannaeus\' wars on the coast and in Transjordan and the civil war with the Pharisees, until his death (76 BCE).',
           '自阿里斯托布鲁斯一世即位并称王（前104年）起：征服加利利，亚历山大·雅内乌斯于沿海与外约旦之战及与法利赛人之内战，至其卒（前76年）止。'),
         P(-76, -63, 'Salome Alexandra to Aristobulus II', '莎乐美·亚历山德拉至阿里斯托布鲁斯二世',
           'From Salome Alexandra\'s accession (76 BCE): the Pharisees in favour, the war of her sons Hyrcanus II and Aristobulus II, until Pompey took Jerusalem (63 BCE).',
           '自莎乐美·亚历山德拉即位（前76年）起：法利赛人得势，其子许尔堪二世与阿里斯托布鲁斯二世之争，至庞培取耶路撒冷（前63年）止。')]
if A4:
    d.add_span(HAS, start=-40, end=-37, start_precision='exact', end_precision='exact', certainty='probable', source='enwiki;' + JEH,
               phase=dict(name_en='Antigonus II', name_zh='安提柯二世'), note_en=HA2_EN, note_zh=HA2_ZH)
    HA_PH.append(P(-40, -37, 'Antigonus II', '安提柯二世',
                   'The whole second span: from Antigonus II\'s enthronement with Parthian help (40 BCE): Herod\'s war with Roman support, until the fall of Jerusalem (37 BCE).',
                   '第二存续区间全部：自安提柯二世借帕提亚之助即位（前40年）起：希律借罗马之助征战，至耶路撒冷陷落（前37年）止。'))
rp(HAS, HA_PH, src='enwiki;' + LHAS)

# Kingdom of Hatra (P00131)
HT_EN = ('The Arab kingdom of Hatra (Araba) in the Jazira, under Parthian suzerainty. Starts c. 100 CE: the city was the seat of a local dynasty from the 1st century (Iranica) and the '
         'earliest records that name Hatra are of the late 1st century; the lords (mry\') Worod and Ma\'nu, whose years are unknown, are named here and not entered (A.2). Hatra withstood '
         'Trajan (117) and Septimius Severus (198/199); its rulers took the title "king of the Arabs" (mlk\') c. 176. After 230 it allied with Rome against the Sasanians, with a Roman '
         'garrison by agreement (235; not T2). Ends in 241 CE, when Shapur I took and destroyed the city. ' + PV[0] + T_A[0] + 'the Hatran inscriptions (about 500, dated from the 2nd century).')
HT_ZH = ('贾兹拉之阿拉伯哈特拉王国（阿拉巴），奉帕提亚为宗主。以约100年为始：该城自1世纪为地方王朝之驻地（伊朗百科全书），载哈特拉之最早记录属1世纪末；年代不明之领主（mry\'）沃罗德与马努列名于此而不入表（A.2）。'
         '哈特拉拒图拉真（117年）与塞普蒂米乌斯·塞维鲁（198/199年）；约176年其统治者称“阿拉伯人之王”（mlk\'）。230年后与罗马结盟抗萨珊，依约驻有罗马守军（235年；非T2）。241年沙普尔一世攻陷并毁其城而终。'
         + PV[1] + T_A[1] + '哈特拉铭文（约五百件，2世纪起有纪年）。')
d.set_polity(HAT, enwiki='Kingdom of Hatra', wikidata='Q6412538', founder_en='', founder_zh='', source=W + ';' + IRHA)
SPN(HAT, 1, 'enwiki;' + IRHA, HT_EN, HT_ZH, start=100, end=241, start_precision='circa', end_precision='exact', certainty='disputed')
rp(HAT, [P(100, 176, 'The lords of Hatra', '哈特拉诸领主',
           'From the earliest records of the dynasty (c. 100 CE): the lords (mry\') Nashrihab and Nasru, Trajan\'s failed siege (117), until Sanatruq I\'s royal title (c. 176).',
           '自王朝之最早记录（约100年）起：领主（mry\'）纳什里哈布与纳斯鲁，图拉真围城失败（117年），至萨纳特鲁克一世称王（约176年）止。'),
         P(176, 241, 'Kings of the Arabs', '阿拉伯人之王',
           'From Sanatruq I\'s royal title (c. 176 CE): Abdsamiya and Severus\' two sieges (193, 198/199), Sanatruq II, Ardashir I\'s failed siege and the Roman alliance, until Shapur I\'s conquest (241).',
           '自萨纳特鲁克一世称王（约176年）起：阿卜萨米亚与塞维鲁两度围城（193、198/199年），萨纳特鲁克二世，阿尔达希尔一世围城失败与罗马结盟，至沙普尔一世征服（241年）止。')],
   src='enwiki;' + IRHA)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
LEG_RIDS = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEG}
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
def FL(pid, en, zh, y, x_en='', x_zh='', cert='disputed', src=W, alt_en='', alt_zh='', rid=None, title='title.king', role='monarch', y2=None, lst=('enwiki', '英文维基')):
    return R(pid, rid, en, zh, y, y if y2 is None else y2, sp='floruit', ep='floruit', cert=cert, x_en=x_en, x_zh=x_zh, src=src, alt_en=alt_en, alt_zh=alt_zh, title=title, role=role, lst=lst)
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); DROP.add(rid)
EX = dict(sp='exact', ep='exact', cert='certain')
DY = 'title.dynast'

# --- Bithynia (enwiki "List of rulers of Bithynia"; Memnon via DGRB; attalus.org)
SB = 'enwiki;' + DGRN
LB = ('enwiki "List of rulers of Bithynia"; Memnon', '英文维基“比提尼亚统治者列表”；门农')
if A1:
    R(BIT, None, 'Bas', '巴斯', -376, -326, DY, cert='disputed', src=SB, lst=LB, x_en='son of Boteiras; reigned 50 years (Memnon); defeated Alexander\'s general Calas', x_zh='波特伊拉斯之子；在位五十年（门农）；败亚历山大之将卡拉斯')
R(BIT, 'R023703', 'Zipoetes I', '齐波伊特斯一世', -326 if A1 else -297, -278, sp='circa' if A1 else 'exact', ep='exact', cert='probable', src=SB + ';' + ATB, lst=LB,
  x_en='prince from c. 326, king from 297 (the Bithynian era)', x_zh='约前326年起为王侯，前297年称王（比提尼亚纪元）')
R(BIT, None, 'Zipoetes II', '齐波伊特斯二世', -278, -276, role='rival_claimant', cert='probable', src=SB, lst=LB, x_en='younger son of Zipoetes I, held part of Bithynia until Nicomedes I killed him', x_zh='齐波伊特斯一世之幼子，据比提尼亚一部，为尼科美德一世所杀')
R(BIT, 'R023704', 'Nicomedes I', '尼科美德一世', -278, -255, ep='circa', sp='exact', cert='probable', src=SB, lst=LB, x_en='founded Nicomedia (c. 264)', x_zh='建尼科米底亚（约前264年）')
R(BIT, 'R023705', 'Ziaelas', '齐埃拉斯', -254, -228, cert='probable', src=W, lst=LB, x_en='won the throne from his half-brothers with Galatian help; Etazeta\'s regency (255–254) is noted', x_zh='借加拉太人之助自其异母兄弟手中夺得王位；埃塔泽塔摄政（前255—前254年）附记')
R(BIT, 'R023706', 'Prusias I', '普鲁西亚斯一世', -228, -182, cert='probable', src=W, lst=LB, alt_en='Prusias Cholus', alt_zh='跛子普鲁西亚斯')
R(BIT, 'R023707', 'Prusias II', '普鲁西亚斯二世', -182, -149, cert='probable', src=W, lst=LB, alt_en='Prusias Cynegus', alt_zh='猎人普鲁西亚斯', x_en='overthrown and killed by his son', x_zh='为其子推翻并杀')
R(BIT, 'R023708', 'Nicomedes II', '尼科美德二世', -149, -127, sp='exact', cert='probable', src=W, lst=LB, alt_en='Nicomedes Epiphanes', alt_zh='显赫者尼科美德')
R(BIT, 'R023709', 'Nicomedes III', '尼科美德三世', -127, -94, cert='probable', src=W, lst=LB, alt_en='Nicomedes Euergetes', alt_zh='施惠者尼科美德')
R(BIT, 'R023710', 'Nicomedes IV', '尼科美德四世', -94, -88, ep='exact', cert='probable', src=W + ';' + ATB, lst=LB, alt_en='Nicomedes Philopator', alt_zh='爱父者尼科美德',
  x_en='first reign; driven out by Mithridates VI in 90 (restored 89) and 88', x_zh='第一次在位；前90年（前89年复位）与前88年为米特里达梯六世所逐')
R(BIT, None, 'Socrates Chrestus', '苏格拉底·克瑞斯图斯', -90, -89, role='rival_claimant', cert='probable', src=W + ';' + ATB, lst=LB, x_en='half-brother of Nicomedes IV, set up by Mithridates VI', x_zh='尼科美德四世之异母兄弟，米特里达梯六世所立')
R(BIT, 'R023711', 'Nicomedes IV', '尼科美德四世', -85, -74, **EX, src=W + ';' + ATB, lst=LB, x_en='restored by the peace of Dardanus; left his kingdom to Rome', x_zh='依达达诺斯和约复位；遗国于罗马')

# --- Pergamon (enwiki "Kingdom of Pergamon"; Livius "Attalids")
SPg = 'enwiki;' + LATT
LP = ('enwiki "Kingdom of Pergamon"; Livius', '英文维基“帕加马王国”；Livius')
R(PER, 'R002702', 'Philetaerus', '菲莱泰罗斯', -282, -263, DY, sp='exact', ep='exact', cert='probable', src=SPg, lst=LP, x_en='dynast of Pergamon under nominal Seleucid suzerainty', x_zh='名奉塞琉古之帕加马王侯')
R(PER, 'R002703', 'Eumenes I', '欧迈尼斯一世', -263, -241, DY, sp='exact', ep='exact', cert='probable', src=SPg, lst=LP, x_en='nephew and adopted son of Philetaerus', x_zh='菲莱泰罗斯之侄与养子')
R(PER, 'R002704', 'Attalus I', '阿塔罗斯一世', -241, -197, **EX, src=SPg, lst=LP, alt_en='Attalus Soter', alt_zh='救主阿塔罗斯', x_en='took the royal title after his victory over the Galatians (c. 238)', x_zh='败加拉太人后称王（约前238年）')
R(PER, 'R002705', 'Eumenes II', '欧迈尼斯二世', -197, -159, **EX, src=SPg, lst=LP, alt_en='Eumenes Soter', alt_zh='救主欧迈尼斯')
R(PER, 'R002706', 'Attalus II', '阿塔罗斯二世', -159, -138, sp='exact', ep='exact', cert='probable', src=SPg, lst=LP, alt_en='Attalus Philadelphus', alt_zh='爱兄者阿塔罗斯', x_en='co-regent with Eumenes II from c. 160', x_zh='约前160年起与欧迈尼斯二世共摄')
R(PER, 'R002707', 'Attalus III', '阿塔罗斯三世', -138, -133, **EX, src=SPg, lst=LP, alt_en='Attalus Philometor', alt_zh='爱母者阿塔罗斯', x_en='bequeathed the kingdom to Rome', x_zh='遗国于罗马')
if A3:
    R(PER, 'R002708', 'Aristonicus', '阿里斯东尼科斯', -133, -129, role='rival_claimant', sp='exact', ep='exact', cert='probable', src=SPg, lst=LP, alt_en='Eumenes III', alt_zh='欧迈尼斯三世',
      x_en='claimed to be an illegitimate son of Eumenes II; held part of the kingdom against Rome until captured by Perperna', x_zh='自称欧迈尼斯二世之庶子；据王国一部抗罗马，至为佩尔佩尔纳所擒')
else:
    DEL('R002708', 'Aristonicus\' rising is recorded non_polity; the kingdom ends with the bequest of 133 (S193 D3 b)')

# --- Pontus (enwiki "List of monarchs of Pontus"; McGing; Livius)
SPo = 'enwiki;' + RHM
LPo = ('enwiki "List of monarchs of Pontus"', '英文维基“本都君主列表”')
R(PON, 'R002709', 'Mithridates I', '米特里达梯一世', PO_START, -266, sp='exact', ep='exact', cert='probable', src=SPo + ';' + LMP, lst=LPo, alt_en='Mithridates Ctistes', alt_zh='建国者米特里达梯',
  x_en='ruler at Cimiata from 302, king from 281 (McGing; Livius)', x_zh='前302年起据基米亚塔，前281年称王（麦金；Livius）')
R(PON, 'R002710', 'Ariobarzanes', '阿里奥巴尔扎尼斯', -266, -250, sp='exact', cert='probable', src=W, lst=LPo)
R(PON, 'R002711', 'Mithridates II', '米特里达梯二世', -250, -220, cert='probable', src=W, lst=LPo, x_en='married Laodice, sister of Seleucus II', x_zh='娶塞琉古二世之妹拉俄狄刻')
R(PON, 'R002712', 'Mithridates III', '米特里达梯三世', -220, -185, cert='disputed', src=W, lst=LPo, x_en='c. 220 – c. 185 (dates uncertain)', x_zh='约前220—约前185年（年代不确）')
R(PON, 'R002713', 'Pharnaces I', '法尔纳克一世', -185, -170, cert='probable', src=W, lst=LPo, x_en='took Sinope (183) and made it the capital', x_zh='取锡诺普（前183年）并定为都城')
R(PON, 'R002714', 'Mithridates IV', '米特里达梯四世', -170, -150, cert='probable', src=W, lst=LPo, alt_en='Mithridates Philopator Philadelphus', alt_zh='爱父爱姊者米特里达梯')
R(PON, 'R002715', 'Laodice', '拉俄狄刻', -170, -150, 'title.queen', cert='probable', src=W, lst=LPo, x_en='sister-wife and co-ruler of Mithridates IV', x_zh='米特里达梯四世之姊妹兼妻与共治者')
R(PON, 'R002716', 'Mithridates V', '米特里达梯五世', -150, -120, ep='exact', cert='probable', src=W + ';livius_mithridates_v', lst=LPo, alt_en='Mithridates Euergetes', alt_zh='施惠者米特里达梯',
  x_en='c. 150 (Livius: 152/151) – 120; murdered at Sinope', x_zh='约前150年（Livius：前152/151年）—前120年；遇刺于锡诺普')
R(PON, 'R002717', 'Mithridates VI', '米特里达梯六世', -120, -63, **EX, src=W, lst=LPo, alt_en='Mithridates Eupator', alt_zh='米特里达梯大帝')
R(PON, None, 'Laodice VI', '拉俄狄刻六世', -120, -116, 'title.queen_regent', role='regent', cert='probable', src=W, lst=('enwiki "Laodice VI"', '英文维基“拉俄狄刻六世”'),
  x_en='widow of Mithridates V, regent for her young sons until Mithridates VI imprisoned her', x_zh='米特里达梯五世之遗孀，为幼子摄政，至米特里达梯六世囚之')
R(PON, None, 'Mithridates Chrestus', '米特里达梯·克瑞斯图斯', -120, -115, cert='probable', src=W, lst=('enwiki "Mithridates Chrestus"', '英文维基“米特里达梯·克瑞斯图斯”'),
  x_en='younger son of Mithridates V, co-king with his brother until killed by him', x_zh='米特里达梯五世之幼子，与其兄共为王，为其兄所杀')

# --- Parthia (enwiki "List of monarchs of Parthia", Sellwood's dates; Livius after Assar)
SPa = 'enwiki;' + LARS
LPa = ('enwiki "List of monarchs of Parthia" (Sellwood)', '英文维基“帕提亚君主列表”（塞尔伍德）')
SH = 'title.shahanshah'
K = 'title.king'
for rid, en, zh, s, e, t, kw in [
        ('R002740', 'Arsaces I', '阿尔沙克一世', -247, -211, K, dict(x_en='Assar: 247–217', x_zh='阿萨尔：前247—前217年')),
        ('R002741', 'Arsaces II', '阿尔沙克二世', -211, -191, K, dict(x_en='Assar: 211–185', x_zh='阿萨尔：前211—前185年')),
        ('R002742', 'Priapatius', '弗里阿帕提乌斯', -191, -176, K, dict(x_en='Assar: 185–170', x_zh='阿萨尔：前185—前170年')),
        ('R002743', 'Phraates I', '弗拉特斯一世', -176, -171, K, dict(x_en='Assar: 168–164', x_zh='阿萨尔：前168—前164年')),
        ('R002744', 'Mithridates I', '米特里达梯一世', -171, -132, SH, dict(x_en='called king of kings in the Babylonian records; Assar: 164–132', x_zh='巴比伦记载称万王之王；阿萨尔：前164—前132年')),
        ('R002745', 'Phraates II', '弗拉特斯二世', -132, -127, K, dict(x_en='first under the regency of his mother Rinnu; fell against the Saka', x_zh='初由其母林努摄政；与塞种作战阵亡')),
        ('R002746', 'Artabanus I', '阿尔达班一世', -127, -124, K, dict(x_en='fell against the Tochari', x_zh='与吐火罗人作战阵亡')),
        ('R002747', 'Mithridates II', '米特里达梯二世', -124, -91, SH, dict(x_en='took the title king of kings; Assar: 121–91', x_zh='称万王之王；阿萨尔：前121—前91年')),
        ('R002748', 'Gotarzes I', '古达尔兹一世', -95, -90, SH, dict(cert='disputed', x_en='perhaps a rival king; dates and genealogy disputed', x_zh='或为对立之王；年代与世系有争议')),
        ('R002749', 'Orodes I', '奥罗德斯一世', -90, -80, SH, dict(cert='disputed', x_en='Assar: 80–75', x_zh='阿萨尔：前80—前75年')),
        ('R002750', 'Sinatruces', '西纳特鲁西斯', -77, -70, SH, dict(cert='disputed', x_en='returned with Saka help; Sellwood 75, Daryaee 77–70, Dąbrowa 88/87–71/70', x_zh='借塞种之助复位；塞尔伍德前75年，达利耶前77—前70年，东布罗瓦前88/87—前71/70年')),
        ('R002751', 'Phraates III', '弗拉特斯三世', -70, -57, SH, dict(x_en='murdered by his sons', x_zh='为其子所杀')),
        ('R002752', 'Mithridates IV', '米特里达梯四世', -57, -54, SH, dict(x_en='expelled by his brother Orodes II, besieged in Seleucia and executed', x_zh='为其弟奥罗德斯二世所逐，困于塞琉西亚而被处死')),
        ('R002753', 'Orodes II', '奥罗德斯二世', -57, -38, SH, dict(x_en='victor of Carrhae (53)', x_zh='卡莱之战胜者（前53年）')),
        ('R002754', 'Phraates IV', '弗拉特斯四世', -38, -2, SH, dict(x_en='38 BCE – 3/2 BCE', x_zh='前38—前3/2年')),
        ('R002755', 'Phraates V', '弗拉特斯五世', -2, 4, SH, dict(alt_en='Phraataces', alt_zh='弗拉塔克斯', x_en='with his mother Musa; driven out by the nobles', x_zh='与其母穆萨共治；为贵族所逐')),
        ('R002756', 'Musa', '穆萨', -2, 4, 'title.queen', dict(x_en='formerly a slave sent by Augustus; queen with her son', x_zh='原为奥古斯都所赠之女奴；与其子共为君')),
        ('R002757', 'Orodes III', '奥罗德斯三世', 6, 6, SH, dict(cert='disputed', x_en='of uncertain lineage; killed by the nobles (Dąbrowa: 4–6)', x_zh='世系不明；为贵族所杀（东布罗瓦：4—6年）')),
        ('R002758', 'Vonones I', '沃诺内斯一世', 8, 12, SH, dict(x_en='son of Phraates IV, sent from Rome; driven out by Artabanus II', x_zh='弗拉特斯四世之子，自罗马遣回；为阿尔达班二世所逐')),
        ('R002759', 'Artabanus II', '阿尔达班二世', 10, 38, SH, dict(x_en='Assar: 11/12–39', x_zh='阿萨尔：11/12—39年')),
        ('R002760', 'Vardanes I', '瓦尔达尼斯一世', 40, 47, SH, dict(x_en='fought his brother Gotarzes II for the throne', x_zh='与其兄弟古达尔兹二世争位')),
        ('R002761', 'Gotarzes II', '古达尔兹二世', 40, 51, SH, dict()),
        ('R002763', 'Vonones II', '沃诺内斯二世', 51, 51, SH, dict(x_en='king of Atropatene, reigned a few months', x_zh='阿特罗帕特尼王，在位数月')),
        ('R002762', 'Vologases I', '沃洛加西斯一世', 51, 79, SH, dict(x_en='Sellwood 50–79, Daryaee 51–78; the Rhandeia settlement (63)', x_zh='塞尔伍德50—79年，达利耶51—78年；兰代亚协议（63年）')),
        ('R002764', 'Pacorus II', '帕科鲁斯二世', 78, 110, SH, dict(x_en='Sellwood 75–110, Daryaee 78–105', x_zh='塞尔伍德75—110年，达利耶78—105年')),
        ('R002765', 'Vologases III', '沃洛加西斯三世', 110, 147, SH, dict(x_en='Sellwood 105–147, Dąbrowa 110–147', x_zh='塞尔伍德105—147年，东布罗瓦110—147年')),
        ('R002766', 'Vologases IV', '沃洛加西斯四世', 147, 191, SH, dict(x_en='son of Mithridates V; war with Lucius Verus (161–166)', x_zh='米特里达梯五世之子；与卢西乌斯·维鲁斯交战（161—166年）')),
        ('R002767', 'Vologases V', '沃洛加西斯五世', 191, 208, SH, dict()),
        ('R002768', 'Vologases VI', '沃洛加西斯六世', 208, 224, SH, dict(x_en='fought his brother Artabanus IV; his coins at Seleucia run to c. 228', x_zh='与其弟阿尔达班四世相争；其于塞琉西亚之钱币延至约228年')),
        ('R002769', 'Artabanus IV', '阿尔达班四世', 216, 224, SH, dict(ep='exact', x_en='killed by Ardashir I at Hormozdgan (Livius: 214–224)', x_zh='于霍尔木兹甘为阿尔达希尔一世所杀（Livius：214—224年）'))]:
    kw = dict(kw); kw.setdefault('cert', 'probable')
    R(PAR, rid, en, zh, s, e, t, src=SPa, lst=LPa, **kw)
for en, zh, s, e, xe, xz in [
        ('Tiridates II', '提里达特斯二世', -29, -27, 'held Ctesiphon against Phraates IV with Roman backing; of uncertain lineage', '借罗马之助据泰西封抗弗拉特斯四世；世系不明'),
        ('Tiridates III', '提里达特斯三世', 35, 36, 'grandson of Phraates IV, crowned at Ctesiphon by the nobles with Roman support', '弗拉特斯四世之孙，贵族借罗马之助于泰西封拥立'),
        ('Meherdates', '梅赫达特斯', 49, 50, 'son of Vonones I, sent from Rome against Gotarzes II', '沃诺内斯一世之子，自罗马遣来抗古达尔兹二世'),
        ('Vardanes II', '瓦尔达尼斯二世', 55, 58, 'son of Vardanes I, revolted against Vologases I at Seleucia', '瓦尔达尼斯一世之子，于塞琉西亚叛沃洛加西斯一世'),
        ('Vologases II', '沃洛加西斯二世', 77, 80, 'son of Vologases I, rival of Pacorus II (existence disputed)', '沃洛加西斯一世之子，帕科鲁斯二世之对手（是否存在有争议）'),
        ('Artabanus III', '阿尔达班三世', 80, 82, 'rival of Pacorus II; sheltered a false Nero', '帕科鲁斯二世之对手；庇护伪尼禄'),
        ('Osroes I', '奥斯罗伊斯一世', 109, 129, 'son of Pacorus II, held the west against Vologases III', '帕科鲁斯二世之子，据西部抗沃洛加西斯三世'),
        ('Parthamaspates', '帕尔塔马斯帕特斯', 116, 117, 'son of Osroes I, crowned at Ctesiphon by Trajan and soon expelled', '奥斯罗伊斯一世之子，图拉真于泰西封立之，旋被逐'),
        ('Mithridates V', '米特里达梯五世', 129, 140, 'rival of Vologases III, father of Vologases IV', '沃洛加西斯三世之对手，沃洛加西斯四世之父'),
        ('Osroes II', '奥斯罗伊斯二世', 190, 190, 'rival of Vologases IV (Assar: 190–208)', '沃洛加西斯四世之对手（阿萨尔：190—208年）')]:
    R(PAR, None, en, zh, s, e, SH, role='rival_claimant', cert='disputed' if en in ('Vologases II', 'Osroes II', 'Tiridates II') else 'probable', src=SPa, lst=LPa, x_en=xe, x_zh=xz)

# --- Hasmoneans (Livius "Hasmonaeans"; Jewish Encyclopedia)
SHs = 'enwiki;' + LHAS
LH = ('enwiki "Hasmonean dynasty"; Livius', '英文维基“哈斯蒙尼王朝”；Livius')
R(HAS, 'R002919', 'Simon Thassi', '西门·塔西', -142, -135, 'title.ethnarch', sp='exact', ep='circa', cert='probable', src=SHs, lst=LH, alt_en='Simon Maccabaeus', alt_zh='西门·马加比',
  x_en='high priest, commander and ethnarch; murdered by his son-in-law Ptolemy (135/134)', x_zh='大祭司、统帅与族长；为其女婿托勒密所杀（前135/134年）')
R(HAS, 'R002920', 'John Hyrcanus I', '约翰·许尔堪一世', -135, -104, 'title.high_priest', cert='probable', src=SHs, lst=LH, x_en='high priest and ethnarch; coins "Yehohanan the high priest"', x_zh='大祭司兼族长；钱币作“大祭司约哈难”')
R(HAS, 'R002921', 'Aristobulus I', '阿里斯托布鲁斯一世', -104, -103, **EX, src=SHs, lst=LH, x_en='the first Hasmonean to take the royal title', x_zh='首位称王之哈斯蒙尼人')
R(HAS, 'R002922', 'Alexander Jannaeus', '亚历山大·雅内乌斯', -103, -76, **EX, src=SHs, lst=LH)
R(HAS, 'R002923', 'Salome Alexandra', '莎乐美·亚历山德拉', -76, -67, 'title.queen', **EX, src=SHs, lst=LH)
R(HAS, 'R002924', 'Hyrcanus II', '许尔堪二世', -67, -66, sp='exact', ep='exact', cert='probable', src=SHs, lst=LH, x_en='king for three months, then gave way to his brother; high priest under Rome 63–40', x_zh='为王三月，后让位于其弟；前63—前40年在罗马治下为大祭司')
R(HAS, 'R002925', 'Aristobulus II', '阿里斯托布鲁斯二世', -66, -63, sp='exact', ep='exact', cert='probable', src=SHs, lst=LH, x_en='Livius: 67–63; taken to Rome by Pompey', x_zh='Livius：前67—前63年；为庞培押至罗马')
if A4:
    R(HAS, None, 'Antigonus II Mattathias', '安提柯二世·马塔提亚斯', -40, -37, **EX, src='enwiki;' + JEH, lst=LH, x_en='son of Aristobulus II, king and high priest, set up with Parthian help; executed at Antioch by Antony\'s order', x_zh='阿里斯托布鲁斯二世之子，王兼大祭司，借帕提亚之助即位；奉安东尼之命于安条克被处死')

# --- Hatra (enwiki "Hatra"; Iranica)
SHt = 'enwiki;' + IRHA
LHt = ('enwiki "Hatra" (list of rulers)', '英文维基“哈特拉”（统治者列表）')
FL(HAT, 'Nashrihab', '纳什里哈布', 128, y2=138, rid='R002913', title='title.marya', cert='probable', src=SHt, lst=LHt, x_en='lord (mry\'), inscriptions of 128/129–137/138', x_zh='领主（mry\'），铭文纪年128/129—137/138年')
FL(HAT, 'Naṣru', '纳斯鲁', 138, y2=176, rid='R002914', title='title.marya', src=SHt, lst=LHt, alt_en='Nasru', alt_zh='纳斯鲁', x_en='lord (mry\'); the list gives 128/29–176/77; the father of Wolgash and Sanatruq I', x_zh='领主（mry\'）；列表作128/29—176/77年；沃尔加什与萨纳特鲁克一世之父')
FL(HAT, 'Wolgash I', '沃尔加什一世', 176, rid='R002916', src=SHt, lst=LHt, alt_en='Vologash', alt_zh='沃洛加什', x_en='lord and king, perhaps co-ruler with his brother Sanatruq I; undated', x_zh='领主兼王，或与其弟萨纳特鲁克一世共治；无纪年')
FL(HAT, 'Sanatruq I', '萨纳特鲁克一世', 176, y2=190, rid='R002915', src=SHt, lst=LHt, x_en='first "king of the Arabs" (inscription of 176/177); died before 192/193', x_zh='首位“阿拉伯人之王”（176/177年铭文）；卒于192/193年以前')
FL(HAT, 'Abdsamiya', '阿卜萨米亚', 192, y2=202, rid='R002917', cert='probable', src=SHt, lst=LHt, alt_en='Barsemias', alt_zh='巴尔塞米亚斯', x_en='inscriptions of 192/193–201/202; Herodian\'s Barsemias, ally of Pescennius Niger', x_zh='铭文纪年192/193—201/202年；即希罗狄安所载之巴尔塞米亚斯，佩斯切尼乌斯·尼格尔之盟友')
FL(HAT, 'Sanatruq II', '萨纳特鲁克二世', 207, y2=241, rid='R002918', src=SHt, lst=LHt, x_en='inscriptions of 207/208–229/230; Hatra fell to Shapur I in 241', x_zh='铭文纪年207/208—229/230年；241年哈特拉陷于沙普尔一世')

# --- Osroene (Segal, Iranica "Abgar"; enwiki "Osroene")
SO = 'enwiki;' + IRAB
LO = ('Iranica "Abgar" (Segal); enwiki "Osroene"', '伊朗百科全书“阿布加尔”（西格尔）；英文维基“奥斯若恩”')
for en, zh, s, e, kw in [
        ('Aryu', '阿里尤', -132, -127, {}), ('Abdu', '阿卜杜', -127, -120, dict(x_en='son of Maz\'ur', x_zh='马祖尔之子')), ('Fradasht', '弗拉达什特', -120, -115, dict(x_en='son of Gebar\'u', x_zh='格巴鲁之子')),
        ('Bakru I', '巴克鲁一世', -115, -112, dict(x_en='son of Fradasht', x_zh='弗拉达什特之子')), ('Bakru II', '巴克鲁二世', -112, -92, dict(x_en='son of Bakru I; ruled with Ma\'nu I (94) and Abgar I (94–92)', x_zh='巴克鲁一世之子；与马努一世（前94年）、阿布加尔一世（前94—前92年）共治')),
        ('Ma\'nu I', '马努一世', -94, -94, dict(x_en='co-ruler with Bakru II', x_zh='与巴克鲁二世共治')),
        ('Abgar I', '阿布加尔一世', -94, -68, dict(alt_en='Abgar Piqa', alt_zh='阿布加尔·皮卡', x_en='co-ruler from 94, alone from 92; ally of Tigranes (69)', x_zh='前94年起共治，前92年起独治；提格兰之盟友（前69年）')),
        ('Abgar II', '阿布加尔二世', -68, -53, dict(x_en='son of Abgar I; led Crassus to Carrhae', x_zh='阿布加尔一世之子；引克拉苏至卡莱')),
        ('Ma\'nu II', '马努二世', -52, -34, {}), ('Paqor', '帕科尔', -34, -29, {}), ('Abgar III', '阿布加尔三世', -29, -26, {}), ('Abgar IV', '阿布加尔四世', -26, -23, dict(alt_en='Abgar Sumaqa', alt_zh='阿布加尔·苏马卡')),
        ('Ma\'nu III', '马努三世', -23, -4, dict(alt_en='Ma\'nu Saflul', alt_zh='马努·萨夫卢勒')),
        ('Abgar V', '阿布加尔五世', -4, 7, dict(alt_en='Abgar Ukkama', alt_zh='阿布加尔·乌卡马', x_en='first reign; son of Ma\'nu', x_zh='第一次在位；马努之子')),
        ('Ma\'nu IV', '马努四世', 7, 13, dict(x_en='son of Ma\'nu', x_zh='马努之子')),
        ('Abgar V', '阿布加尔五世', 13, 50, dict(alt_en='Abgar Ukkama', alt_zh='阿布加尔·乌卡马', x_en='second reign; the king of the Abgar legend', x_zh='第二次在位；阿布加尔传说之王')),
        ('Ma\'nu V', '马努五世', 50, 57, dict(x_en='son of Abgar V', x_zh='阿布加尔五世之子')), ('Ma\'nu VI', '马努六世', 57, 71, dict(x_en='son of Abgar V', x_zh='阿布加尔五世之子')),
        ('Abgar VI', '阿布加尔六世', 71, 91, dict(x_en='son of Ma\'nu; followed by an interregnum (91–109)', x_zh='马努之子；其后空位（91—109年）')),
        ('Abgar VII', '阿布加尔七世', 109, 116, dict(x_en='son of Ezad; bought his throne from Parthia, received Trajan, then defected (116)', x_zh='埃扎德之子；向帕提亚买得王位，迎图拉真，后背盟（116年）')),
        ('Ma\'nu VII', '马努七世', 123, 139, dict(x_en='son of Ezad', x_zh='埃扎德之子')),
        ('Ma\'nu VIII', '马努八世', 139, 163, dict(x_en='first reign; replaced by Wa\'el, the Parthian appointee', x_zh='第一次在位；为帕提亚所立之瓦埃勒取代')),
        ('Ma\'nu VIII', '马努八世', 165, 177, dict(x_en='second reign; restored by the Romans', x_zh='第二次在位；罗马复立')),
        ('Abgar VIII', '阿布加尔八世', 177, 212, dict(alt_en='Abgar the Great', alt_zh='阿布加尔大王', x_en='son of Ma\'nu VIII', x_zh='马努八世之子')),
        ('Abgar IX', '阿布加尔九世', 212, 214, dict(alt_en='Abgar Severus', alt_zh='阿布加尔·塞维鲁', x_en='deposed by Caracalla', x_zh='为卡拉卡拉所废'))]:
    R(OSR, None, en, zh, s, e, sp='exact' if s >= 123 else 'circa', ep='exact' if s >= 109 else 'circa', cert='probable', src=SO, lst=LO, **kw)

# --- Adiabene (enwiki "List of kings of Adiabene"; Iranica; Josephus)
SA_ = 'enwiki;' + IRAD
LA_ = ('enwiki "List of kings of Adiabene"', '英文维基“阿迪亚贝内国王列表”')
FL(ADI, 'Artaxares', '阿尔塔克萨雷斯', -30, src=SA_, lst=LA_, x_en='named among the eastern kings who fled to Augustus (Res Gestae 32)', x_zh='列于投奔奥古斯都之东方诸王（《功业录》第32章）')
R(ADI, None, 'Izates I', '伊扎特斯一世', -30, -5, cert='disputed', src=SA_, lst=LA_, x_en='known only from Josephus as the father of Monobazus I', x_zh='仅见于约瑟夫斯，为莫诺巴佐斯一世之父')
R(ADI, None, 'Monobazus I', '莫诺巴佐斯一世', -5, 30, cert='probable', src=SA_, lst=LA_, alt_en='Monobaz Bazaios', alt_zh='莫诺巴兹·巴扎伊奥斯', x_en='husband of Queen Helena', x_zh='王后海伦娜之夫')
R(ADI, None, 'Izates II', '伊扎特斯二世', 30, 55, cert='probable', src=SA_ + ';' + ECIZ, lst=LA_, x_en='converted to Judaism; restored Artabanus II and received Nisibis (Judaica: c. 35–60)', x_zh='改宗犹太教；助阿尔达班二世复位而得尼西比斯（《犹太百科》：约35—60年）')
FL(ADI, 'Monobazus II', '莫诺巴佐斯二世', 55, y2=70, cert='probable', src=SA_, lst=LA_, x_en='brother of Izates II; repelled Tigranes VI (62)', x_zh='伊扎特斯二世之兄；击退提格兰六世（62年）')
FL(ADI, 'Meharaspes', '梅哈拉斯佩斯', 115, y2=116, cert='probable', src=SA_, lst=LA_, x_en='fought Trajan with Ma\'nu of Singara; the last king before the conquest', x_zh='与辛加拉之马努共抗图拉真；征服前之末王')

# --- Characene (enwiki "Characene", list after Schuol)
SC_ = 'enwiki;' + IRCH
LC_ = ('enwiki "Characene" (after Schuol)', '英文维基“查拉塞内”（据舒奥尔）')
R(CHA, None, 'Hyspaosines', '许斯帕奥西内斯', -141, -124, cert='probable', src=SC_, lst=LC_, alt_en='Aspasine', alt_zh='阿斯帕辛', x_en='Seleucid satrap who held the province on his own; king from before 127; took Babylon (127)', x_zh='自据其省之塞琉古总督；前127年前称王；取巴比伦（前127年）')
for en, zh, s, e, fl, kw in [
        ('Apodakos', '阿波达科斯', -110, -104, True, {}), ('Tiraios I', '提赖奥斯一世', -95, -90, False, {}), ('Bellaios', '贝拉伊奥斯', -85, None, True, {}),
        ('Tiraios II', '提赖奥斯二世', -79, -49, False, {}), ('Artabazos I', '阿尔塔巴佐斯一世', -49, -48, False, {}), ('Attambelos I', '阿塔姆贝洛斯一世', -47, -25, False, {}),
        ('Theonesios I', '特奥内西奥斯一世', -19, None, True, {}), ('Attambelos II', '阿塔姆贝洛斯二世', -17, 8, False, {}),
        ('Abinergaos I', '阿比内尔加奥斯一世', 10, 23, True, dict(x_en='coins of 10/11 and 22/23; host of Izates of Adiabene', x_zh='钱币纪年10/11与22/23年；阿迪亚贝内伊扎特斯之东道主')),
        ('Orabazes I', '奥拉巴泽斯一世', 19, None, True, {}), ('Attambelos III', '阿塔姆贝洛斯三世', 37, 44, False, {}), ('Theonesios II', '特奥内西奥斯二世', 46, None, True, {}),
        ('Theonesios III', '特奥内西奥斯三世', 52, None, True, {}), ('Attambelos IV', '阿塔姆贝洛斯四世', 54, 64, False, {}), ('Attambelos V', '阿塔姆贝洛斯五世', 64, 73, False, {}),
        ('Orabazes II', '奥拉巴泽斯二世', 73, 80, False, {}), ('Pakoros', '帕科罗斯', 80, 101, False, {}), ('Attambelos VI', '阿塔姆贝洛斯六世', 101, 105, False, {}),
        ('Theonesios IV', '特奥内西奥斯四世', 110, 112, False, {}),
        ('Attambelos VII', '阿塔姆贝洛斯七世', 113, 117, False, dict(x_en='submitted to Trajan (116)', x_zh='降于图拉真（116年）'))]:
    kw = dict(kw); kw.setdefault('x_en', 'from the coins'); kw.setdefault('x_zh', '据钱币')
    if fl:
        FL(CHA, en, zh, s, y2=e, cert='disputed', src=SC_, lst=LC_, **kw)
    else:
        R(CHA, None, en, zh, s, e, cert='disputed', src=SC_, lst=LC_, **kw)
FL(CHA, 'Hippokrates', '希波克拉特斯', -81, role='rival_claimant', src=SC_, lst=LC_, x_en='possible usurper, coins as "Autokrator Nikephoros"', x_zh='或为篡位者，钱币称“自主者·胜利者”')

# --- Elymais (enwiki "Elymais"; Iranica)
SE_ = 'enwiki;' + IREL
LE_ = ('enwiki "Elymais" (list of kings)', '英文维基“埃利迈斯”（国王列表）')
FL(EL1, 'Kamnaskires I', '卡姆纳斯基雷斯一世', -147, alt_en='Kamnaskires Soter', alt_zh='救主卡姆纳斯基雷斯', src=SE_, lst=LE_, x_en='took Susa c. 147 (Le Rider)', x_zh='约前147年取苏萨（勒里德）')
R(EL1, None, 'Kamnaskires II', '卡姆纳斯基雷斯二世', -147, -139, cert='disputed', src=SE_, lst=LE_, alt_en='Kamnaskires Nikephoros', alt_zh='胜利者卡姆纳斯基雷斯')
R(EL1, None, 'Okkonapses', '奥科纳普塞斯', -139, -137, cert='disputed', src=SE_, lst=LE_, x_en='king against the Parthians (Rezakhani places him in 188–187)', x_zh='抗帕提亚之王（雷扎哈尼定于前188—前187年）')
R(EL1, None, 'Tigraios', '提格赖奥斯', -137, -132, cert='disputed', src=SE_, lst=LE_, x_en='coins as king; defeated by the Parthians', x_zh='以王号铸币；为帕提亚所败')
R(ELY, None, 'Kamnaskires III', '卡姆纳斯基雷斯三世', -82, -75, cert='disputed', src=SE_, lst=LE_, x_en='coins with Queen Anzaze 82–75; perhaps to 62/61 (Shayegan)', x_zh='与王后安扎泽共铸币，前82—前75年；或至前62/61年（沙耶甘）')
R(ELY, None, 'Anzaze', '安扎泽', -82, -75, 'title.queen', cert='disputed', src=SE_, lst=LE_, x_en='co-ruler with Kamnaskires III on the coins', x_zh='钱币上与卡姆纳斯基雷斯三世共治')
FL(ELY if A5 else EL3, 'Orodes IV', '奥罗德斯四世', 170, src=SE_, lst=LE_, x_en='dated from c. 165/170', x_zh='约自165/170年')

# --- Persis (enwiki "Kings of Persis", "Frataraka"; Iranica)
SPs = 'enwiki;' + IRFR
LPs = ('enwiki "Kings of Persis" and "Frataraka"', '英文维基“波西斯诸王”与“弗拉塔拉卡”')
FL(PRS, 'Wadfradad II', '瓦德弗拉达德二世', -138, title='title.king', src=SPs, lst=LPs, alt_en='Autophradates II', alt_zh='奥托弗拉达特斯二世', x_en='frataraka who became a Parthian vassal; no title on his coins', x_zh='成为帕提亚附庸之弗拉塔拉卡；钱币不书称号')
R(PRS, None, 'Darayan I', '达拉扬一世', -132, '', cert='disputed', src=SPs, lst=LPs, x_en='the first to call himself king (MLK), after 132, probably invested by Phraates II', x_zh='首称王（MLK）者，前132年后，或由弗拉特斯二世授封')
R(PRS, None, 'Vahshir II', '瓦赫希尔二世', 206, 210, cert='disputed', src=SPs, lst=LPs, alt_en='Oxathres', alt_zh='奥克萨特雷斯', x_en='the last of the Bazrangids', x_zh='巴兹朗吉德家之末王')

# --- Palmyra (Livius; Britannica)
SPl = 'enwiki;' + LPAL
LPl = ('enwiki "Palmyrene Empire"; Livius', '英文维基“帕尔米拉帝国”；Livius')
if A7:
    R(PAL, None, 'Odaenathus', '奥登纳图斯', 260, 267, 'title.shahanshah', sp='exact', ep='exact', cert='probable', src=SPl + ';' + BROD, lst=LPl, alt_en='Septimius Odaenathus', alt_zh='塞普蒂米乌斯·奥登纳图斯',
      x_en='king of kings; Rome\'s corrector totius Orientis; murdered at Emesa (267)', x_zh='万王之王；罗马之全东方匡正者；遇刺于埃美萨（267年）')
    R(PAL, None, 'Hairan I', '海兰一世', 263, 267, 'title.shahanshah', cert='probable', src=SPl, lst=LPl, alt_en='Herodianus', alt_zh='希罗狄亚努斯', x_en='son of Odaenathus, crowned king of kings with him; murdered with him', x_zh='奥登纳图斯之子，与其父同冠万王之王；与之同遇刺')
R(PAL, None, 'Vaballathus', '瓦巴拉图斯', 267 if A7 else 270, 272, 'title.shahanshah', sp='exact', ep='exact', cert='probable', src=SPl + ';' + LVAB, lst=LPl,
  x_en='king of kings under his mother\'s regency; Augustus from spring 272; captured by Aurelian', x_zh='其母摄政下之万王之王；272年春称奥古斯都；为奥勒良所擒')
R(PAL, None, 'Zenobia', '芝诺比娅', 267 if A7 else 270, 272, 'title.queen', role='regent', sp='exact', ep='exact', cert='probable', src=SPl + ';' + BRZE, lst=LPl, alt_en='Septimia Zenobia', alt_zh='塞普蒂米娅·芝诺比娅',
  x_en='regent and queen; conquered Egypt and much of Asia Minor', x_zh='摄政与女王；征服埃及与小亚细亚大部')
R(PAL, None, 'Septimius Antiochus', '塞普蒂米乌斯·安条克', 273, 273, role='rival_claimant', sp='exact', ep='exact', cert='probable', src=SPl, lst=LPl, x_en='proclaimed by the Palmyrenes in their revolt of 273', x_zh='273年帕尔米拉人起事时所立')

# --- Ituraea and Emesa (D6 a)
if A6:
    LIt = ('enwiki "Iturea", "Ptolemy (son of Mennaeus)", "Lysanias"', '英文维基“伊图利亚”、“门奈俄斯之子托勒密”、“吕萨尼亚斯”')
    R(ITU, None, 'Ptolemy son of Mennaeus', '门奈俄斯之子托勒密', -85, -40, 'title.tetrarch', cert='probable', src='enwiki;' + HNCH, lst=LIt, x_en='tetrarch and high priest (coins); paid Pompey a thousand talents', x_zh='四分领主兼大祭司（钱币）；向庞培纳千塔兰特')
    R(ITU, None, 'Lysanias', '吕萨尼亚斯', -40, -36, 'title.tetrarch', ep='exact', cert='probable', src='enwiki;' + HERM, lst=LIt, x_en='executed by Antony at Cleopatra\'s instigation', x_zh='因克娄巴特拉之唆使为安东尼所杀')
    LEm = ('enwiki "Emesene dynasty", "Iamblichus (phylarch)"', '英文维基“埃美萨王朝”、“扬布利科斯（族长）”')
    R(EMS, None, 'Sampsigeramus I', '桑普西格拉莫斯一世', -64, -48, cert='probable', src='enwiki;' + LBDE, lst=LEm, x_en='son of Azizus; ruled from c. 69 (Sullivan); confirmed by Pompey', x_zh='阿齐佐斯之子；约前69年起统治（沙利文）；庞培确认')
    R(EMS, None, 'Iamblichus I', '扬布利科斯一世', -48, -31, ep='exact', cert='probable', src='enwiki;' + LBDE, lst=LEm, x_en='Cicero\'s "phylarch of the Arabs"; put to death by Antony', x_zh='西塞罗所称“阿拉伯人之族长”；为安东尼处死')

# every legacy ruler row of the batch is checked (or deleted)
assert LEG_RIDS <= USED | DROP, sorted(LEG_RIDS - USED - DROP)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
def whole(pid):
    sp = spans_of(pid); return sp[0][0], sp[-1][1]
ABS = 'gov.mon.absolute'
def std(pid, seat, gov_n, rel, rel_n, lang, lang_n, eth, eth_n=('', ''), eth_cert='probable', cap_n=('', ''), gov=ABS, cap_cert='probable', src=W, rel_cert='probable', lang_cert='probable'):
    s, e = whole(pid)
    att_rng(pid, 'government_type', gov, '', s, e, 'true', *gov_n, src=src)
    if seat:
        att_rng(pid, 'capital', seat, 'seat', s, e, 'true', *cap_n, cert=cap_cert, src=src)
    if rel:
        att_rng(pid, 'religion', rel, 'official', s, e, 'true', *rel_n, cert=rel_cert, src=src)
    if lang:
        att_rng(pid, 'language', lang, 'official', s, e, 'true', *lang_n, cert=lang_cert, src=src)
    if eth:
        att_rng(pid, 'ethnic_group', eth, 'ruling', s, e, 'true', *eth_n, cert=eth_cert, src=src)
HK = ('Hereditary kingship', '世袭王权')
VK = ('Hereditary kingship under Parthian suzerainty', '帕提亚宗主下之世袭王权')
GRK = ('Greek, the language of the coins and inscriptions', '希腊语，钱币与铭文之语言')
GRC = ('Greek, the language of the court and the coins', '希腊语，宫廷与钱币之语言')
# Bithynia
s_, e_ = whole(BIT)
att_rng(BIT, 'government_type', ABS, '', s_, e_, 'true', *HK, src='enwiki;' + DGRN)
att_rng(BIT, 'capital', 'place.nicomedia', 'seat', -264, -74, 'true', 'Nicomedia, founded by Nicomedes I (c. 264)', '尼科米底亚，尼科美德一世所建（约前264年）', src=W)
att_rng(BIT, 'religion', 'rel.ancient_greek_polytheism', 'official', s_, e_, 'true', 'Greek cults of the court beside Thracian ones', '宫廷之希腊崇拜与色雷斯崇拜并行', cert='disputed', src=W)
att_rng(BIT, 'language', 'lang.ancient_greek', 'official', -297, e_, 'true', *GRK, src=W)
att_rng(BIT, 'ethnic_group', 'eth.thracian', 'ruling', s_, e_, 'true', 'The Thracian Bithynian house of Bas and Zipoetes', '巴斯与齐波伊特斯之色雷斯系比提尼亚王室', src=W)
# Pergamon
std(PER, 'place.pergamon', HK, 'rel.ancient_greek_polytheism', ('Athena Nikephoros, Zeus and the royal cult', '胜利者雅典娜、宙斯与王室崇拜'), 'lang.ancient_greek', GRC, 'eth.greek',
    eth_n=('The Attalid house (Philetaerus\' father was Macedonian, his mother Paphlagonian)', '阿塔罗斯家（菲莱泰罗斯之父为马其顿人，母为帕夫拉戈尼亚人）'), src='enwiki;' + LATT)
# Pontus
std(PON, 'place.amaseia', HK, 'rel.ancient_greek_polytheism', ('Greek, Iranian (Mithra, Ahura Mazda) and Anatolian cults (Ma at Comana)', '希腊、伊朗（密特拉、阿胡拉·马兹达）与安纳托利亚（科马纳之马女神）崇拜'),
    'lang.ancient_greek', ('Greek, the official language from the 3rd century BCE', '希腊语，前3世纪起为官方语言'), 'eth.persian', eth_n=('The Mithridatic house, Persian nobles of Cius', '米特里达梯家，基奥斯之波斯贵族'),
    cap_n=('Amaseia, the early seat with the royal tombs', '阿马西亚，早期驻地与王陵'), rel_cert='disputed', src='enwiki;' + RHM)
att_rng(PON, 'capital', 'place.sinope', 'seat', -183, -63, 'false', 'Sinope, the capital from Pharnaces I', '锡诺普，法尔纳克一世以来之都城', src=W)
att_rng(PON, 'religion', 'rel.zoroastrianism', 'official', PO_START, -63, 'false', 'Iranian cults of the Persian dynasty and nobility', '波斯王室与贵族之伊朗崇拜', cert='disputed', src=W)
# Parthia
s_, e_ = whole(PAR)
att_rng(PAR, 'government_type', ABS, '', s_, e_, 'true', 'King of kings over vassal kings and great families (the Megistanes)', '万王之王统辖附庸诸王与大族（大贵族会议）', src='enwiki;' + LARS)
att_rng(PAR, 'capital', 'place.hecatompylos', 'seat', -238, -141, 'true', 'Hecatompylos, the first capital, with Nisa (Mithradatkert) as royal seat and necropolis', '赫卡通皮洛斯，最初之都，尼萨（米特拉达特克尔特）为王室驻地与陵区', cert='disputed', src=W)
att_rng(PAR, 'capital', 'place.ctesiphon', 'seat', -141, 224, 'false', 'Ctesiphon, the winter capital opposite Seleucia from the conquest of Babylonia', '泰西封，征服巴比伦尼亚后与塞琉西亚隔河相对之冬都', src=W)
att_rng(PAR, 'capital', 'place.nisa_parthia', 'secondary', -247, 224, 'false', 'Nisa (Mithradatkert), the dynastic seat with the royal tombs', '尼萨（米特拉达特克尔特），王朝驻地与王陵', src=W)
att_rng(PAR, 'capital', 'place.ecbatana', 'secondary', -148, 224, 'false', 'Ecbatana, the summer residence', '埃克巴坦那，夏都', src=W)
att_rng(PAR, 'religion', 'rel.zoroastrianism', 'official', s_, e_, 'true', 'Mazdean cults of the Arsacids (fire temples, Mithra, Anahita); the kings\' Zoroastrianism is debated', '阿萨息斯家之马兹达崇拜（火庙、密特拉、阿娜希塔）；诸王是否奉祆教有争议', cert='disputed', src=W)
att_rng(PAR, 'language', 'lang.parthian', 'official', s_, e_, 'true', 'Parthian, the court language (the Nisa ostraca)', '帕提亚语，宫廷语言（尼萨陶片）', src=W)
att_rng(PAR, 'language', 'lang.ancient_greek', 'official', s_, 51, 'false', 'Greek on the coins and in the western chancery', '钱币与西部公文用希腊语', src=W)
att_rng(PAR, 'ethnic_group', 'eth.parthian', 'ruling', s_, e_, 'true', 'The Arsacid house of the Parni, a Dahae people', '大益人之帕尼部之阿萨息斯家', src=W)
# Hasmoneans
s_, e_ = whole(HAS)
att_rng(HAS, 'government_type', ABS, '', s_, e_, 'true', 'Hereditary high priests and ethnarchs, kings from 104', '世袭大祭司兼族长，前104年起称王', src='enwiki;' + LHAS)
att_rng(HAS, 'capital', 'place.jerusalem', 'seat', s_, e_, 'true', 'Jerusalem', '耶路撒冷', src=W)
att_rng(HAS, 'religion', 'rel.judaism', 'official', s_, e_, 'true', 'Second Temple Judaism; the rulers were high priests', '第二圣殿犹太教；统治者兼大祭司', src=W)
att_rng(HAS, 'language', 'lang.hebrew', 'official', s_, e_, 'true', 'Hebrew in the paleo-Hebrew script on the coins', '钱币以古希伯来字母书写希伯来语', src=W)
att_rng(HAS, 'language', 'lang.middle_aramaic', 'official', s_, e_, 'false', 'Aramaic, the common speech and on the coins of Jannaeus', '阿拉姆语，通用语，亦见于雅内乌斯之钱币', src=W)
att_rng(HAS, 'language', 'lang.ancient_greek', 'official', -104, e_, 'false', 'Greek on the royal coins from Jannaeus', '雅内乌斯起王室钱币用希腊语', src=W)
att_rng(HAS, 'ethnic_group', 'eth.jew', 'ruling', s_, e_, 'true', 'The priestly Hasmonean house', '哈斯蒙尼祭司家族', src=W)
# Hatra
std(HAT, 'place.hatra', VK, 'rel.mesopotamia_polytheism', ('Shamash, Nergal, Allat and Baalshamin in the great temenos', '大圣域中之沙玛什、涅伽尔、阿拉特与巴力沙明'), 'lang.hatra_aramaic',
    ('Hatran Aramaic, the language of the inscriptions', '哈特拉阿拉姆语，铭文之语言'), 'eth.arab', eth_n=('Rulers styled "king of the Arabs"', '统治者称“阿拉伯人之王”'), src='enwiki;' + IRHA)
# Osroene
std(OSR, 'place.edessa', VK, 'rel.mesopotamia_polytheism', ('Bel, Nabu, Sin and Atargatis; Christianity at court under Abgar VIII is debated', '贝勒、纳布、辛与阿塔伽提斯；阿布加尔八世时宫廷奉基督教之说有争议'),
    'lang.old_syriac', ('Old Syriac, the language of the royal inscriptions (from 6 CE)', '古叙利亚语，王室铭文之语言（自6年起）'), 'eth.arab', eth_n=('The Abgarid house of Nabataean Arab origin (Segal)', '纳巴泰阿拉伯出身之阿布加尔家（西格尔）'),
    src='enwiki;' + IRAB, rel_cert='disputed')
# Adiabene
std(ADI, 'place.arbela', VK, 'rel.zoroastrianism', ('Iranian and Mesopotamian cults (Ishtar of Arbela)', '伊朗与美索不达米亚崇拜（阿尔贝拉之伊什塔尔）'), 'lang.middle_aramaic', ('Aramaic', '阿拉姆语'),
    'eth.iranian_peoples', eth_n=('A house with Iranian names (Izates, Monobazus)', '取伊朗名之王室（伊扎特斯、莫诺巴佐斯）'), eth_cert='disputed', rel_cert='disputed', src='enwiki;' + IRAD)
att_rng(ADI, 'religion', 'rel.judaism', 'official', 30, 116, 'false', 'Judaism, adopted by Queen Helena, Izates II and Monobazus II', '王后海伦娜、伊扎特斯二世与莫诺巴佐斯二世所奉之犹太教', cert='probable', src='enwiki;' + ECIZ)
# Characene
std(CHA, 'place.charax_spasinou', VK, 'rel.ancient_greek_polytheism', ('Heracles, patron of the royal house, with Mesopotamian cults', '王室守护神赫拉克勒斯与美索不达米亚崇拜'), 'lang.ancient_greek', GRK,
    'eth.iranian_peoples', eth_n=('Hyspaosines bore a Persian name; Pliny calls him an Arab', '许斯帕奥西内斯取波斯名；普林尼称其为阿拉伯人'), eth_cert='disputed', rel_cert='disputed', src='enwiki;' + IRCH)
# Elymais
std(EL1, 'place.susa', HK, 'rel.mesopotamia_polytheism', ('Semitic gods of Babylon and Assyria with Elamite deities (Hansman)', '巴比伦与亚述之闪米特诸神与埃兰神祇（汉斯曼）'), 'lang.ancient_greek', GRK,
    'eth.elamite', eth_n=('The Kamnaskirid house of the Elymaeans', '埃利迈斯人之卡姆纳斯基雷斯家'), eth_cert='disputed', rel_cert='disputed', cap_cert='disputed', src='enwiki;' + IREL,
    cap_n=('Susa, taken by Kamnaskires I (c. 147)', '苏萨，卡姆纳斯基雷斯一世所取（约前147年）'))
for pid_ in [x for x in (ELY, EL3) if x]:
    std(pid_, '', VK, 'rel.mesopotamia_polytheism', ('Semitic gods with Elamite deities; the reliefs of Tang-e Sarvak and Shami', '闪米特诸神与埃兰神祇；坦格萨尔瓦克与沙米之浮雕'), 'lang.ancient_greek',
        ('Greek on the coins; Aramaic (Elymaic) legends under the Arsacid line', '钱币用希腊语；阿萨息斯一系兼用阿拉姆文（埃利迈斯文）'), 'eth.elamite' if pid_ == ELY else 'eth.parthian',
        eth_n=('The Kamnaskirid house', '卡姆纳斯基雷斯家') if pid_ == ELY else ('The Arsacid line of Orodes I', '奥罗德斯一世之阿萨息斯一系'), eth_cert='disputed', rel_cert='disputed', src='enwiki;' + IREL)
if A5:
    att_rng(ELY, 'ethnic_group', 'eth.parthian', 'ruling', 75, 221, 'false', 'The Arsacid line of Orodes I, a cadet branch of the Parthian house (from c. 75 CE)', '奥罗德斯一世之阿萨息斯一系，帕提亚王室旁支（约75年起）', cert='probable', src='enwiki;' + IREL)
# Persis
std(PRS, 'place.istakhr', VK, 'rel.zoroastrianism', ('Mazdean cults; the fire altar on the coins', '马兹达崇拜；钱币上之火坛'), 'lang.middle_persian', ('Persian in the Aramaic script on the coins', '钱币以阿拉姆字母书写之波斯语'),
    'eth.persian', src='enwiki;' + IRFR)
# Palmyra
std(PAL, 'place.palmyra', HK, 'rel.west_semitic_polytheism', ('Bel, Baalshamin, Yarhibol and Allat', '贝勒、巴力沙明、亚尔希博勒与阿拉特'), 'lang.palmyrene_aramaic', ('Palmyrene Aramaic beside Greek', '帕尔米拉阿拉姆语与希腊语并用'),
    'eth.aramean', eth_n=('The Palmyrene house of Odaenathus, of mixed Aramaean and Arab descent', '奥登纳图斯之帕尔米拉王室，阿拉姆与阿拉伯混血'), eth_cert='disputed', src='enwiki;' + LPAL)
att_rng(PAL, 'language', 'lang.ancient_greek', 'official', PA_START, 273, 'false', 'Greek in the inscriptions and on the coins', '铭文与钱币用希腊语', src=W)
if A6:
    std(ITU, 'place.chalcis_libanum', HK, 'rel.west_semitic_polytheism', ('The cults of the Ituraeans; the tetrarchs were high priests', '伊图利亚人之崇拜；四分领主兼大祭司'), 'lang.ancient_greek', GRK, 'eth.arab',
        eth_n=('The Ituraeans, an Arab people of the Lebanon', '伊图利亚人，黎巴嫩山之阿拉伯民族'), cap_cert='disputed', src='enwiki;' + HNCH)
    std(EMS, 'place.emesa', ('Priest-kings of the sun god Elagabal', '太阳神埃拉伽巴尔之祭司王'), 'rel.west_semitic_polytheism', ('The cult of Elagabal', '埃拉伽巴尔崇拜'), 'lang.ancient_greek', ('Greek', '希腊语'),
        'eth.arab', eth_n=('Cicero\'s "phylarch of the Arabs"', '西塞罗所称“阿拉伯人之族长”'), cap_cert='disputed', src='enwiki;' + LBDE,
        cap_n=('Arethusa first, then Emesa under Iamblichus I', '先都阿瑞图萨，扬布利科斯一世时都埃美萨'))

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; no census survives).', '人口：估计（数量级；无户口存世）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable', era='BCE'):
    if era == '':
        b, c = [x.strip() for x in yrs.split('–')]
        en_y, zh_y = yrs, '前' + b.replace(' BCE', '') + '—' + c.replace(' CE', '')
    else:
        en_y = f'{yrs} {era}'
        zh_y = ('前' + yrs.replace('–', '—前')) if era == 'BCE' else yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {en_y}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{zh_y}年多边形，{a:g}千平方公里。' + azh)
KB, KP, KPe, PE_, JU, KO, KA = 'Kingdom of Bithynia', 'Kingdom of Pontus', 'Kingdom of Pergamon', 'Parthian Empire', 'Judea', 'Kingdom of Osroene', 'Kingdom of Adiabene'
MEAS = {
    BIT: ([G(14.6, -340, 0.35, KB, '333–332', 'Cliopatria\'s earliest snapshot.', 'Cliopatria之最早快照。'), G(14.5, -300, 0.4, KB, '323–302')] if A1 else [G(14.5, -290, 0.42, KB, '301–282')])
         + [G(27.4, -250, 0.6, KB, '279–204'), G(29.8, -180, 0.8, KB, '203–127'), G(29.9, -110, 0.9, KB, '126–92'), G(30.2, -75, 0.85, KB, '77–67')],
    PER: [G(7.5, -270, 0.1, KPe, '279–226'), G(7.5, -250, 0.15, KPe, '279–226', 'Eumenes I\'s gains are not shown.', '欧迈尼斯一世所拓之地未示。'), G(38.4, -210, 0.6, KPe, '212–189'),
          G(176.0, -180, 2.5, KPe, '188–171', 'After the peace of Apamea.', '阿帕米亚和约之后。'), G(176.0, -140, 2.6, KPe, '144–127')],
    PON: [E(30, -290, 0.38, 'Cimiata and the upper Amnias valley.', '基米亚塔与阿姆尼亚斯河上游河谷。') if A2 else G(84.9, -281, 0.7, KP, '281–280'),
          G(92.9, -240, 0.9, KP, '256–231'), G(102.3, -150, 1.2, KP, '170–127'), G(213.7, -100, 2.0, KP, '110–92', 'Before the conquests of 89–85 (584.7 thousand km² in 87–78).', '前89—前85年征服以前（前87—前78年为58.47万平方公里）。')],
    PAR: [G(253.6, -200, 2.0, PE_, '218–165'), G(1868.0, -140, 6.0, PE_, '144–127'), G(2186.2, -100, 8.0, PE_, '110–92', 'Near the largest extent (2,918 thousand km² in 91–88).', '近于极盛（前91—前88年为291.8万平方公里）。'),
          G(2657.4, -70, 8.5, PE_, '77–67'), G(2702.7, -20, 9.0, PE_, '36–1'), G(2702.8, 20, 8.7, PE_, '1–42', era='CE'), G(2702.6, 90, 8.9, PE_, '51–113', era='CE'),
          G(2631.7, 170, 8.8, PE_, '165–183', era='CE')],
    HAS: [G(14.9, -120, 0.4, JU, '126–111', cert='disputed'), G(32.0, -85, 0.78, JU, '91–78'), G(32.8, -70, 0.85, JU, '77–67')] + ([G(31.9, -38, 0.75, JU, '40–37')] if A4 else []),
    HAT: [E(10, 140, 0.045, 'Hatra and its steppe between the Tigris and the Wadi Tharthar.', '底格里斯河与塔尔塔尔河谷之间之哈特拉及其草原。'), E(15, 200, 0.08, 'as before, with the Jazira tribes.', '同前，兼贾兹拉诸部。')],
    OSR: [E(15, -100, 0.14, 'Edessa and the Euphrates loop.', '埃德萨与幼发拉底河曲。'), G(50.3, 1, 0.3, KO, '36 BCE – 22 CE', 'Cliopatria\'s polygon is generous (Harran was not Edessan).', 'Cliopatria之多边形偏大（哈兰不属埃德萨）。', cert='disputed', era=''),
          G(50.1, 90, 0.32, KO, '78–113', cert='disputed', era='CE'), G(50.2, 140, 0.33, KO, '127–160', cert='disputed', era='CE'), G(50.3, 180, 0.35, KO, '165–183', cert='disputed', era='CE')],
    ADI: [G(13.8, 1, 0.25, KA, '63 BCE – 116 CE', era=''), G(13.8, 60, 0.3, KA, '63 BCE – 116 CE', 'Nisibis, granted to Izates II, is not shown.', '授予伊扎特斯二世之尼西比斯未示。', era='')],
    CHA: [E(12, -100, 0.2, 'the lower Tigris and Euphrates to the Gulf.', '底格里斯河与幼发拉底河下游至海湾。'), E(12, 1, 0.24, 'as before.', '同前。'), E(12, 80, 0.28, 'as before.', '同前。')],
    EL1: [E(40, -140, 0.32, 'the Elymaean highlands with Susiana.', '埃利迈斯山区与苏西亚那。')],
    ELY: [E(40, -50, 0.34, 'the Elymaean highlands of Khuzestan.', '胡齐斯坦之埃利迈斯山区。')] + ([E(40, 150, 0.42, 'as before.', '同前。')] if A5 else []),
    PRS: [E(85, -140, 0.6, 'Fars round Istakhr.', '伊斯塔赫尔周围之法尔斯。'), E(120, 50, 0.8, 'Fars.', '法尔斯。')],
    PAL: ([G(1043.3, 265, 2.6, 'Palmyrene Empire', '265–269', 'The Roman East under Odaenathus\' command.', '奥登纳图斯所统之罗马东方。', cert='disputed', era='CE')] if A7 else [])
         + [E(1500, 271, 7.0, 'the Roman East with Egypt and much of Asia Minor (270–272).', '含埃及与小亚细亚大部之罗马东方（270—272年）。')]}
if EL3:
    MEAS[EL3] = [E(40, 150, 0.42, 'the Elymaean highlands of Khuzestan.', '胡齐斯坦之埃利迈斯山区。')]
if A6:
    MEAS[ITU] = [E(8, -60, 0.09, 'Chalcis, the Beqaa and the Lebanon.', '哈尔基斯、贝卡谷地与黎巴嫩山。')]
    MEAS[EMS] = [E(5, -50, 0.065, 'Arethusa, Emesa and the middle Orontes.', '阿瑞图萨、埃美萨与奥龙特斯河中游。')]
NEW = [x for x in (OSR, ADI, CHA, EL1, ELY, EL3, PRS, PAL, ITU, EMS) if x]
GRADED = LEG + NEW
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
C = dict(start_precision='circa', end_precision='circa')
if A1:
    ev('Bas defeats Calas', '巴斯败卡拉斯', 'evt.battle', -327, -327, [(BIT, 'party', '')],
       'Bas of Bithynia defeated Alexander\'s general Calas, satrap of Hellespontine Phrygia, and kept Bithynia independent (Memnon 12).', '比提尼亚之巴斯败亚历山大之将、赫勒斯滂弗里吉亚总督卡拉斯，保比提尼亚之独立（门农12）。', src='enwiki;' + DGRN, **C)
ev('The Galatians cross into Asia', '加拉太人渡入亚细亚', 'evt.invasion', -278, -278, [(BIT, 'party', ''), (PON, 'affected', '')],
   'Nicomedes I hired the Celtic bands of Leonnorius and Lutarius against his brother Zipoetes II and brought them across the Bosporus; they settled in central Anatolia as the Galatians.',
   '尼科美德一世雇莱昂诺里乌斯与卢塔里乌斯之凯尔特部众抗其弟齐波伊特斯二世，引之渡博斯普鲁斯；其后定居安纳托利亚中部，是为加拉太人。', src='enwiki;' + DGRN)
ev('Eumenes I defeats Antiochus I at Sardis', '欧迈尼斯一世于萨第斯败安条克一世', 'evt.battle', -261, -261, [(PER, 'party', ''), (SEL, 'party', '')],
   'Eumenes I of Pergamon defeated the Seleucid king near Sardis and ended Pergamon\'s nominal dependence.', '帕加马之欧迈尼斯一世于萨第斯附近败塞琉古王，结束帕加马之名义依附。', src='enwiki;' + LATT)
ev('Attalus I defeats the Galatians', '阿塔罗斯一世败加拉太人', 'evt.battle', -238, -238, [(PER, 'party', '')],
   'Attalus I defeated the Tolistobogii at the sources of the Caicus and took the royal title and the name Soter; the victory was commemorated in the Pergamene Gauls.',
   '阿塔罗斯一世于凯科斯河源败托利斯托博吉人，称王并号救主；其胜利以帕加马高卢人群像纪念。', src='enwiki;' + LATT, **C)
d.link_event('E02899', PER, 'party', '', note_en='Eumenes II received most of Seleucid Asia Minor', note_zh='欧迈尼斯二世得塞琉古小亚细亚之大部', source=W)
ev('War of Prusias II and Attalus II', '普鲁西亚斯二世与阿塔罗斯二世之战', 'evt.war', -156, -154, [(BIT, 'party', ''), (PER, 'party', '')],
   'Prusias II invaded Pergamon and sacked its sanctuaries; Rome forced a peace on him with an indemnity to Attalus II.', '普鲁西亚斯二世入侵帕加马，劫掠圣所；罗马迫其议和并赔偿阿塔罗斯二世。', src=W)
ev('Nicomedes II overthrows Prusias II', '尼科美德二世推翻普鲁西亚斯二世', 'evt.coup', -149, -149, [(BIT, 'affected', 'phase'), (PER, 'party', '')],
   'With Attalus II\'s army and the Senate\'s goodwill, Nicomedes II drove out his father, who was killed at Nicomedia.', '借阿塔罗斯二世之军与元老院之善意，尼科美德二世逐其父，其父于尼科米底亚被杀。', src=W)
ev('Attalus III bequeaths Pergamon to Rome', '阿塔罗斯三世遗国于罗马', 'evt.annexation', -133, -133, [(PER, 'affected', '' if A3 else 'end'), (ROMR, 'party', '')],
   'Attalus III died and left his kingdom to the Roman people; the Senate accepted the bequest.', '阿塔罗斯三世卒，遗其国于罗马人民；元老院接受遗赠。', src='enwiki;' + LATT)
ev('War of Aristonicus', '阿里斯东尼科斯之战', 'evt.war', -132, -129, [(PER if A3 else None, 'party', 'end'), (ROMR, 'party', ''), (BIT, 'party', ''), (PON, 'party', ''), (CAP, 'party', '')],
   'Aristonicus, calling himself Eumenes III, raised the countryside and the slaves against Rome; he killed the consul Crassus (130) and was captured by Perperna (129), after which Rome made the province of Asia.',
   '自称欧迈尼斯三世之阿里斯东尼科斯发动乡民与奴隶抗罗马；杀执政官克拉苏（前130年），为佩尔佩尔纳所擒（前129年），罗马遂设亚细亚行省。', src='enwiki;' + LATT)
ev('First Mithridatic War', '第一次米特里达梯战争', 'evt.war', -89, -85, [(PON, 'party', ''), (ROMR, 'party', ''), (BIT, 'affected', 'end'), (CAP, 'affected', 'end')],
   'Mithridates VI overran Bithynia, Cappadocia and Roman Asia, had the Italians massacred (88) and sent armies into Greece; Sulla defeated them at Chaeronea and Orchomenus (86).',
   '米特里达梯六世席卷比提尼亚、卡帕多西亚与罗马之亚细亚，屠杀意大利人（前88年），遣军入希腊；苏拉于喀罗尼亚与奥尔霍迈诺斯败之（前86年）。', src=W)
ev('Peace of Dardanus', '达达诺斯和约', 'evt.treaty', -85, -85, [(PON, 'party', ''), (ROMR, 'party', ''), (BIT, 'affected', 'start'), (CAP, 'affected', 'start')],
   'Sulla and Mithridates VI made peace at Dardanus: Pontus gave up its conquests and Nicomedes IV and Ariobarzanes I were restored.', '苏拉与米特里达梯六世于达达诺斯议和：本都放弃所征之地，尼科美德四世与阿里奥巴扎内斯一世复位。', src='enwiki;' + ATB)
ev('Third Mithridatic War', '第三次米特里达梯战争', 'evt.war', -73, -63, [(PON, 'party', 'end'), (ROMR, 'party', ''), (ARM, 'party', '')],
   'After Bithynia passed to Rome, Mithridates VI invaded it; Lucullus and Pompey drove him from Pontus, and he died at Panticapaeum (63).', '比提尼亚归罗马后，米特里达梯六世入侵之；卢库卢斯与庞培逐之出本都，其死于潘提卡派翁（前63年）。', src=W)
ev('Bithynia bequeathed to Rome', '比提尼亚遗赠罗马', 'evt.annexation', -74, -74, [(BIT, 'affected', 'end'), (ROMR, 'party', '')],
   'Nicomedes IV died and left his kingdom to Rome, which made Bithynia a province.', '尼科美德四世卒，遗国于罗马，罗马以比提尼亚为行省。', src='enwiki;' + ATB)
ev('Arsaces I takes Parthia', '阿尔沙克一世取帕提亚', 'evt.invasion', -238, -238, [(PAR, 'party', ''), (SEL, 'affected', '')],
   'Arsaces I and the Parni overran the Seleucid satrapy of Parthia and killed the satrap Andragoras.', '阿尔沙克一世与帕尼人侵占塞琉古之帕提亚行省，杀总督安德拉戈拉斯。', src='enwiki;' + LARS, **C)
for eid in ('E02902', 'E02903'):
    pass  # the Parthian conquests of Media and Babylonia are already linked to P00116
d.link_event('E02902', CHA, 'party', '', note_en='Hyspaosines held the Gulf province on his own as Babylonia fell', note_zh='巴比伦尼亚陷落之际许斯帕奥西内斯自据海湾之省', source=W)
ev('Mithridates I conquers Elymais', '米特里达梯一世征服埃利迈斯', 'evt.invasion', -139, -138, [(PAR, 'party', ''), (EL1, 'affected', '')],
   'The Parthians occupied Seleucia on the Hedyphon and Socrates and took the temple treasures of Elymais (Strabo 16.1.18).', '帕提亚占领赫迪丰河畔塞琉西亚与苏格拉底城，掠埃利迈斯之神庙宝藏（斯特拉波16.1.18）。', src='enwiki;' + IREL, **C)
ev('Hyspaosines takes Babylon', '许斯帕奥西内斯取巴比伦', 'evt.invasion', -127, -127, [(CHA, 'party', ''), (PAR, 'affected', '')],
   'While the Parthians fought the Saka, Hyspaosines of Characene held Babylon for some months (the astronomical diaries).', '帕提亚与塞种交战之际，查拉塞内之许斯帕奥西内斯据巴比伦数月（天文日志）。', src='enwiki;' + IRCH)
ev('Battle of Carrhae', '卡莱之战', 'evt.battle', -53, -53, [(PAR, 'party', ''), (ROMR, 'party', ''), (OSR, 'party', '')],
   'Surena\'s horse archers and cataphracts destroyed the army of Crassus near Carrhae; Abgar II of Edessa had guided the Romans.', '苏雷纳之骑射手与重装骑兵于卡莱附近歼灭克拉苏之军；埃德萨之阿布加尔二世曾为罗马人引路。', src=W)
d.link_event('E02914', PAR, 'party', '', note_en='The Parthians destroyed Antony\'s siege train and harried his retreat', note_zh='帕提亚毁安东尼之攻城器械并袭扰其退军', source=W)
ev('Antiochus VII besieges Jerusalem', '安条克七世围耶路撒冷', 'evt.siege', -134, -132, [(HAS, 'party', ''), (SEL, 'party', '')],
   'Antiochus VII besieged John Hyrcanus in Jerusalem; the city surrendered, paid tribute and gave hostages, and Hyrcanus joined the king\'s Parthian campaign (130).', '安条克七世围约翰·许尔堪于耶路撒冷；城降，纳贡并交人质，许尔堪随王东征帕提亚（前130年）。', src='enwiki;' + LHAS, **C)
ev('Pompey takes Jerusalem', '庞培取耶路撒冷', 'evt.siege', -63, -63, [(HAS, 'affected', 'end'), (ROMR, 'party', '')],
   'Pompey besieged the Temple held by Aristobulus II\'s followers for three months, took it and left Hyrcanus II high priest without the royal title.', '庞培围阿里斯托布鲁斯二世党人据守之圣殿三月，攻取之，以许尔堪二世为大祭司而去王号。', src='enwiki;' + LHAS)
ev('Parthian invasion of Syria', '帕提亚入侵叙利亚', 'evt.invasion', -40, -39, [(PAR, 'party', ''), (ROMR, 'party', ''), (HAS if A4 else None, 'party', 'start')] + ([(ITU, 'party', '')] if ITU else []),
   'Pacorus and Quintus Labienus overran Syria and Asia Minor; the Parthians took Jerusalem, carried off Hyrcanus II and made Antigonus king. Ventidius drove them back (39–38).',
   '帕科鲁斯与昆图斯·拉比埃努斯席卷叙利亚与小亚细亚；帕提亚取耶路撒冷，掳许尔堪二世，立安提柯为王。文提迪乌斯击退之（前39—前38年）。', src='enwiki;' + JEH)
if A4:
    ev('Herod takes Jerusalem', '希律取耶路撒冷', 'evt.siege', -37, -37, [(HAS, 'affected', 'end'), (ROMR, 'party', '')],
       'Herod and Sosius took Jerusalem after a siege; Antigonus surrendered and was executed at Antioch on Antony\'s order.', '希律与索西乌斯围攻后取耶路撒冷；安提柯投降，奉安东尼之命于安条克被处死。', src='enwiki;' + JEH)
ev('Settlement of Rhandeia', '兰代亚协议', 'evt.treaty', 63, 63, [(PAR, 'party', ''), (ROME, 'party', '')],
   'Corbulo and Tiridates agreed that Tiridates, Vologases I\'s brother, would hold Armenia and receive his crown from Nero (crowned in Rome, 66).', '科尔布洛与提里达特斯议定：沃洛加西斯一世之弟提里达特斯领亚美尼亚，自尼禄受冠（66年于罗马加冕）。', src=W)
ev('Trajan\'s Parthian War', '图拉真之帕提亚战争', 'evt.war', 114, 117, [(PAR, 'party', ''), (ROME, 'party', ''), (OSR, 'affected', 'end'), (ADI, 'affected', 'end'), (CHA, 'affected', 'end'), (HAT, 'party', '')],
   'Trajan annexed Armenia and Mesopotamia, took Ctesiphon (116) and reached the Gulf, received the submission of Characene and set up Parthamaspates; Edessa was sacked, Adiabene annexed, and Hatra withstood his siege (117).',
   '图拉真吞并亚美尼亚与美索不达米亚，取泰西封（116年）而至海湾，受查拉塞内之降，立帕尔塔马斯帕特斯；埃德萨被劫，阿迪亚贝内被并，哈特拉抵御其围攻（117年）。', src='enwiki;' + IRAB)
ev('Parthian war of Lucius Verus', '卢西乌斯·维鲁斯之帕提亚战争', 'evt.war', 161, 166, [(PAR, 'party', ''), (ROME, 'party', ''), (OSR, 'affected', 'start')],
   'Vologases IV invaded Armenia and Syria and set Wa\'el on the throne of Edessa; Avidius Cassius took Edessa, restored Ma\'nu VIII (165) and sacked Seleucia and Ctesiphon.', '沃洛加西斯四世入侵亚美尼亚与叙利亚，立瓦埃勒为埃德萨王；阿维狄乌斯·卡西乌斯取埃德萨，复立马努八世（165年），劫塞琉西亚与泰西封。', src='enwiki;' + IRAB)
ev('Severus\' sieges of Hatra', '塞维鲁围哈特拉', 'evt.siege', 198, 199, [(HAT, 'party', ''), (ROME, 'party', ''), (PAR, 'affected', '')],
   'After sacking Ctesiphon (198), Septimius Severus twice besieged Hatra and failed (Dio 76.10–12).', '塞普蒂米乌斯·塞维鲁劫泰西封（198年）后两度围哈特拉，皆未克（狄奥76.10—12）。', src='enwiki;' + IRHA)
ev('Caracalla deposes Abgar IX', '卡拉卡拉废阿布加尔九世', 'evt.annexation', 214, 214, [(OSR, 'affected', 'end'), (ROME, 'party', '')],
   'Caracalla summoned Abgar IX to Rome, deposed him and made Edessa a Roman colonia.', '卡拉卡拉召阿布加尔九世至罗马，废之，以埃德萨为罗马殖民市。', src='enwiki;' + IRAB, **C)
ev('Battle of Hormozdgan', '霍尔木兹甘之战', 'evt.battle', 224, 224, [(PAR, 'affected', 'end'), (SAS, 'party', 'start')],
   'Ardashir I defeated and killed Artabanus IV and was crowned king of kings.', '阿尔达希尔一世败杀阿尔达班四世，加冕为万王之王。', src='enwiki;' + LARS)
ev('Fall of Hatra', '哈特拉陷落', 'evt.siege', 240, 241, [(HAT, 'affected', 'end'), (SAS, 'party', '')],
   'Shapur I besieged and took Hatra, which had sided with Rome, and destroyed it.', '沙普尔一世围攻并攻陷依附罗马之哈特拉，毁之。', src='enwiki;' + IRHA, **C)
if A7:
    ev('Odaenathus\' Persian campaigns', '奥登纳图斯之波斯战役', 'evt.war', 260, 266, [(PAL, 'party', 'start'), (SAS, 'party', ''), (ROME, 'party', '')],
       'Odaenathus defeated Shapur I\'s army on the Euphrates (260), crushed Quietus at Emesa (261), recovered Mesopotamia and twice reached Ctesiphon (262–266).', '奥登纳图斯于幼发拉底河败沙普尔一世之军（260年），于埃美萨灭奎埃图斯（261年），收复美索不达米亚，两度兵临泰西封（262—266年）。', src='enwiki;' + BROD)
ev('Palmyrene conquest of Egypt', '帕尔米拉征服埃及', 'evt.invasion', 270, 270, [(PAL, 'party', 'start' if not A7 else ''), (ROME, 'affected', '')],
   'Zenobia\'s general Zabdas took Egypt; Palmyrene forces also occupied much of Asia Minor.', '芝诺比娅之将扎布达斯取埃及；帕尔米拉军亦占领小亚细亚大部。', src='enwiki;' + BRZE)
ev('Aurelian\'s war against Palmyra', '奥勒良讨帕尔米拉之战', 'evt.war', 272, 273, [(PAL, 'affected', 'end'), (ROME, 'party', '')],
   'Aurelian defeated Zenobia\'s armies at Immae and Emesa, took Palmyra and captured Zenobia and Vaballathus (272); he crushed the revolt of 273 and destroyed the city.', '奥勒良于伊梅与埃美萨败芝诺比娅之军，取帕尔米拉并擒芝诺比娅与瓦巴拉图斯（272年）；平273年之叛，毁其城。', src='enwiki;' + BRZE)
if A6:
    ev('Antony executes Lysanias', '安东尼处死吕萨尼亚斯', 'evt.assassination', -36, -36, [(ITU, 'affected', 'end')],
       'Antony put Lysanias to death for his Parthian sympathies at Cleopatra\'s instigation and gave his lands to her.', '安东尼以吕萨尼亚斯亲帕提亚，因克娄巴特拉之唆使处死之，以其地予克娄巴特拉。', src='enwiki;' + HNCH)
    d.link_event('E02916', EMS, 'party', 'end', note_en='Antony put Iamblichus I to death before the battle', note_zh='战前安东尼处死扬布利科斯一世', source=W)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
REC = [dict(name_en='Galatia (the tetrarchies and the kingdoms of Deiotarus and Amyntas)', name_zh='加拉太（四分领与德奥塔鲁斯、阿明塔斯之王国）', start=-278, end=-25, outcome='i5_v1', related_polity_id=ROMR, source='enwiki',
            reason_en='Tested (S184 C102): the three Celtic tribes under twelve tetrarchs had no common government before Deiotarus (I1); Deiotarus\' kingship (c. 63–40) was granted by Pompey and the Senate and his lands were cut and restored by Caesar, and Antony installed Amyntas (36–25): kings given and taken away by Rome (V1) (S193)',
            reason_zh='经检验（S184 C102）：德奥塔鲁斯以前三凯尔特部落分属十二位四分领主，无共同政府（I1）；德奥塔鲁斯之王位（约前63—前40年）由庞培与元老院授予，其领地为凯撒削减又归还，安东尼立阿明塔斯（前36—前25年）：王位由罗马予夺（V1）（S193）'),
       dict(name_en='Lesser Armenia', name_zh='小亚美尼亚', start=-200, end=72, outcome='i5_v1', related_polity_id=PON, source='enwiki',
            reason_en='Tested (S184 C103): its dynast Antipater ceded it to Mithridates VI (c. 115), after which it was Pontic; from Pompey (65) it was given by Rome to Deiotarus, Ariobarzanes, Polemon, Archelaus, Cotys, Aristobulus and others until Vespasian annexed it (72): rulers appointed and removed at will (V1) (S193)',
            reason_zh='经检验（S184 C103）：其王侯安提帕特将之让与米特里达梯六世（约前115年），此后属本都；自庞培（前65年）起罗马先后授予德奥塔鲁斯、阿里奥巴扎内斯、波勒蒙、阿尔赫劳斯、科蒂斯、阿里斯托布鲁斯等，至韦斯巴芗吞并（72年）：统治者随意任免（V1）（S193）'),
       dict(name_en='Gordyene (Corduene)', name_zh='戈尔迪耶内（科尔杜埃内）', start=-90, end=60, outcome='i4', related_polity_id=ARM, source='enwiki',
            reason_en='Tested (S184 C111): Zarbienus (killed by Tigranes II for dealing with Lucullus, 69) and Manisarus (fought Osroes I, 115) are the only kings named, a century apart, and Gordyene was mostly an Armenian or Parthian dependency: no two successive kings are recorded (S193)',
            reason_zh='经检验（S184 C111）：仅知扎尔比埃努斯（因与卢库卢斯交通为提格兰二世所杀，前69年）与马尼萨鲁斯（与奥斯罗伊斯一世交战，115年）二王，相隔一世纪，且戈尔迪耶内多为亚美尼亚或帕提亚之附属：未见两位相继之王（S193）'),
       dict(name_en='Pontus under Pharnaces II and the kings set up by Rome', name_zh='法尔纳克二世与罗马所立诸王治下之本都', start=-63, end=62, outcome='i5_v1', related_polity_id=PON, source='enwiki;' + RHM,
            reason_en='Pharnaces II, Mithridates VI\'s son and king of the Bosporus, reconquered Pontus for less than a year (48–47, defeated at Zela: I3); the eastern half was then given by Antony and the emperors to Darius, Polemon I, Pythodoris and Polemon II until Nero annexed it (62): kings appointed at will (V1) (S193)',
            reason_zh='米特里达梯六世之子、博斯普鲁斯王法尔纳克二世收复本都不足一年（前48—前47年，败于泽拉：I3）；此后东半部由安东尼与诸帝授予大流士、波勒蒙一世、皮托多丽丝与波勒蒙二世，至尼禄吞并（62年）：随意任命之王（V1）（S193）'),
       dict(name_en='Characene under Arsacid appointees', name_zh='阿萨息斯所立之查拉塞内', start=131, end=222, outcome='i5_v1', related_polity_id=CHA, source='enwiki;' + IRCH,
            reason_en='After the Attambelid line ended (c. 117), Meredates, a son of Pacorus II, ruled Characene from c. 131 until Vologases IV drove him out (151) and appointed his own relative Orabazes II; the kings to Ardashir I\'s conquest (222) were Parthian appointees (V1) (S193)',
            reason_zh='阿塔姆贝洛斯一系约117年告终后，帕科鲁斯二世之子梅雷达特斯约131年起统治查拉塞内，至沃洛加西斯四世逐之（151年）并立其亲族奥拉巴泽斯二世；至阿尔达希尔一世征服（222年）诸王皆帕提亚所立（V1）（S193）'),
       dict(name_en='Osroene under Ma\'nu IX and Abgar X', name_zh='马努九世与阿布加尔十世治下之奥斯若恩', start=214, end=242, outcome='i5_v1', related_polity_id=OSR, source='enwiki;' + IRAB,
            reason_en='After Caracalla made Edessa a colonia (214), Ma\'nu IX ruled at most in name, and Gordian III\'s restoration of Abgar X (239/240–242) ended with his removal to Rome: kings in name only, set up and removed by Rome (V1) (S193)',
            reason_zh='卡拉卡拉以埃德萨为殖民市（214年）后，马努九世至多仅具王名；戈尔迪安三世复立阿布加尔十世（239/240—242年），终以其移居罗马而止：仅具王名，由罗马立废（V1）（S193）'),
       dict(name_en='Adiabene after Trajan', name_zh='图拉真以后之阿迪亚贝内', start=117, end=262, outcome='i4', related_polity_id=ADI, source='enwiki;' + IRAD,
            reason_en='Kings of Adiabene are named one at a time: an ally of Pescennius Niger (195), Atilu (a statue at Hatra, 231–237) and the Sasanian prince Ardashir (260); the Chronicle of Arbela\'s names are doubted: no succession can be dated (S193)',
            reason_zh='阿迪亚贝内之王仅零星见载：佩斯切尼乌斯·尼格尔之盟友（195年）、阿提卢（哈特拉之雕像，231—237年）与萨珊王子阿尔达希尔（260年）；阿尔贝拉编年史所载之名存疑：无可纪年之相继（S193）'),
       dict(name_en='Judea under Hyrcanus II (Roman high priest and ethnarch)', name_zh='许尔堪二世治下之犹太（罗马治下之大祭司与族长）', start=-63, end=-40, outcome='i2_t2', related_polity_id=HAS, source='enwiki;' + LHAS,
            reason_en='Pompey left Hyrcanus II as high priest without the royal title under the governor of Syria; Gabinius divided the land into five councils (57) and Caesar made Hyrcanus ethnarch with Antipater as procurator (47): Rome held supreme authority over the government (T2) (S193)',
            reason_zh='庞培使许尔堪二世为大祭司而去王号，受叙利亚总督节制；加比尼乌斯分其地为五议会（前57年），凯撒以许尔堪为族长、安提帕特为督办（前47年）：罗马握有对其政府之最高权力（T2）（S193）'),
       dict(name_en='Persis under the frataraka as Seleucid governors', name_zh='塞琉古总督身份之弗拉塔拉卡治下之波西斯', start=-295, end=PS_START, outcome='i1', related_polity_id=SEL, source='enwiki;' + IRFR,
            reason_en='Baydad and his successors bore the title frataraka ("governor") and, after the first series, the satrap\'s tiara (Iranica); Wiesehöfer reads them as Seleucid representatives until independence (S193 D8 ' + SW['D8'] + ')',
            reason_zh='巴伊达德及其后继者称弗拉塔拉卡（“总督”），首批钱币之后戴总督之冠（伊朗百科全书）；维泽霍费尔视之为塞琉古之代表，至其独立（S193 D8 ' + SW['D8'] + '）'),
       dict(name_en='Elymaean risings under the Parthians (Darius Soter, Pittit)', name_zh='帕提亚治下之埃利迈斯起事（大流士“救主”、皮提特）', start=-129, end=-124, outcome='i3', related_polity_id=PAR, source='enwiki;' + IREL,
            reason_en='Darius Soter (c. 129) and Pittit (125–124), who was defeated by Hyspaosines\' generals, held Elymais against the Parthians for less than a year each (S193)',
            reason_zh='大流士“救主”（约前129年）与为许斯帕奥西内斯诸将所败之皮提特（前125—前124年）各据埃利迈斯抗帕提亚不足一年（S193）')]
if not A3:
    REC.append(dict(name_en='Rising of Aristonicus (Eumenes III)', name_zh='阿里斯东尼科斯（欧迈尼斯三世）之起事', start=-133, end=-129, outcome='non_polity', related_polity_id=PER, source='enwiki;' + LATT,
                    reason_en='Aristonicus, whose claim to be a son of Eumenes II is uncertain, raised the countryside and freed slaves ("Heliopolitans") against the bequest; he never held Pergamon (S193 D3 b)',
                    reason_zh='阿里斯东尼科斯自称欧迈尼斯二世之子，其说不确，发动乡民与被释奴（“太阳城民”）抗遗赠；其从未据帕加马（S193 D3 b）'))
if not A4:
    REC.append(dict(name_en='Antigonus II\'s kingship in Jerusalem', name_zh='安提柯二世于耶路撒冷之王权', start=-40, end=-37, outcome='i2_t2', related_polity_id=HAS, source='enwiki;' + JEH,
                    reason_en='Antigonus II, son of Aristobulus II, was made king and high priest by the Parthian invaders (40) and fell to Herod and Rome (37); counted as part of the Roman-Parthian war, not a restoration (S193 D4 b)',
                    reason_zh='阿里斯托布鲁斯二世之子安提柯二世由入侵之帕提亚立为王兼大祭司（前40年），亡于希律与罗马（前37年）；视为罗马—帕提亚战争之一部，不作复国（S193 D4 b）'))
if not A6:
    REC += [dict(name_en='Ituraea (the tetrarchy of Chalcis)', name_zh='伊图利亚（哈尔基斯四分领）', start=-85, end=92, outcome='i5_v1', related_polity_id=ROMR, source='enwiki;' + HNCH,
                 reason_en='Tested (S184 C108): Ptolemy son of Mennaeus bought his tenure from Pompey (63) and Antony executed his son Lysanias (36); the later tetrarchs and the Herodian kings of Chalcis were Roman appointees (V1) (S193 D6 b)',
                 reason_zh='经检验（S184 C108）：门奈俄斯之子托勒密向庞培买得其位（前63年），安东尼处死其子吕萨尼亚斯（前36年）；其后之四分领主与哈尔基斯之希律家诸王皆罗马所立（V1）（S193 D6 b）'),
            dict(name_en='Emesa (the Emesene dynasty)', name_zh='埃美萨（埃美萨王朝）', start=-64, end=72, outcome='i5_v1', related_polity_id=ROMR, source='enwiki;' + LBDE,
                 reason_en='Tested (S184 C112): Sampsigeramus I was confirmed by Pompey (64), Antony executed Iamblichus I (31) and Augustus restored Iamblichus II (20); Roman client kings to the annexation (72) (V1) (S193 D6 b)',
                 reason_zh='经检验（S184 C112）：桑普西格拉莫斯一世为庞培所确认（前64年），安东尼处死扬布利科斯一世（前31年），奥古斯都复立扬布利科斯二世（前20年）；至吞并（72年）皆罗马附庸王（V1）（S193 D6 b）')]
if not A7:
    REC.append(dict(name_en='Odaenathus\' command of the Roman East', name_zh='奥登纳图斯统辖罗马东方', start=260, end=270, outcome='i1', related_polity_id=ROME, source='enwiki;' + LPAL,
                    reason_en='Odaenathus and Vaballathus held the East as Rome\'s dux and corrector totius Orientis, loyal to Gallienus, until the break with Rome (270) (S193 D7 b)',
                    reason_zh='奥登纳图斯与瓦巴拉图斯以罗马之统帅与全东方匡正者之身份统辖东方，效忠加里恩努斯，至与罗马决裂（270年）（S193 D7 b）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', region_id=WA, **r)

# ------------------------------------------------------------------ 8. administrations (W10): none — the lands pass to Rome, Parthia and the Sasanians, polities in the data

# ------------------------------------------------------------------ 9. relations
REL = [(BIT, ROMR, 'merged_into', -74, '', 'Nicomedes IV left his kingdom to Rome.', '尼科美德四世遗国于罗马。', 'certain'),
       (PER, SEL, 'vassal_of', -281, -261, 'Philetaerus offered his services to Seleucus and his heirs; nominal suzerainty until Eumenes I\'s victory.', '菲莱泰罗斯奉事塞琉古及其后嗣；名义宗主关系至欧迈尼斯一世之胜。', 'probable'),
       (PER, ROMR, 'merged_into', PE_END, '', 'Rome took the kingdom by Attalus III\'s bequest and made it the province of Asia.', '罗马依阿塔罗斯三世之遗赠得其国，设亚细亚行省。', 'certain'),
       (PON, ROMR, 'merged_into', -63, '', 'Pompey annexed western Pontus to the province of Bithynia and Pontus.', '庞培并西本都于比提尼亚与本都行省。', 'certain'),
       (PAR, SEL, 'split_from', -247, '', 'Arsaces I founded his kingdom on the Seleucid frontier and took the satrapy of Parthia.', '阿尔沙克一世于塞琉古边境建国，取帕提亚行省。', 'probable'),
       (PAR, SAS, 'merged_into', 224, '', 'Ardashir I overthrew the Arsacids.', '阿尔达希尔一世推翻阿萨息斯家。', 'certain'),
       (HAS, SEL, 'split_from', -142, '', 'Simon won freedom from Seleucid tribute.', '西门使犹太免于塞琉古之贡。', 'certain'),
       (HAS, SEL, 'vassal_of', -134, -129, 'Antiochus VII made Judea tributary again until his death.', '安条克七世复使犹太纳贡，至其死。', 'probable'),
       (HAS, ROMR, 'merged_into', -37 if A4 else -63, '', 'Rome took Jerusalem and gave Judea to Herod.' if A4 else 'Pompey took Jerusalem.', '罗马取耶路撒冷，以犹太予希律。' if A4 else '庞培取耶路撒冷。', 'certain'),
       (HAT, PAR, 'vassal_of', 100, 224, 'Lords and kings subordinate to the Parthian king of kings (Iranica).', '奉帕提亚万王之王之领主与国王（伊朗百科全书）。', 'probable'),
       (HAT, SAS, 'merged_into', 241, '', 'Shapur I took and destroyed Hatra.', '沙普尔一世攻陷并毁哈特拉。', 'certain'),
       (OSR, SEL, 'split_from', -132, '', 'The Abgarid kingdom arose as Seleucid power east of the Euphrates collapsed.', '塞琉古于幼发拉底河以东之势力崩溃之际阿布加尔王国兴起。', 'probable'),
       (OSR, ARM, 'vassal_of', -83, -69, 'Abgar I was Tigranes II\'s ally and tributary.', '阿布加尔一世为提格兰二世之盟友与纳贡者。', 'disputed'),
       (OSR, PAR, 'vassal_of', -53, 116, 'A Parthian vassal for most of the time from Carrhae to Trajan.', '自卡莱至图拉真之大部分时间为帕提亚附庸。', 'probable'),
       (OSR, ROME, 'vassal_of', 165, 214, 'A Roman client kingdom after Lucius Verus\' war.', '卢西乌斯·维鲁斯之战后为罗马附庸王国。', 'probable'),
       (OSR, ROME, 'merged_into', 214, '', 'Caracalla made Edessa a colonia.', '卡拉卡拉以埃德萨为殖民市。', 'certain'),
       (ADI, PAR, 'vassal_of', -30, 116, 'A Parthian vassal kingdom.', '帕提亚附庸王国。', 'probable'),
       (ADI, ROME, 'merged_into', 116, '', 'Trajan joined Adiabene to the province of Assyria.', '图拉真并阿迪亚贝内于亚述行省。', 'probable'),
       (CHA, SEL, 'split_from', -141, '', 'Hyspaosines, the Seleucid satrap, held the province on his own.', '塞琉古总督许斯帕奥西内斯自据其省。', 'probable'),
       (CHA, PAR, 'vassal_of', -124, 117, 'A Parthian vassal after Hyspaosines.', '许斯帕奥西内斯之后为帕提亚附庸。', 'probable'),
       (EL1, SEL, 'split_from', -147, '', 'Kamnaskires I took Susiana from the Seleucids.', '卡姆纳斯基雷斯一世自塞琉古手中取苏西亚那。', 'probable'),
       (EL1, PAR, 'merged_into', -132, '', 'The Parthians conquered Elymais.', '帕提亚征服埃利迈斯。', 'probable'),
       (ELY, PAR, 'vassal_of', -82, 221 if A5 else 75, 'A Parthian vassal kingdom.', '帕提亚附庸王国。', 'probable'),
       (PRS, SEL, 'split_from', PS_START, '', 'The frataraka threw off Seleucid rule.', '弗拉塔拉卡摆脱塞琉古统治。', 'disputed'),
       (PRS, PAR, 'vassal_of', -140, 210, 'Mithridates I left the dynasts in office as vassals (Strabo).', '米特里达梯一世留其王侯为附庸（斯特拉波）。', 'probable'),
       (PRS, SAS, 'succeeded_by', '', '', 'Pabag and Shapur of the Sasanian house took Persis; Ardashir I founded the Sasanian Empire.', '萨珊家之帕巴格与沙普尔取波西斯；阿尔达希尔一世建萨珊帝国。', 'probable'),
       (PAL, ROME, 'merged_into', 273, '', 'Aurelian destroyed Palmyra.', '奥勒良毁帕尔米拉。', 'certain')]
if A5:
    REL.append((ELY, SAS, 'merged_into', '', '', 'Ardashir I conquered Elymais (221/222, before his coronation as king of kings).', '阿尔达希尔一世征服埃利迈斯（221/222年，在其加冕为万王之王以前）。', 'probable'))
else:
    REL += [(EL3, PAR, 'vassal_of', 75, 221, 'A Parthian vassal kingdom.', '帕提亚附庸王国。', 'probable'), (EL3, SAS, 'merged_into', '', '', 'Ardashir I conquered Elymais (221/222, before his coronation as king of kings).', '阿尔达希尔一世征服埃利迈斯（221/222年，在其加冕为万王之王以前）。', 'probable'),
            (ELY, EL3, 'succeeded_by', 75, '', 'An Arsacid cadet line replaced the Kamnaskirids.', '阿萨息斯旁支取代卡姆纳斯基雷斯家。', 'probable')]
if A7:
    REL.append((PAL, ROME, 'split_from', 260, '', 'Odaenathus took command of the East after Valerian\'s capture.', '瓦勒良被俘后奥登纳图斯统辖东方。', 'probable'))
else:
    REL.append((PAL, ROME, 'split_from', 270, '', 'Zenobia broke with Rome.', '芝诺比娅与罗马决裂。', 'certain'))
if A6:
    REL += [(ITU, ROMR, 'vassal_of', -63, -36, 'Ptolemy bought Pompey\'s confirmation.', '托勒密向庞培买得确认。', 'probable'),
            (EMS, ROMR, 'vassal_of', -64, -31, 'A client of Rome from Pompey\'s settlement.', '自庞培之安排起为罗马附庸。', 'probable')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(BIT, 'Kingdom of Bithynia', 'same', 'Q3762571', f'Snapshots 333–67 BCE (14.5–30.2 thousand km²); the data has {"c. 376" if A1 else "297"}–74 BCE with a gap 88–85 (date_check: Cliopatria starts at 333 and runs to 67)',
   f'快照前333—前67年（1.45万至3.02万平方公里）；本数据为{"约前376" if A1 else "前297"}—前74年，前88—前85年中断（date_check：Cliopatria始于前333年，延至前67年）')
CW(PER, 'Kingdom of Pergamon', 'same', 'Q2022162', f'Snapshots 279–127 BCE (7.5–176 thousand km²); the data has 282–{-PE_END} BCE', f'快照前279—前127年（0.75万至17.6万平方公里）；本数据为前282—前{-PE_END}年')
CW(PON, 'Kingdom of Pontus', 'same', 'Q7380487', f'Snapshots 281 BCE – 67 CE (80–585 thousand km²); the data has {-PO_START}–63 BCE (date_check: Cliopatria continues under the Roman-appointed kings)',
   f'快照前281—67年（8万至58.5万平方公里）；本数据为前{-PO_START}—前63年（date_check：Cliopatria延续至罗马所立诸王）')
CW(PAR, 'Parthian Empire', 'same', 'Q1986139', 'Snapshots 239 BCE – 237 CE (254–3,054 thousand km²); the data has c. 247 BCE – 224 CE (date_check: Cliopatria runs to 237)',
   '快照前239—237年（25.4万至305.4万平方公里）；本数据为约前247—224年（date_check：Cliopatria延至237年）')
CW(HAS, 'Judea', 'part', 'Q104028', 'The Hasmonean part (142–63' + (' and 40–37' if A4 else '') + ' BCE) of Cliopatria\'s "Judea" (144 BCE – 5 CE), which includes the Herodian kingdom',
   'Cliopatria“Judea”（前144—5年，含希律王国）之哈斯蒙尼部分（前142—前63年' + ('及前40—前37年' if A4 else '') + '）')
CW(OSR, 'Kingdom of Osroene', 'same', 'Q237234', 'Snapshots 63 BCE – 214 CE (50.1–50.3 thousand km²); the data has c. 132 BCE – 214 CE with gaps 116–123 and 163–165 (date_check: Cliopatria starts at 63 BCE)',
   '快照前63—214年（5.01万至5.03万平方公里）；本数据为约前132—214年，116—123年与163—165年中断（date_check：Cliopatria始于前63年）')
CW(ADI, 'Kingdom of Adiabene', 'same', 'Q149747', 'Snapshots 63 BCE – 370 CE (13.3–13.8 thousand km²); the data has c. 30 BCE – 116 CE (date_check: Cliopatria runs to 370)',
   '快照前63—370年（1.33万至1.38万平方公里）；本数据为约前30—116年（date_check：Cliopatria延至370年）')
CW(PAL, 'Palmyrene Empire', 'same', 'Q877875', f'Snapshots 261–269 CE (939–1,043 thousand km²); the data has {PA_START}–273 CE (date_check: Cliopatria stops before the conquest of Egypt)',
   f'快照261—269年（93.9万至104.3万平方公里）；本数据为{PA_START}—273年（date_check：Cliopatria止于征服埃及以前）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #9 Achaemenid Empire 522–404, #20 Roman Empire,
#     #6 Western Qin (typical small state), #19 Athens (small and rich); small vassal kingdoms default to C (G5) with B where a record shows more.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
SCo = g('C', 'Ordinary for the Hellenistic and Parthian Near East.', '希腊化与帕提亚近东之一般水平。')
GC = g('C', 'Hereditary kingship with a small court.', '世袭王权，宫廷规模小。')
CU = g('C', 'Temples and coinage in the regional tradition.', '神庙与钱币，属地区传统。')
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
TRI = g('C', 'A vassal of a greater power.', '大国之附庸。')
CAR = g('B', 'A caravan or Gulf trade centre with its own coinage.', '有自铸钱币之商队或海湾贸易中心。')
RT = {}
BIT_PH = [CC(le('C', 'a rural Thracian principality.', '色雷斯乡村王侯国。'), g('C', 'Held off the Persian satraps and Calas.', '拒波斯总督与卡拉斯。'), le('C', 'no monuments known.', '不知有纪念性建筑。'), TC, GC, SCo),
          CC(le('C', 'farming and the Greek coast.', '农业与希腊沿海。'), g('C', 'Fought Lysimachus and Antiochus I\'s generals.', '与利西马科斯及安条克一世诸将交战。'), CU, TC, GC, SCo),
          CC(g('C', 'Nicomedia founded on the Gulf of Astacus.', '于阿斯塔科斯湾建尼科米底亚。'), g('C', 'Brought in the Galatians; dynastic wars.', '引入加拉太人；王朝内战。'), g('C', 'Royal coinage and Greek cities.', '王室钱币与希腊城市。'), TC, GC, SCo),
          CC(g('B', 'Royal coinage and new cities (Prusa, Apamea).', '王室钱币与新城（普鲁萨、阿帕米亚）。'), g('B', 'Wars with Byzantium, Heraclea and Pergamon.', '与拜占庭、赫拉克利亚、帕加马交战。'), g('C', 'Hannibal sheltered at court.', '汉尼拔避居宫廷。'), TC, GC, SCo),
          CC(g('B', 'A prosperous Roman ally with fine royal coinage.', '富庶之罗马盟友，王室钱币精良。'), g('C', 'Lost repeatedly to Pontus.', '屡败于本都。'), CU, TC, GC, SCo),
          CC(g('C', 'Ruined by war and Roman debts.', '为战争与罗马债务所困。'), le('C', 'no wars of its own.', '无自身战争。'), CU, TC, GC, SCo)]
RT[BIT] = BIT_PH if A1 else BIT_PH[1:]
RT[PER] = [CC(g('B', 'Lysimachus\' treasure of 9,000 talents.', '利西马科斯之九千塔兰特宝库。'), g('C', 'Defended Cyzicus against the Galatians.', '助基齐库斯抗加拉太人。'), CU, TC, GC, SCo),
           CC(g('B', 'Royal coinage and garrisons.', '王室钱币与戍守。'), g('C', 'Defeated Antiochus I near Sardis.', '于萨第斯附近败安条克一世。'), CU, TC, GC, SCo),
           CC(g('B', 'Revenue from the Caicus valley and allied cities.', '凯科斯河谷与盟城之岁入。'), g('B', 'Beat the Galatians; fought Hierax and Achaeus.', '败加拉太人；与希拉克斯及阿凯厄斯交战。'),
              g('B', 'The Pergamene Gauls and royal patronage.', '帕加马高卢人群像与王室庇护。'), TC, g('C', 'Personal kingship over allied Greek cities.', '对盟属希腊城市之个人王权。'), SCo),
           CC(g('A', 'Silver mines, parchment, textiles and the cistophoric coinage.', '银矿、羊皮纸、纺织与箱币。'), g('B', 'Won Magnesia with Rome; wars with Prusias and Pharnaces.', '随罗马胜于马格尼西亚；与普鲁西亚斯及法尔纳克交战。'),
              g('A', 'The Great Altar and the library, second only to Alexandria.', '大祭坛与图书馆，仅次于亚历山大里亚。'), g('B', 'Parchment and terraced city building.', '羊皮纸与梯台式城市营建。'), g('B', 'Royal administration of a large Asian realm.', '对广大亚细亚疆土之王室行政。'), SCo),
           CC(g('A', 'Wealth of the province-to-be of Asia.', '日后亚细亚行省之财富。'), g('C', 'A Roman client; Aristonicus\' war.', '罗马附庸；阿里斯东尼科斯之战。'), g('B', 'Attalid gifts to Athens (the Stoa of Attalus).', '阿塔罗斯家馈赠雅典（阿塔罗斯柱廊）。'), g('B', 'Attalid engineering (the Pergamon aqueduct).', '阿塔罗斯家之工程（帕加马水道）。'), GC, SCo)]
RT[PON] = [CC(le('C', 'inland Pontus and Paphlagonia.', '本都内陆与帕夫拉戈尼亚。'), g('C', 'Won a realm from Cimiata.', '自基米亚塔开拓王国。'), CU, TC, GC, SCo) if A2 else
           CC(le('C', 'inland Pontus.', '本都内陆。'), g('C', 'Allied with the Galatians against Ptolemaic forces.', '联加拉太人抗托勒密军。'), CU, TC, GC, SCo),
           CC(le('C', 'farming and metals of the Pontic valleys.', '本都河谷之农业与金属。'), le('C', 'no major wars recorded.', '无大战记载。'), g('C', 'Royal tombs at Amaseia.', '阿马西亚王陵。'), TC, GC, SCo),
           CC(g('B', 'Sinope and the Black Sea trade.', '锡诺普与黑海贸易。'), g('C', 'Lost the war of 183–179.', '败于前183—前179年之战。'), CU, TC, GC, SCo),
           CC(g('B', 'The Black Sea grain and metal trade.', '黑海之谷物与金属贸易。'), g('A', 'Overran Asia and Greece; fought Rome three times.', '席卷亚细亚与希腊；三度与罗马交战。'), g('B', 'Hellenistic court at Sinope.', '锡诺普之希腊化宫廷。'),
              g('B', 'Large fleets and scythed chariots.', '庞大舰队与镰刀战车。'), g('B', 'A multi-ethnic realm round the Black Sea.', '环黑海之多民族疆域。'), SCo)]
PCU = g('B', 'Parthian art and Hellenistic city life.', '帕提亚艺术与希腊化城市生活。')
PTE = g('B', 'Cataphracts and horse archery.', '重装骑兵与骑射。')
PGV = g('B', 'King of kings over vassal kingdoms and great families.', '万王之王统辖附庸王国与大族。')
RT[PAR] = [CC(le('C', 'a regional kingdom of north-eastern Iran.', '伊朗东北之地区王国。'), g('B', 'Took Parthia and Hyrcania; resisted Antiochus III.', '取帕提亚与赫卡尼亚；抗安条克三世。'), le('C', 'Nisa only partly known.', '尼萨仅部分可知。'), TC, GC, SCo),
           CC(g('A', 'Took the wealth of Media and Babylonia.', '取米底与巴比伦尼亚之财富。'), g('A', 'Conquered Media and Mesopotamia; beat Antiochus VII.', '征服米底与美索不达米亚；败安条克七世。'), PCU, PTE, PGV, SCo),
           CC(g('A', 'The Silk Road trade between Rome and China.', '罗马与中国之间之丝路贸易。'), g('A', 'Subdued the Saka; vassals from Armenia to the Indus.', '降服塞种；附庸自亚美尼亚至印度河。'), PCU, PTE, g('A', 'King of kings over a ring of vassal kingdoms.', '万王之王统辖一圈附庸王国。'), SCo),
           CC(g('B', 'Trade continued through civil wars.', '内战中贸易延续。'), g('C', 'Lost lands to Tigranes II; rival kings.', '失地于提格兰二世；诸王对立。'), PCU, PTE, g('C', 'Rival kings weakened the court.', '诸王对立削弱宫廷。'), SCo),
           CC(g('A', 'Ctesiphon and Seleucia at the heart of the Silk Road.', '泰西封与塞琉西亚居丝路之中枢。'), g('A', 'Destroyed Crassus and Antony.', '歼克拉苏与安东尼之军。'), PCU, PTE, PGV, SCo),
           CC(g('A', 'The Silk Road trade with Han China.', '与汉朝之丝路贸易。'), g('B', 'Held Armenia against Rome under Artabanus II.', '阿尔达班二世时据亚美尼亚抗罗马。'), PCU, PTE, g('C', 'Pretenders raised in Rome; civil wars.', '罗马所养之觊觎者；内战。'), SCo),
           CC(g('A', 'Trade with Rome, India and China (Gan Ying\'s embassy, 97).', '与罗马、印度、中国之贸易（甘英出使，97年）。'), g('B', 'Won Armenia (63); lost Ctesiphon to Trajan.', '得亚美尼亚（63年）；泰西封失于图拉真。'), PCU, PTE, PGV, SCo),
           CC(g('B', 'Trade hurt by Roman sacks of Ctesiphon.', '贸易为罗马屡劫泰西封所损。'), g('B', 'Fought Rome in 161–166 and 197–198.', '161—166年与197—198年与罗马交战。'), PCU, PTE, g('C', 'Civil war of Vologases VI and Artabanus IV.', '沃洛加西斯六世与阿尔达班四世之内战。'), SCo)]
RT[HAS] = [CC(g('C', 'Judean farming and the Temple economy.', '犹太农业与圣殿经济。'), g('B', 'Conquered Idumea and Samaria.', '征服以土买与撒马利亚。'), g('B', 'The Hasmonean Temple state; 1 Maccabees.', '哈斯蒙尼圣殿国家；《马加比一书》。'), TC,
              g('B', 'A priestly state with a council of elders.', '设长老会议之祭司国家。'), SCo),
           CC(g('B', 'Coastal cities and the Nabataean trade routes.', '沿海城市与纳巴泰商路。'), g('B', 'Jannaeus\' wars from Gaza to the Golan.', '雅内乌斯自加沙至戈兰之战。'), g('B', 'Royal coinage in Hebrew and Greek.', '希伯来文与希腊文王室钱币。'), TC,
              g('C', 'Civil war with the Pharisees.', '与法利赛人之内战。'), SCo),
           CC(g('C', 'Prosperity under Salome Alexandra.', '莎乐美·亚历山德拉治下之繁荣。'), g('C', 'Civil war between her sons.', '其子之间之内战。'), CU, TC, GC, SCo)] + ([
           CC(le('C', 'war damage.', '战乱破坏。'), g('C', 'Held Jerusalem against Herod for three years.', '据耶路撒冷抗希律三年。'), CU, TC, g('C', 'A king set up by the Parthians.', '帕提亚所立之王。'), SCo)] if A4 else [])
RT[HAT] = [CC(CAR, g('B', 'Withstood Trajan\'s siege.', '抵御图拉真之围。'), g('B', 'The great temenos and its statuary.', '大圣域及其雕像。'), g('B', 'Double walls with 160 towers.', '设一百六十塔之双重城墙。'), GC, SCo),
           CC(CAR, g('B', 'Withstood Severus twice and Ardashir I.', '两度抵御塞维鲁并抵御阿尔达希尔一世。'), g('B', 'Temples of Shamash and Allat; about 500 inscriptions.', '沙玛什与阿拉特神庙；约五百件铭文。'), g('B', 'Double walls with 160 towers.', '设一百六十塔之双重城墙。'), GC, SCo)]
RT[OSR] = [CC(le('C', 'the Edessa plain.', '埃德萨平原。'), TRI, CU, TC, GC, SCo),
           CC(g('C', 'A crossroads of the Euphrates trade.', '幼发拉底河贸易之十字路口。'), TRI, g('B', 'Early Syriac inscriptions.', '早期叙利亚文铭文。'), TC, GC, SCo),
           CC(g('C', 'Edessa\'s markets.', '埃德萨之市场。'), TRI, g('B', 'Old Syriac inscriptions and mosaics.', '古叙利亚文铭文与镶嵌画。'), TC, GC, SCo),
           CC(g('C', 'Edessa\'s markets.', '埃德萨之市场。'), TRI, g('B', 'Old Syriac inscriptions and mosaics.', '古叙利亚文铭文与镶嵌画。'), TC, GC, SCo),
           CC(g('C', 'Edessa\'s markets.', '埃德萨之市场。'), TRI, g('B', 'Bardaisan at the court of Abgar VIII; the Syriac literary tradition.', '阿布加尔八世宫廷之巴戴桑；叙利亚文学传统。'), TC, GC, SCo)]
RT[ADI] = [CC(le('C', 'the plain of Arbela.', '阿尔贝拉平原。'), TRI, CU, TC, GC, SCo),
           CC(g('C', 'Arbela and the Tigris trade.', '阿尔贝拉与底格里斯河贸易。'), g('C', 'Repelled Tigranes VI; fought Trajan.', '击退提格兰六世；抗图拉真。'), g('B', 'Royal conversion to Judaism; Queen Helena\'s works in Jerusalem.', '王室改宗犹太教；王后海伦娜于耶路撒冷之营建。'), TC, GC, SCo)]
RT[CHA] = [CC(CAR, g('C', 'Took Babylon briefly (127).', '一度取巴比伦（前127年）。'), CU, TC, GC, SCo),
           CC(CAR, TRI, CU, TC, GC, SCo),
           CC(CAR, g('C', 'Fought Elymais; submitted to Trajan.', '攻埃利迈斯；降于图拉真。'), CU, TC, GC, SCo)]
RT[EL1] = [CC(le('C', 'the Elymaean highlands and Susa.', '埃利迈斯山区与苏萨。'), g('C', 'Took Susa; resisted Parthia.', '取苏萨；抗帕提亚。'), CU, TC, GC, SCo)]
RT[ELY] = [CC(le('C', 'highland herding and farming.', '山区畜牧与农业。'), TRI, CU, TC, GC, SCo)] + ([
           CC(le('C', 'highland herding and farming.', '山区畜牧与农业。'), TRI, g('B', 'The rock reliefs of Tang-e Sarvak and the Shami bronze.', '坦格萨尔瓦克岩刻与沙米铜像。'), TC, GC, SCo)] if A5 else [])
if EL3:
    RT[EL3] = [CC(le('C', 'highland herding and farming.', '山区畜牧与农业。'), TRI, g('B', 'The rock reliefs of Tang-e Sarvak and the Shami bronze.', '坦格萨尔瓦克岩刻与沙米铜像。'), TC, GC, SCo)]
RT[PRS] = [CC(le('C', 'Fars and the Persepolis plain.', '法尔斯与波斯波利斯平原。'), le('C', 'no wars recorded.', '无战争记载。'), g('C', 'Coins recalling the Achaemenids.', '追念阿契美尼德之钱币。'), TC, GC, SCo),
           CC(le('C', 'Fars and the Persepolis plain.', '法尔斯与波斯波利斯平原。'), TRI, g('C', 'Persian royal coinage keeping the Achaemenid memory.', '保存阿契美尼德记忆之波斯王室钱币。'), TC, GC, SCo)]
PLX = CC(g('A', 'Controlled the trade of the Roman East and Egypt.', '掌控罗马东方与埃及之贸易。'), g('A', 'Took Egypt and Asia Minor from Rome.', '自罗马手中取埃及与小亚细亚。'), g('B', 'Palmyrene temples and Longinus at court.', '帕尔米拉神庙与宫廷之朗吉努斯。'), g('B', 'Cataphracts and archers.', '重装骑兵与弓手。'), g('B', 'A Palmyrene court ruling Roman provinces.', '统治罗马诸省之帕尔米拉宫廷。'), SCo)
RT[PAL] = ([CC(g('B', 'The caravan trade of Palmyra.', '帕尔米拉之商队贸易。'), g('A', 'Defeated Shapur I and reached Ctesiphon twice.', '败沙普尔一世，两度兵临泰西封。'), g('B', 'The temples of Bel and Baalshamin.', '贝勒与巴力沙明神庙。'), g('B', 'Cataphracts and archers.', '重装骑兵与弓手。'),
               g('B', 'Commanded the Roman East as corrector.', '以匡正者之身份统辖罗马东方。'), SCo)] if A7 else []) + [PLX]
if A6:
    RT[ITU] = [CC(le('C', 'the Beqaa and the Lebanon.', '贝卡谷地与黎巴嫩山。'), g('C', 'Raided Damascus and the coast.', '侵扰大马士革与沿海。'), CU, TC, GC, SCo)]
    RT[EMS] = [CC(le('C', 'the middle Orontes.', '奥龙特斯河中游。'), g('C', 'Fought for Caesar at Alexandria.', '于亚历山大里亚为凯撒而战。'), CU, TC, GC, SCo)]
RSRC = {BIT: 'enwiki;' + DGRN, PER: 'enwiki;' + LATT, PON: 'enwiki;' + RHM, PAR: 'enwiki;' + LARS, HAS: 'enwiki;' + LHAS, HAT: 'enwiki;' + IRHA,
        OSR: 'enwiki;' + IRAB, ADI: 'enwiki;' + IRAD, CHA: 'enwiki;' + IRCH, EL1: 'enwiki;' + IREL, ELY: 'enwiki;' + IREL, PRS: 'enwiki;' + IRFR, PAL: 'enwiki;' + LPAL}
for x, s_ in ((EL3, IREL), (ITU, HNCH), (EMS, LBDE)):
    if x:
        RSRC[x] = 'enwiki;' + s_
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
for pid in GRADED:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
