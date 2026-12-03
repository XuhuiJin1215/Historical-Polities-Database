"""S289 — S3-G12-B5: the Maghreb 409–1050 — the Vandal Kingdom (P00210), the Mauro-Roman Kingdom (P00222), the Kingdom of the Aurès
(P00226), the Kingdom of Altava (P00261), the Emirate of Nekor (P00302), the Barghawata (P00309), the Emirate of Tlemcen (P00318), the
Rustamids (P00320), the Idrisids (P00324) and the Aghlabids (P00325); the Midrarid emirate of Sijilmasa added (S284 C040); the Hasding
Vandals in Hispania, the other Romano-Berber kingdoms, the Laguatan, Kusaila and the Kahina, Maysara, the Fihrids, the Warfajuma, the
Ibadi imamate of Abu al-Khattab, the Sulaymanids and Abu Yazid tested (S284 C033, C035, C038, C039, C041, C044). Standards v1.59.
Every ruler row checked against English Wikipedia (the dynasty and kingdom articles and their lists, read in the built-in browser
through the API, 2026-11-24; the Nekor list of revision 1106404947) and an independent list where one exists: Bosworth, *The New Islamic
Dynasties* (Idrisids, Rustamids, Midrarids, Aghlabids), the History Files ("Vandals"), Britannica (the Barghawata, the Kahina). The
Romano-Berber kings and the emirs of Nekor have no independent list: their rows are probable at most (standards §10).
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, six added polities (the Midrarids from the screening;
D2 a the kingdom of the Kahina; D4 a the Kingdom of the Dorsale and the Kingdom of Hodna; D5 a the Fihrid emirate; D6 a the Ibadi
imamate of Tripolitania), relations, administrations (W10: Vandal Sardinia and the islands; Byzantine Africa; Umayyad and Abbasid
Ifriqiya), crosswalk (Cliopatria v0.21, cloned 2026-11-24) and ratings (rubric v2.1). No flag is attested (§7c strict).
PROPOSED 2026-11-24 (S289). Report notes/sessions/2026-11-24-S289-G12-B5.md. Template: changes/S288_G12_B4.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Hasding Vandals in Hispania, 409–429 (S284 C033): 'a' the Vandal Kingdom starts in 409, one span (the Suebi precedent, P00204
     from 409; the foedus of 411 and the treaty of 435 read as nominal suzerainty, I1) | 'b' kept from 435, the Iberian years recorded i1.
  D2 The Kahina (Dihya), c. 690–703: 'a' a kingdom of her own (the record of the Aurès breaks for 150 years after Iaudas, S227 reading);
     the Aurès ends with Solomon's conquest (539) | 'b' the Aurès ends in 539 and the Kahina is recorded i3.
  D3 The Kingdom of Altava after Garmul: 'a' P00261 re-spanned to Kusaila's kingdom, c. 683–688 (no king is recorded for about a century
     after 578; recorded i4) | 'b' P00261 retired and Kusaila recorded i3.
  D4 The Romano-Berber kingdoms not in the data (S284 C035): 'a' the Kingdom of the Dorsale (c. 510–548) and the Kingdom of Hodna
     (c. 535–539) added (rulers named in Procopius and Corippus in several dated years, the v1.42 note) | 'b' both recorded i4.
  D5 The Fihrids of Ifriqiya, 745–757 (S284 C039): 'a' added (refused the Abbasids' summons and declared independence, with three emirs
     of the house) | 'b' recorded i1 with the hereditary-governor cases for the Stage 3 close.
  D6 Abu al-Khattab's Ibadi imamate, 757–761 (S284 C038): 'a' added (an elected imam who governed Tripolitania and Kairouan with his own
     governors and army; Cliopatria "Kharijites") | 'b' recorded i3.
  D7 The start of the Midrarid emirate of Sijilmasa (S284 C040): 'a' c. 757, the town's foundation under its elected Sufri leader, with
     Samgu's house from 772 | 'b' 823, the accession of Midrar (Bosworth's "convenient date").
Run from the repo root:  python changes/S289_G12_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S289')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
VAN, MRK, AUR, ALT, NEK, BAR, TLE, RUS, IDR, AGH = 'P00210', 'P00222', 'P00226', 'P00261', 'P00302', 'P00309', 'P00318', 'P00320', 'P00324', 'P00325'
WRE, ROM, BYZ, UMA, ABB, COR, FAT, SUE, VIS = 'P00191', 'P00142', 'P00176', 'P00286', 'P00313', 'P00316', 'P00385', 'P00204', 'P00207'
TAG = ('S3-G12-B5 (S289): ', 'S3-G12-B5（S289）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI = 'circa'
KG, QU, EM, IM, RG = 'title.king', 'title.queen', 'title.emir', 'title.imam', 'title.regent'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    VA=('enwiki_vandals_g12b5', 'English Wikipedia, "Vandal Kingdom" (history and kings), "Gunderic", "Hasdingi" (read through the API in the '
        'built-in browser, S289)', 'https://en.wikipedia.org/wiki/Vandal_Kingdom',
        'Gunderic king of the Hasding Vandals 407–418, of the Vandals and Alans 418–428; crossed the Pyrenees in October 409 and settled in '
        'Gallaecia; driven to Baetica by the Suebi and the Romans (420–421); defeated Castinus (422); sacked Cartagena and Seville (425); '
        'Gaiseric king from 428; crossed to Africa (429); siege of Hippo (430–431); treaty of 435 (coastal Numidia and Mauretania); Carthage '
        'taken 19 October 439; treaty of 442; sack of Rome (455); Cape Bon (468); perpetual peace with Constantinople (474/476); Gaiseric died '
        '25 January 477; Huneric 477–484, Gunthamund 484–496, Thrasamund 496–523, Hilderic 523–530, Gelimer 530–534; the Aurès lost by 484; '
        'Cabaon\'s victory near Tripolis (523); the Frexes under Guenfan and Antalas defeated Hilderic\'s army (530); conquered by Belisarius (534).'),
    HV=('historyfiles_vandals', 'The History Files, "Vandals" (KingListsEurope/BarbarianVandals.htm; web fetch, S289)',
        'https://www.historyfiles.co.uk/KingListsEurope/BarbarianVandals.htm',
        'Independent (secondary) list: Godigisel c. 380–406; Gunderic 406–409 (Asding king), 409–428 (supreme Vandal king in Iberia); Genseric '
        '428–439 (king of the Vandali and Alani), 439–477; Huneric 477–484; Gunthamund 484–496; Thrasamund 496–523; Hilderic 523–530; Gelimer '
        '530–534; the Vandals in Iberia by 409, the Silings under Asding control 416–418, North Africa 429, a federate kingdom 435, Carthage 439.'),
    RB=('enwiki_romano_berber_g12b5', 'English Wikipedia, "Romano-Berber kingdoms", "Mauro-Roman Kingdom", "Kingdom of the Aurès", "Kingdom of '
        'Altava", "Kingdom of Hodna", "Kingdom of Ouarsenis", "Kingdom of Capsus", "Kingdom of the Dorsale", "Laguatan", "Masuna", "Mastigas", '
        '"Garmul", "Masties", "Iaudas", "Antalas", "Kusaila", "Kahina" (read through the API in the built-in browser, S289)',
        'https://en.wikipedia.org/wiki/Romano-Berber_kingdoms',
        'Masuna rex gentium Maurorum et Romanorum in the Altava inscription of 508 (provincial year 469), with prefects at Safar, Castra Severiana '
        'and Altava; Mastigas (Mastinas) fl. 535–541, ruling almost all Mauretania Caesariensis except Caesarea, coins with his monogram; Garmul '
        'c. 570–578, killed by Gennadius (577–578); Masties dux 67 years and imperator 10 years (Arris epitaph), the Aurès lost to the Vandals by '
        '484, Masties c. 484–c. 516; Iaudas c. 516–539, defeated by Solomon (539), back with the rebels 545–548; Ortaias in Mauretania Sitifensis '
        '(535, 537), the Hodna absorbed c. 539; Guenfan\'s Frexes c. 510, Antalas defeated the Vandals (530), Byzantine ally 534–543, rebel '
        '544–548 (Cillium 544); Cabaon of the Laguatan defeated Thrasamund (523); Kusaila defeated Uqba at Vescera (683), held Kairouan, killed '
        'at Mamma (688); the Kahina defeated Hassan at Meskiana (698) and ruled "a sovereign Berber state from the Aurès to Ghadames (698–703)".'),
    BK=('kahina_independent', 'Britannica, "North Africa: from the Arab conquest" (Kāhinah; Ḥassān ibn al-Nuʿmān) and Encyclopaedia Judaica, '
        '"Kāhina" (encyclopedia.com); Universalis, "Kāhina al-" (search extracts, S289)', 'https://www.britannica.com/biography/Kahinah',
        'Independent: Hassan ibn al-Nu\'man was sent from Egypt in 693 and met stiff resistance in the eastern Aurès from the Jarawa under the '
        'Kahina, who drove him back to Tripolitania; after her defeat he occupied Carthage (698) and founded Tunis; her death is dated 698, 702 or '
        '704/705; Arab accounts are partly legendary but the queen of the Aurès is historical.'),
    NK=('enwiki_nekor_g12b5', 'English Wikipedia, "Emirate of Nekor" (current text and the ruler list of revision 1106404947, August 2022, after '
        'Ibn Khaldun and al-Bakri), French Wikipedia "Émirat de Nekor" (read through the API in the built-in browser, S289)',
        'https://en.wikipedia.org/w/index.php?title=Emirate_of_Nekor&oldid=1106404947',
        'Salih I ibn Mansur 710–749 (caliphal grant of 710; deposed and recalled by the Berbers), al-Mu\'tasim 749–?, Idris I ibn Salih ?–760, '
        'Sa\'id I ibn Idris 760–803 (founded Nekor 760/761; Viking sack 859 in the current text), Salih II 803–864, Sa\'id II 864–916 (killed by '
        'the Fatimid general Masala ibn Habus, who held the land six months), Salih III 917–927 (acknowledged the Umayyads), Abd al-Badi\' '
        'al-Mu\'ayyad 927–929 (killed by Musa ibn Abi\'l-Afiya), Abu Ayyub Isma\'il 930?–935, Musa ibn Rumi 936?–940 (after the Kutama governor '
        'Marmazu), Abd al-Sami\' ibn Jurthum 940–947, Jurthum ibn Ahmad 947–970, then his line until Ya\'la ibn al-Futuh of the Azdaja took Nekor '
        '(c. 1015, or 1019); the three chroniclers\' chronologies are incompatible (frwiki).'),
    BG=('enwiki_barghawata_g12b5', 'English Wikipedia, "Barghawata" (rulers); Britannica, "Barghawāṭah" (search extract, S289)',
        'https://en.wikipedia.org/wiki/Barghawata',
        'Tarif al-Matghari 744; Salih ibn Tarif 744–? (declared himself a prophet, left at 47); Ilyas 792–842 (50 years); Yunus 842–888 (made '
        'Salih\'s religion official); Abu Ghufayl Muhammad 888–917 (Britannica 885–913); Abu al-Ansar Abdallah 917–961; Abu Mansur Isa 961–?; Abu '
        'Hafs Abdallah ?–1058; the embassy of Abu Salih Zammur to Córdoba (mid-10th century) is the main source; Ibn Yasin killed fighting them '
        '(1058/1059).'),
    MA=('enwiki_maghreb_dynasties_g12b5', 'English Wikipedia, "Rustamid dynasty", "Idrisid dynasty", "Aghlabid dynasty", "Midrarid dynasty", '
        '"Sulaymanid dynasty", "Abu Qurra", "Banu Ifran", "Maghrawa (tribe)", "Fihrids", "Abu al-Khattab al-Ma\'afiri", "Abbasid conquest of '
        'Ifriqiya", "Berber Revolt", "Abu Yazid" (read through the API in the built-in browser, S289)', 'https://en.wikipedia.org/wiki/Idrisid_dynasty',
        'Rustamid imams 776/777–909; Idrisids 788–974 (Idris I 788–791, Rashid regent to 801, Idris II proclaimed 803, the realm divided among '
        'Muhammad\'s brothers 828, Fatimid overlordship 917/919–925 and 927–938, Hajar an-Nasr, 974, the return of 985); Aghlabids 800–909; '
        'Midrarids: Isa ibn Mazid elected c. 757 (14 years), Samgu 772–784/5, Ilyas 785–790/1, al-Yasa 790/1–823/4, Midrar 823/4–867 … Abd Allah '
        '963–976; Abu Qurra proclaimed 765, Tlemcen taken by Muhammad ibn Khazar c. 788 and by Idris I (789/790); Fihrids 745–757; Abu '
        'al-Khattab imam from 757, killed at Tawargha (761); Abu Yazid\'s rising 944–947.'),
    BO=('bosworth_nid_maghreb', 'C. E. Bosworth, The New Islamic Dynasties (Edinburgh 1996), nos 9–12: the Idrisids, Rustamids, Midrarids, '
        'Aghlabids (erenow.org, read in the built-in browser, S289)',
        'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/9.php',
        'Independent lists: Idrisids 172–375/789–985 (Idris I 789; regency 791; Idris II 803; Muhammad 828; Ali I 836; Yahya I 849; Yahya II 863; '
        'Ali II 866; Yahya III ?; Yahya IV 905, deposed 919; Fatimid tributaries from 917; al-Hasan al-Hajjam 925–927; al-Qasim Gannun 938; Ahmad '
        '948; al-Hasan 954–974, again 985); Rustamids 161–296/778–909 (Ibn Rustam founded Tahert 761, imam c. 776; Abd al-Wahhab 788; Aflah 824; '
        'Abu Bakr 872; Muhammad 874; Yusuf 894; Ya\'qub 895; Yusuf 899; Ya\'qub again ?; Yaqzan 907–909; no Rustamid coins known); Midrarids '
        '208–366/823–977 (Midrar 823; Maymun 867; Muhammad 877; Ilyasa\' 884; Wasul 909; Ahmad 913; Muhammad b. Saru 921; Samgu 933; Muhammad b. '
        'Wasul 943; Samgu again 958; Abdallah 963–c. 977); Aghlabids 184–296/800–909 (granted Ifriqiya for 40,000 dinars a year; Sicily from 827).'),
    CP=('maghreb_population_note_g12b5', 'Population literature for the Maghreb, 400–1050: English Wikipedia "Vandal Kingdom" (Procopius\' 80,000 '
        'Vandals and Alans) and "Classical demography" (search extracts and reading, S289)', 'https://en.wikipedia.org/wiki/Classical_demography',
        'No population figure exists for any Maghrebi kingdom of the period; Procopius gives 80,000 for the Vandals and Alans who crossed in 429. '
        'Basis for the statement that these populations are rough estimates.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRCV = ';'.join((W, VA, HV))
SRCR = ';'.join((W, RB))
SRCK = ';'.join((W, RB, BK))
SRCN = ';'.join((W, NK))
SRCB = ';'.join((W, BG))
SRCM = ';'.join((W, MA))
SRCO = ';'.join((W, MA, BO))
POPS = ';'.join((W, CP))

# ------------------------------------------------------------------ vocabulary: places, a religion
for pid_, f_, cc in [
        ('place.hippo_regius', dict(en='Hippo Regius', zh='希波', note_en='Roman port of Numidia, Augustine\'s see; the first Vandal capital (431–439)',
                                    note_zh='努米底亚之罗马港口，奥古斯丁之主教座；汪达尔人之首个都城（431—439年）', modern_en='Annaba', modern_zh='安纳巴', lat='36.88', lon='7.75'), 'DZA'),
        ('place.arris', dict(en='Arris', zh='阿里斯', note_en='Town of the Aurès where Masties\' epitaph was found, his presumed residence',
                             note_zh='奥雷斯山区城镇，马斯提斯墓志出土处，推测为其驻地', modern_en='Arris', modern_zh='阿里斯', lat='35.26', lon='6.35'), 'DZA'),
        ('place.temsamane', dict(en='Temsamane', zh='特姆萨马内', note_en='Rif coast district, first seat of the Salihid emirs (hand point)',
                                 note_zh='里夫海岸地区，萨利赫家族埃米尔之首个驻地（手定坐标）', modern_en='Temsamane', modern_zh='特姆萨马内', lat='35.15', lon='-3.62'), 'MAR'),
        ('place.sijilmasa', dict(en='Sijilmasa', zh='西吉尔马萨', note_en='Caravan city of the Tafilalt, founded c. 757; seat of the Midrarids',
                                 note_zh='塔菲拉勒特之商队城市，约757年建立；米德拉尔家族之驻地', modern_en='near Rissani', modern_zh='里萨尼附近', lat='31.28', lon='-4.27', wikidata='Q1334331'), 'MAR'),
        ('place.raqqada', dict(en='Raqqada', zh='拉卡达', note_en='Palace city south of Kairouan founded by Ibrahim II (876/877), the last Aghlabid capital',
                               note_zh='凯鲁万以南之宫城，易卜拉欣二世所建（876/877年），阿格拉布王朝最后之都城', modern_en='Raqqada', modern_zh='拉卡达', lat='35.59', lon='10.05'), 'TUN'),
        ('place.hajar_an_nasr', dict(en='Hajar an-Nasr', zh='哈贾尔纳斯尔', note_en='Fortress in the western Rif, seat of the later Idrisids (hand point)',
                                     note_zh='里夫西部之堡垒，后期伊德里斯家族之驻地（手定坐标）', modern_en='near Ksar el-Kebir', modern_zh='大凯比尔堡附近', lat='35.18', lon='-5.62'), 'MAR')]:
    d.add_term('places', id=pid_, country=cc, source=W, **f_)
d.add_term('religions', id='rel.barghawata_religion', en='Barghawata religion', zh='巴尔加瓦塔教', parent='rel.islam',
           note_en='The prophetic religion of Salih ibn Tarif among the Barghawata, with a Quran in Berber, made official by Yunus (842); heterodox by every Islamic school',
           note_zh='萨利赫·伊本·塔里夫在巴尔加瓦塔人中所创之先知宗教，有柏柏尔语《古兰经》，由尤努斯定为官方宗教（842年）；为伊斯兰各派所斥为异端', level='tradition', source=W)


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

# ------------------------------------------------------------------ 1. labels, spans, fields
EXP = {VAN: ('435', '534'), MRK: ('477', '578'), AUR: ('484', '703'), ALT: ('578', '708'), NEK: ('710', '1015'), BAR: ('744', '1058'),
       TLE: ('757', '790'), RUS: ('777', '909'), IDR: ('788', '974'), AGH: ('800', '909')}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == [se], (p_, d.spans(p_))

d.set_polity(VAN, source=SRCV, enwiki='Vandal Kingdom', wikidata='Q10416611', present_day_codes='TUN;DZA;LBY;MAR;ESP;ITA;FRA;MLT')
d.set_span(VAN, 1, start=409, start_precision='', end_precision='', certainty=C, source=SRCV,
           note_en=TAG[0] + 'The kingdom of the Hasding Vandals and, from 418, of the Vandals and Alans (S289 D1 a: one span from the crossing into '
           'Hispania, as the Kingdom of the Suebi from 409). Gunderic\'s people crossed the Pyrenees in October 409 and took Gallaecia when the '
           'barbarians shared out the Spanish provinces by lot (411), under a foedus with the usurper Maximus; the Alans and the Siling Vandals, '
           'broken by the Visigoths for Rome (416–418), joined them under Gunderic (418). Driven south by the Suebi and the Romans, they took Baetica, '
           'defeated Castinus (422), sacked Cartagena and Seville (425) and raided Mauretania and the Balearics. Gaiseric crossed to Africa (429), '
           'took Hippo (431) and was granted coastal Numidia and Mauretania as a federate king by the treaty of 435 (nominal suzerainty, I1: his own '
           'king, army and law); he took Carthage (19 October 439), and the treaty of 442 recognised his rule of Proconsularis, Byzacena and '
           'Tripolitania. The kingdom held the western islands and fought both empires (455, 460, 468) until the perpetual peace of 474/476; after '
           'Gaiseric (477) the Moors broke away inland (the Aurès by 484). Ends with Belisarius\' conquest (Ad Decimum and Tricamarum, 533; '
           'Gelimer\'s surrender, March 534). Evidence tier A (I4 v1.24): first contemporary record 409 (Hydatius\' chronicle).',
           note_zh=TAG[1] + '哈斯丁汪达尔人之王国，418年起为汪达尔人与阿兰人之王国（S289 D1 a：自进入西班牙起为一个存续区间，与409年起之苏维汇王国同）。'
           '贡德里克之民于409年10月越比利牛斯山，蛮族以抽签瓜分西班牙诸省（411年）时得加利西亚，与僭位者马克西穆斯订有同盟约；阿兰人与西林汪达尔人为西哥特人'
           '受罗马之命所败（416—418年），归附贡德里克（418年）。其后为苏维汇人与罗马人逼迫南下，取贝提卡，击败卡斯提努斯（422年），洗劫卡塔赫纳与塞维利亚'
           '（425年），袭掠毛里塔尼亚与巴利阿里群岛。盖萨里克渡海至非洲（429年），取希波（431年），435年条约以其为同盟王而授予沿海努米底亚与毛里塔尼亚'
           '（名义宗主权，I1：自有国王、军队与法律）；其取迦太基（439年10月19日），442年条约承认其统治总督行省、拜扎凯纳与的黎波里塔尼亚。王国据西地中海诸岛，'
           '与东西两帝国交战（455、460、468年），至474/476年之永久和约；盖萨里克卒（477年）后内陆摩尔人脱离（奥雷斯于484年前）。以贝利撒留之征服终'
           '（533年阿德底斯姆与特里卡马鲁姆之战；534年3月盖利默投降）。证据等级A（I4 v1.24）：最早同时代记载为409年（伊达提乌斯编年史）。')

d.set_polity(MRK, source=SRCR, enwiki='Mauro-Roman Kingdom', wikidata='Q25080783', present_day_codes='DZA;MAR', founder_en='Masuna', founder_zh='马苏纳')
d.set_span(MRK, 1, start=508, start_precision=CI, end_precision='', certainty=DI, source=SRCR,
           note_en=TAG[0] + 'The kingdom of the Moors and Romans in Mauretania Caesariensis, centred on Altava. The Moors took most of inland Mauretania '
           'from the Vandals after Gaiseric\'s death (477, Procopius), but the first king on record is Masuna, rex gentium Maurorum et Romanorum, '
           'whose prefects and procurators at Safar, Castra Severiana and Altava are named in the fort inscription of 508; the span starts there '
           '(the I4 case note on traditional starts, rule 2). Procopius names Massonas as an ally of the Byzantines (535) and Mastigas as the '
           'independent ruler of almost all Caesariensis except Caesarea, who levied tribute and struck coins with his monogram (535–541). After '
           'some 30 years without a named king the warlord Garmul killed three Byzantine generals (570–571); Camps and the dated Latin inscriptions '
           'of Altava are read as continuity of the same kingdom (disputed: Merrills and Laporte doubt a single state). Ends with Gennadius\' '
           'campaign and Garmul\'s death (577–578). The Altava of the 7th century is recorded (S289 D3 a). Evidence tier A (I4 v1.24): first '
           'contemporary record 508 (the Altava inscription).',
           note_zh=TAG[1] + '毛里塔尼亚凯撒利恩西斯以阿尔塔瓦为中心之摩尔人与罗马人王国。盖萨里克卒（477年，普罗科匹厄斯）后摩尔人自汪达尔人手中夺取毛里塔尼亚内陆大部，'
           '然最早有记载之王为马苏纳，508年堡垒铭文称其为“摩尔人与罗马人之王”，并列其于萨法尔、塞维里亚纳营与阿尔塔瓦所任之长官；区间自此起计（传统起年I4案例注第2条）。'
           '普罗科匹厄斯记马索纳斯为拜占庭之盟友（535年），马斯提加斯为独立统治凯撒利恩西斯除凯撒利亚外几乎全境之君主，征收贡赋并铸有其花押之钱币（535—541年）。'
           '约三十年无具名之王后，军阀加尔穆尔杀拜占庭三将（570—571年）；坎普斯与阿尔塔瓦之纪年拉丁铭文被视为同一王国之延续（有争议：梅里尔斯与拉波特疑其为单一国家）。'
           '以盖纳迪乌斯之役与加尔穆尔之死（577—578年）终。7世纪之阿尔塔瓦另行记录（S289 D3 a）。证据等级A（I4 v1.24）：最早同时代记载为508年（阿尔塔瓦铭文）。')

d.set_polity(AUR, source=SRCR, enwiki='Kingdom of the Aurès', wikidata='Q56376888', present_day_codes='DZA;TUN')
d.set_span(AUR, 1, end=539, start_precision=CI, end_precision='', certainty=DI, source=SRCR, drop_phases=True,
           note_en=TAG[0] + 'The Romano-Berber kingdom of the Aurès mountains. The Aurès broke away from the Vandals under Huneric and was independent by '
           'his death (484, Procopius); Masties, whose epitaph at Arris calls him dux for 67 years and imperator for 10, a Christian who "never broke '
           'faith with the Romans or the Moors", ruled it (c. 484–c. 516; his dates are disputed, and Morizot identified him with Mastigas). Iaudas '
           '(Iabdas), dux of the Aurasian host, raided Numidia (535), resisted Solomon and joined Stotzas (537); Solomon\'s second campaign took the '
           'Aurès and its strongholds (539), Iaudas fleeing to Mauretania: the span ends there. Iaudas\' return with the rebels of 545–548 and his '
           'later service as a federate are in this note; the Kahina of the 690s, after a silence of some 150 years with no king of the line '
           'recorded, is a polity of her own (S289 D2 a, the S227 reading). Evidence tier A (I4 v1.24): first contemporary record c. 484 '
           '(Procopius, Wars III.8, with Victor of Vita) and Masties\' epitaph.',
           note_zh=TAG[1] + '奥雷斯山区之罗马-柏柏尔王国。奥雷斯于胡内里克时脱离汪达尔人，至其卒（484年）已独立（普罗科匹厄斯）；马斯提斯治之（约484—约516年；年代有争议，'
           '莫里佐以其为马斯提加斯），其阿里斯墓志称其任统领67年、皇帝10年，为基督徒，“从未背信于罗马人与摩尔人”。奥雷斯军统领伊奥达斯袭掠努米底亚（535年），'
           '抵抗所罗门并与斯托扎斯联合（537年）；所罗门第二次出征攻取奥雷斯及其要塞（539年），伊奥达斯逃往毛里塔尼亚：区间止于此。伊奥达斯于545—548年随叛军复出及'
           '其后为同盟军效力，见于本注；690年代之卡希娜，在约150年无本王系之王见于记载之后，自为一政权（S289 D2 a，S227读法）。证据等级A（I4 v1.24）：最早同时代'
           '记载约为484年（普罗科匹厄斯《战史》III.8，及维克托·维滕西斯）与马斯提斯墓志。')

d.set_polity(ALT, source=SRCR, enwiki='Kingdom of Altava', wikidata='Q22948839', present_day_codes='TUN;DZA', founder_en='Kusaila', founder_zh='库塞拉', evidence_tier='B')
d.set_span(ALT, 1, start=683, end=688, start_precision='', end_precision='', certainty=DI, source=SRCR, drop_phases=True,
           note_en=TAG[0] + 'The kingdom of Kusaila (Aksil, perhaps Caecilius), chief of the Christian Awraba, whom later writers make king of Altava '
           '(S289 D3 a). No king of Altava is recorded between Garmul\'s death (578) and the 670s; the rump of the Mauro-Roman kingdom that modern '
           'historians place there in those years rests on undated inscriptions and the Jedar tombs and is recorded i4 (S289). Kusaila, who had '
           'joined Abu al-Muhajir (678) and been humiliated by Uqba ibn Nafi, ambushed and killed Uqba at Tahuda near Vescera (683) with Byzantine '
           'help; the Arabs left Kairouan, which Kusaila made his capital, and he ruled Byzacena and much of Ifriqiya until Zuhayr ibn Qays defeated '
           'and killed him at Mamma (688; 690 in some accounts). "Sekerdid", a predecessor named by later writers, is not attested. Evidence tier B '
           '(I4 v1.24): no contemporary record; the Arab conquest narratives (Ibn Abd al-Hakam, 9th century; al-Maliki, Ibn Idhari, Ibn Khaldun) '
           'are the sources. Dates disputed.',
           note_zh=TAG[1] + '基督教阿乌拉巴部首领库塞拉（阿克西勒，或即凯基利乌斯）之王国，后世作者称其为阿尔塔瓦之王（S289 D3 a）。自加尔穆尔之死（578年）至670年代'
           '无阿尔塔瓦之王见于记载；今人置于其间之毛里-罗马王国残余仅凭无纪年铭文与杰达尔墓群，记为i4（S289）。库塞拉曾归附阿布·穆哈吉尔（678年），受乌克巴·伊本·'
           '纳菲之辱，于比斯克拉附近之塔胡达伏击并杀乌克巴（683年），得拜占庭之助；阿拉伯人撤离凯鲁万，库塞拉以之为都，统治拜扎凯纳与伊夫里基亚大部，至祖海尔·伊本·'
           '盖斯于马马将其击败杀死（688年；或作690年）。后世作者所举之前王“塞科尔迪德”无据。证据等级B（I4 v1.24）：无同时代记载；史料为阿拉伯征服叙事（伊本·阿卜杜勒·'
           '哈卡姆，9世纪；马利基、伊本·伊扎里、伊本·赫勒敦）。年代有争议。')

d.set_polity(NEK, source=SRCN, enwiki='Emirate of Nekor', wikidata='Q1709337', present_day_codes='MAR', evidence_tier='B')
d.set_span(NEK, 1, start_precision='', end_precision=CI, certainty=DI, source=SRCN,
           note_en=TAG[0] + 'The Salihid emirate of the Rif, first at Temsamane and from 760/761 at Nekor. Salih ibn Mansur, a Himyarite Arab (or a '
           'Nafza Berber, al-Ya\'qubi) received the land as an iqta\' from the caliph al-Walid I (710); the Berbers deposed him for one Dawud and '
           'recalled him, and his descendants ruled by their own succession through the Berber Revolt and after (a hereditary grant, I1: nominal '
           'suzerainty). The emirs were Maliki Sunnis aligned with Córdoba; Nekor was sacked by the Vikings (859), taken for six months by the '
           'Fatimid general Masala ibn Habus (916–917), destroyed by Musa ibn Abi\'l-Afiya (929) and held briefly by a Kutama governor (935–936), '
           'each time recovered by the house (interruptions under about a year, not gaps, §3.3a). Ends when Ya\'la ibn al-Futuh of the Azdaja took '
           'Nekor (c. 1015; 1019 in Ibn Khaldun); his house held it until the Almoravids destroyed the city (1080–1081), tested in B7 with the '
           'Zenata emirates. Al-Bakri, Ibn Khaldun and Ibn al-Khatib give incompatible chronologies: every ruler row is probable or disputed. '
           'Evidence tier B (I4 v1.24): first contemporary record c. 889 (al-Ya\'qubi\'s Kitab al-Buldan), after the midpoint (862).',
           note_zh=TAG[1] + '里夫之萨利赫家族埃米尔国，初居特姆萨马内，760/761年起居内科尔。萨利赫·伊本·曼苏尔为希木叶尔阿拉伯人（雅库比则谓纳夫扎柏柏尔人），'
           '受哈里发瓦利德一世之封地（710年）；柏柏尔人曾废之而立达乌德，后又迎回，其后裔以自身继承统治，历柏柏尔起义而延续（世袭封地，I1：名义宗主权）。诸埃米尔'
           '为马利基派逊尼派，倾向科尔多瓦；内科尔为维京人洗劫（859年），为法蒂玛将军马萨拉·伊本·哈布斯所据六月（916—917年），为穆萨·伊本·阿比·阿菲亚所毁'
           '（929年），一度为库塔马人总督所据（935—936年），每次皆为本家族收复（中断不足约一年，非中断，§3.3a）。以阿兹达贾部之叶尔拉·伊本·富图赫取内科尔终'
           '（约1015年；伊本·赫勒敦作1019年）；其家族据之至穆拉比特人毁城（1080—1081年），与扎纳塔诸埃米尔国一并于B7检验。巴克里、伊本·赫勒敦与伊本·哈提卜之'
           '年代互不相容：每一统治者行皆为可能或有争议。证据等级B（I4 v1.24）：最早同时代记载约为889年（雅库比《列国志》），在中点（862年）之后。')

d.set_polity(BAR, source=SRCB, enwiki='Barghawata', wikidata='Q808139', present_day_codes='MAR', evidence_tier='B')
d.set_span(BAR, 1, start_precision=CI, end_precision='', certainty=DI, source=SRCB,
           note_en=TAG[0] + 'The Barghawata kingdom of the Tamesna plain on the Atlantic between Salé and Safi. Tarif, a companion of Maysara in the '
           'Berber Revolt, led the tribes there; his son Salih proclaimed himself prophet (744) and gave them a religion and a Quran in Berber; his '
           'descendants ruled 29 tribes as kings, Yunus (842–888) making the religion official by war. The embassy of Abu Salih Zammur to Córdoba in Abu Mansur '
           'Isa\'s reign (c. 963) is the main source (al-Bakri). The Banu Ifran under Tamim took part of Tamesna (1029); the '
           'Almoravid leader Ibn Yasin fell fighting them (July 1058, or 1059), the date taken as the end, and the Almoravids broke them in the '
           'following years. Evidence tier B (I4 v1.24): first contemporary record c. 963 (Zammur\'s account, through al-Bakri), after the midpoint '
           '(901).',
           note_zh=TAG[1] + '大西洋沿岸萨累与萨菲之间塔姆斯纳平原之巴尔加瓦塔王国。柏柏尔起义中马伊萨拉之同伴塔里夫率诸部至此；其子萨利赫自称先知（744年），'
           '以柏柏尔语授以宗教与《古兰经》；其后裔为王统治29部，尤努斯（842—888年）以武力定其教为官方宗教。阿布·曼苏尔·伊萨在位时阿布·萨利赫·扎穆尔出使科尔多瓦'
           '（约963年）为主要史源（巴克里）。伊夫兰部在塔米姆率领下夺取塔姆斯纳之一部（1029年）；穆拉比特领袖伊本·亚辛与之交战阵亡（1058年7月，或作1059年），'
           '以此为终年，此后数年穆拉比特人将其击溃。证据等级B（I4 v1.24）：最早同时代记载约为963年（扎穆尔之叙述，经巴克里），在中点（901年）之后。')

d.set_polity(TLE, source=SRCM, enwiki='Abu Qurra', wikidata='Q2821748', present_day_codes='DZA', evidence_tier='B')
d.set_span(TLE, 1, start=765, end=789, start_precision=CI, end_precision=CI, certainty=DI, source=SRCM,
           note_en=TAG[0] + 'The Sufri state of the Banu Ifran under Abu Qurra in the central Maghreb, with its centre at Agadir (Tlemcen). Abu Qurra '
           'was proclaimed caliph by his tribe (765); he led the Sufri host that besieged the Abbasid governor at Tobna and Kairouan (771–772) '
           'beside Ibn Rustam\'s Ibadis, then withdrew to Tlemcen. Ends when Muhammad ibn Khazar\'s Maghrawa took Tlemcen (c. 788) and submitted it '
           'to Idris I (789/790). One ruler; Sufri principle allowed no dynasty. The stored start (757) is not supported by the articles read. '
           'Evidence tier B (I4 v1.24): no contemporary record; the Arabic chronicles (Ibn al-Raqiq through Ibn Khaldun). Dates disputed.',
           note_zh=TAG[1] + '阿布·古拉治下伊夫兰部于中马格里布之苏夫里派国家，中心在阿加迪尔（特莱姆森）。阿布·古拉为其部族拥为哈里发（765年）；率苏夫里军与伊本·'
           '鲁斯塔姆之伊巴德派共围阿拔斯总督于托布纳与凯鲁万（771—772年），后退回特莱姆森。以穆罕默德·伊本·哈扎尔之马格拉瓦部取特莱姆森（约788年）并献于伊德里斯'
           '一世（789/790年）终。仅一主；苏夫里原则不容王朝。原存之起年（757年）无所读条目为据。证据等级B（I4 v1.24）：无同时代记载；史料为阿拉伯编年史'
           '（伊本·拉基克至伊本·赫勒敦）。年代有争议。')

d.set_polity(RUS, source=SRCO, enwiki='Rustamid dynasty', wikidata='Q940123', present_day_codes='DZA;LBY;TUN', evidence_tier='B')
d.set_span(RUS, 1, start_precision=CI, end_precision='', certainty=PR, source=SRCO,
           note_en=TAG[0] + 'The Ibadi imamate of Tahert. Abd al-Rahman ibn Rustam, governor of Kairouan for Abu al-Khattab (758–761), fled west after '
           'the Abbasid reconquest and founded Tahert (761/762) among the Lamaya and other Ibadi tribes; about 15 years later (776/777; Bosworth '
           '778) he was elected imam of the Ibadis of the Maghreb, and the imamate stayed in his family. The span is counted from the imamate. The '
           'imams were recognised by the Ibadis of the Aurès, the Jarid and the Jabal Nafusa; they made peace with the Aghlabids (after 812), '
           'received subsidies from Córdoba and kept no coinage. Tahert, a caravan terminus, was taken by the Fatimid da\'i Abu Abdallah (909) and '
           'the survivors fled to Ouargla. Evidence tier B (I4 v1.24): no record of the imams before Ibn al-Saghir\'s chronicle (c. 902), after '
           'the midpoint (843).',
           note_zh=TAG[1] + '塔赫尔特之伊巴德派伊玛目国。阿卜杜勒-拉赫曼·伊本·鲁斯塔姆曾为阿布·哈塔卜之凯鲁万总督（758—761年），阿拔斯王朝收复后西逃，在拉马亚等'
           '伊巴德部落中建塔赫尔特（761/762年）；约十五年后（776/777年；博斯沃思作778年）被推为马格里布伊巴德派之伊玛目，此后伊玛目位留于其家族。区间自伊玛目位起计。'
           '诸伊玛目为奥雷斯、杰里德与纳富萨山之伊巴德派所承认；与阿格拉布王朝议和（812年后），受科尔多瓦资助，不铸钱币。商队终点塔赫尔特为法蒂玛宣教士阿布·阿卜杜拉'
           '所取（909年），残众逃往瓦尔格拉。证据等级B（I4 v1.24）：伊本·萨吉尔编年史（约902年）以前无诸伊玛目之记载，在中点（843年）之后。')

d.set_polity(IDR, source=SRCO, enwiki='Idrisid dynasty', wikidata='Q431575', present_day_codes='MAR;DZA;ESP')
d.set_span(IDR, 1, start_precision='', end_precision='', certainty=C, source=SRCO,
           note_en=TAG[0] + 'The Idrisid state of the far Maghreb. Idris ibn Abd Allah, an Alid who escaped the rising of Fakhkh (786), was recognised '
           'as imam by the Awraba at Walila (Volubilis) in 788 and took Tlemcen (789/790); after his murder (791) the freedman Rashid ruled for his '
           'posthumous son, and Idris II was proclaimed (803) and made Fez his capital (809). Muhammad ibn Idris divided the towns among his brothers '
           '(828); the Idrisids of Fez kept the headship. Under Yahya IV the Fatimid general Masala ibn Habus made Fez tributary (917) and Musa ibn '
           'Abi\'l-Afiya ruled most of the land for them; al-Hasan al-Hajjam\'s restoration (925–927) failed, and the house held the western Rif from '
           'Hajar an-Nasr under Fatimid and then Cordoban overlordship (territory held, not a gap, §3.3a). Ends when al-Hasan ibn al-Qasim '
           'surrendered to the Umayyads of Córdoba (974). Nominal end: 985 (al-Hasan\'s return with Fatimid help, killed within months). The '
           'Sulaymanid branch at Tlemcen is recorded (S289). Evidence tier A (I4 v1.24): first contemporary record 789 (dirhams of Idris I, '
           'Eustache).',
           note_zh=TAG[1] + '远马格里布之伊德里斯国家。阿里后裔伊德里斯·伊本·阿卜杜拉逃出法赫赫起事（786年），788年于瓦利拉（瓦卢比利斯）为阿乌拉巴部尊为伊玛目，'
           '取特莱姆森（789/790年）；其遇害（791年）后，释奴拉希德为其遗腹子摄政，伊德里斯二世即位（803年）并以非斯为都（809年）。穆罕默德·伊本·伊德里斯分诸城予'
           '其兄弟（828年）；非斯之伊德里斯家族保有宗主地位。叶海亚四世时，法蒂玛将军马萨拉·伊本·哈布斯使非斯纳贡（917年），穆萨·伊本·阿比·阿菲亚为法蒂玛治其地'
           '大部；哈桑·哈贾姆复国（925—927年）失败，家族以哈贾尔纳斯尔据里夫西部，先后受法蒂玛与科尔多瓦宗主（据有领土，非中断，§3.3a）。以哈桑·伊本·卡西姆向'
           '科尔多瓦倭马亚降（974年）终。名义终止：985年（哈桑借法蒂玛之助复归，数月内被杀）。特莱姆森之苏莱曼支系另行记录（S289）。证据等级A（I4 v1.24）：最早'
           '同时代记载为789年（伊德里斯一世之迪尔汗，厄斯塔什）。')

d.set_polity(AGH, source=SRCO, enwiki='Aghlabid dynasty', wikidata='Q207600', present_day_codes='TUN;DZA;LBY;ITA;MLT')
d.set_span(AGH, 1, start_precision='', end_precision='', certainty=C, source=SRCO,
           note_en=TAG[0] + 'The Aghlabid emirate of Ifriqiya. Harun al-Rashid granted Ifriqiya to Ibrahim ibn al-Aghlab and his heirs (800) for a yearly '
           'tribute of 40,000 dinars; the emirs kept the caliph\'s name in the khutba but appointed their own officials and heirs, minted gold, made '
           'war and treaties and conquered Sicily (from 827) and Malta (870): the hereditary-governor reading (independence where the house made its '
           'own wars and succession; the case joins the Stage 3 close item, S196 D1). Ziyadat Allah III fled the Kutama of the Fatimid da\'i Abu '
           'Abdallah and Raqqada fell (March 909). Evidence tier A (I4 v1.24): first contemporary record 807/808 (gold dinars of Ibrahim I with the '
           'dynastic motto).',
           note_zh=TAG[1] + '伊夫里基亚之阿格拉布埃米尔国。哈伦·拉希德以伊夫里基亚授予易卜拉欣·伊本·阿格拉布及其继承人（800年），岁贡四万第纳尔；诸埃米尔于呼图白中'
           '保留哈里发之名，然自任官员与继承人，铸金币，自主战和，征服西西里（827年起）与马耳他（870年）：世袭总督读法（家族自主战争与继承即为独立；本案并入第三阶段'
           '收尾之事项，S196 D1）。兹亚达特·安拉三世为法蒂玛宣教士阿布·阿卜杜拉之库塔马军所逐，拉卡达陷落（909年3月）。证据等级A（I4 v1.24）：最早同时代记载为'
           '807/808年（易卜拉欣一世铸有王朝箴言之金币）。')

# ------------------------------------------------------------------ 1b. added polities
KAH = d.add_polity(
    fields=dict(name_en='Kingdom of the Kahina', name_zh='卡希娜王国', region_id='reg.north_africa', present_day_codes='DZA;TUN;LBY', founder_en='Dihya',
                founder_zh='迪赫娅', evidence_tier='B', enwiki='Kahina', wikidata='Q284295'),
    spans=[dict(start=690, end=703, start_precision=CI, end_precision=CI, certainty=DI, source=SRCK,
                note_en=TAG[0] + 'The Berber realm of the Kahina ("the priestess"; Dihya), queen of the Jarawa of the Aurès, who led the resistance to '
                'the Arabs after Kusaila\'s death (S289 D2 a). She is first recorded against Hassan ibn al-Nu\'man, sent from Egypt in 693, whom she '
                'defeated at the Meskiana (698) and drove back to Tripolitania; for about five years she ruled "a sovereign Berber state from the Aurès '
                'to the oasis of Ghadames" (698–703), laying waste the plains against the Arabs\' return, until Hassan, reinforced, defeated and killed '
                'her (Tabarka and Bir al-Kahina, 702 or 703; 698 and 704/705 are also given). The start keeps the enwiki reading of her leadership from '
                'about 690 (the I4 case note on traditional starts, rule 1: a narrative tradition about a historical ruler). Not a continuation of '
                'Masties\' kingdom of the Aurès (P00226): about 150 years separate Iaudas from her, with no king of the line recorded (the S227 reading, '
                '§3.3). Her religion is disputed (Christian, Jewish in Ibn Khaldun, or traditional). Evidence tier B (I4 v1.24): no contemporary record; '
                'the Arab conquest narratives (Ibn Abd al-Hakam, al-Maliki, Ibn Idhari, Ibn Khaldun) are partly legendary. Dates disputed.',
                note_zh=TAG[1] + '奥雷斯山区贾拉瓦部女王卡希娜（“女祭司”；迪赫娅）之柏柏尔国家，库塞拉死后领导抵抗阿拉伯人（S289 D2 a）。其最早见于记载为抗击693年'
                '自埃及出兵之哈桑·伊本·努曼，于梅斯基亚纳击败之（698年）并逐回的黎波里塔尼亚；约五年间统治“自奥雷斯山至古达米斯绿洲之独立柏柏尔国家”（698—703年），'
                '为阻阿拉伯人再至而焚毁平原，至哈桑得援军后将其击败杀死（塔巴尔卡与卡希娜井，702或703年；亦有698年与704/705年之说）。起年从英文维基所述其约自690年起之'
                '领导（传统起年I4案例注第1条：关于历史人物之叙事传统）。非马斯提斯奥雷斯王国（P00226）之延续：伊奥达斯与卡希娜之间约150年无本王系之王见于记载'
                '（S227读法，§3.3）。其宗教有争议（基督教、伊本·赫勒敦所谓犹太教或传统信仰）。证据等级B（I4 v1.24）：无同时代记载；史料为部分带有传说色彩之阿拉伯征服'
                '叙事（伊本·阿卜杜勒·哈卡姆、马利基、伊本·伊扎里、伊本·赫勒敦）。年代有争议。')],
    phases=[P(690, 698, 'The Kahina in the Aurès', '奥雷斯山中之卡希娜',
              'From her leadership after Kusaila\'s death (c. 690): the Jarawa and the Berbers of the Aurès, Hassan ibn al-Nu\'man\'s campaign from Egypt '
              '(693–698), until her victory on the Meskiana (698).', '自库塞拉死后其领导（约690年）起：贾拉瓦部与奥雷斯山之柏柏尔人，哈桑·伊本·努曼自埃及之征讨'
              '（693—698年），至其于梅斯基亚纳之胜利（698年）止。',
              short=('the years before the Meskiana, a period of its own in the narratives (the Aurès only, before the rule over Ifriqiya)', '梅斯基亚纳之前之年代，叙事中自成一期'
                     '（仅奥雷斯山，统治伊夫里基亚之前）')),
            P(698, 703, 'The Berber state from the Aurès to Ghadames', '自奥雷斯至古达米斯之柏柏尔国家',
              'From the Meskiana (698; Ph3: a gain of more than a third of the territory): rule over Ifriqiya, the scorched plains, until her defeat and '
              'death (702/703).', '自梅斯基亚纳之战（698年；Ph3：领土增加三分之一以上）起：统治伊夫里基亚，焦土之平原，至其战败身死（702/703年）止。',
              short=('the five years of her rule over Ifriqiya, treated by the narratives as the high point of the resistance', '其统治伊夫里基亚之五年，叙事中视为抵抗之顶点'))],
    ratings={}, source=SRCK, reason_en='D2 a (S289): a queen holding the Aurès and Ifriqiya against the Umayyads for years; not a continuation of P00226')
DOR = d.add_polity(
    fields=dict(name_en='Kingdom of the Dorsale', name_zh='多尔萨勒王国', region_id='reg.north_africa', present_day_codes='TUN;DZA', founder_en='Guenfan',
                founder_zh='古恩凡', evidence_tier='A', enwiki='Kingdom of the Dorsale', wikidata='Q135766043'),
    spans=[dict(start=510, end=548, start_precision=CI, end_precision='', certainty=DI, source=SRCR,
                note_en=TAG[0] + 'The confederation of the Frexes and Naffur Berbers in the Tunisian Dorsale under Guenfan and his son Antalas (S284 C035, '
                'S289 D4 a). Guenfan\'s Frexes took land south of Thugga from the Vandals about 510; Antalas, leader of the Berbers of Byzacena by 530, '
                'destroyed Hilderic\'s army (530), which led to Gelimer\'s coup. After the Vandalic War he was an ally of the empire on subsidies '
                '(534–543), keeping his own chiefship and army (a dependency phase, Ph2 d); when Solomon killed his brother Guarizila and stopped the '
                'subsidies he joined the Laguatan (544), won at Cillium where Solomon fell, took Hadrumetum with Stotzas and defeated John at Thacia '
                '(545). John Troglita\'s victory on the Fields of Cato (548) brought him back to the federate status, after which he disappears: the '
                'span ends at that last record (foreign-records note v1.42). Two rulers named in Procopius and Corippus in several dated years. '
                'Evidence tier A (I4 v1.24): first contemporary record 530 (Procopius, Wars III.9), before the midpoint (529) within 25 years: '
                'borderline, decided by the contemporary narratives of Procopius and Corippus.',
                note_zh=TAG[1] + '突尼斯多尔萨勒山地之弗雷克斯与纳弗尔柏柏尔部落联盟，由古恩凡及其子安塔拉斯统领（S284 C035，S289 D4 a）。约510年古恩凡之弗雷克斯部'
                '夺取杜加以南汪达尔人之地；安塔拉斯至530年已为拜扎凯纳柏柏尔人之首领，歼灭希尔德里克之军（530年），引发盖利默之政变。汪达尔战争后其受帝国资助为盟友'
                '（534—543年），保有自身首领地位与军队（依附阶段，Ph2 d）；所罗门杀其弟瓜里齐拉并停止资助，遂联合拉瓜坦人（544年），于锡利乌姆获胜，所罗门阵亡，'
                '与斯托扎斯取哈德鲁梅图姆，并于塔基亚击败约翰（545年）。约翰·特罗格利塔于卡托原之胜（548年）使其复归同盟地位，此后不见于记载：区间止于此最后记载'
                '（外国记载注v1.42）。普罗科匹厄斯与科里普斯于多个可定年之年份记有二主。证据等级A（I4 v1.24）：最早同时代记载为530年（普罗科匹厄斯《战史》III.9），'
                '与中点（529年）相距不足25年：边界情形，依普罗科匹厄斯与科里普斯之同时代叙事判定。')],
    phases=[P(510, 534, 'Guenfan and Antalas against the Vandals', '古恩凡与安塔拉斯抗击汪达尔人',
              'From Guenfan\'s seizure of the Dorsale (c. 510): the Frexes\' wars with the Vandals and the battle of the Great Dorsale (530), until the '
              'Byzantine conquest (534).', '自古恩凡夺取多尔萨勒（约510年）起：弗雷克斯部与汪达尔人之战及大多尔萨勒之战（530年），至拜占庭征服（534年）止。'),
            P(534, 548, 'Antalas and the empire', '安塔拉斯与帝国',
              'From the alliance with Belisarius (534; Ph2: a dependency period): the subsidies, the revolt with the Laguatan (544–548), Cillium and '
              'Thacia, until the defeat on the Fields of Cato (548).', '自与贝利撒留结盟（534年；Ph2：依附期）起：受资助，与拉瓜坦人起事（544—548年），锡利乌姆与'
              '塔基亚之战，至卡托原之败（548年）止。')],
    ratings={}, source=SRCR, reason_en='D4 a (S289): S284 C035 tested; two rulers in Procopius and Corippus, war and treaties with Vandals and Byzantines')
HOD = d.add_polity(
    fields=dict(name_en='Kingdom of Hodna', name_zh='霍德纳王国', region_id='reg.north_africa', present_day_codes='DZA', founder_en='Ortaias',
                founder_zh='奥尔塔亚斯', evidence_tier='A', enwiki='Kingdom of Hodna', wikidata='Q135798523'),
    spans=[dict(start=535, end=539, start_precision='', end_precision=CI, certainty=DI, source=SRCR,
                note_en=TAG[0] + 'The kingdom of Ortaias in Mauretania Sitifensis and the Hodna (S284 C035, S289 D4 a). Procopius names Ortaias as the '
                'ruler of the Moors there in 535, when with Massonas he urged Solomon against Iaudas and told him of the desert beyond his land, and in '
                '537, when he joined Iaudas and Stotzas against the empire after a quarrel with Mastigas; Solomon\'s settlement of 539 returned his '
                'country "into Roman power" (Laporte). One ruler named in two dated years in an agreed region (the foreign-records note, v1.42); the '
                'kingdom\'s earlier years are not recorded. Evidence tier A (I4 v1.24): first contemporary record 535 (Procopius, Wars IV.13). Dates '
                'disputed.',
                note_zh=TAG[1] + '毛里塔尼亚锡蒂芬西斯与霍德纳地区之奥尔塔亚斯王国（S284 C035，S289 D4 a）。普罗科匹厄斯记奥尔塔亚斯为当地摩尔人之统治者：535年'
                '其与马索纳斯劝所罗门讨伐伊奥达斯，并告以其地以外之沙漠；537年其与马斯提加斯失和后联合伊奥达斯与斯托扎斯对抗帝国；539年所罗门之安排使其地“复归罗马'
                '统治”（拉波特）。一主见于两个可定年之年份且地域公认（外国记载注，v1.42）；王国更早之年代无记载。证据等级A（I4 v1.24）：最早同时代记载为535年'
                '（普罗科匹厄斯《战史》IV.13）。年代有争议。')],
    phases=[P(535, 539, 'Ortaias', '奥尔塔亚斯',
              'From Ortaias\' first record (535): the alliance with Solomon against Iaudas, the change of side with Stotzas (537), until Solomon\'s '
              'settlement of Numidia and Sitifensis (539).', '自奥尔塔亚斯始见于记载（535年）起：与所罗门结盟讨伐伊奥达斯，随斯托扎斯倒戈（537年），至所罗门安定'
              '努米底亚与锡蒂芬西斯（539年）止。', short=WHOLE)],
    ratings={}, source=SRCR, reason_en='D4 a (S289): S284 C035 tested; a king named by Procopius in 535 and 537')
FIH = d.add_polity(
    fields=dict(name_en='Fihrid emirate of Ifriqiya', name_zh='伊夫里基亚法赫里埃米尔国', region_id='reg.north_africa', present_day_codes='TUN;LBY;DZA',
                founder_en='Abd al-Rahman ibn Habib', founder_zh='阿卜杜勒-拉赫曼·伊本·哈比卜', evidence_tier='B', enwiki='Fihrids', wikidata='Q5448100'),
    spans=[dict(start=745, end=757, start_precision='', end_precision='', certainty=PR, source=SRCM,
                note_en=TAG[0] + 'Ifriqiya under Abd al-Rahman ibn Habib al-Fihri, great-grandson of Uqba ibn Nafi, and his heirs (S284 C039, S289 D5 a). '
                'He landed at Tunis and seized Kairouan from the caliph\'s governor Hanzala (745); Marwan II confirmed him. After the fall of the '
                'Umayyads he offered the Abbasids a nominal allegiance, refused their demand for full submission and the summons of al-Mansur, and '
                'declared independence (about 754/755), with his own wars on the Berbers, Sicily and Tlemcen. His brothers Ilyas and Abd al-Warith '
                'murdered him (755); his son Habib killed Ilyas (756) and held Kairouan until the Warfajuma took it and killed him (757). Three emirs of '
                'one house who made their own succession, wars and break with the caliph: the hereditary-governor reading with an explicit '
                'independence (the case is added to the Stage 3 close item, S196 D1). Evidence tier B (I4 v1.24): no contemporary record; the 9th-century '
                'compilations (Khalifa ibn Khayyat, Ibn Abd al-Hakam) and later chronicles.',
                note_zh=TAG[1] + '乌克巴·伊本·纳菲之曾孙阿卜杜勒-拉赫曼·伊本·哈比卜·法赫里及其继承人治下之伊夫里基亚（S284 C039，S289 D5 a）。其于突尼斯登陆，夺凯鲁万'
                '于哈里发总督罕扎拉之手（745年）；马尔万二世予以承认。倭马亚覆灭后其向阿拔斯王朝表示名义效忠，拒其完全臣服之要求与曼苏尔之征召，宣布独立（约754/755年），'
                '自行征讨柏柏尔人、西西里与特莱姆森。其弟伊利亚斯与阿卜杜勒-瓦里斯谋杀之（755年）；其子哈比卜杀伊利亚斯（756年），据凯鲁万至瓦尔法朱马部攻取之并将其杀死'
                '（757年）。一家三位埃米尔，自主继承、战争并与哈里发决裂：世袭总督读法而有明确之独立（本案并入第三阶段收尾事项，S196 D1）。证据等级B（I4 v1.24）：无同时代'
                '记载；史料为9世纪之汇编（哈利法·伊本·哈亚特、伊本·阿卜杜勒·哈卡姆）及后世编年史。')],
    phases=[P(745, 757, 'Abd al-Rahman ibn Habib and his heirs', '阿卜杜勒-拉赫曼·伊本·哈比卜及其继承人',
              'From the seizure of Kairouan (745): confirmation by Marwan II, the break with the Abbasids, the murder of Abd al-Rahman (755) and the '
              'family war, until the Warfajuma took Kairouan (757).', '自夺取凯鲁万（745年）起：马尔万二世之承认，与阿拔斯王朝决裂，阿卜杜勒-拉赫曼遇害（755年）及'
              '家族之战，至瓦尔法朱马部攻取凯鲁万（757年）止。')],
    ratings={}, source=SRCM, reason_en='D5 a (S289): S284 C039 tested; independence declared against the Abbasids, three emirs of the house')
IBA = d.add_polity(
    fields=dict(name_en='Ibadi imamate of Tripolitania', name_zh='的黎波里塔尼亚伊巴德伊玛目国', region_id='reg.north_africa', present_day_codes='LBY;TUN',
                founder_en='Abu al-Khattab al-Ma\'afiri', founder_zh='阿布·哈塔卜·马阿菲里', evidence_tier='B', enwiki='Abu al-Khattab al-Ma\'afiri', wikidata='Q20410634'),
    spans=[dict(start=757, end=761, start_precision='', end_precision='', certainty=PR, source=SRCM,
                note_en=TAG[0] + 'The first Ibadi imamate of the Maghreb (S284 C038, S289 D6 a). Four Basra-trained missionaries, Ibn Rustam among them, '
                'proclaimed Abu al-Khattab Abd al-A\'la ibn al-Samh al-Ma\'afiri imam in the Jabal Nafusa (757); the Hawwara and Nafusa Ibadis took '
                'Tripoli (757) and Kairouan from the Warfajuma (758), where he installed Ibn Rustam as governor, and ruled from Barca to the Aurès. The '
                'Abbasid general Muhammad ibn al-Ash\'ath defeated and killed him at Tawargha (761) and retook Kairouan (Cliopatria "Kharijites", '
                '757–762). An elected imam with his own governors, army and revenue for about four years (I3). The later Ibadi risings of Abu Hatim '
                'al-Malzuzi (768–772) are in this note; the Rustamid imamate of Tahert (P00320) is a new state, not its continuation. Evidence tier B '
                '(I4 v1.24): no contemporary record; Ibadi siyar and the Arabic chronicles.',
                note_zh=TAG[1] + '马格里布第一个伊巴德派伊玛目国（S284 C038，S289 D6 a）。四名受教于巴士拉之宣教士（伊本·鲁斯塔姆在其中）于纳富萨山推阿布·哈塔卜·'
                '阿卜杜勒-阿拉·伊本·萨姆赫·马阿菲里为伊玛目（757年）；哈瓦拉与纳富萨之伊巴德派取的黎波里（757年），并自瓦尔法朱马部手中取凯鲁万（758年），以伊本·'
                '鲁斯塔姆为总督，统治自巴尔卡至奥雷斯之地。阿拔斯将军穆罕默德·伊本·阿什阿斯于塔瓦尔加击败并杀之（761年），收复凯鲁万（Cliopatria“Kharijites”，'
                '757—762年）。推选之伊玛目约四年间自有总督、军队与财政（I3）。其后阿布·哈提姆·马尔祖齐之伊巴德派起事（768—772年）见于本注；塔赫尔特之鲁斯塔姆伊玛目国'
                '（P00320）为新国家，非其延续。证据等级B（I4 v1.24）：无同时代记载；史料为伊巴德派传记与阿拉伯编年史。')],
    phases=[P(757, 761, 'Abu al-Khattab', '阿布·哈塔卜',
              'From the proclamation in the Jabal Nafusa (757): Tripoli and Kairouan taken, Ibn Rustam governor of Kairouan, until Tawargha (761).',
              '自纳富萨山之推举（757年）起：取的黎波里与凯鲁万，伊本·鲁斯塔姆任凯鲁万总督，至塔瓦尔加之战（761年）止。', short=WHOLE)],
    ratings={}, source=SRCM, reason_en='D6 a (S289): S284 C038 tested; an elected imam governing Tripolitania and Kairouan for four years')
SIJ = d.add_polity(
    fields=dict(name_en='Emirate of Sijilmasa', name_zh='西吉尔马萨埃米尔国', region_id='reg.north_africa', present_day_codes='MAR;DZA',
                founder_en='Isa ibn Mazid al-Aswad', founder_zh='伊萨·伊本·马齐德·阿斯瓦德', evidence_tier='B', enwiki='Midrarid dynasty', wikidata='Q4292856'),
    spans=[dict(start=757, end=976, start_precision=CI, end_precision='', certainty=DI, source=SRCO,
                note_en=TAG[0] + 'The Sufri, then Maliki emirate of the caravan city of Sijilmasa in the Tafilalt under the Midrarids (S284 C040, added). '
                'Sufri refugees founded the town after the Berber risings (757/758) and elected Isa ibn Mazid al-Aswad their leader; after 14 years they '
                'executed him and Abu al-Qasim Samgu ibn Wasul of the Miknasa took power (772). His sons Ilyas and al-Yasa followed, and al-Yasa\'s son '
                'Midrar al-Muntasir (823/824; Bosworth\'s start of the dynasty) gave the house its name (S289 D7 a: the state is counted from the '
                'town\'s first government, not from the house). The emirs levied the dues of the gold trade with Ghana and fought over the succession '
                '(867). The Fatimid Abu Abdallah took the town (909), and the Midrarids then ruled mostly as Fatimid vassals (Ph2 d) until Muhammad ibn '
                'Wasul adopted Maliki Sunnism, recognised Córdoba and took the caliphal title; Jawhar took Sijilmasa and captured him (958), and the house '
                'returned under Fatimid overlordship. Ends when Khazrun ibn Fulful of the Maghrawa, allied with Córdoba, killed the last Midrarid (976/977); '
                'the Maghrawa emirate there (976–1055) is tested in B7 with the Zenata emirates. Evidence tier B (I4 v1.24): no contemporary record of '
                'the emirs before the midpoint (866); the line is known from al-Bakri, Ibn Idhari and Ibn Khaldun, whose chronologies differ. Dates '
                'disputed.',
                note_zh=TAG[1] + '塔菲拉勒特商队城市西吉尔马萨在米德拉尔家族治下之苏夫里派、后为马利基派埃米尔国（S284 C040，新增）。苏夫里派难民于柏柏尔起事后建城'
                '（757/758年），推伊萨·伊本·马齐德·阿斯瓦德为首领；十四年后将其处死，米克纳萨部之阿布·卡西姆·萨姆古·伊本·瓦苏勒掌权（772年）。其子伊利亚斯与'
                '叶萨相继，叶萨之子米德拉尔·蒙塔西尔（823/824年；博斯沃思以此为王朝之始）使家族得名（S289 D7 a：国家自城市之首个政府起计，而非自家族起计）。诸埃米尔'
                '征收与加纳黄金贸易之税，并有继承之争（867年）。法蒂玛之阿布·阿卜杜拉取城（909年），此后米德拉尔家族多为法蒂玛之藩属（Ph2 d），至穆罕默德·伊本·瓦苏勒'
                '改宗马利基派逊尼派、承认科尔多瓦并自称哈里发；焦海尔取西吉尔马萨并俘之（958年），家族在法蒂玛宗主权下复归。以与科尔多瓦结盟之马格拉瓦部哈兹伦·伊本·'
                '弗卢勒杀末代米德拉尔（976/977年）终；其后马格拉瓦人之埃米尔国（976—1055年）与扎纳塔诸埃米尔国一并于B7检验。证据等级B（I4 v1.24）：中点（866年）以前'
                '无诸埃米尔之同时代记载；王系出自巴克里、伊本·伊扎里与伊本·赫勒敦，诸家年代不一。年代有争议。')],
    phases=[P(757, 772, 'Isa ibn Mazid', '伊萨·伊本·马齐德',
              'From the foundation of Sijilmasa and the election of its first leader (c. 757), until his execution and Samgu\'s accession (772).',
              '自西吉尔马萨建城及首任首领之推举（约757年）起，至其被处死与萨姆古即位（772年）止。'),
            P(772, 823, 'Samgu and his sons', '萨姆古及其诸子',
              'From Samgu ibn Wasul\'s accession (772; Ph2: a new ruling house): the Miknasa emirs, the caravan trade with Ghana, until Midrar\'s accession '
              '(823).', '自萨姆古·伊本·瓦苏勒即位（772年；Ph2：新统治家族）起：米克纳萨部之埃米尔，与加纳之商队贸易，至米德拉尔即位（823年）止。'),
            P(823, 909, 'Midrar and his successors', '米德拉尔及其继承者',
              'From Midrar al-Muntasir\'s accession (823): the succession war of his sons (867), the gold trade at its height, Ilyasa\' and the Mahdi\'s '
              'detention, until the Fatimid capture of Sijilmasa (909).', '自米德拉尔·蒙塔西尔即位（823年）起：其诸子之继承之战（867年），黄金贸易之鼎盛，伊利亚萨'
              '与马赫迪之羁押，至法蒂玛攻取西吉尔马萨（909年）止。'),
            P(909, 943, 'Under Fatimid overlordship', '法蒂玛宗主权下',
              'From the Fatimid conquest (909; Ph2: a dependency period): Wasul and Ahmad as Fatimid vassals, the Miknasa wars, until Muhammad ibn '
              'Wasul\'s accession (943).', '自法蒂玛征服（909年；Ph2：依附期）起：瓦苏勒与艾哈迈德为法蒂玛之藩属，米克纳萨之战，至穆罕默德·伊本·瓦苏勒即位（943年）止。'),
            P(943, 976, 'Muhammad ibn Wasul and the last Midrarids', '穆罕默德·伊本·瓦苏勒与末代米德拉尔家族',
              'From Muhammad ibn Wasul\'s accession (943; Ph2: the end of the dependency): the Maliki creed and the caliphal title, Jawhar\'s capture of '
              'the town (958), Samgu\'s and Abd Allah\'s reigns, until Khazrun\'s conquest (976).', '自穆罕默德·伊本·瓦苏勒即位（943年；Ph2：依附期结束）起：'
              '马利基派教义与哈里发称号，焦海尔攻取该城（958年），萨姆古与阿卜杜拉之统治，至哈兹伦之征服（976年）止。')],
    ratings={}, source=SRCO, reason_en='S284 C040 added; a house with its own succession, coins and wars at Sijilmasa for two centuries')
NEW = (KAH, DOR, HOD, FIH, IBA, SIJ)
ALL = (VAN, MRK, AUR, ALT, NEK, BAR, TLE, RUS, IDR, AGH) + NEW
SRC = {VAN: SRCV, MRK: SRCR, AUR: SRCR, ALT: SRCR, NEK: SRCN, BAR: SRCB, TLE: SRCM, RUS: SRCO, IDR: SRCO, AGH: SRCO,
       KAH: SRCK, DOR: SRCR, HOD: SRCR, FIH: SRCM, IBA: SRCM, SIJ: SRCO}

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[VAN] = d.rephase(VAN, [
    P(409, 429, 'The Hasding kingdom in Hispania', '西班牙之哈斯丁王国',
      'From the crossing of the Pyrenees (409): Gallaecia by lot (411), the Alans and Silings joined under Gunderic (418), the move to Baetica, the '
      'victory over Castinus (422) and the sack of Seville (425), until the crossing to Africa (429).', '自越比利牛斯山（409年）起：抽签得加利西亚（411年），'
      '阿兰人与西林人归附贡德里克（418年），南移贝提卡，击败卡斯提努斯（422年）与洗劫塞维利亚（425年），至渡海至非洲（429年）止。'),
    P(429, 439, 'The conquest of Africa', '征服非洲',
      'From the crossing to Africa (429; Ph3: a new territory): the siege of Hippo (430–431), the treaty of 435, until the capture of Carthage (439).',
      '自渡海至非洲（429年；Ph3：新领土）起：围攻希波（430—431年），435年条约，至攻取迦太基（439年）止。'),
    P(439, 477, 'Gaiseric at Carthage', '盖萨里克据迦太基',
      'From the capture of Carthage (439): the treaty of 442, the western islands, the sack of Rome (455), the defeat of the imperial armadas '
      '(460, 468) and the perpetual peace (474/476), until Gaiseric\'s death (477).', '自攻取迦太基（439年）起：442年条约，西地中海诸岛，洗劫罗马（455年），'
      '击败帝国舰队（460、468年）与永久和约（474/476年），至盖萨里克之死（477年）止。'),
    P(477, 523, 'Huneric to Thrasamund', '胡内里克至特拉萨蒙德',
      'From Huneric\'s accession (477): the persecution of 483–484, the loss of the Aurès and inland Mauretania to the Moors, the Ostrogothic '
      'alliance, until Thrasamund\'s death and the defeat by Cabaon (523).', '自胡内里克即位（477年）起：483—484年之迫害，奥雷斯与毛里塔尼亚内陆失于摩尔人，'
      '与东哥特结盟，至特拉萨蒙德之死与败于卡巴昂（523年）止。'),
    P(523, 534, 'Hilderic and Gelimer', '希尔德里克与盖利默',
      'From Hilderic\'s accession (523): toleration of the Nicenes, the defeat by Antalas (530) and Gelimer\'s coup, until Belisarius\' conquest (534).',
      '自希尔德里克即位（523年）起：宽容尼西亚派，败于安塔拉斯（530年）与盖利默之政变，至贝利撒留征服（534年）止。')],
    source=SRCV, reason='re-phased (§1a); the Hispanic years of D1 a')
PHS[MRK] = d.rephase(MRK, [
    P(508, 535, 'Masuna', '马苏纳',
      'From Masuna\'s inscription at Altava (508): the kingdom of the Moors and Romans with its prefects and procurators, the alliance with the '
      'Byzantines against the Vandals, until Mastigas (c. 535).', '自马苏纳之阿尔塔瓦铭文（508年）起：设有长官与财务官之摩尔人与罗马人王国，与拜占庭结盟对抗'
      '汪达尔人，至马斯提加斯（约535年）止。'),
    P(535, 578, 'Mastigas to Garmul', '马斯提加斯至加尔穆尔',
      'From Mastigas (c. 535): his rule of almost all Caesariensis with tribute and coins, refuge for Stotzas (541), Garmul\'s wars with the '
      'Byzantine generals (570–571), until his defeat and death (578).', '自马斯提加斯（约535年）起：其以贡赋与钱币统治凯撒利恩西斯几乎全境，收留斯托扎斯'
      '（541年），加尔穆尔与拜占庭将领之战（570—571年），至其战败身死（578年）止。')],
    source=SRCR, reason='re-phased (§1a)')
PHS[AUR] = d.rephase(AUR, [
    P(484, 539, 'Masties and Iaudas', '马斯提斯与伊奥达斯',
      'From the secession from the Vandals (c. 484): Masties as imperator at Arris, Iaudas\' raids into Numidia (535) and his alliance with Stotzas '
      '(537), until Solomon\'s conquest of the Aurès (539).', '自脱离汪达尔人（约484年）起：马斯提斯于阿里斯称皇帝，伊奥达斯袭掠努米底亚（535年）及其与'
      '斯托扎斯结盟（537年），至所罗门征服奥雷斯（539年）止。')],
    source=SRCR, reason='re-phased (§1a); the span to 539 (D2 a)')
PHS[ALT] = d.rephase(ALT, [
    P(683, 688, 'Kusaila at Kairouan', '库塞拉据凯鲁万',
      'From the victory at Vescera (683): Kairouan as capital and the rule of Byzacena and Ifriqiya, until Zuhayr ibn Qays\' victory at Mamma (688).',
      '自维斯凯拉之胜（683年）起：以凯鲁万为都，统治拜扎凯纳与伊夫里基亚，至祖海尔·伊本·盖斯于马马之胜（688年）止。', short=WHOLE)],
    source=SRCR, reason='re-phased (§1a); the span of D3 a')
PHS[NEK] = d.rephase(NEK, [
    P(710, 760, 'Salih ibn Mansur at Temsamane', '萨利赫·伊本·曼苏尔居特姆萨马内',
      'From the caliph\'s grant (710): the conversion of the Rif tribes, Salih\'s deposition and recall, the Berber Revolt, until the foundation of '
      'Nekor (760).', '自哈里发之封授（710年）起：里夫诸部改宗，萨利赫被废又复位，柏柏尔起义，至建内科尔城（760年）止。'),
    P(760, 859, 'Nekor under Sa\'id I and Salih II', '赛义德一世与萨利赫二世治下之内科尔',
      'From the foundation of Nekor (760): the Ghomara revolt, Salih II\'s wars with his brothers, the Rif ports and their trade, until the Viking '
      'sack (859).', '自建内科尔城（760年）起：戈马拉部起事，萨利赫二世与其兄弟之战，里夫诸港及其贸易，至维京人洗劫（859年）止。'),
    P(859, 917, 'From the Viking sack to the Fatimids', '自维京人洗劫至法蒂玛',
      'From the Viking sack (859; Ph3): Sa\'id II\'s reign and the revolts of his kin, until his death at the hands of Masala ibn Habus (916–917).',
      '自维京人洗劫（859年；Ph3）起：赛义德二世之统治与其亲族之起事，至其死于马萨拉·伊本·哈布斯之手（916—917年）止。'),
    P(917, 1015, 'Between Córdoba and the Fatimids', '介于科尔多瓦与法蒂玛之间',
      'From Salih III\'s return (917): allegiance to the Umayyads of Córdoba, the destruction by Musa ibn Abi\'l-Afiya (929) and the Fatimid governor '
      '(935–936), Jurthum\'s Maliki reign, until the Azdaja conquest (c. 1015).', '自萨利赫三世归来（917年）起：效忠科尔多瓦倭马亚，穆萨·伊本·阿比·阿菲亚'
      '毁城（929年）与法蒂玛总督（935—936年），朱尔图姆之马利基派统治，至阿兹达贾部之征服（约1015年）止。')],
    source=SRCN, reason='re-phased (§1a)')
PHS[BAR] = d.rephase(BAR, [
    P(744, 842, 'Salih ibn Tarif and Ilyas', '萨利赫·伊本·塔里夫与伊利亚斯',
      'From Salih\'s proclamation (744): the new religion among the Tamesna tribes, Salih\'s departure and Ilyas\' long reign professing Islam in '
      'public, until Yunus\' accession (842).', '自萨利赫自称先知（744年）起：新宗教行于塔姆斯纳诸部，萨利赫离去，伊利亚斯长期在位而公开奉伊斯兰教，至尤努斯'
      '即位（842年）止。'),
    P(842, 961, 'Yunus to Abu al-Ansar', '尤努斯至阿布·安萨尔',
      'From Yunus\' accession (842; Ph3: the religion made official): the war on unbelievers, Abu Ghufayl and Abu al-Ansar, until Abu Mansur Isa\'s '
      'accession (961).', '自尤努斯即位（842年；Ph3：定其教为官方宗教）起：讨伐不信者之战，阿布·古法伊勒与阿布·安萨尔，至阿布·曼苏尔·伊萨即位（961年）止。'),
    P(961, 1058, 'Abu Mansur Isa to the Almoravids', '阿布·曼苏尔·伊萨至穆拉比特人',
      'From Abu Mansur Isa\'s accession (961): Zammur\'s embassy to Córdoba, the war with the Banu Ifran (1029), until the Almoravid war and Ibn '
      'Yasin\'s death (1058).', '自阿布·曼苏尔·伊萨即位（961年）起：扎穆尔出使科尔多瓦，与伊夫兰部之战（1029年），至穆拉比特之战与伊本·亚辛之死（1058年）止。')],
    source=SRCB, reason='re-phased (§1a)')
PHS[TLE] = d.rephase(TLE, [
    P(765, 789, 'Abu Qurra', '阿布·古拉',
      'From Abu Qurra\'s proclamation (c. 765): the Sufri host against the Abbasid governors at Tobna and Kairouan (771–772), the return to Tlemcen, '
      'until the Maghrawa and Idris I took the town (c. 788–789).', '自阿布·古拉称哈里发（约765年）起：苏夫里军进攻托布纳与凯鲁万之阿拔斯总督（771—772年），'
      '退回特莱姆森，至马格拉瓦部与伊德里斯一世取城（约788—789年）止。')],
    source=SRCM, reason='re-phased (§1a); the span re-dated')
PHS[RUS] = d.rephase(RUS, [
    P(777, 823, 'Ibn Rustam and Abd al-Wahhab', '伊本·鲁斯塔姆与阿卜杜勒-瓦哈卜',
      'From Ibn Rustam\'s election as imam (777): Tahert as the centre of the Maghrebi Ibadis, Abd al-Wahhab\'s war on Tripoli and peace with the '
      'Aghlabids (812), until Aflah\'s accession (823).', '自伊本·鲁斯塔姆被推为伊玛目（777年）起：塔赫尔特为马格里布伊巴德派之中心，阿卜杜勒-瓦哈卜进攻的黎波里'
      '并与阿格拉布王朝议和（812年），至阿弗拉赫即位（823年）止。'),
    P(823, 872, 'Aflah', '阿弗拉赫',
      'From Aflah\'s accession (823): the "Iraq of the Maghrib", Cordoban alliance and the caravan trade, until his death (872).',
      '自阿弗拉赫即位（823年）起：“马格里布之伊拉克”，与科尔多瓦结盟及商队贸易，至其去世（872年）止。'),
    P(872, 909, 'The later imams', '后期诸伊玛目',
      'From Abu Bakr\'s accession (872): the disputed successions and the schisms with the Nafusa, until the Fatimid capture of Tahert (909).',
      '自阿布·巴克尔即位（872年）起：继承之争与纳富萨之分裂，至法蒂玛攻取塔赫尔特（909年）止。')],
    source=SRCO, reason='re-phased (§1a)')
PHS[IDR] = d.rephase(IDR, [
    P(788, 803, 'Idris I and the regency', '伊德里斯一世与摄政',
      'From Idris I\'s recognition at Walila (788): the conquest of Tlemcen, his murder (791), Rashid\'s regency for the posthumous Idris II, until '
      'Idris II\'s proclamation (803).', '自伊德里斯一世于瓦利拉受推戴（788年）起：征服特莱姆森，其遇害（791年），拉希德为遗腹子伊德里斯二世摄政，至伊德里斯二世'
      '即位（803年）止。'),
    P(803, 828, 'Idris II', '伊德里斯二世',
      'From Idris II\'s proclamation (803): the foundation of Fez as capital (809), Andalusi and Ifriqiyan settlers, until his death (828).',
      '自伊德里斯二世即位（803年）起：以非斯为都（809年），安达卢斯与伊夫里基亚移民，至其去世（828年）止。'),
    P(828, 917, 'The divided realm', '分封之国',
      'From the division of the towns among Muhammad\'s brothers (828): the Qarawiyyin (859), the rivalry of the branches at Fez, until the Fatimid '
      'subjection (917).', '自穆罕默德分诸城予其兄弟（828年）起：卡鲁因清真寺（859年），各支于非斯之争，至法蒂玛之征服（917年）止。'),
    P(917, 938, 'Under Fatimid overlordship', '法蒂玛宗主权下',
      'From Masala ibn Habus\' campaign (917; Ph2: a dependency period): Yahya IV as a tributary, Musa ibn Abi\'l-Afiya\'s rule, al-Hasan al-Hajjam\'s '
      'revolt (925–927) and the retreat to the Rif, until al-Qasim Gannun (938).', '自马萨拉·伊本·哈布斯之役（917年；Ph2：依附期）起：叶海亚四世纳贡，穆萨·'
      '伊本·阿比·阿菲亚之统治，哈桑·哈贾姆起事（925—927年）与退入里夫，至卡西姆·甘农（938年）止。'),
    P(938, 974, 'The Idrisids of the Rif', '里夫之伊德里斯家族',
      'From al-Qasim Gannun\'s accession at Hajar an-Nasr (938; Ph2: the end of the dependency): the western Rif and Asilah between Córdoba and the '
      'Fatimids, until al-Hasan\'s surrender to Córdoba (974).', '自卡西姆·甘农于哈贾尔纳斯尔即位（938年；Ph2：依附期结束）起：里夫西部与艾西拉介于科尔多瓦与'
      '法蒂玛之间，至哈桑降于科尔多瓦（974年）止。')],
    source=SRCO, reason='re-phased (§1a)')
PHS[AGH] = d.rephase(AGH, [
    P(800, 827, 'Ibrahim I to Ziyadat Allah I', '易卜拉欣一世至兹亚达特·安拉一世',
      'From Harun al-Rashid\'s grant (800): the palace city of al-Abbasiyya, the revolts of the Arab jund (to 826), until the invasion of Sicily (827).',
      '自哈伦·拉希德之封授（800年）起：阿拔斯亚宫城，阿拉伯驻军之叛乱（至826年），至入侵西西里（827年）止。'),
    P(827, 875, 'The conquest of Sicily', '征服西西里',
      'From the landing at Mazara (827; Ph3): Palermo (831), the Great Mosque of Kairouan rebuilt, raids on Italy, Malta (870), until Ibrahim II\'s '
      'accession (875).', '自登陆马扎拉（827年；Ph3）起：取巴勒莫（831年），重建凯鲁万大清真寺，袭掠意大利，取马耳他（870年），至易卜拉欣二世即位（875年）止。'),
    P(875, 909, 'Ibrahim II and the end of the emirate', '易卜拉欣二世与埃米尔国之终',
      'From Ibrahim II\'s accession (875): Raqqada, Syracuse (878) and Taormina (902), the Kutama rising of the Fatimid da\'i, until the fall of '
      'Raqqada (909).', '自易卜拉欣二世即位（875年）起：拉卡达，取叙拉古（878年）与陶尔米纳（902年），法蒂玛宣教士所领库塔马部之起事，至拉卡达陷落（909年）止。')],
    source=SRCO, reason='re-phased (§1a)')
for p_ in NEW:
    PHS[p_] = [x['phase_id'] for x in sorted(d.phases(p_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def R(pid_, rid, name, zh, s, e, cert, lst, ind, x=('', ''), title=KG, alt=None, role='monarch', sp=None, ep=None, src=None):
    """rid None = add; e None = floruit row (end unknown). lst, ind, x: (en, zh) pairs for the enwiki list, the independent list, a remark."""
    global N_SET, N_ADD
    nen = f'enwiki: {lst[0]}; {ind[0]}' + (f'. {x[0]}' if x[0] else '')
    nzh = f'英文维基：{lst[1]}；{ind[1]}' + (f'。{x[1]}' if x[1] else '')
    if e is None:
        sp_, ep_, e_ = (sp or 'floruit'), (ep or 'unknown'), ''
    else:
        sp_, ep_, e_ = (sp if sp is not None else CI), (ep if ep is not None else CI), str(e)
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
def DEL(rid, reason):
    global N_DEL
    d.delete_ruler(rid, reason=reason, source=W); N_DEL += 1
EX = ''
HF = lambda en, zh: (f'History Files: {en}', f'History Files：{zh}')
BW = lambda en, zh: (f'Bosworth: {en}', f'博斯沃思：{zh}')
NI = ('no independent list found (Procopius and Corippus through the articles)', '未见独立列表（经条目转引普罗科匹厄斯与科里普斯）')
NN = ('no independent list found (the chronicles\' dates conflict)', '未见独立列表（诸编年史年代互异）')

# --- the Vandals: 6 legacy rows checked, 1 added
assert len(d.rulers(VAN)) == 6
for rid, nm, zh, s, e, cert, le, lzh, ie, izh, xe, xz, sp, ep in [
        (None, 'Gunderic', '贡德里克', 409, 428, C, 'king of the Hasding Vandals 407–418, of the Vandals and Alans 418–428', '407—418年为哈斯丁汪达尔人之王，418—428年为汪达尔人与阿兰人之王',
         '406–409 Asding king, 409–428 supreme Vandal king in Iberia', '406—409年为阿斯丁王，409—428年为伊比利亚汪达尔人之最高王', 'Row from the crossing into Hispania (October 409), the start of the span (D1 a)', '自进入西班牙（409年10月）即区间起点起计（D1 a）', EX, EX),
        ('R004142', 'Gaiseric', '盖萨里克', 428, 477, C, '428–477 (died 25 January 477; legacy start 435)', '428—477年（477年1月25日卒；旧数据起年作435年）', '428–477', '428—477年', 'Elected after Gunderic\'s death (428)', '贡德里克卒后被推立（428年）', EX, EX),
        ('R004143', 'Huneric', '胡内里克', 477, 484, C, '477–484', '477—484年', '477–484', '477—484年', '', '', EX, EX),
        ('R004144', 'Gunthamund', '贡塔蒙德', 484, 496, C, '484–496', '484—496年', '484–496', '484—496年', '', '', EX, EX),
        ('R004145', 'Thrasamund', '特拉萨蒙德', 496, 523, C, '496–523', '496—523年', '496–523', '496—523年', '', '', EX, EX),
        ('R004146', 'Hilderic', '希尔德里克', 523, 530, C, '523–530', '523—530年', '523–530', '523—530年', 'Deposed by Gelimer (530)', '为盖利默所废（530年）', EX, EX),
        ('R004147', 'Gelimer', '盖利默', 530, 534, C, '530–534', '530—534年', '530–534', '530—534年', 'Surrendered to Belisarius (March 534)', '降于贝利撒留（534年3月）', EX, EX)]:
    R(VAN, rid, nm, zh, s, e, cert, (le, lzh), HF(ie, izh), x=(xe, xz), sp=sp, ep=ep)

# --- the Mauro-Roman Kingdom: 4 legacy rows checked, 1 deleted
assert len(d.rulers(MRK)) == 4
R(MRK, 'R004292', 'Masuna', '马苏纳', 508, 535, PR, ('c. 508 (the Altava inscription); article fl. c. 508–535', '约508年（阿尔塔瓦铭文）；条目作约508—535年在世'), NI,
  x=('Identified by many with Procopius\' Massonas, ally of Solomon in 535; Camps treats them as two men', '多人以之为普罗科匹厄斯所记535年所罗门之盟友马索纳斯；坎普斯以为二人'),
  alt=('Massonas', '马索纳斯'), sp='floruit', ep=CI)
R(MRK, 'R004293', 'Mastigas', '马斯提加斯', 535, 541, PR, ('c. 541 in the list; article fl. 535–541', '列表作约541年；条目作535—541年在世'), NI,
  x=('Procopius\' Mastinas; coins with his monogram; his later years unrecorded', '即普罗科匹厄斯之马斯提纳斯；有其花押之钱币；晚年无记载'), alt=('Mastinas', '马斯提纳斯'), sp='floruit', ep='floruit')
DEL('R004294', 'No king "John" (545–546) is in the enwiki list or its sources; the name came from an earlier infobox (perhaps the rebel John, '
    'Stotzas\' successor among the mutineers, who was not a king of the Moors)')
R(MRK, 'R004295', 'Garmul', '加尔穆尔', 570, 578, PR, ('c. 570–578', '约570—578年'), ('John of Biclar (through the article): killed three generals 570–571; defeated and killed by Gennadius 577–578', '比克拉之约翰（经条目）：570—571年杀三将；577—578年为盖纳迪乌斯所败杀'),
  alt=('Garmules', '加尔穆莱斯'), sp=CI, ep=EX)

# --- the Aurès: 3 legacy rows, 2 checked, 1 moved to the Kahina (D2 a)
assert len(d.rulers(AUR)) == 3
R(AUR, 'R004358', 'Masties', '马斯提斯', 484, 516, DI, ('c. 484 – c. 516 (article: dux from c. 426, died 494 or 516)', '约484—约516年（条目：约426年起任统领，卒于494或516年）'), NI,
  x=('Epitaph at Arris: dux 67 years, imperator 10 years; Morizot identifies him with Mastigas', '阿里斯墓志：统领67年，皇帝10年；莫里佐以之为马斯提加斯'), title='title.king', sp=CI, ep=CI)
R(AUR, 'R004359', 'Iaudas', '伊奥达斯', 516, 539, PR, ('c. 516–539 (legacy end 548)', '约516—539年（旧数据止年作548年）'), ('Procopius (through the article): raided Numidia 535, fled to Mauretania after Solomon\'s campaign of 539', '普罗科匹厄斯（经条目）：535年袭掠努米底亚，539年所罗门之役后逃往毛里塔尼亚'),
  x=('Returned with the rebels 545–548 and later served as a federate (span note)', '545—548年随叛军复出，后为同盟军效力（见区间注）'), alt=('Iabdas', '伊亚布达斯'), sp=CI, ep=EX)
d.move_rulers(['R004360'], KAH, reason='D2 a (S289): the Kahina is a polity of her own, not a ruler of Masties\' kingdom', source=SRCK)
R(KAH, 'R004360', 'Dihya', '迪赫娅', 690, 703, DI, ('c. 668–703 in the Aurès list ("said to have ruled 35 years"); the article: ruled Ifriqiya 698–703', '奥雷斯列表作约668—703年（“据称在位35年”）；条目：698—703年统治伊夫里基亚'),
  ('Britannica: led the Jarawa against Hassan (from 693), defeated in 698; Encyclopaedia Judaica: died 698 or 702', '大英百科：率贾拉瓦部抵抗哈桑（693年起），698年战败；犹太百科：卒于698或702年'),
  x=('Row from about 690, after Kusaila\'s death', '自库塞拉死后约690年起计'), title=QU, alt=('al-Kahina', '卡希娜'), sp=CI, ep=CI)

# --- Altava (Kusaila): 2 legacy rows, 1 checked, 1 deleted
assert len(d.rulers(ALT)) == 2
DEL('R004766', '"Sekerdid the Roman" (670s?) rests on one late mention and falls in the years recorded i4 before Kusaila (S289 D3 a)')
R(ALT, 'R004767', 'Kusaila', '库塞拉', 683, 688, PR, ('680–690 in the Altava list; the Kusaila article: Vescera 683, killed at Mamma 688', '阿尔塔瓦列表作680—690年；库塞拉条目：683年维斯凯拉之战，688年死于马马'),
  ('Worldhistory and Britannica extracts: killed 686 or 688; Universalis: Carthage taken by Hassan after his death', 'Worldhistory与大英百科摘录：死于686或688年；Universalis：其死后哈桑取迦太基'),
  x=('Ruler from the victory over Uqba (683); his earlier years as chief of the Awraba are not counted', '自战胜乌克巴（683年）起计；其此前为阿乌拉巴首领之年代不计'), alt=('Aksil; Caecilius', '阿克西勒；凯基利乌斯'), sp=EX, ep=EX)

# --- the Dorsale and Hodna (D4 a): 3 rows
R(DOR, None, 'Guenfan', '古恩凡', 510, None, PR, ('Kingdom of the Dorsale: established c. 510 by Guenfan', '多尔萨勒王国：约510年由古恩凡建立'), ('Corippus (through "Antalas"): father of Antalas', '科里普斯（经“安塔拉斯”条）：安塔拉斯之父'), sp=CI)
R(DOR, None, 'Antalas', '安塔拉斯', 530, 548, PR, ('leader of the Berbers of Byzacena by 530; ally 534–543; rebel 544–548', '530年已为拜扎凯纳柏柏尔人首领；534—543年为盟友；544—548年起事'),
  ('Procopius and Corippus (through the article): victory over Hilderic\'s army 530, Cillium 544, Thacia 545, defeated 548', '普罗科匹厄斯与科里普斯（经条目）：530年胜希尔德里克之军，544年锡利乌姆，545年塔基亚，548年战败'),
  x=('Died after 548', '卒于548年之后'), sp='floruit', ep='floruit')
R(HOD, None, 'Ortaias', '奥尔塔亚斯', 535, 539, PR, ('Kingdom of Hodna: led by Ortaias in the 6th century; absorbed c. 539', '霍德纳王国：6世纪由奥尔塔亚斯统领；约539年被并'),
  ('Procopius (through "Mauro-Roman Kingdom" and "Iaudas"): 535 with Solomon, 537 with Iaudas and Stotzas', '普罗科匹厄斯（经“毛里-罗马王国”与“伊奥达斯”条）：535年随所罗门，537年随伊奥达斯与斯托扎斯'),
  x=('Laporte, "Ortaïas, chef Maure du Hodna" (Encyclopédie berbère)', '拉波特《奥尔塔亚斯，霍德纳之摩尔首领》（《柏柏尔百科》）'), sp='floruit', ep=CI)

# --- the Emirate of Nekor: 8 legacy rows checked, 4 added (enwiki revision 1106404947, after Ibn Khaldun)
assert len(d.rulers(NEK)) == 8
for rid, nm, zh, s, e, cert, le, lzh, xe, xz, alt, sp, ep in [
        ('R005468', 'Salih I ibn Mansur', '萨利赫一世·伊本·曼苏尔', 710, 749, PR, '710–749', '710—749年', 'Deposed by the Berbers for Dawud al-Rundi and recalled', '曾为柏柏尔人所废而立达乌德·伦迪，后复位', ('al-Abd al-Salih', '阿卜杜·萨利赫'), CI, CI),
        ('R005469', 'al-Mu\'tasim ibn Salih', '穆阿台西姆·伊本·萨利赫', 749, None, DI, '749–?', '749年—？', 'Said to have been very pious', '据称极虔诚', None, CI, 'unknown'),
        ('R005470', 'Idris I ibn Salih', '伊德里斯一世·伊本·萨利赫', 755, 760, DI, '?–760 (legacy 760–760)', '？—760年（旧数据作760—760年）', 'Start unknown; the row opens about 755', '起年不详；本行约自755年起', None, 'floruit', CI),
        ('R005471', 'Sa\'id I ibn Idris', '赛义德一世·伊本·伊德里斯', 760, 803, PR, '760–803 (founded Nekor; ruled 37 years)', '760—803年（建内科尔城；在位37年）', '', '', None, CI, CI),
        ('R005472', 'Salih II ibn Sa\'id', '萨利赫二世·伊本·赛义德', 803, 864, PR, '803–864 (28 years in al-Bakri)', '803—864年（巴克里作28年）', 'The reign lengths conflict with the dates', '在位年数与年代相抵触', None, CI, CI),
        ('R005473', 'Sa\'id II ibn Salih', '赛义德二世·伊本·萨利赫', 864, 916, PR, '864–916 (legacy end 916)', '864—916年（旧数据止年作916年）', 'Killed by the Fatimid general Masala ibn Habus', '为法蒂玛将军马萨拉·伊本·哈布斯所杀', None, CI, CI),
        ('R005474', 'Salih III ibn Sa\'id', '萨利赫三世·伊本·赛义德', 917, 927, PR, '917–927', '917—927年', 'Returned from Málaga; acknowledged the Umayyad caliph', '自马拉加归来；承认倭马亚哈里发', None, CI, CI),
        (None, 'Abd al-Badi\' ibn Salih', '阿卜杜勒-巴迪·伊本·萨利赫', 927, 929, DI, '927–929 (al-Mu\'ayyad)', '927—929年（穆阿亚德）', 'Killed by Musa ibn Abi\'l-Afiya, who destroyed Nekor', '为穆萨·伊本·阿比·阿菲亚所杀，内科尔被毁', ('al-Mu\'ayyad', '穆阿亚德'), CI, CI),
        (None, 'Abu Ayyub Isma\'il ibn Abd al-Malik', '阿布·艾尤卜·伊斯玛仪·伊本·阿卜杜勒-马利克', 930, 935, DI, '930?–935', '930？—935年', 'Rebuilt Nekor; killed by the Fatimid general Sandal', '重建内科尔；为法蒂玛将军桑达勒所杀', None, CI, CI),
        (None, 'Musa ibn Rumi', '穆萨·伊本·鲁米', 936, 940, DI, '936?–940', '936？—940年', 'Killed the Kutama governor Marmazu; exiled by his kinsman', '杀库塔马部总督马尔马祖；为其族人所逐', None, CI, CI),
        (None, 'Abd al-Sami\' ibn Jurthum', '阿卜杜勒-萨米·伊本·朱尔图姆', 940, 947, DI, '940–947', '940—947年', 'Killed by his people', '为其民所杀', None, CI, CI),
        ('R005475', 'Jurthum ibn Ahmad', '朱尔图姆·伊本·艾哈迈德', 947, 970, PR, '947–970', '947—970年', 'Called from Málaga; adopted the Maliki school', '自马拉加迎立；采用马利基派', None, CI, CI)]:
    R(NEK, rid, nm, zh, s, e, cert, (le, lzh), NN, x=(xe, xz), title=EM, alt=alt, sp=sp, ep=ep)

# --- the Barghawata: 7 legacy rows checked, 1 added
assert len(d.rulers(BAR)) == 7
for rid, nm, zh, s, e, cert, le, lzh, ie, izh, xe, xz, sp, ep in [
        ('R005636', 'Tarif al-Matghari', '塔里夫·马特加里', 744, None, DI, '744 (leader of the tribes in Tamesna)', '744年（塔姆斯纳诸部之首领）', 'not listed', '未列', 'Al-Bakri: chosen leader in 740; father of Salih', '巴克里：740年被推为首领；萨利赫之父', 'floruit', 'unknown'),
        ('R005637', 'Salih ibn Tarif', '萨利赫·伊本·塔里夫', 744, 792, DI, '744–? (left at 47, promising to return; legacy 744–744)', '744年—？（47岁离去，许诺归来；旧数据作744—744年）', 'not listed', '未列', 'Ended at Ilyas\' accession (792); proclaimed himself prophet', '止于伊利亚斯即位（792年）；自称先知', CI, CI),
        ('R005638', 'Ilyas ibn Salih', '伊利亚斯·伊本·萨利赫', 792, 842, PR, '792–842 (died in the 50th year of his reign)', '792—842年（在位第50年卒）', 'not listed', '未列', '', '', CI, CI),
        ('R005639', 'Yunus ibn Ilyas', '尤努斯·伊本·伊利亚斯', 842, 888, PR, '842–888 (44 years)', '842—888年（44年）', 'not listed', '未列', 'Made Salih\'s religion official', '定萨利赫之教为官方宗教', CI, CI),
        ('R005640', 'Abu Ghufayl Muhammad', '阿布·古法伊勒·穆罕默德', 888, 917, PR, '888–917 (29 years; 913 in the summary)', '888—917年（29年；概述作913年）', '885–913', '885—913年', '', '', CI, CI),
        ('R005641', 'Abu al-Ansar Abdallah', '阿布·安萨尔·阿卜杜拉', 917, 961, PR, '917–961 (44 years)', '917—961年（44年）', 'not listed', '未列', 'Buried at Ameslakht', '葬于阿梅斯拉赫特', CI, CI),
        ('R005642', 'Abu Mansur Isa', '阿布·曼苏尔·伊萨', 961, None, PR, '961–? (22 at his accession; legacy 961–961)', '961年—？（即位时22岁；旧数据作961—961年）', 'not listed', '未列', 'Sent Zammur\'s embassy to Córdoba', '遣扎穆尔出使科尔多瓦', CI, 'unknown'),
        (None, 'Abu Hafs Abdallah', '阿布·哈夫斯·阿卜杜拉', 1058, 1058, DI, '?–1058, last ruler, a descendant of Abu Mansur Isa', '？—1058年，末代统治者，阿布·曼苏尔·伊萨之后裔', 'not listed', '未列', 'Ruled against the Almoravids; start unknown', '抵抗穆拉比特人；起年不详', 'floruit', CI)]:
    R(BAR, rid, nm, zh, s, e, cert, (le, lzh), (f'Britannica: {ie}', f'大英百科：{izh}'), x=(xe, xz), sp=sp, ep=ep)

# --- Tlemcen: 1 legacy row checked
assert len(d.rulers(TLE)) == 1
R(TLE, 'R005887', 'Abu Qurra', '阿布·古拉', 765, 789, DI, ('proclaimed caliph 765; Sufri kingdom; Tlemcen taken c. 788 by the Maghrawa (legacy 757–790)', '765年称哈里发；苏夫里王国；约788年特莱姆森为马格拉瓦部所取（旧数据作757—790年）'),
  ('not in Bosworth (no list for the Sufri state)', '博斯沃思未列（苏夫里国家无列表）'), title='title.caliph', sp=CI, ep=CI)

# --- the Rustamids: 9 legacy rows checked
assert len(d.rulers(RUS)) == 9
for rid, nm, zh, s, e, cert, le, lzh, ie, izh, xe, xz in [
        ('R005919', 'Abd al-Rahman ibn Rustam', '阿卜杜勒-拉赫曼·伊本·鲁斯塔姆', 777, 788, C, '776/777–788', '776/777—788年', '778–788 (founded Tahert 761)', '778—788年（761年建塔赫尔特）', '', ''),
        ('R005920', 'Abd al-Wahhab ibn Abd al-Rahman', '阿卜杜勒-瓦哈卜·伊本·阿卜杜勒-拉赫曼', 788, 823, C, '788–824 (legacy end 824)', '788—824年（旧数据止年作824年）', '788–824 (208 AH)', '788—824年（伊斯兰历208年）', 'End set to 823 where Aflah\'s row begins (208 AH = 823/824)', '止年定于823年，与阿弗拉赫衔接（伊斯兰历208年=823/824年）'),
        ('R005921', 'Aflah ibn Abd al-Wahhab', '阿弗拉赫·伊本·阿卜杜勒-瓦哈卜', 823, 872, C, '824–872', '824—872年', '824–872', '824—872年', '', ''),
        ('R005922', 'Abu Bakr ibn Aflah', '阿布·巴克尔·伊本·阿弗拉赫', 872, 874, C, '872–874', '872—874年', '872–874', '872—874年', '', ''),
        ('R005923', 'Muhammad Abu al-Yaqzan ibn Aflah', '穆罕默德·阿布·亚克赞·伊本·阿弗拉赫', 874, 894, C, '874–894', '874—894年', '874–894', '874—894年', '', ''),
        ('R005924', 'Yusuf Abu Hatim ibn Muhammad', '优素福·阿布·哈提姆·伊本·穆罕默德', 894, 895, C, '894–895 (first reign)', '894—895年（第一次在位）', '894–895', '894—895年', '', ''),
        ('R005925', 'Ya\'qub ibn Aflah', '雅库布·伊本·阿弗拉赫', 895, 899, C, '895–899', '895—899年', '895–899 (first reign; a second reign before 907)', '895—899年（第一次在位；907年前另有第二次在位）', '', ''),
        ('R005926', 'Yusuf Abu Hatim ibn Muhammad', '优素福·阿布·哈提姆·伊本·穆罕默德', 899, 906, PR, '899–906 (second reign)', '899—906年（第二次在位）', '899–? (second reign)', '899年—？（第二次在位）', 'Bosworth puts Ya\'qub\'s second reign before Yaqzan', '博斯沃思于雅克赞之前另列雅库布之第二次在位'),
        ('R005927', 'Yaqzan ibn Muhammad', '亚克赞·伊本·穆罕默德', 906, 909, PR, '906–909', '906—909年', '907–909', '907—909年', 'Killed by the Fatimids at Tahert', '于塔赫尔特为法蒂玛所杀')]:
    R(RUS, rid, nm, zh, s, e, cert, (le, lzh), BW(ie, izh), x=(xe, xz), title=IM, sp=EX, ep=EX)

# --- the Idrisids: 13 legacy rows checked, 1 added (the regent)
assert len(d.rulers(IDR)) == 13
for rid, nm, zh, s, e, cert, le, lzh, ie, izh, xe, xz, ti, role, sp, ep in [
        ('R005970', 'Idris I', '伊德里斯一世', 788, 791, C, '788–791', '788—791年', '789–791', '789—791年', 'Poisoned by an Abbasid agent', '为阿拔斯密使毒杀', IM, 'monarch', EX, EX),
        (None, 'Rashid', '拉希德', 791, 801, PR, 'regent for the posthumous Idris II, 791–801 (killed by the Abbasids)', '为遗腹子伊德里斯二世摄政，791—801年（为阿拔斯所杀）', 'a regency from 791 (no name)', '791年起摄政（未具名）', 'Idris I\'s freedman, regent on behalf of the Awraba; the regency of 801–803 (Abu Khalid) is in the note', '伊德里斯一世之释奴，代阿乌拉巴部摄政；801—803年之摄政（阿布·哈利德）见于注', RG, 'regent', EX, EX),
        ('R005971', 'Idris II', '伊德里斯二世', 803, 828, C, '791–828 (proclaimed 802/803)', '791—828年（802/803年即位）', '803–828', '803—828年', 'Row from his proclamation', '自即位起计', IM, 'monarch', EX, EX),
        ('R005972', 'Muhammad ibn Idris', '穆罕默德·伊本·伊德里斯', 828, 836, C, '828–836', '828—836年', '828–836', '828—836年', 'Divided the towns among his brothers', '分诸城予其兄弟', EM, 'monarch', EX, EX),
        ('R005973', 'Ali ibn Muhammad', '阿里·伊本·穆罕默德', 836, 849, C, '836–849', '836—849年', '836–849', '836—849年', '', '', EM, 'monarch', EX, EX),
        ('R005974', 'Yahya I ibn Muhammad', '叶海亚一世·伊本·穆罕默德', 849, 863, C, '849–863', '849—863年', '849–863', '849—863年', '', '', EM, 'monarch', EX, EX),
        ('R005975', 'Yahya II ibn Yahya', '叶海亚二世·伊本·叶海亚', 863, 866, C, '863–866', '863—866年', '863–866', '863—866年', '', '', EM, 'monarch', EX, EX),
        ('R005976', 'Ali ibn Umar', '阿里·伊本·欧麦尔', 866, None, PR, '866–? (legacy 866–866)', '866年—？（旧数据作866—866年）', '866–?', '866年—？', '', '', EM, 'monarch', EX, 'unknown'),
        ('R005977', 'Yahya III ibn al-Qasim', '叶海亚三世·伊本·卡西姆', 905, 905, PR, '?–905 (legacy 905–905)', '？—905年（旧数据作905—905年）', '?–905', '？—905年', 'Start unknown', '起年不详', EM, 'monarch', 'floruit', EX),
        ('R005978', 'Yahya IV ibn Idris', '叶海亚四世·伊本·伊德里斯', 905, 919, PR, '905–919 or 921 (legacy end 922)', '905—919或921年（旧数据止年作922年）', '905–919 (deposed; Fatimid tributary from 917)', '905—919年（被废；917年起向法蒂玛纳贡）', '', '', EM, 'monarch', EX, CI),
        ('R005979', 'al-Hasan al-Hajjam', '哈桑·哈贾姆', 925, 927, C, '925–927', '925—927年', '925–927', '925—927年', '', '', EM, 'monarch', EX, EX),
        ('R005980', 'al-Qasim Gannun', '卡西姆·甘农', 938, 948, C, '938–948 (legacy 937–949)', '938—948年（旧数据作937—949年）', '938–948 (at Hajar an-Nasr)', '938—948年（居哈贾尔纳斯尔）', '', '', EM, 'monarch', EX, EX),
        ('R005981', 'Ahmad Abu\'l-Aysh ibn al-Qasim', '艾哈迈德·阿布·阿伊什·伊本·卡西姆', 948, 954, C, '948–954', '948—954年', '948–954 (at Asilah)', '948—954年（居艾西拉）', '', '', EM, 'monarch', EX, EX),
        ('R005982', 'al-Hasan ibn al-Qasim Gannun', '哈桑·伊本·卡西姆·甘农', 954, 974, C, '954–974, again 985', '954—974年，985年复位', '954–974, second reign 985', '954—974年，985年第二次在位', 'The months of 985 are outside the span (Nominal end: 985)', '985年之数月在区间之外（名义终止：985年）', EM, 'monarch', EX, EX)]:
    R(IDR, rid, nm, zh, s, e, cert, (le, lzh), BW(ie, izh), x=(xe, xz), title=ti, role=role, sp=sp, ep=ep)

# --- the Aghlabids: 11 legacy rows checked
assert len(d.rulers(AGH)) == 11
for rid, nm, zh, s, e in [('R005983', 'Ibrahim I ibn al-Aghlab', '易卜拉欣一世·伊本·阿格拉布', 800, 812), ('R005984', 'Abdallah I ibn Ibrahim', '阿卜达拉一世·伊本·易卜拉欣', 812, 817),
                          ('R005985', 'Ziyadat Allah I ibn Ibrahim', '兹亚达特·安拉一世·伊本·易卜拉欣', 817, 838), ('R005986', 'Abu Iqal al-Aghlab ibn Ibrahim', '阿布·伊卡尔·阿格拉布·伊本·易卜拉欣', 838, 841),
                          ('R005987', 'Muhammad I ibn al-Aghlab', '穆罕默德一世·伊本·阿格拉布', 841, 856), ('R005988', 'Ahmad ibn Muhammad', '艾哈迈德·伊本·穆罕默德', 856, 863),
                          ('R005989', 'Ziyadat Allah II ibn Muhammad', '兹亚达特·安拉二世·伊本·穆罕默德', 863, 864), ('R005990', 'Muhammad II ibn Ahmad', '穆罕默德二世·伊本·艾哈迈德', 864, 875),
                          ('R005991', 'Ibrahim II ibn Ahmad', '易卜拉欣二世·伊本·艾哈迈德', 875, 902), ('R005992', 'Abdallah II ibn Ibrahim', '阿卜达拉二世·伊本·易卜拉欣', 902, 903),
                          ('R005993', 'Ziyadat Allah III ibn Abdallah', '兹亚达特·安拉三世·伊本·阿卜达拉', 903, 909)]:
    bw = {'R005989': ('863 (both 249/863 and 250/863)', '863年（伊斯兰历249与250年皆在863年）'), 'R005990': ('863–875', '863—875年')}.get(rid, (f'{s}–{e}', f'{s}—{e}年'))
    R(AGH, rid, nm, zh, s, e, C, (f'{s}–{e}', f'{s}—{e}年'), BW(*bw), title=EM, sp=EX, ep=EX)

# --- the Fihrids (D5 a) and the Ibadi imamate (D6 a): 4 rows
for nm, zh, s, e, cert, le, lzh, xe, xz in [
        ('Abd al-Rahman ibn Habib al-Fihri', '阿卜杜勒-拉赫曼·伊本·哈比卜·法赫里', 745, 755, PR, 'emir of Ifriqiya 745–755', '745—755年为伊夫里基亚埃米尔', 'Murdered by his brothers', '为其弟所杀'),
        ('Ilyas ibn Habib al-Fihri', '伊利亚斯·伊本·哈比卜·法赫里', 755, 756, PR, 'emir 755–756', '755—756年为埃米尔', 'Killed by his nephew Habib', '为其侄哈比卜所杀'),
        ('Habib ibn Abd al-Rahman al-Fihri', '哈比卜·伊本·阿卜杜勒-拉赫曼·法赫里', 756, 757, PR, 'emir 755–757 (killed May/June 757)', '755—757年为埃米尔（757年5/6月被杀）', 'Row from his victory over Ilyas', '自其胜伊利亚斯起计')]:
    R(FIH, None, nm, zh, s, e, cert, (le, lzh), ('no independent list found (Arabic chronicles through the articles)', '未见独立列表（经条目转引阿拉伯编年史）'), x=(xe, xz), title=EM, sp=EX, ep=EX)
R(IBA, None, 'Abu al-Khattab al-Ma\'afiri', '阿布·哈塔卜·马阿菲里', 757, 761, PR, ('first Ibadi imam in the Jabal Nafusa; killed at Tawargha (761)', '纳富萨山第一位伊巴德派伊玛目；死于塔瓦尔加（761年）'),
  ('"Abbasid conquest of Ifriqiya" and "Habib ibn Abd al-Rahman al-Fihri" (enwiki, search extracts): Tripoli 757, Kairouan 758', '“阿拔斯征服伊夫里基亚”与“哈比卜·伊本·阿卜杜勒-拉赫曼·法赫里”（英文维基，检索摘录）：757年的黎波里，758年凯鲁万'),
  x=('Abd al-A\'la ibn al-Samh', '阿卜杜勒-阿拉·伊本·萨姆赫'), title=IM, sp=EX, ep=EX)

# --- the Emirate of Sijilmasa (Midrarids): 20 rows (enwiki list; Bosworth)
for nm, zh, s, e, cert, le, lzh, ie, izh, xe, xz, sp, ep in [
        ('Isa ibn Mazid al-Aswad', '伊萨·伊本·马齐德·阿斯瓦德', 757, 771, DI, 'elected leader, ruled 14 years and executed (al-Bakri, in the history section)', '推选之首领，在位14年后被处死（巴克里，见历史部分）', 'not listed (the dynasty from 823)', '未列（王朝自823年起）', '', '', CI, CI),
        ('Abu\'l-Qasim Samgu ibn Wasul', '阿布·卡西姆·萨姆古·伊本·瓦苏勒', 772, 784, PR, '772–784/5', '772—784/5年', 'not listed', '未列', '', '', EX, CI),
        ('Abu\'l-Wazir Ilyas ibn Abi\'l-Qasim', '阿布·瓦齐尔·伊利亚斯·伊本·阿比·卡西姆', 785, 790, PR, '785–790/1', '785—790/1年', 'not listed', '未列', '', '', EX, CI),
        ('Abu\'l-Muntasir al-Yasa ibn Abi\'l-Qasim', '阿布·蒙塔西尔·叶萨·伊本·阿比·卡西姆', 790, 823, PR, '790/1–823/4', '790/1—823/4年', 'not listed', '未列', '', '', CI, CI),
        ('Midrar al-Muntasir ibn al-Yasa', '米德拉尔·蒙塔西尔·伊本·叶萨', 823, 867, C, '823/4–867', '823/4—867年', '823–867 (al-Muntasir b. Ilyasa\', called Midrar)', '823—867年（蒙塔西尔·伊本·伊利亚萨，号米德拉尔）', '', '', CI, EX),
        ('Maymun ibn Rustumiyya', '迈蒙·伊本·鲁斯图米娅', 867, 867, DI, '867', '867年', 'not listed', '未列', 'A son of Midrar by a Rustamid princess, in the succession war', '米德拉尔与鲁斯塔姆公主所生之子，于继承之战中', EX, EX),
        ('Maymun ibn Thaqiyya', '迈蒙·伊本·萨基娅', 867, 867, DI, '867 (first time)', '867年（第一次）', 'not listed separately', '未单列', '', '', EX, EX),
        ('Midrar al-Muntasir ibn al-Yasa', '米德拉尔·蒙塔西尔·伊本·叶萨', 867, 867, DI, '867 (second time)', '867年（第二次）', 'not listed', '未列', '', '', EX, EX),
        ('Maymun ibn Thaqiyya', '迈蒙·伊本·萨基娅', 867, 877, PR, '867–877 (second time)', '867—877年（第二次）', '867–877 (Maymun b. al-Muntasir, Ibn Thaqiyya)', '867—877年（迈蒙·伊本·蒙塔西尔，即伊本·萨基娅）', '', '', EX, EX),
        ('Muhammad ibn Maymun', '穆罕默德·伊本·迈蒙', 877, 883, PR, '877–883', '877—883年', '877–884', '877—884年', '', '', EX, CI),
        ('al-Yasa ibn Midrar', '叶萨·伊本·米德拉尔', 883, 909, PR, '883–909', '883—909年', '884–909 (Ilyasa\' b. al-Muntasir)', '884—909年（伊利亚萨·伊本·蒙塔西尔）', 'Detained the future Mahdi; killed after the Fatimid capture', '羁押日后之马赫迪；法蒂玛攻城后被杀', CI, EX),
        ('Wasul ibn Maymun', '瓦苏勒·伊本·迈蒙', 909, 913, PR, '909–913 (Wasul ibn Thaqiyya)', '909—913年（瓦苏勒·伊本·萨基娅）', '909–913 (Wasul al-Fath b. Maymun)', '909—913年（瓦苏勒·法特赫·伊本·迈蒙）', 'Under Fatimid overlordship', '在法蒂玛宗主权下', EX, EX),
        ('Ahmad ibn Maymun', '艾哈迈德·伊本·迈蒙', 913, 921, PR, '913–921 (Ahmad ibn Thaqiyya)', '913—921年（艾哈迈德·伊本·萨基娅）', '913–921', '913—921年', '', '', EX, EX),
        ('Muhammad al-Mu\'tazz ibn Saru', '穆罕默德·穆阿塔兹·伊本·萨鲁', 921, 933, PR, '921–933/934', '921—933/934年', '921–933', '921—933年', '', '', EX, CI),
        ('Muhammad ibn Muhammad', '穆罕默德·伊本·穆罕默德', 933, 942, DI, '933/934–942/943', '933/934—942/943年', 'not listed (Samgu\'s first reign 933–943 instead)', '未列（作萨姆古第一次在位933—943年）', '', '', CI, CI),
        ('Samgu ibn Muhammad al-Muntasir', '萨姆古·伊本·穆罕默德·蒙塔西尔', 942, 943, DI, '942/943 (first reign)', '942/943年（第一次在位）', '933–943 (first reign)', '933—943年（第一次在位）', 'Bosworth gives the whole decade to Samgu', '博斯沃思以此十年皆归萨姆古', CI, CI),
        ('Muhammad ibn Wasul al-Shakir', '穆罕默德·伊本·瓦苏勒·沙基尔', 943, 958, PR, '942/943–958', '942/943—958年', '943–958', '943—958年', 'Adopted Maliki Sunnism and the caliphal title; captured by Jawhar', '改宗马利基派逊尼派并称哈里发；为焦海尔所俘', CI, EX),
        ('Samgu ibn Muhammad al-Muntasir', '萨姆古·伊本·穆罕默德·蒙塔西尔', 958, 963, PR, '958–963 (second reign)', '958—963年（第二次在位）', '958–963 (second reign)', '958—963年（第二次在位）', '', '', EX, EX),
        ('Abd Allah ibn Muhammad', '阿卜杜拉·伊本·穆罕默德', 963, 976, DI, '963–976', '963—976年', '963 to 977 or 980 (?)', '963年至977或980年（？）', 'Killed by Khazrun ibn Fulful', '为哈兹伦·伊本·弗卢勒所杀', EX, CI)]:
    R(SIJ, None, nm, zh, s, e, cert, (le, lzh), BW(ie, izh), x=(xe, xz), title=EM, sp=sp, ep=ep)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
ARAB_OFF = ('Arabic, the language of the court, coinage and administration', '阿拉伯语，宫廷、钱币与行政之语言')
BERB_PRE = ('Berber, the language of the tribes', '柏柏尔语，诸部落之语言')
ATT = [
    # the Vandals
    (VAN, 'government_type', 'gov.mon.absolute', '', 409, 534, 'Kings of the house of Gaiseric, succession by seniority under his law', '盖萨里克家族之国王，依其法令按长幼继承', C),
    (VAN, 'language', 'lang.latin', 'official', 409, 534, 'Latin, the language of the laws, the court and the subjects', '拉丁语，法律、宫廷与臣民之语言', C),
    (VAN, 'religion', 'rel.arianism', 'official', 409, 534, 'The Arian (Homoian) church of the kings, which persecuted the Nicenes under Huneric', '国王之阿利乌斯派（相似派）教会，胡内里克时迫害尼西亚派', C),
    (VAN, 'ethnic_group', 'eth.vandal', 'ruling', 409, 534, 'The Hasding house and the Vandal people', '哈斯丁家族与汪达尔人', C),
    (VAN, 'ethnic_group', 'eth.alan', 'ruling', 418, 534, 'The Alans, joined to the kingdom in 418 (rex Vandalorum et Alanorum)', '418年并入王国之阿兰人（“汪达尔人与阿兰人之王”）', C),
    # the Mauro-Roman Kingdom
    (MRK, 'government_type', 'gov.mon.absolute', '', 508, 578, 'A king of the Moors and Romans with prefects and procurators over the towns', '设长官与财务官治理诸城之摩尔人与罗马人之王', PR),
    (MRK, 'language', 'lang.latin', 'official', 508, 578, 'Latin, the language of the inscriptions and the titles', '拉丁语，铭文与称号之语言', C),
    (MRK, 'language', 'lang.berber', 'predominant', 508, 578, 'Berber, the language of the Mauri', '柏柏尔语，毛里人之语言', PR),
    (MRK, 'language', 'lang.african_romance', 'major', 508, 578, 'African Romance, spoken by the Romani of the towns', '非洲罗曼语，城镇罗马人之口语', DI),
    (MRK, 'religion', 'rel.catholicism', 'official', 508, 578, 'Nicene Christianity (the Castra Severiana diocese; the inscriptions)', '尼西亚派基督教（塞维里亚纳营主教区；诸铭文）', PR),
    (MRK, 'ethnic_group', 'eth.berber', 'ruling', 508, 578, 'Moorish kings over Mauri and Roman provincials', '统治毛里人与罗马行省居民之摩尔人国王', C),
    # the Aurès
    (AUR, 'government_type', 'gov.mon.absolute', '', 484, 539, 'A dux and imperator over the Aurès, later the dux of the Aurasian host', '统辖奥雷斯之统领兼皇帝，后为奥雷斯军之统领', PR),
    (AUR, 'language', 'lang.latin', 'official', 484, 539, 'Latin (Masties\' epitaph)', '拉丁语（马斯提斯墓志）', PR),
    (AUR, 'language', 'lang.berber', 'predominant', 484, 539, 'Berber, the language of the mountain tribes', '柏柏尔语，山区诸部落之语言', PR),
    (AUR, 'religion', 'rel.catholicism', 'official', 484, 539, 'Christianity (Masties\' cross; Donatist sympathies are suggested)', '基督教（马斯提斯之十字；或有多纳图派倾向）', DI),
    (AUR, 'ethnic_group', 'eth.berber', 'ruling', 484, 539, 'The Moors of the Aurès', '奥雷斯之摩尔人', C),
    # Altava (Kusaila)
    (ALT, 'government_type', 'gov.mon.absolute', '', 683, 688, 'A Berber king ruling from Kairouan', '居凯鲁万统治之柏柏尔国王', PR),
    (ALT, 'language', 'lang.berber', 'predominant', 683, 688, BERB_PRE[0], BERB_PRE[1], PR),
    (ALT, 'religion', 'rel.christianity', 'official', 683, 688, 'Christianity (the Awraba were Christian; Kusaila had professed Islam in 678)', '基督教（阿乌拉巴部信基督教；库塞拉678年曾奉伊斯兰教）', DI),
    (ALT, 'ethnic_group', 'eth.berber', 'ruling', 683, 688, 'The Awraba and their allies', '阿乌拉巴部及其盟友', C),
    # the Kahina
    (KAH, 'government_type', 'gov.mon.absolute', '', 690, 703, 'A queen and seer of the Jarawa over the Berber coalition', '统领柏柏尔联盟之贾拉瓦部女王兼预言者', PR),
    (KAH, 'language', 'lang.berber', 'predominant', 690, 703, BERB_PRE[0], BERB_PRE[1], PR),
    (KAH, 'religion', 'rel.christianity', 'official', 690, 703, 'Christian (the icon in al-Maliki, read by Talbi and Camps), or Jewish (Ibn Khaldun) or traditional', '基督教（马利基所记之圣像，塔勒比与坎普斯之读法），或犹太教（伊本·赫勒敦）或传统信仰', DI),
    (KAH, 'ethnic_group', 'eth.berber', 'ruling', 690, 703, 'The Jarawa of the Aurès', '奥雷斯之贾拉瓦部', C),
    # the Dorsale and Hodna
    (DOR, 'government_type', 'gov.confed.tribal', '', 510, 548, 'A confederation of the Frexes and Naffur under one chief', '弗雷克斯与纳弗尔部落在一首领下之联盟', PR),
    (DOR, 'language', 'lang.berber', 'predominant', 510, 548, BERB_PRE[0], BERB_PRE[1], PR),
    (DOR, 'religion', 'rel.traditional_berber_religion', 'official', 510, 548, 'Berber religion; Christianity among the Frexes is not recorded', '柏柏尔宗教；弗雷克斯部之基督教无记载', DI),
    (DOR, 'ethnic_group', 'eth.berber', 'ruling', 510, 548, 'The Frexes', '弗雷克斯部', C),
    (HOD, 'government_type', 'gov.mon.absolute', '', 535, 539, 'A Moorish king (archon in Procopius)', '摩尔人国王（普罗科匹厄斯作“统治者”）', PR),
    (HOD, 'language', 'lang.berber', 'predominant', 535, 539, BERB_PRE[0], BERB_PRE[1], PR),
    (HOD, 'religion', 'rel.christianity', 'official', 535, 539, 'Christianity of the Romanised Moors of Sitifensis (assumed)', '锡蒂芬西斯罗马化摩尔人之基督教（推定）', DI),
    (HOD, 'ethnic_group', 'eth.berber', 'ruling', 535, 539, 'The Moors of the Hodna', '霍德纳之摩尔人', C),
    # Nekor
    (NEK, 'government_type', 'gov.mon.absolute', '', 710, 1015, 'Hereditary emirs of the house of Salih', '萨利赫家族之世袭埃米尔', C),
    (NEK, 'language', 'lang.arabic', 'official', 710, 1015, ARAB_OFF[0], ARAB_OFF[1], PR),
    (NEK, 'language', 'lang.berber', 'predominant', 710, 1015, 'Berber, the language of the Rif tribes', '柏柏尔语，里夫诸部之语言', PR),
    (NEK, 'religion', 'rel.sunni_islam', 'official', 710, 1015, 'Sunni Islam, Maliki from the later 8th century', '逊尼派伊斯兰教，8世纪后期起为马利基派', C),
    (NEK, 'ethnic_group', 'eth.arab', 'ruling', 710, 1015, 'The Salihids, of Himyarite Arab descent (or Nafza Berbers, al-Ya\'qubi), ruling Berber tribes', '萨利赫家族，出自希木叶尔阿拉伯人（雅库比谓纳夫扎柏柏尔人），统治柏柏尔诸部', DI),
    # the Barghawata
    (BAR, 'government_type', 'gov.mon.absolute', '', 744, 1058, 'Hereditary kings of Salih\'s house, heads of the religion', '萨利赫家族之世袭国王，兼为宗教之首', PR),
    (BAR, 'language', 'lang.berber', 'predominant', 744, 1058, 'Berber, the language of their Quran', '柏柏尔语，其《古兰经》之语言', C),
    (BAR, 'religion', 'rel.barghawata_religion', 'official', 744, 1058, 'Salih\'s religion, kept secret by Ilyas and made official by Yunus (842)', '萨利赫之教，伊利亚斯秘奉，尤努斯定为官方宗教（842年）', PR),
    (BAR, 'ethnic_group', 'eth.berber', 'ruling', 744, 1058, 'The Barghawata confederation of 29 tribes (Masmuda and Zenata)', '由29部组成之巴尔加瓦塔联盟（马斯穆达与扎纳塔）', C),
    # Tlemcen
    (TLE, 'government_type', 'gov.theocracy', '', 765, 789, 'An imam-caliph proclaimed by the Sufri Banu Ifran', '苏夫里派伊夫兰部所推之伊玛目-哈里发', DI),
    (TLE, 'language', 'lang.berber', 'predominant', 765, 789, BERB_PRE[0], BERB_PRE[1], PR),
    (TLE, 'religion', 'rel.sufri_islam', 'official', 765, 789, 'Sufri Kharijism', '苏夫里派哈瓦利吉派', C),
    (TLE, 'ethnic_group', 'eth.berber', 'ruling', 765, 789, 'The Banu Ifran (Zenata)', '伊夫兰部（扎纳塔）', C),
    # the Rustamids
    (RUS, 'government_type', 'gov.theocracy', '', 777, 909, 'The Ibadi imamate, elected and then held in Ibn Rustam\'s family', '伊巴德派伊玛目职位，先推选后由伊本·鲁斯塔姆家族世袭', C),
    (RUS, 'language', 'lang.classical_arabic', 'official', 777, 909, ARAB_OFF[0], ARAB_OFF[1], C),
    (RUS, 'language', 'lang.berber', 'predominant', 777, 909, 'Berber, the language of the Ibadi tribes', '柏柏尔语，伊巴德派诸部之语言', PR),
    (RUS, 'religion', 'rel.ibadi_islam', 'official', 777, 909, 'Ibadi Islam', '伊巴德派伊斯兰教', C),
    (RUS, 'ethnic_group', 'eth.persian', 'ruling', 777, 909, 'The imams\' house, of Persian descent', '伊玛目家族，出自波斯人', PR),
    # the Idrisids
    (IDR, 'government_type', 'gov.mon.absolute', '', 788, 974, 'Alid imams and emirs with appanages for the princes of the house', '阿里后裔之伊玛目与埃米尔，以封地分予王室子弟', C),
    (IDR, 'language', 'lang.classical_arabic', 'official', 788, 974, ARAB_OFF[0], ARAB_OFF[1], C),
    (IDR, 'language', 'lang.berber', 'predominant', 788, 974, 'Berber, the language of the Awraba and the tribes', '柏柏尔语，阿乌拉巴与诸部之语言', PR),
    (IDR, 'religion', 'rel.shia_islam', 'official', 788, 974, 'An attenuated Shi\'ism of the Alid house (near Zaydism), over a Sunni and Kharijite population', '阿里家族之淡化什叶派（近于栽德派），其民为逊尼派与哈瓦利吉派', DI),
    (IDR, 'ethnic_group', 'eth.arab', 'ruling', 788, 974, 'The Alid house of Idris, ruling with the Awraba', '伊德里斯之阿里家族，与阿乌拉巴部共治', C),
    # the Aghlabids
    (AGH, 'government_type', 'gov.mon.absolute', '', 800, 909, 'Hereditary emirs under the Abbasid caliph\'s name', '奉阿拔斯哈里发名号之世袭埃米尔', C),
    (AGH, 'language', 'lang.classical_arabic', 'official', 800, 909, ARAB_OFF[0], ARAB_OFF[1], C),
    (AGH, 'religion', 'rel.sunni_islam', 'official', 800, 909, 'Sunni Islam (Hanafi emirs, Maliki jurists of Kairouan)', '逊尼派伊斯兰教（哈乃斐派埃米尔，凯鲁万之马利基派法学家）', C),
    (AGH, 'ethnic_group', 'eth.arab', 'ruling', 800, 909, 'The Banu Tamim house of al-Aghlab and the Arab jund', '阿格拉布之塔米姆家族与阿拉伯驻军', C),
    # the Fihrids and the Ibadi imamate
    (FIH, 'government_type', 'gov.mon.absolute', '', 745, 757, 'Emirs of the house of Uqba ibn Nafi', '乌克巴·伊本·纳菲家族之埃米尔', PR),
    (FIH, 'language', 'lang.classical_arabic', 'official', 745, 757, ARAB_OFF[0], ARAB_OFF[1], C),
    (FIH, 'religion', 'rel.sunni_islam', 'official', 745, 757, 'Sunni Islam', '逊尼派伊斯兰教', C),
    (FIH, 'ethnic_group', 'eth.arab', 'ruling', 745, 757, 'The Fihrids of Quraysh and the Arab jund of Kairouan', '古莱什之法赫里家族与凯鲁万之阿拉伯驻军', C),
    (IBA, 'government_type', 'gov.theocracy', '', 757, 761, 'An elected Ibadi imam', '推选之伊巴德派伊玛目', C),
    (IBA, 'language', 'lang.berber', 'predominant', 757, 761, 'Berber, the language of the Hawwara and Nafusa', '柏柏尔语，哈瓦拉与纳富萨部之语言', PR),
    (IBA, 'language', 'lang.classical_arabic', 'official', 757, 761, 'Arabic, the language of the imam and his scholars', '阿拉伯语，伊玛目及其学者之语言', PR),
    (IBA, 'religion', 'rel.ibadi_islam', 'official', 757, 761, 'Ibadi Islam', '伊巴德派伊斯兰教', C),
    (IBA, 'ethnic_group', 'eth.berber', 'ruling', 757, 761, 'The Ibadi Berber tribes under a Yemeni Arab imam', '也门阿拉伯人伊玛目治下之伊巴德派柏柏尔诸部', PR),
    # Sijilmasa
    (SIJ, 'government_type', 'gov.mon.elective', '', 757, 772, 'A leader elected by the Sufri community', '苏夫里派社群推选之首领', DI),
    (SIJ, 'government_type', 'gov.mon.absolute', '', 772, 976, 'Hereditary emirs of Samgu\'s house', '萨姆古家族之世袭埃米尔', PR),
    (SIJ, 'language', 'lang.berber', 'predominant', 757, 976, BERB_PRE[0], BERB_PRE[1], PR),
    (SIJ, 'language', 'lang.classical_arabic', 'official', 757, 976, ARAB_OFF[0], ARAB_OFF[1], PR),
    (SIJ, 'religion', 'rel.sufri_islam', 'official', 757, 943, 'Sufri Kharijism', '苏夫里派哈瓦利吉派', C),
    (SIJ, 'religion', 'rel.sunni_islam', 'official', 943, 976, 'Maliki Sunnism, adopted by Muhammad ibn Wasul', '马利基派逊尼派，穆罕默德·伊本·瓦苏勒所奉', PR),
    (SIJ, 'ethnic_group', 'eth.berber', 'ruling', 757, 976, 'The Miknasa house of Samgu', '米克纳萨部之萨姆古家族', C)]
for pid_, attr, val, role, s, e, nen, nzh, cert in ATT:
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert)
CAP = [(VAN, 'place.seville', 'seat', 425, 429, 'Hispalis (Seville), taken in 425 and again in 428', '希斯帕利斯（塞维利亚），425年与428年两度攻取', DI),
       (VAN, 'place.hippo_regius', 'seat', 431, 439, 'Hippo Regius, taken in 431', '希波，431年攻取', PR),
       (VAN, 'place.carthage', 'seat', 439, 534, 'Carthage, from October 439', '迦太基，439年10月起', C),
       (MRK, 'place.altava', 'seat', 508, 578, 'Altava (Ouled Mimoun), the seat named in the inscription', '阿尔塔瓦（乌莱德米穆恩），铭文所记之驻地', PR),
       (AUR, 'place.arris', 'seat', 484, 539, 'Arris, Masties\' presumed residence', '阿里斯，推测为马斯提斯之驻地', DI),
       (ALT, 'place.kairouan', 'seat', 683, 688, 'Kairouan, taken from the Arabs after Vescera', '凯鲁万，维斯凯拉之战后夺自阿拉伯人', PR),
       (NEK, 'place.temsamane', 'seat', 710, 760, 'Temsamane on the coast', '沿海之特姆萨马内', PR),
       (NEK, 'place.nekor', 'seat', 760, 1015, 'Nekor (al-Nakur), founded 760/761', '内科尔（纳库尔），760/761年建', C),
       (BAR, 'place.tamasna', 'seat', 744, 1058, 'The Tamesna plain; no capital town is recorded', '塔姆斯纳平原；无都城之记载', DI),
       (TLE, 'place.tlemcen', 'seat', 765, 789, 'Agadir (old Tlemcen)', '阿加迪尔（旧特莱姆森）', PR),
       (RUS, 'place.tiaret', 'seat', 777, 909, 'Tahert, near modern Tiaret', '塔赫尔特，近今提亚雷特', C),
       (IDR, 'place.volubilis', 'seat', 788, 809, 'Walila (Volubilis)', '瓦利拉（瓦卢比利斯）', C),
       (IDR, 'place.fez', 'seat', 809, 927, 'Fez, the capital of Idris II', '非斯，伊德里斯二世之都', C),
       (IDR, 'place.hajar_an_nasr', 'seat', 927, 974, 'Hajar an-Nasr in the Rif', '里夫之哈贾尔纳斯尔', PR),
       (AGH, 'place.kairouan', 'seat', 800, 876, 'Kairouan, with the palace city of al-Abbasiyya (from 801)', '凯鲁万，及阿拔斯亚宫城（801年起）', C),
       (AGH, 'place.raqqada', 'seat', 876, 909, 'Raqqada, Ibrahim II\'s palace city', '拉卡达，易卜拉欣二世之宫城', C),
       (FIH, 'place.kairouan', 'seat', 745, 757, 'Kairouan', '凯鲁万', C),
       (IBA, 'place.tripoli_libya', 'seat', 757, 761, 'Tripoli; Kairouan under Ibn Rustam from 758', '的黎波里；758年起凯鲁万由伊本·鲁斯塔姆治理', PR),
       (SIJ, 'place.sijilmasa', 'seat', 757, 976, 'Sijilmasa', '西吉尔马萨', C)]
for pid_, pl, role, s, e, nen, nzh, cert in CAP:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)
d.delete_term('places', 'place.timgad', reason='no longer used: the Aurès capital row (Timgad, symbolic) replaced by Arris (S289)', source=W)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (VAN, 'official', 'Kingdom of the Vandals and Alans', '汪达尔人与阿兰人王国', 418, 534, 'Regnum Vandalorum et Alanorum, after the royal title', '据王号“汪达尔人与阿兰人之王”'),
        (VAN, 'historiographic', 'Hasding kingdom', '哈斯丁王国', 409, 429, 'The kingdom in Hispania, after the royal house', '西班牙时期之王国，因王室而名'),
        (MRK, 'official', 'Kingdom of the Moors and Romans', '摩尔人与罗马人王国', 508, 578, 'After Masuna\'s title, rex gentium Maurorum et Romanorum', '据马苏纳之称号“摩尔人与罗马人之王”'),
        (MRK, 'historiographic', 'Kingdom of Masuna', '马苏纳王国', 508, 578, 'After its first recorded king', '因其最早有记载之王而名'),
        (AUR, 'alternative', 'Regnum Aurasium', '奥雷斯王国（拉丁名）', 484, 539, 'Latin name', '拉丁语名'),
        (ALT, 'historiographic', 'Kingdom of Kusaila', '库塞拉王国', 683, 688, 'After its king', '因其王而名'),
        (KAH, 'alternative', 'Kingdom of Dihya', '迪赫娅王国', 690, 703, 'After the queen\'s Berber name', '因女王之柏柏尔名而名'),
        (DOR, 'alternative', 'Kingdom of the Grand Dorsale', '大多尔萨勒王国', 510, 548, 'After the mountain range', '因山脉而名'),
        (HOD, 'historiographic', 'Kingdom of Ortaias', '奥尔塔亚斯王国', 535, 539, 'After its king', '因其王而名'),
        (NEK, 'historiographic', 'Salihid emirate', '萨利赫埃米尔国', 710, 1015, 'After the ruling house (Banu Salih)', '因统治家族（萨利赫家族）而名'),
        (BAR, 'historiographic', 'Barghawata Confederacy', '巴尔加瓦塔联盟', 744, 1058, 'Also "the kingdom of the Barghawata"', '亦称“巴尔加瓦塔王国”'),
        (TLE, 'historiographic', 'Sufri kingdom of Tlemcen', '特莱姆森苏夫里王国', 765, 789, 'After its creed and capital', '因其教派与都城而名'),
        (RUS, 'historiographic', 'Imamate of Tahert', '塔赫尔特伊玛目国', 777, 909, 'After the capital', '因都城而名'),
        (IDR, 'historiographic', 'Idrisid state', '伊德里斯国家', 788, 974, 'The usual historiographic name of the realm', '通常之史学名称'),
        (AGH, 'historiographic', 'Emirate of Ifriqiya', '伊夫里基亚埃米尔国', 800, 909, 'After the province', '因行省而名'),
        (FIH, 'historiographic', 'Fihrid Ifriqiya', '法赫里家族之伊夫里基亚', 745, 757, 'After the ruling house', '因统治家族而名'),
        (IBA, 'historiographic', 'Imamate of Abu al-Khattab', '阿布·哈塔卜伊玛目国', 757, 761, 'After its imam', '因其伊玛目而名'),
        (SIJ, 'historiographic', 'Midrarid dynasty', '米德拉尔王朝', 757, 976, 'After Midrar al-Muntasir; the "Midrarid emirate"', '因米德拉尔·蒙塔西尔而名；即“米德拉尔埃米尔国”')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
NP = ('no population figure exists for the polity (S289)', '该政权无人口数据（S289）')
cg = lambda en, zh: (f'Cliopatria "{en}"', f'Cliopatria“{zh}”')
G = lambda name, frm, to, a, y: (a, y, 'gis', CLIO, PR, *cg(f'{name}" {frm} to {to}', f'{name}”{frm}—{to}年'))
EA = lambda pid, a, y, en, zh: (a, y, 'estimate', SRC[pid], DI, en, zh)
EST = lambda p, y, en='', zh='': (p, y, 'estimate', POPS, DI, NP[0] + en, NP[1] + zh)
MEAS = {}
MEAS[VAN] = [(*G('Vandals', 417, 425, 68.5, 420), *EST(0.5, 420, '; the Vandals and Alans, about 80,000 in 429 (Procopius), and their Baetic subjects', '；汪达尔人与阿兰人429年约8万（普罗科匹厄斯），及其贝提卡属民')),
             (*G('Vandal Kingdom', 439, 440, 85.0, 439), *EST(1.0, 439, '; coastal Numidia and Mauretania', '；沿海努米底亚与毛里塔尼亚')),
             (*G('Vandal Kingdom', 458, 468, 261.3, 460), *EST(2.5, 460, '; Proconsularis, Byzacena, Tripolitania and the islands', '；总督行省、拜扎凯纳、的黎波里塔尼亚与诸岛')),
             (*G('Vandal Kingdom', 490, 522, 248.6, 500), *EST(2.0, 500, '; the inland lost to the Moors', '；内陆失于摩尔人')),
             (*G('Vandal Kingdom', 523, 533, 248.8, 528), *EST(2.0, 528))]
MEAS[MRK] = [(*EA(MRK, 90, 520, 'inland Mauretania Caesariensis around Altava; no Cliopatria layer', '阿尔塔瓦周边之毛里塔尼亚凯撒利恩西斯内陆；Cliopatria无图层'), *EST(0.4, 520)),
             (*EA(MRK, 120, 540, 'almost all Caesariensis except Caesarea (Procopius)', '凯撒利恩西斯除凯撒利亚外几乎全境（普罗科匹厄斯）'), *EST(0.5, 540))]
MEAS[AUR] = [(*EA(AUR, 30, 500, 'the Aurès massif and its valleys; no Cliopatria layer', '奥雷斯山地及其河谷；Cliopatria无图层'), *EST(0.15, 500))]
MEAS[ALT] = [(*EA(ALT, 150, 685, 'Byzacena\'s interior, Ifriqiya and the Aurès; no Cliopatria layer', '拜扎凯纳内陆、伊夫里基亚与奥雷斯；Cliopatria无图层'), *EST(0.8, 685))]
MEAS[KAH] = [(*EA(KAH, 35, 694, 'the Aurès and the eastern Numidian highlands; no Cliopatria layer', '奥雷斯与努米底亚东部高地；Cliopatria无图层'), *EST(0.2, 694)),
             (*EA(KAH, 160, 700, 'from the Aurès to Ghadames, with Ifriqiya\'s interior', '自奥雷斯至古达米斯，含伊夫里基亚内陆'), *EST(0.7, 700))]
MEAS[DOR] = [(*EA(DOR, 15, 520, 'the Tunisian Dorsale south of Thugga; no Cliopatria layer', '杜加以南之突尼斯多尔萨勒；Cliopatria无图层'), *EST(0.1, 520)),
             (*EA(DOR, 15, 540, 'the Dorsale and the Byzacena uplands', '多尔萨勒与拜扎凯纳高地'), *EST(0.1, 540))]
MEAS[HOD] = [(*EA(HOD, 40, 537, 'the Hodna basin and southern Sitifensis; no Cliopatria layer', '霍德纳盆地与锡蒂芬西斯南部；Cliopatria无图层'), *EST(0.15, 537))]
MEAS[NEK] = [(*G('Emirate of Nekor', 750, 792, 7.4, 755), *EST(0.05, 755)), (*G('Emirate of Nekor', 793, 921, 7.0, 800), *EST(0.08, 800)),
             (*G('Emirate of Nekor', 793, 921, 7.0, 880), *EST(0.08, 880)), (*G('Emirate of Nekor', 947, 979, 7.0, 960), *EST(0.08, 960))]
MEAS[BAR] = [(*G('Barghawata Conference', 793, 1014, 36.3, 800), *EST(0.2, 800)), (*G('Barghawata Conference', 793, 1014, 36.3, 900), *EST(0.3, 900)),
             (*G('Barghawata Conference', 1015, 1039, 36.6, 1020), *EST(0.3, 1020))]
MEAS[TLE] = [(*EA(TLE, 60, 775, 'Tlemcen and the Banu Ifran\'s lands; no Cliopatria layer', '特莱姆森与伊夫兰部之地；Cliopatria无图层'), *EST(0.2, 775))]
RU_ = ' (the layer draws the whole Ibadi sphere south and east of Tahert)'; RUZ = '（该图层绘出塔赫尔特以南与以东之整个伊巴德派范围）'
MEAS[RUS] = [(469.8, 800, 'gis', CLIO, DI, f'Cliopatria "Rustamid dynasty" 778 to 899{RU_}', f'Cliopatria“Rustamid dynasty”778—899年{RUZ}', *EST(0.6, 800)),
             (469.8, 850, 'gis', CLIO, DI, f'Cliopatria "Rustamid dynasty" 778 to 899{RU_}', f'Cliopatria“Rustamid dynasty”778—899年{RUZ}', *EST(0.7, 850)),
             (469.8, 900, 'gis', CLIO, DI, f'Cliopatria "Rustamid dynasty" 900 to 910{RU_}', f'Cliopatria“Rustamid dynasty”900—910年{RUZ}', *EST(0.6, 900))]
MEAS[IDR] = [(*G('Idrisids', 793, 910, 194.5, 795), *EST(0.8, 795)), (*G('Idrisids', 793, 910, 194.5, 815), *EST(1.0, 815)),
             (*G('Idrisids', 793, 910, 194.5, 870), *EST(1.2, 870)), (*G('Idrisids', 926, 935, 194.2, 930), *EST(1.0, 930, '; Fez and the north under Fatimid overlordship', '；法蒂玛宗主权下之非斯与北部')),
             (*EA(IDR, 30, 950, 'the western Rif and Asilah (Cliopatria "Idrisids" 947–969 keeps 194.2, too large)', '里夫西部与艾西拉（Cliopatria“Idrisids”947—969年仍作19.42万，过大）'), *EST(0.3, 950))]
MEAS[AGH] = [(*G('Aghlabid Dynasty', 800, 829, 246.4, 810), *EST(2.0, 810)), (*G('Aghlabid Dynasty', 840, 849, 252.5, 845), *EST(2.5, 845, '; with Muslim Sicily', '；含穆斯林西西里')),
             (*G('Aghlabid Dynasty', 875, 899, 246.9, 890), *EST(2.5, 890))]
MEAS[FIH] = [(*G('Fihrids', 750, 750, 251.3, 750), *EST(1.5, 750))]
MEAS[IBA] = [(*G('Kharijites', 757, 762, 251.0, 759), *EST(1.2, 759))]
MEAS[SIJ] = [(*EA(SIJ, 20, 765, 'the Tafilalt oasis and its approaches; no Cliopatria layer', '塔菲拉勒特绿洲及其周边；Cliopatria无图层'), *EST(0.05, 765)),
             (*EA(SIJ, 30, 800, 'the Tafilalt and the Ziz valley', '塔菲拉勒特与齐兹河谷'), *EST(0.08, 800)),
             (*EA(SIJ, 40, 850, 'the Tafilalt, the Ziz and the Dra\'a routes', '塔菲拉勒特、齐兹与德拉河商路'), *EST(0.1, 850)),
             (*EA(SIJ, 40, 920, 'the Tafilalt under Fatimid overlordship', '法蒂玛宗主权下之塔菲拉勒特'), *EST(0.1, 920)),
             (*EA(SIJ, 40, 960, 'the Tafilalt', '塔菲拉勒特'), *EST(0.1, 960))]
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
for eid, pid_, role, mk, src in [('E04758', VAN, 'party', PH_, SRCV), ('E04759', VAN, 'party', '', SRCV), ('E04764', VAN, 'party', EN_, SRCV)]:
    d.link_event(eid, pid_, role, mk, source=src)
# the Vandals
ev('Vandal crossing of the Pyrenees', '汪达尔人越比利牛斯山', 'evt.invasion', 409, 409, [(VAN, 'party', ST_), (WRE, 'affected', '')],
   'The Vandals, Alans and Suebi crossed the Pyrenees into Hispania in late September or October 409 (Hydatius).', '汪达尔人、阿兰人与苏维汇人于409年9月末或10月越比利牛斯山进入西班牙（伊达提乌斯）。', SRCV, certainty=C, sp='', ep='')
ev('Division of Hispania by lot (411)', '以抽签瓜分西班牙（411年）', 'evt.treaty', 411, 411, [(VAN, 'party', ''), (SUE, 'party', '')],
   'The barbarians divided the Spanish provinces by lot: the Hasding Vandals took eastern Gallaecia, the Suebi the west, the Alans Lusitania and Carthaginiensis, the Siling Vandals Baetica.',
   '蛮族以抽签瓜分西班牙诸省：哈斯丁汪达尔人得加利西亚东部，苏维汇人得西部，阿兰人得卢西塔尼亚与迦太基尼西斯，西林汪达尔人得贝提卡。', SRCV, sp='', ep='')
ev('Vandal crossing to Africa', '汪达尔人渡海至非洲', 'evt.invasion', 429, 429, [(VAN, 'party', PH_), (WRE, 'affected', '')],
   'Gaiseric led the Vandals and Alans, about 80,000 people by Procopius\' count, across the Straits from Iulia Traducta in May 429.', '盖萨里克率汪达尔人与阿兰人（普罗科匹厄斯称约八万人）于429年5月自尤利亚特拉杜克塔渡过海峡。', SRCV, certainty=C, sp='', ep='')
ev('Treaty of Hippo (435)', '希波条约（435年）', 'evt.treaty', 435, 435, [(VAN, 'party', ''), (WRE, 'party', '')],
   'Valentinian III\'s envoy Trigetius granted the Vandals coastal Numidia and parts of Mauretania as federates.', '瓦伦提尼安三世之使者特里格提乌斯以沿海努米底亚与毛里塔尼亚之一部授予汪达尔人为同盟者。', SRCV, certainty=C, sp='', ep='')
ev('Battle of Cape Bon (468)', '邦角之战（468年）', 'evt.battle', 468, 468, [(VAN, 'party', ''), (WRE, 'party', ''), (BYZ, 'party', '')],
   'Gaiseric\'s fire ships destroyed the joint fleet of the two empires under Basiliscus off Cape Bon.', '盖萨里克之火船于邦角外海焚毁巴西利斯库斯所率东西两帝国之联合舰队。', SRCV, certainty=C, sp='', ep='')
ev('Revolt of the Aurès', '奥雷斯起事', 'evt.revolt', 484, 484, [(AUR, 'party', ST_), (VAN, 'affected', '')],
   'The Moors of the Aurès threw off Vandal rule in Huneric\'s last years and were never subject to the Vandals again (Procopius).', '奥雷斯之摩尔人于胡内里克晚年摆脱汪达尔统治，此后再未受汪达尔人统治（普罗科匹厄斯）。', SRCR, certainty=DI)
ev('Cabaon\'s victory over the Vandals', '卡巴昂战胜汪达尔人', 'evt.battle', 523, 523, [(VAN, 'party', '')],
   'Cabaon, chief of the Moors near Tripolis, destroyed the army Thrasamund sent against him.', '的黎波里附近摩尔人首领卡巴昂歼灭特拉萨蒙德所遣之军。', SRCR, certainty=DI)
ev('Battle of the Great Dorsale', '大多尔萨勒之战', 'evt.battle', 530, 530, [(DOR, 'party', ''), (VAN, 'party', '')],
   'Antalas\' Frexes defeated Hilderic\'s army under his nephew Hoamer; the defeat led to Gelimer\'s coup.', '安塔拉斯之弗雷克斯部击败希尔德里克之侄霍阿默所率之军；此败引发盖利默之政变。', SRCR)
ev('Solomon\'s conquest of the Aurès', '所罗门征服奥雷斯', 'evt.invasion', 539, 539, [(BYZ, 'party', ''), (AUR, 'affected', EN_), (HOD, 'affected', EN_)],
   'The praetorian prefect Solomon took the Aurès strongholds and Iaudas\' treasure; Iaudas fled to Mauretania, and Numidia and Sitifensis were brought back under the empire.',
   '禁卫军长官所罗门攻取奥雷斯诸要塞及伊奥达斯之财宝；伊奥达斯逃往毛里塔尼亚，努米底亚与锡蒂芬西斯复归帝国。', SRCR, certainty=C)
ev('Battle of Cillium', '锡利乌姆之战', 'evt.battle', 544, 544, [(DOR, 'party', ''), (BYZ, 'party', '')],
   'Antalas and the Laguatan defeated and killed the praetorian prefect Solomon near Cillium (Kasserine).', '安塔拉斯与拉瓜坦人于锡利乌姆（卡塞林）附近击败并杀死禁卫军长官所罗门。', SRCR, certainty=C)
ev('Battle of the Fields of Cato', '卡托原之战', 'evt.battle', 548, 548, [(DOR, 'party', EN_), (BYZ, 'party', '')],
   'John Troglita defeated the coalition of Antalas and the Laguatan, ending the Moorish wars of Justinian\'s reign (Corippus).', '约翰·特罗格利塔击败安塔拉斯与拉瓜坦人之联军，查士丁尼时代之摩尔战争告终（科里普斯）。', SRCR)
ev('Gennadius\' campaign against Garmul', '盖纳迪乌斯征讨加尔穆尔', 'evt.war', 577, 578, [(BYZ, 'party', ''), (MRK, 'affected', EN_)],
   'The magister militum Gennadius broke Garmul\'s kingdom by terror against his subjects; Garmul was killed (578).', '军事长官盖纳迪乌斯以恐怖手段对付加尔穆尔之属民，摧毁其王国；加尔穆尔被杀（578年）。', SRCR)
# Kusaila and the Kahina
ev('Battle of Vescera', '维斯凯拉之战', 'evt.battle', 683, 683, [(ALT, 'party', ST_), (UMA, 'party', '')],
   'Kusaila and Byzantine troops ambushed and killed Uqba ibn Nafi at Tahuda near Vescera (Biskra); the Arabs evacuated Kairouan.', '库塞拉与拜占庭军于维斯凯拉（比斯克拉）附近之塔胡达伏击并杀死乌克巴·伊本·纳菲；阿拉伯人撤出凯鲁万。', SRCR)
ev('Battle of Mamma', '马马之战', 'evt.battle', 688, 688, [(ALT, 'party', EN_), (UMA, 'party', '')],
   'Zuhayr ibn Qays defeated and killed Kusaila at Mamma (688; 690 in some accounts).', '祖海尔·伊本·盖斯于马马击败并杀死库塞拉（688年；或作690年）。', SRCR, certainty=DI)
ev('Battle of Meskiana', '梅斯基亚纳之战', 'evt.battle', 698, 698, [(KAH, 'party', PH_), (UMA, 'party', '')],
   'The Kahina defeated Hassan ibn al-Nu\'man on the Meskiana and drove him back to Tripolitania.', '卡希娜于梅斯基亚纳河击败哈桑·伊本·努曼，将其逐回的黎波里塔尼亚。', SRCK, certainty=DI)
ev('Death of the Kahina', '卡希娜之死', 'evt.battle', 702, 703, [(KAH, 'party', EN_), (UMA, 'party', '')],
   'Hassan ibn al-Nu\'man, reinforced, defeated the Kahina near Tabarka and she was killed at Bir al-Kahina in the Aurès (702 or 703).', '哈桑·伊本·努曼得援军后于塔巴尔卡附近击败卡希娜，其死于奥雷斯之卡希娜井（702或703年）。', SRCK, certainty=DI)
# Nekor and the Barghawata
ev('Grant of Nekor to Salih ibn Mansur', '以内科尔授予萨利赫·伊本·曼苏尔', 'evt.treaty', 710, 710, [(NEK, 'party', ST_), (UMA, 'party', '')],
   'The caliph al-Walid I gave the land of Nekor as an iqta\' to Salih ibn Mansur.', '哈里发瓦利德一世以内科尔之地为封地授予萨利赫·伊本·曼苏尔。', SRCN, certainty=DI)
ev('Viking sack of Nekor', '维京人洗劫内科尔', 'evt.invasion', 859, 859, [(NEK, 'affected', PH_)],
   'A Viking fleet that had raided al-Andalus plundered Nekor for eight days and defeated the force sent against it.', '劫掠安达卢斯之维京舰队洗劫内科尔八日，并击败前来抵御之军。', SRCN, sp='', ep='')
ev('Masala ibn Habus\' campaign in the Maghreb', '马萨拉·伊本·哈布斯征讨马格里布', 'evt.invasion', 916, 917, [(FAT, 'party', ''), (NEK, 'affected', PH_), (IDR, 'affected', PH_)],
   'The Fatimid general Masala ibn Habus killed Sa\'id II of Nekor and made Yahya IV of Fez a tributary, leaving Musa ibn Abi\'l-Afiya in charge.', '法蒂玛将军马萨拉·伊本·哈布斯杀内科尔之赛义德二世，使非斯之叶海亚四世纳贡，以穆萨·伊本·阿比·阿菲亚主事。', SRCO)
ev('Destruction of Nekor (929)', '内科尔之毁（929年）', 'evt.siege', 929, 929, [(NEK, 'affected', '')],
   'Musa ibn Abi\'l-Afiya took, sacked and burned Nekor and killed its emir al-Mu\'ayyad, the Umayyads\' ally.', '穆萨·伊本·阿比·阿菲亚攻取、洗劫并焚烧内科尔，杀倭马亚之盟友埃米尔穆阿亚德。', SRCN, certainty=DI)
ev('Proclamation of Salih ibn Tarif', '萨利赫·伊本·塔里夫称先知', 'evt.religious', 744, 744, [(BAR, 'party', ST_)],
   'Salih ibn Tarif declared himself a prophet among the Barghawata and gave them a Quran in Berber.', '萨利赫·伊本·塔里夫在巴尔加瓦塔人中自称先知，并授以柏柏尔语《古兰经》。', SRCB, certainty=DI)
ev('Banu Ifran conquest of Tamesna', '伊夫兰部征服塔姆斯纳', 'evt.invasion', 1029, 1029, [(BAR, 'affected', '')],
   'Tamim of the Banu Ifran took part of Tamesna from the Barghawata (al-Bakri even says they were annihilated).', '伊夫兰部之塔米姆自巴尔加瓦塔人手中夺取塔姆斯纳之一部（巴克里甚至称其被消灭）。', SRCB, certainty=DI)
ev('Almoravid war against the Barghawata', '穆拉比特人对巴尔加瓦塔之战', 'evt.war', 1058, 1058, [(BAR, 'party', EN_)],
   'The Almoravid leader Abd Allah ibn Yasin fell fighting the Barghawata (July 1058, or 1059); the Almoravids broke them in the following years.', '穆拉比特领袖阿卜杜拉·伊本·亚辛与巴尔加瓦塔人交战阵亡（1058年7月，或1059年）；此后数年穆拉比特人将其击溃。', SRCB, certainty=DI)
# Tlemcen, the Rustamids and the Idrisids
ev('Proclamation of Abu Qurra', '阿布·古拉称哈里发', 'evt.succession', 765, 765, [(TLE, 'party', ST_)],
   'The Sufri Banu Ifran proclaimed Abu Qurra caliph in the central Maghreb.', '苏夫里派伊夫兰部于中马格里布拥阿布·古拉为哈里发。', SRCM, certainty=DI)
ev('Kharijite siege of Tobna and Kairouan', '哈瓦利吉派围攻托布纳与凯鲁万', 'evt.siege', 771, 772, [(TLE, 'party', ''), (ABB, 'party', '')],
   'Abu Qurra\'s Sufris and Ibn Rustam\'s Ibadis besieged the Abbasid governor at Tobna and Kairouan, until Yazid ibn Hatim\'s army restored Abbasid rule in Ifriqiya.',
   '阿布·古拉之苏夫里派与伊本·鲁斯塔姆之伊巴德派围攻托布纳与凯鲁万之阿拔斯总督，至叶齐德·伊本·哈提姆之军恢复阿拔斯对伊夫里基亚之统治。', SRCM)
ev('Election of Ibn Rustam as imam', '伊本·鲁斯塔姆被推为伊玛目', 'evt.election', 777, 777, [(RUS, 'party', ST_)],
   'The Ibadis of the Maghreb elected Abd al-Rahman ibn Rustam imam at Tahert (776/777; Bosworth 778).', '马格里布之伊巴德派于塔赫尔特推阿卜杜勒-拉赫曼·伊本·鲁斯塔姆为伊玛目（776/777年；博斯沃思作778年）。', SRCO)
ev('Proclamation of Idris I at Walila', '伊德里斯一世于瓦利拉受推戴', 'evt.succession', 788, 788, [(IDR, 'party', ST_)],
   'The Awraba Berbers recognised the Alid refugee Idris ibn Abd Allah as their imam at Walila (Volubilis).', '阿乌拉巴柏柏尔人于瓦利拉（瓦卢比利斯）尊阿里后裔流亡者伊德里斯·伊本·阿卜杜拉为伊玛目。', SRCO, sp='', ep='')
ev('Idrisid capture of Tlemcen', '伊德里斯家族取特莱姆森', 'evt.annexation', 789, 789, [(IDR, 'party', ''), (TLE, 'affected', EN_)],
   'Idris I received Tlemcen from Muhammad ibn Khazar of the Maghrawa, who had taken it from the Banu Ifran (789/790).', '伊德里斯一世自马格拉瓦部穆罕默德·伊本·哈扎尔手中接收特莱姆森，后者先已自伊夫兰部夺得该城（789/790年）。', SRCM, certainty=DI)
ev('Division of the Idrisid realm', '伊德里斯国家之分封', 'evt.partition', 828, 828, [(IDR, 'party', PH_)],
   'Muhammad ibn Idris divided the towns of the realm among his brothers as appanages, keeping Fez.', '穆罕默德·伊本·伊德里斯将国中诸城分封予其兄弟，自留非斯。', SRCO, sp='', ep='')
ev('Umayyad conquest of the Idrisids', '倭马亚征服伊德里斯家族', 'evt.invasion', 973, 974, [(COR, 'party', ''), (IDR, 'affected', EN_)],
   'Al-Hakam II\'s general Ghalib besieged al-Hasan ibn al-Qasim in Hajar an-Nasr; he surrendered and was taken to Córdoba (974).', '哈卡姆二世之将加利卜围哈桑·伊本·卡西姆于哈贾尔纳斯尔；其投降并被带往科尔多瓦（974年）。', SRCO, certainty=C)
# the Aghlabids, the Fatimid conquest, Sijilmasa
ev('Grant of Ifriqiya to Ibrahim ibn al-Aghlab', '以伊夫里基亚授予易卜拉欣·伊本·阿格拉布', 'evt.treaty', 800, 800, [(AGH, 'party', ST_), (ABB, 'party', '')],
   'Harun al-Rashid granted Ifriqiya to Ibrahim ibn al-Aghlab and his heirs for a yearly tribute of 40,000 dinars.', '哈伦·拉希德以伊夫里基亚授予易卜拉欣·伊本·阿格拉布及其继承人，岁贡四万第纳尔。', SRCO, certainty=C, sp='', ep='')
ev('Aghlabid invasion of Sicily', '阿格拉布入侵西西里', 'evt.invasion', 827, 827, [(AGH, 'party', PH_), (BYZ, 'affected', '')],
   'Ziyadat Allah I\'s army under the qadi Asad ibn al-Furat landed at Mazara (June 827), beginning the conquest of Sicily.', '兹亚达特·安拉一世之军由法官阿萨德·伊本·富拉特率领于马扎拉登陆（827年6月），征服西西里由此开始。', SRCO, certainty=C, sp='', ep='')
ev('Fatimid conquest of the Maghreb (909)', '法蒂玛征服马格里布（909年）', 'evt.invasion', 909, 909, [(FAT, 'party', ''), (AGH, 'affected', EN_), (RUS, 'affected', EN_), (SIJ, 'affected', PH_)],
   'The Kutama army of the da\'i Abu Abdallah took Raqqada (March 909), destroyed Tahert and took Sijilmasa, freeing the Mahdi Ubayd Allah.', '宣教士阿布·阿卜杜拉之库塔马军取拉卡达（909年3月），毁塔赫尔特，取西吉尔马萨，救出马赫迪欧贝德·安拉。', SRCO, certainty=C, sp='', ep='')
ev('Jawhar\'s capture of Sijilmasa', '焦海尔攻取西吉尔马萨', 'evt.invasion', 958, 958, [(FAT, 'party', ''), (SIJ, 'affected', '')],
   'The Fatimid general Jawhar took Sijilmasa and captured Muhammad ibn Wasul, who had taken the caliphal title.', '法蒂玛将军焦海尔攻取西吉尔马萨，俘自称哈里发之穆罕默德·伊本·瓦苏勒。', SRCO, sp='', ep='')
ev('Maghrawa conquest of Sijilmasa', '马格拉瓦部征服西吉尔马萨', 'evt.invasion', 976, 977, [(SIJ, 'affected', EN_)],
   'Khazrun ibn Fulful of the Maghrawa, allied with Córdoba, took Sijilmasa and sent the head of the last Midrarid to Córdoba.', '与科尔多瓦结盟之马格拉瓦部哈兹伦·伊本·弗卢勒攻取西吉尔马萨，并将末代米德拉尔之首级送往科尔多瓦。', SRCO)
# the Fihrids and the Ibadi imamate
ev('Fihrid seizure of Kairouan', '法赫里家族夺取凯鲁万', 'evt.coup', 745, 745, [(FIH, 'party', ST_), (UMA, 'affected', '')],
   'Abd al-Rahman ibn Habib landed at Tunis and drove the governor Hanzala ibn Safwan from Kairouan.', '阿卜杜勒-拉赫曼·伊本·哈比卜于突尼斯登陆，将总督罕扎拉·伊本·萨夫万逐出凯鲁万。', SRCM, sp='', ep='')
ev('Warfajuma capture of Kairouan', '瓦尔法朱马部攻取凯鲁万', 'evt.invasion', 757, 757, [(FIH, 'affected', EN_)],
   'The Warfajuma Berbers under Asim ibn Jamil took Kairouan and killed Habib ibn Abd al-Rahman (May/June 757).', '阿西姆·伊本·贾米勒所率瓦尔法朱马柏柏尔人攻取凯鲁万，杀哈比卜·伊本·阿卜杜勒-拉赫曼（757年5/6月）。', SRCM, certainty=C, sp='', ep='')
ev('Proclamation of Abu al-Khattab', '阿布·哈塔卜被推为伊玛目', 'evt.election', 757, 757, [(IBA, 'party', ST_)],
   'The Ibadis of the Jabal Nafusa proclaimed Abu al-Khattab imam and took Tripoli.', '纳富萨山之伊巴德派推阿布·哈塔卜为伊玛目，并取的黎波里。', SRCM)
ev('Battle of Tawargha', '塔瓦尔加之战', 'evt.battle', 761, 761, [(IBA, 'party', EN_), (ABB, 'party', '')],
   'Muhammad ibn al-Ash\'ath defeated and killed Abu al-Khattab near Misrata and retook Kairouan for the Abbasids.', '穆罕默德·伊本·阿什阿斯于米苏拉塔附近击败并杀死阿布·哈塔卜，为阿拔斯王朝收复凯鲁万。', SRCM, certainty=C, sp='', ep='')

# ------------------------------------------------------------------ 8. records (exclusions.csv)
X_NEW = []
def X(**kw):
    X_NEW.append(d.add_exclusion(region_id='reg.north_africa', start_precision=CI, end_precision=CI, **kw))
X(name_en='Kingdom of Altava after Garmul (578–c. 683)', name_zh='加尔穆尔之后之阿尔塔瓦王国（578—约683年）', start=578, end=683, outcome='i4', related_polity_id=ALT, source=SRCR,
  reason_en='Tested (S289 D3 a): the rump of the Mauro-Roman kingdom that Camps and the enwiki article place at Altava after Garmul\'s death has no recorded '
  'king for about a century; it rests on undated or provincially dated inscriptions (Iulia Rogatiana of Altava, the Iulii of Volubilis) and the Jedar '
  'tombs, which others assign to another kingdom. A state without a recorded ruler or event in over 25 years fails I4 (the S227 reading); P00261 now '
  'covers Kusaila\'s kingdom (683–688)',
  reason_zh='检验（S289 D3 a）：坎普斯与英文维基条目置于加尔穆尔死后阿尔塔瓦之毛里-罗马王国残余，约一世纪无具名之王；仅凭无纪年或以行省纪年之铭文（阿尔塔瓦之'
  '尤利娅·罗加蒂亚纳，瓦卢比利斯之尤利乌斯诸人）与杰达尔墓群，他人则以之属另一王国。逾25年无具名统治者或事件之国家不符I4（S227读法）；P00261今指库塞拉之王国（683—688年）')
X(name_en='Kingdoms of Ouarsenis and Capsus (postulated, 5th–6th centuries)', name_zh='瓦尔塞尼斯与卡普苏斯王国（推定，5—6世纪）', start=430, end=600, outcome='i4', related_polity_id=MRK, source=SRCR,
  reason_en='Tested (S284 C035): both were proposed by Courtois (1955), Ouarsenis from two remarks of Procopius and the Jedar tombs, Capsus from one remark of '
  'Victor of Vita; no ruler is named, Camps reads Ouarsenis as part of a larger Mauretanian kingdom, and Capsa was Byzantine in the 6th century: i4',
  reason_zh='检验（S284 C035）：二者皆为库尔图瓦（1955年）所推定，瓦尔塞尼斯据普罗科匹厄斯之两处评语与杰达尔墓群，卡普苏斯据维克托·维滕西斯之一语；无一统治者具名，'
  '坎普斯以瓦尔塞尼斯为更大之毛里塔尼亚王国之一部，卡普萨于6世纪属拜占庭：i4')
X(name_en='Laguatan confederation of Tripolitania under Cabaon, Ierna and Carcasan (c. 523–548)', name_zh='卡巴昂、耶尔纳与卡尔卡桑治下的黎波里塔尼亚之拉瓜坦联盟（约523—548年）',
  start=523, end=548, outcome='non_polity', related_polity_id=VAN, source=SRCR,
  reason_en='Tested (S284 C035): the Laguatan (Leuathae, Ilaguas) were a nomadic confederation that raided Cyrenaica and Tripolitania; Cabaon destroyed a Vandal '
  'army (523), and the priest-king Ierna and then Carcasan led them against the Byzantines (544–548). A tribal confederation without a standing '
  'government or territory of its own administration: the S284 reading of tribal confederations (C037, non_polity)',
  reason_zh='检验（S284 C035）：拉瓜坦人（列瓦塔伊人、伊拉瓜斯人）为袭掠昔兰尼加与的黎波里塔尼亚之游牧联盟；卡巴昂歼灭汪达尔军（523年），祭司王耶尔纳及其后之卡尔卡桑'
  '率之对抗拜占庭（544—548年）。无常设政府、亦无自治领土之部落联盟：S284关于部落联盟之读法（C037，non_polity）')
X(name_en='Caliphate of Maysara and the Sufri rising (740–742)', name_zh='马伊萨拉之哈里发国与苏夫里起事（740—742年）', start=740, end=742, outcome='i3', related_polity_id=UMA, source=SRCM,
  reason_en='Tested (S284 C038): Maysara al-Matghari, proclaimed caliph at Tangier (740), was deposed and killed by his own followers within months; his '
  'successor Khalid ibn Hamid won the Battle of the Nobles (740) but the rebels held no defined territory under one government for a year before '
  'their defeat at Kairouan (742). The western Maghreb left free became the Barghawata, Sijilmasa and Tlemcen (S289): i3',
  reason_zh='检验（S284 C038）：马伊萨拉·马特加里于丹吉尔称哈里发（740年），数月内为其部众所废杀；继任者哈立德·伊本·哈米德赢得贵族之战（740年），然起事者在凯鲁万战败'
  '（742年）前未有在一政府下据有确定领土满一年。由此脱离控制之马格里布西部形成巴尔加瓦塔、西吉尔马萨与特莱姆森（S289）：i3')
X(name_en='Warfajuma at Kairouan (757–758)', name_zh='瓦尔法朱马部据凯鲁万（757—758年）', start=757, end=758, outcome='i3', related_polity_id=FIH, source=SRCM,
  reason_en='Tested (S284 C038): the Sufri Warfajuma under Asim ibn Jamil and Abd al-Malik ibn Abi\'l-Ja\'d took Kairouan from the Fihrids (757), plundered it '
  'and were driven out by Abu al-Khattab\'s Ibadis within about a year (758); no government of their own is recorded: i3',
  reason_zh='检验（S284 C038）：阿西姆·伊本·贾米勒与阿卜杜勒-马利克·伊本·阿比·贾德所率苏夫里派瓦尔法朱马部自法赫里家族手中夺取凯鲁万（757年）并加以劫掠，约一年内为'
  '阿布·哈塔卜之伊巴德派所逐（758年）；无其自身政府之记载：i3')
X(name_en='Sulaymanid lordships of Tlemcen and the central Maghreb (c. 814–931)', name_zh='特莱姆森与中马格里布之苏莱曼家族领地（约814—931年）', start=814, end=931, outcome='defer',
  related_polity_id=IDR, source=SRCM,
  reason_en='Tested (S284 C041): descendants of Sulayman, brother of Idris I, held Tlemcen from Idris II\'s conquest (c. 814) and, after Muhammad ibn '
  'Sulayman\'s death, split into lordships at Tlemcen, Arshgul, the Jarawa, Ténès and Suq Ibrahim until the Fatimids took Tlemcen (931). Under S284 R3 a '
  'a branch with its own succession for about 25 years that rules its part as a realm is a polity, but the enwiki article says historians "have few '
  'chronological benchmarks", its ruler list is unreferenced and only two rulers\' coins are known: deferred to the Stage 3 close for a dated list '
  '(Eustache, Encyclopaedia of Islam)',
  reason_zh='检验（S284 C041）：伊德里斯一世之弟苏莱曼之后裔自伊德里斯二世征服（约814年）起据特莱姆森，穆罕默德·伊本·苏莱曼死后分为特莱姆森、阿尔什古勒、贾拉瓦、'
  '泰奈斯与伊卜拉欣集诸领地，至法蒂玛取特莱姆森（931年）。依S284 R3 a，自有继承约25年并以其份地为独立王国之支系即为政权，然英文维基条目称史家“几无年代依据”，'
  '其统治者列表无出处，仅知二主之钱币：暂缓至第三阶段收尾时觅有纪年之列表（厄斯塔什，《伊斯兰百科全书》）')
X(name_en='Rising of Abu Yazid (944–947)', name_zh='阿布·叶齐德起事（944—947年）', start=944, end=947, outcome='i3', related_polity_id=FAT, source=SRCM,
  reason_en='Tested (S284 C044): the Ibadi-Nukkari Abu Yazid ("the man on the donkey") took Kairouan (October 944) and most of Ifriqiya and besieged Mahdia '
  '(945–946), but proclaimed no state order of his own (he called himself shaykh of the believers and promised an elected imam) and his hold changed '
  'with the campaigns until al-Mansur defeated him (946) and he died a prisoner (August 947): the guerrilla-zone reading of the v1.57 note, i3',
  reason_zh='检验（S284 C044）：伊巴德-努卡里派之阿布·叶齐德（“骑驴者”）取凯鲁万（944年10月）与伊夫里基亚大部，围马赫迪耶（945—946年），然未宣告自身之国家秩序'
  '（自称信士之长老，许以推选之伊玛目），其控制随战事变动，至曼苏尔将其击败（946年），其被俘而死（947年8月）：v1.57注之游击区读法，i3')

# ------------------------------------------------------------------ 9. relations; administrations (W10)
d.delete_relation(MRK, ALT, 'succeeded_by', '578', reason='S289 D3 a: P00261 now covers Kusaila\'s kingdom (683–688), not a rump state of 578', source=SRCR)
for f_, t_, typ, s_, e_, cert, nen, nzh in [
        (VAN, BYZ, 'merged_into', 534, '', C, 'Belisarius conquered the kingdom, which became the praetorian prefecture of Africa', '贝利撒留征服王国，其地成为阿非利加禁卫军辖区'),
        (AUR, VAN, 'split_from', 484, '', PR, 'The Aurès broke away from the Vandals under Huneric', '奥雷斯于胡内里克时脱离汪达尔人'),
        (AUR, BYZ, 'merged_into', 539, '', PR, 'Solomon conquered the Aurès', '所罗门征服奥雷斯'),
        (ALT, UMA, 'merged_into', 688, '', DI, 'Zuhayr ibn Qays defeated Kusaila and reoccupied Kairouan', '祖海尔·伊本·盖斯击败库塞拉，重占凯鲁万'),
        (KAH, UMA, 'merged_into', 703, '', DI, 'Hassan ibn al-Nu\'man conquered the Aurès and Ifriqiya', '哈桑·伊本·努曼征服奥雷斯与伊夫里基亚'),
        (DOR, VAN, 'split_from', 510, '', DI, 'Guenfan\'s Frexes took the Dorsale from the Vandals', '古恩凡之弗雷克斯部自汪达尔人手中夺取多尔萨勒'),
        (DOR, BYZ, 'vassal_of', 534, 543, PR, 'Antalas an ally of the empire on subsidies, keeping his own army', '安塔拉斯受帝国资助为盟友，保有自身军队'),
        (HOD, BYZ, 'merged_into', 539, '', DI, 'Solomon brought the Hodna back under the empire', '所罗门使霍德纳复归帝国'),
        (NEK, COR, 'vassal_of', 917, 1015, DI, 'Salih III and his successors acknowledged the Umayyad caliph of Córdoba', '萨利赫三世及其继承者承认科尔多瓦倭马亚哈里发'),
        (TLE, IDR, 'merged_into', 789, '', DI, 'Tlemcen passed to Idris I through the Maghrawa', '特莱姆森经马格拉瓦部归伊德里斯一世'),
        (RUS, FAT, 'merged_into', 909, '', C, 'The Fatimid da\'i took Tahert', '法蒂玛宣教士攻取塔赫尔特'),
        (IDR, FAT, 'vassal_of', 917, 938, PR, 'Fez a Fatimid tributary under Musa ibn Abi\'l-Afiya', '非斯在穆萨·伊本·阿比·阿菲亚治下向法蒂玛纳贡'),
        (IDR, COR, 'merged_into', 974, '', C, 'Al-Hasan ibn al-Qasim surrendered to the Umayyads', '哈桑·伊本·卡西姆降于倭马亚'),
        (AGH, ABB, 'vassal_of', 800, 909, C, 'The caliph\'s name in the khutba and a yearly tribute (I1: nominal suzerainty)', '呼图白中保留哈里发之名并岁贡（I1：名义宗主权）'),
        (FIH, UMA, 'split_from', 745, '', PR, 'Abd al-Rahman ibn Habib seized Kairouan from the caliph\'s governor', '阿卜杜勒-拉赫曼·伊本·哈比卜夺凯鲁万于哈里发总督之手'),
        (IBA, ABB, 'merged_into', 761, '', C, 'Ibn al-Ash\'ath reconquered Tripolitania and Kairouan', '伊本·阿什阿斯收复的黎波里塔尼亚与凯鲁万'),
        (SIJ, FAT, 'vassal_of', 909, 943, PR, 'The Midrarids under Fatimid overlordship', '米德拉尔家族在法蒂玛宗主权下')]:
    d.add_relation(f_, t_, typ, start=s_, end=e_, certainty=cert, source=SRC[f_], note_en=nen, note_zh=nzh)
ADM = []
for nm, nz, typ, s_, e_, ids, nat, cc, cert, nen, nzh, src in [
        ('Vandal Sardinia, Corsica and the Balearics (c. 455–533)', '汪达尔之撒丁、科西嘉与巴利阿里群岛（约455—533年）', 'colony', 455, 533, VAN, '', 'ITA;FRA;ESP', PR,
         'The western islands taken by Gaiseric after 455 and governed from Carthage (Sicily largely ceded to Odoacer in 476), until Sardinia\'s governor Godas revolted and Belisarius\' men took the islands (533).',
         '盖萨里克于455年后夺取并由迦太基治理之西地中海诸岛（西西里大部于476年让予奥多亚克），至撒丁总督戈达斯叛变与贝利撒留部众取诸岛（533年）。', SRCV),
        ('Byzantine Africa: the praetorian prefecture and the Exarchate of Africa (534–698)', '拜占庭之阿非利加：禁卫军辖区与阿非利加总督区（534—698年）', 'colony', 534, 698, BYZ, VAN, 'TUN;DZA;LBY;MAR', C,
         'The Vandal kingdom\'s lands as the praetorian prefecture of Africa (534) and from c. 591 the Exarchate of Carthage, with the Moorish kingdoms beside it, until the Arab capture of Carthage (698); Septem held to c. 709.',
         '汪达尔王国之地为阿非利加禁卫军辖区（534年），约591年起为迦太基总督区，旁有摩尔诸王国，至阿拉伯人攻取迦太基（698年）；塞普滕守至约709年。', SRCV),
        ('Umayyad and Abbasid Ifriqiya under appointed governors (670–800)', '倭马亚与阿拔斯任命总督治下之伊夫里基亚（670—800年）', 'colony', 670, 800, ';'.join((UMA, ABB)), '', 'TUN;DZA;LBY', C,
         'Ifriqiya from the foundation of Kairouan under governors appointed and recalled by the caliphs (X1171), interrupted by Kusaila (683–688), the Kahina (698–703), the Fihrids (745–757) and the Ibadi imamate (757–761), until the Aghlabid grant.',
         '自建凯鲁万起由哈里发任免之总督治理之伊夫里基亚（X1171），其间为库塞拉（683—688年）、卡希娜（698—703年）、法赫里家族（745—757年）与伊巴德派伊玛目国（757—761年）所中断，至阿格拉布之封授。', SRCM)]:
    kw = dict(name_zh=nz, end=e_, start_precision=CI if s_ == 455 else '', certainty=cert, present_day_codes=cc, note_en=nen, note_zh=nzh)
    if nat:
        kw['native_polity_id'] = nat
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=src, **kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24); flags (§7c): none attested
for pid_, name, rel_, q, nen, nzh in [
        (VAN, 'Vandal Kingdom', 'same', 'Q10416611', 'Snapshots 439 to 533 (85.0 to 271.2 thousand km²); the data has 409–534 (date_check: the layer starts at Carthage)', '快照439—533年（8.50万至27.12万平方公里）；本数据为409—534年（date_check：图层始于取迦太基）'),
        (VAN, 'Vandals', 'part', 'Q42211', 'The migrating people 337 to 438 (31.8 to 420.5 thousand km²); its 409–438 snapshots are this kingdom in Hispania and Africa', '迁徙之民族337—438年（3.18万至42.05万平方公里）；其409—438年之快照即本王国在西班牙与非洲时期'),
        (NEK, 'Emirate of Nekor', 'same', 'Q1709337', 'Snapshots 750 to 1027 (6.8 to 7.4 thousand km²); the data has 710–c. 1015 (date_check)', '快照750—1027年（0.68万至0.74万平方公里）；本数据为710—约1015年（date_check）'),
        (BAR, 'Barghawata Conference', 'same', 'Q808139', 'Snapshots 793 to 1065 (36.3 to 38.1 thousand km²); the layer\'s Wikidata link points to Casablanca (Q7903); the data has 744–1058 (date_check)', '快照793—1065年（3.63万至3.81万平方公里）；图层之维基数据链接指向卡萨布兰卡（Q7903）；本数据为744—1058年（date_check）'),
        (RUS, 'Rustamid dynasty', 'same', 'Q940123', 'Snapshots 778 to 910 (469.8 thousand km², the whole Ibadi sphere); the data has 777–909', '快照778—910年（46.98万平方公里，整个伊巴德派范围）；本数据为777—909年'),
        (IDR, 'Idrisids', 'same', 'Q431575', 'Snapshots 793 to 979 (194.5 and 194.2 thousand km², not reduced to the Rif after 927); the data has 788–974 (date_check)', '快照793—979年（19.45万与19.42万平方公里，927年后未缩至里夫）；本数据为788—974年（date_check）'),
        (AGH, 'Aghlabid Dynasty', 'same', 'Q207600', 'Snapshots 800 to 910 (246.4 to 252.5 thousand km²); the data has 800–909', '快照800—910年（24.64万至25.25万平方公里）；本数据为800—909年'),
        (FIH, 'Fihrids', 'same', 'Q5448100', 'Snapshots 750 to 756 (145.6 to 251.3 thousand km²); the data has 745–757 (date_check)', '快照750—756年（14.56万至25.13万平方公里）；本数据为745—757年（date_check）'),
        (IBA, 'Kharijites', 'same', 'Q189570', 'Snapshots 751–754 (105.8) and 757–762 (251.0 thousand km²); the 757–762 snapshots are this imamate, the earlier one the Sufri risings; the data has 757–761', '快照751—754年（10.58万）与757—762年（25.10万平方公里）；757—762年之快照即本伊玛目国，前者为苏夫里起事；本数据为757—761年')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with anchors no. 20 (Roman Principate) and the Ptolemaic and Carthaginian phases graded in S288.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
LT = g('C', 'Late Roman farming, building and ironworking of the period.', '当时之晚期罗马农耕、营建与冶铁。')
IT = g('C', 'Early Islamic Maghrebi farming, irrigation and building of the period.', '当时早期伊斯兰马格里布之农耕、灌溉与营建。')
BT = g('C', 'Berber farming, herding and ironworking of the period.', '当时柏柏尔之农牧与冶铁。')
RT = {
  VAN: [CC(L('plunder and Baetic estates.', '掠夺与贝提卡庄园。'), g('B', 'Defeated Castinus; sacked Seville and Cartagena.', '击败卡斯提努斯；洗劫塞维利亚与卡塔赫纳。'), L('few records.', '记载甚少。'), LT,
           g('C', 'A migrating people under a king.', '国王统领之迁徙民族。'), g('D', 'A people on the move amid war.', '战乱中迁徙之民。')),
        CC(g('C', 'Conquered provinces in war.', '战争中被征服之行省。'), g('A', 'Took Hippo and won coastal Numidia from Rome.', '攻取希波，自罗马手中夺得沿海努米底亚。'), g('C', 'Augustine died in besieged Hippo.', '奥古斯丁卒于被围之希波。'), LT,
           g('C', 'Federate kingship by treaty.', '依条约之同盟王权。'), g('D', 'Siege, flight and confiscations.', '围城、逃亡与没收。')),
        CC(g('A', 'Africa\'s grain, olive oil and red slip ware trade.', '非洲之谷物、橄榄油与红陶贸易。'), g('S', 'Sacked Rome and destroyed two imperial armadas.', '洗劫罗马并摧毁两支帝国舰队。'),
           g('B', 'Latin letters continued at Carthage.', '迦太基之拉丁文学延续。'), g('B', 'A war fleet with fire ships.', '配有火船之战舰队。'), g('B', 'Seniority succession law; Roman administration kept.', '长幼继承法；保留罗马行政。'),
           g('C', 'Nicene clergy exiled; estates confiscated.', '尼西亚派教士被逐；庄园被没收。')),
        CC(g('B', 'Prosperous trade; own coinage from 477.', '贸易繁荣；477年起自铸钱币。'), g('C', 'Lost the inland to the Moors; defeated by Cabaon.', '内陆失于摩尔人；败于卡巴昂。'),
           g('B', 'The Latin Anthology poets and Fulgentius.', '《拉丁诗集》诗人与富尔根提乌斯。'), LT, g('B', 'A stable court at Carthage.', '迦太基之稳定宫廷。'), g('C', 'Huneric\'s persecution (483–484).', '胡内里克之迫害（483—484年）。')),
        CC(g('B', 'Trade continued.', '贸易延续。'), g('D', 'Defeated by the Frexes; conquered by Belisarius.', '败于弗雷克斯部；为贝利撒留所征服。'), g('B', 'Nicene synods restored under Hilderic.', '希尔德里克时恢复尼西亚派宗教会议。'), LT,
           g('C', 'A coup (530) and a usurper king.', '政变（530年）与篡位之王。'), g('C', 'Religious toleration, then war.', '宗教宽容，继而战争。'))],
  MRK: [CC(L('towns and farms of inland Mauretania.', '毛里塔尼亚内陆之城镇与农庄。'), g('C', 'Wars with the Vandals.', '与汪达尔人之战。'), g('B', 'Latin inscriptions and churches at Altava.', '阿尔塔瓦之拉丁铭文与教堂。'), LT,
           g('B', 'Prefects and procurators over the towns.', '设长官与财务官治理诸城。'), OR),
        CC(g('C', 'Tribute and coinage under Mastigas.', '马斯提加斯时之贡赋与钱币。'), g('B', 'Garmul killed three Byzantine generals.', '加尔穆尔杀拜占庭三将。'), g('C', 'Jedar tombs and Latin epitaphs.', '杰达尔墓与拉丁墓志。'), LT,
           L('an unknown succession after Mastigas.', '马斯提加斯之后继承不明。'), g('C', 'War and Gennadius\' terror (577–578).', '战争与盖纳迪乌斯之恐怖（577—578年）。'))],
  AUR: [CC(L('mountain farming.', '山区农耕。'), g('B', 'Held the Aurès against Vandals and, until 539, Byzantines.', '据奥雷斯抵御汪达尔人，至539年抵御拜占庭。'), g('C', 'Masties\' Christian epitaph.', '马斯提斯之基督教墓志。'), BT,
           L('a dux and imperator over tribes.', '统辖诸部之统领兼皇帝。'), OR)],
  ALT: [CC(L('Ifriqiya in war.', '战乱中之伊夫里基亚。'), g('A', 'Killed Uqba and drove the Arabs from Ifriqiya.', '杀乌克巴，逐阿拉伯人出伊夫里基亚。'), L('few records.', '记载甚少。'), BT,
           L('a Berber king at Kairouan.', '居凯鲁万之柏柏尔国王。'), g('C', 'War and resettlement.', '战争与迁移。'))],
  KAH: [CC(L('mountain farming and herding.', '山区农牧。'), g('B', 'Resisted Hassan\'s advance into the Aurès.', '抵御哈桑进入奥雷斯。'), L('few records.', '记载甚少。'), BT, L('a queen over a tribal coalition.', '统领部落联盟之女王。'), OR),
        CC(g('D', 'Scorched-earth destruction of the plains.', '焦土政策毁坏平原。'), g('A', 'Defeated Hassan at the Meskiana.', '于梅斯基亚纳击败哈桑。'), L('few records.', '记载甚少。'), BT,
           L('a coalition from the Aurès to Ghadames.', '自奥雷斯至古达米斯之联盟。'), g('D', 'The townspeople turned against her policy.', '城镇居民反对其政策。'))],
  DOR: [CC(L('pastoral and upland farming.', '畜牧与高地农耕。'), g('B', 'Destroyed Hilderic\'s army (530).', '歼灭希尔德里克之军（530年）。'), L('few records.', '记载甚少。'), BT, L('a confederation of two tribes.', '两部之联盟。'), OR),
        CC(g('C', 'Imperial subsidies.', '帝国资助。'), g('A', 'Won at Cillium and Thacia; defeated in 548.', '胜于锡利乌姆与塔基亚；548年战败。'), L('few records.', '记载甚少。'), BT,
           g('C', 'An ally, then a rebel chief.', '先为盟友，后为叛酋。'), g('C', 'Years of war in Byzacena.', '拜扎凯纳之连年战争。'))],
  HOD: [CC(L('the Hodna basin.', '霍德纳盆地。'), g('C', 'An ally, then a rebel, of short standing.', '短暂之盟友，后为叛者。'), L('few records.', '记载甚少。'), BT, L('a Moorish king.', '摩尔人国王。'), OR)],
  NEK: [CC(L('a coastal fief.', '沿海封地。'), L('local wars with the tribes.', '与诸部之地方战争。'), g('C', 'The conversion of the Rif.', '里夫之改宗。'), IT, g('C', 'A grant holder deposed and recalled.', '被废又复位之封地持有者。'), OR),
        CC(g('B', 'Rif ports and trade with al-Andalus.', '里夫诸港与对安达卢斯之贸易。'), g('C', 'Put down the Ghomara revolt.', '平定戈马拉部起事。'), g('C', 'A walled town with mosque and baths.', '有清真寺与浴场之城墙城镇。'), IT,
           g('C', 'Emirs at war with their brothers.', '与兄弟交战之埃米尔。'), OR),
        CC(g('C', 'Trade after the Viking sack.', '维京洗劫后之贸易。'), g('D', 'Sacked by the Vikings; the emir killed by the Fatimids.', '为维京人所洗劫；埃米尔为法蒂玛所杀。'), L('few records.', '记载甚少。'), IT,
           g('C', 'Revolts of the emir\'s kin.', '埃米尔亲族之起事。'), OR),
        CC(g('C', 'A small Mediterranean emirate.', '地中海小埃米尔国。'), g('D', 'Destroyed in 929 and occupied in 935.', '929年被毁，935年被占。'), g('C', 'Maliki learning under Jurthum.', '朱尔图姆时之马利基派学术。'), IT,
           g('C', 'Emirs installed and killed in turn.', '埃米尔迭立迭杀。'), g('C', 'Repeated destruction of the town.', '城镇屡遭毁坏。'))],
  BAR: [CC(L('farming and herding on the Tamesna plain.', '塔姆斯纳平原之农牧。'), L('few recorded wars.', '战事记载甚少。'), g('B', 'A Quran in Berber and a new religion.', '柏柏尔语《古兰经》与新宗教。'), BT,
           L('kings of a tribal confederation.', '部落联盟之国王。'), OR),
        CC(g('B', 'A prosperous plain with defended villages (Britannica).', '有设防村落之富庶平原（大英百科）。'), g('B', 'Yunus\' wars of conversion.', '尤努斯之传教战争。'), g('C', 'The religion made official.', '定其教为官方宗教。'), BT,
           g('C', 'A king over 29 tribes.', '统辖29部之国王。'), g('C', 'Forced conversion with mass killings.', '强迫改宗并大规模杀戮。')),
        CC(g('B', 'Grain and herds of Tamesna.', '塔姆斯纳之谷物与畜群。'), g('B', 'Held off the Banu Ifran and killed Ibn Yasin.', '抵御伊夫兰部并杀伊本·亚辛。'), g('C', 'Zammur\'s account of the religion.', '扎穆尔对其宗教之叙述。'), BT,
           L('kings of a tribal confederation.', '部落联盟之国王。'), OR)],
  TLE: [CC(L('Tlemcen and its plain.', '特莱姆森及其平原。'), g('B', 'A large Sufri host besieged Kairouan.', '庞大之苏夫里军围攻凯鲁万。'), g('C', 'Tlemcen (Agadir) founded on Pomaria.', '于波马里亚旧址建特莱姆森（阿加迪尔）。'), BT,
           L('a tribal caliphate without a dynasty.', '无王朝之部落哈里发国。'), OR)],
  RUS: [CC(g('B', 'Tahert a terminus of the caravan trade.', '塔赫尔特为商队贸易终点。'), g('C', 'War with Tripoli, peace with the Aghlabids.', '与的黎波里交战，与阿格拉布议和。'), g('B', 'Ibadi scholarship and the al-Ma\'sumah library.', '伊巴德派学术与马苏玛图书馆。'), IT,
           g('B', 'An elected imamate with judges and treasury.', '有法官与国库之推选伊玛目制。'), g('B', 'A tolerant, cosmopolitan city.', '宽容之国际性城市。')),
        CC(g('B', '"The Iraq of the Maghrib."', '“马格里布之伊拉克”。'), L('few recorded wars.', '战事记载甚少。'), g('A', 'Aflah\'s learning; Tahert a centre of Ibadi scholarship.', '阿弗拉赫之学识；塔赫尔特为伊巴德派学术中心。'), IT,
           g('B', 'Stable imamate with Cordoban subsidies.', '受科尔多瓦资助之稳定伊玛目制。'), g('B', 'Christians and Kharijite sects lived together.', '基督徒与哈瓦利吉诸派共处。')),
        CC(g('C', 'Trade continued amid strife.', '纷争中贸易延续。'), g('D', 'Destroyed by the Fatimids.', '为法蒂玛所灭。'), g('B', 'Abu al-Yaqzan\'s forty works.', '阿布·亚克赞之四十部著作。'), IT,
           g('C', 'Disputed successions and schisms.', '继承之争与教派分裂。'), g('C', 'Civil strife at Tahert.', '塔赫尔特之内乱。'))],
  IDR: [CC(L('a new state among the tribes.', '诸部间之新国家。'), g('B', 'Took Tlemcen and the north of Morocco.', '取特莱姆森与摩洛哥北部。'), g('C', 'Islam spread among the Berbers.', '伊斯兰教传入柏柏尔人。'), IT,
           g('C', 'A regency for a posthumous heir.', '为遗腹子摄政。'), OR),
        CC(g('B', 'Fez founded; dirhams minted.', '建非斯；铸迪尔汗。'), g('B', 'Held the north against the Kharijites.', '据北部抵御哈瓦利吉派。'), g('B', 'Fez settled by Andalusi and Kairouani families.', '安达卢斯与凯鲁万家族迁居非斯。'), IT,
           g('B', 'A centralised imamate at Fez.', '非斯之集权伊玛目国。'), OR),
        CC(g('B', 'Fez and the Sijilmasa route.', '非斯与西吉尔马萨商路。'), g('C', 'Branches at war.', '诸支交战。'), g('A', 'The Qarawiyyin mosque founded (859).', '建卡鲁因清真寺（859年）。'), IT,
           g('C', 'Appanages weakening the centre.', '封地削弱中央。'), OR),
        CC(g('C', 'Tribute to the Fatimids.', '向法蒂玛纳贡。'), g('D', 'Fez lost to the Miknasa.', '非斯失于米克纳萨。'), L('few records.', '记载甚少。'), IT, g('D', 'Tributary emirs and a failed restoration.', '纳贡之埃米尔与复国失败。'), OR),
        CC(L('the Rif and Asilah.', '里夫与艾西拉。'), g('C', 'Held the Rif between two caliphates.', '于两哈里发国之间据里夫。'), L('few records.', '记载甚少。'), IT, g('C', 'A mountain principality.', '山地公国。'), OR)],
  AGH: [CC(g('A', 'Gold dinars and the Abbasid tribute paid.', '铸金第纳尔并纳阿拔斯之贡。'), g('C', 'Revolts of the Arab jund.', '阿拉伯驻军之叛乱。'), g('B', 'Al-Abbasiyya palace city.', '阿拔斯亚宫城。'), IT,
           g('B', 'A hereditary emirate with its own officials.', '自任官员之世袭埃米尔国。'), g('C', 'Jund mutinies.', '驻军哗变。')),
        CC(g('A', 'Ifriqiya\'s grain and trade with Sicily.', '伊夫里基亚之谷物与对西西里贸易。'), g('A', 'Conquered most of Sicily and raided Italy.', '征服西西里大部并袭掠意大利。'),
           g('A', 'The Great Mosque of Kairouan rebuilt.', '重建凯鲁万大清真寺。'), g('B', 'Reservoirs and fortified ribats.', '蓄水池与设防之里巴特。'), g('B', 'Emirs with a navy and a qadi\'s court.', '拥海军与法官法庭之埃米尔。'), g('B', 'Prosperity in the towns.', '城镇繁荣。')),
        CC(g('B', 'Prosperous until the Kutama war.', '库塔马战争前繁荣。'), g('B', 'Took Syracuse and Taormina; lost to the Kutama.', '取叙拉古与陶尔米纳；败于库塔马。'), g('B', 'Raqqada\'s palaces.', '拉卡达之宫殿。'), g('B', 'The Aghlabid reservoirs of Kairouan.', '凯鲁万之阿格拉布蓄水池。'),
           g('C', 'Ibrahim II\'s violent rule.', '易卜拉欣二世之暴政。'), g('C', 'Massacres under Ibrahim II.', '易卜拉欣二世时之屠杀。'))],
  FIH: [CC(L('Ifriqiya in civil war.', '内战中之伊夫里基亚。'), g('C', 'Campaigns against the Berbers and Sicily.', '征讨柏柏尔人与西西里。'), L('few records.', '记载甚少。'), IT, g('C', 'A family autocracy at war with itself.', '自相残杀之家族专制。'), g('C', 'Murders within the house.', '家族内之谋杀。'))],
  IBA: [CC(L('Tripolitania and Kairouan.', '的黎波里塔尼亚与凯鲁万。'), g('B', 'Took Tripoli and Kairouan.', '取的黎波里与凯鲁万。'), g('C', 'The first Ibadi imamate of the Maghreb.', '马格里布第一个伊巴德派伊玛目国。'), IT,
           g('C', 'An elected imam with governors.', '有总督之推选伊玛目。'), g('C', 'Order restored after the Warfajuma.', '瓦尔法朱马之后恢复秩序。'))],
  SIJ: [CC(L('a new caravan town.', '新兴商队城镇。'), L('no recorded wars.', '无战事记载。'), L('few records.', '记载甚少。'), IT, L('an elected Sufri leader.', '推选之苏夫里派首领。'), OR),
        CC(g('B', 'Gold trade with Ghana.', '与加纳之黄金贸易。'), L('few recorded wars.', '战事记载甚少。'), L('few records.', '记载甚少。'), IT, L('hereditary emirs.', '世袭埃米尔。'), OR),
        CC(g('A', 'The northern terminus of the gold trade.', '黄金贸易之北端终点。'), g('C', 'A succession war (867).', '继承之战（867年）。'), L('few records.', '记载甚少。'), IT, g('C', 'Disputed successions.', '继承之争。'), OR),
        CC(g('B', 'The gold trade continued (Ibn Hawqal).', '黄金贸易延续（伊本·豪盖勒）。'), g('D', 'Taken by the Fatimids.', '为法蒂玛所取。'), L('few records.', '记载甚少。'), IT, g('C', 'Vassal emirs.', '藩属埃米尔。'), OR),
        CC(g('B', 'Gold minted at Sijilmasa.', '西吉尔马萨铸金。'), g('D', 'Taken by Jawhar, then by the Maghrawa.', '为焦海尔所取，继而为马格拉瓦部所取。'), L('few records.', '记载甚少。'), IT,
           g('C', 'A caliphal claim and a vassal restoration.', '自称哈里发与藩属复位。'), OR)]}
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
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_NEW, '| administrations', ADM)
