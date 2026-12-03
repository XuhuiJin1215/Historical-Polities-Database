"""S192 — S3-G06-B8: Achaemenid and Hellenistic Asia (Achaemenids, Seleucids, Cappadocia, Atropatene, Orontid and Artaxiad Armenia, Sophene,
Commagene; adds Paphlagonia, the city-kingdoms of Cyprus, the dynasts of Lycia and the Lycian League), c. 635 BCE – 72 CE.
APPLIED 2026-11-17 with D1–D7 all a (Xuhui: "All approved"). Report notes/sessions/2026-11-17-S192-G06-B8.md. Template: changes/S191_G06_B7.py.
West Asia Rules R1–R8 a (standards v1.51); R3 (Iron Age city-states, two successive rulers in contemporary records) for the Cypriot kingdoms.
Batch size: one batch of about 50 phases by Xuhui's choice (2026-11-17), over the W1 guide of about 45.

Switches (recommendation first; see the report):
  D1 Cappadocia under the Ariobarzanids (95–36 BCE): 'a' one polity: the Cappadocians' election of Ariobarzanes I with the Senate's leave is the
     state's own process (§3.2), a gap 89–85 (Pontic occupation under Ariarathes IX, recorded i5_v1) | 'b' the Ariobarzanid kingdom a new polity from
     95 (the Ariarathid house died out c. 96).
  D2 Sophene: 'a' two polities: the Orontid kingdom of Sophene (c. 260–201) and the kingdom of Zariadres and his heirs (189–95), as Orontid and
     Artaxiad Armenia (S28: a Seleucid strategos of a different branch, §3.3 criterion 1) | 'b' one polity c. 260–95 with a gap 201–189.
  D3 Commagene under Antiochus IV (38–72 CE): 'a' not a span: installed by Caligula, deposed by him and restored by Claudius (T2: appointment and
     removal at will); Nominal end 72 | 'b' a second span 41–72 (the house restored after 24 years, §3.3).
  D4 Artaxiad Armenia 34–30 BCE: 'a' a gap (Antony captured Artavasdes II and garrisoned Armenia; Artaxias II restored by Phraates IV c. 30) |
     'b' continuous (Artaxias II counted from 34).
  D5 The dynasts of Lycia (Kuprlli to Perikle, c. 480–360 BCE): 'a' added (coin legends name successive rulers; Persian tributaries with their own
     succession and wars) | 'b' recorded i1 (Persian satrapal dynasts, as the Hecatomnids, S184 C091).
  D6 The Lycian League (168 BCE – 43 CE): 'a' added (a confederation with standing institutions, I5 v1.12; Rome's free ally, treaty of 46 BCE) |
     'b' recorded i2_t1 (a Roman protectorate).
  D7 Amathus, Marion and Lapethos: 'a' added (coin legends name successive kings: R3 met) | 'b' recorded i4 (reigns dated only by the coins).

Run from the repo root:  python changes/S192_G06_B8.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7')
SW = {k: os.environ.get(f'S192_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S192')
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
ACH, SEL, CAP, ATR, ORA, ARM, SOP, COM = 'P00085', 'P00106', 'P00103', 'P00104', 'P01400', 'P00137', 'P00113', 'P00130'
ASY, MED, NBE, EG26, EG28, EG30, MAC, ROMR, ROME, PTO, PON, PAR, BIT, PER, ATH, TYR, SID = (
    'P00026', 'P00071', 'P00082', 'P00077', 'P00093', 'P00101', 'P00078', 'P00089', 'P00142', 'P00108', 'P00112', 'P00116', 'P01401', 'P00111',
    'P00041', 'P01845', 'P01847')
LEG = [ACH, SEL, CAP, ATR, ORA, ARM, SOP, COM]
TAG = ('S3-G06-B8 (S192): ', 'S3-G06-B8（S192）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')

LAC, LA13, DER, IRAZ, IROR, IRAX, BRZ, ECC, KEEN, ANST, PLEI, HN, KYP, KYP2, IRCY, ELEC, MAR22, SILV, PLB, DGRB, LMV = (
    'livius_achaemenid_kings', 'livius_antiochus_xiii', 'dergipark_ariobarzanids', 'iranica_azarbaijan_iii', 'iranica_orontids',
    'iranica_artaxias_i', 'britannica_zariadres', 'encyclopedia_com_commagene', 'keen_1998_dynastic_lycia', 'anatolian_studies_xanthos_pillar',
    'pleiades_lycian_league', 'historia_numorum_lycia', 'kyprios_markou_coinages', 'kyprios_kings_kingdoms', 'iranica_cyprus_achaemenid',
    'electrum_23_cypriot_kings', 'markou_2022_review', 'silver_amathus_dies', 'polybius_25_2', 'dgrb_morzes_pylaemenes', 'livius_mithridates_v')

# ------------------------------------------------------------------ sources (independent sources read 2026-11-17)
for args in [
        (LAC, 'Livius.org, "Achaemenid Kings" (king list with dates; read through a search extract)', 'https://www.livius.org/articles/dynasty/achaemenids/achaemenid-kings/', DATE,
         'Read through a search extract: Cyrus 559 – November 530; Cambyses II before 31 August 530 – after 18 April 522; Smerdis 11 March – 29 September 522; Darius I 29 September 522 – after 17 November 486; Xerxes I before 1 December 486 – August 465; Artaxerxes I August 465 – after 24 December 424; Xerxes II and Sogdianus early 423; Darius II before 10 January 423 – April 404; Artaxerxes II 3 April 404 – after January 358.'),
        (LA13, 'Livius.org, "Antiochus XIII Asiaticus" (read through a search extract)', 'https://www.livius.org/articles/person/antiochus-xiii-asiaticus/', DATE,
         'Read through a search extract: a Seleucid king who ruled from 69 to 64; c. 75 death of Philip I, the kingdom reduced to Antioch and Beroea; Tigranes II adds the remains of the Seleucid Empire to his realm; 69 Lucullus defeats Tigranes at Tigranocerta and appoints Antiochus XIII ruler of Syria.'),
        (DER, 'Article on the Ariobarzanid dynasty of Cappadocia, Dergipark (Turkish academic journal platform; read through a search extract)', 'https://dergipark.org.tr/en/download/article-file/1115708', DATE,
         'Read through a search extract: the Ariobarzanid dynasty of Cappadocia had four kings, who ruled for some sixty years between ca. 95 and 36 B.C., with several interruptions due to the Mithridatic Wars; ca. 95 B.C. an army led by Sulla restored Ariobarzanes as king.'),
        (IRAZ, 'K. Schippmann, "Azarbaijan iii. Pre-Islamic History", Encyclopaedia Iranica III/2 (read through a search extract)', 'https://iranicaonline.org/articles/azerbaijan-iii', DATE,
         'Read through a search extract: when the Achaemenid empire collapsed, Atropates, the Persian satrap of Media, made himself independent in the northwest of this region in 321 B.C.; a successor known from Greek sources is Artabazanes, contemporary with Antiochus III; according to Strabo and Plutarch the Armenians occupied Atropatene at this time.'),
        (IROR, 'Encyclopaedia Iranica, article on the Orontids (iranicaonline.org ?p=44897; read through a search extract)', 'https://www.iranicaonline.org/?p=44897', DATE,
         'Read through a search extract: following the last Orontes, Armenia was divided between two local generals (strategoi) of Antiochus III, Artaxias in Greater Armenia and Zariadres in Sophene, who became independent kings only after Antiochus\' defeat by the Romans; table: Orontes III (ante 280), Samos (middle 3rd century), Arsames (around 227), Xerxes (around 212), Orontes IV (ante 190), Artaxias and Zariadres (kings since 189).'),
        (IRAX, 'J. R. Russell, "Artaxias I", Encyclopaedia Iranica II/6 (1986) (read through a search extract)', 'https://www.iranicaonline.org/?p=5926', DATE,
         'Read through a search extract: Artaxias I (Arm. Artašēs), reigned 189–160 B.C., founder of the Artaxiad dynasty in Greater Armenia.'),
        (BRZ, 'Encyclopaedia Britannica, "Zariadres" (read through a search extract)', 'https://www.britannica.com/biography/Zariadres', DATE,
         'Read through a search extract: Zariadres, member of the Armenian Orontid dynasty, appointed strategos of Sophene by Antiochus III in 200 BCE; after Antiochus was defeated at Magnesia in 190, Zariadres and Artaxias received permission from Rome to establish themselves as independent kings.'),
        (ECC, 'Encyclopedia.com (Columbia Encyclopedia), "Commagene" (read through a search extract)', 'https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/commagene', DATE,
         'Read through a search extract: Commagene was annexed by Tiberius (AD 17), but a new king, Antiochus IV, was instated by Caligula (AD 38), was soon deposed, and then reinstated (AD 41) by Claudius; Vespasian finally annexed Commagene (AD 72) to the province of Syria.'),
        (KEEN, 'A. G. Keen, Dynastic Lycia: a Political History of the Lycians and their Relations with Foreign Powers, c. 545–362 B.C. (Brill 1998), catalogue record and contents (read through a search extract)', 'https://oeaw.ac.at/resources/Record/993581946104498/Solr', DATE,
         'Read through a search extract: chapters on the Xanthian dynasty, the reign of Kuprlli, the last Xanthian dynasts, Perikle of Limyra, and the end of the dynastic system of rule in Lycia and the beginning of Carian domination (c. 362 B.C.); Kuprlli died sometime around 440 BC (Müseler, abstract).'),
        (ANST, '"The authorship of the inscribed pillar of Xanthos", Anatolian Studies (Cambridge Core; read through a search extract)', 'https://resolve.cambridge.org/core/journals/anatolian-studies/article/authorship-of-the-inscribed-pillar-of-xanthos/0B9A9EC919BA01034B8435DFB9922C84', DATE,
         'Read through a search extract: Mørkholm and Zahle date Erbbina only very generally between 400 and 360, but the evidence would suggest a much narrower range from the 390s to ca. 380.'),
        (PLEI, 'R. Horne and J. Becker, "Lycian League", Pleiades (read through a search extract)', 'https://pleiades.stoa.org/places/68843864', DATE,
         'Read through a search extract: perhaps formed to protest the annexation of Lycia by Rhodes, by 168–7 BCE the league appears to have gained quasi-autonomy under the domination of Rome; the league was a party to a treaty with Iulius Caesar in 46 BCE; by 43 CE the region was annexed by Claudius into the province of Lycia.'),
        (HN, 'B. V. Head, Historia Numorum (2nd ed. 1911), "Lycia" (snible.org transcription; read through a search extract)', 'https://snible.org/coins/hn/lycia.html', DATE,
         'Read through a search extract: in 168 the Romans restored to the Lycians their full freedom, and the Lycian towns formed themselves into an independent League under Roman auspices (Livy xliv. 15; Polybius xxx. 5), which lasted until Claudius, A.D. 43, made the country into a province with Pamphylia.'),
        (KYP, 'E. Markou, "Coinages of the kings of Cyprus from the Archaic to the early Hellenistic period", Kyprios Character (National Hellenic Research Foundation)', 'https://kyprioscharacter.eie.gr/en/scientific-texts/details/numismatics/coinages-of-kings-of-cyprus-from-archaic-to-early-hellenistic-period', DATE,
         'Read with the web-fetch tool: kings by kingdom with dates — Kition: Baalmilk I after 480, Ozibaal, Baalmilk II, Baalrom c. 400, Milkyaton 392/391–362/1, Pumayyaton 362/361–312 (put to death by Ptolemy in 312); Salamis: Evelthon and successors, Evagoras I from 411, Nikokles 374/373, Evagoras II c. 354/353, Pnytagoras, Nikokreon after 332 to 310/309; Amathous: Lysandros 380–370, Epipalos 370–360, Androkles; Marion: Sasmas, Stasioikos I and Timocharis, Stasioikos II arrested 312; Lapethos: Demonikos I c. 500, Sidqmilk, Demonikos II, Praxippos; Paphos coinage to 310/309; Ptolemy abolished the kingdoms between 312 and 306.'),
        (KYP2, 'Kyprios Character, "Kings and kingdoms" (National Hellenic Research Foundation; read through a search extract)', 'https://kyprioscharacter.eie.gr/en/t/A5', DATE,
         'Read through a search extract: the first clear mention of names of kings and kingdoms is dated in 673 BC; the kingdoms ceased to exist around 310 BC, when they were annihilated by Ptolemy I Soter.'),
        (IRCY, 'A. Zournatzi, "Cyprus in the Achaemenid period", Encyclopaedia Iranica (2011) (read through a search extract)', 'https://www.iranicaonline.org/articles/cyprus', DATE,
         'Read through a search extract: the kings of Cyprus reportedly submitted willingly to Cyrus II and offered military assistance; their history under Achaemenid rule until their abolition by the Ptolemies at the end of the fourth century is poorly documented.'),
        (ELEC, 'Article on Assyrian and Persian kings and the Cypriot kings, Electrum 23 (2016), 25–49 (read through a search extract)', 'https://ejournals.eu/en/journal_article_files/full_text/018ecec1-584d-7283-91e2-489e1f0e0703/download', DATE,
         'Read through a search extract: at the end of the fourth century BC all the Cypriot kingdoms vanished in the wars of Ptolemy and Antigonus; Pumayyaton of Kition was executed, Praxippus of Lapithus and Stasioecus of Marion were arrested by Ptolemy, and Marion was wiped out.'),
        (MAR22, 'E. Markou, review of the Cypriot coinage corpus (2022), National Hellenic Research Foundation repository (read through a search extract)', 'https://helios-eie.ekt.gr/EIE/bitstream/10442/18258/1/Markou_2022_A.pdf', DATE,
         'Read through a search extract: the royal name Epipalos of Amathous is to be corrected to Apipalos; the patronymic of king Sasmas of Marion, read as Doxandros, is amended to Lysandros.'),
        (SILV, 'SILVER die-study database, "Amathus" (silver.kbr.be; read through a search extract)', 'https://silver.kbr.be/Amathus', DATE,
         'Read through a search extract: Amathus coin series of Wroikos? (460–450 BCE), an uncertain king (450–430), Evagoras I (391–386), Zotimos? (385–380), Lysandros (380–370), Epipalos (370–360) and Rhoikos (c. 350 BCE).'),
        (PLB, 'Polybius, Histories 25.2, the peace of 179 BCE (LacusCurtius, W. R. Paton translation; read through a search extract)', 'https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Polybius/25*.html', DATE,
         'Read through a search extract: peace between Eumenes, Prusias and Ariarathes on the one hand and Pharnaces and Mithridates on the other; out of the money he carried off from Morzius and Ariarathes, Pharnaces shall repay nine hundred talents.'),
        (DGRB, 'W. Smith (ed.), Dictionary of Greek and Roman Biography and Mythology, "Morzes" and "Pylaemenes" (Perseus; read through search extracts)', 'https://cts.perseids.org/read/pdlrefwk/viaf88890045/003/perseus-eng1/M.morzes_1', DATE,
         'Read through search extracts: Morzes or Morzias, a king of Paphlagonia who fought against the Romans in the Gallo-Graecian war (189 BC) and was indemnified in the treaty imposed on Pharnaces; at the death of Pylaemenes the race of the ancient kings of Paphlagonia appears to have become extinct, and he was said to have bequeathed his kingdom to Mithridates V (Justin 38.5).'),
        (LMV, 'Livius.org, "Mithridates V Euergetes" (read through a search extract)', 'https://www.livius.org/articles/person/mithridates-v-euergetes/', DATE,
         'Read through a search extract: Mithridates V Euergetes, king of Pontus 152/151–120, fought Ariarathes VI of Cappadocia and forced the Paphlagonian ruler Pylaemenes to bequeath his kingdom to him.')]:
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

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API; hand points marked)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.pasargadae', 'Pasargadae', '帕萨尔加德', 'Pasargadae, Fars', '法尔斯省帕萨尔加德', 'IRN', '30.2', '53.179', 'Q230025', 'Cyrus II\'s capital in Fars', '居鲁士二世于法尔斯之都'),
        ('place.seleucia_tigris', 'Seleucia on the Tigris', '底格里斯河畔塞琉西亚', 'Tell Umar, Baghdad Governorate', '巴格达省泰勒欧迈尔', 'IRQ', '33.094', '44.522', 'Q1136681', 'Seleucus I\'s capital on the Tigris', '塞琉古一世于底格里斯河畔之都'),
        ('place.artaxata', 'Artaxata', '阿尔塔沙特', 'Artashat, Ararat', '阿拉拉特省阿尔塔沙特', 'ARM', '39.885', '44.576', 'Q706215', 'Capital founded by Artaxias I on the Araxes', '阿尔塔什斯一世于阿拉斯河畔所建之都'),
        ('place.armavir_ancient', 'Armavir', '阿尔马维尔', 'Armavir (ancient site), Armavir Province', '阿尔马维尔省阿尔马维尔古城', 'ARM', '40.082', '44.033', 'Q13052201', 'The Orontid capital (Greek inscriptions of Orontes IV)', '奥龙特斯王朝之都（奥龙特斯四世之希腊文铭文）'),
        ('place.arsamosata', 'Arsamosata', '阿尔萨莫萨塔', 'Haraba, Elazığ (flooded by the Keban reservoir)', '埃拉泽省哈拉巴（没于凯班水库）', 'TUR', '38.661', '39.511', 'Q646120', 'Royal city of Sophene founded by Arsames', '阿尔萨梅斯所建索菲尼王城'),
        ('place.salamis_cyprus', 'Salamis', '萨拉米斯', 'Salamis, near Famagusta', '法马古斯塔附近之萨拉米斯', 'CYP', '35.183', '33.9', 'Q767089', 'Capital of the kingdom of Salamis on the east coast of Cyprus', '塞浦路斯东岸萨拉米斯王国之都'),
        ('place.kition', 'Kition', '基提翁', 'Larnaca', '拉纳卡', 'CYP', '34.923', '33.63', 'Q1743884', 'The Phoenician city-kingdom of Cyprus', '塞浦路斯之腓尼基城邦王国'),
        ('place.palaepaphos', 'Palaepaphos', '旧帕福斯', 'Kouklia, Paphos District', '帕福斯区库克利亚', 'CYP', '34.707', '32.573', '', 'Capital of the kingdom of Paphos and the sanctuary of Aphrodite Paphia (hand point: the village of Kouklia)', '帕福斯王国之都与帕福斯阿佛洛狄忒圣所（手定坐标：取库克利亚村）'),
        ('place.amathus', 'Amathus', '阿马苏斯', 'Amathus, Limassol District', '利马索尔区阿马苏斯', 'CYP', '34.712', '33.142', 'Q2343313', 'The Eteocypriot city-kingdom on the south coast of Cyprus', '塞浦路斯南岸之伊特拉塞浦路斯城邦王国'),
        ('place.marion', 'Marion', '马里昂', 'Polis Chrysochous, Paphos District', '帕福斯区波利斯克里索胡斯', 'CYP', '35.038', '32.433', 'Q1466831', 'City-kingdom of north-western Cyprus, destroyed by Ptolemy I (312 BCE)', '塞浦路斯西北之城邦王国，前312年为托勒密一世所毁'),
        ('place.lapethos', 'Lapethos', '拉佩索斯', 'Lambousa, near Lapithos (Lapta), Kyrenia District', '凯里尼亚区拉皮索斯（拉普塔）附近之兰布萨', 'CYP', '35.337', '33.174', '', 'City-kingdom of the north coast of Cyprus (hand point: the town of Lapithos; the site of Lambousa lies on the coast about 3 km to the north)', '塞浦路斯北岸之城邦王国（手定坐标：取拉皮索斯镇；兰布萨遗址在其北约3公里之海岸）'),
        ('place.xanthos', 'Xanthos', '克桑托斯', 'Kınık, Antalya Province', '安塔利亚省克纳克', 'TUR', '36.356', '29.319', 'Q464936', 'The chief city of Lycia and seat of its dynasts', '吕基亚首城与王侯驻地'),
        ('place.limyra', 'Limyra', '利米拉', 'Limyra, near Finike, Antalya Province', '安塔利亚省菲尼凯附近之利米拉', 'TUR', '36.343', '30.171', 'Q780117', 'Seat of Perikle, dynast of eastern Lycia', '东吕基亚王侯佩里克勒之驻地'),
        ('place.gangra', 'Gangra', '冈格拉', 'Çankırı', '昌克勒', 'TUR', '40.599', '33.619', 'Q209925', 'Seat of the Paphlagonian kings (Strabo)', '帕夫拉戈尼亚诸王之驻地（斯特拉波）')]:
    if (pid_ in ('place.amathus', 'place.marion', 'place.lapethos') and not A7) or (pid_ in ('place.xanthos', 'place.limyra') and not A5):
        continue  # used only by the D7 a / D5 a adds
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.mazaca', '38.722', '35.487', 'Q10439273'), ('place.samosata', '37.579', '38.481', ''),
                            ('place.tigranocerta', '38.142', '41.001', 'Q720583'), ('place.carcathiocerta', '38.257', '40.085', 'Q1023322')):
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S192)')
if A5:
  d.add_term('titles', id='title.dynast', en='Dynast', zh='王侯', gender='m', source=W,
           note_en='A hereditary local ruler under an overlord who coins and makes war in his own name (the dynasts of Lycia, Lycian khñtawata)',
           note_zh='宗主之下以己名铸币、作战之世袭地方统治者（吕基亚诸王侯，吕基亚语khñtawata）')
if A5:
  d.add_term('languages', id='lang.lycian', en='Lycian', zh='吕基亚语', parent='lang.anatolian', level='language', iso639_3='xlc', source=W,
           note_en='The Anatolian language of the Lycian inscriptions and coin legends (5th–4th centuries BCE)', note_zh='吕基亚铭文与钱币铭文之安纳托利亚语（前5—前4世纪）')
if A7:
  d.add_term('languages', id='lang.eteocypriot', en='Eteocypriot', zh='伊特拉塞浦路斯语', parent='', level='language', iso639_3='ecy', source=W,
           note_en='The pre-Greek language of Amathus, written in the Cypriot syllabary; unclassified', note_zh='阿马苏斯之前希腊语言，以塞浦路斯音节文字书写；系属未定')
if A5 or A6:
  d.add_term('ethnic_groups', id='eth.lycian', en='Lycian', zh='吕基亚', parent='eth.anatolian_peoples', level='people', source=W,
           note_en='The people of Lycia (Trm̃mili)', note_zh='吕基亚之民（特米利人）')
d.add_term('ethnic_groups', id='eth.paphlagonian', en='Paphlagonian', zh='帕夫拉戈尼亚', parent='eth.anatolian_peoples', level='people', source=W,
           note_en='The people of Paphlagonia on the Black Sea coast of Anatolia', note_zh='安纳托利亚黑海沿岸帕夫拉戈尼亚之民')

# ------------------------------------------------------------------ 1. adds (S184 C085, C092, C100; tests of S184 C085 and C092; splits D1 b, D2 a)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
CYP_R3 = ('Under the West Asia Rule R3 (standards v1.51) the Cypriot city-kingdoms are tested one by one: contemporary records name at least two successive kings. ',
          '依西亚规则R3（标准v1.51），塞浦路斯城邦王国逐一检验：同时代记载须载至少两位相继之王。')
CYP_END = ('Ptolemy I abolished the Cypriot kingdoms between 312 and 306 BCE (Markou; Electrum 23).', '托勒密一世于前312至前306年间废除塞浦路斯诸王国（马尔库；《Electrum》第23卷）。')

# --- Salamis (C085)
SL_EN = ('S184 C085. The kingdom of Salamis on the east coast of Cyprus, the leading Greek city-kingdom of the island, whose kings traced their house to Teucer. '
         'Starts in 673 BCE, when "Kisu, king of Sillu\'a" appears among the ten kings of Cyprus in Esarhaddon\'s list (the seven unnamed kings of Sargon II\'s stele of 707 are noted); '
         'tributary to Assyria, then to Amasis of Egypt (c. 569–526), it submitted to the Persians in 526. Evelthon (c. 530) struck the first Cypriot coins; Onesilus led the Cypriot '
         'rising of 499–497 and his brother Gorgus was restored by the Persians. The Tyrian Abdemon seized the throne c. 415 (a gap); the Teucrid Evagoras I recovered it in 411, ruled '
         'most of Cyprus and fought Artaxerxes II for ten years (390–381). Nicocles, Evagoras II, Pnytagoras and Nicocreon followed; Nicocreon joined Alexander (332) and then Ptolemy I. '
         'Ends in 310 BCE with Nicocreon\'s death, when Ptolemy gave Salamis to his brother Menelaus (an outsider appointed by the overlord, V1). ' + CYP_R3[0] + CYP_END[0] + ' '
         + T_A[0] + 'Esarhaddon\'s prism (673) and the royal coinage from Evelthon.')
SL_ZH = ('S184 C085。塞浦路斯东岸之萨拉米斯王国，为岛上首要之希腊城邦王国，其王室自称出于透克洛斯。以前673年为始：是年“西卢阿王基苏”列于以撒哈顿所载塞浦路斯十王之中（萨尔贡二世前707年石碑之七位无名王附记）；'
         '先后向亚述与埃及阿玛西斯（约前569—前526年）纳贡，前526年降于波斯。埃维尔松（约前530年）首铸塞浦路斯钱币；奥涅西洛斯领导前499—前497年之塞浦路斯起事，其兄戈尔戈斯为波斯所复立。'
         '约前415年推罗人阿卜德蒙夺位（中断）；透克洛斯家之埃瓦戈拉斯一世于前411年复位，统治塞浦路斯大部，与阿尔塔薛西斯二世交战十年（前390—前381年）。其后为尼科克勒斯、埃瓦戈拉斯二世、普尼塔戈拉斯与尼科克瑞翁；'
         '尼科克瑞翁归附亚历山大（前332年），后归托勒密一世。前310年尼科克瑞翁死，托勒密以其弟墨涅拉俄斯治萨拉米斯（宗主所立之外人，V1）而终。' + CYP_R3[1] + CYP_END[1]
         + T_A[1] + '以撒哈顿棱柱（前673年）与埃维尔松以来之王室钱币。')
SL2_EN = ('After a gap (415–411 BCE: the Tyrian Abdemon seized the throne), Evagoras I of the Teucrid house took Salamis back with a small band (411); the same house and kingship '
          'returned after four years (§3.3).')
SL2_ZH = '经中断（前415—前411年：推罗人阿卜德蒙夺位）后，透克洛斯家之埃瓦戈拉斯一世率少数随从夺回萨拉米斯（前411年）；同一王室与王权于四年后恢复（§3.3）。'
SAL = add('sal', {'evidence_tier': 'A', 'present_day_codes': 'CYP', 'name_en': 'Salamis', 'name_zh': '萨拉米斯', 'qualifier_en': 'Cyprus', 'qualifier_zh': '塞浦路斯',
                  'enwiki': 'Salamis, Cyprus', 'wikidata': 'Q767089', 'founder_en': '', 'founder_zh': ''},
          [SP(-673, -415, 'enwiki;' + KYP + ';' + KYP2, SL_EN, SL_ZH, sp='exact'), SP(-411, -310, 'enwiki;' + KYP, SL2_EN, SL2_ZH, sp='exact', ep='exact', tag=False)],
          [P(-673, -526, 'Under Assyrian and Egyptian overlords', '亚述与埃及宗主治下',
             'From Kisu\'s tribute in Esarhaddon\'s list (673 BCE): tribute to Assyria, Amasis\' rule over Cyprus (c. 569) and Evelthon\'s first coinage, until the submission to Persia (526 BCE).',
             '自基苏列名以撒哈顿贡表（前673年）起：向亚述纳贡，阿玛西斯统治塞浦路斯（约前569年），埃维尔松首铸钱币，至降于波斯（前526年）止。'),
           P(-526, -415, 'Under the Persian kings', '波斯诸王治下',
             'From the submission to Cambyses II (526 BCE): the Cypriot rising under Onesilus (499–497), Gorgus\' ships at Salamis in Attica (480), until Abdemon seized the throne (c. 415 BCE).',
             '自降于冈比西斯二世（前526年）起：奥涅西洛斯领导之塞浦路斯起事（前499—前497年），戈尔戈斯之舰队参与阿提卡萨拉米斯之战（前480年），至阿卜德蒙夺位（约前415年）止。'),
           P(-411, -374, 'Evagoras I', '埃瓦戈拉斯一世',
             'From Evagoras I\'s recovery of the throne (411 BCE): alliance with Athens, Cnidus (394), rule over most of Cyprus and the war with Artaxerxes II (390–381), until his assassination (374 BCE).',
             '自埃瓦戈拉斯一世复位（前411年）起：与雅典结盟，尼多斯之战（前394年），统治塞浦路斯大部，与阿尔塔薛西斯二世交战（前390—前381年），至其遇刺（前374年）止。'),
           P(-374, -310, 'Nicocles to Nicocreon', '尼科克勒斯至尼科克瑞翁',
             'From Nicocles\' accession (374 BCE): Evagoras II and Pnytagoras, the Cypriot kings\' submission to Alexander (332), Nicocreon under Ptolemy I, until Nicocreon\'s death (310 BCE).',
             '自尼科克勒斯即位（前374年）起：埃瓦戈拉斯二世与普尼塔戈拉斯，塞浦路斯诸王归附亚历山大（前332年），尼科克瑞翁归托勒密一世，至尼科克瑞翁死（前310年）止。')],
          'enwiki;' + KYP, TAG[0] + 'S184 C085 (R3: Esarhaddon\'s list and the royal coinage)')

# --- Paphos (C085)
PA_EN = ('S184 C085. The kingdom of Paphos in south-western Cyprus, ruled from Palaepaphos (Kouklia) by kings who were also high priests of Aphrodite Paphia. Starts in 673 BCE with '
         '"Itūandar (Etewandros), king of Pappa" in Esarhaddon\'s list (his name also on objects from Kourion); its coinage begins at the end of the 6th century (Stasandros, Onasi-, Timarchos, '
         'Nicocles). Palaepaphos was besieged by the Persians in the rising of 499–498. The last king, Nicocles, founded Nea Paphos and joined Antigonus against Ptolemy. Ends c. 309 BCE, when '
         'Ptolemy I forced Nicocles to kill himself (Paphian coinage to 310/309, Markou). Only Etewandros and Nicocles can be tied to known years; the coin kings are named in this note (A.2). '
         + CYP_R3[0] + CYP_END[0] + ' ' + T_A[0] + 'Esarhaddon\'s prism (673) and the royal coinage.')
PA_ZH = ('S184 C085。塞浦路斯西南之帕福斯王国，以旧帕福斯（库克利亚）为都，其王兼帕福斯阿佛洛狄忒之大祭司。以前673年为始：以撒哈顿贡表载“帕帕王伊图安达尔（埃特万德罗斯）”（其名亦见于库里翁出土器物）；'
         '其钱币始于前6世纪末（斯塔桑德罗斯、奥纳西某、提马尔霍斯、尼科克勒斯）。前499—前498年起事中旧帕福斯为波斯所围。末王尼科克勒斯建新帕福斯，并联安提柯抗托勒密。'
         '约前309年托勒密一世迫尼科克勒斯自尽而终（帕福斯钱币至前310/309年，马尔库）。可系于确知之年者仅埃特万德罗斯与尼科克勒斯；钱币诸王列于此注（A.2）。' + CYP_R3[1] + CYP_END[1]
         + T_A[1] + '以撒哈顿棱柱（前673年）与王室钱币。')
PAP = add('pap', {'evidence_tier': 'A', 'present_day_codes': 'CYP', 'name_en': 'Paphos', 'name_zh': '帕福斯', 'qualifier_en': 'Cyprus', 'qualifier_zh': '塞浦路斯',
                  'enwiki': 'Paphos (ancient city-state)', 'wikidata': 'Q55339028', 'founder_en': '', 'founder_zh': ''},
          [SP(-673, -309, 'enwiki;' + KYP + ';' + KYP2, PA_EN, PA_ZH, sp='exact')],
          [P(-673, -526, 'Under Assyrian and Egyptian overlords', '亚述与埃及宗主治下',
             'From Etewandros\' tribute in Esarhaddon\'s list (673 BCE): the priest-kings of Aphrodite Paphia under Assyria and Amasis of Egypt, until the submission to Persia (526 BCE).',
             '自埃特万德罗斯列名以撒哈顿贡表（前673年）起：亚述与埃及阿玛西斯治下帕福斯阿佛洛狄忒之祭司王，至降于波斯（前526年）止。'),
           P(-526, -332, 'Under the Persian kings', '波斯诸王治下',
             'From the submission to Cambyses II (526 BCE): the Persian siege of Palaepaphos in the rising of 499–498 and the royal coinage, until the Cypriot kings joined Alexander at Tyre (332 BCE); no datable turning point of Paphos itself divides it.',
             '自降于冈比西斯二世（前526年）起：前499—前498年起事中波斯围旧帕福斯，王室铸币，至塞浦路斯诸王于推罗归附亚历山大（前332年）止；帕福斯本身无可系年之转折。'),
           P(-332, -309, 'Nicocles', '尼科克勒斯',
             'From the Cypriot kings\' submission to Alexander (332 BCE): Nicocles founds Nea Paphos and sides with Antigonus, until Ptolemy I forced him to die (c. 309 BCE).',
             '自塞浦路斯诸王归附亚历山大（前332年）起：尼科克勒斯建新帕福斯并附安提柯，至托勒密一世迫其死（约前309年）止。')],
          'enwiki;' + KYP, TAG[0] + 'S184 C085 (R3: Esarhaddon\'s list and the royal coinage)')

# --- Lapethos (C085 test; D7)
COIN = ('Reigns are dated by the coin series only (Markou, SILVER); ', '诸王在位年代仅据钱币系列（马尔库、SILVER）；')
if A7:
    LP_EN = ('S184 C085 (tested; S192 D7 a). The kingdom of Lapethos (Lapathus) on the north coast of Cyprus, ruled in the 5th and 4th centuries by kings with Phoenician names. '
             'Starts c. 500 BCE with the first king named in its coin legends, Demonikos I (the uninscribed coins are of the same years); Sidqmelek ("king of Lapethos" in Phoenician, '
             'c. 450–425), Andr- and Demonikos II (c. 388), Barik-Shamash (c. 350) and Praxippos followed. Ends in 312 BCE, when Ptolemy I arrested Praxippos (Diodorus; Electrum 23). '
             + COIN[0] + 'only Demonikos I, Sidqmelek, Demonikos II and Praxippos are entered. ' + CYP_R3[0] + T_A[0] + 'the royal coin legends from c. 500.')
    LP_ZH = ('S184 C085（检验；S192 D7 a）。塞浦路斯北岸之拉佩索斯（拉帕苏斯）王国，前5—前4世纪由腓尼基名之王统治。以约前500年其钱币铭文所载首王德谟尼科斯一世为始（无铭文钱币同时）；'
             '其后为西德克梅勒克（腓尼基文“拉佩索斯王”，约前450—前425年）、安德尔某与德谟尼科斯二世（约前388年）、巴里克-沙马什（约前350年）与普拉克西波斯。'
             '前312年托勒密一世拘普拉克西波斯而终（狄奥多罗斯；《Electrum》第23卷）。' + COIN[1] + '仅列德谟尼科斯一世、西德克梅勒克、德谟尼科斯二世与普拉克西波斯。' + CYP_R3[1] + T_A[1] + '约前500年以来之王室钱币铭文。')
    LAP = add('lap', {'evidence_tier': 'A', 'present_day_codes': 'CYP', 'name_en': 'Lapethos', 'name_zh': '拉佩索斯', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Lapathus', 'wikidata': 'Q56480067', 'founder_en': '', 'founder_zh': ''},
              [SP(-500, -312, 'enwiki;' + KYP + ';' + ELEC, LP_EN, LP_ZH, cert='probable', ep='exact')],
              [P(-500, -312, 'Kingdom of Lapethos', '拉佩索斯王国',
                 'From the first coins of Demonikos I (c. 500 BCE): Phoenician-named kings under the Persians, Sidqmelek and Demonikos II, until Ptolemy I arrested Praxippos (312 BCE); no datable turning point divides it.',
                 '自德谟尼科斯一世之首批钱币（约前500年）起：波斯治下腓尼基名诸王，西德克梅勒克与德谟尼科斯二世，至托勒密一世拘普拉克西波斯（前312年）止；其间无可系年之转折。')],
              'enwiki;' + KYP, TAG[0] + 'S184 C085 tested, R3 met by the coin legends (S192 D7 a)')
else:
    LAP = None

# --- the dynasts of Lycia (C092 test; D5)
if A5:
    LY_EN = ('S184 C092 (tested; S192 D5 a). The dynasts of Lycia, rulers of Xanthos and much of western Lycia under the Persian kings, who coined in their own names with Lycian legends, '
             'built the dynastic tombs of Xanthos and made war on the other Lycian rulers. There was no satrap in Lycia (Keen); the dynasts paid tribute to Persia and for some decades to Athens. '
             'Starts c. 480 BCE with Kuprlli, the first ruler certain in the coin legends (Kybernis, who led the Lycian ships against Greece in 480, is noted); Kheriga (the Inscribed Pillar), Kherei '
             'and Erbbina followed (to c. 380). Perikle of Limyra, "king of Lycia", then took the Xanthos valley from Arttumpara and Mithrapata and ruled all Lycia in the Satraps\' Revolt (a change '
             'of house: a phase). Ends c. 360 BCE, when Lycia passed through Autophradates to Mausolus of Caria (Keen: the end of the dynastic system, c. 362). '
             'The Lycian League of 168 BCE is a separate polity (§3.3: more than 25 years later). ' + T_A[0] + 'the coin legends of Kuprlli and the Xanthian inscriptions.')
    LY_ZH = ('S184 C092（检验；S192 D5 a）。吕基亚诸王侯，在波斯诸王治下统治克桑托斯及吕基亚西部大部，以吕基亚文铭文以己名铸币，营建克桑托斯王陵，并与吕基亚其他统治者交战。'
             '吕基亚不设萨特拉普（基恩）；诸王侯向波斯纳贡，数十年间亦向雅典纳贡。以约前480年钱币铭文首位确知之统治者库普尔利为始（前480年率吕基亚舰队攻希腊之基贝尔尼斯附记）；'
             '其后为赫里加（铭文柱）、赫雷与埃尔比纳（至约前380年）。其后利米拉之佩里克勒（“吕基亚王”）自阿尔图姆帕拉与米特拉帕塔手中夺取克桑托斯河谷，于总督叛乱中统治全吕基亚（换家：分阶段）。'
             '约前360年吕基亚经奥托弗拉达特斯转归卡里亚之摩索拉斯而终（基恩：王侯体制之终结，约前362年）。前168年之吕基亚同盟为另一政权（§3.3：逾25年）。' + T_A[1] + '库普尔利之钱币铭文与克桑托斯铭文。')
    LYC = add('lyc', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Lycia', 'name_zh': '吕基亚', 'qualifier_en': 'dynasts', 'qualifier_zh': '王侯时期',
                      'enwiki': 'Lycia', 'wikidata': '', 'founder_en': 'Kuprlli', 'founder_zh': '库普尔利'},
              [SP(-480, -360, 'enwiki;' + KEEN + ';' + ANST, LY_EN, LY_ZH, cert='probable')],
              [P(-480, -380, 'Dynasty of Xanthos', '克桑托斯王朝',
                 'From Kuprlli\'s first coins (c. 480 BCE): the Xanthian dynasts Kuprlli, Kheriga, Kherei and Erbbina, tributaries of Persia and for a time of Athens, until Perikle of Limyra took the Xanthos valley (c. 380 BCE).',
                 '自库普尔利之首批钱币（约前480年）起：克桑托斯王侯库普尔利、赫里加、赫雷与埃尔比纳，向波斯纳贡并一度向雅典纳贡，至利米拉之佩里克勒夺取克桑托斯河谷（约前380年）止。'),
               P(-380, -360, 'Perikle of Limyra', '利米拉之佩里克勒',
                 'From Perikle\'s conquest of the Xanthos valley (c. 380 BCE): one king over Lycia, the war with Telmessos and the Satraps\' Revolt, until Lycia passed to Mausolus of Caria (c. 360 BCE).',
                 '自佩里克勒夺取克桑托斯河谷（约前380年）起：一王统治吕基亚，与特尔梅索斯交战并参与总督叛乱，至吕基亚归卡里亚之摩索拉斯（约前360年）止。')],
              'enwiki;' + KEEN, TAG[0] + 'S184 C092 tested (S192 D5 a)')
else:
    LYC = None

# --- Kition (C085)
KI_EN = ('S184 C085. The Phoenician kingdom of Kition (Larnaca) in south-eastern Cyprus, founded by Tyre (a "governor of Qarthadasht, servant of Hiram" in the 8th century). '
         'Starts c. 479 BCE with Baalmilk I, the first king of a line named in Phoenician inscriptions and coin legends (Damusi, "king of Qartihadasti" in Esarhaddon\'s list of 673, is noted: '
         'the identification of Qartihadasti with Kition is disputed). Ozibaal took Idalion (c. 450; the kings became "of Kition and Idalion"); Baalmilk II and Baalrom followed; Milkyaton '
         '(392/391–362/361) opposed Evagoras I; Pumayyaton (362/361–312) bought Tamassos. Ends in 312 BCE, when Ptolemy I put Pumayyaton to death and burned the temples. '
         + COIN[0] + 'Ozibaal and Baalmilk II are not entered. ' + CYP_R3[0] + T_A[0] + 'Phoenician royal inscriptions and coin legends from c. 479.')
KI_ZH = ('S184 C085。塞浦路斯东南之腓尼基基提翁王国（拉纳卡），由推罗所建（前8世纪有“卡尔塔达什特总督，希兰之仆”）。以约前479年巴尔米勒克一世为始，其家诸王见于腓尼基文铭文与钱币铭文'
         '（以撒哈顿前673年贡表中之“卡尔提哈达斯提王达穆西”附记：卡尔提哈达斯提是否即基提翁有争议）。奥兹巴尔取伊达利翁（约前450年；王号称“基提翁与伊达利翁之王”）；其后为巴尔米勒克二世与巴尔罗姆；'
         '米尔克亚通（前392/391—前362/361年）抗埃瓦戈拉斯一世；普迈亚通（前362/361—前312年）购得塔马索斯。前312年托勒密一世处死普迈亚通并焚神庙而终。' + COIN[1] + '奥兹巴尔与巴尔米勒克二世未列。'
         + CYP_R3[1] + T_A[1] + '约前479年以来之腓尼基文王室铭文与钱币铭文。')
KIT = add('kit', {'evidence_tier': 'A', 'present_day_codes': 'CYP', 'name_en': 'Kition', 'name_zh': '基提翁', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Kition', 'wikidata': 'Q1743884', 'founder_en': 'Baalmilk I', 'founder_zh': '巴尔米勒克一世'},
          [SP(-479, -312, 'enwiki;' + KYP + ';' + ELEC, KI_EN, KI_ZH, ep='exact')],
          [P(-479, -392, 'Baalmilk I to Baalrom', '巴尔米勒克一世至巴尔罗姆',
             'From Baalmilk I (c. 479 BCE): the conquest of Idalion (c. 450) and kings "of Kition and Idalion" under the Persians, until Milkyaton\'s accession (392 BCE).',
             '自巴尔米勒克一世（约前479年）起：征服伊达利翁（约前450年），波斯治下之“基提翁与伊达利翁之王”，至米尔克亚通即位（前392年）止。'),
           P(-392, -312, 'Milkyaton and Pumayyaton', '米尔克亚通与普迈亚通',
             'From Milkyaton\'s accession (392 BCE): the war against Evagoras I, Pumayyaton\'s purchase of Tamassos (c. 350) and gold coinage, until Ptolemy I executed Pumayyaton (312 BCE).',
             '自米尔克亚通即位（前392年）起：与埃瓦戈拉斯一世交战，普迈亚通购得塔马索斯（约前350年）并铸金币，至托勒密一世处死普迈亚通（前312年）止。')],
          'enwiki;' + KYP, TAG[0] + 'S184 C085 (R3: Phoenician inscriptions and coin legends)')

# --- Marion and Amathus (C085 tests; D7)
if A7:
    MR_EN = ('S184 C085 (tested; S192 D7 a). The kingdom of Marion in north-western Cyprus, rich in the gold and copper of the Limni mines and trading with Athens. Starts c. 470 BCE '
             'with Sasmas son of Lysandros (formerly read Doxandros; Markou 2022), the first king named in its coin legends (Buthytes, "king of Nuria" in Esarhaddon\'s list of 673, is '
             'noted: the identification of Nuria with Marion is uncertain); Stasioikos I and Timocharis (c. 400–380) and Stasioikos II followed. Ends in 312 BCE, when Ptolemy I arrested '
             'Stasioikos II, who had sided with Antigonus, razed Marion and moved its people to Nea Paphos. ' + COIN[0] + 'Stasioikos I is not entered (his order against Timocharis is uncertain). '
             + CYP_R3[0] + T_A[0] + 'the royal coin legends from c. 470.')
    MR_ZH = ('S184 C085（检验；S192 D7 a）。塞浦路斯西北之马里昂王国，以利姆尼矿之金铜致富，与雅典通商。以约前470年其钱币铭文所载首王吕山德罗斯之子萨斯马斯为始（旧读多克山德罗斯；马尔库2022）'
             '（以撒哈顿前673年贡表中之“努里亚王布图特斯”附记：努里亚是否即马里昂未定）；其后为斯塔西奥伊科斯一世与提摩卡里斯（约前400—前380年）及斯塔西奥伊科斯二世。'
             '前312年托勒密一世拘附安提柯之斯塔西奥伊科斯二世，夷马里昂，迁其民于新帕福斯而终。' + COIN[1] + '斯塔西奥伊科斯一世未列（其与提摩卡里斯之先后未定）。' + CYP_R3[1] + T_A[1] + '约前470年以来之王室钱币铭文。')
    MAR = add('mar', {'evidence_tier': 'A', 'present_day_codes': 'CYP', 'name_en': 'Marion', 'name_zh': '马里昂', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Marion, Cyprus', 'wikidata': 'Q1466831', 'founder_en': '', 'founder_zh': ''},
              [SP(-470, -312, 'enwiki;' + KYP + ';' + MAR22, MR_EN, MR_ZH, ep='exact')],
              [P(-470, -312, 'Kingdom of Marion', '马里昂王国',
                 'From Sasmas\' first coins (c. 470 BCE): the kings of Marion under the Persians, the gold and copper of the Limni mines and the trade with Athens, until Ptolemy I razed Marion (312 BCE); no datable turning point divides it.',
                 '自萨斯马斯之首批钱币（约前470年）起：波斯治下马里昂诸王，利姆尼矿之金铜与对雅典之贸易，至托勒密一世夷马里昂（前312年）止；其间无可系年之转折。')],
              'enwiki;' + KYP, TAG[0] + 'S184 C085 tested, R3 met by the coin legends (S192 D7 a)')
    AM_EN = ('S184 C085 (tested; S192 D7 a). The Eteocypriot kingdom of Amathus on the south coast of Cyprus, with the second sanctuary of Aphrodite after Paphos; it stood by Persia '
             'against Onesilus (498) and against Evagoras I. Starts c. 460 BCE with its first royal coin series (Wroikos?, 460–450; SILVER); Zotimos? (385–380), Lysandros (380–370), Epipalos '
             '(Apipalos, Markou 2022; 370–360), Rhoikos (c. 350) and Androkles, who served Alexander at Tyre (332), followed; Evagoras I struck coins at Amathus (391–386). Ends c. 312 BCE with '
             'Ptolemy I\'s abolition of the kingdoms (disputed: Amathus\'s own end is not recorded). ' + COIN[0] + 'the uncertain readings Wroikos and Zotimos are not entered. '
             + CYP_R3[0] + T_A[0] + 'the royal coin legends from c. 460.')
    AM_ZH = ('S184 C085（检验；S192 D7 a）。塞浦路斯南岸之伊特拉塞浦路斯阿马苏斯王国，有仅次于帕福斯之阿佛洛狄忒圣所；曾助波斯抗奥涅西洛斯（前498年）与埃瓦戈拉斯一世。'
             '以约前460年其首个王室钱币系列为始（沃伊科斯？前460—前450年；SILVER）；其后为佐提莫斯？（前385—前380年）、吕山德罗斯（前380—前370年）、埃皮帕洛斯（阿皮帕洛斯，马尔库2022；前370—前360年）、'
             '罗伊科斯（约前350年）与于推罗效力亚历山大之安德罗克勒斯（前332年）；埃瓦戈拉斯一世曾于阿马苏斯铸币（前391—前386年）。约前312年托勒密一世废诸王国而终（有争议：阿马苏斯之终未见记载）。'
             + COIN[1] + '沃伊科斯与佐提莫斯之读法未定，未列。' + CYP_R3[1] + T_A[1] + '约前460年以来之王室钱币铭文。')
    AMA = add('ama', {'evidence_tier': 'A', 'present_day_codes': 'CYP', 'name_en': 'Amathus', 'name_zh': '阿马苏斯', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Amathus', 'wikidata': 'Q2343313', 'founder_en': '', 'founder_zh': ''},
              [SP(-460, -312, 'enwiki;' + KYP + ';' + SILV, AM_EN, AM_ZH, cert='disputed')],
              [P(-460, -312, 'Kingdom of Amathus', '阿马苏斯王国',
                 'From the first royal coins (c. 460 BCE): the Eteocypriot kings under the Persians, the coins of Evagoras I (391–386), Androkles at Tyre (332), until Ptolemy I\'s abolition of the kingdoms (c. 312 BCE); no datable turning point divides it.',
                 '自首批王室钱币（约前460年）起：波斯治下伊特拉塞浦路斯诸王，埃瓦戈拉斯一世之钱币（前391—前386年），安德罗克勒斯于推罗（前332年），至托勒密一世废诸王国（约前312年）止；其间无可系年之转折。')],
              'enwiki;' + KYP, TAG[0] + 'S184 C085 tested, R3 met by the coin legends (S192 D7 a)')
else:
    MAR = AMA = None

# --- the Orontid kingdom of Sophene (D2 a: split from P00113)
OS_EN = ('the kingdom of Sophene under a western branch of the Orontid house, from Commagene to Arzanene, with its royal city at Arsamosata. Strabo makes Zariadres (c. 200) the first '
         'king of Sophene, but coins, inscriptions and the founding of cities show an earlier kingdom (Marciak, Facella; enwiki "Kingdom of Sophene"): Sames refounded Samosata before 245, '
         'Arsames sheltered Ziaelas of Bithynia (c. 254) and Antiochus Hierax (227) and founded Arsamosata and the Arsameias, and Xerxes, the first king unambiguously attested (Polybius 8.23), '
         'surrendered to Antiochus III at Arsamosata (c. 212) and married his sister Antiochis. Starts c. 260 BCE with Sames (the date is disputed). Ends c. 201 BCE, when Xerxes was poisoned '
         'on Antiochus III\'s orders (c. 212 or 202/201) and the king set his strategos Zariadres over Sophene. Enwiki\'s list of Armenian kings counts Sames, Arsames and Xerxes among the kings '
         'of Greater Armenia; Iranica places them in Sophene, beside Orontes III and Orontes IV in Armenia. ')
OS_ZH = ('奥龙特斯家西支统治之索菲尼王国，自科马基尼至阿尔扎内，王城阿尔萨莫萨塔。斯特拉波以扎里亚德雷斯（约前200年）为索菲尼首王，然钱币、铭文与建城表明此前已有王国（马尔恰克、法切拉；英文维基“索菲尼王国”）：'
         '萨梅斯于前245年前重建萨莫萨塔，阿尔萨梅斯收容比提尼亚之齐埃拉斯（约前254年）与安条克·希拉克斯（前227年），并建阿尔萨莫萨塔与诸阿尔萨梅亚城，'
         '薛西斯为首位确切见载之王（波利比乌斯8.23），于阿尔萨莫萨塔降于安条克三世（约前212年）并娶其妹安条基斯。以约前260年萨梅斯为始（年代有争议）。'
         '约前201年薛西斯奉安条克三世之命被毒杀（约前212年或前202/201年），安条克以其将军扎里亚德雷斯治索菲尼而终。英文维基亚美尼亚诸王表将萨梅斯、阿尔萨梅斯与薛西斯列为大亚美尼亚之王；伊朗百科全书则置之于索菲尼，与亚美尼亚之奥龙特斯三世、四世并列。')
if A2:
    OSO = add('oso', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Kingdom of Sophene', 'name_zh': '索菲尼王国', 'qualifier_en': 'Orontid', 'qualifier_zh': '奥龙特斯王朝',
                      'lineage_id': '', 'enwiki': 'Kingdom of Sophene', 'wikidata': '', 'founder_en': 'Sames I', 'founder_zh': '萨梅斯一世'},
              [SP(-260, -201, 'enwiki;' + IROR, 'S192 D2 a. ' + OS_EN[0].upper() + OS_EN[1:] + 'The kingdom of Zariadres and his heirs (189–95) is a separate polity (S192 D2 a; §3.3 criterion 1, as Orontid and Artaxiad Armenia, S28). '
                  + T_A[0] + 'Polybius on Xerxes (c. 212) and the coins of Sames and Arsames.',
                  'S192 D2 a。' + OS_ZH + '扎里亚德雷斯及其后嗣之王国（前189—前95年）为另一政权（S192 D2 a；§3.3第1款，同奥龙特斯与阿尔塔什斯两亚美尼亚，S28）。' + T_A[1] + '波利比乌斯载薛西斯（约前212年）及萨梅斯、阿尔萨梅斯之钱币。', cert='disputed')],
              [P(-260, -201, 'Sames to Xerxes', '萨梅斯至薛西斯',
                 'From Sames (c. 260 BCE): Samosata and Arsamosata founded, Arsames\' support for Antiochus Hierax (227), Xerxes\' submission to Antiochus III (c. 212), until Xerxes was poisoned (c. 201 BCE).',
                 '自萨梅斯（约前260年）起：重建萨莫萨塔并建阿尔萨莫萨塔，阿尔萨梅斯助安条克·希拉克斯（前227年），薛西斯降于安条克三世（约前212年），至薛西斯被毒杀（约前201年）止。')],
              'enwiki;' + IROR, TAG[0] + 'S192 D2 a: the Orontid kingdom of Sophene split from P00113')
else:
    OSO = None

# --- Paphlagonia (C100)
PH_EN = ('S184 C100. The kingdom of the Paphlagonian princes in the interior of Paphlagonia, with its royal seat at Gangra (Strabo), between Pontus, Bithynia and Galatia. Starts c. 189 BCE '
         'with Morzius, who fought the Romans in Manlius Vulso\'s Galatian war (189); Pharnaces I of Pontus overran his land and set up Gaizatorix in the north-west (182–179), and the peace of '
         '179 made Pharnaces repay what he had taken from Morzius (Polybius 25.2). The Pylaemenids followed; Pylaemenes sent troops to Rome against Aristonicus (c. 131). Ends c. 130 BCE, when '
         'Pylaemenes died, the house became extinct and Mithridates V of Pontus claimed the kingdom by his testament (Justin 38.5; Livius: he "forced" the bequest; disputed). The later rulers '
         'were set up by Pontus, Bithynia and Rome (recorded i5_v1). The native dynasts of c. 400 (Corylas, Otys, Thuys) are recorded i4. Nominal end: 6 BCE (Augustus joined the land to Galatia '
         'at the death of Deiotarus Philadelphus). Enwiki\'s list of rulers dates Morzius I, Morzius II and Pylaemenes I and II from Truhart; only Morzius, Gaizatorix and one Pylaemenes are '
         'tied to attested years. ' + T_A[0] + 'Polybius (Morzius, 179).')
PH_ZH = ('S184 C100。帕夫拉戈尼亚内陆王侯之王国，以冈格拉为王都（斯特拉波），介于本都、比提尼亚与加拉太之间。以约前189年莫尔齐乌斯为始：是年其于曼利乌斯·武尔索之加拉太战争中与罗马交战；'
         '本都之法尔纳克一世侵其地，立盖扎托里克斯于西北（前182—前179年），前179年和约令法尔纳克偿还掠自莫尔齐乌斯之财（波利比乌斯25.2）。其后为皮莱梅涅斯家；皮莱梅涅斯曾派兵助罗马讨阿里斯东尼科斯（约前131年）。'
         '约前130年皮莱梅涅斯死，王室绝嗣，本都之米特里达梯五世据其遗嘱索取王国而终（查士丁38.5；Livius：其“迫使”遗赠；有争议）。其后统治者均由本都、比提尼亚与罗马所立（记为i5_v1）。'
         '约前400年之本地王侯（科里拉斯、奥提斯、图伊斯）记为i4。名义终止：前6年（迪奥塔鲁斯·菲拉德尔福斯死后奥古斯都并其地于加拉太）。'
         '英文维基统治者列表据特鲁哈特列莫尔齐乌斯一世、二世与皮莱梅涅斯一世、二世之年代；可系于确知之年者仅莫尔齐乌斯、盖扎托里克斯与一位皮莱梅涅斯。' + T_A[1] + '波利比乌斯（莫尔齐乌斯，前179年）。')
PHL = add('phl', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Kingdom of Paphlagonia', 'name_zh': '帕夫拉戈尼亚王国', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Paphlagonia', 'wikidata': '', 'founder_en': 'Morzius', 'founder_zh': '莫尔齐乌斯'},
          [SP(-189, -130, 'enwiki;' + PLB + ';' + DGRB + ';' + LMV, PH_EN, PH_ZH, cert='disputed')],
          [P(-189, -130, 'Morzius and the Pylaemenids', '莫尔齐乌斯与皮莱梅涅斯家',
             'From Morzius\' war with Rome (189 BCE): the Pontic invasion and Gaizatorix (182–179), the peace of 179 and the Pylaemenid kings, until the death of the last Pylaemenes (c. 130 BCE).',
             '自莫尔齐乌斯与罗马交战（前189年）起：本都入侵与盖扎托里克斯（前182—前179年），前179年和约与皮莱梅涅斯诸王，至末代皮莱梅涅斯死（约前130年）止。')],
          'enwiki;' + PLB, TAG[0] + 'S184 C100 (Polybius 25.2; Justin 38.5)')

# --- the Lycian League (C092 test; D6)
if A6:
    LL_EN = ('S184 C092 (tested; S192 D6 a). The league of the Lycian cities, freed by Rome from Rhodian rule in 168/167 BCE (Polybius 30.5; Livy 44.15), with a federal assembly in which the six '
             'largest cities (Xanthos, Patara, Pinara, Tlos, Myra, Olympos) had three votes each (Strabo, after Artemidorus, c. 100 BCE), an annually elected Lyciarch, federal courts and a common '
             'coinage. A confederation with standing institutions that acted for its members (I5 v1.12): it made a treaty with Caesar (46 BCE; the inscription of the treaty survives) and fought '
             'Brutus, who sacked Xanthos (42). Strabo says that in his day the league no longer decided war, peace and alliances; the Lycians remained a free ally of Rome. Ends in 43 CE, when '
             'Claudius made Lycia a province after unrest; the league survived as a provincial council. Starts 168 BCE (Historia Numorum; Pleiades: "quasi-autonomy under the domination of Rome"). '
             'No Lyciarch can be dated, so none is entered. ' + T_A[0] + 'Polybius and the federal coinage.')
    LL_ZH = ('S184 C092（检验；S192 D6 a）。吕基亚诸城之同盟，前168/167年由罗马解除罗得岛之统治（波利比乌斯30.5；李维44.15），设联邦议会，六大城（克桑托斯、帕塔拉、皮纳拉、特洛斯、米拉、奥林波斯）各有三票'
             '（斯特拉波据阿尔特米多鲁斯，约前100年），每年选举吕基亚执政，设联邦法庭与共同铸币。为具常设机构、代表成员对外行动之联邦（I5 v1.12）：曾与凯撒订约（前46年；约文铭文存世），'
             '并抗布鲁图斯，后者攻破克桑托斯（前42年）。斯特拉波称其时同盟已不再决定战、和与结盟；吕基亚人仍为罗马之自由盟邦。43年克劳狄乌斯因动乱设吕基亚行省而终；同盟作为行省议会存续。'
             '以前168年为始（《希腊钱币史》；Pleiades：“罗马主导下之准自治”）。吕基亚执政无一可系年，故不列。' + T_A[1] + '波利比乌斯与联邦钱币。')
    LLG = add('llg', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Lycian League', 'name_zh': '吕基亚同盟', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Lycia', 'wikidata': '', 'founder_en': '', 'founder_zh': ''},
              [SP(-168, 43, 'enwiki;' + HN + ';' + PLEI, LL_EN, LL_ZH, sp='exact', ep='exact')],
              [P(-168, -42, 'Free league', '自由同盟',
                 'From Rome\'s release of Lycia from Rhodes (168 BCE): the federal assembly of the cities, the common coinage and the treaty with Caesar (46), until Brutus sacked Xanthos (42 BCE).',
                 '自罗马使吕基亚脱离罗得岛（前168年）起：诸城之联邦议会、共同铸币与凯撒之约（前46年），至布鲁图斯攻破克桑托斯（前42年）止。'),
               P(-42, 43, 'From the sack of Xanthos', '克桑托斯被破以后',
                 'From Brutus\' sack of Xanthos (42 BCE): the league as a free ally of Rome under Augustus, without its own war and alliances, until Claudius made Lycia a province (43 CE).',
                 '自布鲁图斯攻破克桑托斯（前42年）起：奥古斯都时代作为罗马自由盟邦之同盟，不再自主和战结盟，至克劳狄乌斯设吕基亚行省（43年）止。')],
              'enwiki;' + HN, TAG[0] + 'S184 C092 tested (S192 D6 a)')
else:
    LLG = None

# --- the Ariobarzanid kingdom of Cappadocia (D1 b)
AB_SPAN1 = ('the kingdom of Cappadocia under the house of Ariobarzanes, a Persian noble chosen king by the Cappadocians when the Senate let them choose (95 BCE) after the Ariarathid house '
            'died out; Sulla installed him. Mithridates VI and Tigranes drove him out several times (93/92; 89–85: a gap, Ariarathes IX ruling for Pontus). ')
AB_SPAN1_ZH = '阿里奥巴扎内斯家统治之卡帕多西亚王国：阿里阿拉特家绝嗣后，元老院许卡帕多西亚人自择，其选波斯贵族阿里奥巴扎内斯为王（前95年），由苏拉扶立。米特里达梯六世与提格兰数度逐之（前93/92年；前89—前85年：中断，阿里阿拉特九世为本都统治）。'
CAP3_EN = ('After a gap (89–85 BCE: the First Mithridatic War; Ariarathes IX ruled for Pontus), Sulla restored Ariobarzanes I by the peace of Dardanus (85). Pompey enlarged the kingdom (63); '
           'Ariobarzanes II and III and Ariarathes X followed; Cassius killed Ariobarzanes III (42). Ends in 36 BCE, when Antony set Archelaus, a noble outside the house, on the throne (V1: '
           'appointed by the overlord). Nominal end: 17 CE (Archelaus died in Rome and Tiberius made Cappadocia a province).')
CAP3_ZH = ('经中断（前89—前85年：第一次米特里达梯战争；阿里阿拉特九世为本都统治）后，苏拉依达达诺斯和约复立阿里奥巴扎内斯一世（前85年）。庞培扩其疆土（前63年）；其后为阿里奥巴扎内斯二世、三世与阿里阿拉特十世；'
           '卡西乌斯杀阿里奥巴扎内斯三世（前42年）。前36年安东尼立王室以外之贵族阿尔赫劳斯为王（V1：宗主所立）而终。名义终止：17年（阿尔赫劳斯死于罗马，提比略设卡帕多西亚行省）。')
AB_PH = [P(-95, -89, 'Ariobarzanes I before the war', '战前之阿里奥巴扎内斯一世',
           'From the election of Ariobarzanes I (95 BCE): Sulla\'s installation, the expulsions by Tigranes (93/92) and his restorations, until Mithridates VI overran Cappadocia (89 BCE).',
           '自阿里奥巴扎内斯一世当选（前95年）起：苏拉扶立，为提格兰所逐（前93/92年）及复位，至米特里达梯六世侵占卡帕多西亚（前89年）止。'),
         P(-85, -36, 'Ariobarzanids under Rome', '罗马治下之阿里奥巴扎内斯家',
           'From Ariobarzanes I\'s restoration by Sulla (85 BCE): Pompey\'s enlargement (63), Ariobarzanes II and III, Cassius\' killing of Ariobarzanes III (42), until Antony installed Archelaus (36 BCE).',
           '自苏拉复立阿里奥巴扎内斯一世（前85年）起：庞培扩疆（前63年），阿里奥巴扎内斯二世、三世，卡西乌斯杀阿里奥巴扎内斯三世（前42年），至安东尼立阿尔赫劳斯（前36年）止。')]
if not A1:
    CAB = add('cab', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Kingdom of Cappadocia', 'name_zh': '卡帕多西亚王国', 'qualifier_en': 'Ariobarzanid', 'qualifier_zh': '阿里奥巴扎内斯王朝',
                      'enwiki': 'Kingdom of Cappadocia', 'wikidata': '', 'founder_en': 'Ariobarzanes I', 'founder_zh': '阿里奥巴扎内斯一世'},
              [SP(-95, -89, 'enwiki;' + DER, 'S192 D1 b. ' + AB_SPAN1[0].upper() + AB_SPAN1[1:] + 'A new polity: the kingdom passed to a new house after the Ariarathid line died out and the Senate set it free (S192 D1 b). '
                  + T_A[0] + 'the coins of Ariobarzanes I (dated from 95).', 'S192 D1 b。' + AB_SPAN1_ZH + '为新政权：阿里阿拉特家绝嗣、元老院使其自由后王国归于新王室（S192 D1 b）。' + T_A[1] + '阿里奥巴扎内斯一世之钱币（自前95年纪年）。', sp='exact', ep='exact'),
               SP(-85, -36, 'enwiki;' + DER, CAP3_EN, CAP3_ZH, sp='exact', ep='exact', tag=False)],
              AB_PH, 'enwiki;' + DER, TAG[0] + 'S192 D1 b: the Ariobarzanid kingdom as a new polity')
else:
    CAB = None

# ------------------------------------------------------------------ 1b. names
NAMES = [(SAL, 'official', 'Salamis', '萨拉米斯', '', '', 'Assyrian Sillu\'a; Greek Salamis', '亚述作西卢阿；希腊作萨拉米斯'),
         (PAP, 'alternative', 'Palaepaphos', '旧帕福斯', '', '', 'After its capital, "Old Paphos" after Nea Paphos was founded', '依其都城；新帕福斯建成后称“旧帕福斯”'),
         (KIT, 'official', 'Kty', '基提', '', '', 'The Phoenician name (Kty, Kitiya); Greek Kition, Latin Citium', '腓尼基名（Kty，基提亚）；希腊作基提翁，拉丁作西提乌姆'),
         (KIT, 'alternative', 'Citium', '西提乌姆', '', '', 'The Latin name', '拉丁名'),
         (ACH, 'official', 'Parsa', '帕尔萨', -550, -330, 'The Old Persian name of the land and people (Pārsa)', '古波斯语之地名与族名（帕尔萨）'),
         (SEL, 'historiographic', 'Kingdom of Syria', '叙利亚王国', -188, -64, 'Polybius\' and Posidonius\' name for the Seleucid kingdom after the loss of Asia Minor', '小亚细亚失陷后波利比乌斯与波西多尼乌斯对塞琉古王国之称'),
         (ATR, 'alternative', 'Media Atropatene', '阿特罗帕特尼米底', '', '', 'Strabo\'s name ("Atropatian Media"); Middle Persian Ādurbādagān', '斯特拉波之称（“阿特罗帕特尼之米底”）；中古波斯语作阿杜尔巴达甘'),
         (COM, 'official', 'Kingdom of Commagene', '科马基尼王国', '', '', 'Greek Kommagēnē, after Iron Age Kummuh', '希腊作科马吉尼，源自铁器时代之库姆穆赫'),
         (PHL, 'alternative', 'Paphlagonia', '帕夫拉戈尼亚', '', '', 'The country\'s name', '其地之名')]
if LAP:
    NAMES.append((LAP, 'alternative', 'Lapathus', '拉帕苏斯', '', '', 'The Greek and Latin form; Phoenician Lpš', '希腊与拉丁形式；腓尼基作Lpš'))
if LYC:
    NAMES.append((LYC, 'alternative', 'Trm̃mis', '特米斯', '', '', 'The Lycian name of the land', '吕基亚语之地名'))
if MAR:
    NAMES.append((MAR, 'alternative', 'Marium', '马里乌姆', '', '', 'The Latin form', '拉丁形式'))
if AMA:
    NAMES.append((AMA, 'alternative', 'Amathous', '阿马苏斯', '', '', 'The Greek form', '希腊形式'))
if LLG:
    NAMES.append((LLG, 'official', 'Lykiakon Systema', '吕基亚联盟', '', '', 'Greek to koinon tōn Lykiōn, "the commonwealth of the Lycians"', '希腊作“吕基亚人之共同体”'))
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=(TAG[0] if tag else '') + en, note_zh=(TAG[1] if tag else '') + zh, drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Achaemenid Empire (P00085)
AC_EN = ('The Achaemenid realm from the kingdom of Anshan (the plain of Marvdasht in Fars) under the Teispids. Teispes, son of Achaemenes, became king of Anshan as Elamite power weakened '
         'after the Assyrian sack of Susa (Briant dates his accession c. 635 BCE; enwiki\'s "Teispes" gives 675–640); Cyrus I and Cambyses I followed, each "great king, king of Anshan" in the '
         'Cyrus Cylinder. Cyrus II took Ecbatana (550), Sardis (547) and Babylon (539); Cambyses II conquered Egypt (525). Darius I, of a collateral branch, killed Bardiya (522), put down the '
         'revolts of 522–521 and organised the satrapies, the daric and the Royal Road; the empire reached from Thrace and Egypt to the Indus. Egypt was lost in 404 and won back by Artaxerxes III '
         '(343). Under §3.2 the kingdom of Anshan and the empire are one polity (S188 D5 a); Darius I\'s accession is a change within the house (v1.11). Ends in 330 BCE with the death of Darius III '
         'after Gaugamela; Bessus\' claim as Artaxerxes V (330–329) is recorded i3. '
         'Evidence tier A (I4 v1.24): first contemporary record c. 646 (Kurash of Parsumash in Ashurbanipal\'s inscription, if he is Cyrus I) and the seal of "Kurash of Anshan, son of Teispes" '
         'from Persepolis; the Cyrus Cylinder (539) for the line; the Behistun inscription and the Persepolis archives for the empire.')
AC_ZH = ('阿契美尼德王朝之国：泰斯皮斯王朝治下之安善王国（法尔斯之马尔乌达什特平原）。阿契美尼斯之子泰斯皮斯于亚述毁苏萨、埃兰势衰之际为安善王（布里昂定其即位约在前635年；英文维基“泰斯皮斯”作前675—前640年）；'
         '居鲁士一世与冈比西斯一世相继，居鲁士圆筒各称“大王，安善王”。居鲁士二世取埃克巴坦那（前550年）、萨第斯（前547年）与巴比伦（前539年）；冈比西斯二世征服埃及（前525年）。'
         '旁支之大流士一世杀巴尔迪亚（前522年），平定前522—前521年诸叛，设行省、铸大流克、筑御道；帝国自色雷斯与埃及延至印度河。前404年失埃及，前343年阿尔塔薛西斯三世收复。'
         '依§3.2，安善王国与帝国为同一政权（S188 D5 a）；大流士一世即位属王室内部之变（v1.11）。前330年高加米拉之后大流士三世死而终；柏萨斯以阿尔塔薛西斯五世之名称王（前330—前329年）记为i3。'
         '证据等级A（I4 v1.24）：最早同时代记载约为前646年（亚述巴尼拔铭文中之帕尔苏马什之库拉什，若其即居鲁士一世）及波斯波利斯出土之“安善之库拉什，泰斯皮斯之子”印章；王系见居鲁士圆筒（前539年）；帝国有贝希斯敦铭文与波斯波利斯档案。')
d.set_polity(ACH, enwiki='Achaemenid Empire', wikidata='Q389688', founder_en='Teispes', founder_zh='泰斯皮斯', present_day_codes='IRN;IRQ', source=W + ';' + LAC)
SPN(ACH, 1, 'enwiki;' + LAC, AC_EN, AC_ZH, certainty='disputed', start=-635, end=-330, start_precision='circa', end_precision='exact')
rp(ACH, [P(-635, -550, 'The kingdom of Anshan', '安善王国',
           'From Teispes\' kingship (c. 635 BCE): Cyrus I, Cambyses I and the marriage to the Median house, Cyrus II\'s accession (559) and revolt against Astyages, until the capture of Ecbatana (550 BCE).',
           '自泰斯皮斯为王（约前635年）起：居鲁士一世、冈比西斯一世与米底王室联姻，居鲁士二世即位（前559年）并反阿斯提阿格斯，至取埃克巴坦那（前550年）止。'),
         P(-550, -522, 'Cyrus II and Cambyses II', '居鲁士二世与冈比西斯二世',
           'From the capture of Ecbatana (550 BCE): the conquests of Lydia (547), Babylon (539) and Egypt (525), until Darius I\'s accession (522 BCE).',
           '自取埃克巴坦那（前550年）起：征服吕底亚（前547年）、巴比伦（前539年）与埃及（前525年），至大流士一世即位（前522年）止。'),
         P(-522, -404, 'Darius I to Darius II', '大流士一世至大流士二世',
           'From Darius I\'s accession (522 BCE): the satrapies, the daric and the Royal Road, the wars with the Greeks (490, 480–479) and the Peace of Callias, until Egypt broke away under Amyrtaeus (404 BCE).',
           '自大流士一世即位（前522年）起：行省、大流克与御道，与希腊人之战（前490年、前480—前479年）及卡利亚斯和约，至埃及于阿米尔泰俄斯治下脱离（前404年）止。'),
         P(-404, -330, 'Artaxerxes II to Darius III', '阿尔塔薛西斯二世至大流士三世',
           'From the loss of Egypt (404 BCE): Cyrus the Younger\'s revolt (401), the King\'s Peace (387), the Satraps\' Revolt, Artaxerxes III\'s reconquest of Egypt (343), until Alexander\'s conquest and the death of Darius III (330 BCE).',
           '自失埃及（前404年）起：小居鲁士之叛（前401年），大王和约（前387年），总督叛乱，阿尔塔薛西斯三世收复埃及（前343年），至亚历山大征服与大流士三世之死（前330年）止。')],
   src='enwiki;' + LAC)

# Seleucid Empire (P00106)
SE_EN = ('The empire of Seleucus I and his house, from Seleucia on the Tigris and then Antioch. Starts in 312 BCE, when Seleucus, satrap of Babylonia since 321, returned to Babylon (the '
         'Seleucid era begins on 1 Nisan 311); he took the royal title in 305, won the upper satrapies, ceded the Indus lands to Chandragupta (305), and defeated Antigonus at Ipsus (301) and '
         'Lysimachus at Corupedium (281). Bactria and Parthia broke away c. 245–238; Antiochus III recovered the east (212–205) and Coele-Syria (200) but lost Asia Minor to Rome (Magnesia, 190; '
         'Apamea, 188). Parthia took Media (148) and Babylonia (141); Antiochus VII\'s reconquest failed (129). Rival lines fought over the Syrian remnant; Tigranes II of Armenia held Antioch (83 '
         'or 74 to 69) while Cleopatra Selene held the coastal towns until 69, so there is no gap; Lucullus confirmed Antiochus XIII (69), a prince of the house (investiture). Ends in 64 BCE, when '
         'Pompey deposed Antiochus XIII and made Syria a Roman province (Livius: Antiochus XIII ruled 69–64; enwiki\'s lead gives 63). ' + T_A[0] + 'the Babylonian astronomical diaries and the '
         'royal coinage from 312.')
SE_ZH = ('塞琉古一世及其家族之帝国，都底格里斯河畔塞琉西亚，后都安条克。以前312年为始：是年自前321年任巴比伦尼亚总督之塞琉古返回巴比伦（塞琉古纪元始于前311年尼散月一日）；'
         '前305年称王，取上部诸行省，割印度河地区予旃陀罗笈多（前305年），于伊普苏斯败安提柯（前301年），于库鲁佩狄安败吕西马库斯（前281年）。约前245—前238年巴克特里亚与帕提亚脱离；'
         '安条克三世收复东方（前212—前205年）与柯里叙利亚（前200年），然小亚细亚失于罗马（马格尼西亚，前190年；阿帕米亚，前188年）。帕提亚取米底（前148年）与巴比伦尼亚（前141年）；安条克七世之收复失败（前129年）。'
         '诸支系争夺叙利亚残部；亚美尼亚之提格兰二世据安条克（前83年或前74年至前69年），而克娄巴特拉·塞勒涅据沿海诸城至前69年，故无中断；卢库卢斯确认王室之安条克十三世（前69年，属册封）。'
         '前64年庞培废安条克十三世，设叙利亚为罗马行省而终（Livius：安条克十三世在位前69—前64年；英文维基导言作前63年）。' + T_A[1] + '巴比伦天文日志与前312年以来之王室钱币。')
d.set_polity(SEL, enwiki='Seleucid Empire', wikidata='Q93180', founder_en='Seleucus I Nicator', founder_zh='塞琉古一世', present_day_codes='TUR;SYR;IRQ', source=W)
SPN(SEL, 1, 'enwiki;' + LA13, SE_EN, SE_ZH, start=-312, end=-64, start_precision='exact', end_precision='exact')
rp(SEL, [P(-312, -281, 'Seleucus I', '塞琉古一世',
           'From Seleucus\' return to Babylon (312 BCE): the upper satrapies, the treaty with Chandragupta (305), Ipsus (301) and the founding of Antioch (300), until Corupedium and his murder (281 BCE).',
           '自塞琉古返回巴比伦（前312年）起：上部诸行省，与旃陀罗笈多之约（前305年），伊普苏斯之战（前301年）与建安条克（前300年），至库鲁佩狄安之战及其遇刺（前281年）止。'),
         P(-281, -223, 'Antiochus I to Seleucus III', '安条克一世至塞琉古三世',
           'From Antiochus I\'s accession (281 BCE): the Syrian wars and the Galatians, the secession of Bactria and Parthia (c. 245–238) and the War of the Brothers, until Antiochus III\'s accession (223 BCE).',
           '自安条克一世即位（前281年）起：叙利亚战争与加拉太人，巴克特里亚与帕提亚之脱离（约前245—前238年）及兄弟之战，至安条克三世即位（前223年）止。'),
         P(-223, -188, 'Antiochus III', '安条克三世',
           'From Antiochus III\'s accession (223 BCE): Molon and Achaeus crushed, the eastern expedition (212–205), Panium and Coele-Syria (200), war with Rome and Magnesia (190), until the Peace of Apamea (188 BCE).',
           '自安条克三世即位（前223年）起：平莫隆与阿凯厄斯，东征（前212—前205年），帕尼翁之战与柯里叙利亚（前200年），与罗马交战及马格尼西亚之战（前190年），至阿帕米亚和约（前188年）止。'),
         P(-188, -141, 'From Apamea to the loss of Babylonia', '自阿帕米亚至失巴比伦尼亚',
           'From the Peace of Apamea (188 BCE): the indemnity to Rome, Antiochus IV\'s Egyptian war (169–168) and the Maccabean revolt (167), the dynastic wars, until Parthia took Babylonia (141 BCE).',
           '自阿帕米亚和约（前188年）起：对罗马之赔款，安条克四世之埃及战争（前169—前168年）与马加比起义（前167年），王朝内战，至帕提亚取巴比伦尼亚（前141年）止。'),
         P(-141, -64, 'Syrian remnant', '叙利亚残部',
           'From the Parthian conquest of Babylonia (141 BCE): Antiochus VII\'s eastern campaign (130–129), the wars of the rival lines, Tigranes in Antioch, until Pompey\'s annexation of Syria (64 BCE).',
           '自帕提亚征服巴比伦尼亚（前141年）起：安条克七世东征（前130—前129年），诸支系之战，提格兰据安条克，至庞培吞并叙利亚（前64年）止。')],
   src='enwiki;' + LA13)

# Kingdom of Cappadocia (P00103; D1)
CP1_EN = ('The kingdom of Cappadocia of the house of Ariarathes, Iranian nobles who claimed descent from the companions of Darius I. Ariarathes I, satrap of Cappadocia since c. 350, held the '
          'country in his own right after Gaugamela (331) and resisted the Macedonians until Perdiccas defeated and crucified him (322). ' + T_A[0] + 'the coins of Ariarathes I (Aramaic legends) '
          'and the Greek histories (Diodorus after Hieronymus of Cardia).')
CP1_ZH = ('阿里阿拉特家之卡帕多西亚王国，其家为自称大流士一世同伴后裔之伊朗贵族。约前350年起任卡帕多西亚总督之阿里阿拉特一世于高加米拉之战（前331年）后自主统治其地，抗马其顿人，至佩尔狄卡斯败之并钉死（前322年）。'
          + T_A[1] + '阿里阿拉特一世之钱币（阿拉姆文铭文）与希腊史书（狄奥多罗斯据卡尔迪亚之希洛尼摩斯）。')
CP2_EN = ('After a gap (322–301 BCE: Perdiccas conquered Cappadocia and executed Ariarathes I; Eumenes and then Antigonus held it), Ariarathes II, his adopted son, recovered Upper Cappadocia '
          'with Armenian help (c. 301), under Seleucid suzerainty (same house and title, §3.3). Ariarathes III took the royal title (c. 255); Ariarathes IV fought for Antiochus III at Magnesia '
          'and became Rome\'s friend (188); Ariarathes V fell fighting Aristonicus for Rome (130). Mithridates VI of Pontus had Ariarathes VII killed (c. 101) and set up his own son as Ariarathes IX '
          '(an outsider installed by the overlord, recorded i5_v1); the nobles called in Ariarathes VIII, the last of the house, who was soon driven out and died (c. 96). ' + (
          'When the Senate let the Cappadocians choose a king, they elected Ariobarzanes I (95), whom Sulla installed: a new house installed through the state\'s own process (§3.2), a phase '
          '(S192 D1 a). Mithridates and Tigranes drove him out in 93/92 and again in 89, when Pontus held the country until 85 (a gap).' if A1 else
          'Ends c. 96 BCE, when the Ariarathid house died out with Ariarathes VIII; the kingdom of the Ariobarzanids chosen under the Senate\'s authority (95–36) is a separate polity (S192 D1 b).'))
CP2_ZH = ('经中断（前322—前301年：佩尔狄卡斯征服卡帕多西亚、处死阿里阿拉特一世，欧迈尼斯与安提柯先后据之）后，其养子阿里阿拉特二世借亚美尼亚之助收复上卡帕多西亚（约前301年），奉塞琉古为宗主（同一王室与称号，§3.3）。'
          '阿里阿拉特三世称王（约前255年）；阿里阿拉特四世于马格尼西亚为安条克三世而战，后为罗马之友（前188年）；阿里阿拉特五世为罗马讨阿里斯东尼科斯阵亡（前130年）。'
          '本都之米特里达梯六世使人杀阿里阿拉特七世（约前101年），立其子为阿里阿拉特九世（宗主所立之外人，记为i5_v1）；贵族迎立王室最后一人阿里阿拉特八世，旋被逐而死（约前96年）。' + (
          '元老院许卡帕多西亚人自择国王，众选阿里奥巴扎内斯一世（前95年），由苏拉扶立：经本国程序立新王室（§3.2），为一阶段（S192 D1 a）。米特里达梯与提格兰于前93/92年及前89年两度逐之，本都据其地至前85年（中断）。' if A1 else
          '约前96年阿里阿拉特家随阿里阿拉特八世绝嗣而终；元老院授权下所选之阿里奥巴扎内斯家王国（前95—前36年）为另一政权（S192 D1 b）。'))
d.set_polity(CAP, enwiki='Kingdom of Cappadocia', wikidata='Q29654286', founder_en='Ariarathes I', founder_zh='阿里阿拉特一世', source=W + ';' + DER)
SPN(CAP, 1, 'enwiki;' + DER, CP1_EN, CP1_ZH, start=-331, end=-322, start_precision='exact', end_precision='exact', certainty='probable')
if A1:
    SPN(CAP, 2, 'enwiki;' + DER, CP2_EN, CP2_ZH, tag=False, start=-301, end=-36, start_precision='circa', end_precision='exact', certainty='probable')
    d.add_gap(CAP, last_year=-89, resume_year=-85, source='enwiki;' + DER, reason_en='First Mithridatic War: Pontus held Cappadocia under Ariarathes IX (S192 D1 a)',
              note_en=CAP3_EN, note_zh=CAP3_ZH)
    d.set_span(CAP, 3, certainty='probable', end_precision='exact', source='enwiki;' + DER)
else:
    SPN(CAP, 2, 'enwiki;' + DER, CP2_EN, CP2_ZH, tag=False, start=-301, end=-96, start_precision='circa', end_precision='circa', certainty='probable')
CP_PH = [P(-331, -322, 'Ariarathes I', '阿里阿拉特一世',
           'The whole first span: from Ariarathes I\'s rule in his own right after Gaugamela (331 BCE) until Perdiccas conquered Cappadocia (322 BCE).',
           '第一存续区间全部：自高加米拉之战后阿里阿拉特一世自主统治（前331年）起，至佩尔狄卡斯征服卡帕多西亚（前322年）止。'),
         P(-301, -255, 'Princes under Seleucid suzerainty', '塞琉古宗主下之王侯',
           'From Ariarathes II\'s recovery of Upper Cappadocia (c. 301 BCE): Ariarathes II and Ariaramnes as princes under the Seleucids, until Ariarathes III took the royal title (c. 255 BCE).',
           '自阿里阿拉特二世收复上卡帕多西亚（约前301年）起：阿里阿拉特二世与阿里阿拉姆涅斯以王侯奉塞琉古，至阿里阿拉特三世称王（约前255年）止。'),
         P(-255, -163, 'Ariarathes III and IV', '阿里阿拉特三世与四世',
           'From Ariarathes III\'s royal title (c. 255 BCE): marriage into the Seleucid house, Ariarathes IV at Magnesia (190) and friendship with Rome after Apamea, until Ariarathes V\'s accession (163 BCE).',
           '自阿里阿拉特三世称王（约前255年）起：与塞琉古王室联姻，阿里阿拉特四世参与马格尼西亚之战（前190年），阿帕米亚之后与罗马交好，至阿里阿拉特五世即位（前163年）止。'),
         P(-163, -101, 'Ariarathes V to VII', '阿里阿拉特五世至七世',
           'From Ariarathes V\'s accession (163 BCE): Orophernes\' usurpation (158–156), war against Aristonicus (130), Ariarathes VI and VII under Pontic pressure, until Mithridates VI had Ariarathes VII killed (c. 101 BCE).',
           '自阿里阿拉特五世即位（前163年）起：奥罗费尔涅斯篡位（前158—前156年），讨阿里斯东尼科斯（前130年），本都压力下之阿里阿拉特六世与七世，至米特里达梯六世使人杀阿里阿拉特七世（约前101年）止。'),
         P(-101, -95 if A1 else -96, 'Pontic intervention', '本都干预',
           'From the murder of Ariarathes VII (c. 101 BCE): Mithridates VI\'s son set up as Ariarathes IX against Ariarathes VIII, the last of the house, until ' + (
           'the Cappadocians elected Ariobarzanes I (95 BCE).' if A1 else 'Ariarathes VIII was driven out and died (c. 96 BCE).'),
           '自阿里阿拉特七世被杀（约前101年）起：米特里达梯六世立其子为阿里阿拉特九世，与王室最后一人阿里阿拉特八世相争，至' + (
           '卡帕多西亚人选立阿里奥巴扎内斯一世（前95年）止。' if A1 else '阿里阿拉特八世被逐而死（约前96年）止。'))] + (AB_PH if A1 else [])
rp(CAP, CP_PH, src='enwiki;' + DER)

# Atropatene (P00104)
AT_EN = ('The kingdom of Media Atropatene in north-western Iran (the later Azarbaijan), with its capital at Ganzak, founded by Atropates, the Persian satrap of Media, who kept his northern '
         'district from the Macedonians at the partition of Babylon (323) and refused allegiance to Seleucus (Iranica: independent from 321). Artabazanes submitted to Antiochus III (220) but '
         'kept his kingdom; Parthia\'s conquest of Media (148) made Atropatene a frequent Parthian vassal, and Tigranes II of Armenia occupied it for a time (Strabo). Its kings Mithridates (67), '
         'Darius (65) and Ariobarzanes I (59) are known from the Roman wars; Artavasdes I held Phraaspa against Antony (36) and then allied himself with him; Ariobarzanes II and Artavasdes II '
         'were also Augustus\' kings of Armenia (2–6 CE). Artabanus (c. 6–12; his father an Atropatid or a Dahae prince) and his brother Vonones II (c. 12–51) followed. Ends in 51 CE, when '
         'Vologases I of Parthia gave Atropatene to his brother Pacorus (V1: appointed by the overlord). Nominal end: 226 CE (the kingdom continued under Arsacid princes until the Sasanian '
         'conquest). Only some kings are known and their dates are uncertain. ' + T_A[0] + 'Polybius on Artabazanes (220) and the Greek histories from Atropates (Arrian).')
AT_ZH = ('伊朗西北（后之阿塞拜疆）之阿特罗帕特尼米底王国，都甘扎克，由米底之波斯总督阿特罗帕特斯所建：其于巴比伦分封（前323年）时保其北部辖区不入马其顿人之手，并拒奉塞琉古（伊朗百科全书：前321年起独立）。'
         '阿尔塔巴扎内斯降于安条克三世（前220年）而保其国；帕提亚征服米底（前148年）后阿特罗帕特尼多为帕提亚之附庸，亚美尼亚之提格兰二世一度占之（斯特拉波）。其王米特里达梯（前67年）、大流士（前65年）与阿里奥巴扎内斯一世（前59年）见于罗马战争；'
         '阿尔塔瓦斯德一世守弗拉斯帕抗安东尼（前36年），后与之结盟；阿里奥巴扎内斯二世与阿尔塔瓦斯德二世兼为奥古斯都所立之亚美尼亚王（2—6年）。其后为阿尔塔巴努斯（约6—12年；其父或为阿特罗帕特斯家或大益王子）及其弟沃诺奈斯二世（约12—51年）。'
         '51年帕提亚之沃洛吉斯一世以阿特罗帕特尼封其弟帕科鲁斯而终（V1：宗主所立）。名义终止：226年（阿萨息斯家诸王子续治至萨珊征服）。诸王仅知其一部，年代不确。' + T_A[1] + '波利比乌斯载阿尔塔巴扎内斯（前220年）及自阿特罗帕特斯以来之希腊史书（阿里安）。')
d.set_polity(ATR, enwiki='Atropatene', wikidata='Q260437', founder_en='Atropates', founder_zh='阿特罗帕特斯', source=W + ';' + IRAZ)
SPN(ATR, 1, 'enwiki;' + IRAZ, AT_EN, AT_ZH, start=-323, end=51, start_precision='circa', end_precision='exact', certainty='probable')
rp(ATR, [P(-323, -220, 'Atropates and his heirs', '阿特罗帕特斯及其后嗣',
           'From Atropates\' rule in northern Media after the partition of Babylon (323 BCE): independence from the Seleucids, until Antiochus III marched against Artabazanes (220 BCE).',
           '自巴比伦分封后阿特罗帕特斯统治米底北部（前323年）起：不奉塞琉古，至安条克三世进军讨阿尔塔巴扎内斯（前220年）止。'),
         P(-220, -148, 'Under Seleucid suzerainty', '塞琉古宗主治下',
           'From Artabazanes\' submission to Antiochus III (220 BCE): a tributary kingdom keeping its own king, until Mithridates I of Parthia took Media (148 BCE).',
           '自阿尔塔巴扎内斯降于安条克三世（前220年）起：保有本国君主之纳贡王国，至帕提亚之米特里达梯一世取米底（前148年）止。'),
         P(-148, -36, 'Between Parthia and Armenia', '介于帕提亚与亚美尼亚之间',
           'From the Parthian conquest of Media (148 BCE): Parthian suzerainty, Armenian occupation under Tigranes II, the kings Mithridates, Darius and Ariobarzanes I in the Roman wars, until Antony\'s siege of Phraaspa (36 BCE).',
           '自帕提亚征服米底（前148年）起：帕提亚之宗主权，提格兰二世时亚美尼亚之占领，罗马战争中之米特里达梯、大流士与阿里奥巴扎内斯一世诸王，至安东尼围弗拉斯帕（前36年）止。'),
         P(-36, 6, 'Artavasdes I to Artavasdes II', '阿尔塔瓦斯德一世至二世',
           'From Antony\'s failed siege of Phraaspa (36 BCE): Artavasdes I\'s alliance with Antony, Asinnalus and Ariobarzanes II, Augustus\' kings of Armenia (2–6 CE), until Artavasdes II was killed (6 CE).',
           '自安东尼围弗拉斯帕失败（前36年）起：阿尔塔瓦斯德一世与安东尼结盟，阿辛纳卢斯与阿里奥巴扎内斯二世，奥古斯都所立之亚美尼亚王（2—6年），至阿尔塔瓦斯德二世被杀（6年）止。'),
         P(6, 51, 'Artabanus and Vonones II', '阿尔塔巴努斯与沃诺奈斯二世',
           'From Artabanus\' accession (c. 6 CE): his base for the war against Vonones I of Parthia (12) and the long reign of his brother Vonones II, until Vologases I gave Atropatene to Pacorus (51 CE).',
           '自阿尔塔巴努斯即位（约6年）起：以此为基地讨帕提亚之沃诺奈斯一世（12年），其弟沃诺奈斯二世长期在位，至沃洛吉斯一世以阿特罗帕特尼封帕科鲁斯（51年）止。')],
   src='enwiki;' + IRAZ)

# Orontid Armenia (P01400)
OA_EN = ('The kingdom of Greater Armenia under the Orontid house (Eruandids), satraps of Armenia under the Achaemenids since Orontes I (401). After Alexander the Orontids ruled as kings '
         '(c. 321; enwiki "Kingdom of Armenia (antiquity)"), formally under the Seleucids from 301 but with their own wars: Orontes III held off Neoptolemus, and "Ardoates, king of Armenia" '
         '(Diodorus; Toumanoff: Orontes III) helped Ariarathes II recover Cappadocia. ' + (
         'Sames, Arsames and Xerxes ruled the western branch in Sophene (a separate polity, S192 D2 a; Iranica, Marciak); ' if A2 else
         'Sames, Arsames and Xerxes ruled the western branch in Sophene (P00113, S192 D2 b; Iranica, Marciak); ') +
         'enwiki\'s king list places them in Greater Armenia between Orontes III and Orontes IV. Orontes IV (c. 212–200), with his capital at Armavir and a Greek court, was overthrown by '
         'Artaxias, Antiochus III\'s strategos, c. 201/200. Ends in 200 BCE; the Artaxiad kingdom from 189 is a separate polity (S28: a Seleucid governor of disputed Orontid descent after '
         'eleven years of Seleucid rule). ' + T_A[0] + 'Diodorus on Orontes (c. 316) and the Greek inscriptions of Armavir.')
OA_ZH = ('奥龙特斯家（耶鲁安德家）统治之大亚美尼亚王国，自奥龙特斯一世（前401年）起世任阿契美尼德之亚美尼亚总督。亚历山大之后奥龙特斯家称王（约前321年；英文维基“亚美尼亚王国（古代）”），'
         '前301年起名义奉塞琉古，然自行征战：奥龙特斯三世拒涅俄普托勒摩斯，“亚美尼亚王阿尔多阿特斯”（狄奥多罗斯；图曼诺夫：即奥龙特斯三世）助阿里阿拉特二世收复卡帕多西亚。' + (
         '萨梅斯、阿尔萨梅斯与薛西斯统治索菲尼之西支（另一政权，S192 D2 a；伊朗百科全书、马尔恰克）；' if A2 else '萨梅斯、阿尔萨梅斯与薛西斯统治索菲尼之西支（P00113，S192 D2 b；伊朗百科全书、马尔恰克）；') +
         '英文维基王表将其列于奥龙特斯三世与四世之间之大亚美尼亚。奥龙特斯四世（约前212—前200年）都阿尔马维尔，宫廷用希腊语，约前201/200年为安条克三世之将军阿尔塔什斯所推翻。'
         '前200年止；前189年起之阿尔塔什斯王国为另一政权（S28：塞琉古统治十一年后由奥龙特斯血统存疑之塞琉古总督建立）。' + T_A[1] + '狄奥多罗斯载奥龙特斯（约前316年）与阿尔马维尔之希腊文铭文。')
d.set_polity(ORA, enwiki='Orontid dynasty', wikidata='Q653865', founder_en='Orontes III', founder_zh='奥龙特斯三世', present_day_codes='ARM;TUR', source=W + ';' + IROR)
SPN(ORA, 1, 'enwiki;' + IROR, OA_EN, OA_ZH, start=-321, end=-200, start_precision='circa', end_precision='circa', certainty='disputed')
rp(ORA, [P(-321, -200, 'Orontid kingdom', '奥龙特斯王国',
           'The whole polity: from the Orontid satraps\' kingship after Alexander (c. 321 BCE): Seleucid suzerainty from 301, Orontes III and Orontes IV at Armavir, until Artaxias overthrew Orontes IV (200 BCE); no datable turning point divides it.',
           '全部存续期：自亚历山大之后奥龙特斯家总督称王（约前321年）起：前301年起奉塞琉古，奥龙特斯三世与四世都阿尔马维尔，至阿尔塔什斯推翻奥龙特斯四世（前200年）止；其间无可系年之转折。')],
   src='enwiki;' + IROR)

# Artaxiad Armenia (P00137; D4)
AR_EN = ('The kingdom of Greater Armenia under Artaxias I and his house, with its capital at Artaxata. Artaxias, Antiochus III\'s strategos in Armenia since c. 200 and an Orontid of a junior '
         'line by his own Aramaic boundary stones, declared himself king after Magnesia (189; Iranica: reigned 189–160) with Rome\'s consent; Antiochus IV captured him (165) but restored him. '
         'Tigranes II the Great (95–55) annexed Sophene (95), took Parthian lands and Syria (83 or 74), built Tigranocerta and styled himself king of kings; Lucullus defeated him (69) and '
         'Pompey\'s settlement (66) left him Armenia as a friend of Rome. ' + (
         'Antony captured Artavasdes II (34) and garrisoned Armenia: a gap (S192 D4 a); ' if A4 else 'Antony captured Artavasdes II (34); his son Artaxias II succeeded at once with Parthian help (S192 D4 b, no gap); ') +
         'Tigranes III was installed by Tiberius at the Armenians\' request (20), a prince of the house (investiture); Augustus\' Median nominee Artavasdes III (5–2) is recorded as a rival claimant. '
         'Ends c. 1 CE with the death of Tigranes IV; afterwards Rome and Parthia installed kings of their choice (V1). Nominal end: 12 CE (Erato\'s last deposition). '
         + T_A[0] + 'Artaxias I\'s Aramaic boundary stones and the royal coinage.')
AR_ZH = ('阿尔塔什斯一世及其家族统治之大亚美尼亚王国，都阿尔塔沙特。阿尔塔什斯约自前200年任安条克三世之亚美尼亚将军，据其阿拉姆文界石为奥龙特斯家旁支，于马格尼西亚之战后（前189年；伊朗百科全书：在位前189—前160年）经罗马同意称王；'
         '安条克四世俘之（前165年）复释之。提格兰二世大帝（前95—前55年）并索菲尼（前95年），取帕提亚之地与叙利亚（前83年或前74年），建提格兰诺塞塔，称万王之王；卢库卢斯败之（前69年），庞培之安排（前66年）使其以罗马之友保有亚美尼亚。' + (
         '安东尼俘阿尔塔瓦斯德二世（前34年）并驻军亚美尼亚：中断（S192 D4 a）；' if A4 else '安东尼俘阿尔塔瓦斯德二世（前34年）；其子阿尔塔什斯二世借帕提亚之助即时继位（S192 D4 b，无中断）；') +
         '提格兰三世应亚美尼亚人之请由提比略扶立（前20年），属王室成员（册封）；奥古斯都所立之米底人阿尔塔瓦斯德三世（前5—前2年）记为对立君主。'
         '约1年提格兰四世死而终；其后罗马与帕提亚各立其君（V1）。名义终止：12年（埃拉托最后被废）。' + T_A[1] + '阿尔塔什斯一世之阿拉姆文界石与王室钱币。')
AR2_EN = ('After a gap (34–30 BCE: Antony captured Artavasdes II and held Armenia with Roman garrisons), Artaxias II, Artavasdes II\'s eldest son, was restored by Phraates IV of Parthia '
          '(c. 30), killed the Roman garrisons and ruled until his murder (20); the same house returned after four years (§3.3; enwiki "Artaxias II": king from 34/30, on the throne in 30).')
AR2_ZH = '经中断（前34—前30年：安东尼俘阿尔塔瓦斯德二世，以罗马驻军控制亚美尼亚）后，阿尔塔瓦斯德二世之长子阿尔塔什斯二世由帕提亚之弗拉特斯四世复立（约前30年），尽杀罗马驻军，至其遇刺（前20年）；同一王室四年后恢复（§3.3；英文维基“阿尔塔什斯二世”：前34/30年起为王，前30年在位）。'
d.set_polity(ARM, enwiki='Artaxiad dynasty', wikidata='Q597494', founder_en='Artaxias I', founder_zh='阿尔塔什斯一世', present_day_codes='ARM;TUR', source=W + ';' + IRAX)
SPN(ARM, 1, 'enwiki;' + IRAX, AR_EN, AR_ZH, start=-189, end=1, start_precision='exact', end_precision='circa', certainty='probable')
if A4:
    d.add_gap(ARM, last_year=-34, resume_year=-30, source='enwiki;' + IRAX, reason_en='Antony captured Artavasdes II and garrisoned Armenia (S192 D4 a)', note_en=AR2_EN, note_zh=AR2_ZH)
    d.set_span(ARM, 2, certainty='disputed', start_precision='circa', end_precision='circa', source='enwiki;' + IRAX)
AR_PH = [P(-189, -95, 'Artaxias I to Tigranes I', '阿尔塔什斯一世至提格兰一世',
           'From Artaxias I\'s kingship after Magnesia (189 BCE): Artaxata founded, the conquests with Zariadres, Antiochus IV\'s capture of Artaxias (165), Artavasdes I and Tigranes I, until Tigranes II\'s accession (95 BCE).',
           '自马格尼西亚之战后阿尔塔什斯一世称王（前189年）起：建阿尔塔沙特，与扎里亚德雷斯共拓疆土，安条克四世俘阿尔塔什斯（前165年），阿尔塔瓦斯德一世与提格兰一世，至提格兰二世即位（前95年）止。'),
         P(-95, -66, 'Tigranes the Great', '提格兰大帝',
           'From Tigranes II\'s accession (95 BCE): Sophene annexed, Parthian lands and Syria taken, Tigranocerta built, defeat by Lucullus (69), until Pompey\'s settlement (66 BCE).',
           '自提格兰二世即位（前95年）起：并索菲尼，取帕提亚之地与叙利亚，建提格兰诺塞塔，为卢库卢斯所败（前69年），至庞培之安排（前66年）止。'),
         P(-66, -34, 'Friend and ally of Rome', '罗马之友与盟邦',
           'From Pompey\'s settlement (66 BCE): Tigranes II and Artavasdes II between Rome and Parthia, Crassus\' war (53) and Antony\'s Median campaign (36), until Antony captured Artavasdes II (34 BCE).',
           '自庞培之安排（前66年）起：提格兰二世与阿尔塔瓦斯德二世周旋于罗马与帕提亚之间，克拉苏之战（前53年）与安东尼之米底远征（前36年），至安东尼俘阿尔塔瓦斯德二世（前34年）止。'),
         P(-30 if A4 else -34, -20, 'Artaxias II', '阿尔塔什斯二世',
           ('From Artaxias II\'s restoration by Phraates IV (c. 30 BCE): ' if A4 else 'From Artaxias II\'s accession after his father\'s capture (34 BCE): ') + 'a pro-Parthian king who massacred the Roman garrisons, until his murder in the palace (20 BCE).',
           ('自弗拉特斯四世复立阿尔塔什斯二世（约前30年）起：' if A4 else '自其父被俘后阿尔塔什斯二世即位（前34年）起：') + '亲帕提亚之王，尽杀罗马驻军，至其于宫中遇刺（前20年）止。'),
         P(-20, 1, 'Tigranes III to Tigranes IV', '提格兰三世至四世',
           'From Tigranes III\'s installation by Tiberius (20 BCE): Tigranes IV and Erato against Rome, Augustus\' nominee Artavasdes III (5–2), until Tigranes IV\'s death (c. 1 CE).',
           '自提比略扶立提格兰三世（前20年）起：提格兰四世与埃拉托抗罗马，奥古斯都所立之阿尔塔瓦斯德三世（前5—前2年），至提格兰四世死（约1年）止。')]
rp(ARM, AR_PH, src='enwiki;' + IRAX)

# Sophene (P00113; D2)
SO_EN = ('The kingdom of Sophene under Zariadres and his heirs, with its royal cities at Arsamosata and Carcathiocerta. Zariadres, an Orontid of a different branch (Marciak; perhaps the '
         'father of Artaxias I), was set over Sophene as Antiochus III\'s strategos (c. 200; Britannica) and took the royal title after Magnesia, as Artaxias did in Armenia (Iranica: kings since 189); '
         'he conquered Acilisene and other districts. Mithrobouzanes held off Artaxias\' claim with Cappadocian help; Arkathias (known from coins, 2nd half of the 2nd century; not entered) and '
         'Arsakes or Artanes followed. Parthia under Mithridates II made Sophene recognise its suzerainty. Ends c. 95 BCE, when Tigranes II of Armenia deposed Arsakes and annexed Sophene. ')
SO_ZH = ('扎里亚德雷斯及其后嗣统治之索菲尼王国，王城阿尔萨莫萨塔与卡尔卡提奥塞塔。扎里亚德雷斯为奥龙特斯家另一支（马尔恰克；或即阿尔塔什斯一世之父），以安条克三世之将军治索菲尼（约前200年；不列颠百科全书），'
         '马格尼西亚之战后如阿尔塔什斯之于亚美尼亚称王（伊朗百科全书：前189年起为王）；征服阿基利塞内等地。米特罗布扎内斯借卡帕多西亚之助拒阿尔塔什斯之索；其后为阿尔卡提阿斯（见于钱币，2世纪后半；未列）与阿尔萨克斯（或阿尔塔内斯）。'
         '帕提亚之米特里达梯二世使索菲尼承认其宗主权。约前95年亚美尼亚之提格兰二世废阿尔萨克斯、并索菲尼而终。')
d.set_polity(SOP, enwiki='Kingdom of Sophene', wikidata='Q2626105', founder_en='Zariadres' if A2 else 'Sames I', founder_zh='扎里亚德雷斯' if A2 else '萨梅斯一世',
             qualifier_en='Zariadrid' if A2 else '', qualifier_zh='扎里亚德雷斯王朝' if A2 else '', source=W + ';' + BRZ)
if A2:
    SPN(SOP, 1, 'enwiki;' + BRZ + ';' + IROR, SO_EN[0].upper() + SO_EN[1:] + 'The Orontid kingdom of Sophene before Zariadres is a separate polity (S192 D2 a: a Seleucid appointee of a different branch after a decade of Seleucid rule, §3.3 criterion 1, as Orontid and Artaxiad Armenia, S28). '
        + T_A[0] + 'the coins of Zariadres\' successors and Polybius.', SO_ZH + '扎里亚德雷斯以前之奥龙特斯王朝索菲尼王国为另一政权（S192 D2 a：塞琉古统治十年后由另一支之塞琉古所任者建立，§3.3第1款，同两亚美尼亚，S28）。'
        + T_A[1] + '扎里亚德雷斯后继者之钱币与波利比乌斯。', start=-189, end=-95, start_precision='exact', end_precision='circa', certainty='probable')
    rp(SOP, [P(-189, -95, 'Zariadres and his heirs', '扎里亚德雷斯及其后嗣',
               'The whole polity: from Zariadres\' royal title after Magnesia (189 BCE): conquests with Artaxias, Mithrobouzanes and Arkathias, Parthian suzerainty under Mithridates II, until Tigranes II annexed Sophene (c. 95 BCE).',
               '全部存续期：自马格尼西亚之战后扎里亚德雷斯称王（前189年）起：与阿尔塔什斯共拓疆土，米特罗布扎内斯与阿尔卡提阿斯，米特里达梯二世时奉帕提亚为宗主，至提格兰二世并索菲尼（约前95年）止。')],
       src='enwiki;' + BRZ)
else:
    SPN(SOP, 1, 'enwiki;' + IROR, OS_EN[0].upper() + OS_EN[1:] + 'Zariadres, an Orontid of a different branch, is read as continuing the house (S192 D2 b), so the decade of Seleucid rule is a gap. ' + T_A[0] + 'Polybius on Xerxes (c. 212) and the coins of Sames and Arsames.',
        OS_ZH + '另一支之奥龙特斯人扎里亚德雷斯视为延续王室（S192 D2 b），故塞琉古统治之十年为中断。' + T_A[1] + '波利比乌斯载薛西斯（约前212年）及萨梅斯、阿尔萨梅斯之钱币。',
        start=-260, end=-95, start_precision='circa', end_precision='circa', certainty='disputed')
    d.add_gap(SOP, last_year=-201, resume_year=-189, source='enwiki;' + BRZ, reason_en='Seleucid rule after Xerxes\' death; Zariadres strategos (S192 D2 b)',
              note_en='After a gap (201–189 BCE: Antiochus III ruled Sophene through his strategos Zariadres), ' + SO_EN[0].lower() + SO_EN[1:].rstrip(), note_zh='经中断（前201—前189年：安条克三世以其将军扎里亚德雷斯治索菲尼）后，' + SO_ZH)
    rp(SOP, [P(-260, -201, 'Sames to Xerxes', '萨梅斯至薛西斯',
               'From Sames (c. 260 BCE): Samosata and Arsamosata founded, Arsames\' support for Antiochus Hierax (227), Xerxes\' submission to Antiochus III (c. 212), until Xerxes was poisoned (c. 201 BCE).',
               '自萨梅斯（约前260年）起：重建萨莫萨塔并建阿尔萨莫萨塔，阿尔萨梅斯助安条克·希拉克斯（前227年），薛西斯降于安条克三世（约前212年），至薛西斯被毒杀（约前201年）止。'),
             P(-189, -95, 'Zariadres and his heirs', '扎里亚德雷斯及其后嗣',
               'From Zariadres\' royal title after Magnesia (189 BCE): conquests with Artaxias, Mithrobouzanes and Arkathias, Parthian suzerainty under Mithridates II, until Tigranes II annexed Sophene (c. 95 BCE).',
               '自马格尼西亚之战后扎里亚德雷斯称王（前189年）起：与阿尔塔什斯共拓疆土，米特罗布扎内斯与阿尔卡提阿斯，米特里达梯二世时奉帕提亚为宗主，至提格兰二世并索菲尼（约前95年）止。')],
       src='enwiki;' + IROR)

# Commagene (P00130; D3)
CO_EN = ('The kingdom of Commagene on the middle Euphrates, with its capital at Samosata, ruled by a branch of the Orontid house. Ptolemaeus, the Seleucid governor and a grandson of Arsames '
         'of Sophene (the Nemrut Dağ ancestor stelae), made himself independent at the death of Antiochus IV Epiphanes (163). Mithridates I Callinicus married the Seleucid princess Laodice VII '
         'Thea and probably accepted the suzerainty of Tigranes II; Antiochus I Theos, an ally of Pompey (64), built the royal sanctuary of Nemrut Dağ and was besieged by Antony at Samosata (38). '
         'Mithridates II fought for Antony at Actium (31) and then served Augustus; Augustus executed his brother (29) and confirmed Mithridates III (20) and Antiochus III. Ends in 17 CE, when Tiberius '
         'annexed Commagene to the province of Syria at Antiochus III\'s death. ' + (
         'Caligula installed Antiochus IV (38), deposed him and Claudius restored him (41) until Vespasian\'s annexation (72): kings given and taken away by the emperors (T2), recorded i5_v1 '
         '(S192 D3 a). Nominal end: 72 CE (Vespasian\'s annexation). ' if A3 else 'Antiochus IV\'s kingdom (41–72) is a second span (S192 D3 b). ') +
         'Antiochus I\'s death is placed in 38 (enwiki\'s list), 36 or c. 31 BCE (enwiki "Mithridates II": succeeded c. 31; disputed). ' + T_A[0] + 'the coins and inscriptions of the kings (Nemrut Dağ, Arsameia).')
CO_ZH = ('幼发拉底河中游之科马基尼王国，都萨莫萨塔，由奥龙特斯家一支统治。塞琉古总督、索菲尼阿尔萨梅斯之孙托勒密乌斯（内姆鲁特山祖先碑）于安条克四世死时（前163年）自立。'
         '米特里达梯一世卡利尼库斯娶塞琉古公主劳迪丝七世，或奉提格兰二世为宗主；安条克一世（神王），庞培之盟友（前64年），建内姆鲁特山王家圣所，前38年为安东尼围于萨莫萨塔。'
         '米特里达梯二世于亚克兴为安东尼而战（前31年），后事奥古斯都；奥古斯都诛其弟（前29年），确认米特里达梯三世（前20年）与安条克三世。17年安条克三世死，提比略并科马基尼于叙利亚行省而终。' + (
         '卡利古拉立安条克四世（38年）复废之，克劳狄乌斯复立（41年），至韦斯巴芗吞并（72年）：君位由皇帝予夺（T2），记为i5_v1（S192 D3 a）。名义终止：72年（韦斯巴芗吞并）。' if A3 else
         '安条克四世之王国（41—72年）为第二存续区间（S192 D3 b）。') +
         '安条克一世之卒年有前38年（英文维基列表）、前36年或约前31年（英文维基“米特里达梯二世”：约前31年继位）诸说（有争议）。' + T_A[1] + '诸王之钱币与铭文（内姆鲁特山、阿尔萨梅亚）。')
d.set_polity(COM, enwiki='Commagene', wikidata='Q332137', founder_en='Ptolemaeus', founder_zh='托勒密乌斯', source=W + ';' + ECC)
SPN(COM, 1, 'enwiki;' + ECC, CO_EN, CO_ZH, start=-163, end=17, start_precision='circa', end_precision='exact', certainty='probable')
CO_PH = [P(-163, -109, 'Ptolemaeus and Sames II', '托勒密乌斯与萨梅斯二世',
           'From Ptolemaeus\' break with the Seleucids (163 BCE): Samosata fortified under Sames II, until Mithridates I Callinicus\' accession (109 BCE).',
           '自托勒密乌斯脱离塞琉古（前163年）起：萨梅斯二世时加固萨莫萨塔，至米特里达梯一世卡利尼库斯即位（前109年）止。'),
         P(-109, -70, 'Mithridates I Callinicus', '米特里达梯一世卡利尼库斯',
           'From Mithridates I\'s accession (109 BCE): marriage to Laodice VII Thea and Armenian suzerainty under Tigranes II, until Antiochus I\'s accession (70 BCE).',
           '自米特里达梯一世即位（前109年）起：娶劳迪丝七世，提格兰二世时奉亚美尼亚为宗主，至安条克一世即位（前70年）止。'),
         P(-70, -31, 'Antiochus I Theos', '安条克一世（神王）',
           'From Antiochus I\'s accession (70 BCE): Pompey\'s confirmation (64), the royal cult and the sanctuary of Nemrut Dağ, Antony\'s siege of Samosata (38), until his death (c. 31 BCE).',
           '自安条克一世即位（前70年）起：庞培之确认（前64年），王家崇拜与内姆鲁特山圣所，安东尼围萨莫萨塔（前38年），至其死（约前31年）止。'),
         P(-31, 17, 'Mithridates II to Antiochus III', '米特里达梯二世至安条克三世',
           'From Mithridates II\'s accession and Actium (31 BCE): Zeugma ceded to Rome, Mithridates III and Antiochus III as Augustus\' allies, until Tiberius annexed Commagene (17 CE).',
           '自米特里达梯二世即位与亚克兴之战（前31年）起：割泽乌格玛予罗马，米特里达梯三世与安条克三世为奥古斯都之盟友，至提比略并科马基尼（17年）止。')]
if not A3:
    d.add_span(COM, start=41, end=72, start_precision='exact', end_precision='exact', certainty='probable', source='enwiki;' + ECC,
               phase=dict(name_en='Antiochus IV', name_zh='安条克四世'),
               note_en='After a gap (17–41 CE: a Roman province; Caligula\'s brief grant of 38–40 is not counted), Claudius restored Antiochus IV, son of Antiochus III, with part of Cilicia (41); the same house returned after 24 years (§3.3, S192 D3 b). Ends in 72 CE, when Vespasian annexed Commagene.',
               note_zh='经中断（17—41年：罗马行省；卡利古拉38—40年之短暂授予不计）后，克劳狄乌斯复立安条克三世之子安条克四世并益以奇里乞亚一部（41年）；同一王室于24年后恢复（§3.3，S192 D3 b）。72年韦斯巴芗并科马基尼而终。')
    CO_PH.append(P(41, 72, 'Antiochus IV', '安条克四世',
                   'From Claudius\' restoration of Antiochus IV (41 CE): Rough Cilicia added, service against the Clitae (53) and in Corbulo\'s Armenian war (59), until Vespasian\'s annexation (72 CE).',
                   '自克劳狄乌斯复立安条克四世（41年）起：益以崎岖奇里乞亚，讨克利泰人（53年），从科尔布洛征亚美尼亚（59年），至韦斯巴芗吞并（72年）止。'))
rp(COM, CO_PH, src='enwiki;' + ECC)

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

# --- Achaemenid Empire (legacy rows re-dated after enwiki "List of monarchs of Iran" and Livius)
SA = 'enwiki;' + LAC
LA = ('enwiki "List of monarchs of Iran"; Livius', '英文维基“伊朗君主列表”；Livius')
SH = 'title.shahanshah'
R(ACH, 'R001377', 'Cyrus II', '居鲁士二世', -550, -530, SH, **EX, src=SA, lst=LA, alt_en='Cyrus the Great', alt_zh='居鲁士大帝',
  x_en='king of kings from the capture of Ecbatana (550) to his death (November 530); king of Anshan from 559 (separate row)', x_zh='自取埃克巴坦那（前550年）至其死（前530年11月）为万王之王；前559年起为安善王（另行）')
R(ACH, 'R001378', 'Cambyses II', '冈比西斯二世', -530, -522, SH, **EX, src=SA, lst=LA, x_en='son of Cyrus II; conquered Egypt (525)', x_zh='居鲁士二世之子；征服埃及（前525年）')
R(ACH, 'R001379', 'Bardiya', '巴尔迪亚', -522, -522, SH, sp='exact', ep='exact', cert='disputed', src=SA, lst=LA, alt_en='Smerdis', alt_zh='斯梅尔迪斯',
  x_en='son of Cyrus II, or the impostor Gaumata of the Behistun inscription; 1 July – 29 September 522', x_zh='居鲁士二世之子，或贝希斯敦铭文所称之冒名者高墨达；前522年7月1日—9月29日')
R(ACH, 'R001380', 'Darius I', '大流士一世', -522, -486, SH, **EX, src=SA, lst=LA, alt_en='Darius the Great', alt_zh='大流士大帝',
  x_en='29 September 522 – October 486; of a collateral branch, claimed descent from Teispes', x_zh='前522年9月29日—前486年10月；出自旁支，自称泰斯皮斯之后')
R(ACH, 'R001381', 'Xerxes I', '薛西斯一世', -486, -465, SH, **EX, src=SA, lst=LA, x_en='son of Darius I and Atossa', x_zh='大流士一世与阿托莎之子')
R(ACH, 'R001382', 'Artaxerxes I', '阿尔塔薛西斯一世', -465, -424, SH, **EX, src=SA, lst=LA, x_en='August 465 – c. December 424 (Livius: after 24 December 424)', x_zh='前465年8月—约前424年12月（Livius：前424年12月24日后）')
R(ACH, 'R001383', 'Xerxes II', '薛西斯二世', -424, -423, SH, sp='exact', ep='exact', cert='probable', src=SA, lst=LA, x_en='45 days (December 424 – January 423)', x_zh='在位45日（前424年12月—前423年1月）')
R(ACH, 'R001384', 'Sogdianus', '索格狄亚努斯', -423, -423, SH, sp='exact', ep='exact', cert='probable', src=SA, lst=LA, x_en='illegitimate son of Artaxerxes I; about a month', x_zh='阿尔塔薛西斯一世之庶子；约一月')
R(ACH, 'R001385', 'Darius II', '大流士二世', -423, -404, SH, **EX, src=SA, lst=LA, alt_en='Ochus', alt_zh='奥克斯', x_en='February 423 – March 404', x_zh='前423年2月—前404年3月')
R(ACH, 'R001386', 'Artaxerxes II', '阿尔塔薛西斯二世', -404, -358, SH, **EX, src=SA, lst=LA, x_en='3 April 404 – after January 358', x_zh='前404年4月3日—前358年1月后')
R(ACH, 'R001387', 'Artaxerxes III', '阿尔塔薛西斯三世', -358, -338, SH, **EX, src=SA, lst=LA, x_en='reconquered Egypt (343)', x_zh='收复埃及（前343年）')
R(ACH, 'R001388', 'Artaxerxes IV', '阿尔塔薛西斯四世', -338, -336, SH, **EX, src=SA, lst=LA, alt_en='Arses', alt_zh='阿尔塞斯', x_en='son of Artaxerxes III', x_zh='阿尔塔薛西斯三世之子')
R(ACH, 'R001389', 'Darius III', '大流士三世', -336, -330, SH, **EX, src=SA, lst=LA, x_en='June 336 – July 330; killed by Bessus after Gaugamela', x_zh='前336年6月—前330年7月；高加米拉之战后为柏萨斯所杀')

# --- Seleucid Empire (legacy rows after enwiki "Seleucid dynasty")
SS = 'enwiki'
LS = ('enwiki "Seleucid dynasty"', '英文维基“塞琉古王朝”')
B, BQ = 'title.basileus', 'title.basilissa'
for rid, en, zh, s, e, kw in [
        ('R002616', 'Seleucus I Nicator', '塞琉古一世', -312, -281, dict(sp='exact', ep='exact', cert='certain', x_en='satrap of Babylonia (returned 312), king from 305', x_zh='巴比伦尼亚总督（前312年返回），前305年起称王')),
        ('R002617', 'Antiochus I Soter', '安条克一世', -281, -261, dict(sp='exact', ep='exact', cert='certain', x_en='co-ruler from 291', x_zh='前291年起共治')),
        ('R002618', 'Antiochus II Theos', '安条克二世', -261, -246, dict(sp='exact', ep='exact', cert='certain')),
        ('R002619', 'Seleucus II Callinicus', '塞琉古二世', -246, -225, dict(sp='exact', ep='exact', cert='certain')),
        ('R002621', 'Seleucus III Ceraunus', '塞琉古三世', -225, -223, dict(sp='exact', ep='exact', cert='certain', x_en='killed by his officers', x_zh='为部将所杀')),
        ('R002622', 'Antiochus III the Great', '安条克三世', -223, -187, dict(sp='exact', ep='exact', cert='certain')),
        ('R002623', 'Seleucus IV Philopator', '塞琉古四世', -187, -175, dict(sp='exact', ep='exact', cert='certain')),
        ('R002624', 'Antiochus IV Epiphanes', '安条克四世', -175, -164, dict(sp='exact', ep='exact', cert='certain')),
        ('R002625', 'Antiochus V Eupator', '安条克五世', -164, -162, dict(sp='exact', ep='exact', cert='probable', x_en='164–162 (the family tree gives 164–161)', x_zh='前164—前162年（世系表作前164—前161年）')),
        ('R002626', 'Demetrius I Soter', '德米特里一世', -162, -150, dict(sp='exact', ep='exact', cert='probable')),
        ('R002627', 'Alexander I Balas', '亚历山大一世', -150, -145, dict(sp='exact', ep='exact', cert='probable', x_en='claimed to be a son of Antiochus IV', x_zh='自称安条克四世之子')),
        ('R002629', 'Demetrius II Nicator', '德米特里二世', -145, -138, dict(sp='exact', ep='exact', cert='probable', x_en='first reign; captured by the Parthians (138)', x_zh='第一次在位；为帕提亚所俘（前138年）')),
        ('R002631', 'Antiochus VII Sidetes', '安条克七世', -138, -129, dict(sp='exact', ep='exact', cert='certain', x_en='fell in his eastern campaign against Parthia', x_zh='东征帕提亚阵亡')),
        ('R002632', 'Demetrius II Nicator', '德米特里二世', -129, -125, dict(sp='exact', ep='exact', cert='probable', x_en='second reign; murdered at the instigation of Cleopatra Thea', x_zh='第二次在位；因克娄巴特拉·西娅之唆使被杀')),
        ('R002634', 'Seleucus V Philometor', '塞琉古五世', -126, -125, dict(sp='circa', ep='circa', cert='probable', x_en='killed by his mother Cleopatra Thea', x_zh='为其母克娄巴特拉·西娅所杀')),
        ('R002636', 'Antiochus VIII Grypus', '安条克八世', -125, -96, dict(sp='exact', ep='exact', cert='probable')),
        ('R002637', 'Antiochus IX Cyzicenus', '安条克九世', -114, -96, dict(cert='disputed', x_en='116 or 113 – 96; ruled Coele-Syria against his half-brother', x_zh='前116或前113—前96年；与其异母兄争立，据柯里叙利亚')),
        ('R002638', 'Seleucus VI Epiphanes', '塞琉古六世', -96, -94, dict(cert='probable')),
        ('R002639', 'Demetrius III Eucaerus', '德米特里三世', -96, -87, dict(cert='probable', x_en='king at Damascus', x_zh='大马士革之王')),
        ('R002640', 'Antiochus X Eusebes', '安条克十世', -95, -92, dict(cert='disputed', x_en='95–92 or 95–88', x_zh='前95—前92年或前95—前88年')),
        ('R002641', 'Antiochus XI Epiphanes', '安条克十一世', -94, -93, dict(cert='probable', x_en='twin brother and co-king of Philip I', x_zh='腓力一世之孪生兄弟与共治王')),
        ('R002642', 'Philip I Philadelphus', '腓力一世', -94, -83, dict(cert='disputed', x_en='94 to 83 or 75 (numismatic evidence suggests 75)', x_zh='前94至前83年或前75年（钱币证据示前75年）')),
        ('R002643', 'Antiochus XII Dionysus', '安条克十二世', -87, -82, dict(cert='probable', x_en='king at Damascus; fell against the Nabataeans', x_zh='大马士革之王；与纳巴泰人作战阵亡')),
        ('R002644', 'Antiochus XIII Asiaticus', '安条克十三世', -69, -64, dict(sp='exact', ep='exact', cert='probable', x_en='claimed the throne with his mother Cleopatra Selene from c. 75 (enwiki list: 82–64); king in Antioch, confirmed by Lucullus (69), deposed by Pompey (64) (Livius: 69–64)', x_zh='约前75年起与其母克娄巴特拉·塞勒涅称王（英文维基列表：前82—前64年）；安条克之王，卢库卢斯确认（前69年），庞培废之（前64年）（Livius：前69—前64年）')),
        ('R002645', 'Philip II Philoromaeus', '腓力二世', -65, -64, dict(cert='disputed', x_en='rival of Antiochus XIII in Antioch; 65–64 or from 69', x_zh='安条克十三世于安条克之对手；前65—前64年或自前69年'))]:
    R(SEL, rid, en, zh, s, e, B, src=SS + (';' + LA13 if rid == 'R002644' else ''), lst=LS, **kw)
for rid, en, zh, s, e, kw in [
        ('R002620', 'Antiochus Hierax', '安条克·希拉克斯', -240, -226, dict(cert='probable', x_en='co-ruler in Asia Minor, then at war with his brother Seleucus II (the War of the Brothers); killed in Thrace (226)', x_zh='小亚细亚共治者，后与其兄塞琉古二世交战（兄弟之战）；死于色雷斯（前226年）')),
        ('R002628', 'Antiochus VI Dionysus', '安条克六世', -144, -142, dict(cert='disputed', x_en='145/144–142/141; son of Alexander Balas, set up by Diodotus Tryphon against Demetrius II', x_zh='前145/144—前142/141年；亚历山大·巴拉斯之子，狄奥多图斯·特里丰立之以抗德米特里二世')),
        ('R002630', 'Diodotus Tryphon', '狄奥多图斯·特里丰', -142, -138, dict(cert='probable', x_en='a general outside the house who killed Antiochus VI and took the throne', x_zh='王室以外之将军，杀安条克六世而篡位')),
        ('R002633', 'Alexander II Zabinas', '亚历山大二世', -128, -123, dict(cert='probable', x_en='counter-king set up by Ptolemy VIII, claiming to be an adoptive son of Antiochus VII', x_zh='托勒密八世所立之对立王，自称安条克七世之养子'))]:
    R(SEL, rid, en, zh, s, e, B, role='rival_claimant', src=SS, lst=LS, **kw)
R(SEL, 'R002635', 'Cleopatra Thea', '克娄巴特拉·西娅', -125, -121, BQ, cert='probable', src=SS, lst=LS, x_en='queen in her own right, then co-regent with Antiochus VIII (the legacy row gave 126–123)', x_zh='自为女王，后与安条克八世共摄（旧行作前126—前123年）')
R(SEL, None, 'Antiochus', '安条克', -210, -193, B, cert='probable', src=SS, lst=LS, x_en='son of Antiochus III, co-king with his father', x_zh='安条克三世之子，与其父共治')
R(SEL, None, 'Antiochus', '安条克', -175, -170, B, cert='probable', src=SS, lst=LS, x_en='son of Seleucus IV, co-king with Antiochus IV', x_zh='塞琉古四世之子，与安条克四世共治')
R(SEL, None, 'Achaeus', '阿凯厄斯', -220, -213, B, role='rival_claimant', cert='probable', src=SS, lst=('enwiki "Achaeus (general)"', '英文维基“阿凯厄斯（将军）”'),
  x_en='Seleucid commander in Asia Minor, a kinsman of the house, who took the royal title at Sardis; captured and executed by Antiochus III', x_zh='塞琉古于小亚细亚之统帅，王室亲族，于萨第斯称王；为安条克三世所擒杀')

# --- Cappadocia (legacy rows after enwiki "List of rulers of Cappadocia"; D1)
SC = 'enwiki;' + DER
LC = ('enwiki "List of rulers of Cappadocia"', '英文维基“卡帕多西亚统治者列表”')
R(CAP, 'R002579', 'Ariarathes I', '阿里阿拉特一世', -331, -322, sp='exact', ep='exact', cert='probable', src=SC, lst=LC, x_en='satrap from c. 350; crucified by Perdiccas (322)', x_zh='约前350年起为总督；为佩尔狄卡斯钉死（前322年）')
R(CAP, 'R002580', 'Ariarathes II', '阿里阿拉特二世', -301, -280, cert='probable', src=SC, lst=LC, x_en='adopted son of Ariarathes I; prince under Seleucid suzerainty', x_zh='阿里阿拉特一世之养子；奉塞琉古为宗主之王侯')
R(CAP, 'R002581', 'Ariaramnes', '阿里阿拉姆涅斯', -280, -230, cert='probable', src=SC, lst=LC, x_en='made his son Ariarathes III co-ruler (c. 255)', x_zh='立其子阿里阿拉特三世为共治者（约前255年）')
R(CAP, 'R002582', 'Ariarathes III', '阿里阿拉特三世', -255, -220, cert='probable', src=SC, lst=LC, x_en='co-ruler from c. 255; the first to take the royal title; married Stratonice, daughter of Antiochus II', x_zh='约前255年起共治；首位称王者；娶安条克二世之女斯特拉托尼丝')
R(CAP, 'R002583', 'Ariarathes IV Eusebes', '阿里阿拉特四世', -220, -163, cert='probable', src=SC, lst=LC)
R(CAP, 'R002584', 'Ariarathes V Eusebes Philopator', '阿里阿拉特五世', -163, -130, cert='probable', src=SC, lst=LC, x_en='fell fighting Aristonicus for Rome (130)', x_zh='为罗马讨阿里斯东尼科斯阵亡（前130年）')
R(CAP, 'R002585', 'Orophernes', '奥罗费尔涅斯', -158, -156, role='rival_claimant', cert='probable', src=SC, lst=LC, x_en='usurper backed by Demetrius I (158–156; the list gives 157)', x_zh='德米特里一世支持之篡位者（前158—前156年；列表作前157年）')
R(CAP, 'R002586', 'Ariarathes VI Epiphanes Philopator', '阿里阿拉特六世', -130, -116, cert='probable', src=SC, lst=LC, x_en='killed at Mithridates VI\'s instigation', x_zh='因米特里达梯六世之唆使被杀')
R(CAP, 'R002587', 'Ariarathes VII Philometor', '阿里阿拉特七世', -116, -101, cert='probable', src=SC, lst=LC, x_en='murdered by Mithridates VI (c. 101)', x_zh='为米特里达梯六世所杀（约前101年）')
R(CAP, 'R002588', 'Ariarathes VIII', '阿里阿拉特八世', -101, -96, cert='disputed', src=SC, lst=LC, x_en='the last of the house; called in by the nobles against Ariarathes IX, soon driven out by Mithridates VI', x_zh='王室最后一人；贵族迎立以抗阿里阿拉特九世，旋为米特里达梯六世所逐')
R(CAP, 'R002589', 'Ariarathes IX Eusebes Philopator', '阿里阿拉特九世', -100, -95, role='rival_claimant', cert='probable', src=SC, lst=LC,
  x_en='son of Mithridates VI, set up by his father (an outsider installed by the overlord, recorded i5_v1); restored by Pontus in 93/92 and 89–85', x_zh='米特里达梯六世之子，由其父所立（宗主所立之外人，记为i5_v1）；前93/92年与前89—前85年为本都复立')
AB_ROWS = [R(CAP, 'R002590', 'Ariobarzanes I Philoromaios', '阿里奥巴扎内斯一世', -95, -89, sp='exact', cert='probable', src=SC, lst=LC, x_en='elected by the Cappadocians with the Senate\'s leave (95); driven out by Tigranes in 93/92 and restored by Sulla; driven out by Mithridates VI (89)', x_zh='经元老院许可为卡帕多西亚人选立（前95年）；前93/92年为提格兰所逐，苏拉复立之；前89年为米特里达梯六世所逐'),
           R(CAP, None, 'Ariobarzanes I Philoromaios', '阿里奥巴扎内斯一世', -85, -63, sp='exact', cert='probable', src=SC, lst=LC, x_en='second tenure: restored by Sulla at the peace of Dardanus (85); abdicated 63/62', x_zh='第二次在位：苏拉依达达诺斯和约复立之（前85年）；前63/62年让位'),
           R(CAP, 'R002591', 'Ariobarzanes II Philopator', '阿里奥巴扎内斯二世', -63, -51, cert='probable', src=SC, lst=LC),
           R(CAP, 'R002592', 'Ariobarzanes III Eusebes Philoromaios', '阿里奥巴扎内斯三世', -51, -42, cert='probable', src=SC, lst=LC, x_en='killed by Cassius (42)', x_zh='为卡西乌斯所杀（前42年）'),
           R(CAP, 'R002593', 'Ariarathes X Eusebes Philadelphos', '阿里阿拉特十世', -42, -36, cert='probable', src=SC, lst=LC, x_en='deposed and executed by Antony (36)', x_zh='为安东尼所废并处死（前36年）')]
if not A1:
    d.move_rulers(AB_ROWS, CAB, reason='the Ariobarzanid kingdom as a separate polity (S192 D1 b)', source=W)
    d.set_ruler('R002589', end='-96', source=SC, reason='clipped to the Ariarathid kingdom (S192 D1 b)')

# --- Atropatene (enwiki "Atropatene", list of rulers: floruits)
ST = 'enwiki;' + IRAZ
LT = ('enwiki "Atropatene"', '英文维基“阿特罗帕特尼”')
R(ATR, 'R002595', 'Atropates', '阿特罗帕特斯', -323, '', cert='probable', src=ST, lst=LT, x_en='satrap of Media under Darius III and Alexander; independent from 323 (Iranica: 321)', x_zh='大流士三世与亚历山大治下之米底总督；前323年起自立（伊朗百科全书：前321年）')
FL(ATR, 'Artabazanes', '阿尔塔巴扎内斯', -220, rid='R002596', cert='probable', src=ST, lst=LT, x_en='submitted to Antiochus III (220; Polybius 5.55); enwiki: fl. 221', x_zh='降于安条克三世（前220年；波利比乌斯5.55）；英文维基：约前221年在位')
FL(ATR, 'Mithridates I', '米特里达梯一世', -67, rid='R002597', src=ST, lst=LT, x_en='son-in-law of Tigranes II (Dio Cassius)', x_zh='提格兰二世之婿（狄奥·卡西乌斯）')
FL(ATR, 'Darius I', '大流士一世', -65, rid='R002598', src=ST, lst=LT, x_en='defeated by Pompey (65)', x_zh='为庞培所败（前65年）')
FL(ATR, 'Ariobarzanes I', '阿里奥巴扎内斯一世', -59, rid='R002599', src=ST, lst=LT)
R(ATR, 'R002600', 'Artavasdes I', '阿尔塔瓦斯德一世', '', -30, cert='disputed', src=ST, lst=LT, x_en='held Phraaspa against Antony (36), then his ally; driven out by Parthia and fled to Octavian (c. 30)', x_zh='守弗拉斯帕抗安东尼（前36年），后为其盟友；为帕提亚所逐，投屋大维（约前30年）')
FL(ATR, 'Asinnalus', '阿辛纳卢斯', -30, rid='R002601', src=ST, lst=LT)
R(ATR, 'R002602', 'Ariobarzanes II', '阿里奥巴扎内斯二世', -20, 4, cert='disputed', src=ST, lst=LT, x_en='from 28 or 20 BCE to 26 June 4 CE; also Augustus\' king of Armenia (2–4)', x_zh='自前28或前20年至4年6月26日；兼为奥古斯都所立之亚美尼亚王（2—4年）')
R(ATR, 'R002603', 'Artavasdes II', '阿尔塔瓦斯德二世', 4, 6, ep='circa', sp='exact', cert='probable', src=ST, lst=LT, x_en='also king of Armenia; killed by his subjects (6)', x_zh='兼为亚美尼亚王；为其臣民所杀（6年）')
R(ATR, 'R002604', 'Artabanus', '阿尔塔巴努斯', 6, 12, cert='disputed', src=ST, lst=LT, x_en='Artavasdes II\'s cousin, his father an Atropatid or a Dahae prince; king of Parthia as Artabanus II from 12', x_zh='阿尔塔瓦斯德二世之堂兄弟，其父或为阿特罗帕特斯家或大益王子；12年起为帕提亚王阿尔塔巴努斯二世')
R(ATR, 'R002605', 'Vonones II', '沃诺奈斯二世', 12, 51, cert='probable', src=ST, lst=LT, x_en='brother of Artabanus; king of Parthia for a few months in 51', x_zh='阿尔塔巴努斯之弟；51年为帕提亚王数月')

# --- Orontid Armenia and Sophene (Iranica table; enwiki lists)
SO_SRC = 'enwiki;' + IROR
LO = ('enwiki "Orontid dynasty"; Iranica', '英文维基“奥龙特斯王朝”；伊朗百科全书')
R(ORA, 'R023699', 'Orontes III', '奥龙特斯三世', -321, -260, cert='disputed', src=SO_SRC, lst=LO, x_en='ruling c. 316 (Diodorus); probably the "Ardoates, king of Armenia" who helped Ariarathes II (Toumanoff); Iranica: ante 280', x_zh='约前316年在位（狄奥多罗斯）；或即助阿里阿拉特二世之“亚美尼亚王阿尔多阿特斯”（图曼诺夫）；伊朗百科全书：前280年以前')
R(ORA, 'R023702', 'Orontes IV', '奥龙特斯四世', -212, -200, cert='probable', src=SO_SRC, lst=LO, x_en='capital Armavir; overthrown by Artaxias (201/200)', x_zh='都阿尔马维尔；为阿尔塔什斯所推翻（前201/200年）')
DEL('R023700', 'Arsames ruled the western branch in Sophene (Iranica, Marciak); his row is kept in the Sophene polity (S192)')
DEL('R023701', 'Xerxes ruled Sophene and Commagene (Polybius 8.23; Iranica); his row is kept in the Sophene polity (S192)')
SOPH_ROWS = ['R002724', 'R002725', 'R002727']
if A2:
    d.move_rulers(SOPH_ROWS, OSO, reason='the Orontid kings of Sophene before Zariadres (S192 D2 a)', source=W)
SOPID = OSO if A2 else SOP
FL(SOPID, 'Sames I', '萨梅斯一世', -260, rid='R002724', src=SO_SRC, lst=LO, x_en='refounded Samosata before 245', x_zh='于前245年前重建萨莫萨塔')
FL(SOPID, 'Arsames I', '阿尔萨梅斯一世', -254, y2=-227, rid='R002725', src=SO_SRC, lst=LO, x_en='sheltered Ziaelas of Bithynia (c. 254) and Antiochus Hierax (227); founded Arsamosata', x_zh='收容比提尼亚之齐埃拉斯（约前254年）与安条克·希拉克斯（前227年）；建阿尔萨莫萨塔')
FL(SOPID, 'Xerxes', '薛西斯', -212, rid='R002727', cert='probable', src=SO_SRC, lst=LO, x_en='surrendered to Antiochus III at Arsamosata (c. 212); poisoned by his wife Antiochis (c. 212 or 202/201)', x_zh='于阿尔萨莫萨塔降于安条克三世（约前212年）；为其妻安条基斯毒杀（约前212年或前202/201年）')
DEL('R002726', 'no "Arsames II" is attested in the sources read (enwiki, Iranica, Marciak); the row duplicated Arsames I (S192)')
SZ = 'enwiki;' + BRZ + ';' + IROR
LZ = ('enwiki "Kingdom of Sophene"', '英文维基“索菲尼王国”')
R(SOP, 'R002728', 'Zariadres', '扎里亚德雷斯', -189, '', cert='probable', src=SZ, lst=LZ, x_en='strategos of Antiochus III from c. 200, king from 189 (Iranica); last recorded 188', x_zh='约前200年起为安条克三世之将军，前189年起为王（伊朗百科全书）；最后见载于前188年')
FL(SOP, 'Mithrobouzanes', '米特罗布扎内斯', -163, rid='R002729', src=SZ, lst=LZ, x_en='restored to his father\'s throne with the help of Ariarathes V of Cappadocia (Diodorus 31.22); enwiki: attested 188–163', x_zh='借卡帕多西亚之阿里阿拉特五世之助复其父位（狄奥多罗斯31.22）；英文维基：见载于前188—前163年')
FL(SOP, 'Arsakes', '阿尔萨克斯', -95, src=SZ, lst=LZ, alt_en='Artanes', alt_zh='阿尔塔内斯', x_en='the last king, deposed by Tigranes II (c. 95)', x_zh='末王，为提格兰二世所废（约前95年）')

# --- Artaxiad Armenia (enwiki "List of Armenian monarchs"; D4)
SR = 'enwiki;' + IRAX
LR = ('enwiki "List of Armenian monarchs"', '英文维基“亚美尼亚君主列表”')
R(ARM, 'R023690', 'Artaxias I', '阿尔塔什斯一世', -189, -160, sp='exact', ep='circa', cert='probable', src=SR, lst=LR, x_en='Iranica: reigned 189–160', x_zh='伊朗百科全书：在位前189—前160年')
R(ARM, 'R023691', 'Artavasdes I', '阿尔塔瓦斯德一世', -160, -115, cert='probable', src=SR, lst=LR)
R(ARM, 'R023692', 'Tigranes I', '提格兰一世', -115, -95, cert='disputed', src=SR, lst=LR, x_en='c. 120 or 115 – 95 (disputed; some omit him)', x_zh='约前120或前115—前95年（有争议；或不计此王）')
R(ARM, 'R002947', 'Tigranes II', '提格兰二世', -95, -55, sp='exact', ep='exact', cert='certain', src=SR, lst=LR, alt_en='Tigranes the Great', alt_zh='提格兰大帝', x_en='styled king of kings', x_zh='称万王之王')
R(ARM, 'R023693', 'Artavasdes II', '阿尔塔瓦斯德二世', -55, -34, sp='exact', ep='exact', cert='certain', src=SR, lst=LR, x_en='captured by Antony (34), executed in Alexandria (31)', x_zh='为安东尼所俘（前34年），于亚历山大里亚被处死（前31年）')
R(ARM, 'R023694', 'Artaxias II', '阿尔塔什斯二世', -30 if A4 else -34, -20, sp='circa', ep='exact', cert='disputed', src=SR, lst=LR, x_en='king from 34 or 30 (restored by Phraates IV); murdered in the palace (20)', x_zh='前34或前30年起为王（弗拉特斯四世复立）；于宫中遇刺（前20年）')
R(ARM, 'R023695', 'Tigranes III', '提格兰三世', -20, -8, sp='exact', cert='probable', src=SR, lst=LR, x_en='installed by Tiberius at the Armenians\' request', x_zh='应亚美尼亚人之请由提比略扶立')
R(ARM, 'R023696', 'Tigranes IV', '提格兰四世', -8, -5, cert='probable', src=SR, lst=LR, x_en='first reign, with his sister and wife Erato, without Augustus\' approval', x_zh='第一次在位，与其妹兼妻埃拉托共治，未得奥古斯都认可')
R(ARM, None, 'Tigranes IV', '提格兰四世', -2, 1, cert='probable', src=SR, lst=LR, x_en='second reign, with Erato, after submitting to Augustus; killed in battle (c. 1 CE)', x_zh='第二次在位，与埃拉托共治，向奥古斯都称臣；战死（约1年）')
R(ARM, 'R023697', 'Erato', '埃拉托', -8, -5, 'title.queen', cert='probable', src=SR, lst=LR, x_en='co-ruler with Tigranes IV (first reign)', x_zh='与提格兰四世共治（第一次）')
R(ARM, None, 'Erato', '埃拉托', -2, 1, 'title.queen', cert='probable', src=SR, lst=LR, x_en='co-ruler with Tigranes IV (second reign; she abdicated after his death; her third reign, 6–12, was by Roman choice)', x_zh='与提格兰四世共治（第二次；其死后退位；6—12年之第三次在位出于罗马之选择）')
R(ARM, 'R023698', 'Artavasdes III', '阿尔塔瓦斯德三世', -5, -2, role='rival_claimant', cert='probable', src=SR, lst=LR, x_en='a Median prince installed by Augustus, expelled by the Armenians', x_zh='奥古斯都所立之米底王子，为亚美尼亚人所逐')

# --- Commagene (enwiki "Commagene", list of rulers; D3)
SM = 'enwiki;' + ECC
LM = ('enwiki "Commagene"', '英文维基“科马基尼”')
R(COM, 'R002905', 'Ptolemaeus', '托勒密乌斯', -163, -130, cert='probable', src=SM, lst=LM, x_en='Seleucid governor who made himself independent; did not take the royal title', x_zh='自立之塞琉古总督；未称王')
R(COM, 'R002906', 'Sames II Theosebes Dikaios', '萨梅斯二世', -130, -109, cert='probable', src=SM, lst=LM)
R(COM, 'R002907', 'Mithridates I Callinicus', '米特里达梯一世', -109, -70, cert='probable', src=SM, lst=LM)
R(COM, 'R002908', 'Antiochus I Theos', '安条克一世', -70, -31, cert='disputed', src=SM, lst=LM, x_en='death placed in 38 (enwiki list), 36 or c. 31', x_zh='卒年有前38年（英文维基列表）、前36年或约前31年诸说')
R(COM, 'R002909', 'Mithridates II', '米特里达梯二世', -31, -20, cert='disputed', src=SM, lst=LM, x_en='succeeded c. 31 (enwiki list: 38); fought for Antony at Actium', x_zh='约前31年继位（英文维基列表：前38年）；于亚克兴为安东尼而战')
R(COM, 'R002910', 'Mithridates III', '米特里达梯三世', -20, -12, cert='probable', src=SM, lst=LM)
R(COM, 'R002911', 'Antiochus III', '安条克三世', -12, 17, cert='probable', ep='exact', src=SM, lst=LM)
if not A3:
    R(COM, None, 'Antiochus IV', '安条克四世', 41, 72, sp='exact', ep='exact', cert='probable', src=SM, lst=LM, x_en='first granted the kingdom by Caligula (38) and deposed; restored by Claudius (41); deposed by Vespasian (72)', x_zh='初由卡利古拉授国（38年）复被废；克劳狄乌斯复立（41年）；为韦斯巴芗所废（72年）')

# --- Cyprus (Kyprios Character, Markou; Esarhaddon's list)
SY = 'enwiki;' + KYP
LY = ('Kyprios Character (Markou); enwiki', 'Kyprios Character（马尔库）；英文维基')
FL(SAL, 'Kisu', '基苏', -673, cert='certain', src='enwiki;' + KYP2, lst=('enwiki "Ten city-kingdoms of Cyprus"', '英文维基“塞浦路斯十城邦王国”'), x_en='"king of Sillu\'a" in Esarhaddon\'s list (673)', x_zh='以撒哈顿贡表之“西卢阿王”（前673年）')
FL(SAL, 'Evelthon', '埃维尔松', -530, cert='probable', src=SY, lst=LY, x_en='received Pheretime of Cyrene (Herodotus 4.162); struck the first Cypriot coins', x_zh='接待昔兰尼之菲蕾提美（希罗多德4.162）；首铸塞浦路斯钱币')
FL(SAL, 'Gorgus', '戈尔戈斯', -499, y2=-480, cert='probable', src=SY, lst=LY, x_en='driven out by his brother Onesilus (499), restored by the Persians; commanded Cypriot ships at Salamis (480; Herodotus)', x_zh='为其弟奥涅西洛斯所逐（前499年），波斯复立之；率塞浦路斯舰队参加萨拉米斯之战（前480年；希罗多德）')
R(SAL, None, 'Onesilus', '奥涅西洛斯', -499, -497, role='rival_claimant', cert='probable', src=SY, lst=LY, x_en='seized the throne from his brother and led the Cypriot rising; fell at Salamis (497)', x_zh='夺其兄之位并领导塞浦路斯起事；战死于萨拉米斯（前497年）')
R(SAL, None, 'Evagoras I', '埃瓦戈拉斯一世', -411, -374, sp='exact', ep='exact', cert='certain', src=SY, lst=LY, x_en='replaced Abdemon (411); assassinated (374)', x_zh='取代阿卜德蒙（前411年）；遇刺（前374年）')
R(SAL, None, 'Nicocles', '尼科克勒斯', -374, -354, sp='exact', cert='probable', src=SY, lst=LY, x_en='son of Evagoras I; the addressee of Isocrates', x_zh='埃瓦戈拉斯一世之子；伊索克拉底所致辞之人')
R(SAL, None, 'Evagoras II', '埃瓦戈拉斯二世', -354, -351, cert='probable', src=SY, lst=LY, x_en='driven out by Pnytagoras (351)', x_zh='为普尼塔戈拉斯所逐（前351年）')
R(SAL, None, 'Pnytagoras', '普尼塔戈拉斯', -351, -331, cert='probable', src=SY, lst=LY, x_en='joined Alexander at the siege of Tyre (332)', x_zh='于推罗之围归附亚历山大（前332年）')
R(SAL, None, 'Nicocreon', '尼科克瑞翁', -331, -310, ep='exact', cert='probable', src=SY, lst=LY, x_en='succeeded after 332; Ptolemy I\'s strategos of Cyprus; died 310/309', x_zh='前332年后继位；托勒密一世之塞浦路斯将军；卒于前310/309年')
FL(PAP, 'Etewandros', '埃特万德罗斯', -673, cert='certain', src='enwiki;' + KYP2, lst=('enwiki "Ten city-kingdoms of Cyprus"', '英文维基“塞浦路斯十城邦王国”'), alt_en='Itūandar', alt_zh='伊图安达尔', x_en='"king of Pappa" in Esarhaddon\'s list (673)', x_zh='以撒哈顿贡表之“帕帕王”（前673年）')
R(PAP, None, 'Nicocles', '尼科克勒斯', '', -309, cert='probable', src=SY, lst=('enwiki "Nicocles of Paphos"', '英文维基“帕福斯之尼科克勒斯”'), x_en='the last king; founded Nea Paphos; forced to kill himself by Ptolemy I (310/309)', x_zh='末王；建新帕福斯；为托勒密一世逼迫自尽（前310/309年）')
R(KIT, None, 'Baalmilk I', '巴尔米勒克一世', -479, '', cert='probable', src=SY, lst=LY, x_en='reign began after 480', x_zh='于前480年后即位')
R(KIT, None, 'Baalrom', '巴尔罗姆', -400, -392, cert='probable', src=SY, lst=LY)
R(KIT, None, 'Milkyaton', '米尔克亚通', -392, -362, cert='probable', src=SY, lst=LY, x_en='392/391 – 362/361; "king of Kition and Idalion"', x_zh='前392/391—前362/361年；“基提翁与伊达利翁之王”')
R(KIT, None, 'Pumayyaton', '普迈亚通', -362, -312, ep='exact', cert='probable', src='enwiki;' + KYP + ';' + ELEC, lst=LY, alt_en='Pygmalion', alt_zh='皮格马利翁', x_en='bought Tamassos; put to death by Ptolemy I (312)', x_zh='购得塔马索斯；为托勒密一世处死（前312年）')
if A7:
    FL(LAP, 'Demonikos I', '德谟尼科斯一世', -500, src=SY, lst=LY, x_en='coins of c. 525–480 naming the king in Phoenician', x_zh='约前525—前480年以腓尼基文载王名之钱币')
    R(LAP, None, 'Sidqmelek', '西德克梅勒克', -450, -425, cert='disputed', src=SY, lst=LY, x_en='"king of Lapethos" on his staters (c. 450–425)', x_zh='其斯塔特币铭“拉佩索斯王”（约前450—前425年）')
    FL(LAP, 'Demonikos II', '德谟尼科斯二世', -388, src=SY, lst=LY, x_en='siglos dated 388/387', x_zh='有前388/387年之西格洛斯币')
    FL(LAP, 'Praxippos', '普拉克西波斯', -312, cert='probable', src='enwiki;' + ELEC, lst=LY, x_en='the last king, arrested by Ptolemy I (312)', x_zh='末王，为托勒密一世所拘（前312年）')
    R(MAR, None, 'Sasmas', '萨斯马斯', -470, -450, cert='disputed', src='enwiki;' + KYP + ';' + MAR22, lst=LY, x_en='son of Lysandros (formerly read Doxandros); the first coins of Marion', x_zh='吕山德罗斯（旧读多克山德罗斯）之子；马里昂首批钱币')
    R(MAR, None, 'Timocharis', '提摩卡里斯', -400, -380, cert='disputed', src=SY, lst=LY)
    R(MAR, None, 'Stasioikos II', '斯塔西奥伊科斯二世', -330, -312, ep='exact', cert='probable', src='enwiki;' + ELEC, lst=LY, x_en='the last king, arrested by Ptolemy I (312)', x_zh='末王，为托勒密一世所拘（前312年）')
    R(AMA, None, 'Lysandros', '吕山德罗斯', -380, -370, cert='disputed', src='enwiki;' + KYP + ';' + SILV, lst=LY)
    R(AMA, None, 'Epipalos', '埃皮帕洛斯', -370, -360, cert='disputed', src='enwiki;' + KYP + ';' + MAR22, lst=LY, alt_en='Apipalos', alt_zh='阿皮帕洛斯', x_en='name corrected to Apipalos (Markou 2022)', x_zh='名订正为阿皮帕洛斯（马尔库2022）')
    FL(AMA, 'Rhoikos', '罗伊科斯', -350, src='enwiki;' + SILV, lst=LY)
    FL(AMA, 'Androkles', '安德罗克勒斯', -332, cert='probable', src=SY, lst=LY, x_en='sailed with Alexander to the siege of Tyre (332; Arrian)', x_zh='随亚历山大参与推罗之围（前332年；阿里安）')

# --- Lycia (Keen; enwiki "Lycia", "Kherei", "Pericles, Dynast of Lycia"; D5)
if A5:
    SLY = 'enwiki;' + KEEN
    LL_ = ('enwiki "Lycia" and the dynasts\' articles', '英文维基“吕基亚”及诸王侯条目')
    R(LYC, None, 'Kuprlli', '库普尔利', -480, -440, 'title.dynast', cert='probable', src=SLY, lst=LL_, x_en='the first ruler certain in the coin legends; died c. 440 (Müseler)', x_zh='钱币铭文首位确知之统治者；约前440年卒（米泽勒）')
    R(LYC, None, 'Kheriga', '赫里加', -440, -410, 'title.dynast', cert='probable', src=SLY, lst=LL_, alt_en='Gergis', alt_zh='格尔吉斯', x_en='grandson of Kuprlli (Keen); the Inscribed Pillar of Xanthos', x_zh='库普尔利之孙（基恩）；克桑托斯铭文柱')
    R(LYC, None, 'Kherei', '赫雷', -410, -390, 'title.dynast', cert='disputed', src=SLY, lst=LL_, x_en='c. 410–390 or c. 433–410; perhaps Kheriga\'s brother', x_zh='约前410—前390年或约前433—前410年；或为赫里加之弟')
    R(LYC, None, 'Erbbina', '埃尔比纳', -390, -380, 'title.dynast', cert='disputed', src='enwiki;' + ANST, lst=LL_, alt_en='Arbinas', alt_zh='阿尔比纳斯', x_en='the 390s to c. 380 (Anatolian Studies); the Nereid Monument', x_zh='前390年代至约前380年（《安纳托利亚研究》）；涅瑞伊得斯纪念碑')
    R(LYC, None, 'Perikle', '佩里克勒', -380, -360, cert='probable', src=SLY, lst=LL_, alt_en='Pericles of Limyra', alt_zh='利米拉之伯里克利', x_en='"king of Lycia" on an altar at Limyra; took part in the Satraps\' Revolt', x_zh='利米拉祭坛铭称“吕基亚王”；参与总督叛乱')

# --- Paphlagonia (Polybius; Smith's DGRB; Livius)
LPH = ('enwiki "List of rulers of Paphlagonia"; Polybius', '英文维基“帕夫拉戈尼亚统治者列表”；波利比乌斯')
FL(PHL, 'Morzius', '莫尔齐乌斯', -189, y2=-179, cert='probable', src='enwiki;' + PLB + ';' + DGRB, lst=LPH, alt_en='Morzes', alt_zh='莫尔泽斯',
   x_en='fought the Romans in the Galatian war (189); named in the peace of 179 (Polybius 25.2); enwiki: Morzios I, c. 200–170', x_zh='于加拉太战争中与罗马交战（前189年）；列名前179年和约（波利比乌斯25.2）；英文维基：莫尔齐奥斯一世，约前200—前170年')
FL(PHL, 'Gaizatorix', '盖扎托里克斯', -182, y2=-179, role='rival_claimant', src='enwiki;' + PLB, lst=LPH, x_en='set up in north-western Paphlagonia as Pharnaces I\'s ally (182–179)', x_zh='作为法尔纳克一世之盟友据帕夫拉戈尼亚西北（前182—前179年）')
FL(PHL, 'Pylaemenes', '皮莱梅涅斯', -131, src='enwiki;' + DGRB + ';' + LMV, lst=LPH, x_en='sent troops to Rome against Aristonicus; the last of the house, said to have bequeathed his kingdom to Mithridates V (enwiki: Pylaemenes I and II, c. 150–130)', x_zh='派兵助罗马讨阿里斯东尼科斯；王室最后一人，传以王国遗赠米特里达梯五世（英文维基：皮莱梅涅斯一世与二世，约前150—前130年）')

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
ABS, MON = 'gov.mon.absolute', 'gov.mon'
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
HK = ('Hereditary kingship', '世袭王权')
GRK = ('Greek, the language of the coins and inscriptions', '希腊语，钱币与铭文之语言')
ARAM = ('Imperial Aramaic, the language of the royal inscriptions', '帝国阿拉姆语，王室铭文之语言')
MAZ = ('Iranian (Mazdean) cults of the Persian nobility; fire temples (Strabo)', '波斯贵族之伊朗（马兹达）崇拜；火神庙（斯特拉波）')
ORO = ('The Orontid house, of Iranian origin (most historians; an Armenian origin is also argued)', '奥龙特斯家，伊朗出身（多数史家；亦有亚美尼亚出身之说）')
# Achaemenid Empire
att_rng(ACH, 'government_type', ABS, '', -635, -330, 'true', 'Kings of Anshan, then "king of kings, king of the lands" ruling through satraps', '先为安善王，后为“万王之王，诸地之王”，经总督统治', src='enwiki;' + LAC)
att_rng(ACH, 'capital', 'place.susa', 'seat', -522, -330, 'true', 'Susa, the main administrative capital from Darius I; the court moved between the royal cities', '苏萨，大流士一世以来之主要行政都城；宫廷巡行于诸王城', src=W)
att_rng(ACH, 'capital', 'place.anshan', 'seat', -635, -550, 'false', 'Anshan (Tall-i Malyan), the kingdom\'s seat', '安善（马尔扬丘），王国之驻地', cert='disputed', src=W)
att_rng(ACH, 'capital', 'place.pasargadae', 'seat', -550, -522, 'false', 'Pasargadae, Cyrus II\'s capital', '帕萨尔加德，居鲁士二世之都', src=W)
att_rng(ACH, 'capital', 'place.persepolis', 'secondary', -518, -330, 'false', 'Persepolis, the ceremonial capital founded by Darius I', '波斯波利斯，大流士一世所建之礼仪都城', src=W)
att_rng(ACH, 'capital', 'place.babylon', 'secondary', -539, -330, 'false', 'Babylon, a royal residence', '巴比伦，王家驻地', src=W)
att_rng(ACH, 'capital', 'place.ecbatana', 'secondary', -550, -330, 'false', 'Ecbatana, the summer residence', '埃克巴坦那，夏都', src=W)
att_rng(ACH, 'religion', 'rel.zoroastrianism', 'official', -522, -330, 'true', 'Ahura Mazda in the royal inscriptions from Darius I; whether the kings were Zoroastrians is disputed', '大流士一世以来王室铭文奉阿胡拉·马兹达；诸王是否为祆教徒有争议', cert='disputed', src=W)
att_rng(ACH, 'religion', 'rel.ancient_iranian_polytheism', 'official', -635, -522, 'false', 'Iranian cults of the Teispid kings', '泰斯皮斯诸王之伊朗崇拜', cert='disputed', src=W)
att_rng(ACH, 'language', 'lang.old_persian', 'official', -522, -330, 'true', 'Old Persian, the language of the royal inscriptions from Darius I', '古波斯语，大流士一世以来王室铭文之语言', src=W)
att_rng(ACH, 'language', 'lang.elamite', 'official', -635, -330, 'false', 'Elamite, the language of the Persepolis administrative archives', '埃兰语，波斯波利斯行政档案之语言', src=W)
att_rng(ACH, 'language', 'lang.imperial_aramaic', 'official', -522, -330, 'false', 'Imperial Aramaic, the chancery language of the satrapies', '帝国阿拉姆语，各行省之公文语言', src=W)
att_rng(ACH, 'ethnic_group', 'eth.persian', 'ruling', -635, -330, 'true', 'The Persian house of the Teispids and Achaemenids', '泰斯皮斯与阿契美尼德之波斯王室', src=W)
# Seleucid Empire
std(SEL, '', ('Hellenistic kingship of the Seleucid house over satrapies and Greek cities', '塞琉古家对诸行省与希腊城市之希腊化王权'), 'rel.ancient_greek_polytheism', ('Apollo and Zeus; the ruler cult of the dynasty', '阿波罗与宙斯；王朝之统治者崇拜'),
    'lang.ancient_greek', ('Koine Greek, the language of the court and administration', '希腊共通语，宫廷与行政之语言'), 'eth.greek', eth_n=('The Macedonian Seleucid house and the Greco-Macedonian elite', '马其顿之塞琉古王室与希腊-马其顿精英'), src=W)
att_rng(SEL, 'capital', 'place.antioch', 'seat', -300, -64, 'true', 'Antioch on the Orontes, founded by Seleucus I (300), the main royal seat', '奥龙特斯河畔安条克，塞琉古一世所建（前300年），主要王都', src=W)
att_rng(SEL, 'capital', 'place.seleucia_tigris', 'seat', -312, -300, 'false', 'Seleucia on the Tigris (founded c. 305) and Babylon, the first seats', '底格里斯河畔塞琉西亚（约前305年建）与巴比伦，最初之驻地', cert='disputed', src=W)
att_rng(SEL, 'capital', 'place.seleucia_tigris', 'secondary', -300, -141, 'false', 'Seleucia on the Tigris, the eastern capital until the Parthian conquest', '底格里斯河畔塞琉西亚，帕提亚征服前之东都', src=W)
# Cappadocia (and the Ariobarzanid kingdom, D1 b)
for pid_ in [CAP] + ([CAB] if CAB else []):
    std(pid_, 'place.mazaca', HK, 'rel.zoroastrianism', MAZ, 'lang.ancient_greek', GRK, 'eth.persian', eth_n=('Iranian nobles claiming descent from Darius I\'s companions', '自称大流士一世同伴后裔之伊朗贵族'),
        rel_cert='disputed', src='enwiki;' + DER, cap_n=('Mazaca (later Caesarea)', '马扎卡（后之凯撒里亚）'))
att_rng(CAP, 'language', 'lang.imperial_aramaic', 'official', -331, -322, 'false', 'Aramaic on the coins of Ariarathes I', '阿里阿拉特一世钱币用阿拉姆文', src=W)
# Atropatene
std(ATR, 'place.ganzak', HK, 'rel.zoroastrianism', ('A Zoroastrian centre from the Achaemenids to the Sasanians', '自阿契美尼德至萨珊之祆教中心'), 'lang.median', ('Median (the common speech; no inscriptions of the kings survive)', '米底语（通用语；诸王铭文无存）'),
    'eth.persian', eth_n=('The Persian house of Atropates', '阿特罗帕特斯之波斯王室'), lang_cert='disputed', src='enwiki;' + IRAZ)
att_rng(ATR, 'ethnic_group', 'eth.parthian', 'ruling', 6, 51, 'false', 'Artabanus and Vonones II, of Arsacid descent on their mother\'s side (their father an Atropatid or a Dahae prince)', '阿尔塔巴努斯与沃诺奈斯二世，母系出于阿萨息斯家（其父或为阿特罗帕特斯家或大益王子）', cert='disputed', src=W)
# Orontid Armenia
std(ORA, 'place.armavir_ancient', HK, 'rel.zoroastrianism', ('Iranian cults of the Orontids (no direct evidence before Antiochus I of Commagene)', '奥龙特斯家之伊朗崇拜（科马基尼安条克一世以前无直接证据）'), 'lang.imperial_aramaic', ARAM, 'eth.iranian_peoples',
    eth_n=ORO, eth_cert='disputed', rel_cert='disputed', cap_cert='disputed', src='enwiki;' + IROR, cap_n=('Armavir, the Orontid capital (Greek inscriptions)', '阿尔马维尔，奥龙特斯王朝之都（希腊文铭文）'))
att_rng(ORA, 'language', 'lang.ancient_greek', 'official', -212, -200, 'false', 'Greek at the court of Orontes IV (the Armavir inscriptions)', '奥龙特斯四世宫廷用希腊语（阿尔马维尔铭文）', src=W)
# Artaxiad Armenia
std(ARM, 'place.artaxata', HK, 'rel.zoroastrianism', ('Armenian Mazdean cults (Aramazd, Anahit, Vahagn)', '亚美尼亚之马兹达崇拜（阿拉马兹德、阿纳希特、瓦哈根）'), 'lang.imperial_aramaic', ('Imperial Aramaic, the language of Artaxias I\'s boundary stones', '帝国阿拉姆语，阿尔塔什斯一世界石之语言'),
    'eth.armenian', src='enwiki;' + IRAX, cap_n=('Artaxata, founded by Artaxias I', '阿尔塔沙特，阿尔塔什斯一世所建'))
att_rng(ARM, 'capital', 'place.tigranocerta', 'secondary', -80, -69, 'false', 'Tigranocerta, Tigranes II\'s new capital until Lucullus took it (69)', '提格兰诺塞塔，提格兰二世之新都，至卢库卢斯攻取（前69年）', cert='disputed', src=W)
att_rng(ARM, 'language', 'lang.ancient_greek', 'official', -189, 1, 'false', 'Greek on the royal coins', '王室钱币用希腊语', src=W)
# Sophene
for pid_ in [x for x in (OSO, SOP) if x]:
    std(pid_, 'place.arsamosata', HK, 'rel.zoroastrianism', ('Iranian cults; Anahita (Strabo)', '伊朗崇拜；阿娜希塔（斯特拉波）'), 'lang.imperial_aramaic', ARAM, 'eth.iranian_peoples', eth_n=ORO, eth_cert='disputed', rel_cert='disputed',
        src='enwiki;' + IROR, cap_n=('Arsamosata, founded by Arsames', '阿尔萨莫萨塔，阿尔萨梅斯所建'))
att_rng(SOP, 'capital', 'place.carcathiocerta', 'secondary', -150, -95, 'false', 'Carcathiocerta, the second royal city (Arkathias)', '卡尔卡提奥塞塔，第二王城（阿尔卡提阿斯）', cert='disputed', src=W)
# Commagene
std(COM, 'place.samosata', HK, 'rel.ancient_greek_polytheism', ('The Greco-Iranian royal cult of Antiochus I (Zeus-Oromasdes, Apollo-Mithras) at Nemrut Dağ', '安条克一世于内姆鲁特山之希腊-伊朗王家崇拜（宙斯-奥罗马斯德斯、阿波罗-密特拉）'),
    'lang.ancient_greek', GRK, 'eth.iranian_peoples', eth_n=ORO, eth_cert='disputed', rel_cert='disputed', src='enwiki;' + ECC)
# Paphlagonia
std(PHL, 'place.gangra', HK, 'rel.anatolian_polytheism', ('Anatolian cults', '安纳托利亚崇拜'), '', ('', ''), 'eth.paphlagonian', cap_cert='disputed', rel_cert='disputed', src='enwiki;' + PLB,
    cap_n=('Gangra, "the royal seat of Morzeus" (Strabo 12.3.41)', '冈格拉，“莫尔泽乌斯之王都”（斯特拉波12.3.41）'))
# Cyprus
CYG = ('The kings\' Greek in the Cypriot syllabary (the Greek alphabet beside it from Evagoras I)', '诸王之希腊语，以塞浦路斯音节文字书写（埃瓦戈拉斯一世起兼用希腊字母）')
PHN = ('Phoenician, the language of the royal inscriptions and coins', '腓尼基语，王室铭文与钱币之语言')
std(SAL, 'place.salamis_cyprus', HK, 'rel.ancient_greek_polytheism', ('Zeus of Salamis and Aphrodite', '萨拉米斯之宙斯与阿佛洛狄忒'), 'lang.ancient_greek', CYG, 'eth.greek', eth_n=('The Teucrid house', '透克洛斯家'), src='enwiki;' + KYP)
std(PAP, 'place.palaepaphos', ('Kings who were also high priests of Aphrodite Paphia', '兼任帕福斯阿佛洛狄忒大祭司之王'), 'rel.ancient_greek_polytheism', ('Aphrodite Paphia, the great sanctuary', '帕福斯阿佛洛狄忒，大圣所'), 'lang.ancient_greek', ('Greek in the Paphian syllabary', '以帕福斯音节文字书写之希腊语'), 'eth.greek', src='enwiki;' + KYP)
std(KIT, 'place.kition', HK, 'rel.canaanite_polytheism', ('Astarte and Melqart', '阿施塔特与美刻尔'), 'lang.phoenician', PHN, 'eth.phoenician', src='enwiki;' + KYP)
if A7:
    std(LAP, 'place.lapethos', HK, 'rel.canaanite_polytheism', ('Phoenician cults (Melqart)', '腓尼基崇拜（美刻尔）'), 'lang.phoenician', PHN, 'eth.phoenician', eth_cert='disputed', rel_cert='disputed', src='enwiki;' + KYP)
    std(MAR, 'place.marion', HK, 'rel.ancient_greek_polytheism', ('Greek cults', '希腊崇拜'), 'lang.ancient_greek', CYG, 'eth.greek', src='enwiki;' + KYP)
    std(AMA, 'place.amathus', HK, 'rel.ancient_greek_polytheism', ('Aphrodite (Kypria) and Adonis; Eteocypriot cults', '阿佛洛狄忒（库普里亚）与阿多尼斯；伊特拉塞浦路斯崇拜'), 'lang.eteocypriot', ('Eteocypriot in the Cypriot syllabary', '以塞浦路斯音节文字书写之伊特拉塞浦路斯语'), '',
        rel_cert='disputed', src='enwiki;' + KYP)
# Lycia
if A5:
    std(LYC, '', ('Dynasts coining in their own names under the Persian kings', '在波斯诸王下以己名铸币之王侯'), 'rel.anatolian_polytheism', ('Lycian cults (Trqqas, the Eni Mahanahi)', '吕基亚崇拜（特尔卡斯、众神之母）'), 'lang.lycian', ('Lycian, the language of the coins and inscriptions', '吕基亚语，钱币与铭文之语言'),
        'eth.lycian', src='enwiki;' + KEEN)
    att_rng(LYC, 'capital', 'place.xanthos', 'seat', -480, -380, 'true', 'Xanthos, seat of the dynasty', '克桑托斯，王朝驻地', src=W)
    att_rng(LYC, 'capital', 'place.limyra', 'seat', -380, -360, 'false', 'Limyra, Perikle\'s seat', '利米拉，佩里克勒之驻地', src=W)
if A6:
    std(LLG, '', ('A federal league of cities with an assembly, votes by size and an annually elected Lyciarch', '诸城之联邦同盟，设议会，依城之大小定票数，每年选举吕基亚执政'), 'rel.ancient_greek_polytheism', ('Leto and Apollo at the Letoon, the federal sanctuary', '莱顿之勒托与阿波罗，联邦圣所'),
        'lang.ancient_greek', GRK, 'eth.lycian', gov='gov.rep', src='enwiki;' + HN)

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase (None keeps the row in place)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; no census survives).', '人口：估计（数量级；无户口存世）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable', era='BCE'):
    if era == '':                                     # a polygon running from BCE into CE, e.g. '63 BCE – 59 CE'
        b, c = [x.strip() for x in yrs.split('–')]
        en_y, zh_y = yrs, '前' + b.replace(' BCE', '') + '—' + c.replace(' CE', '')
    else:
        en_y = f'{yrs} {era}'
        zh_y = ('前' + yrs.replace('–', '—前')) if era == 'BCE' else yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {en_y}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{zh_y}年多边形，{a:g}千平方公里。' + azh)
CY = ('the kingdom\'s part of Cyprus (the island is 9.25 thousand km²; Area D whatever the reading).', '该王国所占塞浦路斯之部分（全岛9.25千平方公里；无论何种解读均为面积等级D）。')
MEAS = {
    ACH: [None, G(3706.4, -535, 20, 'Achaemenid Empire', '540–531', 'Before the conquest of Egypt.', '征服埃及以前。'),
          G(5623.0, -470, 25, 'Achaemenid Empire', '480–451', 'The empire from Thrace and Egypt to the Indus.', '自色雷斯与埃及至印度河之帝国。'),
          G(4326.0, -345, 22, 'Achaemenid Empire', '350–338', 'Before Egypt was won back (343).', '收复埃及（前343年）以前。')],
    SEL: [G(2975.9, -295, 25, 'Seleucid Empire', '301–292', 'After Ipsus; within 1% of the Area A threshold.', '伊普苏斯之战后；距面积A级门槛1%以内。'),
          G(2691.9, -270, 22, 'Seleucid Empire', '277–265'), G(2367.2, -195, 20, 'Seleucid Empire', '197–189', 'Antiochus III\'s realm before Magnesia.', '马格尼西亚之战前安条克三世之疆域。'),
          G(1924.8, -180, 15, 'Seleucid Empire', '188–171'), G(222.7, -120, 4, 'Seleucid Empire', '126–111', 'The Syrian remnant.', '叙利亚残部。')],
    ATR: [G(147.2, -250, 0.5, 'Atropatene', '301–248'), G(146.8, -200, 0.6, 'Atropatene', '206–198'),
          E(140, -100, 0.7, 'the Atropatene of the Cliopatria polygons (147 thousand km² to 165 BCE).', '依Cliopatria多边形之阿特罗帕特尼（至前165年为14.7万平方公里）。'),
          E(140, -10, 0.75, 'as before.', '同前。'), E(140, 30, 0.8, 'as before.', '同前。')],
    ORA: [G(241.9, -290, 1.0, 'Kingdom of Armenia', '301–282', 'Cliopatria\'s Armenia (a composite of the Orontid, Artaxiad and Arsacid kingdoms) includes Sophene.', 'Cliopatria之亚美尼亚（奥龙特斯、阿尔塔什斯与阿萨息斯诸王国之合成）含索菲尼。', cert='disputed')],
    ARM: [G(224.6, -150, 1.2, 'Kingdom of Armenia', '188–127'), G(519.6, -70, 5, 'Kingdom of Armenia', '77–67', 'Tigranes\' empire with Syria and Cilicia (Cliopatria; perhaps too small for 83–69).', '提格兰包括叙利亚与奇里乞亚之帝国（Cliopatria；于前83—前69年或嫌过小）。', cert='disputed'),
          G(217.7, -50, 1.5, 'Kingdom of Armenia', '63 BCE – 59 CE', era=''), G(217.7, -25, 1.4, 'Kingdom of Armenia', '63 BCE – 59 CE', era=''), G(217.7, -10, 1.6, 'Kingdom of Armenia', '63 BCE – 59 CE', era='')],
    COM: [E(10, -130, 0.065, 'the Commagene of the later polygons.', '依后期多边形之科马基尼。'), E(10, -90, 0.09, 'as before.', '同前。'),
          G(9.6, -50, 0.1, 'Kingdom of Commagene', '63 BCE – 22 CE', era=''), G(9.6, -10, 0.11, 'Kingdom of Commagene', '63 BCE – 22 CE', era='')] + ([] if A3 else [
          E(15, 55, 0.12, 'Commagene with part of Rough Cilicia.', '科马基尼与崎岖奇里乞亚一部。')]),
    SOP: ([G(17.0, -150, 0.2, 'Kingdom of Sophene', '188–111', 'Zariadres\' conquests (Acilisene and others) are not shown.', '扎里亚德雷斯所征阿基利塞内等地未示。')] if A2 else
          [G(17.1, -250, 0.15, 'Kingdom of Sophene', '256–240'), G(17.0, -150, 0.2, 'Kingdom of Sophene', '188–111', 'Zariadres\' conquests (Acilisene and others) are not shown.', '扎里亚德雷斯所征阿基利塞内等地未示。')]),
    PHL: [G(22.9, -170, 0.3, 'Paphlagonia', '279–145', 'The polygon covers the whole country, coast included.', '多边形覆盖全境，含海岸。', cert='disputed')],
    SAL: [E(2.4, -600, 0.045, CY[0], CY[1]), E(3, -480, 0.06, CY[0], CY[1]), E(5.8, -385, 0.12, 'most of Cyprus under Evagoras I. ' + CY[0], '埃瓦戈拉斯一世治下之塞浦路斯大部。' + CY[1]), E(3, -350, 0.07, CY[0], CY[1])],
    PAP: [E(1.4, -600, 0.03, CY[0], CY[1]), E(1.4, -450, 0.035, CY[0], CY[1]), E(1.4, -320, 0.04, CY[0], CY[1])],
    KIT: [E(2.1, -430, 0.045, 'Kition with Idalion. ' + CY[0], '基提翁与伊达利翁。' + CY[1]), E(3.4, -350, 0.06, 'Kition with Idalion and Tamassos. ' + CY[0], '基提翁与伊达利翁、塔马索斯。' + CY[1])]}
if A1:
    MEAS[CAP] = [E(82, -325, 0.95, 'the satrapy of Cappadocia held by Ariarathes I.', '阿里阿拉特一世所据之卡帕多西亚行省。'), E(60, -280, 0.55, 'Upper Cappadocia round Mazaca.', '马扎卡周围之上卡帕多西亚。'),
                 G(67.9, -230, 0.7, 'Kingdom of Cappadocia', '239–219'), G(81.3, -150, 0.9, 'Kingdom of Cappadocia', '188–127'), G(88.8, -98, 0.85, 'Kingdom of Cappadocia', '110–92'),
                 G(88.6, -90, 0.8, 'Kingdom of Cappadocia', '91–88'), G(86.7, -50, 0.75, 'Kingdom of Cappadocia', '63–26', 'Pompey\'s enlargement (63).', '庞培扩疆（前63年）。')]
else:
    MEAS[CAP] = [E(82, -325, 0.95, 'the satrapy of Cappadocia held by Ariarathes I.', '阿里阿拉特一世所据之卡帕多西亚行省。'), E(60, -280, 0.55, 'Upper Cappadocia round Mazaca.', '马扎卡周围之上卡帕多西亚。'),
                 G(67.9, -230, 0.7, 'Kingdom of Cappadocia', '239–219'), G(81.3, -150, 0.9, 'Kingdom of Cappadocia', '188–127'), G(88.8, -98, 0.85, 'Kingdom of Cappadocia', '110–92')]
    MEAS[CAB] = [G(88.6, -90, 0.8, 'Kingdom of Cappadocia', '91–88'), G(86.7, -50, 0.75, 'Kingdom of Cappadocia', '63–26', 'Pompey\'s enlargement (63).', '庞培扩疆（前63年）。')]
if A2:
    MEAS[OSO] = [G(17.1, -250, 0.15, 'Kingdom of Sophene', '256–240')]
if A7:
    MEAS[LAP] = [E(0.8, -400, 0.02, CY[0], CY[1])]
    MEAS[MAR] = [E(1.0, -400, 0.025, CY[0], CY[1])]
    MEAS[AMA] = [E(1.2, -400, 0.03, CY[0], CY[1])]
if A5:
    MEAS[LYC] = [E(12, -430, 0.15, 'the Xanthos valley and western Lycia.', '克桑托斯河谷与吕基亚西部。'), E(18, -370, 0.2, 'all Lycia under Perikle.', '佩里克勒治下之全吕基亚。')]
if A6:
    MEAS[LLG] = [E(19, -100, 0.25, 'Lycia (the Teke peninsula).', '吕基亚（特凯半岛）。'), E(19, 1, 0.28, 'as before.', '同前。')]
NEW = [x for x in (SAL, PAP, LAP, LYC, KIT, MAR, AMA, OSO, PHL, LLG, CAB) if x]
GRADED = LEG + NEW
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        if v is None:
            continue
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
CYPK = [(SAL, 'party', ''), (PAP, 'party', ''), (KIT, 'party', ''), (LAP, 'party', ''), (MAR, 'party', ''), (AMA, 'party', '')]
ev('Cambyses II\'s conquest of Egypt', '冈比西斯二世征服埃及', 'evt.invasion', -525, -525, [(ACH, 'party', ''), (EG26, 'affected', 'end')],
   'Cambyses II defeated Psamtik III at Pelusium and took Memphis; Egypt became a satrapy.', '冈比西斯二世于培琉喜阿姆败普萨美提克三世，取孟斐斯；埃及成为行省。', src=W)
ev('Submission of the Cypriot kings to Persia', '塞浦路斯诸王降于波斯', 'evt.treaty', -526, -526, [(ACH, 'party', ''), (SAL, 'affected', 'phase'), (PAP, 'affected', 'phase')],
   'The kings of Cyprus went over to Cambyses II before his invasion of Egypt and gave him ships (Herodotus 3.19); Xenophon has them submit already to Cyrus II.',
   '塞浦路斯诸王于冈比西斯二世入侵埃及前归附并献舰船（希罗多德3.19）；色诺芬则谓其早已降于居鲁士二世。', src='enwiki;' + IRCY, **C)
ev('Revolts of 522–521', '前522—前521年诸叛', 'evt.civil_war', -522, -521, [(ACH, 'party', '')],
   'Darius I killed Bardiya and put down risings in Persia, Media, Babylonia, Elam and elsewhere, recorded in the Behistun inscription.', '大流士一世杀巴尔迪亚，平定波斯、米底、巴比伦尼亚、埃兰等地之叛，载于贝希斯敦铭文。', src=W)
ev('Ionian Revolt', '伊奥尼亚起事', 'evt.revolt', -499, -493, [(ACH, 'party', ''), (SAL, 'party', ''), (PAP, 'party', '')],
   'The Greek cities of Asia Minor and most of the Cypriot kingdoms rose against Persia; Onesilus of Salamis besieged Amathus and fell at Salamis (497); Palaepaphos was besieged.',
   '小亚细亚希腊诸城与塞浦路斯多数王国起兵抗波斯；萨拉米斯之奥涅西洛斯围阿马苏斯，战死于萨拉米斯（前497年）；旧帕福斯被围。', src=W)
ev('Xerxes\' invasion of Greece', '薛西斯入侵希腊', 'evt.invasion', -480, -479, [(ACH, 'party', ''), (ATH, 'party', ''), (SAL, 'party', ''), (LYC, 'party', '')],
   'Xerxes I led his army and fleet, with Cypriot and Lycian ships, into Greece; defeated at Salamis (480), Plataea and Mycale (479).', '薛西斯一世率陆军与舰队（含塞浦路斯与吕基亚舰船）入希腊；败于萨拉米斯（前480年）、普拉提亚与米卡勒（前479年）。', src=W)
ev('Revolt of Amyrtaeus', '阿米尔泰俄斯起事', 'evt.revolt', -404, -404, [(ACH, 'affected', 'phase'), (EG28, 'party', '')],
   'Amyrtaeus of Sais drove the Persians from Egypt at the death of Darius II; Egypt stayed independent until 343.', '赛斯之阿米尔泰俄斯于大流士二世死时逐波斯人出埃及；埃及独立至前343年。', src=W, **C)
ev('Battle of Cunaxa', '库纳克萨之战', 'evt.battle', -401, -401, [(ACH, 'party', '')],
   'Artaxerxes II defeated his brother Cyrus the Younger and his Greek mercenaries near Babylon.', '阿尔塔薛西斯二世于巴比伦附近败其弟小居鲁士及其希腊雇佣军。', src=W)
ev('Cypriot War of Evagoras I', '埃瓦戈拉斯一世之塞浦路斯战争', 'evt.war', -390, -381, [(SAL, 'party', ''), (ACH, 'party', ''), (KIT, 'party', ''), (AMA, 'party', '')],
   'Evagoras I, master of most of Cyprus, fought Artaxerxes II with Athenian and Egyptian help; Kition and Amathus called in the Persians; after Citium (381) he kept Salamis as the King\'s vassal.',
   '埃瓦戈拉斯一世据塞浦路斯大部，在雅典与埃及支持下抗阿尔塔薛西斯二世；基提翁与阿马苏斯引波斯为援；基提翁海战（前381年）后其以大王附庸之身份保有萨拉米斯。', src='enwiki;' + KYP, **C)
ev('Satraps\' Revolt', '总督叛乱', 'evt.revolt', -366, -360, [(ACH, 'party', ''), (LYC, 'party', '')],
   'Satraps of Asia Minor (Datames of Cappadocia, Ariobarzanes of Phrygia, Orontes, Mausolus) rose against Artaxerxes II; Perikle of Lycia joined them.', '小亚细亚诸总督（卡帕多西亚之达塔米斯、弗里吉亚之阿里奥巴扎内斯、奥龙特斯、摩索拉斯）起兵抗阿尔塔薛西斯二世；吕基亚之佩里克勒从之。', src=W, **C)
ev('Artaxerxes III\'s reconquest of Egypt', '阿尔塔薛西斯三世收复埃及', 'evt.invasion', -343, -343, [(ACH, 'party', ''), (EG30, 'affected', 'end')],
   'Artaxerxes III defeated Nectanebo II and made Egypt a satrapy again.', '阿尔塔薛西斯三世败内克塔内布二世，再设埃及为行省。', src=W)
ev('Battle of Gaugamela', '高加米拉之战', 'evt.battle', -331, -331, [(MAC, 'party', ''), (ACH, 'affected', ''), (CAP, 'party', 'start')],
   'Alexander defeated Darius III; Ariarathes I held Cappadocia afterwards, and Atropates, who had led the Medes at Gaugamela, went over to Alexander.', '亚历山大败大流士三世；其后阿里阿拉特一世据卡帕多西亚，曾于高加米拉统率米底军之阿特罗帕特斯归附亚历山大。', src=W)
ev('Battle of Ipsus', '伊普苏斯之战', 'evt.battle', -301, -301, [(SEL, 'party', '')],
   'Seleucus I and Lysimachus defeated and killed Antigonus I; Seleucus won Syria.', '塞琉古一世与吕西马库斯败杀安提柯一世；塞琉古得叙利亚。', src=W)
ev('Battle of Corupedium', '库鲁佩狄安之战', 'evt.battle', -281, -281, [(SEL, 'party', 'phase')],
   'Seleucus I defeated and killed Lysimachus and won Asia Minor; he was murdered by Ptolemy Ceraunus the same year.', '塞琉古一世败杀吕西马库斯，得小亚细亚；同年为托勒密·克劳努斯所杀。', src=W)
ev('Ariarathes III takes the royal title', '阿里阿拉特三世称王', 'evt.reform', -255, -255, [(CAP, 'party', 'phase')],
   'Ariarathes III, co-ruler with his father Ariaramnes, took the title of king and married a daughter of Antiochus II.', '与其父阿里阿拉姆涅斯共治之阿里阿拉特三世称王，并娶安条克二世之女。', src='enwiki;' + DER, **C)
ev('Antiochus III\'s campaign against Artabazanes', '安条克三世讨阿尔塔巴扎内斯', 'evt.invasion', -220, -220, [(SEL, 'party', ''), (ATR, 'affected', 'phase')],
   'After crushing Molon, Antiochus III marched into Atropatene; Artabazanes submitted and kept his kingdom as a tributary (Polybius 5.55).', '平莫隆后，安条克三世进入阿特罗帕特尼；阿尔塔巴扎内斯降服，以纳贡王保其国（波利比乌斯5.55）。', src='enwiki;' + IRAZ)
ev('Antiochus III\'s siege of Arsamosata', '安条克三世围阿尔萨莫萨塔', 'evt.siege', -212, -212, [(SEL, 'party', ''), (OSO if A2 else SOP, 'affected', '')],
   'Antiochus III besieged Xerxes in Arsamosata over unpaid tribute; Xerxes submitted and married Antiochus\' sister Antiochis (Polybius 8.23).', '安条克三世因欠贡围薛西斯于阿尔萨莫萨塔；薛西斯降服，娶安条克之妹安条基斯（波利比乌斯8.23）。', src='enwiki;' + IROR, **C)
ev('Battle of Magnesia', '马格尼西亚之战', 'evt.battle', -190, -190, [(SEL, 'party', ''), (ROMR, 'party', ''), (PER, 'party', ''), (CAP, 'party', '')],
   'Rome and Pergamon defeated Antiochus III; Ariarathes IV of Cappadocia fought on the Seleucid side.', '罗马与帕加马败安条克三世；卡帕多西亚之阿里阿拉特四世为塞琉古一方作战。', src=W)
ev('Peace of Apamea', '阿帕米亚和约', 'evt.treaty', -188, -188, [(SEL, 'party', 'phase'), (ROMR, 'party', ''), (ARM, 'affected', ''), (SOP, 'affected', '')],
   'Antiochus III gave up Asia Minor west of the Taurus and paid a great indemnity; Artaxias and Zariadres reigned as kings with Rome\'s consent.', '安条克三世放弃托罗斯山以西之小亚细亚并付巨额赔款；阿尔塔什斯与扎里亚德雷斯经罗马同意称王。', src='enwiki;' + BRZ)
ev('Morzius in Manlius Vulso\'s Galatian war', '曼利乌斯·武尔索之加拉太战争中之莫尔齐乌斯', 'evt.war', -189, -189, [(PHL, 'party', 'start'), (ROMR, 'party', '')],
   'Morzius of Paphlagonia fought beside the Galatians against the Roman consul Cn. Manlius Vulso (Livy 38.26).', '帕夫拉戈尼亚之莫尔齐乌斯与加拉太人共抗罗马执政官曼利乌斯·武尔索（李维38.26）。', src='enwiki;' + DGRB)
ev('Rome frees Lycia from Rhodes', '罗马使吕基亚脱离罗得岛', 'evt.independence', -168, -168, [(ROMR, 'party', ''), (LLG, 'party', 'start')],
   'The Senate declared the Lycians free of the Rhodian rule imposed at Apamea (Polybius 30.5; Livy 44.15).', '元老院宣布吕基亚人脱离阿帕米亚所定之罗得岛统治（波利比乌斯30.5；李维44.15）。', src='enwiki;' + HN)
ev('Parthian conquest of Babylonia', '帕提亚征服巴比伦尼亚', 'evt.invasion', -141, -141, [(PAR, 'party', ''), (SEL, 'affected', 'phase')],
   'Mithridates I of Parthia took Seleucia on the Tigris and Babylonia.', '帕提亚之米特里达梯一世取底格里斯河畔塞琉西亚与巴比伦尼亚。', src=W)
ev('Parthian conquest of Media', '帕提亚征服米底', 'evt.invasion', -148, -148, [(PAR, 'party', ''), (SEL, 'affected', ''), (ATR, 'affected', 'phase')],
   'Mithridates I of Parthia took Media from the Seleucids; Atropatene came under Parthian suzerainty.', '帕提亚之米特里达梯一世自塞琉古手中取米底；阿特罗帕特尼归帕提亚宗主。', src=W, **C)
ev('Antiochus VII\'s eastern campaign', '安条克七世东征', 'evt.war', -130, -129, [(SEL, 'party', ''), (PAR, 'party', '')],
   'Antiochus VII won back Babylonia and Media but fell in battle against Phraates II (129).', '安条克七世收复巴比伦尼亚与米底，然败死于弗拉特斯二世（前129年）。', src=W)
ev('Murder of Ariarathes VII', '阿里阿拉特七世被杀', 'evt.assassination', -101, -101, [(CAP, 'affected', 'phase'), (PON, 'party', '')],
   'Mithridates VI killed his nephew Ariarathes VII and set up his own son as Ariarathes IX.', '米特里达梯六世杀其甥阿里阿拉特七世，立其子为阿里阿拉特九世。', src='enwiki;' + DER, **C)
ev('Election of Ariobarzanes I', '阿里奥巴扎内斯一世当选', 'evt.election', -95, -95, [(CAP if A1 else CAB, 'party', 'phase' if A1 else 'start'), (ROMR, 'party', '')],
   'When the Senate let the Cappadocians choose a king, they elected the noble Ariobarzanes; Sulla installed him.', '元老院许卡帕多西亚人自择国王，众选贵族阿里奥巴扎内斯；苏拉扶立之。', src='enwiki;' + DER)
ev('Tigranes II\'s conquest of Sophene', '提格兰二世征服索菲尼', 'evt.annexation', -95, -95, [(ARM, 'party', ''), (SOP, 'affected', 'end')],
   'Tigranes II deposed Arsakes, king of Sophene, and annexed his kingdom.', '提格兰二世废索菲尼王阿尔萨克斯并其国。', src='enwiki;' + BRZ, **C)
ev('Tigranes II takes Antioch', '提格兰二世取安条克', 'evt.invasion', -83, -83, [(ARM, 'party', ''), (SEL, 'affected', '')],
   'Invited by the Antiochenes after Philip I, Tigranes II took Syria (83, or 74 on the coin evidence) and held it until 69.', '腓力一世之后应安条克人之邀，提格兰二世取叙利亚（前83年，据钱币或为前74年），据之至前69年。', src='enwiki;' + LA13, certainty='disputed', **C)
ev('Battle of Tigranocerta', '提格兰诺塞塔之战', 'evt.battle', -69, -69, [(ARM, 'party', ''), (ROMR, 'party', ''), (SEL, 'affected', '')],
   'Lucullus defeated Tigranes II and took his new capital; he confirmed Antiochus XIII in Syria.', '卢库卢斯败提格兰二世，取其新都；确认安条克十三世治叙利亚。', src='enwiki;' + LA13)
ev('Pompey\'s settlement of Armenia', '庞培之亚美尼亚安排', 'evt.treaty', -66, -66, [(ARM, 'affected', 'phase'), (ROMR, 'party', '')],
   'Tigranes II surrendered to Pompey and kept Armenia as a friend and ally of Rome, giving up Syria and his other conquests.', '提格兰二世降于庞培，以罗马之友与盟邦保有亚美尼亚，放弃叙利亚等所征之地。', src=W)
ev('Pompey\'s annexation of Syria', '庞培吞并叙利亚', 'evt.annexation', -64, -64, [(ROMR, 'party', ''), (SEL, 'affected', 'end')],
   'Pompey deposed Antiochus XIII and made Syria a Roman province.', '庞培废安条克十三世，设叙利亚为罗马行省。', src='enwiki;' + LA13)
ev('Treaty of Rome with the Lycian League', '罗马与吕基亚同盟之约', 'evt.treaty', -46, -46, [(ROMR, 'party', ''), (LLG, 'party', '')],
   'Caesar concluded a treaty of alliance with the Lycian League; its text survives on a bronze tablet.', '凯撒与吕基亚同盟订立盟约；约文存于青铜板。', src='enwiki;' + PLEI)
ev('Brutus\' sack of Xanthos', '布鲁图斯攻破克桑托斯', 'evt.siege', -42, -42, [(LLG, 'affected', 'phase'), (ROMR, 'party', '')],
   'Brutus besieged and took Xanthos, whose citizens killed themselves rather than surrender.', '布鲁图斯围攻克桑托斯，城民宁自尽不降。', src=W)
ev('Antony\'s siege of Phraaspa', '安东尼围弗拉斯帕', 'evt.siege', -36, -36, [(ATR, 'affected', 'phase'), (ARM, 'party', '')],
   'Antony besieged Phraaspa, a royal city of Atropatene; Artavasdes II of Armenia deserted him and the Parthians destroyed his siege train; he retreated with heavy losses.', '安东尼围阿特罗帕特尼王城弗拉斯帕；亚美尼亚之阿尔塔瓦斯德二世弃之而去，帕提亚毁其攻城器械；其损兵折将而退。', src=W)
ev('Antony captures Artavasdes II', '安东尼俘阿尔塔瓦斯德二世', 'evt.invasion', -34, -34, [(ARM, 'affected', 'end' if A4 else 'phase')],
   'Antony seized Artavasdes II and his family and garrisoned Armenia; the king was executed in Alexandria (31).', '安东尼擒阿尔塔瓦斯德二世及其家属并驻军亚美尼亚；国王于亚历山大里亚被处死（前31年）。', src=W)
ev('Battle of Actium', '亚克兴之战', 'evt.battle', -31, -31, [(COM, 'party', ''), (ROMR, 'party', '')],
   'Octavian defeated Antony and Cleopatra; Mithridates II of Commagene led his troops for Antony.', '屋大维败安东尼与克娄巴特拉；科马基尼之米特里达梯二世率军助安东尼。', src=W)
for pid_, mk in ((SAL, ''), (PAP, 'phase'), (AMA, ''), (KIT, '')):
    if pid_:
        d.link_event('E02830', pid_, 'party', mk, note_en='The Cypriot kings sent about 120 ships to the siege (Arrian 2.20)', note_zh='塞浦路斯诸王遣舰约一百二十艘助围（阿里安2.20）', source=W)
ev('Ptolemy I\'s suppression of the Cypriot kings', '托勒密一世压制塞浦路斯诸王', 'evt.war', -312, -312, [(KIT, 'affected', 'end'), (LAP, 'affected', 'end'), (MAR, 'affected', 'end'), (AMA, 'affected', 'end'), (SAL, 'party', '')],
   'Ptolemy I put Pumayyaton of Kition to death, arrested Praxippos of Lapethos and Stasioikos of Marion and razed Marion, giving the island to Nicocreon of Salamis as his strategos.',
   '托勒密一世处死基提翁之普迈亚通，拘拉佩索斯之普拉克西波斯与马里昂之斯塔西奥伊科斯并夷马里昂，以萨拉米斯之尼科克瑞翁为塞浦路斯将军。', src='enwiki;' + ELEC)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
CYI4 = ('Tested (S184 C085; R3): ', '经检验（S184 C085；R3）：')
REC = [dict(name_en='Soloi (Cyprus)', name_zh='索利（塞浦路斯）', start=-673, end=-310, outcome='i4', related_polity_id='', source='enwiki;' + KYP,
            reason_en=CYI4[0] + 'Eresu, "king of Silli" (673), Aristocyprus (498, Herodotus), Pasicrates (332, Arrian) and Eunostos (coins before 306) are known, but contemporary records name no two successive kings (S192)',
            reason_zh=CYI4[1] + '已知埃雷苏（“西利王”，前673年）、阿里斯托塞浦路斯（前498年，希罗多德）、帕西克拉特斯（前332年，阿里安）与欧诺斯托斯（前306年前之钱币），然同时代记载无两位相继之王（S192）'),
       dict(name_en='Kourion', name_zh='库里翁', start=-673, end=-310, outcome='i4', related_polity_id='', source='enwiki;' + KYP,
            reason_en=CYI4[0] + 'Damasos (673) is the only king in a contemporary record; Stasanor (497) and Pasicrates (332) are known from Herodotus and Arrian, and no coins are certainly Kourion\'s (S192)',
            reason_zh=CYI4[1] + '同时代记载中仅见达马索斯（前673年）；斯塔萨诺尔（前497年）与帕西克拉特斯（前332年）见于希罗多德与阿里安，且无钱币确属库里翁（S192）'),
       dict(name_en='Idalion', name_zh='伊达利翁', start=-673, end=-450, outcome='i4', related_polity_id=KIT, source='enwiki;' + KYP,
            reason_en=CYI4[0] + 'Akestor (673) and Stasikypros (the Idalion tablet, mid-5th century) are not successive; the other coins are of uncertain kings; conquered by Kition c. 450 (S192)',
            reason_zh=CYI4[1] + '阿凯斯托尔（前673年）与斯塔西库普罗斯（伊达利翁铜板，5世纪中叶）非相继之王；其余钱币之王不明；约前450年为基提翁所并（S192）'),
       dict(name_en='Tamassos', name_zh='塔马索斯', start=-673, end=-350, outcome='i4', related_polity_id=KIT, source='enwiki',
            reason_en=CYI4[0] + 'Admetos (673) and Pasikypros, who sold the kingdom to Kition (c. 350), are the only kings known (S192)',
            reason_zh=CYI4[1] + '仅知阿德墨托斯（前673年）与将王国售予基提翁之帕西库普罗斯（约前350年）（S192）'),
       dict(name_en='Chytri', name_zh='基特里', start=-673, end=-673, outcome='i4', related_polity_id='', source='enwiki',
            reason_en=CYI4[0] + 'only Pilagura (Philagoras), "king of Kitrusi" in Esarhaddon\'s list (673), is known (S192)',
            reason_zh=CYI4[1] + '仅知以撒哈顿贡表之“基特鲁西王”皮拉古拉（菲拉戈拉斯，前673年）（S192）'),
       dict(name_en='Ledra', name_zh='莱德拉', start=-673, end=-673, outcome='i4', related_polity_id='', source='enwiki',
            reason_en=CYI4[0] + 'only Onasagoras, "king of Lidir" in Esarhaddon\'s list (673), is known (S192)',
            reason_zh=CYI4[1] + '仅知以撒哈顿贡表之“利迪尔王”奥纳萨戈拉斯（前673年）（S192）'),
       dict(name_en='Abdemon\'s rule at Salamis', name_zh='阿卜德蒙统治萨拉米斯', start=-415, end=-411, outcome='i4', related_polity_id=SAL, source='enwiki;' + KYP,
            reason_en='A Tyrian (or Kitian) who seized Salamis from the Teucrids c. 415 and was driven out by Evagoras I (411); known from Diodorus and Isocrates, one ruler without dated records; the years are a gap in Salamis (S192)',
            reason_zh='约前415年自透克洛斯家夺取萨拉米斯之推罗（或基提翁）人，前411年为埃瓦戈拉斯一世所逐；见于狄奥多罗斯与伊索克拉底，仅一君且无纪年记载；其年为萨拉米斯之中断（S192）'),
       dict(name_en='Kingdom of Cilicia under the Persians (the Syennesis kings)', name_zh='波斯治下之奇里乞亚王国（叙恩内西斯诸王）', start=-545, end=-401, outcome='i4', related_polity_id=ACH, source='enwiki',
            reason_en='Tested (S190 D5 a, carried to B8): Herodotus names a Syennesis in 499 and Syennesis son of Oromedon in 480; Xenophon (a contemporary) names Syennesis and Epyaxa in 401, after which satraps ruled; only one king is in a contemporary record (S192)',
            reason_zh='经检验（S190 D5 a，移至B8）：希罗多德载前499年之叙恩内西斯与前480年之奥罗墨冬之子叙恩内西斯；同时代之色诺芬载前401年之叙恩内西斯与埃皮亚克萨，其后由总督统治；同时代记载仅一王（S192）'),
       dict(name_en='Caria and Lycia before the Persians', name_zh='波斯以前之卡里亚与吕基亚', start=-700, end=-545, outcome='i4', related_polity_id=ACH, source='enwiki;' + KEEN,
            reason_en='Tested (S184 C086): no succession of Carian or Lycian rulers before Harpagus\' conquest (546/545) is recorded; Herodotus knows no common government in Lycia (S192)',
            reason_zh='经检验（S184 C086）：哈尔帕格斯征服（前546/545年）以前不见卡里亚或吕基亚统治者相继之记载；希罗多德不知吕基亚有共同政府（S192）'),
       dict(name_en='Paphlagonian dynasts under the Persians (Corylas, Otys, Thuys)', name_zh='波斯治下之帕夫拉戈尼亚王侯（科里拉斯、奥提斯、图伊斯）', start=-401, end=-365, outcome='i4', related_polity_id=ACH, source='enwiki',
            reason_en='Tested (S184 C100): Xenophon names Corylas (401) and Otys (395, an ally of Agesilaus), and Nepos Thuys, captured by Datames c. 365; their succession and their standing against the satraps are not clear from these accounts (S192)',
            reason_zh='经检验（S184 C100）：色诺芬载科里拉斯（前401年）与奥提斯（前395年，阿格西劳斯之盟友），奈波斯载约前365年为达塔米斯所擒之图伊斯；据此诸记载其相继关系及对总督之地位不明（S192）'),
       dict(name_en='Paphlagonia under Pontic, Bithynian and Roman appointees', name_zh='本都、比提尼亚与罗马所立之帕夫拉戈尼亚', start=-130, end=-6, outcome='i5_v1', related_polity_id=PON, source='enwiki;' + LMV,
            reason_en='After the last Pylaemenes (c. 130) the rulers were set up by Pontus (Mithridates V and VI), Bithynia (Pylaemenes III, a son of Nicomedes III) and Rome (Attalus, Castor, Deiotarus Philadelphus) until Augustus joined the land to Galatia (6 BCE) (S192)',
            reason_zh='末代皮莱梅涅斯（约前130年）之后，统治者由本都（米特里达梯五世、六世）、比提尼亚（尼科美德三世之子皮莱梅涅斯三世）与罗马（阿塔卢斯、卡斯托尔、迪奥塔鲁斯·菲拉德尔福斯）所立，至奥古斯都并其地于加拉太（前6年）（S192）'),
       dict(name_en='Ariarathes IX\'s Pontic kingship in Cappadocia', name_zh='阿里阿拉特九世为本都统治卡帕多西亚', start=-100, end=-85, outcome='i5_v1', related_polity_id=PON, source='enwiki;' + DER,
            reason_en='Mithridates VI set his young son on the Cappadocian throne as Ariarathes IX (c. 100) and restored him in 93/92 and 89–85: a ruler installed by the overlord from outside the house (V1) (S192)',
            reason_zh='米特里达梯六世立其幼子为卡帕多西亚王阿里阿拉特九世（约前100年），并于前93/92年与前89—前85年复立之：宗主所立之王室外人（V1）（S192）'),
       dict(name_en='Bessus (Artaxerxes V)', name_zh='柏萨斯（阿尔塔薛西斯五世）', start=-330, end=-329, outcome='i3', related_polity_id=ACH, source='enwiki',
            reason_en='The satrap of Bactria killed Darius III and claimed the throne as Artaxerxes V in the eastern satrapies from July 330 until his capture in spring 329: less than a year (S192)',
            reason_zh='巴克特里亚总督杀大流士三世，以阿尔塔薛西斯五世之名于东部诸行省称王，自前330年7月至前329年春被擒：不足一年（S192）')]
if A3:
    REC.append(dict(name_en='Commagene under Antiochus IV', name_zh='安条克四世治下之科马基尼', start=38, end=72, outcome='i5_v1', related_polity_id=ROME, source='enwiki;' + ECC,
                    reason_en='Caligula gave Antiochus IV his father\'s kingdom (38) and deposed him; Claudius restored him (41) and Vespasian removed him (72): kings given and taken away at the emperor\'s will (T2/V1) (S192 D3 a)',
                    reason_zh='卡利古拉授安条克四世以父国（38年）复废之；克劳狄乌斯复立（41年），韦斯巴芗废之（72年）：君位由皇帝随意予夺（T2/V1）（S192 D3 a）'))
if not A5:
    REC.append(dict(name_en='Dynasts of Lycia (Kuprlli to Perikle)', name_zh='吕基亚诸王侯（库普尔利至佩里克勒）', start=-480, end=-360, outcome='i1', related_polity_id=ACH, source='enwiki;' + KEEN,
                    reason_en='Tested (S184 C092): the dynasts of Xanthos and Limyra coined in their own names but held Lycia as Persian tributaries, like the hereditary satraps of Caria (S184 C091) (S192 D5 b)',
                    reason_zh='经检验（S184 C092）：克桑托斯与利米拉之王侯以己名铸币，然以波斯纳贡者之身份据吕基亚，同卡里亚之世袭总督（S184 C091）（S192 D5 b）'))
if not A6:
    REC.append(dict(name_en='Lycian League', name_zh='吕基亚同盟', start=-168, end=43, outcome='i2_t1', related_polity_id=ROMR, source='enwiki;' + PLEI,
                    reason_en='Tested (S184 C092): freed from Rhodes by Rome (168), the league lived under Roman protection; Strabo says it no longer decided war, peace and alliances; Claudius made Lycia a province (43) (S192 D6 b)',
                    reason_zh='经检验（S184 C092）：前168年罗马使其脱离罗得岛，同盟受罗马保护；斯特拉波称其不再决定战、和与结盟；克劳狄乌斯设吕基亚行省（43年）（S192 D6 b）'))
if not A7:
    for nm, zh, s, e, why_en, why_zh in [
            ('Amathus', '阿马苏斯', -460, -312, 'coin series name Wroikos?, Zotimos?, Lysandros, Epipalos and Rhoikos, and Arrian names Androkles (332)', '钱币系列载沃伊科斯？、佐提莫斯？、吕山德罗斯、埃皮帕洛斯与罗伊科斯，阿里安载安德罗克勒斯（前332年）'),
            ('Marion', '马里昂', -470, -312, 'coins name Sasmas, Stasioikos I, Timocharis and Stasioikos II', '钱币载萨斯马斯、斯塔西奥伊科斯一世、提摩卡里斯与斯塔西奥伊科斯二世'),
            ('Lapethos', '拉佩索斯', -500, -312, 'coins name Demonikos I, Sidqmelek, Demonikos II and Barik-Shamash; Praxippos (312) in Diodorus', '钱币载德谟尼科斯一世、西德克梅勒克、德谟尼科斯二世与巴里克-沙马什；狄奥多罗斯载普拉克西波斯（前312年）')]:
        REC.append(dict(name_en=nm, name_zh=zh, start=s, end=e, outcome='i4', related_polity_id='', source='enwiki;' + KYP,
                        reason_en=CYI4[0] + why_en + ', but the reigns are dated only by the coin series (S192 D7 b)', reason_zh=CYI4[1] + why_zh + '，然诸王在位仅据钱币系列定年（S192 D7 b）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', region_id=WA, **r)

# ------------------------------------------------------------------ 8. administrations (W10): none — Cyprus, Lycia and Paphlagonia pass to Ptolemaic, Carian (satrapal) and Pontic rule, the eastern lands to polities in the data

# ------------------------------------------------------------------ 9. relations
REL = [(ACH, MAC, 'merged_into', -330, '', 'Alexander conquered the Persian Empire.', '亚历山大征服波斯帝国。', 'certain'),
       (SEL, MAC, 'split_from', -312, '', 'Seleucus I built his kingdom from Alexander\'s eastern satrapies.', '塞琉古一世以亚历山大之东方诸行省建国。', 'probable'),
       (SEL, ROMR, 'merged_into', -64, '', 'Pompey made Syria a Roman province.', '庞培设叙利亚为罗马行省。', 'certain'),
       (CAP, ACH, 'split_from', -331, '', 'Ariarathes I held his satrapy as a kingdom after the Persian defeat.', '波斯败后阿里阿拉特一世以其行省为王国。', 'probable'),
       (CAP, SEL, 'vassal_of', -301, -255, 'Princes of Cappadocia under Seleucid suzerainty until Ariarathes III took the royal title.', '阿里阿拉特三世称王以前卡帕多西亚王侯奉塞琉古为宗主。', 'probable'),
       (ATR, MAC, 'split_from', -323, '', 'Atropates kept northern Media from the Macedonians at the partition of Babylon.', '巴比伦分封时阿特罗帕特斯保米底北部不入马其顿人之手。', 'probable'),
       (ATR, SEL, 'vassal_of', -220, -148, 'Artabazanes submitted to Antiochus III.', '阿尔塔巴扎内斯降于安条克三世。', 'probable'),
       (ATR, PAR, 'vassal_of', -148, -36, 'A frequent Parthian vassal after the conquest of Media.', '征服米底后多为帕提亚之附庸。', 'disputed'),
       (ARM, SEL, 'split_from', -189, '', 'Artaxias, Antiochus III\'s strategos, made himself king after Magnesia.', '安条克三世之将军阿尔塔什斯于马格尼西亚之战后称王。', 'certain'),
       (SOP, SEL, 'split_from', -189, '', 'Zariadres, Antiochus III\'s strategos, made himself king after Magnesia.', '安条克三世之将军扎里亚德雷斯于马格尼西亚之战后称王。', 'certain'),
       (SOP, ARM, 'merged_into', -95, '', 'Tigranes II annexed Sophene.', '提格兰二世并索菲尼。', 'probable'),
       (COM, SEL, 'split_from', -163, '', 'Ptolemaeus, the Seleucid governor, made himself independent.', '塞琉古总督托勒密乌斯自立。', 'probable'),
       (COM, ARM, 'vassal_of', -83, -69, 'Mithridates I Callinicus probably accepted Tigranes II\'s suzerainty.', '米特里达梯一世卡利尼库斯或奉提格兰二世为宗主。', 'disputed'),
       (COM, ROME, 'merged_into', 17, '', 'Tiberius annexed Commagene to the province of Syria.', '提比略并科马基尼于叙利亚行省。', 'certain'),
       (PHL, PON, 'merged_into', -130, '', 'Mithridates V of Pontus claimed the kingdom by Pylaemenes\' testament.', '本都之米特里达梯五世据皮莱梅涅斯之遗嘱索取王国。', 'disputed'),
       (SAL, ACH, 'vassal_of', -526, -415, 'Tributary kings under the Persians.', '波斯治下之纳贡王。', 'probable'),
       (PAP, ACH, 'vassal_of', -526, -332, 'Tributary kings under the Persians.', '波斯治下之纳贡王。', 'probable'),
       (KIT, ACH, 'vassal_of', -479, -332, 'Tributary kings under the Persians.', '波斯治下之纳贡王。', 'probable'),
       (SAL, ASY, 'vassal_of', -673, -612, 'Tributary to Assyria.', '向亚述纳贡。', 'probable'),
       (PAP, ASY, 'vassal_of', -673, -612, 'Tributary to Assyria.', '向亚述纳贡。', 'probable')]
if not A1:
    REL += [(CAP, CAB, 'succeeded_by', '', '', 'After the Ariarathid house died out, the Cappadocians elected Ariobarzanes I with the Senate\'s leave.', '阿里阿拉特家绝嗣后，卡帕多西亚人经元老院许可选立阿里奥巴扎内斯一世。', 'probable')]
if A2:
    REL += [(OSO, SOP, 'succeeded_by', '', '', 'After a decade of Seleucid rule Zariadres, Antiochus III\'s strategos, became king.', '塞琉古统治十年后，安条克三世之将军扎里亚德雷斯称王。', 'probable')]
if A7:
    REL += [(x, ACH, 'vassal_of', s, -332, 'Tributary kings under the Persians.', '波斯治下之纳贡王。', 'probable') for x, s in ((LAP, -500), (MAR, -470), (AMA, -460))]
if A5:
    REL += [(LYC, ACH, 'vassal_of', -480, -360, 'Tributaries of the Persian kings.', '波斯诸王之纳贡者。', 'probable')]
if A6:
    REL += [(LLG, ROME, 'merged_into', 43, '', 'Claudius made Lycia a province.', '克劳狄乌斯设吕基亚行省。', 'certain')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(ACH, 'Achaemenid Empire', 'same', 'Q389688', 'Snapshots 550–327 BCE (3,326–5,623 thousand km²); the data has c. 635–330 BCE, Anshan included (date_check: Cliopatria starts at 550)',
   '快照前550—前327年（332.6万至562.3万平方公里）；本数据为约前635—前330年，含安善（date_check：Cliopatria始于前550年）')
CW(SEL, 'Seleucid Empire', 'same', 'Q705904', 'Snapshots 318–64 BCE (78–2,976 thousand km²); the data has 312–64 BCE; Cliopatria\'s item Q705904 differs from enwiki\'s Q93180',
   '快照前318—前64年（7.8万至297.6万平方公里）；本数据为前312—前64年；Cliopatria之条目Q705904与英文维基之Q93180不同')
CW(CAP, 'Kingdom of Cappadocia', 'same' if A1 else 'part', 'Q29654286', ('Snapshots 239 BCE – 22 CE (67.6–91.7 thousand km²); the data has 331–322 and c. 301–36 BCE with a gap 89–85 (date_check: Cliopatria continues under Archelaus to 17 CE and beyond)' if A1 else
   'The Ariarathid part (c. 301–96 BCE) of Cliopatria\'s "Kingdom of Cappadocia" (239 BCE – 22 CE)'),
   ('快照前239—22年（6.76万至9.17万平方公里）；本数据为前331—前322年及约前301—前36年，前89—前85年中断（date_check：Cliopatria延续至阿尔赫劳斯时期及其后）' if A1 else 'Cliopatria“Kingdom of Cappadocia”（前239—22年）之阿里阿拉特家部分（约前301—前96年）'))
if CAB:
    CW(CAB, 'Kingdom of Cappadocia', 'part', 'Q29654286', 'The Ariobarzanid part (95–36 BCE) of Cliopatria\'s "Kingdom of Cappadocia"', 'Cliopatria“Kingdom of Cappadocia”之阿里奥巴扎内斯家部分（前95—前36年）')
CW(ATR, 'Atropatene', 'same', 'Q260437', 'Snapshots 307–165 BCE (146.7–147.3 thousand km²); the data has c. 323 BCE – 51 CE (date_check: Cliopatria stops at 165 BCE)',
   '快照前307—前165年（14.67万至14.73万平方公里）；本数据为约前323—51年（date_check：Cliopatria止于前165年）')
CW(ORA, 'Kingdom of Armenia', 'part', 'Q208404', 'The Orontid part (c. 321–200 BCE) of Cliopatria\'s composite "Kingdom of Armenia" (326 BCE – 113 CE)', 'Cliopatria合成条目“Kingdom of Armenia”（前326—113年）之奥龙特斯王朝部分（约前321—前200年）')
CW(ARM, 'Kingdom of Armenia', 'part', 'Q208404', 'The Artaxiad part (189 BCE – c. 1 CE) of Cliopatria\'s composite "Kingdom of Armenia" (326 BCE – 113 CE; 130–520 thousand km²)', 'Cliopatria合成条目“Kingdom of Armenia”（前326—113年；13万至52万平方公里）之阿尔塔什斯王朝部分（前189—约1年）')
CW(SOP, 'Kingdom of Sophene', 'part' if A2 else 'same', 'Q2626105', ('The kingdom of Zariadres and his heirs (189–95 BCE) is part of Cliopatria\'s "Kingdom of Sophene" (256 BCE – 105 CE; 17–24 thousand km²; date_check: Cliopatria runs past Tigranes\' annexation)' if A2 else
   'Snapshots 256 BCE – 105 CE (17–24 thousand km²); the data has c. 260–201 and 189–95 BCE (date_check: Cliopatria runs past Tigranes\' annexation)'),
   ('扎里亚德雷斯及其后嗣之王国（前189—前95年）为Cliopatria“Kingdom of Sophene”（前256—105年；1.7万至2.4万平方公里）之一部分（date_check：Cliopatria越过提格兰之吞并）' if A2 else
   '快照前256—105年（1.7万至2.4万平方公里）；本数据为约前260—前201年及前189—前95年（date_check：Cliopatria越过提格兰之吞并）'))
if OSO:
    CW(OSO, 'Kingdom of Sophene', 'part', 'Q2626105', 'The Orontid part (c. 260–201 BCE) of Cliopatria\'s "Kingdom of Sophene"', 'Cliopatria“Kingdom of Sophene”之奥龙特斯王朝部分（约前260—前201年）')
CW(COM, 'Kingdom of Commagene', 'same', 'Q332137', 'Snapshots 63 BCE – 77 CE (9.6–9.8 thousand km²); the data has c. 163 BCE – 17 CE' + ('' if A3 else ' and 41–72 CE') + ' (date_check: Cliopatria starts 100 years later)',
   '快照前63—77年（0.96万至0.98万平方公里）；本数据为约前163—17年' + ('' if A3 else '及41—72年') + '（date_check：Cliopatria起始晚100年）')
CW(PHL, 'Paphlagonia', 'same', 'Q622032', 'Snapshots 279–127 BCE (22.9 thousand km²); the data has c. 189–130 BCE (date_check: Cliopatria starts 90 years earlier)',
   '快照前279—前127年（2.29万平方公里）；本数据为约前189—前130年（date_check：Cliopatria起始早90年）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #9 Achaemenid Empire 521–404 (kept as the anchor phase),
#     #6 Western Qin (typical small state), #19 Athens (small and rich), #20 Roman Empire; small kingdoms default to C (G5) with B where a record shows more.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
SCo = g('C', 'Ordinary for the Hellenistic Near East.', '希腊化近东之一般水平。')
SCy = g('C', 'Ordinary for the Cypriot city-kingdoms.', '塞浦路斯城邦王国之一般水平。')
GC = g('C', 'Hereditary kingship with a small court.', '世袭王权，宫廷规模小。')
CU = g('C', 'Temples and coinage in the regional tradition.', '神庙与钱币，属地区传统。')
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
TRI = g('C', 'A tributary of a greater power.', '大国之纳贡者。')
CYE = g('B', 'Copper exports and royal coinage.', '铜之出口与王室铸币。')
RT = {}
RT[ACH] = [None,
           CC(g('A', 'Took the wealth of Lydia and Babylon; tribute from the conquered lands.', '取吕底亚与巴比伦之财富；征服地之贡赋。'), g('A', 'Conquered Media, Lydia, Babylon and Egypt in 25 years.', '二十五年间征服米底、吕底亚、巴比伦与埃及。'),
              g('B', 'Pasargadae and the Cyrus Cylinder.', '帕萨尔加德与居鲁士圆筒。'), g('B', 'Pasargadae\'s stonework and gardens.', '帕萨尔加德之石作与园林。'), g('B', 'Satraps over conquered kingdoms, ruling through local elites.', '于所征王国设总督，借地方精英统治。'), SCo),
           CC(g('A', 'Standard coinage (the daric), the Royal Road and a canal to the Red Sea linked an intercontinental market.', '大流克金币、御道与通红海运河连接跨洲市场。'),
              g('A', 'Held lands from Thrace to the Indus with sustained expeditions.', '疆域自色雷斯至印度河，具持续远征能力。'),
              g('A', 'Imperial Aramaic and Persian court art spread across the Near East.', '帝国阿拉米语与波斯宫廷艺术遍及近东。'),
              g('B', 'Qanat irrigation and road engineering of regional importance.', '坎儿井灌溉与道路工程具区域意义。'),
              g('A', 'Satrapies with royal inspectors and fixed tribute, adopted by later empires.', '行省总督配御史、贡赋定额，为后世帝国沿用。'),
              g('B', 'Prosperity in the satrapal centres; limited evidence for the countryside.', '行省中心繁荣；乡村证据有限。')),
           CC(g('A', 'Royal treasuries and the daric financed Greek wars and mercenaries.', '王室宝库与大流克资助希腊战事与雇佣军。'), g('B', 'Lost Egypt for sixty years; won it back (343); fell to Alexander.', '失埃及六十年；收复之（前343年）；亡于亚历山大。'),
              g('B', 'Persepolis completed; the cult of Anahita spread.', '波斯波利斯竣工；阿娜希塔崇拜传播。'), g('B', 'Qanats and the royal roads maintained.', '维持坎儿井与御道。'), g('B', 'Satraps\' revolts weakened central control.', '总督叛乱削弱中央控制。'), SCo)]
RT[SEL] = [CC(g('A', 'Royal coinage and a chain of new cities from Syria to Bactria.', '王室铸币与自叙利亚至巴克特里亚之新城链。'), g('A', 'Won the upper satrapies, Ipsus and Corupedium.', '取上部诸行省，胜于伊普苏斯与库鲁佩狄安。'),
              g('A', 'Antioch, Seleucia and the spread of Greek cities in Asia.', '安条克、塞琉西亚与希腊城市在亚洲之传播。'), g('B', 'War elephants and city planning.', '战象与城市规划。'), g('A', 'Satrapies and the Seleucid era, the first continuous year count.', '行省制与塞琉古纪元，首个连续纪年。'), SCo),
           CC(g('A', 'Trade from the Gulf to the Mediterranean; Babylonian scholarship continued.', '自海湾至地中海之贸易；巴比伦学术延续。'), g('B', 'Syrian wars with Egypt; lost Bactria and Parthia.', '与埃及之叙利亚战争；失巴克特里亚与帕提亚。'),
              g('A', 'Antioch a centre of Hellenistic culture; Berossus\' Babyloniaca.', '安条克为希腊化文化中心；贝罗索斯《巴比伦尼亚志》。'), g('B', 'Babylonian astronomy under Seleucid patronage.', '塞琉古庇护下之巴比伦天文学。'), g('B', 'Ruler cult and royal administration, weakened by the War of the Brothers.', '统治者崇拜与王室行政，为兄弟之战所削弱。'), SCo),
           CC(g('A', 'Coele-Syria and the eastern trade recovered.', '收复柯里叙利亚与东方贸易。'), g('A', 'Eastern expedition to India; won Panium; defeated by Rome.', '东征至印度；胜于帕尼翁；败于罗马。'),
              g('A', 'The high point of Seleucid city foundations and royal patronage.', '塞琉古建城与王室庇护之高峰。'), g('B', 'Cataphracts and elephants.', '重装骑兵与战象。'), g('B', 'Royal cult organised by provinces.', '按省组织之王室崇拜。'), SCo),
           CC(g('B', 'The Apamea indemnity drained the treasury.', '阿帕米亚赔款耗竭国库。'), g('B', 'Invaded Egypt (169–168); failed against the Maccabees.', '入侵埃及（前169—前168年）；讨马加比失利。'),
              g('B', 'Antiochus IV\'s Hellenising programme.', '安条克四世之希腊化政策。'), TC, g('C', 'Dynastic wars between rival lines.', '诸支系之王朝内战。'), SCo),
           CC(g('C', 'A Syrian kingdom of cities.', '以城市为主之叙利亚王国。'), g('C', 'Lost to Parthia; civil wars among claimants.', '败于帕提亚；诸王争立之内战。'), g('B', 'Antioch still a great Greek city.', '安条克仍为希腊大城。'), TC,
              g('D', 'Rival kings at once in Antioch and Damascus.', '安条克与大马士革同时并立诸王。'), g('C', 'Cities exhausted by civil war.', '诸城为内战所耗竭。'))]
CPL = [CC(le('C', 'the satrapy\'s farming and horses.', '行省之农业与马匹。'), g('C', 'Resisted the Macedonians; crushed by Perdiccas.', '抗马其顿人；为佩尔狄卡斯所灭。'), CU, TC, GC, SCo),
       CC(le('C', 'Upper Cappadocia only.', '仅上卡帕多西亚。'), le('C', 'no wars recorded.', '无战争记载。'), CU, TC, TRI, SCo),
       CC(g('C', 'Temple estates and horse rearing.', '神庙庄园与养马。'), g('C', 'Fought at Magnesia on the losing side.', '马格尼西亚之战属败方。'), g('B', 'Greek-style royal coinage and Persian fire cults.', '希腊式王室钱币与波斯火崇拜。'), TC, GC, SCo),
       CC(g('C', 'Temple estates of Comana.', '科马纳之神庙庄园。'), g('C', 'Fought Aristonicus for Rome.', '为罗马讨阿里斯东尼科斯。'), g('B', 'Ariarathes V, a philhellene patron of Athens.', '阿里阿拉特五世，雅典之亲希腊庇护者。'), TC, GC, SCo),
       CC(le('C', 'war damage.', '战乱破坏。'), g('D', 'Overrun by Pontus.', '为本都所侵占。'), CU, TC, g('D', 'Two kings at once, one set up by Pontus.', '两王并立，其一为本都所立。'), SCo),
       CC(le('C', 'war damage.', '战乱破坏。'), g('D', 'Expelled twice by Pontus and Armenia.', '两度为本都与亚美尼亚所逐。'), CU, TC, g('C', 'A king elected by the nobles.', '贵族选立之王。'), SCo),
       CC(g('C', 'Recovered under Roman protection.', '罗马保护下复苏。'), g('C', 'A Roman client; Pompey enlarged it.', '罗马附庸；庞培扩其疆土。'), CU, TC, GC, SCo)]
if A1:
    RT[CAP] = CPL
else:
    RT[CAP], RT[CAB] = CPL[:5], CPL[5:]
RT[ATR] = [CC(le('C', 'farming round Lake Urmia.', '乌尔米耶湖周围之农业。'), g('C', 'Kept out the Macedonians and Seleucus.', '拒马其顿人与塞琉古。'), g('B', 'A Zoroastrian centre at Ganzak.', '甘扎克为祆教中心。'), TC, GC, SCo),
           CC(le('C', 'tribute to the Seleucids.', '向塞琉古纳贡。'), TRI, g('B', 'A Zoroastrian centre at Ganzak.', '甘扎克为祆教中心。'), TC, GC, SCo),
           CC(le('C', 'between Parthia and Armenia.', '介于帕提亚与亚美尼亚之间。'), TRI, CU, TC, GC, SCo),
           CC(le('C', 'between Rome and Parthia.', '介于罗马与帕提亚之间。'), g('B', 'Held Phraaspa against Antony\'s army (36).', '守弗拉斯帕抗安东尼大军（前36年）。'), CU, TC, GC, SCo),
           CC(le('C', 'little known.', '所知甚少。'), g('C', 'Base of Artabanus\' war for the Parthian throne.', '阿尔塔巴努斯争夺帕提亚王位之基地。'), CU, TC, GC, SCo)]
RT[ORA] = [CC(le('C', 'Armenian highland farming.', '亚美尼亚高原农业。'), g('C', 'Held off Neoptolemus; helped Ariarathes II.', '拒涅俄普托勒摩斯；助阿里阿拉特二世。'), g('B', 'Greek and Aramaic inscriptions at Armavir.', '阿尔马维尔之希腊文与阿拉姆文铭文。'), TC, GC, SCo)]
RT[ARM] = [CC(g('B', 'Artaxata a trade city on the Araxes.', '阿尔塔沙特为阿拉斯河畔之商城。'), g('B', 'Conquests with Zariadres on all sides.', '与扎里亚德雷斯四面拓疆。'), g('B', 'Artaxata founded; Aramaic boundary stones.', '建阿尔塔沙特；阿拉姆文界石。'), TC, g('B', 'Land survey and boundary stones (Strabo).', '土地丈量与界石（斯特拉波）。'), SCo),
           CC(g('B', 'Held the Syrian trade cities and Tigranocerta.', '据叙利亚商城与提格兰诺塞塔。'), g('A', 'Conquered Sophene, Syria and Parthian lands; king of kings.', '征服索菲尼、叙利亚与帕提亚之地；称万王之王。'),
              g('B', 'Tigranocerta and a Hellenistic court.', '提格兰诺塞塔与希腊化宫廷。'), TC, g('B', 'Vassal kings under a king of kings.', '万王之王统辖附庸诸王。'), SCo),
           CC(g('C', 'Reduced to Armenia proper.', '缩至亚美尼亚本土。'), g('C', 'Between Rome and Parthia; Artavasdes II deserted Antony.', '周旋于罗马与帕提亚；阿尔塔瓦斯德二世弃安东尼。'), g('B', 'Greek tragedy at Artavasdes II\'s court.', '阿尔塔瓦斯德二世宫廷上演希腊悲剧。'), TC, GC, SCo),
           CC(le('C', 'after the Roman occupation.', '罗马占领之后。'), g('C', 'Massacred the Roman garrisons.', '尽杀罗马驻军。'), CU, TC, g('C', 'A king backed by Parthia, murdered by his court.', '帕提亚扶持之王，为宫廷所杀。'), SCo),
           CC(le('C', 'between Rome and Parthia.', '介于罗马与帕提亚之间。'), g('C', 'Defeated by Rome; Tigranes IV fell in battle.', '败于罗马；提格兰四世战死。'), CU, TC, g('C', 'Kings installed or challenged by Rome.', '诸王为罗马所立或所挑战。'), SCo)]
SOPH = CC(le('C', 'the upper Euphrates valley.', '幼发拉底河上游河谷。'), le('C', 'a small kingdom.', '小王国。'), g('C', 'New royal cities with Iranian names.', '以伊朗名命名之新王城。'), TC, GC, SCo)
SOPZ = CC(le('C', 'the upper Euphrates valley.', '幼发拉底河上游河谷。'), g('C', 'Conquered Acilisene and other districts.', '征服阿基利塞内等地。'), g('C', 'Royal coinage and Arsamosata.', '王室钱币与阿尔萨莫萨塔。'), TC, GC, SCo)
if A2:
    RT[OSO], RT[SOP] = [SOPH], [SOPZ]
else:
    RT[SOP] = [SOPH, SOPZ]
RT[COM] = [CC(le('C', 'the middle Euphrates.', '幼发拉底河中游。'), le('C', 'no wars recorded.', '无战争记载。'), CU, TC, GC, SCo),
           CC(le('C', 'the middle Euphrates.', '幼发拉底河中游。'), TRI, CU, TC, GC, SCo),
           CC(g('B', 'Controlled the Euphrates crossings at Zeugma and Samosata.', '控制泽乌格玛与萨莫萨塔之幼发拉底河渡口。'), g('C', 'Besieged by Antony at Samosata.', '为安东尼围于萨莫萨塔。'),
              g('B', 'The Nemrut Dağ sanctuary and its Greco-Iranian royal cult.', '内姆鲁特山圣所及其希腊-伊朗王家崇拜。'), g('B', 'The colossal statues and tumulus of Nemrut Dağ.', '内姆鲁特山之巨像与土冢。'), g('C', 'A royal cult law (the nomos of Antiochus I).', '王家崇拜之法（安条克一世之律令）。'), SCo),
           CC(g('C', 'Lost Zeugma to Rome.', '泽乌格玛失于罗马。'), g('C', 'An ally of Augustus.', '奥古斯都之盟友。'), CU, TC, GC, SCo)] + ([] if A3 else [
           CC(g('C', 'Commagene with Rough Cilicia.', '科马基尼与崎岖奇里乞亚。'), g('C', 'Auxiliaries for Corbulo.', '为科尔布洛提供辅助部队。'), CU, TC, TRI, SCo)])
RT[PHL] = [CC(le('C', 'an inland kingdom of herders.', '内陆牧民王国。'), g('C', 'Fought Rome and Pontus.', '与罗马及本都交战。'), le('C', 'no royal monuments known.', '不知有王室建筑。'), TC, GC, SCo)]
RT[SAL] = [CC(CYE, le('C', 'no wars recorded.', '无战争记载。'), g('B', 'The royal tombs of Salamis with horse sacrifices.', '萨拉米斯王陵及其殉马。'), TC, GC, SCy),
           CC(CYE, g('C', 'Led the Cypriot rising; defeated by Persia.', '领导塞浦路斯起事；败于波斯。'), CU, TC, GC, SCy),
           CC(g('B', 'Gold and silver coinage; trade with Athens.', '金银铸币；与雅典之贸易。'), g('B', 'Ten years of war with the Persian Empire.', '与波斯帝国交战十年。'), g('B', 'Greek letters at court; praised by Isocrates.', '宫廷推行希腊文学；为伊索克拉底所颂。'), TC, g('B', 'Ruled most of Cyprus.', '统治塞浦路斯大部。'), SCy),
           CC(CYE, g('C', 'Joined Alexander at Tyre.', '于推罗归附亚历山大。'), g('B', 'Isocrates\' orations for Nicocles.', '伊索克拉底为尼科克勒斯所作之演说。'), TC, GC, SCy)]
RT[PAP] = [CC(le('C', 'copper and timber of the Troodos.', '特罗多斯之铜与木材。'), le('C', 'no wars recorded.', '无战争记载。'), g('B', 'The great sanctuary of Aphrodite Paphia.', '帕福斯阿佛洛狄忒大圣所。'), TC, GC, SCy),
           CC(g('C', 'Royal coinage.', '王室铸币。'), g('C', 'Besieged by the Persians (498).', '为波斯所围（前498年）。'), g('B', 'The sanctuary of Aphrodite and the Paphian syllabary.', '阿佛洛狄忒圣所与帕福斯音节文字。'), TC, GC, SCy),
           CC(g('C', 'A new harbour city.', '新港城。'), le('C', 'no wars of its own.', '无自身战争。'), g('B', 'Founded Nea Paphos.', '建新帕福斯。'), TC, GC, SCy)]
RT[KIT] = [CC(CYE, g('C', 'Conquered Idalion.', '征服伊达利翁。'), CU, TC, GC, SCy),
           CC(g('B', 'Gold coinage; bought Tamassos and its copper.', '金币；购得塔马索斯及其铜矿。'), g('C', 'Held out against Evagoras I.', '抵御埃瓦戈拉斯一世。'), CU, TC, GC, SCy)]
if A7:
    RT[LAP] = [CC(g('C', 'A small port with its own coinage.', '有自铸钱币之小港。'), le('C', 'no wars recorded.', '无战争记载。'), CU, TC, GC, SCy)]
    RT[MAR] = [CC(g('B', 'Gold and copper of the Limni mines; trade with Athens.', '利姆尼矿之金铜；与雅典之贸易。'), le('C', 'no wars recorded.', '无战争记载。'), CU, TC, GC, SCy)]
    RT[AMA] = [CC(g('C', 'Grain, sheep and copper (Herodotus).', '谷物、羊与铜（希罗多德）。'), g('C', 'Withstood Onesilus\' siege.', '抵御奥涅西洛斯之围。'), g('B', 'Eteocypriot inscriptions and the sanctuary of Aphrodite.', '伊特拉塞浦路斯铭文与阿佛洛狄忒圣所。'), TC, GC, SCy)]
if A5:
    RT[LYC] = [CC(g('C', 'Coinage of the dynasts.', '王侯铸币。'), g('C', 'Wars among the Lycian rulers.', '吕基亚诸统治者之间之战争。'), g('B', 'The dynastic tombs and the Inscribed Pillar of Xanthos.', '克桑托斯王陵与铭文柱。'), TC, GC, SCo),
               CC(g('C', 'Coinage of Perikle.', '佩里克勒之钱币。'), g('B', 'United Lycia by war; joined the Satraps\' Revolt.', '以战统一吕基亚；参与总督叛乱。'), g('B', 'The Heroon of Limyra.', '利米拉英雄祠。'), TC, GC, SCo)]
if A6:
    RT[LLG] = [CC(g('C', 'Federal coinage of the cities.', '诸城之联邦铸币。'), le('C', 'small federal forces.', '联邦兵力薄弱。'), g('B', 'Federal coinage, theatres and the Letoon.', '联邦铸币、剧场与莱顿圣所。'), TC,
                  g('B', 'A federal assembly with votes by city size (Strabo), later admired by Montesquieu and Madison.', '依城大小定票数之联邦议会（斯特拉波），后为孟德斯鸠与麦迪逊所称道。'), SCo),
               CC(g('C', 'Recovery after the sack of Xanthos.', '克桑托斯被破后之复苏。'), le('C', 'no wars of its own.', '无自身战争。'), g('B', 'Federal coinage and theatres.', '联邦铸币与剧场。'), TC, g('B', 'The federal assembly and Lyciarch continued.', '联邦议会与吕基亚执政延续。'), SCo)]
RSRC = {ACH: 'enwiki;' + LAC, SEL: 'enwiki;' + LA13, CAP: 'enwiki;' + DER, ATR: 'enwiki;' + IRAZ, ORA: 'enwiki;' + IROR, ARM: 'enwiki;' + IRAX, SOP: 'enwiki;' + BRZ, COM: 'enwiki;' + ECC,
        PHL: 'enwiki;' + PLB, SAL: 'enwiki;' + KYP, PAP: 'enwiki;' + KYP, KIT: 'enwiki;' + KYP}
for x, s_ in ((CAB, DER), (OSO, IROR), (LAP, KYP), (MAR, KYP), (AMA, KYP), (LYC, KEEN), (LLG, HN)):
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
        if gr is not None:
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
