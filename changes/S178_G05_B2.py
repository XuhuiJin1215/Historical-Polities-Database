"""S178 — S3-G05-B2: Turks, Sogdians and Khwarazm, 552–1055. PROPOSED 2026-11-16 (awaiting Xuhui's decisions).
Report notes/sessions/2026-11-16-S178-G05-B2.md. Template: changes/S177_G05_B1.py. Central and North Asia Rules R1–R7 a (standards v1.50).

Batch (S176 plan): Western Turkic Khaganate (P00264), Tokhara Yabghus (P00270), Turk Shahis (P00288), Zunbil dynasty (P00292),
Türgesh (P00299), Oghuz Yabgu State (P00311), Kyrgyz Khaganate (P00296). Adds (S176, R1 a): Kingdom of Samarkand, Kingdom of Bukhara,
Kingdom of Chach, Kingdom of Ushrusana, Kingdom of Khwarazm, Kimek Khaganate, and Kingdom of Farghana (C009, S177 D6 a); tested: the Nezak
Huns (D6), the Karluk Yabghu (D7), Kesh (D8) and the other minor Sogdian kingdoms, Panjikent, the Kurykans; recorded: the principalities
of Tokharistan and the Kingdom of Rob. Administrations (W10): the Western Turkic lands under the Tang protectorates (657–699).

Switches (recommendation first; see the report):
  D1 Tokhara Yabghus start: 'a' c. 630, Ishbara Yabghu, who minted in his own name and regnal years while the Western Turkic khagans
     fought their civil war; Tardush Shad (625–630), installed by his father Tong Yabghu as sub-king, is the nominal start | 'b' 625
     (legacy), Tong Yabghu's conquest of Tokharistan and the installation of Tardush Shad.
  D2 Türgesh 711–716: 'a' a dependency gap: Qapaghan Qaghan of the Second Turkic Khaganate killed Saqal at Bolchu (711) and held the
     Türgesh until Suluk was raised as khagan (716) | 'b' no gap (legacy: "the interruption is thinly attested").
  D3 Kyrgyz Khaganate end: 'a' 1207, the submission to Jochi: the khaganate kept to its Yenisei homeland after 925 (Drompp, Golden;
     Liao records of tribute and embassies) | 'b' 925 (legacy), the end of the Kyrgyz supremacy on the steppe; nominal end 1207.
  D4 Samarkand end: 'a' c. 738, the death of Ghurak, who for almost thirty years kept a precarious autonomy between the Umayyads and the
     Türgesh; nominal end c. 755 (Turgar, last coinage) | 'b' 712, Qutayba's treaty: tribute and an Arab garrison in Samarkand (V3).
     The same end applies to Kesh (D8 a).
  D5 Khwarazm start: 'a' c. 600, Arsamuh, the first king of al-Biruni's list attested by contemporary coins (standards v1.16: starts
     known only from a genealogy begin at the first attested ruler) | 'b' c. 305, al-Biruni's Afrighid era (Bosworth: "if this era was
     actually in use, it must have been unofficial").
  D6 Nezak Huns: 'a' add (c. 484–665): the "King of Nezak" coinage from the late 5th century (Vondrovec), the kings of Jibin (Kapisa) in
     Xuanzang and thirteen Tang embassies (619–665), Ghar-ilchi (653–665) | 'b' recorded as `defer` (only one king is named).
  D7 Karluk Yabghu: 'a' add (766–840): the Karluk yabghus at Suyab after the Türgesh, a polity of its own (the Kara-Khanid origin is
     disputed: Karluks, Chigils or Yaghmas) | 'b' recorded as `defer`, to be settled in B3 with the Kara-Khanid start.
  D8 Kesh: 'a' add (c. 605–end of D4): kings named in the Sui and Tang histories (Dizhe, Shishpir 642, Zhaowu Shiahe 658, Hubiduo 727)
     | 'b' recorded `i4` with the other minor Sogdian kingdoms.

Run from the repo root:  python changes/S178_G05_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8')
SW = {k: os.environ.get(f'S178_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4, A5, A6, A7, A8 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S178')
DATE = '2026-11-16'
W = 'enwiki'
CA, SA, EA, EE = 'reg.central_asia', 'reg.south_asia', 'reg.east_asia', 'reg.east_europe'
WTK, TOK, TSH, ZUN, TUR, OGH, KYR = 'P00264', 'P00270', 'P00288', 'P00292', 'P00299', 'P00311', 'P00296'
LEGACY7 = (WTK, TOK, TSH, ZUN, TUR, OGH, KYR)
FTK, ETK, TANG, WZHOU, TIB, RASH, UMA, ABB, SAS, STK, UYG, KHAZ, SAMN, SAF, HSH, KKH, GHZ, SEL, LIAO, MONG, ALC, KUCHA = (
    'P00250', 'P00263', 'P00266', 'P01363', 'P00265', 'P00273', 'P00286', 'P00313', 'P00158', 'P00294', 'P00308', 'P00280', 'P00329',
    'P00350', 'P00332', 'P00336', 'P00433', 'P00471', 'P00390', 'P00561', 'P01777', 'P01474')
TAG = ('S3-G05-B2 (S178): ', 'S3-G05-B2（S178）：')
CLIO = 'cliopatria'
XTS, IR_COIN, IR_SAF, IR_NEZ, UNIVIE_N, VONDR, ARAMCO, HUMI, EHIST, BRIT_SH, FXN = (
    'xintangshu221b_ws', 'iranica_chorasmian_coinage', 'iranica_saffarids', 'iranica_nezak', 'univie_nezak', 'vondrovec_nezak',
    'aramco_talas', 'huminst_oghuz', 'ehistory_kz', 'britannica_shahi', 'fxn_turgesh')
TS0 = 630 if A1 else 625          # Tokhara Yabghu start
KY1 = 1207 if A3 else 925         # Kyrgyz end
SM1 = 738 if A4 else 712          # Samarkand (and Kesh) end
KW0 = 600 if A5 else 305          # Khwarazm start

# ------------------------------------------------------------------ sources
for args in [
        (XTS, 'Xin Tang shu (New Book of Tang), ch. 221B "Western Regions II" (Ouyang Xiu, Song Qi), Chinese text at zh.wikisource', 'https://zh.wikisource.org/wiki/新唐書/卷221下', DATE,
         'Read: the accounts of Kang (Samarkand), An (Bukhara), East and West Cao, Shi (Chach), Mi, He, Huoxun (Khwarazm), Shi (Kesh), Ningyuan (Farghana), Tokharistan, Xieyu (Zabul) and others, with their kings and the Tang investitures of 650–756.'),
        (IR_COIN, 'Encyclopaedia Iranica, "Chorasmian coinage" (read through the web-fetch tool)', 'https://www.iranicaonline.org/articles/chorasmian-coinage', DATE,
         'Read: the coinage was issued by the rulers of Chorasmia between the 2nd century BCE and the 8th century CE; the 8th-century coppers name the Chorasmian king beside the Muslim governor of Khorasan.'),
        (IR_SAF, 'Encyclopaedia Iranica, "Saffarids" (C. E. Bosworth; read through a search extract)', 'https://www.iranicaonline.org/?p=1292', DATE,
         'Read: in 864 Yaʿqub marched into Rukhkhaj and Zamindavar against the local ruler, the Zunbil, killing him; in 869 he marched into Zamindavar again while the Zunbil retreated towards Kabul.'),
        (IR_NEZ, 'Encyclopaedia Iranica, "Nēzak" (read through a search extract)', 'https://www.iranicaonline.org/articles/nezak', DATE,
         'Read: the coins always show a winged crown topped by a bull\'s head; their dating advanced when the bull\'s-head crown of the kings of Cao (Kāpiśā) was recognised in Chinese sources.'),
        (UNIVIE_N, 'University of Vienna, "Das Antlitz des Fremden" (coins of the Iranian Huns), section 11 "Nezak kings in Zabulistan and Kabulistan" (read through a search extract)', 'https://data1.geo.univie.ac.at/projects/dasantlitzdesfremden/node/41%3Flanguage=en.html', DATE,
         'Read: the name Nezak is known only from coins titled "King of Nezak" in Middle Persian; in the first quarter of the 6th century the Nezak took over Kabulistan (Kapisi) and struck coins in a second mint near Bagram.'),
        (VONDR, 'K. Vondrovec, "Coinage of the Nezak", in M. Alram et al. (eds), Coins, Art and Chronology II (Vienna 2010) (read through a search extract)', 'https://www.academia.edu/880242', DATE,
         'Read: the Nezak coinage began in the late fifth century, likely around 484/490 CE; the Nezak Shahs are the fourth group of the Iranian Huns.'),
        (ARAMCO, 'Aramco World, "Samarkand, 751 A.D." (1964; read through a search extract)', 'https://archive.aramcoworld.com/issue/196402/samarkand.751.a.d.htm', DATE,
         'Read: in 750 Gao Xianzhi summoned the king of Tashkent, a Turk and an acknowledged subject of China, had him beheaded and sacked the city; the king\'s son escaped.'),
        (HUMI, 'Humanities Institute, "Oghuz history" (study guide PDF; read through a search extract)', 'https://humanitiesinstitute.org/', DATE,
         'Read: by the 9th century an Oghuz state ruled by a yabghu had been established with its capital at Yangikent on the Syr Darya; the yabghu conquered Khwarazm in 1041, was captured by the Seljuqs in 1043 and executed.'),
        (EHIST, 'e-history.kz, "Kimek Khanate (9th – early 11th centuries)" and the Oghuz state (read through search extracts)', 'https://e-history.kz/en/history-of-kazakhstan/show/9507', DATE,
         'Read: the Kimek state formed in the late 8th and early 9th centuries between the Middle Irtysh and the Zhungarian Gate, first mentioned by al-Yaʿqubi; the last Oghuz djabgu Shahmalik conquered Khwarazm in 1041 and was executed by the Seljuks two years later.'),
        (BRIT_SH, 'Encyclopaedia Britannica, "Shāhi family" (read through a search extract)', 'https://www.britannica.com/topic/Shahi-family', DATE,
         'Read: the last king of the long line, Lagatūrmān, was thrown into prison by his Brahman minister Kallar, who founded the Hindu Shāhi dynasty.'),
        (FXN, 'Foreign Exchanges, "Today in Central Asian history: the Battle of the Baggage (737)" (read through a search extract)', 'https://www.foreignexchanges.news/p/today-in-central-asian-history-the', DATE,
         'Read: the Türgesh established their own kingdom in 699; under Suluk (d. 738) they turned against the Umayyads after 715.')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)

T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
CHN_A = ('contemporary Chinese records (the Sui and Tang histories) within the first half of its years.', '本政权年代前半段已有同时代中国记载（《隋书》、两《唐书》）。')
ARB_A = ('contemporary Arabic, Chinese and numismatic records within the first half of its years.', '本政权年代前半段已有同时代阿拉伯、中国记载与钱币。')
COIN_A = ('contemporary coins and Chinese and Arabic records within the first half of its years.', '本政权年代前半段已有同时代钱币及中国、阿拉伯记载。')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.akhsikath', 'Akhsikath', '阿赫西卡特', 'Akhsikath (Namangan)', '阿赫西卡特（纳曼干）', 'UZB', '40.886555', '71.450515', 'Q2495429',
         'Capital of Farghana in the early Islamic period, on the Syr Darya', '早期伊斯兰时期费尔干纳之都城，在锡尔河畔'),
        ('place.kesh', 'Kesh', '乞史城', 'Shahrisabz', '沙赫里萨布兹', 'UZB', '39.05', '66.83333', 'Q569766',
         'Seat of the kings of Kesh (Shi), later Shahrisabz', '史国诸王治所，即后之沙赫里萨布兹'),
        ('place.zamindawar', 'Zamindawar', '扎敏达瓦尔', 'Zamindawar (Helmand)', '扎敏达瓦尔（赫尔曼德）', 'AFG', '32.4672', '65.2745', 'Q3820180',
         'Seat of the Zunbils and the shrine of the god Zun', '樽比勒王朝治所及樽神庙所在')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, en, zh, men, mzh, cc, lat, lon, nen, nzh in [
        ('place.kath', 'Kath', '柯提', 'near Beruniy (Karakalpakstan)', '比鲁尼附近（卡拉卡尔帕克斯坦）', 'UZB', '41.7', '60.75',
         'The old capital of the Khwarazmshahs on the right bank of the Oxus, washed away in the 10th century (hand point, approximate)', '花剌子模沙之旧都，在阿姆河右岸，10世纪为河水冲毁（手工坐标，近似）'),
        ('place.bunjikat', 'Bunjikat', '彭吉肯特（东曹）', 'Shahristan (Sughd)', '沙赫里斯坦（索格德）', 'TJK', '39.77', '68.8',
         'Capital of Ushrusana, the "city of Ushrusana" (hand point from the enwiki "Osrushana" coordinates)', '乌什鲁萨那之都城，即“乌什鲁萨那城”（据英文维基“Osrushana”坐标之手工坐标）'),
        ('place.kapisa', 'Kapisa', '迦毕试', 'Bagram (Parwan)', '巴格拉姆（帕尔万）', 'AFG', '34.96', '69.27',
         'Kapisi, the summer capital of the kings of Jibin (hand point, approximate)', '迦毕试，罽宾诸王之夏都（手工坐标，近似）'),
        ('place.imakia', 'Imakia', '伊马基亚', 'near Pavlodar (identification disputed)', '巴甫洛达尔附近（比定有争议）', 'KAZ', '52.3', '76.95',
         'Residence of the Kimek khagan on the Irtysh (Hudud al-Alam; hand point at Pavlodar)', '基马克可汗之驻地，在额尔齐斯河畔（《世界境域志》；手工坐标取巴甫洛达尔）'),
        ('place.kyrgyz_ordo', 'Kyrgyz khagan\'s ordo', '黠戛斯可汗牙帐', 'Uybat valley (Khakassia)', '乌伊巴特河谷（哈卡斯）', 'RUS', '53.6', '91',
         'The khagan\'s seat by the Uybat river in the Minusinsk basin (enwiki infobox; hand point, approximate)', '米努辛斯克盆地乌伊巴特河畔之可汗驻地（英文维基信息框；手工坐标，近似）')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, source=W, note_en=nen, note_zh=nzh)
for tid, en, zh, nen, nzh in [
        ('title.ikhshid', 'Ikhshid', '伊赫希德', 'Sogdian xšēδ, "ruler": the kings of Samarkand and Farghana', '粟特语xšēδ，意为“统治者”：撒马尔罕与费尔干纳诸王之号'),
        ('title.bukhar_khudah', 'Bukhar Khudah', '布哈拉胡达', '"Lord of Bukhara", the title of the kings of Bukhara', '“布哈拉之主”，布哈拉诸王之号'),
        ('title.afshin', 'Afshin', '阿夫辛', 'Title of the kings of Ushrusana', '乌什鲁萨那诸王之号'),
        ('title.khwarazmshah', 'Khwarazmshah', '花剌子模沙', 'Title of the kings of Khwarazm', '花剌子模诸王之号')]:
    d.add_term('titles', id=tid, en=en, zh=zh, gender='m', source=W, note_en=nen, note_zh=nzh)
for tid, en, zh, par, nen, nzh in [
        ('eth.chorasmian', 'Chorasmian', '花剌子模人', 'eth.iranian_peoples', 'The Eastern Iranian people of Khwarazm on the lower Oxus', '阿姆河下游花剌子模之东伊朗民族'),
        ('eth.turgesh', 'Türgesh', '突骑施', 'eth.turkic', 'A Duolu tribe of the Western Turks, rulers of the Türgesh khaganate (699–766)', '西突厥咄陆部之一，突骑施汗国（699—766年）之统治者'),
        ('eth.karluk', 'Karluk', '葛逻禄', 'eth.turkic', 'The three-tribe Karluk confederation of the Altai and Zhetysu', '阿尔泰与七河地区之三姓葛逻禄'),
        ('eth.kimek', 'Kimek', '基马克', 'eth.turkic', 'The Kimek (Yemek) tribes of the Irtysh, heads of a seven-tribe union (Gardizi)', '额尔齐斯河之基马克（叶麦克）诸部，七部联盟之首（加尔迪齐）')]:
    d.add_term('ethnic_groups', id=tid, en=en, zh=zh, parent=par, level='people', note_en=nen, note_zh=nzh, source=W)
d.add_term('languages', id='lang.khwarezmian', en='Khwarezmian', zh='花剌子模语', parent='lang.iranian', level='language', iso639_3='xco', source=W,
           note_en='The Eastern Iranian language of Khwarazm, written in a script derived from Aramaic', note_zh='花剌子模之东伊朗语言，以源自阿拉米字母之文字书写')

# ------------------------------------------------------------------ 1. adds (S176 plan, R1 a; D6–D8)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields=fields, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

# --- Kingdom of Samarkand (Kang)
SAM_END_EN = ('Ends c. 738 (S178 D4 a): Ghurak, who seized power in 710, kept for almost thirty years a precarious autonomy between the Umayyads and the Türgesh — he made peace with Qutayba (712), who garrisoned Samarkand, rose with the Sogdians and Suluk (728–737) and appealed to the Tang (718, 731) — until his death (737/738); his son Turgar ruled under the supervision of the Umayyad governor Nasr ibn Sayyar and stopped minting after the Abbasid takeover. Nominal end: c. 755 (Turgar\'s last coinage). '
              if A4 else 'Ends 712 (S178 D4 b): Qutayba ibn Muslim\'s treaty with Ghurak imposed tribute and an Arab garrison in Samarkand (V3). Nominal end: c. 755 (Turgar, the last Ikhshid, stopped minting). ')
SAM_END_ZH = ('约738年止（S178 D4 a）：乌勒伽710年夺位，于倭马亚与突骑施之间维持近三十年之脆弱自主——与屈底波议和（712年），后者驻军撒马尔罕；728—737年随粟特诸国与苏禄起事，并两度乞师于唐（718、731年）——至其卒（737/738年）；其子咄曷在倭马亚总督纳斯尔·伊本·赛雅尔监护下统治，阿拔斯王朝兴起后停铸钱币。名义终止：约755年（咄曷最后之钱币）。'
              if A4 else '712年止（S178 D4 b）：屈底波·伊本·穆斯林与乌勒伽立约，令纳贡并驻阿拉伯军于撒马尔罕（V3）。名义终止：约755年（末代伊赫希德咄曷停铸钱币）。')
SAM = add('samarkand', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB;TJK', 'name_en': 'Kingdom of Samarkand', 'name_zh': '康国',
                        'enwiki': 'Ikhshids of Sogdia', 'wikidata': 'Q112052259'},
          [{'start': 605, 'end': SM1, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + XTS,
            'note_en': TAG[0] + 'S176 C017 (R1 a: Kang heads the Tang list of the Zhaowu kingdoms): the kingdom of Samarkand in Sogdia. Counted from c. 605, when the Sui histories name its king Qumuzhi, who married a Western Turkic princess and became a Turkic vassal (tribute and marriage, no loss of V1); embassies to the Tang from 627. Shishpir, ruler of Kesh, took Samarkand (631–642) and founded the line of the Ikhshids, who called their house "Unash"; Varkhuman received the Tang title of Governor of Kangju (650–655) and is painted in the Afrasiab murals; Tukaspadak was raised by the great chiefs (696), Tarkhun by the people (700). '
                       + SAM_END_EN + 'Labelled Kingdom of Samarkand with the Sogdian kingdoms of R1 (a family label: "Kingdom of X"; S178). ' + T_A[0] + CHN_A[0],
            'note_zh': TAG[1] + 'S176 C017（R1 a：康国居唐代昭武诸国名录之首）：粟特之撒马尔罕王国。自约605年起算，时隋代史籍载其王屈木支娶西突厥女，遂臣突厥（纳贡与联姻，不失V1）；627年起遣使于唐。史国君沙瑟毕取撒马尔罕（631—642年），建伊赫希德王朝，其王室自称“Unash”；拂呼缦受唐康居都督之号（650—655年），见于阿弗拉西阿卜壁画；大首领立笃娑钵提为王（696年），国人立突昏（700年）。'
                       + SAM_END_ZH + '以“某王国”统称R1之粟特诸国（S178）。' + T_A[1] + CHN_A[1]}],
          [P(605, 655, 'Kang under the Western Turks', '突厥治下之康国',
             'From the first named king (c. 605): Qumuzhi\'s Turkic marriage, the embassies to the Tang (627, 631), Shishpir\'s conquest from Kesh and the first Ikhshid coinage, until Varkhuman\'s accession (c. 655).',
             '自首位见于记载之王（约605年）起：屈木支娶突厥女，遣使于唐（627、631年），沙瑟毕自史国取撒马尔罕，伊赫希德王朝始铸钱币，至拂呼缦即位（约655年）止。'),
           P(655, 710 if A4 else 712, 'Varkhuman and his successors', '拂呼缦及其后继诸王',
             'From Varkhuman\'s accession (c. 655): the Tang Area Command of Kangju, the Afrasiab murals, the first Arab raids on Sogdia, kings raised by the great chiefs (696) and by the people (700), '
             + ('until Ghurak overthrew Tarkhun (710).' if A4 else 'until Qutayba\'s treaty and the Arab garrison in Samarkand (712).'),
             '自拂呼缦即位（约655年）起：唐置康居都督府，阿弗拉西阿卜壁画，阿拉伯人初侵粟特，大首领立王（696年）与国人立王（700年），'
             + ('至乌勒伽废突昏（710年）止。' if A4 else '至屈底波立约并驻军撒马尔罕（712年）止。'))]
          + ([P(710, 738, 'Ghurak', '乌勒伽',
                'From Ghurak\'s seizure of power (710): Qutayba\'s treaty and garrison (712), embassies to the Tang (718, 731), the Sogdian revolts with the Türgesh (720–722, 728–737), until Ghurak\'s death (c. 738).',
                '自乌勒伽夺位（710年）起：屈底波立约驻军（712年），遣使于唐（718、731年），粟特诸国联突骑施起事（720—722、728—737年），至乌勒伽卒（约738年）止。')] if A4 else []),
          'enwiki;zhwiki;' + XTS, 'S3-G05-B2 (S178): S176 C017 added under R1 a')
d.add_name(SAM, 'alternative', 'Ikhshids of Sogdia', '粟特伊赫希德王朝', start=642, end=SM1, source=W, note_en='The dynasty of Shishpir (from 642), self-styled "Unash"', note_zh='沙瑟毕所建王朝（642年起），自称“Unash”')
d.add_name(SAM, 'historiographic', 'Kang', '康国', source=XTS, note_en='The Chinese name (Sui and Tang histories), first of the "nine Zhaowu surnames"', note_zh='隋唐史籍之称，昭武九姓之首')

# --- Kingdom of Bukhara (An)
BUK = add('bukhara', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB', 'name_en': 'Kingdom of Bukhara', 'name_zh': '安国',
                      'enwiki': 'Bukhar Khudahs', 'wikidata': 'Q16824911'},
          [{'start': 627, 'end': 709, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + XTS,
            'note_en': TAG[0] + 'S176 C018 (R1 a: An is on the Tang list): the kingdom of the Bukhar Khudahs ("lords of Bukhara"), with its capital at Bukhara (Alanmi in the Tang histories). Counted from King Helingjia, who sent horses to the Tang at the start of the Zhenguan era (c. 627) and claimed twenty-two generations of his house; the earlier kings named by Narshakhi (Abru\'i, Kana, Makh) are undated. Bidun is the first king styled Bukhar Khudah; his widow, the Khatun, ruled as regent for their infant son Tughshada and bought off the first Umayyad raids (674–676); civil war between the Wardan Khudah and the usurper Khunuk Khudah (706–709) opened the city to Qutayba ibn Muslim. '
                       + 'Ends 709 (V1): Qutayba captured Bukhara, imposed tribute and an Arab garrison in the citadel and restored the young Tughshada as his nominee (enwiki; Iranica "Bukhara ii", cited there). The dynasty went on under the caliphs until Isma\'il ibn Ahmad annexed Bukhara to the Samanid state (Abu Ishaq Ibrahim, d. 913). Nominal end: c. 892 (Isma\'il ibn Ahmad\'s annexation). '
                       + T_A[0] + CHN_A[0],
            'note_zh': TAG[1] + 'S176 C018（R1 a：安国在唐代名录中）：布哈拉胡达（“布哈拉之主”）之王国，都布哈拉（唐史作阿滥谧城）。自国王诃陵迦起算，其于贞观初（约627年）献马于唐，自言一姓相承二十二世；纳尔沙希所记更早诸王（阿布鲁伊、卡纳、马赫）无年代可考。比顿为首位称布哈拉胡达之王；其遗孀可敦为幼子吐格沙达摄政，以财货解倭马亚首次来犯（674—676年）；瓦尔丹胡达与篡位者胡努克胡达内战（706—709年），屈底波·伊本·穆斯林乘之。'
                       + '709年止（V1）：屈底波取布哈拉，令纳贡并于内城驻阿拉伯军，复立幼主吐格沙达为其所立之君（英文维基；所引伊朗百科“布哈拉二”）。其王朝于哈里发治下延续，至伊斯玛仪·伊本·艾哈迈德并布哈拉入萨曼王朝（阿布·伊斯哈格·易卜拉欣，卒于913年）。名义终止：约892年（伊斯玛仪·伊本·艾哈迈德兼并）。'
                       + T_A[1] + CHN_A[1]}],
          [P(627, 674, 'Kings of Bukhara', '布哈拉诸王',
             'From King Helingjia\'s embassy to the Tang (c. 627): the "twenty-two generations" of the An kings, the Tang Area Command of 658, Bidun the first Bukhar Khudah, until the first Umayyad raid on Bukhara (674).',
             '自国王诃陵迦遣使于唐（约627年）起：“二十二世”之安国诸王，658年唐置都督府，首位布哈拉胡达比顿，至倭马亚首次进犯布哈拉（674年）止。'),
           P(674, 709, 'The Khatun and Tughshada', '可敦与吐格沙达',
             'From the first Umayyad raid (674): the Khatun\'s regency and tribute, the minority of Tughshada, the civil war of the Wardan Khudah and Khunuk Khudah, until Qutayba captured Bukhara (709).',
             '自倭马亚首次进犯（674年）起：可敦摄政与纳贡，吐格沙达幼冲，瓦尔丹胡达与胡努克胡达之内战，至屈底波取布哈拉（709年）止。')],
          'enwiki;zhwiki;' + XTS, 'S3-G05-B2 (S178): S176 C018 added under R1 a')
d.add_name(BUK, 'alternative', 'Bukhar Khudahs', '布哈拉胡达王朝', source=W, note_en='The dynasty, after its title', note_zh='以王号称其王朝')
d.add_name(BUK, 'historiographic', 'An', '安国', source=XTS, note_en='The Chinese name (Sui and Tang histories)', note_zh='隋唐史籍之称')

# --- Kingdom of Chach (Shi)
CHA = add('chach', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB;KAZ', 'name_en': 'Kingdom of Chach', 'name_zh': '石国', 'enwiki': 'Tashkent'},
          [{'start': 658, 'end': 751, 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + XTS + ';' + ARAMCO,
            'note_en': TAG[0] + 'S176 C019 (R1 a: Shi/Chach is on the Tang list): the kingdom of Chach (Tashkent), with its capital at Zhezhe (Chach). Early in the Daye era (c. 605) the Western Turks killed its king and gave the land to a Turkic prince, Fuzhi: from then the kings were Turkic tuduns installed by the khagans (V1), and the kingdom is counted from 658, when, the khaganate destroyed, the Tang made its city the Area Command of Dayuan under the king Kan Tudun Shesheti (Xin Tang shu). His successors held the Tang titles of king of Shi (c. 713) and Shunyi (740) and pressed the Tang against the Arabs (741). '
                       + 'Ends 751: in 750 Gao Xianzhi accused the king of lacking a vassal\'s manners, took his surrender and had him beheaded at Chang\'an; his son called in the Arabs, who defeated Gao at Talas (751), "and from then Chach served the Arabs" (Xin Tang shu; Aramco World). ' + T_A[0] + CHN_A[0],
            'note_zh': TAG[1] + 'S176 C019（R1 a：石国在唐代名录中）：赭时（塔什干）之石国，都柘折城。大业初（约605年）西突厥杀其王，以特勤匐职统其国：此后诸王为可汗所立之突厥吐屯（V1），故自658年起算，时西突厥已亡，唐以其城为大宛都督府，授其王瞰土屯摄舍提于屈昭穆都督（《新唐书》）。其后诸王受唐封石国王（约713年）、顺义王（740年），并请唐讨大食（741年）。'
                       + '751年止：750年高仙芝劾其无蕃臣礼，约降后斩于长安阙下；王子走大食乞兵，败仙芝于怛逻斯（751年），“自是臣大食”（《新唐书》；《阿美科世界》）。' + T_A[1] + CHN_A[1]}],
          [P(658, 713, 'Tudun kings under the Tang area command', '唐都督府下之吐屯诸王',
             'From the Tang Area Command of Dayuan (658): the Turkic tudun kings of Chach between the Tang, the Second Turkic Khaganate and the Türgesh, until the Tang made Baghatur Tudun king of Shi (c. 713).',
             '自唐置大宛都督府（658年）起：石国之突厥吐屯诸王周旋于唐、后突厥与突骑施之间，至唐封莫贺咄吐屯为石国王（约713年）止。'),
           P(713, 751, 'Kings of Shi', '石国王',
             'From Baghatur Tudun\'s investiture as king of Shi (c. 713): wars with the Arabs and Farghana, the Türgesh alliance (737), Tang titles (740, 742), until Gao Xianzhi\'s execution of the king (750) and the battle of Talas (751).',
             '自莫贺咄吐屯受封石国王（约713年）起：与大食及拔汗那交战，联突骑施（737年），受唐封号（740、742年），至高仙芝斩其王（750年）及怛逻斯之战（751年）止。')],
          'enwiki;zhwiki;' + XTS, 'S3-G05-B2 (S178): S176 C019 added under R1 a')
d.add_name(CHA, 'historiographic', 'Shi', '石国', source=XTS, note_en='The Chinese name; also Zhezhi, Zheshi (Chach)', note_zh='汉文之称；亦作柘支、赭时')

# --- Kingdom of Ushrusana (East Cao)
USH = add('ushrusana', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'TJK;UZB', 'name_en': 'Kingdom of Ushrusana', 'name_zh': '东曹国',
                        'enwiki': 'Principality of Ushrusana', 'wikidata': 'Q17053216'},
          [{'start': 600, 'end': 822, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + XTS,
            'note_en': TAG[0] + 'S176 C020 (R1 a: East Cao is on the Tang list): the kingdom of the Afshins of Ushrusana (Sutrishana, East Cao), with its capital at Bunjikat, between Samarkand and Khujand. Counted from c. 600, when coins begin a first line of kings (Chirdmish, Satachari I–III, Rakhanch I–III; individually undated) who ruled under the Western Turks; an embassy reached the Tang in the Wude era (618–626); the Kavus line followed (c. 720). Umayyad governors raided it and took tribute but never held it; its submissions to al-Mahdi and Harun al-Rashid were nominal. '
                       + 'Ends 822 (R1 a: V1–V3): an Abbasid army under Ahmad ibn Abi Khalid conquered the country and carried the afshin Kawus to Baghdad, where he submitted and became a Muslim; from then the afshins ruled as subjects of the caliph (his son Khaydar, the general al-Afshin). Nominal end: 892 (the Samanid Isma\'il ibn Ahmad killed the last afshin, Sayr ibn Abdallah). '
                       + T_A[0] + 'contemporary coins and Chinese records within the first half of its years.',
            'note_zh': TAG[1] + 'S176 C020（R1 a：东曹在唐代名录中）：乌什鲁萨那（苏对沙那，东曹）阿夫辛之王国，都彭吉肯特，在撒马尔罕与苦盏之间。自约600年起算，时钱币始见第一系诸王（奇尔德米什、萨塔查里一至三世、拉汉奇一至三世；各王年代不详），臣属西突厥；武德年间（618—626年）遣使于唐；其后为卡乌斯一系（约720年）。倭马亚总督屡侵取贡，终未据有；其向马赫迪与哈伦·拉希德之归顺皆属名义。'
                       + '822年止（R1 a：V1—V3）：阿拔斯军在艾哈迈德·伊本·阿比·哈立德率领下征服其地，俘阿夫辛卡乌斯至巴格达，归顺并改信伊斯兰教；此后阿夫辛以哈里发臣属身份统治（其子海达尔，即名将阿夫辛）。名义终止：892年（萨曼王朝伊斯玛仪·伊本·艾哈迈德杀末代阿夫辛萨伊尔·伊本·阿卜杜拉）。'
                       + T_A[1] + '本政权年代前半段已有同时代钱币与中国记载。'}],
          [P(600, 720, 'First dynasty of Ushrusana', '乌什鲁萨那第一王朝',
             'From the first coinage (c. 600): the kings of the first line under the Western Turks and the Tang, the Wude embassy, Qutayba\'s raids (712–714), until the accession of Kharabughra of the Kavus line (c. 720).',
             '自最早之钱币（约600年）起：第一系诸王臣属西突厥与唐，武德年间遣使，屈底波来侵（712—714年），至卡乌斯一系之哈拉布格拉即位（约720年）止。'),
           P(720, 822, 'Afshins of the Kavus line', '卡乌斯一系之阿夫辛',
             'From Kharabughra\'s accession (c. 720): Umayyad raids and tribute, the alliance with Suluk (737), nominal submissions to al-Mahdi and Harun, Kawus\'s independence (813) and the civil war (c. 818), until the Abbasid conquest (822).',
             '自哈拉布格拉即位（约720年）起：倭马亚侵掠取贡，联苏禄（737年），名义归顺马赫迪与哈伦，卡乌斯自立（813年）及内战（约818年），至阿拔斯征服（822年）止。')],
          'enwiki;zhwiki;' + XTS, 'S3-G05-B2 (S178): S176 C020 added under R1 a')
d.add_name(USH, 'alternative', 'Principality of Ushrusana', '乌什鲁萨那公国', source=W, note_en='Also Osrushana, Ustrushana', note_zh='亦作奥什鲁萨那、乌斯特鲁沙那')
d.add_name(USH, 'historiographic', 'Sutrishana', '苏对沙那', source=XTS, note_en='The Tang names: East Cao, Sutuishana, Shuaidushana', note_zh='唐代之称：东曹、苏对沙那、率都沙那')

# --- Kingdom of Khwarazm
KHW_S_EN = ('Start c. 600 (S178 D5 a): Arsamuh, the first king of al-Biruni\'s list confirmed by coins, reigned in the time of the Prophet; the earlier names of the list (Afrig, 305, and his successors) come from al-Biruni\'s genealogy, whose era "must have been unofficial" (Bosworth), and the local royal coinage that runs from the 2nd century BCE (Iranica) names other kings. Traditional (nominal) start: 305 (al-Biruni\'s accession of Afrig). '
            if A5 else 'Start c. 305 (S178 D5 b): al-Biruni\'s accession of Afrig, founder of the Afrighid line at Kath, whose fortress al-Biruni saw in ruins; Bosworth doubts that the era was ever official, and the local royal coinage, issued from the 2nd century BCE to the 8th century CE (Iranica), names kings missing from the list. ')
KHW_S_ZH = ('约600年为始（S178 D5 a）：比鲁尼所列诸王中，阿尔萨穆赫为首位有钱币佐证者，当先知之世；列表中更早诸名（阿夫里格，305年，及其后继）出自比鲁尼之谱系，其纪元“当属非官方”（博斯沃思），而自前2世纪起之本地王家钱币（伊朗百科）另有他王之名。传统（名义）起始：305年（比鲁尼所载阿夫里格即位）。'
            if A5 else '约305年为始（S178 D5 b）：比鲁尼所载柯提之阿夫里格即位，为阿夫里格王朝之祖，比鲁尼尚见其堡垒遗墟；博斯沃思疑此纪元从未官方行用，而前2世纪至8世纪之本地王家钱币（伊朗百科）有列表所缺之王名。')
KHW_PH = ([P(305, 600, 'Early Afrighids', '早期阿夫里格王朝',
             'From Afrig\'s accession (c. 305): the kings of al-Biruni\'s list at Kath under Sasanian, Hephthalite and Turkic overlords, until Arsamuh (c. 600).',
             '自阿夫里格即位（约305年）起：比鲁尼所列柯提诸王，先后臣属萨珊、嚈哒与突厥，至阿尔萨穆赫（约600年）止。')] if not A5 else []) + [
          P(KW0 if A5 else 600, 712, 'Afrighid kingdom before the Arab conquest', '阿拉伯征服前之阿夫里格王国',
            ('From Arsamuh, the first coin-attested king (c. 600): ' if A5 else 'From Arsamuh (c. 600): ')
            + 'Kath under Western Turkic suzerainty, the Tang list\'s Huoxun, ineffective Arab raids, until Qutayba\'s intervention in the war between Azkajwar II and his brother (712).',
            ('自首位有钱币佐证之王阿尔萨穆赫（约600年）起：' if A5 else '自阿尔萨穆赫（约600年）起：')
            + '柯提臣属西突厥，即唐代名录之火寻，阿拉伯人屡侵无功，至屈底波介入阿兹卡吉瓦尔二世兄弟之争（712年）止。'),
          P(712, 995, 'Khwarazmshahs under the caliphs and the Samanids', '哈里发与萨曼王朝宗主下之花剌子模沙',
            'Long phase: no datable turning point divides three centuries of thin records. From Qutayba\'s campaign (712): Askajamuk II restored, Sawashfan\'s embassy to the Tang (751), the conversion of Azkajwar-Abdallah (c. 800), Ibn Fadlan\'s visit (921) and Samanid suzerainty, until the Ma\'munids of Gurganj overthrew the Afrighids (995).',
            '长阶段：三百年间记载稀少，无可确定之转折点。自屈底波来征（712年）起：复立阿斯卡贾穆克二世，稍施芬遣使于唐（751年），阿兹卡吉瓦尔-阿卜杜拉改宗（约800年），伊本·法德兰来访（921年）及萨曼宗主权，至玉龙杰赤之马蒙家族推翻阿夫里格王朝（995年）止。'),
          P(995, 1017, 'Ma\'munid Khwarazmshahs', '马蒙王朝花剌子模沙',
            'From the Ma\'munid seizure of the title (995): Gurganj as capital and a court of learning (Avicenna, al-Biruni), Mahmud of Ghazni\'s demand for the khutba (1014), until the Ghaznavid conquest (1017).',
            '自马蒙家族夺取王号（995年）起：以玉龙杰赤为都，宫廷为学术中心（伊本·西那、比鲁尼），加兹尼之马哈茂德索取呼图白（1014年），至加兹尼征服（1017年）止。')]
KHW = add('khwarazm', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB;TKM;KAZ', 'name_en': 'Kingdom of Khwarazm', 'name_zh': '花剌子模王国',
                       'enwiki': 'Afrighids', 'wikidata': 'Q2602572'},
          [{'start': KW0, 'end': 1017, 'start_precision': 'circa', 'certainty': 'probable' if A5 else 'disputed', 'source': 'enwiki;zhwiki;' + IR_COIN + ';' + XTS,
            'note_en': TAG[0] + 'S176 C025 (R1 a: Huoxun is on the Tang list): the kingdom of the Khwarazmshahs on the lower Oxus, first at Kath, from 995 at Gurganj. ' + KHW_S_EN
                       + 'Under Western Turkic suzerainty, then the caliphs: in 712 Qutayba ibn Muslim exploited the war between Azkajwar II and his brother, devastated the land and restored the dynasty in Askajamuk II, a prince of the house (investiture, S134 reading; no gap); King Sawashfan sent an embassy to the Tang (751); Azkajwar-Abdallah turned Muslim (early 9th century); the Khwarazmshahs were Samanid vassals in the 10th century (tribute and khutba, no loss of V1–V3); the Ma\'munids of Gurganj took the title in 995 (internal take-over, a phase; S176 C026). '
                       + 'Ends 1017: Mahmud of Ghazni defeated the Khwarazmians at Hazarasp after the murder of Ma\'mun II and annexed the country. ' + T_A[0] + COIN_A[0],
            'note_zh': TAG[1] + 'S176 C025（R1 a：火寻在唐代名录中）：阿姆河下游花剌子模沙之王国，初都柯提，995年起都玉龙杰赤。' + KHW_S_ZH
                       + '先后臣属西突厥与哈里发：712年屈底波·伊本·穆斯林乘阿兹卡吉瓦尔二世兄弟之争，残破其地，复立王族阿斯卡贾穆克二世（册封，从S134之读法；不设中断）；国王稍施芬遣使于唐（751年）；阿兹卡吉瓦尔-阿卜杜拉改信伊斯兰教（9世纪初）；10世纪花剌子模沙为萨曼王朝藩属（纳贡与呼图白，不失V1—V3）；995年玉龙杰赤之马蒙家族夺取王号（内部夺权，作一阶段；S176 C026）。'
                       + '1017年止：马蒙二世被弑后，加兹尼之马哈茂德于哈扎拉斯普败花剌子模军，并其国。' + T_A[1] + COIN_A[1]}],
          KHW_PH, 'enwiki;zhwiki;' + IR_COIN, 'S3-G05-B2 (S178): S176 C025 added under R1 a, with the Ma\'munids (C026) as its last phase')
d.add_name(KHW, 'alternative', 'Afrighids', '阿夫里格王朝', end=995, source=W, note_en='The first line of Khwarazmshahs (al-Biruni)', note_zh='第一系花剌子模沙（比鲁尼）')
d.add_name(KHW, 'alternative', 'Ma\'munids', '马蒙王朝', start=995, end=1017, source=W, note_en='The second line, at Gurganj', note_zh='第二系，都玉龙杰赤')
d.add_name(KHW, 'historiographic', 'Huoxun', '火寻', source=XTS, note_en='The Tang name (also Huoliximi)', note_zh='唐代之称（亦作货利习弥）')

# --- Kimek Khaganate
KIM = add('kimek', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'KAZ;RUS', 'name_en': 'Kimek Khaganate', 'name_zh': '基马克汗国',
                    'enwiki': 'Kimak–Kipchak confederation', 'wikidata': 'Q2477776'},
          [{'start': 880, 'end': 1050, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;' + EHIST,
            'note_en': TAG[0] + 'S176 C028 (I5 v1.12: a tribal confederation under one supreme ruler is a single polity): the khaganate of the seven Kimek tribes (Yemek, Imur, Tatar, Bayandur, Kipchak, Lanikaz, Ajlad; Gardizi) on the Irtysh, its khagan residing at Imakia. Formed at the end of the 9th century after the fall of the Uyghur Khaganate, "ruled by a khagan who was the supreme among subject leaders" (enwiki; e-history.kz: first mentioned by al-Ya\'qubi); with the Oghuz it drove the Pechenegs west (c. 890s) and was described in the Hudud al-Alam (982). '
                       + 'Ends c. 1050: by the early 11th century the khagan was only a war leader, the Kipchaks became independent and moved west, and the Kimeks fell under their sway (the Kipchaks and Cumans after the Kimeks are recorded as non_polity, X0550). No khagan is named in the sources. ' + T_A[0] + 'contemporary Arabic and Persian accounts (al-Ya\'qubi, Ibn Khordadbeh, the Hudud al-Alam) within the first half of its years.',
            'note_zh': TAG[1] + 'S176 C028（I5 v1.12：奉一最高统治者之部落联盟为单一政权）：额尔齐斯河畔七部基马克（叶麦克、伊穆尔、鞑靼、巴彦都尔、钦察、拉尼卡兹、阿只剌德；加尔迪齐）之汗国，可汗驻伊马基亚。回鹘汗国亡后，9世纪末形成，“由居诸部首领之上之可汗统治”（英文维基；e-history.kz：始见于雅古比）；与乌古斯共逐佩切涅格人西去（约890年代），见载于《世界境域志》（982年）。'
                       + '约1050年止：11世纪初可汗仅为军事首领，钦察独立西迁，基马克反受其制（基马克之后之钦察与库曼记为非政权，X0550）。史料未载可汗之名。' + T_A[1] + '本政权年代前半段已有同时代阿拉伯与波斯记载（雅古比、伊本·胡尔达兹比赫、《世界境域志》）。'}],
          [P(880, 1050, 'Kimek Khaganate on the Irtysh', '额尔齐斯河之基马克汗国',
             'Long phase: the sources give no datable turning point between the formation and the Kipchak ascendancy. From the formation of the seven-tribe union (c. 880): the Irtysh pastures and Imakia, the expulsion of the Pechenegs with the Oghuz, the Hudud al-Alam\'s description (982), until the Kipchaks broke away (c. 1050).',
             '长阶段：自形成至钦察崛起，史料无可确定之转折点。自七部联盟形成（约880年）起：据额尔齐斯河牧地与伊马基亚，联乌古斯逐佩切涅格人，《世界境域志》之记述（982年），至钦察分离（约1050年）止。')],
          'enwiki;' + EHIST, 'S3-G05-B2 (S178): S176 C028 added (I5 v1.12)')
d.add_name(KIM, 'alternative', 'Kimek–Kipchak confederation', '基马克-钦察联盟', source=W, note_en='The enwiki title; also Kimak, Yemek', note_zh='英文维基标题；亦作基马克、叶麦克')

# --- Kingdom of Farghana (C009, S177 D6 a)
FAR = add('farghana', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB;KGZ;TJK', 'name_en': 'Kingdom of Farghana', 'name_zh': '拔汗那',
                       'enwiki': 'Ferghana Kingdom', 'wikidata': 'Q16836300'},
          [{'start': 437, 'end': 819, 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + XTS,
            'note_en': TAG[0] + 'S176 C009 (R1 a: Bahan is on the Tang list; S177 D6 a: a polity of its own, not the later span of Dayuan): the kingdom of Farghana (Poluona, Bahan), "whose kings have succeeded one another without a break since the Wei and Jin" (Xin Tang shu), first at Kasai, later at Akhsikath. Counted from its first embassy to the Northern Wei with Dong Wan (437), a century after Dayuan\'s last record; tribute "without interruption" followed (479). In the Zhenguan era the Western Turkic lord Kan Baghatur killed King Qibi and Ashina Shuni seized the capital; his son Ebozhi raised Qibi\'s nephew Aliaocan, whom the Tang made governor of Xiuxun (658) (a prince of the house; the Turkic lords are not stored). Qutayba made it tributary (715), the Tang restored it, and the ikhshid at-Tar sheltered the Sogdian rebels (720–722); in 739 Arslan Tarkhan (Asilan Dagan), a Turk, took the throne, helped the Tang against the Türgesh, married a Tang princess (744; the country renamed Ningyuan) and fought for the Tang at Talas (751). '
                       + 'Ends 819: the governor of Khorasan, Ghassan ibn Abbad, gave Farghana to the Samanid Ahmad ibn Asad, ending the old dynasty. ' + T_A[0] + 'contemporary Chinese records (the Wei, Sui and Tang histories) within the first half of its years.',
            'note_zh': TAG[1] + 'S176 C009（R1 a：拔汗那在唐代名录中；S177 D6 a：独立政权，非大宛之后续时段）：拔汗那（破洛那）王国，“其王自魏、晋相承不绝”（《新唐书》），初都渴塞，后都阿赫西卡特。自随董琬遣使北魏（437年）起算，时距大宛最后记载约一世纪；其后“贡使不绝”（479年）。贞观中西突厥瞰莫贺咄杀王契苾，阿瑟那鼠匿夺其城；其子遏波之立契苾兄子阿了参为王，唐授休循州刺史（658年）（王族之人；突厥诸首领不录）。屈底波令其纳贡（715年），唐复之，伊赫希德阿塔尔庇护粟特起事者（720—722年）；739年突厥人阿悉烂达干即位，助唐平突骑施，尚唐公主（744年；改国号宁远），并随唐军战于怛逻斯（751年）。'
                       + '819年止：呼罗珊总督加桑·伊本·阿巴德以拔汗那授萨曼家族之艾哈迈德·伊本·阿萨德，旧王朝遂终。' + T_A[1] + '本政权年代前半段已有同时代中国记载（《魏书》、《隋书》、两《唐书》）。'}],
          [P(437, 630, 'Kingdom of Poluona', '破洛那国',
             'Long phase: the records give no datable turning point between the first embassy and the Turkic seizure. From the embassy with Dong Wan (437): blood-sweating horses sent to the Northern Wei (479), Hephthalite and Western Turkic overlords, until the Western Turkic seizure of the capital (c. 630).',
             '长阶段：自首次遣使至突厥夺城，记载无可确定之转折点。自随董琬遣使（437年）起：献汗血马于北魏（479年），先后臣属嚈哒与西突厥，至西突厥夺其都城（约630年）止。'),
           P(630, 739, 'Bahan under the Turks and the Tang', '突厥与唐治下之拔汗那',
             'From the Western Turkic seizure (c. 630): Ashina Shuni and Ebozhi, King Aliaocan and the Tang governorship of Xiuxun (658), Qutayba\'s conquest (715), the ikhshid at-Tar and the Sogdian revolt, the divided kingdom (726), until Arslan Tarkhan took the throne (739).',
             '自西突厥夺城（约630年）起：阿瑟那鼠匿与遏波之，国王阿了参与唐休循州（658年），屈底波征服（715年），伊赫希德阿塔尔与粟特起事，国分为二（726年），至阿悉烂达干即位（739年）止。'),
           P(739, 819, 'Ningyuan', '宁远国',
             'From Arslan Tarkhan\'s accession (739): the Tang alliance against the Türgesh, the princess and the name Ningyuan (744), the battle of Talas (751), troops for the Tang against An Lushan, Abbasid raids, until the Samanid appointment (819).',
             '自阿悉烂达干即位（739年）起：联唐平突骑施，尚公主并改国号宁远（744年），怛逻斯之战（751年），出兵助唐讨安禄山，阿拔斯来侵，至萨曼家族受封（819年）止。')],
          'enwiki;zhwiki;' + XTS, 'S3-G05-B2 (S178): S176 C009 added under R1 a and S177 D6 a')
d.add_name(FAR, 'alternative', 'Ningyuan', '宁远国', start=744, end=819, source=XTS, note_en='The name given by Emperor Xuanzong (744)', note_zh='唐玄宗所赐国号（744年）')
d.add_name(FAR, 'alternative', 'Principality of Farghana', '费尔干纳公国', source=W, note_en='The enwiki form (Ferghana Kingdom)', note_zh='英文维基之称（费尔干纳王国）')
d.add_name(FAR, 'historiographic', 'Poluona', '破洛那', end=630, source='zhwiki', note_en='The Wei shu name', note_zh='《魏书》之称')

# --- Kingdom of Kesh (D8)
if A8:
    KES = add('kesh', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB', 'name_en': 'Kingdom of Kesh', 'name_zh': '史国', 'enwiki': 'Shahrisabz'},
              [{'start': 605, 'end': SM1, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': 'zhwiki;' + XTS,
                'note_en': TAG[0] + 'S176 C021 tested (S178 D8 a; R1 a: Shi/Kesh is on the Tang list): the kingdom of Kesh (Shi, Kashana), with its capital first south of the Dumo river and then at the walled city of Kesh (Shahrisabz). Its king Dizhe, a cadet of the Kang royal house, first sent tribute to the Sui in the Daye era (605–616) and "was the strongest"; King Shishpir sent gifts to the Tang (642) and took Samarkand; the Tang made Kesh the prefecture of Qusha under King Zhaowu Shiahe (658); King Hubiduo sent dancers to the Tang (727), after which "its rulers often died and were replaced". '
                           + ('Ends with Samarkand (c. 738, D4 a): Kesh joined the Sogdian revolts with the Türgesh until their defeat. ' if A4 else 'Ends with Samarkand (712, D4 b): Qutayba subdued Kesh and Nasaf with Samarkand. ')
                           + 'Passes the S128 test for kingdoms known from foreign records: four kings named in dated Chinese records. ' + T_A[0] + CHN_A[0],
                'note_zh': TAG[1] + 'S176 C021检验（S178 D8 a；R1 a：史国在唐代名录中）：史国（佉沙、羯霜那）王国，初都独莫水南，后都乞史城（沙赫里萨布兹）。其王狄遮为康国王之庶，大业中（605—616年）始通中国，“号最强盛”；君沙瑟毕献方物于唐（642年）并取撒马尔罕；显庆时唐以其地为佉沙州，授君昭武失阿喝刺史（658年）；君忽必多献舞女（727年），其后“君长数死、立”。'
                           + ('与康国同止（约738年，D4 a）：史国随粟特诸国联突骑施起事，至其败亡。' if A4 else '与康国同止（712年，D4 b）：屈底波征服撒马尔罕时兼服史国与那色波。')
                           + '合于S128对仅见于外国记载之王国之检验：四王见于有年代之中国记载。' + T_A[1] + CHN_A[1]}],
              [P(605, 658, 'Kesh of King Dizhe', '狄遮之史国',
                 'From King Dizhe\'s first tribute to the Sui (c. 605): "the strongest" of the Zhaowu kingdoms, the city of Kesh built, Shishpir\'s embassy (642) and conquest of Samarkand, until the Tang prefecture of Qusha (658).',
                 '自狄遮始贡于隋（约605年）起：“号最强盛”，筑乞史城，沙瑟毕遣使（642年）并取撒马尔罕，至唐置佉沙州（658年）止。'),
               P(658, SM1, 'Prefecture of Qusha', '佉沙州',
                 'From the Tang prefecture under King Zhaowu Shiahe (658): Arab raids, Hubiduo\'s embassy (727) and the Sogdian revolts, '
                 + ('until the Türgesh defeat and Ghurak\'s death (c. 738).' if A4 else 'until Qutayba subdued Kesh with Samarkand (712).'),
                 '自唐以昭武失阿喝为佉沙州刺史（658年）起：阿拉伯来侵，忽必多遣使（727年）与粟特诸国起事，'
                 + ('至突骑施败亡与乌勒伽卒（约738年）止。' if A4 else '至屈底波兼服史国与撒马尔罕（712年）止。'))],
              'zhwiki;' + XTS, 'S3-G05-B2 (S178): S176 C021 tested; Kesh added (D8 a)')
    d.add_name(KES, 'historiographic', 'Shi (Kesh)', '史国', source=XTS, note_en='The Tang names: Shi, Qusha, Jieshuangna', note_zh='唐代之称：史、佉沙、羯霜那')
else:
    KES = None

# --- Nezak Huns (D6)
if A6:
    NEZ = add('nezak', {'region_id': CA, 'region2_id': SA, 'evidence_tier': 'A', 'present_day_codes': 'AFG;PAK', 'name_en': 'Nezak Huns', 'name_zh': '奈扎克匈人',
                        'enwiki': 'Nezak Huns', 'wikidata': 'Q30325571'},
              [{'start': 484, 'end': 665, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;' + VONDR + ';' + UNIVIE_N + ';' + IR_NEZ,
                'note_en': TAG[0] + 'S176 C016 tested (S178 D6 a): the Nezak shahs of Zabulistan and Kapisa (the kingdom of Jibin of the Tang histories), known from their "King of Nezak" coins with the winged buffalo-head crown. Counted from the start of their coinage, after the defeat and death of Peroz I (484): "likely around 484/490" (Vondrovec); they took Kabulistan and opened a mint near Bagram in the first quarter of the 6th century (University of Vienna). Tributaries of the Hephthalites, sharing the land with the late Alchons (crossover coinage), from 625 vassals of the Western Turks (the bull crown; no installed ruler); Xuanzang (c. 630) met their king, a fierce warrior ruling eleven dependent principalities; thirteen embassies went to the Tang (619–665), whose envoys heard of twelve generations from the founder Xinnie (Khingal) to Hexiezhi (658). '
                           + 'Ends 665: Abd al-Rahman ibn Samura took Kabul after a siege of months; the king (probably Ghar-ilchi) was spared on becoming a Muslim, and the Turk Shahi Barha Tegin, his commander or vassal, replaced the dynasty (P00288). ' + T_A[0] + 'contemporary coins, Xuanzang\'s account and Tang records within the first half of its years.',
                'note_zh': TAG[1] + 'S176 C016检验（S178 D6 a）：扎布尔斯坦与迦毕试之奈扎克沙（唐史之罽宾国），以其带翼水牛头冠之“奈扎克王”钱币著称。自其钱币始铸起算，在卑路斯一世败死（484年）之后：“约484/490年”（冯德罗维奇）；6世纪前二十五年取喀布尔斯坦，于巴格拉姆附近另设铸币场（维也纳大学）。先为嚈哒之纳贡者，与晚期阿尔洪人共处（交叉钱币），625年起为西突厥藩属（牛头冠；未有被立之君）；玄奘（约630年）见其王，勇烈而统十一属国；遣使于唐十三次（619—665年），唐使闻自始祖馨孽至曷撷支（658年）凡十二世。'
                           + '665年止：阿卜杜·拉赫曼·伊本·萨穆拉围喀布尔数月而取之；其王（或即曷撷支）改信伊斯兰教得免，其将领或藩臣突厥沙希之巴尔哈特勤代其王朝（P00288）。' + T_A[1] + '本政权年代前半段已有同时代钱币、玄奘记述与唐代记载。'}],
              [P(484, 625, 'Nezak shahs', '奈扎克沙',
                 'From the first "King of Nezak" coinage (c. 484): Zabulistan and the mint of Ghazni, the conquest of Kabulistan and the Kapisa mint (early 6th century), Hephthalite overlordship and the Alchon crossover coins, until Tong Yabghu\'s Turks reached Kapisa and Gandhara (625).',
                 '自首批“奈扎克王”钱币（约484年）起：据扎布尔斯坦与加兹尼铸币场，取喀布尔斯坦并设迦毕试铸币场（6世纪初），臣属嚈哒及与阿尔洪人之交叉钱币，至统叶护之突厥抵迦毕试与犍陀罗（625年）止。'),
               P(625, 665, 'Kingdom of Jibin', '罽宾国',
                 'From the Western Turkic conquest of the south (625): the bull crown as a sign of Turkic sovereignty, Xuanzang\'s visit (c. 630), the Tang embassies and the Area Command of Xiuxian (658), the Arab wars, until the fall of Kabul (665).',
                 '自西突厥征服南方（625年）起：牛头冠为臣属突厥之标志，玄奘来访（约630年），遣使于唐与唐置修鲜都督府（658年），与阿拉伯人交战，至喀布尔陷落（665年）止。')],
              'enwiki;' + VONDR, 'S3-G05-B2 (S178): S176 C016 tested; the Nezak Huns added (D6 a)')
    d.add_name(NEZ, 'alternative', 'Kingdom of Kapisa', '迦毕试国', source=W, note_en='After the summer capital (Kapisi)', note_zh='以夏都迦毕试为名')
    d.add_name(NEZ, 'historiographic', 'Jibin', '罽宾', source=XTS, note_en='The Tang name of the kingdom of Kapisa and Kabul', note_zh='唐代对迦毕试与喀布尔王国之称')
else:
    NEZ = None

# --- Karluk Yabghu (D7)
if A7:
    KAR = add('karluk', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'KGZ;KAZ', 'name_en': 'Karluk Yabghu', 'name_zh': '葛逻禄叶护国',
                         'enwiki': 'Karluk Yabghu', 'wikidata': 'Q4215328'},
                [{'start': 766, 'end': 840, 'certainty': 'disputed', 'source': 'enwiki;zhwiki',
                  'note_en': TAG[0] + 'S176 C027 tested (S178 D7 a): the state of the Three Karluks under their yabghu in Zhetysu. Counted from 766, when the Karluks took Suyab and the Türgesh lands; before that the Karluk yabghus were vassals of the Second Turkic and Uyghur khaganates (746). Al-Ya\'qubi names "the king of the Kharlukhiyya, Jabghuya" among the rulers who submitted to al-Mahdi (775–785); coins of Karluk yabghus and khagans (Inal Tegin, Köbäk, Arslan Kül Erkin) survive undated. '
                             + 'Ends 840: when the Kyrgyz destroyed the Uyghur Khaganate, the Karluk yabghu Bilge Kül Qadir took the khagan\'s title (enwiki), from which the Kara-Khanid khanate is counted (P00336); the Kara-Khanid house is variously taken as Karluk, Chigil or Yaghma, so the yabghu state is kept apart (title change rule v1.19 not applied). No yabghu of 766–840 is named by date. ' + T_A[0] + 'contemporary Arabic and Chinese records and coins within the first half of its years.',
                  'note_zh': TAG[1] + 'S176 C027检验（S178 D7 a）：七河地区三姓葛逻禄叶护之国。自766年起算，时葛逻禄取碎叶与突骑施故地；此前葛逻禄叶护为后突厥与回鹘之藩属（746年）。雅古比所列归顺马赫迪（775—785年）诸王中有“葛逻禄之王叶护”；葛逻禄叶护与可汗（伊纳勒特勤、科贝克、阿尔斯兰·阙·俟斤）之钱币传世而无年代。'
                             + '840年止：黠戛斯灭回鹘，葛逻禄叶护毗伽阙卡迪尔称可汗（英文维基），喀喇汗国自此起算（P00336）；喀喇汗王族或谓出于葛逻禄，或谓炽俟、样磨，故叶护国别为一政权（不适用v1.19称号变更规则）。766—840年诸叶护无有年代可考者。' + T_A[1] + '本政权年代前半段已有同时代阿拉伯与中国记载及钱币。'}],
                [P(766, 840, 'Karluk yabghus of Zhetysu', '七河之葛逻禄叶护',
                   'From the conquest of Suyab (766): the Three Karluks in Zhetysu between the Uyghurs, the Tang and the Abbasids, the submission to al-Mahdi, the coinage of the yabghus, until the yabghu took the khagan\'s title (840).',
                   '自取碎叶（766年）起：三姓葛逻禄据七河，周旋于回鹘、唐与阿拔斯之间，归顺马赫迪，叶护铸钱，至叶护称可汗（840年）止。')],
                'enwiki;zhwiki', 'S3-G05-B2 (S178): S176 C027 tested; the Karluk Yabghu added (D7 a)')
    d.add_name(KAR, 'alternative', 'Three Karluks', '三姓葛逻禄', source='zhwiki', note_en='Üç Karluk, the three-tribe confederation', note_zh='三姓葛逻禄联盟')
else:
    KAR = None

NEW = [x for x in (SAM, BUK, CHA, USH, KHW, KIM, FAR, KES, NEZ, KAR) if x]
B2 = list(LEGACY7) + NEW

# ------------------------------------------------------------------ 2. legacy polities: fields and names
d.set_polity(WTK, enwiki='Western Turkic Khaganate', wikidata='Q874357', present_day_codes='KGZ;KAZ;CHN;UZB;TJK;TKM', source=W)
d.set_polity(TOK, enwiki='Tokhara Yabghus', wikidata='Q55435552', present_day_codes='AFG;TJK;UZB;TKM', source=W,
             founder_en='Ishbara Yabghu' if A1 else 'Tardush Shad', founder_zh='阿史那沙钵罗' if A1 else '呾度设')
d.set_polity(TSH, enwiki='Turk Shahis', wikidata='Q39047075', present_day_codes='AFG;PAK', source=W)
d.set_polity(ZUN, enwiki='Zunbil dynasty', wikidata='Q229780', present_day_codes='AFG', source=W)
d.set_polity(TUR, enwiki='Türgesh', wikidata='Q1277895', present_day_codes='KGZ;KAZ;CHN', source=W)
d.set_polity(OGH, enwiki='Oghuz Yabgu State', wikidata='Q1099731', present_day_codes='KAZ;UZB;TKM', founder_en='', founder_zh='', source=W)
d.set_polity(KYR, enwiki='Kyrgyz Khaganate', wikidata='Q2047076', present_day_codes='RUS;MNG', founder_en='Achu Khagan', founder_zh='阿热可汗', source=W)
for pid, typ, en, zh, nen, nzh in [
        (WTK, 'official', 'On Oq', '十箭', 'Old Turkic On oq budun, "the ten-arrow people"', '古突厥语On oq budun，“十箭部落”'),
        (WTK, 'historiographic', 'Western Tujue', '西突厥', 'The Chinese name', '汉文之称'),
        (TOK, 'alternative', 'Yabghus of Tokharistan', '吐火罗叶护', 'Tokhara Yabghu in the Tang histories', '唐史之吐火罗叶护'),
        (TSH, 'alternative', 'Kabul Shahs', '喀布尔沙', 'The Kabul Shah of the Arab sources; Jibin in the Tang histories', '阿拉伯史料之喀布尔沙；唐史之罽宾'),
        (ZUN, 'alternative', 'Rutbils of Zabulistan', '扎布尔斯坦之鲁特比尔', 'Zunbil or Rutbil in the Arab sources; Xieyu in the Tang histories', '阿拉伯史料作樽比勒或鲁特比尔；唐史作谢䫻'),
        (TUR, 'alternative', 'Türgesh Khaganate', '突骑施汗国', 'Türügeš budun in the Old Turkic inscriptions', '古突厥文碑铭之Türügeš budun'),
        (OGH, 'alternative', 'Oghuz il', '乌古斯国', 'The "Oghuz land" of the sources; yabghus of Yangikent', '史料之“乌古斯之地”；养吉干之叶护'),
        (KYR, 'alternative', 'Yenisei Kyrgyz Khaganate', '叶尼塞吉尔吉斯汗国', 'Qïrğïz El; Xiajiasi in the Tang histories', 'Qïrğïz El；唐史作黠戛斯')]:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. spans (D1, D2, D3; Oghuz end; notes restated; nominal years in the standard form)
d.set_span(WTK, 1, start=603, end=657, start_precision='circa', end_precision='', certainty='probable', source='enwiki;zhwiki', drop_phases=True,
           note_en=TAG[0] + 'the Western Turkic Khaganate (On Oq, "ten arrows") of the Ashina khagans, with its main seat at Suyab in the Chu valley and a summer seat at Navekat. Counted from the final division of the Turkic Khaganate at the death of Tardu (603), as in the First and Eastern Turkic Khaganates (P00250, P00263; G01); Istämi and Tardu (553–603) were yabghus of the united empire. Shikui reconquered Tashkent and raided Persia (c. 616–617); Tong Yabghu (618–628) ruled from the Tarim to the Caspian, sent his son to conquer Tokharistan (625) and his nephew into the Caucasus with Heraclius (627–628); after his murder the Dulu and Nushibi wings set up rival khagans, and from 642 the Tang intervened. '
                   + 'Ends 657: Su Dingfang defeated Ashina Helu on the Irtysh and captured him; the ten tribes were divided under the Tang appointees Ashina Mishe and Ashina Buzhen (Kunling and Mengchi protectorates), whose successors to 742 are not listed (A.3); the land is recorded as an administration (657–699, S178). ' + T_A[0] + 'contemporary Chinese, Byzantine and Sogdian records within the first half of its years.',
           note_zh=TAG[1] + '阿史那可汗之西突厥汗国（十箭），牙帐在楚河谷之碎叶，夏庭在新城（纳维卡特）。自达头可汗卒、突厥汗国最终分裂（603年）起算，与第一突厥汗国、东突厥汗国（P00250、P00263；G01）一致；室点密与达头（553—603年）为统一汗国之叶护。射匮可汗复取塔什干并侵波斯（约616—617年）；统叶护可汗（618—628年）统治自塔里木至里海，遣其子征吐火罗斯坦（625年），遣其侄入高加索会希拉克略（627—628年）；其被弑后咄陆、弩失毕两厢各立可汗，642年起唐朝干预。'
                   + '657年止：苏定方于额尔齐斯河败擒阿史那贺鲁；十姓分属唐所立之阿史那弥射与阿史那步真（昆陵、濛池都护府），其至742年之后继者不列（A.3）；其地记为治理区（657—699年，S178）。' + T_A[1] + '本政权年代前半段已有同时代中国、拜占庭与粟特记载。')
TOK_S_EN = ('Start c. 630 (S178 D1 a): Ishbara Yabghu, son of Tardush Shad, struck coins in his own name dated by his own regnal years (the 15th year at Khusp, c. 645) while the Western Turkic khagans fought the Dulu–Nushibi civil war, and acted on his own account; his father Tardush Shad had been installed in 625 by his own father, the khagan Tong Yabghu, as sub-king of the conquered south (V1: an appanage of the khaganate). Nominal start: 625 (Tardush Shad). '
            if A1 else 'Start 625 (S178 D1 b; legacy): Tong Yabghu conquered Tokharistan, replaced its Hephthalite rulers with Turks and installed his son Tardush Shad as yabghu at Kunduz. ')
TOK_S_ZH = ('约630年为始（S178 D1 a）：呾度设之子沙钵罗叶护以己名及己之在位年号铸币（于胡斯普铸于第十五年，约645年），时西突厥可汗陷于咄陆、弩失毕内战，叶护自主行事；其父呾度设乃625年由其父统叶护可汗立为南方所征服地之副王（V1：汗国之分封）。名义起始：625年（呾度设）。'
            if A1 else '625年为始（S178 D1 b；旧数据）：统叶护可汗征服吐火罗斯坦，以突厥人代嚈哒诸统治者，立其子呾度设为叶护，驻昆都士。')
d.set_span(TOK, 1, start=TS0, end=758, start_precision='circa' if A1 else '', end_precision='', certainty='probable', source='enwiki;zhwiki;' + XTS, drop_phases=True,
           note_en=TAG[0] + 'the Turkic yabghus of Tokharistan, at Kunduz and from c. 726 in Badakhshan, overlords of the Hephthalite principalities of the 27 (Xuanzang), of the Turk Shahis and the Zunbils ("212 kingdoms, governors and prefects", Puluo\'s letter to the Tang, 718). ' + TOK_S_EN
                   + 'After the Arab capture of Balkh (652–653) and the fall of the khaganate (657) the yabghus were invested by the Tang (Yuezhi Area Command at Kunduz); they backed the revolt of Nezak Tarkhan, after which Qutayba ibn Muslim (710) restored Arab rule in Tokharistan and sent a yabghu to Damascus as a hostage; the Arabs held Balkh from 726. Ends 758: the last record, when the yabghu Wunaduo (Udita?) came to the Tang court and sent troops against An Lushan. The principalities of Tokharistan are recorded as `filter` (R1 a; S178). '
                   + T_A[0] + 'contemporary coins, Xuanzang\'s account and Tang records within the first half of its years.',
           note_zh=TAG[1] + '吐火罗斯坦之突厥叶护，驻昆都士，约726年起驻巴达赫尚，为二十七国（玄奘）之嚈哒诸公国、突厥沙希与樽比勒之宗主（“二百一十二国王、都督、刺史”，仆罗718年上唐书）。' + TOK_S_ZH
                   + '阿拉伯人取巴尔赫（652—653年）、西突厥亡（657年）后，叶护受唐册封（以昆都士置月氏都督府）；其支持奈扎克·塔尔汗起事，屈底波·伊本·穆斯林（710年）复阿拉伯对吐火罗斯坦之统治，并遣一叶护至大马士革为质；726年起阿拉伯人据巴尔赫。758年止：最后记载，时叶护乌那多入唐朝觐，并出兵讨安禄山。吐火罗斯坦诸公国记为筛除（R1 a；S178）。'
                   + T_A[1] + '本政权年代前半段已有同时代钱币、玄奘记述与唐代记载。')
d.set_span(TSH, 1, start=665, end=822, start_precision='circa', end_precision='circa', certainty='probable', source='enwiki;' + BRIT_SH, drop_phases=True,
           note_en=TAG[0] + 'the Turk Shahis (Kabul Shahs) of Kabulistan and Gandhara, with a summer capital at Kabul and a winter capital at Udabhandapura, probably Khalaj, vassals of the Tokhara Yabghus and invested by the Tang. Counted from the Arab capture of Kabul (665), after which Barha Tegin, a commander or vassal of the last Nezak king, took the throne and drove the Arabs back to Arachosia. Tegin Shah, invested by the Tang (719), abdicated for his son Fromo Kesaro ("Caesar of Rome", 739), who defeated the Arabs and made them pay tax; Khingala submitted nominally to al-Mahdi (775–785); in 815 al-Ma\'mun\'s army defeated Pati Dumi, who turned Muslim and paid tribute. '
                   + 'Ends c. 822: the Brahmin minister Kallar deposed Lagaturman and founded the Hindu Shahi dynasty (P00332; Britannica "Shāhi family"). Cliopatria\'s 561–874 is a date check. ' + T_A[0] + 'contemporary coins, Tang records and Arab chronicles within the first half of its years.',
           note_zh=TAG[1] + '喀布尔斯坦与犍陀罗之突厥沙希（喀布尔沙），夏都喀布尔，冬都乌陀槃荼补罗，或为哈拉吉人，为吐火罗叶护之藩属，受唐册封。自阿拉伯人取喀布尔（665年）起算，其后末代奈扎克王之将领或藩臣巴尔哈特勤即位，逐阿拉伯人退至阿拉霍西亚。特勤沙受唐册封（719年），传位于其子拂菻罽娑（“罗马之凯撒”，739年），后者败阿拉伯人并令其纳税；欣迦罗名义归顺马赫迪（775—785年）；815年马蒙之军败帕提杜米，后者改信伊斯兰教并纳贡。'
                   + '约822年止：婆罗门大臣卡拉尔废拉迦突曼，建印度沙希王朝（P00332；《大英百科》“沙希家族”）。Cliopatria之561—874年为date_check。' + T_A[1] + '本政权年代前半段已有同时代钱币、唐代记载与阿拉伯编年史。')
d.set_span(ZUN, 1, start=680, end=870, start_precision='circa', end_precision='circa', certainty='probable', source='enwiki;' + IR_SAF + ';' + XTS, drop_phases=True,
           note_en=TAG[0] + 'the Zunbils (Rutbils) of Zabulistan and al-Rukhkhaj, with their seats at Zamindawar, the shrine of the god Zun, and Ghazni. Counted from c. 680, when Rutbil, brother of the Kabul Shah, broke away and founded his own kingdom (al-Tabari). The Zunbils destroyed the Umayyad "Army of Destruction" (698) and made a truce with al-Hajjaj after the revolt of Ibn al-Ash\'ath; Shiquer was invested by the Tang (720) and Hyecho found Zabul "not subject to other countries" (726); from 769, after Ma\'n ibn Za\'ida\'s victory near Ghazni, they paid tribute to the Abbasid governors irregularly (no loss of V1–V3). '
                   + 'Ends c. 870: Ya\'qub ibn al-Layth killed the Zunbil in Rukhkhaj (864) and conquered Zamindawar and Zabulistan (869–870; Iranica "Saffarids"). ' + T_A[0] + 'contemporary Arab chronicles, Tang records and coins within the first half of its years.',
           note_zh=TAG[1] + '扎布尔斯坦与鲁赫哈吉之樽比勒（鲁特比尔），治扎敏达瓦尔（樽神庙所在）与加兹尼。自约680年起算，时喀布尔沙之兄鲁特比尔自立为王（塔巴里）。樽比勒歼倭马亚“毁灭之军”（698年），伊本·艾什阿斯叛乱后与哈贾吉休战；誓屈尔受唐册封（720年），慧超见谢䫻“不属余国”（726年）；769年马安·伊本·扎伊达于加兹尼附近获胜后，向阿拔斯总督不时纳贡（不失V1—V3）。'
                   + '约870年止：叶尔孤白·伊本·莱斯于鲁赫哈吉杀樽比勒（864年），并征服扎敏达瓦尔与扎布尔斯坦（869—870年；伊朗百科“萨法尔王朝”）。' + T_A[1] + '本政权年代前半段已有同时代阿拉伯编年史、唐代记载与钱币。')
TUR_EN = (TAG[0] + 'the khaganate of the Türgesh, a Duolu tribe of the Western Turks, with its seats at Suyab and Talas. Üch Elig (Wuzhile) drove out the Tang protégé Ashina Huseluo and founded the khaganate (699), taking Suyab (703); his son Saqal fought the Tang (708–709). '
          + ('Qapaghan Qaghan of the Second Turkic Khaganate killed Saqal at Bolchu (711) and held the Türgesh until Suluk was raised (716): a dependency gap (S178 D2 a). ' if A2 else 'Qapaghan Qaghan killed Saqal at Bolchu (711); the Türgesh were subject to the Second Turkic Khaganate until Suluk was raised (716), kept as one polity because the interruption is thinly attested (S178 D2 b). ')
          + 'Suluk defeated the Umayyads repeatedly (the Day of Thirst, 724; the Defile, 731) until the battle of Kharistan (737) and his murder (738); the Yellow and Black factions then fought, Kül-chor (Baga Tarkhan) killed the Tang pretender Ashina Xin (742), and later khagans were invested by the Tang and the Uyghurs. Ends 766: the Karluks took Zhetysu. ' + T_A[0] + 'contemporary Chinese, Arabic and Old Turkic records within the first half of its years.')
TUR_ZH = (TAG[1] + '西突厥咄陆部之突骑施之汗国，牙帐碎叶与怛逻斯。乌质勒逐唐所立之阿史那斛瑟罗，建汗国（699年），取碎叶（703年）；其子娑葛与唐交战（708—709年）。'
          + ('后突厥默啜可汗于博尔楚之战杀娑葛（711年），控制突骑施，至苏禄被立（716年）：依附中断（S178 D2 a）。' if A2 else '默啜可汗于博尔楚之战杀娑葛（711年）；突骑施臣属后突厥，至苏禄被立（716年），因中断记载薄弱仍作一个政权（S178 D2 b）。')
          + '苏禄屡败倭马亚军（渴水日之战，724年；隘路之战，731年），至哈里斯坦之战（737年）及被弑（738年）；其后黄、黑两姓相攻，莫贺达干杀唐所遣阿史那昕（742年），后之可汗受唐与回鹘册封。766年止：葛逻禄取七河。' + T_A[1] + '本政权年代前半段已有同时代中国、阿拉伯与古突厥文记载。')
d.set_span(TUR, 1, start=699, end=766, start_precision='', end_precision='', certainty='probable', source='enwiki;zhwiki;' + FXN, drop_phases=True, note_en=TUR_EN, note_zh=TUR_ZH)
if A2:
    d.add_gap(TUR, last_year=711, resume_year=716, source='enwiki;zhwiki', reason_en='S178 D2 a: Qapaghan Qaghan\'s rule over the Türgesh after Bolchu (711) until Suluk (716)',
              note_en='After a dependency gap (712–715: the Second Turkic Khaganate ruled the Türgesh after Bolchu), Suluk, a Black Türgesh chor, was raised as khagan (716; zhwiki 715) when Qapaghan died, and the Türgesh were the leading power of the western steppe until his murder (738); after civil war the Karluks took Zhetysu (766).',
              note_zh='经依附中断（712—715年：博尔楚之战后后突厥统治突骑施）后，默啜死，黑姓突骑施之啜苏禄被立为可汗（716年；中文维基作715年），突骑施为西部草原之首强，至苏禄被弑（738年）；内战之后葛逻禄取七河（766年）。')
d.set_span(OGH, 1, start=750, end=1043, start_precision='circa', end_precision='circa', certainty='disputed', source='enwiki;' + HUMI + ';' + EHIST, drop_phases=True,
           note_en=TAG[0] + 'the Oghuz yabghu state of the lower Syr Darya and the Aral steppe, with its capital at Yangikent (Jankent). Counted from c. 750 (legacy and Cliopatria; after the Oghuz lost Zhetysu to the Türgesh and Karluks), though the first records date from the 9th century ("by the 9th century an Oghuz state ruled by a yabghu", Humanities Institute): with the Karluks and Kimeks the Oghuz drove the Kangars and Pechenegs from the Syr Darya (c. 893); Ibn Fadlan met their lords (922); they helped Kievan Rus against the Khazars (965). The Seljuks broke away at Jand (c. 985); the yabghu turned Muslim (c. 1003). '
                   + 'Ends c. 1043: the last yabghu Shah Malik took Khwarazm (1041) but was driven out by the Seljuks (1042) and captured and executed (1043; Humanities Institute; e-history.kz). The legacy end 1055 (Cliopatria) is a date check. The Oghuz yabghus before Ali are legendary (Abu\'l-Ghazi) and not listed. ' + T_A[0] + 'contemporary Arabic and Persian accounts within the first half of its years.',
           note_zh=TAG[1] + '锡尔河下游与咸海草原之乌古斯叶护国，都养吉干（贾肯特）。自约750年起算（旧数据与Cliopatria；乌古斯失七河于突骑施与葛逻禄之后），然最早记载在9世纪（“至9世纪已有叶护统治之乌古斯国”，人文研究所）：乌古斯联葛逻禄、基马克逐康里与佩切涅格人出锡尔河（约893年）；伊本·法德兰见其诸首领（922年）；助基辅罗斯攻可萨（965年）。塞尔柱人于毡的分离（约985年）；叶护改信伊斯兰教（约1003年）。'
                   + '约1043年止：末代叶护沙·马利克取花剌子模（1041年），为塞尔柱人所逐（1042年），被擒处死（1043年；人文研究所；e-history.kz）。旧终年1055年（Cliopatria）为date_check。阿里以前之乌古斯叶护出于传说（阿布哈齐），不列。' + T_A[1] + '本政权年代前半段已有同时代阿拉伯与波斯记载。')
KYR_E_EN = ('Ends 1207 (S178 D3 a): after 925 the khaganate kept to its Yenisei homeland, where its authority had always lain (Drompp; Golden); the Liao recorded Kyrgyz tribute and embassies, and in a clash with the Qara Khitai (c. 1130) the Kyrgyz were not defeated; in 1207 they submitted to Jochi (the Mongol prefectures of Yilan and Qianqian followed). No khagan after 866 is named. '
            if A3 else 'Ends 925 (S178 D3 b; legacy): the end of the Kyrgyz supremacy on the steppe after the Khitan advance (924). Nominal end: 1207 (the Kyrgyz of the Yenisei, with Liao records of tribute and embassies, submitted to Jochi). ')
KYR_E_ZH = ('1207年止（S178 D3 a）：925年后汗国退守叶尼塞故地，其权力本即限于此（德罗姆普；戈尔登）；辽朝记黠戛斯朝贡遣使，约1130年与西辽交战未败；1207年降于术赤（蒙古其后设益兰州与谦谦州）。866年后之可汗无名可考。'
            if A3 else '925年止（S178 D3 b；旧数据）：契丹西进（924年）后黠戛斯在草原之霸权告终。名义终止：1207年（叶尼塞之黠戛斯，辽朝有其朝贡遣使之记载，降于术赤）。')
d.set_span(KYR, 1, start=840, end=KY1, start_precision='', end_precision='' if A3 else 'circa', certainty='probable', source='enwiki;zhwiki', drop_phases=True,
           note_en=TAG[0] + 'the khaganate of the Yenisei Kyrgyz, centred in the Minusinsk basin. Counted from 840, when Achu (Are) Khagan, at war with the Uyghurs since the 820s, sacked Ordu-Baliq and destroyed the Uyghur Khaganate; the Kyrgyz khans of 693–711 and 758–c. 820 were subject to the Second Turkic and Uyghur khaganates (I5). The Kyrgyz and the Tang hunted down the Uyghurs (840–848); the Tang invested Ïnǧu Khagan (847) and received Kyrgyz embassies until 874. Their supremacy was "nominal and military", without lasting rule on the Mongolian plateau (Golden). '
                   + KYR_E_EN + T_A[0] + 'contemporary Chinese records and Yenisei inscriptions within the first half of its years.',
           note_zh=TAG[1] + '叶尼塞吉尔吉斯之汗国，以米努辛斯克盆地为中心。自840年起算，时自820年代即与回鹘交战之阿热可汗攻破窝鲁朵八里，灭回鹘汗国；693—711年及758—约820年之黠戛斯首领分别臣属后突厥与回鹘（I5）。黠戛斯与唐共逐回鹘（840—848年）；唐册封英武诚明可汗（847年），至874年仍受其使。其霸权“名义而属军事性质”，未在蒙古高原建立持久统治（戈尔登）。'
                   + KYR_E_ZH + T_A[1] + '本政权年代前半段已有同时代中国记载与叶尼塞碑铭。')

# ------------------------------------------------------------------ 4. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
rp(WTK, [P(603, 618, 'Early Western khagans', '西突厥早期诸可汗',
           'From the division at Tardu\'s death (603): Heshana driven from Dzungaria, Shikui\'s reconquest of Tashkent and raids into Persia (c. 616–617), until Tong Yabghu\'s accession (618).',
           '自达头卒而汗国分裂（603年）起：处罗可汗被逐出准噶尔，射匮可汗复取塔什干并侵波斯（约616—617年），至统叶护即位（618年）止。'),
         P(618, 628, 'Tong Yabghu Qaghan', '统叶护可汗',
           'From Tong Yabghu\'s accession (618): rule from the Tarim to the Caspian, Xuanzang\'s visit to Suyab, the conquest of Tokharistan (625) and the Caucasian war beside Heraclius (627–628), until his murder (628).',
           '自统叶护即位（618年）起：统治自塔里木至里海，玄奘至碎叶，征服吐火罗斯坦（625年），随希拉克略作战于高加索（627—628年），至其被弑（628年）止。'),
         P(628, 657, 'Dulu–Nushibi wars and the Tang conquest', '咄陆弩失毕之争与唐之征服',
           'From the murder of Tong Yabghu (628): rival khagans of the Dulu and Nushibi wings, the Tang conquests in the Tarim (640–648), Ashina Helu\'s reunion of the tribes (651), until his defeat on the Irtysh (657).',
           '自统叶护被弑（628年）起：咄陆、弩失毕两厢各立可汗，唐取塔里木诸国（640—648年），阿史那贺鲁统合诸部（651年），至其于额尔齐斯河败亡（657年）止。')], src='enwiki;zhwiki')
rp(TOK, [P(TS0, 657, 'Yabghus of Tokharistan under the khaganate' if not A1 else 'Ishbara Yabghu and his successors', '汗国治下之吐火罗叶护' if not A1 else '沙钵罗叶护及其后继',
           (f'From Ishbara Yabghu\'s own coinage (c. {TS0}): ' if A1 else f'From the conquest of Tokharistan (625): Tardush Shad at Kunduz, Xuanzang\'s visit, ')
           + 'mints at Khusp, Herat and Shuburgan, the Arab capture of Balkh (652–653), until the fall of the Western Turkic Khaganate (657).',
           (f'自沙钵罗叶护自铸钱币（约{TS0}年）起：' if A1 else '自征服吐火罗斯坦（625年）起：呾度设驻昆都士，玄奘来访，')
           + '胡斯普、赫拉特与舒布尔甘铸币，阿拉伯人取巴尔赫（652—653年），至西突厥汗国亡（657年）止。'),
         P(657, 710, 'Yabghus under the Tang protectorate', '唐都督府下之吐火罗叶护',
           'From the fall of the khaganate (657): the Yuezhi Area Command at Kunduz, help to Peroz III in Sistan, the Hephthalite revolt in Badghis and Termez (689–704), Pantu Nili\'s embassy (705), until Qutayba ended the revolt of Nezak Tarkhan (710).',
           '自汗国亡（657年）起：以昆都士置月氏都督府，助卑路斯三世于锡斯坦，巴德吉斯与铁尔梅兹之嚈哒起事（689—704年），那都泥利遣使（705年），至屈底波平奈扎克·塔尔汗之乱（710年）止。'),
         P(710, 758, 'Yabghus of Badakhshan', '巴达赫尚之叶护',
           'From Qutayba\'s reconquest (710): a yabghu held hostage in Damascus, Puluo\'s letter to the Tang (718), the Arab occupation of Balkh and the flight to Badakhshan (726), the Tang investitures (729, 749), until the last embassy (758).',
           '自屈底波复征吐火罗（710年）起：一叶护质于大马士革，仆罗上书于唐（718年），阿拉伯人据巴尔赫、叶护走巴达赫尚（726年），唐之册封（729、749年），至最后遣使（758年）止。')], src='enwiki;zhwiki;' + XTS)
rp(TSH, [P(665, 739, 'Barha Tegin and Tegin Shah', '巴尔哈特勤与特勤沙',
           'From the fall of Kabul to the Arabs (665): Barha Tegin\'s counter-offensive to Arachosia, the Zunbil split (c. 680), Tegin Shah\'s rule over Kabul and Gandhara, the Tang investiture (719) and Hyecho\'s visit (726), until Tegin Shah abdicated (739).',
           '自喀布尔陷于阿拉伯（665年）起：巴尔哈特勤反攻至阿拉霍西亚，樽比勒分立（约680年），特勤沙统治喀布尔与犍陀罗，受唐册封（719年），慧超来访（726年），至特勤沙让位（739年）止。'),
         P(739, 815, 'Fromo Kesaro and his successors', '拂菻罽娑及其后继',
           'From Fromo Kesaro\'s accession (739): victories over the Arabs and the overstruck coins, Bo Fuzhun\'s Tang title (745), the Tang withdrawal after Talas, Khingala\'s nominal submission to al-Mahdi (775–785), until al-Ma\'mun\'s army defeated Pati Dumi (815).',
           '自拂菻罽娑即位（739年）起：屡败阿拉伯人并于敌币加铸铭文，勃匐准受唐封号（745年），怛逻斯后唐撤出，欣迦罗名义归顺马赫迪（775—785年），至马蒙之军败帕提杜米（815年）止。'),
         P(815, 822, 'Tributaries of the Abbasids', '阿拔斯之纳贡者',
           'Short phase: the defeat of 815 changed the polity\'s standing (conversion, tribute, ceded cities) seven years before its end. From Pati Dumi\'s defeat (815): the king\'s conversion, a tribute of 1.5 million dirhams, the golden throne sent to Mecca (816), until Kallar deposed Lagaturman (c. 822).',
           '短阶段：815年之败改变本政权地位（改宗、纳贡、割城），距其亡仅七年。自帕提杜米之败（815年）起：国王改宗，岁贡一百五十万迪拉姆，金座送麦加（816年），至卡拉尔废拉迦突曼（约822年）止。')], src='enwiki;' + BRIT_SH)
rp(ZUN, [P(680, 698, 'Rutbil\'s kingdom', '鲁特比尔之国',
           'From Rutbil\'s break with Kabul (c. 680): the defeat of Yazid ibn Ziyad (681), the Zunbil\'s death attacking Sistan (685), the Arab anarchy in Sistan, until the Umayyad "Army of Destruction" (698).',
           '自鲁特比尔与喀布尔分立（约680年）起：败叶齐德·伊本·齐亚德（681年），樽比勒攻锡斯坦战死（685年），锡斯坦阿拉伯人内乱，至倭马亚“毁灭之军”（698年）止。'),
         P(698, 769, 'Zunbils under Tang investiture', '受唐册封之樽比勒',
           'From the destruction of the Umayyad army (698): Ibn al-Ash\'ath\'s campaign and the truce with al-Hajjaj, Shiquer\'s Tang investiture (720), Hyecho\'s visit (726), the defeat of al-Asfah (727–728), until Ma\'n ibn Za\'ida\'s victory near Ghazni (769).',
           '自歼倭马亚军（698年）起：伊本·艾什阿斯之役及与哈贾吉休战，誓屈尔受唐册封（720年），慧超来访（726年），败阿斯法赫（727—728年），至马安·伊本·扎伊达于加兹尼附近获胜（769年）止。'),
         P(769, 870, 'Zunbils paying tribute to the Abbasids', '向阿拔斯纳贡之樽比勒',
           'From Ma\'n ibn Za\'ida\'s victory (769): irregular tribute to the governors of al-Mahdi and Harun, double tribute to al-Ma\'mun, until Ya\'qub ibn al-Layth killed the Zunbil (864) and conquered Zabulistan (c. 870).',
           '自马安·伊本·扎伊达获胜（769年）起：不时向马赫迪与哈伦之总督纳贡，向马蒙纳双倍之贡，至叶尔孤白·伊本·莱斯杀樽比勒（864年）并征服扎布尔斯坦（约870年）止。')], src='enwiki;' + IR_SAF)
rp(TUR, [P(699, 711 if A2 else 716, 'Üch Elig and Saqal', '乌质勒与娑葛',
           'From the foundation of the khaganate (699): the capture of Suyab (703), Saqal\'s war with the Tang (708–709), until Qapaghan\'s victory at Bolchu (711)' + ('.' if A2 else ' and the years under the Second Turkic Khaganate, until Suluk was raised (716).'),
           '自建汗国（699年）起：取碎叶（703年），娑葛与唐交战（708—709年），至默啜于博尔楚获胜（711年）' + ('止。' if A2 else '及臣属后突厥之数年，至苏禄被立（716年）止。')),
         P(716, 738, 'Suluk', '苏禄',
           ('After the dependency gap (712–715), from Suluk\'s elevation (716): ' if A2 else 'From Suluk\'s elevation (716): ')
           + 'the Tang princess Jiaohe (722), the Day of Thirst (724), the Sogdian rising (728–730), the Defile (731), the battle of Kharistan (737), until his murder (738).',
           ('经依附中断（712—715年）后，自苏禄被立（716年）起：' if A2 else '自苏禄被立（716年）起：')
           + '唐以交河公主妻之（722年），渴水日之战（724年），粟特起事（728—730年），隘路之战（731年），哈里斯坦之战（737年），至其被弑（738年）止。'),
         P(738, 766, 'Civil war and the last khagans', '内乱与末代诸可汗',
           'From Suluk\'s murder (738): the Yellow and Black factions, Kül-chor\'s killing of Ashina Xin (742) and his death (744), khagans invested by the Tang and the Uyghurs, until the Karluks took Zhetysu (766).',
           '自苏禄被弑（738年）起：黄、黑两姓相攻，莫贺达干杀阿史那昕（742年）及其死（744年），唐与回鹘册立之可汗，至葛逻禄取七河（766年）止。')], src='enwiki;zhwiki')
rp(OGH, [P(750, 893, 'Oghuz of the Syr Darya steppe', '锡尔河草原之乌古斯',
           'From the loss of Zhetysu (c. 750): the Oghuz in the Karatau foothills and the Aral steppe, wars with the Toquz Oghuz, Kimeks and Karluks (al-Ya\'qubi), Abdallah ibn Tahir\'s raid (828–845), until the Oghuz and Khazars drove out the Pechenegs (c. 893).',
           '自失七河（约750年）起：乌古斯据卡拉套山麓与咸海草原，与九姓乌古斯、基马克、葛逻禄交战（雅古比），阿卜杜拉·伊本·塔希尔来侵（828—845年），至乌古斯联可萨逐佩切涅格人（约893年）止。'),
         P(893, 985, 'Yabghus of Yangikent', '养吉干之叶护',
           'From the expulsion of the Pechenegs (c. 893): the yabghu at Yangikent on the lower Syr Darya, Ibn Fadlan\'s journey (922), the alliance with Kievan Rus against the Khazars (965), until the Seljuks broke away at Jand (c. 985).',
           '自逐佩切涅格人（约893年）起：叶护驻锡尔河下游之养吉干，伊本·法德兰之旅（922年），联基辅罗斯攻可萨（965年），至塞尔柱人于毡的分离（约985年）止。'),
         P(985, 1043, 'Ali and Shah Malik', '阿里与沙·马利克',
           'From the Seljuk secession (c. 985): risings against taxation, the conversion to Islam (c. 1003), Shah Malik\'s defeat of the Seljuks (1034) and conquest of Khwarazm (1041), until his capture and execution by the Seljuks (1043).',
           '自塞尔柱分离（约985年）起：反苛税之起事，改信伊斯兰教（约1003年），沙·马利克败塞尔柱（1034年）并取花剌子模（1041年），至其为塞尔柱所擒杀（1043年）止。')], src='enwiki;' + HUMI)
rp(KYR, [P(840, 925, 'Kyrgyz supremacy', '黠戛斯称霸',
           'From the sack of Ordu-Baliq (840): the pursuit of the Uyghurs with the Tang (840–848), Tang investitures (845, 847), embassies to 874, the nominal hegemony over the steppe, until the Khitan advance to the west (924).',
           '自攻破窝鲁朵八里（840年）起：与唐共逐回鹘（840—848年），受唐册封（845、847年），遣使至874年，名义称霸草原，至契丹西进（924年）止。')]
         + ([P(925, 1207, 'Kyrgyz on the Yenisei', '叶尼塞之黠戛斯',
               'Long phase: after the 10th century the Kyrgyz are almost absent from the sources until their submission to the Mongols. From the end of the steppe supremacy (925): tribute and embassies to the Liao, the clash with the Qara Khitai (c. 1130), until the submission to Jochi (1207).',
               '长阶段：10世纪后黠戛斯几不见于史料，至降蒙古止。自草原霸权告终（925年）起：向辽朝贡遣使，与西辽交战（约1130年），至降于术赤（1207年）止。')] if A3 else []),
   src='enwiki;zhwiki')
for pid in NEW:
    PH[pid] = [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row; zhwiki and the Xin Tang shu cross-check)
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGACY7}
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert,
             start_precision=sp if s != '' else 'unknown', end_precision=ep if e != '' else ('unknown' if s != '' and sp != 'floruit' else ''),
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if sp == 'floruit' and e == '':
        f['end_precision'] = 'unknown'
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
KHAGAN, YAB, KING, SHAH, IKH, BKH, AFS, KWS = ('title.khagan', 'title.yabghu', 'title.king', 'title.shah', 'title.ikhshid', 'title.bukhar_khudah',
                                              'title.afshin', 'title.khwarazmshah')

# --- Western Turkic khagans (enwiki "Western Turkic Khaganate" (Khagans 603–658); zhwiki "西突厥")
LT = ('enwiki "Western Turkic Khaganate" (khagans of the independent khaganate); zhwiki "西突厥"', '英文维基“西突厥汗国”（独立汗国之可汗）；中文维基“西突厥”')
R(WTK, 'R004776', 'Niri Qaghan', '泥利可汗', 603, 604, KHAGAN, cert='disputed', lst=LT, src='enwiki;zhwiki', x_en='the table gives no years (the infobox 587–604); khagan in the west at the division of 603', x_zh='王表无年代（信息框作587—604年）；603年分裂时为西方之可汗')
R(WTK, 'R004777', 'Heshana Qaghan', '曷萨那可汗', 604, 611, KHAGAN, alt_en='Chuluo Qaghan', alt_zh='泥撅处罗可汗', lst=LT, src='enwiki;zhwiki', x_en='son of Niri; driven out of Dzungaria and defeated by Shikui; fled to the Sui', x_zh='泥利之子；被逐出准噶尔，为射匮所败，奔隋')
R(WTK, 'R004778', 'Shikui Khagan', '射匮可汗', 611, 618, KHAGAN, lst=LT, src='enwiki;zhwiki', x_en='grandson of Tardu; reconquered Tashkent and raided Persia (c. 616–617)', x_zh='达头之孙；复取塔什干并侵波斯（约616—617年）')
R(WTK, 'R004779', 'Tong Yabghu Qaghan', '统叶护可汗', 618, 628, KHAGAN, lst=LT, src='enwiki;zhwiki', x_en='brother of Shikui; murdered by his uncle (628; zhwiki 630)', x_zh='射匮之弟；为其叔父所弑（628年；中文维基作630年）')
R(WTK, 'R004780', 'Külüg Sibir', '莫贺咄侯屈利俟毗可汗', 628, 630, KHAGAN, lst=LT, src='enwiki;zhwiki', x_en='son of Tardu, raised by the Dulu', x_zh='达头之子，咄陆部所立')
R(WTK, 'R004781', 'Sy Yabghu Qaghan', '肆叶护可汗', 631, 632, KHAGAN, lst=LT, src='enwiki;zhwiki', x_en='son of Tong Yabghu, raised by the Nushibi (legacy end 633 corrected to the table)', x_zh='统叶护之子，弩失毕部所立（旧终年633年按王表改正）')
R(WTK, 'R004782', 'Duolu Qaghan', '咄陆可汗', 633, 634, KHAGAN, alt_en='Ashina Nishu', alt_zh='阿史那泥孰', lst=LT, src='enwiki;zhwiki')
R(WTK, 'R004783', 'Ishbara Tolis', '沙钵罗咥利失可汗', 634, 639, KHAGAN, lst=LT, src='enwiki;zhwiki', x_en='brother of Duolu; divided the ten tribes into the Dulu and Nushibi wings (legacy end 638 corrected)', x_zh='咄陆之弟；分十姓为咄陆、弩失毕两厢（旧终年638年已改正）')
R(WTK, 'R004784', 'Yukuk Shad', '乙毗咄陆可汗', 639, 642, KHAGAN, lst=LT, src='enwiki;zhwiki', x_en='son of the last Eastern khagan, brought in by the Dulu (legacy start 638 corrected)', x_zh='东突厥末代可汗之子，咄陆部引立（旧始年638年已改正）')
R(WTK, 'R004785', 'Irbis Seguy', '乙毗射匮可汗', 642, 651, KHAGAN, lst=LT, src='enwiki;zhwiki', x_en='raised by the Nushibi with Taizong\'s support; overthrown by Ashina Helu (the table 642–650)', x_zh='弩失毕部得唐太宗支持所立；为阿史那贺鲁所推翻（王表作642—650年）')
R(WTK, 'R004786', 'Ashina Helu', '阿史那贺鲁', 651, 657, KHAGAN, alt_en='Ishbara Qaghan', alt_zh='沙钵罗可汗', lst=LT, src='enwiki;zhwiki', x_en='captured after the battle of the Irtysh (657) and died in Chang\'an (658)', x_zh='额尔齐斯河之战（657年）后被擒，卒于长安（658年）')

# --- Yabghus of Tokharistan (enwiki "Tokhara Yabghus" (known yabghus); Xin Tang shu ch. 221B)
LY = ('enwiki "Tokhara Yabghus" (List of known yabghus); Xin Tang shu ch. 221B', '英文维基“吐火罗叶护”（已知叶护）；《新唐书》卷二百二十一下')
if A1:
    DROP('R004871', 'S178 D1 a: Tardush Shad (625–630) was installed by his father the khagan as sub-king; his years fall before the start (c. 630) and he is named in the nominal start')
else:
    R(TOK, 'R004871', 'Tardush Shad', '呾度设', 625, 630, YAB, lst=LY, src='enwiki;zhwiki', x_en='son of Tong Yabghu, installed at Kunduz; poisoned by his son (630)', x_zh='统叶护之子，立于昆都士；为其子所毒杀（630年）')
R(TOK, 'R004872', 'Ishbara Yabghu', '阿史那沙钵罗', 630, 650, YAB, cert='probable', alt_en='Ishbara Tegin', alt_zh='沙钵罗特勤', lst=LY, src='enwiki;zhwiki',
  x_en='son of Tardush Shad; first yabghu to mint coins (15th regnal year at Khusp, c. 645); end "650?" (legacy end 642 corrected)', x_zh='呾度设之子；首位铸币之叶护（于胡斯普铸于在位第十五年，约645年）；终年“650年？”（旧终年642年已改正）')
DROP('R004873', 'S178: "Yukuk Shad, 642–653" is the Western Turkic khagan Yukuk Shad (P00264); no yabghu of that name is recorded in Tokharistan')
R(TOK, 'R004874', 'Wushipo', '阿史那乌湿波', 653, 660, YAB, cert='disputed', lst=LY, src='enwiki;' + XTS,
  x_en='"Wu-shih-po of the A-shih-na dynasty", the first yabghu confirmed by the Tang (Yuezhi Area Command, Xianqing era); perhaps the same as Wu-shih-mu (653–660); the legacy name Zhenzhu Yabghu (a Western Turkic prince) corrected', x_zh='“阿史那乌湿波”，首位受唐册封之叶护（显庆中月氏都督府）；或即乌湿摩（653—660年）；旧名真珠叶护（西突厥王子）已改正')
R(TOK, 'R004875', 'Pantu Nili', '那都泥利', 705, 718, YAB, sp='floruit', ep='floruit', alt_en='Panduo Nili', alt_zh='盘兔泥利', lst=LY, src='enwiki;' + XTS,
  x_en='sent his brother Puluo to the Tang (705); still yabghu in Puluo\'s letter of 718; ruled from Badakhshan', x_zh='遣其弟仆罗入唐（705年）；仆罗718年上书时仍为叶护；治巴达赫尚')
R(TOK, 'R004876', 'Qutluq Ton Tardu', '骨咄禄顿达度', 729, '', YAB, sp='floruit', lst=LY, src='enwiki;' + XTS,
  x_en='invested by the Tang as Tokhara Yabghu and king of the Hephthalites; asked for help against the Arabs (729); the legacy row "Puluo, 718–758" (Puluo was the yabghu\'s brother and envoy) corrected', x_zh='受唐册封为吐火罗叶护、挹怛王；请援以抗大食（729年）；旧行“仆罗，718—758年”（仆罗乃叶护之弟与使者）已改正')
R(TOK, None, 'Shili Mangqieluo', '失里忙伽罗', 749, '', YAB, sp='floruit', lst=LY, src='enwiki;' + XTS, x_en='asked the Tang for troops against the Tibetans and Jieshi (749)', x_zh='请安西兵讨吐蕃与羯师（749年）')
R(TOK, None, 'Wunaduo', '乌那多', 758, 758, YAB, sp='floruit', ep='exact', cert='disputed', lst=LY, src='enwiki;' + XTS, x_en='came to the Tang court and sent troops against An Lushan (758); identification with Udita uncertain', x_zh='入唐朝觐并出兵讨安禄山（758年）；比定为乌迪塔未定')

# --- Turk Shahis (enwiki "Turk Shahis"; Britannica "Shāhi family")
LS = ('enwiki "Turk Shahis"', '英文维基“突厥沙希”')
R(TSH, 'R005118', 'Barha Tegin', '巴尔哈特勤', 665, 680, SHAH, lst=LS, x_en='commander or vassal of the last Nezak king; took Kabul after the Arab occupation', x_zh='末代奈扎克王之将领或藩臣；阿拉伯占领后取喀布尔')
R(TSH, 'R005119', 'Tegin Shah', '特勤沙', 680, 739, SHAH, ep='exact', alt_en='Khorasan Tegin Shah', alt_zh='乌散特勤洒', lst=LS, src='enwiki;' + XTS, x_en='invested by the Tang as Geluodazhi Tegin (719); abdicated (739)', x_zh='受唐册封为葛罗达支特勒（719年）；让位（739年）')
R(TSH, 'R005120', 'Fromo Kesaro', '拂菻罽娑', 739, 745, SHAH, sp='exact', lst=LS, x_en='"Caesar of Rome"; defeated the Arabs and overstruck their coins', x_zh='“罗马之凯撒”；败阿拉伯人并于其钱币加铸铭文')
R(TSH, 'R005121', 'Bo Fuzhun', '勃匐准', 745, '', SHAH, sp='exact', lst=LS, x_en='given the Tang title of General of the Left (745); end unknown (legacy 775 has no source)', x_zh='受唐左将军之号（745年）；终年不详（旧作775年无出处）')
R(TSH, 'R005122', 'Khingala', '欣迦罗', 775, 785, SHAH, sp='floruit', ep='floruit', cert='disputed', lst=LS, x_en='Hanhal, Kabul Shah, submitted nominally to al-Mahdi (775–785; al-Ya\'qubi); perhaps the same as Bo Fuzhun', x_zh='喀布尔沙哈恩哈勒，名义归顺马赫迪（775—785年；雅古比）；或即勃匐准')
R(TSH, 'R005123', 'Pati Dumi', '帕提杜米', 815, '', SHAH, sp='floruit', cert='disputed', lst=LS, x_en='invaded Khorasan in the Abbasid civil war; defeated by al-Ma\'mun\'s army, converted and paid tribute (815)', x_zh='乘阿拔斯内战入侵呼罗珊；为马蒙之军所败，改宗并纳贡（815年）')
R(TSH, 'R005124', 'Lagaturman', '拉迦突曼', '', 822, SHAH, cert='disputed', lst=('enwiki "Turk Shahis"; Britannica "Shāhi family"', '英文维基“突厥沙希”；《大英百科》“沙希家族”'), src='enwiki;' + BRIT_SH,
  x_en='probably son of Pati Dumi; imprisoned by his minister Kallar (c. 822); legacy start 815 removed', x_zh='或为帕提杜米之子；为其大臣卡拉尔所囚（约822年）；旧始年815年删去')

# --- Zunbils (enwiki "Zunbil dynasty"; Xin Tang shu ch. 221B "Xieyu")
LZ = ('enwiki "Zunbil dynasty"', '英文维基“樽比勒王朝”')
R(ZUN, 'R005198', 'Rutbil', '鲁特比尔', 680, 685, KING, ep='exact', lst=LZ, x_en='brother of the Kabul Shah; founded the kingdom (c. 680); killed attacking Sistan (685)', x_zh='喀布尔沙之兄；建国（约680年）；攻锡斯坦战死（685年）')
R(ZUN, None, 'Shiquer', '誓屈尔', 720, 738, KING, cert='probable', alt_en='Zigil', alt_zh='齐吉尔', lst=('enwiki "Zunbil dynasty"; Xin Tang shu ch. 221B', '英文维基“樽比勒王朝”；《新唐书》卷二百二十一下'), src='enwiki;' + XTS,
  x_en='invested by the Tang as Geluodazhi Xielifa (Iltäbär of the Khalaj, 720), "for a few years until 738"', x_zh='受唐册封为葛达罗支颉利发（720年），在位“数年至738年”')

# --- Türgesh khagans (enwiki "Türgesh" (List of Türgesh khagans); zhwiki "突骑施")
LG = ('enwiki "Türgesh" (List of Türgesh khagans); zhwiki "突骑施"', '英文维基“突骑施”（可汗列表）；中文维基“突骑施”')
R(TUR, 'R005370', 'Üç Elig', '乌质勒', 699, 706, KHAGAN, alt_en='Wuzhile', alt_zh='乌质勒可汗', lst=LG, src='enwiki;zhwiki', x_en='founder; Prince of Xihe under the Tang (706)', x_zh='建国者；唐封西河郡王（706年）')
R(TUR, 'R005371', 'Saqal', '娑葛', 706, 711, KHAGAN, ep='exact', lst=LG, src='enwiki;zhwiki', x_en='killed by Qapaghan at Bolchu (711; zhwiki 715)', x_zh='为默啜于博尔楚所杀（711年；中文维基作715年）')
R(TUR, 'R005372', 'Suluk', '苏禄', 716, 738, KHAGAN, lst=LG, src='enwiki;zhwiki', x_en='a Black Türgesh chor; Zhongshun Qaghan under the Tang (719); murdered by Kül-chor (738); zhwiki 715 for his elevation', x_zh='黑姓突骑施之啜；唐册忠顺可汗（719年）；为莫贺达干所弑（738年）；中文维基以其立于715年')
R(TUR, 'R005373', 'Kut Chor', '吐火仙骨啜', 738, 739, KHAGAN, sp='exact', ep='exact', lst=LG, src='enwiki;zhwiki', x_en='son of Suluk; captured at Suyab by Gai Jiayun (739)', x_zh='苏禄之子；739年为盖嘉运擒于碎叶')
R(TUR, 'R005374', 'Kül-chor', '莫贺达干', 739, 744, KHAGAN, lst=LG, src='enwiki;zhwiki', x_en='Baga Tarkhan, Kursul of the Arab sources; killed the Tang pretender Ashina Xin (742); executed by the Tang (744); the legacy Chinese name corrected', x_zh='阿拉伯史料之库尔苏勒；杀唐所遣阿史那昕（742年）；为唐所杀（744年）；旧中文名已改正')
R(TUR, 'R005375', 'El Etmish Kutluk Bilge', '伊里底蜜施骨咄禄毗伽', 744, 749, KHAGAN, lst=LG, src='enwiki;zhwiki', x_en='invested by the Tang', x_zh='受唐册立')
R(TUR, 'R005376', 'Yibo Kutluk Bilge Juzhi', '移拨骨咄禄毗伽俱知', 749, 751, KHAGAN, lst=LG, src='enwiki;zhwiki', x_en='captured by Gao Xianzhi (750)', x_zh='为高仙芝所擒（750年）')
R(TUR, 'R005377', 'Tengri Ermish', '登里伊罗蜜施', 753, 755, KHAGAN, lst=LG, src='enwiki;zhwiki')
R(TUR, 'R005378', 'Ata Boyla', '阿多裴罗', 755, 766, KHAGAN, lst=LG, src='enwiki;zhwiki', x_en='the infobox gives c. 750–766; the last khagan before the Karluk conquest', x_zh='信息框作约750—766年；葛逻禄征服前之末代可汗')

# --- Oghuz yabghus (enwiki "Oghuz Yabgu State" (Yabgus); the earlier names of the list are legendary)
LO = ('enwiki "Oghuz Yabgu State" (Yabgus) and "Shah Malik"', '英文维基“乌古斯叶护国”（叶护）与“沙·马利克”')
R(OGH, 'R005643', 'Ali', '阿里', 980, 998, YAB, cert='disputed', alt_en='Ali Khan', alt_zh='阿里汗', lst=LO, x_en='the risings against taxation and the Seljuk secession under his rule; dates from the list (c. 980–998; legacy 980–1000)', x_zh='在位时有反苛税起事与塞尔柱分离；年代据列表（约980—998年；旧作980—1000年）')
R(OGH, 'R005644', 'Shah Malik', '沙·马利克', 998, 1043, YAB, cert='probable', alt_en='Shahmalik', alt_zh='沙马力', lst=LO, src='enwiki;' + HUMI,
  x_en='defeated the Seljuks (1034), took Khwarazm (1041), driven out (1042), captured and executed by the Seljuks (1043); legacy start 1041 corrected to the list', x_zh='败塞尔柱（1034年），取花剌子模（1041年），被逐（1042年），为塞尔柱所擒杀（1043年）；旧始年1041年按列表改正')

# --- Kyrgyz khagans (enwiki "Kyrgyz Khaganate"; zhwiki "黠戛斯")
LK = ('enwiki "Kyrgyz Khaganate"; zhwiki "黠戛斯"', '英文维基“黠戛斯汗国”；中文维基“黠戛斯”')
R(KYR, 'R005233', 'Achu Khagan', '阿热可汗', 840, 847, KHAGAN, sp='exact', ep='exact', lst=LK, src='enwiki;zhwiki', x_en='khan from 795, khagan after his victory (840); Zong Yingxiong Wu Chengming Khagan (845, revoked); murdered (847)', x_zh='795年起为汗，840年胜后称可汗；845年受册宗英雄武诚明可汗（旋收回）；847年被杀')
R(KYR, 'R005234', 'Ingju Khagan', '英武诚明可汗', 847, 866, KHAGAN, sp='exact', lst=LK, src='enwiki;zhwiki', x_en='invested by Emperor Xuanzong (847) (the legacy Chinese name corrected)', x_zh='唐宣宗所册（847年）（旧中文名已改正）')

# --- Kingdom of Samarkand (enwiki "Ikhshids of Sogdia" (list); Xin Tang shu ch. 221B)
LI = ('enwiki "Ikhshids of Sogdia" (list of rulers); Xin Tang shu ch. 221B', '英文维基“粟特伊赫希德王朝”（君主列表）；《新唐书》卷二百二十一下')
R(SAM, None, 'Qumuzhi', '屈木支', 610, '', KING, sp='floruit', cert='disputed', lst=('Xin Tang shu ch. 221B "Kang"', '《新唐书》卷二百二十一下“康国”'), src=XTS, x_en='king in the Sui period, who married a Western Turkic princess and became a Turkic vassal', x_zh='隋时之王，娶西突厥女，遂臣突厥')
R(SAM, None, 'Shishpir', '沙瑟毕', 642, 655, IKH, lst=LI, src='enwiki;' + XTS, x_en='ruler of Kesh who took Samarkand (631–642) and founded the Ikhshid line', x_zh='史国之君，取撒马尔罕（631—642年），建伊赫希德王朝')
R(SAM, None, 'Varkhuman', '拂呼缦', 655, 675, IKH, lst=LI, src='enwiki;' + XTS, x_en='Governor of Kangju under the Tang (650–655); in the Afrasiab murals; the list gives 655–696, his coins c. 650–675', x_zh='唐康居都督（650—655年）；见于阿弗拉西阿卜壁画；列表作655—696年，其钱币约650—675年')
R(SAM, None, 'Urk Wartramuk', '乌尔克·瓦尔特拉穆克', 675, 696, IKH, lst=LI, x_en='known from coins', x_zh='见于钱币')
R(SAM, None, 'Tukaspadak', '笃娑钵提', 696, 698, IKH, lst=LI, src='enwiki;' + XTS, x_en='raised by the great chiefs (Wansui Tongtian, 696–697)', x_zh='万岁通天中大首领立之')
R(SAM, None, 'Mastich', '泥涅师师', 698, 700, IKH, alt_en='Mastich-Unash', alt_zh='马斯提奇-乌纳什', lst=LI, src='enwiki;' + XTS, x_en='son of Tukaspadak', x_zh='笃娑钵提之子')
R(SAM, None, 'Tarkhun', '突昏', 700, 710, IKH, lst=LI, src='enwiki;' + XTS, x_en='raised by the people; overthrown by Ghurak (710)', x_zh='国人所立；为乌勒伽所废（710年）')
R(SAM, None, 'Ghurak', '乌勒伽', 710, SM1, IKH, lst=LI, src='enwiki;' + XTS,
  x_en=('kept a precarious autonomy between the Umayyads and the Türgesh; asked the Tang for help (718); died 737/738' if A4 else 'made the treaty of 712 with Qutayba; his later reign (to 738) falls after the end (S178 D4 b)'),
  x_zh=('于倭马亚与突骑施之间维持脆弱自主；乞师于唐（718年）；卒于737/738年' if A4 else '712年与屈底波立约；其后之在位（至738年）在政权终止之后（S178 D4 b）'))
# Turgar (738–c. 755) ruled under the Umayyad governor's supervision after the end: named in the nominal end.

# --- Kingdom of Bukhara (enwiki "Bukhar Khudahs", "Khatun of Bukhara", "Tughshada"; Xin Tang shu ch. 221B)
LB = ('enwiki "Bukhar Khudahs"', '英文维基“布哈拉胡达王朝”')
R(BUK, None, 'Helingjia', '诃陵迦', 627, '', KING, sp='floruit', lst=('Xin Tang shu ch. 221B "An"', '《新唐书》卷二百二十一下“安国”'), src=XTS, x_en='sent famous horses to the Tang at the start of the Zhenguan era and claimed 22 generations of his house', x_zh='贞观初献名马，自言一姓相承二十二世')
R(BUK, None, 'Bidun', '比顿', '', 673, BKH, cert='disputed', alt_en='Bindu', alt_zh='宾杜', lst=('enwiki "Bukhar Khudahs", "Khatun of Bukhara"', '英文维基“布哈拉胡达王朝”“布哈拉可敦”'),
  x_en='the first ruler styled Bukhar Khudah; died before the Khatun\'s regency (before 674); the main article\'s "killed in 681 by Salm ibn Ziyad" conflicts with the Khatun\'s tribute of 674–676', x_zh='首位称布哈拉胡达者；卒于可敦摄政之前（674年前）；主条目“681年为萨勒姆·伊本·齐亚德所杀”与可敦674—676年纳贡不合')
R(BUK, None, 'Khatun of Bukhara', '布哈拉可敦', 673, 689, BKH, role='regent', cert='disputed', lst=('enwiki "Khatun of Bukhara"', '英文维基“布哈拉可敦”'),
  x_en='widow of Bidun, regent for Tughshada from before 674 until her death (689); paid tribute to the Umayyads (674–676)', x_zh='比顿之遗孀，自674年前至其卒（689年）为吐格沙达摄政；向倭马亚纳贡（674—676年）')
R(BUK, None, 'Tughshada', '吐格沙达', 673, 709, BKH, cert='disputed', lst=('enwiki "Tughshada", "Bukhar Khudahs"', '英文维基“吐格沙达”“布哈拉胡达王朝”'),
  x_en='an infant at his father\'s death (the article gives 681–739); restored by Qutayba in 709 as his nominee, which ends the polity; murdered by two dehqans (739)', x_zh='父卒时尚在襁褓（条目作681—739年）；709年为屈底波复立为其所立之君，本政权至此止；739年为两名德赫坎所杀')
R(BUK, None, 'Khunuk Khudah', '胡努克胡达', 706, 709, BKH, role='rival_claimant', cert='disputed', lst=LB, x_en='a Sogdian magnate who rallied the nobles and took the title in the civil war; executed by Qutayba', x_zh='粟特权贵，内战中聚贵族自称布哈拉胡达；为屈底波所杀')

# --- Kingdom of Chach (Xin Tang shu ch. 221B "Zhezhi"; Aramco World)
LC = ('Xin Tang shu ch. 221B "Shi (Zhezhi)"', '《新唐书》卷二百二十一下“石国（柘支）”')
R(CHA, None, 'Kan Tudun Shesheti', '瞰土屯摄舍提于屈昭穆', 658, '', KING, sp='floruit', lst=LC, src=XTS, x_en='made governor of the Area Command of Dayuan (Xianqing 3, 658)', x_zh='显庆三年（658年）授大宛都督')
R(CHA, None, 'Baghatur Tudun', '莫贺咄吐屯', 713, 740, KING, cert='disputed', lst=LC, src=XTS, x_en='made king of Shi early in the Kaiyuan era (c. 713) and Shunyi Wang (740)', x_zh='开元初封石国王（约713年），二十八年册顺义王（740年）')
R(CHA, None, 'Yina Tudun Qule', '伊捺吐屯屈勒', 741, '', KING, sp='floruit', lst=LC, src=XTS, x_en='asked the Tang to attack the Arabs (741)', x_zh='上言请讨大食（741年）')
R(CHA, None, 'Naju Chebishi', '那俱车鼻施', 742, 750, KING, cert='disputed', lst=('Xin Tang shu ch. 221B; enwiki "Gao Xianzhi"; Aramco World', '《新唐书》卷二百二十一下；英文维基“高仙芝”；《阿美科世界》'), src=XTS + ';' + ARAMCO,
  x_en='invested as Huaihua Wang (742); surrendered to Gao Xianzhi and was beheaded at Chang\'an (750)', x_zh='受封怀化王（742年）；降于高仙芝，斩于长安阙下（750年）')

# --- Kingdom of Ushrusana (enwiki "Principality of Ushrusana", "Kawus ibn Kharakhuruh")
LU = ('enwiki "Principality of Ushrusana"', '英文维基“乌什鲁萨那公国”')
R(USH, None, 'Kharabughra', '哈拉布格拉', 720, 738, AFS, cert='disputed', lst=LU, x_en='first of the Kavus line', x_zh='卡乌斯一系之首')
R(USH, None, 'Kharakhuruh', '哈拉胡鲁', 738, 800, AFS, cert='disputed', alt_en='Hanakhara', alt_zh='哈纳哈拉', lst=LU, x_en='the list\'s Hanahara (738–800), father of Kawus; the Tang record an East Cao king Sheahu in 752', x_zh='列表之哈纳哈拉（738—800年），卡乌斯之父；唐记752年有东曹王设阿忽')
R(USH, None, 'Kawus', '卡乌斯', 800, 822, AFS, ep='exact', alt_en='Kawus ibn Kharakhuruh', alt_zh='卡乌斯·伊本·哈拉胡鲁', lst=('enwiki "Kawus ibn Kharakhuruh"', '英文维基“卡乌斯·伊本·哈拉胡鲁”'),
  x_en='declared independence from the caliphate (813), won the civil war (c. 818), captured and taken to Baghdad (822)', x_zh='脱离哈里发自立（813年），胜于内战（约818年），822年被俘至巴格达')
# The first line (Chirdmish, Satachari I–III, Rakhanch I–III) is known from coins without individual dates: not stored.

# --- Kingdom of Khwarazm (enwiki "Afrighids" (names of rulers), "Ma'munids"; Xin Tang shu ch. 221B "Huoxun")
LW = ('enwiki "Afrighids" (Names of rulers)', '英文维基“阿夫里格王朝”（君主名录）')
if not A5:
    R(KHW, None, 'Afrig', '阿夫里格', 305, '', KWS, sp='floruit', cert='disputed', lst=LW, x_en='founder of the line in al-Biruni (accession 305); his fortress at Kath', x_zh='比鲁尼所载王系之祖（305年即位）；柯提有其堡垒')
    R(KHW, None, 'Biwarsar I', '比瓦尔萨尔一世', 360, '', KWS, sp='floruit', cert='disputed', lst=LW, x_en='"third quarter of the 4th century"', x_zh='“4世纪第三个二十五年”')
R(KHW, None, 'Arsamuh', '阿尔萨穆赫', 600, '', KWS, sp='floruit', cert='disputed', lst=LW, src='enwiki;' + IR_COIN, x_en='confirmed by coins; reigned in the time of the Prophet (around 600)', x_zh='有钱币佐证；当先知之世（约600年）')
R(KHW, None, 'Azkajwar II', '阿兹卡吉瓦尔二世', '', 712, KWS, ep='exact', cert='probable', lst=LW, x_en='killed in the civil war with his brother Khurrazad, in which Qutayba intervened (712)', x_zh='于与其弟胡拉扎德之内战中被杀，屈底波乘机介入（712年）')
R(KHW, None, 'Askajamuk II', '阿斯卡贾穆克二世', 712, '', KWS, sp='exact', cert='probable', lst=LW, x_en='restored by Qutayba (a prince of the house)', x_zh='为屈底波所复立（王族之人）')
R(KHW, None, 'Sawashfan', '稍施芬', 751, '', KWS, sp='floruit', lst=('enwiki "Afrighids"; Xin Tang shu ch. 221B "Huoxun"', '英文维基“阿夫里格王朝”；《新唐书》卷二百二十一下“火寻”'), src='enwiki;' + XTS, x_en='sent black salt to the Tang (Tianbao 10, 751); his silver coins survive', x_zh='天宝十载（751年）遣使献黑盐；有银币传世')
R(KHW, None, 'Azkajwar-Abdallah', '阿兹卡吉瓦尔-阿卜杜拉', 787, 825, KWS, cert='disputed', lst=LW, x_en='the first Muslim Khwarazmshah; "after 762/before 787 – 820s"', x_zh='首位穆斯林花剌子模沙；“762年后/787年前至820年代”')
R(KHW, None, 'Muhammad ibn Eraq', '穆罕默德·伊本·伊拉克', 921, '', KWS, sp='floruit', cert='probable', lst=('enwiki "Afrighids"; Ibn Fadlan\'s account (921–922)', '英文维基“阿夫里格王朝”；伊本·法德兰行记（921—922年）'), x_en='received the caliph\'s envoy Ibn Fadlan', x_zh='接待哈里发使者伊本·法德兰')
R(KHW, None, 'Abu Abdallah Muhammad', '阿布·阿卜杜拉·穆罕默德', 967, 995, KWS, ep='exact', lst=LW, x_en='the last Afrighid, deposed and killed by Ma\'mun I (995)', x_zh='末代阿夫里格沙，为马蒙一世所废杀（995年）')
LM = ('enwiki "Ma\'munids" (Ma\'munid shahs)', '英文维基“马蒙王朝”（花剌子模沙）')
R(KHW, None, 'Ma\'mun I', '马蒙一世', 995, 997, KWS, sp='exact', lst=LM, alt_en='Ma\'mun ibn Muhammad', alt_zh='马蒙·伊本·穆罕默德')
R(KHW, None, 'Abu al-Hasan Ali', '阿布·哈桑·阿里', 997, 1009, KWS, sp='exact', lst=LM, x_en='son of Ma\'mun I (1008/9)', x_zh='马蒙一世之子（1008/9年）')
R(KHW, None, 'Ma\'mun II', '马蒙二世', 1009, 1017, KWS, ep='exact', lst=LM, x_en='brother-in-law of Mahmud of Ghazni; murdered by his army (1017)', x_zh='加兹尼之马哈茂德之妹婿；为其军所弑（1017年）')
R(KHW, None, 'Abu\'l-Harith Muhammad', '阿布·哈里斯·穆罕默德', 1017, 1017, KWS, sp='exact', ep='exact', lst=LM, x_en='nephew of Ma\'mun II; deposed by Mahmud', x_zh='马蒙二世之侄；为马哈茂德所废')

# --- Kingdom of Farghana (Xin Tang shu ch. 221B "Ningyuan"; enwiki "Ferghana Kingdom")
LF = ('Xin Tang shu ch. 221B "Ningyuan"; enwiki "Ferghana Kingdom"', '《新唐书》卷二百二十一下“宁远”；英文维基“费尔干纳王国”')
R(FAR, None, 'Qibi', '契苾', '', 630, KING, cert='disputed', lst=LF, src=XTS, x_en='killed by the Western Turkic lord Kan Baghatur in the Zhenguan era (627–649)', x_zh='贞观中为西突厥瞰莫贺咄所杀')
R(FAR, None, 'Aliaocan', '阿了参', 658, '', KING, sp='floruit', lst=LF, src=XTS, x_en='nephew of Qibi, raised by the Turkic lord Ebozhi; made governor of Xiuxun (658)', x_zh='契苾兄子，突厥首领遏波之所立；授休循州刺史（658年）')
R(FAR, None, 'At-Tar', '阿塔尔', 720, 722, IKH, sp='floruit', ep='floruit', cert='disputed', alt_en='Alutar', alt_zh='阿卢塔尔', lst=('enwiki "Ferghana Kingdom"', '英文维基“费尔干纳王国”'), x_en='sheltered the Sogdian rebels and then betrayed them (720–722)', x_zh='先庇护粟特起事者，后出卖之（720—722年）')
R(FAR, None, 'Arslan Tarkhan', '阿悉烂达干', 739, 754, KING, sp='exact', ep='floruit', alt_en='Dou Zhongjie', alt_zh='窦忠节', lst=LF, src='enwiki;' + XTS,
  x_en='Arslan Dehqan; helped the Tang against the Türgesh (739), Fenghua Wang, married Princess Heyi and given the name Dou (744); sent his son to the Tang (754)', x_zh='阿尔斯兰·德赫坎；助唐平吐火仙（739年），封奉化王，尚和义公主并赐姓窦（744年）；遣子入唐（754年）')

# --- Kingdom of Kesh (D8 a; Xin Tang shu ch. 221B "Jieshuangna"; zhwiki "史国")
if A8:
    LE = ('Xin Tang shu ch. 221B "Shi (Jieshuangna)"; zhwiki "史国"', '《新唐书》卷二百二十一下“史（羯霜那）”；中文维基“史国”')
    R(KES, None, 'Dizhe', '狄遮', 610, '', KING, sp='floruit', lst=LE, src='zhwiki;' + XTS, x_en='first sent tribute to the Sui (Daye era, 605–616); a cadet of the Kang royal house', x_zh='大业中始通中国（605—616年）；康国王之庶')
    R(KES, None, 'Shishpir', '沙瑟毕', 642, '', KING, sp='floruit', lst=LE, src=XTS, x_en='sent gifts to the Tang (642); took Samarkand, where he founded the Ikhshid line', x_zh='献方物于唐（642年）；取撒马尔罕，建伊赫希德王朝')
    R(KES, None, 'Zhaowu Shiahe', '昭武失阿喝', 658, '', KING, sp='floruit', lst=LE, src=XTS, x_en='made prefect of Qusha (Xianqing era)', x_zh='显庆时授佉沙州刺史')
    R(KES, None, 'Hubiduo', '忽必多', 727, '', KING, sp='floruit', lst=LE, src=XTS, x_en='sent dancing girls and leopards to the Tang (727)', x_zh='献舞女、文豹（727年）')

# --- Nezak Huns (D6 a)
if A6:
    R(NEZ, None, 'Ghar-ilchi', '加尔-伊尔奇', 653, 665, KING, cert='probable', alt_en='Hexiezhi', alt_zh='曷撷支', lst=('enwiki "Nezak Huns"', '英文维基“奈扎克匈人”'),
      x_en='the crown prince recorded as acceding in 653; the twelfth king from Xinnie (658); probably the governor of Jibin invested in 661 and the king spared at the fall of Kabul (665)', x_zh='653年即位之太子；自馨孽以来第十二世（658年）；或即661年受封之罽宾都督及665年喀布尔陷落时获免之王')
# Xinnie (Khingal), the founder, is known only from the genealogy reported in 658: not stored.

LEFT = sorted(LEGACY - USED)
assert not LEFT, LEFT

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY7:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att_all(pid, attr, val, role, nen='', nzh='', cert='probable', src=W):
    """One row per span (V8: the first row primary; V10: rows split across gaps)."""
    for i, (s, e) in enumerate(spans_of(pid)):
        att(pid, attr, val, role, s, e, 'true' if i == 0 else 'false', nen, nzh, cert, src)
ABS, TRIB, FEUD = 'gov.mon.absolute', 'gov.confed.tribal', 'gov.mon.feudal'
TENG, ZOR, BUD, MAH, ISL, SUN = 'rel.tengrism', 'rel.zoroastrianism', 'rel.buddhism', 'rel.mahayana_buddhism', 'rel.islam', 'rel.sunni_islam'
# Western Turkic Khaganate
att_all(WTK, 'government_type', TRIB, '', 'A khaganate of ten tribes in two wings (Dulu and Nushibi) under Ashina khagans, with tuduns over the subject kingdoms', '阿史那可汗统十姓两厢（咄陆、弩失毕），于属国设吐屯')
att_all(WTK, 'capital', 'place.suyab', 'seat', 'Suyab in the Chu valley, the principal seat; Navekat the summer seat', '楚河谷之碎叶为主牙；新城（纳维卡特）为夏庭')
att_all(WTK, 'religion', TENG, 'official', 'The cult of Tengri; Buddhism and Manichaeism among the Sogdians of the court', '腾格里崇拜；宫廷粟特人中有佛教与摩尼教')
att_all(WTK, 'language', 'lang.sogdian', 'official', 'Sogdian of the coinage and the chancery', '钱币与文书所用粟特语')
att(WTK, 'language', 'lang.old_turkic', 'majority', 603, 657, 'false', 'Spoken by the ruling tribes', '统治诸部之口语', cert='disputed')
att_all(WTK, 'ethnic_group', 'eth.gokturks', 'ruling', 'The Ashina house and the ten tribes', '阿史那王族与十姓部落')
# Tokhara Yabghus
att_all(TOK, 'government_type', TRIB, '', 'Turkic yabghus over the Hephthalite and Bactrian principalities of Tokharistan', '突厥叶护统吐火罗斯坦之嚈哒与巴克特里亚诸公国')
att(TOK, 'capital', 'place.kunduz', 'seat', TS0, 726, nen='Kunduz (Huoh), the yabghu\'s seat', nzh='昆都士（活国），叶护驻地', ep='circa')
att(TOK, 'capital', 'place.bactra', 'secondary', TS0, 726, 'false', 'Balkh, the royal city in Hyecho (726)', '巴尔赫，慧超所记之王城（726年）', cert='disputed')
att_all(TOK, 'religion', BUD, 'official', 'Hinayana Buddhism of the king and nobles (Hyecho)', '国王与贵族奉小乘佛教（慧超）')
att_all(TOK, 'language', 'lang.bactrian', 'official', 'Bactrian of the coins and documents', '钱币与文书所用巴克特里亚语')
att_all(TOK, 'ethnic_group', 'eth.gokturks', 'ruling', 'The Ashina yabghus', '阿史那叶护')
# Turk Shahis
att_all(TSH, 'government_type', ABS, '', 'Kings (shahi) of Kabulistan and Gandhara, vassals of the Tokhara Yabghus', '喀布尔斯坦与犍陀罗之国王（沙希），为吐火罗叶护之藩属')
att(TSH, 'capital', 'place.kabul', 'seat', 665, 822, nen='Kabul, the summer capital (Kapisa before 665)', nzh='喀布尔，夏都（665年前为迦毕试）')
att(TSH, 'capital', 'place.udabhandapura', 'secondary', 665, 822, 'false', 'Udabhandapura, the winter capital in Gandhara (Wukong, 753)', '乌陀槃荼补罗，犍陀罗之冬都（悟空，753年）', cert='disputed')
att_all(TSH, 'religion', BUD, 'official', 'Buddhism of the kings (Hyecho; Fondukistan), with Hindu cults (the Gardez Ganesha)', '诸王奉佛教（慧超；丰杜基斯坦），兼有印度教崇拜（加德兹象头神）')
att_all(TSH, 'language', 'lang.bactrian', 'official', 'Bactrian coin legends, with Pahlavi and Brahmi', '巴克特里亚文钱币铭文，兼用巴列维文与婆罗米文')
att_all(TSH, 'ethnic_group', 'eth.khalaj', 'ruling', 'Geluodazhi (Khalaj) in the Tang investitures', '唐册封文书中之葛罗达支（哈拉吉）', cert='disputed')
# Zunbils
att_all(ZUN, 'government_type', ABS, '', 'Kings (zunbil, "Zun the justice-giver") of Zabulistan with Turkic troops', '扎布尔斯坦之国王（樽比勒，“司公义之樽”），拥突厥兵')
att(ZUN, 'capital', 'place.zamindawar', 'seat', 680, 870, nen='Zamindawar, the shrine of Zun; Ghazni the other seat', nzh='扎敏达瓦尔，樽神庙所在；加兹尼为另一治所')
att(ZUN, 'capital', 'place.ghazni', 'secondary', 680, 870, 'false', 'Ghazni (Hexina in the Tang histories)', '加兹尼（唐史鹤悉那城）', cert='disputed')
att_all(ZUN, 'religion', 'rel.zunism', 'official', 'The cult of Zun; Mahayana Buddhism also flourished (Hyecho)', '樽神崇拜；大乘佛教亦盛（慧超）')
att_all(ZUN, 'language', 'lang.bactrian', 'official', 'Bactrian, Pahlavi and Brahmi coin legends', '巴克特里亚文、巴列维文与婆罗米文钱币铭文', cert='disputed')
att_all(ZUN, 'ethnic_group', 'eth.khalaj', 'ruling', 'Khalaj (Geluodazhi) in the Tang investiture; of Hephthalite origin in other accounts', '唐册封称葛达罗支（哈拉吉）；他说出于嚈哒', cert='disputed')
# Türgesh
att_all(TUR, 'government_type', TRIB, '', 'A khaganate of the Yellow and Black Türgesh with twenty commanders of 7,000 men (Wuzhile)', '黄、黑两姓突骑施之汗国，乌质勒置二十都督，各统兵七千')
att_all(TUR, 'capital', 'place.suyab', 'seat', 'Suyab (the great ordo) and Talas', '碎叶（大牙）与怛逻斯')
att_all(TUR, 'religion', TENG, 'official', 'Tengri cult; Wuzhile led a Manichaean consortium (Zuev)', '腾格里崇拜；乌质勒领摩尼教团（祖耶夫）')
att_all(TUR, 'language', 'lang.old_turkic', 'official', 'Old Turkic; Sogdian coin legends', '古突厥语；粟特文钱币铭文')
att_all(TUR, 'ethnic_group', 'eth.turgesh', 'ruling')
# Oghuz Yabgu State
att(OGH, 'government_type', TRIB, '', 750, 1043, nen='An elected yabghu of the ruling clan with a council of the great chiefs, the subashi commanding the army', nzh='由统治氏族推选之叶护，辅以大首领会议，苏巴什统军')
att(OGH, 'capital', 'place.jankent', 'seat', 893, 1043, nen='Yangikent (al-Qarya al-Haditha) on the lower Syr Darya', nzh='锡尔河下游之养吉干（新村）')
att(OGH, 'religion', TENG, 'official', 750, 1003, nen='Tengri cult', nzh='腾格里崇拜')
att(OGH, 'religion', ISL, 'official', 1003, 1043, 'false', 'The yabghu converted to Islam (c. 1003)', '叶护改信伊斯兰教（约1003年）', cert='disputed')
att(OGH, 'language', 'lang.oghuz', 'official', 750, 1043, nen='Oghuz Turkic', nzh='乌古斯语')
att(OGH, 'ethnic_group', 'eth.oghuz_turk', 'ruling', 750, 1043, nen='The Oghuz tribes (no single people attested for the ruling clan)', nzh='乌古斯诸部（统治氏族所属民族不详）')
# Kyrgyz Khaganate
att(KYR, 'government_type', TRIB, '', 840, KY1, nen='A khagan (inal) over the Kyrgyz tribes, with ministers and commanders (Tang histories)', nzh='可汗（亦纳勒）统黠戛斯诸部，设宰相与将领（唐史）')
att(KYR, 'capital', 'place.kyrgyz_ordo', 'seat', 840, KY1, nen='The khagan\'s ordo in the Minusinsk basin (Uybat valley)', nzh='米努辛斯克盆地之可汗牙帐（乌伊巴特河谷）', cert='disputed')
att(KYR, 'religion', TENG, 'official', 840, KY1, nen='Tengri cult and shamans (gan); Manichaeism at court ("Khagan of Light")', nzh='腾格里崇拜与萨满（甘）；宫廷有摩尼教（“光明可汗”）')
att(KYR, 'language', 'lang.old_turkic', 'official', 840, KY1, nen='Old Turkic of the Yenisei inscriptions', nzh='叶尼塞碑铭之古突厥语')
att(KYR, 'ethnic_group', 'eth.yenisei_kyrgyz', 'ruling', 840, KY1)
# Kingdom of Samarkand
att(SAM, 'government_type', ABS, '', 605, SM1, nen='Kings (ikhshid) with great chiefs who could raise kings (696) and a council of nobles', nzh='诸王（伊赫希德）与可立王之大首领（696年）及贵族会议')
att(SAM, 'capital', 'place.samarkand', 'seat', 605, SM1, nen='Samarkand (Afrasiab); Ishtikhan was a seat of the later Ikhshids', nzh='撒马尔罕（阿弗拉西阿卜）；伊什提汗为后期伊赫希德之驻地')
att(SAM, 'religion', ZOR, 'official', 605, SM1, nen='Sogdian Zoroastrianism (fire temples, ossuaries); Buddhism, Manichaeism and Christianity among the people', nzh='粟特祆教（火庙、纳骨器）；民间兼有佛教、摩尼教与基督教')
att(SAM, 'language', 'lang.sogdian', 'official', 605, SM1, nen='Sogdian of the coins, the Afrasiab inscription and the Mount Mugh documents', nzh='钱币、阿弗拉西阿卜铭文与穆格山文书所用粟特语')
att(SAM, 'ethnic_group', 'eth.sogdian', 'ruling', 605, SM1)
# Kingdom of Bukhara
att(BUK, 'government_type', ABS, '', 627, 709, nen='Kings (Bukhar Khudah) with a court of landowning nobles and the chakar guard', nzh='诸王（布哈拉胡达）与地主贵族之朝廷及柘羯卫士')
att(BUK, 'capital', 'place.bukhara', 'seat', 627, 709, nen='Bukhara (Alanmi), the citadel and palace (Narshakhi)', nzh='布哈拉（阿滥谧城），内城与宫殿（纳尔沙希）')
att(BUK, 'religion', ZOR, 'official', 627, 709, nen='The rulers and most people were Zoroastrians; a Christian church is mentioned', nzh='君主与多数居民奉祆教；史载有基督教堂')
att(BUK, 'language', 'lang.sogdian', 'official', 627, 709)
att(BUK, 'ethnic_group', 'eth.sogdian', 'ruling', 627, 709)
# Kingdom of Chach
att(CHA, 'government_type', ABS, '', 658, 751, nen='Turkic tudun kings over the oasis, invested by the Tang', nzh='突厥吐屯诸王统其绿洲，受唐册封')
att(CHA, 'capital', 'place.tashkent', 'seat', 658, 751, nen='Zhezhe (Chach), the city of Tashkent', nzh='柘折城（赭时），即塔什干')
att(CHA, 'religion', ZOR, 'official', 658, 751, nen='Ancestor rites with the king\'s parents\' bones (Tongdian); Zoroastrian and Turkic cults', nzh='以王父母之骨行祭（《通典》）；祆教与突厥崇拜', cert='disputed')
att(CHA, 'language', 'lang.sogdian', 'official', 658, 751, nen='Sogdian legends with the tudun\'s name on the Chach coins', nzh='赭时钱币之粟特文铭文，书吐屯之名')
att(CHA, 'ethnic_group', 'eth.gokturks', 'ruling', 658, 751, nen='Turkic tudun house over a Sogdian population', nzh='突厥吐屯王族统粟特居民')
att(CHA, 'ethnic_group', 'eth.sogdian', 'majority', 658, 751, 'false', 'The Sogdian townspeople and farmers', '粟特市民与农人', cert='disputed')
# Kingdom of Ushrusana
att(USH, 'government_type', ABS, '', 600, 822, nen='Kings (afshin) over a little-urbanised land of mountain districts', nzh='诸王（阿夫辛）统少城市之山地诸区')
att(USH, 'capital', 'place.bunjikat', 'seat', 600, 822, nen='Bunjikat, the "city of Ushrusana"', nzh='彭吉肯特，即“乌什鲁萨那城”')
att(USH, 'religion', ZOR, 'official', 600, 822, nen='Zoroastrian and local cults (the afshin Khaydar was accused of Zoroastrianism)', nzh='祆教与地方崇拜（阿夫辛海达尔被控奉祆教）')
att(USH, 'language', 'lang.sogdian', 'official', 600, 822, nen='Sogdian writing (coins)', nzh='粟特文（钱币）')
att(USH, 'ethnic_group', 'eth.sogdian', 'ruling', 600, 822, nen='Sogdian-speaking; a Kidarite connection is suggested by the coins and the name Kydr', nzh='操粟特语；钱币与名字“Kydr”暗示与寄多罗有关', cert='disputed')
# Kingdom of Khwarazm
att(KHW, 'government_type', ABS, '', KW0, 1017, nen='Kings (Khwarazmshah) of an irrigated oasis kingdom with fortified estates', nzh='灌溉绿洲王国之国王（花剌子模沙），多设防庄园')
att(KHW, 'capital', 'place.kath', 'seat', KW0, 995, nen='Kath, with Afrig\'s fortress Fil', nzh='柯提，有阿夫里格之菲尔堡', ep='exact')
att(KHW, 'capital', 'place.gurganj', 'seat', 995, 1017, 'false', 'Gurganj, the Ma\'munid capital', '玉龙杰赤，马蒙王朝之都', sp='exact', ep='exact')
att(KHW, 'religion', ZOR, 'official', KW0, 800, nen='Chorasmian Zoroastrianism with ossuaries (al-Biruni)', nzh='花剌子模祆教，用纳骨器（比鲁尼）')
att(KHW, 'religion', SUN, 'official', 800, 1017, 'false', 'From the conversion of Azkajwar-Abdallah (early 9th century)', '自阿兹卡吉瓦尔-阿卜杜拉改宗（9世纪初）', cert='disputed')
att(KHW, 'language', 'lang.khwarezmian', 'official', KW0, 1017, nen='Khwarezmian in its Aramaic-derived script (coins, al-Biruni)', nzh='以源自阿拉米字母之文字书写之花剌子模语（钱币、比鲁尼）')
att(KHW, 'ethnic_group', 'eth.chorasmian', 'ruling', KW0, 1017)
# Kimek Khaganate
att(KIM, 'government_type', TRIB, '', 880, 1050, nen='A khagan over seven (later twelve) tribes with their own khans (Gardizi)', nzh='可汗统七部（后十二部），各部自有其汗（加尔迪齐）')
att(KIM, 'capital', 'place.imakia', 'seat', 880, 1050, nen='Imakia on the Irtysh (Hudud al-Alam); Khakan-Kimak the winter seat', nzh='额尔齐斯河之伊马基亚（《世界境域志》）；可汗-基马克为冬营', cert='disputed')
att(KIM, 'religion', TENG, 'official', 880, 1050, nen='Tengri cult; some Nestorian communities and, in the 11th century, Islam', nzh='腾格里崇拜；有聂斯托里派社群，11世纪传入伊斯兰教')
att(KIM, 'language', 'lang.old_turkic', 'official', 880, 1050, nen='Turkic (Kipchak) speech', nzh='突厥语（钦察语支）', cert='disputed')
att(KIM, 'ethnic_group', 'eth.kimek', 'ruling', 880, 1050, nen='The Yemek clan at the head; Tatar rulers in the 10th–11th centuries', nzh='叶麦克氏族为首；10—11世纪由鞑靼人统治', cert='disputed')
# Kingdom of Farghana
att(FAR, 'government_type', ABS, '', 437, 819, nen='Kings (ikhshid) of an unbroken house; a ritual combat of two parties on New Year\'s day (Xin Tang shu)', nzh='相承不绝之诸王（伊赫希德）；元日两朋斗戏以卜岁（《新唐书》）')
att(FAR, 'capital', 'place.guishan', 'seat', 437, 739, nen='Kasai (Kesai), the old capital', nzh='渴塞城，旧都', cert='disputed')
att(FAR, 'capital', 'place.akhsikath', 'seat', 739, 819, 'false', 'Akhsikath (Xijian in the Tang histories)', '阿赫西卡特（唐史西鞬城）', cert='disputed', sp='')
att(FAR, 'religion', ZOR, 'official', 437, 819, nen='Zoroastrian and local cults ("Majus" in the Arab conquest accounts)', nzh='祆教与地方崇拜（阿拉伯征服记载之“马吉”）', cert='disputed')
att(FAR, 'language', 'lang.sogdian', 'official', 437, 819, cert='disputed')
att(FAR, 'ethnic_group', 'eth.sogdian', 'ruling', 437, 739, nen='An Iranian house of Sogdian origin (enwiki)', nzh='粟特出身之伊朗王族（英文维基）', cert='disputed', ep='')
att(FAR, 'ethnic_group', 'eth.gokturks', 'ruling', 739, 819, 'false', 'Arslan Tarkhan\'s Turkic house', '阿悉烂达干之突厥王族', cert='disputed', sp='')
if A8:
    att(KES, 'government_type', ABS, '', 605, SM1, nen='Kings of the Zhaowu house, a cadet branch of Kang', nzh='昭武王族之君，康国之支庶')
    att(KES, 'capital', 'place.kesh', 'seat', 605, SM1, nen='Kesh (Qishi), the walled city built by Dizhe; first a town south of the Dumo river', nzh='狄遮所筑乞史城；初居独莫水南')
    att(KES, 'religion', ZOR, 'official', 605, SM1, nen='A god\'s shrine where a thousand sheep were sacrificed before war (Xin Tang shu)', nzh='城有神祠，用兵前祭以千羊（《新唐书》）', cert='disputed')
    att(KES, 'language', 'lang.sogdian', 'official', 605, SM1)
    att(KES, 'ethnic_group', 'eth.sogdian', 'ruling', 605, SM1)
if A6:
    att(NEZ, 'government_type', ABS, '', 484, 665, nen='Kings (Nezak shah) over eleven dependent principalities (Xuanzang)', nzh='诸王（奈扎克沙）统十一属国（玄奘）')
    att(NEZ, 'capital', 'place.ghazni', 'seat', 484, 515, nen='Ghazni, the first mint (ā type)', nzh='加兹尼，最初之铸币场（ā型）', cert='disputed', ep='')
    att(NEZ, 'capital', 'place.kapisa', 'seat', 515, 665, 'false', 'Kapisa (Kapisi near Bagram), the summer capital; Udabhandapura in winter', '迦毕试（巴格拉姆附近），夏都；冬居乌陀槃荼补罗', cert='disputed', sp='')
    att(NEZ, 'religion', BUD, 'official', 484, 665, nen='The king made a great Buddha image every year (Xuanzang); fire altars on the coins', nzh='国王每岁造大佛像（玄奘）；钱币有火坛')
    att(NEZ, 'language', 'lang.middle_persian', 'official', 484, 665, nen='Pahlavi coin legends ("King of Nezak")', nzh='巴列维文钱币铭文（“奈扎克王”）')
    att(NEZ, 'ethnic_group', 'eth.huna', 'ruling', 484, 665, nen='Traditionally the last of the Iranian Huns; an indigenous origin is also argued (Kuwayama)', nzh='传统视为伊朗匈人之末；亦有本地起源之说（桑山正进）', cert='disputed')
if A7:
    att(KAR, 'government_type', TRIB, '', 766, 840, nen='A yabghu over the three Karluk tribes', nzh='叶护统三姓葛逻禄')
    att(KAR, 'capital', 'place.suyab', 'seat', 766, 840, nen='Suyab, taken from the Türgesh (766)', nzh='碎叶，取自突骑施（766年）')
    att(KAR, 'religion', TENG, 'official', 766, 840, nen='Tengri cult; Nestorian, Manichaean and Buddhist communities in Zhetysu', nzh='腾格里崇拜；七河地区有聂斯托里派、摩尼教与佛教社群')
    att(KAR, 'language', 'lang.old_turkic', 'official', 766, 840, nen='Old Turkic; Sogdian coin legends', nzh='古突厥语；粟特文钱币铭文')
    att(KAR, 'ethnic_group', 'eth.karluk', 'ruling', 766, 840)

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
GIS = ('gis', CLIO, 'probable')
EST = ('estimate', W, 'disputed')
def MZ(a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    return (a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh)
def EZ(a, ay, p, py, nen, nzh):
    return MZ(a, ay, 'estimate', W, 'disputed', p, py, *EST, nen, nzh)
POPE = ('Population: estimate (order of magnitude).', '人口：估计（数量级）。')
MEAS = {
    WTK: [MZ(3862.26, 610, *GIS, 2.5, 610, *EST, 'Area: Cliopatria polygon "Western Göktürks" 602–625 (the steppe range, larger than effective rule). ' + POPE[0], '面积：Cliopatria“Western Göktürks”602—625年多边形（草原范围，大于实控）。' + POPE[1]),
          MZ(4205.98, 627, *GIS, 3.4, 627, *EST, 'Area: Cliopatria polygon 627–629, the peak under Tong Yabghu. ' + POPE[0], '面积：Cliopatria 627—629年多边形，统叶护时之极盛。' + POPE[1]),
          MZ(3855.24, 645, *GIS, 2.4, 645, *EST, 'Area: Cliopatria polygon 644–646 (1.30 million km² after 647). ' + POPE[0], '面积：Cliopatria 644—646年多边形（647年后130万平方公里）。' + POPE[1])],
    TOK: [EZ(300, 640, 2, 640, 'Area: estimate for Tokharistan north and south of the Oxus (no Cliopatria polygon). ' + POPE[0], '面积：阿姆河南北吐火罗斯坦之估计（Cliopatria无多边形）。' + POPE[1]),
          EZ(250, 690, 1.55, 690, 'Area: estimate after the Arab capture of Balkh, with the dependent principalities. ' + POPE[0], '面积：阿拉伯取巴尔赫后之估计，含所属诸公国。' + POPE[1]),
          EZ(60, 730, 0.42, 730, 'Area: estimate for Badakhshan and the remaining eastern principalities. ' + POPE[0], '面积：巴达赫尚及东部余地之估计。' + POPE[1])],
    TSH: [MZ(339.52, 700, *GIS, 2.6, 700, *EST, 'Area: Cliopatria polygon "Turk Shahis" 692–717 (Kabulistan, Zabulistan and Gandhara). ' + POPE[0], '面积：Cliopatria“Turk Shahis”692—717年多边形（喀布尔斯坦、扎布尔斯坦与犍陀罗）。' + POPE[1]),
          MZ(304.57, 760, *GIS, 2.4, 760, *EST, 'Area: Cliopatria polygon 718–849. ' + POPE[0], '面积：Cliopatria 718—849年多边形。' + POPE[1]),
          MZ(304.57, 818, *GIS, 2.2, 818, *EST, 'Area: Cliopatria polygon 718–849 (cities ceded in 815 not drawn). ' + POPE[0], '面积：Cliopatria 718—849年多边形（815年所割城市未绘出）。' + POPE[1])],
    ZUN: [EZ(120, 690, 1, 690, 'Area: estimate for Zabulistan and al-Rukhkhaj (Cliopatria draws no Zunbil polygon). ' + POPE[0], '面积：扎布尔斯坦与鲁赫哈吉之估计（Cliopatria无樽比勒多边形）。' + POPE[1]),
          EZ(150, 730, 1.3, 730, 'Area: estimate at the height, from Zamindawar to Ghazni and Gardez. ' + POPE[0], '面积：盛期之估计，自扎敏达瓦尔至加兹尼与加德兹。' + POPE[1]),
          EZ(125, 820, 1.1, 820, 'Area: estimate after the Abbasid campaigns. ' + POPE[0], '面积：阿拔斯征讨后之估计。' + POPE[1])],
    TUR: [MZ(4032.06, 705, *GIS, 1, 705, *EST, 'Area: Cliopatria polygon "Türgesh" 705–723 (the steppe range, much larger than effective rule). ' + POPE[0], '面积：Cliopatria“Türgesh”705—723年多边形（草原范围，远大于实控）。' + POPE[1]),
          MZ(4040.71, 730, *GIS, 1.2, 730, *EST, 'Area: Cliopatria polygon 724–740. ' + POPE[0], '面积：Cliopatria 724—740年多边形。' + POPE[1]),
          MZ(780.49, 750, *GIS, 0.8, 750, *EST, 'Area: Cliopatria polygon "Turks" of 750 (Zhetysu and the Chu valley; the Türgesh polygon of 741–749 keeps the steppe range). ' + POPE[0], '面积：Cliopatria“Turks”750年多边形（七河与楚河谷；741—749年突骑施多边形仍为草原范围）。' + POPE[1])],
    OGH: [MZ(450.02, 800, *GIS, 0.6, 800, *EST, 'Area: Cliopatria polygon "Oghuz Turks" 783–859. ' + POPE[0], '面积：Cliopatria“Oghuz Turks”783—859年多边形。' + POPE[1]),
          MZ(450.02, 950, *GIS, 0.8, 950, *EST, 'Area: Cliopatria polygon 875–969. ' + POPE[0], '面积：Cliopatria 875—969年多边形。' + POPE[1]),
          MZ(414.81, 1010, *GIS, 0.7, 1010, *EST, 'Area: Cliopatria polygon 990–1045. ' + POPE[0], '面积：Cliopatria 990—1045年多边形。' + POPE[1])],
    KYR: [MZ(211.97, 845, *GIS, 0.6, 845, *EST, 'Area: Cliopatria polygon "Yenisei Kyrgyz" 840–849 (the Yenisei core; the steppe hegemony not drawn). ' + POPE[0], '面积：Cliopatria“Yenisei Kyrgyz”840—849年多边形（叶尼塞核心；草原霸权未绘出）。' + POPE[1])]
         + ([MZ(424.1, 1000, *GIS, 0.5, 1000, *EST, 'Area: Cliopatria polygon 850–1205. ' + POPE[0], '面积：Cliopatria 850—1205年多边形。' + POPE[1])] if A3 else []),
    SAM: [EZ(45, 630, 0.8, 630, 'Area: estimate for the Samarkand oasis and the Zarafshan valley (no Cliopatria polygon for the Sogdian kingdoms). ' + POPE[0], '面积：撒马尔罕绿洲与泽拉夫尚河谷之估计（Cliopatria无粟特诸国多边形）。' + POPE[1]),
          EZ(50, 680, 0.9, 680, 'Area: estimate (Samarkand with its dependent towns; "thirty great cities", Xin Tang shu). ' + POPE[0], '面积：估计（撒马尔罕及所属城镇；“大城三十”，《新唐书》）。' + POPE[1])]
         + ([EZ(40, 725, 0.7, 725, 'Area: estimate after the Arab garrison and the loss of the western towns. ' + POPE[0], '面积：阿拉伯驻军及失西部城镇后之估计。' + POPE[1])] if A4 else []),
    BUK: [EZ(26, 650, 0.46, 650, 'Area: estimate for the Bukhara oasis ("forty great cities", Xin Tang shu). ' + POPE[0], '面积：布哈拉绿洲之估计（“大城四十”，《新唐书》）。' + POPE[1]),
          EZ(22, 690, 0.4, 690, 'Area: estimate (the oasis, divided in the civil war of 706–709). ' + POPE[0], '面积：估计（绿洲，706—709年内战中分裂）。' + POPE[1])],
    CHA: [EZ(30, 680, 0.36, 680, 'Area: estimate for the Chach oasis and its Talas outpost. ' + POPE[0], '面积：赭时绿洲及其怛逻斯戍地之估计。' + POPE[1]),
          EZ(32, 730, 0.4, 730, 'Area: estimate (the oasis "a thousand li round", Xin Tang shu). ' + POPE[0], '面积：估计（“圆千余里”，《新唐书》）。' + POPE[1])],
    USH: [EZ(28, 650, 0.25, 650, 'Area: estimate for Ushrusana between Samarkand and Khujand. ' + POPE[0], '面积：撒马尔罕与苦盏之间乌什鲁萨那之估计。' + POPE[1]),
          EZ(31, 780, 0.32, 780, 'Area: estimate. ' + POPE[0], '面积：估计。' + POPE[1])],
    KHW: ([EZ(45, 450, 0.4, 450, 'Area: estimate for the Khwarazm oasis. ' + POPE[0], '面积：花剌子模绿洲之估计。' + POPE[1])] if not A5 else [])
         + [EZ(50, 650, 0.52, 650, 'Area: estimate for the irrigated Khwarazm oasis on the lower Oxus (no Cliopatria polygon before the Khwarazmshahs of 1094). ' + POPE[0], '面积：阿姆河下游花剌子模灌溉绿洲之估计（1094年花剌子模沙之前Cliopatria无多边形）。' + POPE[1]),
            EZ(55, 900, 0.6, 900, 'Area: estimate. ' + POPE[0], '面积：估计。' + POPE[1]),
            EZ(70, 1010, 0.8, 1010, 'Area: estimate with Gurganj and the frontier posts of northern Khorasan. ' + POPE[0], '面积：含玉龙杰赤与呼罗珊北部边堡之估计。' + POPE[1])],
    KIM: [MZ(1431.75, 950, *GIS, 0.4, 950, *EST, 'Area: Cliopatria polygon "Kimek-Kipchak confederation" 896–969 (the steppe range). ' + POPE[0], '面积：Cliopatria“Kimek-Kipchak confederation”896—969年多边形（草原范围）。' + POPE[1])],
    FAR: [EZ(60, 500, 0.6, 500, 'Area: estimate for the Ferghana valley. ' + POPE[0], '面积：费尔干纳盆地之估计。' + POPE[1]),
          EZ(55, 690, 0.55, 690, 'Area: estimate (the valley divided between the king and the Turkic lords; "six great cities and a hundred small", Xin Tang shu). ' + POPE[0], '面积：估计（盆地分属国王与突厥首领；“大城六，小城百”，《新唐书》）。' + POPE[1]),
          EZ(58, 760, 0.6, 760, 'Area: estimate. ' + POPE[0], '面积：估计。' + POPE[1])]}
if A8:
    MEAS[KES] = [EZ(20, 630, 0.28, 630, 'Area: estimate for the Kashka Darya valley ("five hundred towns" in the Xin Tang shu is not taken literally). ' + POPE[0], '面积：卡什卡河谷之估计（《新唐书》“国有城五百”不按字面取）。' + POPE[1]),
                 EZ(18, 700, 0.25, 700, 'Area: estimate. ' + POPE[0], '面积：估计。' + POPE[1])]
if A6:
    MEAS[NEZ] = [EZ(140, 550, 1.5, 550, 'Area: estimate for Zabulistan and Kabulistan (Cliopatria draws no Nezak polygon). ' + POPE[0], '面积：扎布尔斯坦与喀布尔斯坦之估计（Cliopatria无奈扎克多边形）。' + POPE[1]),
                 EZ(180, 640, 2.2, 640, 'Area: estimate with the eleven dependent principalities of Xuanzang (Lampa, Nagarahara, Gandhara). ' + POPE[0], '面积：含玄奘所记十一属国（滥波、那揭罗曷、犍陀罗）之估计。' + POPE[1])]
if A7:
    MEAS[KAR] = [MZ(407.81, 800, *GIS, 0.5, 800, *EST, 'Area: Cliopatria polygon "Qarlugs" 793–839. ' + POPE[0], '面积：Cliopatria“Qarlugs”793—839年多边形。' + POPE[1])]
for pid in B2:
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

# ------------------------------------------------------------------ 8. events (§4a)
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
    if not any(p in B2 for p, _, _ in out):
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
 ev('Tong Yabghu\'s conquest of Tokharistan', '统叶护征服吐火罗斯坦', 'evt.invasion', 625, 625, [(WTK, 'party', ''), (TOK, 'party', 'start'), (NEZ, 'affected', 'phase'), (SAS, 'affected', '')],
    'Tong Yabghu crossed the Oxus, forced the Hephthalite principalities to submit as far as the Indus, replaced their rulers with Turks and installed his son Tardush Shad as yabghu at Kunduz; the kings of Kapisa took the bull crown of Turkic sovereignty.',
    '统叶护渡阿姆河，迫嚈哒诸公国臣服，直抵印度河，以突厥人代其统治者，立其子呾度设为叶护，驻昆都士；迦毕试诸王改戴象征突厥宗主之牛头冠。', src='enwiki;zhwiki', certainty='probable'),
 ev('Murder of Tong Yabghu Qaghan', '统叶护可汗被弑', 'evt.assassination', 628, 628, [(WTK, 'affected', 'phase')],
    'Tong Yabghu was murdered by his uncle Külüg Sibir with Dulu support, opening the wars of the Dulu and Nushibi wings.', '统叶护为其叔父莫贺咄所弑，得咄陆部支持，咄陆、弩失毕两厢之争由此而起。', src='enwiki;zhwiki', certainty='disputed'),
 ev('Western Turkic seizure of Farghana', '西突厥夺拔汗那', 'evt.invasion', 630, 630, [(FAR, 'affected', 'phase'), (WTK, 'party', '')],
    'In the Zhenguan era the Western Turkic lord Kan Baghatur killed King Qibi of Farghana and Ashina Shuni seized his capital; Shuni\'s son Ebozhi later raised Qibi\'s nephew Aliaocan as king (Xin Tang shu).',
    '贞观中西突厥瞰莫贺咄杀拔汗那王契苾，阿瑟那鼠匿夺其城；鼠匿之子遏波之后立契苾兄子阿了参为王（《新唐书》）。', src=XTS, certainty='disputed', **C),
 ev('Arab capture of Balkh', '阿拉伯人取巴尔赫', 'evt.invasion', 652, 653, [(TOK, 'affected', ''), (RASH, 'party', '')],
    'Abdallah ibn Amir\'s Arab armies overran Tokharistan and took Balkh.', '阿卜杜拉·伊本·阿米尔之阿拉伯军席卷吐火罗斯坦，取巴尔赫。', src='enwiki'),
 ev('Tang area commands in the Western Regions', '唐于西域置都督府', 'evt.reform', 658, 658, [(TANG, 'party', ''), (CHA, 'party', 'start'), (KES, 'party', 'phase'), (FAR, 'party', ''), (SAM, 'party', ''), (BUK, 'party', ''), (TOK, 'party', ''), (NEZ, 'party', '')],
    'After the conquest of the Western Turks the Tang made the kingdoms of Sogdia, Ferghana, Tokharistan and Kapisa area commands and prefectures under the Anxi Protectorate, investing their kings as governors (Xianqing 3): a nominal suzerainty (investiture, no loss of V1).',
    '灭西突厥后，唐于粟特、拔汗那、吐火罗与罽宾诸国置都督府与州，隶安西都护府，授其王为都督（显庆三年）：名义宗主权（册封，不失V1）。', src=XTS, certainty='probable'),
 ev('Arab capture of Kabul (665)', '阿拉伯人取喀布尔（665年）', 'evt.siege', 664, 665, [(NEZ, 'affected', 'end'), (TSH, 'affected', 'start'), (UMA, 'party', '')],
    'Abd al-Rahman ibn Samura took Kabul after a siege of months; the Nezak king was spared on converting, and Barha Tegin took the throne and drove the Arabs back.',
    '阿卜杜·拉赫曼·伊本·萨穆拉围喀布尔数月而取之；奈扎克王改宗得免，巴尔哈特勤即位并逐退阿拉伯人。', src='enwiki', **C),
 ev('Ubaydallah ibn Ziyad\'s raid on Bukhara', '欧拜杜拉·伊本·齐亚德进犯布哈拉', 'evt.invasion', 674, 674, [(BUK, 'affected', 'phase'), (UMA, 'party', '')],
    'The first Umayyad attack on Bukhara: the Khatun bought peace with a million dirhams and paid tribute in the next years.', '倭马亚首次进攻布哈拉：可敦以百万迪拉姆求和，其后数年纳贡。', src='enwiki', certainty='probable'),
 ev('Zunbil secession from Kabul', '樽比勒自喀布尔分立', 'evt.independence', 680, 683, [(ZUN, 'party', 'start'), (TSH, 'affected', '')],
    'Rutbil broke with his brother the Kabul Shah and founded his own kingdom in Zabulistan and al-Rukhkhaj (al-Tabari).', '鲁特比尔与其弟喀布尔沙决裂，于扎布尔斯坦与鲁赫哈吉自立为王（塔巴里）。', src='enwiki', **C),
 ev('Army of Destruction', '毁灭之军', 'evt.battle', 698, 698, [(ZUN, 'party', 'phase'), (UMA, 'party', '')],
    'Ubaydallah ibn Abi Bakra\'s Umayyad army, sent to destroy the Zunbil, was trapped in the mountains of Zabulistan and starved; its leader paid ransom and gave hostages.',
    '欧拜杜拉·伊本·阿比·巴克拉之倭马亚军奉命灭樽比勒，被困于扎布尔斯坦山中，饥困而败；其统帅纳赎金并交人质。', src='enwiki'),
 ev('Battle of Bukhara (709)', '布哈拉之战（709年）', 'evt.battle', 709, 709, [(BUK, 'affected', 'end'), (UMA, 'party', '')],
    'Qutayba ibn Muslim defeated the Sogdian–Turkic alliance, took Bukhara, garrisoned its citadel and restored Tughshada as his nominee.', '屈底波·伊本·穆斯林败粟特-突厥联军，取布哈拉，驻军内城，复立吐格沙达为其所立之君。', src='enwiki', wikidata='Q133809034'),
 ev('Qutayba\'s reconquest of Tokharistan', '屈底波复征吐火罗斯坦', 'evt.invasion', 709, 710, [(TOK, 'affected', 'phase'), (UMA, 'party', '')],
    'Qutayba suppressed the revolt of Nezak Tarkhan of Badghis, executed him and sent the yabghu who had supported him to Damascus as a hostage.', '屈底波平巴德吉斯之奈扎克·塔尔汗之乱，处死之，并遣支持他之叶护至大马士革为质。', src='enwiki'),
 ev('Ghurak\'s seizure of power', '乌勒伽夺位', 'evt.coup', 710, 710, [(SAM, 'party', 'phase')],
    'Ghurak overthrew King Tarkhun of Samarkand.', '乌勒伽废撒马尔罕王突昏。', src='enwiki'),
 ev('Qutayba\'s campaigns in Khwarazm and Samarkand', '屈底波征花剌子模与撒马尔罕', 'evt.invasion', 712, 712, [(KHW, 'affected', 'phase'), (SAM, 'affected', 'end'), (KES, 'affected', 'end'), (UMA, 'party', '')],
    'Qutayba intervened in the Khwarazmian civil war, devastated the country and restored the dynasty in Askajamuk II, then besieged Samarkand and imposed a treaty of tribute with an Arab garrison.',
    '屈底波介入花剌子模内战，残破其地，复立阿斯卡贾穆克二世，继围撒马尔罕，立约令纳贡并驻阿拉伯军。', src='enwiki'),
 ev('Revolt of Divashtich', '迪瓦什提奇起事', 'evt.revolt', 720, 722, [(FAR, 'party', ''), (SAM, 'party', ''), (UMA, 'party', '')],
    'Divashtich of Panjikent and Karzanj led the Sogdian revolt; the ikhshid of Farghana betrayed them to Sa\'id al-Harashi, who massacred the rebels at Khujand and crucified Divashtich.',
    '片治肯特之迪瓦什提奇与卡尔赞吉领粟特起事；拔汗那伊赫希德出卖之，萨义德·哈拉什于苦盏屠杀起事者，钉死迪瓦什提奇。', src='enwiki'),
 ev('Day of Thirst', '渴水日之战', 'evt.battle', 724, 724, [(TUR, 'party', ''), (FAR, 'party', ''), (UMA, 'party', '')],
    'Suluk\'s Türgesh routed the army of the governor Muslim ibn Sa\'id, which had invaded Farghana; few reached Samarkand.', '苏禄之突骑施大败入侵拔汗那之总督穆斯林·伊本·萨义德之军，生还撒马尔罕者寥寥。', src='enwiki', wikidata='Q5242954'),
 ev('Battle of the Defile', '隘路之战', 'evt.battle', 731, 731, [(TUR, 'party', ''), (SAM, 'party', ''), (FAR, 'party', ''), (UMA, 'party', '')],
    'The Türgesh and their Sogdian and Ferghanan allies were defeated by the Arabs in the Tashtakaracha pass, at enormous cost to the victors.', '突骑施与粟特、拔汗那盟军于塔什塔卡拉恰山口败于阿拉伯人，胜者亦伤亡惨重。', src='enwiki', wikidata='Q4872906'),
 ev('Battle of Kharistan', '哈里斯坦之战', 'evt.battle', 737, 737, [(TUR, 'party', ''), (SAM, 'party', ''), (USH, 'party', ''), (CHA, 'party', ''), (UMA, 'party', '')],
    'Suluk, with al-Harith ibn Surayj, Ghurak and men from Ushrusana, Chach and Khuttal, raided Jowzjan and was defeated by the governor Asad ibn Abdallah.', '苏禄偕哈里斯·伊本·苏莱吉、乌勒伽及东曹、石国、骨咄之兵掠朱兹詹，为总督阿萨德·伊本·阿卜杜拉所败。', src='enwiki', wikidata='Q18613312'),
 ev('Murder of Suluk', '苏禄被弑', 'evt.assassination', 738, 738, [(TUR, 'affected', 'phase')],
    'Suluk was murdered by his relative Kül-chor (Baga Tarkhan); the Yellow and Black Türgesh fell into civil war.', '苏禄为其族人莫贺达干所弑；黄、黑两姓突骑施陷于内战。', src='enwiki;zhwiki'),
 ev('Abdication of Tegin Shah', '特勤沙让位', 'evt.succession', 739, 739, [(TSH, 'party', 'phase')],
    'Tegin Shah asked the Tang to let his son Fromo Kesaro succeed him because of his age; the emperor conferred the title.', '特勤沙以年老请以其子拂菻罽娑嗣位，唐帝遣使册之。', src='enwiki;' + XTS),
 ev('Gao Xianzhi\'s capture of Chach', '高仙芝平石国', 'evt.invasion', 750, 750, [(CHA, 'affected', ''), (TANG, 'party', ''), (TUR, 'affected', '')],
    'Gao Xianzhi accused the king of Chach of lacking a vassal\'s manners, took his surrender, plundered the city and had the king beheaded at Chang\'an; the Türgesh khagan was also captured.',
    '高仙芝劾石国王无蕃臣礼，约降后掠其城，斩其王于长安阙下；并擒突骑施可汗。', src=XTS + ';' + ARAMCO),
 ev('Karluk conquest of Zhetysu', '葛逻禄取七河', 'evt.invasion', 766, 766, [(TUR, 'affected', 'end'), (KAR, 'party', 'start')],
    'The Karluks took Suyab and the Türgesh lands in Zhetysu, ending the Türgesh khaganate.', '葛逻禄取碎叶与七河之突骑施故地，突骑施汗国亡。', src='enwiki;zhwiki'),
 ev('Ma\'n ibn Za\'ida\'s campaign against the Zunbil', '马安·伊本·扎伊达讨樽比勒', 'evt.war', 769, 769, [(ZUN, 'affected', 'phase'), (ABB, 'party', '')],
    'The Abbasid governor of Sistan defeated the Zunbil near Ghazni, took 30,000 captives and restored the tribute unpaid since al-Hajjaj.', '阿拔斯锡斯坦总督于加兹尼附近败樽比勒，俘三万人，恢复自哈贾吉以来未纳之贡。', src='enwiki'),
 ev('Al-Ma\'mun\'s campaign against Kabul', '马蒙讨喀布尔', 'evt.invasion', 814, 815, [(TSH, 'affected', 'phase'), (ABB, 'party', '')],
    'After the Turk Shah Pati Dumi invaded Khorasan, al-Ma\'mun\'s army defeated him; he converted, paid tribute and sent his golden throne to Mecca.', '突厥沙帕提杜米入侵呼罗珊后，马蒙之军败之；其改宗、纳贡，并送金座至麦加。', src='enwiki'),
 ev('Samanid appointment to Farghana', '萨曼家族受封拔汗那', 'evt.annexation', 819, 819, [(FAR, 'affected', 'end'), (ABB, 'party', '')],
    'Ghassan ibn Abbad, governor of Khorasan, gave Farghana to Ahmad ibn Asad, son of Asad ibn Saman, ending the old dynasty.', '呼罗珊总督加桑·伊本·阿巴德以拔汗那授萨曼之子阿萨德之子艾哈迈德，旧王朝遂终。', src='enwiki'),
 ev('Abbasid conquest of Ushrusana', '阿拔斯征服乌什鲁萨那', 'evt.invasion', 822, 822, [(USH, 'affected', 'end'), (ABB, 'party', '')],
    'Ahmad ibn Abi Khalid al-Ahwal conquered Ushrusana and took the afshin Kawus to Baghdad, where he submitted and became a Muslim.', '艾哈迈德·伊本·阿比·哈立德·艾哈瓦尔征服乌什鲁萨那，执阿夫辛卡乌斯至巴格达，后者归顺并改信伊斯兰教。', src='enwiki'),
 ev('Bilge Kül Qadir takes the khagan\'s title', '毗伽阙卡迪尔称可汗', 'evt.reform', 840, 840, [(KAR, 'affected', 'end'), (KKH, 'party', 'start')],
    'After the fall of the Uyghur Khaganate the Karluk yabghu declared himself khagan, from which the Kara-Khanid khanate is counted.', '回鹘汗国亡后，葛逻禄叶护自称可汗，喀喇汗国自此起算。', src='enwiki', certainty='disputed'),
 ev('Saffarid conquest of Zabulistan', '萨法尔王朝征服扎布尔斯坦', 'evt.invasion', 864, 870, [(ZUN, 'affected', 'end'), (SAF, 'party', '')],
    'Ya\'qub ibn al-Layth killed the Zunbil in Rukhkhaj (864), marched again into Zamindawar (869) and took Zabulistan and Kabul (870).', '叶尔孤白·伊本·莱斯于鲁赫哈吉杀樽比勒（864年），复入扎敏达瓦尔（869年），取扎布尔斯坦与喀布尔（870年）。', src='enwiki;' + IR_SAF),
 ev('Oghuz and Khazar defeat of the Pechenegs', '乌古斯与可萨击破佩切涅格', 'evt.war', 893, 893, [(OGH, 'party', 'phase'), (KHAZ, 'party', '')],
    'The Oghuz, with the Khazars and Kimeks, drove the Pechenegs from the Syr Darya and the Aral steppe; the yabghu settled at Yangikent.', '乌古斯联可萨与基马克逐佩切涅格人出锡尔河与咸海草原；叶护定居养吉干。', src='enwiki', **C),
 ev('Khitan campaign to the west (924)', '契丹西征（924年）', 'evt.invasion', 924, 925, [(LIAO, 'party', ''), (KYR, 'affected', 'phase' if A3 else 'end')],
    'Abaoji advanced to the Orkhon and the western steppe; the Kyrgyz supremacy on the Mongolian plateau, never permanent, ended.', '阿保机进至鄂尔浑河与西部草原；黠戛斯在蒙古高原之霸权（本非持久）告终。', src='enwiki;zhwiki', certainty='disputed'),
 ev('Seljuk secession at Jand', '塞尔柱于毡的分离', 'evt.revolt', 985, 985, [(OGH, 'affected', 'phase')],
    'Seljuk, a commander of the yabghu, broke away with his followers to Jand on the Syr Darya and turned Muslim.', '叶护之将领塞尔柱率部众分离至锡尔河畔之毡的，改信伊斯兰教。', src='enwiki', **C),
 ev('Ma\'munid seizure of Khwarazm', '马蒙家族夺取花剌子模', 'evt.coup', 995, 995, [(KHW, 'party', 'phase'), (SAMN, 'affected', '')],
    'Ma\'mun ibn Muhammad, amir of Gurganj, deposed and killed the Afrighid Abu Abdallah Muhammad and took the title of Khwarazmshah.', '玉龙杰赤埃米尔马蒙·伊本·穆罕默德废杀阿夫里格王阿布·阿卜杜拉·穆罕默德，自取花剌子模沙之号。', src='enwiki'),
 ev('Ghaznavid conquest of Khwarazm', '加兹尼征服花剌子模', 'evt.invasion', 1017, 1017, [(KHW, 'affected', 'end'), (GHZ, 'party', '')],
    'After the murder of Ma\'mun II, Mahmud of Ghazni defeated the Khwarazmians at Hazarasp, sacked Gurganj and annexed the country.', '马蒙二世被弑后，加兹尼之马哈茂德于哈扎拉斯普败花剌子模军，掠玉龙杰赤，并其国。', src='enwiki', wikidata='Q134961254'),
 ev('Shah Malik\'s war for Khwarazm', '沙·马利克争夺花剌子模', 'evt.war', 1041, 1043, [(OGH, 'party', 'end'), (SEL, 'party', ''), (GHZ, 'affected', '')],
    'The yabghu Shah Malik, invested by the Ghaznavid Mas\'ud, took Khwarazm (1041), was driven out by Tughril and Chaghri (1042), and was captured and executed by the Seljuks (1043).',
    '叶护沙·马利克受加兹尼之马苏德所封，取花剌子模（1041年），为图格里勒与查格里所逐（1042年），为塞尔柱所擒杀（1043年）。', src='enwiki;' + HUMI),
 ev('Kyrgyz submission to Jochi', '黠戛斯降于术赤', 'evt.annexation', 1207, 1207, [(KYR, 'affected', 'end'), (MONG, 'party', '')],
    'Jochi\'s campaign against the forest peoples brought the submission of the Kyrgyz of the Yenisei to Genghis Khan.', '术赤征林中百姓，叶尼塞之黠戛斯降于成吉思汗。', src='enwiki;zhwiki', certainty='probable'),
]
EVS = [x for x in EVS if x]
lk('E00362', [(WTK, 'affected', 'end'), (TOK, 'affected', 'phase')])
lk('E00342', [])
lk('E00389', [(TUR, 'affected', 'end' if A2 else '')])
lk('E00367', [(CHA, 'party', 'end'), (FAR, 'party', '')])
lk('E00369', [(TOK, 'party', ''), (FAR, 'party', '')])
lk('E00415', [(KYR, 'party', 'start')])
lk('E01784', [(TSH, 'affected', 'end')])
lk('E01785', [(ZUN, 'affected', '')])

# ------------------------------------------------------------------ 9. records (exclusions.csv)
REC = [
    dict(name_en='Principalities of Tokharistan (Khuttal, Chaghaniyan, Guzgan, Bamiyan, Badakhshan, Shughnan, Wakhan, Termez, Kumedh and the others of the 27)',
         name_zh='吐火罗诸国（骨咄、石汗那、胡实健、梵衍那、巴达赫尚、识匿、护密、怛满、俱密等二十七国）', start=600, end=750, outcome='filter', related_polity_id=TOK, source='enwiki;' + XTS,
         reason_en='Xuanzang\'s 27 states of Tokharistan, "as a whole dependent on the Turks", under the Tokhara Yabghu (P00270): R1 a (standards v1.50) applies F1 across Sogdia and Tokharistan and none is on the Tang lists of kingdoms or held others as dependants for about 25 years (F3). Khuttal\'s and Chaghaniyan\'s rulers are named in the Tang histories (S176 C023; S178)',
         reason_zh='玄奘所记吐火罗二十七国，“总役属突厥”，属吐火罗叶护（P00270）：R1 a（标准v1.50）对粟特与吐火罗适用F1，诸国皆不在唐代王国名录，亦无持有属国约25年者（F3）。骨咄与石汗那之君见于唐史（S176 C023；S178）'),
    dict(name_en='Kingdom of Rob', name_zh='罗布王国', start=600, end=790, outcome='filter', related_polity_id=TOK, source='enwiki',
         reason_en='A small kingdom of southern Bactria (Rui, Samangan) known from dated Bactrian documents: one of the principalities of the 27 under the yabghu (R1 a, F1; S176 C024; S178)',
         reason_zh='南巴克特里亚之小国（鲁伊、萨曼甘），见于有纪年之巴克特里亚文书：属叶护之二十七国之一（R1 a，F1；S176 C024；S178）'),
    dict(name_en='Panjikent (Divashtich)', name_zh='片治肯特（迪瓦什提奇）', start=700, end=722, outcome='filter', related_polity_id=SAM, source='enwiki',
         reason_en='The lord of Panjikent who claimed the Sogdian kingship (Mount Mugh documents) and was crucified in 722: not on the Tang list, under Samarkand (R1 a, F3; S176 C022; S178)',
         reason_zh='片治肯特领主，自称粟特王（穆格山文书），722年被钉死：不在唐代名录，属撒马尔罕（R1 a，F3；S176 C022；S178）'),
    dict(name_en='Minor Sogdian kingdoms: Maymurgh (Mi), Kushaniyah (He), West and Middle Cao, Wudi' + ('' if A8 else ', Kesh (Shi)'),
         name_zh='粟特小国：米国、何国、西曹、中曹、戊地' + ('' if A8 else '、史国'), start=600, end=750, outcome='i4', related_polity_id=SAM, source=XTS,
         reason_en='On the Tang list, but each has at most one king named in a dated record before the Arab conquest (Mi: Zhaowu Kaizhuo, 658; He: Zhaowu Podadi, 650s; West Cao: Geluopuluo, 742; Middle Cao and Wudi: none), below the S128 test for kingdoms known from foreign records; Mi and West Cao were given sons of Ghurak as kings in the 730s (V1)'
                   + ('' if A8 else '. Kesh (four named kings) is recorded here under S178 D8 b') + ' (S176 C021; S178)',
         reason_zh='在唐代名录中，然阿拉伯征服前各国至多一王见于有年代之记载（米：昭武开拙，658年；何：昭武婆达地，650年代；西曹：哥逻仆罗，742年；中曹与戊地：无），未达S128对仅见于外国记载之王国之检验；730年代米与西曹以乌勒伽之子为王（V1）'
                   + ('' if A8 else '。史国（四王有名）依S178 D8 b记于此') + '（S176 C021；S178）'),
    dict(name_en='Kurykans', name_zh='骨利干', start=630, end=840, outcome='i4', related_polity_id='', source='zhwiki;enwiki',
         reason_en='A Tiele union of three clans by Lake Baikal that sent horses to Taizong and is named in the Orkhon inscriptions ("three Kurykans"); no ruler is named in the Tang records and they were subjects of the Eastern Turks, the Xueyantuo and the Uyghurs (S176 C030; S178)',
         reason_zh='贝加尔湖畔三姓铁勒联盟，曾向唐太宗贡马，见于鄂尔浑碑铭（“三姓骨利干”）；唐代记载无君长之名，先后臣属东突厥、薛延陀与回鹘（S176 C030；S178）')]
if not A6:
    REC.append(dict(name_en='Nezak Huns (Kingdom of Kapisa)', name_zh='奈扎克匈人（迦毕试国）', start=484, end=665, outcome='defer', related_polity_id=TSH, source='enwiki;' + VONDR,
                    reason_en='The Nezak shahs are known from coins and thirteen Tang embassies, but only one king (Ghar-ilchi, 653–665) is named by date; deferred (S178 D6 b)',
                    reason_zh='奈扎克沙见于钱币与十三次遣唐使，然仅一王（曷撷支，653—665年）有年代可考；暂缓（S178 D6 b）'))
if not A7:
    REC.append(dict(name_en='Karluk Yabghu', name_zh='葛逻禄叶护国', start=766, end=840, outcome='defer', related_polity_id=KKH, source='enwiki;zhwiki',
                    reason_en='The Karluk yabghus at Suyab (766–840) are deferred to B3, to be settled with the Kara-Khanid start (a polity of its own or the khanate\'s earlier span under the title-change rule v1.19) (S178 D7 b)',
                    reason_zh='碎叶之葛逻禄叶护（766—840年）暂缓至B3，与喀喇汗国之始年一并决定（独立政权或依v1.19称号变更规则作汗国之前段）（S178 D7 b）'))
for r in REC:
    d.add_exclusion(region_id=CA, start_precision='circa', end_precision='circa', **{k: v for k, v in r.items()})

# ------------------------------------------------------------------ 10. administrations (W10)
d.add_administration(name_en='Western Turkic lands under the Tang protectorates', name_zh='唐都护府治下之西突厥故地', type='protectorate', start=657, end=699,
                     admin_polity_ids=TANG, native_polity_id=WTK, present_day_codes='KGZ;KAZ', certainty='probable', source='enwiki;zhwiki',
                     note_en='The ten tribes divided under the Tang-appointed Ashina khagans of the Kunling and Mengchi protectorates (Ashina Mishe, Ashina Buzhen and their sons), with Suyab one of the Four Garrisons of Anxi (679–719), until the Türgesh khaganate (699); the Wu Zhou interregnum (690–705) is part of the same administration (S178).',
                     note_zh='十姓分属唐所立昆陵、濛池都护府之阿史那可汗（阿史那弥射、阿史那步真及其子），碎叶为安西四镇之一（679—719年），至突骑施汗国建立（699年）止；武周（690—705年）期间属同一治理（S178）。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(WTK, 'Western Göktürks', 'same', 'Q205466', 'Snapshots 587–660 (3.12–4.21 million km²); the data has 603–657 (date_check: Cliopatria counts from 587)', '快照587—660年（312万至421万平方公里）；本数据作603—657年（date_check：Cliopatria自587年起）')
CW(TSH, 'Turk Shahis', 'same', 'Q654380', 'Snapshots 561–874 (133–340 thousand km²), including the Nezak and Hindu Shahi years; the data has c. 665–822 (date_check)', '快照561—874年（13.3万至34万平方公里），含奈扎克与印度沙希时期；本数据作约665—822年（date_check）')
CW(TUR, 'Türgesh', 'same', 'Q1277895', 'Snapshots 692–749 (2.68–4.04 million km², the steppe range); the data has 699–766 (date_check), the crosswalk carried from G01 (S86) settled', '快照692—749年（268万至404万平方公里，草原范围）；本数据作699—766年（date_check），G01（S86）所遗之对照于此确定')
CW(TUR, 'Turks', 'part', 'Q2118293', 'Snapshots 666–756 (161–968 thousand km²): the Western Turkic tribes under the Tang appointees (666–698, recorded as an administration) and the Türgesh (S176 C035); its Wikidata item is that of the Oghuz Turks', '快照666—756年（16.1万至96.8万平方公里）：唐所立可汗下之西突厥诸部（666—698年，记为治理区）与突骑施（S176 C035）；其维基数据项为乌古斯突厥')
CW(OGH, 'Oghuz Turks', 'same', 'Q2118293', 'Snapshots 750–1055 (415–467 thousand km²); the data ends c. 1043 (date_check); Cliopatria\'s Wikidata item (Q2118293) is the people, not the state', '快照750—1055年（41.5万至46.7万平方公里）；本数据终于约1043年（date_check）；Cliopatria所标维基数据项（Q2118293）为民族而非国家')
CW(KYR, 'Yenisei Kyrgyz', 'same', 'Q83142', f'Snapshots 555–1219 (167–424 thousand km²), including the subject years before 840; the data has 840–{KY1} (date_check); Cliopatria\'s Wikidata item is the people', f'快照555—1219年（16.7万至42.4万平方公里），含840年前之臣属时期；本数据作840—{KY1}年（date_check）；Cliopatria所标维基数据项为民族')
CW(KIM, 'Kimek-Kipchak confederation', 'same', 'Q2477776', 'Snapshots 750–1235 (1.42–3.02 million km²), with the Kipchak years after 1050 (X0550); the data has c. 880–1050 (date_check)', '快照750—1235年（142万至302万平方公里），含1050年后之钦察时期（X0550）；本数据作约880—1050年（date_check）')
if A7:
    CW(KAR, 'Qarlugs', 'same', 'Q2330335', 'Snapshots 793–849 (408 thousand km²); the data has 766–840 (date_check: after 840 the Kara-Khanids, P00336)', '快照793—849年（40.8万平方公里）；本数据作766—840年（date_check：840年后为喀喇汗国，P00336）')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #12 Rouran Khaganate (steppe, low),
#     #6 Western Qin (typical small state), #9 Achaemenid Empire (for the Sogdian and Khwarazmian oases); no S grade proposed
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
ORD = le('C', 'ordinary for the region and time.', '本地区当时一般水平。')
STD = le('C', 'standard technology of the time.', '当时通行技术。')
NOMAD_T = g('C', 'Mounted archery and felt-tent pastoralism of the steppe.', '草原骑射与毡帐游牧。')
NOMAD_S = le('C', 'pastoral society; no welfare measures recorded.', '游牧社会；无民生措施之记载。')
OASIS_T = g('C', 'Canal irrigation, fortified estates and Sasanian-style minting.', '渠道灌溉、设防庄园与萨珊式铸币。')
SOGD_E = g('B', 'Sogdian caravan trade across the Silk Road; own coinage.', '粟特商队往来丝路；自铸钱币。')
RT = {}
RT[WTK] = [CC(g('B', 'Tribute of the Sogdian and Tarim oases; Silk Road trade through Sogdian agents.', '粟特与塔里木诸绿洲之贡赋；经粟特商人经营丝路贸易。'),
              g('B', 'Reconquered Tashkent and raided Persia to Ray and Isfahan.', '复取塔什干，侵波斯至雷伊与伊斯法罕。'), le('C', 'Turkic and Sogdian court culture.', '突厥与粟特之宫廷文化。'), NOMAD_T,
              g('C', 'Ten tribes in two wings; tuduns over subject kingdoms.', '十姓两厢；于属国设吐屯。'), NOMAD_S),
           CC(g('B', 'Control of the central Silk Road from the Tarim to the Caspian.', '控制自塔里木至里海之丝路中段。'),
              g('A', 'Conquered Tokharistan to the Indus; with Heraclius stormed Derbent and Tiflis.', '征服吐火罗斯坦至印度河；随希拉克略攻克杰尔宾特与第比利斯。'),
              g('C', 'Xuanzang received at Suyab; Sogdian scribes at court.', '玄奘于碎叶受接待；宫廷有粟特书吏。'), NOMAD_T,
              g('B', 'Tuduns and shads over the oases; the khagan\'s court at Suyab.', '诸绿洲设吐屯与设；可汗牙帐碎叶。'), NOMAD_S),
           CC(g('C', 'Trade disrupted by civil war and Tang conquests.', '内战与唐之征服扰乱贸易。'), g('C', 'Rival khagans; lost the Tarim allies to the Tang.', '可汗并立；塔里木盟国失于唐。'), ORD, NOMAD_T,
              g('D', 'Dulu and Nushibi wings with rival khagans.', '咄陆、弩失毕两厢各立可汗。'), NOMAD_S)]
RT[TOK] = [CC(g('B', 'Bactrian towns and mints at Khusp, Herat and Shuburgan.', '巴克特里亚诸城与胡斯普、赫拉特、舒布尔甘铸币场。'), g('B', 'Overlords of the Hephthalite principalities to the Hindu Kush.', '为至兴都库什之嚈哒诸公国之宗主。'),
              g('B', 'Buddhist revival: Ajina Tepe, Kalai Kafirnigan, Bamiyan murals.', '佛教复兴：阿吉纳丘、卡菲尔尼甘堡、巴米扬壁画。'), STD,
              g('C', 'Yabghu over local kings and Turkic governors.', '叶护统地方诸王与突厥总督。'), ORD),
           CC(g('C', 'Tribute from the principalities; trade with the Tang.', '诸公国之贡赋；与唐通商。'), g('C', 'Backed revolts against the Arabs (689–710).', '支持抗阿拉伯之起事（689—710年）。'),
              g('B', 'Buddhist art under Turkic patronage; the Balkh missionaries of the Nestorian stele.', '突厥资助之佛教艺术；景教碑所记巴尔赫传教士。'), STD,
              g('C', '"212 kingdoms, governors and prefects" under the yabghu.', '叶护下辖“二百一十二国王、都督、刺史”。'), ORD),
           CC(le('C', 'reduced to Badakhshan.', '退守巴达赫尚。'), g('D', 'Lost Balkh; a yabghu taken hostage to Damascus.', '失巴尔赫；一叶护被质于大马士革。'), ORD, STD,
              g('C', 'Nominal overlordship of the principalities.', '对诸公国之名义宗主权。'), ORD)]
RT[TSH] = [CC(g('C', 'High-silver coinage on the Nezak model.', '仿奈扎克式之高成色银币。'), g('B', 'Drove the Arabs back to Arachosia; held Kabul in 683.', '逐阿拉伯人退至阿拉霍西亚；683年守住喀布尔。'),
              g('B', 'Fondukistan and Tapa Sardar Buddhist art; the Khair Khaneh Surya.', '丰杜基斯坦与塔帕萨尔达尔佛教艺术；海尔哈内之苏利耶像。'), STD,
              g('C', 'Kings over Kabulistan and Gandhara, vassals of the yabghus.', '诸王统喀布尔斯坦与犍陀罗，为叶护之藩属。'), ORD),
           CC(g('C', 'Trilingual coinage; Arab coins overstruck.', '三语钱币；于阿拉伯钱币上加铸。'), g('B', 'Fromo Kesaro defeated the Arabs and laid a tax on them.', '拂菻罽娑败阿拉伯人并令其纳税。'),
              g('B', 'Buddhist and Hindu art (the Gardez Ganesha).', '佛教与印度教艺术（加德兹象头神）。'), STD, g('C', 'Royal succession with Tang investiture.', '王位相承，受唐册封。'), ORD),
           CC(g('C', 'Tribute of 1.5 million dirhams and 2,000 slaves.', '岁贡一百五十万迪拉姆与奴隶二千。'), g('D', 'Defeated by al-Ma\'mun\'s army; cities ceded.', '为马蒙之军所败；割让城市。'), ORD, STD,
              g('C', 'King converted under Abbasid pressure.', '国王迫于阿拔斯而改宗。'), ORD)]
RT[ZUN] = [CC(le('C', 'coinage on Sasanian models.', '仿萨珊式钱币。'), g('B', 'Killed Yazid ibn Ziyad and captured his brother (681).', '杀叶齐德·伊本·齐亚德并俘其弟（681年）。'),
              g('C', 'The cult and shrine of Zun at Zamindawar.', '扎敏达瓦尔之樽神崇拜与神庙。'), STD, g('C', 'King with Turkic troops.', '国王拥突厥兵。'), ORD),
           CC(g('C', 'Tribute exacted from Arab commanders.', '向阿拉伯将领索取赎金。'), g('B', 'Destroyed the "Army of Destruction" (698) and al-Asfah\'s army (728).', '歼“毁灭之军”（698年）与阿斯法赫之军（728年）。'),
              g('B', 'Tapa Sardar\'s Sino-Indian Buddhist art; Hyecho\'s Mahayana monasteries.', '塔帕萨尔达尔之汉印佛教艺术；慧超所见大乘寺院。'), STD,
              g('C', 'Kings invested by the Tang; lords such as Alkhis of Ghazni.', '诸王受唐册封；有加兹尼之阿尔基斯等领主。'), ORD),
           CC(le('C', 'irregular tribute to the Abbasids.', '不时向阿拔斯纳贡。'), g('C', 'Defeated by Ma\'n ibn Za\'ida; held out until the Saffarids.', '为马安·伊本·扎伊达所败；坚持至萨法尔王朝。'), ORD, STD, ORD, ORD)]
TUR1 = CC(le('C', 'pastoral economy with Sogdian towns.', '游牧经济兼粟特城镇。'), g('B', 'Took Suyab (703); defeated the Tang near Kucha (709).', '取碎叶（703年）；于龟兹附近败唐军（709年）。'), ORD, NOMAD_T,
          g('C', 'Twenty commanders of 7,000 men each.', '置二十都督，各统兵七千。'), NOMAD_S)
RT[TUR] = [TUR1,
           CC(g('C', 'Raids and tribute in Sogdia; Türgesh coinage.', '于粟特劫掠取贡；突骑施钱币。'), g('A', 'Repeatedly defeated the Umayyads (724, 728) and drove them from most of Transoxiana.', '屡败倭马亚（724、728年），将其逐出河中大部。'),
              le('C', 'married Tang, Turkic and Tibetan princesses.', '娶唐、突厥与吐蕃公主。'), NOMAD_T, g('C', 'Suluk\'s personal authority over the tribes.', '苏禄统驭诸部之个人权威。'), NOMAD_S),
           CC(le('C', 'pastoral economy.', '游牧经济。'), g('D', 'Civil war; khagans captured by the Tang.', '内战；可汗为唐所擒。'), ORD, NOMAD_T, g('D', 'Yellow and Black factions with rival khagans.', '黄、黑两姓各立可汗。'), NOMAD_S)]
RT[OGH] = [CC(le('C', 'pastoral economy.', '游牧经济。'), g('C', 'Wars with the Karluks, Kimeks and Toquz Oghuz.', '与葛逻禄、基马克及九姓乌古斯交战。'), ORD, NOMAD_T, le('C', 'a yabghu over loosely organised tribes.', '叶护统松散诸部。'), NOMAD_S),
           CC(g('C', 'Towns on the Syr Darya (Yangikent, Jand) on the caravan route to the Volga.', '锡尔河诸城（养吉干、毡的）位于通往伏尔加之商路。'), g('B', 'Drove out the Pechenegs; helped Rus against the Khazars (965).', '逐佩切涅格人；助罗斯攻可萨（965年）。'),
              ORD, NOMAD_T, g('C', 'Yabghu with the inal, subashi and kül-erkins.', '叶护之下有亦纳勒、苏巴什与阙俟斤。'), NOMAD_S),
           CC(g('C', 'Regular taxes raised, provoking revolts.', '征收常税，引起起事。'), g('C', 'Took Khwarazm (1041) but lost to the Seljuks.', '取花剌子模（1041年），终败于塞尔柱。'), ORD, NOMAD_T,
              g('C', 'A formal administration and taxes by the late 10th century.', '10世纪末已有正式行政与税制。'), NOMAD_S)]
RT[KYR] = [CC(le('C', 'pastoral and farming economy of the Minusinsk basin.', '米努辛斯克盆地之游牧与农耕。'), g('B', 'Destroyed the Uyghur Khaganate (840).', '灭回鹘汗国（840年）。'),
              g('C', 'Yenisei runic inscriptions; Manichaean temples.', '叶尼塞如尼文碑铭；摩尼寺。'), NOMAD_T, g('C', 'Nominal hegemony, no lasting administration of the steppe.', '名义霸权，未建立持久之草原行政。'), NOMAD_S)]
if A3:
    RT[KYR].append(CC(le('C', 'pastoral and farming economy.', '游牧与农耕经济。'), le('C', 'resisted the Qara Khitai (c. 1130).', '抵御西辽（约1130年）。'), ORD, NOMAD_T, le('C', 'khans on the Yenisei.', '叶尼塞之诸汗。'), NOMAD_S))
RT[SAM] = [CC(SOGD_E, le('C', 'a Turkic vassal kingdom.', '突厥之藩属王国。'), g('B', 'Sogdian city culture; early Ikhshid coinage.', '粟特城市文化；早期伊赫希德钱币。'), OASIS_T,
              g('C', 'King with noble councils.', '国王与贵族会议。'), ORD),
           CC(g('A', 'Hub of the Sogdian trade network from Byzantium to China.', '自拜占庭至中国之粟特商贸网络之枢纽。'), g('C', 'Resisted the first Arab raids.', '抵御阿拉伯初侵。'),
              g('B', 'The Afrasiab murals and the Sogdian literary language.', '阿弗拉西阿卜壁画与粟特书面语。'), OASIS_T, g('C', 'Kings raised by chiefs and people.', '诸王由首领与国人所立。'), ORD)]
if A4:
    RT[SAM].append(CC(g('B', 'Trade continued under Arab tribute; Kaiyuan-type coins.', '纳贡阿拉伯而贸易未绝；开元式钱币。'), g('C', 'Revolts with the Türgesh (720–737).', '联突骑施起事（720—737年）。'),
                      g('B', 'Panjikent murals and the Mount Mugh documents.', '片治肯特壁画与穆格山文书。'), OASIS_T, g('C', 'Ghurak\'s shifting alliances.', '乌勒伽周旋于诸强之间。'), ORD))
RT[BUK] = [CC(SOGD_E, le('C', 'a Turkic vassal kingdom.', '突厥之藩属王国。'), le('C', 'Sogdian city culture.', '粟特城市文化。'), OASIS_T, g('C', 'Kings with a court of landowning nobles.', '诸王与地主贵族之朝廷。'), ORD),
           CC(g('C', 'Silver tribute paid to the Arabs.', '向阿拉伯人纳银为贡。'), g('C', 'Sent troops against Samarkand (676); lost to Qutayba.', '出兵攻撒马尔罕（676年）；败于屈底波。'), ORD, OASIS_T,
              g('C', 'The Khatun\'s regency; civil war of 706–709.', '可敦摄政；706—709年内战。'), ORD)]
RT[CHA] = [CC(SOGD_E, le('C', 'a frontier kingdom between the Tang and the Turks.', '唐与突厥间之边疆王国。'), ORD, OASIS_T, g('C', 'Turkic tudun kings under Tang investiture.', '受唐册封之突厥吐屯诸王。'), ORD),
           CC(SOGD_E, g('C', 'Held Talas; fought Farghana and the Arabs.', '据怛逻斯；与拔汗那及阿拉伯交战。'), le('C', 'the Zhezhi dance known in Chang\'an.', '柘枝舞流行长安。'), OASIS_T,
              g('C', 'Kings invested by the Tang.', '诸王受唐册封。'), ORD)]
RT[USH] = [CC(le('C', 'farming and mountain districts; own coinage.', '农耕与山地诸区；自铸钱币。'), le('C', 'a frontier principality.', '边疆公国。'), g('C', 'Bunjikat palace paintings.', '彭吉肯特宫殿壁画。'), OASIS_T, ORD, ORD),
           CC(le('C', 'a road station between Samarkand and Khujand.', '撒马尔罕与苦盏间之交通要站。'), g('C', 'Resisted Umayyad conquest; allied with Suluk.', '抵御倭马亚征服；联苏禄。'),
              g('B', 'The Bunjikat palace murals (the she-wolf suckling twins).', '彭吉肯特宫殿壁画（母狼哺育双生子）。'), OASIS_T, g('C', 'Afshins with nominal submissions to the caliphs.', '阿夫辛名义归顺哈里发。'), ORD)]
KHW_EARLY = CC(g('C', 'Irrigated oasis agriculture; Chorasmian silver coinage.', '灌溉绿洲农业；花剌子模银币。'), le('C', 'a vassal kingdom.', '藩属王国。'), le('C', 'Chorasmian script and calendar.', '花剌子模文字与历法。'), OASIS_T, ORD, ORD)
RT[KHW] = ([KHW_EARLY] if not A5 else []) + [
           CC(g('C', 'Irrigated oasis trade with the steppe.', '灌溉绿洲与草原之贸易。'), le('C', 'a Turkic vassal kingdom.', '突厥之藩属王国。'), le('C', 'Chorasmian script and the Zoroastrian calendar.', '花剌子模文字与祆教历法。'), OASIS_T, ORD, ORD),
           CC(g('B', 'Caravan trade between the steppe and the caliphate.', '草原与哈里发国间之商队贸易。'), le('C', 'a tributary kingdom.', '纳贡王国。'), g('B', 'Al-Khwarizmi and Khwarazmian learning.', '花拉子米与花剌子模学术。'), OASIS_T,
              g('C', 'Khwarazmshahs under caliphal and Samanid suzerainty.', '哈里发与萨曼宗主下之花剌子模沙。'), ORD),
           CC(g('B', 'Gurganj enriched by trade with the steppe and Rus.', '玉龙杰赤因与草原及罗斯之贸易而富。'), g('C', 'Defeated by Mahmud of Ghazni at Hazarasp.', '于哈扎拉斯普为加兹尼之马哈茂德所败。'),
              g('A', 'Court of Avicenna, al-Biruni and Abu Sahl al-Masihi at Gurganj.', '玉龙杰赤宫廷聚伊本·西那、比鲁尼与阿布·萨赫勒·马西希。'), g('B', 'The minaret of Ma\'mun II; astronomical work of al-Biruni.', '马蒙二世之宣礼塔；比鲁尼之天文著述。'),
              g('C', 'Court and viziers at Gurganj.', '玉龙杰赤之宫廷与维齐尔。'), ORD)]
RT[KIM] = [CC(le('C', 'semi-settled pastoralism on the Irtysh.', '额尔齐斯河之半定居游牧。'), g('B', 'Drove the Pechenegs west with the Oghuz.', '联乌古斯逐佩切涅格人西去。'), ORD, NOMAD_T, g('C', 'A khagan over seven tribal khans.', '可汗统七部之汗。'), NOMAD_S)]
RT[FAR] = [CC(g('C', 'Farming and the famous horses sent to the Wei.', '农耕与献魏之名马。'), le('C', 'a vassal kingdom.', '藩属王国。'), ORD, OASIS_T, le('C', 'a hereditary house since the Wei and Jin.', '自魏晋相承之王族。'), ORD),
           CC(le('C', 'divided by the Turkic lords.', '为突厥首领所分。'), g('C', 'Sheltered and betrayed the Sogdian rebels; aided the Türgesh.', '庇护又出卖粟特起事者；助突骑施。'), ORD, OASIS_T,
              g('D', 'Turkic lords and a divided kingdom (726).', '突厥首领与分裂之王国（726年）。'), ORD),
           CC(g('C', 'Horses and tribute to the Tang.', '向唐献马朝贡。'), g('C', 'Fought for the Tang against the Türgesh and at Talas.', '为唐讨突骑施并战于怛逻斯。'), le('C', 'adopted Tang ritual (the prince at court).', '习唐礼（王子宿卫）。'), OASIS_T,
              g('C', 'Arslan Tarkhan\'s kingship under Tang investiture.', '阿悉烂达干受唐册封之王权。'), ORD)]
if A8:
    RT[KES] = [CC(SOGD_E, g('C', '"The strongest" of the Zhaowu kingdoms (Sui).', '昭武诸国中“号最强盛”（隋）。'), ORD, OASIS_T, ORD, ORD),
               CC(g('C', 'Trade and tribute to the Tang.', '与唐通商朝贡。'), g('C', 'Joined the Sogdian revolts.', '参与粟特起事。'), ORD, OASIS_T, g('C', 'Kings invested as prefects; frequent successions.', '诸王受封刺史；更替频繁。'), ORD)]
if A6:
    RT[NEZ] = [CC(g('C', 'Abundant silver coinage from the Ghazni and Kapisa mints.', '加兹尼与迦毕试铸币场之大量银币。'), le('C', 'a Hephthalite tributary.', '嚈哒之纳贡者。'), le('C', 'the buffalo-head crown and its coin iconography.', '水牛头冠及其钱币图像。'), STD, ORD, ORD),
               CC(g('C', 'Debased coinage; trade through Kabul.', '成色降低之钱币；经喀布尔之贸易。'), g('C', 'Resisted the Arabs until the fall of Kabul.', '抵御阿拉伯人至喀布尔陷落。'),
                  g('B', 'Buddhist monasteries of Kapisa; the king\'s yearly Buddha image (Xuanzang).', '迦毕试之佛寺；国王每岁造佛像（玄奘）。'), STD, g('C', 'King over eleven dependent principalities.', '国王统十一属国。'), ORD)]
if A7:
    RT[KAR] = [CC(le('C', 'pastoral economy with the Zhetysu towns.', '游牧经济兼七河城镇。'), g('C', 'Took Suyab; fought the Uyghurs and the Oghuz.', '取碎叶；与回鹘、乌古斯交战。'), le('C', 'Nestorian silver (the Anikova dish).', '景教银器（阿尼科瓦盘）。'), NOMAD_T, le('C', 'a yabghu over three tribes.', '叶护统三部。'), NOMAD_S)]
RSRC = {WTK: 'enwiki;zhwiki', TOK: 'enwiki;' + XTS, TSH: 'enwiki;' + BRIT_SH, ZUN: 'enwiki;' + IR_SAF, TUR: 'enwiki;' + FXN, OGH: 'enwiki;' + HUMI, KYR: 'enwiki;zhwiki',
        SAM: 'enwiki;' + XTS, BUK: 'enwiki;' + XTS, CHA: XTS + ';' + ARAMCO, USH: 'enwiki;' + XTS, KHW: 'enwiki;' + IR_COIN, KIM: 'enwiki;' + EHIST, FAR: 'enwiki;' + XTS}
if A8:
    RSRC[KES] = 'zhwiki;' + XTS
if A6:
    RSRC[NEZ] = 'enwiki;' + UNIVIE_N
if A7:
    RSRC[KAR] = 'enwiki;zhwiki'
for pid in B2:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in B2:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in B2:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
