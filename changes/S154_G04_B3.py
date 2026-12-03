"""S154 — S3-G04-B3: northwest dynasties and the coin states, 200 BCE–400 CE. PROPOSED 2026-11-14.
Report notes/sessions/2026-11-14-S154-G04-B3.md. Template: changes/S153_G04_B2.py. South Asia Rules R1–R7 a (standards v1.49).

Batch: the Indo-Greek Kingdom (P00125), the Indo-Scythian Kingdom (P00136), the Indo-Parthian kingdom (P00145), the Kushan
Empire (P00148), the Kshaharata Satraps (P01372) and the Western Satraps (P00149); adds under R4 a (coin-attested polities):
Yaudheya, Mālavas, Ārjunāyanas, Audumbaras, the Mitras of Mathura, the Mitras of Kauśāmbī, the Devas of Saketa, the Pāratarājas,
the Nāgas of Padmāvatī and the Pañcāla kings of Ahichchhatra (carried from S153), with switches for the Maghas, the Northern
Satraps, Kuninda and Trigarta, the Apracharājas and the end of the Pañcāla kings. Records: Oḍirājas (i5_v3), other coin names (i4).
Administrations (W10): none (the land passes between polities in the data; the Kushan and Saka satrapies count to their rulers).

Switches (recommendation first; see the report):
  D1 Thin coin series (R4 a): 'a' Kuninda and Trigarta i4 (a gaṇa needs an inscription naming it; one named Kuninda king) |
                  'b' both added (Ptolemy's and Pāṇini's mentions counted in place of an inscription).
  D2 Maghas of Kauśāmbī: 'a' added as their own polity (c. 155–260; kings, coins and dated inscriptions, Saka-era reading of
                  Epigraphia Indica 31) | 'b' not added; recorded `defer` for B4 (era of the dates unsettled).
  D3 Northern Satraps: 'a' added c. 10–90 CE (Rajuvula's own war on Strato II and royal title; ends at the Kushan conquest of
                  Mathura) | 'b' recorded i5_v3 (satraps of the Indo-Scythian kings, then of the Kushans).
  D4 Apracharājas: 'a' recorded i5_v3 (own regnal era and coins, but no war or treaty of their own; as the Oḍirājas) |
                  'b' added c. 12 BCE–60 CE (Vijayamitra's regnal reckoning to Sases).
  D5 Pañcāla kings of Ahichchhatra: 'a' c. 150 BCE–127 CE, ending with the Kushan conquest of the Gangetic plain (Achyuta,
                  4th century, is not counted: more than 25 years later and probably a Nāga) | 'b' c. 150 BCE–350 CE, Achyuta the
                  last king (Kushan rule over Ahichchhatra not proven).

Run from the repo root:  python changes/S154_G04_B3.py   then  python scripts/validate.py
"""
import os, sys, csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5')
SW = {k: os.environ.get(f'S154_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4, A5 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S154')
DATE = '2026-11-14'
W = 'enwiki'
SA = 'reg.south_asia'
IG, IS, IP, KU, KSH, WS = 'P00125', 'P00136', 'P00145', 'P00148', 'P01372', 'P00149'
LEGACY6 = (IG, IS, IP, KU, KSH, WS)
SHU, SAT, MAU = 'P00128', 'P00134', 'P00105'

# ------------------------------------------------------------------ sources
for args in [
        ('tandon2021', 'P. Tandon, "The Pāratarājas" (2021; OpenBU, hdl.handle.net/2144/45287), with "New Light on the Pāratarājas", Numismatic Chronicle 166 (2006) and "Further Light on the Pāratarājas", NC 2009', 'https://open.bu.edu/server/api/core/bitstreams/ce1df190-d45f-418f-a74e-47b75edc063c/content', DATE,
         'Read (extracts): the Pāratas ruled parts of Baluchistan and issued coins for about 175 years, c. 125–300 CE; Yolamira (c. 125–150) is the only king known also from non-numismatic sources (potsherds from the Loralai area); the coinage falls into a Brāhmī series of Yolamira\'s house and Kharoṣṭhī lines (Falk 2007: Yolatakhma–Bhimarjuna; Bagavharna–Kozana–Koziya; Datayola–Datarvharna–Datayola II)'),
        ('handa2022', 'D. Handa, "Audumbara Coins with New Features and Disposition of Legends", Journal of the Oriental Numismatic Society 248 (2022), pp. 2–4', 'https://www.orientalnumismaticsociety.org/archive/ONS_248.pdf', DATE,
         'Read: the Audumbaras occupied the plains of Pathankot and the hills of Kangra, Palampur, Jwalamukhi and Hamirpur as a republican state during the 2nd–1st centuries BCE; bilingual square copper coins name the rulers Śivadāsa, Rudradāsa, Dharaghosha (and Śivaghosha) with the legend mahadevasa raña … Odumbarisa; only Dharaghosha struck round silver coins'),
        ('ei31_bandhogarh', 'Epigraphia Indica vol. 31 (1955–56), no. 23 "Brahmi Inscriptions from Bandhogarh", pp. 167–186 (read at jainqq.org)', 'https://jainqq.org/explore/032585/246', DATE,
         'Read: the Magha inscriptions of Kauśāmbī and the Bandhogarh records use the same era, which the editor identifies with the Saka era of 78 CE (not the Kalachuri or Gupta era); Bhadramagha\'s earliest inscription is dated in the year 81; coins are known of Śivamagha, Bhadramagha, Vaiśravaṇa and Bhīmavarman (known from inscriptions) and of Vijayamagha and Satamagha; Bhīmasena of the Ginja record belongs to a separate Bandhogarh line'),
        ('srivastava_republics', 'P. Srivastava, "Tribal republics and kingdoms of the post-Maurya period" (University of Lucknow, Department of Ancient Indian History, teaching notes, 2020; after U. Singh, A History of Ancient and Early Medieval India, 2008)', 'https://lkouniv.ac.in/site/writereaddata/siteContent/202004021930364223prashant_sriv_AIH_Tribal_republics.pdf', DATE,
         'Read (extracts): Audumbara chiefs on coins Śivadāsa, Rudradāsa, Dharaghosha and Mahādeva; the Ayodhyā kings of the cast series (mid-1st century BCE to later 1st century CE) Dhanadeva, Mūladeva, Vāyudeva, Viśākhadeva and others; coins of more than two dozen kings at Kauśāmbī over about two centuries; the Magha kings Magha, Bhīmasena, Poṭhasiri, Bhadramagha, Śivamagha, Vaiśravaṇa and Bhīmavarman; at Mathurā the Datta kings followed the Mitras and the satrap Rañjuvula followed them')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
R4N = ('Included under the coin rule (R4 a, standards v1.49): ', '依钱币规则收录（R4 a，标准v1.49）：')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (places; coordinates and QIDs from the enwiki API, 2026-11-14)
d.recode_term('places', 'place.taxila', 'place.taksasila', reason='duplicate of place.taksasila (same city; S153 gave the coordinates there) (S154)', source=W)
d.recode_term('places', 'place.ujjain', 'place.ujjayini', reason='duplicate of place.ujjayini (same city; S153 gave the coordinates there) (S154)', source=W)
d.set_term('places', 'place.purushapura', lat='34.014', lon='71.567', wikidata='Q1113311', source=W, reason='coordinates and QID of Peshawar from the English Wikipedia API (S154)')
NEWPLACES = [('place.sagala', 'Sāgala', '奢羯罗', 'Sialkot', '锡亚尔科特', 'PAK', '32.505', '74.534', 'Q1069204', 'Menander\'s capital (Euthydemia of Ptolemy); the last Indo-Greek seat taken by Rajuvula', '弥兰陀之都（托勒密之欧西德米亚）；末代印度-希腊王都，为拉朱武拉所取'),
             ('place.sirkap', 'Sirkap', '锡尔卡普', 'Sirkap (Taxila)', '锡尔卡普（塔克西拉）', 'PAK', '33.758', '72.829', 'Q1340954', 'The Hellenistic city of Taxila, rebuilt under the Indo-Greeks and the Saka and Parthian kings', '塔克西拉之希腊化城市，印度-希腊及塞种、帕提亚诸王时重建'),
             ('place.saketa', 'Sāketa', '娑枳多', 'Ayodhya', '阿约提亚', 'IND', '26.799', '82.204', 'Q186040', 'Capital of Kosala under the Deva kings (Dhanadeva\'s inscription)', '提婆诸王时憍萨罗之都（达那提婆铭文）'),
             ('place.padmavati', 'Padmāvatī', '帕德马瓦蒂', 'Pawaya', '帕瓦亚', 'IND', '25.77', '78.25', 'Q7123875', 'Capital of the Nāga kings near Gwalior', '瓜廖尔附近那伽诸王之都'),
             ('place.rohtak', 'Rohītaka', '罗希塔迦', 'Rohtak', '罗塔克', 'IND', '28.891', '76.58', 'Q1453180', 'Yaudheya mint town (coins and moulds of the "Bahudhānyaka" Yaudheyas)', '尧德耶铸币城镇（“多谷”尧德耶钱币与钱范）'),
             ('place.malavanagara', 'Mālavanagara', '摩腊婆城', 'Nagar (Uniara, Tonk)', '纳加尔（乌尼亚拉，栋格）', 'IND', '25.92', '76.02', '', 'Site near Uniara where thousands of "Mālavānāṃ jayaḥ" coins were found (hand point at Uniara; Wikidata not requested)', '乌尼亚拉附近之遗址，出土数千枚“摩腊婆胜利”钱币（手定坐标于乌尼亚拉；未请求维基数据）'),
             ('place.loralai', 'Loralai', '洛拉莱', 'Loralai', '洛拉莱', 'PAK', '30.367', '68.6', 'Q2663236', 'Find area of the Pāratarāja coins and of Yolamira\'s inscribed potsherds', '帕拉塔诸王钱币及约拉米拉铭文陶片之出土地区')]
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in NEWPLACES:
    kw = dict(id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, source=W, note_en=nen, note_zh=nzh)
    if qid:
        kw['wikidata'] = qid
    d.add_term('places', **kw)

# ------------------------------------------------------------------ 1. names and polity fields of the six legacy polities
for pid, en_, q in [(IG, 'Indo-Greek Kingdom', 'Q215643'), (IS, 'Indo-Scythian Kingdom', 'Q240123'), (IP, 'Indo-Parthian kingdom', 'Q1255614'),
                    (KU, 'Kushan Empire', 'Q25979'), (KSH, 'Western Satraps', 'Q2086608'), (WS, 'Western Satraps', 'Q2086608')]:
    d.set_polity(pid, enwiki=en_, wikidata=q, source=W)
d.set_polity(KSH, wikidata='', source=W)   # enwiki covers both lines; the QID stays with P00149
d.set_polity(IP, name_en='Indo-Parthian kingdom', present_day_codes='PAK;AFG;IRN', source=W)
d.set_polity(IG, present_day_codes='PAK;AFG;IND', source=W)
d.set_polity(IS, present_day_codes='PAK;AFG', source=W)
d.set_polity(KU, present_day_codes='PAK;AFG;IND;UZB;TJK', source=W)
d.set_polity(KSH, present_day_codes='IND', founder_en='', founder_zh='', source=W)
d.set_polity(WS, present_day_codes='IND;PAK', source=W)
NAMES = [(IG, 'alternative', 'Yavanarājya', '耶槃那王国', 'The "kingdom of the Yavanas" of the Mathurā well inscription', '秣菟罗井铭之“耶槃那王国”'),
         (IS, 'alternative', 'Indo-Scythians', '印度-斯基泰人', 'Common collective name of the Saka rulers', '塞种统治者之通称'),
         (IP, 'alternative', 'Gondopharid dynasty', '冈多法勒斯王朝', 'The ruling house of Gondophares', '冈多法勒斯之统治王族'),
         (KU, 'alternative', 'Guishuang', '贵霜', 'Chinese name (Hou Hanshu)', '汉文名称（《后汉书》）'),
         (KSH, 'alternative', 'Kshaharata dynasty', '克沙哈拉塔王朝', 'The first line of the Western Satraps (Bhūmaka, Nahapāna)', '西萨特拉普之第一系（布玛卡、那哈帕纳）'),
         (WS, 'alternative', 'Western Kshatrapas', '西部总督', 'Kardamaka line of Chaṣṭana and his successors', '查斯塔纳及其后继者之卡尔达马卡系')]
for pid, typ, en, zh, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans of the legacy polities (dates kept; notes restated)
def sspan(pid, s, e, src, en, zh):
    d.set_span(pid, 1, start=s, end=e, certainty='disputed', start_precision='circa', end_precision='circa', source=src,
               note_en='S3-G04-B3 (S154): ' + en, note_zh='S3-G04-B3（S154）：' + zh)
sspan(IG, -200, 10, 'enwiki;cliopatria',
      'the Greek kingdoms south of the Hindu Kush, from Demetrius I\'s invasion of the Paropamisadae and Gandhāra (c. 200 BCE) to Rajuvula\'s capture of Sāgala from Strato II and Strato III (c. 10 CE). The 36 kings are known mostly from coins; reigns follow Bopearachchi (1991) as given in enwiki. Cliopatria starts its polygons in 126 BCE (date_check).',
      '兴都库什以南之希腊诸王国，自德米特里一世进入帕罗帕米萨达与犍陀罗（约前200年）至拉朱武拉自斯特拉托二世、三世手中夺取奢羯罗（约公元10年）。三十六王多仅见于钱币；在位年依英文维基所引博佩阿拉奇（1991年）。Cliopatria多边形始于前126年（date_check）。')
sspan(IS, -85, 20, 'enwiki;cliopatria',
      'the kingdom of the Saka kings in Gandhāra, the Punjab and Arachosia, from Maues\' conquest of Taxila (c. 85 BCE) to the loss of Gandhāra and Arachosia to Gondophares I (c. 20 CE). The satraps of Mathurā, Gujarat and the western Deccan are separate polities (Northern Satraps, Kshaharatas, Western Satraps); enwiki\'s 150 BCE–400 CE counts all of them, and so does Cliopatria\'s "Indo-Scythians" (144 BCE–282 CE, date_check).',
      '塞种诸王于犍陀罗、旁遮普与阿拉霍西亚之王国，自毛埃斯攻取塔克西拉（约前85年）至犍陀罗与阿拉霍西亚失于冈多法勒斯一世（约公元20年）。秣菟罗、古吉拉特与西德干之总督另为政权（北方总督、克沙哈拉塔、西萨特拉普）；英文维基之前150—公元400年合计其全部，Cliopatria之“印度-斯基泰”（前144—公元282年）亦然（date_check）。')
sspan(IP, 19, 226, 'enwiki;cliopatria',
      'the kingdom of Gondophares I, governor of Drangiana (Sakastan), who declared his independence from the Parthian Empire c. 19 CE and took Arachosia, Gandhāra and the Punjab; the Kushans took the Indian provinces from the mid-1st century, and the remnant kingdoms of Turan and Sakastan (c. 160–226) submitted to Ardashir I. Cliopatria\'s polygons cover 1–90 CE (date_check).',
      '德兰吉亚那（塞斯坦）总督冈多法勒斯一世之王国，约公元19年脱离帕提亚帝国自立，取阿拉霍西亚、犍陀罗与旁遮普；1世纪中叶起贵霜夺其印度诸省，残存之图兰与塞斯坦二国（约160—226年）降于阿尔达希尔一世。Cliopatria多边形覆盖公元1—90年（date_check）。')
sspan(KU, 30, 375, 'enwiki;cliopatria',
      'the empire of the Kushans, from Kujula Kadphises\' union of the Yuezhi tribes in Bactria (c. 30 CE; enwiki\'s infobox) to the end of the Little Kushans in Gandhāra and the Punjab under Gupta and Sasanian pressure (c. 375). Reigns follow enwiki\'s list (Kanishka from 127, Falk). Cliopatria: "Kushan Empire" 43–237, then "Eastern" and "Western Kushans" to 346 (date_check).',
      '贵霜帝国，自丘就却于大夏统一月氏诸部（约公元30年，英文维基信息框）至小贵霜于笈多与萨珊压力下在犍陀罗与旁遮普告终（约375年）。在位年依英文维基列表（迦腻色迦自127年，法尔克）。Cliopatria：“贵霜帝国”43—237年，其后“东贵霜”“西贵霜”至346年（date_check）。')
sspan(KSH, 35, 124, 'enwiki;raychaudhuri_avanti',
      'the first line of the Saka satraps of Gujarat, Malwa and the western Deccan (Abhiraka, Bhūmaka, Nahapāna), counted from enwiki\'s c. 35 CE to Gautamiputra Satakarni\'s destruction of Nahapāna after the latter\'s last date, year 46 = 124 CE on the Saka-era reading (Raychaudhuri; kept consistent with S153 D4 a). Nahapāna\'s dated years 41–46 then fall in 119–124.',
      '古吉拉特、摩腊婆与西德干塞种总督之第一系（阿毗罗迦、布玛卡、那哈帕纳），自英文维基之约公元35年起，至乔达弥子·娑多迦尼于那哈帕纳最后纪年（按塞种纪元解为46年即公元124年）后灭之止（乔度里；与S153 D4 a一致）。那哈帕纳纪年41—46年即公元119—124年。')
sspan(WS, 78, 415, 'enwiki;cliopatria',
      'the Kardamaka line of the Western Satraps at Ujjayinī, from Chaṣṭana (Saka era 78 CE, kept consistent with S153 D4 a; other readings c. 120–130) to Chandragupta II\'s conquest of Gujarat and Saurashtra (Rudrasimha III, c. 415). From 304 the branch of Rudrasimha II ruled (Ph2b). The Saka era\'s origin and the line\'s early dependence on the Kushans are disputed; the dated coins give a near-continuous succession.',
      '邬阇衍那西萨特拉普之卡尔达马卡系，自查斯塔纳（塞种纪元公元78年，与S153 D4 a一致；另说约120—130年）至旃陀罗笈多二世征服古吉拉特与苏拉什特拉（鲁陀罗悉哈三世，约415年）。自304年起为鲁陀罗悉哈二世一支（Ph2b）。塞种纪元之起点及该系早期是否附属贵霜有争议；有纪年之钱币显示近乎连续之继承。')

# ------------------------------------------------------------------ 3. adds under R4 a (coin-attested polities; tier A, spans circa and disputed)
ADDS = {}
def ADD(key, en, zh, s, e, cc, src, wiki, qid, founder, nen, nzh, phases, qual=('', '')):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': 'A', 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'qualifier_en': qual[0], 'qualifier_zh': qual[1], 'enwiki': wiki, 'wikidata': qid,
                               'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=[{'start': s, 'end': e, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': src,
                               'note_en': 'S3-G04-B3 (S154): ' + R4N[0] + nen, 'note_zh': 'S3-G04-B3（S154）：' + R4N[1] + nzh}],
                       phases=phases, ratings={}, source=src, reason_en='S3-G04-B3 (S154): added under R4 a')
    ADDS[key] = pid
    return pid
LONG = ('Long phase: no datable turning point is known; the polity is known from coins and a few inscriptions. ', '长时段：无可定年之转折点；该政权仅见于钱币与少数铭文。')
def one(s, e, en, zh, nen, nzh, long_=False):
    return [P(s, e, en, zh, (LONG[0] if long_ else '') + 'The whole polity: ' + nen, (LONG[1] if long_ else '') + '政权全期：' + nzh)]

YAU = ADD('YAU', 'Yaudheya', '尧德耶', -150, 350, 'IND', 'enwiki;srivastava_republics', 'Yaudheya', 'Q8050331', ('', ''),
          'a warrior gaṇa (republic) of Haryana and the eastern Punjab with Rohītaka (Rohtak) as its chief mint; coins in the people\'s name ("Yaudheyānāṃ jayaḥ", "Bahudhānyaka") in several series from c. 150 BCE to the 4th century CE. Rudradāman I\'s Junagadh inscription (c. 150 CE) records his war with them and the Bijayagadh inscription names their leader (mahārāja-mahāsenāpati). Their submission to the Kushans (c. 130–180, inferred from coins and the Rabatak inscription) is not stored as a gap: no source dates it. Ends c. 350: Samudragupta\'s Allahabad pillar names them among the frontier peoples who paid tribute and obeyed his orders (I5 V3). Pāṇini (c. 500 BCE) already names them as a people living by arms. ' + T_A[0] + 'their own coins and the Junagadh inscription fall in the first half.',
          '哈里亚纳与旁遮普东部之尚武伽那（共和国），以罗希塔迦（罗塔克）为主要铸币地；约前150年至公元4世纪有多个系列以族名铸币（“尧德耶胜利”“多谷”）。楼陀罗达曼一世之朱纳格特铭文（约150年）载其与之交战，比贾亚加德铭文载其首领（大王—大将军）。其臣服贵霜（约130—180年，据钱币与拉巴塔克铭文推断）未记为中断：无史料定其年代。约350年终：沙摩陀罗笈多阿拉哈巴德石柱铭文将其列为纳贡奉命之边疆诸族（I5 V3）。波你尼（约前500年）已称其为以武为生之族。' + T_A[1] + '其自铸钱币与朱纳格特铭文均在前半期。',
          [P(-150, 150, 'Yaudheya republic', '尧德耶共和国', 'Long phase: no datable turning point before Rudradāman\'s war. From the first coins: the republic of the eastern Punjab and Haryana, its victory coinage after the Indo-Greek retreat, until Rudradāman I\'s war with the Yaudheyas (c. 150 CE).', '长时段：楼陀罗达曼之战前无可定年之转折点。自首批钱币起：旁遮普东部与哈里亚纳之共和国，印度-希腊退却后之胜利钱币，至楼陀罗达曼一世与尧德耶之战（约公元150年）止。'),
           P(150, 350, 'Yaudheya republic after Rudradāman\'s war', '楼陀罗达曼之战后之尧德耶共和国', 'Long phase: the expulsion of the Kushans (c. 180) is inferred from coins and is not dated. From Rudradāman I\'s war (c. 150 CE): the Kushan advance and its reversal, the later "Brahmaṇyadeva" and six-headed Kārttikeya coinage, until the submission to Samudragupta (c. 350).', '长时段：驱逐贵霜（约180年）仅据钱币推断，无确切年代。自楼陀罗达曼一世之战（约公元150年）起：贵霜进逼及其退却，后期“梵天主”与六首鸠摩罗钱币，至臣服沙摩陀罗笈多（约350年）止。')])
MAL = ADD('MAL', 'Mālavas', '摩腊婆', -150, 350, 'IND', 'enwiki;srivastava_republics', 'Malavas', 'Q6741425', ('', ''),
          'the gaṇa of the Mālavas (the Malloi of Alexander\'s historians in the Punjab), later in north-eastern Rajasthan, with thousands of coins "Mālavānāṃ jayaḥ" from Nagar near Uniara (Mālavanagara) in several series; Uṣavadāta\'s Nasik inscription records the Kshaharata relief of the Uttamabhadras whom the Mālavas besieged (c. 120 CE), and inscriptions dated in the Mālava era (from 57 BCE) are found in Rajasthan. Ends c. 350: listed on Samudragupta\'s Allahabad pillar among the frontier peoples who paid tribute (I5 V3). ' + T_A[0] + 'their coins and the Nasik inscription fall in the first half.',
          '摩腊婆之伽那（亚历山大史家所记旁遮普之马利人），后居拉贾斯坦东北，乌尼亚拉附近纳加尔（摩腊婆城）出土数千枚“摩腊婆胜利”钱币，分多个系列；乌沙伐达多之纳西克铭文载克沙哈拉塔解乌塔马跋陀罗之围（约公元120年），拉贾斯坦有以摩腊婆纪元（前57年起）纪年之铭文。约350年终：沙摩陀罗笈多阿拉哈巴德石柱铭文列为纳贡之边疆诸族（I5 V3）。' + T_A[1] + '其钱币与纳西克铭文均在前半期。',
          [P(-150, 120, 'Mālava republic', '摩腊婆共和国', 'Long phase: no datable turning point before the Nasik record. From the first coins: the gaṇa\'s settlement at Mālavanagara and its "victory" coinage, until its defeat by Uṣavadāta, Nahapāna\'s viceroy (c. 120 CE).', '长时段：纳西克记载前无可定年之转折点。自首批钱币起：该伽那定居摩腊婆城及其“胜利”钱币，至为那哈帕纳之总督乌沙伐达多所败（约公元120年）止。'),
           P(120, 350, 'Mālava republic after the Kshaharata war', '克沙哈拉塔之战后之摩腊婆共和国', 'Long phase: no datable turning point between the Nasik and Allahabad records. From the defeat by Uṣavadāta (c. 120 CE): the later coin series and the spread of the Mālava era in Rajasthan, until the submission to Samudragupta (c. 350).', '长时段：纳西克与阿拉哈巴德两记载之间无可定年之转折点。自败于乌沙伐达多（约公元120年）起：后期钱币系列与摩腊婆纪元在拉贾斯坦之传布，至臣服沙摩陀罗笈多（约350年）止。')])
ARJ = ADD('ARJ', 'Ārjunāyanas', '阿周那耶那', -100, 350, 'IND', 'enwiki', 'Arjunayanas', 'Q4791604', ('', ''),
          'a gaṇa of the Agra–Mathurā–southern Haryana region known from coins "Ārjunāyanānāṃ jayaḥ" (from the 1st century BCE; finds to the 4th century in enwiki) and from Samudragupta\'s Allahabad pillar, which lists it among the frontier peoples who paid tribute (end c. 350, I5 V3). Placed between the Yaudheyas and the Mālavas (Majumdar; Smith\'s Alwar–Bharatpur location is disputed). ' + T_A[0] + 'its coins fall in the first half.',
          '阿格拉—秣菟罗—哈里亚纳南部一带之伽那，见于“阿周那耶那胜利”钱币（自前1世纪起；英文维基称出土至4世纪）及沙摩陀罗笈多阿拉哈巴德石柱铭文，后者列为纳贡之边疆诸族（约350年终，I5 V3）。位于尧德耶与摩腊婆之间（马宗达；史密斯之阿尔瓦尔—巴拉特布尔说有争议）。' + T_A[1] + '其钱币在前半期。',
          one(-100, 350, 'Ārjunāyana republic', '阿周那耶那共和国', 'the gaṇa of the coins and the Allahabad pillar, until the submission to Samudragupta (c. 350).', '钱币与阿拉哈巴德石柱所见之伽那，至臣服沙摩陀罗笈多（约350年）止。', True))
AUD = ADD('AUD', 'Audumbaras', '优昙钵罗', -150, -1, 'IND', 'enwiki;handa2022;srivastava_republics', 'Audumbaras', 'Q4820267', ('', ''),
          'the Audumbaras of the Pathankot plain and the Kangra hills, a republican state of the 2nd–1st centuries BCE whose bilingual square copper coins name the rulers Śivadāsa, Rudradāsa, Dharaghosha and Śivaghosha ("mahadevasa raña … Odumbarisa"), Dharaghosha also striking round silver in the Indo-Greek manner (Handa 2022); the coins begin when the Indo-Greek hold on the eastern Punjab ended. End c. 1 BCE: no Audumbara coinage is known after the 1st century BCE (the Saka and Kushan advance; Handa: none in the 3rd–4th centuries). ' + T_A[0] + 'the coins name the rulers.',
          '帕坦科特平原与冈格拉山地之优昙钵罗，前2—前1世纪之共和国，其双语方形铜币载统治者湿婆陀娑、楼陀罗陀娑、陀罗瞿沙与湿婆瞿沙（“大天王……优昙钵罗”），陀罗瞿沙另仿印度-希腊铸圆形银币（汉达2022年）；钱币始于印度-希腊对旁遮普东部之控制结束之时。约前1年终：前1世纪以后无优昙钵罗钱币（塞种与贵霜东进；汉达称3—4世纪无之）。' + T_A[1] + '钱币载有统治者之名。',
          one(-150, -1, 'Audumbara state', '优昙钵罗国', 'the republic of the coins of Śivadāsa, Rudradāsa, Dharaghosha and Śivaghosha, until its coinage ends (c. 1 BCE).', '湿婆陀娑、楼陀罗陀娑、陀罗瞿沙与湿婆瞿沙钱币所见之共和国，至其钱币终止（约前1年）止。'))
MIM = ADD('MIM', 'Mitra dynasty of Mathura', '摩突罗的密多罗王朝', -150, -60, 'IND', 'enwiki;srivastava_republics', 'Mitra dynasty (Mathura)', 'Q28173754', ('Gomitra', '瞿密多罗'),
          'local rulers of Mathurā whose coins name seven "-mitra" kings (Gomitra to Satyamitra) without a title, in the Sonkh levels of c. 150–50 BCE. V1–V3: the Indo-Greeks held Mathurā at times (Menander; the Yavanarājya inscription of 70/69 BCE), but no source shows a Mitra king installed by them or their wars fought on Greek orders, so the house is counted as its own polity. Ends c. 60 BCE: the Saka satraps (Hagāmaṣa, Hagāna) took Mathurā; the Datta kings named after the Mitras in the coin sequence are not added (their order against the satraps is unsettled). ' + T_A[0] + 'the coins name the rulers.',
          '秣菟罗之地方统治者，其钱币载七位“-密多罗”王（瞿密多罗至萨提耶密多罗），无称号，见于松赫约前150—前50年地层。V1—V3：印度-希腊人一度据秣菟罗（弥兰陀；前70/69年之耶槃那王国铭文），然无史料显示密多罗王为其所立或奉其命作战，故计为独立政权。约前60年终：塞种总督（哈伽摩沙、哈伽那）取秣菟罗；钱币序列中继密多罗之后之达多诸王未收录（其与总督之先后未定）。' + T_A[1] + '钱币载有统治者之名。',
          one(-150, -60, 'Mitra kings of Mathurā', '秣菟罗之密多罗诸王', 'the coins of Gomitra, Brahmamitra and their successors at Mathurā and Sonkh, until the Saka satraps took Mathurā (c. 60 BCE).', '秣菟罗与松赫之瞿密多罗、梵密多罗及其后继者钱币，至塞种总督取秣菟罗（约前60年）止。'))
MIK = ADD('MIK', 'Mitra dynasty of Kosambi', '憍赏弥的密多罗王朝', -150, 127, 'IND', 'enwiki;srivastava_republics', 'Mitra dynasty (Kosambi)', 'Q88410073', ('', ''),
          'the kings of Vatsa at Kauśāmbī after the Shungas, whose cast and struck coins name more than two dozen rulers over about two centuries (Agnimitra, Bṛhaspatimitra, Jyeṣṭhamitra, Rādhamitra and others; some may have ruled side by side); Bṛhaspatimitra is probably the "king of Magadha" of Khāravela\'s Hāthigumphā inscription, and the kings patronised Bharhut. Ends c. 127: Kanishka\'s Rabatak inscription names Kauśāmbī among the cities his rule reached in his first year, and Kushan inscriptions follow there. ' + T_A[0] + 'the coins name the rulers.',
          '巽伽之后据憍赏弥之跋蹉诸王，其铸造与打压钱币载约两百年间二十余王（阿耆尼密多罗、毗诃波提密多罗、逝瑟吒密多罗、罗陀密多罗等；或有同时并立者）；毗诃波提密多罗或即卡拉维拉象窟铭文之“摩揭陀王”，诸王护持巴尔胡特。约127年终：迦腻色迦拉巴塔克铭文称其元年统治及于憍赏弥，此后当地有贵霜铭文。' + T_A[1] + '钱币载有统治者之名。',
          one(-150, 127, 'Mitra kings of Kauśāmbī', '憍赏弥之密多罗诸王', 'the coin kings of Vatsa, Bṛhaspatimitra and the hegemony over Magadha, until the Kushan conquest (c. 127).', '跋蹉钱币诸王，毗诃波提密多罗及对摩揭陀之霸权，至贵霜征服（约127年）止。', True))
DEV = ADD('DEV', 'Deva dynasty of Saketa', '萨凯塔的提婆王朝', -150, -20, 'IND', 'enwiki;srivastava_republics', 'Deva dynasty (Saketa)', 'Q48724350', ('Mūladeva', '牟罗提婆'),
          'the Deva kings of Kosala at Sāketa (Ayodhyā): five known from coins (Mūladeva, Vāyudeva, Viśākhadeva, Pathadeva, Dhanadeva) and Phalgudeva from the Ayodhyā inscription of his son Dhanadeva, "lord of Kosala" and sixth in descent from Puṣyamitra. V1–V3: Mūladeva may have begun as a Shunga governor, but Dhanadeva\'s inscription claims the Shunga inheritance in his own name, so the house is counted from its coins. Ends c. 20 BCE: replaced by the Datta and later Mitra kings of Ayodhyā (not added; their relation to the Devas is unknown). ' + T_A[0] + 'the coins and Dhanadeva\'s inscription name the rulers.',
          '萨凯塔（阿约提亚）之憍萨罗提婆诸王：钱币所见五王（牟罗提婆、伐由提婆、毗舍佉提婆、波他提婆、达那提婆），另有达那提婆之父颇勒具那提婆见于其子之阿约提亚铭文，达那提婆自称“憍萨罗之主”，为补沙密多罗之六世孙。V1—V3：牟罗提婆或始为巽伽总督，然达那提婆铭文以己名承巽伽之统，故自其钱币起算。约前20年终：为阿约提亚之达多诸王及其后之密多罗诸王所代（未收录；与提婆系之关系不明）。' + T_A[1] + '钱币与达那提婆铭文载有统治者之名。',
          one(-150, -20, 'Deva kings of Sāketa', '萨凯塔之提婆诸王', 'Mūladeva to Dhanadeva, the Yavana attack on Sāketa recalled in the Yuga Purāṇa, until the Datta kings (c. 20 BCE).', '牟罗提婆至达那提婆，《时代往世书》所记耶槃那攻萨凯塔，至达多诸王（约前20年）止。'))
PAR = ADD('PAR', 'Pāratarājas', '帕拉塔诸王', 125, 300, 'PAK', 'enwiki;tandon2021', 'Paratarajas', 'Q7136085', ('Yolamira', '约拉米拉'),
          'the kings of the Pāratas (Pāradas) in Baluchistan round Loralai, known from eleven kings\' coins with Brāhmī and Kharoṣṭhī legends and filiations (Tandon 2006, 2009, 2021; Falk 2007) and from Yolamira\'s inscribed potsherds; Shapur I\'s inscription lists Pardan between Makran and Hind. Start c. 125 (Yolamira; the Shahi title and patronymic legends after Kanishka and Chaṣṭana); end c. 300, when the coinage stops (Datayola II overstruck coins of Hormizd I Kushanshah, after c. 275). ' + T_A[0] + 'the coins name the rulers.',
          '俾路支洛拉莱一带帕拉塔人（帕拉达人）之诸王，见于十一王之婆罗米文与佉卢文钱币（附父名；坦登2006、2009、2021年；法尔克2007年）及约拉米拉之铭文陶片；沙普尔一世铭文将帕尔丹列于马克兰与印度之间。约125年为始（约拉米拉；沙希称号与父名钱铭在迦腻色迦与查斯塔纳之后）；约300年钱币终止而终（达塔约拉二世改打霍尔米兹德一世贵霜沙之钱，约275年后）。' + T_A[1] + '钱币载有统治者之名。',
          [P(125, 200, 'Pāratarājas of Yolamira\'s house', '约拉米拉一系之帕拉塔诸王', 'From Yolamira (c. 125): his sons Bagamira, Arjuna and Hvaramira and Hvaramira\'s sons, with a silver coinage in Brāhmī, until the accession of Kozana of another line (c. 200).', '自约拉米拉（约125年）起：其子巴伽米拉、阿周那与赫瓦拉米拉及赫瓦拉米拉诸子，铸婆罗米文银币，至另一系之科扎那即位（约200年）止。'),
           P(200, 300, 'Pāratarājas of the Kharoṣṭhī lines', '佉卢文诸系之帕拉塔诸王', 'From the accession of Kozana (c. 200, Ph2b): the kings of the Kharoṣṭhī series (Kozana, Bhimarjuna, Koziya, Datarvharna, Datayola II), the debasement of the coinage and the Sasanian advance, until the coinage ends (c. 300).', '自科扎那即位（约200年，Ph2b）起：佉卢文系列诸王（科扎那、毗摩阿周那、科齐亚、达塔尔瓦尔纳、达塔约拉二世），钱币贬值与萨珊东进，至钱币终止（约300年）止。')])
NAG = ADD('NAG', 'Nagas of Padmavati', '帕德马瓦蒂的那伽王朝', 210, 350, 'IND', 'enwiki', 'Nagas of Padmavati', 'Q16931811', ('Bhīma Nāga', '毗摩那伽'),
          'the Nāga kings of Padmāvatī (Pawaya near Gwalior), the Bhāraśivas of the Vākāṭaka grants, known from the coins of twelve kings found mostly at Padmāvatī (Trivedi\'s sequence, Bhīma Nāga c. 210–230 first at Padmāvatī); Bhava Nāga\'s daughter was the mother of the Vākāṭaka Rudrasena I (c. 335–355). Ends c. 350: Gaṇapati Nāga is among the kings of Āryāvarta uprooted by Samudragupta (Allahabad pillar). ' + T_A[0] + 'the coins name the rulers.',
          '帕德马瓦蒂（瓜廖尔附近之帕瓦亚）那伽诸王，即伐迦陀迦铜版之婆罗湿婆，见于主要出土于帕德马瓦蒂之十二王钱币（特里维迪之序列，毗摩那伽约210—230年首都帕德马瓦蒂）；婆婆那伽之女为伐迦陀迦楼陀罗犀那一世（约335—355年）之母。约350年终：伽那波提那伽为沙摩陀罗笈多所灭之雅利安伐尔多诸王之一（阿拉哈巴德石柱）。' + T_A[1] + '钱币载有统治者之名。',
          one(210, 350, 'Nāga kingdom of Padmāvatī', '帕德马瓦蒂那伽王国', 'Bhīma Nāga to Gaṇapati Nāga, the extension to Mathurā and Vidiśā and the marriage alliance with the Vākāṭakas, until Samudragupta\'s conquest (c. 350).', '毗摩那伽至伽那波提那伽，扩及秣菟罗与毗底沙，与伐迦陀迦联姻，至沙摩陀罗笈多征服（约350年）止。'))
PE = 127 if A5 else 350
PAN = ADD('PAN', 'Pañcāla kingdom', '般遮罗王国', -150, PE, 'IND', 'enwiki', 'Panchala', '', ('', ''),
          'the post-Mauryan kings of northern Pañcāla at Ahichchhatra, whose copper coins name about twenty rulers (Vaṅgapāla, Yajñapāla, Dāmagupta, Rudragupta, Sūryamitra, Bhānumitra, Agnimitra, Indramitra and others; enwiki, Panchala); Ashadhasena\'s Pabhosa inscription names his grandfather Vaṅgapāla of Ahichchhatra, the king of the coins, and Dāmagupta is also on a sealing. Tested in B3 as carried from S153 (R4 a and b both pass). '
          + ('End c. 127 (S154 D5 a): the Kushan advance into the Gangetic plain (Kanishka\'s Rabatak inscription; Kushan inscriptions and images at Ahichchhatra); Achyuta, defeated by Samudragupta (c. 350), is not counted in this polity, since a restoration more than 25 years later is a new polity (S130) and his coins resemble the Nāga issues. ' if A5 else 'End c. 350 (S154 D5 b): Achyuta, the last king, defeated by Samudragupta; Kushan rule over Ahichchhatra is not proven. ')
          + T_A[0] + 'the coins and the Pabhosa inscription name the rulers. The Vedic Pañcāla (P00036) is a separate polity (ended c. 345 BCE).',
          '后孔雀时代阿希奇切特拉之北般遮罗诸王，其铜币载约二十王（梵伽波罗、耶若波罗、达摩笈多、楼陀罗笈多、苏利耶密多罗、婆奴密多罗、阿耆尼密多罗、因陀罗密多罗等；英文维基“般遮罗”）；阿沙达犀那之帕博萨铭文称其祖父为阿希奇切特拉之梵伽波罗，即钱币之王，达摩笈多亦见于封泥。由S153转来于B3检验（R4 a与b均通过）。'
          + ('约127年终（S154 D5 a）：贵霜进入恒河平原（迦腻色迦拉巴塔克铭文；阿希奇切特拉有贵霜铭文与造像）；为沙摩陀罗笈多所败之阿周陀（约350年）不计入此政权，因超过25年之复兴为新政权（S130），且其钱币近于那伽钱币。' if A5 else '约350年终（S154 D5 b）：末王阿周陀为沙摩陀罗笈多所败；贵霜统治阿希奇切特拉未得证明。')
          + T_A[1] + '钱币与帕博萨铭文载有统治者之名。吠陀时代之般遮罗（P00036）另为政权（约前345年终）。',
          one(-150, PE, 'Kings of Ahichchhatra', '阿希奇切特拉诸王', 'the coin kings of northern Pañcāla from Vaṅgapāla, ' + ('until the Kushan conquest (c. 127).' if A5 else 'the Kushan interlude, and Achyuta, until Samudragupta\'s conquest (c. 350).'),
              '自梵伽波罗起之北般遮罗钱币诸王，' + ('至贵霜征服（约127年）止。' if A5 else '贵霜时期及阿周陀，至沙摩陀罗笈多征服（约350年）止。'), True),
          qual=('Ahichchhatra', '阿希奇切特拉'))
if A2:
    MAG = ADD('MAG', 'Magha dynasty', '摩伽王朝', 155, 260, 'IND', 'enwiki;ei31_bandhogarh;srivastava_republics', '', '', ('', ''),
              'the Magha kings of Kauśāmbī after the Kushans (S154 D2 a): Bhadramagha (inscriptions of years 81–87), Śivamagha, Vaiśravaṇa (year 107) and Bhīmavarman (to year 139), with coins of these and of Vijayamagha and Satamagha; the editor of Epigraphia Indica 31 refers the years to the Saka era of 78 CE (159–217 CE), the reading taken here (a Kanishka-era reading gives 208–266). Ends c. 260: after the last dated record the coinage of the later kings runs out before the Gupta conquest of the Doab. No enwiki article (finding aid: enwiki "Fatehpur district", "History of Prayagraj"). ' + T_A[0] + 'the kings\' own inscriptions.',
              '贵霜之后憍赏弥之摩伽诸王（S154 D2 a）：跋陀罗摩伽（铭文81—87年）、湿婆摩伽、毗舍罗婆拏（107年）与毗摩跋摩（至139年），并有诸王及毗阇耶摩伽、娑多摩伽之钱币；《印度碑铭集》第31卷编者以其纪年属公元78年之塞种纪元（公元159—217年），此从之（若按迦腻色迦纪元则为208—266年）。约260年终：末次纪年后，后期诸王钱币在笈多征服河间地前已断。英文维基无专条（检索线索：“法塔赫布尔县”“普拉亚格拉杰历史”）。' + T_A[1] + '诸王自身之铭文。',
              one(155, 260, 'Magha kings of Kauśāmbī', '憍赏弥之摩伽诸王', 'Bhadramagha to Bhīmavarman and the later coin kings, until the coinage runs out (c. 260).', '跋陀罗摩伽至毗摩跋摩及后期钱币诸王，至钱币断绝（约260年）止。'))
if A3:
    NS = ADD('NS', 'Northern Satraps', '北方总督', 10, 90, 'IND;PAK', 'enwiki', 'Northern Satraps', 'Q28221658', ('Rajuvula', '拉朱武拉'),
             'the Saka great satraps of Mathurā and the eastern Punjab (S154 D3 a): Rajuvula, who styled himself basileus, took Sāgala from the last Indo-Greek kings Strato II and III (c. 10 CE, a war of his own: I5 V3 passed) and set up the Mathurā lion capital; his son Śoḍāsa ruled at Mathurā (Mora well and Kankali Tila inscriptions) and Bhadayasa in the eastern Punjab. Nominal start: 60 (BCE; the first Saka satraps Hagāmaṣa and Hagāna at Mathurā, under the Indo-Scythian kings). End c. 90: the Kushans under Vima Takto and Vima Kadphises took Mathurā; the later great satrap Kharapallana and satrap Vanaspara served Kanishka (Sarnath, year 3). ' + T_A[0] + 'the lion capital and the Śoḍāsa inscriptions.',
             '秣菟罗与旁遮普东部之塞种大总督（S154 D3 a）：拉朱武拉自称巴赛勒斯，自末代印度-希腊王斯特拉托二世、三世手中夺取奢羯罗（约公元10年，自主之战：通过I5 V3），立秣菟罗狮子柱头；其子苏达沙治秣菟罗（莫拉井铭与坎卡利提拉铭文），跋陀耶舍治旁遮普东部。名义起始：60年（前60年；首批塞种总督哈伽摩沙与哈伽那治秣菟罗，属印度-斯基泰诸王）。约90年终：贵霜阎膏珍与阎高珍取秣菟罗；其后之大总督伽罗波腊那与总督伐那斯波罗为迦腻色迦效力（鹿野苑，3年）。' + T_A[1] + '狮子柱头与苏达沙铭文。',
             one(10, 90, 'Satraps of Mathurā', '秣菟罗诸总督', 'Rajuvula\'s conquest of Sāgala, Śoḍāsa at Mathurā and Bhadayasa in the Punjab, until the Kushan conquest of Mathurā (c. 90).', '拉朱武拉取奢羯罗，苏达沙治秣菟罗，跋陀耶舍治旁遮普，至贵霜取秣菟罗（约90年）止。'))
if not A1:
    KUN = ADD('KUN', 'Kuninda kingdom', '库宁达王国', -150, 300, 'IND', 'enwiki', 'Kuninda kingdom', 'Q2568325', ('', ''),
              'the Kuṇindas of the Sutlej–Yamunā hills (S154 D1 b): silver and copper coins of King Amoghabhūti ("rājña Kuṇindasya Amoghabhūtisya mahārājasya", 1st century BCE, continued after him) and a later copper series of Chatreśvara (Śiva) in the 2nd century CE; the Kulindrine of Ptolemy and a warrior saṅgha in Pāṇini. Ends c. 300: no later Kuṇinda record. ' + T_A[0] + 'the coins.',
              '萨特莱杰河与亚穆纳河山地之库宁达（S154 D1 b）：阿目佉菩提王之银铜币（“库宁达王阿目佉菩提大王”，前1世纪，其后仍续铸）及2世纪之遮多罗湿婆罗（湿婆）铜币系列；即托勒密之Kulindrine、波你尼之尚武僧伽。约300年终：此后无库宁达记载。' + T_A[1] + '钱币。',
              one(-150, 300, 'Kuṇinda state', '库宁达国', 'Amoghabhūti\'s coinage and the later Chatreśvara series, until the record ends (c. 300).', '阿目佉菩提钱币及后期遮多罗湿婆罗系列，至记载断绝（约300年）止。', True))
    TRI = ADD('TRI', 'Trigarta', '三穴国', -150, 100, 'IND', 'enwiki', 'Trigarta', 'Q7841669', ('', ''),
              'the Trigarta janapada of the Jalandhar Doab and Kangra (S154 D1 b): coins "Trakata janapadasa" issued after the Indo-Greek retreat; Pāṇini names it a martial confederacy of six states. End c. 100: no later coins. ' + T_A[0] + 'the coins.',
              '贾朗达尔河间地与冈格拉之三穴国（S154 D1 b）：印度-希腊退却后之“三穴国”钱币；波你尼称其为六国组成之尚武联盟。约100年终：此后无钱币。' + T_A[1] + '钱币。',
              one(-150, 100, 'Trigarta janapada', '三穴国', 'the janapada of the coins, until they end (c. 100).', '钱币所见之国，至钱币终止（约100年）止。', True))
if not A4:
    APR = ADD('APR', 'Apracharajas', '阿婆罗遮诸王', -12, 60, 'PAK', 'enwiki', 'Apracharajas', 'Q4781804', ('Vijayamitra', '毗阇耶密多罗'),
              'the Apraca kings of Bajaur, "lords of Gandhāra" (S154 D4 b): Vijayamitra reckoned his own regnal years (year 27 = Azes year 73), followed by Indravasu, Indravarma, Aśpavarma and Sases, known from seventeen Kharoṣṭhī reliquary inscriptions and coins. Nominal start: 90 (BCE; Vijayakamitra, a vassal of Menander II on the Shinkot casket). End c. 60: Sases\' coins were overstruck by the Kushan Vima Takto. ' + T_A[0] + 'their own inscriptions.',
              '巴焦尔之阿婆罗遮诸王，“犍陀罗之主”（S154 D4 b）：毗阇耶密多罗自行纪年（其27年即阿泽斯73年），其后有因陀罗婆苏、因陀罗跋摩、阿湿婆跋摩与萨瑟斯，见于十七件佉卢文舍利函铭文及钱币。名义起始：90年（前90年；申科特舍利函所载弥兰陀二世之附庸毗阇耶迦密多罗）。约60年终：萨瑟斯之钱币为贵霜阎膏珍改打。' + T_A[1] + '其自身铭文。',
              one(-12, 60, 'Apraca kingdom', '阿婆罗遮王国', 'Vijayamitra\'s regnal era to Sases, until the Kushan conquest (c. 60).', '毗阇耶密多罗纪年至萨瑟斯，至贵霜征服（约60年）止。'))
B3 = list(LEGACY6) + list(ADDS.values())

# ------------------------------------------------------------------ 4. re-phasing of the legacy polities (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
rp(IG, [P(-200, -155, 'Euthydemid conquest of the north-west', '欧西德莫斯家族征服西北',
          'From Demetrius I\'s invasion of the Paropamisadae, Arachosia and Gandhāra (c. 200 BCE): the Bactrian kings Demetrius I, Agathocles, Pantaleon, Antimachus I, Apollodotus I and Demetrius II, the first bilingual coinage, until the accession of Menander I (c. 155 BCE).',
          '自德米特里一世进入帕罗帕米萨达、阿拉霍西亚与犍陀罗（约前200年）起：大夏诸王德米特里一世、阿伽托克利斯、潘塔里昂、安提马科斯一世、阿波罗多托斯一世与德米特里二世，首批双语钱币，至弥兰陀一世即位（约前155年）止。'),
        P(-155, -130, 'Reign of Menander I', '弥兰陀一世时期',
          'From the accession of Menander I (c. 155 BCE): the capital at Sāgala, the campaigns to Mathurā and the Gangetic plain, the Milindapañha, until his death (c. 130 BCE).',
          '自弥兰陀一世即位（约前155年）起：都奢羯罗，远征秣菟罗与恒河平原，《弥兰陀王问经》，至其去世（约前130年）止。'),
        P(-130, -80, 'Divided Indo-Greek kingdoms', '分立之印度-希腊诸国',
          'From the death of Menander I (c. 130 BCE): Agathokleia and Strato I, the rival houses of Antialcidas (the Heliodorus embassy to Vidiśā) and Philoxenus, the loss of Bactria to the Yuezhi, until Maues\' conquest of Gandhāra (c. 85–80 BCE).',
          '自弥兰陀一世去世（约前130年）起：阿伽托克利亚与斯特拉托一世，安提阿尔基达斯（遣赫利奥多罗斯使毗底沙）与菲洛塞诺斯两系对立，大夏失于月氏，至毛埃斯征服犍陀罗（约前85—前80年）止。'),
        P(-80, 10, 'Last Indo-Greek kings', '末代印度-希腊诸王',
          'From Maues\' conquest of Gandhāra (c. 85–80 BCE): Hermaeus in the Paropamisadae and Apollodotus II, Hippostratos and Zoilos II in the Punjab, Azes I\'s conquest of the central lands, until Rajuvula took Sāgala from Strato II and III (c. 10 CE).',
          '自毛埃斯征服犍陀罗（约前85—前80年）起：赫尔马俄斯据帕罗帕米萨达，阿波罗多托斯二世、希波斯特拉托斯与佐伊洛斯二世据旁遮普，阿泽斯一世征服中部诸地，至拉朱武拉自斯特拉托二世、三世手中夺取奢羯罗（约公元10年）止。')], src='enwiki;cliopatria')
rp(IS, [P(-85, -47, 'Kingdom of Maues and Spalirises', '毛埃斯与斯帕利里塞斯之王国',
          'From Maues\' conquest of Taxila (c. 85 BCE): Maues, Vonones and Spalirises in Gandhāra and Arachosia, until Azes I\'s conquest of the Indo-Greek central territories (c. 47 BCE).',
          '自毛埃斯攻取塔克西拉（约前85年）起：毛埃斯、沃诺奈斯与斯帕利里塞斯据犍陀罗与阿拉霍西亚，至阿泽斯一世征服印度-希腊中部诸地（约前47年）止。'),
        P(-47, 20, 'Kingdom of the Azes kings', '阿泽斯诸王之王国',
          'From Azes I\'s conquest of the Indo-Greek central territories (c. 47 BCE): the era of Azes, Azilises and Azes II, the satraps Zeionises and Kharahostes, until Gondophares I took Arachosia and Gandhāra (c. 20 CE).',
          '自阿泽斯一世征服印度-希腊中部诸地（约前47年）起：阿泽斯纪元，阿齐利塞斯与阿泽斯二世，总督泽奥尼塞斯与卡拉霍斯特斯，至冈多法勒斯一世取阿拉霍西亚与犍陀罗（约公元20年）止。')], src='enwiki;cliopatria')
rp(IP, [P(19, 46, 'Reign of Gondophares I', '冈多法勒斯一世时期',
          'From Gondophares I\'s independence from Parthia (c. 19 CE): the conquest of Arachosia, Gandhāra and the Punjab, the "king of kings" ruling through lesser dynasts (the Takht-i-Bahi inscription), until his death (c. 46).',
          '自冈多法勒斯一世脱离帕提亚自立（约公元19年）起：征服阿拉霍西亚、犍陀罗与旁遮普，“万王之王”通过诸小王统治（塔赫特巴希铭文），至其去世（约46年）止。'),
        P(46, 160, 'Later Indo-Parthian kings', '后期印度-帕提亚诸王',
          'From the death of Gondophares I (c. 46): Abdagases I, Gondophares IV Sases, Ubouzanes and Pacores, the loss of Gandhāra and the Punjab to Kujula Kadphises, until the division of the remnant into Turan and Sakastan (c. 160).',
          '自冈多法勒斯一世去世（约46年）起：阿布达加塞斯一世、冈多法勒斯四世萨瑟斯、乌布扎内斯与帕科雷斯，犍陀罗与旁遮普失于丘就却，至残余国土分为图兰与塞斯坦（约160年）止。'),
        P(160, 226, 'Kingdoms of Turan and Sakastan', '图兰与塞斯坦二国',
          'From the division of the kingdom (c. 160): the kings of Turan (Pahares) and of Sakastan (Sanabares II, Farn-Sasan), until their submission to Ardashir I (c. 226).',
          '自王国分裂（约160年）起：图兰诸王（帕哈雷斯）与塞斯坦诸王（萨纳巴雷斯二世、法尔恩·萨桑），至降于阿尔达希尔一世（约226年）止。')], src='enwiki;cliopatria')
rp(KU, [P(30, 127, 'Early Kushan Empire', '早期贵霜帝国',
          'From Kujula Kadphises\' union of the Yuezhi (c. 30): the conquest of the Paropamisadae and Gandhāra, Vima Takto\'s and Vima Kadphises\' expansion to Mathurā, the gold coinage, until the accession of Kanishka (127).',
          '自丘就却统一月氏（约30年）起：征服帕罗帕米萨达与犍陀罗，阎膏珍与阎高珍扩张至秣菟罗，金币，至迦腻色迦即位（127年）止。'),
        P(127, 230, 'Kushan Empire from Kanishka', '迦腻色迦以后之贵霜帝国',
          'From the accession of Kanishka (127): the conquest of the Gangetic plain (Rabatak), Purushapura and Mathurā, Huvishka and Vasudeva I, until the death of Vasudeva I and the Sasanian conquest of Bactria (c. 230).',
          '自迦腻色迦即位（127年）起：征服恒河平原（拉巴塔克），富楼沙与秣菟罗，胡毗色迦与婆苏提婆一世，至婆苏提婆一世去世及萨珊征服大夏（约230年）止。'),
        P(230, 375, 'Little Kushans', '小贵霜',
          'From the death of Vasudeva I and the Sasanian conquest of Bactria (c. 230): Kanishka II, Vashishka and the later kings in Gandhāra and the Punjab beside the Kushano-Sasanians, the "Daivaputra Shāhi Shāhānushāhi" of the Allahabad pillar, until the end of the line (c. 375).',
          '自婆苏提婆一世去世及萨珊征服大夏（约230年）起：迦腻色迦二世、婆什色迦及其后诸王据犍陀罗与旁遮普，与贵霜-萨珊并立，即阿拉哈巴德石柱之“天子沙希万王之王”，至该系告终（约375年）止。')], src='enwiki;cliopatria')
rp(KSH, [P(35, 124, 'Kshaharata satraps', '克沙哈拉塔诸总督',
           'The whole polity: Abhiraka, Bhūmaka and Nahapāna, the conquest of the north-western Deccan from the Satavahanas, Uṣavadāta\'s works at Nasik and Karla, until Gautamiputra Satakarni destroyed the line (c. 124).',
           '政权全期：阿毗罗迦、布玛卡与那哈帕纳，自百乘王朝夺取德干西北，乌沙伐达多于纳西克与卡尔拉之营造，至乔达弥子·娑多迦尼灭之（约124年）止。')], src='enwiki;raychaudhuri_avanti')
rp(WS, [P(78, 130, 'Early Kardamaka satraps', '早期卡尔达马卡诸总督',
          'From Chaṣṭana (Saka era 78): the satrapy of Ujjayinī, Chaṣṭana and Jayadāman (the Andhau inscriptions of year 52), until the accession of Rudradāman I (c. 130).',
          '自查斯塔纳（塞种纪元78年）起：邬阇衍那总督辖地，查斯塔纳与阇耶达曼（安道铭文，52年），至楼陀罗达曼一世即位（约130年）止。'),
        P(130, 236, 'Western Satraps from Rudradāman I', '楼陀罗达曼一世以后之西萨特拉普',
          'From the accession of Rudradāman I (c. 130): his victories over the Satavahanas and Yaudheyas and the Sudarśana lake works (Junagadh, 150), Rudrasiṃha I and Rudrasena I, until the Ābhīra Īśvaradatta took the title of great satrap (c. 236).',
          '自楼陀罗达曼一世即位（约130年）起：其击败百乘王朝与尧德耶及修善见湖（朱纳格特，150年），鲁陀罗悉哈一世与鲁陀罗犀那一世，至阿毗罗人伊湿伐罗达多自称大总督（约236年）止。'),
        P(236, 304, 'Later Kardamaka satraps', '后期卡尔达马卡诸总督',
          'From Īśvaradatta\'s usurpation (c. 236): Yaśodāman I, Vijayasena, Rudrasena II and Bhartṛdāman, until the accession of Rudrasiṃha II of a collateral branch (c. 304).',
          '自伊湿伐罗达多篡位（约236年）起：耶输达曼一世、毗阇耶犀那、鲁陀罗犀那二世与婆多罗达曼，至旁支之鲁陀罗悉哈二世即位（约304年）止。'),
        P(304, 415, 'Branch of Rudrasiṃha II', '鲁陀罗悉哈二世一支',
          'From the accession of Rudrasiṃha II (c. 304, Ph2b): rule without the title of great satrap until 348, Rudrasena III\'s restoration of it, until Chandragupta II\'s conquest (c. 415).',
          '自鲁陀罗悉哈二世即位（约304年，Ph2b）起：至348年无大总督称号，鲁陀罗犀那三世恢复之，至旃陀罗笈多二世征服（约415年）止。')], src='enwiki;cliopatria')

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row; dates disputed throughout)
USED = set()
LEG_IDS = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGACY6}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='circa', ep='circa', cert='disputed', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh,
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
BAS, KING, RAJA, MAHA, SATR, SHAH = 'title.basileus', 'title.king', 'title.raja', 'title.maharaja', 'title.satrap', 'title.shahanshah'
# Indo-Greek kings: Bopearachchi (1991) as tabulated in enwiki "Indo-Greek Kingdom" (Chronology)
LIG = ('enwiki "Indo-Greek Kingdom" (Bopearachchi 1991 chronology table)', '英文维基“印度-希腊王国”（博佩阿拉奇1991年年表）')
IGR = [('R002839', 'Demetrius I', '德米特里一世', -200, -190, 'Greco-Bactrian king who invaded the Paropamisadae and Arachosia', '入侵帕罗帕米萨达与阿拉霍西亚之希腊-大夏王'),
       ('R002840', 'Agathocles', '阿伽托克利斯', -190, -180, 'bilingual coins with Indian deities', '铸有印度神祇之双语钱币'),
       ('R002841', 'Pantaleon', '潘塔里昂', -190, -180, '', ''), ('R002842', 'Antimachus I', '安提马科斯一世', -185, -170, '', ''),
       ('R002843', 'Apollodotus I', '阿波罗多托斯一世', -180, -160, 'the first king ruling only south of the Hindu Kush', '首位仅统治兴都库什以南之王'),
       ('R002844', 'Demetrius II', '德米特里二世', -175, -170, '', ''), ('R002846', 'Antimachus II', '安提马科斯二世', -160, -155, '', ''),
       ('R002847', 'Menander I', '弥兰陀一世', -155, -130, 'Milinda of the Milindapañha; capital Sāgala', '《弥兰陀王问经》之弥兰陀；都奢羯罗'),
       ('R002850', 'Zoilos I', '佐伊洛斯一世', -130, -120, '', ''),
       ('R002851', 'Agathokleia', '阿伽托克利亚', -130, -120, 'queen, regent for her son Strato I', '王后，为其子斯特拉托一世摄政'),
       ('R002848', 'Lysias', '吕西亚斯', -120, -110, 'legacy row c. 155–130 corrected to Bopearachchi\'s 120–110', '旧数据约前155—前130年依博佩阿拉奇改为前120—前110年'),
       ('R002849', 'Strato I', '斯特拉托一世', -120, -110, 'legacy row c. 155–130 corrected to Bopearachchi\'s 120–110 (sole rule after his mother\'s regency)', '旧数据约前155—前130年依博佩阿拉奇改为前120—前110年（其母摄政后亲政）'),
       ('R002852', 'Antialcidas', '安提阿尔基达斯', -110, -100, 'sent Heliodorus to the Shunga court at Vidiśā (Besnagar pillar)', '遣赫利奥多罗斯使毗底沙之巽伽宫廷（贝斯那加尔柱）'),
       ('R002853', 'Heliokles II', '赫利奥克勒斯二世', -110, -100, '', ''), ('R002854', 'Polyxenos', '波利克塞诺斯', -100, -100, '', ''),
       ('R002855', 'Demetrius III', '德米特里三世', -100, -100, '', ''), ('R002856', 'Philoxenus', '菲洛塞诺斯', -100, -95, '', ''),
       ('R002857', 'Diomedes', '狄俄墨得斯', -95, -90, '', ''), ('R002858', 'Amyntas', '阿明塔斯', -95, -90, '', ''), ('R002859', 'Epander', '厄潘德', -95, -90, '', ''),
       ('R002860', 'Theophilos', '提奥菲洛斯', -90, -90, '', ''), ('R002861', 'Peukolaos', '珀科劳斯', -90, -90, '', ''), ('R002862', 'Thraso', '特拉索', -90, -90, '', ''),
       ('R002863', 'Nicias', '尼基亚斯', -90, -85, '', ''), ('R002864', 'Menander II', '弥兰陀二世', -90, -85, '', ''), ('R002865', 'Artemidoros', '阿耳忒弥多罗斯', -90, -85, '', ''),
       ('R002866', 'Hermaeus', '赫尔马俄斯', -90, -70, 'last king in the Paropamisadae', '帕罗帕米萨达末王'), ('R002867', 'Archebius', '阿尔凯比乌斯', -90, -70, '', ''),
       ('R002868', 'Telephos', '忒勒福斯', -75, -70, '', ''), ('R002869', 'Apollodotus II', '阿波罗多托斯二世', -75, -70, '', ''),
       ('R002870', 'Hippostratos', '希波斯特拉托斯', -65, -55, '', ''), ('R002871', 'Dionysios', '狄俄尼索斯', -65, -55, '', ''),
       ('R002872', 'Zoilos II', '佐伊洛斯二世', -55, -35, '', ''),
       ('R002873', 'Apollophanes', '阿波罗法涅斯', -55, -35, 'legacy row c. 35–25 corrected to Bopearachchi\'s 55–35', '旧数据约前35—前25年依博佩阿拉奇改为前55—前35年'),
       ('R002874', 'Strato II', '斯特拉托二世', -25, 10, 'ruled with Strato III in the eastern Punjab until Rajuvula took Sāgala', '与斯特拉托三世共治旁遮普东部，至拉朱武拉取奢羯罗'),
       ('R002875', 'Strato III', '斯特拉托三世', -25, 10, '', '')]
for rid, en, zh, s, e, xe, xz in IGR:
    R(IG, rid, en, zh, s, e, 'title.basilinna' if rid == 'R002851' else BAS, x_en=xe, x_zh=xz, lst=LIG)
d.delete_ruler('R002845', reason='Eucratides I is a Greco-Bactrian king (Bopearachchi\'s Greco-Bactrian column), the rival who took the Indo-Greek lands north of the Indus; not a ruler of this polity (S154)', source=W)
# Indo-Scythian kings (enwiki "List of Indo-Scythian dynasties and rulers"; the satraps are not kings of the polity)
LIS = ('enwiki "List of Indo-Scythian dynasties and rulers"', '英文维基“印度-斯基泰王朝与统治者列表”')
R(IS, 'R023552', 'Maues', '毛埃斯', -85, -60, KING, x_en='"great king of kings"; took Taxila', x_zh='“万王之王”；取塔克西拉', lst=LIS)
R(IS, None, 'Vonones', '沃诺奈斯', -75, -65, KING, x_en='king of Arachosia and Drangiana, with his brother Spalahores and nephew Spalagadames as viceroys', x_zh='阿拉霍西亚与德兰吉亚那之王，以其弟斯帕拉霍雷斯与侄斯帕拉加达梅斯为副王', lst=LIS)
R(IS, None, 'Spalirises', '斯帕利里塞斯', -57, -47, KING, lst=LIS)
R(IS, 'R023553', 'Azes I', '阿泽斯一世', -47, -25, KING, x_en='the Azes era (from c. 47 BCE) used in the north-west; conquered the Indo-Greek central lands', x_zh='西北通行之阿泽斯纪元（约前47年起）；征服印度-希腊中部诸地', lst=LIS)
R(IS, 'R023554', 'Azilises', '阿齐利塞斯', -25, -20, KING, x_en='legacy end c. 10 BCE corrected to enwiki\'s c. 20 BCE', x_zh='旧终年约前10年依英文维基改为约前20年', lst=LIS)
R(IS, None, 'Azes II', '阿泽斯二世', -35, -12, KING, x_en='his existence is doubted by some numismatists (Senior)', x_zh='部分钱币学家（西尼尔）质疑其存在', lst=LIS)
# Indo-Parthian kings (enwiki "Indo-Parthian kingdom", Main rulers and Turan and Sakastan)
LIP = ('enwiki "Indo-Parthian kingdom"', '英文维基“印度-帕提亚王国”')
R(IP, 'R003137', 'Gondophares I', '冈多法勒斯一世', 19, 46, SHAH, x_en='"king of kings"; the Guduvhara of the Takht-i-Bahi inscription (year 26)', x_zh='“万王之王”；塔赫特巴希铭文（26年）之古杜婆罗', lst=LIP)
R(IP, None, 'Abdagases I', '阿布达加塞斯一世', 46, '', KING, ep='unknown', x_en='nephew of Gondophares I; reigning in 50 CE (Aśpavarma reliquary); "first years CE – mid-1st century" in enwiki', x_zh='冈多法勒斯一世之侄；公元50年在位（阿湿婆跋摩舍利函）；英文维基作“公元初年至1世纪中叶”', lst=LIP)
R(IP, None, 'Gondophares IV Sases', '冈多法勒斯四世萨瑟斯', 60, '', KING, sp='floruit', ep='unknown', x_en='mid-1st century CE; an Apraca nephew of Aśpavarma who took the royal title', x_zh='1世纪中叶；阿湿婆跋摩之甥，阿婆罗遮系人，称王', lst=LIP)
R(IP, None, 'Ubouzanes', '乌布扎内斯', 80, '', KING, sp='floruit', ep='unknown', x_en='son of Orthagnes; late 1st century CE', x_zh='奥尔塔格内斯之子；1世纪后期', lst=LIP)
R(IP, None, 'Pacores', '帕科雷斯', 100, 135, KING, x_en='"late 1st century" in enwiki; Mitchiner has him followed by Sanabares c. 135', x_zh='英文维基作“1世纪后期”；米奇纳谓萨纳巴雷斯约135年继之', lst=LIP)
R(IP, None, 'Sanabares', '萨纳巴雷斯', 135, 160, KING, x_en='great king before the division (Mitchiner, cited in enwiki)', x_zh='分裂前之大王（米奇纳，英文维基引）', lst=LIP)
R(IP, None, 'Pahares I', '帕哈雷斯一世', 160, 226, KING, x_en='king of Turan after the division; Turan submitted to Ardashir I (al-Tabari)', x_zh='分裂后之图兰王；图兰降于阿尔达希尔一世（塔巴里）', lst=LIP)
R(IP, 'R003138', 'Farn-Sasan', '法尔恩·萨桑', 210, 226, KING, x_en='last king in Sakastan', x_zh='塞斯坦末王', lst=LIP)
# Kushan (enwiki "Kushan Empire", Rulers)
LKU = ('enwiki "Kushan Empire" (Rulers)', '英文维基“贵霜帝国”（统治者）')
KUR = [('R003154', 'Kujula Kadphises', '丘就却', 30, 90, 'enwiki\'s list c. 50–90, its infobox 25–85; the start kept at the span start (the union of the Yuezhi)', '英文维基列表作约50—90年，信息框作25—85年；起始取政权起始（统一月氏）'),
       ('R003155', 'Vima Takto', '阎膏珍', 90, 113, 'Soter Megas', '“大救主”'), ('R003156', 'Vima Kadphises', '阎高珍', 113, 127, '', ''),
       ('R003157', 'Kanishka the Great', '迦腻色迦', 127, 151, 'Rabatak inscription of his year 1', '其元年之拉巴塔克铭文'),
       ('R003158', 'Huvishka', '胡毗色迦', 151, 190, '', ''), ('R003159', 'Vasudeva I', '婆苏提婆一世', 190, 230, 'last great Kushan emperor', '最后之强盛贵霜帝王'),
       ('R003160', 'Kanishka II', '迦腻色迦二世', 230, 247, '', ''), ('R003161', 'Vashishka', '婆什色迦', 247, 267, '', ''),
       ('R003162', 'Kanishka III', '迦腻色迦三世', 267, 270, '', ''), ('R003163', 'Vasudeva II', '婆苏提婆二世', 270, 300, '', ''),
       ('R003164', 'Mahi', '摩醯', 300, 305, '', ''), ('R003165', 'Shaka', '释迦', 305, 335, '', ''),
       ('R003166', 'Kipunada', '吉布纳达', 335, 350, 'legacy end 375 corrected to enwiki\'s c. 350; the polity\'s end (c. 375) follows the infobox', '旧终年375依英文维基改为约350年；政权终年（约375年）从信息框')]
for rid, en, zh, s, e, xe, xz in KUR:
    R(KU, rid, en, zh, s, e, MAHA, x_en=xe, x_zh=xz, lst=LKU)
# Kshaharata and Western Satraps (enwiki "Western Satraps", List of rulers; Saka-era reading)
LWS = ('enwiki "Western Satraps" (list of rulers; years in the Saka era of 78 CE)', '英文维基“西萨特拉普”（统治者列表；年代按公元78年塞种纪元）')
R(KSH, None, 'Abhiraka', '阿毗罗迦', 35, '', SATR, sp='floruit', ep='unknown', x_en='"1st century CE"; first of the line in enwiki', x_zh='“公元1世纪”；英文维基列为该系之首', lst=LWS)
R(KSH, 'R023557', 'Bhumaka', '布玛卡', '', 119, SATR, sp='unknown', ep='circa', x_en='"?–119" in enwiki; the legacy c. 35–50 followed an early reading', x_zh='英文维基作“？—119年”；旧数据约35—50年系早期之说', lst=LWS)
R(KSH, 'R023558', 'Nahapana', '那哈帕纳', 119, 124, SATR, x_en='great satrap; dated years 41–46 (= 119–124 on the Saka-era reading; others 54–100 or earlier); destroyed by Gautamiputra Satakarni', x_zh='大总督；纪年41—46年（按塞种纪元为119—124年；另说54—100年或更早）；为乔达弥子·娑多迦尼所灭', lst=LWS, src='enwiki;raychaudhuri_avanti')
WSR = [('R023555', 'Chastana', '查斯塔纳', 78, 130, 'founder of the Kardamaka line; Tiastenes of Ptolemy at Ozene', '卡尔达马卡系之祖；托勒密所记奥泽内之Tiastenes'),
       (None, 'Jayadaman', '阇耶达曼', 130, 130, 'son of Chaṣṭana, satrap only', '查斯塔纳之子，仅为总督'),
       ('R023556', 'Rudradaman I', '楼陀罗达曼一世', 130, 150, 'Junagadh rock inscription (year 72 = 150 CE)', '朱纳格特岩铭（72年即公元150年）'),
       ('R003167', 'Damajadasri I', '达马贾达斯里一世', 170, 175, '', ''), ('R003168', 'Jivadaman', '吉瓦达曼', 178, 181, '', ''),
       ('R003169', 'Rudrasimha I', '鲁陀罗悉哈一世', 180, 188, '', ''), ('R003170', 'Rudrasimha I', '鲁陀罗悉哈一世', 191, 197, 'second reign (restored)', '第二次在位（复位）'),
       ('R003171', 'Satyadaman', '萨提亚达曼', 197, 198, '', ''), ('R003172', 'Jivadaman', '吉瓦达曼', 197, 199, 'second reign (restored)', '第二次在位（复位）'),
       ('R003173', 'Rudrasena I', '鲁陀罗犀那一世', 200, 222, '', ''), ('R003174', 'Prthivisena', '波栗湿缚犀那', 222, 222, '', ''),
       ('R003175', 'Samghadaman', '僧伽达曼', 222, 223, '', ''), ('R003176', 'Damasena', '达摩犀那', 223, 232, '', ''),
       ('R003177', 'Damajadasri II', '达马贾达斯里二世', 232, 239, '', ''), ('R003178', 'Viradaman', '毗罗达曼', 234, 238, '', ''),
       ('R003179', 'Isvaradatta', '伊湿伐罗达多', 236, 239, 'an Ābhīra who issued coins as great satrap in his own regnal years', '阿毗罗人，以自身纪年铸大总督钱币'),
       ('R003180', 'Yasodaman I', '耶输达曼一世', 239, 239, '', ''), ('R003181', 'Vijayasena', '毗阇耶犀那', 239, 250, '', ''),
       ('R003182', 'Damajadasri III', '达马贾达斯里三世', 251, 255, '', ''), ('R003183', 'Rudrasena II', '鲁陀罗犀那二世', 255, 277, '', ''),
       ('R003184', 'Visvasimha', '毗湿婆悉哈', 277, 282, '', ''), ('R003185', 'Bhartrdaman', '婆多罗达曼', 282, 295, '', ''),
       ('R003186', 'Visvasena', '毗湿婆犀那', 293, 304, '', ''), ('R003187', 'Rudrasimha II', '鲁陀罗悉哈二世', 304, 348, 'son of the satrap Jīvadāman, of a collateral branch; satrap only', '总督吉瓦达曼之子，旁支；仅为总督'),
       ('R003188', 'Yasodaman II', '耶输达曼二世', 317, 332, '', ''), ('R003189', 'Rudradaman II', '鲁陀罗达曼二世', 332, 348, '', ''),
       ('R003191', 'Rudrasena III', '鲁陀罗犀那三世', 348, 380, 'took the title of great satrap again', '恢复大总督称号'),
       ('R003192', 'Simhasena', '悉哈犀那', 380, 385, '', ''), ('R003193', 'Rudrasena IV', '鲁陀罗犀那四世', 382, 388, '', ''),
       ('R003194', 'Rudrasimha III', '鲁陀罗悉哈三世', 388, 415, 'the last satrap, overthrown by Chandragupta II', '末代总督，为旃陀罗笈多二世所灭')]
for rid, en, zh, s, e, xe, xz in WSR:
    R(WS, rid, en, zh, s, e, SATR, x_en=xe, x_zh=xz, lst=LWS)
d.delete_ruler('R003190', reason='Śrīdharavarman was a Saka general who ruled at Eran in his own name; enwiki lists him in brackets, outside the Western Satrap line (S154)', source=W)
# adds
LP = lambda t: ('enwiki "' + t + '"', '英文维基“' + t + '”')
for en, zh in [('Gomitra', '瞿密多罗'), ('Gomitra II', '瞿密多罗二世'), ('Brahmamitra', '梵密多罗'), ('Dridhamitra', '坚密多罗'), ('Suryamitra', '苏利耶密多罗'), ('Vishnumitra', '毗湿奴密多罗'), ('Satyamitra', '萨提耶密多罗')]:
    R(MIM, None, en, zh, -100, '', RAJA, sp='century', ep='unknown', x_en='coins without a title (Sonkh levels c. 150–50 BCE); order after enwiki\'s list', x_zh='无称号钱币（松赫约前150—前50年地层）；次序依英文维基列表', lst=LP('Mitra dynasty (Mathura)'), src='enwiki;srivastava_republics')
for en, zh, s in [('Agnimitra', '阿耆尼密多罗', -100), ('Brihaspatimitra', '毗诃波提密多罗', -50), ('Jyeshthamitra', '逝瑟吒密多罗', -100), ('Radhamitra', '罗陀密多罗', 1), ('Ashvaghosha', '马鸣', -50)]:
    R(MIK, None, en, zh, s, '', RAJA, sp='century', ep='unknown', x_en='known from coins; order and dates unsettled (the dynasty is given seven to twenty-five kings)' + ('; probably the "king of Magadha" of the Hāthigumphā inscription' if en == 'Brihaspatimitra' else ''),
      x_zh='见于钱币；次序与年代未定（该朝王数诸说七至二十五）' + ('；或即象窟铭文之“摩揭陀王”' if en == 'Brihaspatimitra' else ''), lst=LP('Mitra dynasty (Kosambi)'), src='enwiki;srivastava_republics')
for en, zh, s in [('Muladeva', '牟罗提婆', -150), ('Vayudeva', '伐由提婆', -100), ('Vishakhadeva', '毗舍佉提婆', -100), ('Pathadeva', '波他提婆', -100), ('Phalgudeva', '颇勒具那提婆', -50), ('Dhanadeva', '达那提婆', -50)]:
    R(DEV, None, en, zh, s, '', RAJA, sp='century', ep='unknown', x_en=('named as father in Dhanadeva\'s Ayodhyā inscription' if en == 'Phalgudeva' else '"lord of Kosala", sixth in descent from Puṣyamitra (Ayodhyā inscription)' if en == 'Dhanadeva' else 'known from coins') + '; order after Bakker\'s list in enwiki',
      x_zh=('见于达那提婆阿约提亚铭文，为其父' if en == 'Phalgudeva' else '“憍萨罗之主”，补沙密多罗之六世孙（阿约提亚铭文）' if en == 'Dhanadeva' else '见于钱币') + '；次序依英文维基所引巴克列表', lst=LP('Deva dynasty (Saketa)'), src='enwiki;srivastava_republics')
for en, zh, s in [('Shivadasa', '湿婆陀娑', -100), ('Rudradasa', '楼陀罗陀娑', -100), ('Dharaghosha', '陀罗瞿沙', -100), ('Shivaghosha', '湿婆瞿沙', -100)]:
    R(AUD, None, en, zh, s, '', RAJA, sp='century', ep='unknown', x_en='"raña" on the square copper coins (2nd–1st century BCE); order unknown' + ('; also round silver coins in the Indo-Greek style' if en == 'Dharaghosha' else ''),
      x_zh='方形铜币称“王”（前2—前1世纪）；次序不明' + ('；另铸仿印度-希腊式圆形银币' if en == 'Dharaghosha' else ''), lst=('enwiki "Audumbaras"; Handa 2022', '英文维基“优昙钵罗”；汉达2022年'), src='enwiki;handa2022')
LPA = ('enwiki "Paratarajas" (Tandon\'s chronology)', '英文维基“帕拉塔诸王”（坦登年表）')
for en, zh, s, e, xe, xz in [('Yolamira', '约拉米拉', 125, 150, 'son of Bagareva; also named on potsherds from Loralai', '巴伽雷瓦之子；亦见于洛拉莱陶片'),
                             ('Bagamira', '巴伽米拉', 150, 150, 'eldest son of Yolamira', '约拉米拉之长子'), ('Arjuna', '阿周那', 150, 160, 'second son of Yolamira', '约拉米拉之次子'),
                             ('Hvaramira', '赫瓦拉米拉', 160, 175, 'third son of Yolamira', '约拉米拉之三子'), ('Mirahvara', '米拉赫瓦拉', 175, 185, 'son of Hvaramira', '赫瓦拉米拉之子'),
                             ('Miratakhma', '米拉塔赫玛', 185, 200, 'another son of Hvaramira', '赫瓦拉米拉另一子'), ('Kozana', '科扎那', 200, 220, 'son of Bagavharna, of another line', '巴伽瓦尔纳之子，另一系'),
                             ('Bhimarjuna', '毗摩阿周那', 220, 235, 'son of Yolatakhma', '约拉塔赫玛之子'), ('Koziya', '科齐亚', 235, 265, 'son of Kozana', '科扎那之子'),
                             ('Datarvharna', '达塔尔瓦尔纳', 265, 280, 'son of a Datayola', '某达塔约拉之子'), ('Datayola II', '达塔约拉二世', 280, 300, 'son of Datarvharna; overstruck coins of Hormizd I Kushanshah', '达塔尔瓦尔纳之子；改打霍尔米兹德一世贵霜沙之钱')]:
    R(PAR, None, en, zh, s, e, RAJA, x_en=xe, x_zh=xz, lst=LPA, src='enwiki;tandon2021')
LNG = ('enwiki "Nagas of Padmavati" (Trivedi\'s tentative order)', '英文维基“帕德马瓦蒂的那伽王朝”（特里维迪之暂定次序）')
for en, zh, s, e, sp, ep, xe, xz in [('Bhima Naga', '毗摩那伽', 210, 230, 'circa', 'circa', 'probably the first to rule from Padmāvatī', '或为首位都帕德马瓦蒂之王'),
                                     ('Skanda Naga', '塞建陀那伽', 240, '', 'century', 'unknown', '', ''), ('Vasu Naga', '婆苏那伽', 250, '', 'century', 'unknown', '', ''),
                                     ('Brihaspati Naga', '毗诃波提那伽', 260, '', 'century', 'unknown', '', ''), ('Vibhu Naga', '毗菩那伽', 270, '', 'century', 'unknown', '', ''),
                                     ('Ravi Naga', '罗毗那伽', 290, '', 'century', 'unknown', '', ''),
                                     ('Bhava Naga', '婆婆那伽', 310, 335, 'circa', 'circa', 'the Bhāraśiva king whose daughter was the mother of the Vākāṭaka Rudrasena I (Chammak and Tirodi plates)', '其女为伐迦陀迦楼陀罗犀那一世之母之婆罗湿婆王（查马克与提罗迪铜版）'),
                                     ('Prabhakara Naga', '波罗诃迦罗那伽', 335, '', 'century', 'unknown', '', ''), ('Deva Naga', '提婆那伽', 340, '', 'century', 'unknown', '', ''),
                                     ('Vyaghra Naga', '毗亚伽罗那伽', 340, '', 'century', 'unknown', 'known from one coin found at Narwar', '仅见于纳尔瓦尔出土之一枚钱币'),
                                     ('Ganapati Naga', '伽那波提那伽', 350, '', 'floruit', 'unknown', 'defeated by Samudragupta (Allahabad pillar)', '为沙摩陀罗笈多所败（阿拉哈巴德石柱）')]:
    R(NAG, None, en, zh, s, e, MAHA, sp=sp, ep=ep, x_en=xe, x_zh=xz, lst=LNG)
LPN = ('enwiki "Panchala" (post-Mauryan coins)', '英文维基“般遮罗”（后孔雀时代钱币）')
R(PAN, None, 'Vangapala', '梵伽波罗', -100, '', RAJA, sp='century', ep='unknown', x_en='Śaunakāyanīputra Vaṅgapāla, grandfather of Āṣāḍhasena in the Pabhosa inscription', x_zh='帕博萨铭文中阿沙达犀那之祖父梵伽波罗', lst=LPN)
for en, zh in [('Yajnapala', '耶若波罗'), ('Damagupta', '达摩笈多'), ('Rudragupta', '楼陀罗笈多'), ('Jayagupta', '阇耶笈多'), ('Suryamitra', '苏利耶密多罗'), ('Bhanumitra', '婆奴密多罗'),
               ('Agnimitra', '阿耆尼密多罗'), ('Indramitra', '因陀罗密多罗'), ('Vishnumitra', '毗湿奴密多罗')]:
    R(PAN, None, en, zh, 1, '', RAJA, sp='century', ep='unknown', x_en='known from coins of Ahichchhatra; order unsettled' + ('; also on a clay sealing' if en == 'Damagupta' else ''),
      x_zh='见于阿希奇切特拉钱币；次序未定' + ('；亦见于封泥' if en == 'Damagupta' else ''), lst=LPN)
if not A5:
    R(PAN, None, 'Achyuta', '阿周陀', 340, 350, RAJA, x_en='last king of Ahichchhatra, defeated by Samudragupta; coins with an eight-spoked wheel', x_zh='阿希奇切特拉末王，为沙摩陀罗笈多所败；钱币有八辐轮', lst=LPN)
if A2:
    LMG = ('Epigraphia Indica 31 (Saka-era reading); Srivastava (after U. Singh)', '《印度碑铭集》第31卷（塞种纪元解读）；斯里瓦斯塔瓦（据辛格）')
    for en, zh, s, e, sp, ep, xe, xz in [('Bhadramagha', '跋陀罗摩伽', 159, 165, 'circa', 'circa', 'inscriptions of years 81–87 at Kauśāmbī and Bandhogarh', '憍赏弥与班多加尔有81—87年铭文'),
                                         ('Shivamagha', '湿婆摩伽', 170, '', 'floruit', 'unknown', 'Kosam inscription and seals at Bhita', '科萨姆铭文及比塔封泥'),
                                         ('Vaishravana', '毗舍罗婆拏', 185, '', 'floruit', 'unknown', 'inscription of year 107', '107年铭文'),
                                         ('Bhimavarman', '毗摩跋摩', 217, '', 'floruit', 'unknown', 'latest dated record of the line, year 139', '该系最晚纪年记载，139年'),
                                         ('Vijayamagha', '毗阇耶摩伽', 230, '', 'century', 'unknown', 'known from coins only', '仅见于钱币'),
                                         ('Satamagha', '娑多摩伽', 240, '', 'century', 'unknown', 'known from coins only', '仅见于钱币')]:
        R(MAG, None, en, zh, s, e, MAHA, sp=sp, ep=ep, x_en=xe, x_zh=xz, lst=LMG, src='ei31_bandhogarh;srivastava_republics')
if A3:
    LNS = ('enwiki "Northern Satraps"', '英文维基“北方总督”')
    R(NS, None, 'Rajuvula', '拉朱武拉', 10, '', SATR, sp='floruit', ep='unknown', alt_en='Ranjubula', alt_zh='兰朱布拉', x_en='great satrap, also "basileus"; took Sāgala; Mathurā lion capital', x_zh='大总督，亦称巴赛勒斯；取奢羯罗；秣菟罗狮子柱头', lst=LNS)
    R(NS, None, 'Sodasa', '苏达沙', 30, '', SATR, sp='floruit', ep='unknown', x_en='son of Rajuvula at Mathurā (Mora well and Kankali Tila inscriptions)', x_zh='拉朱武拉之子，治秣菟罗（莫拉井铭与坎卡利提拉铭文）', lst=LNS)
    R(NS, None, 'Bhadayasa', '跋陀耶舍', 30, '', KING, sp='floruit', ep='unknown', x_en='basileus in the eastern Punjab, a possible successor of Rajuvula there', x_zh='旁遮普东部之巴赛勒斯，或为拉朱武拉在该地之继承者', lst=LNS)
if not A1:
    R(KUN, None, 'Amoghabhuti', '阿目佉菩提', -100, '', MAHA, sp='century', ep='unknown', x_en='"late 2nd–1st century BCE"; coins in his name continued after his death', x_zh='“前2世纪末至前1世纪”；其名下钱币身后仍续铸', lst=LP('Kuninda kingdom'))
if not A4:
    LAP = ('enwiki "Apracharajas"', '英文维基“阿婆罗遮诸王”')
    R(APR, None, 'Vijayamitra', '毗阇耶密多罗', -2, 32, RAJA, x_en='regnal year 27 = Azes year 73 (Rukhuna reliquary)', x_zh='其27年即阿泽斯73年（鲁库纳舍利函）', lst=LAP)
    R(APR, None, 'Aspavarma', '阿湿婆跋摩', 32, 50, RAJA, x_en='enwiki 20–50; contemporary of Gondophares and Abdagases', x_zh='英文维基作20—50年；与冈多法勒斯及阿布达加塞斯同时', lst=LAP)
    R(APR, None, 'Sases', '萨瑟斯', 50, 60, RAJA, x_en='nephew of Aspavarma; independent after Abdagases I', x_zh='阿湿婆跋摩之甥；阿布达加塞斯一世后自立', lst=LAP)
LEFT = LEG_IDS - USED - {'R002845', 'R003190'}
assert not LEFT, LEFT

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY6:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def span_of(pid):
    s = d.spans(pid)[0]
    return int(s['start']), int(s['end'])
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision='circa', end_precision='circa').items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
ABS, OLI = 'gov.mon.absolute', 'gov.rep.oligarchic'
BUD, HIN, BRA, ZOR, GRK = 'rel.buddhism', 'rel.hinduism', 'rel.brahmanism', 'rel.zoroastrianism', 'rel.ancient_greek_polytheism'
GAN_L, GRE, BAC, SKT, PRK, PAR_L = 'lang.gandhari', 'lang.ancient_greek', 'lang.bactrian', 'lang.sanskrit', 'lang.shauraseni_prakrit', 'lang.parthian'
IA = 'eth.indo_aryan'
def basic(pid, gov, gnote, seats, rel, rnote, langs, eth, enote=('', ''), rcert='probable'):
    s0, e0 = span_of(pid)
    att(pid, 'government_type', gov, '', s0, e0, nen=gnote[0], nzh=gnote[1])
    for i, (seat, a, b, nen, nzh) in enumerate(seats):
        att(pid, 'capital', seat, 'seat', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert='disputed')
    att(pid, 'religion', rel, 'official', s0, e0, nen=rnote[0], nzh=rnote[1], cert=rcert)
    for i, (lang, nen, nzh) in enumerate(langs):
        att(pid, 'language', lang, 'official', s0, e0, 'true' if i == 0 else 'false', nen, nzh, cert='probable' if i == 0 else 'disputed')
    att(pid, 'ethnic_group', eth, 'ruling', s0, e0, nen=enote[0], nzh=enote[1])
MON_G = ('Hereditary kings', '世袭国王')
GAN_N = ('A gaṇa (republic) of the warrior clans, its coins issued in the people\'s name', '尚武诸氏族之伽那（共和国），以族名铸币')
BH = ('Brahmanical and popular cults (Śiva, Kārttikeya, Lakṣmī on the coins) beside Buddhism', '婆罗门教与民间信仰（钱币上之湿婆、鸠摩罗、吉祥天女），与佛教并存')
PKN = ('Middle Indo-Aryan (Prakrit) in Brāhmī on the coins', '钱币上婆罗米文之中古印度-雅利安语（俗语）')
basic(IG, ABS, ('Hellenistic kings (basileis), often several ruling side by side', '希腊化诸王（巴赛勒斯），常数王并立'),
      [('place.sagala', -155, -80, 'Sāgala, Menander\'s capital', '奢羯罗，弥兰陀之都'), ('place.sirkap', -200, 10, 'Taxila (Sirkap), the Gandhāran seat', '塔克西拉（锡尔卡普），犍陀罗驻地')],
      GRK, ('Greek cults of the ruling house, with Buddhist and Vaishnava patronage (Menander, Heliodorus)', '王室之希腊神祇崇拜，并护持佛教与毗湿奴派（弥兰陀、赫利奥多罗斯）'),
      [(GRE, 'Greek, the language of the coin obverses', '希腊语，钱币正面之语言'), (GAN_L, 'Gāndhārī in Kharoṣṭhī on the coin reverses', '钱币背面佉卢文之犍陀罗语')], 'eth.greek')
basic(IS, ABS, ('Saka kings ("great king of kings") ruling through satraps', '塞种诸王（“万王之王”），以总督统治'), [('place.sirkap', None, None, 'Taxila (Sirkap)', '塔克西拉（锡尔卡普）')],
      BUD, ('Royal and satrapal Buddhist foundations (the Taxila copper plate, reliquaries)', '王室与总督之佛教供养（塔克西拉铜版、舍利函）'),
      [(GAN_L, 'Gāndhārī in Kharoṣṭhī (inscriptions and coins)', '佉卢文犍陀罗语（铭文与钱币）'), (GRE, 'Greek on the coin obverses', '钱币正面之希腊语')], 'eth.saka')
basic(IP, ABS, ('A "king of kings" over lesser dynasts', '统辖诸小王之“万王之王”'),
      [('place.sirkap', 19, 46, 'Taxila (Sirkap), visited by Apollonius of Tyana', '塔克西拉（锡尔卡普），提亚纳的阿波罗尼乌斯曾至'), ('place.sigal', 160, 226, 'Sakastan, the remnant kingdom (seat not located)', '残余之塞斯坦王国（驻地未定）')],
      ZOR, ('Iranian royal religion; Buddhist foundations in Gandhāra (Takht-i-Bahi)', '伊朗王家宗教；犍陀罗之佛教供养（塔赫特巴希）'),
      [(GAN_L, 'Gāndhārī in Kharoṣṭhī', '佉卢文犍陀罗语'), (GRE, 'Greek on the coins', '钱币上之希腊语'), (PAR_L, 'Parthian of the ruling house', '王室之帕提亚语')], 'eth.parthian')
basic(KU, ABS, ('Emperors ("king of kings, son of god") ruling through satraps and great satraps', '帝王（“万王之王、天子”），以总督与大总督统治'),
      [('place.purushapura', 127, 375, 'Purushapura (Peshawar), Kanishka\'s capital; Mathurā a southern centre', '富楼沙（白沙瓦），迦腻色迦之都；秣菟罗为南方中心')],
      BUD, ('Kanishka\'s Buddhist patronage (the Fourth Council tradition) beside Iranian and Indian deities on the coins (Rabatak)', '迦腻色迦护持佛教（第四次结集传说），钱币上并有伊朗与印度神祇（拉巴塔克）'),
      [(BAC, 'Bactrian in Greek script, official from Kanishka (Rabatak)', '希腊字母之大夏语，迦腻色迦起为官方语言（拉巴塔克）'), (GAN_L, 'Gāndhārī and Sanskritised Prakrit in the Indian provinces', '印度诸省之犍陀罗语与梵化俗语')], 'eth.yuezhi')
att(KU, 'capital', 'place.mathura', 'secondary', 90, 230, 'false', 'Mathurā, the southern centre of Kushan rule', '秣菟罗，贵霜南方统治中心', cert='disputed')
basic(KSH, ABS, ('Saka satraps and great satraps with royal titles (rājan)', '称王（罗阇）之塞种总督与大总督'), [],
      BRA, ('Brahmanical gifts of Uṣavadāta beside Buddhist cave endowments (Nasik, Karla)', '乌沙伐达多之婆罗门施舍，并有佛教石窟布施（纳西克、卡尔拉）'),
      [(PRK, 'Prakrit inscriptions (Nasik, Karla)', '俗语铭文（纳西克、卡尔拉）')], 'eth.saka')
basic(WS, ABS, ('Hereditary great satraps and satraps (a senior and a junior ruler at once)', '世袭大总督与总督（正副二人同时在位）'),
      [('place.ujjayini', None, None, 'Ujjayinī (Ozene of Ptolemy)', '邬阇衍那（托勒密之奥泽内）')],
      HIN, ('Brahmanical royal religion (Rudradāman\'s Sanskrit prashasti), with Jain and Buddhist foundations', '婆罗门王家宗教（楼陀罗达曼梵文颂文），并有耆那教与佛教供养'),
      [(SKT, 'Sanskrit, first used for a royal inscription at Junagadh (150)', '梵语，朱纳格特（150年）首用于王家铭文'), (PRK, 'Prakrit on the coins', '钱币上之俗语')], 'eth.saka')
for pid, seat, sn in [(YAU, 'place.rohtak', ('Rohītaka (Rohtak), the chief mint', '罗希塔迦（罗塔克），主要铸币地')),
                      (MAL, 'place.malavanagara', ('Mālavanagara (Nagar near Uniara)', '摩腊婆城（乌尼亚拉附近之纳加尔）')), (ARJ, None, None)]:
    basic(pid, OLI, GAN_N, [(seat, None, None, sn[0], sn[1])] if seat else [], BRA, BH, [(PRK, PKN[0], PKN[1])], IA, rcert='disputed')
basic(AUD, OLI, ('A republic whose chiefs struck coins as "raña" (Handa: a republican state)', '其首领以“王”名铸币之共和国（汉达：共和国）'), [], BRA,
      ('Śaivism: the Mahādeva legend, the temple and trident-axe on the coins', '湿婆信仰：钱币上之“大天”铭文、神庙与三叉戟斧'), [(PRK, PKN[0], PKN[1]), (GAN_L, 'Kharoṣṭhī legends on the reverses', '背面之佉卢文铭文')], IA, rcert='disputed')
for pid, seat, sn, gn in [(MIM, 'place.mathura', ('Mathurā', '秣菟罗'), MON_G), (MIK, 'place.kosambi', ('Kauśāmbī', '憍赏弥'), MON_G),
                          (DEV, 'place.saketa', ('Sāketa (Ayodhyā)', '萨凯塔（阿约提亚）'), ('Hereditary kings ("lord of Kosala")', '世袭国王（“憍萨罗之主”）')),
                          (PAN, 'place.ahichchhatra', ('Ahichchhatra', '阿希奇切特拉'), MON_G), (NAG, 'place.padmavati', ('Padmāvatī (Pawaya)', '帕德马瓦蒂（帕瓦亚）'), MON_G)]:
    basic(pid, ABS, gn, [(seat, None, None, sn[0], sn[1])], BRA, BH, [(PRK if pid != NAG else SKT, PKN[0] if pid != NAG else 'Sanskrit coin legends', PKN[1] if pid != NAG else '梵语钱铭')], IA, rcert='disputed')
basic(PAR, ABS, MON_G, [('place.loralai', None, None, 'Loralai, the find area of the coins (seat not identified)', '洛拉莱，钱币出土地区（驻地未定）')], ZOR,
      ('Mithra in the kings\' names; Yolamira\'s potsherds record gifts to Buddhist monks', '王名中之密特拉；约拉米拉陶片载其施予佛教僧人'), [(PRK, 'Brāhmī legends of the early kings', '早期诸王之婆罗米文钱铭'), (GAN_L, 'Kharoṣṭhī legends of the later lines', '后期诸系之佉卢文钱铭')], 'eth.iranian_peoples', rcert='disputed')
if A2:
    basic(MAG, ABS, MON_G, [('place.kosambi', None, None, 'Kauśāmbī', '憍赏弥')], BRA, BH, [(SKT, 'Sanskrit inscriptions at Kauśāmbī', '憍赏弥之梵语铭文')], IA, rcert='disputed')
if A3:
    basic(NS, ABS, ('Hereditary great satraps using the royal title', '使用王号之世袭大总督'), [('place.mathura', None, None, 'Mathurā', '秣菟罗')], BUD,
          ('Buddhist and Jain foundations (the lion capital; Kankali Tila)', '佛教与耆那教供养（狮子柱头；坎卡利提拉）'), [(GAN_L, 'Kharoṣṭhī Gāndhārī of the lion capital', '狮子柱头之佉卢文犍陀罗语'), (SKT, 'early Sanskrit inscriptions of Śoḍāsa', '苏达沙之早期梵语铭文')], 'eth.saka')
if not A1:
    basic(KUN, OLI, ('A saṅgha with kings (Pāṇini; Amoghabhūti\'s coins)', '有王之僧伽（波你尼；阿目佉菩提钱币）'), [], BRA, BH, [(PRK, PKN[0], PKN[1])], IA, rcert='disputed')
    basic(TRI, OLI, ('A janapada confederacy (Pāṇini)', '国家联盟（波你尼）'), [], BRA, BH, [(PRK, PKN[0], PKN[1])], IA, rcert='disputed')
if not A4:
    basic(APR, ABS, MON_G, [], BUD, ('Buddhist reliquary foundations', '佛教舍利供养'), [(GAN_L, 'Kharoṣṭhī Gāndhārī', '佉卢文犍陀罗语')], 'eth.saka')

for voc, tid in (('ethnic_groups', 'eth.scythian'), ('languages', 'lang.scythian')):
    if not any(r['value_id'] == tid for r in d.t['polity_attributes']):
        d.delete_term(voc, tid, reason='no longer used: the Saka rulers are eth.saka and wrote Gāndhārī, Greek and Prakrit (S154)', source=W)

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
POPN = ('Population: estimate from an assumed density (order of magnitude; every credible value gives the same grade, D11).', '人口：按假定密度估计（数量级；一切可信数值所得等级相同，D11）。')
def J(a, y, nen, nzh, p):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + POPN[0], '面积：' + nzh + '（推算；数量级）。' + POPN[1])
def G(a, y, snap, p):
    return (a, y, 'gis', 'cliopatria', 'disputed', p, y, 'estimate', W, 'disputed', f'Area: Cliopatria polygon {snap}, {a} thousand km². ' + POPN[0], f'面积：Cliopatria {snap}多边形，{a}千平方公里。' + POPN[1])
TABLE = {
 IG: [J(460, -180, 'the Paropamisadae, Arachosia, Gandhāra and the western Punjab', '帕罗帕米萨达、阿拉霍西亚、犍陀罗与旁遮普西部', 5.0), J(700, -140, 'Menander\'s realm from the Paropamisadae to the eastern Punjab (Cliopatria 785 thousand km² in 126 BCE, after his death)', '弥兰陀自帕罗帕米萨达至旁遮普东部之疆域（Cliopatria前126年即其身后为78.5万平方公里）', 7.0), G(785, -126, '126–111 BCE', 8.0), G(439, -80, '87–78 BCE', 4.5)],
 IS: [J(420, -70, 'Gandhāra, Taxila and Arachosia under Maues and Spalirises (Cliopatria\'s Saka polygon also counts the satrapies)', '毛埃斯与斯帕利里塞斯治下之犍陀罗、塔克西拉与阿拉霍西亚（Cliopatria塞种多边形兼计诸总督辖地）', 4.2), J(620, -30, 'the Azes kingdom of Gandhāra, the Punjab and Arachosia', '阿泽斯诸王之犍陀罗、旁遮普与阿拉霍西亚', 6.2)],
 IP: [G(487, 20, '1–42 CE', 5.0), J(350, 80, 'Arachosia, Sakastan and Sindh after the loss of Gandhāra', '失犍陀罗后之阿拉霍西亚、塞斯坦与信德', 3.4), J(250, 180, 'the kingdoms of Turan and Sakastan', '图兰与塞斯坦二国', 1.6)],
 KU: [G(1972, 120, '117–126 CE', 15.0), G(2267, 140, '127–153 CE', 20.0), G(1241, 240, '238–259 CE (Eastern Kushans)', 8.0)],
 KSH: [G(327, 110, '106–126 CE (labelled Western Satraps)', 4.0)],
 WS: [G(328, 100, '91–105 CE', 3.9), G(617, 140, '127–153 CE', 7.0), G(842, 290, '270–305 CE', 8.2), G(782, 320, '306–346 CE', 7.5)],
 YAU: [J(60, 1, 'the Yaudheya country of Haryana and the eastern Punjab', '哈里亚纳与旁遮普东部之尧德耶地区', 1.3), G(221, 350, '347–372 CE', 2.5)],
 MAL: [J(25, 1, 'the Mālava country round Mālavanagara in north-eastern Rajasthan', '拉贾斯坦东北摩腊婆城周围之摩腊婆地区', 0.55), J(42, 250, 'the Mālavas of Rajasthan and western Malwa', '拉贾斯坦与摩腊婆西部之摩腊婆人', 0.8)],
 ARJ: [J(15, 100, 'the Ārjunāyana country between Agra, Mathurā and southern Haryana', '阿格拉、秣菟罗与哈里亚纳南部之间之阿周那耶那地区', 0.32)],
 AUD: [J(12, -100, 'the Pathankot plain and the Kangra hills', '帕坦科特平原与冈格拉山地', 0.25)],
 MIM: [J(15, -100, 'the Mathurā country', '秣菟罗地区', 0.45)],
 MIK: [J(30, -50, 'Vatsa round Kauśāmbī (the hegemony over Magadha not counted)', '憍赏弥周围之跋蹉（对摩揭陀之霸权不计）', 0.92)],
 DEV: [J(25, -100, 'Kosala round Sāketa', '萨凯塔周围之憍萨罗', 0.75)],
 PAR: [J(60, 150, 'the Loralai–Zhob region of Baluchistan', '俾路支洛拉莱—佐布地区', 0.4), J(55, 250, 'the Pārata country after 200', '200年后之帕拉塔地区', 0.35)],
 NAG: [J(70, 330, 'Padmāvatī, Mathurā and Vidiśā', '帕德马瓦蒂、秣菟罗与毗底沙', 1.5)],
 PAN: [J(35, 1, 'northern Pañcāla round Ahichchhatra', '阿希奇切特拉周围之北般遮罗', 1.0)],
}
if A2: TABLE[MAG] = [J(38, 190, 'Vatsa and Baghelkhand (Kauśāmbī to Bandhogarh)', '跋蹉与巴盖尔坎德（憍赏弥至班多加尔）', 0.8)]
if A3: TABLE[NS] = [J(40, 30, 'Mathurā and the eastern Punjab', '秣菟罗与旁遮普东部', 1.1)]
if not A1:
    TABLE[KUN] = [J(15, 1, 'the Sutlej–Yamunā hills', '萨特莱杰河—亚穆纳河山地', 0.2)]
    TABLE[TRI] = [J(20, 1, 'the Jalandhar Doab and Kangra', '贾朗达尔河间地与冈格拉', 0.42)]
if not A4: TABLE[APR] = [J(16, 20, 'Bajaur and parts of Gandhāra', '巴焦尔及犍陀罗部分地区', 0.32)]
for pid in B3:
    rows = ph_rows(pid)
    assert len(rows) == len(TABLE[pid]), (pid, rows)
    for (sid, s, e), v in zip(rows, TABLE[pid]):
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=W)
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
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = []
    for pid, role, mark in links:
        if not pid or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    if not any(p in B3 for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'disputed'); kw.setdefault('start_precision', 'circa'); kw.setdefault('end_precision', 'circa')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
G_ = lambda k: ADDS.get(k)
EVS = []
EVS.append(ev('Demetrius I\'s invasion of India', '德米特里一世入侵印度', 'evt.invasion', -200, -200, [(IG, 'party', 'start')],
              'The Greco-Bactrian king Demetrius I crossed the Hindu Kush and took the Paropamisadae, Arachosia and Gandhāra after the fall of Maurya rule in the north-west.',
              '希腊-大夏王德米特里一世于孔雀统治在西北瓦解后越兴都库什，取帕罗帕米萨达、阿拉霍西亚与犍陀罗。'))
EVS.append(ev('Maues\' conquest of Gandhāra', '毛埃斯征服犍陀罗', 'evt.invasion', -85, -80, [(IS, 'party', 'start'), (IG, 'party', 'phase')],
              'The Saka king Maues took Taxila and Gandhāra from the Indo-Greeks (the Taxila copper plate of year 78 names him as great king).',
              '塞种王毛埃斯自印度-希腊人手中夺取塔克西拉与犍陀罗（78年之塔克西拉铜版称其为大王）。'))
EVS.append(ev('Azes I\'s conquest of the Indo-Greek central territories', '阿泽斯一世征服印度-希腊中部诸地', 'evt.invasion', -48, -47, [(IS, 'party', 'phase'), (IG, 'party', '')],
              'Azes I took the remaining Indo-Greek lands of Gandhāra and the western Punjab; his accession began the Azes (later Vikrama) era used in the north-west.',
              '阿泽斯一世夺取犍陀罗与旁遮普西部残余之印度-希腊领土；其即位开启西北通行之阿泽斯纪元。'))
EVS.append(ev('Rajuvula\'s conquest of the last Indo-Greek kingdom', '拉朱武拉征服末代印度-希腊王国', 'evt.invasion', 10, 10, [(IG, 'party', 'end'), (G_('NS'), 'party', 'start')],
              'The Saka great satrap Rajuvula took Sāgala, the capital of Strato II and Strato III in the eastern Punjab, ending Greek rule in India; Strato\'s coin designs were imitated in Rajuvula\'s issues.',
              '塞种大总督拉朱武拉攻取旁遮普东部斯特拉托二世、三世之都奢羯罗，希腊人在印度之统治告终；拉朱武拉钱币仿斯特拉托之样式。'))
EVS.append(ev('Gondophares I\'s conquest of Arachosia and Gandhāra', '冈多法勒斯一世征服阿拉霍西亚与犍陀罗', 'evt.invasion', 19, 20, [(IP, 'party', 'start'), (IS, 'party', 'end')],
              'Gondophares I, governor of Drangiana, threw off Parthian rule and took Arachosia, Gandhāra and the Punjab from the Saka kings and satraps.',
              '德兰吉亚那总督冈多法勒斯一世脱离帕提亚统治，自塞种诸王与总督手中夺取阿拉霍西亚、犍陀罗与旁遮普。'))
EVS.append(ev('Kujula Kadphises\' conquest of the Indo-Parthian north', '丘就却征服印度-帕提亚北部', 'evt.invasion', 46, 60, [(KU, 'party', ''), (IP, 'party', 'phase'), (G_('APR'), 'party', 'end')],
              'The Kushan Kujula Kadphises took the Kabul valley, Gandhāra and Taxila from the successors of Gondophares I (Hou Hanshu: the conquest of Gaofu and Puda).',
              '贵霜丘就却自�冈多法勒斯一世之继承者手中夺取喀布尔河谷、犍陀罗与塔克西拉（《后汉书》：取高附、濮达）。'))
EVS.append(ev('Kushan conquest of Mathurā', '贵霜征服秣菟罗', 'evt.invasion', 90, 90, [(KU, 'party', ''), (G_('NS'), 'party', 'end')],
              'Vima Takto and Vima Kadphises extended Kushan rule to Mathurā; the later satraps there served the Kushans (Kharapallana and Vanaspara under Kanishka).',
              '阎膏珍与阎高珍将贵霜统治扩展至秣菟罗；此后当地总督为贵霜效力（迦腻色迦时之伽罗波腊那与伐那斯波罗）。'))
EVS.append(ev('Kanishka\'s conquests in the Gangetic plain', '迦腻色迦征服恒河平原', 'evt.invasion', 127, 127, [(KU, 'party', ''), (MIK, 'party', 'end'), (PAN if A5 else None, 'affected', 'end')],
              'Kanishka\'s Rabatak inscription states that in his first year his rule reached Sāketa, Kauśāmbī, Pāṭaliputra and Śrī-Champā; Kushan inscriptions of his early years follow at Kauśāmbī and Sarnath.',
              '迦腻色迦拉巴塔克铭文载其元年统治已及萨凯塔、憍赏弥、华氏城与室利瞻波；其早年之贵霜铭文见于憍赏弥与鹿野苑。'))
EVS.append(ev('Uṣavadāta\'s relief of the Uttamabhadras', '乌沙伐达多解乌塔马跋陀罗之围', 'evt.war', 120, 120, [(KSH, 'party', ''), (MAL, 'party', 'phase')],
              'Nahapāna\'s son-in-law and viceroy Uṣavadāta marched to relieve the Uttamabhadras besieged by the Mālavas, who fled at his approach (Nasik cave inscription).',
              '那哈帕纳之婿兼总督乌沙伐达多往救为摩腊婆所围之乌塔马跋陀罗，摩腊婆闻风而逃（纳西克石窟铭文）。'))
EVS.append(ev('Rudradāman I\'s war with the Yaudheyas', '楼陀罗达曼一世与尧德耶之战', 'evt.war', 150, 150, [(WS, 'party', ''), (YAU, 'party', 'phase')],
              'The Junagadh rock inscription (year 72 = 150 CE) says Rudradāman "forcibly destroyed the Yaudheyas, who were loath to submit, proud of their title of heroes among all Kshatriyas".',
              '朱纳格特岩铭（72年即公元150年）载楼陀罗达曼“以力摧毁不肯臣服、以刹帝利英雄之号自豪之尧德耶”。'))
EVS.append(ev('Ardashir I\'s eastern campaigns', '阿尔达希尔一世东征', 'evt.invasion', 226, 230, [(IP, 'party', 'end'), (KU, 'affected', 'phase')],
              'After founding the Sasanian Empire, Ardashir I marched east; the kings of the Kushans, of Turan and of Makran sent envoys with their submission (al-Tabari), and Bactria passed to the Kushano-Sasanian kings.',
              '阿尔达希尔一世建萨珊帝国后东征；贵霜、图兰与马克兰诸王遣使请降（塔巴里），大夏归于贵霜-萨珊诸王。'))
EVS.append(ev('Samudragupta\'s conquests and the submission of the frontier peoples', '沙摩陀罗笈多之征服与边疆诸族之臣服', 'evt.war', 340, 350,
              [(NAG, 'party', 'end'), (YAU, 'party', 'end'), (MAL, 'party', 'end'), (ARJ, 'party', 'end'), (None if A5 else PAN, 'party', 'end'), (KU, 'affected', '')],
              'The Allahabad pillar inscription lists Gaṇapati Nāga and Achyuta among the kings of Āryāvarta uprooted by Samudragupta, and the Mālavas, Ārjunāyanas, Yaudheyas and other frontier peoples among those who paid him tribute, obeyed his orders and came to do homage; the Daivaputra Shāhi Shāhānushāhi offered service.',
              '阿拉哈巴德石柱铭文列伽那波提那伽与阿周陀为沙摩陀罗笈多所灭之雅利安伐尔多诸王，又列摩腊婆、阿周那耶那、尧德耶等边疆诸族为向其纳贡、奉命并来朝之族；天子沙希万王之王亦表臣服。', src='enwiki'))
EVS.append(ev('Chandragupta II\'s conquest of the Western Satraps', '旃陀罗笈多二世征服西萨特拉普', 'evt.invasion', 400, 415, [(WS, 'party', 'end')],
              'Chandragupta II overthrew Rudrasiṃha III and annexed Gujarat, Saurashtra and Malwa, the Gupta silver coinage taking over the Satrap types.',
              '旃陀罗笈多二世推翻鲁陀罗悉哈三世，吞并古吉拉特、苏拉什特拉与摩腊婆，笈多银币沿用总督钱币之样式。'))
EVS.append(ev('Saka conquest of Mathurā', '塞种征服秣菟罗', 'evt.invasion', -60, -60, [(MIM, 'party', 'end')],
              'Saka satraps (Hagāmaṣa and Hagāna, later Rajuvula) took Mathurā from the local Mitra and Datta kings; their coins follow the Mitra issues in the Sonkh levels.',
              '塞种总督（哈伽摩沙与哈伽那，其后拉朱武拉）自当地密多罗与达多诸王手中夺取秣菟罗；松赫地层中其钱币继密多罗钱币之后。'))
EVS = [x for x in EVS if x]
d.link_event('E01722', KSH, 'party', 'end', source='enwiki;raychaudhuri_avanti')   # Gautamiputra's victory (S153); no-op if already linked
d.link_event('E01723', WS, 'party', '', source=W)
d.link_event('E01721', KSH, 'party', '', source=W)

# ------------------------------------------------------------------ 9. exclusions (§2a; S151 records and the switches)
def X(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
X('Oḍirājas (Swat)', '乌苌诸王（斯瓦特）', 1, 100, 'i5_v3', IS,
  'Local Buddhist kings of Oḍi in Swat known from three reliquary inscriptions of Ajidasena, Varmasena and Senavarma (regnal years 4, 5 and 14; c. 9–39 CE in Baums\' reading), allied by marriage with the Apracharājas; no war, treaty or coinage of their own, under Saka, Parthian and Kushan overlords (I5 V3) (S151 C039, recorded in S154)',
  '斯瓦特乌苌之地方佛教诸王，见于阿耆陀犀那、跋摩犀那与犀那跋摩三件舍利函铭文（在位4、5、14年；鲍姆斯定为约公元9—39年），与阿婆罗遮诸王联姻；无自主之战争、条约或钱币，先后从属塞种、帕提亚与贵霜（I5 V3）（S151 C039，S154记录）', 'enwiki')
X('Other coin names (Vṛṣṇi, Agrodaka, Uddehika, Śibi of Madhyamikā, Rājanya, Mahiṣmatī)', '其他钱币名号（苾湿尼、阿格罗达卡、乌德希卡、中城尸毗、罗阇尼耶、摩酰湿摩蒂）', -200, 200, 'i4', None,
  'Single coin series in the name of a people or town, without a named ruler, a second series or an inscription naming the state: fail R4 (a) (I4, as T-C7) (S151 C040, recorded in S154)',
  '以族名或城名铸造之单一钱币系列，无统治者之名、第二系列或载其国名之铭文：不合R4 (a)（I4，同T-C7）（S151 C040，S154记录）')
if A1:
    X('Kuninda kingdom', '库宁达王国', -150, 300, 'i4', None,
      'The Kuṇindas of the Sutlej–Yamunā hills: coins of one named king, Amoghabhūti (continued after his death), and a later Chatreśvara (Śiva) series; no contemporary inscription names the people (Ptolemy and Pāṇini are literary). Fails R4 (a) both as a kingdom (one named ruler) and as a gaṇa (no inscription) (S154 D1 a; S151 C028)',
      '萨特莱杰河—亚穆纳河山地之库宁达：仅一位有名之王阿目佉菩提之钱币（身后续铸）及后期遮多罗湿婆罗（湿婆）系列；无同时代铭文载其族名（托勒密与波你尼为文献）。无论作王国（仅一王）或伽那（无铭文）均不合R4 (a)（S154 D1 a；S151 C028）', 'enwiki')
    X('Trigarta (coin janapada)', '三穴国（钱币之国）', -150, 100, 'i4', None,
      'Coins "Trakata janapadasa" of the Jalandhar Doab after the Indo-Greek retreat: one series in the janapada\'s name, no ruler and no inscription naming it (Pāṇini is literary); fails R4 (a) (S154 D1 a; S151 C031)',
      '印度-希腊退却后贾朗达尔河间地之“三穴国”钱币：以国名铸造之单一系列，无统治者，亦无载其名之铭文（波你尼为文献）；不合R4 (a)（S154 D1 a；S151 C031）', 'enwiki')
if not A2:
    X('Magha dynasty (Kauśāmbī)', '摩伽王朝（憍赏弥）', 155, 260, 'defer', None,
      'Magha kings of Kauśāmbī (Bhadramagha, Śivamagha, Vaiśravaṇa, Bhīmavarman) with coins and inscriptions dated in an era read as Saka (159–217 CE, Epigraphia Indica 31) or Kanishka (208–266): passes R4 (a), but deferred to B4 (S154 D2 b) until the era is settled',
      '憍赏弥之摩伽诸王（跋陀罗摩伽、湿婆摩伽、毗舍罗婆拏、毗摩跋摩），有钱币及以某纪元纪年之铭文，或解为塞种纪元（公元159—217年，《印度碑铭集》第31卷）或迦腻色迦纪元（208—266年）：合R4 (a)，然待纪元确定，延至B4（S154 D2 b）', 'ei31_bandhogarh')
if not A3:
    X('Northern Satraps (Mathurā)', '北方总督（秣菟罗）', -60, 130, 'i5_v3', IS,
      'Saka satraps and great satraps of Mathurā (Hagāmaṣa, Hagāna, Rajuvula, Śoḍāsa, later Kharapallana and Vanaspara): officers of the Indo-Scythian kings and then of the Kushans; Rajuvula\'s royal title and conquest of Sāgala read as acts within the Saka realm (I5 V3) (S154 D3 b; S151 C035)',
      '秣菟罗之塞种总督与大总督（哈伽摩沙、哈伽那、拉朱武拉、苏达沙，其后伽罗波腊那与伐那斯波罗）：先为印度-斯基泰诸王、后为贵霜之官；拉朱武拉之王号与攻取奢羯罗视为塞种疆域内之举（I5 V3）（S154 D3 b；S151 C035）')
if A4:
    X('Apracharājas (Bajaur)', '阿婆罗遮诸王（巴焦尔）', -12, 60, 'i5_v3', IS,
      'Apraca kings of Bajaur, "lords of Gandhāra" (Vijayamitra, Indravasu, Indravarma, Aśpavarma, Sases), known from seventeen reliquary inscriptions and coins; Vijayamitra reckoned his own regnal years, but the founder was a vassal of Menander II and the later kings appear with Indo-Scythian and Indo-Parthian overlords, with no war or treaty of their own (I5 V3, as the Oḍirājas) (S154 D4 a; S151 C038)',
      '巴焦尔之阿婆罗遮诸王，“犍陀罗之主”（毗阇耶密多罗、因陀罗婆苏、因陀罗跋摩、阿湿婆跋摩、萨瑟斯），见于十七件舍利函铭文及钱币；毗阇耶密多罗自行纪年，然始祖为弥兰陀二世之附庸，后期诸王从属印度-斯基泰与印度-帕提亚，无自主之战争或条约（I5 V3，同乌苌诸王）（S154 D4 a；S151 C038）')

# ------------------------------------------------------------------ 10. flags (§7c, strict; rows in notes/review/S3-G04-flag-check.csv): none attested
# ------------------------------------------------------------------ 11. administrations (W10): none (the land passes between polities in the data; satrapies count to their rulers, §7b)

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, checked 2026-11-14)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(IG, 'Indo-Greeks', 'same', 'Q215643', 'Snapshots 126 BCE–13 CE (785 to 73 thousand km²); this polity starts c. 200 BCE (date_check)', '快照前126—公元13年（78.5万至7.3万平方公里）；本政权始于约前200年（date_check）')
CW(IS, 'Indo-Scythians', 'contains', 'Q240123', 'Snapshots 144 BCE–282 CE (to 1.5 million km²): all Saka rule, including the satrapies kept as separate polities; this polity is c. 85 BCE–20 CE (date_check)', '快照前144—公元282年（至150万平方公里）：全部塞种统治，含另列之诸总督政权；本政权为约前85—公元20年（date_check）')
CW(IP, 'Indo-Parthians', 'same', 'Q1255614', 'Snapshots 1–90 CE (487 thousand km²); this polity is c. 19–226 (date_check)', '快照公元1—90年（48.7万平方公里）；本政权为约19—226年（date_check）')
CW(KU, 'Kushan Empire', 'same', 'Q25979', 'Snapshots 43–237 (458 thousand to 2.27 million km²); continued by "Eastern Kushans" (238–346) and "Western Kushans" (238–259); this polity is c. 30–375 (date_check)', '快照43—237年（45.8万至227万平方公里）；其后为“东贵霜”（238—346年）与“西贵霜”（238—259年）；本政权为约30—375年（date_check）')
CW(WS, 'Western Satraps', 'contains', 'Q2086608', 'Snapshots 43–409 (327–842 thousand km²): both lines; the Kshaharatas (to 124) are a separate polity', '快照43—409年（32.7万至84.2万平方公里）：含两系；克沙哈拉塔（至124年）另为政权')
CW(YAU, 'Yaudheya Republic', 'same', 'Q8050331', 'Snapshots 306–377 (221 thousand km²); this polity starts c. 150 BCE and ends c. 350 (date_check)', '快照306—377年（22.1万平方公里）；本政权始于约前150年、约350年终（date_check）')

# ------------------------------------------------------------------ 13. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #7 Maurya Empire
def g(grade_, en, zh):
    return (grade_, en, zh)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = le('C', 'ordinary for the region.', '本地区一般水平。')
T_LE = le('C', 'standard technology of the time.', '当时通行技术。')
def coin(econ, cult, gov, mil=None):
    return CC(econ, mil or le('C', 'no campaigns of its own recorded.', '无自主征战之记载。'), cult, T_LE, gov, ORD)
GREB = g('B', 'Hellenistic city planning at Sirkap and fine die-cut portrait coinage.', '锡尔卡普希腊化城市规划与精美肖像钱币。')
RT = {}
RT[IG] = [CC(g('B', 'Bilingual silver and copper coinage on the Attic and Indian standards; trade on the northern road.', '阿提卡与印度标准之双语银铜币；北道贸易。'),
             g('B', 'Conquered the Paropamisadae, Arachosia and Gandhāra.', '征服帕罗帕米萨达、阿拉霍西亚与犍陀罗。'),
             g('B', 'Greek, Indian and Buddhist imagery combined on the coins.', '钱币融合希腊、印度与佛教图像。'), GREB,
             le('C', 'kings ruling through governors; several rulers at once.', '诸王以总督统治；常数王并立。'), ORD),
          CC(g('B', 'Wide circulation of Menander\'s coinage; Sāgala a trading city (Milindapañha).', '弥兰陀钱币流通甚广；奢羯罗为商城（《弥兰陀王问经》）。'),
             g('B', 'Menander\'s campaigns reached Mathurā and the Gangetic plain (Yuga Purāṇa, Strabo).', '弥兰陀远征及秣菟罗与恒河平原（《时代往世书》、斯特拉波）。'),
             g('A', 'The Milindapañha dialogue; patronage of Buddhism and the Gandhāran synthesis.', '《弥兰陀王问经》；护持佛教与犍陀罗融合文化。'), GREB,
             g('B', 'A consolidated kingdom from the Paropamisadae to the eastern Punjab.', '自帕罗帕米萨达至旁遮普东部之统一王国。'), ORD),
          CC(g('B', 'Abundant coinage of many kings; trade with the Shunga lands.', '诸王钱币丰富；与巽伽地区通商。'),
             g('C', 'Wars between rival houses; Bactria lost to the Yuezhi.', '敌对王系相争；大夏失于月氏。'),
             g('B', 'Heliodorus\' Garuḍa pillar at Vidiśā: Greek devotion to Vāsudeva.', '毗底沙赫利奥多罗斯金翅鸟柱：希腊人信奉婆薮天。'), GREB,
             g('C', 'Divided rule among rival houses.', '敌对王系分治。'), ORD),
          CC(g('C', 'Debased silver and square bronze coinage of the last kings.', '末代诸王之贬值银币与方形青铜币。'),
             g('C', 'Lost Gandhāra and the central lands to the Sakas.', '犍陀罗与中部诸地失于塞种。'),
             g('B', 'Greek-legend coinage carried into the Saka and Kushan series.', '希腊铭文钱币为塞种与贵霜所承袭。'), T_LE,
             g('C', 'Small kingdoms in the Punjab.', '旁遮普诸小王国。'), ORD)]
RT[IS] = [CC(g('B', 'Large Saka silver coinage of the Gandhāran mints.', '犍陀罗诸铸币厂之大量塞种银币。'), g('B', 'Conquest of Taxila and Gandhāra.', '征服塔克西拉与犍陀罗。'),
             le('C', 'Indo-Greek coin designs continued.', '沿用印度-希腊钱币样式。'), T_LE, g('C', 'Great king over satraps.', '大王统辖诸总督。'), ORD),
          CC(g('B', 'The Azes coinage, the main currency of the north-west.', '阿泽斯钱币为西北主要货币。'), g('B', 'Conquest of the Indo-Greek central territories.', '征服印度-希腊中部诸地。'),
             g('B', 'The Azes era; Buddhist reliquaries and stone palettes (Bimaran casket).', '阿泽斯纪元；佛教舍利函与石盘（比马兰舍利函）。'), g('C', 'Sirkap rebuilt; stone palettes.', '重建锡尔卡普；石盘。'),
             g('C', 'Satrapies under a great king.', '大王之下设总督辖地。'), ORD)]
RT[IP] = [CC(g('B', 'Silver and copper coinage across Arachosia, Gandhāra and Sindh.', '遍及阿拉霍西亚、犍陀罗与信德之银铜币。'), g('B', 'Took Arachosia, Gandhāra and the Punjab from the Sakas.', '自塞种取阿拉霍西亚、犍陀罗与旁遮普。'),
             g('B', 'Takht-i-Bahi and Gandhāran Buddhist art; Apollonius at Taxila.', '塔赫特巴希与犍陀罗佛教艺术；阿波罗尼乌斯访塔克西拉。'), g('C', 'Sirkap\'s Parthian-period buildings.', '锡尔卡普帕提亚时期建筑。'),
             g('C', 'A loose "king of kings" over local dynasts.', '松散之“万王之王”统辖地方诸王。'), ORD),
          CC(g('C', 'Fragmented coinage of rival kings.', '敌对诸王之分散钱币。'), g('C', 'Lost the Indian provinces to the Kushans.', '印度诸省失于贵霜。'),
             le('C', 'little recorded.', '记载甚少。'), T_LE, g('C', 'Rival kings in Arachosia, Sakastan and Sindh.', '阿拉霍西亚、塞斯坦与信德诸王对立。'), ORD),
          CC(le('C', 'local coinage of Turan and Sakastan.', '图兰与塞斯坦之地方钱币。'), le('C', 'submitted to Ardashir I.', '降于阿尔达希尔一世。'),
             le('C', 'little recorded.', '记载甚少。'), T_LE, g('C', 'Two remnant kingdoms.', '两个残余王国。'), ORD)]
RT[KU] = [CC(g('A', 'Gold coinage from Vima Kadphises; control of the Silk Road and the Indo-Roman trade.', '阎高珍起铸金币；控制丝绸之路与印度—罗马贸易。'),
             g('A', 'Conquests from Bactria to Gandhāra and Mathurā.', '自大夏至犍陀罗与秣菟罗之征服。'), g('B', 'Royal dynastic cult and portrait statues (Mat).', '王朝祭祀与王像（马特）。'),
             g('B', 'Gold minting and the dynastic shrines.', '金币铸造与王朝神殿。'), g('B', 'An empire ruled through satraps and great satraps.', '以总督与大总督统治之帝国。'), ORD),
          CC(g('A', 'Gold dinara coinage; Silk Road and Indian Ocean trade at their height.', '金第纳尔钱币；丝绸之路与印度洋贸易极盛。'),
             g('A', 'Kanishka\'s conquest of the Gangetic plain; wars in the Tarim basin.', '迦腻色迦征服恒河平原；塔里木盆地之战。'),
             g('A', 'Gandhāra and Mathurā schools of art; Mahāyāna Buddhism spread to China.', '犍陀罗与秣菟罗艺术流派；大乘佛教传入中国。'),
             g('B', 'The Kanishka stupa at Purushapura; Surkh Kotal.', '富楼沙迦腻色迦大塔；苏尔赫科塔尔。'),
             g('B', 'Bactrian made the language of government (Rabatak); satrapal administration.', '大夏语定为政务语言（拉巴塔克）；总督制。'), ORD),
          CC(g('B', 'Continued gold coinage of declining weight.', '金币继续铸造，重量渐减。'), g('C', 'Lost Bactria to the Sasanians.', '大夏失于萨珊。'),
             g('B', 'Late Gandhāran and Mathurā art.', '后期犍陀罗与秣菟罗艺术。'), T_LE, g('C', 'Reduced realm under Sasanian and Gupta pressure.', '萨珊与笈多压力下之缩小疆域。'), ORD)]
RT[KSH] = [CC(g('B', 'Barygaza in the Indo-Roman trade (Periplus); Nahapāna\'s silver coinage.', '婆楼羯车之印度—罗马贸易（《周航志》）；那哈帕纳银币。'),
              g('B', 'Took the north-western Deccan from the Satavahanas.', '自百乘王朝夺取德干西北。'), g('B', 'Uṣavadāta\'s cave donations at Nasik and Karla.', '乌沙伐达多于纳西克与卡尔拉之石窟布施。'),
              g('B', 'Rock-cut viharas at Nasik.', '纳西克石凿僧院。'), le('C', 'great satrap and viceroys.', '大总督与副王。'), ORD)]
RT[WS] = [CC(g('B', 'Barygaza and Ujjayinī on the western trade routes.', '婆楼羯车与邬阇衍那位于西部商路。'), g('C', 'Consolidation of the satrapy round Ujjayinī.', '巩固邬阇衍那周围之总督辖地。'),
             le('C', 'little recorded.', '记载甚少。'), T_LE, g('C', 'A satrapal house ruling Malwa.', '统治摩腊婆之总督家族。'), ORD),
          CC(g('B', 'Dated silver coinage; the Sudarśana reservoir rebuilt.', '有纪年之银币；重修修善见湖。'), g('B', 'Rudradāman defeated the Satavahanas and the Yaudheyas.', '楼陀罗达曼击败百乘王朝与尧德耶。'),
             g('A', 'Rudradāman\'s Junagadh inscription, the first great classical Sanskrit prashasti.', '楼陀罗达曼朱纳格特铭文，首部古典梵语长篇颂文。'),
             g('B', 'The Sudarśana dam and lake works.', '修善见湖堤坝工程。'), g('B', 'Ministers and officials named in the Junagadh record.', '朱纳格特铭文所载大臣与官吏。'), ORD),
          CC(g('B', 'Continuous dated silver coinage.', '连续有纪年之银币。'), g('C', 'Usurpation by the Ābhīra Īśvaradatta.', '阿毗罗人伊湿伐罗达多篡位。'),
             le('C', 'little recorded.', '记载甚少。'), T_LE, g('C', 'Joint rule of great satrap and satrap.', '大总督与总督共治。'), ORD),
          CC(g('C', 'Silver coinage of the later line.', '后期一系之银币。'), g('C', 'Lost the great-satrap title until 348; fell to the Guptas.', '至348年无大总督称号；终亡于笈多。'),
             le('C', 'little recorded.', '记载甚少。'), T_LE, g('C', 'A collateral branch with a reduced title.', '称号降低之旁支。'), ORD)]
GANA_G = g('C', 'A warrior gaṇa ruled by its assembly and elected leaders.', '由议事会与推举首领治理之尚武伽那。')
RT[YAU] = [coin(g('C', 'Copper coinage in the people\'s name over a wide area.', '大范围流通之族名铜币。'), g('C', 'Kārttikeya cult coinage.', '鸠摩罗崇拜钱币。'), GANA_G,
                g('B', 'Victory coinage ("through the sword") after the Indo-Greek retreat.', '印度-希腊退却后之胜利钱币（“以剑”）。')),
           coin(g('C', 'Later copper coinage; the Kangra hoard.', '后期铜币；冈格拉窖藏。'), g('C', 'Six-headed Kārttikeya and Brahmaṇyadeva coins.', '六首鸠摩罗与梵天主钱币。'), GANA_G,
                g('B', 'Resisted Rudradāman and drove out the Kushans (coins).', '抵抗楼陀罗达曼并驱逐贵霜（钱币）。'))]
RT[MAL] = [coin(g('C', 'Thousands of small copper coins at Mālavanagara.', '摩腊婆城数千枚小铜币。'), le('C', 'known from coins.', '见于钱币。'), GANA_G,
                g('C', 'Besieged the Uttamabhadras; fled before Uṣavadāta.', '围乌塔马跋陀罗；遇乌沙伐达多而逃。')),
           coin(g('C', 'Continued copper coinage.', '铜币续铸。'), g('B', 'The Mālava era (later the Vikrama era) spread in Rajasthan.', '摩腊婆纪元（后之超日王纪元）传布于拉贾斯坦。'), GANA_G)]
RT[ARJ] = [coin(g('C', 'Copper coins in the people\'s name.', '族名铜币。'), le('C', 'known from coins.', '见于钱币。'), GANA_G)]
RT[AUD] = [coin(g('C', 'Bilingual copper and rare silver coinage.', '双语铜币与罕见银币。'), g('C', 'Śaiva temple and trident-axe coin types.', '湿婆神庙与三叉戟斧钱币。'),
                g('C', 'A republic with chiefs named on the coins.', '首领名见于钱币之共和国。'))]
KG = le('C', 'hereditary local kings.', '世袭地方王。')
RT[MIM] = [coin(g('C', 'Cast and struck copper coinage at Mathurā.', '秣菟罗铸造与打压铜币。'), g('C', 'Early Mathurā stone sculpture and fortification.', '早期秣菟罗石雕与城防。'), KG)]
RT[MIK] = [coin(g('B', 'Kauśāmbī a major trading city with an innovative coinage.', '憍赏弥为大商城，钱币形制多变。'), g('B', 'Patronage of the Bharhut stupa.', '护持巴尔胡特大塔。'), KG,
                g('C', 'Hegemony over Magadha (Bṛhaspatimitra).', '对摩揭陀之霸权（毗诃波提密多罗）。'))]
RT[DEV] = [coin(g('C', 'Square cast copper coinage of Kosala.', '憍萨罗方形铸造铜币。'), g('C', 'Dhanadeva\'s Sanskrit inscription and Vedic sacrifices.', '达那提婆梵语铭文与吠陀祭祀。'), KG)]
RT[PAR] = [coin(g('C', 'Silver coinage in five denominations.', '五种面值之银币。'), g('C', 'Buddhist gifts on Yolamira\'s potsherds.', '约拉米拉陶片所载佛教施舍。'), KG),
           coin(g('C', 'Debased billon and copper coinage.', '贬值之合金与铜币。'), le('C', 'known from coins.', '见于钱币。'), KG)]
RT[NAG] = [coin(g('C', 'Copper coinage of twelve kings.', '十二王之铜币。'), g('C', 'Śaiva Bhāraśiva kings (the aśvamedha in the Vākāṭaka grants).', '湿婆派婆罗湿婆诸王（伐迦陀迦铜版载马祭）。'), KG,
                g('C', 'Defeated by Samudragupta.', '为沙摩陀罗笈多所败。'))]
RT[PAN] = [coin(g('C', 'Copper coins of some twenty kings at Ahichchhatra.', '阿希奇切特拉约二十王之铜币。'), g('C', 'Deity images on the coins; the Pabhosa caves.', '钱币上之神像；帕博萨石窟。'), KG)]
if A2: RT[MAG] = [coin(g('C', 'Copper coinage of six kings.', '六王之铜币。'), g('C', 'Sanskrit inscriptions and Bandhogarh caves.', '梵语铭文与班多加尔石窟。'), KG)]
if A3: RT[NS] = [coin(g('B', 'Mathurā a trading and artistic centre; satrapal coinage.', '秣菟罗为商贸与艺术中心；总督钱币。'), g('B', 'The Mathurā lion capital; early Sanskrit inscriptions.', '秣菟罗狮子柱头；早期梵语铭文。'),
                      g('C', 'Great satraps with royal titles.', '称王之大总督。'), g('C', 'Took Sāgala from the last Indo-Greeks.', '自末代印度-希腊人手中夺取奢羯罗。'))]
if not A1:
    RT[KUN] = [coin(g('C', 'Silver drachms on the Indo-Greek standard.', '印度-希腊标准之银德拉克马。'), le('C', 'known from coins.', '见于钱币。'), KG)]
    RT[TRI] = [coin(le('C', 'one coin series.', '一个钱币系列。'), le('C', 'known from coins.', '见于钱币。'), GANA_G)]
if not A4: RT[APR] = [coin(le('C', 'coins of the Apraca kings.', '阿婆罗遮诸王钱币。'), g('C', 'Buddhist reliquary inscriptions.', '佛教舍利函铭文。'), KG)]
RSRC = {PAR: 'enwiki;tandon2021', AUD: 'enwiki;handa2022', KSH: 'enwiki;raychaudhuri_avanti'}
if A2: RSRC[MAG] = 'ei31_bandhogarh'
for pid in B3:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE, **f)
for pid in B3:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in B3:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
print('S154 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
