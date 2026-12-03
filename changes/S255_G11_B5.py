"""S255 — S3-G11-B5: the Roman Empire (P00142), the Western Roman Empire (P00191) and the Byzantine Empire (P00176) (standards v1.58;
S250 screening, batch plan B5). Re-phases the three empires (3 → 11, 3 → 4, 6 → 21 phases; the rubric anchor P00142-01 kept with its
period and grades, D5 a), checks every legacy ruler row against enwiki "List of Roman emperors" with Halsall's list (Fordham) and
livius.org as the independent check (D1 a), enters the Gallic Empire and Carausius as part of the Roman Empire (S217 R3 a, screening
C038; D4 a), continues the western court at Salona to Nepos' death in 480 (D3 a, screening C042), keeps Nicaea inside the Byzantine
Empire (D2 a), records the Ottoman vassalage of 1373–1403 and 1424–1453 (D6 a) and Marcellinus' Dalmatia (`i3`, D7 a); dated
attributes, present-day codes, per-phase measures, events, one flag (the Palaiologan imperial banner, depicted), crosswalk (Cliopatria
v0.21, cloned 2026-11-21) and ratings (rubric v2.1).
PROPOSED 2026-11-21 (S255). Report notes/sessions/2026-11-21-S255-G11-B5.md. Templates: changes/S254_G11_B4.py, changes/S253_G11_B3.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Ruler rows: 'a' every entry of enwiki's list (legitimate emperors and its "varying status" co-emperors as monarch rows, its
     "ambiguous legitimacy" entries and the emperor-elect Kanabos as rival claimants), plus the Gallic and Britannic emperors as
     rival claimants; child co-emperors named only beside a senior and appanage reigns not entered | 'b' senior emperors only
     (the 9 co-emperors of varying status, the 10 rival claimants of the list and the 6 Gallic and Britannic emperors not entered: −25 rows).
  D2 Nicaea 1204–1261: 'a' a phase of the Byzantine Empire (the court, patriarch and Laskarid line in exile; the list of emperors
     runs through it) | 'b' a polity of its own; the empire restored in 1261 would then be a new polity (gap of 57 years, §3.3).
  D3 Western end: 'a' 480, the last phase Nepos' court at Salona (476–480) | 'b' 476, with 480 as the nominal end.
  D4 Rival governments (S217 R3 a): 'a' the Gallic Empire a phase of its own (260–274, a third of the empire), Carausius and
     Allectus inside the Tetrarchy phase | 'b' Carausius' revolt a phase of its own as well (286–296; +2 phases, 284–286 short).
  D5 Rubric anchor no. 20: 'a' P00142-01 kept whole, 27 BCE–180 CE (long phase; the Flavian and Antonine accessions inside it) |
     'b' split at 68 and 96 (anchor period changed; rubric touch).
  D6 Byzantium under the Ottomans: 'a' vassal_of relations 1373–1403 and 1424–1453 (tribute and service; Ph2 d boundaries) |
     'b' tribute noted only; phases 1341–1391 and 1391–1453 instead of the four of a.
  D7 Dalmatia under Marcellinus (454–468): 'a' recorded `i3` (no state proclaimed; a Roman commander's command) | 'b' added, 454–468.

Run from the repo root:  python changes/S255_G11_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S255')
DATE = '2026-11-21'
W = 'enwiki'
SE = 'reg.south_europe'
CLIO = 'cliopatria'
REM, WRE, BYZ, OTT, ODO = 'P00142', 'P00191', 'P00176', 'P00621', 'P00221'
TAG = ('S3-G11-B5 (S255): ', 'S3-G11-B5（S255）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'

# ------------------------------------------------------------------ sources (2026-11-21)
HAL, LIV, LIV_GAL, DIR_NEP, BR_NEP, EBS_DAL, NEC_VAS, FOTW_BYZ, TRE_POP = (
    'halsall_roman_rulers', 'livius_roman_emperors', 'livius_gallic_empire', 'dir_julius_nepos', 'britannica_julius_nepos',
    'ebsco_dalmatia', 'necipoglu_byzantium_ottomans', 'fotw_byzantine', 'treadgold_byzantine_population')
for args in [
        (HAL, 'P. Halsall, "The Rulers of the Roman Empire from Augustus to Constantine XI Dragases" (Internet History Sourcebooks, Fordham University; rev. 14 April 2025), read through the web fetch tool, S255',
         'https://sourcebooks.web.fordham.edu/byzantium/texts/byzemps.asp', DATE,
         'The independent check of the emperors\' sequence and years: every senior emperor of the batch is in it with the same years within a year '
         '(its slips: Theodosius II for III in 716, Alexius II for III in 1195, Romanus II for III Argyrus); it lists the Nicaean Laskarids as the line of 1204–1261 and no usurpers.'),
        (LIV, 'livius.org (J. Lendering), "List of Roman Emperors" and "List of Byzantine Emperors" to Constans II (read through the web fetch tool and search extracts, S255)',
         'https://www.livius.org/articles/misc/list-of-roman-emperors/list-of-byzantine-emperors/', DATE,
         'Accession and death dates of the emperors from Arcadius to Constans II (e.g. Leo II 18 January–17 November 474; Zeno resigns January 475, returns August 476; Maurice dethroned 22 November 602).'),
        (LIV_GAL, 'livius.org, "Gallic Empire" and "List of Roman Emperors (Gaul)" (read through search extracts, S255)', 'https://www.livius.org/articles/concept/gallic-empire/', DATE,
         'Between 260 and 274 an independent part of the Roman empire: Postumus 260–269 (autumn 260 to March 269), Laelianus 269, Marius 269, Victorinus 269–271 (autumn 269 to spring 271), Tetricus 271–274.'),
        (DIR_NEP, 'R. W. Mathisen, "Julius Nepos (19/24 June 474 – [28 August 475] – 25 April/9 May/22 June 480)", De Imperatoribus Romanis (read through a search extract, S255)',
         'https://www.roman-emperors.sites.luc.edu/nepos.htm', DATE, 'DIR dates Nepos\' reign from June 474 to his death in 480, marking his flight from Italy (28 August 475) as an episode inside it.'),
        (BR_NEP, 'Encyclopaedia Britannica, "Julius Nepos" (read through a search extract, S255)', 'https://www.britannica.com/biography/Julius-Nepos', DATE,
         'The last legitimate Western Roman emperor (reigned 474–475); the patrician Orestes forced him to flee to Dalmatia (August 475); died 9 May 480.'),
        (EBS_DAL, 'EBSCO Research Starters, "Dalmatia (ancient world)" (read through a search extract, S255)', 'https://ebsco.com/research-starters/history/dalmatia-ancient-world', DATE,
         'Independent Dalmatia: the extent of Marcellinus\' control (454–468) and Julius Nepos\' control (468–480); Nepos, with the passive support of Zeno, continued to proclaim himself Augustus until his death, so that Dalmatia harboured the last of the Roman emperors of the West.'),
        (NEC_VAS, 'N. Necipoğlu, Byzantium between the Ottomans and the Latins (Cambridge 2009), ch. 6 "The Byzantine court and the Ottomans" (read through a search extract, S255), with enwiki "Treaty of Gallipoli" and "Byzantine Empire under the Palaiologos dynasty"',
         'https://www.cambridge.org/core/books/byzantium-between-the-ottomans-and-the-latins/byzantine-court-and-the-ottomans-conflict-and-accommodation/5252BDBC1BCAD75FE73CAEB99446A268', DATE,
         'In 1373 John V served on an Ottoman campaign in compliance with his recent agreement with Murad I, by which he had become a tributary vassal; the treaty of Gallipoli (1403) freed Byzantium from tribute; in February 1424 Manuel II re-established Byzantium as an Ottoman vassal with an annual tribute of 300,000 coins.'),
        (FOTW_BYZ, 'Flags of the World, "Byzantine Empire" and "Byzantine Empire: reconstructed and replica flags" (crwflags.com; read through search extracts, S255)', 'https://crwflags.com/fotw/flags/gr_byz.html', DATE,
         'Discusses the tetragrammatic cross (four letters B, "firesteels") as a Byzantine flag of the 14th century and warns that the museum and later "Byzantine flags" are reconstructions.'),
        (TRE_POP, 'W. Treadgold, A History of the Byzantine State and Society (Stanford 1997), pp. 137, 196, 278, 570, 700, 841, as tabulated in enwiki "Population of the Byzantine Empire" (read through a search extract, S255)',
         'https://en.wikipedia.org/wiki/Population_of_the_Byzantine_Empire', DATE,
         'Estimates of 16 million (457), 19 million (518), 26 million (540), 19 million (565), 17 million (600), 10.5 million (641), 9.5 million (717), 7 million (780), 12 million (1025), 10 million (1143), 9 million (1204), 5 million (1282) and 2 million (1320).')]:
    d.add_source(*args)
W_EMP = W + ';' + HAL
W_EMP_E = W + ';' + HAL + ';' + LIV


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

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the English Wikipedia API, 2026-11-21)
R_API = 'coordinates and QID from the English Wikipedia API (S255)'
d.set_term('places', 'place.milan', lat='45.4669', lon='9.19', wikidata='Q490', source=W, reason=R_API)
d.set_term('places', 'place.ravenna', lat='44.4161', lon='12.2017', wikidata='Q13364', source=W, reason=R_API)
d.set_term('places', 'place.nicaea', lat='40.429', lon='29.7195', wikidata='Q739037', source=W, reason=R_API)
d.set_term('places', 'place.nicomedia', lat='40.7625', lon='29.9175', wikidata='Q209349', source=W, reason=R_API)
d.add_term('places', id='place.salona', en='Salona', zh='萨罗纳', note_en='Capital of the Roman province of Dalmatia; residence of Marcellinus and of Julius Nepos (475–480); hand point, the API gives no coordinates',
           note_zh='罗马达尔马提亚行省首府；马塞利努斯与尤利乌斯·尼波斯（475—480年）之驻地；坐标为手工定点（API无坐标）', modern_en='Solin', modern_zh='索林', country='HRV',
           lat='43.5394', lon='16.4833', wikidata='Q1258998', source=W)

# ------------------------------------------------------------------ 1. polities and spans
d.set_polity(REM, source=W_EMP, enwiki='Roman Empire', wikidata='Q2277',
             present_day_codes='ITA;TUR;FRA;ESP;EGY;DEU;LBY;SAU;ROU;TUN;IRQ;PRT;GRC;BGR;SYR;GBR;BIH;AUT;SRB;HRV;MAR;BEL;CHE;HUN;ALB;MKD;NLD;JOR;SVN;MNE;ISR;XKX;LBN;CYP;PSE;LUX;AND;MLT;LIE;VAT;SMR')
d.set_polity(WRE, source=W_EMP, enwiki='Western Roman Empire', wikidata='Q42834',
             present_day_codes='ITA;FRA;ESP;AUT;DEU;TUN;BIH;HRV;GBR;PRT;CHE;HUN;SVN;BEL;MNE;SRB;NLD;LUX;AND;LIE;SMR;VAT')
d.set_polity(BYZ, source=W_EMP, enwiki='Byzantine Empire', wikidata='Q12544', name_zh='拜占庭帝国',
             present_day_codes='TUR;GRC;EGY;BGR;LBY;ITA;ALB;MKD;SRB;SYR;TUN;BIH;GEO;ESP;JOR;ARM;HRV;MNE;CYP;XKX;ISR;LBN;PSE;SVN;MLT;SMR;VAT')
d.set_span(REM, 1, start_precision='exact', end_precision='exact', certainty='certain', source=W_EMP,
           note_en=TAG[0] + ('From the settlement of January 27 BCE, when the senate gave Octavian the name Augustus (R1; the Roman Republic, P00089), to the death of '
                             'Theodosius I (17 January 395), after which his sons Arcadius and Honorius ruled the East and the West as two courts (§3.1: an equal partition '
                             'among heirs ends the parent polity; P00176 and P00191). One span: the civil wars of 68–69 and 193, the crisis of the third century and the '
                             'rival governments that kept the Roman name and order (the Gallic Empire 260–274 and Carausius 286–296, S217 R3 a: phases and rival-claimant rows) '
                             'did not interrupt it. The Palmyrene Empire (260–273) is a polity of its own (P01890). Evidence tier A.'),
           note_zh=TAG[1] + ('自前27年1月之安排，元老院授屋大维“奥古斯都”之号（R1；罗马共和国，P00089），至狄奥多西一世卒（395年1月17日），其后其子阿卡狄乌斯与霍诺留分治东西两朝'
                             '（§3.1：继承人平分即终结母政权；P00176与P00191）。一个时段：68—69年与193年之内战、三世纪危机及保留罗马名号与制度之对立政府（260—274年之高卢帝国与286—296年之卡劳修斯，'
                             'S217 R3 a：作阶段与争位者条目）均未中断之。帕尔米拉帝国（260—273年）为另一政权（P01890）。证据等级A。'))
d.set_span(WRE, 1, end='480', start_precision='exact', end_precision='exact', certainty='probable', source=W_EMP + ';' + DIR_NEP + ';' + BR_NEP + ';' + EBS_DAL,
           note_en=TAG[0] + ('The western court of the divided empire, from Theodosius I\'s death (395; Honorius) to the murder of Julius Nepos at Salona (9 May 480). '
                             'D3 a: after Orestes drove Nepos from Italy (28 August 475) and Odoacer deposed Romulus Augustulus (4 September 476; the Kingdom of Odoacer, P00221), '
                             'Nepos went on ruling Dalmatia from Salona as the western emperor recognised by Zeno, and Odoacer struck coins in his name: a rump of the western '
                             'court with its own army and province, the last phase (476–480). After his death Zeno ended the separate western court and Odoacer took Dalmatia (481/2). '
                             'Under D3 b the polity would end in 476, Nepos\' years given in a note. Evidence tier A.'),
           note_zh=TAG[1] + ('分治帝国之西部朝廷，自狄奥多西一世卒（395年；霍诺留）至尤利乌斯·尼波斯于萨罗纳遇刺（480年5月9日）。D3 a：俄瑞斯忒斯逐尼波斯出意大利（475年8月28日）、'
                             '奥多亚克废罗慕路斯·奥古斯图卢斯（476年9月4日；奥多亚克王国，P00221）之后，尼波斯仍以芝诺所承认之西部皇帝身份自萨罗纳统治达尔马提亚，奥多亚克亦以其名铸币：'
                             '西部朝廷之残余，自有军队与行省，为末阶段（476—480年）。其死后芝诺终止独立之西部朝廷，奥多亚克取达尔马提亚（481/2年）。依D3 b，政权终于476年，尼波斯之年仅作注。证据等级A。'))
d.set_span(BYZ, 1, start_precision='exact', end_precision='exact', certainty='certain', source=W_EMP,
           note_en=TAG[0] + ('The Eastern Roman Empire, from the division of 395 (Arcadius); before then it is part of the Roman Empire (P00142), so the conventional start '
                             'at the dedication of Constantinople (330) is not used. D2 a: after the Fourth Crusade took Constantinople (April 1204; the Latin Empire, P00559) '
                             'the empire continued at Nicaea under Theodore I Laskaris, son-in-law of Alexios III, crowned by the patriarch in 1208, until Michael VIII '
                             'recovered the capital (1261): one span, with the Nicaean years a phase. Tributary vassal of the Ottomans 1373–1403 and 1424–1453 (D6 a). '
                             'Ends with Mehmed II\'s capture of Constantinople (29 May 1453); the Despotate of the Morea (to 1460) and Trebizond (to 1461) are treated in B15. Evidence tier A.'),
           note_zh=TAG[1] + ('东罗马帝国，自395年分治（阿卡狄乌斯）起算；此前属罗马帝国（P00142），故不用330年君士坦丁堡落成之惯用起点。D2 a：第四次十字军攻陷君士坦丁堡（1204年4月；拉丁帝国，P00559）后，'
                             '帝国以阿莱克修斯三世之婿狄奥多尔一世·拉斯卡里斯为首延续于尼西亚，1208年由牧首加冕，至米海尔八世收复都城（1261年）：一个时段，尼西亚时期为阶段。'
                             '1373—1403年与1424—1453年为奥斯曼之纳贡附庸（D6 a）。终于穆罕默德二世攻取君士坦丁堡（1453年5月29日）；摩里亚专制国（至1460年）与特拉布宗（至1461年）见B15。证据等级A。'))

# ------------------------------------------------------------------ 2. re-phasing (§1a; Ph2 b at the ruling houses as enwiki's list groups them, Ph3 where a period needs breaking)
ANCHOR_LONG = ('rubric anchor no. 20, kept with its period and grades (S195 rule, D5 a); the Flavian (69) and Nerva–Antonine (96) accessions fall inside it',
               '评分锚定第20号，保留其时期与等级（S195规则，D5 a）；弗拉维王朝（69年）与涅尔瓦—安敦尼王朝（96年）之即位均在其内')
PH_REM = d.rephase(REM, [
    P(-27, 180, 'Principate and Pax Romana', '元首制与罗马治世',
      'From the settlement of 27 BCE: Augustus\' principate, the Julio-Claudians, the civil war of 68–69, the Flavians and the Nerva–Antonine emperors, Trajan\'s conquests of Dacia and Mesopotamia, Hadrian\'s frontiers, until the death of Marcus Aurelius (180).',
      '自前27年之安排起：奥古斯都之元首制、尤利乌斯—克劳狄王朝、68—69年内战、弗拉维王朝与涅尔瓦—安敦尼诸帝，图拉真征服达契亚与美索不达米亚，哈德良之边墙，至马可·奥勒留卒（180年）止。',
      long_=ANCHOR_LONG),
    P(180, 193, 'Commodus and the Year of the Five Emperors', '康茂德与五帝之年',
      'From the death of Marcus Aurelius (180): Commodus\' sole reign and murder (192), Pertinax and Didius Julianus, until Septimius Severus took Rome (193).',
      '自马可·奥勒留卒（180年）起：康茂德独治及遇刺（192年），佩蒂纳克斯与狄迪乌斯·尤利安努斯，至塞普蒂米乌斯·塞维鲁取罗马（193年）止。'),
    P(193, 235, 'Severan dynasty', '塞维鲁王朝',
      'From Septimius Severus\' accession (193): the wars with Niger and Albinus, the province of Mesopotamia, the Constitutio Antoniniana (212), Macrinus and the Syrian Severans, until the murder of Severus Alexander (235).',
      '自塞普蒂米乌斯·塞维鲁即位（193年）起：与尼格尔及阿尔比努斯之战，设美索不达米亚行省，《安东尼努斯敕令》（212年），马克里努斯与叙利亚系塞维鲁诸帝，至亚历山大·塞维鲁遇害（235年）止。'),
    P(235, 260, 'From Maximinus Thrax to Valerian', '自色雷斯人马克西米努斯至瓦勒良',
      'From Maximinus Thrax\'s accession (235): the soldier emperors of the crisis of the third century, the Gothic and Persian wars, Decius\' persecution, plague, until Valerian\'s capture by Shapur I at Edessa (260).',
      '自色雷斯人马克西米努斯即位（235年）起：三世纪危机中之军人皇帝，哥特与波斯之战，德西乌斯之迫害，瘟疫，至瓦勒良于埃德萨为沙普尔一世所俘（260年）止。'),
    P(260, 274, 'Gallic and Palmyrene secessions', '高卢与帕尔米拉之分立',
      'From Valerian\'s capture (260): Gallienus\' sole reign while Postumus\' Gallic Empire kept the Roman name and order in the West (S217 R3 a) and Palmyra broke away in the East, Claudius II\'s Gothic victory, until Aurelian took Palmyra and won back Gaul at Châlons (274).',
      '自瓦勒良被俘（260年）起：伽利埃努斯独治，波斯杜穆斯之高卢帝国于西部保留罗马名号与制度（S217 R3 a），帕尔米拉于东部分立，克劳狄乌斯二世大败哥特人，至奥勒良取帕尔米拉并于沙隆收复高卢（274年）止。'),
    P(274, 284, 'From the reunification to Diocletian', '自重新统一至戴克里先',
      'From the Battle of Châlons (274): Aurelian\'s walls and coinage reform, Tacitus, Probus and the Carians, until Diocletian\'s accession (284).',
      '自沙隆之役（274年）起：奥勒良之城墙与币制改革，塔西图斯、普罗布斯与卡鲁斯父子，至戴克里先即位（284年）止。'),
    P(284, 305, 'Diocletian and the Tetrarchy', '戴克里先与四帝共治',
      'From Diocletian\'s accession (284): Maximian as co-Augustus (286), the Tetrarchy (293), the new provinces, dioceses and taxes, Carausius and Allectus in Britain (286–296), the Great Persecution, until the abdication of the Augusti (305).',
      '自戴克里先即位（284年）起：马克西米安为共治奥古斯都（286年），四帝共治（293年），新行省、管区与税制，卡劳修斯与阿勒克图斯据不列颠（286—296年），大迫害，至两奥古斯都退位（305年）止。'),
    P(305, 324, 'Civil wars of the Tetrarchy', '四帝共治之内战',
      'From the abdication of Diocletian and Maximian (305): the rival Augusti, Constantine\'s victory at the Milvian Bridge (312), the Edict of Milan (313), until Constantine defeated Licinius at Chrysopolis (324).',
      '自戴克里先与马克西米安退位（305年）起：诸奥古斯都相争，君士坦丁于米尔维安桥获胜（312年），《米兰敕令》（313年），至君士坦丁于克里索波利斯击败李锡尼（324年）止。'),
    P(324, 364, 'Constantinian dynasty', '君士坦丁王朝',
      'From Constantine\'s victory at Chrysopolis (324): the Council of Nicaea (325), Constantinople as the new capital (330), the solidus, his sons\' division of the empire, Magnentius, Julian\'s pagan reaction and Persian war, until the death of Jovian (364).',
      '自君士坦丁于克里索波利斯获胜（324年）起：尼西亚公会议（325年），以君士坦丁堡为新都（330年），苏勒德斯金币，诸子分治帝国，马格嫩提乌斯，尤利安之复兴异教与波斯之战，至约维安卒（364年）止。'),
    P(364, 379, 'Valentinian I and Valens', '瓦伦提尼安一世与瓦伦斯',
      'From Valentinian I\'s election (364): the division of the empire with his brother Valens, Procopius\' revolt, the Gothic crossing of the Danube, until Valens\' death at Adrianople (378) and the appointment of Theodosius (379).',
      '自瓦伦提尼安一世被推举（364年）起：与其弟瓦伦斯分治帝国，普罗科皮乌斯叛乱，哥特人渡多瑙河，至瓦伦斯死于阿德里安堡（378年）与狄奥多西获任命（379年）止。'),
    P(379, 395, 'Theodosius I', '狄奥多西一世',
      'From Theodosius\' appointment by Gratian (379): the Gothic treaty (382), Nicene Christianity as the state religion (380), Magnus Maximus and Eugenius defeated at the Frigidus (394), until his death (395).',
      '自狄奥多西获格拉提安任命（379年）起：与哥特人之和约（382年），以尼西亚基督教为国教（380年），于冷河击败马格努斯·马格西穆斯与尤根尼乌斯（394年），至其卒（395年）止。')],
    source=W_EMP)
assert PH_REM[0] == 'P00142-01', PH_REM

PH_WRE = d.rephase(WRE, [
    P(395, 425, 'Honorius to Joannes', '自霍诺留至约翰内斯',
      'From the division of 395: Stilicho\'s regency, the court at Ravenna (402), the Rhine crossing (406), Constantine III, Alaric\'s sack of Rome (410), the settlement of the Visigoths in Aquitaine, Honorius\' death (423) and Joannes\' usurpation, until Valentinian III was installed by the eastern army (425).',
      '自395年分治起：斯提利科摄政，朝廷迁拉韦纳（402年），蛮族渡莱茵河（406年），君士坦丁三世，阿拉里克洗劫罗马（410年），西哥特人定居阿基坦，霍诺留卒（423年）与约翰内斯篡位，至东部军队扶立瓦伦提尼安三世（425年）止。'),
    P(425, 455, 'Valentinian III and Aetius', '瓦伦提尼安三世与埃提乌斯',
      'From Valentinian III\'s accession (425): his reign under Galla Placidia and then Aetius, the Vandal conquest of Africa (439), Attila stopped at the Catalaunian Plains (451), until Valentinian\'s murder (455).',
      '自瓦伦提尼安三世即位（425年）起：先后由加拉·普拉西提阿与埃提乌斯辅政，汪达尔人征服阿非利加（439年），于卡塔隆平原阻阿提拉（451年），至瓦伦提尼安遇刺（455年）止。'),
    P(455, 476, 'The last western emperors', '最后的西部皇帝',
      'From Petronius Maximus\' accession and the Vandal sack of Rome (455): emperors raised and deposed by Ricimer, Majorian\'s and Leo I\'s failed expeditions against the Vandals (461, 468), Nepos and Orestes, until Odoacer deposed Romulus Augustulus (476).',
      '自佩特罗尼乌斯·马克西穆斯即位与汪达尔人洗劫罗马（455年）起：里西梅尔所立所废之诸帝，马约里安与利奥一世对汪达尔人之远征失败（461、468年），尼波斯与俄瑞斯忒斯，至奥多亚克废罗慕路斯·奥古斯图卢斯（476年）止。'),
    P(476, 480, 'Julius Nepos at Salona', '尤利乌斯·尼波斯在萨罗纳',
      'From the deposition of Romulus Augustulus (476): Nepos, recognised by Zeno and named on Odoacer\'s coins, ruled Dalmatia from Salona, until his murder by his officers (9 May 480).',
      '自罗慕路斯·奥古斯图卢斯被废（476年）起：尼波斯为芝诺所承认、名见奥多亚克之钱币，自萨罗纳统治达尔马提亚，至为部将所杀（480年5月9日）止。',
      short=('the final remainder after the loss of Italy (Ph2 d–e, D3 a)', '失去意大利后之末段残余（Ph2 d—e，D3 a）'))],
    source=W_EMP + ';' + DIR_NEP + ';' + EBS_DAL)

PH_BYZ = d.rephase(BYZ, [
    P(395, 457, 'Theodosian emperors in the East', '东部之狄奥多西王朝诸帝',
      'From the division of 395: Arcadius and Theodosius II, the Theodosian Walls (413) and Code (438), the Hunnic wars and tribute, Marcian and the Council of Chalcedon (451), until Marcian\'s death (457).',
      '自395年分治起：阿卡狄乌斯与狄奥多西二世，狄奥多西城墙（413年）与法典（438年），匈人之战与贡金，马尔西安与迦克墩公会议（451年），至马尔西安卒（457年）止。'),
    P(457, 518, 'Leonid dynasty', '利奥王朝',
      'From Leo I\'s accession (457): Aspar\'s fall, the failed Vandal expedition (468), Zeno and Basiliscus, the Isaurian war, Anastasius I\'s fiscal reforms and the Long Walls, until his death (518).',
      '自利奥一世即位（457年）起：阿斯帕尔之倒台，远征汪达尔失败（468年），芝诺与巴西利斯库斯，伊苏里亚战争，阿纳斯塔西乌斯一世之财政改革与长城，至其卒（518年）止。'),
    P(518, 565, 'Justin I and Justinian I', '查士丁一世与查士丁尼一世',
      'From Justin I\'s accession (518): Justinian\'s code of Roman law, the Nika riots and Hagia Sophia (532–537), the reconquest of Africa, Italy and southern Spain, the plague (541), the Persian wars, until Justinian\'s death (565).',
      '自查士丁一世即位（518年）起：查士丁尼之罗马法典，尼卡暴动与圣索菲亚大教堂（532—537年），收复阿非利加、意大利与西班牙南部，大瘟疫（541年），对波斯之战，至查士丁尼卒（565年）止。'),
    P(565, 610, 'Justin II to Phocas', '自查士丁二世至福卡斯',
      'From Justin II\'s accession (565): the Lombard invasion of Italy (568), the Avar and Slav wars in the Balkans, Maurice\'s exarchates and Persian peace (591), Phocas\' coup (602) and the Persian war, until Heraclius took Constantinople (610).',
      '自查士丁二世即位（565年）起：伦巴第人入侵意大利（568年），巴尔干之阿瓦尔与斯拉夫战争，莫里斯之总督区与对波斯之和约（591年），福卡斯政变（602年）与波斯战争，至希拉克略取君士坦丁堡（610年）止。'),
    P(610, 695, 'Heraclian dynasty', '希拉克略王朝',
      'From Heraclius\' accession (610): the Persian conquest of the East and its recovery (628), the Arab conquests of Syria and Egypt (636–642), Greek as the language of government, the themes, the Arab siege of Constantinople (674–678), until Justinian II\'s deposition (695).',
      '自希拉克略即位（610年）起：波斯征服东方及其收复（628年），阿拉伯人征服叙利亚与埃及（636—642年），以希腊语为政府语言，军区制，阿拉伯人围攻君士坦丁堡（674—678年），至查士丁尼二世被废（695年）止。'),
    P(695, 717, 'Twenty Years\' Anarchy', '二十年动乱期',
      'From Leontius\' coup (695): seven emperors in twenty-two years, the loss of Carthage (698), Justinian II\'s return (705), until Leo III took the throne (717).',
      '自利昂提乌斯政变（695年）起：二十二年间七帝更替，迦太基失陷（698年），查士丁尼二世复位（705年），至利奥三世登基（717年）止。'),
    P(717, 802, 'Isaurian dynasty', '伊苏里亚王朝',
      'From Leo III\'s accession (717): the defeat of the Arab siege (717–718), the Ecloga, Iconoclasm (from 726/730), Constantine V\'s Bulgar wars, the loss of Ravenna (751), Irene and the Second Council of Nicaea (787), until Irene\'s deposition (802).',
      '自利奥三世即位（717年）起：击退阿拉伯人之围（717—718年），《法律选编》，圣像破坏运动（726/730年起），君士坦丁五世之保加尔战争，失拉韦纳（751年），伊琳娜与第二次尼西亚公会议（787年），至伊琳娜被废（802年）止。'),
    P(802, 820, 'Nikephoros I to Leo V', '自尼基弗鲁斯一世至利奥五世',
      'From Nikephoros I\'s coup (802): his fiscal reforms, the defeat by Krum at Pliska (811), Michael I, Leo V and the second Iconoclasm (815), until Leo V\'s murder (820).',
      '自尼基弗鲁斯一世政变（802年）起：其财政改革，于普利斯卡为克鲁姆所败（811年），米海尔一世，利奥五世与第二次圣像破坏运动（815年），至利奥五世遇害（820年）止。'),
    P(820, 867, 'Amorian dynasty', '阿莫里亚王朝',
      'From Michael II\'s accession (820): Thomas the Slav\'s revolt, the loss of Crete and the beginning of the Arab conquest of Sicily, Theophilos, the restoration of the icons (843), Photios and the mission to the Slavs, until Michael III\'s murder (867).',
      '自米海尔二世即位（820年）起：斯拉夫人托马斯之叛乱，失克里特与阿拉伯人开始征服西西里，狄奥菲洛斯，恢复圣像（843年），佛提乌与向斯拉夫人之传教，至米海尔三世遇害（867年）止。'),
    P(867, 963, 'Basil I to Romanos II', '自巴西尔一世至罗曼努斯二世',
      'From Basil I\'s accession (867): the Macedonian dynasty, the Basilika, the Bulgarian wars of Symeon, the regency of Romanos I Lekapenos (920–944), Constantine VII\'s scholarship, the recovery of Crete (961), until Romanos II\'s death (963).',
      '自巴西尔一世即位（867年）起：马其顿王朝，《帝国法典》，西美昂之保加利亚战争，罗曼努斯一世·莱卡佩努斯执政（920—944年），君士坦丁七世之学术，收复克里特（961年），至罗曼努斯二世卒（963年）止。'),
    P(963, 1025, 'Nikephoros II to Basil II', '自尼基弗鲁斯二世至巴西尔二世',
      'From Nikephoros II Phokas\' accession (963): the reconquest of Cilicia and Antioch, John I Tzimiskes\' Rus\' war, Basil II\'s civil wars, the conversion of the Rus\' and the annexation of Bulgaria (1018), until Basil II\'s death (1025).',
      '自尼基弗鲁斯二世·福卡斯即位（963年）起：收复奇里乞亚与安条克，约翰一世·齐米斯基斯之罗斯战争，巴西尔二世之内战，罗斯皈依与吞并保加利亚（1018年），至巴西尔二世卒（1025年）止。'),
    P(1025, 1059, 'Later Macedonian rulers', '马其顿王朝后期诸帝',
      'From Basil II\'s death (1025): Constantine VIII, Zoe\'s husbands, the empresses Zoe and Theodora, the annexation of Ani (1045), the schism with Rome (1054), Michael VI and Isaac I Komnenos, until Isaac\'s abdication (1059).',
      '自巴西尔二世卒（1025年）起：君士坦丁八世，佐伊之诸夫，女皇佐伊与狄奥多拉，吞并阿尼（1045年），与罗马之分裂（1054年），米海尔六世与伊萨克一世·科穆宁，至伊萨克退位（1059年）止。'),
    P(1059, 1081, 'Doukas dynasty', '杜卡斯王朝',
      'From Constantine X Doukas\' accession (1059): the Norman conquest of Byzantine Italy (Bari, 1071), Romanos IV\'s defeat at Manzikert (1071), the Turkish occupation of Anatolia, Michael VII and Nikephoros III, until Alexios Komnenos took Constantinople (1081).',
      '自君士坦丁十世·杜卡斯即位（1059年）起：诺曼人征服拜占庭意大利（巴里，1071年），罗曼努斯四世败于曼齐刻尔特（1071年），突厥人占据安纳托利亚，米海尔七世与尼基弗鲁斯三世，至阿莱克修斯·科穆宁取君士坦丁堡（1081年）止。'),
    P(1081, 1185, 'Komnenian restoration', '科穆宁中兴',
      'From Alexios I\'s accession (1081): the Norman and Pecheneg wars, the First Crusade and the recovery of western Anatolia, John II and Manuel I, Venice\'s privileges, Myriokephalon (1176), until Andronikos I\'s overthrow (1185).',
      '自阿莱克修斯一世即位（1081年）起：对诺曼人与佩切涅格人之战，第一次十字军与收复安纳托利亚西部，约翰二世与曼努埃尔一世，威尼斯之特权，密列奥塞法隆之役（1176年），至安德洛尼卡一世被推翻（1185年）止。'),
    P(1185, 1204, 'Angelos dynasty', '安格洛斯王朝',
      'From Isaac II Angelos\' accession (1185): the Bulgarian revolt (1185), the loss of Cyprus, Alexios III, the Fourth Crusade and Alexios IV, until the sack of Constantinople (1204).',
      '自伊萨克二世·安格洛斯即位（1185年）起：保加利亚人起义（1185年），失塞浦路斯，阿莱克修斯三世，第四次十字军与阿莱克修斯四世，至君士坦丁堡被劫（1204年）止。'),
    P(1204, 1261, 'Empire of Nicaea', '尼西亚帝国',
      'From the fall of Constantinople to the Fourth Crusade (1204): the empire at Nicaea under the Laskarids, Theodore I\'s coronation (1208), John III Vatatzes\' conquests in Thrace and Macedonia, Michael VIII\'s co-reign (1259), until the recovery of Constantinople (1261).',
      '自君士坦丁堡陷于第四次十字军（1204年）起：拉斯卡里斯家族治下之尼西亚帝国，狄奥多尔一世加冕（1208年），约翰三世·瓦塔泽斯征服色雷斯与马其顿，米海尔八世共治（1259年），至收复君士坦丁堡（1261年）止。'),
    P(1261, 1341, 'Michael VIII to Andronikos III', '自米海尔八世至安德洛尼卡三世',
      'From the recovery of Constantinople (1261): the Union of Lyon (1274), the Sicilian Vespers, the Catalan Company, the loss of Anatolia to the Turks, the civil war of the two Andronikoi (1321–1328), until Andronikos III\'s death (1341).',
      '自收复君士坦丁堡（1261年）起：里昂合一（1274年），西西里晚祷，加泰罗尼亚兵团，安纳托利亚失于突厥人，两安德洛尼卡之战（1321—1328年），至安德洛尼卡三世卒（1341年）止。'),
    P(1341, 1373, 'From the civil war of 1341', '自1341年内战起',
      'From Andronikos III\'s death (1341): the civil war of John VI Kantakouzenos and the regency (1341–1347), the Zealots of Thessalonica, the Black Death, the Ottoman capture of Gallipoli (1354), John V\'s journeys to the West, until his vassalage to Murad I (1373).',
      '自安德洛尼卡三世卒（1341年）起：约翰六世·坎塔库泽努斯与摄政之内战（1341—1347年），塞萨洛尼基之奋锐党，黑死病，奥斯曼人取加里波利（1354年），约翰五世西行求援，至其臣服穆拉德一世（1373年）止。'),
    P(1373, 1403, 'Ottoman vassalage', '奥斯曼附庸时期',
      'From John V\'s vassalage to Murad I (1373): tribute and military service, the civil war with Andronikos IV and John VII, Bayezid I\'s siege of Constantinople (1394–1402), until the Treaty of Gallipoli after Ankara (1403).',
      '自约翰五世臣服穆拉德一世（1373年）起：纳贡与从征，与安德洛尼卡四世及约翰七世之内战，巴耶济德一世围君士坦丁堡（1394—1402年），至安卡拉之役后之加里波利条约（1403年）止。'),
    P(1403, 1424, 'From the Treaty of Gallipoli', '自加里波利条约起',
      'From the Treaty of Gallipoli (1403): freedom from tribute, Thessalonica regained, Manuel II\'s Hexamilion (1415), the Ottoman civil war and Murad II\'s siege of Constantinople (1422), until the tribute treaty of 1424.',
      '自加里波利条约（1403年）起：免于纳贡，收复塞萨洛尼基，曼努埃尔二世修筑六里长墙（1415年），奥斯曼内战与穆拉德二世围君士坦丁堡（1422年），至1424年纳贡条约止。'),
    P(1424, 1453, 'From the tribute treaty of 1424', '自1424年纳贡条约起',
      'From the treaty of 1424: tribute to Murad II, the loss of Thessalonica (1430), the Morea united under the despots, the Union of Florence (1439), until Mehmed II took Constantinople (1453).',
      '自1424年条约起：向穆拉德二世纳贡，失塞萨洛尼基（1430年），摩里亚归诸专制君主统一，佛罗伦萨合一（1439年），至穆罕默德二世攻取君士坦丁堡（1453年）止。')],
    source=W_EMP + ';' + NEC_VAS)

# ------------------------------------------------------------------ 3. RULERS: every legacy row against enwiki "List of Roman emperors" (a source on every row)
# Table generated from the list's wikitext (192 entries) and enwiki "Gallic Empire" / "Carausian revolt"; fields: legacy ruler_id or None, polity, role, title,
# name_en, name_zh, alt_name_en, alt_name_zh, start, end, start_precision, end_precision, certainty, note_en, note_zh.
ROWS = [
    ('R003037', 'P00142', 'monarch', 'title.emperor', 'Augustus', '奥古斯都', '', '', -27, 14, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 16 January 27 BC – 19 August AD 14', '英文维基“罗马皇帝列表”：前27年1月16日—14年8月19日'),
    ('R003038', 'P00142', 'monarch', 'title.emperor', 'Tiberius', '提比略', '', '', 14, 37, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 17 September 14 – 16 March 37', '英文维基“罗马皇帝列表”：14年9月17日—37年3月16日'),
    ('R003039', 'P00142', 'monarch', 'title.emperor', 'Caligula', '卡利古拉', '', '', 37, 41, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 18 March 37 – 24 January 41', '英文维基“罗马皇帝列表”：37年3月18日—41年1月24日'),
    ('R003040', 'P00142', 'monarch', 'title.emperor', 'Claudius', '克劳狄乌斯', '', '', 41, 54, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 24 January 41 – 13 October 54', '英文维基“罗马皇帝列表”：41年1月24日—54年10月13日'),
    ('R003041', 'P00142', 'monarch', 'title.emperor', 'Nero', '尼禄', '', '', 54, 68, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 13 October 54 – 9 June 68', '英文维基“罗马皇帝列表”：54年10月13日—68年6月9日'),
    ('R003042', 'P00142', 'monarch', 'title.emperor', 'Galba', '加尔巴', '', '', 68, 69, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 8 June 68 – 15 January 69', '英文维基“罗马皇帝列表”：68年6月8日—69年1月15日'),
    ('R003043', 'P00142', 'monarch', 'title.emperor', 'Otho', '奥托', '', '', 69, 69, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 15 January – 16 April 69', '英文维基“罗马皇帝列表”：69年1月15日—69年4月16日'),
    ('R003044', 'P00142', 'monarch', 'title.emperor', 'Vitellius', '维特里乌斯', '', '', 69, 69, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 19 April – 20 December 69', '英文维基“罗马皇帝列表”：69年4月19日—69年12月20日'),
    ('R003045', 'P00142', 'monarch', 'title.emperor', 'Vespasian', '韦斯巴芗', '', '', 69, 79, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 1 July 69 – 23 June 79', '英文维基“罗马皇帝列表”：69年7月1日—79年6月23日'),
    ('R003046', 'P00142', 'monarch', 'title.emperor', 'Titus', '提图斯', '', '', 79, 81, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 24 June 79 – 13 September 81', '英文维基“罗马皇帝列表”：79年6月24日—81年9月13日'),
    ('R003047', 'P00142', 'monarch', 'title.emperor', 'Domitian', '图密善', '', '', 81, 96, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 14 September 81 – 18 September 96', '英文维基“罗马皇帝列表”：81年9月14日—96年9月18日'),
    ('R003048', 'P00142', 'monarch', 'title.emperor', 'Nerva', '涅尔瓦', '', '', 96, 98, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 18 September 96 – 27 January 98', '英文维基“罗马皇帝列表”：96年9月18日—98年1月27日'),
    ('R003049', 'P00142', 'monarch', 'title.emperor', 'Trajan', '图拉真', '', '', 98, 117, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 28 January 98 – 9 August 117', '英文维基“罗马皇帝列表”：98年1月28日—117年8月9日'),
    ('R003050', 'P00142', 'monarch', 'title.emperor', 'Hadrian', '哈德良', '', '', 117, 138, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 11 August 117 – 10 July 138', '英文维基“罗马皇帝列表”：117年8月11日—138年7月10日'),
    ('R003051', 'P00142', 'monarch', 'title.emperor', 'Antoninus Pius', '安东尼·庇护', '', '', 138, 161, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 10 July 138 – 7 March 161', '英文维基“罗马皇帝列表”：138年7月10日—161年3月7日'),
    ('R003052', 'P00142', 'monarch', 'title.emperor', 'Lucius Verus', '卢修斯·维鲁斯', '', '', 161, 169, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 7 March 161 – January/February 169; first time two emperors shared power', '英文维基“罗马皇帝列表”：161年3月7日—169年1/2月；首次二帝共治'),
    ('R003053', 'P00142', 'monarch', 'title.emperor', 'Marcus Aurelius', '马可·奥勒留', '', '', 161, 180, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 7 March 161 – 17 March 180', '英文维基“罗马皇帝列表”：161年3月7日—180年3月17日'),
    ('R003054', 'P00142', 'monarch', 'title.emperor', 'Commodus', '康茂德', '', '', 180, 192, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 17 March 180 – 31 December 192', '英文维基“罗马皇帝列表”：180年3月17日—192年12月31日'),
    ('R003055', 'P00142', 'monarch', 'title.emperor', 'Pertinax', '佩蒂纳克斯', '', '', 193, 193, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 1 January – 28 March 193', '英文维基“罗马皇帝列表”：193年1月1日—193年3月28日'),
    ('R003056', 'P00142', 'monarch', 'title.emperor', 'Didius Julianus', '尤利阿努斯', '', '', 193, 193, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 28 March – 1 June 193', '英文维基“罗马皇帝列表”：193年3月28日—193年6月1日'),
    ('R003057', 'P00142', 'monarch', 'title.emperor', 'Septimius Severus', '塞普蒂米乌斯·塞维鲁', '', '', 193, 211, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 9 April 193 – 4 February 211', '英文维基“罗马皇帝列表”：193年4月9日—211年2月4日'),
    ('R003058', 'P00142', 'monarch', 'title.emperor', 'Geta', '盖塔', '', '', 211, 211, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 4 February – 26 December 211; co-emperor from 209; joint heir with Caracalla, murdered by him', '英文维基“罗马皇帝列表”：211年2月4日—211年12月26日；209年起为共治皇帝；与卡拉卡拉共同继位，为其所杀'),
    ('R003059', 'P00142', 'monarch', 'title.emperor', 'Caracalla', '卡拉卡拉', '', '', 211, 217, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 4 February 211 – 8 April 217', '英文维基“罗马皇帝列表”：211年2月4日—217年4月8日'),
    ('R003060', 'P00142', 'monarch', 'title.emperor', 'Macrinus', '马克里努斯', '', '', 217, 218, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 11 April 217 – 8 June 218', '英文维基“罗马皇帝列表”：217年4月11日—218年6月8日'),
    (None, 'P00142', 'monarch', 'title.emperor', 'Diadumenian', '迪亚杜门尼安', '', '', 218, 218, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": Late May – June 218; junior co-emperor of varying ascribed status (§)', '英文维基“罗马皇帝列表”：218年5月下旬—218年6月；共治小皇帝，地位说法不一（§）'),
    ('R003061', 'P00142', 'monarch', 'title.emperor', 'Elagabalus', '埃拉伽巴路斯', '', '', 218, 222, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 16 May 218 – 13 March 222', '英文维基“罗马皇帝列表”：218年5月16日—222年3月13日'),
    ('R003062', 'P00142', 'monarch', 'title.emperor', 'Severus Alexander', '亚历山大·塞维鲁', '', '', 222, 235, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 14 March 222 – March 235', '英文维基“罗马皇帝列表”：222年3月14日—235年3月'),
    ('R003063', 'P00142', 'monarch', 'title.emperor', 'Maximinus I', '马克西米努斯一世', '', '', 235, 238, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. March 235 – c. June 238', '英文维基“罗马皇帝列表”：约235年3月—约238年6月'),
    ('R003064', 'P00142', 'monarch', 'title.emperor', 'Gordian I', '戈尔迪安一世', '', '', 238, 238, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. April – c. May 238', '英文维基“罗马皇帝列表”：约238年4月—约238年5月'),
    ('R003065', 'P00142', 'monarch', 'title.emperor', 'Gordian II', '戈尔迪安二世', '', '', 238, 238, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. April – c. May 238', '英文维基“罗马皇帝列表”：约238年4月—约238年5月'),
    ('R003066', 'P00142', 'monarch', 'title.emperor', 'Pupienus', '普皮埃努斯', '', '', 238, 238, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. May – c. August 238', '英文维基“罗马皇帝列表”：约238年5月—约238年8月'),
    ('R003067', 'P00142', 'monarch', 'title.emperor', 'Balbinus', '巴尔比努斯', '', '', 238, 238, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. May – c. August 238', '英文维基“罗马皇帝列表”：约238年5月—约238年8月'),
    ('R003068', 'P00142', 'monarch', 'title.emperor', 'Gordian III', '戈尔迪安三世', '', '', 238, 244, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. August 238 – c. February 244', '英文维基“罗马皇帝列表”：约238年8月—约244年2月'),
    ('R003069', 'P00142', 'monarch', 'title.emperor', 'Philip I', '菲利普一世', '', '', 244, 249, 'circa', 'exact', 'probable', 'enwiki "List of Roman emperors": c. February 244 – September/October 249', '英文维基“罗马皇帝列表”：约244年2月—249年9/10月'),
    (None, 'P00142', 'monarch', 'title.emperor', 'Philip II', '菲利普二世', '', '', 247, 249, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": July/August 247 – September/October 249; junior co-emperor of varying ascribed status (§)', '英文维基“罗马皇帝列表”：247年7/8月—249年9/10月；共治小皇帝，地位说法不一（§）'),
    ('R003070', 'P00142', 'monarch', 'title.emperor', 'Decius', '德西乌斯', '', '', 249, 251, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": September/October 249 – June 251', '英文维基“罗马皇帝列表”：249年9/10月—251年6月'),
    (None, 'P00142', 'monarch', 'title.emperor', 'Herennius Etruscus', '赫伦尼乌斯·伊特鲁斯库斯', '', '', 251, 251, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": May/June – June 251; junior co-emperor of varying ascribed status (§)', '英文维基“罗马皇帝列表”：251年5/6月—251年6月；共治小皇帝，地位说法不一（§）'),
    ('R003072', 'P00142', 'monarch', 'title.emperor', 'Trebonianus Gallus', '特雷博尼阿努斯·加卢斯', '', '', 251, 253, 'exact', 'circa', 'probable', 'enwiki "List of Roman emperors": June 251 – c. August 253', '英文维基“罗马皇帝列表”：251年6月—约253年8月'),
    ('R003071', 'P00142', 'monarch', 'title.emperor', 'Hostilian', '霍斯提利安', '', '', 251, 251, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. June – c. July 251; junior co-emperor of varying ascribed status (§)', '英文维基“罗马皇帝列表”：约251年6月—约251年7月；共治小皇帝，地位说法不一（§）'),
    ('R003073', 'P00142', 'monarch', 'title.emperor', 'Volusianus', '沃卢西安努斯', '', '', 251, 253, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. August 251 – c. August 253; junior co-emperor of varying ascribed status (§)', '英文维基“罗马皇帝列表”：约251年8月—约253年8月；共治小皇帝，地位说法不一（§）'),
    ('R003074', 'P00142', 'monarch', 'title.emperor', 'Aemilianus', '埃米利安努斯', '', '', 253, 253, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. July – c. September 253', '英文维基“罗马皇帝列表”：约253年7月—约253年9月'),
    (None, 'P00142', 'rival_claimant', 'title.emperor', 'Silbannacus', '西尔班那库斯', '', '', 253, 253, 'circa', 'exact', 'disputed', 'enwiki "List of Roman emperors": c. September/October 253 (?); of ambiguous legitimacy (#), entered as a rival claimant', '英文维基“罗马皇帝列表”：约253年9/10月（？）；合法性存疑（#），作为争位者录入'),
    ('R003075', 'P00142', 'monarch', 'title.emperor', 'Valerian', '瓦勒良', '', '', 253, 260, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. September 253 – c. June 260', '英文维基“罗马皇帝列表”：约253年9月—约260年6月'),
    ('R003076', 'P00142', 'monarch', 'title.emperor', 'Gallienus', '伽利埃努斯', '', '', 253, 268, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. September 253 – c. September 268', '英文维基“罗马皇帝列表”：约253年9月—约268年9月'),
    (None, 'P00142', 'monarch', 'title.emperor', 'Saloninus', '萨洛尼努斯', '', '', 260, 260, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": Autumn 260; junior co-emperor of varying ascribed status (§)', '英文维基“罗马皇帝列表”：260年秋；共治小皇帝，地位说法不一（§）'),
    ('R003077', 'P00142', 'monarch', 'title.emperor', 'Claudius II', '克劳狄乌斯二世', '', '', 268, 270, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. September 268 – c. August 270', '英文维基“罗马皇帝列表”：约268年9月—约270年8月'),
    ('R003078', 'P00142', 'monarch', 'title.emperor', 'Quintillus', '昆提卢斯', '', '', 270, 270, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. August – c. September 270', '英文维基“罗马皇帝列表”：约270年8月—约270年9月'),
    ('R003079', 'P00142', 'monarch', 'title.emperor', 'Aurelian', '奥勒良', '', '', 270, 275, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. August 270 – c. November 275', '英文维基“罗马皇帝列表”：约270年8月—约275年11月'),
    ('R003080', 'P00142', 'monarch', 'title.emperor', 'Tacitus', '塔西图斯', '', '', 275, 276, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. December 275 – c. June 276', '英文维基“罗马皇帝列表”：约275年12月—约276年6月'),
    ('R003081', 'P00142', 'monarch', 'title.emperor', 'Florian', '弗洛里安', '', '', 276, 276, 'circa', 'exact', 'probable', 'enwiki "List of Roman emperors": c. June – September 276', '英文维基“罗马皇帝列表”：约276年6月—276年9月'),
    ('R003082', 'P00142', 'monarch', 'title.emperor', 'Probus', '普罗布斯', '', '', 276, 282, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. June 276 – c. September 282', '英文维基“罗马皇帝列表”：约276年6月—约282年9月'),
    ('R003083', 'P00142', 'monarch', 'title.emperor', 'Carus', '卡鲁斯', '', '', 282, 283, 'circa', 'circa', 'probable', 'enwiki "List of Roman emperors": c. September 282 – c. July/August 283', '英文维基“罗马皇帝列表”：约282年9月—约283年7/8月'),
    ('R003085', 'P00142', 'monarch', 'title.emperor', 'Carinus', '卡里努斯', '', '', 283, 285, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": Spring 283 – August/September 285', '英文维基“罗马皇帝列表”：283年春—285年8/9月'),
    ('R003084', 'P00142', 'monarch', 'title.emperor', 'Numerian', '努梅里安', '', '', 283, 284, 'circa', 'exact', 'probable', 'enwiki "List of Roman emperors": c. July/August 283 – November 284', '英文维基“罗马皇帝列表”：约283年7/8月—284年11月'),
    ('R003086', 'P00142', 'monarch', 'title.emperor', 'Diocletian', '戴克里先', '', '', 284, 305, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 20 November 284 – 1 May 305', '英文维基“罗马皇帝列表”：284年11月20日—305年5月1日'),
    ('R003087', 'P00142', 'monarch', 'title.emperor', 'Maximian', '马克西米安', '', '', 286, 305, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 1 April 286 – 1 May 305', '英文维基“罗马皇帝列表”：286年4月1日—305年5月1日'),
    ('R003089', 'P00142', 'monarch', 'title.emperor', 'Galerius', '伽列里乌斯', '', '', 305, 311, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 1 May 305 – May 311', '英文维基“罗马皇帝列表”：305年5月1日—311年5月'),
    ('R003088', 'P00142', 'monarch', 'title.emperor', 'Constantius I', '君士坦提乌斯一世', '', '', 305, 306, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 1 May 305 – 25 July 306', '英文维基“罗马皇帝列表”：305年5月1日—306年7月25日'),
    ('R003090', 'P00142', 'monarch', 'title.emperor', 'Severus II', '塞维鲁二世', '', '', 306, 307, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": August 306 – March/April 307', '英文维基“罗马皇帝列表”：306年8月—307年3/4月'),
    ('R003091', 'P00142', 'monarch', 'title.emperor', 'Maxentius', '马克森提乌斯', '', '', 306, 312, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 28 October 306 – 28 October 312', '英文维基“罗马皇帝列表”：306年10月28日—312年10月28日'),
    (None, 'P00142', 'monarch', 'title.emperor', 'Maximian', '马克西米安', 'Maximian Herculius', '马克西米安·赫库利乌斯', 306, 308, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": November 306 – 11 November 308; second reign: returned from retirement to support his son Maxentius in Italy', '英文维基“罗马皇帝列表”：306年11月—308年11月11日；第二次在位：复出于意大利辅佐其子马克森提乌斯'),
    ('R003093', 'P00142', 'monarch', 'title.emperor', 'Licinius', '李锡尼', '', '', 308, 324, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 11 November 308 – 19 September 324', '英文维基“罗马皇帝列表”：308年11月11日—324年9月19日'),
    ('R003094', 'P00142', 'monarch', 'title.emperor', 'Maximinus II', '马克西米努斯二世', '', '', 310, 313, 'exact', 'circa', 'probable', 'enwiki "List of Roman emperors": 310 – c. July 313', '英文维基“罗马皇帝列表”：310年—约313年7月'),
    (None, 'P00142', 'monarch', 'title.emperor', 'Valerius Valens', '瓦莱里乌斯·瓦伦斯', '', '', 316, 317, 'exact', 'circa', 'probable', 'enwiki "List of Roman emperors": October 316 – c. January 317; raised by Licinius against Constantine I', '英文维基“罗马皇帝列表”：316年10月—约317年1月；李锡尼为对抗君士坦丁一世所立'),
    (None, 'P00142', 'monarch', 'title.emperor', 'Martinian', '马提尼安努斯', '', '', 324, 324, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": July – 19 September 324; raised by Licinius against Constantine I', '英文维基“罗马皇帝列表”：324年7月—324年9月19日；李锡尼为对抗君士坦丁一世所立'),
    ('R003092', 'P00142', 'monarch', 'title.emperor', 'Constantine I', '君士坦丁一世', '', '', 306, 337, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 25 July 306 – 22 May 337', '英文维基“罗马皇帝列表”：306年7月25日—337年5月22日'),
    ('R003095', 'P00142', 'monarch', 'title.emperor', 'Constantine II', '君士坦丁二世', '', '', 337, 340, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 9 September 337 – April 340', '英文维基“罗马皇帝列表”：337年9月9日—340年4月'),
    ('R003096', 'P00142', 'monarch', 'title.emperor', 'Constans I', '君士坦斯一世', '', '', 337, 350, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 9 September 337 – January 350', '英文维基“罗马皇帝列表”：337年9月9日—350年1月'),
    ('R003097', 'P00142', 'monarch', 'title.emperor', 'Constantius II', '君士坦提乌斯二世', '', '', 337, 361, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 9 September 337 – 3 November 361', '英文维基“罗马皇帝列表”：337年9月9日—361年11月3日'),
    (None, 'P00142', 'rival_claimant', 'title.emperor', 'Magnentius', '马格嫩提乌斯', '', '', 350, 353, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 18 January 350 – 10 August 353; of ambiguous legitimacy (#), entered as a rival claimant', '英文维基“罗马皇帝列表”：350年1月18日—353年8月10日；合法性存疑（#），作为争位者录入'),
    (None, 'P00142', 'rival_claimant', 'title.emperor', 'Nepotianus', '尼波提亚努斯', '', '', 350, 350, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 3 June – 30 June 350; of ambiguous legitimacy (#), entered as a rival claimant', '英文维基“罗马皇帝列表”：350年6月3日—350年6月30日；合法性存疑（#），作为争位者录入'),
    ('R003098', 'P00142', 'monarch', 'title.emperor', 'Julian', '尤利安', '', '', 361, 363, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 3 November 361 – 26 June 363', '英文维基“罗马皇帝列表”：361年11月3日—363年6月26日'),
    ('R003099', 'P00142', 'monarch', 'title.emperor', 'Jovian', '约维安', '', '', 363, 364, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 27 June 363 – 17 February 364', '英文维基“罗马皇帝列表”：363年6月27日—364年2月17日'),
    ('R003100', 'P00142', 'monarch', 'title.emperor', 'Valentinian I', '瓦伦提尼安一世', '', '', 364, 375, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 25/26 February 364 – 17 November 375', '英文维基“罗马皇帝列表”：364年2月25/26日—375年11月17日'),
    ('R003101', 'P00142', 'monarch', 'title.emperor', 'Valens', '瓦伦斯', '', '', 364, 378, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 28 March 364 – 9 August 378', '英文维基“罗马皇帝列表”：364年3月28日—378年8月9日'),
    (None, 'P00142', 'rival_claimant', 'title.emperor', 'Procopius', '普罗科皮乌斯', '', '', 365, 366, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 28 September 365 – 27 May 366; of ambiguous legitimacy (#), entered as a rival claimant', '英文维基“罗马皇帝列表”：365年9月28日—366年5月27日；合法性存疑（#），作为争位者录入'),
    ('R003102', 'P00142', 'monarch', 'title.emperor', 'Gratian', '格拉提安', '', '', 375, 383, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 17 November 375 – 25 August 383; Augustus from 367; his years as junior co-emperor are not counted (the list\'s rule); legacy 367–383 corrected', '英文维基“罗马皇帝列表”：375年11月17日—383年8月25日；367年起为奥古斯都；其为共治小皇帝之年不计（列表之规则）；旧数据367—383已更正'),
    (None, 'P00142', 'monarch', 'title.emperor', 'Magnus Maximus', '马格努斯·马格西穆斯', '', '', 383, 388, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 25 August 383 – 28 August 388; proclaimed in Britain, briefly recognised by Theodosius I; held the West', '英文维基“罗马皇帝列表”：383年8月25日—388年8月28日；于不列颠称帝，曾短暂获狄奥多西一世承认；据西部'),
    ('R003103', 'P00142', 'monarch', 'title.emperor', 'Valentinian II', '瓦伦提尼安二世', '', '', 388, 392, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 28 August 388 – 15 May 392; Augustus from 375; his years as junior co-emperor are not counted (the list\'s rule); legacy 375–392 corrected', '英文维基“罗马皇帝列表”：388年8月28日—392年5月15日；375年起为奥古斯都；其为共治小皇帝之年不计（列表之规则）；旧数据375—392已更正'),
    (None, 'P00142', 'rival_claimant', 'title.emperor', 'Eugenius', '尤根尼乌斯', '', '', 392, 394, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 22 August 392 – 6 September 394; of ambiguous legitimacy (#), entered as a rival claimant', '英文维基“罗马皇帝列表”：392年8月22日—394年9月6日；合法性存疑（#），作为争位者录入'),
    ('R003104', 'P00142', 'monarch', 'title.emperor', 'Theodosius I', '狄奥多西一世', '', '', 379, 395, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 19 January 379 – 17 January 395; appointed by Gratian; last emperor of the whole empire', '英文维基“罗马皇帝列表”：379年1月19日—395年1月17日；格拉提安所立；最后一位统治全帝国之皇帝'),
    ('R003611', 'P00176', 'monarch', 'title.emperor', 'Arcadius', '阿卡狄乌斯', '', '', 395, 408, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 17 January 395 – 1 May 408', '英文维基“罗马皇帝列表”：395年1月17日—408年5月1日'),
    ('R003816', 'P00191', 'monarch', 'title.emperor', 'Honorius', '霍诺留', '', '', 395, 423, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 17 January 395 – 15 August 423', '英文维基“罗马皇帝列表”：395年1月17日—423年8月15日'),
    (None, 'P00191', 'monarch', 'title.emperor', 'Constantine III', '君士坦丁三世', '', '', 407, 411, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 407 – 411; proclaimed by the troops in Britain (407), recognised by Honorius in 409', '英文维基“罗马皇帝列表”：407年—411年；407年为不列颠驻军拥立，409年获霍诺留承认'),
    ('R003612', 'P00176', 'monarch', 'title.emperor', 'Theodosius II', '狄奥多西二世', '', '', 408, 450, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 1 May 408 – 28 July 450', '英文维基“罗马皇帝列表”：408年5月1日—450年7月28日'),
    (None, 'P00191', 'rival_claimant', 'title.emperor', 'Priscus Attalus', '普里斯库斯·阿塔卢斯', '', '', 409, 410, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": late 409 – summer 410; of ambiguous legitimacy (#), entered as a rival claimant', '英文维基“罗马皇帝列表”：409年末—410年夏；合法性存疑（#），作为争位者录入'),
    ('R003817', 'P00191', 'monarch', 'title.emperor', 'Constantius III', '君士坦提乌斯三世', '', '', 421, 421, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 8 February – 2 September 421', '英文维基“罗马皇帝列表”：421年2月8日—421年9月2日'),
    ('R003818', 'P00191', 'rival_claimant', 'title.emperor', 'Joannes', '约翰内斯', '', '', 423, 425, 'exact', 'circa', 'probable', 'enwiki "List of Roman emperors": 20 November 423 – c. May 425; of ambiguous legitimacy (#), entered as a rival claimant', '英文维基“罗马皇帝列表”：423年11月20日—约425年5月；合法性存疑（#），作为争位者录入'),
    ('R003819', 'P00191', 'monarch', 'title.emperor', 'Valentinian III', '瓦伦提尼安三世', '', '', 425, 455, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 23 October 425 – 16 March 455', '英文维基“罗马皇帝列表”：425年10月23日—455年3月16日'),
    ('R003613', 'P00176', 'monarch', 'title.emperor', 'Marcian', '马尔西安', '', '', 450, 457, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 25 August 450 – 27 January 457', '英文维基“罗马皇帝列表”：450年8月25日—457年1月27日'),
    ('R003820', 'P00191', 'monarch', 'title.emperor', 'Petronius Maximus', '马克西穆斯', '', '', 455, 455, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 17 March – 31 May 455', '英文维基“罗马皇帝列表”：455年3月17日—455年5月31日'),
    ('R003821', 'P00191', 'monarch', 'title.emperor', 'Avitus', '阿维图斯', '', '', 455, 456, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 9 July 455 – 17 October 456', '英文维基“罗马皇帝列表”：455年7月9日—456年10月17日'),
    ('R003822', 'P00191', 'monarch', 'title.emperor', 'Majorian', '马约里安', '', '', 457, 461, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 28 December 457 – 2 August 461', '英文维基“罗马皇帝列表”：457年12月28日—461年8月2日'),
    ('R003823', 'P00191', 'monarch', 'title.emperor', 'Libius Severus', '利比乌斯·塞维鲁', '', '', 461, 465, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 19 November 461 – 14 November 465', '英文维基“罗马皇帝列表”：461年11月19日—465年11月14日'),
    ('R003824', 'P00191', 'monarch', 'title.emperor', 'Anthemius', '安提米乌斯', '', '', 467, 472, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 12 April 467 – 11 July 472', '英文维基“罗马皇帝列表”：467年4月12日—472年7月11日'),
    ('R003825', 'P00191', 'monarch', 'title.emperor', 'Olybrius', '奥利布里乌斯', '', '', 472, 472, 'circa', 'exact', 'probable', 'enwiki "List of Roman emperors": c. April – 2 November 472', '英文维基“罗马皇帝列表”：约472年4月—472年11月2日'),
    ('R003826', 'P00191', 'monarch', 'title.emperor', 'Glycerius', '格利凯里乌斯', '', '', 473, 474, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 3/5 March 473 – 24 June 474', '英文维基“罗马皇帝列表”：473年3月3/5日—474年6月24日'),
    ('R003827', 'P00191', 'monarch', 'title.emperor', 'Julius Nepos', '尤利乌斯·内波斯', '', '', 474, 480, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 24 June 474 – 28 August 475 in Italy; 28 August 475 – 9 May 480 in Dalmatia; one continuous tenure (A.2): after Orestes\' coup he ruled Dalmatia from Salona as the recognised western emperor until his murder (D3 a); legacy 474–475 corrected', '英文维基“罗马皇帝列表”：474年6月24日—475年8月28日在意大利；475年8月28日—480年5月9日在达尔马提亚；连续任期（A.2）：俄瑞斯忒斯政变后以受承认之西部皇帝身份自萨洛纳统治达尔马提亚，至遇刺（D3 a）；旧数据474—475已更正'),
    ('R003828', 'P00191', 'monarch', 'title.emperor', 'Romulus Augustulus', '罗慕路斯·奥古斯图卢斯', '', '', 475, 476, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 31 October 475 – 4 September 476; proclaimed by his father Orestes; not recognised in the East; deposed by Odoacer', '英文维基“罗马皇帝列表”：475年10月31日—476年9月4日；其父俄瑞斯忒斯所立；未获东部承认；为奥多亚克所废'),
    ('R003614', 'P00176', 'monarch', 'title.emperor', 'Leo I', '利奥一世', '', '', 457, 474, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 7 February 457 – 18 January 474', '英文维基“罗马皇帝列表”：457年2月7日—474年1月18日'),
    ('R003615', 'P00176', 'monarch', 'title.emperor', 'Leo II', '利奥二世', '', '', 474, 474, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 18 January – November 474', '英文维基“罗马皇帝列表”：474年1月18日—474年11月'),
    ('R003616', 'P00176', 'monarch', 'title.emperor', 'Zeno', '芝诺', '', '', 474, 475, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 29 January 474 – 9 January 475', '英文维基“罗马皇帝列表”：474年1月29日—475年1月9日'),
    ('R003617', 'P00176', 'monarch', 'title.emperor', 'Basiliscus', '巴西利斯库斯', '', '', 475, 476, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 9 January 475 – August 476; proclaimed in opposition to Zeno and held Constantinople', '英文维基“罗马皇帝列表”：475年1月9日—476年8月；对抗芝诺称帝并据君士坦丁堡'),
    ('R003618', 'P00176', 'monarch', 'title.emperor', 'Zeno', '芝诺', '', '', 476, 491, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": August 476 – 9 April 491', '英文维基“罗马皇帝列表”：476年8月—491年4月9日'),
    ('R003619', 'P00176', 'monarch', 'title.emperor', 'Anastasius I', '阿纳斯塔西乌斯一世', '', '', 491, 518, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 11 April 491 – 9 July 518', '英文维基“罗马皇帝列表”：491年4月11日—518年7月9日'),
    ('R003620', 'P00176', 'monarch', 'title.emperor', 'Justin I', '查士丁一世', '', '', 518, 527, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 9/10 July 518 – 1 August 527', '英文维基“罗马皇帝列表”：518年7月9/10日—527年8月1日'),
    ('R003621', 'P00176', 'monarch', 'title.emperor', 'Justinian I', '查士丁尼一世', '', '', 527, 565, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 1 April 527 – 14 November 565', '英文维基“罗马皇帝列表”：527年4月1日—565年11月14日'),
    ('R003622', 'P00176', 'monarch', 'title.emperor', 'Justin II', '查士丁二世', '', '', 565, 578, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 14 November 565 – 5 October 578', '英文维基“罗马皇帝列表”：565年11月14日—578年10月5日'),
    ('R003623', 'P00176', 'monarch', 'title.emperor', 'Tiberius II', '提比留二世', '', '', 578, 582, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 26 September 578 – 14 August 582', '英文维基“罗马皇帝列表”：578年9月26日—582年8月14日'),
    ('R003624', 'P00176', 'monarch', 'title.emperor', 'Maurice', '莫里斯', '', '', 582, 602, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 13 August 582 – 27 November 602', '英文维基“罗马皇帝列表”：582年8月13日—602年11月27日'),
    ('R003625', 'P00176', 'monarch', 'title.emperor', 'Phocas', '福卡斯', '', '', 602, 610, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 23 November 602 – 5 October 610', '英文维基“罗马皇帝列表”：602年11月23日—610年10月5日'),
    ('R003626', 'P00176', 'monarch', 'title.basileus', 'Heraclius', '希拉克略', '', '', 610, 641, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 5 October 610 – 11 February 641', '英文维基“罗马皇帝列表”：610年10月5日—641年2月11日'),
    ('R003627', 'P00176', 'monarch', 'title.basileus', 'Heraclius Constantine', '希拉克略·君士坦丁', '', '', 641, 641, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 11 February – 25 May 641', '英文维基“罗马皇帝列表”：641年2月11日—641年5月25日'),
    ('R003628', 'P00176', 'monarch', 'title.basileus', 'Heraclonas', '希拉克洛纳斯', '', '', 641, 641, 'exact', 'exact', 'probable', 'enwiki "List of Roman emperors": 25 May – 5 November (?) 641', '英文维基“罗马皇帝列表”：641年5月25日—641年11月5日（？）'),
    ('R003629', 'P00176', 'monarch', 'title.basileus', 'Constans II', '君士坦斯二世', '', '', 641, 668, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": September 641 – 15 July 668', '英文维基“罗马皇帝列表”：641年9月—668年7月15日'),
    ('R003630', 'P00176', 'monarch', 'title.basileus', 'Constantine IV', '君士坦丁四世', '', '', 668, 685, 'exact', 'exact', 'probable', 'enwiki "List of Roman emperors": September 668 – 10 July (?) 685', '英文维基“罗马皇帝列表”：668年9月—685年7月10日（？）'),
    ('R003631', 'P00176', 'monarch', 'title.basileus', 'Justinian II', '查士丁尼二世', '', '', 685, 695, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": July 685 – 695', '英文维基“罗马皇帝列表”：685年7月—695年'),
    ('R003632', 'P00176', 'monarch', 'title.basileus', 'Leontius', '利昂提乌斯', '', '', 695, 698, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 695 – 698', '英文维基“罗马皇帝列表”：695年—698年'),
    ('R003633', 'P00176', 'monarch', 'title.basileus', 'Tiberius III', '提比留三世', '', '', 698, 705, 'exact', 'exact', 'probable', 'enwiki "List of Roman emperors": 698 – 21 August (?) 705', '英文维基“罗马皇帝列表”：698年—705年8月21日（？）'),
    ('R003634', 'P00176', 'monarch', 'title.basileus', 'Justinian II', '查士丁尼二世', '', '', 705, 711, 'exact', 'exact', 'probable', 'enwiki "List of Roman emperors": 21 August (?) 705 – 4 November 711', '英文维基“罗马皇帝列表”：705年8月21日（？）—711年11月4日'),
    ('R003635', 'P00176', 'monarch', 'title.basileus', 'Philippicus', '菲利皮库斯', '', '', 711, 713, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 4 November 711 – 3 June 713', '英文维基“罗马皇帝列表”：711年11月4日—713年6月3日'),
    ('R003636', 'P00176', 'monarch', 'title.basileus', 'Anastasius II', '阿纳斯塔西乌斯二世', '', '', 713, 715, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 4 June 713 – fall 715', '英文维基“罗马皇帝列表”：713年6月4日—715年秋'),
    ('R003637', 'P00176', 'monarch', 'title.basileus', 'Theodosius III', '狄奥多西三世', '', '', 715, 717, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": Fall 715 – 25 March 717', '英文维基“罗马皇帝列表”：715年秋—717年3月25日'),
    ('R003638', 'P00176', 'monarch', 'title.basileus', 'Leo III', '利奥三世', '', '', 717, 741, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 25 March 717 – 18 June 741', '英文维基“罗马皇帝列表”：717年3月25日—741年6月18日'),
    ('R003640', 'P00176', 'monarch', 'title.basileus', 'Constantine V', '君士坦丁五世', '', '', 741, 775, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 18 June 741 – 14 September 775', '英文维基“罗马皇帝列表”：741年6月18日—775年9月14日'),
    ('R003639', 'P00176', 'rival_claimant', 'title.basileus', 'Artabasdos', '阿尔塔巴斯多斯', '', '', 741, 743, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": June 741 – 2 November 743; of ambiguous legitimacy (#), entered as a rival claimant; held Constantinople against Constantine V', '英文维基“罗马皇帝列表”：741年6月—743年11月2日；合法性存疑（#），作为争位者录入；据君士坦丁堡对抗君士坦丁五世'),
    ('R003641', 'P00176', 'monarch', 'title.basileus', 'Leo IV', '利奥四世', '', '', 775, 780, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 14 September 775 – 8 September 780', '英文维基“罗马皇帝列表”：775年9月14日—780年9月8日'),
    ('R003642', 'P00176', 'monarch', 'title.basileus', 'Constantine VI', '君士坦丁六世', '', '', 780, 797, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 8 September 780 – 19 August 797', '英文维基“罗马皇帝列表”：780年9月8日—797年8月19日'),
    ('R003643', 'P00176', 'monarch', 'title.basilissa', 'Irene', '伊琳娜', '', '', 797, 802, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 19 August 797 – 31 October 802', '英文维基“罗马皇帝列表”：797年8月19日—802年10月31日'),
    ('R003644', 'P00176', 'monarch', 'title.basileus', 'Nikephoros I', '尼基弗鲁斯一世', '', '', 802, 811, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 31 October 802 – 26 July 811', '英文维基“罗马皇帝列表”：802年10月31日—811年7月26日'),
    ('R003645', 'P00176', 'monarch', 'title.basileus', 'Staurakios', '斯陶拉基奥斯', '', '', 811, 811, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 28 July – 2 October 811', '英文维基“罗马皇帝列表”：811年7月28日—811年10月2日'),
    ('R003646', 'P00176', 'monarch', 'title.basileus', 'Michael I Rangabe', '米海尔一世', '', '', 811, 813, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 2 October 811 – 11 July 813', '英文维基“罗马皇帝列表”：811年10月2日—813年7月11日'),
    ('R003647', 'P00176', 'monarch', 'title.basileus', 'Leo V', '利奥五世', '', '', 813, 820, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 11 July 813 – 25 December 820', '英文维基“罗马皇帝列表”：813年7月11日—820年12月25日'),
    ('R003648', 'P00176', 'monarch', 'title.basileus', 'Michael II', '米海尔二世', '', '', 820, 829, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 25 December 820 – 2 October 829', '英文维基“罗马皇帝列表”：820年12月25日—829年10月2日'),
    ('R003649', 'P00176', 'monarch', 'title.basileus', 'Theophilos', '狄奥菲洛斯', '', '', 829, 842, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 2 October 829 – 20 January 842', '英文维基“罗马皇帝列表”：829年10月2日—842年1月20日'),
    ('R003650', 'P00176', 'monarch', 'title.basileus', 'Michael III', '米海尔三世', '', '', 842, 867, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 20 January 842 – 24 September 867', '英文维基“罗马皇帝列表”：842年1月20日—867年9月24日'),
    ('R003651', 'P00176', 'monarch', 'title.basileus', 'Basil I', '巴西尔一世', '', '', 867, 886, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 24 September 867 – 29 August 886', '英文维基“罗马皇帝列表”：867年9月24日—886年8月29日'),
    ('R003652', 'P00176', 'monarch', 'title.basileus', 'Leo VI', '利奥六世', '', '', 886, 912, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 29 August 886 – 11 May 912', '英文维基“罗马皇帝列表”：886年8月29日—912年5月11日'),
    ('R003653', 'P00176', 'monarch', 'title.basileus', 'Alexander', '亚历山大', '', '', 912, 913, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 11 May 912 – 6 June 913', '英文维基“罗马皇帝列表”：912年5月11日—913年6月6日'),
    ('R003654', 'P00176', 'monarch', 'title.basileus', 'Constantine VII', '君士坦丁七世', '', '', 913, 920, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 6 June 913 – 17 December 920; first reign, under regents; his years as junior emperor under Romanos I (920–944) are not counted; legacy 913–959 corrected', '英文维基“罗马皇帝列表”：913年6月6日—920年12月17日；第一次在位，由摄政辅佐；罗曼努斯一世时期（920—944年）为次帝之年不计；旧数据913—959已更正'),
    ('R003655', 'P00176', 'monarch', 'title.basileus', 'Romanos I Lekapenos', '罗曼努斯一世', '', '', 920, 944, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 17 December 920 – 20 December 944', '英文维基“罗马皇帝列表”：920年12月17日—944年12月20日'),
    (None, 'P00176', 'monarch', 'title.basileus', 'Constantine VII', '君士坦丁七世', '', '', 944, 959, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 20 December 944 – 9 November 959; second reign, as senior emperor after the Lekapenoi', '英文维基“罗马皇帝列表”：944年12月20日—959年11月9日；第二次在位，莱卡佩努斯家族之后为首席皇帝'),
    ('R003656', 'P00176', 'monarch', 'title.basileus', 'Romanos II', '罗曼努斯二世', '', '', 959, 963, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 9 November 959 – 15 March 963', '英文维基“罗马皇帝列表”：959年11月9日—963年3月15日'),
    ('R003657', 'P00176', 'monarch', 'title.basileus', 'Nikephoros II Phokas', '尼基弗鲁斯二世', '', '', 963, 969, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 16 August 963 – 11 December 969', '英文维基“罗马皇帝列表”：963年8月16日—969年12月11日'),
    ('R003658', 'P00176', 'monarch', 'title.basileus', 'John I Tzimiskes', '约翰一世', '', '', 969, 976, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 11 December 969 – 10 January 976', '英文维基“罗马皇帝列表”：969年12月11日—976年1月10日'),
    ('R003659', 'P00176', 'monarch', 'title.basileus', 'Basil II', '巴西尔二世', '', '', 976, 1025, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 10 January 976 – 15 December 1025', '英文维基“罗马皇帝列表”：976年1月10日—1025年12月15日'),
    ('R003660', 'P00176', 'monarch', 'title.basileus', 'Constantine VIII', '君士坦丁八世', '', '', 1025, 1028, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 15 December 1025 – 12 November 1028', '英文维基“罗马皇帝列表”：1025年12月15日—1028年11月12日'),
    ('R003661', 'P00176', 'monarch', 'title.basileus', 'Romanos III Argyros', '罗曼努斯三世', '', '', 1028, 1034, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 12 November 1028 – 11 April 1034', '英文维基“罗马皇帝列表”：1028年11月12日—1034年4月11日'),
    ('R003662', 'P00176', 'monarch', 'title.basileus', 'Michael IV', '米海尔四世', '', '', 1034, 1041, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 12 April 1034 – 10 December 1041', '英文维基“罗马皇帝列表”：1034年4月12日—1041年12月10日'),
    ('R003663', 'P00176', 'monarch', 'title.basileus', 'Michael V', '米海尔五世', '', '', 1041, 1042, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 13 December 1041 – 21 April 1042', '英文维基“罗马皇帝列表”：1041年12月13日—1042年4月21日'),
    ('R003664', 'P00176', 'monarch', 'title.basilissa', 'Zoë', '佐伊', '', '', 1042, 1042, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 21 April – 11 June 1042', '英文维基“罗马皇帝列表”：1042年4月21日—1042年6月11日'),
    ('R003665', 'P00176', 'monarch', 'title.basilissa', 'Theodora', '狄奥多拉', '', '', 1042, 1042, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 21 April – 11 June 1042', '英文维基“罗马皇帝列表”：1042年4月21日—1042年6月11日'),
    ('R003666', 'P00176', 'monarch', 'title.basileus', 'Constantine IX Monomachos', '君士坦丁九世', '', '', 1042, 1055, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 11 June 1042 – 11 January 1055', '英文维基“罗马皇帝列表”：1042年6月11日—1055年1月11日'),
    ('R003667', 'P00176', 'monarch', 'title.basilissa', 'Theodora', '狄奥多拉', '', '', 1055, 1056, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 11 January 1055 – 31 August 1056', '英文维基“罗马皇帝列表”：1055年1月11日—1056年8月31日'),
    ('R003668', 'P00176', 'monarch', 'title.basileus', 'Michael VI', '米海尔六世', '', '', 1056, 1057, 'circa', 'exact', 'probable', 'enwiki "List of Roman emperors": c. 22 August 1056 – 30 August 1057', '英文维基“罗马皇帝列表”：约1056年8月22日—1057年8月30日'),
    ('R003669', 'P00176', 'monarch', 'title.basileus', 'Isaac I Komnenos', '伊萨克一世', '', '', 1057, 1059, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 1 September 1057 – 22 November 1059', '英文维基“罗马皇帝列表”：1057年9月1日—1059年11月22日'),
    ('R003670', 'P00176', 'monarch', 'title.basileus', 'Constantine X Doukas', '君士坦丁十世', '', '', 1059, 1067, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 23 November 1059 – 23 May 1067', '英文维基“罗马皇帝列表”：1059年11月23日—1067年5月23日'),
    ('R003671', 'P00176', 'monarch', 'title.basilissa', 'Eudokia Makrembolitissa', '欧多基亚', '', '', 1067, 1067, 'exact', 'exact', 'disputed', 'enwiki "List of Roman emperors": 23 May – 31 December 1067; junior co-emperor of varying ascribed status (§); regent for her sons or co-ruler with them (the list: varying status)', '英文维基“罗马皇帝列表”：1067年5月23日—1067年12月31日；共治小皇帝，地位说法不一（§）；为其子摄政或与其共治（列表：地位说法不一）'),
    ('R003672', 'P00176', 'monarch', 'title.basileus', 'Romanos IV Diogenes', '罗曼努斯四世', '', '', 1068, 1071, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 1 January 1068 – 26 August 1071', '英文维基“罗马皇帝列表”：1068年1月1日—1071年8月26日'),
    (None, 'P00176', 'monarch', 'title.basilissa', 'Eudokia Makrembolitissa', '欧多基亚', '', '', 1071, 1071, 'exact', 'exact', 'disputed', 'enwiki "List of Roman emperors": 1 October – 1 November 1071; junior co-emperor of varying ascribed status (§); briefly co-ruler with Michael VII after Romanos IV was declared deposed', '英文维基“罗马皇帝列表”：1071年10月1日—1071年11月1日；共治小皇帝，地位说法不一（§）；罗曼努斯四世被宣布废黜后短暂与米海尔七世共治'),
    ('R003673', 'P00176', 'monarch', 'title.basileus', 'Michael VII Doukas', '米海尔七世', '', '', 1071, 1078, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 1 October 1071 – 24/31 March 1078', '英文维基“罗马皇帝列表”：1071年10月1日—1078年3月24/31日'),
    ('R003674', 'P00176', 'monarch', 'title.basileus', 'Nikephoros III Botaneiates', '尼基弗鲁斯三世', '', '', 1078, 1081, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 3 April 1078 – 1 April 1081', '英文维基“罗马皇帝列表”：1078年4月3日—1081年4月1日'),
    ('R003675', 'P00176', 'monarch', 'title.basileus', 'Alexios I Komnenos', '阿莱克修斯一世', '', '', 1081, 1118, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 1 April 1081 – 15 August 1118', '英文维基“罗马皇帝列表”：1081年4月1日—1118年8月15日'),
    ('R003676', 'P00176', 'monarch', 'title.basileus', 'John II Komnenos', '约翰二世', '', '', 1118, 1143, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 15 August 1118 – 8 April 1143', '英文维基“罗马皇帝列表”：1118年8月15日—1143年4月8日'),
    ('R003677', 'P00176', 'monarch', 'title.basileus', 'Manuel I Komnenos', '曼努埃尔一世', '', '', 1143, 1180, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 8 April 1143 – 24 September 1180', '英文维基“罗马皇帝列表”：1143年4月8日—1180年9月24日'),
    ('R003678', 'P00176', 'monarch', 'title.basileus', 'Alexios II Komnenos', '阿莱克修斯二世', '', '', 1180, 1183, 'exact', 'circa', 'probable', 'enwiki "List of Roman emperors": 24 September 1180 – c. September 1183', '英文维基“罗马皇帝列表”：1180年9月24日—约1183年9月'),
    ('R003679', 'P00176', 'monarch', 'title.basileus', 'Andronikos I Komnenos', '安德洛尼卡斯一世', '', '', 1183, 1185, 'circa', 'exact', 'probable', 'enwiki "List of Roman emperors": c. September 1183 – 12 September 1185', '英文维基“罗马皇帝列表”：约1183年9月—1185年9月12日'),
    ('R003680', 'P00176', 'monarch', 'title.basileus', 'Isaac II Angelos', '伊萨克二世', '', '', 1185, 1195, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 12 September 1185 – 8 April 1195', '英文维基“罗马皇帝列表”：1185年9月12日—1195年4月8日'),
    ('R003681', 'P00176', 'monarch', 'title.basileus', 'Alexios III Angelos', '阿莱克修斯三世', '', '', 1195, 1203, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 8 April 1195 – 17/18 July 1203', '英文维基“罗马皇帝列表”：1195年4月8日—1203年7月17/18日'),
    (None, 'P00176', 'rival_claimant', 'title.basileus', 'John Komnenos', '约翰·科穆宁', 'John Komnenos the Fat', '胖子约翰', 1201, 1201, 'exact', 'exact', 'disputed', 'enwiki "List of Roman emperors": 31 July 1201 (or 1200), less than a day; of ambiguous legitimacy (#), entered as a rival claimant', '英文维基“罗马皇帝列表”：1201年（或1200年）7月31日，不足一日；合法性存疑（#），作为争位者录入'),
    ('R003683', 'P00176', 'monarch', 'title.basileus', 'Alexios IV Angelos', '阿莱克修斯四世', '', '', 1203, 1204, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 19 July 1203 – 27 January 1204', '英文维基“罗马皇帝列表”：1203年7月19日—1204年1月27日'),
    ('R003682', 'P00176', 'monarch', 'title.basileus', 'Isaac II Angelos', '伊萨克二世', '', '', 1203, 1204, 'exact', 'exact', 'probable', 'enwiki "List of Roman emperors": 19 July 1203 – 27 January (?) 1204', '英文维基“罗马皇帝列表”：1203年7月19日—1204年1月27日（？）'),
    (None, 'P00176', 'rival_claimant', 'title.basileus', 'Nicholas Kanabos', '尼古拉斯·卡纳博斯', '', '', 1204, 1204, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 27 January – 2 February 1204; entered as a rival claimant; elected by the senate against Isaac II and Alexios IV; refused the power', '英文维基“罗马皇帝列表”：1204年1月27日—1204年2月2日；作为争位者录入；元老院选立以对抗伊萨克二世与阿莱克修斯四世；拒受权力'),
    ('R003684', 'P00176', 'monarch', 'title.basileus', 'Alexios V Doukas', '阿莱克修斯五世', '', '', 1204, 1204, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 27/28 January – 12 April 1204', '英文维基“罗马皇帝列表”：1204年1月27/28日—1204年4月12日'),
    ('R003686', 'P00176', 'monarch', 'title.basileus', 'Theodore I Laskaris', '狄奥多尔一世', '', '', 1204, 1221, 'circa', 'exact', 'probable', 'enwiki "List of Roman emperors": c. August 1204 (?) – November 1221; proclaimed in Nicaea (1204/5), crowned on 6 April 1208; legacy 1205–1221 corrected', '英文维基“罗马皇帝列表”：约1204年8月（？）—1221年11月；于尼西亚称帝（1204/5年），1208年4月6日加冕；旧数据1205—1221已更正'),
    ('R003687', 'P00176', 'monarch', 'title.basileus', 'John III Vatatzes', '约翰三世', '', '', 1221, 1254, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": December 1221 – 3 November 1254', '英文维基“罗马皇帝列表”：1221年12月—1254年11月3日'),
    ('R003688', 'P00176', 'monarch', 'title.basileus', 'Theodore II Laskaris', '狄奥多尔二世', '', '', 1254, 1258, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 3 November 1254 – 16 August 1258', '英文维基“罗马皇帝列表”：1254年11月3日—1258年8月16日'),
    ('R003689', 'P00176', 'monarch', 'title.basileus', 'John IV Laskaris', '约翰四世', '', '', 1258, 1261, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 16 August 1258 – 25 December 1261', '英文维基“罗马皇帝列表”：1258年8月16日—1261年12月25日'),
    ('R003690', 'P00176', 'monarch', 'title.basileus', 'Michael VIII Palaiologos', '米海尔八世', '', '', 1259, 1282, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 1 January 1259 – 11 December 1282; co-emperor at Nicaea from 1 January 1259; sole emperor after deposing John IV (1261)', '英文维基“罗马皇帝列表”：1259年1月1日—1282年12月11日；1259年1月1日起于尼西亚为共治皇帝；1261年废约翰四世后独掌'),
    ('R003691', 'P00176', 'monarch', 'title.basileus', 'Andronikos II Palaiologos', '安德洛尼卡斯二世', '', '', 1282, 1328, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 11 December 1282 – 24 May 1328', '英文维基“罗马皇帝列表”：1282年12月11日—1328年5月24日'),
    (None, 'P00176', 'monarch', 'title.basileus', 'Michael IX Palaiologos', '米海尔九世', '', '', 1294, 1320, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 21 May 1294 – 12 October 1320; junior co-emperor of varying ascribed status (§); co-emperor of Andronikos II, crowned 1294; died before his father', '英文维基“罗马皇帝列表”：1294年5月21日—1320年10月12日；共治小皇帝，地位说法不一（§）；安德洛尼卡二世之共治皇帝，1294年加冕；先父而卒'),
    ('R003692', 'P00176', 'monarch', 'title.basileus', 'Andronikos III Palaiologos', '安德洛尼卡斯三世', '', '', 1328, 1341, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 24 May 1328 – 15 June 1341', '英文维基“罗马皇帝列表”：1328年5月24日—1341年6月15日'),
    ('R003693', 'P00176', 'monarch', 'title.basileus', 'John V Palaiologos', '约翰五世', '', '', 1341, 1347, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 15 June 1341 – 8 February 1347; first reign, as a child under the regency of Anna of Savoy, during the civil war of 1341–1347; legacy 1341–1376 corrected', '英文维基“罗马皇帝列表”：1341年6月15日—1347年2月8日；第一次在位，年幼由萨伏伊的安娜摄政，值1341—1347年内战；旧数据1341—1376已更正'),
    ('R003694', 'P00176', 'monarch', 'title.basileus', 'John VI Kantakouzenos', '约翰六世', '', '', 1347, 1354, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 8 February 1347 – 10 December 1354; proclaimed in 1341; senior emperor after entering Constantinople (1347) until his abdication', '英文维基“罗马皇帝列表”：1347年2月8日—1354年12月10日；1341年称帝；1347年入君士坦丁堡后为首席皇帝，至退位'),
    (None, 'P00176', 'monarch', 'title.basileus', 'John V Palaiologos', '约翰五世', '', '', 1354, 1376, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 10 December 1354 – 12 August 1376; second reign, after Kantakouzenos\' abdication', '英文维基“罗马皇帝列表”：1354年12月10日—1376年8月12日；第二次在位，坎塔库泽努斯退位之后'),
    ('R003695', 'P00176', 'monarch', 'title.basileus', 'Andronikos IV Palaiologos', '安德洛尼卡斯四世', '', '', 1376, 1379, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 12 August 1376 – 1 July 1379; deposed his father with Genoese help; his later rule at Selymbria (1381–1385) was an appanage and is not entered', '英文维基“罗马皇帝列表”：1376年8月12日—1379年7月1日；借热那亚之助废其父；其后于塞林布里亚（1381—1385年）之统治为封地，不录'),
    ('R003696', 'P00176', 'monarch', 'title.basileus', 'John V Palaiologos', '约翰五世', '', '', 1379, 1390, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 1 July 1379 – 14 April 1390; third reign, restored with Venetian and Ottoman help', '英文维基“罗马皇帝列表”：1379年7月1日—1390年4月14日；第三次在位，借威尼斯与奥斯曼之助复位'),
    ('R003698', 'P00176', 'monarch', 'title.basileus', 'John VII Palaiologos', '约翰七世', '', '', 1390, 1390, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 14 April – 17 September 1390; usurped the throne from John V; his rule at Selymbria (1385–1390) and Thessalonica (1403–1408) were appanages and are not entered', '英文维基“罗马皇帝列表”：1390年4月14日—9月17日；篡约翰五世之位；其于塞林布里亚（1385—1390年）与塞萨洛尼基（1403—1408年）之统治为封地，不录'),
    ('R003699', 'P00176', 'monarch', 'title.basileus', 'John V Palaiologos', '约翰五世', '', '', 1390, 1391, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 17 September 1390 – 16 February 1391; fourth reign, restored by Manuel II', '英文维基“罗马皇帝列表”：1390年9月17日—1391年2月16日；第四次在位，由曼努埃尔二世复立'),
    ('R003700', 'P00176', 'monarch', 'title.basileus', 'Manuel II Palaiologos', '曼努埃尔二世', '', '', 1391, 1425, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 16 February 1391 – 21 July 1425; co-emperor from 1373; his rule at Thessalonica (1382–1387) was an appanage and is not entered', '英文维基“罗马皇帝列表”：1391年2月16日—1425年7月21日；1373年起为共治皇帝；其于塞萨洛尼基（1382—1387年）之统治为封地，不录'),
    ('R003701', 'P00176', 'monarch', 'title.basileus', 'John VIII Palaiologos', '约翰八世', '', '', 1425, 1448, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 21 July 1425 – 31 October 1448', '英文维基“罗马皇帝列表”：1425年7月21日—1448年10月31日'),
    ('R003702', 'P00176', 'monarch', 'title.basileus', 'Constantine XI Palaiologos', '君士坦丁十一世', '', '', 1449, 1453, 'exact', 'exact', 'certain', 'enwiki "List of Roman emperors": 6 January 1449 – 29 May 1453', '英文维基“罗马皇帝列表”：1449年1月6日—1453年5月29日'),
    (None, 'P00142', 'rival_claimant', 'title.emperor', 'Postumus', '波斯杜穆斯', '', '', 260, 269, 'exact', 'exact', 'probable', 'enwiki "Gallic Empire" and livius.org: autumn 260 – spring 269; founded the Gallic Empire after killing Saloninus at Cologne; Gaul, Germany, Britain and for a time Spain; a rival government that kept the Roman name and order (S217 R3 a, C038), entered as a rival claimant', '英文维基“高卢帝国”与livius.org：260年秋—269年春；于科隆杀萨洛尼努斯后建高卢帝国；据高卢、日耳曼、不列颠，一度兼有西班牙；保留罗马名号与制度之对立政府（S217 R3 a，C038），作为争位者录入'),
    (None, 'P00142', 'rival_claimant', 'title.emperor', 'Marius', '马里乌斯', '', '', 269, 269, 'exact', 'exact', 'probable', 'enwiki "Gallic Empire" and livius.org: 269, a few months; an officer of Postumus, installed after his death; a rival government that kept the Roman name and order (S217 R3 a, C038), entered as a rival claimant', '英文维基“高卢帝国”与livius.org：269年，数月；波斯杜穆斯之部将，于其死后被拥立；保留罗马名号与制度之对立政府（S217 R3 a，C038），作为争位者录入'),
    (None, 'P00142', 'rival_claimant', 'title.emperor', 'Victorinus', '维克托利努斯', '', '', 269, 271, 'exact', 'exact', 'probable', 'enwiki "Gallic Empire" and livius.org: autumn 269 – spring 271; tribune of the praetorians; recognised in northern Gaul and Britain, not in Spain; a rival government that kept the Roman name and order (S217 R3 a, C038), entered as a rival claimant', '英文维基“高卢帝国”与livius.org：269年秋—271年春；禁卫军军官；获北高卢与不列颠承认，未获西班牙承认；保留罗马名号与制度之对立政府（S217 R3 a，C038），作为争位者录入'),
    (None, 'P00142', 'rival_claimant', 'title.emperor', 'Tetricus I', '泰特里库斯一世', '', '', 271, 274, 'exact', 'exact', 'probable', 'enwiki "Gallic Empire" and livius.org: spring 271 – 274; governor of Aquitania, raised with Victoria\'s support; court at Trier; surrendered to Aurelian at Châlons; a rival government that kept the Roman name and order (S217 R3 a, C038), entered as a rival claimant', '英文维基“高卢帝国”与livius.org：271年春—274年；阿基坦总督，得维多利亚支持被拥立；朝廷驻特里尔；于沙隆降于奥勒良；保留罗马名号与制度之对立政府（S217 R3 a，C038），作为争位者录入'),
    (None, 'P00142', 'rival_claimant', 'title.emperor', 'Carausius', '卡劳修斯', '', '', 286, 293, 'exact', 'exact', 'certain', 'enwiki "Carausian revolt" and livius.org: 286 – 293; commander of the Channel fleet, proclaimed emperor in Britain and northern Gaul; murdered by Allectus; a rival government that kept the Roman name and order (S217 R3 a, C038), entered as a rival claimant', '英文维基“卡劳修斯叛乱”与livius.org：286年—293年；英吉利海峡舰队统帅，于不列颠与北高卢称帝；为阿勒克图斯所杀；保留罗马名号与制度之对立政府（S217 R3 a，C038），作为争位者录入'),
    (None, 'P00142', 'rival_claimant', 'title.emperor', 'Allectus', '阿勒克图斯', '', '', 293, 296, 'exact', 'exact', 'certain', 'enwiki "Carausian revolt" and livius.org: 293 – 296; Carausius\' finance minister and murderer; killed when Constantius\' forces retook Britain; a rival government that kept the Roman name and order (S217 R3 a, C038), entered as a rival claimant', '英文维基“卡劳修斯叛乱”与livius.org：293年—296年；卡劳修斯之财政官与弑者；君士坦提乌斯之军收复不列颠时被杀；保留罗马名号与制度之对立政府（S217 R3 a，C038），作为争位者录入'),
]
LEG_RIDS = {r['ruler_id'] for p in (REM, WRE, BYZ) for r in d.rulers(p)}
assert len(LEG_RIDS) == 173, len(LEG_RIDS)
for rid, why in [
        ('R003685', 'Constantine Laskaris (1204–1205) is not in enwiki\'s list or Halsall\'s: his proclamation in Constantinople in April 1204 is reported only by later sources and doubted; Theodore I Laskaris is counted from 1204'),
        ('R003697', 'Andronikos IV at Selymbria (1381–1385) ruled an appanage granted by John V (a member of the crown, S184 R4 a), not the empire (A.3: sub-rulers omitted); his reign of 1376–1379 is kept')]:
    d.delete_ruler(rid, reason=why, source=W_EMP)
USED, N_ADD, N_SET = set(), 0, 0
for rid, pol, role, title, en, zh, aen, azh, s, e, sp, ep, cert, nen, nzh in ROWS:
    if en in ('Postumus', 'Marius', 'Victorinus', 'Tetricus I', 'Carausius', 'Allectus'):
        src = W + ';' + LIV_GAL if int(s) < 280 else W
    elif pol == BYZ and int(s) > 668:
        src = W_EMP
    else:
        src = W_EMP_E
    if en == 'Julius Nepos':
        src += ';' + DIR_NEP + ';' + BR_NEP
    f = dict(role=role, title_id=title, name_en=en, name_zh=zh, alt_name_en=aen, alt_name_zh=azh, start=str(s), end=str(e),
             start_precision=sp, end_precision=ep, is_acting='false', certainty=cert, note_en=nen, note_zh=nzh)
    if rid:
        assert rid in LEG_RIDS and rid not in USED, rid
        assert next(r for r in d.t['rulers'] if r['ruler_id'] == rid)['polity_id'] == pol, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid); N_SET += 1
    else:
        d.add_ruler(pol, source=src, **f); N_ADD += 1
assert USED == LEG_RIDS - {'R003685', 'R003697'}, sorted(LEG_RIDS - USED)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows
for pid_ in (REM, WRE, BYZ):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert='certain', primary=T, src=W_EMP, sp='', ep=''):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src,
                    start_precision=sp, end_precision=ep)
# Roman Empire
A(REM, 'ethnic_group', 'eth.latin', 'ruling', -27, 395, 'Roman citizens of Latin culture: the Julio-Claudians from Rome, later emperors of Italian, Spanish, African, Syrian and Illyrian provincial families', '拉丁文化之罗马公民：尤利乌斯—克劳狄家族出自罗马，其后诸帝出自意大利、西班牙、阿非利加、叙利亚与伊利里亚之行省家族', cert=PR)
A(REM, 'language', 'lang.latin', 'official', -27, 395, 'Latin, the language of the law, the army and the western provinces', '拉丁语，法律、军队与西部行省之语言')
A(REM, 'language', 'lang.ancient_greek', 'official', -27, 395, 'Greek, the language of administration in the eastern provinces and of the imperial chancery\'s Greek office', '希腊语，东部行省与帝国希腊文书房之行政语言', primary=F)
A(REM, 'religion', 'rel.roman_polytheism', 'official', -27, 380, 'The Roman public cults and the imperial cult, until Theodosius I made Nicene Christianity the state religion (380)', '罗马公共祭祀与皇帝崇拜，至狄奥多西一世以尼西亚基督教为国教（380年）')
A(REM, 'religion', 'rel.christianity', 'ruling', 312, 361, 'Christianity of Constantine (from 312) and his sons, tolerated by the Edict of Milan (313) and favoured by the court, not yet the state religion', '君士坦丁（312年起）及其诸子之基督教，经《米兰敕令》（313年）获宽容并受朝廷扶持，尚非国教', primary=F)
A(REM, 'religion', 'rel.christianity', 'ruling', 363, 380, 'Christianity of Jovian, Valentinian I, Valens and Gratian after Julian\'s pagan reign (361–363)', '尤利安崇奉异教之后（361—363年），约维安、瓦伦提尼安一世、瓦伦斯与格拉提安之基督教', primary=F)
A(REM, 'religion', 'rel.christianity', 'official', 380, 395, 'Nicene Christianity, the state religion by the Edict of Thessalonica (380); pagan sacrifice banned (391–392)', '尼西亚基督教，依《萨洛尼卡敕令》（380年）为国教；禁止异教献祭（391—392年）', primary=F)
A(REM, 'capital', 'place.rome', 'seat', -27, 286, 'Rome, the seat of the emperors until the Tetrarchy moved the courts to the frontier', '罗马，诸帝之驻地，至四帝共治将宫廷迁往边疆')
A(REM, 'capital', 'place.rome', 'official', 286, 395, 'Rome, the capital in name and the seat of the senate, rarely visited by the emperors', '罗马，名义上之首都与元老院所在，诸帝罕至', primary=F)
A(REM, 'capital', 'place.nicomedia', 'seat', 286, 330, 'Nicomedia, the residence of Diocletian, Galerius and Licinius as eastern Augusti', '尼科米底亚，东部奥古斯都戴克里先、伽列里乌斯与李锡尼之驻地', cert=PR, primary=F)
A(REM, 'capital', 'place.milan', 'secondary', 286, 395, 'Milan, the residence of the western Augusti from Maximian', '米兰，自马克西米安以来西部奥古斯都之驻地', cert=PR, primary=F)
A(REM, 'capital', 'place.constantinople', 'seat', 330, 395, 'Constantinople, dedicated by Constantine as the new capital (11 May 330)', '君士坦丁堡，君士坦丁所建之新都（330年5月11日落成）', primary=F)
A(REM, 'government_type', 'gov.mon.absolute', '', -27, 395, 'Autocratic monarchy: the princeps\' powers behind republican forms (Principate), openly autocratic from Diocletian (Dominate); succession by designation, adoption or the army\'s acclamation', '君主专制：元首以共和形式掩其权（元首制），戴克里先起公开专制（多米那特制）；继承由指定、收养或军队拥立')
# Western Roman Empire
A(WRE, 'ethnic_group', 'eth.latin', 'ruling', 395, 480, 'Roman citizens of Latin culture: the Theodosian house of Spanish origin, then Italian, Gallo-Roman and Dalmatian emperors; the generals often of Germanic birth (Stilicho, Ricimer)', '拉丁文化之罗马公民：西班牙出身之狄奥多西家族，其后为意大利、高卢—罗马与达尔马提亚出身之皇帝；将领多为日耳曼人（斯提利科、里西梅尔）', cert=PR)
A(WRE, 'language', 'lang.latin', 'official', 395, 480, 'Latin', '拉丁语')
A(WRE, 'religion', 'rel.catholicism', 'official', 395, 480, 'Nicene (Catholic) Christianity, the state religion; the bishop of Rome', '尼西亚（大公）基督教，国教；罗马主教')
A(WRE, 'capital', 'place.milan', 'seat', 395, 402, 'Milan, Honorius\' residence until the Visigothic invasion of Italy', '米兰，霍诺留之驻地，至西哥特人入侵意大利', primary=F)
A(WRE, 'capital', 'place.ravenna', 'seat', 402, 476, 'Ravenna, the court\'s residence from 402 (Valentinian III and some later emperors also resided at Rome)', '拉韦纳，402年起之朝廷驻地（瓦伦提尼安三世及其后若干皇帝亦居罗马）')
A(WRE, 'capital', 'place.rome', 'official', 395, 476, 'Rome, the capital in name and the seat of the senate', '罗马，名义上之首都与元老院所在', primary=F)
A(WRE, 'capital', 'place.salona', 'seat', 476, 480, 'Salona, Nepos\' residence in Dalmatia (D3 a)', '萨罗纳，尼波斯于达尔马提亚之驻地（D3 a）', primary=F, src=W_EMP + ';' + DIR_NEP)
A(WRE, 'government_type', 'gov.mon.absolute', '', 395, 480, 'Autocratic monarchy of the western Augusti; from 408 power lay largely with the generals (Stilicho, Constantius, Aetius, Ricimer)', '西部奥古斯都之君主专制；408年后权力多在将领（斯提利科、君士坦提乌斯、埃提乌斯、里西梅尔）')
# Byzantine Empire
A(BYZ, 'ethnic_group', 'eth.romaioi', 'ruling', 395, 1453, 'The Romaioi: Greek-speaking Romans; emperors also of Thracian, Illyrian, Isaurian, Armenian and Syrian origin', '罗马人（Romaioi）：说希腊语之罗马人；皇帝亦有色雷斯、伊利里亚、伊苏里亚、亚美尼亚与叙利亚出身者', cert=PR)
A(BYZ, 'language', 'lang.latin', 'official', 395, 620, 'Latin, the language of law and of the central government until Heraclius\' reign', '拉丁语，法律与中央政府之语言，至希拉克略朝', primary=F, ep='circa')
A(BYZ, 'language', 'lang.ancient_greek', 'official', 395, 1453, 'Greek, the language of the eastern provinces and, from Heraclius, of the whole government; Byzantine Greek', '希腊语，东部行省之语言，希拉克略起为全部政府语言；拜占庭希腊语')
A(BYZ, 'religion', 'rel.eastern_orthodoxy', 'official', 395, 1453, 'Chalcedonian Orthodox Christianity under the patriarch of Constantinople; Iconoclasm 726–787 and 815–843; schism with Rome from 1054; the unions of Lyon (1274) and Florence (1439) not received', '君士坦丁堡牧首治下之迦克墩正统基督教；726—787年与815—843年圣像破坏；1054年起与罗马分裂；里昂（1274年）与佛罗伦萨（1439年）合一未被接受')
A(BYZ, 'capital', 'place.constantinople', 'seat', 395, 1204, 'Constantinople', '君士坦丁堡')
A(BYZ, 'capital', 'place.nicaea', 'seat', 1204, 1261, 'Nicaea, the capital in exile (D2 a)', '尼西亚，流亡之都（D2 a）', primary=F)
A(BYZ, 'capital', 'place.nymphanion', 'secondary', 1222, 1261, 'Nymphaion, the favoured residence of John III Vatatzes and his successors', '尼姆菲翁，约翰三世·瓦塔泽斯及其继承者所喜之驻地', cert=PR, primary=F)
A(BYZ, 'capital', 'place.constantinople', 'seat', 1261, 1453, 'Constantinople, recovered by Michael VIII (1261)', '君士坦丁堡，米海尔八世收复（1261年）', primary=F)
A(BYZ, 'government_type', 'gov.mon.absolute', '', 395, 1453, 'Autocratic monarchy of the basileus, crowned by the patriarch; succession by co-optation and dynasty, often by coup', '巴西琉斯之君主专制，由牧首加冕；继承依共治与王朝，常由政变')

# ------------------------------------------------------------------ 5. relations (D6 a: Ottoman vassalage; Ph2 d)
d.add_relation(BYZ, OTT, 'vassal_of', start='1373', end='1403', certainty='probable', source=W + ';' + NEC_VAS,
               note_en='D6 a: John V became Murad I\'s tributary vassal (by 1373), with tribute and service on campaign; Bayezid I\'s siege (1394–1402); ended by the Treaty of Gallipoli (1403). The date of the agreement is put between 1371 and 1373 in the literature',
               note_zh='D6 a：约翰五世成为穆拉德一世之纳贡附庸（至迟1373年），纳贡并从征；巴耶济德一世之围（1394—1402年）；以加里波利条约（1403年）告终。学界将协议定于1371至1373年间')
d.add_relation(BYZ, OTT, 'vassal_of', start='1424', end='1453', certainty='probable', source=W + ';' + NEC_VAS,
               note_en='D6 a: the treaty of February 1424 with Murad II re-established Byzantium as a tributary vassal (300,000 aspers a year) until the fall of Constantinople',
               note_zh='D6 a：1424年2月与穆拉德二世之条约使拜占庭复为纳贡附庸（岁贡三十万阿斯普尔），至君士坦丁堡陷落')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
SCH = W + ';scheidel_roman_population'
TR = W + ';' + TRE_POP
MEAS = {REM: [
    M(5263.2, 117, 'Cliopatria "Roman Empire" 117–126, after Trajan\'s conquests; the rubric\'s anchor gives 5.0 million km² for 117', 'Cliopatria“Roman Empire”117—126年，图拉真征服之后；评分锚定作117年五百万平方公里',
      60, 165, 'before the Antonine plague (Scheidel; McEvedy and Jones 45 million in 14)', '安东尼大瘟疫之前（沙伊德尔；麦克伊韦迪与琼斯作14年四千五百万）', psrc=SCH, **G),
    M(4653.7, 183, 'Cliopatria "Roman Empire" 165–183', 'Cliopatria“Roman Empire”165—183年', 55, 180, 'after the Antonine plague', '安东尼大瘟疫之后', psrc=SCH, **G),
    M(4640.8, 200, 'Cliopatria "Roman Empire" 197–206, with Severus\' Mesopotamia', 'Cliopatria“Roman Empire”197—206年，含塞维鲁之美索不达米亚', 55, 200, 'the empire under the Severans', '塞维鲁王朝治下之帝国', psrc=SCH, **G),
    M(4577.4, 237, 'Cliopatria "Roman Empire" 215–237', 'Cliopatria“Roman Empire”215—237年', 50, 240, 'before the Plague of Cyprian (249–262)', '西普里安瘟疫（249—262年）之前', psrc=SCH, **G),
    M(4156.8, 273, 'Cliopatria "Roman Empire" 270–282 (3,444.3, the East recovered) with the Gallic Empire (712.5), which kept the Roman name and order (D4 a); the Palmyrene Empire (P01890) not counted', 'Cliopatria“Roman Empire”270—282年（3,444.3，东方已收复）加高卢帝国（712.5），后者保留罗马名号与制度（D4 a）；帕尔米拉帝国（P01890）不计',
      40, 273, 'after the plague and the wars, the Gallic provinces included', '瘟疫与战乱之后，含高卢诸省', psrc=SCH, **G),
    M(4216.5, 284, 'Cliopatria "Roman Empire" 283–286', 'Cliopatria“Roman Empire”283—286年', 45, 284, 'the reunited empire', '重新统一之帝国', psrc=SCH, **G),
    M(4184.8, 300, 'Cliopatria "Roman Empire" 287–298 (Carausius\' Britain counted, D4 a)', 'Cliopatria“Roman Empire”287—298年（卡劳修斯之不列颠计入，D4 a）', 50, 300, 'the Roman East about 18 million in 300 (Treadgold) with the West', '300年罗马东部约一千八百万（特雷德戈尔德）连同西部', psrc=SCH + ';' + TRE_POP, **G),
    M(4179.0, 320, 'Cliopatria "Roman Empire" 313–323', 'Cliopatria“Roman Empire”313—323年', 49, 320, 'the empire of Constantine and Licinius', '君士坦丁与李锡尼之帝国', psrc=SCH, **G),
    M(4180.8, 330, 'Cliopatria "Roman Empire" 324–336', 'Cliopatria“Roman Empire”324—336年', 48, 330, 'the empire under Constantine', '君士坦丁治下之帝国', psrc=SCH, **G),
    M(4169.7, 365, 'Cliopatria "Roman Empire" 358–366', 'Cliopatria“Roman Empire”358—366年', 47, 365, 'the empire of Valentinian and Valens', '瓦伦提尼安与瓦伦斯之帝国', psrc=SCH, **G),
    M(4114.2, 394, 'Cliopatria "Roman Empire" 394', 'Cliopatria“Roman Empire”394年', 46, 390, 'the empire under Theodosius I', '狄奥多西一世治下之帝国', psrc=SCH, **G)],
  WRE: [
    M(2133.7, 400, 'Cliopatria "Western Roman Empire" 396–401', 'Cliopatria“Western Roman Empire”396—401年', 25, 400, 'the West before the invasions of 406–410', '406—410年入侵之前之西部', psrc=SCH, **G),
    M(1558.2, 425, 'Cliopatria "Western Roman Empire" 417–425', 'Cliopatria“Western Roman Empire”417—425年', 20, 430, 'after the loss of Britain and part of Spain and Gaul', '失去不列颠及西班牙与高卢之一部之后', psrc=SCH, **G),
    M(1273.9, 460, 'Cliopatria "Western Roman Empire" 459–461, Majorian\'s recovery of Gaul and Spain', 'Cliopatria“Western Roman Empire”459—461年，马约里安收复高卢与西班牙', 13, 460, 'Italy with Gaul and part of Spain', '意大利连同高卢及西班牙之一部', psrc=SCH, **G),
    M(60, 478, 'the province of Dalmatia held from Salona (476–480); Italy, held until September 476, is the previous phase\'s', '自萨罗纳统治之达尔马提亚行省（476—480年）；至476年9月仍据之意大利属上一阶段',
      0.5, 478, 'Dalmatia only', '仅达尔马提亚')],
  BYZ: [
    M(1984.5, 456, 'Cliopatria "Eastern Roman Empire" 455–458', 'Cliopatria“Eastern Roman Empire”455—458年', 16, 457, 'Treadgold 16 million in 457 (18 million in 300)', '特雷德戈尔德作457年一千六百万（300年一千八百万）', psrc=TR, **G),
    M(2003.6, 480, 'Cliopatria "Eastern Roman Empire" 469–489', 'Cliopatria“Eastern Roman Empire”469—489年', 19, 518, 'Treadgold 19 million in 518', '特雷德戈尔德作518年一千九百万', psrc=TR, **G),
    M(2602.8, 562, 'Cliopatria "Eastern Roman Empire" 561–566, after the reconquests', 'Cliopatria“Eastern Roman Empire”561—566年，收复之后', 26, 540, 'Treadgold 26 million in 540, before the plague', '特雷德戈尔德作540年二千六百万，瘟疫之前', psrc=TR, **G),
    M(2575.3, 567, 'Cliopatria "Eastern Roman Empire" 567–568', 'Cliopatria“Eastern Roman Empire”567—568年', 19, 565, 'Treadgold 19 million in 565, 17 million in 600', '特雷德戈尔德作565年一千九百万，600年一千七百万', psrc=TR, **G),
    M(2526.9, 610, 'Cliopatria "Eastern Roman Empire" 602–611, before the Persian and Arab conquests', 'Cliopatria“Eastern Roman Empire”602—611年，波斯与阿拉伯征服之前', 17, 610, 'Treadgold 17 million in 600, 10.5 million in 641', '特雷德戈尔德作600年一千七百万，641年一千零五十万', psrc=TR, **G),
    M(943.3, 700, 'Cliopatria "Byzantine Empire" 692–704', 'Cliopatria“Byzantine Empire”692—704年', 9.5, 717, 'Treadgold 9.5 million in 717 (10 million in 668)', '特雷德戈尔德作717年九百五十万（668年一千万）', psrc=TR, pm='published', pc='probable', **G),
    M(744.0, 720, 'Cliopatria "Byzantine Empire" 718–723', 'Cliopatria“Byzantine Empire”718—723年', 9.5, 717, 'Treadgold 9.5 million in 717, 7 million in 780', '特雷德戈尔德作717年九百五十万，780年七百万', psrc=TR, pm='published', pc='probable', **G),
    M(703.1, 810, 'Cliopatria "Byzantine Empire" 806–813', 'Cliopatria“Byzantine Empire”806—813年', 7.5, 810, 'between Treadgold\'s 7 million (780) and 8 million (842)', '介于特雷德戈尔德之七百万（780年）与八百万（842年）之间', psrc=TR, **G),
    M(697.2, 825, 'Cliopatria "Byzantine Empire" 814–829', 'Cliopatria“Byzantine Empire”814—829年', 8, 842, 'Treadgold about 8 million in 842', '特雷德戈尔德作842年约八百万', psrc=TR, **G),
    M(762.1, 962, 'Cliopatria "Byzantine Empire" 962–969, with Crete and Cilicia', 'Cliopatria“Byzantine Empire”962—969年，含克里特与奇里乞亚', 10, 959, 'Treadgold about 9–10 million in 959', '特雷德戈尔德作959年约九百万至一千万', psrc=TR, **G),
    M(1139.3, 1020, 'Cliopatria "Byzantine Empire" 1018–1027, with Bulgaria', 'Cliopatria“Byzantine Empire”1018—1027年，含保加利亚', 12, 1025, 'Treadgold 12 million in 1025', '特雷德戈尔德作1025年一千二百万', psrc=TR, **G),
    M(1206.8, 1050, 'Cliopatria "Byzantine Empire" 1046–1055, with Ani', 'Cliopatria“Byzantine Empire”1046—1055年，含阿尼', 12.5, 1050, 'about Treadgold\'s figure for 1025', '约同特雷德戈尔德1025年之数', psrc=TR, **G),
    M(1194.4, 1060, 'Cliopatria "Byzantine Empire" 1056–1065, before Manzikert', 'Cliopatria“Byzantine Empire”1056—1065年，曼齐刻尔特之前', 12, 1060, 'before the loss of Anatolia', '失去安纳托利亚之前', psrc=TR, **G),
    M(728.4, 1170, 'Cliopatria "Byzantine Empire" 1169–1176, Manuel I\'s empire', 'Cliopatria“Byzantine Empire”1169—1176年，曼努埃尔一世之帝国', 10, 1143, 'Treadgold 10 million in 1143', '特雷德戈尔德作1143年一千万', psrc=TR, pm='published', pc='probable', **G),
    M(494.2, 1190, 'Cliopatria "Byzantine Empire" 1188–1191, after the Bulgarian revolt', 'Cliopatria“Byzantine Empire”1188—1191年，保加利亚起义之后', 9, 1190, 'Treadgold 9 million in 1204', '特雷德戈尔德作1204年九百万', psrc=TR, **G),
    M(242.7, 1260, 'Cliopatria "Nicaean Empire" 1260–1271, with Thrace and Macedonia', 'Cliopatria“Nicaean Empire”1260—1271年，含色雷斯与马其顿', 4, 1260, 'western Anatolia, Thrace and Macedonia', '安纳托利亚西部、色雷斯与马其顿', psrc=TR),
    M(255.5, 1280, 'Cliopatria "Byzantine Empire" 1279–1284', 'Cliopatria“Byzantine Empire”1279—1284年', 5, 1282, 'Treadgold 5 million in 1282', '特雷德戈尔德作1282年五百万', psrc=TR, **G),
    M(164.1, 1347, 'Cliopatria "Byzantine Empire" 1344–1351', 'Cliopatria“Byzantine Empire”1344—1351年', 2, 1341, 'Treadgold 2 million in 1320', '特雷德戈尔德作1320年二百万', psrc=TR, **G),
    M(44.0, 1380, 'Cliopatria "Byzantine Empire" 1375–1384; the Morea appanage (a member of the crown, S184 R4 a) is not drawn there', 'Cliopatria“Byzantine Empire”1375—1384年；摩里亚封地（王室成员，S184 R4 a）未绘入', 1.5, 1380, 'Constantinople, Thessalonica and the Morea', '君士坦丁堡、塞萨洛尼基与摩里亚', psrc=TR, **G),
    M(30, 1410, 'Constantinople and Thrace, Thessalonica with Chalcidice (regained 1403) and the Byzantine Morea; Cliopatria\'s 11.5 (1407–1414) leaves out the Morea', '君士坦丁堡与色雷斯、塞萨洛尼基连同哈尔基季基（1403年收复）及拜占庭之摩里亚；Cliopatria之11.5（1407—1414年）未计摩里亚',
      1, 1410, 'Constantinople, Thessalonica and the Morea', '君士坦丁堡、塞萨洛尼基与摩里亚', psrc=TR),
    M(23.6, 1440, 'Cliopatria "Byzantine Empire" 1440–1467: Constantinople and the Morea', 'Cliopatria“Byzantine Empire”1440—1467年：君士坦丁堡与摩里亚', 0.8, 1440, 'Constantinople about 50,000 in 1453, with the Morea', '1453年君士坦丁堡约五万人，连同摩里亚', psrc=TR, **G)]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
OURS = set()
for pid_ in (REM, WRE, BYZ):
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows = ph_rows(pid_)
    assert len(rows) == len(MEAS[pid_]), (pid_, len(rows))
    for (sid, s, e), v in zip(rows, MEAS[pid_]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (independent rough estimates that coincide).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（独立之粗略估计恰巧相同）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): phase boundaries and the main wars; existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
PH_, ST_, EN_ = 'phase', 'start', 'end'
EVS = [
    ('Battle of the Teutoburg Forest', '条顿堡森林之战', 'evt.battle', 9, 9, [(REM, 'party', '')], 'Arminius destroyed Varus\' three legions in Germania (September 9); Rome gave up the conquest east of the Rhine.', '阿米尼乌斯于日耳曼尼亚全歼瓦卢斯之三个军团（9年9月）；罗马放弃征服莱茵河以东。', {'wikidata': 'Q87779'}),
    ('First Jewish–Roman War', '第一次犹太—罗马战争', 'evt.war', 66, 73, [(REM, 'party', '')], 'The revolt of Judaea, ended by Titus\' capture of Jerusalem and the destruction of the Temple (70) and the fall of Masada.', '犹太行省起义，以提图斯攻陷耶路撒冷、毁圣殿（70年）与马萨达陷落告终。', {'wikidata': 'Q202578'}),
    ('Antonine Plague', '安东尼大瘟疫', 'evt.epidemic', 165, 180, [(REM, 'affected', '')], 'An epidemic, probably smallpox, brought back by the army from the Parthian war, killed perhaps a tenth of the population.', '大约为天花之瘟疫由帕提亚战争之军队带回，或致一成人口死亡。', {'wikidata': 'Q599141', 'certainty': 'probable'}),
    ('Marcomannic Wars', '马科曼尼战争', 'evt.war', 166, 180, [(REM, 'party', '')], 'Marcus Aurelius\' wars against the Marcomanni, Quadi and Sarmatians on the Danube; Commodus made peace (180).', '马可·奥勒留于多瑙河对马科曼尼人、夸迪人与萨尔马提亚人之战；康茂德媾和（180年）。', {'wikidata': 'Q933963'}),
    ('Constitutio Antoniniana', '安东尼努斯敕令', 'evt.reform', 212, 212, [(REM, 'party', '')], 'Caracalla\'s edict gave Roman citizenship to all free inhabitants of the empire.', '卡拉卡拉之敕令授予帝国全体自由居民罗马公民权。', {'wikidata': 'Q312584'}),
    ('Battle of Châlons (274)', '沙隆之役（274年）', 'evt.battle', 274, 274, [(REM, 'party', PH_)], 'Aurelian defeated Tetricus I near Châlons and restored the Gallic provinces to the central government.', '奥勒良于沙隆附近击败泰特里库斯一世，高卢诸省重归中央政府。', {'wikidata': 'Q1231684', 'source': W + ';' + LIV_GAL}),
    ('Carausian revolt', '卡劳修斯叛乱', 'evt.revolt', 286, 296, [(REM, 'party', '')], 'Carausius, commander of the Channel fleet, ruled Britain and northern Gaul as emperor; Allectus murdered him (293) and Constantius retook Britain (296).', '英吉利海峡舰队统帅卡劳修斯以皇帝身份统治不列颠与北高卢；阿勒克图斯杀之（293年），君士坦提乌斯收复不列颠（296年）。', {'wikidata': 'Q680766'}),
    ('Battle of the Milvian Bridge', '米尔维安大桥战役', 'evt.battle', 312, 312, [(REM, 'party', '')], 'Constantine defeated Maxentius outside Rome (28 October 312) under the Christian sign.', '君士坦丁于罗马城外以基督教标志击败马克森提乌斯（312年10月28日）。', {'wikidata': 'Q339321'}),
    ('Edict of Milan', '米兰敕令', 'evt.religious', 313, 313, [(REM, 'party', '')], 'Constantine and Licinius agreed on toleration for Christians and the return of church property.', '君士坦丁与李锡尼议定宽容基督徒并归还教会财产。', {'wikidata': 'Q180764'}),
    ('Battle of Chrysopolis', '克里索波利斯之役', 'evt.battle', 324, 324, [(REM, 'party', PH_)], 'Constantine defeated Licinius on the Bosporus (18 September 324) and became sole emperor.', '君士坦丁于博斯普鲁斯海峡击败李锡尼（324年9月18日），独掌帝国。', {'wikidata': 'Q1264908'}),
    ('Battle of Adrianople', '阿德里安堡战役', 'evt.battle', 378, 378, [(REM, 'party', '')], 'The Goths destroyed Valens\' army and killed the emperor (9 August 378).', '哥特人歼灭瓦伦斯之军并杀皇帝（378年8月9日）。', {'wikidata': 'Q192473'}),
    ('Edict of Thessalonica', '萨洛尼卡敕令', 'evt.conversion', 380, 380, [(REM, 'party', '')], 'Theodosius I, Gratian and Valentinian II made Nicene Christianity the religion of the empire (27 February 380).', '狄奥多西一世、格拉提安与瓦伦提尼安二世以尼西亚基督教为帝国宗教（380年2月27日）。', {'wikidata': 'Q1257878'}),
    ('Battle of the Frigidus', '冷河战役', 'evt.battle', 394, 394, [(REM, 'party', '')], 'Theodosius I defeated Eugenius and Arbogast in the Julian Alps (September 394), the last war of the united empire.', '狄奥多西一世于尤利安阿尔卑斯山击败尤根尼乌斯与阿博加斯特（394年9月），统一帝国之最后一战。', {'wikidata': 'Q836944'}),
    ('Sack of Rome (410)', '罗马之劫（410年）', 'evt.siege', 410, 410, [(WRE, 'party', '')], 'Alaric\'s Visigoths sacked Rome for three days (24 August 410), the first fall of the city to a foreign enemy in eight centuries.', '阿拉里克之西哥特人洗劫罗马三日（410年8月24日），八百年来该城首次陷于外敌。', {'wikidata': 'Q1463845'}),
    ('Vandal capture of Carthage', '汪达尔人攻取迦太基', 'evt.invasion', 439, 439, [(WRE, 'party', '')], 'Gaiseric took Carthage (19 October 439), depriving the West of the grain and taxes of Africa.', '盖萨里克攻取迦太基（439年10月19日），西部失阿非利加之谷物与税收。', {}),
    ('Sack of Rome (455)', '罗马之劫（455年）', 'evt.siege', 455, 455, [(WRE, 'party', '')], 'The Vandals sacked Rome for two weeks after the murder of Petronius Maximus.', '佩特罗尼乌斯·马克西穆斯遇害后汪达尔人洗劫罗马两周。', {'wikidata': 'Q1463832'}),
    ('Deposition of Romulus Augustulus', '罗慕路斯·奥古斯图卢斯被废', 'evt.coup', 476, 476, [(WRE, 'party', PH_), (ODO, 'party', '')], 'Odoacer, proclaimed king by the federate troops, deposed Romulus Augustulus at Ravenna (4 September 476) and sent the imperial regalia to Constantinople.', '为同盟军拥立为王之奥多亚克于拉韦纳废罗慕路斯·奥古斯图卢斯（476年9月4日），并将帝王徽章送往君士坦丁堡。', {'wikidata': 'Q4350094'}),
    ('Murder of Julius Nepos', '尤利乌斯·尼波斯遇刺', 'evt.assassination', 480, 480, [(WRE, 'party', EN_)], 'Nepos was killed near Salona by his officers Ovida and Viator (9 May 480); Zeno ended the separate western court.', '尼波斯于萨罗纳附近为部将奥维达与维亚托尔所杀（480年5月9日）；芝诺终止独立之西部朝廷。', {'source': W + ';' + DIR_NEP + ';' + BR_NEP}),
    ('Council of Chalcedon', '迦克墩公会议', 'evt.religious', 451, 451, [(BYZ, 'party', '')], 'The fourth ecumenical council, called by Marcian, defined Christ in two natures; the Miaphysite churches of Egypt and Syria rejected it.', '马尔西安召集之第四次大公会议界定基督二性；埃及与叙利亚之一性论教会不予接受。', {'wikidata': 'Q170531'}),
    ('Nika riots', '尼卡暴动', 'evt.revolt', 532, 532, [(BYZ, 'party', '')], 'The circus factions rose against Justinian and burned much of Constantinople; Belisarius killed some 30,000 in the Hippodrome.', '竞技党起事反对查士丁尼并焚毁君士坦丁堡大部；贝利萨留于竞技场杀约三万人。', {'wikidata': 'Q162665'}),
    ('Vandalic War', '汪达尔战争', 'evt.war', 533, 534, [(BYZ, 'party', '')], 'Belisarius destroyed the Vandal kingdom and restored Africa to the empire.', '贝利萨留灭汪达尔王国，阿非利加重归帝国。', {'wikidata': 'Q1136575'}),
    ('Gothic War (535–554)', '哥特战争（535—554年）', 'evt.war', 535, 554, [(BYZ, 'party', '')], 'Belisarius and Narses reconquered Italy from the Ostrogoths in a long war that devastated the peninsula.', '贝利萨留与纳尔塞斯经长期战争自东哥特人手中收复意大利，半岛残破。', {'wikidata': 'Q477973'}),
    ('Plague of Justinian', '查士丁尼大瘟疫', 'evt.epidemic', 541, 549, [(BYZ, 'affected', '')], 'Bubonic plague reached Constantinople in 542 and killed a large part of the population; it recurred for two centuries.', '腺鼠疫于542年传至君士坦丁堡，致大量人口死亡；此后两百年间反复爆发。', {'wikidata': 'Q821711', 'certainty': 'probable'}),
    ('Siege of Constantinople (674–678)', '君士坦丁堡之围（674—678年）', 'evt.siege', 674, 678, [(BYZ, 'party', '')], 'The Umayyad blockade of the capital failed; Greek fire destroyed the Arab fleet.', '倭马亚王朝对都城之封锁失败；希腊火焚毁阿拉伯舰队。', {'wikidata': 'Q399482', 'certainty': 'probable'}),
    ('Byzantine Iconoclasm', '圣像破坏运动（拜占庭）', 'evt.religious', 726, 843, [(BYZ, 'party', '')], 'The emperors banned the veneration of icons (726/730–787 and 815–843) until Theodora restored them (843).', '诸帝禁止崇敬圣像（726/730—787年与815—843年），至狄奥多拉恢复之（843年）。', {'wikidata': 'Q1018769'}),
    ('Battle of Kleidion', '克雷迪昂之战', 'evt.battle', 1014, 1014, [(BYZ, 'party', '')], 'Basil II destroyed Samuel\'s Bulgarian army (29 July 1014); Bulgaria was annexed by 1018.', '巴西尔二世歼灭萨穆伊尔之保加利亚军（1014年7月29日）；至1018年吞并保加利亚。', {'wikidata': 'Q584047'}),
    ('East–West Schism', '东西教会大分裂', 'evt.religious', 1054, 1054, [(BYZ, 'party', '')], 'The papal legates and Patriarch Michael Keroularios excommunicated each other (July 1054).', '教宗使节与牧首米海尔·凯鲁拉留斯相互绝罚（1054年7月）。', {'wikidata': 'Q51648'}),
    ('Byzantine civil war of 1341–1347', '1341—1347年拜占庭内战', 'evt.civil_war', 1341, 1347, [(BYZ, 'party', '')], 'John VI Kantakouzenos fought the regency of Anna of Savoy, with Serbian and Turkish allies, and entered Constantinople as co-emperor (1347).', '约翰六世·坎塔库泽努斯借塞尔维亚与突厥之助对抗萨伏伊的安娜之摄政，以共治皇帝身份入君士坦丁堡（1347年）。', {'wikidata': 'Q2658255'}),
    ('Capture of Gallipoli (1354)', '奥斯曼人取加里波利（1354年）', 'evt.invasion', 1354, 1354, [(BYZ, 'affected', ''), (OTT, 'party', '')], 'After an earthquake the Ottomans under Süleyman Pasha occupied Gallipoli, their first base in Europe.', '地震之后苏莱曼帕夏所率奥斯曼人占据加里波利，为其在欧洲之首个据点。', {'wikidata': 'Q916266'}),
    ('Treaty of Gallipoli', '加里波利条约', 'evt.treaty', 1403, 1403, [(BYZ, 'party', ''), (OTT, 'party', '')], 'Süleyman Çelebi freed Byzantium from tribute and returned Thessalonica and the coast of Thrace (January/February 1403).', '苏莱曼·切莱比免拜占庭之贡，归还塞萨洛尼基与色雷斯沿岸（1403年1/2月）。', {'wikidata': 'Q3997898', 'source': W + ';' + NEC_VAS}),
    ('Council of Florence', '佛罗伦萨大公会议', 'evt.religious', 1439, 1439, [(BYZ, 'party', '')], 'John VIII and the patriarch accepted union with Rome (6 July 1439), rejected at home.', '约翰八世与牧首接受与罗马合一（1439年7月6日），国内拒之。', {'wikidata': 'Q321032'})]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    kw = dict(kw); src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))
# existing events: phase boundaries, start and end
for eid, pid_, role, marks in [('E04743', REM, 'party', ST_), ('E02952', REM, 'party', PH_), ('E03165', BYZ, 'party', PH_), ('E03168', BYZ, 'party', PH_),
                                ('E03442', BYZ, 'party', EN_), ('E04091', WRE, 'party', '')]:
    d.link_event(eid, pid_, role, marks, source=W)

# ------------------------------------------------------------------ 8. flags (§7c, strict): the Palaiologan banner (depicted); none attested for the Roman and Western empires (the vexilla and the labarum are military standards)
d.add_flag(BYZ, start='1320', end='1453', start_precision='circa', commons_file='Byzantine imperial flag, 14th century according to portolan charts.svg',
           name_en='Imperial banner with the tetragrammatic cross', name_zh='四β十字皇帝旗', evidence='depicted', certainty='disputed', source=W + ';' + FOTW_BYZ,
           note_en='The cross with four letters beta, which pseudo-Kodinos calls the customary imperial banner (basilikon phlamoulon), marks Constantinople and other Byzantine cities on Western portolan charts from Pietro Vesconte\'s (c. 1320) to Guillem Soler\'s (c. 1380) (enwiki "Byzantine flags and insignia"; FOTW); depicted by others, so `disputed`; the double-headed eagle was a dynastic emblem, not a flag',
           note_zh='带四个β字母之十字，伪科迪诺斯称之为惯用之皇帝旗（basilikon phlamoulon），西方波特兰海图自彼得罗·韦斯康特（约1320年）至吉列姆·索莱尔（约1380年）以之标示君士坦丁堡等拜占庭城市（英文维基“拜占庭旗帜与徽章”；FOTW）；仅见于他者描绘，故为`disputed`；双头鹰为王朝徽记而非旗帜')

# ------------------------------------------------------------------ 9. administrations (W10): none. The empires' ends pass their land to polities in the data (395: P00176 and P00191; 476/480: the Kingdom of Odoacer, P00221; 1453: the Ottomans);
# the Byzantine provinces over other polities' land (screening C044) are entered in the batches of those polities (B6, B7, B12, B13)

# ------------------------------------------------------------------ 10. records (exclusions.csv; D7 a)
X_MAR = d.add_exclusion(name_en='Dalmatia under Marcellinus (454–468)', name_zh='马塞利努斯治下之达尔马提亚（454—468年）', start='454', end='468', region_id=SE, outcome='i3',
                        related_polity_id=WRE, source=W + ';' + EBS_DAL,
                        reason_en=('Tested (S255, screening C042; D7 a): Marcellinus, a Roman commander (comes rei militaris) in Dalmatia, refused obedience after Aetius\' murder (454) and held the '
                                   'province with its fleet at Salona, Hunnic troops and the arms factory, "independently from, and under" six emperors (enwiki); he served Majorian against '
                                   'the Vandals, accepted Anthemius as patrician and was murdered in Sicily (468). He proclaimed no state and took no imperial title: a Roman command '
                                   'held against the court, as the insurgent administrations of the S151 R6 note (I3). His nephew Nepos inherited the command and ruled Dalmatia as '
                                   'western emperor from 475 (P00191, D3 a). Under D7 b added as a polity 454–468.'),
                        reason_zh=('已检验（S255，筛选C042；D7 a）：马塞利努斯为达尔马提亚之罗马将领（comes rei militaris），埃提乌斯遇害（454年）后拒不从命，凭萨罗纳舰队、匈人部队与兵器作坊据有该省，'
                                   '“既独立于又臣属于”六位皇帝（英文维基）；其曾为马约里安征汪达尔人，受安提米乌斯封为显贵，468年于西西里遇害。其未宣布建国、未称帝：为对抗朝廷之罗马统帅部，'
                                   '同S151 R6注之叛乱行政（I3）。其甥尼波斯继承其统帅权，475年起以西部皇帝身份统治达尔马提亚（P00191，D3 a）。依D7 b则作为政权于454—468年录入。'))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-21)
d.set_crosswalk(REM, 'Roman Empire', relation='same', wikidata='Q12544',
                note_en='Snapshots 31 BCE–394 CE (1,692.6 thousand km² in 31 BCE to 5,263.2 in 117–126; date_check: Cliopatria starts in 31 BCE, the polity in 27 BCE; its Wikidata item Q12544 is the Byzantine Empire\'s, the polity\'s is Q2277); 261–269 without the Gallic and Palmyrene secessions',
                note_zh='快照前31年至394年（前31年169.26万平方公里至117—126年526.32万；date_check：Cliopatria始于前31年，本政权始于前27年；其维基数据Q12544属拜占庭帝国，本政权为Q2277）；261—269年不含高卢与帕尔米拉之分立', source=CLIO)
d.set_crosswalk(REM, 'Gallic Empire', relation='contains', wikidata='Q273025',
                note_en='Snapshots 261–282 (712.5 thousand km²; date_check: the Gallic Empire ended in 274, Cliopatria keeps it to 282); part of the polity as a rival government (S217 R3 a, D4 a)',
                note_zh='快照261—282年（71.25万平方公里；date_check：高卢帝国终于274年，Cliopatria延至282年）；作为对立政府属本政权（S217 R3 a，D4 a）', source=CLIO)
d.set_crosswalk(WRE, 'Western Roman Empire', relation='same', wikidata='Q42834',
                note_en='Snapshots 395–475 (2,132.7 thousand km² in 395 to 615.8 in 469–475; date_check: the polity ends in 480 with Nepos at Salona, D3 a)',
                note_zh='快照395—475年（395年213.27万平方公里至469—475年61.58万；date_check：本政权终于480年，尼波斯在萨罗纳，D3 a）', source=CLIO)
d.set_crosswalk(BYZ, 'Eastern Roman Empire', relation='contains', wikidata='Q12544',
                note_en='Snapshots 395–632 (1,763.1–2,602.8 thousand km²); Cliopatria divides the empire at 633', note_zh='快照395—632年（176.31万至260.28万平方公里）；Cliopatria于633年分开', source=CLIO)
d.set_crosswalk(BYZ, 'Byzantine Empire', relation='contains', wikidata='Q112039853',
                note_en='Snapshots 633–1474 (2,337.6 thousand km² in 633 to 0.8 in 1468–1474; date_check: Cliopatria continues after 1453 and draws 4.3 in 1206–1226 for the Latin period)',
                note_zh='快照633—1474年（633年233.76万平方公里至1468—1474年0.08万；date_check：Cliopatria延至1453年后，并于1206—1226年拉丁时期绘4.3）', source=CLIO)
d.set_crosswalk(BYZ, 'Nicaean Empire', relation='contains', wikidata='Q181254',
                note_en='Snapshots 1206–1278 (93.3–242.7 thousand km²; date_check: the Nicaean phase ends in 1261, D2 a)', note_zh='快照1206—1278年（9.33万至24.27万平方公里；date_check：尼西亚阶段终于1261年，D2 a）', source=CLIO)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Roman Empire, Principate (rubric §5 no. 20, P00142-01: S S S A A B, kept with its lines); Abbasid Caliphate 810–861 (no. 10: S B S A A A);
# Ottoman Empire 1451–1683 (no. 11: A S A B A B); Republic of Venice 1205–1508 (no. 21: A B A B A B); Western Qin (no. 6: C C C C C C, a typical small state).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
RT = {REM: [
    CC(g('S', 'A Mediterranean-wide market with a single currency, trading with India and China.', '环地中海统一市场与货币，贸易远及印度与中国。'),
       g('S', 'Legions held frontiers on three continents for two centuries.', '军团据守三大洲边疆两百年。'),
       g('S', 'Latin, Roman law and Greco-Roman culture formed the European civilisational sphere.', '拉丁语、罗马法与希腊—罗马文化构成欧洲文明圈。'),
       g('A', 'Concrete, aqueducts, roads and the Pantheon dome put Roman engineering at the world frontier.', '混凝土、引水渠、道路与万神殿穹顶使罗马工程居世界前沿。'),
       g('A', 'Provincial administration and jurisprudence; no fixed rule of succession counts against.', '行省治理与法学成熟；皇位继承无定制为减分项。'),
       g('B', 'Grain dole and public baths in cities; widespread slavery and poor rural conditions.', '城市有粮食配给与公共浴场；奴隶制普遍，乡村困苦。')),
    CC(g('A', 'The integrated Mediterranean economy held, though the denarius was debased.', '环地中海经济仍完整，然第纳尔银币贬值。'),
       g('B', 'Commodus ended the Marcomannic war by treaty; civil war followed in 193.', '康茂德以和约结束马科曼尼战争；193年随即内战。'),
       g('A', 'Galen\'s medicine and the jurists of the Antonine school.', '盖伦之医学与安敦尼时代之法学家。'),
       g('A', 'Roman engineering unchanged: aqueducts, roads and baths maintained.', '罗马工程如旧：引水渠、道路与浴场维持。'),
       g('C', 'Commodus\' misrule, his murder and the auction of the throne (193).', '康茂德之失政、遇刺与帝位拍卖（193年）。'),
       g('B', 'The grain dole continued; the Antonine plague\'s losses lingered.', '粮食配给延续；安东尼大瘟疫之损失犹存。')),
    CC(g('A', 'Mediterranean trade continued; army pay raises drove debasement.', '地中海贸易延续；军饷增加导致货币贬值。'),
       g('A', 'Severus sacked Ctesiphon (198) and added Mesopotamia; Britain campaigns.', '塞维鲁攻破泰西封（198年）并设美索不达米亚省；征不列颠。'),
       g('A', 'Papinian, Ulpian and Paul, the classics of Roman law.', '帕比尼安、乌尔比安与保卢斯，罗马法之经典。'),
       g('A', 'The Baths of Caracalla and the Septizodium.', '卡拉卡拉浴场与七层殿。'),
       g('B', 'Military monarchy; citizenship for all free inhabitants (212).', '军事君主制；全体自由居民获公民权（212年）。'),
       g('B', 'Citizenship widened; the soldiers\' privileges grew.', '公民权扩大；士兵特权增长。')),
    CC(g('C', 'Silver coinage debased and trade disrupted by war and inflation.', '银币贬值，战争与通胀扰乱贸易。'),
       g('C', 'Decius killed by the Goths (251); Valerian captured by Shapur (260).', '德西乌斯为哥特人所杀（251年）；瓦勒良为沙普尔所俘（260年）。'),
       g('B', 'Plotinus\' Neoplatonism; Origen and Cyprian in the church.', '普罗提诺之新柏拉图主义；教会中之奥利金与西普里安。'),
       g('B', 'Roman technology maintained; little new building.', '罗马技术得以维持；新建甚少。'),
       g('D', 'Nine emperors in 25 years, most murdered by their troops.', '二十五年间九帝更替，多为士兵所杀。'),
       g('C', 'The Plague of Cyprian (from 249) and Decius\' persecution.', '西普里安瘟疫（249年起）与德西乌斯之迫害。')),
    CC(g('C', 'The antoninianus nearly worthless; trade broke along the frontiers.', '安东尼尼安努斯几近无值；边疆贸易断绝。'),
       g('B', 'Claudius II beat the Goths at Naissus (268); Aurelian recovered East and West.', '克劳狄乌斯二世于奈苏斯败哥特人（268年）；奥勒良收复东西。'),
       g('C', 'Plotinus\' last years; little Latin literature.', '普罗提诺之晚年；拉丁文学寥寥。'),
       g('B', 'The Aurelian Walls of Rome (from 271).', '罗马之奥勒良城墙（271年起）。'),
       g('C', 'Gallienus\' army reforms, but the empire split into three.', '伽利埃努斯之军事改革，然帝国一分为三。'),
       g('C', 'Invasions, plague and the sack of Gaulish and Balkan towns.', '入侵、瘟疫与高卢及巴尔干城镇遭劫。')),
    CC(g('B', 'Aurelian\'s coinage reform (274) restored a stable currency.', '奥勒良之币制改革（274年）恢复稳定货币。'),
       g('A', 'Probus cleared Gaul of the Germans; Carus took Ctesiphon (283).', '普罗布斯肃清高卢之日耳曼人；卡鲁斯攻取泰西封（283年）。'),
       g('C', 'Little literature survives from these years.', '此期文学存世甚少。'),
       g('B', 'The Aurelian Walls completed; frontier forts rebuilt.', '奥勒良城墙竣工；重建边堡。'),
       g('C', 'Four emperors in ten years, each murdered by his soldiers.', '十年间四帝更替，皆为士兵所杀。'),
       g('C', 'Towns walled and reduced after the invasions.', '入侵之后城镇筑墙并收缩。')),
    CC(g('B', 'Diocletian\'s tax census and the Edict on Maximum Prices (301).', '戴克里先之税籍普查与《最高价格敕令》（301年）。'),
       g('A', 'Galerius beat Persia; the peace of Nisibis (298) gained five provinces.', '伽列里乌斯败波斯；尼西比斯和约（298年）得五省。'),
       g('B', 'Lactantius; the palace at Split; Neoplatonist philosophy.', '拉克坦提乌斯；斯普利特宫殿；新柏拉图哲学。'),
       g('B', 'The Baths of Diocletian, the largest of Rome.', '戴克里先浴场，罗马最大。'),
       g('A', 'The Tetrarchy, a hundred provinces in twelve dioceses, separate civil and military posts.', '四帝共治，十二管区百余行省，军政分离。'),
       g('C', 'The Great Persecution (303) and heavy taxation.', '大迫害（303年）与重税。')),
    CC(g('B', 'Constantine\'s gold solidus (c. 309) began a stable currency.', '君士坦丁之苏勒德斯金币（约309年）开启稳定货币。'),
       g('B', 'Civil wars among the Augusti; the Rhine frontier held.', '诸奥古斯都内战；莱茵河边疆守住。'),
       g('B', 'Lactantius and Eusebius; the Arch of Constantine.', '拉克坦提乌斯与优西比乌；君士坦丁凯旋门。'),
       g('B', 'The Basilica of Maxentius and Constantine, the last great vault of Rome.', '马克森提乌斯与君士坦丁巴西利卡，罗马最后之巨拱。'),
       g('C', 'Rival Augusti and civil war after the Tetrarchy broke down.', '四帝共治瓦解后诸奥古斯都相争内战。'),
       g('B', 'Toleration for Christians by the Edict of Milan (313).', '《米兰敕令》（313年）宽容基督徒。')),
    CC(g('A', 'The solidus held its value for seven centuries; Constantinople built.', '苏勒德斯金币保值七百年；营建君士坦丁堡。'),
       g('A', 'Danube victories, Julian at Strasbourg (357); the Persian war ended in defeat (363).', '多瑙河之胜，尤利安于斯特拉斯堡（357年）；波斯之战以败告终（363年）。'),
       g('A', 'Council of Nicaea (325), Eusebius, Athanasius; the first great churches.', '尼西亚公会议（325年）、优西比乌、亚他那修；首批大教堂。'),
       g('B', 'New capital with churches, walls and the Hippodrome rebuilt.', '新都之教堂、城墙与竞技场。'),
       g('A', 'Praetorian prefectures, the court bureaucracy and the field army.', '大区制、宫廷官僚与野战军。'),
       g('B', 'Church charity and the grain dole of Constantinople.', '教会慈善与君士坦丁堡之粮食配给。')),
    CC(g('B', 'Heavy taxes for the army; the solidus kept its value.', '为军费征重税；苏勒德斯保值。'),
       g('C', 'Valentinian held the Rhine; Valens and his army died at Adrianople (378).', '瓦伦提尼安守住莱茵河；瓦伦斯与其军死于阿德里安堡（378年）。'),
       g('B', 'Ammianus\' generation; Basil of Caesarea and the Cappadocians.', '阿米亚努斯一代；凯撒利亚的巴西尔与卡帕多西亚诸教父。'),
       g('B', 'Frontier forts and the aqueduct of Valens at Constantinople.', '边堡与君士坦丁堡之瓦伦斯引水渠。'),
       g('B', 'Two brothers ruled West and East; Procopius\' revolt suppressed.', '兄弟分治东西；平普罗科皮乌斯之乱。'),
       g('C', 'The Gothic refugees\' famine and revolt in Thrace.', '哥特难民于色雷斯之饥荒与叛乱。')),
    CC(g('B', 'Recovery in the East; the West burdened by war.', '东部复苏；西部为战事所累。'),
       g('B', 'Goths settled as federates (382); Maximus and Eugenius defeated.', '哥特人作为同盟者定居（382年）；击败马克西穆斯与尤根尼乌斯。'),
       g('A', 'Nicene Christianity established; Ambrose, Jerome, Gregory of Nazianzus.', '尼西亚基督教确立；安布罗斯、哲罗姆、拿先斯的格列高利。'),
       g('B', 'The Theodosian forum and obelisk at Constantinople.', '君士坦丁堡之狄奥多西广场与方尖碑。'),
       g('B', 'One emperor over both courts for the last time.', '最后一次由一帝统辖两朝。'),
       g('B', 'Church charity and city grain doles; pagan cults suppressed.', '教会慈善与城市粮食配给；禁绝异教祭祀。'))],
  WRE: [
    CC(g('C', 'The Rhine crossing (406) and the sack of Rome ruined western provinces.', '蛮族渡莱茵河（406年）与罗马被劫毁坏西部诸省。'),
       g('D', 'Rome sacked (410), Britain abandoned, Visigoths settled in Aquitaine.', '罗马被劫（410年），弃不列颠，西哥特人定居阿基坦。'),
       g('B', 'Augustine\'s City of God; Claudian\'s poetry; Jerome\'s Vulgate.', '奥古斯丁《上帝之城》；克劳狄安之诗；哲罗姆之《武加大译本》。'),
       g('C', 'Roman technology maintained in Italy and Gaul.', '意大利与高卢维持罗马技术。'),
       g('C', 'Stilicho executed (408); usurpers in Britain, Gaul and Rome.', '斯提利科被处决（408年）；不列颠、高卢与罗马迭起篡位者。'),
       g('D', 'Famine and slaughter in the sack of Rome and the invasions.', '罗马被劫与入侵中之饥荒与杀戮。')),
    CC(g('C', 'The loss of Africa (439) cut the West\'s grain and tax base.', '失阿非利加（439年）断西部之粮税根本。'),
       g('B', 'Aetius checked Attila at the Catalaunian Plains (451).', '埃提乌斯于卡塔隆平原阻阿提拉（451年）。'),
       g('B', 'Augustine\'s last works; Salvian and Prosper of Aquitaine.', '奥古斯丁晚年著作；萨尔维安与阿基坦的普罗斯珀。'),
       g('C', 'The mosaics of Ravenna; no new techniques.', '拉韦纳之马赛克；无新技术。'),
       g('C', 'The court ruled by regents and generals.', '朝政由摄政与将领把持。'),
       g('C', 'Peasants fled taxes; the Bagaudae revolts in Gaul.', '农民逃税；高卢之巴高达起义。')),
    CC(g('D', 'Italy without Africa\'s revenues; the treasury exhausted by 468.', '意大利失阿非利加之税入；468年国库耗尽。'),
       g('D', 'Rome sacked by the Vandals (455); the fleet lost at Cape Bon (468).', '罗马为汪达尔人所劫（455年）；舰队覆没于邦角（468年）。'),
       g('C', 'Sidonius Apollinaris\' letters and poems.', '西多尼乌斯·阿波利纳里斯之书信与诗作。'),
       g('C', 'No new works; aqueducts and walls decayed.', '无新工程；引水渠与城墙荒废。'),
       g('D', 'Nine emperors in 21 years, most set up or killed by Ricimer.', '二十一年间九帝，多为里西梅尔所立所杀。'),
       g('D', 'Sacks, famine and the flight of the landowners.', '劫掠、饥荒与地主出逃。')),
    CC(g('C', 'One province with the arms factory and naval arsenal at Salona.', '一省之地，萨罗纳有兵器作坊与海军船坞。'),
       g('D', 'No campaign; Nepos was killed by his own officers.', '无征战；尼波斯为部将所杀。'),
       g('C', 'A provincial court without known works.', '行省朝廷，无可考之著作。'),
       g('C', 'Roman technology of the province.', '行省之罗马技术。'),
       g('D', 'A rump court recognised by Zeno but ignored by Odoacer.', '残余朝廷，芝诺承认而奥多亚克漠视。'),
       g('C', 'Dalmatia spared the invasions of Italy.', '达尔马提亚免于意大利所遭之入侵。'))],
  BYZ: [
    CC(g('A', 'The gold solidus; Marcian left a reserve of 100,000 pounds of gold.', '苏勒德斯金币；马尔西安留下十万磅黄金储备。'),
       g('B', 'The walls held, but the Huns were paid tribute (from 422).', '城墙守住，然向匈人纳贡（422年起）。'),
       g('A', 'The Theodosian Code (438), the university (425) and Chalcedon (451).', '《狄奥多西法典》（438年）、大学（425年）与迦克墩（451年）。'),
       g('A', 'The Theodosian Walls, the strongest fortifications of the age.', '狄奥多西城墙，当时最坚固之城防。'),
       g('A', 'A salaried bureaucracy and codified law under civilian ministers.', '文官大臣治下之受薪官僚与成文法典。'),
       g('B', 'Church hospitals and the grain dole of Constantinople.', '教会医院与君士坦丁堡之粮食配给。')),
    CC(g('A', 'Anastasius\' tax reforms left 320,000 pounds of gold.', '阿纳斯塔西乌斯之税制改革留下三十二万磅黄金。'),
       g('B', 'The Vandal expedition failed (468); the Isaurian war won.', '远征汪达尔失败（468年）；伊苏里亚战争获胜。'),
       g('B', 'Monophysite controversy; the Henotikon (482).', '一性论之争；《联合敕令》（482年）。'),
       g('B', 'The Long Walls of Thrace.', '色雷斯长城。'),
       g('A', 'Anastasius\' fiscal administration and coinage reform (498).', '阿纳斯塔西乌斯之财政管理与币制改革（498年）。'),
       g('B', 'The chrysargyron tax abolished (498).', '废除金银税（498年）。')),
    CC(g('A', 'The silk industry begun; Mediterranean trade under one rule again.', '始兴丝织业；地中海贸易复归一统。'),
       g('S', 'Belisarius and Narses reconquered Africa, Italy and southern Spain.', '贝利萨留与纳尔塞斯收复阿非利加、意大利与西班牙南部。'),
       g('S', 'The Corpus Juris Civilis and Hagia Sophia, models for later Europe.', '《民法大全》与圣索菲亚大教堂，后世欧洲之典范。'),
       g('A', 'Hagia Sophia\'s dome, the largest of its time.', '圣索菲亚大教堂之穹顶，当时最大。'),
       g('A', 'Codified law and reformed provinces, but the Nika riots (532).', '法典编纂与行省改革，然有尼卡暴动（532年）。'),
       g('C', 'The plague of 541 killed perhaps a quarter of the people.', '541年瘟疫或致四分之一人口死亡。')),
    CC(g('B', 'War costs and the plague\'s return strained the treasury.', '战费与瘟疫复发使国库吃紧。'),
       g('C', 'Lombards took most of Italy; Avars and Slavs crossed the Danube.', '伦巴第人取意大利大部；阿瓦尔人与斯拉夫人渡多瑙河。'),
       g('B', 'Maurice\'s Strategikon; Evagrius\' history.', '莫里斯之《战略》；埃瓦格里乌斯之史书。'),
       g('B', 'Military manuals and fortifications in the Balkans.', '兵书与巴尔干之城防。'),
       g('C', 'Maurice\'s exarchates, then Phocas\' coup and purges (602).', '莫里斯之总督区，继以福卡斯政变与清洗（602年）。'),
       g('C', 'Plague, Balkan raids and Phocas\' terror.', '瘟疫、巴尔干之劫掠与福卡斯之恐怖。')),
    CC(g('B', 'Egypt and Syria lost; the economy shrank to Anatolia and the islands.', '失埃及与叙利亚；经济收缩至安纳托利亚与海岛。'),
       g('A', 'Heraclius defeated Persia (627); Greek fire saved the capital (674–678).', '希拉克略败波斯（627年）；希腊火保全都城（674—678年）。'),
       g('B', 'George of Pisidia; Maximus the Confessor.', '皮西迪亚的乔治；忏悔者马克西穆斯。'),
       g('A', 'Greek fire (c. 672), a weapon no rival could copy.', '希腊火（约672年），敌国无法仿制之武器。'),
       g('B', 'The themes and Greek as the language of government.', '军区制与以希腊语为政府语言。'),
       g('C', 'War, plague and the loss of the eastern cities.', '战争、瘟疫与东方城市之丧失。')),
    CC(g('C', 'Lost Carthage; trade and coinage contracted.', '失迦太基；贸易与铸币收缩。'),
       g('C', 'Carthage lost (698); Arab raids into Anatolia.', '失迦太基（698年）；阿拉伯人侵入安纳托利亚。'),
       g('C', 'Few works survive from these years.', '此期作品存世甚少。'),
       g('B', 'Greek fire and the walls kept the capital.', '希腊火与城墙保全都城。'),
       g('D', 'Seven emperors in 22 years, mutilated and deposed.', '二十二年间七帝，遭劓刑与废黜。'),
       g('C', 'Purges and revolts in the capital and the themes.', '都城与军区之清洗与叛乱。')),
    CC(g('B', 'Recovery in Anatolia; the solidus kept its value.', '安纳托利亚复苏；苏勒德斯保值。'),
       g('A', 'Leo III repelled the siege of 717–718; Constantine V beat the Bulgars.', '利奥三世击退717—718年之围；君士坦丁五世败保加尔人。'),
       g('B', 'The icon controversy; John of Damascus\' defence of images.', '圣像之争；大马士革的约翰为圣像辩护。'),
       g('B', 'Greek fire and the aqueduct of Valens restored (766).', '希腊火与重修瓦伦斯引水渠（766年）。'),
       g('B', 'The Ecloga law code (741) and the theme system.', '《法律选编》（741年）与军区制。'),
       g('C', 'Iconoclast persecution and the plague of 747.', '圣像破坏之迫害与747年瘟疫。')),
    CC(g('B', 'Nikephoros\' tax reforms restored the treasury.', '尼基弗鲁斯之税制改革充实国库。'),
       g('C', 'Nikephoros killed by Krum at Pliska (811); defeat at Versinikia (813).', '尼基弗鲁斯于普利斯卡为克鲁姆所杀（811年）；败于韦尔西尼基亚（813年）。'),
       g('B', 'Theodore the Studite and monastic reform.', '斯图迪奥斯的狄奥多尔与修道改革。'),
       g('B', 'Byzantine technology maintained.', '维持拜占庭技术。'),
       g('C', 'Three emperors in eleven years; Leo V murdered (820).', '十一年间三帝；利奥五世遇害（820年）。'),
       g('C', 'Bulgar raids on Thrace; Iconoclasm renewed (815).', '保加尔人劫掠色雷斯；圣像破坏复起（815年）。')),
    CC(g('B', 'Stable coinage; Theophilos\' building in the capital.', '币值稳定；狄奥菲洛斯于都城之营建。'),
       g('B', 'Amorium sacked (838); victory at Lalakaon (863); Crete and Sicily lost.', '阿莫里乌姆被劫（838年）；拉拉卡翁之胜（863年）；失克里特与西西里。'),
       g('A', 'Leo the Mathematician, Photios, and Cyril and Methodius\' Slavonic mission.', '数学家利奥、佛提乌，西里尔与美多德之斯拉夫传教。'),
       g('B', 'Leo the Mathematician\'s optical telegraph.', '数学家利奥之烽火传讯系统。'),
       g('B', 'The Magnaura school and the restoration of the icons (843).', '马格瑙拉学校与恢复圣像（843年）。'),
       g('B', 'Peace in the Church after 843.', '843年后教会安宁。')),
    CC(g('A', 'Constantinople the richest city of Christendom; guild regulation.', '君士坦丁堡为基督教世界最富之城；行会规章。'),
       g('A', 'Kourkouas took Melitene (934); Crete recovered (961).', '库尔库阿斯取梅利泰内（934年）；收复克里特（961年）。'),
       g('A', 'The Macedonian Renaissance: Photios, Constantine VII\'s encyclopaedias.', '马其顿文艺复兴：佛提乌、君士坦丁七世之类书。'),
       g('B', 'Greek fire and the mechanical throne of the Magnaura.', '希腊火与马格瑙拉之机械宝座。'),
       g('A', 'The Basilika law code and the Book of the Eparch.', '《帝国法典》与《市政官书》。'),
       g('B', 'Laws protecting smallholders against the powerful (from 922).', '保护小农抵御权贵之法（922年起）。')),
    CC(g('A', 'Basil II left 200,000 pounds of gold in the treasury.', '巴西尔二世留下二十万磅黄金于国库。'),
       g('S', 'Nikephoros II, John I and Basil II took Antioch, Cilicia and Bulgaria.', '尼基弗鲁斯二世、约翰一世与巴西尔二世取安条克、奇里乞亚与保加利亚。'),
       g('A', 'The conversion of the Rus\' (988) spread Byzantine Christianity north.', '罗斯皈依（988年）使拜占庭基督教北传。'),
       g('B', 'Heavy cavalry (kataphraktoi) and Greek fire.', '重骑兵（铁甲骑兵）与希腊火。'),
       g('A', 'Basil II curbed the magnates and annexed Bulgaria.', '巴西尔二世抑制权贵并吞并保加利亚。'),
       g('B', 'Land laws for smallholders; the allelengyon tax.', '保护小农之土地法；连带税。')),
    CC(g('A', 'Growing towns and trade, debasement from the 1040s.', '城镇与贸易增长，1040年代起货币贬值。'),
       g('B', 'Ani annexed (1045); the Normans advanced in Italy.', '吞并阿尼（1045年）；诺曼人于意大利推进。'),
       g('A', 'Michael Psellos and the refounded law school (1047).', '米海尔·普塞洛斯与重建之法学院（1047年）。'),
       g('B', 'Byzantine technology maintained.', '维持拜占庭技术。'),
       g('C', 'Zoe\'s husbands and court favourites; the army neglected.', '佐伊之诸夫与宫廷宠臣；军队废弛。'),
       g('B', 'Prosperous cities; the schism of 1054.', '城市繁荣；1054年分裂。')),
    CC(g('C', 'The nomisma debased to a fraction of its gold.', '诺米斯玛金币大幅贬值。'),
       g('D', 'Manzikert (1071), Bari lost (1071) and Anatolia overrun.', '曼齐刻尔特（1071年），失巴里（1071年），安纳托利亚沦陷。'),
       g('B', 'Psellos\' Chronographia; Attaleiates\' history.', '普塞洛斯《编年史》；阿塔莱阿特斯之史书。'),
       g('B', 'Byzantine technology maintained.', '维持拜占庭技术。'),
       g('D', 'Coups, civil wars and four emperors in 22 years.', '政变、内战，二十二年间四帝。'),
       g('C', 'Refugees from Anatolia; famine in the capital (1077).', '安纳托利亚难民；都城饥荒（1077年）。')),
    CC(g('A', 'Alexios\' hyperpyron (1092); Venetian and Pisan trade.', '阿莱克修斯之海佩伦金币（1092年）；威尼斯与比萨之贸易。'),
       g('A', 'Normans and Pechenegs beaten; western Anatolia recovered.', '击败诺曼人与佩切涅格人；收复安纳托利亚西部。'),
       g('A', 'Anna Komnene\'s Alexiad; the Komnenian churches and icons.', '安娜·科穆宁娜之《阿莱克修斯传》；科穆宁朝之教堂与圣像。'),
       g('B', 'Greek fire; the Pantokrator hospital.', '希腊火；全能者医院。'),
       g('B', 'The Komnenian family system and pronoia grants.', '科穆宁家族体制与普罗尼亚封授。'),
       g('B', 'The Pantokrator hospital (1136) and orphanages.', '全能者医院（1136年）与孤儿院。')),
    CC(g('C', 'Venetian privileges and rebellions cut the revenue.', '威尼斯特权与叛乱削减税入。'),
       g('D', 'Bulgaria and Cyprus lost; Constantinople sacked (1204).', '失保加利亚与塞浦路斯；君士坦丁堡被劫（1204年）。'),
       g('B', 'Niketas Choniates\' history and Eustathios of Thessalonica.', '尼基塔斯·霍尼亚特斯之史书与塞萨洛尼基的尤斯塔修斯。'),
       g('C', 'No new techniques; the fleet allowed to decay.', '无新技术；舰队废弛。'),
       g('D', 'Blindings and coups among the Angeloi.', '安格洛斯家族间之刺瞎与政变。'),
       g('C', 'Riots and the massacre of the Latins (1182) before; the sack of 1204.', '先有暴乱与屠杀拉丁人（1182年）；继以1204年之劫。')),
    CC(g('B', 'John III\'s self-sufficient estates and treasury at Magnesia.', '约翰三世之自给庄园与马格尼西亚国库。'),
       g('A', 'Nicaea took Thrace and Macedonia, won Pelagonia (1259), regained the capital.', '尼西亚取色雷斯与马其顿，胜佩拉戈尼亚（1259年），收复都城。'),
       g('B', 'Nikephoros Blemmydes and Theodore II\'s learning.', '尼基弗鲁斯·布莱米德斯与狄奥多尔二世之学问。'),
       g('C', 'No new techniques recorded.', '无可考之新技术。'),
       g('B', 'John III Vatatzes\' administration and justice.', '约翰三世·瓦塔泽斯之治理与司法。'),
       g('B', 'John III\'s charity and care for the poor.', '约翰三世之慈善与济贫。')),
    CC(g('C', 'Genoa and Venice took the trade; the hyperpyron debased.', '热那亚与威尼斯掌控贸易；海佩伦贬值。'),
       g('C', 'Anatolia lost to the Turks; the Catalan Company ravaged Thrace.', '安纳托利亚失于突厥人；加泰罗尼亚兵团蹂躏色雷斯。'),
       g('A', 'The Palaiologan renaissance: Metochites, the Chora mosaics, Gregoras.', '帕里奥洛格斯文艺复兴：梅托希特斯、卡里耶清真寺马赛克、格里戈拉斯。'),
       g('B', 'Astronomy and scholarship; no military innovation.', '天文与学术；无军事革新。'),
       g('C', 'The civil war of the two Andronikoi (1321–1328).', '两安德洛尼卡之战（1321—1328年）。'),
       g('C', 'Peasants burdened by taxes and the Turkish raids.', '农民苦于重税与突厥人劫掠。')),
    CC(g('D', 'Civil war, plague and Genoese control of the customs.', '内战、瘟疫与热那亚控制关税。'),
       g('D', 'Gallipoli lost to the Ottomans (1354); Thrace overrun.', '加里波利失于奥斯曼人（1354年）；色雷斯沦陷。'),
       g('B', 'Gregory Palamas and Hesychasm; Kantakouzenos\' history.', '格列高利·帕拉马斯与静修主义；坎塔库泽努斯之史书。'),
       g('C', 'No new techniques.', '无新技术。'),
       g('D', 'Civil wars of 1341–1347 and 1352–1357.', '1341—1347年与1352—1357年之内战。'),
       g('D', 'The Black Death (1347) and the Zealot massacres in Thessalonica.', '黑死病（1347年）与塞萨洛尼基奋锐党之屠杀。')),
    CC(g('D', 'Tribute to the sultan; the city impoverished.', '向苏丹纳贡；都城贫困。'),
       g('D', 'Bayezid I besieged Constantinople for eight years.', '巴耶济德一世围君士坦丁堡八年。'),
       g('B', 'Demetrios Kydones; Manuel II\'s letters and dialogues.', '德米特里奥斯·基多涅斯；曼努埃尔二世之书信与对话。'),
       g('C', 'No new techniques.', '无新技术。'),
       g('D', 'Civil war of 1373–1379; emperors made by Ottoman favour.', '1373—1379年内战；皇帝凭奥斯曼之好恶而立。'),
       g('D', 'Famine during the siege of 1394–1402.', '1394—1402年围城中之饥荒。')),
    CC(g('D', 'A city-state economy of Constantinople and Thessalonica.', '君士坦丁堡与塞萨洛尼基之城邦经济。'),
       g('C', 'The Hexamilion built (1415); Murad II\'s siege repulsed (1422).', '修筑六里长墙（1415年）；击退穆拉德二世之围（1422年）。'),
       g('B', 'Plethon at Mistra; Manuel Chrysoloras teaching Greek in Italy.', '普莱东在米斯特拉；曼努埃尔·赫里索洛拉斯于意大利教授希腊语。'),
       g('C', 'No new techniques.', '无新技术。'),
       g('C', 'Manuel II\'s government and the despotate of the Morea.', '曼努埃尔二世之治理与摩里亚专制国。'),
       g('C', 'Relief from tribute; Thessalonica restored.', '免于纳贡；收复塞萨洛尼基。')),
    CC(g('D', 'Tribute to the sultan and a shrunken city.', '向苏丹纳贡，都城萎缩。'),
       g('D', 'Thessalonica lost (1430); Constantinople fell (1453).', '失塞萨洛尼基（1430年）；君士坦丁堡陷落（1453年）。'),
       g('A', 'Plethon and Bessarion brought Greek learning to the Italian Renaissance.', '普莱东与贝萨里翁将希腊学术带入意大利文艺复兴。'),
       g('C', 'Walls without cannon to match Mehmed II\'s.', '城墙无可与穆罕默德二世相敌之火炮。'),
       g('C', 'The Morea united by the despots; the Union of Florence divided the court.', '诸专制君主统一摩里亚；佛罗伦萨合一分裂朝廷。'),
       g('D', 'Plague, poverty and the sack of 1453.', '瘟疫、贫困与1453年之劫。'))]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in (REM, WRE, BYZ):
    rows = ph_rows(pid_)
    assert len(rows) == len(RT[pid_]), (pid_, len(rows), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows, RT[pid_]):
        rate(sid, gr, W_EMP)
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid_ in (REM, WRE, BYZ):
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in (REM, WRE, BYZ):
    print(pid_, 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted 2; totals', {p: len(d.rulers(p)) for p in (REM, WRE, BYZ)})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| record', X_MAR)
