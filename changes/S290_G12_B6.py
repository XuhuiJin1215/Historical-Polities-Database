"""S290 — S3-G12-B6: Egypt and Ifriqiya 868–1517 — the Tulunids (P00354), the Ikhshidids (P00407), the Fatimid Caliphate (P00385), the
Mamluk Sultanate (P00590), the Zirids (P00477) and the Hammadids (P00455); the Hilalian-era principalities tested (S284 C046): the Banu
Khurasan of Tunis, the Banu al-Rand of Gafsa, the Banu Jami' of Gabès and the Banu Khazrun of Tripoli added; Sfax and the Banu Walmiya of
Gabès deferred. Standards v1.59.
Every ruler row checked against English Wikipedia (the dynasty articles and "List of Mamluk sultans", "Vizier (Fatimid Caliphate)", read in
the built-in browser through the API, 2026-11-24) and against Bosworth, *The New Islamic Dynasties* nos 13, 25–27, 31 (erenow, built-in
browser) where the house is in it. The Hilalian-era principalities have no independent list: their rows are probable at most (§10).
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, four added polities, relations, administrations (W10:
caliphal Egypt 641–868 and 905–935; Fatimid Ifriqiya under the Zirid viceroys; Norman Africa), crosswalk (Cliopatria v0.21, cloned
2026-11-24) and ratings (rubric v2.1). No flag is attested (§7c strict).
PROPOSED 2026-11-24 (S290). Report notes/sessions/2026-11-24-S290-G12-B6.md. Template: changes/S289_G12_B5.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Zirids' start: 'a' kept at 1048 (S35 D1, the S284 screening; the viceroyalty of 972–1048 recorded i1 and an administration; the
     Kalbid parallel added to the hereditary-governor close item) | 'b' from 972 (Buluggin's investiture), the 1048 break a phase.
  D2 The Banu Khurasan of Tunis (C046): 'a' added, two spans 1059–1128 and 1148–1159 (the Hammadid annexation a gap of 19 years, the same
     house restored) | 'b' recorded i1 (Zirid or Hammadid suzerainty throughout).
  D3 The Banu al-Rand of Gafsa (C046): 'a' added, 1053–1159 | 'b' recorded i4 (two rulers for 106 years, no contemporary record).
  D4 The Banu Jami' of Gabès (C046): 'a' added, c. 1096–1159, with Norman overlordship 1148–1158 as a dependency phase | 'b' recorded i1.
  D5 The Banu Khazrun of Tripoli (C046): 'a' added, 1001–c. 1076 (to al-Muntasir's death; the later house, with no ruler recorded until
     1143, recorded i4) | 'b' one span 1001–1146.
  D6 The Fatimid military viziers, 1074–1171: 'a' government type gov.mon.dual from Badr al-Jamali (1074), the viziers of the sword as
     effective_ruler rows (the Abbasid amir al-umara precedent) | 'b' gov.mon.absolute throughout, the viziers in the notes only.
Run from the repo root:  python changes/S290_G12_B6.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S290')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
TUL, IKH, FAT, MAM, ZIR, HAM = 'P00354', 'P00407', 'P00385', 'P00590', 'P00477', 'P00455'
ABB, AYY, OTT, SIC, ALH, RAS, UMA, AGH, KAL = 'P00313', 'P00541', 'P00621', 'P00521', 'P00513', 'P00273', 'P00286', 'P00325', 'P02135'
TAG = ('S3-G12-B6 (S290): ', 'S3-G12-B6（S290）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI = 'circa'
EM, CA, SU, SH, WZ, RG = 'title.emir', 'title.caliph', 'title.sultan', 'title.sheikh', 'title.wazir', 'title.regent'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    EG=('enwiki_egypt_dynasties_g12b6', 'English Wikipedia, "Tulunids", "Ikhshidid dynasty", "Kafur", "Fatimid Caliphate", "Vizier (Fatimid '
        'Caliphate)" (read through the API in the built-in browser, S290)', 'https://en.wikipedia.org/wiki/Fatimid_Caliphate',
        'Tulunids: Ahmad ibn Tulun 868–884, Khumarawayh 884–896, Jaysh 896, Harun 896–904, Shayban 904–905; Ikhshidids: Muhammad al-Ikhshid '
        '935–946, Unujur 946–961, Ali 961–966, Kafur 966–968, Ahmad 968–969; Fatimid viziers: Badr al-Jamali 1074–1094, al-Afdal 1094–1121, '
        'al-Ma\'mun al-Bata\'ihi 1121–1125, vacant 1125–1130, Kutayfat 1130–1131, Yanis 1131–1132, vacant 1132–1134, Bahram 1135–1137, Ridwan '
        '1137–1139, vacant 1139–1149, Ibn al-Sallar 1149–1153, Abbas 1153–1154, Tala\'i ibn Ruzzik 1154–1160, Ruzzik 1160–1162, Shawar 1162–1163, '
        'Dirgham 1163–1164, Shawar again to 1168/1169, Shirkuh 1168/1169, Saladin 1169–1171.'),
    BE=('bosworth_nid_egypt', 'C. E. Bosworth, The New Islamic Dynasties (Edinburgh 1996), nos 25–27 and 31: the Tulunids, Ikhshidids, '
        'Fatimids and Mamluks (erenow.org, read in the built-in browser, S290)',
        'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/28.php',
        'Independent lists: Tulunids 254–92/868–905 (Ahmad 868, Khumarawayh 884, Jaysh 896, Harun 896, Shayban 904/905; the grant of 892 for '
        '30 years at 300,000 dinars a year); Ikhshidids 323–58/935–69 (Unujur 946, Ali 961, Kafur regent then sole ruler 966–968, Ahmad 968); '
        'Fatimids 297–567/909–1171 (al-Mahdi 909 … al-Amir 1101; interregnum and regency of al-Hafiz 1130; al-Hafiz caliph 1131; al-Zafir 1149, '
        'al-Fa\'iz 1154, al-Adid 1160–1171); Mamluks 648–922/1250–1517 (Shajar al-Durr; Aybak first reign 1250; al-Ashraf Musa, Ayyubid '
        'nominal sultan 1250; Aybak again 1254; … Yalbay 1467; Timurbugha 1467; Qaitbay 1468 … Tumanbay II 1516–1517).'),
    ML=('enwiki_mamluk_sultans_g12b6', 'English Wikipedia, "List of Mamluk sultans" and "Mamluk Sultanate" (read through the API in the '
        'built-in browser, S290)', 'https://en.wikipedia.org/wiki/List_of_Mamluk_sultans',
        'Day-dated reigns from Shajar al-Durr (2 May – 30 July 1250) and al-Mu\'izz Aybak (31 July – 4 August 1250; the interregnum of '
        'al-Ashraf Musa, August 1250 – 1254; Aybak again 1254 – 10 April 1257) to al-Ashraf Tumanbay II (17 October 1516 – 15 April 1517); '
        'the Bahri sultans to as-Salih Hajji II (1382, again 1389–1390), the Burji from Barquq (26 November 1382); al-Musta\'in, the Abbasid '
        'caliph, sultan 23 May – 6 November 1412; az-Zahir Bilbay 9 October – 4 December 1467.'),
    ZH=('enwiki_zirid_hammadid_g12b6', 'English Wikipedia, "Zirid dynasty", "Hammadid dynasty", "Banu Hilal", "Hilalian invasion of Ifriqiya" '
        '(read through the API in the built-in browser, S290)', 'https://en.wikipedia.org/wiki/Zirid_dynasty',
        'Buluggin confirmed as viceroy 2 October 972; Hammad built the Qal\'a (1008), rebelled in 1015 and recognised the Abbasids; al-Mu\'izz '
        'renounced the Fatimids in 1048–49 (or between 1041 and 1051); Haydaran 14 April 1052; Kairouan abandoned for Mahdia 1057; Tamim '
        '1062–1108 (Sabiba 1065; truce with the Hammadids 1077; Mahdia sacked by the Pisans 1087; Gabès 1097, Sfax 1100); Yahya recognised the '
        'Fatimids again (1111); Mahdia surrendered to the Normans 1148; the Hammadid list 1015–1152 (Hammad 1015–1028 … Yahya 1121–1152); Béjaïa '
        'founded by al-Nasir; the local principalities of Tunis, Gabès, Sfax and Gafsa after 1057.'),
    BZ=('bosworth_nid_zirids', 'C. E. Bosworth, The New Islamic Dynasties (Edinburgh 1996), no. 13: the Zirids and Hammadids (erenow.org, '
        'read in the built-in browser, S290)', 'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/14.php',
        'Independent list: Zirid governors for the Fatimids (Buluggin 972, al-Mansur 984, Badis 996); the division of 1015; Zirids of Kairouan '
        '(Badis 1015, al-Mu\'izz 1016, Tamim 1062, Yahya 1108, Ali 1116, al-Hasan 1121–1148); al-Mu\'izz gave allegiance to the Abbasids in '
        '433/1041; Roger II forced al-Hasan to pay tribute; Hammadids (Hammad 1015, al-Qa\'id 1028, Muhsin 1054, Buluggin II 1055, al-Nasir '
        '1062, al-Mansur 1088, Badis 1105, al-Aziz 1105, Yahya 1121 or 1124–1152; Almohad conquest 1152).'),
    HI=('enwiki_hilalian_principalities_g12b6', 'English Wikipedia, "Banu Khurasan", "Banu al-Rand", "Banu Jami\'", "Banu Khazrun", "Norman '
        'expedition to Tripoli (1143)" (read through the API in the built-in browser, S290)', 'https://en.wikipedia.org/wiki/Banu_Khurasan',
        'Banu Khurasan: Abd al-Haqq 1059–1095 (appointed by the Hammadid al-Nasir, shaykh with a council; Zirid suzerainty after a 14-month siege '
        '1067), Abd al-Aziz 1095–1105, Abu al-Tahir Isma\'il 1105–1107, Ahmad 1107–1128, Hammadid annexation 1128–1148, Abu Bakr 1148–1149, Abd '
        'Allah 1149–1159, Ali 1159; mausoleum inscription July 1093. Banu al-Rand: Abdallah 1053–1072, Abu Umar al-Mu\'tazz 1072–1159 (Tozeur, '
        'Nefta and the Djerid); Ali al-Tawil 1168. Banu Jami\': Makki ibn Kamil 1096–1106, Rafi\' 1106–?, Rushaid ?–1147 (coins with al-Muqtafi\'s '
        'name), Muhammad 1147, Mudafi\' 1147–1159; submitted to Roger II 1148, rebelled 1158; inscriptions of 1106. Banu Khazrun: Fulful 1001–1009, '
        'Warru 1009–1014, Khalifa c. 1015, Sa\'id ?–1037, Khazrun 1037–1038, al-Muntasir 1038–1049 in the list (the text: ruler "for a long '
        'period", Waghlana c. 1075, killed by the Hammadid governor of Biskra); Muhammad ibn Khazrun 1143; expelled 1146.'),
    HX=('hilalian_independent', 'Independent extracts on the Hilalian-era principalities: Valérian, "Khurāsān, Banū" (Encyclopaedia of Islam, '
        'Three, 2021, through the enwiki citation); al-Rasheed (Journal of the College of Education, iasj.rdd.edu.iq, 2025: Tunis between the Zirid '
        'and Hammadid states and at times independent until the Almohads, 1159); Brett, The Fatimid Empire (2017), through "Banu Khazrun" '
        '(search extracts, S290)', 'https://iasj.rdd.edu.iq/journals/uploads/2025/02/16/b9fb7fb57140ebfba03a41b3bf70938e.pdf',
        'Secondary confirmation that Tunis passed between Zirid and Hammadid recognition and independence until the Almohad conquest of 1159, and '
        'that Tripoli was held by the Maghrawa Banu Khazrun from 1001 to the Norman capture; no independent ruler list.'),
    CP=('egypt_ifriqiya_population_note_g12b6', 'Population literature for Egypt and Ifriqiya, 868–1517: English Wikipedia "Mamluk Sultanate" '
        '(Black Death losses) and "Demographics of Egypt" (search extracts and reading, S290)', 'https://en.wikipedia.org/wiki/Mamluk_Sultanate',
        'No census exists; modern estimates put medieval Egypt at roughly 2.5–4 million before the Black Death of 1347–1349, which killed perhaps a '
        'quarter to a third, with Syria adding some 1–2 million; Ifriqiya had perhaps 1–2 million. Basis for the statement that these '
        'populations are rough estimates.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRCT = ';'.join((W, EG, BE))
SRCF = ';'.join((W, EG, BE))
SRCM = ';'.join((W, ML, BE))
SRCZ = ';'.join((W, ZH, BZ))
SRCH = ';'.join((W, HI, HX))
POPS = ';'.join((W, CP))

# ------------------------------------------------------------------ vocabulary: places, a language, a people
for pid_, f_, cc in [
        ('place.bejaia', dict(en='Béjaïa', zh='贝贾亚', note_en='Port founded by the Hammadid al-Nasir as al-Nasiriyya (1067), the Hammadid capital from 1090',
                              note_zh='哈马德王朝纳西尔所建之港口，称纳西里亚（1067年），1090年起为哈马德王朝之都', modern_en='Béjaïa', modern_zh='贝贾亚', lat='36.75', lon='5.08'), 'DZA'),
        ('place.sabra_al_mansuriyya', dict(en='Sabra al-Mansuriyya', zh='萨卜拉·曼苏里亚', note_en='Fatimid palace city outside Kairouan founded by al-Mansur (948), seat of the Fatimids to 973 and of the Zirids to the 1050s',
                                           note_zh='曼苏尔于凯鲁万城外所建之法蒂玛宫城（948年），至973年为法蒂玛之驻地，至1050年代为齐里王朝之驻地', modern_en='Kairouan', modern_zh='凯鲁万', lat='35.66', lon='10.11'), 'TUN'),
        ('place.gafsa', dict(en='Gafsa', zh='加夫萨', note_en='Oasis town of the Djerid road (Roman Capsa), seat of the Banu al-Rand', note_zh='杰里德商路之绿洲城镇（罗马之卡普萨），兰德家族之驻地',
                             modern_en='Gafsa', modern_zh='加夫萨', lat='34.42', lon='8.78'), 'TUN'),
        ('place.gabes', dict(en='Gabès', zh='加贝斯', note_en='Coastal oasis town of southern Ifriqiya (Tacapae), seat of the Banu Jami\'', note_zh='伊夫里基亚南部之沿海绿洲城镇（塔卡佩），贾米家族之驻地',
                             modern_en='Gabès', modern_zh='加贝斯', lat='33.88', lon='10.1'), 'TUN')]:
    d.add_term('places', id=pid_, country=cc, source=W, **f_)
d.add_term('languages', id='lang.coptic', en='Coptic', zh='科普特语', parent='lang.afro_asiatic',
           note_en='The last stage of the Egyptian language, written in a Greek-based alphabet; the majority tongue of Egypt into the 10th century, displaced by Arabic by about the 13th',
           note_zh='埃及语之最后阶段，以希腊字母为基础书写；至10世纪仍为埃及多数人口之语言，约13世纪为阿拉伯语所取代', level='language', iso639_3='cop', glottocode='copt1239', source=W)
d.add_term('ethnic_groups', id='eth.kipchak', en='Kipchaks', zh='钦察人', parent='eth.turkic',
           note_en='Turkic people of the western steppe; most of the Bahri mamluks were Kipchaks bought from the Black Sea slave trade',
           note_zh='西部草原之突厥民族；巴赫里马穆鲁克多为经黑海奴隶贸易购得之钦察人', level='people', source=W)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        r = short
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
WHOLE = ('the whole polity', '政权之全部')
MAND = ('a mandatory boundary (Ph2)', '强制分界（Ph2）')

# ------------------------------------------------------------------ 1. labels, spans, fields
EXP = {TUL: ('868', '905'), IKH: ('935', '969'), FAT: ('909', '1171'), MAM: ('1250', '1517'), ZIR: ('1048', '1148'), HAM: ('1014', '1152')}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == [se], (p_, d.spans(p_))

d.set_polity(TUL, source=SRCT, enwiki='Tulunids', wikidata='Q726798', present_day_codes='EGY;SYR;ISR;PSE;LBN;JOR;TUR;IRQ')
d.set_span(TUL, 1, start_precision='', end_precision='', certainty=C, source=SRCT,
           note_en=TAG[0] + 'The Tulunid emirate of Egypt and Syria. Ahmad ibn Tulun, a Turkish officer, came to Egypt as deputy governor (868) and '
           'made himself autonomous while the regent al-Muwaffaq fought the Zanj: he took control of the revenue from the fiscal director Ibn '
           'al-Mudabbir (872), built a slave army and a fleet and the new quarter of al-Qata\'i with its mosque, and occupied Syria (878). His son '
           'Khumarawayh succeeded by the house\'s own choice (884), defeated the Abbasid army at al-Tawahin (885) and obtained from al-Mu\'tadid a '
           'grant of Egypt and Syria for 30 years against a yearly tribute (892/893). The caliph\'s name stayed in the khutba and on the coins: '
           'nominal suzerainty (I1); the house\'s own wars and succession are the hereditary-governor reading (the case is on the Stage 3 close '
           'item, S196 D1). Ends when the Abbasid general Muhammad ibn Sulayman took Fustat and carried the family to Baghdad (January 905). '
           'Evidence tier A (I4 v1.24): first contemporary record 868–870 (Tulunid coins and the papyri).',
           note_zh=TAG[1] + '埃及与叙利亚之图伦埃米尔国。突厥军官艾哈迈德·伊本·图伦以副总督身份至埃及（868年），趁摄政穆瓦法格与赞吉人作战之机自主：自财政官伊本·'
           '穆达比尔手中夺取财政（872年），建立奴隶军与舰队，营建卡塔伊新区及其清真寺，并占领叙利亚（878年）。其子胡马拉韦由本家族自择继位（884年），于塔瓦欣击败'
           '阿拔斯军（885年），并自穆阿台迪德处获得埃及与叙利亚三十年之封授，岁纳贡赋（892/893年）。呼图白与钱币仍用哈里发之名：名义宗主权（I1）；家族自主战争与'
           '继承属世袭总督读法（本案已列入第三阶段收尾事项，S196 D1）。以阿拔斯将军穆罕默德·伊本·苏莱曼攻取福斯塔特并将其家族押往巴格达（905年1月）终。证据等级A'
           '（I4 v1.24）：最早同时代记载为868—870年（图伦钱币与纸草文书）。')

d.set_polity(IKH, source=SRCT, enwiki='Ikhshidid dynasty', wikidata='Q828665', present_day_codes='EGY;SYR;ISR;PSE;LBN;JOR;SAU')
d.set_span(IKH, 1, start_precision='', end_precision='', certainty=C, source=SRCT,
           note_en=TAG[0] + 'The Ikhshidid emirate of Egypt, southern Syria and the Hijaz. Muhammad ibn Tughj, of a Turkish military family, was '
           'appointed governor and entered Fustat in 935; he took the title al-Ikhshid from al-Radi (939), held off the amir al-umara Ibn Ra\'iq and '
           'the Hamdanids in Syria and had his sons recognised as heirs. After his death (946) his Nubian slave Kafur governed as regent for his sons '
           'Unujur and Ali and ruled alone from 966 to his death (968); a grandson was installed and fell to the Fatimid general Jawhar (July 969). '
           'The caliph\'s name in the khutba: nominal suzerainty (I1; the hereditary-governor close item, S196 D1). Evidence tier A (I4 v1.24): '
           'first contemporary record 935 (Ikhshidid dinars of Misr and Filastin).',
           note_zh=TAG[1] + '埃及、南叙利亚与汉志之伊赫什德埃米尔国。突厥军人世家之穆罕默德·伊本·突格吉受任总督，于935年入福斯塔特；自拉迪处得“伊赫什德”称号'
           '（939年），抵御大埃米尔伊本·拉伊格与叙利亚之哈姆丹家族，并使其诸子被承认为继承人。其卒（946年）后，努比亚奴隶卡夫尔为其子乌努朱尔与阿里摄政，966年起'
           '独自统治至其卒（968年）；其孙继立，为法蒂玛将军焦海尔所灭（969年7月）。呼图白用哈里发之名：名义宗主权（I1；世袭总督收尾事项，S196 D1）。证据等级A'
           '（I4 v1.24）：最早同时代记载为935年（伊赫什德于米斯尔与菲拉斯丁所铸之第纳尔）。')

d.set_polity(FAT, source=SRCF, enwiki='Fatimid Caliphate', wikidata='Q160307', present_day_codes='EGY;TUN;DZA;LBY;ISR;PSE;LBN;SYR;JOR;SAU;YEM;ITA;MLT;MAR',
             founder_en='Abdallah al-Mahdi Billah', founder_zh='阿卜杜拉·马赫迪')
d.set_span(FAT, 1, start_precision='', end_precision='', certainty=C, source=SRCF,
           note_en=TAG[0] + 'The Isma\'ili caliphate of the Fatimid imams. The da\'i Abu Abdallah al-Shi\'i led the Kutama to Raqqada (March 909) '
           'and freed the imam Abdallah from Sijilmasa; he was proclaimed caliph al-Mahdi at Raqqada (January 910). The caliphs ruled Ifriqiya and '
           'Sicily from Mahdia (921) and al-Mansuriyya (948), survived the rising of Abu Yazid (944–947) and, under al-Mu\'izz, took Egypt through '
           'Jawhar (969) and moved to the new city of Cairo (973), leaving the Maghreb to the Zirid viceroys (972; independent from 1048, S290 D1 a). '
           'From Egypt they held Palestine, southern Syria and the Hijaz; the great famine and civil war of the 1060s ended with Badr al-Jamali, '
           'whose house and later military viziers held the government (1074–1171, S290 D6 a); the Nizari (1094) and Tayyibi (1130) schisms split '
           'the dawa. Ends when Saladin, vizier since 1169, had the khutba read for the Abbasids and the last caliph al-Adid died (September 1171). '
           'Evidence tier A (I4 v1.24): first contemporary record 909/910 (dinars of al-Mahdi from 297 AH).',
           note_zh=TAG[1] + '法蒂玛伊玛目之伊斯玛仪派哈里发国。宣教士阿布·阿卜杜拉·什叶率库塔马部入拉卡达（909年3月），并自西吉尔马萨迎出伊玛目阿卜杜拉；后者于'
           '拉卡达称哈里发马赫迪（910年1月）。诸哈里发以马赫迪耶（921年）与曼苏里亚（948年）为都统治伊夫里基亚与西西里，平定阿布·叶齐德起事（944—947年），穆伊兹时'
           '经焦海尔取埃及（969年）并迁新城开罗（973年），以马格里布委于齐里总督（972年；1048年起独立，S290 D1 a）。自埃及据有巴勒斯坦、南叙利亚与汉志；1060年代之'
           '大饥荒与内战以巴德尔·贾马利而终，其家族及其后之军人维齐尔执掌政府（1074—1171年，S290 D6 a）；尼查尔派（1094年）与塔伊卜派（1130年）分裂使宣教组织分化。'
           '以萨拉丁（1169年起为维齐尔）改以阿拔斯之名诵呼图白、末代哈里发阿迪德卒（1171年9月）终。证据等级A（I4 v1.24）：最早同时代记载为909/910年（马赫迪自'
           '回历297年所铸之第纳尔）。')

d.set_polity(MAM, source=SRCM, enwiki='Mamluk Sultanate', wikidata='Q282428', present_day_codes='EGY;SYR;LBN;ISR;PSE;JOR;TUR;SAU;LBY;SDN')
d.set_span(MAM, 1, start_precision='', end_precision='', certainty=C, source=SRCM,
           note_en=TAG[0] + 'The Mamluk Sultanate of Egypt and Syria. The Bahri mamluks of al-Salih Ayyub murdered his son Turanshah (May 1250) and '
           'raised Shajar al-Durr and then their commander Aybak; Qutuz defeated the Mongols at Ain Jalut (1260), and Baybars, Qalawun and his sons '
           'built the state, took the last Crusader towns (1291) and Cilicia (1375) and kept a line of Abbasid shadow caliphs in Cairo (1261, '
           'recorded i1). The Bahri (Turkic) and Burji (Circassian) periods are phases: Barquq\'s accession (1382) was an internal seizure of the '
           'same state, which historiography treats as one (R2 v1.11). Ends with Selim I\'s conquest: Marj Dabiq (August 1516), Ridaniya (January '
           '1517) and the execution of Tumanbay II (April 1517). Evidence tier A (I4 v1.24): first contemporary record 1250 (the coins of Shajar '
           'al-Durr).',
           note_zh=TAG[1] + '埃及与叙利亚之马穆鲁克苏丹国。萨利赫·阿尤布之巴赫里马穆鲁克杀其子图兰沙（1250年5月），先后拥立沙贾尔·杜尔与其将领艾伯克；古突兹于'
           '阿因札鲁特击败蒙古人（1260年），拜伯尔斯、嘉拉温及其诸子建成国家，取最后之十字军城镇（1291年）与奇里乞亚（1375年），并在开罗供养阿拔斯傀儡哈里发'
           '（1261年，记为i1）。巴赫里（突厥）与布尔吉（切尔克斯）时期为其阶段：巴尔库克即位（1382年）为同一国家之内部夺权，史学视为一国（R2 v1.11）。以塞利姆一世之'
           '征服终：达比克草原之战（1516年8月），拉伊达尼亚之战（1517年1月）与图曼拜二世被处死（1517年4月）。证据等级A（I4 v1.24）：最早同时代记载为1250年'
           '（沙贾尔·杜尔之钱币）。')

d.set_polity(ZIR, source=SRCZ, enwiki='Zirid dynasty', wikidata='Q205718', present_day_codes='TUN;LBY;DZA')
d.set_span(ZIR, 1, start=1048, start_precision=CI, end_precision='', certainty=PR, source=SRCZ,
           note_en=TAG[0] + 'The Zirid emirate of Ifriqiya (the Badisids). The Sanhaja house of Ziri ibn Manad governed Ifriqiya and the central '
           'Maghreb for the Fatimids from Buluggin\'s investiture (972), with hereditary succession confirmed from Cairo; Hammad\'s line broke away '
           'in the west (1015). The span is counted from al-Mu\'izz ibn Badis\'s break with the Fatimids and recognition of the Abbasids (1048–49; '
           'between 1041 and 1051 in the sources), as a polity starts at independence (S35 D1, kept by S290 D1 a; the viceroyalty of 972–1048 is '
           'recorded i1 and as an administration, and the case is on the hereditary-governor close item, S196 D1). The Banu Hilal defeated the '
           'Zirids at Haydaran (1052) and the court left Kairouan for Mahdia (1057), the interior passing to the Arabs and to local houses; Tamim '
           'and his successors held the coast with a fleet, and Yahya and Ali recognised the Fatimids again (1111). Ends when George of Antioch '
           'took Mahdia and al-Hasan fled to the Almohads (June 1148). Evidence tier A (I4 v1.24): first contemporary record 1048–49 (the dinars '
           'of al-Mu\'izz in the Abbasid name).',
           note_zh=TAG[1] + '伊夫里基亚之齐里埃米尔国（巴迪斯系）。桑哈贾部齐里·伊本·马纳德家族自布鲁金受封（972年）起为法蒂玛统治伊夫里基亚与中马格里布，世袭继承'
           '由开罗确认；哈马德一系于西部分立（1015年）。区间自穆伊兹·伊本·巴迪斯与法蒂玛决裂、承认阿拔斯（1048—49年；诸史料作1041至1051年间）起计，政权始于独立'
           '（S35 D1，经S290 D1 a维持；972—1048年之总督时期记为i1并列为行政区，本案已列入世袭总督收尾事项，S196 D1）。希拉勒部于海达兰击败齐里军（1052年），宫廷'
           '弃凯鲁万迁马赫迪耶（1057年），内陆归于阿拉伯人与地方家族；塔米姆及其继承者以舰队据守沿海，叶海亚与阿里复承认法蒂玛（1111年）。以安条克的乔治攻取马赫迪耶、'
           '哈桑投奔穆瓦希德（1148年6月）终。证据等级A（I4 v1.24）：最早同时代记载为1048—49年（穆伊兹以阿拔斯之名所铸之第纳尔）。')

d.set_polity(HAM, source=SRCZ, enwiki='Hammadid dynasty', wikidata='Q588672', present_day_codes='DZA;TUN;MAR')
d.set_span(HAM, 1, start=1015, start_precision='', end_precision='', certainty=C, source=SRCZ,
           note_en=TAG[0] + 'The Hammadid emirate of the central Maghreb. Hammad ibn Buluggin, governor of the west for his nephew Badis, built the '
           'Qal\'a of the Banu Hammad in the Hodna (1008), rebelled in 1015 and recognised the Abbasids; after al-Mu\'izz\'s victory (1017) a peace '
           'left the west to his line, which returned to Fatimid allegiance under al-Qa\'id. Al-Nasir intervened in Ifriqiya (Sfax, Tunis, '
           'Kairouan) until Sabiba (1065) and founded Béjaïa (1067), the capital from 1090 as the Banu Hilal pressed on the Qal\'a. Ends when '
           'Abd al-Mu\'min took Béjaïa and Yahya surrendered at Constantine (1152). The stored start (1014) is moved to the rebellion of 1015 '
           '(Bosworth, enwiki). Evidence tier A (I4 v1.24): first contemporary record c. 1015–1028 (Hammadid coins and the Qal\'a buildings).',
           note_zh=TAG[1] + '中马格里布之哈马德埃米尔国。哈马德·伊本·布鲁金为其侄巴迪斯镇守西部，于霍德纳建哈马德堡（1008年），1015年起事并承认阿拔斯；穆伊兹获胜'
           '（1017年）后议和，以西部归其一系，卡伊德时复奉法蒂玛。纳西尔干预伊夫里基亚（斯法克斯、突尼斯、凯鲁万）至萨比巴之战（1065年），并建贝贾亚（1067年），'
           '因希拉勒部逼近哈马德堡，1090年起以之为都。以阿卜杜勒-穆敏取贝贾亚、叶海亚于君士坦丁投降（1152年）终。原存起年（1014年）移至1015年之起事（博斯沃思、'
           '英文维基）。证据等级A（I4 v1.24）：最早同时代记载约为1015—1028年（哈马德钱币与哈马德堡建筑）。')

# ------------------------------------------------------------------ 1b. added polities (S284 C046; D2–D5 a)
KHU = d.add_polity(
    fields=dict(name_en='Khurasanid principality of Tunis', name_zh='突尼斯呼罗珊家族公国', region_id='reg.north_africa', present_day_codes='TUN',
                founder_en='Abd al-Haqq ibn Abd al-Aziz ibn Khurasan', founder_zh='阿卜杜勒-哈克·伊本·阿卜杜勒-阿齐兹·伊本·呼罗珊', evidence_tier='A',
                enwiki='Banu Khurasan', wikidata='Q3196227'),
    spans=[dict(start=1059, end=1128, start_precision=CI, end_precision='', certainty=PR, source=SRCH,
                note_en=TAG[0] + 'The city-state of Tunis under the Sanhaja house of Khurasan (S290 D2 a). After the Zirids left Kairouan (1057), the '
                'people of Tunis expelled their governor and asked the Hammadid al-Nasir for a ruler; he named Abd al-Haqq ibn Khurasan (1059), who '
                'governed as shaykh with a council of the city\'s notables, paid the Banu Hilal for peace and passed the rule to his sons. The house '
                'recognised the Hammadids, then the Zirids after Tamim\'s siege of 14 months (1067), then the Hammadids again (1120–21): investiture '
                'with its own succession, wars and treaties (nominal suzerainty, I1; the S284 screening reading of the Hilalian-era houses). Ahmad ibn '
                'Abd al-Aziz (1107–1128) walled the city, built the Ksar palace and mosque and dissolved the council. Ends when the Hammadids deposed '
                'Ahmad and annexed Tunis (1128). Evidence tier A (I4 v1.24): first contemporary record 1093 (the foundation inscription of the '
                'dynasty\'s mausoleum, Sidi Bu Khrisan), before the midpoint (1109).',
                note_zh=TAG[1] + '桑哈贾部呼罗珊家族治下之突尼斯城邦（S290 D2 a）。齐里王朝弃凯鲁万（1057年）后，突尼斯民众逐其总督，向哈马德王朝纳西尔求主；纳西尔'
                '任命阿卜杜勒-哈克·伊本·呼罗珊（1059年），其以谢赫之号与城中显贵议事会共治，向希拉勒部纳款求和，并传位其子。家族先奉哈马德，塔米姆围城十四个月后'
                '（1067年）改奉齐里，后复奉哈马德（1120—21年）：受封而自有继承、战争与条约（名义宗主权，I1；S284甄别对希拉勒时代诸家族之读法）。艾哈迈德·伊本·'
                '阿卜杜勒-阿齐兹（1107—1128年）筑城墙，建卡斯尔宫与清真寺，解散议事会。以哈马德王朝废艾哈迈德、吞并突尼斯（1128年）终。证据等级A（I4 v1.24）：最早'
                '同时代记载为1093年（王朝陵墓西迪布赫里桑之奠基铭文），在中点（1109年）之前。'),
           dict(start=1148, end=1159, start_precision='', end_precision='', certainty=PR, source=SRCH,
                note_en='After a gap (1128–1148: the Hammadid annexation), the house of Khurasan was restored at Tunis: after a short interregnum in which '
                'the people elected the qadi Abu Muhammad Abd al-Mu\'min and a call to the Riyahi amir Muhriz failed, Abu Bakr ibn Isma\'il, grandson '
                'of Abd al-Haqq, was brought into the city (1148); his nephew Abd Allah drowned him seven months later and ruled to 1159. The restoration '
                'by a member of the same house within about 20 years continues the polity (§3.3 criteria; gap under 25 years). Some historians '
                'suppose a Norman grant of authority in these years (not established). Ends when the Almohads took Tunis and exiled Ali ibn Ahmad (1159).',
                note_zh='经中断（1128—1148年：哈马德王朝吞并）后，呼罗珊家族于突尼斯复国：民众曾推法官阿布·穆罕默德·阿卜杜勒-穆敏，召里亚赫部埃米尔穆赫里兹未果，'
                '短暂空位后，阿卜杜勒-哈克之孙阿布·伯克尔·伊本·伊斯玛仪被迎入城（1148年）；其侄阿卜杜拉于七个月后将其溺杀，统治至1159年。同一家族成员于约二十年内复辟，'
                '政权延续（§3.3准则；中断不足25年）。或以为此数年间诺曼人曾授以治权（未成定论）。以穆瓦希德取突尼斯、流放阿里·伊本·艾哈迈德（1159年）终。')],
    phases=[P(1059, 1128, 'Abd al-Haqq to Ahmad', '阿卜杜勒-哈克至艾哈迈德',
              'From Abd al-Haqq\'s appointment (1059): the shaykhs\' council, peace with the Banu Hilal, Hammadid and Zirid recognitions, Ahmad\'s walls '
              'and palace, until the Hammadid annexation (1128).', '自阿卜杜勒-哈克受任（1059年）起：谢赫议事会，与希拉勒部之和约，先后奉哈马德与齐里，艾哈迈德之城墙与'
              '宫殿，至哈马德吞并（1128年）止。'),
            P(1148, 1159, 'The restored house', '复国之家族',
              'From the restoration of Abu Bakr ibn Isma\'il (1148; Ph2: a span after a gap): Abd Allah ibn Abd al-Aziz, the Normans on the coast, until '
              'the Almohad conquest (1159).', '自阿布·伯克尔·伊本·伊斯玛仪复位（1148年；Ph2：中断后之区间）起：阿卜杜拉·伊本·阿卜杜勒-阿齐兹，诺曼人据沿海，至穆瓦希德'
              '征服（1159年）止。')],
    ratings={}, source=SRCH, reason_en='D2 a (S290): S284 C046 tested; a house with its own succession, walls, treaties and wars at Tunis for two generations')

RAN = d.add_polity(
    fields=dict(name_en='Emirate of Gafsa', name_zh='加夫萨埃米尔国', region_id='reg.north_africa', present_day_codes='TUN',
                founder_en='Abdallah ibn Muhammad ibn al-Rand', founder_zh='阿卜杜拉·伊本·穆罕默德·伊本·兰德', evidence_tier='B',
                enwiki='Banu al-Rand', wikidata='Q132690209'),
    spans=[dict(start=1053, end=1159, start_precision=CI, end_precision='', certainty=PR, source=SRCH,
                note_en=TAG[0] + 'The emirate of the Banu al-Rand at Gafsa and the Djerid (S290 D3 a). Abdallah ibn al-Rand, the Zirid governor of Gafsa, '
                'kept the town safe from the Banu Hilal by tribute and made himself independent (1053); Tozeur, El Hamma, Nefzaoua, Nefta and the Djerid '
                'gave him their allegiance. His son Abu Umar al-Mu\'tazz (1072–1159) annexed Qamuda and the Jabal Hawwara and collected his own taxes; in '
                'his blind old age his grandson Yahya ibn Tamim governed for him. Ends when Yahya surrendered Gafsa to Abd al-Mu\'min (1159) and the '
                'family was moved to Béjaïa. The tailor Ali al-Tawil\'s restoration at Gafsa (1168, or to 1181) lasted months and is noted, not a '
                'span. Evidence tier B (I4 v1.24): no contemporary record found; the chronicles (al-Tijani, Ibn Khaldun, al-Zarkashi). Dates probable.',
                note_zh=TAG[1] + '兰德家族于加夫萨与杰里德之埃米尔国（S290 D3 a）。齐里王朝之加夫萨总督阿卜杜拉·伊本·兰德以纳贡保城免于希拉勒部之扰，并自立（1053年）；'
                '托泽尔、哈马、奈夫扎瓦、奈夫塔与杰里德诸地归附。其子阿布·欧麦尔·穆阿台兹（1072—1159年）并吞加穆达与豪瓦拉山，自行征税；其晚年失明，由其孙叶海亚·'
                '伊本·塔米姆代为治理。以叶海亚向阿卜杜勒-穆敏献加夫萨（1159年）、家族迁往贝贾亚终。裁缝阿里·塔维勒于加夫萨之复辟（1168年，或至1181年）仅数月，记于本注，'
                '不立区间。证据等级B（I4 v1.24）：未见同时代记载；史料为编年史（提贾尼、伊本·赫勒敦、扎尔卡希）。年代为可能。')],
    phases=[P(1053, 1159, 'Abdallah ibn al-Rand and al-Mu\'tazz', '阿卜杜拉·伊本·兰德与穆阿台兹',
              'From Abdallah ibn al-Rand\'s independence (1053): the Djerid towns\' allegiance, al-Mu\'tazz\'s long reign and annexations, Yahya ibn Tamim\'s '
              'regency, until the surrender to the Almohads (1159).', '自阿卜杜拉·伊本·兰德自立（1053年）起：杰里德诸城归附，穆阿台兹之长期统治与兼并，叶海亚·伊本·'
              '塔米姆之代政，至降于穆瓦希德（1159年）止。')],
    ratings={}, source=SRCH, reason_en='D3 a (S290): S284 C046 tested; a governor\'s house independent at Gafsa with its own taxes and annexations for a century')

JAM = d.add_polity(
    fields=dict(name_en='Emirate of Gabès', name_zh='加贝斯埃米尔国', region_id='reg.north_africa', present_day_codes='TUN',
                founder_en='Makki ibn Kamil al-Dahmani', founder_zh='马基·伊本·卡米勒·达赫马尼', evidence_tier='A',
                enwiki='Banu Jami\'', wikidata='Q134514492'),
    spans=[dict(start=1096, end=1159, start_precision=CI, end_precision='', certainty=PR, source=SRCH,
                note_en=TAG[0] + 'The emirate of the Banu Jami\', a Riyahi (Hilalian) house, at Gabès (S290 D4 a). After the townspeople rose against '
                'the Sanhaja Banu Walmiya (1095), Tamim deposed his brother Umar there and handed the town to the Banu Zaghba; Makki ibn Kamil, emir '
                'of the Manaqisha, drove them out and made himself emir (1096; 1095–1097 in the modern accounts). His house kept Gabès with its own '
                'succession: Makki sheltered the Zirid rebels and fought them (Sfax, Mahdia), Rafi\' built a fleet, called on Roger II and fought Ali '
                'ibn Yahya (1117–1121) before a mediated peace, and Rushaid struck his own dinars in the Abbasid name. Mudafi\' submitted to Roger II '
                '(1148), a dependency phase, and rose with the other towns (1158). Ends when Abd al-Mu\'min\'s son took Gabès and Mudafi\' fled '
                '(September 1159). Evidence tier A (I4 v1.24): first contemporary record 1106 (inscriptions of Rafi\'), before the midpoint (1127).',
                note_zh=TAG[1] + '希拉勒系里亚赫部贾米家族于加贝斯之埃米尔国（S290 D4 a）。市民起而反抗桑哈贾部瓦尔米亚家族（1095年）后，塔米姆于当地废其弟欧麦尔，并将'
                '该城交予扎格巴部；马纳基沙部埃米尔马基·伊本·卡米勒逐之而自立为埃米尔（1096年；今人或作1095至1097年）。其家族以自身继承据有加贝斯：马基庇护齐里叛者'
                '并与齐里交战（斯法克斯、马赫迪耶），拉菲建立舰队，求援于罗杰二世，与阿里·伊本·叶海亚交战（1117—1121年）后经调停议和，鲁沙伊德以阿拔斯之名自铸第纳尔。'
                '穆达菲向罗杰二世称臣（1148年），为依附期，后随诸城起事（1158年）。以阿卜杜勒-穆敏之子取加贝斯、穆达菲出逃（1159年9月）终。证据等级A（I4 v1.24）：'
                '最早同时代记载为1106年（拉菲之铭文），在中点（1127年）之前。')],
    phases=[P(1096, 1148, 'Makki to Rushaid', '马基至鲁沙伊德',
              'From Makki ibn Kamil\'s capture of Gabès (c. 1096): the wars with the Zirids, Rafi\'s fleet and the war of 1117–1121, Rushaid\'s coinage, '
              'until Mudafi\'s submission to Roger II (1148).', '自马基·伊本·卡米勒取加贝斯（约1096年）起：与齐里之战，拉菲之舰队与1117—1121年之战，鲁沙伊德之钱币，'
              '至穆达菲称臣于罗杰二世（1148年）止。'),
            P(1148, 1158, 'Under Norman overlordship', '诺曼宗主权下',
              'From Mudafi\'s submission to Roger II (1148; Ph2: a dependency period): Gabès a tributary of the Kingdom of Sicily, until the rising of '
              'the Ifriqiyan towns (1158).', '自穆达菲称臣于罗杰二世（1148年；Ph2：依附期）起：加贝斯为西西里王国之纳贡属地，至伊夫里基亚诸城起事（1158年）止。'),
            P(1158, 1159, 'Mudafi\' after the rising', '起事之后之穆达菲',
              'From the rising against the Normans (1158; Ph2: the end of the dependency): until the Almohad conquest (1159).',
              '自反诺曼人之起事（1158年；Ph2：依附期结束）起：至穆瓦希德征服（1159年）止。', short=MAND)],
    ratings={}, source=SRCH, reason_en='D4 a (S290): S284 C046 tested; a Hilalian house at Gabès with its own succession, fleet, coins and wars')

KHZ = d.add_polity(
    fields=dict(name_en='Khazrunid emirate of Tripoli', name_zh='的黎波里哈兹伦家族埃米尔国', region_id='reg.north_africa', present_day_codes='LBY;DZA;TUN',
                founder_en='Fulful ibn Sa\'id ibn Khazrun', founder_zh='富勒富勒·伊本·赛义德·伊本·哈兹伦', evidence_tier='B',
                enwiki='Banu Khazrun', wikidata='Q3827580'),
    spans=[dict(start=1001, end=1076, start_precision=CI, end_precision=CI, certainty=DI, source=SRCH,
                note_en=TAG[0] + 'The emirate of the Maghrawa Banu Khazrun at Tripoli (S290 D5 a). Fulful ibn Sa\'id ibn Khazrun broke Tripolitania away '
                'from the Zirids (1001), fought Badis and sought help from Cairo and Córdoba; after his death (1009/10) the Zirids retook Tripoli for a '
                'time, but the house kept the Maghrawa and the region under Warru and Khalifa, fluctuating between autonomy and independence, until the '
                'Zirids ceded Tripoli (1022) and Khalifa was confirmed as governor by the caliph al-Zahir (1026–27; nominal suzerainty, I1). Al-Muntasir '
                'ibn Khazrun won the succession war of the 1030s, defeated two Zirid expeditions (1038–1049) and kept Tripoli through the Hilalian '
                'invasion; about 1075 he led the Banu Adi against the Hammadids, took Ashir, al-Masila, the Mzab and the Righ and moved to Waghlana near '
                'Biskra, where the Hammadid governor had him killed. The span ends there (c. 1076): no ruler of the house is named again until Muhammad '
                'ibn Khazrun, who held Tripoli against Roger II (1143) and was expelled by the townspeople (1146); those years are recorded i4 (S290). '
                'Evidence tier B (I4 v1.24): no contemporary record found; Ibn Khaldun and Ibn Idhari through Brett and Abun-Nasr. Dates disputed.',
                note_zh=TAG[1] + '马格拉瓦部哈兹伦家族于的黎波里之埃米尔国（S290 D5 a）。富勒富勒·伊本·赛义德·伊本·哈兹伦使的黎波里塔尼亚脱离齐里王朝（1001年），与巴迪斯'
                '交战，并求援于开罗与科尔多瓦；其卒（1009/10年）后齐里一度收复的黎波里，然家族在瓦鲁与哈利法治下仍据马格拉瓦部与该地区，时而自治时而独立，至齐里割让的黎'
                '波里（1022年），哈利法受哈里发扎希尔确认为总督（1026—27年；名义宗主权，I1）。蒙塔西尔·伊本·哈兹伦赢得1030年代之继承之战，击退齐里两次出征（1038—1049'
                '年），历希拉勒入侵而保有的黎波里；约1075年率阿迪部攻哈马德王朝，取阿希尔、马西拉、姆扎卜与里格，迁至比斯克拉附近之瓦格拉纳，为哈马德之比斯克拉总督所杀。'
                '区间止于此（约1076年）：此后至穆罕默德·伊本·哈兹伦方再见本家族统治者之名，其于1143年抵御罗杰二世，1146年为市民所逐；该时期记为i4（S290）。证据等级B'
                '（I4 v1.24）：未见同时代记载；史料为经布雷特与阿本-纳斯尔转引之伊本·赫勒敦与伊本·伊扎里。年代有争议。')],
    phases=[P(1001, 1076, 'Fulful to al-Muntasir', '富勒富勒至蒙塔西尔',
              'From Fulful\'s break with the Zirids (1001): the wars with Badis, the Zirid cession of Tripoli (1022), al-Muntasir\'s wars and his '
              'western expedition, until his death (c. 1076).', '自富勒富勒与齐里决裂（1001年）起：与巴迪斯之战，齐里割让的黎波里（1022年），蒙塔西尔之战事及其西征，至其卒'
              '（约1076年）止。')],
    ratings={}, source=SRCH, reason_en='D5 a (S290): S284 C046 tested; a Maghrawa house holding Tripoli with its own succession and wars; cut where the record breaks')
NEW = (KHU, RAN, JAM, KHZ)
ALL = (TUL, IKH, FAT, MAM, ZIR, HAM) + NEW
SRC = {TUL: SRCT, IKH: SRCT, FAT: SRCF, MAM: SRCM, ZIR: SRCZ, HAM: SRCZ, KHU: SRCH, RAN: SRCH, JAM: SRCH, KHZ: SRCH}

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[TUL] = d.rephase(TUL, [
    P(868, 878, 'Ahmad ibn Tulun in Egypt', '艾哈迈德·伊本·图伦据埃及',
      'From Ahmad ibn Tulun\'s arrival as deputy governor (868): control of the revenue (872), the slave army and fleet, al-Qata\'i and its mosque, '
      'until the occupation of Syria (878).', '自艾哈迈德·伊本·图伦以副总督身份抵达（868年）起：掌握财政（872年），奴隶军与舰队，卡塔伊及其清真寺，至占领叙利亚'
      '（878年）止。'),
    P(878, 905, 'Egypt and Syria', '埃及与叙利亚',
      'From the occupation of Syria (878; Ph3: a gain of more than a third of the territory): Khumarawayh\'s accession (884), al-Tawahin (885), the '
      'caliphal grant (892/893), the last Tulunids and the Qarmatian raids, until the Abbasid reconquest (905).', '自占领叙利亚（878年；Ph3：领土增加三分之一以上）'
      '起：胡马拉韦即位（884年），塔瓦欣之战（885年），哈里发之封授（892/893年），末代图伦诸主与卡尔马特人之袭扰，至阿拔斯收复（905年）止。')],
    source=SRCT, reason='re-phased (§1a)')
PHS[IKH] = d.rephase(IKH, [
    P(935, 946, 'Muhammad al-Ikhshid', '穆罕默德·伊赫什德',
      'From Muhammad ibn Tughj\'s entry into Fustat (935): the title al-Ikhshid (939), the wars with Ibn Ra\'iq and the Hamdanids, until his death (946).',
      '自穆罕默德·伊本·突格吉进入福斯塔特（935年）起：得“伊赫什德”称号（939年），与伊本·拉伊格及哈姆丹家族之战，至其卒（946年）止。'),
    P(946, 966, 'Kafur\'s regency', '卡夫尔摄政',
      'From al-Ikhshid\'s death (946; Ph2: Kafur governing for Unujur and Ali): the treaty with Sayf al-Dawla, the defence against the Fatimids and '
      'Nubians, until Ali\'s death (966).', '自伊赫什德卒（946年；Ph2：卡夫尔为乌努朱尔与阿里执政）起：与赛义夫·道拉之和约，抵御法蒂玛与努比亚人，至阿里卒（966年）止。'),
    P(966, 968, 'Kafur as sole ruler', '卡夫尔独治',
      'From Kafur\'s rule in his own name (966; Ph2: a ruler from outside the house), al-Mutanabbi at and against his court, until his death (968).',
      '自卡夫尔以己名统治（966年；Ph2：非本家族之统治者）起，穆台奈比之依附与讽刺，至其卒（968年）止。', short=MAND),
    P(968, 969, 'Ahmad ibn Ali and the Fatimid conquest', '艾哈迈德·伊本·阿里与法蒂玛征服',
      'From the installation of al-Ikhshid\'s grandson Ahmad (968; Ph2: the house restored), famine and faction, until Jawhar\'s entry into Fustat (969).',
      '自伊赫什德之孙艾哈迈德继立（968年；Ph2：本家族复位）起，饥荒与派系之争，至焦海尔进入福斯塔特（969年）止。', short=MAND)],
    source=SRCT, reason='re-phased (§1a)')
PHS[FAT] = d.rephase(FAT, [
    P(909, 946, 'Al-Mahdi and al-Qa\'im in Ifriqiya', '马赫迪与卡伊姆据伊夫里基亚',
      'From the Kutama capture of Raqqada (909): the proclamation of al-Mahdi, Mahdia (921), the campaigns in Egypt and the Maghreb, Abu Yazid\'s '
      'rising, until al-Qa\'im\'s death (946).', '自库塔马部攻取拉卡达（909年）起：马赫迪称哈里发，营建马赫迪耶（921年），对埃及与马格里布之征战，阿布·叶齐德起事，'
      '至卡伊姆卒（946年）止。'),
    P(946, 969, 'Al-Mansur and al-Mu\'izz in Ifriqiya', '曼苏尔与穆伊兹据伊夫里基亚',
      'From al-Mansur\'s accession (946): the defeat of Abu Yazid, al-Mansuriyya (948), Jawhar\'s western campaign (958), until the conquest of Egypt (969).',
      '自曼苏尔即位（946年）起：击败阿布·叶齐德，营建曼苏里亚（948年），焦海尔西征（958年），至征服埃及（969年）止。'),
    P(969, 1021, 'Al-Mu\'izz to al-Hakim in Cairo', '穆伊兹至哈基姆据开罗',
      'From the conquest of Egypt (969; Ph3: a gain of more than a third of the territory and a new capital): Cairo (973), Syria and the Hijaz, '
      'al-Aziz and Ibn Killis, al-Hakim\'s reign, until his disappearance (1021).', '自征服埃及（969年；Ph3：领土增加三分之一以上并迁新都）起：开罗（973年），叙利亚与'
      '汉志，阿齐兹与伊本·基利斯，哈基姆之统治，至其失踪（1021年）止。'),
    P(1021, 1074, 'Al-Zahir and al-Mustansir', '扎希尔与穆斯坦绥尔',
      'From al-Zahir\'s accession (1021): Aleppo and the Zirid break, the Hilalian migration, Baghdad held in al-Mustansir\'s name (1059), the great '
      'famine and civil war of the 1060s, until Badr al-Jamali\'s arrival (1074).', '自扎希尔即位（1021年）起：阿勒颇与齐里决裂，希拉勒部西迁，巴格达以穆斯坦绥尔'
      '之名诵呼图白（1059年），1060年代之大饥荒与内战，至巴德尔·贾马利到来（1074年）止。'),
    P(1074, 1130, 'Badr al-Jamali, al-Afdal and al-Amir', '巴德尔·贾马利、阿夫达勒与阿米尔',
      'From Badr al-Jamali\'s vizierate (1074; Ph2: the military vizier holds the government): the walls of Cairo, the Nizari schism (1094), the '
      'loss of Jerusalem (1099), al-Afdal\'s murder (1121) and al-Amir\'s personal rule, until al-Amir\'s murder (1130).', '自巴德尔·贾马利任维齐尔（1074年；Ph2：'
      '军人维齐尔执政）起：开罗城墙，尼查尔派分裂（1094年），失耶路撒冷（1099年），阿夫达勒遇刺（1121年）与阿米尔亲政，至阿米尔遇刺（1130年）止。'),
    P(1130, 1171, 'The Hafizi caliphs and the viziers', '哈菲兹系哈里发与诸维齐尔',
      'From al-Amir\'s murder (1130): Kutayfat\'s coup, al-Hafiz\'s caliphate and the Tayyibi schism, the vizier wars, Ascalon (1153), the Crusader '
      'and Zengid invasions, until Saladin ended the caliphate (1171).', '自阿米尔遇刺（1130年）起：库泰法特之政变，哈菲兹之哈里发位与塔伊卜派分裂，维齐尔之争，'
      '阿斯卡隆（1153年），十字军与赞吉之入侵，至萨拉丁终结哈里发国（1171年）止。')],
    source=SRCF, reason='re-phased (§1a)')
PHS[MAM] = d.rephase(MAM, [
    P(1250, 1260, 'Shajar al-Durr to Qutuz', '沙贾尔·杜尔至古突兹',
      'From the murder of Turanshah (1250): Shajar al-Durr, Aybak and the Ayyubid boy sultan, al-Mansur Ali, Qutuz and Ain Jalut, until Baybars\' '
      'accession (1260).', '自图兰沙遇弑（1250年）起：沙贾尔·杜尔，艾伯克与阿尤布幼主，曼苏尔·阿里，古突兹与阿因札鲁特，至拜伯尔斯即位（1260年）止。'),
    P(1260, 1279, 'Baybars and his sons', '拜伯尔斯及其诸子',
      'From Baybars\' accession (1260): the Abbasid caliphate in Cairo (1261), the wars with the Mongols, Crusaders, Armenia and Nubia, the postal '
      'system, until Qalawun\'s accession (1279).', '自拜伯尔斯即位（1260年）起：开罗之阿拔斯哈里发（1261年），与蒙古、十字军、亚美尼亚与努比亚之战，驿传制度，至嘉拉温即位'
      '（1279年）止。'),
    P(1279, 1341, 'Qalawun and al-Nasir Muhammad', '嘉拉温与纳西尔·穆罕默德',
      'From Qalawun\'s accession (1279): the fall of Acre (1291), the Mongol wars to the Treaty of Aleppo (1323), al-Nasir Muhammad\'s three reigns, '
      'the cadastral surveys and building, until his death (1341).', '自嘉拉温即位（1279年）起：攻陷阿卡（1291年），对蒙古之战至阿勒颇条约（1323年），纳西尔·穆罕默德'
      '之三度在位，土地清丈与营建，至其卒（1341年）止。'),
    P(1341, 1382, 'The later Qalawunids', '后期嘉拉温系',
      'From al-Nasir Muhammad\'s death (1341): his sons and grandsons under the great emirs, the Black Death (1347–1349), the Alexandrian Crusade (1365), '
      'Sis (1375), until Barquq\'s accession (1382).', '自纳西尔·穆罕默德卒（1341年）起：其诸子诸孙受制于大埃米尔，黑死病（1347—1349年），亚历山大十字军（1365年），'
      '取西斯（1375年），至巴尔库克即位（1382年）止。'),
    P(1382, 1412, 'Barquq and Faraj', '巴尔库克与法拉吉',
      'From Barquq\'s accession (1382; Ph2: the Burji sultans): the revolt of 1389–1390, Timur\'s invasion of Syria (1400–1401), Faraj\'s civil wars, '
      'until his death (1412).', '自巴尔库克即位（1382年；Ph2：布尔吉苏丹）起：1389—1390年之叛乱，帖木儿入侵叙利亚（1400—1401年），法拉吉之内战，至其死（1412年）止。'),
    P(1412, 1468, 'Shaykh to Timurbugha', '谢赫至帖木儿不花',
      'From al-Musta\'in and Shaykh (1412): Barsbay\'s spice monopoly and Cyprus (1426), Jaqmaq and Rhodes (1444), Inal and Khushqadam, until Qaitbay\'s '
      'accession (1468).', '自穆斯泰因与谢赫（1412年）起：巴尔斯拜之香料专营与塞浦路斯（1426年），贾克马克与罗得岛（1444年），伊纳尔与库什卡达姆，至盖特拜即位'
      '（1468年）止。'),
    P(1468, 1496, 'Qaitbay', '盖特拜',
      'From Qaitbay\'s accession (1468): Shah Suwar\'s war, the Ottoman war of 1485–1491, the building of Cairo and Alexandria, until his death (1496).',
      '自盖特拜即位（1468年）起：沙苏瓦尔之战，1485—1491年之对奥斯曼战争，开罗与亚历山大之营建，至其卒（1496年）止。'),
    P(1496, 1517, 'The last sultans', '末代诸苏丹',
      'From Qaitbay\'s death (1496): the short reigns, Qansuh al-Ghawri, the Portuguese in the Indian Ocean (Diu 1509), until the Ottoman conquest (1517).',
      '自盖特拜卒（1496年）起：短暂之诸王，坎苏·古里，葡萄牙人入印度洋（1509年第乌之战），至奥斯曼征服（1517年）止。')],
    source=SRCM, reason='re-phased (§1a)')
PHS[ZIR] = d.rephase(ZIR, [
    P(1048, 1062, 'Al-Mu\'izz after the break', '决裂后之穆伊兹',
      'From the break with the Fatimids (c. 1048): the Banu Hilal and Haydaran (1052), the move from Kairouan to Mahdia (1057), the local houses, until '
      'al-Mu\'izz\'s death (1062).', '自与法蒂玛决裂（约1048年）起：希拉勒部与海达兰之战（1052年），自凯鲁万迁马赫迪耶（1057年），地方诸家族，至穆伊兹卒（1062年）止。'),
    P(1062, 1108, 'Tamim at Mahdia', '塔米姆据马赫迪耶',
      'From Tamim\'s accession (1062): Sousse, Sabiba (1065) and the Hammadid truce (1077), the raids on Italy, the Pisan sack of Mahdia (1087), '
      'Gabès and Sfax retaken, until his death (1108).', '自塔米姆即位（1062年）起：取苏塞，萨比巴之战（1065年）与哈马德和约（1077年），袭掠意大利，比萨人洗劫马赫迪耶'
      '（1087年），收复加贝斯与斯法克斯，至其卒（1108年）止。'),
    P(1108, 1148, 'Yahya to al-Hasan', '叶海亚至哈桑',
      'From Yahya\'s accession (1108): the renewed Fatimid allegiance (1111), the naval wars, the Norman attacks on the coast (Mahdia 1123, Jerba 1135, '
      'Tripoli 1146), until the fall of Mahdia (1148).', '自叶海亚即位（1108年）起：复奉法蒂玛（1111年），海战，诺曼人进攻沿海（马赫迪耶1123年、杰尔巴1135年、的黎波里'
      '1146年），至马赫迪耶陷落（1148年）止。')],
    source=SRCZ, reason='re-phased (§1a)')
PHS[HAM] = d.rephase(HAM, [
    P(1015, 1062, 'Hammad to Buluggin II at the Qal\'a', '哈马德至布鲁金二世据哈马德堡',
      'From Hammad\'s rebellion (1015): the peace with al-Mu\'izz, al-Qa\'id\'s return to the Fatimids, the Hilalian arrival, until al-Nasir\'s '
      'accession (1062).', '自哈马德起事（1015年）起：与穆伊兹之和约，卡伊德复奉法蒂玛，希拉勒部之到来，至纳西尔即位（1062年）止。'),
    P(1062, 1105, 'Al-Nasir and al-Mansur', '纳西尔与曼苏尔',
      'From al-Nasir\'s accession (1062): the Ifriqiyan wars and Sabiba (1065), Béjaïa (1067) and the move of the court (1090), the wars with the '
      'Almoravids at Tlemcen, until al-Mansur\'s death (1105).', '自纳西尔即位（1062年）起：伊夫里基亚之战与萨比巴（1065年），营建贝贾亚（1067年）与迁都（1090年），'
      '于特莱姆森与穆拉比特之战，至曼苏尔卒（1105年）止。'),
    P(1105, 1152, 'Al-Aziz and Yahya at Béjaïa', '阿齐兹与叶海亚据贝贾亚',
      'From al-Aziz\'s accession (1105): Béjaïa\'s trade and learning, Tunis annexed (1128), until the Almohad conquest (1152).',
      '自阿齐兹即位（1105年）起：贝贾亚之贸易与学术，吞并突尼斯（1128年），至穆瓦希德征服（1152年）止。')],
    source=SRCZ, reason='re-phased (§1a)')
for p_ in NEW:
    PHS[p_] = [x['phase_id'] for x in sorted(d.phases(p_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def R(pid_, rid, name, zh, s, e, cert, lst, ind, x=('', ''), title=EM, alt=None, role='monarch', sp='', ep='', src=None):
    """rid None = add; e None = floruit row (end unknown). lst, ind, x: (en, zh) pairs for the enwiki list, the independent list, a remark."""
    global N_SET, N_ADD
    nen = f'enwiki: {lst[0]}; {ind[0]}' + (f'. {x[0]}' if x[0] else '')
    nzh = f'英文维基：{lst[1]}；{ind[1]}' + (f'。{x[1]}' if x[1] else '')
    if e is None:
        sp_, ep_, e_ = (sp or 'floruit'), (ep or 'unknown'), ''
    else:
        sp_, ep_, e_ = sp, ep, str(e)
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
BW = lambda en, zh: (f'Bosworth: {en}', f'博斯沃思：{zh}')
NH = ('no independent list found (the chronicles through the article; a secondary extract confirms the house)', '未见独立列表（经条目转引编年史；二手摘录可证其家族）')
SAME = lambda y: (y, y.replace('–', '—') + '年')

# --- the Tulunids: 5 legacy rows checked
assert len(d.rulers(TUL)) == 5
for rid, nm, zh, s, e, x in [
        ('R006483', 'Ahmad ibn Tulun', '艾哈迈德·伊本·图伦', 868, 884, ('Deputy governor from September 868; died 10 May 884', '868年9月起任副总督；884年5月10日卒')),
        ('R006484', 'Khumarawayh ibn Ahmad', '胡马赖韦·伊本·艾哈迈德', 884, 896, ('Murdered at Damascus (January 896)', '于大马士革遇刺（896年1月）')),
        ('R006485', 'Jaysh ibn Khumarawayh', '贾伊什·伊本·胡马赖韦', 896, 896, ('Deposed by the army after some months', '数月后为军队所废')),
        ('R006486', 'Harun ibn Khumarawayh', '哈伦·伊本·胡马赖韦', 896, 904, ('Killed by his uncles (December 904)', '为其叔父所杀（904年12月）')),
        ('R006487', 'Shayban ibn Ahmad', '沙伊班·伊本·艾哈迈德', 904, 905, ('Surrendered to Muhammad ibn Sulayman (January 905)', '降于穆罕默德·伊本·苏莱曼（905年1月）'))]:
    R(TUL, rid, nm, zh, s, e, C, SAME(f'{s}–{e}' if s != e else f'{s}'), BW(*SAME(f'{s}' if rid != 'R006487' else '904/905')), x=x)

# --- the Ikhshidids: 5 legacy rows checked, Kafur's regency added
assert len(d.rulers(IKH)) == 5
for rid, nm, zh, s, e, le, lz, be, bz, x in [
        ('R007036', 'Muhammad ibn Tughj al-Ikhshid', '穆罕默德·伊本·突格吉·伊赫什德', 935, 946, '935–946', '935—946年', '935', '935年', ('Entered Fustat August 935; title al-Ikhshid 939', '935年8月入福斯塔特；939年得伊赫什德称号')),
        ('R007037', 'Unujur ibn al-Ikhshid', '乌努朱尔·伊本·伊赫什德', 946, 961, '946–961 (legacy end 960)', '946—961年（旧数据止年作960年）', '946', '946年', ('Under Kafur\'s regency', '受卡夫尔摄政')),
        ('R007038', 'Ali ibn al-Ikhshid', '阿里·伊本·伊赫什德', 961, 966, '961–966 (legacy start 960)', '961—966年（旧数据起年作960年）', '961', '961年', ('Under Kafur\'s regency', '受卡夫尔摄政')),
        ('R007039', 'Abu\'l-Misk Kafur', '艾卜勒·米斯克·卡夫尔', 966, 968, '966–968', '966—968年', '966, regent then sole ruler, died 968', '966年，先为摄政后独治，968年卒', ('A Nubian freedman of al-Ikhshid', '伊赫什德之努比亚释奴')),
        ('R007040', 'Ahmad ibn Ali al-Ikhshid', '艾哈迈德·伊本·阿里·伊赫什德', 968, 969, '968–969', '968—969年', '968; died 981', '968年；981年卒', ('Deposed by the Fatimid conquest (July 969)', '为法蒂玛征服所废（969年7月）'))]:
    R(IKH, rid, nm, zh, s, e, C, (le, lz), BW(be, bz), x=x)
R(IKH, None, 'Abu\'l-Misk Kafur', '艾卜勒·米斯克·卡夫尔', 946, 966, C, ('Kafur, regent for Unujur and Ali', '卡夫尔，为乌努朱尔与阿里摄政'),
  BW('appointed regent for his sons by al-Ikhshid; real power passed to him', '伊赫什德临终任其为诸子之摄政；实权归之'), title=RG, role='effective_ruler')

# --- the Fatimids: 14 legacy rows checked; al-Hafiz's regency and (D6 a) the military viziers added
assert len(d.rulers(FAT)) == 14
for rid, nm, zh, s, e, le, lz, x in [
        ('R006756', 'Abdallah al-Mahdi Billah', '阿卜杜拉·马赫迪', 909, 934, '909–934', '909—934年', ('Proclaimed at Raqqada in January 910; the da\'i\'s conquest of 909 counted', '910年1月于拉卡达称哈里发；909年宣教士之征服计入')),
        ('R006757', 'al-Qa\'im bi-Amr Allah', '戛伊姆', 934, 946, '934–946', '934—946年', ('', '')),
        ('R006758', 'al-Mansur Billah', '曼苏尔', 946, 953, '946–953', '946—953年', ('', '')),
        ('R006759', 'al-Mu\'izz li-Din Allah', '穆伊兹', 953, 975, '953–975', '953—975年', ('Moved to Cairo (973)', '迁开罗（973年）')),
        ('R006760', 'al-Aziz Billah', '阿齐兹', 975, 996, '975–996', '975—996年', ('', '')),
        ('R006761', 'al-Hakim bi-Amr Allah', '哈基姆', 996, 1021, '996–1021', '996—1021年', ('Disappeared February 1021', '1021年2月失踪')),
        ('R006762', 'al-Zahir li-I\'zaz Din Allah', '扎希尔', 1021, 1036, '1021–1036', '1021—1036年', ('', '')),
        ('R006763', 'al-Mustansir Billah', '穆斯坦绥尔', 1036, 1094, '1036–1094', '1036—1094年', ('Badr al-Jamali held the government from 1074', '1074年起巴德尔·贾马利执政')),
        ('R006764', 'al-Musta\'li Billah', '穆斯塔利', 1094, 1101, '1094–1101', '1094—1101年', ('Raised by al-Afdal against Nizar', '为阿夫达勒所立以拒尼查尔')),
        ('R006765', 'al-Amir bi-Ahkam Allah', '阿米尔', 1101, 1130, '1101–1130', '1101—1130年', ('Murdered by the Nizaris (October 1130)', '为尼查尔派所刺（1130年10月）')),
        ('R006766', 'al-Hafiz li-Din Allah', '哈菲兹', 1132, 1149, '1132–1149 (caliph from 23 January 1132)', '1132—1149年（1132年1月23日起为哈里发）', ('Bosworth: caliph 525/1131', '博斯沃思：回历525年/1131年即哈里发位')),
        ('R006767', 'al-Zafir bi-Amr Allah', '扎菲尔', 1149, 1154, '1149–1154', '1149—1154年', ('Murdered by the vizier Abbas', '为维齐尔阿拔斯所杀')),
        ('R006768', 'al-Fa\'iz bi-Nasr Allah', '法伊兹', 1154, 1160, '1154–1160', '1154—1160年', ('', '')),
        ('R006769', 'al-Adid li-Din Allah', '阿迪德', 1160, 1171, '1160–1171', '1160—1171年', ('Died 13 September 1171, after Saladin restored the Abbasid khutba', '萨拉丁恢复阿拔斯呼图白后，于1171年9月13日卒'))]:
    R(FAT, rid, nm, zh, s, e, C, (le, lz), BW(*SAME(str(s) if rid != 'R006766' else '1131')), x=x, title=CA)
R(FAT, None, 'Abd al-Majid', '阿卜杜勒-马吉德', 1130, 1132, PR, ('regent from al-Amir\'s death, held prisoner by Kutayfat December 1130 – December 1131',
  '自阿米尔卒起摄政，1130年12月至1131年12月为库泰法特所囚'), BW('interregnum, rule by al-Hafiz as regent but not yet caliph (1130)', '空位期，哈菲兹以摄政身份统治而尚未称哈里发（1130年）'),
  title=RG, role='regent', alt=('al-Hafiz', '哈菲兹'))
VIZ = [  # (name, zh, start, end, certainty, remark en, remark zh)
    ('Badr al-Jamali', '巴德尔·贾马利', 1074, 1094, C, 'Armenian commander, "Commander of the Armies"; died 1094', '亚美尼亚裔将领，“军队统帅”；1094年卒'),
    ('al-Afdal Shahanshah', '阿夫达勒·沙罕沙', 1094, 1121, C, 'Son of Badr; murdered December 1121', '巴德尔之子；1121年12月遇刺'),
    ('al-Ma\'mun al-Bata\'ihi', '马蒙·巴塔伊希', 1121, 1125, C, 'Arrested by al-Amir (1125); the office then vacant to 1130', '为阿米尔所拘（1125年）；此后至1130年空缺'),
    ('Abu Ali Ahmad Kutayfat', '阿布·阿里·艾哈迈德·库泰法特', 1130, 1131, C, 'Son of al-Afdal; seized power and proclaimed the Twelver hidden imam; killed December 1131', '阿夫达勒之子；夺权并奉十二伊玛目派之隐遁伊玛目；1131年12月被杀'),
    ('Abu\'l-Fath Yanis', '阿布·法特·亚尼斯', 1131, 1132, PR, 'Armenian commander who overthrew Kutayfat', '推翻库泰法特之亚美尼亚裔将领'),
    ('Bahram al-Armani', '巴赫拉姆·阿尔马尼', 1135, 1137, C, 'An Armenian Christian, overthrown by Ridwan', '亚美尼亚基督徒，为里德万所推翻'),
    ('Ridwan ibn Walakhshi', '里德万·伊本·瓦拉赫希', 1137, 1139, C, 'Fled after a failed coup; the office vacant 1139–1149', '政变失败后出逃；1139—1149年职位空缺'),
    ('al-Adil ibn al-Sallar', '阿迪勒·伊本·萨拉尔', 1149, 1153, C, 'Governor of Alexandria who seized the vizierate; murdered 1153', '亚历山大总督，夺取维齐尔之位；1153年遇刺'),
    ('Abbas ibn Abi al-Futuh', '阿拔斯·伊本·阿比·富图赫', 1153, 1154, C, 'Murdered his stepfather and the caliph al-Zafir', '杀其继父与哈里发扎菲尔'),
    ('Tala\'i ibn Ruzzik', '塔拉伊·伊本·鲁齐克', 1154, 1160, C, 'De facto ruler of Egypt; killed 1161 in some accounts', '埃及之实际统治者；或谓1161年被杀'),
    ('Ruzzik ibn Tala\'i', '鲁齐克·伊本·塔拉伊', 1160, 1162, C, 'Overthrown by Shawar', '为沙瓦尔所推翻'),
    ('Shawar ibn Mujir al-Sa\'di', '沙瓦尔·伊本·穆吉尔·萨迪', 1162, 1163, C, 'First tenure; overthrown by Dirgham (August 1163)', '第一任；为迪尔加姆所推翻（1163年8月）'),
    ('Dirgham ibn Amir', '迪尔加姆·伊本·阿米尔', 1163, 1164, C, 'Killed when Shawar returned with Shirkuh (1164)', '沙瓦尔偕希尔库赫归来时被杀（1164年）'),
    ('Shawar ibn Mujir al-Sa\'di', '沙瓦尔·伊本·穆吉尔·萨迪', 1164, 1169, PR, 'Second tenure (the list: 1163–1168); killed by Shirkuh\'s men January 1169', '第二任（列表作1163—1168年）；1169年1月为希尔库赫部众所杀'),
    ('Asad al-Din Shirkuh', '阿萨德丁·希尔库赫', 1169, 1169, PR, 'The Zengid general; vizier January to March 1169 (the list: 1168–1169)', '赞吉将领；1169年1月至3月任维齐尔（列表作1168—1169年）'),
    ('Saladin', '萨拉丁', 1169, 1171, C, 'Nephew of Shirkuh; ended the caliphate (1171)', '希尔库赫之侄；终结哈里发国（1171年）')]
for nm, zh, s, e, cert, xe, xz in VIZ:
    R(FAT, None, nm, zh, s, e, cert, (f'vizier {s}–{e} in "Vizier (Fatimid Caliphate)"', f'“法蒂玛维齐尔”列表作{s}—{e}年任维齐尔'),
      ('Bosworth (no. 27): the viziers held the executive and military leadership in the 12th century', '博斯沃思（第27号）：12世纪维齐尔执掌行政与军事'),
      x=(xe, xz), title=WZ, role='effective_ruler', src=SRCF)

# --- the Mamluk Sultanate: 55 legacy rows checked against "List of Mamluk sultans" and Bosworth; 3 added
assert len(d.rulers(MAM)) == 55
MR = [  # rid, name, zh, start, end, enwiki remark en, zh
    ('R009852', 'Shajar al-Durr', '舍哲尔·杜尔', 1250, 1250, '2 May – 30 July 1250; abdicated to Aybak', '1250年5月2日—7月30日；让位于艾伯克'),
    ('R009853', 'Aybak', '艾伯克', 1250, 1250, 'first reign 31 July – 4 August 1250 (legacy 1250–1257)', '第一次在位1250年7月31日—8月4日（旧数据作1250—1257年）'),
    ('R009854', 'Al-Mansur Ali', '阿里', 1257, 1259, '15 April 1257 – November 1259', '1257年4月15日—1259年11月'),
    ('R009855', 'Qutuz', '古突兹', 1259, 1260, 'November 1259 – 24 October 1260; Ain Jalut', '1259年11月—1260年10月24日；阿因札鲁特'),
    ('R009856', 'Baybars', '拜伯尔斯', 1260, 1277, '24 October 1260 – 1 July 1277', '1260年10月24日—1277年7月1日'),
    ('R009857', 'Baraka', '拜拉卡', 1277, 1279, '3 July 1277 – August 1279', '1277年7月3日—1279年8月'),
    ('R009858', 'Salamish', '萨拉米什', 1279, 1279, 'August – November 1279', '1279年8月—11月'),
    ('R009859', 'Qalawun', '嘉拉温', 1279, 1290, 'November 1279 – 10 November 1290', '1279年11月—1290年11月10日'),
    ('R009860', 'Khalil', '哈利勒', 1290, 1293, '12 November 1290 – 12 December 1293; Bosworth notes a doubtful Baydara (1293)', '1290年11月12日—1293年12月12日；博斯沃思另列存疑之拜达拉（1293年）'),
    ('R009861', 'Al-Nasir Muhammad', '纳西尔·穆罕默德', 1293, 1294, 'first reign, 14 December 1293 – December 1294', '第一次在位，1293年12月14日—1294年12月'),
    ('R009862', 'Kitbugha', '怯的不花', 1294, 1296, 'December 1294 – 7 December 1296', '1294年12月—1296年12月7日'),
    ('R009863', 'Lajin', '拉金', 1296, 1299, '7 December 1296 – 16 January 1299', '1296年12月7日—1299年1月16日'),
    ('R009864', 'Al-Nasir Muhammad', '纳西尔·穆罕默德', 1299, 1309, 'second reign, 16 January 1299 – March 1309', '第二次在位，1299年1月16日—1309年3月'),
    ('R009865', 'Baybars II', '拜伯尔斯二世', 1309, 1310, 'April 1309 – 5 March 1310', '1309年4月—1310年3月5日'),
    ('R009866', 'Al-Nasir Muhammad', '纳西尔·穆罕默德', 1310, 1341, 'third reign, 5 March 1310 – 6 June 1341', '第三次在位，1310年3月5日—1341年6月6日'),
    ('R009867', 'Abu Bakr', '艾卜·巴克尔', 1341, 1341, '8 June – August 1341', '1341年6月8日—8月'),
    ('R009868', 'Kujuk', '库朱克', 1341, 1342, 'August 1341 – 21 January 1342', '1341年8月—1342年1月21日'),
    ('R009869', 'An-Nasir Ahmad', '纳西尔·艾哈迈德', 1342, 1342, '21 January – 27 June 1342', '1342年1月21日—6月27日'),
    ('R009870', 'As-Salih Isma\'il', '萨利赫·伊斯玛仪', 1342, 1345, '27 June 1342 – 3 August 1345', '1342年6月27日—1345年8月3日'),
    ('R009871', 'Al-Kamil Sha\'ban', '卡米勒·沙班', 1345, 1346, '3 August 1345 – 18 September 1346', '1345年8月3日—1346年9月18日'),
    ('R009872', 'Al-Muzaffar Hajji', '穆扎法尔·哈吉', 1346, 1347, '18 September 1346 – 10 December 1347', '1346年9月18日—1347年12月10日'),
    ('R009873', 'Al-Nasir Hasan', '纳西尔·哈桑', 1347, 1351, 'first reign, December 1347 – 21 August 1351', '第一次在位，1347年12月—1351年8月21日'),
    ('R009874', 'As-Salih Salih', '萨利赫', 1351, 1354, '21 August 1351 – 20 October 1354', '1351年8月21日—1354年10月20日'),
    ('R009875', 'Al-Nasir Hasan', '纳西尔·哈桑', 1354, 1361, 'second reign, 20 October 1354 – 16 March 1361', '第二次在位，1354年10月20日—1361年3月16日'),
    ('R009876', 'Al-Mansur Muhammad', '曼苏尔·穆罕默德', 1361, 1363, '17 March 1361 – 29 May 1363', '1361年3月17日—1363年5月29日'),
    ('R009877', 'Al-Ashraf Sha\'ban', '阿什拉夫·沙班', 1363, 1377, '29 May 1363 – 15 March 1377', '1363年5月29日—1377年3月15日'),
    ('R009878', 'Al-Mansur Ali II', '曼苏尔·阿里二世', 1377, 1381, '15 March 1377 – 19 May 1381', '1377年3月15日—1381年5月19日'),
    ('R009879', 'As-Salih Hajji II', '萨利赫·哈吉二世', 1381, 1382, 'first reign, 19 May 1381 – 26 November 1382', '第一次在位，1381年5月19日—1382年11月26日'),
    ('R013632', 'Barquq', '巴尔库克', 1382, 1389, 'first reign, 26 November 1382 – 1 June 1389', '第一次在位，1382年11月26日—1389年6月1日'),
    ('R013633', 'As-Salih Hajji II', '萨利赫·哈吉二世', 1389, 1390, 'second reign, 1 June 1389 – January 1390', '第二次在位，1389年6月1日—1390年1月'),
    ('R013634', 'Barquq', '巴尔库克', 1390, 1399, 'second reign, 21 January 1390 – 20 June 1399', '第二次在位，1390年1月21日—1399年6月20日'),
    ('R013635', 'An-Nasir Faraj', '纳西尔·法拉吉', 1399, 1405, 'first reign, 20 June 1399 – 20 September 1405', '第一次在位，1399年6月20日—1405年9月20日'),
    ('R013636', 'Al-Mansur Abd al-Aziz', '曼苏尔·阿卜杜勒-阿齐兹', 1405, 1405, '20 September – November 1405', '1405年9月20日—11月'),
    ('R013637', 'An-Nasir Faraj', '纳西尔·法拉吉', 1405, 1412, 'second reign, November 1405 – 23 May 1412', '第二次在位，1405年11月—1412年5月23日'),
    ('R013638', 'Al-Musta\'in', '穆斯泰因', 1412, 1412, 'the Abbasid caliph, sultan 23 May – 6 November 1412', '阿拔斯哈里发，1412年5月23日—11月6日任苏丹'),
    ('R013639', 'Al-Mu\'ayyad Shaykh', '穆艾耶德·希哈布丁', 1412, 1421, '6 November 1412 – 13 January 1421', '1412年11月6日—1421年1月13日'),
    ('R013640', 'Al-Muzaffar Ahmad', '穆扎法尔·艾哈迈德', 1421, 1421, '13 January – 29 August 1421', '1421年1月13日—8月29日'),
    ('R013641', 'Az-Zahir Tatar', '扎希尔·塔塔尔', 1421, 1421, '29 August – 30 November 1421', '1421年8月29日—11月30日'),
    ('R013642', 'As-Salih Muhammad', '萨利赫·穆罕默德', 1421, 1422, '30 November 1421 – 1 April 1422', '1421年11月30日—1422年4月1日'),
    ('R013643', 'Barsbay', '巴尔斯拜', 1422, 1438, '1 April 1422 – 7 June 1438', '1422年4月1日—1438年6月7日'),
    ('R013644', 'Al-Aziz Yusuf', '阿齐兹·优素福', 1438, 1438, '7 June – 9 September 1438', '1438年6月7日—9月9日'),
    ('R013645', 'Jaqmaq', '贾克马克', 1438, 1453, '9 September 1438 – 1 February 1453', '1438年9月9日—1453年2月1日'),
    ('R013646', 'Al-Mansur Uthman', '曼苏尔·奥斯曼', 1453, 1453, '1 February – 15 March 1453', '1453年2月1日—3月15日'),
    ('R013647', 'Inal', '伊纳尔', 1453, 1461, '15 March 1453 – 26 February 1461', '1453年3月15日—1461年2月26日'),
    ('R013648', 'Al-Mu\'ayyad Ahmad', '穆艾耶德·艾哈迈德', 1461, 1461, '26 February – 28 June 1461', '1461年2月26日—6月28日'),
    ('R013649', 'Khushqadam', '库什卡达姆', 1461, 1467, '28 June 1461 – 9 October 1467', '1461年6月28日—1467年10月9日'),
    ('R013650', 'Bilbay', '比勒拜', 1467, 1467, 'az-Zahir Bilbay, 9 October – 4 December 1467 (legacy name Yalbay)', '扎希尔·比勒拜，1467年10月9日—12月4日（旧数据名作亚尔贝）'),
    ('R013651', 'Timurbugha', '帖木儿不花', 1467, 1468, '4 December 1467 – 31 January 1468', '1467年12月4日—1468年1月31日'),
    ('R013652', 'Qaitbay', '盖特拜', 1468, 1496, '31 January 1468 – 7 August 1496', '1468年1月31日—1496年8月7日'),
    ('R013653', 'An-Nasir Muhammad ibn Qaitbay', '纳西尔·穆罕默德', 1496, 1498, '7 August 1496 – 31 October 1498', '1496年8月7日—1498年10月31日'),
    ('R013654', 'Az-Zahir Qansuh', '扎希尔·坎苏', 1498, 1500, '31 October 1498 – 30 June 1500', '1498年10月31日—1500年6月30日'),
    ('R013655', 'Al-Ashraf Janbalat', '阿什拉夫·占巴拉特', 1500, 1501, '30 June 1500 – 25 January 1501', '1500年6月30日—1501年1月25日'),
    ('R013656', 'Tuman Bay I', '图曼拜一世', 1501, 1501, '25 January – 20 April 1501', '1501年1月25日—4月20日'),
    ('R013657', 'Qansuh al-Ghuri', '坎苏·盖乌里', 1501, 1516, '20 April 1501 – 24 August 1516; killed at Marj Dabiq', '1501年4月20日—1516年8月24日；死于达比克草原'),
    ('R013658', 'Tuman Bay II', '图曼拜二世', 1516, 1517, '17 October 1516 – 15 April 1517', '1516年10月17日—1517年4月15日')]
for rid, nm, zh, s, e, le, lz in MR:
    alt = ('Yalbay', '亚尔贝') if rid == 'R013650' else None
    R(MAM, rid, nm, zh, s, e, C, (le, lz), BW('the same sultan and accession year in the Bahri and Burji lines', '巴赫里与布尔吉两系中同一苏丹与即位年'), title=SU, alt=alt)
R(MAM, None, 'Al-Ashraf Musa', '阿什拉夫·穆萨', 1250, 1254, PR, ('the interregnum of al-Ashraf Musa, August 1250 – 1254', '阿什拉夫·穆萨之空位期，1250年8月—1254年'),
  BW('Ayyubid nominal sultan 648/1250', '阿尤布系名义苏丹，回历648年/1250年'), x=('An Ayyubid child raised as co-sultan with Aybak as atabeg; deposed by Aybak (1254)', '以艾伯克为阿塔贝格而拥立之阿尤布幼主；为艾伯克所废（1254年）'), title=SU)
R(MAM, None, 'Aybak', '艾伯克', 1250, 1254, PR, ('atabeg for al-Ashraf Musa, August 1250 – 1254', '1250年8月—1254年为阿什拉夫·穆萨之阿塔贝格'),
  BW('Aybak held the power between his two reigns', '艾伯克于两次在位之间执掌实权'), title='title.atabeg', role='effective_ruler')
R(MAM, None, 'Aybak', '艾伯克', 1254, 1257, C, ('second reign, 1254 – 10 April 1257; killed on Shajar al-Durr\'s orders', '第二次在位，1254年—1257年4月10日；奉沙贾尔·杜尔之命被杀'),
  BW('Aybak, second reign 652/1254', '艾伯克，第二次在位，回历652年/1254年'), title=SU)

# --- the Zirids: 5 legacy rows checked (D1 a: from 1048)
assert len(d.rulers(ZIR)) == 5
for rid, nm, zh, s, e, le, lz, be, bz, x in [
        ('R007955', 'Al-Mu\'izz ibn Badis', '穆伊兹·伊本·巴迪斯', 1048, 1062, '1016–1062', '1016—1062年', '1016', '1016年', ('Row from the break with the Fatimids (D1 a); emir since 1016', '自与法蒂玛决裂起计（D1 a）；1016年起为埃米尔')),
        ('R007956', 'Tamim ibn al-Mu\'izz', '塔米姆·伊本·穆伊兹', 1062, 1108, '1062–1108', '1062—1108年', '1062', '1062年', ('', '')),
        ('R007957', 'Yahya ibn Tamim', '叶海亚·伊本·塔米姆', 1108, 1116, '1108–1116', '1108—1116年', '1108', '1108年', ('Assassinated 1116', '1116年遇刺')),
        ('R007958', 'Ali ibn Yahya', '阿里·伊本·叶海亚', 1116, 1121, '1116–1121', '1116—1121年', '1116', '1116年', ('', '')),
        ('R007959', 'Al-Hasan ibn Ali', '哈桑·伊本·阿里', 1121, 1148, '1121–1148', '1121—1148年', '1121–1148; Almohad governor of Mahdia to 1163', '1121—1148年；至1163年为穆瓦希德之马赫迪耶总督', ('Fled when the Normans took Mahdia (1148)', '诺曼人取马赫迪耶时出逃（1148年）'))]:
    R(ZIR, rid, nm, zh, s, e, C, (le, lz), BW(be, bz), x=x, sp=CI if rid == 'R007955' else '')

# --- the Hammadids: 9 legacy rows checked
assert len(d.rulers(HAM)) == 9
for rid, nm, zh, s, e, le, lz, be, bz, cert in [
        ('R007665', 'Hammad ibn Buluggin', '哈马德·伊本·布鲁金', 1015, 1028, '1015–1028 (legacy 1014–1029)', '1015—1028年（旧数据作1014—1029年）', '1015', '1015年', C),
        ('R007666', 'Qaid ibn Hammad', '卡伊德·伊本·哈马德', 1028, 1054, '1028–1054 (legacy start 1029)', '1028—1054年（旧数据起年作1029年）', '1028', '1028年', C),
        ('R007667', 'Muhsin ibn Qaid', '穆赫辛·伊本·卡伊德', 1054, 1055, '1054–1055', '1054—1055年', '1054', '1054年', C),
        ('R007668', 'Buluggin ibn Muhammad', '布鲁金·伊本·穆罕默德', 1055, 1062, '1055–1062', '1055—1062年', '1055', '1055年', C),
        ('R007669', 'Nasir ibn Alnas', '纳西尔·伊本·阿勒纳斯', 1062, 1088, '1062–1088', '1062—1088年', '1062', '1062年', C),
        ('R007670', 'Al-Mansur ibn al-Nasir', '曼苏尔·伊本·纳西尔', 1088, 1105, '1088–1105', '1088—1105年', '1088', '1088年', C),
        ('R007671', 'Badis ibn Mansur', '巴迪斯·伊本·曼苏尔', 1105, 1105, '1105', '1105年', '1105', '1105年', C),
        ('R007672', 'Abd al-Aziz ibn Mansur', '阿卜杜勒-阿齐兹·伊本·曼苏尔', 1105, 1121, '1105–1121', '1105—1121年', '1105', '1105年', C),
        ('R007673', 'Yahya ibn Abd al-Aziz', '叶海亚·伊本·阿卜杜勒-阿齐兹', 1121, 1152, '1121–1152', '1121—1152年', '1121 or 1124–1152; died 1162', '1121或1124—1152年；1162年卒', PR)]:
    R(HAM, rid, nm, zh, s, e, cert, (le, lz), BW(be, bz))

# --- the added principalities (D2–D5 a): 20 rows
for pid_, nm, zh, s, e, cert, le, lz, xe, xz, title, sp, ep in [
        (KHU, 'Abd al-Haqq ibn Abd al-Aziz ibn Khurasan', '阿卜杜勒-哈克·伊本·阿卜杜勒-阿齐兹·伊本·呼罗珊', 1059, 1095, PR, '1059–1095', '1059—1095年', 'Appointed by the Hammadid al-Nasir; the infobox has 1058', '由哈马德王朝纳西尔任命；信息框作1058年', SH, CI, ''),
        (KHU, 'Abd al-Aziz ibn Abd al-Haqq', '阿卜杜勒-阿齐兹·伊本·阿卜杜勒-哈克', 1095, 1105, PR, '1095–1105', '1095—1105年', 'Recognised the Zirids', '奉齐里', SH, '', ''),
        (KHU, 'Abu al-Tahir Isma\'il ibn Abd al-Haqq', '阿布·塔希尔·伊斯玛仪·伊本·阿卜杜勒-哈克', 1105, 1107, PR, '1105–1107', '1105—1107年', '', '', SH, '', ''),
        (KHU, 'Ahmad ibn Abd al-Aziz', '艾哈迈德·伊本·阿卜杜勒-阿齐兹', 1107, 1128, PR, '1107–1128', '1107—1128年', 'Deposed by the Hammadids (1128)', '为哈马德王朝所废（1128年）', SH, '', ''),
        (KHU, 'Abu Bakr ibn Isma\'il', '阿布·伯克尔·伊本·伊斯玛仪', 1148, 1149, PR, '1148–1148/1149 (seven months)', '1148—1148/1149年（七个月）', 'Drowned by his nephew', '为其侄所溺杀', SH, '', CI),
        (KHU, 'Abd Allah ibn Abd al-Aziz', '阿卜杜拉·伊本·阿卜杜勒-阿齐兹', 1149, 1159, PR, '1149–1159', '1149—1159年', '', '', SH, CI, ''),
        (KHU, 'Ali ibn Ahmad ibn Abd al-Aziz', '阿里·伊本·艾哈迈德·伊本·阿卜杜勒-阿齐兹', 1159, 1159, PR, '1159 (five months)', '1159年（五个月）', 'Exiled by the Almohads', '为穆瓦希德所流放', SH, '', ''),
        (RAN, 'Abdallah ibn Muhammad ibn al-Rand', '阿卜杜拉·伊本·穆罕默德·伊本·兰德', 1053, 1072, PR, '1053–1072', '1053—1072年', 'The Zirid governor who made himself independent', '自立之齐里总督', EM, CI, ''),
        (RAN, 'Abu Umar al-Mu\'tazz ibn Abdallah', '阿布·欧麦尔·穆阿台兹·伊本·阿卜杜拉', 1072, 1159, DI, '1072–1159', '1072—1159年', 'Blind in old age, his grandson Yahya ibn Tamim governing; died at Béjaïa 1162, said to be 114', '晚年失明，由其孙叶海亚·伊本·塔米姆代治；1162年卒于贝贾亚，据称114岁', EM, '', ''),
        (JAM, 'Makki ibn Kamil', '马基·伊本·卡米勒', 1096, 1106, PR, '1096–1106 (accession 1095–1097, death 1101–1106 in other accounts)', '1096—1106年（他说即位于1095至1097年，卒于1101至1106年）', '', '', EM, CI, CI),
        (JAM, 'Rafi\' ibn Makki', '拉菲·伊本·马基', 1106, None, PR, '1106–?', '1106年—？', 'War with Ali ibn Yahya 1117–1121; his end unknown', '1117—1121年与阿里·伊本·叶海亚交战；其终不详', EM, CI, ''),
        (JAM, 'Rushaid ibn Kamil', '鲁沙伊德·伊本·卡米勒', 1147, None, PR, '?–1147 (died 1147); coins in al-Muqtafi\'s name (1136–1160)', '？—1147年（1147年卒）；以穆克塔菲（1136—1160年）之名铸币', 'Row kept as a floruit row ending in 1147: his accession is unknown', '作在世行处理，止于1147年：即位年不详', EM, 'floruit', ''),
        (JAM, 'Muhammad ibn Rushaid', '穆罕默德·伊本·鲁沙伊德', 1147, 1147, DI, '1147', '1147年', 'Displaced by the freedman Yusuf, who submitted to Roger II', '为释奴优素福所逐，后者称臣于罗杰二世', EM, '', ''),
        (JAM, 'Mudafi\' ibn Rushaid', '穆达菲·伊本·鲁沙伊德', 1147, 1159, PR, '1147–1159', '1147—1159年', 'Submitted to Roger II 1148; fled before the Almohads September 1159', '1148年称臣于罗杰二世；1159年9月于穆瓦希德前出逃', EM, '', ''),
        (KHZ, 'Fulful ibn Sa\'id ibn Khazrun', '富勒富勒·伊本·赛义德·伊本·哈兹伦', 1001, 1009, PR, '1000/1001–1009/1010', '1000/1001—1009/1010年', '', '', EM, CI, CI),
        (KHZ, 'Warru ibn Sa\'id', '瓦鲁·伊本·赛义德', 1009, 1014, PR, '1009/1010–1014/1015', '1009/1010—1014/1015年', '', '', EM, CI, CI),
        (KHZ, 'Khalifa ibn Warru', '哈利法·伊本·瓦鲁', 1015, None, DI, 'c. 1015–? (died under the caliph al-Zahir, 1021–1036)', '约1015年—？（卒于哈里发扎希尔在位期间，1021—1036年）', 'Confirmed as governor of Tripoli by al-Zahir (1026–27)', '受扎希尔确认为的黎波里总督（1026—27年）', EM, CI, ''),
        (KHZ, 'Sa\'id ibn Khazrun', '赛义德·伊本·哈兹伦', 1037, 1037, DI, '?–1037/1038', '？—1037/1038年', 'Floruit; his accession is unknown', '在世行；即位年不详', EM, 'floruit', CI),
        (KHZ, 'Khazrun ibn Khalifa', '哈兹伦·伊本·哈利法', 1037, 1038, DI, '1037/1038–1038', '1037/1038—1038年', '', '', EM, CI, ''),
        (KHZ, 'al-Muntasir ibn Khazrun', '蒙塔西尔·伊本·哈兹伦', 1038, 1076, DI, '1038–1049 in the list; the text: ruler "for a long period", killed after his expedition of c. 1075', '列表作1038—1049年；正文：统治“甚久”，约1075年西征后被杀', 'Span end (D5 a)', '区间止点（D5 a）', EM, '', CI)]:
    R(pid_, None, nm, zh, s, e, cert, (le, lz), NH, x=(xe, xz), title=title, sp=sp, ep=ep)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
AR = ('Arabic, the language of the court, coinage and administration', '阿拉伯语，宫廷、钱币与行政之语言')
CO = ('Coptic, still spoken by much of the Egyptian population', '科普特语，埃及人口中仍有相当部分使用')
COPT = ('The Coptic Church of the Christian population', '基督徒人口之科普特教会')
BE_ = ('Berber, the language of the tribes and the countryside', '柏柏尔语，诸部落与乡村之语言')
ATT = [
    (TUL, 'government_type', 'gov.mon.absolute', '', 868, 905, 'Hereditary emirs under the Abbasid caliph\'s name', '奉阿拔斯哈里发之名之世袭埃米尔', C),
    (TUL, 'language', 'lang.classical_arabic', 'official', 868, 905, AR[0], AR[1], C),
    (TUL, 'language', 'lang.coptic', 'major', 868, 905, CO[0], CO[1], DI),
    (TUL, 'religion', 'rel.sunni_islam', 'official', 868, 905, 'Sunni Islam of the emirs and the cadis of Fustat', '埃米尔与福斯塔特法官之逊尼派伊斯兰教', C),
    (TUL, 'religion', 'rel.oriental_orthodoxy', 'major', 868, 905, COPT[0], COPT[1], DI),
    (TUL, 'ethnic_group', 'eth.turkic', 'ruling', 868, 905, 'A Turkish military house from Bukhara', '出自布哈拉之突厥军人家族', C),
    (IKH, 'government_type', 'gov.mon.absolute', '', 935, 946, 'A hereditary governor-emir under the caliph\'s name', '奉哈里发之名之世袭总督埃米尔', C),
    (IKH, 'government_type', 'gov.mon.dual', '', 946, 966, 'Al-Ikhshid\'s sons as emirs, Kafur governing as regent', '伊赫什德诸子为埃米尔，卡夫尔以摄政执政', C),
    (IKH, 'government_type', 'gov.mon.absolute', '', 966, 969, 'Kafur ruling alone, then al-Ikhshid\'s grandson', '卡夫尔独治，后为伊赫什德之孙', C),
    (IKH, 'language', 'lang.classical_arabic', 'official', 935, 969, AR[0], AR[1], C),
    (IKH, 'language', 'lang.coptic', 'major', 935, 969, CO[0], CO[1], DI),
    (IKH, 'religion', 'rel.sunni_islam', 'official', 935, 969, 'Sunni Islam', '逊尼派伊斯兰教', C),
    (IKH, 'religion', 'rel.oriental_orthodoxy', 'major', 935, 969, COPT[0], COPT[1], DI),
    (IKH, 'ethnic_group', 'eth.turkic', 'ruling', 935, 966, 'A Turkish military house from Ferghana', '出自费尔干纳之突厥军人家族', C),
    (IKH, 'ethnic_group', 'eth.nubian', 'ruling', 966, 968, 'Kafur, a Nubian freedman', '努比亚释奴卡夫尔', PR),
    (IKH, 'ethnic_group', 'eth.turkic', 'ruling', 968, 969, 'Al-Ikhshid\'s grandson', '伊赫什德之孙', C),
    (FAT, 'government_type', 'gov.mon.absolute', '', 909, 1074, 'Isma\'ili imam-caliphs ruling through the dawa and the diwans', '经宣教组织与诸迪万统治之伊斯玛仪派伊玛目哈里发', C),
    (FAT, 'government_type', 'gov.mon.dual', '', 1074, 1171, 'The caliph beside the vizier of the sword, who held the government and the army (S290 D6 a; the office vacant 1125–1130 and 1139–1149)',
     '哈里发与执掌政府与军队之“佩剑维齐尔”并存（S290 D6 a；1125—1130年与1139—1149年职位空缺）', PR),
    (FAT, 'language', 'lang.classical_arabic', 'official', 909, 1171, AR[0], AR[1], C),
    (FAT, 'language', 'lang.berber', 'major', 909, 969, BE_[0], BE_[1], PR),
    (FAT, 'language', 'lang.coptic', 'major', 969, 1171, CO[0] + ' (declining)', CO[1] + '（渐衰）', DI),
    (FAT, 'religion', 'rel.ismaili_islam', 'official', 909, 1171, 'Isma\'ili Shi\'ism of the caliphs (Kutayfat\'s Twelver interlude of 1130–1131 noted)', '哈里发之伊斯玛仪派什叶派（1130—1131年库泰法特之十二伊玛目派插曲另注）', C),
    (FAT, 'religion', 'rel.sunni_islam', 'majority', 909, 1171, 'Sunni Islam of most Muslim subjects', '多数穆斯林臣民之逊尼派伊斯兰教', DI),
    (FAT, 'religion', 'rel.oriental_orthodoxy', 'major', 969, 1171, COPT[0], COPT[1], DI),
    (FAT, 'ethnic_group', 'eth.arab', 'ruling', 909, 1171, 'The imams\' house, claiming Alid descent', '自称阿里后裔之伊玛目家族', PR),
    (MAM, 'government_type', 'gov.mon.absolute', '', 1250, 1517, 'Sultans raised from the mamluk households, ruling with the great emirs', '出自马穆鲁克家族、与大埃米尔共治之苏丹', C),
    (MAM, 'language', 'lang.classical_arabic', 'official', 1250, 1517, AR[0], AR[1], C),
    (MAM, 'language', 'lang.turkic', 'minor', 1250, 1517, 'Kipchak Turkish of the military elite', '军事精英之钦察突厥语', PR),
    (MAM, 'religion', 'rel.sunni_islam', 'official', 1250, 1517, 'Sunni Islam, with chief judges of the four schools from 1265', '逊尼派伊斯兰教，1265年起设四派大法官', C),
    (MAM, 'religion', 'rel.oriental_orthodoxy', 'minor', 1250, 1517, COPT[0], COPT[1], DI),
    (MAM, 'ethnic_group', 'eth.kipchak', 'ruling', 1250, 1382, 'Mostly Kipchak Turkish mamluks (the Bahri)', '以钦察突厥马穆鲁克为主（巴赫里）', C),
    (MAM, 'ethnic_group', 'eth.circassian', 'ruling', 1382, 1517, 'Mostly Circassian mamluks (the Burji)', '以切尔克斯马穆鲁克为主（布尔吉）', C),
    (ZIR, 'government_type', 'gov.mon.absolute', '', 1048, 1148, 'Hereditary Sanhaja emirs', '世袭之桑哈贾埃米尔', C),
    (ZIR, 'language', 'lang.classical_arabic', 'official', 1048, 1148, AR[0], AR[1], C),
    (ZIR, 'language', 'lang.berber', 'major', 1048, 1148, BE_[0], BE_[1], PR),
    (ZIR, 'religion', 'rel.sunni_islam', 'official', 1048, 1148, 'Maliki Sunnism, adopted at the break with the Fatimids', '与法蒂玛决裂时所奉之马利基派逊尼派', C),
    (ZIR, 'ethnic_group', 'eth.berber', 'ruling', 1048, 1148, 'The Sanhaja house of Ziri ibn Manad', '桑哈贾部齐里·伊本·马纳德家族', C),
    (HAM, 'government_type', 'gov.mon.absolute', '', 1015, 1152, 'Hereditary Sanhaja emirs', '世袭之桑哈贾埃米尔', C),
    (HAM, 'language', 'lang.classical_arabic', 'official', 1015, 1152, AR[0], AR[1], C),
    (HAM, 'language', 'lang.berber', 'major', 1015, 1152, BE_[0], BE_[1], PR),
    (HAM, 'religion', 'rel.sunni_islam', 'official', 1015, 1152, 'Sunni Islam (the khutba moved between the Abbasids and the Fatimids)', '逊尼派伊斯兰教（呼图白在阿拔斯与法蒂玛之间更替）', DI),
    (HAM, 'ethnic_group', 'eth.berber', 'ruling', 1015, 1152, 'The Sanhaja house of Hammad', '桑哈贾部哈马德家族', C),
    (KHU, 'government_type', 'gov.mon', '', 1059, 1128, 'A hereditary shaykh with a council of the notables (to Ahmad)', '与显贵议事会共治之世袭谢赫（至艾哈迈德）', PR),
    (KHU, 'government_type', 'gov.mon', '', 1148, 1159, 'Hereditary shaykhs of the restored house', '复国家族之世袭谢赫', PR),
    (KHU, 'language', 'lang.classical_arabic', 'official', 1059, 1128, AR[0], AR[1], C),
    (KHU, 'language', 'lang.classical_arabic', 'official', 1148, 1159, AR[0], AR[1], C),
    (KHU, 'religion', 'rel.sunni_islam', 'official', 1059, 1128, 'Sunni Islam', '逊尼派伊斯兰教', C),
    (KHU, 'religion', 'rel.sunni_islam', 'official', 1148, 1159, 'Sunni Islam', '逊尼派伊斯兰教', C),
    (KHU, 'ethnic_group', 'eth.berber', 'ruling', 1059, 1128, 'A Sanhaja house', '桑哈贾部家族', PR),
    (KHU, 'ethnic_group', 'eth.berber', 'ruling', 1148, 1159, 'A Sanhaja house', '桑哈贾部家族', PR),
    (RAN, 'government_type', 'gov.mon', '', 1053, 1159, 'Hereditary emirs', '世袭埃米尔', PR),
    (RAN, 'language', 'lang.classical_arabic', 'official', 1053, 1159, AR[0], AR[1], C),
    (RAN, 'language', 'lang.berber', 'major', 1053, 1159, BE_[0], BE_[1], PR),
    (RAN, 'religion', 'rel.sunni_islam', 'official', 1053, 1159, 'Sunni Islam (the Abbasids recognised)', '逊尼派伊斯兰教（奉阿拔斯）', PR),
    (RAN, 'ethnic_group', 'eth.berber', 'ruling', 1053, 1159, 'A Berber house (of Nefzawa or the Maghrawa)', '柏柏尔家族（出自奈夫扎瓦或马格拉瓦部）', PR),
    (JAM, 'government_type', 'gov.mon', '', 1096, 1159, 'Hereditary emirs of a Hilalian house', '希拉勒系家族之世袭埃米尔', PR),
    (JAM, 'language', 'lang.classical_arabic', 'official', 1096, 1159, AR[0], AR[1], C),
    (JAM, 'religion', 'rel.sunni_islam', 'official', 1096, 1159, 'Maliki Sunnism, the Abbasids on Rushaid\'s coins', '马利基派逊尼派，鲁沙伊德钱币上用阿拔斯之名', PR),
    (JAM, 'ethnic_group', 'eth.arab', 'ruling', 1096, 1159, 'The Dahmanid house of the Banu Riyah', '里亚赫部之达赫曼家族', C),
    (KHZ, 'government_type', 'gov.mon', '', 1001, 1076, 'Hereditary emirs of a Maghrawa house', '马格拉瓦部家族之世袭埃米尔', PR),
    (KHZ, 'language', 'lang.classical_arabic', 'official', 1001, 1076, AR[0], AR[1], PR),
    (KHZ, 'language', 'lang.berber', 'major', 1001, 1076, BE_[0], BE_[1], PR),
    (KHZ, 'religion', 'rel.sunni_islam', 'official', 1001, 1076, 'Sunni Islam', '逊尼派伊斯兰教', DI),
    (KHZ, 'ethnic_group', 'eth.berber', 'ruling', 1001, 1076, 'The Maghrawa house of Khazrun', '马格拉瓦部哈兹伦家族', C)]
for pid_, attr, val, role, s, e, nen, nzh, cert in ATT:
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert)
CAP = [(TUL, 'place.fustat', 'seat', 868, 870, 'Fustat', '福斯塔特', C),
       (TUL, 'place.al_qatai', 'seat', 870, 905, 'Al-Qata\'i, Ahmad ibn Tulun\'s new quarter north of Fustat', '卡塔伊，艾哈迈德·伊本·图伦于福斯塔特以北所建之新区', C),
       (IKH, 'place.fustat', 'seat', 935, 969, 'Fustat', '福斯塔特', C),
       (FAT, 'place.raqqada', 'seat', 909, 921, 'Raqqada, the Aghlabid palace city', '拉卡达，阿格拉布王朝之宫城', C),
       (FAT, 'place.mahdia', 'seat', 921, 948, 'Mahdia, founded by al-Mahdi', '马赫迪耶，马赫迪所建', C),
       (FAT, 'place.sabra_al_mansuriyya', 'seat', 948, 973, 'Sabra al-Mansuriyya, al-Mansur\'s palace city', '萨卜拉·曼苏里亚，曼苏尔之宫城', C),
       (FAT, 'place.cairo', 'seat', 973, 1171, 'Cairo (al-Qahira), from al-Mu\'izz\'s arrival', '开罗（卡希拉），自穆伊兹抵达起', C),
       (MAM, 'place.cairo', 'seat', 1250, 1517, 'Cairo and its citadel', '开罗及其城堡', C),
       (ZIR, 'place.sabra_al_mansuriyya', 'seat', 1048, 1057, 'Sabra al-Mansuriyya by Kairouan', '凯鲁万旁之萨卜拉·曼苏里亚', C),
       (ZIR, 'place.mahdia', 'seat', 1057, 1148, 'Mahdia, from the retreat of 1057', '马赫迪耶，1057年退守后', C),
       (HAM, 'place.qalat_bani_hammad', 'seat', 1015, 1090, 'The Qal\'a of the Banu Hammad', '哈马德堡', C),
       (HAM, 'place.bejaia', 'seat', 1090, 1152, 'Béjaïa (al-Nasiriyya)', '贝贾亚（纳西里亚）', C),
       (KHU, 'place.tunis', 'seat', 1059, 1128, 'Tunis', '突尼斯', C),
       (KHU, 'place.tunis', 'seat', 1148, 1159, 'Tunis', '突尼斯', C),
       (RAN, 'place.gafsa', 'seat', 1053, 1159, 'Gafsa', '加夫萨', C),
       (JAM, 'place.gabes', 'seat', 1096, 1159, 'Gabès, with the Qasr al-Arusayn', '加贝斯，及新人宫', C),
       (KHZ, 'place.tripoli_libya', 'seat', 1001, 1076, 'Tripoli (Waghlana near Biskra for al-Muntasir\'s last years)', '的黎波里（蒙塔西尔晚年居比斯克拉附近之瓦格拉纳）', PR)]
for pid_, pl, role, s, e, nen, nzh, cert in CAP:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (TUL, 'historiographic', 'Tulunids', '图伦家族', 868, 905, 'After the founder\'s father Tulun; the enwiki title', '因创立者之父图伦而名；英文维基标题'),
        (IKH, 'historiographic', 'Ikhshidids', '伊赫什德家族', 935, 969, 'After the title al-Ikhshid', '因“伊赫什德”称号而名'),
        (FAT, 'alternative', 'Ubaydid dynasty', '欧贝德王朝', 909, 1171, 'The name used by Sunni opponents, after Ubaydallah al-Mahdi', '逊尼派对手之称，因欧贝杜拉·马赫迪而名'),
        (MAM, 'alternative', 'Dawlat al-Atrak', '突厥人之国', 1250, 1382, '"The State of the Turks", the contemporary name of the Bahri sultanate', '“突厥人之国”，巴赫里苏丹国之同时代称呼'),
        (ZIR, 'historiographic', 'Badisids', '巴迪斯系', 1048, 1148, 'The Zirids of Ifriqiya after the division of 1015', '1015年分立后之伊夫里基亚齐里系'),
        (HAM, 'historiographic', 'Banu Hammad', '哈马德家族', 1015, 1152, 'After the ruling house', '因统治家族而名'),
        (KHU, 'historiographic', 'Banu Khurasan', '呼罗珊家族', 1059, 1128, 'The ruling house; the enwiki title', '统治家族；英文维基标题'),
        (KHU, 'historiographic', 'Banu Khurasan', '呼罗珊家族', 1148, 1159, 'The ruling house, restored', '统治家族，复国'),
        (RAN, 'historiographic', 'Banu al-Rand', '兰德家族', 1053, 1159, 'The ruling house; the enwiki title', '统治家族；英文维基标题'),
        (JAM, 'historiographic', 'Banu Jami\'', '贾米家族', 1096, 1159, 'The ruling house; the enwiki title', '统治家族；英文维基标题'),
        (KHZ, 'historiographic', 'Banu Khazrun', '哈兹伦家族', 1001, 1076, 'The ruling house; the enwiki title', '统治家族；英文维基标题')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
NP = ('no census exists; modern estimates (S290)', '无户口数据；据今人估计（S290）')
cg = lambda en, zh: (f'Cliopatria "{en}"', f'Cliopatria“{zh}”')
G = lambda name, frm, to, a, y: (a, y, 'gis', CLIO, PR, *cg(f'{name}" {frm} to {to}', f'{name}”{frm}—{to}年'))
EA = lambda pid, a, y, en, zh: (a, y, 'estimate', SRC[pid], DI, en, zh)
EST = lambda p, y, en='', zh='': (p, y, 'estimate', POPS, DI, NP[0] + en, NP[1] + zh)
EGY = ('; Egypt', '；埃及')
MEAS = {}
MEAS[TUL] = [(*G('Tulunids', 875, 877, 703.6, 876), *EST(3.5, 876, *EGY)),
             (*G('Tulunids', 878, 899, 972.6, 890), *EST(5.0, 890, '; Egypt and Syria', '；埃及与叙利亚'))]
MEAS[IKH] = [(*EA(IKH, 750, 940, 'Egypt with Palestine and southern Syria, drawn as the Tulunid layer; no Cliopatria layer', '埃及及巴勒斯坦与南叙利亚，参照图伦图层；Cliopatria无图层'), *EST(4.5, 940, '; Egypt and southern Syria', '；埃及与南叙利亚')),
             (*EA(IKH, 800, 950, 'Egypt, southern Syria with Damascus and the Hijaz', '埃及、含大马士革之南叙利亚与汉志'), *EST(4.6, 950, '; Egypt and southern Syria', '；埃及与南叙利亚')),
             (*EA(IKH, 800, 967, 'as under the regency', '同摄政时期'), *EST(4.3, 967, '; after the famines of the 960s', '；960年代饥荒之后')),
             (*EA(IKH, 750, 968, 'Egypt and Palestine as the Fatimids advanced', '法蒂玛进逼时之埃及与巴勒斯坦'), *EST(4.0, 968, *EGY))]
MEAS[FAT] = [(*G('Fatimid Caliphate', 926, 935, 389.0, 930), *EST(2.0, 930, '; Ifriqiya and Sicily', '；伊夫里基亚与西西里')),
             (*G('Fatimid Caliphate', 960, 969, 517.9, 960), *EST(2.5, 960, '; Ifriqiya, Sicily and the central Maghreb', '；伊夫里基亚、西西里与中马格里布')),
             (*G('Fatimid Caliphate', 990, 1014, 1946.5, 1000), *EST(7.0, 1000, '; Egypt, Syria, the Hijaz and the Maghreb under the Zirids', '；埃及、叙利亚、汉志与齐里治下之马格里布')),
             (*G('Fatimid Caliphate', 1028, 1055, 1470.4, 1040), *EST(6.0, 1040, '; Egypt, Syria and nominally Ifriqiya', '；埃及、叙利亚与名义上之伊夫里基亚')),
             (*G('Fatimid Caliphate', 1072, 1098, 1228.4, 1080), *EST(4.5, 1080, '; after the famine of the 1060s, with the Syrian coast', '；1060年代饥荒之后，含叙利亚沿海')),
             (*G('Fatimid Caliphate', 1111, 1151, 801.0, 1140), *EST(4.0, 1140, *EGY))]
MEAS[MAM] = [(*G('Mamluk Sultanate', 1250, 1259, 1517.7, 1255), *EST(6.0, 1255, '; Egypt and, from 1260, Syria', '；埃及，1260年起含叙利亚')),
             (*G('Mamluk Sultanate', 1272, 1278, 1466.3, 1275), *EST(6.5, 1275, '; Egypt and Syria', '；埃及与叙利亚')),
             (*G('Mamluk Sultanate', 1279, 1293, 1677.7, 1290), *EST(7.5, 1300, '; Egypt and Syria before the Black Death', '；黑死病前之埃及与叙利亚')),
             (*G('Mamluk Sultanate', 1344, 1351, 1468.1, 1345), *EST(7.0, 1345, '; before the Black Death of 1347–1349', '；1347—1349年黑死病之前')),
             (*G('Mamluk Sultanate', 1385, 1401, 1480.3, 1390), *EST(5.0, 1390, '; after the plague', '；瘟疫之后')),
             (*G('Mamluk Sultanate', 1415, 1467, 1480.3, 1430), *EST(4.5, 1430, '; the 15th-century decline', '；15世纪之衰减')),
             (*G('Mamluk Sultanate', 1468, 1515, 1480.8, 1480), *EST(4.4, 1480)),
             (*G('Mamluk Sultanate', 1468, 1515, 1480.8, 1505), *EST(4.3, 1505))]
MEAS[ZIR] = [(*EA(ZIR, 200, 1050, 'Ifriqiya before Haydaran, Tripoli held by the Banu Khazrun (Cliopatria "Zirid dynasty" starts in 1056 at 113.6)', '海达兰之战前之伊夫里基亚，的黎波里为哈兹伦家族所据（Cliopatria“Zirid dynasty”1056年起作11.36万）'), *EST(1.5, 1050, '; Ifriqiya', '；伊夫里基亚')),
             (*G('Zirid dynasty', 1056, 1065, 113.6, 1062), *EST(0.8, 1062, '; the coast from Mahdia', '；马赫迪耶周边沿海')),
             (*G('Zirid dynasty', 1066, 1146, 29.7, 1120), *EST(0.5, 1120, '; the Sahel coast', '；萨赫勒沿海'))]
MEAS[HAM] = [(*G('Hammadid Dynasty', 1018, 1055, 165.0, 1030), *EST(1.0, 1030, '; the central Maghreb', '；中马格里布')),
             (*G('Hammadid Dynasty', 1056, 1065, 164.9, 1062), *EST(1.0, 1065, '; with the Ifriqiyan towns recognising al-Nasir', '；含奉纳西尔之伊夫里基亚诸城')),
             (*G('Hammadid Dynasty', 1072, 1138, 32.7, 1110), *EST(0.5, 1110, '; Béjaïa and its hinterland (the layer draws a reduced core)', '；贝贾亚及其腹地（图层所绘为缩小之核心）'))]
MEAS[KHU] = [(*EA(KHU, 6, 1100, 'Tunis and its hinterland; no Cliopatria layer', '突尼斯及其腹地；Cliopatria无图层'), *EST(0.1, 1100, '; Tunis', '；突尼斯')),
             (*EA(KHU, 5, 1150, 'Tunis', '突尼斯'), *EST(0.08, 1150, '; Tunis', '；突尼斯'))]
MEAS[RAN] = [(*EA(RAN, 25, 1080, 'Gafsa, the Djerid and Nefzaoua; no Cliopatria layer', '加夫萨、杰里德与奈夫扎瓦；Cliopatria无图层'), *EST(0.15, 1080))]
MEAS[JAM] = [(*EA(JAM, 8, 1120, 'Gabès and its oasis; no Cliopatria layer', '加贝斯及其绿洲；Cliopatria无图层'), *EST(0.06, 1120)),
             (*EA(JAM, 8, 1150, 'Gabès', '加贝斯'), *EST(0.06, 1150)),
             (*EA(JAM, 8, 1158, 'Gabès', '加贝斯'), *EST(0.06, 1158))]
MEAS[KHZ] = [(*EA(KHZ, 40, 1030, 'Tripoli and the Jafara plain; no Cliopatria layer', '的黎波里与杰法拉平原；Cliopatria无图层'), *EST(0.2, 1030))]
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
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision=kw.pop('sp', ''), end_precision=kw.pop('ep', ''),
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
for eid, pid_, role, mk, src in [('E06125', FAT, 'party', ST_, SRCF), ('E03259', MAM, 'party', '', SRCM), ('E02143', MAM, 'party', '', SRCM),
                                 ('E05048', ZIR, 'affected', '', SRCZ)]:
    d.link_event(eid, pid_, role, mk, source=src)
# the Tulunids and Ikhshidids
ev('Appointment of Ahmad ibn Tulun', '艾哈迈德·伊本·图伦受任', 'evt.succession', 868, 868, [(TUL, 'party', ST_), (ABB, 'party', '')],
   'Ahmad ibn Tulun came to Fustat as deputy of the Abbasid governor Bakbak (September 868).', '艾哈迈德·伊本·图伦以阿拔斯总督巴克巴克之副手身份抵达福斯塔特（868年9月）。', SRCT, certainty=C)
ev('Tulunid occupation of Syria', '图伦占领叙利亚', 'evt.invasion', 878, 878, [(TUL, 'party', PH_), (ABB, 'affected', '')],
   'On the death of the governor of Damascus, Ahmad ibn Tulun marched into Syria and took Damascus, Homs, Aleppo and the frontier towns.', '大马士革总督卒，艾哈迈德·伊本·图伦进军叙利亚，取大马士革、霍姆斯、阿勒颇与边境诸城。', SRCT, certainty=C)
ev('Battle of al-Tawahin', '塔瓦欣之战', 'evt.battle', 885, 885, [(TUL, 'party', ''), (ABB, 'party', '')],
   'Khumarawayh\'s army defeated the Abbasid prince Abu\'l-Abbas (the later al-Mu\'tadid) near Ramla; the regent then recognised Tulunid rule (886).', '胡马拉韦之军于拉姆拉附近击败阿拔斯王子阿布·阿拔斯（即后来之穆阿台迪德）；摄政随后承认图伦统治（886年）。', SRCT)
ev('Abbasid reconquest of Egypt (905)', '阿拔斯收复埃及（905年）', 'evt.invasion', 904, 905, [(TUL, 'affected', EN_), (ABB, 'party', '')],
   'Muhammad ibn Sulayman took Syria and then Fustat (January 905), razed al-Qata\'i and carried the Tulunid family to Baghdad.', '穆罕默德·伊本·苏莱曼先取叙利亚，后取福斯塔特（905年1月），夷平卡塔伊并押送图伦家族至巴格达。', SRCT, certainty=C)
ev('Muhammad ibn Tughj enters Fustat', '穆罕默德·伊本·突格吉入福斯塔特', 'evt.succession', 935, 935, [(IKH, 'party', ST_), (ABB, 'party', '')],
   'The new governor Muhammad ibn Tughj defeated his rival\'s forces and entered Fustat (August 935).', '新任总督穆罕默德·伊本·突格吉击败对手之军，进入福斯塔特（935年8月）。', SRCT, certainty=C)
ev('Fatimid conquest of Egypt', '法蒂玛征服埃及', 'evt.invasion', 969, 969, [(FAT, 'party', PH_), (IKH, 'affected', EN_)],
   'Jawhar\'s army entered Fustat (July 969) and founded Cairo beside it; the khutba was read for al-Mu\'izz.', '焦海尔之军进入福斯塔特（969年7月），并于其旁建开罗；呼图白改为穆伊兹而诵。', SRCF, certainty=C)
# the Fatimids
ev('Great famine of Egypt (1065–1072)', '埃及大饥荒（1065—1072年）', 'evt.famine', 1065, 1072, [(FAT, 'affected', '')],
   'Low Niles, plague and fighting between the Turkish and black regiments ruined Egypt (al-Shidda al-Uzma); al-Mustansir called in Badr al-Jamali.', '尼罗河低水、瘟疫与突厥及黑人军团之争使埃及残破（大困厄）；穆斯坦绥尔召巴德尔·贾马利。', SRCF, certainty=C)
ev('Nizari–Musta\'li schism', '尼查尔—穆斯塔利分裂', 'evt.succession', 1094, 1095, [(FAT, 'party', '')],
   'At al-Mustansir\'s death al-Afdal raised al-Musta\'li over his elder brother Nizar, who rose at Alexandria and was killed; the eastern Isma\'ilis followed Nizar.', '穆斯坦绥尔卒，阿夫达勒立穆斯塔利而黜其兄尼查尔；后者于亚历山大起事被杀；东方伊斯玛仪派奉尼查尔。', SRCF, certainty=C)
ev('Assassination of al-Amir', '阿米尔遇刺', 'evt.assassination', 1130, 1130, [(FAT, 'affected', '')],
   'Nizari assassins killed the caliph al-Amir (October 1130); the succession crisis led to Kutayfat\'s coup and the Tayyibi schism.', '尼查尔派刺客杀哈里发阿米尔（1130年10月）；继承危机引发库泰法特之政变与塔伊卜派分裂。', SRCF, certainty=C)
# the Mamluks
ev('Black Death in Egypt and Syria', '埃及与叙利亚之黑死病', 'evt.epidemic', 1347, 1349, [(MAM, 'affected', '')],
   'The plague reached Alexandria in autumn 1347 and killed perhaps a quarter to a third of the people of Egypt and Syria, with recurrences after.', '瘟疫于1347年秋至亚历山大，埃及与叙利亚人口或死四分之一至三分之一，其后屡发。', SRCM)
ev('Timur\'s invasion of Syria', '帖木儿入侵叙利亚', 'evt.invasion', 1400, 1401, [(MAM, 'affected', ''), ('P00666', 'party', '')],
   'Timur sacked Aleppo (1400) and Damascus (1401) after Faraj\'s army withdrew to Cairo.', '法拉吉之军退回开罗后，帖木儿洗劫阿勒颇（1400年）与大马士革（1401年）。', SRCM, certainty=C)
ev('Ottoman–Mamluk War (1485–1491)', '奥斯曼—马穆鲁克战争（1485—1491年）', 'evt.war', 1485, 1491, [(MAM, 'party', ''), (OTT, 'party', '')],
   'Qaitbay\'s armies fought Bayezid II in Cilicia and won at Agha Cayiri (1488) before a peace that left the Mamluks the frontier towns.', '盖特拜之军与巴耶济德二世战于奇里乞亚，胜于阿加查耶尔（1488年），后议和，边境诸城归马穆鲁克。', SRCM)
# the Zirids, Hammadids and the Hilalian invasion
ev('Revolt of Hammad ibn Buluggin', '哈马德·伊本·布鲁金起事', 'evt.revolt', 1015, 1015, [(HAM, 'party', ST_), (FAT, 'affected', '')],
   'Hammad refused to hand Constantine to Badis\'s son, killed the Shi\'ites of his lands and recognised the Abbasid caliph.', '哈马德拒以君士坦丁交予巴迪斯之子，杀其境内之什叶派，并承认阿拔斯哈里发。', SRCZ, certainty=C)
ev('Zirid break with the Fatimids', '齐里与法蒂玛决裂', 'evt.independence', 1048, 1049, [(ZIR, 'party', ST_), (FAT, 'affected', '')],
   'Al-Mu\'izz ibn Badis had the khutba read and coins struck for the Abbasid caliph and adopted the Maliki rite (1048–49; between 1041 and 1051 in the sources).', '穆伊兹·伊本·巴迪斯改以阿拔斯哈里发之名诵呼图白与铸币，并奉马利基派（1048—49年；诸史料作1041至1051年间）。', SRCZ, sp=CI, ep=CI)
ev('Hilalian invasion of Ifriqiya', '希拉勒部入侵伊夫里基亚', 'evt.invasion', 1050, 1057, [(ZIR, 'affected', ''), (HAM, 'affected', '')],
   'The Banu Hilal and Banu Sulaym, sent west from Upper Egypt, overran the Ifriqiyan countryside after the Zirid break with Cairo.', '自上埃及西遣之希拉勒部与苏莱姆部于齐里与开罗决裂后蹂躏伊夫里基亚乡村。', SRCZ, sp=CI)
ev('Battle of Haydaran', '海达兰之战', 'evt.battle', 1052, 1052, [(ZIR, 'party', '')],
   'The Banu Hilal routed al-Mu\'izz\'s Sanhaja army (14 April 1052) and opened the road to Kairouan.', '希拉勒部击溃穆伊兹之桑哈贾军（1052年4月14日），通往凯鲁万之路洞开。', SRCZ, certainty=C)
ev('Zirid withdrawal to Mahdia', '齐里退守马赫迪耶', 'evt.invasion', 1057, 1057, [(ZIR, 'affected', '')],
   'Al-Mu\'izz abandoned Kairouan and Sabra to the Arabs and moved the court to Mahdia; local houses took Tunis, Gafsa, Gabès and Sfax.', '穆伊兹弃凯鲁万与萨卜拉于阿拉伯人，迁宫廷于马赫迪耶；地方家族据突尼斯、加夫萨、加贝斯与斯法克斯。', SRCZ, certainty=C)
ev('Battle of Sabiba', '萨比巴之战', 'evt.battle', 1065, 1065, [(ZIR, 'party', ''), (HAM, 'party', '')],
   'Tamim\'s coalition with Hilalian and Sulaymi tribes defeated the Hammadid al-Nasir.', '塔米姆与希拉勒部及苏莱姆部之联军击败哈马德王朝之纳西尔。', SRCZ)
ev('Norman conquest of Mahdia', '诺曼人攻取马赫迪耶', 'evt.invasion', 1148, 1148, [(ZIR, 'affected', EN_), (SIC, 'party', '')],
   'George of Antioch\'s fleet took Mahdia, Sousse and Sfax (June–July 1148); al-Hasan fled to the Almohads.', '安条克的乔治之舰队攻取马赫迪耶、苏塞与斯法克斯（1148年6—7月）；哈桑投奔穆瓦希德。', SRCZ, certainty=C)
ev('Almohad conquest of Béjaïa', '穆瓦希德攻取贝贾亚', 'evt.invasion', 1152, 1152, [(HAM, 'affected', EN_), (ALH, 'party', '')],
   'Abd al-Mu\'min took Béjaïa and the Qal\'a; Yahya surrendered at Constantine and went into exile in Morocco.', '阿卜杜勒-穆敏取贝贾亚与哈马德堡；叶海亚于君士坦丁投降并流放摩洛哥。', SRCZ, certainty=C)
# the Hilalian-era principalities
ev('Appointment of Abd al-Haqq ibn Khurasan', '阿卜杜勒-哈克·伊本·呼罗珊受任', 'evt.succession', 1059, 1059, [(KHU, 'party', ST_), (HAM, 'party', '')],
   'At the request of the people of Tunis the Hammadid al-Nasir named Abd al-Haqq ibn Khurasan their ruler.', '应突尼斯民众之请，哈马德王朝纳西尔任命阿卜杜勒-哈克·伊本·呼罗珊为其统治者。', SRCH, sp=CI, ep=CI)
ev('Zirid siege of Tunis (1067)', '齐里围突尼斯（1067年）', 'evt.siege', 1066, 1067, [(KHU, 'affected', ''), (ZIR, 'party', '')],
   'Tamim besieged Tunis for fourteen months until Abd al-Haqq recognised Zirid authority.', '塔米姆围突尼斯十四个月，至阿卜杜勒-哈克承认齐里之权威。', SRCH, sp=CI, ep=CI)
ev('Hammadid annexation of Tunis', '哈马德吞并突尼斯', 'evt.annexation', 1128, 1128, [(KHU, 'affected', EN_), (HAM, 'party', '')],
   'The Hammadid army deposed Ahmad ibn Abd al-Aziz and Tunis was ruled by Hammadid governors.', '哈马德军废艾哈迈德·伊本·阿卜杜勒-阿齐兹，突尼斯由哈马德总督治理。', SRCH)
ev('Restoration of the Banu Khurasan', '呼罗珊家族复国', 'evt.restoration', 1148, 1148, [(KHU, 'party', ST_)],
   'After the Hammadid governors left, Abu Bakr ibn Isma\'il of the house of Khurasan was let into Tunis and made ruler.', '哈马德总督离去后，呼罗珊家族之阿布·伯克尔·伊本·伊斯玛仪被迎入突尼斯为统治者。', SRCH)
ev('Independence of Gafsa', '加夫萨自立', 'evt.independence', 1053, 1053, [(RAN, 'party', ST_)],
   'The Zirid governor Abdallah ibn al-Rand made Gafsa independent, and the Djerid towns gave him their allegiance.', '齐里总督阿卜杜拉·伊本·兰德使加夫萨自立，杰里德诸城归附之。', SRCH, sp=CI, ep=CI)
ev('Banu Jami\' capture of Gabès', '贾米家族取加贝斯', 'evt.invasion', 1096, 1096, [(JAM, 'party', ST_)],
   'Makki ibn Kamil of the Banu Riyah drove the Banu Zaghba from Gabès and became its emir.', '里亚赫部之马基·伊本·卡米勒逐扎格巴部出加贝斯而为其埃米尔。', SRCH, sp=CI, ep=CI)
ev('Zirid–Gabès war (1117–1121)', '齐里—加贝斯战争（1117—1121年）', 'evt.war', 1117, 1121, [(JAM, 'party', ''), (ZIR, 'party', '')],
   'Ali ibn Yahya blockaded Gabès against Rafi\'s fleet and Norman help; Rafi\' attacked Mahdia and Kairouan and was defeated before a mediated peace.', '阿里·伊本·叶海亚封锁加贝斯以拒拉菲之舰队与诺曼援军；拉菲攻马赫迪耶与凯鲁万失利，后经调停议和。', SRCH, sp=CI, ep=CI)
ev('Fulful ibn Khazrun\'s revolt in Tripolitania', '富勒富勒·伊本·哈兹伦于的黎波里塔尼亚起事', 'evt.revolt', 1001, 1001, [(KHZ, 'party', ST_), (FAT, 'affected', '')],
   'Fulful ibn Sa\'id ibn Khazrun of the Maghrawa broke Tripolitania away from the Zirid viceroy Badis.', '马格拉瓦部之富勒富勒·伊本·赛义德·伊本·哈兹伦使的黎波里塔尼亚脱离齐里总督巴迪斯。', SRCH, sp=CI, ep=CI)
ev('Death of al-Muntasir ibn Khazrun', '蒙塔西尔·伊本·哈兹伦之死', 'evt.assassination', 1076, 1076, [(KHZ, 'affected', EN_), (HAM, 'party', '')],
   'After his expedition against the Hammadids, al-Muntasir was killed at Waghlana on the orders of the Hammadid governor of Biskra.', '西征哈马德王朝之后，蒙塔西尔于瓦格拉纳奉哈马德之比斯克拉总督之命被杀。', SRCH, certainty=DI, sp=CI, ep=CI)
ev('Almohad conquest of Ifriqiya', '穆瓦希德征服伊夫里基亚', 'evt.invasion', 1159, 1160, [(ALH, 'party', ''), (KHU, 'affected', EN_), (RAN, 'affected', EN_), (JAM, 'affected', EN_), (SIC, 'affected', '')],
   'Abd al-Mu\'min took Tunis, Gafsa and Gabès (1159) and Mahdia from the Normans (January 1160), uniting the Maghreb.', '阿卜杜勒-穆敏取突尼斯、加夫萨与加贝斯（1159年），并自诺曼人手中取马赫迪耶（1160年1月），统一马格里布。', SRCH, certainty=C)

# ------------------------------------------------------------------ 8. records (exclusions.csv)
X_NEW = []
def X(**kw):
    X_NEW.append(d.add_exclusion(region_id='reg.north_africa', start_precision=CI, end_precision=CI, **kw))
X(name_en='Zirid viceroyalty of Ifriqiya for the Fatimids (972–1048)', name_zh='齐里家族为法蒂玛统治伊夫里基亚之总督时期（972—1048年）', start=972, end=1048, outcome='i1',
  related_polity_id=ZIR, source=SRCZ,
  reason_en='Tested (S290 D1 a): Buluggin ibn Ziri was invested viceroy by al-Mu\'izz (972) and his heirs were confirmed from Cairo; they made their own '
  'wars in the Maghreb but kept the Fatimid khutba and coinage until the break of 1048. Kept as part of the Fatimid realm under S35 D1 (a polity '
  'starts at independence); the case, with the Kalbids of Sicily (P02135, a polity from 948) and the Aghlabids, joins the Stage 3 close item on '
  'hereditary governors (S196 D1)',
  reason_zh='检验（S290 D1 a）：布鲁金·伊本·齐里受穆伊兹封为总督（972年），其继承人由开罗确认；家族于马格里布自主征战，然至1048年决裂前保留法蒂玛之呼图白与钱币。'
  '依S35 D1（政权始于独立）视为法蒂玛疆域之一部；本案与西西里之卡勒卜家族（P02135，948年起为政权）及阿格拉布王朝一并列入第三阶段收尾之世袭总督事项（S196 D1）')
X(name_en='Later Khazrunid Tripoli (c. 1076–1146)', name_zh='后期哈兹伦家族之的黎波里（约1076—1146年）', start=1076, end=1146, outcome='i4', related_polity_id=KHZ, source=SRCH,
  reason_en='Tested (S290 D5 a): after al-Muntasir\'s death no ruler of the house is named for about 67 years, until Muhammad ibn Khazrun held Tripoli '
  'against Roger II (1143) and was expelled by the townspeople (1146); "little is known" of these years. A record broken for over 25 years fails I4 '
  '(the S227 reading); P02243 ends c. 1076',
  reason_zh='检验（S290 D5 a）：蒙塔西尔死后约67年无本家族统治者之名，至穆罕默德·伊本·哈兹伦于1143年抵御罗杰二世、1146年为市民所逐；此期间“所知甚少”。记载中断逾25年者不符'
  'I4（S227读法）；P02243止于约1076年')
X(name_en='Lordships of Sfax (the Barghawati lords, c. 1057–1100) and of the Banu Walmiya at Gabès (1062–1095)', name_zh='斯法克斯领地（巴尔加瓦提家族，约1057—1100年）与加贝斯之瓦尔米亚家族（1062—1095年）',
  start=1057, end=1100, outcome='defer', related_polity_id=ZIR, source=SRCZ,
  reason_en='Tested (S284 C046): the Zirid governor Mansur al-Barghawati made Sfax independent and his cousin Hammu ibn Malil held it for about forty years '
  '(besieging Mahdia in 1063) until Tamim took it (1099/1100); at Gabès the governor al-Mu\'izz ibn Muhammad ibn Walmiya declared independence under '
  'Hilalian protection (1062) and his house held it to 1095. Both would pass I1–I3 on these facts, but neither has an article or a dated ruler list '
  '(only passages in "Zirid dynasty" and "Banu Jami\'"): deferred to the Stage 3 close for a dated list (Idris, La Berbérie orientale)',
  reason_zh='检验（S284 C046）：齐里总督曼苏尔·巴尔加瓦提使斯法克斯自立，其堂弟哈穆·伊本·马利勒据之约四十年（1063年围马赫迪耶），至塔米姆取之（1099/1100年）；'
  '加贝斯总督穆伊兹·伊本·穆罕默德·伊本·瓦尔米亚在希拉勒部庇护下自立（1062年），其家族据之至1095年。据此二者或可通过I1—I3，然皆无条目亦无纪年统治者列表'
  '（仅见于“齐里王朝”与“贾米家族”条目之段落）：暂缓至第三阶段收尾时觅有纪年之列表（伊德里斯《齐里时代之东柏柏尔地区》）')
X(name_en='Rebel sultans of Damascus and Aleppo (1260–1261, 1279–1280, 1407)', name_zh='大马士革与阿勒颇之叛乱苏丹（1260—1261、1279—1280、1407年）', start=1260, end=1407, outcome='i3',
  related_polity_id=MAM, source=SRCM,
  reason_en='Tested (S290): Sanjar al-Halabi (1260–1261) and Sunqur al-Ashqar (1279–1280) proclaimed themselves sultan at Damascus and Jakam at Aleppo '
  '(1407), each within months of a campaign from Cairo that ended it; Bosworth lists them as rebels. No government holding territory for about a year '
  'outside the sultanate\'s own wars: i3',
  reason_zh='检验（S290）：桑贾尔·哈拉比（1260—1261年）与松古尔·阿什卡尔（1279—1280年）于大马士革、贾卡姆于阿勒颇（1407年）自称苏丹，皆于开罗出兵数月内覆灭；博斯沃思列为叛者。'
  '无在苏丹国内战之外据地约一年之政府：i3')
X(name_en='Ali al-Tawil\'s restoration at Gafsa (1168)', name_zh='阿里·塔维勒于加夫萨之复辟（1168年）', start=1168, end=1168, outcome='i3', related_polity_id=RAN, source=SRCH,
  reason_en='Tested (S290 D3 a): the people of Gafsa killed the Almohad governor and called in Ali ibn al-Aziz ibn al-Mu\'tazz, a tailor at Béjaïa; Abu '
  'Zakariya besieged and took the town within the year (1168; another account dates the fall to 1181). A rising held for months: i3; P02241 ends in 1159',
  reason_zh='检验（S290 D3 a）：加夫萨民众杀穆瓦希德总督，迎居贝贾亚之裁缝阿里·伊本·阿齐兹·伊本·穆阿台兹；阿布·扎卡里亚当年围而取之（1168年；另说陷于1181年）。'
  '仅据数月之起事：i3；P02241止于1159年')

# ------------------------------------------------------------------ 9. relations; administrations (W10)
d.delete_relation(TUL, IKH, 'succeeded_by', '', reason='S290: thirty years of direct Abbasid rule (905–935) separate the two houses; the interval is an administration (A, W10)', source=SRCT)
for f_, t_, typ, s_, e_, cert, nen, nzh in [
        (TUL, ABB, 'vassal_of', 868, 905, C, 'The caliph\'s name in the khutba and on the coins; the tribute of 892/893 (I1: nominal suzerainty)', '呼图白与钱币用哈里发之名；892/893年之贡赋（I1：名义宗主权）'),
        (TUL, ABB, 'merged_into', 905, '', C, 'Muhammad ibn Sulayman restored direct Abbasid rule', '穆罕默德·伊本·苏莱曼恢复阿拔斯直接统治'),
        (IKH, ABB, 'vassal_of', 935, 945, C, 'Al-Ikhshid a faithful vassal of the caliphs (Bosworth); nominal suzerainty (I1)', '伊赫什德为哈里发之忠实藩属（博斯沃思）；名义宗主权（I1）'),
        (IKH, FAT, 'merged_into', 969, '', C, 'Jawhar conquered Egypt for al-Mu\'izz', '焦海尔为穆伊兹征服埃及'),
        (FAT, AYY, 'succeeded_by', 1171, '', C, 'Saladin ended the caliphate and ruled Egypt as sultan', '萨拉丁终结哈里发国，以苏丹身份统治埃及'),
        (MAM, OTT, 'merged_into', 1517, '', C, 'Selim I conquered Egypt and Syria', '塞利姆一世征服埃及与叙利亚'),
        (ZIR, FAT, 'split_from', 1048, '', PR, 'Al-Mu\'izz ibn Badis broke with the Fatimids', '穆伊兹·伊本·巴迪斯与法蒂玛决裂'),
        (ZIR, SIC, 'merged_into', 1148, '', C, 'George of Antioch took Mahdia for Roger II', '安条克的乔治为罗杰二世攻取马赫迪耶'),
        (HAM, FAT, 'split_from', 1015, '', PR, 'Hammad rebelled against the Zirid viceroy and recognised the Abbasids', '哈马德背叛齐里总督并承认阿拔斯'),
        (HAM, ALH, 'merged_into', 1152, '', C, 'Abd al-Mu\'min took Béjaïa', '阿卜杜勒-穆敏取贝贾亚'),
        (KHU, HAM, 'merged_into', 1128, '', PR, 'The Hammadids deposed Ahmad and annexed Tunis', '哈马德王朝废艾哈迈德并吞并突尼斯'),
        (KHU, HAM, 'split_from', 1148, '', PR, 'The house of Khurasan restored after the Hammadid governors left', '哈马德总督离去后呼罗珊家族复国'),
        (KHU, ALH, 'merged_into', 1159, '', C, 'The Almohads took Tunis', '穆瓦希德取突尼斯'),
        (RAN, ZIR, 'split_from', 1053, '', PR, 'The Zirid governor of Gafsa made himself independent', '齐里之加夫萨总督自立'),
        (RAN, ALH, 'merged_into', 1159, '', C, 'Gafsa surrendered to Abd al-Mu\'min', '加夫萨降于阿卜杜勒-穆敏'),
        (JAM, SIC, 'vassal_of', 1148, 1158, PR, 'Mudafi\' acknowledged Roger II and paid tribute', '穆达菲承认罗杰二世并纳贡'),
        (JAM, ALH, 'merged_into', 1159, '', C, 'Abd al-Mu\'min\'s son took Gabès', '阿卜杜勒-穆敏之子取加贝斯'),
        (KHZ, FAT, 'split_from', 1001, '', PR, 'Fulful broke Tripolitania away from the Zirid viceroyalty of the Fatimid realm', '富勒富勒使的黎波里塔尼亚脱离法蒂玛疆域之齐里总督辖区')]:
    d.add_relation(f_, t_, typ, start=s_, end=e_, certainty=cert, source=SRC[f_], note_en=nen, note_zh=nzh)
ADM = []
for nm, nz, typ, s_, e_, ids, nat, cc, cert, nen, nzh, src in [
        ('Caliphal Egypt under appointed governors (641–868)', '哈里发委任总督治下之埃及（641—868年）', 'colony', 641, 868, ';'.join((RAS, UMA, ABB)), TUL, 'EGY', C,
         'Egypt from the Arab conquest (Alexandria 641) under governors appointed and recalled by the Rashidun, Umayyad and Abbasid caliphs, with Fustat as the seat, until Ahmad ibn Tulun\'s arrival (868).',
         '自阿拉伯征服（641年取亚历山大）起由正统、倭马亚与阿拔斯哈里发任免之总督治理之埃及，以福斯塔特为驻地，至艾哈迈德·伊本·图伦到来（868年）。', SRCT),
        ('Abbasid Egypt under appointed governors (905–935)', '阿拔斯委任总督治下之埃及（905—935年）', 'colony', 905, 935, ABB, TUL, 'EGY;SYR;ISR;PSE', C,
         'Egypt and southern Syria under governors sent from Baghdad after the Tulunids, against the Fatimid invasions of 914–915 and 919–921, until Muhammad ibn Tughj (935).',
         '图伦之后由巴格达所派总督治理之埃及与南叙利亚，抵御914—915年与919—921年之法蒂玛入侵，至穆罕默德·伊本·突格吉（935年）。', SRCT),
        ('Fatimid Ifriqiya under the Zirid viceroys (972–1048)', '齐里总督治下之法蒂玛伊夫里基亚（972—1048年）', 'colony', 972, 1048, FAT, ZIR, 'TUN;DZA;LBY', PR,
         'Ifriqiya and the central Maghreb governed for the Fatimid caliphs by the hereditary Zirid viceroys (X record, S290 D1 a), the Hammadid west from 1015, until al-Mu\'izz ibn Badis\'s break (1048).',
         '由世袭之齐里总督为法蒂玛哈里发治理之伊夫里基亚与中马格里布（X记录，S290 D1 a），1015年起西部归哈马德，至穆伊兹·伊本·巴迪斯决裂（1048年）。', SRCZ),
        ('Norman Africa: the Ifriqiyan coast under the Kingdom of Sicily (1146–1160)', '诺曼之阿非利加：西西里王国治下之伊夫里基亚沿海（1146—1160年）', 'colony', 1146, 1160, SIC, ZIR, 'TUN;LBY', C,
         'Tripoli (1146), Mahdia, Sousse and Sfax (1148) under Norman governors and local qadis (the "Kingdom of Africa", X1172), until the Almohads took Mahdia (January 1160).',
         '的黎波里（1146年）、马赫迪耶、苏塞与斯法克斯（1148年）由诺曼总督与当地法官治理（“阿非利加王国”，X1172），至穆瓦希德取马赫迪耶（1160年1月）。', SRCZ)]:
    kw = dict(name_zh=nz, end=e_, start_precision='', certainty=cert, present_day_codes=cc, note_en=nen, note_zh=nzh)
    if nat:
        kw['native_polity_id'] = nat
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=src, **kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24); flags (§7c): none attested
for pid_, name, rel_, q, nen, nzh in [
        (TUL, 'Tulunids', 'same', 'Q726798', 'Snapshots 875 to 910 (703.6 and 972.6 thousand km²); the data has 868–905 (date_check)', '快照875—910年（70.36万与97.26万平方公里）；本数据为868—905年（date_check）'),
        (FAT, 'Fatimid Caliphate', 'same', 'Q160307', 'Snapshots 911 to 1176 (389.0 to 1,946.6 thousand km²; 64.6 for 1169–1176); the data has 909–1171 (date_check)', '快照911—1176年（38.90万至194.66万平方公里；1169—1176年作6.46万）；本数据为909—1171年（date_check）'),
        (MAM, 'Mamluk Sultanate', 'same', 'Q282428', 'Snapshots 1241 to 1518 (287.5 to 1,854.5 thousand km²; the 1241–1249 snapshot is Ayyubid Egypt); the data has 1250–1517 (date_check). Not the Delhi Mamluks (P00562), a wrong match in the A7 sheet', '快照1241—1518年（28.75万至185.45万平方公里；1241—1249年之快照为阿尤布之埃及）；本数据为1250—1517年（date_check）。非德里之马穆鲁克（P00562），A7表误配'),
        (ZIR, 'Zirid dynasty', 'same', 'Q205718', 'Snapshots 1056 to 1151 (113.6 and 29.7 thousand km²); the data has c. 1048–1148 (date_check)', '快照1056—1151年（11.36万与2.97万平方公里）；本数据为约1048—1148年（date_check）'),
        (HAM, 'Hammadid Dynasty', 'same', 'Q588672', 'Snapshots 1018 to 1151 (165.0, then 32.7 thousand km² from 1066); the data has 1015–1152 (date_check)', '快照1018—1151年（16.50万，1066年起3.27万平方公里）；本数据为1015—1152年（date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with the Aghlabid and Idrisid phases graded in S289 and the Ayyubid phases graded in G06.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
IT = g('C', 'Medieval Islamic farming, irrigation and building of the period.', '当时中世纪伊斯兰之农耕、灌溉与营建。')
ET = g('B', 'Nilometer-based irrigation, glass, textiles and paper of medieval Egypt.', '中世纪埃及之尼罗尺灌溉、玻璃、纺织与造纸。')
RT = {
  TUL: [CC(g('B', 'Revenue reform and a full treasury.', '财政改革，府库充盈。'), g('B', 'A slave army and a fleet.', '奴隶军与舰队。'), g('A', 'The Mosque of Ibn Tulun.', '伊本·图伦清真寺。'), ET,
           g('B', 'Fiscal control taken from the caliph\'s agent.', '自哈里发代理人手中夺取财政。'), g('B', 'Fewer exactions on the peasants (Bosworth).', '对农民之勒索减少（博斯沃思）。')),
        CC(g('C', 'Khumarawayh\'s extravagance emptied the treasury.', '胡马拉韦之奢靡耗尽府库。'), g('A', 'Took Syria; won at al-Tawahin.', '取叙利亚；胜于塔瓦欣。'), g('B', 'Court patronage at al-Qata\'i.', '卡塔伊之宫廷赞助。'), ET,
           g('C', 'Insubordination after Khumarawayh.', '胡马拉韦之后之抗命。'), g('C', 'Qarmatian raids in Syria.', '叙利亚遭卡尔马特人袭扰。'))],
  IKH: [CC(g('B', 'Egyptian revenue and the Syrian trade.', '埃及之财赋与叙利亚之贸易。'), g('B', 'Held Damascus against Ibn Ra\'iq and the Hamdanids.', '据大马士革抵御伊本·拉伊格与哈姆丹家族。'), g('C', 'A provincial court.', '地方宫廷。'), ET,
           g('B', 'A governorship made hereditary.', '总督之职世袭化。'), OR),
        CC(g('C', 'Low Niles and famine in the 960s.', '960年代尼罗河低水与饥荒。'), g('B', 'Held off Fatimids, Nubians and Hamdanids.', '抵御法蒂玛、努比亚人与哈姆丹家族。'), g('B', 'Al-Mutanabbi at Kafur\'s court.', '穆台奈比至卡夫尔宫廷。'), ET,
           g('B', 'Kafur\'s stable regency.', '卡夫尔之稳定摄政。'), g('C', 'Famine years.', '饥荒之年。')),
        CC(g('C', 'Famine continued.', '饥荒延续。'), g('C', 'Defensive only.', '仅能守御。'), g('B', 'Al-Mutanabbi\'s poems on Kafur.', '穆台奈比咏卡夫尔之诗。'), ET, g('C', 'A freedman ruling alone.', '释奴独治。'), g('C', 'Hardship.', '困苦。')),
        CC(g('D', 'Famine and plague.', '饥荒与瘟疫。'), g('D', 'Fell to Jawhar without a battle for Fustat.', '福斯塔特未战而降于焦海尔。'), L('a brief reign.', '短暂之统治。'), ET, g('D', 'A child ruler and rival factions.', '幼主与派系之争。'), g('D', 'Famine and disorder.', '饥荒与失序。'))],
  FAT: [CC(g('B', 'Ifriqiya\'s agriculture and Saharan gold.', '伊夫里基亚之农业与撒哈拉黄金。'), g('B', 'Took Ifriqiya and Sicily; Egyptian campaigns failed.', '取伊夫里基亚与西西里；征埃及未果。'), g('B', 'Isma\'ili doctrine and Mahdia.', '伊斯玛仪派教义与马赫迪耶。'), IT,
           g('B', 'An imam-caliph with the dawa.', '有宣教组织之伊玛目哈里发。'), g('C', 'Abu Yazid\'s devastating rising.', '阿布·叶齐德之破坏性起事。')),
        CC(g('B', 'Mediterranean trade from Mahdia.', '马赫迪耶之地中海贸易。'), g('A', 'Crushed Abu Yazid; Jawhar reached the Atlantic.', '平定阿布·叶齐德；焦海尔西抵大西洋。'), g('B', 'Al-Qadi al-Nu\'man\'s legal works.', '努曼法官之法学著作。'), IT,
           g('B', 'Centralised under al-Mu\'izz.', '穆伊兹时之集权。'), OR),
        CC(g('A', 'Egyptian grain and the Red Sea and Mediterranean trade.', '埃及之谷物与红海及地中海贸易。'), g('A', 'Conquered Egypt, Palestine and southern Syria.', '征服埃及、巴勒斯坦与南叙利亚。'),
           g('A', 'Cairo, al-Azhar and the House of Knowledge.', '开罗、爱资哈尔与智慧宫。'), g('B', 'Glass, rock crystal and lustreware.', '玻璃、水晶与虹彩陶。'), g('A', 'The diwans and an imperial dawa.', '诸迪万与帝国宣教组织。'),
           g('C', 'Al-Hakim\'s persecutions.', '哈基姆之迫害。')),
        CC(g('B', 'Trade until the great famine.', '大饥荒前之贸易。'), g('C', 'Lost Ifriqiya; Syria contested.', '失伊夫里基亚；叙利亚争夺不定。'), g('A', 'Nasir-i Khusraw\'s Cairo; the Geniza merchants.', '纳赛尔·霍斯陆笔下之开罗；格尼扎商人。'), ET,
           g('D', 'Civil war between the regiments.', '军团之间之内战。'), g('D', 'The famine of 1065–1072.', '1065—1072年之饥荒。')),
        CC(g('B', 'Recovery under Badr al-Jamali.', '巴德尔·贾马利时之复苏。'), g('C', 'Lost Jerusalem and the coast to the Crusaders.', '失耶路撒冷与沿海于十字军。'), g('B', 'The gates of Cairo and Fatimid art.', '开罗城门与法蒂玛艺术。'), ET,
           g('B', 'The military vizierate restored order.', '军人维齐尔恢复秩序。'), g('C', 'Order after the famine; the Nizari schism.', '饥荒后之秩序；尼查尔派分裂。')),
        CC(g('C', 'Trade continued amid strife.', '纷争中贸易延续。'), g('D', 'Lost Ascalon; invaded by Crusaders and Zengids.', '失阿斯卡隆；遭十字军与赞吉入侵。'), g('B', 'Late Fatimid architecture.', '后期法蒂玛建筑。'), ET,
           g('D', 'Vizier wars and murdered caliphs.', '维齐尔之争与哈里发遇害。'), g('C', 'Factional violence in Cairo.', '开罗之派系暴力。'))],
  MAM: [CC(g('B', 'The Ayyubid economy inherited.', '承袭阿尤布之经济。'), g('S', 'Defeated the Mongols at Ain Jalut.', '于阿因札鲁特击败蒙古人。'), g('B', 'Ayyubid learning continued.', '阿尤布学术延续。'), ET,
           g('D', 'Five rulers in ten years.', '十年五主。'), OR),
        CC(g('A', 'The Karimi spice trade.', '卡里米香料贸易。'), g('A', 'Baybars\' wars against Mongols and Crusaders.', '拜伯尔斯对蒙古与十字军之战。'), g('B', 'Madrasas and the Abbasid caliphate in Cairo.', '经学院与开罗之阿拔斯哈里发。'),
           g('B', 'The barid with pigeon post.', '附信鸽之驿传。'), g('A', 'Baybars\' administration and postal system.', '拜伯尔斯之行政与驿传。'), OR),
        CC(g('A', 'The rawk surveys and Cairo\'s prosperity.', '土地清丈与开罗之繁荣。'), g('A', 'Took Acre; held off the Ilkhanids.', '取阿卡；抵御伊儿汗国。'), g('A', 'Qalawun\'s complex and Ibn Taymiyya.', '嘉拉温建筑群与伊本·泰米叶。'),
           g('B', 'The Qalawun hospital and canal works.', '嘉拉温医院与运河工程。'), g('A', 'Centralised under al-Nasir Muhammad.', '纳西尔·穆罕默德时之集权。'), g('B', 'Stability and public works.', '安定与公共工程。')),
        CC(g('C', 'Plague losses to land and labour.', '瘟疫致田地与劳力受损。'), g('B', 'Took Sis; repelled the Alexandrian Crusade.', '取西斯；击退亚历山大十字军。'), g('A', 'The Mosque-Madrasa of Sultan Hasan.', '苏丹哈桑清真寺与经学院。'), ET,
           g('C', 'Child sultans under the emirs.', '受制于大埃米尔之幼主。'), g('D', 'The Black Death.', '黑死病。')),
        CC(g('C', 'Debased coinage and shrinking revenue.', '钱币贬值，财赋缩减。'), g('D', 'Syria sacked by Timur.', '叙利亚为帖木儿所洗劫。'), g('A', 'Ibn Khaldun and al-Maqrizi in Cairo.', '伊本·赫勒敦与马克里齐在开罗。'), ET,
           g('C', 'Revolts and Faraj\'s civil wars.', '叛乱与法拉吉之内战。'), g('D', 'Famine and plague of 1403–1404.', '1403—1404年之饥荒与瘟疫。')),
        CC(g('B', 'Barsbay\'s spice monopoly.', '巴尔斯拜之香料专营。'), g('A', 'Made Cyprus tributary.', '使塞浦路斯纳贡。'), g('B', 'Ibn Hajar and al-Maqrizi.', '伊本·哈杰尔与马克里齐。'), ET,
           g('C', 'Usurpations at each succession.', '每逢继位即有篡夺。'), g('C', 'Recurrent plague.', '瘟疫反复。')),
        CC(g('B', 'Trade revenue amid fiscal strain.', '财政紧张中之贸易收入。'), g('B', 'Held the Ottomans in 1485–1491.', '1485—1491年抵御奥斯曼。'), g('A', 'Qaitbay\'s buildings; al-Suyuti.', '盖特拜之建筑；苏尤提。'), ET,
           g('B', 'A long, stable reign.', '长期稳定之统治。'), OR),
        CC(g('C', 'The Portuguese cut the spice trade.', '葡萄牙人截断香料贸易。'), g('D', 'Defeated at Diu, Marj Dabiq and Ridaniya.', '败于第乌、达比克草原与拉伊达尼亚。'), g('B', 'Al-Ghawri\'s complex.', '古里建筑群。'),
           g('C', 'Slow to adopt firearms.', '火器之采用迟缓。'), g('D', 'Short reigns and mamluk revolts.', '短命之君与马穆鲁克之叛。'), g('C', 'Heavy taxes.', '重税。'))],
  ZIR: [CC(g('B', 'Kairouan\'s wealth until the Hilalian invasion.', '希拉勒入侵前凯鲁万之富庶。'), g('D', 'Routed at Haydaran.', '于海达兰溃败。'), g('B', 'Kairouan\'s Maliki scholars.', '凯鲁万之马利基学者。'), IT,
           g('C', 'Lost the interior to the Arabs and local houses.', '内陆失于阿拉伯人与地方家族。'), g('D', 'Kairouan sacked; flight to the coast.', '凯鲁万被劫；逃往沿海。')),
        CC(g('C', 'A coastal economy of trade and corsairing.', '贸易与劫掠之沿海经济。'), g('C', 'Won at Sabiba; Mahdia sacked by the Pisans.', '胜于萨比巴；马赫迪耶为比萨人所劫。'), g('B', 'Poets at Tamim\'s court.', '塔米姆宫廷之诗人。'), IT,
           g('C', 'Partial recovery of the coast.', '部分收复沿海。'), g('C', 'Hilalian disorder inland.', '内陆之希拉勒骚乱。')),
        CC(g('C', 'Famine in the 1140s.', '1140年代之饥荒。'), g('D', 'Lost Jerba, Tripoli and Mahdia to the Normans.', '杰尔巴、的黎波里与马赫迪耶失于诺曼人。'), g('C', 'Ordinary court culture.', '一般之宫廷文化。'), IT,
           g('C', 'A shrinking emirate.', '日蹙之埃米尔国。'), g('D', 'Famine and conquest.', '饥荒与征服。'))],
  HAM: [CC(g('B', 'The Qal\'a on the caravan routes.', '位于商路之哈马德堡。'), g('B', 'Held the west against the Zirids.', '据西部抵御齐里。'), g('A', 'The Qal\'a of the Banu Hammad (World Heritage).', '哈马德堡（世界遗产）。'), IT,
           g('C', 'An emirate split from its parent.', '自母国分出之埃米尔国。'), OR),
        CC(g('A', 'Béjaïa\'s Mediterranean trade.', '贝贾亚之地中海贸易。'), g('C', 'Defeated at Sabiba; Ifriqiyan towns recognised al-Nasir.', '败于萨比巴；伊夫里基亚诸城奉纳西尔。'), g('B', 'Béjaïa founded; palaces of the Qal\'a.', '营建贝贾亚；哈马德堡之宫殿。'), IT,
           g('B', 'A strong emir in al-Nasir.', '纳西尔为强势之主。'), OR),
        CC(g('B', 'Béjaïa a major port.', '贝贾亚为大港。'), g('C', 'Annexed Tunis; fell to the Almohads.', '吞并突尼斯；亡于穆瓦希德。'), g('B', 'Béjaïa\'s scholars.', '贝贾亚之学者。'), IT, g('C', 'Ordinary rule.', '一般之统治。'), OR)],
  KHU: [CC(g('C', 'Trade of a small port.', '小港之贸易。'), g('C', 'Endured the Zirid siege of 1066–1067.', '经受1066—1067年齐里之围。'), g('B', 'The Ksar Mosque and the dynastic mausoleum.', '卡斯尔清真寺与王朝陵墓。'), IT,
           g('B', 'A shaykh with a council of notables.', '与显贵议事会共治之谢赫。'), g('B', 'Security and safe passage (Ibn Khaldun).', '安定与通行无阻（伊本·赫勒敦）。')),
        CC(L('a small port.', '一小港。'), L('no recorded wars.', '无战事记载。'), L('few records.', '记载甚少。'), IT, g('C', 'A restored house with a murder.', '复国之家族与谋杀。'), OR)],
  RAN: [CC(g('C', 'Oasis farming and the Djerid route.', '绿洲农耕与杰里德商路。'), L('local wars.', '地方战事。'), g('C', 'Poets and scholars at Gafsa.', '加夫萨之诗人与学者。'), IT, L('hereditary emirs.', '世袭埃米尔。'), OR)],
  JAM: [CC(g('C', 'A port and oasis.', '港口与绿洲。'), g('C', 'Wars with the Zirids.', '与齐里之战。'), g('B', 'Ibn Hamdis at Rushaid\'s court.', '伊本·哈姆迪斯在鲁沙伊德宫廷。'), IT, g('C', 'Hereditary emirs with own coinage.', '自铸钱币之世袭埃米尔。'), OR),
        CC(L('a tributary port.', '纳贡之港。'), L('no recorded wars.', '无战事记载。'), g('C', 'Poets at Mudafi\'s court.', '穆达菲宫廷之诗人。'), IT, g('C', 'A Norman tributary.', '诺曼之纳贡者。'), OR),
        CC(L('a port.', '一港。'), g('D', 'Abandoned Gabès to the Almohads.', '弃加贝斯于穆瓦希德。'), L('few records.', '记载甚少。'), IT, L('a brief independence.', '短暂之独立。'), OR)],
  KHZ: [CC(g('C', 'Tripoli\'s port and trade.', '的黎波里之港口与贸易。'), g('B', 'Defeated two Zirid expeditions.', '击退齐里两次出征。'), L('few records.', '记载甚少。'), IT, L('a tribal house with succession disputes.', '有继承之争之部落家族。'), OR)]}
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
