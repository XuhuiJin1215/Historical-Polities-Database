"""S160 — S3-G04-B8: north and west India, 765–1311. PROPOSED 2026-11-15.
Report notes/sessions/2026-11-15-S160-G04-B8.md. Template: changes/S159_G04_B7b.py. South Asia Rules R1–R7 a (standards v1.49).

Batch: the Chahamanas of Shakambhari (P00249), the Gurjara-Pratiharas (P00305), the Chandelas (P00334), the Paramaras (P00415),
the Chaulukyas (P01374), the Vaghelas (P01382), the Gahadavalas (P01375), the Kalachuris of Tripuri (P00291), the Chavdas
(P00295); adds: the Tomaras of Delhi, the Chahamanas of Naddula, Ranastambhapura and Jalor, the Kalachuris of Ratnapura and
(D6) the Yajvapalas of Narwar. Records: the Pratiharas of Mandavyapura (C082), the Kachchhapaghatas (C084), the Khayaravalas
(C092), and (D6 b, D7 a) the Yajvapalas and the Chavdas. Administrations (W10): none.

Switches (recommendation first; see the report):
  D1 Shakambhari Chahamanas, start (R1): 'a' c. 944 (Simharaja, Maharajadhiraja, wars on his own account: Harsha and Bijholi
     inscriptions, EI 2, EI 26) | 'b' c. 917 (Vakpatiraja I, styled Maharaja, repelled Tantrapala).
  D2 Chandelas, start (R1): 'a' c. 950 (Dhanga; the records name no Pratihara overlord after his early years, EI 1, EI 31) |
     'b' c. 925 (Yashovarman's own wars and the capture of Kalanjara).
  D3 Paramaras, start (R1): 'a' 972 (Siyaka's sack of Manyakheta; the Harsola plates of 949 call him a feudatory, EI 19) |
     'b' c. 948 (Siyaka's accession, with the title Maharajadhirajapati in the same plates).
  D4 Paramaras, 1143–1175: 'a' a dependency gap (Malwa a Chaulukya province; the Paramara Mahakumaras kept eastern Malwa) |
     'b' a new polity from 1175 (the restoration counted as a re-foundation after more than 25 years).
  D5 Vaghelas (R2): 'a' merged into the Chaulukya polity as a phase (a branch styled Chaulukya that took the throne of the same
     kingdom) | 'b' kept as a separate polity.
  D6 Yajvapalas of Narwar (S151 C091 test): 'a' added c. 1235–1298 | 'b' recorded i5_v3.
  D7 Chavdas: 'a' removed and recorded i5_v3 (no contemporary record of the Anahilavada kings; Pratihara feudatories, EI 19;
     Campbell) | 'b' kept c. 765–941, tier B.

Run from the repo root:  python changes/S160_G04_B8.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7')
SW = {k: os.environ.get(f'S160_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S160')
DATE = '2026-11-15'
W = 'enwiki'
SA = 'reg.south_asia'
SHA, PRA, CHA, PAR, CHL, VAG, GAH, KTR, CHV = ('P00249', 'P00305', 'P00334', 'P00415', 'P01374', 'P01382', 'P01375', 'P00291', 'P00295')
LEGACY = [SHA, PRA, CHA, PAR, CHL, GAH, KTR] + ([] if A5 else [VAG]) + ([] if A7 else [CHV])
UMA, RAS, PAL, GHU, GHA, DEL, WCH, SEU, EGA, SOM, AYU, MEW = ('P00286', 'P00314', 'P00312', 'P00323', 'P00433', 'P00562', 'P00424',
                                                            'P00546', 'P00494', 'P00357', 'P01688', 'P00255')
TAG = ('S3-G04-B8 (S160): ', 'S3-G04-B8（S160）：')
SH_S = 944 if A1 else 917
CD_S = 950 if A2 else 925
PA_S = 972 if A3 else 948

# ------------------------------------------------------------------ sources
for args in [
        ('ei2_harsha', 'F. Kielhorn, "Harsha stone inscription of the Chahamana Vigraharaja, (Vikrama) year 1030", Epigraphia Indica vol. 2, no. 8 (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_02/032556/137', DATE,
         'Read: the oldest Chahamana record (973), giving the line from Guvaka I, a hero in the assembly of the Pratihara Nagavaloka, to Vigraharaja II; Vakpatiraja put to flight Tantrapala; Simharaja set up the gold finial of the Harsha temple'),
        ('ei26_bijholi', 'Epigraphia Indica vol. 26, no. 9, "Bijholi rock inscription of Chahamana Somesvara: V. S. 1226" (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_26/032580/118', DATE,
         'Read: the Harsha inscription gives Vappayaraja (Vakpatiraja I) the title Maharaja; his son Simharaja subdued the Tomara chief Salavana and was styled Maharajadhiraja; the Harsha stone inscription of V.S. 1030 is the oldest record of the dynasty'),
        ('ei9_naddula', 'F. Kielhorn, "Sevadi copper-plate inscription of Ratnapala" and notes on the Chahamanas of Naddula, Epigraphia Indica vol. 9 (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_09/032563/91', DATE,
         'Read: the Naddula branch at Nadol, its founder Lakshmana probably a son of Vakpatiraja of Shakambhari (c. 925–950), the Nadol plate of Maharaja Alhanadeva (1161)'),
        ('ei1_khajuraho', 'F. Kielhorn, "Inscriptions from Khajuraho" (II: stone inscription of Yasovarman, Vikrama 1011), Epigraphia Indica vol. 1 (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_01/032555/147', DATE,
         'Read: the inscription of 954 names Dhanga as ruling from Kalanjara to Gopadri (Gwalior) and Bhasvat on the river of Malava; Yasovarman received the Vaikuntha image from Devapala, the paramount sovereign of Kanauj; the record mentions Vinayakapala'),
        ('ei31_hariraja', 'Epigraphia Indica vol. 31, no. 41, "Bharat Kala Bhavan plate of Hariraja, V.S. 1040" (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_31/032585/434', DATE,
         'Read: Dhanga acknowledges the suzerainty of the Pratihara Vinayakapala in his Khajuraho record of 954 and assumed independence in the second half of the tenth century, when Pratihara power declined'),
        ('ei29_maser', 'Epigraphia Indica vol. 29, no. 3, "Maser inscription of a Sulki chief" (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_29/032583/44', DATE,
         'Read: Kalanjara had been held by the Rashtrakuta Krishna III from about 935; Yasovarman (c. 950) captured it, perhaps at the instigation of the Pratihara ruler'),
        ('ei19_harsola', 'K. N. Dikshit and D. B. Diskalkar, "Two Harsola copper plate grants of the Paramara Siyaka of V. S. 1005", Epigraphia Indica vol. 19, no. 39, with the Ahmadabad grant of V. S. 1026 (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_19/032573/306', DATE,
         'Read: Siyaka at the date of the Harsola plates (949) was subordinate to an overlord, probably the Rashtrakuta king, and later defeated Khottiga; Dhanapala dates the looting of Manyakheta by the people of Malwa to V.S. 1029 (972); the Chapotkatas of Patan and the Chalukyas of Kathiawar acknowledged the overlordship of the Pratiharas of Kanauj'),
        ('cii4_mirashi', 'V. V. Mirashi, Inscriptions of the Kalachuri-Chedi Era, Corpus Inscriptionum Indicarum vol. 4, part 1 (1955), introduction, "Kalachuris of Tripuri" and "Kalachuris of South Kosala" (read at whatisindia.com)', 'https://whatisindia.com/inscriptions/kalachuri-chedi/kalachuri-chedi-part1/kalachuriofsouthkosala11.html', DATE,
         'Read: Yuvarajadeva I raided distant countries and was defeated by Krishna III as Yuvaraja (Karhad plates, 958); Jajalladeva I repudiated the subjection of his house to the Kalachuris of Tripuri, struck gold and copper coins in his own name and deposed the king of Utkala (before 1113, Korni plates); Ratnadeva II routed the army of Gayakarna and defeated Anantavarman Chodaganga (c. 1130); he ruled at least until K. 885 (1134)'),
        ('ei31_yajvapala', 'D. C. Sircar, "Inscriptions of the time of Yajvapala Gopala", Epigraphia Indica vol. 31, no. 44, and the Narwar inscription of V.S. 1339, Epigraphia Indica vol. 33 (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_31/032585/450', DATE,
         'Read: the Jajapella (Yajvapala) kings Chahada, Nrivarman, Asalla, Gopala and Ganapati at Nalapura (Narwar); Chahada captured Nalagiri and made it the capital; records of Asalla from 1257, Gopala 1279–1289 and Ganapati to 26 September 1298'),
        ('cii7_yajvapala', 'Corpus Inscriptionum Indicarum vol. 7, part 3, "Inscriptions of the Chandellas of Jejakabhukti" and "Inscriptions of the Yajvapalas of Narwar" (read at whatisindia.com)', 'https://www.whatisindia.com/inscriptions/corpusinscriptionumindicarum_/vol-iii/part-3/inscriptionsoftheyajvapalas28.html', DATE,
         'Read: the Chandella Viravarman (1247–1286), whose general Mallaya vanquished the lord of Narwar (Dahi grant), and the Yajvapala claim of victory on the Sikata (Valuva) river near Narwar'),
        ('campbell_gujarat', 'J. M. Campbell, History of Gujarat, Gazetteer of the Bombay Presidency vol. 1, part 1 (1896), part II, chapter I, "The Chavadas" (read at gutenberg.org, ebook 54652)', 'https://www.gutenberg.org/ebooks/54652', DATE,
         'Read: no contemporary copperplate names the Chavadas of Anahilavada (the Navsari grant of 738–739 names the Chavotakas); the sources are the later Prabandhachintamani, Vicharasreni, Sukritasankirtana and Ratnamala; Vanaraja installed in 765 (Vicharasreni); the Chavadas "probably were never more than feudatories of the Bhinmal kings"; Mularaja seized the throne c. 942; in the Solanki chapter, Siddharaja took Ujjain and Kumarapala\'s conquests included Sambhar, Malwa and the Konkan, with Hemachandra as his adviser'),
        ('cliopatria', 'Cliopatria v0.21 (Seshat Global History Databank)', 'https://github.com/Seshat-Global-History-Databank/cliopatria', DATE, '')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (places)
for tid, lat, lon, qid, title in [('place.ajayameru', '26.4499', '74.6399', 'Q200049', 'Ajmer'), ('place.anahilavada', '23.85', '72.125', 'Q579702', 'Patan, Gujarat'),
                                  ('place.delhi', '28.61', '77.23', 'Q1353', 'Delhi'), ('place.khajuraho', '24.85', '79.925', 'Q178948', 'Khajuraho'),
                                  ('place.dhar', '22.5972', '75.3042', 'Q617987', 'Dhar'), ('place.mandu', '22.3353', '75.4158', 'Q147886', 'Mandu, Madhya Pradesh')]:
    d.set_term('places', tid, lat=lat, lon=lon, wikidata=qid, source=W, reason=f'coordinates and QID from the English Wikipedia API ({title}; S160)')
d.set_term('places', 'place.tripuri', lat='23.14', lon='79.86', source=W, reason='hand point at Tewar near Jabalpur (the enwiki title "Tewar" is a disambiguation page; S160)')
NEWPLACES = [('place.shakambhari', 'Śākambharī', '沙甘巴利', 'Sambhar', '萨姆巴尔', '26.9103', '75.1858', 'Q1925370', 'First capital of the Chahamanas of Shakambhari by the Sambhar salt lake', '沙甘巴利遮诃曼那之初都，在萨姆巴尔盐湖畔', True),
             ('place.mahoba', 'Mahotsava-nagara', '摩诃俱娑婆城', 'Mahoba', '马霍巴', '25.28', '79.8729', 'Q1814470', 'Later capital of the Chandelas', '昌德拉之后期都城', True),
             ('place.naddula', 'Naḍḍula', '纳杜拉', 'Nadol', '纳多尔', '25.367', '73.45', 'Q6957928', 'Capital of the Chahamanas of Naddula', '纳杜拉遮诃曼那之都', True),
             ('place.javalipura', 'Jāvālipura', '贾瓦利补罗', 'Jalore', '贾洛尔', '25.35', '72.62', 'Q1025468', 'Capital of the Chahamanas of Jalor below the Suvarnagiri (Sonagiri) fort', '贾洛尔遮诃曼那之都，在苏瓦尔纳吉里（索纳吉里）堡下', True),
             ('place.ranastambhapura', 'Raṇastambhapura', '拉纳斯坦巴补罗', 'Ranthambore Fort', '伦滕波尔堡', '26.0203', '76.455', 'Q2724894', 'Hill fort and capital of the Chahamanas of Ranastambhapura', '拉纳斯坦巴补罗遮诃曼那之山堡与都城', True),
             ('place.ratnapura', 'Ratnapura', '拉特纳补罗', 'Ratanpur', '拉坦普尔', '22.288', '82.166', 'Q720204', 'Capital of the Kalachuris of Ratnapura, founded by Ratnadeva I', '拉特纳补罗迦拉丘里之都，罗陀那提婆一世所建', True),
             ('place.nalapura', 'Nalapura', '那罗补罗', 'Narwar', '纳尔瓦尔', '25.32', '77.97', 'Q2317356', 'Hill fort of Narwar, capital of the Yajvapalas', '纳尔瓦尔山堡，亚贾瓦帕拉之都', A6)]
for pid_, en, zh, men, mzh, lat, lon, qid, nen, nzh, use in NEWPLACES:
    if use:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='IND', source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, wikidata=qid)

# ------------------------------------------------------------------ 1. names and polity fields
d.set_polity(SHA, enwiki='Chahamanas of Shakambhari', wikidata='Q24897370', founder_en='Siṃharāja' if A1 else 'Vākpatirāja I', founder_zh='僧诃罗阇' if A1 else '筏钵提罗阇一世', present_day_codes='IND', source=W)
d.set_polity(PRA, name_en='Gurjara-Pratihara dynasty', enwiki='Pratihara dynasty', wikidata='Q5324', founder_en='Nāgabhaṭa I', founder_zh='那伽婆吒一世', present_day_codes='IND', source=W)
d.set_polity(CHA, enwiki='Chandela Empire', wikidata='Q2039087', founder_en='Dhaṅga' if A2 else 'Yaśovarman', founder_zh='丹伽' if A2 else '耶输跋摩', present_day_codes='IND', source=W)
d.set_polity(PAR, enwiki='Paramara dynasty', wikidata='Q7135130', founder_en='Sīyaka II', founder_zh='悉耶迦二世', present_day_codes='IND', source=W)
d.set_polity(CHL, name_zh='乔卢基王朝', enwiki='Chaulukya dynasty', wikidata='Q18211496', founder_en='Mūlarāja', founder_zh='穆拉罗阇', present_day_codes='IND', source=W)
d.set_polity(GAH, enwiki='Gahadavala dynasty', wikidata='Q1147823', founder_en='Candradeva', founder_zh='旃陀罗提婆', present_day_codes='IND', source=W)
d.set_polity(KTR, name_en='Kalachuris of Tripuri', name_zh='特里普里的迦拉丘里', enwiki='Kalachuris of Tripuri', wikidata='Q24883128', founder_en='Yuvarājadeva I', founder_zh='尤瓦罗阇提婆一世', present_day_codes='IND', source=W)
if not A5:
    d.set_polity(VAG, enwiki='Vaghela dynasty', wikidata='Q7908475', founder_en='Vīsaladeva', founder_zh='维沙拉提婆', present_day_codes='IND', source=W)
if not A7:
    d.set_polity(CHV, enwiki='Chavda dynasty', wikidata='Q5088561', founder_en='Vanarāja', founder_zh='伐那罗阇', evidence_tier='B', present_day_codes='IND', source='enwiki;campbell_gujarat')
for pid, en, zh, nen, nzh in [(SHA, 'Chauhans of Ajmer', '阿杰梅尔的乔汉', 'Name after the later capital Ajayameru (Ajmer)', '以后期都城阿阇耶梅鲁（阿杰梅尔）命名'),
                              (PRA, 'Imperial Pratiharas', '帝国普腊蒂哈腊', 'The Pratiharas of Kannauj, as distinct from the branches at Mandor and elsewhere', '曲女城之普腊蒂哈腊，以别于曼多尔等支系'),
                              (CHA, 'Chandela Empire', '昌德拉帝国', 'The enwiki title', '英文维基条目名'),
                              (CHL, 'Solanki dynasty', '索兰基王朝', 'The vernacular name of the dynasty', '王朝之俗称'),
                              (KTR, 'Later Kalachuris', '后卡拉丘里', 'The label used in the data before S160; also called the Kalachuris of Chedi or of Dahala', 'S160以前数据所用之名；亦称车提或达诃罗之迦拉丘里')]:
    d.add_name(pid, 'alternative', en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans of the legacy polities
def sspan(pid, s, e, src, en, zh, cert='probable', sp='circa', ep='circa', no=1):
    d.set_span(pid, no, start=s, end=e, certainty=cert, start_precision=sp, end_precision=ep, source=src,
               note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True)
# Shakambhari
SHB = ('through the wars with the Tomaras, the Chaulukyas and the Paramaras, Bhoja\'s occupation of Shakambhari (c. 1040) and Chamundaraja\'s recovery, Ajayaraja II\'s move of the capital to Ajayameru (Ajmer, c. 1113) and Vigraharaja IV\'s conquest of Delhi and Hansi from the Tomaras (c. 1150s), to the defeat and death of Prithviraja III at the second battle of Tarain (1192). Nominal end: 1194 (Muhammad of Ghor set up Prithviraja\'s son Govindaraja IV as his vassal; Hariraja held part of the kingdom until the Ghurids defeated him in 1194, and Govindaraja founded the line of Ranastambhapura)',
       '经与托马拉、乔卢基与帕拉玛拉之战，博哲占领沙甘巴利（约1040年）与遮文荼罗阇之恢复，阿阇耶罗阇二世迁都阿阇耶梅鲁（阿杰梅尔，约1113年），维格拉哈罗阇四世自托马拉手中征服德里与汉西（1150年代），至第二次塔拉因之战普利色毗罗阇三世战败身死（1192年）。名义终止：1194年（古尔之穆罕默德立普利色毗罗阇之子戈文陀罗阇四世为其藩属；诃利罗阇据王国一部至1194年为古尔军所败，戈文陀罗阇则开创拉纳斯坦巴补罗一系）')
SHT = TIER('A', 'first contemporary record the Harsha stone inscription of Vigraharaja II (973).', '最早同时代记载为维格拉哈罗阇二世之哈尔沙石铭（973年）。')
if A1:
    sspan(SHA, 944, 1192, 'enwiki;ei2_harsha;ei26_bijholi',
          'the Chahamana kingdom of Sapadalaksha, counted from c. 944 (S160 D1 a, R1 a), when Simharaja succeeded his father Vakpatiraja I, defeated the Tomara chief Salavana and took the title Maharajadhiraja (Harsha inscription, EI 2; Bijholi inscription, EI 26), ' + SHB[0] + '. Nominal start: c. 551 (Vasudeva, the first king of the genealogies; the house served the Pratiharas as feudatories from Guvaka I and Durlabharaja I). ' + SHT[0],
          '萨帕达拉克沙之遮诃曼那王国，自约944年起计（S160 D1 a，R1 a），时僧诃罗阇继其父筏钵提罗阇一世，败托马拉首领萨拉瓦那，称王中之王（哈尔沙铭文，《印度碑铭集》第2卷；比约利铭文，第26卷），' + SHB[1] + '。名义起始：约551年（世系所载首王瓦苏提婆；自古瓦迦一世与杜尔拉巴罗阇一世起此家为普腊蒂哈腊之藩臣）。' + SHT[1], cert='disputed')
else:
    sspan(SHA, 917, 1192, 'enwiki;ei2_harsha;ei26_bijholi',
          'the Chahamana kingdom of Sapadalaksha, counted from c. 917 (S160 D1 b, R1 a), when Vakpatiraja I, styled Maharaja, repelled the chief Tantrapala and tried to throw off Pratihara suzerainty (Harsha inscription, EI 2), ' + SHB[0] + '. Nominal start: c. 551 (Vasudeva, the first king of the genealogies; the house served the Pratiharas as feudatories from Guvaka I and Durlabharaja I). ' + SHT[0],
          '萨帕达拉克沙之遮诃曼那王国，自约917年起计（S160 D1 b，R1 a），时号大王之筏钵提罗阇一世击退坦特拉帕拉首领，欲摆脱普腊蒂哈腊之宗主（哈尔沙铭文，《印度碑铭集》第2卷），' + SHB[1] + '。名义起始：约551年（世系所载首王瓦苏提婆；自古瓦迦一世与杜尔拉巴罗阇一世起此家为普腊蒂哈腊之藩臣）。' + SHT[1], cert='disputed')
# Pratiharas
sspan(PRA, 730, 1036, 'enwiki',
      'the Pratihara kingdom, from Nagabhata I, who defeated the Arab army of Sindh (c. 738) and extended his rule from Rajasthan to Malwa, through Vatsaraja\'s wars with the Palas and the Rashtrakutas, Nagabhata II\'s conquest of Kannauj (c. 816), the empire of Mihira Bhoja and Mahendrapala I, Indra III\'s sack of Kannauj (916) and the loss of the feudatories, to the Ghaznavid capture of Kannauj (1018), after which the Chandela Vidyadhara killed Rajyapala and set his son Trilochanapala on the throne; Yashahpala, the last king of Kannauj, died in 1036. The Chandela installation of a prince of the house is investiture, not a gap (S134–S139 reading). ' + TIER('A', 'first contemporary record the Jain Harivamsha Purana (783) and the Kuvalayamala (778), which name Vatsaraja.', '最早同时代记载为耆那教《诃利世系往世书》（783年）与《古瓦拉耶摩罗》（778年），皆称跋蹉罗阇。')[0],
      '普腊蒂哈腊王国，自那伽婆吒一世起——其败信德之阿拉伯军（约738年），统治自拉贾斯坦伸至摩腊婆——经跋蹉罗阇与波罗及罗湿陀罗拘陀之战，那伽婆吒二世征服曲女城（约816年），米希拉·博哲与摩醯因陀罗波罗一世之帝国，因陀罗三世劫曲女城（916年）及诸藩臣之离去，至伽色尼攻取曲女城（1018年），其后昌德拉之维迪亚达拉杀罗阇波罗，立其子三目波罗；曲女城末王耶输波罗卒于1036年。昌德拉立本家王子属授封，不计为中断（S134—S139之读法）。' + TIER('A', '', '最早同时代记载为耆那教《诃利世系往世书》（783年）与《古瓦拉耶摩罗》（778年），皆称跋蹉罗阇。')[1], ep='exact')
# Chandelas
CHB = ('through Vidyadhara\'s wars with Mahmud of Ghazni and his killing of the Pratihara Rajyapala (1019), the Kalachuri occupation of the east under Gangeyadeva and Lakshmikarna, Kirtivarman\'s recovery (1070s), Madanavarman\'s wars with the Kalachuris, Paramaras and Chaulukyas, Prithviraja III\'s sack of Mahoba (1182–1183) and Qutb al-Din Aibak\'s capture of Kalanjara (1203), after which the kings held a reduced kingdom from Ajaigarh and Kalanjara, Hammiravarman (1288–1311) no longer using the imperial title, to Viravarman II (last records c. 1315). Nominal end: 1545 (a minor branch held Kalanjara until Sher Shah\'s siege)',
       '经维迪亚达拉与伽色尼之马哈茂德之战及其杀普腊蒂哈腊之罗阇波罗（1019年），甘盖耶提婆与拉克什米迦尔那时迦拉丘里占领东部，吉帝跋摩之恢复（1070年代），摩陀那跋摩与迦拉丘里、帕拉玛拉及乔卢基之战，普利色毗罗阇三世劫掠马霍巴（1182—1183年），及库特布丁·艾伊拜克攻取迦兰阇罗（1203年），此后诸王据阿杰格尔与迦兰阇罗之缩小王国，哈米拉跋摩（1288—1311年）已不用帝号，至维拉跋摩二世（最后记载约1315年）止。名义终止：1545年（一小支据迦兰阇罗至舍尔沙围城）')
CHT = TIER('A', 'first contemporary record the Khajuraho inscription of 954 (EI 1).', '最早同时代记载为954年之克久拉霍铭文（《印度碑铭集》第1卷）。')
if A2:
    sspan(CHA, 950, 1315, 'enwiki;ei1_khajuraho;ei31_hariraja;ei29_maser',
          'the Chandela kingdom of Jejakabhukti, counted from c. 950 (S160 D2 a, R1 a), the accession of Dhanga, who ruled from Kalanjara to Gwalior and whose later records name no Pratihara overlord (his Khajuraho record of 954 still acknowledges Vinayakapala: EI 1, EI 31), ' + CHB[0] + '. Nominal start: c. 831 (Nannuka, a Pratihara feudatory at Khajuraho; Yashovarman took Kalanjara from the Rashtrakutas c. 950 while acknowledging the Pratiharas, EI 29). ' + CHT[0],
          '耆阇迦菩提之昌德拉王国，自约950年起计（S160 D2 a，R1 a），即丹伽即位之年——其统治自迦兰阇罗至瓜廖尔，后期记载不提普腊蒂哈腊宗主（954年克久拉霍铭文仍承认维那耶迦波罗：《印度碑铭集》第1、31卷）——' + CHB[1] + '。名义起始：约831年（克久拉霍之普腊蒂哈腊藩臣那奴迦；耶输跋摩约950年自罗湿陀罗拘陀取迦兰阇罗，仍承认普腊蒂哈腊，《印度碑铭集》第29卷）。' + CHT[1], cert='disputed')
else:
    sspan(CHA, 925, 1315, 'enwiki;ei1_khajuraho;ei31_hariraja;ei29_maser',
          'the Chandela kingdom of Jejakabhukti, counted from c. 925 (S160 D2 b, R1 a), the accession of Yashovarman, who fought the Chedis, the Malavas and the Gaudas on his own account and took Kalanjara from the Rashtrakutas (c. 950, EI 29) while still acknowledging the Pratiharas, then Dhanga, whose later records name no overlord (EI 1, EI 31), ' + CHB[0] + '. Nominal start: c. 831 (Nannuka, a Pratihara feudatory at Khajuraho). ' + CHT[0],
          '耆阇迦菩提之昌德拉王国，自约925年起计（S160 D2 b，R1 a），即耶输跋摩即位之年——其自与车提、摩腊婆、高达作战，并自罗湿陀罗拘陀取迦兰阇罗（约950年，《印度碑铭集》第29卷），仍承认普腊蒂哈腊——继以后期记载不提宗主之丹伽（《印度碑铭集》第1、31卷），' + CHB[1] + '。名义起始：约831年（克久拉霍之普腊蒂哈腊藩臣那奴迦）。' + CHT[1], cert='disputed')
# Paramaras
PAB = ('through Munja\'s wars and his death at the hands of the Chalukya Tailapa II (c. 995), Sindhuraja\'s recovery, the empire and court of Bhoja (1010–1055), the joint Chaulukya–Kalachuri invasion at his death and the wars of his successors, to the loss of Dhara to Jayasimha Siddharaja (1135–1136) and of Malwa to the usurper Ballala (1143)',
       '经门阇之征战及其死于遮娄其泰拉波二世之手（约995年），信度罗阇之恢复，博哲之帝国与宫廷（1010—1055年），其死时乔卢基—迦拉丘里之联合入侵及其继承者之征战，至达拉失于阇耶僧诃·悉陀罗阇（1135—1136年）及摩腊婆失于篡位者巴拉拉（1143年）')
PAT = TIER('A', 'first contemporary record the Harsola plates of Siyaka (949, EI 19).', '最早同时代记载为悉耶迦之哈尔索拉铜版（949年，《印度碑铭集》第19卷）。')
PAR_REST = ('Vindhyavarman, son of Jayavarman I, defeated the Chaulukya Mularaja II and restored Paramara rule in Malwa (c. 1175); his successors raided Gujarat, fought the Yadavas and the Delhi Sultanate (Iltutmish took Bhilsa and Ujjain, 1233–1235), moved the capital to Mandapadurga (Mandu) and ended with Mahalakadeva, killed by the army of Alauddin Khalji under Ayn al-Mulk Multani (1305). Nominal end: c. 1310 (an Udaipur inscription shows Paramara rule in north-eastern Malwa until 1310)',
            '耆阇跋摩一世之子文提耶跋摩败乔卢基之穆拉罗阇二世，于摩腊婆恢复帕拉玛拉统治（约1175年）；其继承者袭掠古吉拉特，与雅达瓦及德里苏丹国作战（伊勒图特米什取比尔萨与乌贾因，1233—1235年），迁都曼达帕杜尔伽（曼杜），至摩诃罗迦提婆为阿拉丁·卡尔吉之将艾因·穆勒克·穆尔塔尼之军所杀（1305年）而终。名义终止：约1310年（乌代普尔铭文示帕拉玛拉统治于摩腊婆东北延续至1310年）')
if A3:
    PA_SN = ('the Paramara kingdom of Malwa with its capital at Dhara, counted from 972 (S160 D3 a, R1 a), when Siyaka, who appears as a feudatory of the Rashtrakutas in his Harsola plates of 949 (EI 19), defeated Khottiga on the Narmada and sacked Manyakheta (Dhanapala: V.S. 1029), ',
             '摩腊婆之帕拉玛拉王国，都达拉，自972年起计（S160 D3 a，R1 a），时于949年哈尔索拉铜版中作罗湿陀罗拘陀藩臣之悉耶迦（《印度碑铭集》第19卷）于讷尔默达河畔败科提伽，劫掠曼耶凯达（陀那波罗：维克拉马纪元1029年），',
             'Nominal start: c. 948 (Siyaka\'s accession; the earlier kings from Upendra are known only from later genealogies). ', '名义起始：约948年（悉耶迦即位；自乌彭陀罗起之早期诸王仅见于后世世系）。', 'exact')
else:
    PA_SN = ('the Paramara kingdom of Malwa with its capital at Dhara, counted from c. 948 (S160 D3 b, R1 a), the accession of Siyaka, who bears the title Maharajadhirajapati in his Harsola plates of 949 although they name a Rashtrakuta overlord (EI 19), and who sacked the Rashtrakuta capital Manyakheta in 972, ',
             '摩腊婆之帕拉玛拉王国，都达拉，自约948年起计（S160 D3 b，R1 a），即悉耶迦即位之年——其949年哈尔索拉铜版虽称罗湿陀罗拘陀为宗主，仍冠王中之王主之号（《印度碑铭集》第19卷）——972年劫掠罗湿陀罗拘陀都城曼耶凯达，',
             'Nominal start: c. 900 (the earlier kings from Upendra, known only from later genealogies, as Rashtrakuta feudatories). ', '名义起始：约900年（自乌彭陀罗起之早期诸王仅见于后世世系，为罗湿陀罗拘陀藩臣）。', 'circa')
DEPN = ('After a dependency gap (1143–1175: the usurpation of Ballala and the Chaulukya conquest of Malwa under Kumarapala), ' + PAR_REST[0] + '. During the gap Malwa was a Chaulukya province, but a branch of the house styled Mahakumara (Lakshmivarman, Harishchandra) kept eastern Malwa around Bhopal and Vidisha, and the same house returned under its own name (S160 D4 a: a dependency gap with self-government kept, as S130).',
        '经依附中断（1143—1175年：巴拉拉篡位及鸠摩罗波罗时乔卢基征服摩腊婆）后，' + PAR_REST[1] + '。中断期间摩腊婆为乔卢基行省，然本家一支号摩诃鸠摩罗（拉克什米跋摩、诃利旃陀罗）仍据博帕尔与毗底沙一带之东摩腊婆，同一王族以本名复归（S160 D4 a：保有自治之依附中断，同S130）。')
if A4:
    sspan(PAR, PA_S, 1305, 'enwiki;ei19_harsola', PA_SN[0] + PAB[0] + '. ' + PA_SN[2] + PAT[0], PA_SN[1] + PAB[1] + '。' + PA_SN[3] + PAT[1], sp=PA_SN[4], ep='exact', cert='disputed')
    d.add_gap(PAR, last_year=1143, resume_year=1175, source='enwiki', reason_en='Ballala\'s usurpation and the Chaulukya conquest of Malwa (S160 D4 a)', reason_zh='巴拉拉篡位及乔卢基征服摩腊婆',
              note_en=DEPN[0], note_zh=DEPN[1])
    d.set_span(PAR, 2, start_precision='circa', end_precision='exact', certainty='probable', source='enwiki')
    PAR2 = PAR
else:
    sspan(PAR, PA_S, 1143, 'enwiki;ei19_harsola', PA_SN[0] + PAB[0] + '. The Paramara restoration of c. 1175 is a separate polity (S160 D4 b: more than 25 years later). ' + PA_SN[2] + PAT[0],
          PA_SN[1] + PAB[1] + '。约1175年之帕拉玛拉复兴另立为政权（S160 D4 b：逾二十五年之后）。' + PA_SN[3] + PAT[1], sp=PA_SN[4], ep='circa', cert='disputed')
    PAR2 = None   # added below
# Chaulukyas (and Vaghelas)
CHLT = TIER('A', 'first contemporary record the Kadi grant of Mularaja (987).', '最早同时代记载为穆拉罗阇之卡迪铜版（987年）。')
CHLB = ('the Chaulukya (Solanki) kingdom of Gujarat with its capital at Anahilavada (Patan), from Mularaja, who supplanted the last Chavda ruler Samantasimha (c. 941), through the wars with the Paramaras, the Chahamanas and the Lata Chalukyas, Mahmud of Ghazni\'s raid on Somnath (1025–1026), Jayasimha Siddharaja\'s conquest of Malwa (1135–1136), the empire of Kumarapala, the defeat of Muhammad of Ghor at Kasahrada (1178) and Qutb al-Din Aibak\'s sack of Anahilavada (1197), to Bhima II, under whom the Vaghela generals Lavanaprasada and Viradhavala took regal titles while acknowledging him',
        '古吉拉特之乔卢基（索兰基）王国，都阿纳希拉瓦达（帕坦），自穆拉罗阇取代查夫达末王萨曼塔僧诃（约941年）起，经与帕拉玛拉、遮诃曼那及罗吒遮娄其之战，伽色尼之马哈茂德袭掠索姆纳特（1025—1026年），阇耶僧诃·悉陀罗阇征服摩腊婆（1135—1136年），鸠摩罗波罗之帝国，于卡萨赫拉达败古尔之穆罕默德（1178年）及库特布丁·艾伊拜克劫掠阿纳希拉瓦达（1197年），至毗摩二世——其时瓦格拉将领拉瓦纳普罗萨达与维罗达瓦拉称王号而仍奉之为主')
VAGB = ('Visaladeva, of the Vaghela branch that called itself Chaulukya, took the throne of the same kingdom (c. 1244) and ruled from Anahilavada and Dholka until Karna II lost Gujarat to the Delhi Sultanate (1304)',
        '自称乔卢基之瓦格拉支系之维沙拉提婆继承同一王国之王位（约1244年），以阿纳希拉瓦达与多尔卡为都，至迦尔那二世为德里苏丹国夺去古吉拉特（1304年）止')
if A5:   # the Chaulukya span ends where the Vaghela span begins; merged and joined in section 3
    sspan(CHL, 941, 1244, 'enwiki;campbell_gujarat', CHLB[0] + '.', CHLB[1] + '。', cert='probable')
    d.set_span(VAG, 1, start=1244, end=1304, start_precision='circa', end_precision='exact', certainty='probable', source=W, note_en='', note_zh='', drop_phases=True)
else:
    sspan(CHL, 941, 1244, 'enwiki;campbell_gujarat', CHLB[0] + ', and Tribhuvanapala, last of the line (1244). The Vaghelas are stored as a separate polity (S160 D5 b). ' + CHLT[0],
          CHLB[1] + '，及本系末王三界护（1244年）。瓦格拉另立为政权（S160 D5 b）。' + CHLT[1], cert='probable')
    sspan(VAG, 1244, 1304, 'enwiki', VAGB[0] + ' (S160 D5 b). ' + TIER('A', 'first contemporary record the Khambhat inscription of Visaladeva.', '最早同时代记载为维沙拉提婆之坎巴特铭文。')[0],
          VAGB[1] + '（S160 D5 b）。' + TIER('A', '', '最早同时代记载为维沙拉提婆之坎巴特铭文。')[1], sp='circa', ep='exact')
# Gahadavalas
sspan(GAH, 1089, 1197, 'enwiki',
      'the Gahadavala kingdom of Varanasi and Kannauj, from Chandradeva, who took the Varanasi country from the Kalachuris (before 1089), through Govindachandra\'s wars with the Kalachuris, the Palas and the Ghaznavids, to Jayachandra\'s defeat and death at Chandawar (1194) and the last record of Harishchandra (1197). Nominal end: 1237 (Adakkamalla of the Gahadavala family in Nagod; Iltutmish defeated the house at Chandawar). ' + TIER('A', 'first contemporary record the Chandravati plates of Chandradeva (1090).', '最早同时代记载为旃陀罗提婆之旃陀罗瓦提铜版（1090年）。')[0],
      '瓦拉纳西与曲女城之伽哈达瓦拉王国，自旃陀罗提婆自迦拉丘里取瓦拉纳西一带（1089年以前）起，经戈文陀旃陀罗与迦拉丘里、波罗及伽色尼之战，至阇耶旃陀罗于钱达瓦尔战败身死（1194年）及诃利旃陀罗之最后铭文（1197年）止。名义终止：1237年（纳戈德之伽哈达瓦拉家族之阿达卡摩罗；伊勒图特米什于钱达瓦尔败此家）。' + TIER('A', '', '最早同时代记载为旃陀罗提婆之旃陀罗瓦提铜版（1090年）。')[1], ep='circa')
# Kalachuris of Tripuri
sspan(KTR, 915, 1212, 'enwiki;cii4_mirashi',
      'the Kalachuri kingdom of Dahala (Chedi) with its capital at Tripuri, counted from c. 915 (R1 a), the accession of Yuvarajadeva I, who raided Gauda, Lata, Kashmir and Kalinga on his own account and fought the Rashtrakuta prince Krishna III (CII 4), through Gangeyadeva\'s imperial titles (1030s), Lakshmikarna\'s wars from Bengal to Gujarat, the loss of Varanasi to the Gahadavalas and of Dakshina Kosala to the Ratnapura branch, to Trailokyamalla (last record 1212). Nominal start: c. 675 (Vamaraja and the early kings of the genealogies, feudatories of the Rashtrakutas and then of the Pratiharas under Kokalla I). ' + TIER('A', 'first contemporary record the inscriptions of Yuvarajadeva I and the Karhad plates of Krishna III (958).', '最早同时代记载为尤瓦罗阇提婆一世之铭文及克里希纳三世之卡拉德铜版（958年）。')[0],
      '达诃罗（车提）之迦拉丘里王国，都特里普里，自约915年起计（R1 a），即尤瓦罗阇提婆一世即位之年——其自袭高达、罗吒、克什米尔与羯陵伽，并与罗湿陀罗拘陀王子克里希纳三世交战（《印度铭文集成》第4卷）——经甘盖耶提婆称帝号（1030年代），拉克什米迦尔那自孟加拉至古吉拉特之征战，瓦拉纳西失于伽哈达瓦拉、南憍萨罗失于拉特纳补罗支系，至三界摩罗（最后记载1212年）止。名义起始：约675年（伐摩罗阇及世系所载早期诸王，先为罗湿陀罗拘陀、后于俱迦拉一世时为普腊蒂哈腊之藩臣）。' + TIER('A', '', '最早同时代记载为尤瓦罗阇提婆一世之铭文及克里希纳三世之卡拉德铜版（958年）。')[1], cert='disputed')
# Chavdas
if not A7:
    sspan(CHV, 765, 941, 'enwiki;campbell_gujarat',
          'the Chavda kingdom of Anahilavada, counted from c. 765 (S160 D7 b), when Vanaraja was installed in the newly founded city (Vicharasreni; Campbell), to the seizure of the throne from Samantasimha by his nephew Mularaja (c. 941). Traditional (nominal) start: c. 696 (Jayashekhara of Panchasar in the Ratnamala). ' + TIER('B', 'no contemporary record names the kings of Anahilavada (the Navsari grant of 738–739 names the Chavotakas); the dynasty is known from chronicles of the Chaulukya period (Campbell).', '无同时代记载提及阿纳希拉瓦达诸王（738—739年纳夫萨里铜版仅提及查沃塔卡）；王朝见于乔卢基时期之编年（坎贝尔）。')[0],
          '阿纳希拉瓦达之查夫达王国，自约765年起计（S160 D7 b），时伐那罗阇于新建之城即位（《思辨系列》；坎贝尔），至其外甥穆拉罗阇自萨曼塔僧诃手中夺位（约941年）止。传统（名义）起始：约696年（《宝鬘》所载潘查萨尔之阇耶塞卡拉）。' + TIER('B', '', '无同时代记载提及阿纳希拉瓦达诸王（738—739年纳夫萨里铜版仅提及查沃塔卡）；王朝见于乔卢基时期之编年（坎贝尔）。')[1], cert='disputed')

# ------------------------------------------------------------------ 3. merges, removals and adds
ADDS = {}
if A5:
    d.merge(CHL, VAG, reason_en='S3-G04-B8 (S160 D5 a): the Vaghela accession is an internal takeover by a branch of the house (R2 v1.11); the Vaghelas called themselves Chaulukyas and ruled the same kingdom',
            reason_zh='S3-G04-B8（S160 D5 a）：瓦格拉即位为本家支系之内部夺权（R2 v1.11）；瓦格拉自称乔卢基，统治同一王国', source=W)
    d.join_spans(CHL, source=W, reason='Vaghela phase joined to the Chaulukya span (S160 D5 a)')
    sp_ = d.spans(CHL)[0]
    sp_['note_en'] = TAG[0] + CHLB[0] + '; then ' + VAGB[0] + '. The Vaghela accession is an internal takeover by a branch of the house and stored as a phase (S160 D5 a, R2 v1.11). ' + CHLT[0]
    sp_['note_zh'] = TAG[1] + CHLB[1] + '；继而' + VAGB[1] + '。瓦格拉即位为本家支系之内部夺权，记为阶段（S160 D5 a，R2 v1.11）。' + CHLT[1]
    sp_['start'], sp_['start_precision'], sp_['end_precision'], sp_['certainty'], sp_['source'] = '941', 'circa', 'exact', 'probable', 'enwiki;campbell_gujarat'
    d.add_name(CHL, 'alternative', 'Vaghela dynasty', '瓦格拉王朝', start=1244, end=1304, source=W,
               note_en='The Vaghela branch on the throne, 1244–1304 (stored as a separate polity before S160)', note_zh='瓦格拉支系在位，1244—1304年（S160以前另立为政权）')
if A7:
    d.remove_polity(CHV, reason_en='S3-G04-B8 (S160 D7 a): no contemporary record names the Chavda kings of Anahilavada, and the Chavdas were feudatories of the Bhinmal kings and the Pratiharas (EI 19; Campbell); recorded i5_v3',
                    reason_zh='S3-G04-B8（S160 D7 a）：无同时代记载提及阿纳希拉瓦达之查夫达诸王，且查夫达为宾马尔诸王及普腊蒂哈腊之藩臣（《印度碑铭集》第19卷；坎贝尔）；记为i5_v3', source='enwiki;ei19_harsola;campbell_gujarat')

def ADD(key, en, zh, s, e, cc, src, wiki, qid, founder, nen, nzh, phases, tier='A', reason='added', cert='disputed', sp='circa', ep='circa'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=[{'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
                               'note_en': TAG[0] + nen, 'note_zh': TAG[1] + nzh}],
                       phases=phases, ratings={}, source=src, reason_en='S3-G04-B8 (S160): ' + reason)
    ADDS[key] = pid
    return pid
TOM = ADD('TOM', 'Tomaras of Delhi', '德里的托马拉王朝', 950, 1155, 'IND', 'enwiki;ei26_bijholi', 'Tomaras of Delhi', 'Q12432642', ('', ''),
          'the Tomara kingdom of Dhillika (Delhi) and Hariyanaka (Haryana), counted from c. 950 (R1 a), when the Tomaras, feudatories of the Pratiharas in the Pehowa inscription of Mahendrapala I, ruled a principality of their own and fought the Chahamanas (Simharaja defeated the Tomara chief Salavana: EI 26), through Mahipala\'s recovery of Hansi and Thanesar from the Ghaznavids (1043) and Anangapala\'s foundation of the Lal Kot citadel (1052, the iron pillar inscription), to the conquest of Delhi and Hansi by the Chahamana Vigraharaja IV (c. 1155). Nominal start: c. 900 (Jaula and Gogga as Pratihara feudatories; the Chahamana Chandana killed the Tomara Rudrena). ' + TIER('A', 'first contemporary record the Harsha inscription of the Chahamanas (973), which names the Tomara chief Salavana.', '最早同时代记载为遮诃曼那之哈尔沙铭文（973年），提及托马拉首领萨拉瓦那。')[0],
          '德利卡（德里）与诃利耶那迦（哈里亚纳）之托马拉王国，自约950年起计（R1 a），时于摩醯因陀罗波罗一世之佩霍瓦铭文中为普腊蒂哈腊藩臣之托马拉自有一国，与遮诃曼那交战（僧诃罗阇败托马拉首领萨拉瓦那：《印度碑铭集》第26卷），经摩醯波罗自伽色尼手中收复汉西与塔内瑟尔（1043年）及阿南伽波罗建拉尔科特内城（1052年，铁柱铭文），至遮诃曼那之维格拉哈罗阇四世征服德里与汉西（约1155年）止。名义起始：约900年（普腊蒂哈腊藩臣焦拉与戈加；遮诃曼那之旃陀那杀托马拉之鲁德雷那）。' + TIER('A', '', '最早同时代记载为遮诃曼那之哈尔沙铭文（973年），提及托马拉首领萨拉瓦那。')[1],
          [P(950, 1043, 'Tomara chiefs of Haryana', '哈里亚纳之托马拉首领', 'From the end of Pratihara overlordship (c. 950): the wars with the Chahamanas of Shakambhari and the Ghaznavid raids, until Mahipala\'s recovery of Hansi and Thanesar (1043).',
             '自普腊蒂哈腊宗主地位终结（约950年）起：与沙甘巴利遮诃曼那之战及伽色尼之袭掠，至摩醯波罗收复汉西与塔内瑟尔（1043年）止。'),
           P(1043, 1155, 'Mahipala to Anangapala III', '摩醯波罗至阿南伽波罗三世', 'From Mahipala\'s recovery of Hansi and Thanesar (1043): the Lal Kot citadel and the iron pillar at Delhi (1052), the horseman-and-bull coinage and the Chahamana invasions under Arnoraja, until Vigraharaja IV took Delhi (c. 1155).',
             '自摩醯波罗收复汉西与塔内瑟尔（1043年）起：德里之拉尔科特内城与铁柱（1052年），骑士与牛钱币，及阿尔诺罗阇时遮诃曼那之入侵，至维格拉哈罗阇四世取德里（约1155年）止。')],
          reason='added (S151 C083)')
NAD = ADD('NAD', 'Chahamanas of Naddula', '纳杜拉的遮诃曼那', 950, 1145, 'IND', 'enwiki;ei9_naddula', 'Chahamanas of Naddula', 'Q24897480', ('Lakṣmaṇa', '罗什曼那'),
          'the Chahamana kingdom of Naddula (Nadol) in Marwar, from Lakshmana, a younger son of Vakpatiraja I of Shakambhari, who carved out a principality at Naddula (c. 950; EI 9), through the wars of his successors with the Paramaras of Arbuda and Malwa, Anahilla\'s victories over the Chaulukya Bhima I, the Paramara general Sadha and the Turks (c. 1024–1055) and Jojalladeva\'s occupation of Anahilavada, to the dynastic feud in which Asharaja, dethroned by Ratnapala (c. 1119), became a vassal of Jayasimha Siddharaja and his son Katukaraja took Naddula with Chaulukya help (c. 1145). Nominal end: 1197 (Alhana, Kelhana and Jayatasimha ruled as Chaulukya feudatories until Qutb al-Din Aibak took Naddula; I5 V3). ' + TIER('A', 'first contemporary record the Hastikundi (Bijapur) inscription of Dhavala (997), which names Mahindu.', '最早同时代记载为达瓦拉之哈斯蒂昆迪（比贾布尔）铭文（997年），提及摩欣度。')[0],
          '马尔瓦尔之纳杜拉（纳多尔）遮诃曼那王国，自沙甘巴利之筏钵提罗阇一世幼子罗什曼那于纳杜拉自立（约950年；《印度碑铭集》第9卷）起，经其继承者与阿尔布达及摩腊婆之帕拉玛拉之战，阿纳希拉胜乔卢基之毗摩一世、帕拉玛拉将领萨达与突厥人（约1024—1055年）及乔加拉提婆占领阿纳希拉瓦达，至王族内争——阿沙罗阇为罗陀那波罗所废（约1119年）后为阇耶僧诃·悉陀罗阇之藩臣，其子迦图迦罗阇借乔卢基之助取纳杜拉（约1145年）——止。名义终止：1197年（阿兰那、克兰那与阇耶多僧诃为乔卢基藩臣，至库特布丁·艾伊拜克取纳杜拉；I5 V3）。' + TIER('A', '', '最早同时代记载为达瓦拉之哈斯蒂昆迪（比贾布尔）铭文（997年），提及摩欣度。')[1],
          [P(950, 1024, 'Lakshmana to Ahila', '罗什曼那至阿希拉', 'From Lakshmana\'s foundation of the principality at Naddula (c. 950): the wars with the Paramaras of Arbuda and Munja, until the accession of Anahilla (c. 1024).',
             '自罗什曼那于纳杜拉立国（约950年）起：与阿尔布达之帕拉玛拉及门阇之战，至阿纳希拉即位（约1024年）止。'),
           P(1024, 1145, 'Anahilla to Rayapala', '阿纳希拉至罗耶波罗', 'From the accession of Anahilla (c. 1024): the victories over Bhima I and the Paramara general Sadha, the wars with Karna of Gujarat and Jojalladeva\'s raid on Anahilavada, until Katukaraja took Naddula with Chaulukya help (c. 1145).',
             '自阿纳希拉即位（约1024年）起：胜毗摩一世与帕拉玛拉将领萨达，与古吉拉特之迦尔那交战及乔加拉提婆袭阿纳希拉瓦达，至迦图迦罗阇借乔卢基之助取纳杜拉（约1145年）止。')],
          reason='added (S151 C088)')
JAL = ADD('JAL', 'Chahamanas of Jalor', '贾洛尔的遮诃曼那', 1205, 1311, 'IND', 'enwiki', 'Chahamanas of Jalor', 'Q24896841', ('Udayasiṃha', '优陀耶僧诃'),
          'the Chahamana (Songara) kingdom of Javalipura (Jalor), counted from c. 1205 (R1 a), when Udayasimha, of the line of Kirtipala, a Chaulukya feudatory, took Naddula from the Delhi forces, conquered Mandor and Barmer, led a confederacy that forced the Chaulukya general Lavanaprasada to a treaty and turned back Iltutmish from Marwar, through Chachigadeva and Samantasimha, to Kanhadadeva, killed when Alauddin Khalji took Jalor (1311). Nominal start: c. 1160 (Kirtipala\'s fief of twelve villages from Naddula, as a Chaulukya feudatory). ' + TIER('A', 'first contemporary record the inscriptions of Udayasimha (from 1205).', '最早同时代记载为优陀耶僧诃之铭文（1205年起）。')[0],
          '贾瓦利补罗（贾洛尔）之遮诃曼那（松加拉）王国，自约1205年起计（R1 a），时乔卢基藩臣吉帝波罗一系之优陀耶僧诃自德里军手中取纳杜拉，征服曼多尔与巴尔梅尔，领联盟迫乔卢基将领拉瓦纳普罗萨达订约，并逐伊勒图特米什出马尔瓦尔，经遮吉伽提婆与萨曼塔僧诃，至阿拉丁·卡尔吉取贾洛尔时被杀之甘哈达提婆（1311年）止。名义起始：约1160年（吉帝波罗受纳杜拉十二村之封地，为乔卢基藩臣）。' + TIER('A', '', '最早同时代记载为优陀耶僧诃之铭文（1205年起）。')[1],
          [P(1205, 1257, 'Reign of Udayasimha', '优陀耶僧诃时期', 'From Udayasimha\'s capture of Naddula (c. 1205): the conquest of Mandor and Barmer, the confederacy against the Chaulukyas and the repulse of Iltutmish, until his death (1257).',
             '自优陀耶僧诃取纳杜拉（约1205年）起：征服曼多尔与巴尔梅尔，结盟抗乔卢基，击退伊勒图特米什，至其卒（1257年）止。'),
           P(1257, 1311, 'Chachigadeva to Kanhadadeva', '遮吉伽提婆至甘哈达提婆', 'From the accession of Chachigadeva (1257): the Delhi attacks on Samantasimha, repulsed with Vaghela help, and the siege of Jalor, until Alauddin Khalji took the fort (1311).',
             '自遮吉伽提婆即位（1257年）起：德里攻萨曼塔僧诃，借瓦格拉之助击退，及贾洛尔之围，至阿拉丁·卡尔吉取其堡（1311年）止。')],
          reason='added (S151 C089)', ep='exact')
RAN = ADD('RAN', 'Chahamanas of Ranastambhapura', '拉纳斯坦巴补罗的遮诃曼那', 1236, 1301, 'IND', 'enwiki', 'Chahamanas of Ranastambhapura', 'Q25341528', ('Vāgbhaṭa', '筏婆吒'),
          'the Chahamana kingdom of Ranastambhapura (Ranthambore), counted from c. 1236 (R1 a), when Vagbhata recaptured the fort taken by Iltutmish in 1226 and held it against the Delhi Sultanate (1248, 1253), through Hammira, who raided Malwa, Mewar and Abu and repulsed Jalal al-Din Khalji, to Alauddin Khalji\'s siege of Ranthambore (1301). Nominal start: 1192 (Govindaraja, son of Prithviraja III, set up as a Ghurid vassal; Balhana was a vassal of Iltutmish in 1215 and later independent until the Delhi capture of 1226). ' + TIER('A', 'first contemporary record the account of Vagbhata\'s resistance in the Tabaqat-i Nasiri of Minhaj al-Siraj (1260).', '最早同时代记载为明哈吉《纳西尔史话》（1260年）所记筏婆吒之抵抗。')[0],
          '拉纳斯坦巴补罗（伦滕波尔）之遮诃曼那王国，自约1236年起计（R1 a），时筏婆吒收复1226年为伊勒图特米什所取之堡，并据之抗德里苏丹国（1248、1253年），经袭掠摩腊婆、梅瓦尔与阿布并击退贾拉勒丁·卡尔吉之哈米拉，至阿拉丁·卡尔吉围伦滕波尔（1301年）止。名义起始：1192年（普利色毗罗阇三世之子戈文陀罗阇立为古尔藩属；巴尔哈那1215年为伊勒图特米什藩属，后独立至1226年德里攻取）。' + TIER('A', '', '最早同时代记载为明哈吉《纳西尔史话》（1260年）所记筏婆吒之抵抗。')[1],
          [P(1236, 1283, 'Vagbhata to Jaitrasimha', '筏婆吒至阇伊多罗僧诃', 'From Vagbhata\'s recapture of Ranthambore (c. 1236): the defence against the Delhi Sultanate in 1248 and 1253, until the accession of Hammira (c. 1283).',
             '自筏婆吒收复伦滕波尔（约1236年）起：1248年与1253年抗御德里苏丹国，至哈米拉即位（约1283年）止。'),
           P(1283, 1301, 'Reign of Hammira', '哈米拉时期', 'Short phase: the reign of Hammira, the period of the Hammira Mahakavya. From his accession (c. 1283): raids on Malwa, Mewar and Abu and the repulse of Jalal al-Din Khalji, until the siege of Ranthambore (1301).',
             '短阶段：哈米拉时期，即《哈米拉大诗》所述时期。自其即位（约1283年）起：袭掠摩腊婆、梅瓦尔与阿布，击退贾拉勒丁·卡尔吉，至伦滕波尔之围（1301年）止。')],
          reason='added (S151 C090)', ep='exact')
RAT = ADD('RAT', 'Kalachuris of Ratnapura', '拉特纳补罗的迦拉丘里', 1110, 1225, 'IND', 'enwiki;cii4_mirashi', 'Kalachuris of Ratnapura', 'Q28065106', ('Jājalladeva I', '阇阇罗提婆一世'),
          'the Kalachuri (Haihaya) kingdom of Dakshina Kosala with its capital at Ratnapura (Ratanpur), counted from c. 1110 (R1 a), when Jajalladeva I repudiated the subjection of his house to the Kalachuris of Tripuri, struck gold and copper coins in his own name and deposed the king of Utkala (before 1113; CII 4), through Ratnadeva II, who routed the army of Gayakarna of Tripuri and defeated Anantavarman Chodaganga (c. 1130), and Prithvideva II, to Pratapamalla (last records c. 1225). Nominal start: c. 1000 (Kalingaraja, who took Dakshina Kosala from the Somavamshis as a Tripuri feudatory). Nominal end: 1758 (the later Haihaya kings of Ratanpur, attested again from Vahara (1494, 1513) and under Maratha suzerainty from 1740, are not shown to continue this polity; screened later). ' + TIER('A', 'first contemporary record the coins and inscriptions of Jajalladeva I (Ratanpur inscription, K. 866 = 1114).', '最早同时代记载为阇阇罗提婆一世之钱币与铭文（拉坦普尔铭文，迦拉丘里纪元866年=1114年）。')[0],
          '南憍萨罗之迦拉丘里（海哈亚）王国，都拉特纳补罗（拉坦普尔），自约1110年起计（R1 a），时阇阇罗提婆一世否认其家对特里普里迦拉丘里之臣属，以己名铸金铜钱，并废乌特卡拉之王（1113年以前；《印度铭文集成》第4卷），经击溃特里普里迦耶迦尔那之军并败阿难多跋摩·遮陀伽伽之罗陀那提婆二世（约1130年）及普利提毗提婆二世，至波罗多波摩罗（最后记载约1225年）止。名义起始：约1000年（羯陵伽罗阇以特里普里藩臣身份自苏摩婆姆希取南憍萨罗）。名义终止：1758年（拉坦普尔后期海哈亚诸王自伐诃罗（1494、1513年）复见于记载，1740年起受马拉塔宗主，未证其延续本政权；待日后筛查）。' + TIER('A', '', '最早同时代记载为阇阇罗提婆一世之钱币与铭文（拉坦普尔铭文，迦拉丘里纪元866年=1114年）。')[1],
          [P(1110, 1165, 'Jajalladeva I to Prithvideva II', '阇阇罗提婆一世至普利提毗提婆二世', 'From Jajalladeva I\'s break with Tripuri (c. 1110): the gold coinage, Ratnadeva II\'s victories over Gayakarna and Chodaganga and the many records of Prithvideva II, until the accession of Jajalladeva II (c. 1165).',
             '自阇阇罗提婆一世与特里普里决裂（约1110年）起：金币，罗陀那提婆二世胜迦耶迦尔那与遮陀伽伽，及普利提毗提婆二世之众多铭文，至阇阇罗提婆二世即位（约1165年）止。'),
           P(1165, 1225, 'Jajalladeva II to Pratapamalla', '阇阇罗提婆二世至波罗多波摩罗', 'From the accession of Jajalladeva II (c. 1165): a troubled reign, Ratnadeva III and the wars with the Eastern Gangas over Kosala, until the last records of Pratapamalla (c. 1225).',
             '自阇阇罗提婆二世即位（约1165年）起：多难之治，罗陀那提婆三世及与东恒伽争憍萨罗之战，至波罗多波摩罗之最后记载（约1225年）止。')],
          reason='added (S151 C087)')
YAJ = None
if A6:
    YAJ = ADD('YAJ', 'Yajvapala dynasty', '亚贾瓦帕拉王朝', 1235, 1298, 'IND', 'enwiki;ei31_yajvapala;cii7_yajvapala', 'Yajvapala dynasty', 'Q28171797', ('Cāhaḍadeva', '遮诃陀提婆'),
              'the Yajvapala (Jajapella) kingdom of Nalapura (Narwar), counted from c. 1235 (S160 D6 a, R1 a), when Chahadadeva, who had taken the fort of Narwar, ambushed the army of Iltutmish\'s governor Nusrat al-Din Taisi returning from the Chandela country (Minhaj) and issued coins in his own name (from 1237), through his defence of Narwar against Balban (1251), Asalladeva and Gopala, who claimed a victory over the Chandela Viravarman on the Valuva (1281; the Chandela Dahi grant claims the opposite, CII 7), to Ganapati, whose last record is dated 26 September 1298 (EI 31). Nominal end: c. 1300 (the kingdom probably fell to Alauddin Khalji). ' + TIER('A', 'first contemporary record the coins of Chahadadeva dated in Vikrama years (from 1237) and Minhaj al-Siraj\'s Tabaqat-i Nasiri.', '最早同时代记载为遮诃陀提婆以维克拉马纪年之钱币（1237年起）及明哈吉《纳西尔史话》。')[0],
              '那罗补罗（纳尔瓦尔）之亚贾瓦帕拉（贾贾佩拉）王国，自约1235年起计（S160 D6 a，R1 a），时已取纳尔瓦尔堡之遮诃陀提婆伏击伊勒图特米什之总督努斯拉特丁·泰西自昌德拉国回师之军（明哈吉），并以己名铸钱（1237年起），经其于纳尔瓦尔抗巴尔班（1251年），阿萨罗提婆与瞿波罗——后者称于瓦卢瓦河胜昌德拉之维拉跋摩（1281年；昌德拉之达希铜版所言相反，《印度铭文集成》第7卷）——至最后铭文日期为1298年9月26日之迦那钵底（《印度碑铭集》第31卷）止。名义终止：约1300年（王国或亡于阿拉丁·卡尔吉）。' + TIER('A', '', '最早同时代记载为遮诃陀提婆以维克拉马纪年之钱币（1237年起）及明哈吉《纳西尔史话》。')[1],
              [P(1235, 1298, 'Yajvapala kings of Narwar', '纳尔瓦尔之亚贾瓦帕拉诸王', 'The whole polity: from Chahadadeva\'s ambush of the Delhi army (c. 1235): the defence of Narwar against Balban (1251) and the wars with the Chandelas, until the last record of Ganapati (1298).',
                 '政权全期：自遮诃陀提婆伏击德里军（约1235年）起：于纳尔瓦尔抗巴尔班（1251年）及与昌德拉之战，至迦那钵底之最后铭文（1298年）止。')],
              reason='added (S151 C091 test, S160 D6 a)', ep='exact')
if not A4:
    PAR2 = ADD('PAR2', 'Paramara kingdom of Malwa', '摩腊婆帕拉玛拉王国', 1175, 1305, 'IND', 'enwiki', 'Paramara dynasty', '', ('Vindhyavarman', '文提耶跋摩'),
               'the restored Paramara kingdom of Malwa, counted from c. 1175 (S160 D4 b: a restoration after more than 25 years is a new polity, S130), when ' + PAR_REST[0][0].lower() + PAR_REST[0][1:] + '. ' + TIER('A', 'first contemporary record the inscriptions of Vindhyavarman\'s successors (Piplianagar plates of Arjunavarman, 1211).', '最早同时代记载为文提耶跋摩继承者之铭文（阿周那跋摩之皮普利亚纳加尔铜版，1211年）。')[0],
               '复兴之摩腊婆帕拉玛拉王国，自约1175年起计（S160 D4 b：逾二十五年之复兴为新政权，S130），时' + PAR_REST[1] + '。' + TIER('A', '', '最早同时代记载为文提耶跋摩继承者之铭文（阿周那跋摩之皮普利亚纳加尔铜版，1211年）。')[1],
               [P(1175, 1235, 'Vindhyavarman to Devapala', '文提耶跋摩至天护', 'x', 'x'), P(1235, 1305, 'Jaitugideva to Mahalakadeva', '阇伊图吉提婆至摩诃罗迦提婆', 'x', 'x')],
               reason='Paramara restoration counted as a new polity (S160 D4 b)', ep='exact', cert='probable')
    d.add_lineage('Paramaras of Malwa', '摩腊婆帕拉玛拉', [PAR, PAR2], source=W, note_en='The Paramara kingdom before and after the Chaulukya conquest of Malwa (1143–1175; S160 D4 b)', note_zh='乔卢基征服摩腊婆（1143—1175年）前后之帕拉玛拉王国（S160 D4 b）')
ADD_IDS = [v for v in ADDS.values() if v]
BATCH = LEGACY + ADD_IDS

# ------------------------------------------------------------------ 4. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = le('C', 'ordinary for the region.', '本地区一般水平。')
T_LE = le('C', 'standard technology of the time.', '当时通行技术。')
AGR = le('C', 'agrarian kingdom.', '农业王国。')
KG = le('C', 'hereditary kings with feudatory chiefs (samantas).', '世袭国王与藩臣首领（萨曼塔）。')
SAMANTA = g('B', 'Graded feudatory hierarchy and land-grant administration.', '分级藩臣体系与赐地行政。')
NAGARA = g('B', 'Large stone temples in the Nagara manner.', '那伽罗式大型石构神庙。')
POPN = ('Population: estimate from an assumed density (order of magnitude; every credible value gives the same grade, D11).', '人口：按假定密度估计（数量级；一切可信数值所得等级相同，D11）。')
def J(a, y, nen, nzh, p):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + POPN[0], '面积：' + nzh + '（推算；数量级）。' + POPN[1])
def G(a, y, snap, p, ent, extra=('', '')):
    return (a, y, 'gis', 'cliopatria', 'disputed', p, y, 'estimate', W, 'disputed', f'Area: Cliopatria {ent} polygon {snap}, {a} thousand km².{extra[0]} ' + POPN[0], f'面积：Cliopatria {ent} {snap}多边形，{a}千平方公里。{extra[1]}' + POPN[1])
SPEC = {}
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)

# --- Chahamanas of Shakambhari
SPEC[SHA] = [
    X3(SH_S, 1040, 'Simharaja to Vakpatiraja II' if A1 else 'Vakpatiraja I to Vakpatiraja II', '僧诃罗阇至筏钵提罗阇二世' if A1 else '筏钵提罗阇一世至筏钵提罗阇二世',
       ('From Simharaja\'s accession and his victory over the Tomara chief Salavana (c. 944): ' if A1 else 'From Vakpatiraja I\'s break with Pratihara overlordship (c. 917): ') + 'the Harsha temple, the wars with the Chaulukyas and the Tomaras, until Bhoja\'s invasion of the Chahamana kingdom (c. 1040).',
       ('自僧诃罗阇即位及其胜托马拉首领萨拉瓦那（约944年）起：' if A1 else '自筏钵提罗阇一世摆脱普腊蒂哈腊宗主（约917年）起：') + '哈尔沙神庙，与乔卢基及托马拉之战，至博哲入侵遮诃曼那王国（约1040年）止。',
       G(242.5, 1000, '980–1027 CE', 2.4, 'Chauhan Dynasty'),
       CC(AGR, g('B', 'Wars with the Tomaras, Chaulukyas and Paramaras on its own account.', '自与托马拉、乔卢基及帕拉玛拉作战。'), g('B', 'Harsha temple and Sanskrit prashastis.', '哈尔沙神庙与梵语颂铭。'), T_LE, KG, ORD)),
    X3(1040, 1110, 'Chamundaraja to Prithviraja I', '遮文荼罗阇至普利色毗罗阇一世',
       'From Bhoja\'s invasion of the Chahamana kingdom (c. 1040) and Chamundaraja\'s recovery: the Ghaznavid raids and the wars with Gujarat, until the accession of Ajayaraja II (c. 1110).',
       '自博哲入侵遮诃曼那王国（约1040年）及遮文荼罗阇之恢复起：伽色尼之袭掠与古吉拉特之战，至阿阇耶罗阇二世即位（约1110年）止。',
       G(149.9, 1070, '1056–1176 CE', 1.55, 'Chauhan Dynasty'),
       CC(AGR, le('C', 'lost Shakambhari briefly to Bhoja; Ghaznavid raids.', '一度失沙甘巴利于博哲；伽色尼袭掠。'), le('C', 'temples at Narapura.', '纳拉普拉之神庙。'), T_LE, KG, ORD)),
    X3(1110, 1150, 'Ajayaraja II and Arnoraja', '阿阇耶罗阇二世与阿尔诺罗阇',
       'From the accession of Ajayaraja II (c. 1110): the foundation of Ajayameru (Ajmer) as capital, the victories over the Ghaznavids and the Paramara Naravarman and Arnoraja\'s defeats by the Chaulukyas, until Arnoraja\'s murder by his son (c. 1150).',
       '自阿阇耶罗阇二世即位（约1110年）起：以阿阇耶梅鲁（阿杰梅尔）为都，胜伽色尼与帕拉玛拉之那罗跋摩，阿尔诺罗阇败于乔卢基，至阿尔诺罗阇为其子所弑（约1150年）止。',
       J(165, 1130, 'Sapadalaksha with Ajmer and Nagaur (the Cliopatria polygon of 1056–1176 has 149.9 thousand km²)', '萨帕达拉克沙连同阿杰梅尔与纳高尔（Cliopatria 1056—1176年多边形为14.99万平方公里）', 1.75),
       CC(g('B', 'Ajmer founded as a trading capital; Jain merchants admitted.', '建阿杰梅尔为商业都城；容纳耆那商人。'), g('B', 'Repulsed the Ghaznavids and defeated Naravarman.', '击退伽色尼，败那罗跋摩。'), g('B', 'Jain temples and Sanskrit learning at Ajmer.', '阿杰梅尔之耆那神庙与梵学。'), T_LE, KG, ORD)),
    X3(1150, 1192, 'Vigraharaja IV to Prithviraja III', '维格拉哈罗阇四世至普利色毗罗阇三世',
       'From the accession of Vigraharaja IV (c. 1150): the conquest of Delhi and Hansi from the Tomaras, the Delhi-Shivalik pillar inscription (1164), Prithviraja III\'s wars with the Chandelas and the first battle of Tarain (1191), until the second battle of Tarain (1192).',
       '自维格拉哈罗阇四世即位（约1150年）起：自托马拉手中征服德里与汉西，德里-西瓦利克柱铭（1164年），普利色毗罗阇三世与昌德拉之战及第一次塔拉因之战（1191年），至第二次塔拉因之战（1192年）止。',
       J(255, 1170, 'Sapadalaksha with Delhi, Hansi and the Haryana plain (the Cliopatria polygon of 1177–1191 has 149.2 thousand km² and leaves out Delhi)', '萨帕达拉克沙连同德里、汉西与哈里亚纳平原（Cliopatria 1177—1191年多边形为14.92万平方公里，不含德里）', 2.6),
       CC(g('B', 'Control of the Delhi and Haryana trade routes.', '控制德里与哈里亚纳商道。'), g('B', 'Took Delhi; beat the Ghurids at Tarain in 1191 before defeat in 1192.', '取德里；1191年于塔拉因败古尔，1192年战败。'),
          g('B', 'Vigraharaja\'s play Harakeli Nataka and the Ajmer college.', '维格拉哈罗阇之剧作《诃罗戏剧》与阿杰梅尔学院。'), T_LE, SAMANTA, ORD))]
# --- Gurjara-Pratiharas
SPEC[PRA] = [
    X3(730, 816, 'Nagabhata I to Nagabhata II', '那伽婆吒一世至那伽婆吒二世',
       'From Nagabhata I\'s rise and his victory over the Arabs of Sindh (c. 738): Vatsaraja\'s wars with the Palas and Rashtrakutas and the Rashtrakuta invasions of Dhruva and Govinda III, until Nagabhata II\'s conquest of Kannauj (c. 816).',
       '自那伽婆吒一世崛起及其胜信德阿拉伯人（约738年）起：跋蹉罗阇与波罗及罗湿陀罗拘陀之战，罗湿陀罗拘陀之陀鲁婆与戈文陀三世之入侵，至那伽婆吒二世征服曲女城（约816年）止。',
       G(293.5, 745, '741–749 CE', 4.3, 'Gurjara-Pratihara Dynasty', (' The larger polygons of 750–813 (up to 919 thousand km²) include campaign areas.', '750—813年之较大多边形（至91.9万平方公里）含征战地区。')),
       CC(AGR, g('B', 'Checked the Arab armies of Sindh; fought the Palas and Rashtrakutas.', '遏阻信德阿拉伯军；与波罗及罗湿陀罗拘陀作战。'), g('B', 'Osian temples and Jain literature at Jalor.', '奥西安神庙与贾洛尔之耆那文学。'), T_LE, KG, ORD)),
    X3(816, 916, 'Nagabhata II to Mahipala I', '那伽婆吒二世至摩醯波罗一世',
       'From Nagabhata II\'s conquest of Kannauj (c. 816): the empire of Mihira Bhoja and Mahendrapala I from Sindh to Bengal, Arab accounts of the Gurjara cavalry and the wars with the Palas, until Indra III\'s sack of Kannauj (916).',
       '自那伽婆吒二世征服曲女城（约816年）起：米希拉·博哲与摩醯因陀罗波罗一世自信德至孟加拉之帝国，阿拉伯人所记瞿折罗骑兵及与波罗之战，至因陀罗三世劫曲女城（916年）止。',
       G(643.6, 880, '860–921 CE', 12.5, 'Gurjara-Pratihara Dynasty'),
       CC(g('B', 'Kannauj and the Ganges trade; Arab writers note great wealth.', '曲女城与恒河商贸；阿拉伯作者称其富庶。'), g('A', 'Largest cavalry in India per Sulaiman; defeated the Palas and held off the Arabs.', '据苏莱曼为印度骑兵最盛；败波罗，御阿拉伯。'),
          g('B', 'Rajashekhara at court; Pratihara temples and sculpture.', '王顶在朝；普腊蒂哈腊神庙与雕刻。'), T_LE, SAMANTA, ORD)),
    X3(916, 1018, 'Mahipala I to Rajyapala', '摩醯波罗一世至罗阇波罗',
       'From Indra III\'s sack of Kannauj (916): the feudatories (Chandelas, Paramaras, Kalachuris, Chahamanas, Tomaras) break away and the Chandelas take Gwalior, until Mahmud of Ghazni took Kannauj (1018).',
       '自因陀罗三世劫曲女城（916年）起：诸藩臣（昌德拉、帕拉玛拉、迦拉丘里、遮诃曼那、托马拉）离去，昌德拉取瓜廖尔，至伽色尼之马哈茂德取曲女城（1018年）止。',
       G(323.7, 950, '947–959 CE', 5.2, 'Gurjara-Pratihara Dynasty', (' The later polygons of 960–1039 have about 30 thousand km².', '960—1039年之后期多边形约3万平方公里。')),
       CC(AGR, le('C', 'lost Kannauj to Indra III and then its feudatories.', '曲女城失于因陀罗三世，继失诸藩臣。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD)),
    X3(1018, 1036, 'Trilochanapala and Yashahpala', '三目波罗与耶输波罗',
       'From Mahmud\'s capture of Kannauj (1018) and the Chandela installation of Trilochanapala: a small kingdom in the Doab around Kannauj and Prayaga, until the death of Yashahpala (1036).',
       '自马哈茂德取曲女城（1018年）及昌德拉立三目波罗起：曲女城与钵逻耶伽一带河间之小国，至耶输波罗卒（1036年）止。',
       G(29.3, 1025, '980–1033 CE', 0.88, 'Gurjara-Pratihara Dynasty'),
       CC(AGR, le('C', 'a small kingdom under Chandela protection.', '昌德拉保护下之小国。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD))]
# --- Chandelas
SPEC[CHA] = [
    X3(CD_S, 1035, 'Dhanga to Vidyadhara' if A2 else 'Yashovarman to Vidyadhara', '丹伽至维迪亚达拉' if A2 else '耶输跋摩至维迪亚达拉',
       ('From the accession of Dhanga (c. 950): ' if A2 else 'From the accession of Yashovarman (c. 925): the capture of Kalanjara, ') + 'the Lakshmana, Vishvanatha and Kandariya Mahadeva temples at Khajuraho and Vidyadhara\'s wars with Mahmud of Ghazni, until the death of Vidyadhara (c. 1035).',
       ('自丹伽即位（约950年）起：' if A2 else '自耶输跋摩即位（约925年）起：取迦兰阇罗，') + '克久拉霍之罗什曼那、毗湿瓦那特与坎达利亚·摩诃提婆神庙，维迪亚达拉与伽色尼之马哈茂德之战，至维迪亚达拉卒（约1035年）止。',
       J(88, 1000, 'Jejakabhukti from Kalanjara to Gwalior (the Cliopatria polygon of 960–1084 has 80.1 thousand km² and leaves out Gwalior)', '自迦兰阇罗至瓜廖尔之耆阇迦菩提（Cliopatria 960—1084年多边形为8.01万平方公里，不含瓜廖尔）', 2.1),
       CC(g('B', 'Bundelkhand tanks and temple economy.', '本德尔坎德之蓄水池与神庙经济。'), g('B', 'Held Kalanjara and Gwalior; resisted Mahmud of Ghazni.', '据迦兰阇罗与瓜廖尔；抗伽色尼之马哈茂德。'),
          g('A', 'The Khajuraho temples, a World Heritage site, mark the summit of Nagara architecture.', '克久拉霍神庙为世界遗产，那伽罗建筑之巅峰。'), NAGARA, KG, ORD)),
    X3(1035, 1128, 'Vijayapala to Prithvivarman', '毗阇耶波罗至普利提毗跋摩',
       'From the death of Vidyadhara (c. 1035): Gangeyadeva\'s and Lakshmikarna\'s occupation of the east, Kirtivarman\'s recovery (1070s) and the play Prabodhachandrodaya at his court, until the accession of Madanavarman (c. 1128).',
       '自维迪亚达拉卒（约1035年）起：甘盖耶提婆与拉克什米迦尔那占领东部，吉帝跋摩之恢复（1070年代）及其宫廷之剧作《觉月升起》，至摩陀那跋摩即位（约1128年）止。',
       G(80.1, 1060, '960–1084 CE', 1.75, 'Chandela Kingdom'),
       CC(AGR, le('C', 'subjugated by Lakshmikarna before Kirtivarman\'s recovery.', '曾为拉克什米迦尔那所制，吉帝跋摩后恢复。'), g('B', 'Prabodhachandrodaya; the Deogarh rock inscription.', '《觉月升起》；德奥加尔岩铭。'), NAGARA, KG, ORD)),
    X3(1128, 1203, 'Madanavarman to Paramardi', '摩陀那跋摩至波罗摩尔迪',
       'From the accession of Madanavarman (c. 1128): the wars with the Kalachuris, Paramaras and Chaulukyas, Prithviraja III\'s sack of Mahoba (1182–1183), until Qutb al-Din Aibak took Kalanjara (1203).',
       '自摩陀那跋摩即位（约1128年）起：与迦拉丘里、帕拉玛拉及乔卢基之战，普利色毗罗阇三世劫掠马霍巴（1182—1183年），至库特布丁·艾伊拜克取迦兰阇罗（1203年）止。',
       G(74.7, 1170, '1152–1201 CE', 1.68, 'Chandela Kingdom'),
       CC(AGR, g('B', 'Madanavarman beat Gayakarna; Paramardi lost Mahoba and Kalanjara.', '摩陀那跋摩败迦耶迦尔那；波罗摩尔迪失马霍巴与迦兰阇罗。'), g('B', 'Madanasagar tank and temples at Mahoba.', '马霍巴之摩陀那湖与神庙。'), NAGARA, KG, ORD)),
    X3(1203, 1315, 'Trailokyavarman to Viravarman II', '三界跋摩至维拉跋摩二世',
       'From Aibak\'s capture of Kalanjara (1203): Trailokyavarman\'s recovery of Kalanjara, the wars with the Yajvapalas and the Delhi Sultanate, Hammiravarman without the imperial title, until the last records of Viravarman II (c. 1315).',
       '自艾伊拜克取迦兰阇罗（1203年）起：三界跋摩收复迦兰阇罗，与亚贾瓦帕拉及德里苏丹国之战，哈米拉跋摩不用帝号，至维拉跋摩二世之最后记载（约1315年）止。',
       G(80.3, 1250, '1236–1293 CE', 1.82, 'Chandela Kingdom'),
       CC(AGR, le('C', 'a reduced kingdom between Delhi and the Yajvapalas.', '处德里与亚贾瓦帕拉间之缩小王国。'), le('C', 'Sanskrit records of Viravarman.', '维拉跋摩之梵语铭文。'), T_LE, KG, ORD))]
# --- Paramaras
PA1 = [
    X3(PA_S, 1010, 'Siyaka to Sindhuraja', '悉耶迦至信度罗阇',
       ('From Siyaka\'s sack of Manyakheta (972): ' if A3 else 'From the accession of Siyaka (c. 948): his sack of Manyakheta (972), ') + 'Munja\'s wars and his death at the hands of Tailapa II, and Sindhuraja\'s recovery, until the accession of Bhoja (c. 1010).',
       ('自悉耶迦劫掠曼耶凯达（972年）起：' if A3 else '自悉耶迦即位（约948年）起：其劫掠曼耶凯达（972年），') + '门阇之征战及其死于泰拉波二世之手，信度罗阇之恢复，至博哲即位（约1010年）止。',
       G(215.7, 990, '980–1055 CE', 3.4, 'Paramara Dynasty'),
       CC(AGR, g('B', 'Sacked Manyakheta; Munja fought the Chalukyas, Chahamanas and Kalachuris.', '劫曼耶凯达；门阇与遮娄其、遮诃曼那及迦拉丘里作战。'), g('B', 'Munja\'s court poets Dhanapala and Padmagupta.', '门阇宫廷诗人陀那波罗与钵摩笈多。'), T_LE, KG, ORD)),
    X3(1010, 1055, 'Reign of Bhoja', '博哲时期',
       'From the accession of Bhoja (c. 1010): the conquest of Lata and Konkan, the alliance against the Kalyani Chalukyas, the Bhojshala and Bhojpur, until his death during the Chaulukya–Kalachuri invasion (c. 1055).',
       '自博哲即位（约1010年）起：征服罗吒与孔坎，结盟抗卡利亚尼遮娄其，博哲经堂与博杰布尔，至其死于乔卢基—迦拉丘里入侵之际（约1055年）止。',
       J(240, 1030, 'Malwa with Lata and northern Konkan (the Cliopatria polygon of 980–1055 has 215.7 thousand km²)', '摩腊婆连同罗吒与北孔坎（Cliopatria 980—1055年多边形为21.57万平方公里）', 3.6),
       CC(g('B', 'Bhojpur dams and the Malwa trade.', '博杰布尔之水坝与摩腊婆商贸。'), g('B', 'Took Lata and Konkan; Dhara sacked by Someshvara I.', '取罗吒与孔坎；达拉为苏美湿伐罗一世所劫。'),
          g('A', 'Bhoja the scholar-king: treatises on grammar, poetics and architecture; the Bhojshala.', '学者国王博哲：语法、诗学与建筑论著；博哲经堂。'), g('B', 'Samarangana Sutradhara on architecture and machines; Bhojpur dams.', '《建筑与机械论》；博杰布尔水坝。'), KG, ORD)),
    X3(1055, 1143, 'Jayasimha I to Jayavarman I', '阇耶僧诃一世至阇耶跋摩一世',
       'From Bhoja\'s death (c. 1055): the Chaulukya and Kalachuri invasions, Udayaditya\'s recovery and the Udayeshvara temple, the loss of Dhara to Jayasimha Siddharaja (1135–1136), until Ballala\'s usurpation (1143).',
       '自博哲卒（约1055年）起：乔卢基与迦拉丘里之入侵，乌陀耶迭多之恢复与乌陀耶自在天神庙，达拉失于阇耶僧诃·悉陀罗阇（1135—1136年），至巴拉拉篡位（1143年）止。',
       G(203.2, 1080, '1056–1110 CE', 2.6, 'Paramara Dynasty'),
       CC(AGR, le('C', 'repeated invasions; Dhara lost in 1135–1136.', '屡遭入侵；1135—1136年失达拉。'), g('B', 'Udayeshvara temple at Udayapur.', '乌代普尔之乌陀耶自在天神庙。'), NAGARA, KG, ORD))]
PA2 = [
    X3(1175, 1235, 'Vindhyavarman to Devapala', '文提耶跋摩至天护',
       'From Vindhyavarman\'s restoration (c. 1175): the raids on Gujarat by Subhatavarman and Arjunavarman I and the Yadava wars, until Iltutmish\'s raid on Bhilsa and Ujjain (1233–1235).',
       '自文提耶跋摩之复兴（约1175年）起：苏跋多跋摩与阿周那跋摩一世袭掠古吉拉特及与雅达瓦之战，至伊勒图特米什袭比尔萨与乌贾因（1233—1235年）止。',
       G(179.3, 1215, '1210–1226 CE', 2.45, 'Paramara Dynasty'),
       CC(AGR, g('B', 'Raided Gujarat; Devapala retook Bhilsa from Delhi.', '袭掠古吉拉特；天护自德里收复比尔萨。'), g('B', 'Asadhara and Madana at court; Sanskrit plays.', '阿沙达罗与摩陀那在朝；梵语戏剧。'), T_LE, KG, ORD)),
    X3(1235, 1305, 'Jaitugideva to Mahalakadeva', '阇伊图吉提婆至摩诃罗迦提婆',
       'From Iltutmish\'s raid on Bhilsa and Ujjain (1233–1235): the Yadava, Vaghela and Delhi invasions, the move of the capital to Mandu and Hammira\'s raids, until Alauddin Khalji\'s conquest of Malwa (1305).',
       '自伊勒图特米什袭比尔萨与乌贾因（1233—1235年）起：雅达瓦、瓦格拉与德里之入侵，迁都曼杜，哈米拉之袭掠，至阿拉丁·卡尔吉征服摩腊婆（1305年）止。',
       J(120, 1260, 'western Malwa around Dhar and Mandu', '达尔与曼杜一带之西摩腊婆', 1.95),
       CC(AGR, le('C', 'invaded from Gujarat, the Deccan and Delhi.', '受古吉拉特、德干与德里入侵。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD))]
if A4:
    SPEC[PAR] = PA1 + PA2
else:
    SPEC[PAR] = PA1
# --- Chaulukyas
SPEC[CHL] = [
    X3(941, 1022, 'Mularaja to Durlabharaja', '穆拉罗阇至杜尔拉巴罗阇',
       'From Mularaja\'s seizure of the throne of Anahilavada (c. 941): the wars with Saurashtra, Lata and the Paramaras, until the accession of Bhima I (c. 1022).',
       '自穆拉罗阇夺取阿纳希拉瓦达王位（约941年）起：与苏拉什特拉、罗吒及帕拉玛拉之战，至毗摩一世即位（约1022年）止。',
       G(199.5, 955, '947–959 CE', 3.5, 'Chaulukya Dynasty'),
       CC(g('B', 'Gujarat ports and the Anahilavada market.', '古吉拉特港口与阿纳希拉瓦达市场。'), g('B', 'Defeated Saurashtra and the Lata Chalukyas.', '败苏拉什特拉与罗吒遮娄其。'), g('B', 'Jain and Shaiva temples at Anahilavada.', '阿纳希拉瓦达之耆那与湿婆神庙。'), T_LE, KG, ORD)),
    X3(1022, 1092, 'Bhima I and Karna', '毗摩一世与迦尔那',
       'From the accession of Bhima I (c. 1022): Mahmud of Ghazni\'s raid on Somnath (1025–1026), the Modhera Sun Temple and the Dilwara temples, the invasion of Malwa with Lakshmikarna, until the death of Karna (c. 1092).',
       '自毗摩一世即位（约1022年）起：伽色尼之马哈茂德袭掠索姆纳特（1025—1026年），莫德拉太阳神庙与迪尔瓦拉神庙，与拉克什米迦尔那合侵摩腊婆，至迦尔那卒（约1092年）止。',
       G(200.1, 1050, '960–1110 CE', 3.6, 'Chaulukya Dynasty'),
       CC(g('B', 'Overseas trade of Cambay and the Gujarat ports.', '坎贝与古吉拉特诸港之海外贸易。'), g('B', 'Survived Mahmud\'s raid; invaded Malwa with the Kalachuris.', '经马哈茂德之袭而存；与迦拉丘里合侵摩腊婆。'),
          g('A', 'Modhera Sun Temple, Rani ki Vav and the Dilwara temples.', '莫德拉太阳神庙、王后阶梯井与迪尔瓦拉神庙。'), NAGARA, KG, ORD)),
    X3(1092, 1172, 'Jayasimha Siddharaja and Kumarapala', '阇耶僧诃·悉陀罗阇与鸠摩罗波罗',
       'From the accession of Jayasimha Siddharaja (c. 1092): the conquest of Saurashtra and Malwa (1135–1136), Hemachandra at court and Kumarapala\'s empire from Chittor to the Tapti, until the death of Kumarapala (c. 1172).',
       '自阇耶僧诃·悉陀罗阇即位（约1092年）起：征服苏拉什特拉与摩腊婆（1135—1136年），金月在朝，鸠摩罗波罗自奇托尔至达布蒂河之帝国，至鸠摩罗波罗卒（约1172年）止。',
       J(300, 1150, 'Gujarat with Malwa and southern Rajasthan (the Cliopatria polygon of 1111–1201 has 233 thousand km² and leaves out Malwa)', '古吉拉特连同摩腊婆与拉贾斯坦南部（Cliopatria 1111—1201年多边形为23.3万平方公里，不含摩腊婆）', 5.6),
       CC(g('B', 'Gujarat ports in the Indian Ocean trade; stable gadhaiya coinage.', '古吉拉特港口参与印度洋贸易；伽代亚钱币稳定。'), g('A', 'Annexed Malwa and Saurashtra; feudatories from Nadol to Abu.', '兼并摩腊婆与苏拉什特拉；藩臣自纳多尔至阿布。'),
          g('A', 'Hemachandra\'s grammar and histories; Jain learning flourishes.', '金月之语法与史著；耆那学术兴盛。'), NAGARA, SAMANTA, ORD)),
    X3(1172, 1244, 'Ajayapala to Tribhuvanapala', '阿阇耶波罗至三界护',
       'From the death of Kumarapala (c. 1172): the victory over Muhammad of Ghor at Kasahrada (1178), Aibak\'s sack of Anahilavada (1197), the Paramara and Yadava invasions and the rise of the Vaghela generals, until the Vaghela accession (c. 1244).',
       '自鸠摩罗波罗卒（约1172年）起：于卡萨赫拉达胜古尔之穆罕默德（1178年），艾伊拜克劫阿纳希拉瓦达（1197年），帕拉玛拉与雅达瓦之入侵及瓦格拉将领之崛起，至瓦格拉即位（约1244年）止。',
       G(234.9, 1220, '1210–1235 CE', 4.2, 'Chaulukya Dynasty'),
       CC(g('B', 'Cambay trade continues; Vastupala\'s merchant patronage.', '坎贝贸易延续；伐斯杜波罗之商人赞助。'), g('B', 'Defeated the Ghurids at Kasahrada in 1178.', '1178年于卡萨赫拉达败古尔。'), g('B', 'Vastupala and Tejapala\'s temples at Abu and Girnar.', '伐斯杜波罗与提阇波罗于阿布与吉尔纳尔之神庙。'), NAGARA, KG, ORD))]
VAG_P = X3(1244, 1304, 'Vaghela kings', '瓦格拉诸王',
           'From the Vaghela accession of Visaladeva (c. 1244): the wars with the Paramaras and Yadavas, Sarangadeva\'s repulse of the Turushkas and Alauddin Khalji\'s invasions of 1299, until Karna II lost Gujarat (1304).',
           '自瓦格拉之维沙拉提婆即位（约1244年）起：与帕拉玛拉及雅达瓦之战，萨朗伽提婆击退突厥人及阿拉丁·卡尔吉1299年之入侵，至迦尔那二世失古吉拉特（1304年）止。',
           G(234.8, 1245, '1241–1249 CE', 4.15, 'Chaulukya Dynasty', (' The Vaghela kingdom had the same core.', '瓦格拉王国核心相同。')),
           CC(g('B', 'Gujarat ports; the debased gadhaiya coinage.', '古吉拉特港口；成色下降之伽代亚钱币。'), le('C', 'lost to the Yadavas, then to Delhi.', '败于雅达瓦，继亡于德里。'), le('C', 'Someshvara\'s court poetry.', '苏美湿伐罗之宫廷诗。'), T_LE, KG, ORD))
if A5:
    SPEC[CHL].append(VAG_P)
else:
    SPEC[VAG] = [VAG_P]
# --- Gahadavalas
SPEC[GAH] = [
    X3(1089, 1155, 'Chandradeva to Govindachandra', '旃陀罗提婆至戈文陀旃陀罗',
       'From Chandradeva\'s capture of the Varanasi country (before 1089): Madanapala\'s ransom from the Ghaznavids and Govindachandra\'s wars with the Kalachuris and Palas, until Govindachandra\'s last record (1154–1155).',
       '自旃陀罗提婆取瓦拉纳西一带（1089年以前）起：摩陀那波罗向伽色尼纳赎，戈文陀旃陀罗与迦拉丘里及波罗之战，至戈文陀旃陀罗之最后铭文（1154—1155年）止。',
       G(216.8, 1120, '1085–1151 CE', 6.1, 'Gahadavala Dynasty'),
       CC(g('B', 'Varanasi and the middle Ganges; Kalachuri-style coinage.', '瓦拉纳西与恒河中游；迦拉丘里式钱币。'), g('B', 'Repulsed the Ghaznavids and fought the Palas and Kalachuris.', '击退伽色尼，与波罗及迦拉丘里作战。'),
          g('B', 'Lakshmidhara\'s Krtyakalpataru; Varanasi learning.', '罗什弥陀罗之《行事如意树》；瓦拉纳西学术。'), T_LE, SAMANTA, ORD)),
    X3(1155, 1197, 'Vijayachandra to Harishchandra', '毗阇耶旃陀罗至诃利旃陀罗',
       'From the end of Govindachandra\'s records (c. 1155): Vijayachandra\'s repulse of the Ghaznavids and the Sena invasion, until Jayachandra\'s death at Chandawar (1194) and Harishchandra\'s last record (1197).',
       '自戈文陀旃陀罗之铭文终止（约1155年）起：毗阇耶旃陀罗击退伽色尼及塞纳入侵，至阇耶旃陀罗死于钱达瓦尔（1194年）及诃利旃陀罗之最后铭文（1197年）止。',
       G(217.5, 1170, '1152–1191 CE', 6.15, 'Gahadavala Dynasty'),
       CC(g('B', 'Varanasi and the middle Ganges.', '瓦拉纳西与恒河中游。'), le('C', 'defeated and killed at Chandawar.', '于钱达瓦尔战败身死。'), g('B', 'Shriharsha\'s Naishadhacharita at court.', '室利诃利沙之《尼沙陀王传》。'), T_LE, SAMANTA, ORD))]
# --- Kalachuris of Tripuri
SPEC[KTR] = [
    X3(915, 1015, 'Yuvarajadeva I to Kokalla II', '尤瓦罗阇提婆一世至俱迦拉二世',
       'From the accession of Yuvarajadeva I (c. 915): the raids on Gauda, Lata and Kalinga, Rajashekhara at Tripuri, the wars with the Rashtrakutas, Chandelas and Paramaras (Munja raided Tripuri), until the accession of Gangeyadeva (c. 1015).',
       '自尤瓦罗阇提婆一世即位（约915年）起：袭掠高达、罗吒与羯陵伽，王顶居特里普里，与罗湿陀罗拘陀、昌德拉及帕拉玛拉之战（门阇袭特里普里），至甘盖耶提婆即位（约1015年）止。',
       J(120, 960, 'Dahala (the upper Narmada valley around Tripuri)', '达诃罗（特里普里周围之讷尔默达河上游）', 1.9),
       CC(AGR, g('B', 'Raided far afield on its own account; fought the Rashtrakutas.', '自远袭各地；与罗湿陀罗拘陀作战。'), g('B', 'Rajashekhara\'s plays; the Chausath Yogini temple at Bheraghat.', '王顶之剧作；贝拉加特六十四瑜伽女神庙。'), T_LE, KG, ORD)),
    X3(1015, 1073, 'Gangeyadeva and Lakshmikarna', '甘盖耶提婆与拉克什米迦尔那',
       'From the accession of Gangeyadeva (c. 1015): the imperial titles, Varanasi and Prayaga, Lakshmikarna\'s wars from Bengal to Gujarat and his occupation of Malwa and the Chandela country, until his abdication (c. 1073).',
       '自甘盖耶提婆即位（约1015年）起：称帝号，据瓦拉纳西与钵逻耶伽，拉克什米迦尔那自孟加拉至古吉拉特之征战及其占领摩腊婆与昌德拉国，至其退位（约1073年）止。',
       J(230, 1050, 'Dahala with Varanasi, Prayaga and the Chandela east', '达诃罗连同瓦拉纳西、钵逻耶伽与昌德拉东部', 4.3),
       CC(g('B', 'Gold coinage of Gangeyadeva; Varanasi trade.', '甘盖耶提婆之金币；瓦拉纳西商贸。'), g('A', 'Lakshmikarna campaigned from Bengal to Gujarat and took Malwa.', '拉克什米迦尔那自孟加拉征战至古吉拉特，取摩腊婆。'),
          g('B', 'Karna-meru temple at Varanasi; Shaiva monasteries.', '瓦拉纳西之迦尔那须弥神庙；湿婆派寺院。'), T_LE, g('B', 'Imperial court with provincial governors from the royal house.', '帝王宫廷，由王室成员任省督。'), ORD)),
    X3(1073, 1212, 'Yashahkarna to Trailokyamalla', '耶输迦尔那至三界摩罗',
       'Long phase: no datable turning point divides the later kings. From the accession of Yashahkarna (c. 1073): the loss of Varanasi to the Gahadavalas, the independence of the Ratnapura branch (c. 1110) and the Chandela wars, until the last record of Trailokyamalla (1212).',
       '长阶段：后期诸王间无可断代之转折。自耶输迦尔那即位（约1073年）起：瓦拉纳西失于伽哈达瓦拉，拉特纳补罗支系独立（约1110年），与昌德拉之战，至三界摩罗之最后铭文（1212年）止。',
       J(85, 1150, 'Dahala after the losses in the north and east', '北部与东部失地后之达诃罗', 1.85),
       CC(AGR, le('C', 'lost the north and Kosala; wars with the Chandelas.', '失北部与憍萨罗；与昌德拉之战。'), g('B', 'Pashupata monasteries patronised by Queen Alhanadevi.', '阿兰那提毗王后所赞助之兽主派寺院。'), T_LE, KG, ORD))]
# --- Chavdas
if not A7:
    SPEC[CHV] = [X3(765, 941, 'Chavda kings of Anahilavada', '阿纳希拉瓦达之查夫达诸王',
                    'The whole polity: from Vanaraja\'s installation at Anahilavada (c. 765), known from later chronicles, until Mularaja seized the throne (c. 941).',
                    '政权全期：自伐那罗阇于阿纳希拉瓦达即位（约765年）起，见于后世编年，至穆拉罗阇夺位（约941年）止。',
                    J(30, 850, 'north Gujarat around Anahilavada', '阿纳希拉瓦达一带之北古吉拉特', 0.62),
                    CC(AGR, le('C', 'known from later chronicles.', '见于后世编年。'), le('C', 'temples at Anahilavada in the chronicles.', '编年所记阿纳希拉瓦达之神庙。'), T_LE, KG, ORD))]

for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

# --- adds: measures and grades
ADDSPEC = {
    TOM: [(J(28, 1000, 'Delhi and the Haryana plain', '德里与哈里亚纳平原', 0.86), CC(AGR, g('B', 'Wars with the Chahamanas on its own account.', '自与遮诃曼那作战。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD)),
          (J(35, 1100, 'Delhi, Hansi and Thanesar', '德里、汉西与塔内瑟尔', 1.05), CC(AGR, g('B', 'Retook Hansi and Thanesar from the Ghaznavids (1043).', '自伽色尼手中收复汉西与塔内瑟尔（1043年）。'), g('B', 'The Lal Kot citadel and the iron pillar inscription.', '拉尔科特内城与铁柱铭文。'), T_LE, KG, ORD))],
    NAD: [(J(14, 980, 'Godwar around Nadol', '纳多尔一带之戈德瓦尔', 0.36), CC(AGR, g('B', 'Fought the Paramaras of Arbuda and Malwa.', '与阿尔布达及摩腊婆之帕拉玛拉作战。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD)),
          (J(22, 1050, 'Godwar and southern Marwar', '戈德瓦尔与南马尔瓦尔', 0.55), CC(AGR, g('B', 'Anahilla beat Bhima I, Bhoja\'s general Sadha and the Turks.', '阿纳希拉败毗摩一世、博哲将领萨达与突厥人。'), g('B', 'Jain temples of Nadol and Sevadi.', '纳多尔与塞瓦迪之耆那神庙。'), T_LE, KG, ORD))],
    JAL: [(J(40, 1230, 'Jalor, Mandor, Barmer and Naddula', '贾洛尔、曼多尔、巴尔梅尔与纳杜拉', 0.95), CC(AGR, g('B', 'Led a confederacy against the Chaulukyas; drove Iltutmish from Marwar.', '领联盟抗乔卢基；逐伊勒图特米什出马尔瓦尔。'), g('B', 'Jain temples built by the royal family.', '王室所建之耆那神庙。'), T_LE, KG, ORD)),
          (J(26, 1280, 'Jalor and the Sanchore country', '贾洛尔与桑乔尔一带', 0.66), CC(AGR, g('B', 'Held Jalor against Delhi until 1311.', '据贾洛尔抗德里至1311年。'), le('C', 'Kanhadade Prabandha tradition.', '《甘哈达提婆传》传统。'), T_LE, KG, ORD))],
    RAN: [(J(16, 1250, 'the Ranthambore country', '伦滕波尔一带', 0.45), CC(AGR, g('B', 'Held Ranthambore against Delhi in 1248 and 1253.', '1248与1253年据伦滕波尔抗德里。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD)),
          (J(21, 1290, 'the Ranthambore country with Hammira\'s conquests', '伦滕波尔一带连同哈米拉之征服', 0.58), CC(AGR, g('B', 'Hammira raided Malwa and Mewar and repulsed Jalal al-Din.', '哈米拉袭摩腊婆与梅瓦尔，击退贾拉勒丁。'), g('B', 'Balvan inscription; the Hammira Mahakavya tradition.', '巴尔万铭文；《哈米拉大诗》传统。'), T_LE, KG, ORD))],
    RAT: [(J(75, 1130, 'Dakshina Kosala (the upper Mahanadi plain)', '南憍萨罗（摩诃纳迪河上游平原）', 1.3), CC(g('B', 'Gold coinage in its own name.', '以己名铸金币。'), g('B', 'Routed Gayakarna and repulsed Chodaganga.', '击溃迦耶迦尔那，击退遮陀伽伽。'), g('B', 'Temples at Ratanpur, Malhar and Sheorinarayan.', '拉坦普尔、马尔哈尔与谢奥里纳拉扬之神庙。'), T_LE, KG, ORD)),
          (J(70, 1200, 'Dakshina Kosala', '南憍萨罗', 1.25), CC(AGR, le('C', 'wars with the Eastern Gangas.', '与东恒伽之战。'), le('C', 'temple records.', '神庙铭文。'), T_LE, KG, ORD))]}
if YAJ:
    ADDSPEC[YAJ] = [(J(18, 1270, 'the Narwar country between Gwalior and the Sindh river', '瓜廖尔与信德河间之纳尔瓦尔一带', 0.48), CC(AGR, g('B', 'Ambushed the Delhi army and held Narwar against Balban.', '伏击德里军，据纳尔瓦尔抗巴尔班。'), le('C', 'inscriptions in Sanskrit.', '梵语铭文。'), T_LE, KG, ORD))]
if PAR2:
    pass
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
if not A4:   # notes of the restored Paramara phases
    for (sid, s, e), x in zip(ph_rows(PAR2), PA2):
        d.set_phase(sid, note_en=x[0]['note_en'], note_zh=x[0]['note_zh'], source=W)
    ADDSPEC[PAR2] = [(x[1], x[2]) for x in PA2]
MEAS = {pid: [x[1] for x in SPEC[pid]] for pid in LEGACY}
RATE = {pid: [x[2] for x in SPEC[pid]] for pid in LEGACY}
for pid, lst in ADDSPEC.items():
    MEAS[pid] = [x[0] for x in lst]; RATE[pid] = [x[1] for x in lst]
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows)
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=W)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row)
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else 'unknown', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh,
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        if row(rid)['polity_id'] != pid:
            d.move_rulers([rid], pid, reason='belongs to this polity (S160)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
MAD, MAHA, KING, CHK = 'title.maharajadhiraja', 'title.maharaja', 'title.king', 'title.chakravarti'
NOMDEL = 'feudatory king before the polity\'s start under R1 a (named in the span note as the nominal start; S160)'

# Chahamanas of Shakambhari (R. B. Singh's list in enwiki)
LS = ('enwiki "Chahamanas of Shakambhari" (R. B. Singh)', '英文维基“沙甘巴利的遮诃曼那”（R. B. 辛格）')
for rid in ['R004592', 'R004593', 'R004594', 'R004595', 'R004596', 'R004597', 'R004598', 'R004599', 'R004600', 'R004601', 'R004602'] + (['R004603'] if A1 else []):
    DROP(rid, NOMDEL)
if not A1:
    R(SHA, 'R004603', 'Vākpatirāja I', '筏钵提罗阇一世', 917, 944, MAHA, lst=LS, src='enwiki;ei2_harsha;ei26_bijholi', x_en='styled Maharaja; put to flight Tantrapala (Harsha inscription)', x_zh='号大王；击走坦特拉帕拉（哈尔沙铭文）', alt_en='Vakpati-raja', alt_zh='筏钵提罗阇')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R004604', 'Siṃharāja', '僧诃罗阇', 944, 971, 'Maharajadhiraja; defeated the Tomara chief Salavana (EI 26)', '王中之王；败托马拉首领萨拉瓦那（《印度碑铭集》第26卷）', 'Simha-raja'),
        ('R004605', 'Vigraharāja II', '维格拉哈罗阇二世', 971, 998, 'Harsha inscription (973)', '哈尔沙铭文（973年）', 'Vigraha-raja II'),
        ('R004606', 'Durlabharāja II', '杜尔拉巴罗阇二世', 998, 1012, '', '', 'Durlabha-raja II'),
        ('R004607', 'Govindarāja III', '戈文陀罗阇三世', 1012, 1026, '', '', 'Govinda-raja III'),
        ('R004608', 'Vākpatirāja II', '筏钵提罗阇二世', 1026, 1040, '', '', 'Vakpati-raja II'),
        ('R004609', 'Vīryarāma', '维耶罗摩', 1040, 1040, 'a few months; killed by the Paramara Bhoja', '数月；为帕拉玛拉之博哲所杀', 'Viryarama'),
        ('R004610', 'Cāmuṇḍarāja', '遮文荼罗阇', 1040, 1065, 'restored Chahamana power', '恢复遮诃曼那之势', 'Chamunda-raja'),
        ('R004611', 'Durlabharāja III', '杜尔拉巴罗阇三世', 1065, 1070, 'alias Dushala', '又名杜沙拉', 'Durlabha-raja III'),
        ('R004612', 'Vigraharāja III', '维格拉哈罗阇三世', 1070, 1090, 'alias Visala', '又名毗沙罗', 'Vigraha-raja III'),
        ('R004613', 'Pṛthvīrāja I', '普利色毗罗阇一世', 1090, 1110, '', '', 'Prithvi-raja I'),
        ('R004614', 'Ajayarāja II', '阿阇耶罗阇二世', 1110, 1135, 'moved the capital to Ajayameru', '迁都阿阇耶梅鲁', 'Ajaya-raja II'),
        ('R004615', 'Arṇorāja', '阿尔诺罗阇', 1135, 1150, 'alias Ana; killed by his son Jagaddeva', '又名阿那；为其子阇伽提婆所杀', 'Arno-raja'),
        ('R004616', 'Jagaddeva', '阇伽提婆', 1150, 1150, '', '', 'Jagad-deva'),
        ('R004617', 'Vigraharāja IV', '维格拉哈罗阇四世', 1150, 1164, 'alias Visaladeva; took Delhi from the Tomaras', '又名维沙拉提婆；自托马拉取德里', 'Vigraha-raja IV'),
        ('R004618', 'Amaragāṅgeya', '阿摩罗甘盖耶', 1164, 1165, 'also given as Aparagangeya', '亦作阿波罗甘盖耶', 'Apara-gangeya'),
        ('R004619', 'Pṛthvīrāja II', '普利色毗罗阇二世', 1165, 1169, '', '', 'Prithvi-raja II'),
        ('R004620', 'Someśvara', '苏美湿伐罗', 1169, 1178, '', '', 'Someshvara'),
        ('R004621', 'Pṛthvīrāja III', '普利色毗罗阇三世', 1177, 1192, 'Prithviraj Chauhan; won the first battle of Tarain (1191), killed after the second (1192)', '普利色毗罗阇·乔汉；胜第一次塔拉因之战（1191年），第二次战后被杀（1192年）', 'Prithviraj Chauhan')]:
    R(SHA, rid, en, zh, s, e, MAD, lst=LS, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, sp='exact' if s in (1040,) else 'circa',
      src='enwiki;ei26_bijholi' if rid == 'R004604' else ('enwiki;ei2_harsha' if rid == 'R004605' else W))
# Gurjara-Pratiharas
LP = ('enwiki "Pratihara dynasty"', '英文维基“普腊蒂哈腊王朝”')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R005575', 'Nāgabhaṭa I', '那伽婆吒一世', 730, 760, 'defeated the Arabs of Sindh', '败信德阿拉伯人', 'Nagabhata I'),
        ('R005576', 'Kakustha and Devarāja', '迦俱私陀与天王', 760, 780, 'nephews of Nagabhata I', '那伽婆吒一世之侄', 'Kakustha and Devaraja'),
        ('R005577', 'Vatsarāja', '跋蹉罗阇', 780, 800, 'named in the Kuvalayamala (778) and the Harivamsha Purana (783)', '见于《古瓦拉耶摩罗》（778年）与《诃利世系往世书》（783年）', 'Vatsaraja'),
        ('R005578', 'Nāgabhaṭa II', '那伽婆吒二世', 800, 833, 'conquered Kannauj', '征服曲女城', 'Nagabhata II'),
        ('R005579', 'Rāmabhadra', '罗摩跋陀罗', 833, 836, '', '', 'Ramabhadra'),
        ('R005580', 'Mihira Bhoja', '米希拉·博哲', 836, 885, 'Bhoja I', '博哲一世', 'Bhoja I'),
        ('R005581', 'Mahendrapāla I', '摩醯因陀罗波罗一世', 885, 910, '', '', 'Mahendrapala I'),
        ('R005582', 'Bhoja II', '博哲二世', 910, 913, 'overthrown by Mahipala I', '为摩醯波罗一世所推翻', 'Bhoja II'),
        ('R005583', 'Mahīpāla I', '摩醯波罗一世', 913, 944, '', '', 'Mahipala I'),
        ('R005584', 'Mahendrapāla II', '摩醯因陀罗波罗二世', 944, 948, '', '', 'Mahendrapala II'),
        ('R005585', 'Devapāla', '天护', 948, 954, 'gave the Vaikuntha image to Yashovarman (EI 1)', '以毗昆陀像赠耶输跋摩（《印度碑铭集》第1卷）', 'Devapala'),
        ('R005586', 'Vināyakapāla', '维那耶迦波罗', 954, 955, 'named as overlord in Dhanga\'s record of 954 (EI 31)', '丹伽954年铭文称之为宗主（《印度碑铭集》第31卷）', 'Vinayakapala'),
        ('R005587', 'Mahīpāla II', '摩醯波罗二世', 955, 956, '', '', 'Mahipala II'),
        ('R005588', 'Vijayapāla II', '毗阇耶波罗二世', 956, 960, '', '', 'Vijayapala II'),
        ('R005589', 'Rājyapāla', '罗阇波罗', 960, 1018, 'fled before Mahmud of Ghazni; killed by the Chandela Vidyadhara', '于伽色尼之马哈茂德前逃走；为昌德拉之维迪亚达拉所杀', 'Rajapala'),
        ('R005590', 'Trilocanapāla', '三目波罗', 1018, 1027, 'set on the throne by the Chandela Vidyadhara', '昌德拉之维迪亚达拉所立', 'Trilochanapala'),
        ('R005591', 'Yaśaḥpāla', '耶输波罗', 1024, 1036, 'last king of Kannauj (enwiki dates overlap his predecessor\'s)', '曲女城末王（英文维基之年代与前任重叠）', 'Yasahpala')]:
    R(PRA, rid, en, zh, s, e, MAD, lst=LP, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, src='enwiki;ei1_khajuraho' if rid == 'R005585' else ('enwiki;ei31_hariraja' if rid == 'R005586' else W))
# Chandelas
LC = ('enwiki "Chandela Empire"', '英文维基“昌德拉帝国”')
for rid in ['R006134', 'R006135', 'R006136', 'R006137', 'R006138'] + (['R006139'] if A2 else []):
    DROP(rid, NOMDEL)
CHR = ([] if A2 else [('R006139', 'Yaśovarman', '耶输跋摩', 925, 950, 'took Kalanjara; acknowledged the Pratiharas', '取迦兰阇罗；承认普腊蒂哈腊', 'Yasho-Varman', MAD)]) + [
        ('R006140', 'Dhaṅga', '丹伽', 950, 999, 'his later records name no overlord (EI 31)', '其后期记载不提宗主（《印度碑铭集》第31卷）', 'Dhanga-Deva', MAD),
        ('R006141', 'Gaṇḍa', '甘达', 999, 1002, '', '', 'Ganda-Deva', MAD),
        ('R006142', 'Vidyādhara', '维迪亚达拉', 1003, 1035, 'built the Kandariya Mahadeva temple', '建坎达利亚·摩诃提婆神庙', 'Vidyadhara', MAD),
        ('R006143', 'Vijayapāla', '毗阇耶波罗', 1035, 1050, '', '', 'Vijaya-Pala', MAD),
        ('R006144', 'Devavarman', '天跋摩', 1050, 1060, 'subjugated by Lakshmikarna', '为拉克什米迦尔那所制', 'Deva-Varman', MAD),
        ('R006145', 'Kīrtivarman', '吉帝跋摩', 1060, 1100, 'defeated Lakshmikarna', '败拉克什米迦尔那', 'Kirtti-Varman', MAD),
        ('R006146', 'Sallakṣaṇavarman', '萨拉克沙那跋摩', 1100, 1110, '', '', 'Sallakshana-Varman', MAD),
        ('R006147', 'Jayavarman', '阇耶跋摩', 1110, 1120, 'abdicated', '退位', 'Jaya-Varman', MAD),
        ('R006148', 'Pṛthvīvarman', '普利提毗跋摩', 1120, 1128, '', '', 'Prithvi-Varman', MAD),
        ('R006149', 'Madanavarman', '摩陀那跋摩', 1128, 1164, '', '', 'Madana-Varman', MAD),
        ('R006150', 'Yaśovarman II', '耶输跋摩二世', 1164, 1165, 'may not have reigned (enwiki)', '或未在位（英文维基）', 'Yasho-Varman II', MAD),
        ('R006151', 'Paramardi', '波罗摩尔迪', 1165, 1203, 'surrendered Kalanjara to Aibak (1203)', '以迦兰阇罗降于艾伊拜克（1203年）', 'Paramardi-Deva', MAD),
        ('R006152', 'Trailokyavarman', '三界跋摩', 1203, 1245, '', '', 'Trailokya-Varman', MAD),
        ('R006153', 'Vīravarman', '维拉跋摩', 1245, 1285, 'fought the Yajvapala Gopala (CII 7)', '与亚贾瓦帕拉之瞿波罗交战（《印度铭文集成》第7卷）', 'Vira-Varman', MAD),
        ('R006154', 'Bhojavarman', '博哲跋摩', 1285, 1288, '', '', 'Bhoja-Varman', MAD),
        ('R006155', 'Hammīravarman', '哈米拉跋摩', 1288, 1311, 'did not use the imperial title (enwiki)', '不用帝号（英文维基）', 'Hammira-Varman', MAHA),
        ('R006156', 'Vīravarman II', '维拉跋摩二世', 1311, 1315, '', '', 'Vira-Varman II', MAHA)]
for rid, en, zh, s, e, xe, xz, ae, t in CHR:
    R(CHA, rid, en, zh, s, e, t, lst=LC, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, src='enwiki;ei31_hariraja' if rid == 'R006140' else ('enwiki;cii7_yajvapala' if rid == 'R006153' else W))
# Paramaras
LPA = ('enwiki "Paramara dynasty"', '英文维基“帕拉玛拉王朝”')
R(PAR, 'R007132', 'Sīyaka II', '悉耶迦二世', PA_S, 972, MAD, lst=LPA, src='enwiki;ei19_harsola', sp='exact' if A3 else 'circa', ep='exact',
  x_en=('counted from the sack of Manyakheta (972); reigned from c. 948 as a Rashtrakuta feudatory (EI 19)' if A3 else 'Harsola plates (949): Maharajadhirajapati under a Rashtrakuta overlord (EI 19)'),
  x_zh=('自劫掠曼耶凯达（972年）起计；约948年起以罗湿陀罗拘陀藩臣身份在位（《印度碑铭集》第19卷）' if A3 else '哈尔索拉铜版（949年）：罗湿陀罗拘陀宗主下之王中之王主（《印度碑铭集》第19卷）'), alt_en='Siyaka', alt_zh='悉耶迦')
PAR_RULERS = [('R007133', 'Vākpatirāja II', '筏钵提罗阇二世', 972, 990, 'alias Munja; killed by Tailapa II', '又名门阇；为泰拉波二世所杀', 'Munja'),
              ('R007134', 'Sindhurāja', '信度罗阇', 990, 1010, '', '', 'Sindhuraja'),
              ('R007135', 'Bhoja', '博哲', 1010, 1055, 'the scholar-king', '学者国王', 'Bhoja I'),
              ('R007136', 'Jayasiṃha I', '阇耶僧诃一世', 1055, 1070, '', '', 'Jayasimha I'),
              ('R007137', 'Udayāditya', '乌陀耶迭多', 1070, 1086, '', '', 'Udayaditya'),
              ('R007138', 'Lakṣmadeva', '罗什摩提婆', 1086, 1094, '', '', 'Lakshmadeva'),
              ('R007139', 'Naravarman', '那罗跋摩', 1094, 1133, '', '', 'Naravarman'),
              ('R007140', 'Yaśovarman', '耶输跋摩', 1133, 1142, 'lost Dhara to Jayasimha Siddharaja', '达拉失于阇耶僧诃·悉陀罗阇', 'Yashovarman'),
              ('R007141', 'Jayavarman I', '阇耶跋摩一世', 1142, 1143, 'dethroned by the usurper Ballala', '为篡位者巴拉拉所废', 'Jayavarman I')]
PAR_RULERS2 = [('R007142', 'Vindhyavarman', '文提耶跋摩', 1175, 1194, 'restored Paramara rule in Malwa', '于摩腊婆恢复帕拉玛拉统治', 'Vindhyavarman'),
               ('R007143', 'Subhaṭavarman', '苏跋多跋摩', 1194, 1209, '', '', 'Subhatavarman'),
               ('R007144', 'Arjunavarman I', '阿周那跋摩一世', 1210, 1215, '', '', 'Arjunavarman I'),
               ('R007145', 'Devapāla', '天护', 1215, 1239, 'son of the Mahakumara Harishchandra; enwiki 1215/1218–1239', '摩诃鸠摩罗诃利旃陀罗之子；英文维基作1215/1218—1239年', 'Devapala'),
               ('R007146', 'Jaitugideva', '阇伊图吉提婆', 1239, 1255, '', '', 'Jaitugideva'),
               ('R007147', 'Jayavarman II', '阇耶跋摩二世', 1255, 1274, '', '', 'Jayavarman II'),
               ('R007148', 'Arjunavarman II', '阿周那跋摩二世', 1274, 1285, '', '', 'Arjunavarman II'),
               ('R007149', 'Bhoja II', '博哲二世', 1285, 1301, '', '', 'Bhoja II'),
               ('R007150', 'Mahalakadeva', '摩诃罗迦提婆', 1301, 1305, 'killed by the army of Alauddin Khalji', '为阿拉丁·卡尔吉之军所杀', 'Mahalakadeva')]
for rid, en, zh, s, e, xe, xz, ae in PAR_RULERS:
    R(PAR, rid, en, zh, s, e, MAD, lst=LPA, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, ep='exact' if rid == 'R007141' else 'circa')
for rid, en, zh, s, e, xe, xz, ae in PAR_RULERS2:
    R(PAR2, rid, en, zh, s, e, MAD, lst=LPA, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, ep='exact' if rid == 'R007150' else 'circa')
# Chaulukyas (and Vaghelas)
LCH = ('enwiki "Chaulukya dynasty"', '英文维基“乔卢基王朝”')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R023589', 'Mūlarāja', '穆拉罗阇', 941, 996, 'supplanted the last Chavda ruler', '取代查夫达末王', 'Mularaja'),
        ('R023590', 'Cāmuṇḍarāja', '遮文荼罗阇', 996, 1008, '', '', 'Chamundaraja'),
        ('R023591', 'Vallabharāja', '跋罗婆罗阇', 1008, 1008, 'died of smallpox on campaign', '出征途中死于天花', 'Vallabharaja'),
        ('R023592', 'Durlabharāja', '杜尔拉巴罗阇', 1008, 1022, '', '', 'Durlabharaja'),
        ('R023593', 'Bhīma I', '毗摩一世', 1022, 1064, 'fled before Mahmud\'s raid on Somnath', '马哈茂德袭索姆纳特时出走', 'Bhima I'),
        ('R023594', 'Karṇa', '迦尔那', 1064, 1092, '', '', 'Karna'),
        ('R023595', 'Jayasiṃha Siddharāja', '阇耶僧诃·悉陀罗阇', 1092, 1142, 'enwiki 1092–1142 (the legacy row had 1094–1143)', '英文维基作1092—1142年（旧行作1094—1143年）', 'Jayasimha Siddharaja'),
        ('R023596', 'Kumārapāla', '鸠摩罗波罗', 1143, 1172, 'patron of Hemachandra', '金月之赞助者', 'Kumarapala'),
        ('R023597', 'Ajayapāla', '阿阇耶波罗', 1172, 1175, '', '', 'Ajayapala'),
        ('R023598', 'Mūlarāja II', '穆拉罗阇二世', 1175, 1178, 'defeated Muhammad of Ghor at Kasahrada', '于卡萨赫拉达败古尔之穆罕默德', 'Mularaja II'),
        ('R023599', 'Bhīma II', '毗摩二世', 1178, 1240, 'the usurper Jayantasimha held the throne c. 1210–1223', '篡位者阇延多僧诃约1210—1223年据王位', 'Bhima II'),
        ('R023600', 'Tribhuvanapāla', '三界护', 1240, 1244, '', '', 'Tribhuvanapala')]:
    R(CHL, rid, en, zh, s, e, MAD, lst=LCH, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
R(CHL, None, 'Jayantasiṃha', '阇延多僧诃', 1210, 1223, MAD, lst=LCH, cert='disputed', x_en='a relative of Bhima II who usurped the throne (enwiki: during 1205–1210, Bhima II restored in 1223–1226)', x_zh='毗摩二世之亲属，篡夺王位（英文维基：1205—1210年间，毗摩二世于1223—1226年复位）', alt_en='Jayasimha', alt_zh='阇耶僧诃')
VPID = CHL if A5 else VAG
LV = ('enwiki "Vaghela dynasty"', '英文维基“瓦格拉王朝”')
R(VPID, 'R023630', 'Vīsaladeva', '维沙拉提婆', 1244, 1262, MAD, lst=LV, x_en='first Vaghela king', x_zh='瓦格拉首王', alt_en='Visala-deva', alt_zh='维沙拉提婆')
for en, zh, s, e, xe, xz, ae in [('Arjunadeva', '阿周那提婆', 1262, 1275, 'son of Pratapamalla', '波罗多波摩罗之子', 'Arjuna-deva'),
                                 ('Rāma', '罗摩', 1275, 1275, 'a few months', '数月', 'Rama'),
                                 ('Sāraṅgadeva', '萨朗伽提婆', 1275, 1296, 'repulsed the Turushkas', '击退突厥人', 'Saranga-deva')]:
    R(VPID, None, en, zh, s, e, MAD, lst=LV, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
R(VPID, 'R023631', 'Karṇa II', '迦尔那二世', 1296, 1304, MAD, lst=LV, ep='exact', x_en='Karnadeva; lost Gujarat to Alauddin Khalji (1304)', x_zh='迦尔那提婆；古吉拉特失于阿拉丁·卡尔吉（1304年）', alt_en='Karna Vaghela', alt_zh='迦尔那·瓦格拉')
# Gahadavalas
LG = ('enwiki "Gahadavala dynasty"', '英文维基“伽哈达瓦拉王朝”')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R023601', 'Candradeva', '旃陀罗提婆', 1089, 1103, 'sovereign before 1089', '1089年以前已自主', 'Chandradeva'),
        ('R023602', 'Madanapāla', '摩陀那波罗', 1104, 1113, 'ransomed from the Ghaznavids', '向伽色尼纳赎', 'Madanapala'),
        ('R023603', 'Govindacandra', '戈文陀旃陀罗', 1114, 1155, 'last record 1154', '最后铭文1154年', 'Govindachandra'),
        ('R023604', 'Vijayacandra', '毗阇耶旃陀罗', 1155, 1169, 'earliest record 1168', '最早铭文1168年', 'Vijayachandra'),
        ('R023605', 'Jayacandra', '阇耶旃陀罗', 1170, 1194, 'killed at Chandawar', '死于钱达瓦尔', 'Jayachandra'),
        ('R023606', 'Hariścandra', '诃利旃陀罗', 1194, 1197, 'sovereign titles in the Kotwa inscription (1197)', '科特瓦铭文（1197年）中用君主称号', 'Harishchandra')]:
    R(GAH, rid, en, zh, s, e, MAD, lst=LG, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
# Kalachuris of Tripuri
LK = ('enwiki "Kalachuris of Tripuri"', '英文维基“特里普里的迦拉丘里”')
for rid in ['R005179', 'R005180', 'R005181', 'R005182', 'R005183', 'R005184']:
    DROP(rid, NOMDEL)
for rid, en, zh, s, e, xe, xz, ae, t in [
        ('R005185', 'Yuvarājadeva I', '尤瓦罗阇提婆一世', 915, 945, 'alias Keyuravarsha; raided far afield (CII 4)', '又名吉由罗伐沙；远袭各地（《印度铭文集成》第4卷）', 'Yuvaraja-deva I', MAHA),
        ('R005186', 'Lakṣmaṇarāja II', '罗什曼那罗阇二世', 945, 970, '', '', 'Lakshmana-raja II', MAHA),
        ('R005187', 'Śaṅkaragaṇa III', '商羯罗伽那三世', 970, 980, '', '', 'Shankaragana III', MAHA),
        ('R005188', 'Yuvarājadeva II', '尤瓦罗阇提婆二世', 980, 990, '', '', 'Yuvaraja-deva II', MAHA),
        ('R005189', 'Kokalla II', '俱迦拉二世', 990, 1015, '', '', 'Kokalla II', MAHA),
        ('R005190', 'Gāṅgeyadeva', '甘盖耶提婆', 1015, 1041, 'assumed imperial titles in the 1030s', '1030年代称帝号', 'Gangeya-deva', MAD),
        ('R005191', 'Lakṣmīkarṇa', '拉克什米迦尔那', 1041, 1073, 'alias Karna; title Chakravartin', '又名迦尔那；称转轮王', 'Lakshmi-karna', MAD),
        ('R005192', 'Yaśaḥkarṇa', '耶输迦尔那', 1073, 1123, '', '', 'Yashah-karna', MAD),
        ('R005193', 'Gayākarṇa', '迦耶迦尔那', 1123, 1153, '', '', 'Gaya-karna', MAD),
        ('R005194', 'Narasiṃha', '那罗僧诃', 1153, 1163, '', '', 'Nara-simha', MAD),
        ('R005195', 'Jayasiṃha', '阇耶僧诃', 1163, 1188, '', '', 'Jaya-simha', MAD),
        ('R005196', 'Vijayasiṃha', '毗阇耶僧诃', 1188, 1210, '', '', 'Vijaya-simha', MAD),
        ('R005197', 'Trailokyamalla', '三界摩罗', 1210, 1212, 'last record 1212', '最后铭文1212年', 'Trailokya-malla', MAD)]:
    R(KTR, rid, en, zh, s, e, t, lst=LK, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, src='enwiki;cii4_mirashi' if rid == 'R005185' else W)
# Chavdas (D7 b)
if not A7:
    LCV = ('Campbell, History of Gujarat (1896), from the Vicharasreni; enwiki "Chavda dynasty"', '坎贝尔《古吉拉特史》（1896年），据《思辨系列》；英文维基“查夫达王朝”')
    for en, zh, s, e, ae in [('Vanarāja', '伐那罗阇', 765, 780, 'Vanaraja'), ('Yogarāja', '瑜伽罗阇', 806, 841, 'Yogaraja'), ('Ratnāditya', '宝日', 842, 845, 'Ratnaditya'),
                             ('Vairisiṃha', '韦利僧诃', 845, 856, 'Vairisimha'), ('Kṣemarāja', '安乐王', 856, 880, 'Kshemaraja'), ('Cāmuṇḍa', '遮文荼', 881, 908, 'Chamunda'),
                             ('Ghāghaḍa', '伽伽达', 908, 937, 'Gaghada'), ('Sāmantasiṃha', '萨曼塔僧诃', 937, 941, 'Bhubhata')]:
        R(CHV, None, en, zh, s, e, KING, lst=LCV, cert='disputed', src='enwiki;campbell_gujarat', alt_en=ae, alt_zh=zh,
          x_en='chronicle dates (Campbell)' + ('; overthrown by Mularaja' if en.startswith('Sā') else ''), x_zh='编年所载年代（坎贝尔）' + ('；为穆拉罗阇所推翻' if en.startswith('Sā') else ''))
# adds
LT = ('enwiki "Tomaras of Delhi"', '英文维基“德里的托马拉王朝”')
R(TOM, None, 'Salavana', '萨拉瓦那', 960, '', KING, sp='floruit', lst=LT, cert='disputed', src='enwiki;ei26_bijholi', x_en='Tomara chief defeated by Simharaja (EI 26); identified by R. B. Singh with Tejapala', x_zh='为僧诃罗阇所败之托马拉首领（《印度碑铭集》第26卷）；R. B. 辛格比定为提阇波罗', alt_en='Lavana', alt_zh='罗婆那')
R(TOM, None, 'Mahīpāla', '摩醯波罗', 1043, '', KING, sp='floruit', lst=LT, cert='disputed', x_en='retook Hansi and Thanesar from the Ghaznavids; coins of the horseman-and-bull type', x_zh='自伽色尼收复汉西与塔内瑟尔；骑士与牛型钱币', alt_en='Mahipala Tomar', alt_zh='摩醯波罗')
R(TOM, None, 'Anaṅgapāla II', '阿南伽波罗二世', 1052, '', KING, sp='floruit', lst=LT, cert='disputed', x_en='founded Lal Kot; named on the iron pillar (Samvat 1109 = 1052)', x_zh='建拉尔科特；铁柱铭文提及（维克拉马纪元1109年=1052年）', alt_en='Anangpal Tomar', alt_zh='阿南伽波罗')
R(TOM, None, 'Anaṅgapāla III', '阿南伽波罗三世', '', 1155, KING, ep='circa', lst=LT, cert='disputed', x_en='probably the king defeated by Vigraharaja IV; Madanapala, Prithvipala and Chahadapala are known from coins without dates', x_zh='或即为维格拉哈罗阇四世所败之王；摩陀那波罗、普利提毗波罗与遮诃陀波罗见于无纪年之钱币', alt_en='Anangapala', alt_zh='阿南伽波罗')
LN = ('enwiki "Chahamanas of Naddula" (R. B. Singh)', '英文维基“纳杜拉的遮诃曼那”（R. B. 辛格）')
for en, zh, s, e, ae, xe, xz in [('Lakṣmaṇa', '罗什曼那', 950, 982, 'Rao Lakha', 'son of Vakpatiraja I of Shakambhari (EI 9)', '沙甘巴利筏钵提罗阇一世之子（《印度碑铭集》第9卷）'),
                                 ('Śobhita', '首毗多', 982, 986, 'Shobhita', '', ''), ('Balirāja', '跋利罗阇', 986, 990, 'Baliraja', '', ''),
                                 ('Vigrahapāla', '维格拉哈波罗', 990, 994, 'Vigrahapala', '', ''), ('Mahīndu', '摩欣度', 994, 1015, 'Mahindra', '', ''),
                                 ('Aśvapāla', '阿湿婆波罗', 1015, 1019, 'Ashvapala', '', ''), ('Ahila', '阿希拉', 1019, 1024, 'Ahila', '', ''),
                                 ('Aṇahilla', '阿纳希拉', 1024, 1055, 'Anahilla', 'defeated Bhima I and the Turks', '败毗摩一世与突厥人'),
                                 ('Bālaprasāda', '巴拉普罗萨达', 1055, 1070, 'Balaprasada', '', ''), ('Jendrarāja', '因陀罗罗阇', 1070, 1080, 'Jendraraja', '', ''),
                                 ('Pṛthvīpāla', '普利提毗波罗', 1080, 1090, 'Prithvipala', 'defeated Karna of Gujarat', '败古吉拉特之迦尔那'),
                                 ('Jojalladeva', '乔加拉提婆', 1090, 1110, 'Jojalladeva', 'occupied Anahilapataka', '占领阿纳希拉帕塔卡'),
                                 ('Āśārāja', '阿沙罗阇', 1110, 1119, 'Ashvaraja', 'dethroned by Ratnapala; then a Chaulukya vassal', '为罗陀那波罗所废；后为乔卢基藩臣'),
                                 ('Ratnapāla', '罗陀那波罗', 1119, 1132, 'Ratnapala', 'Sevadi plates (EI 9)', '塞瓦迪铜版（《印度碑铭集》第9卷）'),
                                 ('Rāyapāla', '罗耶波罗', 1132, 1145, 'Rayapala', 'dethroned by Katukaraja with Chaulukya help', '为借乔卢基之助之迦图迦罗阇所废')]:
    R(NAD, None, en, zh, s, e, MAHA, lst=LN, alt_en=ae, alt_zh=zh, x_en=xe, x_zh=xz, src='enwiki;ei9_naddula' if en in ('Lakṣmaṇa', 'Ratnapāla') else W)
LJ = ('enwiki "Chahamanas of Jalor"', '英文维基“贾洛尔的遮诃曼那”')
for en, zh, s, e, ae, xe, xz in [('Udayasiṃha', '优陀耶僧诃', 1205, 1257, 'Udaya-simha', 'enwiki 1204–1257; counted from the capture of Naddula', '英文维基作1204—1257年；自取纳杜拉起计'),
                                 ('Cācigadeva', '遮吉伽提婆', 1257, 1282, 'Chachiga-deva', '', ''),
                                 ('Sāmantasiṃha', '萨曼塔僧诃', 1282, 1305, 'Samanta-simha', 'enwiki 1282–1305, overlapping his son', '英文维基作1282—1305年，与其子重叠'),
                                 ('Kānhaḍadeva', '甘哈达提婆', 1292, 1311, 'Kanhada-deva', 'killed at the siege of Jalor', '死于贾洛尔之围'),
                                 ('Vīramadeva', '维拉摩提婆', 1311, 1311, 'Virama-deva', 'crowned during the siege; died two and a half days later', '围城中加冕，两日半后死')]:
    R(JAL, None, en, zh, s, e, MAHA, lst=LJ, alt_en=ae, alt_zh=zh, x_en=xe, x_zh=xz, ep='exact' if s == 1311 or en.startswith('Kān') else 'circa', sp='exact' if s == 1311 else 'circa')
LR = ('enwiki "Chahamanas of Ranastambhapura"', '英文维基“拉纳斯坦巴补罗的遮诃曼那”')
R(RAN, None, 'Vāgbhaṭa', '筏婆吒', 1236, '', MAHA, lst=LR, cert='disputed', x_en='recaptured Ranthambore under Razia (1236–1240); defended it in 1248 and 1253', x_zh='拉齐娅时收复伦滕波尔（1236—1240年）；1248与1253年守之', alt_en='Vagabhata', alt_zh='筏婆吒')
R(RAN, None, 'Jaitrasiṃha', '阇伊多罗僧诃', '', 1283, MAHA, lst=LR, cert='disputed', x_en='father of Hammira in the Hammira Mahakavya; the enwiki list has an unknown king and Shaktideva between Vagbhata and Hammira', x_zh='《哈米拉大诗》称为哈米拉之父；英文维基于筏婆吒与哈米拉间列一佚名之王与沙克提提婆', alt_en='Jaitra Singh', alt_zh='阇伊多罗僧诃')
R(RAN, None, 'Hammīra', '哈米拉', 1283, 1301, MAHA, lst=LR, ep='exact', x_en='acceded between 1283 and 1289; killed at the siege of Ranthambore (1301)', x_zh='1283至1289年间即位；死于伦滕波尔之围（1301年）', alt_en='Hammira-deva', alt_zh='哈米拉提婆')
LRT = ('enwiki "Kalachuris of Ratnapura"', '英文维基“拉特纳补罗的迦拉丘里”')
for en, zh, s, e, ae, xe, xz in [('Jājalladeva I', '阇阇罗提婆一世', 1110, 1120, 'Jajalla-deva I', 'reign 1090–1120; counted from his break with Tripuri (CII 4)', '在位1090—1120年；自与特里普里决裂起计（《印度铭文集成》第4卷）'),
                                 ('Ratnadeva II', '罗陀那提婆二世', 1120, 1135, 'Ratna-Deva II', 'routed Gayakarna and Chodaganga (CII 4)', '击溃迦耶迦尔那与遮陀伽伽（《印度铭文集成》第4卷）'),
                                 ('Pṛthvīdeva II', '普利提毗提婆二世', 1135, 1165, 'Prithvi-deva II', '', ''), ('Jājalladeva II', '阇阇罗提婆二世', 1165, 1168, 'Jajalla-deva II', '', ''),
                                 ('Jagaddeva', '阇伽提婆', 1168, 1178, 'Jagad-deva', '', ''), ('Ratnadeva III', '罗陀那提婆三世', 1178, 1200, 'Ratna-deva III', '', ''),
                                 ('Pratāpamalla', '波罗多波摩罗', 1200, 1225, 'Pratapa-malla', 'last confirmed king of the line', '本系最后可证之王')]:
    R(RAT, None, en, zh, s, e, MAHA, lst=LRT, alt_en=ae, alt_zh=zh, x_en=xe, x_zh=xz, src='enwiki;cii4_mirashi' if 'CII' in xe else W)
if YAJ:
    LY = ('EI 31 (Sircar); enwiki "Yajvapala dynasty"', '《印度碑铭集》第31卷（锡尔卡尔）；英文维基“亚贾瓦帕拉王朝”')
    for en, zh, s, e, sp_, ep_, xe, xz, ae in [('Cāhaḍadeva', '遮诃陀提婆', 1235, '', 'circa', 'unknown', 'Chahar-i Ajari of Minhaj; coins dated 1237–1254', '明哈吉之遮哈尔-伊-阿贾里；钱币纪年1237—1254年', 'Chahada-deva'),
                                               ('Nṛvarman', '那罗跋摩', 1255, '', 'floruit', 'unknown', 'son of Chahada, between him and Asalla (EI 31, EI 33)', '遮诃陀之子，在其与阿萨罗之间（《印度碑铭集》第31、33卷）', 'Nrivarman'),
                                               ('Āsalladeva', '阿萨罗提婆', 1257, '', 'floruit', 'unknown', 'records from 1257; coins to 1279', '铭文自1257年起；钱币至1279年', 'Asalla-deva'),
                                               ('Gopāla', '瞿波罗', 1279, 1289, 'circa', 'circa', 'records 1279–1289; fought the Chandela Viravarman (1281)', '铭文1279—1289年；与昌德拉之维拉跋摩交战（1281年）', 'Gopala-deva'),
                                               ('Gaṇapati', '迦那钵底', '', 1298, 'unknown', 'floruit', 'last record 26 September 1298', '最后铭文1298年9月26日', 'Ganapati-deva')]:
        R(YAJ, None, en, zh, s, e, KING, sp=sp_, ep=ep_, lst=LY, src='enwiki;ei31_yajvapala', x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W):
    first = True
    for sp_ in d.spans(pid):
        a, b = max(int(s), int(sp_['start'])), min(int(e), int(sp_['end']))
        if a > b:
            continue
        kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision='circa', end_precision='circa').items() if v}
        d.add_attribute(pid, attr, val, role, start=a, end=b, is_primary=primary if first else 'false', source=src, **kw)
        first = False
def span_all(pid):
    sp_ = d.spans(pid)
    return int(sp_[0]['start']), int(sp_[-1]['end'])
ABS = 'gov.mon.absolute'
HIN, JAIN, SKT = 'rel.hinduism', 'rel.jainism', 'lang.sanskrit'
def basic(pid, seats, rels, eth, enote=('', ''), ecert='probable', langs=None, gnote=('Hereditary kings', '世袭国王')):
    s0, e0 = span_all(pid)
    att(pid, 'government_type', ABS, '', s0, e0, nen=gnote[0], nzh=gnote[1])
    for i, (seat, a, b, nen, nzh) in enumerate(seats):
        att(pid, 'capital', seat, 'seat', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert='disputed')
    for i, (val, a, b, nen, nzh, cert) in enumerate(rels):
        att(pid, 'religion', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(langs or [L_SK]):
        att(pid, 'language', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    att(pid, 'ethnic_group', eth, 'ruling', s0, e0, nen=enote[0], nzh=enote[1], cert=ecert)
L_SK = (SKT, None, None, 'Sanskrit inscriptions and court literature', '梵语铭文与宫廷文学', 'probable')
HINR = lambda en, zh: (HIN, None, None, en, zh, 'probable')
RAJ = ('a Rajput clan (Chahamana); Rajasthani-speaking country', '拉其普特氏族（遮诃曼那）；讲拉贾斯坦语之地区')
basic(SHA, [('place.shakambhari', None, 1113, 'Śākambharī (Sambhar)', '沙甘巴利（萨姆巴尔）'), ('place.ajayameru', 1113, None, 'Ajayameru (Ajmer), from Ajayaraja II', '自阿阇耶罗阇二世起之阿阇耶梅鲁（阿杰梅尔）')],
      [HINR('Shaiva kings (Harshanatha), with Jain patronage', '湿婆派诸王（诃利沙那特），兼赞助耆那教')], 'eth.rajasthani', RAJ, 'disputed')
basic(PRA, [('place.ujjayini', None, 816, 'Ujjayini (Avanti) or the Bhinmal–Jalor country; disputed', '邬阇衍那（阿槃提）或宾马尔—贾洛尔一带；有争议'), ('place.kanyakubja', 816, None, 'Kanyakubja (Kannauj), from Nagabhata II', '自那伽婆吒二世起之曲女城')],
      [HINR('Vaishnava and Shaiva kings; Jain temples at Osian', '毗湿奴派与湿婆派诸王；奥西安之耆那神庙')], 'eth.indo_aryan')
basic(CHA, [('place.khajuraho', None, None, 'Khajuraho', '克久拉霍'), ('place.mahoba', 1100, None, 'Mahotsava-nagara (Mahoba), the later capital, with the forts of Kalanjara and Ajaigarh', '后期都城摩诃俱娑婆城（马霍巴），兼迦兰阇罗与阿杰格尔堡')],
      [HINR('Shaiva and Vaishnava kings; Jain temples at Khajuraho', '湿婆派与毗湿奴派诸王；克久拉霍之耆那神庙')], 'eth.indo_aryan')
for pid_ in [PAR] + ([PAR2] if not A4 else []):
    basic(pid_, [('place.dhar', None, 1260, 'Dhārā (Dhar)', '达拉（达尔）'), ('place.mandu', 1260, None, 'Maṇḍapadurga (Mandu), from Jaitugi or Jayavarman II', '自阇伊图吉或阇耶跋摩二世起之曼达帕杜尔伽（曼杜）')],
          [HINR('Shaiva kings, patrons of Jain scholars', '湿婆派诸王，赞助耆那学者')], 'eth.indo_aryan')
basic(CHL, [('place.anahilavada', None, None, 'Aṇahilavāḍa (Patan)', '阿纳希拉瓦达（帕坦）')],
      [HINR('Shaiva kings', '湿婆派诸王'), (JAIN, 1143, 1172, 'Kumarapala, a Jain lay follower under Hemachandra, forbade animal sacrifice', '鸠摩罗波罗从金月为耆那在家信徒，禁止牲祭', 'probable')], 'eth.indo_aryan')
if not A5:
    basic(VAG, [('place.anahilavada', None, None, 'Aṇahilavāḍa (Patan) and Dholka', '阿纳希拉瓦达（帕坦）与多尔卡')], [HINR('Shaiva and Vaishnava kings', '湿婆派与毗湿奴派诸王')], 'eth.indo_aryan')
basic(GAH, [('place.kasi', None, None, 'Vārāṇasī', '瓦拉纳西'), ('place.kanyakubja', None, None, 'Kanyakubja (Kannauj), held for a time', '一度据曲女城')],
      [HINR('Vaishnava kings; Buddhist queens', '毗湿奴派诸王；信佛之王后')], 'eth.indo_aryan')
basic(KTR, [('place.tripuri', None, None, 'Tripurī (Tewar)', '特里普里（特瓦尔）')], [HINR('Shaiva kings with Pashupata preceptors', '湿婆派诸王，以兽主派为国师')], 'eth.indo_aryan')
if not A7:
    basic(CHV, [('place.anahilavada', None, None, 'Aṇahilavāḍa (Patan)', '阿纳希拉瓦达（帕坦）')], [HINR('Hindu kings with Jain patronage in the chronicles', '编年所载兼赞助耆那之印度教诸王')], 'eth.indo_aryan')
basic(TOM, [('place.delhi', None, None, 'Dhillikā (Delhi; the Lal Kot citadel)', '德利卡（德里；拉尔科特内城）')], [HINR('Hindu kings', '印度教诸王')], 'eth.indo_aryan')
basic(NAD, [('place.naddula', None, None, 'Naḍḍula (Nadol)', '纳杜拉（纳多尔）')], [HINR('Hindu kings with Jain patronage', '兼赞助耆那之印度教诸王')], 'eth.rajasthani', RAJ, 'disputed')
basic(JAL, [('place.javalipura', None, None, 'Jāvālipura (Jalor)', '贾瓦利补罗（贾洛尔）')], [HINR('Hindu kings with Jain patronage', '兼赞助耆那之印度教诸王')], 'eth.rajasthani', RAJ, 'disputed')
basic(RAN, [('place.ranastambhapura', None, None, 'Raṇastambhapura (Ranthambore)', '拉纳斯坦巴补罗（伦滕波尔）')], [HINR('Hindu kings', '印度教诸王')], 'eth.rajasthani', RAJ, 'disputed')
basic(RAT, [('place.ratnapura', None, None, 'Ratnapura (Ratanpur)', '拉特纳补罗（拉坦普尔）')], [HINR('Shaiva kings', '湿婆派诸王')], 'eth.indo_aryan')
if YAJ:
    basic(YAJ, [('place.nalapura', None, None, 'Nalapura (Narwar)', '那罗补罗（纳尔瓦尔）')], [HINR('Hindu kings', '印度教诸王')], 'eth.indo_aryan')

# ------------------------------------------------------------------ 7. events (§4a)
def _in(pid, s, e):
    return any(not (e < int(x['start']) or s > int(x['end'] or 9999)) for x in d.spans(pid))
def _ok_mark(pid, mark, s, e):
    if mark == 'start':
        return any(s <= int(x['start']) <= e for x in d.spans(pid))
    if mark == 'end':
        return any(s <= int(x['end']) <= e for x in d.spans(pid) if x['end'])
    if mark == 'phase':
        return any(s <= int(x['start']) <= e for x in d.phases(pid))
    return True
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = []
    for pid, role, mark in links:
        if not pid or not any(p['polity_id'] == pid for p in d.t['polities']) or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    if not any(p in BATCH for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable'); kw.setdefault('start_precision', 'circa'); kw.setdefault('end_precision', 'circa')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
def LK_(eid, pid, role, mark=''):
    e_ = d.event(eid); s, e = int(e_['start']), int(e_['end'] or e_['start'])
    if not _in(pid, s, e):
        return
    d.link_event(eid, pid, role, mark if (mark and _ok_mark(pid, mark, s, e)) else '', source=W)
EVS = []
E = EVS.append
# Chahamanas and Tomaras
E(ev('Simharaja\'s war with the Tomaras', '僧诃罗阇与托马拉之战', 'evt.war', 944, 960, [(SHA, 'party', 'start'), (TOM, 'party', 'start')],
     'Simharaja of Shakambhari, the first of his house to style himself Maharajadhiraja, defeated the Tomara chief Salavana (Harsha and Bijholi inscriptions).', '沙甘巴利之僧诃罗阇为其家首位称王中之王者，败托马拉首领萨拉瓦那（哈尔沙与比约利铭文）。', src='enwiki;ei26_bijholi', certainty='disputed'))
E(ev('Bhoja\'s invasion of the Chahamana kingdom', '博哲入侵遮诃曼那王国', 'evt.invasion', 1040, 1040, [(PAR, 'party', ''), (SHA, 'affected', 'phase'), (NAD, 'party', '')],
     'The Paramara Bhoja killed the Chahamana Viryarama and probably held Shakambhari for a short time; Chamundaraja restored Chahamana rule, perhaps with Naddula help, and the Naddula king Anahilla killed Bhoja\'s general Sadha.', '帕拉玛拉之博哲杀遮诃曼那之维耶罗摩，或短暂据沙甘巴利；遮文荼罗阇或借纳杜拉之助恢复遮诃曼那统治，纳杜拉王阿纳希拉杀博哲将领萨达。', certainty='disputed'))
E(ev('Hindu recovery of Hansi and Thanesar', '印度教诸王收复汉西与塔内瑟尔', 'evt.war', 1043, 1043, [(TOM, 'party', 'phase'), (GHA, 'affected', '')],
     'A coalition of Hindu kings, among them the Tomara Mahipala of Delhi, expelled the Ghaznavid governors from Hansi, Thanesar and other places (1043).', '德里托马拉之摩醯波罗等印度教诸王联合逐伽色尼总督出汉西、塔内瑟尔等地（1043年）。', certainty='disputed'))
E(ev('Vigraharaja IV\'s conquest of Delhi', '维格拉哈罗阇四世征服德里', 'evt.invasion', 1150, 1155, [(SHA, 'party', ''), (TOM, 'affected', 'end')],
     'Vigraharaja IV took Dhillika (Delhi) and Ashika (Hansi) from the Tomaras (Bijholi inscription), carrying the Chahamana kingdom to the Himalayan foothills (Delhi-Shivalik pillar inscription, 1164).', '维格拉哈罗阇四世自托马拉手中取德利卡（德里）与阿西卡（汉西）（比约利铭文），遮诃曼那王国北达喜马拉雅山麓（德里-西瓦利克柱铭，1164年）。', certainty='disputed'))
E(ev('First Battle of Tarain', '第一次塔拉因之战', 'evt.battle', 1191, 1191, [(SHA, 'party', ''), (GHU, 'party', '')],
     'Prithviraja III defeated Muhammad of Ghor near Tarain (Taraori), who was wounded and withdrew.', '普利色毗罗阇三世于塔拉因（塔拉奥里）附近败古尔之穆罕默德，后者负伤而退。'))
E(ev('Second Battle of Tarain', '第二次塔拉因之战', 'evt.battle', 1192, 1192, [(GHU, 'party', ''), (SHA, 'affected', 'end')],
     'Muhammad of Ghor defeated Prithviraja III at Tarain; the Chahamana king was captured and executed, and Ajmer and Delhi passed to the Ghurids.', '古尔之穆罕默德于塔拉因败普利色毗罗阇三世；遮诃曼那王被俘处死，阿杰梅尔与德里归于古尔。', certainty='certain', src='enwiki;ei26_bijholi'))
E(ev('Prithviraja III\'s sack of Mahoba', '普利色毗罗阇三世劫掠马霍巴', 'evt.invasion', 1182, 1183, [(SHA, 'party', ''), (CHA, 'affected', '')],
     'Prithviraja III invaded the Chandela kingdom and sacked Mahoba (Madanpur inscriptions); Paramardi took refuge in Kalanjara and later restored his rule.', '普利色毗罗阇三世入侵昌德拉王国，劫掠马霍巴（马丹普尔铭文）；波罗摩尔迪避入迦兰阇罗，后复其统治。'))
# Pratiharas
E(ev('Nagabhata I\'s victory over the Arabs', '那伽婆吒一世胜阿拉伯人', 'evt.war', 730, 740, [(PRA, 'party', 'start'), (UMA, 'affected', '')],
     'Nagabhata I checked the Umayyad governors of Sindh, who were raiding Rajasthan, Malwa and Gujarat (Gwalior inscription of Mihira Bhoja: he "crushed the large army of the powerful Mlechchha king").', '那伽婆吒一世遏阻袭掠拉贾斯坦、摩腊婆与古吉拉特之信德倭马亚总督（米希拉·博哲之瓜廖尔铭文：“粉碎强大蔑戾车王之大军”）。', certainty='disputed'))
E(ev('Nagabhata II\'s conquest of Kannauj', '那伽婆吒二世征服曲女城', 'evt.invasion', 810, 816, [(PRA, 'party', 'phase'), (PAL, 'affected', '')],
     'Nagabhata II took Kannauj from Chakrayudha, the Pala nominee, and made it the Pratihara capital, ending the first round of the tripartite struggle.', '那伽婆吒二世自波罗所立之轮杖手中取曲女城，以为普腊蒂哈腊之都，结束三方争霸之第一轮。'))
LK_('E01839', PRA, 'affected', 'phase')
E(ev('Mahmud of Ghazni\'s capture of Kannauj', '伽色尼之马哈茂德攻取曲女城', 'evt.invasion', 1018, 1019, [(GHA, 'party', ''), (PRA, 'affected', 'phase'), (CHA, 'party', '')],
     'Mahmud of Ghazni took Kannauj; the Pratihara Rajyapala fled and submitted, and the Chandela Vidyadhara then killed him and set his son Trilochanapala on the throne.', '伽色尼之马哈茂德取曲女城；普腊蒂哈腊之罗阇波罗出逃而降，昌德拉之维迪亚达拉遂杀之，立其子三目波罗。'))
# Chandelas
E(ev('Yashovarman\'s capture of Kalanjara', '耶输跋摩攻取迦兰阇罗', 'evt.siege', 940, 950, [(CHA, 'party', 'start'), (RAS, 'affected', '')],
     'The Chandela Yashovarman took the fortress of Kalanjara, held by the Rashtrakuta Krishna III since about 935 (EI 29); his successors styled themselves lords of Kalanjara.', '昌德拉之耶输跋摩攻取约935年起为罗湿陀罗拘陀克里希纳三世所据之迦兰阇罗堡（《印度碑铭集》第29卷）；其继承者自号迦兰阇罗之主。', src='enwiki;ei29_maser', certainty='disputed'))
E(ev('Qutb al-Din Aibak\'s capture of Kalanjara', '库特布丁·艾伊拜克攻取迦兰阇罗', 'evt.siege', 1202, 1203, [(GHU, 'party', ''), (CHA, 'affected', 'phase')],
     'Qutb al-Din Aibak besieged Kalanjara; Paramardi surrendered and promised tribute but died, and his minister\'s resistance was overcome (Taj al-Maasir).', '库特布丁·艾伊拜克围迦兰阇罗；波罗摩尔迪投降许贡而卒，其大臣之抵抗被平定（《光荣之冠》）。'))
E(ev('Kalachuri occupation of the Chandela east', '迦拉丘里占领昌德拉东部', 'evt.invasion', 1035, 1070, [(KTR, 'party', ''), (CHA, 'affected', 'phase')],
     'After Vidyadhara\'s death Gangeyadeva took the eastern Chandela lands, and Lakshmikarna subjugated Devavarman, until Kirtivarman defeated him in the 1070s.', '维迪亚达拉死后甘盖耶提婆取昌德拉东部之地，拉克什米迦尔那制服天跋摩，至1070年代为吉帝跋摩所败。', certainty='disputed'))
# Paramaras
LK_('E01841', PAR, 'party', 'start')
E(ev('Bhoja\'s death and the Chaulukya–Kalachuri invasion of Malwa', '博哲之死与乔卢基—迦拉丘里入侵摩腊婆', 'evt.invasion', 1055, 1056, [(CHL, 'party', ''), (KTR, 'party', ''), (PAR, 'affected', 'phase')],
     'Bhima I of Gujarat and Lakshmikarna attacked Malwa from opposite sides as Bhoja died; Lakshmikarna held the kingdom briefly until Jayasimha I recovered it with Chalukya help.', '博哲死时，古吉拉特之毗摩一世与拉克什米迦尔那自两面攻摩腊婆；拉克什米迦尔那短暂据之，至阇耶僧诃一世借遮娄其之助收复。', certainty='disputed'))
E(ev('Jayasimha Siddharaja\'s conquest of Malwa', '阇耶僧诃·悉陀罗阇征服摩腊婆', 'evt.invasion', 1135, 1136, [(CHL, 'party', ''), (PAR, 'affected', ''), (NAD, 'party', ''), (SHA, 'party', '')],
     'Jayasimha Siddharaja, with the Naddula Asharaja and the Shakambhari Arnoraja, defeated Naravarman and Yashovarman and annexed Malwa with Dhara.', '阇耶僧诃·悉陀罗阇偕纳杜拉之阿沙罗阇与沙甘巴利之阿尔诺罗阇，败那罗跋摩与耶输跋摩，兼并摩腊婆与达拉。'))
E(ev('Kumarapala\'s conquest of Malwa', '鸠摩罗波罗征服摩腊婆', 'evt.invasion', 1143, 1150, [(CHL, 'party', ''), (PAR, 'affected', 'end' if not A4 else '')],
     'Kumarapala defeated the usurper Ballala, who had taken Malwa from the Paramara Jayavarman I, and made Malwa a Chaulukya province; Ballala was killed by the Abu Paramara Yashodhavala.', '鸠摩罗波罗败自帕拉玛拉阇耶跋摩一世手中夺取摩腊婆之篡位者巴拉拉，以摩腊婆为乔卢基行省；巴拉拉为阿布帕拉玛拉之耶输陀跋罗所杀。', certainty='disputed'))
E(ev('Vindhyavarman\'s restoration of Paramara rule', '文提耶跋摩恢复帕拉玛拉统治', 'evt.restoration', 1175, 1176, [(PAR2, 'party', 'start'), (CHL, 'affected', '')],
     'Vindhyavarman, son of Jayavarman I, defeated the Chaulukya Mularaja II and re-established Paramara sovereignty in Malwa.', '阇耶跋摩一世之子文提耶跋摩败乔卢基之穆拉罗阇二世，于摩腊婆重建帕拉玛拉主权。', certainty='disputed'))
E(ev('Iltutmish\'s raid on Bhilsa and Ujjain', '伊勒图特米什袭比尔萨与乌贾因', 'evt.invasion', 1233, 1235, [(DEL, 'party', ''), (PAR2, 'affected', 'phase')],
     'Iltutmish took Bhilsa and sacked Ujjain, destroying the Mahakala temple; Devapala defeated the Sultanate governor and recovered Bhilsa.', '伊勒图特米什取比尔萨，劫乌贾因，毁大黑天神庙；天护败苏丹国总督，收复比尔萨。'))
E(ev('Alauddin Khalji\'s conquest of Malwa', '阿拉丁·卡尔吉征服摩腊婆', 'evt.invasion', 1305, 1305, [(DEL, 'party', ''), (PAR2, 'affected', 'end')],
     'The army of Alauddin Khalji under Ayn al-Mulk Multani defeated and killed the Paramara Mahalakadeva and took Mandu.', '阿拉丁·卡尔吉之将艾因·穆勒克·穆尔塔尼之军败杀帕拉玛拉之摩诃罗迦提婆，取曼杜。', certainty='certain'))
# Chaulukyas
E(ev('Mularaja\'s seizure of Anahilavada', '穆拉罗阇夺取阿纳希拉瓦达', 'evt.coup', 940, 942, [(CHL, 'party', 'start'), (CHV, 'affected', 'end')],
     'Mularaja, a nephew of the last Chavda ruler Samantasimha, seized the throne of Anahilavada and founded the Chaulukya dynasty.', '查夫达末王萨曼塔僧诃之外甥穆拉罗阇夺取阿纳希拉瓦达王位，开创乔卢基王朝。', src='enwiki;campbell_gujarat', certainty='disputed'))
E(ev('Mahmud of Ghazni\'s raid on Somnath', '伽色尼之马哈茂德袭掠索姆纳特', 'evt.invasion', 1025, 1026, [(GHA, 'party', ''), (CHL, 'affected', '')],
     'Mahmud of Ghazni crossed the desert, sacked Anahilavada and the Somnath temple while Bhima I fled to Kanthkot, and returned through Sindh.', '伽色尼之马哈茂德越沙漠，劫掠阿纳希拉瓦达与索姆纳特神庙，毗摩一世逃往坎特科特，马哈茂德经信德回师。', certainty='certain'))
E(ev('Battle of Kasahrada', '卡萨赫拉达之战', 'evt.battle', 1178, 1178, [(CHL, 'party', ''), (GHU, 'affected', '')],
     'A Chaulukya army under the young Mularaja II, with the feudatories of Naddula, Jalor and Abu, defeated Muhammad of Ghor near Mount Abu.', '乔卢基军奉幼主穆拉罗阇二世，偕纳杜拉、贾洛尔与阿布之藩臣，于阿布山附近败古尔之穆罕默德。', certainty='certain'))
E(ev('Qutb al-Din Aibak\'s sack of Anahilavada', '库特布丁·艾伊拜克劫掠阿纳希拉瓦达', 'evt.invasion', 1197, 1197, [(GHU, 'party', ''), (CHL, 'affected', '')],
     'Qutb al-Din Aibak defeated the Chaulukyas and sacked Anahilavada (February 1197); Lavanaprasada and Shridhara recovered the capital by 1201.', '库特布丁·艾伊拜克败乔卢基，劫阿纳希拉瓦达（1197年2月）；拉瓦纳普罗萨达与室利陀罗至1201年收复都城。', start_month=2, start_day=4, start_precision='exact', end_precision='exact'))
E(ev('Vaghela accession of Visaladeva', '瓦格拉之维沙拉提婆即位', 'evt.succession', 1244, 1244, [(CHL, 'party', 'phase' if A5 else 'end'), (VAG, 'party', 'start')],
     'Visaladeva, grandson of the Vaghela general Lavanaprasada, took the throne of Gujarat after Tribhuvanapala, the last of the main Chaulukya line.', '瓦格拉将领拉瓦纳普罗萨达之孙维沙拉提婆于乔卢基正系末王三界护之后登古吉拉特王位。', certainty='disputed'))
E(ev('Alauddin Khalji\'s conquest of Gujarat', '阿拉丁·卡尔吉征服古吉拉特', 'evt.invasion', 1299, 1304, [(DEL, 'party', ''), (VAG if not A5 else CHL, 'affected', 'end')],
     'Alauddin Khalji\'s generals Ulugh Khan and Nusrat Khan raided Gujarat (1299) and, in a second invasion, drove out Karna II (1304).', '阿拉丁·卡尔吉之将乌卢格汗与努斯拉特汗袭掠古吉拉特（1299年），第二次入侵逐出迦尔那二世（1304年）。', certainty='certain'))
# Gahadavalas and Kalachuris
E(ev('Chandradeva\'s capture of the Varanasi country', '旃陀罗提婆取瓦拉纳西一带', 'evt.invasion', 1080, 1090, [(GAH, 'party', 'start'), (KTR, 'affected', '')],
     'Chandradeva took the Varanasi region from the Kalachuris of Tripuri, probably from Yashahkarna, after the deaths of Bhoja and Karna.', '旃陀罗提婆于博哲与迦尔那死后自特里普里迦拉丘里——或自耶输迦尔那——手中取瓦拉纳西一带。', certainty='disputed'))
E(ev('Battle of Chandawar', '钱达瓦尔之战', 'evt.battle', 1194, 1194, [(GHU, 'party', ''), (GAH, 'affected', '')],
     'Muhammad of Ghor and Qutb al-Din Aibak defeated and killed Jayachandra near the Yamuna; the Ghurids then sacked Varanasi.', '古尔之穆罕默德与库特布丁·艾伊拜克于亚穆纳河附近败杀阇耶旃陀罗；古尔遂劫瓦拉纳西。', certainty='certain'))
E(ev('Yuvarajadeva I\'s raids', '尤瓦罗阇提婆一世之远袭', 'evt.war', 915, 945, [(KTR, 'party', 'start')],
     'Yuvarajadeva I raided Gauda, Karnata, Lata, Kashmir and Kalinga (Bilhari inscription; Rajashekhara\'s Viddhasalabhanjika) and fought the Rashtrakuta prince Krishna III (CII 4).', '尤瓦罗阇提婆一世袭掠高达、卡纳塔、罗吒、克什米尔与羯陵伽（比尔哈里铭文；王顶《雕像》），并与罗湿陀罗拘陀王子克里希纳三世交战（《印度铭文集成》第4卷）。', src='enwiki;cii4_mirashi', certainty='disputed'))
E(ev('Jajalladeva I\'s break with Tripuri', '阇阇罗提婆一世与特里普里决裂', 'evt.independence', 1105, 1114, [(RAT, 'party', 'start'), (KTR, 'affected', ''), (SOM, 'affected', '')],
     'Jajalladeva I of Ratnapura repudiated Tripuri overlordship, coined gold in his own name, deposed the king of Utkala (before 1113) and defeated the Chindaka Naga Someshvara (1114).', '拉特纳补罗之阇阇罗提婆一世否认特里普里之宗主，以己名铸金币，废乌特卡拉之王（1113年以前），并败金达卡那伽之苏美湿伐罗（1114年）。', src='enwiki;cii4_mirashi', certainty='disputed'))
E(ev('Ratnadeva II\'s defeat of Chodaganga', '罗陀那提婆二世败遮陀伽伽', 'evt.battle', 1128, 1132, [(RAT, 'party', ''), (EGA, 'affected', '')],
     'Ratnadeva II repulsed the invasion of Anantavarman Chodaganga with a crushing defeat (c. 1130) and routed an army sent by Gayakarna of Tripuri (CII 4).', '罗陀那提婆二世大败阿难多跋摩·遮陀伽伽之入侵（约1130年），并击溃特里普里迦耶迦尔那所遣之军（《印度铭文集成》第4卷）。', src='enwiki;cii4_mirashi', certainty='disputed'))
# Naddula, Jalor, Ranthambore, Narwar
E(ev('Katukaraja\'s capture of Naddula', '迦图迦罗阇取纳杜拉', 'evt.coup', 1145, 1145, [(NAD, 'affected', 'end'), (CHL, 'party', '')],
     'Katukaraja, son of the exiled Asharaja, dethroned Rayapala with the help of the Chaulukya Kumarapala; his brother Alhanadeva ruled as a Chaulukya vassal.', '流亡之阿沙罗阇之子迦图迦罗阇借乔卢基鸠摩罗波罗之助废罗耶波罗；其弟阿兰那提婆为乔卢基藩臣。', certainty='disputed'))
E(ev('Udayasimha\'s capture of Naddula', '优陀耶僧诃取纳杜拉', 'evt.war', 1205, 1210, [(JAL, 'party', 'start')],
     'Udayasimha of Jalor took Naddula, probably from the Delhi forces of Aram Shah, and went on to conquer Mandor and Barmer.', '贾洛尔之优陀耶僧诃取纳杜拉——或自阿拉姆沙之德里军手中——继而征服曼多尔与巴尔梅尔。', certainty='disputed'))
E(ev('Siege of Jalore', '贾洛尔之围', 'evt.siege', 1311, 1311, [(DEL, 'party', ''), (JAL, 'affected', 'end')],
     'Alauddin Khalji\'s army took Jalor; Kanhadadeva and his son Viramadeva were killed.', '阿拉丁·卡尔吉之军取贾洛尔；甘哈达提婆及其子维拉摩提婆被杀。', certainty='certain'))
E(ev('Vagbhata\'s recapture of Ranthambore', '筏婆吒收复伦滕波尔', 'evt.war', 1236, 1240, [(RAN, 'party', 'start'), (DEL, 'affected', '')],
     'Vagbhata retook Ranthambore, captured by Iltutmish in 1226, during the reign of Razia, and repulsed Delhi attacks in 1248 and 1253.', '筏婆吒于拉齐娅在位时收复1226年为伊勒图特米什所取之伦滕波尔，并于1248与1253年击退德里之攻。', certainty='disputed'))
E(ev('Siege of Ranthambore (1301)', '伦滕波尔之围（1301年）', 'evt.siege', 1301, 1301, [(DEL, 'party', ''), (RAN, 'affected', 'end')],
     'Alauddin Khalji besieged Ranthambore after Ulugh Khan\'s repulse and took it in July 1301; Hammira was killed.', '乌卢格汗受挫后阿拉丁·卡尔吉亲围伦滕波尔，1301年7月克之；哈米拉被杀。', certainty='certain'))
E(ev('Chahadadeva\'s ambush of Nusrat al-Din Taisi', '遮诃陀提婆伏击努斯拉特丁·泰西', 'evt.battle', 1235, 1235, [(YAJ, 'party', 'start'), (DEL, 'affected', '')],
     'Chahadadeva of Narwar ambushed the army of Iltutmish\'s governor of Gwalior returning from the Chandela country, which defended itself with difficulty (Minhaj al-Siraj).', '纳尔瓦尔之遮诃陀提婆伏击伊勒图特米什之瓜廖尔总督自昌德拉国回师之军，其勉强自保（明哈吉）。', src='enwiki;ei31_yajvapala', certainty='disputed'))
E(ev('Battle of the Valuva river', '瓦卢瓦河之战', 'evt.battle', 1281, 1281, [(YAJ, 'party', ''), (CHA, 'party', '')],
     'The Yajvapala Gopala and the Chandela Viravarman fought near Narwar (28 March 1281 in the Bangla inscription); both sides claimed victory (CII 7).', '亚贾瓦帕拉之瞿波罗与昌德拉之维拉跋摩战于纳尔瓦尔附近（班格拉铭文作1281年3月28日）；双方皆称胜（《印度铭文集成》第7卷）。', src='enwiki;cii7_yajvapala', certainty='disputed'))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Pratiharas of Mandavyapura', '曼达维亚补罗的普腊蒂哈腊', 550, 861, 'i5_v3', PRA,
   'The Pratiharas of Mandor and Merta, known from the Jodhpur inscription of Bauka (837) and the Ghatiyala inscriptions of Kakkuka (861), which give a genealogy from Harichandra (c. 550 by Majumdar\'s reckoning). Kakka fought at Mudgagiri in the campaign of his overlord Nagabhata II, and the family appears as a feudatory of the imperial Pratiharas; Kakkuka is its last known king and the kingdom then became part of the imperial domain. No datable independent period (R1 a) (S151 C082 test, recorded in S160)',
   '曼多尔与梅尔塔之普腊蒂哈腊，见于包迦之焦特布尔铭文（837年）与迦俱迦之伽蒂亚拉铭文（861年），所载世系始于诃利旃陀罗（依马宗达推算约550年）。迦迦于其宗主那伽婆吒二世之征战中战于蒙伽吉利，此家为帝国普腊蒂哈腊之藩臣；迦俱迦为其最后所知之王，其后王国并入帝国领地。无可断代之独立时期（R1 a）（S151 C082检验，S160记录）')
XC('Kachchhapaghatas (Gwalior, Dubkund, Narwar)', '卡查帕加塔王朝（瓜廖尔、杜布昆德、纳尔瓦尔）', 950, 1196, 'i5_v3', CHA,
   'Three branches at Gwalior, Dubkund and Narwar, feudatories of the Pratiharas and then of the Chandelas (Vajradaman served Dhanga and Vidyadhara; the Dubkund branch acknowledged Vidyadhara, EI 31). enwiki says the Gwalior branch probably gave up its allegiance after 1035, and the Narwar king Virasimha used the title Maharajadhiraja (1120–1121), but no independent source read dates a lasting independent period; kept as recorded in S151 (C084). Sulakshanapala paid tribute to Qutb al-Din Aibak, who took Gwalior in 1196. A later screen may test the Gwalior branch 1035–1196 (S160)',
   '瓜廖尔、杜布昆德与纳尔瓦尔三支，先为普腊蒂哈腊、后为昌德拉之藩臣（伐阇罗陀曼事丹伽与维迪亚达拉；杜布昆德支承认维迪亚达拉，《印度碑铭集》第31卷）。英文维基谓瓜廖尔支或于1035年后放弃臣属，纳尔瓦尔王维罗僧诃用王中之王之号（1120—1121年），然所读独立资料未能断定持久之独立时期；维持S151之记录（C084）。苏拉克沙那波罗向1196年取瓜廖尔之库特布丁·艾伊拜克纳贡。日后可检验瓜廖尔支1035—1196年（S160）', src='enwiki;ei31_hariraja')
XC('Khayaravalas (Japila)', '卡亚拉瓦拉王朝（贾皮拉）', 1050, 1200, 'i5_v3', GAH,
   'A family of chiefs at Japila in southern Bihar who ruled as feudatories of the Gahadavalas (enwiki); no independent period (R1 a) (S151 C092, recorded in S160)',
   '比哈尔南部贾皮拉之首领家族，为伽哈达瓦拉藩臣（英文维基）；无独立时期（R1 a）（S151 C092，S160记录）')
if not A6:
    XC('Yajvapalas of Narwar', '纳尔瓦尔的亚贾瓦帕拉', 1235, 1298, 'i5_v3', DEL,
       'The Jajapella kings of Narwar (Chahada, Nrivarman, Asalla, Gopala, Ganapati), who ambushed the Delhi army (1235), coined in their own name (1237–1279) and fought the Chandelas, are recorded (S160 D6 b): the house rose between the Chandelas and the Sultanate, whose general Balban defeated Chahada in 1251, and its end is undated (EI 31; CII 7) (S151 C091 test, recorded in S160)',
       '纳尔瓦尔之贾贾佩拉诸王（遮诃陀、那罗跋摩、阿萨罗、瞿波罗、迦那钵底）伏击德里军（1235年），以己名铸钱（1237—1279年），与昌德拉作战，然记录之（S160 D6 b）：此家兴于昌德拉与苏丹国之间，苏丹国将领巴尔班1251年败遮诃陀，其终结无确年（《印度碑铭集》第31卷；《印度铭文集成》第7卷）（S151 C091检验，S160记录）', src='enwiki;ei31_yajvapala')
if A7:
    XC('Chavda dynasty (Anahilavada)', '查夫达王朝（阿纳希拉瓦达）', 765, 941, 'i5_v3', PRA,
       'The Chavda (Chapotkata) kings of Anahilavada from Vanaraja (installed 765, Vicharasreni) to Samantasimha, overthrown by Mularaja (c. 941), are known only from chronicles of the Chaulukya period with conflicting lists; no contemporary record names them (Campbell). Campbell concludes that they "probably were never more than feudatories of the Bhinmal kings", and EI 19 notes that the Chapotkatas of Patan acknowledged the overlordship of the Pratiharas of Kannauj. The polity P00295 (legacy, 690–942) is removed (S160 D7 a, R1 a)',
       '阿纳希拉瓦达之查夫达（遮波迦吒）诸王，自伐那罗阇（765年即位，《思辨系列》）至为穆拉罗阇所推翻之萨曼塔僧诃（约941年），仅见于乔卢基时期之编年，王表互相抵牾；无同时代记载提及之（坎贝尔）。坎贝尔断其“或从未逾宾马尔诸王之藩臣”，《印度碑铭集》第19卷谓帕坦之遮波迦吒承认曲女城普腊蒂哈腊之宗主。旧政权P00295（690—942年）移除（S160 D7 a，R1 a）', src='enwiki;ei19_harsola;campbell_gujarat')

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested (rows in notes/review/S3-G04-flag-check.csv)
# ------------------------------------------------------------------ 10. administrations (W10): none (the Delhi Sultanate and its provinces follow in B9)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-15)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(SHA, 'Chauhan Dynasty', 'same', 'Q1068371', f'Snapshots 980–1201 (149–243 thousand km²; the item is the Chauhan clan, not the article on the Shakambhari kingdom); this polity is c. {SH_S}–1192 (date_check)', f'快照980—1201年（14.9万至24.3万平方公里；该条目为乔汉氏族，非沙甘巴利王国条目）；本政权为约{SH_S}—1192年（date_check）')
CW(PRA, 'Gurjara-Pratihara Dynasty', 'same', 'Q5324', 'Snapshots 732–1039 (29–919 thousand km²; the peaks include campaign areas); this polity is 730–1036 (date_check)', '快照732—1039年（2.9万至91.9万平方公里；峰值含征战地区）；本政权为730—1036年（date_check）')
CW(CHA, 'Chandela Kingdom', 'same', 'Q2039087', f'Snapshots 960–1313 (74–81 thousand km²); this polity is c. {CD_S}–1315 (date_check)', f'快照960—1313年（7.4万至8.1万平方公里）；本政权为约{CD_S}—1315年（date_check）')
CW(PAR, 'Paramara Dynasty', 'same' if A4 else 'part', 'Q7135130', f'Snapshots 980–1235 (166–216 thousand km²); this polity is {"c. " if not A3 else ""}{PA_S}–' + ('1305 with a dependency gap 1143–1175' if A4 else '1143; the restoration of 1175–1305 is a separate polity') + ' (date_check)',
   f'快照980—1235年（16.6万至21.6万平方公里）；本政权为{"约" if not A3 else ""}{PA_S}—' + ('1305年，1143—1175年为依附中断' if A4 else '1143年；1175—1305年之复兴另立政权') + '（date_check）')
if not A4:
    CW(PAR2, 'Paramara Dynasty', 'part', 'Q7135130', 'Snapshots 1188–1235 cover this polity (1175–1305) in part (date_check)', '快照1188—1235年覆盖本政权（1175—1305年）之一部（date_check）')
CW(CHL, 'Chaulukya Dynasty', 'same', 'Q18211496', 'Snapshots 947–1249 (200–235 thousand km²); this polity is c. 941–' + ('1304, with the Vaghela phase; Cliopatria has no Vaghela polygon after 1249' if A5 else '1244') + ' (date_check)',
   '快照947—1249年（20万至23.5万平方公里）；本政权为约941—' + ('1304年，含瓦格拉阶段；Cliopatria于1249年后无瓦格拉多边形' if A5 else '1244年') + '（date_check）')
CW(GAH, 'Gahadavala Dynasty', 'same', 'Q1147823', 'Snapshots 1085–1201 (217 thousand km²); this polity is 1089–1197 (date_check)', '快照1085—1201年（21.7万平方公里）；本政权为1089—1197年（date_check）')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #7 Maurya Empire
RSRC = {SHA: 'enwiki;ei26_bijholi', PRA: 'enwiki', CHA: 'enwiki;ei1_khajuraho', PAR: 'enwiki;ei19_harsola', CHL: 'enwiki;campbell_gujarat', GAH: 'enwiki', KTR: 'enwiki;cii4_mirashi',
        TOM: 'enwiki', NAD: 'enwiki;ei9_naddula', JAL: 'enwiki', RAN: 'enwiki', RAT: 'enwiki;cii4_mirashi'}
if YAJ:
    RSRC[YAJ] = 'enwiki;ei31_yajvapala'
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(RATE[pid]), (pid, len(rows), len(RATE[pid]))
    for (sid, s, e), gr in zip(rows, RATE[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE, **f)
for pid in BATCH:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in BATCH:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
print('S160 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
