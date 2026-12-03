"""S191 — S3-G06-B7: Arabia before Islam (Saba, Ma'in, Qataban, Hadramawt, Awsan, Himyar, Lihyan, Qedar, Nabataea, Kinda, Abraha; Dilmun tested),
c. 2000 BCE – 572 CE. PROPOSED 2026-11-17 (awaiting Xuhui's decisions). Report notes/sessions/2026-11-17-S191-G06-B7.md. Template: changes/S190_G06_B6.py.
West Asia Rules R1–R8 a (standards v1.51); the R3 clarification of S189 §11 (later-tradition kingdoms) is not needed here: every kingdom treated has records
of its own time.

Batch (S184 plan): Saba (P00083), Qedar (P00069), Himyar (P00135), Kinda (P00195), Abraha's Himyar (P01399), Nabataea (P00126): notes rewritten,
re-phased, rulers checked and sourced, dated attributes, per-phase measures and v2.1 ratings, enwiki/wikidata set. Adds: Ma'in, Qataban, Hadramawt,
Awsan (the kingdom destroyed by Karib'il Watar), Lihyan; tested: Dilmun (C020, D5), the later kings of Awsan (D6). Records: the kingdom of Dadan before
Lihyan, Lihyan after 106 CE, Gerrha, Thamud, Qedar's Achaemenid-era kings (D4 a), Sumyafa Ashwa, the Sasanian vassal kings of Yemen.

Chronology: the South Arabian "long chronology" (Nebes 2017: Karib'il Watar bin Dhamar'ali = Karibilu of Sennacherib, c. 685, "now widely accepted");
undated South Arabian kings are not entered (A.2: a ruler needs a dated bound or an attested year); Himyar after Robin (the Himyarite era from 110 BCE;
coins and dated inscriptions); Qedar after the Assyrian annals; Nabataea after enwiki "List of Nabataean kings" checked against Livius.

Switches (recommendation first; see the report):
  D1 Saba after the Himyarite conquest (c. 25 BCE) and the revival under highland princes (c. 120 CE): 'a' two polities: the Kingdom of Saba to c. 25 BCE
     and a new Second Sabaean kingdom c. 120–275 (a restoration after about 145 years, §3.3: more than 25 years; Arbach et al.: "the revival of a Sabaean
     kingdom headed by the tribal princes of the western highlands") | 'b' one polity c. 800 BCE – 275 CE with a dependency phase c. 25 BCE – 120 CE.
  D2 Saba's 24 legacy ruler rows dated by enwiki's list (620 BCE onwards): 'a' deleted (their dates are the short chronology, 60–100 years too low against the
     Assyrian synchronisms; no attested year), Karib'il Watar re-dated (c. 685) and Yitha'amar Watar added (715) | 'b' kept, disputed, with the list's dates.
  D3 Lihyan's span: 'a' c. 525–275 BCE (Rohmer and Charloux, radiocarbon at Dadan and Tayma; Macdonald) | 'b' c. 400–100 BCE (Winnett's long chronology).
  D4 Qedar: 'a' ends with Ashurbanipal's Arabian war (c. 644 BCE); the Achaemenid-era kings (Geshem, Qainu) recorded i4 | 'b' as legacy to c. 400 BCE,
     with a phase without named rulers (644–450).
  D5 Dilmun (S184 C020): 'a' added c. 2000–1700 BCE (the A'ali royal mounds; Rimum and his son Yagli-El) | 'b' recorded i4.
  D6 The later kings of Awsan (2nd–1st century BCE or later): 'a' recorded i4 (century unknown; independence from Qataban unclear) | 'b' added c. 100 BCE – 100 CE.
  D7 Ma'in's end: 'a' c. 50 BCE (Schiettecatte and Arbach 2020: 8th–1st century BCE) | 'b' c. 150 BCE (Avanzini 2010: 2nd century BCE).
  D8 Nabataea's start: 'a' c. 169 BCE, Aretas I (2 Maccabees 5:8, the first named king) | 'b' c. 248 BCE, the unnamed Nabataean king of Posidippus.

Run from the repo root:  python changes/S191_G06_B7.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8')
SW = {k: os.environ.get(f'S191_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7, A8 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S191')
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
SAB, QED, HIM, KIN, ABR, NAB = 'P00083', 'P00069', 'P00135', 'P00195', 'P01399', 'P00126'
ASY, NBE, ACH, ROM, BYZ, AKS, SAS, LAK = 'P00026', 'P00082', 'P00085', 'P00142', 'P00176', 'P00152', 'P00158', 'P00162'
LEG = [SAB, QED, HIM, KIN, ABR, NAB]
TAG = ('S3-G06-B7 (S191): ', 'S3-G06-B7（S191）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')

NEB, POT, ARB, ROB, ROC, ROI, SCH, NEB2, AVA, SAR, LEI, LAU, BMC, LQD, CLF, LNB, ZNB, MES, SEG, NJR = (
    'nebes_2017_yithaamar', 'potts_isimu_karibil', 'arbach_schiettecatte_2021_saba', 'robin_peoples_beyond_frontier', 'robin_2010_himyarite_coinage',
    'robin_2004_himyar_israel', 'schiettecatte_himyar_encyclopedia', 'nebes_2004_shairum_awtar', 'avanzini_2010_chronology', 'schiettecatte_arbach_2020_main',
    'leiden_dadanitic_thesis', 'laursen_2017_aali', 'bahrain_moc_2016_dilmun_kings', 'livius_qedar', 'clio_arabes_mesopotamie', 'livius_nabataeans',
    'zondervan_nabataeans', 'meshorer_nabataean_coins', 'segovia_abraha_formula', 'nebes_2010_martyrs_najran')

# ------------------------------------------------------------------ sources (independent sources read 2026-11-17)
for args in [
        (NEB, 'N. Nebes, "Der Tatenbericht des Yithaʿʾamar Watar bin Yakrubmalik aus Ṣirwāḥ (Jemen)", summary in Aethiopica 20 (2017), 281–284 (read through a search extract)',
         'https://journals.sub.uni-hamburg.de/aethiopica/article/download/1052/1075/3166', DATE,
         'Read through a search extract: the identification of the Mukarrib Karibʾil Watar bin Dhamarʿalī with "Karibilu king of Sabaʾ", mentioned in a text of Sennacherib (c. 685 BCE), is now widely accepted, as is the Long Chronology; Yithaʿʾamar Bayān may have been one of his immediate predecessors.'),
        (POT, 'D. T. Potts, "The mukarrib and his beads: Karibʾil Watar\'s Assyrian diplomacy in the early 7th century B.C.", Isimu 6 (read through a search extract)',
         'https://revistas-new.uam.es/isimu/article/download/3543/3767/7042', DATE,
         'Read through a search extract: around 683 B.C. Sennacherib deposited an alabaster tablet as a foundation inscription beneath the bit akiti at Assur, reporting aromatic resins from the gift of Karibili, king of Sabaʾ.'),
        (ARB, 'M. Arbach, J. Schiettecatte and M. al-Ḥājj, "The kingdom of Sabaʾ in the second century CE — A reassessment" (2021) (ResearchGate record and HAL preprint; read through search extracts)',
         'https://www.researchgate.net/publication/356598529_The_kingdom_of_Saba_in_the_second_century_CE_-_A_reassessment', DATE,
         'Read through search extracts: the dynasty of the banū dhū-Raydān took control of the kingdom of Sabaʾ (first century CE), giving rise to the title "king of Sabaʾ and dhū-Raydān"; Ilīsharaḥ Yaḥḍub, prince of dhū-Shibām, rose up and claimed that title (CIH 140); three people claimed the Sabaean throne at once c. 159; the century ended with the disappearance of Awsān and Qatabān and the revival of a Sabaean kingdom headed by the tribal princes of the western highlands.'),
        (ROB, 'C. J. Robin, "The peoples beyond the Arabian frontier in Late Antiquity: recent epigraphic discoveries and latest advances" (almuslih.org PDF; read through search extracts)',
         'https://almuslih.org/wp-content/uploads/2024/12/Robin-C-The-Peoples-Beyond-the-Arabian-Frontier-in-Late-Antiquity.pdf', DATE,
         'Read through search extracts: a Sabaean embassy sent by Ilīsharaḥ Yaḥḍub and Yaʾzil Bayān, kings of Sabaʾ and dhū-Raydān (c. 235–55); the Ḥimyarite era begins in 110 BCE; Abīkarib already sat on the throne with his father in January 384 and was still king in August 433; the first date of his son Shuriḥbiʾīl Yaʿfur is January 456.'),
        (ROC, 'C. J. Robin, "Ḥimyarite kings on coinage" (2010), American Numismatic Society (academia.edu record; read through a search extract)',
         'https://www.academia.edu/37659378', DATE,
         'Read through a search extract: Shammar dhū-Raydān (c. 30 BCE), Karibʾīl Watār Yuhanʿim (c. 40–70 CE), ʿAmdān Bayān Yahaqbiḍ (c. 100–120 CE), Dhamarʿalī Yuhabirr (c. 135–175 CE).'),
        (ROI, 'C. J. Robin, "Ḥimyar et Israël" (2004) (ResearchGate record; read through a search extract)', 'https://www.researchgate.net/publication/297116742_Himyar_and_Israel', DATE,
         'Read through a search extract: inscription Ry 509 (Abīkarib Asʿad and his son Ḥassān Yuhaʾmin) records the annexation of [Maʿadd]; Shuriḥbiʾīl Yakkuf (XIII, c. 465–485; inscriptions of April 470 and December 487) was followed by Marthadʾīlān Yanūf (XIV, c. 500–515) and Maʿdīkarib Yaʿfur (XV, 519–522).'),
        (SCH, 'J. Schiettecatte, "Ḥimyar", in The Encyclopedia of Ancient History (ResearchGate record; read through a search extract)', 'https://www.researchgate.net/publication/318454022_Himyar', DATE,
         'Read through a search extract: Himyar can be traced back to the first century BCE and disappeared at the end of the sixth century CE; it adopted its own era (Raydanite era) starting in 110 BCE; the first known king of dhū-Raydān, Shammar dhū-Raydān, is mentioned in the mid-first century BCE; in the early Christian era the rulers claimed the throne of Sabaʾ.'),
        (NEB2, 'N. Nebes, "Ein Feldzugsbericht des Šāʿirum ʾAwtar in einer neuen Widmungsinschrift aus dem Barʾān-Tempel", in A. V. Sedov (ed.), Scripta Yemenica (2004), 273–288 (uni-jena.de PDF; read through search extracts)',
         'https://gw.uni-jena.de/phifakmedia/19205/39-ein-feldzug-des-scha-irum-awtar-in-a-v-sedov-hg-scripta-yemenica-moskau-2004-273-288.pdf', DATE,
         'Read through search extracts: the Sabaean kings ʿAlhān Nahfān and his son Šāʿirum ʾAwtar belong to the end of the second and the first third of the third century CE; the two Guratids ʾIlšaraḥ Yaḥḍib and his brother Yaʾzil Bayyin set down their campaigns in J 576+577.'),
        (AVA, 'A. Avanzini, "A reassessment of the chronology of the first millennium BC of South Arabia", Aula Orientalis 28 (2010), 181–192 (read through a search extract)',
         'https://www.ub.edu/ipoa/wp-content/uploads/2021/08/20102AuOrAvanzini.pdf', DATE,
         'Read through a search extract: the period when the kingdom of Qatabān enjoyed political importance for the last time, and the demise of the Minaean kingdom, are to be backdated to the second century BC; the general outline follows Robin.'),
        (SAR, 'J. Schiettecatte and M. Arbach, "La chronologie du royaume de Maʿīn (VIIIe–Ier siècles av. J.-C.)" (2020) (HAL record; read through a search extract)',
         'https://halshs.archives-ouvertes.fr/halshs-02964706', DATE,
         'Read through a search extract: the kingdom of Maʿīn, VIIIth–Ist centuries BCE, had a narrow territory limited to two ancient towns, its capital Qarnāw and Yathill; Minaean–Qatabanian and Minaean–Ḥaḍrami marriage alliances and joint mentions of the kings of Maʿīn and Ḥaḍramawt.'),
        (LEI, 'Leiden University thesis on the Dadanitic inscriptions (scholarlypublications.universiteitleiden.nl; read through a search extract)',
         'https://scholarlypublications.universiteitleiden.nl/access/item%253A2972594/download', DATE,
         'Read through a search extract: Minaean kings ruled in the north of modern Yemen between the sixth and the first century BC, the decline probably in the first century BC (Robin 1998; Arbach); Rohmer and Charloux (2015) convincingly argue that the Liḥyanite kingdom flourished between the sixth and fourth centuries BC.'),
        (LAU, 'S. T. Laursen, The Royal Mounds of Aʿali in Bahrain: the Emergence of Kingship in Early Dilmun (2017), publisher\'s and review descriptions (read through search extracts)',
         'https://www.lehmanns.de/shop/geisteswissenschaften/49655868-9788793423190-royal-mounds-of-a-ali-in-bahrain', DATE,
         'Read through search extracts: the Amorite dynasty buried at Aʿali emerged with huge monumental tombs in a royal cemetery around 2000–1900 BC and lost its grip on power c. 1700 BC; an inscription links the occupant of Royal Mound 8, Yaglī-ʾel, to the ruler Riʾmum (Antiquity review; Marchesi\'s appendix).'),
        (BMC, 'Kingdom of Bahrain, Ministry of Culture, "The names of two Bronze Age kings of Dilmun and their royal tombs have been identified" (November 2016; read through a search extract)',
         'https://culture.gov.bh/en/mediacenter/news_center/2016/November2016/Name,13962,en.html', DATE,
         'Read through a search extract: King Yagli-El, servant of Inzak of Agarum, son of King Rīmum; the royal mounds were bordered by about 200 large burial mounds of aristocrats dating to between 2000 and 1700 BC.'),
        (LQD, 'Livius.org, "Qedar" (read through a search extract)', 'https://livius.org/articles/people/qedar', DATE,
         'Read through a search extract: in 737 the Qedarites paid tribute to Tiglath-Pileser III; in about 690 Sennacherib led his armies against the Qedarites commanded by their king Hazael and a priestess named Te\'elhunu; Hazael remained ruler and asked Esarhaddon for the return of the statues.'),
        (CLF, 'Clio.fr, "Les Arabes et la Mésopotamie à l\'époque antique" (PDF; read through a search extract)', 'https://www.clio.fr/BIBLIOTHEQUE/pdf/pdf_les_arabes_et_la_mesopotamie_a_l_epoque_antique.pdf', DATE,
         'Read through a search extract: in 738 "Zabibe, queen of the Arabs" paid tribute to Tiglath-Pileser III; four years later Samsi joined the coalition; Sargon II received gifts from Pharaoh, Samsi and the king of Saba; Sennacherib fought Hazael "king of Qedar" and Te\'elhunu "queen of the Arabs" to Duma; Te\'elhunu was deported and Hazael kept in power under heavy tribute.'),
        (LNB, 'Livius.org, "Nabataeans" (king list; read through a search extract)', 'https://www.livius.org/articles/people/nabataeans/', DATE,
         'Read through a search extract: Aretas I c. 169 BCE; Erotimus c. 110–c. 100; Aretas II c. 110–96; Obodas I 96–87; Rabbel I 87; Aretas III 87–62; Obodas II 62–60; Malichus I 60–30; Obodas III 30–9 BCE; Aretas IV 9 BCE–40 CE; Malichus II 40–70/71; Rabbel II 71–106.'),
        (ZNB, 'Zondervan Encyclopedia of the Bible, "Nabataeans" (biblegateway.com; read through a search extract)', 'https://biblegateway.com/resources/encyclopedia-of-the-bible/Nabataeans', DATE,
         'Read through a search extract: Aretas IV ruled from 9 BC to AD 40; successors Malichus II (AD 40–70) and Rabbel II, the last king, who died in AD 106; A. Cornelius Palma annexed Nabataea to the Roman empire in 105–106.'),
        (MES, 'Y. Meshorer, catalogue essay on Nabataean coins, Hecht Museum (haifa.ac.il PDF; read through a search extract)', 'https://mushecht2.haifa.ac.il/images/catalogues/archeology/Nabateans/Yaakov_Meshorer.pdf', DATE,
         'Read through a search extract: Obodas III (30–9 BCE); in 9 BCE, after his death, Syllaios usurped the throne and minted coins in his name; it took Aretas IV almost a year to regain his position with Roman help; Aretas IV (9 BCE–40 CE).'),
        (SEG, 'C. A. Segovia, "Abraha\'s Christological formula" (almuslih.org PDF; read through a search extract)', 'https://almuslih.org/wp-content/uploads/Library/Segovia,%20C%20-%20Abraha\'s%20Christological%20Formula.pdf', DATE,
         'Read through a search extract: around 525, or 531 (Robin 2012b), Kaleb of Aksum defeated Himyar but did not annex it, placing on the throne a Himyarite prince, Sumyafaʿ Ashwaʿ; Abraha\'s reign is known between the 540s and the 550s (Gajda 2009; Robin 2012b).'),
        (NJR, 'N. Nebes, "The martyrs of Najrān and the end of the Ḥimyar", in A. Neuwirth et al. (eds.), The Qurʾān in Context (2010), 27–59 (uni-jena.de PDF; read through a search extract)',
         'https://gw.uni-jena.de/phifakmedia/19325/54-the-martyrs-of-najran-and-the-end-of-the-himyar-in-a-neuwirth-et-al-ed-the-qurdan-in-context-leiden-2010-s-27-59.pdf', DATE,
         'Read through a search extract: the start of the Himyarite era in 110 BCE; the events in Najrān and the death of Arethas in 523, followed by the great Ethiopian counteroffensive of 525; King Yūsuf defeated and killed and Aksumite rule established over large parts of south-west Arabia.')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='circa', ep='circa'):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': TAG[0] + en, 'note_zh': TAG[1] + zh}
NODATE = ('No ruler of its own can be dated to a known year (the South Arabian king lists are undated; A.2), so none is entered; ',
          '本国君主无一可系于确知之年（南阿拉伯诸王表无年代；A.2），故不列；')

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API; hand points marked)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.qarnawu', 'Qarnaw', '卡尔瑙', 'Ma\'in, al-Jawf', '焦夫省马因', 'YEM', '16.128', '44.815', 'Q1517913', 'Capital of the kingdom of Ma\'in in the Jawf', '焦夫马因王国之都'),
        ('place.yathill', 'Yathill', '亚西勒', 'Baraqish, al-Jawf', '焦夫省巴拉基什', 'YEM', '16', '44.8', 'Q807269', 'The second city of the Minaean kingdom', '米奈王国之第二城'),
        ('place.timna', 'Timna', '提姆纳', 'Hajar Kuhlan, Wadi Bayhan', '拜汉河谷哈杰尔库赫兰', 'YEM', '15.002', '45.816', 'Q1533048', 'Capital of Qataban in the Wadi Bayhan', '拜汉河谷盖特班之都'),
        ('place.shabwa', 'Shabwa', '舍卜沃', 'Shabwa', '舍卜沃', 'YEM', '15.369', '47.024', 'Q2005211', 'Capital of the kingdom of Hadramawt', '哈德拉毛王国之都'),
        ('place.dadan', 'Dadan', '底但', 'al-Khuraybah, al-Ula', '欧拉之胡赖拜', 'SAU', '26.609', '37.924', '', 'Capital of the kingdoms of Dadan and Lihyan (hand point: the point of al-Ula; the site of al-Khuraybah lies just north of the town)', '底但与利赫扬两国之都（手定坐标：取欧拉坐标；胡赖拜遗址在城北）'),
] + ([('place.qalat_al_bahrain', 'Qal\'at al-Bahrain', '巴林堡', 'Qal\'at al-Bahrain', '巴林堡', 'BHR', '26.234', '50.521', 'Q740104', 'The walled town of Early Dilmun (City II) on the north coast of Bahrain', '早期迪尔蒙之城（第二城）于巴林北岸')] if A5 else []):
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.zafar', '14.211', '44.403', 'Q140131'), ('place.sanaa', '15.348', '44.206', 'Q2471'),
                            ('place.dumat_al_jandal', '29.811', '39.868', 'Q2719371'), ('place.al_faw', '19.765', '45.163', 'Q2829327')):
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S191)')
d.add_term('titles', id='title.mukarrib', en='Mukarrib', zh='穆卡里布', gender='m', source=W,
           note_en='"Federator": the title of the early rulers of Saba, Qataban and Hadramawt over a commonwealth of communities; kept untranslated (A.4)',
           note_zh='“联合者”：萨巴、盖特班与哈德拉毛早期统治者统辖诸社群联合体之称号；保留原称（A.4）')
for args in [('lang.minaic', 'Minaic', '米奈语', 'The Old South Arabian language of Ma\'in', '马因之古南阿拉伯语', 'inm', ''),
             ('lang.qatabanian', 'Qatabanian', '盖特班语', 'The Old South Arabian language of Qataban (and Awsan)', '盖特班（及奥桑）之古南阿拉伯语', 'xqt', ''),
             ('lang.hadramautic', 'Hadramautic', '哈德拉毛语', 'The Old South Arabian language of Hadramawt', '哈德拉毛之古南阿拉伯语', 'xhd', '')]:
    d.add_term('languages', id=args[0], en=args[1], zh=args[2], parent='lang.semitic', note_en=args[3], note_zh=args[4], level='language', iso639_3=args[5], source=W)
d.add_term('languages', id='lang.dadanitic', en='Dadanitic', zh='底但语', parent='lang.semitic', level='language', source=W,
           note_en='The Ancient North Arabian language of the inscriptions of Dadan and Lihyan (ISO 639-3 xna covers Ancient North Arabian as a whole)',
           note_zh='底但与利赫扬铭文之古北阿拉伯语（ISO 639-3 xna涵盖整个古北阿拉伯语）')
for args in [('eth.minaean', 'Minaean', '米奈', 'The people of Ma\'in and Yathill in the Jawf', '焦夫马因与亚西勒之民'),
             ('eth.qatabanian', 'Qatabanian', '盖特班', 'The people of Qataban, "the children of \'Amm"', '盖特班之民，“阿姆之子孙”'),
             ('eth.hadrami', 'Hadrami', '哈德拉毛人', 'The people of Hadramawt, "the children of Sayin"', '哈德拉毛之民，“赛因之子孙”')]:
    d.add_term('ethnic_groups', id=args[0], en=args[1], zh=args[2], parent='eth.semitic_peoples', note_en=args[3], note_zh=args[4], level='people', source=W)
if A5:
    d.add_term('religions', id='rel.dilmunite_polytheism', en='Dilmun religion', zh='迪尔蒙宗教', parent='rel.ancient_near_eastern', level='tradition', source=W,
               note_en='The cults of Early Dilmun: Inzak (Enzak) of Agarum and Meskilak; the Barbar temple', note_zh='早期迪尔蒙之崇拜：阿加鲁姆之因扎克（恩扎克）与梅斯基拉克；巴尔巴尔神庙')

# ------------------------------------------------------------------ 1. adds (S184 C095, C096, C087, C088, C093; C020 D5; C088 D6)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

# --- Second Sabaean kingdom (D1 a)
S2_S, S2_E = 120, 275
S2_PH = [P(S2_S, 210, 'Revival and rival claimants', '复兴与诸王争立',
           'From Ilisharah Yahdub of dhu-Shibam\'s rising against Himyar, Qataban and Hadramawt (c. 120): kings from the highland tribes and from Marib, three claimants at once (c. 159) while Dhamar\'ali Yuhabirr of Himyar held Marib, until the accession of Sha\'irum Awtar (c. 210).',
           '自祖希巴姆之伊利沙拉赫·亚赫杜卜起兵抗希木叶尔、盖特班与哈德拉毛（约120年）起：高地部落与马里卜之诸王，三人同时称王（约159年），时希木叶尔之达马尔阿里·尤哈比尔据马里卜，至沙伊鲁姆·奥塔尔即位（约210年）止。'),
         P(210, S2_E, 'Hamdanid and Guratid kings', '哈姆丹与古拉特诸王',
           'From the accession of Sha\'irum Awtar (c. 210): the sack of Shabwa (c. 225), alliances and wars with Aksum, the Guratid brothers Ilisharah Yahdub and Ya\'zil Bayyin (c. 235–255), until Shammar Yuhar\'ish of Himyar took Marib (c. 275).',
           '自沙伊鲁姆·奥塔尔即位（约210年）起：攻破舍卜沃（约225年），与阿克苏姆之和战，古拉特兄弟伊利沙拉赫·亚赫杜卜与亚兹勒·拜因（约235—255年），至希木叶尔之沙马尔·尤哈尔伊什取马里卜（约275年）止。')]
S2_EN = ('After about 145 years of Himyarite rule over Marib (c. 25 BCE – c. 120 CE), the Sabaean kingdom was revived by princes of the western highland tribes '
         '(Arbach et al.: "the revival of a Sabaean kingdom headed by the tribal princes of the western highlands"): Ilisharah Yahdub, prince of dhu-Shibam (Bakil), '
         'rose against Himyar, Qataban, Hadramawt and Radman and took the title "king of Saba and dhu-Raydan" (CIH 140; c. 120, the date is disputed), backed by the old '
         'aristocracy of Marib. Kings of Marib (Wahab\'il Yahuz and his line), of the Hashid (Hamdan: \'Alhan Nahfan and Sha\'irum Awtar) and of Gurat (Fari\'um Yanhub, '
         'Ilisharah Yahdub II and Ya\'zil Bayyin) followed; c. 159 three men claimed the throne while Dhamar\'ali Yuhabirr of Himyar held Marib. Sanaa (the Ghumdan palace) '
         'became a second capital beside Marib. Ends c. 275 CE, when Shammar Yuhar\'ish of Himyar took Najran and Marib. Under the restoration rule (§3.3: a restoration '
         'after more than 25 years is a new polity) it is a polity of its own (S191 D1 a; enwiki "Sheba": "Second Sabaean kingdom (1st – 3rd centuries CE)"). '
         + T_A[0] + 'hundreds of dated and undated dedications from the Awwam temple at Marib.')
S2_ZH = ('希木叶尔统治马里卜约145年（约前25—约120年）之后，西部高地部落之王侯复兴萨巴王国（阿尔巴赫等：“由西部高地部落王侯领导之萨巴王国复兴”）：'
         '巴基勒之祖希巴姆王侯伊利沙拉赫·亚赫杜卜起兵抗希木叶尔、盖特班、哈德拉毛与拉德曼，称“萨巴与祖莱丹之王”（CIH 140；约120年，年代有争议），得马里卜旧贵族支持。'
         '其后有马里卜之王（瓦哈卜伊勒·亚胡兹一系）、哈希德之王（哈姆丹：阿尔汉·纳赫凡与沙伊鲁姆·奥塔尔）与古拉特之王（法里乌姆·扬胡卜、伊利沙拉赫·亚赫杜卜二世与亚兹勒·拜因）；'
         '约159年三人同时称王，时希木叶尔之达马尔阿里·尤哈比尔据马里卜。萨那（古姆丹宫）成为马里卜之外之第二都城。约275年希木叶尔之沙马尔·尤哈尔伊什取纳季兰与马里卜而终。'
         '依复辟规则（§3.3：中断25年以上之复辟为新政权）列为独立政权（S191 D1 a；英文维基“示巴”：“萨巴第二王国（1—3世纪）”）。' + T_A[1] + '马里卜阿瓦姆神庙之数百篇有年代与无年代之奉献铭文。')
if A1:
    SB2 = add('sb2', {'evidence_tier': 'A', 'present_day_codes': 'YEM', 'name_en': 'Kingdom of Sheba', 'name_zh': '示巴王国',
                      'qualifier_en': 'Second Sabaean kingdom', 'qualifier_zh': '萨巴第二王国', 'enwiki': 'Sheba', 'wikidata': '',
                      'founder_en': 'Ilisharah Yahdub', 'founder_zh': '伊利沙拉赫·亚赫杜卜'},
              [SP(S2_S, S2_E, 'enwiki;' + ARB + ';' + NEB2 + ';' + ROB, S2_EN, S2_ZH, cert='disputed')], S2_PH,
              'enwiki;' + ARB, TAG[0] + 'restoration after more than 25 years (S191 D1 a)')
else:
    SB2 = None

# --- Ma'in (C095; D7)
MN_E = -50 if A7 else -150
MN_EN = ('S184 C095. The kingdom of Ma\'in in the Wadi al-Jawf, a league of two towns, its capital Qarnaw and Yathill (Baraqish), with the god Wadd. Ma\'in appears in the 8th century '
         'BCE as one of the city-states of the Jawf and became a kingdom in the last quarter of the 7th century (Arbach and Rossi 2012); starts c. 625 BCE. Its caravaneers ran '
         'the incense trade to Dadan, Gaza, Egypt and Delos, with colonies at Dadan (about fifty inscriptions) and Qaryat al-Faw; its kings ruled with a council and minted no '
         'coins, and from the 4th century it shared a royal house with Hadramawt for a time (Sidq\'il). ' + (
         'Ends c. 50 BCE: Schiettecatte and Arbach date the kingdom to the 8th–1st centuries BCE and the decline to the 1st century (Robin), and the Jawf was under Saba by the time of '
         'Aelius Gallus (25/24); Avanzini puts the end in the 2nd century BCE, others in the 1st century CE (S191 D7 a). ' if A7 else
         'Ends c. 150 BCE: Avanzini backdates the demise of the Minaean kingdom to the 2nd century BCE; Schiettecatte and Arbach date it to the 1st century BCE (S191 D7 b). ') +
         NODATE[0] + 'about twenty-five kings are known from the Minaic inscriptions (Abiyada\' Yitha\' and his son Hayyaw, \'Ammiyitha\' Nabat son of Abikarib …). ' + T_A[0] + 'the Minaic royal and caravan inscriptions.')
MN_ZH = ('S184 C095。焦夫河谷之马因王国，由两城组成之联盟，都卡尔瑙，另一城为亚西勒（巴拉基什），奉瓦德神。马因于前8世纪作为焦夫诸城邦之一出现，前7世纪最后二十五年成为王国（阿尔巴赫与罗西2012）；'
         '以约前625年为始。其商队经营乳香贸易，远至底但、加沙、埃及与提洛岛，于底但（约五十篇铭文）与法乌设有聚居地；其王与议会共治，不铸币；前4世纪一度与哈德拉毛共一王室（西德克伊勒）。' + (
         '约前50年止：希耶特卡特与阿尔巴赫定其王国于前8—前1世纪，衰落在前1世纪（罗班），埃利乌斯·加卢斯远征时（前25/24年）焦夫已归萨巴；阿万齐尼置其终于前2世纪，亦有人主张公元1世纪（S191 D7 a）。' if A7 else
         '约前150年止：阿万齐尼将米奈王国之终结提前至前2世纪；希耶特卡特与阿尔巴赫定于前1世纪（S191 D7 b）。') +
         NODATE[1] + '米奈语铭文所载之王约二十五人（阿比亚达·伊萨及其子海亚乌、阿米伊萨·纳巴特本阿比卡里卜等）。' + T_A[1] + '米奈语王室与商队铭文。')
MAN = add('main', {'evidence_tier': 'A', 'present_day_codes': 'YEM', 'name_en': 'Ma\'in', 'name_zh': '马因', 'enwiki': 'Ma\'in', 'wikidata': 'Q1177379', 'founder_en': '', 'founder_zh': ''},
          [SP(-625, MN_E, 'enwiki;' + SAR + ';' + (LEI if A7 else AVA), MN_EN, MN_ZH, cert='disputed')],
          [P(-625, MN_E, 'Kingdom of Ma\'in and Yathill', '马因与亚西勒王国',
             'The whole polity: from the kingdom of Qarnaw (c. 625 BCE) through the league with Yathill, the conquest of Nashshan, the incense trade and the colonies at Dadan, to the end of the kingdom (c. %d BCE); no datable turning point divides it.' % -MN_E,
             '政权全期：自卡尔瑙王国（约前625年）起，经与亚西勒结盟、并吞纳尚、乳香贸易与底但聚居地，至王国终结（约前%d年）止；其间无可系年之转折。' % -MN_E)],
          'enwiki;' + SAR, TAG[0] + 'S184 C095 added')

# --- Qataban (C096)
QT_EN = ('S184 C096. The kingdom of Qataban in the Wadi Bayhan, capital Timna, the "children of \'Amm". Starts c. 715 BCE with its first record: the Sabaean mukarrib Yitha\'amar Watar, '
         'allied with Awsan, defeated Sumhuwatar of Qataban (the Sirwah inscription; Itamra\'s gift to Sargon II, 715). Under Karib\'il Watar (c. 685) its mukarrib Waraw\'il was his '
         'vassal, and in the 6th century Qataban was under Sabaean control (a dependency phase); it regained its independence in the late 5th century, conquered Ma\'in for a time, '
         'took the southern highlands to the Bab al-Mandab and struck its own coins (the Harib mint); its kings bore both titles, mukarrib and malik. Himyar seceded c. 110 BCE '
         '(the Himyarite era). Ends c. 175 CE, when Hadramawt and Himyar divided its land (Arbach et al.: Qataban disappeared in the 2nd century; enwiki: late 1st or 2nd century; '
         'Ilisharah Yahdub of Saba still fought "the kingdoms of Qataban" c. 120). '
         + 'Only Sumhuwatar (c. 715) and Waraw\'il (c. 685), anchored by the Sabaean synchronisms, are entered; about thirty mukarribs and kings are known from the inscriptions. '
         + T_A[0] + 'the Qatabanian inscriptions and the Sabaean records of Yitha\'amar Watar and Karib\'il Watar.')
QT_ZH = ('S184 C096。拜汉河谷之盖特班王国，都提姆纳，“阿姆之子孙”。以约前715年最早记载为始：萨巴穆卡里布伊萨阿马尔·瓦塔尔联合奥桑败盖特班之苏姆胡瓦塔尔（西尔瓦赫铭文；伊塔姆拉向萨尔贡二世献礼，前715年）。'
         '卡里布伊勒·瓦塔尔时（约前685年）其穆卡里布瓦劳伊勒为其附庸，前6世纪盖特班受萨巴控制（依附阶段）；前5世纪末复独立，一度征服马因，取南部高地至曼德海峡，自铸钱币（哈里卜铸币厂）；其王兼称穆卡里布与马利克。'
         '约前110年希木叶尔分离（希木叶尔纪年）。约175年哈德拉毛与希木叶尔瓜分其地而终（阿尔巴赫等：盖特班消亡于2世纪；英文维基：1世纪末或2世纪；约120年萨巴之伊利沙拉赫·亚赫杜卜仍与“盖特班诸王国”交战）。'
         '仅列以萨巴同步纪年为据之苏姆胡瓦塔尔（约前715年）与瓦劳伊勒（约前685年）；铭文所载之穆卡里布与王约三十人。' + T_A[1] + '盖特班语铭文与伊萨阿马尔·瓦塔尔、卡里布伊勒·瓦塔尔之萨巴记载。')
QAT = add('qat', {'evidence_tier': 'A', 'present_day_codes': 'YEM', 'name_en': 'Qataban', 'name_zh': '盖特班', 'enwiki': 'Qataban', 'wikidata': 'Q748595', 'founder_en': '', 'founder_zh': ''},
          [SP(-715, 175, 'enwiki;' + NEB + ';' + ARB, QT_EN, QT_ZH, cert='disputed')],
          [P(-715, -685, 'Mukarribs of Qataban', '盖特班之穆卡里布',
             'From Yitha\'amar Watar\'s victory over Sumhuwatar (c. 715 BCE), the first record, until Karib\'il Watar\'s conquests made Qataban a Sabaean vassal (c. 685 BCE).',
             '自伊萨阿马尔·瓦塔尔败苏姆胡瓦塔尔（约前715年）之最早记载起，至卡里布伊勒·瓦塔尔之征服使盖特班成为萨巴附庸（约前685年）止。'),
           P(-685, -450, 'Under Sabaean hegemony', '萨巴霸权之下',
             'From Karib\'il Watar\'s conquests (c. 685 BCE), when the mukarrib Waraw\'il became his vassal, through Sabaean control in the 6th century, until Qataban threw off Sabaean rule (c. 450 BCE); a dependency phase with no datable turning point.',
             '自卡里布伊勒·瓦塔尔之征服（约前685年）、穆卡里布瓦劳伊勒为其附庸起，经前6世纪萨巴之控制，至盖特班摆脱萨巴统治（约前450年）止；依附阶段，其间无可系年之转折。'),
           P(-450, -110, 'Kingdom of Timna', '提姆纳王国',
             'From independence (c. 450 BCE): mukarribs and kings of Timna, the conquest of Ma\'in, expansion to the Bab al-Mandab and the Harib coinage, until Himyar seceded (c. 110 BCE); no datable turning point divides it.',
             '自独立（约前450年）起：提姆纳之穆卡里布与王，征服马因，扩张至曼德海峡，哈里卜铸币，至希木叶尔分离（约前110年）止；其间无可系年之转折。'),
           P(-110, 175, 'After the secession of Himyar', '希木叶尔分离之后',
             'From the secession of Himyar (c. 110 BCE): a smaller kingdom between Saba, Himyar and Hadramawt, the coalition against Saba in the 1st century BCE, until Hadramawt and Himyar divided its land (c. 175 CE).',
             '自希木叶尔分离（约前110年）起：夹于萨巴、希木叶尔与哈德拉毛之间之较小王国，前1世纪参与反萨巴联盟，至哈德拉毛与希木叶尔瓜分其地（约175年）止。')],
          'enwiki;' + NEB, TAG[0] + 'S184 C096 added')

# --- Hadramawt (C087)
HD_E = 296
HD_EN = ('S184 C087. The kingdom of Hadramawt with its capital at Shabwa, the "children of Sayin", whose incense lands in Zufar and ports of Qani\' and Sumhuram began the Incense Road. '
         'Starts c. 685 BCE with its first attested ruler, Yada\'il, ally of the Sabaean mukarrib Karib\'il Watar (the Sirwah inscription, RES 3945); in the 7th–6th centuries '
         'it was brought into the Sabaean state (the classical Hadramawt culture with Sabaean features; a dependency phase); independent again from the 5th century, when its '
         'kings are named in their own inscriptions; for a time in the 4th century one house ruled Hadramawt and Ma\'in. It took the eastern part of Qataban c. 175 CE, lost '
         'Shabwa to Sha\'irum Awtar of Saba (c. 225) and was annexed by Shammar Yuhar\'ish of Himyar, who took its name into his title by 296–299. Ends c. 296 CE. '
         + 'Only Yada\'il (c. 685) and Il\'azz Yalit (c. 220, the royal hunt at al-\'Uqla with envoys of Palmyra, Chaldaea and India) are entered; about twenty kings are named in the inscriptions. '
         + T_A[0] + 'the Hadramautic inscriptions (al-\'Uqla, Shabwa) and the Sabaean records.')
HD_ZH = ('S184 C087。以舍卜沃为都之哈德拉毛王国，“赛因之子孙”，其佐法尔乳香产地与卡尼、苏姆胡兰两港为乳香之路之起点。'
         '以约前685年首位有据之君亚达伊勒为始，彼为萨巴穆卡里布卡里布伊勒·瓦塔尔之盟友（西尔瓦赫铭文RES 3945）；前7—前6世纪并入萨巴国家（具萨巴特征之古典哈德拉毛文化；依附阶段）；'
         '前5世纪复独立，其王见于本国铭文；前4世纪一度与马因共一王室。约175年取盖特班东部，约225年舍卜沃为萨巴之沙伊鲁姆·奥塔尔所破，终为希木叶尔之沙马尔·尤哈尔伊什所并，296—299年其名已入沙马尔之王号。约296年止。'
         '仅列亚达伊勒（约前685年）与伊勒阿兹·亚利特（约220年，欧格拉之王家狩猎，有巴尔米拉、迦勒底与印度使节在场）；铭文所载之王约二十人。' + T_A[1] + '哈德拉毛语铭文（欧格拉、舍卜沃）与萨巴记载。')
HAD = add('had', {'evidence_tier': 'A', 'present_day_codes': 'YEM', 'name_en': 'Hadramawt', 'name_zh': '哈德拉毛', 'enwiki': 'Kingdom of Hadhramaut', 'wikidata': 'Q369778', 'founder_en': '', 'founder_zh': ''},
          [SP(-685, HD_E, 'enwiki;' + NEB, HD_EN, HD_ZH, cert='disputed')],
          [P(-685, -450, 'Under Sabaean hegemony', '萨巴霸权之下',
             'From Yada\'il, ally of Karib\'il Watar (c. 685 BCE), through the Sabaean expansion into Hadramawt, until it threw off Sabaean rule (c. 450 BCE); a dependency phase with no datable turning point.',
             '自卡里布伊勒·瓦塔尔之盟友亚达伊勒（约前685年）起，经萨巴向哈德拉毛之扩张，至摆脱萨巴统治（约前450年）止；依附阶段，其间无可系年之转折。'),
           P(-450, 175, 'Kingdom of Shabwa', '舍卜沃王国',
             'From independence (c. 450 BCE): kings of Shabwa named in their own inscriptions, the shared house with Ma\'in, the ports of Qani\' and Sumhuram, until the partition of Qataban (c. 175 CE); no datable turning point divides it.',
             '自独立（约前450年）起：本国铭文所载之舍卜沃诸王，与马因共一王室，卡尼与苏姆胡兰两港，至瓜分盖特班（约175年）止；其间无可系年之转折。'),
           P(175, HD_E, 'Hadramawt and Qataban', '哈德拉毛与盖特班',
             'From the partition of Qataban (c. 175): Il\'azz Yalit\'s royal hunt with foreign envoys (c. 220), the Sabaean sack of Shabwa (c. 225), until Shammar Yuhar\'ish of Himyar annexed Hadramawt (c. 296).',
             '自瓜分盖特班（约175年）起：伊勒阿兹·亚利特与外国使节之王家狩猎（约220年），萨巴攻破舍卜沃（约225年），至希木叶尔之沙马尔·尤哈尔伊什并吞哈德拉毛（约296年）止。')],
          'enwiki;' + NEB, TAG[0] + 'S184 C087 added')

# --- Awsan (C088; the early kingdom)
AW_EN = ('S184 C088. The early kingdom of Awsan in the Wadi Markha, its capital probably Hagar Yahirr (15 ha, about 7,000 ha irrigated). Starts c. 715 BCE with its first record: '
         'allied with Saba under Yitha\'amar Watar, it campaigned with him against Qataban (the Sirwah inscription; the mukarrib title was common to both). Under Karib\'il Watar the alliance '
         'turned to war: his second campaign (RES 3945) crushed Awsan, killed 16,000, took 40,000 captives, destroyed the palace Miswar of its king Muratti\' and removed its inscriptions; '
         'the wadi was abandoned, and Awsan disappears for five or six centuries. Ends c. 685 BCE (the long chronology; Potts dates the inscription before 689). The later kings of Awsan '
         '(2nd–1st century BCE or later) are ' + ('recorded separately (S191 D6 a). ' if A6 else 'a second polity (S191 D6 b). ') + T_A[0] + 'the Sabaean records of Yitha\'amar Watar and Karib\'il Watar.')
AW_ZH = ('S184 C088。马尔哈河谷之早期奥桑王国，都城或为哈杰尔·亚希尔（15公顷，灌溉约7000公顷）。以约前715年最早记载为始：与伊萨阿马尔·瓦塔尔时之萨巴结盟，共伐盖特班（西尔瓦赫铭文；穆卡里布称号为两国所共有）。'
         '卡里布伊勒·瓦塔尔时盟约转为战争：其第二次征伐（RES 3945）击溃奥桑，杀一万六千人，俘四万人，毁其王穆拉提之米斯瓦尔宫并移走其铭文；河谷荒废，奥桑消失五六百年。'
         '约前685年止（长年代学；波茨定该铭文于前689年以前）。奥桑后期诸王（前2—前1世纪或更晚）' + ('另行记录（S191 D6 a）。' if A6 else '为第二个政权（S191 D6 b）。') + T_A[1] + '伊萨阿马尔·瓦塔尔与卡里布伊勒·瓦塔尔之萨巴记载。')
AWS = add('aws', {'evidence_tier': 'A', 'present_day_codes': 'YEM', 'name_en': 'Awsan', 'name_zh': '奥桑', 'enwiki': 'Awsan', 'wikidata': 'Q777779', 'founder_en': '', 'founder_zh': ''},
          [SP(-715, -685, 'enwiki;' + NEB + ';' + POT, AW_EN, AW_ZH, cert='disputed')],
          [P(-715, -685, 'Kingdom of Awsan', '奥桑王国',
             'The whole polity: from the alliance with Yitha\'amar Watar of Saba (c. 715 BCE) until Karib\'il Watar destroyed Awsan and its king Muratti\' (c. 685 BCE).',
             '政权全期：自与萨巴之伊萨阿马尔·瓦塔尔结盟（约前715年）起，至卡里布伊勒·瓦塔尔灭奥桑及其王穆拉提（约前685年）止。')],
          'enwiki;' + NEB, TAG[0] + 'S184 C088 added')

# --- the later kingdom of Awsan (D6 b)
if not A6:
    AW2_EN = ('S184 C088, tested (S191 D6 b). When Qataban\'s hold on the Wadi Markha weakened, Awsan regained its autonomy under its own kings for at least a few decades: Robin puts it in '
              'the 2nd century BCE, Schiettecatte in the 1st century BCE, and an extension into the 1st–2nd centuries CE cannot be ruled out (a Sabaean war against Awsan in the 2nd century; '
              'Arbach et al.: Awsan disappeared in the 2nd century). Span c. 100 BCE – c. 100 CE, disputed. Its kings are known from statues (the last in a toga); Yasduq\'il Far\'am Sharah\'at '
              'is the only South Arabian king deified after death; the oracle temple Nu\'man (Wadd) worked in the 1st century CE. ' + NODATE[0] + T_A[0] + 'the royal statues and inscriptions.')
    AW2_ZH = ('S184 C088，经检验（S191 D6 b）。盖特班对马尔哈河谷之控制削弱后，奥桑在本国诸王治下复得自治至少数十年：罗班定于前2世纪，希耶特卡特定于前1世纪，延至公元1—2世纪亦不能排除'
              '（2世纪萨巴对奥桑宣战；阿尔巴赫等：奥桑消亡于2世纪）。约前100—约100年，有争议。其王见于雕像（末王着托加袍）；亚斯杜克伊勒·法拉姆·沙拉赫阿特为南阿拉伯唯一死后被神化之王；'
              '努曼神谕庙（瓦德）于1世纪运作。' + NODATE[1] + T_A[1] + '王像与铭文。')
    AW2 = add('aw2', {'evidence_tier': 'A', 'present_day_codes': 'YEM', 'name_en': 'Awsan', 'name_zh': '奥桑', 'qualifier_en': 'later kingdom', 'qualifier_zh': '后期王国',
                      'enwiki': 'Awsan', 'wikidata': '', 'founder_en': '', 'founder_zh': ''},
              [SP(-100, 100, 'enwiki;' + ARB, AW2_EN, AW2_ZH, cert='disputed')],
              [P(-100, 100, 'Later kingdom of Awsan', '奥桑后期王国',
                 'The whole polity: from the revival of the Awsanite kingship in the Wadi Markha (c. 100 BCE) until its kings disappear from the record (c. 100 CE); its dates are disputed by a century or more.',
                 '政权全期：自马尔哈河谷之奥桑王权复兴（约前100年）起，至其王自记载中消失（约100年）止；其年代之争议达一个世纪以上。')],
              'enwiki;' + ARB, TAG[0] + 'later Awsan added (S191 D6 b)')
else:
    AW2 = None

# --- Lihyan (C093; D3)
LH_S, LH_E = (-525, -275) if A3 else (-400, -100)
LH_EN = ('S184 C093. The kingdom of Lihyan with its capital at Dadan (al-Khuraybah, al-Ula), which also ruled Tayma (Aramaic inscriptions dated by the regnal years of Lihyanite kings: '
         'Tulmay son of Han-Aws, years 4–40; Lawdhan; \'Ulaym Shahru) and gave its name to the Gulf of Aqaba. It succeeded the local kingdom of Dadan, whose king Nabonidus defeated '
         'c. 552 (recorded separately). At least twelve kings of Lihyan are known, with regnal years adding up to 199 years, but none can be tied to an external date. ' + (
         'Span c. 525–275 BCE, disputed: Rohmer and Charloux (radiocarbon at Dadan and Tayma\'s Qasr al-Hamra; "between the sixth and fourth centuries", Leiden thesis) and Macdonald '
         '(late 6th to mid-3rd century); Winnett\'s traditional 4th–2nd centuries is the alternative (S191 D3 a). ' if A3 else
         'Span c. 400–100 BCE, disputed: Winnett\'s long chronology (after a Qedarite governor of Dadan in the time of Geshem); Rohmer and Charloux put it in the late 6th–mid 3rd century '
         '(S191 D3 b). ') + 'A Lihyanite king, Han\'as son of Tulmay, reigned again at Dadan after Rome annexed Nabataea (106 CE): recorded separately. ' + NODATE[0] + T_A[0] + 'the Dadanitic royal inscriptions and the Aramaic inscriptions of Tayma.')
LH_ZH = ('S184 C093。以底但（欧拉胡赖拜）为都之利赫扬王国，亦统治泰马（以利赫扬王在位年纪年之阿拉姆语铭文：汉阿乌斯之子图勒马伊，在位第4—40年；劳赞；乌莱姆·沙赫鲁），并以其名名亚喀巴湾。'
         '其前为本地之底但王国，其王约前552年为那波尼德所败（另行记录）。已知利赫扬王至少十二人，在位年合计199年，然无一可系于外部年代。' + (
         '约前525—前275年，有争议：罗默与沙尔卢（底但与泰马卡斯尔哈姆拉之放射性碳测年；“前6至前4世纪之间”，莱顿论文）与麦克唐纳（前6世纪末至前3世纪中）；温尼特之传统说前4—前2世纪为另一选项（S191 D3 a）。' if A3 else
         '约前400—前100年，有争议：温尼特之长年代学（据基善时代基达尔之底但总督）；罗默与沙尔卢定于前6世纪末至前3世纪中（S191 D3 b）。') +
         '罗马并吞纳巴泰（106年）后，利赫扬王图勒马伊之子汉阿斯复于底但称王：另行记录。' + NODATE[1] + T_A[1] + '底但语王室铭文与泰马阿拉姆语铭文。')
LIH = add('lih', {'evidence_tier': 'A', 'present_day_codes': 'SAU', 'name_en': 'Lihyan', 'name_zh': '利赫扬', 'enwiki': 'Lihyan', 'wikidata': 'Q1824836', 'founder_en': '', 'founder_zh': ''},
          [SP(LH_S, LH_E, 'enwiki;' + LEI, LH_EN, LH_ZH, cert='disputed')],
          [P(LH_S, LH_E, 'Kingdom of Lihyan', '利赫扬王国',
             'The whole polity: from the Lihyanite kings at Dadan after the kingdom of Dadan (c. %d BCE), the rule over Tayma and the Minaean colony at Dadan, until the kingdom fades from the record (c. %d BCE); its kings cannot be dated.' % (-LH_S, -LH_E),
             '政权全期：自继底但王国之后底但之利赫扬诸王（约前%d年）起，统治泰马，底但之米奈聚居地，至王国自记载中消失（约前%d年）止；其诸王无法系年。' % (-LH_S, -LH_E))],
          'enwiki;' + LEI, TAG[0] + 'S184 C093 added')

# --- Dilmun (C020; D5)
if A5:
    DL_EN = ('S184 C020 (S191 D5 a). The Early Dilmun state on Bahrain, with Failaka, at Qal\'at al-Bahrain (City II), the Barbar temple and the royal cemetery of A\'ali. Laursen dates its '
             'Amorite royal dynasty from the first monumental royal tombs (c. 2000–1900 BCE) until it "lost its grip on power c. 1700 BC"; texts from Isin record royal gifts to an independent '
             'king of Dilmun, and Dilmun\'s envoys appear in the Mari letters. Span c. 2000–1700 BCE, disputed. Inscribed stone vessels from Royal Mound 8 name its occupant Yagli-El, '
             '"servant of Inzak of Agarum", son of King Rimum (known also from the Durand stone): two successive rulers named in records of their time; Sumu-lel and Samu\'a are known from seals. '
             'Later Dilmun was ruled by the Sealand dynasty (c. 1500) and the Kassites; its kings of the Assyrian period (Uperi, 709; Hundaru) are not treated here. '
             + T_A[0] + 'the A\'ali and Durand inscriptions and the Isin and Mari texts.')
    DL_ZH = ('S184 C020（S191 D5 a）。巴林（兼法伊拉卡）之早期迪尔蒙国家，中心在巴林堡（第二城），有巴尔巴尔神庙与阿阿里王陵区。劳森定其亚摩利王朝始于最早之宏伟王陵（约前2000—前1900年），'
             '至“约前1700年失去权柄”；伊辛文书载赠予迪尔蒙独立之王之王家礼物，马里书信见迪尔蒙使节。约前2000—前1700年，有争议。8号王陵出土之铭文石器称墓主亚格利-埃勒为'
             '“阿加鲁姆之因扎克之仆”，鲁穆王之子（鲁穆亦见于杜朗石）：同时代记载所载相继两王；苏穆-勒勒与萨穆阿见于印章。其后迪尔蒙为海国王朝（约前1500年）与加喜特人所统治；'
             '亚述时代之王（乌佩里，前709年；洪达鲁）此处不论。' + T_A[1] + '阿阿里与杜朗铭文及伊辛、马里文书。')
    DIL = add('dil', {'evidence_tier': 'A', 'present_day_codes': 'BHR;KWT', 'name_en': 'Dilmun', 'name_zh': '迪尔蒙', 'enwiki': 'Dilmun', 'wikidata': 'Q748846', 'founder_en': '', 'founder_zh': ''},
              [SP(-2000, -1700, 'enwiki;' + LAU + ';' + BMC, DL_EN, DL_ZH, cert='disputed')],
              [P(-2000, -1700, 'Early Dilmun', '早期迪尔蒙',
                 'The whole polity: from the first royal tombs at A\'ali and the walled town of Qal\'at al-Bahrain (c. 2000 BCE), the Gulf trade between Mesopotamia and Meluhha, until the Amorite dynasty lost power (c. 1700 BCE); no datable turning point divides it.',
                 '政权全期：自阿阿里最早之王陵与巴林堡城（约前2000年）起，美索不达米亚与梅卢哈之间之海湾贸易，至亚摩利王朝失权（约前1700年）止；其间无可系年之转折。')],
              'enwiki;' + LAU, TAG[0] + 'S184 C020 added (S191 D5 a)')
else:
    DIL = None

for pid, typ, en, zh, s, e, nen, nzh in [
        (MAN, 'alternative', 'Minaean kingdom', '米奈王国', '', '', 'After its people, the Minaeans of the Greek and Roman writers', '依其民名，即希腊罗马作者所称之米奈人'),
        (QAT, 'alternative', 'Kattabania', '卡塔巴尼亚', '', '', 'Strabo\'s name (Pliny: the Gebbanitae)', '斯特拉波之称（普林尼：盖巴尼泰人）'),
        (HAD, 'alternative', 'Chatramotitis', '查特拉莫提提斯', '', '', 'Strabo\'s name; Hazarmaveth in the Table of Nations', '斯特拉波之称；《列国表》作哈萨玛非'),
        (LIH, 'alternative', 'Dadan', '底但', '', '', 'After its capital (biblical Dedan); the earlier phase in older usage', '依其都城（圣经之底但）；旧说指早期阶段'),
        (SAB, 'official', 'Saba', '萨巴', '', '', 'The native name (Sabaic Sbʾ)', '本名（示巴语Sbʾ）'),
        (HIM, 'official', 'Saba and dhu-Raydan', '萨巴与祖莱丹', -25, 275, 'The royal title of the Himyarite kings', '希木叶尔诸王之王号'),
        (HIM, 'official', 'Saba, dhu-Raydan, Hadramawt and Yamnat', '萨巴、祖莱丹、哈德拉毛与亚姆纳特', 296, 525, 'The royal title from Shammar Yuhar\'ish ("and their Arabs on the plateau and the coast" from Abikarib As\'ad)', '沙马尔·尤哈尔伊什以来之王号（阿比卡里卜·阿萨德起加“及其高原与海岸之阿拉伯人”）'),
        (NAB, 'official', 'Nabatu', '纳巴图', '', '', 'The native name (Nabataean Aramaic nbṭw)', '本名（纳巴泰阿拉姆语nbṭw）')] + (
        [(SB2, 'official', 'Saba and dhu-Raydan', '萨巴与祖莱丹', '', '', 'The royal title claimed by the Sabaean kings of the revival', '复兴之萨巴诸王所称之王号')] if A1 else []):
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Saba (P00083; D1)
SB_E = -25 if A1 else 275
SB_EN = ('the kingdom of Saba (Sheba) at Marib and Sirwah, with the god Almaqah. Starts in the 8th century BCE, when the first stone inscriptions and the title mukarrib appear '
         '(the formative phase and Kitchen\'s c. 1200 BCE are not followed); its mukarrib Yitha\'amar Watar (Itamra) sent gifts to Sargon II (715). Under the long chronology, '
         'now widely accepted (Nebes 2017), Karib\'il Watar bin Dhamar\'ali (Karibilu, Sennacherib, c. 685) conquered Awsan, Nashshan and the Jawf and brought Qataban and Hadramawt '
         'into the Sabaean state (RES 3945–3946). From the 5th century Saba was reduced to Marib and Sirwah as Qataban, Hadramawt and Ma\'in rose; Rome\'s expedition under Aelius '
         'Gallus besieged Marib (25/24 BCE). ' + (
         'Ends c. 25 BCE, when Himyar conquered Saba for the first time (enwiki "Himyar"; Arbach et al. put the Himyarite takeover in the 1st century CE; disputed); the revival under '
         'the highland princes (c. 120–275) is a second polity (S191 D1 a). ' if A1 else
         'From c. 25 BCE the Himyarite kings of dhu-Raydan ruled Saba as "kings of Saba and dhu-Raydan" (a dependency phase); princes of the highland tribes revived the kingdom c. 120 '
         'and held it until Shammar Yuhar\'ish of Himyar took Marib (c. 275 CE) (S191 D1 b: one polity). ') + (
         'Only Yitha\'amar Watar (715) and Karib\'il Watar (c. 685) are entered for the first kingdom: the list\'s dates for the kings after them (620 BCE onwards) are the short chronology and '
         'no other king can be tied to a known year (S191 D2 a). ' if A2 else
         'The rows dated by enwiki\'s list (620 BCE onwards) are kept as disputed; they follow the short chronology, 60–100 years lower than the Assyrian synchronisms (S191 D2 b). ') +
         T_A[0] + 'the Sabaic inscriptions (6,500 of the 12,000 Old South Arabian texts) and the Assyrian records of 715 and c. 685.')
SB_ZH = ('马里卜与西尔瓦赫之萨巴（示巴）王国，奉阿勒马卡神。以前8世纪最早之石刻铭文与穆卡里布称号出现为始（不取形成期及基钦约前1200年说）；其穆卡里布伊萨阿马尔·瓦塔尔（伊塔姆拉）向萨尔贡二世献礼（前715年）。'
         '依今已普遍接受之长年代学（内贝斯2017），卡里布伊勒·瓦塔尔本达马尔阿里（卡里比卢，辛那赫里布，约前685年）征服奥桑、纳尚与焦夫，并将盖特班与哈德拉毛纳入萨巴国家（RES 3945—3946）。'
         '前5世纪起，随盖特班、哈德拉毛与马因之兴，萨巴缩至马里卜与西尔瓦赫；罗马埃利乌斯·加卢斯之远征围马里卜（前25/24年）。' + (
         '约前25年希木叶尔首次征服萨巴而终（英文维基“希木叶尔”；阿尔巴赫等置希木叶尔之接管于公元1世纪；有争议）；高地王侯之复兴（约120—275年）为第二个政权（S191 D1 a）。' if A1 else
         '约前25年起希木叶尔之祖莱丹诸王以“萨巴与祖莱丹之王”统治萨巴（依附阶段）；约120年高地部落王侯复兴王国，至希木叶尔之沙马尔·尤哈尔伊什取马里卜（约275年）（S191 D1 b：一个政权）。') + (
         '第一王国仅列伊萨阿马尔·瓦塔尔（前715年）与卡里布伊勒·瓦塔尔（约前685年）：列表所载其后诸王之年代（前620年起）属短年代学，其他诸王无一可系于确知之年（S191 D2 a）。' if A2 else
         '依英文维基列表纪年之诸行（前620年起）保留并标为有争议；其属短年代学，较亚述同步纪年低60—100年（S191 D2 b）。') +
         T_A[1] + '示巴语铭文（古南阿拉伯一万二千篇中六千五百篇）与前715、约前685年之亚述记载。')
d.set_polity(SAB, enwiki='Sheba', wikidata='Q216068', founder_en='', founder_zh='', source=W + ';' + NEB)
SPN(SAB, 1, 'enwiki;' + NEB + ';' + POT + (';' + ARB), SB_EN[0].upper() + SB_EN[1:], SB_ZH, certainty='disputed', start=-800, end=SB_E, start_precision='century', end_precision='circa')
SB_PH = [P(-800, -685, 'Era of the mukarribs', '穆卡里布时代',
           'From the first Sabaic stone inscriptions (8th century BCE): the mukarribs of Saba, the alliance with Awsan, Yitha\'amar Watar\'s campaigns and gift to Sargon II (715), until the conquests of Karib\'il Watar (c. 685 BCE).',
           '自最早之示巴语石刻铭文（前8世纪）起：萨巴之穆卡里布，与奥桑结盟，伊萨阿马尔·瓦塔尔之征伐及向萨尔贡二世献礼（前715年），至卡里布伊勒·瓦塔尔之征服（约前685年）止。'),
         P(-685, -450, 'Sabaean hegemony', '萨巴霸权',
           'From Karib\'il Watar\'s conquests (c. 685 BCE): Awsan destroyed, the Jawf, Qataban and Hadramawt under Saba, the Awwam temple and the Marib dam completed, until Qataban and Hadramawt threw off Sabaean rule (c. 450 BCE); no datable turning point divides it.',
           '自卡里布伊勒·瓦塔尔之征服（约前685年）起：奥桑被灭，焦夫、盖特班与哈德拉毛归萨巴，阿瓦姆神庙与马里卜大坝建成，至盖特班与哈德拉毛摆脱萨巴统治（约前450年）止；其间无可系年之转折。'),
         P(-450, -110, 'Kings of Marib', '马里卜诸王',
           'From the independence of Qataban and Hadramawt (c. 450 BCE): Saba reduced to Marib and Sirwah, its rulers kings (malik), Ma\'in\'s caravan trade, until Himyar seceded from Qataban (c. 110 BCE); no datable turning point divides it.',
           '自盖特班与哈德拉毛独立（约前450年）起：萨巴缩至马里卜与西尔瓦赫，其君称王（马利克），马因商队贸易兴盛，至希木叶尔脱离盖特班（约前110年）止；其间无可系年之转折。'),
         P(-110, -25, 'Saba and the rise of Himyar', '萨巴与希木叶尔之兴起',
           'From the secession of Himyar (c. 110 BCE): rival houses in Marib, the Roman expedition of Aelius Gallus against Marib (26–24 BCE), until Himyar conquered Saba (c. 25 BCE).',
           '自希木叶尔分离（约前110年）起：马里卜诸家争立，罗马埃利乌斯·加卢斯远征马里卜（前26—前24年），至希木叶尔征服萨巴（约前25年）止。')]
if not A1:
    SB_PH += [P(-25, S2_S, 'Under the kings of dhu-Raydan', '祖莱丹诸王治下',
                'From the Himyarite conquest (c. 25 BCE): the Himyarite kings Karib\'il Watar Yuhan\'im and \'Amdan Bayyin rule Saba as "kings of Saba and dhu-Raydan", until Ilisharah Yahdub revived the kingdom (c. 120 CE); a dependency phase.',
                '自希木叶尔征服（约前25年）起：希木叶尔之卡里布伊勒·瓦塔尔·尤汉伊姆与阿姆丹·拜因以“萨巴与祖莱丹之王”统治萨巴，至伊利沙拉赫·亚赫杜卜复兴王国（约120年）止；依附阶段。')] + S2_PH
rp(SAB, SB_PH, src='enwiki;' + NEB)

# Qedar (P00069; D4)
QD_E = -644 if A4 else -400
QD_EN = ('the confederation of the Arabs of Qedar with its seat at Dumah (Adummatu, Dumat al-Jandal), ruled by queens and kings named in the Assyrian annals. Starts in 738 BCE, when '
         '"Zabibe, queen of the Qidri and the Aribi" paid tribute to Tiglath-Pileser III (Gindibu\'s Arabs at Qarqar, 853, are not tied to Qedar). Samsi was defeated in 733 and paid '
         'tribute to Sargon II (715); Yatie sent troops to Merodach-baladan (703); Sennacherib defeated Hazael and the queen-priestess Te\'elhunu c. 690, took the gods of Dumah and deported '
         'Te\'elhunu. Hazael remained king under heavy tribute; Esarhaddon returned the gods and sent Tabua, Te\'elhunu\'s kinswoman raised at his court, as queen; Yauta son of Hazael '
         'succeeded with Esarhaddon\'s consent (investiture), rebelled with Shamash-shum-ukin (652–648), and Ashurbanipal\'s Arabian campaigns crushed Abiyate and Uaite\'. ' + (
         'Ends c. 644 BCE with Ashurbanipal\'s war (S191 D4 a). The Qedar of the Neo-Babylonian and Persian periods (Nebuchadnezzar\'s raid of 599; Geshem and his son Qainu, "king of Qedar" '
         'on the Tell el-Maskhuta bowl, c. 400) is recorded separately. ' if A4 else
         'Continues to c. 400 BCE (S191 D4 b): no ruler is named between Abiyate and Geshem (Nebuchadnezzar\'s raid of 599; Nabonidus in Tayma), and Qainu son of Geshem, "king of Qedar" '
         'on the Tell el-Maskhuta bowl (c. 400), is the last. ') + T_A[0] + 'the Assyrian royal annals and letters.')
QD_ZH = ('以杜马（阿杜马图，杜马特詹达勒）为驻地之基达尔阿拉伯人联盟，由亚述年代记所载之女王与王统治。以前738年为始：是年“基德里与阿里比女王扎比贝”向提格拉-帕拉萨尔三世纳贡（前853年卡尔卡尔之金迪布之阿拉伯人未与基达尔相连）。'
         '萨姆西前733年战败，向萨尔贡二世纳贡（前715年）；亚提耶遣兵援米罗达-巴拉但（前703年）；约前690年辛那赫里布败哈扎伊勒与女王兼女祭司特尔胡努，取杜马诸神，迁特尔胡努。'
         '哈扎伊勒在重贡下仍为王；以撒哈顿归还诸神，遣在其宫中长大之特尔胡努亲族塔布阿为女王；哈扎伊勒之子亚乌塔经以撒哈顿同意继位（属册封），随沙马什-舒姆-乌金起事（前652—前648年），亚述巴尼拔之阿拉伯征伐击溃阿比亚特与乌艾特。' + (
         '约前644年以亚述巴尼拔之战而终（S191 D4 a）。新巴比伦与波斯时代之基达尔（前599年尼布甲尼撒之袭击；基善及其子卡伊努，塔勒马斯胡塔银碗称“基达尔王”，约前400年）另行记录。' if A4 else
         '延续至约前400年（S191 D4 b）：阿比亚特与基善之间无王见名（前599年尼布甲尼撒之袭击；那波尼德居泰马），塔勒马斯胡塔银碗称“基达尔王”之基善之子卡伊努（约前400年）为末王。') + T_A[1] + '亚述王室年代记与书信。')
d.set_polity(QED, enwiki='Qedarites', wikidata='Q2287491', founder_en='', founder_zh='', source=W + ';' + LQD)
SPN(QED, 1, 'enwiki;' + LQD + ';' + CLF, QD_EN[0].upper() + QD_EN[1:], QD_ZH, certainty='probable', start=-738, end=QD_E, start_precision='', end_precision='circa')
QD_PH = [P(-738, -690, 'Queens of the Arabs', '阿拉伯女王',
           'From Zabibe\'s tribute to Tiglath-Pileser III (738 BCE): the queens Samsi (defeated 733, tribute 715), Yatie (troops for Babylon, 703) and Te\'elhunu, until Sennacherib\'s campaign against Te\'elhunu and Hazael (c. 690 BCE).',
           '自扎比贝向提格拉-帕拉萨尔三世纳贡（前738年）起：女王萨姆西（前733年战败，前715年纳贡）、亚提耶（前703年援巴比伦）与特尔胡努，至辛那赫里布征特尔胡努与哈扎伊勒（约前690年）止。'),
         P(-690, -644, 'Kings of Qedar', '基达尔诸王',
           'From Sennacherib\'s campaign to Dumah (c. 690 BCE): Hazael, Tabua and Yauta as Assyrian tributaries, the revolt with Shamash-shum-ukin (652–648), until Ashurbanipal\'s Arabian war (c. 644 BCE).',
           '自辛那赫里布征杜马（约前690年）起：哈扎伊勒、塔布阿与亚乌塔为亚述纳贡者，随沙马什-舒姆-乌金起事（前652—前648年），至亚述巴尼拔之阿拉伯战争（约前644年）止。')]
if not A4:
    QD_PH += [P(-644, -445, 'Without named rulers', '无王见名',
                'From Ashurbanipal\'s Arabian war (c. 644 BCE): Qedar known only from Nebuchadnezzar\'s raid (599) and the prophets, until Geshem appears (445 BCE).',
                '自亚述巴尼拔之阿拉伯战争（约前644年）起：基达尔仅见于尼布甲尼撒之袭击（前599年）与先知书，至基善出现（前445年）止。'),
              P(-445, -400, 'Geshem and Qainu', '基善与卡伊努',
                'From Geshem the Arab (445 BCE, Nehemiah): Qedar over the Negev and Sinai under the Persians, until Qainu son of Geshem, king of Qedar (c. 400 BCE).',
                '自阿拉伯人基善（前445年，尼希米记）起：波斯时代基达尔统辖内盖夫与西奈，至基善之子基达尔王卡伊努（约前400年）止。')]
rp(QED, QD_PH, src='enwiki;' + LQD)

# Himyar (P00135)
HM_EN = ('the kingdom of Himyar in the southern highlands, its royal palace Raydan at Zafar, its kings first "of dhu-Raydan", then "of Saba and dhu-Raydan". Starts c. 110 BCE, when '
         'Himyar seceded from Qataban and adopted its own era (the Himyarite era, 110 BCE; Robin, Schiettecatte); Shammar dhu-Raydan is its first known king (mid-1st century BCE). It '
         'conquered Saba c. 25 BCE and ruled it for about a century and a half (Karib\'il Watar Yuhan\'im, the Charibael of the Periplus, c. 40–70; \'Amdan Bayyin, c. 100–120), lost it to '
         'the highland princes c. 120, fought them for Marib (Dhamar\'ali Yuhabirr, c. 135–175) and shared Qataban with Hadramawt (c. 175). Shammar Yuhar\'ish took Marib (c. 275) and '
         'Hadramawt (c. 296) and united South Arabia; from c. 380 the kings adopted Judaism and from c. 440 ruled Ma\'add in central Arabia through the kings of Kinda. Christian kings '
         'ruled from c. 500 (Marthad\'ilan Yanuf; Ma\'dikarib Ya\'fur, set up by Aksum in 519); Yusuf As\'ar Yath\'ar (Dhu Nuwas) seized power in 522 and massacred the Christians of '
         'Najran (523). Ends in 525 CE with Kaleb of Aksum\'s invasion and Yusuf\'s death (Nebes: "the great Ethiopian counteroffensive of 525"; Robin also proposes 531; probable). '
         'Kaleb set the Himyarite Sumyafa Ashwa on the throne (recorded i5_v1), whom Abraha deposed (P01399). Reigns after Robin\'s dated inscriptions and coins. '
         + T_A[0] + 'inscriptions dated by the Himyarite era, coins, Greek and Syriac sources.')
HM_ZH = ('南部高地之希木叶尔王国，王宫莱丹在采法尔，其王先称“祖莱丹之王”，后称“萨巴与祖莱丹之王”。以约前110年为始：是年希木叶尔脱离盖特班，自立纪年（希木叶尔纪年，前110年；罗班、希耶特卡特）；'
         '沙马尔·祖莱丹为首位已知之王（前1世纪中）。约前25年征服萨巴，统治约一个半世纪（卡里布伊勒·瓦塔尔·尤汉伊姆，即《厄立特里亚海周航记》之查里巴埃尔，约40—70年；阿姆丹·拜因，约100—120年），'
         '约120年为高地王侯所夺，与之争夺马里卜（达马尔阿里·尤哈比尔，约135—175年），并与哈德拉毛瓜分盖特班（约175年）。沙马尔·尤哈尔伊什取马里卜（约275年）与哈德拉毛（约296年），统一南阿拉伯；'
         '约380年起诸王奉犹太教，约440年起借金达诸王统治阿拉伯中部之马阿德。约500年起基督徒国王统治（马尔萨德伊兰·亚努夫；519年阿克苏姆所立之马迪卡里卜·亚夫尔）；'
         '优素福·阿萨尔·亚斯阿尔（祖·努瓦斯）522年夺权，屠杀纳季兰之基督徒（523年）。525年阿克苏姆之卡莱布入侵、优素福身死而终（内贝斯：“525年埃塞俄比亚之大反攻”；罗班亦提出531年；可能）。'
         '卡莱布立希木叶尔人苏米亚法·阿什瓦为王（记为i5_v1），后为阿布拉哈所废（P01399）。在位年依罗班之有纪年铭文与钱币。' + T_A[1] + '以希木叶尔纪年纪年之铭文、钱币、希腊语与叙利亚语文献。')
d.set_polity(HIM, enwiki='Himyar', wikidata='Q289577', founder_en='Shammar dhu-Raydan', founder_zh='沙马尔·祖莱丹', source=W + ';' + SCH)
SPN(HIM, 1, 'enwiki;' + SCH + ';' + ROB + ';' + NJR, HM_EN[0].upper() + HM_EN[1:], HM_ZH, certainty='probable', start=-110, end=525, start_precision='circa', end_precision='')
rp(HIM, [P(-110, -25, 'Kings of dhu-Raydan', '祖莱丹诸王',
           'From the secession from Qataban and the Himyarite era (c. 110 BCE): the kings of dhu-Raydan at Zafar, Shammar dhu-Raydan (mid-1st century BCE), until the conquest of Saba (c. 25 BCE).',
           '自脱离盖特班与希木叶尔纪年（约前110年）起：采法尔之祖莱丹诸王，沙马尔·祖莱丹（前1世纪中），至征服萨巴（约前25年）止。'),
         P(-25, 120, 'Kings of Saba and dhu-Raydan', '萨巴与祖莱丹之王',
           'From the conquest of Saba (c. 25 BCE): Karib\'il Watar Yuhan\'im (the Charibael of the Periplus) and \'Amdan Bayyin rule Saba, Himyar and the Azanian coast, until the Sabaean revival under Ilisharah Yahdub (c. 120).',
           '自征服萨巴（约前25年）起：卡里布伊勒·瓦塔尔·尤汉伊姆（《周航记》之查里巴埃尔）与阿姆丹·拜因统治萨巴、希木叶尔与阿扎尼亚海岸，至伊利沙拉赫·亚赫杜卜复兴萨巴（约120年）止。'),
         P(120, 175, 'War with the Sabaean revival', '与复兴之萨巴交战',
           'From the Sabaean revival (c. 120): Himyar loses Saba, Dhamar\'ali Yuhabirr takes Marib and repairs its dam (c. 159), until Himyar and Hadramawt divide Qataban (c. 175).',
           '自萨巴复兴（约120年）起：希木叶尔失萨巴，达马尔阿里·尤哈比尔取马里卜并修其大坝（约159年），至希木叶尔与哈德拉毛瓜分盖特班（约175年）止。'),
         P(175, 275, 'Himyar and Qataban', '希木叶尔与盖特班',
           'From the partition of Qataban (c. 175): Tha\'ran Ya\'ub Yuhan\'im and the wars with the Hamdanid and Guratid kings of Saba and with Aksum, until Shammar Yuhar\'ish took Marib (c. 275).',
           '自瓜分盖特班（约175年）起：塔兰·亚乌卜·尤汉伊姆，与萨巴之哈姆丹、古拉特诸王及阿克苏姆交战，至沙马尔·尤哈尔伊什取马里卜（约275年）止。'),
         P(275, 380, 'Unification of South Arabia', '统一南阿拉伯',
           'From Shammar Yuhar\'ish\'s capture of Marib (c. 275): Hadramawt annexed (c. 296), embassies to Ctesiphon and Rome, campaigns into central Arabia (c. 340–360), until the adoption of Judaism (c. 380).',
           '自沙马尔·尤哈尔伊什取马里卜（约275年）起：并吞哈德拉毛（约296年），遣使泰西封与罗马，征伐阿拉伯中部（约340—360年），至奉犹太教（约380年）止。'),
         P(380, 500, 'Jewish monarchy', '犹太君主国',
           'From the adoption of Judaism under Malkikarib Yuha\'min (c. 380): Abikarib As\'ad\'s long reign, the annexation of Ma\'add (c. 440), the Kindite kings, until Christian kings came to the throne (c. 500).',
           '自马尔基卡里卜·尤哈明奉犹太教（约380年）起：阿比卡里卜·阿萨德之长期统治，并吞马阿德（约440年），金达诸王，至基督徒国王即位（约500年）止。'),
         P(500, 522, 'Christian kings', '基督徒诸王',
           'From the Christian king Marthad\'ilan Yanuf (c. 500): ties with Aksum and Byzantium, Ma\'dikarib Ya\'fur set up by Aksum (519), until Yusuf As\'ar Yath\'ar seized power (522).',
           '自基督徒国王马尔萨德伊兰·亚努夫（约500年）起：与阿克苏姆及拜占庭之联系，阿克苏姆所立之马迪卡里卜·亚夫尔（519年），至优素福·阿萨尔·亚斯阿尔夺权（522年）止。'),
         P(522, 525, 'Yusuf As\'ar Yath\'ar', '优素福·阿萨尔·亚斯阿尔',
           'Short phase: from Yusuf As\'ar Yath\'ar (Dhu Nuwas) seizing power and massacring the Aksumite garrison at Zafar (522), the massacre of Najran (523), until Kaleb of Aksum\'s invasion and his death (525).',
           '短阶段：自优素福·阿萨尔·亚斯阿尔（祖·努瓦斯）夺权、屠杀采法尔之阿克苏姆驻军（522年）起，纳季兰屠杀（523年），至阿克苏姆之卡莱布入侵、优素福身死（525年）止。')],
   src='enwiki;' + ROB)

# Kinda (P00195)
KN_EN = ('the kingdom of the Hujrid house of Kinda (Banu Akil al-Murar) over the nomadic tribes of Ma\'add in Najd and the Yamama, the first known nomadic Arab monarchy. Starts c. 450: '
         'Himyar annexed Ma\'add under Abikarib As\'ad and his son Hassan Yuha\'min (Ry 509; "by around 440" in enwiki) and set Hujr, "king of Kinda" in a South Arabian inscription, over its '
         'tribes, at their request in Arabic tradition: a patron-founded state, counted from its foundation (S176 R5 reading), with Himyar as its overlord. His sons \'Amr al-Maqsur (Najd) '
         'and Mu\'awiya al-Jawn (the Yamama) are known only from Arabic tradition and are not entered. Al-Harith ibn \'Amr (Arethas), the first Kindite king in Byzantine sources, made '
         'Kinda a Byzantine federate (502), held al-Hira for a time under Kavad I, and divided the tribes among his four sons; he was killed by al-Mundhir III of al-Hira in 528. '
         'Ends in 528, when the kingdom broke into his sons\' warring domains (enwiki: c. 550, when the Kinda returned to Hadramawt). The earlier "kings of Kinda and Qahtan" of '
         'Qaryat al-Faw (3rd century) are not treated. ' + T_A[0] + 'Ry 509 and Byzantine historians (Theophanes, Procopius, Nonnosus).')
KN_ZH = ('金达之胡吉尔家（阿基勒·穆拉尔家）统治纳季德与叶麻麦之马阿德游牧部落之王国，为已知最早之阿拉伯游牧君主国。以约450年为始：希木叶尔于阿比卡里卜·阿萨德及其子哈桑·尤哈明时并吞马阿德（Ry 509；英文维基作“约440年”），'
         '立南阿拉伯铭文称“金达之王”之胡吉尔统其诸部，阿拉伯传统谓应诸部之请：属扶植国家，自建立起计（S176 R5解读），以希木叶尔为宗主。其子阿姆尔·马克苏尔（纳季德）与穆阿维叶·焦恩（叶麻麦）仅见于阿拉伯传统，不列。'
         '哈里斯·本·阿姆尔（阿雷塔斯）为拜占庭文献首见之金达王，使金达成为拜占庭同盟者（502年），卡瓦德一世时一度据希拉，并将诸部分予四子；528年为希拉之蒙齐尔三世所杀。'
         '528年王国裂为其诸子相争之领地而终（英文维基：约550年，金达人返哈德拉毛）。法乌之早期“金达与盖赫坦之王”（3世纪）不在此论。' + T_A[1] + 'Ry 509与拜占庭史家（狄奥法内斯、普罗科匹厄斯、农诺索斯）。')
d.set_polity(KIN, enwiki='Kingdom of Kinda', wikidata='Q605292', founder_en='Hujr Akil al-Murar', founder_zh='胡吉尔·阿基勒·穆拉尔', source=W + ';' + ROI)
SPN(KIN, 1, 'enwiki;' + ROI, KN_EN[0].upper() + KN_EN[1:], KN_ZH, certainty='disputed', start=450, end=528, start_precision='circa', end_precision='')
rp(KIN, [P(450, 502, 'Hujr and his sons', '胡吉尔及其诸子',
           'From Hujr\'s installation over Ma\'add after Himyar annexed it (c. 450): peace under Hujr, the revolt of the Rabi\'a tribes against \'Amr, until al-Harith\'s treaty with Byzantium (502).',
           '自希木叶尔并吞马阿德后立胡吉尔统之（约450年）起：胡吉尔时之安定，拉比阿诸部反阿姆尔，至哈里斯与拜占庭立约（502年）止。'),
         P(502, 528, 'Al-Harith ibn \'Amr', '哈里斯·本·阿姆尔',
           'From al-Harith\'s treaty with Byzantium (502): Kinda as a federate, the seizure of al-Hira under Kavad I, the tribes divided among his four sons, until al-Harith was killed (528).',
           '自哈里斯与拜占庭立约（502年）起：金达为同盟者，卡瓦德一世时夺希拉，诸部分予其四子，至哈里斯被杀（528年）止。')],
   src='enwiki;' + ROI)

# Abraha (P01399)
AB_EN = ('the kingdom of Himyar under Abraha, an Aksumite commander, and his sons. Kaleb of Aksum did not annex Himyar after 525 but set on its throne the Himyarite prince Sumyafa Ashwa '
         '(recorded i5_v1). Starts c. 535, when Abraha, with Aksumite soldiers who wished to settle in Arabia, deposed Sumyafa Ashwa and made himself king (Procopius); he withstood two '
         'armies sent by Kaleb and later paid tribute to Kaleb\'s successor while keeping his own succession, army and revenue. His dated inscriptions (the Marib dam and the conference of '
         'envoys from Aksum, Persia, Byzantium, al-Hira and the Ghassanids, 548; the campaign to Halaban, 552) show him styled "king of Saba, dhu-Raydan, Hadramawt, Yamnat and their Arabs" '
         'with Aksumite customs and a Christian creed. His sons Yaksum and Masruq succeeded; Ma\'dikarib (Sayf ibn Dhi Yazan) brought in the Sasanian general Wahrez, who took Sanaa. '
         'Ends c. 572 (Persian conquest; 570–575 in the sources, disputed). The Sasanian-installed kings after it are recorded i5_v1. '
         + T_A[0] + 'Abraha\'s own dated inscriptions and Procopius.')
AB_ZH = ('阿克苏姆将领阿布拉哈及其诸子治下之希木叶尔王国。525年后阿克苏姆之卡莱布未吞并希木叶尔，而立希木叶尔王子苏米亚法·阿什瓦为王（记为i5_v1）。'
         '约535年为始：阿布拉哈率欲留居阿拉伯之阿克苏姆士兵废苏米亚法·阿什瓦，自立为王（普罗科匹厄斯）；其击退卡莱布所遣两军，后向卡莱布之继承者纳贡，而保有自身之继承、军队与财政。'
         '其有纪年之铭文（马里卜大坝及阿克苏姆、波斯、拜占庭、希拉与加萨尼使节之会议，548年；哈拉班之役，552年）显示其自称“萨巴、祖莱丹、哈德拉毛、亚姆纳特及其阿拉伯人之王”，'
         '行阿克苏姆习俗，奉基督教信条。其子亚克苏姆与马斯鲁克相继；马迪卡里卜（赛义夫·本·祖叶岩）引萨珊将领瓦赫里兹，取萨那。约572年止（波斯征服；诸文献作570—575年，有争议）。其后萨珊所立诸王记为i5_v1。'
         + T_A[1] + '阿布拉哈本人有纪年之铭文与普罗科匹厄斯。')
d.set_polity(ABR, enwiki='Abraha', wikidata='', source=W + ';' + SEG)
SPN(ABR, 1, 'enwiki;' + SEG, AB_EN[0].upper() + AB_EN[1:], AB_ZH, certainty='disputed', start=535, end=572, start_precision='circa', end_precision='circa')
rp(ABR, [P(535, 548, 'Abraha\'s seizure of power', '阿布拉哈夺权',
           'From Abraha\'s deposition of Sumyafa Ashwa (c. 535): Kaleb\'s two armies defeated, a settlement with Aksum, until the revolt of Yazid, governor of Kinda, was put down and the Marib dam restored (548).',
           '自阿布拉哈废苏米亚法·阿什瓦（约535年）起：击败卡莱布之两军，与阿克苏姆达成协议，至平定金达总督叶齐德之乱、修复马里卜大坝（548年）止。'),
         P(548, 572, 'Abraha and his sons', '阿布拉哈及其诸子',
           'From the Marib dam restoration and the conference of envoys (548): the campaign to Halaban in central Arabia (552), the church of Sanaa, the reigns of Yaksum and Masruq, until the Sasanian conquest (c. 572).',
           '自修复马里卜大坝与使节会议（548年）起：征伐阿拉伯中部之哈拉班（552年），萨那教堂，亚克苏姆与马斯鲁克之统治，至萨珊征服（约572年）止。')],
   src='enwiki;' + SEG)

# Nabataea (P00126; D8)
NB_S = -169 if A8 else -248
NB_EN = ('the kingdom of the Nabataean Arabs with its capital at Petra, later also Hegra and Bosra, which controlled the incense routes from Hegra to Gaza and Damascus. ' + (
         'Starts c. 169 BCE with Aretas I, "tyrant of the Arabs" in 2 Maccabees 5:8 and the first named king (S49 rule 2; S191 D8 a); the Nabataeans who beat Antigonus I\'s armies (312) had no named '
         'king, and the Nabataean king in Posidippus\' epigram (248/247, his name restored as M[alichus]) and the anonymous coins are noted, not counted. ' if A8 else
         'Starts c. 248 BCE with the Nabataean king commanding the "Arab cavalry" in Posidippus\' epigram (248/247; his name restored as M[alichus]), the first attested ruler (S49 rule 2; S191 D8 b); '
         'Aretas I (2 Maccabees 5:8, 169) is the first named with certainty. ') +
         'Obodas I defeated Alexander Jannaeus (c. 90) and Aretas III defeated Antiochus XII (84) and held Damascus (85–71); Scaurus\'s expedition against Petra (62) made the kings Roman clients. '
         'Malichus I, Obodas III (with his minister Syllaeus, who took part in Aelius Gallus\'s expedition) and Aretas IV (9 BCE–40 CE) followed; Malichus II and Rabbel II (with the regent '
         'Shaqilath II) were the last. Ends in 106 CE, when Trajan\'s legate Cornelius Palma annexed the kingdom as Arabia Petraea after Rabbel II\'s death. Reigns after enwiki "List of Nabataean '
         'kings" checked against Livius. ' + T_A[0] + 'Nabataean inscriptions and coins, Diodorus, Strabo and Josephus.')
NB_ZH = ('以佩特拉为都（后兼有赫格拉与布斯拉）之纳巴泰阿拉伯人王国，控制自赫格拉至加沙与大马士革之乳香商路。' + (
         '以约前169年阿雷塔斯一世为始：《马加比二书》5:8称其为“阿拉伯人之僭主”，为首位见名之王（S49规则2；S191 D8 a）；前312年击败安提柯一世诸军之纳巴泰人无王名，'
         '波西迪波斯铭诗中之纳巴泰王（前248/247年，其名补读为马利库斯）与无名钱币记于注，不计。' if A8 else
         '以约前248年波西迪波斯铭诗中统率“阿拉伯骑兵”之纳巴泰王为始（前248/247年；其名补读为马利库斯），为首位有据之君（S49规则2；S191 D8 b）；阿雷塔斯一世（《马加比二书》5:8，前169年）为首位确知其名者。') +
         '奥博达斯一世败亚历山大·雅奈（约前90年），阿雷塔斯三世败安条克十二世（前84年）并据大马士革（前85—前71年）；斯考鲁斯征佩特拉（前62年）后诸王为罗马附庸。'
         '其后为马利库斯一世、奥博达斯三世（其大臣叙莱奥斯参与埃利乌斯·加卢斯之远征）与阿雷塔斯四世（前9—40年）；马利库斯二世与拉贝勒二世（摄政沙基拉特二世）为末代。'
         '106年拉贝勒二世死后，图拉真之使节科尔内利乌斯·帕尔马并其国为阿拉伯佩特拉行省而终。在位年依英文维基“纳巴泰诸王列表”，并与利维乌斯网核对。' + T_A[1] + '纳巴泰铭文与钱币、狄奥多罗斯、斯特拉波与约瑟夫斯。')
d.set_polity(NAB, enwiki='Nabataean Kingdom', wikidata='Q11029653', founder_en='Aretas I' if A8 else '', founder_zh='阿雷塔斯一世' if A8 else '', source=W + ';' + LNB)
SPN(NAB, 1, 'enwiki;' + LNB + ';' + ZNB, NB_EN[0].upper() + NB_EN[1:], NB_ZH, certainty='probable', start=NB_S, end=106, start_precision='circa', end_precision='')
NB_PH = ([] if A8 else [P(-248, -169, 'Early Nabataean kings', '早期纳巴泰诸王',
                          'From the Nabataean king of Posidippus\' epigram (c. 248 BCE): anonymous coins and the caravan trade between Ptolemies and Seleucids, until Aretas I (c. 169 BCE).',
                          '自波西迪波斯铭诗中之纳巴泰王（约前248年）起：无名钱币，托勒密与塞琉古之间之商队贸易，至阿雷塔斯一世（约前169年）止。')]) + [
         P(-169, -96, 'Aretas I and Aretas II', '阿雷塔斯一世与阿雷塔斯二世',
           'From Aretas I (c. 169 BCE): the kingdom grows on the incense trade between the Seleucids and the Hasmoneans, Aretas II\'s help to Gaza, until Obodas I\'s accession (96 BCE).',
           '自阿雷塔斯一世（约前169年）起：王国借塞琉古与哈斯蒙尼之间之乳香贸易而壮大，阿雷塔斯二世援加沙，至奥博达斯一世即位（前96年）止。'),
         P(-96, -62, 'Obodas I and Aretas III', '奥博达斯一世与阿雷塔斯三世',
           'From Obodas I\'s accession (96 BCE): victory over Alexander Jannaeus, Aretas III\'s defeat of Antiochus XII and rule of Damascus (85–71), until Scaurus\'s expedition against Petra (62 BCE).',
           '自奥博达斯一世即位（前96年）起：败亚历山大·雅奈，阿雷塔斯三世败安条克十二世并统治大马士革（前85—前71年），至斯考鲁斯征佩特拉（前62年）止。'),
         P(-62, 40, 'Kings under Roman patronage', '罗马保护下之诸王',
           'From Scaurus\'s expedition against Petra (62 BCE): Malichus I, Obodas III and Syllaeus, Aretas IV\'s long reign and the building of Petra and Hegra, until Malichus II\'s accession (40 CE).',
           '自斯考鲁斯征佩特拉（前62年）起：马利库斯一世、奥博达斯三世与叙莱奥斯，阿雷塔斯四世之长期统治与佩特拉、赫格拉之营建，至马利库斯二世即位（40年）止。'),
         P(40, 106, 'Malichus II and Rabbel II', '马利库斯二世与拉贝勒二世',
           'From Malichus II\'s accession (40): help to Rome in the Jewish War, Rabbel II and the regency of Shaqilath II, the weight shifting to Bosra, until the Roman annexation (106).',
           '自马利库斯二世即位（40年）起：犹太战争中助罗马，拉贝勒二世与沙基拉特二世之摄政，重心移向布斯拉，至罗马并吞（106年）止。')]
rp(NAB, NB_PH, src='enwiki;' + LNB)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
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
        assert row(rid)['polity_id'] == pid, (rid, pid)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def FL(pid, en, zh, y, x_en='', x_zh='', cert='disputed', src=W, alt_en='', alt_zh='', rid=None, title='title.king', role='monarch', y2=None, lst=('enwiki', '英文维基')):
    if y2 is not None:
        return R(pid, rid, en, zh, y, y2, sp='floruit', ep='floruit', cert=cert, x_en=x_en, x_zh=x_zh, src=src, alt_en=alt_en, alt_zh=alt_zh, title=title, role=role, lst=lst)
    return R(pid, rid, en, zh, y, '', sp='floruit', cert=cert, x_en=x_en, x_zh=x_zh, src=src, alt_en=alt_en, alt_zh=alt_zh, title=title, role=role, lst=lst)
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); DROP.add(rid)

# --- Saba (legacy; D2)
SL = 'enwiki;' + NEB + ';' + POT
FL(SAB, 'Yitha\'amar Watar', '伊萨阿马尔·瓦塔尔', -715, 'Itamra of Saba, who sent gifts to Sargon II (715); son of Yakrubmalik; his campaign report from Sirwah (Nebes 2016)',
   '萨巴之伊塔姆拉，向萨尔贡二世献礼（前715年）；亚克鲁布马利克之子；其西尔瓦赫战绩铭文（内贝斯2016）', cert='certain', src=SL, alt_en='Itamra', alt_zh='伊塔姆拉', title='title.mukarrib')
R(SAB, 'R001350', 'Karib\'il Watar', '卡里布伊勒·瓦塔尔', -685, '', title='title.mukarrib', sp='floruit', cert='probable', src=SL,
  x_en='fl. c. 685: son of Dhamar\'ali; Karibilu, king of Saba, whose gift Sennacherib recorded in the bit akiti foundation tablet (c. 683; Nebes: the identification "now widely accepted"); the conqueror of Awsan (RES 3945); the list\'s "Karib\'il Watar II, 620–600" is the short chronology',
  x_zh='约前685年在位：达马尔阿里之子；辛那赫里布阿基图神庙奠基碑（约前683年）所载献礼之萨巴王卡里比卢（内贝斯：此比定“今已普遍接受”）；奥桑之征服者（RES 3945）；列表之“卡里布伊勒·瓦塔尔二世，前620—前600年”属短年代学',
  alt_en='Karibilu', alt_zh='卡里比卢')
SAB_LIST = ['R%06d' % i for i in range(1351, 1375)]
for rid in SAB_LIST:
    r = row(rid)
    if A2:
        DEL(rid, f'{r["name_en"]} ({r["start"]}–{r["end"]}): dated only by enwiki\'s list, whose dates (620 BCE onwards) follow the short chronology, 60–100 years lower than the Assyrian synchronisms (715, c. 685); no attested year (A.2) (S191 D2 a)')
    else:
        R(SAB, rid, r['name_en'], r['name_zh'], int(r['start']), int(r['end']), cert='disputed', src=W,
          x_en='dates from the list (short chronology; 60–100 years lower than the Assyrian synchronisms of 715 and c. 685) (S191 D2 b)', x_zh='年代据列表（短年代学；较前715与约前685年之亚述同步纪年低60—100年）（S191 D2 b）')
for rid in ('R001375', 'R001376'):
    DEL(rid, f'{row(rid)["name_en"]}: a Himyarite king, already a row of Himyar (P00135) (duplicate)')
SB2P = SB2 if A1 else SAB
SS = 'enwiki;' + ARB + ';' + NEB2 + ';' + ROB
R(SB2P, None, 'Ilisharah Yahdub', '伊利沙拉赫·亚赫杜卜', 120, 130, cert='disputed', src='enwiki;' + ARB,
  x_en='c. 120–130 (enwiki, after Arbach et al.); prince of dhu-Shibam (Bakil), who rose against Himyar, Qataban and Hadramawt and took the title "king of Saba and dhu-Raydan" (CIH 140); the date is disputed',
  x_zh='约120—130年（英文维基，据阿尔巴赫等）；巴基勒之祖希巴姆王侯，起兵抗希木叶尔、盖特班与哈德拉毛，称“萨巴与祖莱丹之王”（CIH 140）；年代有争议',
  alt_en='Ilisharah Yahdub I', alt_zh='伊利沙拉赫·亚赫杜卜一世')
R(SB2P, None, '\'Alhan Nahfan', '阿尔汉·纳赫凡', '', 210, cert='disputed', src='enwiki;' + NEB2,
  x_en='Hamdanid king of the Hashid in the late 2nd century (Nebes); allied with Aksum; father of Sha\'irum Awtar; the start of his reign is not known', x_zh='2世纪末哈希德之哈姆丹王（内贝斯）；与阿克苏姆结盟；沙伊鲁姆·奥塔尔之父；即位之年不详')
R(SB2P, None, 'Sha\'irum Awtar', '沙伊鲁姆·奥塔尔', 210, 230, cert='probable', src='enwiki;' + NEB2,
  x_en='c. 210–230; son of \'Alhan Nahfan (Hashid, Hamdan); first third of the 3rd century (Nebes); sacked Shabwa, raided Qaryat al-Faw and fought Aksum', x_zh='约210—230年；阿尔汉·纳赫凡之子（哈希德，哈姆丹）；3世纪前三十余年（内贝斯）；攻破舍卜沃，袭法乌，与阿克苏姆交战',
  alt_en='Sha\'r Awtar', alt_zh='沙尔·奥塔尔')
R(SB2P, None, 'Ilisharah Yahdub II', '伊利沙拉赫·亚赫杜卜二世', 235, 255, cert='probable', src='enwiki;' + ROB,
  x_en='c. 235–255 (Robin); of Gurat, son of Fari\'um Yanhub, king of Saba and dhu-Raydan with his brother Ya\'zil Bayyin; their campaigns in J 576+577; embassies to al-Harith ibn Ka\'b of the Asd and to Malik of Kinda',
  x_zh='约235—255年（罗班）；古拉特人，法里乌姆·扬胡卜之子，与其弟亚兹勒·拜因同为萨巴与祖莱丹之王；其战绩见J 576+577；遣使至阿斯德之哈里斯·本·卡布与金达之马利克')
R(SB2P, None, 'Ya\'zil Bayyin', '亚兹勒·拜因', 235, 255, cert='probable', src='enwiki;' + ROB,
  x_en='c. 235–255 (Robin); co-king with his brother Ilisharah Yahdub II', x_zh='约235—255年（罗班）；与其兄伊利沙拉赫·亚赫杜卜二世共治')

# --- Ma'in, Hadramawt, Qataban, Awsan, Dilmun (new)
FL(QAT, 'Sumhuwatar', '苏姆胡瓦塔尔', -715, 'mukarrib of Qataban defeated by Yitha\'amar Watar of Saba and Awsan (the Sirwah inscription, Nebes); dated by Itamra\'s gift to Sargon II (715)',
   '盖特班之穆卡里布，为萨巴之伊萨阿马尔·瓦塔尔与奥桑所败（西尔瓦赫铭文，内贝斯）；据伊塔姆拉向萨尔贡二世献礼（前715年）系年', src='enwiki;' + NEB, title='title.mukarrib')
FL(QAT, 'Waraw\'il', '瓦劳伊勒', -685, 'mukarrib of Qataban, vassal of Karib\'il Watar (RES 3945); dated by the Sennacherib synchronism (c. 685)', '盖特班之穆卡里布，卡里布伊勒·瓦塔尔之附庸（RES 3945）；据辛那赫里布同步纪年系年（约前685年）',
   src='enwiki;' + NEB, title='title.mukarrib')
FL(HAD, 'Yada\'il', '亚达伊勒', -685, 'king of Hadramawt, ally of Karib\'il Watar (RES 3945); dated by the Sennacherib synchronism (c. 685)', '哈德拉毛王，卡里布伊勒·瓦塔尔之盟友（RES 3945）；据辛那赫里布同步纪年系年（约前685年）', src='enwiki;' + NEB)
FL(HAD, 'Il\'azz Yalit', '伊勒阿兹·亚利特', 220, 'c. 220: the royal hunt and investiture at al-\'Uqla with two Palmyrene, two Chaldaean and two Indian envoys; enwiki numbers him II in its prose and I (contemporary of Sha\'irum Awtar) in its list',
   '约220年：于欧格拉举行王家狩猎与即位礼，有巴尔米拉、迦勒底与印度使节各二人；英文维基正文称其为二世，列表称一世（沙伊鲁姆·奥塔尔之同时代人）')
FL(AWS, 'Muratti\'', '穆拉提', -685, 'king of Awsan, defeated and his palace Miswar destroyed by Karib\'il Watar (RES 3945); dated by the Sennacherib synchronism (c. 685)', '奥桑王，为卡里布伊勒·瓦塔尔所败，其米斯瓦尔宫被毁（RES 3945）；据辛那赫里布同步纪年系年（约前685年）',
   src='enwiki;' + NEB + ';' + POT)
if A5:
    R(DIL, None, 'Rimum', '里穆姆', '', -1700, cert='disputed', src='enwiki;' + LAU + ';' + BMC,
      x_en='king of Dilmun, "servant of Inzak of Agarum" (the Durand stone); father and predecessor of Yagli-El (the A\'ali inscription); his years are not known', x_zh='迪尔蒙王，“阿加鲁姆之因扎克之仆”（杜朗石）；亚格利-埃勒之父与前任（阿阿里铭文）；其年不详',
      alt_en='Ri\'mum', alt_zh='里穆姆')
    FL(DIL, 'Yagli-El', '亚格利-埃勒', -1700, 'c. 1700 (the cuneiform signs; among the last kings buried at A\'ali); "Palace of Yagli-El, servant of Inzak, son of Rimum" on stone vessels from Royal Mound 8 (Laursen 2017)',
       '约前1700年（据楔形文字字体；为葬于阿阿里之末代诸王之一）；8号王陵石器铭“因扎克之仆、里穆姆之子亚格利-埃勒之宫”（劳森2017）', src='enwiki;' + LAU + ';' + BMC)

# --- Himyar (legacy, re-dated after Robin)
SH = 'enwiki;' + ROB
FL(HIM, 'Shammar dhu-Raydan', '沙马尔·祖莱丹', -30, 'c. 30 BCE (Robin, coins); mid-1st century BCE (Schiettecatte); the first known king of dhu-Raydan', '约前30年（罗班，钱币）；前1世纪中（希耶特卡特）；首位已知之祖莱丹王', src='enwiki;' + ROC + ';' + SCH)
R(HIM, None, 'Karib\'il Watar Yuhan\'im', '卡里布伊勒·瓦塔尔·尤汉伊姆', 40, 70, cert='probable', src='enwiki;' + ROC,
  x_en='c. 40–70 (Robin, coins); king of Saba and dhu-Raydan, probably the Charibael of the Periplus, "lawful king of the Homerites and the Sabaites" at Zafar', x_zh='约40—70年（罗班，钱币）；萨巴与祖莱丹之王，或即《周航记》中驻采法尔之“希木叶尔人与萨巴人之合法国王”查里巴埃尔',
  alt_en='Charibael', alt_zh='查里巴埃尔')
R(HIM, None, '\'Amdan Bayyin Yuhaqbid', '阿姆丹·拜因·尤哈克比德', 100, 120, cert='probable', src='enwiki;' + ROC,
  x_en='c. 100–120 (Robin, coins); held Saba at the beginning of the 2nd century', x_zh='约100—120年（罗班，钱币）；2世纪初据有萨巴')
R(HIM, 'R002928', 'Dhamar\'ali Yuhabirr', '达马尔阿里·尤哈比尔', 135, 175, cert='probable', src='enwiki;' + ROC + ';' + ARB,
  x_en='c. 135–175 (Robin, coins); first named in an inscription of 137; took Marib and repaired its dam (Arbach et al.)', x_zh='约135—175年（罗班，钱币）；首见于137年铭文；取马里卜并修其大坝（阿尔巴赫等）',
  alt_en='Dhamar Ali Yahbur', alt_zh='达马尔·阿里·亚胡布尔')
R(HIM, 'R002929', 'Shammar Yuhar\'ish', '沙马尔·尤哈尔伊什', 275, 312, cert='probable', src='enwiki;' + ROB,
  x_en='first named in 275, when he took Najran and Marib; "king of Saba, dhu-Raydan, Hadramawt and Yamnat" by 296–299; his last inscription is of 312', x_zh='首见于275年，是年取纳季兰与马里卜；296—299年已称“萨巴、祖莱丹、哈德拉毛与亚姆纳特之王”；其末篇铭文为312年',
  alt_en='Shammar Yahri\'sh', alt_zh='沙马尔·亚赫里什')
R(HIM, 'R002930', 'Dhamar\'ali Yuhabirr II', '达马尔阿里·尤哈比尔二世', 321, 324, cert='disputed', src=W, x_en='c. 321–324; founder of a new dynasty (enwiki after Robin 2012)', x_zh='约321—324年；新王朝之创立者（英文维基据罗班2012）',
  alt_en='Dhamar Ali Yahbur II', alt_zh='达马尔·阿里·亚胡布尔二世')
R(HIM, 'R002931', 'Tha\'ran Yuhan\'im', '塔兰·尤汉伊姆', 324, 375, cert='probable', src=W, x_en='c. 324–375 (enwiki after Robin 2012); the earliest monotheistic inscription comes from his reign (before 355, Robin)',
  x_zh='约324—375年（英文维基据罗班2012）；最早之一神教铭文出自其在位时（355年以前，罗班）', alt_en='Tharan Yuhanim', alt_zh='塔兰·尤哈尼姆')
R(HIM, 'R002932', 'Malkikarib Yuha\'min', '马尔基卡里卜·尤哈明', 375, 400, cert='probable', src=SH, x_en='c. 375–400; co-reigned with his son Abikarib in January 384 (Robin); adopted Judaism', x_zh='约375—400年；384年1月已与其子阿比卡里卜共治（罗班）；奉犹太教',
  alt_en='Malkikarib Yuhamin', alt_zh='马尔基卡里卜·尤哈明')
R(HIM, 'R002933', 'Abikarib As\'ad', '阿比卡里卜·阿萨德', 384, 440, cert='probable', src=SH,
  x_en='co-king with his father in January 384, still king in August 433 (Robin), died c. 440 (Robin); annexed Ma\'add (Ry 509, with his son Hassan)', x_zh='384年1月与其父共治，433年8月仍在位（罗班），约440年卒（罗班）；并吞马阿德（Ry 509，与其子哈桑）',
  alt_en='Abu Karib As\'ad', alt_zh='阿布·卡里卜·阿萨德')
R(HIM, 'R002934', 'Hassan Yuha\'min', '哈桑·尤哈明', 440, 450, cert='disputed', src='enwiki;' + ROI, x_en='c. 440–450; co-author of Ry 509 with his father; shared the kingship with his brother Shurihbi\'il Ya\'fur', x_zh='约440—450年；与其父共撰Ry 509；与其弟舒里赫比伊勒·亚夫尔共享王位')
R(HIM, 'R002935', 'Shurihbi\'il Ya\'fur', '舒里赫比伊勒·亚夫尔', 450, 465, cert='probable', src=SH, x_en='c. 450–465; his first dated inscription is of January 456 (Robin); repaired the Marib dam', x_zh='约450—465年；其最早有纪年之铭文为456年1月（罗班）；修马里卜大坝',
  alt_en='Sharhabil Yafar', alt_zh='沙尔哈比尔·亚法尔')
R(HIM, 'R002936', 'Shurihbi\'il Yakkuf', '舒里赫比伊勒·亚库夫', 465, 487, cert='probable', src='enwiki;' + ROI, x_en='c. 465–487 (Robin: c. 465–485; inscriptions of April 470 and December 487); a new dynasty', x_zh='约465—487年（罗班：约465—485年；有470年4月与487年12月之铭文）；新王朝',
  alt_en='Sharhabil Yakkuf', alt_zh='沙尔哈比尔·亚库夫')
R(HIM, 'R002937', 'Lahay\'at Yanuf', '拉海阿特·亚努夫', 487, 500, cert='disputed', src=W, x_en='son of Shurihbi\'il Yakkuf, co-king with his father and brothers; enwiki "Lakhni\'ah Yanuf" 480–502; not in Robin\'s numbered sequence', x_zh='舒里赫比伊勒·亚库夫之子，与其父兄共治；英文维基作“拉赫尼亚·亚努夫”480—502年；不在罗班之编号序列中',
  alt_en='Lakhni\'ah Yanuf', alt_zh='拉赫尼亚·亚努夫')
DEL('R002938', 'Marthad\'ilan Yu\'nim (502–504): enwiki\'s list and article disagree (502–504 and c. 480–502) and Robin\'s sequence has no such king between Shurihbi\'il Yakkuf and Marthad\'ilan Yanuf (S191)')
R(HIM, 'R002939', 'Marthad\'ilan Yanuf', '马尔萨德伊兰·亚努夫', 500, 515, cert='probable', src='enwiki;' + ROI, x_en='c. 500–515 (Robin); a Christian, in relations with Aksum', x_zh='约500—515年（罗班）；基督徒，与阿克苏姆有往来')
R(HIM, 'R002940', 'Ma\'dikarib Ya\'fur', '马迪卡里卜·亚夫尔', 519, 522, cert='probable', src='enwiki;' + ROI, x_en='519–522 (Robin); a Christian king set up by Aksum', x_zh='519—522年（罗班）；阿克苏姆所立之基督徒国王')
R(HIM, 'R002941', 'Yusuf As\'ar Yath\'ar', '优素福·阿萨尔·亚斯阿尔', 522, 525, cert='probable', src='enwiki;' + NJR,
  x_en='522–525: seized power after Ma\'dikarib\'s death and killed the Aksumite garrison; the massacre of Najran (523); killed in Kaleb\'s invasion (525; Robin also 531)', x_zh='522—525年：马迪卡里卜死后夺权，杀阿克苏姆驻军；纳季兰屠杀（523年）；死于卡莱布之入侵（525年；罗班亦作531年）',
  alt_en='Dhu Nuwas', alt_zh='祖·努瓦斯')

# --- Kinda (legacy)
FL(KIN, 'Hujr Akil al-Murar', '胡吉尔·阿基勒·穆拉尔', 450, 'c. 450: "king of Kinda" in a South Arabian inscription, set over Ma\'add after Himyar annexed it (Ry 509: Abikarib As\'ad and Hassan, before c. 440–450); grandfather of al-Harith',
   '约450年：南阿拉伯铭文称“金达之王”，希木叶尔并吞马阿德后立以统之（Ry 509：阿比卡里卜·阿萨德与哈桑，约440—450年以前）；哈里斯之祖父', src='enwiki;' + ROI)
R(KIN, 'R003838', 'Al-Harith ibn \'Amr', '哈里斯·本·阿姆尔', 502, 528, sp='circa', ep='', cert='probable', src=W,
  x_en='king before 502 (his sons\' raids led to the treaty with Byzantium, 502); Arethas of the Byzantine sources; held al-Hira under Kavad I; killed by al-Mundhir III (528)', x_zh='502年以前已为王（其子之劫掠导致502年与拜占庭立约）；拜占庭文献之阿雷塔斯；卡瓦德一世时据希拉；为蒙齐尔三世所杀（528年）',
  alt_en='Arethas', alt_zh='阿雷塔斯')

# --- Abraha (legacy)
R(ABR, 'R002943', 'Abraha', '阿布拉哈', 535, 570, cert='disputed', src='enwiki;' + SEG,
  x_en='c. 535 (deposed Sumyafa Ashwa) – c. 570; his dated inscriptions run from 548 to 552 (the 540s–550s, Gajda, Robin); his death is placed between 553 and 570', x_zh='约535年（废苏米亚法·阿什瓦）—约570年；其有纪年之铭文为548至552年（540—550年代，加伊达、罗班）；其卒年在553至570年之间')
R(ABR, 'R002944', 'Yaksum ibn Abraha', '亚克苏姆·本·阿布拉哈', 570, 571, cert='disputed', src=W, x_en='son of Abraha; no inscription known', x_zh='阿布拉哈之子；无铭文存世')
R(ABR, 'R002945', 'Masruq ibn Abraha', '马斯鲁克·本·阿布拉哈', 571, 572, cert='disputed', src=W, x_en='son of Abraha; killed when the Sasanian army of Wahrez took Sanaa', x_zh='阿布拉哈之子；萨珊瓦赫里兹之军取萨那时被杀')

# --- Qedar (legacy; D4)
SQ = 'enwiki;' + LQD + ';' + CLF
FL(QED, 'Zabibe', '扎比贝', -738, '"queen of the Qidri and the Aribi", tributary of Tiglath-Pileser III (738)', '“基德里与阿里比女王”，提格拉-帕拉萨尔三世之纳贡者（前738年）', cert='certain', src=SQ, rid='R001280', title='title.queen')
FL(QED, 'Samsi', '萨姆西', -733, 'queen of the Arabs, defeated by Tiglath-Pileser III (733) and named with Pharaoh and Itamra of Saba among Sargon II\'s tributaries (715)', '阿拉伯女王，为提格拉-帕拉萨尔三世所败（前733年），与法老及萨巴之伊塔姆拉同列萨尔贡二世之纳贡者（前715年）',
   cert='certain', src=SQ, rid='R001281', title='title.queen', y2=-715)
FL(QED, 'Yatie', '亚提耶', -703, 'queen of the Arabs, whose brother Basqanu led her troops for Merodach-baladan against Sennacherib (703)', '阿拉伯女王，其弟巴斯卡努率其兵援米罗达-巴拉但抗辛那赫里布（前703年）', cert='certain', src=SQ, rid='R001282', title='title.queen')
FL(QED, 'Te\'elhunu', '特尔胡努', -690, 'queen of the Arabs and priestess at Dumah, defeated with Hazael by Sennacherib (c. 690) and deported', '阿拉伯女王兼杜马女祭司，约前690年与哈扎伊勒同为辛那赫里布所败，被迁', cert='probable', src=SQ, rid='R001283', title='title.queen')
R(QED, 'R001284', 'Hazael', '哈扎伊勒', -690, -676, cert='probable', src=SQ, x_en='"king of Qedar" (Ashurbanipal), "king of the Arabs" (Esarhaddon); kept on the throne under heavy tribute after Sennacherib\'s campaign', x_zh='“基达尔王”（亚述巴尼拔），“阿拉伯王”（以撒哈顿）；辛那赫里布征伐后在重贡下保有王位',
  alt_en='Hazail', alt_zh='哈扎伊勒')
R(QED, 'R001285', 'Tabua', '塔布阿', -677, -676, title='title.queen', cert='disputed', src=SQ, x_en='Te\'elhunu\'s kinswoman, raised at the Assyrian court and sent by Esarhaddon to Dumah as queen beside Hazael (a princess of the house: investiture)', x_zh='特尔胡努之亲族，在亚述宫中长大，以撒哈顿遣至杜马与哈扎伊勒并为女王（本家公主：属册封）')
R(QED, 'R001286', 'Yauta', '亚乌塔', -676, -652, cert='probable', src=SQ, x_en='son of Hazael, confirmed by Esarhaddon at a raised tribute; joined Shamash-shum-ukin\'s revolt (652) and fled', x_zh='哈扎伊勒之子，以撒哈顿以增贡确认其位；加入沙马什-舒姆-乌金之起事（前652年）后出逃',
  alt_en='Uaite\'', alt_zh='乌艾特')
FL(QED, 'Ammuladi', '阿穆拉迪', -650, '"king of Qedar", defeated by Kamashaltu of Moab and sent to Ashurbanipal (c. 650)', '“基达尔王”，为摩押之卡马沙尔图所败，被送交亚述巴尼拔（约前650年）', cert='disputed', src=SQ, rid='R001287')
R(QED, 'R001288', 'Abiyate', '阿比亚特', -652, -644, cert='disputed', src=SQ, x_en='son of Te\'ri, made king of the Arabs by Ashurbanipal, then rebelled and was crushed in the Arabian campaigns (c. 644); his link with Hazael\'s house is not known', x_zh='特里之子，亚述巴尼拔立为阿拉伯王，后叛，于阿拉伯征伐中被击溃（约前644年）；其与哈扎伊勒家之关系不明')
if A4:
    DEL('R001289', 'Geshem (445–430): outside the polity after S191 D4 a; the Achaemenid-era kings of Qedar are recorded')
    DEL('R001290', 'Qainu bar Geshem (430–410): outside the polity after S191 D4 a; the Achaemenid-era kings of Qedar are recorded')
else:
    FL(QED, 'Geshem', '基善', -445, '"Geshem the Arab", opponent of Nehemiah (445); father of Qainu, king of Qedar; his title is not attested in a record of his own', '“阿拉伯人基善”，尼希米之对手（前445年）；基达尔王卡伊努之父；其王号不见于本人之记载',
       cert='disputed', src=W, rid='R001289')
    FL(QED, 'Qainu', '卡伊努', -400, '"Qainu son of Geshem, king of Qedar" on the silver bowl from Tell el-Maskhuta (c. 400)', '塔勒马斯胡塔银碗铭“基达尔王基善之子卡伊努”（约前400年）', cert='probable', src=W, rid='R001290', alt_en='Qaynu bar Geshem', alt_zh='卡伊努·巴尔·基善')

# --- Nabataea (legacy; D8)
SN = 'enwiki;' + LNB
if not A8:
    FL(NAB, 'Malichus', '马利库斯', -248, 'c. 248/247: a Nabataean king commanding an "Arab cavalry force" in an epigram of Posidippus (the Milan papyrus); his name is restored (M[alichus], Barkay)', '约前248/247年：波西迪波斯铭诗（米兰纸草）中统率“阿拉伯骑兵”之纳巴泰王；其名为补读（马利库斯，巴尔凯）', cert='disputed', src=W)
FL(NAB, 'Aretas I', '阿雷塔斯一世', -169, '"tyrant of the Arabs" with whom the high priest Jason sought refuge (2 Maccabees 5:8; 169/168); the Elusa inscription', '大祭司耶孙投奔之“阿拉伯人之僭主”（《马加比二书》5:8；前169/168年）；埃卢萨铭文', cert='probable', src=SN, rid='R002876')
R(NAB, 'R002877', 'Aretas II', '阿雷塔斯二世', -120, -96, cert='probable', src=SN, x_en='120/110–96 (Livius: c. 110–96; Erotimus, "king of the Arabs" in Justin, may be the same or another, c. 110–100); helped Gaza against Alexander Jannaeus', x_zh='前120/110—前96年（利维乌斯：约前110—前96年；查士丁之“阿拉伯王”埃罗提穆斯或为同一人或为另一人，约前110—前100年）；助加沙抗亚历山大·雅奈')
R(NAB, 'R002878', 'Obodas I', '奥博达斯一世', -96, -85, cert='probable', src=SN, x_en='96–85 (Livius: 96–87); defeated Alexander Jannaeus in the Golan (c. 90); deified after death', x_zh='前96—前85年（利维乌斯：前96—前87年）；于戈兰败亚历山大·雅奈（约前90年）；死后被神化')
R(NAB, 'R002880', 'Rabbel I', '拉贝勒一世', -85, -84, cert='disputed', src=SN, x_en='85/84 (Livius: 87); a short reign; some sources put him after Aretas I', x_zh='前85/84年（利维乌斯：前87年）；在位短暂；一些文献置其于阿雷塔斯一世之后')
R(NAB, 'R002879', 'Aretas III', '阿雷塔斯三世', -84, -62, cert='probable', src=SN, x_en='84–62 (Livius: 87–62; the list: to 60/59); defeated Antiochus XII (84) and ruled Damascus (85–71); recognised by Rome after Scaurus\'s expedition (62)', x_zh='前84—前62年（利维乌斯：前87—前62年；列表：至前60/59年）；败安条克十二世（前84年），统治大马士革（前85—前71年）；斯考鲁斯远征后获罗马承认（前62年）',
  alt_en='Aretas III Philhellen', alt_zh='爱希腊者阿雷塔斯三世')
R(NAB, 'R002881', 'Obodas II', '奥博达斯二世', -62, -59, cert='disputed', src=SN, x_en='62/61–60/59; existence long uncertain, confirmed by an inscription; probably a few months', x_zh='前62/61—前60/59年；其存在久不确定，经铭文证实；或仅数月')
R(NAB, 'R002882', 'Malichus I', '马利库斯一世', -59, -30, cert='probable', src=SN, x_en='59–30 (Livius: 60–30); supported the Parthian invasion (40)', x_zh='前59—前30年（利维乌斯：前60—前30年）；支持帕提亚入侵（前40年）')
R(NAB, 'R002883', 'Obodas III', '奥博达斯三世', -30, -9, cert='certain', src=SN + ';' + MES, x_en='30–9; his minister Syllaeus guided Aelius Gallus\'s expedition (26–24)', x_zh='前30—前9年；其大臣叙莱奥斯为埃利乌斯·加卢斯之远征引路（前26—前24年）')
R(NAB, None, 'Syllaeus', '叙莱奥斯', -9, -9, role='rival_claimant', cert='disputed', src='enwiki;' + MES,
  x_en='Obodas III\'s chief minister, who seized the throne for some months after his death and struck coins in his own name (Meshorer); Aretas IV regained the kingdom with Roman help', x_zh='奥博达斯三世之首相，于其死后夺位数月，以己名铸币（梅肖雷尔）；阿雷塔斯四世借罗马之助复得王国')
R(NAB, 'R002884', 'Aretas IV', '阿雷塔斯四世', -9, 40, cert='certain', src=SN + ';' + ZNB, x_en='9 BCE – 40 CE, "who loves his people"; defeated Herod Antipas (36); held Damascus (2 Corinthians 11:32)', x_zh='前9—40年，“爱其民者”；败希律·安提帕（36年）；据大马士革（《哥林多后书》11:32）',
  alt_en='Aretas IV Philopatris', alt_zh='爱国者阿雷塔斯四世')
R(NAB, 'R002885', 'Malichus II', '马利库斯二世', 40, 70, cert='certain', src=SN + ';' + ZNB, x_en='40–70; sent troops to Titus in the Jewish War', x_zh='40—70年；犹太战争中遣兵助提图斯')
R(NAB, 'R002886', 'Shaqilath II', '沙基拉特二世', 70, 76, title='title.queen_regent', role='regent', cert='probable', src=W, x_en='mother and regent of Rabbel II (70–76), named with him on the coins', x_zh='拉贝勒二世之母与摄政（70—76年），与其同列于钱币')
R(NAB, 'R002887', 'Rabbel II', '拉贝勒二世', 70, 106, cert='certain', src=SN + ';' + ZNB, x_en='70/71–106, "who gave life and deliverance to his people"; the last king; Trajan annexed the kingdom after his death', x_zh='70/71—106年，“予其民生命与拯救者”；末王；其死后图拉真并其国',
  alt_en='Rabbel II Soter', alt_zh='救主拉贝勒二世')

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
d.delete_term('languages', 'lang.himyarite', reason='unused after S191: Himyar\'s inscriptions are in Sabaic, its official written language; the spoken Himyaritic is known only from a few late texts and reports (V12)', source=W)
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
ABS, MON, TRB = 'gov.mon.absolute', 'gov.mon', 'gov.confed.tribal'
def std(pid, seat, gov_n, rel, rel_n, lang, lang_n, eth, eth_n=('', ''), eth_cert='probable', cap_n=('', ''), gov=ABS, cap_cert='probable', src=W, gov_cert='probable', rel_cert='probable', lang_cert='probable'):
    s, e = whole(pid)
    att_rng(pid, 'government_type', gov, '', s, e, 'true', *gov_n, cert=gov_cert, src=src)
    if seat:
        att_rng(pid, 'capital', seat, 'seat', s, e, 'true', *cap_n, cert=cap_cert, src=src)
    if rel:
        att_rng(pid, 'religion', rel, 'official', s, e, 'true', *rel_n, cert=rel_cert, src=src)
    if lang:
        att_rng(pid, 'language', lang, 'official', s, e, 'true', *lang_n, cert=lang_cert, src=src)
    if eth:
        att_rng(pid, 'ethnic_group', eth, 'ruling', s, e, 'true', *eth_n, cert=eth_cert, src=src)
SAR_R = 'rel.south_arabian_polytheism'
HK = ('Hereditary kingship', '世袭王权')
MK = ('Mukarribs over a commonwealth of communities, then kings (malik)', '统辖诸社群联合体之穆卡里布，后称王（马利克）')
SABN = ('Sabaic, the language of the inscriptions', '示巴语，铭文之语言')
s0, e0 = whole(SAB)
std(SAB, 'place.marib', MK, SAR_R, ('Almaqah, the national god, with \'Athtar', '国神阿勒马卡，及阿塔尔'), 'lang.sabaic', SABN, 'eth.sabaean', src='enwiki;' + NEB)
if not A1:
    att_rng(SAB, 'capital', 'place.sanaa', 'secondary', S2_S, 275, 'false', 'Sanaa (the Ghumdan palace), second capital of the revival', '萨那（古姆丹宫），复兴时之第二都城', src='enwiki;' + ARB)
if A1:
    std(SB2, 'place.marib', ('Kings of Saba and dhu-Raydan from the highland tribes; rival claimants', '出自高地部落之萨巴与祖莱丹之王；诸王争立'), SAR_R, ('Almaqah at the Awwam temple', '阿瓦姆神庙之阿勒马卡'), 'lang.sabaic', SABN, 'eth.sabaean', src='enwiki;' + ARB)
    att_rng(SB2, 'capital', 'place.sanaa', 'secondary', S2_S, S2_E, 'false', 'Sanaa (the Ghumdan palace), second capital beside Marib', '萨那（古姆丹宫），马里卜之外之第二都城', src='enwiki;' + ARB)
std(MAN, 'place.qarnawu', ('Kings with a council over a league of two towns; no coinage or royal palace', '国王与议会共治两城联盟；不铸币，无王宫'), SAR_R, ('Wadd, the national god; Dhu Samawi of Najran', '国神瓦德；纳季兰之祖萨马维'), 'lang.minaic', ('Minaic', '米奈语'), 'eth.minaean',
    gov=MON, src='enwiki;' + SAR)
att_rng(MAN, 'capital', 'place.yathill', 'secondary', -625, MN_E, 'false', 'Yathill (Baraqish), the league\'s second city', '亚西勒（巴拉基什），联盟之第二城', src='enwiki;' + SAR)
std(QAT, 'place.timna', MK, SAR_R, ('\'Amm, the moon-god, with \'Athtar and Anbay', '月神阿姆，及阿塔尔与安巴伊'), 'lang.qatabanian', ('Qatabanian', '盖特班语'), 'eth.qatabanian', src='enwiki;' + NEB)
std(HAD, 'place.shabwa', HK, SAR_R, ('Sayin, the moon-god, with \'Athtar', '月神赛因，及阿塔尔'), 'lang.hadramautic', ('Hadramautic', '哈德拉毛语'), 'eth.hadrami', src='enwiki;' + NEB)
std(AWS, '', ('Mukarribs and kings of Awsan', '奥桑之穆卡里布与王'), SAR_R, ('Balu, the god of Awsan', '奥桑之神巴卢'), 'lang.qatabanian', ('Qatabanian (the script and language of the Awsanite texts)', '盖特班语（奥桑文本之文字与语言）'), '',
    src='enwiki;' + NEB, lang_cert='disputed')
if not A6:
    std(AW2, '', ('Kings of Awsan; Yasduq\'il Far\'am Sharah\'at deified after death', '奥桑诸王；亚斯杜克伊勒·法拉姆·沙拉赫阿特死后被神化'), SAR_R, ('Wadd of the Nu\'man oracle; the deified king', '努曼神谕之瓦德；被神化之王'), 'lang.qatabanian', ('Qatabanian', '盖特班语'), '',
        src='enwiki;' + ARB, lang_cert='disputed')
std(LIH, 'place.dadan', ('Hereditary kingship with the council (hajbal); offerings dated by regnal years', '世袭王权，设议会（哈杰巴勒）；奉献以在位年纪年'), 'rel.north_arabian_polytheism', ('Dhu-Ghabat, the supreme god', '至上神祖加巴特'),
    'lang.dadanitic', ('Dadanitic; Aramaic at Tayma', '底但语；泰马用阿拉姆语'), 'eth.arab', gov=MON, src='enwiki;' + LEI)
if A5:
    std(DIL, 'place.qalat_al_bahrain', ('Hereditary kingship of an Amorite dynasty; "servant of Inzak of Agarum"', '亚摩利王朝之世袭王权；“阿加鲁姆之因扎克之仆”'), 'rel.dilmunite_polytheism', ('Inzak of Agarum and the Barbar temple', '阿加鲁姆之因扎克与巴尔巴尔神庙'),
        'lang.akkadian', ('Akkadian, the language of the royal inscriptions', '阿卡德语，王室铭文之语言'), 'eth.amorite', eth_n=('An Amorite dynasty (Laursen)', '亚摩利王朝（劳森）'),
        cap_n=('Qal\'at al-Bahrain (City II), the walled town; the seat is inferred', '巴林堡（第二城），设防城镇；驻地系推断'), cap_cert='disputed', src='enwiki;' + LAU)
std(QED, 'place.dumat_al_jandal', ('Queens and kings over a confederation of nomadic tribes', '统辖游牧部落联盟之女王与王'), 'rel.north_arabian_polytheism', ('The gods of Dumah: Atarsamain, Nuhay, Ruda (Orotalt) and Allat', '杜马诸神：阿塔尔萨马因、努海、鲁达（奥罗塔尔特）与阿拉特'),
    'lang.arabic', ('Old Arabic (Dumaitic); Aramaic in the Persian period', '古阿拉伯语（杜马语）；波斯时代用阿拉姆语'), 'eth.arab', gov=TRB, lang_cert='disputed', src='enwiki;' + LQD,
    cap_n=('Dumah (Adummatu), "the fortress of the Arabs"', '杜马（阿杜马图），“阿拉伯人之要塞”'))
std(HIM, 'place.zafar', HK, '', ('', ''), 'lang.sabaic', ('Sabaic, the language of the inscriptions; Himyaritic was spoken', '示巴语，铭文之语言；口语为希木叶尔语'), 'eth.himyarite', src='enwiki;' + SCH)
att_rng(HIM, 'capital', 'place.sanaa', 'secondary', 300, 525, 'false', 'Sanaa, the main centre of the kingdom from the 4th century', '萨那，4世纪起为王国之主要中心', src='enwiki;' + SCH)
att_rng(HIM, 'religion', SAR_R, 'official', -110, 380, 'true', 'Shams, \'Athtar, \'Amm and Almaqah', '沙姆斯、阿塔尔、阿姆与阿勒马卡', src='enwiki;' + SCH)
att_rng(HIM, 'religion', 'rel.judaism', 'official', 380, 500, 'false', 'Judaism of the royal house from Malkikarib Yuha\'min ("Rahmanan, Lord of Heaven")', '马尔基卡里卜·尤哈明起王室之犹太教（“拉赫马南，天之主”）', src='enwiki;' + ROB)
att_rng(HIM, 'religion', 'rel.christianity', 'official', 500, 522, 'false', 'Christian kings (Marthad\'ilan Yanuf, Ma\'dikarib Ya\'fur)', '基督徒国王（马尔萨德伊兰·亚努夫、马迪卡里卜·亚夫尔）', cert='disputed', src='enwiki;' + ROI)
att_rng(HIM, 'religion', 'rel.judaism', 'official', 522, 525, 'false', 'Judaism under Yusuf As\'ar Yath\'ar', '优素福·阿萨尔·亚斯阿尔治下之犹太教', src='enwiki;' + NJR)
std(KIN, 'place.al_faw', ('A royal house over the tribes of Ma\'add, a client of Himyar', '统辖马阿德诸部之王室，希木叶尔之附庸'), 'rel.north_arabian_polytheism', ('Arabian polytheism; Christian and Mazdakite leanings among the Hujrids (enwiki)', '阿拉伯多神信仰；胡吉尔家有基督教与马兹达克倾向（英文维基）'),
    'lang.arabic', ('Old Arabic', '古阿拉伯语'), 'eth.arab', eth_n=('The Hujrid house of Kinda over the tribes of Ma\'add', '统辖马阿德诸部之金达胡吉尔家'), gov=TRB, cap_cert='disputed', rel_cert='disputed', src='enwiki;' + ROI,
    cap_n=('Qaryat al-Faw, one of the seats named for the Kindite kings (Batn Aqil, Ghamr Dhi Kinda, Hajar)', '法乌，金达诸王驻地之一（另有巴特恩阿基勒、加姆尔祖金达、哈杰尔）'))
std(ABR, 'place.sanaa', ('An Aksumite commander ruling as king of Himyar; tribute to Aksum after a settlement', '以希木叶尔王身份统治之阿克苏姆将领；和解后向阿克苏姆纳贡'), 'rel.christianity', ('Christianity (the church of Sanaa; a Trinitarian formula in his inscriptions)', '基督教（萨那教堂；其铭文中之三一论信条）'),
    'lang.sabaic', SABN, 'eth.aksumite', eth_n=('An Aksumite ruler and soldiers over the Himyarites', '统治希木叶尔人之阿克苏姆君主与士兵'), src='enwiki;' + SEG)
std(NAB, 'place.petra', HK, 'rel.north_arabian_polytheism', ('Dushara, Allat and al-\'Uzza', '杜沙拉、阿拉特与欧扎'), 'lang.nabataean_aramaic', ('Nabataean Aramaic, the language of the inscriptions and coins', '纳巴泰阿拉姆语，铭文与钱币之语言'), 'eth.arab', src='enwiki;' + LNB)

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
EPOP = ('Population: estimate (order of magnitude; no census survives for pre-Islamic Arabia; every reading gives Population D).',
        '人口：估计（数量级；伊斯兰以前之阿拉伯无户口存世；各种解读均为人口等级D）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable', era='BCE'):
    zy = yrs.replace('–', '—前') if era == 'BCE' else yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs} {era}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{"前" if era == "BCE" else ""}{zy}年多边形，{a:g}千平方公里。' + azh)
MEAS = {
    SAB: [G(15.0, -750, 0.22, 'Sabaeans', '800–701', 'Marib, Sirwah and the Jawf.', '马里卜、西尔瓦赫与焦夫。'),
          G(55.2, -600, 0.45, 'Sabaeans', '675–551', 'Karib\'il Watar\'s realm; Cliopatria leaves Qataban and Hadramawt outside it.', '卡里布伊勒·瓦塔尔之疆域；Cliopatria未将盖特班与哈德拉毛计入。', cert='disputed'),
          G(35.6, -300, 0.3, 'Sabaeans', '350–111', 'Saba reduced to Marib and Sirwah and the western highlands.', '萨巴缩至马里卜、西尔瓦赫与西部高地。'),
          G(35.1, -90, 0.3, 'Sabaeans', '110–67')] + ([] if A1 else [
          G(84.9, -22, 0.4, 'Himyarite Kingdom', '25–20', 'Saba under Himyar: the Himyarite polygon of those years.', '希木叶尔治下之萨巴：该时期之希木叶尔多边形。', cert='disputed'),
          G(63.9, 160, 0.35, 'Sabaeans', '154–237', 'The Sabaean kingdom of the revival.', '复兴之萨巴王国。', era='CE'),
          G(63.9, 250, 0.4, 'Sabaeans', '247–269', era='CE')]),
    MAN: [G(28.5, -300, 0.08, 'Minaeans', '383–189', 'Qarnaw, Yathill and the Jawf (Cliopatria\'s later 137–214 thousand km² take in the caravan route to the north).', '卡尔瑙、亚西勒与焦夫（Cliopatria后期之13.7万至21.4万平方公里含北方商路）。')],
    QAT: [E(10, -700, 0.14, 'the Wadi Bayhan round Timna.', '提姆纳周围之拜汉河谷。'),
          E(10, -550, 0.1, 'the Wadi Bayhan under Sabaean hegemony.', '萨巴霸权下之拜汉河谷。'),
          G(11.9, -200, 0.2, 'Qataban', '350–111', 'The core of Timna; the kingdom\'s greatest extent to the Bab al-Mandab is not drawn.', '提姆纳核心区；其至曼德海峡之最大疆域未绘。', cert='disputed'),
          G(11.7, -90, 0.15, 'Qataban', '110–67')],
    HAD: [G(85.9, -500, 0.2, 'Hadhramaut', '700–351', 'Shabwa, the Wadi Hadramawt and the frankincense lands.', '舍卜沃、哈德拉毛河谷与乳香产地。', cert='disputed'),
          G(86.2, -100, 0.3, 'Hadhramaut', '350 BCE – 183', 'With the ports of Qani\' and Sumhuram.', '含卡尼与苏姆胡兰两港。', era='CE'),
          G(97.9, 250, 0.35, 'Hadhramaut', '184–282', 'With the eastern part of Qataban.', '含盖特班东部。', era='CE')],
    AWS: [E(12, -700, 0.08, 'the Wadi Markha and its coast to the Gulf of Aden.', '马尔哈河谷及其至亚丁湾之海岸。')],
    LIH: [E(45, (LH_S + LH_E) // 2, 0.05, 'Dadan, Tayma and the Hijaz oases between Yathrib and the Gulf of Aqaba.', '底但、泰马及雅斯里布与亚喀巴湾之间之汉志绿洲。')],
    QED: [E(130, -720, 0.05, 'the desert between Dumah, the Wadi Sirhan and the borders of Babylonia (nomadic range).', '杜马、锡尔汉河谷与巴比伦尼亚边境之间之沙漠（游牧范围）。'),
          E(150, -670, 0.06, 'Dumah and the tribes of northern Arabia under Hazael and Yauta.', '哈扎伊勒与亚乌塔治下之杜马及北阿拉伯诸部。')] + ([] if A4 else [
          E(100, -550, 0.05, 'the tribes of northern Arabia (extent unknown).', '北阿拉伯诸部（范围不明）。'),
          E(150, -425, 0.07, 'from Dumah to the Negev and Sinai under the Persians.', '波斯时代自杜马至内盖夫与西奈。')]),
    HIM: [G(73.6, -90, 0.3, 'Himyarite Kingdom', '110–67', 'The southern highlands round Zafar.', '采法尔周围之南部高地。'),
          G(334.8, 50, 0.6, 'Himyarite Kingdom', '19 BCE – 105', 'Cliopatria draws Saba, Himyar and much of the interior; the limits are uncertain.', 'Cliopatria绘萨巴、希木叶尔及大片内地；其界限不确。', cert='disputed', era='CE'),
          G(149.1, 140, 0.45, 'Himyarite Kingdom', '106–153', era='CE'),
          G(73.6, 200, 0.45, 'Himyarite Kingdom', '154–269', era='CE'),
          G(296.0, 330, 0.9, 'Himyarite Kingdom', '306–346', 'South Arabia united.', '南阿拉伯统一。', era='CE'),
          G(296.0, 450, 1.0, 'Himyarite Kingdom', '378–533', 'South Arabia; Ma\'add in central Arabia was ruled through the kings of Kinda.', '南阿拉伯；阿拉伯中部之马阿德经金达诸王统治。', era='CE'),
          G(296.0, 510, 1.1, 'Himyarite Kingdom', '378–533', era='CE'),
          G(296.0, 524, 1.2, 'Himyarite Kingdom', '378–533', era='CE')],
    KIN: [E(400, 470, 0.1, 'the tribes of Ma\'add in Najd and the Yamama (nomadic range).', '纳季德与叶麻麦之马阿德诸部（游牧范围）。'),
          E(500, 510, 0.12, 'Najd, the Yamama and the Syrian desert frontier under al-Harith.', '哈里斯治下之纳季德、叶麻麦与叙利亚沙漠边境。')],
    ABR: [E(250, 540, 0.8, 'Yemen under Abraha (Cliopatria\'s polygon for 534–576 is an artefact).', '阿布拉哈治下之也门（Cliopatria 534—576年之多边形有误）。'),
          E(350, 555, 0.9, 'Yemen with the campaigns into central Arabia (Halaban, 552).', '也门及其对阿拉伯中部之征伐（哈拉班，552年）。')],
    NAB: ([] if A8 else [E(60, -200, 0.1, 'the Nabataean range from Petra to the Hijaz.', '自佩特拉至汉志之纳巴泰范围。')]) + [
          G(113.3, -150, 0.15, 'Nabataeans', '164–145'),
          G(112.8, -80, 0.2, 'Nabataeans', '91–78', 'Before Damascus (85–71; 120.6 thousand km² in 77–67).', '据大马士革以前（前85—前71年；前77—前67年为12.06万平方公里）。'),
          G(90.1, 1, 0.25, 'Nabataeans', '19 BCE – 5', era='CE'),
          G(90.8, 80, 0.25, 'Nabataeans', '6–90', era='CE')],
}
if A1:
    MEAS[SB2] = [G(63.9, 160, 0.35, 'Sabaeans', '154–237', 'The Sabaean kingdom of the revival.', '复兴之萨巴王国。', era='CE'),
                 G(63.9, 250, 0.4, 'Sabaeans', '247–269', era='CE')]
if A5:
    MEAS[DIL] = [E(1.5, -1850, 0.03, 'Bahrain and Failaka (Area D whatever the reading).', '巴林与法伊拉卡（无论何种解读均为面积等级D）。')]
if not A6:
    MEAS[AW2] = [E(8, 1, 0.05, 'the Wadi Markha.', '马尔哈河谷。')]
NEW = [x for x in (SB2, MAN, QAT, HAD, AWS, AW2, LIH, DIL) if x]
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
ev('Yitha\'amar Watar\'s campaigns and gift to Sargon II', '伊萨阿马尔·瓦塔尔之征伐及向萨尔贡二世献礼', 'evt.war', -715, -715, [(SAB, 'party', ''), (AWS, 'party', 'start'), (QAT, 'affected', 'start'), (ASY, 'party', ''), (QED, 'party', '')],
   'The mukarrib Yitha\'amar Watar, allied with Awsan, defeated Sumhuwatar of Qataban (the Sirwah inscription); "Itamra of Saba" sent gifts to Sargon II with Pharaoh and Samsi, queen of the Arabs.',
   '穆卡里布伊萨阿马尔·瓦塔尔联合奥桑败盖特班之苏姆胡瓦塔尔（西尔瓦赫铭文）；“萨巴之伊塔姆拉”与法老及阿拉伯女王萨姆西同向萨尔贡二世献礼。', src='enwiki;' + NEB, **C)
ev('Sennacherib\'s campaign against Hazael and Te\'elhunu', '辛那赫里布征哈扎伊勒与特尔胡努', 'evt.invasion', -690, -690, [(ASY, 'party', ''), (QED, 'affected', 'phase')],
   'Sennacherib defeated Hazael, king of Qedar, and Te\'elhunu, queen of the Arabs, pursued them to Dumah, took the gods of the Arabs and deported Te\'elhunu.', '辛那赫里布败基达尔王哈扎伊勒与阿拉伯女王特尔胡努，追至杜马，取阿拉伯诸神，迁特尔胡努。',
   src='enwiki;' + CLF, **C)
ev('Conquests of Karib\'il Watar', '卡里布伊勒·瓦塔尔之征服', 'evt.war', -685, -685, [(SAB, 'party', 'phase'), (AWS, 'affected', 'end'), (QAT, 'affected', 'phase'), (HAD, 'party', 'start')],
   'In eight campaigns (RES 3945) Karib\'il Watar crushed Awsan and its king Muratti\', burned Nashshan and besieged Nashq, and brought Qataban and Hadramawt, first his allies, into the Sabaean state; Sennacherib recorded the gift of Karibilu, king of Saba (c. 683).',
   '卡里布伊勒·瓦塔尔以八次征伐（RES 3945）击溃奥桑及其王穆拉提，焚纳尚，围纳什克，将初为盟友之盖特班与哈德拉毛纳入萨巴国家；辛那赫里布记萨巴王卡里比卢之献礼（约前683年）。', src='enwiki;' + NEB + ';' + POT, **C)
ev('Ashurbanipal\'s Arabian campaigns', '亚述巴尼拔之阿拉伯征伐', 'evt.war', -644, -644, [(ASY, 'party', ''), (QED, 'affected', 'end' if A4 else 'phase')],
   'After the Arabs had joined Shamash-shum-ukin\'s revolt, Ashurbanipal\'s armies crushed Abiyate and Uaite\' of Qedar in the desert and brought them captive to Nineveh.', '阿拉伯人参与沙马什-舒姆-乌金之起事后，亚述巴尼拔之军于沙漠中击溃基达尔之阿比亚特与乌艾特，俘至尼尼微。',
   certainty='probable', src='enwiki;' + LQD, **C)
ev('Qataban and Hadramawt throw off Sabaean rule', '盖特班与哈德拉毛摆脱萨巴统治', 'evt.independence', -450, -450, [(QAT, 'party', 'phase'), (HAD, 'party', 'phase'), (SAB, 'affected', 'phase')],
   'In the 5th century Qataban and Hadramawt regained their independence and, with Ma\'in, ended Sabaean hegemony in South Arabia; the date is approximate.', '前5世纪盖特班与哈德拉毛复得独立，与马因共同结束萨巴对南阿拉伯之霸权；年代为约数。',
   certainty='disputed', src='enwiki;' + AVA, **C)
ev('Secession of Himyar', '希木叶尔分离', 'evt.independence', -110, -110, [(HIM, 'party', 'start'), (QAT, 'affected', 'phase'), (SAB, 'affected', 'phase')],
   'The Himyarite tribes of the southern highlands broke away from Qataban; the Himyarite era is counted from this year.', '南部高地之希木叶尔诸部脱离盖特班；希木叶尔纪年自是年起算。', src='enwiki;' + ROB + ';' + SCH, **C)
ev('Roman expedition of Aelius Gallus', '罗马埃利乌斯·加卢斯之远征', 'evt.invasion', -26, -25, [(ROM, 'party', ''), (NAB, 'party', ''), (SAB, 'affected', '')],
   'Augustus\'s prefect of Egypt marched into Arabia with Nabataean guides under Syllaeus and besieged Marib, but heat and disease forced him to withdraw.', '奥古斯都之埃及长官率叙莱奥斯所领之纳巴泰向导进入阿拉伯，围马里卜，因酷热与疾病被迫撤退。',
   certainty='certain', src='enwiki;' + MES)
ev('Himyarite conquest of Saba', '希木叶尔征服萨巴', 'evt.invasion', -25, -25, [(HIM, 'party', 'phase'), (SAB, 'affected', 'end' if A1 else 'phase')],
   'The kings of dhu-Raydan took Marib and began to call themselves kings of Saba and dhu-Raydan; the date (enwiki "Himyar") is disputed, Arbach et al. placing the takeover in the 1st century CE.',
   '祖莱丹诸王取马里卜，始称萨巴与祖莱丹之王；年代（英文维基“希木叶尔”）有争议，阿尔巴赫等置此接管于公元1世纪。', certainty='disputed', src='enwiki;' + ARB, **C)
ev('Sabaean revival under Ilisharah Yahdub', '伊利沙拉赫·亚赫杜卜复兴萨巴', 'evt.restoration', S2_S, S2_S, [(SB2 if A1 else SAB, 'party', 'start' if A1 else 'phase'), (HIM, 'affected', 'phase')],
   'Ilisharah Yahdub, prince of dhu-Shibam, rose against Himyar, Qataban, Hadramawt and Radman and claimed the title king of Saba and dhu-Raydan, backed by the old families of Marib (CIH 140).',
   '祖希巴姆王侯伊利沙拉赫·亚赫杜卜起兵抗希木叶尔、盖特班、哈德拉毛与拉德曼，得马里卜旧家族支持，称萨巴与祖莱丹之王（CIH 140）。', certainty='disputed', src='enwiki;' + ARB, **C)
ev('Partition of Qataban', '瓜分盖特班', 'evt.partition', 175, 175, [(QAT, 'affected', 'end'), (HAD, 'party', 'phase'), (HIM, 'party', 'phase')],
   'Hadramawt and Himyar divided the lands of Qataban between them; Timna was abandoned. The date is disputed (late 1st or 2nd century).', '哈德拉毛与希木叶尔瓜分盖特班之地；提姆纳被弃。年代有争议（1世纪末或2世纪）。',
   certainty='disputed', src='enwiki;' + ARB, **C)
ev('Sha\'irum Awtar\'s sack of Shabwa', '沙伊鲁姆·奥塔尔攻破舍卜沃', 'evt.invasion', 225, 225, [(SB2 if A1 else SAB, 'party', ''), (HAD, 'affected', '')],
   'The Sabaean king Sha\'irum Awtar defeated Hadramawt, took and burned its capital Shabwa and captured its king.', '萨巴王沙伊鲁姆·奥塔尔败哈德拉毛，攻取并焚毁其都舍卜沃，俘其王。', src='enwiki;' + NEB2, **C)
ev('Shammar Yuhar\'ish takes Marib', '沙马尔·尤哈尔伊什取马里卜', 'evt.annexation', 275, 275, [(HIM, 'party', 'phase'), (SB2 if A1 else SAB, 'affected', 'end')],
   'Shammar Yuhar\'ish of Himyar took Najran and Marib and ended the Sabaean kingdom; Saba became a tribe of Marib.', '希木叶尔之沙马尔·尤哈尔伊什取纳季兰与马里卜，结束萨巴王国；萨巴成为马里卜之一部落。', src='enwiki;' + ROB, **C)
ev('Himyarite conquest of Hadramawt', '希木叶尔征服哈德拉毛', 'evt.annexation', HD_E, HD_E, [(HIM, 'party', ''), (HAD, 'affected', 'end')],
   'Shammar Yuhar\'ish annexed Hadramawt and took the title king of Saba, dhu-Raydan, Hadramawt and Yamnat (by 296–299).', '沙马尔·尤哈尔伊什并吞哈德拉毛，称萨巴、祖莱丹、哈德拉毛与亚姆纳特之王（296—299年）。', src='enwiki;' + ROB, **C)
ev('Himyarite annexation of Ma\'add', '希木叶尔并吞马阿德', 'evt.annexation', 450, 450, [(HIM, 'party', ''), (KIN, 'party', 'start')],
   'Abikarib As\'ad and his son Hassan Yuha\'min led an expedition into the land of Ma\'add (Ry 509) and set Hujr of Kinda over its tribes.', '阿比卡里卜·阿萨德及其子哈桑·尤哈明率军入马阿德之地（Ry 509），立金达之胡吉尔统其诸部。',
   certainty='disputed', src='enwiki;' + ROI, **C)
ev('Byzantine treaty with the Kinda', '拜占庭与金达立约', 'evt.treaty', 502, 502, [(BYZ, 'party', ''), (KIN, 'party', 'phase')],
   'After raids by al-Harith\'s sons on the frontier provinces, Anastasius made peace with al-Harith, and the Kinda and the Ghassanids became federates of the empire.', '哈里斯诸子侵扰边省后，阿纳斯塔修斯与哈里斯议和，金达与加萨尼成为帝国之同盟者。',
   src='enwiki;' + ROI)
ev('Death of al-Harith ibn \'Amr', '哈里斯·本·阿姆尔之死', 'evt.battle', 528, 528, [(LAK, 'party', ''), (KIN, 'affected', 'end')],
   'Al-Harith was killed by al-Mundhir III of al-Hira (or by the Kalb); his sons\' domains fell into feuds and the kingdom broke up.', '哈里斯为希拉之蒙齐尔三世（或卡勒卜部）所杀；其诸子领地陷于仇杀，王国瓦解。', certainty='probable', src='enwiki;' + ROI)
ev('Massacre of Najran', '纳季兰屠杀', 'evt.mass_atrocity', 523, 523, [(HIM, 'party', '')],
   'Yusuf As\'ar Yath\'ar\'s general Sharah\'il Yaqbul besieged Christian Najran; its Christians, led by Arethas, were killed (Ja 1028; the Book of the Himyarites).', '优素福·阿萨尔·亚斯阿尔之将沙拉赫伊勒·亚克布勒围基督徒之纳季兰，以阿雷塔斯为首之基督徒被杀（Ja 1028；《希木叶尔书》）。',
   certainty='certain', src='enwiki;' + NJR)
ev('Aksumite conquest of Himyar', '阿克苏姆征服希木叶尔', 'evt.invasion', 525, 525, [(AKS, 'party', ''), (HIM, 'affected', 'end')],
   'Kaleb of Aksum crossed to Arabia with Byzantine help, defeated and killed Yusuf and set the Himyarite Sumyafa Ashwa on the throne as his vassal (Robin also proposes 531).', '阿克苏姆之卡莱布得拜占庭之助渡海至阿拉伯，败杀优素福，立希木叶尔人苏米亚法·阿什瓦为附庸王（罗班亦提出531年）。',
   certainty='probable', src='enwiki;' + NJR + ';' + SEG)
ev('Abraha seizes the throne of Himyar', '阿布拉哈夺希木叶尔王位', 'evt.coup', 535, 535, [(ABR, 'party', 'start'), (AKS, 'affected', '')],
   'Abraha, with Aksumite soldiers who wished to stay in Arabia, deposed Sumyafa Ashwa and defeated two armies sent by Kaleb (Procopius).', '阿布拉哈率欲留居阿拉伯之阿克苏姆士兵废苏米亚法·阿什瓦，并败卡莱布所遣两军（普罗科匹厄斯）。',
   certainty='disputed', src='enwiki;' + SEG, **C)
ev('Restoration of the Marib dam and the conference of envoys', '修复马里卜大坝与使节会议', 'evt.congress', 548, 548, [(ABR, 'party', 'phase'), (AKS, 'party', ''), (SAS, 'party', ''), (BYZ, 'party', ''), (LAK, 'party', '')],
   'After putting down the revolt of Yazid, governor of Kinda, Abraha repaired the Marib dam and received envoys of Aksum, Persia, Byzantium, al-Hira and the Ghassanids (CIH 541).', '平定金达总督叶齐德之乱后，阿布拉哈修复马里卜大坝，接见阿克苏姆、波斯、拜占庭、希拉与加萨尼之使节（CIH 541）。',
   certainty='certain', src='enwiki;' + SEG)
ev('Sasanian conquest of Yemen', '萨珊征服也门', 'evt.invasion', 572, 572, [(SAS, 'party', ''), (ABR, 'affected', 'end')],
   'Khosrow I sent Wahrez with a small army at the request of Ma\'dikarib (Sayf ibn Dhi Yazan); they took Sanaa, Masruq was killed and Ma\'dikarib reigned as a Persian vassal (570–575 in the sources).', '库思老一世应马迪卡里卜（赛义夫·本·祖叶岩）之请遣瓦赫里兹率小军，取萨那，马斯鲁克被杀，马迪卡里卜为波斯附庸王（诸文献作570—575年）。',
   certainty='disputed', src='enwiki;' + SEG, **C)
ev('Scaurus\'s expedition against Petra', '斯考鲁斯征佩特拉', 'evt.invasion', -62, -62, [(NAB, 'affected', 'phase')],
   'Pompey\'s legate Marcus Aemilius Scaurus marched on Petra and lifted the siege for 300 talents; Aretas III was recognised as a client king of Rome.', '庞培之副将马库斯·埃米利乌斯·斯考鲁斯进军佩特拉，受三百塔兰特而解围；阿雷塔斯三世获承认为罗马附庸王。',
   certainty='certain', src='enwiki;' + LNB)
ev('Roman annexation of Nabataea', '罗马并吞纳巴泰', 'evt.annexation', 106, 106, [(ROM, 'party', ''), (NAB, 'affected', 'end')],
   'After Rabbel II\'s death Trajan\'s legate of Syria, Cornelius Palma, annexed the kingdom as the province of Arabia Petraea.', '拉贝勒二世死后，图拉真之叙利亚使节科尔内利乌斯·帕尔马并其国为阿拉伯佩特拉行省。', certainty='certain', src='enwiki;' + ZNB)
if not A4:
    ev('Nebuchadnezzar II\'s raid on the Arabs', '尼布甲尼撒二世袭阿拉伯人', 'evt.invasion', -599, -599, [(NBE, 'party', ''), (QED, 'affected', '')],
       'In his sixth year Nebuchadnezzar II marched from Hattu into the desert and plundered the possessions, animals and gods of the Arabs (Jeremiah 49:28 names Qedar).', '尼布甲尼撒二世于其第六年自哈图进入沙漠，掠阿拉伯人之财物、牲畜与神像（《耶利米书》49:28称基达尔）。',
       certainty='probable', src=W)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
REC = [dict(name_en='Kingdom of Dadan', name_zh='底但王国', start=-600, end=-552, outcome='i4', region_id=WA, source='enwiki;' + LEI, related_polity_id=LIH,
            reason_en='Tested (S184 C093): the local kingdom of Dadan before Lihyan; Nabonidus defeated an unnamed "king of Dadan" (c. 552); Kabir\'il son of Mata\'\'il and \'Asi are called "king of Dadan" in undated funerary and temple inscriptions, Mata\'\'il himself not; no ruler can be dated and two successive titled kings are not shown (S191)',
            reason_zh='经检验（S184 C093）：利赫扬以前之本地底但王国；那波尼德败一无名之“底但王”（约前552年）；马塔伊勒之子卡比尔伊勒与阿西于无年代之墓葬与神庙铭文中称“底但王”，马塔伊勒本人则否；无一统治者可系年，亦未证相继两位称王者（S191）'),
       dict(name_en='Lihyan after the Nabataean annexation', name_zh='纳巴泰被并后之利赫扬', start=106, end=120, outcome='i4', region_id=WA, source='enwiki', related_polity_id=NAB,
            reason_en='After Rome annexed Nabataea (106), Han\'as son of Tilmi, of the former royal family, reigned at Dadan (a tomb dated in his fifth year); the only ruler named, and his council (hajbal) held the real power (S191)',
            reason_zh='罗马并吞纳巴泰（106年）后，前王族之提勒米之子汉阿斯于底但称王（有其在位第五年之墓葬纪年）；为唯一见名之君，实权在议会（哈杰巴勒）（S191）'),
       dict(name_en='Gerrha', name_zh='格尔哈', start=-300, end=-100, outcome='i4', region_id=WA, source='enwiki', related_polity_id=SAB,
            reason_en='Checked (S184 C079): the incense-trading town of eastern Arabia that paid Antiochus III to be left free (205); the "Abi\'el" coins of eastern Arabia name rulers whose seat and succession are unknown; no succession of rulers of Gerrha is recorded (S191)',
            reason_zh='经核（S184 C079）：东阿拉伯之乳香商城，曾纳贿安条克三世以保自由（前205年）；东阿拉伯之“阿比伊勒”钱币所载统治者之驻地与继承不明；不见格尔哈统治者相继之记载（S191）'),
       dict(name_en='Thamud', name_zh='赛莫德', start=-715, end=400, outcome='non_polity', region_id=WA, source='enwiki', related_polity_id=QED,
            reason_en='Checked (S184 C079): a people of north-western Arabia named in Sargon II\'s annals (715), classical writers and the Ruwafa temple inscription (a Roman auxiliary unit, 2nd century); no government of its own is known (S191)',
            reason_zh='经核（S184 C079）：西北阿拉伯之族群，见于萨尔贡二世年代记（前715年）、古典作者与鲁瓦法神庙铭文（2世纪罗马辅助部队）；不见其自有之政府（S191）'),
       dict(name_en='Sumyafa Ashwa', name_zh='苏米亚法·阿什瓦', start=525, end=535, outcome='i5_v1', region_id=WA, source='enwiki;' + SEG, related_polity_id=AKS,
            reason_en='After the conquest of 525 (or 531) Kaleb of Aksum set the Himyarite Christian prince Sumyafa Ashwa on the throne as his vassal; he was not of the royal house (V1: a ruler installed by the overlord) and was deposed by Abraha (c. 535) (S191)',
            reason_zh='525年（或531年）征服后，阿克苏姆之卡莱布立希木叶尔基督徒王子苏米亚法·阿什瓦为附庸王；其非王族（V1：宗主所立之君），约535年为阿布拉哈所废（S191）'),
       dict(name_en='Sasanian vassal kings of Yemen (Ma\'dikarib and his son)', name_zh='也门之萨珊附庸王（马迪卡里卜及其子）', start=572, end=578, outcome='i5_v1', region_id=WA, source='enwiki', related_polity_id=SAS,
            reason_en='Wahrez placed Ma\'dikarib (Sayf ibn Dhi Yazan) on the throne of Himyar as a vassal of Khosrow I (V1: installed by the overlord); after his murder by Aksumite servants (575 or 578) Yemen became a Sasanian province under Wahrez (S191)',
            reason_zh='瓦赫里兹立马迪卡里卜（赛义夫·本·祖叶岩）为希木叶尔王，为库思老一世之附庸（V1：宗主所立）；其为阿克苏姆仆从所杀后（575或578年），也门成为瓦赫里兹治下之萨珊行省（S191）')]
if A4:
    REC.append(dict(name_en='Qedar in the Achaemenid period (Geshem and Qainu)', name_zh='阿契美尼德时代之基达尔（基善与卡伊努）', start=-450, end=-400, outcome='i4', region_id=WA, source='enwiki;' + LQD, related_polity_id=ACH,
                    reason_en='Geshem the Arab (Nehemiah, 445) and his son Qainu, "king of Qedar" on the Tell el-Maskhuta bowl (c. 400), held the Negev and Sinai under the Persian kings; only Qainu is titled king in a record of his time, and Qedar is not recorded between Ashurbanipal\'s war and Geshem (S191 D4 a)',
                    reason_zh='阿拉伯人基善（尼希米记，前445年）及其子塔勒马斯胡塔银碗所称“基达尔王”卡伊努（约前400年）在波斯王治下据内盖夫与西奈；同时代记载中仅卡伊努称王，且亚述巴尼拔之战与基善之间不见基达尔之记载（S191 D4 a）'))
if not A5:
    REC.append(dict(name_en='Early Dilmun', name_zh='早期迪尔蒙', start=-2000, end=-1700, outcome='i4', region_id=WA, source='enwiki;' + LAU, related_polity_id='',
                    reason_en='Tested (S184 C020): the royal mounds of A\'ali and the kings Rimum and Yagli-El (c. 1700) show kingship, but the kings\' dates rest on the style of the signs and the extent and independence of the state are reconstructed (S191 D5 b)',
                    reason_zh='经检验（S184 C020）：阿阿里王陵与里穆姆、亚格利-埃勒二王（约前1700年）显示王权，然诸王之年代仅据字体，国家之范围与独立系复原（S191 D5 b）'))
if A6:
    REC.append(dict(name_en='Awsan (later kingdom)', name_zh='奥桑（后期王国）', start=-100, end=100, outcome='i4', region_id=WA, source='enwiki;' + ARB, related_polity_id=QAT,
                    reason_en='Tested (S184 C088): kings of Awsan reappear after five or six centuries, known from statues and a deified king; Robin dates them to the 2nd century BCE, Schiettecatte to the 1st, others into the 1st–2nd centuries CE, and their independence from Qataban "for at least a few decades" is unclear; no reign can be dated (S191 D6 a)',
                    reason_zh='经检验（S184 C088）：五六百年后奥桑之王再现，见于王像与一位被神化之王；罗班定于前2世纪，希耶特卡特定于前1世纪，亦有延至公元1—2世纪之说，其“至少数十年”脱离盖特班之独立不明；无一在位可系年（S191 D6 a）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', **r)

# ------------------------------------------------------------------ 8. administrations (W10): none — every polity's land passes to a polity in the data (Saba, Himyar, Hadramawt, Rome, Aksum, Persia)

# ------------------------------------------------------------------ 9. relations
d.delete_relation(HIM, ABR, 'succeeded_by', '', reason='re-dated: Himyar ends 525, Abraha seizes power c. 535 (S191)', source=W)
REL = [(HIM, ABR, 'succeeded_by', '', '', 'After a decade of Aksumite overlordship under Sumyafa Ashwa (525–535), Abraha took the throne of Himyar.', '经苏米亚法·阿什瓦治下十年之阿克苏姆宗主统治（525—535年），阿布拉哈夺希木叶尔王位。', 'probable'),
       (AWS, SAB, 'merged_into', -685, '', 'Karib\'il Watar destroyed Awsan and divided its land.', '卡里布伊勒·瓦塔尔灭奥桑并分其地。', 'probable'),
       (HIM, QAT, 'split_from', -110, '', 'The Himyarite tribes broke away from Qataban.', '希木叶尔诸部脱离盖特班。', 'probable'),
       (QAT, HAD, 'merged_into', 175, '', 'Hadramawt took the eastern part of Qataban.', '哈德拉毛取盖特班东部。', 'disputed'),
       (QAT, HIM, 'merged_into', 175, '', 'Himyar took the western part of Qataban.', '希木叶尔取盖特班西部。', 'disputed'),
       (HAD, HIM, 'merged_into', HD_E, '', 'Shammar Yuhar\'ish annexed Hadramawt.', '沙马尔·尤哈尔伊什并吞哈德拉毛。', 'probable'),
       (KIN, HIM, 'vassal_of', 450, 525, 'The Hujrid kings ruled Ma\'add for Himyar, their patron.', '胡吉尔诸王为其扶植者希木叶尔统治马阿德。', 'probable'),
       (NAB, ROM, 'merged_into', 106, '', 'Trajan annexed Nabataea as Arabia Petraea.', '图拉真并纳巴泰为阿拉伯佩特拉行省。', 'certain'),
       (ABR, SAS, 'merged_into', 572, '', 'The Sasanian army took Sanaa; Yemen came under Persian rule.', '萨珊军取萨那；也门归波斯统治。', 'disputed')]
if A1:
    REL += [(SAB, HIM, 'merged_into', -25, '', 'Himyar conquered Saba.', '希木叶尔征服萨巴。', 'disputed'),
            (SB2, SAB, 'restoration_of', '', '', 'The highland princes revived the Sabaean kingdom.', '高地王侯复兴萨巴王国。', 'probable'),
            (SB2, HIM, 'merged_into', 275, '', 'Shammar Yuhar\'ish took Marib.', '沙马尔·尤哈尔伊什取马里卜。', 'probable')]
else:
    REL += [(SAB, HIM, 'merged_into', 275, '', 'Shammar Yuhar\'ish took Marib.', '沙马尔·尤哈尔伊什取马里卜。', 'probable')]
if not A6:
    REL += [(AW2, QAT, 'split_from', -100, '', 'Awsan regained its autonomy from Qataban.', '奥桑自盖特班复得自治。', 'disputed')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(SAB, 'Sabaeans', 'same', 'Q940785', ('Snapshots 800 BCE – 282 CE (15.0–63.9 thousand km²); the data has c. 800–25 BCE and the Second Sabaean kingdom c. 120–275 CE (date_check: Cliopatria continues through the Himyarite period)' if A1 else
                                        'Snapshots 800 BCE – 282 CE (15.0–63.9 thousand km²); the data has c. 800 BCE – 275 CE'),
   ('快照前800—282年（1.50万至6.39万平方公里）；本数据为约前800—前25年及萨巴第二王国约120—275年（date_check：Cliopatria贯穿希木叶尔时期）' if A1 else '快照前800—282年（1.50万至6.39万平方公里）；本数据为约前800—275年'))
if A1:
    CW(SB2, 'Sabaeans', 'part', 'Q940785', 'The Second Sabaean kingdom is the 154–282 part of Cliopatria\'s "Sabaeans" (63.9 thousand km²)', '萨巴第二王国为Cliopatria“Sabaeans”之154—282年部分（6.39万平方公里）')
CW(MAN, 'Minaeans', 'same', 'Q1177379', f'Snapshots 383–26 BCE (28.5–214.5 thousand km²); the data has c. 625–{-MN_E} BCE (date_check: Cliopatria starts 242 years later)',
   f'快照前383—前26年（2.85万至21.45万平方公里）；本数据为约前625—前{-MN_E}年（date_check：Cliopatria起始晚242年）')
CW(QAT, 'Qataban', 'same', 'Q748595', 'Snapshots 350 BCE – 183 CE (11.7–11.9 thousand km²); the data has c. 715 BCE – 175 CE (date_check: Cliopatria starts 365 years later)',
   '快照前350—183年（1.17万至1.19万平方公里）；本数据为约前715—175年（date_check：Cliopatria起始晚365年）')
CW(HAD, 'Hadhramaut', 'same', 'Q1517159', 'Snapshots 700 BCE – 305 CE (85.9–98.1 thousand km²); the data has c. 685 BCE – 296 CE', '快照前700—305年（8.59万至9.81万平方公里）；本数据为约前685—296年')
CW(HIM, 'Himyarite Kingdom', 'same', 'Q289577', 'Snapshots 110 BCE – 601 CE (73.6–334.8 thousand km²); the data has c. 110 BCE – 525 CE; Abraha\'s kingdom (P01399) and the Sasanian period follow (date_check: Cliopatria continues to 601)',
   '快照前110—601年（7.36万至33.48万平方公里）；本数据为约前110—525年；其后为阿布拉哈王国（P01399）与萨珊时期（date_check：Cliopatria延续至601年）')
CW(ABR, 'Himyarite Kingdom', 'part', 'Q289577', 'Abraha\'s kingdom (c. 535–572) is part of Cliopatria\'s "Himyarite Kingdom" (the 534–576 polygon, 0.2 thousand km², is an artefact)',
   '阿布拉哈王国（约535—572年）为Cliopatria“Himyarite Kingdom”之一部分（534—576年多边形0.2千平方公里有误）')
CW(NAB, 'Nabataeans', 'same', 'Q220594', f'Snapshots 164 BCE – 105 CE (90.1–126.2 thousand km²); the data has c. {-NB_S} BCE – 106 CE' + (' (date_check: Cliopatria starts 5 years later)' if A8 else ' (date_check: Cliopatria starts 84 years later)'),
   f'快照前164—105年（9.01万至12.62万平方公里）；本数据为约前{-NB_S}—106年' + ('（date_check：Cliopatria起始晚5年）' if A8 else '（date_check：Cliopatria起始晚84年）'))

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #14 Old Kingdom of Egypt (A C A A A B), #6 Western Qin
#     (typical small state); the S188–S190 Iron Age kingdoms; small kingdoms default to C (G5) with B where a record shows more.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
SC = g('C', 'Farming oases and towns; literacy beyond the scribes.', '农业绿洲与城镇；识字不限于书吏。')
SCN = g('C', 'Pastoral nomads with a royal seat.', '游牧民与王家驻地。')
IRR = g('B', 'Large-scale flood irrigation and dams.', '大规模洪水灌溉与水坝。')
INC = g('B', 'Incense trade revenue.', '乳香贸易收入。')
OSA = g('B', 'Monumental inscriptions and temples in the South Arabian tradition.', '南阿拉伯传统之纪念铭文与神庙。')
GC = g('C', 'Hereditary kingship with officials.', '世袭王权，设官员。')
CU = g('C', 'Temples and inscriptions in the common tradition.', '神庙与铭文，属共同传统。')
TRI = g('C', 'A tributary of a greater power.', '大国之纳贡者。')
RT = {}
RT[SAB] = [CC(INC, g('B', 'Campaigns against Qataban with Awsan.', '联合奥桑征伐盖特班。'), OSA, IRR, g('B', 'Mukarribs over a commonwealth of communities.', '统辖诸社群联合体之穆卡里布。'), SC),
           CC(g('A', 'Incense trade to the Euphrates; the Marib dam.', '乳香贸易远至幼发拉底河；马里卜大坝。'), g('A', 'Karib\'il\'s conquest of South Arabia.', '卡里布伊勒征服南阿拉伯。'), g('B', 'The Awwam and Barran temples.', '阿瓦姆与巴兰神庙。'), IRR,
              g('B', 'Hegemony over vassal kingdoms.', '统辖附庸王国之霸权。'), SC),
           CC(INC, g('C', 'Lost the hegemony to its neighbours.', '霸权失于邻国。'), OSA, IRR, GC, SC),
           CC(g('C', 'Trade diverted to the sea routes.', '贸易转向海路。'), g('C', 'Withstood Aelius Gallus at Marib.', '于马里卜抵御埃利乌斯·加卢斯。'), CU, IRR, le('C', 'rival houses in Marib.', '马里卜诸家争立。'), SC)] + ([] if A1 else [
           CC(g('C', 'Marib under Himyarite kings.', '希木叶尔诸王治下之马里卜。'), TRI, CU, IRR, g('D', 'Ruled by the kings of dhu-Raydan.', '由祖莱丹诸王统治。'), SC),
           CC(g('B', 'New coinage; Sanaa\'s Ghumdan palace.', '新铸币；萨那古姆丹宫。'), g('B', 'Wars with Himyar and Hadramawt.', '与希木叶尔及哈德拉毛交战。'), OSA, IRR, le('C', 'three claimants at once.', '三人同时称王。'), SC),
           CC(g('B', 'Highland agriculture and the Marib dam.', '高地农业与马里卜大坝。'), g('B', 'Sacked Shabwa; fought Aksum.', '攻破舍卜沃；与阿克苏姆交战。'), OSA, IRR, g('C', 'Rival highland dynasties.', '高地诸王朝相争。'), SC)])
if A1:
    RT[SB2] = [CC(g('B', 'New coinage; Sanaa\'s Ghumdan palace.', '新铸币；萨那古姆丹宫。'), g('B', 'Wars with Himyar and Hadramawt.', '与希木叶尔及哈德拉毛交战。'), OSA, IRR, le('C', 'three claimants at once.', '三人同时称王。'), SC),
               CC(g('B', 'Highland agriculture and the Marib dam.', '高地农业与马里卜大坝。'), g('B', 'Sacked Shabwa; fought Aksum.', '攻破舍卜沃；与阿克苏姆交战。'), OSA, IRR, g('C', 'Rival highland dynasties.', '高地诸王朝相争。'), SC)]
RT[MAN] = [CC(g('A', 'The leading caravan state of the incense trade.', '乳香贸易之首要商队国家。'), le('C', 'no wars of its own recorded.', '无自身战争之记载。'), g('B', 'Colonies with temples at Dadan and Delos.', '底但与提洛岛设有神庙之聚居地。'), IRR,
              g('C', 'Kings with a council; no palace or coinage.', '国王与议会共治；无王宫与钱币。'), SC)]
RT[QAT] = [CC(INC, g('C', 'Defeated by Saba and Awsan.', '为萨巴与奥桑所败。'), CU, IRR, GC, SC),
           CC(INC, TRI, CU, IRR, g('D', 'Mukarribs as Sabaean vassals.', '穆卡里布为萨巴附庸。'), SC),
           CC(g('B', 'Myrrh, transit trade and the Harib coinage.', '没药、过境贸易与哈里卜铸币。'), g('B', 'Conquered Ma\'in; took the Bab al-Mandab.', '征服马因；取曼德海峡。'), g('B', 'Timna\'s temples and Hellenistic bronzes.', '提姆纳之神庙与希腊化铜像。'), IRR,
              g('B', 'Codified market law at Timna.', '提姆纳之成文市场法。'), SC),
           CC(INC, g('C', 'Lost Himyar; in coalitions against Saba.', '失希木叶尔；参与反萨巴联盟。'), CU, IRR, GC, SC)]
RT[HAD] = [CC(INC, TRI, CU, IRR, g('D', 'Under the Sabaean state.', '处萨巴国家之下。'), SC),
           CC(g('B', 'Frankincense lands and the ports of Qani\' and Sumhuram.', '乳香产地与卡尼、苏姆胡兰两港。'), g('C', 'Allied against Saba.', '联合抗萨巴。'), g('B', 'Shabwa\'s tower houses and palace.', '舍卜沃之塔楼住宅与宫殿。'), IRR, GC, SC),
           CC(g('B', 'Indian Ocean trade; envoys from Palmyra and India.', '印度洋贸易；巴尔米拉与印度之使节。'), g('C', 'Shabwa sacked by Saba (c. 225).', '舍卜沃为萨巴所破（约225年）。'), CU, IRR, GC, SC)]
RT[AWS] = [CC(g('B', 'Seven thousand hectares irrigated in the Wadi Markha.', '马尔哈河谷灌溉七千公顷。'), g('C', 'Ally of Saba, then destroyed by it.', '先为萨巴盟友，后为其所灭。'), CU, IRR, GC, SC)]
if not A6:
    RT[AW2] = [CC(le('C', 'the Wadi Markha.', '马尔哈河谷。'), le('C', 'no wars recorded.', '无战争记载。'), g('B', 'Royal statues and a deified king.', '王像与被神化之王。'), IRR, le('C', 'kings undated.', '诸王无年代。'), SC)]
RT[LIH] = [CC(g('B', 'Caravan town on the Incense Road; rule over Tayma.', '乳香之路上之商队城；统治泰马。'), le('C', 'no wars recorded.', '无战争记载。'), g('B', 'Colossal royal statues and Dadanitic inscriptions.', '巨型王像与底但语铭文。'),
              g('C', 'Oasis irrigation and rock-cut tombs.', '绿洲灌溉与岩凿墓。'), g('B', 'A council (hajbal) and governors of oases.', '议会（哈杰巴勒）与绿洲总督。'), SC)]
if A5:
    RT[DIL] = [CC(g('A', 'Entrepot of the Gulf between Mesopotamia and Meluhha.', '美索不达米亚与梅卢哈之间之海湾转口港。'), le('C', 'no wars recorded.', '无战争记载。'), g('B', 'The Barbar temple and royal mounds of A\'ali.', '巴尔巴尔神庙与阿阿里王陵。'),
                  g('B', 'Monumental tombs and Dilmun seals.', '宏伟陵墓与迪尔蒙印章。'), le('C', 'two kings named.', '仅知二王名。'), SC)]
RT[QED] = [CC(g('C', 'Camel herding and caravan trade.', '养驼与商队贸易。'), g('C', 'Defeated by Tiglath-Pileser III.', '为提格拉-帕拉萨尔三世所败。'), CU, g('C', 'Camel-riding warfare.', '骑驼作战。'), g('C', 'Queens and a priesthood at Dumah.', '杜马之女王与祭司。'), SCN),
           CC(g('C', 'Caravan trade on the desert routes.', '沙漠商路之商队贸易。'), g('C', 'Revolts crushed by Assyria.', '起事为亚述所平。'), CU, g('C', 'Camel-riding warfare.', '骑驼作战。'), TRI, SCN)] + ([] if A4 else [
           CC(le('C', 'tribes of the desert.', '沙漠诸部。'), le('C', 'raided by Nebuchadnezzar.', '为尼布甲尼撒所袭。'), CU, g('C', 'Camel-riding warfare.', '骑驼作战。'), le('D', 'no ruler named.', '无王见名。'), SCN),
           CC(g('B', 'The incense trade to Gaza under Persia.', '波斯治下通往加沙之乳香贸易。'), le('C', 'no wars recorded.', '无战争记载。'), CU, g('C', 'Camel-riding warfare.', '骑驼作战。'), TRI, SCN)])
RT[HIM] = [CC(g('C', 'Highland farming round Zafar.', '采法尔周围之高地农业。'), g('C', 'Secession from Qataban.', '脱离盖特班。'), CU, IRR, GC, SC),
           CC(g('A', 'Red Sea trade to Azania; "the richest nations" (Pliny).', '红海贸易至阿扎尼亚；“最富之民族”（普林尼）。'), g('B', 'Conquered Saba.', '征服萨巴。'), OSA, IRR, g('B', 'Kings of Saba and dhu-Raydan with vassal princes.', '统辖附庸王侯之萨巴与祖莱丹之王。'), SC),
           CC(g('B', 'Coinage and highland agriculture.', '铸币与高地农业。'), g('B', 'Wars with Saba; took Marib.', '与萨巴交战；取马里卜。'), OSA, IRR, GC, SC),
           CC(g('B', 'Coinage and the Red Sea trade.', '铸币与红海贸易。'), g('B', 'Shared Qataban; fought Saba and Aksum.', '瓜分盖特班；与萨巴及阿克苏姆交战。'), OSA, IRR, GC, SC),
           CC(g('B', 'United South Arabian economy and dams.', '统一之南阿拉伯经济与水坝。'), g('A', 'Unified South Arabia; campaigns into central Arabia.', '统一南阿拉伯；征伐阿拉伯中部。'), OSA, IRR, g('A', 'One crown over Saba, Himyar and Hadramawt.', '萨巴、希木叶尔与哈德拉毛归于一王。'), SC),
           CC(g('B', 'Marib dam repairs; incense in decline.', '修马里卜大坝；乳香贸易衰退。'), g('A', 'Ruled Ma\'add and central Arabia through Kinda.', '经金达统治马阿德与阿拉伯中部。'), g('B', 'Monotheist royal inscriptions; Judaism as state cult.', '一神教王室铭文；犹太教为国家崇拜。'), IRR,
              g('A', 'A kingdom over South and central Arabia.', '统辖南阿拉伯与阿拉伯中部之王国。'), SC),
           CC(g('B', 'Trade with Aksum and Byzantium.', '与阿克苏姆及拜占庭之贸易。'), g('C', 'Aksum installs a king (519).', '阿克苏姆立王（519年）。'), g('B', 'Churches and Christian kings.', '教堂与基督徒国王。'), IRR, g('C', 'Kings under Aksumite influence.', '受阿克苏姆影响之诸王。'), SC),
           CC(g('C', 'Trade routes blocked.', '商路被阻。'), g('C', 'Massacred the garrison; lost to Aksum.', '屠驻军；败于阿克苏姆。'), CU, IRR, g('C', 'A usurper king.', '篡位之王。'), g('D', 'Persecution and massacre at Najran.', '纳季兰之迫害与屠杀。'))]
RT[KIN] = [CC(g('C', 'Pastoral economy of Ma\'add.', '马阿德之游牧经济。'), g('C', 'Tribal revolts against \'Amr.', '诸部反阿姆尔。'), le('C', 'known mainly from later Arabic tradition.', '主要见于后世阿拉伯传统。'), g('C', 'Camel and horse warfare.', '驼马作战。'),
              g('C', 'A Himyarite client over tribal confederations.', '统辖部落联盟之希木叶尔附庸。'), SCN),
           CC(g('C', 'Pastoral economy and raiding.', '游牧经济与劫掠。'), g('B', 'Raided Byzantium; held al-Hira.', '侵拜占庭；据希拉。'), g('B', 'Court poetry (Imru\' al-Qais\'s house).', '宫廷诗歌（伊姆鲁·盖斯之家）。'), g('C', 'Camel and horse warfare.', '驼马作战。'),
              g('C', 'Tribes divided among four sons.', '诸部分予四子。'), SCN)]
RT[ABR] = [CC(g('C', 'Yemen after the war of conquest.', '征服战争后之也门。'), g('B', 'Defeated two Aksumite armies.', '败阿克苏姆两军。'), CU, IRR, g('C', 'Usurper reconciled with Aksum.', '与阿克苏姆和解之篡位者。'), SC),
           CC(g('B', 'Restored the Marib dam.', '修复马里卜大坝。'), g('B', 'Campaigns into central Arabia (552).', '征伐阿拉伯中部（552年）。'), g('B', 'The church of Sanaa; an international conference.', '萨那教堂；国际会议。'), IRR,
              g('B', 'Royal inscriptions and envoys of the great powers.', '王室铭文与列强使节。'), SC)]
RT[NAB] = ([] if A8 else [CC(INC, le('C', 'no wars recorded.', '无战争记载。'), CU, g('C', 'Desert cisterns.', '沙漠蓄水池。'), le('C', 'one king named.', '仅一王见名。'), SCN)]) + [
           CC(g('B', 'Incense routes from Hegra to Gaza.', '自赫格拉至加沙之乳香商路。'), g('C', 'Wars with the Hasmoneans.', '与哈斯蒙尼交战。'), CU, g('B', 'Desert water engineering.', '沙漠水利工程。'), GC, SC),
           CC(g('A', 'Incense trade at its height; Damascus held.', '乳香贸易鼎盛；据大马士革。'), g('B', 'Beat Jannaeus and Antiochus XII.', '败雅奈与安条克十二世。'), g('B', 'Nabataean script and Petra\'s early monuments.', '纳巴泰文字与佩特拉早期纪念建筑。'), g('B', 'Desert water engineering.', '沙漠水利工程。'), GC, SC),
           CC(g('A', 'Petra and Hegra at their height.', '佩特拉与赫格拉之鼎盛。'), g('C', 'A Roman client; defeated Antipas.', '罗马附庸；败安提帕。'), g('A', 'The rock-cut tombs of Petra and Hegra.', '佩特拉与赫格拉之岩凿墓。'), g('B', 'Hydraulic systems of Petra.', '佩特拉之水利系统。'),
              g('B', 'Codified law and royal officials.', '成文法与王室官员。'), SC),
           CC(g('B', 'Trade shifting to Roman sea routes.', '贸易转向罗马海路。'), g('C', 'Auxiliaries for Rome.', '为罗马提供辅助部队。'), g('B', 'Dated inscriptions and temples.', '有纪年之铭文与神庙。'), g('B', 'Hydraulic systems.', '水利系统。'), GC, SC)]
RSRC = {SAB: 'enwiki;' + NEB, MAN: 'enwiki;' + SAR, QAT: 'enwiki;' + NEB, HAD: 'enwiki;' + NEB, AWS: 'enwiki;' + NEB, LIH: 'enwiki;' + LEI, QED: 'enwiki;' + LQD,
        HIM: 'enwiki;' + ROB, KIN: 'enwiki;' + ROI, ABR: 'enwiki;' + SEG, NAB: 'enwiki;' + LNB}
if A1:
    RSRC[SB2] = 'enwiki;' + ARB
if A5:
    RSRC[DIL] = 'enwiki;' + LAU
if not A6:
    RSRC[AW2] = 'enwiki;' + ARB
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
