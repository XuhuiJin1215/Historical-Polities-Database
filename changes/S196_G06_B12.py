"""S196 — S3-G06-B12: Caspian, Daylamite and Iranian dynasties, 650–1100 (the Bavandids, Tahirids, Saffarids, Sajids, Sallarids, Ziyarids, Banu Ilyas,
Buyids, Rawwadids, Hasanwayhids and Kakuyids; adds the Alids of Tabaristan, the Justanids, the Shaddadids and the Annazids; tests the Masmughans of Damavand,
the Dulafids, the Zaydi imams of Daylam after 928, the Shaddadids of Ani and the Buyid lines of Ray and Hamadan).
APPLIED 2026-11-17 with D1 b (Xuhui: the Tahirids kept for now, reviewed with similar cases at the Stage 3 close) and D2–D10 a. Report notes/sessions/2026-11-17-S196-G06-B12.md. Template: changes/S195_G06_B11.py.
West Asia Rules R1–R8 (standards v1.51). Batch size: 46 phases under the defaults (W1 guide about 45); about 140 ruler rows researched.

Switches (recommendation first; see the report):
  D1 The Tahirids (P00331): 'a' removed: caliphal governors of Khurasan who remitted its revenue to Baghdad and were each appointed by the caliph
     fail I1 on the S195 D4 reading (Kennedy: "a partnership"); the I1 example and the §3.4 row go to the roadmap for the next amendment |
     'b' kept 821–873 (the standards' own example of nominal suzerainty).
  D2 The Bavand start: 'a' c. 772 (Sharwin I, the first ruler in the contemporary record; Bav and his successors are known only from the
     13th-century local histories; traditional start 651) | 'b' 651 (legacy).
  D3 The Bavandids 1006–1074: 'a' a dependency gap (Qabus ended the Kayusiyya's rule in 1006; Bavandid princes kept mountain districts as Ziyarid and
     then Seljuk vassals; the Ispahbadiyya rose in 1074) | 'b' one span 839–1210 (legacy).
  D4 The Alids of Tabaristan (S184 C134): 'a' one polity with a gap 900–914 (the Zaydi state restored by al-Utrush after 14 years; enwiki and Cliopatria
     one entity) | 'b' two polities (the Hasanid emirate 864–900; the state of al-Utrush and his successors 914–928).
  D5 The Justanid end (S184 C129): 'a' c. 930 (Iranica: the last king named in the sources lost power before 931, when the Sallarids conquered Daylam) |
     'b' 1004 (enwiki's list after Madelung).
  D6 The Masmughans of Damavand (S184 C124, test): 'a' added c. 651–760 (named rulers in 651 and 748–760; tribute only; war with Abu Muslim's army and
     with the Dabuyids) | 'b' recorded i4.
  D7 The Dulafids (S184 C131, test): 'a' recorded i5_v3 (hereditary governors of Jibal, confirmed by the caliphs, "to whom they remained firmly loyal",
     Bosworth) | 'b' added c. 867–896.
  D8 The Buyid lines of Ray and Hamadan (S184 R4 a test): 'a' one polity (P00406), as S184 expected | 'b' the Buyid amirate of Ray (984–1029) and the
     Buyid amirate of Hamadan (997–1024) added.
  D9 The Shaddadids of Ani (S184 C140, test): 'a' recorded i5_v1 (Ani sold to Manuchihr by the Seljuks, 1072; later Georgian vassals) |
     'b' added 1072–1124.
  D10 The Annazid end (S184 C145): 'a' 1050 (Tughril reinstated the family in fiefs he assigned) | 'b' c. 1117 (enwiki).

Run from the repo root:  python changes/S196_G06_B12.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'D9', 'D10')
SW = {k: os.environ.get(f'S196_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7, A8, A9, A10 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S196')
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
BAV, TAH, SAF, SAJ, SAL, ZIY, ILY, BUY, RAW, HAS, KAK = ('P00282', 'P00331', 'P00350', 'P00361', 'P00393', 'P00402', 'P00403', 'P00406', 'P00372',
                                                        'P00428', 'P00444')
ABB, SAM, GHA, SEL, NIZ, QRV, KHW, GEO, BAG, SHI, ZUN, BAV2 = ('P00313', 'P00329', 'P00433', 'P00471', 'P00496', 'P00246', 'P00492', 'P00445', 'P00359',
                                                              'P00353', 'P00292', 'P01406')
TAG = ('S3-G06-B12 (S196): ', 'S3-G06-B12（S196）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')

IRTA, IRBA, IRAZ, IRMO, IRZI, IRRA, IRKA, IRJO, IRAL, IRSH, IRAN, IRDO, IREL, BOSD, BRSA, BRBU, ARBU, BRHA = (
    'iranica_taherids', 'iranica_bavandids', 'iranica_azerbaijan_iv', 'iranica_mosaferids', 'iranica_ziyarids', 'iranica_rawwadids', 'iranica_kakuyids',
    'iranica_jostanids', 'iranica_alids_tabarestan', 'iranica_shaddadids', 'iranica_annazids', 'iranica_dolafids', 'iranica_elyasids', 'bosworth_nid_dulafids',
    'britannica_saffarids', 'britannica_buyids', 'archnet_buyid_timeline', 'britannica_hasanwayhids')

# ------------------------------------------------------------------ sources (independent sources read 2026-11-17)
for args in [
        (IRTA, 'E. L. Daniel, "Taherids", Encyclopaedia Iranica; with "Khorasan vi" (read through search extracts)', 'https://iranicaonline.org/articles/taherid-dynasty', DATE,
         'Read through search extracts: a line of governors of Khorasan (205–59/821–73); Taher omitted the caliph\'s name from the Friday sermon in Jomada I 207/September–October '
         '822 and died soon after; "the settlement thus reached left the caliph his sovereignty"; Abdallah was confirmed in the post by al-Mu\'tasim (833).'),
        (IRBA, 'W. Madelung, "Āl-e Bāvand (Bavandids)", Encyclopaedia Iranica (read through a search extract)', 'https://www.iranicaonline.org/?p=5170', DATE,
         'Read through a search extract: a dynasty ruling Tabarestan from at least the 2nd/8th century until 750/1349; Sharvin\'s grandson Shahriar b. Qaren (before 201 to 210/817 '
         'to 825–26); after the overthrow of Mazyar in 224/839 Qaren was restored to his ancestral kingdom and converted to Islam in 227/842.'),
        (IRAZ, 'C. E. Bosworth, "Azerbaijan iv. Islamic history to 1941", Encyclopaedia Iranica (read through search extracts)', 'https://www.iranicaonline.org/articles/azerbaijan-iv', DATE,
         'Read through search extracts: in ca. 279/892 the caliph al-Mu\'tadid appointed Mohammad b. Abi\'l-Saj as governor of Azerbaijan and Armenia, and the family of the Sajids ruled '
         'there for nearly forty years, until the killing of Fath b. Mohammad.'),
        (IRMO, 'C. E. Bosworth, "Mosaferids", Encyclopaedia Iranica (2000) (read through search extracts)', 'https://iranicaonline.org/articles/mosaferids', DATE,
         'Read through search extracts: in 307/919–20 Mohammad b. Mosafer killed the Jostanid Ali; in 330/941 his sons deposed him and the dynasty split into two branches; in 379/989–90 '
         'Fakhr al-Dawla captured Shamiran and held it until his death in 387/997; Ebrahim (II) b. Marzban (II) then regained it; Naser-e Khosrow praised the lands of Jostan b. Ebrahim (1046).'),
        (IRZI, 'C. E. Bosworth, "Ziyarids" and "Anuševān b. Manučehr", Encyclopaedia Iranica (read through search extracts)', 'https://iranicaonline.org/articles/ziyarids', DATE,
         'Read through search extracts: a minor dynasty of the Caspian coastlands (931–ca. 1090); after the defeat of 940 Vošmgir became effectively a vassal of the Samanids; Qabus gave '
         'refuge to Fakhr al-Dawla and was expelled; the emirate was drawn into the Ghaznavid orbit in 1029.'),
        (IRRA, 'A. C. S. Peacock, "Rawwadids", Encyclopaedia Iranica (2017) (read through search extracts)', 'https://iranicaonline.org/articles/rawwadids', DATE,
         'Read through search extracts: a family of Arab descent that controlled Tabriz and north-eastern Azarbaijan; Abu\'l-Hayja Hosayn paid tribute to Marzban in 955/6; in 979 or '
         'shortly after the Rawwadids took most of the Mosaferid lands in Azarbaijan.'),
        (IRKA, 'C. E. Bosworth, "Kakuyids" and "ʿAlāʾ-al-dawla Moḥammad", Encyclopaedia Iranica (read through search extracts)', 'https://www.iranicaonline.org/?p=1366', DATE,
         'Read through search extracts: a dynasty of Deylamite origin that ruled in western Persia, Jebal and Kurdistan about 1008–51 as independent princes, and thereafter locally as '
         'feudatories of the Great Saljuqs until the mid-12th century; governor of Isfahan for the Buyids before 1007–08; his coins expressed dependence on Majd al-Dawla, but in practice he '
         'behaved largely as an independent sovereign.'),
        (IRJO, 'M. Pezeshk, "Jostanids", Encyclopaedia Iranica (2009) (read through a search extract)', 'https://www.iranicaonline.org/?p=4257', DATE,
         'Read through a search extract: a local dynasty that ruled from Rudbar in Deylam; Jostan was most likely king of Deylam about 791, when the Alid Yahya b. Abd-Allah came there; the '
         'last king mentioned in the sources is Mahdi son of Khosrow-Firuz, who lost power before 931 when the Salarids conquered Deylam; Kasravi\'s suggestion that they continued as minor '
         'princes for another century is a possibility.'),
        (IRAL, 'W. Madelung, "ʿAlids of Ṭabarestān, Daylamān, and Gīlān", Encyclopaedia Iranica (1985) (read in a summary of the page)', 'https://iranicaonline.org/articles/alids-of-tabarestan-daylaman-and-gilan', DATE,
         'Read through a summary of the page: Hasan b. Zayd took Tabarestan from the Taherids in 250/864; after Mohammad b. Zayd\'s death (287/900) Tabarestan came under Samanid rule; '
         'Naser Otrush restored Zaydi rule in 301/914 and died in 304/917; Hasan b. Qasem was mortally wounded in 316/928; after 928 the Alids of Hawsam and eastern Gilan held no continuous '
         'territory and were often "mere pawns" of the Buyids, Ziyarids and Daylamite chiefs.'),
        (IRSH, 'A. C. S. Peacock, "Shaddadids", Encyclopaedia Iranica (read through search extracts)', 'https://iranicaonline.org/articles/shaddadids', DATE,
         'Read through search extracts: a Caucasian dynasty of Kurdish origin reigning from about 950 until 1200, first in Dvin and Ganja, later in Ani; Mohammad b. Shaddad took advantage of '
         'Mosaferid decline to establish himself in Dvin in about 951; the Ta\'rikh Bab al-abwab covers the dynasty to the collapse of its Ganja branch in 1075.'),
        (IRAN, '"ʿAnnazids", Encyclopaedia Iranica (read through search extracts)', 'https://iranicaonline.org/articles/annazids-banu-annaz-a-kurdish-dynasty-r', DATE,
         'Read through search extracts: a Kurdish dynasty (380–510/990–1117) on the Iran–Iraq frontier (Kermanshah, Holwan, Dinavar, Shahrazur, Daquqa, Bandanijin); in 397/1006 Badr b. '
         'Hasanuya drove Abu\'l-Fath to seek refuge in Baghdad; Abu\'l-Shawk\'s thirty-six-year rule ended with his death at Sirvan in Ramadan 437/April 1046.'),
        (IRDO, 'F. M. Donner, "Dolafids", Encyclopaedia Iranica (1995) (read through search extracts)', 'https://www.iranicaonline.org/?p=8407', DATE,
         'Read through search extracts: a family of Arab origin, of the tribe of Ejl, that became politically prominent in western Persia during the 9th century; the fertile region around '
         'Karaj became the centre of the Dolafid patrimony.'),
        (IREL, 'C. E. Bosworth, "Āl-e Elyās", Encyclopaedia Iranica (read with the web-fetch tool)', 'https://www.iranicaonline.org/?p=5175', DATE,
         'Read with the web-fetch tool: Mohammad b. Elyas moved into Kerman in 320/932, established himself there as an independent ruler and was driven out by Makan b. Kaki in 322/934; '
         'he took refuge in Sistan and returned early in the following period (c. 325/937), ruling independently under nominal Samanid suzerainty; royal insignia from al-Moti (348/959–60); '
         'Azod al-Dawla conquered Kerman in 357/968; a dirham of Mohammad dated 334/945–46.'),
        (BOSD, 'C. E. Bosworth, The New Islamic Dynasties (1996), "The Dulafids" (read through a search extract of a copy)', 'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/75.php', DATE,
         'Read through a search extract: Abu Dulaf\'s centre of power became the ighar, a hereditary tax-free concession centred on Karaj; his son Abd al-Aziz and the latter\'s sons, all '
         'functioning as governors for the Abbasids, succeeded him, confirmed by the caliphs (to whom they remained firmly loyal) but minting their own coins.'),
        (BRSA, 'Encyclopaedia Britannica, "Saffarid dynasty" (read through a search extract)', 'https://www.britannica.com/topic/Saffarid-dynasty', DATE,
         'Read through a search extract: the founder Ya\'qub ibn Layth al-Saffar took control of his native province, Seistan, about 866; he marched against Baghdad in 876 and was defeated '
         'at Dayr al-Aqul; the caliph acknowledged his brother and successor Amr (879) as governor of Khorasan, Isfahan, Fars, Seistan and Sindh.'),
        (BRBU, 'Encyclopaedia Britannica, "Buyid dynasty" and "Iraq: the Buyid period (932–1062)" (read through search extracts)', 'https://www.britannica.com/place/Iraq/The-Buyid-period-932-1062', DATE,
         'Read through search extracts: an element of stability was regained in 945 when Baghdad was taken by the Buyid chief Mu\'izz al-Dawla; the Buyids provided native rule in western '
         'Iran and Iraq between the Abbasid and Seljuq eras.'),
        (ARBU, 'Archnet, "Timeline: Buyid (932–1062)" (read through a search extract)', 'https://next.archnet.org/collections/2356', DATE,
         'Read through a search extract: Fakhr al-Dawla, the son of Rukn al-Dawla, "was the senior member of the family" when he died in 997; his widow (Sayyida) then ruled Ray for her son '
         'Majd al-Dawla.'),
        (BRHA, 'Encyclopaedia Britannica, "Ḥasanwayhid dynasty" and "Badr ibn Hasanwayh" (read through search extracts)', 'https://britannica.com/topic/Hasanwayhid-dynasty', DATE,
         'Read through search extracts: a Kurdish dynasty founded by Hasanwayh ibn Husayn, a Barzikani leader; with the support of Adud al-Dawla Badr emerged victorious and most of his brothers '
         'were killed; when his Buyid patron died in 983 Badr retained his position and ruled more or less without challenge until his death in 1014.')]:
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

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.amol', 'Amol', '阿莫勒', 'Amol, Mazandaran', '马赞德兰省阿莫勒', 'IRN', '36.470', '52.347', 'Q331078', 'Chief town of lowland Tabaristan; capital of the Alids', '塔巴里斯坦低地之主城；阿里朝之都'),
        ('place.maragheh', 'Maragheh', '马拉盖', 'Maragheh, East Azerbaijan', '东阿塞拜疆省马拉盖', 'IRN', '37.389', '46.238', 'Q605021', 'First seat of the Sajids', '萨吉王朝最初之驻地'),
        ('place.ray', 'Ray', '赖伊', 'Ray, Tehran', '德黑兰省赖伊', 'IRN', '35.597', '51.434', 'Q636188', 'Chief city of Jibal; capital of the Buyids of Ray', '吉巴勒之主城；赖伊白益家之都'),
        ('place.hamadan', 'Hamadan', '哈马丹', 'Hamadan, Hamadan', '哈马丹省哈马丹', 'IRN', '34.798', '48.515', 'Q28587', 'City of Jibal; seat of Buyid and Kakuyid princes', '吉巴勒之城；白益与卡库伊诸王公之驻地'),
        ('place.ganja', 'Ganja', '占贾', 'Ganja, Ganja-Dashkasan', '占贾-达什卡桑区占贾', 'AZE', '40.683', '46.361', 'Q131290', 'Capital of the Shaddadids of Arran from 971', '971年起阿兰沙达德家之都'),
        ('place.hulwan', 'Hulwan', '胡勒万', 'Sarpol-e Zahab, Kermanshah', '克尔曼沙阿省萨尔波勒扎哈卜', 'IRN', '34.459', '45.861', 'Q765582', 'Seat of the Annazids at the head of the Zagros pass (modern Sarpol-e Zahab)', '安纳兹家之驻地，扼扎格罗斯山口（今萨尔波勒扎哈卜）')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, note_en=nen, note_zh=nzh)
if A6:
    d.add_term('places', id='place.damavand', en='Damavand', zh='达马万德', modern_en='Damavand, Tehran', modern_zh='德黑兰省达马万德', country='IRN', lat='35.696', lon='52.047',
               wikidata='Q745055', source=W, note_en='Seat of the Masmughans', note_zh='马斯穆罕家之驻地')
for pid_, lat, lon, qid in (('place.nishapur', '36.206', '58.793', 'Q131350'), ('place.zaranj', '30.960', '61.860', 'Q475802'), ('place.ardabil', '38.252', '48.297', 'Q180103'),
                            ('place.tarom', '36.900', '48.917', 'Q1271024'), ('place.gorgan', '36.837', '54.437', 'Q188155'), ('place.isfahan', '32.665', '51.670', 'Q42053'),
                            ('place.shiraz', '29.610', '52.542', 'Q6397066'), ('place.bardsir', '29.927', '56.576', 'Q2159871'), ('place.tabriz', '38.067', '46.300', 'Q80053'),
                            ('place.dinavar', '34.583', '47.433', 'Q15214054'), ('place.ani', '40.508', '43.573', 'Q546010'), ('place.yazd', '31.882', '54.340', 'Q182394'),
                            ('place.alamut_castle', '36.445', '50.586', 'Q4706020')):
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S196)')
if A6:
    d.add_term('titles', id='title.masmughan', en='Masmughan', zh='马斯穆罕', parent='', gender='m', rank_note='',
               note_en='"Great one of the Magians": the Sasanian-era title of the lords of Damavand; kept untranslated (A.4)', note_zh='“祆教祭司之长”：达马万德领主沿用之萨珊时代称号；保留原称（A.4）', source=W)

# ------------------------------------------------------------------ 1. adds
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
ALI = ALI2 = JUS = SHA = ANN = MAS = DUL = RAY = HAM = ANI = None
# Alids of Tabaristan (D4)
AL_EN = ('S184 C134. The Zaydi state of the Alids in Tabaristan, with its capital at Amol. Starts in 864, when the people of Ruyan and western Tabaristan, with the Daylamites, '
         'revolted against the Tahirid governors and invited the Hasanid Hasan ibn Zayd from Ray; he took Amol and ruled as al-Da\'i ila\'l-Haqq. He was expelled three times '
         '(865, 869, 874) and each time came back with Daylamite support; he held Gorgan and for a time Ray. His brother Muhammad ibn Zayd survived Rafi\' ibn Harthama\'s '
         'invasion (889–892) and received his allegiance. ' + (
         'The first span ends in 900, when the Samanids killed Muhammad near Gorgan and took Tabaristan. ' if A4 else
         'Ends in 900, when the Samanids killed Muhammad near Gorgan and took Tabaristan; the Zaydi state restored by al-Utrush (914) is a polity of its own (S196 D4 b). ')
         + T_A[0] + 'the dirhams of Hasan ibn Zayd and al-Tabari\'s annals (from 864).')
AL_ZH = ('S184 C134。阿里后裔于塔巴里斯坦之栽德派国家，都阿莫勒。以864年为始：时鲁扬与塔巴里斯坦西部之民偕德莱木人起而反抗塔希尔家总督，自赖伊迎哈桑后裔哈桑·本·栽德；其取阿莫勒，号“达伊·伊拉·哈格”。'
         '三度被逐（865、869、874年），每次均借德莱木人之助返回；据戈尔甘，一度据赖伊。其弟穆罕默德·本·栽德挺过拉菲·本·哈尔萨马之入侵（889—892年），并受其效忠。' + (
         '第一存续区间止于900年：时萨曼王朝于戈尔甘附近杀穆罕默德，取塔巴里斯坦。' if A4 else
         '900年萨曼王朝于戈尔甘附近杀穆罕默德、取塔巴里斯坦而终；阿特鲁什所复之栽德派国家（914年）自为一政权（S196 D4 b）。')
         + T_A[1] + '哈桑·本·栽德之迪尔汗与塔巴里编年史（864年起）。')
AL2_EN = ('After a gap (900–914: the Samanids held Tabaristan), the Husaynid al-Hasan al-Utrush, who had served the first Zaydi rulers and converted the Daylamites and Gilites, '
          'defeated the Samanids on the Burrud and took Amol (914): the Zaydi state restored by its own process, the recognition of an Alid imam by the community, after 14 years '
          '(§3.2, §3.3; S196 D4 a). His commander and designated successor Hasan ibn Qasim was twice driven out by al-Utrush\'s sons (919, 923–926); real power passed to Daylamite '
          'and Gilite chiefs (Makan ibn Kaki, Asfar ibn Shiruya). Ends in 928, when Hasan ibn Qasim was mortally wounded by Mardavij after Asfar\'s victory, and Tabaristan passed to '
          'the Samanids and their commanders.')
AL2_ZH = ('经中断（900—914年：萨曼王朝据塔巴里斯坦）后，曾事奉首代栽德派统治者、并使德莱木人与吉兰人改宗之侯赛因后裔哈桑·阿特鲁什于布鲁德河败萨曼军、取阿莫勒（914年）：栽德派国家依其自身程序（社群承认一位阿里后裔伊玛目）于14年后复兴'
          '（§3.2、§3.3；S196 D4 a）。其统帅及指定继承人哈桑·本·卡西姆两度为阿特鲁什诸子所逐（919年、923—926年）；实权归德莱木与吉兰首领（马坎·本·卡基、阿斯法尔·本·希鲁亚）。'
          '928年哈桑·本·卡西姆于阿斯法尔胜后为马尔达维季所伤致死，塔巴里斯坦归萨曼王朝及其将领而终。')
AL_F = {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Alids of Tabaristan', 'name_zh': '塔巴里斯坦阿里朝', 'qualifier_en': '', 'qualifier_zh': '',
        'enwiki': 'Alid dynasties of northern Iran', 'wikidata': 'Q1990528', 'founder_en': 'Hasan ibn Zayd', 'founder_zh': '哈桑·本·栽德'}
AL_PH1 = [P(864, 884, 'Hasan ibn Zayd', '哈桑·本·栽德',
            'From the revolt of 864: Hasan ibn Zayd at Amol, his three expulsions and returns with the Daylamites, Gorgan and Ray, until his death (884).',
            '自864年起事起：哈桑·本·栽德据阿莫勒，三度被逐复借德莱木人返回，戈尔甘与赖伊，至其卒（884年）止。'),
          P(884, 900, 'Muhammad ibn Zayd', '穆罕默德·本·栽德',
            'From Muhammad ibn Zayd\'s succession (884): the usurper of 884, Rafi\' ibn Harthama\'s occupation and allegiance, until the Samanid victory near Gorgan (900).',
            '自穆罕默德·本·栽德继位（884年）起：884年之篡位者，拉菲·本·哈尔萨马之占领与效忠，至萨曼王朝于戈尔甘附近获胜（900年）止。')]
AL_PH2 = [P(914, 928, 'Al-Utrush and Hasan ibn Qasim', '阿特鲁什与哈桑·本·卡西姆',
            ('The whole second span: ' if A4 else 'The whole polity: ') + 'from al-Utrush\'s victory on the Burrud (914): the Nasiri princes, Hasan ibn Qasim and the Daylamite chiefs, until Hasan ibn Qasim\'s death (928).',
            ('第二存续区间全部：' if A4 else '整个政权：') + '自阿特鲁什于布鲁德河获胜（914年）起：纳西尔系诸王子、哈桑·本·卡西姆与德莱木首领，至哈桑·本·卡西姆卒（928年）止。')]
if A4:
    ALI = add('ali', AL_F, [SP(864, 900, 'enwiki;' + IRAL, AL_EN, AL_ZH, sp='exact', ep='exact'), SP(914, 928, 'enwiki;' + IRAL, AL2_EN, AL2_ZH, tag=False, sp='exact', ep='exact')],
              AL_PH1 + AL_PH2, 'enwiki;' + IRAL, TAG[0] + 'S184 C134 (D4 a: gap 900–914)')
else:
    ALI = add('ali', {**AL_F, 'qualifier_en': 'Hasanid emirate', 'qualifier_zh': '哈桑系埃米尔国'}, [SP(864, 900, 'enwiki;' + IRAL, AL_EN, AL_ZH, sp='exact', ep='exact')],
              AL_PH1, 'enwiki;' + IRAL, TAG[0] + 'S184 C134 (D4 b)')
    A2B_EN = ('S184 C134 (second part; S196 D4 b). The Zaydi state of al-Hasan al-Utrush and his successors at Amol. Starts in 914, when al-Utrush, a Husaynid, defeated the '
              'Samanids on the Burrud and took Amol; a different branch of the Alids after 14 years of Samanid rule, so a polity of its own (D4 b). His commander Hasan ibn Qasim was '
              'twice driven out by al-Utrush\'s sons (919, 923–926), and real power passed to Daylamite chiefs. Ends in 928, when Hasan ibn Qasim was mortally wounded by Mardavij. '
              + T_A[0] + 'al-Tabari and Ibn Isfandiyar (914).')
    A2B_ZH = ('S184 C134（第二部分；S196 D4 b）。哈桑·阿特鲁什及其继承者于阿莫勒之栽德派国家。以914年为始：时侯赛因后裔阿特鲁什于布鲁德河败萨曼军、取阿莫勒；萨曼统治14年后另一支阿里后裔，故自为一政权（D4 b）。'
              '其统帅哈桑·本·卡西姆两度为阿特鲁什诸子所逐（919年、923—926年），实权归德莱木首领。928年哈桑·本·卡西姆为马尔达维季所伤致死而终。' + T_A[1] + '塔巴里与伊本·伊斯凡迪亚尔（914年）。')
    ALI2 = add('ali2', {**AL_F, 'qualifier_en': 'Nasirid state', 'qualifier_zh': '纳西尔系国家', 'founder_en': 'Al-Hasan al-Utrush', 'founder_zh': '哈桑·阿特鲁什', 'wikidata': ''},
               [SP(914, 928, 'enwiki;' + IRAL, A2B_EN, A2B_ZH, sp='exact', ep='exact')], AL_PH2, 'enwiki;' + IRAL, TAG[0] + 'S184 C134 (D4 b, second polity)')
# Justanids (D5)
JU_EN = ('S184 C129. The kings of Daylam of the Justanid house, with their seat in the Rudbar of Alamut. Starts c. 791, when Justan, king of Daylam, received the Alid Yahya ibn '
         'Abd Allah and supported his rising against Harun al-Rashid (792), until the Barmakid al-Fadl persuaded him to hand Yahya over. Marzuban ibn Justan converted to Islam '
         '(805), and the house adopted Zaydi Shi\'ism; Justan III joined the Alid rising in Tabaristan and his kin married into the Sallarids. ' + (
         'Ends c. 930, when the Sallarids under Muhammad ibn Musafir, who had killed the Justanid Ali (919), conquered Daylam; the last king named in the sources, the son of Khusrau Firuz, lost '
         'power before 931 (Iranica; S196 D5 a). Nominal end: 1004 (Khusrau Shah, last in Madelung\'s list; the later Justanids were local lords at Rudbar under the Sallarids and the Buyids). ' if A5 else
         'After the Sallarid conquest of Daylam (c. 930) the house kept Rudbar and allied itself with the Buyids. Ends in 1004 with Khusrau Shah, the last king in Madelung\'s list (S196 D5 b); '
         'later Justanids may have acknowledged the Ghaznavids and the Seljuks. ')
         + 'Precision circa, certainty disputed. ' + T_A[0] + 'al-Tabari\'s annals (Justan and Yahya ibn Abd Allah, 792).')
JU_ZH = ('S184 C129。朱斯坦家之德莱木诸王，驻阿剌模忒之鲁德巴尔。以约791年为始：时德莱木王朱斯坦接纳阿里后裔叶海亚·本·阿卜杜拉，并支持其反哈伦·拉希德之起事（792年），后巴尔马克家之法德勒说服其交出叶海亚。'
         '马尔祖班·本·朱斯坦改奉伊斯兰教（805年），其家奉栽德派什叶主义；朱斯坦三世参与塔巴里斯坦阿里后裔之起事，其族与萨拉里家联姻。' + (
         '约930年萨拉里家穆罕默德·本·穆萨菲尔（曾杀朱斯坦家之阿里，919年）征服德莱木而终；史料所载末王（霍斯陆·菲鲁兹之子）于931年前失位（伊朗百科全书；S196 D5 a）。'
         '名义终止：1004年（霍斯陆沙，马德隆列表之末王；其后朱斯坦家为萨拉里与白益治下鲁德巴尔之地方领主）。' if A5 else
         '萨拉里家征服德莱木（约930年）后其家保有鲁德巴尔，并与白益家结盟。1004年霍斯陆沙（马德隆列表之末王）而终（S196 D5 b）；其后朱斯坦家或奉伽色尼与塞尔柱为宗主。')
         + '精度约数，确定性有争议。' + T_A[1] + '塔巴里编年史（朱斯坦与叶海亚·本·阿卜杜拉，792年）。')
JUS = add('jus', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Justanid dynasty', 'name_zh': '朱斯坦王朝', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Justanids', 'wikidata': 'Q3813830', 'founder_en': 'Justan I', 'founder_zh': '朱斯坦一世'},
          [SP(791, 930 if A5 else 1004, 'enwiki;' + IRJO, JU_EN, JU_ZH, cert='disputed')],
          [P(791, 864, 'Kings of Daylam', '德莱木诸王',
             'From Justan I and Yahya ibn Abd Allah (c. 791): the conversion of Marzuban (805) and the Zaydi refugees in Daylam, until the Alid rising in Tabaristan (864).',
             '自朱斯坦一世与叶海亚·本·阿卜杜拉（约791年）起：马尔祖班改宗（805年）与德莱木之栽德派避难者，至塔巴里斯坦阿里后裔起事（864年）止。'),
           P(864, 930, 'Justan III and the Alid wars', '朱斯坦三世与阿里朝诸战',
             'From the Alid rising (864): Justan III\'s alliance with the Zaydi rulers, the Sallarid marriages and the killing of Ali (919), until the Sallarid conquest of Daylam (c. 930).',
             '自阿里后裔起事（864年）起：朱斯坦三世与栽德派统治者结盟，与萨拉里家联姻及阿里遇害（919年），至萨拉里家征服德莱木（约930年）止。')]
          + ([] if A5 else [P(930, 1004, 'Lords of Rudbar', '鲁德巴尔诸领主',
                               'From the Sallarid conquest of Daylam (c. 930): Justan IV, Manadhar and Khusrau Shah at Rudbar as allies of the Buyids, until Khusrau Shah (1004).',
                               '自萨拉里家征服德莱木（约930年）起：朱斯坦四世、马纳扎尔与霍斯陆沙于鲁德巴尔，与白益家结盟，至霍斯陆沙（1004年）止。')]),
          'enwiki;' + IRJO, TAG[0] + 'S184 C129 (D5 the end)')
# Shaddadids (Dvin and Ganja)
SH_EN = ('S184 C140. The Kurdish Shaddadid dynasty of Dvin and Ganja, of the Hadhbani tribe. Starts in 951, when Muhammad ibn Shaddad took advantage of the Sallarid decline to '
         'establish himself at Dvin with his kin and followers. The first span ends in 954, when he could not hold Dvin against the Sallarids and fled to Vaspurakan. '
         + T_A[0] + 'the Ta\'rikh Bab al-abwab of the 11th century, in Münejjim Bashi (borderline under rule 2), and the coins of Fadl I (from 985).')
SH_ZH = ('S184 C140。库尔德沙达德王朝，出自哈兹巴尼部，据德文与占贾。以951年为始：时穆罕默德·本·沙达德乘萨拉里家之衰，携族人与追随者据德文。第一存续区间止于954年：时其不能守德文以抗萨拉里家，逃往瓦斯普拉坎。'
         + T_A[1] + '11世纪之《打耳班史》（见于明哲姆巴什，依规则2为临界）与法德勒一世之钱币（985年起）。')
SH2_EN = ('After a gap (954–971: the Sallarids held Dvin), Muhammad\'s son Lashkari I took Ganja from the Sallarids (971) and won Arran as far as Shamkir and Barda: the same house '
          'after 17 years (§3.3). Fadl I took Dvin from the Bagratids (1022); Abu\'l-Aswar Shavur, lord of Dvin, took Ganja (1049) and fought the Byzantines and the Georgians. '
          'Tughril received his submission (1054), and the Shaddadids were Seljuk vassals with their own succession and wars (Fadl II\'s invasion of Georgia, 1068). Ends in 1075, '
          'when Alp Arslan annexed the last Shaddadid lands and deposed Fadl III; a cadet line ruled Ani under the Seljuks (S196 D9). Nominal end: 1086 (Fadl III held Ganja again '
          'for a few months in 1085–1086 before Malik-Shah removed him).')
SH2_ZH = ('经中断（954—971年：萨拉里家据德文）后，穆罕默德之子拉什卡里一世自萨拉里家手中取占贾（971年），得阿兰至沙姆基尔与巴尔达：同一家族于17年后复兴（§3.3）。法德勒一世自巴格拉特家手中取德文（1022年）；'
          '德文之主阿布勒·阿斯瓦尔·沙乌尔取占贾（1049年），与拜占庭及格鲁吉亚交战。图格鲁勒受其臣服（1054年），沙达德家为塞尔柱附庸而自主继承与征战（法德勒二世侵格鲁吉亚，1068年）。'
          '1075年阿尔斯兰吞并沙达德家余地、废法德勒三世而终；一支旁系于塞尔柱治下据阿尼（S196 D9）。名义终止：1086年（法德勒三世于1085—1086年复据占贾数月，后为马利克沙所逐）。')
SHA = add('sha', {'evidence_tier': 'A', 'present_day_codes': 'AZE;ARM', 'name_en': 'Shaddadid dynasty', 'name_zh': '沙达德王朝', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Shaddadids', 'wikidata': 'Q960395', 'founder_en': 'Muhammad ibn Shaddad', 'founder_zh': '穆罕默德·本·沙达德'},
          [SP(951, 954, 'enwiki;' + IRSH, SH_EN, SH_ZH), SP(971, 1075, 'enwiki;' + IRSH, SH2_EN, SH2_ZH, tag=False, sp='exact', ep='exact')],
          [P(951, 954, 'Muhammad ibn Shaddad at Dvin', '穆罕默德·本·沙达德据德文',
             'The whole first span: from Muhammad\'s seizure of Dvin (951) until his flight to Vaspurakan (954).',
             '第一存续区间全部：自穆罕默德据德文（951年）起，至其逃往瓦斯普拉坎（954年）止。'),
           P(971, 1049, 'Ganja: Lashkari I to Lashkari II', '占贾：拉什卡里一世至拉什卡里二世',
             'From the capture of Ganja (971): Arran from Shamkir to Barda, Fadl I\'s long reign and his capture of Dvin (1022), until Lashkari II\'s death (1049).',
             '自取占贾（971年）起：自沙姆基尔至巴尔达之阿兰，法德勒一世之长久在位及其取德文（1022年），至拉什卡里二世卒（1049年）止。'),
           P(1049, 1075, 'Abu\'l-Aswar Shavur and his sons', '阿布勒·阿斯瓦尔·沙乌尔及其诸子',
             'From Abu\'l-Aswar\'s seizure of Ganja (1049): wars with Byzantium and Georgia, Seljuk suzerainty (1054), until Alp Arslan\'s annexation (1075).',
             '自阿布勒·阿斯瓦尔取占贾（1049年）起：与拜占庭及格鲁吉亚之战，塞尔柱宗主权（1054年），至阿尔斯兰吞并（1075年）止。')],
          'enwiki;' + IRSH, TAG[0] + 'S184 C140 (gap 954–971)')
# Annazids (D10)
AN_EN = ('S184 C145. The Kurdish Annazid dynasty of the Shadhanjan tribe, at Hulwan on the Iran–Iraq frontier. Starts c. 991, when Abu\'l-Fath Muhammad ibn Annaz, attached to the '
         'Buyid Baha al-Dawla as a chamberlain, established himself at Hulwan; he took Daquqa from the Uqaylids (997) and destroyed the lords of Khaniqin (999). Badr ibn Hasanwayh drove him '
         'out for a time (1006). His son Abu\'l-Shawq took the Hasanwayhid lands (1015), defeated the Buyid Shams al-Dawla near Kermanshah and checked the Oghuz (1029); his brothers '
         'held Shahrizor and Mandali. Ibrahim Yinal\'s Turkmens overran their lands (1045–1047). ' + (
         'Ends in 1050, when Muhalhil paid homage to Tughril, who reinstated the family in fiefs he assigned (Muhalhil at Sirwan and Shahrizor, Sa\'di at the two Rawands, Surkhab at Dizh-i '
         'Mahaki): a choice of the overlord (V1; S196 D10 a). Nominal end: c. 1117 (the last Annazids as Seljuk fief-holders). ' if A10 else
         'Muhalhil paid homage to Tughril (1050) and the family held its lands under the Seljuks; Surkhab ibn Badr was rich in horsemen until his death (1106). Ends c. 1117, when the '
         'Annazids are said to have collapsed (S196 D10 b). ')
         + 'Precision circa. ' + T_A[0] + 'the chronicle of Hilal al-Sabi (from 991).')
AN_ZH = ('S184 C145。沙赞詹部之库尔德安纳兹王朝，驻伊朗—伊拉克边境之胡勒万。以约991年为始：时作为白益家巴哈·道拉侍从之阿布勒·法特赫·穆罕默德·本·安纳兹据胡勒万；其自欧盖勒家手中取达古格（997年），灭哈尼金诸领主（999年）。'
         '巴德尔·本·哈桑韦希一度逐之（1006年）。其子阿布勒·肖克取哈桑韦希家之地（1015年），于克尔曼沙阿附近败白益家沙姆斯·道拉，并阻乌古斯人（1029年）；其诸弟据沙赫里佐尔与曼达利。易卜拉欣·伊纳勒之土库曼人蹂躏其地（1045—1047年）。' + (
         '1050年穆哈勒希勒向图格鲁勒称臣，后者以其所分之采邑重立其家（穆哈勒希勒于锡尔万与沙赫里佐尔，萨阿迪于二拉万德，苏尔哈卜于马哈基堡）：宗主之选（V1；S196 D10 a）而终。'
         '名义终止：约1117年（末代安纳兹家为塞尔柱采邑领主）。' if A10 else
         '穆哈勒希勒向图格鲁勒称臣（1050年），其家于塞尔柱治下保有其地；苏尔哈卜·本·巴德尔骑兵众多，至其卒（1106年）。约1117年安纳兹家据说衰亡而终（S196 D10 b）。')
         + '精度约数。' + T_A[1] + '希拉勒·萨比编年史（991年起）。')
ANN = add('ann', {'evidence_tier': 'A', 'present_day_codes': 'IRN;IRQ', 'name_en': 'Annazid dynasty', 'name_zh': '安纳兹王朝', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Annazids', 'wikidata': 'Q564671', 'founder_en': 'Abu\'l-Fath Muhammad ibn Annaz', 'founder_zh': '阿布勒·法特赫·穆罕默德·本·安纳兹'},
          [SP(991, 1050 if A10 else 1117, 'enwiki;' + IRAN, AN_EN, AN_ZH, ep='exact' if A10 else 'circa')],
          [P(991, 1010, 'Abu\'l-Fath Muhammad', '阿布勒·法特赫·穆罕默德',
             'From the establishment at Hulwan (c. 991): wars with the Uqaylids, the Mazyadids and the Hasanwayhids, until Abu\'l-Fath\'s death (1010).',
             '自据胡勒万（约991年）起：与欧盖勒家、马兹亚德家及哈桑韦希家之战，至阿布勒·法特赫卒（1010年）止。'),
           P(1010, 1050 if A10 else 1046, 'Abu\'l-Shawq and Muhalhil' if A10 else 'Abu\'l-Shawq', '阿布勒·肖克与穆哈勒希勒' if A10 else '阿布勒·肖克',
             'From Abu\'l-Shawq\'s succession (1010): the Hasanwayhid lands (1015), Kermanshah, the feuds with his brothers and the Kakuyids, ' +
             ('Ibrahim Yinal\'s invasion and Abu\'l-Shawq\'s death at Sirwan (1046), until Muhalhil\'s homage to Tughril (1050).' if A10 else 'until his death at Sirwan (1046).'),
             '自阿布勒·肖克继位（1010年）起：哈桑韦希家之地（1015年），克尔曼沙阿，与诸弟及卡库伊家之争，' +
             ('易卜拉欣·伊纳勒之入侵与阿布勒·肖克卒于锡尔万（1046年），至穆哈勒希勒向图格鲁勒称臣（1050年）止。' if A10 else '至其卒于锡尔万（1046年）止。'))]
          + ([] if A10 else
             [P(1046, 1117, 'Under the Seljuks', '塞尔柱治下',
                'From Abu\'l-Shawq\'s death (1046): Ibrahim Yinal\'s invasion, the homage to Tughril (1050), Sa\'di\'s revolt (1053) and Surkhab ibn Badr, until the end of the house (c. 1117).',
                '自阿布勒·肖克卒（1046年）起：易卜拉欣·伊纳勒之入侵，向图格鲁勒称臣（1050年），萨阿迪之叛（1053年）与苏尔哈卜·本·巴德尔，至其家之终（约1117年）止。')]),
          'enwiki;' + IRAN, TAG[0] + 'S184 C145 (D10 the end)')
# Masmughans of Damavand (D6)
if A6:
    MA_EN = ('S184 C124 (tested; S196 D6 a). The lords of Damavand and Larijan with the Sasanian title of Masmughan ("great one of the Magians"), of the House of Karen. Starts c. 651, '
             'when Mardanshah of Damavand, after helping the Mihranid Siyavakhsh of Ray against the Arabs, made peace in return for an annual tribute. The Masmughans ambushed Abu Muslim\'s '
             'general Musa ibn Ka\'b (748/9) and kept their Zoroastrian rule in the mountains. Abarwiz fell out with his brother and went over to al-Mansur (758/9). Ends in 760, when the '
             'Abbasid army that conquered Tabaristan defeated and captured the Masmughan with his daughters. The rulers between Mardanshah and the brothers are not known. Precision circa, '
             'certainty disputed. ' + T_A[0] + 'al-Tabari\'s annals (Mardanshah, 651; borderline under rule 3: the next record is of 748).')
    MA_ZH = ('S184 C124（检验；S196 D6 a）。卡伦家族之达马万德与拉里詹领主，袭萨珊称号“马斯穆罕”（祆教祭司之长）。以约651年为始：时达马万德之马尔丹沙助赖伊之米赫兰家西亚瓦赫什抗阿拉伯人后，以每年纳贡求和。'
             '马斯穆罕家伏击阿布·穆斯林之将穆萨·本·卡卜（748/9年），于山中保其祆教统治。阿巴尔维兹与其兄弟不和，投奔曼苏尔（758/9年）。760年征服塔巴里斯坦之阿拔斯军败擒马斯穆罕及其诸女而终。'
             '马尔丹沙与二兄弟之间诸统治者不详。精度约数，确定性有争议。' + T_A[1] + '塔巴里编年史（马尔丹沙，651年；依规则3为临界：次一记载在748年）。')
    MAS = add('mas', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Masmughans of Damavand', 'name_zh': '达马万德马斯穆罕王朝', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Masmughans of Damavand', 'wikidata': 'Q11936115', 'founder_en': 'Mardanshah', 'founder_zh': '马尔丹沙'},
              [SP(651, 760, W, MA_EN, MA_ZH, cert='disputed', ep='exact')],
              [P(651, 760, 'Masmughans of Damavand', '达马万德之马斯穆罕家',
                 'The whole polity: from Mardanshah\'s peace with the Arabs (c. 651): tribute, the ambush of Abu Muslim\'s army (748/9) and the quarrel of the brothers, until the Abbasid conquest (760).',
                 '整个政权：自马尔丹沙与阿拉伯人议和（约651年）起：纳贡，伏击阿布·穆斯林之军（748/9年）与兄弟不和，至阿拔斯征服（760年）止。')],
              W, TAG[0] + 'S184 C124 (D6 a)')
# Dulafids (D7 b)
if not A7:
    DU_EN = ('S184 C131 (tested; S196 D7 b). The Dulafid dynasty of the Banu Ijl at Karaj in Jibal. Starts c. 867, when the Dulafids, hereditary governors of Jibal holding their '
             'domains as a tax-free fief and minting their own coins, began to act as independent rulers during the Anarchy at Samarra and the caliph sent two punitive campaigns against '
             'them (867). Ahmad ibn Abd al-Aziz moved between the Saffarids and the Abbasids and defeated Amr ibn al-Layth (886). Ends in 896, when al-Mu\'tadid deposed the Dulafids and '
             'installed a caliphal governor at Isfahan; Abu Layla\'s guerrilla war ended with his death (898). Nominal start: c. 840 (Abd al-Aziz succeeded his father Abu Dulaf as governor). '
             + T_A[0] + 'the Dulafid coins and al-Tabari\'s annals.')
    DU_ZH = ('S184 C131（检验；S196 D7 b）。伊吉勒部之杜拉夫王朝，据吉巴勒之卡拉季。以约867年为始：时以免税采邑领有其地、自铸钱币之吉巴勒世袭总督杜拉夫家，于萨迈拉无政府时期开始以独立统治者自居，哈里发两度遣军讨之（867年）。'
             '艾哈迈德·本·阿卜杜勒-阿齐兹周旋于萨法尔与阿拔斯之间，败阿慕尔·本·莱斯（886年）。896年穆阿台迪德废杜拉夫家、于伊斯法罕设哈里发总督而终；阿布·莱拉之游击战以其死（898年）告终。'
             '名义起始：约840年（阿卜杜勒-阿齐兹继其父阿布·杜拉夫为总督）。' + T_A[1] + '杜拉夫家钱币与塔巴里编年史。')
    d.add_term('places', id='place.karaj_abi_dulaf', en='Karaj Abi Dulaf', zh='卡拉季（阿布·杜拉夫）', modern_en='near Arak, Markazi', modern_zh='中央省阿拉克附近', country='IRN',
               lat='34.05', lon='49.65', wikidata='', source=W, note_en='Seat of the Dulafids between Hamadan and Isfahan (hand point, approximate; no article)',
               note_zh='杜拉夫家之驻地，介于哈马丹与伊斯法罕之间（手定坐标，约略；无条目）')
    DUL = add('dul', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Dulafid dynasty', 'name_zh': '杜拉夫王朝', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Dulafid dynasty', 'wikidata': 'Q2615561', 'founder_en': 'Abu Dulaf al-Ijli', 'founder_zh': '阿布·杜拉夫·伊吉利'},
              [SP(867, 896, 'enwiki;' + BOSD, DU_EN, DU_ZH, cert='disputed', ep='exact')],
              [P(867, 896, 'Dulafids of Karaj', '卡拉季之杜拉夫家',
                 'The whole polity: from the punitive campaigns of 867: Abd al-Aziz, Dulaf and Ahmad between the Saffarids and the Abbasids, until the deposition of the house (896).',
                 '整个政权：自867年之讨伐起：阿卜杜勒-阿齐兹、杜拉夫与艾哈迈德周旋于萨法尔与阿拔斯之间，至其家被废（896年）止。')],
              'enwiki;' + BOSD, TAG[0] + 'S184 C131 (D7 b)')
# Buyid amirates of Ray and Hamadan (D8 b)
if not A8:
    RY_EN = ('S184 R4 a test (S196 D8 b). The Buyid amirate of Ray (Jibal) under the line of Rukn al-Dawla. Starts in 984, when Fakhr al-Dawla, with the vizier al-Sahib ibn Abbad, '
             'returned to Ray after Mu\'ayyad al-Dawla\'s death and did not acknowledge his nephews in Baghdad and Shiraz; he was the senior member of the family, took the title shahanshah, '
             'and fought the Samanids, the Ziyarids and the Buyids of Iraq on his own account. His widow Sayyida Shirin governed for their son Majd al-Dawla (997–1028). Ends in 1029, when '
             'Mahmud of Ghazni deposed Majd al-Dawla. ' + T_A[0] + 'the coins of Fakhr al-Dawla and the letters of al-Sahib ibn Abbad.')
    RY_ZH = ('S184 R4 a检验（S196 D8 b）。鲁克纳·道拉一系之赖伊（吉巴勒）白益埃米尔国。以984年为始：时法赫尔·道拉于穆艾亚德·道拉卒后偕维齐尔萨希卜·本·阿巴德返赖伊，不奉巴格达与设拉子之诸侄；其为家族之长，称沙汉沙，'
             '自行与萨曼、齐亚尔及伊拉克白益家交战。其遗孀赛义达·希琳为其子马吉德·道拉执政（997—1028年）。1029年伽色尼之马哈茂德废马吉德·道拉而终。' + T_A[1] + '法赫尔·道拉之钱币与萨希卜·本·阿巴德之书信。')
    RAY = add('ray', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Buyid amirate of Ray', 'name_zh': '赖伊白益埃米尔国', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Majd al-Dawla', 'wikidata': '', 'founder_en': 'Fakhr al-Dawla', 'founder_zh': '法赫尔·道拉'},
              [SP(984, 1029, 'enwiki;' + ARBU, RY_EN, RY_ZH, sp='exact', ep='exact')],
              [P(984, 997, 'Fakhr al-Dawla', '法赫尔·道拉',
                 'From Fakhr al-Dawla\'s return to Ray (984): al-Sahib ibn Abbad, Gorgan and Tabaristan, the wars with Iraq and the Samanids, until his death (997).',
                 '自法赫尔·道拉返赖伊（984年）起：萨希卜·本·阿巴德，戈尔甘与塔巴里斯坦，与伊拉克及萨曼之战，至其卒（997年）止。'),
               P(997, 1029, 'Majd al-Dawla and Sayyida Shirin', '马吉德·道拉与赛义达·希琳',
                 'From Majd al-Dawla\'s accession (997): the regency of Sayyida Shirin, the loss of Gorgan, Hamadan and the Kakuyid governors, until Mahmud\'s conquest (1029).',
                 '自马吉德·道拉即位（997年）起：赛义达·希琳摄政，失戈尔甘、哈马丹与卡库伊家总督之坐大，至马哈茂德之征服（1029年）止。')],
              'enwiki;' + ARBU, TAG[0] + 'S184 R4 a test (D8 b)')
    HM_EN = ('S184 R4 a test (S196 D8 b). The Buyid amirate of Hamadan. Starts in 997, when on Fakhr al-Dawla\'s death his younger son Shams al-Dawla received Hamadan and Kermanshah; '
             'he made war on his brother at Ray (1014–1015), on the Hasanwayhids and on the Annazids, with Avicenna as his vizier. His son Sama\' al-Dawla succeeded him (1021). Ends in 1024, '
             'when the Kakuyid Ala al-Dawla took Hamadan. ' + T_A[0] + 'Avicenna\'s autobiography and the coins of Shams al-Dawla.')
    HM_ZH = ('S184 R4 a检验（S196 D8 b）。哈马丹白益埃米尔国。以997年为始：时法赫尔·道拉卒，其幼子沙姆斯·道拉得哈马丹与克尔曼沙阿；其与赖伊之兄交战（1014—1015年），亦攻哈桑韦希家与安纳兹家，以伊本·西那为维齐尔。'
             '其子萨马·道拉继位（1021年）。1024年卡库伊家阿拉·道拉取哈马丹而终。' + T_A[1] + '伊本·西那之自传与沙姆斯·道拉之钱币。')
    HAM = add('ham', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Buyid amirate of Hamadan', 'name_zh': '哈马丹白益埃米尔国', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Shams al-Dawla', 'wikidata': '', 'founder_en': 'Shams al-Dawla', 'founder_zh': '沙姆斯·道拉'},
              [SP(997, 1024, W, HM_EN, HM_ZH, sp='exact', ep='circa')],
              [P(997, 1024, 'Shams al-Dawla and Sama\' al-Dawla', '沙姆斯·道拉与萨马·道拉',
                 'The whole polity: from Shams al-Dawla\'s accession at Hamadan (997): the wars with Ray, the Hasanwayhids and the Annazids, until the Kakuyid conquest (1024).',
                 '整个政权：自沙姆斯·道拉于哈马丹即位（997年）起：与赖伊、哈桑韦希家及安纳兹家之战，至卡库伊家之征服（1024年）止。')],
              W, TAG[0] + 'S184 R4 a test (D8 b)')
# Shaddadids of Ani (D9 b)
if not A9:
    AN2_EN = ('S184 C140 (second part; S196 D9 b). The Shaddadid emirate of Ani. Starts in 1072, when the Seljuks sold Ani to Manuchihr ibn Shavur, son of Abu\'l-Aswar of Ganja; he '
              'rebuilt its walls and married into the Bagratid nobility, and his son Abu\'l-Aswar Shavur II succeeded him (1118). Ends in 1124, when Ani surrendered to David IV of Georgia. '
              'The later emirs (1125–1199) held Ani as vassals installed by Georgia or the Eldiguzids and are not included. ' + T_A[0] + 'the Manuchihr mosque inscriptions and Vardan Areveltsi.')
    AN2_ZH = ('S184 C140（第二部分；S196 D9 b）。阿尼之沙达德埃米尔国。以1072年为始：时塞尔柱人将阿尼售予占贾阿布勒·阿斯瓦尔之子马努切赫尔·本·沙乌尔；其重修城墙，与巴格拉特贵族联姻，其子阿布勒·阿斯瓦尔·沙乌尔二世继位（1118年）。'
              '1124年阿尼降于格鲁吉亚大卫四世而终。其后诸埃米尔（1125—1199年）为格鲁吉亚或埃尔迪居兹家所立之附庸，不计。' + T_A[1] + '马努切赫尔清真寺铭文与阿列韦尔齐之瓦尔丹。')
    ANI = add('ani', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Shaddadid dynasty', 'name_zh': '沙达德王朝', 'qualifier_en': 'emirate of Ani', 'qualifier_zh': '阿尼埃米尔国',
                      'enwiki': 'Manuchihr ibn Shavur', 'wikidata': '', 'founder_en': 'Manuchihr ibn Shavur', 'founder_zh': '马努切赫尔·本·沙乌尔'},
              [SP(1072, 1124, 'enwiki;' + IRSH, AN2_EN, AN2_ZH, cert='disputed', sp='exact', ep='exact')],
              [P(1072, 1124, 'Manuchihr and Shavur II', '马努切赫尔与沙乌尔二世',
                 'The whole polity: from the sale of Ani to Manuchihr (1072): the walls, the Bagratid marriages and Shavur II\'s plots, until the Georgian capture (1124).',
                 '整个政权：自阿尼售予马努切赫尔（1072年）起：城墙，与巴格拉特家联姻及沙乌尔二世之谋，至格鲁吉亚取之（1124年）止。')],
              'enwiki;' + IRSH, TAG[0] + 'S184 C140 (D9 b)')

# ------------------------------------------------------------------ 1b. names
NAMES = [(BUY, 'historiographic', 'Buwayhids', '布韦希王朝', '', '', 'The Arabic form of the dynasty\'s name', '王朝名之阿拉伯语形式'),
         (SAL, 'historiographic', 'Musafirids', '穆萨菲尔王朝', '', '', 'After Musafir, father of the founder (Iranica "Mosaferids")', '依创立者之父穆萨菲尔（伊朗百科全书“Mosaferids”）'),
         (BAV, 'historiographic', 'Bavandids', '巴文德家', '', '', 'After the ancestor Bav', '依其始祖巴夫'),
         (ALI, 'historiographic', 'Zaydids of Tabaristan', '塔巴里斯坦栽德派', '', '', 'After the Zaydi branch of Shi\'ism', '依什叶派栽德支')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=(TAG[0] if tag else '') + en, note_zh=(TAG[1] if tag else '') + zh, drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Bavand dynasty (P00282; D2, D3)
BA1_EN = ('The Bavand dynasty of the eastern mountains of Tabaristan, with its seat at Perim; its rulers styled themselves kings of Tabaristan with the Sasanian title ispahbadh. ' + (
          'Starts c. 772 with Sharwin I, the first ruler in the contemporary record: with the Karenid Vandad Hormozd he led the highland revolt of 782–785, and he promised Harun al-Rashid '
          'loyalty and the land tax (805) (S196 D2 a). Traditional (nominal) start: 651 (Bav, said to be a Sasanian prince who rallied the highlanders against the Arabs; he and his '
          'successors Surkhab I, Mihr Mardan and Surkhab II are known only from the local histories of the 13th century, and the Dabuyids held the local lords as vassals until 760). ' if A2 else
          'Starts c. 651 in the tradition of the local histories (Bav, said to be a Sasanian prince who rallied the highlanders against the Arabs; certainty disputed, S196 D2 b); the '
          'dynasty enters the contemporary record with Sharwin I (c. 772), who led the highland revolt of 782–785 with the Karenid Vandad Hormozd. ')
          + 'His grandson Shahriyar I drove out the Karenid Mazyar. Ends in 825, when Mazyar, back with the caliph\'s support, killed Shahriyar\'s son Shapur and united the highlands. '
          + T_A[0] + 'al-Tabari\'s annals (Sharwin, from 782).')
BA1_ZH = ('塔巴里斯坦东部山区之巴文德王朝，驻佩里姆；其君自称塔巴里斯坦之王，用萨珊称号伊斯帕赫巴德。' + (
          '以约772年沙尔温一世为始，其为同时代记载所见之首位统治者：与卡伦家之万达德·霍尔莫兹德领导782—785年山区起事，并向哈伦·拉希德许以效忠与土地税（805年）（S196 D2 a）。'
          '传统（名义）起始：651年（巴夫，相传为萨珊王子，率山民抗阿拉伯人；其与继任者苏尔哈卜一世、米赫尔·马尔丹、苏尔哈卜二世仅见于13世纪之地方史，且达布伊家以诸地方领主为附庸至760年）。' if A2 else
          '依地方史传统以约651年为始（巴夫，相传为萨珊王子，率山民抗阿拉伯人；确定性有争议，S196 D2 b）；王朝自沙尔温一世（约772年）始见于同时代记载，其与卡伦家之万达德·霍尔莫兹德领导782—785年山区起事。')
          + '其孙沙赫里亚尔一世逐卡伦家之马兹亚尔。825年马兹亚尔借哈里发之助返回，杀沙赫里亚尔之子沙普尔、统一山区而终。' + T_A[1] + '塔巴里编年史（沙尔温，782年起）。')
BA2_EN = ('After a gap (825–839: Mazyar held the Bavand lands), Shapur\'s brother Qarin I, who had helped Abdallah ibn Tahir\'s forces against Mazyar, was restored to his ancestral '
          'kingdom (839): the same house after 14 years (§3.3). He converted to Islam (842). The Bavandids opposed the Zaydi Alids; Rafi\' ibn Harthama tortured Rustam I to death (895), '
          'and al-Utrush forced them to accept his rule (914). ' + (
          'The span ends in 1006, when Qabus ibn Wushmagir ended the rule of the Kayusiyya line; Bavandid princes kept mountain districts as Ziyarid vassals (S196 D3 a).' if A3 else
          'After Qabus ended the rule of the Kayusiyya line (1006), Bavandid princes kept mountain districts as Ziyarid and then Seljuk vassals, and Shahriyar IV founded the Ispahbadiyya '
          'line at Sari (1074), mostly vassals of the Seljuks and later the Khwarazmshahs; Shah Ghazi Rustam defeated the Ismailis. Ends in 1210, when Rustam V was murdered and Muhammad II of '
          'Khwarazm took Tabaristan (S196 D3 b); the Kinkhwariyya line (from 1238) is P01406.'))
BA2_ZH = ('经中断（825—839年：马兹亚尔据巴文德之地）后，曾助阿卜杜拉·本·塔希尔之军攻马兹亚尔之沙普尔之弟卡林一世复归其祖国（839年）：同一家族于14年后复位（§3.3）。其改奉伊斯兰教（842年）。'
          '巴文德家与栽德派阿里后裔为敌；拉菲·本·哈尔萨马酷刑杀鲁斯塔姆一世（895年），阿特鲁什迫其接受其统治（914年）。' + (
          '本存续区间止于1006年：时卡布斯·本·武什米吉尔终结卡尤斯支之统治；巴文德诸王子以齐亚尔附庸身份保有山区诸县（S196 D3 a）。' if A3 else
          '卡布斯终结卡尤斯支之统治（1006年）后，巴文德诸王子以齐亚尔、后以塞尔柱附庸身份保有山区诸县，沙赫里亚尔四世于萨里创伊斯帕赫巴德支（1074年），多为塞尔柱、后为花剌子模沙之附庸；'
          '沙赫·加齐·鲁斯塔姆败伊斯玛仪派。1210年鲁斯塔姆五世遇害、花剌子模之穆罕默德二世取塔巴里斯坦而终（S196 D3 b）；金赫瓦里支（1238年起）为P01406。'))
BA3_EN = ('After a dependency gap (1006–1074: Bavandid princes, among them Abu Ja\'far Muhammad and Qarin II, held mountain districts as vassals of the Ziyarids and then the Seljuks), '
          'Shahriyar IV (Husam al-Dawla) founded the Ispahbadiyya line at Sari (1074): the same house regaining its kingdom (S196 D3 a). Its rulers were mostly vassals of the Seljuks and '
          'later of the Khwarazmshahs but kept their own succession and wars; Ali I and Shah Ghazi Rustam fought the Ismailis and extended their rule over Gilan, Qumis and at times Ray. '
          'Ends in 1210, when Rustam V was murdered and Muhammad II of Khwarazm took direct control of Tabaristan; the Kinkhwariyya line (from 1238) is P01406.')
BA3_ZH = ('经依附中断（1006—1074年：巴文德诸王子，如阿布·贾法尔·穆罕默德与卡林二世，以齐亚尔、后以塞尔柱附庸身份保有山区诸县）后，沙赫里亚尔四世（胡萨姆·道拉）于萨里创伊斯帕赫巴德支（1074年）：同一家族恢复其王国（S196 D3 a）。'
          '其君多为塞尔柱、后为花剌子模沙之附庸，然自主继承与征战；阿里一世与沙赫·加齐·鲁斯塔姆与伊斯玛仪派交战，并将统治扩至吉兰、库米斯，一度及赖伊。1210年鲁斯塔姆五世遇害、花剌子模之穆罕默德二世直接控制塔巴里斯坦而终；金赫瓦里支（1238年起）为P01406。')
d.set_polity(BAV, enwiki='Bavand dynasty', wikidata='Q2472640', founder_en='Sharwin I' if A2 else 'Farrukhzad', founder_zh='沙尔温一世' if A2 else '法鲁赫扎德',
             present_day_codes='IRN', source=W + ';' + IRBA)
SPN(BAV, 1, 'enwiki;' + IRBA, BA1_EN, BA1_ZH, start=772 if A2 else 651, end=825, start_precision='circa', end_precision='exact', certainty='probable' if A2 else 'disputed')
if A3:
    d.add_gap(BAV, last_year=1006, resume_year=1074, source='enwiki;' + IRBA, reason_en='S196 D3 a: Qabus ended the Kayusiyya (1006); dependency gap to the Ispahbadiyya (1074)')
SPN(BAV, 2, 'enwiki;' + IRBA, BA2_EN, BA2_ZH, tag=False, start=839, end=1006 if A3 else 1210, start_precision='exact', end_precision='exact', certainty='probable')
if A3:
    SPN(BAV, 3, W, BA3_EN, BA3_ZH, tag=False, start=1074, end=1210, start_precision='circa', end_precision='exact', certainty='probable')
BA_PH = ([P(651, 772, 'Traditional kings of Perim', '佩里姆之传说诸王',
            'From Bav in the tradition (c. 651): Farrukhzad, Surkhab I, Mihr Mardan and Surkhab II, known from the 13th-century local histories, under the Dabuyids, until Sharwin I (c. 772).',
            '自传说中之巴夫（约651年）起：法鲁赫扎德、苏尔哈卜一世、米赫尔·马尔丹与苏尔哈卜二世，见于13世纪地方史，处达布伊家之下，至沙尔温一世（约772年）止。')] if not A2 else []) + [
         P(772, 825, 'Sharwin I to Shapur', '沙尔温一世至沙普尔',
           ('The whole first span: ' if A2 else 'From Sharwin I (c. 772): ') + 'the highland revolt (782–785), loyalty and tax to Harun (805), Shahriyar I\'s war with Mazyar, until Shapur\'s death (825).',
           ('第一存续区间全部：' if A2 else '自沙尔温一世（约772年）起：') + '山区起事（782—785年），向哈伦效忠纳税（805年），沙赫里亚尔一世与马兹亚尔之战，至沙普尔卒（825年）止。'),
         P(839, 930, 'Qarin I to Sharwin II', '卡林一世至沙尔温二世',
           'From Qarin I\'s restoration (839): conversion (842), the wars with the Zaydi Alids, Rustam I\'s death (895) and al-Utrush\'s overlordship (914), until Sharwin II\'s death (930).',
           '自卡林一世复位（839年）起：改宗（842年），与栽德派阿里后裔之战，鲁斯塔姆一世之死（895年）与阿特鲁什之宗主权（914年），至沙尔温二世卒（930年）止。'),
         P(930, 1006, 'Shahriyar II to al-Marzuban', '沙赫里亚尔二世至马尔祖班',
           'From Shahriyar II\'s accession (930): the Ziyarid marriages, the Buyid and Samanid wars and the feud of al-Marzuban and Shahriyar III, until Qabus ended the Kayusiyya (1006).',
           '自沙赫里亚尔二世即位（930年）起：与齐亚尔家联姻，白益与萨曼之战，马尔祖班与沙赫里亚尔三世之争，至卡布斯终结卡尤斯支（1006年）止。')] + ([] if A3 else [
         P(1006, 1074, 'Local lords under the Ziyarids and Seljuks', '齐亚尔与塞尔柱治下之地方领主',
           'From the end of the Kayusiyya (1006): Abu Ja\'far Muhammad and Qarin II in the mountain districts as vassals, until Shahriyar IV founded the Ispahbadiyya (1074).',
           '自卡尤斯支之终（1006年）起：阿布·贾法尔·穆罕默德与卡林二世以附庸身份据山区诸县，至沙赫里亚尔四世创伊斯帕赫巴德支（1074年）止。')]) + [
         P(1074, 1142, 'Shahriyar IV to Ali I', '沙赫里亚尔四世至阿里一世',
           ('From Shahriyar IV\'s accession at Sari (1074): ' if A3 else 'From Shahriyar IV\'s accession at Sari (1074): ') + 'Seljuk vassalage, the succession wars of Qarin III and Ali I, until Shah Ghazi Rustam (1142).',
           '自沙赫里亚尔四世于萨里即位（1074年）起：塞尔柱附庸，卡林三世与阿里一世之继承战，至沙赫·加齐·鲁斯塔姆（1142年）止。'),
         P(1142, 1210, 'Shah Ghazi Rustam to Rustam V', '沙赫·加齐·鲁斯塔姆至鲁斯塔姆五世',
           'From Shah Ghazi Rustam\'s accession (1142): the war with the Ismailis, Gilan and Qumis, the Khwarazmshahs\' suzerainty, until Rustam V\'s murder (1210).',
           '自沙赫·加齐·鲁斯塔姆即位（1142年）起：与伊斯玛仪派之战，吉兰与库米斯，花剌子模沙之宗主权，至鲁斯塔姆五世遇害（1210年）止。')]
rp(BAV, BA_PH, src='enwiki;' + IRBA)

# Tahirid dynasty (P00331; D1)
if A1:
    d.remove_polity(TAH, reason_en='S196 D1 a: the Tahirids were governors of Khurasan, each appointed by the caliph, who remitted the province\'s revenue to Baghdad ("a partnership", Kennedy); '
                    'they fail I1 on the S195 D4 reading (caliphal appointees who remit revenue fail; the house\'s own succession with its own revenue passes). Kept in the Abbasid caliphate (P00313).',
                    reason_zh='S196 D1 a：塔希尔家为呼罗珊总督，每任由哈里发任命，并将行省税收解送巴格达（肯尼迪：“合伙关系”）；依S195 D4之读法（由哈里发任命且解送税收者不合；家族自主继承且自有税收者合）不合I1。归入阿拔斯哈里发国（P00313）。',
                    source='enwiki;' + IRTA)
else:
    TA_EN = ('The Tahirid governors of Khurasan, of a Persian dehqan family of the Khuza\'a clientage. Starts in 821, when al-Ma\'mun made his general Tahir ibn Husayn governor of Khurasan; '
             'Tahir omitted the caliph\'s name from the Friday sermon (822) and died. The caliphs then appointed his sons Talha (822) and Abdallah (828) and their heirs from the family; the '
             'Tahirids remitted the revenue of Khurasan to Baghdad and also held the police of Baghdad (S196 D1 b: kept as the standards\' example of nominal suzerainty, I1). Ends in 873, when '
             'the Saffarid Ya\'qub ibn al-Layth took Nishapur and captured Muhammad ibn Tahir. ' + T_A[0] + 'al-Tabari\'s annals and the coins of Tahir (821–822).')
    TA_ZH = ('呼罗珊之塔希尔家总督，出身胡扎阿部庇护之波斯德赫干家族。以821年马蒙任其将塔希尔·本·侯赛因为呼罗珊总督为始；塔希尔于星期五讲道中略去哈里发之名（822年）而卒。其后哈里发任其子塔勒哈（822年）、阿卜杜拉（828年）及其家族继承人；'
             '塔希尔家将呼罗珊税收解送巴格达，并掌巴格达之警卫（S196 D1 b：作为标准中名义宗主之例保留，I1）。873年萨法尔家雅库布·本·莱斯取内沙布尔、擒穆罕默德·本·塔希尔而终。' + T_A[1] + '塔巴里编年史与塔希尔之钱币（821—822年）。')
    d.set_polity(TAH, enwiki='Tahirid dynasty', wikidata='Q373981', present_day_codes='IRN;AFG;TKM;UZB;TJK', source=W + ';' + IRTA)
    SPN(TAH, 1, 'enwiki;' + IRTA, TA_EN, TA_ZH, start=821, end=873, start_precision='exact', end_precision='exact', certainty='probable')
    rp(TAH, [P(821, 828, 'Tahir and Talha', '塔希尔与塔勒哈',
               'Short phase: from Tahir\'s appointment (821): the omitted khutba (822), Talha\'s wars with the Kharijites of Sistan, until Abdallah\'s appointment (828).',
               '短阶段：自塔希尔受任（821年）起：略去呼图白（822年），塔勒哈与锡斯坦哈瓦利吉派之战，至阿卜杜拉受任（828年）止。'),
             P(828, 845, 'Abdallah ibn Tahir', '阿卜杜拉·本·塔希尔',
               'From Abdallah\'s appointment (828): agriculture and water law in Khurasan, the capture of Mazyar (839), until his death (845).',
               '自阿卜杜拉受任（828年）起：呼罗珊之农业与水法，擒马兹亚尔（839年），至其卒（845年）止。'),
             P(845, 873, 'Tahir II and Muhammad', '塔希尔二世与穆罕默德',
               'From Tahir II\'s accession (845): the loss of Sistan, the Zaydi rising in Tabaristan (864), until the Saffarid capture of Nishapur (873).',
               '自塔希尔二世继位（845年）起：失锡斯坦，塔巴里斯坦栽德派起事（864年），至萨法尔家取内沙布尔（873年）止。')], src='enwiki;' + IRTA)

# Saffarid dynasty (P00350)
SA1_EN = ('The Saffarid dynasty of Sistan, with its capital at Zaranj. Starts in 861, when Ya\'qub ibn al-Layth, a coppersmith and leader of the ayyar volunteers, became amir of Sistan '
          '(Britannica: about 866). He took Zabulistan and Kabul, Herat (870) and Nishapur from the Tahirids (873), and Kerman, Fars and Khuzestan; the caliph\'s army stopped him at '
          'Dayr al-Aqul (876). His brother Amr was acknowledged by the caliph as governor of Khurasan, Fars and Sistan (879) but was defeated and captured by the Samanids at Balkh (900). '
          'The first span ends in 913, when the Samanids took Sistan after the civil wars of Amr\'s heirs. ' + T_A[0] + 'the coins of Ya\'qub and al-Ya\'qubi (from 861).')
SA1_ZH = ('锡斯坦之萨法尔王朝，都扎兰季。以861年为始：时铜匠、阿亚尔义勇之首雅库布·本·莱斯为锡斯坦埃米尔（不列颠百科：约866年）。其取扎布里斯坦与喀布尔、赫拉特（870年）及塔希尔家之内沙布尔（873年），'
          '并取克尔曼、法尔斯与胡齐斯坦；哈里发之军于代尔阿古勒阻之（876年）。其弟阿慕尔受哈里发承认为呼罗珊、法尔斯与锡斯坦总督（879年），而于巴尔赫为萨曼王朝所败擒（900年）。'
          '第一存续区间止于913年：时阿慕尔诸继承人内战之后萨曼王朝取锡斯坦。' + T_A[1] + '雅库布之钱币与雅古比（861年起）。')
SA2_EN = ('After a gap (913–923: the Samanids and then caliphal officers held Sistan), Abu Ja\'far Ahmad, a great-grandson of Ya\'qub\'s brother Ali, was raised to the throne at Zaranj '
          '(923; enwiki lists him from 922): the same house in the male line after ten years (§3.3). The later Saffarids ruled Sistan alone, at times acknowledging the Samanids; Khalaf ibn '
          'Ahmad fought his son Tahir and the Ghaznavids. Ends in 1002, when Mahmud of Ghazni took Sistan and deposed Khalaf.')
SA2_ZH = ('经中断（913—923年：萨曼王朝、后为哈里发官员据锡斯坦）后，雅库布之弟阿里之曾孙阿布·贾法尔·艾哈迈德于扎兰季即位（923年；英文维基作922年）：同一王室男系于十年后复位（§3.3）。'
          '后期萨法尔家仅治锡斯坦，有时奉萨曼王朝；哈拉夫·本·艾哈迈德与其子塔希尔及伽色尼王朝交战。1002年伽色尼之马哈茂德取锡斯坦、废哈拉夫而终。')
d.set_polity(SAF, enwiki='Saffarid dynasty', wikidata='Q45310', present_day_codes='AFG;IRN;PAK', source=W + ';' + BRSA)
SPN(SAF, 1, 'enwiki;' + BRSA, SA1_EN, SA1_ZH, start=861, end=913, start_precision='exact', end_precision='exact', certainty='probable')
SPN(SAF, 2, 'enwiki;' + BRSA, SA2_EN, SA2_ZH, tag=False, start=923, end=1002, start_precision='exact', end_precision='exact', certainty='probable')
rp(SAF, [P(861, 879, 'Ya\'qub ibn al-Layth', '雅库布·本·莱斯',
           'From Ya\'qub\'s rise in Sistan (861): the conquests of Zabulistan, Kabul, Herat and Khurasan (873), Fars and Khuzestan, Dayr al-Aqul (876), until his death (879).',
           '自雅库布崛起于锡斯坦（861年）起：征服扎布里斯坦、喀布尔、赫拉特与呼罗珊（873年），法尔斯与胡齐斯坦，代尔阿古勒（876年），至其卒（879年）止。'),
         P(879, 901, 'Amr ibn al-Layth', '阿慕尔·本·莱斯',
           'From Amr\'s succession (879): the caliph\'s diploma, the wars with Rafi\' and the Dulafids, until his capture by the Samanids at Balkh (900–901).',
           '自阿慕尔继位（879年）起：哈里发之敕书，与拉菲及杜拉夫家之战，至其于巴尔赫为萨曼王朝所擒（900—901年）止。'),
         P(901, 913, 'Tahir ibn Muhammad and the civil wars', '塔希尔·本·穆罕默德与内战',
           'From Tahir\'s accession (901): the struggle for Fars, the civil war with al-Layth ibn Ali (908) and Sebük-eri\'s defection, until the Samanid conquest of Sistan (913).',
           '自塔希尔即位（901年）起：争夺法尔斯，与莱斯·本·阿里之内战（908年）与塞比克埃里之叛，至萨曼王朝征服锡斯坦（913年）止。'),
         P(923, 963, 'Abu Ja\'far Ahmad', '阿布·贾法尔·艾哈迈德',
           'From Ahmad\'s accession at Zaranj (923): Sistan alone, the patronage of Rudaki\'s generation, until his murder (963).',
           '自艾哈迈德于扎兰季即位（923年）起：仅治锡斯坦，对鲁达基一代诗人之庇护，至其遇害（963年）止。'),
         P(963, 1002, 'Khalaf ibn Ahmad', '哈拉夫·本·艾哈迈德',
           'From Khalaf\'s accession (963): the war with his son Tahir, the Samanid and Ghaznavid pressure, until Mahmud\'s conquest (1002).',
           '自哈拉夫即位（963年）起：与其子塔希尔之战，萨曼与伽色尼之压力，至马哈茂德之征服（1002年）止。')], src='enwiki;' + BRSA)

# Sajid dynasty (P00361)
SJ_EN = ('The Sajid dynasty of Azerbaijan, of Sogdian origin from Ushrusana, with its seats at Maragheh, Barda and Ardabil. Starts in 889, when the regent al-Muwaffaq appointed '
         'Muhammad ibn Abi\'l-Saj governor of Azerbaijan (Iranica: ca. 892, al-Mu\'tadid); he soon acted on his own, struck coins in his own name (898–900) and fought the Bagratids of '
         'Armenia. His brother Yusuf paid a tribute of 120,000 dinars (908–912), was invested by the caliph (909) and then stopped the payments; he took Tbilisi and Kakheti (914) and '
         'repaired the walls of Derbent. A caliphal army captured him (919); his ghulam Subuk held Azerbaijan until the caliph released him (922). Yusuf fell fighting the Qarmatians (928). '
         'Ends in 929, when his nephew Abu\'l-Musafir al-Fath was poisoned at Ardabil. ' + T_A[0] + 'the coins of Muhammad ibn Abi\'l-Saj (898–900) and al-Tabari.')
SJ_ZH = ('阿塞拜疆之萨吉王朝，出身乌斯鲁沙那之粟特人，驻马拉盖、巴尔达与阿尔达比勒。以889年为始：时摄政穆瓦法格任穆罕默德·本·阿比·萨吉为阿塞拜疆总督（伊朗百科全书：约892年，穆阿台迪德）；其旋自行其是，以己名铸币（898—900年），'
         '与亚美尼亚巴格拉特家交战。其弟优素福纳贡十二万第纳尔（908—912年），受哈里发敕封（909年），后停纳；其取第比利斯与卡赫季（914年），修杰尔宾特城墙。哈里发军擒之（919年），其古拉姆苏布克据阿塞拜疆至哈里发释之（922年）。'
         '优素福与卡尔马特人交战而死（928年）。929年其侄阿布勒·穆萨菲尔·法特赫于阿尔达比勒遭毒杀而终。' + T_A[1] + '穆罕默德·本·阿比·萨吉之钱币（898—900年）与塔巴里。')
d.set_polity(SAJ, enwiki='Sajid dynasty', wikidata='Q3432153', present_day_codes='IRN;AZE;ARM;GEO', source=W + ';' + IRAZ)
SPN(SAJ, 1, 'enwiki;' + IRAZ, SJ_EN, SJ_ZH, start=889, end=929, start_precision='circa', end_precision='exact', certainty='probable')
rp(SAJ, [P(889, 901, 'Muhammad ibn Abi\'l-Saj', '穆罕默德·本·阿比·萨吉',
           'From Muhammad\'s appointment (889): Maragheh and Barda, the wars with Smbat I of Armenia and the coins in his own name, until his death (901).',
           '自穆罕默德受任（889年）起：马拉盖与巴尔达，与亚美尼亚斯姆巴特一世之战及以己名铸币，至其卒（901年）止。'),
         P(901, 929, 'Yusuf ibn Abi\'l-Saj and al-Fath', '优素福·本·阿比·萨吉与法特赫',
           'From Yusuf\'s seizure of power (901): Ardabil, the tribute and its refusal, Tbilisi and Derbent, his captivity (919–922) and the Qarmatian war, until al-Fath\'s death (929).',
           '自优素福掌权（901年）起：阿尔达比勒，纳贡与停纳，第比利斯与杰尔宾特，其被囚（919—922年）与卡尔马特之战，至法特赫卒（929年）止。')], src='enwiki;' + IRAZ)

# Sallarid dynasty (P00393)
SL1_EN = ('The Sallarid (Musafirid) dynasty of Daylamite origin, lords of the fortress of Shamiran in Tarom. Starts in 919, when Muhammad ibn Musafir, ruler of Tarom since before 916, '
          'killed the Justanid Ali and became the leading power of Daylam (Iranica). In 941 his sons deposed him and the dynasty split into two branches: Wahsudan kept Tarom and Marzuban took '
          'Azerbaijan from Daysam, then Dvin and Arran, and made the Shirvanshah his tributary; he held off the Rus at Barda (943–944) and the Hamdanids. Marzuban\'s sons Justan and Ibrahim '
          'ruled Azerbaijan and Dvin, at war with their uncle, until the Rawwadids took most of Azerbaijan (979–984). The first span ends in 989, when the Buyid Fakhr al-Dawla took Shamiran '
          'from Wahsudan\'s branch. ' + T_A[0] + 'Ibn Miskawayh and the coins of Marzuban (from 941).')
SL1_ZH = ('德莱木出身之萨拉里（穆萨菲尔）王朝，塔罗姆沙米兰堡之主。以919年为始：时916年前已治塔罗姆之穆罕默德·本·穆萨菲尔杀朱斯坦家之阿里，成为德莱木之首强（伊朗百科全书）。941年其子废之，王朝分为两支：瓦赫苏丹保塔罗姆，'
          '马尔祖班自代萨姆手中取阿塞拜疆，继取德文与阿兰，并使希尔万沙纳贡；其于巴尔达抵御罗斯人（943—944年）与哈姆丹家。马尔祖班之子朱斯坦与易卜拉欣治阿塞拜疆与德文，与其叔交战，至拉瓦德家取阿塞拜疆大部（979—984年）。'
          '第一存续区间止于989年：时白益家法赫尔·道拉自瓦赫苏丹一支手中取沙米兰。' + T_A[1] + '伊本·米斯卡韦赫与马尔祖班之钱币（941年起）。')
SL2_EN = ('After a gap (989–997: the Buyid Fakhr al-Dawla held Shamiran), Ibrahim ibn Marzuban ibn Isma\'il, a great-grandson of Wahsudan, seized Shamiran, Zanjan, Abhar and Suhravard '
          'after Fakhr al-Dawla\'s death (997): the same house after eight years (§3.3). He defeated the Ghaznavid Mas\'ud before being captured (c. 1030); his son paid tribute and kept '
          'Tarom. The Salar of Tarom submitted to Tughril and paid tribute (c. 1043, again 1062); Nasir-i Khusraw praised the rule of Justan ibn Ibrahim (1046). Ends in 1062, when Musafir, '
          'the last Sallarid known, paid tribute to Tughril; the Ismailis of Alamut later dismantled Shamiran. Nominal end: c. 1070 (the dynasty probably wiped out by the Ismailis).')
SL2_ZH = ('经中断（989—997年：白益家法赫尔·道拉据沙米兰）后，瓦赫苏丹之曾孙易卜拉欣·本·马尔祖班·本·伊斯玛仪于法赫尔·道拉卒后（997年）取沙米兰、赞詹、阿卜哈尔与苏赫拉瓦尔德：同一家族于八年后复位（§3.3）。'
          '其败伽色尼之马斯乌德，后被擒（约1030年）；其子纳贡而保塔罗姆。塔罗姆之萨拉尔向图格鲁勒称臣纳贡（约1043年，1062年再纳）；纳西尔·霍斯陆称颂朱斯坦·本·易卜拉欣之治（1046年）。'
          '1062年已知末代萨拉里君主穆萨菲尔向图格鲁勒纳贡而终；其后阿剌模忒之伊斯玛仪派拆毁沙米兰。名义终止：约1070年（王朝或为伊斯玛仪派所灭）。')
d.set_polity(SAL, enwiki='Sallarid dynasty', wikidata='Q3431885', founder_en='Muhammad ibn Musafir', founder_zh='穆罕默德·本·穆萨菲尔', present_day_codes='IRN;AZE;ARM',
             source=W + ';' + IRMO)
SPN(SAL, 1, 'enwiki;' + IRMO, SL1_EN, SL1_ZH, start=919, end=1062, start_precision='exact', end_precision='exact', certainty='probable')
d.add_gap(SAL, last_year=989, resume_year=997, source='enwiki;' + IRMO, reason_en='S196: Fakhr al-Dawla held Shamiran 989–997 (Iranica "Mosaferids")')
SPN(SAL, 1, 'enwiki;' + IRMO, SL1_EN, SL1_ZH, start=919, end=989, start_precision='exact', end_precision='exact', certainty='probable')
SPN(SAL, 2, 'enwiki;' + IRMO, SL2_EN, SL2_ZH, tag=False, start=997, end=1062, start_precision='exact', end_precision='exact', certainty='probable')
rp(SAL, [P(919, 941, 'Muhammad ibn Musafir in Tarom', '穆罕默德·本·穆萨菲尔于塔罗姆',
           'From the killing of the Justanid Ali (919): Shamiran and the Justanid marriages, Mardavij\'s siege, until Muhammad\'s deposition by his sons (941).',
           '自杀朱斯坦家之阿里（919年）起：沙米兰与朱斯坦家联姻，马尔达维季之围，至穆罕默德为其子所废（941年）止。'),
         P(941, 979, 'Azerbaijan and Tarom', '阿塞拜疆与塔罗姆',
           'From the deposition of Muhammad (941): Marzuban in Azerbaijan, Dvin and Arran, the Rus at Barda and Rukn al-Dawla\'s war, the feuds of his sons and Wahsudan, until Ibrahim I\'s deposition (979).',
           '自废穆罕默德（941年）起：马尔祖班据阿塞拜疆、德文与阿兰，罗斯人于巴尔达与鲁克纳·道拉之战，其诸子与瓦赫苏丹之争，至易卜拉欣一世被废（979年）止。'),
         P(979, 989, 'Tarom after Azerbaijan', '失阿塞拜疆后之塔罗姆',
           'From Ibrahim I\'s deposition (979): Marzuban ibn Isma\'il\'s remnant in Azerbaijan (to 984) and Nuh in Tarom, until Fakhr al-Dawla took Shamiran (989).',
           '自易卜拉欣一世被废（979年）起：马尔祖班·本·伊斯玛仪于阿塞拜疆之残部（至984年）与努赫于塔罗姆，至法赫尔·道拉取沙米兰（989年）止。'),
         P(997, 1062, 'Tarom restored', '塔罗姆复兴',
           'The whole second span: from Ibrahim\'s seizure of Shamiran (997): Zanjan and Qazvin, the Ghaznavid war, tribute to the Seljuks (c. 1043), until Musafir\'s tribute to Tughril (1062).',
           '第二存续区间全部：自易卜拉欣取沙米兰（997年）起：赞詹与加兹温，与伽色尼之战，向塞尔柱纳贡（约1043年），至穆萨菲尔向图格鲁勒纳贡（1062年）止。')], src='enwiki;' + IRMO)

# Ziyarid dynasty (P00402)
ZI1_EN = ('The Ziyarid dynasty of Gilaki origin. Starts in 931, when Mardavij ibn Ziyar, who had killed his commander Asfar ibn Shiruya (930), took Tabaristan from Makan ibn Kaki '
          'after conquering Jibal, Hamadan and Isfahan from the Abbasids; he planned to restore the Iranian kingship and by 934 was acknowledged as far as Shiraz and Ahvaz. After his murder '
          '(935) his brother Vushmgir lost Isfahan and then Ray (943) to the Buyids and held Tabaristan and Gorgan as a Samanid vassal (Iranica). Vushmgir\'s son Bisutun recognised Rukn '
          'al-Dawla (967). The first span ends in 981, when Adud al-Dawla expelled Qabus for sheltering Fakhr al-Dawla and the Buyids held Tabaristan and Gorgan. '
          + T_A[0] + 'the coins of Mardavij and Ibn Miskawayh (from 931).')
ZI1_ZH = ('吉兰出身之齐亚尔王朝。以931年为始：时曾杀其统帅阿斯法尔·本·希鲁亚（930年）之马尔达维季·本·齐亚尔自阿拔斯手中取吉巴勒、哈马丹与伊斯法罕后，自马坎·本·卡基手中取塔巴里斯坦；其谋复兴伊朗王权，至934年远及设拉子与阿瓦士皆奉之。'
          '其遇害（935年）后其弟武什米吉尔先后失伊斯法罕与赖伊（943年）于白益家，以萨曼附庸身份保塔巴里斯坦与戈尔甘（伊朗百科全书）。武什米吉尔之子比苏坦奉鲁克纳·道拉（967年）。'
          '第一存续区间止于981年：时阿杜德·道拉因卡布斯庇护法赫尔·道拉而逐之，白益家据塔巴里斯坦与戈尔甘。' + T_A[1] + '马尔达维季之钱币与伊本·米斯卡韦赫（931年起）。')
ZI2_EN = ('After a gap (981–997: the Buyids held Gorgan and Tabaristan; Qabus in exile in Khurasan), Qabus himself returned after Fakhr al-Dawla\'s death and re-established his rule '
          '(997/998). He kept correct relations with Mahmud of Ghazni; his son Manuchihr recognised Mahmud\'s sovereignty and married his daughter (1012), and Mahmud confirmed Anushirvan '
          '(1031) in return for tribute; the general Abu Kalijar ibn Vayhan held power 1032–1040. Anushirvan accepted Tughril as overlord (1041/2), and the Ziyarids remained Seljuk vassals '
          'with their own succession. Ends in 1090, when the Nizari Ismailis of Hasan-i Sabbah conquered Gilanshah\'s domains.')
ZI2_ZH = ('经中断（981—997年：白益家据戈尔甘与塔巴里斯坦；卡布斯流亡呼罗珊）后，卡布斯于法赫尔·道拉卒后亲自返回，恢复其统治（997/998年）。其与伽色尼之马哈茂德保持得体之关系；其子马努切赫尔承认马哈茂德之宗主权并娶其女（1012年），'
          '马哈茂德以纳贡为条件确认阿努希尔万（1031年）；将领阿布·卡利贾尔·本·瓦伊汉于1032—1040年掌权。阿努希尔万奉图格鲁勒为宗主（1041/2年），齐亚尔家遂为塞尔柱附庸而自主继承。1090年哈桑·萨巴赫之尼扎里伊斯玛仪派征服吉兰沙之领地而终。')
d.set_polity(ZIY, enwiki='Ziyarid dynasty', wikidata='Q207044', present_day_codes='IRN', source=W + ';' + IRZI)
SPN(ZIY, 1, 'enwiki;' + IRZI, ZI1_EN, ZI1_ZH, start=931, end=981, start_precision='exact', end_precision='exact', certainty='probable')
SPN(ZIY, 2, 'enwiki;' + IRZI, ZI2_EN, ZI2_ZH, tag=False, start=997, end=1090, start_precision='exact', end_precision='exact', certainty='probable')
rp(ZIY, [P(931, 935, 'Mardavij', '马尔达维季',
           'Short phase: from the conquest of Tabaristan (931): Mardavij\'s empire from Gorgan to Isfahan and Ahvaz, the Buyid vassals, until his murder (935).',
           '短阶段：自取塔巴里斯坦（931年）起：马尔达维季自戈尔甘至伊斯法罕与阿瓦士之帝国，白益附庸，至其遇害（935年）止。'),
         P(935, 967, 'Vushmgir', '武什米吉尔',
           'From Vushmgir\'s accession (935): the loss of Isfahan and Ray (943), Samanid suzerainty and the wars with Rukn al-Dawla, until his death (967).',
           '自武什米吉尔即位（935年）起：失伊斯法罕与赖伊（943年），萨曼宗主权与对鲁克纳·道拉之战，至其卒（967年）止。'),
         P(967, 981, 'Bisutun and Qabus', '比苏坦与卡布斯',
           'From Bisutun\'s accession (967): the Buyid alliance, Qabus\'s succession (977) and his shelter for Fakhr al-Dawla, until Adud al-Dawla\'s conquest (981).',
           '自比苏坦即位（967年）起：与白益结盟，卡布斯继位（977年）及其庇护法赫尔·道拉，至阿杜德·道拉之征服（981年）止。'),
         P(997, 1031, 'Qabus and Manuchihr', '卡布斯与马努切赫尔',
           'From Qabus\'s return (997): al-Biruni at Gorgan, the Gonbad-e Qabus (1006/7), Manuchihr and Ghaznavid suzerainty, until Manuchihr\'s death (1031).',
           '自卡布斯复归（997年）起：比鲁尼于戈尔甘，卡布斯拱北塔（1006/7年），马努切赫尔与伽色尼宗主权，至马努切赫尔卒（1031年）止。'),
         P(1031, 1090, 'Anushirvan to Gilanshah', '阿努希尔万至吉兰沙',
           'From Anushirvan\'s accession (1031): Abu Kalijar\'s regency, Seljuk vassalage (1041/2), Keikavus and the Qabus-nama, until the Nizari conquest (1090).',
           '自阿努希尔万即位（1031年）起：阿布·卡利贾尔摄政，塞尔柱附庸（1041/2年），凯卡武斯与《卡布斯教诲录》，至尼扎里征服（1090年）止。')], src='enwiki;' + IRZI)

# Banu Ilyas (P00403)
IL1_EN = ('The Ilyasid dynasty of Kerman, of Sogdian origin, with its capital at Bardsir. Starts in 932, when Abu Ali Muhammad ibn Ilyas, a Samanid officer who had joined the failed '
          'rebellion of 929, moved into Kerman and set himself up as an independent ruler there (Iranica). The first span ends in 934, when the Samanid general Makan ibn Kaki drove him out '
          'to Sistan. ' + T_A[0] + 'Ibn Miskawayh and a dirham of Muhammad ibn Ilyas (945/6).')
IL1_ZH = ('克尔曼之伊利亚斯王朝，出身粟特，都巴尔德西尔。以932年为始：时曾参与929年失败之叛乱之萨曼军官阿布·阿里·穆罕默德·本·伊利亚斯南下克尔曼，自立为独立统治者（伊朗百科全书）。'
          '第一存续区间止于934年：时萨曼将领马坎·本·卡基逐之至锡斯坦。' + T_A[1] + '伊本·米斯卡韦赫与穆罕默德·本·伊利亚斯之迪尔汗（945/6年）。')
IL2_EN = ('After a gap (934–937: the Samanids and the Buyid Mu\'izz al-Dawla fought over Kerman), Muhammad ibn Ilyas himself returned from Sistan and regained power (c. 937); he '
          'ruled northern Kerman under nominal Samanid suzerainty for some thirty years and received royal insignia from the caliph al-Muti (959/60). After a stroke he divided power among '
          'his sons (967) and was forced to abdicate by Ilyasa. Ends in 968, when Adud al-Dawla invaded Kerman and Ilyasa fled to Bukhara; later Ilyasid attempts (970, 975) failed.')
IL2_ZH = ('经中断（934—937年：萨曼王朝与白益家穆仪兹·道拉争克尔曼）后，穆罕默德·本·伊利亚斯本人自锡斯坦返回复掌政权（约937年）；其以萨曼名义宗主下治克尔曼北部约三十年，并受哈里发穆提之王者仪仗（959/60年）。'
          '中风后分权于诸子（967年），为伊利亚萨所迫退位。968年阿杜德·道拉侵克尔曼、伊利亚萨逃往布哈拉而终；其后伊利亚斯家之复国企图（970、975年）均失败。')
d.set_polity(ILY, enwiki='Banu Ilyas', wikidata='Q1096374', present_day_codes='IRN', source=W + ';' + IREL)
SPN(ILY, 1, 'enwiki;' + IREL, IL1_EN, IL1_ZH, start=932, end=968, start_precision='exact', end_precision='exact', certainty='probable')
d.add_gap(ILY, last_year=934, resume_year=937, source='enwiki;' + IREL, reason_en='S196: Makan drove Muhammad ibn Ilyas out (934); he returned c. 937 (Iranica "Āl-e Elyās")')
SPN(ILY, 1, 'enwiki;' + IREL, IL1_EN, IL1_ZH, start=932, end=934, start_precision='exact', end_precision='exact', certainty='probable')
SPN(ILY, 2, 'enwiki;' + IREL, IL2_EN, IL2_ZH, tag=False, start=937, end=968, start_precision='circa', end_precision='exact', certainty='probable')
rp(ILY, [P(932, 934, 'Muhammad ibn Ilyas\'s first rule', '穆罕默德·本·伊利亚斯初治',
           'The whole first span: from Muhammad\'s arrival in Kerman (932) until Makan ibn Kaki drove him out (934).',
           '第一存续区间全部：自穆罕默德至克尔曼（932年）起，至马坎·本·卡基逐之（934年）止。'),
         P(937, 968, 'Muhammad ibn Ilyas and Ilyasa', '穆罕默德·本·伊利亚斯与伊利亚萨',
           'The whole second span: from Muhammad\'s return (c. 937): thirty years in northern Kerman, the caliph\'s insignia (959/60), Ilyasa\'s coup, until the Buyid conquest (968).',
           '第二存续区间全部：自穆罕默德复归（约937年）起：治克尔曼北部三十年，哈里发之仪仗（959/60年），伊利亚萨之政变，至白益征服（968年）止。')], src='enwiki;' + IREL)

# Buyid dynasty (P00406; D8)
BU_EN = ('The Buyid dynasty of Daylamite origin, a confederation of amirates in Fars (Shiraz), Jibal (Ray) and Iraq (Baghdad) under a senior amir (S184 R4 a). Starts in 934, when '
         'Ali ibn Buya (Imad al-Dawla), who had left Mardavij\'s service, defeated the caliph\'s general Yaqut and took Shiraz; his brother Hasan (Rukn al-Dawla) took Isfahan and Ray (943), '
         'and Ahmad (Mu\'izz al-Dawla) took Baghdad (945), where the caliphs became figureheads. Adud al-Dawla, senior amir from 976/977, took Iraq from his cousin (978) and ruled from Oman '
         'and the Jazira to Gorgan. After his death (983) his sons fought over Iraq and Fars until Baha al-Dawla held both (998)' + (
         '; the line of Rukn al-Dawla at Ray (Fakhr al-Dawla, the senior member of the family, and Majd al-Dawla) and at Hamadan stayed members of the confederation (S196 D8 a). '
         'Mahmud of Ghazni took Ray (1029). ' if A8 else
         '; Fakhr al-Dawla\'s line at Ray (984–1029) and Hamadan (997–1024) broke away and are polities of their own (S196 D8 b). ')
         + 'Tughril entered Baghdad and deposed al-Malik al-Rahim (1055). Ends in 1062, when Abu Mansur Fulad Sutun was killed and Fars passed to the Shabankara and the Seljuks. '
         + T_A[0] + 'the coins of Imad al-Dawla and the chronicles of Ibn Miskawayh (from 934).')
BU_ZH = ('德莱木出身之白益王朝，法尔斯（设拉子）、吉巴勒（赖伊）与伊拉克（巴格达）诸埃米尔国在一位首席埃米尔之下组成之联合（S184 R4 a）。以934年为始：时离马尔达维季而去之阿里·本·布亚（伊玛德·道拉）败哈里发之将雅古特、取设拉子；'
         '其弟哈桑（鲁克纳·道拉）取伊斯法罕与赖伊（943年），艾哈迈德（穆仪兹·道拉）取巴格达（945年），哈里发自此为傀儡。阿杜德·道拉自976/977年为首席埃米尔，自其堂弟手中取伊拉克（978年），统治自阿曼、贾兹拉至戈尔甘。'
         '其卒（983年）后诸子争夺伊拉克与法尔斯，至巴哈·道拉兼领二地（998年）' + (
         '；鲁克纳·道拉一系于赖伊（法赫尔·道拉，家族之长，及马吉德·道拉）与哈马丹仍为联合之成员（S196 D8 a）。伽色尼之马哈茂德取赖伊（1029年）。' if A8 else
         '；法赫尔·道拉一系于赖伊（984—1029年）与哈马丹（997—1024年）分立，各自为一政权（S196 D8 b）。')
         + '图格鲁勒入巴格达、废马利克·拉希姆（1055年）。1062年阿布·曼苏尔·富拉德·苏顿被杀、法尔斯归沙班卡拉与塞尔柱而终。' + T_A[1] + '伊玛德·道拉之钱币与伊本·米斯卡韦赫之编年史（934年起）。')
d.set_polity(BUY, enwiki='Buyid dynasty', wikidata='Q273874', present_day_codes='IRN;IRQ;OMN;KWT;SYR', source=W + ';' + BRBU)
SPN(BUY, 1, 'enwiki;' + BRBU, BU_EN, BU_ZH, start=934, end=1062, start_precision='exact', end_precision='exact', certainty='certain')
rp(BUY, [P(934, 949, 'Imad al-Dawla as senior amir', '伊玛德·道拉为首席埃米尔',
           'From the conquest of Shiraz (934): Rukn al-Dawla in Jibal, Mu\'izz al-Dawla in Baghdad (945) and the caliph as figurehead, until Imad al-Dawla\'s death (949).',
           '自取设拉子（934年）起：鲁克纳·道拉据吉巴勒，穆仪兹·道拉据巴格达（945年）及哈里发为傀儡，至伊玛德·道拉卒（949年）止。'),
         P(949, 976, 'Rukn al-Dawla as senior amir', '鲁克纳·道拉为首席埃米尔',
           'From Adud al-Dawla\'s succession in Fars (949): Rukn al-Dawla\'s seniority, Kerman and Oman (967–968), Izz al-Dawla in Iraq, until Rukn al-Dawla\'s death (976).',
           '自阿杜德·道拉继位于法尔斯（949年）起：鲁克纳·道拉居长，克尔曼与阿曼（967—968年），伊兹·道拉据伊拉克，至鲁克纳·道拉卒（976年）止。'),
         P(976, 983, 'Adud al-Dawla', '阿杜德·道拉',
           'Short phase: from Adud al-Dawla\'s seniority (976): the conquest of Iraq (978), the Jazira, Tabaristan and Gorgan, until his death (983).',
           '短阶段：自阿杜德·道拉居长（976年）起：征服伊拉克（978年）、贾兹拉、塔巴里斯坦与戈尔甘，至其卒（983年）止。'),
         P(983, 1012, 'Wars of Adud al-Dawla\'s sons', '阿杜德·道拉诸子之争',
           'From Adud al-Dawla\'s death (983): Samsam, Sharaf and Baha al-Dawla in Iraq and Fars, ' + ('Fakhr al-Dawla and Majd al-Dawla at Ray, ' if A8 else 'the loss of Jibal to Fakhr al-Dawla\'s line (984), ')
           + 'Baha al-Dawla\'s reunion of Iraq and Fars (998), until his death (1012).',
           '自阿杜德·道拉卒（983年）起：萨姆萨姆、沙拉夫与巴哈·道拉争伊拉克与法尔斯，' + ('法赫尔·道拉与马吉德·道拉于赖伊，' if A8 else '吉巴勒归法赫尔·道拉一系（984年），')
           + '巴哈·道拉重合伊拉克与法尔斯（998年），至其卒（1012年）止。'),
         P(1012, 1062, 'Later Buyids', '后期白益家',
           'From Sultan al-Dawla\'s accession (1012): ' + ('the Ghaznavid conquest of Ray (1029), ' if A8 else '') + 'Jalal al-Dawla and Abu Kalijar, Tughril in Baghdad (1055), until Fulad Sutun\'s death (1062).',
           '自苏丹·道拉即位（1012年）起：' + ('伽色尼取赖伊（1029年），' if A8 else '') + '贾拉勒·道拉与阿布·卡利贾尔，图格鲁勒入巴格达（1055年），至富拉德·苏顿卒（1062年）止。')], src='enwiki;' + BRBU)

# Rawwadid dynasty (P00372)
RA_EN = ('The Rawwadid dynasty of Tabriz, of Azdi Arab descent and kurdicised by the 10th century. Starts c. 955, when Abu\'l-Hayja Husayn succeeded his father Muhammad ibn Husayn, who had '
         'seized Ahar and Varzuqan while the Sallarid Marzuban was a captive (948–953); Husayn paid tribute to Marzuban (955/6). In 979 or soon after the Rawwadids took most of the Sallarid '
         'lands in Azerbaijan and later eastern Armenia (Iranica). Wahsudan settled Oghuz refugees, fought the later Oghuz bands (1029–1041) and rebuilt Tabriz after the earthquake of 1042. '
         'Tughril received his submission (1054), and Mamlan II succeeded as a Seljuk vassal. Ends in 1071, when Alp Arslan deposed Mamlan II (enwiki: 1070). Nominal end: 1116 (the Rawwadids '
         'of Maragheh as Seljuk commanders until Ahmadil\'s murder at Baghdad). ' + T_A[0] + 'the odes of Qatran Tabrizi and the coins of Abu\'l-Hayja Mamlan (from 1002).')
RA_ZH = ('大不里士之拉瓦德王朝，出身阿兹德部阿拉伯人，10世纪时已库尔德化。以约955年为始：时阿布勒·海加·侯赛因继其父穆罕默德·本·侯赛因之位，其父曾乘萨拉里家马尔祖班被囚（948—953年）取阿哈尔与瓦尔祖甘；侯赛因向马尔祖班纳贡（955/6年）。'
         '979年或稍后拉瓦德家取萨拉里家于阿塞拜疆之大部分领地，后及亚美尼亚东部（伊朗百科全书）。瓦赫苏丹安置乌古斯难民，与其后之乌古斯部众交战（1029—1041年），并于1042年地震后重建大不里士。'
         '图格鲁勒受其臣服（1054年），马姆兰二世以塞尔柱附庸身份继位。1071年阿尔斯兰废马姆兰二世而终（英文维基：1070年）。名义终止：1116年（马拉盖之拉瓦德家为塞尔柱将领，至艾哈迈迪勒于巴格达遇刺）。'
         + T_A[1] + '卡特兰·大不里士之颂诗与阿布勒·海加·马姆兰之钱币（1002年起）。')
d.set_polity(RAW, enwiki='Rawwadid dynasty', wikidata='Q2032672', founder_en='Abu\'l-Hayja Husayn', founder_zh='阿布勒·海加·侯赛因', present_day_codes='IRN;AZE;ARM', source=W + ';' + IRRA)
SPN(RAW, 1, 'enwiki;' + IRRA, RA_EN, RA_ZH, start=955, end=1071, start_precision='circa', end_precision='exact', certainty='probable')
rp(RAW, [P(955, 979, 'Under Sallarid suzerainty', '萨拉里宗主下',
           'From Abu\'l-Hayja Husayn\'s succession (c. 955): Tabriz and Ahar, tribute to the Sallarids, until the conquest of the Sallarid lands in Azerbaijan (979).',
           '自阿布勒·海加·侯赛因继位（约955年）起：大不里士与阿哈尔，向萨拉里家纳贡，至征服萨拉里家于阿塞拜疆之地（979年）止。'),
         P(979, 1054, 'Rawwadid Azerbaijan', '拉瓦德家之阿塞拜疆',
           'From the conquest of Sallarid Azerbaijan (979): Mamlan I and Husayn II, Wahsudan, the Oghuz wars and the earthquake of Tabriz (1042), until Tughril\'s arrival (1054).',
           '自征服萨拉里家之阿塞拜疆（979年）起：马姆兰一世与侯赛因二世，瓦赫苏丹，乌古斯之战与大不里士地震（1042年），至图格鲁勒到来（1054年）止。'),
         P(1054, 1071, 'Seljuk vassals', '塞尔柱附庸',
           'From the submission to Tughril (1054): Wahsudan and Mamlan II as Seljuk vassals, until Alp Arslan deposed Mamlan II (1071).',
           '自向图格鲁勒称臣（1054年）起：瓦赫苏丹与马姆兰二世为塞尔柱附庸，至阿尔斯兰废马姆兰二世（1071年）止。')], src='enwiki;' + IRRA)

# Hasanwayhid dynasty (P00428)
HA_EN = ('The Hasanwayhid dynasty of the Barzikani Kurds in the central Zagros. Starts c. 961, when Hasanwayh ibn Husayn, after the deaths of his Aishanid uncles (960–961), gathered their '
         'fortresses around Kermanshah and Dinavar. He fought the Buyid governor of Hamadan; Rukn al-Dawla\'s vizier granted him autonomy for a tribute of 50,000 dinars (970). Adud al-Dawla '
         'executed his other sons (979–980) and made Badr chamberlain and leader of the Barzikani; after 983 Badr ruled more or less without challenge (Britannica), struck his own coins and '
         'received the title Nasir al-Dawla (998). Ends in 1015, when after Badr\'s death (1014) the Annazid Abu\'l-Shawq killed his grandson Zahir ibn Hilal and took his lands. Nominal end: '
         '1047 (the family held the fortress of Sarmaj until Ibrahim Yinal\'s arrival). ' + T_A[0] + 'Ibn Miskawayh and the coins of Badr (from 1005/6).')
HA_ZH = ('扎格罗斯山中部巴尔齐卡尼部库尔德人之哈桑韦希王朝。以约961年为始：时哈桑韦希·本·侯赛因于其艾沙尼家诸舅相继卒后（960—961年）收其克尔曼沙阿与迪纳瓦尔周围诸堡。其与白益家哈马丹总督交战；鲁克纳·道拉之维齐尔以五万第纳尔之贡许其自治（970年）。'
         '阿杜德·道拉处死其余诸子（979—980年），以巴德尔为侍从长与巴尔齐卡尼首领；983年后巴德尔几无挑战地统治（不列颠百科），自铸钱币，受“纳西尔·道拉”之号（998年）。'
         '1015年巴德尔卒（1014年）后安纳兹家阿布勒·肖克杀其孙扎希尔·本·希拉勒、取其地而终。名义终止：1047年（其家保萨尔马季堡至易卜拉欣·伊纳勒到来）。' + T_A[1] + '伊本·米斯卡韦赫与巴德尔之钱币（1005/6年起）。')
d.set_polity(HAS, enwiki='Hasanwayhids', wikidata='Q1588170', present_day_codes='IRN;IRQ', source=W + ';' + BRHA)
SPN(HAS, 1, 'enwiki;' + BRHA, HA_EN, HA_ZH, start=961, end=1015, start_precision='circa', end_precision='exact', certainty='probable')
rp(HAS, [P(961, 979, 'Hasanwayh', '哈桑韦希',
           'From the gathering of the Aishanid fortresses (c. 961): the war with the Buyid governor of Hamadan and the treaty of autonomy (970), until Hasanwayh\'s death (979).',
           '自收艾沙尼家诸堡（约961年）起：与白益家哈马丹总督之战及自治之约（970年），至哈桑韦希卒（979年）止。'),
         P(979, 1015, 'Badr ibn Hasanwayh', '巴德尔·本·哈桑韦希',
           'From Badr\'s succession (979): the purge of his brothers, the roads and markets of the Zagros, the wars with the Annazids, until the Annazid conquest (1015).',
           '自巴德尔继位（979年）起：诸兄弟被清除，扎格罗斯之道路与市场，与安纳兹家之战，至安纳兹征服（1015年）止。')], src='enwiki;' + BRHA)

# Kakuyid dynasty (P00444)
KA_EN = ('The Kakuyid dynasty of Daylamite origin, kin of the Buyid queen Sayyida Shirin. Starts in 1008, when Ala al-Dawla Muhammad ibn Rustam Dushmanziyar, governor of Isfahan for the '
         'Buyids of Ray (by 1007/8, perhaps from 1003), began to extend his power into the Kurdish highlands; his coins named Majd al-Dawla as overlord until 1029, but in practice he behaved '
         'largely as an independent sovereign (Iranica). He took Hamadan (1023), Dinavar and Shapurkhwast, and at times Ray against the Ghaznavids. His sons Faramurz at Isfahan and Garshasp I '
         'at Hamadan succeeded him (1041); the Seljuks took Hamadan (1047). Ends in 1051, when Faramurz surrendered Isfahan to Tughril after a year\'s siege and received Yazd and Abarquh as a '
         'Seljuk fief. Nominal end: 1141 (the Kakuyids as Seljuk fief-holders at Yazd until Garshasp II fell at Qatwan). ' + T_A[0] + 'the Kakuyid dirhams and Ibn Sina\'s works for Ala al-Dawla.')
KA_ZH = ('德莱木出身之卡库伊王朝，白益王后赛义达·希琳之亲族。以1008年为始：时赖伊白益家之伊斯法罕总督（1007/8年前，或自1003年）阿拉·道拉·穆罕默德·本·鲁斯塔姆·杜什曼齐亚尔开始将势力扩及库尔德山区；其钱币至1029年仍以马吉德·道拉为宗主，'
         '然实际上多以独立君主自居（伊朗百科全书）。其取哈马丹（1023年）、迪纳瓦尔与沙普尔赫瓦斯特，并一度自伽色尼手中取赖伊。其子法拉姆兹于伊斯法罕、加尔沙斯普一世于哈马丹继位（1041年）；塞尔柱取哈马丹（1047年）。'
         '1051年法拉姆兹经一年之围将伊斯法罕交予图格鲁勒、受亚兹德与阿巴尔库为塞尔柱采邑而终。名义终止：1141年（卡库伊家为塞尔柱于亚兹德之采邑领主，至加尔沙斯普二世战死于卡特万）。' + T_A[1] + '卡库伊家迪尔汗与伊本·西那为阿拉·道拉所作之著作。')
d.set_polity(KAK, enwiki='Kakuyids', wikidata='Q928936', present_day_codes='IRN', source=W + ';' + IRKA)
SPN(KAK, 1, 'enwiki;' + IRKA, KA_EN, KA_ZH, start=1008, end=1051, start_precision='circa', end_precision='exact', certainty='probable')
rp(KAK, [P(1008, 1023, 'Ala al-Dawla at Isfahan', '阿拉·道拉据伊斯法罕',
           'From Ala al-Dawla\'s rise at Isfahan (1008): Ibn Fuladh\'s revolt (1016) and the Kurdish highlands, until the capture of Hamadan (1023).',
           '自阿拉·道拉崛起于伊斯法罕（1008年）起：伊本·富拉德之乱（1016年）与库尔德山区，至取哈马丹（1023年）止。'),
         P(1023, 1051, 'Ala al-Dawla and his sons', '阿拉·道拉及其诸子',
           'From the capture of Hamadan (1023): Avicenna at Isfahan, the wars with the Ghaznavids and the Annazids, Faramurz and Garshasp I, until the Seljuk capture of Isfahan (1051).',
           '自取哈马丹（1023年）起：伊本·西那于伊斯法罕，与伽色尼及安纳兹家之战，法拉姆兹与加尔沙斯普一世，至塞尔柱取伊斯法罕（1051年）止。')], src='enwiki;' + IRKA)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.amir_aimier', role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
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
def FL(pid, en, zh, y, x_en='', x_zh='', cert='disputed', src=W, alt_en='', alt_zh='', rid=None, title='title.amir_aimier', role='monarch', y2=None, lst=('enwiki', '英文维基')):
    return R(pid, rid, en, zh, y, y if y2 is None else y2, sp='floruit', ep='floruit', cert=cert, x_en=x_en, x_zh=x_zh, src=src, alt_en=alt_en, alt_zh=alt_zh, title=title, role=role, lst=lst)
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); DROP.add(rid)
ISP, AM, KG, IM, ER, RC, RG = 'title.ispahbadh', 'title.amir_aimier', 'title.king', 'title.imam', 'effective_ruler', 'rival_claimant', 'regent'

# --- Bavandids (enwiki "Bavand dynasty"; Iranica "Āl-e Bāvand")
LB = ('enwiki "Bavand dynasty"', '英文维基“巴文德王朝”')
if A2:
    for rid, nm in (('R004949', 'Farrukhzad'), ('R004950', 'Surkhab I'), ('R004951', 'Mihr Mardan'), ('R004952', 'Surkhab II')):
        DEL(rid, f'{nm} is known only from the 13th-century local histories; the Bavandids start with Sharwin I (S196 D2 a); named in the span note')
else:
    for rid, en, zh, s, e in (('R004949', 'Farrukhzad', '法鲁赫扎德', 651, 665), ('R004950', 'Surkhab I', '苏尔哈布一世', 673, 717), ('R004951', 'Mihr Mardan', '米赫尔·马尔丹', 717, 755),
                              ('R004952', 'Surkhab II', '苏尔哈布二世', 755, 772)):
        R(BAV, rid, en, zh, s, e, ISP, sp='circa', ep='circa', cert='disputed', lst=LB, x_en='known only from the local histories of Ibn Isfandiyar and Mar\'ashi (13th–15th centuries)',
          x_zh='仅见于伊本·伊斯凡迪亚尔与马尔阿什之地方史（13—15世纪）')
R(BAV, 'R004953', 'Sharwin I', '沙尔温一世', 772, 817, ISP, sp='circa', src='enwiki;' + IRBA, lst=LB, x_en='led the highland revolt of 782–785 with Vandad Hormozd; promised loyalty and tax to Harun (805)',
  x_zh='与万达德·霍尔莫兹德领导782—785年山区起事；向哈伦许以效忠与纳税（805年）')
R(BAV, 'R004954', 'Shahriyar I', '沙赫里亚尔一世', 817, 825, ISP, cert='probable', src='enwiki;' + IRBA, lst=LB, x_en='grandson of Sharwin; Iranica: before 817 to 825/826', x_zh='沙尔温之孙；伊朗百科全书：817年前至825/826年')
R(BAV, 'R004955', 'Shapur', '沙普尔', 825, 825, ISP, lst=LB, x_en='killed by Mazyar (825)', x_zh='为马兹亚尔所杀（825年）')
R(BAV, 'R004956', 'Qarin I', '卡林一世', 839, 867, ISP, src='enwiki;' + IRBA, lst=LB, x_en='restored after Mazyar\'s fall (839); converted to Islam (842)', x_zh='马兹亚尔败亡后复位（839年）；改奉伊斯兰教（842年）')
for rid, en, zh, s, e, xe, xz in [('R004957', 'Rustam I', '鲁斯塔姆一世', 867, 895, 'tortured to death by Rafi\' ibn Harthama (895)', '为拉菲·本·哈尔萨马酷刑致死（895年）'),
                                  ('R004958', 'Sharwin II', '沙尔温二世', 896, 930, 'accepted al-Utrush\'s overlordship (914)', '奉阿特鲁什为宗主（914年）'),
                                  ('R004959', 'Shahriyar II', '沙赫里亚尔二世', 930, 964, '', ''), ('R004960', 'Rustam II', '鲁斯塔姆二世', 964, 979, '', ''),
                                  ('R004961', 'Al-Marzuban', '马尔祖班', 979, 986, 'first tenure', '第一任'), ('R004962', 'Sharwin III', '沙尔温三世', 986, 986, '', ''),
                                  ('R004963', 'Shahriyar III', '沙赫里亚尔三世', 986, 987, 'first tenure', '第一任'), ('R004964', 'Al-Marzuban', '马尔祖班', 987, 998, 'second tenure', '第二任'),
                                  ('R004965', 'Shahriyar III', '沙赫里亚尔三世', 998, 998, 'second tenure', '第二任'),
                                  ('R004966', 'Al-Marzuban', '马尔祖班', 998, 1006, 'third tenure; the Kayusiyya\'s rule ended by Qabus (1006)', '第三任；卡尤斯支之统治为卡布斯所终（1006年）')]:
    R(BAV, rid, en, zh, s, e, ISP, cert='probable', lst=LB, x_en=xe, x_zh=xz)
if A3:
    DEL('R004967', 'Abu Ja\'far Muhammad (1006–1027) held a mountain district as a Ziyarid vassal, in the dependency gap 1006–1074 (S196 D3 a); named in the span note')
    DEL('R004968', 'Qarin II (1057–1074) held a mountain district under the Seljuks, in the dependency gap 1006–1074 (S196 D3 a); named in the span note')
else:
    R(BAV, 'R004967', 'Abu Ja\'far Muhammad', '阿布·贾法尔·穆罕默德', 1006, 1027, ISP, cert='disputed', lst=LB, x_en='a mountain lord under the Ziyarids; start year from enwiki\'s list (???–1027)', x_zh='齐亚尔家治下之山区领主；起年依英文维基列表（???—1027年）')
    R(BAV, 'R004968', 'Qarin II', '卡林二世', 1057, 1074, ISP, sp='circa', cert='disputed', lst=LB, x_en='a mountain lord under the Seljuks', x_zh='塞尔柱治下之山区领主')
for rid, en, zh, s, e, xe, xz in [('R004969', 'Shahriyar IV', '沙赫里亚尔四世', 1074, 1114, 'Husam al-Dawla, founder of the Ispahbadiyya at Sari; Iranica: a reign of 37 years, to 1110', '胡萨姆·道拉，萨里伊斯帕赫巴德支之创立者；伊朗百科全书：在位37年，至1110年'),
                                  ('R004970', 'Qarin III', '卡林三世', 1114, 1117, 'Najm al-Dawla; Iranica 1110–1117', '纳吉姆·道拉；伊朗百科全书1110—1117年'),
                                  ('R004971', 'Rustam III', '鲁斯塔姆三世', 1117, 1118, '', ''),
                                  ('R004972', 'Ali I', '阿里一世', 1118, 1142, 'Ala al-Dawla; Iranica 1117–1140', '阿拉·道拉；伊朗百科全书1117—1140年'),
                                  ('R004973', 'Shah Ghazi Rustam', '沙赫·加齐·鲁斯塔姆', 1142, 1165, 'defeated the Ismailis', '败伊斯玛仪派'), ('R004974', 'Hasan I', '哈桑一世', 1165, 1173, '', ''),
                                  ('R004975', 'Ardashir I', '阿尔达希尔一世', 1173, 1205, '', ''), ('R004976', 'Rustam V', '鲁斯塔姆五世', 1205, 1210, 'murdered (1210)', '遇害（1210年）')]:
    R(BAV, rid, en, zh, s, e, ISP, cert='disputed' if 'Iranica' in xe else 'probable', lst=LB, x_en=xe, x_zh=xz)

# --- Tahirids (D1 b only; enwiki "Tahirid dynasty", Iranica)
if not A1:
    LT = ('enwiki "Tahirid dynasty"', '英文维基“塔希尔王朝”')
    for rid, en, zh, s, e, xe, xz in [('R006079', 'Tahir ibn Husayn', '塔希尔·本·侯赛因', 821, 822, 'appointed by al-Ma\'mun; omitted the caliph\'s name from the khutba (822) and died', '马蒙所任；于呼图白中略去哈里发之名（822年）而卒'),
                                      ('R006080', 'Talha ibn Tahir', '塔勒哈·本·塔希尔', 822, 828, 'appointed by the caliph', '哈里发所任'),
                                      ('R006081', 'Abdallah ibn Tahir', '阿卜杜拉·本·塔希尔', 828, 844, 'appointed in 828; died November 844 (Iranica; enwiki 845)', '828年受任；844年11月卒（伊朗百科全书；英文维基作845年）'),
                                      ('R006082', 'Tahir II ibn Abdallah', '塔希尔二世·本·阿卜杜拉', 845, 862, '', ''),
                                      ('R006083', 'Muhammad ibn Tahir', '穆罕默德·本·塔希尔', 862, 873, 'captured by Ya\'qub at Nishapur (873)', '于内沙布尔为雅库布所擒（873年）')]:
        R(TAH, rid, en, zh, s, e, AM, src='enwiki;' + IRTA, lst=LT, x_en=xe, x_zh=xz)

# --- Saffarids (enwiki "Saffarid dynasty")
LS = ('enwiki "Saffarid dynasty"', '英文维基“萨法尔王朝”')
for rid, en, zh, s, e, xe, xz in [('R006397', 'Ya\'qub ibn al-Layth', '雅库布·本·莱斯', 861, 879, 'amir of Sistan from 861 (Britannica: about 866); died June 879', '861年起为锡斯坦埃米尔（不列颠百科：约866年）；879年6月卒'),
                                  ('R006398', 'Amr ibn al-Layth', '阿慕尔·本·莱斯', 879, 901, 'captured by the Samanids at Balkh (900) and sent to Baghdad (901)', '于巴尔赫为萨曼所擒（900年），解往巴格达（901年）'),
                                  ('R006399', 'Tahir ibn Muhammad', '塔希尔·本·穆罕默德', 901, 908, 'grandson of Amr; co-ruler his brother Ya\'qub ibn Muhammad', '阿慕尔之孙；与其弟雅库布·本·穆罕默德共治'),
                                  ('R006400', 'Al-Layth ibn Ali', '莱斯·本·阿里', 908, 910, 'nephew of Amr; seized power in the civil war', '阿慕尔之侄；于内战中掌权'),
                                  ('R006401', 'Muhammad ibn Ali', '穆罕默德·本·阿里', 910, 911, '', ''), ('R006402', 'Al-Mu\'addal ibn Ali', '穆阿达勒·本·阿里', 911, 911, '', ''),
                                  ('R006403', 'Amr ibn Ya\'qub', '阿慕尔·本·雅库布', 912, 913, 'deposed by the Samanid conquest (913)', '因萨曼征服而失位（913年）'),
                                  ('R006404', 'Abu Ja\'far Ahmad ibn Muhammad', '阿布·贾法尔·艾哈迈德·本·穆罕默德', 923, 963, 'raised to the throne at Zaranj (923; enwiki 922); murdered (963)', '于扎兰季即位（923年；英文维基作922年）；遇害（963年）'),
                                  ('R006405', 'Khalaf ibn Ahmad', '哈拉夫·本·艾哈迈德', 963, 1002, 'deposed by Mahmud of Ghazni (1002); died in exile (1009)', '为伽色尼之马哈茂德所废（1002年）；卒于流放（1009年）')]:
    R(SAF, rid, en, zh, s, e, AM, src='enwiki;' + BRSA, lst=LS, x_en=xe, x_zh=xz)

# --- Sajids (enwiki "Sajid dynasty", "Muhammad ibn Abi'l-Saj", "Yusuf ibn Abi'l-Saj")
LJ = ('enwiki "Sajid dynasty"', '英文维基“萨吉王朝”')
R(SAJ, 'R006652', 'Muhammad ibn Abi\'l-Saj', '穆罕默德·本·阿比·萨吉', 889, 901, AM, sp='circa', src='enwiki;' + IRAZ, lst=LJ, alt_en='Muhammad al-Afshin', alt_zh='穆罕默德·阿夫申',
  x_en='appointed governor of Azerbaijan in 889 or 890 (Iranica: ca. 892); died 901', x_zh='889或890年受任阿塞拜疆总督（伊朗百科全书：约892年）；901年卒')
R(SAJ, 'R006653', 'Devdad ibn Muhammad', '迪夫达德·本·穆罕默德', 901, 901, AM, lst=LJ, x_en='ousted by his uncle Yusuf within the year', x_zh='当年为其叔优素福所逐')
R(SAJ, 'R006654', 'Yusuf ibn Abi\'l-Saj', '优素福·本·阿比·萨吉', 901, 919, AM, lst=LJ, x_en='first tenure; captured by a caliphal army (919)', x_zh='第一任；为哈里发军所擒（919年）')
R(SAJ, None, 'Subuk', '苏布克', 919, 922, AM, role=RG, cert='probable', lst=LJ, x_en='a ghulam of the Sajids who held Azerbaijan during Yusuf\'s captivity', x_zh='萨吉家之古拉姆，于优素福被囚期间据阿塞拜疆')
R(SAJ, None, 'Yusuf ibn Abi\'l-Saj', '优素福·本·阿比·萨吉', 922, 928, AM, lst=LJ, x_en='second tenure after his release by the caliph; killed fighting the Qarmatians (928)', x_zh='为哈里发所释后之第二任；与卡尔马特人交战而死（928年）')
R(SAJ, 'R006655', 'Abu\'l-Musafir al-Fath', '阿布勒·穆萨菲尔·法特赫', 928, 929, AM, lst=LJ, x_en='nephew of Yusuf; poisoned at Ardabil by a slave (929)', x_zh='优素福之侄；于阿尔达比勒为奴所毒杀（929年）')

# --- Sallarids (enwiki "Sallarid dynasty"; Iranica "Mosaferids")
LL = ('enwiki "Sallarid dynasty"', '英文维基“萨拉里王朝”')
R(SAL, 'R006880', 'Muhammad ibn Musafir', '穆罕默德·本·穆萨菲尔', 919, 941, AM, src='enwiki;' + IRMO, lst=LL, alt_en='Sallar', alt_zh='萨拉尔',
  x_en='ruler of Tarom before 916; killed the Justanid Ali (919); deposed by his sons (941); briefly set up at Ardabil (949)', x_zh='916年前已治塔罗姆；杀朱斯坦家之阿里（919年）；为其子所废（941年）；一度立于阿尔达比勒（949年）')
R(SAL, 'R006881', 'Marzuban ibn Muhammad', '马尔祖班·本·穆罕默德', 941, 957, AM, lst=LL, x_en='ruler of Azerbaijan; a captive of Rukn al-Dawla 948–953', x_zh='阿塞拜疆之统治者；948—953年为鲁克纳·道拉所囚')
R(SAL, 'R006882', 'Wahsudan ibn Muhammad', '瓦赫苏丹·本·穆罕默德', 941, 967, AM, ep='circa', lst=LL, x_en='ruler of Tarom (the second branch); died after 967', x_zh='塔罗姆之统治者（第二支）；967年后卒')
R(SAL, 'R006883', 'Justan I ibn Marzuban', '朱斯坦一世·本·马尔祖班', 957, 960, AM, lst=LL, x_en='ruler of Azerbaijan; executed by Wahsudan', x_zh='阿塞拜疆之统治者；为瓦赫苏丹所杀')
R(SAL, None, 'Isma\'il ibn Wahsudan', '伊斯玛仪·本·瓦赫苏丹', 960, 962, AM, lst=LL, x_en='installed in Azerbaijan by his father; died 962', x_zh='其父立于阿塞拜疆；962年卒')
R(SAL, 'R006884', 'Ibrahim I ibn Marzuban', '易卜拉欣一世·本·马尔祖班', 957, 979, AM, lst=LL, x_en='ruler of Dvin from 957 and of Azerbaijan 962–979; deposed about 979, died 983', x_zh='957年起治德文，962—979年治阿塞拜疆；约979年被废，983年卒')
R(SAL, None, 'Nuh ibn Wahsudan', '努赫·本·瓦赫苏丹', 967, 988, AM, sp='circa', ep='circa', cert='disputed', lst=LL, x_en='ruler of Tarom after his father; died before 989', x_zh='继其父治塔罗姆；989年前卒')
R(SAL, None, 'Marzuban ibn Isma\'il', '马尔祖班·本·伊斯玛仪', 979, 984, AM, sp='circa', cert='disputed', lst=LL, x_en='kept a part of Azerbaijan until captured by the Rawwadids (984)', x_zh='保阿塞拜疆一部，至为拉瓦德家所擒（984年）')
R(SAL, None, 'Ibrahim ibn Marzuban', '易卜拉欣·本·马尔祖班', 997, 1030, AM, ep='circa', cert='probable', src='enwiki;' + IRMO, lst=LL, x_en='Ibrahim II; seized Shamiran after Fakhr al-Dawla\'s death (997); captured by Mas\'ud\'s men (c. 1030)',
  x_zh='易卜拉欣二世；法赫尔·道拉卒后取沙米兰（997年）；为马斯乌德之人所擒（约1030年）')
FL(SAL, 'Justan ibn Ibrahim', '朱斯坦·本·易卜拉欣', 1046, lst=LL, src='enwiki;' + IRMO, x_en='named ruler of Tarom in 1046; Nasir-i Khusraw praised his rule', x_zh='1046年被称为塔罗姆之统治者；纳西尔·霍斯陆称颂其治')
FL(SAL, 'Musafir', '穆萨菲尔', 1062, rid='R006885', lst=LL, x_en='paid tribute to Tughril (1062); the last Sallarid known', x_zh='向图格鲁勒纳贡（1062年）；已知末代萨拉里君主')

# --- Ziyarids (enwiki "Ziyarid dynasty"; Iranica)
LZ = ('enwiki "Ziyarid dynasty"', '英文维基“齐亚尔王朝”')
for rid, en, zh, s, e, xe, xz, cert in [
        ('R006996', 'Mardavij', '马尔达维季', 931, 935, 'killed Asfar (930) and took Tabaristan (931); murdered January 935', '杀阿斯法尔（930年）、取塔巴里斯坦（931年）；935年1月遇害', 'probable'),
        ('R006997', 'Vushmgir', '武什米吉尔', 935, 967, 'killed by a boar while hunting (December 967)', '狩猎时为野猪所杀（967年12月）', 'probable'),
        ('R006998', 'Bisutun', '比苏坦', 967, 977, 'title Zahir al-Dawla from the caliph (971)', '哈里发授“扎希尔·道拉”之号（971年）', 'probable'),
        ('R006999', 'Qabus', '卡布斯', 977, 981, 'first tenure; expelled by Adud al-Dawla (980/981)', '第一任；为阿杜德·道拉所逐（980/981年）', 'probable'),
        ('R007000', 'Qabus', '卡布斯', 997, 1012, 'second tenure; deposed by his army (1012)', '第二任；为其军所废（1012年）', 'probable'),
        ('R007001', 'Manuchihr', '马努切赫尔', 1012, 1031, 'Falak al-Ma\'ali; recognised Mahmud of Ghazni', '法拉克·马阿利；奉伽色尼之马哈茂德', 'probable'),
        ('R007002', 'Anushirvan', '阿努希尔万', 1031, 1050, 'Sharaf al-Ma\'ali; confirmed by Mahmud; enwiki\'s table 1030–1050, its text has him die in 1059', '沙拉夫·马阿利；为马哈茂德所确认；英文维基表作1030—1050年，正文作1059年卒', 'disputed'),
        ('R007003', 'Keikavus', '凯卡武斯', 1050, 1087, 'Unsur al-Ma\'ali, author of the Qabus-nama; a Seljuk vassal', '温苏尔·马阿利，《卡布斯教诲录》作者；塞尔柱附庸', 'disputed'),
        ('R007004', 'Gilanshah', '吉兰沙', 1087, 1090, 'his domains taken by the Nizari Ismailis (1090)', '其领地为尼扎里伊斯玛仪派所取（1090年）', 'probable')]:
    R(ZIY, rid, en, zh, s, e, AM, cert=cert, src='enwiki;' + IRZI, lst=LZ, x_en=xe, x_zh=xz,
      alt_en={'R007001': 'Falak al-Ma\'ali', 'R007002': 'Sharaf al-Ma\'ali', 'R007003': 'Unsur al-Ma\'ali'}.get(rid, ''),
      alt_zh={'R007001': '法拉克·马阿利', 'R007002': '沙拉夫·马阿利', 'R007003': '温苏尔·马阿利'}.get(rid, ''))
R(ZIY, None, 'Abu Kalijar ibn Vayhan', '阿布·卡利贾尔·本·瓦伊汉', 1032, 1040, 'title.wazir', role=ER, sp='exact', ep='circa', lst=('enwiki "Anushirvan Sharaf al-Ma\'ali"', '英文维基“阿努希尔万·沙拉夫·马阿利”'),
  x_en='army chief and maternal relative of Anushirvan, who held power until Anushirvan imprisoned him (after 1040)', x_zh='阿努希尔万之军队统帅与母族亲属，掌权至为阿努希尔万所囚（1040年后）')

# --- Ilyasids (Iranica "Āl-e Elyās")
LI = ('enwiki "Banu Ilyas"; Iranica "Āl-e Elyās"', '英文维基“伊利亚斯王朝”；伊朗百科全书“Āl-e Elyās”')
R(ILY, 'R007005', 'Muhammad ibn Ilyas', '穆罕默德·本·伊利亚斯', 932, 934, AM, src='enwiki;' + IREL, lst=LI, x_en='first rule in Kerman; driven out by Makan ibn Kaki (934)', x_zh='初治克尔曼；为马坎·本·卡基所逐（934年）')
R(ILY, None, 'Muhammad ibn Ilyas', '穆罕默德·本·伊利亚斯', 937, 967, AM, sp='circa', src='enwiki;' + IREL, lst=LI, x_en='second rule after his return from Sistan; forced to abdicate by Ilyasa after a stroke (967)',
  x_zh='自锡斯坦返回后之第二次统治；中风后为伊利亚萨所迫退位（967年）')
R(ILY, 'R007006', 'Ilyasa ibn Muhammad', '伊利亚萨·本·穆罕默德', 967, 968, AM, src='enwiki;' + IREL, lst=LI, x_en='fled to Bukhara before Adud al-Dawla (968)', x_zh='于阿杜德·道拉之前逃往布哈拉（968年）')

# --- Buyids (enwiki "Buyid dynasty", the three main lines)
LU = ('enwiki "Buyid dynasty"', '英文维基“白益王朝”')
for rid, en, zh, s, e, xe, xz in [
        ('R007012', 'Imad al-Dawla', '伊玛德·道拉', 934, 949, 'Ali ibn Buya; senior amir, at Shiraz', '阿里·本·布亚；首席埃米尔，驻设拉子'),
        ('R007013', 'Rukn al-Dawla', '鲁克纳·道拉', 935, 976, 'Hasan ibn Buya; at Ray from 943; senior amir from 949', '哈桑·本·布亚；943年起驻赖伊；949年起为首席埃米尔'),
        ('R007014', 'Mu\'izz al-Dawla', '穆仪兹·道拉', 945, 967, 'Ahmad ibn Buya; at Baghdad', '艾哈迈德·本·布亚；驻巴格达'),
        ('R007015', 'Adud al-Dawla', '阿杜德·道拉', 949, 983, 'Fanna Khusraw; in Fars; senior amir from 976/977', '法纳·霍斯陆；驻法尔斯；976/977年起为首席埃米尔'),
        ('R007016', 'Izz al-Dawla', '伊兹·道拉', 967, 978, 'Bakhtiyar; in Iraq; killed in battle with Adud al-Dawla', '巴赫提亚尔；驻伊拉克；与阿杜德·道拉交战而死'),
        ('R007017', 'Fakhr al-Dawla', '法赫尔·道拉', 976, 980, 'first tenure at Ray; expelled by Adud al-Dawla', '于赖伊之第一任；为阿杜德·道拉所逐'),
        ('R007018', 'Adud al-Dawla', '阿杜德·道拉', 978, 983, 'in Iraq', '驻伊拉克'),
        ('R007019', 'Mu\'ayyad al-Dawla', '穆艾亚德·道拉', 980, 983, 'at Ray for his brother Adud al-Dawla', '为其兄阿杜德·道拉驻赖伊'),
        ('R007020', 'Samsam al-Dawla', '萨姆萨姆·道拉', 983, 987, 'in Iraq', '驻伊拉克'),
        ('R007021', 'Sharaf al-Dawla', '沙拉夫·道拉', 983, 989, 'in Fars', '驻法尔斯'),
        ('R007023', 'Sharaf al-Dawla', '沙拉夫·道拉', 987, 989, 'in Iraq', '驻伊拉克'),
        ('R007024', 'Samsam al-Dawla', '萨姆萨姆·道拉', 989, 998, 'in Fars', '驻法尔斯'),
        ('R007025', 'Baha al-Dawla', '巴哈·道拉', 989, 1012, 'in Iraq', '驻伊拉克'),
        ('R007027', 'Baha al-Dawla', '巴哈·道拉', 998, 1012, 'in Fars', '驻法尔斯'),
        ('R007028', 'Sultan al-Dawla', '苏丹·道拉', 1012, 1021, 'in Iraq', '驻伊拉克'),
        ('R007029', 'Sultan al-Dawla', '苏丹·道拉', 1012, 1024, 'in Fars', '驻法尔斯'),
        ('R007030', 'Musharrif al-Dawla', '穆沙里夫·道拉', 1021, 1025, 'in Iraq', '驻伊拉克'),
        ('R007031', 'Abu Kalijar', '阿布·卡利贾尔', 1024, 1048, 'in Fars', '驻法尔斯'),
        ('R007032', 'Jalal al-Dawla', '贾拉勒·道拉', 1027, 1044, 'in Iraq; acclaimed 1025, entered Baghdad 1027', '驻伊拉克；1025年被拥立，1027年入巴格达'),
        ('R007033', 'Abu Kalijar', '阿布·卡利贾尔', 1044, 1048, 'in Iraq', '驻伊拉克'),
        ('R007034', 'Al-Malik al-Rahim', '马利克·拉希姆', 1048, 1055, 'in Iraq; deposed by Tughril (1055)', '驻伊拉克；为图格鲁勒所废（1055年）'),
        ('R007035', 'Abu Mansur Fulad Sutun', '阿布·曼苏尔·富拉德·苏顿', 1048, 1062, 'in Fars; his brother Abu Sa\'d Khusrau Shah held Shiraz 1051–1054', '驻法尔斯；其弟阿布·萨阿德·霍斯陆沙1051—1054年据设拉子')]:
    R(BUY, rid, en, zh, s, e, row(rid)['title_id'], cert='certain' if rid in ('R007012', 'R007013', 'R007014', 'R007015') else 'probable', src='enwiki;' + BRBU, lst=LU, x_en=xe, x_zh=xz)
if A8:
    R(BUY, 'R007022', 'Fakhr al-Dawla', '法赫尔·道拉', 984, 997, 'title.amir_of_ray', src='enwiki;' + ARBU, lst=LU, x_en='second tenure at Ray; the senior member of the family (Archnet)', x_zh='于赖伊之第二任；家族之长（Archnet）')
    R(BUY, 'R007026', 'Majd al-Dawla', '马吉德·道拉', 997, 1029, 'title.amir_of_ray', lst=LU, x_en='at Ray under the regency of his mother Sayyida Shirin; deposed by Mahmud of Ghazni (1029)', x_zh='于赖伊，其母赛义达·希琳摄政；为伽色尼之马哈茂德所废（1029年）')
else:
    d.move_rulers(['R007022', 'R007026'], RAY, reason='S196 D8 b: the Buyid amirate of Ray is a polity of its own from 984', source=W)
    R(RAY, 'R007022', 'Fakhr al-Dawla', '法赫尔·道拉', 984, 997, 'title.amir_of_ray', src='enwiki;' + ARBU, lst=LU, x_en='returned to Ray after Mu\'ayyad al-Dawla\'s death; the senior member of the family (Archnet)', x_zh='穆艾亚德·道拉卒后返赖伊；家族之长（Archnet）')
    R(RAY, 'R007026', 'Majd al-Dawla', '马吉德·道拉', 997, 1029, 'title.amir_of_ray', lst=LU, x_en='deposed by Mahmud of Ghazni (1029)', x_zh='为伽色尼之马哈茂德所废（1029年）')
    R(RAY, None, 'Sayyida Shirin', '赛义达·希琳', 997, 1028, 'title.regent', role=RG, lst=('enwiki "Majd al-Dawla"', '英文维基“马吉德·道拉”'), x_en='widow of Fakhr al-Dawla, a Bavandid princess; the real ruler for her son until her death (1028)',
      x_zh='法赫尔·道拉之遗孀，巴文德家公主；为其子之实际统治者，至其卒（1028年）')
    R(HAM, None, 'Shams al-Dawla', '沙姆斯·道拉', 997, 1021, AM, lst=('enwiki "Shams al-Dawla"', '英文维基“沙姆斯·道拉”'), x_en='son of Fakhr al-Dawla; Avicenna his vizier', x_zh='法赫尔·道拉之子；伊本·西那为其维齐尔')
    R(HAM, None, 'Sama\' al-Dawla', '萨马·道拉', 1021, 1024, AM, ep='circa', lst=('enwiki "Sama\' al-Dawla"', '英文维基“萨马·道拉”'), x_en='son of Shams al-Dawla; overthrown by the Kakuyids (1023 or 1024)', x_zh='沙姆斯·道拉之子；为卡库伊家所推翻（1023或1024年）')

# --- Rawwadids (enwiki "Rawwadid dynasty"; Iranica)
LR = ('enwiki "Rawwadid dynasty"', '英文维基“拉瓦德王朝”')
R(RAW, 'R023723', 'Abu\'l-Hayja Husayn I', '阿布勒·海加·侯赛因一世', 955, 988, AM, sp='circa', src='enwiki;' + IRRA, lst=LR, x_en='succeeded his father Muhammad ibn Husayn between 953 and 956', x_zh='于953至956年间继其父穆罕默德·本·侯赛因')
R(RAW, 'R023724', 'Abu\'l-Hayja Mamlan I', '阿布勒·海加·马姆兰一世', 988, 1000, AM, ep='circa', cert='disputed', lst=LR, x_en='Münejjim Bashi: died 1001; coins in his name of 1002, 1009 and 1014', x_zh='明哲姆巴什：1001年卒；1002、1009与1014年有以其名所铸之币')
R(RAW, 'R006708', 'Abu Nasr Husayn II', '阿布·纳斯尔·侯赛因二世', 1000, 1025, AM, sp='circa', cert='disputed', lst=LR, x_en='reign disputed in scholarship (Peacock)', x_zh='在位年代学界有争议（皮科克）')
R(RAW, 'R006709', 'Abu Mansur Wahsudan', '阿布·曼苏尔·瓦赫苏丹', 1025, 1059, AM, sp='circa', cert='probable', lst=LR, x_en='accession uncertain (1019 or 1025); submitted to Tughril (1054); died 1058/9', x_zh='即位年代不明（1019或1025年）；向图格鲁勒称臣（1054年）；1058/9年卒')
R(RAW, 'R006710', 'Abu Nasr Mamlan II', '阿布·纳斯尔·马姆兰二世', 1059, 1071, AM, cert='probable', lst=LR, x_en='deposed by Alp Arslan (1071; enwiki 1070)', x_zh='为阿尔斯兰所废（1071年；英文维基作1070年）')

# --- Hasanwayhids (enwiki "Hasanwayhids"; Britannica)
LH = ('enwiki "Hasanwayhids"', '英文维基“哈桑韦希王朝”')
R(HAS, 'R007252', 'Hasanwayh ibn Husayn', '哈桑韦希·本·侯赛因', 961, 979, AM, sp='circa', src='enwiki;' + BRHA, lst=LH, alt_en='Abu\'l-Fawaris', alt_zh='阿布勒·法瓦里斯', x_en='died at Sarmaj (979)', x_zh='卒于萨尔马季（979年）')
R(HAS, 'R007253', 'Badr ibn Hasanwayh', '巴德尔·本·哈桑韦希', 979, 1014, AM, src='enwiki;' + BRHA, lst=LH, alt_en='Nasir al-Dawla', alt_zh='纳西尔·道拉', x_en='killed by his own men during a winter siege (1014)', x_zh='于冬季围城中为部下所杀（1014年）')
R(HAS, 'R007254', 'Hilal ibn Badr', '希拉勒·本·巴德尔', 1014, 1014, AM, cert='disputed', lst=LH, x_en='Badr\'s estranged son, freed from Buyid captivity after Badr\'s death; killed', x_zh='巴德尔失和之子，巴德尔卒后获释于白益家；被杀')
R(HAS, 'R007255', 'Zahir ibn Hilal', '扎希尔·本·希拉勒', 1014, 1015, AM, cert='probable', lst=LH, x_en='took Shahrizor; killed by Abu\'l-Shawq after marrying his daughter (1015)', x_zh='取沙赫里佐尔；娶阿布勒·肖克之女后为其所杀（1015年）')

# --- Kakuyids (enwiki "Kakuyids"; Iranica)
LK = ('enwiki "Kakuyids"', '英文维基“卡库伊王朝”')
R(KAK, 'R007532', 'Ala al-Dawla Muhammad', '阿拉·道拉·穆罕默德', 1008, 1041, AM, sp='circa', src='enwiki;' + IRKA, lst=LK, alt_en='Muhammad ibn Rustam Dushmanziyar', alt_zh='穆罕默德·本·鲁斯塔姆·杜什曼齐亚尔',
  x_en='governor of Isfahan by 1007/8 (perhaps from 1003); died September 1041 campaigning against the Annazids', x_zh='1007/8年前已为伊斯法罕总督（或自1003年）；1041年9月征讨安纳兹家时卒')
R(KAK, 'R007533', 'Faramurz', '法拉姆兹', 1041, 1051, AM, src='enwiki;' + IRKA, lst=LK, x_en='at Isfahan; his brother Garshasp I held Hamadan as his vassal (to 1047); surrendered Isfahan to Tughril (1051)',
  x_zh='驻伊斯法罕；其弟加尔沙斯普一世以附庸身份据哈马丹（至1047年）；将伊斯法罕交予图格鲁勒（1051年）')

# --- Alids of Tabaristan (enwiki "Alid dynasties of northern Iran"; Iranica)
LA = ('enwiki "Alid dynasties of northern Iran"; Iranica "ʿAlids of Ṭabarestān"', '英文维基“伊朗北部阿里诸朝”；伊朗百科全书“ʿAlids of Ṭabarestān”')
R(ALI, None, 'Hasan ibn Zayd', '哈桑·本·栽德', 864, 884, AM, src='enwiki;' + IRAL, lst=LA, alt_en='al-Da\'i al-Kabir', alt_zh='大达伊', x_en='regnal name al-Da\'i ila\'l-Haqq; died 6 January 884', x_zh='号“达伊·伊拉·哈格”；884年1月6日卒')
R(ALI, None, 'Abu\'l-Husayn Ahmad ibn Muhammad', '阿布勒·侯赛因·艾哈迈德·本·穆罕默德', 884, 884, AM, role=RC, cert='probable', lst=LA, x_en='seized Amol while Muhammad ibn Zayd was at Gorgan; the contest lasted about ten months', x_zh='于穆罕默德·本·栽德在戈尔甘时据阿莫勒；相争约十月')
R(ALI, None, 'Muhammad ibn Zayd', '穆罕默德·本·栽德', 884, 900, AM, src='enwiki;' + IRAL, lst=LA, alt_en='al-Da\'i al-Saghir', alt_zh='小达伊', x_en='killed by the Samanids near Gorgan (3 October 900)', x_zh='于戈尔甘附近为萨曼军所杀（900年10月3日）')
PA = ALI if A4 else ALI2
R(PA, None, 'Al-Hasan al-Utrush', '哈桑·阿特鲁什', 914, 917, IM, src='enwiki;' + IRAL, lst=LA, alt_en='al-Nasir li\'l-Haqq', alt_zh='纳西尔·利勒·哈格', x_en='died at Amol (January/February 917); recognised as an imam by the later Zaydis', x_zh='卒于阿莫勒（917年1/2月）；后世栽德派奉为伊玛目')
for s, e, xe, xz in ((917, 919, 'first tenure; designated by al-Utrush', '第一任；阿特鲁什所指定'), (920, 923, 'second tenure, after seven months', '七个月后之第二任'),
                     (926, 928, 'third tenure, restored by Makan ibn Kaki; mortally wounded by Mardavij (928)', '第三任，马坎·本·卡基复立之；为马尔达维季所伤致死（928年）')):
    R(PA, None, 'Hasan ibn Qasim', '哈桑·本·卡西姆', s, e, AM, src='enwiki;' + IRAL, lst=LA, alt_en='al-Da\'i al-Saghir', alt_zh='小达伊', x_en=xe, x_zh=xz)
R(PA, None, 'Ahmad ibn al-Hasan al-Nasir', '艾哈迈德·本·哈桑·纳西尔', 919, 920, AM, cert='probable', lst=LA, x_en='son of al-Utrush; jointly with his brother Ja\'far; ruled briefly again in 923', x_zh='阿特鲁什之子；与其弟贾法尔共治；923年再短暂统治')
R(PA, None, 'Ja\'far ibn al-Hasan al-Nasir', '贾法尔·本·哈桑·纳西尔', 923, 925, AM, cert='probable', lst=LA, x_en='son of al-Utrush; joint ruler in 919; ruled 923 until his death', x_zh='阿特鲁什之子；919年共治；923年起统治至其卒')
R(PA, None, 'Abu Ali Muhammad ibn Ahmad', '阿布·阿里·穆罕默德·本·艾哈迈德', 925, 926, AM, cert='disputed', lst=LA, x_en='chosen after Ja\'far\'s death; enwiki 925–927, but Iranica has Hasan ibn Qasim restored in 926', x_zh='贾法尔卒后被推立；英文维基作925—927年，伊朗百科全书则谓哈桑·本·卡西姆于926年复位')

# --- Justanids (enwiki "Justanids"; Iranica)
LJU = ('enwiki "Justanids"', '英文维基“朱斯坦王朝”')
for en, zh, s, e, xe, xz in [('Justan I', '朱斯坦一世', 791, 805, 'king of Daylam about 791 (Iranica)', '约791年为德莱木王（伊朗百科全书）'),
                             ('Marzuban ibn Justan', '马尔祖班·本·朱斯坦', 805, 855, 'converted to Islam (805)', '改奉伊斯兰教（805年）'),
                             ('Justan II', '朱斯坦二世', 855, 856, '', ''), ('Wahsudan ibn Marzuban', '瓦赫苏丹·本·马尔祖班', 856, 865, '', ''),
                             ('Khurshid', '胡尔希德', 865, 865, '', ''), ('Justan III', '朱斯坦三世', 865, 919, 'ally of the Zaydi Alids', '栽德派阿里后裔之盟友'),
                             ('Ali ibn Wahsudan', '阿里·本·瓦赫苏丹', 919, 919, 'killed by Muhammad ibn Musafir (919)', '为穆罕默德·本·穆萨菲尔所杀（919年）'),
                             ('Khusrau Firuz', '霍斯陆·菲鲁兹', 919, 919, 'killed in battle with Muhammad ibn Musafir', '与穆罕默德·本·穆萨菲尔交战而死')]:
    R(JUS, None, en, zh, s, e, KG, sp='circa', ep='circa', cert='disputed', src='enwiki;' + IRJO, lst=LJU, x_en=xe, x_zh=xz)
R(JUS, None, 'Siyahchashm', '西亚赫恰什姆', 919, 930 if A5 else 928, KG, sp='circa', ep='circa', cert='disputed', src='enwiki;' + IRJO, lst=LJU, alt_en='Mahdi ibn Khusrau Firuz', alt_zh='马赫迪·本·霍斯陆·菲鲁兹',
  x_en='son of Khusrau Firuz; ' + ('the last king named in the sources, lost power before 931 (Iranica)' if A5 else 'enwiki 919–928'), x_zh='霍斯陆·菲鲁兹之子；' + ('史料所载末王，931年前失位（伊朗百科全书）' if A5 else '英文维基919—928年'))
if not A5:
    for en, zh, s, e in (('Justan IV', '朱斯坦四世', 928, 947), ('Manadhar', '马纳扎尔', 947, 972), ('Khusrau Shah', '霍斯陆沙', 972, 1004)):
        R(JUS, None, en, zh, s, e, KG, sp='circa', ep='circa', cert='disputed', lst=LJU)

# --- Shaddadids of Dvin and Ganja (enwiki "Shaddadids"; Iranica)
LSH = ('enwiki "Shaddadids"', '英文维基“沙达德王朝”')
for en, zh, s, e, xe, xz, cert in [('Muhammad ibn Shaddad', '穆罕默德·本·沙达德', 951, 954, 'took Dvin (951); fled to Vaspurakan', '取德文（951年）；逃往瓦斯普拉坎', 'probable'),
                                   ('Lashkari I', '拉什卡里一世', 971, 978, 'Ali ibn Muhammad; took Ganja (971)', '阿里·本·穆罕默德；取占贾（971年）', 'probable'),
                                   ('Marzuban ibn Muhammad', '马尔祖班·本·穆罕默德', 978, 985, '', '', 'probable'),
                                   ('Fadl I', '法德勒一世', 985, 1031, 'took Dvin from the Bagratids (1022); defeated by the Georgians and Armenians (1030)', '自巴格拉特家手中取德文（1022年）；为格鲁吉亚与亚美尼亚人所败（1030年）', 'probable'),
                                   ('Abu\'l-Fath Musa', '阿布勒·法特赫·穆萨', 1031, 1034, 'murdered by his son', '为其子所杀', 'probable'),
                                   ('Lashkari II', '拉什卡里二世', 1034, 1049, 'praised by Qatran Tabrizi', '卡特兰·大不里士所颂', 'probable'),
                                   ('Anushirvan', '阿努希尔万', 1049, 1049, 'a minor under the chamberlain Abu Mansur; deposed after two months', '幼主，侍从长阿布·曼苏尔辅政；两月后被废', 'probable'),
                                   ('Abu\'l-Aswar Shavur I', '阿布勒·阿斯瓦尔·沙乌尔一世', 1049, 1067, 'lord of Dvin from 1022; submitted to Tughril (1054)', '1022年起为德文之主；向图格鲁勒称臣（1054年）', 'probable'),
                                   ('Fadl II', '法德勒二世', 1067, 1073, 'captured in Kakheti after his invasion of Georgia (1068)', '侵格鲁吉亚后于卡赫季被俘（1068年）', 'probable'),
                                   ('Fadl III', '法德勒三世', 1073, 1075, 'deposed by Alp Arslan (1075)', '为阿尔斯兰所废（1075年）', 'probable')]:
    R(SHA, None, en, zh, s, e, AM, cert=cert, src='enwiki;' + IRSH, lst=LSH, x_en=xe, x_zh=xz)
R(SHA, None, 'Ashot', '阿肖特', 1068, 1069, AM, role=RG, sp='exact', ep='exact', lst=LSH, x_en='elder brother of Fadl II; ruled Arran for eight months during his captivity (August 1068 – April 1069), minting coins in his own name and Alp Arslan\'s',
  x_zh='法德勒二世之兄；于其被俘期间治阿兰八月（1068年8月—1069年4月），以己名及阿尔斯兰之名铸币')

# --- Annazids (enwiki "Annazids"; Iranica)
LN = ('enwiki "Annazids"', '英文维基“安纳兹王朝”')
R(ANN, None, 'Abu\'l-Fath Muhammad ibn Annaz', '阿布勒·法特赫·穆罕默德·本·安纳兹', 991, 1010, AM, sp='circa', src='enwiki;' + IRAN, lst=LN, x_en='established at Hulwan (990/991); died 1010/11', x_zh='据胡勒万（990/991年）；1010/11年卒')
R(ANN, None, 'Abu\'l-Shawq Faris', '阿布勒·肖克·法里斯', 1010, 1046, AM, src='enwiki;' + IRAN, lst=LN, alt_en='Husam al-Dawla', alt_zh='胡萨姆·道拉', x_en='died at Sirwan (April 1046)', x_zh='卒于锡尔万（1046年4月）')
R(ANN, None, 'Muhalhil ibn Muhammad', '穆哈勒希勒·本·穆罕默德', 1046, 1050 if A10 else 1053, AM, src='enwiki;' + IRAN, lst=LN,
  x_en='lord of Shahrizor from 1010; leader of the Kurds after Abu\'l-Shawq; ' + ('paid homage to Tughril (1050)' if A10 else 'captured by Sa\'di (1053)'),
  x_zh='1010年起为沙赫里佐尔之主；阿布勒·肖克之后为库尔德人之首；' + ('向图格鲁勒称臣（1050年）' if A10 else '为萨阿迪所擒（1053年）'))
if not A10:
    R(ANN, None, 'Sa\'di ibn Abi\'l-Shawq', '萨阿迪·本·阿比·肖克', 1053, 1055, AM, sp='exact', ep='circa', cert='disputed', lst=LN, x_en='revolted against Tughril; last mentioned in 1054', x_zh='叛图格鲁勒；最后见于1054年')
    R(ANN, None, 'Surkhab ibn Badr', '苏尔哈卜·本·巴德尔', '', 1106, AM, cert='disputed', lst=LN, x_en='rich in horsemen (Ibn al-Athir); enwiki prints his death as 1006, read as 1106', x_zh='骑兵众多（伊本·艾西尔）；英文维基印作1006年卒，读作1106年')
    R(ANN, None, 'Abu Mansur ibn Surkhab', '阿布·曼苏尔·本·苏尔哈卜', 1106, 1117, AM, ep='circa', cert='disputed', lst=LN, x_en='nothing is known of him', x_zh='其事不详')

# --- Masmughans (D6 a)
if A6:
    LM = ('enwiki "Masmughans of Damavand"', '英文维基“达马万德马斯穆罕王朝”')
    FL(MAS, 'Mardanshah', '马尔丹沙', 651, title='title.masmughan', lst=LM, x_en='helped Siyavakhsh of Ray against the Arabs, then made peace for tribute (al-Tabari)', x_zh='助赖伊之西亚瓦赫什抗阿拉伯人，后纳贡求和（塔巴里）')
    FL(MAS, 'Abarwiz', '阿巴尔维兹', 758, title='title.masmughan', lst=LM, x_en='quarrelled with his brother and went over to al-Mansur (758/9)', x_zh='与其兄弟不和，投奔曼苏尔（758/9年）')
    FL(MAS, 'Masmughan', '马斯穆罕', 758, title='title.masmughan', lst=LM, y2=760, x_en='the brother of Abarwiz, known by the title only; captured by the Abbasid army (760)', x_zh='阿巴尔维兹之兄弟，仅以称号见称；为阿拔斯军所擒（760年）')

# --- Dulafids (D7 b)
if not A7:
    LD = ('enwiki "Dulafid dynasty" (Bosworth)', '英文维基“杜拉夫王朝”（博斯沃思）')
    for en, zh, s, e, xe, xz in [('Abd al-Aziz ibn Abi Dulaf', '阿卜杜勒-阿齐兹·本·阿比·杜拉夫', 867, 874, 'governor of Jibal from c. 840; clipped to the span', '约840年起为吉巴勒总督；按存续区间截止'),
                                 ('Dulaf ibn Abd al-Aziz', '杜拉夫·本·阿卜杜勒-阿齐兹', 874, 879, 'died at Isfahan', '卒于伊斯法罕'),
                                 ('Ahmad ibn Abd al-Aziz', '艾哈迈德·本·阿卜杜勒-阿齐兹', 879, 893, 'defeated Amr ibn al-Layth (886)', '败阿慕尔·本·莱斯（886年）'),
                                 ('Umar ibn Ahmad', '欧麦尔·本·艾哈迈德', 893, 896, 'confined to Karaj and Isfahan (894); deposed (896)', '被限于卡拉季与伊斯法罕（894年）；被废（896年）')]:
        R(DUL, None, en, zh, s, e, AM, sp='circa', ep='circa', cert='probable', src='enwiki;' + BOSD, lst=LD, x_en=xe, x_zh=xz)

# --- Shaddadids of Ani (D9 b)
if not A9:
    LAN = ('enwiki "Shaddadids", "Manuchihr ibn Shavur"', '英文维基“沙达德王朝”、“马努切赫尔·本·沙乌尔”')
    R(ANI, None, 'Manuchihr ibn Shavur', '马努切赫尔·本·沙乌尔', 1072, 1118, AM, lst=LAN, x_en='bought Ani from the Seljuks (1072)', x_zh='自塞尔柱人购得阿尼（1072年）')
    R(ANI, None, 'Abu\'l-Aswar Shavur II', '阿布勒·阿斯瓦尔·沙乌尔二世', 1118, 1124, AM, lst=LAN, x_en='surrendered Ani to David IV (1124); died a captive', x_zh='将阿尼降于大卫四世（1124年）；卒于囚中')

# ------------------------------------------------------------------ 4. attributes (§7)
LEGA = [BAV, SAF, SAJ, SAL, ZIY, ILY, BUY, RAW, HAS, KAK] + ([] if A1 else [TAH])
for pid in LEGA:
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
ABS, THEO = 'gov.mon.absolute', 'gov.theocracy'
def std(pid, gov, cap, rel, lang, eth, primary_rel=True):
    """gov: (type, en, zh); cap: list of (place, s, e, en, zh); rel/lang/eth: list of (value, s, e, en, zh[, cert])"""
    s_, e_ = whole(pid)
    att_rng(pid, 'government_type', gov[0], '', s_, e_, 'true', gov[1], gov[2])
    for i, (p_, a, b, en, zh) in enumerate(cap):
        att_rng(pid, 'capital', p_, 'seat', a, b, 'true' if i == 0 else 'false', en, zh)
    for attr, rows, role in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling')):
        for i, r in enumerate(rows):
            v, a, b, en, zh = r[:5]
            att_rng(pid, attr, v, role, a, b, 'true' if i == 0 else 'false', en, zh, r[5] if len(r) > 5 else 'probable')
H = ('Hereditary amirate', '世袭埃米尔制')
AR = ('lang.classical_arabic', 'Arabic, the language of the coins and the chancery', '阿拉伯语，钱币与文书之语言')
PE = ('lang.persian', 'Persian', '波斯语')
s_, e_ = whole(BAV)
std(BAV, (ABS, 'Hereditary kingship of the ispahbadhs of Tabaristan', '塔巴里斯坦伊斯帕赫巴德之世袭王权'),
    [('place.perim', s_, 1006, 'Perim (Firim) in the eastern mountains', '东部山区之佩里姆'), ('place.sari', 1074, e_, 'Sari, seat of the Ispahbadiyya', '萨里，伊斯帕赫巴德支之驻地')],
    [('rel.zoroastrianism', s_, 842, 'Zoroastrianism until Qarin I\'s conversion (842)', '至卡林一世改宗（842年）奉祆教'), ('rel.islam', 842, e_, 'Islam from 842', '842年起奉伊斯兰教')],
    [('lang.mazanderani', s_, e_, 'Tabari (Mazanderani), the language of the land', '塔巴里语（马赞德兰语），当地之语言', 'disputed')],
    [('eth.persian', s_, e_, 'An Iranian house claiming Sasanian descent', '自称萨珊后裔之伊朗家族')])
if not A1:
    std(TAH, (ABS, 'Hereditary governorship under the caliph', '哈里发之下之世袭总督制'), [('place.nishapur', 821, 873, 'Nishapur (Merv at first)', '内沙布尔（初驻木鹿）')],
        [('rel.sunni_islam', 821, 873, 'Sunni Islam', '逊尼派伊斯兰教')], [(AR[0], 821, 873, AR[1], AR[2])], [('eth.persian', 821, 873, 'A Persian dehqan family, arabised', '阿拉伯化之波斯德赫干家族')])
s_, e_ = whole(SAF)
std(SAF, (ABS, 'Hereditary amirate of the Saffarid house', '萨法尔家之世袭埃米尔制'), [('place.zaranj', s_, e_, 'Zaranj', '扎兰季')],
    [('rel.sunni_islam', s_, e_, 'Sunni Islam (the founder\'s beliefs are debated)', '逊尼派伊斯兰教（创立者之信仰有争议）', 'disputed')], [(PE[0], s_, e_, 'Persian, the language of the court poetry Ya\'qub asked for', '波斯语，雅库布所倡之宫廷诗歌语言')],
    [('eth.persian', s_, e_, 'A Sistani house of eastern Iranian origin', '东伊朗出身之锡斯坦家族')])
std(SAJ, (ABS, 'Hereditary amirate under nominal caliphal suzerainty', '奉哈里发为名义宗主之世袭埃米尔制'),
    [('place.maragheh', 889, 901, 'Maragheh (with Barda as residence)', '马拉盖（以巴尔达为居所）'), ('place.ardabil', 901, 929, 'Ardabil, from Yusuf', '阿尔达比勒，优素福起')],
    [('rel.sunni_islam', 889, 929, 'Sunni Islam', '逊尼派伊斯兰教')], [(AR[0], 889, 929, AR[1], AR[2])], [('eth.sogdian', 889, 929, 'A Sogdian family from Ushrusana, arabised', '出身乌斯鲁沙那之粟特家族，阿拉伯化')])
s_, e_ = whole(SAL)
std(SAL, (ABS, 'Hereditary amirate of the Musafirid house (two branches from 941)', '穆萨菲尔家之世袭埃米尔制（941年起分为两支）'),
    [('place.tarom', s_, e_, 'The fortress of Shamiran in Tarom', '塔罗姆之沙米兰堡'), ('place.ardabil', 941, 979, 'Ardabil, seat of Marzuban\'s branch in Azerbaijan', '阿尔达比勒，马尔祖班一支于阿塞拜疆之驻地')],
    [('rel.shia_islam', s_, e_, 'Shia Islam; Marzuban and Wahsudan favoured the Isma\'ili mission', '什叶派伊斯兰教；马尔祖班与瓦赫苏丹倾向伊斯玛仪派宣教')], [(PE[0], s_, e_, PE[1], PE[2])],
    [('eth.daylamite', s_, e_, 'A Daylamite house', '德莱木家族')])
s_, e_ = whole(ZIY)
std(ZIY, (ABS, 'Hereditary amirate', '世袭埃米尔制'), [('place.isfahan', 931, 935, 'Isfahan, Mardavij\'s capital', '伊斯法罕，马尔达维季之都'), ('place.gorgan', 935, e_, 'Gorgan', '戈尔甘')],
    [('rel.sunni_islam', s_, e_, 'Sunni Islam (Mardavij was of a Zoroastrian family)', '逊尼派伊斯兰教（马尔达维季出身祆教家庭）')], [(PE[0], s_, e_, 'Persian; Arabic in Qabus\'s prose', '波斯语；卡布斯之散文用阿拉伯语')],
    [('eth.gilak', s_, e_, 'A Gilaki house', '吉兰家族')])
s_, e_ = whole(ILY)
std(ILY, (ABS, 'Hereditary amirate under nominal Samanid suzerainty', '奉萨曼为名义宗主之世袭埃米尔制'), [('place.bardsir', s_, e_, 'Bardsir', '巴尔德西尔')],
    [('rel.sunni_islam', s_, e_, 'Sunni Islam', '逊尼派伊斯兰教')], [(PE[0], s_, e_, PE[1], PE[2])], [('eth.sogdian', s_, e_, 'A Sogdian family from the Samanid army', '出身萨曼军之粟特家族')])
std(BUY, (ABS, 'Family confederation of amirates under a senior amir', '首席埃米尔之下诸埃米尔国之家族联合'),
    [('place.shiraz', 934, 1062, 'Shiraz (Fars)', '设拉子（法尔斯）'), ('place.baghdad', 945, 1055, 'Baghdad (Iraq)', '巴格达（伊拉克）'),
     ('place.ray', 943, 1029 if A8 else 984, 'Ray (Jibal)', '赖伊（吉巴勒）')],
    [('rel.shia_islam', 934, 1062, 'Shia Islam, Zaydi and then Twelver; the Abbasid caliphs kept', '什叶派伊斯兰教，先栽德派后十二伊玛目派；保留阿拔斯哈里发')],
    [(AR[0], 934, 1062, 'Arabic, the language of the court and chancery', '阿拉伯语，宫廷与文书之语言'), ('lang.middle_persian', 934, 1062, 'Middle Persian as a secondary court language', '中古波斯语为辅助宫廷语言')],
    [('eth.daylamite', 934, 1062, 'The Buyid house of Daylam', '德莱木之白益家')])
std(RAW, (ABS, H[0], H[1]), [('place.tabriz', 955, 1071, 'Tabriz', '大不里士')], [('rel.sunni_islam', 955, 1071, 'Sunni Islam', '逊尼派伊斯兰教')],
    [(PE[0], 955, 1071, 'Persian, the language of Qatran\'s odes', '波斯语，卡特兰颂诗之语言')], [('eth.kurdish', 955, 1071, 'A house of Azdi Arab descent, kurdicised', '阿兹德部阿拉伯后裔，库尔德化')])
std(HAS, (ABS, H[0], H[1]), [('place.dinavar', 961, 1015, 'Dinavar and the fortress of Sarmaj', '迪纳瓦尔与萨尔马季堡')], [('rel.shia_islam', 961, 1015, 'Twelver Shia Islam', '十二伊玛目派什叶伊斯兰教')],
    [('lang.kurdish', 961, 1015, 'Kurdish', '库尔德语')], [('eth.kurdish', 961, 1015, 'The Barzikani Kurds', '巴尔齐卡尼部库尔德人')])
std(KAK, (ABS, H[0], H[1]), [('place.isfahan', 1008, 1051, 'Isfahan', '伊斯法罕')], [('rel.shia_islam', 1008, 1051, 'Shia Islam', '什叶派伊斯兰教')], [(PE[0], 1008, 1051, PE[1], PE[2])],
    [('eth.daylamite', 1008, 1051, 'A Daylamite house', '德莱木家族')])
for pid in [x for x in (ALI, ALI2) if x]:
    s_, e_ = whole(pid)
    std(pid, (THEO, 'Zaydi Alid rulers recognised by the community and backed by the Daylamites', '社群承认、德莱木人支持之栽德派阿里后裔统治者'), [('place.amol', s_, e_, 'Amol', '阿莫勒')],
        [('rel.zaydi_islam', s_, e_, 'Zaydi Shia Islam', '栽德派什叶伊斯兰教')], [(AR[0], s_, e_, AR[1], AR[2])], [('eth.arab', s_, e_, 'An Alid house of the Prophet\'s family', '先知家族之阿里后裔')])
s_, e_ = whole(JUS)
std(JUS, (ABS, 'Hereditary kingship of Daylam', '德莱木之世袭王权'), [('place.alamut_castle', s_, e_, 'The Rudbar of Alamut', '阿剌模忒之鲁德巴尔', )],
    [('rel.zoroastrianism', s_, 805, 'Zoroastrianism until Marzuban\'s conversion (805)', '至马尔祖班改宗（805年）奉祆教'), ('rel.zaydi_islam', 805, e_, 'Zaydi Islam from 805', '805年起奉栽德派伊斯兰教')],
    [('lang.gilaki', s_, e_, 'The Daylami speech of the highlands, akin to Gilaki', '山区之德莱木语，与吉拉基语相近', 'disputed')], [('eth.daylamite', s_, e_, 'The kings of the Daylamites', '德莱木人之王')])
std(SHA, (ABS, H[0], H[1]), [('place.dvin', 951, 954, 'Dvin', '德文'), ('place.ganja', 971, 1075, 'Ganja', '占贾')], [('rel.sunni_islam', 951, 1075, 'Sunni Islam', '逊尼派伊斯兰教')],
    [(PE[0], 951, 1075, 'Persian at court and in poetry', '宫廷与诗歌用波斯语')], [('eth.kurdish', 951, 1075, 'The Hadhbani Kurds', '哈兹巴尼部库尔德人')])
s_, e_ = whole(ANN)
std(ANN, (ABS, H[0], H[1]), [('place.hulwan', s_, e_, 'Hulwan', '胡勒万')], [('rel.sunni_islam', s_, e_, 'Sunni Islam', '逊尼派伊斯兰教', 'disputed')],
    [('lang.kurdish', s_, e_, 'Kurdish', '库尔德语')], [('eth.kurdish', s_, e_, 'The Shadhanjan Kurds', '沙赞詹部库尔德人')])
if A6:
    std(MAS, (ABS, 'Hereditary lordship with the Sasanian title Masmughan', '袭萨珊称号“马斯穆罕”之世袭领主制'), [('place.damavand', 651, 760, 'Damavand', '达马万德')],
        [('rel.zoroastrianism', 651, 760, 'Zoroastrianism', '祆教')], [('lang.middle_persian', 651, 760, 'Middle Persian', '中古波斯语', 'disputed')], [('eth.persian', 651, 760, 'A branch of the House of Karen', '卡伦家族之一支')])
if not A7:
    std(DUL, (ABS, 'Hereditary governorship held as a fief', '以采邑世袭之总督制'), [('place.karaj_abi_dulaf', 867, 896, 'Karaj Abi Dulaf', '卡拉季（阿布·杜拉夫）')],
        [('rel.islam', 867, 896, 'Islam (Abu Dulaf was known for Shi\'ite sympathies)', '伊斯兰教（阿布·杜拉夫以亲什叶派著称）')], [(AR[0], 867, 896, AR[1], AR[2])], [('eth.arab', 867, 896, 'The Banu Ijl', '伊吉勒部')])
if not A8:
    std(RAY, (ABS, H[0], H[1]), [('place.ray', 984, 1029, 'Ray', '赖伊')], [('rel.shia_islam', 984, 1029, 'Shia Islam', '什叶派伊斯兰教')], [(AR[0], 984, 1029, AR[1], AR[2])],
        [('eth.daylamite', 984, 1029, 'The Buyid house of Daylam', '德莱木之白益家')])
    std(HAM, (ABS, H[0], H[1]), [('place.hamadan', 997, 1024, 'Hamadan', '哈马丹')], [('rel.shia_islam', 997, 1024, 'Shia Islam', '什叶派伊斯兰教')], [(AR[0], 997, 1024, AR[1], AR[2])],
        [('eth.daylamite', 997, 1024, 'The Buyid house of Daylam', '德莱木之白益家')])
if not A9:
    std(ANI, (ABS, 'Hereditary amirate under Seljuk suzerainty', '塞尔柱宗主下之世袭埃米尔制'), [('place.ani', 1072, 1124, 'Ani', '阿尼')], [('rel.sunni_islam', 1072, 1124, 'Sunni Islam', '逊尼派伊斯兰教')],
        [(PE[0], 1072, 1124, PE[1], PE[2])], [('eth.kurdish', 1072, 1124, 'A cadet line of the Shaddadids', '沙达德家之旁支')])

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; no census survives).', '人口：估计（数量级；无户口存世）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + azh)
SC_, SJ_, ZC_, BC_, AC_ = 'Saffarid Dynasty', 'Sajid Dynasty', 'Ziyarid dynasty', 'Buyid Dynasty', 'Zaydi Alid dynasties'
MEAS = {
    BAV: ([E(12, 700, 0.2, 'the eastern mountains of Tabaristan in the tradition.', '传说中之塔巴里斯坦东部山区。')] if not A2 else [])
         + [E(15, 790, 0.24, 'the eastern highlands of Tabaristan (no Cliopatria polygon).', '塔巴里斯坦东部高地（无Cliopatria多边形）。'),
            E(20, 880, 0.31, 'the highlands of Tabaristan.', '塔巴里斯坦高地。'), E(18, 970, 0.28, 'the highlands of Tabaristan.', '塔巴里斯坦高地。')]
         + ([] if A3 else [E(10, 1040, 0.15, 'mountain districts under the Ziyarids.', '齐亚尔治下之山区诸县。')])
         + [E(40, 1100, 0.52, 'Tabaristan with Sari and the coast.', '含萨里与沿海之塔巴里斯坦。'), E(46, 1160, 0.55, 'Tabaristan with Gilan and Qumis at times.', '塔巴里斯坦，有时兼吉兰与库米斯。')],
    SAF: [G(2151.7, 875, 7.0, SC_, '875'), G(2151.8, 890, 6.5, SC_, '886–895'),
          E(400, 905, 2.0, 'Sistan with Kerman and contested Fars (Cliopatria stops at 899).', '锡斯坦及克尔曼与争夺中之法尔斯（Cliopatria止于899年）。'),
          E(150, 940, 0.8, 'Sistan.', '锡斯坦。'), E(155, 980, 0.85, 'Sistan with Bust at times.', '锡斯坦，有时兼布斯特。')],
    SAJ: [G(57.9, 900, 1.5, SJ_, '898–910', 'Azerbaijan only; the Armenian overlordship not drawn.', '仅阿塞拜疆；对亚美尼亚之宗主权未绘入。'), G(58.2, 915, 1.6, SJ_, '911–925')],
    SAL: [E(15, 930, 0.16, 'Tarom and the Daylam highlands.', '塔罗姆与德莱木高地。'), E(150, 950, 1.2, 'Azerbaijan, Arran and Dvin with Tarom.', '阿塞拜疆、阿兰与德文及塔罗姆。'),
          E(20, 985, 0.17, 'Tarom with a remnant in Azerbaijan.', '塔罗姆及阿塞拜疆残部。'), E(25, 1020, 0.21, 'Tarom, Zanjan and Abhar.', '塔罗姆、赞詹与阿卜哈尔。')],
    ZIY: [E(600, 933, 6.0, 'Jibal, Tabaristan and Gorgan to Isfahan and Ahvaz (no Cliopatria polygon before 936).', '吉巴勒、塔巴里斯坦与戈尔甘至伊斯法罕与阿瓦士（936年前无Cliopatria多边形）。'),
          G(40.5, 950, 0.6, ZC_, '936–969', 'Tabaristan and Gorgan; Ray held to 943 not drawn.', '塔巴里斯坦与戈尔甘；至943年所据之赖伊未绘入。'), G(41.0, 975, 0.62, ZC_, '970–979'),
          E(45, 1010, 0.62, 'Gorgan and Tabaristan.', '戈尔甘与塔巴里斯坦。'), E(35, 1060, 0.48, 'Gorgan and the coast of Tabaristan.', '戈尔甘与塔巴里斯坦沿海。')],
    ILY: [E(90, 933, 0.48, 'northern Kerman.', '克尔曼北部。'), E(140, 950, 0.72, 'Kerman without the mountains of the Kufichis and Baluch.', '不含库菲奇与俾路支山区之克尔曼。')],
    BUY: [G(470.8, 940, 6.0, BC_, '936–946', 'Fars and Jibal (Iraq from 945 not drawn).', '法尔斯与吉巴勒（945年起之伊拉克未绘入）。'),
          E(1400, 960, 14.0, 'Fars, Jibal, Iraq, Kerman and Oman (Cliopatria splits these years between "Buyid Dynasty" and "Abbasid Caliphate/Buyid Dynasty").', '法尔斯、吉巴勒、伊拉克、克尔曼与阿曼（Cliopatria将此数年分属两条目）。'),
          G(1309.7, 980, 16.0, BC_, '980–989', 'The realm of Adud al-Dawla.', '阿杜德·道拉之疆域。'),
          (G(1133.7, 995, 13.0, BC_, '990–999') if A8 else E(800, 995, 10.0, 'Iraq, Fars, Kerman and Oman without Jibal (D8 b).', '伊拉克、法尔斯、克尔曼与阿曼，不含吉巴勒（D8 b）。')),
          (G(495.1, 1030, 7.0, BC_, '1028–1033') if A8 else E(480, 1030, 6.5, 'Iraq, Fars and Kerman.', '伊拉克、法尔斯与克尔曼。'))],
    RAW: [E(30, 965, 0.31, 'Tabriz and Ahar.', '大不里士与阿哈尔。'), E(80, 1020, 0.8, 'Azerbaijan from Tabriz to Maragheh and Ardabil.', '自大不里士至马拉盖与阿尔达比勒之阿塞拜疆。'),
          E(75, 1060, 0.7, 'Azerbaijan under the Seljuks.', '塞尔柱治下之阿塞拜疆。')],
    HAS: [E(25, 970, 0.26, 'the fortresses round Kermanshah and Dinavar.', '克尔曼沙阿与迪纳瓦尔周围诸堡。'), E(60, 1000, 0.62, 'Dinavar, Nahavand, Borujerd and Kermanshah.', '迪纳瓦尔、纳哈万德、布鲁杰尔德与克尔曼沙阿。')],
    KAK: [E(120, 1015, 1.5, 'Isfahan and its region.', '伊斯法罕及其地区。'), E(240, 1035, 2.4, 'Isfahan, Hamadan and western Jibal.', '伊斯法罕、哈马丹与吉巴勒西部。')],
    ALI: [G(45.4, 868, 0.6, AC_, '866–869'), G(40.9, 890, 0.55, AC_, '886–891')] + ([G(40.6, 924, 0.56, AC_, '922–925')] if A4 else []),
    JUS: [E(13, 830, 0.1, 'the Rudbar and the Daylam highlands.', '鲁德巴尔与德莱木高地。'), E(11, 900, 0.11, 'the Rudbar and the Daylam highlands.', '鲁德巴尔与德莱木高地。')]
         + ([] if A5 else [E(6, 970, 0.06, 'the Rudbar of Alamut.', '阿剌模忒之鲁德巴尔。')]),
    SHA: [E(8, 952, 0.07, 'Dvin and its district.', '德文及其地区。'), E(30, 1000, 0.37, 'Arran from Shamkir to Barda.', '自沙姆基尔至巴尔达之阿兰。'), E(45, 1060, 0.52, 'Arran with Dvin.', '阿兰及德文。')],
    ANN: [E(15, 1000, 0.13, 'Hulwan and the pass.', '胡勒万与山口。'), E(35, 1030, 0.32, 'Hulwan, Kermanshah, Dinavar and Shahrizor.', '胡勒万、克尔曼沙阿、迪纳瓦尔与沙赫里佐尔。')]
         + ([] if A10 else [E(20, 1080, 0.18, 'fiefs under the Seljuks.', '塞尔柱治下之采邑。')])}
if not A4:
    MEAS[ALI2] = [G(40.6, 924, 0.56, AC_, '922–925')]
if not A1:
    MEAS[TAH] = [E(1500, 825, 3.8, 'Khurasan (no Cliopatria polygon).', '呼罗珊（无Cliopatria多边形）。'), E(1600, 835, 4.5, 'Khurasan with Tabaristan from 839.', '呼罗珊，839年起兼塔巴里斯坦。'),
                 E(1400, 860, 4.2, 'Khurasan without Sistan.', '不含锡斯坦之呼罗珊。')]
if A6:
    MEAS[MAS] = [E(10, 700, 0.075, 'Damavand and Larijan.', '达马万德与拉里詹。')]
if not A7:
    MEAS[DUL] = [E(60, 880, 0.6, 'Karaj with Isfahan and the plains of Jibal at times.', '卡拉季，有时兼伊斯法罕与吉巴勒平原。')]
if not A8:
    MEAS[RAY] = [E(420, 990, 4.0, 'Jibal with Gorgan and Tabaristan.', '吉巴勒及戈尔甘与塔巴里斯坦。'), E(250, 1010, 2.8, 'Ray and Isfahan (with the Kakuyid governors).', '赖伊与伊斯法罕（含卡库伊家总督）。')]
    MEAS[HAM] = [E(80, 1010, 1.0, 'Hamadan and Kermanshah.', '哈马丹与克尔曼沙阿。')]
if not A9:
    MEAS[ANI] = [E(5, 1100, 0.05, 'Ani and its district.', '阿尼及其地区。')]
NEW = [x for x in (ALI, ALI2, JUS, SHA, ANN, MAS, DUL, RAY, HAM, ANI) if x]
GRADED = [BAV, SAF, SAJ, SAL, ZIY, ILY, BUY, RAW, HAS, KAK] + ([] if A1 else [TAH]) + NEW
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
ev('Mazyar\'s conquest of the Bavand lands', '马兹亚尔征服巴文德之地', 'evt.invasion', 825, 825, [(BAV, 'affected', 'end' if False else ''), (QRV, 'party', '')],
   'Mazyar, back from al-Ma\'mun\'s court with the caliph\'s support, killed the Bavandid Shapur and united the highlands of Tabaristan.', '马兹亚尔借哈里发之助自马蒙宫廷返回，杀巴文德家之沙普尔，统一塔巴里斯坦山区。')
ev('Zaydi revolt in Tabaristan', '塔巴里斯坦栽德派起事', 'evt.revolt', 864, 864, [(ALI, 'party', 'start'), (BAV, 'party', ''), (JUS, 'party', 'phase'), (ABB, 'party', '')],
   'The people of Ruyan and the Daylamites rose against the Tahirid officials and invited Hasan ibn Zayd from Ray; the Bavandid Qarin sided with the governor.', '鲁扬之民与德莱木人起而反抗塔希尔家官员，自赖伊迎哈桑·本·栽德；巴文德家之卡林助总督。', src='enwiki;' + IRAL)
ev('Saffarid capture of Nishapur', '萨法尔家取内沙布尔', 'evt.invasion', 873, 873, [(SAF, 'party', ''), (TAH, 'affected', 'end') if not A1 else (ABB, 'affected', '')],
   'Ya\'qub ibn al-Layth took Nishapur and captured the Tahirid Muhammad ibn Tahir, annexing Khurasan.', '雅库布·本·莱斯取内沙布尔，擒塔希尔家之穆罕默德·本·塔希尔，并吞呼罗珊。', src='enwiki;' + BRSA, place_id='place.nishapur')
ev('Battle of Dayr al-Aqul', '代尔阿古勒之战', 'evt.battle', 876, 876, [(SAF, 'party', ''), (ABB, 'party', '')],
   'The caliph\'s army under al-Muwaffaq stopped Ya\'qub ibn al-Layth a few days\' march from Baghdad.', '穆瓦法格率哈里发之军于距巴格达数日路程处阻雅库布·本·莱斯。', src='enwiki;' + BRSA)
ev('Samanid conquest of Tabaristan (900)', '萨曼王朝征服塔巴里斯坦（900年）', 'evt.invasion', 900, 900, [(ALI, 'affected', '' if A4 else 'end'), (SAM, 'party', '')],
   'The Samanids defeated and killed Muhammad ibn Zayd near Gorgan and took Tabaristan.', '萨曼王朝于戈尔甘附近败杀穆罕默德·本·栽德，取塔巴里斯坦。', src='enwiki;' + IRAL)
ev('Battle of the Burrud', '布鲁德河之战', 'evt.battle', 914, 914, [(ALI if A4 else ALI2, 'party', '' if A4 else 'start'), (SAM, 'party', '')],
   'Al-Hasan al-Utrush defeated the Samanid army on the Burrud and restored Zaydi rule at Amol.', '哈桑·阿特鲁什于布鲁德河败萨曼军，于阿莫勒恢复栽德派统治。', src='enwiki;' + IRAL)
ev('Sajid invasion of Georgia', '萨吉王朝侵格鲁吉亚', 'evt.invasion', 914, 914, [(SAJ, 'party', '')],
   'Yusuf ibn Abi\'l-Saj made Tbilisi his base, occupied Kakheti and took the fortresses of Ujarma and Bochorma.', '优素福·本·阿比·萨吉以第比利斯为据点，占卡赫季，取乌贾尔马与博乔尔马二堡。')
ev('Capture of Yusuf ibn Abi\'l-Saj', '优素福·本·阿比·萨吉被擒', 'evt.battle', 919, 919, [(SAJ, 'affected', ''), (ABB, 'party', '')],
   'A caliphal army defeated and captured Yusuf, who was held in Baghdad until 922; his ghulam Subuk held Azerbaijan.', '哈里发军败擒优素福，囚于巴格达至922年；其古拉姆苏布克据阿塞拜疆。')
ev('Mardavij\'s conquests', '马尔达维季之征服', 'evt.invasion', 930, 934, [(ZIY, 'party', 'start'), (ABB, 'affected', '')],
   'Mardavij killed Asfar ibn Shiruya, took Jibal, Hamadan and Isfahan from the Abbasids and Tabaristan from Makan, and was acknowledged as far as Shiraz and Ahvaz.', '马尔达维季杀阿斯法尔·本·希鲁亚，自阿拔斯手中取吉巴勒、哈马丹与伊斯法罕，自马坎手中取塔巴里斯坦，远至设拉子与阿瓦士皆奉之。', src='enwiki;' + IRZI, **dict(start_precision='', end_precision=''))
ev('Buyid conquest of Fars', '白益家征服法尔斯', 'evt.invasion', 934, 934, [(BUY, 'party', 'start'), (ABB, 'affected', '')],
   'Ali ibn Buya defeated the caliph\'s general Yaqut and took Shiraz, which he made his capital.', '阿里·本·布亚败哈里发之将雅古特，取设拉子为都。', src='enwiki;' + BRBU)
ev('Assassination of Mardavij', '马尔达维季遇刺', 'evt.assassination', 935, 935, [(ZIY, 'affected', 'phase')],
   'Mardavij was murdered by his Turkic slaves at Isfahan; his brother Vushmgir succeeded at Ray.', '马尔达维季于伊斯法罕为其突厥奴隶所杀；其弟武什米吉尔于赖伊继位。', src='enwiki;' + IRZI)
ev('Rus raid on Barda', '罗斯人袭巴尔达', 'evt.invasion', 943, 944, [(SAL, 'affected', '')],
   'Rus raiders from the Caspian took Barda and held it for months until disease and Marzuban\'s siege made them leave.', '自里海而来之罗斯人取巴尔达，据数月，至疾疫与马尔祖班之围迫其离去。', place_id='place.partaw')
ev('Treaty of Hasanwayh with the Buyids', '哈桑韦希与白益家之约', 'evt.treaty', 970, 970, [(HAS, 'party', ''), (BUY, 'party', '')],
   'Abu\'l-Fath ibn al-Amid granted Hasanwayh autonomy and the right to collect his taxes in return for a tribute of 50,000 dinars.', '阿布勒·法特赫·本·阿米德以五万第纳尔之贡许哈桑韦希自治及自收赋税。')
ev('Buyid conquest of Kerman', '白益家征服克尔曼', 'evt.invasion', 968, 968, [(ILY, 'affected', 'end'), (BUY, 'party', '')],
   'Adud al-Dawla invaded Kerman; most of Ilyasa\'s army deserted and he fled to Bukhara.', '阿杜德·道拉侵克尔曼；伊利亚萨之军多叛，其逃往布哈拉。', src='enwiki;' + IREL)
ev('Shaddadid capture of Ganja', '沙达德家取占贾', 'evt.invasion', 971, 971, [(SHA, 'party', ''), (SAL, 'affected', '')],
   'Lashkari ibn Muhammad took Ganja from the Sallarids, who failed to retake it.', '拉什卡里·本·穆罕默德自萨拉里家手中取占贾，后者未能夺回。', src='enwiki;' + IRSH)
ev('Expulsion of Qabus', '卡布斯被逐', 'evt.invasion', 980, 981, [(ZIY, 'affected', ''), (BUY, 'party', '')],
   'Adud al-Dawla and Mu\'ayyad al-Dawla took Tabaristan and Gorgan from Qabus, who had sheltered Fakhr al-Dawla.', '阿杜德·道拉与穆艾亚德·道拉自庇护法赫尔·道拉之卡布斯手中取塔巴里斯坦与戈尔甘。', src='enwiki;' + IRZI)
ev('Ghaznavid conquest of Sistan', '伽色尼征服锡斯坦', 'evt.invasion', 1002, 1002, [(SAF, 'affected', 'end'), (GHA, 'party', '')],
   'Mahmud of Ghazni invaded Sistan and deposed Khalaf ibn Ahmad.', '伽色尼之马哈茂德侵锡斯坦，废哈拉夫·本·艾哈迈德。', src='enwiki;' + BRSA)
ev('Annazid conquest of the Hasanwayhid lands', '安纳兹家取哈桑韦希家之地', 'evt.invasion', 1015, 1015, [(HAS, 'affected', 'end'), (ANN, 'party', ''), (BUY if A8 else HAM, 'party', '')],
   'After Badr\'s death Abu\'l-Shawq killed Zahir ibn Hilal and took the Hasanwayhid lands; Shams al-Dawla of Hamadan took the rest.', '巴德尔卒后，阿布勒·肖克杀扎希尔·本·希拉勒，取哈桑韦希家之地；哈马丹之沙姆斯·道拉取其余。', src='enwiki;' + IRAN)
ev('Kakuyid capture of Hamadan', '卡库伊家取哈马丹', 'evt.invasion', 1023, 1024, [(KAK, 'party', 'phase'), (BUY if A8 else HAM, 'affected', '' if A8 else 'end')],
   'Ala al-Dawla took Hamadan from the Buyid Sama\' al-Dawla and extended his rule over western Jibal.', '阿拉·道拉自白益家之萨马·道拉手中取哈马丹，将统治扩至吉巴勒西部。', src='enwiki;' + IRKA, place_id='place.hamadan')
ev('Ghaznavid conquest of Ray', '伽色尼取赖伊', 'evt.invasion', 1029, 1029, [(BUY if A8 else RAY, 'affected', '' if A8 else 'end'), (GHA, 'party', ''), (KAK, 'affected', '')],
   'Called in against his mutinous Daylamites, Mahmud of Ghazni deposed Majd al-Dawla and annexed Ray and Jibal.', '马吉德·道拉召马哈茂德助平德莱木兵变，后者废之，并吞赖伊与吉巴勒。', src='enwiki;' + IRKA)
ev('Ibrahim Yinal\'s invasion of the Zagros', '易卜拉欣·伊纳勒入侵扎格罗斯', 'evt.invasion', 1045, 1047, [(ANN, 'affected', ''), (SEL, 'party', '')],
   'Tughril\'s half-brother overran the Annazid lands, took Hulwan and the citadel of Sirwan, and drove Muhalhil from Shahrizor.', '图格鲁勒之异母弟蹂躏安纳兹家之地，取胡勒万与锡尔万堡，逐穆哈勒希勒出沙赫里佐尔。', src='enwiki;' + IRAN)
ev('Seljuk siege of Isfahan', '塞尔柱围伊斯法罕', 'evt.siege', 1050, 1051, [(KAK, 'affected', 'end'), (SEL, 'party', '')],
   'After a year-long siege Faramurz surrendered Isfahan to Tughril and received Yazd and Abarquh as a fief.', '经一年之围，法拉姆兹将伊斯法罕交予图格鲁勒，受亚兹德与阿巴尔库为采邑。', src='enwiki;' + IRKA)
ev('Tughril\'s entry into Baghdad', '图格鲁勒入巴格达', 'evt.invasion', 1055, 1055, [(BUY, 'affected', ''), (SEL, 'party', '')],
   'Tughril occupied Baghdad and deposed the Buyid al-Malik al-Rahim; the caliphs remained figureheads under the Seljuks.', '图格鲁勒占巴格达，废白益家之马利克·拉希姆；哈里发于塞尔柱治下仍为傀儡。', src='enwiki;' + BRBU)
ev('Deposition of Mamlan II', '马姆兰二世被废', 'evt.annexation', 1071, 1071, [(RAW, 'affected', 'end'), (SEL, 'party', '')],
   'Returning from his campaign against Byzantium, Alp Arslan deposed the Rawwadid Mamlan II and took Azerbaijan.', '阿尔斯兰征拜占庭归途中废拉瓦德家之马姆兰二世，取阿塞拜疆。', src='enwiki;' + IRRA)
ev('Seljuk annexation of Arran', '塞尔柱吞并阿兰', 'evt.annexation', 1075, 1075, [(SHA, 'affected', 'end'), (SEL, 'party', '')],
   'Alp Arslan\'s successor annexed the last Shaddadid lands in Arran and deposed Fadl III.', '塞尔柱吞并沙达德家于阿兰之余地，废法德勒三世。', src='enwiki;' + IRSH)
ev('Nizari conquest of the Ziyarid lands', '尼扎里征服齐亚尔家之地', 'evt.invasion', 1090, 1090, [(ZIY, 'affected', 'end'), (NIZ, 'party', '')],
   'The Nizari Ismailis of Hasan-i Sabbah invaded and took Gilanshah\'s domains.', '哈桑·萨巴赫之尼扎里伊斯玛仪派侵入并取吉兰沙之领地。', src='enwiki;' + IRZI)
if A6:
    d.link_event('E02975', MAS, role='affected', marks='end', source=W)
if not A7:
    ev('Abbasid campaigns against the Dulafids', '阿拔斯讨伐杜拉夫家', 'evt.war', 867, 867, [(DUL, 'party', 'start'), (ABB, 'party', '')],
       'The Abbasid government sent two punitive campaigns against the Dulafids, one of which sacked Karaj.', '阿拔斯政府两度讨伐杜拉夫家，其一劫掠卡拉季。', src='enwiki;' + BOSD)
    ev('Deposition of the Dulafids', '杜拉夫家被废', 'evt.annexation', 896, 896, [(DUL, 'affected', 'end'), (ABB, 'party', '')],
       'Al-Mu\'tadid deposed the Dulafids and installed the caliphal governor Isa al-Nushari at Isfahan.', '穆阿台迪德废杜拉夫家，于伊斯法罕设哈里发总督伊萨·努沙里。', src='enwiki;' + BOSD)
if not A9:
    ev('Georgian capture of Ani (1124)', '格鲁吉亚取阿尼（1124年）', 'evt.invasion', 1124, 1124, [(ANI, 'affected', 'end'), (GEO, 'party', '')],
       'Ani surrendered to David IV of Georgia without a fight; Shavur II ended his days as a captive.', '阿尼不战而降于格鲁吉亚大卫四世；沙乌尔二世卒于囚中。', src='enwiki;' + IRSH)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
REC = [dict(name_en='Zaydi imams of Hawsam and eastern Gilan', name_zh='豪萨姆与吉兰东部之栽德派伊玛目', start=928, end=1126, outcome='i1', related_polity_id=ALI2 or ALI, source='enwiki;' + IRAL,
            reason_en='Tested (S184 C139): after 928 the Alid imams of the Tha\'irid, Nasirid, Hasanid and Qasimi lines held Hawsam, Langa and parts of eastern Gilan by turns, often disputed; '
                      'Iranica calls them "mere pawns" of the Buyids, Ziyarids, Bavandids, Justanids and Daylamite chiefs, who held the decisive power: no continuous territory or de facto '
                      'independence (I1) (S196). Later Zaydi lines (Kar-Kiya of Lahijan, from 1367) are screened in their batch',
            reason_zh='经检验（S184 C139）：928年后萨伊尔系、纳西尔系、哈桑系与卡西姆系阿里后裔伊玛目轮流据豪萨姆、兰加与吉兰东部诸地，屡有争夺；伊朗百科全书称其为白益、齐亚尔、巴文德、朱斯坦家及德莱木首领之“棋子”，'
                      '决定性权力在后者：无持续领土与事实独立（I1）（S196）。其后之栽德派诸系（拉希詹之卡尔基亚家，1367年起）于其批次筛选')]
if not A6:
    REC.append(dict(name_en='Masmughans of Damavand', name_zh='达马万德马斯穆罕王朝', start=651, end=760, outcome='i4', related_polity_id=ABB, source=W,
                    reason_en='Tested (S184 C124): the lords of Damavand are named in al-Tabari for 651 and 748–760 only, with no rulers known in between; recorded i4 (S196 D6 b)',
                    reason_zh='经检验（S184 C124）：达马万德领主仅见于塔巴里651年与748—760年之记载，其间统治者不详；记为i4（S196 D6 b）'))
if A7:
    REC.append(dict(name_en='Dulafid dynasty', name_zh='杜拉夫王朝', start=840, end=896, outcome='i5_v3', related_polity_id=ABB, source='enwiki;' + BOSD,
                    reason_en='Tested (S184 C131): hereditary governors of Jibal at Karaj with their own coins, but each successor confirmed by the caliphs, "to whom they remained firmly loyal" '
                              '(Bosworth), and in their service as commanders and governors (I5 V3; S196 D7 a)',
                    reason_zh='经检验（S184 C131）：据卡拉季之吉巴勒世袭总督，自铸钱币，然每位继承人皆由哈里发确认，且“始终忠于”哈里发（博斯沃思），以将领与总督身份为其效力（I5 V3；S196 D7 a）'))
if A9:
    REC.append(dict(name_en='Shaddadids of Ani', name_zh='阿尼之沙达德家', start=1072, end=1199, outcome='i5_v1', related_polity_id=SHA, source='enwiki;' + IRSH,
                    reason_en='Tested (S184 C140): the Seljuks sold Ani to Manuchihr (1072), an emir they installed in a city of their own conquest; after the Georgian capture (1124) the emirs '
                              'held Ani again only on terms of vassalage from Georgia or the Eldiguzids (1125–1199) (V1; S196 D9 a)',
                    reason_zh='经检验（S184 C140）：塞尔柱人将阿尼售予马努切赫尔（1072年），其为塞尔柱于自身所征服之城所立之埃米尔；格鲁吉亚取阿尼（1124年）后诸埃米尔仅以格鲁吉亚或埃尔迪居兹家附庸之条件复据之（1125—1199年）（V1；S196 D9 a）'))
if A5:
    REC.append(dict(name_en='Justanids of Rudbar after the Sallarid conquest', name_zh='萨拉里征服后之鲁德巴尔朱斯坦家', start=930, end=1004, outcome='i5_v3', related_polity_id=JUS, source='enwiki;' + IRJO,
                    reason_en='After the Sallarid conquest of Daylam (c. 930) the Justanids were local lords at Rudbar under the Sallarids and allies of the Buyids (Justan IV, Manadhar, Khusrau Shah '
                              'in Madelung\'s list to 1004) (S196 D5 a)',
                    reason_zh='萨拉里家征服德莱木（约930年）后朱斯坦家为萨拉里治下鲁德巴尔之地方领主，并为白益家之盟友（马德隆列表中之朱斯坦四世、马纳扎尔、霍斯陆沙，至1004年）（S196 D5 a）'))
if A10:
    REC.append(dict(name_en='Annazids under the Seljuks', name_zh='塞尔柱治下之安纳兹家', start=1050, end=1117, outcome='i5_v1', related_polity_id=SEL, source='enwiki;' + IRAN,
                    reason_en='From 1050 the Annazids held fiefs that Tughril assigned (Sirwan, Shahrizor, the two Rawands, Dizh-i Mahaki); Sa\'di\'s revolt (1053–1054) failed; the family is said to have '
                              'collapsed by 1117 (S196 D10 a)',
                    reason_zh='1050年起安纳兹家领有图格鲁勒所分之采邑（锡尔万、沙赫里佐尔、二拉万德、马哈基堡）；萨阿迪之叛（1053—1054年）失败；其家据说于1117年前衰亡（S196 D10 a）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', region_id=WA, **r)

# ------------------------------------------------------------------ 8. administrations (W10): none — the lands pass to polities in the data (Abbasids, Samanids, Ghaznavids, Seljuks, Nizaris)

# ------------------------------------------------------------------ 9. relations
PA2 = ALI if A4 else ALI2
REL = [(BAV, ABB, 'vassal_of', 772, 825, 'Sharwin promised loyalty and the land tax to Harun al-Rashid (805).', '沙尔温向哈伦·拉希德许以效忠与土地税（805年）。', 'disputed'),
       (BAV, ABB, 'vassal_of', 839, 864, 'Qarin I was restored as a vassal of the caliph\'s Tahirid governors.', '卡林一世复位为哈里发之塔希尔家总督之附庸。', 'probable'),
       (BAV, PA2, 'vassal_of', 914, 928, 'Al-Utrush forced the Bavandids to accept his rule.', '阿特鲁什迫巴文德家接受其统治。', 'probable'),
       (BAV, SEL, 'vassal_of', 1074, 1194, 'The Ispahbadiyya were mostly Seljuk vassals.', '伊斯帕赫巴德支多为塞尔柱附庸。', 'disputed'),
       (BAV, KHW, 'vassal_of', 1194, 1210, 'Later vassals of the Khwarazmshahs.', '后为花剌子模沙之附庸。', 'disputed'),
       (BAV, KHW, 'merged_into', 1210, '', 'Muhammad II of Khwarazm took Tabaristan after Rustam V\'s murder.', '鲁斯塔姆五世遇害后花剌子模之穆罕默德二世取塔巴里斯坦。', 'probable'),
       (SAF, GHA, 'merged_into', 1002, '', 'Mahmud of Ghazni took Sistan.', '伽色尼之马哈茂德取锡斯坦。', 'certain'),
       (SAJ, ABB, 'vassal_of', 889, 929, 'Nominal caliphal suzerainty; tribute 908–912.', '名义上奉哈里发为宗主；908—912年纳贡。', 'probable'),
       (SAL, SEL, 'vassal_of', 1043, 1062, 'The Salar of Tarom paid tribute to Tughril.', '塔罗姆之萨拉尔向图格鲁勒纳贡。', 'probable'),
       (ZIY, SAM, 'vassal_of', 935, 967, 'Vushmgir was effectively a vassal of the Samanids.', '武什米吉尔实为萨曼王朝之附庸。', 'probable'),
       (ZIY, BUY, 'vassal_of', 967, 977, 'Bisutun recognised Rukn al-Dawla.', '比苏坦奉鲁克纳·道拉。', 'probable'),
       (ZIY, GHA, 'vassal_of', 1012, 1041, 'Manuchihr recognised Mahmud of Ghazni and paid tribute.', '马努切赫尔奉伽色尼之马哈茂德并纳贡。', 'probable'),
       (ZIY, SEL, 'vassal_of', 1041, 1090, 'Anushirvan accepted Tughril as overlord.', '阿努希尔万奉图格鲁勒为宗主。', 'probable'),
       (ZIY, NIZ, 'merged_into', 1090, '', 'The Nizari Ismailis took the Ziyarid domains.', '尼扎里伊斯玛仪派取齐亚尔家之领地。', 'probable'),
       (ILY, SAM, 'vassal_of', 937, 968, 'Nominal Samanid suzerainty.', '名义上奉萨曼为宗主。', 'disputed'),
       (ILY, BUY, 'merged_into', 968, '', 'Adud al-Dawla conquered Kerman.', '阿杜德·道拉征服克尔曼。', 'certain'),
       (BUY, SEL, 'merged_into', 1062, '', 'The Seljuks took Iraq (1055) and then Fars.', '塞尔柱取伊拉克（1055年）后取法尔斯。', 'probable'),
       (RAW, SAL, 'vassal_of', 955, 979, 'Abu\'l-Hayja Husayn paid tribute to Marzuban (955/6).', '阿布勒·海加·侯赛因向马尔祖班纳贡（955/6年）。', 'probable'),
       (RAW, SEL, 'vassal_of', 1054, 1071, 'Wahsudan submitted to Tughril.', '瓦赫苏丹向图格鲁勒称臣。', 'probable'),
       (RAW, SEL, 'merged_into', 1071, '', 'Alp Arslan deposed Mamlan II.', '阿尔斯兰废马姆兰二世。', 'probable'),
       (HAS, BUY, 'vassal_of', 970, 1015, 'Tribute from 970; Adud al-Dawla chose Badr among the brothers.', '970年起纳贡；阿杜德·道拉于诸兄弟中择立巴德尔。', 'probable'),
       (HAS, ANN, 'merged_into', 1015, '', 'Abu\'l-Shawq took the Hasanwayhid lands.', '阿布勒·肖克取哈桑韦希家之地。', 'probable'),
       (KAK, BUY if A8 else RAY, 'vassal_of', 1008, 1029, 'Ala al-Dawla\'s coins named Majd al-Dawla as overlord.', '阿拉·道拉之钱币以马吉德·道拉为宗主。', 'disputed'),
       (KAK, SEL, 'merged_into', 1051, '', 'Tughril took Isfahan.', '图格鲁勒取伊斯法罕。', 'certain'),
       (PA2, SAM, 'merged_into', 928, '', 'Tabaristan passed to the Samanids and their commanders.', '塔巴里斯坦归萨曼王朝及其将领。', 'probable'),
       (SHA, SEL, 'vassal_of', 1054, 1075, 'Abu\'l-Aswar submitted to Tughril.', '阿布勒·阿斯瓦尔向图格鲁勒称臣。', 'probable'),
       (SHA, SEL, 'merged_into', 1075, '', 'Alp Arslan annexed the last Shaddadid lands.', '阿尔斯兰吞并沙达德家余地。', 'probable'),
       (ANN, HAS, 'vassal_of', 1006, 1014, 'Abu\'l-Fath declared himself a Hasanwayhid vassal (1006).', '阿布勒·法特赫自认为哈桑韦希家之附庸（1006年）。', 'disputed')]
if A1:
    REL.append((QRV, ABB, 'merged_into', 839, '', 'Abdallah ibn Tahir\'s forces captured Mazyar for the caliph.', '阿卜杜拉·本·塔希尔之军为哈里发擒马兹亚尔。', 'probable'))
else:
    REL += [(TAH, ABB, 'vassal_of', 821, 873, 'Caliphal governors; the khutba and coins named the caliph.', '哈里发之总督；呼图白与钱币奉哈里发之名。', 'certain'),
            (TAH, SAF, 'merged_into', 873, '', 'Ya\'qub ibn al-Layth took Nishapur.', '雅库布·本·莱斯取内沙布尔。', 'certain')]
if not A3:
    REL.append((BAV, ZIY, 'vassal_of', 1006, 1041, 'Bavandid princes held mountain districts as Ziyarid vassals.', '巴文德诸王子以齐亚尔附庸身份据山区诸县。', 'disputed'))
    REL[3] = (BAV, SEL, 'vassal_of', 1041, 1194, 'Mountain lords and then the Ispahbadiyya as Seljuk vassals.', '山区领主及其后之伊斯帕赫巴德支为塞尔柱附庸。', 'disputed')
if not A4:
    REL.append((ALI, SAM, 'merged_into', 900, '', 'The Samanids took Tabaristan.', '萨曼王朝取塔巴里斯坦。', 'probable'))
    REL.append((ALI2, ALI, 'restoration_of', '', '', 'Zaydi rule at Amol restored by al-Utrush after 14 years.', '阿特鲁什于14年后恢复阿莫勒之栽德派统治。', 'probable'))
REL.append((JUS, SAL, 'merged_into', 930, '', 'The Sallarids conquered Daylam.', '萨拉里家征服德莱木。', 'disputed') if A5 else
           (JUS, SAL, 'vassal_of', 930, 989, 'Local lords at Rudbar under the Sallarids.', '萨拉里治下鲁德巴尔之地方领主。', 'disputed'))
REL.append((ANN, SEL, 'merged_into', 1050, '', 'Tughril reinstated the Annazids in fiefs he assigned.', '图格鲁勒以其所分之采邑重立安纳兹家。', 'probable') if A10 else
           (ANN, SEL, 'vassal_of', 1050, 1117, 'Muhalhil paid homage to Tughril.', '穆哈勒希勒向图格鲁勒称臣。', 'probable'))
if A6:
    REL.append((MAS, ABB, 'merged_into', 760, '', 'The Abbasid army captured the Masmughan.', '阿拔斯军擒马斯穆罕。', 'probable'))
if not A7:
    REL += [(DUL, ABB, 'vassal_of', 867, 896, 'Each Dulafid was confirmed by the caliph.', '杜拉夫家每位继承人皆由哈里发确认。', 'probable'),
            (DUL, ABB, 'merged_into', 896, '', 'Al-Mu\'tadid deposed the Dulafids.', '穆阿台迪德废杜拉夫家。', 'probable')]
if not A8:
    REL += [(RAY, BUY, 'split_from', 984, '', 'Fakhr al-Dawla did not acknowledge his nephews in Baghdad and Shiraz.', '法赫尔·道拉不奉巴格达与设拉子之诸侄。', 'probable'),
            (RAY, GHA, 'merged_into', 1029, '', 'Mahmud of Ghazni deposed Majd al-Dawla.', '伽色尼之马哈茂德废马吉德·道拉。', 'certain'),
            (HAM, RAY, 'split_from', 997, '', 'Fakhr al-Dawla\'s sons divided Jibal.', '法赫尔·道拉诸子分吉巴勒。', 'probable'),
            (HAM, KAK, 'merged_into', 1024, '', 'Ala al-Dawla took Hamadan.', '阿拉·道拉取哈马丹。', 'probable')]
if not A9:
    REL += [(ANI, SEL, 'vassal_of', 1072, 1124, 'Ani held under Seljuk suzerainty.', '于塞尔柱宗主下据阿尼。', 'probable'),
            (ANI, GEO, 'merged_into', 1124, '', 'David IV took Ani.', '大卫四世取阿尼。', 'probable')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(SAF, 'Saffarid Dynasty', 'same', 'Q45310', 'Snapshots 860–899 (4.9–2,436 thousand km²); the data has 861–913 and 923–1002 (date_check: Cliopatria stops at 899 and has nothing for the later Saffarids)',
   '快照860—899年（0.49万至243.6万平方公里）；本数据为861—913年与923—1002年（date_check：Cliopatria止于899年，无后期萨法尔家）')
CW(SAJ, 'Sajid Dynasty', 'same', 'Q3432153', 'Snapshots 898–935 (57.9–58.2 thousand km²); the data has 889–929 (date_check: Cliopatria starts at 898 and runs to 935)',
   '快照898—935年（5.79万至5.82万平方公里）；本数据为889—929年（date_check：Cliopatria始于898年，延至935年）')
CW(PA2 if not A4 else ALI, 'Zaydi Alid dynasties', 'same' if A4 else 'part', 'Q1990528',
   'Snapshots 866–935 with none for 911–921 (40.6–46.1 thousand km²); the data has ' + ('864–900 and 914–928' if A4 else '914–928 (the Hasanid emirate 864–900 is a separate polity, S196 D4 b)') + ' (date_check: Cliopatria runs to 935)',
   '快照866—935年，911—921年无（4.06万至4.61万平方公里）；本数据为' + ('864—900年与914—928年' if A4 else '914—928年（哈桑系埃米尔国864—900年另为一政权，S196 D4 b）') + '（date_check：Cliopatria延至935年）')
if not A4:
    CW(ALI, 'Zaydi Alid dynasties', 'part', 'Q1990528', 'The years 864–900 of Cliopatria\'s "Zaydi Alid dynasties" (snapshots 866–910)', 'Cliopatria“Zaydi Alid dynasties”之864—900年部分（快照866—910年）')
CW(ZIY, 'Ziyarid dynasty', 'same', 'Q207044', 'Snapshots 936–979 (40.5–41.0 thousand km²); the data has 931–981 and 997–1090 (date_check: nothing for 931–935 or after 979)',
   '快照936—979年（4.05万至4.10万平方公里）；本数据为931—981年与997—1090年（date_check：931—935年与979年后无）')
CW(BUY, 'Buyid Dynasty', 'same', 'Q12536', 'Snapshots 936–1055 with none for 947–969 (250–1,310 thousand km²); Cliopatria\'s Wikidata item is the Abbasid Caliphate\'s (the enwiki article\'s is Q273874), '
   'and its composite "Abbasid Caliphate/Buyid Dynasty" (947–969, 736 thousand km²) covers Buyid Iraq; the data has 934–1062 (date_check: Cliopatria stops at 1055)',
   '快照936—1055年，947—969年无（25万至131万平方公里）；Cliopatria之Wikidata条目为阿拔斯哈里发国之条目（英文维基条目为Q273874），其复合条目“Abbasid Caliphate/Buyid Dynasty”（947—969年，73.6万平方公里）涵盖白益家之伊拉克；'
   '本数据为934—1062年（date_check：Cliopatria止于1055年）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); the S195 Ziyarid of Yemen and Yu'firid grades for small Islamic amirates.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
TB = g('B', 'Qanats, irrigation works and urban crafts of the Iranian plateau.', '伊朗高原之坎儿井、灌溉工程与城市手工业。')
LOC = g('C', 'Local wars only.', '仅有地方战事。')
CU = g('C', 'Ordinary output in the regional tradition.', '地区传统中之一般成就。')
GC = g('C', 'Hereditary rule with a small court.', '世袭统治，宫廷规模小。')
SC = g('C', 'Ordinary for medieval Iran.', '中世纪伊朗之一般水平。')
MTN = le('C', 'a mountain economy of fields, flocks and forest.', '田地、畜群与森林之山区经济。')
TAB = g('C', 'Tabaristan\'s rice, silk and timber.', '塔巴里斯坦之稻米、丝绸与木材。')
VAS = g('C', 'A vassal force in its overlords\' wars.', '于宗主战事中为附庸之兵。')
RT = {}
RT[BAV] = ([CC(MTN, LOC, le('C', 'Middle Persian legends of the house.', '家族之中古波斯语传说。'), TC, le('C', 'a mountain lordship.', '山区领主。'), SC)] if not A2 else []) + [
    CC(MTN, g('C', 'Joined Vindadhurmuzd against the Arabs; lost to Mazyar (825).', '与温达杜尔穆兹德共抗阿拉伯人；败于马兹亚尔（825年）。'), CU, TC, GC, SC),
    CC(TAB, g('C', 'Shifted between Tahirids, Alids and Samanids.', '周旋于塔希尔、阿里后裔与萨曼之间。'), g('C', 'Conversion to Islam (842); the Marzuban-nama of Marzuban ibn Rustam.', '改宗伊斯兰（842年）；马尔祖班·本·鲁斯塔姆之《马尔祖班纳马》。'), TC, GC, SC),
    CC(TAB, LOC, CU, TC, g('C', 'Hereditary ispahbadhs; Shahriyar III deposed by Ziyarid kin (1006).', '世袭伊斯帕赫巴德；沙赫里亚尔三世为齐亚尔亲族所废（1006年）。'), SC)] + (
    [CC(MTN, VAS, CU, TC, g('D', 'Princes held scattered districts under the Ziyarids.', '诸王子于齐亚尔治下据零散诸县。'), SC)] if not A3 else []) + [
    CC(TAB, g('C', 'Seljuk vassals; fought the Nizaris of Alamut.', '塞尔柱附庸；与阿剌模忒之尼扎里交战。'), CU, TC, GC, SC),
    CC(TAB, g('C', 'Held Gilan and Qumis at times; fell to Khwarazm (1210).', '有时据吉兰与库米斯；亡于花剌子模（1210年）。'), g('C', 'Ibn Isfandiyar\'s History of Tabaristan draws on their court.', '伊本·伊斯凡迪亚尔之《塔巴里斯坦史》取材于其宫廷。'), TC, GC, SC)]
SB = g('B', 'Khurasan\'s caravan towns and the mint of Nishapur.', '呼罗珊之商队城镇与内沙布尔铸币厂。')
if not A1:
    RT[TAH] = [CC(SB, g('B', 'Held Khurasan and the eastern frontier for the caliphs.', '为哈里发守呼罗珊与东部边疆。'), g('B', 'Patrons of Arabic letters; Abdallah\'s qanat law.', '阿拉伯文学之赞助者；阿卜杜拉之坎儿井法。'), TB,
                  g('B', 'An orderly provincial administration from Nishapur.', '自内沙布尔之有序省级行政。'), SC),
               CC(SB, g('B', 'Captured Mazyar (839) and held Tabaristan.', '擒马兹亚尔（839年）并据塔巴里斯坦。'), g('B', 'Patrons of Arabic letters.', '阿拉伯文学之赞助者。'), TB, g('B', 'The governorship at its height under Abdallah.', '阿卜杜拉治下总督府之全盛。'), SC),
               CC(SB, g('C', 'Lost Tabaristan (864) and Sistan to the Saffarids.', '失塔巴里斯坦（864年）与锡斯坦于萨法尔。'), CU, TB, g('C', 'Decline under Muhammad ibn Tahir.', '穆罕默德·本·塔希尔治下衰落。'), SC)]
SIS = g('C', 'Sistan\'s irrigated oases and the eastern trade routes.', '锡斯坦之灌溉绿洲与东方商路。')
RT[SAF] = [CC(g('B', 'Booty and the revenues of Khurasan and Fars.', '战利品与呼罗珊、法尔斯之税收。'), g('A', 'Took Herat, Fars and Nishapur; marched on Baghdad (876).', '取赫拉特、法尔斯与内沙布尔；进军巴格达（876年）。'),
               g('B', 'Ya\'qub had his praises sung in Persian, not Arabic.', '雅库布令以波斯语而非阿拉伯语颂之。'), TC, g('C', 'Personal rule of a soldier-founder.', '军人创立者之个人统治。'), SC),
           CC(g('B', 'The revenues of Khurasan and Fars.', '呼罗珊与法尔斯之税收。'), g('B', 'Amr held Khurasan; defeated by the Samanids at Balkh (900).', '阿姆尔据呼罗珊；于巴尔赫败于萨曼（900年）。'), CU, TC, g('C', 'Amr\'s treasury and caliphal investiture.', '阿姆尔之国库与哈里发册封。'), SC),
           CC(SIS, g('C', 'Lost Fars and Kerman; Sistan fell to the Samanids (913).', '失法尔斯与克尔曼；锡斯坦陷于萨曼（913年）。'), CU, TC, g('D', 'Rival heirs and the army chose amirs.', '诸继承人相争，军队择立埃米尔。'), SC),
           CC(SIS, LOC, CU, TC, GC, SC),
           CC(SIS, g('C', 'Khalaf held Sistan until Mahmud of Ghazni (1002).', '哈拉夫据锡斯坦至伽色尼之马哈茂德（1002年）。'), g('C', 'Khalaf commissioned a large Qur\'an commentary.', '哈拉夫命编大部古兰经注。'), TC, GC, SC)]
AZE = g('C', 'Azerbaijan\'s towns and the tribute of Armenia.', '阿塞拜疆之城镇与亚美尼亚之贡赋。')
RT[SAJ] = [CC(AZE, g('C', 'Campaigns in Armenia; Smbat I recognised as king.', '征亚美尼亚；承认斯姆巴特一世为王。'), CU, TC, GC, SC),
           CC(AZE, g('B', 'Yusuf executed Smbat I and invaded Georgia; captured by the caliph\'s army (919).', '优素福处死斯姆巴特一世并侵格鲁吉亚；为哈里发军所擒（919年）。'), CU, TC, g('C', 'Ghulam regents and revolts.', '古拉姆摄政与叛乱。'), SC)]
RT[SAL] = [CC(MTN, LOC, CU, TC, GC, SC),
           CC(AZE, g('B', 'Took Azerbaijan, Arran and Dvin; repulsed the Rus at Barda.', '取阿塞拜疆、阿兰与德文；于巴尔达逐罗斯人。'), g('C', 'Isma\'ili da\'is at court.', '宫廷中有伊斯玛仪宣教师。'), TC, g('C', 'Two branches; Marzuban captured by the Buyids (948).', '两支并立；马尔祖班为白益所擒（948年）。'), SC),
           CC(MTN, LOC, CU, TC, g('D', 'Lost Azerbaijan to the Rawwadids.', '失阿塞拜疆于拉瓦德家。'), SC),
           CC(MTN, VAS, CU, TC, GC, SC)]
JIB = g('B', 'The revenues of Jibal and its towns.', '吉巴勒及其城镇之税收。')
GOR = g('C', 'Gorgan\'s trade with the steppe and Tabaristan\'s produce.', '戈尔甘与草原之贸易及塔巴里斯坦之物产。')
RT[ZIY] = [CC(JIB, g('A', 'Took Jibal, Isfahan and Tabaristan in four years.', '四年内取吉巴勒、伊斯法罕与塔巴里斯坦。'), g('C', 'Mardavij planned to restore the Iranian monarchy.', '马尔达维季图复伊朗王权。'), TC, g('D', 'Personal rule; killed by his own slaves.', '个人统治；为己之奴隶所杀。'), SC),
           CC(GOR, g('C', 'Lost Ray to the Buyids (943); Samanid vassals.', '失赖伊于白益（943年）；萨曼附庸。'), CU, TC, GC, SC),
           CC(GOR, LOC, g('B', 'Qabus a noted Arabic stylist; the Gunbad-i Qabus tower (1006).', '卡布斯为著名阿拉伯文体家；卡布斯拱北塔（1006年）。'), TC, g('C', 'Qabus exiled 981–997.', '卡布斯流亡981—997年。'), SC),
           CC(GOR, VAS, g('B', 'The Gunbad-i Qabus; al-Biruni at Qabus\'s court.', '卡布斯拱北塔；比鲁尼于卡布斯宫廷。'), TC, g('C', 'Qabus deposed by his army (1012); Ghaznavid vassals.', '卡布斯为军所废（1012年）；伽色尼附庸。'), SC),
           CC(GOR, VAS, g('B', 'Kay Kavus\'s Qabus-nama, a classic of Persian prose.', '凯·卡乌斯之《卡布斯教诲录》，波斯散文经典。'), TC, GC, SC)]
KER = g('C', 'Kerman\'s oases and the route to the Gulf.', '克尔曼之绿洲与通海湾之路。')
RT[ILY] = [CC(KER, LOC, CU, TC, GC, SC), CC(KER, g('C', 'Held Kerman against the Buyids until 968.', '据克尔曼抗白益至968年。'), CU, TC, GC, SC)]
BIR = g('B', 'Iraq and Fars: the richest provinces of the caliphate.', '伊拉克与法尔斯：哈里发国最富诸省。')
BTB = g('B', 'Band-i Amir dam; irrigation of Iraq and Fars.', '阿米尔坝；伊拉克与法尔斯之灌溉。')
RT[BUY] = [CC(g('B', 'Fars and Jibal.', '法尔斯与吉巴勒。'), g('A', 'Took Fars, Jibal and Baghdad (945).', '取法尔斯、吉巴勒与巴格达（945年）。'), CU, TC, g('C', 'Three brothers shared the realm.', '三兄弟分治疆域。'), SC),
           CC(BIR, g('B', 'Took Oman and Kerman; wars with the Hamdanids.', '取阿曼与克尔曼；与哈姆丹家交战。'), g('B', 'Patrons of Shi\'ite learning; Ibn al-Amid\'s circle.', '什叶派学术之赞助者；伊本·阿米德之圈子。'), TB, g('B', 'The caliph kept as a figurehead; iqta grants.', '保留哈里发为傀儡；伊克塔分封。'), SC),
           CC(BIR, g('A', 'Adud al-Dawla united the realm and made the Ziyarids and Hamdanids submit.', '阿杜德·道拉统一疆域，迫齐亚尔与哈姆丹称臣。'), g('A', 'The Adudi hospital in Baghdad; poets and scholars at Shiraz.', '巴格达之阿杜德医院；设拉子之诗人与学者。'), BTB, g('A', 'Adud al-Dawla ruled as shahanshah over his kin.', '阿杜德·道拉以沙汗沙之名统其亲族。'), g('B', 'Hospitals and public works.', '医院与公共工程。')),
           CC(BIR, g('C', 'Wars among the princes.', '诸王子间之战事。'), g('B', 'Al-Sharif al-Radi; Miskawayh\'s histories.', '谢里夫·拉迪；米斯凯韦之史书。'), TB, g('C', 'Succession wars; Daylamite and Turkish troops at odds.', '继承之战；德莱木与突厥兵相争。'), SC),
           CC(g('C', 'Revenues fell with the mutinies of the troops.', '兵变致税收下降。'), g('D', 'Lost Ray, Iraq (1055) and Fars to the Ghaznavids and Seljuks.', '失赖伊、伊拉克（1055年）与法尔斯于伽色尼与塞尔柱。'), CU, TB, g('D', 'Family feuds; the Turkish troops made amirs.', '家族内讧；突厥兵立埃米尔。'), SC)]
RT[RAW] = [CC(AZE, VAS, CU, TC, GC, SC),
           CC(AZE, g('C', 'Wahsudan fought the Oghuz raiders.', '瓦赫苏丹抗乌古斯侵掠者。'), g('B', 'Qatran of Tabriz, an early Persian court poet.', '大不里士之卡特兰，早期波斯宫廷诗人。'), TC, GC, SC),
           CC(AZE, VAS, CU, TC, GC, SC)]
ZAG = g('C', 'The Zagros roads and the pastoral economy of the Kurds.', '扎格罗斯之道路与库尔德人之游牧经济。')
RT[HAS] = [CC(ZAG, LOC, CU, TC, GC, SC),
           CC(ZAG, g('C', 'Badr held his lands among the Buyid feuds.', '巴德尔于白益内讧中守其领地。'), CU, TC, g('B', 'Badr known for just rule and charitable works.', '巴德尔以公正统治与慈善事业著称。'), g('B', 'Badr\'s caravanserais and alms.', '巴德尔之商队驿站与施舍。'))]
RT[KAK] = [CC(g('B', 'Isfahan and its region.', '伊斯法罕及其地区。'), VAS, g('B', 'Avicenna served Ala al-Dawla as vizier at Isfahan.', '伊本·西那于伊斯法罕任阿拉·道拉之维齐尔。'), TC, GC, SC),
           CC(g('B', 'Isfahan and Hamadan.', '伊斯法罕与哈马丹。'), g('C', 'Took Hamadan; lost Isfahan to the Ghaznavids and Seljuks.', '取哈马丹；失伊斯法罕于伽色尼与塞尔柱。'), g('B', 'Avicenna\'s later works; the walls of Isfahan.', '伊本·西那晚期著作；伊斯法罕城墙。'), TC, GC, SC)]
ZE = g('B', 'Zaydi learning; al-Utrush converted the Daylamites and Gilites.', '栽德派学术；阿特鲁什使德莱木人与吉兰人改宗。')
ZG = g('C', 'An imamate dependent on Daylamite support.', '依赖德莱木支持之伊玛目政权。')
RT_ALI = [CC(TAB, g('B', 'Held Tabaristan against the Tahirids and Saffarids.', '抗塔希尔与萨法尔守塔巴里斯坦。'), g('C', 'The first Zaydi state in Iran.', '伊朗首个栽德派国家。'), TC, ZG, SC),
          CC(TAB, g('C', 'Muhammad ibn Zayd killed by the Samanids (900).', '穆罕默德·本·栽德为萨曼所杀（900年）。'), CU, TC, ZG, SC)]
RT_ALI2 = [CC(TAB, g('C', 'Defeated the Samanids on the Burrud (914).', '于布鲁德河败萨曼（914年）。'), ZE, TC, g('D', 'Daylamite commanders made and unmade the Alids.', '德莱木将领废立阿里后裔。'), SC)]
if A4:
    RT[ALI] = RT_ALI + RT_ALI2
else:
    RT[ALI] = RT_ALI; RT[ALI2] = RT_ALI2
RT[JUS] = [CC(MTN, g('C', 'Daylamite infantry; sheltered Yahya ibn Abdallah (791).', '德莱木步兵；庇护叶海亚·本·阿卜杜拉（791年）。'), CU, TC, GC, SC),
           CC(MTN, g('C', 'Allied with the Zaydi Alids.', '与栽德派阿里后裔结盟。'), CU, TC, g('C', 'Kings of Daylam; Rudbar fortresses.', '德莱木之王；鲁德巴尔诸堡。'), SC)] + (
           [] if A5 else [CC(MTN, VAS, CU, TC, GC, SC)])
ARR = g('C', 'Ganja and the towns of Arran.', '占贾与阿兰诸城。')
RT[SHA] = [CC(le('C', 'Dvin.', '德文。'), LOC, CU, TC, GC, SC),
           CC(ARR, g('C', 'Wars with the Armenians, Georgians and Rus.', '与亚美尼亚、格鲁吉亚与罗斯交战。'), CU, TC, GC, SC),
           CC(ARR, VAS, g('C', 'Persian poetry at Ganja.', '占贾之波斯诗歌。'), TC, GC, SC)]
RT[ANN] = [CC(ZAG, LOC, CU, TC, GC, SC), CC(ZAG, g('C', 'Took the Hasanwayhid lands (1015).', '取哈桑韦希家之地（1015年）。'), CU, TC, GC, SC)] + (
           [] if A10 else [CC(ZAG, VAS, CU, TC, g('D', 'Fiefs held under the Seljuks.', '于塞尔柱治下领采邑。'), SC)])
if A6:
    RT[MAS] = [CC(MTN, LOC, CU, TC, le('C', 'a lordship under a Sasanian title.', '袭萨珊称号之领主。'), SC)]
if not A7:
    RT[DUL] = [CC(JIB, g('C', 'Commanders in the caliph\'s wars.', '于哈里发战事中任将领。'), g('C', 'Abu Dulaf was a poet and patron.', '阿布·杜拉夫为诗人与赞助者。'), TC, GC, SC)]
if not A8:
    RT[RAY] = [CC(JIB, g('C', 'Fakhr al-Dawla held Jibal against his nephews.', '法赫尔·道拉抗诸侄守吉巴勒。'), g('B', 'The vizier al-Sahib ibn Abbad\'s library and circle.', '维齐尔萨希布·本·阿巴德之藏书与圈子。'), TC, GC, SC),
               CC(JIB, g('C', 'Lost Ray to Mahmud of Ghazni (1029).', '失赖伊于伽色尼之马哈茂德（1029年）。'), CU, TC, g('C', 'Sayyida Shirin ruled for her son.', '赛义达·希林为其子执政。'), SC)]
    RT[HAM] = [CC(JIB, LOC, g('B', 'Avicenna served Shams al-Dawla as vizier.', '伊本·西那任沙姆斯·道拉之维齐尔。'), TC, GC, SC)]
if not A9:
    RT[ANI] = [CC(g('C', 'Ani on the trade route through Armenia.', '阿尼位于穿越亚美尼亚之商路。'), VAS, g('C', 'The Manuchihr mosque at Ani.', '阿尼之马努切赫尔清真寺。'), TC, GC, SC)]
RSRC = {BAV: 'enwiki;' + IRBA, SAF: 'enwiki;' + BRSA, SAJ: W, SAL: 'enwiki;' + IRMO, ZIY: 'enwiki;' + IRZI, ILY: 'enwiki;' + IREL, BUY: 'enwiki;' + BRBU,
        RAW: 'enwiki;' + IRRA, HAS: 'enwiki;' + BRHA, KAK: 'enwiki;' + IRKA, ALI: 'enwiki;' + IRAL, JUS: 'enwiki;' + IRJO, SHA: 'enwiki;' + IRSH, ANN: 'enwiki;' + IRAN}
for k_, v_ in ((ALI2, 'enwiki;' + IRAL), (MAS, W), (DUL, 'enwiki;' + BOSD), (RAY, 'enwiki;' + BRBU), (HAM, 'enwiki;' + BRBU), (ANI, 'enwiki;' + IRSH), (None if A1 else TAH, 'enwiki;' + IRTA)):
    if k_:
        RSRC[k_] = v_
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
