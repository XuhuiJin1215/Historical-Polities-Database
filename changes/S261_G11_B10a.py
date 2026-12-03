"""S261 — S3-G11-B10a: al-Andalus to 1110 — the Emirate and Caliphate of Córdoba and the first-period taifas (standards v1.58; S250 screening
R3 a, batch plan B10a).
Treats the Emirate and Caliphate of Córdoba (P00316) and the nine legacy taifas (Badajoz, Dénia, Valencia, Almería, Granada, Zaragoza, Seville,
Toledo, Majorca), and tests singly (R3 a: F1 not reached; I1–I4, V1–V3) the first-period taifas of the screening's C063: sixteen added (Málaga,
Algeciras, the Jahwarid Córdoba, Murcia, Lleida, Tortosa, Albarracín, Alpuente, Niebla, Saltés and Huelva, Santa Maria do Algarve, Silves, Carmona,
Morón, Arcos, Ronda), the rest recorded (Mértola, Lisbon, Lorca, Molina i4; the Hudid appanages i4; Ibn Rashiq's Murcia defer). Every legacy ruler
row checked against the enwiki lists with Britannica, the Diccionario Biográfico Español, the Gran Enciclopèdia Catalana and the Tonegawa coin
catalogue (CSIC) as independent sources; re-phasing, dated attributes, codes, per-phase measures, events, the flag check (none attested), unions,
administrations (Umayyad and Almoravid al-Andalus), records, crosswalk (Cliopatria v0.21, cloned 2026-11-22) and ratings (rubric v2.1).
PROPOSED 2026-11-22 (S261). Report notes/sessions/2026-11-22-S261-G11-B10a.md. Templates: changes/S260_G11_B9b.py, changes/S259_G11_B9a.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Toledo's start: 'a' 1018, when Ismail ibn Dhi'l-Nun expelled the caliph's governor and the city was ruled by its notables, the Dhunnunids
     ruling from c. 1032 (a phase) | 'b' 1031 (the legacy start, from the end of the caliphate).
  D2 The Jahwarid Córdoba (1031–1070): 'a' a new polity: the notables abolished the caliphate and set up a council under Jahwar, a city state of
     the size of the other taifas | 'b' a last phase of P00316, extended to 1070.
  D3 Málaga 1073–1090 (Tamim): 'a' a second span of the Taifa of Málaga (a gap 1056–1073 under Granada), a separate Zirid line ruling the city
     after Badis' death | 'b' Tamim's Málaga an appanage of the Zirids of Granada, recorded i5_v3: Málaga ends 1056.
  D4 Lleida: 'a' one polity with two spans, 1046–1079 (Yusuf al-Muzaffar) and 1082–1102 (al-Mundhir and Sulayman, with Tortosa and Dénia to
     1090) | 'b' two polities.
  D5 The two taifas known by one or two rulers' names only (Saltés and Huelva, Santa Maria do Algarve): 'a' added (I3 sets no minimum, each had
     its own dynasty until Seville took it) | 'b' recorded i4.
  D6 Almería 1038–1041: 'a' a personal union with Valencia under Abd al-Aziz, who ruled Almería through Ma'n ibn Sumadih | 'b' a gap in Almería
     (annexed by Valencia) with a span 1041–1091.
  D7 Hisham II and the Amirid hajibs (976–1009): 'a' a dual monarchy (gov.mon.dual) with Almanzor, Abd al-Malik and Sanchuelo as effective rulers
     | 'b' Hisham II alone, gov.mon.

Run from the repo root:  python changes/S261_G11_B10a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S261')
DATE = '2026-11-22'
W = 'enwiki'
ES = 'eswiki'
SE = 'reg.south_europe'
CLIO = 'cliopatria'
COR, BAD, DEN, VAL, ALM, GRA, ZAR, SEV, TOL, MAJ = 'P00316', 'P00446', 'P00449', 'P00448', 'P00450', 'P00452', 'P00453', 'P00461', 'P00469', 'P00456'
CAST, LEON, ALMOR, UMAY, BCN, ARA, URG = 'P00486', 'P00304', 'P00478', 'P00286', 'P00326', 'P00470', 'P02140'
LEG = (COR, BAD, DEN, VAL, ALM, GRA, ZAR, SEV, TOL, MAJ)
TAG = ('S3-G11-B10a (S261): ', 'S3-G11-B10a（S261）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
EMIR, CALIPH, HAJIB, SHEIKH, REGT = 'title.emir', 'title.caliph', 'title.hajib', 'title.head_council_cordoba', 'title.regent_shezheng'
MON, RIV, RGT, EFF, HOS = 'monarch', 'rival_claimant', 'regent', 'effective_ruler', 'head_of_state'
X, CI, FL = 'exact', 'circa', 'floruit'

# ------------------------------------------------------------------ sources (2026-11-22)
S = dict(
    ESW=('eswiki', 'Spanish Wikipedia (es.wikipedia.org), articles read through the API', 'https://es.wikipedia.org/',
         'Read (S261): Taifa de Mértola, de Lorca, de Molina, de Tortosa, de Murcia, de Huelva, de Santa María del Algarve, de Lérida, de Ronda, de Lisboa (dates and rulers, cross-checks only; not an independent source).'),
    BR_AFT=('britannica_aftasid', 'Encyclopaedia Britannica, "Afṭasid dynasty" and "ʿUmar al-Mutawakkil" (britannica.com; read through search extracts, S261)', 'https://www.britannica.com/topic/Aftasid-dynasty',
            'Berber dynasty that ruled one of the party kingdoms at Badajoz (1022–94); ʿUmar al-Mutawakkil (reigned 1068–94) paid tribute to Alfonso VI, tried to annex Toledo (1080); Badajoz fell to the Almoravids in 1094.'),
    BR_ABB=('britannica_abbadid', 'Encyclopaedia Britannica, "ʿAbbādid dynasty" (britannica.com; read through search extracts, S261)', 'https://www.britannica.com/topic/Abbadid-dynasty',
            'In 1023 the qadi Abū al-Qāsim Muḥammad ibn ʿAbbād declared Sevilla independent of Córdoba; al-Muʿtaḍid (1042–69) forcibly annexed Mertola, Niebla, Huelva, Saltés, Silves and Santa María de Algarve and in 1053 seized Arcos, Morón and Ronda; al-Muʿtamid (1069–95).'),
    BR_JAH=('britannica_jahwarid', 'Encyclopaedia Britannica, "Jahwarid dynasty" and "Abū al-Ḥazm Jahwar ibn Jahwar" (britannica.com; read through search extracts, S261)', 'https://www.britannica.com/topic/Jahwarid-dynasty',
            'The Cordoban council of notables led by Abū al-Ḥazm Jahwar abolished the caliphate and proclaimed Córdoba a republic; Jahwar was elected head and, virtually an absolute sovereign ostensibly assisted by a council, reigned 1031–43.'),
    BR_HUD=('britannica_hudid', 'Encyclopaedia Britannica, "Hūdid dynasty" (britannica.com; read through a search extract, S261)', 'https://www.britannica.com/topic/Hudid-dynasty',
            'After Sulaymān al-Mustaʿīn\'s death in 1046 his five sons struggled for the throne; Aḥmad I al-Muqtadir (reigned 1046–81) emerged as the new king.'),
    BR_MAN=('britannica_almanzor', 'Encyclopaedia Britannica, "Abū ʿĀmir al-Manṣūr" and "Caliphate of Córdoba" (britannica.com; read through search extracts, S261)', 'https://www.britannica.com/biography/Abu-Amir-al-Mansur',
            'Chief minister and virtual ruler of the Umayyad caliphate of Córdoba for 24 years (978–1002); his rule marked brilliant military successes abroad and increasing unrest at home.'),
    BR_ZAF=('britannica_zafir', 'Encyclopaedia Britannica, "Ismāʿīl aẓ-Ẓāfir" and "Dhū an-Nūnid dynasty" (britannica.com; read through search extracts, S261)', 'https://www.britannica.com/biography/Ismail-az-Zafir',
            'Aẓ-Ẓāfir established himself as an independent king in Toledo and ruled until 1043; his son Yaḥyā al-Maʾmūn reigned 1043–75.'),
    RAH_HUD=('rah_dbe_hudayl', 'Real Academia de la Historia, Diccionario Biográfico Español, "Hudayl b. Razīn" and "ʿAbd al-Malik b. Hudayl" (dbe.rah.es; read through search extracts, S261)', 'https://dbe.rah.es/biografias/17652/hudayl-b-razin',
             'The Banū Razīn, Berbers settled in the Teruel area since the 8th century, made their small taifa independent about 1013 and held it until 1104, when the Almoravids took it; capital Šanta Mariya Banī Razīn (Albarracín).'),
    RAH_BAD=('rah_dbe_badis', 'Real Academia de la Historia, Diccionario Biográfico Español, "Bādīs b. Ḥabūs" (dbe.rah.es; read through a search extract, S261)', 'https://dbe.rah.es/biografias/17795/badis-b-habus',
             'Al-Qāsim\'s line at Algeciras broke away from the Ḥammūdid caliph of Málaga, which allowed Seville to take Algeciras about 1054–1055 and Bādīs to take Málaga in 1056, where he installed his son Buluggīn.'),
    RAH_MUT=('rah_dbe_mutadid', 'Real Academia de la Historia, Diccionario Biográfico Español, "al-Muʿtaḍid" and "al-Muʿtamid ibn ʿAbbād" (dbe.rah.es; read through search extracts, S261)', 'https://dbe.rah.es/biografias/17966/al-mutadid',
             'Muḥammad ibn ʿAbbād died 24 January 1042; al-Muʿtaḍid began his offensive on the neighbouring taifas in 1051 (Niebla, Huelva), occupied Silves of the Banū Muzayn in 1063 and gave up "his" caliph Hishām II in 1060; al-Muʿtamid governed Silves and Santa María from 1052–1053 and took Córdoba (1070), lost 1075.'),
    GEC_HUD=('gec_banu_hud', 'Gran Enciclopèdia Catalana, "banū hūd" and "al-Munḏir ʿImad al-Dawla" (enciclopedia.cat; read through search extracts, S261)', 'https://www.enciclopedia.cat/gran-enciclopedia-catalana/banu-hud',
             'Al-Muqtadir dispossessed his brothers, annexed Tortosa (1059) and Dénia (1076) and ruled 1046–81; at his death his sons al-Muʾtamin (1081–85) and al-Munḏir ʿImad al-Dawla (1081–90) received Saragossa and Lleida with Tortosa and Dénia; al-Munḏir lord of Lleida, Tortosa and Dénia (1081–90).'),
    TON=('tonegawa_coins', 'Coins of al-Andalus, Tonegawa collection (T. Ibrahim; CSIC Escuela de Estudios Árabes and Universidad Complutense, tonegawa.eea.csic.es and feluses.ucm.es; read through search extracts, S261)', 'https://tonegawa.eea.csic.es/T-def/taifas.html',
         'Coin catalogue with reign dates by the Hijri year: Aftasids — Yaḥyā al-Manṣūr to 460/1068, ʿUmar al-Mutawakkil 460–487/1068–1094 (the Almoravid occupation of Badajoz securely 487H); Alpuente — Muḥammad Yumn al-Dawla 421–434/1030–1042, the Almoravids take Alpuente in 500H; Seville — the qadi Muḥammad ibn ʿAbbād 414–433/1023–1041, "first in a triumvirate but soon alone".'),
    JUNTA=('junta_andalucia_atlas', 'Junta de Andalucía, Instituto de Estadística y Cartografía, Atlas del territorio, "Organización territorial de al-Andalus" (map "Reinos de taifas hacia 1085"; read through a search extract, S261)', 'https://www.juntadeandalucia.es/institutodeestadisticaycartografia/atlasterritorio/at/pdf/13_organizacionterritorialdealandalus.pdf',
           'The kingdom of Seville\'s absorptions with their dates: Mértola 1044, Huelva 1051/1053, Santa María del Algarve 1052, Niebla 1053, Algeciras 1058, Ronda 1065, Morón 1066, Arcos 1068, Córdoba 1070, Murcia 1078.'))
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

# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-22; hand points marked)
def g_(x):
    return f'{float(x):g}'
d.add_term('titles', id=HAJIB, en='Hajib', zh='哈吉卜', note_en='Chamberlain (Arabic ḥājib), the chief minister of the Umayyads of Córdoba; under Hisham II the Amirid hajibs held effective power (978–1009); kept untranslated (A.4)',
           note_zh='侍从长（阿拉伯语ḥājib），科尔多瓦倭马亚王朝之首席大臣；希沙姆二世时阿米尔家族之哈吉卜掌握实权（978—1009年）；不意译（A.4）', gender='m', source=W)
d.add_term('languages', id='lang.mozarabic', en='Andalusi Romance (Mozarabic)', zh='莫扎拉布语（安达卢斯罗曼语）', parent='lang.romance',
           note_en='The Romance vernacular of al-Andalus, spoken by Christians and many Muslims beside Andalusi Arabic; known from the kharjas and glosses',
           note_zh='安达卢斯之罗曼语方言，基督徒及许多穆斯林与安达卢斯阿拉伯语并用；见于哈尔加诗句与注释', level='language', wikidata='Q317044', source=W)
d.add_term('titles', id='title.head_council_cordoba', en='Head of the council of Córdoba', zh='科尔多瓦议会首领', note_en='The Jahwarid heads of the council of notables that governed Córdoba after the caliphate was abolished (1031–1070), styled shaykh; Britannica: "elected head"',
           note_zh='废除哈里发制后治理科尔多瓦之显贵议会之贾瓦尔家族首领（1031—1070年），称谢赫；不列颠百科：“被选为首领”', gender='n', source=W)
for id_, en, zh, nen, nzh, men, mzh, cc, lat, lon, q in [
        ('place.malaga', 'Málaga', '马拉加', 'Seat of the Hammudid caliphs and of the Zirid Tamim', '哈穆德家族哈里发与齐里家族塔米姆之驻地', 'Málaga', '马拉加', 'ESP', '36.71944444', '-4.42', 'Q8851'),
        ('place.algeciras', 'Algeciras', '阿尔赫西拉斯', 'Seat of the Hammudid emirs of Algeciras', '阿尔赫西拉斯哈穆德家族埃米尔之驻地', 'Algeciras', '阿尔赫西拉斯', 'ESP', '36.1275', '-5.45388889', 'Q484552'),
        ('place.lleida', 'Lleida', '莱里达', 'Lārida, seat of the Hudid kings of Lleida', '拉里达，莱里达胡德家族诸王之驻地', 'Lleida', '莱里达', 'ESP', '41.61666667', '0.63333333', 'Q15090'),
        ('place.tortosa', 'Tortosa', '托尔托萨', 'Ṭurṭūša, seat of the taifa of Tortosa; hand point, the API gives no coordinates', '图尔图沙，托尔托萨泰法之驻地；坐标为手工定点', 'Tortosa', '托尔托萨', 'ESP', '40.8125', '0.5216', 'Q12812'),
        ('place.murcia', 'Murcia', '穆尔西亚', 'Mursiya, seat of the Tahirid rulers', '穆尔西亚，塔希尔家族统治者之驻地', 'Murcia', '穆尔西亚', 'ESP', '37.9833', '-1.1303', 'Q12225'),
        ('place.albarracin', 'Albarracín', '阿尔瓦拉辛', 'Šanta Mariya Banī Razīn, seat of the Banu Razin', '拉津家族之驻地圣玛利亚', 'Albarracín', '阿尔瓦拉辛', 'ESP', '40.40833333', '-1.43944444', 'Q695488'),
        ('place.alpuente', 'Alpuente', '阿尔蓬特', 'Al-Bunt, seat of the Banu Qasim', '布恩特，卡西姆家族之驻地', 'Alpuente', '阿尔蓬特', 'ESP', '39.87777778', '-1.01388889', 'Q367038'),
        ('place.niebla', 'Niebla', '涅夫拉', 'Labla, seat of the Yahsubids', '拉布拉，叶海苏卜家族之驻地', 'Niebla', '涅夫拉', 'ESP', '37.36666667', '-6.68333333', 'Q828723'),
        ('place.huelva', 'Huelva', '韦尔瓦', 'Walba, seat of the Bakrids with the island town of Saltés', '瓦勒巴，巴克里家族之驻地，连同萨尔特斯岛城', 'Huelva', '韦尔瓦', 'ESP', '37.25', '-6.95', 'Q12246'),
        ('place.faro', 'Faro', '法鲁', 'Šantamariyya al-Gharb, seat of the Banu Harun', '西部圣玛利亚，哈伦家族之驻地', 'Faro', '法鲁', 'PRT', '37.01611111', '-7.935', 'Q159457'),
        ('place.silves', 'Silves', '锡尔维什', 'Šilb, seat of the Banu Muzayn', '希勒卜，穆宰因家族之驻地', 'Silves', '锡尔维什', 'PRT', '37.18694444', '-8.43888889', 'Q749180'),
        ('place.carmona', 'Carmona', '卡莫纳', 'Qarmūna, seat of the Birzalids', '卡尔穆纳，比尔扎勒家族之驻地', 'Carmona', '卡莫纳', 'ESP', '37.46666667', '-5.63333333', 'Q63092'),
        ('place.moron', 'Morón de la Frontera', '莫龙-德拉弗龙特拉', 'Mawrūr, seat of the Dammarids', '毛鲁尔，达马尔家族之驻地', 'Morón de la Frontera', '莫龙-德拉弗龙特拉', 'ESP', '37.12222222', '-5.45166667', 'Q609094'),
        ('place.arcos', 'Arcos de la Frontera', '阿尔科斯-德拉弗龙特拉', 'Arkuš, seat of the Banu Jizrun; hand point, the API gives no coordinates', '阿尔库什，吉兹伦家族之驻地；坐标为手工定点', 'Arcos de la Frontera', '阿尔科斯-德拉弗龙特拉', 'ESP', '36.7508', '-5.8061', 'Q637863'),
        ('place.ronda', 'Ronda', '龙达', 'Seat of the Banu Ifran of the cora of Takurunna', '塔库伦纳郡伊夫兰家族之驻地', 'Ronda', '龙达', 'ESP', '36.73722222', '-5.16472222', 'Q13153')]:
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc, lat=g_(lat), lon=g_(lon), wikidata=q, source=W)
for id_, lat, lon, q in [('place.cordoba', '37.89', '-4.78', 'Q5818'), ('place.batalyaws', '38.88027778', '-6.97527778', 'Q15679'), ('place.seville', '37.38861111', '-5.995', 'Q8717'),
                         ('place.granada', '37.175', '-3.6', 'Q8810'), ('place.valencia', '39.47', '-0.37638889', 'Q8818'), ('place.almeria', '36.8417', '-2.4639', 'Q10400'),
                         ('place.palma', '39.56666667', '2.65', 'Q8826')]:
    d.set_term('places', id_, lat=g_(lat), lon=g_(lon), wikidata=q, source=W, reason='coordinates and QID from the English Wikipedia API (S261)')

# ------------------------------------------------------------------ 1. legacy polities and spans
ADD_TIER = ' Evidence tier A (I4 v1.24): first contemporary record '
ADD_TIER_ZH = '证据等级A（I4 v1.24）：最早同时代记载为'
R3 = ('S250 R3 a: the taifas are tested singly (F1 not reached); ', 'S250 R3 a：诸泰法逐一检验（未达F1）；')
LEGF = {
    COR: dict(enwiki='Caliphate of Córdoba', wikidata='Q171740', present_day_codes='ESP;PRT;FRA;MAR'),
    BAD: dict(enwiki='Taifa of Badajoz', wikidata='Q276841', present_day_codes='ESP;PRT'),
    DEN: dict(enwiki='Taifa of Dénia', wikidata='Q252323', present_day_codes='ESP'),
    VAL: dict(enwiki='Taifa of Valencia', wikidata='Q676811', present_day_codes='ESP'),
    ALM: dict(enwiki='Taifa of Almería', wikidata='Q2580032', present_day_codes='ESP'),
    GRA: dict(enwiki='Taifa of Granada', wikidata='Q205708', present_day_codes='ESP'),
    ZAR: dict(enwiki='Taifa of Zaragoza', wikidata='Q33061', present_day_codes='ESP'),
    SEV: dict(enwiki='Taifa of Seville', wikidata='Q276951', present_day_codes='ESP;PRT'),
    TOL: dict(enwiki='Taifa of Toledo', wikidata='Q13534654', present_day_codes='ESP'),
    MAJ: dict(enwiki='Taifa of Majorca', wikidata='Q3315525', present_day_codes='ESP')}
SRC = {COR: W + ';' + BR_MAN, BAD: W + ';' + BR_AFT + ';' + TON, DEN: W + ';' + GEC_HUD, VAL: W, ALM: W, GRA: W + ';' + RAH_BAD, ZAR: W + ';' + BR_HUD + ';' + GEC_HUD,
       SEV: W + ';' + BR_ABB + ';' + RAH_MUT + ';' + TON, TOL: W + ';' + BR_ZAF, MAJ: W}
for pid_, f_ in LEGF.items():
    d.set_polity(pid_, source=SRC[pid_], **f_)
d.set_polity(BAD, source=SRC[BAD], founder_en='Sabur al-Saqlabi', founder_zh='萨布尔·萨克拉比')
SPN = {
  COR: (756, 1031, X, X, C,
        'The independent emirate of the Umayyads of al-Andalus, founded by Abd al-Rahman I, who took Córdoba from the governor appointed under the '
        'Abbasids (756) after his house fell in the east; it never recognised the Abbasid caliphs. Abd al-Rahman III proclaimed himself caliph (929): a '
        'change of the ruler\'s title by the same dynasty (v1.7), so the emirate and the caliphate are one polity. Under the child Hisham II the Amirid '
        'hajibs Almanzor, Abd al-Malik and Sanchuelo held power (976/978–1009; D7 a). From Muhammad II\'s coup (1009) the Fitna divided al-Andalus among '
        'rival caliphs, the Hammudids holding Córdoba with Berber armies (1016–1023; Yahya again 1025–1026), and one province after another fell to the '
        'taifa rulers (the taifas tested singly, R3 a). Ends when the notables of Córdoba deposed Hisham III and abolished the caliphate (1031); the city '
        'passed to the Jahwarid council (D2 a). The Umayyad province of al-Andalus before 756 is an administration of the Umayyad Caliphate.',
        '倭马亚家族之安达卢斯独立埃米尔国，阿卜杜勒-拉赫曼一世所建；其家族在东方倾覆后，于756年自阿拔斯治下所任总督手中夺取科尔多瓦，始终不承认阿拔斯哈里发。阿卜杜勒-拉赫曼三世自称哈里发'
        '（929年）：同一王朝之君主称号变更（v1.7），故埃米尔国与哈里发国为同一政体。幼主希沙姆二世时，阿米尔家族之哈吉卜曼苏尔、阿卜杜勒-马利克与桑丘埃洛掌权（976/978—1009年；D7 a）。'
        '自穆罕默德二世政变（1009年）起，内乱（菲特纳）使安达卢斯分裂于诸敌对哈里发，哈穆德家族以柏柏尔军据有科尔多瓦（1016—1023年；叶海亚1025—1026年再据），诸省相继归泰法统治者'
        '（诸泰法逐一检验，R3 a）。1031年科尔多瓦显贵废希沙姆三世并废除哈里发制而止；该城归贾瓦尔家族之议会（D2 a）。756年前之倭马亚安达卢斯行省为倭马亚哈里发国之属地。'),
  BAD: (1009, 1094, CI, X, C,
        R3[0] + 'The taifa of Badajoz, the Lower March, seized by the Amirid freedman Sabur (c. 1009–1013) and from his death (1022) ruled by his vizier '
        'Abdallah ibn al-Aftas, founder of the Aftasids (a change of house, R2); Sabur\'s sons held Lisbon for a few years (recorded). It lost the lands '
        'south of the Mondego to Ferdinand I (1055–1064) and paid parias to León-Castile; Yahya and Umar al-Mutawakkil disputed the succession (1068–1072). '
        'Umar held Toledo for under a year (1080–1081). Ends when the Almoravids took Badajoz and killed al-Mutawakkil (1094; Britannica, Tonegawa: 487H); '
        'the second taifa of Badajoz (1144–1150) is B10b\'s.',
        R3[1] + '巴达霍斯泰法，即下边区，阿米尔家族之释奴萨布尔所据（约1009—1013年），其卒（1022年）后由其维齐尔、阿夫塔斯家族之祖阿卜杜拉·伊本·阿夫塔斯统治（改换家族，R2）；萨布尔诸子'
        '据里斯本数年（另行记录）。蒙德古河以南之地失于费尔南多一世（1055—1064年），向莱昂—卡斯蒂利亚纳贡；叶海亚与欧麦尔·穆塔瓦基勒争位（1068—1072年）。欧麦尔据托莱多不足一年'
        '（1080—1081年）。1094年穆拉比特王朝攻取巴达霍斯、杀穆塔瓦基勒而止（不列颠百科、利根川钱币目录：伊历487年）；第二次巴达霍斯泰法（1144—1150年）属B10b。'),
  DEN: (1010, 1076, X, X, C,
        R3[0] + 'The taifa of Dénia, founded by Mujahid, a freedman of Almanzor\'s household (1010), the first taifa to strike coins (1011); his fleet took '
        'the Balearic Islands (1015), which its governors held as a part of the taifa (C064: phases of Dénia), and invaded Sardinia (1015–1016). Mujahid '
        'held the south of Valencia for a time (1017–1021) and fought Abd al-Aziz of Valencia until the peace of 1041. Ends when al-Muqtadir of Zaragoza '
        'took Dénia from Ali Iqbal al-Dawla (1076; GEC), when the Balearic governor ruled the islands on his own (P00456).',
        R3[1] + '德尼亚泰法，曼苏尔家中之释奴穆贾希德所建（1010年），为首个铸币之泰法（1011年）；其舰队取巴利阿里群岛（1015年），由其总督作为泰法之一部治理（C064：德尼亚之阶段），并入侵'
        '撒丁岛（1015—1016年）。穆贾希德一度据有巴伦西亚南部（1017—1021年），与巴伦西亚之阿卜杜勒-阿齐兹交战至1041年议和。1076年萨拉戈萨之穆克塔迪尔自阿里·伊克巴勒·道莱手中取德尼亚'
        '而止（加泰罗尼亚大百科），巴利阿里总督遂自主统治诸岛（P00456）。'),
  VAL: (1010, 1065, X, X, PR,
        R3[0] + 'The taifa of Valencia: the Amirid freedmen Mubarak and Muzaffar, officials of the irrigation, made the city independent (1010–1011); Labib, '
        'lord of Tortosa, ruled it from 1017 (a personal union, with Mujahid of Dénia holding the south) and accepted the protection of the count of '
        'Barcelona (nominal, I1); from about 1021 Abd al-Aziz, grandson of Almanzor, founded the Amirid line (a change of house), and held Almería '
        '1038–1041 (a personal union, D6 a). Ends when al-Mamun of Toledo, called in against Ferdinand I, seized the city from Abd al-Malik (1065).',
        R3[1] + '巴伦西亚泰法：阿米尔家族之释奴、主管灌溉之官员穆巴拉克与穆扎法尔使该城独立（1010—1011年）；托尔托萨领主拉比卜自1017年统治之（君合国，德尼亚之穆贾希德据其南部），接受巴塞罗那'
        '伯爵之保护（名义，I1）；约1021年起曼苏尔之孙阿卜杜勒-阿齐兹开创阿米尔支系（改换家族），1038—1041年兼领阿尔梅里亚（君合国，D6 a）。1065年托莱多之马蒙应召抵御费尔南多一世，反自阿卜杜勒-'
        '马利克手中夺取该城而止。'),
  ALM: (1012, 1091, CI, X, PR,
        R3[0] + 'The taifa of Almería: the Slav freedman Ibn Aflah held the city from about 1012 (whether he was already independent is debated) and the Amirid '
        'freedman Khayran, lord of Murcia, took it by siege (1014), "the first fully independent emir" (enwiki); Zuhayr occupied Córdoba (1035) and fell '
        'against Granada (1038). Abd al-Aziz of Valencia then held Almería (1038–1041) through his brother-in-law Ma\'n ibn Sumadih, a personal union '
        '(D6 a), until Ma\'n ruled it on his own and founded the Sumadihids (1041; a change of house). Ends with the Almoravid conquest (1091), after '
        'al-Mu\'tasim\'s death. The legacy start 1010 is moved to c. 1012 (enwiki: 1012; Ibn Aflah\'s rule from 1012).',
        R3[1] + '阿尔梅里亚泰法：斯拉夫释奴伊本·阿夫拉赫约1012年起据该城（其是否已独立有争议），阿米尔家族释奴、穆尔西亚领主海兰围攻取之（1014年），为“首位完全独立之埃米尔”（英文维基）；祖海尔'
        '占科尔多瓦（1035年），与格拉纳达交战而亡（1038年）。其后巴伦西亚之阿卜杜勒-阿齐兹经其内兄马恩·伊本·苏马迪赫领阿尔梅里亚（1038—1041年），为君合国（D6 a），至马恩自主统治并开创'
        '苏马迪赫家族（1041年；改换家族）。1091年穆拉比特王朝于穆阿台西姆卒后征服而止。旧数据之起始1010年改为约1012年（英文维基：1012年；伊本·阿夫拉赫1012年起统治）。'),
  GRA: (1013, 1090, X, X, C,
        R3[0] + 'The Zirid taifa of Granada: the Sanhaja Berber Zawi ibn Ziri, granted the cora of Elvira by the caliph Sulayman (1013), moved its seat to '
        'Granada and founded an independent polity (enwiki); after his return to Africa (1019/1020) the notables called his nephew Habbus. Badis annexed '
        'Málaga (1056; DBE). At his death (1073) the realm was divided between his grandsons: Abdallah kept Granada and Tamim took Málaga (D3 a). Ends '
        'when the Almoravids deposed Abdallah ibn Buluggin (1090), whose memoirs are the main source.',
        R3[1] + '格拉纳达齐里家族泰法：桑哈贾柏柏尔人扎维·伊本·齐里受哈里发苏莱曼授埃尔维拉郡（1013年），迁驻格拉纳达，建独立政体（英文维基）；其返回非洲（1019/1020年）后，显贵迎其侄哈布斯。'
        '巴迪斯并马拉加（1056年；西班牙传记大辞典）。其卒（1073年）后国分于其二孙：阿卜杜拉守格拉纳达，塔米姆取马拉加（D3 a）。1090年穆拉比特王朝废阿卜杜拉·伊本·布卢金而止，其回忆录'
        '为主要史料。'),
  ZAR: (1013, 1110, CI, X, C,
        R3[0] + 'The taifa of Zaragoza, the Upper March, under the Arab Tujibids (c. 1013–1039) and, after Abd Allah ibn al-Hakam murdered al-Mundhir II (1039), '
        'the Banu Hud of Lleida, who took power from within (R2 v1.11). At al-Musta\'in I\'s death (1046) his sons shared his lands: Zaragoza went whole '
        'to al-Muqtadir, who dispossessed his brothers but not Yusuf of Lleida (D4 a); he took Tortosa (1060) and Dénia (1076) and '
        'regained Lleida (1079). At his death (1082) Zaragoza went to al-Mu\'taman and the eastern lands to al-Mundhir (Lleida). Ends when the Almoravids '
        'took Zaragoza (1110); Imad al-Dawla kept only Rueda under Aragonese protection (B10b).',
        R3[1] + '萨拉戈萨泰法，即上边区，先为阿拉伯人图吉布家族（约1013—1039年），阿卜杜拉·伊本·哈卡姆弑蒙迪尔二世（1039年）后为莱里达之胡德家族，由内部夺权（R2 v1.11）。穆斯塔因一世卒'
        '（1046年）后诸子分其领地：萨拉戈萨整体归穆克塔迪尔，其夺诸弟之地而未能夺莱里达之优素福（D4 a）；其取托尔托萨（1060年）与德尼亚（1076年），复得莱里达（1079年）。其卒（1082年）后'
        '萨拉戈萨归穆阿塔明，东部之地归蒙迪尔（莱里达）。1110年穆拉比特王朝取萨拉戈萨而止；伊马德·道莱仅在阿拉贡庇护下保有鲁埃达（B10b）。'),
  SEV: (1023, 1091, X, X, C,
        R3[0] + 'The Abbadid taifa of Seville: the qadi Abu al-Qasim Muhammad ibn Abbad declared the city independent of Córdoba (1023; Britannica), first in a '
        'triumvirate but soon alone (Tonegawa), and ruled in the name of a pretended Hisham II (to 1060). Al-Mu\'tadid annexed the western taifas one by '
        'one (1044–1069) and al-Mu\'tamid took Córdoba (1070, lost 1075–1078) and Murcia (1078), paying parias to Alfonso VI. Ends when the Almoravids, '
        'called in after Toledo fell, took Seville and exiled al-Mu\'tamid (1091).',
        R3[1] + '塞维利亚阿巴德家族泰法：卡迪阿布·卡西姆·穆罕默德·伊本·阿巴德宣布该城脱离科尔多瓦独立（1023年；不列颠百科），初为三头之首，旋即独揽（利根川钱币目录），以假希沙姆二世之名'
        '统治（至1060年）。穆阿台迪德逐一兼并西部诸泰法（1044—1069年），穆阿台米德取科尔多瓦（1070年，1075—1078年失之）与穆尔西亚（1078年），向阿方索六世纳贡。托莱多陷落后召穆拉比特'
        '王朝入援，1091年其取塞维利亚、流放穆阿台米德而止。'),
  TOL: (1018, 1085, X, X, PR,
        R3[0] + 'The taifa of Toledo, the Middle March: in 1018 Ismail ibn Dhi\'l-Nun, son of the lord of Santaver, expelled the caliph\'s governor and the city '
        'was independent de facto (enwiki), ruled by its notables until the Dhunnunids took the government (c. 1032; Ismail "sovereign king" by 1036, '
        'Britannica: an independent king), so Toledo is counted from 1018 (D1 a; under D1 b from 1031). Al-Mamun annexed Valencia (1065) and held '
        'Córdoba (1075); Umar of Badajoz occupied Toledo (1080–1081). Ends when al-Qadir handed the city to Alfonso VI (1085) and was installed in '
        'Valencia as his client (1086).',
        R3[1] + '托莱多泰法，即中边区：1018年桑塔韦尔领主之子伊斯梅尔·伊本·迪·努恩逐哈里发之总督，该城事实独立（英文维基），由其显贵统治，至约1032年祖努恩家族执政（1036年前伊斯梅尔已为'
        '“主权之王”，不列颠百科：独立之王），故托莱多自1018年起算（D1 a；依D1 b则自1031年）。马蒙并巴伦西亚（1065年）并据科尔多瓦（1075年）；巴达霍斯之欧麦尔占托莱多（1080—1081年）。'
        '1085年卡迪尔以该城交与阿方索六世而止，其后被扶立于巴伦西亚为其附庸（1086年）。'),
  MAJ: (1076, 1115, X, X, PR,
        R3[0] + 'The taifa of Majorca: the Balearic Islands were held by Dénia\'s governors (C064) until Dénia fell to Zaragoza (1076), when the governor '
        'Abd Allah al-Murtada ruled them on his own (the enwiki Dénia article dates the governors\' autonomy to 1050, noted). Nasir al-Dawla Mubassir '
        'raided the Catalan coast; ends with the Pisan–Catalan expedition, which took Palma (1115) before the Almoravids occupied the islands; the Banu '
        'Ghaniya (1126/1147–1203) are B10b\'s.',
        R3[1] + '马略卡泰法：巴利阿里群岛由德尼亚之总督治理（C064），至德尼亚亡于萨拉戈萨（1076年），总督阿卜杜拉·穆尔塔达自主统治诸岛（英文维基德尼亚条目称总督1050年已自治，备注）。纳西尔·道莱·'
        '穆巴希尔袭掠加泰罗尼亚沿海；1115年比萨—加泰罗尼亚远征攻取帕尔马而止，其后穆拉比特王朝占领诸岛；加尼亚家族（1126/1147—1203年）属B10b。')}
for pid_, (s, e, sp, ep, ce, nen, nzh) in SPN.items():
    d.set_span(pid_, 1, start=str(s), end=str(e), start_precision=sp, end_precision=ep, certainty=ce, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)
d.set_span(VAL, 2, start_precision=X, end_precision=X, certainty=PR, source=W,
           note_en='After a gap (1065–1075: ruled by Toledo), Abu Bakr ibn Abd al-Aziz, Toledo\'s governor and once the regent of Abd al-Malik, declared '
                   'Valencia independent at al-Mamun\'s death (1075) and was succeeded by his son Uthman. Ends when Alfonso VI installed the deposed al-Qadir of '
                   'Toledo in Valencia (1086) with a Castilian garrison, a ruler chosen and kept by a foreign king (V1, R2); al-Qadir\'s Valencia, Ibn Jahhaf and '
                   'El Cid\'s Valencia (1086–1102) are tested in B10b.',
           note_zh='经中断（1065—1075年：归托莱多统治）后，托莱多所任总督、曾为阿卜杜勒-马利克摄政之阿布·伯克尔·伊本·阿卜杜勒-阿齐兹于马蒙卒时宣布巴伦西亚独立（1075年），其子奥斯曼继之。'
                   '1086年阿方索六世以卡斯蒂利亚驻军扶立被废之托莱多统治者卡迪尔于巴伦西亚而止，其为外国君主所择所立（V1，R2）；卡迪尔之巴伦西亚、伊本·贾哈夫与熙德之巴伦西亚（1086—1102年）于B10b检验。')

# ------------------------------------------------------------------ 1b. adds (S250 C063, R3 a; tier A: the taifas' coins, chronicles and charters)
def add(fields, spans, phases, src, why):
    return d.add_polity(fields={'lineage_id': '', 'region_id': SE, 'evidence_tier': 'A', 'qualifier_en': '', 'qualifier_zh': '', 'present_day_codes': 'ESP', **fields},
                        spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
def SP(s, e, sp, ep, cert, src, nen, nzh):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src, 'note_en': TAG[0] + R3[0] + nen, 'note_zh': TAG[1] + R3[1] + nzh}
def SP2(s, e, sp, ep, cert, src, nen, nzh):
    """A span after a gap: the note opens with the gap (V6), without the session tag."""
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src, 'note_en': nen, 'note_zh': nzh}
TIER = (ADD_TIER + 'the 11th century (the rulers\' coins and the chronicles of Ibn Hayyan and Ibn Idhari).', ADD_TIER_ZH + '11世纪（统治者之钱币与伊本·哈扬、伊本·伊扎里之编年史）。')
NEW = []
def A_(name_en, name_zh, founder, founder_zh, enwiki, q, spans, phases, src, why, codes='ESP'):
    pid = add({'name_en': name_en, 'name_zh': name_zh, 'founder_en': founder, 'founder_zh': founder_zh, 'enwiki': enwiki, 'wikidata': q, 'present_day_codes': codes},
              spans, phases, src, why)
    NEW.append(pid)
    return pid
SRC_MAL = W + ';' + RAH_BAD
MAL = A_('Taifa of Málaga', '马拉加泰法', 'Yahya I al-Mu\'tali', '叶海亚一世·穆阿台利', 'Taifa of Málaga', 'Q267484',
         [SP(1026, 1056, X, X, PR, SRC_MAL,
             'The Hammudid Yahya al-Mu\'tali, twice caliph at Córdoba, returned to his stronghold of Málaga when the Cordobans expelled him (1026) and ruled '
             'the coras of Málaga and Algeciras as caliph, a title his line kept; at his death (1035) Algeciras went to his cousin\'s line (P-split, below). '
             'With Granada, Almería and Carmona it defeated Seville at Écija (1039); the line was weakened by usurpers and depositions until Badis of Granada '
             'took Málaga (1056; DBE; enwiki: 1057).' + TIER[0],
             '哈穆德家族之叶海亚·穆阿台利两度为科尔多瓦哈里发，为科尔多瓦人所逐后返回其据点马拉加（1026年），以哈里发身份统治马拉加与阿尔赫西拉斯两郡，其支系保有此称号；其卒（1035年）后'
             '阿尔赫西拉斯归其堂兄弟一支（见下）。与格拉纳达、阿尔梅里亚与卡莫纳于埃西哈败塞维利亚（1039年）；其支系为篡位与废立所削弱，至1056年格拉纳达之巴迪斯取马拉加（西班牙传记大辞典；'
             '英文维基：1057年）。' + TIER[1]),
          SP2(1073, 1090, X, X, PR, SRC_MAL,
              'After a gap (1056–1073: ruled by Granada), at Badis\' death (1073) his grandson Tamim, governor of Málaga, kept the city as his own while his '
              'brother Abdallah took Granada; the brothers fought each other and Tamim struck dinars with Fatimid titles (Tonegawa). A change of house (Ph2 b), '
              'the same city taifa (D3 a; under D3 b an appanage of Granada, recorded). Ends when the Almoravids deposed Tamim (1090).',
              '经中断（1056—1073年：归格拉纳达统治）后，巴迪斯卒（1073年）时其孙、马拉加总督塔米姆据该城自立，其弟阿卜杜拉取格拉纳达；兄弟相攻，塔米姆铸有法蒂玛称号之第纳尔（利根川钱币目录）。'
              '改换家族（Ph2 b），仍为同一城邦泰法（D3 a；依D3 b则为格拉纳达之封地，另行记录）。1090年穆拉比特王朝废塔米姆而止。')],
         [P(1026, 1056, 'The Hammudid caliphs of Málaga', '马拉加之哈穆德家族哈里发',
            'From Yahya al-Mu\'tali\'s return to Málaga (1026): the war with Seville and Écija (1039), the usurper Naja (1042), the depositions of Idris II and his cousins, until Badis took the city (1056).',
            '自叶海亚·穆阿台利返回马拉加（1026年）起：与塞维利亚之战及埃西哈之役（1039年），篡位者纳贾（1042年），伊德里斯二世及其堂兄弟之废立，至巴迪斯取该城（1056年）止。'),
          P(1073, 1090, 'Tamim\'s Málaga', '塔米姆之马拉加',
            'From Badis\' death (1073; Ph2 b and c, after a gap): Tamim against his brother Abdallah of Granada, Sagrajas (1086), until the Almoravids deposed him (1090).',
            '自巴迪斯卒（1073年；Ph2 b与c，中断之后）起：塔米姆与其弟格拉纳达之阿卜杜拉相争，萨格拉哈斯之战（1086年），至穆拉比特王朝废之（1090年）止。')],
         SRC_MAL, 'Taifa of Málaga, 1026–1056 and 1073–1090 (S250 C063, R3 a; D3 a)')
ALG = A_('Taifa of Algeciras', '阿尔赫西拉斯泰法', 'Muhammad ibn al-Qasim', '穆罕默德·伊本·卡西姆', 'Taifa of Algeciras', 'Q1183407',
         [SP(1035, 1055, X, X, PR, SRC_MAL,
             'At Yahya al-Mu\'tali\'s death (1035) Muhammad ibn al-Qasim, son of the caliph al-Qasim, took Algeciras, a cora given whole to a separate Hammudid '
             'line (the unit reading, S260), and was proclaimed emir (1039; enwiki); his line broke with the caliphs of Málaga (DBE). Ends when al-Mu\'tadid '
             'of Seville took the city and al-Qasim al-Wathiq left (1055; DBE c. 1054–1055; the enwiki list and the Junta atlas: 1058).' + TIER[0],
             '叶海亚·穆阿台利卒（1035年）时，哈里发卡西姆之子穆罕默德·伊本·卡西姆取阿尔赫西拉斯，该郡整体归哈穆德家族另一支（以单位读法，S260），并称埃米尔（1039年；英文维基）；其支系与马拉加'
             '之哈里发决裂（西班牙传记大辞典）。1055年塞维利亚之穆阿台迪德取该城、卡西姆·瓦希格出走而止（西班牙传记大辞典：约1054—1055年；英文维基列表与安达卢西亚地图集：1058年）。' + TIER[1])],
         [P(1035, 1055, 'The Hammudid emirs of Algeciras', '阿尔赫西拉斯之哈穆德家族埃米尔',
            'From the separation of Algeciras (1035): Muhammad ibn al-Qasim and al-Qasim al-Wathiq between Málaga and Seville, until al-Mu\'tadid took the city (1055).',
            '自阿尔赫西拉斯分立（1035年）起：穆罕默德·伊本·卡西姆与卡西姆·瓦希格周旋于马拉加与塞维利亚之间，至穆阿台迪德取该城（1055年）止。')],
         SRC_MAL, 'Taifa of Algeciras, 1035–1055 (S250 C063, R3 a)', codes='ESP')
SRC_JAH = W + ';' + BR_JAH
CJA = A_('Taifa of Córdoba', '科尔多瓦泰法', 'Abu l-Hazm Jahwar', '阿布·哈兹姆·贾瓦尔', 'Taifa of Córdoba', 'Q2285679',
         [SP(1031, 1070, X, X, C, SRC_JAH,
             'When the notables of Córdoba deposed Hisham III and abolished the caliphate (1031), their council made Abu l-Hazm Jahwar its head and '
             '"proclaimed Córdoba a republic" (Britannica), a city government under a council of notables that Jahwar ruled almost as a sovereign; his son '
             'Abu l-Walid Muhammad and his grandsons followed (a hereditary headship). A new polity, not the caliphate continued: the Umayyad state ended '
             'with the caliphate and the city was one taifa among many (D2 a; under D2 b P00316 would be extended to 1070). Ends when al-Mu\'tamid of '
             'Seville, called in against Toledo, took the city and exiled Abd al-Malik (1070; Britannica, the Junta atlas; the enwiki list gives 1091 for '
             'the end of Sevillan rule).' + TIER[0],
             '科尔多瓦显贵废希沙姆三世并废除哈里发制（1031年）后，其议会推阿布·哈兹姆·贾瓦尔为首，“宣布科尔多瓦为共和国”（不列颠百科），为显贵议会下之城市政府，贾瓦尔几如君主治之；其子'
             '阿布·瓦利德·穆罕默德及其孙相继（世袭首领）。为新政体，而非哈里发国之延续：倭马亚国家随哈里发制而终，该城为众泰法之一（D2 a；依D2 b则P00316延至1070年）。1070年塞维利亚之'
             '穆阿台米德应召抵御托莱多，反取该城、流放阿卜杜勒-马利克而止（不列颠百科、安达卢西亚地图集；英文维基列表以1091年为塞维利亚统治之终）。' + TIER[1])],
         [P(1031, 1070, 'The Jahwarid council of Córdoba', '科尔多瓦贾瓦尔家族之议会',
            'From the abolition of the caliphate (1031): Jahwar\'s council and the restored prosperity of the city, Abu l-Walid Muhammad, the rivalry of his sons, the Toledan siege, until Seville took the city (1070).',
            '自废除哈里发制（1031年）起：贾瓦尔之议会与城市复兴，阿布·瓦利德·穆罕默德，其二子相争，托莱多围城，至塞维利亚取该城（1070年）止。')],
         SRC_JAH, 'Taifa of Córdoba under the Jahwarids, 1031–1070 (S250 C063, R3 a; D2 a)')
MUR = A_('Taifa of Murcia', '穆尔西亚泰法', 'Muhammad ibn Tahir', '穆罕默德·伊本·塔希尔', 'Taifa of Murcia', 'Q921067',
         [SP(1065, 1078, X, X, PR, W + ';' + JUNTA,
             'Murcia was ruled for Almería, Dénia and Valencia (1012–1065) by governors, from about 1049 the Tahirids for the Amirids of Valencia (V1: fails '
             'while they governed for Valencia). When al-Mamun of Toledo seized Valencia (1065) Abu Abd al-Rahman Muhammad ibn Tahir ruled Murcia on his own '
             '(eswiki: "logró independizarse al caer esta en manos de Toledo"). Ends when Ibn Ammar took Murcia for al-Mu\'tamid of Seville (1078; the Junta '
             'atlas); Ibn Ammar\'s and Ibn Rashiq\'s rebellions there (1078–1088) are recorded `defer`, the later taifas of Murcia are B10b\'s.' + TIER[0],
             '穆尔西亚由总督为阿尔梅里亚、德尼亚与巴伦西亚治理（1012—1065年），约1049年起塔希尔家族为巴伦西亚之阿米尔家族治理（V1：为巴伦西亚治理期间不符）。托莱多之马蒙夺巴伦西亚（1065年）后，'
             '阿布·阿卜杜勒-拉赫曼·穆罕默德·伊本·塔希尔自主统治穆尔西亚（西班牙文维基）。1078年伊本·阿马尔为塞维利亚之穆阿台米德取穆尔西亚而止（安达卢西亚地图集）；伊本·阿马尔与伊本·'
             '拉希克在该地之叛（1078—1088年）记为暂缓，其后诸穆尔西亚泰法属B10b。' + TIER[1])],
         [P(1065, 1078, 'Ibn Tahir\'s Murcia', '伊本·塔希尔之穆尔西亚',
            'From the fall of Valencia to Toledo (1065): the Tahirid Muhammad ibn Tahir, a man of letters, ruling Murcia on his own, until Ibn Ammar took it for Seville (1078).',
            '自巴伦西亚陷于托莱多（1065年）起：塔希尔家族之文士穆罕默德·伊本·塔希尔自主统治穆尔西亚，至伊本·阿马尔为塞维利亚取之（1078年）止。')],
         W + ';' + JUNTA, 'Taifa of Murcia, 1065–1078 (S250 C063, R3 a)')
SRC_LER = W + ';' + GEC_HUD + ';' + BR_HUD
LER = A_('Taifa of Lleida', '莱里达泰法', 'Yusuf al-Muzaffar', '优素福·穆扎法尔', 'Taifa of Lérida', 'Q2166417',
         [SP(1046, 1079, X, X, PR, SRC_LER,
             'At al-Musta\'in I\'s death (1046) Lleida, which his son Yusuf al-Muzaffar already governed, went to Yusuf whole while al-Muqtadir took Zaragoza '
             '(the unit reading, S260): Yusuf ruled it as an independent king for some thirty years against his brother, allied with the Catalans and Navarre '
             '(c. 1051), paid parias to Barcelona and was blamed for Barbastro (1064). Ends when al-Muqtadir took Lleida from him (1079; eswiki 1079, enwiki '
             '1078/1081).' + TIER[0],
             '穆斯塔因一世卒（1046年）时，其子优素福·穆扎法尔已治之莱里达整体归优素福，穆克塔迪尔取萨拉戈萨（以单位读法，S260）：优素福以独立之王身份统治约三十年，与其兄相抗，与加泰罗尼亚人及'
             '纳瓦拉结盟（约1051年），向巴塞罗那纳贡，并因巴尔瓦斯特罗之失而受责（1064年）。1079年穆克塔迪尔自其手中取莱里达而止（西班牙文维基1079年，英文维基1078/1081年）。' + TIER[1]),
          SP2(1082, 1102, X, X, PR, SRC_LER,
              'After a gap (1079–1082: ruled by Zaragoza), at al-Muqtadir\'s death (1082) his realm was divided: Zaragoza to al-Mu\'taman, the eastern part '
              'based on Lleida, with Tortosa and Dénia, to al-Mundhir Imad al-Dawla (GEC), who fought his brother with Barcelona and lost to El Cid at Almenar '
              '(1082). His young son Sulayman Sayyid al-Dawla (1090) lost Dénia to the regents and the Almoravids (1092) and kept Lleida and Tortosa (coins to '
              '1099). One polity with two spans (D4 a; under D4 b two polities). Ends when the Almoravids took Lleida (1102; others 1110), after defeating '
              'Ermengol V of Urgell at Mollerussa.',
              '经中断（1079—1082年：归萨拉戈萨统治）后，穆克塔迪尔卒（1082年）而其国分：萨拉戈萨归穆阿塔明，以莱里达为中心之东部连同托尔托萨与德尼亚归蒙迪尔·伊马德·道莱（加泰罗尼亚大百科），'
              '其联合巴塞罗那与其兄交战，于阿尔梅纳尔败于熙德（1082年）。其幼子苏莱曼·赛义德·道莱（1090年）失德尼亚于诸摄政与穆拉比特王朝（1092年），保莱里达与托尔托萨（钱币至1099年）。'
              '一政体两时段（D4 a；依D4 b则为两政体）。1102年穆拉比特王朝于莫列鲁萨败乌赫尔之埃尔门戈尔五世后取莱里达而止（或作1110年）。')],
         [P(1046, 1079, 'Yusuf al-Muzaffar', '优素福·穆扎法尔',
            'From the division of 1046: Yusuf against al-Muqtadir, the parias to Barcelona from 1045, Barbastro (1064), until his brother took Lleida (1079).',
            '自1046年分国起：优素福与穆克塔迪尔相抗，1045年起向巴塞罗那纳贡，巴尔瓦斯特罗（1064年），至其兄取莱里达（1079年）止。'),
          P(1082, 1102, 'Al-Mundhir and Sulayman', '蒙迪尔与苏莱曼',
            'From the division of 1082 (Ph2 c, after a gap): Lleida with Tortosa and Dénia, Almenar (1082), the Aragonese advance down the Cinca, Sulayman\'s regents, until the Almoravids took Lleida (1102).',
            '自1082年分国（Ph2 c，中断之后）起：莱里达连同托尔托萨与德尼亚，阿尔梅纳尔之役（1082年），阿拉贡沿辛卡河南进，苏莱曼之诸摄政，至穆拉比特王朝取莱里达（1102年）止。')],
         SRC_LER, 'Taifa of Lleida, 1046–1079 and 1082–1102 (S250 C063, R3 a; D4 a)')
TOR = A_('Taifa of Tortosa', '托尔托萨泰法', 'Labib al-Fata', '拉比卜·法塔', 'Taifa of Tortosa', 'Q605930',
         [SP(1010, 1060, CI, X, PR, W + ';' + GEC_HUD,
             'The Slav freedman Labib held Tortosa from about 1010 (eswiki: about 1031) and Valencia with it (1017–1021, a personal union); his successors '
             'Muqatil, Ya\'la and Nabil kept the city, the port of the Ebro, until al-Muqtadir of Zaragoza annexed it (1060; GEC 1059, enwiki 1060/1061). '
             'Tortosa under al-Mundhir and Sulayman (1082–1099) is a part of Lleida (D4 a).' + TIER[0],
             '斯拉夫释奴拉比卜约1010年起据托尔托萨（西班牙文维基：约1031年），兼领巴伦西亚（1017—1021年，君合国）；其后继者穆卡提勒、叶尔拉与纳比勒保有埃布罗河之港城，至萨拉戈萨之穆克塔迪尔'
             '吞并之（1060年；加泰罗尼亚大百科1059年，英文维基1060/1061年）。蒙迪尔与苏莱曼治下之托尔托萨（1082—1099年）为莱里达之一部（D4 a）。' + TIER[1])],
         [P(1010, 1060, 'The Saqaliba lords of Tortosa', '托尔托萨之萨卡利巴领主',
            'From Labib\'s seizure of Tortosa (c. 1010): the union with Valencia (1017–1021), Muqatil Sayf al-Milla, Ya\'la and Nabil, until al-Muqtadir took the city (1060).',
            '自拉比卜据托尔托萨（约1010年）起：与巴伦西亚之君合（1017—1021年），穆卡提勒·赛夫·米拉、叶尔拉与纳比勒，至穆克塔迪尔取该城（1060年）止。')],
         W + ';' + GEC_HUD, 'Taifa of Tortosa, c. 1010–1060 (S250 C063, R3 a)')
SRC_ALB = W + ';' + RAH_HUD
ALB = A_('Taifa of Albarracín', '阿尔瓦拉辛泰法', 'Hudayl ibn Razin', '胡代勒·伊本·拉津', 'Taifa of Albarracín', 'Q2060937',
         [SP(1012, 1104, CI, X, C, SRC_ALB,
             'The Berber Banu Razin, settled in the Teruel hills since the 8th century, made their small taifa independent about 1012–1013 (DBE) with its '
             'seat at Santa María (Albarracín); Abd al-Malik ruled it 58 years, between Zaragoza, Valencia and El Cid. Ends when the Almoravids took it (1104; '
             'DBE). The Christian lordship of Albarracín (from 1167) is another polity.' + TIER[0],
             '柏柏尔人拉津家族自8世纪定居特鲁埃尔山地，约1012—1013年使其小泰法独立（西班牙传记大辞典），驻圣玛利亚（阿尔瓦拉辛）；阿卜杜勒-马利克在位58年，周旋于萨拉戈萨、巴伦西亚与熙德之间。'
             '1104年穆拉比特王朝取之而止（西班牙传记大辞典）。阿尔瓦拉辛基督教领地（1167年起）另为政体。' + TIER[1])],
         [P(1012, 1104, 'The Banu Razin', '拉津家族',
            'From the independence of the Banu Razin (c. 1012): Hudayl, Abd al-Malik\'s long reign between Zaragoza, Valencia and El Cid, Yahya, until the Almoravids took Albarracín (1104).',
            '自拉津家族独立（约1012年）起：胡代勒，阿卜杜勒-马利克周旋于萨拉戈萨、巴伦西亚与熙德间之长期统治，叶海亚，至穆拉比特王朝取阿尔瓦拉辛（1104年）止。')],
         SRC_ALB, 'Taifa of Albarracín, c. 1012–1104 (S250 C063, R3 a)')
SRC_ALP = W + ';' + TON
ALP = A_('Taifa of Alpuente', '阿尔蓬特泰法', 'Abd Allah ibn Qasim', '阿卜杜拉·伊本·卡西姆', 'Taifa of Alpuente', 'Q2670895',
         [SP(1009, 1106, CI, X, PR, SRC_ALP,
             'The Berber Banu Qasim held Alpuente, in the hills north-west of Valencia, from about 1009, minted their own coins (Muhammad Yumn al-Dawla, '
             '1030–1042: Tonegawa) and kept the town through the century. Ends when the Almoravids took Alpuente (500H, 1106/1107: Tonegawa; enwiki c. '
             '1106).' + TIER[0],
             '柏柏尔人卡西姆家族约1009年起据巴伦西亚西北山地之阿尔蓬特，自行铸币（穆罕默德·尤姆恩·道莱，1030—1042年：利根川钱币目录），终世纪保有该城。穆拉比特王朝取阿尔蓬特而止'
             '（伊历500年，1106/1107年：利根川钱币目录；英文维基约1106年）。' + TIER[1])],
         [P(1009, 1106, 'The Banu Qasim', '卡西姆家族',
            'From Abd Allah ibn Qasim\'s seizure of Alpuente (c. 1009): Muhammad Yumn al-Dawla\'s coinage, the brief reigns of 1042–1043, Abd Allah II\'s long rule, until the Almoravids took the town (1106).',
            '自阿卜杜拉·伊本·卡西姆据阿尔蓬特（约1009年）起：穆罕默德·尤姆恩·道莱之铸币，1042—1043年之短暂在位，阿卜杜拉二世之长期统治，至穆拉比特王朝取该城（1106年）止。')],
         SRC_ALP, 'Taifa of Alpuente, c. 1009–1106 (S250 C063, R3 a)')
SRC_W = W + ';' + BR_ABB + ';' + JUNTA
def small(name_en, name_zh, founder, fzh, enwiki, q, s, e, sp, cert, nen, nzh, ph_en, ph_zh, pn_en, pn_zh, why, codes='ESP'):
    return A_(name_en, name_zh, founder, fzh, enwiki, q, [SP(s, e, sp, X, cert, SRC_W, nen + TIER[0], nzh + TIER[1])],
              [P(s, e, ph_en, ph_zh, pn_en, pn_zh)], SRC_W, why, codes=codes)
NIE = small('Taifa of Niebla', '涅夫拉泰法', 'Abu l-Abbas Ahmad', '阿布·阿拔斯·艾哈迈德', 'Taifa of Niebla', 'Q2668600', 1023, 1053, X, PR,
            'The Arab Yahsubids ruled Niebla, the cora of Labla, from 1023/1024 (enwiki). Ends when al-Mu\'tadid of Seville annexed it (1053; the Junta atlas, enwiki 1053/1054); its later taifas (1145–1150, 1234–1262) are B10b\'s.',
            '阿拉伯人叶海苏卜家族自1023/1024年统治拉布拉郡涅夫拉（英文维基）。1053年塞维利亚之穆阿台迪德吞并之而止（安达卢西亚地图集，英文维基1053/1054年）；其后诸泰法（1145—1150、1234—1262年）属B10b。',
            'The Yahsubids of Niebla', '涅夫拉之叶海苏卜家族',
            'From the Yahsubids\' rule (1023): Ahmad, Muhammad Izz al-Dawla and Fath, until al-Mu\'tadid annexed Niebla (1053).', '自叶海苏卜家族统治（1023年）起：艾哈迈德、穆罕默德·伊兹·道莱与法特赫，至穆阿台迪德吞并涅夫拉（1053年）止。',
            'Taifa of Niebla, 1023–1053 (S250 C063, R3 a)')
HUE = small('Taifa of Saltés and Huelva', '萨尔特斯与韦尔瓦泰法', 'Abd al-Aziz al-Bakri', '阿卜杜勒-阿齐兹·巴克里', 'Taifa of Saltés and Huelva', 'Q2081763', 1012, 1051, CI, PR,
            'The Arab Bakrids ruled Huelva and the island town of Saltés from about 1012/1013; the geographer al-Bakri was of the family. Known by one ruler\'s name (D5 a; under D5 b recorded i4). Ends when al-Mu\'tadid annexed it (1051; DBE; the Junta atlas 1051/1053).',
            '阿拉伯人巴克里家族约1012/1013年起统治韦尔瓦与萨尔特斯岛城；地理学家巴克里出自该家族。仅知一位统治者之名（D5 a；依D5 b则记为I4）。1051年穆阿台迪德吞并之而止（西班牙传记大辞典；安达卢西亚地图集1051/1053年）。',
            'The Bakrids of Huelva', '韦尔瓦之巴克里家族',
            'From the Bakrids\' rule (c. 1012): Abd al-Aziz, lord of Huelva and Saltés, until al-Mu\'tadid annexed the taifa (1051).', '自巴克里家族统治（约1012年）起：韦尔瓦与萨尔特斯领主阿卜杜勒-阿齐兹，至穆阿台迪德吞并该泰法（1051年）止。',
            'Taifa of Saltés and Huelva, c. 1012–1051 (S250 C063, R3 a; D5 a)')
SMA = small('Taifa of Santa Maria do Algarve', '阿尔加维圣玛利亚泰法', 'Sa\'id ibn Harun', '赛义德·伊本·哈伦', 'Taifa of Santa Maria do Algarve', 'Q2077765', 1018, 1051, CI, PR,
            'The Banu Harun, probably muwallads from Mérida (eswiki), ruled Santa Maria (Faro) and the eastern Algarve from about 1018 (eswiki c. 1016). Known by two rulers\' names (D5 a; under D5 b recorded i4). Ends when al-Mu\'tadid annexed it (1051; the Junta atlas 1052, when al-Mu\'tamid governed it: DBE).',
            '哈伦家族，或为出自梅里达之穆瓦拉德（西班牙文维基），约1018年起统治圣玛利亚（法鲁）与阿尔加维东部（西班牙文维基约1016年）。仅知两位统治者之名（D5 a；依D5 b则记为I4）。1051年穆阿台迪德吞并之而止（安达卢西亚地图集1052年，时穆阿台米德治之：西班牙传记大辞典）。',
            'The Banu Harun', '哈伦家族',
            'From Sa\'id ibn Harun\'s rule (c. 1018): Sa\'id and Muhammad al-Mu\'tasim, until al-Mu\'tadid annexed the taifa (1051).', '自赛义德·伊本·哈伦统治（约1018年）起：赛义德与穆罕默德·穆阿台西姆，至穆阿台迪德吞并该泰法（1051年）止。',
            'Taifa of Santa Maria do Algarve, c. 1018–1051 (S250 C063, R3 a; D5 a)', codes='PRT')
SIL = small('Taifa of Silves', '锡尔维什泰法', 'Isa ibn Muzayn', '伊萨·伊本·穆宰因', 'Taifa of Silves', 'Q1994569', 1027, 1063, X, PR,
            'The Arab Banu Muzayn ruled Silves and the western Algarve from 1027. Ends when al-Mu\'tadid took Silves from Isa III (1063; DBE); the taifa of 1145–1150 is B10b\'s.',
            '阿拉伯人穆宰因家族自1027年统治锡尔维什与阿尔加维西部。1063年穆阿台迪德自伊萨三世手中取锡尔维什而止（西班牙传记大辞典）；1145—1150年之泰法属B10b。',
            'The Banu Muzayn', '穆宰因家族',
            'From the Banu Muzayn\'s rule (1027): Isa I, Muhammad I, Isa II, Muhammad II and Isa III, until al-Mu\'tadid took Silves (1063).', '自穆宰因家族统治（1027年）起：伊萨一世、穆罕默德一世、伊萨二世、穆罕默德二世与伊萨三世，至穆阿台迪德取锡尔维什（1063年）止。',
            'Taifa of Silves, 1027–1063 (S250 C063, R3 a)', codes='PRT')
CAR = small('Taifa of Carmona', '卡莫纳泰法', 'Abdallah ibn Ishaq al-Birzali', '阿卜杜拉·伊本·伊斯哈格·比尔扎利', 'Taifa of Carmona', 'Q2668584', 1013, 1067, CI, PR,
            'The Zenata Berber Birzalids held Carmona from about 1013; Yahya of Málaga took it briefly and Carmona fought Seville at Écija (1039). Ends when al-Mu\'tadid annexed it (1067; enwiki 1066/1067).',
            '扎纳塔柏柏尔人比尔扎勒家族约1013年起据卡莫纳；马拉加之叶海亚曾短暂取之，卡莫纳于埃西哈与塞维利亚交战（1039年）。1067年穆阿台迪德吞并之而止（英文维基1066/1067年）。',
            'The Birzalids of Carmona', '卡莫纳之比尔扎勒家族',
            'From the Birzalids\' rule (c. 1013): Abdallah, Muhammad, Ishaq and al-Aziz, Écija (1039), until al-Mu\'tadid annexed Carmona (1067).', '自比尔扎勒家族统治（约1013年）起：阿卜杜拉、穆罕默德、伊斯哈格与阿齐兹，埃西哈之役（1039年），至穆阿台迪德吞并卡莫纳（1067年）止。',
            'Taifa of Carmona, c. 1013–1067 (S250 C063, R3 a)')
MOR = small('Taifa of Morón', '莫龙泰法', 'Nuh al-Dammari', '努赫·达马里', 'Taifa of Morón', 'Q2666791', 1013, 1066, CI, PR,
            'The Zenata Berber Dammarids held Morón from about 1013. Al-Mu\'tadid seized its lord with those of Arcos and Ronda in his bath-house trap (1053; Britannica); ends when he annexed the taifa (1066; the Junta atlas).',
            '扎纳塔柏柏尔人达马尔家族约1013年起据莫龙。穆阿台迪德于浴室设计擒其领主与阿尔科斯、龙达之领主（1053年；不列颠百科）；1066年其吞并该泰法而止（安达卢西亚地图集）。',
            'The Dammarids of Morón', '莫龙之达马尔家族',
            'From the Dammarids\' rule (c. 1013): Nuh, Muhammad and Manad, the bath-house trap (1053), until al-Mu\'tadid annexed Morón (1066).', '自达马尔家族统治（约1013年）起：努赫、穆罕默德与马纳德，浴室之计（1053年），至穆阿台迪德吞并莫龙（1066年）止。',
            'Taifa of Morón, c. 1013–1066 (S250 C063, R3 a)')
ARC = small('Taifa of Arcos', '阿尔科斯泰法', 'Muhammad ibn Jizrun', '穆罕默德·伊本·吉兹伦', 'Taifa of Arcos', 'Q2390604', 1011, 1068, X, PR,
            'The Zenata Berber Banu Jizrun expelled the Umayyad governor of the cora of Sidonia and ruled it from Arcos (1011). Ends when al-Mu\'tadid annexed it (1068; the Junta atlas; enwiki 1068/1069); the taifa of 1143–1145 is B10b\'s.',
            '扎纳塔柏柏尔人吉兹伦家族逐西多尼亚郡之倭马亚总督，自阿尔科斯统治该郡（1011年）。1068年穆阿台迪德吞并之而止（安达卢西亚地图集；英文维基1068/1069年）；1143—1145年之泰法属B10b。',
            'The Banu Jizrun', '吉兹伦家族',
            'From the Banu Jizrun\'s rule (1011): Muhammad I, Abdun and Muhammad II al-Qa\'im, until al-Mu\'tadid annexed Arcos (1068).', '自吉兹伦家族统治（1011年）起：穆罕默德一世、阿卜敦与穆罕默德二世·卡伊姆，至穆阿台迪德吞并阿尔科斯（1068年）止。',
            'Taifa of Arcos, 1011–1068 (S250 C063, R3 a)')
RON = small('Taifa of Ronda', '龙达泰法', 'Abu Nur Hilal', '阿布·努尔·希拉勒', 'Taifa of Ronda', 'Q2524715', 1039, 1065, CI, PR,
            'The Zenata Berber Banu Ifran held the cora of Takurunna from Ronda from about 1039/1040 (enwiki; eswiki: 1015). Abu Nur, seized at Seville (1053), returned and killed his usurping son Badis (1058). Ends when al-Mu\'tadid annexed it (1065; eswiki 10 February 1066).',
            '扎纳塔柏柏尔人伊夫兰家族约1039/1040年起自龙达统治塔库伦纳郡（英文维基；西班牙文维基：1015年）。阿布·努尔于塞维利亚被擒（1053年），归后杀其篡位之子巴迪斯（1058年）。1065年穆阿台迪德吞并之而止（西班牙文维基：1066年2月10日）。',
            'The Banu Ifran of Ronda', '龙达之伊夫兰家族',
            'From Abu Nur\'s rule (c. 1039): his captivity at Seville and the usurpation of Badis (1053–1058), Abu Nasr Fatuh, until al-Mu\'tadid annexed Ronda (1065).', '自阿布·努尔统治（约1039年）起：其被囚于塞维利亚与巴迪斯篡位（1053—1058年），阿布·纳斯尔·法图赫，至穆阿台迪德吞并龙达（1065年）止。',
            'Taifa of Ronda, c. 1039–1065 (S250 C063, R3 a)')
assert NEW[0] == 'P02147', NEW

# ------------------------------------------------------------------ 2. re-phasing of the legacy polities (§1a; Ph2 at changes of house and government type, Ph3 elsewhere)
PH = {}
PH[COR] = d.rephase(COR, [
    P(756, 788, 'Abd al-Rahman I and the independent emirate', '阿卜杜勒-拉赫曼一世与独立埃米尔国',
      'From Abd al-Rahman I\'s victory at Musara and entry into Córdoba (756): the Abbasid governors and the Yemenite and Fihrid revolts put down, Charlemagne\'s failed expedition to Zaragoza (778), the Great Mosque begun (785), until his death (788).',
      '自阿卜杜勒-拉赫曼一世胜于穆萨拉并入科尔多瓦（756年）起：平定阿拔斯总督及也门派与菲赫里派之叛，查理曼远征萨拉戈萨失败（778年），始建大清真寺（785年），至其卒（788年）止。'),
    P(788, 912, 'Hisham I to Abd Allah', '希沙姆一世至阿卜杜拉',
      'From Hisham I\'s accession (788): the Maliki school established, the revolt of the Suburb (818), Abd al-Rahman II\'s court and the Viking raid on Seville (844), the martyrs of Córdoba, the muwallad revolts of Ibn Hafsun and the Banu Qasi (from 880) that reduced the emirate to its core, until Abd Allah\'s death (912).',
      '自希沙姆一世即位（788年）起：确立马立克学派，郊区之叛（818年），阿卜杜勒-拉赫曼二世之宫廷与维京人袭塞维利亚（844年），科尔多瓦殉道者，伊本·哈夫逊与巴努·卡西之穆瓦拉德叛乱（880年起）使埃米尔国仅余核心，至阿卜杜拉卒（912年）止。'),
    P(912, 929, 'Abd al-Rahman III as emir', '作为埃米尔之阿卜杜勒-拉赫曼三世',
      'From Abd al-Rahman III\'s accession (912): the revolts subdued province by province, Valdejunquera (920), Bobastro taken after Ibn Hafsun\'s death (928), until he proclaimed himself caliph (929).',
      '自阿卜杜勒-拉赫曼三世即位（912年）起：逐省平定诸叛，巴尔德洪克拉之战（920年），伊本·哈夫逊卒后取博瓦斯特罗（928年），至其自称哈里发（929年）止。'),
    P(929, 976, 'The caliphate of Abd al-Rahman III and al-Hakam II', '阿卜杜勒-拉赫曼三世与哈卡姆二世之哈里发国',
      'From the proclamation of the caliphate (929): Madinat al-Zahra, Simancas (939), the protectorate over the Christian kings and the Maghreb against the Fatimids, al-Hakam II\'s library and the enlarged mosque, until his death (976).',
      '自宣布哈里发国（929年）起：扎赫拉城，西曼卡斯之战（939年），对基督教诸王之宗主地位及在马格里布与法蒂玛王朝相争，哈卡姆二世之藏书与扩建清真寺，至其卒（976年）止。'),
    P(976, 1009, 'Hisham II and the Amirid hajibs', '希沙姆二世与阿米尔家族之哈吉卜',
      'From the child Hisham II\'s accession (976; dual rule, Ph2 a, D7 a): al-Mushafi, then Almanzor as hajib (978) with some fifty campaigns, Barcelona (985) and Santiago (997), Madinat al-Zahira, Abd al-Malik al-Muzaffar, until Sanchuelo was overthrown (1009).',
      '自幼主希沙姆二世即位（976年；二元统治，Ph2 a，D7 a）起：穆斯哈菲，继而曼苏尔任哈吉卜（978年）出征约五十次，巴塞罗那（985年）与圣地亚哥（997年），扎希拉城，阿卜杜勒-马利克·穆扎法尔，至桑丘埃洛被推翻（1009年）止。'),
    P(1009, 1031, 'The Fitna', '内乱（菲特纳）',
      'From Muhammad II\'s coup (1009; Ph2 a): the siege of Córdoba by Sulayman and the Berbers (1010–1013), the Catalan expedition (1010), the Hammudid caliphs (1016–1023, 1025–1026) and the Umayyad restorations, the provinces falling to the taifas, until the notables abolished the caliphate (1031).',
      '自穆罕默德二世政变（1009年；Ph2 a）起：苏莱曼与柏柏尔人围科尔多瓦（1010—1013年），加泰罗尼亚远征（1010年），哈穆德家族之哈里发（1016—1023、1025—1026年）与倭马亚复辟，诸省陷于泰法，至显贵废除哈里发制（1031年）止。')],
    source=SRC[COR])
PH[BAD] = d.rephase(BAD, [
    P(1009, 1022, 'Sabur', '萨布尔', 'From Sabur\'s seizure of the Lower March (c. 1009): Badajoz, Mérida and Lisbon under the Amirid freedman, until his death (1022).',
      '自萨布尔据下边区（约1009年）起：阿米尔家族释奴治下之巴达霍斯、梅里达与里斯本，至其卒（1022年）止。'),
    P(1022, 1068, 'Ibn al-Aftas and al-Muzaffar', '伊本·阿夫塔斯与穆扎法尔',
      'From Abdallah ibn al-Aftas\' seizure of power (1022; Ph2 b): Lisbon recovered, the wars with Seville, al-Muzaffar\'s court, the loss of Coimbra and the lands south of the Mondego to Ferdinand I (1064), until al-Muzaffar\'s death (1068).',
      '自阿卜杜拉·伊本·阿夫塔斯夺权（1022年；Ph2 b）起：收复里斯本，与塞维利亚之战，穆扎法尔之宫廷，科英布拉与蒙德古河以南之地失于费尔南多一世（1064年），至穆扎法尔卒（1068年）止。'),
    P(1068, 1094, 'Yahya and Umar al-Mutawakkil', '叶海亚与欧麦尔·穆塔瓦基勒',
      'From al-Muzaffar\'s death (1068; Ph3: the succession war): Yahya against Umar at Évora, Umar al-Mutawakkil from 1072, Toledo occupied (1080–1081), Sagrajas (1086), until the Almoravids took Badajoz (1094).',
      '自穆扎法尔卒（1068年；Ph3：继承战争）起：叶海亚与据埃武拉之欧麦尔相争，1072年起欧麦尔·穆塔瓦基勒独掌，占托莱多（1080—1081年），萨格拉哈斯之战（1086年），至穆拉比特王朝取巴达霍斯（1094年）止。')],
    source=SRC[BAD])
PH[DEN] = d.rephase(DEN, [
    P(1010, 1045, 'Mujahid', '穆贾希德', 'From Mujahid\'s seizure of Dénia (1010): the first taifa coins (1011), the Balearics (1015) and Sardinia (1015–1016), the raids on the Ligurian and Tuscan coasts, the wars with Valencia until the peace of 1041, until his death (1045).',
      '自穆贾希德据德尼亚（1010年）起：首批泰法钱币（1011年），巴利阿里群岛（1015年）与撒丁岛（1015—1016年），袭掠利古里亚与托斯卡纳沿海，与巴伦西亚之战至1041年议和，至其卒（1045年）止。'),
    P(1045, 1076, 'Ali Iqbal al-Dawla', '阿里·伊克巴勒·道莱', 'From Ali Iqbal al-Dawla\'s accession (1045): thirty years of trade and peace with a large fleet, the Jewish community at court, the Balearic governors, until al-Muqtadir took Dénia (1076).',
      '自阿里·伊克巴勒·道莱即位（1045年）起：凭大型商船队之三十年贸易与和平，宫廷中之犹太社群，巴利阿里总督，至穆克塔迪尔取德尼亚（1076年）止。')],
    source=SRC[DEN])
PH[VAL] = d.rephase(VAL, [
    P(1010, 1021, 'The Saqaliba of Valencia', '巴伦西亚之萨卡利巴',
      'From Mubarak and Muzaffar\'s seizure of power (1010): the two freedmen, Labib of Tortosa (1017) with Mujahid of Dénia in the south, until the Amirid Abd al-Aziz took the city (c. 1021).',
      '自穆巴拉克与穆扎法尔夺权（1010年）起：二释奴，托尔托萨之拉比卜（1017年）与据南部之德尼亚之穆贾希德，至阿米尔家族之阿卜杜勒-阿齐兹取该城（约1021年）止。'),
    P(1021, 1065, 'The Amirids of Valencia', '巴伦西亚之阿米尔家族',
      'From Abd al-Aziz\'s accession (c. 1021; Ph2 b): forty years of stability, Almería held (1038–1041), the peace with Dénia (1041), Abd al-Malik under his vizier, Ferdinand I\'s attack, until al-Mamun of Toledo seized the city (1065).',
      '自阿卜杜勒-阿齐兹即位（约1021年；Ph2 b）起：四十年安定，兼领阿尔梅里亚（1038—1041年），与德尼亚议和（1041年），维齐尔辅佐下之阿卜杜勒-马利克，费尔南多一世来攻，至托莱多之马蒙夺取该城（1065年）止。'),
    P(1075, 1086, 'Abu Bakr and Uthman', '阿布·伯克尔与奥斯曼',
      'From Abu Bakr\'s declaration of independence (1075; Ph2 c, after a gap): Valencia between Toledo, Zaragoza and Castile, Uthman (1085), until Alfonso VI installed al-Qadir (1086).',
      '自阿布·伯克尔宣布独立（1075年；Ph2 c，中断之后）起：周旋于托莱多、萨拉戈萨与卡斯蒂利亚间之巴伦西亚，奥斯曼（1085年），至阿方索六世扶立卡迪尔（1086年）止。')],
    source=SRC[VAL])
PH[ALM] = d.rephase(ALM, [
    P(1012, 1038, 'The Amirid freedmen of Almería', '阿尔梅里亚之阿米尔家族释奴',
      'From Ibn Aflah\'s rule (c. 1012): Khayran\'s siege (1014), the Alcazaba and the mosque enlarged, Zuhayr\'s occupation of Córdoba (1035), until his death fighting Granada (1038).',
      '自伊本·阿夫拉赫统治（约1012年）起：海兰围城（1014年），扩建阿尔卡萨巴与清真寺，祖海尔占科尔多瓦（1035年），至其与格拉纳达交战而亡（1038年）止。'),
    P(1038, 1041, 'Almería under Abd al-Aziz of Valencia', '巴伦西亚之阿卜杜勒-阿齐兹治下之阿尔梅里亚',
      'From Zuhayr\'s death (1038; a change of house, Ph2 b): Abd al-Aziz of Valencia ruling Almería through Ma\'n ibn Sumadih (a personal union, D6 a), until Ma\'n ruled it on his own (1041).',
      '自祖海尔卒（1038年；改换家族，Ph2 b）起：巴伦西亚之阿卜杜勒-阿齐兹经马恩·伊本·苏马迪赫统治阿尔梅里亚（君合国，D6 a），至马恩自主统治（1041年）止。',
      short=('a mandatory boundary at each end (Ph2 b: changes of house in 1038 and 1041)', '两端皆为强制分界（Ph2 b：1038年与1041年改换家族）')),
    P(1041, 1091, 'The Sumadihids', '苏马迪赫家族',
      'From Ma\'n ibn Sumadih\'s independence (1041; Ph2 b): the regency of Abu Utba for the child al-Mu\'tasim, the port and the silk looms, al-Mu\'tasim\'s court of poets, Sagrajas (1086), until the Almoravid conquest (1091).',
      '自马恩·伊本·苏马迪赫独立（1041年；Ph2 b）起：阿布·乌特巴为幼主穆阿台西姆摄政，港口与丝织机，穆阿台西姆之诗人宫廷，萨格拉哈斯之战（1086年），至穆拉比特王朝征服（1091年）止。')],
    source=SRC[ALM])
PH[GRA] = d.rephase(GRA, [
    P(1013, 1038, 'Zawi and Habbus', '扎维与哈布斯',
      'From Zawi ibn Ziri\'s settlement in Elvira (1013): the new city of Granada, the defeat of Abd al-Rahman IV (1018), Habbus\' provinces and jund, until his death (1038).',
      '自扎维·伊本·齐里定居埃尔维拉（1013年）起：新建格拉纳达城，击败阿卜杜勒-拉赫曼四世（1018年），哈布斯之诸省与军团，至其卒（1038年）止。'),
    P(1038, 1073, 'Badis ibn Habbus', '巴迪斯·伊本·哈布斯',
      'From Badis\' accession (1038): the viziers Samuel and Joseph ibn Naghrela, Écija (1039), the conquest of Málaga (1056), the massacre of 1066, until his death and the division of his realm (1073).',
      '自巴迪斯即位（1038年）起：维齐尔撒母耳与约瑟夫·伊本·纳格雷拉，埃西哈之役（1039年），征服马拉加（1056年），1066年之屠杀，至其卒并分其国（1073年）止。'),
    P(1073, 1090, 'Abdallah ibn Buluggin', '阿卜杜拉·伊本·布卢金',
      'From the division of 1073 (Ph3: Málaga lost): Abdallah against his brother Tamim, the parias to Alfonso VI, Sagrajas (1086), until the Almoravids deposed him (1090).',
      '自1073年分国（Ph3：失马拉加）起：阿卜杜拉与其弟塔米姆相争，向阿方索六世纳贡，萨格拉哈斯之战（1086年），至穆拉比特王朝废之（1090年）止。')],
    source=SRC[GRA])
PH[ZAR] = d.rephase(ZAR, [
    P(1013, 1039, 'The Tujibids', '图吉布家族',
      'From al-Mundhir I\'s rule (c. 1013): the Tujibid governors of the Upper March become independent, Yahya and al-Mundhir II, until al-Mundhir was murdered (1039).',
      '自蒙迪尔一世统治（约1013年）起：上边区之图吉布家族总督自立，叶海亚与蒙迪尔二世，至蒙迪尔遇害（1039年）止。'),
    P(1039, 1082, 'Al-Musta\'in I and al-Muqtadir', '穆斯塔因一世与穆克塔迪尔',
      'From the Banu Hud\'s seizure of Zaragoza (1039; Ph2 b): al-Musta\'in\'s division (1046) and al-Muqtadir\'s wars with his brothers, Barbastro (1064–1065), the Aljafería, Tortosa (1060), Dénia (1076) and Lleida (1079), until his death (1082).',
      '自胡德家族取萨拉戈萨（1039年；Ph2 b）起：穆斯塔因之分国（1046年）与穆克塔迪尔与诸弟之战，巴尔瓦斯特罗（1064—1065年），阿尔哈费里亚宫，托尔托萨（1060年）、德尼亚（1076年）与莱里达（1079年），至其卒（1082年）止。'),
    P(1082, 1110, 'Al-Mu\'taman and al-Musta\'in II', '穆阿塔明与穆斯塔因二世',
      'From the division of 1082 (Ph3: the eastern lands to Lleida): El Cid in al-Mu\'taman\'s service, the mathematician king, al-Musta\'in II against Aragon and the Almoravids, Huesca lost (1096), until the Almoravids took Zaragoza (1110).',
      '自1082年分国（Ph3：东部之地归莱里达）起：熙德效力于穆阿塔明，数学家国王，穆斯塔因二世抵御阿拉贡与穆拉比特王朝，失韦斯卡（1096年），至穆拉比特王朝取萨拉戈萨（1110年）止。')],
    source=SRC[ZAR])
PH[SEV] = d.rephase(SEV, [
    P(1023, 1042, 'The qadi Abu al-Qasim', '卡迪阿布·卡西姆',
      'From the qadi\'s seizure of power (1023): the pretended Hisham II, the wars with the Berber taifas, Écija (1039), until his death (1042).',
      '自卡迪夺权（1023年）起：假希沙姆二世，与柏柏尔诸泰法之战，埃西哈之役（1039年），至其卒（1042年）止。'),
    P(1042, 1069, 'Al-Mu\'tadid', '穆阿台迪德',
      'From al-Mu\'tadid\'s accession (1042): the annexation of the western taifas (1044–1069), the bath-house trap (1053), the pretended caliph given up (1060), until his death (1069).',
      '自穆阿台迪德即位（1042年）起：兼并西部诸泰法（1044—1069年），浴室之计（1053年），弃假哈里发（1060年），至其卒（1069年）止。'),
    P(1069, 1091, 'Al-Mu\'tamid', '穆阿台米德',
      'From al-Mu\'tamid\'s accession (1069): Córdoba (1070) and Murcia (1078), the parias to Alfonso VI, the poets and al-Zarqali\'s circle, Sagrajas (1086), until the Almoravids took Seville (1091).',
      '自穆阿台米德即位（1069年）起：科尔多瓦（1070年）与穆尔西亚（1078年），向阿方索六世纳贡，诸诗人与扎尔卡利之圈子，萨格拉哈斯之战（1086年），至穆拉比特王朝取塞维利亚（1091年）止。')],
    source=SRC[SEV])
PH[TOL] = d.rephase(TOL, [
    P(1018, 1032, 'The notables of Toledo', '托莱多之显贵',
      'From the expulsion of the caliph\'s governor (1018): Toledo ruled by its notables (the qadi Ya\'ish ibn Muhammad, Ibn Masarra, the Banu Matiyo), until they gave the city to the Dhunnunids (c. 1032).',
      '自逐哈里发之总督（1018年）起：托莱多由其显贵统治（卡迪亚伊什·伊本·穆罕默德、伊本·马萨拉、马蒂约家族），至其以该城交予祖努恩家族（约1032年）止。'),
    P(1032, 1075, 'Ismail al-Zafir and al-Mamun', '伊斯梅尔·扎菲尔与马蒙',
      'From Ismail al-Zafir\'s rule (c. 1032; Ph2 a and b): the wars with Córdoba and Zaragoza, al-Mamun\'s tribute to Ferdinand I, Valencia (1065) and Córdoba (1075) annexed, Toledo\'s scholars and astronomers, until his death (1075).',
      '自伊斯梅尔·扎菲尔统治（约1032年；Ph2 a与b）起：与科尔多瓦及萨拉戈萨之战，马蒙向费尔南多一世纳贡，并巴伦西亚（1065年）与科尔多瓦（1075年），托莱多之学者与天文学家，至其卒（1075年）止。'),
    P(1075, 1085, 'Al-Qadir', '卡迪尔',
      'From al-Qadir\'s accession (1075; Ph3: Valencia and Córdoba lost): his expulsion and return (1080–1081), the Castilian protection, until he gave Toledo to Alfonso VI (1085).',
      '自卡迪尔即位（1075年；Ph3：失巴伦西亚与科尔多瓦）起：其被逐与复归（1080—1081年），卡斯蒂利亚之保护，至其以托莱多交与阿方索六世（1085年）止。')],
    source=SRC[TOL])
PH[MAJ] = d.rephase(MAJ, [
    P(1076, 1115, 'The emirs of Majorca', '马略卡之埃米尔',
      'From al-Murtada\'s independence (1076): the corsairs of Majorca, Mubassir Nasir al-Dawla (1093), the Pisan–Catalan crusade and the fall of Palma (1114–1115).',
      '自穆尔塔达独立（1076年）起：马略卡之海盗，穆巴希尔·纳西尔·道莱（1093年），比萨—加泰罗尼亚十字军与帕尔马陷落（1114—1115年）。')],
    source=SRC[MAJ])
for pid_ in NEW:
    PH[pid_] = [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: the 65 legacy rows checked; rows added (a source on every row)
LIST = {COR: 'Caliphate of Córdoba', BAD: 'Taifa of Badajoz', DEN: 'Taifa of Dénia', VAL: 'Taifa of Valencia', ALM: 'Taifa of Almería', GRA: 'Taifa of Granada',
        ZAR: 'Taifa of Zaragoza', SEV: 'Taifa of Seville', TOL: 'Taifa of Toledo', MAJ: 'Taifa of Majorca', MAL: 'Taifa of Málaga', ALG: 'Taifa of Algeciras',
        CJA: 'Taifa of Córdoba', MUR: 'Taifa of Murcia', LER: 'Taifa of Lérida', TOR: 'Taifa of Tortosa', ALB: 'Taifa of Albarracín', ALP: 'Taifa of Alpuente',
        NIE: 'Taifa of Niebla', HUE: 'Taifa of Saltés and Huelva', SMA: 'Taifa of Santa Maria do Algarve', SIL: 'Taifa of Silves', CAR: 'Taifa of Carmona',
        MOR: 'Taifa of Morón', ARC: 'Taifa of Arcos', RON: 'Taifa of Ronda'}
LIST_ZH = {COR: '科尔多瓦哈里发国', BAD: '巴达霍斯泰法', DEN: '德尼亚泰法', VAL: '巴伦西亚泰法', ALM: '阿尔梅里亚泰法', GRA: '格拉纳达泰法', ZAR: '萨拉戈萨泰法', SEV: '塞维利亚泰法',
           TOL: '托莱多泰法', MAJ: '马略卡泰法', MAL: '马拉加泰法', ALG: '阿尔赫西拉斯泰法', CJA: '科尔多瓦泰法', MUR: '穆尔西亚泰法', LER: '莱里达泰法', TOR: '托尔托萨泰法',
           ALB: '阿尔瓦拉辛泰法', ALP: '阿尔蓬特泰法', NIE: '涅夫拉泰法', HUE: '萨尔特斯与韦尔瓦泰法', SMA: '阿尔加维圣玛利亚泰法', SIL: '锡尔维什泰法', CAR: '卡莫纳泰法',
           MOR: '莫龙泰法', ARC: '阿尔科斯泰法', RON: '龙达泰法'}
SRCR = dict(SRC)
SRCR.update({MAL: SRC_MAL, ALG: SRC_MAL, CJA: SRC_JAH, MUR: W + ';' + ES, LER: SRC_LER + ';' + ES, TOR: W + ';' + ES, ALB: SRC_ALB, ALP: SRC_ALP,
             NIE: W + ';' + BR_ABB, HUE: W + ';' + ES, SMA: W + ';' + ES, SIL: W + ';' + RAH_MUT, CAR: W + ';' + BR_ABB, MOR: W + ';' + BR_ABB, ARC: W + ';' + BR_ABB,
             RON: W + ';' + ES})
def yr(s, e, sp, ep):
    a = ('fl. ' if sp == 'floruit' else 'c. ' if sp == 'circa' else '') + (str(s) if s != '' else '?')
    b = ('c. ' if ep == 'circa' else '') + (str(e) if e != '' else '?')
    return a if (s == e and sp == 'floruit') else f'{a}–{b}'
def yr_zh(s, e, sp, ep):
    a = ('约' if sp in ('floruit', 'circa') else '') + (f'{s}年' if s != '' else '？')
    b = ('约' if ep == 'circa' else '') + (f'{e}年' if e != '' else '？')
    return a + ('在位' if sp == 'floruit' else '') if (s == e and sp == 'floruit') else f'{a}—{b}'
ROWS = [
    # --- Córdoba (24 legacy rows; the enwiki list agrees with Britannica on the reigns; the Amirid hajibs added as effective rulers, D7 a)
    ('R005723', COR, MON, EMIR, 'Abd al-Rahman I', '阿卜杜勒-拉赫曼一世', 756, 788, X, X, C, 'al-Dakhil; founder of the independent emirate', '“入境者”；独立埃米尔国之祖'),
    ('R005724', COR, MON, EMIR, 'Hisham I', '希沙姆一世', 788, 796, X, X, C, '', ''),
    ('R005725', COR, MON, EMIR, 'Al-Hakam I', '哈卡姆一世', 796, 822, X, X, C, 'the revolt of the Suburb (818)', '郊区之叛（818年）'),
    ('R005726', COR, MON, EMIR, 'Abd al-Rahman II', '阿卜杜勒-拉赫曼二世', 822, 852, X, X, C, '', ''),
    ('R005727', COR, MON, EMIR, 'Muhammad I', '穆罕默德一世', 852, 886, X, X, C, '', ''),
    ('R005728', COR, MON, EMIR, 'Al-Mundhir', '蒙齐尔', 886, 888, X, X, C, '', ''),
    ('R005729', COR, MON, EMIR, 'Abdullah', '阿卜杜拉', 888, 912, X, X, C, '', ''),
    ('R005730', COR, MON, EMIR, 'Abd al-Rahman III', '阿卜杜勒-拉赫曼三世', 912, 929, X, X, C, 'emir until he took the title of caliph (929)', '称哈里发（929年）前为埃米尔'),
    ('R006943', COR, MON, CALIPH, 'Abd al-Rahman III', '阿卜杜勒-拉赫曼三世', 929, 961, X, X, C, 'al-Nasir li-Din Allah', '纳绥尔'),
    ('R006944', COR, MON, CALIPH, 'Al-Hakam II', '哈卡姆二世', 961, 976, X, X, C, 'al-Mustansir', '穆斯坦绥尔'),
    ('R006945', COR, MON, CALIPH, 'Hisham II', '希沙姆二世', 976, 1009, X, X, C, 'al-Mu\'ayyad; a child at accession, the Amirid hajibs ruling for him (978–1009)', '穆阿耶德；即位时年幼，阿米尔家族之哈吉卜代其执政（978—1009年）'),
    ('R006946', COR, MON, CALIPH, 'Muhammad II', '穆罕默德二世', 1009, 1010, X, X, C, 'al-Mahdi; reigned 1009 and again 1010', '马赫迪；1009年在位，1010年复位'),
    ('R006947', COR, RIV, CALIPH, 'Sulayman ibn al-Hakam', '苏莱曼·伊本·哈卡姆', 1009, 1010, X, X, C, 'al-Musta\'in, the Berbers\' caliph against Muhammad II', '穆斯塔因，柏柏尔人所立以对抗穆罕默德二世之哈里发'),
    ('R006948', COR, MON, CALIPH, 'Hisham II', '希沙姆二世', 1010, 1013, X, X, C, 'restored by the Slav generals; killed when Sulayman took Córdoba (1013)', '为斯拉夫将领复立；苏莱曼取科尔多瓦时被杀（1013年）'),
    ('R006949', COR, MON, CALIPH, 'Sulayman ibn al-Hakam', '苏莱曼·伊本·哈卡姆', 1013, 1016, X, X, C, 'second reign; granted provinces to his Berber allies', '第二次在位；以诸省授其柏柏尔盟友'),
    ('R006950', COR, MON, CALIPH, 'Ali ibn Hammud al-Nasir', '阿里·伊本·哈穆德', 1016, 1018, X, X, C, 'the first Hammudid caliph', '首位哈穆德家族哈里发'),
    ('R006951', COR, RIV, CALIPH, 'Abd al-Rahman IV', '阿卜杜勒-拉赫曼四世', 1018, 1018, X, X, C, 'al-Murtada, proclaimed in the east, killed after his defeat at Granada', '穆尔塔达，于东部被拥立，于格拉纳达战败后被杀'),
    ('R006952', COR, MON, CALIPH, 'Al-Qasim al-Ma\'mun', '卡西姆·马蒙', 1018, 1021, X, X, C, 'Hammudid', '哈穆德家族'),
    ('R006953', COR, MON, CALIPH, 'Yahya ibn Ali', '叶海亚·伊本·阿里', 1021, 1023, X, X, C, 'al-Mu\'tali; later caliph at Málaga', '穆阿台利；后为马拉加之哈里发'),
    ('R006954', COR, MON, CALIPH, 'Al-Qasim al-Ma\'mun', '卡西姆·马蒙', 1023, 1023, X, X, C, 'restored briefly', '短暂复位'),
    ('R006955', COR, MON, CALIPH, 'Abd al-Rahman V', '阿卜杜勒-拉赫曼五世', 1023, 1024, X, X, C, 'al-Mustazhir', '穆斯塔兹希尔'),
    ('R006956', COR, MON, CALIPH, 'Muhammad III', '穆罕默德三世', 1024, 1025, X, X, C, 'al-Mustakfi', '穆斯塔克菲'),
    ('R006957', COR, MON, CALIPH, 'Yahya ibn Ali', '叶海亚·伊本·阿里', 1025, 1026, X, X, C, 'second reign at Córdoba, then expelled to Málaga', '第二次于科尔多瓦在位，旋被逐往马拉加'),
    ('R006958', COR, MON, CALIPH, 'Hisham III', '希沙姆三世', 1027, 1031, X, X, C, 'al-Mu\'tadd; deposed by the notables, the caliphate abolished', '穆阿塔德；为显贵所废，哈里发制废除'),
    (None, COR, EFF, HAJIB, 'Almanzor', '曼苏尔', 978, 1002, X, X, C, 'Muhammad ibn Abi Amir al-Mansur, hajib and virtual ruler for 24 years (Britannica)', '穆罕默德·伊本·阿比·阿米尔·曼苏尔，哈吉卜，实际统治24年（不列颠百科）'),
    (None, COR, EFF, HAJIB, 'Abd al-Malik al-Muzaffar', '阿卜杜勒-马利克·穆扎法尔', 1002, 1008, X, X, C, 'son of Almanzor, invested as hajib (10 August 1002), died 20 October 1008', '曼苏尔之子，受任哈吉卜（1002年8月10日），1008年10月20日卒'),
    (None, COR, EFF, HAJIB, 'Abd al-Rahman Sanchuelo', '阿卜杜勒-拉赫曼·桑丘埃洛', 1008, 1009, X, X, C, 'named heir by Hisham II; overthrown and killed (4 March 1009)', '为希沙姆二世立为继承人；被推翻并杀（1009年3月4日）'),
    # --- Badajoz (5 legacy rows; Britannica, the TDV encyclopaedia and the Tonegawa catalogue: al-Muzaffar to 1068, Yahya 1068–c. 1072, Umar al-Mutawakkil 1068–1094)
    ('R007565', BAD, MON, EMIR, 'Sabur al-Saqlabi', '萨布尔·萨克拉比', 1009, 1022, CI, X, PR, 'an Amirid freedman (the taifa list: from 1013)', '阿米尔家族释奴（泰法列表：自1013年）'),
    ('R007566', BAD, MON, EMIR, 'Abdallah ibn al-Aftas', '阿卜杜拉·伊本·阿夫塔斯', 1022, 1045, X, X, C, 'al-Mansur; Sabur\'s vizier, founder of the Aftasids (Britannica: 1022–1045; the list: to 1044)', '曼苏尔；萨布尔之维齐尔，阿夫塔斯家族之祖（不列颠百科：1022—1045年；列表：至1044年）', BR_AFT),
    ('R007567', BAD, MON, EMIR, 'Abu Bakr Muhammad al-Muzaffar', '阿布·伯克尔·穆罕默德·穆扎法尔', 1045, 1068, X, X, C, 'the list: to 1066; Britannica and the Tonegawa catalogue: died 1068 (460H)', '列表：至1066年；不列颠百科与利根川钱币目录：1068年卒（伊历460年）', BR_AFT),
    ('R007568', BAD, MON, EMIR, 'Yahya al-Mansur', '叶海亚·曼苏尔', 1068, 1072, X, CI, PR, 'disputed the throne with his brother Umar until his death (c. 1072; the legacy row 1067–1079 corrected)', '与其弟欧麦尔争位至其卒（约1072年；旧行1067—1079年已更正）', BR_AFT),
    ('R007569', BAD, MON, EMIR, 'Umar al-Mutawakkil', '欧麦尔·穆塔瓦基勒', 1072, 1094, CI, X, C, 'sole ruler from Yahya\'s death; killed by the Almoravids (the legacy row "Muhammad ibn Abu Bakr, 1079–1094" renamed and redated)', '叶海亚卒后独掌；为穆拉比特王朝所杀（旧行“穆罕默德·伊本·阿布·伯克尔，1079—1094年”已改名并更正年代）', BR_AFT),
    (None, BAD, RIV, EMIR, 'Umar al-Mutawakkil', '欧麦尔·穆塔瓦基勒', 1068, 1072, X, CI, PR, 'ruled Évora against his brother Yahya (Tonegawa: 460–487H)', '据埃武拉与其兄叶海亚相争（利根川钱币目录：伊历460—487年）', TON),
    # --- Dénia (2 legacy rows)
    ('R007586', DEN, MON, EMIR, 'Mujahid al-Amiri', '穆贾希德·阿米里', 1010, 1045, X, X, C, 'al-Muwaffaq; held the south of Valencia 1017–1021', '穆瓦法格；1017—1021年据巴伦西亚南部'),
    ('R007587', DEN, MON, EMIR, 'Ali Iqbal al-Dawla', '阿里·伊克巴勒·道莱', 1045, 1076, X, X, C, 'captured in Sardinia as a boy and ransomed (1032); deposed by al-Muqtadir', '幼时于撒丁岛被俘，1032年赎回；为穆克塔迪尔所废', GEC_HUD),
    # --- Valencia (7 legacy rows; a regent added)
    ('R007581', VAL, MON, EMIR, 'Mubarak al-Saqlabi', '穆巴拉克·萨克拉比', 1010, 1017, X, X, C, 'with Muzaffar; died 1017/1018', '与穆扎法尔共治；1017/1018年卒'),
    ('R007582', VAL, MON, EMIR, 'Muzaffar al-Saqlabi', '穆扎法尔·萨克拉比', 1010, 1017, X, X, C, 'expelled at Mubarak\'s death', '穆巴拉克卒时被逐'),
    ('R007583', VAL, MON, EMIR, 'Labib al-Saqlabi', '拉比卜·萨克拉比', 1017, 1021, X, CI, C, 'lord of Tortosa, chosen by the people; Mujahid of Dénia held the south (1017–1021)', '托尔托萨领主，为民众所择；德尼亚之穆贾希德据其南部（1017—1021年）'),
    ('R007584', VAL, MON, EMIR, 'Abd al-Aziz al-Mansur', '阿卜杜勒-阿齐兹·曼苏尔', 1021, 1061, CI, X, C, 'grandson of Almanzor; also lord of Almería 1038–1041', '曼苏尔之孙；1038—1041年兼为阿尔梅里亚领主'),
    ('R007585', VAL, MON, EMIR, 'Abd al-Malik ibn Abd al-Aziz', '阿卜杜勒-马利克·伊本·阿卜杜勒-阿齐兹', 1061, 1065, X, X, C, 'al-Muzaffar; deposed by al-Mamun of Toledo', '穆扎法尔；为托莱多之马蒙所废'),
    (None, VAL, RGT, REGT, 'Abu Bakr ibn Abd al-Aziz', '阿布·伯克尔·伊本·阿卜杜勒-阿齐兹', 1061, 1065, X, X, PR, 'the vizier, regent for the young Abd al-Malik', '维齐尔，为年幼之阿卜杜勒-马利克摄政'),
    ('R023888', VAL, MON, EMIR, 'Abu Bakr ibn Abd al-Aziz', '阿布·伯克尔·伊本·阿卜杜勒-阿齐兹', 1075, 1085, X, X, C, 'Toledo\'s governor, independent from al-Mamun\'s death', '托莱多所任总督，马蒙卒后自立'),
    ('R023889', VAL, MON, EMIR, 'Uthman ibn Abu Bakr', '奥斯曼·伊本·阿布·伯克尔', 1085, 1086, X, X, C, 'deposed when Alfonso VI installed al-Qadir', '阿方索六世扶立卡迪尔时被废'),
    # --- Almería (6 legacy rows, three redated; three added)
    ('R007588', ALM, MON, EMIR, 'Ibn Aflah', '伊本·阿夫拉赫', 1012, 1014, CI, X, PR, 'a Slav freedman; whether independent of Córdoba is debated (the legacy start 1010 corrected)', '斯拉夫释奴；是否已脱离科尔多瓦有争议（旧起始1010年已更正）'),
    ('R007589', ALM, MON, EMIR, 'Khayran al-Amiri', '海兰·阿米里', 1014, 1028, X, X, C, 'lord of Murcia, "the first fully independent emir"', '穆尔西亚领主，“首位完全独立之埃米尔”'),
    ('R007590', ALM, MON, EMIR, 'Zuhayr al-Amiri', '祖海尔·阿米里', 1028, 1038, X, X, C, 'occupied Córdoba (1035); killed fighting Granada', '占科尔多瓦（1035年）；与格拉纳达交战而亡'),
    (None, ALM, MON, EMIR, 'Abu Bakr al-Ramimi', '阿布·伯克尔·拉米米', 1038, 1038, FL, X, PR, 'briefly after Zuhayr\'s death (the enwiki list)', '祖海尔卒后短暂在位（英文维基列表）'),
    ('R007591', ALM, MON, EMIR, 'Abd al-Aziz al-Mansur', '阿卜杜勒-阿齐兹·曼苏尔', 1038, 1041, X, X, C, 'king of Valencia (a personal union; the legacy row to 1044 corrected)', '巴伦西亚国王（君合国；旧行至1044年已更正）'),
    ('R007592', ALM, MON, EMIR, 'Ma\'n ibn Sumadih', '马恩·伊本·苏马迪赫', 1041, 1051, X, X, C, 'Abd al-Aziz\'s governor, then independent (the legacy start 1044 corrected)', '阿卜杜勒-阿齐兹之总督，后自立（旧起始1044年已更正）'),
    ('R007593', ALM, MON, EMIR, 'Abu Yahya Muhammad al-Mu\'tasim', '阿布·叶海亚·穆罕默德·穆阿台西姆', 1051, 1091, X, X, C, 'a child at accession; died during the Almoravid siege', '即位时年幼；卒于穆拉比特王朝围城期间'),
    (None, ALM, RGT, REGT, 'Abu Utba', '阿布·乌特巴', 1052, 1054, X, CI, PR, 'regent for al-Mu\'tasim (to 1054 or 1055)', '为穆阿台西姆摄政（至1054或1055年）'),
    (None, ALM, MON, EMIR, 'Ahmad Mu\'izz al-Dawla', '艾哈迈德·穆伊兹·道莱', 1091, 1091, X, X, PR, 'son of al-Mu\'tasim, June to October or November 1091', '穆阿台西姆之子，1091年6月至10或11月'),
    # --- Granada (4 legacy rows)
    ('R007648', GRA, MON, EMIR, 'Zawi ibn Ziri', '扎维·伊本·齐里', 1013, 1019, X, CI, C, 'left for Africa in 1019 or 1020', '1019或1020年返回非洲'),
    ('R007649', GRA, MON, EMIR, 'Habbus al-Muzaffar', '哈布斯·穆扎法尔', 1019, 1038, CI, X, C, 'nephew of Zawi, called by the qadi of Granada', '扎维之侄，为格拉纳达卡迪所迎'),
    ('R007650', GRA, MON, EMIR, 'Badis ibn Habus', '巴迪斯·伊本·哈布斯', 1038, 1073, X, X, C, 'took Málaga (1056; DBE)', '取马拉加（1056年；西班牙传记大辞典）', RAH_BAD),
    ('R007651', GRA, MON, EMIR, 'Abdallah ibn Buluggin', '阿卜杜拉·伊本·布卢金', 1073, 1090, X, X, C, 'deposed by the Almoravids; author of the Tibyan', '为穆拉比特王朝所废；《提比彦》之作者'),
    # --- Zaragoza (8 legacy rows; García-Sanjuán's list as given in enwiki; GEC and Britannica for the Hudids)
    ('R007652', ZAR, MON, EMIR, 'Al-Mundhir I', '蒙迪尔一世', 1013, 1022, CI, X, C, 'the Tujibid governor of the Upper March (the list: c. 1013–1021/1022)', '上边区之图吉布家族总督（列表：约1013—1021/1022年）'),
    ('R007653', ZAR, MON, EMIR, 'Yahya ibn al-Mundhir', '叶海亚·伊本·蒙迪尔', 1022, 1036, X, X, C, '', ''),
    ('R007654', ZAR, MON, EMIR, 'Al-Mundhir II', '蒙迪尔二世', 1036, 1039, X, X, C, 'murdered by his cousin Abd Allah ibn al-Hakam (1038/1039)', '为其堂兄弟阿卜杜拉·伊本·哈卡姆所杀（1038/1039年）'),
    (None, ZAR, MON, EMIR, 'Abd Allah ibn al-Hakam', '阿卜杜拉·伊本·哈卡姆', 1039, 1039, X, X, PR, 'Tujibid usurper for a few weeks, driven out by Sulayman ibn Hud', '图吉布家族篡位者，在位数周，为苏莱曼·伊本·胡德所逐'),
    ('R007655', ZAR, MON, EMIR, 'Al-Musta\'in I', '穆斯塔因一世', 1039, 1046, X, X, C, 'Sulayman ibn Hud, governor of Lleida', '苏莱曼·伊本·胡德，莱里达总督', BR_HUD),
    ('R007656', ZAR, MON, EMIR, 'Ahmad al-Muqtadir', '艾哈迈德·穆克塔迪尔', 1046, 1082, X, X, C, 'GEC and Britannica: to 1081; died about July 1082 (Fletcher, in enwiki; the legacy end 1083 corrected)', '加泰罗尼亚大百科与不列颠百科：至1081年；约1082年7月卒（弗莱彻，见英文维基；旧终止1083年已更正）', GEC_HUD),
    ('R007657', ZAR, MON, EMIR, 'Yusuf al-Mu\'taman', '优素福·穆阿塔明', 1082, 1085, X, X, C, 'mathematician, El Cid in his service', '数学家，熙德效力于其麾下', GEC_HUD),
    ('R007658', ZAR, MON, EMIR, 'Al-Musta\'in II', '穆斯塔因二世', 1085, 1110, X, X, C, 'killed at Valtierra fighting Aragon (January 1110)', '与阿拉贡交战战死于巴尔铁拉（1110年1月）'),
    ('R007659', ZAR, MON, EMIR, 'Abd al-Malik Imad al-Dawla', '阿卜杜勒-马利克·伊马德·道莱', 1110, 1110, X, X, C, 'January–May 1110; withdrew to Rueda', '1110年1月至5月；退守鲁埃达'),
    # --- Seville (3 legacy rows; Britannica, DBE and the Tonegawa catalogue agree)
    ('R007721', SEV, MON, EMIR, 'Abu al-Qasim', '阿布·卡西姆', 1023, 1042, X, X, C, 'the qadi Muhammad ibn Abbad; died 24 January 1042 (DBE)', '卡迪穆罕默德·伊本·阿巴德；1042年1月24日卒（西班牙传记大辞典）'),
    ('R007722', SEV, MON, EMIR, 'Abbad II al-Mu\'tadid', '阿巴德二世·穆阿台迪德', 1042, 1069, X, X, C, 'died 28 February 1069', '1069年2月28日卒'),
    ('R007723', SEV, MON, EMIR, 'Al-Mu\'tamid ibn Abbad', '穆阿台米德·伊本·阿巴德', 1069, 1091, X, X, C, 'poet king; exiled to Aghmat', '诗人国王；被流放至阿格马特'),
    # --- Toledo (4 legacy rows)
    ('R007887', TOL, MON, EMIR, 'Ismail al-Zahir', '伊斯梅尔·扎希尔', 1032, 1043, CI, X, C, 'al-Zafir; sent to Toledo at its people\'s request; reign 1032–1043 (enwiki; the legacy start 1031 corrected)', '扎菲尔；应托莱多民众之请而至；在位1032—1043年（英文维基；旧起始1031年已更正）', BR_ZAF),
    ('R007888', TOL, MON, EMIR, 'Yahya al-Mamun', '叶海亚·马蒙', 1043, 1075, X, X, C, 'died at Córdoba (1075)', '卒于科尔多瓦（1075年）', BR_ZAF),
    ('R007889', TOL, MON, EMIR, 'Yahya al-Qadir', '叶海亚·卡迪尔', 1075, 1080, X, X, C, 'grandson of al-Mamun; expelled when Umar of Badajoz occupied Toledo', '马蒙之孙；巴达霍斯之欧麦尔占托莱多时被逐'),
    ('R007890', TOL, MON, EMIR, 'Yahya al-Qadir', '叶海亚·卡迪尔', 1081, 1085, X, X, C, 'restored with Castilian help; handed Toledo to Alfonso VI', '借卡斯蒂利亚之助复位；以托莱多交与阿方索六世'),
    # --- Majorca (2 legacy rows; one added)
    ('R007676', MAJ, MON, EMIR, 'Ibn Aglab al-Murtada', '伊本·阿格拉布·穆尔塔达', 1076, 1093, X, X, C, 'Abd Allah al-Murtada, Dénia\'s governor', '阿卜杜拉·穆尔塔达，德尼亚之总督'),
    ('R007677', MAJ, MON, EMIR, 'Mubassir', '穆巴希尔', 1093, 1114, X, X, C, 'Nasir al-Dawla; died during the Pisan siege', '纳西尔·道莱；卒于比萨人围城期间'),
    (None, MAJ, MON, EMIR, 'Abu l-Rabi Sulayman', '阿布·拉比·苏莱曼', 1114, 1115, X, X, PR, 'led the defence of Palma; taken to Pisa (1115)', '领导帕尔马之防守；被押往比萨（1115年）'),
    # --- Málaga (the enwiki list; the Hammudid caliphs)
    (None, MAL, MON, CALIPH, 'Yahya I al-Mu\'tali', '叶海亚一世·穆阿台利', 1026, 1035, X, X, C, 'caliph at Córdoba 1021–1023 and 1025–1026', '1021—1023与1025—1026年为科尔多瓦哈里发'),
    (None, MAL, MON, CALIPH, 'Idris I al-Muta\'ayyad', '伊德里斯一世·穆塔阿耶德', 1035, 1039, X, X, C, 'brother of Yahya', '叶海亚之弟'),
    (None, MAL, MON, CALIPH, 'Yahya II al-Qa\'im', '叶海亚二世·卡伊姆', 1039, 1040, X, X, C, 'ousted by his uncle', '为其叔所逐'),
    (None, MAL, MON, CALIPH, 'Hasan al-Mustansir', '哈桑·穆斯坦绥尔', 1040, 1042, X, X, C, '', ''),
    (None, MAL, RIV, CALIPH, 'Naja', '纳贾', 1042, 1042, X, X, PR, 'the Slav general who usurped power, killed the same year', '篡位之斯拉夫将领，同年被杀'),
    (None, MAL, MON, CALIPH, 'Idris II al-Ali', '伊德里斯二世·阿里', 1042, 1047, X, X, C, 'deposed by his cousin', '为其堂兄弟所废'),
    (None, MAL, MON, CALIPH, 'Muhammad I al-Mahdi', '穆罕默德一世·马赫迪', 1047, 1053, X, X, C, 'son of al-Qasim', '卡西姆之子'),
    (None, MAL, MON, CALIPH, 'Idris III al-Sami', '伊德里斯三世·萨米', 1053, 1053, X, X, PR, 'assassinated after a few months', '数月后遇刺'),
    (None, MAL, MON, CALIPH, 'Idris II al-Ali', '伊德里斯二世·阿里', 1053, 1055, X, CI, C, 'restored; died 1054 or 1055', '复位；1054或1055年卒'),
    (None, MAL, MON, CALIPH, 'Muhammad II al-Musta\'li', '穆罕默德二世·穆斯塔利', 1055, 1055, CI, CI, PR, 'deposed by his brother', '为其弟所废'),
    (None, MAL, MON, CALIPH, 'Yahya III al-Mahdi', '叶海亚三世·马赫迪', 1055, 1056, CI, X, PR, 'lost Málaga to Badis (1056; enwiki 1057/1058); later at Melilla', '失马拉加于巴迪斯（1056年；英文维基1057/1058年）；后居梅利利亚'),
    (None, MAL, MON, EMIR, 'Tamim ibn Buluggin', '塔米姆·伊本·布卢金', 1073, 1090, X, X, C, 'grandson of Badis; deposed by the Almoravids', '巴迪斯之孙；为穆拉比特王朝所废', TON),
    # --- Algeciras
    (None, ALG, MON, EMIR, 'Muhammad ibn al-Qasim', '穆罕默德·伊本·卡西姆', 1035, 1048, X, X, C, 'son of the caliph al-Qasim al-Ma\'mun; proclaimed emir 1039', '哈里发卡西姆·马蒙之子；1039年称埃米尔'),
    (None, ALG, MON, EMIR, 'Al-Qasim al-Wathiq', '卡西姆·瓦希格', 1048, 1055, X, X, PR, 'left when Seville took the city (DBE c. 1054–1055; the list to 1058)', '塞维利亚取该城时出走（西班牙传记大辞典约1054—1055年；列表至1058年）', RAH_BAD),
    # --- the Jahwarid Córdoba (heads of the council)
    (None, CJA, HOS, SHEIKH, 'Abu l-Hazm Jahwar', '阿布·哈兹姆·贾瓦尔', 1031, 1043, X, X, C, 'elected head of the council (Britannica: 1031–1043)', '被选为议会首领（不列颠百科：1031—1043年）'),
    (None, CJA, HOS, SHEIKH, 'Abu l-Walid Muhammad', '阿布·瓦利德·穆罕默德', 1043, 1064, X, CI, C, 'son of Jahwar; ruled 21 years, leaving the government to his sons in his old age', '贾瓦尔之子；在位21年，晚年以政务付诸二子'),
    (None, CJA, HOS, SHEIKH, 'Abd al-Malik ibn Muhammad', '阿卜杜勒-马利克·伊本·穆罕默德', 1064, 1070, CI, X, C, 'pushed aside his brother Abd al-Rahman; deposed and exiled to Saltés by al-Mu\'tamid', '排挤其兄阿卜杜勒-拉赫曼；为穆阿台米德所废并流放萨尔特斯'),
    # --- Murcia
    (None, MUR, MON, EMIR, 'Muhammad ibn Tahir', '穆罕默德·伊本·塔希尔', 1065, 1078, X, X, PR, 'Abu Abd al-Rahman, governor for Valencia from 1063, independent from 1065; deposed by Ibn Ammar', '阿布·阿卜杜勒-拉赫曼，1063年起为巴伦西亚之总督，1065年起自立；为伊本·阿马尔所废'),
    # --- Lleida
    (None, LER, MON, EMIR, 'Yusuf al-Muzaffar', '优素福·穆扎法尔', 1046, 1079, X, X, C, 'son of al-Musta\'in I; deposed by his brother (eswiki 1079; enwiki 1078/1081)', '穆斯塔因一世之子；为其兄所废（西班牙文维基1079年；英文维基1078/1081年）'),
    (None, LER, MON, EMIR, 'Al-Mundhir Imad al-Dawla', '蒙迪尔·伊马德·道莱', 1082, 1090, X, X, C, 'son of al-Muqtadir, lord of Lleida, Tortosa and Dénia (GEC: 1081–1090)', '穆克塔迪尔之子，莱里达、托尔托萨与德尼亚领主（加泰罗尼亚大百科：1081—1090年）'),
    (None, LER, MON, EMIR, 'Sulayman Sayyid al-Dawla', '苏莱曼·赛义德·道莱', 1090, 1102, X, X, PR, 'a minor under regents; coins at Tortosa to 1099; the end 1102 or 1110', '幼主，诸摄政辅之；托尔托萨钱币至1099年；终止1102或1110年'),
    # --- Tortosa
    (None, TOR, MON, EMIR, 'Labib al-Fata', '拉比卜·法塔', 1010, 1039, CI, CI, PR, 'a Slav freedman; also lord of Valencia 1017–1021', '斯拉夫释奴；1017—1021年兼为巴伦西亚领主'),
    (None, TOR, MON, EMIR, 'Muqatil Sayf al-Milla', '穆卡提勒·赛夫·米拉', 1039, 1053, CI, CI, PR, 'the list: before 1039/1040 to 1053/1054', '列表：1039/1040年前至1053/1054年'),
    (None, TOR, MON, EMIR, 'Ya\'la', '叶尔拉', 1053, 1057, CI, CI, PR, 'the list: 1053/1054–1057/1058', '列表：1053/1054—1057/1058年'),
    (None, TOR, MON, EMIR, 'Nabil', '纳比勒', 1057, 1060, CI, X, PR, 'deposed when al-Muqtadir annexed Tortosa', '穆克塔迪尔吞并托尔托萨时被废'),
    # --- Albarracín
    (None, ALB, MON, EMIR, 'Hudayl ibn Razin', '胡代勒·伊本·拉津', 1012, 1045, CI, X, C, 'Izz al-Dawla (DBE: independent about 1013)', '伊兹·道莱（西班牙传记大辞典：约1013年独立）', RAH_HUD),
    (None, ALB, MON, EMIR, 'Abd al-Malik ibn Hudayl', '阿卜杜勒-马利克·伊本·胡代勒', 1045, 1103, X, X, C, 'Abu Marwan; paid tribute to El Cid', '阿布·马尔万；向熙德纳贡', RAH_HUD),
    (None, ALB, MON, EMIR, 'Yahya Husam al-Dawla', '叶海亚·胡萨姆·道莱', 1103, 1104, X, X, C, 'lost the taifa to the Almoravids', '失泰法于穆拉比特王朝'),
    # --- Alpuente
    (None, ALP, MON, EMIR, 'Abd Allah I ibn Qasim', '阿卜杜拉一世·伊本·卡西姆', 1009, 1030, CI, X, PR, 'Nizam al-Dawla', '尼扎姆·道莱'),
    (None, ALP, MON, EMIR, 'Muhammad I Yumn al-Dawla', '穆罕默德一世·尤姆恩·道莱', 1030, 1042, X, X, C, 'Tonegawa: 421–434H', '利根川钱币目录：伊历421—434年', TON),
    (None, ALP, MON, EMIR, 'Ahmad Izz al-Dawla', '艾哈迈德·伊兹·道莱', 1042, 1043, X, X, PR, 'a few months (Tonegawa)', '在位数月（利根川钱币目录）', TON),
    (None, ALP, MON, EMIR, 'Muhammad II', '穆罕默德二世', 1043, 1043, X, X, PR, '', ''),
    (None, ALP, MON, EMIR, 'Abd Allah II', '阿卜杜拉二世', 1043, 1106, X, CI, PR, 'the list: to c. 1106', '列表：至约1106年'),
    # --- Niebla
    (None, NIE, MON, EMIR, 'Abu l-Abbas Ahmad', '阿布·阿拔斯·艾哈迈德', 1023, 1041, X, CI, PR, 'the list: 1023/1024–1041/1042', '列表：1023/1024—1041/1042年'),
    (None, NIE, MON, EMIR, 'Muhammad Izz al-Dawla', '穆罕默德·伊兹·道莱', 1041, 1051, CI, CI, PR, 'the list: 1041/1042–1051/1052', '列表：1041/1042—1051/1052年'),
    (None, NIE, MON, EMIR, 'Abu Nasr Fath', '阿布·纳斯尔·法特赫', 1051, 1053, CI, X, PR, 'surrendered Niebla to al-Mu\'tadid', '以涅夫拉降于穆阿台迪德'),
    # --- Saltés and Huelva
    (None, HUE, MON, EMIR, 'Abd al-Aziz al-Bakri', '阿卜杜勒-阿齐兹·巴克里', 1012, 1051, CI, X, PR, 'Izz al-Dawla, "lord of Huelva and Saltés" (the list: 1012/1013–1051/1053)', '伊兹·道莱，“韦尔瓦与萨尔特斯之主”（列表：1012/1013—1051/1053年）'),
    # --- Santa Maria do Algarve
    (None, SMA, MON, EMIR, 'Sa\'id ibn Harun', '赛义德·伊本·哈伦', 1018, 1041, CI, CI, PR, 'probably a muwallad from Mérida (eswiki: from c. 1016)', '或为出自梅里达之穆瓦拉德（西班牙文维基：约1016年起）'),
    (None, SMA, MON, EMIR, 'Muhammad al-Mu\'tasim', '穆罕默德·穆阿台西姆', 1041, 1051, CI, X, PR, 'son of Sa\'id; lost the taifa to Seville', '赛义德之子；失泰法于塞维利亚'),
    # --- Silves
    (None, SIL, MON, EMIR, 'Isa I', '伊萨一世', 1027, 1040, X, CI, PR, 'the list: to 1040/1041', '列表：至1040/1041年'),
    (None, SIL, MON, EMIR, 'Muhammad I', '穆罕默德一世', 1040, 1048, CI, X, PR, '', ''),
    (None, SIL, MON, EMIR, 'Isa II al-Muzaffar', '伊萨二世·穆扎法尔', 1048, 1053, X, X, PR, '', ''),
    (None, SIL, MON, EMIR, 'Muhammad II al-Nasir', '穆罕默德二世·纳绥尔', 1053, 1058, X, X, PR, '', ''),
    (None, SIL, MON, EMIR, 'Isa III al-Muzaffar', '伊萨三世·穆扎法尔', 1058, 1063, X, X, C, 'lost Silves to al-Mu\'tadid (1063; DBE)', '失锡尔维什于穆阿台迪德（1063年；西班牙传记大辞典）', RAH_MUT),
    # --- Carmona
    (None, CAR, MON, EMIR, 'Abdallah ibn Ishaq al-Birzali', '阿卜杜拉·伊本·伊斯哈格·比尔扎利', 1013, 1023, CI, CI, PR, 'the list: 1013/1014–1023/1024', '列表：1013/1014—1023/1024年'),
    (None, CAR, MON, EMIR, 'Muhammad al-Birzali', '穆罕默德·比尔扎利', 1023, 1042, CI, CI, PR, '', ''),
    (None, CAR, MON, EMIR, 'Ishaq al-Birzali', '伊斯哈格·比尔扎利', 1042, 1052, CI, CI, PR, '', ''),
    (None, CAR, MON, EMIR, 'Al-Aziz al-Birzali', '阿齐兹·比尔扎利', 1052, 1067, CI, X, PR, 'lost Carmona to al-Mu\'tadid', '失卡莫纳于穆阿台迪德'),
    # --- Morón
    (None, MOR, MON, EMIR, 'Nuh al-Dammari', '努赫·达马里', 1013, 1041, CI, CI, PR, 'the list: 1013/1014–1041/1042 (Abu Tuziri before him)', '列表：1013/1014—1041/1042年（其前为阿布·图齐里）'),
    (None, MOR, MON, EMIR, 'Muhammad al-Dammari', '穆罕默德·达马里', 1041, 1057, CI, X, PR, 'one of the lords seized by al-Mu\'tadid (1053)', '为穆阿台迪德所擒诸领主之一（1053年）'),
    (None, MOR, MON, EMIR, 'Manad al-Dammari', '马纳德·达马里', 1057, 1066, X, X, PR, '', ''),
    # --- Arcos
    (None, ARC, MON, EMIR, 'Muhammad I al-Jazari', '穆罕默德一世·贾扎里', 1011, 1029, X, CI, PR, 'Imad al-Dawla (the list: 1011/1012–1029/1030)', '伊马德·道莱（列表：1011/1012—1029/1030年）'),
    (None, ARC, MON, EMIR, 'Abdun ibn Muhammad', '阿卜敦·伊本·穆罕默德', 1029, 1053, CI, X, PR, '', ''),
    (None, ARC, MON, EMIR, 'Muhammad II al-Qa\'im', '穆罕默德二世·卡伊姆', 1053, 1068, X, X, PR, 'lost Arcos to al-Mu\'tadid (1068/1069)', '失阿尔科斯于穆阿台迪德（1068/1069年）'),
    # --- Ronda
    (None, RON, MON, EMIR, 'Abu Nur Hilal', '阿布·努尔·希拉勒', 1039, 1053, CI, X, PR, 'seized at Seville by al-Mu\'tadid (1053)', '于塞维利亚为穆阿台迪德所擒（1053年）'),
    (None, RON, MON, EMIR, 'Badis ibn Hilal', '巴迪斯·伊本·希拉勒', 1053, 1058, X, X, PR, 'usurped in his father\'s absence; executed on his return', '趁其父不在篡位；其父归后被处死'),
    (None, RON, MON, EMIR, 'Abu Nur Hilal', '阿布·努尔·希拉勒', 1058, 1058, X, X, PR, 'restored, died the same year', '复位，同年卒'),
    (None, RON, MON, EMIR, 'Abu Nasr Fatuh', '阿布·纳斯尔·法图赫', 1058, 1065, X, X, PR, 'killed by al-Mu\'tadid\'s men; Ronda annexed', '为穆阿台迪德之人所杀；龙达被吞并')]
LEGR = {r['ruler_id'] for p_ in LEG for r in d.rulers(p_)}
assert len(LEGR) == 65, len(LEGR)
USED, N_ADD, N_SET = set(), 0, 0
for row in ROWS:
    rid, pol, role, title, en, zh, s, e, sp, ep, cert, cen, czh = row[:13]
    src = SRCR[pol] + (';' + row[13] if len(row) > 13 and row[13] not in SRCR[pol].split(';') else '')
    rng, rng_zh = yr(s, e, sp, ep), yr_zh(s, e, sp, ep)
    nen = f'enwiki "{LIST[pol]}": {rng}' + (f'; {cen}' if cen else '')
    nzh = f'英文维基“{LIST_ZH[pol]}”：{rng_zh}' + (f'；{czh}' if czh else '')
    f = dict(role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
             is_acting='false', certainty=cert, note_en=nen, note_zh=nzh)
    if rid:
        assert rid in LEGR and rid not in USED, rid
        assert next(r for r in d.t['rulers'] if r['ruler_id'] == rid)['polity_id'] == pol, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid); N_SET += 1
    else:
        d.add_ruler(pol, source=src, **f); N_ADD += 1
assert USED == LEGR, sorted(LEGR - USED)

# ------------------------------------------------------------------ 4. attributes (§7): the legacy undated rows replaced by dated rows
for p_ in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == p_]:
        d.delete_attribute(p_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
ETH = {'ar': ('eth.arab', C), 'be': ('eth.berber', C), 'sl': ('eth.slavic_peoples', DI), 'hr': ('eth.hispano_roman', PR)}
ETN = {'ar': ('An Arab ruling house', '阿拉伯统治家族'), 'be': ('A Berber ruling house (no single Berber people coded)', '柏柏尔统治家族（不另分具体柏柏尔民族）'),
       'sl': ('Saqaliba, freedmen of the Amirid household of European, largely Slavic, origin', '萨卡利巴，阿米尔家族之释奴，出自欧洲，多为斯拉夫人'),
       'hr': ('A muwallad house of Hispano-Roman descent', '西班牙—罗马血统之穆瓦拉德家族')}
GOV = {'gov.mon': ('Taifa emirate: a hereditary ruler with the title of hajib or emir, the coinage and the Friday prayer', '泰法埃米尔国：世袭统治者，称哈吉卜或埃米尔，铸币并主持主麻祈祷'),
       'gov.rep.oligarchic': ('Government by a council of notables under an elected head', '由选出之首领领导之显贵议会治理'),
       'gov.mon.dual': ('The caliph a figurehead, the Amirid hajibs holding power (D7 a)', '哈里发为虚位，阿米尔家族之哈吉卜掌权（D7 a）')}
def BASIC(pid_, s, e, ruling, cap, gov, src):
    """ruling = [(code, a, b)], cap = [(place, a, b, note_en, note_zh, cert)], gov = [(gov_id, a, b)]; first row of each attribute primary (V8)."""
    rng = list(zip(s, e)) if isinstance(s, (list, tuple)) else [(s, e)]
    for j, (a_, b_) in enumerate(rng):
        pr = T if j == 0 else F
        A(pid_, 'language', 'lang.classical_arabic', 'official', a_, b_, 'Classical Arabic, the language of the court, the chancery and the coins', '古典阿拉伯语，宫廷、文书与钱币之语言', primary=pr, src=src)
        A(pid_, 'language', 'lang.mozarabic', 'major', a_, b_, 'Andalusi Romance, spoken beside Andalusi Arabic', '安达卢斯罗曼语，与安达卢斯阿拉伯语并用', cert=PR, primary=F, src=src)
        A(pid_, 'religion', 'rel.sunni_islam', 'official', a_, b_, 'Sunni Islam of the Maliki school; Christian (Mozarab) and Jewish communities', '马立克学派逊尼派伊斯兰教；有基督徒（莫扎拉布人）与犹太社群', primary=pr, src=src)
    for i, (k, a, b) in enumerate(ruling):
        A(pid_, 'ethnic_group', ETH[k][0], 'ruling', a, b, ETN[k][0], ETN[k][1], cert=ETH[k][1], primary=T if i == 0 else F, src=src)
    for i, (g, a, b) in enumerate(gov):
        A(pid_, 'government_type', g, '', a, b, GOV[g][0], GOV[g][1], primary=T if i == 0 else F, src=src)
    for i, (pl, a, b, cen, czh, ce) in enumerate(cap):
        A(pid_, 'capital', pl, 'seat', a, b, cen, czh, cert=ce, primary=T if i == 0 else F, src=src)
M_ = 'gov.mon'
def one(pid_, s, e, k, pl, plen, plzh, src, gov=None):
    BASIC(pid_, s, e, [(k, s if not isinstance(s, list) else s[0], e if not isinstance(e, list) else e[-1])],
          [(pl, s if not isinstance(s, list) else s[0], e if not isinstance(e, list) else e[-1], plen, plzh, C)],
          gov or [(M_, s if not isinstance(s, list) else s[0], e if not isinstance(e, list) else e[-1])], src)
BASIC(COR, 756, 1031, [('ar', 756, 1031)], [('place.cordoba', 756, 1031, 'Córdoba; Madinat al-Zahra (from 936) and Madinat al-Zahira (from 979) as palace cities', '科尔多瓦；扎赫拉城（936年起）与扎希拉城（979年起）为宫城', C)],
      [(M_, 756, 976), ('gov.mon.dual', 976, 1009), (M_, 1009, 1031)], SRC[COR])
BASIC(BAD, 1009, 1094, [('sl', 1009, 1022), ('be', 1022, 1094)], [('place.batalyaws', 1009, 1094, 'Badajoz', '巴达霍斯', C)], [(M_, 1009, 1094)], SRC[BAD])
BASIC(DEN, 1010, 1076, [('sl', 1010, 1076)], [('place.denia', 1010, 1076, 'Dénia', '德尼亚', C)], [(M_, 1010, 1076)], SRC[DEN])
BASIC(VAL, [1010, 1075], [1065, 1086], [('sl', 1010, 1021), ('ar', 1021, 1065), ('ar', 1075, 1086)], [('place.valencia', 1010, 1065, 'Valencia', '巴伦西亚', C), ('place.valencia', 1075, 1086, 'Valencia', '巴伦西亚', C)],
      [(M_, 1010, 1065), (M_, 1075, 1086)], SRC[VAL])
BASIC(ALM, 1012, 1091, [('sl', 1012, 1038), ('ar', 1038, 1091)], [('place.almeria', 1012, 1091, 'Almería and its Alcazaba', '阿尔梅里亚及其阿尔卡萨巴', C)], [(M_, 1012, 1091)], SRC[ALM])
one(GRA, 1013, 1090, 'be', 'place.granada', 'Granada, the new seat moved from Madinat Ilbira', '格拉纳达，自埃尔维拉城迁来之新驻地', SRC[GRA])
one(ZAR, 1013, 1110, 'ar', 'place.zaragoza', 'Zaragoza; the Aljafería palace from al-Muqtadir', '萨拉戈萨；穆克塔迪尔起有阿尔哈费里亚宫', SRC[ZAR])
one(SEV, 1023, 1091, 'ar', 'place.seville', 'Seville', '塞维利亚', SRC[SEV])
BASIC(TOL, 1018, 1085, [('be', 1032, 1085)], [('place.toledo', 1018, 1085, 'Toledo', '托莱多', C)], [('gov.rep.oligarchic', 1018, 1032), (M_, 1032, 1085)], SRC[TOL])
one(MAJ, 1076, 1115, 'ar', 'place.palma', 'Madina Mayurqa (Palma)', '马尤尔卡城（帕尔马）', SRC[MAJ])
BASIC(MAL, [1026, 1073], [1056, 1090], [('ar', 1026, 1056), ('be', 1073, 1090)], [('place.malaga', 1026, 1056, 'Málaga', '马拉加', C), ('place.malaga', 1073, 1090, 'Málaga', '马拉加', C)],
      [(M_, 1026, 1056), (M_, 1073, 1090)], SRC_MAL)
one(ALG, 1035, 1055, 'ar', 'place.algeciras', 'Algeciras', '阿尔赫西拉斯', SRC_MAL)
one(CJA, 1031, 1070, 'ar', 'place.cordoba', 'Córdoba', '科尔多瓦', SRC_JAH, gov=[('gov.rep.oligarchic', 1031, 1070)])
one(MUR, 1065, 1078, 'ar', 'place.murcia', 'Murcia', '穆尔西亚', W)
BASIC(LER, [1046, 1082], [1079, 1102], [('ar', 1046, 1079), ('ar', 1082, 1102)], [('place.lleida', 1046, 1079, 'Lleida', '莱里达', C), ('place.lleida', 1082, 1102, 'Lleida (al-Mundhir also resided at Dénia and Tortosa)', '莱里达（蒙迪尔亦驻德尼亚与托尔托萨）', C)],
      [(M_, 1046, 1079), (M_, 1082, 1102)], SRC_LER)
one(TOR, 1010, 1060, 'sl', 'place.tortosa', 'Tortosa', '托尔托萨', W)
one(ALB, 1012, 1104, 'be', 'place.albarracin', 'Albarracín (Santa María)', '阿尔瓦拉辛（圣玛利亚）', SRC_ALB)
one(ALP, 1009, 1106, 'be', 'place.alpuente', 'Alpuente', '阿尔蓬特', SRC_ALP)
one(NIE, 1023, 1053, 'ar', 'place.niebla', 'Niebla', '涅夫拉', SRC_W)
one(HUE, 1012, 1051, 'ar', 'place.huelva', 'Huelva, with Saltés', '韦尔瓦，连同萨尔特斯', SRC_W)
one(SMA, 1018, 1051, 'hr', 'place.faro', 'Santa Maria (Faro)', '圣玛利亚（法鲁）', SRC_W)
one(SIL, 1027, 1063, 'ar', 'place.silves', 'Silves', '锡尔维什', SRC_W)
one(CAR, 1013, 1067, 'be', 'place.carmona', 'Carmona', '卡莫纳', SRC_W)
one(MOR, 1013, 1066, 'be', 'place.moron', 'Morón', '莫龙', SRC_W)
one(ARC, 1011, 1068, 'be', 'place.arcos', 'Arcos', '阿尔科斯', SRC_W)
one(RON, 1039, 1065, 'be', 'place.ronda', 'Ronda', '龙达', SRC_W)

# ------------------------------------------------------------------ 5. names, relations and unions
d.add_name(CJA, 'historiographic', 'Republic of Córdoba', '科尔多瓦共和国', start=1031, end=1070, source=SRC_JAH,
           note_en='Britannica: the notables "proclaimed Córdoba a republic"', note_zh='不列颠百科：显贵“宣布科尔多瓦为共和国”')
d.add_name(LER, 'alternative', 'Taifa of Lérida', '莱里达泰法（西班牙语名）', source=W, note_en='The Spanish form of the name, as in the enwiki article', note_zh='西班牙语名形式，见英文维基条目')
REL = [((CJA, COR, 'split_from'), 1031, C, SRC_JAH, 'The notables abolished the caliphate and set up the council of Córdoba (D2 a)', '显贵废除哈里发制，设科尔多瓦议会（D2 a）'),
       ((ALG, MAL, 'split_from'), 1035, PR, SRC_MAL, 'At Yahya al-Mu\'tali\'s death Algeciras went to the line of al-Qasim', '叶海亚·穆阿台利卒后阿尔赫西拉斯归卡西姆一支'),
       ((LER, ZAR, 'split_from'), 1046, C, SRC_LER, 'At al-Musta\'in I\'s death Lleida went to Yusuf al-Muzaffar (D4 a)', '穆斯塔因一世卒后莱里达归优素福·穆扎法尔（D4 a）')]
for p_ in (BAD, DEN, VAL, ALM, GRA, ZAR, SEV, TOL, TOR, ALB, ALP, NIE, HUE, SMA, SIL, CAR, MOR, ARC, MAL):
    s_ = int(d.spans(p_)[0]['start'])
    REL.append(((p_, COR, 'split_from'), s_, PR, W, 'Arose in the breakup of the caliphate (the Fitna, 1009–1031)', '于哈里发国瓦解（内乱，1009—1031年）中兴起'))
for p_, y in ((NIE, 1053), (HUE, 1051), (SMA, 1051), (SIL, 1063), (CAR, 1067), (MOR, 1066), (ARC, 1068), (RON, 1065), (ALG, 1055), (CJA, 1070), (MUR, 1078)):
    REL.append(((p_, SEV, 'merged_into'), y, PR, SRC_W, 'Annexed by Seville', '为塞维利亚所吞并'))
REL += [((TOR, ZAR, 'merged_into'), 1060, PR, W + ';' + GEC_HUD, 'Annexed by al-Muqtadir', '为穆克塔迪尔所吞并'),
        ((DEN, ZAR, 'merged_into'), 1076, C, W + ';' + GEC_HUD, 'Taken by al-Muqtadir', '为穆克塔迪尔所取'),
        ((TOL, CAST, 'merged_into'), 1085, C, W, 'Al-Qadir handed Toledo to Alfonso VI', '卡迪尔以托莱多交与阿方索六世')]
for p_, y in ((GRA, 1090), (MAL, 1090), (SEV, 1091), (ALM, 1091), (BAD, 1094), (LER, 1102), (ALB, 1104), (ALP, 1106), (ZAR, 1110), (MAJ, 1115)):
    REL.append(((p_, ALMOR, 'merged_into'), y, C if p_ in (GRA, SEV, BAD, ZAR) else PR, W, 'Conquered by the Almoravids', '为穆拉比特王朝所征服'))
for args, y, ce, src, nen, nzh in REL:
    d.add_relation(*args, start=str(y), certainty=ce, source=src, note_en=nen, note_zh=nzh)
UN = []
for name_en, name_zh, members, src, nen, nzh in [
        ('Valencia and Almería (Abd al-Aziz)', '巴伦西亚与阿尔梅里亚（阿卜杜勒-阿齐兹）', [(VAL, 1038, 1041), (ALM, 1038, 1041)], W,
         'After Zuhayr\'s death (1038) Abd al-Aziz of Valencia held Almería, governed for him by his brother-in-law Ma\'n ibn Sumadih, until Ma\'n ruled it on his own (1041) (D6 a).',
         '祖海尔卒（1038年）后巴伦西亚之阿卜杜勒-阿齐兹领阿尔梅里亚，由其内兄马恩·伊本·苏马迪赫代治，至马恩自主统治（1041年）（D6 a）。'),
        ('Tortosa and Valencia (Labib)', '托尔托萨与巴伦西亚（拉比卜）', [(TOR, 1017, 1021), (VAL, 1017, 1021)], W,
         'The people of Valencia chose Labib, lord of Tortosa, as ruler (1017); Mujahid of Dénia held the south of the kingdom, and the Amirid Abd al-Aziz took Valencia about 1021.',
         '巴伦西亚民众择托尔托萨领主拉比卜为统治者（1017年）；德尼亚之穆贾希德据其南部，约1021年阿米尔家族之阿卜杜勒-阿齐兹取巴伦西亚。')]:
    UN.append(d.add_union(name_en, name_zh, members, source=src, note_en=nen, note_zh=nzh))

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
ALL = LEG + tuple(NEW)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def CL(name, yrs):
    return (f'Cliopatria "{name}" {yrs}', f'Cliopatria“{name}”{yrs}年')
def MG(a, ay, name, yrs, p, py, pen='the taifa', pzh='该泰法'):
    en, zh = CL(name, yrs)
    return M(a, ay, en, zh, p, py, pen, pzh, **G)
MEAS = {
  COR: [MG(434.6, 775, 'Emirate of Córdoba', '772–777', 4, 775, 'al-Andalus under the emirs', '埃米尔治下之安达卢斯'),
        MG(412.4, 850, 'Emirate of Córdoba', '825–869', 5, 850, 'al-Andalus', '安达卢斯'),
        MG(408.4, 915, 'Emirate of Córdoba', '911–921', 5, 915, 'al-Andalus, the revolts being subdued', '诸叛渐平之安达卢斯'),
        MG(358.9, 950, 'Caliphate of Córdoba', '947–960', 6, 950, 'al-Andalus at the height of the caliphate', '哈里发国鼎盛时之安达卢斯'),
        MG(564.7, 1000, 'Caliphate of Córdoba', '990–1009, with the protectorate in the Maghreb', 7, 1000, 'al-Andalus with the Maghreb protectorate', '安达卢斯连同马格里布保护地'),
        MG(34.9, 1020, 'Caliphate of Córdoba', '1018–1027, the caliphs\' remaining domain', 0.4, 1020, 'Córdoba and its countryside', '科尔多瓦及其周边')],
  BAD: [MG(104.5, 1012, 'Taifa of Badajoz', '1010–1014', 0.5, 1012), MG(100.7, 1050, 'Taifa of Badajoz', '1040–1055', 0.5, 1050), MG(65.4, 1080, 'Taifa of Badajoz', '1072–1093', 0.35, 1080, 'after the losses to León', '失地于莱昂之后')],
  DEN: [MG(48.1, 1030, 'Taifa of Dénia', '1015–1039, with the Balearics and the south of Valencia', 0.25, 1030), MG(21.0, 1055, 'Taifa of Dénia', '1040–1065', 0.15, 1055)],
  VAL: [MG(11.9, 1015, 'Taifa of Valencia', '1010–1039', 0.12, 1015), MG(18.2, 1050, 'Taifa of Valencia', '1046–1065', 0.18, 1050), MG(11.9, 1085, 'Taifa of Valencia', '1085–1093', 0.15, 1085)],
  ALM: [MG(14.8, 1020, 'Taifa of Almería', '1015–1033', 0.12, 1020), MG(20.9, 1038, 'Taifa of Almería', '1034–1039', 0.15, 1038), MG(14.8, 1060, 'Taifa of Almería', '1046–1084', 0.2, 1060, 'the port city and its coast', '港城及其沿岸')],
  GRA: [MG(20.9, 1030, 'Taifa of Granada', '1015–1065', 0.25, 1030), MG(24.6, 1068, 'Taifa of Granada', '1066–1071, with Málaga', 0.3, 1068), MG(23.7, 1080, 'Taifa of Granada', '1072–1084; the layer still draws Málaga', 0.25, 1080)],
  ZAR: [MG(38.9, 1020, 'Taifa of Zaragoza', '1018–1027', 0.4, 1020), MG(36.5, 1050, 'Taifa of Zaragoza', '1046–1065', 0.45, 1050), MG(31.4, 1090, 'Taifa of Zaragoza', '1085–1098', 0.4, 1090)],
  SEV: [MG(11.5, 1035, 'Taifa of Seville', '1028–1055', 0.2, 1035), MG(26.1, 1060, 'Taifa of Seville', '1056–1065', 0.35, 1060), MG(62.3, 1080, 'Taifa of Seville', '1072–1084', 0.8, 1080, 'with Córdoba and the western taifas', '连同科尔多瓦与西部诸泰法')],
  TOL: [MG(77.3, 1025, 'Taifa of Toledo', '1015–1033; the layer draws the Dhunnunid lands', 0.4, 1025), MG(77.5, 1050, 'Taifa of Toledo', '1046–1065', 0.45, 1050),
        M(75, 1080, 'the Middle March after the loss of Valencia and Córdoba; Cliopatria 1072–1084 (90.3) still draws Valencia', '失巴伦西亚与科尔多瓦后之中边区；Cliopatria 1072—1084年（90.3）仍绘巴伦西亚', 0.4, 1080, 'the taifa', '该泰法')],
  MAJ: [M(5, 1090, 'the Balearic Islands; no Cliopatria layer', '巴利阿里群岛；无Cliopatria图层', 0.05, 1090, 'the islands', '诸岛')],
  MAL: [M(6, 1040, 'the cora of Málaga; Cliopatria draws no Málaga layer', '马拉加郡；Cliopatria无马拉加图层', 0.15, 1040, 'Málaga and its cora', '马拉加及其郡'),
        M(5, 1080, 'the cora of Málaga', '马拉加郡', 0.12, 1080, 'Málaga and its cora', '马拉加及其郡')],
  ALG: [MG(6.0, 1045, 'Taifa of Algeciras', '1040–1065', 0.05, 1045)],
  CJA: [MG(9.8, 1050, 'Caliphate of Córdoba', '1034–1065, the city\'s territory drawn under the caliphate\'s name', 0.15, 1050, 'the city and its countryside', '城市及其周边')],
  MUR: [MG(6.3, 1070, 'Taifa of Murcia', '1066–1084', 0.08, 1070)],
  LER: [M(6, 1060, 'the cora of Lleida; Cliopatria draws no Lleida layer', '莱里达郡；Cliopatria无莱里达图层', 0.06, 1060, 'the taifa', '该泰法'),
        M(30, 1085, 'Lleida (about 6) with Tortosa (Cliopatria 1085–1098: 10.0) and Dénia (20.7)', '莱里达（约6）连同托尔托萨（Cliopatria 1085—1098年：10.0）与德尼亚（20.7）', 0.25, 1085, 'the three coras', '三郡')],
  TOR: [MG(8.0, 1035, 'Taifa of Tortosa', '1028–1039', 0.05, 1035)],
  ALB: [MG(8.8, 1050, 'Taifa of Albarracín', '1046–1065', 0.03, 1050)],
  ALP: [MG(2.8, 1040, 'Taifa of Alpuente', '1015–1065', 0.015, 1040)],
  NIE: [MG(1.4, 1040, 'Taifa of Niebla', '1028–1055', 0.02, 1040)],
  HUE: [MG(4.4, 1040, 'Taifa of Saltés and Huelva', '1028–1055', 0.02, 1040)],
  SMA: [MG(2.3, 1030, 'Taifa of Santa Maria do Algarve', '1018–1045', 0.02, 1030)],
  SIL: [MG(6.2, 1045, 'Taifa of Silves', '1040–1055', 0.03, 1045)],
  CAR: [MG(11.3, 1040, 'Taifa of Carmona', '1028–1065', 0.05, 1040)],
  MOR: [MG(1.3, 1035, 'Taifa of Morón', '1015–1055', 0.01, 1035)],
  ARC: [MG(4.9, 1050, 'Taifa of Arcos', '1040–1065', 0.03, 1050)],
  RON: [MG(1.1, 1045, 'Taifa of Ronda', '1040–1055', 0.01, 1045)]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
OURS = set()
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
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, divisions, main wars and acts; existing events linked
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
PH_, ST_, EN_ = 'phase', 'start', 'end'
FITNA_STARTS = [(p_, 'party', ST_) for p_ in (BAD, DEN, VAL, ALM, GRA, ZAR, SEV, TOL, TOR, ALB, ALP, NIE, HUE, SMA, SIL, CAR, MOR, ARC)]
EVS = [
    ('Abd al-Rahman I takes Córdoba', '阿卜杜勒-拉赫曼一世取科尔多瓦', 'evt.independence', 756, 756, [(COR, 'party', ST_)],
     'The Umayyad prince Abd al-Rahman, escaped from the Abbasid massacre of his family, defeated the governor Yusuf al-Fihri at Musara and was proclaimed emir at Córdoba (May 756).',
     '逃脱阿拔斯王朝屠戮其家族之倭马亚王子阿卜杜勒-拉赫曼于穆萨拉击败总督优素福·菲赫里，于科尔多瓦被拥立为埃米尔（756年5月）。', {'wikidata': 'Q1076004', 'certainty': C}),
    ('Revolt of the Suburb', '郊区之叛', 'evt.revolt', 818, 818, [(COR, 'party', '')],
     'The people of the suburb of Shaqunda rose against al-Hakam I, who crushed them, razed the suburb and exiled its inhabitants to Fez and Alexandria (818).',
     '沙昆达郊区居民反抗哈卡姆一世，遭镇压，郊区被夷平，居民被流放至非斯与亚历山大（818年）。', {}),
    ('Revolt of Umar ibn Hafsun', '欧麦尔·伊本·哈夫逊之叛', 'evt.revolt', 880, 928, [(COR, 'party', PH_)],
     'The muwallad Umar ibn Hafsun held Bobastro and much of the south against the emirs from about 880; with the other muwallad and Arab revolts it reduced the emirate to the region of Córdoba until Abd al-Rahman III subdued it (928).',
     '穆瓦拉德欧麦尔·伊本·哈夫逊约880年起据博瓦斯特罗及南部大片地区抗拒埃米尔；与其他穆瓦拉德及阿拉伯叛乱使埃米尔国仅余科尔多瓦一带，至阿卜杜勒-拉赫曼三世平之（928年）。', {'start_precision': CI, 'certainty': PR}),
    ('Proclamation of the Caliphate of Córdoba', '宣布科尔多瓦哈里发国', 'evt.reform', 929, 929, [(COR, 'party', PH_)],
     'Abd al-Rahman III took the title of caliph and the name al-Nasir li-Din Allah (16 January 929), against the Fatimid claim in the Maghreb.',
     '阿卜杜勒-拉赫曼三世取哈里发称号与“纳绥尔”之名（929年1月16日），以对抗法蒂玛王朝于马格里布之主张。', {}),
    ('Almanzor becomes hajib', '曼苏尔任哈吉卜', 'evt.coup', 978, 981, [(COR, 'party', '')],
     'Almanzor displaced the hajib al-Mushafi (978) and, after breaking with the general Ghalib (981), ruled the caliphate in Hisham II\'s name (D7 a).',
     '曼苏尔取代哈吉卜穆斯哈菲（978年），与将军加利卜决裂（981年）后以希沙姆二世之名统治哈里发国（D7 a）。', {'source': W + ';' + BR_MAN}),
    ('Fitna of al-Andalus', '安达卢斯内乱', 'evt.civil_war', 1009, 1031, [(COR, 'party', PH_)] + FITNA_STARTS + [(MAL, 'party', ST_), (CJA, 'party', ST_)],
     'The civil war that followed Muhammad II\'s coup against Sanchuelo (1009): Umayyad and Hammudid claimants, the Berber and Slav armies and the Catalans fought over Córdoba, and the governors and lords of the provinces made themselves independent, until the caliphate was abolished (1031).',
     '穆罕默德二世发动政变推翻桑丘埃洛（1009年）后之内战：倭马亚与哈穆德家族之诸主张者、柏柏尔与斯拉夫军及加泰罗尼亚人争夺科尔多瓦，诸省总督与领主纷纷自立，至哈里发制废除（1031年）。', {'wikidata': 'Q1415479'}),
    ('Siege of Córdoba (1009–1013)', '科尔多瓦之围（1009—1013年）', 'evt.siege', 1010, 1013, [(COR, 'affected', ''), (GRA, 'party', '')],
     'Sulayman and the Berbers, with Zawi ibn Ziri, besieged Córdoba from 1010 and took and sacked it (May 1013); Hisham II was killed.',
     '苏莱曼与柏柏尔人连同扎维·伊本·齐里自1010年起围科尔多瓦，1013年5月攻陷并劫掠之；希沙姆二世被杀。', {}),
    ('Mujahid\'s invasion of Sardinia', '穆贾希德入侵撒丁岛', 'evt.invasion', 1015, 1016, [(DEN, 'party', '')],
     'Mujahid of Dénia, master of the Balearics, landed in Sardinia and held a camp there for a year until the fleets of Pisa and Genoa drove him out (1016); his son Ali was captured.',
     '德尼亚之穆贾希德取巴利阿里群岛后登陆撒丁岛，驻营一年，至比萨与热那亚舰队逐之（1016年）；其子阿里被俘。', {}),
    ('Abolition of the Caliphate of Córdoba', '废除科尔多瓦哈里发国', 'evt.coup', 1031, 1031, [(COR, 'party', EN_), (CJA, 'party', ST_)],
     'The notables of Córdoba deposed Hisham III and abolished the caliphate (1031); their council under Jahwar governed the city.',
     '科尔多瓦显贵废希沙姆三世并废除哈里发制（1031年）；贾瓦尔领导之议会治理该城。', {'source': W + ';' + BR_JAH}),
    ('Division of Yahya al-Mu\'tali\'s realm', '叶海亚·穆阿台利领地之分割', 'evt.partition', 1035, 1035, [(MAL, 'party', ''), (ALG, 'party', ST_)],
     'At Yahya al-Mu\'tali\'s death (1035) his brother Idris I kept Málaga and the caliphal title and his cousin Muhammad ibn al-Qasim took Algeciras.',
     '叶海亚·穆阿台利卒（1035年），其弟伊德里斯一世保马拉加与哈里发称号，其堂兄弟穆罕默德·伊本·卡西姆取阿尔赫西拉斯。', {'certainty': PR}),
    ('Battle of Écija', '埃西哈之役', 'evt.battle', 1039, 1039, [(SEV, 'party', ''), (MAL, 'party', ''), (GRA, 'party', ''), (CAR, 'party', '')],
     'The Hammudids of Málaga with Granada, Almería and Carmona defeated the army of Seville near Écija (1039); Seville\'s heir Ismail was killed.',
     '马拉加之哈穆德家族联合格拉纳达、阿尔梅里亚与卡莫纳于埃西哈附近击败塞维利亚军（1039年）；塞维利亚之继承人伊斯梅尔战死。', {'certainty': PR}),
    ('Division of al-Musta\'in I\'s realm', '穆斯塔因一世领地之分割', 'evt.partition', 1046, 1046, [(ZAR, 'party', ''), (LER, 'party', ST_)],
     'At Sulayman al-Musta\'in\'s death (1046) his five sons shared his lands: Zaragoza to al-Muqtadir, Lleida to Yusuf, Huesca, Tudela and Calatayud to the others; al-Muqtadir dispossessed all but Yusuf.',
     '苏莱曼·穆斯塔因卒（1046年），其五子分其领地：萨拉戈萨归穆克塔迪尔，莱里达归优素福，韦斯卡、图德拉与卡拉塔尤德归其余诸子；穆克塔迪尔夺尽诸弟之地，唯优素福除外。', {'source': W + ';' + BR_HUD}),
    ('Al-Mu\'tadid\'s conquest of the western taifas', '穆阿台迪德征服西部诸泰法', 'evt.annexation', 1044, 1068,
     [(SEV, 'party', '')] + [(p_, 'affected', EN_) for p_ in (NIE, HUE, SMA, SIL, CAR, MOR, ARC, RON, ALG)],
     'Abbad al-Mu\'tadid of Seville annexed Mértola (1044), Huelva and Santa Maria (1051), Niebla (1053), Algeciras (1055), Silves (1063), Ronda (1065), Morón (1066), Carmona (1067) and Arcos (1068); in 1053 he smothered the Berber lords of Arcos, Morón and Ronda in a bath-house.',
     '塞维利亚之阿巴德·穆阿台迪德先后吞并梅尔托拉（1044年）、韦尔瓦与圣玛利亚（1051年）、涅夫拉（1053年）、阿尔赫西拉斯（1055年）、锡尔维什（1063年）、龙达（1065年）、莫龙（1066年）、卡莫纳（1067年）与阿尔科斯（1068年）；1053年于浴室闷杀阿尔科斯、莫龙与龙达之柏柏尔领主。',
     {'source': W + ';' + BR_ABB + ';' + JUNTA}),
    ('Zirid conquest of Málaga', '齐里家族征服马拉加', 'evt.annexation', 1056, 1056, [(MAL, 'affected', ''), (GRA, 'party', '')],
     'Badis of Granada defeated the last Hammudid caliph Yahya III and annexed Málaga (1056; enwiki: 1057), installing his son and later his grandson Tamim as governors.',
     '格拉纳达之巴迪斯击败末代哈穆德家族哈里发叶海亚三世，吞并马拉加（1056年；英文维基：1057年），先后以其子与其孙塔米姆为总督。', {'source': W + ';' + RAH_BAD}),
    ('Zaragoza annexes Tortosa', '萨拉戈萨吞并托尔托萨', 'evt.annexation', 1060, 1060, [(TOR, 'affected', EN_), (ZAR, 'party', '')],
     'Al-Muqtadir of Zaragoza deposed Nabil and annexed Tortosa (1060; GEC 1059).', '萨拉戈萨之穆克塔迪尔废纳比勒，吞并托尔托萨（1060年；加泰罗尼亚大百科1059年）。', {'source': W + ';' + GEC_HUD, 'certainty': PR}),
    ('Toledo seizes Valencia', '托莱多夺取巴伦西亚', 'evt.annexation', 1065, 1065, [(VAL, 'affected', ''), (TOL, 'party', ''), (MUR, 'party', ST_)],
     'Called in by Abd al-Malik against Ferdinand I, al-Mamun of Toledo took Valencia and installed Abu Bakr ibn Abd al-Aziz as governor (1065); Murcia\'s governor Ibn Tahir ruled on his own.',
     '托莱多之马蒙应阿卜杜勒-马利克之召抵御费尔南多一世，反取巴伦西亚，以阿布·伯克尔·伊本·阿卜杜勒-阿齐兹为总督（1065年）；穆尔西亚总督伊本·塔希尔遂自主统治。', {}),
    ('Seville takes Córdoba', '塞维利亚取科尔多瓦', 'evt.annexation', 1070, 1070, [(CJA, 'affected', EN_), (SEV, 'party', ''), (TOL, 'party', '')],
     'Al-Mu\'tamid of Seville, called in against a Toledan siege, defeated the army of Toledo and took Córdoba, exiling Abd al-Malik ibn Jahwar to Saltés (1070).',
     '塞维利亚之穆阿台米德应召解托莱多之围，击败托莱多军后取科尔多瓦，流放阿卜杜勒-马利克·伊本·贾瓦尔至萨尔特斯（1070年）。', {'source': W + ';' + BR_JAH}),
    ('Death of Badis and the Zirid division', '巴迪斯之死与齐里家族分国', 'evt.partition', 1073, 1073, [(GRA, 'party', PH_), (MAL, 'party', ST_)],
     'At Badis\' death (1073) his grandsons divided the realm: Abdallah took Granada, Tamim kept Málaga (D3 a).', '巴迪斯卒（1073年），其二孙分其国：阿卜杜拉取格拉纳达，塔米姆保马拉加（D3 a）。', {}),
    ('Valencia\'s independence from Toledo', '巴伦西亚脱离托莱多独立', 'evt.independence', 1075, 1075, [(VAL, 'party', ST_), (TOL, 'affected', '')],
     'At al-Mamun\'s death (1075) his governor Abu Bakr ibn Abd al-Aziz declared Valencia independent.', '马蒙卒（1075年）时其总督阿布·伯克尔·伊本·阿卜杜勒-阿齐兹宣布巴伦西亚独立。', {}),
    ('Zaragoza takes Dénia', '萨拉戈萨取德尼亚', 'evt.annexation', 1076, 1076, [(DEN, 'affected', EN_), (ZAR, 'party', ''), (MAJ, 'party', ST_)],
     'Al-Muqtadir took Dénia from Ali Iqbal al-Dawla (1076); the Balearic governor al-Murtada ruled the islands on his own.', '穆克塔迪尔自阿里·伊克巴勒·道莱手中取德尼亚（1076年）；巴利阿里总督穆尔塔达遂自主统治诸岛。', {'source': W + ';' + GEC_HUD}),
    ('Ibn Ammar takes Murcia', '伊本·阿马尔取穆尔西亚', 'evt.annexation', 1078, 1078, [(MUR, 'affected', EN_), (SEV, 'party', '')],
     'The poet-vizier Ibn Ammar took Murcia from Ibn Tahir for al-Mu\'tamid of Seville with Catalan help (1078), then tried to rule it himself.', '诗人维齐尔伊本·阿马尔借加泰罗尼亚之助为塞维利亚之穆阿台米德自伊本·塔希尔手中取穆尔西亚（1078年），继而图谋自立。', {'source': W + ';' + JUNTA}),
    ('Al-Muqtadir takes Lleida', '穆克塔迪尔取莱里达', 'evt.annexation', 1078, 1079, [(LER, 'affected', ''), (ZAR, 'party', '')],
     'After a civil war (1078–1079) al-Muqtadir took Lleida from his brother Yusuf al-Muzaffar and reunited his father\'s principality.', '经内战（1078—1079年），穆克塔迪尔自其弟优素福·穆扎法尔手中取莱里达，重新统一其父之公国。', {'certainty': PR}),
    ('Division of al-Muqtadir\'s realm', '穆克塔迪尔领地之分割', 'evt.partition', 1082, 1082, [(ZAR, 'party', PH_), (LER, 'party', ST_)],
     'At al-Muqtadir\'s death (about July 1082; GEC 1081) Zaragoza went to al-Mu\'taman and Lleida with Tortosa and Dénia to al-Mundhir (D4 a).', '穆克塔迪尔卒（约1082年7月；加泰罗尼亚大百科1081年），萨拉戈萨归穆阿塔明，莱里达连同托尔托萨与德尼亚归蒙迪尔（D4 a）。', {'source': W + ';' + GEC_HUD}),
    ('Battle of Almenar', '阿尔梅纳尔之役', 'evt.battle', 1082, 1082, [(LER, 'party', ''), (BCN, 'party', ''), (ZAR, 'party', '')],
     'El Cid, in al-Mu\'taman\'s service, defeated al-Mundhir of Lleida and Berenguer Ramon II of Barcelona at Almenar and took the count prisoner (1082).', '效力于穆阿塔明之熙德于阿尔梅纳尔击败莱里达之蒙迪尔与巴塞罗那之贝伦格尔·拉蒙二世，俘伯爵（1082年）。', {'certainty': PR}),
    ('Alfonso VI installs al-Qadir in Valencia', '阿方索六世扶立卡迪尔于巴伦西亚', 'evt.succession', 1086, 1086, [(VAL, 'affected', EN_), (CAST, 'party', '')],
     'After taking Toledo, Alfonso VI installed the deposed al-Qadir in Valencia with a Castilian garrison under Álvar Fáñez (1086), ending Abu Bakr\'s line (tested in B10b).', '取托莱多后，阿方索六世以阿尔瓦尔·法涅斯所率卡斯蒂利亚驻军扶立被废之卡迪尔于巴伦西亚（1086年），终结阿布·伯克尔一支（于B10b检验）。', {}),
    ('Almoravid conquest of the taifas', '穆拉比特王朝征服诸泰法', 'evt.invasion', 1090, 1094, [(ALMOR, 'party', '')] + [(p_, 'affected', EN_) for p_ in (GRA, MAL, SEV, ALM, BAD)],
     'After Sagrajas Yusuf ibn Tashfin returned to al-Andalus and, with the backing of the jurists, deposed the taifa kings: Abdallah of Granada and Tamim of Málaga (1090), al-Mu\'tamid of Seville and the sons of al-Mu\'tasim of Almería (1091), al-Mutawakkil of Badajoz (1094).',
     '萨格拉哈斯之战后优素福·伊本·塔什芬重返安达卢斯，在教法学家支持下废黜诸泰法国王：格拉纳达之阿卜杜拉与马拉加之塔米姆（1090年），塞维利亚之穆阿台米德与阿尔梅里亚之穆阿台西姆诸子（1091年），巴达霍斯之穆塔瓦基勒（1094年）。', {'source': W + ';' + BR_AFT}),
    ('Almoravid conquest of the eastern taifas', '穆拉比特王朝征服东部诸泰法', 'evt.invasion', 1102, 1110, [(ALMOR, 'party', '')] + [(p_, 'affected', EN_) for p_ in (LER, ALB, ALP, ZAR)],
     'The Almoravids took Lleida (1102), Albarracín (1104), Alpuente (1106) and finally Zaragoza (May 1110), the last first-period taifa on the mainland.', '穆拉比特王朝取莱里达（1102年）、阿尔瓦拉辛（1104年）、阿尔蓬特（1106年），终取萨拉戈萨（1110年5月），为大陆上最后之第一时期泰法。', {'source': W + ';' + RAH_HUD + ';' + TON})]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    kw = dict(kw); src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))
d.link_event('E04907', TOL, 'affected', EN_, source=W)
for p_ in (SEV, BAD, GRA, ALM, MAL):
    d.link_event('E04908', p_, 'party', '', source=W)
d.link_event('E04951', LER, 'affected', '', source=W)
d.link_event('E04954', MAJ, 'affected', EN_, source=W)
d.link_event('E04947', ZAR, 'party', '', source=W)
d.link_event('E04947', LER, 'affected', '', source=W)

# ------------------------------------------------------------------ 8. flags (§7c, strict): none attested for any of the 26 (see notes/scripts/s261_flag_check.py)

# ------------------------------------------------------------------ 9. administrations (W10): al-Andalus before 756 and under the Almoravids
AD = []
AD.append(d.add_administration(name_en='Al-Andalus under the Umayyad Caliphate (711–750)', name_zh='倭马亚哈里发国治下之安达卢斯（711—750年）', type='colony', start=711, end=750,
                               admin_polity_ids=UMAY, present_day_codes='ESP;PRT;FRA;AND', certainty=C, source=W,
                               note_en='The province conquered by Tariq ibn Ziyad and Musa ibn Nusayr (711–716), under governors appointed from Damascus or Kairouan at Córdoba, with Septimania (to 759) and the Berber revolt of 740–742, until the fall of the Umayyads in the east (750); the governor Yusuf al-Fihri then ruled without a recognised caliph until Abd al-Rahman I (756; P00316).',
                               note_zh='塔里克·伊本·齐亚德与穆萨·伊本·努赛尔所征服之行省（711—716年），驻科尔多瓦之总督由大马士革或凯鲁万任命，连同塞蒂马尼亚（至759年）与740—742年柏柏尔叛乱，至倭马亚王朝在东方覆亡（750年）；其后总督优素福·菲赫里在无公认哈里发下统治，至阿卜杜勒-拉赫曼一世（756年；P00316）。'))
AD.append(d.add_administration(name_en='Almoravid al-Andalus (1090–1145)', name_zh='穆拉比特王朝治下之安达卢斯（1090—1145年）', type='colony', start=1090, end=1145,
                               admin_polity_ids=ALMOR, present_day_codes='ESP;PRT', certainty=C, source=W,
                               note_en='The taifas conquered by the Almoravids (Granada and Málaga 1090 to Zaragoza 1110 and the Balearics 1116), governed by Almoravid princes and governors from Seville, Granada and Córdoba under the emir at Marrakesh, until the revolts of 1144–1145 that began the second taifa period (B10b).',
                               note_zh='穆拉比特王朝所征服之诸泰法（自1090年格拉纳达与马拉加至1110年萨拉戈萨及1116年巴利阿里群岛），由驻塞维利亚、格拉纳达与科尔多瓦之穆拉比特亲王与总督在马拉喀什埃米尔下治理，至1144—1145年诸叛开启第二泰法时期（B10b）。'))

# ------------------------------------------------------------------ 10. records (exclusions.csv; S250 C063)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Taifa of Mértola (1033–1044)', '梅尔托拉泰法（1033—1044年）', 1033, 1044, CI, '', 'i4', SEV, W + ';' + ES + ';' + JUNTA,
         'Tested (S261, screening C063, R3 a): a small taifa on the Guadiana from about 1033 until al-Mu\'tadid took it (1044; the Junta atlas); no ruler is named in the sources read (the enwiki list names only al-Mu\'tadid, the taifa list a "Tayfurid dynasty"), so its own succession cannot be shown (I4).',
         '已检验（S261，筛选C063，R3 a）：约1033年起瓜迪亚纳河畔之小泰法，至穆阿台迪德取之（1044年；安达卢西亚地图集）；所读资料未载其统治者之名（英文维基列表仅列穆阿台迪德，泰法列表称“泰富尔家族”），无法证明其自主继承（I4）。'),
        ('Taifa of Lisbon (1022–1025)', '里斯本泰法（1022—1025年）', 1022, 1025, '', CI, 'i4', BAD, W + ';' + ES,
         'Tested (S261, screening C063, R3 a): Sabur\'s sons Abd al-Aziz and Abd al-Malik held Lisbon against Ibn al-Aftas after their father\'s death (1022) until the city\'s elite negotiated its return to Badajoz, dated about 1025 by A. Rei (enwiki) or 1034 (eswiki); a rump of the Saburid succession whose span and rulers are uncertain (I4).',
         '已检验（S261，筛选C063，R3 a）：萨布尔卒（1022年）后其子阿卜杜勒-阿齐兹与阿卜杜勒-马利克据里斯本抗拒伊本·阿夫塔斯，至该城精英谈判归还巴达霍斯，雷伊定为约1025年（英文维基），或作1034年（西班牙文维基）；为萨布尔家族继承之残余，存续与统治者皆不确（I4）。'),
        ('Taifa of Lorca (1042–1091)', '洛尔卡泰法（1042—1091年）', 1042, 1091, CI, '', 'i4', VAL, W + ';' + ES,
         'Tested (S261, screening C063, R3 a): Lorca is said to have broken from Valencia (1042) under Ma\'n ibn Sumadih, while "almost all political power lay with the Banu Lubbun" (eswiki), and the taifa list dates it 1051–1091; no ruler list or event of its own is given in the sources read (I4).',
         '已检验（S261，筛选C063，R3 a）：据称洛尔卡于马恩·伊本·苏马迪赫治下脱离巴伦西亚（1042年），而“几乎全部政治权力在卢布恩家族”（西班牙文维基），泰法列表定为1051—1091年；所读资料无其统治者名单或自身事件（I4）。'),
        ('Taifa of Molina (to 1100)', '莫利纳泰法（至1100年）', 1080, 1100, CI, '', 'i4', ZAR, W + ';' + ES,
         'Tested (S261, screening C063, R3 a): a lordship of Molina under Ibn Galbun (the Abengalbón of the Cantar de mio Cid) that "could have been" a taifa, its chronology diffuse and its independence relative, subordinate in turn to Zaragoza, Toledo and Castile (eswiki); one ruler known (I4).',
         '已检验（S261，筛选C063，R3 a）：伊本·加勒本（《熙德之歌》之阿本加尔翁）治下之莫利纳领地，“或曾为”泰法，年代模糊，独立性相对，先后从属萨拉戈萨、托莱多与卡斯蒂利亚（西班牙文维基）；仅知一位统治者（I4）。'),
        ('Hudid appanages of Huesca, Tudela and Calatayud (1046–c. 1066)', '胡德家族之韦斯卡、图德拉与卡拉塔尤德封地（1046—约1066年）', 1046, 1066, '', CI, 'i4', ZAR, W + ';' + BR_HUD,
         'Tested (S261, R3 a, D4 a): al-Musta\'in I\'s other sons held Huesca and Tudela (1046–1048) and Calatayud (to 1066/1067; the enwiki Zaragoza list) until al-Muqtadir took them; unlike Yusuf\'s Lleida no wars, coins or acts of their own are given in the sources read (I4).',
         '已检验（S261，R3 a，D4 a）：穆斯塔因一世之其余诸子据韦斯卡与图德拉（1046—1048年）及卡拉塔尤德（至1066/1067年；英文维基萨拉戈萨列表），至穆克塔迪尔取之；与优素福之莱里达不同，所读资料未载其自身之战事、钱币或行为（I4）。'),
        ('Murcia under Ibn Ammar and Ibn Rashiq (1078–1088)', '伊本·阿马尔与伊本·拉希克治下之穆尔西亚（1078—1088年）', 1078, 1088, '', '', 'defer', SEV, W + ';' + ES,
         'Tested (S261, screening C063): Seville\'s governors of Murcia, Ibn Ammar (1078–1080) and Ibn Rashiq, who rebelled and held the city against al-Mu\'tamid until Yusuf ibn Tashfin removed him at the siege of Aledo (1088); the years of de facto independence and the sources are not enough to test I1 (defer; with the later taifas of Murcia in B10b).',
         '已检验（S261，筛选C063）：塞维利亚之穆尔西亚总督伊本·阿马尔（1078—1080年）与伊本·拉希克，后者反叛，据该城抗拒穆阿台米德，至优素福·伊本·塔什芬于阿莱多之围时除之（1088年）；事实独立之年代与资料不足以检验I1（暂缓；与其后诸穆尔西亚泰法一并于B10b）。')]:
    XS.append(d.add_exclusion(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren, reason_zh=rzh))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-22)
CW = [(COR, 'Emirate of Córdoba', 'same', 'Q1337854', 'Snapshots 757–935 (406.1 to 445.1 thousand km²)', '快照757—935年（40.61万至44.51万平方公里）'),
      (COR, 'Caliphate of Córdoba', 'same', 'Q171740', 'Snapshots 936–1071 (date_check: 1034–1071 draw the Jahwarid Córdoba, P02149, after the caliphate ended in 1031; 980–1009 include the Maghreb protectorate)', '快照936—1071年（date_check：1034—1071年所绘为1031年哈里发国终止后之贾瓦尔家族科尔多瓦，P02149；980—1009年含马格里布保护地）'),
      (CJA, 'Caliphate of Córdoba', 'contains', 'Q171740', 'Snapshots 1034–1071 (9.8 thousand km²), the city state drawn under the caliphate\'s name (D2 a)', '快照1034—1071年（0.98万平方公里），以哈里发国之名所绘之城邦（D2 a）'),
      (BAD, 'Taifa of Badajoz', 'same', 'Q276841', 'Snapshots 1010–1093 (65.3 to 106.9); 1147–1151 is the second taifa (B10b)', '快照1010—1093年（6.53万至10.69万）；1147—1151年为第二次泰法（B10b）'),
      (DEN, 'Taifa of Dénia', 'same', 'Q252323', 'Snapshots 1010–1125 (date_check: continues past 1076, when Zaragoza took Dénia; 1147–1249 later taifas)', '快照1010—1125年（date_check：延至1076年萨拉戈萨取德尼亚之后；1147—1249年为后期泰法）'),
      (VAL, 'Taifa of Valencia', 'same', 'Q676811', 'Snapshots 1010–1098 (date_check: 1094–1098 is El Cid\'s Valencia, B10b; later layers the second and third taifas)', '快照1010—1098年（date_check：1094—1098年为熙德之巴伦西亚，B10b；后期图层为第二、三次泰法）'),
      (ALM, 'Taifa of Almería', 'same', 'Q2580032', 'Snapshots 1015–1093 (10.9 to 20.9); later layers B10b', '快照1015—1093年（1.09万至2.09万）；后期图层属B10b'),
      (GRA, 'Taifa of Granada', 'same', 'Q205708', 'Snapshots 1015–1093 (date_check: continues to 1093, the polity ends 1090)', '快照1015—1093年（date_check：延至1093年，本政权止于1090年）'),
      (ZAR, 'Taifa of Zaragoza', 'same', 'Q33061', 'Snapshots 1015–1110 (1.7 to 38.9)', '快照1015—1110年（0.17万至3.89万）'),
      (SEV, 'Taifa of Seville', 'same', 'Q276951', 'Snapshots 1028–1093 (date_check: no layer 1023–1027)', '快照1028—1093年（date_check：1023—1027年无图层）'),
      (TOL, 'Taifa of Toledo', 'same', 'Q13534654', 'Snapshots 1010–1093 (date_check: 1010–1017 before the polity, 1085–1093 after it)', '快照1010—1093年（date_check：1010—1017年早于本政权，1085—1093年晚于本政权）'),
      (ALG, 'Taifa of Algeciras', 'same', 'Q1183407', 'Snapshots 1028–1065 (date_check: 1028–1034 Algeciras under Málaga, 1056–1065 under Seville; 1085–1168 later layers)', '快照1028—1065年（date_check：1028—1034年为马拉加治下之阿尔赫西拉斯，1056—1065年属塞维利亚；1085—1168年为后期图层）'),
      (MUR, 'Taifa of Murcia', 'same', 'Q921067', 'Snapshots 1015–1084 (date_check: 1015–1033 Murcia under Almería; 1079–1084 under Seville; later layers B10b)', '快照1015—1084年（date_check：1015—1033年为阿尔梅里亚治下之穆尔西亚；1079—1084年属塞维利亚；后期图层属B10b）'),
      (TOR, 'Taifa of Tortosa', 'same', 'Q605930', 'Snapshots 1010–1065 (date_check: continues past 1060, when Zaragoza took Tortosa)', '快照1010—1065年（date_check：延至1060年萨拉戈萨取托尔托萨之后）'),
      (LER, 'Taifa of Tortosa', 'contains', 'Q605930', 'Snapshots 1085–1110 (5.7 to 10.0), Tortosa held by al-Mundhir and Sulayman (D4 a)', '快照1085—1110年（0.57万至1.00万），蒙迪尔与苏莱曼所领之托尔托萨（D4 a）'),
      (ALB, 'Taifa of Albarracín', 'same', 'Q2060937', 'Snapshots 1015–1110 (date_check: continues to 1110, the polity ends 1104)', '快照1015—1110年（date_check：延至1110年，本政权止于1104年）'),
      (ALP, 'Taifa of Alpuente', 'same', 'Q2670895', 'Snapshots 1010–1110', '快照1010—1110年'),
      (NIE, 'Taifa of Niebla', 'same', 'Q2668600', 'Snapshots 1015–1055 (later layers B10b)', '快照1015—1055年（后期图层属B10b）'),
      (HUE, 'Taifa of Saltés and Huelva', 'same', 'Q2081763', 'Snapshots 1015–1055 (date_check: continues past 1051)', '快照1015—1055年（date_check：延至1051年之后）'),
      (SMA, 'Taifa of Santa Maria do Algarve', 'same', 'Q2077765', 'Snapshots 1018–1055 (date_check: continues past 1051)', '快照1018—1055年（date_check：延至1051年之后）'),
      (SIL, 'Taifa of Silves', 'same', 'Q1994569', 'Snapshots 1040–1065 (date_check: no layer 1027–1039; later layers B10b)', '快照1040—1065年（date_check：1027—1039年无图层；后期图层属B10b）'),
      (CAR, 'Taifa of Carmona', 'same', 'Q2668584', 'Snapshots 1015–1071 (date_check: continues past 1067)', '快照1015—1071年（date_check：延至1067年之后）'),
      (MOR, 'Taifa of Morón', 'same', 'Q2666791', 'Snapshots 1015–1065', '快照1015—1065年'),
      (ARC, 'Taifa of Arcos', 'same', 'Q2390604', 'Snapshots 1015–1071 (date_check: continues past 1068)', '快照1015—1071年（date_check：延至1068年之后）'),
      (RON, 'Taifa of Ronda', 'same', 'Q2524715', 'Snapshots 1040–1065', '快照1040—1065年')]
for pid_, name, rel, q, nen, nzh in CW:
    d.set_crosswalk(pid_, name, relation=rel, wikidata=q, note_en=nen, note_zh=nzh, source=CLIO)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Western Qin (no. 6: C C C C C C, a typical small state); Kamakura shogunate 1221–1274 (no. 5: C B B C B C);
# Kingdom of Benin 1440–1600 (no. 18: B B B B B B); Republic of Venice 1205–1508 (no. 21: A B A B A B).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LTD = ('C', 'Limited evidence; a typical small state of its age assumed (G5).', '证据有限；按同期典型小国评定（G5）。')
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
AT = g('B', 'Andalusi irrigation, crafts and coinage.', '安达卢斯之灌溉、工艺与铸币。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
SMALLW = g('C', 'Local wars of a small taifa.', '小泰法之地方战事。')
HE = g('C', 'A hereditary emirate with a small court.', '有小型宫廷之世袭埃米尔国。')
AGR = g('C', 'Irrigated farming and a market town.', '灌溉农业与集镇。')
TRIB = g('C', 'Paid tribute to stronger neighbours.', '向强邻纳贡。')
COEX = g('C', 'Muslims, Mozarabs and Jews under dhimma rules.', '穆斯林、莫扎拉布人与犹太人依顺民之制共处。')
RT = {
  COR: [CC(g('B', 'The Guadalquivir valley\'s farming and Córdoba\'s growth.', '瓜达尔基维尔河谷农业与科尔多瓦之兴起。'), g('B', 'Revolts subdued; Charlemagne repulsed at Zaragoza.', '平定诸叛；于萨拉戈萨击退查理曼。'),
           g('B', 'The Great Mosque of Córdoba begun.', '始建科尔多瓦大清真寺。'), AT, g('C', 'An emirate built on the Syrian army and clients.', '依恃叙利亚军与附从之埃米尔国。'), g('C', 'Arab factions and Berber resentment.', '阿拉伯派系与柏柏尔人之不满。')),
        CC(g('B', 'New crops, irrigation and trade.', '新作物、灌溉与贸易。'), g('C', 'Vikings repulsed but muwallad revolts unchecked.', '击退维京人，然未能遏制穆瓦拉德叛乱。'), g('B', 'Ziryab and Abd al-Rahman II\'s court.', '齐尔亚卜与阿卜杜勒-拉赫曼二世之宫廷。'), AT,
           g('C', 'A bureaucracy weakened by the revolts after 880.', '880年后为诸叛所削弱之官僚体系。'), g('D', 'Revolts and the martyrs of Córdoba.', '诸叛与科尔多瓦殉道者。')),
        CC(g('B', 'Revenues restored as the provinces returned.', '诸省收复后财政恢复。'), g('B', 'The revolts crushed; Valdejunquera (920).', '平定诸叛；巴尔德洪克拉之战（920年）。'), OC, AT, g('B', 'Central authority restored province by province.', '逐省恢复中央权威。'), ORD),
        CC(g('A', 'Córdoba among the largest cities of Europe; the gold dinar and long-distance trade.', '科尔多瓦为欧洲最大城市之一；金第纳尔与远程贸易。'), g('B', 'Protector of the northern kings; defeated at Simancas (939).', '北方诸王之宗主；败于西曼卡斯（939年）。'),
           g('A', 'Madinat al-Zahra and al-Hakam II\'s library.', '扎赫拉城与哈卡姆二世之藏书。'), g('B', 'Irrigation, paper and astronomy.', '灌溉、造纸与天文学。'), g('B', 'A centralised caliphal administration.', '中央集权之哈里发行政。'), g('B', 'Wide prosperity and coexistence.', '普遍繁荣与共处。')),
        CC(g('B', 'Prosperity sustained by war booty.', '依战利品维持之繁荣。'), g('A', 'Some fifty campaigns; Barcelona and Santiago sacked.', '出征约五十次；劫掠巴塞罗那与圣地亚哥。'), g('B', 'Madinat al-Zahira; the mosque enlarged.', '扎希拉城；扩建清真寺。'), AT,
           g('C', 'Power usurped by the hajibs.', '权力为哈吉卜所篡。'), g('C', 'Berber troops alienating the Cordobans.', '柏柏尔军引起科尔多瓦人不满。')),
        CC(g('D', 'Córdoba sacked; trade disrupted.', '科尔多瓦遭劫；贸易中断。'), g('D', 'Civil war between rival armies.', '敌对军队间之内战。'), OC, NT, g('D', 'Caliphs made and unmade by armies.', '哈里发由军队废立。'), g('D', 'Massacres and the flight of scholars.', '屠杀与学者出逃。'))],
  BAD: [CC(AGR, SMALLW, OC, NT, HE, LTD),
        CC(g('C', 'The Guadiana and Tagus lands.', '瓜迪亚纳河与塔古斯河之地。'), g('C', 'Wars with Seville; lands lost to León.', '与塞维利亚交战；失地于莱昂。'), g('B', 'Al-Muzaffar\'s anthology and court.', '穆扎法尔之文集与宫廷。'), NT, HE, COEX),
        CC(g('C', 'Burdened by parias to Alfonso VI.', '为向阿方索六世纳贡所累。'), g('C', 'Toledo briefly held; Sagrajas fought nearby.', '短暂据托莱多；萨格拉哈斯之战发生于附近。'), g('B', 'A court of poets under al-Mutawakkil.', '穆塔瓦基勒之诗人宫廷。'), NT,
           g('D', 'A succession war and heavy exactions.', '继承战争与苛重征敛。'), ORD)],
  DEN: [CC(g('B', 'A trading and corsair fleet.', '商业与海盗船队。'), g('B', 'The Balearics taken; Sardinia invaded.', '取巴利阿里群岛；入侵撒丁岛。'), g('B', 'Mujahid\'s patronage of scholars.', '穆贾希德资助学者。'), NT, HE, COEX),
        CC(g('B', 'A large commercial fleet.', '大型商船队。'), SMALLW, OC, NT, HE, g('C', 'A Jewish community in high office.', '犹太社群身居高位。'))],
  VAL: [CC(AGR, SMALLW, OC, g('C', 'The irrigation of the huerta.', '平原之灌溉。'), g('C', 'Freedmen ruling by consent of the city.', '释奴经城市同意而统治。'), LTD),
        CC(g('B', 'The irrigated huerta and the port.', '灌溉平原与港口。'), SMALLW, OC, g('B', 'The huerta\'s water courts and canals.', '平原之水法庭与渠道。'), g('C', 'Forty years of stable rule.', '四十年稳定统治。'), ORD),
        CC(AGR, TRIB, OC, NT, g('D', 'Between Toledo, Zaragoza and Castile.', '周旋于托莱多、萨拉戈萨与卡斯蒂利亚之间。'), ORD)],
  ALM: [CC(g('B', 'The port and the textile looms.', '港口与纺织机。'), g('C', 'Córdoba occupied (1035); Zuhayr killed.', '占科尔多瓦（1035年）；祖海尔战死。'), OC, g('B', 'Silk weaving and the Alcazaba.', '丝织与阿尔卡萨巴。'), HE, ORD),
        CC(g('B', 'The port and the textile looms.', '港口与纺织机。'), SMALLW, OC, NT, g('C', 'Ruled from Valencia through a governor.', '由巴伦西亚经总督统治。'), ORD),
        CC(g('B', 'The main port of al-Andalus; silk and textiles.', '安达卢斯之主要港口；丝绸与纺织。'), SMALLW, g('B', 'Al-Mu\'tasim\'s court of poets.', '穆阿台西姆之诗人宫廷。'), g('B', 'Silk looms and water works.', '丝织机与水利工程。'), HE, ORD)],
  GRA: [CC(AGR, g('C', 'Abd al-Rahman IV defeated (1018).', '击败阿卜杜勒-拉赫曼四世（1018年）。'), OC, NT, g('C', 'Provinces raising a Berber jund.', '诸省征集柏柏尔军团。'), ORD),
        CC(g('B', 'The richest taifa (enwiki).', '最富之泰法（英文维基）。'), g('B', 'Écija and the conquest of Málaga.', '埃西哈之役与征服马拉加。'), g('B', 'Samuel ibn Naghrela\'s Hebrew poetry.', '撒母耳·伊本·纳格雷拉之希伯来诗歌。'), NT,
           g('C', 'Jewish viziers under a Berber king.', '柏柏尔国王下之犹太维齐尔。'), g('D', 'The massacre of the Jews of Granada (1066).', '格拉纳达犹太人遭屠杀（1066年）。')),
        CC(TRIB, g('C', 'Wars with Málaga and Seville.', '与马拉加及塞维利亚交战。'), g('B', 'Abdallah\'s memoirs, the Tibyan.', '阿卜杜拉之回忆录《提比彦》。'), NT, HE, ORD)],
  ZAR: [CC(AGR, SMALLW, OC, NT, g('C', 'Frontier governors become hereditary rulers.', '边疆总督成为世袭统治者。'), ORD),
        CC(g('B', 'Parias paid but a rich Ebro valley.', '虽纳贡然埃布罗河谷富庶。'), g('B', 'Barbastro retaken; Tortosa, Dénia and Lleida annexed.', '收复巴尔瓦斯特罗；并托尔托萨、德尼亚与莱里达。'), g('B', 'The Aljafería palace.', '阿尔哈费里亚宫。'), NT, HE, COEX),
        CC(TRIB, g('C', 'El Cid\'s service, then losses to Aragon.', '熙德效力，后失地于阿拉贡。'), OC, g('B', 'Al-Mu\'taman\'s geometry, the Istikmal.', '穆阿塔明之几何学著作《完善》。'), HE, ORD)],
  SEV: [CC(AGR, SMALLW, OC, NT, g('C', 'A qadi\'s government behind a false caliph.', '假哈里发掩护下之卡迪政府。'), ORD),
        CC(g('B', 'The lower Guadalquivir and new lands.', '瓜达尔基维尔河下游与新得之地。'), g('B', 'Annexed nine neighbouring taifas.', '兼并九个邻近泰法。'), OC, NT, g('C', 'Ruthless consolidation.', '残酷之整合。'), ORD),
        CC(g('B', 'The largest taifa; lusterware workshops.', '最大之泰法；虹彩陶工坊。'), g('C', 'Córdoba and Murcia taken; tribute to Castile.', '取科尔多瓦与穆尔西亚；向卡斯蒂利亚纳贡。'), g('B', '"The kingdom of poetry" (Said al-Andalusi).', '“诗歌之国”（赛义德·安达卢西）。'), NT, HE, ORD)],
  TOL: [CC(AGR, LTD, OC, NT, g('C', 'Notables ruling the city.', '显贵治理城市。'), LTD),
        CC(g('B', 'The Middle March and its markets.', '中边区及其市场。'), g('B', 'Valencia and Córdoba annexed.', '并巴伦西亚与科尔多瓦。'), g('B', 'Al-Mamun\'s court and Said al-Andalusi.', '马蒙之宫廷与赛义德·安达卢西。'), g('B', 'Al-Zarqali\'s astrolabe and Toledan Tables.', '扎尔卡利之星盘与托莱多天文表。'), HE, COEX),
        CC(TRIB, g('D', 'Expelled, then dependent on Castile.', '被逐，后依赖卡斯蒂利亚。'), OC, NT, g('D', 'A client ruler losing his subjects\' support.', '失民心之附庸统治者。'), ORD)],
  MAJ: [CC(g('C', 'Corsairs and island farming.', '海盗与岛屿农业。'), g('C', 'Raids; Palma lost to the crusade.', '袭掠；帕尔马失于十字军。'), OC, NT, HE, LTD)],
  MAL: [CC(g('C', 'The port of Málaga.', '马拉加港。'), g('C', 'Wars with Seville; Écija won.', '与塞维利亚交战；胜于埃西哈。'), OC, NT, g('D', 'Usurpations and depositions.', '篡位与废立。'), ORD),
        CC(g('C', 'The port of Málaga.', '马拉加港。'), g('C', 'War with his brother of Granada.', '与其格拉纳达之兄交战。'), OC, NT, HE, ORD)],
  ALG: [CC(g('C', 'The port facing Ceuta.', '面对休达之港口。'), SMALLW, OC, NT, HE, LTD)],
  CJA: [CC(g('B', 'Córdoba\'s prosperity restored (Britannica).', '科尔多瓦恢复繁荣（不列颠百科）。'), g('D', 'Dependent on Seville; besieged by Toledo.', '依赖塞维利亚；遭托莱多围攻。'), g('B', 'Ibn Zaydun and the Cordoban scholars.', '伊本·宰敦与科尔多瓦学者。'), NT,
           g('B', 'A council of notables, unique among the taifas.', '显贵议会，诸泰法中独一无二。'), ORD)],
  MUR: [CC(AGR, LTD, g('C', 'Ibn Tahir a noted man of letters.', '伊本·塔希尔为著名文士。'), NT, HE, LTD)],
  LER: [CC(AGR, g('C', 'Wars with his brother; Barbastro lost.', '与其兄交战；失巴尔瓦斯特罗。'), OC, NT, HE, LTD),
        CC(TRIB, g('D', 'Defeated at Almenar; lands lost to Aragon.', '败于阿尔梅纳尔；失地于阿拉贡。'), OC, NT, g('D', 'A minor under quarrelling regents.', '诸摄政争权下之幼主。'), ORD)],
  TOR: [CC(g('C', 'The Ebro port and shipyards.', '埃布罗河港口与船坞。'), SMALLW, OC, NT, HE, LTD)],
  ALB: [CC(g('C', 'Mountain herding.', '山地畜牧。'), SMALLW, OC, NT, HE, LTD)],
  ALP: [CC(g('C', 'Mountain farming.', '山地农业。'), SMALLW, OC, NT, HE, LTD)],
  NIE: [CC(AGR, SMALLW, OC, NT, HE, LTD)],
  HUE: [CC(g('C', 'Fishing and the island port of Saltés.', '渔业与萨尔特斯岛港。'), SMALLW, g('C', 'The family of the geographer al-Bakri.', '地理学家巴克里之家族。'), NT, HE, LTD)],
  SMA: [CC(g('C', 'A coastal town.', '沿海城镇。'), SMALLW, OC, NT, HE, LTD)],
  SIL: [CC(AGR, SMALLW, OC, NT, HE, LTD)],
  CAR: [CC(AGR, g('C', 'Wars with Seville; Écija (1039).', '与塞维利亚交战；埃西哈之役（1039年）。'), OC, NT, HE, LTD)],
  MOR: [CC(AGR, SMALLW, OC, NT, HE, LTD)],
  ARC: [CC(AGR, SMALLW, OC, NT, HE, LTD)],
  RON: [CC(g('C', 'Mountain farming.', '山地农业。'), SMALLW, OC, NT, g('D', 'A son\'s usurpation and his execution.', '其子篡位并被处死。'), LTD)]}
SRC_R = dict(SRCR)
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
        rate(sid, gr, SRC_R[pid_])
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| unions', UN, '| administrations', AD)
