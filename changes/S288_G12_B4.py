"""S288 — S3-G12-B4: the Ptolemies, Cyrene, Carthage, Numidia and Mauretania (c. 814 BCE – 30 BCE) — the Ptolemaic Kingdom (P00108),
Carthage (P00064), Numidia (P00123) and Mauretania (P00118); Battiad Cyrene and the Masaesyli added (S284 C017, C026); the Pentapolis
after the monarchy, Magas, Ptolemy VIII and Apion in Cyrene, the Theban revolt of 205–186, the Garamantes, the Massylii before Masinissa,
Bogud's Mauretania and the Barcid domain tested (S284 C019, C020, C022, C024, C025, C027, C029). Standards v1.59.
Every ruler row checked against the English Wikipedia lists ("Ptolemaic dynasty", "List of kings of Cyrene", "List of monarchs of
Carthage", "Magonids", "List of kings of Numidia", "Mauretania" (Monarchs)) and the king articles' infoboxes, read in the built-in browser
(2026-11-24), and against an independent list: Livius ("Ptolemaic kings and queens"; "Cyrene"), the History Files ("Carthage"), the
African king lists of "Crisis of Rome" (erenow, Numidia and the Mauri) and Britannica (the Battiads; Bocchus II).
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, five added polities (Battiad Cyrene and the Masaesyli
from the screening; D1 a the Theban kingdom of the Great Revolt; D2 a the kingdom of Magas; D7 a the Garamantes), relations,
administrations (W10: Carthaginian Iberia, Sicily and Sardinia; Roman Africa, Africa Nova, Cyrenaica, Egypt and Mauretania), crosswalk
(Cliopatria v0.21, cloned 2026-11-24) and ratings (rubric v2.1; anchors no. 9, 14, 19 and 20 compared). No flag is attested (§7c strict).
PROPOSED 2026-11-24 (S288). Report notes/sessions/2026-11-24-S288-G12-B4.md. Template: changes/S287_G12_B3.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Theban revolt of Horwennefer and Ankhwennefer, 205–186 BCE (S284 C027): 'a' added as a polity (native pharaohs with documents
     dated by their own years, Thebes and the Thebaid held 205–c. 199 and again to 191; the Khababash precedent, S286) | 'b' recorded i3.
  D2 Magas' kingdom of Cyrene, c. 276–246 BCE (S284 C024): 'a' added (a prince of the house who crowned himself, made war on Ptolemy II and
     treaties of his own for about 30 years: S184 R4 a, no recognised head) | 'b' recorded i1 (a Ptolemaic eparchy under a royal governor).
  D3 The Massylii before Masinissa (S284 C025): 'a' an earlier span of Numidia, c. 213–205 BCE (Gaia's house, §3.2), with a gap 205–203
     (Syphax's conquest) | 'b' Numidia keeps its start in 202, the Massylian kings in the note.
  D4 Carthage under the treaty of 201 BCE (war only with Rome's consent): 'a' read as a limit (T1 "limits"), the span kept to 146 (as
     the Antigonids under the peace of 196, S250) | 'b' fails I2 T1 from 201; end 201, "Nominal end: 146".
  D5 Mauretania's start: 'a' c. 110 BCE (Bocchus I; Baga, a single record in 206, recorded i4: the S227 reading of a record broken for
     over 25 years) | 'b' kept from Baga (c. 206; the stored −225 corrected).
  D6 Mauretania divided between Bocchus II and Bogud, 49–38 BCE (S284 C029): 'a' a phase of P00118 with two co-kings (brothers acting
     together, 11 years, reunited by Bocchus) | 'b' the partition reading (S170): P00118 ends in 49, eastern and western kingdoms added.
  D7 The Garamantes (S284 C019): 'a' added, c. 19 BCE – 669 CE (kings in Roman records of 19 BCE, 24, 69–70, c. 90 and 569 and in the Arab
     conquest of 666–669; foreign-records note v1.42) | 'b' recorded i4 (no king is named).
Run from the repo root:  python changes/S288_G12_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S288')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
PTO, CAR, NUM, MAU = 'P00108', 'P00064', 'P00123', 'P00118'
ACH, SEL, RRP, ROM, BYZ, UMA, SYR, D26 = 'P00085', 'P00106', 'P00089', 'P00142', 'P00176', 'P00286', 'P02122', 'P00077'
TAG = ('S3-G12-B4 (S288): ', 'S3-G12-B4（S288）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI = 'circa'
KG, QU, BA, BS, PH, RG, QR = 'title.king', 'title.queen', 'title.basileus', 'title.basilissa', 'title.pharaoh', 'title.regent', 'title.queen_regent'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    PL=('enwiki_ptolemies_g12b4', 'English Wikipedia, "Ptolemaic dynasty" (Rulers and consorts), "Ptolemaic Kingdom", and the infoboxes of the '
        'Ptolemaic rulers (Ptolemy I–XV, Ptolemy Epigonos, Cleopatra II, III, V, VI and VII, Berenice III and IV, Arsinoe IV), "Horwennefer", '
        '"Ankhwennefer (pharaoh)", "Ptolemy VIII Physcon" (read through the API in the built-in browser, S288)',
        'https://en.wikipedia.org/wiki/Ptolemaic_dynasty',
        'Ptolemy I king 305–282; Ptolemy II co-ruler from 285/284, sole 282–246; Ptolemy III 246–222; Ptolemy IV 221–204; Ptolemy V 204–180; '
        'Ptolemy VI 180–164 and 163–145; Ptolemy VIII 170–164, 145–131 and 127–116 (Cyrene 163–145); Cleopatra II 170–164, 163–127 (sole 131–127), '
        '124–116; Cleopatra III 142–131, 127–101; Ptolemy IX 116–107, 88–81; Ptolemy X 107–88; Berenice III 101–88, 81–80; Ptolemy XI 80; Ptolemy XII '
        '80–58, 55–51; Cleopatra V 79–69; Berenice IV 58–55 with Cleopatra VI 58–57; Cleopatra VII 51–30 with Ptolemy XIII 51–47, Arsinoe IV 48–47 '
        '(rival), Ptolemy XIV 47–44, Ptolemy XV 44–30. The Great Theban Revolt: Horwennefer 206/205–201/200, Ankhwennefer 201/200–187/186.'),
    LV=('livius_ptolemaic_rulers', 'Livius.org (J. Lendering), "Ptolemaic kings and queens" (web fetch, S288)',
        'https://www.livius.org/articles/dynasty/ptolemies/ptolemaic-kings-and-queens/',
        'Independent list for the Ptolemies with day dates: Ptolemy I late summer 306 – 27 January 282; Ptolemy II to 28 January 246; Ptolemy III '
        'to after 5 February 222; Ptolemy IV to before 8 September 204; Ptolemy V 29 November 205 – after 20 May 180; Ptolemy VI 180 – July 145; '
        'Ptolemy VIII before 8 August 145 – 28 June 116; Cleopatra III with Ptolemy IX 116–107 and Ptolemy X 107–101; Ptolemy X 101–88; Ptolemy IX '
        '88–81; Ptolemy XI 80; Ptolemy XII 80–58 and 55–51; Berenice IV 58–55; Cleopatra VII with Ptolemy XIII (51–47), XIV (47–44), XV (44–30).'),
    CY=('enwiki_cyrene_g12b4', 'English Wikipedia, "List of kings of Cyrene", "Battiadae", "Cyrene, Libya" (History), "Cyrenaica", "Magas of Cyrene", '
        '"Demetrius the Fair", "Berenice II", "Ptolemy Apion", "Ophellas" and the Battiad kings\' articles (read through the API in the built-in '
        'browser, S288)', 'https://en.wikipedia.org/wiki/List_of_kings_of_Cyrene',
        'Battiads 630–440: Battus I 630–600, Arcesilaus I 600–583, Battus II 583–560, Arcesilaus II 560–550, Learchus 550 (disputed), Battus III '
        '550–530, Arcesilaus III 530–515, Battus IV 515–465, Arcesilaus IV 465–440; Demonax\'s reform under Battus III; submission to Cambyses (525); '
        'Pheretima ruled until her death after Arcesilaus III; Aryandes sacked Barca (515); monarchy abolished c. 440. Ptolemaic from 322 (Ophellas '
        'governor to 308); Magas governor from c. 300, king 276–250 (coronation 283–280 or 276/274), treaty with the Oreioi as basileus; Demetrius '
        'the Fair 250–249; a koinon (Ecdelus, Demophanes) 249–246; Berenice II married Ptolemy III (246); Ptolemy VIII 163–145 (Roman settlement); '
        'Apion given Cyrene c. 105–101, bequeathed it to Rome (96).'),
    CL=('livius_cyrene', 'Livius.org, "Cyrene" (kings list) and "Cyrenaica" (search extract and web fetch, S288); Britannica, "Battiads" '
        '(search extract, S288)', 'https://www.livius.org/place/cyrene/',
        'Independent lists: Battus I c. 631–c. 599, Arcesilas I c. 599–c. 583, Battus II c. 583–c. 560, Arcesilas II c. 560–c. 550, Battus III '
        'c. 550–c. 530, Arcesilas III c. 530–c. 514, Battus IV c. 514–c. 470, Arcesilas IV c. 470–c. 440 (Livius); Britannica: the Battiads ruled '
        'for eight generations, until c. 440, when a democratic constitution was established. Livius "Cyrenaica": Ophellas, Ptolemy\'s strategos, '
        'united the towns in 322; Physcon governor from 163; Rome inherited Cyrene; a province with Crete from 74.'),
    CA=('enwiki_carthage_g12b4', 'English Wikipedia, "List of monarchs of Carthage" (tagged disputed), "Magonids", "Ancient Carthage" (history and '
        'government), "Barcids", "Carthaginian Iberia" (read through the API in the built-in browser, S288)',
        'https://en.wikipedia.org/wiki/List_of_monarchs_of_Carthage',
        'Until 308 executive power held by one person, the title most likely suffete: Dido c. 814–c. 760; Hanno I c. 580–c. 556; Malchus c. 556–c. 550; '
        'Magonids: Mago I c. 550–c. 530, Hasdrubal I c. 530–c. 510, Hamilcar I c. 510–480, Hanno II 480–440, Himilco I (in Sicily) 460–410, Hannibal I '
        '440–406, Himilco II 406–396, Mago II 396–375, Mago III 375–344, Hanno III 344–340; Hannonids: Hanno I [the Great] 340–337, Gisco 337–330, '
        'Hamilcar II 330–309, Bomilcar 309–308. After Himera (480) the king lost power to the council of elders; Bomilcar\'s failed coup (308) made '
        'Carthage a republic in name. Independent of Tyre by the mid-6th century; two suffetes, a council (Adirim) and an assembly.'),
    HC=('historyfiles_carthage', 'The History Files, "Carthage" (KingListsAfrica/AfricaCarthage.htm; web fetch, S288)',
        'https://www.historyfiles.co.uk/KingListsAfrica/AfricaCarthage.htm',
        'Independent (secondary) list: Elissa Deido c. 814–760; Hanno I c. 580–556; Malchus c. 556–550; Mago I c. 550–510; Hasdrubal c. 510–499; '
        'Hamilcar I 499–480; Hanno II c. 480–440; Hamilco I c. 460–410 (the Sicilian settlement); Hannibal I 440–406; Hamilco II 406–396; Mago II '
        '396–383; Hanno the Great 382–360 and 340–339; Mago III 360–344; Gisco 339–330; Hamilcar II 330–309; Bomilcar 309–308; then generals and '
        'leading men; independence from Tyre 574; republic from 308; Hannibal shofet 196–195.'),
    NU=('enwiki_numidia_g12b4', 'English Wikipedia, "List of kings of Numidia" (wikitext tables), "Numidia", "Massylii", "Masaesyli", "Syphax", '
        '"Vermina", "Archobarzane", "Gaia (king)", "Masinissa" and the kings\' infoboxes (read through the API in the built-in browser, S288)',
        'https://en.wikipedia.org/wiki/List_of_kings_of_Numidia',
        'Massylii: Gaia 260–207, Oezalces 207–206, Capussa 206, Lacumazes 206 (Mazaetullus de facto ruler), Masinissa 206–202; Masaesyli: Syphax '
        'c. 225–c. 203, Vermina c. 203–?, Archobarzane ?–c. 175; unified Numidia: Masinissa 202–148, Micipsa 148–118, Gulussa 148–145, Mastanabal '
        '148–140, Hiempsal I c. 118–117, Adherbal c. 118–112, Jugurtha 118–105, Massiva II 111–110 (rival, disputed), Gauda 105–88; eastern Numidia: '
        'Hiempsal II 88–81, Hiarbas 81–79, Hiempsal II 79–60, Juba I 60–46; western Numidia: Masteabar 88–81, Massinissa II 81–46, Sittius 46–44, '
        'Arabio 44–40. Syphax\'s capital Siga, coins of Syphax and Vermina; Rome recognised Vermina in 200.'),
    ER=('erenow_african_king_lists', 'African king lists (Numidia; the Mauri), appendix VI of a history of Rome\'s Jugurthine and northern wars '
        '(erenow.org; search extract, S288); Walsh, "Massinissa", Journal of Roman Studies (cambridge.org; search extract, S288)',
        'https://erenow.org/ancient/crisis-of-rome-the-jugurthine-and-northern-wars-and-the-rise-of-marius/20.php',
        'Independent lists: Syphax 206–202 (over Numidia), Masinissa 202–148, Micipsa 148–118, Gulussa 148–unknown, Mastanabal 148–pre-134, Jugurtha '
        '118–105, Adherbal 118–112, Hiempsal 118, Gauda 105–pre-88, Hiempsal II c. 80s–60s, Juba I c. 60s–46, Juba II 29–25; Mauri: Bocchus late 2nd '
        '– early 1st century, Bocchus II willed his kingdom to Rome (33). Walsh: Syphax\'s palace at Siga; Roman recognition of Vermina (Livy 31.19); '
        'coins with the legend VRMND.'),
    MA=('enwiki_mauretania_g12b4', 'English Wikipedia, "Mauretania" (Monarchs; history), "Baga (king)", "Bocchus I", "Mastanesosus", "Bocchus II", '
        '"Bogud" (read through the API in the built-in browser, S288); Britannica, "Bocchus II" (search extract, S288)',
        'https://en.wikipedia.org/wiki/Mauretania',
        'Bagas fl. 225 (Livy: king of the Mauri who gave Masinissa an escort in 206); Bocchus I c. 110–c. 80s, probably a son or grandson of Baga; '
        'Mastanesosus (Sosus) 80–49 from Iol; Bogud 49–38 (west, Volubilis) and Bocchus II 49–33 (east, Iol), brothers or cousins; both for Caesar; '
        'Bocchus seized the west c. 38; Bocchus II bequeathed Mauretania to Octavian (33); Roman administration 33–25; Juba II client king from 25. '
        'Britannica: Bocchus ruled east of the Mulucha, Bogud west of it, from about 50.'),
    GA=('enwiki_garamantes_g12b4', 'English Wikipedia, "Garamantes" (full text through the API in the built-in browser, S288); Livius, '
        '"Garamantes"; the History Files, "Garamantes" (search extracts, S288)', 'https://en.wikipedia.org/wiki/Garamantes',
        'Herodotus (5th century BCE) calls the Garamantes "a very great nation"; Balbus captured fifteen of their settlements in 19 BC (Pliny); '
        'they aided Tacfarinas; Septimius Severus captured Garama (202); Julius Maternus travelled with the king to Agisymba; capital Garama, earlier '
        'Zinchecra (900 BCE to the 1st century CE); a kingdom of about 180,000 km² in the mid-2nd century; up to 50,000 people in the Wadi al-Ajal; '
        'declined and ended in the late 7th century (Livius: Garamantes with Juba I in Lucan; Tacfarinas\' war, 22 CE; Mattingly 2003).'),
    TR=('theban_revolt_sources', 'Attalus.org, "Second Philae decree" (186 BCE) and "Haronnophris" (dated documents); Fischer-Bovet on revolts in '
        'Hellenistic Egypt (academia.edu); Pestman, "Haronnophris and Chaonnophris" (1995) (search extracts, S288)',
        'https://www.attalus.org/docs/other/inscr_260.html',
        'Documents dated to years 1 and 4 of the rebel king Haronnophris (205/204, 201) at Thebes and Pathyris; the Great Revolt of Upper Egypt '
        '(206–186), during which the state "could no longer collect taxes in the Thebaid"; the second Philae decree marks the end of the rebellion, '
        'crushed in 186 by Ptolemy\'s general, with Chaonnophris brought captive.'),
    CP=('carthage_population_estimates', 'English Wikipedia, "Third Punic War" (city population estimates 90,000–800,000) and "Classical demography"; '
        'acoup.blog, "How Many People? Ancient Demography" (Diodorus\' 7 million and Josephus\' 7.5 million for Egypt discounted) (search extracts, S288)',
        'https://en.wikipedia.org/wiki/Third_Punic_War',
        'No population figure exists for the Carthaginian, Numidian or Mauretanian kingdoms; modern estimates for the city of Carthage range '
        'from 90,000 to 800,000. Basis for the statement that these populations are rough estimates.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRCP = ';'.join((W, PL, LV))
SRCY = ';'.join((W, CY, CL))
SRCC = ';'.join((W, CA, HC))
SRCN = ';'.join((W, NU, ER))
SRCM = ';'.join((W, MA, ER))
SRCG = ';'.join((W, GA))
SRCT = ';'.join((W, PL, TR))
POPS = ';'.join((W, CP))
BUTZ = ';'.join((W, CP, 'snape_population_butzer'))

# ------------------------------------------------------------------ vocabulary: places, an ethnic group, a title
for pid_, f_, cc in [
        ('place.cyrene', dict(en='Cyrene', zh='昔兰尼', note_en='Greek city of the Jebel Akhdar, founded c. 631 BCE from Thera; seat of the Battiad kings and of Magas',
                              note_zh='绿山之希腊城市，约前631年由锡拉移民建立；巴提亚德诸王与马加斯之驻地', modern_en='Shahhat', modern_zh='沙哈特', lat='32.825', lon='21.858', wikidata='Q44112'), 'LBY'),
        ('place.siga', dict(en='Siga', zh='锡加', note_en='Capital of the Masaesylian kingdom near the mouth of the Tafna, with Syphax\'s palace (hand point)',
                            note_zh='马萨伊西里王国都城，近塔夫纳河口，有西法克斯之宫殿（手定坐标）', modern_en='Takembrit, near Oulhaça El Gheraba', modern_zh='塔肯布里特（近乌勒哈萨加拉巴）', lat='35.26', lon='-1.44'), 'DZA'),
        ('place.iol', dict(en='Iol', zh='约尔', note_en='Punic port and royal seat of the Mauretanian kings from Mastanesosus; Caesarea under Juba II',
                           note_zh='布匿港口，自马斯塔内索苏斯起为毛里塔尼亚诸王之驻地；朱巴二世时称凯撒利亚', modern_en='Cherchell', modern_zh='舍尔沙勒', lat='36.608', lon='2.19'), 'DZA'),
        ('place.garama', dict(en='Garama', zh='加拉马', note_en='Capital of the Garamantes in the Wadi al-Ajal of the Fezzan, succeeding the hillfort of Zinchecra',
                              note_zh='加拉曼特人之都城，位于费赞之阿贾勒河谷，继津切克拉山堡之后', modern_en='Germa', modern_zh='杰尔马', lat='26.55', lon='13.07'), 'LBY')]:
    d.add_term('places', id=pid_, country=cc, source=W, **f_)
d.add_term('ethnic_groups', id='eth.garamantes', en='Garamantes', zh='加拉曼特人', parent='eth.berber', note_en='Saharan people of the Fezzan, generally taken as early Berbers with Saharan and sub-Saharan elements (Mattingly)',
           note_zh='费赞之撒哈拉民族，一般视为早期柏柏尔人而兼有撒哈拉与撒哈拉以南成分（马丁利）', level='people', source=W)
d.add_term('titles', id='title.suffete', en='Suffete', zh='苏菲特', note_en='Punic shophet, one of the two annual chief magistrates of Carthage and other Punic cities; kept untranslated (A.4)',
           note_zh='布匿语“肖费特”，迦太基与其他布匿城市每年二位最高行政官之一；保留音译（A.4）', gender='n', source=W)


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
assert [(s['start'], s['end']) for s in d.spans(PTO)] == [('-305', '-30')]
assert [(s['start'], s['end']) for s in d.spans(CAR)] == [('-814', '-146')]
assert [(s['start'], s['end']) for s in d.spans(NUM)] == [('-202', '-46')]
assert [(s['start'], s['end']) for s in d.spans(MAU)] == [('-225', '-33')]
d.set_polity(PTO, source=SRCP, enwiki='Ptolemaic Kingdom', wikidata='Q2320005', present_day_codes='EGY;LBY;CYP;ISR;PSE;JOR;LBN;SYR;TUR;GRC')
d.set_polity(CAR, source=SRCC, enwiki='Ancient Carthage', wikidata='Q2429397', present_day_codes='TUN;LBY;DZA;MAR;ESP;ITA;MLT')
d.set_polity(NUM, source=SRCN, enwiki='Numidia', wikidata='Q102679', present_day_codes='DZA;TUN;LBY', founder_en='', founder_zh='')
d.set_polity(MAU, source=SRCM, enwiki='Mauretania', wikidata='Q309272', present_day_codes='MAR;DZA', founder_en='', founder_zh='')
d.set_span(PTO, 1, start_precision='', end_precision='', certainty=C, source=SRCP,
           note_en=TAG[0] + 'The kingdom of the Ptolemies in Egypt. Ptolemy son of Lagus governed Egypt as satrap from 323 for the Argead kings '
           'and was in practice independent; he is counted from his royal title (305), as the other Diadochi (S250: the Antigonids and Lysimachus '
           'from 306). The Ptolemies held Cyrenaica (from 322; lost to Magas c. 276–246, S288 D2 a; held again to the Roman settlement of 163, when '
           'Ptolemy VIII took it as his share, and given to Ptolemy Apion c. 105, who left it to Rome in 96), Cyprus (295–58, 47–30), Coele-Syria '
           '(301–200) and Aegean and Anatolian possessions. Upper Egypt was lost in the Great Revolt (205–186) to the native kingdom of Horwennefer '
           'and Ankhwennefer (S288 D1 a). Rome arbitrated from 168 (the Day of Eleusis) and divided the realm between the brothers in 163; Ptolemy '
           'XII was restored by Gabinius (55) and Cleopatra VII by Caesar (47), both of the house (the Rus model, S30), so no break is counted. '
           'Ends with Octavian\'s conquest and Cleopatra\'s death (August 30). Evidence tier A (I4 v1.24): first contemporary record 305 (dated '
           'papyri and coins in the king\'s name).',
           note_zh=TAG[1] + '埃及之托勒密王国。拉古斯之子托勒密自前323年以总督身份为阿吉德诸王治理埃及，实际独立；自其称王（前305年）起计，与其他继业者同'
           '（S250：安提柯王朝与利西马科斯自前306年起）。托勒密诸王据昔兰尼加（自前322年起；约前276—前246年失于马加斯，S288 D2 a；后复据至前163年罗马之安排，'
           '时托勒密八世取之为其份地；约前105年予托勒密·阿皮翁，前96年遗赠罗马）、塞浦路斯（前295—前58年、前47—前30年）、柯里叙利亚（前301—前200年）'
           '及爱琴海与安纳托利亚领地。大起义（前205—前186年）中上埃及失于霍尔温内菲尔与安赫温内菲尔之本土王国（S288 D1 a）。罗马自前168年（埃琉西斯之日）'
           '起居间仲裁，前163年于兄弟间分国；托勒密十二世由加比尼乌斯复位（前55年），克利奥帕特拉七世由凯撒复位（前47年），皆出本王室（罗斯模式，S30），'
           '不计中断。以屋大维征服与克利奥帕特拉之死（前30年8月）终。证据等级A（I4 v1.24）：最早同时代记载为前305年（以国王纪年之纸草与钱币）。')
d.set_span(CAR, 1, start_precision=CI, end_precision='', certainty=DI, source=SRCC,
           note_en=TAG[0] + 'Carthage (Qart-ḥadašt), founded from Tyre; the stored start keeps the traditional foundation by Elissa (Dido) in 814 '
           '(Timaeus), as the I4 case note on traditional starts directs (S49 rule 1, Carthage named); the earliest finds date from the later '
           '9th–8th century. A Tyrian colony that sent offerings to Melqart of Tyre but was governed by its own magistrates, it led the Phoenician '
           'West after Tyre\'s decline (independence is put in the 7th century by WorldStatesmen, 574 by the History Files and the mid-6th century '
           'by enwiki). Its "kings" (mlk, perhaps the chief suffete), chosen from the leading families, ruled to 308; after Himera (480) the '
           'council of elders took most of their power, and Bomilcar\'s failed coup (308) left a republic of two suffetes, the council and the '
           'assembly. Sardinia (c. 540–238), western Sicily (c. 480–241) and southern Iberia under the Barcids (237–206) are recorded as '
           'administrations of Carthage. The peace of 201 forbade war without Rome\'s consent: read as a limit, not a transfer of its foreign '
           'relations (S288 D4 a, as the Antigonids under the peace of 196, S250). Ends with the destruction of the city by Scipio Aemilianus '
           '(spring 146). Evidence tier A (I4 v1.24): first contemporary record 509 (the first treaty with Rome, as copied by Polybius), before the '
           'midpoint (480).',
           note_zh=TAG[1] + '迦太基（卡特-哈达什特），出自推罗；起年保留传统之前814年埃莉莎（狄多）建城说（蒂迈欧），依传统起年之I4案例注（S49第1条，迦太基在列）；'
           '最早遗物属前9世纪末至前8世纪。推罗之殖民地，向推罗之梅尔卡特献祭，然由自身官员治理，于推罗衰落后领导腓尼基西方（独立时间WorldStatesmen定于前7世纪，'
           'History Files定于前574年，英文维基定于前6世纪中叶）。其“王”（mlk，或即首席苏菲特）选自显要家族，治至前308年；希梅拉之败（前480年）后长老院夺其大部分'
           '权力，博米尔卡政变失败（前308年）后成为由二苏菲特、长老院与公民大会治理之共和国。撒丁岛（约前540—前238年）、西西里西部（约前480—前241年）与巴卡家族'
           '治下之伊比利亚南部（前237—前206年）记为迦太基之管辖领地。前201年和约禁止其未经罗马同意而作战：视为限制，非对外关系之移交（S288 D4 a，与前196年和约下之'
           '安提柯王朝同，S250）。以小西庇阿毁城（前146年春）终。证据等级A（I4 v1.24）：最早同时代记载为前509年（与罗马之首份条约，波利比乌斯所录），在中点（前480年）之前。')
d.set_span(NUM, 1, start=-203, start_precision='', end_precision='', certainty=PR, source=SRCN,
           note_en='After a gap (205–203 BCE: Syphax\'s conquest of the Massylian kingdom), Masinissa, son of Gaia, recovered his father\'s kingdom with '
           'Roman help after the battle of the Great Plains and took Cirta (203); after Zama he received Syphax\'s lands and united Numidia (202), '
           'his Masaesylian rivals Vermina and Archobarzane holding a remnant for some years. §3.3 holds: the same house and royal title, a gap of '
           'two years. Masinissa\'s sons shared the kingdom (148); Micipsa\'s heirs divided it (118, 116); after the Jugurthine War (105) Rome gave '
           'western Numidia to Bocchus of Mauretania and the throne to Gauda of the house; Pompey restored Hiempsal II after the usurper Hiarbas '
           '(81): the Rus model (S30), no break. A western line (Masteabar, Massinissa II, Arabio, 88–40) is recorded (S288). Ends at Thapsus (46), '
           'when Juba I died and eastern Numidia became the province of Africa Nova. Nominal end: 25 BCE (the client kingdom of Juba II, installed '
           'by Octavian over Africa Nova in 30, recorded X1167).',
           note_zh='经中断（前205—前203年：西法克斯征服马西利王国）后，盖亚之子马西尼萨于大平原之战后借罗马之助收复父国，取瑟尔塔（前203年）；扎马之战后得西法克斯'
           '之地，统一努米底亚（前202年），其马萨伊西里对手维尔米纳与阿尔科巴尔扎内据残余之地若干年。§3.3成立：同一王室与王号，中断二年。马西尼萨诸子共治王国'
           '（前148年）；密西撒之继承人分国（前118、前116年）；朱古达战争（前105年）后罗马以努米底亚西部予毛里塔尼亚之博库斯，以王位予本王室之高达；庞培于篡位者'
           '希亚尔巴斯之后复立西耶普萨二世（前81年）：罗斯模式（S30），不构成中断。西部一支（马斯特阿巴尔、马西尼萨二世、阿拉比奥，前88—前40年）另行记录（S288）。'
           '以塔普苏斯之战（前46年）终，时尤巴一世身死，努米底亚东部成为新阿非利加行省。名义终止：前25年（屋大维于前30年在新阿非利加立朱巴二世为附庸王，记为X1167）。')
d.add_span(NUM, start=-213, end=-205, start_precision=CI, end_precision='', certainty=DI, source=SRCN,
           phase=P(-213, -205, 'The Massylian kingdom of Gaia', '盖亚之马西利王国',
                   'From Gaia\'s first record (213, at war with Syphax as Carthage\'s ally): Masinissa\'s victories for Carthage in Africa and Spain, Gaia\'s death '
                   '(207) and the succession struggle of Oezalces, Capussa, Lacumazes and Mazaetullus, until Syphax took the kingdom (205).',
                   '自盖亚之最早记载（前213年，以迦太基盟友身份与西法克斯交战）起：马西尼萨为迦太基于非洲与西班牙之胜利，盖亚之死（前207年）及厄扎尔克斯、卡普萨、'
                   '拉库马泽斯与马扎图卢斯之继承之争，至西法克斯夺取王国（前205年）止。',
                   short=('the whole first span; a mandatory boundary (§1a Ph2 c) follows the gap', '第一存续区间之全部；中断后为强制分界（§1a 第2条c）')),
           note_en=TAG[0] + 'The kingdom of the Massylii in eastern Numidia under Masinissa\'s house (S284 C025, S288 D3 a: an earlier span of '
           'Numidia, §3.2). It starts with its first recorded king, Gaia, allied with Carthage against Syphax in 213 (Polybius through Livy); the '
           'Dougga inscription of 139 calls Masinissa "son of the king Gaia, son of the suffete Zilalsan". Gaia\'s earlier years (from c. 260 in '
           'the enwiki list) and the kings before him rest on genealogy and are not counted (the I4 case note on traditional starts, rule 2). After '
           'Gaia\'s death (207) the crown passed by Numidian custom to his brother Oezalces; his son Capussa was killed by Mazaetullus, who ruled '
           'for the boy Lacumazes until Masinissa took the throne (206): a struggle within the house (v1.10). Syphax then conquered the kingdom '
           'and Masinissa held only bands in the mountains (205–203): a gap. Evidence tier A (I4 v1.24): first contemporary record 213 (Polybius, '
           'copied by Livy).',
           note_zh=TAG[1] + '马西尼萨王室治下努米底亚东部之马西利王国（S284 C025，S288 D3 a：努米底亚之较早存续区间，§3.2）。以其最早有记载之王盖亚起计，盖亚于前213年'
           '与迦太基结盟对抗西法克斯（波利比乌斯经李维所录）；前139年杜加铭文称马西尼萨为“盖亚王之子，苏菲特齐拉尔桑之孙”。盖亚之更早年代（英文维基列表作约前260年起）'
           '及其前诸王仅见于谱系，不计入（传统起年I4案例注第2条）。盖亚卒（前207年）后王位依努米底亚习俗传其弟厄扎尔克斯；其子卡普萨为马扎图卢斯所杀，马扎图卢斯为幼王'
           '拉库马泽斯执政，至马西尼萨夺得王位（前206年）：王室内部之争（v1.10）。其后西法克斯征服王国，马西尼萨仅率部众据于山中（前205—前203年）：中断。证据等级A'
           '（I4 v1.24）：最早同时代记载为前213年（波利比乌斯，经李维转录）。')
d.set_span(MAU, 1, start=-110, start_precision=CI, end_precision='', certainty=PR, source=SRCM,
           note_en=TAG[0] + 'The kingdom of the Mauri west of the Mulucha (and from 105 to the Ampsaga), from its first king in a continuous record, '
           'Bocchus I (c. 110), Jugurtha\'s father-in-law, who betrayed him to Sulla (105) and received western Numidia (S288 D5 a). Baga, king of the '
           'Mauri who gave Masinissa an escort in 206 (Livy 29.30), is the only earlier king recorded, more than 90 years before Bocchus I, whose '
           'descent from him is conjecture: recorded i4 (the S227 reading of a record broken for over 25 years; the stored −225 was an error for '
           'Livy\'s 206). Bocchus\' son Mastanesosus (Sosus, coins and sling bullets "REX SOS") ruled from Iol (80–49) against rival kings (Ascalis, '
           'Leptasta); in 49 the kingdom was held by Bocchus II in the east (Iol) and Bogud in the west (Volubilis), who both fought for Caesar; '
           'Bocchus took Bogud\'s west (38): a phase with two co-kings (S288 D6 a). Ends when Bocchus II died and left the kingdom to Octavian '
           '(33). Nominal end: 40 CE (Roman administration 33–25, then the client kings Juba II and Ptolemy, recorded X1167, until Caligula had '
           'Ptolemy killed). Evidence tier A (I4 v1.24): first contemporary record c. 110 (Bocchus I\'s embassies and treaty in the Jugurthine War, '
           'through Sallust, and his monument on the Capitol, 91).',
           note_zh=TAG[1] + '穆卢卡河以西（前105年起至安普萨加河）之毛里人王国，自连续记载中之首位国王博库斯一世（约前110年）起计；博库斯为朱古达之岳父，将其出卖予苏拉'
           '（前105年）而得努米底亚西部（S288 D5 a）。前206年为马西尼萨提供护卫之毛里人王巴加（李维29.30）为唯一更早之有记载者，早于博库斯一世九十余年，二者之世系'
           '关系出于推测：记为i4（S227关于记载中断逾25年之读法；原存之前225年系李维所记前206年之误）。博库斯之子马斯塔内索苏斯（索苏斯，钱币与投石弹铭“REX SOS”）'
           '居约尔（前80—前49年），与对立诸王（阿斯卡利斯、莱普塔斯塔）相争；前49年王国东部由博库斯二世（约尔）、西部由博古德（瓦卢比利斯）治理，二人皆助凯撒；'
           '博库斯取博古德之西部（前38年）：二王共治之阶段（S288 D6 a）。以博库斯二世卒而遗国于屋大维（前33年）终。名义终止：公元40年（前33—前25年罗马直接治理，'
           '其后为附庸王朱巴二世与托勒密，记为X1167，至卡利古拉杀托勒密）。证据等级A（I4 v1.24）：最早同时代记载约为前110年（朱古达战争中博库斯一世之使团与条约，'
           '经撒路斯提乌斯所录；前91年其于卡皮托利山之纪念物）。')

# ------------------------------------------------------------------ 1b. added polities
CYR = d.add_polity(
    fields=dict(name_en='Kingdom of Cyrene', name_zh='昔兰尼王国', region_id='reg.north_africa', present_day_codes='LBY', founder_en='Battus I',
                founder_zh='巴图斯一世', evidence_tier='B', enwiki='Battiadae', wikidata='Q731607'),
    spans=[dict(start=-631, end=-440, start_precision=CI, end_precision=CI, certainty=DI, source=SRCY,
                note_en=TAG[0] + 'The Greek kingdom of Cyrene under the Battiad house (S284 C017, added). Colonists from Thera under Battus founded '
                'Cyrene about 631 (Herodotus IV.150–159; the "founders\' stele"; the start keeps this narrative date, S49 rule 1, as Greek pottery '
                'of the mid-7th century confirms the settlement). Eight kings named alternately Battus and Arcesilaus ruled for eight generations: '
                'Battus II brought new settlers and defeated Apries\' army at Irasa (570); his son\'s brothers founded Barca, Cyrene\'s rival and '
                'dependant; Demonax of Mantinea reformed the constitution under Battus III (c. 550), leaving the king his priesthood and royal '
                'lands; Arcesilaus III submitted to Cambyses (525) and paid tribute, and his mother Pheretima brought the satrap Aryandes to sack Barca '
                '(515). Persian suzerainty with the house\'s own succession, army and Libyan wars is a dependency phase, not a break (the Rus model, '
                'S30). Arcesilaus IV won at Delphi (462) and Olympia (460) and settled Euesperides; the monarchy was overthrown about 440 and the '
                'Cyreneans set up a republic (recorded: the cities of Cyrenaica after the monarchy, S288). Evidence tier B (I4 v1.24): no contemporary '
                'record names a king before Pindar\'s Pythian odes for Arcesilaus IV (462), after the midpoint (c. 536); the line is known from '
                'Herodotus (c. 430), with the city\'s archaeology. Dates disputed.',
                note_zh=TAG[1] + '巴提亚德王室治下之希腊昔兰尼王国（S284 C017，新增）。锡拉移民于约前631年在巴图斯率领下建立昔兰尼（希罗多德IV.150—159；“建城者碑”；'
                '起年依此叙事年代，S49第1条，前7世纪中叶之希腊陶器证实其定居）。八王交替名为巴图斯与阿尔克西拉乌斯，传八代：巴图斯二世招来新移民，于伊拉萨击败阿普里伊'
                '之军（前570年）；其子之兄弟建巴尔卡，为昔兰尼之对手与附从；曼提尼亚之德莫纳克斯于巴图斯三世时改革政制（约前550年），国王仅保留祭司职与王田；阿尔克西拉'
                '乌斯三世臣服冈比西斯（前525年）并纳贡，其母菲雷提玛引总督阿里安德斯攻破巴尔卡（前515年）。波斯宗主权下王室保有自身继承、军队与对利比亚人之战，为依附阶段，'
                '不构成中断（罗斯模式，S30）。阿尔克西拉乌斯四世于德尔斐（前462年）与奥林匹亚（前460年）获胜，并殖民欧埃斯佩里德斯；约前440年王政被推翻，昔兰尼人建立'
                '共和国（另行记录：王政后之昔兰尼加诸城，S288）。证据等级B（I4 v1.24）：品达为阿尔克西拉乌斯四世所作之皮提亚颂（前462年）以前无同时代记载提及其王，'
                '在中点（约前536年）之后；王系出自希罗多德（约前430年）并有城市考古为证。年代有争议。')],
    phases=[P(-631, -550, 'Battus I to Arcesilaus II', '巴图斯一世至阿尔克西拉乌斯二世',
              'From the foundation (c. 631): Battus II\'s new settlers from the Peloponnese and Crete, the defeat of Apries at Irasa (570), the founding of '
              'Barca by the king\'s brothers (c. 560) and Arcesilaus II\'s death, until Demonax\'s reform (c. 550).',
              '自建城（约前631年）起：巴图斯二世自伯罗奔尼撒与克里特招来新移民，伊拉萨击败阿普里伊（前570年），国王兄弟建巴尔卡（约前560年）及阿尔克西拉乌斯二世之死，'
              '至德莫纳克斯改革（约前550年）止。'),
            P(-550, -525, 'Demonax\'s constitution', '德莫纳克斯之政制',
              'From Demonax\'s reform (c. 550; Ph3: a new constitution): three tribes, the king left his priesthood and royal lands, Battus III\'s alliance '
              'with Amasis, until the submission to Cambyses (525).',
              '自德莫纳克斯改革（约前550年；Ph3：新政制）起：分为三部落，国王仅存祭司职与王田，巴图斯三世与阿马西斯结盟，至臣服冈比西斯（前525年）止。'),
            P(-525, -440, 'Under Persian suzerainty', '波斯宗主权下',
              'From the submission to Cambyses (525; Ph2: a dependency period): Arcesilaus III\'s restoration and murder at Barca, Pheretima and Aryandes\' '
              'sack of Barca (515), Battus IV, Arcesilaus IV\'s victories at Delphi and Olympia, until the fall of the monarchy (c. 440).',
              '自臣服冈比西斯（前525年；Ph2：依附期）起：阿尔克西拉乌斯三世复位而遇刺于巴尔卡，菲雷提玛与阿里安德斯攻破巴尔卡（前515年），巴图斯四世，阿尔克西拉乌斯'
              '四世于德尔斐与奥林匹亚之胜利，至王政覆灭（约前440年）止。')],
    ratings={}, source=SRCY, reason_en='S284 C017 added; eight kings in Herodotus and the city\'s own records')
MAG = d.add_polity(
    fields=dict(name_en='Kingdom of Magas', name_zh='马加斯王国', region_id='reg.north_africa', present_day_codes='LBY', founder_en='Magas',
                founder_zh='马加斯', evidence_tier='A', enwiki='Magas of Cyrene', wikidata='Q878392'),
    spans=[dict(start=-276, end=-246, start_precision=CI, end_precision='', certainty=DI, source=SRCY,
                note_en=TAG[0] + 'Cyrenaica as a kingdom of its own under Magas, stepson of Ptolemy I (S284 C024, S288 D2 a). Ptolemy\'s general Ophellas '
                'had governed Cyrene from 322 (to 308) and Magas reconquered it after a revolt (c. 300) and governed it; after Ptolemy I\'s death he '
                'crowned himself king (283–280 or 276/274; the stored start follows the enwiki list), married Apama, daughter of Antiochus I, and '
                'invaded Egypt with the Seleucids in the First Syrian War until a revolt of the Marmaridae turned him back (c. 274). He made treaties '
                'of his own (the Cretan Oreioi, styling himself basileus), struck his own coins and is named among the Greek kings in Ashoka\'s '
                'thirteenth rock edict. A prince of the house who made war on the head of the house and kept his own succession passes the family-'
                'confederation reading (S184 R4 a; S284 R3 a: a branch ruling its part as a realm for about 25 years). After his death (250) Apama gave '
                'Berenice and the throne to Demetrius the Fair, whom Berenice had killed (249); a league (koinon) of the Cyrenaean cities under Ecdelus '
                'and Demophanes governed until Berenice\'s marriage to Ptolemy III (246) brought Cyrenaica back to Egypt. Evidence tier A (I4 v1.24): '
                'first contemporary record c. 276 (Magas\' coins and inscriptions as king). Dates disputed.',
                note_zh=TAG[1] + '托勒密一世之继子马加斯治下自成王国之昔兰尼加（S284 C024，S288 D2 a）。托勒密之将奥费拉斯自前322年起治昔兰尼（至前308年），马加斯于'
                '叛乱后重新征服之（约前300年）并任总督；托勒密一世卒后自立为王（前283—前280年或前276/274年；起年从英文维基列表），娶安条克一世之女阿帕玛，于第一次叙利亚'
                '战争中与塞琉古同侵埃及，因马尔马里代人叛乱而退兵（约前274年）。其自行缔约（克里特之奥雷奥伊人，自称巴西琉斯），自铸钱币，并见于阿育王第十三摩崖敕令所列'
                '希腊诸王之中。与王室之首交战并自有继承之王室成员，合于家族联盟读法（S184 R4 a；S284 R3 a：以其份地为独立王国约25年之支系）。其卒（前250年）后阿帕玛以'
                '贝勒尼基与王位予美男子德米特里，贝勒尼基使人杀之（前249年）；昔兰尼诸城之联盟（科伊农）在埃克德洛斯与德莫法尼斯主持下执政，至贝勒尼基嫁托勒密三世'
                '（前246年）使昔兰尼加复归埃及。证据等级A（I4 v1.24）：最早同时代记载约为前276年（马加斯称王后之钱币与铭文）。年代有争议。')],
    phases=[P(-276, -249, 'Magas and Demetrius the Fair', '马加斯与美男子德米特里',
              'From Magas\' coronation (c. 276): the invasion of Egypt in the First Syrian War, the treaty with the Oreioi, Berenice\'s betrothal to the future '
              'Ptolemy III, Magas\' death (250) and Demetrius the Fair\'s short reign, until his murder (249).',
              '自马加斯加冕（约前276年）起：第一次叙利亚战争中入侵埃及，与奥雷奥伊人之约，贝勒尼基与日后之托勒密三世订婚，马加斯之死（前250年）与美男子德米特里之'
              '短暂统治，至其遇害（前249年）止。'),
            P(-249, -246, 'The koinon of the Cyrenaeans', '昔兰尼人之科伊农',
              'From Demetrius\' murder (249; Ph2: a change of government type): the league of the cities under Ecdelus and Demophanes, until Berenice\'s '
              'marriage to Ptolemy III (246).', '自德米特里遇害（前249年；Ph2：政体变更）起：埃克德洛斯与德莫法尼斯主持下之城市联盟，至贝勒尼基嫁托勒密三世（前246年）止。',
              short=('a mandatory boundary (§1a Ph2 a): the league replaced the kingship', '强制分界（§1a 第2条a）：城市联盟取代王政'))],
    ratings={}, source=SRCY, reason_en='D2 a (S288): S284 C024 tested; a prince of the house at war with Ptolemy II, own coins and treaties')
MSY = d.add_polity(
    fields=dict(name_en='Kingdom of the Masaesyli', name_zh='马萨伊西里王国', region_id='reg.north_africa', present_day_codes='DZA;MAR', founder_en='',
                founder_zh='', evidence_tier='A', enwiki='Masaesyli', wikidata='Q1288728'),
    spans=[dict(start=-213, end=-200, start_precision=CI, end_precision=CI, certainty=DI, source=SRCN,
                note_en=TAG[0] + 'The kingdom of western Numidia between the Mulucha and the Ampsaga, with its capital at Siga (S284 C026, added). It '
                'enters the record with Syphax\'s war against Carthage (213), when the Scipios sent officers to train his infantry; his kingdom, the '
                'larger of the two Numidian kingdoms, minted coins in his name ("Syphax the king", in Punic), received Scipio and Hasdrubal together '
                'at Siga (206), allied with Carthage through his marriage to Sophonisba (205) and conquered the Massylian kingdom (205). Defeated at '
                'the Great Plains and captured near Cirta (203), Syphax died in Roman captivity; his son Vermina, with coins of his own, arrived too '
                'late for Zama (202) and made peace with Rome, which recognised him as king (200, Livy 31.11, 31.19). The span ends at that last record '
                '(foreign-records note v1.42); western Numidia then passed to Masinissa at an unknown date, and Syphax\'s grandson Archobarzane is '
                'named once (153) at the head of a Numidian army in Carthage\'s service. Earlier kings named in the enwiki list (Aylimas, Naravas) are '
                'not attested as kings of the Masaesyli. Evidence tier A (I4 v1.24): first contemporary record 213 (Polybius through Livy; Syphax\'s '
                'coins). Dates disputed.',
                note_zh=TAG[1] + '介于穆卢卡河与安普萨加河之间、都于锡加之努米底亚西部王国（S284 C026，新增）。以西法克斯对迦太基之战（前213年）始见于记载，时西庇阿兄弟'
                '遣军官为其训练步兵；其国为努米底亚二王国中较大者，以其名铸币（布匿文“国王西法克斯”），于锡加同时接待西庇阿与哈斯德鲁巴（前206年），因娶索福尼斯巴与迦太基'
                '结盟（前205年），并征服马西利王国（前205年）。西法克斯败于大平原并于瑟尔塔附近被俘（前203年），卒于罗马囚中；其子维尔米纳亦自铸币，赶赴扎马已迟（前202年），'
                '与罗马议和，罗马承认其为王（前200年，李维31.11、31.19）。区间止于此最后记载（外国记载注v1.42）；其后努米底亚西部于不明之年归马西尼萨，西法克斯之孙阿尔科'
                '巴尔扎内仅见一次（前153年）率努米底亚军为迦太基效力。英文维基列表所列更早诸王（艾利马斯、纳拉瓦斯）未见为马萨伊西里之王。证据等级A（I4 v1.24）：最早同时代'
                '记载为前213年（波利比乌斯经李维所录；西法克斯钱币）。年代有争议。')],
    phases=[P(-213, -200, 'Syphax and Vermina', '西法克斯与维尔米纳',
              'From the war with Carthage (213): the alliances with Rome and Carthage, the meeting of Scipio and Hasdrubal at Siga, the conquest of the '
              'Massylian kingdom, Syphax\'s capture (203) and Vermina\'s war, until Vermina\'s peace with Rome (200).',
              '自与迦太基之战（前213年）起：与罗马及迦太基之结盟，西庇阿与哈斯德鲁巴会于锡加，征服马西利王国，西法克斯被俘（前203年）与维尔米纳之战，至维尔米纳与罗马议和（前200年）止。')],
    ratings={}, source=SRCN, reason_en='S284 C026 added; two successive kings with their own coins and Roman treaties')
THB = d.add_polity(
    fields=dict(name_en='Theban kingdom of the Great Revolt', name_zh='大起义底比斯王国', region_id='reg.north_africa', present_day_codes='EGY',
                founder_en='Horwennefer', founder_zh='霍尔温内菲尔', evidence_tier='A', enwiki='Horwennefer', wikidata='Q878952'),
    spans=[dict(start=-205, end=-186, start_precision=CI, end_precision='', certainty=DI, source=SRCT,
                note_en=TAG[0] + 'The native kingdom of Upper Egypt during the Great Theban Revolt against the Ptolemies (S284 C027, S288 D1 a). '
                'Horwennefer (Haronnophris) was proclaimed pharaoh at Thebes in 205; demotic documents at Thebes and Pathyris are dated by his years '
                '1 to 6 and by his successor Ankhwennefer\'s (Chaonnophris, Ankhmakis) to year 19, and the Ptolemaic state "could no longer collect '
                'taxes in the Thebaid". Thebes was lost c. 199 and retaken during the Fifth Syrian War; the Ptolemaic army regained it in 191, and '
                'Ankhwennefer, supported by Nubian troops, was defeated and captured in 186 (the second Philae decree; the synod of Alexandria, 6 '
                'September 186). A native pharaonic state order with its own dating, capital and army that held the Thebaid behind a frontier for '
                'several years passes I1–I3 (the v1.57 note; the precedents of Khababash and Hermopolis, S286); Kush meanwhile held the '
                'Dodekaschoinos. Evidence tier A (I4 v1.24): first contemporary record 205/204 (documents dated to Horwennefer\'s year 1). Dates disputed.',
                note_zh=TAG[1] + '反抗托勒密王朝之底比斯大起义期间上埃及之本土王国（S284 C027，S288 D1 a）。霍尔温内菲尔（哈龙诺弗里斯）于前205年在底比斯称法老；'
                '底比斯与帕提里斯之世俗体文书以其第1至第6年及其继承者安赫温内菲尔（查翁诺弗里斯、安赫马基斯）之年至第19年纪年，托勒密国家“已无法在底比斯地区征税”。'
                '底比斯约于前199年失守，第五次叙利亚战争期间复得；托勒密军于前191年收复之，安赫温内菲尔得努比亚军支持，于前186年战败被俘（第二菲莱敕令；亚历山大祭司会议，'
                '前186年9月6日）。以自身纪年、都城与军队在边界之内据底比斯地区数年之本土法老国家，合于I1—I3（v1.57注；哈巴巴什与赫尔莫波利斯先例，S286）；同期库施据'
                '十二里地。证据等级A（I4 v1.24）：最早同时代记载为前205/204年（以霍尔温内菲尔第1年纪年之文书）。年代有争议。')],
    phases=[P(-205, -186, 'Horwennefer and Ankhwennefer', '霍尔温内菲尔与安赫温内菲尔',
              'From Horwennefer\'s proclamation at Thebes (205): the Thebaid under native pharaohs, the loss and recovery of Thebes, Ankhwennefer\'s raids '
              'into Middle Egypt and his Nubian allies, until his defeat and capture (186).',
              '自霍尔温内菲尔于底比斯称王（前205年）起：本土法老治下之底比斯地区，底比斯之失与复得，安赫温内菲尔袭掠中埃及及其努比亚盟军，至其战败被俘（前186年）止。')],
    ratings={}, source=SRCT, reason_en='D1 a (S288): S284 C027 tested; native pharaohs with their own regnal dating in the Thebaid for years')
GAR = d.add_polity(
    fields=dict(name_en='Kingdom of the Garamantes', name_zh='加拉曼特王国', region_id='reg.north_africa', present_day_codes='LBY;DZA;NER;TCD', founder_en='',
                founder_zh='', evidence_tier='A', enwiki='Garamantes', wikidata='Q839034'),
    spans=[dict(start=-19, end=669, start_precision=CI, end_precision=CI, certainty=DI, source=SRCG,
                note_en=TAG[0] + 'The Saharan kingdom of the Garamantes in the Fezzan, with its capital at Garama (Germa) (S284 C019, S288 D7 a). The people '
                'appear in Herodotus (5th century BCE) as "a very great nation"; Mattingly\'s Fezzan project shows towns, foggara irrigation, a hierarchy '
                'of settlements and royal tombs from the late first millennium BCE, the old hillfort capital Zinchecra giving way to Garama. The span '
                'runs from the first record of the state, Cornelius Balbus\' campaign that took Garama and fifteen settlements (19 BCE, Pliny; an '
                'alliance with Juba I in 46 is known only from Lucan\'s poem), to the last, Uqba ibn Nafi\'s conquest of the Fezzan (666–669), when '
                'the king of Jarma was captured: in between, the king\'s embassy to Rome after the Tacfarinas war (24, Tacitus), Valerius Festus\' '
                'campaign (69–70), the king\'s expedition to Agisymba with Julius Maternus (c. 90), Septimius Severus\' campaign (202–203) and the '
                'Garamantes\' peace with Byzantium and conversion (569, John of Biclar). Kings recorded in more than two dated years in an agreed region '
                'pass the foreign-records note (v1.42); no king is named. Evidence tier A (I4 v1.24): first contemporary record 19 BCE (Balbus\' triumph '
                'over the Garamantes, through Pliny). Dates disputed.',
                note_zh=TAG[1] + '费赞之撒哈拉加拉曼特王国，都加拉马（杰尔马）（S284 C019，S288 D7 a）。其民见于希罗多德（前5世纪），称为“极大之民族”；马丁利之费赞考古项目'
                '显示前1千纪末已有城镇、地下引水渠灌溉、聚落层级与王陵，旧都津切克拉山堡让位于加拉马。区间自国家之最早记载起，即科尔内利乌斯·巴尔布斯攻取加拉马及十五处'
                '聚落之役（前19年，普林尼；前46年与尤巴一世结盟仅见于卢坎之诗），至最后记载，即乌克巴·伊本·纳菲征服费赞（666—669年）、俘杰尔马之王止；其间有塔克法里纳斯'
                '战争后国王遣使罗马（24年，塔西佗）、瓦莱里乌斯·费斯图斯之役（69—70年）、国王偕尤利乌斯·马特努斯远征阿吉辛巴（约90年）、塞普蒂米乌斯·塞维鲁之役（202—203年）'
                '及与拜占庭议和并改宗（569年，比克拉之约翰）。国王见于两个以上可定年之年份且地域公认，合于外国记载注（v1.42）；无一王具名。证据等级A（I4 v1.24）：最早同时代'
                '记载为前19年（巴尔布斯战胜加拉曼特人之凯旋，经普林尼所录）。年代有争议。')],
    phases=[P(-19, 70, 'Balbus to Valerius Festus', '巴尔布斯至瓦莱里乌斯·费斯图斯',
              'From Balbus\' campaign (19 BCE): raids on the Tripolitanian cities, support for Tacfarinas (17–24) and the king\'s embassy to Rome (24), '
              'until Valerius Festus\' campaign (69–70).', '自巴尔布斯之役（前19年）起：袭掠的黎波里塔尼亚诸城，支持塔克法里纳斯（17—24年）与国王遣使罗马（24年），'
              '至瓦莱里乌斯·费斯图斯之役（69—70年）止。'),
            P(70, 202, 'The kingdom at peace with Rome', '与罗马和平相处之王国',
              'From Valerius Festus\' campaign (70; Ph3: a lasting peace): Garama rebuilt in stone, the Agisymba expedition, trans-Saharan trade, '
              'until Septimius Severus\' campaign (202).', '自瓦莱里乌斯·费斯图斯之役（70年；Ph3：持久和平）起：加拉马以石重建，阿吉辛巴远征，跨撒哈拉贸易，'
              '至塞普蒂米乌斯·塞维鲁之役（202年）止。'),
            P(202, 569, 'The late Garamantian kingdom', '晚期加拉曼特王国',
              'From Severus\' campaign (202): the Roman frontier forts of Tripolitania, the falling water table and the shrinking of settlement, until '
              'the conversion (569).', '自塞维鲁之役（202年）起：的黎波里塔尼亚之罗马边堡，地下水位下降与聚落缩减，至改宗（569年）止。',
              long_=('no datable turning point is recorded between Severus\' campaign and the conversion; the kingdom\'s decline is known from '
                     'archaeology only', '塞维鲁之役与改宗之间无可定年之转折记载；王国之衰落仅知于考古')),
            P(569, 669, 'The Christian Garamantes', '基督教化之加拉曼特人',
              'From the peace with Byzantium and the conversion (569; Ph3: a new religion): Garama\'s last century, until Uqba ibn Nafi\'s conquest '
              '(666–669).', '自与拜占庭议和并改宗（569年；Ph3：新宗教）起：加拉马之最后一世纪，至乌克巴·伊本·纳菲之征服（666—669年）止。')],
    ratings={}, source=SRCG, reason_en='D7 a (S288): S284 C019 tested; kings in Roman and Arab records of several dated years')
NEW = (CYR, MAG, MSY, THB, GAR)
ALL = (PTO, CAR, NUM, MAU) + NEW
SRC = {PTO: SRCP, CAR: SRCC, NUM: SRCN, MAU: SRCM, CYR: SRCY, MAG: SRCY, MSY: SRCN, THB: SRCT, GAR: SRCG}

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[PTO] = d.rephase(PTO, [
    P(-305, -246, 'Ptolemy I and Ptolemy II', '托勒密一世与托勒密二世',
      'From the royal title (305): Coele-Syria after Ipsus (301), Cyprus (295), the Museum and Library of Alexandria, the First and Second Syrian '
      'Wars and the Chremonidean War, the loss of Cyrenaica to Magas (c. 276), until Ptolemy III\'s accession (246).',
      '自称王（前305年）起：伊普苏斯之战（前301年）后取柯里叙利亚，塞浦路斯（前295年），亚历山大之缪斯宫与图书馆，第一、二次叙利亚战争与克雷莫尼德斯战争，'
      '昔兰尼加失于马加斯（约前276年），至托勒密三世即位（前246年）止。'),
    P(-246, -205, 'The Third Syrian War to the Great Revolt', '第三次叙利亚战争至大起义',
      'From Ptolemy III\'s accession and the Third Syrian War (246–241): Cyrenaica regained through Berenice II, the Canopus decree (238), the victory '
      'at Raphia (217) won with Egyptian phalangites, until the revolt of the Thebaid (205).',
      '自托勒密三世即位与第三次叙利亚战争（前246—前241年）起：经贝勒尼基二世复得昔兰尼加，卡诺普斯敕令（前238年），以埃及方阵兵赢得拉菲亚之战（前217年），'
      '至底比斯地区起事（前205年）止。'),
    P(-205, -186, 'The Great Theban Revolt', '底比斯大起义',
      'From the revolt of the Thebaid (205; Ph3: a civil war and the loss of Upper Egypt): the minority of Ptolemy V, the Fifth Syrian War and the loss '
      'of Coele-Syria (200), the Memphis decree of the Rosetta Stone (196), until Ankhwennefer\'s defeat (186).',
      '自底比斯地区起事（前205年；Ph3：内战与失去上埃及）起：托勒密五世年幼，第五次叙利亚战争与失去柯里叙利亚（前200年），罗塞塔石碑之孟菲斯敕令（前196年），'
      '至安赫温内菲尔战败（前186年）止。'),
    P(-186, -145, 'Ptolemy V and Ptolemy VI', '托勒密五世与托勒密六世',
      'From the end of the revolt (186): Cleopatra I\'s regency, Antiochus IV\'s invasion and the Roman ultimatum at Eleusis (168), the brothers\' '
      'quarrel and the Roman partition of 163, until Ptolemy VI\'s death in Syria (145).',
      '自起义平定（前186年）起：克利奥帕特拉一世摄政，安条克四世入侵与罗马于埃琉西斯之最后通牒（前168年），兄弟之争与前163年罗马之分国，至托勒密六世卒于叙利亚'
      '（前145年）止。'),
    P(-145, -116, 'Ptolemy VIII Euergetes II', '托勒密八世',
      'From Ptolemy VIII\'s return to Egypt (145): the expulsion of the scholars from Alexandria, the civil war with Cleopatra II (132–127), the amnesty '
      'decree (118), until his death (116).', '自托勒密八世回到埃及（前145年）起：学者被逐出亚历山大，与克利奥帕特拉二世之内战（前132—前127年），大赦敕令（前118年），'
      '至其去世（前116年）止。'),
    P(-116, -80, 'The sons of Cleopatra III', '克利奥帕特拉三世之子',
      'From Ptolemy IX\'s accession (116): his rivalry with Ptolemy X, Cyrenaica given to Apion (c. 105) and left to Rome (96), the destruction of '
      'Thebes after its revolt (88), until Ptolemy XI\'s murder (80).', '自托勒密九世即位（前116年）起：其与托勒密十世之争，昔兰尼加予阿皮翁（约前105年）'
      '并遗赠罗马（前96年），底比斯起事后被毁（前88年），至托勒密十一世遇害（前80年）止。'),
    P(-80, -51, 'Ptolemy XII Auletes', '托勒密十二世',
      'From Ptolemy XII\'s accession (80): his recognition by Rome (59), the annexation of Cyprus (58), Berenice IV\'s rule and his restoration by '
      'Gabinius (55), until his death (51).', '自托勒密十二世即位（前80年）起：罗马承认其王位（前59年），塞浦路斯被吞并（前58年），贝勒尼基四世执政与加比尼乌斯'
      '使其复位（前55年），至其去世（前51年）止。'),
    P(-51, -30, 'Cleopatra VII', '克利奥帕特拉七世',
      'From Cleopatra VII\'s accession (51): the war with Ptolemy XIII and Caesar\'s Alexandrian War (48–47), the alliance with Antony and the Donations '
      'of Alexandria (34), Actium (31), until Octavian\'s conquest (30).', '自克利奥帕特拉七世即位（前51年）起：与托勒密十三世之战及凯撒之亚历山大战争'
      '（前48—前47年），与安东尼结盟及亚历山大捐赠（前34年），亚克兴之战（前31年），至屋大维征服（前30年）止。')],
    source=SRCP, reason='re-phased (§1a)')
PHS[CAR] = d.rephase(CAR, [
    P(-814, -654, 'The Tyrian colony', '推罗之殖民地',
      'From the traditional foundation by Elissa (814): a trading settlement on the Byrsa sending offerings to Melqart of Tyre, the oldest tophet and '
      'harbour, until the settlement of Ebusus (654).', '自埃莉莎之传统建城（前814年）起：比尔萨山上之商业定居点，向推罗之梅尔卡特献祭，最早之托非特与港口，'
      '至殖民伊布苏斯（前654年）止。',
      long_=('no datable turning point between the traditional foundation and the colony\'s first settlement abroad', '传统建城与殖民地首次海外殖民之间无可定年之转折')),
    P(-654, -550, 'Expansion in the western Mediterranean', '于西地中海扩张',
      'From the settlement of Ebusus (654): Carthage at the head of the Phoenician West after the Babylonian siege of Tyre, Hanno I and Malchus\' wars '
      'in Sicily and Sardinia, until Mago\'s rise (c. 550).', '自殖民伊布苏斯（前654年）起：巴比伦围推罗后迦太基居腓尼基西方之首，汉诺一世与马尔库斯于西西里与'
      '撒丁之战，至马戈崛起（约前550年）止。'),
    P(-550, -480, 'The Magonid hegemony', '马戈王朝之霸权',
      'From Mago I (c. 550): the battle of Alalia with the Etruscans (c. 540), the conquest of Sardinia, the first treaty with Rome (509), until the '
      'defeat at Himera (480).', '自马戈一世（约前550年）起：与伊特鲁里亚人共战阿拉利亚（约前540年），征服撒丁，与罗马之首份条约（前509年），至希梅拉之败（前480年）止。'),
    P(-480, -409, 'After Himera', '希梅拉之后',
      'From the defeat at Himera (480; Ph3): the council of elders over the kings, the voyages of Hanno and Himilco, the conquest of the Libyan '
      'hinterland, peace in Sicily, until the intervention for Segesta (409).', '自希梅拉之败（前480年；Ph3）起：长老院凌驾于王，汉诺与希米尔科之航行，'
      '征服利比亚腹地，西西里之和平，至应塞杰斯塔之请出兵（前409年）止。'),
    P(-409, -340, 'The Sicilian wars with Dionysius', '与狄奥尼修斯之西西里战争',
      'From the invasion of Sicily (409): Selinus, Himera and Akragas destroyed, the wars with Dionysius I (405–367), the Libyan revolt of 396, the '
      'second treaty with Rome (348), until Hanno the Great (340).', '自入侵西西里（前409年）起：塞利努斯、希梅拉与阿克拉加斯被毁，与狄奥尼修斯一世之战'
      '（前405—前367年），前396年利比亚人起事，与罗马之第二份条约（前348年），至大汉诺（前340年）止。'),
    P(-340, -308, 'Hanno the Great to Bomilcar', '大汉诺至博米尔卡',
      'From Hanno the Great (340): the defeat at the Crimissus by Timoleon (339), Agathocles\' invasion of Africa (310–307), until Bomilcar\'s failed '
      'coup (308).', '自大汉诺（前340年）起：克里米苏斯河败于提摩勒昂（前339年），阿加托克利斯入侵非洲（前310—前307年），至博米尔卡政变失败（前308年）止。'),
    P(-308, -264, 'The Carthaginian republic', '迦太基共和国',
      'From Bomilcar\'s failed coup (308; Ph2: a change of government type): the suffetes, the council and the Hundred and Four, the war with Pyrrhus '
      '(278–276), until the First Punic War (264).', '自博米尔卡政变失败（前308年；Ph2：政体变更）起：苏菲特、长老院与百零四人院，与皮洛士之战（前278—前276年），'
      '至第一次布匿战争（前264年）止。'),
    P(-264, -241, 'The First Punic War', '第一次布匿战争',
      'From the war over Messana (264; Ph3): the naval war with Rome, Regulus\' invasion of Africa, Hamilcar Barca in Sicily, until the defeat at the '
      'Aegates and the loss of Sicily (241).', '自墨西拿之争（前264年；Ph3）起：与罗马之海战，雷古卢斯入侵非洲，哈米尔卡·巴卡于西西里，至埃加迪之败与失去西西里'
      '（前241年）止。'),
    P(-241, -218, 'The Mercenary War and Barcid Iberia', '雇佣兵战争与巴卡家族之伊比利亚',
      'From the end of the war (241): the Mercenary War (241–238), the loss of Sardinia (238), Hamilcar, Hasdrubal and Hannibal\'s conquests in Iberia '
      'and the Ebro treaty (226), until the Second Punic War (218).', '自战争结束（前241年）起：雇佣兵战争（前241—前238年），失去撒丁（前238年），哈米尔卡、'
      '哈斯德鲁巴与汉尼拔于伊比利亚之征服及埃布罗条约（前226年），至第二次布匿战争（前218年）止。'),
    P(-218, -201, 'The Second Punic War', '第二次布匿战争',
      'From Hannibal\'s march on Italy (218; Ph3): Cannae (216), the loss of Iberia (206), Scipio\'s invasion of Africa and Zama (202), until the '
      'peace of 201.', '自汉尼拔进军意大利（前218年；Ph3）起：坎尼会战（前216年），失去伊比利亚（前206年），西庇阿入侵非洲与扎马之战（前202年），至前201年之和约止。'),
    P(-201, -149, 'Under the treaty of 201', '前201年条约之下',
      'From the peace of 201 (Ph3: the loss of the empire): Hannibal\'s suffeteship (196), the indemnity paid, Masinissa\'s seizures of Carthaginian land, '
      'the war against Numidia (151), until Rome\'s declaration of war (149).', '自前201年和约（Ph3：帝国丧失）起：汉尼拔任苏菲特（前196年），偿清赔款，'
      '马西尼萨侵夺迦太基土地，对努米底亚之战（前151年），至罗马宣战（前149年）止。'),
    P(-149, -146, 'The Third Punic War', '第三次布匿战争',
      'From Rome\'s declaration of war (149): the surrender of arms, the siege of the city, until its capture and destruction (146).',
      '自罗马宣战（前149年）起：交出武器，城市被围，至城破被毁（前146年）止。',
      short=('the final war, a siege that suspended the city\'s ordinary life, treated by historiography as a period of its own', '最后之战争，围城使城市常态中止，'
             '史学视为独立时期'))],
    source=SRCC, reason='re-phased (§1a)')
PHS[NUM] = d.rephase(NUM, [
    P(-213, -205, 'The Massylian kingdom of Gaia', '盖亚之马西利王国',
      'From Gaia\'s first record (213, at war with Syphax as Carthage\'s ally): Masinissa\'s victories for Carthage in Africa and Spain, Gaia\'s death '
      '(207) and the succession struggle of Oezalces, Capussa, Lacumazes and Mazaetullus, until Syphax took the kingdom (205).',
      '自盖亚之最早记载（前213年，以迦太基盟友身份与西法克斯交战）起：马西尼萨为迦太基于非洲与西班牙之胜利，盖亚之死（前207年）及厄扎尔克斯、卡普萨、'
      '拉库马泽斯与马扎图卢斯之继承之争，至西法克斯夺取王国（前205年）止。',
      short=('the whole first span; a mandatory boundary (§1a Ph2 c) follows the gap', '第一存续区间之全部；中断后为强制分界（§1a 第2条c）')),
    P(-203, -148, 'Reign of Masinissa', '马西尼萨之统治',
      'From Masinissa\'s recovery of the kingdom (203): Zama (202) and the union of Numidia, settled farming and towns, the seizure of the Emporia and '
      'Carthaginian land, the war with Carthage (151), until his death (148).', '自马西尼萨收复王国（前203年）起：扎马之战（前202年）与努米底亚统一，'
      '定居农耕与城镇，夺取恩波里亚与迦太基土地，与迦太基之战（前151年），至其去世（前148年）止。'),
    P(-148, -118, 'Micipsa and his brothers', '密西撒及其兄弟',
      'From Masinissa\'s death (148): Scipio\'s division of the royal functions among Micipsa, Gulussa and Mastanabal, the Third Punic War, Micipsa\'s '
      'rule from Cirta, until his death (118).', '自马西尼萨之死（前148年）起：西庇阿将王权分予密西撒、古鲁撒与马斯塔纳巴尔，第三次布匿战争，密西撒居瑟尔塔治国，'
      '至其去世（前118年）止。'),
    P(-118, -105, 'The Jugurthine crisis', '朱古达危机',
      'From Micipsa\'s death (118): the joint heirs and Hiempsal\'s murder, the Roman division of 116, the sack of Cirta (112) and the Jugurthine War, '
      'until Jugurtha\'s capture (105).', '自密西撒之死（前118年）起：共同继承人与西耶普萨遇害，前116年罗马分国，瑟尔塔被洗劫（前112年）与朱古达战争，'
      '至朱古达被擒（前105年）止。'),
    P(-105, -81, 'Gauda and Hiempsal II', '高达与西耶普萨二世',
      'From the end of the Jugurthine War (105; Ph3: western Numidia lost to Mauretania): Gauda under Roman settlement, the division of 88 between '
      'his sons, until the usurper Hiarbas and Pompey\'s campaign (81).', '自朱古达战争结束（前105年；Ph3：西部失于毛里塔尼亚）起：罗马安排下之高达，'
      '前88年其诸子分国，至篡位者希亚尔巴斯与庞培之役（前81年）止。'),
    P(-81, -46, 'Hiempsal II restored and Juba I', '西耶普萨二世复位与尤巴一世',
      'From Pompey\'s campaign (81): Hiempsal II restored, Juba I\'s accession (60), his alliance with the Pompeians and the defeat of Curio (49), '
      'until Thapsus (46).', '自庞培之役（前81年）起：西耶普萨二世复位，尤巴一世即位（前60年），其与庞培派结盟并击败库里奥（前49年），至塔普苏斯之战（前46年）止。')],
    source=SRCN, reason='re-phased (§1a); the earlier span of D3 a')
PHS[MAU] = d.rephase(MAU, [
    P(-110, -80, 'Bocchus I and the Jugurthine War', '博库斯一世与朱古达战争',
      'From Bocchus I (c. 110): the alliance with Jugurtha, the betrayal of his son-in-law to Sulla and the gain of western Numidia (105), the gift '
      'of a monument on the Capitol (91), until his death (c. 80).', '自博库斯一世（约前110年）起：与朱古达结盟，出卖其婿予苏拉并得努米底亚西部（前105年），'
      '于卡皮托利山献纪念物（前91年），至其去世（约前80年）止。'),
    P(-80, -49, 'Mastanesosus', '马斯塔内索苏斯',
      'From Mastanesosus\' accession (c. 80): the court at Iol, the rival kings Ascalis and Leptasta and Sertorius\' war in Tingis (81–80), until his '
      'death (49).', '自马斯塔内索苏斯即位（约前80年）起：约尔之宫廷，对立之王阿斯卡利斯与莱普塔斯塔及塞多留于廷吉斯之战（前81—前80年），至其去世（前49年）止。'),
    P(-49, -33, 'Bocchus II and Bogud', '博库斯二世与博古德',
      'From the division of 49 (Bocchus II in the east, Bogud in the west): both kings with Caesar against Juba I and at Munda, Bocchus\' share of '
      'Numidia (46), his seizure of the west (38), until his death and bequest to Octavian (33).', '自前49年分治（博库斯二世据东部，博古德据西部）起：二王助凯撒'
      '对抗尤巴一世并战于蒙达，博库斯分得努米底亚之一部（前46年），夺取西部（前38年），至其去世并遗国于屋大维（前33年）止。')],
    source=SRCM, reason='re-phased (§1a)')
for p_ in NEW:
    PHS[p_] = [x['phase_id'] for x in sorted(d.phases(p_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = 0
def R(pid_, rid, name, zh, s, e, cert, lst, ind, x=('', ''), title=KG, alt=None, role='monarch', sp=None, ep=None, src=None):
    """rid None = add; e None = floruit row (end unknown). lst, ind, x: (en, zh) pairs for the enwiki list, the independent list, a remark."""
    global N_SET, N_ADD
    nen = f'enwiki: {lst[0]}; {ind[0]}' + (f'. {x[0]}' if x[0] else '')
    nzh = f'英文维基：{lst[1]}；{ind[1]}' + (f'。{x[1]}' if x[1] else '')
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
        d.set_ruler(rid, source=src or SRC[pid_], name_en=name, name_zh=zh, title_id=title, role=role, **f)
        N_SET += 1
    else:
        d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=name, name_zh=zh, **f)
        N_ADD += 1
EX = ''   # exact year bounds
LV_ = lambda en, zh: (f'Livius: {en}', f'Livius：{zh}')

# --- the Ptolemies: 21 legacy rows checked, 13 added (Ptolemaic dynasty list and infoboxes; Livius)
assert len(d.rulers(PTO)) == 21
for rid, nm, zh, s, e, cert, le, lzh, ie, izh, xe, xz, ti, alt, role in [
        ('R002646', 'Ptolemy I Soter', '托勒密一世', -305, -282, C, '305–282 (list and infobox)', '前305—前282年（列表与信息框）', 'late summer 306 – 27 January 282', '前306年夏末—前282年1月27日', '', '', BA, None, 'monarch'),
        ('R002647', 'Ptolemy II Philadelphus', '托勒密二世', -284, -246, PR, 'co-ruler from 285, infobox 28 March 284 – 28 January 246', '前285年起共治，信息框前284年3月28日—前246年1月28日', '27 January 282 – 28 January 246', '前282年1月27日—前246年1月28日', 'Co-ruler with his father 284–282, sole king from 282', '前284—前282年与其父共治，前282年起独治', BA, None, 'monarch'),
        (None, 'Ptolemy Epigonos', '托勒密·埃皮戈诺斯', -267, -259, DI, 'co-ruler with his uncle Ptolemy II, c. 267–c. 259/258', '与其舅托勒密二世共治，约前267—约前259/258年', 'not listed', '未列', 'Son of Lysimachus and Arsinoe II; the co-regency is known from dating formulae of Ptolemy II\'s papyri', '利西马科斯与阿尔西诺伊二世之子；共治见于托勒密二世纸草之纪年格式', BA, None, 'monarch'),
        ('R002648', 'Ptolemy III Euergetes', '托勒密三世', -246, -222, PR, '28 January 246 – November/December 222 (infobox; list 221)', '前246年1月28日—前222年11/12月（信息框；列表作前221年）', '28 January 246 – after 5 February 222', '前246年1月28日—前222年2月5日后', '', '', BA, None, 'monarch'),
        ('R002649', 'Ptolemy IV Philopator', '托勒密四世', -222, -204, PR, '221–204 (infobox; list 221–203)', '前221—前204年（信息框；列表作前221—前203年）', 'before 16 February 222 – before 8 September 204', '前222年2月16日前—前204年9月8日前', 'Start set to 222, where his father\'s reign ends', '起年定于前222年，与其父之终年衔接', BA, None, 'monarch'),
        ('R002650', 'Ptolemy V Epiphanes', '托勒密五世', -204, -180, C, 'July/August 204 – September 180', '前204年7/8月—前180年9月', '29 November 205 – after 20 May 180', '前205年11月29日—前180年5月20日后', '', '', BA, None, 'monarch'),
        ('R002651', 'Ptolemy VI Philometor', '托勒密六世', -180, -164, C, '180–164', '前180—前164年', '180 – July 145 (one reign)', '前180年—前145年7月（作一次在位）', 'Expelled by Ptolemy VIII in 164', '前164年为托勒密八世所逐', BA, None, 'monarch'),
        ('R002652', 'Ptolemy VIII Physcon', '托勒密八世', -170, -164, C, '170–164 with Ptolemy VI and Cleopatra II (infobox; legacy end 163)', '前170—前164年与托勒密六世及克利奥帕特拉二世共治（信息框；旧数据止年作前163年）', 'not listed separately', '未单列', '', '', BA, ('Ptolemy VIII Euergetes II', '托勒密八世·欧尔葛特斯二世'), 'monarch'),
        ('R002653', 'Ptolemy VI Philometor', '托勒密六世', -163, -145, C, '163–145', '前163—前145年', '180 – July 145', '前180年—前145年7月', 'Restored by the Alexandrians and Rome (163)', '由亚历山大人与罗马复位（前163年）', BA, None, 'monarch'),
        ('R002654', 'Ptolemy VIII Physcon', '托勒密八世', -145, -131, C, '145–132/131 with Cleopatra II and Cleopatra III (legacy 145–116 as one row)', '前145—前132/131年与克利奥帕特拉二世及三世共治（旧数据作前145—前116年一行）', 'before 8 August 145 – 28 June 116 (one reign)', '前145年8月8日前—前116年6月28日（作一次在位）', 'Driven from Alexandria by Cleopatra II\'s rising (131); he held most of the country in the civil war', '为克利奥帕特拉二世之起事逐出亚历山大（前131年）；内战中据国内大部', BA, ('Ptolemy VIII Euergetes II', '托勒密八世·欧尔葛特斯二世'), 'monarch'),
        (None, 'Ptolemy VIII Physcon', '托勒密八世', -127, -116, C, '127/126–116 with Cleopatra III and (from 124) Cleopatra II', '前127/126—前116年与克利奥帕特拉三世及（前124年起）二世共治', 'to 28 June 116', '至前116年6月28日', '', '', BA, ('Ptolemy VIII Euergetes II', '托勒密八世·欧尔葛特斯二世'), 'monarch'),
        (None, 'Ptolemy VIII Physcon', '托勒密八世', -163, -145, DI, 'king of Cyrene 163–145, his share under the Roman settlement of 163; he claimed Cyprus and used the royal style of Egypt', '前163—前145年为昔兰尼王，系前163年罗马安排之份地；其索求塞浦路斯并沿用埃及王号', 'Livius "Cyrenaica": made governor of Cyrenaica in 163', 'Livius“昔兰尼加”：前163年任昔兰尼加总督', 'A share of the realm held by a prince of the house for 18 years (S284 R3 a: under about 25 years, so not a polity; recorded S288)', '王室成员据国之份地18年（S284 R3 a：不足约25年，故非政权；S288另行记录）', BA, ('Ptolemy VIII Euergetes II', '托勒密八世·欧尔葛特斯二世'), 'rival_claimant'),
        (None, 'Cleopatra II', '克利奥帕特拉二世', -170, -164, C, '170–164 with Ptolemy VI and Ptolemy VIII (infobox)', '前170—前164年与托勒密六世及八世共治（信息框）', 'not listed separately (consort)', '未单列（配偶）', '', '', BS, None, 'monarch'),
        ('R002655', 'Cleopatra II', '克利奥帕特拉二世', -163, -127, C, '163–127, sole monarch at Alexandria 131–127 (infobox; legacy row 131–127)', '前163—前127年，前131—前127年于亚历山大独治（信息框；旧数据作前131—前127年）', 'not listed separately', '未单列', 'Fled to Syria (127)', '逃往叙利亚（前127年）', BS, None, 'monarch'),
        (None, 'Cleopatra II', '克利奥帕特拉二世', -124, -116, PR, '124–116/115, reconciled with Ptolemy VIII', '前124—前116/115年，与托勒密八世和解', 'not listed separately', '未单列', '', '', BS, None, 'monarch'),
        (None, 'Cleopatra III', '克利奥帕特拉三世', -142, -131, PR, 'first reign 142–131 (infobox; list 141–131)', '第一次在位前142—前131年（信息框；列表作前141—前131年）', 'not listed for this reign', '本次在位未列', '', '', BS, None, 'monarch'),
        (None, 'Cleopatra III', '克利奥帕特拉三世', -127, -101, C, 'second reign 127–101', '第二次在位前127—前101年', 'with Ptolemy IX October 116 – 107 and Ptolemy X 107 – October 101', '前116年10月—前107年与托勒密九世、前107年—前101年10月与托勒密十世共治', '', '', BS, None, 'monarch'),
        ('R002656', 'Ptolemy IX Soter', '托勒密九世', -116, -107, C, '116–107 with Cleopatra III', '前116—前107年与克利奥帕特拉三世共治', 'October 116 – September/October 107', '前116年10月—前107年9/10月', '', '', BA, ('Ptolemy IX Lathyros', '托勒密九世·拉提鲁斯'), 'monarch'),
        ('R002657', 'Ptolemy X Alexander I', '托勒密十世', -107, -88, C, '107–88', '前107—前88年', 'September/October 107 – October 88', '前107年9/10月—前88年10月', '', '', BA, None, 'monarch'),
        (None, 'Berenice III', '贝勒尼基三世', -101, -88, PR, '101–88 with Ptolemy X', '前101—前88年与托勒密十世共治', 'not listed separately (consort of Ptolemy X)', '未单列（托勒密十世之配偶）', '', '', BS, None, 'monarch'),
        ('R002658', 'Ptolemy IX Soter', '托勒密九世', -88, -81, C, '88–81', '前88—前81年', 'before 1 November 88 – late December 81', '前88年11月1日前—前81年12月底', '', '', BA, ('Ptolemy IX Lathyros', '托勒密九世·拉提鲁斯'), 'monarch'),
        ('R002659', 'Berenice III', '贝勒尼基三世', -81, -80, C, '81–80', '前81—前80年', 'not listed', '未列', '', '', BS, None, 'monarch'),
        (None, 'Ptolemy XI Alexander II', '托勒密十一世', -80, -80, C, '80, married and murdered Berenice III and was killed 19 days later', '前80年，娶贝勒尼基三世并杀之，19日后被杀', '80', '前80年', 'Installed by Sulla; a full reign however short', '由苏拉扶立；正式在位，虽短亦录', BA, None, 'monarch'),
        ('R002660', 'Ptolemy XII Auletes', '托勒密十二世', -80, -58, C, 'c. 80–58 (first reign)', '约前80—前58年（第一次在位）', 'before 11 September 80 – before 7 September 58', '前80年9月11日前—前58年9月7日前', '', '', BA, None, 'monarch'),
        (None, 'Cleopatra V Tryphaena', '克利奥帕特拉五世', -79, -69, DI, '79–69 with Ptolemy XII', '前79—前69年与托勒密十二世共治', 'not listed separately', '未单列', 'Perhaps the same person as Cleopatra VI (Huß)', '或与克利奥帕特拉六世为同一人（胡斯）', BS, None, 'monarch'),
        ('R002661', 'Berenice IV', '贝勒尼基四世', -58, -55, C, '58–55', '前58—前55年', 'before 7 September 58 – March/April 55 (rival ruler)', '前58年9月7日前—前55年3/4月（对立统治者）', 'Ruled while Ptolemy XII was in Rome; killed at his restoration', '托勒密十二世在罗马时执政；其复位时被杀', BS, None, 'monarch'),
        (None, 'Cleopatra VI Tryphaena', '克利奥帕特拉六世', -58, -57, DI, '58–57 with Berenice IV', '前58—前57年与贝勒尼基四世共治', 'not listed', '未列', 'Perhaps the same person as Cleopatra V', '或与克利奥帕特拉五世为同一人', BS, None, 'monarch'),
        ('R002662', 'Ptolemy XII Auletes', '托勒密十二世', -55, -51, C, '55–51 (second reign)', '前55—前51年（第二次在位）', 'March/April 55 – February/March 51', '前55年3/4月—前51年2/3月', 'Restored by Gabinius\' army (the Rus model, S30)', '由加比尼乌斯之军复位（罗斯模式，S30）', BA, None, 'monarch'),
        ('R002664', 'Cleopatra VII', '克利奥帕特拉七世', -51, -30, C, '51–30', '前51—前30年', 'February/March 51 – 30 August 31 with her co-rulers; died August 30', '前51年2/3月起与共治者在位；前30年8月去世', '', '', BS, ('Cleopatra VII Philopator', '克利奥帕特拉七世·菲洛帕托尔'), 'monarch'),
        ('R002663', 'Ptolemy XIII', '托勒密十三世', -51, -47, C, '51–47', '前51—前47年', 'February/March 51 – 14 January 47', '前51年2/3月—前47年1月14日', '', '', BA, ('Ptolemy XIII Theos Philopator', '托勒密十三世'), 'monarch'),
        (None, 'Arsinoe IV', '阿尔西诺伊四世', -48, -47, PR, 'September 48 – January 47, rival queen with Ptolemy XIII', '前48年9月—前47年1月，与托勒密十三世同为对立女王', 'not listed', '未列', 'Proclaimed by the army against Cleopatra and Caesar in the Alexandrian War', '亚历山大战争中由军队拥立以对抗克利奥帕特拉与凯撒', BS, None, 'rival_claimant'),
        ('R002665', 'Ptolemy XIV', '托勒密十四世', -47, -44, C, 'early 47 – August 44', '前47年初—前44年8月', 'February 47 – after 26 July 44', '前47年2月—前44年7月26日后', '', '', BA, ('Ptolemy XIV Philopator', '托勒密十四世'), 'monarch'),
        ('R002666', 'Ptolemy XV Caesarion', '托勒密十五世', -44, -30, C, '2 September 44 – 12 August 30', '前44年9月2日—前30年8月12日', 'August 44 – 30', '前44年8月—前30年', '', '', BA, ('Caesarion', '凯撒里昂'), 'monarch')]:
    R(PTO, rid, nm, zh, s, e, cert, (le, lzh), LV_(ie, izh), x=(xe, xz), title=ti, alt=alt, role=role)

# --- Cyrene (Battiads): 10 rows (List of kings of Cyrene; Livius, Britannica)
CL_ = lambda en, zh: (f'Livius: {en}', f'Livius：{zh}')
for nm, zh, s, e, cert, le, lzh, ie, izh, xe, xz, ti, role in [
        ('Battus I', '巴图斯一世', -631, -600, PR, '630–600 (Battiadae: c. 631–600)', '前630—前600年（巴提亚德条：约前631—前600年）', 'c. 631–c. 599', '约前631—约前599年', 'Founder of Cyrene', '昔兰尼之建立者', KG, 'monarch'),
        ('Arcesilaus I', '阿尔克西拉乌斯一世', -600, -583, PR, '600–583', '前600—前583年', 'c. 599–c. 583', '约前599—约前583年', '', '', KG, 'monarch'),
        ('Battus II', '巴图斯二世', -583, -560, PR, '583–560, "the Blessed"', '前583—前560年，“有福者”', 'c. 583–c. 560', '约前583—约前560年', '', '', KG, 'monarch'),
        ('Arcesilaus II', '阿尔克西拉乌斯二世', -560, -550, PR, '560–550, "the Cruel"', '前560—前550年，“残暴者”', 'c. 560–c. 550', '约前560—约前550年', '', '', KG, 'monarch'),
        ('Learchus', '利阿库斯', -550, -550, DI, '550 (disputed): brother or friend of Arcesilaus II, murdered him and ruled as regent until killed by Eryxo', '前550年（有争议）：阿尔克西拉乌斯二世之弟或友，弑之并以摄政执政，后为埃律克索所杀', 'not listed', '未列', '', '', RG, 'regent'),
        ('Battus III', '巴图斯三世', -550, -530, PR, '550–530, "the Lame"; Demonax\'s reform', '前550—前530年，“跛者”；德莫纳克斯改革', 'c. 550–c. 530', '约前550—约前530年', '', '', KG, 'monarch'),
        ('Arcesilaus III', '阿尔克西拉乌斯三世', -530, -515, PR, '530–515; submitted to Cambyses (525); exiled and restored', '前530—前515年；臣服冈比西斯（前525年）；曾流亡而复位', 'c. 530–c. 514', '约前530—约前514年', '', '', KG, 'monarch'),
        ('Pheretima', '菲雷提玛', -515, -515, DI, 'not in the list; "Arcesilaus III": his mother ruled Cyrene until her death (515)', '列表未载；“阿尔克西拉乌斯三世”条：其母治昔兰尼至去世（前515年）', 'not listed', '未列', 'Brought Aryandes\' Persian army against Barca', '引阿里安德斯之波斯军攻巴尔卡', QR, 'regent'),
        ('Battus IV', '巴图斯四世', -515, -465, PR, '515–465, "the Fair"; client of the Persians', '前515—前465年，“美男子”；波斯之附庸', 'c. 514–c. 470', '约前514—约前470年', '', '', KG, 'monarch'),
        ('Arcesilaus IV', '阿尔克西拉乌斯四世', -465, -440, PR, '465–440; Pindar\'s Pythians IV–V', '前465—前440年；品达《皮提亚颂》第四、五首', 'c. 470–c. 440; Britannica: the Battiads ruled for eight generations, until c. 440', '约前470—约前440年；大英百科：巴提亚德王室传八代，至约前440年', 'Killed with his son at Euesperides', '与其子被杀于欧埃斯佩里德斯', KG, 'monarch')]:
    R(CYR, None, nm, zh, s, e, cert, (le, lzh), CL_(ie, izh), x=(xe, xz), title=ti, role=role)

# --- the kingdom of Magas (D2 a): 3 rows
for nm, zh, s, e, cert, le, lzh, ie, izh, xe, xz, ti in [
        ('Magas', '马加斯', -276, -250, DI, '276–250 (list; infobox: governor 300–276); coronation dated 283–280 or 276/274', '前276—前250年（列表；信息框：前300—前276年为总督）；加冕年代或作前283—前280年或前276/274年', 'Livius "Cyrenaica": a period of independence under Magas', 'Livius“昔兰尼加”：马加斯时一度独立', '', '', BA),
        ('Demetrius the Fair', '美男子德米特里', -250, -249, PR, '250–249', '前250—前249年', 'not listed', '未列', 'Son of Demetrius Poliorcetes; killed at Berenice\'s instigation', '围城者德米特里之子；为贝勒尼基所杀', BA),
        ('Berenice II', '贝勒尼基二世', -250, -246, DI, 'queen 258–246 alongside Magas and then Demetrius, contested by a koinon (list; infobox 258–247/246); counted from her father\'s death', '前258—前246年为女王，先后与马加斯、德米特里共治，为科伊农所争（列表；信息框前258—前247/246年）；自其父去世起计', 'not listed', '未列', '', '', BS)]:
    R(MAG, None, nm, zh, s, e, cert, (le, lzh), (ie, izh), x=(xe, xz), title=ti)

# --- the Masaesyli: 2 rows; the Theban kingdom (D1 a): 2 rows
R(MSY, None, 'Syphax', '西法克斯', -213, -203, PR, ('c. 225–c. 203 (list; infobox c. 215 in one revision); captured 203, died 202', '约前225—约前203年（列表）；前203年被俘，前202年卒'),
  ('Erenow list: 206–202 over Numidia; coins "Syphax the king"', 'Erenow列表：前206—前202年统治努米底亚；钱币铭“国王西法克斯”'), x=('Clipped to the span (first record 213)', '截至区间起点（最早记载前213年）'))
R(MSY, None, 'Vermina', '维尔米纳', -203, -200, PR, ('c. 203–? (list); made peace with Rome in 200', '约前203年起（列表）；前200年与罗马议和'),
  ('Walsh (JRS): Roman recognition of Vermina (Livy 31.19), coins with the legend VRMND', '沃尔什（JRS）：罗马承认维尔米纳（李维31.19），钱币铭VRMND'), ep='floruit',
  x=('His later years and his son Archobarzane (named in 153) are outside the span', '其晚年及其子阿尔科巴尔扎内（见于前153年）在区间之外'))
R(THB, None, 'Horwennefer', '霍尔温内菲尔', -205, -200, PR, ('206/205–201/200 (infobox)', '前206/205—前201/200年（信息框）'),
  ('documents of his years 1 and 4 (205/204, 201) at Pathyris and Thebes (attalus.org)', '帕提里斯与底比斯以其第1、4年纪年之文书（前205/204年、前201年）（attalus.org）'),
  title=PH, alt=('Haronnophris', '哈龙诺弗里斯'))
R(THB, None, 'Ankhwennefer', '安赫温内菲尔', -200, -186, PR, ('201/200–187/186 (infobox)', '前201/200—前187/186年（信息框）'),
  ('the second Philae decree (186): Chaonnophris captured by Ptolemy\'s general', '第二菲莱敕令（前186年）：查翁诺弗里斯为托勒密之将所俘'),
  title=PH, alt=('Chaonnophris', '查翁诺弗里斯'))

# --- Carthage: 15 legacy rows checked, 3 added (List of monarchs of Carthage, Magonids; History Files)
assert len(d.rulers(CAR)) == 15
HC_ = lambda en, zh: (f'History Files: {en}', f'History Files：{zh}')
MLK = ('Title: Punic mlk, perhaps the chief suffete; the list is tagged disputed and "leading experts have been sceptical" of reconstructing it (Magonids)',
       '称号：布匿语mlk，或即首席苏菲特；该列表标为有争议，“权威学者对其能否重建持怀疑”（马戈王朝条）')
for rid, nm, zh, s, e, le, lzh, ie, izh, alt in [
        ('R001195', 'Dido', '狄多', -814, -760, 'c. 814–c. 760, legendary founder', '约前814—约前760年，传说中之建立者', 'Elissa Deido c. 814–760', '埃莉莎·狄多约前814—前760年', ('Elissa', '埃莉莎')),
        (None, 'Hanno I', '汉诺一世', -580, -556, 'c. 580–c. 556', '约前580—约前556年', 'c. 580–556', '约前580—前556年', None),
        (None, 'Malchus', '马尔库斯', -556, -550, 'c. 556–c. 550; a general who seized the city (Justin)', '约前556—约前550年；夺取城市之将军（查士丁）', 'c. 556–550', '约前556—前550年', None),
        ('R001196', 'Mago I', '马戈一世', -550, -530, 'c. 550–c. 530', '约前550—约前530年', 'c. 550–510', '约前550—前510年', None),
        ('R001197', 'Hasdrubal I', '哈斯德鲁巴一世', -530, -510, 'c. 530–c. 510; "invested eleven times" (Justin)', '约前530—约前510年；“十一次受任”（查士丁）', 'c. 510–499', '约前510—前499年', None),
        ('R001198', 'Hamilcar I', '哈米尔卡一世', -510, -480, 'c. 510–480; killed at Himera', '约前510—前480年；死于希梅拉', '499–480', '前499—前480年', None),
        ('R001199', 'Hanno II', '汉诺二世', -480, -440, '480–440, conjectured to be Hanno the Navigator', '前480—前440年，或即航海家汉诺', 'c. 480–440', '约前480—前440年', ('Hanno the Navigator', '航海家汉诺')),
        ('R001200', 'Himilco I', '希米尔科一世', -460, -410, '460–410, in Sicily', '前460—前410年，在西西里', 'c. 460–410, ruled the Sicilian settlement', '约前460—前410年，治西西里定居地', ('Himilco the Navigator', '航海家希米尔科')),
        ('R001201', 'Hannibal I', '汉尼拔一世', -440, -406, '440–406; destroyed Selinus and Himera (409)', '前440—前406年；毁塞利努斯与希梅拉（前409年）', '440–406', '前440—前406年', ('Hannibal Mago', '汉尼拔·马戈')),
        ('R001202', 'Himilco II', '希米尔科二世', -406, -396, '406–396', '前406—前396年', '406–396', '前406—前396年', None),
        ('R001203', 'Mago II', '马戈二世', -396, -375, '396–375', '前396—前375年', '396–383', '前396—前383年', None),
        ('R001204', 'Mago III', '马戈三世', -375, -344, '375–344', '前375—前344年', '360–344', '前360—前344年', None),
        ('R001205', 'Hanno III', '汉诺三世', -344, -340, '344–340', '前344—前340年', 'not listed (Hanno the Great 382–360)', '未列（大汉诺前382—前360年）', None),
        ('R001206', 'Hanno the Great', '大汉诺', -340, -337, '340–337 (as Hanno I)', '前340—前337年（作汉诺一世）', '340–339', '前340—前339年', ('Hanno I the Great', '汉诺一世')),
        ('R001207', 'Gisco', '吉斯科', -337, -330, '337–330', '前337—前330年', '339–330', '前339—前330年', None),
        ('R001208', 'Hamilcar II', '哈米尔卡二世', -330, -309, '330–309', '前330—前309年', '330–309', '前330—前309年', None),
        ('R001209', 'Bomilcar', '博米尔卡', -309, -308, '309–308; his coup to restore royal power failed', '前309—前308年；其恢复王权之政变失败', '309–308', '前309—前308年', None)]:
    R(CAR, rid, nm, zh, s, e, DI, (le, lzh), HC_(ie, izh), x=MLK, title=QU if nm == 'Dido' else KG, alt=alt)
R(CAR, None, 'Hannibal', '汉尼拔', -196, -195, C, ('"Hannibal": elected suffete (196), reformed the council and the finances, fled to Antiochus III (195)', '“汉尼拔”条：当选苏菲特（前196年），改革长老院与财政，出奔安条克三世（前195年）'),
  HC_('shofet 196–195', '前196—前195年任肖费特'), x=('The only suffete of the republic (308–146) known by name and year; the colleague is unknown', '共和国时期（前308—前146年）唯一知其名与年之苏菲特；同僚不详'),
  title='title.suffete', alt=('Hannibal Barca', '汉尼拔·巴卡'), role='head_of_state', sp=EX or None, ep=None)

# --- Numidia: 12 legacy rows checked, 8 added (List of kings of Numidia; erenow lists)
assert len(d.rulers(NUM)) == 12
ER_ = lambda en, zh: (f'Erenow lists: {en}', f'Erenow列表：{zh}')
for rid, nm, zh, s, e, cert, le, lzh, ie, izh, xe, xz, role, ti, sp, ep in [
        (None, 'Gaia', '盖亚', -213, -207, PR, '260–207; Gala in Greek and Roman writers, Gaia in the Dougga inscription', '前260—前207年；希腊与罗马作者作加拉，杜加铭文作盖亚', 'not listed (Massylii)', '未列（马西利）', 'Counted from his first record (213); his earlier years rest on the list', '自其最早记载（前213年）起计；更早年代仅据列表', 'monarch', KG, 'floruit', CI),
        (None, 'Oezalces', '厄扎尔克斯', -207, -206, PR, '207–206, a few months; Gaia\'s brother by the custom of agnatic seniority', '前207—前206年，数月；依兄终弟及之俗继盖亚', 'not listed', '未列', '', '', 'monarch', KG, None, None),
        (None, 'Capussa', '卡普萨', -206, -206, PR, '206, killed by Mazaetullus', '前206年，为马扎图卢斯所杀', 'not listed', '未列', '', '', 'monarch', KG, None, None),
        (None, 'Lacumazes', '拉库马泽斯', -206, -206, PR, '206, a boy under Mazaetullus', '前206年，马扎图卢斯所立之幼王', 'not listed', '未列', '', '', 'monarch', KG, None, None),
        (None, 'Mazaetullus', '马扎图卢斯', -206, -206, PR, '206–205, de facto ruler for Lacumazes', '前206—前205年，为拉库马泽斯之实际执政者', 'not listed', '未列', '', '', 'regent', RG, None, None),
        (None, 'Masinissa', '马西尼萨', -206, -205, PR, 'king of the Massylii 206–202, expelled by Syphax (205)', '前206—前202年为马西利王，为西法克斯所逐（前205年）', 'not listed for this reign', '本次在位未列', 'The gap 205–203 separates this row from his reign over Numidia', '前205—前203年之中断将此行与其统治努米底亚之行分开', 'monarch', KG, None, None),
        ('R002810', 'Masinissa', '马西尼萨', -203, -148, C, '202–148 (unified Numidia)', '前202—前148年（统一之努米底亚）', '202–148', '前202—前148年', 'Start set to 203, the recovery of his kingdom', '起年定于前203年，即收复王国之年', 'monarch', KG, None, None),
        ('R002813', 'Micipsa', '密西撒', -148, -118, C, '148–118', '前148—前118年', '148–118', '前148—前118年', '', '', 'monarch', KG, None, None),
        ('R002812', 'Gulussa', '古鲁撒', -148, -145, PR, '148–c. 145 (legacy end 140)', '前148—约前145年（旧数据止年作前140年）', '148–unknown', '前148年起，止年不详', '', '', 'monarch', KG, None, None),
        ('R002811', 'Mastanabal', '马斯塔纳巴尔', -148, -140, PR, '148–140', '前148—前140年', '148–pre-134', '前148—前134年前', '', '', 'monarch', KG, None, None),
        ('R002814', 'Hiempsal I', '西耶普萨一世', -118, -117, C, 'c. 118–117, murdered by Jugurtha\'s men', '约前118—前117年，为朱古达之人所杀', '118', '前118年', '', '', 'monarch', KG, None, None),
        ('R002815', 'Adherbal', '阿德赫巴', -118, -112, C, 'c. 118–112, killed after the fall of Cirta', '约前118—前112年，瑟尔塔陷落后被杀', '118–112', '前118—前112年', '', '', 'monarch', KG, None, None),
        ('R002816', 'Jugurtha', '朱古达', -118, -105, C, '118–105', '前118—前105年', '118–105', '前118—前105年', '', '', 'monarch', KG, None, None),
        (None, 'Massiva II', '马西瓦二世', -111, -110, DI, '111–110 (disputed): claimed the throne at Rome, probably backed by the Senate, murdered by Jugurtha\'s agents', '前111—前110年（有争议）：于罗马索求王位，或得元老院支持，为朱古达之人所杀', 'not listed', '未列', '', '', 'rival_claimant', KG, None, None),
        ('R002817', 'Gauda', '高达', -105, -88, PR, 'c. 105–88', '约前105—前88年', '105–pre-88', '前105—前88年前', 'Installed by Rome from the royal house (investiture)', '由罗马自本王室中扶立（册封）', 'monarch', KG, None, None),
        ('R002818', 'Hiempsal II', '西耶普萨二世', -88, -81, PR, '88–81 (first time)', '前88—前81年（第一次）', 'c. 80s–60s', '约前80年代—前60年代', '', '', 'monarch', KG, None, None),
        ('R002819', 'Hiarbas', '希亚尔巴斯', -81, -79, DI, '81–79, usurper of unknown lineage, a Marian ally; Pompey\'s campaign (81) ended his rule', '前81—前79年，世系不明之篡位者，马略派盟友；庞培之役（前81年）终结其统治', 'not listed', '未列', 'Pompey killed him in 81 in Plutarch\'s account; the list keeps 79', '据普鲁塔克，庞培于前81年杀之；列表作前79年', 'monarch', KG, None, None),
        ('R002820', 'Hiempsal II', '西耶普萨二世', -79, -60, PR, '79–60 (second reign)', '前79—前60年（第二次在位）', 'c. 80s–60s', '约前80年代—前60年代', 'Restored by Pompey (the Rus model, S30)', '由庞培复位（罗斯模式，S30）', 'monarch', KG, None, None),
        ('R002821', 'Juba I', '尤巴一世', -60, -46, C, '60–46', '前60—前46年', 'c. 60s–46', '约前60年代—前46年', '', '', 'monarch', KG, None, None)]:
    R(NUM, rid, nm, zh, s, e, cert, (le, lzh), ER_(ie, izh), x=(xe, xz), role=role, title=ti, sp=sp, ep=ep)

# --- Mauretania: 4 legacy rows checked
assert len(d.rulers(MAU)) == 4
for rid, nm, zh, s, e, cert, le, lzh, ie, izh, xe, xz in [
        ('R002773', 'Bocchus I', '博库斯一世', -110, -80, PR, 'c. 110–c. 80s; rival kings Magadulsa (c. 91) and Ascalis (c. 80)', '约前110—约前80年代；对立之王马加杜尔萨（约前91年）与阿斯卡利斯（约前80年）', 'Erenow: Bocchus, late 2nd – early 1st century', 'Erenow：博库斯，前2世纪末—前1世纪初', '', ''),
        ('R002774', 'Mastanesosus', '马斯塔内索苏斯', -80, -49, PR, '80–49 from Iol; rival king Leptasta (c. 77–74)', '前80—前49年居约尔；对立之王莱普塔斯塔（约前77—前74年）', 'Erenow: not listed; the coins and sling bullets REX SOS (Roller)', 'Erenow：未列；钱币与投石弹铭REX SOS（罗勒）', '', ''),
        ('R002775', 'Bogud', '博古德', -49, -38, PR, '49–38, the western part (Volubilis)', '前49—前38年，西部（瓦卢比利斯）', 'Britannica: from about 50, west of the Mulucha', '大英百科：约前50年起，据穆卢卡河以西', 'Co-king of the divided kingdom (S288 D6 a); died at Methone (31)', '分治王国之共治王（S288 D6 a）；卒于梅托尼（前31年）'),
        ('R002776', 'Bocchus II', '博库斯二世', -49, -33, C, '49–33, the eastern part (Iol), sole king from c. 38', '前49—前33年，东部（约尔），约前38年起独治', 'Britannica: east of the Mulucha from about 50, all Mauretania from c. 38; Erenow: willed his kingdom to Rome (33)', '大英百科：约前50年起据穆卢卡河以东，约前38年起据全境；Erenow：遗国于罗马（前33年）', '', '')]:
    R(MAU, rid, nm, zh, s, e, cert, (le, lzh), (ie, izh), x=(xe, xz))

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
    # the Ptolemies
    (PTO, 'government_type', 'gov.mon.absolute', '', -305, -30, 'Hellenistic kingship with pharaonic titulary; a royal court, the dioiketes and nome strategoi, and the dynastic cult', '冠以法老称号之希腊化王权；王廷、财政大臣与诺姆将军，以及王朝崇拜', C),
    (PTO, 'language', 'lang.ancient_greek', 'official', -305, -30, 'Greek (Koine), the language of the court, army and administration', '希腊语（通用希腊语），宫廷、军队与行政之语言', C),
    (PTO, 'language', 'lang.egyptian', 'predominant', -305, -30, 'Egyptian (Demotic), the language of the people, the temples and native contracts', '埃及语（世俗体），民众、神庙与本土契约之语言', C),
    (PTO, 'religion', 'rel.ancient_greek_polytheism', 'official', -305, -30, 'The Greek gods, Sarapis and the cult of Alexander and the deified Ptolemies', '希腊诸神、萨拉匹斯与亚历山大及神化之托勒密诸王崇拜', C),
    (PTO, 'religion', 'rel.ancient_egyptian_religion', 'official', -305, -30, 'The Egyptian temples, rebuilt by the crown (Edfu, Dendera, Philae), with the kings as pharaohs in the priestly decrees', '王室重建之埃及神庙（埃德富、丹德拉、菲莱），祭司敕令中以诸王为法老', C),
    (PTO, 'ethnic_group', 'eth.greek', 'ruling', -305, -30, 'The Macedonian Greek house of Ptolemy son of Lagus and a Greek settler elite', '拉古斯之子托勒密之马其顿希腊王室与希腊移民精英', C),
    # Battiad Cyrene
    (CYR, 'government_type', 'gov.mon.absolute', '', -631, -550, 'Hereditary kings of the founder\'s house', '建城者家族之世袭国王', PR),
    (CYR, 'government_type', 'gov.mon.constitutional', '', -550, -440, 'Demonax\'s constitution: three tribes and the people\'s institutions, the king left his priesthood and royal lands (contested by Arcesilaus III)', '德莫纳克斯之政制：三部落与民众机构，国王仅存祭司职与王田（阿尔克西拉乌斯三世曾与之相争）', DI),
    (CYR, 'language', 'lang.ancient_greek', 'official', -631, -440, 'Doric Greek', '多利斯希腊语', C),
    (CYR, 'religion', 'rel.ancient_greek_polytheism', 'official', -631, -440, 'Apollo Karneios, Zeus Ammon and the hero cult of the Battiad kings', '卡尔涅奥斯阿波罗、宙斯-阿蒙与巴提亚德诸王之英雄崇拜', C),
    (CYR, 'ethnic_group', 'eth.greek', 'ruling', -631, -440, 'Greeks from Thera, the Peloponnese, Crete and the islands, beside Libyans', '来自锡拉、伯罗奔尼撒、克里特与诸岛之希腊人，与利比亚人杂居', C),
    # the kingdom of Magas
    (MAG, 'government_type', 'gov.mon.absolute', '', -276, -249, 'A Hellenistic king of the Ptolemaic house', '托勒密王室之希腊化国王', C),
    (MAG, 'government_type', 'gov.rep', '', -249, -246, 'A league (koinon) of the Cyrenaean cities under Ecdelus and Demophanes', '埃克德洛斯与德莫法尼斯主持之昔兰尼诸城联盟（科伊农）', DI),
    (MAG, 'language', 'lang.ancient_greek', 'official', -276, -246, 'Greek', '希腊语', C),
    (MAG, 'religion', 'rel.ancient_greek_polytheism', 'official', -276, -246, 'The Greek gods; Magas was eponymous priest of Apollo', '希腊诸神；马加斯曾任阿波罗之名年祭司', C),
    (MAG, 'ethnic_group', 'eth.greek', 'ruling', -276, -246, 'Macedonian Greeks of the Ptolemaic court and the Cyrenaean Greeks', '托勒密宫廷之马其顿希腊人与昔兰尼希腊人', C),
    # the Masaesyli
    (MSY, 'government_type', 'gov.mon.absolute', '', -213, -200, 'A king (aguellid) with a diadem, who alone minted coins and raised armies from the tribes', '戴王冠之国王（阿圭利德），独掌铸币并自各部落征兵', PR),
    (MSY, 'language', 'lang.numidian', 'predominant', -213, -200, 'Numidian (Libyco-Berber)', '努米底亚语（利比亚-柏柏尔语）', PR),
    (MSY, 'language', 'lang.punic', 'official', -213, -200, 'Punic, the language of the coin legends', '布匿语，钱币铭文所用', PR),
    (MSY, 'religion', 'rel.traditional_berber_religion', 'official', -213, -200, 'Numidian religion with Punic cults', '努米底亚宗教，兼有布匿崇拜', DI),
    (MSY, 'ethnic_group', 'eth.berber', 'ruling', -213, -200, 'The Masaesyli of western Numidia', '努米底亚西部之马萨伊西里人', C),
    # the Theban kingdom
    (THB, 'government_type', 'gov.mon.absolute', '', -205, -186, 'Native pharaohs with Egyptian titulary and regnal dating', '以埃及称号与纪年之本土法老', C),
    (THB, 'language', 'lang.egyptian', 'official', -205, -186, 'Egyptian (Demotic), the language of the dated documents', '埃及语（世俗体），纪年文书所用', C),
    (THB, 'religion', 'rel.ancient_egyptian_religion', 'official', -205, -186, 'Amun of Thebes and Osiris (Wennefer), named in the kings\' names', '底比斯之阿蒙与奥西里斯（温内菲尔），见于王名', C),
    (THB, 'ethnic_group', 'eth.ancient_egyptian', 'ruling', -205, -186, 'Native Egyptians (a Nubian origin of the kings has been proposed)', '本土埃及人（或谓诸王出自努比亚）', PR),
    # the Garamantes
    (GAR, 'government_type', 'gov.mon.absolute', '', -19, 669, 'A king at Garama who sent embassies, led expeditions and claimed subject peoples', '居加拉马之国王，遣使、率远征并宣称统治属民', PR),
    (GAR, 'language', 'lang.berber', 'predominant', -19, 669, 'A Libyco-Berber language written in an early Tifinagh-type script', '以早期提非纳格类文字书写之利比亚-柏柏尔语', DI),
    (GAR, 'religion', 'rel.traditional_berber_religion', 'official', -19, 569, 'Garamantian religion (Ammon, funerary cults of the cemeteries)', '加拉曼特宗教（阿蒙，墓地之丧葬崇拜）', DI),
    (GAR, 'religion', 'rel.eastern_orthodoxy', 'official', 569, 669, 'Christianity accepted with the peace with Byzantium (John of Biclar)', '与拜占庭议和时接受基督教（比克拉之约翰）', DI),
    (GAR, 'ethnic_group', 'eth.garamantes', 'ruling', -19, 669, 'The Garamantes', '加拉曼特人', C),
    # Carthage
    (CAR, 'government_type', 'gov.mon.elective', '', -814, -308, 'Kings (mlk) chosen from the leading families "by valour" (Herodotus) and "according to the law" (Diodorus), limited by the council after 480', '自显要家族中“以勇”（希罗多德）、“依法”（狄奥多罗斯）选立之王（mlk），前480年后受长老院限制', DI),
    (CAR, 'government_type', 'gov.rep.oligarchic', '', -308, -146, 'Two annual suffetes, the council of elders, the court of the Hundred and Four and a popular assembly', '每年二苏菲特、长老院、百零四人法庭与公民大会', C),
    (CAR, 'language', 'lang.punic', 'official', -814, -146, 'Punic (Phoenician)', '布匿语（腓尼基语）', C),
    (CAR, 'religion', 'rel.punic_religion', 'official', -814, -146, 'Baal Hammon and Tanit, Melqart and Eshmun', '巴力·哈蒙与塔尼特，梅尔卡特与埃什蒙', C),
    (CAR, 'ethnic_group', 'eth.phoenician', 'ruling', -814, -146, 'The Punic citizens of Carthage, ruling Libyans, Numidians and overseas subjects', '迦太基之布匿公民，统治利比亚人、努米底亚人与海外属民', C),
    # Numidia
    (NUM, 'government_type', 'gov.mon.absolute', '', -213, -46, 'Kings (aguellid) of Masinissa\'s house, succession by agnatic seniority and later by sons, with tribal chiefs', '马西尼萨王室之国王（阿圭利德），先兄终弟及后父子相承，辖诸部落首领', C),
    (NUM, 'language', 'lang.numidian', 'predominant', -213, -46, 'Numidian (Libyco-Berber), written in the Libyco-Berber script (the Dougga inscription)', '努米底亚语（利比亚-柏柏尔语），以利比亚-柏柏尔文字书写（杜加铭文）', C),
    (NUM, 'language', 'lang.punic', 'official', -213, -46, 'Punic, the language of the coins and inscriptions of the court', '布匿语，宫廷钱币与铭文所用', C),
    (NUM, 'religion', 'rel.traditional_berber_religion', 'official', -213, -46, 'Numidian religion with Punic cults (Baal Hammon) and the cult of the kings', '努米底亚宗教，兼有布匿崇拜（巴力·哈蒙）与诸王崇拜', PR),
    (NUM, 'ethnic_group', 'eth.berber', 'ruling', -213, -46, 'The Massylii, ruling the Masaesyli and other Numidians', '马西利人，统治马萨伊西里人与其他努米底亚人', C),
    # Mauretania
    (MAU, 'government_type', 'gov.mon.absolute', '', -110, -33, 'Kings of the Mauri, with co-kings in 49–38', '毛里人之国王，前49—前38年二王分治', PR),
    (MAU, 'language', 'lang.berber', 'predominant', -110, -33, 'The Berber language of the Mauri', '毛里人之柏柏尔语', PR),
    (MAU, 'language', 'lang.punic', 'official', -110, -33, 'Punic on the royal coins (Bogud\'s also in Latin)', '王室钱币用布匿语（博古德之币亦用拉丁语）', PR),
    (MAU, 'religion', 'rel.traditional_berber_religion', 'official', -110, -33, 'Berber religion with Punic cults', '柏柏尔宗教，兼有布匿崇拜', DI),
    (MAU, 'ethnic_group', 'eth.berber', 'ruling', -110, -33, 'The Mauri', '毛里人', C)]
def AA(pid_, attr, val, role, s, e, nen, nzh, cert):
    if pid_ == NUM and (s, e) == (-213, -46):        # attributes split at the gap 205–203 (V10)
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
        A(pid_, attr, val, role, -213, -205, nen, nzh, cert=cert, primary=primary)
        A(pid_, attr, val, role, -203, -46, nen, nzh, cert=cert, primary=F)
    else:
        A(pid_, attr, val, role, s, e, nen, nzh, cert=cert)
for pid_, attr, val, role, s, e, nen, nzh, cert in ATT:
    AA(pid_, attr, val, role, s, e, nen, nzh, cert)
CAP = [(PTO, 'place.alexandria', 'seat', -305, -30, 'Alexandria, the royal city from Ptolemy I', '亚历山大，自托勒密一世起为王城', C),
       (PTO, 'place.memphis', 'secondary', -305, -30, 'Memphis, where the kings were crowned as pharaohs', '孟菲斯，诸王于此加冕为法老', C),
       (CYR, 'place.cyrene', 'seat', -631, -440, 'Cyrene', '昔兰尼', C),
       (MAG, 'place.cyrene', 'seat', -276, -246, 'Cyrene', '昔兰尼', C),
       (MSY, 'place.siga', 'seat', -213, -200, 'Siga, with Syphax\'s palace', '锡加，有西法克斯之宫殿', PR),
       (MSY, 'place.cirta', 'secondary', -205, -203, 'Cirta, taken from the Massylii', '瑟尔塔，夺自马西利人', PR),
       (THB, 'place.thebes', 'seat', -205, -186, 'Thebes, the rebels\' capital (lost c. 199 and 191)', '底比斯，起义者之都城（约前199年与前191年失守）', PR),
       (GAR, 'place.garama', 'seat', -19, 669, 'Garama (Germa)', '加拉马（杰尔马）', C),
       (CAR, 'place.carthage', 'seat', -814, -146, 'Carthage', '迦太基', C),
       (NUM, 'place.cirta', 'seat', -213, -46, 'Cirta, the royal city of the Massylii and of Numidia (Zama Regia under Juba I as well)', '瑟尔塔，马西利与努米底亚之王城（尤巴一世时亦居扎马王城）', PR),
       (MAU, 'place.volubilis', 'seat', -110, -80, 'The seat of Bocchus I is not recorded; Volubilis, the western royal town', '博库斯一世之驻地无记载；瓦卢比利斯为西部王城', DI),
       (MAU, 'place.iol', 'seat', -80, -33, 'Iol, from Mastanesosus; Bocchus II\'s capital', '约尔，自马斯塔内索苏斯起；博库斯二世之都', PR),
       (MAU, 'place.volubilis', 'secondary', -49, -38, 'Volubilis, Bogud\'s seat in the west', '瓦卢比利斯，博古德于西部之驻地', PR)]
for pid_, pl, role, s, e, nen, nzh, cert in CAP:
    AA(pid_, 'capital', pl, role, s, e, nen, nzh, cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (PTO, 'historiographic', 'Ptolemaic Egypt', '托勒密埃及', -305, -30, 'The usual historiographic name', '通常之史学名称'),
        (PTO, 'historiographic', 'Lagid kingdom', '拉古斯王国', -305, -30, 'After Ptolemy I\'s father Lagus', '因托勒密一世之父拉古斯而名'),
        (CYR, 'historiographic', 'Battiad Cyrene', '巴提亚德王朝治下之昔兰尼', -631, -440, 'After the ruling house', '因统治家族而名'),
        (MAG, 'historiographic', 'Kingdom of Cyrenaica', '昔兰尼加王国', -276, -246, 'Magas\' kingdom of Cyrene and the Pentapolis', '马加斯之昔兰尼与五城王国'),
        (MSY, 'alternative', 'Massaesylia', '马萨伊西利亚', -213, -200, 'Latin and Greek forms Masaesyli, Masaisylioi', '拉丁与希腊形式作马萨伊西里、马赛西利奥伊'),
        (THB, 'historiographic', 'Kingdom of Haronnophris and Chaonnophris', '哈龙诺弗里斯与查翁诺弗里斯之王国', -205, -186, 'After the Greek forms of the kings\' names (Pestman)', '依诸王名之希腊形式（佩斯特曼）'),
        (GAR, 'alternative', 'Garamantian kingdom', '加拉曼特王国', -19, 669, 'Also "the kingdom of Garama"', '亦称“加拉马王国”'),
        (CAR, 'official', 'Qart-ḥadašt', '卡特-哈达什特', -814, -146, 'The Punic name, "new city"', '布匿语名，意为“新城”'),
        (CAR, 'historiographic', 'Carthaginian Empire', '迦太基帝国', -550, -201, 'Carthage with its overseas dominions', '连同其海外领地之迦太基'),
        (NUM, 'historiographic', 'Kingdom of the Massylii', '马西利王国', -213, -205, 'The eastern Numidian kingdom before the union', '统一前之努米底亚东部王国'),
        (MAU, 'historiographic', 'Kingdom of the Mauri', '毛里人王国', -110, -33, 'After its people; Maurusia in Greek writers', '因其民而名；希腊作者作毛鲁西亚')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def butz(y):      # Egypt by Butzer through Snape: 2.9 million in 1250 BC, 4.9 in 150 BC, linear (the S286 basis); y BCE positive
    return 2.9 + (1250 - y) * 2.0 / 1100 if y > 150 else 4.9
NP = ('no population figure exists for the kingdom (search extracts of the population literature, S288)', '该王国无人口数据（人口文献之检索摘录，S288）')
cg = lambda en, zh: (f'Cliopatria "{en}"', f'Cliopatria“{zh}”')
def eg(y, extra, en, zh):
    e = round(butz(y), 2)
    return (round(e + extra, 1), -y, 'derived', BUTZ, DI, f'Egypt {e:g} (linear between Butzer\'s 2.9 million in 1250 BC and 4.9 in 150 BC, through Snape){en}',
            f'埃及{e:g}（据斯内普，于布策尔前1250年之290万与前150年之490万间线性插值）{zh}')
MEAS = {}
PT_ = lambda y, a: (a, -y, 'gis', CLIO, PR, *cg(f'Ptolemaic Kingdom" {y} BCE', f'Ptolemaic Kingdom”前{y}年'))
MEAS[PTO] = [(*PT_(285, 849.2), *eg(285, 1.0, ' plus Cyrenaica, Cyprus and Coele-Syria about 1.0', '加昔兰尼加、塞浦路斯与柯里叙利亚约1.0')),
             (*PT_(230, 798.7), *eg(230, 1.0, ' plus Cyrenaica, Cyprus and Coele-Syria about 1.0', '加昔兰尼加、塞浦路斯与柯里叙利亚约1.0')),
             (505.8, -195, 'gis', CLIO, PR, 'Cliopatria "Ptolemaic Kingdom" −197 to −189, without the Thebaid (Cliopatria "Ankhwennefer" 176.1)', 'Cliopatria“Ptolemaic Kingdom”前197—前189年，不含底比斯地区（Cliopatria“Ankhwennefer”176.1）',
              round(butz(195) * 0.65 + 0.45, 1), -195, 'derived', BUTZ, DI, f'65% of Egypt\'s {butz(195):.2f} (Upper Egypt held by the rebels), plus Cyrenaica and Cyprus about 0.45',
              f'埃及{butz(195):.2f}之65%（上埃及为起义者所据），加昔兰尼加与塞浦路斯约0.45'),
             (*PT_(175, 570.2), *eg(175, 0.45, ' plus Cyrenaica and Cyprus about 0.45', '加昔兰尼加与塞浦路斯约0.45')),
             (*PT_(130, 679.6), *eg(130, 0.45, ' plus Cyrenaica and Cyprus about 0.45 (Diodorus\' 7 million is discounted)', '加昔兰尼加与塞浦路斯约0.45（狄奥多罗斯之700万不取）')),
             (*PT_(100, 565.9), *eg(100, 0.2, ' plus Cyprus about 0.2; Cyrenaica given to Apion', '加塞浦路斯约0.2；昔兰尼加归阿皮翁')),
             (*PT_(65, 565.9), *eg(65, 0.2, ' plus Cyprus about 0.2 (lost in 58)', '加塞浦路斯约0.2（前58年失去）')),
             (*PT_(40, 565.9), *eg(40, 0.2, ' plus Cyprus about 0.2 (returned in 47)', '加塞浦路斯约0.2（前47年归还）'))]
CA_ = lambda y, a: (a, -y, 'gis', CLIO, PR, *cg(f'Carthage" {y} BCE', f'Carthage”前{y}年'))
EST = lambda p, y, en='', zh='': (p, -y, 'estimate', POPS, DI, NP[0] + en, NP[1] + zh)
MEAS[CAR] = [(3, -700, 'estimate', SRCC, DI, 'the city and its hinterland; Cliopatria starts at −650 with 3.7', '城市及其腹地；Cliopatria自前650年起作3.7', *EST(0.03, 700)),
             (*CA_(600, 12.3), *EST(0.1, 600)), (*CA_(490, 124.9), *EST(0.5, 490)), (*CA_(440, 198.4), *EST(0.8, 440)),
             (*CA_(390, 203.9), *EST(1.0, 390)), (*CA_(320, 199.0), *EST(1.0, 320)), (*CA_(290, 208.7), *EST(1.2, 290)),
             (*CA_(250, 210.9), *EST(1.2, 250)), (*CA_(225, 346.3), *EST(2.0, 225, '; with Barcid Iberia', '；含巴卡家族之伊比利亚')),
             (*CA_(215, 403.7), *EST(2.5, 215, '; with Iberia', '；含伊比利亚')), (*CA_(180, 46.3), *EST(0.7, 180, '; the city (90,000–800,000 in modern estimates) and its African territory', '；城市（今人估计9万至80万）及其非洲领土')),
             (*CA_(147, 46.3), *EST(0.7, 147, '; the city and its African territory', '；城市及其非洲领土'))]
MEAS[NUM] = [(80, -210, 'estimate', SRCN, DI, 'eastern Numidia between Carthage\'s territory and the Ampsaga; no Cliopatria layer', '迦太基领土与安普萨加河之间之努米底亚东部；Cliopatria无图层', *EST(0.4, 210)),
             (306.7, -175, 'gis', CLIO, PR, *cg('Kingdom of Numidia" −197 to −145', 'Kingdom of Numidia”前197—前145年'), *EST(1.5, 175)),
             (306.8, -130, 'gis', CLIO, PR, *cg('Kingdom of Numidia" −144 to −111', 'Kingdom of Numidia”前144—前111年'), *EST(1.5, 130)),
             (307.2, -110, 'gis', CLIO, PR, *cg('Kingdom of Numidia" −110 to −92', 'Kingdom of Numidia”前110—前92年'), *EST(1.5, 110)),
             (126.0, -90, 'gis', CLIO, PR, *cg('Kingdom of Numidia" −91 to −50, after the loss of the west', 'Kingdom of Numidia”前91—前50年，失去西部之后'), *EST(0.8, 90)),
             (126.0, -60, 'gis', CLIO, PR, *cg('Kingdom of Numidia" −91 to −50', 'Kingdom of Numidia”前91—前50年'), *EST(0.8, 60))]
MEAS[MAU] = [(69.5, -100, 'gis', CLIO, PR, 'Cliopatria "Mauretania" −110 to −92; the layer adds western Numidia only from −91', 'Cliopatria“Mauretania”前110—前92年；该图层自前91年起始加入努米底亚西部', *EST(0.5, 100)),
             (214.9, -60, 'gis', CLIO, PR, *cg('Mauretania" −91 to −43', 'Mauretania”前91—前43年'), *EST(0.8, 60)),
             (214.9, -40, 'gis', CLIO, PR, *cg('Mauretania" −41 to −28', 'Mauretania”前41—前28年'), *EST(0.8, 40))]
MEAS[CYR] = [(10, -600, 'estimate', SRCY, DI, 'Cyrene and its plateau; no Cliopatria layer before −331', '昔兰尼及其高原；Cliopatria前331年前无图层', *EST(0.05, 600)),
             (15, -540, 'estimate', SRCY, DI, 'Cyrene with Barca and the coast', '昔兰尼连同巴尔卡与沿海', *EST(0.08, 540)),
             (20, -480, 'estimate', SRCY, DI, 'Cyrene, Barca and Euesperides', '昔兰尼、巴尔卡与欧埃斯佩里德斯', *EST(0.1, 480))]
MEAS[MAG] = [(106.2, -260, 'gis', CLIO, PR, *cg('Cyrenaica" −272 to −248', 'Cyrenaica”前272—前248年'), *EST(0.3, 260)),
             (106.2, -248, 'gis', CLIO, PR, *cg('Cyrenaica" −272 to −248', 'Cyrenaica”前272—前248年'), *EST(0.3, 248))]
MEAS[MSY] = [(180, -206, 'estimate', SRCN, DI, 'from the Mulucha to the Ampsaga (two-thirds of Algeria, Strabo); no Cliopatria layer', '自穆卢卡河至安普萨加河（斯特拉波：阿尔及利亚之三分之二）；Cliopatria无图层', *EST(0.8, 206))]
MEAS[THB] = [(176.1, -195, 'gis', CLIO, PR, *cg('Ankhwennefer" −197 to −189', 'Ankhwennefer”前197—前189年'),
              round(butz(195) * 0.35, 1), -195, 'derived', BUTZ, DI, f'35% of Egypt\'s {butz(195):.2f} (Upper Egypt, the S287 share)', f'埃及{butz(195):.2f}之35%（上埃及，S287之比例）')]
MEAS[GAR] = [(100, -5, 'estimate', SRCG, DI, 'the Wadi al-Ajal and the oases of the Fezzan; no Cliopatria layer', '阿贾勒河谷与费赞诸绿洲；Cliopatria无图层', *EST(0.08, 5, '; up to 50,000 in the Wadi al-Ajal (Mattingly)', '；阿贾勒河谷至多5万人（马丁利）')),
             (180, 150, 'estimate', SRCG, DI, 'the kingdom at its height, about 180,000 km² (enwiki)', '王国鼎盛时约18万平方公里（英文维基）', *EST(0.1, -150, '; up to 50,000 in the Wadi al-Ajal (Mattingly)', '；阿贾勒河谷至多5万人（马丁利）')),
             (120, 400, 'estimate', SRCG, DI, 'a shrinking kingdom', '缩小中之王国', *EST(0.08, -400)),
             (80, 620, 'estimate', SRCG, DI, 'the remaining oases around Garama', '加拉马周边之残余绿洲', *EST(0.05, -620))]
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
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision=kw.pop('sp', CI), end_precision=kw.pop('ep', CI),
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
# existing events linked
for eid, pid_, role, mk, src in [('E04654', PTO, 'party', ST_, SRCP), ('E02916', PTO, 'party', '', SRCP), ('E04739', PTO, 'party', '', SRCP),
                                 ('E02882', CYR, 'affected', PH_, SRCY), ('E04695', CAR, 'party', PH_, SRCC), ('E04705', CAR, 'affected', '', SRCC),
                                 ('E04660', CAR, 'party', '', SRCC), ('E04729', CAR, 'party', PH_, SRCC), ('E04730', CAR, 'party', PH_, SRCC),
                                 ('E04730', MSY, 'party', '', SRCN), ('E04730', NUM, 'party', '', SRCN), ('E04731', CAR, 'affected', PH_, SRCC),
                                 ('E04731', NUM, 'party', '', SRCN), ('E04739', NUM, 'party', '', SRCN), ('E04739', MAU, 'party', '', SRCM)]:
    d.link_event(eid, pid_, role, mk, source=src)
# the Ptolemies and the Theban kingdom
ev('Third Syrian War', '第三次叙利亚战争', 'evt.war', -246, -241, [(PTO, 'party', PH_), (SEL, 'party', '')],
   'Ptolemy III invaded the Seleucid empire to avenge his sister Berenice and reached Babylon; the peace left him Seleucia in Pieria and coastal towns.',
   '托勒密三世为其姊妹贝勒尼基复仇而入侵塞琉古帝国，远至巴比伦；和约使其得皮埃里亚之塞琉西亚及沿海诸城。', SRCP)
ev('Battle of Raphia (217 BC)', '拉菲亚之战（前217年）', 'evt.battle', -217, -217, [(PTO, 'party', ''), (SEL, 'party', '')],
   'Ptolemy IV defeated Antiochus III and kept Coele-Syria; Egyptian troops trained as a phalanx for the first time took a decisive part.',
   '托勒密四世击败安条克三世，保住柯里叙利亚；首次以方阵训练之埃及部队起决定作用。', SRCP, sp='exact', ep='exact', certainty=C)
ev('Great Theban Revolt', '底比斯大起义', 'evt.revolt', -205, -186, [(PTO, 'affected', PH_), (THB, 'party', ST_)],
   'Upper Egypt rose under Horwennefer, proclaimed pharaoh at Thebes, and his successor Ankhwennefer; the Thebaid was lost to the crown for nearly twenty years.',
   '上埃及在于底比斯称法老之霍尔温内菲尔及其继承者安赫温内菲尔率领下起事；底比斯地区脱离王室近二十年。', SRCT)
ev('Fifth Syrian War', '第五次叙利亚战争', 'evt.war', -202, -195, [(PTO, 'affected', ''), (SEL, 'party', '')],
   'Antiochus III defeated the Ptolemaic army at Panium (200) and took Coele-Syria and Judaea; the peace was sealed by Ptolemy V\'s marriage to Cleopatra I.',
   '安条克三世于帕尼翁击败托勒密军（前200年），取柯里叙利亚与犹地亚；以托勒密五世娶克利奥帕特拉一世结和。', SRCP)
ev('Defeat of Ankhwennefer', '安赫温内菲尔之败', 'evt.battle', -186, -186, [(THB, 'affected', EN_), (PTO, 'party', PH_)],
   'Ptolemy V\'s general Comanus defeated Ankhwennefer and his Nubian allies and captured him (27 August 186); a priestly synod at Alexandria decreed his fate.',
   '托勒密五世之将科马诺斯击败安赫温内菲尔及其努比亚盟军并俘之（前186年8月27日）；亚历山大祭司会议议定其处置。', SRCT, sp='exact', ep='exact', certainty=C)
ev('Sixth Syrian War', '第六次叙利亚战争', 'evt.war', -170, -168, [(PTO, 'affected', ''), (SEL, 'party', ''), (RRP, 'party', '')],
   'Antiochus IV invaded Egypt and was crowned at Memphis; at Eleusis near Alexandria the Roman envoy Popillius Laenas forced him to withdraw (168).',
   '安条克四世入侵埃及并于孟菲斯加冕；罗马使节波皮利乌斯·莱纳斯于亚历山大附近之埃琉西斯迫其撤军（前168年）。', SRCP, certainty=C)
ev('Roman partition of the Ptolemaic kingdom', '罗马对托勒密王国之分割', 'evt.partition', -163, -163, [(PTO, 'affected', ''), (RRP, 'party', '')],
   'After Ptolemy VIII expelled his brother, Roman envoys restored Ptolemy VI to Egypt and Cyprus and gave Ptolemy VIII Cyrene.',
   '托勒密八世逐其兄后，罗马使节使托勒密六世复据埃及与塞浦路斯，而以昔兰尼予托勒密八世。', SRCP, certainty=C)
ev('Ptolemaic civil war of 132–127 BC', '前132—前127年托勒密内战', 'evt.civil_war', -132, -127, [(PTO, 'party', '')],
   'Cleopatra II held Alexandria against Ptolemy VIII and Cleopatra III, who held most of the country with native support; the war ended with her flight to Syria.',
   '克利奥帕特拉二世据亚历山大对抗托勒密八世与克利奥帕特拉三世，后者得本土支持而据国内大部；以其逃往叙利亚告终。', SRCP)
ev('Restoration of Ptolemy XII', '托勒密十二世复位', 'evt.restoration', -55, -55, [(PTO, 'party', ''), (RRP, 'party', '')],
   'Aulus Gabinius, governor of Syria, brought Ptolemy XII back to Alexandria with a Roman army; Berenice IV was put to death.',
   '叙利亚总督奥卢斯·加比尼乌斯率罗马军送托勒密十二世返回亚历山大；贝勒尼基四世被处死。', SRCP, certainty=C)
ev('Alexandrian War', '亚历山大战争', 'evt.war', -48, -47, [(PTO, 'party', ''), (RRP, 'party', '')],
   'Caesar, besieged in Alexandria by Ptolemy XIII\'s army and Arsinoe IV, won the battle of the Nile and made Cleopatra VII queen with Ptolemy XIV.',
   '凯撒于亚历山大被托勒密十三世之军与阿尔西诺伊四世围困，赢得尼罗河之战，立克利奥帕特拉七世与托勒密十四世为王。', SRCP, certainty=C)
ev('Roman conquest of Egypt', '罗马征服埃及', 'evt.annexation', -30, -30, [(RRP, 'party', ''), (PTO, 'affected', EN_)],
   'Octavian entered Alexandria (1 August 30); Antony and Cleopatra killed themselves and Egypt became a Roman province under a prefect.',
   '屋大维进入亚历山大（前30年8月1日）；安东尼与克利奥帕特拉自杀，埃及成为长官治下之罗马行省。', SRCP, sp='exact', ep='exact', certainty=C)
# Cyrene and Magas
ev('Battle of Irasa', '伊拉萨之战', 'evt.battle', -570, -570, [(CYR, 'party', ''), (D26, 'party', '')],
   'The Cyreneans destroyed the army Apries sent at the Libyans\' request; the defeat cost Apries his throne in Egypt.',
   '昔兰尼人歼灭阿普里伊应利比亚人之请所遣之军；此败使阿普里伊失去埃及王位。', SRCY)
ev('Reform of Demonax', '德莫纳克斯改革', 'evt.constitution', -550, -550, [(CYR, 'party', PH_)],
   'Called in by Battus III on Delphi\'s advice, Demonax of Mantinea divided the citizens into three tribes and left the king his priesthood and lands.',
   '巴图斯三世依德尔斐神谕请来曼提尼亚之德莫纳克斯，后者将公民分为三部落，国王仅保留祭司职与土地。', SRCY, certainty=DI)
ev('Persian sack of Barca', '波斯攻破巴尔卡', 'evt.siege', -515, -515, [(ACH, 'party', ''), (CYR, 'party', '')],
   'At Pheretima\'s appeal the satrap Aryandes besieged and took Barca, where her son Arcesilaus III had been killed, and deported its people to Bactria.',
   '应菲雷提玛之请，总督阿里安德斯围攻巴尔卡并克之——其子阿尔克西拉乌斯三世遇害于此——并将其民迁往巴克特里亚。', SRCY, certainty=DI)
ev('Fall of the Battiad monarchy', '巴提亚德王政之覆灭', 'evt.revolution', -440, -440, [(CYR, 'affected', EN_)],
   'The Cyreneans rose against Arcesilaus IV, who was killed with his son at Euesperides, and set up a republic; the tomb of Battus was destroyed.',
   '昔兰尼人起而反抗阿尔克西拉乌斯四世，后者与其子被杀于欧埃斯佩里德斯，人民建立共和国；巴图斯之墓被毁。', SRCY, certainty=DI)
ev('Proclamation of Magas as king', '马加斯称王', 'evt.independence', -276, -276, [(MAG, 'party', ST_), (PTO, 'affected', '')],
   'Magas, governor of Cyrene, took the royal title against his half-brother Ptolemy II; the date is disputed between 283 and 274.',
   '昔兰尼总督马加斯对其同母弟托勒密二世自立为王；年代介于前283与前274年之间，有争议。', SRCY, certainty=DI)
ev('First Syrian War', '第一次叙利亚战争', 'evt.war', -274, -271, [(PTO, 'party', ''), (SEL, 'party', ''), (MAG, 'party', '')],
   'Magas marched on Egypt from the west in alliance with Antiochus I until a revolt of the Marmaridae recalled him; Ptolemy II held Coele-Syria.',
   '马加斯与安条克一世结盟自西进攻埃及，因马尔马里代人叛乱而回师；托勒密二世保住柯里叙利亚。', SRCY)
ev('Koinon of the Cyrenaeans', '昔兰尼人之科伊农', 'evt.revolution', -249, -249, [(MAG, 'party', PH_)],
   'After the murder of Demetrius the Fair a league of the cities, led by the Arcadian reformers Ecdelus and Demophanes, governed Cyrenaica.',
   '美男子德米特里遇害后，由阿卡迪亚改革者埃克德洛斯与德莫法尼斯领导之城市联盟治理昔兰尼加。', SRCY, certainty=DI)
ev('Marriage of Berenice II and Ptolemy III', '贝勒尼基二世与托勒密三世之婚姻', 'evt.annexation', -246, -246, [(PTO, 'party', ''), (MAG, 'affected', EN_)],
   'Berenice, Magas\' heiress, married Ptolemy III on his accession and brought Cyrenaica back into the Ptolemaic kingdom.',
   '马加斯之女继承人贝勒尼基于托勒密三世即位时与之成婚，使昔兰尼加复归托勒密王国。', SRCY)
# Carthage
ev('Settlement of Ebusus', '殖民伊布苏斯', 'evt.annexation', -654, -654, [(CAR, 'party', PH_)],
   'Carthage founded a colony on Ibiza 160 years after its own foundation (Diodorus), its first settlement abroad.', '迦太基于建城后160年在伊比萨岛建立殖民地（狄奥多罗斯），为其首个海外定居点。', SRCC, certainty=DI)
ev('Battle of Alalia', '阿拉利亚之战', 'evt.battle', -540, -540, [(CAR, 'party', '')],
   'A Carthaginian and Etruscan fleet fought the Phocaeans off Corsica, who then abandoned Alalia; Carthage and the Etruscans divided the Tyrrhenian Sea.',
   '迦太基与伊特鲁里亚联合舰队于科西嘉外海与福西亚人交战，后者随即弃阿拉利亚；迦太基与伊特鲁里亚人划分第勒尼安海。', SRCC, certainty=DI)
ev('First treaty between Rome and Carthage', '罗马与迦太基之第一份条约', 'evt.treaty', -509, -509, [(CAR, 'party', ''), (RRP, 'party', '')],
   'The treaty Polybius dates to the first year of the Republic bound Rome and its allies not to sail beyond the Fair Promontory and recognised Carthage\'s Sardinia and Libya.',
   '波利比乌斯定于共和国元年之条约约束罗马及其盟友不越美丽岬航行，并承认迦太基之撒丁与利比亚。', SRCC, certainty=DI)
ev('Carthaginian invasion of Sicily (409 BC)', '迦太基入侵西西里（前409年）', 'evt.invasion', -409, -409, [(CAR, 'party', PH_), (SYR, 'affected', '')],
   'Answering Segesta, Hannibal Mago landed in Sicily and destroyed Selinus and Himera, opening seventy years of wars with Syracuse.',
   '应塞杰斯塔之请，汉尼拔·马戈登陆西西里，毁塞利努斯与希梅拉，开启与叙拉古七十年之战争。', SRCC, certainty=C)
ev('Battle of the Crimissus', '克里米苏斯河之战', 'evt.battle', -339, -339, [(CAR, 'party', ''), (SYR, 'party', '')],
   'Timoleon of Syracuse destroyed a Carthaginian army with its Sacred Band; the peace limited Carthage to western Sicily.',
   '叙拉古之提摩勒昂歼灭迦太基军及其圣队；和约将迦太基限于西西里西部。', SRCC)
ev('Coup of Bomilcar', '博米尔卡政变', 'evt.coup', -308, -308, [(CAR, 'party', PH_)],
   'During Agathocles\' invasion the general Bomilcar tried to make himself tyrant in Carthage; he was defeated and crucified, and the kingship ended.',
   '阿加托克利斯入侵期间，将军博米尔卡企图在迦太基自立为僭主；兵败被钉十字架，王政终结。', SRCC)
ev('Mercenary War', '雇佣兵战争', 'evt.revolt', -241, -238, [(CAR, 'party', PH_)],
   'The unpaid army of the First Punic War and the Libyan towns rose against Carthage; Hamilcar Barca crushed them, while Rome seized Sardinia.',
   '第一次布匿战争中未获饷之军队与利比亚城镇起而反抗迦太基；哈米尔卡·巴卡平定之，罗马则趁机夺取撒丁。', SRCC, certainty=C)
ev('Barcid conquest of Iberia', '巴卡家族征服伊比利亚', 'evt.invasion', -237, -219, [(CAR, 'party', '')],
   'Hamilcar Barca, Hasdrubal the Fair and Hannibal conquered southern and eastern Iberia, founded Carthago Nova and agreed the Ebro boundary with Rome (226).',
   '哈米尔卡·巴卡、美男子哈斯德鲁巴与汉尼拔征服伊比利亚南部与东部，建新迦太基，并与罗马议定以埃布罗河为界（前226年）。', SRCC, certainty=C)
ev('Battle of Zama', '扎马之战', 'evt.battle', -202, -202, [(CAR, 'affected', ''), (RRP, 'party', ''), (NUM, 'party', '')],
   'Scipio, with Masinissa\'s cavalry, defeated Hannibal; Vermina\'s Masaesylian army arrived too late and was routed.',
   '西庇阿得马西尼萨骑兵之助击败汉尼拔；维尔米纳之马萨伊西里军迟到而被击溃。', SRCC, certainty=C)
ev('Peace between Rome and Carthage (201 BC)', '罗马与迦太基之和约（前201年）', 'evt.treaty', -201, -201, [(CAR, 'party', PH_), (RRP, 'party', '')],
   'Carthage gave up its overseas lands, its fleet and elephants, paid 10,000 talents over fifty years and undertook to make no war without Rome\'s consent.',
   '迦太基放弃海外领地、舰队与战象，五十年内付一万塔兰特，并承诺未经罗马同意不得作战。', SRCC, certainty=C)
ev('Destruction of Carthage', '迦太基之毁灭', 'evt.siege', -146, -146, [(CAR, 'affected', EN_), (RRP, 'party', '')],
   'Scipio Aemilianus stormed the city after a three-year siege; it was razed, its people killed or enslaved, and its land became the province of Africa.',
   '小西庇阿经三年围城后攻破该城；城被夷平，居民或死或为奴，其地成为阿非利加行省。', SRCC, certainty=C)
# Numidia, the Masaesyli and Mauretania
ev('Syphax\'s war with Carthage', '西法克斯与迦太基之战', 'evt.war', -213, -212, [(MSY, 'party', ST_), (CAR, 'party', ''), (NUM, 'party', ST_), (RRP, 'party', '')],
   'Syphax, advised by the Scipios\' officers, turned against Carthage; Gaia\'s son Masinissa defeated him for Carthage.',
   '西法克斯在西庇阿兄弟所遣军官襄助下转而对抗迦太基；盖亚之子马西尼萨为迦太基击败之。', SRCN)
ev('Syphax\'s conquest of the Massylian kingdom', '西法克斯征服马西利王国', 'evt.invasion', -205, -205, [(MSY, 'party', ''), (NUM, 'affected', EN_)],
   'Syphax, now allied with Carthage, drove Masinissa from his father\'s kingdom and took Cirta; Masinissa hid in the mountains with a few horsemen.',
   '已与迦太基结盟之西法克斯将马西尼萨逐出其父国并取瑟尔塔；马西尼萨率少数骑兵匿于山中。', SRCN)
ev('Battle of the Great Plains', '大平原之战', 'evt.battle', -203, -203, [(RRP, 'party', ''), (CAR, 'party', ''), (MSY, 'affected', ''), (NUM, 'party', ST_)],
   'Scipio and Masinissa defeated Hasdrubal Gisco and Syphax; Syphax was captured near Cirta and Masinissa recovered his kingdom.',
   '西庇阿与马西尼萨击败哈斯德鲁巴·吉斯科与西法克斯；西法克斯于瑟尔塔附近被俘，马西尼萨收复其国。', SRCN, certainty=C)
ev('Peace of Rome with Vermina', '罗马与维尔米纳之和约', 'evt.treaty', -200, -200, [(MSY, 'party', EN_), (RRP, 'party', '')],
   'The Senate granted peace to Syphax\'s son Vermina and recognised him as king (Livy 31.11, 31.19).', '元老院与西法克斯之子维尔米纳议和并承认其为王（李维31.11、31.19）。', SRCN)
ev('Jugurthine War', '朱古达战争', 'evt.war', -112, -105, [(NUM, 'party', PH_), (RRP, 'party', ''), (MAU, 'party', ST_)],
   'After Jugurtha sacked Cirta and killed Adherbal, Rome made war on him; his father-in-law Bocchus of Mauretania joined him and then handed him to Sulla.',
   '朱古达洗劫瑟尔塔并杀阿德赫巴后，罗马对其开战；其岳父毛里塔尼亚之博库斯先与之结盟，后将其交予苏拉。', SRCN, certainty=C)
ev('Pompey\'s African campaign', '庞培之非洲战役', 'evt.invasion', -81, -81, [(RRP, 'party', ''), (NUM, 'party', PH_)],
   'Pompey defeated the Marian Domitius and Hiarbas in forty days and restored Hiempsal II.', '庞培于四十日内击败马略派之多米提乌斯与希亚尔巴斯，使西耶普萨二世复位。', SRCN, certainty=C)
ev('Battle of Thapsus', '塔普苏斯之战', 'evt.battle', -46, -46, [(RRP, 'party', ''), (NUM, 'affected', EN_), (MAU, 'party', '')],
   'Caesar defeated the Pompeians and Juba I (6 April 46); Juba killed himself, and Bocchus II and Sittius divided western Numidia.',
   '凯撒击败庞培派与尤巴一世（前46年4月6日）；尤巴自杀，博库斯二世与西提乌斯瓜分努米底亚西部。', SRCN, sp='exact', ep='exact', certainty=C)
ev('Division of Mauretania between Bocchus II and Bogud', '博库斯二世与博古德分治毛里塔尼亚', 'evt.partition', -49, -49, [(MAU, 'party', PH_)],
   'On Mastanesosus\' death the kingdom was held by Bocchus II east of the Mulucha and Bogud west of it; the Roman Senate recognised both as kings.',
   '马斯塔内索苏斯卒后，王国由博库斯二世据穆卢卡河以东、博古德据其以西；罗马元老院承认二人为王。', SRCM, certainty=DI)
ev('Bocchus II\'s seizure of western Mauretania', '博库斯二世夺取毛里塔尼亚西部', 'evt.unification', -38, -38, [(MAU, 'party', '')],
   'While Bogud fought for Antony in Spain, Bocchus took his kingdom; Octavian confirmed him as sole king.', '博古德在西班牙为安东尼作战时，博库斯夺其国；屋大维确认其为唯一之王。', SRCM)
ev('Bequest of Mauretania to Rome', '毛里塔尼亚遗赠罗马', 'evt.annexation', -33, -33, [(MAU, 'affected', EN_), (RRP, 'party', '')],
   'Bocchus II died without heir and left his kingdom to Octavian, who governed it directly until he installed Juba II (25).', '博库斯二世无嗣而卒，遗国于屋大维，后者直接治理至立朱巴二世（前25年）。', SRCM, certainty=C)
# the Garamantes
ev('Balbus\' campaign against the Garamantes', '巴尔布斯征讨加拉曼特人', 'evt.invasion', -19, -19, [(ROM, 'party', ''), (GAR, 'affected', ST_)],
   'Lucius Cornelius Balbus, proconsul of Africa, took Garama and fifteen settlements and celebrated a triumph over the Garamantes (Pliny).',
   '阿非利加总督卢基乌斯·科尔内利乌斯·巴尔布斯攻取加拉马及十五处聚落，并以战胜加拉曼特人举行凯旋式（普林尼）。', SRCG)
ev('Garamantian embassy to Rome', '加拉曼特人遣使罗马', 'evt.treaty', 24, 24, [(ROM, 'party', ''), (GAR, 'party', '')],
   'After the defeat of Tacfarinas, whom they had supported, the king of the Garamantes sent envoys to Rome to make amends (Tacitus, Annals 4.26).',
   '其所支持之塔克法里纳斯败亡后，加拉曼特国王遣使赴罗马谢罪（塔西佗《编年史》4.26）。', SRCG)
ev('Valerius Festus\' campaign against the Garamantes', '瓦莱里乌斯·费斯图斯征讨加拉曼特人', 'evt.invasion', 69, 70, [(ROM, 'party', ''), (GAR, 'affected', PH_)],
   'After the Garamantes joined Oea\'s war on Lepcis, the legate Valerius Festus drove them off and found a short route to their land.',
   '加拉曼特人加入奥伊亚对莱普提斯之战后，副将瓦莱里乌斯·费斯图斯将其击退，并觅得通往其地之捷径。', SRCG)
ev('Septimius Severus\' campaign against the Garamantes', '塞普蒂米乌斯·塞维鲁征讨加拉曼特人', 'evt.invasion', 202, 203, [(ROM, 'party', ''), (GAR, 'affected', PH_)],
   'Severus\' army campaigned against the Garamantes and took Garama, securing the Tripolitanian frontier with new forts.',
   '塞维鲁之军征讨加拉曼特人并攻取加拉马，以新建堡垒巩固的黎波里塔尼亚边疆。', SRCG, certainty=DI)
ev('Conversion of the Garamantes', '加拉曼特人改宗', 'evt.conversion', 569, 569, [(GAR, 'party', PH_), (BYZ, 'party', '')],
   'The Garamantes sought peace with Byzantium and accepted Christianity (John of Biclar).', '加拉曼特人向拜占庭求和并接受基督教（比克拉之约翰）。', SRCG, certainty=DI)
ev('Uqba ibn Nafi\'s conquest of the Fezzan', '乌克巴·伊本·纳菲征服费赞', 'evt.invasion', 666, 669, [(UMA, 'party', ''), (GAR, 'affected', EN_)],
   'Uqba ibn Nafi marched into the Fezzan, captured the king of Jarma and imposed tribute in slaves (Ibn Abd al-Hakam).', '乌克巴·伊本·纳菲进军费赞，俘杰尔马之王，并征收奴隶为贡（伊本·阿卜杜勒·哈卡姆）。', SRCG, certainty=DI)

# ------------------------------------------------------------------ 8. records (exclusions.csv)
X_NEW = []
def X(**kw):
    X_NEW.append(d.add_exclusion(region_id='reg.north_africa', start_precision=CI, end_precision=CI, **kw))
X(name_en='Cyrene and the cities of Cyrenaica after the monarchy (c. 440–322 BCE)', name_zh='王政之后之昔兰尼与昔兰尼加诸城（约前440—前322年）',
  start=-440, end=-322, outcome='filter', related_polity_id=CYR, source=SRCY,
  reason_en='Tested (S284 C022): after the Battiads Cyrene was a republic torn by civil strife (Ariston\'s rising, the Messenian exiles, 404), Barca '
  'became the leading city, and the Pentapolis was not yet a league; no magistrate list survives and no city held the others as dependants for about '
  '25 years: Greek poleis pass only by F3 (I6, v1.33), as Mamertine Messana (X1010). Thibron\'s seizure (324–322) and Ophellas\' Ptolemaic '
  'governorship (322–308) are in the notes of P00108 and the kingdom of Magas (S288)',
  reason_zh='检验（S284 C022）：巴提亚德之后昔兰尼为内争不断之共和国（阿里斯通起事、美塞尼亚流亡者，前404年），巴尔卡成为首要城市，五城尚未成联盟；'
  '无官员名录传世，亦无一城以他城为附从约25年：希腊城邦仅可依F3入选（I6，v1.33），同马墨尔提尼之墨西拿（X1010）。提布戎之占据（前324—前322年）与奥费拉斯'
  '之托勒密总督任期（前322—前308年）见于P00108与马加斯王国之注（S288）')
X(name_en='Cyrenaica under Ptolemy VIII (163–145 BCE)', name_zh='托勒密八世治下之昔兰尼加（前163—前145年）', start=-163, end=-145, outcome='i1', related_polity_id=PTO,
  source=SRCP,
  reason_en='Tested (S284 C024): the Roman settlement of 163 gave Ptolemy VIII Cyrene as his share of the realm while he went on claiming Cyprus; '
  'he returned to Egypt as king in 145. A share held by a prince of the house for 18 years, without a succession of its own, does not pass the '
  'branch reading (S284 R3 a: about 25 years); his years are a rival_claimant row of P00108 (S288)',
  reason_zh='检验（S284 C024）：前163年罗马之安排以昔兰尼予托勒密八世为其份地，其仍索求塞浦路斯；前145年返埃及为王。王室成员据份地18年而无自身继承，'
  '不合支系读法（S284 R3 a：约25年）；其在位年代作P00108之对立王位声索者行（S288）')
X(name_en='Kingdom of Ptolemy Apion in Cyrenaica (c. 105–96 BCE)', name_zh='托勒密·阿皮翁之昔兰尼加王国（约前105—前96年）', start=-105, end=-96, outcome='i4',
  related_polity_id=PTO, source=SRCY,
  reason_en='Tested (S284 C024): Ptolemy VIII\'s illegitimate son was apparently given Cyrene as a separate kingdom c. 105–101 and left it to Rome '
  'in 96; nothing is recorded of his reign, some scholars doubt that he reigned, and he had no successor: one ruler with no record of government '
  '(I4; under 25 years, S284 R3 a). Cyrene then had tyrants (Nicocrates) until Lucullus\' settlement (87) and a governor from 74 (S288)',
  reason_zh='检验（S284 C024）：托勒密八世之私生子似于约前105—前101年得昔兰尼为独立王国，前96年遗赠罗马；其统治无任何记载，部分学者疑其未曾在位，亦无继承者：'
  '一主而无治理之记载（I4；不足25年，S284 R3 a）。其后昔兰尼有僭主（尼科克拉特斯），至卢库卢斯之安排（前87年），前74年起置总督（S288）')
X(name_en='Barcid domain in Iberia (237–206 BCE)', name_zh='伊比利亚之巴卡家族领地（前237—前206年）', start=-237, end=-206, outcome='i1', related_polity_id=CAR,
  source=SRCC,
  reason_en='Tested (S284 C020, from G11): Hamilcar Barca, Hasdrubal the Fair and Hannibal conquered southern Iberia, founded Carthago Nova and made '
  'the Ebro treaty (226), but as generals of Carthage, which appointed their successors, sent reinforcements and answered for their acts to Rome '
  '(I1); recorded as an administration of Carthage (S288, W10)',
  reason_zh='检验（S284 C020，自G11移交）：哈米尔卡·巴卡、美男子哈斯德鲁巴与汉尼拔征服伊比利亚南部，建新迦太基并订埃布罗条约（前226年），然系以迦太基将军之身份，'
  '迦太基任命其继任者、遣送援军并就其所为对罗马负责（I1）；记为迦太基之管辖领地（S288，W10）')
X(name_en='Western Numidian kingdom of Masteabar, Massinissa II and Arabio (88–40 BCE)', name_zh='马斯特阿巴尔、马西尼萨二世与阿拉比奥之努米底亚西部王国（前88—前40年）',
  start=-88, end=-40, outcome='defer', related_polity_id=NUM, source=SRCN,
  reason_en='Found in S288 (not in the screening): Gauda\'s kingdom is said to have been divided between Hiempsal II and Masteabar (88); Pompey '
  '"established" Massinissa II (81), who fought beside Juba I (46); Sittius took his land and Arabio recovered it (44–40). Under S284 R3 a a branch '
  'with its own succession for about 25 years would be a polity, but Masteabar\'s reign rests on one inscription naming him as Massinissa II\'s '
  'father, the extent of the western kingdom is unknown and the Bellum Africum treats Massinissa II as Juba\'s ally: deferred to the Stage 3 close '
  'for a source (Roller, Coltelloni-Trannoy)',
  reason_zh='S288发现（筛选未列）：据称高达之国于前88年分予西耶普萨二世与马斯特阿巴尔；庞培“立”马西尼萨二世（前81年），其与尤巴一世并肩作战（前46年）；'
  '西提乌斯夺其地，阿拉比奥复得之（前44—前40年）。依S284 R3 a，有自身继承约25年之支系即为政权，然马斯特阿巴尔之在位仅凭一铭文称其为马西尼萨二世之父，'
  '西部王国之疆域不明，《阿非利加战记》视马西尼萨二世为尤巴之盟友：暂缓至第三阶段收尾时觅史料（罗勒、科尔泰洛尼-特拉诺伊）')
X(name_en='Kingdom of the Mauri under Baga (fl. 206 BCE)', name_zh='巴加治下之毛里人王国（前206年可考）', start=-206, end=-206, outcome='i4', related_polity_id=MAU,
  source=SRCM,
  reason_en='Tested (S288 D5 a): Baga, king of the Mauri, gave Masinissa an escort of 4,000 men in 206 (Livy 29.30); no other king is recorded for more '
  'than 90 years, until Bocchus I (c. 110), whose descent from Baga is a conjecture. One ruler in one record, with the line not attested across the '
  'silence (the S227 reading for the Danes, v1.53): i4; Mauretania (P00118) starts with Bocchus I',
  reason_zh='检验（S288 D5 a）：毛里人王巴加于前206年为马西尼萨提供四千人护卫（李维29.30）；其后九十余年无一王见于记载，直至博库斯一世（约前110年），'
  '其出自巴加之说系推测。一主一记载，且记载空白期间王系未见延续（S227关于丹人之读法，v1.53）：i4；毛里塔尼亚（P00118）自博库斯一世起计')

# ------------------------------------------------------------------ 9. relations; administrations (W10)
for f_, t_, typ, s_, e_, cert, nen, nzh in [
        (CYR, ACH, 'vassal_of', -525, -440, PR, 'Arcesilaus III submitted to Cambyses and the Battiads paid tribute, keeping their own succession and army', '阿尔克西拉乌斯三世臣服冈比西斯，巴提亚德王室纳贡而保有自身继承与军队'),
        (MAG, PTO, 'split_from', -276, '', DI, 'Magas, governor of Cyrene, made himself king', '昔兰尼总督马加斯自立为王'),
        (MAG, PTO, 'merged_into', -246, '', C, 'Berenice II\'s marriage to Ptolemy III brought Cyrenaica back', '贝勒尼基二世嫁托勒密三世，昔兰尼加复归'),
        (MSY, NUM, 'merged_into', -200, '', DI, 'Western Numidia passed to Masinissa after Vermina\'s peace (date unknown)', '维尔米纳议和后努米底亚西部归马西尼萨（年代不详）'),
        (THB, PTO, 'split_from', -205, '', PR, 'Upper Egypt seceded under Horwennefer', '上埃及在霍尔温内菲尔率领下分离'),
        (THB, PTO, 'merged_into', -186, '', C, 'The Ptolemaic army reconquered the Thebaid', '托勒密军重新征服底比斯地区'),
        (CAR, RRP, 'merged_into', -146, '', C, 'Rome destroyed the city and made its land the province of Africa', '罗马毁城并以其地为阿非利加行省'),
        (NUM, RRP, 'merged_into', -46, '', C, 'Eastern Numidia became the province of Africa Nova', '努米底亚东部成为新阿非利加行省'),
        (MAU, RRP, 'merged_into', -33, '', C, 'Bocchus II left his kingdom to Octavian', '博库斯二世遗国于屋大维'),
        (PTO, RRP, 'merged_into', -30, '', C, 'Octavian conquered Egypt, which became a Roman province', '屋大维征服埃及，埃及成为罗马行省'),
        (GAR, UMA, 'merged_into', 669, '', DI, 'Uqba ibn Nafi conquered the Fezzan', '乌克巴·伊本·纳菲征服费赞')]:
    d.add_relation(f_, t_, typ, start=s_, end=e_, certainty=cert, source=SRC[f_], note_en=nen, note_zh=nzh)
ADM = []
for nm, nz, typ, s_, e_, ids, nat, cc, cert, nen, nzh, src in [
        ('Carthaginian Sardinia (c. 540–238 BCE)', '迦太基之撒丁（约前540—前238年）', 'colony', -540, -238, CAR, '', 'ITA', PR,
         'The Punic cities and the coast of Sardinia under Carthaginian governors and garrisons from Malchus\' and the Magonids\' wars until Rome seized the island during the Mercenary War.',
         '自马尔库斯与马戈王朝之战起，撒丁之布匿城市与沿海由迦太基总督与驻军管辖，至罗马于雇佣兵战争期间夺取该岛。', SRCC),
        ('Carthaginian Sicily (c. 480–241 BCE)', '迦太基之西西里（约前480—前241年）', 'colony', -480, -241, CAR, '', 'ITA', PR,
         'The epikrateia of western Sicily (Motya, then Lilybaeum, Panormus, Solus) under Carthaginian generals and tribute, until the peace of 241 ceded it to Rome.',
         '西西里西部之辖地（莫提亚，后为利利巴厄姆、帕诺尔穆斯、索卢斯）受迦太基将军管辖并纳贡，至前241年和约割予罗马。', SRCC),
        ('Carthaginian Iberia (237–206 BCE)', '迦太基之伊比利亚（前237—前206年）', 'colony', -237, -206, CAR, '', 'ESP;PRT', C,
         'Southern and eastern Iberia conquered by the Barcid generals from Gades and Carthago Nova (the Barcid domain, recorded i1, S288) until the defeat at Ilipa and the loss of Gades.',
         '巴卡家族将军自加的斯与新迦太基征服之伊比利亚南部与东部（巴卡家族领地，记为i1，S288），至伊利帕之败与失去加的斯。', SRCC),
        ('Roman province of Africa (146 BCE – 439)', '罗马阿非利加行省（前146—439年）', 'colony', -146, 439, ';'.join((RRP, ROM, 'P00191')), CAR, 'TUN;LBY', C,
         'Carthage\'s African territory as the province of Africa under a proconsul at Utica, then at the refounded Carthage; Africa Proconsularis from 27 BCE; to the Vandal conquest of Carthage.',
         '迦太基之非洲领土为阿非利加行省，总督先驻乌提卡，后驻重建之迦太基；前27年起为阿非利加总督行省；至汪达尔人攻取迦太基。', SRCC),
        ('Africa Nova (46–27 BCE)', '新阿非利加行省（前46—前27年）', 'colony', -46, -27, RRP, NUM, 'DZA;TUN', C,
         'Eastern Numidia as a Roman province after Thapsus (governed by Sallust), with Juba II\'s client kingdom over it in 30–25 (X1167); merged into Africa Proconsularis.',
         '塔普苏斯之战后努米底亚东部为罗马行省（撒路斯提乌斯曾任总督），前30—前25年其上有朱巴二世之附庸王国（X1167）；并入阿非利加总督行省。', SRCN),
        ('Roman Cyrenaica (96 BCE – 642)', '罗马昔兰尼加（前96—642年）', 'colony', -96, 642, ';'.join((RRP, ROM, BYZ)), PTO, 'LBY', PR,
         'Apion\'s bequest, left to its cities until a governor came in 74; joined with Crete as one province; Libya Superior under the later empire and Byzantium, until the Arab conquest.',
         '阿皮翁之遗赠，至前74年总督到任前由诸城自治；与克里特合为一省；后期帝国与拜占庭时为上利比亚，至阿拉伯征服。', SRCY),
        ('Roman Egypt (30 BCE – 641)', '罗马埃及（前30—641年）', 'colony', -30, 641, ';'.join((RRP, ROM, BYZ)), PTO, 'EGY', C,
         'Egypt as a province under a prefect of equestrian rank appointed by the emperor, later the diocese of Egypt, until the Arab conquest of Alexandria.',
         '埃及为由皇帝任命之骑士阶层长官治理之行省，后为埃及管区，至阿拉伯人攻取亚历山大。', SRCP),
        ('Roman Mauretania (33 BCE – 429)', '罗马毛里塔尼亚（前33—429年）', 'colony', -33, 429, ';'.join((RRP, ROM, 'P00191')), MAU, 'MAR;DZA', C,
         'Bocchus II\'s bequest, governed directly to 25 BCE, then the client kingdom of Juba II and Ptolemy (X1167), annexed under Claudius as Mauretania Tingitana and Caesariensis (42), until the Vandal crossing.',
         '博库斯二世之遗赠，至前25年直接治理，其后为朱巴二世与托勒密之附庸王国（X1167），克劳狄时并为廷吉塔纳与凯撒利恩西斯二省（42年），至汪达尔人渡海。', SRCM)]:
    kw = dict(name_zh=nz, end=e_, start_precision=CI if s_ in (-540, -480) else '', certainty=cert, present_day_codes=cc, note_en=nen, note_zh=nzh)
    if nat:
        kw['native_polity_id'] = nat
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=src, **kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24); flags (§7c): none attested
for pid_, name, rel_, q, nen, nzh in [
        (PTO, 'Ptolemaic Kingdom', 'same', 'Q2320005', 'Snapshots −331 to −28 (505.8–944.0 thousand km² as king; the −331 to −324 snapshots are Alexander\'s empire); the data has 305–30 BCE (date_check)',
         '快照前331—前28年（称王后50.58万—94.40万平方公里；前331—前324年快照系亚历山大帝国）；本数据为前305—前30年（date_check）'),
        (CAR, 'Carthage', 'same', 'Q2429397', 'Snapshots −650 to −145 (3.7 to 454.1 thousand km²); the data has c. 814–146 BCE (date_check: the layer starts at −650)',
         '快照前650—前145年（0.37万—45.41万平方公里）；本数据为约前814—前146年（date_check：图层始于前650年）'),
        (NUM, 'Kingdom of Numidia', 'same', 'Q102679', 'Snapshots −197 to −47 (306.7 to 125.9 thousand km²); the data starts c. 213 BCE with the Massylian span (date_check)',
         '快照前197—前47年（30.67万至12.59万平方公里）；本数据自约前213年之马西利区间起（date_check）'),
        (MAU, 'Mauretania', 'same', 'Q309272', 'Snapshots −212 to 42 (51.3 to 215.3 thousand km²), including Baga\'s time and the client kingdom; the data has c. 110–33 BCE (date_check)',
         '快照前212—42年（5.13万至21.53万平方公里），含巴加时期与附庸王国；本数据为约前110—前33年（date_check）'),
        (MAG, 'Cyrenaica', 'part', 'Q165198', 'The layer\'s −272 to −248 snapshots (106.2 thousand km²) are Magas\' kingdom; its −331 to −292 and −110 to −92 snapshots are the Ptolemaic province and Apion\'s Cyrene',
         '该图层前272—前248年之快照（10.62万平方公里）即马加斯王国；其前331—前292年与前110—前92年之快照为托勒密行省与阿皮翁之昔兰尼'),
        (THB, 'Ankhwennefer', 'same', 'Q489289', 'Snapshots −197 to −171 (176.1 and 110.3 thousand km²); the data has 205–186 BCE (date_check: the layer runs past the defeat)',
         '快照前197—前171年（17.61万与11.03万平方公里）；本数据为前205—前186年（date_check：图层延至战败之后）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with anchors no. 9 (Achaemenid Empire), 14 (Old Kingdom of Egypt), 19 (Athens) and 20 (Roman Principate).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
HT = g('B', 'Hellenistic engineering, irrigation and minting of the period.', '当时之希腊化工程、灌溉与铸币。')
NT = g('C', 'North African farming, ironworking and horse breeding of the period.', '当时北非之农耕、冶铁与养马。')
RT = {
  PTO: [CC(g('A', 'Royal monopolies, the grain trade and Alexandria\'s harbour; the richest Hellenistic kingdom.', '王室专卖、谷物贸易与亚历山大港；最富之希腊化王国。'),
           g('A', 'The largest Hellenistic navy; Coele-Syria, Cyprus and the Aegean held.', '希腊化世界最大之海军；据柯里叙利亚、塞浦路斯与爱琴海。'),
           g('S', 'The Museum and Library of Alexandria, Euclid, the Septuagint.', '亚历山大之缪斯宫与图书馆，欧几里得，七十士译本。'),
           g('A', 'The Pharos lighthouse and Ctesibius\' machines.', '法罗斯灯塔与克特西比乌斯之机械。'),
           g('A', 'A papyrus bureaucracy under the dioiketes Apollonius.', '财政大臣阿波罗尼奥斯治下之纸草官僚体系。'), g('B', 'Fayum reclamation and settled cleruchs.', '法尤姆垦殖与安置军事移民。')),
        CC(g('A', 'Peak revenues; the Canopus decree regulated the calendar.', '财政收入之峰；卡诺普斯敕令厘定历法。'),
           g('A', 'Ptolemy III reached Babylon; Raphia won (217).', '托勒密三世远至巴比伦；赢得拉菲亚之战（前217年）。'),
           g('A', 'Eratosthenes, Callimachus and Apollonius at the Library.', '图书馆之埃拉托色尼、卡利马科斯与阿波罗尼奥斯。'),
           g('A', 'Eratosthenes measured the earth.', '埃拉托色尼测量地球。'), g('A', 'Royal administration at its fullest.', '王室行政最为完备。'),
           g('B', 'Prosperity until wartime taxation.', '战时加税前之繁荣。')),
        CC(g('C', 'Taxes in the Thebaid lost; inflation.', '失去底比斯地区税收；通货膨胀。'), g('C', 'Lost Coele-Syria at Panium; years against the rebels.', '帕尼翁之战失柯里叙利亚；多年征讨起义者。'),
           g('B', 'The Rosetta decree in three scripts.', '以三种文字书写之罗塞塔敕令。'), HT, g('C', 'A child king under regents; Upper Egypt lost.', '幼王受摄政；失去上埃及。'),
           g('C', 'Revolt, famine and requisitions.', '起义、饥荒与征发。')),
        CC(g('B', 'Recovery of Egypt\'s revenues.', '埃及财政收入恢复。'), g('C', 'Invaded by Antiochus IV; saved by Rome.', '遭安条克四世入侵；为罗马所救。'),
           g('B', 'Temple building at Edfu and Kom Ombo.', '埃德富与考姆翁布之神庙营建。'), HT, g('B', 'Two co-kings under Roman arbitration.', '罗马仲裁下之二共治王。'),
           g('C', 'Dynastic strife.', '王室纷争。')),
        CC(g('B', 'Egypt\'s grain economy intact.', '埃及谷物经济完好。'), g('C', 'Civil war 132–127.', '前132—前127年内战。'),
           g('B', 'Temples continued; scholars expelled from Alexandria.', '神庙营建延续；学者被逐出亚历山大。'), HT,
           g('C', 'Natives raised to high office; the amnesty decree of 118.', '本土人士擢居高位；前118年大赦敕令。'), g('C', 'Civil war and reprisals.', '内战与报复。')),
        CC(g('B', 'Trade with India by the monsoon route began.', '经季风航线与印度之贸易开启。'), g('C', 'Brothers at war; Thebes destroyed (88).', '兄弟交兵；底比斯被毁（前88年）。'),
           g('B', 'Temple decoration at Dendera and Philae.', '丹德拉与菲莱之神庙装饰。'), HT, g('C', 'Rival kings; Cyrenaica given away.', '对立之王；昔兰尼加被让出。'),
           g('C', 'Unrest in Alexandria and the Thebaid.', '亚历山大与底比斯地区之动荡。')),
        CC(g('B', 'Heavy debts to Roman lenders.', '对罗马债主之巨额债务。'), g('D', 'Lost Cyprus; the king restored by a Roman army.', '失去塞浦路斯；国王由罗马军复位。'),
           g('B', 'The temple of Edfu completed.', '埃德富神庙落成。'), HT, g('C', 'A king dependent on Roman patrons.', '依赖罗马庇护者之国王。'),
           g('C', 'Riots and the king\'s flight (58).', '骚乱与国王出奔（前58年）。')),
        CC(g('B', 'The wealth that funded Antony\'s war.', '供安东尼作战之财富。'), g('C', 'Alexandrian War; defeat at Actium.', '亚历山大战争；亚克兴之败。'),
           g('A', 'Sosigenes\' calendar for Caesar; Dendera\'s temple.', '索西琴尼为凯撒订历；丹德拉神庙。'), HT,
           g('B', 'Cleopatra ruled in person and regained eastern lands.', '克利奥帕特拉亲政并收回东方领土。'), g('C', 'Low Niles and famine (43–41).', '尼罗河低水与饥荒（前43—前41年）。'))],
  CAR: [CC(L('a trading post on the Tyrian network.', '推罗网络中之商站。'), L('no recorded wars.', '无战事记载。'), L('the tophet and early tombs.', '托非特与早期墓葬。'),
           g('C', 'Phoenician shipbuilding and metalworking.', '腓尼基之造船与冶金。'), L('a colony\'s magistrates.', '殖民地之官员。'), L('ordinary for the period.', '同期一般水平。')),
        CC(g('B', 'Trade with Iberia, Sardinia and Etruria.', '与伊比利亚、撒丁与伊特鲁里亚之贸易。'), g('C', 'Wars in Sicily and Sardinia under Malchus.', '马尔库斯时于西西里与撒丁之战。'),
           L('Punic crafts and the tophet.', '布匿工艺与托非特。'), g('C', 'Phoenician shipbuilding.', '腓尼基造船。'), L('kings chosen from leading families.', '自显要家族中选立之王。'), OR),
        CC(g('A', 'Monopoly of western sea trade by treaty (509).', '依条约（前509年）垄断西方海上贸易。'), g('A', 'Won at Alalia; Sardinia conquered.', '阿拉利亚之胜；征服撒丁。'),
           g('C', 'Punic temples and the tophet.', '布匿神庙与托非特。'), g('B', 'A war fleet of triremes.', '三列桨战舰队。'), g('B', 'Magonid generals and the council.', '马戈王朝将军与长老院。'), OR),
        CC(g('A', 'African estates and the Atlantic trade.', '非洲庄园与大西洋贸易。'), g('C', 'Defeat at Himera; peace in Sicily.', '希梅拉之败；西西里之和平。'),
           g('B', 'Hanno\'s periplus and Himilco\'s voyage.', '汉诺之航行记与希米尔科之航行。'), g('B', 'Ocean shipping beyond Gibraltar.', '直布罗陀以外之远洋航运。'),
           g('A', 'The council of elders and the Hundred and Four.', '长老院与百零四人院。'), OR),
        CC(g('A', 'Sicilian and African revenues; silver coinage begun.', '西西里与非洲之收入；始铸银币。'), g('B', 'Wars with Dionysius I; Selinus and Akragas taken.', '与狄奥尼修斯一世之战；取塞利努斯与阿克拉加斯。'),
           g('B', 'Punic art and Greek influences.', '布匿艺术与希腊影响。'), g('B', 'Siege engines and fleets.', '攻城器械与舰队。'), g('B', 'Magonid rule checked by the council.', '受长老院节制之马戈王朝统治。'),
           g('C', 'Plague and the Libyan revolt of 396.', '瘟疫与前396年利比亚人起事。')),
        CC(g('A', 'Agricultural estates (Mago\'s treatise).', '农业庄园（马戈之农书）。'), g('C', 'Defeated at the Crimissus; Agathocles in Africa.', '克里米苏斯河之败；阿加托克利斯入侵非洲。'),
           g('B', 'Mago\'s agricultural treatise.', '马戈之农书。'), g('B', 'The circular naval harbour.', '圆形军港。'), g('B', 'Aristotle praised its constitution.', '亚里士多德称誉其政制。'), OR),
        CC(g('A', 'The leading western Mediterranean trading power.', '西地中海首要之贸易强国。'), g('B', 'Held Sicily against Pyrrhus.', '抵挡皮洛士而保住西西里。'),
           g('B', 'Punic city culture at its height.', '布匿城市文化之鼎盛。'), g('B', 'Naval and harbour engineering.', '海军与港口工程。'),
           g('A', 'Suffetes, council and assembly balanced.', '苏菲特、长老院与公民大会之平衡。'), g('B', 'A prosperous city.', '繁荣之城市。')),
        CC(g('B', 'Trade disrupted by war.', '贸易为战争所阻。'), g('B', 'Long naval war; lost at the Aegates.', '长期海战；败于埃加迪。'), g('B', 'Continued Punic culture.', '布匿文化延续。'),
           g('A', 'Mass-produced warships.', '批量建造之战舰。'), g('B', 'Generals answerable to the council.', '对长老院负责之将军。'), g('C', 'War taxes on Libyan subjects.', '加于利比亚属民之战争税。')),
        CC(g('A', 'Iberian silver mines.', '伊比利亚银矿。'), g('A', 'Won the Mercenary War; conquered Iberia.', '赢得雇佣兵战争；征服伊比利亚。'), g('B', 'Carthago Nova founded.', '建新迦太基。'),
           g('B', 'Mining and minting in Iberia.', '伊比利亚之采矿与铸币。'), g('B', 'Barcid generals with council consent.', '经长老院同意之巴卡家族将军。'), g('C', 'The Mercenary War\'s atrocities.', '雇佣兵战争之暴行。')),
        CC(g('B', 'War financed by Iberian silver.', '以伊比利亚白银支撑战争。'), g('S', 'Hannibal\'s Alps crossing and Cannae.', '汉尼拔翻越阿尔卑斯与坎尼会战。'),
           g('B', 'Hannibal\'s Greek historians.', '汉尼拔之希腊史家。'), g('B', 'Elephants and combined arms.', '战象与诸兵种协同。'), g('B', 'The council directed a war on three fronts.', '长老院指挥三线战争。'),
           g('C', 'Africa invaded by Scipio.', '非洲遭西庇阿入侵。')),
        CC(g('A', 'Paid the indemnity early from trade and farming.', '以贸易与农业提前偿清赔款。'), g('D', 'No war without Rome\'s consent; land lost to Masinissa.', '未经罗马同意不得作战；土地失于马西尼萨。'),
           g('B', 'The rebuilt harbours.', '重建之港口。'), g('B', 'The circular naval harbour rebuilt.', '重建圆形军港。'), g('B', 'Hannibal\'s reforms as suffete.', '汉尼拔任苏菲特时之改革。'), OR),
        CC(g('D', 'A city under siege.', '被围之城市。'), g('C', 'Resisted three years, then destroyed.', '抵抗三年后被毁。'), g('C', 'Libraries given away to Numidian kings.', '图书分赠努米底亚诸王。'),
           g('B', 'Improvised fleet and walls.', '临时建造之舰队与城墙。'), g('C', 'Government in the besieged city.', '被围城中之政府。'), g('D', 'Famine; the population killed or enslaved.', '饥荒；居民被杀或为奴。'))],
  NUM: [CC(L('a pastoral and farming kingdom.', '游牧与农耕王国。'), g('B', 'Masinissa\'s victories for Carthage.', '马西尼萨为迦太基之胜利。'), L('royal tombs.', '王陵。'), NT,
           g('C', 'Succession by agnatic seniority; civil war in 206.', '兄终弟及；前206年内战。'), L('ordinary for the period.', '同期一般水平。')),
        CC(g('A', 'Grain exports and settled agriculture.', '谷物出口与定居农业。'), g('A', 'Victor of Zama; seized Carthaginian lands.', '扎马之战之胜者；夺取迦太基土地。'),
           g('B', 'The Medracen and Punic culture at Cirta.', '梅德拉森与瑟尔塔之布匿文化。'), NT, g('A', 'A centralised kingdom with towns and coinage.', '有城镇与钱币之集权王国。'),
           g('B', 'Nomads settled as farmers.', '游牧民定居务农。')),
        CC(g('A', 'Grain and trade with Italy.', '谷物与对意大利贸易。'), g('B', 'Auxiliaries for Rome in Spain.', '于西班牙为罗马提供辅助军。'), g('B', 'The Dougga mausoleum and inscriptions.', '杜加陵墓与铭文。'), NT,
           g('B', 'A shared kingship, then Micipsa alone.', '共享王权，后由密西撒独治。'), g('B', 'Greek learning at Cirta.', '瑟尔塔之希腊学术。')),
        CC(g('B', 'Italian traders at Cirta.', '瑟尔塔之意大利商人。'), g('A', 'Jugurtha resisted Rome for seven years.', '朱古达抵抗罗马七年。'), L('few monuments.', '纪念物甚少。'), NT,
           g('C', 'Princes murdered; the kingdom divided.', '王子被杀；王国被分。'), g('C', 'Cirta\'s Italians massacred.', '瑟尔塔之意大利人遭屠杀。')),
        CC(g('B', 'Grain and horses.', '谷物与马匹。'), g('C', 'The west lost to Mauretania.', '西部失于毛里塔尼亚。'), L('few monuments.', '纪念物甚少。'), NT,
           g('C', 'Kings under Roman settlement.', '罗马安排下之国王。'), L('ordinary for the period.', '同期一般水平。')),
        CC(g('B', 'Grain and the royal estates.', '谷物与王室庄园。'), g('B', 'Juba I defeated Curio (49).', '尤巴一世击败库里奥（前49年）。'), g('B', 'Hiempsal II\'s Punic books (Sallust).', '西耶普萨二世之布匿书籍（撒路斯提乌斯）。'), NT,
           g('B', 'A restored monarchy at Cirta and Zama.', '瑟尔塔与扎马之复辟王政。'), OR)],
  MAU: [CC(L('a farming and herding kingdom.', '农牧王国。'), g('B', 'Took western Numidia by diplomacy.', '以外交取得努米底亚西部。'), L('few monuments.', '纪念物甚少。'), NT,
           L('a king among tribal chiefs.', '部落首领之上之国王。'), L('ordinary for the period.', '同期一般水平。')),
        CC(g('C', 'Punic trading ports.', '布匿贸易港口。'), g('C', 'Rival kings and Sertorius\' war.', '对立之王与塞多留之战。'), L('coins and sling bullets.', '钱币与投石弹。'), NT,
           L('a king at Iol.', '居约尔之国王。'), L('ordinary for the period.', '同期一般水平。')),
        CC(g('C', 'Royal coinages east and west.', '东西两部之王室钱币。'), g('B', 'Bogud at Munda; Bocchus in Numidia.', '博古德战于蒙达；博库斯入努米底亚。'), g('C', 'Bogud\'s Atlantic expedition.', '博古德之大西洋远征。'), NT,
           g('C', 'Two co-kings, then one.', '二王共治，后归一王。'), L('ordinary for the period.', '同期一般水平。'))],
  CYR: [CC(g('B', 'Silphium, grain and horses.', '罗盘草、谷物与马匹。'), g('B', 'Defeated Apries at Irasa.', '于伊拉萨击败阿普里伊。'), L('the early temple of Apollo.', '早期阿波罗神庙。'),
           g('C', 'Greek farming and building.', '希腊之农耕与营建。'), L('hereditary kings.', '世袭国王。'), OR),
        CC(g('B', 'Silphium exports.', '罗盘草出口。'), L('no recorded wars.', '无战事记载。'), g('B', 'Archaic temples and sculpture.', '古风时期神庙与雕塑。'), g('C', 'Greek building.', '希腊营建。'),
           g('B', 'Demonax\'s reform, a model constitution.', '德莫纳克斯改革，模范政制。'), g('C', 'Civil strife among the settlers.', '移民间之内争。')),
        CC(g('B', 'Silphium on the coins; trade with Egypt and Greece.', '钱币上之罗盘草；与埃及及希腊之贸易。'), g('C', 'Persian sack of Barca; Libyan wars.', '波斯攻破巴尔卡；利比亚人之战。'),
           g('A', 'The temple of Zeus; Pindar\'s odes.', '宙斯神庙；品达之颂歌。'), g('C', 'Greek building.', '希腊营建。'), g('C', 'Kings against their citizens.', '国王与公民相争。'), OR)],
  MAG: [CC(g('B', 'Grain and silphium.', '谷物与罗盘草。'), g('C', 'Invasion of Egypt abandoned.', '放弃入侵埃及。'), g('B', 'The Cyrenaic school of philosophy.', '昔兰尼哲学学派。'), HT,
           g('B', 'A Hellenistic court with its own treaties.', '自行缔约之希腊化宫廷。'), g('B', 'A peaceful reign (Agatharchides).', '和平之统治（阿伽塔尔基德斯）。')),
        CC(L('grain and silphium.', '谷物与罗盘草。'), L('no recorded wars.', '无战事记载。'), L('few records.', '记载甚少。'), HT, g('C', 'A league of cities under two reformers.', '二改革者主持之城市联盟。'), OR)],
  MSY: [CC(g('B', 'Coins minted at Siga; Iberian trade.', '锡加铸币；与伊比利亚之贸易。'), g('B', 'Conquered the Massylii; Roman-trained infantry.', '征服马西利人；罗马训练之步兵。'),
           g('C', 'Siga\'s royal tomb.', '锡加之王陵。'), NT, g('B', 'A diademed king with his own treaties.', '戴冠国王，自行缔约。'), L('ordinary for the period.', '同期一般水平。'))],
  THB: [CC(L('the Thebaid without the crown\'s taxes.', '不纳王室赋税之底比斯地区。'), g('C', 'Held Thebes for years; defeated (186).', '据底比斯多年；战败（前186年）。'),
           g('C', 'Egyptian written in Greek letters at Abydos.', '阿拜多斯以希腊字母书写之埃及语。'), g('C', 'Nile valley farming of the period.', '当时尼罗河谷之农耕。'),
           g('C', 'Native pharaohs with their own dating.', '以自身纪年之本土法老。'), g('D', 'War, famine and abandoned land.', '战乱、饥荒与荒地。'))],
  GAR: [CC(g('B', 'Oasis farming and trans-Saharan trade.', '绿洲农耕与跨撒哈拉贸易。'), g('C', 'Raids; Garama taken by Balbus.', '袭掠；加拉马为巴尔布斯所取。'), L('cemeteries and tombs.', '墓地与陵墓。'),
           g('B', 'Foggara irrigation.', '地下引水渠灌溉。'), L('a king at Garama.', '居加拉马之国王。'), L('ordinary for the period.', '同期一般水平。')),
        CC(g('B', 'Trade in slaves, ivory and Roman goods.', '奴隶、象牙与罗马货物之贸易。'), g('B', 'Expedition to Agisymba.', '远征阿吉辛巴。'), g('B', 'Pyramid tombs and a stone-built Garama.', '金字塔式墓与石砌之加拉马。'),
           g('B', 'Foggara irrigation at its height.', '地下引水渠灌溉之鼎盛。'), g('C', 'A king over oasis towns.', '统辖绿洲城镇之国王。'), OR),
        CC(L('a shrinking oasis economy.', '萎缩之绿洲经济。'), L('few recorded wars.', '战事记载甚少。'), L('few records.', '记载甚少。'), g('C', 'Foggaras failing.', '地下引水渠衰竭。'),
           L('a fragmenting kingdom.', '分裂中之王国。'), L('ordinary for the period.', '同期一般水平。')),
        CC(L('the remaining oases.', '残余绿洲。'), g('D', 'Conquered by Uqba ibn Nafi.', '为乌克巴·伊本·纳菲所征服。'), L('a Christian kingdom.', '基督教王国。'), g('C', 'Foggaras in decline.', '衰落之地下引水渠。'),
           L('a king at Jarma.', '居杰尔马之国王。'), L('ordinary for the period.', '同期一般水平。'))]}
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_NEW, '| administrations', ADM)
