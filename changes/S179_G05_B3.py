"""S179 — S3-G05-B3: Islamic Transoxiana and Khorasan, 786–1231. PROPOSED 2026-11-16 (awaiting Xuhui's decisions).
Report notes/sessions/2026-11-16-S179-G05-B3.md. Template: changes/S178_G05_B2.py. Central and North Asia Rules R1–R7 a (standards v1.50).

Batch (S176 plan): Ghurid dynasty (P00323), Samanid Empire (P00329), Ghaznavid Empire (P00433), Kara-Khanid Khanate (P00336),
Western Kara-Khanid Khanate (P01367), Qara Khitai (P00515), Khwarazmian Empire (P00492). No adds. Tested and recorded: the Banijurids,
the Farighunids of Guzgan, the Simjurids and the Muhtajids of Chaghaniyan. Administrations (W10): none needed (every end and gap passes
the land to a polity in the data).

Switches (recommendation first; see the report):
  D1 Ghurid start: 'a' 1148, Sayf al-Din Suri's war on Ghazna, the first war of the Shansabanids on their own account against their
     overlord; before it they were "bound to the Ghaznavids and Seljuks for about 150 years" in "loose vassalage" (Iranica), one chief
     among several in Ghur; nominal start c. 1011, traditional (nominal) start 8th century (Amir Banji) | 'b' 1011, Mahmud's conquest
     of Ghur: the chiefs invested by the Ghaznavids and Seljuks counted as tributaries that kept their own succession and troops.
  D2 Samanid start: 'a' 875 (legacy): Nasr I invested by the caliph with all Transoxiana after the fall of the Tahirids; the brothers'
     governorships from 819 were appointments under the Tahirid governors (V1); nominal start 819 | 'b' 819 (enwiki, Cliopatria
     family): the four sons of Asad appointed governors.
  D3 Ghaznavid start: 'a' 977 (legacy): Sabuktigin, raised by the Ghazna garrison and confirmed by the Samanids (investiture), made his
     own wars against the Hindu Shahis and Qusdar | 'b' 999: Mahmud's independence, when he set the caliph's name in place of the
     Samanids' (Sabuktigin "did not consider his dynasty as independent", enwiki; Iranica: he put the Samanids' names on his coins).
  D4 Kara-Khanid start: 'a' c. 942, Satuq Bughra Khan, the first khan known from more than legend (Iranica: the early history "a
     subject of conjecture", the link with the Turks of 840 "far from being certain"); traditional (nominal) start 840 (Bilge Kül
     Qadir Khan in Pritsak's reconstruction) | 'b' 840 (legacy), certainty disputed.
  D5 Eastern Kara-Khanid end: 'a' c. 1205, the death of the last reigning khan of Kashgar "without a successor" after the revolt
     suppressed by the Qara Khitai (Iranica); nominal end 1211 (the hostage prince released by Kuchlug and murdered) | 'b' 1211
     (legacy), Abu'l-Fath Muhammad counted as khan 1205–1211.

Run from the repo root:  python changes/S179_G05_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5')
SW = {k: os.environ.get(f'S179_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4, A5 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S179')
DATE = '2026-11-16'
W = 'enwiki'
CA, SA, WA = 'reg.central_asia', 'reg.south_asia', 'reg.west_asia'
GHU, SMN, GHZ, KKH, WKK, QKH, KHZ = 'P00323', 'P00329', 'P00433', 'P00336', 'P01367', 'P00515', 'P00492'
B3 = (GHU, SMN, GHZ, KKH, WKK, QKH, KHZ)
ABB, TAH, SAF, HSH, SEL, MONG, DEL, LIAO, QOCHO, KHOT, KAR, MULT = (
    'P00313', 'P00331', 'P00350', 'P00332', 'P00471', 'P00561', 'P00562', 'P00390', 'P00340', 'P01473', 'P01787', 'P00351')
TAG = ('S3-G05-B3 (S179): ', 'S3-G05-B3（S179）：')
CLIO = 'cliopatria'
IR_GHU, IR_GHZ, IR_ILK, IR_QK, IR_ATS, ARCH = ('iranica_ghurids', 'iranica_ghaznavids', 'iranica_ilak_khanids', 'iranica_qara_ketay',
                                               'iranica_atsiz', 'archnet_samanid')
GH0 = 1148 if A1 else 1011        # Ghurid start
SM0 = 875 if A2 else 819          # Samanid start
GZ0 = 977 if A3 else 999          # Ghaznavid start
KK0 = 942 if A4 else 840          # Kara-Khanid start
KK1 = 1205 if A5 else 1211        # Eastern Kara-Khanid end

# ------------------------------------------------------------------ sources
for args in [
        (IR_GHU, 'Encyclopaedia Iranica, "Ghurids" (C. E. Bosworth; read through the web-fetch tool)', 'https://iranicaonline.org/articles/ghurids', DATE,
         'Read: Ghaznavid raids under Mahmud and Masʿud brought Islam and "loose vassalage"; the Shansabanids were "one amongst several chieftains", petty rulers of Mandesh; Ibrahim b. Masʿud set up Muhammad b. ʿAbbas as chief; ʿEzz-al-Din Hosayn (1100–1146) became Sanjar\'s vassal after his raid of 1107–1108, sending mail coats and dogs as tribute; Sayf-al-Din Suri (1146) shared out his lands with his brothers and was killed after his attack on Ghazna; ʿAlaʾ-al-Din Hosayn sacked Ghazna and Bost (1149–1150), styled himself al-solṭān al-moʿaẓẓam and "aspired to cast off his subordination to the Saljuqs"; Sanjar defeated him in 1152; the Khwarazmshah deposed the last Ghurid sultan at Firuzkuh in 1215.'),
        (IR_GHZ, 'Encyclopaedia Iranica, "Ghaznavids" (C. E. Bosworth; read through the web-fetch tool)', 'https://www.iranicaonline.org/articles/ghaznavid', DATE,
         'Read: Alptigin ruled Ghazna as a nominal Samanid vassal from c. 962; Sebüktigin governed Ghazna for twenty years until 997 and struck coins with the Samanids\' names; Mahmud\'s rule broke from Samanid authority in 999 and the caliph al-Qader legitimised his independent power; Dandanqan (1040) lost Khorasan; Bahramshah took the throne with Sanjar\'s aid (1117) and paid a heavy tribute; Ghazna was lost to Oghuz adventurers c. 1160; Khosrow Malek surrendered Lahore in 1186.'),
        (IR_ILK, 'Encyclopaedia Iranica, "Ilak-khanids" (Michal Biran, 2004; read through the web-fetch tool)', 'https://iranicaonline.org/articles/ilak-khanids', DATE,
         'Read: the origin is "a highly debated issue"; Pritsak\'s link with the nomads fought by the Samanids in 840 and 893 is "far from being certain"; Satoq Boghra Khan (d. c. 955) was the first Qara-khanid to embrace Islam; the eastern khaqan (Arslan Qara Khaqan, Kashgar and Balasagun) was theoretically superior; Transoxiana taken in 999; division c. 1040; Malik-Shah made the western khanate a Seljuq vassal (1089); the Qara Khitai took Balasagun in 1134 and degraded the eastern khan to Ileg Torkmen, installed Ebrahim as western khan after Qatwan (1141); the khan of Kashgar died in 1205 without a successor, and a prince released by Kuchlug in 1211 was murdered; ʿOthman surrendered to the Khwarazmshah in 1209–1210 and was executed in 1212.'),
        (IR_QK, 'Encyclopaedia Iranica, "Qarā Ḵeṭāy" (read through search extracts)', 'https://iranicaonline.org/articles/qara-ketay', DATE,
         'Read: in 1124 Yelü Daši, having made away with two generals of Emperor Tianzuo, proclaimed himself king (wang) and abandoned the emperor\'s forces (Biran 2005, pp. 19–26); after crossing the Gobi he adopted the title Gurkhan as a symbol of sovereignty.'),
        (IR_ATS, 'Encyclopaedia Iranica, "Atsïz Ḡarčaʾī" (C. E. Bosworth; read through a search extract)', 'https://www.iranicaonline.org/?p=6174', DATE,
         'Read: in 1141 the Qara Ḵiṭay inflicted a sharp defeat on Sanjar at the Qaṭvān steppe; the power of the Khwarazmshahs was still largely confined to Khwarazm and Atsïz was paying tribute to the Qara Ḵiṭay, but he laid the foundations for his successors\' expansion.'),
        (ARCH, 'Archnet, "Timeline: Samanid {819–999}" (read through a search extract)', 'https://next.archnet.org/collections/2371', DATE,
         'Read: under al-Maʾmun the four sons of Asad were appointed governors; in 875 (261 AH) Nasr was appointed governor of Transoxiana with its capital at Samarqand by the caliph al-Muʿtamid; Ismail paid lip service to the caliph, never forwarding tribute to Baghdad.')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)

T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
d.set_term('places', 'place.firozkoh', en='Firozkoh', zh='菲罗兹科赫', modern_en='Jam (Ghor)', modern_zh='贾姆（古尔）', country='AFG',
           lat='34.39656', lon='64.51606', wikidata='Q7856199', source=W,
           note_en='Summer capital of the Ghurids in Ghur, usually identified with the site of the Minaret of Jam (hand point at the minaret)',
           note_zh='古尔王朝之夏都，在古尔，一般比定于贾姆宣礼塔遗址（手工坐标取宣礼塔）',
           reason='S179: the legacy entry gave Ahangaran (Uzbekistan) as the modern place; Firozkoh lay in Ghur (enwiki "Firozkoh", "Minaret of Jam")')

# ------------------------------------------------------------------ 1. fields and names
d.set_polity(GHU, enwiki='Ghurid dynasty', wikidata='Q199443', present_day_codes='AFG;IND;PAK;IRN', source=W,
             founder_en='Sayf al-Din Suri' if A1 else 'Abu Ali ibn Muhammad', founder_zh='赛福丁·苏里' if A1 else '阿布·阿里·伊本·穆罕默德')
d.set_polity(SMN, enwiki='Samanid Empire', wikidata='Q12150341', present_day_codes='UZB;TJK;IRN;AFG;TKM', source=W,
             founder_en='Nasr I' if A2 else 'Nuh ibn Asad', founder_zh='纳斯尔一世' if A2 else '努赫·伊本·阿萨德')
d.set_polity(GHZ, enwiki='Ghaznavid Empire', wikidata='Q249578', present_day_codes='AFG;PAK;IRN;IND', source=W,
             founder_en='Sabuktigin' if A3 else 'Mahmud of Ghazni', founder_zh='苏布克特勤' if A3 else '马哈茂德')
d.set_polity(KKH, enwiki='Kara-Khanid Khanate', wikidata='Q494354', present_day_codes='KGZ;CHN;KAZ;UZB;TJK', source=W,
             founder_en='Satuq Bughra Khan' if A4 else 'Bilge Kul Qadır Khan', founder_zh='萨图克·布格拉汗' if A4 else '阙毗伽·卡迪尔汗')
d.set_polity(WKK, enwiki='Kara-Khanid Khanate', present_day_codes='UZB;TJK', founder_en='Ibrahim Tamghach Khan', founder_zh='易卜拉欣·桃花石汗', source=W)
d.set_polity(QKH, enwiki='Qara Khitai', wikidata='Q862304', present_day_codes='KGZ;KAZ;CHN', source=W)
d.set_polity(KHZ, enwiki='Khwarazmian Empire', wikidata='Q63134381', present_day_codes='TKM;UZB;IRN;AFG;KAZ;TJK', founder_en='Atsiz', founder_zh='阿特西兹', source=W)
for pid, typ, en, zh, nen, nzh in [
        (GHU, 'alternative', 'Shansabanids', '尚萨巴尼家族', 'Āl-e Šansab, the family name (Middle Persian Wišnasp)', '家族名Āl-e Šansab（中古波斯语Wišnasp）'),
        (SMN, 'alternative', 'Samanid amirate', '萨曼埃米尔国', 'The amirs of Transoxiana and Khorasan at Samarkand and Bukhara', '撒马尔罕与布哈拉之河中与呼罗珊埃米尔'),
        (GHZ, 'alternative', 'Yaminids', '亚明王朝', 'From Mahmud\'s title Yamin al-Dawla', '取自马哈茂德之号“国家右手”（亚明·道拉）'),
        (KKH, 'alternative', 'Ilek-Khanids', '伊利克汗朝', 'From the title ilig (ilek) of the junior khans; also Afrasiabids', '取自副汗之号伊利克；又称阿弗拉西亚布家族'),
        (KKH, 'historiographic', 'Heihan', '黑汗', 'The Song shi name (also 黑韩)', '《宋史》之称（又作黑韩）'),
        (WKK, 'alternative', 'Western Karakhanids', '西部喀喇汗王朝', 'The ʿAlid branch of Samarkand and Bukhara', '撒马尔罕与布哈拉之阿里系'),
        (QKH, 'official', 'Great Liao', '大辽', 'The dynastic name used by the Yelü emperors', '耶律氏皇帝所用国号'),
        (QKH, 'historiographic', 'Western Liao', '西辽', 'The Chinese historiographic name', '汉文史学之称'),
        (KHZ, 'alternative', 'Anushtegin dynasty', '阿努什特勤王朝', 'The ruling house of Anushtegin Gharchai', '阿努什特勤·加尔察之王族')]:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans (D1–D5; notes restated; nominal years in the standard form)
GHU_S_EN = ('Start 1148 (S179 D1 a): Sayf al-Din Suri, who had succeeded in 1146 and shared out Ghur with his brothers, marched on Ghazna to avenge his brother Qutb al-Din Muhammad, poisoned by Bahram Shah, defeated the Ghaznavid sultan and took the city: the first war of the Shansabanids on their own account against their overlord. Before it they had been "bound to the Ghaznavids and Seljuks for about 150 years" (enwiki), in "loose vassalage", one chief among several in Ghur (Iranica): the Ghaznavid sultans installed or upheld chiefs of the house (Abu Ali 1011, Muhammad ibn Abbas c. 1060) and Izz al-Din Husayn paid tribute to Sanjar from 1107–1108. Nominal start: c. 1011 (Mahmud of Ghazni\'s conquest of Ghur and the first Ghurid chief he invested). Traditional (nominal) start: 8th century (Amir Banji, said in the court genealogy to have been invested by Harun al-Rashid). '
            if A1 else 'Start 1011 (S179 D1 b): Mahmud of Ghazni conquered Ghur and invested Abu Ali, son of the defeated chief Muhammad ibn Suri; the Shansabanid chiefs then kept their own succession and troops as tributaries of the Ghaznavids and, from 1107–1108, of Sanjar ("loose vassalage", Iranica), until Sayf al-Din Suri\'s war on Ghazna (1148) and Ala al-Din Husayn\'s sack of the city (1150). Traditional (nominal) start: 8th century (Amir Banji, said in the court genealogy to have been invested by Harun al-Rashid). ')
GHU_S_ZH = ('1148年为始（S179 D1 a）：1146年嗣位并与诸弟分治古尔之赛福丁·苏里，为其遭巴赫拉姆沙毒杀之弟古特卜丁·穆罕默德复仇，进军加兹尼，败加兹尼苏丹而取其城：此为尚萨巴尼家族首次自主对其宗主用兵。此前其“与加兹尼及塞尔柱相系约一百五十年”（英文维基），属“松散之附庸”，为古尔诸首领之一（伊朗百科）：加兹尼苏丹扶立或支持该家族之首领（阿布·阿里，1011年；穆罕默德·伊本·阿巴斯，约1060年），伊兹丁·侯赛因自1107—1108年起向桑贾尔纳贡。名义起始：约1011年（加兹尼之马哈茂德征服古尔并册立首位古尔首领）。传统（名义）起始：8世纪（宫廷谱系称阿米尔·班吉受哈伦·拉希德册封）。'
            if A1 else '1011年为始（S179 D1 b）：加兹尼之马哈茂德征服古尔，册立战败首领穆罕默德·伊本·苏里之子阿布·阿里；此后尚萨巴尼首领自主继承、自有兵众，为加兹尼及（1107—1108年起）桑贾尔之纳贡者（“松散之附庸”，伊朗百科），至赛福丁·苏里进攻加兹尼（1148年）与阿拉丁·侯赛因焚掠其城（1150年）。传统（名义）起始：8世纪（宫廷谱系称阿米尔·班吉受哈伦·拉希德册封）。')
d.set_span(GHU, 1, start=GH0, end=1215, start_precision='', end_precision='', certainty='probable', source='enwiki;' + IR_GHU + ';' + CLIO, drop_phases=True,
           note_en=TAG[0] + 'the Shansabanid (Ghurid) sultans of Ghur, with their capital at Firozkoh and, under Mu\'izz al-Din, a second seat at Ghazna. ' + GHU_S_EN
                   + 'Ala al-Din Husayn "Jahansuz" sacked Ghazna and Bost (1150), refused tribute to Sanjar and was captured at Nab (1152), and after Sanjar\'s fall to the Oghuz (1153) conquered Garchistan, Bamiyan, Zamindawar and Tokharistan. Under the dyarchy of Ghiyath al-Din Muhammad (Firozkoh) and Mu\'izz al-Din Muhammad (Ghazna from 1173) the Ghurids took Herat (1175), Lahore (1186) and Khorasan to Bistam, and Mu\'izz and his generals conquered northern India to Bengal (Tarain 1192). After Andkhud (1204) and Mu\'izz\'s murder (1206) the Indian conquests passed to his Turkic generals (Delhi Sultanate, P00562) and Ghiyath al-Din Mahmud submitted to the Khwarazmshah. '
                   + 'Ends 1215: Muhammad II of Khwarazm deposed the last sultan, Ala al-Din Ali, at Firozkoh (Iranica). Cliopatria\'s 1152–1209 is a date check. ' + T_A[0] + 'contemporary chronicles (Juzjani, Ibn al-Athir), coins and inscriptions within the first half of its years.',
           note_zh=TAG[1] + '古尔之尚萨巴尼（古尔）苏丹，都菲罗兹科赫，穆伊兹丁时以加兹尼为第二驻地。' + GHU_S_ZH
                   + '“焚世者”阿拉丁·侯赛因焚掠加兹尼与博斯特（1150年），拒向桑贾尔纳贡，于纳卜被擒（1152年），桑贾尔为乌古斯所败（1153年）后征服加尔奇斯坦、巴米扬、扎敏达瓦尔与吐火罗斯坦。吉亚斯丁·穆罕默德（菲罗兹科赫）与穆伊兹丁·穆罕默德（1173年起据加兹尼）共治时，古尔王朝取赫拉特（1175年）、拉合尔（1186年）及至比斯塔姆之呼罗珊，穆伊兹丁及其将领征服北印度直至孟加拉（塔拉因，1192年）。安德胡德之败（1204年）与穆伊兹丁遇刺（1206年）后，印度征服地归其突厥将领（德里苏丹国，P00562），吉亚斯丁·马哈茂德臣服花剌子模沙。'
                   + '1215年止：花剌子模之摩诃末二世于菲罗兹科赫废末代苏丹阿拉丁·阿里（伊朗百科）。Cliopatria之1152—1209年为date_check。' + T_A[1] + '本政权年代前半段已有同时代编年史（术兹贾尼、伊本·艾西尔）、钱币与铭文。')

SMN_S_EN = ('Start 875 (S179 D2 a; legacy): the caliph al-Mu\'tamid invested Nasr I with all Transoxiana (Archnet; enwiki), after the Saffarids had overthrown the Tahirid governors of Khorasan (873); from then the Samanids held Transoxiana directly of the caliph, by their own succession, and made their own wars. Before 875 the four sons of Asad and their heirs were governors appointed by the governor of Khorasan, Ghassan ibn Abbad (819), and then by the Tahirids, who named Yahya and Ahmad joint rulers of Samarkand on Nuh\'s death (841–842) (V1). Nominal start: 819 (the four sons of Asad appointed governors of Samarkand, Farghana, Shash and Herat). '
            if A2 else 'Start 819 (S179 D2 b; enwiki, Cliopatria family): Ghassan ibn Abbad, governor of Khorasan, rewarded the four sons of Asad with Samarkand, Farghana, Shash and Herat; the Samanids governed Transoxiana under the Tahirids until the caliph invested Nasr I with all Transoxiana (875). ')
SMN_S_ZH = ('875年为始（S179 D2 a；旧数据）：萨法尔推翻呼罗珊塔希尔总督（873年）后，哈里发穆阿台米德册封纳斯尔一世统辖整个河中（Archnet；英文维基）；此后萨曼家族直接受封于哈里发，自主继承并自主用兵。875年前阿萨德四子及其后嗣为呼罗珊总督加桑·伊本·阿巴德（819年）及其后之塔希尔家族所任命之总督，努赫卒（841—842年）后塔希尔家族任命叶海亚与艾哈迈德共治撒马尔罕（V1）。名义起始：819年（阿萨德四子受任撒马尔罕、费尔干纳、沙什与赫拉特总督）。'
            if A2 else '819年为始（S179 D2 b；英文维基、Cliopatria）：呼罗珊总督加桑·伊本·阿巴德以撒马尔罕、费尔干纳、沙什与赫拉特授阿萨德四子；萨曼家族于塔希尔家族治下统治河中，至哈里发册封纳斯尔一世统辖整个河中（875年）。')
d.set_span(SMN, 1, start=SM0, end=999, start_precision='', end_precision='', certainty='probable', source='enwiki;' + ARCH + ';' + CLIO, drop_phases=True,
           note_en=TAG[0] + 'the Samanid amirs of Transoxiana and Khorasan, with their capital at Samarkand and from 892 at Bukhara. ' + SMN_S_EN
                   + 'Isma\'il, governor of Bukhara for his brother Nasr from 874 and in effect master of the family from 888, defeated the Saffarid Amr ibn al-Layth at Balkh (900) and received Khorasan; under Ahmad and Nasr II the amirate reached Ray and Tabaristan and Bukhara became the centre of the New Persian literary revival; from 945 the Turkic generals (Alptigin, the Simjurids, Fa\'iq) dominated the court. '
                   + 'Ends 999: the Kara-Khanid Nasr took Bukhara and carried off Abd al-Malik II, while Mahmud of Ghazni took Khorasan. Nominal end: 1005 (Isma\'il Muntasir, who fought on without a fixed territory, was killed). Cliopatria\'s 886–999 is a date check. ' + T_A[0] + 'contemporary chronicles, coins and the Persian literature of the court within the first half of its years.',
           note_zh=TAG[1] + '河中与呼罗珊之萨曼埃米尔，都撒马尔罕，892年起都布哈拉。' + SMN_S_ZH
                   + '伊斯玛仪自874年为其兄纳斯尔镇布哈拉，888年起实为家族之主，于巴尔赫败萨法尔之阿姆鲁·伊本·莱斯（900年）而得呼罗珊；艾哈迈德与纳斯尔二世时疆域达雷伊与塔巴里斯坦，布哈拉成为新波斯语文学复兴之中心；945年起突厥将领（阿尔普特勤、西姆朱尔家族、法伊克）把持朝政。'
                   + '999年止：喀喇汗之纳斯尔取布哈拉并执阿卜杜勒·马利克二世，加兹尼之马哈茂德取呼罗珊。名义终止：1005年（无固定疆土而转战之伊斯玛仪·蒙塔西尔被杀）。Cliopatria之886—999年为date_check。' + T_A[1] + '本政权年代前半段已有同时代编年史、钱币与宫廷波斯文学。')

GHZ_S_EN = ('Start 977 (S179 D3 a; legacy): Sabuktigin, a Turkic ghulam of Alptigin, was raised to the governorship of Ghazna by its garrison and confirmed by the Samanids; he struck coins with the Samanids\' names and served them in Khorasan (Iranica), but chose his own successor and made his own wars against the Hindu Shahi Jayapala and Qusdar (V1–V3 met; Samanid confirmation is investiture). Alptigin and the ghulam governors of Ghazna from c. 962 are counted with the Samanid amirate. '
            if A3 else 'Start 999 (S179 D3 b): Mahmud set the caliph\'s name in place of the Samanids\' on the fall of their amirate and received titles from al-Qadir (Iranica: Ghaznavid rule "broke from Samanid authority" in 999); his father Sabuktigin "did not consider his dynasty as independent" (enwiki) and put the Samanids\' names on his coins. Nominal start: 977 (Sabuktigin\'s governorship of Ghazna under the Samanids). ')
GHZ_S_ZH = ('977年为始（S179 D3 a；旧数据）：阿尔普特勤之突厥古拉姆苏布克特勤由加兹尼驻军拥立为总督，获萨曼确认；其钱币署萨曼之名并为萨曼效力于呼罗珊（伊朗百科），然自定继承人，自主进攻印度沙希之贾亚帕拉与古斯达尔（合V1—V3；萨曼之确认属册封）。阿尔普特勤及约962年起之加兹尼古拉姆总督计入萨曼埃米尔国。'
            if A3 else '999年为始（S179 D3 b）：萨曼埃米尔国亡时马哈茂德以哈里发之名代萨曼之名，并受卡迪尔之封号（伊朗百科：加兹尼统治于999年“脱离萨曼权威”）；其父苏布克特勤“不以其王朝为独立”（英文维基），钱币署萨曼之名。名义起始：977年（苏布克特勤于萨曼治下任加兹尼总督）。')
d.set_span(GHZ, 1, start=GZ0, end=1186, start_precision='', end_precision='', certainty='probable', source='enwiki;' + IR_GHZ + ';' + CLIO, drop_phases=True,
           note_en=TAG[0] + 'the Ghaznavid sultans, with their capital at Ghazna and, after its loss, at Lahore. ' + GHZ_S_EN
                   + 'Mahmud (998–1030) ruled from Ray and Hamadan to the Indus and raided India seventeen times (Somnath 1025); Mas\'ud I lost Khorasan to the Seljuks at Dandanaqan (1040), and the treaty of 1059 left the Ghaznavids Afghanistan and the Punjab. Bahram Shah was enthroned with Sanjar\'s help (1117) and paid a heavy tribute (Iranica): a choice among princes of the house and tribute, investiture rather than a loss of V1–V3. Ala al-Din Husayn of Ghur sacked Ghazna (1150) and Oghuz adventurers took it c. 1160, after which Lahore was the capital. '
                   + 'Ends 1186: Mu\'izz al-Din of Ghur took Lahore and deposed Khusrau Malik. Cliopatria\'s 962–1209 is a date check. ' + T_A[0] + 'contemporary chronicles (al-Utbi, Bayhaqi, Gardizi), coins and inscriptions within the first half of its years.',
           note_zh=TAG[1] + '加兹尼苏丹，都加兹尼，失之后都拉合尔。' + GHZ_S_ZH
                   + '马哈茂德（998—1030年）统治自雷伊、哈马丹至印度河，十七次侵掠印度（苏摩那特，1025年）；马苏德一世于丹丹坎之战失呼罗珊于塞尔柱（1040年），1059年之约使加兹尼保有阿富汗与旁遮普。巴赫拉姆沙借桑贾尔之助即位（1117年）并纳重贡（伊朗百科）：于王族诸子中择立并纳贡，属册封而非失V1—V3。古尔之阿拉丁·侯赛因焚掠加兹尼（1150年），约1160年乌古斯冒险者夺之，此后以拉合尔为都。'
                   + '1186年止：古尔之穆伊兹丁取拉合尔，废霍斯鲁·马利克。Cliopatria之962—1209年为date_check。' + T_A[1] + '本政权年代前半段已有同时代编年史（乌特比、贝哈基、加尔迪齐）、钱币与铭文。')

KKH_S_EN = ('Start c. 942 (S179 D4 a): Satuq Bughra Khan (d. c. 955), "the first Qara-khanid to embrace Islam", took Kashgar and the khanate from his uncle Oghulchak with Muslim volunteers (dates vary between the 930s and 942); the earlier history is "a subject of conjecture" and the link with the Turks fought by the Samanids in 840 and 893 is "far from being certain" (Iranica). Traditional (nominal) start: 840 (Bilge Kül Qadir Khan\'s khaganate after the fall of the Uyghurs, in Pritsak\'s reconstruction; the Karluk Yabghu, P01787, is counted to 840). '
            if A4 else 'Start 840 (S179 D4 b; legacy): Bilge Kül Qadir Khan took the khagan\'s title after the fall of the Uyghur Khaganate, in Pritsak\'s reconstruction; the rulers before Satuq Bughra Khan are known only from later tradition and the date is disputed (Iranica: "far from being certain"). ')
KKH_S_ZH = ('约942年为始（S179 D4 a）：萨图克·布格拉汗（约955年卒），“首位皈依伊斯兰之喀喇汗”，借穆斯林志愿军自其叔父奥古尔恰克夺取喀什噶尔与汗位（年代诸说自930年代至942年不等）；此前之历史“属于推测”，与萨曼840年、893年所攻突厥人之关联“远非确定”（伊朗百科）。传统（名义）起始：840年（普里查克所拟：回鹘亡后阙毗伽·卡迪尔汗之汗国；葛逻禄叶护国P01787计至840年）。'
            if A4 else '840年为始（S179 D4 b；旧数据）：据普里查克所拟，回鹘汗国亡后阙毗伽·卡迪尔汗称可汗；萨图克·布格拉汗以前诸君仅见于后世传说，年代有争议（伊朗百科：“远非确定”）。')
KKH_E_EN = ('Ends c. 1205 (S179 D5 a): Kashgar and Khotan rebelled (1204), the Qara Khitai suppressed the revolt and took the prince Abu\'l-Fath Muhammad hostage to Balasagun, and the khan of Kashgar died in 1205 "without a successor" (Iranica). Nominal end: 1211 (the hostage prince, released by Kuchlug, was murdered by the notables of Kashgar). '
            if A5 else 'Ends 1211 (S179 D5 b; legacy): Abu\'l-Fath Muhammad, held hostage at Balasagun after the revolt of 1204 and released by Kuchlug, was murdered by the notables of Kashgar; the khanate was never re-established. ')
KKH_E_ZH = ('约1205年止（S179 D5 a）：喀什噶尔与和田起事（1204年），西辽平之，执王子阿布勒法特·穆罕默德为质于八剌沙衮，喀什噶尔之汗1205年卒而“无嗣”（伊朗百科）。名义终止：1211年（为质之王子获屈出律释放，为喀什噶尔显贵所杀）。'
            if A5 else '1211年止（S179 D5 b；旧数据）：1204年起事后为质于八剌沙衮之阿布勒法特·穆罕默德获屈出律释放，为喀什噶尔显贵所杀；汗国未再复立。')
d.set_span(KKH, 1, start=KK0, end=KK1, start_precision='circa', end_precision='circa' if A5 else '', certainty='disputed' if not A4 else 'probable',
           source='enwiki;zhwiki;' + IR_ILK + ';' + CLIO, drop_phases=True,
           note_en=TAG[0] + 'the Kara-Khanid (Ilek-Khanid) khanate of the Arslan khagans of Balasagun and Kashgar, a dual khanate with a junior Bughra khagan and appanages held by princes of the house. ' + KKH_S_EN
                   + 'Harun Bughra Khan occupied Bukhara (992); Ali Arslan Khan\'s son Nasr took Transoxiana (999) and Yusuf Qadir Khan Khotan (1006). The western Alid branch broke away c. 1042 (Western Kara-Khanid Khanate, P01367) and this khanate continued under the Hasanid khans of Balasagun and Kashgar (the Kutadgu Bilig, 1069). The Qara Khitai took Balasagun (1134) and degraded the khan to Ilig Türkmen at Kashgar, where the house ruled as a vassal with its own khans (Iranica). '
                   + KKH_E_EN + T_A[0] + 'contemporary Arabic and Persian chronicles, coins and Turkic-Islamic texts within the first half of its years.',
           note_zh=TAG[1] + '八剌沙衮与喀什噶尔之阿尔斯兰可汗之喀喇汗（伊利克汗）国，为双汗制，另有副汗布格拉可汗，诸王子分领封地。' + KKH_S_ZH
                   + '哈仑·布格拉汗占布哈拉（992年）；阿里·阿尔斯兰汗之子纳斯尔取河中（999年），玉素甫·卡迪尔汗取和田（1006年）。西部阿里系约1042年分立（西喀喇汗国，P01367），本汗国由八剌沙衮与喀什噶尔之哈桑系诸汗延续（《福乐智慧》，1069年）。西辽取八剌沙衮（1134年），降其汗为“突厥蛮之伊利克”，居喀什噶尔，其家族为藩属而自立诸汗（伊朗百科）。'
                   + KKH_E_ZH + T_A[1] + '本政权年代前半段已有同时代阿拉伯与波斯编年史、钱币与突厥伊斯兰文献。')

d.set_span(WKK, 1, start=1042, end=1089, start_precision='circa', end_precision='', certainty='probable', source='enwiki;zhwiki;' + IR_ILK + ';' + CLIO,
           note_en=TAG[0] + 'the Western Kara-Khanid khanate of the Alid branch, with its capital at Samarkand. Counted from c. 1042, when Ibrahim Tamghach Khan (Böritigin), son of Nasr, having won most of Transoxiana from the sons of Ali Tegin, ruled independently of the Hasanid khans of Balasagun (zhwiki 1041; Iranica c. 1040); he limited the appanages and founded a madrasa and a hospital at Samarkand. '
                   + 'Ends 1089: Malik-Shah, called in by the ulama, took Samarkand, deposed Ahmad ibn Khidr and made the khanate a vassal whose khans the Seljuks named (Iranica). ' + T_A[0] + 'contemporary chronicles, coins and endowment deeds within the first half of its years.',
           note_zh=TAG[1] + '阿里系之西喀喇汗国，都撒马尔罕。自约1042年起算，时纳斯尔之子易卜拉欣·桃花石汗（博里特勤）自阿里特勤诸子夺得河中大部，脱离八剌沙衮之哈桑系诸汗而自治（中文维基作1041年；伊朗百科约1040年）；其限制封地，于撒马尔罕建经学院与医院。'
                   + '1089年止：应乌莱玛之请，马利克沙取撒马尔罕，废艾哈迈德·伊本·希德尔，以汗国为藩属，其汗由塞尔柱任免（伊朗百科）。' + T_A[1] + '本政权年代前半段已有同时代编年史、钱币与捐赠契约。')
d.set_span(WKK, 2, start=1141, end=1212, start_precision='', end_precision='', certainty='probable', source='enwiki;zhwiki;' + IR_ILK,
           note_en='After a dependency gap (1089–1141: Seljuk suzerainty; the sultans named and deposed the khans, while the khanate kept its own administration; v1.9), Yelü Dashi installed Ibrahim, brother of the khan Mahmud who had fled with Sanjar after Qatwan (1141): a prince of the house, so investiture (S134 reading). Under Qara Khitai suzerainty the khans of Samarkand kept their own succession and fought the Karluks and the Oghuz and, in 1158, the Khwarazmshah Il-Arslan (Iranica). Uthman submitted to Muhammad II of Khwarazm (1209–1210), joined the rising of Samarkand against his garrison and was executed. Ends 1212: the Khwarazmshah retook Samarkand and extinguished the khanate.',
           note_zh='经依附中断（1089—1141年：塞尔柱宗主，苏丹任免诸汗，汗国内政自理；v1.9）后，卡特万之战（1141年）后汗马哈茂德随桑贾尔出奔，耶律大石立其弟易卜拉欣：为王族之人，属册封（S134读法）。西辽宗主下撒马尔罕诸汗自主继承，与葛逻禄、乌古斯交战，1158年并与花剌子模沙伊尔·阿尔斯兰交战（伊朗百科）。奥斯曼臣服花剌子模之摩诃末二世（1209—1210年），后随撒马尔罕起事反其驻军而被处死。1212年止：花剌子模沙复取撒马尔罕，灭汗国。')

d.set_span(QKH, 1, start=1124, end=1218, start_precision='', end_precision='', certainty='probable', source='enwiki;zhwiki;' + IR_QK + ';' + CLIO, drop_phases=True,
           note_en=TAG[0] + 'the Qara Khitai (Western Liao) of the Yelü emperors (gurkhans), with their capital at Balasagun (Huse Ordo) from 1134. Counted from 1124, when Yelü Dashi, having killed two of Emperor Tianzuo\'s generals, proclaimed himself king (wang) at Kedun and broke with the Liao court (Iranica; Biran), months before the Jin captured Tianzuo (1125). He took the titles of emperor and gurkhan (1131–1132), took Balasagun (1134), defeated the Western Kara-Khanids at Khujand (1137) and Sanjar at Qatwan (1141); Khwarazm, the Kara-Khanids, Qocho and the Karluks became tributary vassals under their own rulers. Kuchlug of the Naiman seized the gurkhan Zhilugu (1211) and ruled in his name until 1213, then in his own; counted as the last ruler, as by convention. '
                   + 'Ends 1218: Jebe\'s Mongol army defeated and killed Kuchlug. ' + T_A[0] + 'contemporary Chinese and Muslim records within the first half of its years.',
           note_zh=TAG[1] + '耶律氏皇帝（菊儿汗）之西辽（喀喇契丹），1134年起都八剌沙衮（虎思斡鲁朵）。自1124年起算，时耶律大石杀天祚帝二将，于可敦城自立为王，与辽廷决裂（伊朗百科；比兰），数月后金擒天祚帝（1125年）。其称帝并称菊儿汗（1131—1132年），取八剌沙衮（1134年），于忽毡败西喀喇汗（1137年），于卡特万败桑贾尔（1141年）；花剌子模、喀喇汗、高昌与葛逻禄为自有君主之纳贡藩属。乃蛮之屈出律擒菊儿汗直鲁古（1211年），以其名义统治至1213年，此后自立；依惯例计为末主。'
                   + '1218年止：哲别之蒙古军败杀屈出律。' + T_A[1] + '本政权年代前半段已有同时代中国与穆斯林记载。')

d.set_span(KHZ, 1, start=1141, end=1231, start_precision='', end_precision='', certainty='probable', source='enwiki;' + IR_ATS + ';' + CLIO,
           note_en=TAG[0] + 'the Anushtegin Khwarazmshahs, with their capital at Gurganj and later seats at Samarkand, Ghazna and Tabriz. Counted from the battle of Qatwan (1141), after which Atsiz made his own wars (Khorasan, Jand, Mangyshlak) and paid tribute to the Qara Khitai (Iranica), while Sanjar\'s campaigns of 1143 and 1147 only forced renewed submissions (tribute and investiture of the house, V1–V3 met). The governors before 1141 were appointed by the Seljuks, who deposed Atsiz in 1138 for an outsider, Sanjar\'s nephew Sulayman Shah (V1). Nominal start: 1097 (Qutb al-Din Muhammad, the first hereditary Khwarazmshah, under the Seljuks). '
                   + 'Tekish (1172–1200), placed on the throne with Qara Khitai help, defeated the last Seljuk sultan Toghrul III (1194) and shook off Qara Khitai suzerainty; Muhammad II took Transoxiana (1210–1212), the Ghurid lands (1215) and western Iran (1217) before the Mongol invasion (1219–1221). Jalal al-Din fought on in India, Iran and Azerbaijan with his capital at Tabriz (1225–1231). '
                   + 'Ends 1231: Jalal al-Din was killed after his defeat by the Mongols. Cliopatria\'s "Khwarezmid Dynasty" (1094–1201) and "Khwarezmid Empire" (1202–1235) are date checks. ' + T_A[0] + 'contemporary chronicles (Ibn al-Athir, Nasawi, Juvayni) and coins within the first half of its years.',
           note_zh=TAG[1] + '阿努什特勤家族之花剌子模沙，都玉龙杰赤，后以撒马尔罕、加兹尼与大不里士为驻地。自卡特万之战（1141年）起算，此后阿特西兹自主用兵（呼罗珊、毡的、曼格什拉克），并向西辽纳贡（伊朗百科），桑贾尔1143年与1147年之征仅迫其再度臣服（纳贡与册封王族，合V1—V3）。1141年前之总督由塞尔柱任命，1138年塞尔柱废阿特西兹而立外人——桑贾尔之侄苏莱曼沙（V1）。名义起始：1097年（首位世袭花剌子模沙古特卜丁·穆罕默德，于塞尔柱治下）。'
                   + '特克什（1172—1200年）借西辽之助即位，败末代塞尔柱苏丹图格里勒三世（1194年），摆脱西辽宗主；摩诃末二世取河中（1210—1212年）、古尔故地（1215年）与伊朗西部（1217年），继而遭蒙古入侵（1219—1221年）。扎兰丁转战印度、伊朗与阿塞拜疆，都大不里士（1225—1231年）。'
                   + '1231年止：扎兰丁为蒙古所败后被杀。Cliopatria之“Khwarezmid Dynasty”（1094—1201年）与“Khwarezmid Empire”（1202—1235年）为date_check。' + T_A[1] + '本政权年代前半段已有同时代编年史（伊本·艾西尔、奈塞维、志费尼）与钱币。')

# ------------------------------------------------------------------ 3. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
rp(GHU, ([P(1011, 1148, 'Shansabanid chiefs under Ghaznavid and Seljuk suzerainty', '加兹尼与塞尔柱宗主下之尚萨巴尼首领',
            'Long phase: the vassal chiefs of Ghur are poorly recorded and no event divides their years. From Mahmud\'s conquest of Ghur (1011): Abu Ali\'s mosques and madrasas, the deposition of Abbas ibn Shith with Ibrahim\'s support, Sanjar\'s raid and Izz al-Din Husayn\'s tribute (1107–1108), until Sayf al-Din Suri\'s war on Ghazna (1148).',
            '长阶段：古尔附庸首领记载稀少，其间无可资划分之事件。自马哈茂德征服古尔（1011年）起：阿布·阿里兴建清真寺与经学院，易卜拉欣支持下阿巴斯·伊本·希斯被废，桑贾尔进袭而伊兹丁·侯赛因纳贡（1107—1108年），至赛福丁·苏里进攻加兹尼（1148年）止。')] if not A1 else [])
         + [P(1148, 1163, 'Ala al-Din Husayn and the war with Ghazna', '阿拉丁·侯赛因与加兹尼之战',
              'From Sayf al-Din Suri\'s capture of Ghazna (1148): his crucifixion (1149), Ala al-Din Husayn\'s sack of Ghazna and Bost (1150), his defeat and captivity at Nab (1152), the conquests in Garchistan, Bamiyan and Tokharistan after Sanjar\'s fall, until Ghiyath al-Din\'s accession (1163).',
              '自赛福丁·苏里取加兹尼（1148年）起：其被钉死（1149年），阿拉丁·侯赛因焚掠加兹尼与博斯特（1150年），于纳卜败而被擒（1152年），桑贾尔失势后征服加尔奇斯坦、巴米扬与吐火罗斯坦，至吉亚斯丁即位（1163年）止。'),
            P(1163, 1206, 'The dyarchy of Ghiyath al-Din and Mu\'izz al-Din', '吉亚斯丁与穆伊兹丁之共治',
              'From Ghiyath al-Din Muhammad\'s accession (1163): Mu\'izz al-Din at Ghazna (1173), Herat (1175), Lahore (1186), Tarain (1191–1192), Khorasan to Bistam (1200), the conquest of northern India to Bengal, Andkhud (1204), until Mu\'izz al-Din\'s murder (1206).',
              '自吉亚斯丁·穆罕默德即位（1163年）起：穆伊兹丁据加兹尼（1173年），取赫拉特（1175年）、拉合尔（1186年），塔拉因之战（1191—1192年），取呼罗珊至比斯塔姆（1200年），征服北印度至孟加拉，安德胡德之败（1204年），至穆伊兹丁遇刺（1206年）止。'),
            P(1206, 1215, 'Under the Khwarazmshah', '花剌子模沙治下',
              'From Mu\'izz al-Din\'s murder (1206): the Indian conquests left to his generals, Ghiyath al-Din Mahmud\'s submission to Muhammad II, the murders of Mahmud (1212) and Atsiz (1214), until the Khwarazmshah took Firozkoh (1215).',
              '自穆伊兹丁遇刺（1206年）起：印度征服地归其诸将，吉亚斯丁·马哈茂德臣服摩诃末二世，马哈茂德（1212年）与阿特西兹（1214年）相继被杀，至花剌子模沙取菲罗兹科赫（1215年）止。')], src='enwiki;' + IR_GHU)
rp(SMN, ([P(819, 875, 'Governors under the Tahirids', '塔希尔治下之总督',
            'From the governorships of the four sons of Asad (819): Nuh\'s capture of Isfijab (839–840), Ahmad\'s rule over most of Transoxiana (855), the loss of Herat to the Saffarids (867), until the caliph invested Nasr I with all Transoxiana (875).',
            '自阿萨德四子任总督（819年）起：努赫取伊斯菲贾卜（839—840年），艾哈迈德统治河中大部（855年），赫拉特失于萨法尔（867年），至哈里发册封纳斯尔一世统辖整个河中（875年）止。')] if not A2 else [])
         + [P(875, 900, 'Nasr I and Isma\'il in Transoxiana', '河中之纳斯尔一世与伊斯玛仪',
              'From the investiture of Nasr I (875): Isma\'il at Bukhara, the brothers\' war (885–888), the end of Ushrusana and the Bukhar Khudahs (892), the capture of Talas (893), until Isma\'il defeated Amr ibn al-Layth at Balkh (900).',
              '自纳斯尔一世受册封（875年）起：伊斯玛仪镇布哈拉，兄弟之战（885—888年），灭乌什鲁萨那与布哈拉胡达（892年），取怛逻斯（893年），至伊斯玛仪于巴尔赫败阿姆鲁·伊本·莱斯（900年）止。'),
            P(900, 943, 'Isma\'il, Ahmad and Nasr II', '伊斯玛仪、艾哈迈德与纳斯尔二世',
              'From the victory at Balkh (900): the investiture with Khorasan, Ray and Tabaristan, Rudaki and the vizier Jayhani at Bukhara, the Isma\'ili mission at court, until Nasr II abdicated (943).',
              '自巴尔赫之胜（900年）起：受封呼罗珊、雷伊与塔巴里斯坦，鲁达基与维齐尔贾伊哈尼在布哈拉，伊斯玛仪派于宫廷传教，至纳斯尔二世退位（943年）止。'),
            P(943, 976, 'Nuh I, Abd al-Malik I and Mansur I', '努赫一世、阿卜杜勒·马利克一世与曼苏尔一世',
              'From Nuh I\'s accession (943): Abu Ali Chaghani\'s revolt and Ibrahim\'s brief reign (945–947), wars with the Buyids, Alptigin\'s withdrawal to Ghazna (961–962), Bal\'ami\'s Persian Tabari (963), until Mansur I\'s death (976).',
              '自努赫一世即位（943年）起：阿布·阿里·恰加尼之叛与易卜拉欣短暂在位（945—947年），与布韦希交战，阿尔普特勤退据加兹尼（961—962年），巴勒阿米之波斯语《塔巴里史》（963年），至曼苏尔一世卒（976年）止。'),
            P(976, 999, 'Nuh II and the fall of the amirate', '努赫二世与埃米尔国之亡',
              'From Nuh II\'s accession (976): the Simjurid and Fa\'iq revolts, Harun Bughra Khan\'s occupation of Bukhara (992), Sabuktigin\'s and Mahmud\'s rise in Khorasan, until the Kara-Khanids took Bukhara (999).',
              '自努赫二世即位（976年）起：西姆朱尔家族与法伊克之叛，哈仑·布格拉汗占布哈拉（992年），苏布克特勤与马哈茂德崛起于呼罗珊，至喀喇汗取布哈拉（999年）止。')], src='enwiki;' + ARCH)
rp(GHZ, ([P(977, 998, 'Sabuktigin', '苏布克特勤',
            'From Sabuktigin\'s accession at Ghazna (977): Bust and Qusdar (976–977), the wars with the Hindu Shahi Jayapala (986–991), the governorships of Balkh and Tokharistan for the Samanids (994), until Mahmud defeated his brother Ismail (998).',
            '自苏布克特勤于加兹尼即位（977年）起：取博斯特与古斯达尔（976—977年），与印度沙希之贾亚帕拉交战（986—991年），为萨曼受领巴尔赫与吐火罗斯坦（994年），至马哈茂德败其弟伊斯玛仪（998年）止。')] if A3 else [])
         + [P(GZ0 if not A3 else 998, 1040, 'Mahmud and Mas\'ud I', '马哈茂德与马苏德一世',
              ('From Mahmud\'s victory over Ismail (998): ' if A3 else 'From Mahmud\'s independence (999): ') + 'the end of the Samanids (999), Peshawar (1001), Multan (1010), Kannauj (1018), Somnath (1025), Ray (1029), Mas\'ud\'s campaigns, until Dandanaqan (1040).',
              ('自马哈茂德败伊斯玛仪（998年）起：' if A3 else '自马哈茂德独立（999年）起：') + '萨曼亡（999年），白沙瓦（1001年），木尔坦（1010年），曲女城（1018年），苏摩那特（1025年），雷伊（1029年），马苏德之征，至丹丹坎之战（1040年）止。'),
            P(1040, 1117, 'Sultans of Afghanistan and the Punjab', '阿富汗与旁遮普之苏丹',
              'From Dandanaqan (1040): Mas\'ud\'s murder (1041), Mawdud\'s wars, Toghrul\'s usurpation (1052–1053), the peace with the Seljuks (1059) and Ibrahim\'s forty years, Mas\'ud III, until Sanjar enthroned Bahram Shah (1117).',
              '自丹丹坎之战（1040年）起：马苏德被杀（1041年），毛杜德之战，托格鲁尔篡位（1052—1053年），与塞尔柱议和（1059年）及易卜拉欣在位四十年，马苏德三世，至桑贾尔立巴赫拉姆沙（1117年）止。'),
            P(1117, 1157, 'Bahram Shah under Seljuk suzerainty', '塞尔柱宗主下之巴赫拉姆沙',
              'From Bahram Shah\'s enthronement by Sanjar (1117): the heavy tribute and his revolt (1135), Sana\'i and the Persian Kalila wa Dimna at his court, the Ghurid wars and the sack of Ghazna (1148–1150), until his death (1157).',
              '自桑贾尔立巴赫拉姆沙（1117年）起：纳重贡及其叛（1135年），宫廷有萨纳伊与波斯语《卡里来和笛木乃》，与古尔交战及加兹尼被焚掠（1148—1150年），至其卒（1157年）止。'),
            P(1157, 1186, 'The Ghaznavids of Lahore', '拉合尔之加兹尼王朝',
              'From Khusrau Shah\'s accession (1157): the loss of Ghazna to the Oghuz (c. 1160), Khusrau Malik at Lahore, the Ghurid advance into the Punjab (1175–1185), until Mu\'izz al-Din took Lahore (1186).',
              '自霍斯鲁沙即位（1157年）起：加兹尼失于乌古斯（约1160年），霍斯鲁·马利克据拉合尔，古尔进兵旁遮普（1175—1185年），至穆伊兹丁取拉合尔（1186年）止。')], src='enwiki;' + IR_GHZ)
rp(KKH, ([P(840, 942, 'The early khanate', '早期汗国',
            'From Bilge Kül Qadir Khan\'s title (840, reconstructed): the Karluk and Yaghma tribes of Zhetysu and Kashgar, the Samanid capture of Talas (893), Oghulchak\'s rule at Kashgar, until Satuq Bughra Khan took the khanate (c. 942).',
            '自阙毗伽·卡迪尔汗称号（840年，推拟）起：七河与喀什噶尔之葛逻禄、样磨诸部，萨曼取怛逻斯（893年），奥古尔恰克据喀什噶尔，至萨图克·布格拉汗夺取汗位（约942年）止。')] if not A4 else [])
         + [P(942, 990, 'Satuq Bughra Khan and the conversion', '萨图克·布格拉汗与皈依',
              'From Satuq Bughra Khan\'s seizure of the khanate (c. 942): the first Turkic dynasty to adopt Islam, the conversion of "200,000 tents" (960), the war with Khotan (Khotanese capture of Kashgar, 970), until Harun Bughra Khan\'s advance on the Samanids (990).',
              '自萨图克·布格拉汗夺取汗位（约942年）起：首个皈依伊斯兰之突厥王朝，“二十万帐”皈依（960年），与于阗交战（于阗取喀什噶尔，970年），至哈仑·布格拉汗进攻萨曼（990年）止。'),
            P(990, 1042, 'Conquest of Transoxiana and the united khanate', '征服河中与统一汗国',
              'From Harun Bughra Khan\'s advance (990): the occupation of Bukhara (992), Nasr\'s conquest of Transoxiana (999), the conquest of Khotan (1006), the victory over the steppe nomads (1017–1018), the rivalry of the Alid and Hasanid branches, until the division (c. 1042).',
              '自哈仑·布格拉汗进兵（990年）起：占布哈拉（992年），纳斯尔征服河中（999年），征服和田（1006年），大败草原游牧（1017—1018年），阿里系与哈桑系相争，至分裂（约1042年）止。'),
            P(1042, 1134, 'The Eastern khanate of Balasagun and Kashgar', '八剌沙衮与喀什噶尔之东汗国',
              'From the division (c. 1042): the Hasanid khans at Balasagun and Kashgar, the Kutadgu Bilig (1069) and Mahmud al-Kashgari\'s Diwan, the brief Seljuk submission, the raid on Termez (early 12th century), until the Qara Khitai took Balasagun (1134).',
              '自分裂（约1042年）起：哈桑系诸汗据八剌沙衮与喀什噶尔，《福乐智慧》（1069年）与麻赫穆德·喀什噶里之《突厥语大词典》，短暂臣服塞尔柱，袭铁尔梅兹（12世纪初），至西辽取八剌沙衮（1134年）止。'),
            P(1134, KK1, 'Kashgar under the Qara Khitai', '西辽治下之喀什噶尔',
              'From the loss of Balasagun (1134): the khan degraded to Ilig Türkmen at Kashgar, Khotan under a separate khan, the Nestorian see of Kashgar, until the revolt of 1204' + (' and the death of the last khan (c. 1205).' if A5 else ', the hostage prince and his murder (1211).'),
              '自失八剌沙衮（1134年）起：汗降为“突厥蛮之伊利克”，居喀什噶尔，和田另立一汗，喀什噶尔设景教都主教区，至1204年起事' + ('及末代汗卒（约1205年）止。' if A5 else '、王子为质及其被杀（1211年）止。'))], src='enwiki;' + IR_ILK)
rp(WKK, [P(1042, 1089, 'Ibrahim Tamghach Khan and his successors', '易卜拉欣·桃花石汗及其后继',
           'From the separation (c. 1042): Ibrahim\'s reforms of the appanages, his madrasa and hospital at Samarkand (1066), the wars with the Seljuks over Termez and Balkh, Nasr Shams al-Mulk\'s marriage to Alp Arslan\'s daughter, until Malik-Shah took Samarkand (1089).',
           '自分立（约1042年）起：易卜拉欣改革封地，于撒马尔罕建经学院与医院（1066年），与塞尔柱争铁尔梅兹与巴尔赫，纳斯尔·沙姆斯·穆勒克娶阿尔普·阿尔斯兰之女，至马利克沙取撒马尔罕（1089年）止。'),
         P(1141, 1212, 'Khans of Samarkand under the Qara Khitai', '西辽治下之撒马尔罕诸汗',
           'After the dependency gap (1089–1141), from Ibrahim\'s installation after Qatwan (1141): the wars with the Karluks and Il-Arslan\'s invasion (1158), the sadrs of Bukhara, the Afrasiab palace paintings, Uthman\'s alliance with Khwarazm (1207–1210), until the Khwarazmshah retook Samarkand (1212).',
           '经依附中断（1089—1141年）后，自卡特万之战后易卜拉欣受立（1141年）起：与葛逻禄交战及伊尔·阿尔斯兰入侵（1158年），布哈拉之萨德尔，阿弗拉西阿卜宫殿壁画，奥斯曼联花剌子模（1207—1210年），至花剌子模沙复取撒马尔罕（1212年）止。')], src='enwiki;' + IR_ILK)
rp(QKH, [P(1124, 1141, 'Yelü Dashi\'s foundation', '耶律大石之开国',
           'From Yelü Dashi\'s proclamation at Kedun (1124): the march west, the base on the Emil, the titles of emperor and gurkhan (1131–1132), Balasagun (1134), the failed expedition against the Jin (1134), Khujand (1137), until Qatwan (1141).',
           '自耶律大石于可敦城自立（1124年）起：西进，叶密立建营，称帝号菊儿汗（1131—1132年），取八剌沙衮（1134年），东征金朝失利（1134年），忽毡之战（1137年），至卡特万之战（1141年）止。'),
         P(1141, 1177, 'Suzerainty over Transoxiana and Khwarazm', '宗主河中与花剌子模',
           'From Qatwan (1141): tribute from Khwarazm and the Kara-Khanids, Tabuyan\'s regency and the Jin envoy killed (1146), Yilie\'s census of 84,500 households, Pusuwan\'s regency and the expedition against Il-Arslan (1172), until Pusuwan\'s death (1177).',
           '自卡特万之战（1141年）起：花剌子模与喀喇汗纳贡，塔不烟摄政并杀金使（1146年），夷列括户八万四千五百，普速完摄政并征伊尔·阿尔斯兰（1172年），至普速完死（1177年）止。'),
         P(1177, 1211, 'Yelü Zhilugu', '耶律直鲁古',
           'From Zhilugu\'s accession (1177): the support of Tekish and then wars with him, Andkhud (1204), the revolts of the vassals, the defeat by Muhammad II near Talas (1210), until Kuchlug seized the gurkhan (1211).',
           '自直鲁古即位（1177年）起：先助特克什继而与之交战，安德胡德之战（1204年），诸藩反叛，于怛逻斯附近败于摩诃末二世（1210年），至屈出律擒菊儿汗（1211年）止。'),
         P(1211, 1218, 'Kuchlug', '屈出律',
           'Short phase: Kuchlug\'s usurpation changed the ruling house and the regime\'s religious policy seven years before the Mongol conquest. From the seizure of Zhilugu (1211): the loss of Transoxiana to Khwarazm, Kuchlug\'s rule in his own name (1213) and the persecution of Muslims at Kashgar and Khotan, until Jebe killed him (1218).',
           '短阶段：屈出律篡位改变统治家族与宗教政策，距蒙古征服仅七年。自擒直鲁古（1211年）起：河中失于花剌子模，屈出律自立（1213年）并迫害喀什噶尔与和田之穆斯林，至为哲别所杀（1218年）止。')], src='enwiki;zhwiki;' + IR_QK)
rp(KHZ, [P(1141, 1172, 'Atsiz and Il-Arslan between the Seljuks and the Qara Khitai', '塞尔柱与西辽之间之阿特西兹与伊尔·阿尔斯兰',
           'From Qatwan (1141): Atsiz\'s raids into Khorasan, tribute to the Qara Khitai, Sanjar\'s campaigns (1143, 1147), Jand and Mangyshlak, Il-Arslan\'s war on Samarkand (1158), until the Qara Khitai expedition and Il-Arslan\'s death (1172).',
           '自卡特万之战（1141年）起：阿特西兹进袭呼罗珊，向西辽纳贡，桑贾尔之征（1143、1147年），取毡的与曼格什拉克，伊尔·阿尔斯兰攻撒马尔罕（1158年），至西辽来征及伊尔·阿尔斯兰卒（1172年）止。'),
         P(1172, 1200, 'Tekish', '特克什',
           'From Tekish\'s accession (1172): the war with Sultan Shah, the break with the Qara Khitai, the victory over Toghrul III (1194) and the conquest of western Iran, the caliph\'s recognition (1198), until his death (1200).',
           '自特克什即位（1172年）起：与苏丹沙之战，与西辽决裂，败图格里勒三世（1194年）并征服伊朗西部，获哈里发承认（1198年），至其卒（1200年）止。'),
         P(1200, 1220, 'Muhammad II', '摩诃末二世',
           'From Muhammad II\'s accession (1200): the Ghurid war and Andkhud (1204), the conquest of Transoxiana and the end of the Kara-Khanids (1210–1212), Firozkoh and Ghazna (1215), western Iran (1217), the Otrar massacre (1218), until the Mongol conquest and his death (1220).',
           '自摩诃末二世即位（1200年）起：与古尔交战及安德胡德之战（1204年），征服河中、灭喀喇汗（1210—1212年），取菲罗兹科赫与加兹尼（1215年），伊朗西部（1217年），讹答剌事件（1218年），至蒙古征服及其卒（1220年）止。'),
         P(1220, 1231, 'Jalal al-Din', '扎兰丁',
           'From Jalal al-Din\'s succession (1220): Parwan (1221) and the Indus (1221), the years in the Punjab, the return to Iran, Tabriz and the Georgian wars (1225–1228), Yassıçemen (1230), until his death (1231).',
           '自扎兰丁嗣位（1220年）起：八鲁湾之战（1221年）与印度河之战（1221年），旁遮普岁月，返回伊朗，据大不里士并与格鲁吉亚交战（1225—1228年），亚瑟切门之战（1230年），至其卒（1231年）止。')], src='enwiki;' + IR_ATS)

# ------------------------------------------------------------------ 4. RULERS (enwiki lists checked row by row; zhwiki and Iranica cross-check)
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in B3}
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert,
             start_precision=sp if s != '' else 'unknown', end_precision=ep if e != '' else ('unknown' if s != '' and sp != 'floruit' else ''),
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
MALIK, SULTAN, AMIR, KHAN, EMP, KWS = 'title.malik', 'title.sultan', 'title.amir_aimier', 'title.khan_kehan', 'title.emperor', 'title.khwarazmshah'

# --- Ghurids (enwiki "Ghurid dynasty" (List of rulers); Iranica "Ghurids")
LG = ('enwiki "Ghurid dynasty" (List of rulers); Iranica "Ghurids"', '英文维基“古尔王朝”（君主列表）；伊朗百科“古尔王朝”')
SG = 'enwiki;' + IR_GHU
DROP('R005953', 'S179: Amir Banji is known only from the court genealogy (traditional start, 8th century), before the span')
DROP('R005954', 'S179: Amir Suri is known only from Juzjani\'s genealogy ("9th–10th century"), before the span')
DROP('R005955', 'S179: Muhammad ibn Suri, defeated and captured by Mahmud (1011), ruled before the span' + ('' if A1 else ' (D1 b counts from his son\'s investiture)'))
if A1:
    for rid, nm in (('R005956', 'Abu Ali ibn Muhammad (1011–1035)'), ('R005957', 'Muhammad ibn Abbas (1060–1080)'), ('R005958', 'Qutb al-Din Hasan (1080–1100)'),
                    ('R005959', 'Izz al-Din Husayn (1100–1146)')):
        DROP(rid, f'S179 D1 a: {nm} was a vassal chief under the Ghaznavids or Seljuks, before the span (nominal start)')
else:
    R(GHU, 'R005956', 'Abu Ali ibn Muhammad', '阿布·阿里·伊本·穆罕默德', 1011, 1035, MALIK, lst=LG, src=SG, x_en='son of Muhammad ibn Suri, invested by Mahmud of Ghazni (a prince of the house: investiture); built mosques and madrasas', x_zh='穆罕默德·伊本·苏里之子，受加兹尼之马哈茂德册立（王族之人：属册封）；兴建清真寺与经学院')
    R(GHU, '', 'Abbas ibn Shith', '阿巴斯·伊本·希斯', 1035, 1060, MALIK, lst=LG, src=SG, x_en='nephew of Abu Ali, whom he overthrew; deposed after the Ghurids appealed to Ibrahim of Ghazna', x_zh='阿布·阿里之侄，推翻之；古尔人求援于加兹尼之易卜拉欣后被废')
    R(GHU, 'R005957', 'Muhammad ibn Abbas', '穆罕默德·伊本·阿巴斯', 1060, 1080, MALIK, lst=LG, src=SG, x_en='set up as chief by Ibrahim of Ghazna (Iranica; legacy dates 1000–1080 corrected)', x_zh='加兹尼之易卜拉欣立为首领（伊朗百科；旧年代1000—1080年已改正）')
    R(GHU, 'R005958', 'Qutb al-Din Hasan', '古特卜丁·哈桑', 1080, 1100, MALIK, lst=LG, src=SG, x_en='the first of the house with an honorific title (Iranica)', x_zh='家族中首位有尊号者（伊朗百科）')
    R(GHU, 'R005959', 'Izz al-Din Husayn', '伊兹丁·侯赛因', 1100, 1146, MALIK, lst=LG, src=SG, x_en='Sanjar\'s vassal after the raid of 1107–1108, sending mail coats and dogs as tribute (Iranica)', x_zh='1107—1108年桑贾尔进袭后为其藩臣，贡锁子甲与犬（伊朗百科）')
R(GHU, 'R005960', 'Sayf al-Din Suri', '赛福丁·苏里', 1148 if A1 else 1146, 1149, MALIK, lst=LG, src=SG,
  x_en=('succeeded in 1146 (row clipped to the span, D1 a); ' if A1 else '') + 'took Ghazna (1148) and was crucified by Bahram Shah (1149)',
  x_zh=('1146年嗣位（本行按D1 a截至起年）；' if A1 else '') + '取加兹尼（1148年），为巴赫拉姆沙所钉死（1149年）')
R(GHU, 'R005961', 'Baha al-Din Sam I', '巴哈丁·萨姆一世', 1149, 1149, MALIK, lst=LG, src=SG, x_en='died on the march to Ghazna', x_zh='进军加兹尼途中卒')
R(GHU, 'R005962', 'Ala al-Din Husayn', '阿拉丁·侯赛因', 1149, 1161, SULTAN, alt_en='Jahansuz', alt_zh='焚世者', lst=LG, src=SG, x_en='styled himself al-sultan al-mu\'azzam; captive of Sanjar after Nab (1152–1154), then restored', x_zh='自称“至尊苏丹”；纳卜之败后为桑贾尔所囚（1152—1154年），后复位')
R(GHU, 'R005963', 'Sayf al-Din Muhammad', '赛福丁·穆罕默德', 1161, 1163, MALIK, lst=LG, src=SG, x_en='killed fighting the Oghuz of Balkh (title malik in the list; legacy sultan corrected)', x_zh='与巴尔赫之乌古斯交战阵亡（列表作马利克；旧称苏丹已改正）')
R(GHU, 'R005964', 'Ghiyath al-Din Muhammad', '吉亚斯丁·穆罕默德', 1163, 1203, SULTAN, lst=LG, src=SG, x_en='senior sultan at Firozkoh; died 13 March 1203', x_zh='菲罗兹科赫之正苏丹；1203年3月13日卒')
R(GHU, 'R005965', 'Muhammad of Ghor', '穆罕默德·古尔', 1173, 1206, SULTAN, alt_en='Mu\'izz al-Din Muhammad', alt_zh='穆伊兹丁·穆罕默德', lst=LG, src=SG, x_en='junior sultan at Ghazna in the dyarchy from 1173, sole sultan 1203–1206 (the list gives 1203–1206); assassinated 15 March 1206', x_zh='1173年起于加兹尼为共治之副苏丹，1203—1206年为唯一苏丹（列表作1203—1206年）；1206年3月15日遇刺')
R(GHU, 'R005966', 'Ghiyath al-Din Mahmud', '吉亚斯丁·马哈茂德', 1206, 1212, SULTAN, lst=LG, src=SG, x_en='son of Ghiyath al-Din Muhammad; acknowledged the Khwarazmshah; murdered', x_zh='吉亚斯丁·穆罕默德之子；承认花剌子模沙；被杀')
R(GHU, 'R005967', 'Baha al-Din Sam III', '巴哈丁·萨姆三世', 1212, 1213, SULTAN, lst=LG, src=SG)
R(GHU, 'R005968', 'Ala al-Din Atsiz', '阿拉丁·阿特西兹', 1213, 1214, SULTAN, lst=LG, src=SG, x_en='son of Ala al-Din Husayn; killed in battle with Taj al-Din Yildiz', x_zh='阿拉丁·侯赛因之子；与塔吉丁·伊勒迪兹交战阵亡')
R(GHU, 'R005969', 'Ala al-Din Ali', '阿拉丁·阿里', 1214, 1215, SULTAN, alt_en='Zia al-Din Ali', alt_zh='齐亚丁·阿里', lst=LG, src=SG, x_en='the last sultan, deposed by Muhammad II at Firozkoh (Iranica)', x_zh='末代苏丹，于菲罗兹科赫为摩诃末二世所废（伊朗百科）')

# --- Samanids (enwiki "Samanid Empire" (List of rulers); Archnet)
LS = ('enwiki "Samanid Empire" (List of rulers)', '英文维基“萨曼王朝”（君主列表）')
SS = 'enwiki;' + ARCH
if not A2:
    R(SMN, '', 'Nuh ibn Asad', '努赫·伊本·阿萨德', 819, 841, AMIR, lst=LS, src=SS, x_en='amir of Samarkand, the eldest of the four brothers; took Isfijab (839–840)', x_zh='撒马尔罕埃米尔，四兄弟之长；取伊斯菲贾卜（839—840年）')
    R(SMN, '', 'Ahmad ibn Asad', '艾哈迈德·伊本·阿萨德', 841, 864, AMIR, lst=LS, src=SS, x_en='amir of Farghana from 819, joint ruler of Samarkand from 841 and of most of Transoxiana from 855; died 864/865', x_zh='819年起为费尔干纳埃米尔，841年起共治撒马尔罕，855年起统治河中大部；864/865年卒')
R(SMN, 'R006063', 'Nasr I', '纳斯尔一世', SM0 if A2 else 864, 892, AMIR, lst=LS, src=SS,
  x_en=('amir in Samarkand from 864/865, invested with all Transoxiana in 875; ' if A2 else 'invested with all Transoxiana in 875; ') + 'Isma\'il ruled in effect from 888 while recognising him',
  x_zh=('864/865年起为撒马尔罕埃米尔，875年受封统辖整个河中；' if A2 else '875年受封统辖整个河中；') + '888年起伊斯玛仪实掌大权而仍奉之')
R(SMN, 'R006064', 'Isma\'il Samani', '伊斯玛仪·萨曼尼', 892, 907, AMIR, lst=LS, src=SS, x_en='received Khorasan after his victory at Balkh (900)', x_zh='巴尔赫之胜（900年）后受封呼罗珊')
R(SMN, 'R006065', 'Ahmad Samani', '艾哈迈德·萨曼尼', 907, 914, AMIR, lst=LS, src=SS, x_en='murdered by his slaves', x_zh='为其奴仆所杀')
R(SMN, 'R006066', 'Nasr II', '纳斯尔二世', 914, 943, AMIR, lst=LS, src=SS, x_en='abdicated after the Isma\'ili crisis at court', x_zh='宫廷伊斯玛仪派风波后退位')
R(SMN, 'R006067', 'Nuh I', '努赫一世', 943, 947, AMIR, lst=LS, src=SS, x_en='first reign; driven from Bukhara by Abu Ali Chaghani\'s revolt', x_zh='第一次在位；为阿布·阿里·恰加尼之叛逐出布哈拉')
R(SMN, '', 'Ibrahim ibn Ahmad', '易卜拉欣·伊本·艾哈迈德', 947, 947, AMIR, role='rival_claimant', lst=LS, src=SS, x_en='son of Ahmad Samani, set up in Bukhara by Abu Ali Chaghani; blinded when Nuh returned', x_zh='艾哈迈德·萨曼尼之子，阿布·阿里·恰加尼立于布哈拉；努赫复位后被刺瞎')
R(SMN, '', 'Nuh I', '努赫一世', 947, 954, AMIR, lst=LS, src=SS, x_en='second reign', x_zh='第二次在位')
R(SMN, 'R006068', 'Abd al-Malik I', '阿卜杜勒·马利克一世', 954, 961, AMIR, lst=LS, src=SS, x_en='killed in a fall from his horse; succession crisis', x_zh='坠马而死；继承危机')
R(SMN, 'R006069', 'Mansur I', '曼苏尔一世', 961, 976, AMIR, lst=LS, src=SS, x_en='raised by the court party against Alptigin\'s candidate', x_zh='朝臣一派所立，拒阿尔普特勤之人选')
R(SMN, 'R006070', 'Nuh II', '努赫二世', 976, 997, AMIR, lst=LS, src=SS, x_en='briefly driven from Bukhara by Harun Bughra Khan (992), who set up Abd al-Aziz ibn Nuh as his puppet (not listed: installed by the Kara-Khanids, V1)', x_zh='一度为哈仑·布格拉汗逐出布哈拉（992年），后者立阿卜杜勒·阿齐兹·伊本·努赫为傀儡（不列：喀喇汗所立，V1）')
R(SMN, 'R006071', 'Mansur II', '曼苏尔二世', 997, 999, AMIR, lst=LS, src=SS, x_en='deposed and blinded by Fa\'iq and Begtuzun', x_zh='为法伊克与贝格图尊所废并刺瞎')
R(SMN, 'R006072', 'Abd al-Malik II', '阿卜杜勒·马利克二世', 999, 999, AMIR, lst=LS, src=SS, x_en='carried off by the Kara-Khanid Nasr when Bukhara fell (October 999); his brother Isma\'il Muntasir (1000–1005) is the nominal end', x_zh='布哈拉陷落时为喀喇汗之纳斯尔所执（999年10月）；其弟伊斯玛仪·蒙塔西尔（1000—1005年）为名义终止')

# --- Ghaznavids (enwiki "Ghaznavid Empire" (List of rulers); Iranica "Ghaznavids")
LZ = ('enwiki "Ghaznavid Empire" (List of rulers)', '英文维基“加兹尼王朝”（君主列表）')
SZ = 'enwiki;' + IR_GHZ
if A3:
    R(GHZ, 'R007356', 'Sabuktigin', '苏布克特勤', 977, 997, AMIR, lst=LZ, src=SZ, x_en='governor of Ghazna for twenty years with the Samanids\' names on his coins (Iranica)', x_zh='任加兹尼总督二十年，钱币署萨曼之名（伊朗百科）')
    R(GHZ, 'R007357', 'Ismail', '伊斯玛仪', 997, 998, AMIR, alt_en='Ismail of Ghazni', alt_zh='加兹尼的伊斯玛仪', lst=LZ, src=SZ, x_en='son of Sabuktigin; did homage to the Samanid amir; defeated by Mahmud', x_zh='苏布克特勤之子；向萨曼埃米尔称臣；为马哈茂德所败')
else:
    DROP('R007356', 'S179 D3 b: Sabuktigin governed Ghazna under the Samanids before the span (nominal start)')
    DROP('R007357', 'S179 D3 b: Ismail, who did homage to the Samanid amir, ruled before the span')
R(GHZ, 'R007358', 'Mahmud of Ghazni', '马哈茂德', 998 if A3 else 999, 1030, SULTAN, alt_en='Yamin al-Dawla', alt_zh='亚明·道拉', lst=LZ, src=SZ,
  x_en=('' if A3 else 'won Ghazna in 998 (row clipped to the span, D3 b); ') + 'independent of the Samanids from 999, with titles from the caliph al-Qadir (Iranica)',
  x_zh=('' if A3 else '998年得加兹尼（本行按D3 b截至起年）；') + '999年起脱离萨曼独立，受哈里发卡迪尔封号（伊朗百科）')
R(GHZ, 'R007359', 'Muhammad', '穆罕默德', 1030, 1030, SULTAN, alt_en='Jalal al-Dawla', alt_zh='贾拉勒·道拉', lst=LZ, src=SZ, x_en='first reign; deposed and blinded by Mas\'ud', x_zh='第一次在位；为马苏德所废并刺瞎')
R(GHZ, 'R007360', 'Mas\'ud I', '马苏德一世', 1030, 1041, SULTAN, lst=LZ, src=SZ, x_en='overthrown after Dandanaqan and killed (legacy end 1040 corrected to the list)', x_zh='丹丹坎之战后被推翻并被杀（旧终年1040年按列表改正）')
R(GHZ, 'R007361', 'Muhammad', '穆罕默德', 1041, 1041, SULTAN, alt_en='Jalal al-Dawla', alt_zh='贾拉勒·道拉', lst=LZ, src=SZ, x_en='second reign, raised on Mas\'ud\'s removal (legacy start 1040 corrected)', x_zh='第二次在位，马苏德被废后复立（旧始年1040年已改正）')
R(GHZ, 'R007362', 'Mawdud', '毛杜德', 1041, 1048, SULTAN, lst=LZ, src=SZ, x_en='defeated Muhammad at Nangrahar', x_zh='于楠格哈尔败穆罕默德')
R(GHZ, 'R007363', 'Mas\'ud II', '马苏德二世', 1048, 1048, SULTAN, lst=LZ, src=SZ)
R(GHZ, 'R007364', 'Ali', '阿里', 1048, 1049, SULTAN, lst=LZ, src=SZ)
R(GHZ, 'R007365', 'Abd al-Rashid', '阿卜杜勒·拉希德', 1049, 1052, SULTAN, lst=LZ, src=SZ, x_en='killed with eleven princes by Toghrul', x_zh='与十一位王子同为托格鲁尔所杀')
R(GHZ, 'R007366', 'Toghrul', '托格鲁尔', 1052, 1053, SULTAN, role='rival_claimant', lst=LZ, src=SZ, x_en='a Turkic ghulam general who usurped the throne after massacring the princes (A.3: usurper)', x_zh='突厥古拉姆将领，屠戮诸王子后篡位（A.3：篡位者）')
R(GHZ, 'R007367', 'Farrukh-Zad', '法鲁赫扎德', 1053, 1059, SULTAN, lst=LZ, src=SZ)
R(GHZ, 'R007368', 'Ibrahim', '易卜拉欣', 1059, 1099, SULTAN, lst=LZ, src=SZ, x_en='made peace with the Seljuks; set up a Ghurid chief (Iranica)', x_zh='与塞尔柱议和；扶立古尔首领（伊朗百科）')
R(GHZ, 'R007369', 'Mas\'ud III', '马苏德三世', 1099, 1115, SULTAN, lst=LZ, src=SZ)
R(GHZ, 'R007370', 'Shir-Zad', '希尔扎德', 1115, 1116, SULTAN, lst=LZ, src=SZ, x_en='murdered by his brother Arslan', x_zh='为其弟阿尔斯兰所杀')
R(GHZ, 'R007371', 'Arslan Shah', '阿尔斯兰沙', 1116, 1117, SULTAN, lst=LZ, src=SZ, x_en='overthrown by Bahram Shah with Sanjar\'s army', x_zh='为借桑贾尔之军之巴赫拉姆沙所推翻')
R(GHZ, 'R007372', 'Bahram Shah', '巴赫拉姆沙', 1117, 1157, SULTAN, lst=LZ, src=SZ, x_en='enthroned with Sanjar\'s help and paid a heavy tribute (Iranica; investiture of a prince of the house); lost Ghazna to Ala al-Din Husayn (1150) and recovered it', x_zh='借桑贾尔之助即位并纳重贡（伊朗百科；册封王族之人）；加兹尼失于阿拉丁·侯赛因（1150年）后收复')
R(GHZ, 'R007373', 'Khusrau Shah', '霍斯鲁沙', 1157, 1160, SULTAN, lst=LZ, src=SZ)
R(GHZ, 'R007374', 'Khusrau Malik', '霍斯鲁·马利克', 1160, 1186, SULTAN, lst=LZ, src=SZ, x_en='ruled from Lahore; surrendered to Mu\'izz al-Din (1186) and was executed', x_zh='据拉合尔统治；向穆伊兹丁投降（1186年）后被处死')

# --- Kara-Khanids (enwiki "Kara-Khanid Khanate" (Monarchs); zhwiki "回鹘可汗列表" (喀喇汗国, 东喀喇汗国); Iranica "Ilak-khanids")
LK = ('enwiki "Kara-Khanid Khanate" (Monarchs); zhwiki "回鹘可汗列表"', '英文维基“喀喇汗国”（君主）；中文维基“回鹘可汗列表”')
SK = 'enwiki;zhwiki;' + IR_ILK
if A4:
    DROP('R006163', 'S179 D4 a: Bilge Kül Qadir Khan is known only from Pritsak\'s reconstruction (traditional start, 840)')
    DROP('R006164', 'S179 D4 a: Bazir Arslan Khan is known only from later tradition, before the span')
    DROP('R006165', 'S179 D4 a: Oghulchak Khan, Satuq\'s uncle, is known from the hagiographic Tazkirat al-Bughrakhan, before the span')
else:
    R(KKH, 'R006163', 'Bilge Kul Qadır Khan', '阙毗伽·卡迪尔汗', 840, 893, KHAN, sp='circa', ep='circa', cert='disputed', lst=LK, src=SK, x_en='the first khan in Pritsak\'s reconstruction; zhwiki "c. 840"', x_zh='普里查克所拟之首位可汗；中文维基作“840年左右”')
    R(KKH, 'R006164', 'Bazir Arslan Khan', '巴齐尔·阿尔斯兰汗', 893, 920, KHAN, sp='circa', ep='circa', cert='disputed', lst=LK, src=SK, x_en='zhwiki "late 9th century"', x_zh='中文维基作“9世纪末”')
    R(KKH, 'R006165', 'Oghulchak Khan', '奥古尔恰克汗', 893, 940, KHAN, sp='circa', ep='circa', cert='disputed', lst=LK, src=SK, x_en='at Kashgar; uncle of Satuq (enwiki 893–940; legacy 920–942)', x_zh='据喀什噶尔；萨图克之叔（英文维基作893—940年；旧数据920—942年）')
R(KKH, 'R006166', 'Satuq Bughra Khan', '萨图克·布格拉汗', 942, 955, KHAN, sp='circa', cert='probable', lst=LK, src=SK, x_en='the first Kara-Khanid to embrace Islam (Iranica); took power over the Karluks in 942 (enwiki; zhwiki 934)', x_zh='首位皈依伊斯兰之喀喇汗（伊朗百科）；942年夺取葛逻禄之权（英文维基；中文维基作934年）')
R(KKH, 'R006167', 'Musa Baytash Khan', '穆萨·拜塔什汗', 955, 971, KHAN, ep='circa', cert='disputed', lst=LK, src=SK, x_en='son of Satuq; Bughra khan (enwiki 955–971; zhwiki 956–971; legacy end 958 corrected)', x_zh='萨图克之子；布格拉汗（英文维基作955—971年；中文维基956—971年；旧终年958年已改正）')
R(KKH, 'R006168', 'Sulayman Arslan Khan', '苏莱曼·阿尔斯兰汗', 958, 970, KHAN, sp='circa', ep='circa', cert='disputed', lst=LK, src=SK, x_en='the Arslan khan beside Musa (enwiki 958–970; not in zhwiki)', x_zh='与穆萨并立之阿尔斯兰汗（英文维基作958—970年；中文维基不载）')
R(KKH, 'R006169', 'Ali Arslan Khan', '阿里·阿尔斯兰汗', 970, 998, KHAN, sp='circa', lst=LK, src=SK, x_en='son of Musa; great khagan, killed fighting the Buddhists of Khotan (enwiki; zhwiki 971–998)', x_zh='穆萨之子；大可汗，与于阗佛教徒交战阵亡（英文维基；中文维基作971—998年）')
R(KKH, '', 'Harun Bughra Khan', '哈仑·布格拉汗', '', 992, KHAN, alt_en='Hasan ibn Sulayman', alt_zh='哈桑·伊本·苏莱曼', lst=LK, src=SK, x_en='grandson of Satuq; Bughra khan of Balasagun who took Isfijab, Farghana, Samarkand and Bukhara (990–992) and died on his way back (992); zhwiki 991–993', x_zh='萨图克之孙；八剌沙衮之布格拉汗，取伊斯菲贾卜、费尔干纳、撒马尔罕与布哈拉（990—992年），回师途中卒（992年）；中文维基作991—993年')
DROP('R006170', 'S179: Nasr ibn Ali (the Ilig Khan, 998–1012/1013), conqueror of Transoxiana, held the western appanage under his brother Ahmad, the head of the dynasty (A.3: sub-rulers omitted)')
R(KKH, 'R006171', 'Ahmad Toghan Khan', '艾哈迈德·托干汗', 998, 1017, KHAN, alt_en='Ahmad Arslan Qara Khan', alt_zh='艾哈迈德·阿尔斯兰·喀喇汗', lst=LK, src=SK, x_en='son of Ali Arslan Khan; head of the dynasty in Zhetysu and Chach (legacy start 1012 corrected; zhwiki 998–1015)', x_zh='阿里·阿尔斯兰汗之子；据七河与赭时为王族之长（旧始年1012年已改正；中文维基作998—1015年）')
R(KKH, 'R006172', 'Mansur Arslan Khan', '曼苏尔·阿尔斯兰汗', 1017, 1024, KHAN, lst=LK, src=SK, x_en='son of Ali Arslan Khan (zhwiki 1015–1024)', x_zh='阿里·阿尔斯兰汗之子（中文维基作1015—1024年）')
R(KKH, '', 'Muhammad Toghan Khan', '穆罕默德·托干汗', 1024, 1026, KHAN, lst=LK, src=SK, x_en='son of Harun Bughra Khan; the Hasanid branch became dominant (zhwiki "Ahmad II", 1024–1026)', x_zh='哈仑·布格拉汗之子；哈桑系自此居优势（中文维基作“阿赫马”，1024—1026年）')
R(KKH, 'R006174', 'Yusuf Qadir Khan', '玉素甫·卡迪尔汗', 1026, 1032, KHAN, lst=LK, src=SK, x_en='son of Harun Bughra Khan; held Kashgar and conquered Khotan (1006); head of the dynasty from 1026 (legacy start 1024 corrected)', x_zh='哈仑·布格拉汗之子；据喀什噶尔，征服和田（1006年）；1026年起为王族之长（旧始年1024年已改正）')
DROP('R006173', 'S179: Ali Tegin held Bukhara and Samarkand as a rival appanage (1020–1034) under the senior khans of Balasagun (A.3: sub-rulers omitted; noted in the span)')
R(KKH, 'R023538', 'Sulayman Arslan Khan', '苏莱曼·阿尔斯兰汗', 1032, 1056, KHAN, sp='circa', lst=LK, src=SK, x_en='son of Yusuf Qadir Khan; great khagan from 1032 (zhwiki; enwiki 1034), of the Eastern khanate after the division', x_zh='玉素甫·卡迪尔汗之子；1032年起为大可汗（中文维基；英文维基作1034年），分裂后为东汗国之汗')
R(KKH, 'R023539', 'Muhammad Bughra Khan', '穆罕默德·布格拉汗', 1056, 1057, KHAN, lst=LK, src=SK)
R(KKH, 'R023540', 'Ibrahim ibn Muhammad', '易卜拉欣·伊本·穆罕默德', 1057, 1059, KHAN, lst=LK, src=SK, x_en='zhwiki 1057–1062', x_zh='中文维基作1057—1062年')
R(KKH, 'R023541', 'Mahmud Toghrul Qara Khan', '马哈茂德·托格鲁勒·喀喇汗', 1059, 1075, KHAN, lst=LK, src=SK, x_en='zhwiki 1062–1074', x_zh='中文维基作1062—1074年')
R(KKH, 'R023542', 'Umar', '欧麦尔', 1075, 1075, KHAN, lst=LK, src=SK)
R(KKH, 'R023543', 'Hasan Bughra Khan', '哈桑·布格拉汗', 1075, 1102, KHAN, alt_en='Abu Ali al-Hasan', alt_zh='阿布·阿里·哈桑', lst=LK, src=SK, x_en='Tabghach Bughra Khan of Kashgar', x_zh='喀什噶尔之桃花石·布格拉汗')
R(KKH, 'R023544', 'Ahmad Arslan Khan', '艾哈迈德·阿尔斯兰汗', 1102, 1128, KHAN, lst=LK, src=SK, x_en='invaded Transoxiana and briefly held Termez (zhwiki 1102–1132)', x_zh='入侵河中，一度据铁尔梅兹（中文维基作1102—1132年）')
R(KKH, 'R023545', 'Ibrahim ibn Ahmad', '易卜拉欣·伊本·艾哈迈德', 1128, 1158, KHAN, lst=LK, src=SK, x_en='degraded to Ilig Türkmen by the Qara Khitai (1134) and moved to Kashgar (Iranica; zhwiki 1132–1158)', x_zh='为西辽降为“突厥蛮之伊利克”（1134年），移居喀什噶尔（伊朗百科；中文维基作1132—1158年）')
R(KKH, 'R023546', 'Muhammad ibn Ibrahim', '穆罕默德·伊本·易卜拉欣', 1158, 1180, KHAN, ep='circa', cert='disputed', lst=LK, src=SK, x_en='end unknown in enwiki; zhwiki "c. 1180"', x_zh='英文维基终年不详；中文维基作“1180年左右”')
R(KKH, 'R023547', 'Yusuf ibn Muhammad', '玉素甫·伊本·穆罕默德', 1180, 1205, KHAN, sp='circa', cert='disputed', lst=LK, src=SK, x_en='the khan of Kashgar who died in 1205 without a successor (Iranica)', x_zh='1205年卒而无嗣之喀什噶尔汗（伊朗百科）')
if A5:
    DROP('R023548', 'S179 D5 a: Abu\'l-Fath Muhammad was a hostage at Balasagun from 1204 and was murdered on his release (1211): not a reigning khan (nominal end)')
else:
    R(KKH, 'R023548', 'Abu\'l-Fath Muhammad', '阿布勒法特·穆罕默德', 1205, 1211, KHAN, cert='disputed', lst=LK, src=SK, x_en='held hostage at Balasagun from the revolt of 1204; released by Kuchlug and murdered at Kashgar (1211)', x_zh='1204年起事后为质于八剌沙衮；获屈出律释放，于喀什噶尔被杀（1211年）')

# --- Western Kara-Khanids (enwiki "Kara-Khanid Khanate" (Western Karakhanids); zhwiki "回鹘可汗列表" (西喀喇汗国))
LW = ('enwiki "Kara-Khanid Khanate" (Western Karakhanids); zhwiki "回鹘可汗列表"', '英文维基“喀喇汗国”（西喀喇汗）；中文维基“回鹘可汗列表”')
R(WKK, 'R006175', 'Ibrahim Tamghach Khan', '易卜拉欣·桃花石汗', 1042, 1068, KHAN, sp='circa', alt_en='Böritigin', alt_zh='博里特勤', lst=LW, src=SK, x_en='son of Nasr ibn Ali; held Samarkand from c. 1040 (Iranica r. 1040–1069); row clipped to the span', x_zh='纳斯尔·伊本·阿里之子；约1040年起据撒马尔罕（伊朗百科作1040—1069年在位）；本行截至起年')
R(WKK, 'R006176', 'Shams al-Mulk Nasr', '沙姆斯·穆勒克·纳斯尔', 1068, 1080, KHAN, lst=LW, src=SK, x_en='married Aisha, daughter of Alp Arslan', x_zh='娶阿尔普·阿尔斯兰之女阿伊莎')
R(WKK, 'R006177', 'Khidr Khan', '希德尔汗', 1080, 1081, KHAN, lst=LW, src=SK)
R(WKK, 'R023533', 'Ahmad ibn Khidr', '艾哈迈德·伊本·希德尔', 1081, 1089, KHAN, lst=LW, src=SK, x_en='deposed by Malik-Shah (1089); restored under the Seljuks during the gap and executed by the ulama (1095)', x_zh='为马利克沙所废（1089年）；依附中断期间由塞尔柱复立，1095年为乌莱玛处死')
R(WKK, 'R023534', 'Ibrahim Tabghach Khan', '易卜拉欣·桃花石汗', 1141, 1156, KHAN, alt_en='Ibrahim ibn Muhammad', alt_zh='易卜拉欣·伊本·穆罕默德', lst=LW, src=SK, x_en='brother of Mahmud, installed by Yelü Dashi after Qatwan (Iranica): investiture of a prince of the house', x_zh='马哈茂德之弟，卡特万之战后耶律大石所立（伊朗百科）：册封王族之人')
R(WKK, 'R023535', 'Ali Chaghri Khan', '阿里·恰格里汗', 1156, 1161, KHAN, lst=LW, src=SK, x_en='persecuted the Karluks, which brought Il-Arslan\'s invasion (1158); zhwiki 1156–1160', x_zh='迫害葛逻禄，引致伊尔·阿尔斯兰入侵（1158年）；中文维基作1156—1160年')
R(WKK, 'R023536', 'Mas\'ud Tabghach Khan', '马苏德·桃花石汗', 1161, 1171, KHAN, lst=LW, src=SK, x_en='zhwiki 1161–1170', x_zh='中文维基作1161—1170年')
R(WKK, 'R023537', 'Muhammad Tabghach Khan', '穆罕默德·桃花石汗', 1171, 1178, KHAN, lst=LW, src=SK)
R(WKK, 'R006179', 'Ibrahim Arslan Khan', '易卜拉欣·阿尔斯兰汗', 1178, 1202, KHAN, alt_en='Ibrahim ibn Husayn', alt_zh='易卜拉欣·伊本·侯赛因', lst=LW, src=SK, x_en='zhwiki 1179–1203 (legacy Chinese name corrected to the title form)', x_zh='中文维基作1179—1203年（旧中文名改为称号形式）')
R(WKK, 'R006180', 'Uthman ibn Ibrahim', '奥斯曼·伊本·易卜拉欣', 1202, 1212, KHAN, lst=LW, src=SK, x_en='submitted to Muhammad II (1209–1210) and married his daughter; executed after the rising of Samarkand (1212; Iranica)', x_zh='臣服摩诃末二世（1209—1210年）并娶其女；撒马尔罕起事后被处死（1212年；伊朗百科）')

# --- Qara Khitai (enwiki "Qara Khitai" (sovereigns) and the rulers' articles; zhwiki "西辽")
LQ = ('enwiki "Qara Khitai" and the rulers\' articles; zhwiki "西辽"', '英文维基“西辽”及诸君条目；中文维基“西辽”')
SQ = 'enwiki;zhwiki;' + IR_QK
R(QKH, 'R008583', 'Yelü Dashi', '耶律大石', 1124, 1143, EMP, alt_en='Emperor Dezong of Western Liao', alt_zh='西辽德宗', lst=LQ, src=SQ, x_en='king (wang) from 1124, emperor and gurkhan from 1131–1132', x_zh='1124年称王，1131—1132年称帝并号菊儿汗')
R(QKH, 'R008584', 'Xiao Tabuyan', '萧塔不烟', 1143, 1150, 'title.empress_regent', role='regent', alt_en='Empress Gantian', alt_zh='感天皇后', lst=LQ, src=SQ, x_en='widow of Yelü Dashi, regent for her son; Muslim sources give her full power (legacy start 1144 corrected to the enwiki section, 1143)', x_zh='耶律大石之后，为其子摄政；穆斯林史料称其大权独揽（旧始年1144年按英文维基改为1143年）')
R(QKH, 'R008585', 'Yelü Yilie', '耶律夷列', 1150, 1163, EMP, alt_en='Emperor Renzong of Western Liao', alt_zh='西辽仁宗', lst=LQ, src=SQ, x_en='took the census of 84,500 households (legacy end 1164 corrected; the infobox 1164)', x_zh='括户八万四千五百（旧终年1164年已改正；信息框作1164年）')
R(QKH, 'R008586', 'Yelü Pusuwan', '耶律普速完', 1163, 1177, 'title.empress_regent_shezhenghuangtaihou', role='regent', alt_en='Empress Dowager Chengtian', alt_zh='承天太后', lst=LQ, src=SQ, x_en='sister of Yilie, regent for his son by his will; killed (1177) (legacy name Chengtian and years 1164–1178 corrected to her article)', x_zh='夷列之妹，依遗诏为其子摄政；被杀（1177年）（旧名“承天”及1164—1178年按其条目改正）')
R(QKH, 'R008587', 'Yelü Zhilugu', '耶律直鲁古', 1177, 1211, EMP, lst=LQ, src=SQ, x_en='seized by Kuchlug (1211) and kept as nominal ruler until his death (1213); zhwiki and the infobox 1178', x_zh='为屈出律所擒（1211年），以名义君主留之至其卒（1213年）；中文维基及信息框作1178年')
R(QKH, 'R008588', 'Kuchlug', '屈出律', 1211, 1218, EMP, lst=LQ, src=SQ, x_en='Naiman prince; ruled in Zhilugu\'s name until 1213, then as emperor and gurkhan; killed by Jebe (title as in his enwiki infobox; legacy khan corrected)', x_zh='乃蛮王子；以直鲁古之名统治至1213年，此后自为皇帝与菊儿汗；为哲别所杀（称号依其英文维基信息框；旧称“可汗”已改正）')

# --- Khwarazmshahs (enwiki "Khwarazmian Empire", "Anushtegin dynasty" and the rulers' articles)
LX = ('enwiki "Khwarazmian Empire" and the rulers\' articles', '英文维基“花剌子模帝国”及诸君条目')
SX = 'enwiki;' + IR_ATS
R(KHZ, 'R008154', 'Atsiz', '阿特西兹', 1141, 1156, KWS, alt_en='Ala al-Din Atsiz', alt_zh='阿拉丁·阿特西兹', lst=LX, src=SX, x_en='Khwarazmshah from 1127 under the Seljuks; row from the span start (1141)', x_zh='1127年起于塞尔柱治下为花剌子模沙；本行自起年（1141年）')
R(KHZ, 'R008155', 'Il-Arslan', '伊尔·阿尔斯兰', 1156, 1172, KWS, lst=LX, src=SX, x_en='paid tribute to Sanjar and the gurkhan; died after the Qara Khitai expedition', x_zh='向桑贾尔与菊儿汗纳贡；西辽来征后卒')
R(KHZ, 'R008156', 'Sultan Shah', '苏丹沙', 1172, 1193, KWS, role='rival_claimant', lst=LX, src=SX, x_en='son of Il-Arslan; held Gurganj briefly (1172), then ruled Merv and Sarakhs against Tekish until defeated by the Ghurids (1192) and his death (1193)', x_zh='伊尔·阿尔斯兰之子；一度据玉龙杰赤（1172年），后据梅尔夫与萨拉赫斯与特克什相争，至为古尔所败（1192年）及其卒（1193年）')
R(KHZ, 'R008157', 'Tekish', '特克什', 1172, 1200, KWS, alt_en='Ala al-Din Tekish', alt_zh='阿拉丁·特克什', lst=LX, src=SX, x_en='recognised by the caliph as sultan of Iran, Khorasan and Turkestan (1198)', x_zh='获哈里发承认为伊朗、呼罗珊与突厥斯坦之苏丹（1198年）')
R(KHZ, 'R008158', 'Muhammad II', '摩诃末二世', 1200, 1220, KWS, alt_en='Ala al-Din Muhammad', alt_zh='阿拉丁·摩诃末', lst=LX, src=SX, x_en='reigned 3 August 1200 – December 1220; died on an island in the Caspian', x_zh='1200年8月3日至1220年12月在位；卒于里海岛上')
R(KHZ, 'R008159', 'Jalal al-Din Mangburni', '扎兰丁·芒古比尔提', 1220, 1231, KWS, lst=LX, src=SX, x_en='reigned December 1220 – 15 August 1231', x_zh='1220年12月至1231年8月15日在位')

LEFT = sorted(LEGACY - USED)
assert not LEFT, LEFT

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
for pid in B3:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='', ep=''):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att_all(pid, attr, val, role, nen='', nzh='', cert='probable', src=W):
    """One row per span (V8: the first row primary; V10: rows split across gaps)."""
    for i, (s, e) in enumerate(spans_of(pid)):
        att(pid, attr, val, role, s, e, 'true' if i == 0 else 'false', nen, nzh, cert, src)
ABS, FEUD = 'gov.mon.absolute', 'gov.mon.feudal'
SUN, BUD, TENG = 'rel.sunni_islam', 'rel.buddhism', 'rel.tengrism'
# Ghurids
att_all(GHU, 'government_type', ABS, '', 'Sultans of the Shansabanid house, with lands shared among brothers and the dyarchy of Ghiyath al-Din and Mu\'izz al-Din (1173–1203)', '尚萨巴尼家族之苏丹，诸弟分领其地，吉亚斯丁与穆伊兹丁共治（1173—1203年）')
att(GHU, 'capital', 'place.firozkoh', 'seat', GH0, 1215, 'true', 'Firozkoh, founded by Qutb al-Din Muhammad under Sayf al-Din Suri, the seat of the senior sultans', '菲罗兹科赫，赛福丁·苏里时古特卜丁·穆罕默德所建，为正苏丹之驻地')
att(GHU, 'capital', 'place.ghazni', 'secondary', 1173, 1206, 'false', 'Ghazna, seat of Mu\'izz al-Din in the dyarchy', '加兹尼，共治时穆伊兹丁之驻地')
att_all(GHU, 'religion', SUN, 'official', 'Sunni Islam (the Karramiyya, then the Shafi\'i school under Ghiyath al-Din)', '逊尼派伊斯兰教（先为卡拉米派，吉亚斯丁时改宗沙斐仪派）')
att_all(GHU, 'language', 'lang.persian', 'official', 'Persian of the court and chancery; the Ghurids spoke their own Persian dialect', '宫廷与文书用波斯语；古尔人操其自有之波斯方言')
att_all(GHU, 'ethnic_group', 'eth.tajik', 'ruling', 'The Shansabanid house, of eastern Iranian (Tajik) origin (Iranica: "we can only assume")', '尚萨巴尼家族，东伊朗（塔吉克）出身（伊朗百科：“只能推测”）', cert='disputed')
# Samanids
att_all(SMN, 'government_type', ABS, '', 'Hereditary amirs with a central administration of diwans at Bukhara', '世袭埃米尔，布哈拉设诸迪万之中央行政')
att(SMN, 'capital', 'place.samarkand', 'seat', SM0, 892, 'true', 'Samarkand, the seat of Nuh and Nasr I', '撒马尔罕，努赫与纳斯尔一世之驻地')
att(SMN, 'capital', 'place.bukhara', 'seat', 892, 999, 'false', 'Bukhara, the capital from Isma\'il\'s accession (892)', '布哈拉，伊斯玛仪即位（892年）起为都城')
att_all(SMN, 'religion', SUN, 'official', 'Sunni Islam (Hanafi)', '逊尼派伊斯兰教（哈乃斐派）')
att_all(SMN, 'language', 'lang.persian', 'official', 'New Persian, promoted at court beside Arabic', '新波斯语，宫廷与阿拉伯语并重而倡之')
att(SMN, 'language', 'lang.arabic', 'official', SM0, 999, 'false', 'Arabic of religion, science and much of the chancery', '宗教、科学与部分文书所用阿拉伯语')
att_all(SMN, 'ethnic_group', 'eth.persian', 'ruling', 'The Samanid house, Iranian dehqans from Balkh', '萨曼家族，出自巴尔赫之伊朗德赫干')
# Ghaznavids
att_all(GHZ, 'government_type', ABS, '', 'Sultans with a Persian bureaucracy and a standing army of Turkic ghulams', '苏丹，有波斯官僚与突厥古拉姆常备军')
att(GHZ, 'capital', 'place.ghazni', 'seat', GZ0, 1160, 'true', 'Ghazna, until its loss to the Oghuz (c. 1160; Iranica)', '加兹尼，至约1160年失于乌古斯（伊朗百科）', ep='circa')
att(GHZ, 'capital', 'place.lahore', 'seat', 1160, 1186, 'false', 'Lahore, the regional capital that became the seat after Ghazna was lost', '拉合尔，原为地区首府，加兹尼失陷后为驻地', sp='circa')
att_all(GHZ, 'religion', SUN, 'official', 'Sunni Islam (Hanafi), with the Abbasid caliph\'s recognition', '逊尼派伊斯兰教（哈乃斐派），受阿拔斯哈里发承认')
att_all(GHZ, 'language', 'lang.persian', 'official', 'Persian of the court, poetry and chancery', '宫廷、诗歌与文书所用波斯语')
att_all(GHZ, 'ethnic_group', 'eth.turkic', 'ruling', 'The house of Sabuktigin, Turkic ghulams (of Karluk or Barskhan origin)', '苏布克特勤家族，突厥古拉姆（葛逻禄或拔塞干出身）')
# Kara-Khanids (Eastern)
att_all(KKH, 'government_type', FEUD, '', 'A dual khanate (Arslan and Bughra khagans) with appanages held by princes of the house under the ülüş system', '双汗制（阿尔斯兰与布格拉可汗），王族诸子依“乌卢什”制分领封地')
att(KKH, 'capital', 'place.balasagun', 'seat', KK0, 1134, 'true', 'Balasagun on the Chu, the seat of the senior khan; Kashgar the second seat', '楚河畔之八剌沙衮，大汗驻地；喀什噶尔为第二驻地', sp='circa')
att(KKH, 'capital', 'place.kashgar', 'seat', 1134, KK1, 'false', 'Kashgar, the only capital after the loss of Balasagun (Iranica)', '喀什噶尔，失八剌沙衮后为唯一都城（伊朗百科）', ep='circa' if A5 else '')
if A4:
    att(KKH, 'religion', SUN, 'official', KK0, KK1, 'true', 'Sunni Islam, adopted by Satuq Bughra Khan and, by 960, by the mass of the Turks', '逊尼派伊斯兰教，萨图克·布格拉汗皈依，960年诸突厥大众皈依', sp='circa')
else:
    att(KKH, 'religion', TENG, 'official', 840, 942, 'true', 'The Turkic cult of Tengri before the conversion', '皈依前之突厥腾格里崇拜', cert='disputed', sp='circa', ep='circa')
    att(KKH, 'religion', SUN, 'official', 942, KK1, 'false', 'Sunni Islam from Satuq Bughra Khan', '萨图克·布格拉汗起之逊尼派伊斯兰教', sp='circa')
att_all(KKH, 'language', 'lang.karakhanid', 'official', 'Khaqani Turkic, written in the Arabic script (Kutadgu Bilig)', '哈卡尼突厥语，以阿拉伯字母书写（《福乐智慧》）')
att_all(KKH, 'ethnic_group', 'eth.karluk', 'ruling', 'The house of the Kara-Khans; Karluk, Chigil and Yaghma origins are proposed (Iranica: "highly debated")', '喀喇汗家族；其出身有葛逻禄、炽俟、样磨诸说（伊朗百科：“争论甚多”）', cert='disputed')
# Western Kara-Khanids
att_all(WKK, 'government_type', FEUD, '', 'Khans of Samarkand with appanages (limited by Ibrahim Tamghach Khan) and the sadrs of Bukhara', '撒马尔罕之汗，有封地（易卜拉欣·桃花石汗加以限制）及布哈拉之萨德尔')
att_all(WKK, 'capital', 'place.samarkand', 'seat', 'Samarkand (legacy Balasagun corrected: Balasagun was the eastern khans\' seat)', '撒马尔罕（旧数据八剌沙衮已改正：八剌沙衮为东部诸汗驻地）')
att_all(WKK, 'religion', SUN, 'official', 'Sunni Islam (Hanafi)', '逊尼派伊斯兰教（哈乃斐派）')
att_all(WKK, 'language', 'lang.karakhanid', 'official', 'Khaqani Turkic; Persian and Arabic of the chancery', '哈卡尼突厥语；文书用波斯语与阿拉伯语')
att_all(WKK, 'ethnic_group', 'eth.karluk', 'ruling', 'The Alid branch of the Kara-Khanid house', '喀喇汗家族之阿里系', cert='disputed')
# Qara Khitai
att_all(QKH, 'government_type', ABS, '', 'Emperors (gurkhans) with a Liao-style administration over the Balasagun region and tributary vassal states', '皇帝（菊儿汗）以辽式行政统治八剌沙衮地区，另有纳贡藩属')
att(QKH, 'capital', 'place.balasagun_chuy_valley', 'seat', 1134, 1218, 'true', 'Balasagun (Huse Ordo) from 1134; earlier seats at Kedun (1124) and on the Emil', '1134年起都八剌沙衮（虎思斡鲁朵）；此前驻可敦城（1124年）与叶密立')
att_all(QKH, 'religion', BUD, 'official', 'Buddhism and the Khitan cults at court, with tolerance of Islam and Christianity', '宫廷奉佛教与契丹旧俗，宽容伊斯兰教与基督教')
att_all(QKH, 'language', 'lang.khitan', 'official', 'Khitan (the seal of 1197 in Khitan large script)', '契丹语（1197年之契丹大字印）')
att(QKH, 'language', 'lang.chinese', 'official', 1124, 1218, 'false', 'Chinese titles, reign names, calendar and coins', '汉式官号、年号、历法与钱币')
att_all(QKH, 'ethnic_group', 'eth.khitan', 'ruling', 'The Yelü imperial and Xiao consort clans', '耶律皇族与萧氏后族')
# Khwarazmshahs
att_all(KHZ, 'government_type', ABS, '', 'Sultans with a Persian bureaucracy on the Seljuk model and Qipchak troops; the queen mother Terken Khatun\'s separate diwan under Muhammad II', '苏丹，有仿塞尔柱之波斯官僚与钦察军；摩诃末二世时太后秃儿罕可敦另设迪万')
att(KHZ, 'capital', 'place.gurganj', 'seat', 1141, 1220, 'true', 'Gurganj (Urgench), the main city of Khwarazm', '玉龙杰赤（乌尔根奇），花剌子模之首城')
att(KHZ, 'capital', 'place.samarkand', 'secondary', 1212, 1220, 'false', 'Samarkand after the end of the Western Kara-Khanids', '西喀喇汗国亡后之撒马尔罕')
att(KHZ, 'capital', 'place.tabriz', 'seat', 1225, 1231, 'false', 'Tabriz, Jalal al-Din\'s capital', '大不里士，扎兰丁之都城')
att_all(KHZ, 'religion', SUN, 'official', 'Sunni Islam', '逊尼派伊斯兰教')
att_all(KHZ, 'language', 'lang.persian', 'official', 'Persian of the court and chancery', '宫廷与文书所用波斯语')
att_all(KHZ, 'ethnic_group', 'eth.turkic', 'ruling', 'The Anushtegin house, of Turkic mamluk origin (Begdili Oghuz or Qangli)', '阿努什特勤家族，突厥马穆鲁克出身（别克迪里乌古斯或康里）', cert='disputed')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
GIS = ('gis', CLIO, 'probable')
EST = ('estimate', W, 'disputed')
def MZ(a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    return (a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh)
def EZ(a, ay, p, py, nen, nzh):
    return MZ(a, ay, 'estimate', W, 'disputed', p, py, *EST, nen, nzh)
def GZ(a, ay, p, py, nen, nzh):
    return MZ(a, ay, *GIS, p, py, *EST, nen, nzh)
POPE = ('Population: estimate (order of magnitude).', '人口：估计（数量级）。')
MEAS = {
    GHU: ([EZ(65, 1100, 0.45, 1100, 'Area: estimate for Ghur under the Shansabanid chiefs (no Cliopatria polygon before 1152). ' + POPE[0], '面积：尚萨巴尼首领治下古尔之估计（1152年前Cliopatria无多边形）。' + POPE[1])] if not A1 else [])
         + [GZ(153.0, 1155, 0.8, 1155, 'Area: Cliopatria polygon "Ghurid Dynasty" 1152–1176 (Ghur and its neighbours). ' + POPE[0], '面积：Cliopatria“Ghurid Dynasty”1152—1176年多边形（古尔及邻境）。' + POPE[1]),
            GZ(2143.2, 1203, 15, 1203, 'Area: Cliopatria polygon 1202–1205, from Khorasan to Bengal. ' + POPE[0], '面积：Cliopatria 1202—1205年多边形，自呼罗珊至孟加拉。' + POPE[1]),
            EZ(240, 1210, 1.4, 1210, 'Area: estimate for Ghur, Bamiyan, Garchistan and Zamindawar after the Indian conquests passed to the generals (Cliopatria\'s 1.83 million km² of 1206–1209 still draws them). ' + POPE[0], '面积：印度征服地归诸将后古尔、巴米扬、加尔奇斯坦与扎敏达瓦尔之估计（Cliopatria 1206—1209年183万平方公里仍绘入之）。' + POPE[1])],
    SMN: ([EZ(300, 850, 1.8, 850, 'Area: estimate for the Samanid governorships of Transoxiana and Herat (no Cliopatria polygon before 886). ' + POPE[0], '面积：萨曼于河中与赫拉特之总督辖区之估计（886年前Cliopatria无多边形）。' + POPE[1])] if not A2 else [])
         + [GZ(351.7, 890, 2.5, 890, 'Area: Cliopatria polygon "Samanid Empire" 888–895 (Transoxiana). ' + POPE[0], '面积：Cliopatria“Samanid Empire”888—895年多边形（河中）。' + POPE[1]),
            GZ(3099.7, 915, 6, 915, 'Area: Cliopatria polygon 911–921 with Khorasan, Ray and Tabaristan (the infobox gives 2.85 million km² for 928). ' + POPE[0], '面积：Cliopatria 911—921年多边形，含呼罗珊、雷伊与塔巴里斯坦（信息框作928年285万平方公里）。' + POPE[1]),
            GZ(2659.9, 965, 5.5, 965, 'Area: Cliopatria polygon 962–969. ' + POPE[0], '面积：Cliopatria 962—969年多边形。' + POPE[1]),
            GZ(1929.8, 985, 4.5, 985, 'Area: Cliopatria polygon 980–989. ' + POPE[0], '面积：Cliopatria 980—989年多边形。' + POPE[1])],
    GHZ: ([GZ(705.2, 990, 4, 990, 'Area: Cliopatria polygon "Ghaznavid Empire" 980–999 (Ghazna, Bust, Qusdar and the lands won from the Hindu Shahis). ' + POPE[0], '面积：Cliopatria“Ghaznavid Empire”980—999年多边形（加兹尼、博斯特、古斯达尔及得自印度沙希之地）。' + POPE[1])] if A3 else [])
         + [GZ(2994.5, 1030, 15, 1030, 'Area: Cliopatria polygon 1028–1033, the peak under Mahmud. ' + POPE[0], '面积：Cliopatria 1028—1033年多边形，马哈茂德时之极盛。' + POPE[1]),
            GZ(1240.2, 1080, 8, 1080, 'Area: Cliopatria polygon 1072–1093 (Afghanistan and the Punjab). ' + POPE[0], '面积：Cliopatria 1072—1093年多边形（阿富汗与旁遮普）。' + POPE[1]),
            GZ(1240.3, 1130, 7.5, 1130, 'Area: Cliopatria polygon 1094–1146. ' + POPE[0], '面积：Cliopatria 1094—1146年多边形。' + POPE[1]),
            GZ(146.4, 1180, 4.5, 1180, 'Area: Cliopatria polygon 1177–1187 (the Lahore kingdom). ' + POPE[0], '面积：Cliopatria 1177—1187年多边形（拉合尔王国）。' + POPE[1])],
    KKH: ([GZ(807.6, 870, 0.8, 870, 'Area: Cliopatria polygon "Kara-Khanids" 860–874 (the steppe and oasis range, larger than effective rule). ' + POPE[0], '面积：Cliopatria“Kara-Khanids”860—874年多边形（草原与绿洲范围，大于实控）。' + POPE[1])] if not A4 else [])
         + [GZ(408.9, 970, 1.2, 970, 'Area: Cliopatria polygon "Kara-Khanids" 960–999 (Zhetysu and Kashgar). ' + POPE[0], '面积：Cliopatria“Kara-Khanids”960—999年多边形（七河与喀什噶尔）。' + POPE[1]),
            GZ(1309.7, 1020, 4, 1020, 'Area: Cliopatria polygon 1010–1039 with Transoxiana and Khotan. ' + POPE[0], '面积：Cliopatria 1010—1039年多边形，含河中与和田。' + POPE[1]),
            GZ(984.5, 1050, 2.5, 1050, 'Area: Cliopatria polygon "Eastern Kara-Khanids" 1046–1055. ' + POPE[0], '面积：Cliopatria“Eastern Kara-Khanids”1046—1055年多边形。' + POPE[1]),
            EZ(350, 1170, 1.2, 1170, 'Area: estimate for Kashgar, Khotan and their oases under the Qara Khitai (no Cliopatria polygon after 1138). ' + POPE[0], '面积：西辽治下喀什噶尔、和田及其绿洲之估计（1138年后Cliopatria无多边形）。' + POPE[1])],
    WKK: [GZ(383.0, 1075, 3.6, 1075, 'Area: Cliopatria polygon "Western Karakhanid Khanate" 1072–1084 (Transoxiana and Farghana). ' + POPE[0], '面积：Cliopatria“Western Karakhanid Khanate”1072—1084年多边形（河中与费尔干纳）。' + POPE[1]),
          EZ(330, 1170, 3.5, 1170, 'Area: estimate for Samarkand, Bukhara and the Zarafshan under the Qara Khitai (Farghana under a separate line; no Cliopatria polygon). ' + POPE[0], '面积：西辽治下撒马尔罕、布哈拉与泽拉夫尚之估计（费尔干纳另属一支；Cliopatria无多边形）。' + POPE[1])],
    QKH: [GZ(1803.9, 1140, 4, 1140, 'Area: Cliopatria polygon "Kara-Khitans" 1139–1146, including the vassal kingdoms (larger than direct rule around Balasagun). Population over the same territory. ' + POPE[0], '面积：Cliopatria“Kara-Khitans”1139—1146年多边形，含诸藩属（大于八剌沙衮周边之直辖）。人口按同一范围。' + POPE[1]),
          GZ(2512.5, 1160, 7, 1160, 'Area: Cliopatria polygon 1152–1201, with the vassals. ' + POPE[0], '面积：Cliopatria 1152—1201年多边形，含诸藩属。' + POPE[1]),
          GZ(2515.7, 1203, 7.5, 1203, 'Area: Cliopatria polygon 1202–1205, with the vassals. ' + POPE[0], '面积：Cliopatria 1202—1205年多边形，含诸藩属。' + POPE[1]),
          GZ(1696.3, 1216, 4.5, 1216, 'Area: Cliopatria polygon 1216–1219 (Kuchlug\'s realm). ' + POPE[0], '面积：Cliopatria 1216—1219年多边形（屈出律之国）。' + POPE[1])],
    KHZ: [GZ(492.8, 1160, 1.2, 1160, 'Area: Cliopatria polygon "Khwarezmid Dynasty" 1152–1168 (Khwarazm with Jand and Mangyshlak). ' + POPE[0], '面积：Cliopatria“Khwarezmid Dynasty”1152—1168年多边形（花剌子模及毡的、曼格什拉克）。' + POPE[1]),
          EZ(1500, 1197, 4, 1197, 'Area: estimate with Khorasan and western Iran after 1194 (Cliopatria\'s polygon for 1192–1201, 493 thousand km², draws Khwarazm alone). ' + POPE[0], '面积：含1194年后之呼罗珊与伊朗西部之估计（Cliopatria 1192—1201年多边形49.3万平方公里仅绘花剌子模）。' + POPE[1]),
          GZ(4017.8, 1217, 5, 1217, 'Area: Cliopatria polygon "Khwarezmid Empire" 1216–1219. Population: about 5 million on the eve of the Mongol invasion (enwiki estimate).', '面积：Cliopatria“Khwarezmid Empire”1216—1219年多边形。人口：蒙古入侵前夕约500万（英文维基估计）。'),
          GZ(1316.2, 1228, 2, 1228, 'Area: Cliopatria polygon 1227–1235 (Jalal al-Din\'s realm, drawn generously). ' + POPE[0], '面积：Cliopatria 1227—1235年多边形（扎兰丁之国，绘制偏宽）。' + POPE[1])]}
for pid in B3:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        srcs = ';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x))
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=srcs)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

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
def _links(links, s, e):
    out = []
    for pid, role, mark in links:
        if not pid or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    return out
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = _links(links, s, e)
    if not any(p in B3 for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
def lk(eid, links):
    ev_ = d.event(eid)
    s, e = int(ev_['start']), int(ev_['end'] or ev_['start'])
    for pid, role, mark in _links(links, s, e):
        d.link_event(eid, pid, role, mark, source=W)
C = dict(start_precision='circa', end_precision='circa')
EVS = [
 ev('Mahmud of Ghazni\'s conquest of Ghur', '加兹尼之马哈茂德征服古尔', 'evt.invasion', 1011, 1011, [(GHU, 'affected', 'start'), (GHZ, 'party', '')],
    'Mahmud invaded Ghur, captured the chief Muhammad ibn Suri, who died in captivity, and invested his son Abu Ali; Islam and loose vassalage followed (Iranica).',
    '马哈茂德入侵古尔，擒首领穆罕默德·伊本·苏里，后者死于囚中，册立其子阿布·阿里；伊斯兰教与松散之附庸关系随之而来（伊朗百科）。', src='enwiki;' + IR_GHU),
 ev('Sanjar\'s invasion of Ghur', '桑贾尔进袭古尔', 'evt.invasion', 1107, 1108, [(GHU, 'affected', ''), (SEL, 'party', '')],
    'Sanjar raided Ghur from Khorasan; Izz al-Din Husayn became his vassal and sent mail coats and dogs as tribute (Iranica).', '桑贾尔自呼罗珊进袭古尔；伊兹丁·侯赛因为其藩臣，贡锁子甲与犬（伊朗百科）。', src='enwiki;' + IR_GHU),
 ev('Battle of Ghazni (1148)', '加兹尼之战（1148年）', 'evt.battle', 1148, 1148, [(GHU, 'party', 'start' if A1 else 'phase'), (GHZ, 'party', '')],
    'Sayf al-Din Suri defeated Bahram Shah and took Ghazna; the sultan returned the next year, defeated him and had him crucified.', '赛福丁·苏里败巴赫拉姆沙而取加兹尼；次年苏丹回师，败之并将其钉死。', src='enwiki;' + IR_GHU, wikidata='Q16207176'),
 ev('Sack of Ghazni by Ala al-Din Husayn', '阿拉丁·侯赛因焚掠加兹尼', 'evt.invasion', 1150, 1151, [(GHU, 'party', ''), (GHZ, 'affected', '')],
    'Ala al-Din Husayn defeated Bahram Shah, burned Ghazna for seven days and sacked the palaces of Bost, earning the name Jahansuz, "world-burner".', '阿拉丁·侯赛因败巴赫拉姆沙，焚加兹尼七日，掠博斯特诸宫，号“焚世者”。', src='enwiki;' + IR_GHU, **C),
 ev('Battle of Nab', '纳卜之战', 'evt.battle', 1152, 1152, [(GHU, 'party', ''), (SEL, 'party', '')],
    'Ala al-Din Husayn, who had refused tribute to Sanjar, was defeated and captured in the Hari Rud valley when his nomad troops went over to the Seljuks; he was ransomed two years later.', '拒向桑贾尔纳贡之阿拉丁·侯赛因于哈里河谷败而被擒，其游牧部众倒戈塞尔柱；两年后赎归。', src='enwiki;' + IR_GHU),
 ev('Ghurid capture of Ghazni from the Oghuz', '古尔自乌古斯夺取加兹尼', 'evt.invasion', 1173, 1173, [(GHU, 'party', '')],
    'Mu\'izz al-Din Muhammad took Ghazna from the Oghuz Turks and made it his seat in the dyarchy with his brother.', '穆伊兹丁·穆罕默德自乌古斯突厥夺取加兹尼，于与其兄共治时以之为驻地。', src='enwiki;' + IR_GHU),
 ev('Ghurid conquest of Lahore', '古尔征服拉合尔', 'evt.siege', 1186, 1186, [(GHZ, 'affected', 'end'), (GHU, 'party', '')],
    'Mu\'izz al-Din besieged Lahore by stratagem, forced Khusrau Malik to surrender and annexed the last Ghaznavid kingdom.', '穆伊兹丁以计围拉合尔，迫霍斯鲁·马利克投降，并末代加兹尼王国。', src='enwiki;' + IR_GHZ),
 ev('Battle of Andkhud', '安德胡德之战', 'evt.battle', 1204, 1204, [(GHU, 'party', ''), (KHZ, 'party', ''), (QKH, 'party', '')],
    'The Khwarazmian army, reinforced by the Qara Khitai under the gurkhan\'s command, routed Mu\'izz al-Din near the Oxus; the Ghurids lost most of Khorasan.', '花剌子模军得西辽援军，于阿姆河附近大败穆伊兹丁；古尔失呼罗珊大部。', src='enwiki', wikidata='Q113993568'),
 ev('Assassination of Mu\'izz al-Din Muhammad', '穆伊兹丁·穆罕默德遇刺', 'evt.assassination', 1206, 1206, [(GHU, 'affected', 'phase')],
    'Mu\'izz al-Din was killed near the Jhelum on his way back from the Khokhar campaign; his Indian conquests passed to his Turkic generals.', '穆伊兹丁征霍卡尔人回师途中于杰赫勒姆河附近遇刺；其印度征服地归其突厥将领。', src='enwiki'),
 ev('Khwarazmian conquest of Firozkoh', '花剌子模征服菲罗兹科赫', 'evt.annexation', 1215, 1215, [(GHU, 'affected', 'end'), (KHZ, 'party', '')],
    'Muhammad II deposed the last Ghurid sultan at Firozkoh, suppressed the Bamiyan line and drove Taj al-Din Yildiz from Ghazna (Iranica).', '摩诃末二世于菲罗兹科赫废末代古尔苏丹，平巴米扬一支，逐塔吉丁·伊勒迪兹出加兹尼（伊朗百科）。', src='enwiki;' + IR_GHU),
 ev('Investiture of Nasr I with Transoxiana', '纳斯尔一世受封河中', 'evt.reform', 875, 875, [(SMN, 'party', 'start' if A2 else 'phase'), (ABB, 'party', '')],
    'The caliph al-Mu\'tamid invested Nasr I with all Transoxiana, with its capital at Samarkand, to counter the Saffarids after the fall of the Tahirids.', '塔希尔家族覆灭后，哈里发穆阿台米德册封纳斯尔一世统辖整个河中，都撒马尔罕，以制萨法尔。', src='enwiki;' + ARCH),
 ev('Isma\'il Samani\'s capture of Talas', '伊斯玛仪·萨曼尼取怛逻斯', 'evt.invasion', 893, 893, [(SMN, 'party', ''), (KKH, 'affected', '')],
    'Isma\'il campaigned into the steppe, took Talas from its Turkic ruler and turned its great church into a mosque.', '伊斯玛仪进兵草原，自突厥君长手中取怛逻斯，改其大教堂为清真寺。', src='enwiki'),
 ev('Battle of Balkh (900)', '巴尔赫之战（900年）', 'evt.battle', 900, 900, [(SMN, 'party', 'phase'), (SAF, 'party', '')],
    'Isma\'il defeated and captured the Saffarid Amr ibn al-Layth near Balkh and sent him to Baghdad; the caliph recognised Isma\'il as ruler of Khorasan.', '伊斯玛仪于巴尔赫附近败擒萨法尔之阿姆鲁·伊本·莱斯，送至巴格达；哈里发承认伊斯玛仪为呼罗珊之主。', src='enwiki'),
 ev('Revolt of Abu Ali Chaghani', '阿布·阿里·恰加尼之叛', 'evt.revolt', 945, 947, [(SMN, 'affected', '')],
    'Dismissed from the governorship of Khorasan, the Muhtajid Abu Ali Chaghani rebelled, took Bukhara and set up Ibrahim ibn Ahmad as amir until Nuh I returned.', '被免呼罗珊总督之职之穆赫塔吉家族阿布·阿里·恰加尼起兵，取布哈拉，立易卜拉欣·伊本·艾哈迈德为埃米尔，至努赫一世复位。', src='enwiki'),
 ev('Harun Bughra Khan\'s invasion of the Samanid lands', '哈仑·布格拉汗入侵萨曼之地', 'evt.invasion', 990, 992, [(KKH, 'party', 'phase'), (SMN, 'affected', '')],
    'Harun Bughra Khan took Isfijab, Farghana and Samarkand (990–992) and occupied Bukhara (992), where he set up a puppet amir; he fell ill and died on the way back, and Nuh II recovered his capital.', '哈仑·布格拉汗取伊斯菲贾卜、费尔干纳与撒马尔罕（990—992年），占布哈拉（992年）并立傀儡埃米尔；其病而卒于归途，努赫二世收复都城。', src='enwiki;' + IR_ILK, **C),
 ev('Kara-Khanid conquest of Bukhara (999)', '喀喇汗征服布哈拉（999年）', 'evt.invasion', 999, 999, [(SMN, 'affected', 'end'), (KKH, 'party', ''), (GHZ, 'party', '')],
    'Nasr, son of Ali Arslan Khan, took Bukhara and carried off Abd al-Malik II; the Samanid lands were divided between the Kara-Khanids (Transoxiana) and the Ghaznavids (Khorasan).', '阿里·阿尔斯兰汗之子纳斯尔取布哈拉，执阿卜杜勒·马利克二世；萨曼故地由喀喇汗（河中）与加兹尼（呼罗珊）分取。', src='enwiki;' + IR_ILK),
 ev('Accession of Sabuktigin at Ghazna', '苏布克特勤于加兹尼即位', 'evt.succession', 977, 977, [(GHZ, 'party', 'start')],
    'After removing the Lawik ruler and the harsh ghulam governor Böritigin, Sabuktigin was raised to the governorship of Ghazna and confirmed by the Samanids.', '苏布克特勤逐拉维克统治者与暴虐之古拉姆总督，被拥为加兹尼总督，获萨曼确认。', src='enwiki;' + IR_GHZ),
 ev('Sabuktigin\'s wars with Jayapala', '苏布克特勤与贾亚帕拉之战', 'evt.war', 986, 991, [(GHZ, 'party', ''), (HSH, 'party', '')],
    'Sabuktigin repulsed the Hindu Shahi Jayapala\'s attacks on Ghazna and took the lands up to the Kurram and Laghman.', '苏布克特勤击退印度沙希贾亚帕拉对加兹尼之进攻，取至库拉姆与拉格曼之地。', src='enwiki', **C),
 ev('Battle of Ghazni (998)', '加兹尼之战（998年）', 'evt.battle', 998, 998, [(GHZ, 'party', 'phase')],
    'Mahmud defeated and captured his brother Ismail, to whom their father had left Ghazna.', '马哈茂德败擒其弟伊斯玛仪，后者为其父所遗加兹尼之主。', src='enwiki', wikidata='Q15224206'),
 ev('Mahmud\'s recognition by the caliph al-Qadir', '马哈茂德受哈里发卡迪尔承认', 'evt.independence', 999, 999, [(GHZ, 'party', 'start')],
    'On the fall of the Samanids Mahmud set the caliph\'s name in place of theirs and received from al-Qadir the governorship of Khorasan and the title Yamin al-Dawla (Iranica).', '萨曼亡时马哈茂德以哈里发之名代萨曼之名，受卡迪尔之呼罗珊总督职与“国家右手”之号（伊朗百科）。', src='enwiki;' + IR_GHZ),
 ev('Battle of Peshawar (1001)', '白沙瓦之战（1001年）', 'evt.battle', 1001, 1001, [(GHZ, 'party', ''), (HSH, 'party', '')],
    'Mahmud defeated and captured the Hindu Shahi Jayapala near Peshawar.', '马哈茂德于白沙瓦附近败擒印度沙希之贾亚帕拉。', src='enwiki', wikidata='Q4872019'),
 ev('Battle of Dandanaqan', '丹丹坎之战', 'evt.battle', 1040, 1040, [(GHZ, 'party', 'phase'), (SEL, 'party', '')],
    'The Seljuk Turkmens under Tughril and Chaghri decisively defeated Mas\'ud I near Merv; Khorasan and the west were lost to the Ghaznavids.', '图格里勒与查格里所率塞尔柱土库曼人于梅尔夫附近大败马苏德一世；加兹尼失呼罗珊及其以西之地。', src='enwiki;' + IR_GHZ, wikidata='Q26493'),
 ev('Sanjar\'s enthronement of Bahram Shah', '桑贾尔立巴赫拉姆沙', 'evt.succession', 1117, 1117, [(GHZ, 'party', 'phase'), (SEL, 'party', '')],
    'Sanjar marched on Ghazna, defeated Arslan Shah and placed his brother Bahram Shah on the throne as a tributary.', '桑贾尔进军加兹尼，败阿尔斯兰沙，立其弟巴赫拉姆沙为纳贡之君。', src='enwiki;' + IR_GHZ),
 ev('Oghuz seizure of Ghazni', '乌古斯夺取加兹尼', 'evt.invasion', 1160, 1160, [(GHZ, 'affected', '')],
    'Oghuz Turkish adventurers from Khorasan took Ghazna; the Ghaznavids withdrew to Lahore (Iranica).', '来自呼罗珊之乌古斯突厥冒险者夺取加兹尼；加兹尼王朝退据拉合尔（伊朗百科）。', src='enwiki;' + IR_GHZ, **C),
 ev('Satuq Bughra Khan\'s seizure of the khanate', '萨图克·布格拉汗夺取汗位', 'evt.succession', 942, 942, [(KKH, 'party', 'start' if A4 else 'phase')],
    'Satuq Bughra Khan, a convert to Islam, overthrew his uncle Oghulchak with Muslim volunteers and took Kashgar and the khanate (dates vary from the 930s to 942).', '皈依伊斯兰之萨图克·布格拉汗借穆斯林志愿军推翻其叔奥古尔恰克，取喀什噶尔与汗位（年代诸说自930年代至942年）。', src='enwiki;zhwiki;' + IR_ILK, certainty='disputed', **C),
 ev('Conversion of the Turks (960)', '诸突厥皈依（960年）', 'evt.conversion', 960, 960, [(KKH, 'party', '')],
    'Ibn Miskawayh and Ibn al-Athir record the conversion of "200,000 tents of the Turks", generally taken to be the Kara-Khanids\' subjects.', '伊本·米斯凯韦与伊本·艾西尔记“突厥二十万帐”皈依，一般认为即喀喇汗之属民。', src='enwiki;' + IR_ILK),
 ev('Division of the Kara-Khanid Khanate', '喀喇汗国之分裂', 'evt.partition', 1042, 1042, [(KKH, 'affected', 'phase'), (WKK, 'party', 'start')],
    'After the wars of the Alid and Hasanid branches, Ibrahim Tamghach Khan ruled Transoxiana from Samarkand independently of the khans of Balasagun and Kashgar.', '阿里系与哈桑系相争之后，易卜拉欣·桃花石汗据撒马尔罕统治河中，脱离八剌沙衮与喀什噶尔诸汗。', src='enwiki;zhwiki;' + IR_ILK, **C),
 ev('Seljuk conquest of Samarkand', '塞尔柱征服撒马尔罕', 'evt.invasion', 1089, 1089, [(WKK, 'affected', 'end'), (SEL, 'party', '')],
    'Malik-Shah, called in by the ulama, took Samarkand, deposed Ahmad ibn Khidr and made the western khanate a Seljuk vassal.', '应乌莱玛之请，马利克沙取撒马尔罕，废艾哈迈德·伊本·希德尔，以西汗国为塞尔柱藩属。', src='enwiki;' + IR_ILK),
 ev('Yelü Dashi\'s proclamation at Kedun', '耶律大石于可敦城自立', 'evt.independence', 1124, 1124, [(QKH, 'party', 'start'), (LIAO, 'affected', '')],
    'Yelü Dashi killed two of Emperor Tianzuo\'s generals, proclaimed himself king and left the Liao court with his followers for the garrison of Kedun on the Orkhon.', '耶律大石杀天祚帝二将，自立为王，率部众离辽廷，赴鄂尔浑河畔之可敦城。', src='enwiki;zhwiki;' + IR_QK),
 ev('Yelü Dashi takes the title of gurkhan', '耶律大石称菊儿汗', 'evt.reform', 1131, 1132, [(QKH, 'party', '')],
    'Yelü Dashi took the titles of emperor and gurkhan, "universal khan", as a symbol of sovereignty over his followers and new subjects.', '耶律大石称帝并号菊儿汗（“众汗之汗”），以示统驭部众与新属民之主权。', src='enwiki;' + IR_QK),
 ev('Qara Khitai capture of Balasagun', '西辽取八剌沙衮', 'evt.invasion', 1134, 1134, [(QKH, 'party', ''), (KKH, 'affected', 'phase')],
    'Invited by the eastern khan against the Karluks and Qangli, Yelü Dashi took Balasagun, made it his capital and degraded the khan to Ilig Türkmen at Kashgar.', '耶律大石应东部可汗之请讨葛逻禄与康里，取八剌沙衮为都，降其汗为“突厥蛮之伊利克”，居喀什噶尔。', src='enwiki;' + IR_ILK),
 ev('Battle of Khujand (1137)', '忽毡之战（1137年）', 'evt.battle', 1137, 1137, [(QKH, 'party', '')],
    'The Qara Khitai defeated the Western Kara-Khanid khan Mahmud near Khujand and took Farghana and Tashkent.', '西辽于忽毡附近败西喀喇汗马哈茂德，取费尔干纳与塔什干。', src='enwiki;' + IR_ILK),
 ev('Battle of Qatwan', '卡特万之战', 'evt.battle', 1141, 1141, [(QKH, 'party', 'phase'), (SEL, 'party', ''), (WKK, 'affected', 'start'), (KHZ, 'party', 'start')],
    'The Qara Khitai destroyed the army of Sanjar and the Western Kara-Khanids north of Samarkand (9 September); Transoxiana passed under Qara Khitai suzerainty and Atsiz of Khwarazm turned against the Seljuks.', '西辽于撒马尔罕以北大败桑贾尔与西喀喇汗之军（9月9日）；河中归西辽宗主，花剌子模之阿特西兹转而反塞尔柱。', src='enwiki;' + IR_ATS, wikidata='Q3950956'),
 ev('Qara Khitai expedition against Khwarazm (1172)', '西辽征花剌子模（1172年）', 'evt.invasion', 1172, 1172, [(QKH, 'party', ''), (KHZ, 'affected', 'phase')],
    'The Qara Khitai punished Il-Arslan for withholding tribute and defeated his army; he died soon after, and Tekish won the throne with Qara Khitai help.', '西辽因伊尔·阿尔斯兰拒纳贡而来征，败其军；伊尔·阿尔斯兰旋卒，特克什借西辽之助得位。', src='enwiki'),
 ev('Defeat of Toghrul III', '图格里勒三世之败', 'evt.battle', 1194, 1194, [(KHZ, 'party', ''), (SEL, 'affected', 'end')],
    'Tekish, in alliance with the caliph al-Nasir, defeated and killed the last Seljuk sultan of Iraq, Toghrul III, near Ray and took western Iran.', '特克什联哈里发纳西尔，于雷伊附近败杀伊拉克塞尔柱末代苏丹图格里勒三世，取伊朗西部。', src='enwiki'),
 ev('Battle of Talas (1210)', '怛逻斯之战（1210年）', 'evt.battle', 1210, 1210, [(KHZ, 'party', ''), (QKH, 'affected', '')],
    'Muhammad II, allied with the Western Kara-Khanid Uthman, defeated the Qara Khitai near Talas while the gurkhan faced Kuchlug\'s revolt.', '摩诃末二世联西喀喇汗奥斯曼，于怛逻斯附近败西辽，时菊儿汗方应付屈出律之叛。', src='enwiki'),
 ev('Kuchlug\'s seizure of the gurkhan', '屈出律擒菊儿汗', 'evt.coup', 1211, 1211, [(QKH, 'affected', 'phase')],
    'The Naiman prince Kuchlug, a refugee at the Qara Khitai court, seized Yelü Zhilugu and ruled in his name until his death (1213).', '流亡西辽宫廷之乃蛮王子屈出律擒耶律直鲁古，以其名义统治至其卒（1213年）。', src='enwiki;zhwiki'),
 ev('Khwarazmian conquest of Samarkand (1212)', '花剌子模征服撒马尔罕（1212年）', 'evt.annexation', 1212, 1212, [(WKK, 'affected', 'end'), (KHZ, 'party', '')],
    'After the people of Samarkand massacred the Khwarazmian garrison with Uthman\'s support, Muhammad II retook the city, executed Uthman and ended the khanate.', '撒马尔罕民众在奥斯曼支持下屠杀花剌子模驻军后，摩诃末二世复取其城，处死奥斯曼，灭汗国。', src='enwiki;' + IR_ILK),
 ev('Kashgar revolt (1204)', '喀什噶尔起事（1204年）', 'evt.revolt', 1204, 1205, [(KKH, 'affected', 'end' if A5 else ''), (QKH, 'party', '')],
    'Kashgar and Khotan rebelled against the Qara Khitai, who suppressed the revolt and took the Kara-Khanid prince to Balasagun as a hostage; the khan of Kashgar died in 1205 without a successor (Iranica).', '喀什噶尔与和田起事反西辽，西辽平之，执喀喇汗王子为质于八剌沙衮；喀什噶尔之汗1205年卒而无嗣（伊朗百科）。', src='enwiki;' + IR_ILK),
 (None if A5 else ev('Murder of the Kara-Khanid prince at Kashgar', '喀喇汗王子于喀什噶尔被杀', 'evt.assassination', 1211, 1211, [(KKH, 'affected', 'end'), (QKH, 'party', '')],
    'Kuchlug released the hostage Kara-Khanid prince, who was murdered by the notables of Kashgar; Kashgar surrendered to Kuchlug in 1214.', '屈出律释放为质之喀喇汗王子，后者为喀什噶尔显贵所杀；喀什噶尔1214年降于屈出律。', src='enwiki;' + IR_ILK)),
 ev('Mongol conquest of the Qara Khitai', '蒙古征服西辽', 'evt.invasion', 1218, 1218, [(QKH, 'affected', 'end'), (MONG, 'party', '')],
    'Jebe\'s army, welcomed by the Muslims persecuted under Kuchlug, overran the Qara Khitai lands; Kuchlug fled to Badakhshan and was killed.', '哲别之军受屈出律治下受迫害之穆斯林欢迎，席卷西辽之地；屈出律逃至巴达赫尚被杀。', src='enwiki;zhwiki', wikidata='Q13650248'),
 ev('Battle of the Indus', '印度河之战', 'evt.battle', 1221, 1221, [(KHZ, 'party', ''), (MONG, 'party', '')],
    'Genghis Khan defeated Jalal al-Din on the Indus; the sultan escaped by swimming the river and took refuge in the Punjab.', '成吉思汗于印度河畔败扎兰丁；苏丹泅渡逃脱，避入旁遮普。', src='enwiki', wikidata='Q3269760'),
 ev('Battle of Yassıçemen', '亚瑟切门之战', 'evt.battle', 1230, 1230, [(KHZ, 'party', '')],
    'The Ayyubids and the Seljuks of Rum defeated Jalal al-Din near Erzincan, breaking his power in the west before the Mongol attack of 1231.', '阿尤布王朝与罗姆塞尔柱于埃尔津詹附近败扎兰丁，1231年蒙古进攻前其在西方之势力已破。', src='enwiki', wikidata='Q929537'),
 ev('Death of Jalal al-Din', '扎兰丁之死', 'evt.assassination', 1231, 1231, [(KHZ, 'affected', 'end'), (MONG, 'party', '')],
    'Surprised by Chormaqan\'s Mongol army, Jalal al-Din fled into the mountains of Diyarbakır, where he was killed by a Kurd (15 August 1231).', '扎兰丁为绰儿马罕之蒙古军所袭，逃入迪亚巴克尔山中，为一库尔德人所杀（1231年8月15日）。', src='enwiki'),
]
EVS = [x for x in EVS if x]
lk('E00575', [(KHZ, 'affected', 'phase')])
lk('E01794', [(GHZ, 'party', '')])
lk('E02536', [(SMN, 'party', 'start')])
if A4:
    d.unlink_event('E02538', KKH, reason='S179 D4 a: the Kara-Khanid khanate is counted from c. 942; 840 is its traditional (nominal) start', source=W)

# ------------------------------------------------------------------ 8. records (exclusions.csv): the four tested houses (S176 C031–C034)
REC = [
    dict(name_en='Banijurids (Abu Dawudids)', name_zh='巴尼朱尔王朝（阿布·达乌德家族）', start=848, end=908, outcome='i5_v3', related_polity_id=SMN, region_id=CA, source='enwiki',
         reason_en='Rulers of Balkh, Tokharistan and the Panjshir silver mines with their own coinage, but vassals in turn of the Tahirids, the Saffarid Amr (who compelled them to recognise him) and the Samanids until their fall (908); no war or treaty on their own account against an overlord is recorded (I5 V3; S176 C031; S179)',
         reason_zh='据巴尔赫、吐火罗斯坦与潘杰希尔银矿而自铸钱币，然先后为塔希尔家族、萨法尔之阿姆鲁（迫其承认）与萨曼之藩属，至908年覆灭；未见其自主对宗主之战争或条约（I5 V3；S176 C031；S179）'),
    dict(name_en='Farighunids of Guzgan', name_zh='胡实健之法里贡王朝', start=870, end=1010, outcome='i5_v3', related_polity_id=GHZ, region_id=CA, source='enwiki',
         reason_en='Amirs of Guzgan and patrons of the Hudud al-Alam, overlords of the chiefs of Gharchistan and Ghur, but vassals of the Saffarids, the Samanids (ordered by Nuh II against Fa\'iq) and the Ghaznavids (fighting in Mahmud\'s line, 1008), until Mahmud gave Guzgan to his son (c. 1010): I5 V3 (S176 C032; S179)',
         reason_zh='胡实健之埃米尔，《世界境域志》之赞助者，为加尔奇斯坦与古尔首领之宗主，然先后为萨法尔、萨曼（奉努赫二世之命讨法伊克）与加兹尼（1008年列于马哈茂德阵中）之藩属，至约1010年马哈茂德以胡实健授其子：I5 V3（S176 C032；S179）'),
    dict(name_en='Simjurids', name_zh='西姆朱尔家族', start=914, end=997, outcome='i5_v1', related_polity_id=SMN, region_id=WA, source='enwiki',
         reason_en='Turkic ghulam commanders with estates in Quhistan whom the Samanid amirs appointed to and removed from the governorship of Khorasan (944–945, 956–960, 961–982, 984–987, 995–997); Abu Ali\'s renunciation of Samanid sovereignty lasted only until his defeat by Sabuktigin and Mahmud (994–997): I5 V1 (S176 C033; S179)',
         reason_zh='在库希斯坦有庄园之突厥古拉姆将领，萨曼埃米尔任免其呼罗珊总督之职（944—945、956—960、961—982、984—987、995—997年）；阿布·阿里弃萨曼宗主权仅至其为苏布克特勤与马哈茂德所败（994—997年）：I5 V1（S176 C033；S179）'),
    dict(name_en='Muhtajids of Chaghaniyan', name_zh='石汗那之穆赫塔吉王朝', start=930, end=1030, outcome='i5_v3', related_polity_id=SMN, region_id=CA, source='enwiki',
         reason_en='Hereditary amirs of the small principality of Chaghaniyan who served the Samanids as governors of Farghana, Balkh and Khorasan (Abu Bakr Muhammad, Abu Ali Chaghani) and were dismissed by them, then vassals of the Ghaznavids (with Mahmud in 1025); Abu Ali\'s revolt (945–947) was within the amirate: I5 V3 (S176 C034; S179)',
         reason_zh='石汗那小公国之世袭埃米尔，为萨曼出任费尔干纳、巴尔赫与呼罗珊总督（阿布·伯克尔·穆罕默德、阿布·阿里·恰加尼）并受其罢免，后为加兹尼之藩属（1025年随马哈茂德）；阿布·阿里之叛（945—947年）在埃米尔国之内：I5 V3（S176 C034；S179）')]
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', **{k: v for k, v in r.items()})

# ------------------------------------------------------------------ 9. administrations (W10): none — every end and gap passes the land to a polity in the data
#   Samanids 999 → Kara-Khanids, Ghaznavids; Ghaznavids 1186 → Ghurids; Ghurids 1215 → Khwarazmian Empire (and the Delhi Sultanate from 1206);
#   Kara-Khanids (Eastern) → Qara Khitai; Western Kara-Khanids 1089–1141 → Seljuk Empire, 1212 → Khwarazmian Empire; Qara Khitai 1218 and
#   Khwarazm 1231 → Mongol Empire.

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-16)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(SMN, 'Samanid Empire', 'same', 'Q486181', f'Snapshots 886–999 (0.28–3.10 million km²); the data has {SM0}–999 (date_check)', f'快照886—999年（28万至310万平方公里）；本数据作{SM0}—999年（date_check）')
CW(SMN, '(Alliance between Samanid Empire and Ziyadid dynasty)', 'composite', 'Q486181', 'Composite of the Samanids and the Ziyadids of Yemen, 886–999 (a Cliopatria grouping; the Samanid member is this polity)', '萨曼与也门齐亚德王朝之复合实体，886—999年（Cliopatria之归组；萨曼一方即本政权）')
CW(GHZ, 'Ghaznavid Empire', 'same', 'Q12844800', f'Snapshots 962–1209 (0.1 thousand to 2.99 million km²), including Alptigin\'s Ghazna and remnants after 1186; the data has {GZ0}–1186 (date_check)', f'快照962—1209年（0.1千至299万平方公里），含阿尔普特勤之加兹尼及1186年后之残余；本数据作{GZ0}—1186年（date_check）')
CW(GHU, 'Ghurid Dynasty', 'same', 'Q199443', f'Snapshots 1152–1209 (153 thousand to 2.14 million km²); the data has {GH0}–1215 (date_check; the S151 South Asia screen deferred it to G05)', f'快照1152—1209年（15.3万至214万平方公里）；本数据作{GH0}—1215年（date_check；S151南亚筛查留待G05）')
CW(KKH, 'Kara-Khanids', 'same', 'Q494354', f'Snapshots 850–1045 (0.41–1.31 million km²); the data counts from {KK0} (date_check)', f'快照850—1045年（41万至131万平方公里）；本数据自{KK0}年起算（date_check）')
CW(KKH, 'Eastern Kara-Khanids', 'same', 'Q494354', f'Snapshots 1046–1138 (0.92–0.98 million km²), the khanate after the division; the data continues it to {KK1}', f'快照1046—1138年（92万至98万平方公里），分裂后之汗国；本数据延至{KK1}年')
CW(WKK, 'Western Karakhanid Khanate', 'same', 'Q494354', 'Snapshots 1046–1084 (0.32–0.38 million km²); the data has c. 1042–1089 and 1141–1212 (date_check); Cliopatria\'s Wikidata item is that of the whole khanate', '快照1046—1084年（32万至38万平方公里）；本数据作约1042—1089年及1141—1212年（date_check）；Cliopatria之维基数据条目为整个汗国')
CW(QKH, 'Kara-Khitans', 'same', 'Q862304', 'Snapshots 1126–1219 (0.38–2.57 million km², with the vassal kingdoms); the data has 1124–1218 (date_check; the crosswalk carried from G01, S86, settled)', '快照1126—1219年（38万至257万平方公里，含诸藩属）；本数据作1124—1218年（date_check；自G01 S86延续之对照已定）')
CW(KHZ, 'Khwarezmid Dynasty', 'same', 'Q486918', 'Snapshots 1094–1201 (0.49–0.61 million km²), counting the Seljuk governors before 1141; the data starts 1141 (date_check)', '快照1094—1201年（49万至61万平方公里），计入1141年前之塞尔柱总督；本数据始于1141年（date_check）')
CW(KHZ, 'Khwarezmid Empire', 'same', 'Q63134381', 'Snapshots 1202–1235 (1.32–4.02 million km²); the data ends 1231 (date_check)', '快照1202—1235年（132万至402万平方公里）；本数据止于1231年（date_check）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate (810–861),
#     #13 Mongol Empire (1227–1260), #8 Mughal Empire, #12 Rouran (steppe), #6 Western Qin (typical small state); no S grade proposed
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
ORD = le('C', 'ordinary for the region and time.', '本地区当时一般水平。')
STD = le('C', 'standard technology of the time.', '当时通行技术。')
NOMAD_T = g('C', 'Mounted archery of the steppe with oasis crafts.', '草原骑射兼绿洲工艺。')
OASIS_T = g('C', 'Canal irrigation, fired-brick building and silver minting.', '渠道灌溉、烧砖建筑与银币铸造。')
RT = {}
RT[GHU] = ([CC(le('C', 'mountain farming and herding in Ghur.', '古尔山地农牧。'), le('C', 'tribal levies serving the overlords.', '为宗主效力之部族兵。'), le('C', 'a pagan enclave turning Muslim.', '由异教飞地转信伊斯兰。'), STD,
               g('C', 'Chiefs of one house among rival chiefs, under tribute.', '诸首领中之一家，纳贡于宗主。'), ORD)] if not A1 else []) + [
           CC(le('C', 'mountain economy enriched by plunder.', '山地经济，以掠获致富。'), g('B', 'Sacked Ghazna and Bost; conquered Bamiyan and Tokharistan.', '焚掠加兹尼与博斯特；征服巴米扬与吐火罗斯坦。'),
              g('C', 'Firozkoh founded as the capital.', '建菲罗兹科赫为都。'), STD, g('C', 'Lands shared among brothers by tribal custom.', '依部族习俗兄弟分领其地。'), ORD),
           CC(g('B', 'Revenues of Khorasan and the Gangetic plain; bilingual coins in India.', '呼罗珊与恒河平原之岁入；印度之双语钱币。'),
              g('A', 'Conquered northern India from the Punjab to Bengal; Tarain (1192).', '征服北印度，自旁遮普至孟加拉；塔拉因之战（1192年）。'),
              g('B', 'Minaret of Jam; the Qutb Minar begun; patronage of Fakhr al-Din al-Razi.', '贾姆宣礼塔；始建顾特卜塔；赞助法赫鲁丁·拉齐。'),
              g('B', 'The 65-metre brick Minaret of Jam in a mountain valley.', '山谷中高65米之贾姆砖砌宣礼塔。'),
              g('B', 'Stable dyarchy of two brothers; Turkic generals over Indian provinces.', '兄弟二人稳定共治；突厥将领统印度诸省。'), ORD),
           CC(le('C', 'reduced to the mountain core.', '退守山地本部。'), g('D', 'Lost Herat, Ghazna and India; sultans killed in turn.', '失赫拉特、加兹尼与印度；诸苏丹相继被杀。'), ORD, STD,
              g('D', 'Murders and Khwarazmian overlordship.', '弑杀相继，花剌子模为宗主。'), ORD)]
RT[SMN] = ([CC(g('C', 'Oasis farming and trade of Samarkand and Farghana.', '撒马尔罕与费尔干纳之绿洲农业与贸易。'), g('C', 'Took Isfijab from the steppe Turks (839–840).', '自草原突厥取伊斯菲贾卜（839—840年）。'),
               ORD, OASIS_T, g('C', 'Appointed governorships shared by brothers.', '兄弟分任之受命总督辖区。'), ORD)] if not A2 else []) + [
           CC(g('B', 'Samarkand and Bukhara on the caravan routes; own silver coinage.', '撒马尔罕与布哈拉居商路要冲；自铸银币。'), g('B', 'Ended Ushrusana; took Talas; defeated Amr at Balkh (900).', '灭乌什鲁萨那；取怛逻斯；于巴尔赫败阿姆鲁（900年）。'),
              g('B', 'Beginnings of New Persian court poetry.', '新波斯语宫廷诗之肇始。'), OASIS_T, g('B', 'Hereditary amirs with dihqan support.', '世袭埃米尔，得德赫干支持。'), ORD),
           CC(g('A', 'Samanid dirhams reached the Volga and the Baltic; Samarkand paper.', '萨曼迪拉姆远及伏尔加河与波罗的海；撒马尔罕纸。'), g('B', 'Held Khorasan, Ray and Tabaristan; raids into the steppe.', '据呼罗珊、雷伊与塔巴里斯坦；进袭草原。'),
              g('A', 'Rudaki and the New Persian revival; Bukhara a rival of Baghdad.', '鲁达基与新波斯语复兴；布哈拉堪比巴格达。'),
              g('B', 'Paper making, epigraphic pottery and brick architecture (Samanid mausoleum).', '造纸、铭文陶器与砖砌建筑（萨曼陵）。'),
              g('A', 'Ten diwans at Bukhara on the Abbasid model; vizier Jayhani.', '布哈拉仿阿拔斯设十迪万；维齐尔贾伊哈尼。'), g('B', 'Endowed madrasas and ribats across the realm.', '境内广设捐建经学院与边堡。')),
           CC(g('B', 'Trade and silver output continued.', '贸易与银产延续。'), g('C', 'Revolts of Abu Ali; wars with the Buyids.', '阿布·阿里之叛；与布韦希交战。'),
              g('A', 'Bal\'ami\'s Persian Tabari (963); the Persian Quran commentary.', '巴勒阿米之波斯语《塔巴里史》（963年）；波斯语古兰经注。'),
              g('B', 'Paper and ceramics of Samarkand and Nishapur.', '撒马尔罕与内沙布尔之纸与陶瓷。'), g('C', 'Turkic generals contend for the court.', '突厥将领争夺朝政。'), ORD),
           CC(g('B', 'Bukhara and Samarkand still rich in trade.', '布哈拉与撒马尔罕仍以贸易致富。'), g('D', 'Lost to the Kara-Khanids; Simjurid and Fa\'iq revolts.', '败于喀喇汗；西姆朱尔与法伊克之叛。'),
              g('A', 'Bukhara\'s library used by Avicenna; Daqiqi\'s Shahnameh begun.', '伊本·西那用布哈拉之书库；达吉基始作《列王纪》。'), STD,
              g('D', 'Amirs dependent on rival Turkic commanders.', '埃米尔受制于相争之突厥将领。'), ORD)]
RT[GHZ] = ([CC(le('C', 'Ghazna and the Zabulistan fiefs.', '加兹尼与扎布尔斯坦封地。'), g('B', 'Defeated Jayapala; took Bust and Qusdar.', '败贾亚帕拉；取博斯特与古斯达尔。'), ORD, STD,
               g('C', 'Governorship held by the garrison\'s choice.', '由驻军拥立之总督之职。'), ORD)] if A3 else []) + [
           CC(g('A', 'Vast Indian booty made Ghazna one of the richest cities.', '巨量印度掠获使加兹尼跻身最富之城。'), g('A', 'Seventeen Indian campaigns; rule from Ray to the Ganges.', '十七次征印；统治自雷伊至恒河。'),
              g('A', 'Firdawsi\'s Shahnameh, al-Biruni\'s India, Unsuri at court.', '菲尔多西《列王纪》、比鲁尼《印度志》、宫廷有温苏里。'), g('B', 'War elephants and siege warfare on a large scale.', '大规模运用战象与攻城战。'),
              g('B', 'Persian diwans and a standing ghulam army.', '波斯式迪万与古拉姆常备军。'), ORD),
           CC(g('B', 'Punjab trade and continued Indian tribute.', '旁遮普贸易与持续之印度贡赋。'), g('C', 'Lost Khorasan; raids in India.', '失呼罗珊；袭掠印度。'),
              g('B', 'Bayhaqi\'s history; Mas\'ud-i Sa\'d-i Salman.', '贝哈基之史；马苏德·萨德·萨勒曼。'), STD, g('B', 'Ibrahim\'s forty-year peace with the Seljuks.', '易卜拉欣与塞尔柱相安四十年。'), ORD),
           CC(g('C', 'Heavy tribute to Sanjar.', '向桑贾尔纳重贡。'), g('C', 'Seljuk tributary; Ghazna sacked by the Ghurids.', '塞尔柱之纳贡者；加兹尼为古尔所焚。'),
              g('B', 'Sana\'i\'s Hadiqa; the Persian Kalila wa Dimna.', '萨纳伊之《真理之园》；波斯语《卡里来和笛木乃》。'), STD, g('C', 'Throne secured by Seljuk arms.', '王位赖塞尔柱兵力而定。'), ORD),
           CC(le('C', 'Punjab revenues only.', '仅有旁遮普之岁入。'), g('D', 'Lost Ghazna; Lahore taken by the Ghurids.', '失加兹尼；拉合尔为古尔所取。'), ORD, STD, g('C', 'A shrunken court at Lahore.', '拉合尔之萎缩朝廷。'), ORD)]
RT[KKH] = ([CC(le('C', 'pastoral economy of Zhetysu.', '七河之游牧经济。'), le('C', 'tribal wars with the Samanids.', '与萨曼之部族战争。'), ORD, NOMAD_T, le('C', 'a loose tribal khanate.', '松散之部族汗国。'), ORD)] if not A4 else []) + [
           CC(le('C', 'pastoral economy with Kashgar\'s oasis.', '游牧经济兼喀什噶尔绿洲。'), g('C', 'Long war with Khotan.', '与于阗长期交战。'),
              g('B', 'First Turkic dynasty to adopt Islam.', '首个皈依伊斯兰之突厥王朝。'), NOMAD_T, g('C', 'Dual khanate of senior and junior khans.', '大汗与副汗之双汗制。'), ORD),
           CC(g('B', 'Transoxian cities and own coinage.', '河中诸城与自铸钱币。'), g('B', 'Ended the Samanids; conquered Khotan (1006).', '灭萨曼；征服于阗（1006年）。'),
              g('B', 'Turkic-Islamic culture of Kashgar and Balasagun.', '喀什噶尔与八剌沙衮之突厥伊斯兰文化。'), NOMAD_T, g('C', 'Appanages contested by two branches.', '两系相争之封地。'), ORD),
           CC(g('B', 'Silk-road towns of Kashgar and the Chu valley.', '喀什噶尔与楚河谷之丝路城镇。'), g('C', 'Brief Seljuk submission; raid on Termez.', '短暂臣服塞尔柱；袭铁尔梅兹。'),
              g('A', 'Kutadgu Bilig (1069), the first great Turkic-Islamic literary work.', '《福乐智慧》（1069年），首部突厥伊斯兰文学巨著。'), NOMAD_T, g('C', 'Hasanid khans with appanages.', '哈桑系诸汗与封地。'), ORD),
           CC(le('C', 'oasis economy under Qara Khitai tax.', '西辽税制下之绿洲经济。'), g('D', 'Vassal; revolt suppressed (1204).', '藩属；起事被平（1204年）。'), le('C', 'Kashgar\'s Muslim and Nestorian communities.', '喀什噶尔之穆斯林与景教社群。'), NOMAD_T,
              g('D', 'Khan degraded to Ilig Türkmen; separate khans at Khotan.', '汗降为“突厥蛮之伊利克”；和田另立一汗。'), ORD)]
RT[WKK] = [CC(g('B', 'Samarkand and Bukhara on the caravan routes.', '撒马尔罕与布哈拉居商路要冲。'), g('C', 'Wars with the Seljuks over Termez and Balkh.', '与塞尔柱争铁尔梅兹与巴尔赫。'),
              g('B', 'Ibrahim\'s madrasa at Samarkand; Turkic and Persian letters.', '易卜拉欣之撒马尔罕经学院；突厥与波斯文学。'), OASIS_T,
              g('B', 'Ibrahim curbed the appanages and enforced justice.', '易卜拉欣抑制封地，厉行司法。'), g('B', 'Endowed hospital and madrasa at Samarkand (1066).', '撒马尔罕之捐建医院与经学院（1066年）。')),
           CC(g('B', 'Prosperous Transoxian cities under light tribute.', '轻贡之下河中诸城繁荣。'), g('C', 'Fought the Karluks and Il-Arslan.', '与葛逻禄及伊尔·阿尔斯兰交战。'),
              g('B', 'Afrasiab palace paintings; the sadrs\' learning at Bukhara.', '阿弗拉西阿卜宫殿壁画；布哈拉萨德尔之学术。'), OASIS_T, g('C', 'Khans under Qara Khitai suzerainty; Bukhara\'s sadrs.', '西辽宗主下之诸汗；布哈拉之萨德尔。'), ORD)]
RT[QKH] = [CC(le('C', 'nomad host living on conquest.', '以征服为生之游牧部众。'), g('A', 'From a band of followers to master of Central Asia; Qatwan.', '由一支部众而成中亚之主；卡特万之战。'),
              le('C', 'Liao court traditions carried west.', '辽廷传统西传。'), NOMAD_T, g('B', 'Liao administration and Chinese titles.', '辽式行政与汉式官号。'), ORD),
           CC(g('B', 'Tribute of rich vassals; a household tax of one dinar.', '富庶藩属之贡赋；每户一第纳尔之税。'), g('B', 'Suzerain of Khwarazm and Transoxiana; raids into Khorasan.', '为花剌子模与河中之宗主；进袭呼罗珊。'),
              g('C', 'Religious tolerance; Buddhist court.', '宗教宽容；奉佛之宫廷。'), NOMAD_T, g('B', 'Census and Chinese-style bureaucracy at Balasagun.', '八剌沙衮之括户与汉式官僚。'), ORD),
           CC(g('B', 'Tribute and Silk Road trade.', '贡赋与丝路贸易。'), g('C', 'Won at Andkhud (1204) but lost to Khwarazm (1210).', '胜于安德胡德（1204年），终败于花剌子模（1210年）。'), ORD, NOMAD_T,
              g('C', 'Vassals defecting; officials\' extortion.', '藩属离叛；官吏苛索。'), ORD),
           CC(le('C', 'disrupted by war.', '为战争所扰。'), g('D', 'Lost Transoxiana; destroyed by the Mongols.', '失河中；为蒙古所灭。'), ORD, NOMAD_T,
              g('D', 'Usurper\'s rule by force.', '篡位者以武力统治。'), g('D', 'Persecution of Muslims at Kashgar and Khotan.', '迫害喀什噶尔与和田之穆斯林。'))]
RT[KHZ] = [CC(g('B', 'Gurganj\'s trade with the steppe and the Volga.', '玉龙杰赤与草原及伏尔加河之贸易。'), g('B', 'Took Jand and Mangyshlak; raids into Khorasan.', '取毡的与曼格什拉克；进袭呼罗珊。'),
              g('B', 'Al-Zamakhshari and Rashid al-Din Watwat at court.', '宫廷有扎马赫沙里与拉希德丁·瓦特瓦特。'), OASIS_T, g('C', 'Shahs paying tribute to two overlords.', '向两宗主纳贡之沙。'), ORD),
           CC(g('B', 'Khorasan and western Iran added to Khwarazm\'s trade.', '呼罗珊与伊朗西部并入花剌子模之商贸。'), g('A', 'Ended the Seljuks (1194); repelled the Qara Khitai.', '灭塞尔柱（1194年）；击退西辽。'),
              g('B', 'Gurganj\'s scholars and architecture.', '玉龙杰赤之学者与建筑。'), OASIS_T, g('C', 'Succession war with Sultan Shah; Qipchak troops.', '与苏丹沙之继承战争；钦察军。'), ORD),
           CC(g('B', 'Rich cities from Samarkand to Hamadan.', '自撒马尔罕至哈马丹之富庶城市。'), g('B', 'Conquered Transoxiana, Ghur and western Iran; fell to the Mongols.', '征服河中、古尔与伊朗西部；亡于蒙古。'),
              g('B', 'Fakhr al-Din al-Razi; Gurganj praised by Yaqut.', '法赫鲁丁·拉齐；雅古特盛赞玉龙杰赤。'), OASIS_T,
              g('D', 'Dyarchy with Terken Khatun; rival Qipchak factions.', '与秃儿罕可敦并治；钦察诸派相争。'), ORD),
           CC(le('D', 'lands devastated by the Mongol conquest.', '土地遭蒙古征服摧残。'), g('C', 'Won at Parwan (1221); later defeats.', '胜于八鲁湾（1221年）；其后屡败。'), ORD, STD,
              g('D', 'A wandering court living on conquest.', '以征战为生之流动朝廷。'), g('D', 'Massacres and devastation across the realm.', '境内屠戮与残破。'))]
RSRC = {GHU: 'enwiki;' + IR_GHU, SMN: 'enwiki;' + ARCH, GHZ: 'enwiki;' + IR_GHZ, KKH: 'enwiki;' + IR_ILK, WKK: 'enwiki;' + IR_ILK, QKH: 'enwiki;' + IR_QK, KHZ: 'enwiki;' + IR_ATS}
for pid in B3:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in B3:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in B3:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
