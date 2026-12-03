"""S165 — S3-G04-B12a: Saurashtra, Kutch, Gujarat and Malwa, 553–1807. PROPOSED 2026-11-15.
Report notes/sessions/2026-11-15-S165-G04-B12a.md. Template: changes/S164_G04_B11.py. South Asia Rules R1–R7 a (standards v1.49).
B12 split by Xuhui (W6, 2026-11-15): B12a here; B12b (the Mughal Empire, the Sur Empire, Garha, Orchha, Rewa and the central Indian
tests) follows.

Batch: the Kingdom of Valabhi (P00220), the Chudasama dynasty (P00419), Cutch State (P00530), the Gujarat Sultanate (P00683) and the
three Malwa sultanates (P00695; P01378 Qadir Shah; P01379 Baz Bahadur); tests from the S151 screening: the Saindhavas of Ghumli
(C081, D5), the Kathiawar states Nawanagar (D6), Junagadh under the Babi nawabs (D7), Bhavnagar and Gondal (C178, recorded); records:
the Gurjaras of Lata (C056), the Chalukyas of Lata and the Garulakas (C057), the other Kathiawar talukas (C179); crosswalk: Maitraka
Dynasty (C055).

Switches (recommendation first; see the report):
  D1 Valabhi, start: 'a' c. 553 (R1 a: Guhasena dropped the formula of allegiance to a paramount lord and his successors took the
     sovereign titles; enwiki infobox "Sovereignty: 553"; "Nominal start: c. 475", Bhatarka, a Gupta senapati) | 'b' c. 475.
  D2 Chudasama dynasty: 'a' two spans, c. 950–1114 and 1299–1470, with a dependency gap (Jayasimha Siddharaja's conquest of Junagadh
     and the Chaulukya and Vaghela overlordship) | 'b' one span c. 950–1470.
  D3 Cutch State, start: 'a' 1548 (v1.16: Khengarji I, the first ruler attested in contemporary records, united Kutch with the help
     of the Gujarat sultan; "Traditional (nominal) start: c. 1147", Lakho Jadani of the bardic genealogy) | 'b' c. 1147.
  D4 Gujarat Sultanate, start: 'a' 1396 (CHI III: the kingdom established in 1396, when Zafar Khan ceased to obey Delhi; as Jaunpur
     1394, S161 D2 a, and Khandesh 1382) | 'b' 1407 (the royal title and coins of Muzaffar Shah I).
  D5 Saindhavas of Ghumli (C081): 'a' record i5_v3 (Altekar, EI 26: feudatories of the Pratiharas; mahasamanta titles in their own
     grants) | 'b' add as a polity, c. 776–920.
  D6 Nawanagar (C178): 'a' add, 1540–1807, with a gap 1664–1673 (Mughal occupation as Islamnagar), end at the Walker Settlement (R3 a)
     | 'b' record (filter, F3 not met).
  D7 Junagadh under the Babi nawabs (C178): 'a' add from 1748 (Sher Khan Babi's independence) | 'b' add from 1730 (enwiki: the year
     he took charge of Junagadh as the Mughal deputy faujdar).

Run from the repo root:  python changes/S165_G04_B12a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7')
SW = {k: os.environ.get(f'S165_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S165')
DATE = '2026-11-15'
W = 'enwiki'
SA = 'reg.south_asia'
VAL, CHU, CUT, GUJ, MAL, QAD, BAZ = 'P00220', 'P00419', 'P00530', 'P00683', 'P00695', 'P01378', 'P01379'
LEGACY = [VAL, CHU, CUT, GUJ, MAL, QAD, BAZ]
GUP, LGU, BCH, PRA, RAS, UMA, ABB, CHA, DEL, SAM, MEW, MUG, SUR, KHA, POR, MAR, MRW, PAR = (
    'P00173', 'P00228', 'P00240', 'P00305', 'P00314', 'P00286', 'P00313', 'P01374', 'P00562', 'P00654', 'P00255', 'P00782', 'P00791',
    'P00676', 'P00528', 'P00847', 'P00576', 'P00415')
TAG = ('S3-G04-B12a (S165): ', 'S3-G04-B12a（S165）：')
VAL_S = 553 if A1 else 475
CUT_S = 1548 if A3 else 1147
GUJ_S = 1396 if A4 else 1407
JUN_S = 1748 if A7 else 1730

# ------------------------------------------------------------------ sources
EB = 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/'
for args in [
        ('chi3_gujarat', 'W. Haig (ed.), The Cambridge History of India, vol. 3: Turks and Afghans (1928), ch. XIII "Gujarat and Khandesh" (read at cristoraul.org, the Gujarat part)',
         'https://cristoraul.org/ENGLISH/readinghall/THIRDMILLENNIUMLIBRARY/Turks-and-Afghans/13-HISTORY-OF-INDIA-GUJARAT-AND-KHANDESH.html', DATE,
         'Read: the kingdom of Gujarat established in 1396, when Zafar Khan declared his independence amid the strife of the rival kings of Delhi; in 1403 his son Tatar Khan imprisoned him and proclaimed himself king, and Zafar was restored after Tatar Khan\'s death; in 1407 Sultan Muzaffar invaded Malwa and besieged Hushang Shah in Dhar; Ahmad I succeeded in 1411 and died on 16 August 1442; Muhammad (Karim) died on 10 February 1451; Qutb-ud-din Ahmad enthroned about 13 February 1451, died 18 May 1458; Daud reigned 27 days; Mahmud Begarha acceded on 25 May 1458 and died on 23 November 1511; Mandalik surrendered Girnar on 4 December 1470; Champaner fell on 21 November 1484; Muzaffar II died on 7 April 1526; Bahadur ascended on 11 July 1526; in 1535 Humayun took Mandu and Champaner and Bahadur escaped to Diu'),
        ('majumdar_chron_guj', 'M. R. Majumdar, Chronology of Gujarat, vol. 1 (to 942 A.D.) (Baroda: M. S. University, 1960) (read at jainqq.org, pp. 209–212)',
         'https://jainqq.org/pagetext/Chronology_of_Gujarat/006799/210', DATE,
         'Read: Bhatarka, a Gupta general of the Maitraka clan, governed Saurashtra from Valabhipur; Dronasimha, "the first de jure ruler of that line", took the title maharaja and was installed by the paramount ruler (probably Budhagupta) while the family still paid nominal homage to the Gupta emperor; the earliest grant is Dronasimha\'s of Valabhi year 183 (502); after Guhasena the Valabhi records make no reference to Gupta suzerainty (the Imperial Guptas overthrown between 550 and 570); Valabhi independent and supreme over northern Gujarat and part of Malwa when Hiuen Tsang visited (640); Dharasena IV c. 644–653; the first Arab invasion under Siladitya V (725–735); the fleet of Amru bin Jamal reached Barada (758); the second expedition took the town about 776, ending Maitraka rule'),
        ('campbell_valabhi', 'J. M. Campbell, History of Gujarat, Gazetteer of the Bombay Presidency vol. 1, part 1 (1896), chapter VIII "The Valabhis (A.D. 509–766)" and part II, the Mandu chapter (Malwa sultans) (read at gutenberg.org, ebook 54652)',
         'https://www.gutenberg.org/ebooks/54652.txt.utf-8', DATE,
         'Read: Bhatarka styled senapati, a general of the Guptas; Dronasimha made king by a paramount lord; the earliest grant Dhruvasena I\'s of G. 207 (526), whose grant of 535 still lists offices such as mahapratihara and mahadandanayaka; Dharasena II maharaja in 571 and mahasamanta in 588 and 589, suggesting he acknowledged a stronger overlord; Dharasena IV (c. 640–649) used the imperial titles maharajadhiraja, paramesvara and chakravartin (G. 330, 649); the latest grant Siladitya VII\'s of G. 447 (766); the fall linked to an Arab naval raid. Mandu: Dilawar Khan assumed royal state in 1401 (Mahmud Tughluq at Dhar in 1398); Hoshang restored in 1408 after a year\'s confinement in Gujarat; Mahmud Khilji crowned in 1436; Ghiyas-ud-din 1469–1500; Nasir-ud-din to 1512 (other lists 1510); Mallu Khan (Kadir Shah) held Mandu from about 1536 until Sher Shah\'s forces drove him out (1542); Shujaat Khan independent in 1554; Baz Bahadur crowned 1555, defeated 1561, reinstated, and defeated again in 1562; he submitted to Akbar in 1570'),
        ('altekar_ei26_saindhava', 'A. S. Altekar, "Six Saindhava copper-plate grants from Ghumli", Epigraphia Indica 26 (1941–42), no. 27, pp. 185–226; with B. K. Shelat, Chronological Systems of Gujarat (read at jainqq.org, pp. 185–198 and search extracts)',
         'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_26/032580/247', DATE,
         'Read: the dynasty ruled western Kathiawar from Bhutambilika (Ghumli); Pushyadeva c. 734–754, Krishnaraja I c. 754–774, Agguka I c. 774–794, Ranaka c. 794–814, Krishnaraja II c. 814–824, Agguka II (charter A, G. E. 513 = 832–833) under the guardianship of his uncle Jaika I, Jaika I c. 834–849, Chamundaraja c. 849–874, Agguka III (charter E, G. E. 567 = 886–887), Jaika II (charter F, G. E. 596 = 915–916, "Mahasamantadhipati"); the Saindhavas were feudatories of the Pratiharas but do not seem to have joined their overlords\' campaigns; the kingdom did not extend beyond western Kathiawar (Apara-Surashtra-mandala); Mirashi (CII 4) calls them "the Saindhava feudatory family"'),
        ('eb1911_cutch', 'Encyclopaedia Britannica, 11th ed. (1911), "Cutch" (read at en.wikisource)', EB + 'Cutch', DATE,
         'Read: Cutch invaded about the 13th century by Mahommedans of the Summa tribe from Sind; after a family quarrel Khengayi fled to Ahmedabad, and the viceroy reinstated him in the sovereignty of Cutch and Morvi with the title of rao about 1540; Pragji murdered his elder brother and usurped (1697); the Sind invasions under Rao Ghodji (from 1760); Rao Rayadan (1778) dethroned and confined by Fateh Mahommed, who ruled until his death in 1813; Husain Miyan; Bharmulji; a British force crossed the Runn in November 1815 and a treaty confirmed him on ceding Anjar; he was deposed and his infant son Desalji II raised to the throne (1819)'),
        ('eb1911_malwa', 'Encyclopaedia Britannica, 11th ed. (1911), "Malwa" and "Mandu" (read at en.wikisource)', EB + 'Malwa', DATE,
         'Read: the Mahommedans invaded Malwa in 1235; in 1401 Dilawar Khan Ghori founded an independent kingdom which lasted till 1531; its greatest ruler Hoshang Shah (1405–1435) made Mandu his capital; Malwa annexed to the Mogul empire by Akbar in 1562. Mandu: the capital of the Mahommedan kingdom of Malwa, at its greatest splendour under Hoshang Shah; the Jama Masjid and his marble tomb'),
        ('eb1911_gujarat', 'Encyclopaedia Britannica, 11th ed. (1911), "Gujarat" and "Kathiawar" (read at en.wikisource)', EB + 'Gujarat', DATE,
         'Read: the Mahommedan dynasty of Gujarat ruled from 1396 to 1572 and founded Ahmedabad. Kathiawar: the Jaitwas, Churasamas, Solunkis and Walas were proprietors of the soil who exercised sovereignty before the immigration of the Jhalas, Jadejas, Gohels, Kathis, Mahommedans and Mahrattas; 193 states in 1901, of which 14 exercised independent jurisdiction; the eight first-class states are Junagarh, Nawanagar, Bhaunagar, Porbandar, Dhrangadra, Morvi, Gondal and Jafarabad'),
        ('eb1911_kathiawar_states', 'Encyclopaedia Britannica, 11th ed. (1911), "Junagarh", "Nawanagar", "Bhaunagar" and "Gondal" (read at en.wikisource)', EB + 'Nawanagar', DATE,
         'Read: Junagarh receives a considerable tribute from minor states in Kathiawar and its ruler first entered into engagements with the British in 1807; Nawanagar, whose chief is the Jam, a Jareja Rajput of the same clan as the rao of Cutch, founded by Jam Rawal in 1540; Bhaunagar, the chief of the Gohel Rajputs, said to have settled in the district about 1260, its town founded in 1723 by Bhausinghji in place of Sihor, exposed to the Mahratta power; Gondal, a Jadeja Rajput state of 1024 square miles')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
for pid_, lat, lon, qid, men, mzh, nen, nzh in [
        ('place.vallabhi', '21.888', '71.88', 'Q2772307', 'Vallabhipur', '瓦拉比普尔', 'Capital of the Maitraka kings of Valabhi', '伐腊毗迈特拉卡诸王之都'),
        ('place.junagadh', '21.522', '70.458', 'Q11864', 'Junagadh', '朱纳格特', 'Chudasama capital with the Uparkot fort below Girnar; seat of the Babi nawabs', '吉尔纳尔山下有上堡之朱达萨马都城；巴比纳瓦卜驻地'),
        ('place.bhuj', '23.25', '69.67', 'Q798382', 'Bhuj', '普杰', 'Capital of the Jadeja raos of Cutch from Khengarji I', '自肯加尔吉一世起库奇贾德贾诸王之都'),
        ('place.ahmedabad', '23.023', '72.571', 'Q1070', 'Ahmedabad', '艾哈迈达巴德', 'Founded by Ahmad Shah I (1411) as the capital of the Gujarat sultans', '艾哈迈德沙一世所建（1411年），古吉拉特苏丹之都')]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, modern_en=men, modern_zh=mzh, note_en=nen, note_zh=nzh, source=W,
               reason='coordinates and QID from the English Wikipedia API (S165)')
for pid_, en, zh, men, mzh, lat, lon, qid, nen, nzh in ([
        ('place.vanthali', 'Vamanasthali', '瓦马纳斯塔利', 'Vanthali', '万塔利', '21.478', '70.331', 'Q721294', 'Early Chudasama capital west of Junagadh', '朱纳格特以西之早期朱达萨马都城'),
        ('place.champaner', 'Champaner (Muhammadabad)', '钱帕内尔（穆罕默达巴德）', 'Champaner', '钱帕内尔', '22.486', '73.537', 'Q11913591', 'Taken by Mahmud Begada (1484) and made his capital Muhammadabad', '马哈茂德·贝加达所取（1484年），立为都城穆罕默达巴德')]
           + ([('place.jamnagar', 'Nawanagar', '纳瓦讷格尔', 'Jamnagar', '贾姆讷格尔', '22.47', '70.07', 'Q1154', 'Founded by Jam Rawal (1540) as the capital of the Jams', '贾姆·拉瓦尔所建（1540年），贾姆诸王之都')] if A6 else [])):
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='IND', source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, wikidata=qid)
if not A3:
    d.add_term('places', id='place.lakhiarviro', en='Lakhiarviro', zh='拉基亚尔维罗', modern_en='Lakhiarviro (near Nakhatrana)', modern_zh='拉基亚尔维罗（近纳卡特拉纳）', country='IND',
               source=W, note_en='Seat of the senior Jadeja branch in Kutch in the bardic genealogy (hand point)', note_zh='吟游谱系中库奇贾德贾长支之驻地（手定坐标）', lat='23.35', lon='69.26')
d.add_term('ethnic_groups', id='eth.gujarati', en='Gujarati', zh='古吉拉特（印度-雅利安）', parent='eth.indo_aryan', level='people', source=W,
           note_en='The Gujarati-speaking people of Gujarat, Saurashtra and Kutch', note_zh='古吉拉特、索拉什特拉与库奇之操古吉拉特语之民')
d.add_term('languages', id='lang.kutchi', en='Kutchi', zh='库奇语', parent='lang.indo_aryan', level='language', iso639_3='kfr', glottocode='kach1277', source=W,
           note_en='The Indo-Aryan language of Kutch, close to Sindhi', note_zh='库奇之印度-雅利安语，近信德语')

# ------------------------------------------------------------------ 1. names and polity fields
for pid, wiki, qid, f_en, f_zh, src in [
        (VAL, 'Kingdom of Valabhi', 'Q129254753', 'Guhasena' if A1 else 'Bhatarka', '古哈犀那' if A1 else '跋多罗迦', 'enwiki;majumdar_chron_guj;campbell_valabhi'),
        (CHU, 'Chudasama dynasty', 'Q25226947', 'Graharipu', '格拉哈里普', 'enwiki;chi3_gujarat'),
        (CUT, 'Cutch State', 'Q1720882', 'Khengarji I' if A3 else 'Lakho Jadani', '肯加尔吉一世' if A3 else '拉科·贾达尼', 'enwiki;eb1911_cutch'),
        (GUJ, 'Gujarat Sultanate', 'Q507796', 'Zafar Khan (Muzaffar Shah I)', '扎法尔汗（穆扎法尔沙一世）', 'enwiki;chi3_gujarat;eb1911_gujarat'),
        (MAL, 'Malwa Sultanate', 'Q937879', 'Dilawar Khan', '迪拉瓦尔汗', 'enwiki;campbell_valabhi;eb1911_malwa')]:
    d.set_polity(pid, enwiki=wiki, wikidata=qid, present_day_codes='IND', founder_en=f_en, founder_zh=f_zh, source=src)
d.set_polity(QAD, enwiki='Malwa Sultanate', present_day_codes='IND', founder_en='Mallu Khan (Qadir Shah)', founder_zh='马卢汗（卡迪尔沙）', source='enwiki;campbell_valabhi')
d.set_polity(BAZ, enwiki='Baz Bahadur', wikidata='Q544243', present_day_codes='IND', founder_en='Baz Bahadur', founder_zh='巴兹·巴哈杜尔', source='enwiki;campbell_valabhi')
for pid, ty, en, zh, s, e, nen, nzh in [
        (VAL, 'historiographic', 'Maitraka dynasty', '迈特拉卡王朝', '', '', 'The ruling house of Valabhi', '伐腊毗之统治家族'),
        (CHU, 'alternative', 'Kingdom of Junagadh', '朱纳格特王国', '', '', 'The kingdom of Sorath named after its capital', '以都城命名之索拉特王国'),
        (CUT, 'alternative', 'Kingdom of Kutch', '库奇王国', '', '', 'The Jadeja kingdom of Kutch before British rule', '英国统治前之贾德贾库奇王国'),
        (GUJ, 'historiographic', 'Muzaffarid dynasty', '穆扎法尔王朝', '', '', 'The dynasty of the Gujarat sultans', '古吉拉特苏丹之王朝'),
        (GUJ, 'alternative', 'Ahmedabad kingdom', '艾哈迈达巴德王国', '', '', 'The name in the Bombay Gazetteer (the Ahmedabad kings)', '《孟买地名志》之称（艾哈迈达巴德诸王）')]:
    d.add_name(pid, ty, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans of the legacy polities
def sspan(pid, s, e, src, en, zh, cert='probable', sp='', ep='exact', no=1):
    d.set_span(pid, no, start=s, end=e, certainty=cert, start_precision=sp, end_precision=ep, source=src,
               note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True)
# Kingdom of Valabhi
VT = TIER('A', 'the dated copper-plate grants of the Maitrakas (from Valabhi year 183, 502, to year 447, 766) and Hiuen Tsang\'s account of Valabhi (640).',
          '迈特拉卡诸王之纪年铜板施地文书（自伐腊毗纪元183年即502年至447年即766年）及玄奘对伐腊毗之记述（640年）。')
V1 = ('through Siladitya I Dharmaditya, whose kingdom stretched from Malwa to Kutch, the wars with Harsha of Kannauj, whose daughter Dhruvasena II married (Harsha\'s overlordship c. 641–647 not stored as a gap: Majumdar finds Valabhi independent in 640), Dharasena IV\'s imperial titles (649), the struggle with the Chalukyas over Lata, the Arab invasion from Sind under Siladitya V (c. 735) and the naval raid on Barada (758), to the second Arab expedition (c. 776), after which no Maitraka king is known (the last grant is of 766; enwiki: ended by 783). ',
      '经尸罗阿迭多一世（其国自摩腊婆至库奇），与曲女城戒日王之战——杜鲁婆犀那二世娶其女（约641—647年戒日王之宗主不作中断：马俊达尔认为伐腊毗640年时独立）——达罗犀那四世称帝号（649年），与遮娄其争罗吒，尸罗阿迭多五世时阿拉伯人自信德入侵（约735年）及海袭巴拉达（758年），至阿拉伯第二次远征（约776年）止，此后不见迈特拉卡君主（末件施地文书为766年；英文维基：至783年已亡）。')
if A1:
    sspan(VAL, 553, 776, 'enwiki;majumdar_chron_guj;campbell_valabhi',
          'the kingdom of the Maitraka dynasty with its capital at Valabhi in Saurashtra, counted from c. 553 (S165 D1 a; R1 a), when Guhasena ceased to style himself "meditating on the feet of the paramount lord" and took the sovereign title maharajadhiraja (enwiki: "Sovereignty: 553"; Majumdar: no reference to Gupta suzerainty after Guhasena, the Imperial Guptas being overthrown between 550 and 570; Dharasena II\'s title mahasamanta in 588–589 marks a brief acknowledgement of an unnamed overlord, not stored), '
          + V1[0] + 'Nominal start: c. 475 (Bhatarka, a Gupta senapati in Saurashtra, and his sons Dharasena I, Dronasimha, installed as maharaja by the paramount lord, Dhruvasena I and Dharapatta, feudatories under R1 a). ' + VT[0],
          '迈特拉卡王朝之王国，都索拉什特拉之伐腊毗，自约553年起计（S165 D1 a；R1 a），时古哈犀那不再自称“冥思至上主之足”而称至上王（英文维基：“主权：553年”；马俊达尔：古哈犀那之后不再提及笈多宗主，帝国笈多于550—570年间覆灭；达罗犀那二世588—589年称大藩臣，表示曾短暂承认一未具名之宗主，不另存），'
          + V1[1] + '名义起始：约475年（笈多驻索拉什特拉将军跋多罗迦及其子达罗犀那一世、由至上主册立为大王之德罗那僧诃、杜鲁婆犀那一世与达罗波吒，依R1 a为藩属）。' + VT[1], sp='circa', ep='circa')
else:
    sspan(VAL, 475, 776, 'enwiki;majumdar_chron_guj;campbell_valabhi',
          'the kingdom of the Maitraka dynasty with its capital at Valabhi in Saurashtra, counted from c. 475 (S165 D1 b), when Bhatarka, the Gupta senapati of Saurashtra, established himself as the independent ruler of the peninsula (enwiki), through his sons, Dronasimha\'s royal title (c. 500) and Guhasena\'s sovereign titles (c. 553), '
          + V1[0] + VT[0],
          '迈特拉卡王朝之王国，都索拉什特拉之伐腊毗，自约475年起计（S165 D1 b），时笈多驻索拉什特拉将军跋多罗迦自立为半岛之独立统治者（英文维基），经其诸子、德罗那僧诃称王（约500年）及古哈犀那称至上王（约553年），'
          + V1[1] + VT[1], sp='circa', ep='circa')
# Chudasama dynasty
CHT = TIER('A', 'the Chaulukya records of the wars with the kings of Saurashtra (Jayasimha Siddharaja\'s Dahod inscription of 1140, Hemachandra\'s Dvyashraya); the Chudasama inscriptions begin with Mandalika I (1294–1306).',
           '遮娄其记载与索拉什特拉诸王之战（阇耶僧诃·悉陀罗阇1140年之达霍德铭文、赫摩旃陀罗之《双所依》）；朱达萨马铭文始于曼达利卡一世（1294—1306年）。')
CHN = ('Traditional (nominal) start: c. 875 (Chudachandra, the founder in the bardic lists and in the Dhandhusar inscription of 1389). ', '传统（名义）起始：约875年（吟游王表与1389年丹杜萨尔铭文中之开国者朱达旃陀罗）。')
CH2 = ('the Chudasama kings of the inscriptions from Mandalika I, who fought the Khalji generals after the conquest of Gujarat (1299), through Khengara\'s war with the Tughluq governors and Muhammad bin Tughluq\'s capture of Girnar (1350, tribute), the kingdom\'s height as the strongest state of Saurashtra under the Gujarat sultans, to whom it paid irregular tribute (V2), and Mahmud Begada\'s three campaigns (1467–1470), to Mandalika III\'s surrender of Girnar on 4 December 1470 (CHI III; enwiki "Conquest of Junagadh"; the legacy end 1472 is the year of his conversion and Junagadh\'s renaming as Mustafabad); his descendants held Junagadh as jagirdars under a thanadar. ',
       '自曼达利卡一世起铭文所见之朱达萨马诸王——古吉拉特被征服（1299年）后其抗卡尔吉将领——经肯加拉与图格鲁克总督之战及穆罕默德·本·图格鲁克取吉尔纳尔（1350年，纳贡），王国于古吉拉特苏丹时为索拉什特拉最强之国并不定期纳贡（V2），马哈茂德·贝加达三度用兵（1467—1470年），至1470年12月4日曼达利卡三世献吉尔纳尔投降（《剑桥印度史》第三卷；英文维基“朱纳格特之征服”；原终年1472年为其改宗与朱纳格特更名穆斯塔法巴德之年）止；其后裔以札吉尔达尔身份领朱纳格特，受驻军官监管。')
if A2:
    sspan(CHU, 950, 1470, 'enwiki;chi3_gujarat',
          'the kingdom of the Chudasamas of Saurashtra at Vamanasthali and Junagadh, counted from c. 950, the time of Graharipu, the first king named outside the bardic lists (Hemachandra: he fought the Chaulukya Mularaja, 941–996), through Navaghana and Khengara, who fought Jayasimha Siddharaja, to Jayasimha\'s conquest of Junagadh (c. 1114: the Dahod inscription of 1140 boasts that he imprisoned the king of Saurashtra; Sajjana was made governor of Girnar). '
          + CHN[0] + CHT[0],
          '索拉什特拉朱达萨马之王国，都瓦马纳斯塔利与朱纳格特，自约950年起计，即格拉哈里普之时——吟游王表之外首位见于记载之君主（赫摩旃陀罗：其与遮娄其之穆拉罗阇（941—996年）交战）——经与阇耶僧诃·悉陀罗阇交战之纳瓦加纳与肯加拉，至阇耶僧诃征服朱纳格特（约1114年：1140年达霍德铭文夸称俘索拉什特拉之王；萨贾纳任吉尔纳尔总督）止。'
          + CHN[1] + CHT[1], cert='disputed', sp='circa', ep='circa')
    d.add_gap(CHU, last_year=1114, resume_year=1299, source='enwiki;chi3_gujarat', reason_en='dependency gap: Chaulukya and Vaghela overlordship after Jayasimha Siddharaja\'s conquest (S165 D2 a)')
    d.set_span(CHU, 2, start=1299, end=1470, start_precision='circa', end_precision='exact', certainty='probable', source='enwiki;chi3_gujarat',
               note_en='After a dependency gap (1114–1299: Chaulukya and Vaghela overlordship; Jayasimha Siddharaja\'s governor at Girnar, the Chudasama house holding its lands as feudatories in the bardic lists, and the Vaghela feudatory Jagatsimha seizing the kingdom of a king Mandalika at Vanthali in the 1230s), ' + CH2[0].rstrip(),
               note_zh='经依附中断（1114—1299年：遮娄其与婆吉罗宗主之下；阇耶僧诃·悉陀罗阇于吉尔纳尔设总督，吟游王表中朱达萨马家族以藩属领其地，婆吉罗藩臣贾加特僧诃于1230年代夺万塔利曼达利卡王之国）后，' + CH2[1])
else:
    sspan(CHU, 950, 1470, 'enwiki;chi3_gujarat',
          'the kingdom of the Chudasamas of Saurashtra at Vamanasthali and Junagadh, counted from c. 950, the time of Graharipu, the first king named outside the bardic lists (Hemachandra: he fought the Chaulukya Mularaja), through Navaghana and Khengara, Jayasimha Siddharaja\'s conquest of Junagadh (c. 1114) and the Chaulukya and Vaghela overlordship (S165 D2 b: not stored as a gap), and '
          + CH2[0] + CHN[0] + CHT[0],
          '索拉什特拉朱达萨马之王国，都瓦马纳斯塔利与朱纳格特，自约950年起计，即格拉哈里普之时（赫摩旃陀罗：其与遮娄其之穆拉罗阇交战），经纳瓦加纳与肯加拉、阇耶僧诃·悉陀罗阇征服朱纳格特（约1114年）及遮娄其与婆吉罗之宗主（S165 D2 b：不作中断），及'
          + CH2[1] + CHN[1] + CHT[1], cert='disputed', sp='circa', ep='exact')
# Cutch State
CTT = TIER('A', 'the Gujarat and Mughal chronicles (Mirat-i-Sikandari; Jahangir\'s memoirs on Rao Bharmal, 1617).', '古吉拉特与莫卧儿编年史（《西坎达尔镜鉴》；贾汉吉尔回忆录记拉奥·巴尔马尔，1617年）。')
CT1 = ('through Bharmalji I, who met Jahangir at Ahmedabad (1617) and paid no tribute, the usurpation of Pragmalji I (1698), the defeat of the Mughal viceroy\'s invasion (1719), Lakhpatji\'s rule and the Kutch kori coinage, the Kalhora invasions from Sind under Godji II (1762–1765), Rayadhan III\'s confinement by the council of twelve (1786) and the rule of Fateh Muhammad (to 1813), Husain Miyan and Bharmalji II, to the British: the defeat near Bhadreswar and the occupation of Anjar (December 1815), the treaty of 1816 and the deposition of Bharmalji II, when the Company raised his infant son Deshalji II to the throne under a regency headed by the British resident (1819; R7 a, T2/V1). ',
       '经与贾汉吉尔会于艾哈迈达巴德（1617年）且不纳贡之巴尔马尔吉一世，普拉格马尔吉一世篡位（1698年），击退莫卧儿总督入侵（1719年），拉克帕特吉之治与库奇科里币，戈德吉二世时卡尔霍拉自信德入侵（1762—1765年），拉亚丹三世为十二人议会所禁（1786年）及法塔赫·穆罕默德之治（至1813年），侯赛因·米扬与巴尔马尔吉二世，至英国：于巴德雷斯瓦尔附近战败、安贾尔被占（1815年12月），1816年条约及废黜巴尔马尔吉二世——公司立其幼子德沙尔吉二世，由英国驻扎官主持摄政（1819年；R7 a，T2/V1）——止。')
if A3:
    sspan(CUT, 1548, 1819, 'enwiki;eb1911_cutch',
          'the kingdom of the Jadeja raos of Kutch, counted from 1548 (S165 D3 a; v1.16), when Khengarji I, son of Hamirji of the senior branch, who had been given Morvi and an army by the Gujarat sultan (EB 1911: reinstated by the viceroy of Ahmedabad about 1540), drove out Jam Rawal and united eastern, central and western Kutch with his capital at Bhuj, '
          + CT1[0] + 'Traditional (nominal) start: c. 1147 (Lakho Jadani at Lakhiarviro, the first of the bardic genealogy of the Jadeja brotherhood). ' + CTT[0],
          '库奇贾德贾诸拉奥之王国，自1548年起计（S165 D3 a；v1.16），时长支哈米尔吉之子肯加尔吉一世——曾受古吉拉特苏丹授莫尔维及兵（《大英百科全书》1911年版：约1540年由艾哈迈达巴德总督复立）——逐贾姆·拉瓦尔，统一库奇东、中、西部，都普杰，'
          + CT1[1] + '传统（名义）起始：约1147年（拉基亚尔维罗之拉科·贾达尼，贾德贾宗族吟游谱系之首）。' + CTT[1], sp='exact', ep='exact')
else:
    sspan(CUT, 1147, 1819, 'enwiki;eb1911_cutch',
          'the kingdom of the Jadeja Samma chiefs of Kutch, counted from c. 1147 (S165 D3 b), when Lakho Jadani founded Lakhiarviro in eastern Kutch, through the division among the brotherhood (1215), the murder of Hamirji by Jam Rawal and Khengarji I\'s reunion of Kutch with Gujarati help (1548), '
          + CT1[0] + CTT[0],
          '库奇贾德贾萨马首领之王国，自约1147年起计（S165 D3 b），时拉科·贾达尼于库奇东部建拉基亚尔维罗，经宗族分立（1215年）、贾姆·拉瓦尔弑哈米尔吉及肯加尔吉一世借古吉拉特之助重新统一库奇（1548年），'
          + CT1[1] + CTT[1], cert='disputed', sp='circa', ep='exact')
# Gujarat Sultanate
GJT = TIER('A', 'the coins of Muzaffar Shah I (from 1407) and the contemporary Persian histories used in the Mirat-i-Sikandari.', '穆扎法尔沙一世之钱币（1407年起）及《西坎达尔镜鉴》所据之同时代波斯史书。')
GJ1 = ('through the capital at Ahmedabad (1411), the wars of Ahmad Shah I with Malwa, Khandesh and the Bahmanis, Mahmud Begada\'s conquests of Junagadh (1470), Champaner (1484) and the coast, the war with the Portuguese (Diu, 1509 and 1538), Bahadur Shah\'s conquest of Malwa (1531) and siege of Chittor (1535), Humayun\'s occupation of the mainland (1535–1536, not a gap: Bahadur held Diu and Saurashtra), Bahadur\'s death at the hands of the Portuguese (1537) and the regency of the nobles under Mahmud Shah III, Ahmad Shah III and Muzaffar Shah III, to Akbar\'s conquest (1572–1573), when Muzaffar III was taken to Agra. Muzaffar III\'s escape and four months at Ahmedabad (September 1583–January 1584) are not stored as a span. ',
       '经迁都艾哈迈达巴德（1411年），艾哈迈德沙一世与摩腊婆、坎德什及巴赫曼尼之战，马哈茂德·贝加达征服朱纳格特（1470年）、钱帕内尔（1484年）与沿海，与葡萄牙之战（第乌，1509与1538年），巴哈杜尔沙征服摩腊婆（1531年）并围奇托尔（1535年），胡马雍占领本土（1535—1536年，不作中断：巴哈杜尔据第乌与索拉什特拉），巴哈杜尔为葡萄牙人所杀（1537年）及马哈茂德沙三世、艾哈迈德沙三世与穆扎法尔沙三世时诸贵族摄政，至阿克巴征服（1572—1573年）、穆扎法尔三世被押往阿格拉止。穆扎法尔三世出逃并据艾哈迈达巴德四个月（1583年9月—1584年1月）不另立时段。')
if A4:
    sspan(GUJ, 1396, 1573, 'enwiki;chi3_gujarat;eb1911_gujarat',
          'the sultanate of Gujarat founded by Zafar Khan, the Tughluq governor from 1391, counted from 1396 (S165 D4 a), when he ceased to obey the rival kings of Delhi and ruled Gujarat as an independent prince (CHI III: the kingdom established in 1396; EB 1911: the dynasty ruled from 1396), through his son Tatar Khan\'s proclamation as Muhammad Shah (1403–1404), his own assumption of the royal title and coinage as Muzaffar Shah I (1407) and his invasion of Malwa (1407), '
          + GJ1[0] + GJT[0],
          '图格鲁克总督（1391年起）扎法尔汗所建之古吉拉特苏丹国，自1396年起计（S165 D4 a），时其不再奉德里诸敌对君主之命，以独立君主统治古吉拉特（《剑桥印度史》第三卷：王国建于1396年；《大英百科全书》1911年版：王朝统治始于1396年），经其子塔塔尔汗称穆罕默德沙（1403—1404年）、其本人称王并铸币为穆扎法尔沙一世（1407年）及入侵摩腊婆（1407年），'
          + GJ1[1] + GJT[1], sp='exact', ep='exact')
else:
    sspan(GUJ, 1407, 1573, 'enwiki;chi3_gujarat;eb1911_gujarat',
          'the sultanate of Gujarat, counted from 1407 (S165 D4 b), when Zafar Khan, the Tughluq governor from 1391, took the insignia of royalty and issued coins as Sultan Muzaffar Shah I, '
          + GJ1[0] + 'Nominal start: 1396 (Zafar Khan\'s independence from Delhi, CHI III). ' + GJT[0],
          '古吉拉特苏丹国，自1407年起计（S165 D4 b），时图格鲁克总督（1391年起）扎法尔汗用王者仪仗并以苏丹穆扎法尔沙一世之名铸币，'
          + GJ1[1] + '名义起始：1396年（扎法尔汗脱离德里独立，《剑桥印度史》第三卷）。' + GJT[1], sp='exact', ep='exact')
# Malwa Sultanate (start kept: Dilawar Khan acknowledged Mahmud Tughluq, a refugee at Dhar, until 1401)
MLT = TIER('A', 'the coins of Hoshang Shah and the dated buildings and manuscripts of Mandu (Jama Masjid; the Kalpa Sutra of 1439).', '霍尚沙之钱币及曼杜之纪年建筑与写本（贾玛清真寺；1439年之《劫波经》）。')
sspan(MAL, 1401, 1531, 'enwiki;campbell_valabhi;eb1911_malwa',
      'the sultanate of Malwa founded by Dilawar Khan Ghuri, the Tughluq governor, counted from 1401, when he assumed royal state after the departure of Sultan Mahmud Tughluq, whom he had received at Dhar as his sovereign (1398–1401; enwiki: he had ceased to send tribute after 1392), through Hoshang Shah and the capital at Mandu, his capture by Muzaffar Shah of Gujarat (1407) and restoration (1408; under a year, not a gap), the Khalji house of Mahmud Shah I (1436, from inside the state: v1.11), the wars with Mewar, Gujarat and the Bahmanis, Ghiyas-ud-Din and Nasir-ud-Din, the civil war of Mahmud Shah II\'s accession, the Rajput regime of Medini Rai and Rana Sanga\'s capture and release of Mahmud (1519), to Bahadur Shah of Gujarat\'s capture of Mandu (25 May 1531). '
      + MLT[0],
      '图格鲁克总督迪拉瓦尔汗·古里所建之摩腊婆苏丹国，自1401年起计，时其于奉为君主、避难达尔之苏丹马哈茂德·图格鲁克离去（1398—1401年）后称王（英文维基：其1392年后已不纳贡），经霍尚沙与都曼杜，其为古吉拉特之穆扎法尔沙所俘（1407年）及复位（1408年；不足一年，不作中断），马哈茂德沙一世之卡尔吉家族（1436年，自国内易代：v1.11），与梅瓦尔、古吉拉特及巴赫曼尼之战，吉亚斯丁与纳西尔丁，马哈茂德沙二世即位之内战，梅迪尼·赖之拉杰普特政权及拉纳·桑加俘而释马哈茂德（1519年），至古吉拉特之巴哈杜尔沙取曼杜（1531年5月25日）止。'
      + MLT[1], sp='exact', ep='exact')
sspan(QAD, 1537, 1542, 'enwiki;campbell_valabhi',
      'the kingdom of Mallu Khan, an officer of the Khalji sultans, who made himself sultan of Malwa as Qadir Shah after Bahadur Shah of Gujarat\'s death and the withdrawal of Humayun\'s garrisons (1537; Campbell: held Mandu from about 1536), with Mandu, Ujjain and Sarangpur, to Sher Shah Suri\'s conquest (1542), when he fled to Gujarat. Short polity: one phase. '
      + TIER('A', 'the Tarikh-i Sher Shahi and the Akbarnama on his submission to Sher Shah.', '《舍尔沙史》与《阿克巴本纪》记其降舍尔沙。')[0],
      '卡尔吉诸苏丹之将领马卢汗之王国，其于古吉拉特之巴哈杜尔沙卒、胡马雍驻军撤离后自立为摩腊婆苏丹，号卡迪尔沙（1537年；坎贝尔：约1536年起据曼杜），据曼杜、乌贾因与萨朗布尔，至舍尔沙·苏尔征服（1542年）、其逃往古吉拉特止。短命政权：单一阶段。'
      + TIER('A', '', '《舍尔沙史》与《阿克巴本纪》记其降舍尔沙。')[1], sp='exact', ep='exact')
sspan(BAZ, 1555, 1562, 'enwiki;campbell_valabhi;eb1911_malwa',
      'the sultanate of Baz Bahadur, son of Shujaat Khan, the Sur governor of Malwa who had made himself independent after Islam Shah\'s death (Campbell: 1554), counted from Baz Bahadur\'s coronation (1555), with the capital at Mandu, through his defeat at Sarangpur by Adham Khan (29 March 1561) and recovery of the kingdom with the help of Khandesh and Berar (1561; under a year, not a gap), to the second Mughal army under Abdullah Khan (1562), when Malwa became a Mughal subah; he submitted to Akbar in 1570. '
      + TIER('A', 'the Akbarnama and the Mughal records of the conquest of Malwa (1561–1562).', '《阿克巴本纪》与莫卧儿征服摩腊婆之记载（1561—1562年）。')[0],
      '巴兹·巴哈杜尔之苏丹国——其父舒贾特汗为苏尔王朝之摩腊婆总督，伊斯兰沙卒后自立（坎贝尔：1554年）——自巴兹·巴哈杜尔加冕（1555年）起计，都曼杜，经其于萨朗布尔为阿德姆汗所败（1561年3月29日）及借坎德什与贝拉尔之助复国（1561年；不足一年，不作中断），至阿卜杜拉汗所率莫卧儿第二路军（1562年）、摩腊婆成为莫卧儿之一省止；其于1570年降阿克巴。'
      + TIER('A', '', '《阿克巴本纪》与莫卧儿征服摩腊婆之记载（1561—1562年）。')[1], sp='exact', ep='exact')

# ------------------------------------------------------------------ 3. adds
ADDS = {}
def ADD(key, en, zh, cc, src, wiki, qid, founder, spans, phases, tier='A', reason='added'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=spans, phases=phases, ratings={}, source=src, reason_en='S3-G04-B12a (S165): ' + reason)
    ADDS[key] = pid
    return pid
def SP(s, e, src, en, zh, cert='probable', sp='', ep='', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
SAI = NAW = JUN = None
if not A5:
    ST = TIER('A', 'the Navsari plates of 739 (the Saindhava among the kings struck by the Arabs) and the six Ghumli grants (G. E. 513–596).', '739年之瑙萨里铜板（列入遭阿拉伯人打击之诸王）及古姆利六件施地文书（笈多纪元513—596年）。')
    SAI = ADD('SAI', 'Saindhava dynasty', '辛达瓦王朝', 'IND', 'enwiki;altekar_ei26_saindhava', 'Saindhava', 'Q29877232', ('Agguka I', '阿古卡一世'),
              [SP(776, 920, 'enwiki;altekar_ei26_saindhava',
                  'the kingdom of the Saindhavas (Jayadrathas) of western Saurashtra with their capital at Bhutambilika (Ghumli), counted from c. 776 (S165 D5 b; R1 a), when, the Maitrakas gone, Agguka I claimed a victory over the Arab fleet at Barada and took the title "master of the western sea", through the regency and usurpation of Jaika I (c. 830) and the branches of the house, to Jaika II, the last known king (grant of 915). Nominal start: c. 735 (Pushyadeva, ally of the Maitrakas). '
                  + ST[0],
                  '西索拉什特拉辛达瓦（阇耶陀罗陀）之王国，都布塔姆比利卡（古姆利），自约776年起计（S165 D5 b；R1 a），时迈特拉卡已亡，阿古卡一世宣称于巴拉达击败阿拉伯舰队，号“西海之主”，经贾伊卡一世摄政与篡位（约830年）及家族诸支，至末代已知君主贾伊卡二世（915年施地文书）止。名义起始：约735年（迈特拉卡之盟友普希亚提婆）。'
                  + ST[1], cert='disputed', sp='circa', ep='circa')],
              [P(776, 830, 'Agguka I to Agguka II', '阿古卡一世至阿古卡二世', 'From Agguka I\'s victory over the Arab fleet (c. 776): the naval power of the Barda coast, Ranaka I and Krishnaraja II, until Jaika I took the throne from his nephew Agguka II (c. 830).',
                 '自阿古卡一世击败阿拉伯舰队（约776年）起：巴尔达海岸之海上力量，拉纳卡一世与克里希纳罗阇二世，至贾伊卡一世夺其侄阿古卡二世之位（约830年）止。'),
               P(830, 920, 'Jaika I to Jaika II', '贾伊卡一世至贾伊卡二世', 'From Jaika I\'s seizure of the throne (c. 830): the grants to Brahmins of Somnath and Bhinmal, the divided branches under Agguka III and Ranaka II, until Jaika II, the last known king (c. 920).',
                 '自贾伊卡一世夺位（约830年）起：施予索姆纳特与比恩马尔婆罗门，阿古卡三世与拉纳卡二世时家族分支，至末代已知君主贾伊卡二世（约920年）止。')],
              reason='added (S151 C081, S165 D5 b)')
if A6:
    NT = TIER('A', 'the Mughal chronicles of the battle of Bhuchar Mori (1591) and the Mirat-i-Ahmadi.', '莫卧儿编年史所记布查尔莫里之战（1591年）及《艾哈迈德镜鉴》。')
    NAW = ADD('NAW', 'Nawanagar State', '纳瓦讷格尔土邦', 'IND', 'enwiki;eb1911_kathiawar_states', 'Nawanagar State', 'Q1545942', ('Jam Rawal', '贾姆·拉瓦尔'),
              [SP(1540, 1664, 'enwiki;eb1911_kathiawar_states',
                  'the kingdom of the Jadeja Jams of Halar in Kathiawar, counted from 1540, when Jam Rawal, driven from Kutch by Khengarji I, conquered Halar from the Jethwas and others and founded Nawanagar (EB 1911), through Jam Sataji, who sheltered Muzaffar Shah III of Gujarat and led the Kathiawar forces against the Mughals at Bhuchar Mori (1591), the Mughal peshkash under Shah Jahan (tribute: V2; no mansab recorded, so R2 a does not apply), to the Mughal occupation of 1664, when Aurangzeb\'s governor expelled the usurper Raisinhji and renamed the town Islamnagar. F3 (R3 a): the Jams ruled all Halar, well beyond the land of a single taluka, and held the Jadeja junior houses (Dhrol, Rajkot, Gondal) as bhayat. '
                  + NT[0],
                  '卡提阿瓦哈拉尔地区贾德贾贾姆诸王之王国，自1540年起计，时贾姆·拉瓦尔为肯加尔吉一世逐出库奇，自杰特瓦等族手中征服哈拉尔并建纳瓦讷格尔（《大英百科全书》1911年版），经庇护古吉拉特之穆扎法尔沙三世并率卡提阿瓦诸军于布查尔莫里抗莫卧儿（1591年）之贾姆·萨塔吉，沙贾汗时向莫卧儿纳贡（纳贡：V2；未见授曼萨布，故不适用R2 a），至1664年莫卧儿占领——奥朗则布之总督逐篡位者赖辛吉并改城名为伊斯兰纳格尔——止。F3（R3 a）：贾姆诸王统治整个哈拉尔，远超单一塔卢卡之地，并以贾德贾诸幼支（德罗尔、拉杰果德、贡达尔）为宗亲属家。'
                  + NT[1], cert='disputed', sp='exact', ep='exact'),
               SP(1673, 1807, 'enwiki;eb1911_kathiawar_states',
                  'After a gap (1664–1673: Mughal occupation of Nawanagar as Islamnagar), Tamachi, son of Raisinhji, was restored to the throne of his house (investiture: a prince of the house), through the wars with Kutch, Junagadh and the Gaekwad\'s mulkgiri tribute expeditions (V2), the rule of the minister Meraman Khawas under Jasaji, to the Walker Settlement (1807), when the Company guaranteed the Kathiawar chiefs and fixed their tribute (R3 a: the I2 end); Nawanagar came under British protection on 22 February 1812.',
                  '经中断（1664—1673年：莫卧儿占领纳瓦讷格尔并称伊斯兰纳格尔）后，赖辛吉之子塔马吉复登家族之位（册封：本家王子），经与库奇、朱纳格特之战及盖克瓦德之征贡远征（V2），贾萨吉时大臣梅拉曼·卡瓦斯掌权，至沃克协议（1807年）——公司担保卡提阿瓦诸首领并定其贡额（R3 a：I2终点）——止；纳瓦讷格尔于1812年2月22日受英国保护。',
                  cert='disputed', sp='exact', ep='exact', tag=False)],
              [P(1540, 1591, 'Jam Rawal to Bhuchar Mori', '贾姆·拉瓦尔至布查尔莫里', 'From Jam Rawal\'s conquest of Halar and foundation of Nawanagar (1540): the wars with Kutch and the Jethwas, Jam Vibhaji and Jam Sataji, until the defeat by the Mughals at Bhuchar Mori (1591).',
                 '自贾姆·拉瓦尔征服哈拉尔并建纳瓦讷格尔（1540年）起：与库奇及杰特瓦之战，贾姆·维巴吉与贾姆·萨塔吉，至布查尔莫里败于莫卧儿（1591年）止。'),
               P(1591, 1664, 'Mughal tributaries', '莫卧儿纳贡者', 'From the battle of Bhuchar Mori (1591): Jam Sataji\'s submission and the Mughal peshkash, Jasaji, Lakhaji and Ranmalji, until the Mughal occupation (1664).',
                 '自布查尔莫里之战（1591年）起：贾姆·萨塔吉归顺并向莫卧儿纳贡，贾萨吉、拉卡吉与兰马尔吉，至莫卧儿占领（1664年）止。'),
               P(1673, 1743, 'Tamachi to Tamachi Raisinhji', '塔马吉至塔马吉·赖辛吉', 'From Tamachi\'s restoration (1673): the renewed Mughal occupations and the end of Mughal power in Kathiawar, until the accession of Lakhaji (1743).',
                 '自塔马吉复位（1673年）起：莫卧儿再度占领及其在卡提阿瓦势力之终结，至拉卡吉即位（1743年）止。'),
               P(1743, 1807, 'Lakhaji and Jasaji', '拉卡吉与贾萨吉', 'From the accession of Lakhaji (1743): the Gaekwad and Peshwa tribute expeditions, the wars with Kutch and the ministry of Meraman Khawas, until the Walker Settlement (1807).',
                 '自拉卡吉即位（1743年）起：盖克瓦德与佩什瓦之征贡远征，与库奇之战及梅拉曼·卡瓦斯掌政，至沃克协议（1807年）止。')],
              reason='added (S151 C178, S165 D6 a)')
JT = TIER('A', 'the Mirat-i-Ahmadi (completed 1761) on the Babi faujdars of Sorath and the Peshwa and Gaekwad records of the Kathiawar tribute.', '《艾哈迈德镜鉴》（1761年成书）记索拉特巴比驻军官，及佩什瓦与盖克瓦德征收卡提阿瓦贡赋之记载。')
J1 = ('through the Koli rising of Mansa Khant, the tribute (zortalbi) Junagadh collected from many Sorath chiefs (EB 1911), Mahabat Khan I, his deposition by Muzaffar Khan (1760–1762) and restoration, the Maratha tribute (V2) and the ministry of Amarji under Hamid Khan I, to the Walker Settlement (1807), when the nawab entered into engagements with the British (EB 1911; R3 a: the I2 end). F3 (R3 a): Junagadh held the Sorath talukas as tributaries for the whole period. ',
      '经曼萨·坎特之科利起事，朱纳格特向索拉特诸首领征收贡赋（《大英百科全书》1911年版），马哈巴特汗一世，其为穆扎法尔汗所废（1760—1762年）及复位，向马拉塔纳贡（V2）及哈米德汗一世时大臣阿马尔吉主政，至沃克协议（1807年）——纳瓦卜与英国订约（《大英百科全书》1911年版；R3 a：I2终点）——止。F3（R3 a）：朱纳格特全期以索拉特诸塔卢卡为纳贡者。')
JUN = ADD('JUN', 'Junagadh State', '朱纳格特土邦', 'IND', 'enwiki;eb1911_kathiawar_states', 'Junagadh State', 'Q14491604', ('Sher Khan Babi (Bahadur Khan I)', '舍尔汗·巴比（巴哈杜尔汗一世）'),
          [SP(JUN_S, 1807, 'enwiki;eb1911_kathiawar_states',
              ('the state of the Babi nawabs of Junagadh in Sorath, counted from 1748 (S165 D7 a), when Sher Khan Babi, the Mughal deputy faujdar of Sorath since 1730, declared himself independent nawab as Bahadur Khan I as Mughal authority in Gujarat collapsed, ' if A7 else
               'the state of the Babi nawabs of Junagadh in Sorath, counted from 1730 (S165 D7 b; enwiki), when Sher Khan Babi took charge of Junagadh as the Mughal deputy faujdar and began to rule it on his own account, his declaration as nawab (1748), ')
              + J1[0] + ('Nominal start: 1730 (Sher Khan Babi made deputy faujdar of Sorath). ' if A7 else '') + JT[0],
              ('朱纳格特巴比纳瓦卜之国，在索拉特，自1748年起计（S165 D7 a），时1730年以来任莫卧儿索拉特副驻军官之舍尔汗·巴比乘莫卧儿在古吉拉特之权力崩溃，自立为纳瓦卜，号巴哈杜尔汗一世，' if A7 else
               '朱纳格特巴比纳瓦卜之国，在索拉特，自1730年起计（S165 D7 b；英文维基），时舍尔汗·巴比以莫卧儿副驻军官主朱纳格特并自主统治，经其称纳瓦卜（1748年），')
              + J1[1] + ('名义起始：1730年（舍尔汗·巴比任索拉特副驻军官）。' if A7 else '') + JT[1], cert='disputed', sp='exact', ep='exact')],
          [P(JUN_S, 1758, 'Bahadur Khan I', '巴哈杜尔汗一世', ('From Sher Khan Babi\'s declaration as nawab (1748): ' if A7 else 'From Sher Khan Babi\'s charge of Junagadh (1730): ') + 'the conquest of Sorath and the Koli rising at Uparkot, until his death (1758).',
             ('自舍尔汗·巴比称纳瓦卜（1748年）起：' if A7 else '自舍尔汗·巴比主朱纳格特（1730年）起：') + '征服索拉特及上堡之科利起事，至其卒（1758年）止。'),
           P(1758, 1807, 'Mahabat Khan I and Hamid Khan I', '马哈巴特汗一世与哈米德汗一世', 'From the accession of Mahabat Khan I (1758): the Maratha tribute, the usurpation of Muzaffar Khan (1760–1762) and the ministry of Amarji, until the Walker Settlement (1807).',
             '自马哈巴特汗一世即位（1758年）起：向马拉塔纳贡，穆扎法尔汗篡位（1760—1762年）及阿马尔吉主政，至沃克协议（1807年）止。')],
          reason='added (S151 C178, S165 D7)')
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
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
T_STD = g('C', 'Standard arms, forts and stepwells of western India.', '西印度通行之兵器、城堡与阶梯井。')
T_GUN = g('B', 'Gunpowder artillery, a war fleet and great forts.', '火药火炮、战舰与大型城堡。')
AGR = g('C', 'Agrarian revenue with local markets and some coastal trade.', '农业税收，兼地方市场与部分沿海贸易。')
KG = g('C', 'Kings ruling through kin, chiefs and military followers.', '国王依靠亲族、首领与军事扈从统治。')
SC = g('C', 'Ordinary for the time: recurrent famine, rigid strata.', '同时代一般水平：时有饥荒，阶层固化。')
POPN = ('Population: estimate from an assumed density over the stored area (order of magnitude; disputed).', '人口：按所存面积与假定密度估计（数量级；有争议）。')
def J(a, y, nen, nzh, p, pn=POPN):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + pn[0], '面积：' + nzh + '（推算；数量级）。' + pn[1])
def JG(a, y, cname, yrs, p, xen='', xzh=''):
    return (a, y, 'gis', 'cliopatria', 'disputed', p, y, 'estimate', W, 'disputed',
            f'Area: Cliopatria ({cname}) polygon {yrs} CE, {a} thousand km².' + (' ' + xen if xen else '') + ' ' + POPN[0],
            f'面积：Cliopatria（{cname}）{yrs}年多边形，{a}千平方公里。' + xzh + POPN[1])
SPEC = {}
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)
SHORT = ('Short phase: ', '短阶段：')

# --- Kingdom of Valabhi (Cliopatria "Maitraka Dynasty", snapshots 476–731)
MG = 'Maitraka Dynasty'
VS = []
if not A1:
    VS.append(X3(475, 553, 'Senapatis and early maharajas', '将军与早期大王', 'From Bhatarka\'s rule at Valabhi (c. 475): the senapatis Bhatarka and Dharasena I, Dronasimha\'s royal title, the Jain council under Dhruvasena I and Dharapatta, until Guhasena\'s sovereign titles (c. 553).',
                 '自跋多罗迦据伐腊毗（约475年）起：将军跋多罗迦与达罗犀那一世，德罗那僧诃称王，杜鲁婆犀那一世时之耆那结集与达罗波吒，至古哈犀那称至上王（约553年）止。',
                 JG(144.789, 500, MG, '476–533', 2.9),
                 CC(AGR, g('C', 'Held Saurashtra; fought the Guptas c. 510.', '据索拉什特拉；约510年与笈多交战。'), g('B', 'The Jain council at Valabhi; Buddhist monasteries.', '伐腊毗耆那结集；佛教寺院。'), T_STD,
                    g('C', 'Military governors becoming hereditary kings.', '军事总督渐成世袭国王。'), SC)))
VS += [
    X3(553, 615, 'Guhasena to Siladitya I', '古哈犀那至尸罗阿迭多一世', ('From Guhasena\'s sovereign titles (c. 553): ' if A1 else 'From Guhasena\'s accession (c. 553): ') + 'Dharasena II, the Buddhist scholar Sthiramati and the reign of Siladitya I Dharmaditya, whose kingdom stretched from Malwa to Kutch, until his death (c. 615).',
       ('自古哈犀那称至上王（约553年）起：' if A1 else '自古哈犀那即位（约553年）起：') + '达罗犀那二世，佛教学者安慧，尸罗阿迭多一世（法日）之治，其国自摩腊婆至库奇，至其卒（约615年）止。',
       JG(149.998, 590, MG, '555–611', 3.2),
       CC(g('B', 'Coastal trade through Valabhi and its port.', '经伐腊毗及其港口之沿海贸易。'), g('C', 'Repelled Kannauj; brief subordination under Dharasena II.', '击退曲女城；达罗犀那二世时短暂臣属。'),
          g('A', 'Valabhi a seat of Buddhist learning (Sthiramati, Gunamati), compared with Nalanda.', '伐腊毗为佛学重镇（安慧、德慧），可比那烂陀。'), T_STD,
          g('B', 'Grants issued through a chancery of ministers and officials.', '施地文书经大臣与官吏之文书机构颁发。'), SC)),
    X3(615, 658, 'Kharagraha I to Kharagraha II', '迦罗揭罗诃一世至迦罗揭罗诃二世', 'From the accession of Kharagraha I (c. 615): the wars with Harsha, the marriage of Dhruvasena II to his daughter, Dharasena IV\'s imperial titles and the struggle with the Chalukyas for Lata, until the accession of Siladitya II (c. 658).',
       '自迦罗揭罗诃一世即位（约615年）起：与戒日王之战，杜鲁婆犀那二世娶其女，达罗犀那四世称帝号及与遮娄其争罗吒，至尸罗阿迭多二世即位（约658年）止。',
       JG(150.557, 640, MG, '612–646', 3.3),
       CC(g('B', 'Prosperous ports; Hiuen Tsang counts great wealth.', '港口富庶；玄奘称其殷富。'), g('B', 'Held Ujjain and Kheda; took Lata (Bharuch).', '据乌贾因与凯达；取罗吒（巴鲁奇）。'),
          g('A', 'Bhatti\'s grammatical poem and the Valabhi schools.', '跋底之文法诗及伐腊毗诸学。'), T_STD, g('B', 'Imperial titles and a chancery of grants.', '帝号与施地文书机构。'), SC)),
    X3(658, 740, 'Siladitya II to Siladitya IV', '尸罗阿迭多二世至尸罗阿迭多四世', 'From the accession of Siladitya II (c. 658): the recovery of Lata, the repulse of an Arab raid on Ghogha (677) and the loss of Kheda to the Chalukyas, until the accession of Siladitya V (c. 740).',
       '自尸罗阿迭多二世即位（约658年）起：收复罗吒，击退阿拉伯人袭戈加（677年）及失凯达于遮娄其，至尸罗阿迭多五世即位（约740年）止。',
       JG(303.531, 700, MG, '656–723', 5.6, 'The polygon includes the Lata and Malwa districts claimed in this period (disputed).', '多边形包括此期所称之罗吒与摩腊婆诸区（有争议）。'),
       CC(g('B', 'Maritime trade; I-Tsing found Valabhi a great centre.', '海上贸易；义净称伐腊毗为大都会。'), g('B', 'Defended the coast against Arab raids.', '抵御阿拉伯人沿海袭击。'), g('A', 'I-Tsing compares its learning with Nalanda.', '义净以其学术比那烂陀。'), T_STD,
          g('B', 'Hereditary kingship with a chancery of grants.', '世袭王权与施地文书机构。'), SC)),
    X3(740, 776, 'Siladitya V and Siladitya VI', '尸罗阿迭多五世与六世', 'From the accession of Siladitya V (c. 740): the Arab invasion from Sind, the loss of Malwa, the naval raid on Barada (758) and the expedition to Anandapura, until the second Arab expedition (c. 776).',
       '自尸罗阿迭多五世即位（约740年）起：阿拉伯人自信德入侵，失摩腊婆，海袭巴拉达（758年）及远征阿难陀补罗，至阿拉伯第二次远征（约776年）止。',
       J(110, 750, 'Saurashtra and parts of mainland Gujarat after the loss of Malwa', '失摩腊婆后之索拉什特拉与古吉拉特本土之一部', 2.4),
       CC(AGR, g('C', 'Arab invasions; recovered Kheda but lost Malwa.', '阿拉伯入侵；复得凯达而失摩腊婆。'), g('B', 'Valabhi still a seat of learning.', '伐腊毗仍为学术之地。'), T_STD, KG,
          g('C', 'War and invasion on the coast.', '沿海战乱与入侵。')))]
SPEC[VAL] = VS
# --- Chudasama dynasty (no Cliopatria polygon)
CS = [
    X3(950, 1067, 'Graharipu and the early kings', '格拉哈里普与早期诸王', 'From the time of Graharipu at Vamanasthali (c. 950): the war with the Chaulukya Mularaja over the pilgrims to Somnath, and the kings of the bardic lists, until the accession of Navaghana (c. 1067).',
       '自格拉哈里普据瓦马纳斯塔利（约950年）起：与遮娄其穆拉罗阇因索姆纳特朝圣者而战，及吟游王表诸王，至纳瓦加纳即位（约1067年）止。',
       J(18, 980, 'southern Saurashtra (Sorath) around Vanthali and Junagadh', '万塔利与朱纳格特周围之南索拉什特拉（索拉特）', 0.52),
       CC(le('C', 'pilgrim routes to Somnath.', '通往索姆纳特之朝圣路。'), le('C', 'fought Mularaja; defeated.', '与穆拉罗阇交战；败北。'), le('C', 'little is recorded.', '记载甚少。'), le('C', 'standard arms.', '通行兵器。'), le('C', 'a chiefly kingdom.', '首领制王国。'), le('C', 'little is recorded.', '记载甚少。'))),
    X3(1067, 1114, 'Navaghana and Khengara', '纳瓦加纳与肯加拉', 'From the accession of Navaghana (c. 1067), who moved the capital to Junagadh: the Uparkot fort and its stepwells, the wars with Jayasimha Siddharaja, until his conquest of Junagadh (c. 1114).',
       '自迁都朱纳格特之纳瓦加纳即位（约1067年）起：上堡及其阶梯井，与阇耶僧诃·悉陀罗阇之战，至其征服朱纳格特（约1114年）止。',
       J(22, 1080, 'Sorath with the Uparkot of Junagadh', '索拉特及朱纳格特上堡', 0.62),
       CC(le('C', 'the Girnar pilgrimage and coastal trade.', '吉尔纳尔朝圣与沿海贸易。'), g('C', 'Resisted the Chaulukyas, then conquered (c. 1114).', '抗遮娄其，后被征服（约1114年）。'), le('C', 'the stepwells of Uparkot.', '上堡阶梯井。'), T_STD, KG, le('C', 'little is recorded.', '记载甚少。')))]
if not A2:
    CS.append(X3(1114, 1299, 'Chaulukya and Vaghela overlordship', '遮娄其与婆吉罗宗主时期', 'Long phase: the house held Sorath under the Chaulukya and Vaghela kings from Jayasimha Siddharaja\'s conquest (c. 1114), losing Vanthali to the Vaghela feudatory Jagatsimha (1230s), until the Khalji conquest of Gujarat (1299).',
                 '长阶段：自阇耶僧诃·悉陀罗阇征服（约1114年）起，本家在遮娄其与婆吉罗诸王之下领索拉特，1230年代失万塔利于婆吉罗藩臣贾加特僧诃，至卡尔吉征服古吉拉特（1299年）止。',
                 J(15, 1200, 'parts of Sorath under Chaulukya overlordship', '遮娄其宗主下索拉特之一部', 0.45),
                 CC(le('C', 'tributary lands in Sorath.', '索拉特之纳贡地。'), g('D', 'Subject to the Chaulukyas; lost Vanthali.', '臣属遮娄其；失万塔利。'), le('C', 'little is recorded.', '记载甚少。'), T_STD, le('D', 'a feudatory house.', '藩属家族。'), le('C', 'little is recorded.', '记载甚少。'))))
CS += [
    X3(1299, 1351, 'Mandalika I to Khengara', '曼达利卡一世至肯加拉', 'From the Khalji conquest of Gujarat (1299): Mandalika I\'s fight with the Khalji generals, Mahipala I and Khengara, who repaired Somnath and drove out a Delhi governor, until Muhammad bin Tughluq took Girnar and Jayasimha I acceded (1350–1351).',
       '自卡尔吉征服古吉拉特（1299年）起：曼达利卡一世抗卡尔吉将领，摩希波罗一世与修复索姆纳特、逐德里总督之肯加拉，至穆罕默德·本·图格鲁克取吉尔纳尔、阇耶僧诃一世即位（1350—1351年）止。',
       J(24, 1330, 'Sorath with Junagadh, Vanthali and the coast to Diu', '索拉特，并朱纳格特、万塔利与至第乌之海岸', 0.7),
       CC(AGR, g('C', 'Resisted the Khalji and Tughluq governors; Girnar taken (1350).', '抗卡尔吉与图格鲁克总督；吉尔纳尔失守（1350年）。'), g('C', 'Restored the Somnath temple; Jain shrines on Girnar.', '修复索姆纳特神庙；吉尔纳尔耆那圣所。'), T_STD, KG, SC)),
    X3(1351, 1416, 'Jayasimha I to Meliga', '阇耶僧诃一世至梅利加', 'From the accession of Jayasimha I (1351): the recovery of Vanthali, the wars with the new Gujarat sultans and Muzaffar Shah I\'s attack (1411), until the accession of Jayasimha II (1416).',
       '自阇耶僧诃一世即位（1351年）起：收复万塔利，与新兴古吉拉特苏丹之战及穆扎法尔沙一世来攻（1411年），至阇耶僧诃二世即位（1416年）止。',
       J(26, 1390, 'Sorath from Junagadh to the coast', '自朱纳格特至海岸之索拉特', 0.75),
       CC(AGR, g('C', 'Held Sorath against the Gujarat sultans, paying tribute at times.', '抗古吉拉特苏丹守索拉特，时或纳贡。'), ORD, T_STD, KG, SC)),
    X3(1416, 1470, 'Jayasimha II to Mandalika III', '阇耶僧诃二世至曼达利卡三世', 'From the accession of Jayasimha II (1416): Ahmad Shah I\'s campaigns, Mandalika III\'s gilding of the Neminath temple and war with Bet Dwarka, until Mahmud Begada\'s conquest of Junagadh and Girnar (1467–1470).',
       '自阇耶僧诃二世即位（1416年）起：艾哈迈德沙一世之征伐，曼达利卡三世为内米纳特神庙贴金及征贝特德瓦尔卡，至马哈茂德·贝加达征服朱纳格特与吉尔纳尔（1467—1470年）止。',
       J(25, 1460, 'Sorath, the strongest state of Saurashtra', '索拉特，索拉什特拉最强之国', 0.74),
       CC(AGR, g('C', 'The strongest state of Saurashtra, conquered by Mahmud Begada (1470).', '索拉什特拉最强之国，为马哈茂德·贝加达所灭（1470年）。'), g('B', 'Girnar temples; Gangadhara\'s Mandalika-kavya.', '吉尔纳尔诸神庙；甘加达拉之《曼达利卡传》。'), T_STD, KG, SC))]
SPEC[CHU] = CS
# --- Cutch State (no Cliopatria polygon)
KS = []
if not A3:
    KS += [X3(1147, 1347, 'Lakho Jadani to Mulvaji', '拉科·贾达尼至穆尔瓦吉', 'Long phase: from Lakho Jadani\'s foundation of Lakhiarviro (c. 1147), the Jadeja brotherhood divided into four branches (1215), until Kaiyaji (1347); known only from bardic genealogy.',
                  '长阶段：自拉科·贾达尼建拉基亚尔维罗（约1147年）起，贾德贾宗族分为四支（1215年），至凯亚吉（1347年）止；仅见于吟游谱系。',
                  J(12, 1250, 'eastern Kutch around Lakhiarviro', '拉基亚尔维罗周围之库奇东部', 0.12),
                  CC(le('C', 'pastoral and coastal economy.', '畜牧与沿海经济。'), le('C', 'little is recorded.', '记载甚少。'), le('C', 'little is recorded.', '记载甚少。'), le('C', 'standard arms.', '通行兵器。'), le('C', 'a brotherhood of chiefs.', '首领宗族联合。'), le('C', 'little is recorded.', '记载甚少。'))),
           X3(1347, 1548, 'Kaiyaji to Jam Rawal', '凯亚吉至贾姆·拉瓦尔', 'Long phase: from the accession of Kaiyaji (1347): the rivalry of the Lakhiarviro and Bara branches, Hamirji\'s murder by Jam Rawal, until Khengarji I\'s reunion of Kutch (1548).',
                  '长阶段：自凯亚吉即位（1347年）起：拉基亚尔维罗与巴拉两支相争，贾姆·拉瓦尔弑哈米尔吉，至肯加尔吉一世重新统一库奇（1548年）止。',
                  J(14, 1450, 'eastern and central Kutch', '库奇东部与中部', 0.15),
                  CC(le('C', 'pastoral and coastal economy.', '畜牧与沿海经济。'), le('C', 'feuds among the branches.', '诸支相争。'), le('C', 'little is recorded.', '记载甚少。'), le('C', 'standard arms.', '通行兵器。'), le('C', 'a brotherhood of chiefs.', '首领宗族联合。'), le('C', 'little is recorded.', '记载甚少。')))]
KS += [
    X3(1548, 1631, 'Khengarji I and Bharmalji I', '肯加尔吉一世与巴尔马尔吉一世', 'From Khengarji I\'s reunion of Kutch (1548): the capital at Bhuj, the foundation of Mandvi, and Bharmalji I\'s meeting with Jahangir (1617), until his death (1631).',
       '自肯加尔吉一世重新统一库奇（1548年）起：都普杰，建曼德维港，巴尔马尔吉一世会见贾汉吉尔（1617年），至其卒（1631年）止。',
       J(21.5, 1600, 'Kutch with Morvi (EB 1911: 7,616 square miles in 1901, without Morvi)', '库奇并莫尔维（《大英百科全书》1911年版：1901年7,616平方英里，不含莫尔维）', 0.36),
       CC(g('B', 'The port of Mandvi and the sea trade to Arabia and Africa.', '曼德维港与通往阿拉伯及非洲之海上贸易。'), g('C', 'United Kutch; kept its own wars with Nawanagar and Sind.', '统一库奇；自主与纳瓦讷格尔及信德交战。'), ORD, T_STD,
          g('C', 'The rao as liege lord of the Jadeja brotherhood (bhayat).', '拉奥为贾德贾宗族（巴亚特）之宗主。'), SC)),
    X3(1631, 1698, 'Bhojrajji to Rayadhan II', '博杰拉杰吉至拉亚丹二世', 'From the accession of Bhojrajji (1631): Khengarji II, Tamachi and Rayadhan II, until the usurpation of Pragmalji I (1698).',
       '自博杰拉杰吉即位（1631年）起：肯加尔吉二世、塔马吉与拉亚丹二世，至普拉格马尔吉一世篡位（1698年）止。',
       J(21.2, 1665, 'Kutch with Morvi', '库奇并莫尔维', 0.37),
       CC(AGR, ORD, ORD, T_STD, g('C', 'The rao and the Jadeja brotherhood; disputed successions.', '拉奥与贾德贾宗族；继承有争。'), SC)),
    X3(1698, 1760, 'Pragmalji I to Lakhpatji', '普拉格马尔吉一世至拉克帕特吉', 'From Pragmalji I\'s usurpation (1698): the loss of Morvi to Kanyoji, the Bhujia fort, the defeat of the Mughal viceroy (1719), and Lakhpatji\'s rule, until the accession of Godji II (1760).',
       '自普拉格马尔吉一世篡位（1698年）起：莫尔维为坎约吉所据，普吉亚堡，击退莫卧儿总督（1719年），拉克帕特吉之治，至戈德吉二世即位（1760年）止。',
       J(19.7, 1740, 'Kutch without Morvi (EB 1911: 7,616 square miles)', '不含莫尔维之库奇（《大英百科全书》1911年版：7,616平方英里）', 0.4),
       CC(g('B', 'Mandvi\'s shipping; the Kutch kori coinage.', '曼德维航运；库奇科里币。'), g('C', 'Defeated the Mughal viceroy\'s invasion (1719).', '击退莫卧儿总督入侵（1719年）。'), g('B', 'The Aina Mahal and Lakhpatji\'s school of Braj poetry.', '镜宫与拉克帕特吉之布拉吉诗学校。'), T_STD,
          g('C', 'The rao and the brotherhood; a minister of works under Lakhpatji.', '拉奥与宗族；拉克帕特吉时之营建大臣。'), SC)),
    X3(1760, 1786, 'Godji II and Rayadhan III', '戈德吉二世与拉亚丹三世', 'From the accession of Godji II (1760): the Kalhora invasions from Sind and the battle of Jara (1762–1765), the marriage peace (1770) and Rayadhan III\'s rule, until his confinement by the council (1786).',
       '自戈德吉二世即位（1760年）起：卡尔霍拉自信德入侵及贾拉之战（1762—1765年），联姻和平（1770年）及拉亚丹三世之治，至其为议会所禁（1786年）止。',
       J(19.6, 1770, 'Kutch, with border districts lost to Sind and returned (1770)', '库奇，边境诸区失于信德后归还（1770年）', 0.38),
       CC(AGR, g('D', 'Defeated by the Kalhoras of Sind; territory lost.', '败于信德卡尔霍拉；失地。'), ORD, T_STD, g('D', 'Cruel and erratic rule; a forced conversion campaign.', '暴虐无常之治；强迫改宗。'), g('D', 'War, famine and persecution.', '战乱、饥荒与迫害。'))),
    X3(1786, 1819, 'Council of regency and Fateh Muhammad', '摄政议会与法塔赫·穆罕默德', 'From Rayadhan III\'s confinement (1786): the council of twelve, the rule of Fateh Muhammad, the famine of 1813, Husain Miyan and Bharmalji II, and the British war (1815), until the Company deposed Bharmalji II (1819).',
       '自拉亚丹三世被禁（1786年）起：十二人议会，法塔赫·穆罕默德之治，1813年饥荒，侯赛因·米扬与巴尔马尔吉二世，及对英战争（1815年），至公司废巴尔马尔吉二世（1819年）止。',
       J(19.65, 1800, 'Kutch (Anjar occupied by the British from 1815)', '库奇（1815年起安贾尔为英军所占）', 0.42),
       CC(AGR, g('D', 'Defeated by the British and the Gaekwad (1815).', '败于英国与盖克瓦德（1815年）。'), ORD, T_STD, g('D', 'A minister ruling for a titular rao; factional strife.', '大臣代名义拉奥统治；派系斗争。'),
          g('D', 'The famine and plague of 1813 killed many.', '1813年饥荒与瘟疫致多人死亡。')))]
SPEC[CUT] = KS
# --- Gujarat Sultanate (no Cliopatria polygon)
GS = [
    X3(GUJ_S, 1411, 'Muzaffar Shah I' if not A4 else 'Zafar Khan (Muzaffar Shah I)', '穆扎法尔沙一世' if not A4 else '扎法尔汗（穆扎法尔沙一世）',
       ('From Zafar Khan\'s independence (1396): Tatar Khan\'s proclamation (1403–1404), the royal title and coinage of Muzaffar Shah I (1407) and the invasion of Malwa, until his death (1411).' if A4 else
        'From Muzaffar Shah I\'s assumption of the royal title (1407): the invasion of Malwa and the capture of Hoshang Shah, until his death (1411).'),
       ('自扎法尔汗独立（1396年）起：塔塔尔汗称王（1403—1404年），穆扎法尔沙一世称王铸币（1407年）及入侵摩腊婆，至其卒（1411年）止。' if A4 else
        '自穆扎法尔沙一世称王（1407年）起：入侵摩腊婆并俘霍尚沙，至其卒（1411年）止。'),
       J(60 if A4 else 62, 1405, 'mainland Gujarat from Patan to Bharuch', '自帕坦至巴鲁奇之古吉拉特本土', 2.4),
       CC(AGR, g('C', 'Took Patan and invaded Malwa.', '取帕坦并入侵摩腊婆。'), ORD, T_STD, g('C', 'A governor\'s army state turned kingdom.', '总督军政转为王国。'), SC)),
    X3(1411, 1458, 'Ahmad Shah I to Daud Shah', '艾哈迈德沙一世至达乌德沙', 'From the accession of Ahmad Shah I (1411): the founding of Ahmedabad, the wars with Malwa, Khandesh, Idar and the Bahmanis, Muhammad Shah II and Qutb-ud-Din Ahmad Shah II, until Daud Shah\'s deposition (1458).',
       '自艾哈迈德沙一世即位（1411年）起：建艾哈迈达巴德，与摩腊婆、坎德什、伊达尔及巴赫曼尼之战，穆罕默德沙二世与古特卜丁·艾哈迈德沙二世，至达乌德沙被废（1458年）止。',
       J(85, 1440, 'mainland Gujarat with tributary Rajput chiefs and Thana and Mahim', '古吉拉特本土并纳贡拉杰普特首领及塔纳与马希姆', 3.6),
       CC(g('B', 'Ahmedabad grew into a great textile and trading city.', '艾哈迈达巴德成为纺织与贸易大城。'), g('B', 'Defeated Malwa and the Bahmanis; took Thana.', '败摩腊婆与巴赫曼尼；取塔纳。'), g('B', 'The Jami Masjid and the Indo-Islamic style of Ahmedabad.', '贾玛清真寺与艾哈迈达巴德之印度-伊斯兰风格。'), T_STD,
          g('B', 'Crown districts under officers; tributary chiefs.', '王室直辖区设官治理；首领纳贡。'), SC)),
    X3(1458, 1511, 'Mahmud Begada', '马哈茂德·贝加达', 'From the accession of Mahmud Begada (1458): the conquest of Junagadh and Girnar (1470) and of Champaner (1484), the fleet at Diu and the Portuguese war, until his death (1511).',
       '自马哈茂德·贝加达即位（1458年）起：征服朱纳格特与吉尔纳尔（1470年）及钱帕内尔（1484年），第乌之舰队与对葡战争，至其卒（1511年）止。',
       J(150, 1490, 'Gujarat with Saurashtra, Kutch\'s borders and the coast to Bassein', '古吉拉特并索拉什特拉、库奇边境及至巴塞因之海岸', 6.0),
       CC(g('A', 'Cambay and Diu dominated Indian Ocean trade (Tome Pires).', '坎贝与第乌主导印度洋贸易（皮雷斯）。'), g('A', 'Conquered Junagadh and Champaner; a war fleet at Diu.', '征服朱纳格特与钱帕内尔；第乌舰队。'),
          g('B', 'Champaner\'s mosques and the stepwells of Adalaj.', '钱帕内尔清真寺与阿达拉杰阶梯井。'), T_GUN, g('B', 'Crown districts and thanas; tribute circuits (mulkgiri).', '王室直辖区与驻军点；征贡巡行。'), SC)),
    X3(1511, 1537, 'Muzaffar Shah II and Bahadur Shah', '穆扎法尔沙二世与巴哈杜尔沙', 'From the accession of Muzaffar Shah II (1511): Rana Sanga\'s invasion, the short reigns of 1526, Bahadur Shah\'s conquest of Malwa (1531) and siege of Chittor (1535), Humayun\'s occupation, until Bahadur\'s death at Diu (1537).',
       '自穆扎法尔沙二世即位（1511年）起：拉纳·桑加入侵，1526年诸短暂君主，巴哈杜尔沙征服摩腊婆（1531年）并围奇托尔（1535年），胡马雍占领，至巴哈杜尔死于第乌（1537年）止。',
       J(280, 1533, 'Gujarat with Malwa after 1531 and suzerainty over Khandesh', '古吉拉特并1531年后之摩腊婆，及对坎德什之宗主', 10.5),
       CC(g('A', 'Cambay\'s trade at its height; Portuguese pressure at Diu.', '坎贝贸易鼎盛；葡萄牙压迫第乌。'), g('B', 'Conquered Malwa and sacked Chittor, then routed by Humayun.', '征服摩腊婆并劫奇托尔，后为胡马雍所败。'),
          g('B', 'Sultanate architecture and the Mirat histories\' court culture.', '苏丹国建筑与宫廷文化。'), T_GUN, g('C', 'Strong rule under Bahadur, collapse in 1535.', '巴哈杜尔时强势，1535年崩溃。'), SC)),
    X3(1537, 1573, 'Mahmud Shah III to Muzaffar Shah III', '马哈茂德沙三世至穆扎法尔沙三世', 'From Bahadur Shah\'s death (1537): the nobles\' regency under Mahmud Shah III, Ahmad Shah III and Muzaffar Shah III, the second siege of Diu (1546), and the division of the kingdom among the nobles, until Akbar\'s conquest (1572–1573).',
       '自巴哈杜尔沙卒（1537年）起：马哈茂德沙三世、艾哈迈德沙三世与穆扎法尔沙三世时诸贵族摄政，第二次第乌之围（1546年），诸贵族瓜分王国，至阿克巴征服（1572—1573年）止。',
       J(140, 1550, 'Gujarat and Saurashtra, divided among the nobles', '古吉拉特与索拉什特拉，为诸贵族所分', 5.6),
       CC(g('B', 'Trade continued under Portuguese control of the sea.', '葡萄牙控海下贸易延续。'), g('C', 'Failed at Diu (1546); conquered by Akbar.', '第乌之围失败（1546年）；为阿克巴所灭。'), ORD, T_GUN,
          g('D', 'Puppet sultans; the nobles divided the kingdom.', '傀儡苏丹；诸贵族瓜分王国。'), g('C', 'Civil strife among the nobles.', '贵族内斗。')))]
if not A4:  # D4 b: the founder's four years as sultan join the next phase (no short phase without a mandatory boundary)
    p0, m0, r0 = GS[1]
    GS = [X3(1407, 1458, 'Muzaffar Shah I to Daud Shah', '穆扎法尔沙一世至达乌德沙',
             'From Muzaffar Shah I\'s assumption of the royal title (1407): the invasion of Malwa, the founding of Ahmedabad by Ahmad Shah I (1411), the wars with Malwa, Khandesh, Idar and the Bahmanis, until Daud Shah\'s deposition (1458).',
             '自穆扎法尔沙一世称王（1407年）起：入侵摩腊婆，艾哈迈德沙一世建艾哈迈达巴德（1411年），与摩腊婆、坎德什、伊达尔及巴赫曼尼之战，至达乌德沙被废（1458年）止。', m0, r0)] + GS[2:]
SPEC[GUJ] = GS
# --- Malwa Sultanate (no Cliopatria polygon)
SPEC[MAL] = [
    X3(1401, 1436, 'Ghurid sultans', '古尔诸苏丹', 'From Dilawar Khan\'s assumption of royal state (1401): Hoshang Shah and the capital at Mandu, his capture by Gujarat (1407–1408), the siege of Gwalior (1423), and Muhammad Shah, until Mahmud Khalji seized the throne (1436).',
       '自迪拉瓦尔汗称王（1401年）起：霍尚沙与都曼杜，其为古吉拉特所俘（1407—1408年），围瓜廖尔（1423年）及穆罕默德沙，至马哈茂德·卡尔吉夺位（1436年）止。',
       J(95, 1420, 'the Malwa plateau from Dhar and Mandu to Sarangpur and Chanderi', '自达尔与曼杜至萨朗布尔与金德里之摩腊婆高原', 2.9),
       CC(AGR, g('C', 'Raided Gujarat and Gwalior; defeated by Muzaffar Shah (1407).', '侵袭古吉拉特与瓜廖尔；为穆扎法尔沙所败（1407年）。'), g('B', 'Hoshang Shah\'s Jama Masjid and tomb at Mandu.', '霍尚沙于曼杜之贾玛清真寺与陵墓。'), T_STD,
          g('C', 'Afghan governors\' army state.', '阿富汗总督军事政权。'), SC)),
    X3(1436, 1469, 'Mahmud Shah I', '马哈茂德沙一世', 'From Mahmud Khalji\'s seizure of the throne (1436): the wars with Mewar, Gujarat, the Bahmanis and Delhi, and the Kalpa Sutra of Mandu (1439), until his death (1469).',
       '自马哈茂德·卡尔吉夺位（1436年）起：与梅瓦尔、古吉拉特、巴赫曼尼及德里之战，曼杜之《劫波经》（1439年），至其卒（1469年）止。',
       J(150, 1460, 'Malwa with Chanderi, Kalpi\'s borders and Ranthambhor', '摩腊婆并金德里、卡尔皮边境与兰滕波尔', 4.4),
       CC(g('B', 'A rich plateau kingdom; Mandu\'s markets.', '富庶高原王国；曼杜市场。'), g('B', 'Campaigned against Delhi, Mewar, Gujarat and the Bahmanis.', '征伐德里、梅瓦尔、古吉拉特与巴赫曼尼。'), g('B', 'Mandu\'s madrasa and the Kalpa Sutra manuscript.', '曼杜之经学院与《劫波经》写本。'), T_STD,
          g('B', 'Strong sultan with a central army and revenue.', '强势苏丹，掌中央军队与税收。'), SC)),
    X3(1469, 1510, 'Ghiyas-ud-Din and Nasir-ud-Din', '吉亚斯丁与纳西尔丁', 'From the accession of Ghiyas-ud-Din (1469): a peaceful reign, the illustrated Nimat Nama and the harem city at Mandu, and Nasir-ud-Din\'s seizure of power, until his death (1510).',
       '自吉亚斯丁即位（1469年）起：太平之治，插图本《珍馐录》与曼杜之后宫城，及纳西尔丁夺权，至其卒（1510年）止。',
       J(140, 1490, 'Malwa with Chanderi', '摩腊婆并金德里', 4.6),
       CC(g('B', 'Peace and prosperity at Mandu.', '曼杜之太平与富庶。'), g('C', 'Few wars; defensive.', '战事少；守势。'), g('A', 'The Nimat Nama, a landmark of Indian painting.', '《珍馐录》，印度绘画之里程碑。'), T_STD, g('C', 'A retired sultan; succession contested.', '苏丹隐退；继承有争。'), SC)),
    X3(1510, 1531, 'Mahmud Shah II', '马哈茂德沙二世', 'From the accession of Mahmud Shah II (1510): the civil war with Sahib Khan, the Rajput regime of Medini Rai, Rana Sanga\'s capture of Mahmud at Gagron (1519), until Bahadur Shah\'s capture of Mandu (1531).',
       '自马哈茂德沙二世即位（1510年）起：与萨希布汗之内战，梅迪尼·赖之拉杰普特政权，拉纳·桑加于加格龙俘马哈茂德（1519年），至巴哈杜尔沙取曼杜（1531年）止。',
       J(90, 1520, 'western Malwa after the loss of Chanderi to Medini Rai', '金德里失于梅迪尼·赖后之摩腊婆西部', 2.8),
       CC(AGR, g('D', 'Defeated by Mewar (1519) and conquered by Gujarat (1531).', '败于梅瓦尔（1519年），为古吉拉特所灭（1531年）。'), ORD, T_STD, g('D', 'A puppet sultan between Rajput ministers and his neighbours.', '夹于拉杰普特大臣与邻国间之傀儡苏丹。'), SC))]
SPEC[QAD] = [X3(1537, 1542, 'Qadir Shah', '卡迪尔沙', SHORT[0] + 'the whole polity: Mallu Khan\'s rule at Mandu, Ujjain and Sarangpur from Bahadur Shah\'s death (1537), until Sher Shah\'s conquest (1542).',
                SHORT[1] + '政权全期：自巴哈杜尔沙卒（1537年）起马卢汗据曼杜、乌贾因与萨朗布尔，至舍尔沙征服（1542年）止。',
                J(45, 1540, 'central and western Malwa', '摩腊婆中部与西部', 1.25),
                CC(AGR, g('D', 'Submitted to Sher Shah without battle (1542).', '不战而降舍尔沙（1542年）。'), ORD, T_STD, g('C', 'A Khalji officer\'s short kingdom.', '卡尔吉旧将之短命王国。'), SC))]
SPEC[BAZ] = [X3(1555, 1562, 'Baz Bahadur', '巴兹·巴哈杜尔', SHORT[0] + 'the whole polity: Baz Bahadur\'s rule at Mandu from his coronation (1555), the defeat at Sarangpur and recovery (1561), until the Mughal conquest (1562).',
                SHORT[1] + '政权全期：自巴兹·巴哈杜尔加冕（1555年）起据曼杜，萨朗布尔之败与复国（1561年），至莫卧儿征服（1562年）止。',
                J(70, 1558, 'Malwa from Mandu to Sarangpur', '自曼杜至萨朗布尔之摩腊婆', 2.05),
                CC(AGR, g('D', 'Defeated twice by the Mughals.', '两度败于莫卧儿。'), g('B', 'Music and poetry at Mandu (Baz Bahadur and Rupmati).', '曼杜之音乐与诗歌（巴兹·巴哈杜尔与鲁普玛蒂）。'), T_STD, g('C', 'A neglected army and administration.', '军政废弛。'), SC))]

for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

ADDSPEC = {}
if SAI:
    ADDSPEC[SAI] = [(J(20, 790, 'western Saurashtra (Apara-Surashtra) from the Barda hills', '自巴尔达山之西索拉什特拉（西苏拉什特拉）', 0.55),
                     CC(AGR, g('C', 'Defeated an Arab fleet at Barada (c. 776).', '于巴拉达击败阿拉伯舰队（约776年）。'), ORD, T_STD, KG, SC)),
                    (J(18, 870, 'western Saurashtra, divided among the branches', '西索拉什特拉，为诸支所分', 0.5),
                     CC(AGR, ORD, g('C', 'Temples and a monastery at Ghumli.', '古姆利之神庙与寺院。'), T_STD, g('C', 'Usurpation and divided branches.', '篡位与分支。'), SC))]
if NAW:
    ADDSPEC[NAW] = [(J(9.5, 1570, 'Halar from Nawanagar to the Barda hills', '自纳瓦讷格尔至巴尔达山之哈拉尔', 0.25),
                     CC(g('C', 'Pearl fisheries and a new port town.', '珍珠采捕与新港城。'), g('C', 'Led the Kathiawar forces against the Mughals (1591), defeated.', '率卡提阿瓦诸军抗莫卧儿（1591年），败北。'), ORD, T_STD, KG, SC)),
                    (J(9.4, 1630, 'Halar under Mughal tribute', '莫卧儿纳贡下之哈拉尔', 0.27),
                     CC(AGR, g('C', 'A Mughal tributary keeping its own feuds.', '莫卧儿纳贡者，保留自身之争战。'), ORD, T_STD, KG, SC)),
                    (J(9.6, 1710, 'Halar', '哈拉尔', 0.28),
                     CC(AGR, g('C', 'Renewed Mughal occupations; wars with Kutch.', '莫卧儿再度占领；与库奇之战。'), ORD, T_STD, KG, SC)),
                    (J(9.8, 1780, 'Halar (EB 1911: 3,791 square miles in 1901)', '哈拉尔（《大英百科全书》1911年版：1901年3,791平方英里）', 0.3),
                     CC(g('C', 'Pearl fisheries; Maratha tribute.', '珍珠采捕；向马拉塔纳贡。'), g('C', 'Wars with Kutch; tribute to the Gaekwad.', '与库奇之战；向盖克瓦德纳贡。'), ORD, T_STD, g('C', 'A minister ruling for the Jam.', '大臣代贾姆执政。'), SC))]
ADDSPEC[JUN] = [(J(7.5, 1750, 'Sorath around Junagadh, with tributary talukas not counted', '朱纳格特周围之索拉特，纳贡塔卢卡不计', 0.3),
                 CC(AGR, g('C', 'Won Sorath from the Mughal faujdari.', '自莫卧儿驻军辖区夺得索拉特。'), ORD, T_STD, g('C', 'A faujdar\'s family turned dynasty.', '驻军官家族转为王朝。'), SC)),
                (J(8.5, 1790, 'Sorath (EB 1911: 3,284 square miles in 1901)', '索拉特（《大英百科全书》1911年版：1901年3,284平方英里）', 0.34),
                 CC(AGR, g('C', 'Collected tribute from Sorath chiefs; paid tribute to the Marathas.', '向索拉特首领征贡；向马拉塔纳贡。'), ORD, T_STD, g('C', 'A Hindu minister (Amarji) ran the state.', '印度教大臣（阿马尔吉）主政。'), SC))]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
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
                      note_en=v[10], note_zh=v[11], source=W if v[3] == W else 'enwiki;cliopatria')
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row)
USED = set()
MAXR = max(int(x['ruler_id'][1:]) for x in d.t['rulers'])
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else 'unknown', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        if row(rid)['polity_id'] != pid:
            d.move_rulers([rid], pid, reason='belongs to this polity (S165)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
SUL, MRJ, MRD, RA, RAO, JAM, NAWB, KHAN, RGT, MSM = ('title.sultan', 'title.maharaja', 'title.maharajadhiraja', 'title.ra', 'title.rao', 'title.jam',
                                                    'title.nawab', 'title.khan', 'title.regent_shezheng', 'title.mahasamanta')
EFF = 'effective_ruler'

# Kingdom of Valabhi (enwiki "Kingdom of Valabhi", list of kings and the reign sections; Majumdar; Campbell)
LV = ('enwiki "Kingdom of Valabhi"', '英文维基“伐腊毗王国”')
VSRC = 'enwiki;majumdar_chron_guj;campbell_valabhi'
EARLY = [('R004272', 'Bhatarka', '跋多罗迦', 475, 492, MSM, 'senapati of the Guptas; dates c. 470–492 in the list', '笈多之将军；王表作约470—492年'),
         ('R004273', 'Dharasena I', '达罗犀那一世', 493, 499, MSM, 'senapati', '将军'),
         ('R004274', 'Dronasimha', '德罗那僧诃', 500, 520, MRJ, 'installed as maharaja by the paramount lord; grant of 502', '由至上主册立为大王；502年施地文书'),
         ('R004275', 'Dhruvasena I', '杜鲁婆犀那一世', 520, 550, MRJ, 'grants from 526; offices of a feudatory court (Campbell)', '526年起之施地文书；藩属宫廷官职（坎贝尔）'),
         ('R004276', 'Dharapatta', '达罗波吒', 550, 553, MRJ, 'c. 549–553 in the reign section (556 in the list)', '在位节作约549—553年（王表作556年）')]
if A1:
    for rid, *_ in EARLY:
        DROP(rid, 'feudatory years before the start of the polity (c. 553, R1 a; S165 D1 a): not stored')
else:
    for rid, en, zh, s, e, t, xe, xz in EARLY:
        R(VAL, rid, en, zh, s, e, MRJ if t == MRJ else 'title.ruler', sp='circa', ep='circa', cert='disputed', lst=LV, src=VSRC, x_en=xe, x_zh=xz)
for rid, en, zh, s, e, t, xe, xz, ae in [
        ('R004277', 'Guhasena', '古哈犀那', 553, 570, MRD, 'dropped the formula of allegiance and took the sovereign title; c. 553–569 in the reign section, 556–570 in the list', '弃效忠之辞并称至上王；在位节作约553—569年，王表作556—570年', 'Gruhasena'),
        ('R004278', 'Dharasena II', '达罗犀那二世', 570, 595, MRD, 'maharaja in 571, mahasamanta in 588–589 (Campbell); 569–590 in the reign section', '571年称大王，588—589年称大藩臣（坎贝尔）；在位节作569—590年', ''),
        ('R004279', 'Siladitya I', '尸罗阿迭多一世', 595, 615, MRD, 'Dharmaditya; praised by Hiuen Tsang', '法日；玄奘称颂', 'Dharmaditya'),
        ('R004280', 'Kharagraha I', '迦罗揭罗诃一世', 615, 626, MRD, 'Virdi grant of 616 from Ujjain; c. 615–621 in the reign section', '616年自乌贾因颁维尔迪施地文书；在位节作约615—621年', 'Ishwaragraha'),
        ('R004281', 'Dharasena III', '达罗犀那三世', 626, 640, MRD, 'c. 621–627 in the reign section', '在位节作约621—627年', ''),
        ('R004282', 'Dhruvasena II', '杜鲁婆犀那二世', 640, 644, MRD, 'Baladitya; married Harsha\'s daughter; c. 627–641 in the reign section', '幼日；娶戒日王之女；在位节作约627—641年', 'Baladitya'),
        ('R004283', 'Dharasena IV', '达罗犀那四世', 644, 651, MRD, 'imperial titles maharajadhiraja paramesvara chakravartin (649)', '称至上王、最胜自在、转轮王（649年）', ''),
        ('R004284', 'Dhruvasena III', '杜鲁婆犀那三世', 651, 655, MRD, 'son of Derabhatta, of the elder branch; c. 650–654/655', '长支德罗跋吒之子；约650—654/655年', ''),
        ('R004285', 'Kharagraha II', '迦罗揭罗诃二世', 655, 658, MRD, 'Dharmaditya II', '法日二世', ''),
        ('R004286', 'Siladitya II', '尸罗阿迭多二世', 658, 685, MRD, 'recovered Lata; repelled the Arabs at Ghogha (677)', '收复罗吒；于戈加击退阿拉伯人（677年）', ''),
        ('R004287', 'Siladitya III', '尸罗阿迭多三世', 685, 710, MRD, 'c. 690–710 in the list; gap of 685–690 closed (no other king is known)', '王表作约690—710年；685—690年之缺补齐（无他王可知）', ''),
        ('R004288', 'Siladitya IV', '尸罗阿迭多四世', 710, 740, MRD, 'personal name probably Dharasena', '本名或为达罗犀那', ''),
        ('R004289', 'Siladitya V', '尸罗阿迭多五世', 740, 762, MRD, 'Arab invasions from Sind and the sea', '阿拉伯人自信德与海上入侵', ''),
        ('R004290', 'Siladitya VI', '尸罗阿迭多六世', 762, 776, MRD, 'Dhrubhata; last known grant 766 (Campbell counts him Siladitya VII)', '杜鲁跋吒；最后已知施地文书766年（坎贝尔称尸罗阿迭多七世）', 'Dhrubhata')]:
    R(VAL, rid, en, zh, s, e, t, sp='circa', ep='circa', cert='disputed', lst=LV, src=VSRC, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh if ae else '')

# Chudasama dynasty (enwiki "Chudasama dynasty", "Chronology of Chudasama dynasty" (the inscription table), the king articles)
LC = ('enwiki "Chronology of Chudasama dynasty"', '英文维基“朱达萨马王朝年表”')
R(CHU, None, 'Graharipu', '格拉哈里普', 950, 982, RA, sp='circa', ep='circa', cert='disputed', lst=('enwiki "Graharipu"', '英文维基“格拉哈里普”'),
  x_en='contemporary of the Chaulukya Mularaja (941–996) in Hemachandra; 940–982 in the bardic chronology of Watson', x_zh='赫摩旃陀罗所记与遮娄其穆拉罗阇（941—996年）同时；沃森吟游年表作940—982年')
R(CHU, None, 'Navaghana', '纳瓦加纳', 1067, 1098, RA, sp='circa', ep='circa', cert='disputed', lst=('enwiki "Navaghana (late 11th century king)"', '英文维基“纳瓦加纳（11世纪末）”'),
  x_en='late 11th century; dates from Watson\'s bardic chronology; Merutunga may confuse him with Khengara', x_zh='11世纪末；年份据沃森吟游年表；梅鲁通加或与肯加拉相混')
R(CHU, None, 'Khengara', '肯加拉', 1098, 1114, RA, sp='circa', ep='circa', cert='disputed', lst=('enwiki "Khengara (12th century king)"', '英文维基“肯加拉（12世纪）”'),
  x_en='defeated and imprisoned (or killed) by Jayasimha Siddharaja; Dahod inscription of 1140; 1098–1125 in Watson', x_zh='为阇耶僧诃·悉陀罗阇所败并囚（或杀）；1140年达霍德铭文；沃森作1098—1125年')
CH_INS = [('R007171', 'Mandalika I', '曼达利卡一世', 1299 if A2 else 1294, 1306, 'acceded VS 1350 (1294); fought the Khalji generals', '毗克罗摩纪元1350年（1294年）即位；抗卡尔吉将领'),
          (None, 'Navaghana', '纳瓦加纳', 1306, 1308, '', ''), (None, 'Mahipala I', '摩希波罗一世', 1308, 1331, '', ''),
          (None, 'Khengara', '肯加拉', 1331, 1351, 'repaired Somnath; Girnar taken by Muhammad bin Tughluq', '修复索姆纳特；吉尔纳尔为穆罕默德·本·图格鲁克所取'),
          (None, 'Jayasimha I', '阇耶僧诃一世', 1351, 1378, '', ''), (None, 'Mahipala II', '摩希波罗二世', 1378, 1384, '', ''),
          (None, 'Mokalasimha', '莫卡拉僧诃', 1384, 1396, 'Muktasimha in the Revatikund inscription', '雷瓦提昆德铭文作穆克塔僧诃'),
          (None, 'Mandalika II', '曼达利卡二世', 1396, 1400, '', ''), (None, 'Meliga', '梅利加', 1400, 1416, 'conflict with Ahmad Shah I', '与艾哈迈德沙一世冲突'),
          (None, 'Jayasimha II', '阇耶僧诃二世', 1416, 1430, '', ''), (None, 'Mahipala III', '摩希波罗三世', 1430, 1451, 'abdicated in favour of his son', '让位于其子'),
          ('R007172', 'Mandalika III', '曼达利卡三世', 1451, 1470, 'surrendered Girnar on 4 December 1470 and was converted to Islam (as Jahan Khan, 1472)', '1470年12月4日献吉尔纳尔投降，改宗伊斯兰教（名贾汉汗，1472年）')]
for rid, en, zh, s, e, xe, xz in CH_INS:
    R(CHU, rid, en, zh, s, e, RA, lst=LC, src='enwiki;chi3_gujarat' if rid == 'R007172' else W, x_en=('inscription table; ' + xe) if xe else 'inscription table', x_zh=('铭文表；' + xz) if xz else '铭文表',
      sp='exact', ep='exact')

# Cutch State (enwiki "Cutch State", table of rulers and history section; EB 1911)
LK = ('enwiki "Cutch State"', '英文维基“库奇土邦”')
KSRC = 'enwiki;eb1911_cutch'
EARLY_K = [('R008884', 'Lakho Jadani', '拉科·贾达尼', 1147, 1175), ('R008885', 'Ratto Rayadhan', '拉托·拉亚丹', 1175, 1215), ('R008886', 'Othaji', '奥塔吉', 1215, 1255),
           ('R008887', 'Gaoji', '高吉', 1255, 1285), ('R008888', 'Vehanji', '维汉吉', 1285, 1321), ('R008889', 'Mulvaji', '穆尔瓦吉', 1321, 1347),
           ('R008890', 'Kaiyaji', '凯亚吉', 1347, 1386), ('R008891', 'Amarji', '阿马尔吉', 1386, 1429), ('R008892', 'Bhimji', '比姆吉', 1429, 1472),
           ('R008893', 'Hamirji', '哈米尔吉', 1472, 1536), ('R008894', 'Jam Rawal', '贾姆·拉瓦尔', 1540, 1548)]
if A3:
    for rid, *_ in EARLY_K:
        DROP(rid, 'bardic genealogy before the start of the polity (1548, v1.16; S165 D3 a): not stored')
else:
    for rid, en, zh, s, e in EARLY_K:
        R(CUT, rid, en, zh, s, e, JAM if rid == 'R008894' else RAO, sp='circa', ep='circa', cert='disputed', lst=LK, src=KSRC,
          x_en='bardic genealogy' + ('; murdered by Jam Rawal' if rid == 'R008893' else '') + ('; spelled Bhhemji in the list' if rid == 'R008892' else ''),
          x_zh='吟游谱系' + ('；为贾姆·拉瓦尔所弑' if rid == 'R008893' else '') + ('；王表拼作 Bhhemji' if rid == 'R008892' else ''))
for rid, en, zh, s, e, t, role, xe, xz in [
        ('R008895', 'Khengarji I', '肯加尔吉一世', 1548, 1585, RAO, 'monarch', 'reunited Kutch with Gujarati help; capital Bhuj, founded Mandvi', '借古吉拉特之助重新统一库奇；都普杰，建曼德维'),
        ('R008896', 'Bharmalji I', '巴尔马尔吉一世', 1585, 1631, RAO, 'monarch', 'met Jahangir at Ahmedabad (1617)', '于艾哈迈达巴德会见贾汉吉尔（1617年）'),
        ('R008897', 'Bhojrajji', '博杰拉杰吉', 1631, 1645, RAO, 'monarch', '', ''),
        ('R008898', 'Khengarji II', '肯加尔吉二世', 1645, 1654, RAO, 'monarch', '', ''),
        ('R008899', 'Tamachi', '塔马吉', 1654, 1665, RAO, 'monarch', '', ''),
        ('R008900', 'Rayadhan II', '拉亚丹二世', 1665, 1698, RAO, 'monarch', '', ''),
        ('R008901', 'Pragmalji I', '普拉格马尔吉一世', 1698, 1715, RAO, 'monarch', 'usurped the throne from his nephews (EB 1911: 1697)', '夺其侄之位（《大英百科全书》1911年版：1697年）'),
        ('R008902', 'Godji I', '戈德吉一世', 1715, 1719, RAO, 'monarch', 'built the Bhujia fort', '筑普吉亚堡'),
        ('R008903', 'Deshalji I', '德沙尔吉一世', 1719, 1741, RAO, 'monarch', 'deposed by his son; died 1752', '为其子所废；卒于1752年'),
        ('R008904', 'Lakhpatji', '拉克帕特吉', 1741, 1752, RGT, 'regent', 'ruled for his deposed father', '代其被废之父执政'),
        ('R008905', 'Lakhpatji', '拉克帕特吉', 1752, 1760, RAO, 'monarch', '1761 in the history section', '历史节作1761年'),
        ('R008906', 'Godji II', '戈德吉二世', 1760, 1778, RAO, 'monarch', 'Kalhora invasions from Sind', '卡尔霍拉自信德入侵'),
        ('R008907', 'Rayadhan III', '拉亚丹三世', 1778, 1786, RAO, 'monarch', 'confined by the council of twelve (1786)', '为十二人议会所禁（1786年）'),
        ('R008908', 'Prithvirajji', '普里特维拉杰吉', 1786, 1801, RAO, 'monarch', 'minor titular rao under the council', '议会下之幼年名义拉奥'),
        ('R008909', 'Fateh Muhammad', '法塔赫·穆罕默德', 1786, 1813, RGT, 'regent', 'ruled for the council from 1786 (history section; the table has 1801–1813)', '自1786年起代议会执政（历史节；表作1801—1813年）'),
        ('R008910', 'Rayadhan III', '拉亚丹三世', 1813, 1813, RAO, 'monarch', 'restored by the council for about a month', '为议会复立约一月'),
        ('R008911', 'Husain Miyan', '侯赛因·米扬', 1813, 1814, RGT, 'regent', 'son of Fateh Muhammad', '法塔赫·穆罕默德之子'),
        ('R008912', 'Bharmalji II', '巴尔马尔吉二世', 1814, 1819, RAO, 'monarch', 'deposed by the British (1819)', '为英国所废（1819年）')]:
    R(CUT, rid, en, zh, s, e, t, role, lst=LK, src=KSRC, x_en=xe, x_zh=xz, cert='probable')

# Gujarat Sultanate (enwiki "Muzaffarid dynasty of Gujarat", list of sultans; CHI III)
LG = ('enwiki "Muzaffarid dynasty of Gujarat"', '英文维基“古吉拉特穆扎法尔王朝”')
GSRC = 'enwiki;chi3_gujarat'
if A4:
    R(GUJ, None, 'Zafar Khan', '扎法尔汗', 1396, 1403, KHAN, lst=LG, src=GSRC, x_en='Muzaffar Khan, Tughluq governor from 1391; independent from 1396 (CHI III); imprisoned by his son', x_zh='穆扎法尔汗，1391年起任图格鲁克总督；1396年起独立（《剑桥印度史》第三卷）；为其子所囚', alt_en='Muzaffar Khan', alt_zh='穆扎法尔汗')
    R(GUJ, None, 'Muhammad Shah I', '穆罕默德沙一世', 1403, 1404, SUL, lst=LG, src=GSRC, x_en='Tatar Khan; proclaimed himself king, poisoned on the march to Delhi', x_zh='塔塔尔汗；自立为王，进军德里途中被毒杀', alt_en='Tatar Khan', alt_zh='塔塔尔汗')
    R(GUJ, None, 'Zafar Khan', '扎法尔汗', 1404, 1407, KHAN, lst=LG, src=GSRC, x_en='restored after his son\'s death; took the royal title in 1407', x_zh='其子死后复位；1407年称王', alt_en='Muzaffar Khan', alt_zh='穆扎法尔汗')
for rid, en, zh, s, e, xe, xz, ae, az in [
        ('R013823', 'Muzaffar Shah I', '穆扎法尔沙一世', 1407, 1411, 'took the insignia of royalty and coined in his name (1407)', '用王者仪仗并以己名铸币（1407年）', 'Zafar Khan', '扎法尔汗'),
        ('R013824', 'Ahmad Shah I', '艾哈迈德沙一世', 1411, 1442, 'founded Ahmedabad; died 16 August 1442', '建艾哈迈达巴德；1442年8月16日卒', '', ''),
        ('R013825', 'Muhammad Shah II', '穆罕默德沙二世', 1442, 1451, 'Karim Khan; died 10 February 1451', '卡里姆汗；1451年2月10日卒', 'Karim Khan', '卡里姆汗'),
        ('R013826', 'Ahmad Shah II', '艾哈迈德沙二世', 1451, 1458, 'Qutb-ud-Din; died 18 May 1458', '古特卜丁；1458年5月18日卒', 'Qutb-ud-Din Ahmad Shah', '古特卜丁·艾哈迈德沙'),
        ('R013827', 'Daud Shah', '达乌德沙', 1458, 1458, 'deposed after 27 days', '在位27日被废', '', ''),
        ('R013828', 'Mahmud Shah I', '马哈茂德沙一世', 1458, 1511, 'Mahmud Begada; 25 May 1458 – 23 November 1511', '马哈茂德·贝加达；1458年5月25日—1511年11月23日', 'Mahmud Begada', '马哈茂德·贝加达'),
        ('R013829', 'Muzaffar Shah II', '穆扎法尔沙二世', 1511, 1526, 'died 5 April 1526 (CHI III: 7 April)', '1526年4月5日卒（《剑桥印度史》第三卷：4月7日）', '', ''),
        ('R013830', 'Sikandar Shah', '西坎达尔沙', 1526, 1526, 'murdered by Imad-ul-Mulk', '为伊马德·穆尔克所弑', '', ''),
        ('R013831', 'Mahmud Shah II', '马哈茂德沙二世', 1526, 1526, 'Nasir Khan, a boy king; poisoned', '纳西尔汗，幼主；被毒杀', 'Nasir Khan', '纳西尔汗'),
        ('R013832', 'Bahadur Shah', '巴哈杜尔沙', 1526, 1535, 'ascended 11 July 1526; fled to Diu before Humayun (1535)', '1526年7月11日即位；避胡马雍至第乌（1535年）', '', ''),
        ('R013833', 'Bahadur Shah', '巴哈杜尔沙', 1536, 1537, 'recovered the mainland; killed by the Portuguese at Diu (13 February 1537)', '收复本土；于第乌为葡萄牙人所杀（1537年2月13日）', '', ''),
        ('R013834', 'Miran Muhammad Shah I', '米兰·穆罕默德沙一世', 1537, 1537, 'the Faruqi sultan of Khandesh, chosen by the nobles; died within six weeks', '坎德什法鲁基苏丹，诸贵族所立；六周内卒', '', ''),
        ('R013835', 'Mahmud Shah III', '马哈茂德沙三世', 1537, 1554, 'from 10 May 1537; killed by a servant', '1537年5月10日起；为仆人所杀', '', ''),
        ('R013836', 'Ahmad Shah III', '艾哈迈德沙三世', 1554, 1561, 'the nobles divided the kingdom; assassinated', '诸贵族瓜分王国；遇刺', '', ''),
        ('R013837', 'Muzaffar Shah III', '穆扎法尔沙三世', 1561, 1573, 'taken to Agra by Akbar; restored briefly in 1583–1584; died 1593', '为阿克巴押往阿格拉；1583—1584年短暂复位；1593年卒', '', '')]:
    R(GUJ, rid, en, zh, s, e, SUL, lst=LG, src=GSRC, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=az)

# Malwa sultanates (enwiki "List of sultans of Malwa", the Malwa Sultanate table; Campbell, the Mandu chapter)
LM = ('enwiki "List of sultans of Malwa"', '英文维基“摩腊婆苏丹列表”')
MSRC = 'enwiki;campbell_valabhi'
for rid, en, zh, s, e, role, xe, xz, ae, az in [
        ('R013913', 'Dilawar Khan', '迪拉瓦尔汗', 1401, 1406, 'monarch', 'Amid Shah Daud; assumed royal state in 1401', '阿米德沙·达乌德；1401年称王', 'Amid Shah Daud', '阿米德沙·达乌德'),
        ('R013914', 'Hoshang Shah', '霍尚沙', 1406, 1435, 'monarch', 'Alp Khan; a prisoner in Gujarat 1407–1408, restored', '阿尔普汗；1407—1408年为古吉拉特所囚，后复位', 'Alp Khan', '阿尔普汗'),
        ('R013915', 'Muhammad Shah', '穆罕默德沙', 1435, 1436, 'monarch', 'Ghazni Khan; poisoned by Mahmud Khalji', '加兹尼汗；为马哈茂德·卡尔吉毒杀', 'Ghazni Khan', '加兹尼汗'),
        ('R013916', 'Mahmud Shah I', '马哈茂德沙一世', 1436, 1469, 'monarch', 'Mahmud Khalji; ascended 14–16 May 1436', '马哈茂德·卡尔吉；1436年5月14—16日即位', 'Mahmud Khalji', '马哈茂德·卡尔吉'),
        ('R013917', 'Ghiyas-ud-Din Shah', '吉亚斯丁沙', 1469, 1500, 'monarch', '', '', '', ''),
        ('R013918', 'Nasir-ud-Din Shah', '纳西尔丁沙', 1500, 1510, 'monarch', 'ascended 22 October 1500 per enwiki (1510 for his death; Campbell 1512)', '英文维基作1500年即位（卒于1510年；坎贝尔作1512年）', '', ''),
        ('R013919', 'Mahmud Shah II', '马哈茂德沙二世', 1510, 1531, 'monarch', 'captured by Rana Sanga (1519) and released; surrendered Mandu (1531)', '为拉纳·桑加所俘（1519年）后获释；献曼杜（1531年）', '', ''),
        ('R013920', 'Medini Rai', '梅迪尼·赖', 1519, 1527, EFF, 'Rajput minister; ruled much of Malwa from Chanderi as a vassal of Rana Sanga', '拉杰普特大臣；以拉纳·桑加之附庸自金德里统治摩腊婆大部', '', '')]:
    R(MAL, rid, en, zh, s, e, 'title.raja' if role == EFF else SUL, role, lst=LM, src=MSRC, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=az)
R(MAL, None, 'Muhammad Shah II', '穆罕默德沙二世', 1511, 1512, SUL, 'rival_claimant', lst=LM, src=W, x_en='Sahib Khan, brother of Mahmud II, proclaimed sultan (13 August 1511 – January 1512)', x_zh='萨希布汗，马哈茂德二世之弟，称苏丹（1511年8月13日—1512年1月）', alt_en='Sahib Khan', alt_zh='萨希布汗')
R(QAD, 'R013925', 'Qadir Shah', '卡迪尔沙', 1537, 1542, SUL, lst=LM, src=MSRC, x_en='Mallu Khan, an officer of the Khalji sultans', x_zh='马卢汗，卡尔吉诸苏丹之将领', alt_en='Mallu Khan', alt_zh='马卢汗')
R(BAZ, 'R013929', 'Baz Bahadur', '巴兹·巴哈杜尔', 1555, 1562, SUL, lst=('enwiki "Baz Bahadur"', '英文维基“巴兹·巴哈杜尔”'), src=MSRC, x_en='Bayazid Baz Bahadur Khan; submitted to Akbar in 1570', x_zh='巴耶济德·巴兹·巴哈杜尔汗；1570年降阿克巴', alt_en='Bayazid', alt_zh='巴耶济德')

# adds
if SAI:
    LS = ('enwiki "Saindhava"', '英文维基“辛达瓦”')
    for en, zh, s, e, xe, xz in [('Agguka I', '阿古卡一世', 776, 790, 'c. 770–790; master of the western sea', '约770—790年；西海之主'), ('Ranaka I', '拉纳卡一世', 790, 810, '', ''),
                                 ('Krishnaraja II', '克里希纳罗阇二世', 810, 825, '', ''), ('Agguka II', '阿古卡二世', 825, 830, 'a minor under his uncle Jaika I (grant of G. E. 513, 832)', '其叔贾伊卡一世监护下之幼主（笈多纪元513年即832年施地文书）'),
                                 ('Jaika I', '贾伊卡一世', 830, 845, 'took the throne from his nephew', '夺其侄之位'), ('Agguka III', '阿古卡三世', 845, 870, '', ''), ('Ranaka II', '拉纳卡二世', 870, 880, 'grant of G. E. 555 (874–875)', '笈多纪元555年（874—875年）施地文书'),
                                 ('Chamundaraja', '查蒙达罗阇', 880, 885, '', ''), ('Agguka IV', '阿古卡四世', 885, 900, 'grant of G. E. 567 (886–887)', '笈多纪元567年（886—887年）施地文书'), ('Jaika II', '贾伊卡二世', 900, 920, 'grant of G. E. 596 (915–916); mahasamantadhipati', '笈多纪元596年（915—916年）施地文书；大藩臣之主')]:
        R(SAI, None, en, zh, s, e, MSM, sp='circa', ep='circa', cert='disputed', lst=LS, src='enwiki;altekar_ei26_saindhava', x_en=xe, x_zh=xz)
if NAW:
    LN = ('enwiki "Nawanagar State"', '英文维基“纳瓦讷格尔土邦”')
    for en, zh, s, e, xe, xz in [('Rawalji Lakhaji', '拉瓦尔吉·拉卡吉', 1540, 1562, 'Jam Rawal, founder of Nawanagar', '贾姆·拉瓦尔，纳瓦讷格尔之建立者'), ('Vibhaji Rawalji', '维巴吉·拉瓦尔吉', 1562, 1569, '', ''),
                                 ('Sataji Vibhaji', '萨塔吉·维巴吉', 1569, 1608, 'Jam Sata; Bhuchar Mori (1591)', '贾姆·萨塔；布查尔莫里（1591年）'), ('Jasaji Sataji', '贾萨吉·萨塔吉', 1608, 1624, '', ''),
                                 ('Lakhaji Ajaji', '拉卡吉·阿贾吉', 1624, 1645, '', ''), ('Ranmalji Lakhaji', '兰马尔吉·拉卡吉', 1645, 1661, '', ''), ('Raisinhji Lakhaji', '赖辛吉·拉卡吉', 1661, 1664, 'usurper; killed by the Mughal forces', '篡位者；为莫卧儿军所杀'),
                                 ('Tamachi Raisinhji', '塔马吉·赖辛吉', 1673, 1690, 'restored after the interregnum', '空位期后复位'), ('Lakhaji Tamachi', '拉卡吉·塔马吉', 1690, 1708, 'from 2 October 1690', '1690年10月2日起'),
                                 ('Raisinhji Lakhaji', '赖辛吉·拉卡吉', 1708, 1711, '', ''), ('Tamachi Raisinhji', '塔马吉·赖辛吉', 1711, 1743, '', ''), ('Lakhaji Tamachi', '拉卡吉·塔马吉', 1743, 1767, '', ''),
                                 ('Jasaji Lakhaji', '贾萨吉·拉卡吉', 1767, 1807, 'reigned to 6 August 1814; the minister Meraman Khawas held power', '在位至1814年8月6日；大臣梅拉曼·卡瓦斯掌权')]:
        R(NAW, None, en, zh, s, e, JAM, lst=LN, src='enwiki;eb1911_kathiawar_states', x_en=xe, x_zh=xz)
LJ = ('enwiki "Nawab of Junagarh"', '英文维基“朱纳格特纳瓦卜”')
for en, zh, s, e, role, xe, xz in [('Bahadur Khan I', '巴哈杜尔汗一世', JUN_S, 1758, 'monarch', 'Muhammad Sher Khan Babi; died 28 September 1758' + ('; deputy faujdar from 1730' if A7 else ''), '穆罕默德·舍尔汗·巴比；1758年9月28日卒' + ('；1730年起任副驻军官' if A7 else '')),
                                   ('Mahabat Khan I', '马哈巴特汗一世', 1758, 1760, 'monarch', 'deposed by his brother', '为其弟所废'),
                                   ('Muzaffar Khan', '穆扎法尔汗', 1760, 1762, 'rival_claimant', 'held Junagadh for two years', '据朱纳格特两年'),
                                   ('Mahabat Khan I', '马哈巴特汗一世', 1762, 1774, 'monarch', 'restored', '复位'),
                                   ('Hamid Khan I', '哈米德汗一世', 1774, 1807, 'monarch', 'reigned to 1811; the minister Amarji', '在位至1811年；大臣阿马尔吉')]:
    R(JUN, None, en, zh, s, e, NAWB, role, lst=LJ, src='enwiki;eb1911_kathiawar_states', x_en=xe, x_zh=xz, alt_en='Sher Khan Babi' if en == 'Bahadur Khan I' else '', alt_zh='舍尔汗·巴比' if en == 'Bahadur Khan I' else '')
for pid in BATCH:
    left = [r['ruler_id'] for r in d.rulers(pid) if r['ruler_id'] not in USED and int(r['ruler_id'][1:]) <= MAXR]
    assert not left, (pid, left)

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
HIN, SUN, JAI, BUD = 'rel.hinduism', 'rel.sunni_islam', 'rel.jainism', 'rel.buddhism'
PER, GUJL, SKT, KUT = 'lang.persian', 'lang.gujarati', 'lang.sanskrit', 'lang.kutchi'
def basic(pid, seats, rels, langs, eths, gnote=('Hereditary kings', '世袭国王')):
    s0, e0 = span_all(pid)
    att(pid, 'government_type', ABS, '', s0, e0, 'true', gnote[0], gnote[1])
    for i, (seat, a, b, nen, nzh) in enumerate(seats):
        att(pid, 'capital', seat, 'seat', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh)
    for i, (val, a, b, nen, nzh, cert) in enumerate(rels):
        att(pid, 'religion', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(langs):
        att(pid, 'language', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(eths):
        att(pid, 'ethnic_group', val, 'ruling', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
SULN = ('Hereditary sultans', '世袭苏丹')
basic(VAL, [('place.vallabhi', None, None, 'Valabhi', '伐腊毗')],
      [(HIN, None, None, 'Shaiva kings (parama-mahesvara), with grants to Buddhist viharas and Brahmins', '湿婆派诸王（至上大自在天信徒），亦施予佛寺与婆罗门', 'probable')],
      [(SKT, None, None, 'Sanskrit grants and court poetry (Bhatti)', '梵语施地文书与宫廷诗（跋底）', 'probable')],
      [('eth.gujarati', None, None, 'the Maitraka house (Kshatriya; origin disputed)', '迈特拉卡家族（刹帝利；出身有争议）', 'disputed')], gnote=('Hereditary kings (maharajadhiraja)', '世袭国王（至上王）'))
basic(CHU, [('place.vanthali', None, 1067, 'Vamanasthali (Vanthali)', '瓦马纳斯塔利（万塔利）'), ('place.junagadh', 1067, None, 'Junagadh with the Uparkot, from Navaghana', '朱纳格特及上堡，自纳瓦加纳起')],
      [(HIN, None, None, 'Hindu kings, patrons of Somnath and of the Jain shrines of Girnar', '印度教诸王，护持索姆纳特与吉尔纳尔耆那圣所', 'probable')],
      [(SKT, None, None, 'Sanskrit inscriptions', '梵语铭文', 'probable'), (GUJL, 1299, None, 'Old Gujarati', '古古吉拉特语', 'disputed')],
      [('eth.gujarati', None, None, 'the Chudasama house (Abhira or Samma origin, disputed)', '朱达萨马家族（阿毗罗或萨马出身，有争议）', 'disputed')], gnote=('Hereditary kings (ra)', '世袭国王（拉）'))
basic(CUT, ([('place.lakhiarviro', None, 1548, 'Lakhiarviro', '拉基亚尔维罗')] if not A3 else []) + [('place.bhuj', 1548, None, 'Bhuj, from Khengarji I', '普杰，自肯加尔吉一世起')],
      [(HIN, None, None, 'Hindu raos who also honoured Muslim shrines (EB 1911)', '亦礼敬穆斯林圣所之印度教拉奥（《大英百科全书》1911年版）', 'probable')],
      [(KUT, None, None, 'Kutchi', '库奇语', 'probable'), (GUJL, None, None, 'Gujarati in records', '记录用古吉拉特语', 'probable')],
      [('eth.sindhi', None, None, 'the Jadeja house of the Samma tribe from Sind', '出自信德萨马部之贾德贾家族', 'disputed')], gnote=('Hereditary kings (rao) with the Jadeja brotherhood', '世袭国王（拉奥）与贾德贾宗族'))
basic(GUJ, [('place.anahilavada', None, 1411, 'Anahilavada (Patan)', '阿纳希拉瓦达（帕坦）'), ('place.ahmedabad', 1411, 1484, 'Ahmedabad, from 1411', '艾哈迈达巴德，1411年起'),
            ('place.champaner', 1484, 1535, 'Champaner (Muhammadabad), from Mahmud Begada', '钱帕内尔（穆罕默达巴德），自马哈茂德·贝加达起'), ('place.ahmedabad', 1535, None, 'Ahmedabad again', '复都艾哈迈达巴德')],
      [(SUN, None, None, 'Sunni Islam', '逊尼派伊斯兰教', 'probable')],
      [(PER, None, None, 'Persian', '波斯语', 'probable'), (GUJL, None, None, 'Gujarati in administration and inscriptions', '行政与铭文用古吉拉特语', 'probable')],
      [('eth.indo_aryan', None, None, 'the Muzaffarid house, converts of Punjabi (Tank) origin', '穆扎法尔家族，旁遮普（坦克）出身之改宗者', 'disputed')], gnote=SULN)
basic(MAL, [('place.dhar', None, 1406, 'Dhar', '达尔'), ('place.mandu', 1406, None, 'Mandu (Shadiabad), from Hoshang Shah', '曼杜（沙迪亚巴德），自霍尚沙起')],
      [(SUN, None, None, 'Sunni Islam', '逊尼派伊斯兰教', 'probable')], [(PER, None, None, 'Persian', '波斯语', 'probable')],
      [('eth.pashtun', None, None, 'the Ghurid and Khalji houses (Afghan)', '古尔与卡尔吉家族（阿富汗）', 'probable')], gnote=SULN)
for pid in (QAD, BAZ):
    basic(pid, [('place.mandu', None, None, 'Mandu', '曼杜')], [(SUN, None, None, 'Sunni Islam', '逊尼派伊斯兰教', 'probable')], [(PER, None, None, 'Persian', '波斯语', 'probable')],
          [('eth.pashtun', None, None, 'Afghan nobles of Malwa', '摩腊婆之阿富汗贵族', 'probable')], gnote=SULN)
if SAI:
    basic(SAI, [], [(HIN, None, None, 'Hindu kings (Shaiva and Saura temples)', '印度教诸王（湿婆与太阳神庙）', 'probable')], [(SKT, None, None, 'Sanskrit grants', '梵语施地文书', 'probable')],
          [('eth.sindhi', None, None, 'the Saindhava house from Sind', '出自信德之辛达瓦家族', 'disputed')])
if NAW:
    basic(NAW, [('place.jamnagar', None, None, 'Nawanagar (Jamnagar)', '纳瓦讷格尔（贾姆讷格尔）')], [(HIN, None, None, 'Hindu Jams', '印度教贾姆', 'probable')],
          [(GUJL, None, None, 'Gujarati', '古吉拉特语', 'probable'), (KUT, None, None, 'Kutchi of the Jadeja court', '贾德贾宫廷之库奇语', 'disputed')],
          [('eth.sindhi', None, None, 'the Jadeja house of the Samma tribe', '萨马部之贾德贾家族', 'disputed')], gnote=('Hereditary kings (jam)', '世袭国王（贾姆）'))
basic(JUN, [('place.junagadh', None, None, 'Junagadh', '朱纳格特')], [(SUN, None, None, 'Sunni Islam of the nawabs over a Hindu majority', '纳瓦卜之逊尼派伊斯兰教，臣民多为印度教徒', 'probable')],
      [(PER, None, None, 'Persian', '波斯语', 'probable'), (GUJL, None, None, 'Gujarati', '古吉拉特语', 'probable')], [('eth.pashtun', None, None, 'the Babi house (Pashtun)', '巴比家族（普什图）', 'probable')], gnote=('Hereditary nawabs', '世袭纳瓦卜'))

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
EVS = []
E = EVS.append
EX = dict(start_precision='exact', end_precision='exact')
# existing events checked: E02105 (Gujarat's settlement of the Khandesh succession), E01992 (Hushang Shah's siege of Gwalior), E01922 (Alauddin Khalji's conquest of Gujarat)
d.link_event('E01922', CHU, 'affected', 'start' if A2 else 'phase', source='enwiki;chi3_gujarat')
# Valabhi
E(ev('Eran inscription of Bhanugupta', '巴努笈多之埃兰铭文', 'evt.battle', 510, 510, [(VAL, 'party', ''), (GUP, 'party', '')],
     'Bhanugupta and his chief Goparaja fought a great battle against the "Maittras", thought to be the Maitrakas of Valabhi (reading not certain).', '巴努笈多及其首领戈波罗阇与“迈特罗”大战，一般认为即伐腊毗之迈特拉卡（读法未定）。', src='enwiki', certainty='disputed'))
E(ev('Harsha\'s war with Valabhi', '戒日王与伐腊毗之战', 'evt.war', 630, 641, [(VAL, 'party', '')],
     'Harsha of Kannauj fought Valabhi; Dhruvasena II took refuge with Dadda II of Lata, then married Harsha\'s daughter and acknowledged his overlordship until Harsha\'s death (647).', '曲女城戒日王与伐腊毗交战；杜鲁婆犀那二世避难于罗吒之达陀二世，后娶戒日王之女并承认其宗主，至戒日王卒（647年）。', src='enwiki;majumdar_chron_guj', certainty='disputed'))
E(ev('Arab invasion of Gujarat (c. 735)', '阿拉伯入侵古吉拉特（约735年）', 'evt.invasion', 735, 736, [(VAL, 'affected', ''), (UMA, 'party', ''), (BCH, 'party', '')],
     'The army of Junaid, governor of Sind, overran the Saindhavas, Saurashtra and the Gurjaras and was routed by the Lata Chalukya Avanijanashraya Pulakeshin at Navsari; Jayabhata IV of Lata fought the Arabs at Valabhi.', '信德总督朱奈德之军席卷辛达瓦、索拉什特拉与瞿折罗，于瑙萨里为罗吒遮娄其之阿婆尼阇那室罗耶·补罗稽舍所败；罗吒之阇耶跋吒四世于伐腊毗抗阿拉伯人。', src='enwiki;majumdar_chron_guj'))
E(ev('Arab expedition to Barada (776)', '阿拉伯远征巴拉达（776年）', 'evt.invasion', 776, 776, [(VAL, 'affected', 'end'), (ABB, 'party', ''), (SAI, 'party', 'start')],
     'An Abbasid fleet from Sind took a town on the Barada coast but withdrew after an epidemic; Maitraka rule ended with this second expedition (Majumdar), and the Saindhava Agguka I claimed a victory.', '阿拔斯舰队自信德取巴拉达沿海一城，因疫撤退；迈特拉卡统治随此第二次远征而终（马俊达尔），辛达瓦之阿古卡一世宣称获胜。', src='enwiki;majumdar_chron_guj', certainty='disputed'))
# Chudasama
E(ev('Mularaja\'s war with Graharipu', '穆拉罗阇与格拉哈里普之战', 'evt.war', 979, 980, [(CHA, 'party', ''), (CHU, 'party', '')],
     'The Chaulukya Mularaja attacked Graharipu of Vamanasthali to protect the pilgrims to Prabhasa and defeated him; Laksha of Kutch fell on Graharipu\'s side (Hemachandra).', '遮娄其之穆拉罗阇为保护往钵罗婆娑之朝圣者攻瓦马纳斯塔利之格拉哈里普并败之；库奇之拉克沙战死于格拉哈里普一方（赫摩旃陀罗）。', src='enwiki', certainty='disputed'))
E(ev('Jayasimha Siddharaja\'s conquest of Saurashtra', '阇耶僧诃·悉陀罗阇征服索拉什特拉', 'evt.annexation', 1113, 1115, [(CHA, 'party', ''), (CHU, 'affected', 'end' if A2 else 'phase')],
     'Jayasimha Siddharaja took Junagadh and imprisoned (or killed) the Chudasama Khengara; he appointed Sajjana governor of Girnar and took the name Giridurgamalla.', '阇耶僧诃·悉陀罗阇取朱纳格特，囚（或杀）朱达萨马之肯加拉；任萨贾纳为吉尔纳尔总督，号“山堡之勇士”。', src='enwiki', certainty='disputed'))
E(ev('Conquest of Junagadh', '朱纳格特之征服', 'evt.annexation', 1467, 1470, [(GUJ, 'party', ''), (CHU, 'affected', 'end')],
     'Mahmud Begada\'s three campaigns against Mandalika III ended with the surrender of Girnar on 4 December 1470; Mandalika was converted to Islam and Junagadh was renamed Mustafabad.', '马哈茂德·贝加达三征曼达利卡三世，1470年12月4日吉尔纳尔投降；曼达利卡改宗伊斯兰教，朱纳格特更名穆斯塔法巴德。', src='enwiki;chi3_gujarat', start_precision='exact', end_precision='exact'))
E(ev('Muhammad bin Tughluq\'s capture of Girnar', '穆罕默德·本·图格鲁克取吉尔纳尔', 'evt.siege', 1350, 1350, [(DEL, 'party', ''), (CHU, 'affected', '')],
     'Pursuing the rebel Taghi into Saurashtra, Muhammad bin Tughluq took Girnar and made the Chudasama king pay tribute.', '穆罕默德·本·图格鲁克追叛将塔吉入索拉什特拉，取吉尔纳尔并令朱达萨马王纳贡。', src='enwiki', certainty='disputed'))
# Cutch
E(ev('Khengarji I\'s reunion of Kutch', '肯加尔吉一世重新统一库奇', 'evt.unification', 1548, 1549, [(CUT, 'party', 'start' if A3 else 'phase'), (GUJ, 'party', '')],
     'With Morvi and an army from the Gujarat sultan, Khengarji I drove Jam Rawal out of Kutch and united the country with his capital at Bhuj; Jam Rawal went on to found Nawanagar.', '肯加尔吉一世得古吉拉特苏丹所授莫尔维与兵，逐贾姆·拉瓦尔出库奇，统一全境，都普杰；贾姆·拉瓦尔转而建纳瓦讷格尔。', src='enwiki;eb1911_cutch'))
E(ev('Mughal invasion of Kutch (1719)', '莫卧儿入侵库奇（1719年）', 'evt.invasion', 1719, 1719, [(MUG, 'party', ''), (CUT, 'party', '')],
     'The Mughal viceroy of Gujarat invaded Kutch under Deshalji I; with the help of Naga ascetics the Kutch army defeated him.', '德沙尔吉一世时莫卧儿古吉拉特总督入侵库奇；库奇军得那迦苦行者之助击败之。', src='enwiki', start_precision='exact', end_precision='exact'))
E(ev('Kalhora invasions of Kutch', '卡尔霍拉入侵库奇', 'evt.war', 1762, 1765, [(CUT, 'party', 'phase')],
     'Mian Ghulam Shah Kalhoro of Sind invaded Kutch twice; the battle of Jara cost the Kutch army heavily and Godji II ceded border districts, returned after a marriage alliance (1770).', '信德之米安·古拉姆·沙·卡尔霍罗两度入侵库奇；贾拉之战库奇军损失惨重，戈德吉二世割边境诸区，联姻后（1770年）归还。', src='enwiki;eb1911_cutch'))
E(ev('Confinement of Rayadhan III', '拉亚丹三世被禁', 'evt.coup', 1786, 1786, [(CUT, 'party', 'phase')],
     'Meghji Seth of Anjar, Dosal Ven and Fateh Muhammad confined the erratic Rayadhan III; a council of twelve ruled for the minor Prithvirajji, with Fateh Muhammad in charge.', '安贾尔之梅格吉·塞特、多萨尔·文与法塔赫·穆罕默德禁锢行事无常之拉亚丹三世；十二人议会为幼主普里特维拉杰吉执政，法塔赫·穆罕默德主事。', src='enwiki;eb1911_cutch', start_precision='exact', end_precision='exact'))
E(ev('British expedition to Kutch (1815–1819)', '英国远征库奇（1815—1819年）', 'evt.war', 1815, 1819, [(CUT, 'affected', 'end')],
     'A British and Gaekwad force defeated the Kutch army near Bhadreswar and occupied Anjar (December 1815); after the treaty of 1816 failed, the British deposed Rao Bharmalji II and raised his infant son Deshalji II under a regency headed by the resident (1819).', '英国与盖克瓦德联军于巴德雷斯瓦尔附近败库奇军并占安贾尔（1815年12月）；1816年条约失效后，英国废拉奥·巴尔马尔吉二世，立其幼子德沙尔吉二世，由驻扎官主持摄政（1819年）。', src='enwiki;eb1911_cutch', start_precision='exact', end_precision='exact'))
# Gujarat
E(ev('Tatar Khan\'s proclamation', '塔塔尔汗称王', 'evt.coup', 1403, 1404, [(GUJ, 'party', ''), (DEL, 'affected', '')],
     'Zafar Khan\'s son Tatar Khan imprisoned his father at Asawal and proclaimed himself Sultan Muhammad Shah to march on Delhi, but was poisoned on the way; Zafar Khan was restored.', '扎法尔汗之子塔塔尔汗囚其父于阿萨瓦尔，自称苏丹穆罕默德沙欲进军德里，途中被毒杀；扎法尔汗复位。', src='enwiki;chi3_gujarat', start_precision='exact', end_precision='exact'))
E(ev('Muzaffar Shah I\'s invasion of Malwa', '穆扎法尔沙一世入侵摩腊婆', 'evt.invasion', 1407, 1408, [(GUJ, 'party', ''), (MAL, 'affected', '')],
     'Accusing Hoshang Shah of poisoning his father, Muzaffar Shah I besieged him in Dhar, took him prisoner and set a governor over Malwa; the Malwa nobles rose and Hoshang was restored (1408).', '穆扎法尔沙一世指霍尚沙毒杀其父，围之于达尔，俘之并设总督治摩腊婆；摩腊婆贵族起事，霍尚沙复位（1408年）。', src='enwiki;chi3_gujarat;campbell_valabhi', start_precision='exact', end_precision='exact'))
E(ev('Mahmud Begada\'s conquest of Champaner', '马哈茂德·贝加达征服钱帕内尔', 'evt.siege', 1482, 1484, [(GUJ, 'party', '')],
     'After a siege of about two years Mahmud Begada stormed Pavagadh and Champaner (21 November 1484) and made the town his capital, Muhammadabad.', '马哈茂德·贝加达围攻约两年后攻克帕瓦加德与钱帕内尔（1484年11月21日），立为都城穆罕默达巴德。', src='enwiki;chi3_gujarat', end_precision='exact'))
E(ev('Battle of Diu (1509)', '第乌海战（1509年）', 'evt.battle', 1509, 1509, [(GUJ, 'party', ''), (POR, 'party', '')],
     'The Portuguese fleet of Francisco de Almeida destroyed the combined fleet of Gujarat, the Mamluks and the Zamorin off Diu, opening Portuguese control of the Arabian Sea.', '阿尔梅达之葡萄牙舰队于第乌外海摧毁古吉拉特、马穆鲁克与扎莫林之联合舰队，葡萄牙由此控制阿拉伯海。', src='enwiki', start_precision='exact', end_precision='exact'))
E(ev('Rana Sanga\'s invasion of Gujarat', '拉纳·桑加入侵古吉拉特', 'evt.invasion', 1520, 1520, [(MEW, 'party', ''), (GUJ, 'affected', '')],
     'Rana Sanga of Mewar invaded Gujarat in support of the Idar ruler and plundered the sultan\'s treasuries.', '梅瓦尔之拉纳·桑加为支持伊达尔君主入侵古吉拉特，劫掠苏丹府库。', src='enwiki', certainty='probable'))
E(ev('Bahadur Shah\'s conquest of Malwa', '巴哈杜尔沙征服摩腊婆', 'evt.annexation', 1531, 1531, [(GUJ, 'party', ''), (MAL, 'affected', 'end')],
     'Bahadur Shah of Gujarat took Mandu on 25 May 1531; Mahmud Shah II surrendered and Malwa was annexed to Gujarat.', '古吉拉特之巴哈杜尔沙于1531年5月25日取曼杜；马哈茂德沙二世投降，摩腊婆并入古吉拉特。', src='enwiki;eb1911_malwa', start_precision='exact', end_precision='exact'))
E(ev('Humayun\'s campaign in Gujarat', '胡马雍征古吉拉特', 'evt.invasion', 1535, 1536, [(MUG, 'party', ''), (GUJ, 'affected', '')],
     'Humayun routed Bahadur Shah at Mandsaur, took Mandu and stormed Champaner (1535); Bahadur fled to Diu and recovered the mainland after the Mughals withdrew (1536).', '胡马雍于曼德索尔击溃巴哈杜尔沙，取曼杜并攻克钱帕内尔（1535年）；巴哈杜尔逃往第乌，莫卧儿撤退后收复本土（1536年）。', src='enwiki;chi3_gujarat', start_precision='exact', end_precision='exact'))
E(ev('Death of Bahadur Shah of Gujarat', '古吉拉特巴哈杜尔沙之死', 'evt.assassination', 1537, 1537, [(GUJ, 'affected', 'phase'), (POR, 'party', '')],
     'Bahadur Shah was killed on 13 February 1537 aboard a Portuguese ship off Diu while negotiating with the governor Nuno da Cunha.', '1537年2月13日巴哈杜尔沙于第乌外海与葡萄牙总督努诺·达·库尼亚谈判时于葡船上被杀。', src='enwiki', start_precision='exact', end_precision='exact'))
E(ev('Akbar\'s conquest of Gujarat', '阿克巴征服古吉拉特', 'evt.annexation', 1572, 1573, [(MUG, 'party', ''), (GUJ, 'affected', 'end')],
     'Akbar marched on Ahmedabad (1572), received the submission of Muzaffar Shah III and, after a rapid march to crush a revolt (1573), made Gujarat a Mughal subah.', '阿克巴进军艾哈迈达巴德（1572年），受穆扎法尔沙三世之降，又急行军平定叛乱（1573年），以古吉拉特为莫卧儿之一省。', src='enwiki', start_precision='exact', end_precision='exact'))
# Malwa
E(ev('Mahmud Khalji\'s seizure of the throne', '马哈茂德·卡尔吉夺位', 'evt.coup', 1436, 1436, [(MAL, 'party', 'phase')],
     'Mahmud Khan poisoned Sultan Muhammad Shah, deposed his young son Masud and took the throne on 14 May 1436, founding the Khalji house of Malwa.', '马哈茂德汗毒杀苏丹穆罕默德沙，废其幼子马苏德，于1436年5月14日即位，开摩腊婆卡尔吉家族。', src='enwiki;campbell_valabhi', start_precision='exact', end_precision='exact'))
E(ev('Battle of Gagron', '加格龙之战', 'evt.battle', 1519, 1519, [(MEW, 'party', ''), (MAL, 'party', '')],
     'Rana Sanga of Mewar defeated Mahmud Shah II and his Gujarati allies, took him prisoner and later released him; much of Malwa passed to Medini Rai as Sanga\'s vassal.', '梅瓦尔之拉纳·桑加败马哈茂德沙二世及其古吉拉特盟军，俘而后释之；摩腊婆大部归桑加之附庸梅迪尼·赖。', src='enwiki'))
E(ev('Sher Shah\'s conquest of Malwa', '舍尔沙征服摩腊婆', 'evt.annexation', 1542, 1542, [(SUR, 'party', ''), (QAD, 'affected', 'end')],
     'Sher Shah Suri marched into Malwa; Qadir Shah submitted at Sarangpur and then fled to Gujarat, and Shujaat Khan was made governor.', '舍尔沙·苏尔进军摩腊婆；卡迪尔沙于萨朗布尔归顺后逃往古吉拉特，舒贾特汗任总督。', src='enwiki;campbell_valabhi', start_precision='exact', end_precision='exact'))
E(ev('Battle of Sarangpur (1561)', '萨朗布尔之战（1561年）', 'evt.battle', 1561, 1561, [(MUG, 'party', ''), (BAZ, 'party', '')],
     'Akbar\'s generals Adham Khan and Pir Muhammad defeated Baz Bahadur on 29 March 1561 and took Mandu; Rupmati poisoned herself.', '阿克巴之将阿德姆汗与皮尔·穆罕默德于1561年3月29日败巴兹·巴哈杜尔并取曼杜；鲁普玛蒂服毒自尽。', src='enwiki;campbell_valabhi', start_precision='exact', end_precision='exact'))
E(ev('Mughal conquest of Malwa', '莫卧儿征服摩腊婆', 'evt.annexation', 1562, 1562, [(MUG, 'party', ''), (BAZ, 'affected', 'end')],
     'After Baz Bahadur had driven out Pir Muhammad with the help of Khandesh and Berar, Akbar\'s second army under Abdullah Khan defeated him and made Malwa a subah.', '巴兹·巴哈杜尔借坎德什与贝拉尔之助逐皮尔·穆罕默德后，阿克巴所遣阿卜杜拉汗之第二路军败之，以摩腊婆为一省。', src='enwiki;eb1911_malwa', start_precision='exact', end_precision='exact'))
# Kathiawar adds
E(ev('Battle of Bhuchar Mori', '布查尔莫里之战', 'evt.battle', 1591, 1591, [(MUG, 'party', ''), (NAW, 'party', 'phase')],
     'The Mughal governor Mirza Aziz Koka defeated the Kathiawar forces led by Jam Sataji of Nawanagar, who had sheltered the fugitive Muzaffar Shah III of Gujarat.', '莫卧儿总督米尔扎·阿齐兹·科卡击败纳瓦讷格尔贾姆·萨塔吉所率卡提阿瓦诸军——后者曾庇护流亡之古吉拉特穆扎法尔沙三世。', src='enwiki', start_precision='exact', end_precision='exact'))
E(ev('Mughal occupation of Nawanagar (1664)', '莫卧儿占领纳瓦讷格尔（1664年）', 'evt.annexation', 1664, 1664, [(MUG, 'party', ''), (NAW, 'affected', 'end')],
     'The Mughal governor of Gujarat expelled the usurper Raisinhji and annexed Nawanagar as Islamnagar until Tamachi was restored (1673).', '莫卧儿古吉拉特总督逐篡位者赖辛吉，兼并纳瓦讷格尔，称伊斯兰纳格尔，至塔马吉复位（1673年）。', src='enwiki', certainty='disputed'))
E(ev('Walker Settlement', '沃克协议', 'evt.treaty', 1807, 1807, [(NAW, 'party', 'end'), (JUN, 'party', 'end')],
     'Colonel Alexander Walker, for the East India Company and the Gaekwad, settled the tribute of the Kathiawar chiefs under Company guarantee, ending their wars and their independence in foreign affairs.', '亚历山大·沃克上校代表东印度公司与盖克瓦德，以公司担保确定卡提阿瓦诸首领之贡额，终止其互战与对外自主。', src='enwiki;eb1911_kathiawar_states', start_precision='exact', end_precision='exact'))
if A7:
    E(ev('Sher Khan Babi\'s declaration of independence', '舍尔汗·巴比宣布独立', 'evt.independence', 1748, 1748, [(JUN, 'party', 'start'), (MUG, 'affected', '')],
         'Sher Khan Babi, the Mughal deputy faujdar of Sorath, made himself independent nawab of Junagadh as Bahadur Khan I.', '莫卧儿索拉特副驻军官舍尔汗·巴比自立为朱纳格特纳瓦卜，号巴哈杜尔汗一世。', src='enwiki', certainty='disputed'))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Gurjaras of Lata (Nandipuri)', '罗吒之瞿折罗（难陀补利）', 580, 738, 'i5_v3', BCH,
   'The Gurjara house of Dadda I–III and Jayabhata I–IV in south Gujarat (Nandipuri, Bharuch), dated by Kalachuri-era grants; feudatories in turn of the Kalachuris and the Badami Chalukyas who styled themselves samantas; Dadda II\'s shelter of a Valabhi king and Jayabhata IV\'s fight with the Arabs at Valabhi were on behalf of or beside their overlords; no lasting independent period (R1 a) (S151 C056, recorded in S165)',
   '南古吉拉特（难陀补利、巴鲁奇）达陀一至三世与阇耶跋吒一至四世之瞿折罗家族，以迦拉丘里纪元施地文书定年；先后为迦拉丘里与巴达米遮娄其之藩属，自称藩臣；达陀二世庇护伐腊毗君主及阇耶跋吒四世于伐腊毗抗阿拉伯人，皆为宗主或与宗主并肩；无持续独立时期（R1 a）（S151 C056，S165记录）', src='enwiki;majumdar_chron_guj')
XC('Chalukyas of Lata (Navasarika) and the Garulakas', '罗吒（瑙萨里）之遮娄其与加鲁拉卡', 600, 760, 'i5_v3', BCH,
   'The Chalukya governors of Navasarika (Dharashraya Jayasimha, Avanijanashraya Pulakeshin), a branch installed by the Badami kings, and the Garulaka chiefs of Dwarka and Palitana, who acknowledged Valabhi; Pulakeshin\'s victory over the Arabs at Navsari (738–739) was won as a Chalukya governor (R1 a: V3) (S151 C057, recorded in S165)',
   '瑙萨里之遮娄其总督（陀罗室罗耶·阇耶僧诃、阿婆尼阇那室罗耶·补罗稽舍），为巴达米诸王所立之支系，及承认伐腊毗之德瓦尔卡与帕利塔纳加鲁拉卡首领；补罗稽舍于瑙萨里败阿拉伯人（738—739年）系以遮娄其总督身份（R1 a：V3）（S151 C057，S165记录）', src='enwiki;majumdar_chron_guj')
if A5:
    XC('Saindhava dynasty (Ghumli)', '辛达瓦王朝（古姆利）', 735, 920, 'i5_v3', PRA,
       'The Saindhava (Jayadratha) kings of western Saurashtra at Bhutambilika (Ghumli), known from nine copper plates (G. E. 513–596, 832–916): allies of the Maitrakas at first and then feudatories of the Pratiharas (Altekar), styling themselves mahasamanta and mahasamantadhipati in their own grants; Agguka I\'s claimed victory over the Arab fleet (c. 776) is the only war on record, and no grant without the feudatory titles is known (R1 a: V3; S165 D5 a) (S151 C081 test, recorded in S165)',
       '西索拉什特拉布塔姆比利卡（古姆利）之辛达瓦（阇耶陀罗陀）诸王，见于九件铜板（笈多纪元513—596年，832—916年）：初为迈特拉卡之盟友，后为普拉蒂哈拉之藩属（阿尔特卡尔），于自身施地文书中自称大藩臣与大藩臣之主；阿古卡一世宣称击败阿拉伯舰队（约776年）为唯一战事记载，未见不带藩属称号之施地文书（R1 a：V3；S165 D5 a）（S151 C081检验，S165记录）', src='enwiki;altekar_ei26_saindhava')
if not A6:
    XC('Nawanagar State', '纳瓦讷格尔土邦', 1540, 1807, 'filter', GUJ,
       'The Jadeja Jams of Halar at Nawanagar (founded 1540): one of the Kathiawar talukas under the I6 filter (R3 a); its rule did not reach beyond Halar and its junior Jadeja houses were brotherhood, not dependants, so F3 is not met (S165 D6 b) (S151 C178 test, recorded in S165)',
       '纳瓦讷格尔之哈拉尔贾德贾贾姆诸王（1540年建城）：I6筛选下卡提阿瓦诸塔卢卡之一（R3 a）；其统治未越出哈拉尔，贾德贾诸幼支为宗亲而非属家，故不符F3（S165 D6 b）（S151 C178检验，S165记录）', src='enwiki;eb1911_kathiawar_states')
XC('Bhavnagar (Gohil state of Sihor and Bhavnagar)', '珀万纳格尔（锡霍尔与珀万纳格尔之戈希尔国）', 1260, 1807, 'filter', GUJ,
   'The Gohil Rajputs of Gohilwad, settled about 1260, with successive seats at Sejakpur, Umrala, Sihor and Bhavnagar (founded by Bhavsinhji, 1723); the state grew from a small chieftainship under Bhavsinhji (1703–1764) and Vakhatsinhji, whose conquests of Koli and Kathi lands, Chital, Talaja, Mahuva and Kundla came mainly after 1793, less than the 25 years F3 requires before the Walker Settlement (1807) (R3 a: filter) (S151 C178 test, recorded in S165)',
   '戈希尔瓦德之戈希尔拉杰普特，约1260年定居，先后驻塞贾克布尔、乌姆拉拉、锡霍尔与珀万纳格尔（巴夫辛吉1723年所建）；巴夫辛吉（1703—1764年）与瓦卡特辛吉时由小酋邦渐大，后者征服科利与卡提之地及奇塔尔、塔拉贾、马胡瓦、昆德拉主要在1793年后，至沃克协议（1807年）不足F3所需之25年（R3 a：筛除）（S151 C178检验，S165记录）', src='enwiki;eb1911_kathiawar_states')
XC('Gondal (Jadeja state)', '贡达尔（贾德贾国）', 1634, 1807, 'filter', GUJ,
   'The Jadeja Thakurs of Gondal from Kumbhoji I (1634), a junior house of the Nawanagar Jadejas; Kumbhoji II (1752–1789) acquired the neighbouring parganas of Dhoraji, Upleta, Sarai and Patanvav and helped the nawab of Junagadh against the Kolis, but held no other taluka as a dependant and ruled no land well beyond its own country (R3 a: F3 not met) (S151 C178 test, recorded in S165)',
   '贡达尔之贾德贾塔库尔，自昆博吉一世（1634年）起，为纳瓦讷格尔贾德贾之幼支；昆博吉二世（1752—1789年）取邻近之多拉吉、乌普莱塔、萨赖与帕坦瓦夫诸县，并助朱纳格特纳瓦卜平科利，然未以他塔卢卡为属家，亦未统治远超本土之地（R3 a：不符F3）（S151 C178检验，S165记录）', src='enwiki;eb1911_kathiawar_states')
XC('Other Kathiawar talukas (about 200)', '卡提阿瓦其他诸塔卢卡（约200个）', 1400, 1807, 'filter', GUJ,
   'The Rajput, Kathi and Muslim chiefships of Kathiawar (Jhalavad, Porbandar of the Jethwas, Morvi, Dhrangadhra, Palitana, Wadhwan, Gohilwad and others), about 200 at once and 193 in 1901: below the I6 filter (R3 a, F1 with F3 alone); none held other talukas as dependants for about 25 years before the Walker Settlement (1807) except the states tested in S165 (S151 C179, one row)',
   '卡提阿瓦之拉杰普特、卡提与穆斯林酋邦（贾拉瓦德、杰特瓦之波尔班达尔、莫尔维、德朗加德拉、帕利塔纳、瓦德万、戈希尔瓦德等），同时约200个，1901年为193个：低于I6筛选（R3 a，F1仅以F3）；除S165所检验诸国外，沃克协议（1807年）前无一以他塔卢卡为属家达约25年（S151 C179，一行）', src='enwiki;eb1911_gujarat')

# ------------------------------------------------------------------ 9. flags (§7c, strict): none recorded (see notes/scripts/s165_flag_check.py)

# ------------------------------------------------------------------ 10. administrations (W10): the land of every batch polity passed to a polity in the data
# (Valabhi's land to the Saindhavas and the Chavdas, not in the data or recorded; Gujarat, Malwa, Cutch and the Kathiawar states to the
# Mughals, the Sur Empire and the Company, the last in G04's British India rows), so no row is added here; the Chudasama dependency gap
# is under the Chaulukya dynasty (P01374) in the data, and the Nawanagar gap under the Mughal Empire (P00782).

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-15)
d.set_crosswalk(VAL, 'Maitraka Dynasty', relation='same', wikidata='Q6737189',
                note_en=f'Snapshots 476–731 (144.8–303.5 thousand km²; 303.5 from 656, including Lata and Malwa); this polity {VAL_S}–776 (date_check: the polygons stop at 731)',
                note_zh=f'快照476—731年（14.48—30.35万平方公里；656年起30.35万，含罗吒与摩腊婆）；本政权{VAL_S}—776年（date_check：多边形止于731年）', source='cliopatria')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #8 Mughal Empire
RSRC = {VAL: 'enwiki;majumdar_chron_guj;campbell_valabhi', CHU: 'enwiki;chi3_gujarat', CUT: 'enwiki;eb1911_cutch', GUJ: 'enwiki;chi3_gujarat;eb1911_gujarat',
        MAL: 'enwiki;campbell_valabhi;eb1911_malwa', QAD: 'enwiki;campbell_valabhi', BAZ: 'enwiki;campbell_valabhi', JUN: 'enwiki;eb1911_kathiawar_states'}
if SAI:
    RSRC[SAI] = 'enwiki;altekar_ei26_saindhava'
if NAW:
    RSRC[NAW] = 'enwiki;eb1911_kathiawar_states'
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
print('S165 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
