"""S256 — S3-G11-B6: migration-period kingdoms and Lombard Italy (standards v1.58; S250 screening, batch plan B6).
Treats the Kingdom of the Suebi (P00204), the Visigothic Kingdom (P00207), the Kingdom of the Gepids (P00216), the Kingdom of
Odoacer (P00221), the Ostrogothic Kingdom (P00229), the Kingdom of the Lombards (P00257), the Duchy of Spoleto (P00258) and the
Duchy (Principality) of Benevento (P00260); adds the Kingdom of Italy, 855–962 (screening C056). Tests C039 (the Visigoths before
418, D1 a: recorded i3), C040 (the Pannonian Ostrogoths, D2 a: start of P00229 at 454; the Alans in Lusitania recorded i4) and
C043 (the Lombards north of the Danube and in Pannonia, D3 a: start of P00257 at c. 510). Every legacy ruler row checked against
the enwiki lists with an independent source; re-phasing, dated attributes, present-day codes, per-phase measures, events, the
flag check (none attested), administrations for the Byzantine provinces over these polities' land (C044, W10), crosswalk
(Cliopatria v0.21, cloned 2026-11-21) and ratings (rubric v2.1).
PROPOSED 2026-11-21 (S256). Report notes/sessions/2026-11-21-S256-G11-B6.md. Templates: changes/S255_G11_B5.py, changes/S253_G11_B3.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Visigothic start (C039): 'a' 418, the settlement in Aquitaine; Alaric I to Wallia (395–418) recorded i3, nominal start 395 |
     'b' 413, Athaulf's hold on Narbonne and Toulouse (+1 phase, +3 rulers).
  D2 Ostrogothic start (C040): 'a' 454, the Amal kingdom in Pannonia after the Nedao; the Balkan years 473–489 one migration
     without collapse (§3.2) | 'b' 489/493 kept (Italy only); the Pannonian and Balkan years a note (−2 phases, −2 rulers).
  D3 Lombard start (C043): 'a' c. 510, Wacho's kingdom north of the Danube, Pannonia from 546 (§3.2) | 'b' 568 kept (−2 phases, −4 rows).
  D4 Benevento under royal impositions (733–742, 758–774): 'a' phases of one polity (the S2 reading kept) | 'b' I5 V1 applied:
     the duchy ends in 758 and the principality of 774–900 is a new polity.
  D5 Kingdom of Italy, 888–962: 'a' one polity from 855 (personal unions 875–887, 900–905, 922–926; vassal of Otto I 952–961) |
     'b' two polities, the Carolingian kingdom 855–888 and the kingdom of the national kings 888–962.
  D6 Byzantine provinces (C044, W10): 'a' administrations for the exarchate, Rome, Naples, Sicily and the south, and Benevento's
     gap | 'b' none (provinces of a polity in the data need no row).

Run from the repo root:  python changes/S256_G11_B6.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S256')
DATE = '2026-11-21'
W = 'enwiki'
SE = 'reg.south_europe'
CLIO = 'cliopatria'
SUE, VIS, GEP, ODO, OST, LOM, SPO, BEN = 'P00204', 'P00207', 'P00216', 'P00221', 'P00229', 'P00257', 'P00258', 'P00260'
BYZ, FRA, MFR, EFR, WFR, AVA, UMA, CAP, SAL, PAP, NAP, LBU, UBU, PRO, WRE, AGH = (
    'P00176', 'P00225', 'P00337', 'P00338', 'P00339', 'P00256', 'P00286', 'P00352', 'P00346', 'P00317', 'P00287', 'P02067', 'P00404',
    'P02066', 'P00191', 'P00325')
TAG = ('S3-G11-B6 (S256): ', 'S3-G11-B6（S256）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
KING, QUEEN, DUKE, PRINCE, REG = 'title.king', 'title.queen', 'title.duke_gongjue', 'title.prince', 'title.regent'
MON, RIV, RGT = 'monarch', 'rival_claimant', 'regent'

# ------------------------------------------------------------------ sources (2026-11-21)
S = dict(
    BR_VIS=('britannica_visigoth', 'Encyclopaedia Britannica, "Visigoth" (read through a search extract, S256)', 'https://www.britannica.com/topic/Visigoth',
            'Theodoric I the first Visigothic leader properly a monarch; the Gallic kingdom with its capital at Toulouse at its widest under Euric; Vouillé (507) left Septimania with Narbonne; Spain ruled from Toledo until the Muslims destroyed the kingdom in 711.'),
    ZEU=('zeumer_westgoth_chronology', 'K. Zeumer, "Die Chronologie der Westgothenkönige des Reiches von Toledo", Neues Archiv 27 (1902), as transcribed on de.wikisource (read through a search extract, S256)',
         'https://de.wikisource.org/wiki/Seite:Die_Chronologie_der_Westgothenk%C3%B6nige_des_Reiches_von_Toledo.pdf/34',
         'Reigns from Theudis to Liuva II with day ranges: Theudis 531–548, Theudisclus 548–549, Agila 549–555, Leovigild 568–586, Reccared I 586–601, Liuva II 601–603.'),
    TAC=('tacitus_regents', 'Ö. Martinsson, Tacitus Historical Atlas, "Regents": Visigoths, Suevi and Benevento (tacitus.nu; read through search extracts, S256)',
         'https://www.tacitus.nu/historical-atlas/regents/iberian/visigoths.htm',
         'Independent compiled king lists: the Visigoths 395–720 (Chintila 636–640, Tulga 640–642, Chindasuinth 642–653), the Suevi 409–585 (the unknown period 469–520) and Benevento.'),
    BR_SUE=('britannica_suebi', 'Encyclopaedia Britannica, "Suebi" and the related print article on the Suebic kings (read through search extracts, S256)', 'https://www.britannica.com/topic/Suebi',
            'Some Suebi entered Spain in 409 and settled in Gallaecia; defeated by the Visigoths under Theodoric II in 456; remnants under Maldras (456–460) and rival kings until about 585, when the kingdom was annexed to the Visigothic state.'),
    BR_GEP=('britannica_gepidae', 'Encyclopaedia Britannica, "Gepidae" (read through a search extract, S256)', 'https://www.britannica.com/topic/Gepidae',
            'In 454 the Gepidae and other tribes defeated the Huns on the Nedao; intermittent wars with the Lombards from 536 to about 567, when a coalition of Lombards and Avars crushed them.'),
    BONA=('bona_gepids', 'I. Bóna, "The Kingdom of the Gepids", in B. Köpeczi (ed.), History of Transylvania I (Budapest 1994; Hungarian Electronic Library, read through a search extract, S256)',
          'https://www.mek.oszk.hu/03400/03407/html/33.html', 'Ardaric\'s victory at the Nedao; the Gepid kingdom in Transylvania and the Tisza plain until the Avar conquest of 567–568.'),
    BR_ODO=('britannica_odoacer', 'Encyclopaedia Britannica, "Odoacer", with the 1911 Encyclopaedia Britannica article (LacusCurtius; read through search extracts, S256)', 'https://www.britannica.com/biography/Odoacer',
            'King of Italy 476–493: proclaimed king by his troops on 23 August 476; took Dalmatia after Nepos\' murder; destroyed the Rugian kingdom (487); died at Ravenna on 15 March 493.'),
    BR_OST=('britannica_ostrogoth', 'Encyclopaedia Britannica, "Ostrogoth", with the 1911 Encyclopaedia Britannica article "Theodoric" (LacusCurtius; read through search extracts, S256)', 'https://www.britannica.com/topic/Ostrogoth',
            'After the collapse of the Hun empire the Ostrogoths moved to Moesia (c. 475–488) and then to Italy; in 473 Theudemir invaded Moesia and Macedonia and obtained a settlement near Thessalonica; Theodoric king of Italy 493–526.'),
    BR_LOM=('britannica_lombard', 'Encyclopaedia Britannica, "Lombard (people)", "Alboin" and "Italy: Lombards and Byzantines; The Lombard kingdom, 584–774" (read through search extracts, S256)', 'https://www.britannica.com/topic/Lombard-people',
            'By the end of the 5th century the Lombards were north of the Danube; a new royal dynasty begun by Audoin in 546; Alboin succeeded about 565; Spoleto and Benevento "best considered independent states"; between 616 and 712 the Bavarian dynasty dominated the succession, Rothari and Grimoald marrying into it.'),
    LIV_LOM=('livius_langobards', 'livius.org (J. Lendering), "Langobards (Lombards)" (read through a search extract, S256)', 'https://www.livius.org/articles/people/langobards-lombards/',
             '508: king Wacho captures Vindobona and conquers parts of Pannonia; 540: death of Wacho, Audoin king; 568: Alboin invades Italy.'),
    WH_LOM=('worldhistory_lombards', 'World History Encyclopedia, "Lombards" (after G. Halsall, Barbarian Migrations; read through a search extract, S256)', 'https://www.worldhistory.org/Lombards',
            'c. 526 the first "definitely historical king", Wacho, reigned over the Lombards (Halsall); Audoin reigned 546–560 in Pannonia; Alboin led the Lombards into Italy in 568.'),
    BR_ITA=('britannica_italy_kings', 'Encyclopaedia Britannica, "Italy: The reign of Berengar I", "Berengar" and "Berengar II" (read through search extracts, S256)', 'https://www.britannica.com/place/Italy/The-reign-of-Berengar-I',
            'Berengar I elected king in 888, emperor from 915, died 924; Berengar II king of Italy from 950; Otto I assumed the title of king of the Lombards (951) and made Berengar his vassal (952).'),
    UNIVE=('unive_italia_bizantina', 'S. Cosentino, "Andar per l\'Italia bizantina" (Università Ca\' Foscari Venezia, IRIS repository; read through a search extract, S256)',
           'https://iris.unive.it/bitstream/10278/3679628/1/Andar%20per%20l%27Italia%20bizantina%20definitivo.docx',
           'The exarchate of Italy attested from 584; Aistulf\'s capture of Ravenna (751) ended it; under Leo VI the themes of Longobardia and Calabria, later under the katepano at Bari; Robert Guiscard took Bari (1071).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    """A phase; short/long_ = (reason_en, reason_zh) for the Ph5 exceptions (the note opens with it)."""
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2)', '强制分界（Ph2）')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-21; hand points marked)
R_API = 'QID and coordinates from the English Wikipedia API (S256)'
R_HAND = 'QID from the English Wikipedia API; hand point, the API gives no coordinates (S256)'
for pid_, lat, lon, q, why in [('place.toledo', '39.8567', '-4.0244', 'Q5836', R_API), ('place.pavia', '45.185', '9.1542', 'Q6259', R_API),
                               ('place.barcelona', '41.3828', '2.1769', 'Q1492', R_API), ('place.braga', '41.5503', '-8.42', 'Q83247', R_HAND),
                               ('place.sirmium', '44.9764', '19.6122', 'Q833060', R_HAND), ('place.spoleto', '42.7394', '12.7386', 'Q20571', R_HAND),
                               ('place.benevento', '41.13', '14.78', 'Q13437', R_HAND), ('place.salerno', '40.6806', '14.7594', 'Q2760', R_HAND)]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=q, source=W, reason=why)
d.add_term('places', id='place.emerita_augusta', en='Emerita Augusta', zh='埃梅里塔奥古斯塔', note_en='Capital of the Roman province of Lusitania; residence of the Suebic king Rechila (439–448)',
           note_zh='罗马卢西塔尼亚行省首府；苏维汇王雷基拉之驻地（439—448年）', modern_en='Mérida', modern_zh='梅里达', country='ESP', lat='38.9', lon='-6.3333', wikidata='Q14323', source=W)
d.add_term('places', id='place.narbonne', en='Narbonne', zh='纳博讷', note_en='Narbo Martius, capital of Septimania; Visigothic royal seat after Vouillé (507) and of the last kings (711–721); hand point',
           note_zh='纳尔波·马尔提乌斯，塞普提曼尼亚首府；武耶之战（507年）后及末代诸王（711—721年）之西哥特王驻地；坐标为手工定点', modern_en='Narbonne', modern_zh='纳博讷', country='FRA',
           lat='43.1836', lon='3.0042', wikidata='Q6555', source=W)

# ------------------------------------------------------------------ 1. polities and spans (names, enwiki and Wikidata checked against the API: article titles, not redirects)
ADD_TIER = ' Evidence tier A (I4 v1.24): first contemporary record '
ADD_TIER_ZH = '证据等级A（I4 v1.24）：最早同时代记载为'
d.set_polity(SUE, source=W + ';' + BR_SUE, enwiki='Kingdom of the Suebi', wikidata='Q1048918', present_day_codes='PRT;ESP')
d.set_span(SUE, 1, start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + BR_SUE + ';' + TAC,
           note_en=TAG[0] + ('Hydatius dates the crossing of the Pyrenees by the Vandals, Alans and Suebi to the autumn of 409; in 411 the invaders divided Hispania by lot and the '
                             'Suebi under Hermeric took the west of Gallaecia with Braga. Rechila and Rechiar ruled most of the peninsula (439–456) until Theodoric II\'s Visigoths '
                             'broke them on the Órbigo (456); rival kings followed until Remismund reunited the kingdom (464). Its history between 469 and c. 550 is almost '
                             'unrecorded (a gap in the sources, not in the kingdom). The kings became Catholic (the First Council of Braga, 561). Ends 585: Liuvigild deposed '
                             'Audeca and made the kingdom a province of the Goths; Malaric\'s rising was crushed the same year.' + ADD_TIER +
                             '411 (Hydatius\' Chronicle, by a contemporary Gallaecian bishop: the division of Hispania by lot).'),
           note_zh=TAG[1] + ('依许达提乌斯，汪达尔、阿兰与苏维汇诸族于409年秋越比利牛斯山；411年诸族抽签分割西班牙，赫尔梅里克所率苏维汇人得加利西亚西部及布拉加。雷基拉与雷基亚尔'
                             '据有半岛大部（439—456年），至狄奥多里克二世之西哥特人于奥尔维戈河破之（456年）；其后诸王并立，至雷米斯蒙德复统一王国（464年）。469年至约550年间'
                             '几无记载（史料之缺，非王国中断）。诸王改宗大公教会（561年第一次布拉加公会议）。585年终：利奥维吉尔德废奥德卡，以其国为哥特人之一省；马拉里克之起事同年被平定。'
                             + ADD_TIER_ZH + '411年（加利西亚同时代主教许达提乌斯之《编年史》：抽签分割西班牙）。'))
d.set_polity(VIS, source=W + ';' + BR_VIS, enwiki='Visigothic Kingdom', wikidata='Q126936', present_day_codes='ESP;FRA;PRT;AND')
d.set_span(VIS, 1, start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + BR_VIS + ';' + TAC,
           note_en=TAG[0] + ('D1 a (S250 C039). From the settlement of the Visigoths in Aquitaine (418), when Constantius gave Wallia\'s federates the Garonne valley with Toulouse '
                             '(Theodoric I, 418–451): their subordination to Rome was nominal (I1), and Euric\'s treaty with Nepos (475) recognised the kingdom as independent. Before '
                             '418 the Goths under Alaric I, Athaulf, Sigeric and Wallia were a federate army without a territory of their own held for a year (I3; X1053). After '
                             'Vouillé (507) the kingdom held Septimania and Hispania, ruled from Narbonne, Barcelona and from the 560s Toledo; Liuvigild annexed the Suebi (585), '
                             'Reccared converted at the Third Council of Toledo (589) and Suintila expelled the Byzantines (c. 624). After the Umayyad victory at Guadalete (711) '
                             'Achila II and Ardo held the north-east and Septimania; ends 721 with the fall of Narbonne to the Umayyads and Ardo\'s death. Nominal start: 395 '
                             '(Alaric I raised king of the Goths; no territory held as a state before 418). Under D1 b the polity would start in 413 with Athaulf.'
                             + ADD_TIER + '418 (Hydatius and Prosper of Aquitaine on the settlement in Aquitaine).'),
           note_zh=TAG[1] + ('D1 a（S250 C039）。自西哥特人定居阿基坦（418年）起算：其年君士坦提乌斯以加龙河谷及图卢兹予瓦利亚之同盟军（狄奥多里克一世，418—451年）；其对罗马之从属'
                             '仅为名义（I1），尤里克与尼波斯之条约（475年）承认王国独立。418年以前阿拉里克一世、阿陶尔夫、西格里克与瓦利亚所率哥特人为无自有领土满一年之同盟军'
                             '（I3；X1053）。武耶之战（507年）后王国据塞普提曼尼亚与西班牙，先后以纳博讷、巴塞罗那及560年代起之托莱多为都；利奥维吉尔德并苏维汇（585年），'
                             '雷卡雷德于第三次托莱多公会议改宗（589年），苏因提拉逐拜占庭人（约624年）。倭马亚军胜于瓜达莱特（711年）后，阿吉拉二世与阿尔多据东北部与塞普提曼尼亚；'
                             '721年纳博讷陷于倭马亚、阿尔多卒而终。名义起始：395年（阿拉里克一世被立为哥特人之王；418年前无作为国家之领土）。依D1 b则始于413年阿陶尔夫。'
                             + ADD_TIER_ZH + '418年（许达提乌斯与阿基坦的普罗斯珀记定居阿基坦）。'))
d.set_polity(GEP, source=W + ';' + BR_GEP, enwiki='Gepids', wikidata='Q201706', present_day_codes='SRB;ROU;HUN')
d.set_span(GEP, 1, start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + BR_GEP + ';' + BONA,
           note_en=TAG[0] + ('After Ardaric\'s Gepids led the subject peoples to victory over Attila\'s sons at the Nedao (454), they ruled the former Hunnic lands east of the Tisza and '
                             'Dacia as allies of the empire with an annual subsidy (Marcian). They took Sirmium after the Ostrogoths left Pannonia (473), lost it to Theodoric (489, '
                             '504) and held it again from the late 530s with Singidunum, where Cunimund struck coins. The kings of c. 460–488 are unknown. Ends 567: the Lombards '
                             'and Avars destroyed the kingdom and killed Cunimund; the Avars occupied Gepidia.' + ADD_TIER +
                             'c. 507 (Ennodius\' panegyric of Theodoric on the defeat of Thraustila\'s Gepids at the Vuka, 489).'),
           note_zh=TAG[1] + ('阿尔达里克之格皮德人率诸附庸民族于内达奥河战胜阿提拉诸子（454年）后，以帝国盟友身份受岁赐（马尔西安），统治蒂萨河以东原匈人之地及达契亚。东哥特人离'
                             '潘诺尼亚后取锡尔米乌姆（473年），为狄奥多里克所夺（489、504年），530年代末复据之并得辛吉杜努姆，库尼蒙德于此铸币。约460至488年间诸王不详。567年终：'
                             '伦巴第人与阿瓦尔人灭其国、杀库尼蒙德，阿瓦尔人占格皮德之地。' + ADD_TIER_ZH + '约507年（恩诺迪乌斯颂狄奥多里克之辞记489年武卡河畔击败特劳斯提拉之格皮德人）。'))
d.set_polity(ODO, source=W + ';' + BR_ODO, enwiki='Kingdom of Odoacer', wikidata='Q3755547', present_day_codes='ITA;HRV;AUT;SVN;BIH;SMR;VAT')
d.set_span(ODO, 1, start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + BR_ODO,
           note_en=TAG[0] + ('Odoacer, proclaimed king by the federate troops (23 August 476), deposed Romulus Augustulus at Ravenna (4 September 476) and ruled Italy with the senate and '
                             'the Roman administration, in name under the eastern emperor (I1: nominal). He took Dalmatia after Nepos\' murder (481/2) and destroyed the Rugian '
                             'kingdom (487–488). Ends with his murder by Theodoric at Ravenna (15 March 493), after Theodoric\'s war of 489–493.' + ADD_TIER +
                             '476 (the consular annals, the Fasti Vindobonenses, and Malchus).'),
           note_zh=TAG[1] + ('奥多亚克为同盟军拥立为王（476年8月23日），于拉韦纳废罗慕路斯·奥古斯图卢斯（476年9月4日），与元老院及罗马行政机构共治意大利，名义上奉东部皇帝（I1：名义）。'
                             '尼波斯遇刺后取达尔马提亚（481/2年），灭鲁吉王国（487—488年）。狄奥多里克489—493年之战后，于拉韦纳为其所杀（493年3月15日）而终。'
                             + ADD_TIER_ZH + '476年（执政官年鉴《维也纳岁表》与马尔库斯）。'))
d.set_polity(OST, source=W + ';' + BR_OST, enwiki='Ostrogothic Kingdom', wikidata='Q583038', region2_id='reg.central_europe',
             present_day_codes='ITA;HUN;HRV;SRB;SVN;AUT;BIH;FRA;BGR;CHE;MNE;SMR;VAT')
d.set_span(OST, 1, start='454', start_precision='circa', end_precision='exact', certainty='probable', source=W + ';' + BR_OST,
           note_en=TAG[0] + ('D2 a (S250 C040). The recorded history of the Ostrogoths as a political entity begins with their independence from Attila\'s sons (the Nedao, 454): the '
                             'Amal kings Valamir, Theodemir and Vidimir held Pannonia between Vindobona and Sirmium as federates with an imperial subsidy (I1: nominal, as the '
                             'Visigoths in 418). Theodemir led them into Moesia and Macedonia (473), and Theodoric held federate lands in Moesia and Dacia Ripensis (476–478, '
                             '483–488) as patrician and consul; one people under one royal house moving with its army is a migration without collapse (§3.2), as the Lombards '
                             '(P00257). Theodoric invaded Italy with Zeno\'s sanction (489), took Ravenna and killed Odoacer (493) and ruled Italy and Provence, and the Visigoths '
                             'as regent (511–526). Ends with Teia\'s defeat and death at Mons Lactarius (October 552 or early 553) in Justinian\'s Gothic War. Nominal start: 447 '
                             '(Valamir king of the Goths under Attila; a Hunnic subject, I5 V1). Under D2 b the polity would start in 489 or 493.' + ADD_TIER +
                             '459–461 (Priscus\' fragments on Valamir\'s Goths, their raids into Illyricum and the treaty with Leo I).'),
           note_zh=TAG[1] + ('D2 a（S250 C040）。东哥特人作为政治实体之有据历史始于摆脱阿提拉诸子（454年内达奥河之役）：阿马尔家族之瓦拉米尔、狄奥德米尔与维迪米尔以同盟军身份受帝国'
                             '岁赐据潘诺尼亚自温多博纳至锡尔米乌姆之地（I1：名义，如418年之西哥特人）。狄奥德米尔率之入默西亚与马其顿（473年），狄奥多里克以显贵与执政官身份据默西亚'
                             '与沿河达契亚之同盟军领地（476—478年、483—488年）；一族在同一王室下携军迁徙，为无崩溃之迁移（§3.2），与伦巴第人（P00257）同。狄奥多里克经芝诺认可入侵'
                             '意大利（489年），取拉韦纳、杀奥多亚克（493年），统治意大利与普罗旺斯，并摄西哥特国政（511—526年）。查士丁尼哥特战争中泰亚于拉克塔里乌斯山败亡（552年10月'
                             '或553年初）而终。名义起始：447年（瓦拉米尔于阿提拉治下为哥特人之王；匈人之附庸，I5 V1）。依D2 b则始于489或493年。'
                             + ADD_TIER_ZH + '459—461年（普里斯库斯残篇记瓦拉米尔之哥特人侵掠伊利里库姆及与利奥一世之和约）。'))
d.set_polity(LOM, source=W + ';' + BR_LOM, enwiki='Kingdom of the Lombards', wikidata='Q854415', region2_id='reg.central_europe',
             present_day_codes='ITA;AUT;HUN;SVN;CZE;SVK;SMR;VAT')
d.set_span(LOM, 1, start='510', start_precision='circa', end_precision='exact', certainty='probable', source=W + ';' + BR_LOM + ';' + LIV_LOM + ';' + WH_LOM,
           note_en=TAG[0] + ('D3 a (S250 C043). By the end of the 5th century the Lombards held the former Rugian land north of the Danube; Wacho (c. 510–539), the first king '
                             'named in a contemporary source (Procopius) and "the first definitely historical king" (Halsall), took Vindobona and parts of Pannonia, married '
                             'Thuringian, Gepid and Herul princesses and allied with Justinian. Audoin, of a new house (546), led them into Roman Pannonia and Noricum as federates '
                             '(546–547) and defeated the Gepids (552); Alboin destroyed the Gepids with the Avars (567) and led his people into Italy (568): one kingdom under its '
                             'kings moving with its army (§3.2, a migration without collapse, as the Ostrogoths). In Italy the Rule of the Dukes (574–584) is a phase: the dukes went '
                             'on governing the kingdom\'s territory and Authari, Cleph\'s son, restored the kingship (584). Spoleto and Benevento are polities of their own '
                             '(P00258, P00260). Ends 774: Charlemagne took Pavia and Desiderius. Traditional (nominal) start: c. 489 (Claffo and Tato in the Rugian land, known only '
                             'from Paul the Deacon and the 7th-century Origo). Under D3 b the polity would start in 568.' + ADD_TIER +
                             'c. 539 (Procopius\' Wars on Wacho\'s refusal of Vitiges\' embassy).'),
           note_zh=TAG[1] + ('D3 a（S250 C043）。至5世纪末伦巴第人已据多瑙河以北原鲁吉人之地；瓦乔（约510—539年）为同时代史料（普罗科匹厄斯）所载之首位国王，亦为“首位确属史实之王”'
                             '（哈尔萨尔），取温多博纳及潘诺尼亚之一部，娶图林根、格皮德与赫鲁利公主，与查士丁尼结盟。新王室之奥杜因（546年）以同盟军身份率众入罗马潘诺尼亚与'
                             '诺里库姆（546—547年），败格皮德人（552年）；阿尔博因联阿瓦尔人灭格皮德（567年），率众入意大利（568年）：一王国在其诸王下携军迁徙（§3.2，无崩溃之迁移，'
                             '与东哥特人同）。在意大利之诸公统治时期（574—584年）为阶段：诸公仍治王国领土，克莱夫之子奥塔里复立王位（584年）。斯波莱托与贝内文托另为政权（P00258、'
                             'P00260）。774年终：查理曼取帕维亚、擒德西德里乌斯。传统（名义）起始：约489年（克拉福与塔托在鲁吉人之地，仅见于执事保罗及7世纪之《伦巴第人起源》）。'
                             '依D3 b则始于568年。' + ADD_TIER_ZH + '约539年（普罗科匹厄斯《战史》记瓦乔拒维提吉斯之使）。'))
d.set_polity(SPO, source=W + ';' + BR_LOM, enwiki='Duchy of Spoleto', wikidata='Q2829270')
d.set_span(SPO, 1, start_precision='circa', end_precision='exact', certainty='probable', source=W + ';' + BR_LOM + ';' + TAC,
           note_en=TAG[0] + ('Lombard duchy of Faroald I (c. 570), who seized Nursia and Spoleto by 575/576. Britannica calls Spoleto and Benevento "best considered independent '
                             'states": its dukes made war and peace with Rome and Ravenna on their own account (I5 V3) while the kings at Pavia were far away. Ends in 742, when King '
                             'Liutprand retook the duchy by force, sent Transamund II to a monastery and gave Spoleto to his nephew Agiprand: thereafter the dukes were royal '
                             'appointees (I5 V1) until the Frankish conquest (774–776). Nominal end: 776 (Hildeprand\'s submission to Charlemagne).' + ADD_TIER +
                             '592 (Pope Gregory I\'s letters on Duke Ariulf).'),
           note_zh=TAG[1] + ('法罗阿尔德一世（约570年）之伦巴第公国，至575/576年已取努尔西亚与斯波莱托。大英百科称斯波莱托与贝内文托“最好视为独立国家”：其公爵自行与罗马及拉韦纳'
                             '和战（I5 V3），帕维亚之王远在北方。742年终：利乌特普兰德王以武力收复公国，送特兰萨蒙德二世入修道院，以斯波莱托予其侄阿吉普兰德：此后公爵由国王任命'
                             '（I5 V1），至法兰克征服（774—776年）。名义终止：776年（希尔德普兰德降于查理曼）。' + ADD_TIER_ZH + '592年（教宗格列高利一世书信记阿里乌尔夫公爵）。'))
d.set_polity(BEN, source=W + ';' + BR_LOM, enwiki='Duchy of Benevento', wikidata='Q267816')
d.set_span(BEN, 1, start='571', start_precision='circa', end_precision='exact', certainty='probable', source=W + ';' + BR_LOM + ';' + TAC,
           note_en=TAG[0] + ('Lombard duchy of Zotto (c. 571; Paul the Deacon gives him twenty years to 591), cut off from Pavia by the Byzantine corridor and "best considered an '
                             'independent state" (Britannica). D4 a: the kings\' impositions (Gregory, 733–739; Gisulf II restored, 742) and Desiderius\' installation of Arechis II '
                             '(758) are phases, as the duchy kept its own army, revenue and wars and the S2 reading treated them. After the fall of Pavia (774) Arechis II took '
                             'the title of prince and ruled as a sovereign: a change of title by the same regime (v1.7), so the duchy and the principality are one polity; his '
                             'submission to Charlemagne (787) and the tribute of Grimoald IV (812) left the succession to the princes. The Divisio of 849 partitioned off Salerno '
                             '(P00346). Under D4 b the duchy would end in 758 and the principality of 774–900 be a new polity.' + ADD_TIER +
                             '599 (Pope Gregory I\'s letter to Duke Arechis I).'),
           note_zh=TAG[1] + ('佐托（约571年；执事保罗记其在位二十年至591年）之伦巴第公国，为拜占庭走廊与帕维亚隔绝，“最好视为独立国家”（大英百科）。D4 a：国王所立之公爵（格列高利，'
                             '733—739年；742年复立吉苏尔夫二世）及德西德里乌斯所立之阿雷基斯二世（758年）作阶段，因公国自有军队、财政与战争，且S2即如此处理。帕维亚陷落（774年）后'
                             '阿雷基斯二世改称亲王、行主权：同一政权之称号变更（v1.7），故公国与亲王国为同一政权；其降于查理曼（787年）及格里莫阿尔德四世之纳贡（812年）均未夺亲王之'
                             '继承。849年分割出萨莱诺（P00346）。依D4 b，公国终于758年，774—900年之亲王国另为政权。' + ADD_TIER_ZH + '599年（教宗格列高利一世致阿雷基斯一世公爵书）。'))
d.set_span(BEN, 2, source=W + ';' + UNIVE,
           note_en=('After a gap (891–897: Byzantine occupation under the strategos of Longobardia, then Guy IV of Spoleto, a margrave of the Kingdom of Italy), Radelchis II of the '
                    'princely house was restored (897). Ends when Atenulf I of Capua took Benevento and joined it to Capua as one principality (899–900, R2); a principality '
                    'under a branch of the Capuan house separated again in 981 (P01419).'),
           note_zh=('经中断（891—897年：伦巴迪亚军区将军之拜占庭占领，继为意大利王国之边伯斯波莱托的居伊四世）后，亲王家族之拉德尔基斯二世复位（897年）。899—900年卡普阿之'
                    '阿泰努尔夫一世取贝内文托、并入卡普阿为一亲王国而终（R2）；981年卡普阿王室一支治下之亲王国再度分立（P01419）。'))

# ---- the add: Kingdom of Italy, 855–962 (screening C056; D5 a)
ITA_PHASES = [
    P(855, 875, 'Louis II', '路易二世',
      'From the Treaty of Prüm (855): Louis II\'s wars against the Saracens of the south, Provence added (863), the capture of Bari (871), until his death (875).',
      '自普吕姆条约（855年）起：路易二世征讨南意大利之萨拉森人，并普罗旺斯（863年），攻取巴里（871年），至其卒（875年）止。'),
    P(875, 888, 'Carolingian kings from beyond the Alps', '阿尔卑斯以北之加洛林诸王',
      'From Charles the Bald\'s coronation (875): Carloman and Charles the Fat held Italy beside their other kingdoms, until Charles the Fat\'s deposition and death (887–888).',
      '自秃头查理加冕（875年）起：卡洛曼与胖子查理兼领意大利，至胖子查理被废并卒（887—888年）止。'),
    P(888, 926, 'Berengar I and the rival kings', '贝伦加尔一世与诸对立国王',
      'From Berengar I\'s election (888): Guy and Lambert of Spoleto, Arnulf\'s expeditions (894, 896), Louis III of Provence (900–905), the Magyar victory on the Brenta (899), Rudolph II, until Hugh\'s election (926).',
      '自贝伦加尔一世被选立（888年）起：斯波莱托之圭多与兰贝托，阿努尔夫两次南下（894、896年），普罗旺斯之路易三世（900—905年），马扎尔人于布伦塔河获胜（899年），鲁道夫二世，至于格被选立（926年）止。'),
    P(926, 950, 'Hugh and Lothair II', '于格与洛泰尔二世',
      'From Hugh of Arles\' election (926): his Provençal officials and bishops, Rome under Alberic, Berengar of Ivrea\'s return (945), until Lothair II\'s death (950).',
      '自阿尔勒之于格被选立（926年）起：其任用普罗旺斯官员与主教，阿尔贝里克治下之罗马，伊夫雷亚之贝伦加尔回归（945年），至洛泰尔二世卒（950年）止。'),
    P(950, 952, 'Accession of Berengar II', '贝伦加尔二世即位',
      'From Berengar II\'s coronation with Adalbert (950): Adelaide\'s captivity, Otto I\'s descent and royal title at Pavia (951), until the Diet of Augsburg (952).',
      '自贝伦加尔二世与阿达尔贝托加冕（950年）起：阿德莱德被囚，奥托一世南下并于帕维亚称王（951年），至奥格斯堡会议（952年）止。'),
    P(952, 962, 'Berengar II as Otto I\'s vassal', '奥托一世之藩属贝伦加尔二世',
      'From the Diet of Augsburg (952): Berengar II and Adalbert kings under Otto I, the marches of Verona and Friuli ceded to Bavaria, their wars with the papacy and Spoleto, until Otto I deposed them (961) and was crowned emperor (962).',
      '自奥格斯堡会议（952年）起：贝伦加尔二世与阿达尔贝托为奥托一世治下之王，维罗纳与弗留利边区割予巴伐利亚，与教廷及斯波莱托交战，至奥托一世废之（961年）并加冕为皇帝（962年）止。')]
ITA = d.add_polity(fields={'name_en': 'Kingdom of Italy', 'name_zh': '意大利王国', 'qualifier_en': '855–962', 'qualifier_zh': '855—962年', 'lineage_id': '',
                           'region_id': SE, 'present_day_codes': 'ITA;SMR;VAT', 'founder_en': 'Louis II', 'founder_zh': '路易二世', 'evidence_tier': 'A'},
                   spans=[{'start': 855, 'end': 962, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': 'certain', 'source': W + ';' + BR_ITA,
                           'note_en': TAG[0] + ('S250 C056; D5 a. By the Treaty of Prüm (September 855) Lothair I divided Middle Francia (P00337) among his sons, Italy going to '
                                                'Louis II, its king since 844 and emperor: one of the three kingdoms of a partition among heirs, as Lotharingia (P00348) and '
                                                'Provence (P02066), which Louis received in 863. Charles the Bald (875–877), Carloman (877–879) and Charles the Fat (879–887) '
                                                'held it beside their other kingdoms; from 888 the magnates elected kings of their own at Pavia: Berengar I against Guy and '
                                                'Lambert of Spoleto, Arnulf and Louis III of Provence, then Rudolph II of Burgundy, Hugh of Arles and Lothair II, and Berengar II '
                                                'with Adalbert. The kingdom kept its own laws, assemblies and succession throughout (§3.2: personal unions, U-rows). Otto I '
                                                'took the title of king of the Lombards (951) and received Berengar II\'s homage at Augsburg (952; vassal of East Francia, Ph2 d). '
                                                'Ends 962: Otto I deposed Berengar II (961) and was crowned emperor in Rome (2 February 962); the kingdom then belonged to the '
                                                'emperors (P00338). Under D5 b the Carolingian kingdom (855–888) and the kingdom of the national kings (888–962) would be two '
                                                'polities.' + ADD_TIER + '855 (the Annals of Saint-Bertin on the Treaty of Prüm).'),
                           'note_zh': TAG[1] + ('S250 C056；D5 a。普吕姆条约（855年9月）中洛泰尔一世分中法兰克（P00337）于诸子，意大利归自844年起为王且为皇帝之路易二世：继承人分国所成三王国之一，'
                                                '与洛林（P00348）及普罗旺斯（P02066，863年归路易）同。秃头查理（875—877年）、卡洛曼（877—879年）与胖子查理（879—887年）兼领其他王国时领有之；'
                                                '888年起显贵于帕维亚自选国王：贝伦加尔一世与斯波莱托之圭多及兰贝托、阿努尔夫、普罗旺斯之路易三世相争，继以勃艮第之鲁道夫二世、阿尔勒之于格与洛泰尔二世，'
                                                '以及贝伦加尔二世与阿达尔贝托。王国始终保有自己之法律、会议与继承（§3.2：君合国，见联合表）。奥托一世取伦巴第人之王称号（951年），于奥格斯堡受'
                                                '贝伦加尔二世之效忠（952年；为东法兰克之藩属，Ph2 d）。962年终：奥托一世废贝伦加尔二世（961年），于罗马加冕为皇帝（962年2月2日）；王国此后属于皇帝'
                                                '（P00338）。依D5 b，加洛林王国（855—888年）与本土诸王之王国（888—962年）为两个政权。' + ADD_TIER_ZH + '855年（《圣贝尔坦年代记》记普吕姆条约）。')}],
                   phases=ITA_PHASES, ratings={}, source=W + ';' + BR_ITA,
                   reason_en=TAG[0] + 'Kingdom of Italy, 855–962 (S250 C056, D5 a)')
assert ITA == 'P02128', ITA

# ------------------------------------------------------------------ 2. re-phasing (§1a; Ph2 b at the ruling houses as the enwiki lists group them, Ph3 where a period needs breaking)
PH = {}
PH[SUE] = d.rephase(SUE, [
    P(409, 438, 'Hermeric in Gallaecia', '赫尔梅里克治下之加利西亚',
      'From the crossing into Hispania (409) and the division by lot (411): Hermeric\'s Suebi in western Gallaecia around Braga, wars with the Vandals (419) and the Gallaeci, until his abdication (438).',
      '自入西班牙（409年）与抽签分地（411年）起：赫尔梅里克之苏维汇人据加利西亚西部布拉加一带，与汪达尔人（419年）及加利西亚人交战，至其退位（438年）止。'),
    P(438, 456, 'Rechila and Rechiar', '雷基拉与雷基亚尔',
      'From Rechila\'s accession (438): the conquest of Mérida (439) and Seville (441), Rechiar\'s Catholic baptism, coins in his name and raids into Tarraconensis, until the defeat on the Órbigo (456).',
      '自雷基拉即位（438年）起：攻取梅里达（439年）与塞维利亚（441年），雷基亚尔受大公教洗礼、以己名铸币并侵掠塔拉科嫩西斯，至奥尔维戈河之败（456年）止。'),
    P(456, 561, 'Divided kings and the obscure period', '诸王并立与无载时期',
      'From the Battle of the Órbigo (456): rival kings in the north and south, Remismund\'s reunion (464) and Arian conversion, then a century almost without records, until the First Council of Braga (561).',
      '自奥尔维戈河之役（456年）起：南北诸王并立，雷米斯蒙德复统一（464年）并改奉阿利乌斯派，其后近一世纪几无记载，至第一次布拉加公会议（561年）止。'),
    P(561, 585, 'Catholic kingdom of Galicia', '加利西亚之大公教王国',
      'From the First Council of Braga (561): Martin of Braga, the parish division (Parochiale Suevum), Miro\'s alliance with Hermenegild, until Liuvigild\'s conquest (585).',
      '自第一次布拉加公会议（561年）起：布拉加的马丁，教区划分（《苏维汇教区册》），米罗与赫尔梅内吉尔德结盟，至利奥维吉尔德征服（585年）止。')],
    source=W + ';' + BR_SUE)
PH[VIS] = d.rephase(VIS, [
    P(418, 466, 'Federate kingdom of Toulouse', '图卢兹之同盟王国',
      'From the settlement in Aquitaine (418): Theodoric I\'s wars for Arles and Narbonne, his death at the Catalaunian Plains (451), Theodoric II\'s campaign against the Suebi (456), until Euric\'s accession (466).',
      '自定居阿基坦（418年）起：狄奥多里克一世争夺阿尔勒与纳博讷，殁于卡塔隆平原（451年），狄奥多里克二世征苏维汇（456年），至尤里克即位（466年）止。'),
    P(466, 507, 'Euric and Alaric II', '尤里克与阿拉里克二世',
      'From Euric\'s accession (466): the conquest of Tarraconensis and southern Gaul, independence recognised by Nepos (475), the Code of Euric and the Breviary of Alaric (506), until Vouillé (507).',
      '自尤里克即位（466年）起：征服塔拉科嫩西斯与南高卢，尼波斯承认独立（475年），《尤里克法典》与《阿拉里克法律简编》（506年），至武耶之战（507年）止。'),
    P(507, 531, 'After Vouillé: Theodoric\'s regency', '武耶之后：狄奥多里克摄政',
      'From the Battle of Vouillé (507): Gesalec at Narbonne and Barcelona, the regency of the Ostrogothic king Theodoric for his grandson Amalaric (511–526), until Amalaric\'s death (531).',
      '自武耶之战（507年）起：格萨莱克据纳博讷与巴塞罗那，东哥特王狄奥多里克为其外孙阿马拉里克摄政（511—526年），至阿马拉里克卒（531年）止。'),
    P(531, 568, 'Elective kings to Athanagild', '至阿塔纳吉尔德之选立诸王',
      'From Theudis\' election (531): Theudigisel and Agila, Athanagild\'s rising and the Byzantine province of Spania (552), Toledo as the royal seat, until Liuvigild\'s accession (568).',
      '自托伊迪斯被选立（531年）起：托伊迪吉塞尔与阿吉拉，阿塔纳吉尔德起事与拜占庭西班尼亚行省（552年），以托莱多为王都，至利奥维吉尔德即位（568年）止。'),
    P(568, 589, 'Liuvigild\'s unification', '利奥维吉尔德之统一',
      'From Liuvigild\'s accession (568): wars against the Byzantines, the Cantabrians and the Basques, Hermenegild\'s revolt (579–584), the annexation of the Suebi (585), until the Third Council of Toledo (589).',
      '自利奥维吉尔德即位（568年）起：征讨拜占庭人、坎塔布里亚人与巴斯克人，赫尔梅内吉尔德叛乱（579—584年），吞并苏维汇（585年），至第三次托莱多公会议（589年）止。'),
    P(589, 642, 'Catholic kingdom of Toledo', '托莱多之大公教王国',
      'From the Third Council of Toledo (589): the Councils of Toledo, Isidore of Seville, Sisebut\'s measures against the Jews, Suintila\'s expulsion of the Byzantines (c. 624), until Chindasuinth\'s coup (642).',
      '自第三次托莱多公会议（589年）起：历次托莱多公会议，塞维利亚的伊西多尔，西塞布特之反犹措施，苏因提拉逐拜占庭人（约624年），至金达斯温斯政变（642年）止。'),
    P(642, 672, 'Chindasuinth and Recceswinth', '金达斯温斯与雷塞斯温斯',
      'From Chindasuinth\'s coup (642): the purge of the nobility, Recceswinth\'s Liber Iudiciorum (654), one territorial law for Goths and Romans, until Recceswinth\'s death (672).',
      '自金达斯温斯政变（642年）起：清洗贵族，雷塞斯温斯颁《审判书》（654年），哥特人与罗马人同一属地法，至雷塞斯温斯卒（672年）止。'),
    P(672, 711, 'Wamba to Roderic', '自旺巴至罗德里克',
      'From Wamba\'s election (672): Paul\'s revolt in Septimania, the military laws, Erwig and Egica, the decrees against the Jews (694), Wittiza, until Roderic\'s defeat at Guadalete (711).',
      '自旺巴被选立（672年）起：保罗于塞普提曼尼亚叛乱，兵役法，埃尔维格与埃吉卡，反犹法令（694年），维蒂萨，至罗德里克败于瓜达莱特（711年）止。'),
    P(711, 721, 'Achila II and Ardo in the north-east', '东北之阿吉拉二世与阿尔多',
      'From the Battle of Guadalete (711): the Umayyad conquest of Toledo and the south, Achila II and Ardo in Tarraconensis and Septimania, until the fall of Narbonne and Ardo\'s death (721).',
      '自瓜达莱特之役（711年）起：倭马亚征服托莱多与南方，阿吉拉二世与阿尔多据塔拉科嫩西斯与塞普提曼尼亚，至纳博讷陷落、阿尔多卒（721年）止。')],
    source=W + ';' + BR_VIS)
PH[GEP] = d.rephase(GEP, [
    P(454, 504, 'Ardaric\'s kingdom and Sirmium', '阿尔达里克之王国与锡尔米乌姆',
      'From the Battle of Nedao (454): the Gepids ruled Dacia and the Tisza plain with an imperial subsidy, took Sirmium (473) and fought Theodoric at the Vuka (489), until the Ostrogoths expelled them from Sirmium (504).',
      '自内达奥河之役（454年）起：格皮德人受帝国岁赐统治达契亚与蒂萨平原，取锡尔米乌姆（473年），于武卡河与狄奥多里克交战（489年），至东哥特人逐之出锡尔米乌姆（504年）止。'),
    P(504, 537, 'Elemund\'s kingdom', '埃勒蒙德之王国',
      'From the Sirmian war (504): peace with the Ostrogoths under Elemund, Heruli refugees, the failed attack on Sirmium (528/530), until the Gepids took Sirmium and Singidunum again (c. 537).',
      '自锡尔米乌姆之战（504年）起：埃勒蒙德治下与东哥特人和好，赫鲁利人来投，进攻锡尔米乌姆失败（528/530年），至格皮德人复取锡尔米乌姆与辛吉杜努姆（约537年）止。'),
    P(537, 567, 'Gepids at Sirmium', '锡尔米乌姆之格皮德人',
      'From the occupation of Sirmium (c. 537): Cunimund\'s coinage, raids into Moesia (539), the wars with the Lombards (549–552) and Asfeld, until the Lombard and Avar conquest (567).',
      '自占据锡尔米乌姆（约537年）起：库尼蒙德铸币，侵掠默西亚（539年），与伦巴第人之战（549—552年）及阿斯费尔德之役，至伦巴第人与阿瓦尔人征服（567年）止。')],
    source=W + ';' + BR_GEP + ';' + BONA)
PH[ODO] = d.rephase(ODO, [
    P(476, 493, 'Reign of Odoacer', '奥多亚克统治时期',
      'From the deposition of Romulus Augustulus (476): Odoacer ruled Italy with the senate, ceded Provence to the Visigoths, took Sicily from the Vandals and Dalmatia (481/2), destroyed the Rugii (487–488), until Theodoric\'s war (489–493) and his murder (493).',
      '自罗慕路斯·奥古斯图卢斯被废（476年）起：奥多亚克与元老院共治意大利，割普罗旺斯予西哥特人，自汪达尔人取西西里并取达尔马提亚（481/2年），灭鲁吉人（487—488年），至狄奥多里克之战（489—493年）及其遇害（493年）止。')],
    source=W + ';' + BR_ODO)
PH[OST] = d.rephase(OST, [
    P(454, 473, 'Amal kingdom in Pannonia', '潘诺尼亚之阿马尔王国',
      'From the Battle of Nedao (454): Valamir, Theodemir and Vidimir in Pannonia as federates, the raids into Illyricum and the treaty with Leo I (461), the victory at Bolia (469), until the move into the Balkans (473).',
      '自内达奥河之役（454年）起：瓦拉米尔、狄奥德米尔与维迪米尔以同盟军身份据潘诺尼亚，侵掠伊利里库姆并与利奥一世立约（461年），博利亚之胜（469年），至迁入巴尔干（473年）止。'),
    P(473, 489, 'Ostrogoths in the Balkans', '巴尔干之东哥特人',
      'From the move into Moesia and Macedonia (473): Theodemir\'s death (474), Theodoric\'s federate kingdom in Moesia, the wars with Theodoric Strabo and Zeno, his consulship (484), until the invasion of Italy (489).',
      '自迁入默西亚与马其顿（473年）起：狄奥德米尔卒（474年），狄奥多里克于默西亚之同盟王国，与斯特拉波之狄奥多里克及芝诺交战，任执政官（484年），至入侵意大利（489年）止。'),
    P(489, 526, 'Theodoric in Italy', '狄奥多里克治下之意大利',
      'From the Battle of the Isonzo (489): the conquest of Italy and Odoacer\'s murder (493), Theodoric\'s rule with the senate and Cassiodorus, Provence and the Visigothic regency (511), Boethius\' execution (524), until his death (526).',
      '自伊松佐河之役（489年）起：征服意大利、杀奥多亚克（493年），狄奥多里克与元老院及卡西奥多鲁斯共治，普罗旺斯与摄西哥特国政（511年），处死波爱修斯（524年），至其卒（526年）止。'),
    P(526, 535, 'Athalaric and Amalasuintha', '阿塔拉里克与阿马拉苏因塔',
      'From Theodoric\'s death (526): Amalasuintha\'s regency for Athalaric, the end of the Visigothic regency, Theodahad\'s murder of Amalasuintha (535), until Justinian\'s war (535).',
      '自狄奥多里克卒（526年）起：阿马拉苏因塔为阿塔拉里克摄政，结束对西哥特之摄政，狄奥达哈德杀阿马拉苏因塔（535年），至查士丁尼开战（535年）止。'),
    P(535, 540, 'Gothic War under Vitiges', '维提吉斯治下之哥特战争',
      'From the outbreak of the Gothic War (535): Belisarius\' conquest of Sicily and Naples, Vitiges\' election (536) and siege of Rome (537–538), until the surrender of Ravenna (540).',
      '自哥特战争爆发（535年）起：贝利萨留取西西里与那不勒斯，维提吉斯被选立（536年）并围罗马（537—538年），至拉韦纳投降（540年）止。',
      short=('a mandatory boundary (Ph2 b, the end of the Amal line, 540)', '强制分界（Ph2 b，阿马尔世系终于540年）')),
    P(540, 553, 'Ildibad, Totila and Teia', '伊尔迪巴德、托蒂拉与泰亚',
      'From Ildibad\'s election (540): Totila\'s recovery of Italy, the sieges of Rome (546, 549–550), until Narses\' victories at Taginae (552) and Mons Lactarius (552/553).',
      '自伊尔迪巴德被选立（540年）起：托蒂拉收复意大利，两围罗马（546年、549—550年），至纳尔塞斯于塔吉纳（552年）与拉克塔里乌斯山（552/553年）获胜止。')],
    source=W + ';' + BR_OST)
PH[LOM] = d.rephase(LOM, [
    P(510, 546, 'Lething kings north of the Danube', '多瑙河以北之莱辛王室诸王',
      'From Wacho\'s accession (c. 510): the Lombard kingdom in the former Rugian land and southern Moravia, Vindobona and parts of Pannonia, alliances with the Franks and Justinian, Walthari\'s minority under Audoin, until Audoin took the kingship (546).',
      '自瓦乔即位（约510年）起：伦巴第王国据原鲁吉人之地与南摩拉维亚，取温多博纳及潘诺尼亚之一部，与法兰克人及查士丁尼结盟，瓦尔塔里年幼由奥杜因辅政，至奥杜因称王（546年）止。'),
    P(546, 568, 'Audoin and Alboin in Pannonia', '潘诺尼亚之奥杜因与阿尔博因',
      'From Audoin\'s accession (546): settlement in Pannonia and Noricum as Justinian\'s federates, Lombard troops with Narses (552), the victory at Asfeld (552), the destruction of the Gepids with the Avars (567), until the move to Italy (568).',
      '自奥杜因即位（546年）起：以查士丁尼同盟军身份定居潘诺尼亚与诺里库姆，伦巴第军助纳尔塞斯（552年），阿斯费尔德之胜（552年），联阿瓦尔人灭格皮德（567年），至迁往意大利（568年）止。'),
    P(568, 584, 'Conquest of Italy and the Rule of the Dukes', '征服意大利与诸公统治',
      'From the invasion of Italy (568): Alboin\'s conquest of Venetia, Milan (569) and Pavia (572), his murder, Cleph, and the ten years without a king (574–584), until the kingship was restored (584).',
      '自入侵意大利（568年）起：阿尔博因征服威尼西亚、米兰（569年）与帕维亚（572年），遇刺，克莱夫，无王之十年（574—584年），至复立王位（584年）止。'),
    P(584, 616, 'Authari and Agilulf', '奥塔里与阿吉卢夫',
      'From Authari\'s election (584): the royal demesne restored by the dukes, Frankish and Byzantine attacks repelled, Agilulf and Theodelinda, peace with the exarchate and the papacy, until Agilulf\'s death (616).',
      '自奥塔里被选立（584年）起：诸公归还王室领地，击退法兰克与拜占庭之攻击，阿吉卢夫与狄奥德琳达，与总督区及教廷议和，至阿吉卢夫卒（616年）止。'),
    P(616, 712, 'Bavarian dynasty', '巴伐利亚王朝',
      'From Adaloald\'s accession (616): the house of Theodelinda and the kings who married into it (Arioald, Rothari, Grimoald), Rothari\'s conquest of Liguria and Edict (643), Catholic kings, until Aripert II\'s death (712).',
      '自阿达洛阿尔德即位（616年）起：狄奥德琳达家族及与之联姻之诸王（阿里奥阿尔德、罗塔里、格里莫阿尔德），罗塔里征服利古里亚并颁法典（643年），大公教诸王，至阿里佩尔特二世卒（712年）止。'),
    P(712, 744, 'Ansprand and Liutprand', '安斯普兰德与利乌特普兰德',
      'From Ansprand\'s return (712): Liutprand\'s laws, the conquests in the exarchate and the Pentapolis, the Donation of Sutri (728), control of Spoleto and Benevento (742), until his death (744).',
      '自安斯普兰德回归（712年）起：利乌特普兰德之立法，征服总督区与五城区之地，苏特里赠地（728年），控制斯波莱托与贝内文托（742年），至其卒（744年）止。'),
    P(744, 756, 'Ratchis and Aistulf', '拉奇斯与艾斯图尔夫',
      'From Hildeprand\'s deposition (744): Ratchis, his abdication (749), Aistulf\'s capture of Ravenna (751) and the end of the exarchate, Pepin\'s campaigns (754, 756), until Aistulf\'s death (756).',
      '自希尔德普兰德被废（744年）起：拉奇斯及其退位（749年），艾斯图尔夫攻取拉韦纳（751年）、总督区终结，丕平两度出征（754、756年），至艾斯图尔夫卒（756年）止。'),
    P(756, 774, 'Desiderius', '德西德里乌斯',
      'From Desiderius\' accession (756): Spoleto and Benevento brought under the king (758), the marriage alliance with the Franks and its breach, until Charlemagne took Pavia (774).',
      '自德西德里乌斯即位（756年）起：斯波莱托与贝内文托归于国王（758年），与法兰克联姻及其破裂，至查理曼攻取帕维亚（774年）止。')],
    source=W + ';' + BR_LOM)
PH[SPO] = d.rephase(SPO, [
    P(570, 665, 'Faroald I to Atto', '自法罗阿尔德一世至阿托',
      'From Faroald I\'s seizure of Spoleto (c. 570): wars with Rome and Ravenna, Ariulf\'s attacks on Rome (592), Theodelap and Atto, until Transamund I, King Grimoald\'s son-in-law, became duke (665).',
      '自法罗阿尔德一世取斯波莱托（约570年）起：与罗马及拉韦纳交战，阿里乌尔夫攻罗马（592年），狄奥德拉普与阿托，至格里莫阿尔德王之婿特兰萨蒙德一世为公爵（665年）止。'),
    P(665, 739, 'House of Transamund I', '特兰萨蒙德一世家族',
      'From Transamund I\'s accession (665): Faroald II\'s capture of Classe (716), Transamund II\'s alliance with the papacy against Liutprand, until Liutprand drove him out (739).',
      '自特兰萨蒙德一世即位（665年）起：法罗阿尔德二世攻取克拉塞（716年），特兰萨蒙德二世联教廷抗利乌特普兰德，至利乌特普兰德逐之（739年）止。'),
    P(739, 742, 'Liutprand\'s interventions', '利乌特普兰德之干预',
      'From Hilderic\'s installation by Liutprand (739): Transamund II\'s return with papal help (740), until Liutprand retook the duchy and gave it to Agiprand (742).',
      '自利乌特普兰德立希尔德里克（739年）起：特兰萨蒙德二世借教廷之助返回（740年），至利乌特普兰德收复公国、以之予阿吉普兰德（742年）止。',
      short=('a mandatory boundary (Ph2 b) and the final remainder (Ph2 e)', '强制分界（Ph2 b）与末段残余（Ph2 e）'))],
    source=W + ';' + BR_LOM)
PH[BEN] = d.rephase(BEN, [
    P(571, 662, 'Zotto to Grimoald I', '自佐托至格里莫阿尔德一世',
      'From Zotto\'s seizure of Benevento (c. 571): Arechis I\'s conquest of Capua and Crotone, the Friulian brothers Radoald and Grimoald, until Grimoald took Pavia and became king (662).',
      '自佐托取贝内文托（约571年）起：阿雷基斯一世攻取卡普阿与克罗托内，弗留利兄弟拉多阿尔德与格里莫阿尔德，至格里莫阿尔德取帕维亚为王（662年）止。'),
    P(662, 730, 'Romoald I to Romoald II', '自罗莫阿尔德一世至罗莫阿尔德二世',
      'From Romoald I\'s accession (662): the defeat of Constans II\'s expedition (663), the conquest of Apulia and Taranto, the peace of 680, until Romoald II\'s death (730).',
      '自罗莫阿尔德一世即位（662年）起：击退君士坦斯二世之远征（663年），征服阿普利亚与塔兰托，680年之和约，至罗莫阿尔德二世卒（730年）止。'),
    P(730, 742, 'Usurpation and Liutprand\'s impositions', '篡位与利乌特普兰德所立诸公',
      'From Audelais\' usurpation (730): Liutprand\'s nephew Gregory imposed (733), Godescalc elected against the king (739), until Liutprand restored Gisulf II (742).',
      '自奥德莱斯篡位（730年）起：利乌特普兰德立其侄格列高利（733年），戈德斯卡尔克违王命被推举（739年），至利乌特普兰德复立吉苏尔夫二世（742年）止。'),
    P(742, 758, 'Gisulf II and Liutprand', '吉苏尔夫二世与利乌特普兰德',
      'From Gisulf II\'s restoration (742): Ratchis\' ban on travel to Spoleto and Benevento, Liutprand\'s minority, until Desiderius took Benevento and installed Arechis II (758).',
      '自吉苏尔夫二世复位（742年）起：拉奇斯禁人前往斯波莱托与贝内文托，利乌特普兰德幼年在位，至德西德里乌斯取贝内文托、立阿雷基斯二世（758年）止。'),
    P(758, 774, 'Arechis II as duke', '公爵阿雷基斯二世',
      'From Arechis II\'s installation (758): the church of Santa Sofia (760), until the fall of Pavia (774).',
      '自阿雷基斯二世受立（758年）起：建圣索菲亚教堂（760年），至帕维亚陷落（774年）止。'),
    P(774, 806, 'Principality of Arechis II and Grimoald III', '阿雷基斯二世与格里莫阿尔德三世之亲王国',
      'From Arechis II\'s princely title (774): his laws and the palace at Salerno, submission to Charlemagne (787), Grimoald III\'s wars with Pepin of Italy, until Grimoald III\'s death (806).',
      '自阿雷基斯二世称亲王（774年）起：其立法与萨莱诺宫殿，降于查理曼（787年），格里莫阿尔德三世与意大利的丕平交战，至格里莫阿尔德三世卒（806年）止。'),
    P(806, 817, 'Grimoald IV', '格里莫阿尔德四世',
      'From Grimoald IV\'s election (806): the tribute to the Frankish emperor (812), until his murder (817).',
      '自格里莫阿尔德四世被推举（806年）起：向法兰克皇帝纳贡（812年），至其遇刺（817年）止。'),
    P(817, 839, 'Sico and Sicard', '西科与西卡尔德',
      'From Sico\'s accession (817): the wars against Naples and Amalfi, the Pactum Sicardi (836), until Sicard\'s murder (839).',
      '自西科即位（817年）起：征讨那不勒斯与阿马尔菲，西卡尔德协定（836年），至西卡尔德遇刺（839年）止。'),
    P(839, 849, 'Radelchis I and the civil war', '拉德尔基斯一世与内战',
      'From Radelchis I\'s accession (839): Siconulf proclaimed prince at Salerno, Saracen mercenaries on both sides and the emirate of Bari, until the Divisio (849).',
      '自拉德尔基斯一世即位（839年）起：西科努尔夫于萨莱诺称亲王，两方皆用萨拉森雇佣兵，巴里酋长国兴起，至分国协议（849年）止。'),
    P(849, 891, 'After the Divisio', '分国之后',
      'From the Divisio (849): the reduced principality of Benevento, Louis II\'s capture of Bari (871) and his arrest at Benevento, Capua\'s rise, until the Byzantines took Benevento (891).',
      '自分国协议（849年）起：缩小之贝内文托亲王国，路易二世攻取巴里（871年）并于贝内文托遭拘，卡普阿崛起，至拜占庭人取贝内文托（891年）止。'),
    P(897, 900, 'Radelchis II restored', '拉德尔基斯二世复位',
      'From Radelchis II\'s restoration (897): until Atenulf I of Capua took Benevento (899–900).',
      '自拉德尔基斯二世复位（897年）起：至卡普阿之阿泰努尔夫一世取贝内文托（899—900年）止。',
      short=('the start of a span after a gap (Ph2 c)', '中断后时段之开端（Ph2 c）'))],
    source=W + ';' + BR_LOM)
PH[ITA] = [x['phase_id'] for x in sorted(d.phases(ITA), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: every legacy row against the enwiki lists (a source on every row)
LIST = {SUE: 'Kingdom of the Suebi" (list of monarchs', VIS: 'Visigothic Kingdom" (list of kings', GEP: 'Gepids" (list of kings', ODO: 'Odoacer',
        OST: 'Ostrogothic Kingdom" (rulers', LOM: 'List of kings of the Lombards', SPO: 'List of Dukes of Spoleto', BEN: 'List of dukes and princes of Benevento',
        ITA: 'King of Italy'}
LIST_ZH = {SUE: '苏维汇王国”（君主列表', VIS: '西哥特王国”（国王列表', GEP: '格皮德人”（国王列表', ODO: '奥多亚克', OST: '东哥特王国”（统治者', LOM: '伦巴第国王列表',
           SPO: '斯波莱托公爵列表', BEN: '贝内文托公爵与亲王列表', ITA: '意大利国王'}
SRC = {SUE: W + ';' + BR_SUE + ';' + TAC, VIS: W + ';' + BR_VIS + ';' + TAC, GEP: W + ';' + BR_GEP + ';' + BONA, ODO: W + ';' + BR_ODO, OST: W + ';' + BR_OST,
       LOM: W + ';' + BR_LOM, SPO: W + ';' + BR_LOM, BEN: W + ';' + BR_LOM + ';' + TAC, ITA: W + ';' + BR_ITA}
def yr(s, e, sp, ep):
    a = ('fl. ' if sp == 'floruit' else 'c. ' if sp == 'circa' else '') + (str(s) if s != '' else '?')
    b = ('c. ' if ep == 'circa' else '') + (str(e) if e != '' else '?')
    return a if (s == e and sp == 'floruit') else f'{a}–{b}'
def yr_zh(s, e, sp, ep):
    a = ('约' if sp in ('floruit', 'circa') else '') + (f'{s}年' if s != '' else '？')
    b = ('约' if ep == 'circa' else '') + (f'{e}年' if e != '' else '？')
    return a + ('在位' if sp == 'floruit' else '') if (s == e and sp == 'floruit') else f'{a}—{b}'
# (legacy ruler_id or None, polity, role, title, name_en, name_zh, start, end, start_precision, end_precision, certainty, comment_en, comment_zh, extra source)
ROWS = [
    # --- Suebi
    ('R004009', SUE, MON, KING, 'Hermeric', '赫尔梅里克', 409, 438, 'circa', 'exact', C, 'king from at least 419, possibly 406; abdicated 438', '至迟419年为王，或早至406年；438年退位', ''),
    ('R004010', SUE, MON, KING, 'Rechila', '雷基拉', 438, 448, 'exact', 'exact', C, 'son of Hermeric; took Mérida and Seville', '赫尔梅里克之子；取梅里达与塞维利亚', ''),
    ('R004011', SUE, MON, KING, 'Rechiar', '雷基亚尔', 448, 456, 'exact', 'exact', C, 'son of Rechila; Catholic; executed after the Órbigo (December 456)', '雷基拉之子；奉大公教；奥尔维戈河之败后被处死（456年12月）', ''),
    ('R004012', SUE, RIV, KING, 'Aioulf', '艾奥乌尔夫', 456, 457, 'exact', 'exact', PR, 'a foreigner, perhaps Theodoric II\'s governor, who took the leadership; killed at Porto (June 457)', '外族人，或为狄奥多里克二世所置之总督，夺取领导权；457年6月死于波尔图', ''),
    ('R004013', SUE, MON, KING, 'Maldras', '马尔德拉斯', 456, 460, 'exact', 'exact', C, '"the Sueves set up Maldras as their king" (Hydatius); in opposition to Framta after 457', '“苏维汇人立马尔德拉斯为王”（许达提乌斯）；457年后与弗拉姆塔对立', ''),
    ('R004014', SUE, RIV, KING, 'Framta', '弗拉姆塔', 457, 457, 'exact', 'exact', PR, 'king of a rival faction, in opposition to Maldras', '对立一派之王，与马尔德拉斯对立', ''),
    (None, SUE, RIV, KING, 'Richimund', '里基蒙德', 457, 464, 'exact', 'exact', PR, 'successor of Framta at the head of the rival faction; perhaps the same person as Remismund', '继弗拉姆塔为对立一派之首；或与雷米斯蒙德为同一人', ''),
    ('R004015', SUE, MON, KING, 'Frumar', '弗鲁马尔', 460, 464, 'exact', 'exact', C, 'successor of Maldras', '马尔德拉斯之继承者', ''),
    ('R004016', SUE, MON, KING, 'Remismund', '雷米斯蒙德', 464, 469, 'exact', 'circa', C, 'reunited the Suebi; Arian under Visigothic influence; last attested when Hydatius\' chronicle ends (469)', '复统一苏维汇人；受西哥特影响改奉阿利乌斯派；许达提乌斯编年史终（469年）时为最后之记载', ''),
    ('R004017', SUE, MON, KING, 'Chararic', '沙拉里克', 550, 558, 'circa', 'circa', DI, 'after c. 550–558/559, known only from Gregory of Tours; his existence is sometimes doubted', '约550年后—558/559年，仅见于图尔的格列高利；其存在有时受质疑', ''),
    ('R004018', SUE, MON, KING, 'Ariamir', '阿里阿米尔', 558, 561, 'circa', 'circa', PR, '558/559–561/566; called the First Council of Braga (561)', '558/559—561/566年；召集第一次布拉加公会议（561年）', ''),
    ('R004019', SUE, MON, KING, 'Theodemar', '狄奥德马尔', 561, 570, 'circa', 'exact', PR, '561/566–570; perhaps the same person as Ariamir', '561/566—570年；或与阿里阿米尔为同一人', ''),
    ('R004020', SUE, MON, KING, 'Miro', '米罗', 570, 583, 'exact', 'exact', C, 'campaigned against the Ruccones (572); died after supporting Hermenegild at Seville (583)', '征讨鲁科内斯人（572年）；助赫尔梅内吉尔德于塞维利亚后卒（583年）', ''),
    ('R004021', SUE, MON, KING, 'Eboric', '埃博里克', 583, 584, 'exact', 'exact', C, 'deposed and put in a monastery by Audeca', '为奥德卡所废并送入修道院', ''),
    ('R004022', SUE, MON, KING, 'Audeca', '奥德卡', 584, 585, 'exact', 'exact', C, 'usurper; deposed by Liuvigild (585)', '篡位者；585年为利奥维吉尔德所废', ''),
    ('R004023', SUE, RIV, KING, 'Malaric', '马拉里克', 585, 585, 'exact', 'exact', PR, 'rose against the Goths after the conquest and was captured by Liuvigild\'s generals', '征服后起兵反抗哥特人，为利奥维吉尔德之将领所擒', ''),
    # --- Visigoths (D1 a: Alaric I to Wallia not entered, X1053)
    ('R004068', VIS, MON, KING, 'Theodoric I', '狄奥多里克一世', 418, 451, 'exact', 'exact', C, 'killed at the Catalaunian Plains', '殁于卡塔隆平原', ''),
    ('R004069', VIS, MON, KING, 'Thorismund', '托里斯蒙德', 451, 453, 'exact', 'exact', C, 'murdered by his brothers', '为其兄弟所杀', ''),
    ('R004070', VIS, MON, KING, 'Theodoric II', '狄奥多里克二世', 453, 466, 'exact', 'exact', C, 'murdered by Euric', '为尤里克所杀', ''),
    ('R004071', VIS, MON, KING, 'Euric', '尤里克', 466, 484, 'exact', 'exact', C, '', '', ''),
    ('R004072', VIS, MON, KING, 'Alaric II', '阿拉里克二世', 484, 507, 'exact', 'exact', C, 'killed at Vouillé', '殁于武耶', ''),
    ('R004073', VIS, MON, KING, 'Gesalec', '格萨莱克', 507, 511, 'exact', 'exact', C, 'driven out by Theodoric the Great', '为狄奥多里克大帝所逐', ''),
    ('R004074', VIS, RGT, REG, 'Theodoric the Great', '狄奥多里克大帝', 511, 526, 'exact', 'exact', C, 'regent for his grandson Amalaric; the Ostrogothic king (P00229)', '为其外孙阿马拉里克摄政；东哥特国王（P00229）', ''),
    ('R004075', VIS, MON, KING, 'Amalaric', '阿马拉里克', 511, 531, 'exact', 'exact', C, 'king from 511, under Theodoric\'s regency to 526 (the legacy row began in 522)', '511年为王，至526年由狄奥多里克摄政（旧数据始于522年）', ''),
    ('R004076', VIS, MON, KING, 'Theudis', '托伊迪斯', 531, 548, 'exact', 'exact', C, 'an Ostrogothic general; Zeumer 531–548', '东哥特将领；措伊默作531—548年', ZEU),
    ('R004077', VIS, MON, KING, 'Theudigisel', '托伊迪吉塞尔', 548, 549, 'exact', 'exact', C, 'Zeumer June 548 – December 549', '措伊默作548年6月—549年12月', ZEU),
    ('R004078', VIS, MON, KING, 'Agila I', '阿吉拉一世', 549, 554, 'exact', 'exact', C, 'murdered by his men at Mérida (March 554; Zeumer 555)', '554年3月于梅里达为部下所杀（措伊默作555年）', ZEU),
    (None, VIS, RIV, KING, 'Athanagild', '阿塔纳吉尔德', 551, 554, 'exact', 'exact', C, 'in revolt against Agila from 551, with Byzantine help', '551年起借拜占庭之助反抗阿吉拉', ''),
    ('R004079', VIS, MON, KING, 'Athanagild', '阿塔纳吉尔德', 554, 567, 'exact', 'exact', C, 'sole king from Agila\'s death (554; the list counts to 568); died at Toledo (December 567)', '阿吉拉卒（554年）后独为王（列表计至568年）；567年12月卒于托莱多', ''),
    ('R004080', VIS, MON, KING, 'Liuva I', '利乌瓦一世', 568, 572, 'exact', 'exact', C, 'raised at Narbonne; ruled Narbonensis from 569 (the legacy row 567–573)', '于纳博讷被立；569年起统治纳博讷西斯（旧数据为567—573年）', ''),
    ('R004081', VIS, MON, KING, 'Liuvigild', '利奥维吉尔德', 568, 586, 'exact', 'exact', C, 'co-king with his brother from 568 (the list 569; Zeumer August–November 568), sole king from 572', '568年起与其兄共治（列表作569年；措伊默作568年8—11月），572年起独治', ZEU),
    (None, VIS, RIV, KING, 'Hermenegild', '赫尔梅内吉尔德', 580, 584, 'exact', 'exact', C, 'Liuvigild\'s son, sub-king in Baetica, rebelled as a Catholic (579/580); captured 584, killed 585', '利奥维吉尔德之子，贝提卡之副王，以大公教徒身份叛乱（579/580年）；584年被擒，585年被杀', ''),
    ('R004082', VIS, MON, KING, 'Reccared I', '雷卡雷德一世', 586, 601, 'exact', 'exact', C, 'sub-king in Narbonensis before 586 (not counted); first Catholic king', '586年前为纳博讷西斯副王（不计）；首位大公教国王', ZEU),
    ('R004083', VIS, MON, KING, 'Liuva II', '利乌瓦二世', 601, 603, 'exact', 'exact', C, 'son of Reccared; overthrown by Witteric', '雷卡雷德之子；为维特里克所推翻', ZEU),
    ('R004084', VIS, MON, KING, 'Witteric', '维特里克', 603, 610, 'exact', 'exact', C, '', '', ''),
    ('R004085', VIS, MON, KING, 'Gundemar', '贡德马尔', 610, 612, 'exact', 'exact', C, '', '', ''),
    ('R004086', VIS, MON, KING, 'Sisebut', '西塞布特', 612, 621, 'exact', 'exact', C, '', '', ''),
    (None, VIS, MON, KING, 'Reccared II', '雷卡雷德二世', 621, 621, 'exact', 'exact', C, 'son of Sisebut; reigned a few months', '西塞布特之子；在位数月', ''),
    ('R004087', VIS, MON, KING, 'Suintila', '苏因提拉', 621, 631, 'exact', 'exact', C, 'his son Reccimer, associate from 626, not entered (named beside him only)', '其子雷基默626年起为共治者，未录（仅附其名）', ''),
    ('R004088', VIS, MON, KING, 'Sisenand', '西塞南德', 631, 636, 'exact', 'exact', C, '', '', ''),
    (None, VIS, RIV, KING, 'Iudila', '尤迪拉', 632, 633, 'exact', 'exact', PR, 'rebel against Sisenand who struck coins as king at Mérida and Granada', '反抗西塞南德之叛者，于梅里达与格拉纳达以王名铸币', ''),
    ('R004089', VIS, MON, KING, 'Chintila', '钦蒂拉', 636, 640, 'exact', 'exact', C, 'the legacy row ended in 639', '旧数据止于639年', ''),
    ('R004090', VIS, MON, KING, 'Tulga', '图尔加', 640, 642, 'exact', 'exact', C, 'deposed by Chindasuinth (April 642); the list gives 640–641', '642年4月为金达斯温斯所废；列表作640—641年', ''),
    ('R004091', VIS, MON, KING, 'Chindasuinth', '金达斯温斯', 642, 653, 'exact', 'exact', C, 'the list gives 641; his coup is dated April 642 (Tacitus, the legacy row)', '列表作641年；其政变在642年4月（塔西佗地图集、旧数据）', ''),
    ('R004092', VIS, MON, KING, 'Recceswinth', '雷塞斯温斯', 653, 672, 'exact', 'exact', C, 'co-king with his father from 649, sole king from 653 (junior years not counted, as S255; the legacy row began in 649)', '649年起与其父共治，653年起独治（共治年不计，同S255；旧数据始于649年）', ''),
    ('R004093', VIS, MON, KING, 'Wamba', '旺巴', 672, 680, 'exact', 'exact', C, '', '', ''),
    (None, VIS, RIV, KING, 'Paul', '保罗', 672, 673, 'exact', 'exact', C, 'Wamba\'s general, proclaimed king in Septimania; defeated at Nîmes (673)', '旺巴之将领，于塞普提曼尼亚称王；673年败于尼姆', ''),
    ('R004094', VIS, MON, KING, 'Erwig', '埃尔维格', 680, 687, 'exact', 'exact', C, '', '', ''),
    ('R004095', VIS, MON, KING, 'Egica', '埃吉卡', 687, 702, 'exact', 'exact', C, 'the legacy row ended in 703', '旧数据止于703年', ''),
    (None, VIS, RIV, KING, 'Suniefred', '苏尼弗雷德', 693, 693, 'exact', 'exact', PR, 'rebel against Egica who struck coins as king at Toledo', '反抗埃吉卡之叛者，于托莱多以王名铸币', ''),
    ('R004096', VIS, MON, KING, 'Wittiza', '维蒂萨', 702, 710, 'exact', 'exact', C, 'co-king with Egica from 694, sole king from 702/703 (junior years not counted)', '694年起与埃吉卡共治，702/703年起独治（共治年不计）', ''),
    ('R004097', VIS, MON, KING, 'Roderic', '罗德里克', 710, 711, 'exact', 'exact', C, 'ruled Lusitania and Carthaginiensis; killed at Guadalete', '统治卢西塔尼亚与迦太基嫩西斯；殁于瓜达莱特', ''),
    ('R004098', VIS, MON, KING, 'Achila II', '阿吉拉二世', 711, 714, 'exact', 'exact', PR, 'in Tarraconensis and Narbonensis, in opposition to Roderic (the legacy row began in 710)', '据塔拉科嫩西斯与纳博讷西斯，与罗德里克对立（旧数据始于710年）', ''),
    ('R004099', VIS, MON, KING, 'Ardo', '阿尔多', 714, 721, 'exact', 'exact', PR, 'in Narbonensis only', '仅据纳博讷西斯', ''),
    # --- Gepids (the kings of c. 460–488 unknown)
    ('R004212', GEP, MON, KING, 'Ardaric', '阿尔达里克', 454, '', 'exact', 'unknown', C, 'led the victory at the Nedao (454); his death is not recorded (the legacy row ended in 460)', '率众胜于内达奥河（454年）；卒年无载（旧数据止于460年）', BONA),
    ('R004213', GEP, MON, KING, 'Thraustila', '特劳斯提拉', 488, '', 'floruit', 'unknown', C, 'fought Theodoric at the Vuka (488/489; the legacy row 460–489 had no source)', '于武卡河与狄奥多里克交战（488/489年；旧数据460—489年无出处）', ''),
    (None, GEP, MON, KING, 'Thrasaric', '特拉萨里克', 504, '', 'floruit', 'unknown', PR, 'son of Thraustila, held Sirmium, perhaps under Ostrogothic lordship, until Pitzia\'s campaign (504)', '特劳斯提拉之子，据锡尔米乌姆，或在东哥特宗主下，至皮齐亚之征（504年）', ''),
    ('R004214', GEP, MON, KING, 'Elemund', '埃勒蒙德', '', 548, 'unknown', 'exact', C, 'accession unknown (the legacy row began in 504); his son Ustrigotthus fled to the Lombards', '即位年不详（旧数据始于504年）；其子乌斯特里戈图斯奔伦巴第人', ''),
    ('R004215', GEP, MON, KING, 'Thurisind', '图里辛德', 548, 560, 'exact', 'circa', C, '', '', ''),
    ('R004216', GEP, MON, KING, 'Cunimund', '库尼蒙德', 560, 567, 'circa', 'exact', C, 'killed by Alboin (567)', '为阿尔博因所杀（567年）', ''),
    # --- Odoacer
    ('R004291', ODO, MON, KING, 'Odoacer', '奥多亚克', 476, 493, 'exact', 'exact', C, '4 September 476 – 15 March 493 (proclaimed by the troops on 23 August)', '476年9月4日—493年3月15日（8月23日为军队拥立）', ''),
    # --- Ostrogoths (D2 a: the Pannonian kings added)
    (None, OST, MON, KING, 'Valamir', '瓦拉米尔', 454, 469, 'circa', 'exact', PR, 'king of the Goths under Attila from 447; counted from the independence of 454; killed in a Scirian raid before Bolia (469); his brothers Theodemir and Vidimir ruled parts of Pannonia beside him', '自447年于阿提拉治下为哥特人之王；自454年独立起计；博利亚之役前死于斯基里人之袭（469年）；其弟狄奥德米尔与维迪米尔与之分治潘诺尼亚之一部', ''),
    (None, OST, MON, KING, 'Theodemir', '狄奥德米尔', 469, 474, 'exact', 'exact', PR, 'brother of Valamir; led the Goths into Moesia and Macedonia (473); died at Cyrrhus (474; the table gives 475)', '瓦拉米尔之弟；率哥特人入默西亚与马其顿（473年）；卒于基鲁斯（474年；该表作475年）', ''),
    ('R004371', OST, MON, KING, 'Theodoric the Great', '狄奥多里克大帝', 474, 526, 'exact', 'exact', C, 'co-king from 471, king from his father\'s death (474; junior years not counted); king of Italy from 493 (the legacy row began in 493)', '471年起共治，其父卒（474年）后为王（共治年不计）；493年起为意大利国王（旧数据始于493年）', ''),
    ('R004372', OST, MON, KING, 'Athalaric', '阿塔拉里克', 526, 534, 'exact', 'exact', C, 'a minor, under his mother\'s regency', '幼主，由其母摄政', ''),
    (None, OST, RGT, REG, 'Amalasuintha', '阿马拉苏因塔', 526, 534, 'exact', 'exact', C, 'regent for her son Athalaric, "de facto ruler since 526"', '为其子阿塔拉里克摄政，“自526年为实际统治者”', ''),
    ('R004373', OST, MON, QUEEN, 'Amalasuintha', '阿马拉苏因塔', 534, 535, 'exact', 'exact', C, 'queen after Athalaric\'s death; killed by Theodahad', '阿塔拉里克卒后为女王；为狄奥达哈德所杀', ''),
    ('R004374', OST, MON, KING, 'Theodahad', '狄奥达哈德', 534, 536, 'exact', 'exact', C, 'co-ruler with Amalasuintha, then sole king; deposed and killed', '先与阿马拉苏因塔共治，后独为王；被废并被杀', ''),
    ('R004375', OST, MON, KING, 'Vitiges', '维提吉斯', 536, 540, 'exact', 'exact', C, 'captured at Ravenna (540)', '于拉韦纳被俘（540年）', ''),
    ('R004376', OST, MON, KING, 'Ildibad', '伊尔迪巴德', 540, 541, 'exact', 'exact', C, '', '', ''),
    ('R004377', OST, MON, KING, 'Eraric', '埃拉里克', 541, 541, 'exact', 'exact', C, 'a Rugian, reigned five months', '鲁吉人，在位五月', ''),
    ('R004378', OST, MON, KING, 'Totila', '托蒂拉', 541, 552, 'exact', 'exact', C, 'killed at Taginae', '殁于塔吉纳', ''),
    ('R004379', OST, MON, KING, 'Teia', '泰亚', 552, 553, 'exact', 'exact', C, 'killed at Mons Lactarius (October 552 or early 553; the table gives 552)', '殁于拉克塔里乌斯山（552年10月或553年初；该表作552年）', ''),
    # --- Lombards (D3 a: the kings before Italy added)
    (None, LOM, MON, KING, 'Wacho', '瓦乔', 510, 539, 'circa', 'exact', PR, 'killed his uncle Tato (c. 510); the first king in a contemporary source (Procopius); livius 508–540', '杀其叔塔托（约510年）；同时代史料（普罗科匹厄斯）所载首位国王；livius作508—540年', LIV_LOM + ';' + WH_LOM),
    (None, LOM, MON, KING, 'Walthari', '瓦尔塔里', 539, 546, 'exact', 'exact', PR, 'son of Wacho, a minor; the last of the Lethings', '瓦乔之子，幼主；莱辛王室之末', LIV_LOM),
    (None, LOM, RGT, REG, 'Audoin', '奥杜因', 540, 546, 'circa', 'exact', PR, 'regent for Walthari (enwiki "Audoin")', '为瓦尔塔里摄政（英文维基“奥杜因”）', ''),
    (None, LOM, MON, KING, 'Audoin', '奥杜因', 546, 565, 'exact', 'exact', PR, 'founder of the Gausian house (Britannica 546); led the Lombards into Pannonia; died 560 or 565', '高西王室之祖（大英百科作546年）；率伦巴第人入潘诺尼亚；卒于560或565年', LIV_LOM + ';' + WH_LOM),
    ('R004681', LOM, MON, KING, 'Alboin', '阿尔博因', 565, 572, 'exact', 'exact', C, 'succeeded about 565 (Britannica; others 560); led the Lombards into Italy; murdered at Verona (28 June 572; the legacy row began in 568)', '约565年继位（大英百科；或作560年）；率伦巴第人入意大利；572年6月28日于维罗纳遇刺（旧数据始于568年）', ''),
    ('R004682', LOM, MON, KING, 'Cleph', '克莱夫', 572, 574, 'exact', 'exact', C, 'murdered; the ten years without a king followed', '遇刺；其后十年无王', ''),
    ('R004683', LOM, MON, KING, 'Authari', '奥塔里', 584, 590, 'exact', 'exact', C, 'son of Cleph', '克莱夫之子', ''),
    ('R004684', LOM, MON, KING, 'Agilulf', '阿吉卢夫', 591, 616, 'exact', 'circa', C, 'cousin of Authari, husband of Theodelinda', '奥塔里之堂兄弟，狄奥德琳达之夫', ''),
    ('R004685', LOM, MON, KING, 'Adaloald', '阿达洛阿尔德', 616, 626, 'circa', 'circa', C, 'a minor under Theodelinda; deposed', '幼主，由狄奥德琳达辅政；被废', ''),
    ('R004686', LOM, MON, KING, 'Arioald', '阿里奥阿尔德', 626, 636, 'circa', 'exact', C, 'husband of Gundeperga, Theodelinda\'s daughter', '狄奥德琳达之女贡德佩尔加之夫', ''),
    ('R004687', LOM, MON, KING, 'Rothari', '罗塔里', 636, 652, 'exact', 'exact', C, 'issued the Edict of Rothari (643)', '颁《罗塔里法典》（643年）', ''),
    ('R004688', LOM, MON, KING, 'Rodoald', '罗多阿尔德', 652, 653, 'exact', 'exact', C, '', '', ''),
    ('R004689', LOM, MON, KING, 'Aripert I', '阿里佩尔特一世', 653, 661, 'exact', 'exact', C, 'nephew of Theodelinda', '狄奥德琳达之侄', ''),
    ('R004690', LOM, MON, KING, 'Godepert', '戈德佩尔特', 661, 662, 'exact', 'exact', C, 'co-king with his brother; killed by Grimoald', '与其弟共治；为格里莫阿尔德所杀', ''),
    ('R004691', LOM, MON, KING, 'Perctarit', '佩尔克塔里特', 661, 662, 'exact', 'exact', C, 'co-king at Milan; fled from Grimoald', '于米兰共治；逃避格里莫阿尔德', ''),
    ('R004692', LOM, MON, KING, 'Grimoald', '格里莫阿尔德', 662, 671, 'exact', 'exact', C, 'duke of Benevento (P00260), king by force; married Aripert I\'s daughter', '贝内文托公爵（P00260），以武力为王；娶阿里佩尔特一世之女', ''),
    ('R004693', LOM, MON, KING, 'Garibald', '加里巴尔德', 671, 671, 'exact', 'exact', C, 'Grimoald\'s young son, deposed', '格里莫阿尔德之幼子，被废', ''),
    ('R004694', LOM, MON, KING, 'Perctarit', '佩尔克塔里特', 671, 688, 'exact', 'exact', C, 'restored from exile (Britannica 672)', '流亡归来复位（大英百科作672年）', ''),
    (None, LOM, RIV, KING, 'Alahis', '阿拉希斯', 688, 689, 'exact', 'exact', C, 'duke of Trent and Brescia, rebel who seized Pavia; killed at Coronate', '特伦托与布雷西亚公爵，叛乱夺取帕维亚；殁于科罗纳泰', ''),
    ('R004695', LOM, MON, KING, 'Cunipert', '库尼佩尔特', 688, 700, 'exact', 'exact', C, 'co-king with his father from 680 (not counted)', '680年起与其父共治（不计）', ''),
    ('R004696', LOM, MON, KING, 'Liutpert', '利乌特佩尔特', 700, 701, 'exact', 'exact', C, 'a minor, deposed by Raginpert', '幼主，为拉吉佩尔特所废', ''),
    ('R004697', LOM, MON, KING, 'Raginpert', '拉吉佩尔特', 701, 701, 'exact', 'exact', C, 'son of Godepert; died after a few months', '戈德佩尔特之子；数月后卒', ''),
    ('R004698', LOM, MON, KING, 'Liutpert', '利乌特佩尔特', 701, 702, 'exact', 'exact', PR, 'restored by his regent Ansprand after Raginpert\'s death, until Aripert II captured him (702; enwiki "Liutpert"; the list folds this into one row)', '拉吉佩尔特卒后由其摄政安斯普兰德复立，至阿里佩尔特二世擒之（702年；英文维基“利乌特佩尔特”；列表并为一条）', ''),
    ('R004699', LOM, MON, KING, 'Aripert II', '阿里佩尔特二世', 701, 712, 'exact', 'exact', C, 'son of Raginpert', '拉吉佩尔特之子', ''),
    ('R004700', LOM, MON, KING, 'Ansprand', '安斯普兰德', 712, 712, 'exact', 'exact', C, 'returned from Bavarian exile; died three months later', '自巴伐利亚流亡归来；三月后卒', ''),
    ('R004701', LOM, MON, KING, 'Liutprand', '利乌特普兰德', 712, 744, 'exact', 'exact', C, 'son of Ansprand', '安斯普兰德之子', ''),
    ('R004702', LOM, MON, KING, 'Hildeprand', '希尔德普兰德', 744, 744, 'exact', 'exact', C, 'co-king from 735 (not counted); deposed within months', '735年起共治（不计）；数月内被废', ''),
    ('R004703', LOM, MON, KING, 'Ratchis', '拉奇斯', 744, 749, 'exact', 'exact', C, 'duke of Friuli; abdicated to become a monk', '弗留利公爵；退位为修士', ''),
    ('R004704', LOM, MON, KING, 'Aistulf', '艾斯图尔夫', 749, 756, 'exact', 'exact', C, 'brother of Ratchis; took Ravenna (751)', '拉奇斯之弟；取拉韦纳（751年）', ''),
    (None, LOM, RIV, KING, 'Ratchis', '拉奇斯', 756, 757, 'exact', 'exact', PR, 'left his monastery and claimed the throne after Aistulf\'s death; withdrew before Desiderius and the pope (enwiki "Ratchis")', '艾斯图尔夫卒后出修道院争位；在德西德里乌斯与教宗前退让（英文维基“拉奇斯”）', ''),
    ('R004705', LOM, MON, KING, 'Desiderius', '德西德里乌斯', 756, 774, 'exact', 'exact', C, 'captured at Pavia (June 774); his son Adelchis, crowned co-king (759), not in the list', '于帕维亚被擒（774年6月）；其子阿德尔基斯加冕为共治王（759年），不在列表中', ''),
    # --- Spoleto
    ('R004706', SPO, MON, DUKE, 'Faroald I', '法罗阿尔德一世', 570, 592, 'circa', 'exact', PR, 'seized Nursia and Spoleto by 575/576', '至575/576年已取努尔西亚与斯波莱托', ''),
    ('R004707', SPO, MON, DUKE, 'Ariulf', '阿里乌尔夫', 592, 602, 'exact', 'exact', C, 'attacked Rome (592; Gregory I\'s letters)', '攻罗马（592年；格列高利一世书信）', ''),
    ('R004708', SPO, MON, DUKE, 'Theodelap', '狄奥德拉普', 602, 650, 'exact', 'exact', PR, 'son of Faroald I', '法罗阿尔德一世之子', ''),
    ('R004709', SPO, MON, DUKE, 'Atto', '阿托', 650, 665, 'exact', 'exact', PR, '', '', ''),
    ('R004710', SPO, MON, DUKE, 'Transamund I', '特兰萨蒙德一世', 665, 703, 'exact', 'exact', PR, 'count of Capua, made duke by King Grimoald, whose daughter he married', '卡普阿伯爵，格里莫阿尔德王立之为公爵并以女妻之', ''),
    ('R004711', SPO, MON, DUKE, 'Faroald II', '法罗阿尔德二世', 703, 724, 'exact', 'exact', PR, 'deposed by his son', '为其子所废', ''),
    ('R004712', SPO, MON, DUKE, 'Transamund II', '特兰萨蒙德二世', 724, 739, 'exact', 'exact', C, 'first reign; driven out by Liutprand', '首次在位；为利乌特普兰德所逐', ''),
    ('R004713', SPO, MON, DUKE, 'Hilderic', '希尔德里克', 739, 739, 'exact', 'exact', C, 'installed by Liutprand; killed by Transamund (740)', '利乌特普兰德所立；为特兰萨蒙德所杀（740年）', ''),
    ('R004714', SPO, MON, DUKE, 'Transamund II', '特兰萨蒙德二世', 739, 742, 'exact', 'exact', C, 'second reign; sent to a monastery by Liutprand (742)', '再次在位；742年为利乌特普兰德送入修道院', ''),
    # --- Benevento
    ('R004751', BEN, MON, DUKE, 'Zotto', '佐托', 571, 591, 'circa', 'exact', PR, 'the list gives 571–591 (the legacy row began c. 577)', '列表作571—591年（旧数据始于约577年）', ''),
    ('R004752', BEN, MON, DUKE, 'Arechis I', '阿雷基斯一世', 591, 641, 'exact', 'exact', C, 'Zotto\'s nephew from Friuli', '佐托之侄，来自弗留利', ''),
    ('R004753', BEN, MON, DUKE, 'Aiulf I', '艾乌尔夫一世', 641, 642, 'exact', 'exact', C, '', '', ''),
    ('R004754', BEN, MON, DUKE, 'Radoald', '拉多阿尔德', 642, 647, 'exact', 'exact', C, 'son of Gisulf II of Friuli, raised by Arechis I', '弗留利之吉苏尔夫二世之子，由阿雷基斯一世抚养', ''),
    ('R004755', BEN, MON, DUKE, 'Grimoald I', '格里莫阿尔德一世', 647, 662, 'exact', 'exact', C, 'then king of the Lombards (662–671, P00257)', '其后为伦巴第国王（662—671年，P00257）', ''),
    ('R004756', BEN, MON, DUKE, 'Romoald I', '罗莫阿尔德一世', 662, 687, 'exact', 'exact', C, '', '', ''),
    ('R004757', BEN, MON, DUKE, 'Grimoald II', '格里莫阿尔德二世', 687, 689, 'exact', 'exact', C, '', '', ''),
    ('R004758', BEN, MON, DUKE, 'Gisulf I', '吉苏尔夫一世', 689, 706, 'exact', 'exact', C, '', '', ''),
    ('R004759', BEN, MON, DUKE, 'Romoald II', '罗莫阿尔德二世', 706, 730, 'exact', 'exact', C, '', '', ''),
    ('R004760', BEN, MON, DUKE, 'Audelais', '奥德莱斯', 730, 732, 'exact', 'exact', C, 'usurper', '篡位者', ''),
    ('R004761', BEN, MON, DUKE, 'Gregory', '格列高利', 733, 739, 'exact', 'exact', C, 'Liutprand\'s nephew, imposed by the king', '利乌特普兰德之侄，由国王所立', ''),
    ('R004762', BEN, MON, DUKE, 'Godescalc', '戈德斯卡尔克', 739, 742, 'exact', 'exact', C, 'elected without the king\'s approval; killed', '未经国王同意被推举；被杀', ''),
    ('R004763', BEN, MON, DUKE, 'Gisulf II', '吉苏尔夫二世', 742, 751, 'exact', 'exact', C, 'son of Romoald II, restored by Liutprand', '罗莫阿尔德二世之子，由利乌特普兰德复立', ''),
    ('R004764', BEN, MON, DUKE, 'Liutprand', '利乌特普兰德', 751, 758, 'exact', 'exact', C, 'a minor', '幼主', ''),
    ('R004765', BEN, MON, DUKE, 'Arechis II', '阿雷基斯二世', 758, 774, 'exact', 'exact', C, 'installed by Desiderius, his father-in-law; prince from 774', '其岳父德西德里乌斯所立；774年起为亲王', ''),
    ('R005888', BEN, MON, PRINCE, 'Arechis II', '阿雷基斯二世', 774, 787, 'exact', 'exact', C, '"independent of any royal authority"; submitted to Charlemagne (787)', '“独立于任何王权”；787年降于查理曼', ''),
    ('R005889', BEN, MON, PRINCE, 'Grimoald III', '格里莫阿尔德三世', 787, 806, 'exact', 'exact', C, 'son of Arechis II, released by Charlemagne', '阿雷基斯二世之子，由查理曼释回', ''),
    ('R005890', BEN, MON, PRINCE, 'Grimoald IV', '格里莫阿尔德四世', 806, 817, 'exact', 'exact', C, 'Grimoald III\'s treasurer, elected', '格里莫阿尔德三世之司库，被推举', ''),
    ('R005891', BEN, MON, PRINCE, 'Sico', '西科', 817, 832, 'exact', 'exact', C, 'gastald of Acerenza', '阿切伦扎之加斯塔尔德', ''),
    ('R005892', BEN, MON, PRINCE, 'Sicard', '西卡尔德', 832, 839, 'exact', 'exact', C, 'son of Sico; murdered', '西科之子；遇刺', ''),
    ('R005893', BEN, MON, PRINCE, 'Radelchis I', '拉德尔基斯一世', 839, 851, 'exact', 'exact', C, 'Sicard\'s treasurer', '西卡尔德之司库', ''),
    (None, BEN, RIV, PRINCE, 'Siconulf', '西科努尔夫', 839, 849, 'exact', 'exact', C, 'Sicard\'s brother, proclaimed prince at Salerno; prince of Salerno by the Divisio (849; P00346)', '西卡尔德之弟，于萨莱诺称亲王；依分国协议为萨莱诺亲王（849年；P00346）', ''),
    ('R005894', BEN, MON, PRINCE, 'Radelgar', '拉德尔加尔', 851, 854, 'exact', 'exact', C, '', '', ''),
    ('R005895', BEN, MON, PRINCE, 'Adelchis', '阿德尔基斯', 854, 878, 'exact', 'exact', C, 'held Louis II prisoner at Benevento (871)', '于贝内文托拘禁路易二世（871年）', ''),
    ('R005896', BEN, MON, PRINCE, 'Waifer', '瓦伊费尔', 878, 881, 'exact', 'exact', C, '', '', ''),
    ('R005897', BEN, MON, PRINCE, 'Radelchis II', '拉德尔基斯二世', 881, 884, 'exact', 'exact', C, 'first reign; deposed', '首次在位；被废', ''),
    ('R005898', BEN, MON, PRINCE, 'Aiulf II', '艾乌尔夫二世', 884, 890, 'exact', 'exact', C, '', '', ''),
    ('R005899', BEN, MON, PRINCE, 'Orso', '奥尔索', 890, 891, 'exact', 'exact', C, 'a minor; deposed when the Byzantines took Benevento', '幼主；拜占庭取贝内文托时被废', ''),
    ('R005901', BEN, MON, PRINCE, 'Radelchis II', '拉德尔基斯二世', 897, 900, 'exact', 'exact', C, 'restored; Peter, bishop of Benevento, regent in 897 (not entered); deposed by Atenulf I', '复位；897年贝内文托主教彼得摄政（未录）；为阿泰努尔夫一世所废', ''),
    # --- Kingdom of Italy (add)
    (None, ITA, MON, KING, 'Louis II', '路易二世', 855, 875, 'exact', 'exact', C, 'king of Italy from 844 under Lothair I, sole king from the Treaty of Prüm; emperor from 850', '844年起于洛泰尔一世治下为意大利王，普吕姆条约后独为王；850年起为皇帝', ''),
    (None, ITA, MON, KING, 'Charles the Bald', '秃头查理', 875, 877, 'exact', 'exact', C, 'king of West Francia (P00339); crowned emperor 25 December 875', '西法兰克国王（P00339）；875年12月25日加冕为皇帝', ''),
    (None, ITA, MON, KING, 'Carloman', '卡洛曼', 877, 879, 'exact', 'exact', C, 'king of Bavaria (a part of East Francia, P00338)', '巴伐利亚国王（东法兰克之一部，P00338）', ''),
    (None, ITA, MON, KING, 'Charles the Fat', '胖子查理', 879, 887, 'exact', 'exact', C, 'crowned at Ravenna (880); emperor 881; king of East Francia (882) and West Francia (884); deposed November 887', '于拉韦纳加冕（880年）；881年为皇帝；东法兰克（882年）与西法兰克（884年）国王；887年11月被废', ''),
    (None, ITA, MON, KING, 'Berengar I', '贝伦加尔一世', 888, 924, 'exact', 'exact', C, 'margrave of Friuli, elected 888; reduced to the north-east by his rivals; emperor 915; murdered at Verona (7 April 924)', '弗留利边伯，888年被选立；为诸对手逼处东北；915年为皇帝；924年4月7日于维罗纳遇刺', ''),
    (None, ITA, MON, KING, 'Guy', '圭多', 889, 894, 'exact', 'exact', C, 'Guy III of Spoleto, crowned February 889 after defeating Berengar on the Trebbia; emperor 891', '斯波莱托之圭多三世，于特雷比亚河败贝伦加尔后889年2月加冕；891年为皇帝', ''),
    (None, ITA, MON, KING, 'Lambert', '兰贝托', 894, 898, 'exact', 'exact', C, 'son of Guy, co-king from 891 (not counted); divided Italy with Berengar (896); died 15 October 898', '圭多之子，891年起共治（不计）；与贝伦加尔分治意大利（896年）；898年10月15日卒', ''),
    (None, ITA, RIV, KING, 'Arnulf', '阿努尔夫', 894, 896, 'exact', 'exact', C, 'king of East Francia; crowned at Pavia (894) and emperor at Rome (896); lost control of Italy in 896', '东法兰克国王；于帕维亚加冕（894年），于罗马为皇帝（896年）；896年失去对意大利之控制', ''),
    (None, ITA, MON, KING, 'Louis III', '路易三世', 900, 905, 'exact', 'exact', C, 'Louis the Blind, king of Provence, invited by Berengar\'s opponents; emperor 901; blinded at Verona (905)', '瞎子路易，普罗旺斯国王，应贝伦加尔之反对者邀请；901年为皇帝；905年于维罗纳被刺瞎', ''),
    (None, ITA, MON, KING, 'Rudolph II', '鲁道夫二世', 922, 926, 'exact', 'exact', C, 'king of Upper Burgundy (P00404); defeated Berengar at Fiorenzuola (923); left Italy in 926', '上勃艮第国王（P00404）；923年于菲奥伦佐拉败贝伦加尔；926年离开意大利', ''),
    (None, ITA, MON, KING, 'Hugh', '于格', 926, 947, 'exact', 'exact', C, 'count of Arles, elected by Berengar\'s partisans; retired to Provence (945–947)', '阿尔勒伯爵，为贝伦加尔一派推举；退居普罗旺斯（945—947年）', ''),
    (None, ITA, MON, KING, 'Lothair II', '洛泰尔二世', 947, 950, 'exact', 'exact', C, 'co-king from 931 (not counted); sole king under Berengar of Ivrea\'s control; died 22 November 950', '931年起共治（不计）；在伊夫雷亚之贝伦加尔控制下独为王；950年11月22日卒', ''),
    (None, ITA, MON, KING, 'Berengar II', '贝伦加尔二世', 950, 961, 'exact', 'exact', C, 'margrave of Ivrea, crowned December 950; Otto I\'s vassal from 952; deposed late 961', '伊夫雷亚边伯，950年12月加冕；952年起为奥托一世之藩属；961年末被废', ''),
    (None, ITA, MON, KING, 'Adalbert', '阿达尔贝托', 950, 961, 'exact', 'exact', C, 'son of Berengar II, crowned with him; claimed the kingdom until 965', '贝伦加尔二世之子，与其父同时加冕；至965年仍争王位', ''),
]
LEG = {r['ruler_id'] for p in (SUE, VIS, GEP, ODO, OST, LOM, SPO, BEN) for r in d.rulers(p)}
assert len(LEG) == 124, len(LEG)
USED, N_ADD, N_SET = set(), 0, 0
for rid, pol, role, title, en, zh, s, e, sp, ep, cert, cen, czh, xsrc in ROWS:
    src = SRC[pol] + (';' + xsrc if xsrc else '')
    if pol == LOM and int(s or 0) < 568:
        src = W + ';' + BR_LOM
        src += (';' + xsrc if xsrc else '')
    rng, rng_zh = yr(s, e, sp, ep), yr_zh(s, e, sp, ep)
    nen = f'enwiki "{LIST[pol]}"' + (')' if '(' in LIST[pol] else '') + f': {rng}' + (f'; {cen}' if cen else '')
    nzh = f'英文维基“{LIST_ZH[pol]}' + ('）' if '（' in LIST_ZH[pol] else '”') + f'：{rng_zh}' + (f'；{czh}' if czh else '')
    f = dict(role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
             is_acting='false', certainty=cert, note_en=nen, note_zh=nzh)
    if rid:
        assert rid in LEG and rid not in USED, rid
        assert next(r for r in d.t['rulers'] if r['ruler_id'] == rid)['polity_id'] == pol, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid); N_SET += 1
    else:
        d.add_ruler(pol, source=src, **f); N_ADD += 1
assert USED == LEG, sorted(LEG - USED)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows
for pid_ in (SUE, VIS, GEP, ODO, OST, LOM, SPO, BEN):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W, sp='', ep=''):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src,
                    start_precision=sp, end_precision=ep)
# Suebi
A(SUE, 'ethnic_group', 'eth.suebi', 'ruling', 409, 585, 'The Suebic royal houses and army in a Hispano-Roman population', '苏维汇王室与军队，居于西班牙—罗马人之中')
A(SUE, 'language', 'lang.latin', 'official', 409, 585, 'Latin, the language of the kings\' coins, councils and charters', '拉丁语，诸王钱币、公会议与文书之语言')
A(SUE, 'language', 'lang.suebi', 'minor', 409, 585, 'The Suebic language of the settlers, unattested in writing', '定居者之苏维汇语，无文字记载', cert=PR, primary=F)
A(SUE, 'religion', 'rel.germanic_paganism', 'official', 409, 448, 'The Suebi were pagans on arrival (Hydatius)', '苏维汇人初至时为异教徒（许达提乌斯）', cert=PR)
A(SUE, 'religion', 'rel.catholicism', 'official', 448, 456, 'Rechiar, the first Catholic Germanic king', '雷基亚尔，首位奉大公教之日耳曼国王', primary=F)
A(SUE, 'religion', 'rel.arianism', 'official', 466, 561, 'Arian from Remismund\'s conversion through the Visigothic missionary Ajax (c. 466)', '自雷米斯蒙德经西哥特传教士阿亚克斯改宗（约466年）起奉阿利乌斯派', cert=PR, primary=F, sp='circa')
A(SUE, 'religion', 'rel.catholicism', 'official', 561, 585, 'Catholic from the First Council of Braga (561), with Martin of Braga', '自第一次布拉加公会议（561年）起奉大公教，有布拉加的马丁', primary=F)
A(SUE, 'capital', 'place.braga', 'seat', 409, 585, 'Bracara Augusta, the Suebic royal seat', '布拉卡拉奥古斯塔，苏维汇王驻地', cert=PR)
A(SUE, 'capital', 'place.emerita_augusta', 'secondary', 439, 448, 'Mérida, Rechila\'s residence after its capture (439)', '梅里达，雷基拉攻取（439年）后之驻地', cert=PR, primary=F)
A(SUE, 'government_type', 'gov.mon', '', 409, 585, 'Monarchy, hereditary in Hermeric\'s line to 456, then contested and elective', '君主制，至456年在赫尔梅里克一系世袭，其后争立与推举')
# Visigoths
A(VIS, 'ethnic_group', 'eth.visigoth', 'ruling', 418, 721, 'The Gothic kings and nobility over a Gallo-Roman and Hispano-Roman population, merging with it in the 7th century', '哥特国王与贵族统治高卢—罗马与西班牙—罗马人口，7世纪与之融合')
A(VIS, 'language', 'lang.latin', 'official', 418, 721, 'Latin, the language of the law codes, councils and administration', '拉丁语，法典、公会议与行政之语言')
A(VIS, 'language', 'lang.gothic', 'minor', 418, 589, 'Gothic, the language of the Arian church until the conversion (589)', '哥特语，阿利乌斯派教会之语言，至改宗（589年）', cert=PR, primary=F)
A(VIS, 'religion', 'rel.arianism', 'official', 418, 589, 'Arian Christianity of the kings and Goths', '诸王与哥特人之阿利乌斯派基督教')
A(VIS, 'religion', 'rel.catholicism', 'official', 589, 721, 'Catholic from the Third Council of Toledo (589); the Councils of Toledo', '自第三次托莱多公会议（589年）起奉大公教；历次托莱多公会议', primary=F)
A(VIS, 'capital', 'place.toulouse', 'seat', 418, 507, 'Toulouse, the royal seat of the kingdom in Gaul', '图卢兹，高卢王国之王驻地')
A(VIS, 'capital', 'place.narbonne', 'seat', 507, 531, 'Narbonne, Gesalec\'s and Amalaric\'s seat after Vouillé', '纳博讷，武耶之战后格萨莱克与阿马拉里克之驻地', cert=PR, primary=F)
A(VIS, 'capital', 'place.barcelona', 'seat', 531, 567, 'Barcelona, Theudis\' and Agila\'s residence (with Seville and Mérida)', '巴塞罗那，托伊迪斯与阿吉拉之驻地（并塞维利亚与梅里达）', cert=PR, primary=F)
A(VIS, 'capital', 'place.toledo', 'seat', 567, 711, 'Toledo, the royal seat by the end of Athanagild\'s reign (Collins)', '托莱多，至阿塔纳吉尔德末年已为王都（柯林斯）', primary=F)
A(VIS, 'capital', 'place.narbonne', 'seat', 711, 721, 'Narbonne, Ardo\'s seat in Septimania', '纳博讷，阿尔多于塞普提曼尼亚之驻地', cert=PR, primary=F)
A(VIS, 'government_type', 'gov.mon', '', 418, 531, 'Monarchy of the Balti, hereditary in practice', '巴尔蒂王室之君主制，实为世袭')
A(VIS, 'government_type', 'gov.mon.elective', '', 531, 721, 'Elective monarchy after the Balti: kings chosen by the nobles and bishops (Fourth Council of Toledo, 633), often by coup', '巴尔蒂之后之选举君主制：国王由贵族与主教推选（633年第四次托莱多公会议），常由政变', primary=F)
# Gepids
A(GEP, 'ethnic_group', 'eth.gepid', 'ruling', 454, 567, 'The Gepid kings and warriors', '格皮德国王与战士')
A(GEP, 'language', 'lang.gothic', 'official', 454, 567, 'An East Germanic language close to Gothic, spoken by the elite', '近于哥特语之东日耳曼语，精英所操', cert=DI)
A(GEP, 'religion', 'rel.germanic_paganism', 'official', 454, 500, 'Germanic paganism', '日耳曼多神教', cert=PR, ep='circa')
A(GEP, 'religion', 'rel.arianism', 'official', 500, 567, 'Arian Christianity among the elite from about 500', '约500年起精英奉阿利乌斯派基督教', cert=PR, primary=F, sp='circa')
A(GEP, 'capital', 'place.itinerant', 'seat', 454, 537, 'No fixed royal seat is known (the rich burials at Apahida and in the Tisza plain)', '无已知之固定王驻地（阿帕希达与蒂萨平原之富墓）', cert=PR)
A(GEP, 'capital', 'place.sirmium', 'seat', 537, 567, 'Sirmium, "for a short time the centre of the Gepid state", where Cunimund minted gold', '锡尔米乌姆，“一度为格皮德国家之中心”，库尼蒙德于此铸金币', cert=PR, primary=F, sp='circa')
A(GEP, 'government_type', 'gov.mon', '', 454, 567, 'Monarchy', '君主制')
# Odoacer
A(ODO, 'ethnic_group', 'eth.sciri', 'ruling', 476, 493, 'Odoacer, probably of Scirian descent, and his Herul, Scirian and Rugian federate troops', '奥多亚克，或为斯基里人，及其赫鲁利、斯基里与鲁吉同盟军', cert=PR)
A(ODO, 'language', 'lang.latin', 'official', 476, 493, 'Latin', '拉丁语')
A(ODO, 'religion', 'rel.catholicism', 'official', 476, 493, 'Catholic Christianity of the Roman population and the senate; Odoacer himself an Arian', '罗马居民与元老院之大公教；奥多亚克本人奉阿利乌斯派')
A(ODO, 'capital', 'place.ravenna', 'seat', 476, 493, 'Ravenna', '拉韦纳')
A(ODO, 'government_type', 'gov.mon', '', 476, 493, 'Monarchy of a king over the federate army, governing Italy through the Roman offices and senate', '统辖同盟军之王之君主制，借罗马官职与元老院治理意大利')
# Ostrogoths
A(OST, 'ethnic_group', 'eth.ostrogoth', 'ruling', 454, 553, 'The Amal kings and the Gothic army', '阿马尔王室与哥特军队')
A(OST, 'language', 'lang.latin', 'official', 489, 553, 'Latin, the language of Theodoric\'s government (Cassiodorus\' Variae)', '拉丁语，狄奥多里克政府之语言（卡西奥多鲁斯《杂录》）')
A(OST, 'language', 'lang.gothic', 'official', 454, 553, 'Gothic, the language of the army and the Arian church', '哥特语，军队与阿利乌斯派教会之语言', primary=F)
A(OST, 'religion', 'rel.arianism', 'official', 454, 553, 'Arian Christianity of the kings and Goths; tolerance of the Catholic majority in Italy', '诸王与哥特人之阿利乌斯派基督教；宽容意大利之大公教多数')
A(OST, 'capital', 'place.itinerant', 'seat', 454, 489, 'No fixed seat in Pannonia and the Balkans (Novae in Moesia as Theodoric\'s base, 483–488)', '在潘诺尼亚与巴尔干无固定驻地（483—488年以默西亚之诺维为狄奥多里克之基地）', cert=PR)
A(OST, 'capital', 'place.ravenna', 'seat', 493, 540, 'Ravenna, Theodoric\'s capital (Verona and Pavia secondary residences)', '拉韦纳，狄奥多里克之都（维罗纳与帕维亚为副驻地）', primary=F)
A(OST, 'capital', 'place.pavia', 'seat', 540, 552, 'Pavia, the seat and treasury of the last kings', '帕维亚，末代诸王之驻地与宝库', cert=PR, primary=F)
A(OST, 'government_type', 'gov.mon', '', 454, 553, 'Monarchy; in Italy a Gothic king governing through the Roman offices and senate', '君主制；在意大利由哥特国王借罗马官职与元老院治理')
# Lombards
A(LOM, 'ethnic_group', 'eth.lombard', 'ruling', 510, 774, 'The Lombard kings and dukes over a Roman population in Italy', '伦巴第国王与公爵统治意大利之罗马人口')
A(LOM, 'language', 'lang.latin', 'official', 568, 774, 'Latin, the language of the laws (Edict of Rothari) and charters', '拉丁语，法律（《罗塔里法典》）与文书之语言')
A(LOM, 'religion', 'rel.germanic_paganism', 'official', 510, 568, 'Paganism and Arianism among the Lombards before Italy', '入意大利前伦巴第人之异教与阿利乌斯派', cert=PR)
A(LOM, 'religion', 'rel.arianism', 'official', 568, 653, 'Arian or pagan kings until Aripert I (most kings between 568 and 652 Arians, Britannica)', '至阿里佩尔特一世前之诸王奉阿利乌斯派或异教（568至652年间多数国王为阿利乌斯派，大英百科）', cert=PR, primary=F)
A(LOM, 'religion', 'rel.catholicism', 'official', 653, 774, 'Catholic kings from Aripert I; Arianism gone by Cunipert\'s reign', '自阿里佩尔特一世起为大公教国王；至库尼佩尔特朝阿利乌斯派消失', primary=F)
A(LOM, 'capital', 'place.itinerant', 'seat', 510, 568, 'No fixed seat north of the Danube and in Pannonia', '多瑙河以北与潘诺尼亚无固定驻地', cert=PR)
A(LOM, 'capital', 'place.pavia', 'seat', 572, 774, 'Pavia (Ticinum), the royal city after its capture (572); Milan and Monza residences of Agilulf and Theodelinda', '帕维亚（提契努姆），攻取（572年）后之王城；米兰与蒙扎为阿吉卢夫与狄奥德琳达之驻地', primary=F)
A(LOM, 'government_type', 'gov.mon.elective', '', 510, 774, 'Elective monarchy: the kings raised by the army and the dukes', '选举君主制：国王由军队与诸公拥立')
# Spoleto
A(SPO, 'ethnic_group', 'eth.lombard', 'ruling', 570, 742, 'The Lombard dukes', '伦巴第公爵')
A(SPO, 'language', 'lang.latin', 'official', 570, 742, 'Latin (the Farfa charters)', '拉丁语（法尔法文书）')
A(SPO, 'religion', 'rel.arianism', 'official', 570, 600, 'Faroald sponsored an Arian bishop', '法罗阿尔德扶持阿利乌斯派主教', cert=PR, ep='circa')
A(SPO, 'religion', 'rel.catholicism', 'official', 600, 742, 'Catholic dukes; the abbeys of Farfa and Ferentillo', '大公教公爵；法尔法与费伦蒂洛修道院', cert=PR, primary=F, sp='circa')
A(SPO, 'capital', 'place.spoleto', 'seat', 570, 742, 'Spoleto', '斯波莱托')
A(SPO, 'government_type', 'gov.mon', '', 570, 742, 'Ducal monarchy, largely hereditary', '公爵君主制，大体世袭')
# Benevento (two spans: 571–891 and 897–900)
for s0, e0, pr in ((571, 891, T), (897, 900, F)):
    A(BEN, 'ethnic_group', 'eth.lombard', 'ruling', s0, e0, 'The Lombard dukes and princes', '伦巴第公爵与亲王', primary=pr)
    A(BEN, 'language', 'lang.latin', 'official', s0, e0, 'Latin in the Beneventan script', '以贝内文托字体书写之拉丁语', primary=pr)
    A(BEN, 'religion', 'rel.catholicism', 'official', s0, e0, 'Catholic, with the Beneventan rite and chant; Arian survivals in the 7th century', '大公教，有贝内文托礼仪与圣咏；7世纪尚存阿利乌斯派', cert=PR, primary=pr)
    A(BEN, 'capital', 'place.benevento', 'seat', s0, e0, 'Benevento', '贝内文托', primary=pr)
    A(BEN, 'government_type', 'gov.mon', '', s0, e0, 'Ducal, from 774 princely, monarchy, hereditary with frequent coups', '公爵（774年起亲王）君主制，世袭而多政变', primary=pr)
A(BEN, 'capital', 'place.salerno', 'secondary', 774, 849, 'Salerno, Arechis II\'s second palace, partitioned off in 849', '萨莱诺，阿雷基斯二世之第二宫，849年分出', cert=PR, primary=F)
# Kingdom of Italy
A(ITA, 'ethnic_group', 'eth.frank', 'ruling', 855, 962, 'Kings and great families of Frankish descent (Carolingians, Unruochings, Widonids, Bosonids, Anscarids) over Lombard and Roman Italy', '法兰克出身之诸王与大族（加洛林、温鲁赫、维多、博松、安斯卡里家族）统治伦巴第与罗马之意大利', cert=PR)
A(ITA, 'language', 'lang.latin', 'official', 855, 962, 'Latin', '拉丁语')
A(ITA, 'religion', 'rel.catholicism', 'official', 855, 962, 'Catholic Christianity', '大公教基督教')
A(ITA, 'capital', 'place.pavia', 'seat', 855, 962, 'Pavia, the royal palace and coronation city (Louis II mostly in the south)', '帕维亚，王宫与加冕之城（路易二世多在南方）')
A(ITA, 'government_type', 'gov.mon', '', 855, 888, 'Carolingian hereditary monarchy', '加洛林世袭君主制')
A(ITA, 'government_type', 'gov.mon.elective', '', 888, 962, 'Elective monarchy: kings chosen by the magnates at Pavia', '选举君主制：国王由显贵于帕维亚推选', primary=F)

# ------------------------------------------------------------------ 5. relations and unions
d.delete_relation(ODO, OST, 'succeeded_by', '493', reason='replaced by merged_into: the Ostrogothic Kingdom now starts in 454 (D2 a), before the Kingdom of Odoacer (V18)', source=W)
d.add_relation(ODO, OST, 'merged_into', start='493', certainty=C, source=W + ';' + BR_ODO, note_en='Theodoric\'s conquest of Italy and Odoacer\'s murder', note_zh='狄奥多里克征服意大利，杀奥多亚克')
d.add_relation(SUE, VIS, 'merged_into', start='585', certainty=C, source=W + ';' + BR_SUE, note_en='Liuvigild deposed Audeca and made the kingdom a Gothic province', note_zh='利奥维吉尔德废奥德卡，以其国为哥特之一省')
d.add_relation(VIS, UMA, 'merged_into', start='721', certainty=PR, source=W + ';' + BR_VIS, note_en='The Umayyad conquest of Hispania (711–718) and Narbonne (719–721)', note_zh='倭马亚征服西班牙（711—718年）与纳博讷（719—721年）')
d.add_relation(GEP, AVA, 'merged_into', start='567', certainty=C, source=W + ';' + BR_GEP, note_en='The Avars occupied Gepidia after the Lombard–Gepid war', note_zh='伦巴第—格皮德战争后阿瓦尔人占格皮德之地')
d.add_relation(OST, BYZ, 'merged_into', start='553', certainty=C, source=W + ';' + BR_OST, note_en='Justinian\'s reconquest of Italy (the Gothic War)', note_zh='查士丁尼收复意大利（哥特战争）')
d.add_relation(LOM, FRA, 'merged_into', start='774', certainty=C, source=W + ';' + BR_LOM, note_en='Charlemagne took Pavia and the title of king of the Lombards', note_zh='查理曼攻取帕维亚并取伦巴第人之王称号')
d.add_relation(SPO, LOM, 'merged_into', start='742', certainty=PR, source=W + ';' + BR_LOM, note_en='Liutprand retook the duchy and made its dukes royal appointees (I5 V1)', note_zh='利乌特普兰德收复公国，此后公爵由国王任命（I5 V1）')
d.add_relation(BEN, CAP, 'merged_into', start='900', certainty=C, source=W, note_en='Atenulf I of Capua took Benevento and joined the two principalities (899–900)', note_zh='卡普阿之阿泰努尔夫一世取贝内文托，合两亲王国（899—900年）')
d.add_relation(SAL, BEN, 'split_from', start='849', certainty=C, source=W, note_en='The Divisio of 849 between Radelchis I and Siconulf', note_zh='849年拉德尔基斯一世与西科努尔夫之分国协议')
d.add_relation(ITA, MFR, 'split_from', start='855', certainty=C, source=W, note_en='Treaty of Prüm', note_zh='普吕姆条约')
d.add_relation(PRO, ITA, 'merged_into', start='863', certainty=C, source=W, note_en='Provence went to Louis II at Charles of Provence\'s death', note_zh='普罗旺斯的查理卒后普罗旺斯归路易二世')
d.add_relation(ITA, EFR, 'vassal_of', start='952', end='961', certainty=C, source=W + ';' + BR_ITA,
               note_en='At the Diet of Augsburg (August 952) Otto I invested Berengar II and Adalbert with the kingdom as his vassals; they ceded the marches of Verona and Friuli (Ph2 d)',
               note_zh='奥格斯堡会议（952年8月）中奥托一世以王国封授贝伦加尔二世与阿达尔贝托为其藩属；二人割让维罗纳与弗留利边区（Ph2 d）')
d.add_relation(ITA, EFR, 'merged_into', start='962', certainty=C, source=W + ';' + BR_ITA, note_en='Otto I deposed Berengar II and was crowned emperor; Italy held by the emperors', note_zh='奥托一世废贝伦加尔二世并加冕为皇帝；意大利归皇帝领有')
UN = []
for name_en, name_zh, members, nen, nzh in [
        ('Italy and West Francia (Charles the Bald)', '意大利与西法兰克（秃头查理）', [(ITA, 875, 877), (WFR, 875, 877)],
         'Charles the Bald, king of West Francia, crowned emperor and king of Italy after Louis II\'s death (875); died returning over the Alps (877).', '西法兰克国王秃头查理于路易二世卒后加冕为皇帝与意大利王（875年）；越阿尔卑斯山返程中卒（877年）。'),
        ('Italy and the Frankish kingdoms (Charles the Fat)', '意大利与诸法兰克王国（胖子查理）', [(ITA, 882, 887), (EFR, 882, 887), (WFR, 884, 887)],
         'Charles the Fat, king of Italy from 879, inherited East Francia (882) and was chosen in West Francia (884), reuniting Charlemagne\'s empire until his deposition (887).', '胖子查理879年起为意大利王，882年继承东法兰克，884年为西法兰克所拥立，重新统一查理曼帝国，至887年被废。'),
        ('Italy and Provence (Louis III)', '意大利与普罗旺斯（路易三世）', [(ITA, 900, 905), (LBU, 900, 905)],
         'Louis the Blind, king of Provence, invited by Berengar\'s opponents, king of Italy (900) and emperor (901) until Berengar blinded him at Verona (905).', '普罗旺斯国王瞎子路易应贝伦加尔之反对者邀请，为意大利王（900年）与皇帝（901年），至905年于维罗纳为贝伦加尔刺瞎。'),
        ('Italy and Upper Burgundy (Rudolph II)', '意大利与上勃艮第（鲁道夫二世）', [(ITA, 922, 926), (UBU, 922, 926)],
         'Rudolph II of Upper Burgundy, called in by Italian magnates against Berengar (922), defeated him at Fiorenzuola (923) and left Italy in 926.', '上勃艮第之鲁道夫二世应意大利显贵之召对抗贝伦加尔（922年），于菲奥伦佐拉败之（923年），926年离开意大利。')]:
    UN.append(d.add_union(name_en, name_zh, members, source=W + ';' + BR_ITA, note_en=nen, note_zh=nzh))

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase (areas in thousand km²; Cliopatria v0.21 peaks where it draws the polity)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
MEAS = {
  SUE: [M(95.1, 430, 'Cliopatria "Kingdom of the Suebi" 426–438', 'Cliopatria“Kingdom of the Suebi”426—438年', 0.5, 430, 'western Gallaecia', '加利西亚西部', **G),
        M(248.6, 450, 'Cliopatria "Kingdom of the Suebi" 441–457, Lusitania and Baetica', 'Cliopatria“Kingdom of the Suebi”441—457年，含卢西塔尼亚与贝提卡', 1.2, 450, 'with Lusitania and Baetica', '含卢西塔尼亚与贝提卡', **G),
        M(95.3, 460, 'Cliopatria "Kingdom of the Suebi" 458–475', 'Cliopatria“Kingdom of the Suebi”458—475年', 0.5, 470, 'Gallaecia and northern Lusitania', '加利西亚与卢西塔尼亚北部', **G),
        M(91.9, 580, 'Cliopatria "Kingdom of the Suebi" 577–586', 'Cliopatria“Kingdom of the Suebi”577—586年', 0.6, 580, 'the Parochiale Suevum\'s thirteen sees', '《苏维汇教区册》之十三主教区', **G)],
  VIS: [M(569.2, 458, 'Cliopatria "Visigothic Kingdom" 458, Aquitaine with the conquests of Theodoric II in Hispania (a single-year snapshot; 112.9 in 462–468)', 'Cliopatria“Visigothic Kingdom”458年，阿基坦连同狄奥多里克二世于西班牙之征服（单年快照；462—468年为112.9）', 2, 450, 'Aquitaine and parts of Hispania', '阿基坦与西班牙之一部', am='gis', ac=DI, asrc=CLIO),
        M(689.7, 500, 'Cliopatria "Visigothic Kingdom" 490–509, southern Gaul and most of Hispania', 'Cliopatria“Visigothic Kingdom”490—509年，南高卢与西班牙大部', 7, 500, 'Gaul and Hispania', '高卢与西班牙', **G),
        M(480.7, 515, 'Cliopatria "Visigothic Kingdom" 510–522', 'Cliopatria“Visigothic Kingdom”510—522年', 4.5, 520, 'Hispania and Septimania', '西班牙与塞普提曼尼亚', **G),
        M(481.6, 536, 'Cliopatria "Visigothic Kingdom" 534–539, before Spania', 'Cliopatria“Visigothic Kingdom”534—539年，西班尼亚设置之前', 4.4, 540, 'before the plague', '瘟疫之前', **G),
        M(529.3, 588, 'Cliopatria "Visigothic Kingdom" 587–591, with the Suebic kingdom', 'Cliopatria“Visigothic Kingdom”587—591年，含苏维汇王国', 5, 588, 'Hispania with Gallaecia', '西班牙连同加利西亚', **G),
        M(603.5, 630, 'Cliopatria "Visigothic Kingdom" 623–660, after the expulsion of the Byzantines', 'Cliopatria“Visigothic Kingdom”623—660年，逐拜占庭人之后', 5.5, 625, 'McEvedy and Jones about 4 million for Iberia in 600, with Septimania', '麦克伊韦迪与琼斯作600年伊比利亚约四百万，连同塞普提曼尼亚', **G),
        M(603.5, 654, 'Cliopatria "Visigothic Kingdom" 623–660', 'Cliopatria“Visigothic Kingdom”623—660年', 5.3, 660, 'the kingdom of Recceswinth', '雷塞斯温斯之王国', **G),
        M(578.9, 690, 'Cliopatria "Visigothic Kingdom" 661–717', 'Cliopatria“Visigothic Kingdom”661—717年', 5, 690, 'after the famines and plagues of the 680s–690s', '680—690年代饥荒与瘟疫之后', **G),
        M(100.0, 720, 'Cliopatria "Visigothic Kingdom" 718–723: Septimania and the north-east', 'Cliopatria“Visigothic Kingdom”718—723年：塞普提曼尼亚与东北部', 0.6, 715, 'Tarraconensis and Septimania', '塔拉科嫩西斯与塞普提曼尼亚', **G)],
  GEP: [M(140, 480, 'Dacia and the Tisza plain with Sirmium (473–489); Cliopatria draws the kingdom from 510', '达契亚与蒂萨平原连同锡尔米乌姆（473—489年）；Cliopatria自510年起绘之', 0.25, 480, 'Gepids and subject peoples', '格皮德人与附庸民族'),
        M(151.9, 520, 'Cliopatria "Kingdom of the Gepids" 510–545', 'Cliopatria“Kingdom of the Gepids”510—545年', 0.3, 520, 'Gepids and subject peoples', '格皮德人与附庸民族', **G),
        M(151.8, 550, 'Cliopatria "Kingdom of the Gepids" 546–554, with Sirmium', 'Cliopatria“Kingdom of the Gepids”546—554年，含锡尔米乌姆', 0.35, 550, 'with Sirmium and Singidunum', '含锡尔米乌姆与辛吉杜努姆', **G)],
  ODO: [M(450, 485, 'Italy with Sicily (from c. 477), Dalmatia (481/2), Raetia and Noricum; Cliopatria has no layer for the kingdom', '意大利连同西西里（约477年起）、达尔马提亚（481/2年）、雷蒂亚与诺里库姆；Cliopatria无此王国之图层', 8, 485, 'Italy after the wars of the 5th century', '5世纪战乱后之意大利')],
  OST: [M(138.3, 460, 'Cliopatria "Ostrogoths" 455–475, Pannonia', 'Cliopatria“Ostrogoths”455—475年，潘诺尼亚', 0.4, 460, 'Goths and provincials', '哥特人与行省居民', **G),
        M(50, 485, 'federate lands in Moesia and Dacia Ripensis (483–488); Cliopatria keeps drawing Pannonia (138.2 in 480–489)', '默西亚与沿河达契亚之同盟军领地（483—488年）；Cliopatria仍绘潘诺尼亚（480—489年为138.2）', 0.3, 485, 'the Gothic people and the provincials of their lands', '哥特人及其领地之行省居民'),
        M(574.0, 515, 'Cliopatria "Ostrogothic Kingdom" 510–533, Italy, Dalmatia, Pannonia and Provence', 'Cliopatria“Ostrogothic Kingdom”510—533年，意大利、达尔马提亚、潘诺尼亚与普罗旺斯', 8, 510, 'Italy and the Gothic provinces', '意大利与哥特诸省', **G),
        M(576.9, 534, 'Cliopatria "Ostrogothic Kingdom" 534–535', 'Cliopatria“Ostrogothic Kingdom”534—535年', 8.1, 530, 'before the Gothic War', '哥特战争之前', **G),
        M(452.7, 537, 'Cliopatria "Ostrogothic Kingdom" 536–539', 'Cliopatria“Ostrogothic Kingdom”536—539年', 7, 537, 'war and famine', '战争与饥荒', **G),
        M(206.3, 542, 'Cliopatria "Ostrogothic Kingdom" 540–545, Totila\'s recovery', 'Cliopatria“Ostrogothic Kingdom”540—545年，托蒂拉收复', 4, 545, 'after the plague of 542', '542年瘟疫之后', **G)],
  LOM: [M(40, 530, 'the former Rugian and Herul lands north of the Danube with parts of Pannonia; Cliopatria draws only 14.4 (500–539)', '多瑙河以北原鲁吉与赫鲁利之地连同潘诺尼亚之一部；Cliopatria仅绘14.4（500—539年）', 0.1, 530, 'the Lombard people and subjects', '伦巴第人及其属民'),
        M(175.1, 560, 'Cliopatria "Lombards" 555–566, Pannonia and Noricum', 'Cliopatria“Lombards”555—566年，潘诺尼亚与诺里库姆', 0.3, 560, 'with Heruli, Suebi and Gepid refugees', '连同赫鲁利、苏维汇与格皮德投附者', **G),
        M(95.1, 572, 'Cliopatria "Lombards" 569–576, northern Italy; Spoleto and Benevento are polities of their own', 'Cliopatria“Lombards”569—576年，北意大利；斯波莱托与贝内文托另为政权', 2.5, 575, 'northern Italy after the Gothic War and plague', '哥特战争与瘟疫后之北意大利', **G),
        M(155.2, 610, 'Cliopatria "Kingdom of Italy" 602–627 (the Lombard kingdom without Spoleto and Benevento)', 'Cliopatria“Kingdom of Italy”602—627年（不含斯波莱托与贝内文托之伦巴第王国）', 3, 610, 'Lombard northern Italy', '伦巴第之北意大利', **G),
        M(179.8, 700, 'Cliopatria "Kingdom of Italy" 692–704, with Liguria', 'Cliopatria“Kingdom of Italy”692—704年，含利古里亚', 3.5, 700, 'Lombard northern and central Italy', '伦巴第之北意大利与中意大利', **G),
        M(209.6, 735, 'Cliopatria "Kingdom of Italy" 732–740, Liutprand\'s conquests', 'Cliopatria“Kingdom of Italy”732—740年，利乌特普兰德之征服', 4, 735, 'Lombard Italy', '伦巴第之意大利', **G),
        M(241.4, 752, 'Cliopatria "Kingdom of Italy" 751–754 (218.6) with the Duchy of Spoleto (22.8), under royal dukes from 742', 'Cliopatria“Kingdom of Italy”751—754年（218.6）连同742年起由国王任命公爵之斯波莱托（22.8）', 4.2, 752, 'with Ravenna and Spoleto', '含拉韦纳与斯波莱托', **G),
        M(233.5, 760, 'Cliopatria "Kingdom of Italy" 757–762 (210.7) with Spoleto (22.8)', 'Cliopatria“Kingdom of Italy”757—762年（210.7）连同斯波莱托（22.8）', 4.1, 760, 'Lombard Italy without Ravenna', '失拉韦纳后之伦巴第意大利', **G)],
  SPO: [M(15.8, 580, 'Cliopatria "Duchy of Spoleto" 577–586', 'Cliopatria“Duchy of Spoleto”577—586年', 0.15, 580, 'Umbria and the Sabina', '翁布里亚与萨比纳', **G),
        M(22.8, 720, 'Cliopatria "Duchy of Spoleto" 741–749', 'Cliopatria“Duchy of Spoleto”741—749年', 0.22, 720, 'with Camerino and the Sabina', '含卡梅里诺与萨比纳', **G),
        M(22.8, 741, 'Cliopatria "Duchy of Spoleto" 741–749', 'Cliopatria“Duchy of Spoleto”741—749年', 0.2, 741, 'during Liutprand\'s wars', '利乌特普兰德战争期间', **G)],
  BEN: [M(45, 620, 'Benevento with Arechis I\'s conquests (Capua, Crotone); Cliopatria 35.9 in 577–586', '贝内文托连同阿雷基斯一世之征服（卡普阿、克罗托内）；Cliopatria 577—586年为35.9', 0.6, 620, 'the Samnite duchy', '萨莫奈公国'),
        M(46, 700, 'with Apulia and Taranto; Cliopatria 46.3 in 741–749', '含阿普利亚与塔兰托；Cliopatria 741—749年为46.3', 0.7, 700, 'with Apulia', '含阿普利亚'),
        M(46.3, 741, 'Cliopatria "Duchy of Benevento" 741–749', 'Cliopatria“Duchy of Benevento”741—749年', 0.7, 740, 'the duchy under Liutprand\'s pressure', '利乌特普兰德压力下之公国', **G),
        M(46.3, 745, 'Cliopatria "Duchy of Benevento" 741–749', 'Cliopatria“Duchy of Benevento”741—749年', 0.75, 750, 'the duchy under Gisulf II', '吉苏尔夫二世治下之公国', **G),
        M(46.3, 760, 'Cliopatria "Duchy of Benevento" 741–749, unchanged under Arechis II', 'Cliopatria“Duchy of Benevento”741—749年，阿雷基斯二世时未变', 0.8, 765, 'the duchy under Arechis II', '阿雷基斯二世治下之公国'),
        M(46.7, 776, 'Cliopatria "Duchy of Benevento" 775–777', 'Cliopatria“Duchy of Benevento”775—777年', 0.8, 780, 'the principality with Salerno', '含萨莱诺之亲王国', **G),
        M(42.9, 810, 'Cliopatria "Duchy of Benevento" 793–839', 'Cliopatria“Duchy of Benevento”793—839年', 0.8, 810, 'the principality', '亲王国', **G),
        M(42.9, 830, 'Cliopatria "Duchy of Benevento" 793–839', 'Cliopatria“Duchy of Benevento”793—839年', 0.85, 830, 'the principality before the civil war', '内战前之亲王国', **G),
        M(42.9, 839, 'Cliopatria "Duchy of Benevento" 793–839 (contested with Siconulf\'s Salerno from 839)', 'Cliopatria“Duchy of Benevento”793—839年（839年起与西科努尔夫之萨莱诺相争）', 0.75, 845, 'civil war and Saracen raids', '内战与萨拉森人侵掠', **G),
        M(24.1, 849, 'Cliopatria "Duchy of Benevento" 840–849, the share after the Divisio', 'Cliopatria“Duchy of Benevento”840—849年，分国后之所得', 0.4, 860, 'the reduced principality', '缩小之亲王国', **G),
        M(12.9, 898, 'Cliopatria "Duchy of Benevento" 880–899', 'Cliopatria“Duchy of Benevento”880—899年', 0.25, 898, 'Benevento and its district', '贝内文托及其辖区', **G)],
  ITA: [M(200, 865, 'northern and central Italy to Spoleto, with Provence from 863; Cliopatria draws no kingdom between 775 and 886', '北意大利与中意大利至斯波莱托，863年起含普罗旺斯；Cliopatria于775至886年间未绘此王国', 4, 865, 'McEvedy and Jones about 4–5 million for Italy in the 9th century, without the south', '麦克伊韦迪与琼斯作9世纪意大利约四至五百万，不含南方'),
        M(148.3, 887, 'Cliopatria "Kingdom of Italy" 887', 'Cliopatria“Kingdom of Italy”887年', 3.8, 880, 'Lombardy, Tuscany and Spoleto', '伦巴第、托斯卡纳与斯波莱托', **G),
        M(171.8, 890, 'Cliopatria "Kingdom of Italy" 888–891', 'Cliopatria“Kingdom of Italy”888—891年', 4.2, 900, 'under Magyar raids', '马扎尔人侵掠之下', **G),
        M(171.9, 940, 'Cliopatria "Kingdom of Italy" 936–959', 'Cliopatria“Kingdom of Italy”936—959年', 4.5, 940, 'northern and central Italy', '北意大利与中意大利', **G),
        M(171.9, 951, 'Cliopatria "Kingdom of Italy" 936–959', 'Cliopatria“Kingdom of Italy”936—959年', 4.6, 951, 'northern and central Italy', '北意大利与中意大利', **G),
        M(171.8, 960, 'Cliopatria "Kingdom of Italy" 960–969, without the marches of Verona and Friuli', 'Cliopatria“Kingdom of Italy”960—969年，不含维罗纳与弗留利边区', 4.6, 960, 'after the cession of the eastern marches', '割让东部边区之后', **G)]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
OURS = set()
ALL = (SUE, VIS, GEP, ODO, OST, LOM, SPO, BEN, ITA)
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows = ph_rows(pid_)
    assert len(rows) == len(MEAS[pid_]), (pid_, len(rows), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows, MEAS[pid_]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (independent rough estimates that coincide).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（独立之粗略估计恰巧相同）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): non-derived phase boundaries, starts and ends, main wars; existing events linked
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
PH_, ST_, EN_ = 'phase', 'start', 'end'
EVS = [
    ('Battle of the Órbigo', '奥尔维戈河之役', 'evt.battle', 456, 456, [(SUE, 'party', PH_), (VIS, 'party', '')], 'Theodoric II\'s Visigoths and Burgundians, sent by Avitus, defeated Rechiar near Astorga (5 October 456) and sacked Braga.', '阿维图斯所遣狄奥多里克二世之西哥特与勃艮第军于阿斯托加附近败雷基亚尔（456年10月5日），洗劫布拉加。', {'source': W + ';' + BR_SUE}),
    ('First Council of Braga', '第一次布拉加公会议', 'evt.religious', 561, 561, [(SUE, 'party', PH_)], 'The first Catholic synod of the Suebic kingdom, held at the order of King Ariamir (1 May 561).', '苏维汇王国首次大公教会议，奉阿里阿米尔王之命召开（561年5月1日）。', {}),
    ('Visigothic conquest of the Suebic kingdom', '西哥特征服苏维汇王国', 'evt.invasion', 585, 585, [(SUE, 'affected', EN_), (VIS, 'party', '')], 'Liuvigild invaded Gallaecia, deposed Audeca and made the kingdom a province of the Goths (John of Biclaro).', '利奥维吉尔德入侵加利西亚，废奥德卡，以其国为哥特之一省（比克拉罗的约翰）。', {'source': W + ';' + BR_SUE}),
    ('Settlement of the Visigoths in Aquitaine', '西哥特人定居阿基坦', 'evt.treaty', 418, 418, [(VIS, 'party', ST_), (WRE, 'party', '')], 'Constantius settled Wallia\'s Goths as federates in the Garonne valley with Toulouse (418; some historians 419).', '君士坦提乌斯以瓦利亚之哥特人为同盟军安置于加龙河谷与图卢兹（418年；或作419年）。', {'source': W + ';' + BR_VIS}),
    ('Third Council of Toledo', '第三次托莱多公会议', 'evt.conversion', 589, 589, [(VIS, 'party', PH_)], 'Reccared and the Gothic bishops renounced Arianism and accepted the Nicene faith (May 589).', '雷卡雷德与哥特主教弃阿利乌斯派，接受尼西亚信仰（589年5月）。', {}),
    ('Battle of Guadalete', '瓜达莱特之役', 'evt.battle', 711, 711, [(VIS, 'party', PH_), (UMA, 'party', '')], 'Tariq ibn Ziyad\'s army defeated and killed Roderic (July 711); Toledo fell soon after.', '塔里克·伊本·齐亚德之军败杀罗德里克（711年7月）；托莱多随即陷落。', {'source': W + ';' + BR_VIS}),
    ('Umayyad conquest of Septimania', '倭马亚征服塞普提曼尼亚', 'evt.invasion', 719, 721, [(VIS, 'affected', EN_), (UMA, 'party', '')], 'Al-Samh took Narbonne (719/720) and the last Visigothic king Ardo disappears from the record (721).', '萨姆赫取纳博讷（719/720年），末代西哥特王阿尔多自记载中消失（721年）。', {'certainty': PR}),
    ('Sirmian war (504)', '锡尔米乌姆之战（504年）', 'evt.war', 504, 504, [(GEP, 'party', PH_), (OST, 'party', '')], 'Theodoric\'s comes Pitzia drove the Gepids out of Sirmium (504).', '狄奥多里克之伯爵皮齐亚逐格皮德人出锡尔米乌姆（504年）。', {}),
    ('Gepid occupation of Sirmium', '格皮德人占据锡尔米乌姆', 'evt.invasion', 537, 537, [(GEP, 'party', PH_)], 'After the Ostrogoths withdrew from Pannonia in the Gothic War the Gepids took Sirmium and the land around Singidunum (c. 537).', '哥特战争中东哥特人撤出潘诺尼亚后，格皮德人取锡尔米乌姆及辛吉杜努姆周边（约537年）。', {'certainty': PR, 'start_precision': 'circa'}),
    ('Lombard–Gepid War (567)', '伦巴第—格皮德战争（567年）', 'evt.war', 567, 567, [(GEP, 'affected', EN_), (LOM, 'party', ''), (AVA, 'party', '')], 'Alboin and the Avar khagan Bayan destroyed the Gepid kingdom; Cunimund was killed.', '阿尔博因与阿瓦尔可汗巴颜灭格皮德王国；库尼蒙德被杀。', {'wikidata': 'Q6670115', 'source': W + ';' + BR_GEP}),
    ('Siege of Ravenna (490–493)', '拉韦纳之围（490—493年）', 'evt.siege', 490, 493, [(ODO, 'party', EN_), (OST, 'party', '')], 'Theodoric besieged Odoacer in Ravenna; the city surrendered (5 March 493) and Theodoric killed Odoacer at a banquet (15 March).', '狄奥多里克围奥多亚克于拉韦纳；该城投降（493年3月5日），狄奥多里克于宴会上杀奥多亚克（3月15日）。', {'source': W + ';' + BR_ODO}),
    ('Ostrogothic move into the Balkans', '东哥特人迁入巴尔干', 'evt.invasion', 473, 473, [(OST, 'party', PH_)], 'Theodemir led the Pannonian Goths into Moesia and Macedonia and obtained a settlement near Thessalonica (473).', '狄奥德米尔率潘诺尼亚哥特人入默西亚与马其顿，于塞萨洛尼基附近获定居地（473年）。', {'source': W + ';' + BR_OST}),
    ('Battle of the Isonzo (489)', '伊松佐河之役（489年）', 'evt.battle', 489, 489, [(OST, 'party', PH_), (ODO, 'party', '')], 'Theodoric defeated Odoacer on the Isonzo (28 August 489) and entered Italy.', '狄奥多里克于伊松佐河败奥多亚克（489年8月28日），进入意大利。', {}),
    ('Battle of Mons Lactarius', '拉克塔里乌斯山之役', 'evt.battle', 552, 553, [(OST, 'party', EN_), (BYZ, 'party', '')], 'Narses defeated and killed Teia near Vesuvius (October 552 or early 553), ending the Ostrogothic kingdom.', '纳尔塞斯于维苏威火山附近败杀泰亚（552年10月或553年初），东哥特王国终结。', {'certainty': PR}),
    ('Battle of Asfeld', '阿斯费尔德之役', 'evt.battle', 552, 552, [(LOM, 'party', ''), (GEP, 'party', '')], 'Audoin\'s Lombards, with Byzantine help, defeated the Gepids; Alboin killed Thurisind\'s son Turismod.', '奥杜因之伦巴第人借拜占庭之助败格皮德人；阿尔博因杀图里辛德之子图里斯莫德。', {'certainty': PR}),
    ('Lombard invasion of Italy', '伦巴第人入侵意大利', 'evt.invasion', 568, 572, [(LOM, 'party', PH_), (BYZ, 'party', '')], 'Alboin crossed the Julian Alps (568), took Venetia, Milan (569) and, after a siege, Pavia (572).', '阿尔博因越尤利安阿尔卑斯山（568年），取威尼西亚、米兰（569年），围后取帕维亚（572年）。', {'source': W + ';' + BR_LOM}),
    ('Edict of Rothari', '罗塔里法典', 'evt.reform', 643, 643, [(LOM, 'party', '')], 'Rothari\'s written code of Lombard law in Latin (22 November 643).', '罗塔里以拉丁文编成之伦巴第法典（643年11月22日）。', {}),
    ('Aistulf\'s capture of Ravenna', '艾斯图尔夫攻取拉韦纳', 'evt.siege', 751, 751, [(LOM, 'party', ''), (BYZ, 'affected', '')], 'Aistulf took Ravenna; the last exarch Eutychius was killed or fled, ending the Exarchate.', '艾斯图尔夫取拉韦纳；末任总督欧提基乌斯被杀或出逃，总督区终结。', {'source': W + ';' + UNIVE}),
    ('Siege of Pavia (773–774)', '帕维亚之围（773—774年）', 'evt.siege', 773, 774, [(LOM, 'party', EN_), (FRA, 'party', '')], 'Charlemagne besieged Pavia for nine months; Desiderius surrendered (June 774).', '查理曼围帕维亚九月；德西德里乌斯投降（774年6月）。', {'source': W + ';' + BR_LOM}),
    ('Liutprand\'s conquest of Spoleto (742)', '利乌特普兰德征服斯波莱托（742年）', 'evt.invasion', 742, 742, [(SPO, 'affected', EN_), (LOM, 'party', ''), (BEN, 'affected', '')], 'Liutprand retook Spoleto, sent Transamund II to a monastery and gave the duchy to Agiprand; at Benevento he restored Gisulf II.', '利乌特普兰德收复斯波莱托，送特兰萨蒙德二世入修道院，以公国予阿吉普兰德；于贝内文托复立吉苏尔夫二世。', {'source': W + ';' + BR_LOM}),
    ('Siege of Benevento (663)', '贝内文托之围（663年）', 'evt.siege', 663, 663, [(BEN, 'party', ''), (BYZ, 'party', '')], 'Constans II, landing at Taranto, besieged Benevento; Romoald I held out and King Grimoald\'s approach forced the emperor to withdraw.', '君士坦斯二世于塔兰托登陆，围贝内文托；罗莫阿尔德一世坚守，格里莫阿尔德王援军将至，迫使皇帝撤退。', {}),
    ('Divisio of the principality of Benevento', '贝内文托亲王国分国协议', 'evt.partition', 849, 849, [(BEN, 'party', PH_), (SAL, 'party', '')], 'Louis II arbitrated the civil war: Radelchis I kept Benevento and Siconulf received Salerno as a principality.', '路易二世仲裁内战：拉德尔基斯一世保有贝内文托，西科努尔夫得萨莱诺为亲王国。', {}),
    ('Byzantine capture of Benevento (891)', '拜占庭攻取贝内文托（891年）', 'evt.invasion', 891, 891, [(BEN, 'affected', EN_), (BYZ, 'party', '')], 'The strategos Symbatikios took Benevento and deposed Orso; the city was the seat of the theme of Longobardia until 895.', '将军辛巴提基奥斯取贝内文托、废奥尔索；该城至895年为伦巴迪亚军区之治所。', {'source': W + ';' + UNIVE}),
    ('Capuan conquest of Benevento', '卡普阿征服贝内文托', 'evt.invasion', 899, 900, [(BEN, 'affected', EN_), (CAP, 'party', '')], 'Atenulf I of Capua took Benevento, deposed Radelchis II and united the two principalities (899–900).', '卡普阿之阿泰努尔夫一世取贝内文托，废拉德尔基斯二世，合两亲王国（899—900年）。', {}),
    ('Capture of Bari (871)', '攻取巴里（871年）', 'evt.siege', 871, 871, [(ITA, 'party', ''), (BEN, 'party', '')], 'Louis II, with Byzantine naval help, took Bari from its emir (February 871); Adelchis of Benevento then held him prisoner.', '路易二世借拜占庭海军之助自其埃米尔手中取巴里（871年2月）；其后贝内文托之阿德尔基斯拘之。', {}),
    ('Battle of the Brenta', '布伦塔河之役', 'evt.battle', 899, 899, [(ITA, 'party', '')], 'The Magyars destroyed Berengar I\'s army (24 September 899) and raided northern Italy.', '马扎尔人歼灭贝伦加尔一世之军（899年9月24日）并侵掠北意大利。', {}),
    ('Diet of Augsburg (952)', '奥格斯堡会议（952年）', 'evt.treaty', 952, 952, [(ITA, 'party', PH_), (EFR, 'party', '')], 'Berengar II and Adalbert did homage to Otto I and received Italy as his vassals, ceding the marches of Verona and Friuli.', '贝伦加尔二世与阿达尔贝托向奥托一世效忠，以藩属受意大利，割让维罗纳与弗留利边区。', {'source': W + ';' + BR_ITA})]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    kw = dict(kw); src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))
for eid, pid_, role, marks in [('E04092', GEP, 'party', ST_), ('E04092', OST, 'party', ST_), ('E04338', VIS, 'party', PH_), ('E04091', VIS, 'party', ''),
                                ('E04765', OST, 'party', PH_), ('E04348', ITA, 'party', ST_), ('E04111', ITA, 'party', EN_)]:
    d.link_event(eid, pid_, role, marks, source=W)
DEP = next(r['event_id'] for r in d.t['events'] if r['name_en'] == 'Deposition of Romulus Augustulus')
d.link_event(DEP, ODO, 'party', ST_, source=W)

# ------------------------------------------------------------------ 8. flags (§7c, strict): none attested (the "Visigothic" and "Lombard" banners shown online are modern reconstructions)

# ------------------------------------------------------------------ 9. administrations (W10; screening C044, D6 a): the Byzantine provinces over the land of the batch's polities after their ends and in Benevento's gap
ADM = []
for name_en, name_zh, typ, s, e, sp, ep, adm, nat, cc, q, cert, nen, nzh in [
        ('Byzantine Italy: the praetorian prefecture and the Exarchate of Ravenna (553–751)', '拜占庭意大利：意大利大区与拉韦纳总督区（553—751年）', 'colony', 553, 751, '', '', BYZ, OST, 'ITA;HRV;SMR;VAT', 'Q694740', C,
         'The land of the Ostrogothic kingdom after the Gothic War, governed by the praetorian prefect (Pragmatic Sanction, 554) and from about 584 by the exarch at Ravenna, with duces in Rome, Naples, Venetia, Liguria (to 643), Istria and the Pentapolis; Aistulf took Ravenna (751).',
         '哥特战争后东哥特王国之地，由意大利大区长官（554年《国事诏书》）治理，约584年起由驻拉韦纳之总督治理，罗马、那不勒斯、威尼西亚、利古里亚（至643年）、伊斯特拉与五城区置公爵；艾斯图尔夫取拉韦纳（751年）。'),
        ('Byzantine Duchy of Rome after the fall of Ravenna (751–756)', '拉韦纳陷落后之拜占庭罗马公国（751—756年）', 'colony', 751, 756, '', '', BYZ, OST, 'ITA;VAT', 'Q848383', PR,
         'The duchy of Rome, nominally imperial and governed in practice by the popes, until the Donation of Pepin made it the core of the Papal States (P00317, 756).',
         '罗马公国，名义上属帝国而实由教宗治理，至丕平献土使之成为教宗国（P00317，756年）之核心。'),
        ('Byzantine Duchy of Naples (751–840)', '拜占庭那不勒斯公国（751—840年）', 'colony', 751, 840, '', '', BYZ, OST, 'ITA', '', PR,
         'Naples under duces appointed from Constantinople or by the strategos of Sicily, until Sergius I was elected (840) and the duchy became a polity of its own (P00287).',
         '那不勒斯由君士坦丁堡或西西里军区将军任命之公爵治理，至塞尔吉乌斯一世被选立（840年）、公国自成政权（P00287）。'),
        ('Byzantine Sicily: the praetorship and the theme of Sicily (535–902)', '拜占庭西西里：西西里副总督辖区与军区（535—902年）', 'colony', 535, 902, '', '', BYZ, OST, 'ITA;MLT', 'Q1895939', C,
         'Sicily, taken from the Ostrogoths by Belisarius (535), governed by a praetor and from the late 7th century as a theme under a strategos at Syracuse, until the Aghlabids took Taormina (902; P00325); Rometta fell in 965.',
         '西西里，贝利萨留自东哥特人手中取之（535年），由副总督治理，7世纪末起为以叙拉古之将军统辖之军区，至阿格拉布王朝取陶尔米纳（902年；P00325）；罗梅塔陷于965年。'),
        ('Byzantine Calabria and Apulia: the themes of Calabria and Longobardia and the Catepanate of Italy (553–1071)', '拜占庭卡拉布里亚与阿普利亚：卡拉布里亚与伦巴迪亚军区及意大利总督区（553—1071年）', 'colony', 553, 1071, '', '', BYZ, OST, 'ITA', 'Q1814277', C,
         'The south of the former Ostrogothic kingdom held by the empire: Bruttium and Otranto (the duchy of Calabria), Apulia regained in the 870s–880s (the theme of Longobardia, c. 892) and from c. 965 the catepanate at Bari, until Robert Guiscard took Bari (1071).',
         '前东哥特王国南部为帝国所据：布鲁提乌姆与奥特朗托（卡拉布里亚公国），870—880年代收复阿普利亚（约892年设伦巴迪亚军区），约965年起为驻巴里之总督区，至罗伯特·吉斯卡尔取巴里（1071年）。'),
        ('Benevento under Byzantium and Guy IV of Spoleto (891–897)', '拜占庭与斯波莱托之居伊四世治下之贝内文托（891—897年）', 'military_occupation', 891, 897, '', '', BYZ + ';' + ITA, BEN, 'ITA', '', PR,
         'The dependency gap of Benevento: the strategos of Longobardia held the city (891–895), then Guy IV, duke of Spoleto and a margrave of King Lambert, took it (895–897), until Radelchis II was restored (897).',
         '贝内文托之中断：伦巴迪亚军区将军据该城（891—895年），继而斯波莱托公爵、兰贝托王之边伯居伊四世取之（895—897年），至拉德尔基斯二世复位（897年）。')]:
    ADM.append(d.add_administration(name_en=name_en, name_zh=name_zh, type=typ, start=s, end=e, admin_polity_ids=adm, native_polity_id=nat, present_day_codes=cc,
                                    wikidata=q, certainty=cert, note_en=nen, note_zh=nzh, source=W + ';' + UNIVE))

# ------------------------------------------------------------------ 10. records (exclusions.csv; D1 a, C040)
X_VIS = d.add_exclusion(name_en='Visigoths under Alaric I, Athaulf, Sigeric and Wallia (395–418)', name_zh='阿拉里克一世、阿陶尔夫、西格里克与瓦利亚治下之西哥特人（395—418年）', start='395', end='418',
                        region_id=SE, outcome='i3', related_polity_id=VIS, source=W + ';' + BR_VIS,
                        reason_en=('Tested (S256, screening C039; D1 a): Alaric I, raised king of the Goths in 395, led a federate army through the Balkans and Italy, holding Roman commands '
                                   '(magister militum per Illyricum, 397–401) but no territory of the Goths\' own; Athaulf held Narbonne, Toulouse and Bordeaux (413–415) in the name of '
                                   'the usurper Attalus until Constantius\' blockade drove him into Spain, and Wallia\'s army fought for Rome there for grain (416–418). No territory was '
                                   'held as a state for about a year until the settlement in Aquitaine (418), from which the Visigothic Kingdom (P00207) counts (I3). Under D1 b '
                                   'P00207 would start in 413.'),
                        reason_zh=('已检验（S256，筛选C039；D1 a）：阿拉里克一世395年被立为哥特人之王，率同盟军转战巴尔干与意大利，任罗马军职（伊利里库姆军区长官，397—401年），而无哥特人'
                                   '自有之领土；阿陶尔夫以篡位者阿塔卢斯之名据纳博讷、图卢兹与波尔多（413—415年），至君士坦提乌斯封锁迫之入西班牙，瓦利亚之军于彼为罗马作战以换粮食'
                                   '（416—418年）。至定居阿基坦（418年）前无作为国家之领土满约一年，西哥特王国（P00207）自此起算（I3）。依D1 b，P00207始于413年。'))
X_ALA = d.add_exclusion(name_en='Alans in Lusitania and Carthaginiensis (411–418)', name_zh='卢西塔尼亚与迦太基嫩西斯之阿兰人（411—418年）', start='411', end='418',
                        region_id=SE, outcome='i4', related_polity_id=VIS, source=W + ';' + BR_SUE,
                        reason_en=('Tested (S256, screening C040): in the division of 411 the Alans received Lusitania and Carthaginiensis; Hydatius names only one king in Hispania, '
                                   'Addac (Attaces), killed by Wallia\'s Goths in 418, after which the survivors joined the Hasding Vandals (P00210). Respendial is attested only at '
                                   'the Rhine crossing (406). One ruler without a succession (I4, as the Kingdom of the Heruli, X0923).'),
                        reason_zh=('已检验（S256，筛选C040）：411年分地时阿兰人得卢西塔尼亚与迦太基嫩西斯；许达提乌斯仅记西班牙一王阿达克（阿塔凯斯），418年为瓦利亚之哥特人所杀，其后余众'
                                   '归附哈斯丁汪达尔人（P00210）。雷斯彭迪亚尔仅见于渡莱茵河时（406年）。仅一统治者而无继承（I4，同赫鲁利王国X0923）。'))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-21)
for pid_, name, rel, q, nen, nzh in [
        (SUE, 'Kingdom of the Suebi', 'same', 'Q1048918', 'Snapshots 414–586 (53.5 to 248.6 thousand km² in 441–457; date_check: Cliopatria starts in 414, the polity in 409, and ends in 586)', '快照414—586年（5.35万至441—457年24.86万平方公里；date_check：Cliopatria始于414年，本政权始于409年，止于586年）'),
        (VIS, 'Visigothic Kingdom', 'same', 'Q126936', 'Snapshots 426–723 (35.1 to 689.7 thousand km² in 490–509; date_check: Cliopatria starts in 426 and ends in 723); 426–475 also drawn in an alliance with the Western Roman Empire', '快照426—723年（3.51万至490—509年68.97万平方公里；date_check：Cliopatria始于426年、止于723年）；426—475年另绘为与西罗马帝国之同盟'),
        (VIS, 'Visigoths', 'contains', 'Q23693', 'Snapshots 396–425 (19.8 to 44.6 thousand km²); only 418–425 fall inside the polity (date_check: the years before 418 are recorded, X1053)', '快照396—425年（1.98万至4.46万平方公里）；仅418—425年在本政权之内（date_check：418年前已记录，X1053）'),
        (GEP, 'Kingdom of the Gepids', 'same', 'Q201706', 'Snapshots 510–566 (130.2 to 151.9 thousand km²; date_check: Cliopatria starts in 510, the polity in 454)', '快照510—566年（13.02万至15.19万平方公里；date_check：Cliopatria始于510年，本政权始于454年）'),
        (OST, 'Ostrogothic Kingdom', 'same', 'Q583038', 'Snapshots 500–560 (32.7 to 576.9 thousand km²; date_check: Cliopatria continues to 560, after the polity\'s end in 553)', '快照500—560年（3.27万至57.69万平方公里；date_check：Cliopatria延至560年，晚于本政权553年之终）'),
        (OST, 'Ostrogoths', 'contains', 'Q103122', 'Snapshots 455–499 (138.3 to 417.6 thousand km²): the Pannonian and Balkan years (D2 a) and the conquest of Italy', '快照455—499年（13.83万至41.76万平方公里）：潘诺尼亚与巴尔干时期（D2 a）及征服意大利'),
        (LOM, 'Lombards', 'contains', 'Q130900', 'Snapshots 480–586 (6.7 to 203.5 thousand km²): the kingdom north of the Danube and in Pannonia (D3 a) and the first years in Italy (date_check: Cliopatria starts in 480, the polity c. 510)', '快照480—586年（0.67万至20.35万平方公里）：多瑙河以北与潘诺尼亚之王国（D3 a）及在意大利之初年（date_check：Cliopatria始于480年，本政权约510年）'),
        (LOM, 'Kingdom of Italy', 'contains', 'Q172579', 'Snapshots 587–774 (147.9 to 219.7 thousand km²) of a composite layer that runs to 1946 (matched to P00870 as well)', '一复合图层（延至1946年，亦对应P00870）之587—774年快照（14.79万至21.97万平方公里）'),
        (SPO, 'Duchy of Spoleto', 'same', 'Q2829270', 'Snapshots 577–749 (15.8 to 22.8 thousand km²) inside the polity; date_check: Cliopatria continues to 898 with the Carolingian and Widonid duchy (X1014)', '本政权内之快照577—749年（1.58万至2.28万平方公里）；date_check：Cliopatria延至898年，含加洛林与维多家族之公国（X1014）'),
        (BEN, 'Duchy of Benevento', 'same', 'Q267816', 'Snapshots 577–899 (12.9 to 46.7 thousand km²) inside the polity; date_check: Cliopatria continues to 1084 through the Capuan years and the later principality (P01419)', '本政权内之快照577—899年（1.29万至4.67万平方公里）；date_check：Cliopatria延至1084年，含卡普阿时期与其后之亲王国（P01419）'),
        (ITA, 'Kingdom of Italy', 'contains', 'Q172579', 'Snapshots 887–959 (148.3 to 171.9 thousand km²) of a composite layer that runs to 1946; the kingdom is not drawn between 775 and 886', '一复合图层（延至1946年）之887—959年快照（14.83万至17.19万平方公里）；775至886年间未绘此王国'),
        (ITA, 'Upper Burgundy and Italy', 'part', 'Q33235', 'Snapshot 922–925 (213.6 thousand km²): Rudolph II\'s personal union of Upper Burgundy and Italy', '快照922—925年（21.36万平方公里）：鲁道夫二世之上勃艮第与意大利君合国')]:
    d.set_crosswalk(pid_, name, relation=rel, wikidata=q, note_en=nen, note_zh=nzh, source=CLIO)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Western Qin (no. 6: C C C C C C, a typical small state); Rouran Khaganate 461–520 (no. 12: C B D C C C); Kamakura shogunate
# 1221–1274 (no. 5: C B B C B C); Kingdom of Benin 1440–1600 (no. 18: B B B B B B); Republic of Venice 1205–1508 (no. 21: A B A B A B).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LTD = ('C', 'Limited evidence; a typical small kingdom of its age assumed (G5).', '证据有限；按同期典型小王国评定（G5）。')
RT = {SUE: [
    CC(g('C', 'Farming and Roman towns of Gallaecia; no coinage yet.', '加利西亚之农业与罗马城镇；尚无铸币。'), g('C', 'Wars with Vandals and Gallaeci within Gallaecia.', '于加利西亚境内与汪达尔人及当地人交战。'),
       g('C', 'Hydatius\' chronicle written in the kingdom, by a Roman bishop.', '王国内罗马主教许达提乌斯著编年史。'), g('C', 'Late Roman techniques at a reduced level.', '晚期罗马技术，水平下降。'),
       g('C', 'A war-band monarchy over Roman towns.', '战团式君主统治罗马城镇。'), g('C', 'Famine and plunder in 409–411, calmer later.', '409—411年饥荒与劫掠，其后较安定。')),
    CC(g('C', 'Rechiar struck the first coins of a Germanic king.', '雷基亚尔铸造日耳曼国王之首批钱币。'), g('B', 'Took Mérida and Seville and raided Tarraconensis.', '取梅里达与塞维利亚，侵掠塔拉科嫩西斯。'),
       g('C', 'A Catholic king; little written culture of its own.', '大公教国王；本身文字文化甚少。'), g('C', 'Late Roman techniques maintained.', '维持晚期罗马技术。'),
       g('C', 'Hereditary kingship ruling most of Hispania briefly.', '世袭王权短暂统治西班牙大部。'), g('C', 'Raids and captives from the provinces.', '侵掠诸省，掳掠人口。')),
    CC(LTD, g('C', 'Rival kings; lost the south after the Órbigo.', '诸王并立；奥尔维戈河之败后失南方。'), LTD, LTD,
       g('D', 'Competing kings, then a century without records.', '诸王相争，其后一世纪无记载。'), LTD),
    CC(g('C', 'A rural kingdom of thirteen sees, with mints.', '十三主教区之乡村王国，设有铸币场。'), g('C', 'Defensive wars against Liuvigild; lost in 585.', '对利奥维吉尔德之防御战；585年亡。'),
       g('B', 'Martin of Braga\'s moral treatises and the Councils of Braga.', '布拉加的马丁之伦理论著与历次布拉加公会议。'), g('C', 'No new techniques.', '无新技术。'),
       g('C', 'Church districts (Parochiale Suevum) organised the kingdom.', '教区（《苏维汇教区册》）组织王国。'), g('C', 'Church charity under Martin of Braga.', '布拉加的马丁主持之教会慈善。'))],
  VIS: [
    CC(g('C', 'Federate share of Aquitanian taxes; Roman estates kept.', '同盟军分享阿基坦税收；罗马庄园得存。'), g('B', 'Fought at the Catalaunian Plains; crushed the Suebi in 456.', '参战卡塔隆平原；456年大破苏维汇。'),
       g('C', 'Arian Gothic church beside the Gallo-Roman elite.', '阿利乌斯派哥特教会与高卢—罗马精英并存。'), g('C', 'Late Roman techniques maintained.', '维持晚期罗马技术。'),
       g('C', 'Federate kingship under nominal Roman authority.', '名义罗马权威下之同盟王权。'), g('C', 'Roman landowners kept much of their property.', '罗马地主保有大部产业。')),
    CC(g('B', 'Southern Gaul and most of Hispania: the richest Western kingdom.', '南高卢与西班牙大部：西方最富之王国。'), g('B', 'Euric conquered Tarraconensis, Provence and Gaul to the Loire.', '尤里克征服塔拉科嫩西斯、普罗旺斯与卢瓦尔河以南。'),
       g('B', 'Code of Euric and the Breviary of Alaric shaped Western law.', '《尤里克法典》与《阿拉里克法律简编》影响西方法律。'), g('C', 'Late Roman techniques maintained.', '维持晚期罗马技术。'),
       g('B', 'Written law and Roman officials at Toulouse.', '成文法与图卢兹之罗马官员。'), g('C', 'Separate laws for Goths and Romans.', '哥特人与罗马人分法而治。')),
    CC(g('C', 'Loss of Aquitaine\'s revenues after Vouillé.', '武耶之战后失阿基坦税收。'), g('C', 'Vouillé lost; Septimania held with Ostrogothic aid.', '败于武耶；借东哥特之助守塞普提曼尼亚。'),
       g('C', 'Little cultural output in the regency years.', '摄政时期文化产出甚少。'), g('C', 'No new techniques.', '无新技术。'),
       g('C', 'Governed from Ravenna through Theodoric\'s officials.', '经狄奥多里克之官员自拉韦纳治理。'), g('C', 'Relative peace under the regency.', '摄政下相对和平。')),
    CC(g('C', 'Trade disrupted; Byzantine Spania took the southern ports.', '贸易受阻；拜占庭西班尼亚夺南方港口。'), g('C', 'Civil war 549–554; lost the south to Byzantium.', '549—554年内战；南方失于拜占庭。'),
       g('C', 'Arian church; Catholic bishops kept Roman learning.', '阿利乌斯派教会；大公教主教保存罗马学术。'), g('C', 'No new techniques.', '无新技术。'),
       g('C', 'Four kings murdered or deposed in 37 years.', '37年间四王被杀或被废。'), g('C', 'War and plague in the 540s.', '540年代战争与瘟疫。')),
    CC(g('B', 'Liuvigild\'s gold coinage and royal mints.', '利奥维吉尔德之金币与王室铸币场。'), g('B', 'Annexed the Suebi and fought Byzantines and Basques.', '吞并苏维汇，征讨拜占庭人与巴斯克人。'),
       g('C', 'Arian synod of 580; John of Biclaro\'s chronicle.', '580年阿利乌斯派会议；比克拉罗的约翰之编年史。'), g('C', 'Founded Reccopolis, a new royal city.', '新建王城雷科波利斯。'),
       g('B', 'Royal ceremonial, the Codex Revisus and a unified kingdom.', '王室礼仪、《修订法典》与统一王国。'), g('C', 'Hermenegild\'s civil war.', '赫尔梅内吉尔德之内战。')),
    CC(g('C', 'An agrarian kingdom with modest coinage and trade.', '农业王国，铸币与贸易有限。'), g('B', 'Expelled the Byzantines (c. 624) and fought the Basques.', '逐拜占庭人（约624年），征讨巴斯克人。'),
       g('A', 'Isidore\'s Etymologiae shaped learning across medieval Europe.', '伊西多尔《词源》影响中世纪欧洲之学术。'), g('C', 'No new techniques.', '无新技术。'),
       g('B', 'Councils of Toledo regulated royal election and the church.', '托莱多公会议规范王位推选与教会。'), g('C', 'Forced baptism of the Jews under Sisebut.', '西塞布特强迫犹太人受洗。')),
    CC(g('C', 'An agrarian kingdom with modest coinage and trade.', '农业王国，铸币与贸易有限。'), g('C', 'Internal purges; no major campaigns.', '内部清洗；无重大征战。'),
       g('A', 'Liber Iudiciorum and the Toledan writers Braulio and Eugenius.', '《审判书》与托莱多作家布劳略及欧根尼乌斯。'), g('C', 'No new techniques.', '无新技术。'),
       g('B', 'One territorial law code for all subjects (654).', '全体臣民统一之属地法典（654年）。'), g('C', 'Noble purges under Chindasuinth.', '金达斯温斯之贵族清洗。')),
    CC(g('C', 'Famine and plague in the 680s–690s.', '680—690年代饥荒与瘟疫。'), g('C', 'Wamba suppressed Paul; Guadalete lost in 711.', '旺巴平保罗之乱；711年败于瓜达莱特。'),
       g('B', 'Julian of Toledo\'s theology and history.', '托莱多的朱利安之神学与史著。'), g('C', 'No new techniques.', '无新技术。'),
       g('B', 'Military laws and councils, with repeated coups.', '兵役法与公会议，政变频仍。'), g('D', 'Enslavement of the Jews decreed in 694.', '694年下令奴役犹太人。')),
    CC(g('D', 'A rump in Septimania and the north-east.', '塞普提曼尼亚与东北部之残余。'), g('D', 'Lost Spain and finally Narbonne.', '先失西班牙，终失纳博讷。'),
       g('C', 'Coins of Achila II; little else survives.', '阿吉拉二世之钱币；他物少存。'), g('C', 'No new techniques.', '无新技术。'),
       g('D', 'Rival kings in a collapsing realm.', '崩溃中之王国诸王并立。'), g('D', 'Conquest and flight.', '征服与逃亡。'))],
  GEP: [
    CC(g('C', 'Imperial subsidies and the wealth of the Apahida burials.', '帝国岁赐与阿帕希达墓葬之财富。'), g('B', 'Broke the Huns at the Nedao and held Dacia.', '于内达奥河破匈人，据达契亚。'),
       g('D', 'No writing of their own.', '无自身文字。'), g('C', 'Fine goldsmith work; no new techniques.', '精湛金工；无新技术。'),
       g('C', 'Royal rule over subject peoples.', '王室统治附庸民族。'), LTD),
    CC(g('C', 'Subsidies and farming in the Tisza plain.', '岁赐与蒂萨平原之农业。'), g('C', 'Lost Sirmium in 504 and failed to retake it.', '504年失锡尔米乌姆，复取未成。'),
       g('D', 'No writing of their own.', '无自身文字。'), g('C', 'No new techniques.', '无新技术。'), g('C', 'Royal rule under Elemund.', '埃勒蒙德之王室统治。'), LTD),
    CC(g('C', 'Cunimund struck gold coins at Sirmium.', '库尼蒙德于锡尔米乌姆铸金币。'), g('B', 'Took Sirmium and Singidunum; defeated by the Lombards in 552.', '取锡尔米乌姆与辛吉杜努姆；552年败于伦巴第人。'),
       g('D', 'No writing of their own.', '无自身文字。'), g('C', 'No new techniques.', '无新技术。'), g('C', 'Disputed successions between rival heirs.', '对立继承人争位。'), LTD)],
  ODO: [
    CC(g('B', 'Italy\'s Roman economy and taxation continued.', '意大利之罗马经济与税制延续。'), g('B', 'Took Dalmatia and destroyed the Rugian kingdom.', '取达尔马提亚，灭鲁吉王国。'),
       g('B', 'The Roman senate and schools carried on.', '罗马元老院与学校延续。'), g('B', 'Roman engineering and building maintained.', '维持罗马工程与建筑。'),
       g('B', 'Roman offices and senate kept under a federate king.', '同盟军之王下保留罗马官职与元老院。'), g('C', 'A third of estates assigned to the soldiers.', '三分之一地产分予士兵。'))],
  OST: [
    CC(g('C', 'Dependent on imperial subsidies; poor land.', '依赖帝国岁赐；土地贫瘠。'), g('B', 'Defeated the Huns (468) and the Sciri at Bolia (469).', '败匈人（468年）与博利亚之斯基里人（469年）。'),
       g('D', 'No writing of their own in Pannonia.', '在潘诺尼亚无自身文字。'), g('C', 'No new techniques.', '无新技术。'), g('C', 'Three Amal brothers shared the kingship.', '阿马尔三兄弟分享王权。'), LTD),
    CC(g('C', 'Subsidies and federate lands in Moesia.', '岁赐与默西亚之同盟军领地。'), g('B', 'Fought Strabo and Zeno; united the Gothic groups (484).', '与斯特拉波及芝诺交战；统一哥特诸部（484年）。'),
       g('D', 'No writing of their own.', '无自身文字。'), g('C', 'No new techniques.', '无新技术。'), g('C', 'A mobile kingship with Roman titles.', '带罗马官衔之流动王权。'), g('C', 'Repeated migrations and want.', '屡次迁徙与匮乏。')),
    CC(g('B', 'Italy\'s recovery: restored cities, drained marshes, Roman taxation.', '意大利复苏：修复城市，排干沼泽，罗马税制。'), g('B', 'Conquered Italy and held Provence against the Franks.', '征服意大利，抵法兰克人而守普罗旺斯。'),
       g('A', 'Boethius, Cassiodorus and the Ravenna mosaics.', '波爱修斯、卡西奥多鲁斯与拉韦纳马赛克。'), g('B', 'Roman engineering maintained and restored.', '维持并修复罗马工程。'),
       g('A', 'Roman civil offices with a Gothic army; hegemony over the West.', '罗马文官与哥特军队并行；称霸西方。'), g('B', 'Peace and grain supply for Italy.', '意大利之和平与粮食供应。')),
    CC(g('B', 'The Italian economy of Theodoric continued.', '狄奥多里克时之意大利经济延续。'), g('C', 'No conquests; Sirmium held against the Gepids (528/530).', '无新征服；守锡尔米乌姆抵格皮德人（528/530年）。'),
       g('B', 'Cassiodorus compiled the Variae.', '卡西奥多鲁斯编《杂录》。'), g('B', 'Roman engineering maintained.', '维持罗马工程。'),
       g('C', 'Regency conflicts ended in Amalasuintha\'s murder.', '摄政之争以阿马拉苏因塔遇害告终。'), g('B', 'Peace in Italy until 535.', '535年前意大利和平。')),
    CC(g('D', 'War devastated Italy; famine in 538.', '战争蹂躏意大利；538年饥荒。'), g('C', 'Failed siege of Rome; Ravenna surrendered.', '围罗马不克；拉韦纳投降。'),
       g('C', 'Cultural life disrupted by war.', '文化生活因战事中断。'), g('C', 'No new techniques.', '无新技术。'), g('C', 'Theodahad deposed by the army.', '狄奥达哈德为军队所废。'), g('D', 'Famine and sieges.', '饥荒与围城。')),
    CC(g('D', 'War and the plague of 542 ruined Italy.', '战争与542年瘟疫使意大利残破。'), g('B', 'Totila retook most of Italy and Rome twice.', '托蒂拉收复意大利大部，两取罗马。'),
       g('C', 'No major works in the war years.', '战时无重要作品。'), g('C', 'No new techniques.', '无新技术。'), g('C', 'Kings chosen by the army; three murdered.', '国王由军队推立；三王遇害。'), g('D', 'Famine, plague and slaughter.', '饥荒、瘟疫与屠戮。'))],
  LOM: [
    CC(LTD, g('B', 'Destroyed the Herul kingdom and took Vindobona.', '灭赫鲁利王国，取温多博纳。'), g('D', 'No writing of their own.', '无自身文字。'), LTD,
       g('C', 'Royal marriages with Thuringians, Gepids and Franks.', '与图林根、格皮德及法兰克王室联姻。'), LTD),
    CC(g('C', 'Federate subsidies and lands in Pannonia.', '同盟军岁赐与潘诺尼亚之地。'), g('B', 'Won at Asfeld and destroyed the Gepids with the Avars.', '胜于阿斯费尔德，联阿瓦尔人灭格皮德。'),
       g('D', 'No writing of their own.', '无自身文字。'), g('C', 'No new techniques.', '无新技术。'), g('C', 'Royal rule by the Gausian house.', '高西王室之统治。'), LTD),
    CC(g('D', 'Conquest and expropriation of Roman landowners.', '征服并剥夺罗马地主。'), g('B', 'Conquered northern Italy and Tuscany.', '征服北意大利与托斯卡纳。'),
       g('D', 'Little written culture; Arian and pagan.', '文字文化甚少；奉阿利乌斯派与异教。'), g('C', 'No new techniques.', '无新技术。'),
       g('D', 'Alboin and Cleph murdered; ten years without a king.', '阿尔博因与克莱夫遇刺；十年无王。'), g('D', 'Violence against the Roman population.', '对罗马人口之暴力。')),
    CC(g('C', 'The royal demesne restored; agrarian economy.', '恢复王室领地；农业经济。'), g('B', 'Repelled Frankish and Byzantine invasions.', '击退法兰克与拜占庭入侵。'),
       g('C', 'Theodelinda\'s churches and Columbanus\' Bobbio.', '狄奥德琳达之教堂与科伦巴之博比奥修道院。'), g('C', 'No new techniques.', '无新技术。'),
       g('C', 'Kingship restored over semi-autonomous dukes.', '复立王权于半自治诸公之上。'), g('C', 'Peace with Rome and Ravenna.', '与罗马及拉韦纳议和。')),
    CC(g('C', 'Agrarian kingdom with Pavia\'s market.', '以帕维亚市场为中心之农业王国。'), g('B', 'Rothari conquered Liguria; Grimoald defeated Constans II\'s allies.', '罗塔里征服利古里亚；格里莫阿尔德败君士坦斯二世之盟友。'),
       g('B', 'The Edict of Rothari, the first written Lombard law.', '《罗塔里法典》，首部伦巴第成文法。'), g('C', 'No new techniques.', '无新技术。'),
       g('B', 'Written law and royal gastalds over the duchies.', '成文法与王室加斯塔尔德统辖诸公国。'), g('C', 'Integration of Lombards and Romans.', '伦巴第人与罗马人之融合。')),
    CC(g('B', 'Pavia a centre of trade; Comacchio salt treaty.', '帕维亚为贸易中心；科马基奥盐约。'), g('B', 'Took exarchate towns and subdued Spoleto and Benevento.', '取总督区诸城，制服斯波莱托与贝内文托。'),
       g('B', 'Liutprand\'s laws and the Lombard Renaissance in art.', '利乌特普兰德之立法与伦巴第艺术复兴。'), g('C', 'No new techniques.', '无新技术。'),
       g('B', 'Liutprand\'s legislation and control of the duchies.', '利乌特普兰德之立法与对诸公国之控制。'), g('C', 'Laws protecting the weak and the church.', '保护弱者与教会之法律。')),
    CC(g('C', 'Pavia\'s economy continued.', '帕维亚经济延续。'), g('C', 'Took Ravenna but was twice beaten by Pepin.', '取拉韦纳而两败于丕平。'),
       g('C', 'Ratchis\' and Aistulf\'s laws.', '拉奇斯与艾斯图尔夫之立法。'), g('C', 'No new techniques.', '无新技术。'), g('C', 'Ratchis abdicated; dependence on Frankish terms.', '拉奇斯退位；受制于法兰克之条款。'), g('C', 'War with the papacy.', '与教廷交战。')),
    CC(g('C', 'Agrarian kingdom; monasteries such as San Salvatore at Brescia.', '农业王国；布雷西亚圣萨尔瓦托雷等修道院。'), g('C', 'Brought Spoleto and Benevento to heel; lost to Charlemagne.', '制服斯波莱托与贝内文托；败于查理曼。'),
       g('B', 'Monastic foundations and Lombard art.', '修道院之创建与伦巴第艺术。'), g('C', 'No new techniques.', '无新技术。'), g('C', 'Royal power over the duchies; Frankish pressure.', '王权凌驾诸公国；法兰克压力。'), g('C', 'Peace until the Frankish war.', '法兰克战争前之和平。'))],
  SPO: [
    CC(LTD, g('C', 'Raids on Rome and Ravenna\'s corridor.', '侵掠罗马与拉韦纳走廊。'), g('C', 'Arian, then Catholic dukes; little written culture.', '先阿利乌斯派后大公教公爵；文字文化甚少。'), LTD,
       g('C', 'Duchy independent in practice.', '公国实际独立。'), LTD),
    CC(LTD, g('C', 'Faroald II took Classe (716).', '法罗阿尔德二世取克拉塞（716年）。'), g('C', 'Farfa abbey refounded (c. 680).', '法尔法修道院重建（约680年）。'), LTD,
       g('C', 'Hereditary dukes allied with the papacy.', '世袭公爵与教廷结盟。'), LTD),
    CC(LTD, g('D', 'Lost to Liutprand twice.', '两败于利乌特普兰德。'), g('C', 'Farfa and Ferentillo abbeys.', '法尔法与费伦蒂洛修道院。'), LTD,
       g('D', 'Dukes imposed and removed by the king.', '公爵由国王废立。'), LTD)],
  BEN: [
    CC(LTD, g('B', 'Arechis I took Capua and Crotone; sacked Amalfi.', '阿雷基斯一世取卡普阿与克罗托内；洗劫阿马尔菲。'), g('C', 'Arian and pagan Lombards, then Catholic.', '先为阿利乌斯派与异教，后奉大公教。'), LTD,
       g('C', 'Hereditary dukes, independent in practice.', '世袭公爵，实际独立。'), LTD),
    CC(LTD, g('B', 'Defeated Constans II (663) and took Apulia.', '败君士坦斯二世（663年），取阿普利亚。'), g('C', 'Beneventan chant and script emerging.', '贝内文托圣咏与字体萌生。'), LTD,
       g('C', 'Stable hereditary succession.', '世袭继承稳定。'), LTD),
    CC(LTD, g('C', 'No wars of note.', '无重要战事。'), g('C', 'Beneventan chant and script.', '贝内文托圣咏与字体。'), LTD,
       g('D', 'A usurper and royal impositions.', '篡位者与国王所立之公爵。'), LTD),
    CC(LTD, g('C', 'No wars of note.', '无重要战事。'), g('C', 'Beneventan chant and script.', '贝内文托圣咏与字体。'), LTD,
       g('C', 'The ducal house restored under royal oversight.', '公爵家族在国王监督下复位。'), LTD),
    CC(LTD, g('C', 'No wars of note.', '无重要战事。'), g('B', 'Santa Sofia (760), a model of Lombard architecture.', '圣索菲亚教堂（760年），伦巴第建筑之典范。'), LTD,
       g('C', 'A duke installed by the king.', '国王所立之公爵。'), LTD),
    CC(g('C', 'Mints and the new port-palace at Salerno.', '铸币场与萨莱诺之新港宫。'), g('B', 'Held off Charlemagne and Pepin of Italy.', '抵御查理曼与意大利的丕平。'),
       g('B', 'Arechis\' court: Paul the Deacon, Beneventan script.', '阿雷基斯之宫廷：执事保罗，贝内文托字体。'), g('C', 'No new techniques.', '无新技术。'),
       g('B', 'Princely laws and a sovereign court.', '亲王立法与主权宫廷。'), g('C', 'Peace in the principality.', '亲王国内之和平。')),
    CC(LTD, g('C', 'No wars of note; tribute to the Franks.', '无重要战事；向法兰克纳贡。'), g('B', 'Beneventan script and chant; Monte Cassino nearby.', '贝内文托字体与圣咏；邻近卡西诺山。'), LTD,
       g('C', 'An elected prince, murdered in 817.', '被推举之亲王，817年遇刺。'), LTD),
    CC(LTD, g('B', 'Wars against Naples and Amalfi; tribute imposed.', '征讨那不勒斯与阿马尔菲；迫其纳贡。'), g('B', 'Beneventan script and chant.', '贝内文托字体与圣咏。'), LTD,
       g('C', 'The Pactum Sicardi regulated relations with Naples.', '西卡尔德协定规范与那不勒斯之关系。'), LTD),
    CC(g('D', 'Civil war and Saracen raids.', '内战与萨拉森人侵掠。'), g('C', 'Both sides relied on Saracen mercenaries.', '双方皆倚萨拉森雇佣兵。'), g('C', 'Beneventan script and chant.', '贝内文托字体与圣咏。'), LTD,
       g('D', 'A rival prince at Salerno; the realm split.', '萨莱诺另立亲王；国土分裂。'), g('D', 'Saracen raids and civil war.', '萨拉森侵掠与内战。')),
    CC(g('C', 'A reduced inland principality.', '缩小之内陆亲王国。'), g('C', 'Held Louis II prisoner (871); Saracen raids.', '拘禁路易二世（871年）；萨拉森侵掠。'), g('C', 'Beneventan script and chant.', '贝内文托字体与圣咏。'), LTD,
       g('C', 'Repeated depositions of princes.', '亲王屡遭废黜。'), g('C', 'Saracen raids from Bari.', '巴里萨拉森人之侵掠。')),
    CC(g('D', 'A city and its district after occupation.', '占领后仅余一城及其辖区。'), g('D', 'Fell to Capua without resistance.', '不战而陷于卡普阿。'), g('C', 'Beneventan script and chant.', '贝内文托字体与圣咏。'), LTD,
       g('D', 'A restored prince, soon deposed.', '复位之亲王，旋被废。'), LTD)],
  ITA: [
    CC(g('C', 'Pavia\'s markets and Po valley trade.', '帕维亚之市场与波河流域贸易。'), g('B', 'Louis II fought the Saracens and took Bari (871).', '路易二世征萨拉森人，取巴里（871年）。'),
       g('C', 'Carolingian schools and capitularies in Italy.', '意大利之加洛林学校与法令。'), g('C', 'No new techniques.', '无新技术。'),
       g('B', 'Capitularies, counts and missi under an active king.', '勤政之王下之法令、伯爵与巡察使。'), g('C', 'Saracen raids in the south.', '南方萨拉森人侵掠。')),
    CC(g('C', 'Pavia\'s markets and Po valley trade.', '帕维亚之市场与波河流域贸易。'), g('C', 'No campaigns of note by absent kings.', '诸王不在，无重要征战。'),
       g('C', 'Carolingian schools continued.', '加洛林学校延续。'), g('C', 'No new techniques.', '无新技术。'), g('C', 'Absentee kings; power to the margraves.', '国王不在；权力归于边伯。'), g('C', 'Saracen raids.', '萨拉森人侵掠。')),
    CC(g('D', 'Magyar raids and civil wars disrupted trade.', '马扎尔侵掠与内战扰乱贸易。'), g('C', 'Defeated by the Magyars on the Brenta (899).', '899年于布伦塔河败于马扎尔人。'),
       g('C', 'The Gesta Berengarii; little else.', '《贝伦加尔事迹》；他物甚少。'), g('C', 'No new techniques; castles (incastellamento) spread.', '无新技术；城堡化扩展。'),
       g('D', 'Rival kings and emperors fought over the crown.', '诸王与皇帝争夺王冠。'), g('D', 'Raids and civil war.', '侵掠与内战。')),
    CC(g('C', 'Recovery of Po valley trade; Venetian links.', '波河流域贸易复苏；与威尼斯往来。'), g('C', 'Wars with Rome and the Magyars; tribute paid.', '与罗马及马扎尔人交战；纳贡。'),
       g('C', 'Liutprand of Cremona at Hugh\'s court.', '克雷莫纳的利乌特普兰德在于格之宫廷。'), g('C', 'No new techniques.', '无新技术。'),
       g('C', 'Hugh\'s Provençal officials and bishops.', '于格任用普罗旺斯官员与主教。'), g('C', 'Raids continued.', '侵掠持续。')),
    CC(g('C', 'Po valley trade.', '波河流域贸易。'), g('D', 'Could not stop Otto I\'s descent.', '无力阻挡奥托一世南下。'), g('C', 'Little cultural output.', '文化产出甚少。'), g('C', 'No new techniques.', '无新技术。'),
       g('D', 'Contested accession and Adelaide\'s captivity.', '即位有争议，囚禁阿德莱德。'), g('C', 'Civil strife.', '内乱。')),
    CC(g('C', 'Po valley trade.', '波河流域贸易。'), g('D', 'Lost the eastern marches; deposed by Otto I.', '失东部边区；为奥托一世所废。'), g('C', 'Little cultural output.', '文化产出甚少。'), g('C', 'No new techniques.', '无新技术。'),
       g('D', 'Kings as German vassals, at war with their magnates.', '国王为德意志之藩属，与显贵交战。'), g('C', 'Civil strife.', '内乱。'))]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows = ph_rows(pid_)
    assert len(rows) == len(RT[pid_]), (pid_, len(rows), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_VIS, X_ALA, '| unions', UN, '| administrations', ADM)
