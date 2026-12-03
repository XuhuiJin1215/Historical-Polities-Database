"""S262 — S3-G11-B10b: al-Andalus 1086–1492 — the second and third taifas, the Banu Ghaniya, Menorca and the Emirate of Granada (standards v1.58;
S250 screening R3 a, batch plan B10b).
Treats the Emirate of Granada (P00580) and the Banu Ghaniya of the Balearics (P01421), re-tests Zaragoza's rump at Rueda (P00453, B10a) and
tests singly (R3 a: F1 not reached; I1–I5, V1–V3) the candidates of the screening's C071 and C073 and the record X1078: El Cid's Valencia
(added), Ibn Rashiq's Murcia (added), al-Qadir's and Ibn Jahhaf's Valencia (recorded); the second taifas (1144–1172): Valencia and Murcia under
Ibn Iyad and Ibn Mardanish, Ibn Qasi's Mértola, Ibn Hamdin's Córdoba, the Bitrujid Niebla, Ibn Hassun's Málaga, Guadix and Baza (added), the
rest recorded; the third taifas (1228–1287): Ibn Hud's Murcia, Zayyan's Valencia, Ibn Mahfuz's Niebla and Menorca (added), the rest recorded.
Every legacy ruler row checked against the enwiki lists with Britannica, Bosworth (New Islamic Dynasties), the Diccionario Biográfico Español
and the specialist literature named in the sources; re-phasing, dated attributes, codes, per-phase measures, events, the flag check (none
attested), relations, administrations (Almohad al-Andalus, Valencia under al-Qadir, the Castilian protectorate of Murcia), records, crosswalk
(Cliopatria v0.21, cloned 2026-11-22) and ratings (rubric v2.1).
PROPOSED 2026-11-22 (S262). Report notes/sessions/2026-11-22-S262-G11-B10b.md. Template: changes/S261_G11_B10a.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 El Cid's Valencia (1094–1102): 'a' a polity (the Lordship of Valencia): Rodrigo Díaz ruled the conquered city in his own right with his own
     army, Jimena succeeded him | 'b' recorded i1 (a Castilian exile's conquest held nominally for Alfonso VI).
  D2 Zaragoza's rump at Rueda de Jalón (1110–1131): 'a' the same polity, its span extended to 1131 with a phase at Rueda (the capital lost, the
     territory held, §3.3a; DBE: king of the taifa of Zaragoza "en Rueda de Jalón, 1110–1130") | 'b' Zaragoza ends 1110, Rueda recorded i5_v3.
  D3 Ibn Rashiq's Murcia (1081–1088, X1078): 'a' a polity (Seville's governor ruled Murcia on his own and allied with Castile at Aledo) |
     'b' recorded i4.
  D4 The second-period taifas with a named ruler of their own for about a year or more (Ibn Qasi's Mértola, Ibn Hamdin's Córdoba, the Bitrujid
     Niebla, Ibn Hassun's Málaga, Guadix and Baza): 'a' added | 'b' recorded i4 (only Valencia–Murcia added).
  D5 Ibn Hud's Murcia after the Treaty of Alcaraz (1243): 'a' ends 1243 (a Castilian protectorate with garrisons and half the revenues: I2 T1/T2),
     nominal end 1266 | 'b' continues to 1264 with a vassal phase 1243–1264 (Ph2 d).
  D6 The Banu Ghaniya 1185–1187: 'a' a dependency gap (the Almohads retook the islands and their amirs held them under Almohad suzerainty) |
     'b' one span with a dependency phase 1185–1187 (Ph2 d).
  D7 Valencia and Murcia 1145–1172: 'a' one polity (Ibn Iyad's Valencia and Murcia, held by his lieutenant Ibn Mardanish from 1147) | 'b' two
     polities (Valencia 1145–1147; Ibn Mardanish's Murcia 1147–1172).

Run from the repo root:  python changes/S262_G11_B10b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S262')
DATE = '2026-11-22'
W = 'enwiki'
ES = 'eswiki'
SE = 'reg.south_europe'
CLIO = 'cliopatria'
GRA, BGH, ZAR = 'P00580', 'P01421', 'P00453'
VAL1, MUR1, SEV, MAJ, MAL1, NIE1, COR1 = 'P00448', 'P02150', 'P00461', 'P00456', 'P02147', 'P02155', 'P02149'
CAST, LEON, ALMOR, ALMOH, CASTC, ARAC, MAJK, MARI, PORT = 'P00486', 'P00304', 'P00478', 'P00513', 'P00579', 'P00539', 'P00605', 'P00587', 'P00528'
TAG = ('S3-G11-B10b (S262): ', 'S3-G11-B10b（S262）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
EMIR, SULT, CALIPH = 'title.emir', 'title.sultan', 'title.caliph'
MON, RIV, EFF = 'monarch', 'rival_claimant', 'effective_ruler'
X, CI, FL = 'exact', 'circa', 'floruit'

# ------------------------------------------------------------------ sources (2026-11-22)
S = dict(
    BR_NAS=('britannica_nasrid', 'Encyclopaedia Britannica, "Granada (historical kingdom, Spain)", "Naṣrid dynasty" and "Muḥammad I" (britannica.com; read through search extracts, S262)', 'https://www.britannica.com/topic/Nasrid-dynasty',
            'Granada founded by Muḥammad I (ruled 1232–73), founder of the Naṣrid dynasty; in 1246 he secured the recognition of Ferdinand III in return for a vassalage which, though often ignored, remained in force until 1492; Yūsuf I (1333–54) defeated at the Salado (1340).'),
    BOS=('bosworth_ghaniya', 'C. E. Bosworth, The New Islamic Dynasties (Edinburgh 2004), no. 6 "The Banū Ghāniya" (read through a search extract of the text, S262)', 'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/7.php',
         'The Balearic Islands: 520/1126 Muḥammad b. ʿAlī, governor for the Almoravids; 550/1155 ʿAbdallāh b. Muḥammad; 550/1155 Isḥāq b. Muḥammad; 579/1183 Muḥammad b. Isḥāq, under Almohad suzerainty; 580/1184 ʿAlī b. Isḥāq; 583–600/1187–1203 ʿAbdallāh b. Isḥāq; 600/1203 Almohad occupation.'),
    BR_MAR=('britannica_mardanish', 'Encyclopaedia Britannica, "Mohammed ben Mardanish" and "Valencia" (britannica.com; read through search extracts, S262)', 'https://britannica.com/biography/Mohammed-ben-Mardanish',
            'Among the second taifas those under Ibn Mardanīsh (1147–72), master with Christian help of Valencia, Murcia and Jaén, stood out; the Valencian Ibn Mardanish seized control of both kingdoms in 1147.'),
    EI3=('ei3_mardanish', 'Encyclopaedia of Islam, THREE, "Ibn Mardanīsh" (Brill; read through a catalogue extract, S262); with Robert Burns\'s companion study The Wolf King (abstract, Project MUSE) and the Murcia exhibition "Rey Lobo" (2019)', 'https://muse.jhu.edu/book/99869',
         'Ibn Mardanīsh ruled an amirate covering the Valencian and Murcian Sharq al-Andalus between 542/1147 and 567/1172; he fought the Almohads and served as vassal to the Castilians; the exhibition: he made the old province of Tudmīr an independent state 1147–1172 with Murcia as its capital.'),
    BR_IHUD=('britannica_ibn_hud', 'Encyclopaedia Britannica, "Muḥammad ibn Hūd" (britannica.com; read through a search extract, S262)', 'https://britannica.com/biography/Muhammad-ibn-Hud',
             'Muḥammad ibn Hūd (1228–38) emphasized resistance against the Christians who, led by Ferdinand III, were occupying the Guadalquivir valley; Muḥammad I ibn al-Aḥmar took a different course.'),
    RAH_RAS=('rah_dbe_rashid', 'Real Academia de la Historia, Diccionario Biográfico Español, "ʿAbd al-Wāḥid al-Rašīd" (dbe.rah.es; read through a search extract, S262)', 'https://dbe.rah.es/biografias/27243/abd-al-wahid-al-rasid',
             'In 625/1228 the rebellion of Muḥammad b. Yūsuf b. Hūd began at al-Sujayrat in the Valle de Ricote near Murcia; after Ibn Hūd\'s death at Almería in 635/1238 Ibn al-Aḥmar became the main Andalusi leader; Seville briefly returned to Almohad obedience in 1238.'),
    RAH_IMAD=('rah_dbe_imad', 'Real Academia de la Historia, Diccionario Biográfico Español, "ʿAbd al-Malik ʿImād al-Dawla" (dbe.rah.es; read through a search extract, S262)', 'https://dbe.rah.es/biografias/7472/abd-al-malik-imad-al-dawla',
              'Last king of the Banū Hūd in the taifa of Zaragoza: at Zaragoza from January to June 1110, and at Rueda de Jalón 1110–1130; died at Rueda in Šaʿbān 524/July–August 1130.'),
    GSJ=('garcia_sanjuan_niebla', 'A. García Sanjuán, "La conquista de Niebla por Alfonso X", Historia. Instituciones. Documentos (Universidad de Huelva repository; read through a search extract, S262), citing F. Roldán Castro, "Ibn Maḥfūẓ en Niebla (siglo VII/XIII)", Anaquel de Estudios Árabes 4 (1993)', 'https://ariasmontano.uhu.es/bitstreams/08112acc-9c1b-454a-b96a-f6d31fa04061/download',
         'The conquest of Niebla in 660 H/1262 by Alfonso X (1252–1284), with Roldán Castro\'s study of Ibn Maḥfūẓ\'s kingdom at Niebla.'),
    TMH=('tmh_capdepera', 'E. Böhme and R. Friedrich, "1231: The Muslims of Menorca Submit to the Crown of Aragon in the Treaty of Capdepera", Transmediterranean History 8.1 (2026), doi:10.18148/tmh/2026.8.1.80; with the chronology in core.ac.uk 13313787 (read through search extracts, S262)', 'https://doi.org/10.18148/tmh/2026.8.1.80',
         'In June 1231 the Muslims of Menorca submitted without a fight to the authority of the Crown of Aragon (treaty of 17 June 1231): they granted James I lordship, an annual tribute and not to shelter his enemies, kept their autonomy and their trade with the Islamic lands ("submission but not occupation"); Alfonso III denounced the protectorate and occupied Menorca in January 1287.'),
    ULIS=('ulisboa_mertola', 'University of Lisbon repository, master\'s dissertation on the Gharb al-Andalus in the 1140s (repositorio.ulisboa.pt, 10451/1776; read through a search extract, S262), with J. Dreher, "L\'imamat d\'Ibn Qasi à Mértola (automne 1144–été 1145)", MIDEO 18 (1988), by title', 'https://repositorio.ulisboa.pt/jspui/bitstream/10451/1776/1/22811_ulfl076023_tm.pdf',
          'In August 1144 Aḥmad b. Qasī sent a detachment under Ibn al-Qabila to Mértola; the garrison was massacred and Ibn Qasī proclaimed independence, starting a cascade of revolts (the "third fitna"); Dreher dates his imamate at Mértola autumn 1144 to summer 1145.'),
    BOSCH=('bosch_banu_simak', 'J. Bosch Vilá, "Los Banū Simāk de Málaga y Granada: una familia de cadíes", MEAH (digibug.ugr.es; read through a search extract, S262)', 'https://digibug.ugr.es/bitstream/handle/10481/33592/Bosch.62.pdf',
           'The Banū Ḥassūn, i.e. the Banū Simāk al-ʿĀmilī, cadis of Málaga and Granada in the transition between the Almoravids and the Almohads.'),
    DIGI=('digitum_murcia', '"Textos árabes acerca del reino de Murcia entre 1243 y 1275. Aspectos jurídicos y políticos" (Universidad de Murcia, digitum.um.es; read through a search extract, S262)', 'https://digitum.um.es/digitum/handle/10201/27887',
          'Ibn al-Abbār (d. 1260) is the first Arabic author to mention the capitulation of Murcia of 1243; the Murcians rose against the Christians in 662/1264 and besieged them in the alcázar ("the rebellion of the alcázar").'),
    HUICI=('huici_aledo', 'A. Huici Miranda, "El sitio de Aledo" (digibug.ugr.es; read through a search extract, S262)', 'https://digibug.ugr.es/bitstream/handle/10481/44730/A_Huici.54.pdf',
           'The Arab authors (Rawḍ al-qirṭās, al-Ḥulal al-mawšiyya, Wafayāt al-aʿyān, Kitāb al-iktifāʾ) agree in placing the Almoravid campaign of Aledo in 1088.'),
    GUI=('guichard_taifas', 'P. Guichard, Les musulmans de Valence et la Reconquête, ch. 7 "Les taifas face à Alphonse VI de Castille" (Presses universitaires du Midi, books.openedition.org; read through a search extract, S262)', 'https://books.openedition.org/pul/18945',
         'Al-Muʿtamid\'s friend and vizier Ibn ʿAmmār tried a little later (1077–1078) to make himself independent at Murcia after its conquest.'),
    BR_CID=('britannica_cid', 'Encyclopaedia Britannica, "El Cid" and "Battle of Valencia"; Columbia Encyclopedia, "Cid" (encyclopedia.com) (read through search extracts, S262)', 'https://www.britannica.com/biography/El-Cid-Castilian-military-leader/Conquest-of-Valencia',
            'El Cid took control of Valencia on 15 June 1094 and ruled it until his death (10 July 1099); his widow ruled it until the Almoravids occupied the city on 5 May 1102; Columbia: captured in the name of Alfonso VI but governed as an autonomous territory.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
BR_HUD = 'britannica_hudid'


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
d.add_term('titles', id='title.rais', en='Ra\'is', zh='赖伊斯', note_en='Arabic ra\'īs, "head": the title of the Hakamid rulers of Menorca (1234–1287) and of urban leaders of the taifa periods; kept untranslated (A.4)',
           note_zh='阿拉伯语ra\'īs，意为“首领”：梅诺卡哈卡姆家族统治者（1234—1287年）及泰法时期城市首领之称号；不意译（A.4）', gender='m', source=W)
d.add_term('titles', id='title.qadi', en='Qadi', zh='卡迪', note_en='A judge of Islamic law who headed a community or city (Menorca 1231–1234)', note_zh='主持社群或城市之伊斯兰教法法官（梅诺卡1231—1234年）', gender='m', source=W)
for id_, en, zh, nen, nzh, men, mzh, cc, lat, lon, q in [
        ('place.mertola', 'Mértola', '梅尔托拉', 'Mārtula on the Guadiana, seat of Ibn Qasi\'s imamate', '瓜迪亚纳河畔之马尔图拉，伊本·卡西伊玛目政权之驻地', 'Mértola', '梅尔托拉', 'PRT', '37.64027778', '-7.66111111', 'Q551056'),
        ('place.guadix', 'Guadix', '瓜迪克斯', 'Wādī Āš, seat of Ibn Malhan', '瓦迪阿什，伊本·马勒罕之驻地', 'Guadix', '瓜迪克斯', 'ESP', '37.3006', '-3.135', 'Q244324'),
        ('place.ciutadella', 'Ciutadella de Menorca', '休达德拉', 'Madīnat Manūrqa, seat of the ra\'is of Menorca; hand point, the API gives no coordinates', '梅诺卡城，梅诺卡赖伊斯之驻地；坐标为手工定点', 'Ciutadella de Menorca', '休达德拉', 'ESP', '40.0011', '3.8414', 'Q899884'),
        ('place.rueda_jalon', 'Rueda de Jalón', '哈隆河畔鲁埃达', 'Rūṭa, the fortress where the last Hudids of Zaragoza held out (1110–1131)', '鲁塔，萨拉戈萨末代胡德家族坚守之要塞（1110—1131年）', 'Rueda de Jalón', '哈隆河畔鲁埃达', 'ESP', '41.63333333', '-1.28333333', 'Q931379'),
        ('place.arjona', 'Arjona', '阿尔霍纳', 'Arjūna, where Muhammad I rose and was proclaimed (1232)', '阿尔朱纳，穆罕默德一世起事并被拥立之地（1232年）', 'Arjona', '阿尔霍纳', 'ESP', '37.935', '-4.05694444', 'Q1354411')]:
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc, lat=g_(lat), lon=g_(lon), wikidata=q, source=W)

ADD_TIER = ' Evidence tier A (I4 v1.24): first contemporary record '
ADD_TIER_ZH = '证据等级A（I4 v1.24）：最早同时代记载为'
R3 = ('S250 R3 a: the taifas are tested singly (F1 not reached); ', 'S250 R3 a：诸泰法逐一检验（未达F1）；')
TIER12 = (ADD_TIER + 'the 12th century (the rulers\' coins and treaties, the chronicles of Ibn Sahib al-Sala and Ibn Idhari).', ADD_TIER_ZH + '12世纪（统治者之钱币与条约，伊本·萨希卜·萨拉与伊本·伊扎里之编年史）。')
TIER13 = (ADD_TIER + 'the 13th century (treaties, charters and the chronicles of Ibn al-Abbar, Ibn Idhari and James I).', ADD_TIER_ZH + '13世纪（条约、特许状与伊本·阿巴尔、伊本·伊扎里及海梅一世之编年史）。')
TIER11 = (ADD_TIER + 'the 11th century (Abdallah ibn Buluggin\'s memoirs and the Historia Roderici).', ADD_TIER_ZH + '11世纪（阿卜杜拉·伊本·布卢金之回忆录与《罗德里戈传》）。')

# ------------------------------------------------------------------ 1. legacy polities and spans
d.set_polity(GRA, source=W + ';' + BR_NAS, enwiki='Emirate of Granada', wikidata='Q238445', present_day_codes='ESP')
d.set_polity(BGH, source=W + ';' + BOS, enwiki='Banu Ghaniya', wikidata='Q2895891', present_day_codes='ESP', founder_en='Muhammad ibn Ali ibn Ghaniya', founder_zh='穆罕默德·伊本·阿里·伊本·加尼亚')
d.set_span(GRA, 1, start=1232, end=1492, start_precision=X, end_precision=X, certainty=C, source=W + ';' + BR_NAS,
           note_en=TAG[0] + R3[0] + 'The Nasrid emirate (sultanate) of Granada, from Muhammad ibn Yusuf ibn Nasr\'s rising at Arjona against Ibn Hud (16 July 1232), with '
           'Jaén and Guadix, Granada (1237/1238), Almería and Málaga (1238–1239). By the Treaty of Jaén (1246) Muhammad I surrendered Jaén and became '
           'Ferdinand III\'s vassal for a twenty-year truce, a vassalage "which, though often ignored, remained in force until the kingdom\'s disappearance" '
           '(Britannica): homage, tribute and service, with the Nasrids\' own succession, army, revenue and wars (Ph2 d, no failure under I5). Between '
           'Castile and the Marinids it fought the wars of the Strait until Río Salado (1340); the fifteenth century brought dynastic wars fed by Castile. '
           'Ends with the surrender of Granada to the Catholic Monarchs under the capitulations of November 1491 (2 January 1492). Ruled by one house '
           '(the line of Ismail I from 1314 through his mother, the same Nasrid house; R2 v1.11).',
           note_zh=TAG[1] + R3[1] + '格拉纳达之纳斯尔王朝埃米尔国（苏丹国），自穆罕默德·伊本·优素福·伊本·纳斯尔于阿尔霍纳起兵反伊本·胡德（1232年7月16日）起，兼有哈恩与瓜迪克斯，'
           '取格拉纳达（1237/1238年）、阿尔梅里亚与马拉加（1238—1239年）。依《哈恩条约》（1246年）穆罕默德一世交出哈恩、为费尔南多三世之藩属以换取二十年休战，此藩属关系“虽常被忽视，'
           '然存续至王国灭亡”（不列颠百科）：臣服、纳贡与效力，而纳斯尔家族保有自身之继承、军队、财政与战事（Ph2 d，依I5不构成不符）。周旋于卡斯蒂利亚与马林王朝之间，进行海峡之战至'
           '萨拉多河之役（1340年）；十五世纪有卡斯蒂利亚助长之王朝内战。依1491年11月之投降协定，格拉纳达降于天主教双王（1492年1月2日）而止。始终为同一家族统治（1314年起伊斯梅尔一世'
           '一支经其母承统，仍为纳斯尔家族；R2 v1.11）。')

# ------------------------------------------------------------------ 1a. Zaragoza's rump at Rueda (D2 a): span to 1131, a fourth phase
d.set_span(ZAR, 1, end=1131, end_precision=X, certainty=C, source=W + ';' + BR_HUD + ';' + 'gec_banu_hud' + ';' + RAH_IMAD,
           note_en='S3-G11-B10a (S261) and B10b (S262): S250 R3 a: the taifas are tested singly (F1 not reached); The taifa of Zaragoza, the Upper March, under the Arab '
           'Tujibids (c. 1013–1039) and, after Abd Allah ibn al-Hakam murdered al-Mundhir II (1039), the Banu Hud of Lleida, who took power from within '
           '(R2 v1.11). At al-Musta\'in I\'s death (1046) his sons shared his lands: Zaragoza went whole to al-Muqtadir, who dispossessed his brothers but not '
           'Yusuf of Lleida (D4 a); he took Tortosa (1060) and Dénia (1076) and regained Lleida (1079). At his death (1082) Zaragoza went to al-Mu\'taman and '
           'the eastern lands to al-Mundhir (Lleida). The Almoravids took Zaragoza (1110), but Abd al-Malik Imad al-Dawla held Rueda de Jalón and Borja '
           'with their hinterland as king of the taifa (DBE: "en Rueda de Jalón, 1110–1130"), allied with Alfonso I of Aragon: the capital lost, the '
           'territory held (§3.3a; S262 D2 a; under D2 b Zaragoza ends 1110). Ends when his son Ahmad Sayf al-Dawla (Zafadola) surrendered Rueda to Alfonso '
           'VII and became his vassal (1131; enwiki after García-Osuna).',
           note_zh='S3-G11-B10a（S261）与B10b（S262）：S250 R3 a：诸泰法逐一检验（未达F1）；萨拉戈萨泰法，即上边区，先由阿拉伯图吉布家族统治（约1013—1039年），阿卜杜拉·伊本·哈卡姆'
           '杀蒙迪尔二世（1039年）后由莱里达之胡德家族自内部夺权（R2 v1.11）。穆斯塔因一世卒（1046年）后诸子分其地：萨拉戈萨整体归穆克塔迪尔，其夺诸弟之地，唯莱里达之优素福除外（D4 a）；'
           '取托尔托萨（1060年）与德尼亚（1076年），复得莱里达（1079年）。其卒（1082年）后萨拉戈萨归穆阿塔明，东部之地归蒙迪尔（莱里达）。穆拉比特王朝取萨拉戈萨（1110年），然阿卜杜勒-'
           '马利克·伊马德·道莱以泰法国王身份据哈隆河畔鲁埃达与博尔哈及其腹地（西班牙传记大辞典：“于哈隆河畔鲁埃达，1110—1130年”），与阿拉贡之阿方索一世结盟：失首都而保领土'
           '（§3.3a；S262 D2 a；依D2 b则萨拉戈萨止于1110年）。其子艾哈迈德·赛夫·道莱（扎法多拉）以鲁埃达交与阿方索七世并为其藩属（1131年；英文维基据加西亚-奥苏纳）而止。')
d.set_phase('P00453-03', end='1110', source=W + ';' + RAH_IMAD, reason='the phase ends with the loss of Zaragoza; Rueda is a phase of its own (D2 a)')
PH = {}
PH[ZAR] = d.rephase(ZAR, [
    P(1013, 1039, 'The Tujibids', '图吉布家族',
      'From al-Mundhir I\'s rule (c. 1013): the Tujibid governors of the Upper March become independent, Yahya and al-Mundhir II, until al-Mundhir was murdered (1039).',
      '自蒙迪尔一世统治（约1013年）起：上边区之图吉布家族总督自立，叶海亚与蒙迪尔二世，至蒙迪尔遇害（1039年）止。'),
    P(1039, 1082, 'Al-Musta\'in I and al-Muqtadir', '穆斯塔因一世与穆克塔迪尔',
      'From the Banu Hud\'s seizure of Zaragoza (1039; Ph2 b): al-Musta\'in\'s division (1046) and al-Muqtadir\'s wars with his brothers, Barbastro (1064–1065), the Aljafería, Tortosa (1060), Dénia (1076) and Lleida (1079), until his death (1082).',
      '自胡德家族取萨拉戈萨（1039年；Ph2 b）起：穆斯塔因之分国（1046年）与穆克塔迪尔与诸弟之战，巴尔瓦斯特罗（1064—1065年），阿尔哈费里亚宫，托尔托萨（1060年）、德尼亚（1076年）与莱里达（1079年），至其卒（1082年）止。'),
    P(1082, 1110, 'Al-Mu\'taman and al-Musta\'in II', '穆阿塔明与穆斯塔因二世',
      'From the division of 1082 (Ph3: the eastern lands to Lleida): El Cid in al-Mu\'taman\'s service, the mathematician king, al-Musta\'in II against Aragon and the Almoravids, Huesca lost (1096), until the Almoravids took Zaragoza (1110).',
      '自1082年分国（Ph3：东部之地归莱里达）起：熙德效力于穆阿塔明，数学家国王，穆斯塔因二世抵御阿拉贡与穆拉比特王朝，失韦斯卡（1096年），至穆拉比特王朝取萨拉戈萨（1110年）止。'),
    P(1110, 1131, 'The Hudids at Rueda', '鲁埃达之胡德家族',
      'From the loss of Zaragoza to the Almoravids (1110; Ph3: capital and most of the territory lost): Imad al-Dawla at Rueda de Jalón and Borja as an ally of Alfonso I, Zaragoza\'s fall to Aragon (1118), until Zafadola gave Rueda to Alfonso VII (1131).',
      '自萨拉戈萨陷于穆拉比特王朝（1110年；Ph3：失首都与大部领土）起：伊马德·道莱以阿方索一世盟友身份据哈隆河畔鲁埃达与博尔哈，萨拉戈萨陷于阿拉贡（1118年），至扎法多拉以鲁埃达交与阿方索七世（1131年）止。')],
    source=W + ';' + RAH_IMAD)
for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == ZAR and x['attribute'] != 'capital' and x['end'] == '1110']:
    d.set_attribute(ZAR, r['attribute'], r['value_id'], r['role'], r['start'], end='1131', source=W + ';' + RAH_IMAD, reason='the span extended to Rueda (D2 a)')
d.add_attribute(ZAR, 'capital', 'place.rueda_jalon', 'seat', start='1110', end='1131', is_primary=F, certainty=C, note_en='Rueda de Jalón, with Borja, after the loss of Zaragoza (DBE)',
                note_zh='失萨拉戈萨后之哈隆河畔鲁埃达，连同博尔哈（西班牙传记大辞典）', source=W + ';' + RAH_IMAD)
d.delete_relation(ZAR, ALMOR, 'merged_into', '1110', reason='Zaragoza continues at Rueda to 1131 (D2 a); the Almoravids took the capital only', source=RAH_IMAD)
d.link_event('E04997', ZAR, 'affected', 'phase', source=W + ';' + RAH_IMAD)

# ------------------------------------------------------------------ 1b. adds (S250 C071, C073, X1078; R3 a)
def add(fields, spans, phases, src, why):
    return d.add_polity(fields={'lineage_id': '', 'region_id': SE, 'evidence_tier': 'A', 'qualifier_en': '', 'qualifier_zh': '', 'present_day_codes': 'ESP',
                                'enwiki': '', 'wikidata': '', **fields},
                        spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
def SP(s, e, sp, ep, cert, src, nen, nzh, r3=True):
    pre = R3 if r3 else ('', '')
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src, 'note_en': TAG[0] + pre[0] + nen, 'note_zh': TAG[1] + pre[1] + nzh}
NEW = []
def A_(name_en, name_zh, founder, founder_zh, spans, phases, src, why, q_en='', q_zh='', enwiki='', qid='', codes='ESP'):
    pid = add({'name_en': name_en, 'name_zh': name_zh, 'qualifier_en': q_en, 'qualifier_zh': q_zh, 'founder_en': founder, 'founder_zh': founder_zh,
               'enwiki': enwiki, 'wikidata': qid, 'present_day_codes': codes}, spans, phases, src, why)
    NEW.append(pid)
    return pid

SRC_IR = ES + ';' + HUICI + ';' + GUI
IRM = A_('Taifa of Murcia', '穆尔西亚泰法', 'Abd al-Rahman ibn Rashiq', '阿卜杜勒-拉赫曼·伊本·拉希克',
         [SP(1081, 1088, CI, X, PR, SRC_IR,
             'Ibn Ammar took Murcia for al-Mu\'tamid of Seville (1078) and tried to make himself independent there (1077–1078 in Guichard); Ibn Rashiq, the '
             'Sevillan general who had besieged Murcia with him, led the opposition, drove him out and ruled the city as "independent regent" (eswiki), from '
             'about 1081, with his own army and his own dealings with the Castilian garrison of Aledo, whom he supported at the siege of 1088. A new house '
             'in Murcia after a gap of three years under Seville (§3.3: not the Tahirid taifa, P02150), and a breakaway from Seville (D3 a; under D3 b '
             'recorded i4). Ends when Yusuf ibn Tashfin, at the siege of Aledo (1088; Huici: the Arab authors\' date), arrested Ibn Rashiq and handed him '
             'and Murcia to al-Mu\'tamid.' + TIER11[0],
             '伊本·阿马尔为塞维利亚之穆阿台米德取穆尔西亚（1078年），并图谋在该地自立（吉沙尔作1077—1078年）；曾与其同围穆尔西亚之塞维利亚将领伊本·拉希克领导反对派，逐之，约1081年起'
             '以“独立摄政”身份统治该城（西班牙文维基），有自身之军队，并与阿莱多之卡斯蒂利亚驻军自行交往，1088年之围中支持后者。经塞维利亚统治三年之中断后穆尔西亚之新家族（§3.3：非塔希尔'
             '家族泰法P02150），且为脱离塞维利亚而立（D3 a；依D3 b则记为i4）。1088年优素福·伊本·塔什芬于阿莱多之围（胡伊西：阿拉伯作者所记之年）逮捕伊本·拉希克，以其人与穆尔西亚交与'
             '穆阿台米德而止。' + TIER11[1])],
         [P(1081, 1088, 'Ibn Rashiq\'s Murcia', '伊本·拉希克之穆尔西亚',
            'From Ibn Rashiq\'s expulsion of Ibn Ammar (c. 1081): Murcia between Seville, the Castilian garrison of Aledo and the Almoravids, until Yusuf ibn Tashfin removed him at Aledo (1088).',
            '自伊本·拉希克逐伊本·阿马尔（约1081年）起：周旋于塞维利亚、阿莱多之卡斯蒂利亚驻军与穆拉比特王朝之间之穆尔西亚，至优素福·伊本·塔什芬于阿莱多除之（1088年）止。',
            short=('the whole polity', '政体全程'))],
         SRC_IR, 'Taifa of Murcia under Ibn Rashiq, c. 1081–1088 (X1078 re-tested, R3 a; D3 a)', q_en='Ibn Rashiq', q_zh='伊本·拉希克')

SRC_CID = W + ';' + BR_CID
CID = A_('Lordship of Valencia', '巴伦西亚领地', 'Rodrigo Díaz de Vivar (El Cid)', '罗德里戈·迪亚斯·德比瓦尔（熙德）',
         [SP(1094, 1102, X, X, C, SRC_CID,
             'El Cid, exiled by Alfonso VI, had made al-Qadir\'s Valencia his tributary (1089–1092); after the qadi Ibn Jahhaf overthrew al-Qadir with Almoravid '
             'help (October 1092) he besieged the city for twenty months and entered it on 15 June 1094 (Britannica). He ruled it in his own right, "captured in '
             'the name of Alfonso VI but governed as an autonomous territory" (Columbia), with his own army, a bishopric and a pluralist city, and defeated the '
             'Almoravids at Cuarte (1094) and Bairén (1097); his widow Jimena succeeded him (1099). A polity (I1, V1–V3: an exile\'s own conquest and '
             'succession, Alfonso VI\'s lordship nominal; D1 a; under D1 b recorded i1). Ends when Jimena, besieged by Mazdali, evacuated the city with '
             'Alfonso VI\'s help and the Almoravids occupied it (5 May 1102).' + TIER11[0],
             '为阿方索六世所逐之熙德已使卡迪尔之巴伦西亚向其纳贡（1089—1092年）；卡迪伊本·贾哈夫借穆拉比特王朝之助推翻卡迪尔（1092年10月）后，熙德围城二十个月，于1094年6月15日入城'
             '（不列颠百科）。其以己之名统治该城，“以阿方索六世之名攻取，然作为自治领地治理”（哥伦比亚百科），有自身之军队、主教区与多元之城市，于夸尔特（1094年）与拜伦（1097年）击败穆拉比特'
             '军；其遗孀希梅娜继之（1099年）。为一政体（I1、V1—V3：流亡者自身之征服与继承，阿方索六世之宗主权为名义；D1 a；依D1 b则记为i1）。希梅娜为马兹达利所围，借阿方索六世之助撤离，'
             '穆拉比特王朝占据该城（1102年5月5日）而止。' + TIER11[1], r3=False)],
         [P(1094, 1102, 'El Cid and Jimena', '熙德与希梅娜',
            'From El Cid\'s entry into Valencia (15 June 1094): Cuarte (1094), Bairén (1097), Almenara and Murviedro taken (1098), the cathedral and bishop Jerome, Jimena\'s rule after his death (1099), until the evacuation of 1102.',
            '自熙德入巴伦西亚（1094年6月15日）起：夸尔特之役（1094年），拜伦之役（1097年），取阿尔梅纳拉与穆尔维德罗（1098年），主教座堂与杰罗姆主教，其卒（1099年）后希梅娜之统治，至1102年撤离止。',
            short=('the whole polity', '政体全程'))],
         SRC_CID, 'Lordship of Valencia under El Cid and Jimena, 1094–1102 (S250 C071; D1 a)', enwiki='Lordship of Valencia', qid='Q15714699')

SRC_VM = W + ';' + ES + ';' + BR_MAR + ';' + EI3
VMU = A_('Taifa of Murcia and Valencia', '穆尔西亚与巴伦西亚泰法', 'Abd Allah ibn Iyad', '阿卜杜拉·伊本·伊亚德',
         [SP(1145, 1172, X, X, C, SRC_VM,
             'In March 1145 the Andalusi soldiers of Valencia made the qadi Marwan ibn Abd al-Aziz their ra\'is against the Almoravid governor, then replaced '
             'him with their commander Ibn Iyad; in January 1146 Ibn Iyad called in the Hudid Sayf al-Dawla (Zafadola) to take command of Valencia and Murcia, '
             'which Ibn Iyad had taken in October 1145, and Zafadola was killed near Albacete (5 February 1146). At Ibn Iyad\'s death (August 1147) his '
             'lieutenant Muhammad ibn Mardanish took power in Valencia and Murcia (Britannica: "seized control of both kingdoms in 1147"; EI3: an amirate '
             'covering the Valencian and Murcian Sharq al-Andalus 1147–1172), struck the "morabetinos lupinos", allied with Castile, Barcelona, Pisa and '
             'Genoa, and fought the Almohads from Jaén to Seville. One polity (D7 a; under D7 b Valencia 1145–1147 and Ibn Mardanish\'s Murcia 1147–1172). '
             'A new polity after 53 years of Almoravid rule (§3.3; not the 11th-century taifas of Valencia or Murcia). Ends when, at Ibn Mardanish\'s death '
             '(28 March 1172), his son Hilal surrendered Murcia to the Almohads.' + TIER12[0],
             '1145年3月巴伦西亚之安达卢斯士兵拥卡迪马尔万·伊本·阿卜杜勒-阿齐兹为赖伊斯以抗穆拉比特总督，旋以其将领伊本·伊亚德代之；1146年1月伊本·伊亚德迎胡德家族之赛夫·道莱（扎法多拉）'
             '统领巴伦西亚与伊本·伊亚德于1145年10月所取之穆尔西亚，扎法多拉于阿尔瓦塞特附近战死（1146年2月5日）。伊本·伊亚德卒（1147年8月）后其副将穆罕默德·伊本·马尔达尼什掌巴伦西亚'
             '与穆尔西亚（不列颠百科：“1147年夺取两王国”；《伊斯兰百科全书》第三版：1147—1172年统辖巴伦西亚与穆尔西亚之东安达卢斯埃米尔国），铸“狼王第纳尔”，与卡斯蒂利亚、巴塞罗那、比萨'
             '及热那亚结盟，自哈恩至塞维利亚与穆瓦希德王朝交战。为一政体（D7 a；依D7 b则为巴伦西亚1145—1147年与伊本·马尔达尼什之穆尔西亚1147—1172年）。经穆拉比特王朝统治53年后之'
             '新政体（§3.3；非11世纪之巴伦西亚或穆尔西亚泰法）。伊本·马尔达尼什卒（1172年3月28日）时其子希拉勒以穆尔西亚降于穆瓦希德王朝而止。' + TIER12[1])],
         [P(1145, 1147, 'Ibn Iyad and Zafadola', '伊本·伊亚德与扎法多拉',
            'From the rising of Valencia against the Almoravids (March 1145): the ra\'is Marwan, Ibn Iyad, Murcia taken (October 1145), Zafadola\'s command and death (1146), until Ibn Iyad was killed (1147).',
            '自巴伦西亚起事反穆拉比特王朝（1145年3月）起：赖伊斯马尔万，伊本·伊亚德，取穆尔西亚（1145年10月），扎法多拉之统领与战死（1146年），至伊本·伊亚德阵亡（1147年）止。',
            short=('a mandatory boundary (Ph2 b: Ibn Mardanish\'s house from 1147)', '强制分界（Ph2 b：1147年起伊本·马尔达尼什家族）')),
          P(1147, 1172, 'The Wolf King', '狼王',
            'From Ibn Mardanish\'s seizure of power (1147; Ph2 b): Murcia his capital and Valencia under his brother, the Genoese and Pisan treaties (1149–1150), Jaén, Guadix and Écija (1151–1159), the siege of Córdoba (1159–1160), Granada held in 1162, defeat at Fahs al-Jullab (1165), until his death (1172).',
            '自伊本·马尔达尼什掌权（1147年；Ph2 b）起：以穆尔西亚为都，其弟治巴伦西亚，与热那亚、比萨订约（1149—1150年），取哈恩、瓜迪克斯与埃西哈（1151—1159年），围科尔多瓦（1159—1160年），1162年据格拉纳达，败于法赫斯·朱拉卜（1165年），至其卒（1172年）止。')],
         SRC_VM, 'Taifa of Murcia and Valencia under Ibn Iyad and Ibn Mardanish, 1145–1172 (S250 C073, R3 a; D7 a)')

SRC_MER = W + ';' + ULIS + ';' + ES
MER = A_('Taifa of Mértola', '梅尔托拉泰法', 'Ibn Qasi', '伊本·卡西',
         [SP(1144, 1145, X, X, PR, SRC_MER,
             'The Sufi Ibn Qasi\'s disciples (the Muridun) took Mértola from its Almoravid garrison (12 August 1144) and he proclaimed independence as imam '
             '(Lisbon dissertation; Dreher: the imamate at Mértola, autumn 1144 to summer 1145), with Silves, Beja and Niebla joining; he struck coins naming '
             'the Mahdi as imam. His ally Ibn Wazir broke with him and took Mértola (1145; enwiki: Mértola "to Badajoz 1145–1146"), and Ibn Qasi went to '
             'Marrakesh to seek the Almohads (September 1145); his later rule in Silves as their governor and his rising of 1150–1151 are noted, not counted '
             '(V1). D4 a (under D4 b recorded i4).' + TIER12[0],
             '苏菲派伊本·卡西之门徒（穆里敦）自穆拉比特驻军手中取梅尔托拉（1144年8月12日），其以伊玛目身份宣布独立（里斯本论文；德雷尔：梅尔托拉伊玛目政权，1144年秋至1145年夏），锡尔维什、'
             '贝雅与涅夫拉响应；所铸钱币称马赫迪为伊玛目。其盟友伊本·瓦齐尔与之决裂并取梅尔托拉（1145年；英文维基：梅尔托拉“1145—1146年归巴达霍斯”），伊本·卡西往马拉喀什求穆瓦希德王朝'
             '之助（1145年9月）；其后为穆瓦希德王朝之锡尔维什总督及1150—1151年之起事仅附注，不计入（V1）。D4 a（依D4 b则记为i4）。' + TIER12[1])],
         [P(1144, 1145, 'Ibn Qasi\'s imamate', '伊本·卡西之伊玛目政权',
            'From the capture of Mértola (August 1144): the Muridun\'s revolt in the Gharb, the march on Seville and its failure, the split with Ibn Wazir, until Ibn Wazir took Mértola (1145).',
            '自取梅尔托拉（1144年8月）起：穆里敦于西部之起事，进军塞维利亚而败，与伊本·瓦齐尔决裂，至伊本·瓦齐尔取梅尔托拉（1145年）止。',
            short=('the whole polity', '政体全程'))],
         SRC_MER, 'Taifa of Mértola under Ibn Qasi, 1144–1145 (S250 C073, R3 a; D4 a)', enwiki='Taifa of Mértola', qid='Q2436604', codes='PRT')

SRC_COR = W + ';' + ES
COR2 = A_('Taifa of Córdoba', '科尔多瓦泰法', 'Ahmad ibn Hamdin', '艾哈迈德·伊本·哈姆丁',
          [SP(1145, 1146, X, X, PR, SRC_COR,
              'The qadi Ahmad ibn Hamdin led Córdoba\'s rising against the Almoravids (January 1145) and was proclaimed emir; Zafadola, sent by Alfonso VII, '
              'held the city for a few days in 1145 before Ibn Hamdin returned. Ends when the Almoravid governor Yahya ibn Ghaniya expelled him (February '
              '1146; enwiki "Siege of Córdoba (1146)"); Ibn Hamdin fled to Badajoz and Andújar and called in Alfonso VII, whose siege of May 1146 made Ibn '
              'Ghaniya his vassal. A new polity after 76 years (§3.3; not the Jahwarid council, P02149). D4 a (under D4 b recorded i4).' + TIER12[0],
              '卡迪艾哈迈德·伊本·哈姆丁领导科尔多瓦起事反穆拉比特王朝（1145年1月）并被拥为埃米尔；阿方索七世所遣之扎法多拉于1145年据该城数日，旋伊本·哈姆丁复归。1146年2月穆拉比特总督'
              '叶海亚·伊本·加尼亚逐之而止（英文维基“科尔多瓦之围（1146年）”）；伊本·哈姆丁逃往巴达霍斯与安杜哈尔，召阿方索七世，其1146年5月之围使伊本·加尼亚为其藩属。经76年后之新政体'
              '（§3.3；非贾瓦尔家族议会P02149）。D4 a（依D4 b则记为i4）。' + TIER12[1])],
          [P(1145, 1146, 'Ibn Hamdin\'s Córdoba', '伊本·哈姆丁之科尔多瓦',
             'From the rising of Córdoba (January 1145): the qadi Ibn Hamdin as emir, Zafadola\'s brief occupation, until Yahya ibn Ghaniya expelled him (February 1146).',
             '自科尔多瓦起事（1145年1月）起：卡迪伊本·哈姆丁为埃米尔，扎法多拉短暂占据，至叶海亚·伊本·加尼亚逐之（1146年2月）止。',
             short=('the whole polity', '政体全程'))],
          SRC_COR, 'Taifa of Córdoba under Ibn Hamdin, 1145–1146 (S250 C073, R3 a; D4 a)', q_en='Ibn Hamdin', q_zh='伊本·哈姆丁')

SRC_NIE = W + ';' + ES + ';' + ULIS
NIE2 = A_('Taifa of Niebla', '涅夫拉泰法', 'Yusuf al-Bitruji', '优素福·比特鲁吉',
          [SP(1144, 1150, X, X, PR, SRC_NIE,
              'Yusuf ibn Ahmad al-Bitruji, the governor of Niebla, joined Ibn Qasi\'s revolt (1144; enwiki "Muridun") and ruled Niebla on his own, with Tejada '
              '(Talyata) from 1146 (eswiki, enwiki "Taifa of Tejada"); his successor al-Wahbi is known only by name. Ends with the Almohad conquest (1150). '
              'A new polity after 91 years (§3.3; not the Yahsubid taifa, P02155). D4 a (under D4 b recorded i4).' + TIER12[0],
              '涅夫拉总督优素福·伊本·艾哈迈德·比特鲁吉响应伊本·卡西之起事（1144年；英文维基“穆里敦”），自主统治涅夫拉，1146年起兼有特哈达（塔利亚塔）（西班牙文维基、英文维基“特哈达'
              '泰法”）；其继任者瓦赫比仅知其名。1150年穆瓦希德王朝征服而止。经91年后之新政体（§3.3；非叶海苏卜家族泰法P02155）。D4 a（依D4 b则记为i4）。' + TIER12[1])],
          [P(1144, 1150, 'The Bitrujids of Niebla', '涅夫拉之比特鲁吉家族',
             'From al-Bitruji\'s revolt (1144): Niebla with Tejada (from 1146), until the Almohads took it (1150).', '自比特鲁吉起事（1144年）起：涅夫拉连同特哈达（1146年起），至穆瓦希德王朝取之（1150年）止。',
             short=('the whole polity', '政体全程'))],
          SRC_NIE, 'Taifa of Niebla under the Bitrujids, 1144–1150 (S250 C073, R3 a; D4 a)', q_en='Bitrujid', q_zh='比特鲁吉家族')

SRC_MAL = W + ';' + ES + ';' + BOSCH
MAL2 = A_('Taifa of Málaga', '马拉加泰法', 'Abu l-Hakam al-Husayn ibn Hassun', '阿布·哈卡姆·侯赛因·伊本·哈松',
          [SP(1145, 1153, X, X, PR, SRC_MAL,
              'The qadi Abu l-Hakam al-Husayn ibn Hassun, of the Banu Hassun (the Banu Simak, a family of qadis of Málaga and Granada: Bosch Vilá), used a '
              'popular revolt to expel the Almoravids (1145) and ruled Málaga for eight years; his taxes and his alliance with the Christians made him '
              'unpopular. Ends when the Almohads took the city and he killed himself (1153). A new polity after 63 years (§3.3; not P02147). D4 a (under '
              'D4 b recorded i4).' + TIER12[0],
              '哈松家族（即西马克家族，马拉加与格拉纳达之卡迪世家：博施·比拉）之卡迪阿布·哈卡姆·侯赛因·伊本·哈松借民众起事逐穆拉比特王朝（1145年），统治马拉加八年；其赋税与和基督徒之'
              '结盟使之失民心。1153年穆瓦希德王朝取该城、其自尽而止。经63年后之新政体（§3.3；非P02147）。D4 a（依D4 b则记为i4）。' + TIER12[1])],
          [P(1145, 1153, 'Ibn Hassun\'s Málaga', '伊本·哈松之马拉加',
             'From the expulsion of the Almoravids (1145): the qadi Ibn Hassun\'s rule, his Christian alliances, until the Almohads took Málaga (1153).', '自逐穆拉比特王朝（1145年）起：卡迪伊本·哈松之统治及其与基督徒之结盟，至穆瓦希德王朝取马拉加（1153年）止。',
             short=('the whole polity', '政体全程'))],
          SRC_MAL, 'Taifa of Málaga under the Banu Hassun, 1145–1153 (S250 C073, R3 a; D4 a)', q_en='Banu Hassun', q_zh='哈松家族')

SRC_GUA = W + ';' + ES
GUA = A_('Taifa of Guadix and Baza', '瓜迪克斯与巴萨泰法', 'Ahmad ibn Muhammad ibn Malhan', '艾哈迈德·伊本·穆罕默德·伊本·马勒罕',
         [SP(1145, 1151, X, X, PR, SRC_GUA,
             'Ahmad ibn Muhammad ibn Malhan al-Mu\'ayyad held Guadix and Baza from the fall of the Almoravids (1145) until Ibn Mardanish took them (1151; '
             'enwiki and eswiki, after Martos Quesada). D4 a (under D4 b recorded i4).' + TIER12[0],
             '艾哈迈德·伊本·穆罕默德·伊本·马勒罕·穆阿耶德自穆拉比特王朝倾覆（1145年）据瓜迪克斯与巴萨，至伊本·马尔达尼什取之（1151年；英文与西班牙文维基，据马托斯·克萨达）。'
             'D4 a（依D4 b则记为i4）。' + TIER12[1])],
         [P(1145, 1151, 'Ibn Malhan\'s Guadix', '伊本·马勒罕之瓜迪克斯',
            'From the fall of the Almoravids (1145): Ibn Malhan at Guadix and Baza, until Ibn Mardanish took them (1151).', '自穆拉比特王朝倾覆（1145年）起：伊本·马勒罕据瓜迪克斯与巴萨，至伊本·马尔达尼什取之（1151年）止。',
            short=('the whole polity', '政体全程'))],
         SRC_GUA, 'Taifa of Guadix and Baza, 1145–1151 (S250 C073, R3 a; D4 a)', enwiki='Taifa of Guadix and Baza', qid='Q2327139')

SRC_MUH = W + ';' + ES + ';' + BR_IHUD + ';' + RAH_RAS + ';' + DIGI
MUH = A_('Taifa of Murcia', '穆尔西亚泰法', 'Muhammad ibn Yusuf ibn Hud', '穆罕默德·伊本·优素福·伊本·胡德',
         [SP(1228, 1243, X, X, C, SRC_MUH,
             'Ibn Hud, of the Hudid house of Zaragoza, rose against the Almohads at al-Sujayrat in the Valle de Ricote (625/1228; DBE) and entered Murcia (4 '
             'August 1228), where he took the titles of Amir al-Mu\'minin and al-Mutawakkil under the Abbasid caliph; by 1229 he held most of al-Andalus but '
             'Valencia (Seville, Córdoba, Granada, Almería, Málaga). Defeated at Jerez (1231), challenged by Ibn al-Ahmar (1232), paying tribute to Castile '
             'and losing Córdoba (1236), he was killed at Almería (January 1238); the realm shrank to Murcia, where the faqih Ibn Khattab (1238), Zayyan '
             'ibn Mardanish (1239, invited by a coup) and Ibn Hud\'s uncle Baha al-Dawla (1241) followed (phases, §3.2). Ends at the Treaty of Alcaraz '
             '(April 1243), by which Murcia surrendered to the infante Alfonso as a protectorate with Castilian garrisons and half its revenues (I2 T1/T2; '
             'D5 a; under D5 b a vassal phase to 1264). Nominal end: 1266 (the Hudid kings stayed in the Alcázar Menor until the Mudéjar revolt of 1264 '
             'and James I\'s conquest of Murcia, 1266).' + TIER13[0],
             '萨拉戈萨胡德家族之伊本·胡德于里科特河谷之苏海拉特起兵反穆瓦希德王朝（伊历625年/1228年；西班牙传记大辞典），入穆尔西亚（1228年8月4日），奉阿拔斯哈里发而称“信士的长官”与'
             '“穆塔瓦基勒”；至1229年除巴伦西亚外据有安达卢斯大部（塞维利亚、科尔多瓦、格拉纳达、阿尔梅里亚、马拉加）。败于赫雷斯（1231年），受伊本·艾哈迈尔挑战（1232年），向卡斯蒂利亚纳贡'
             '并失科尔多瓦（1236年），于阿尔梅里亚遇害（1238年1月）；其国缩至穆尔西亚，教法学家伊本·哈塔卜（1238年）、宰扬·伊本·马尔达尼什（1239年，经政变迎立）与伊本·胡德之叔巴哈·道莱'
             '（1241年）相继（为阶段，§3.2）。依《阿尔卡拉斯条约》（1243年4月）穆尔西亚降于王子阿方索，成为有卡斯蒂利亚驻军并分其半数收入之保护国（I2 T1/T2；D5 a；依D5 b则有至1264年之'
             '藩属阶段）而止。名义终止：1266年（胡德家族国王居小阿尔卡萨宫，至1264年穆德哈尔起事与1266年海梅一世征服穆尔西亚）。' + TIER13[1])],
         [P(1228, 1238, 'Ibn Hud\'s al-Andalus', '伊本·胡德之安达卢斯',
            'From Ibn Hud\'s rising (1228): most of al-Andalus under his rule, the Abbasid investiture, Jerez (1231), the rivalry with Ibn al-Ahmar, the loss of Córdoba (1236), until his murder at Almería (1238).',
            '自伊本·胡德起事（1228年）起：安达卢斯大部归其统治，阿拔斯之册封，赫雷斯之役（1231年），与伊本·艾哈迈尔之争，失科尔多瓦（1236年），至其于阿尔梅里亚遇害（1238年）止。'),
          P(1238, 1239, 'Al-Wathiq and Ibn Khattab', '瓦希格与伊本·哈塔卜',
            'From Ibn Hud\'s death (1238; Ph3: most of the realm lost): his son al-Wathiq, deposed by the faqih Ibn Khattab (August 1238), until a coup gave Murcia to Zayyan (April 1239).',
            '自伊本·胡德卒（1238年；Ph3：失国之大部）起：其子瓦希格，为教法学家伊本·哈塔卜所废（1238年8月），至政变以穆尔西亚交与宰扬（1239年4月）止。',
            short=('a mandatory boundary follows (Ph2 b, 1239); the realm reduced to Murcia at Ibn Hud\'s death', '其后为强制分界（Ph2 b，1239年）；伊本·胡德卒后国土缩至穆尔西亚')),
          P(1239, 1241, 'Zayyan in Murcia', '宰扬治下之穆尔西亚',
            'From Zayyan ibn Mardanish\'s accession (April 1239; Ph2 b): his search for a pact with Ferdinand III, the revolts of Orihuela and Lorca, until Baha al-Dawla deposed him (1241).',
            '自宰扬·伊本·马尔达尼什即位（1239年4月；Ph2 b）起：其谋求与费尔南多三世立约，奥里韦拉与洛尔卡之叛，至巴哈·道莱废之（1241年）止。'),
          P(1241, 1243, 'Baha al-Dawla', '巴哈·道莱',
            'From Baha al-Dawla\'s accession (1241; Ph2 b, the Hudids restored): the approach to Castile, until the Treaty of Alcaraz (1243).', '自巴哈·道莱即位（1241年；Ph2 b，胡德家族复位）起：向卡斯蒂利亚靠拢，至《阿尔卡拉斯条约》（1243年）止。')],
         SRC_MUH, 'Taifa of Murcia under the Banu Hud, 1228–1243 (S250 C073, R3 a; D5 a)', q_en='Banu Hud', q_zh='胡德家族')

SRC_VAZ = W + ';' + ES + ';' + 'rah_dbe_zayyan'
d.add_source('rah_dbe_zayyan', 'Real Academia de la Historia, Diccionario Biográfico Español, "Zayyān b. Mardanīš" (dbe.rah.es; read through a search extract, S262)', 'https://dbe.rah.es/biografias/75735/zayyan-b-mardanis', DATE,
             'A descendant of Muḥammad b. Mardanīš, the "rey Lobo o Lope" who led the Levantine resistance to the Almohads and left a large direct and collateral descent after his death in 1172.')
VAZ = A_('Taifa of Valencia', '巴伦西亚泰法', 'Zayyan ibn Mardanish', '宰扬·伊本·马尔达尼什',
         [SP(1229, 1238, X, X, C, SRC_VAZ,
             'Zayyan ibn Mardanish, a descendant of Ibn Mardanish (DBE), overthrew the Almohad governor Abu Zayd, who had agreed to pay tribute to James I '
             '(1226) and fled to Aragon (late 1228 or early 1229), and ruled Valencia under the Abbasid caliph, independent of Ibn Hud. James I\'s crusade '
             'took Burriana (1233) and defeated him at the Puig (1237). Ends with the surrender of Valencia to James I (28–29 September 1238); Zayyan\'s rule '
             'in Murcia (1239–1241) is a phase of Ibn Hud\'s taifa. A new polity after 57 years of Almohad rule (§3.3).' + TIER13[0],
             '伊本·马尔达尼什之后裔宰扬·伊本·马尔达尼什（西班牙传记大辞典）推翻曾同意向海梅一世纳贡（1226年）之穆瓦希德总督阿布·扎伊德，后者逃往阿拉贡（1228年末或1229年初），宰扬奉阿拔斯'
             '哈里发统治巴伦西亚，独立于伊本·胡德。海梅一世之十字军取布里亚纳（1233年），于普伊格败之（1237年）。1238年9月28—29日巴伦西亚降于海梅一世而止；宰扬在穆尔西亚之统治（1239—1241年）'
             '为伊本·胡德泰法之一阶段。经穆瓦希德王朝统治57年后之新政体（§3.3）。' + TIER13[1])],
         [P(1229, 1238, 'Zayyan\'s Valencia', '宰扬之巴伦西亚',
            'From Zayyan\'s overthrow of Abu Zayd (1229): Valencia under the Abbasid name, James I\'s crusade, Burriana (1233), the Puig (1237), the siege, until the surrender (1238).',
            '自宰扬推翻阿布·扎伊德（1229年）起：奉阿拔斯之名之巴伦西亚，海梅一世之十字军，布里亚纳（1233年），普伊格之役（1237年），围城，至投降（1238年）止。',
            short=('the whole polity', '政体全程'))],
         SRC_VAZ, 'Taifa of Valencia under Zayyan ibn Mardanish, 1229–1238 (S250 C073, R3 a)', q_en='Zayyan', q_zh='宰扬')

SRC_NIEM = W + ';' + ES + ';' + GSJ
NIEM = A_('Taifa of Niebla', '涅夫拉泰法', 'Shu\'ayb ibn Mahfuz', '舒阿伊卜·伊本·马赫富兹',
          [SP(1234, 1262, X, X, C, SRC_NIEM,
              'Shu\'ayb ibn Mahfuz rose at Niebla (1234) and held a kingdom from Cape St Vincent to the mouth of the Guadalquivir (eswiki), withstanding Ibn '
              'Hud\'s siege (1235); Portugal took the Algarve (1249). He was Alfonso X\'s vassal from 1253 (Ph2 d; homage and tribute, his own succession and '
              'army: no failure under I5). Ends with Alfonso X\'s conquest of Niebla (660 H/1262; García Sanjuán); Ibn Mahfuz withdrew to Seville. A new '
              'polity after 84 years (§3.3).' + TIER13[0],
              '舒阿伊卜·伊本·马赫富兹于涅夫拉起事（1234年），据有自圣维森特角至瓜达尔基维尔河口之王国（西班牙文维基），顶住伊本·胡德之围（1235年）；葡萄牙取阿尔加维（1249年）。1253年起'
              '为阿方索十世之藩属（Ph2 d；臣服纳贡，保有自身继承与军队：依I5不构成不符）。阿方索十世征服涅夫拉（伊历660年/1262年；加西亚·桑胡安）而止；伊本·马赫富兹退居塞维利亚。经84年后之'
              '新政体（§3.3）。' + TIER13[1])],
          [P(1234, 1253, 'Ibn Mahfuz\'s kingdom', '伊本·马赫富兹之王国',
             'From Ibn Mahfuz\'s rising (1234): Niebla and the Algarve, Ibn Hud\'s failed siege (1235), the Algarve lost to Portugal (1249), until he became Alfonso X\'s vassal (1253).',
             '自伊本·马赫富兹起事（1234年）起：涅夫拉与阿尔加维，伊本·胡德围城失败（1235年），阿尔加维失于葡萄牙（1249年），至其为阿方索十世之藩属（1253年）止。'),
           P(1253, 1262, 'Vassal of Alfonso X', '阿方索十世之藩属',
             'From Ibn Mahfuz\'s vassalage to Alfonso X (1253; Ph2 d): tribute to Castile, until Alfonso X besieged and took Niebla (1262).', '自伊本·马赫富兹臣属阿方索十世（1253年；Ph2 d）起：向卡斯蒂利亚纳贡，至阿方索十世围取涅夫拉（1262年）止。')],
          SRC_NIEM, 'Taifa of Niebla under Ibn Mahfuz, 1234–1262 (S250 C073, R3 a)', q_en='Ibn Mahfuz', q_zh='伊本·马赫富兹', codes='ESP;PRT')

SRC_MEN = W + ';' + ES + ';' + TMH
MEN = A_('Taifa of Menorca', '梅诺卡泰法', 'Abu Uthman Said ibn Hakam', '阿布·奥斯曼·赛义德·伊本·哈卡姆',
         [SP(1231, 1287, X, X, C, SRC_MEN,
             'After James I took Majorca (1229–1230), the Muslims of Menorca, under their qadi Abu Abd Allah Muhammad, submitted to him by the Treaty of '
             'Capdepera (17 June 1231): lordship, an annual tribute and no shelter for his enemies, keeping their own government, law and trade with the Islamic '
             'lands, "submission but not occupation" (Böhme and Friedrich; the core.ac.uk chronology). Said ibn Hakam, the Almohad tax official sent to the '
             'island in 1227, took power by force (July 1234) and ruled as ra\'is until his death (1282), followed by his son Abu Umar. A self-governing '
             'tributary (I5 V1–V3: its own succession and army; it warned Tunis of Peter III\'s expedition in 1282): vassal of the Crown of Aragon, of the '
             'Kingdom of Majorca from 1276 and of Aragon again from 1286. Ends when Alfonso III conquered the island (capitulation of Sent Agayz, 21 January '
             '1287).' + TIER13[0],
             '海梅一世取马略卡（1229—1230年）后，梅诺卡穆斯林在其卡迪阿布·阿卜杜拉·穆罕默德领导下依《卡普德佩拉条约》（1231年6月17日）臣服：承认其宗主权、年贡、不庇护其敌人，而保有自身之'
             '政府、法律与对伊斯兰地区之贸易，“臣服而非占领”（伯默与弗里德里希；core.ac.uk年表）。1227年被派往该岛之穆瓦希德税官赛义德·伊本·哈卡姆以武力夺权（1234年7月），以赖伊斯身份统治'
             '至其卒（1282年），其子阿布·欧麦尔继之。为自治之纳贡国（I5 V1—V3：自身之继承与军队；1282年向突尼斯通报彼得三世之远征）：为阿拉贡王室之藩属，1276年起为马略卡王国之藩属，1286年'
             '起复为阿拉贡之藩属。阿方索三世征服该岛（圣阿盖斯投降，1287年1月21日）而止。' + TIER13[1])],
         [P(1231, 1234, 'The qadi of Menorca', '梅诺卡之卡迪',
            'From the Treaty of Capdepera (1231): the community under its qadi and notables, tributary to James I, until Said ibn Hakam seized power (1234).',
            '自《卡普德佩拉条约》（1231年）起：卡迪与显贵领导下之社群，向海梅一世纳贡，至赛义德·伊本·哈卡姆夺权（1234年）止。',
            short=('a mandatory boundary (Ph2 a: monarchy from 1234)', '强制分界（Ph2 a：1234年起为君主制）')),
          P(1234, 1287, 'The Hakamid ra\'is', '哈卡姆家族之赖伊斯',
            'From Said ibn Hakam\'s seizure of power (July 1234; Ph2 a): his court at Madina Manurqa, vassalage to Aragon and from 1276 to Majorca, Abu Umar (1282), until Alfonso III\'s conquest (1287).',
            '自赛义德·伊本·哈卡姆夺权（1234年7月；Ph2 a）起：其于梅诺卡城之宫廷，臣属阿拉贡、1276年起臣属马略卡，阿布·欧麦尔（1282年），至阿方索三世征服（1287年）止。')],
         SRC_MEN, 'Taifa of Menorca, 1231–1287 (S250 C073, R3 a)', enwiki='Taifa of Menorca', qid='Q2958284')

# ------------------------------------------------------------------ 2. re-phasing of the legacy polities (§1a; Ph2 at changes of house, government type and dependency, Ph3 elsewhere)
SRC_GRA = W + ';' + BR_NAS
PH[GRA] = d.rephase(GRA, [
    P(1232, 1246, 'Muhammad I\'s foundation', '穆罕默德一世之建国',
      'From Muhammad I\'s rising at Arjona (16 July 1232): the war with Ibn Hud, Granada taken (1237/1238), Almería and Málaga (1238–1239), until the Treaty of Jaén (1246).',
      '自穆罕默德一世于阿尔霍纳起事（1232年7月16日）起：与伊本·胡德之战，取格拉纳达（1237/1238年），阿尔梅里亚与马拉加（1238—1239年），至《哈恩条约》（1246年）止。'),
    P(1246, 1264, 'The great peace with Castile', '与卡斯蒂利亚之大和',
      'From the Treaty of Jaén (1246; Ph2 d: vassalage to Castile): Jaén surrendered, Granadan troops at the siege of Seville (1248), the Alhambra begun, until the Mudéjar revolt (1264).',
      '自《哈恩条约》（1246年；Ph2 d：臣属卡斯蒂利亚）起：交出哈恩，格拉纳达军参与围攻塞维利亚（1248年），始建阿尔罕布拉宫，至穆德哈尔起事（1264年）止。'),
    P(1264, 1340, 'The battle for the Strait', '海峡之战',
      'From the Mudéjar revolt (1264; Ph3): the Banu Ashqilula, the Marinid interventions and Tarifa (1292), Ceuta, Gibraltar and Algeciras contested, until the defeat at Río Salado (1340).',
      '自穆德哈尔起事（1264年；Ph3）起：阿什奇卢拉家族，马林王朝之干预与塔里法（1292年），争夺休达、直布罗陀与阿尔赫西拉斯，至萨拉多河之败（1340年）止。'),
    P(1340, 1391, 'Yusuf I and Muhammad V', '优素福一世与穆罕默德五世',
      'From Río Salado (1340; Ph3: the end of the Marinid crossings): Algeciras lost (1344), the Court of the Lions and the Comares palace, Muhammad V\'s exile and return (1359–1362), until his death (1391).',
      '自萨拉多河之役（1340年；Ph3：马林王朝渡海之终结）起：失阿尔赫西拉斯（1344年），狮子院与科马雷斯宫，穆罕默德五世之流亡与复位（1359—1362年），至其卒（1391年）止。'),
    P(1391, 1419, 'The successors of Muhammad V', '穆罕默德五世之继承者',
      'From Yusuf II\'s accession (1391): Muhammad VII\'s wars and truces with Castile, the loss of Antequera (1410), Yusuf III\'s peace, until Muhammad IX\'s coup (1419).',
      '自优素福二世即位（1391年）起：穆罕默德七世与卡斯蒂利亚之战与休战，失安特克拉（1410年），优素福三世之和平，至穆罕默德九世政变（1419年）止。'),
    P(1419, 1464, 'Muhammad IX and the dynastic wars', '穆罕默德九世与王朝内战',
      'From Muhammad IX\'s coup (1419): his four reigns, the Banu Sarraj, Castile\'s pretenders and La Higueruela (1431), Sa\'d and Muhammad X, Gibraltar lost (1462), until Abu l-Hasan deposed his father (1464).',
      '自穆罕默德九世政变（1419年）起：其四度在位，萨拉吉家族，卡斯蒂利亚所扶之觊觎者与伊格鲁埃拉之役（1431年），赛义德与穆罕默德十世，失直布罗陀（1462年），至阿布·哈桑废其父（1464年）止。'),
    P(1464, 1482, 'Abu l-Hasan Ali', '阿布·哈桑·阿里',
      'From Abu l-Hasan Ali\'s seizure of power (1464): the restored authority of the sultan, the refusal of tribute, the attack on Zahara (1481), until his son Boabdil rose against him (1482).',
      '自阿布·哈桑·阿里夺权（1464年）起：苏丹权威恢复，拒绝纳贡，袭扎阿拉（1481年），至其子博阿卜迪勒起而反之（1482年）止。'),
    P(1482, 1492, 'The Granada War', '格拉纳达战争',
      'From the fall of Alhama and Boabdil\'s rising (1482): the war of the Catholic Monarchs, the civil war of Abu l-Hasan, al-Zagal and Boabdil, Málaga (1487) and Baza (1489), until the surrender of Granada (1492).',
      '自阿尔哈马陷落与博阿卜迪勒起事（1482年）起：天主教双王之战争，阿布·哈桑、扎加勒与博阿卜迪勒之内战，马拉加（1487年）与巴萨（1489年），至格拉纳达投降（1492年）止。')],
    source=SRC_GRA)
SRC_BG = W + ';' + BOS
d.set_span(BGH, 1, start=1147, end=1203, start_precision=X, end_precision=X, certainty=C, source=SRC_BG)
d.add_gap(BGH, last_year=1185, resume_year=1187, source=SRC_BG, reason_en='the Almohads retook the Balearics and their amirs held them under Almohad suzerainty (D6 a)')
d.set_span(BGH, 1, start_precision=X, end_precision=X, certainty=C, source=SRC_BG,
           note_en=TAG[0] + R3[0] + 'The Balearic emirate of the Banu Ghaniya, a Massufa Sanhaja branch of the Almoravids: Muhammad ibn Ali, governor of the islands from '
           '1126, ruled them on his own after the Almohads took Marrakesh (1147), as the last Almoravid realm under the Abbasid name, with a corsair fleet '
           'and the refugees of the Almoravid cause; Ishaq (1155/1156–1183) held off the Almohads with gifts. Muhammad ibn Ishaq accepted Almohad '
           'suzerainty (1183; Bosworth) and was deposed; Ali ibn Ishaq carried the war to Ifriqiya (November 1184), and the Almohads retook the islands '
           '(1185). A different house from the 11th-century taifa (§3.3). The Banu Ghaniya\'s war in Ifriqiya under Ali and Yahya (1184–1237) is for G12.',
           note_zh=TAG[1] + R3[1] + '巴努加尼亚之巴利阿里埃米尔国，属穆拉比特王朝之马苏法—桑哈贾分支：1126年起任诸岛总督之穆罕默德·伊本·阿里，于穆瓦希德王朝取马拉喀什（1147年）后自主统治'
           '诸岛，为奉阿拔斯之名之最后穆拉比特政权，有海盗船队与穆拉比特事业之流亡者；伊沙克（1155/1156—1183年）以馈赠周旋于穆瓦希德王朝。穆罕默德·伊本·伊沙克接受穆瓦希德宗主权（1183年；'
           '博斯沃思）而被废；阿里·伊本·伊沙克转战伊夫里基亚（1184年11月），穆瓦希德王朝复取诸岛（1185年）。与11世纪之泰法为不同家族（§3.3）。巴努加尼亚在阿里与叶海亚率领下于伊夫里基亚'
           '之战（1184—1237年）属G12。')
d.set_span(BGH, 2, start_precision=CI, end_precision=X, certainty=C, source=SRC_BG,
           note_en='After a dependency gap (1185–1187: the Almohads retook the islands, and Muhammad ibn Ishaq, reinstated, and his brother Tashfin held them under Almohad '
           'suzerainty; D6 a; under D6 b a dependency phase), Ali sent his brother Abdallah ibn Ishaq with a fleet, who deposed Tashfin and ruled the islands '
           'again as an independent amir (c. 1187; the same house and order, §3.3). Ends with the Almohad conquest of Majorca and Abdallah\'s death (1203; '
           'Bosworth: Almohad occupation, 600/1203).',
           note_zh='经依附中断（1185—1187年：穆瓦希德王朝复取诸岛，复位之穆罕默德·伊本·伊沙克与其弟塔什芬在穆瓦希德宗主权下据之；D6 a；依D6 b则为依附阶段）后，阿里遣其弟阿卜杜拉·伊本·'
           '伊沙克率舰队至，废塔什芬，复以独立埃米尔身份统治诸岛（约1187年；同一家族与秩序，§3.3）。1203年穆瓦希德王朝征服马略卡、阿卜杜拉身死而止（博斯沃思：伊历600年/1203年穆瓦希德占领）。')
ph_bg = sorted(d.phases(BGH), key=lambda q: int(q['start']))
d.set_phase(ph_bg[0]['phase_id'], source=SRC_BG, name_en='The Banu Ghaniya amirs of Majorca', name_zh='马略卡之巴努加尼亚埃米尔',
            note_en='From the fall of Marrakesh (1147): Muhammad ibn Ali and Ishaq, the corsair fleet, Almohad embassies held off with gifts, until the Almohads retook the islands (1185).',
            note_zh='自马拉喀什陷落（1147年）起：穆罕默德·伊本·阿里与伊沙克，海盗船队，以馈赠应付穆瓦希德使节，至穆瓦希德王朝复取诸岛（1185年）止。')
d.set_phase(ph_bg[1]['phase_id'], source=SRC_BG, name_en='Abdallah ibn Ghaniya', name_zh='阿卜杜拉·伊本·加尼亚',
            note_en='From Abdallah\'s recapture of Majorca (c. 1187; Ph2 c, after a dependency gap): the islands as the base of the Ifriqiyan war, repeated Almohad attacks, until the conquest of 1203.',
            note_zh='自阿卜杜拉复取马略卡（约1187年；Ph2 c，依附中断之后）起：诸岛为伊夫里基亚战争之基地，穆瓦希德屡次来攻，至1203年征服止。')
PH[GRA] = [x['phase_id'] for x in sorted(d.phases(GRA), key=lambda q: int(q['start']))]
for pid_ in NEW + [BGH]:
    PH[pid_] = [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: the 42 legacy rows checked (Granada 34, Banu Ghaniya 8); Zaragoza's last king; rows added (a source on every row)
LIST = {GRA: 'Emirate of Granada', BGH: 'Banu Ghaniya', ZAR: 'Taifa of Zaragoza', IRM: 'Taifa de Murcia (eswiki)', CID: 'Lordship of Valencia', VMU: 'Taifa of Valencia',
        MER: 'Taifa of Mértola', COR2: 'Siege of Córdoba (1146)', NIE2: 'Taifa of Niebla', MAL2: 'Taifa of Málaga', GUA: 'Taifa of Guadix and Baza', MUH: 'Taifa of Murcia',
        VAZ: 'Taifa of Valencia', NIEM: 'Taifa of Niebla', MEN: 'Taifa of Menorca'}
LIST_ZH = {GRA: '格拉纳达埃米尔国', BGH: '巴努加尼亚', ZAR: '萨拉戈萨泰法', IRM: '穆尔西亚泰法（西班牙文维基）', CID: '巴伦西亚领地', VMU: '巴伦西亚泰法', MER: '梅尔托拉泰法',
           COR2: '科尔多瓦之围（1146年）', NIE2: '涅夫拉泰法', MAL2: '马拉加泰法', GUA: '瓜迪克斯与巴萨泰法', MUH: '穆尔西亚泰法', VAZ: '巴伦西亚泰法', NIEM: '涅夫拉泰法', MEN: '梅诺卡泰法'}
SRCR = {GRA: SRC_GRA, BGH: SRC_BG, ZAR: W + ';' + BR_HUD + ';' + RAH_IMAD, IRM: SRC_IR, CID: SRC_CID, VMU: SRC_VM, MER: SRC_MER, COR2: SRC_COR, NIE2: SRC_NIE, MAL2: SRC_MAL,
        GUA: SRC_GUA, MUH: SRC_MUH, VAZ: SRC_VAZ, NIEM: SRC_NIEM, MEN: SRC_MEN}
def yr(s, e, sp, ep):
    a = ('fl. ' if sp == 'floruit' else 'c. ' if sp == 'circa' else '') + (str(s) if s != '' else '?')
    b = ('c. ' if ep == 'circa' else '') + (str(e) if e != '' else '?')
    return a if (s == e and sp == 'floruit') else f'{a}–{b}'
def yr_zh(s, e, sp, ep):
    a = ('约' if sp in ('floruit', 'circa') else '') + (f'{s}年' if s != '' else '？')
    b = ('约' if ep == 'circa' else '') + (f'{e}年' if e != '' else '？')
    return a + ('在位' if sp == 'floruit' else '') if (s == e and sp == 'floruit') else f'{a}—{b}'
AMM, RAIS, QADI, IMAM, LORD, LADY = 'title.amir_al_muminin', 'title.rais', 'title.qadi', 'title.imam', 'title.lord_lingzhu', 'title.lady_lingzhu'
ROWS = [
    # --- Granada (34 legacy rows; the enwiki list with the reign articles, which follow Vidal Castro and the DBE for the 15th century; Britannica for the founders)
    ('R009667', GRA, MON, SULT, 'Muhammad I', '穆罕默德一世', 1232, 1273, X, X, C, 'Ibn al-Ahmar; proclaimed at Arjona (16 July 1232), took Granada (1237/1238); Britannica: ruled 1232–73', '伊本·艾哈迈尔；于阿尔霍纳被拥立（1232年7月16日），取格拉纳达（1237/1238年）；不列颠百科：1232—1273年在位'),
    ('R009668', GRA, MON, SULT, 'Muhammad II', '穆罕默德二世', 1273, 1302, X, X, C, 'al-Faqih', '“教法学家”'),
    ('R009669', GRA, MON, SULT, 'Muhammad III', '穆罕默德三世', 1302, 1309, X, X, C, 'deposed in a palace revolution (14 March 1309)', '于宫廷政变中被废（1309年3月14日）'),
    ('R009670', GRA, MON, SULT, 'Nasr', '纳斯尔', 1309, 1314, X, X, C, 'abdicated (8 February 1314)', '退位（1314年2月8日）'),
    ('R009671', GRA, MON, SULT, 'Ismail I', '伊斯梅尔一世', 1314, 1325, X, X, C, 'grandson of Muhammad II through his mother; first of the line of Ismail', '经其母为穆罕默德二世之外孙；伊斯梅尔一支之首'),
    ('R009672', GRA, MON, SULT, 'Muhammad IV', '穆罕默德四世', 1325, 1333, X, X, C, 'acceded aged ten; assassinated (1333)', '十岁即位；遇刺（1333年）'),
    ('R009673', GRA, MON, SULT, 'Yusuf I', '优素福一世', 1333, 1354, X, X, C, 'defeated at Río Salado (1340); assassinated (1354)', '败于萨拉多河（1340年）；遇刺（1354年）'),
    ('R009674', GRA, MON, SULT, 'Muhammad V', '穆罕默德五世', 1354, 1359, X, X, C, 'first reign; deposed by a coup (23 August 1359)', '第一次在位；为政变所废（1359年8月23日）'),
    ('R009675', GRA, MON, SULT, 'Ismail II', '伊斯梅尔二世', 1359, 1360, X, X, C, '', ''),
    ('R009676', GRA, MON, SULT, 'Muhammad VI', '穆罕默德六世', 1360, 1362, X, X, C, 'el Bermejo; killed by Peter I of Castile (1362)', '“红者”；为卡斯蒂利亚之佩德罗一世所杀（1362年）'),
    ('R009677', GRA, MON, SULT, 'Muhammad V', '穆罕默德五世', 1362, 1391, X, X, C, 'second reign; the Court of the Lions', '第二次在位；狮子院'),
    ('R009678', GRA, MON, SULT, 'Yusuf II', '优素福二世', 1391, 1392, X, X, C, '', ''),
    ('R009679', GRA, MON, SULT, 'Muhammad VII', '穆罕默德七世', 1392, 1408, X, X, C, '', ''),
    ('R009680', GRA, MON, SULT, 'Yusuf III', '优素福三世', 1408, 1417, X, X, C, '', ''),
    ('R009681', GRA, MON, SULT, 'Muhammad VIII', '穆罕默德八世', 1417, 1419, X, X, C, 'first reign, a minor under the vizier al-Amin', '第一次在位，年幼，由维齐尔阿明辅政'),
    ('R009682', GRA, MON, SULT, 'Muhammad IX', '穆罕默德九世', 1419, 1427, X, X, C, 'first reign; came to power by a coup with the Banu Sarraj', '第一次在位；借萨拉吉家族发动政变上台'),
    ('R009683', GRA, MON, SULT, 'Muhammad VIII', '穆罕默德八世', 1427, 1430, X, X, C, 'second reign (9 January 1427 – March 1430; the legacy end 1429 corrected)', '第二次在位（1427年1月9日—1430年3月；旧数据止年1429年已改正）'),
    ('R009684', GRA, MON, SULT, 'Muhammad IX', '穆罕默德九世', 1430, 1431, X, X, C, 'second reign; fled the Alhambra (December 1431)', '第二次在位；逃离阿尔罕布拉（1431年12月）'),
    ('R009685', GRA, MON, SULT, 'Yusuf IV', '优素福四世', 1432, 1432, X, X, C, 'January–April 1432, with John II of Castile\'s backing and as his vassal', '1432年1—4月，得卡斯蒂利亚之胡安二世支持并为其藩属'),
    ('R009686', GRA, MON, SULT, 'Muhammad IX', '穆罕默德九世', 1432, 1445, X, X, C, 'third reign; abdicated (1445)', '第三次在位；退位（1445年）'),
    ('R009687', GRA, MON, SULT, 'Yusuf V', '优素福五世', 1445, 1446, X, X, C, 'traditionally Muhammad X "el Cojo" in the Castilian chronicles; identified as Yusuf V from Ibn Asim\'s Junnat al-Rida', '卡斯蒂利亚编年史中传统上称穆罕默德十世“跛者”；据伊本·阿西姆《满意之园》证为优素福五世'),
    ('R009688', GRA, MON, SULT, 'Ismail III', '伊斯梅尔三世', 1446, 1447, X, X, C, 'took Granada early in 1446 (DBE "Ismail III")', '1446年初取格拉纳达（西班牙传记大辞典“伊斯梅尔三世”）'),
    ('R009689', GRA, MON, SULT, 'Muhammad IX', '穆罕默德九世', 1447, 1453, X, X, C, 'fourth reign, from 1447 (the legacy start 1448 corrected); died July 1453', '第四次在位，自1447年起（旧数据起年1448年已改正）；1453年7月卒'),
    ('R009690', GRA, MON, SULT, 'Muhammad X', '穆罕默德十世', 1453, 1454, X, X, C, 'al-Saghir; heir designated by Muhammad IX', '“小者”；穆罕默德九世所定之继承人'),
    ('R009691', GRA, MON, SULT, 'Abu Nasr Sa\'d', '阿布·纳斯尔·赛义德', 1454, 1455, X, X, C, 'first reign, backed by Henry IV of Castile', '第一次在位，得卡斯蒂利亚之恩里克四世支持'),
    ('R009692', GRA, MON, SULT, 'Muhammad X', '穆罕默德十世', 1455, 1455, X, X, C, 'second reign, early to late 1455', '第二次在位，1455年初至年末'),
    ('R009693', GRA, MON, SULT, 'Abu Nasr Sa\'d', '阿布·纳斯尔·赛义德', 1455, 1462, X, X, C, 'second reign', '第二次在位'),
    ('R009694', GRA, MON, SULT, 'Ismail IV', '伊斯梅尔四世', 1462, 1463, X, X, C, 'proclaimed about September 1462, expelled late 1462 or early 1463', '约1462年9月被拥立，1462年末或1463年初被逐'),
    ('R009695', GRA, MON, SULT, 'Abu Nasr Sa\'d', '阿布·纳斯尔·赛义德', 1463, 1464, X, X, C, 'third reign; deposed by his son (September 1464)', '第三次在位；为其子所废（1464年9月）'),
    ('R009696', GRA, MON, SULT, 'Abu l-Hasan Ali', '阿布·哈桑·阿里', 1464, 1482, X, X, C, 'Muley Hacén; first reign', '穆莱·哈桑；第一次在位'),
    ('R009697', GRA, MON, SULT, 'Muhammad XI', '穆罕默德十一世', 1482, 1483, X, X, C, 'Boabdil; first reign; captured at Lucena (April 1483)', '博阿卜迪勒；第一次在位；于卢塞纳被俘（1483年4月）'),
    ('R009698', GRA, MON, SULT, 'Abu l-Hasan Ali', '阿布·哈桑·阿里', 1483, 1485, X, X, C, 'second reign, recalled by the notables', '第二次在位，为显贵召回'),
    ('R009699', GRA, MON, SULT, 'Muhammad XII', '穆罕默德十二世', 1485, 1487, X, X, C, 'al-Zagal; proclaimed in Granada (1485)', '扎加勒；于格拉纳达被拥立（1485年）'),
    ('R009700', GRA, MON, SULT, 'Muhammad XI', '穆罕默德十一世', 1487, 1492, X, X, C, 'Boabdil; second reign, holding Granada as a tributary of the Catholic Monarchs; surrendered it (2 January 1492)', '博阿卜迪勒；第二次在位，以天主教双王纳贡者身份据格拉纳达；1492年1月2日献城'),
    (None, GRA, RIV, SULT, 'Yusuf V', '优素福五世', 1446, 1447, X, X, PR, 'resisted Ismail III from Almería until his death (1447)', '自阿尔梅里亚抗拒伊斯梅尔三世至其卒（1447年）'),
    (None, GRA, RIV, SULT, 'Muhammad XI', '穆罕默德十一世', 1486, 1487, X, X, PR, 'Boabdil, released as a Castilian vassal, held Loja and the Albaicín against al-Zagal (the list: second reign 1486–1492)', '博阿卜迪勒以卡斯蒂利亚藩属身份获释，据洛哈与阿尔拜辛抗拒扎加勒（列表：第二次在位1486—1492年）'),
    (None, GRA, RIV, SULT, 'Muhammad XII', '穆罕默德十二世', 1487, 1489, X, X, C, 'al-Zagal held Guadix, Baza and Almería after Boabdil took Granada, until he surrendered them (December 1489)', '博阿卜迪勒取格拉纳达后扎加勒据瓜迪克斯、巴萨与阿尔梅里亚，至其献地（1489年12月）'),
    # --- Banu Ghaniya (8 legacy rows; Bosworth and the enwiki list after Baadj; the rows inside the dependency gap deleted, D6 a)
    ('R007679', BGH, MON, EMIR, 'Muhammad ibn Ali ibn Ghaniya', '穆罕默德·伊本·阿里·伊本·加尼亚', 1147, 1156, X, CI, C, 'governor for the Almoravids from 1126, independent from 1147; deposed in a palace coup (Bosworth 550/1155)', '1126年起为穆拉比特总督，1147年起独立；为宫廷政变所废（博斯沃思：伊历550年/1155年）', BOS),
    (None, BGH, MON, EMIR, 'Abdallah ibn Muhammad', '阿卜杜拉·伊本·穆罕默德', 1155, 1155, X, X, DI, 'may have ruled briefly after his father (Bosworth 550/1155); Baadj: the events are unclear', '或于其父之后短暂在位（博斯沃思：伊历550年/1155年）；巴阿吉：事件不明', BOS),
    ('R007680', BGH, MON, EMIR, 'Ishaq ibn Muhammad', '伊沙克·伊本·穆罕默德', 1156, 1183, CI, X, C, 'Abu Ibrahim; died on a corsair expedition (1183)', '阿布·易卜拉欣；于海盗远征中卒（1183年）', BOS),
    ('R007681', BGH, MON, EMIR, 'Muhammad ibn Ishaq', '穆罕默德·伊本·伊沙克', 1183, 1184, X, X, C, 'accepted Almohad suzerainty and was deposed by the Almoravid chiefs (Bosworth 579/1183)', '接受穆瓦希德宗主权，为穆拉比特首领所废（博斯沃思：伊历579年/1183年）', BOS),
    ('R007682', BGH, MON, EMIR, 'Ali ibn Ishaq', '阿里·伊本·伊沙克', 1184, 1185, X, X, C, 'repelled the Almohad fleet and invaded Ifriqiya (November 1184); the Almohads retook the islands in his absence (1185)', '击退穆瓦希德舰队并入侵伊夫里基亚（1184年11月）；其离岛期间穆瓦希德王朝复取诸岛（1185年）', BOS),
    ('R007686', BGH, MON, EMIR, 'Abdallah ibn Ishaq', '阿卜杜拉·伊本·伊沙克', 1187, 1203, CI, X, C, 'retook Majorca (c. 1187), killed in the Almohad conquest (1203)', '复取马略卡（约1187年），于穆瓦希德征服中被杀（1203年）', BOS),
    # --- Zaragoza at Rueda (D2 a)
    ('R007659', ZAR, MON, EMIR, 'Abd al-Malik Imad al-Dawla', '阿卜杜勒-马利克·伊马德·道莱', 1110, 1130, X, X, C, 'at Zaragoza January–June 1110, at Rueda de Jalón 1110–1130 (DBE); died July–August 1130', '1110年1—6月于萨拉戈萨，1110—1130年于哈隆河畔鲁埃达（西班牙传记大辞典）；1130年7—8月卒'),
    (None, ZAR, MON, EMIR, 'Ahmad Sayf al-Dawla', '艾哈迈德·赛夫·道莱', 1130, 1131, X, X, PR, 'Zafadola; surrendered Rueda to Alfonso VII and became his vassal (1131)', '扎法多拉；以鲁埃达交与阿方索七世并为其藩属（1131年）'),
    # --- Ibn Rashiq's Murcia
    (None, IRM, MON, EMIR, 'Abd al-Rahman ibn Rashiq', '阿卜杜勒-拉赫曼·伊本·拉希克', 1081, 1088, CI, X, PR, 'al-Qushayri; drove out Ibn Ammar, removed by Yusuf ibn Tashfin at Aledo (1088)', '古沙伊里；逐伊本·阿马尔，于阿莱多为优素福·伊本·塔什芬所除（1088年）'),
    # --- El Cid's Valencia
    (None, CID, MON, LORD, 'Rodrigo Díaz de Vivar', '罗德里戈·迪亚斯·德比瓦尔', 1094, 1099, X, X, C, 'El Cid, the Campeador; entered Valencia 15 June 1094, died 10 July 1099 (Britannica)', '熙德，“斗士”；1094年6月15日入巴伦西亚，1099年7月10日卒（不列颠百科）'),
    (None, CID, MON, LADY, 'Jimena Díaz', '希梅娜·迪亚斯', 1099, 1102, X, X, C, 'El Cid\'s widow; evacuated the city (May 1102)', '熙德之遗孀；撤离该城（1102年5月）'),
    # --- Valencia and Murcia (second taifa)
    (None, VMU, MON, RAIS, 'Marwan ibn Abd al-Aziz', '马尔万·伊本·阿卜杜勒-阿齐兹', 1145, 1145, X, X, PR, 'the qadi, made ra\'is by the soldiers (March 1145) and deposed when he could not pay them', '卡迪，为士兵拥为赖伊斯（1145年3月），因无力支饷被废'),
    (None, VMU, MON, EMIR, 'Abd Allah ibn Iyad', '阿卜杜拉·伊本·伊亚德', 1145, 1147, X, X, PR, 'commander of the Andalusi soldiers; killed fighting the Banu Jumayl (August 1147)', '安达卢斯士兵之统领；与朱迈勒家族交战阵亡（1147年8月）'),
    (None, VMU, MON, EMIR, 'Ahmad Sayf al-Dawla', '艾哈迈德·赛夫·道莱', 1146, 1146, X, X, PR, 'Zafadola, the Hudid, called in by Ibn Iyad (January 1146) with a caliphal claim; killed near Albacete (5 February 1146)', '胡德家族之扎法多拉，为伊本·伊亚德所迎（1146年1月），自称哈里发；于阿尔瓦塞特附近战死（1146年2月5日）'),
    (None, VMU, RIV, EMIR, 'Abd Allah ibn Faraj al-Thaghri', '阿卜杜拉·伊本·法拉吉·萨格里', 1147, 1147, X, X, DI, 'disputed Murcia with Ibn Mardanish after Ibn Iyad\'s death (eswiki; Bosworth in enwiki: 1146)', '伊本·伊亚德卒后与伊本·马尔达尼什争穆尔西亚（西班牙文维基；英文维基所引博斯沃思作1146年）'),
    (None, VMU, MON, EMIR, 'Muhammad ibn Mardanish', '穆罕默德·伊本·马尔达尼什', 1147, 1172, X, X, C, 'the Wolf King (rex Lupus); died 28 March 1172', '狼王（rex Lupus）；1172年3月28日卒', BR_MAR),
    # --- Mértola
    (None, MER, MON, IMAM, 'Ibn Qasi', '伊本·卡西', 1144, 1145, X, X, PR, 'Abu l-Qasim Ahmad ibn al-Husayn; imam and Mahdi claimant; killed by his followers (1151)', '阿布·卡西姆·艾哈迈德·伊本·侯赛因；伊玛目，自称马赫迪；为其追随者所杀（1151年）', ULIS),
    # --- Córdoba
    (None, COR2, MON, EMIR, 'Ahmad ibn Hamdin', '艾哈迈德·伊本·哈姆丁', 1145, 1146, X, X, PR, 'the qadi of Córdoba, proclaimed emir; expelled by Yahya ibn Ghaniya (February 1146)', '科尔多瓦之卡迪，被拥为埃米尔；为叶海亚·伊本·加尼亚所逐（1146年2月）'),
    # --- Niebla (Bitrujids)
    (None, NIE2, MON, EMIR, 'Yusuf al-Bitruji', '优素福·比特鲁吉', 1144, 1150, X, CI, PR, 'governor of Niebla, joined Ibn Qasi (1144); also lord of Tejada from 1146; died 1150 (enwiki)', '涅夫拉总督，响应伊本·卡西（1144年）；1146年起兼特哈达领主；1150年卒（英文维基）'),
    (None, NIE2, MON, EMIR, 'Al-Wahbi', '瓦赫比', 1150, 1150, FL, FL, DI, 'known only by name, last ruler before the Almohad conquest', '仅知其名，穆瓦希德征服前之末代统治者'),
    # --- Málaga (Banu Hassun)
    (None, MAL2, MON, EMIR, 'Abu l-Hakam al-Husayn ibn Hassun', '阿布·哈卡姆·侯赛因·伊本·哈松', 1145, 1153, X, X, PR, 'the qadi; killed himself when the Almohads took Málaga (1153)', '卡迪；穆瓦希德王朝取马拉加时自尽（1153年）', BOSCH),
    # --- Guadix and Baza
    (None, GUA, MON, EMIR, 'Ahmad ibn Muhammad ibn Malhan', '艾哈迈德·伊本·穆罕默德·伊本·马勒罕', 1145, 1151, X, X, PR, 'al-Mu\'ayyad', '穆阿耶德'),
    # --- Murcia (Banu Hud)
    (None, MUH, MON, AMM, 'Ibn Hud', '伊本·胡德', 1228, 1238, X, X, C, 'Muhammad ibn Yusuf ibn Hud al-Mutawakkil; Amir al-Mu\'minin under the Abbasids; killed at Almería (January 1238)', '穆罕默德·伊本·优素福·伊本·胡德·穆塔瓦基勒；奉阿拔斯而称信士的长官；于阿尔梅里亚遇害（1238年1月）', BR_IHUD),
    (None, MUH, MON, EMIR, 'Al-Wathiq', '瓦希格', 1238, 1238, X, X, C, 'Abu Bakr Muhammad ibn Muhammad, Ibn Hud\'s son; deposed by Ibn Khattab (August 1238); restored 1264 under the protectorate', '阿布·伯克尔·穆罕默德·伊本·穆罕默德，伊本·胡德之子；为伊本·哈塔卜所废（1238年8月）；1264年于保护国下复位'),
    (None, MUH, MON, EMIR, 'Aziz ibn Khattab', '阿齐兹·伊本·哈塔卜', 1238, 1239, X, X, PR, 'Diya al-Dawla, a faqih and scholar of Murcia; overthrown by a coup (April 1239)', '迪亚·道莱，穆尔西亚之教法学家与学者；为政变所推翻（1239年4月）'),
    (None, MUH, MON, EMIR, 'Zayyan ibn Mardanish', '宰扬·伊本·马尔达尼什', 1239, 1241, X, X, C, 'the former king of Valencia, given Murcia by a coup; deposed (1241)', '前巴伦西亚国王，经政变得穆尔西亚；被废（1241年）'),
    (None, MUH, MON, EMIR, 'Baha al-Dawla Muhammad ibn Hud', '巴哈·道莱·穆罕默德·伊本·胡德', 1241, 1243, X, X, C, 'Ibn Hud\'s uncle; signed the Treaty of Alcaraz (1243) and stayed king of Murcia under the protectorate to about 1260', '伊本·胡德之叔；签订《阿尔卡拉斯条约》（1243年），于保护国下仍为穆尔西亚国王至约1260年'),
    # --- Valencia (Zayyan)
    (None, VAZ, MON, EMIR, 'Zayyan ibn Mardanish', '宰扬·伊本·马尔达尼什', 1229, 1238, X, X, C, 'surrendered Valencia to James I (September 1238); later in Murcia and at Alicante; died at Tunis (1270)', '以巴伦西亚降于海梅一世（1238年9月）；后在穆尔西亚与阿利坎特；卒于突尼斯（1270年）', 'rah_dbe_zayyan'),
    # --- Niebla (Ibn Mahfuz)
    (None, NIEM, MON, EMIR, 'Shu\'ayb ibn Mahfuz', '舒阿伊卜·伊本·马赫富兹', 1234, 1262, X, X, C, 'Alfonso X\'s vassal from 1253; withdrew to Seville after the conquest (1262)', '1253年起为阿方索十世之藩属；征服后退居塞维利亚（1262年）', GSJ),
    # --- Menorca
    (None, MEN, MON, QADI, 'Abu Abd Allah Muhammad', '阿布·阿卜杜拉·穆罕默德', 1231, 1234, X, X, PR, 'the qadi who signed the Treaty of Capdepera (17 June 1231)', '签订《卡普德佩拉条约》之卡迪（1231年6月17日）', TMH),
    (None, MEN, MON, RAIS, 'Abu Uthman Said ibn Hakam', '阿布·奥斯曼·赛义德·伊本·哈卡姆', 1234, 1282, X, X, C, 'al-Qurashi; took power by force (July 1234); died 9 January 1282', '古莱氏；以武力夺权（1234年7月）；1282年1月9日卒'),
    (None, MEN, MON, RAIS, 'Abu Umar ibn Said', '阿布·欧麦尔·伊本·赛义德', 1282, 1287, X, X, C, 'deported to Barbary after the conquest (1287)', '征服后被流放至柏柏里（1287年）')]
LEGR = {r['ruler_id'] for p_ in (GRA, BGH) for r in d.rulers(p_)}
assert len(LEGR) == 42, len(LEGR)
DEL = {'R007683': 'Abu al-Zubayr 1184–1185: in neither Bosworth\'s nor the enwiki list of the Balearic amirs (Baadj); the Almohads retook the islands in 1185 (D6 a)',
       'R007684': 'Muhammad ibn Ishaq\'s reinstatement of 1185 under Almohad suzerainty falls in the dependency gap 1185–1187 (D6 a): rulers during a gap are not listed (§3.3a)',
       'R007685': 'Tashfin ibn Ishaq, amir under Almohad suzerainty 1185–1187, falls in the dependency gap (D6 a): rulers during a gap are not listed (§3.3a)'}
for rid, why in DEL.items():
    d.delete_ruler(rid, reason=why, source=SRC_BG)
USED, N_ADD, N_SET = set(DEL), 0, 0
for row in ROWS:
    rid, pol, role, title, en, zh, s, e, sp, ep, cert, cen, czh = row[:13]
    src = SRCR[pol] + (';' + row[13] if len(row) > 13 and row[13] not in SRCR[pol].split(';') else '')
    rng, rng_zh = yr(s, e, sp, ep), yr_zh(s, e, sp, ep)
    nen = f'enwiki "{LIST[pol]}": {rng}' + (f'; {cen}' if cen else '')
    nzh = f'英文维基“{LIST_ZH[pol]}”：{rng_zh}' + (f'；{czh}' if czh else '')
    if pol == IRM:
        nen, nzh = f'eswiki "Taifa de Murcia": {rng}' + (f'; {cen}' if cen else ''), f'西班牙文维基“穆尔西亚泰法”：{rng_zh}' + (f'；{czh}' if czh else '')
    f = dict(role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
             is_acting='false', certainty=cert, note_en=nen, note_zh=nzh)
    if rid:
        assert (rid in LEGR or rid == 'R007659') and rid not in USED, rid
        assert next(r for r in d.t['rulers'] if r['ruler_id'] == rid)['polity_id'] == pol, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid); N_SET += 1
    else:
        d.add_ruler(pol, source=src, **f); N_ADD += 1
assert LEGR <= USED, sorted(LEGR - USED)

# ------------------------------------------------------------------ 4. attributes (§7): the legacy undated rows replaced by dated rows
for p_ in (GRA, BGH):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == p_]:
        d.delete_attribute(p_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
ETH = {'ar': ('eth.arab', C), 'ar?': ('eth.arab', PR), 'be': ('eth.berber', C), 'hr': ('eth.hispano_roman', PR), 'cas': ('eth.hispano_roman', C)}
ETN = {'ar': ('An Arab ruling house', '阿拉伯统治家族'), 'ar?': ('A ruling house of Arab descent (claimed)', '自称阿拉伯血统之统治家族'),
       'be': ('A Berber ruling house (Massufa Sanhaja; no single Berber people coded)', '柏柏尔统治家族（马苏法—桑哈贾；不另分具体柏柏尔民族）'),
       'hr': ('A muwallad house of Hispano-Roman descent', '西班牙—罗马血统之穆瓦拉德家族'), 'cas': ('A Castilian lord and his household', '卡斯蒂利亚领主及其家臣')}
GOV = {'gov.mon': ('A hereditary emirate or sultanate: the ruler\'s coinage and the Friday prayer, under the nominal name of the Abbasid caliph where recited', '世袭埃米尔国或苏丹国：统治者铸币并主持主麻祈祷，或奉阿拔斯哈里发之虚名'),
       'gov.rep.oligarchic': ('Government of the community by its qadi and notables', '由卡迪与显贵治理之社群'),
       'gov.theocracy': ('Rule of a Sufi imam claiming the authority of the Mahdi', '自称马赫迪权威之苏菲伊玛目之统治'),
       'gov.mon.lord': ('Rule of a conquering lord and his widow', '征服者领主及其遗孀之统治')}
M_ = 'gov.mon'
def BASIC(pid_, spans, ruling, cap, gov, src, christian=False):
    """spans = [(a, b)]; ruling = [(code, a, b)], cap = [(place, a, b, note_en, note_zh, cert)], gov = [(gov_id, a, b)]; first row of each attribute primary (V8)."""
    for j, (a_, b_) in enumerate(spans):
        pr = T if j == 0 else F
        if christian:
            A(pid_, 'language', 'lang.latin', 'official', a_, b_, 'Latin, the language of El Cid\'s charters (the cathedral endowment of 1098)', '拉丁语，熙德特许状之语言（1098年主教座堂捐赠书）', primary=pr, src=src)
            A(pid_, 'language', 'lang.arabic', 'majority', a_, b_, 'Andalusi Arabic, the language of most of the city\'s people', '安达卢斯阿拉伯语，城中多数居民之语言', cert=PR, primary=F, src=src)
            A(pid_, 'religion', 'rel.catholicism', 'official', a_, b_, 'Latin Christianity; the mosque made a cathedral under bishop Jerome', '拉丁基督教；清真寺改为主教座堂，杰罗姆任主教', primary=pr, src=src)
            A(pid_, 'religion', 'rel.sunni_islam', 'majority', a_, b_, 'The Muslim majority of the city and the huerta', '城市与平原之穆斯林多数', cert=PR, primary=F, src=src)
        else:
            A(pid_, 'language', 'lang.classical_arabic', 'official', a_, b_, 'Classical Arabic, the language of the court, the chancery and the coins', '古典阿拉伯语，宫廷、文书与钱币之语言', primary=pr, src=src)
            A(pid_, 'language', 'lang.arabic', 'majority', a_, b_, 'Andalusi Arabic, the spoken language (Andalusi Romance was fading)', '安达卢斯阿拉伯语，口语（安达卢斯罗曼语渐衰）', cert=PR, primary=F, src=src)
            A(pid_, 'religion', 'rel.sunni_islam', 'official', a_, b_, 'Sunni Islam of the Maliki school', '马立克学派逊尼派伊斯兰教', primary=pr, src=src)
    for i, (k, a, b) in enumerate(ruling):
        A(pid_, 'ethnic_group', ETH[k][0], 'ruling', a, b, ETN[k][0], ETN[k][1], cert=ETH[k][1], primary=T if i == 0 else F, src=src)
    for i, (g, a, b) in enumerate(gov):
        gid = 'gov.mon' if g == 'gov.mon.lord' else g
        A(pid_, 'government_type', gid, '', a, b, GOV[g][0], GOV[g][1], primary=T if i == 0 else F, src=src)
    for i, (pl, a, b, cen, czh, ce) in enumerate(cap):
        A(pid_, 'capital', pl, 'seat', a, b, cen, czh, cert=ce, primary=T if i == 0 else F, src=src)
def one(pid_, s, e, k, pl, plen, plzh, src, gov=None):
    BASIC(pid_, [(s, e)], [(k, s, e)] if k else [], [(pl, s, e, plen, plzh, C)], gov or [(M_, s, e)], src)
BASIC(GRA, [(1232, 1492)], [('ar', 1232, 1492)],
      [('place.arjona', 1232, 1238, 'Arjona, where Muhammad I was proclaimed (1232), with Jaén', '阿尔霍纳，穆罕默德一世被拥立之地（1232年），连同哈恩', PR),
       ('place.granada', 1238, 1492, 'Granada and the Alhambra, from Muhammad I\'s entry (1238)', '格拉纳达与阿尔罕布拉宫，自穆罕默德一世入城（1238年）起', C)],
      [(M_, 1232, 1492)], SRC_GRA)
BASIC(BGH, [(1147, 1185), (1187, 1203)], [('be', 1147, 1185), ('be', 1187, 1203)],
      [('place.palma', 1147, 1185, 'Madina Mayurqa (Palma)', '马尤尔卡城（帕尔马）', C), ('place.palma', 1187, 1203, 'Madina Mayurqa (Palma)', '马尤尔卡城（帕尔马）', C)],
      [(M_, 1147, 1185), (M_, 1187, 1203)], SRC_BG)
one(IRM, 1081, 1088, 'ar', 'place.murcia', 'Murcia', '穆尔西亚', SRC_IR)
BASIC(CID, [(1094, 1102)], [('cas', 1094, 1102)], [('place.valencia', 1094, 1102, 'Valencia', '巴伦西亚', C)], [('gov.mon.lord', 1094, 1102)], SRC_CID, christian=True)
BASIC(VMU, [(1145, 1172)], [('hr', 1147, 1172)],
      [('place.valencia', 1145, 1147, 'Valencia, Ibn Iyad\'s seat', '巴伦西亚，伊本·伊亚德之驻地', C), ('place.murcia', 1147, 1172, 'Murcia, Ibn Mardanish\'s capital; Valencia under his brother Yusuf', '穆尔西亚，伊本·马尔达尼什之都；巴伦西亚由其弟优素福治理', C)],
      [(M_, 1145, 1172)], SRC_VM)
one(MER, 1144, 1145, 'hr', 'place.mertola', 'Mértola', '梅尔托拉', SRC_MER, gov=[('gov.theocracy', 1144, 1145)])
one(COR2, 1145, 1146, 'ar?', 'place.cordoba', 'Córdoba', '科尔多瓦', SRC_COR)
one(NIE2, 1144, 1150, 'ar?', 'place.niebla', 'Niebla', '涅夫拉', SRC_NIE)
one(MAL2, 1145, 1153, 'ar', 'place.malaga', 'Málaga', '马拉加', SRC_MAL)
one(GUA, 1145, 1151, '', 'place.guadix', 'Guadix', '瓜迪克斯', SRC_GUA)
one(MUH, 1228, 1243, 'ar', 'place.murcia', 'Murcia and its Alcázar Menor', '穆尔西亚及其小阿尔卡萨宫', SRC_MUH)
d.add_attribute(MUH, 'ethnic_group', 'eth.hispano_roman', 'ruling', start='1239', end='1241', is_primary=F, certainty=PR, note_en='Zayyan ibn Mardanish, of a muwallad house', note_zh='宰扬·伊本·马尔达尼什，出自穆瓦拉德家族', source=SRC_MUH)
one(VAZ, 1229, 1238, 'hr', 'place.valencia', 'Valencia', '巴伦西亚', SRC_VAZ)
one(NIEM, 1234, 1262, 'ar?', 'place.niebla', 'Niebla', '涅夫拉', SRC_NIEM)
BASIC(MEN, [(1231, 1287)], [('ar', 1234, 1287)], [('place.ciutadella', 1231, 1287, 'Madina Manurqa (Ciutadella)', '梅诺卡城（休达德拉）', C)],
      [('gov.rep.oligarchic', 1231, 1234), (M_, 1234, 1287)], SRC_MEN)

# ------------------------------------------------------------------ 5. names and relations
d.add_name(GRA, 'historiographic', 'Nasrid Kingdom of Granada', '纳斯尔王朝格拉纳达王国', source=SRC_GRA, note_en='Spanish "Reino nazarí de Granada"', note_zh='西班牙语“纳斯尔王朝格拉纳达王国”')
d.add_name(BGH, 'historiographic', 'Second Taifa of Majorca', '第二次马略卡泰法', source=W + ';' + ES, note_en='eswiki "Segunda Taifa de Mallorca"; enwiki "Taifa of Majorca": the second taifa (1147–1203)', note_zh='西班牙文维基“第二次马略卡泰法”；英文维基“马略卡泰法”：第二次泰法（1147—1203年）')
d.add_name(VMU, 'historiographic', 'Emirate of Ibn Mardanish', '伊本·马尔达尼什埃米尔国', start=1147, end=1172, source=SRC_VM, note_en='The "Wolf King\'s" state in Sharq al-Andalus (EI3: an amirate covering the Valencian and Murcian Sharq al-Andalus)', note_zh='东安达卢斯之“狼王”国家（《伊斯兰百科全书》第三版：统辖巴伦西亚与穆尔西亚之东安达卢斯埃米尔国）')
d.add_name(CID, 'alternative', 'Principality of Valencia', '巴伦西亚公国', source=W, note_en='enwiki: "The Lordship or Principality of Valencia"', note_zh='英文维基：“巴伦西亚领地或公国”')
REL = [((BGH, ALMOR, 'split_from'), dict(start='1147', certainty=C, source=SRC_BG, note_en='The governor of the Balearics ruled on his own after the fall of Marrakesh', note_zh='马拉喀什陷落后巴利阿里总督自主统治')),
       ((BGH, ALMOH, 'merged_into'), dict(start='1203', certainty=C, source=SRC_BG, note_en='Conquered by the Almohads', note_zh='为穆瓦希德王朝所征服')),
       ((GRA, MUH, 'split_from'), dict(start='1232', certainty=C, source=SRC_GRA + ';' + ES, note_en='Muhammad I rose at Arjona against Ibn Hud', note_zh='穆罕默德一世于阿尔霍纳起兵反伊本·胡德')),
       ((GRA, CASTC, 'vassal_of'), dict(start='1246', end='1492', certainty=PR, source=SRC_GRA, note_en='The vassalage of the Treaty of Jaén, "though often ignored, remained in force until the kingdom\'s disappearance" (Britannica); tribute and homage, no failure under I5', note_zh='《哈恩条约》之藩属关系，“虽常被忽视，然存续至王国灭亡”（不列颠百科）；纳贡与臣服，依I5不构成不符')),
       ((GRA, CASTC, 'merged_into'), dict(start='1492', certainty=C, source=SRC_GRA, note_en='Granada surrendered to the Catholic Monarchs', note_zh='格拉纳达降于天主教双王')),
       ((IRM, SEV, 'split_from'), dict(start='1081', certainty=PR, source=SRC_IR, note_en='Seville\'s general held Murcia on his own', note_zh='塞维利亚将领自主据穆尔西亚')),
       ((IRM, SEV, 'merged_into'), dict(start='1088', certainty=PR, source=SRC_IR, note_en='Yusuf ibn Tashfin handed Ibn Rashiq and Murcia to al-Mu\'tamid', note_zh='优素福·伊本·塔什芬以伊本·拉希克与穆尔西亚交与穆阿台米德')),
       ((CID, ALMOR, 'merged_into'), dict(start='1102', certainty=C, source=SRC_CID, note_en='The Almoravids occupied Valencia after Jimena\'s evacuation', note_zh='希梅娜撤离后穆拉比特王朝占据巴伦西亚')),
       ((VMU, ALMOH, 'merged_into'), dict(start='1172', certainty=C, source=SRC_VM, note_en='Hilal ibn Mardanish surrendered Murcia to the Almohads', note_zh='希拉勒·伊本·马尔达尼什以穆尔西亚降于穆瓦希德王朝')),
       ((GUA, VMU, 'merged_into'), dict(start='1151', certainty=PR, source=SRC_GUA, note_en='Taken by Ibn Mardanish', note_zh='为伊本·马尔达尼什所取')),
       ((COR2, ALMOR, 'merged_into'), dict(start='1146', certainty=PR, source=SRC_COR, note_en='Retaken by the Almoravid governor Yahya ibn Ghaniya', note_zh='为穆拉比特总督叶海亚·伊本·加尼亚所复取')),
       ((NIE2, ALMOH, 'merged_into'), dict(start='1150', certainty=PR, source=SRC_NIE, note_en='Conquered by the Almohads', note_zh='为穆瓦希德王朝所征服')),
       ((MAL2, ALMOH, 'merged_into'), dict(start='1153', certainty=PR, source=SRC_MAL, note_en='Conquered by the Almohads', note_zh='为穆瓦希德王朝所征服')),
       ((VAZ, ARAC, 'merged_into'), dict(start='1238', certainty=C, source=SRC_VAZ, note_en='Valencia surrendered to James I', note_zh='巴伦西亚降于海梅一世')),
       ((NIEM, CASTC, 'vassal_of'), dict(start='1253', end='1262', certainty=PR, source=SRC_NIEM, note_en='Ibn Mahfuz did homage and paid tribute to Alfonso X (Ph2 d)', note_zh='伊本·马赫富兹臣服并向阿方索十世纳贡（Ph2 d）')),
       ((NIEM, CASTC, 'merged_into'), dict(start='1262', certainty=C, source=SRC_NIEM, note_en='Conquered by Alfonso X', note_zh='为阿方索十世所征服')),
       ((MEN, ARAC, 'vassal_of'), dict(start='1231', end='1276', certainty=C, source=SRC_MEN, note_en='The Treaty of Capdepera: lordship and tribute, self-government kept', note_zh='《卡普德佩拉条约》：宗主权与贡赋，保有自治')),
       ((MEN, MAJK, 'vassal_of'), dict(start='1276', end='1286', certainty=PR, source=SRC_MEN, note_en='James I\'s testament gave the vassalage to the Kingdom of Majorca', note_zh='海梅一世之遗嘱以此藩属关系归马略卡王国')),
       ((MEN, ARAC, 'vassal_of'), dict(start='1286', end='1287', certainty=PR, source=SRC_MEN, note_en='Alfonso III took Majorca from his uncle (1285–1286)', note_zh='阿方索三世自其叔手中取马略卡（1285—1286年）')),
       ((MEN, ARAC, 'merged_into'), dict(start='1287', certainty=C, source=SRC_MEN, note_en='Conquered by Alfonso III', note_zh='为阿方索三世所征服'))]
for p_, y in ((VMU, 1145), (MER, 1144), (COR2, 1145), (NIE2, 1144), (MAL2, 1145), (GUA, 1145)):
    REL.append(((p_, ALMOR, 'split_from'), dict(start=str(y), certainty=PR, source=W, note_en='Arose in the revolts against the Almoravids (1144–1145)', note_zh='于反穆拉比特王朝之诸叛（1144—1145年）中兴起')))
for p_, y in ((MUH, 1228), (VAZ, 1229), (NIEM, 1234), (MEN, 1231)):
    REL.append(((p_, ALMOH, 'split_from'), dict(start=str(y), certainty=PR, source=W, note_en='Arose as Almohad rule collapsed in al-Andalus (1228–1234)', note_zh='于穆瓦希德王朝在安达卢斯之统治崩溃时（1228—1234年）兴起')))
for args, kw in REL:
    d.add_relation(*args, **kw)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
ALL = (GRA, BGH) + tuple(NEW)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def MG(a, ay, name, yrs, p, py, pen='the taifa', pzh='该泰法'):
    return M(a, ay, f'Cliopatria "{name}" {yrs}', f'Cliopatria“{name}”{yrs}年', p, py, pen, pzh, **G)
NG = 'the Nasrid kingdom'
NGZ = '纳斯尔王国'
MEAS = {
  GRA: [MG(31.5, 1241, 'Emirate of Granada', '1241–1249', 0.4, 1241, 'with Jaén', '含哈恩'),
        MG(31.4, 1250, 'Emirate of Granada', '1250–1293', 0.35, 1250, NG, NGZ),
        MG(31.1, 1300, 'Emirate of Granada', '1294–1332', 0.35, 1300, NG, NGZ),
        MG(28.1, 1360, 'Emirate of Granada', '1352–1362', 0.3, 1360, NG, NGZ),
        MG(28, 1405, 'Emirate of Granada', '1402–1414', 0.3, 1405, NG, NGZ),
        MG(27.3, 1450, 'Emirate of Granada', '1440–1462', 0.3, 1450, NG, NGZ),
        MG(26.1, 1470, 'Emirate of Granada', '1463–1486', 0.3, 1470, NG, NGZ),
        MG(13, 1488, 'Emirate of Granada', '1487–1491', 0.2, 1488, 'the remnant after Málaga and Baza', '失马拉加与巴萨后之残余')],
  BGH: [M(5, 1160, 'Majorca, Menorca and Ibiza; Cliopatria draws no layer', '马略卡、梅诺卡与伊维萨；Cliopatria无图层', 0.06, 1160, 'the islands', '诸岛'),
        M(5, 1195, 'Majorca, Menorca and Ibiza', '马略卡、梅诺卡与伊维萨', 0.05, 1195, 'the islands', '诸岛')],
  IRM: [MG(6.3, 1082, 'Taifa of Murcia', '1066–1084', 0.05, 1082)],
  CID: [MG(11.8, 1095, 'Taifa of Valencia', '1094–1098', 0.08, 1095, 'Valencia and its huerta', '巴伦西亚及其平原')],
  VMU: [M(25, 1146, 'Valencia and Murcia; estimate', '巴伦西亚与穆尔西亚；估计', 0.4, 1146, 'the two coras', '两郡'),
        MG(77.9, 1160, 'Taifa of Murcia', '1152–1168', 0.8, 1160, 'Sharq al-Andalus with Jaén', '东安达卢斯连同哈恩')],
  MER: [M(5, 1145, 'Mértola with the Muridun\'s allies; estimate', '梅尔托拉连同穆里敦之盟友；估计', 0.03, 1145, 'the Gharb under Ibn Qasi', '伊本·卡西治下之西部')],
  COR2: [M(10, 1145, 'Córdoba and its countryside; estimate (Cliopatria\'s 1147–1151 layer, 15.3, after the polity)', '科尔多瓦及其乡村；估计（Cliopatria 1147—1151年图层为15.3，晚于本政权）', 0.1, 1145, 'the city and countryside', '城市与乡村')],
  NIE2: [M(3.8, 1148, 'Cliopatria "Taifa of Niebla" 1.5 and "Taifa of Tejada" 2.3, 1147–1151', 'Cliopatria“涅夫拉泰法”1.5与“特哈达泰法”2.3，1147—1151年', 0.03, 1148, 'Niebla and Tejada', '涅夫拉与特哈达', am='gis', ac='probable', asrc=CLIO)],
  MAL2: [M(6, 1150, 'Málaga and its coast; estimate, Cliopatria draws no layer', '马拉加及其沿海；估计，Cliopatria无图层', 0.08, 1150, 'the city and coast', '城市与沿海')],
  GUA: [M(7, 1148, 'Guadix and Baza; estimate', '瓜迪克斯与巴萨；估计', 0.05, 1148, 'the two towns', '二城')],
  MUH: [M(150, 1230, 'most of al-Andalus but Valencia, Niebla and Arjona; estimate', '除巴伦西亚、涅夫拉与阿尔霍纳外之安达卢斯大部；估计', 2, 1230, 'Ibn Hud\'s al-Andalus', '伊本·胡德之安达卢斯'),
        M(25, 1238, 'the kingdom of Murcia (Tudmir); estimate', '穆尔西亚王国（图德米尔）；估计', 0.3, 1238, 'the kingdom of Murcia', '穆尔西亚王国'),
        M(22, 1240, 'Murcia without Orihuela and Lorca; estimate (Cliopatria 1236–1240 draws 7.8)', '不含奥里韦拉与洛尔卡之穆尔西亚；估计（Cliopatria 1236—1240年为7.8）', 0.28, 1240, 'the kingdom of Murcia', '穆尔西亚王国'),
        M(20, 1242, 'Murcia; estimate (Cliopatria 1241–1249 draws 7.8)', '穆尔西亚；估计（Cliopatria 1241—1249年为7.8）', 0.25, 1242, 'the kingdom of Murcia', '穆尔西亚王国')],
  VAZ: [M(15, 1232, 'Valencia from the Ebro\'s mouth to Xàtiva; estimate (Cliopatria 1236–1240 draws 7.8 after Burriana and the Puig)', '自埃布罗河口至哈蒂瓦之巴伦西亚；估计（Cliopatria 1236—1240年于布里亚纳与普伊格之后为7.8）', 0.25, 1232, 'the kingdom of Valencia', '巴伦西亚王国')],
  NIEM: [M(12, 1240, 'Niebla with the Algarve from Cape St Vincent; estimate (Cliopatria draws Niebla alone, 1.6)', '涅夫拉连同自圣维森特角起之阿尔加维；估计（Cliopatria仅绘涅夫拉，1.6）', 0.08, 1240, 'Niebla and the Algarve', '涅夫拉与阿尔加维'),
         M(7, 1255, 'Niebla after the loss of the Algarve (1249); estimate', '失阿尔加维（1249年）后之涅夫拉；估计', 0.05, 1255, 'Niebla and Huelva', '涅夫拉与韦尔瓦')],
  MEN: [M(0.7, 1232, 'the island of Menorca (695 km²)', '梅诺卡岛（695平方公里）', 0.02, 1232, 'the island', '该岛', ac='probable'),
        M(0.7, 1260, 'the island of Menorca (695 km²)', '梅诺卡岛（695平方公里）', 0.03, 1260, 'the island', '该岛', ac='probable')]}
MEAS_ZAR4 = M(0.6, 1120, 'Rueda de Jalón and Borja with their hinterland; estimate, Cliopatria draws nothing after 1110', '哈隆河畔鲁埃达与博尔哈及其腹地；估计，Cliopatria于1110年后无图层', 0.01, 1120, 'two fortress towns', '二要塞城镇')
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
put_measure(PH[ZAR][3], MEAS_ZAR4); OURS.add(PH[ZAR][3])
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, main wars and acts
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
PH_, ST_, EN_ = 'phase', 'start', 'end'
EVS = [
    ('Zafadola surrenders Rueda to Alfonso VII', '扎法多拉以鲁埃达交与阿方索七世', 'evt.treaty', 1131, 1131, [(ZAR, 'party', EN_), (LEON, 'party', ''), (CAST, 'party', '')],
     'Ahmad Sayf al-Dawla (Zafadola), the last Hudid at Rueda de Jalón, gave the fortress to Alfonso VII of León and Castile and became his vassal (1131; enwiki after García-Osuna).',
     '鲁埃达之末代胡德家族艾哈迈德·赛夫·道莱（扎法多拉）以要塞交与莱昂与卡斯蒂利亚之阿方索七世并为其藩属（1131年；英文维基据加西亚-奥苏纳）。', {'certainty': PR, 'source': W + ';' + RAH_IMAD}),
    ('Ibn Rashiq seizes Murcia', '伊本·拉希克夺取穆尔西亚', 'evt.revolt', 1081, 1081, [(IRM, 'party', ST_), (SEV, 'affected', '')],
     'Ibn Rashiq, the Sevillan general at Murcia, drove out Ibn Ammar and ruled the city on his own (c. 1081; eswiki).', '驻穆尔西亚之塞维利亚将领伊本·拉希克逐伊本·阿马尔，自主统治该城（约1081年；西班牙文维基）。',
     {'start_precision': CI, 'certainty': PR, 'source': SRC_IR}),
    ('Siege of Aledo (1088)', '阿莱多之围（1088年）', 'evt.siege', 1088, 1088, [(IRM, 'party', EN_), (ALMOR, 'party', ''), (SEV, 'party', ''), (CAST, 'affected', '')],
     'Yusuf ibn Tashfin and the taifa kings besieged the Castilian castle of Aledo without success (1088; Huici: the Arab authors\' date); Yusuf arrested Ibn Rashiq of Murcia and handed him to al-Mu\'tamid.',
     '优素福·伊本·塔什芬与诸泰法国王围攻卡斯蒂利亚之阿莱多城堡未克（1088年；胡伊西：阿拉伯作者所记之年）；优素福逮捕穆尔西亚之伊本·拉希克，交与穆阿台米德。', {'source': W + ';' + HUICI + ';' + ES}),
    ('Siege of Valencia (1092–1094)', '巴伦西亚之围（1092—1094年）', 'evt.siege', 1092, 1094, [(CID, 'party', ST_), (ALMOR, 'affected', '')],
     'After the qadi Ibn Jahhaf overthrew and killed al-Qadir with Almoravid help (October 1092), El Cid besieged Valencia for twenty months and entered it on 15 June 1094.',
     '卡迪伊本·贾哈夫借穆拉比特王朝之助推翻并杀卡迪尔（1092年10月）后，熙德围巴伦西亚二十个月，于1094年6月15日入城。', {'wikidata': 'Q16173740', 'source': SRC_CID}),
    ('Almoravid capture of Valencia (1102)', '穆拉比特王朝攻取巴伦西亚（1102年）', 'evt.siege', 1102, 1102, [(CID, 'affected', EN_), (ALMOR, 'party', ''), (CAST, 'party', '')],
     'Besieged by Mazdali, Jimena evacuated Valencia with Alfonso VI\'s help, burning the city; the Almoravids occupied it on 5 May 1102 (Britannica).',
     '希梅娜为马兹达利所围，借阿方索六世之助撤离巴伦西亚并焚城；穆拉比特王朝于1102年5月5日占据之（不列颠百科）。', {'source': SRC_CID}),
    ('Revolt of the Muridun', '穆里敦起事', 'evt.revolt', 1144, 1145, [(MER, 'party', ST_), (NIE2, 'party', ST_), (ALMOR, 'affected', '')],
     'The Sufi Ibn Qasi\'s disciples took Mértola (12 August 1144); Silves, Beja and Niebla joined, the march on Seville failed and the movement split (1145).',
     '苏菲派伊本·卡西之门徒取梅尔托拉（1144年8月12日）；锡尔维什、贝雅与涅夫拉响应，进军塞维利亚失败，运动分裂（1145年）。', {'wikidata': 'Q56282662', 'source': SRC_MER}),
    ('Revolts against the Almoravids in al-Andalus', '安达卢斯反穆拉比特王朝之诸叛', 'evt.revolt', 1144, 1147,
     [(ALMOR, 'affected', ''), (COR2, 'party', ST_), (MAL2, 'party', ST_), (GUA, 'party', ST_), (VMU, 'party', ST_), (MER, 'party', ''), (NIE2, 'party', '')],
     'From Ibn Qasi\'s rising (1144) the cities of al-Andalus expelled their Almoravid governors: Córdoba under Ibn Hamdin (January 1145), Valencia (March 1145), Málaga, Murcia, Guadix and others, the second taifa period, while the Almohads took Marrakesh (1147).',
     '自伊本·卡西起事（1144年）起，安达卢斯诸城逐其穆拉比特总督：伊本·哈姆丁之科尔多瓦（1145年1月）、巴伦西亚（1145年3月）、马拉加、穆尔西亚、瓜迪克斯等，是为第二泰法时期，同时穆瓦希德王朝取马拉喀什（1147年）。', {}),
    ('Siege of Córdoba (1146)', '科尔多瓦之围（1146年）', 'evt.siege', 1146, 1146, [(COR2, 'affected', EN_), (LEON, 'party', ''), (ALMOR, 'party', '')],
     'Expelled by Yahya ibn Ghaniya (February 1146), Ibn Hamdin called in Alfonso VII, who besieged Córdoba in May 1146 and made Ibn Ghaniya his vassal.',
     '伊本·哈姆丁为叶海亚·伊本·加尼亚所逐（1146年2月）后召阿方索七世，阿方索七世于1146年5月围科尔多瓦，使伊本·加尼亚为其藩属。', {'wikidata': 'Q131459792'}),
    ('Almohad capture of Marrakesh', '穆瓦希德王朝攻取马拉喀什', 'evt.siege', 1147, 1147, [(ALMOH, 'party', ''), (ALMOR, 'affected', EN_), (BGH, 'party', ST_)],
     'Abd al-Mu\'min took Marrakesh and killed the last Almoravid emir Ishaq ibn Ali (1147); the Banu Ghaniya governor of the Balearics ruled the islands on his own.',
     '阿卜杜勒-穆敏取马拉喀什，杀末代穆拉比特埃米尔伊沙克·伊本·阿里（1147年）；巴努加尼亚之巴利阿里总督遂自主统治诸岛。', {'source': SRC_BG}),
    ('Almohad conquest of al-Andalus', '穆瓦希德王朝征服安达卢斯', 'evt.invasion', 1146, 1172,
     [(ALMOH, 'party', ''), (NIE2, 'affected', EN_), (MAL2, 'affected', EN_), (VMU, 'affected', EN_)],
     'From 1146 the Almohads crossed to al-Andalus, took Seville (1147), Niebla (1150), Málaga (1153), Granada (1155) and Almería (1157), and, at Ibn Mardanish\'s death, Murcia (1172).',
     '1146年起穆瓦希德王朝渡海入安达卢斯，取塞维利亚（1147年）、涅夫拉（1150年）、马拉加（1153年）、格拉纳达（1155年）与阿尔梅里亚（1157年），并于伊本·马尔达尼什卒时取穆尔西亚（1172年）。', {}),
    ('Battle of Fahs al-Jullab', '法赫斯·朱拉卜之役', 'evt.battle', 1165, 1165, [(VMU, 'party', ''), (ALMOH, 'party', '')],
     'An Almohad army routed Ibn Mardanish in the valley of the Guadalentín near Murcia (Dhu l-Qa\'da 560 / September–October 1165).', '穆瓦希德军于穆尔西亚附近之瓜达伦廷河谷大败伊本·马尔达尼什（伊历560年11月/1165年9—10月）。', {'wikidata': 'Q104865053', 'source': SRC_VM}),
    ('Almohad recapture of the Balearics (1185)', '穆瓦希德王朝复取巴利阿里群岛（1185年）', 'evt.invasion', 1184, 1185, [(BGH, 'affected', EN_), (ALMOH, 'party', '')],
     'While Ali ibn Ghaniya campaigned in Ifriqiya (from November 1184), the Almohads retook the islands and reinstated Muhammad ibn Ishaq under their suzerainty (1185; Baadj) (D6 a).',
     '阿里·伊本·加尼亚转战伊夫里基亚（1184年11月起）期间，穆瓦希德王朝复取诸岛，并于其宗主权下复立穆罕默德·伊本·伊沙克（1185年；巴阿吉）（D6 a）。', {'source': SRC_BG}),
    ('Abdallah ibn Ghaniya retakes Majorca', '阿卜杜拉·伊本·加尼亚复取马略卡', 'evt.restoration', 1187, 1187, [(BGH, 'party', ST_)],
     'Ali ibn Ghaniya sent his brother Abdallah with a fleet, who deposed Tashfin and ruled the islands as an independent amir (c. 1187).', '阿里·伊本·加尼亚遣其弟阿卜杜拉率舰队至，废塔什芬，以独立埃米尔身份统治诸岛（约1187年）。',
     {'start_precision': CI, 'certainty': PR, 'source': SRC_BG}),
    ('Almohad conquest of Majorca (1203)', '穆瓦希德王朝征服马略卡（1203年）', 'evt.invasion', 1203, 1203, [(BGH, 'affected', EN_), (ALMOH, 'party', '')],
     'The caliph al-Nasir\'s expedition took Majorca and killed Abdallah ibn Ghaniya (1203); Almohad governors ruled the islands until 1229–1231.', '哈里发纳绥尔之远征取马略卡，杀阿卜杜拉·伊本·加尼亚（1203年）；穆瓦希德总督统治诸岛至1229—1231年。', {'source': SRC_BG}),
    ('Rising of Ibn Hud', '伊本·胡德起事', 'evt.revolt', 1228, 1229, [(MUH, 'party', ST_), (ALMOH, 'affected', '')],
     'Ibn Hud rose at al-Sujayrat in the Valle de Ricote (625/1228), entered Murcia (4 August 1228) and by 1229 ruled most of al-Andalus in the Abbasid name.',
     '伊本·胡德于里科特河谷之苏海拉特起事（伊历625年/1228年），入穆尔西亚（1228年8月4日），至1229年以阿拔斯之名统治安达卢斯大部。', {'source': SRC_MUH}),
    ('Zayyan seizes Valencia', '宰扬夺取巴伦西亚', 'evt.coup', 1229, 1229, [(VAZ, 'party', ST_), (ALMOH, 'affected', '')],
     'Zayyan ibn Mardanish overthrew the Almohad governor Abu Zayd, who fled to James I (late 1228 or early 1229).', '宰扬·伊本·马尔达尼什推翻穆瓦希德总督阿布·扎伊德，后者投奔海梅一世（1228年末或1229年初）。', {'source': SRC_VAZ}),
    ('Battle of Jerez (1231)', '赫雷斯之役（1231年）', 'evt.battle', 1231, 1231, [(MUH, 'party', ''), (CASTC, 'party', '')],
     'A Castilian force under the infante Alfonso of Molina and Álvar Pérez de Castro defeated Ibn Hud near Jerez (1231).', '莫利纳之王子阿方索与阿尔瓦尔·佩雷斯·德卡斯特罗所率卡斯蒂利亚军于赫雷斯附近击败伊本·胡德（1231年）。', {'certainty': PR, 'source': SRC_MUH}),
    ('Treaty of Capdepera', '卡普德佩拉条约', 'evt.treaty', 1231, 1231, [(MEN, 'party', ST_), (ARAC, 'party', '')],
     'The Muslims of Menorca submitted to James I without a fight (17 June 1231): lordship and tribute, their self-government and trade kept.', '梅诺卡穆斯林不战而臣服于海梅一世（1231年6月17日）：承认宗主权并纳贡，保有自治与贸易。', {'wikidata': 'Q1106352', 'source': SRC_MEN}),
    ('Rising of Ibn al-Ahmar at Arjona', '伊本·艾哈迈尔于阿尔霍纳起事', 'evt.revolt', 1232, 1232, [(GRA, 'party', ST_), (MUH, 'affected', '')],
     'Muhammad ibn Yusuf ibn Nasr was proclaimed sultan at Arjona against Ibn Hud (16 July 1232).', '穆罕默德·伊本·优素福·伊本·纳斯尔于阿尔霍纳被拥为苏丹以抗伊本·胡德（1232年7月16日）。', {'source': SRC_GRA + ';' + ES}),
    ('Rising of Ibn Mahfuz at Niebla', '伊本·马赫富兹于涅夫拉起事', 'evt.revolt', 1234, 1234, [(NIEM, 'party', ST_), (MUH, 'affected', '')],
     'Shu\'ayb ibn Mahfuz made himself independent at Niebla (1234) and resisted Ibn Hud\'s siege the next year.', '舒阿伊卜·伊本·马赫富兹于涅夫拉自立（1234年），次年顶住伊本·胡德之围。', {'source': SRC_NIEM}),
    ('Fall of Córdoba (1236)', '科尔多瓦陷落（1236年）', 'evt.siege', 1236, 1236, [(MUH, 'affected', ''), (CASTC, 'party', ''), (GRA, 'party', '')],
     'Ferdinand III took Córdoba (29 June 1236), helped by Ibn al-Ahmar, while Ibn Hud failed to relieve it.', '费尔南多三世在伊本·艾哈迈尔协助下取科尔多瓦（1236年6月29日），伊本·胡德救援未果。', {'source': SRC_MUH}),
    ('Battle of the Puig', '普伊格之役', 'evt.battle', 1237, 1237, [(VAZ, 'party', ''), (ARAC, 'party', '')],
     'James I\'s garrison at the Puig defeated Zayyan\'s army (1237), opening the way to Valencia.', '海梅一世驻普伊格之守军击败宰扬之军（1237年），打开通往巴伦西亚之路。', {'wikidata': 'Q2890815', 'certainty': C}),
    ('Assassination of Ibn Hud', '伊本·胡德遇刺', 'evt.assassination', 1238, 1238, [(MUH, 'affected', PH_)],
     'Ibn Hud was killed at Almería by its governor (January 1238); his realm fell apart and Murcia passed to his son al-Wathiq.', '伊本·胡德于阿尔梅里亚为其总督所杀（1238年1月）；其国瓦解，穆尔西亚归其子瓦希格。', {'source': SRC_MUH}),
    ('Conquest of Valencia (1238)', '征服巴伦西亚（1238年）', 'evt.siege', 1238, 1238, [(VAZ, 'affected', EN_), (ARAC, 'party', '')],
     'James I besieged Valencia from 23 April 1238; Zayyan surrendered it on 28–29 September 1238 and left by Cullera for Tunis.', '海梅一世自1238年4月23日围巴伦西亚；宰扬于1238年9月28—29日献城，经库列拉往突尼斯。', {'wikidata': 'Q9078168', 'source': SRC_VAZ}),
    ('Treaty of Alcaraz', '阿尔卡拉斯条约', 'evt.treaty', 1243, 1243, [(MUH, 'affected', EN_), (CASTC, 'party', '')],
     'Baha al-Dawla of Murcia surrendered the city to the infante Alfonso (April 1243): a Castilian protectorate with garrisons in the fortresses and half the revenues, the Hudid king left in the Alcázar Menor (D5 a).',
     '穆尔西亚之巴哈·道莱以该城降于王子阿方索（1243年4月）：卡斯蒂利亚保护国，要塞驻军并分其半数收入，胡德家族国王留居小阿尔卡萨宫（D5 a）。', {'wikidata': 'Q17993312', 'source': SRC_MUH}),
    ('Treaty of Jaén', '哈恩条约', 'evt.treaty', 1246, 1246, [(GRA, 'party', PH_), (CASTC, 'party', '')],
     'Muhammad I surrendered Jaén to Ferdinand III and became his vassal in return for recognition and a twenty-year truce (February–March 1246; al-silm al-kabir, "the great peace").',
     '穆罕默德一世以哈恩交与费尔南多三世并为其藩属，换取承认与二十年休战（1246年2—3月；“大和”）。', {'source': SRC_GRA}),
    ('Conquest of Niebla (1262)', '征服涅夫拉（1262年）', 'evt.siege', 1262, 1262, [(NIEM, 'affected', EN_), (CASTC, 'party', '')],
     'Alfonso X besieged and took Niebla (660 H/1262; García Sanjuán); Ibn Mahfuz withdrew to Seville.', '阿方索十世围取涅夫拉（伊历660年/1262年；加西亚·桑胡安）；伊本·马赫富兹退居塞维利亚。', {'source': SRC_NIEM}),
    ('Mudéjar revolt of 1264–1266', '1264—1266年穆德哈尔起事', 'evt.revolt', 1264, 1266, [(GRA, 'party', PH_), (CASTC, 'party', ''), (ARAC, 'party', '')],
     'The Muslims of Andalusia and Murcia rose against Castile with Muhammad I\'s support (1264); Castile and Aragon put the revolt down and James I took Murcia (1266).', '安达卢西亚与穆尔西亚之穆斯林在穆罕默德一世支持下反卡斯蒂利亚（1264年）；卡斯蒂利亚与阿拉贡平叛，海梅一世取穆尔西亚（1266年）。',
     {'wikidata': 'Q47452670', 'source': SRC_GRA + ';' + DIGI}),
    ('Conquest of Menorca (1287)', '征服梅诺卡（1287年）', 'evt.invasion', 1287, 1287, [(MEN, 'affected', EN_), (ARAC, 'party', '')],
     'Alfonso III landed on Menorca (17 January 1287); the Muslims capitulated at Sent Agayz (21 January), the ra\'is was deported and most of the people enslaved.', '阿方索三世登陆梅诺卡（1287年1月17日）；穆斯林于圣阿盖斯投降（1月21日），赖伊斯被流放，多数居民被奴役。', {'source': SRC_MEN}),
    ('Battle of Río Salado', '萨拉多河战役', 'evt.battle', 1340, 1340, [(GRA, 'party', PH_), (CASTC, 'party', ''), (MARI, 'party', ''), (PORT, 'party', '')],
     'Alfonso XI of Castile and Afonso IV of Portugal defeated the Marinid sultan Abu l-Hasan and Yusuf I of Granada near Tarifa (30 October 1340), ending the Marinid crossings.', '卡斯蒂利亚之阿方索十一世与葡萄牙之阿方索四世于塔里法附近击败马林王朝苏丹阿布·哈桑与格拉纳达之优素福一世（1340年10月30日），终结马林王朝之渡海。',
     {'wikidata': 'Q1792643', 'source': SRC_GRA}),
    ('Fall of Antequera (1410)', '安特克拉陷落（1410年）', 'evt.siege', 1410, 1410, [(GRA, 'affected', ''), (CASTC, 'party', '')],
     'The regent Ferdinand of Antequera took Antequera from Granada after a siege of five months (September 1410).', '摄政费尔南多围城五月后自格拉纳达手中取安特克拉（1410年9月）。', {'certainty': C}),
    ('Battle of La Higueruela', '伊格鲁埃拉之役', 'evt.battle', 1431, 1431, [(GRA, 'party', ''), (CASTC, 'party', '')],
     'John II of Castile defeated the army of Muhammad IX outside Granada (1 July 1431) and backed the pretender Yusuf IV.', '卡斯蒂利亚之胡安二世于格拉纳达城外击败穆罕默德九世之军（1431年7月1日），并扶持觊觎者优素福四世。', {'wikidata': 'Q1807251'}),
    ('Granada War', '格拉纳达战争', 'evt.war', 1482, 1492, [(GRA, 'party', PH_), (CASTC, 'party', ''), (ARAC, 'party', '')],
     'The Catholic Monarchs\' war against Granada, from the fall of Alhama (February 1482) through the civil war of Abu l-Hasan, al-Zagal and Boabdil, Málaga (1487) and Baza (1489), to the siege of Granada (1491).',
     '天主教双王对格拉纳达之战争，自阿尔哈马陷落（1482年2月）起，历阿布·哈桑、扎加勒与博阿卜迪勒之内战，马拉加（1487年）与巴萨（1489年），至围攻格拉纳达（1491年）。', {'wikidata': 'Q1552718'}),
    ('Surrender of Granada', '格拉纳达投降', 'evt.treaty', 1491, 1492, [(GRA, 'affected', EN_), (CASTC, 'party', ''), (ARAC, 'party', '')],
     'By the capitulations of 25 November 1491 Boabdil agreed to hand over Granada, which he surrendered to the Catholic Monarchs on 2 January 1492.', '依1491年11月25日之投降协定，博阿卜迪勒同意交出格拉纳达，于1492年1月2日献城于天主教双王。', {'wikidata': 'Q2467248'})]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    kw = dict(kw); src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))

# ------------------------------------------------------------------ 8. flags (§7c, strict): none attested for any of the 15 (see notes/scripts/s262_flag_check.py)

# ------------------------------------------------------------------ 9. administrations (W10)
AD = []
AD.append(d.add_administration(name_en='Valencia under al-Qadir (1086–1092)', name_zh='卡迪尔治下之巴伦西亚（1086—1092年）', type='client_state', start=1086, end=1092,
                               admin_polity_ids=CAST, native_polity_id=VAL1, present_day_codes='ESP', certainty=PR, source=W,
                               note_en='Alfonso VI installed the deposed king of Toledo, al-Qadir, in Valencia with a Castilian garrison under Álvar Fáñez (1086), later supported by El Cid; al-Qadir was overthrown and killed by the qadi Ibn Jahhaf (October 1092). An outsider installed by the overlord fails V1 (X1079).',
                               note_zh='阿方索六世以阿尔瓦尔·法涅斯所率卡斯蒂利亚驻军扶立被废之托莱多国王卡迪尔于巴伦西亚（1086年），后由熙德支持；卡迪尔为卡迪伊本·贾哈夫推翻并杀害（1092年10月）。宗主扶立之外人不符V1（X1079）。'))
AD.append(d.add_administration(name_en='Almohad al-Andalus (1147–1238)', name_zh='穆瓦希德王朝治下之安达卢斯（1147—1238年）', type='colony', start=1147, end=1238,
                               admin_polity_ids=ALMOH, present_day_codes='ESP;PRT', certainty=C, source=W,
                               note_en='The lands the Almohads took from the Almoravids and the second taifas (Seville 1147 to Murcia 1172) and the Balearics (1203–1231), governed by sayyids and governors from Seville under the caliph at Marrakesh, until the risings of Ibn Hud (1228) and Zayyan (1229) and the Christian conquests; Seville briefly returned to Almohad obedience in 1238.',
                               note_zh='穆瓦希德王朝自穆拉比特王朝与第二次诸泰法所取之地（自1147年塞维利亚至1172年穆尔西亚）及巴利阿里群岛（1203—1231年），由驻塞维利亚之赛义德与总督在马拉喀什哈里发下治理，至伊本·胡德（1228年）与宰扬（1229年）起事及基督教诸国之征服；1238年塞维利亚曾短暂复奉穆瓦希德。'))
AD.append(d.add_administration(name_en='Castilian protectorate of Murcia (1243–1266)', name_zh='卡斯蒂利亚之穆尔西亚保护国（1243—1266年）', type='protectorate', start=1243, end=1266,
                               admin_polity_ids=CASTC, native_polity_id=MUH, present_day_codes='ESP', certainty=C, source=SRC_MUH,
                               note_en='Under the Treaty of Alcaraz (1243) the Hudid kings stayed in Murcia\'s Alcázar Menor while Castile held the fortresses and half the revenues (D5 a); the Mudéjar revolt (1264) was put down by James I of Aragon, who handed Murcia to Castile (1266).',
                               note_zh='依《阿尔卡拉斯条约》（1243年），胡德家族国王留居穆尔西亚小阿尔卡萨宫，卡斯蒂利亚据要塞并分其半数收入（D5 a）；穆德哈尔起事（1264年）为阿拉贡之海梅一世平定，其以穆尔西亚交与卡斯蒂利亚（1266年）。'))

# ------------------------------------------------------------------ 10. records (exclusions.csv; S250 C071, C073; X1078 re-tested)
d.set_exclusion('X1078', source=W + ';' + ES + ';' + GUI, reason='re-tested in B10b (S262 D3 a): Ibn Rashiq\'s Murcia added; the record kept for Ibn Ammar',
                name_en='Murcia under Ibn Ammar (1078–1081)', name_zh='伊本·阿马尔治下之穆尔西亚（1078—1081年）', end='1081', end_precision=CI, outcome='i1',
                reason_en='Re-tested (S262, D3 a): the vizier Ibn Ammar took Murcia for al-Mu\'tamid (1078) and tried to make himself independent there (1077–1078 in Guichard), but was driven out by Ibn Rashiq (c. 1081), whose rule is now a polity; Ibn Ammar governed in Seville\'s name and no own army or acts of state are shown (I1).',
                reason_zh='再检验（S262，D3 a）：维齐尔伊本·阿马尔为穆阿台米德取穆尔西亚（1078年），并图谋在该地自立（吉沙尔作1077—1078年），然为伊本·拉希克所逐（约1081年），后者之统治今为一政体；伊本·阿马尔以塞维利亚之名治理，未见其自身之军队或国家行为（I1）。')
XS = ['X1078']
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Valencia under al-Qadir (1086–1092)', '卡迪尔治下之巴伦西亚（1086—1092年）', 1086, 1092, '', '', 'i5_v1', CAST, W + ';' + BR_CID,
         'Tested (S262, screening C071): the deposed king of Toledo, installed in Valencia by Alfonso VI with a Castilian garrison (1086) and kept there by El Cid\'s protection, until Ibn Jahhaf\'s coup (1092): an outsider installed by the overlord fails V1 (administration A, client state).',
         '已检验（S262，筛选C071）：被废之托莱多国王，由阿方索六世以卡斯蒂利亚驻军扶立于巴伦西亚（1086年），赖熙德之保护维持，至伊本·贾哈夫政变（1092年）：宗主扶立之外人不符V1（附庸属地）。'),
        ('Valencia under Ibn Jahhaf (1092–1094)', '伊本·贾哈夫治下之巴伦西亚（1092—1094年）', 1092, 1094, '', '', 'i1', ALMOR, W + ';' + BR_CID,
         'Tested (S262, screening C071): the qadi Ibn Jahhaf overthrew al-Qadir with an Almoravid detachment (October 1092) and governed the besieged city, first for the Almoravids, then negotiating tribute with El Cid, until he surrendered (June 1094); a government of the city under siege that never acted on its own account (I1).',
         '已检验（S262，筛选C071）：卡迪伊本·贾哈夫借穆拉比特分遣队推翻卡迪尔（1092年10月），治理被围之城，先奉穆拉比特王朝，继与熙德议纳贡，至其投降（1094年6月）；为被围城市之政府，从未自主行事（I1）。'),
        ('Taifa of Beja and Évora (1144–1146)', '贝雅与埃武拉泰法（1144—1146年）', 1144, 1146, '', '', 'i4', ALMOH, W + ';' + ES + ';' + ULIS,
         'Tested (S262, screening C073, D4): Sidray ibn Wazir held Beja and Évora (1144) and took Badajoz and Mértola (1145), recognising in turn Ibn Qasi, Ibn Hamdin and from 1146 the Almohads, to whom he handed his lands; his own rule cannot be separated from the overlords he recognised in the sources read (I4).',
         '已检验（S262，筛选C073，D4）：西德拉伊·伊本·瓦齐尔据贝雅与埃武拉（1144年），取巴达霍斯与梅尔托拉（1145年），先后承认伊本·卡西、伊本·哈姆丁，1146年起承认穆瓦希德王朝并交出其地；所读资料无法将其自身之统治与其所奉之宗主区分（I4）。'),
        ('Taifa of Silves (1144–1150)', '锡尔维什泰法（1144—1150年）', 1144, 1150, '', '', 'i4', ALMOH, W + ';' + ES,
         'Tested (S262, screening C073, D4): Abu l-Walid Muhammad ibn al-Mundhir, Ibn Qasi\'s ally at Silves, is dated 1145–1150 (enwiki), 1145–1146 (eswiki "Taifa de Tejada") or to 1155 (the taifa list), and Ibn Qasi later governed Silves for the Almohads; the rule and its span are uncertain (I4).',
         '已检验（S262，筛选C073，D4）：伊本·卡西在锡尔维什之盟友阿布·瓦利德·穆罕默德·伊本·蒙迪尔之年代或作1145—1150年（英文维基）、1145—1146年（西班牙文维基“特哈达泰法”），或至1155年（泰法列表），且伊本·卡西后为穆瓦希德之锡尔维什总督；其统治与存续皆不确（I4）。'),
        ('Taifas of Santarém, Tavira, Carmona, Constantina and Purchena (1144–1150)', '圣塔伦、塔维拉、卡莫纳、康斯坦蒂纳与普尔切纳诸泰法（1144—1150年）', 1144, 1150, '', '', 'i4', ALMOR, W + ';' + ES,
         'Tested (S262, screening C073): small second-period taifas each known by one name (Labid at Santarém, Umar at Tavira, Darddus at Carmona, Ibn Marwan at Constantina, Ibn Miqdam at Purchena), with "dates and destiny uncertain or unknown" (the taifa list); no event or act of their own in the sources read (I4).',
         '已检验（S262，筛选C073）：各仅知一名之第二时期小泰法（圣塔伦之拉比德、塔维拉之欧麦尔、卡莫纳之达尔杜斯、康斯坦蒂纳之伊本·马尔万、普尔切纳之伊本·米格丹），“年代与结局不确或不明”（泰法列表）；所读资料未载其自身之事件或行为（I4）。'),
        ('Taifas of Arcos and Jerez (1143–1145)', '阿尔科斯与赫雷斯泰法（1143—1145年）', 1143, 1145, '', '', 'i4', ALMOR, W + ';' + ES,
         'Tested (S262, screening C073): Abu l-Qasim Ahyal is given for Arcos and Jerez 1143–1145 (enwiki), while eswiki gives Jerez to Abu l-Ghamr of the Banu Ghaniya (an Almoravid) in 1145 and lists three rulers in one year; the rulers and their independence conflict in the sources read (I4).',
         '已检验（S262，筛选C073）：英文维基以阿布·卡西姆·阿赫亚勒为1143—1145年之阿尔科斯与赫雷斯统治者，西班牙文维基则以1145年赫雷斯归巴努加尼亚（穆拉比特）之阿布·加姆尔，且一年内列三位统治者；所读资料中统治者及其独立性相互矛盾（I4）。'),
        ('Granada, Jaén and Ronda (1145)', '格拉纳达、哈恩与龙达（1145年）', 1145, 1145, '', '', 'i3', ALMOR, W + ';' + ES,
         'Tested (S262, screening C073): the risings of 1145 at Granada, Jaén (Ibn Yuzay, then Zafadola) and Ronda lasted months before the Almoravids, Zafadola or Ibn Mardanish took them; under about one year of control (I3).',
         '已检验（S262，筛选C073）：1145年格拉纳达、哈恩（伊本·尤宰，继为扎法多拉）与龙达之起事仅历数月，即为穆拉比特王朝、扎法多拉或伊本·马尔达尼什所取；控制不足约一年（I3）。'),
        ('Taifa of Almería (1145–1147)', '阿尔梅里亚泰法（1145—1147年）', 1145, 1147, '', '', 'i4', ALMOR, W + ';' + ES,
         'Tested (S262, screening C073): Almería expelled the Almoravids (1145) and was taken by Alfonso VII and the Genoese (October 1147); no ruler is named in the sources read (I4).',
         '已检验（S262，筛选C073）：阿尔梅里亚逐穆拉比特王朝（1145年），1147年10月为阿方索七世与热那亚人所取；所读资料未载其统治者之名（I4）。'),
        ('Taifa of Segura (Ibn Hamushk, 1147–c. 1150)', '塞古拉泰法（伊本·哈穆什克，1147—约1150年）', 1147, 1150, '', CI, 'i5_v3', VMU, W + ';' + ES,
         'Tested (S262, screening C073): Ibrahim ibn Hamushk rose at Socovos (1144) and took Segura (1147), then joined his son-in-law Ibn Mardanish, ceded him Segura and governed Jaén, Baeza and Úbeda for him (1159–1168): a member of Ibn Mardanish\'s realm, his revolt of 1168 ended in Almohad service (I5 V3).',
         '已检验（S262，筛选C073）：易卜拉欣·伊本·哈穆什克于索科沃斯起事（1144年），取塞古拉（1147年），继而归附其婿伊本·马尔达尼什，以塞古拉相让，并为其治理哈恩、巴埃萨与乌韦达（1159—1168年）：为伊本·马尔达尼什之国之成员，其1168年之叛以投效穆瓦希德告终（I5 V3）。'),
        ('Taifa of Baeza (al-Bayasi, 1224–1226)', '巴埃萨泰法（巴亚西，1224—1226年）', 1224, 1226, '', '', 'i3', ALMOH, W + ';' + ES,
         'Tested (S262, screening C073): Abd Allah al-Bayasi, an Almohad sayyid, claimed the caliphate against al-Adil, held Baeza and the upper Guadalquivir with Ferdinand III\'s help as his vassal, and was killed (1226): a rival claimant within the Almohad state, not a new state order (I3 v1.52 note).',
         '已检验（S262，筛选C073）：穆瓦希德赛义德阿卜杜拉·巴亚西与阿迪勒争哈里发位，在费尔南多三世支持下以其藩属身份据巴埃萨与瓜达尔基维尔河上游，被杀（1226年）：为穆瓦希德国家内部之对立主张者，非新国家秩序（I3 v1.52附注）。'),
        ('Taifa of Málaga (Ibn Zannun, 1229–1238)', '马拉加泰法（伊本·赞农，1229—1238年）', 1229, 1238, '', '', 'i4', MUH, W + ';' + ES,
         'Tested (S262, screening C073): Ibn Zannun is said to have held Málaga from 1229 until it passed to the Nasrids (1238–1239), while eswiki counts Málaga among Ibn Hud\'s cities; whether he ruled on his own or as Ibn Hud\'s governor cannot be shown from the sources read (I4).',
         '已检验（S262，筛选C073）：据称伊本·赞农自1229年据马拉加至其归纳斯尔王朝（1238—1239年），而西班牙文维基以马拉加为伊本·胡德之城；所读资料无法证明其为自主统治抑或伊本·胡德之总督（I4）。'),
        ('Taifas of Lorca and Orihuela (1239–1250)', '洛尔卡与奥里韦拉泰法（1239—1250年）', 1239, 1250, '', '', 'i4', MUH, W + ';' + ES,
         'Tested (S262, screening C073): Lorca (the Ahlid Abu Abd Allah Muhammad) and Orihuela (the Banu Isam) broke from Murcia about 1239–1240 and came under Castilian pacts or conquest from 1243–1250; the sources read give conflicting dates (Lorca 1228–1250, 1240–1265) and no acts of state (I4).',
         '已检验（S262，筛选C073）：洛尔卡（阿赫勒家族之阿布·阿卜杜拉·穆罕默德）与奥里韦拉（伊萨姆家族）约1239—1240年脱离穆尔西亚，1243—1250年起受卡斯蒂利亚盟约约束或被征服；所读资料年代矛盾（洛尔卡1228—1250年、1240—1265年），且无国家行为（I4）。'),
        ('Xàtiva, Alzira and Dénia (1238–1244)', '哈蒂瓦、阿尔西拉与德尼亚（1238—1244年）', 1238, 1244, '', '', 'i4', ARAC, W + ';' + ES,
         'Tested (S262): the eswiki list of third taifas gives a "taifa of Alzira, Dénia and Xàtiva" (1224–1227, 1228–1244) until James I\'s conquest; the rulers and the relation to Zayyan\'s Valencia are not given in the sources read (I4).',
         '已检验（S262）：西班牙文维基第三泰法列表载“阿尔西拉、德尼亚与哈蒂瓦泰法”（1224—1227、1228—1244年），至海梅一世征服；所读资料未载其统治者及与宰扬之巴伦西亚之关系（I4）。'),
        ('Seville under its notables (1234–1248)', '显贵治下之塞维利亚（1234—1248年）', 1234, 1248, '', '', 'defer', ALMOH, W + ';' + RAH_RAS,
         'Tested (S262; not in the screening): Seville expelled Ibn Hud\'s governor (al-Baji, 1234), returned to him, then to the Almohad caliph al-Rashid (1238; DBE) and later recognised the Hafsids, governed by its notables until Ferdinand III\'s conquest (1248); whether the city acted as a state of its own between these recognitions needs sources not read here (defer; re-test at the G11 close).',
         '已检验（S262；不在筛选中）：塞维利亚逐伊本·胡德之总督（巴吉，1234年），复归之，继奉穆瓦希德哈里发拉希德（1238年；西班牙传记大辞典），后承认哈夫斯王朝，由显贵治理至费尔南多三世征服（1248年）；该城于诸次承认之间是否以自身国家行事，需此处未读之资料（暂缓；于G11收尾时再检验）。')]:
    XS.append(d.add_exclusion(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren, reason_zh=rzh))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-22)
CW = [(GRA, 'Emirate of Granada', 'same', 'Q238445', 'Snapshots 1241–1491 (31.5 to 13.0 thousand km²; date_check: no layer 1232–1240)', '快照1241—1491年（3.15万至1.30万平方公里；date_check：1232—1240年无图层）'),
      (IRM, 'Taifa of Murcia', 'same', 'Q921067', 'Snapshots 1066–1084 (6.3; date_check: 1066–1078 the Tahirid taifa, P02150, 1079–1080 under Seville)', '快照1066—1084年（0.63万；date_check：1066—1078年为塔希尔家族泰法P02150，1079—1080年属塞维利亚）'),
      (CID, 'Taifa of Valencia', 'same', 'Q676811', 'Snapshots 1094–1098 (11.8), El Cid\'s Valencia drawn under the taifa\'s name (D1 a)', '快照1094—1098年（1.18万），以泰法之名所绘之熙德巴伦西亚（D1 a）'),
      (VMU, 'Taifa of Murcia', 'same', 'Q921067', 'Snapshots 1147–1176 (9.4, 77.9, 70.0; date_check: 1173–1176 after the Almohad conquest)', '快照1147—1176年（0.94万、7.79万、7.00万；date_check：1173—1176年晚于穆瓦希德征服）'),
      (VMU, 'Taifa of Valencia', 'contains', 'Q676811', 'Snapshots 1147–1151 (53.7), Valencia under Ibn Mardanish\'s brother (D7 a)', '快照1147—1151年（5.37万），伊本·马尔达尼什之弟治下之巴伦西亚（D7 a）'),
      (COR2, 'Taifa of Córdoba', 'same', 'Q2285679', 'Snapshots 1147–1151 (15.3; date_check: after the polity ended in 1146)', '快照1147—1151年（1.53万；date_check：晚于1146年本政权终止）'),
      (NIE2, 'Taifa of Niebla', 'same', 'Q2668600', 'Snapshots 1147–1151 (1.5)', '快照1147—1151年（0.15万）'),
      (NIE2, 'Taifa of Tejada', 'contains', 'Q2522604', 'Snapshots 1147–1151 (2.3), al-Bitruji\'s Tejada', '快照1147—1151年（0.23万），比特鲁吉之特哈达'),
      (MUH, 'Taifa of Murcia', 'same', 'Q921067', 'Snapshots 1236–1249 (7.8; date_check: 1244–1249 the Castilian protectorate after 1243)', '快照1236—1249年（0.78万；date_check：1244—1249年为1243年后之卡斯蒂利亚保护国）'),
      (VAZ, 'Taifa of Valencia', 'same', 'Q676811', 'Snapshots 1236–1240 (7.8; date_check: 1239–1240 after the conquest of 1238; 1241–1249 is not this polity)', '快照1236—1240年（0.78万；date_check：1239—1240年晚于1238年之征服；1241—1249年非本政权）'),
      (NIEM, 'Taifa of Niebla', 'same', 'Q2668600', 'Snapshots 1236–1249 (1.6 and 1.4, the city without the Algarve)', '快照1236—1249年（0.16万与0.14万，城市而不含阿尔加维）')]
for pid_, name, rel, q, nen, nzh in CW:
    d.set_crosswalk(pid_, name, relation=rel, wikidata=q, note_en=nen, note_zh=nzh, source=CLIO)
d.set_crosswalk(ZAR, 'Taifa of Zaragoza', relation='same', wikidata='Q33061', note_en='Snapshots 1015–1110 (1.7 to 38.9); no layer for the rump at Rueda (1110–1131, D2 a)',
                note_zh='快照1015—1110年（0.17万至3.89万）；鲁埃达之残余（1110—1131年，D2 a）无图层', source=CLIO)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Western Qin (no. 6: C C C C C C, a typical small state); Kamakura shogunate 1221–1274 (no. 5: C B B C B C);
# Kingdom of Benin 1440–1600 (no. 18: B B B B B B); Republic of Venice 1205–1508 (no. 21: A B A B A B).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LTD = g('C', 'Limited evidence; a typical small state of its age assumed (G5).', '证据有限；按同期典型小国评定（G5）。')
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
AT = g('B', 'Andalusi irrigation, silk and ceramics.', '安达卢斯之灌溉、丝绸与陶瓷。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
SMALLW = g('C', 'Local wars of a small taifa.', '小泰法之地方战事。')
BRIEF = g('D', 'A brief rising soon overrun.', '短暂起事旋即被征服。')
HE = g('C', 'A hereditary emirate with a small court.', '有小型宫廷之世袭埃米尔国。')
QG = g('C', 'A qadi\'s government of one city.', '一城之卡迪政府。')
AGR = g('C', 'Irrigated farming and a market town.', '灌溉农业与集镇。')
WARE = g('D', 'Famine and war in the last Almoravid years.', '穆拉比特末年之饥荒与战乱。')
COEX = g('C', 'Muslims and Jews; few Christians left.', '穆斯林与犹太人；基督徒已少。')
NAS_T = g('B', 'Nasrid silk, ceramics and irrigation.', '纳斯尔之丝绸、陶瓷与灌溉。')
NAS_E = g('B', 'Silk and dried fruit traded through the Genoese.', '经热那亚人贸易之丝绸与干果。')
RT = {
  ZAR: [CC(AGR, LTD, OC, NT, g('C', 'A king without his capital, Aragon\'s ally.', '失其首都、为阿拉贡盟友之国王。'), LTD)],
  GRA: [CC(AGR, g('B', 'Won Granada, Almería and Málaga from Ibn Hud.', '自伊本·胡德手中夺取格拉纳达、阿尔梅里亚与马拉加。'), OC, AT, g('C', 'A new dynasty built on frontier allies.', '依恃边疆盟友之新王朝。'), g('C', 'Refugees from the lost cities.', '来自失陷诸城之难民。')),
        CC(NAS_E, g('C', 'Served Castile at Seville (1248).', '于塞维利亚为卡斯蒂利亚效力（1248年）。'), g('B', 'The Alhambra begun.', '始建阿尔罕布拉宫。'), NAS_T, g('B', 'Stable rule under a vassal treaty.', '藩属条约下之稳定统治。'), g('C', 'Absorbing Muslim refugees.', '吸纳穆斯林难民。')),
        CC(NAS_E, g('B', 'Held its own between Castile and the Marinids.', '于卡斯蒂利亚与马林王朝间自保。'), g('B', 'Ibn al-Khatib\'s predecessors; the Generalife.', '伊本·哈提卜之前辈；赫内拉利费宫。'), NAS_T,
           g('C', 'Palace coups and the Ashqilula revolt.', '宫廷政变与阿什奇卢拉之叛。'), ORD),
        CC(NAS_E, g('C', 'Algeciras lost; truces with Castile.', '失阿尔赫西拉斯；与卡斯蒂利亚休战。'), g('A', 'The Court of the Lions; Ibn al-Khatib and Ibn Zamrak.', '狮子院；伊本·哈提卜与伊本·赞拉克。'), NAS_T,
           g('B', 'Viziers and a strong sultanate.', '维齐尔与强盛之苏丹国。'), g('B', 'A dense, prosperous Muslim society.', '稠密而繁荣之穆斯林社会。')),
        CC(NAS_E, g('C', 'Antequera lost (1410).', '失安特克拉（1410年）。'), OC, NAS_T, g('C', 'Peaceful successions, a palace coup.', '和平继承与一次宫廷政变。'), ORD),
        CC(g('C', 'Tribute and war drain the treasury.', '贡赋与战争耗竭国库。'), g('C', 'La Higueruela lost; Gibraltar lost.', '败于伊格鲁埃拉；失直布罗陀。'), OC, NAS_T,
           g('D', 'Four depositions; Castile\'s pretenders.', '四度废立；卡斯蒂利亚所扶之觊觎者。'), g('C', 'Noble factions such as the Banu Sarraj.', '萨拉吉家族等贵族派系。')),
        CC(g('C', 'Recovery under a strong sultan.', '强势苏丹下之恢复。'), g('C', 'Raids; tribute refused.', '袭掠；拒绝纳贡。'), OC, NAS_T, g('C', 'Authority restored, then family strife.', '权威恢复，继而家族纷争。'), ORD),
        CC(g('D', 'War and siege ruin the land.', '战争与围城使土地残破。'), g('D', 'Defeat by the Catholic Monarchs\' artillery.', '败于天主教双王之火炮。'), OC, NAS_T,
           g('D', 'Three rival sultans in a civil war.', '三苏丹相争之内战。'), g('D', 'Enslavement at Málaga; flight overseas.', '马拉加居民遭奴役；外逃海外。'))],
  BGH: [CC(g('C', 'Corsairing and island farming.', '海盗与岛屿农业。'), g('C', 'Held off the Almohads for decades.', '数十年间抵御穆瓦希德王朝。'), OC, NT, HE, g('C', 'Almoravid refugees on the islands.', '岛上之穆拉比特流亡者。')),
        CC(g('C', 'Corsairing; supplies for the Ifriqiyan war.', '海盗；供应伊夫里基亚之战。'), g('C', 'Repeated Almohad attacks repelled until 1203.', '屡次击退穆瓦希德之攻至1203年。'), OC, NT, HE, LTD)],
  IRM: [CC(AGR, SMALLW, OC, NT, g('C', 'A general ruling a city on his own.', '自主统治一城之将领。'), LTD)],
  CID: [CC(g('C', 'Tribute and the booty of war.', '贡赋与战利品。'), g('B', 'Almoravid armies defeated at Cuarte and Bairén.', '于夸尔特与拜伦击败穆拉比特军。'), g('C', 'A cathedral and the legend of the Cantar.', '主教座堂与《熙德之歌》之传说。'), NT,
           g('C', 'A conqueror\'s personal rule.', '征服者之个人统治。'), g('C', 'A Muslim city under a Christian lord.', '基督教领主治下之穆斯林城市。'))],
  VMU: [CC(WARE, SMALLW, OC, NT, g('D', 'Soldiers making and unmaking rulers.', '士兵废立统治者。'), ORD),
        CC(g('B', 'The "morabetinos lupinos" and Italian trade.', '“狼王第纳尔”与意大利贸易。'), g('B', 'Resisted the Almohads for 25 years.', '抵御穆瓦希德王朝25年。'), g('B', 'The palaces of Monteagudo and Dar al-Sughra.', '蒙特阿古多与小宫之宫殿。'), AT,
           g('C', 'Personal rule through kinsmen and mercenaries.', '依靠亲族与雇佣兵之个人统治。'), ORD)],
  MER: [CC(WARE, BRIEF, g('C', 'Ibn Qasi\'s Sufi treatise.', '伊本·卡西之苏菲论著。'), NT, g('C', 'A Sufi imamate with Mahdist claims.', '自称马赫迪之苏菲伊玛目政权。'), LTD)],
  COR2: [CC(WARE, BRIEF, OC, NT, QG, ORD)],
  NIE2: [CC(AGR, SMALLW, OC, NT, HE, LTD)],
  MAL2: [CC(g('C', 'The port of Málaga.', '马拉加港。'), SMALLW, OC, NT, QG, g('C', 'Unpopular taxes.', '不得人心之赋税。'))],
  GUA: [CC(AGR, SMALLW, OC, NT, HE, LTD)],
  MUH: [CC(g('C', 'Tribute of 1,000 dinars a day to Castile.', '每日向卡斯蒂利亚纳贡千第纳尔。'), g('D', 'Defeated at Jerez; Córdoba lost.', '败于赫雷斯；失科尔多瓦。'), OC, AT, g('C', 'A loose realm of cities under the Abbasid name.', '奉阿拔斯之名之松散城市联合。'), ORD),
        CC(AGR, LTD, OC, NT, g('D', 'A faqih\'s coup in a shrinking realm.', '日蹙之国中教法学家之政变。'), ORD),
        CC(AGR, SMALLW, OC, NT, g('D', 'Revolts of Orihuela and Lorca.', '奥里韦拉与洛尔卡之叛。'), ORD),
        CC(AGR, SMALLW, OC, NT, g('C', 'Seeking Castile\'s protection.', '寻求卡斯蒂利亚之保护。'), ORD)],
  VAZ: [CC(g('C', 'The huerta under siege.', '受围之平原。'), g('D', 'Burriana and the Puig lost; the city taken.', '失布里亚纳与普伊格；城陷。'), g('C', 'Ibn al-Abbar, the vizier-poet.', '维齐尔诗人伊本·阿巴尔。'), NT, HE, ORD)],
  NIEM: [CC(AGR, g('C', 'Resisted Ibn Hud\'s siege (1235).', '顶住伊本·胡德之围（1235年）。'), OC, NT, HE, LTD),
         CC(AGR, g('D', 'Besieged and taken by Alfonso X.', '为阿方索十世所围取。'), OC, NT, g('C', 'A vassal emir paying tribute.', '纳贡之藩属埃米尔。'), LTD)],
  MEN: [CC(g('C', 'Island farming and trade with Islamic ports.', '岛屿农业与对伊斯兰港口之贸易。'), g('D', 'Submitted without a fight.', '不战而降。'), OC, NT, g('C', 'A qadi and notables under a treaty.', '条约下之卡迪与显贵。'), LTD),
        CC(g('C', 'Trade with Ifriqiya and Majorca.', '与伊夫里基亚及马略卡之贸易。'), g('D', 'No army able to resist the conquest of 1287.', '无力抵御1287年征服之军力。'), g('C', 'Said ibn Hakam\'s court and library.', '赛义德·伊本·哈卡姆之宫廷与藏书。'), NT,
           g('C', 'An orderly tributary under strict Islamic law.', '严守伊斯兰教法之有序纳贡国。'), ORD)]}
SRC_R = dict(SRCR)
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
rate(PH[ZAR][3], RT[ZAR][0], SRCR[ZAR])
for pid_ in ALL:
    rows = ph_rows(pid_)
    assert len(rows) == len(RT[pid_]), (pid_, len(rows), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows, RT[pid_]):
        rate(sid, gr, SRC_R[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid_ in ALL + (ZAR,):
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL + (ZAR,):
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', len(DEL), '; totals', {p: len(d.rulers(p)) for p in ALL + (ZAR,)})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
