"""S159 — S3-G04-B7b: the Tamil south and Odisha, 498–1435. PROPOSED 2026-11-15.
Report notes/sessions/2026-11-15-S159-G04-B7b.md. Template: changes/S158_G04_B7a.py. South Asia Rules R1–R7 a (standards v1.49).

B7 was split by Xuhui under W6 (2026-11-15): B7a the Deccan (S158, applied), B7b the Tamil south and Odisha (this script).

Batch: the First Pandyan Empire (P01370), the Second Pandyan Empire (P01371), the Chera Perumals (P01373), the Chola Empire
(P00342), the Eastern Ganga dynasty (P00494); adds: the Kadava kingdom (D4) and the Sambuvaraya kingdom (D5). Records: the Ay
kings (C019), the Mushikas (C020), the Tamil feudatory houses of C085, the Pandya princes under Chola overlordship (966–1216).
Administrations (W10): none. Small clean-up: the duplicate Takkolam event E01764 merged into E01840.

Switches (recommendation first; see the report):
  D1 Eastern Ganga start: 'a' c. 498 (Indravarman I, lord of Trikalinga, and the Ganga era: EI 25, EI 26; one polity with the
     imperial Gangas, as the Western Ganga precedent of S155) | 'b' 1077 kept (the Kalinganagara Gangas recorded i5_v3) |
     'c' c. 1038 (Vajrahasta V's coronation as lord of the three Kalingas; the earlier kings recorded i5_v3).
  D2 Chola start: 'a' c. 848 (Vijayalaya's capture of Thanjavur and records in his own regnal years; R1 a) |
     'b' c. 897 (Aditya I's overthrow of the Pallava Aparajita; the Cholas fought for him at Sripurambiyam).
  D3 Vira Pandya, c. 946–966: 'a' a second span of the First Pandyan Empire after a gap (920–946, 26 years, read as "about
     one generation" as S158 D2 a) | 'b' recorded (independence under one king, under 25 years).
  D4 Kadava kingdom: 'a' added c. 1231–1279 (Kopperunjinga I imprisons the Chola king, records in his own name, imperial
     title; SII 12) | 'b' recorded i5_v3.
  D5 Sambuvaraya kingdom: 'a' added c. 1322–1363 (records in their own regnal years, imperial title, coins; EI 28) |
     'b' recorded i5_v3.

Run from the repo root:  python changes/S159_G04_B7b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5')
SW = {k: os.environ.get(f'S159_{k}', 'a') for k in KEYS}
assert SW['D1'] in 'abc' and all(SW[k] in 'ab' for k in KEYS if k != 'D1'), SW
D1 = SW['D1']
A2, A3, A4, A5 = (SW[k] == 'a' for k in ('D2', 'D3', 'D4', 'D5'))
d = Data('.', session='S159')
DATE = '2026-11-15'
W = 'enwiki'
SA = 'reg.south_asia'
PN1, PN2, CHE, CHO, EGA = 'P01370', 'P01371', 'P01373', 'P00342', 'P00494'
LEGACY = [PN1, PN2, CHE, CHO, EGA]
PAL_, WGA, RAS, ECH, HOY, KAK, DEL, VIJ, ANU, POL, DAM, SRV, VKU, SOM, GAJ, MAD = (
    'P00163', 'P00182', 'P00314', 'P00268', 'P00417', 'P00540', 'P00562', 'P00640', 'P00091', 'P00483', 'P00569',
    'P00290', 'P01681', 'P00357', 'P00713', 'P00636')
TAG = ('S3-G04-B7b (S159): ', 'S3-G04-B7b（S159）：')
EG_S = {'a': 498, 'b': 1077, 'c': 1038}[D1]
CH_S = 848 if A2 else 897

# ------------------------------------------------------------------ sources
for args in [
        ('ei25_jirjingi', 'Epigraphia Indica vol. 25, no. 29, "Jirjingi plates of Ganga Indravarman: year 39" (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_25/032579/337', DATE,
         'Read: the grant of Maharaja Indravarman, lord of Trikalinga, "a sun in the firmament of the spotless family of the Gangas", issued from Dantapura in year 39 of the Ganga era, the earliest Eastern Ganga record then known; the next is Hastivarman\'s Narasingapalli plates of year 79'),
        ('ei26_ganga_era', 'V. V. Mirashi, "Epoch of the Ganga era", Epigraphia Indica vol. 26, no. 48 (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_26/032580/422', DATE,
         'Read: twelve verifiable dates show that the Ganga era began on Chaitra su. di. 1 of Saka 420 expired (14 March 498); Sircar preferred 496–97 and took it for Indravarman\'s first regnal year'),
        ('das_history_odisha', 'Manas Kumar Das, History of Odisha, vols. 1–2, as summarised at historyofodisha.in ("The Eastern Gangas"; "Kapilendradeva") (read through search extracts)', 'https://historyofodisha.in/the-eastern-gangas/', DATE,
         'Read (extracts): Indravarman I founded the Ganga era (498), almost certainly the year of his accession; the Bhauma-Karas briefly ruled the Gangas around the middle of the 9th century, the Eastern Chalukyas claimed supremacy over Kalinga in the second half of that century and the Somavamshis briefly in the late 10th; Vajrahasta V (1038) replaced the Ganga era with the Saka era; Kapilendradeva usurped the throne in 1435 while Bhanudeva IV fought the Reddis in the south'),
        ('sii12_chronology', 'South Indian Inscriptions vol. 12 (Pallava inscriptions), appendix D, chronological table (read at whatisindia.com)', 'https://www.whatisindia.com/inscriptions/south_indian_inscriptions/volume_12/appendix_d.html', DATE,
         'Read: 1216 accessions of Rajaraja III and Maravarman Sundara Pandya I; 1220 battle of Uratti; 1231–32 Rajaraja III confined at Sendamangalam after Tellaru, Kopperunjinga I probably began to issue records in his own name; 1254 the Pandya besieged Sendamangalam, defeated the Pallava chieftain and restored his territory to him; 1262 inscription of Kopperunjinga II at Draksharama; 1279 last year of Kopperunjinga II (36th regnal year) and of Rajendra III (33rd regnal year)'),
        ('ei7_tiruvendipuram', 'E. Hultzsch, "Tiruvendipuram inscription of Rajaraja III", Epigraphia Indica vol. 7, no. 23 (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_07/032561/202', DATE,
         'Read: Rajaraja III (acc. 1216) captured and released at Sendamangalam in his 16th year (1231–32); Kopperunjinga styled Sakalabhuvanachakravartin and Maharajasimha, claims to have defeated the Karnata and Chola kings and established the Pandya country; Jatavarman Sundara Pandya claims to have besieged Sendamangalam'),
        ('ei28_kampana', 'Epigraphia Indica vol. 28, "Two inscriptions of Kampana from Madam" (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_28/032582/236', DATE,
         'Read: the Sambuvarayas quote their own regnal years; Venrumankonda Sambuvaraya, acceded between May 1322 and May 1323, and his son Rajanarayana Sambuvaraya were "the latest members of this family with any real independent power"; Rajanarayana\'s records run from his 14th to 26th regnal years; the Madam inscription of Kampana is dated Saka 1285 (1363–64)'),
        ('madhuravijayam_intro', 'Madhuravijayam of Gangadevi, with English translation (introduction on the Sambuvarayas and the Vijayanagara invasions; read at ambuda.org and vishvasa.github.io through search extracts)', 'https://ambuda.org/proofing/madhuravijayam-with-english-translation/52/revision/9507', DATE,
         'Read (extracts): Kulasekhara Sambuvaraya (c. 1278–1304) is the first with records in regnal years, after a short subservience to the Pandyas; Venrumankondan bore the title Sakalalokachakravartin and issued coins; Kampana\'s invasion of the Sambuvaraya country came after 1359, the last regnal year of Rajanarayana, and before 1363 (ARE 267 of 1919: Maraya Nayaka vanquished Venrumankondan)'),
        ('ei25_vira_pandya', 'Epigraphia Indica vol. 25 (on the inscriptions of Vira-Pandya and Aditya II; read at jainqq.org) and vol. 15 (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_25/032579/52', DATE,
         'Read: Vira-Pandya is "who took the head of the Chola" in all his inscriptions; his highest regnal year is 15+5 (20), probably his last; a solar eclipse in his 12th year gives his accession c. 946–947 and his death at the hands of Aditya II c. 966 (EI 25); the Leiden grant shows Aditya II "sporting with the cut-off head of Vira-Pandya" (EI 15)'),
        ('kngac_cholas', 'K. N. Government Arts College for Women, Thanjavur, e-learning notes on the Cholas (18KP3H12)', 'https://kngac.ac.in/elearning-portal/ec/admin/contents/3_18KP3H12_2020101608515519.pdf', DATE,
         'Read: Vijayalaya, son of a feudatory of the Pallava monarch, founded the imperial Chola line and ruled from Tanjore (c. 850); Aditya I fought for the Pallava Aparajita at Sripurambiyam and later defeated him and annexed Tondaimandalam'),
        ('cliopatria', 'Cliopatria v0.21 (Seshat Global History Databank)', 'https://github.com/Seshat-Global-History-Databank/cliopatria', DATE, '')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (places)
d.set_term('places', 'place.thanjavur', lat='10.787', lon='79.138', wikidata='Q41496', source=W, reason='coordinates and QID from the English Wikipedia API (Thanjavur; S159)')
d.set_term('places', 'place.kataka', lat='20.524', lon='85.788', wikidata='Q207324', source=W, reason='coordinates and QID from the English Wikipedia API (Cuttack; S159)')
NEWPLACES = [('place.gangaikonda_cholapuram', 'Gaṅgaikoṇḍa Cōḻapuram', '恒河征服者朱罗城', 'Gangaikonda Cholapuram', '甘盖孔达朱罗普拉姆', 'IND', '11.206', '79.448', 'Q1493439', 'Chola capital founded by Rājendra I after his Gangetic expedition (c. 1025)', '罗贞陀罗一世恒河远征后所建之朱罗都城（约1025年）', True),
             ('place.mahodayapuram', 'Mahōdayapuram', '摩诃陀耶补罗', 'Kodungallur', '科东格鲁尔', 'IND', '10.234', '76.195', 'Q1006282', 'Capital of the Chera Perumals (Makotai) at Kodungallur on the Periyar', '哲罗佩鲁马尔之都（马科泰），在佩里亚尔河畔之科东格鲁尔', True),
             ('place.kalinganagara', 'Kaliṅganagara', '羯陵伽城', 'Mukhalingam', '穆卡林加姆', 'IND', '18.6', '83.967', 'Q6933458', 'Capital of the Eastern Gangas on the Vamsadhara (Mukhalingam), from Hastivarman to Anantavarman Coḍagaṅga', '东恒伽于万萨达拉河畔之都（穆卡林加姆），自诃悉底跋摩至阿难多跋摩·遮陀伽伽', True),
             ('place.dantapura', 'Dantapura', '檀多补罗', 'Dantapuram (Srikakulam)', '丹塔普拉姆（斯里卡库拉姆）', 'IND', '18.43', '83.93', '', 'Early seat of Indravarman I (Jirjingi plates; hand point near Amadalavalasa; Wikidata not set)', '因陀罗跋摩一世之早期驻地（吉尔金吉铜版；手定坐标于阿马达拉瓦拉萨附近；未设维基数据）', D1 == 'a'),
             ('place.sendamangalam_kadava', 'Sēndamaṅgalam', '森丹曼加拉姆', 'Sendamangalam (Kallakurichi district)', '森丹曼加拉姆（卡拉库里奇县）', 'IND', '11.77', '79.34', '', 'Fortified capital of the Kadavas (hand point; the enwiki article "Sendamangalam" is another town; Wikidata not set)', '卡达瓦之要塞都城（手定坐标；英文维基“Sendamangalam”条为另一城镇；未设维基数据）', A4),
             ('place.padaividu', 'Paḍaivīḍu', '帕达伊维杜', 'Padavedu (Tiruvannamalai district)', '帕达韦杜（蒂鲁瓦纳马莱县）', 'IND', '12.66', '79.1', '', 'Capital of the Sambuvarayas below the Rājagambhīram hill fort (hand point; Wikidata not set)', '桑布瓦拉亚之都，位于罗阇甘毗兰山堡下（手定坐标；未设维基数据）', A5)]
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh, use in NEWPLACES:
    if not use:
        continue
    kw = dict(id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon)
    if qid:
        kw['wikidata'] = qid
    d.add_term('places', **kw)

# ------------------------------------------------------------------ 1. names and polity fields
d.set_polity(PN1, enwiki='Pandya dynasty', founder_en='Kaḍuṅkōṉ', founder_zh='卡敦贡', present_day_codes='IND', source=W)
d.set_polity(PN2, enwiki='Pandya dynasty', founder_en='Māravarman Sundara Pāṇḍya I', founder_zh='摩罗跋摩·孙陀罗·潘地亚一世', present_day_codes='IND', source=W)
d.set_polity(CHE, name_en='Chera Perumals of Kerala', name_zh='喀拉拉哲罗佩鲁马尔王朝', enwiki='Chera Perumals of Kerala', wikidata='Q85845640',
             founder_en='Sthāṇu Ravi Kulaśēkhara', founder_zh='斯塔努·拉维·库拉塞卡拉', present_day_codes='IND', source=W)
d.set_polity(CHO, enwiki='Chola Empire', wikidata='Q6806806', present_day_codes='IND;LKA',
             founder_en='Vijayālaya' if A2 else 'Āditya I', founder_zh='毗阇耶罗耶' if A2 else '阿迭多一世', source=W)
d.set_polity(EGA, enwiki='Eastern Ganga dynasty', wikidata='Q250515', present_day_codes='IND',
             founder_en={'a': 'Indravarman I', 'b': 'Anantavarman Coḍagaṅga', 'c': 'Vajrahasta V'}[D1],
             founder_zh={'a': '因陀罗跋摩一世', 'b': '阿难多跋摩·遮陀伽伽', 'c': '跋折罗诃悉多五世'}[D1], source=W)
for pid, en, zh, nen, nzh in [(PN1, 'Medieval Pandyas', '中世纪潘地亚', 'The usual name of the Pandya kingdom revived by Kaḍuṅkōṉ', '卡敦贡所复兴之潘地亚王国之通称'),
                              (PN2, 'Imperial Pandyas', '帝国潘地亚', 'The usual name of the 13th-century Pandya empire', '十三世纪潘地亚帝国之通称'),
                              (CHE, 'Cheras of Makotai', '马科泰哲罗', 'Name after the capital Mahōdayapuram (Makotai, Kodungallur); the label used in the data before S159', '以都城摩诃陀耶补罗（马科泰，科东格鲁尔）命名；S159以前数据所用之名'),
                              (CHO, 'Imperial Cholas', '帝国朱罗', 'The usual name of the Chola line from Vijayālaya', '自毗阇耶罗耶起朱罗世系之通称'),
                              (EGA, 'Gangas of Kalinga', '羯陵伽恒伽', 'Name after the kingdom\'s core in Kaliṅga', '以王国核心羯陵伽命名')]:
    d.add_name(pid, 'alternative', en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans of the legacy polities
def sspan(pid, s, e, src, en, zh, cert='probable', sp='exact', ep='exact', no=1):
    d.set_span(pid, no, start=s, end=e, certainty=cert, start_precision=sp, end_precision=ep, source=src,
               note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True)
PNT = TIER('A', 'first contemporary record Xuanzang\'s account of Malakūṭa, the Pandya country (c. 640).', '最早同时代记载为玄奘所记秣罗矩吒（潘地亚国，约640年）。')
PNB = ('the medieval Pandya kingdom of Madurai, from Kaḍuṅkōṉ, who in the words of the later Velvikudi grant destroyed the Kalabhra kings (c. 560–590; Karashima), through the wars with the Pallavas and Chalukyas, Varaguṇavarman I\'s conquests of the Kongu country and Venad and Śrīmāra Śrīvallabha\'s invasion of Sri Lanka, to the defeat at Śrīpurambiyam (c. 885) and the conquest of the Pandya country by the Chola Parāntaka I, who took Madurai by his third year and defeated Rājasiṃha II and his Sinhalese allies at Vellur (c. 915); Rājasiṃha fled to Sri Lanka and Kerala (c. 920)',
       '马杜赖之中世纪潘地亚王国，自后世维尔维库迪铜版所称摧毁卡拉布拉诸王之卡敦贡（约560—590年；唐岛昇）起，经与帕拉瓦、遮娄其之战，瓦拉古纳跋摩一世征服孔古与韦纳德，室利摩罗·室利跋罗婆入侵锡兰，至室利补朗比亚姆之败（约885年）及朱罗之帕兰塔卡一世征服潘地亚国——其即位第三年取马杜赖，于韦卢尔败罗阇僧诃二世及其僧伽罗援军（约915年）；罗阇僧诃逃往锡兰与喀拉拉（约920年）')
VPN = ('Vīra Pāṇḍya, "who took the head of the Chola", ruled in his own regnal years from c. 946 after the Chola defeat at Takkolam and repulsed Gaṇḍarāditya, until the Chola prince Āditya II killed him (c. 966, after the battle of Chevur; highest regnal year 20, EI 25)',
       '号“取朱罗之首”之维拉·潘地亚于塔克科拉姆朱罗战败后，自约946年起以己之纪年统治，击退甘陀罗阿迭多，至朱罗王子阿迭多二世杀之（约966年，谢武尔之战后；最高纪年为第20年，《印度碑铭集》第25卷）')
if A3:
    sspan(PN1, 560, 966, 'enwiki', PNB[0] + '. ' + PNT[0], PNB[1] + '。' + PNT[1], sp='circa', ep='circa', cert='disputed')
    d.add_gap(PN1, last_year=920, resume_year=946, source='enwiki;ei25_vira_pandya', reason_en='Chola conquest of the Pandya country (S159 D3 a)', reason_zh='朱罗征服潘地亚国',
              note_en='After a gap (920–946: the Chola conquest of the Pandya country under Parāntaka I), ' + VPN[0] + '. The same house returns under the same title after about one generation (26 years in stored years; S159 D3 a reads §3.3 criterion 5 as S158 D2 a did for Vengi). The Pandya country then stayed under Chola rule, with Chola viceroys styled Cōḻa-Pāṇḍya from Rājendra I, until the Pandya revival of 1216 (P01371).',
              note_zh='经中断（920—946年：帕兰塔卡一世时朱罗征服潘地亚国）后，' + VPN[1] + '。同一王族以同一称号于约一代之后复归（所存年份为26年；S159 D3 a依S158 D2 a对文耆之读法解释§3.3第5条）。此后潘地亚国仍归朱罗统治，自罗贞陀罗一世起由号“朱罗-潘地亚”之朱罗副王治之，至1216年潘地亚复兴（P01371）。')
    d.set_span(PN1, 2, start_precision='circa', end_precision='circa', certainty='disputed', source='enwiki;ei25_vira_pandya')
else:
    sspan(PN1, 560, 920, 'enwiki', PNB[0] + '. ' + VPN[0][0].upper() + VPN[0][1:] + ' is recorded, not stored as a span (S159 D3 b: independence under one king and under 25 years). ' + PNT[0],
          PNB[1] + '。' + VPN[1] + '，记录而不另立跨度（S159 D3 b：独立仅一王且不足二十五年）。' + PNT[1], sp='circa', ep='circa', cert='disputed')
PN2T = TIER('A', 'first contemporary record the inscriptions of Māravarman Sundara Pāṇḍya I (from 1216).', '最早同时代记载为摩罗跋摩·孙陀罗·潘地亚一世之铭文（1216年起）。')
sspan(PN2, 1216, 1345, 'enwiki;sii12_chronology',
      'the imperial Pandya kingdom of Madurai, from Māravarman Sundara Pāṇḍya I, who threw off Chola overlordship and burnt Thanjavur and Uraiyur (acc. 1216), through Jaṭāvarman Sundara Pāṇḍya I\'s conquests from Sri Lanka to Nellore and Kāñcī and Māravarman Kulaśēkhara I\'s supremacy in the south (Marco Polo\'s Maabar), to the civil war between his sons (1310), the Delhi raids of 1311 and 1323 and the annexation of Madurai as the Tughluq province of Maʿbar, after which the princes held only the far south (Tirunelveli). Nominal end: c. 1345 (the last records of Vīra Pāṇḍya IV; Pandya princes continued at Tirunelveli and from c. 1422 at Tenkasi as later tributaries of Vijayanagara, to be tested in B14). The Pandya princes under Chola overlordship before 1216 are recorded (S159). ' + PN2T[0],
      '马杜赖之帝国潘地亚王国，自摆脱朱罗宗主、焚坦贾武尔与乌拉尤尔之摩罗跋摩·孙陀罗·潘地亚一世（1216年即位）起，经贾塔跋摩·孙陀罗·潘地亚一世自锡兰至内洛尔与建志之征服，及摩罗跋摩·库拉塞卡拉一世称雄南方（马可·波罗之马八儿），至其诸子之内战（1310年）、德里1311年与1323年之袭掠及马杜赖被并为图格鲁克之马八儿省，此后诸王子仅据最南部（蒂鲁内尔维利）。名义终止：约1345年（维拉·潘地亚四世之最后铭文；潘地亚王子续居蒂鲁内尔维利，约1422年起居滕卡西，后为毗奢耶那伽罗之纳贡者，待B14检验）。1216年以前朱罗宗主下之潘地亚王子另行记录（S159）。' + PN2T[1], ep='circa', cert='probable')
sspan(CHE, 844, 1124, 'enwiki',
      'the Chera Perumal kingdom of Kerala with its capital at Mahōdayapuram (Makotai, Kodungallur), from Sthāṇu Ravi Kulaśēkhara, the first king known from records (the Quilon Syrian copper plates, c. 849), ally of the Chola Āditya I, through the copper-plate grants to Christian and Jewish merchants under Bhāskara Ravi, the Chola conquests under Rājarāja I and Rājendra I (who held Kerala for a time through Chola princes), to Rāma Kulaśēkhara (crowned c. 1089), after whom the kingdom dissolved into Venad, Kolathunadu, Kozhikode and Kochi (c. 1124; enwiki, after Narayanan and Devadevan, gives 1122). The Chola supremacy of 1019–1089 is not stored as a gap: the Perumals kept their own grants and fought the Cholas on their own account. ' + TIER('A', 'first contemporary record the Quilon Syrian copper plates of Sthāṇu Ravi (c. 849).', '最早同时代记载为斯塔努·拉维之奎隆叙利亚铜版（约849年）。')[0],
      '喀拉拉之哲罗佩鲁马尔王国，都摩诃陀耶补罗（马科泰，科东格鲁尔），自首位见于记载之王、朱罗阿迭多一世之盟友斯塔努·拉维·库拉塞卡拉（奎隆叙利亚铜版，约849年）起，经巴斯卡拉·拉维时赐基督徒与犹太商人之铜版、罗阇罗阇一世与罗贞陀罗一世之朱罗征服（一度以朱罗王子领喀拉拉），至拉玛·库拉塞卡拉（约1089年加冕），其后王国分为韦纳德、科拉图纳杜、科泽科德与科钦（约1124年；英文维基据纳拉亚南与德瓦德万作1122年）。1019—1089年朱罗之宗主地位不记为中断：佩鲁马尔诸王仍有己之赐地，并自与朱罗作战。' + TIER('A', '', '最早同时代记载为斯塔努·拉维之奎隆叙利亚铜版（约849年）。')[1], sp='circa', ep='circa', cert='probable')
CHB = ('through Parāntaka I\'s conquest of Madurai and the defeat at Takkolam (949), the recovery under Parāntaka II, the empire of Rājarāja I and Rājendra I (Sri Lanka, the Maldives, the Gangetic expedition and the raid on Śrīvijaya), the Chalukya wars, the Chālukya-Chola line from Kulottuṅga I (1070) and the loss of the north to the Hoysalas and of the south to the Pandyas, to Rājendra III, defeated by Māravarman Kulaśēkhara Pāṇḍya (1279; his last regnal year, SII 12). Under Pandya and Hoysala supremacy from 1216 the kings kept wars of their own (Rājendra III against the Pandyas and Hoysalas), so these years are not a dependency gap',
       '经帕兰塔卡一世征服马杜赖与塔克科拉姆之败（949年）、帕兰塔卡二世之恢复、罗阇罗阇一世与罗贞陀罗一世之帝国（锡兰、马尔代夫、恒河远征与袭击室利佛逝）、与遮娄其之战、自俱罗同伽一世（1070年）起之遮娄其-朱罗世系及北失于曷萨拉、南失于潘地亚，至为摩罗跋摩·库拉塞卡拉·潘地亚所败之罗贞陀罗三世（1279年；其最后纪年，《南印度铭文》第12卷）止。1216年起处潘地亚与曷萨拉之宗主下，诸王仍自有征战（罗贞陀罗三世对潘地亚与曷萨拉），故此数年不计为依附中断')
CHT = TIER('A', 'first contemporary record the inscriptions of Vijayālaya (Parakesarivarman) at Narttamalai and Thanjavur.', '最早同时代记载为毗阇耶罗耶（帕拉克萨里跋摩）于纳尔塔马莱与坦贾武尔之铭文。')
if A2:
    sspan(CHO, 848, 1279, 'enwiki;kngac_cholas;sii12_chronology',
          'the Chola empire of Thanjavur and Gaṅgaikoṇḍa Cōḻapuram, counted from c. 848 (S159 D2 a, R1 a), when Vijayālaya, of a family of Pallava feudatories, took Thanjavur from the Muttaraiyar during the Pandya–Pallava war and ruled in his own regnal years as Parakesarivarman (Tiruvalangadu plates), ' + CHB[0] + '. Āditya I\'s service in the Pallava army at Śrīpurambiyam (c. 885) is read as alliance, not subordination. ' + CHT[0],
          '坦贾武尔与恒河征服者朱罗城之朱罗帝国，自约848年起计（S159 D2 a，R1 a），时出自帕拉瓦藩臣家族之毗阇耶罗耶于潘地亚—帕拉瓦战争中自穆塔拉亚尔夺取坦贾武尔，以帕拉克萨里跋摩之号用己之纪年（蒂鲁瓦兰加杜铜版），' + CHB[1] + '。阿迭多一世于室利补朗比亚姆（约885年）助帕拉瓦作战，读为同盟而非臣属。' + CHT[1], sp='circa', cert='probable')
else:
    sspan(CHO, 897, 1279, 'enwiki;kngac_cholas;sii12_chronology',
          'the Chola empire of Thanjavur and Gaṅgaikoṇḍa Cōḻapuram, counted from c. 897 (S159 D2 b, R1 a read strictly), when Āditya I, who had fought for the Pallava Aparājita at Śrīpurambiyam, killed him and annexed Tondaimandalam, ' + CHB[0] + '. Nominal start: c. 848 (Vijayālaya\'s capture of Thanjavur as a Pallava feudatory). ' + CHT[0],
          '坦贾武尔与恒河征服者朱罗城之朱罗帝国，自约897年起计（S159 D2 b，严格读R1 a），时曾于室利补朗比亚姆为帕拉瓦之阿波罗吉多作战之阿迭多一世杀之并吞并通戴曼达拉姆，' + CHB[1] + '。名义起始：约848年（毗阇耶罗耶以帕拉瓦藩臣身份夺取坦贾武尔）。' + CHT[1], sp='circa', cert='probable')
EGB = ('the Trikaliṅga empire of Anantavarman Coḍagaṅga, who conquered Utkala from the Somavaṃśīs (by 1114), built the Jagannātha temple at Puri and moved the capital to Kaṭaka, through Anaṅgabhīma III\'s defence against Bengal, Narasiṃha I\'s campaigns against Bengal and the Sun Temple at Konark (c. 1250), the Delhi raid of Fīrūz Shāh (1360–1361) and the losses in the south to the Reddis, to Bhānudeva IV, whose minister Kapilendra seized the throne while the king was at war in the south (crowned 29 June 1435)',
       '阿难多跋摩·遮陀伽伽之三羯陵伽帝国——其自苏摩婆姆希手中征服乌特卡拉（至迟1114年），建普里贾甘纳特神庙并迁都克塔克——经阿难伽毗摩三世抵御孟加拉，那罗僧诃一世征孟加拉与科纳克太阳神庙（约1250年），菲鲁兹沙之德里袭掠（1360—1361年）及南方失于雷迪，至婆奴提婆四世——其大臣迦毗楞陀罗趁王南征夺位（1435年6月29日加冕）')
EGT_LATE = TIER('A', 'first contemporary record the copper plates of Anantavarman Coḍagaṅga (Korni plates, 1113).', '最早同时代记载为阿难多跋摩·遮陀伽伽之铜版（科尔尼铜版，1113年）。')
if D1 == 'a':
    sspan(EGA, 498, 1435, 'enwiki;ei25_jirjingi;ei26_ganga_era;das_history_odisha',
          'the Ganga kingdom of Kaliṅga, counted from c. 498 (S159 D1 a), the epoch of the Ganga era (14 March 498, Mirashi, EI 26), probably the first regnal year of Indravarman I, who defeated the Vishnukundin Indrabhaṭṭāraka and issued grants as Mahārāja and lord of Trikaliṅga from Dantapura (Jirjingi plates, year 39; EI 25), through the kings of Kaliṅganagara, Vajrahasta V\'s coronation as lord of the three Kaliṅgas (1038) and ' + EGB[0] + '. The overlordships of the Bhauma-Karas (mid-9th century), the Eastern Chalukyas (later 9th century), the Somavaṃśīs (late 10th century) and the Cholas (1070s) are not stored as gaps: they are weakly attested and the kings kept wars and an era of their own (I5 V3 as clarified in v1.21; the Western Ganga precedent of S155). ' + TIER('A', 'first contemporary record the Jirjingi plates of Indravarman, Ganga year 39 (c. 537).', '最早同时代记载为因陀罗跋摩之吉尔金吉铜版，恒伽纪元39年（约537年）。')[0],
          '羯陵伽之恒伽王国，自约498年起计（S159 D1 a），即恒伽纪元之起点（498年3月14日，米拉希，《印度碑铭集》第26卷），或为因陀罗跋摩一世即位之年——其败毗湿奴昆丁之因陀罗婆吒罗迦，以大王及三羯陵伽之主之号自檀多补罗颁赐（吉尔金吉铜版，第39年；《印度碑铭集》第25卷）——经羯陵伽城诸王，跋折罗诃悉多五世加冕为三羯陵伽之主（1038年），及' + EGB[1] + '。鲍玛-卡拉（九世纪中）、东遮娄其（九世纪后期）、苏摩婆姆希（十世纪末）与朱罗（1070年代）之宗主地位不记为中断：其证据薄弱，且诸王自有征战与纪元（I5 V3，依v1.21之澄清；S155西恒伽先例）。' + TIER('A', '', '最早同时代记载为因陀罗跋摩之吉尔金吉铜版，恒伽纪元39年（约537年）。')[1], sp='circa', ep='exact', cert='disputed')
elif D1 == 'c':
    sspan(EGA, 1038, 1435, 'enwiki;das_history_odisha',
          'the Ganga kingdom of Kaliṅga, counted from 1038 (S159 D1 c), when Vajrahasta V was crowned (3 May 1038), took the titles Trikaliṅgādhipati and Sakalakaliṅgādhipati, challenged the Somavaṃśīs and replaced the Ganga era with the Śaka era, through ' + EGB[0] + '. Nominal start: c. 498 (the epoch of the Ganga era and Indravarman I; the earlier kings are recorded, S159). ' + TIER('A', 'first contemporary record the copper plates of Vajrahasta V (1040s).', '最早同时代记载为跋折罗诃悉多五世之铜版（1040年代）。')[0],
          '羯陵伽之恒伽王国，自1038年起计（S159 D1 c），时跋折罗诃悉多五世加冕（1038年5月3日），称三羯陵伽之主与全羯陵伽之主，挑战苏摩婆姆希，以塞种纪元代恒伽纪元，经' + EGB[1] + '。名义起始：约498年（恒伽纪元起点与因陀罗跋摩一世；此前诸王另行记录，S159）。' + TIER('A', '', '最早同时代记载为跋折罗诃悉多五世之铜版（1040年代）。')[1], sp='exact', ep='exact', cert='probable')
else:
    sspan(EGA, 1077, 1435, 'enwiki;das_history_odisha',
          'the Eastern Ganga empire, counted from 1077 (S159 D1 b, the legacy start), the accession of ' + EGB[0] + '. Nominal start: c. 498 (the epoch of the Ganga era and Indravarman I; the kings of Kaliṅganagara before 1077 are recorded, S159). ' + EGT_LATE[0],
          '东恒伽帝国，自1077年起计（S159 D1 b，沿用旧起点），即' + EGB[1] + '之即位。名义起始：约498年（恒伽纪元起点与因陀罗跋摩一世；1077年以前之羯陵伽城诸王另行记录，S159）。' + EGT_LATE[1], sp='exact', ep='exact', cert='probable')

# ------------------------------------------------------------------ 3. adds (B7b tests)
ADDS = {}
def ADD(key, en, zh, s, e, cc, src, wiki, qid, founder, nen, nzh, phases, qual=('', ''), tier='A', reason='added', cert='disputed'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'qualifier_en': qual[0], 'qualifier_zh': qual[1], 'enwiki': wiki, 'wikidata': qid,
                               'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=[{'start': s, 'end': e, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': cert, 'source': src,
                               'note_en': TAG[0] + nen, 'note_zh': TAG[1] + nzh}],
                       phases=phases, ratings={}, source=src, reason_en='S3-G04-B7b (S159): ' + reason)
    ADDS[key] = pid
    return pid
def one(s, e, en, zh, nen, nzh):
    return [P(s, e, en, zh, 'The whole polity: ' + nen, '政权全期：' + nzh)]
KAD = SAM = None
if A4:
    KAD = ADD('KAD', 'Kadava kingdom', '卡达瓦王国', 1231, 1279, 'IND', 'enwiki;sii12_chronology;ei7_tiruvendipuram', 'Kadava dynasty', 'Q6345221', ('Kopperuñjiṅga I', '科佩伦金加一世'),
              'the Kadava kingdom of Sēndamaṅgalam in the old Pallava country between Kāñcī and the Kaveri, counted from c. 1231 (S159 D4 a, R1 a), when Kopperuñjiṅga I, a former Chola officer who had fortified Sēndamaṅgalam, defeated Rājarāja III at Tellaru, imprisoned him and his ministers, took the title Sakalabhuvanacakravartin and began to issue records in his own name (SII 12; EI 7), through his victory over the Hoysalas at Perumbalur (1241) and Kopperuñjiṅga II\'s wars with the Telugu chiefs and the Hoysalas, to the Pandya supremacy of Māravarman Kulaśēkhara I (1279, Kopperuñjiṅga II\'s 36th and last regnal year, SII 12). Jaṭāvarman Sundara Pāṇḍya\'s siege of Sēndamaṅgalam (1254), after which he restored the Kadava to his territory, is investiture, not a gap: the Kadava fought on in his own name (Draksharama inscription, 1262). Nominal start: c. 1216 (Kopperuñjiṅga I\'s rise during the Pandya invasion of the Chola country, enwiki). ' + TIER('A', 'first contemporary record the inscriptions of Kopperuñjiṅga I (Vayalur, ARE 418 of 1922) and the Chola record of his 16th year (1231–1232).', '最早同时代记载为科佩伦金加一世之铭文（瓦亚卢尔，ARE 1922年第418号）及罗阇罗阇三世第16年（1231—1232年）之朱罗铭文。')[0],
              '森丹曼加拉姆之卡达瓦王国，在建志与高韦里河间之帕拉瓦故地，自约1231年起计（S159 D4 a，R1 a），时曾为朱罗官员、筑森丹曼加拉姆城之科佩伦金加一世于特拉鲁败罗阇罗阇三世，囚之及其诸臣，称全世界转轮王，并以己名颁记（《南印度铭文》第12卷；《印度碑铭集》第7卷），经其于佩伦巴卢尔败曷萨拉（1241年）及科佩伦金加二世与泰卢固诸首领、曷萨拉之战，至摩罗跋摩·库拉塞卡拉一世之潘地亚霸权（1279年，科佩伦金加二世第36年即最后纪年，《南印度铭文》第12卷）止。贾塔跋摩·孙陀罗·潘地亚围森丹曼加拉姆（1254年）后复其领地，属授封而非中断：卡达瓦仍以己名作战（德拉克沙拉玛铭文，1262年）。名义起始：约1216年（科佩伦金加一世于潘地亚入侵朱罗国时崛起，英文维基）。' + TIER('A', '', '最早同时代记载为科佩伦金加一世之铭文（瓦亚卢尔，ARE 1922年第418号）及罗阇罗阇三世第16年（1231—1232年）之朱罗铭文。')[1],
              [P(1231, 1243, 'Reign of Kopperuñjiṅga I', '科佩伦金加一世时期', 'From the capture of Rājarāja III at Tellaru (1231): the imperial title, the gopuras at Chidambaram and the victory over the Hoysalas at Perumbalur (1241), until the accession of Kopperuñjiṅga II (1243).',
                 '自于特拉鲁俘罗阇罗阇三世（1231年）起：称帝号，修吉丹伯勒姆之门塔，于佩伦巴卢尔败曷萨拉（1241年），至科佩伦金加二世即位（1243年）止。'),
               P(1243, 1279, 'Reign of Kopperuñjiṅga II', '科佩伦金加二世时期', 'From the accession of Kopperuñjiṅga II (1243): the conquest of Tondaimandalam to Tirupati, the alliance with Rājendra III, the Pandya siege of Sēndamaṅgalam (1254) and the wars with the Telugu chiefs, until the Pandya supremacy (1279).',
                 '自科佩伦金加二世即位（1243年）起：征服通戴曼达拉姆至蒂鲁帕蒂，与罗贞陀罗三世结盟，潘地亚围森丹曼加拉姆（1254年）及与泰卢固诸首领之战，至潘地亚称霸（1279年）止。')],
              reason='added (S159 D4 a; found in the batch)')
if A5:
    SAM = ADD('SAM', 'Sambuvaraya kingdom', '桑布瓦拉亚王国', 1322, 1363, 'IND', 'enwiki;ei28_kampana;madhuravijayam_intro', 'Sambuvarayar', 'Q7409124', ('Veṉṟumaṇkoṇḍa Sambuvarāya', '文鲁曼孔达·桑布瓦拉亚'),
              'the Sambuvaraya kingdom of northern Tondaimandalam with its capital at Paḍaivīḍu and the hill fort of Rājagambhīram, counted from c. 1322 (S159 D5 a, R1 a), when Veṉṟumaṇkoṇḍa Sambuvarāya acceded (between May 1322 and May 1323, EI 28), quoting his own regnal years, styled Sakalalōkacakravartin and issuing coins, through the Delhi conquest of Maʿbar, when his records cease for some years, and his son Rājanārāyaṇa, who allied with Vijayanagara against the Madurai Sultanate, to the conquest by Kumāra Kampaṇa, whose general Māraya Nāyaka vanquished Veṉṟumaṇkoṇḍān II (c. 1363; ARE 267 of 1919, Śaka 1285). Nominal start: c. 1278 (Kulaśēkhara Sambuvarāya, the first of the family with records in regnal years, after a short subservience to the Pandyas). ' + TIER('A', 'first contemporary record the inscriptions of Veṉṟumaṇkoṇḍa Sambuvarāya (from 1322).', '最早同时代记载为文鲁曼孔达·桑布瓦拉亚之铭文（1322年起）。')[0],
              '北通戴曼达拉姆之桑布瓦拉亚王国，都帕达伊维杜并有罗阇甘毗兰山堡，自约1322年起计（S159 D5 a，R1 a），时文鲁曼孔达·桑布瓦拉亚即位（1322年5月至1323年5月间，《印度碑铭集》第28卷），用己之纪年，号全世界转轮王并铸钱，经德里征服马八儿（其铭文中断数年）及与毗奢耶那伽罗结盟抗马杜赖苏丹国之其子罗阇那罗衍那，至库马拉·坎帕纳之征服——其将马拉亚·那耶伽败文鲁曼孔丹二世（约1363年；ARE 1919年第267号，塞种纪元1285年）止。名义起始：约1278年（库拉塞卡拉·桑布瓦拉亚，此家族首位有纪年铭文者，此前曾短暂臣属潘地亚）。' + TIER('A', '', '最早同时代记载为文鲁曼孔达·桑布瓦拉亚之铭文（1322年起）。')[1],
              one(1322, 1363, 'Sambuvaraya kings', '桑布瓦拉亚诸王', 'Veṉṟumaṇkoṇḍa\'s accession, the Delhi conquest of Maʿbar, Rājanārāyaṇa\'s alliance with Vijayanagara against the Madurai Sultanate, until Kumāra Kampaṇa\'s conquest (c. 1363).',
                  '文鲁曼孔达即位，德里征服马八儿，罗阇那罗衍那与毗奢耶那伽罗结盟抗马杜赖苏丹国，至库马拉·坎帕纳之征服（约1363年）止。'),
              reason='added (S151 C100, S159 D5 a)')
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
ORD = le('C', 'ordinary for the region.', '本地区一般水平。')
T_LE = le('C', 'standard technology of the time.', '当时通行技术。')
AGR = le('C', 'agrarian kingdom.', '农业王国。')
KG = le('C', 'hereditary kings with royal grants.', '有王家赐地之世袭国王。')
TEMPLE_T = g('B', 'Large stone temples in the Dravidian manner.', '达罗毗荼式大型石构神庙。')
POPN = ('Population: estimate from an assumed density (order of magnitude; every credible value gives the same grade, D11).', '人口：按假定密度估计（数量级；一切可信数值所得等级相同，D11）。')
def J(a, y, nen, nzh, p):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + POPN[0], '面积：' + nzh + '（推算；数量级）。' + POPN[1])
def G(a, y, snap, p, ent='Cliopatria', extra=('', '')):
    return (a, y, 'gis', 'cliopatria', 'disputed', p, y, 'estimate', W, 'disputed', f'Area: {ent} polygon {snap}, {a} thousand km².{extra[0]} ' + POPN[0], f'面积：{ent} {snap}多边形，{a}千平方公里。{extra[1]}' + POPN[1])
SPEC = {}
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)

# --- First Pandyan Empire (P01370)
PN1_P = [
    X3(560, 640, 'Kaḍuṅkōṉ to Seliyaṉ Seṇḍaṉ', '卡敦贡至塞利扬·森丹',
       'From Kaḍuṅkōṉ\'s overthrow of the Kalabhras (c. 560): Māravarman Avaniśūlāmaṇi and Seliyaṉ Seṇḍaṉ\'s campaign into the Chera country, until the accession of Arikēsari Māravarman (640).',
       '自卡敦贡推翻卡拉布拉（约560年）起：摩罗跋摩·阿瓦尼苏拉玛尼及塞利扬·森丹进兵哲罗国，至阿里克萨里·摩罗跋摩即位（640年）止。',
       J(48, 600, 'the Madurai and Tirunelveli country', '马杜赖与蒂鲁内尔维利一带', 1.3),
       CC(AGR, g('B', 'Overthrew the Kalabhras; Seṇḍaṉ campaigned into the Chera country.', '推翻卡拉布拉；森丹进兵哲罗国。'), le('C', 'known mainly from later grants.', '主要见于后世铜版。'), T_LE, KG, ORD)),
    X3(640, 765, 'Arikēsari Māravarman to Rājasiṃha I', '阿里克萨里·摩罗跋摩至罗阇僧诃一世',
       'From the accession of Arikēsari Māravarman (640): the wars with the Pallavas of Kāñcī and the Chalukyas, the Tamil Śaiva saints at Madurai and the rock-cut cave temples, until the accession of Varaguṇavarman I (765).',
       '自阿里克萨里·摩罗跋摩即位（640年）起：与建志帕拉瓦及遮娄其之战，马杜赖之泰米尔湿婆派圣徒与凿岩石窟神庙，至瓦拉古纳跋摩一世即位（765年）止。',
       G(77.5, 700, '592–910 CE (Pandya Dynasty)', 2.1),
       CC(g('B', 'The pearl fishery and the port of Korkai.', '采珠业与科凯港。'), g('B', 'Long wars with the Pallavas; Kīrtivarman II lost his south to the Pandyas.', '与帕拉瓦长期作战；吉帝跋摩二世南境失于潘地亚。'),
          g('B', 'Tamil bhakti hymns and rock-cut cave temples.', '泰米尔虔信颂诗与凿岩石窟神庙。'), T_LE, KG, ORD)),
    X3(765, 862, 'Varaguṇavarman I and Śrīmāra Śrīvallabha', '瓦拉古纳跋摩一世与室利摩罗·室利跋罗婆',
       'From the accession of Varaguṇavarman I (Neḍuñjaḍaiyaṉ, 765): the conquest of the Kongu country and of Venad with the sack of Vizhinjam, the Velvikudi and Madras Museum grants, and Śrīmāra Śrīvallabha\'s invasion of Sri Lanka, until Sena II of Anuradhapura sacked Madurai and set up Varaguṇavarman II (862).',
       '自瓦拉古纳跋摩一世（内敦贾代扬，765年）即位起：征服孔古与韦纳德并劫维津贾姆，维尔维库迪与马德拉斯博物馆铜版，及室利摩罗·室利跋罗婆入侵锡兰，至阿努拉德普勒之塞纳二世劫掠马杜赖并立瓦拉古纳跋摩二世（862年）止。',
       J(88, 800, 'the Pandya country with the Kongu country and southern Kerala (the Cliopatria 592–910 polygon of 77.5 thousand km² leaves out Kongu)', '潘地亚国连同孔古与喀拉拉南部（Cliopatria 592—910年多边形7.75万平方公里不含孔古）', 2.4),
       CC(g('B', 'Pearl and spice trade through Korkai and Vizhinjam.', '经科凯与维津贾姆之珍珠与香料贸易。'), g('B', 'Conquered Kongu and Venad and invaded Sri Lanka.', '征服孔古与韦纳德并入侵锡兰。'),
          g('B', 'Velvikudi grant; Vaiṣṇava and Śaiva temples.', '维尔维库迪铜版；毗湿奴派与湿婆派神庙。'), T_LE, KG, ORD)),
    X3(862, 920, 'Varaguṇavarman II to Rājasiṃha II', '瓦拉古纳跋摩二世至罗阇僧诃二世',
       'From Sena II\'s installation of Varaguṇavarman II (862): the defeat at Śrīpurambiyam (c. 885) by the Pallavas, Gangas and Cholas, the loss of Kongu to Āditya I, until Parāntaka I Chola took Madurai and defeated Rājasiṃha II at Vellur (c. 910–920).',
       '自塞纳二世立瓦拉古纳跋摩二世（862年）起：于室利补朗比亚姆为帕拉瓦、恒伽与朱罗所败（约885年），孔古失于阿迭多一世，至朱罗帕兰塔卡一世取马杜赖并于韦卢尔败罗阇僧诃二世（约910—920年）止。',
       G(77.5, 880, '592–910 CE (Pandya Dynasty)', 2.0),
       CC(AGR, le('C', 'defeated at Śrīpurambiyam and conquered by the Cholas.', '败于室利补朗比亚姆，为朱罗所征服。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD))]
if A3:
    PN1_P.append(X3(946, 966, 'Reign of Vīra Pāṇḍya', '维拉·潘地亚时期',
                    'From the gap (920–946): Vīra Pāṇḍya\'s rule in his own regnal years, his victory over a Chola king, until Āditya II killed him after the battle of Chevur (c. 966).',
                    '中断（920—946年）之后：维拉·潘地亚以己之纪年统治，胜一朱罗之王，至阿迭多二世于谢武尔之战后杀之（约966年）止。',
                    J(40, 955, 'the Madurai and Tirunelveli country under Vīra Pāṇḍya', '维拉·潘地亚治下之马杜赖与蒂鲁内尔维利一带', 1.05),
                    CC(AGR, g('B', 'Repulsed Gaṇḍarāditya and killed a Chola king.', '击退甘陀罗阿迭多，杀一朱罗之王。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD)))
SPEC[PN1] = PN1_P
# --- Second Pandyan Empire (P01371)
SPEC[PN2] = [
    X3(1216, 1251, 'Māravarman Sundara Pāṇḍya I and II', '摩罗跋摩·孙陀罗·潘地亚一世与二世',
       'From the accession of Māravarman Sundara Pāṇḍya I (1216): the burning of Thanjavur and Uraiyur and the coronation at Āyirattaḷi, the Hoysala interventions for the Cholas and Māravarman Sundara II\'s reign, until the accession of Jaṭāvarman Sundara Pāṇḍya I (1251).',
       '自摩罗跋摩·孙陀罗·潘地亚一世即位（1216年）起：焚坦贾武尔与乌拉尤尔并于阿伊拉塔利加冕，曷萨拉为朱罗之干预及摩罗跋摩·孙陀罗二世之统治，至贾塔跋摩·孙陀罗·潘地亚一世即位（1251年）止。',
       G(52.2, 1230, '1220–1235 CE (Pandya Empire)', 1.5),
       CC(g('B', 'Pearl fishery and ports of the Pandya coast.', '潘地亚海岸之采珠业与港口。'), g('B', 'Sacked Thanjavur and Uraiyur and reduced the Cholas to tribute.', '劫掠坦贾武尔与乌拉尤尔，令朱罗纳贡。'),
          g('B', 'Temple endowments at Madurai and Srirangam.', '马杜赖与斯里兰甘之神庙捐赠。'), T_LE, KG, ORD)),
    X3(1251, 1268, 'Reign of Jaṭāvarman Sundara Pāṇḍya I', '贾塔跋摩·孙陀罗·潘地亚一世时期',
       'From the accession of Jaṭāvarman Sundara Pāṇḍya I (1251): the siege of Sēndamaṅgalam (1254), the invasion of Sri Lanka (1258), the victory over the Kakatiyas at Muttukur, the defeat of the Hoysalas in the Kaveri country and the gilding of Srirangam and Chidambaram, until the accession of Māravarman Kulaśēkhara I (1268).',
       '自贾塔跋摩·孙陀罗·潘地亚一世即位（1251年）起：围森丹曼加拉姆（1254年），入侵锡兰（1258年），于穆图库尔胜卡卡提亚，于高韦里河流域败曷萨拉，并为斯里兰甘与吉丹伯勒姆贴金，至摩罗跋摩·库拉塞卡拉一世即位（1268年）止。',
       G(220.1, 1255, '1250–1259 CE (Pandya Empire)', 6.0),
       CC(g('B', 'Wealth from pearls and the horse trade.', '珍珠与马匹贸易之财富。'), g('A', 'Conquests from Sri Lanka to Nellore over the Kadavas, Hoysalas and Kakatiyas (SII 12).', '自锡兰至内洛尔征服卡达瓦、曷萨拉与卡卡提亚（《南印度铭文》第12卷）。'),
          g('B', 'Gilded the shrines of Srirangam and Chidambaram.', '为斯里兰甘与吉丹伯勒姆之神殿贴金。'), TEMPLE_T, g('B', 'Collateral princes ruling provinces under the king at Madurai.', '旁系王子于马杜赖之王下分治诸省。'), ORD)),
    X3(1268, 1310, 'Reign of Māravarman Kulaśēkhara I', '摩罗跋摩·库拉塞卡拉一世时期',
       'From the accession of Māravarman Kulaśēkhara I (1268): the defeat of Rājendra III and the Hoysala Rāmanātha (1279), the conquest of Sri Lanka and the Tooth Relic (1284), Marco Polo\'s Maabar and the Arab horse trade, until his death and the war between his sons (1310).',
       '自摩罗跋摩·库拉塞卡拉一世即位（1268年）起：败罗贞陀罗三世与曷萨拉之罗摩那陀（1279年），征服锡兰并取佛牙（1284年），马可·波罗之马八儿与阿拉伯马匹贸易，至其死与诸子之争（1310年）止。',
       G(218.1, 1290, '1260–1313 CE (Pandya Empire)', 6.2),
       CC(g('A', 'Marco Polo\'s Maabar: pearls and the Arab horse trade of Kayal.', '马可·波罗之马八儿：卡亚尔之珍珠与阿拉伯马匹贸易。'), g('A', 'Ended the Cholas and Kadavas, held the Hoysalas and took Sri Lanka.', '终结朱罗与卡达瓦，制曷萨拉，取锡兰。'),
          g('B', 'Temple building at Madurai and Tirunelveli.', '马杜赖与蒂鲁内尔维利之神庙营建。'), TEMPLE_T, g('B', 'Several crowned princes under one primary king (Marco Polo\'s five brothers).', '一主王下有数位加冕王子（马可·波罗之五兄弟）。'), ORD)),
    X3(1310, 1345, 'Civil war and the Delhi conquest', '内战与德里征服时期',
       'From the death of Māravarman Kulaśēkhara I (1310): the war between Vīra Pāṇḍya IV and Sundara Pāṇḍya IV, Malik Kafur\'s raid on Madurai (1311), Ulugh Khan\'s annexation of Maʿbar (1323) and the princes\' retreat to the far south, until the last records of Vīra Pāṇḍya IV (c. 1345).',
       '自摩罗跋摩·库拉塞卡拉一世死（1310年）起：维拉·潘地亚四世与孙陀罗·潘地亚四世之战，马利克·卡富尔袭掠马杜赖（1311年），乌鲁格汗并马八儿（1323年），诸王子退守最南部，至维拉·潘地亚四世之最后铭文（约1345年）止。',
       J(30, 1330, 'the far south (Tirunelveli) after the Delhi conquest of Madurai', '德里征服马杜赖后之最南部（蒂鲁内尔维利）', 0.85),
       CC(AGR, le('C', 'civil war and defeat by Delhi.', '内战并为德里所败。'), le('C', 'little recorded.', '记载甚少。'), T_LE, le('C', 'rival princes.', '诸王子争立。'), ORD))]
# --- Chera Perumals (P01373)
SPEC[CHE] = [
    X3(844, 905, 'Sthāṇu Ravi to Kōda Kōda', '斯塔努·拉维至科达·科达',
       'From Sthāṇu Ravi Kulaśēkhara (c. 844): the Quilon Syrian copper plates (c. 849), the astronomer Śaṅkaranārāyaṇa at Mahōdayapuram, the alliance with the Chola Āditya I and the Bhakti kings Kulaśēkhara Āḻvār and Cēramāṉ Perumāḷ, until the accession of Kōda Ravi (905).',
       '自斯塔努·拉维·库拉塞卡拉（约844年）起：奎隆叙利亚铜版（约849年），天文学家商羯罗那罗衍那于摩诃陀耶补罗，与朱罗阿迭多一世之同盟，及虔信派诸王库拉塞卡拉·阿尔瓦尔与哲罗曼·佩鲁马尔，至科达·拉维即位（905年）止。',
       J(26, 870, 'central Kerala from the Palghat gap to Vembanad, with chiefdoms to Venad', '自帕拉卡德山口至文巴纳德之喀拉拉中部，连同直至韦纳德之诸酋邦', 0.55),
       CC(g('B', 'Spice ports trading with West Asia; merchant guilds Maṇigrāmam and Añjuvaṇṇam.', '与西亚通商之香料港口；商会摩尼格拉曼与安朱万南。'), le('C', 'allied with the Cholas.', '与朱罗结盟。'),
          g('B', 'Bhakti poetry of Kulaśēkhara Āḻvār and Cēramāṉ Perumāḷ.', '库拉塞卡拉·阿尔瓦尔与哲罗曼·佩鲁马尔之虔信诗。'), g('B', 'Śaṅkaranārāyaṇa\'s observatory at Mahōdayapuram (869).', '商羯罗那罗衍那于摩诃陀耶补罗之观象台（869年）。'), KG, ORD)),
    X3(905, 962, 'Kōda Ravi and Indu Kōda', '科达·拉维与因杜·科达',
       'From the accession of Kōda Ravi (905): the close alliance with the Chola Parāntaka I and the marriages with the Chola house, until the accession of Bhāskara Ravi (962).',
       '自科达·拉维即位（905年）起：与朱罗帕兰塔卡一世紧密结盟并与朱罗王室联姻，至巴斯卡拉·拉维即位（962年）止。',
       J(27, 930, 'central and southern Kerala', '喀拉拉中部与南部', 0.6),
       CC(g('B', 'Spice trade through Kollam and Mahōdayapuram.', '经奎隆与摩诃陀耶补罗之香料贸易。'), le('C', 'no wars of note recorded.', '无重要战事之记载。'), le('C', 'temple grants.', '神庙赐地。'), T_LE, KG, ORD)),
    X3(962, 1021, 'Reign of Bhāskara Ravi', '巴斯卡拉·拉维时期',
       'From the accession of Bhāskara Ravi Manukulāditya (962): the Jewish copper plates of Cochin (c. 1000), Rājarāja I\'s attack on Kandalur Salai and the Chola conquest of Kerala under Rājendra I, until the accession of Ravi Kōda (1021).',
       '自巴斯卡拉·拉维·摩奴俱罗阿迭多即位（962年）起：科钦犹太铜版（约1000年），罗阇罗阇一世攻坎达卢尔萨拉，及罗贞陀罗一世时朱罗征服喀拉拉，至拉维·科达即位（1021年）止。',
       J(30, 1000, 'Kerala from Kolathunadu to Venad', '自科拉图纳杜至韦纳德之喀拉拉', 0.65),
       CC(g('B', 'Charters for Jewish and Christian merchant guilds.', '赐犹太与基督徒商会之特许状。'), le('C', 'defeated by Rājarāja I.', '为罗阇罗阇一世所败。'), le('C', 'temple grants.', '神庙赐地。'), T_LE, KG, ORD)),
    X3(1021, 1089, 'Under Chola supremacy', '朱罗宗主时期',
       'From the accession of Ravi Kōda Rājasiṃha (1021): Chola armies and viceroys in Kerala, the reigns of Rāja Rāja, Ravi Rāma and Āditya Kōda, until the coronation of Rāma Kulaśēkhara (c. 1089).',
       '自拉维·科达·罗阇僧诃即位（1021年）起：朱罗军队与副王在喀拉拉，罗阇·罗阇、拉维·拉玛与阿迭多·科达之统治，至拉玛·库拉塞卡拉加冕（约1089年）止。',
       J(25, 1050, 'central Kerala under Chola supremacy', '朱罗宗主下之喀拉拉中部', 0.54),
       CC(g('B', 'Spice ports kept their West Asian trade.', '香料港口保有西亚贸易。'), le('C', 'under Chola supremacy.', '处朱罗宗主之下。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD)),
    X3(1089, 1124, 'Reign of Rāma Kulaśēkhara', '拉玛·库拉塞卡拉时期',
       'From the coronation of Rāma Kulaśēkhara (c. 1089): the wars with the Cholas over Venad and the Perunna inscription (1099), until the dissolution of the kingdom (c. 1124).',
       '自拉玛·库拉塞卡拉加冕（约1089年）起：与朱罗争韦纳德之战及佩伦纳铭文（1099年），至王国解体（约1124年）止。',
       J(24, 1100, 'central Kerala', '喀拉拉中部', 0.52),
       CC(g('B', 'Kollam and Mahōdayapuram ports.', '奎隆与摩诃陀耶补罗之港口。'), le('C', 'wars with the Cholas over Venad.', '与朱罗争韦纳德。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD))]
# --- Chola Empire (P00342)
CH1 = X3(848, 907, 'Vijayālaya and Āditya I', '毗阇耶罗耶与阿迭多一世',
         'From Vijayālaya\'s capture of Thanjavur (c. 848): the Nisumbhasūdanī temple, Āditya I\'s part at Śrīpurambiyam (c. 885), the conquest of Tondaimandalam from Aparājita (897) and of the Kongu country, until the accession of Parāntaka I (907).',
         '自毗阇耶罗耶夺取坦贾武尔（约848年）起：尼孙巴苏达尼神庙，阿迭多一世参与室利补朗比亚姆之战（约885年），自阿波罗吉多手中征服通戴曼达拉姆（897年）与孔古，至帕兰塔卡一世即位（907年）止。',
         G(64.3, 905, '900–921 CE (Chola Empire)', 1.8, extra=(' The snapshots of 850–885 (3.1) and 886–897 (7.0) show the kingdom before Tondaimandalam.', '850—885年（3.1）与886—897年（7.0）之快照为取通戴曼达拉姆以前之王国。')),
         CC(g('B', 'The rice economy of the Kaveri delta.', '高韦里河三角洲之稻作经济。'), g('B', 'Conquered Tondaimandalam and Kongu.', '征服通戴曼达拉姆与孔古。'), g('B', 'Early Chola temples (Vijayālaya Cōḻīśvaram).', '早期朱罗神庙（毗阇耶罗耶朱罗自在天庙）。'), T_LE, KG, ORD))
CH2 = X3(907 if A2 else 897, 949, 'Parāntaka I to Takkolam' if A2 else 'Āditya I and Parāntaka I', '帕兰塔卡一世至塔克科拉姆' if A2 else '阿迭多一世与帕兰塔卡一世',
         ('From the accession of Parāntaka I (907): ' if A2 else 'From Āditya I\'s conquest of Tondaimandalam (897): ') + 'the conquest of Madurai and the victory at Vellur over the Pandyas and Sinhalese, the invasion of Sri Lanka, the victory over the Rashtrakutas at Vallala and the Uttaramerur inscriptions on village assemblies (919–921), until the defeat at Takkolam (949).',
         ('自帕兰塔卡一世即位（907年）起：' if A2 else '自阿迭多一世征服通戴曼达拉姆（897年）起：') + '征服马杜赖并于韦卢尔胜潘地亚与僧伽罗，入侵锡兰，于瓦拉拉胜罗湿陀罗拘陀，及乌塔拉梅鲁尔关于村会之铭文（919—921年），至塔克科拉姆之败（949年）止。',
         G(130.7, 925, '922–935 CE (Chola Empire)', 3.6),
         CC(g('B', 'Delta agriculture and temple economies.', '三角洲农业与神庙经济。'), g('A', 'Conquered the Pandya country and invaded Sri Lanka; defeated the Rashtrakutas at Vallala.', '征服潘地亚国并入侵锡兰；于瓦拉拉败罗湿陀罗拘陀。'),
            g('B', 'Gilded the Chidambaram shrine; early Chola temples.', '为吉丹伯勒姆神殿贴金；早期朱罗神庙。'), TEMPLE_T, g('B', 'Uttaramerur rules for electing village assemblies.', '乌塔拉梅鲁尔选举村会之规章。'), ORD))
SPEC[CHO] = ([CH1] if A2 else []) + [CH2,
    X3(949, 985, 'From Takkolam to Uttama', '自塔克科拉姆至乌塔摩',
       'From the defeat at Takkolam (949), when the Rashtrakutas held Tondaimandalam: the short reigns of Gaṇḍarāditya and Ariñjaya, Parāntaka II\'s recovery, the war with Vīra Pāṇḍya and the battle of Chevur, the murder of Āditya II and Uttama\'s reign, until the accession of Rājarāja I (985).',
       '自塔克科拉姆之败（949年，罗湿陀罗拘陀据通戴曼达拉姆）起：甘陀罗阿迭多与阿林阇耶之短暂统治，帕兰塔卡二世之恢复，与维拉·潘地亚之战及谢武尔之战，阿迭多二世遇刺与乌塔摩之统治，至罗阇罗阇一世即位（985年）止。',
       G(111.5, 970, '970–999 CE (Chola Empire)', 3.4),
       CC(g('B', 'Delta agriculture and temple economies.', '三角洲农业与神庙经济。'), g('B', 'Lost Tondaimandalam, then defeated Vīra Pāṇḍya at Chevur.', '失通戴曼达拉姆，后于谢武尔败维拉·潘地亚。'),
          g('B', 'Sembiyan Mahādevī\'s temples and early Chola bronzes.', '森比扬·摩诃提毗之神庙与早期朱罗铜像。'), g('B', 'Lost-wax bronzes of high quality.', '高水平失蜡铜像。'), g('B', 'Royal officials and village assemblies.', '王家官员与村会。'), ORD)),
    X3(985, 1044, 'Rājarāja I and Rājendra I', '罗阇罗阇一世与罗贞陀罗一世',
       'From the accession of Rājarāja I (985): Kandalur Salai, the conquest of northern Sri Lanka (993), of Gangavāḍi (1004) and of the Maldives, the land survey (1001) and the Bṛhadīśvara temple (1010), Rājendra I\'s conquest of Sri Lanka (1017–1018), the Gangetic expedition, Gaṅgaikoṇḍa Cōḻapuram and the raid on Śrīvijaya (1025), until the accession of Rājādhirāja I (1044).',
       '自罗阇罗阇一世即位（985年）起：坎达卢尔萨拉，征服锡兰北部（993年）、恒伽瓦迪（1004年）与马尔代夫，土地丈量（1001年）与布里哈迪斯瓦拉神庙（1010年），罗贞陀罗一世征服锡兰（1017—1018年），恒河远征，恒河征服者朱罗城与袭击室利佛逝（1025年），至罗阇地罗阇一世即位（1044年）止。',
       J(400, 1030, 'the Tamil country, Kerala, Gangavāḍi and Nolambavāḍi, northern Sri Lanka and the Maldives (the Cliopatria 1018–1027 polygon of 512 thousand km² includes Vengi, a protected kingdom not counted under §7b, and campaign areas)', '泰米尔地区、喀拉拉、恒伽瓦迪与诺兰巴瓦迪、锡兰北部与马尔代夫（Cliopatria 1018—1027年多边形51.2万平方公里含受保护而依§7b不计之文耆及征战地区）', 12.0),
       CC(g('A', 'Maritime trade with Song China and Southeast Asia; merchant guilds and temple banks.', '与宋朝及东南亚之海上贸易；商会与神庙银行。'), g('A', 'Conquered Sri Lanka and the Maldives; Gangetic expedition and the Śrīvijaya raid.', '征服锡兰与马尔代夫；恒河远征与袭击室利佛逝。'),
          g('A', 'The Bṛhadīśvara temple (1010) and Gaṅgaikoṇḍa Cōḻapuram.', '布里哈迪斯瓦拉神庙（1010年）与恒河征服者朱罗城。'), g('A', 'The 66-metre granite vimāna of Thanjavur; a navy that reached Sumatra.', '坦贾武尔高66米之花岗岩神殿塔；远达苏门答腊之海军。'),
          g('A', 'Land survey of 1001, a central bureaucracy and village assemblies.', '1001年之土地丈量、中央官僚与村会。'), g('B', 'Temple-centred society with merchant and artisan guilds.', '以神庙为中心之社会，有商人与工匠行会。'))),
    X3(1044, 1070, 'Rājādhirāja I to Adhirājendra', '罗阇地罗阇一世至阿底罗阇因陀罗',
       'From the accession of Rājādhirāja I (1044): the Chalukya wars over Vengi, the coronation at Kalyāṇī, the battle of Koppam (1054), Vīrarājendra\'s victory at Vijayawada (1068) and Adhirājendra\'s death in a civil disturbance, until Kulottuṅga I took the throne (1070).',
       '自罗阇地罗阇一世即位（1044年）起：与遮娄其争文耆之战，于卡利亚尼加冕，科帕姆之战（1054年），毗罗罗阇因陀罗于维杰亚瓦达之胜（1068年）及阿底罗阇因陀罗死于内乱，至俱罗同伽一世即位（1070年）止。',
       J(380, 1055, 'the empire before the loss of Sri Lanka (the Cliopatria 1056–1093 polygon of 507 thousand km² includes Vengi)', '失锡兰以前之帝国（Cliopatria 1056—1093年多边形50.7万平方公里含文耆）', 11.5),
       CC(g('A', 'Maritime trade and guild networks across the Bay of Bengal.', '横跨孟加拉湾之海上贸易与行会网络。'), g('A', 'Repeated victories over the Western Chalukyas (Koppam, Vijayawada).', '屡胜西遮娄其（科帕姆、维杰亚瓦达）。'),
          g('B', 'Temple building continued at Gaṅgaikoṇḍa Cōḻapuram.', '恒河征服者朱罗城继续营建神庙。'), g('B', 'Large irrigation tanks and temples.', '大型灌溉水塘与神庙。'), g('A', 'Central bureaucracy and royal revenue survey.', '中央官僚与王家税收丈量。'), g('B', 'Temple-centred society with guilds.', '以神庙为中心、有行会之社会。'))),
    X3(1070, 1122, 'Reign of Kulottuṅga I', '俱罗同伽一世时期',
       'From the accession of Kulottuṅga I (1070): the loss of Sri Lanka to Vijayabāhu I, the incorporation of Vengi (1075–1076), the abolition of tolls, the embassy to Song China (1077) and the Kaliṅga war (c. 1110), until the accession of Vikrama Chola (1122).',
       '自俱罗同伽一世即位（1070年）起：锡兰失于维阇耶巴忽一世，并文耆（1075—1076年），废关税，遣使宋朝（1077年）及羯陵伽之战（约1110年），至毗迦罗摩·朱罗即位（1122年）止。',
       J(330, 1100, 'the Tamil country with Vengi, after the loss of Sri Lanka (the Cliopatria polygons give 371–436 thousand km² in 1094–1110)', '失锡兰后之泰米尔地区连同文耆（Cliopatria 1094—1110年多边形为37.1万至43.6万平方公里）', 8.6),
       CC(g('A', 'Abolished tolls; embassy and trade with Song China.', '废关税；遣使并通商宋朝。'), g('B', 'Lost Sri Lanka but held Vengi and raided Kaliṅga.', '失锡兰而保文耆，并袭羯陵伽。'),
          g('B', 'Kaliṅgattupparaṇi and temple building.', '《羯陵伽战歌》与神庙营建。'), g('B', 'Large temples and irrigation works.', '大型神庙与水利工程。'), g('B', 'Resurvey of the land (1086).', '重新丈量土地（1086年）。'), g('B', 'Temple-centred society with guilds.', '以神庙为中心、有行会之社会。'))),
    X3(1122, 1178, 'Vikrama to Rājādhirāja II', '毗迦罗摩至罗阇地罗阇二世',
       'From the accession of Vikrama Chola (1122): the loss of Gangavāḍi to the Hoysalas, the Periya Purāṇam of Sēkkiḻār under Kulottuṅga II, the Airāvateśvara temple at Darasuram under Rājarāja II and the Pandyan civil war, until the accession of Kulottuṅga III (1178).',
       '自毗迦罗摩·朱罗即位（1122年）起：恒伽瓦迪失于曷萨拉，俱罗同伽二世时塞基拉尔之《大往世书》，罗阇罗阇二世时达拉苏拉姆之爱罗婆多自在天庙，及潘地亚内战，至俱罗同伽三世即位（1178年）止。',
       G(265.9, 1160, '1152–1176 CE (Chola Empire)', 8.0),
       CC(g('B', 'Agrarian and temple economy with maritime trade.', '农业与神庙经济，兼海上贸易。'), g('B', 'Intervened in the Pandyan civil war against Sri Lanka.', '干预潘地亚内战，与锡兰对抗。'),
          g('A', 'The Periya Purāṇam and the Airāvateśvara temple at Darasuram.', '《大往世书》与达拉苏拉姆之爱罗婆多自在天庙。'), TEMPLE_T, g('B', 'Royal administration with growing local chiefs.', '王家行政，地方首领渐强。'), g('B', 'Temple-centred society with guilds.', '以神庙为中心、有行会之社会。'))),
    X3(1178, 1216, 'Reign of Kulottuṅga III', '俱罗同伽三世时期',
       'From the accession of Kulottuṅga III (1178): his campaigns in the Pandya country and the sack of Madurai (c. 1205), the Kampahareśvara temple at Tribhuvanam and the rise of feudatory chiefs, until the accession of Rājarāja III (1216).',
       '自俱罗同伽三世即位（1178年）起：其于潘地亚国之征伐与劫掠马杜赖（约1205年），特里布瓦南之坎帕哈雷斯瓦拉神庙及藩属首领之兴起，至罗阇罗阇三世即位（1216年）止。',
       G(175.9, 1195, '1177–1215 CE (Chola Empire)', 5.5),
       CC(g('B', 'Agrarian and temple economy.', '农业与神庙经济。'), g('B', 'Sacked Madurai and intervened in the Pandya succession.', '劫掠马杜赖，干预潘地亚继位。'),
          g('B', 'The Kampahareśvara temple at Tribhuvanam.', '特里布瓦南之坎帕哈雷斯瓦拉神庙。'), TEMPLE_T, g('B', 'Royal administration with powerful feudatories.', '王家行政与强大藩属。'), ORD)),
    X3(1216, 1279, 'Rājarāja III and Rājendra III', '罗阇罗阇三世与罗贞陀罗三世',
       'From the accession of Rājarāja III (1216): the Pandya sack of Thanjavur, the Hoysala protection, Kopperuñjiṅga\'s capture of the king (1231), Rājendra III\'s wars with the Pandyas and Hoysalas, until his defeat by Māravarman Kulaśēkhara I (1279).',
       '自罗阇罗阇三世即位（1216年）起：潘地亚劫掠坦贾武尔，曷萨拉之保护，科佩伦金加俘王（1231年），罗贞陀罗三世与潘地亚、曷萨拉之战，至其为摩罗跋摩·库拉塞卡拉一世所败（1279年）止。',
       G(64.3, 1245, '1241–1249 CE (Chola Empire)', 2.0),
       CC(le('C', 'a reduced Kaveri kingdom.', '缩小之高韦里河王国。'), le('C', 'dependent on Hoysala help; the king captured by a feudatory.', '依赖曷萨拉援助；王为藩属所俘。'), le('C', 'little new building.', '少有新建。'), T_LE, le('C', 'feudatories independent in practice.', '藩属实际独立。'), ORD))]
# --- Eastern Ganga dynasty (P00494)
EG_EARLY = [
    X3(498, 589, 'Indravarman I to Indravarman II', '因陀罗跋摩一世至因陀罗跋摩二世',
       'From the epoch of the Ganga era (c. 498): Indravarman I\'s victory over the Vishnukundin Indrabhaṭṭāraka and his grants from Dantapura, Hastivarman\'s move to Kaliṅganagara and his wars in northern Kaliṅga, until the accession of Dānārṇava (c. 589).',
       '自恒伽纪元起点（约498年）起：因陀罗跋摩一世胜毗湿奴昆丁之因陀罗婆吒罗迦并自檀多补罗颁赐，诃悉底跋摩迁都羯陵伽城并征战羯陵伽北部，至达那罗那婆即位（约589年）止。',
       J(25, 540, 'south Kaliṅga between the Mahendragiri hills and the Vamsadhara (Srikakulam and southern Ganjam)', '摩亨陀罗山与万萨达拉河间之南羯陵伽（斯里卡库拉姆与甘贾姆南部）', 0.46),
       CC(AGR, g('B', 'Indravarman I defeated and killed the Vishnukundin Indrabhaṭṭāraka.', '因陀罗跋摩一世败杀毗湿奴昆丁之因陀罗婆吒罗迦。'), le('C', 'Sanskrit copper-plate grants.', '梵语铜版赐地。'), T_LE, KG, ORD)),
    X3(589, 730, 'Dānārṇava to Guṇārṇava', '达那罗那婆至伽那罗那婆',
       'From the accession of Dānārṇava (c. 589): the kings of Kaliṅganagara and their defence against the Eastern Chalukyas in Madhyama Kaliṅga, until the accession of Devendravarman I (c. 730).',
       '自达那罗那婆即位（约589年）起：羯陵伽城诸王及其抵御东遮娄其于中羯陵伽，至天帝跋摩一世即位（约730年）止。',
       J(30, 650, 'Kaliṅga around Kaliṅganagara', '羯陵伽城周围之羯陵伽', 0.62),
       CC(AGR, le('C', 'defensive wars with the Eastern Chalukyas.', '与东遮娄其之防御战。'), le('C', 'Sanskrit grants.', '梵语赐地。'), T_LE, KG, ORD)),
    X3(730, 840, 'Devendravarman I to Rājendravarman II', '天帝跋摩一世至罗贞陀罗跋摩二世',
       'From the accession of Devendravarman I (c. 730): grants issued from Kaliṅganagara, the Pratihāra and Bhauma-Kara pressure from the north, until the accession of Devendravarman V (c. 840).',
       '自天帝跋摩一世即位（约730年）起：自羯陵伽城颁赐，普拉蒂哈拉与鲍玛-卡拉自北施压，至天帝跋摩五世即位（约840年）止。',
       J(32, 780, 'Kaliṅga around Kaliṅganagara', '羯陵伽城周围之羯陵伽', 0.65),
       CC(AGR, le('C', 'no wars of note recorded.', '无重要战事之记载。'), le('C', 'early temples at Mukhalingam.', '穆卡林加姆之早期神庙。'), T_LE, KG, ORD)),
    X3(840, 980, 'Devendravarman V to Vinayāditya', '天帝跋摩五世至毗那耶阿迭多',
       'From the accession of Devendravarman V (c. 840): the brief Bhauma-Kara overlordship, Eastern Chalukya claims to supremacy under Vijayāditya III, and the kings from Guṇamahārṇava to Kāmārṇava I, until the accession of Vajrahasta IV (c. 980).',
       '自天帝跋摩五世即位（约840年）起：鲍玛-卡拉短暂之宗主地位，毗阇耶阿迭多三世时东遮娄其称宗主，及自伽那摩诃罗那婆至迦摩罗那婆一世诸王，至跋折罗诃悉多四世即位（约980年）止。',
       J(28, 900, 'Kaliṅga around Kaliṅganagara', '羯陵伽城周围之羯陵伽', 0.6),
       CC(AGR, le('C', 'under pressure from the Bhauma-Karas and Eastern Chalukyas.', '受鲍玛-卡拉与东遮娄其之压力。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD)),
    X3(980, 1038, 'Vajrahasta IV to Madhukāmārṇava', '跋折罗诃悉多四世至摩图迦摩罗那婆',
       'From the accession of Vajrahasta IV Aniyaṅkabhīma (c. 980): the revival after the Somavaṃśī interlude, the Madhukeśvara temple at Mukhalingam and the Chola invasion of Kaliṅga under Rājendra I, until the coronation of Vajrahasta V (1038).',
       '自跋折罗诃悉多四世（阿尼扬卡毗摩，约980年）即位起：苏摩婆姆希插曲后之复兴，穆卡林加姆之摩图自在天庙，及罗贞陀罗一世时朱罗入侵羯陵伽，至跋折罗诃悉多五世加冕（1038年）止。',
       J(35, 1000, 'Kaliṅga around Kaliṅganagara', '羯陵伽城周围之羯陵伽', 0.75),
       CC(AGR, le('C', 'revived after the Somavaṃśī interlude; Chola invasion.', '苏摩婆姆希插曲后复兴；朱罗入侵。'), g('B', 'The Madhukeśvara temple at Mukhalingam.', '穆卡林加姆之摩图自在天庙。'), T_LE, KG, ORD))]
EG_1038 = X3(1038, 1077, 'Vajrahasta V and Rājarāja I', '跋折罗诃悉多五世与罗阇罗阇一世',
             'From the coronation of Vajrahasta V (1038): the titles of lord of the three Kaliṅgas, the Śaka era in place of the Ganga era, the wars against the Somavaṃśīs, Rājarāja I\'s victories and his Chola marriage, until the accession of Anantavarman Coḍagaṅga (1077).',
             '自跋折罗诃悉多五世加冕（1038年）起：称三羯陵伽之主，以塞种纪元代恒伽纪元，与苏摩婆姆希之战，罗阇罗阇一世之胜利及其与朱罗之联姻，至阿难多跋摩·遮陀伽伽即位（1077年）止。',
             J(50, 1060, 'Kaliṅga from the Godavari to the Rushikulya (the Cliopatria 1056–1151 polygon of 164 thousand km² is the later kingdom with Utkala)', '自戈达瓦里河至鲁希库利亚河之羯陵伽（Cliopatria 1056—1151年多边形16.4万平方公里为含乌特卡拉之后期王国）', 1.15),
             CC(AGR, g('B', 'Victories over the Somavaṃśīs; Rājarāja I fought the Cholas.', '胜苏摩婆姆希；罗阇罗阇一世与朱罗交战。'), le('C', 'Sanskrit grants to Brahmin settlements.', '赐婆罗门聚落之梵语铜版。'), T_LE, KG, ORD))
EG_LATE = [
    X3(1077, 1150, 'Reign of Anantavarman Coḍagaṅga', '阿难多跋摩·遮陀伽伽时期',
       'From the accession of Anantavarman Coḍagaṅga (1077): the conquest of Utkala from the Somavaṃśīs (by 1114), the wars with the Palas and Cholas, the move to Kaṭaka and the Jagannātha temple at Puri, until the accession of Kāmārṇava (1150).',
       '自阿难多跋摩·遮陀伽伽即位（1077年）起：自苏摩婆姆希手中征服乌特卡拉（至迟1114年），与波罗及朱罗之战，迁都克塔克并建普里贾甘纳特神庙，至迦摩罗那婆即位（1150年）止。',
       G(164.0, 1120, '1056–1151 CE (Eastern Ganga Kingdom)', 4.1),
       CC(g('B', 'Agrarian Odisha with the ports of the Kaliṅga coast.', '奥里萨农业与羯陵伽海岸之港口。'), g('A', 'Conquered Utkala and fought the Palas, Cholas and Kalachuris.', '征服乌特卡拉，与波罗、朱罗及迦罗朱利作战。'),
          g('A', 'The Jagannātha temple at Puri.', '普里贾甘纳特神庙。'), g('B', 'Kaliṅga-style temple towers (rekha deul).', '羯陵伽式神庙塔（雷卡塔）。'), g('B', 'A large kingdom ruled through feudatories and royal grants.', '以藩属与王家赐地统治之大王国。'), ORD)),
    X3(1150, 1238, 'Kāmārṇava to Anaṅgabhīma III', '迦摩罗那婆至阿难伽毗摩三世',
       'From the accession of Kāmārṇava (1150): the wars with the Kalachuris of Ratnapura, the failed Khalji advance (1205) and Anaṅgabhīma III\'s defence against Bengal and conquest of the Sambalpur tract, with the king as deputy of Jagannātha, until the accession of Narasiṃha I (1238).',
       '自迦摩罗那婆即位（1150年）起：与拉塔纳普拉迦罗朱利之战，卡尔吉进兵受挫（1205年），阿难伽毗摩三世抵御孟加拉并征服桑巴尔布尔一带，以王为贾甘纳特之代理，至那罗僧诃一世即位（1238年）止。',
       G(150.8, 1200, '1152–1235 CE (Eastern Ganga Kingdom)', 3.8),
       CC(g('B', 'Agrarian Odisha and temple economies.', '奥里萨农业与神庙经济。'), g('B', 'Repulsed Bengal and took the Sambalpur tract from the Kalachuris.', '击退孟加拉，自迦罗朱利手中夺桑巴尔布尔一带。'),
          g('B', 'Jagannātha cult as state religion.', '贾甘纳特崇拜为国家宗教。'), g('B', 'Kaliṅga-style temples.', '羯陵伽式神庙。'), g('B', 'The king as deputy (rāuta) of Jagannātha; feudatory administration.', '王为贾甘纳特之代理；藩属行政。'), ORD)),
    X3(1238, 1264, 'Reign of Narasiṃha I', '那罗僧诃一世时期',
       'From the accession of Narasiṃha I (1238): the victory over Bengal at Katasin, the siege of Lakhnauti (1244–1245), the title Gajapati (1246) and the Sun Temple at Konark, until the accession of Bhānudeva I (1264).',
       '自那罗僧诃一世即位（1238年）起：于卡塔辛胜孟加拉，围勒克瑙蒂（1244—1245年），称象王（1246年）并建科纳克太阳神庙，至婆奴提婆一世即位（1264年）止。',
       G(151.0, 1250, '1236–1259 CE (Eastern Ganga Kingdom)', 3.9),
       CC(g('B', 'Agrarian Odisha with coastal trade.', '奥里萨农业兼沿海贸易。'), g('A', 'Took the war into Bengal and besieged Lakhnauti.', '进兵孟加拉，围勒克瑙蒂。'),
          g('A', 'The Sun Temple at Konark.', '科纳克太阳神庙。'), g('A', 'Konark\'s chariot temple with iron beams and wheel sundials.', '科纳克战车神庙，有铁梁与轮形日晷。'), g('B', 'Feudatory administration under the Gajapati.', '象王之下之藩属行政。'), ORD)),
    X3(1264, 1352, 'Bhānudeva I to Narasiṃha III', '婆奴提婆一世至那罗僧诃三世',
       'From the accession of Bhānudeva I (1264): the wars with Bengal and the Kakatiyas, Narasiṃha II\'s raids into Bengal and the frontier wars after the Delhi conquest of the Deccan, until the accession of Bhānudeva III (1352).',
       '自婆奴提婆一世即位（1264年）起：与孟加拉及卡卡提亚之战，那罗僧诃二世袭孟加拉，及德里征服德干后之边境战争，至婆奴提婆三世即位（1352年）止。',
       G(205.9, 1280, '1260–1293 CE (Eastern Ganga Kingdom)', 5.3),
       CC(g('B', 'Agrarian Odisha and temple economies.', '奥里萨农业与神庙经济。'), g('B', 'Held its frontiers against Bengal and Delhi.', '于孟加拉与德里之间保其边境。'), g('B', 'Temple building and Sanskrit literature at court.', '神庙营建与宫廷梵语文学。'), g('B', 'Kaliṅga-style temples.', '羯陵伽式神庙。'), g('B', 'Feudatory administration under the Gajapati.', '象王之下之藩属行政。'), ORD)),
    X3(1352, 1435, 'Bhānudeva III to Bhānudeva IV', '婆奴提婆三世至婆奴提婆四世',
       'From the accession of Bhānudeva III (1352): Fīrūz Shāh Tughluq\'s invasion and the tribute (1360–1361), the losses to the Musunuri Nayakas and the Reddis in the south, Narasiṃha IV\'s long reign, until Kapilendra\'s seizure of the throne (1435).',
       '自婆奴提婆三世即位（1352年）起：菲鲁兹沙·图格鲁克入侵并索贡（1360—1361年），南方失于穆苏努里那耶伽与雷迪，那罗僧诃四世之长期统治，至迦毗楞陀罗夺位（1435年）止。',
       J(150, 1400, 'Odisha after the losses in the south (the Cliopatria 1344–1351 polygon has 205.7 thousand km²)', '南方失地后之奥里萨（Cliopatria 1344—1351年多边形为20.57万平方公里）', 4.2),
       CC(g('B', 'Agrarian Odisha and the Jagannātha temple economy.', '奥里萨农业与贾甘纳特神庙经济。'), le('C', 'invaded by Delhi and defeated in the south.', '为德里所侵，南方战败。'), g('B', 'Jagannātha cult; Sanskrit and early Odia literature.', '贾甘纳特崇拜；梵语与早期奥里亚语文学。'), T_LE, le('C', 'a weakened court ended by a coup.', '朝廷衰弱，终于政变。'), ORD))]
SPEC[EGA] = (EG_EARLY + [EG_1038] if D1 == 'a' else [EG_1038] if D1 == 'c' else []) + EG_LATE

# rephase the legacy polities
for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

# --- adds: measures and grades
ADDSPEC = {}
if KAD:
    ADDSPEC[KAD] = [(J(25, 1235, 'the Pennai and Vellar country around Sēndamaṅgalam, with Chidambaram', '森丹曼加拉姆周围之本奈河与韦拉尔河一带，连同吉丹伯勒姆', 0.72),
                     CC(AGR, g('B', 'Captured the Chola king and defeated the Hoysalas at Perumbalur.', '俘朱罗之王，于佩伦巴卢尔败曷萨拉。'), g('B', 'The southern and eastern gopuras of Chidambaram.', '吉丹伯勒姆之南门塔与东门塔。'), T_LE, KG, ORD)),
                    (J(45, 1260, 'the old Pallava country from Chidambaram to Kāñcī and Tirupati', '自吉丹伯勒姆至建志与蒂鲁帕蒂之帕拉瓦故地', 1.3),
                     CC(AGR, g('B', 'Wars with the Telugu chiefs, the Hoysalas and the Pandyas.', '与泰卢固诸首领、曷萨拉及潘地亚作战。'), le('C', 'temple grants in the Arcot country.', '阿尔果德一带之神庙赐地。'), T_LE, KG, ORD))]
if SAM:
    ADDSPEC[SAM] = [(J(20, 1340, 'northern Tondaimandalam around Paḍaivīḍu (Vellore and Tiruvannamalai)', '帕达伊维杜周围之北通戴曼达拉姆（韦洛尔与蒂鲁瓦纳马莱）', 0.58),
                     CC(AGR, g('B', 'Allied with Vijayanagara against the Madurai Sultanate; the Rājagambhīram fort.', '与毗奢耶那伽罗结盟抗马杜赖苏丹国；罗阇甘毗兰堡。'), le('C', 'temple grants.', '神庙赐地。'), T_LE, KG, ORD))]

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
                      note_en=v[10], note_zh=v[11], source=W)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row)
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else 'unknown', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh,
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        if row(rid)['polity_id'] != pid:
            d.move_rulers([rid], pid, reason='belongs to this polity (S159)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DEL(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
KO, MAHA, MAD, CHK, GAJ_T, KING = 'title.ko', 'title.maharaja', 'title.maharajadhiraja', 'title.chakravarti', 'title.gajapati', 'title.king'

# First Pandyan Empire
LP = ('enwiki "Pandya dynasty" (medieval Pandyas)', '英文维基“潘地亚”（中世纪潘地亚）')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R002537', 'Kaḍuṅkōṉ', '卡敦贡', 560, 590, 'restored Pandya rule after the Kalabhras (Velvikudi grant; Karashima\'s dates)', '卡拉布拉之后恢复潘地亚统治（维尔维库迪铜版；唐岛昇之年代）', 'Kadungon'),
        ('R002538', 'Māravarman Avaniśūlāmaṇi', '摩罗跋摩·阿瓦尼苏拉玛尼', 590, 620, 'son of Kaḍuṅkōṉ', '卡敦贡之子', 'Maravarman Avanisulamani'),
        ('R002539', 'Seliyaṉ Seṇḍaṉ', '塞利扬·森丹', 620, 650, 'campaigned into the Chera country; enwiki dates overlap his successor\'s', '进兵哲罗国；英文维基之年代与其继承者重叠', 'Seliyan Sendan'),
        ('R002540', 'Arikēsari Māravarman', '阿里克萨里·摩罗跋摩', 640, 670, 'fought the Pallavas', '与帕拉瓦作战', 'Arikesari Maravarman'),
        ('R002541', 'Kōccaḍaiyaṉ Raṇadhīra', '科查代扬·拉纳迪拉', 670, 710, '', '', 'Ko Chadaiyan Ranadhira'),
        ('R002542', 'Māravarman Rājasiṃha I', '摩罗跋摩·罗阇僧诃一世', 710, 765, 'fought Nandivarman II Pallavamalla', '与难提跋摩二世帕拉瓦摩罗作战', 'Maravarman Rajasimha I'),
        ('R002543', 'Neḍuñjaḍaiyaṉ Varaguṇavarman I', '内敦贾代扬·瓦拉古纳跋摩一世', 765, 815, 'Jaṭila Parāntaka; conquered Kongu and Venad (Velvikudi and Madras Museum plates)', '贾蒂拉·帕兰塔卡；征服孔古与韦纳德（维尔维库迪与马德拉斯博物馆铜版）', 'Varagunavarman I'),
        ('R002544', 'Śrīmāra Śrīvallabha', '室利摩罗·室利跋罗婆', 815, 862, 'invaded Sri Lanka; killed when Sena II sacked Madurai', '入侵锡兰；塞纳二世劫掠马杜赖时被杀', 'Srimara Srivallabha'),
        ('R002545', 'Varaguṇavarman II', '瓦拉古纳跋摩二世', 862, 880, 'set up by Sena II; defeated at Śrīpurambiyam (enwiki 862–880 or 885)', '塞纳二世所立；败于室利补朗比亚姆（英文维基作862—880或885年）', 'Varaguna-varman II'),
        ('R002546', 'Parāntaka Vīranārāyaṇa', '帕兰塔卡·维拉纳拉亚纳', 880, 900, 'enwiki 880–900 (the legacy row had 905)', '英文维基作880—900年（旧行作905年）', 'Parantaka Viranarayana'),
        ('R002547', 'Māravarman Rājasiṃha II', '摩罗跋摩·罗阇僧诃二世', 900, 920, 'defeated by Parāntaka I at Vellur (c. 915); fled to Sri Lanka and Kerala', '于韦卢尔为帕兰塔卡一世所败（约915年）；逃往锡兰与喀拉拉', 'Maravarman Rajasimha II')]:
    R(PN1, rid, en, zh, s, e, KO, lst=LP, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
if A3:
    R(PN1, None, 'Vīra Pāṇḍya', '维拉·潘地亚', 946, 966, KO, lst=('EI 25; enwiki "Pandya dynasty"', '《印度碑铭集》第25卷；英文维基“潘地亚”'), src='enwiki;ei25_vira_pandya',
      x_en='"who took the head of the Chola"; highest regnal year 20; killed by Āditya II (EI 25)', x_zh='“取朱罗之首”；最高纪年第20年；为阿迭多二世所杀（《印度碑铭集》第25卷）', alt_en='Vira Pandya I', alt_zh='维拉·潘地亚一世')
# Second Pandyan Empire
LP2 = ('enwiki "Pandya dynasty" (imperial Pandyas)', '英文维基“潘地亚”（帝国潘地亚）')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R002553', 'Māravarman Sundara Pāṇḍya I', '摩罗跋摩·孙陀罗·潘地亚一世', 1216, 1238, 'acceded 1216 (SII 12); sacked Thanjavur and Uraiyur', '1216年即位（《南印度铭文》第12卷）；劫掠坦贾武尔与乌拉尤尔', 'Maravarman Sundara Pandyan I'),
        ('R002554', 'Jaṭāvarman Kulaśēkhara II', '贾塔跋摩·库拉塞卡拉二世', 1238, 1240, 'co-ruler', '共治者', 'Sadayavarman Kulasekaran II'),
        ('R002555', 'Māravarman Sundara Pāṇḍya II', '摩罗跋摩·孙陀罗·潘地亚二世', 1238, 1251, '', '', 'Maravarman Sundara Pandyan II'),
        ('R002556', 'Jaṭāvarman Sundara Pāṇḍya I', '贾塔跋摩·孙陀罗·潘地亚一世', 1251, 1268, 'acceded 1251 (SII 12); conquests from Sri Lanka to Nellore', '1251年即位（《南印度铭文》第12卷）；自锡兰至内洛尔之征服', 'Jatavarman Sundara Pandyan I'),
        ('R002557', 'Māravarman Kulaśēkhara I', '摩罗跋摩·库拉塞卡拉一世', 1268, 1310, 'acceded 1267–1268 (SII 12); died 1310', '1267—1268年即位（《南印度铭文》第12卷）；1310年卒', 'Maravarman Kulasekara Pandyan I'),
        ('R002558', 'Sundara Pāṇḍya IV', '孙陀罗·潘地亚四世', 1310, 1327, 'son of Kulaśēkhara I; fought his brother Vīra Pāṇḍya and sought Khalji help (the legacy row had 1309)', '库拉塞卡拉一世之子；与其兄弟维拉·潘地亚交战并求助于卡尔吉（旧行作1309年）', 'Sundara Pandyan IV'),
        ('R002559', 'Vīra Pāṇḍya IV', '维拉·潘地亚四世', 1310, 1345, 'son of Kulaśēkhara I, his chosen heir; held the far south after 1323 (the legacy row had 1309)', '库拉塞卡拉一世之子及所选继承人；1323年后据最南部（旧行作1309年）', 'Vira Pandyan IV')]:
    R(PN2, rid, en, zh, s, e, KO, lst=LP2, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, src='enwiki;sii12_chronology' if rid in ('R002553', 'R002556', 'R002557') else W)
# Chera Perumals
LCH = ('enwiki "Chera Perumals of Kerala" (Narayanan 1972, revised by Devadevan 2020)', '英文维基“喀拉拉哲罗佩鲁马尔”（纳拉亚南1972年，德瓦德万2020年修订）')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R023579', 'Sthāṇu Ravi Kulaśēkhara', '斯塔努·拉维·库拉塞卡拉', 844, 870, 'Quilon Syrian copper plates; ally of Āditya I; probably Kulaśēkhara Āḻvār', '奎隆叙利亚铜版；阿迭多一世之盟友；或即库拉塞卡拉·阿尔瓦尔', 'Sthanu Ravi Kulasekhara'),
        ('R023580', 'Rāma Rājaśēkhara', '拉玛·罗阇塞卡拉', 870, 883, 'probably Cēramāṉ Perumāḷ Nāyaṉār (revised chronology, 2020)', '或即哲罗曼·佩鲁马尔·纳亚纳尔（2020年修订年代）', 'Rama Rajasekhara'),
        ('R023581', 'Vijayarāga', '毗阇耶罗伽', 883, 895, 'married his daughters to Parāntaka I', '以其女嫁帕兰塔卡一世', 'Vijayaraga'),
        ('R023582', 'Kōda Kōda', '科达·科达', 895, 905, 'probably also Kēraḷa Kēsari', '或即喀拉拉·克萨里', 'Goda Goda'),
        ('R023583', 'Kōda Ravi', '科达·拉维', 905, 943, 'closely allied with Parāntaka I', '与帕兰塔卡一世紧密结盟', 'Goda Ravi'),
        ('R023584', 'Indu Kōda', '因杜·科达', 943, 962, '', '', 'Indu Goda'),
        ('R023585', 'Bhāskara Ravi Manukulāditya', '巴斯卡拉·拉维·摩奴俱罗阿迭多', 962, 1021, 'the Jewish copper plates of Cochin; the Chola conquest under Rājarāja I (revised chronology 959–1025)', '科钦犹太铜版；罗阇罗阇一世时之朱罗征服（修订年代959—1025年）', 'Bhaskara Ravi'),
        ('R023586', 'Ravi Kōda Rājasiṃha', '拉维·科达·罗阇僧诃', 1021, 1036, 'enwiki lists Ravi Kōda, Rājasiṃha (perhaps the same), Rāja Rāja, Ravi Rāma and Āditya Kōda for 1021–1089 without separate dates; the division is the legacy row\'s', '英文维基列拉维·科达、罗阇僧诃（或为同一人）、罗阇·罗阇、拉维·拉玛与阿迭多·科达于1021—1089年，未分年代；此划分沿用旧行', 'Ravi Goda'),
        ('R023587', 'Rāja Rāja', '罗阇·罗阇', 1036, 1089, 'contemporary of the Pandya Jaṭāvarman Sundara (Chola-Pāṇḍya); see the note on Ravi Kōda', '与潘地亚贾塔跋摩·孙陀罗（朱罗-潘地亚）同时；见拉维·科达之注', 'Raja Raja'),
        ('R023588', 'Rāma Kulaśēkhara', '拉玛·库拉塞卡拉', 1089, 1124, 'crowned c. 1089; enwiki 1089–1122', '约1089年加冕；英文维基作1089—1122年', 'Rama Kulasekhara')]:
    R(CHE, rid, en, zh, s, e, KING, lst=LCH, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
# Chola Empire
LCO = ('enwiki "Chola Empire" (list of emperors)', '英文维基“朱罗帝国”（皇帝列表）')
CHOL = [('R006261', 'Vijayālaya', '毗阇耶罗耶', 848, 870, 'Parakesarivarman; took Thanjavur', '帕拉克萨里跋摩；取坦贾武尔', 'Vijayalaya Chola'),
        ('R006262', 'Āditya I', '阿迭多一世', 870, 907, 'killed the Pallava Aparājita (897); died at Tondaimanarur', '杀帕拉瓦之阿波罗吉多（897年）；卒于通戴曼纳鲁尔', 'Aditya I'),
        ('R006263', 'Parāntaka I', '帕兰塔卡一世', 907, 955, 'Maturai Koṇṭāṉ', '马杜赖征服者', 'Parantaka I'),
        ('R006264', 'Gaṇḍarāditya', '甘陀罗阿迭多', 955, 957, 'ruled jointly with Ariñjaya', '与阿林阇耶共治', 'Gandaraditya'),
        ('R006265', 'Ariñjaya', '阿林阇耶', 956, 957, '', '', 'Arinjaya'),
        ('R006266', 'Parāntaka II', '帕兰塔卡二世', 957, 970, 'Sundara Chola', '孙陀罗·朱罗', 'Parantaka II'),
        ('R006267', 'Uttama', '乌塔摩', 970, 985, 'Madhurāntaka', '摩图兰塔卡', 'Uttama Chola'),
        ('R006268', 'Rājarāja I', '罗阇罗阇一世', 985, 1014, 'crowned between 25 June and 12 July 985', '985年6月25日至7月12日间加冕', 'Rajaraja Chola I'),
        ('R006269', 'Rājendra I', '罗贞陀罗一世', 1014, 1044, 'Gaṅgaikoṇḍa', '恒河征服者', 'Rajendra Chola I'),
        ('R006270', 'Rājādhirāja I', '罗阇地罗阇一世', 1044, 1052, 'killed at Koppam (28 May 1052)', '战死于科帕姆（1052年5月28日）', 'Rajadhiraja Chola I'),
        ('R006271', 'Rājendra II', '罗贞陀罗二世', 1052, 1063, 'crowned on the battlefield of Koppam', '于科帕姆战场加冕', 'Rajendra Chola II'),
        ('R006272', 'Vīrarājendra', '毗罗罗阇因陀罗', 1063, 1070, '', '', 'Virarajendra Chola'),
        ('R006273', 'Adhirājendra', '阿底罗阇因陀罗', 1070, 1070, 'killed in a civil disturbance; left no heirs', '死于内乱；无嗣', 'Athirajendra Chola'),
        ('R006274', 'Kulottuṅga I', '俱罗同伽一世', 1070, 1122, 'from 9 June 1070; son of the Eastern Chalukya Rājarāja Narendra and a Chola princess', '1070年6月9日起；东遮娄其罗阇罗阇·那连陀罗与朱罗公主之子', 'Kulothunga I'),
        ('R006275', 'Vikrama Chola', '毗迦罗摩·朱罗', 1122, 1135, '', '', 'Vikrama'),
        ('R006276', 'Kulottuṅga II', '俱罗同伽二世', 1135, 1150, '', '', 'Kulothunga II'),
        ('R006277', 'Rājarāja II', '罗阇罗阇二世', 1150, 1173, '', '', 'Rajaraja II'),
        ('R006278', 'Rājādhirāja II', '罗阇地罗阇二世', 1173, 1178, 'grandson of Vīrarājendra', '毗罗罗阇因陀罗之孙', 'Rajadhiraja II'),
        ('R006279', 'Kulottuṅga III', '俱罗同伽三世', 1178, 1216, '', '', 'Kulothunga III'),
        ('R006280', 'Rājarāja III', '罗阇罗阇三世', 1216, 1256, 'acceded July 1216; imprisoned by Kopperuñjiṅga at Sēndamaṅgalam (1231–1232, EI 7); latest record 1243–1244 (EI 7)', '1216年7月即位；为科佩伦金加囚于森丹曼加拉姆（1231—1232年，《印度碑铭集》第7卷）；最晚铭文1243—1244年（《印度碑铭集》第7卷）', 'Rajaraja III'),
        ('R006281', 'Rājendra III', '罗贞陀罗三世', 1246, 1279, 'co-ruler from 1246 (his 33rd year is 1279, SII 12), sole king from c. 1256; defeated by Māravarman Kulaśēkhara I (the legacy row had 1256)', '1246年起共治（其第33年为1279年，《南印度铭文》第12卷），约1256年起独治；为摩罗跋摩·库拉塞卡拉一世所败（旧行作1256年）', 'Rajendra III')]
for rid, en, zh, s, e, xe, xz, ae in CHOL:
    if not A2 and rid == 'R006261':
        DEL(rid, 'Vijayalaya ruled before the polity\'s start (S159 D2 b, c. 897; the nominal start c. 848 is in the span note)')
        continue
    if not A2 and rid == 'R006262':
        s = 897
        xe = 'counted from his overthrow of Aparājita (897; reign from 870, S159 D2 b); died at Tondaimanarur'; xz = '自其推翻阿波罗吉多（897年）起计（870年即位，S159 D2 b）；卒于通戴曼纳鲁尔'
    src = 'enwiki;ei7_tiruvendipuram' if rid == 'R006280' else 'enwiki;sii12_chronology' if rid == 'R006281' else W
    R(CHO, rid, en, zh, s, e, CHK, lst=LCO, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, src=src)
# Eastern Ganga dynasty
LEG = ('enwiki "Eastern Ganga dynasty" (list of rulers)', '英文维基“东恒伽王朝”（统治者列表）')
EARLY = [('Indravarman I', '因陀罗跋摩一世', 498, 537, 'Mahārāja, lord of Trikaliṅga; Jirjingi plates of Ganga year 39 (EI 25); his first regnal year probably the epoch of the Ganga era (EI 26)', '大王，三羯陵伽之主；恒伽纪元39年之吉尔金吉铜版（《印度碑铭集》第25卷）；其即位之年或即恒伽纪元起点（《印度碑铭集》第26卷）', 'Indravarman I'),
         ('Sāmantavarman', '娑曼多跋摩', 537, 562, '', '', 'Samantavarman'),
         ('Hastivarman', '诃悉底跋摩', 562, 578, 'moved to Kaliṅganagara; Sakalakaliṅgādhipati', '迁都羯陵伽城；全羯陵伽之主', 'Hastivarman'),
         ('Indravarman II', '因陀罗跋摩二世', 578, 589, 'Parlakimedi plates of year 91', '第91年之帕尔拉基梅迪铜版', 'Indravarman II'),
         ('Dānārṇava', '达那罗那婆', 589, 652, '', '', 'Danarnava'),
         ('Indravarman III', '因陀罗跋摩三世', 652, 682, '', '', 'Indravarman III'),
         ('Guṇārṇava', '伽那罗那婆', 682, 730, '', '', 'Gunarnava'),
         ('Devendravarman I', '天帝跋摩一世', 730, 780, '', '', 'Devendravarman I'),
         ('Anantavarman III', '阿难多跋摩三世', 780, 812, '', '', 'Anantavarman III'),
         ('Rājendravarman II', '罗贞陀罗跋摩二世', 812, 840, '', '', 'Rajendravarman II'),
         ('Devendravarman V', '天帝跋摩五世', 840, 895, '', '', 'Devendravarman V'),
         ('Guṇamahārṇava I', '伽那摩诃罗那婆一世', 895, 910, '', '', 'Gunamaharnava I'),
         ('Vajrahasta II', '跋折罗诃悉多二世', 910, 939, 'Anaṅgabhīmadeva I', '阿难伽毗摩提婆一世', 'Vajrahasta II'),
         ('Guṇḍama I', '贡达摩一世', 939, 942, '', '', 'Gundama I'),
         ('Kāmārṇava I', '迦摩罗那婆一世', 942, 977, '', '', 'Kamarnava I'),
         ('Vinayāditya', '毗那耶阿迭多', 977, 980, '', '', 'Vinayaditya'),
         ('Vajrahasta IV', '跋折罗诃悉多四世', 980, 1015, 'Aniyaṅkabhīma; revived the dynasty', '阿尼扬卡毗摩；复兴王朝', 'Vajrahasta IV'),
         ('Kāmārṇava II', '迦摩罗那婆二世', 1015, 1015, 'six months', '六个月', 'Kamarnava II'),
         ('Guṇḍama II', '贡达摩二世', 1015, 1018, '', '', 'Gundama II'),
         ('Madhukāmārṇava', '摩图迦摩罗那婆', 1018, 1038, '', '', 'Madhukamarnava')]
MID = [('Vajrahasta V', '跋折罗诃悉多五世', 1038, 1070, 'crowned 3 May 1038; Trikaliṅgādhipati; introduced the Śaka era (Das)', '1038年5月3日加冕；三羯陵伽之主；行塞种纪元（达斯）', 'Anantavarman Vajrahasta V'),
       ('Rājarāja I', '罗阇罗阇一世', 1070, 1077, 'Devendravarman Rājarāja; defeated the Somavaṃśīs; married the Chola princess Rājasundarī', '天帝跋摩·罗阇罗阇；败苏摩婆姆希；娶朱罗公主罗阇孙陀利', 'Rajaraja Deva I')]
if D1 == 'a':
    for en, zh, s, e, xe, xz, ae in EARLY:
        R(EGA, None, en, zh, s, e, MAHA, lst=LEG, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, src='enwiki;ei25_jirjingi;ei26_ganga_era' if en == 'Indravarman I' else W)
if D1 in 'ac':
    for en, zh, s, e, xe, xz, ae in MID:
        R(EGA, None, en, zh, s, e, MAHA, lst=LEG, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, src='enwiki;das_history_odisha' if en == 'Vajrahasta V' else W, sp='exact' if en == 'Vajrahasta V' else 'circa')
for rid, en, zh, s, e, t, xe, xz, ae in [
        ('R008181', 'Anantavarman Coḍagaṅga', '阿难多跋摩·遮陀伽伽', 1077, 1150, MAD, 'Paramamāheśvara Mahārājādhirāja Trikaliṅgādhipati; the Gajapati title begins only with Narasiṃha I (the legacy rows had title.gajapati for every king)', '至尊大自在天信徒、王中之王、三羯陵伽之主；象王之号始于那罗僧诃一世（旧行于诸王皆作象王）', 'Anantavarman Chodaganga'),
        ('R008182', 'Kāmārṇava', '迦摩罗那婆', 1150, 1156, MAD, 'Kāmārṇava VII, eldest son of Coḍagaṅga', '迦摩罗那婆七世，遮陀伽伽之长子', 'Kamarnava Deva'),
        ('R008183', 'Rāghava', '罗伽婆', 1156, 1170, MAD, '', '', 'Raghava Deva'),
        ('R008184', 'Rājarāja II', '罗阇罗阇二世', 1170, 1190, MAD, '', '', 'Rajaraja Deva II'),
        ('R008185', 'Anaṅgabhīma II', '阿难伽毗摩二世', 1190, 1198, MAD, '', '', 'Anangabhima Deva II'),
        ('R008186', 'Rājarāja III', '罗阇罗阇三世', 1198, 1211, MAD, '', '', 'Rajaraja Deva III'),
        ('R008187', 'Anaṅgabhīma III', '阿难伽毗摩三世', 1211, 1238, MAD, 'ruled as the deputy (rāuta) of Jagannātha', '以贾甘纳特之代理（劳塔）身份统治', 'Anangabhima Deva III'),
        ('R008188', 'Narasiṃha I', '那罗僧诃一世', 1238, 1264, GAJ_T, 'first to use the title Gajapati (Kapilash inscription, 1246); built Konark', '首用象王之号（卡皮拉斯铭文，1246年）；建科纳克', 'Narasimha Deva I'),
        ('R008189', 'Bhānudeva I', '婆奴提婆一世', 1264, 1278, GAJ_T, '', '', 'Bhanu Deva I'),
        ('R008190', 'Narasiṃha II', '那罗僧诃二世', 1279, 1306, GAJ_T, '', '', 'Narasimha Deva II'),
        ('R008191', 'Bhānudeva II', '婆奴提婆二世', 1306, 1328, GAJ_T, '', '', 'Bhanu Deva II'),
        ('R008192', 'Narasiṃha III', '那罗僧诃三世', 1328, 1352, GAJ_T, '', '', 'Narasimha Deva III'),
        ('R008193', 'Bhānudeva III', '婆奴提婆三世', 1352, 1378, GAJ_T, 'paid tribute to Fīrūz Shāh Tughluq', '向菲鲁兹沙·图格鲁克纳贡', 'Bhanu Deva III'),
        ('R008194', 'Narasiṃha IV', '那罗僧诃四世', 1378, 1425, GAJ_T, '', '', 'Narasimha Deva IV'),
        ('R008195', 'Bhānudeva IV', '婆奴提婆四世', 1425, 1435, GAJ_T, '"Matta" Bhānudeva; overthrown by his minister Kapilendra, crowned 29 June 1435 (enwiki 1425–1434; the legacy row had 1436)', '“狂王”婆奴提婆；为其大臣迦毗楞陀罗所推翻，后者于1435年6月29日加冕（英文维基作1425—1434年；旧行作1436年）', 'Bhanu Deva IV')]:
    R(EGA, rid, en, zh, s, e, t, lst=LEG, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, src='enwiki;das_history_odisha' if rid == 'R008195' else W)
# adds
if KAD:
    LKD = ('SII 12, appendix D; enwiki "Kopperunchinga I" and "Kopperunchinga II"', '《南印度铭文》第12卷附录D；英文维基“科佩伦金加一世”“科佩伦金加二世”')
    R(KAD, None, 'Kopperuñjiṅga I', '科佩伦金加一世', 1231, 1243, CHK, lst=LKD, src='enwiki;sii12_chronology;ei7_tiruvendipuram', x_en='Sakalabhuvanacakravartin; counted from the capture of Rājarāja III (1231–1232); enwiki reign c. 1216–1242', x_zh='全世界转轮王；自俘罗阇罗阇三世（1231—1232年）起计；英文维基作约1216—1242年在位', alt_en='Kopperunchinga I', alt_zh='科佩伦金加一世')
    R(KAD, None, 'Kopperuñjiṅga II', '科佩伦金加二世', 1243, 1279, CHK, lst=LKD, src='enwiki;sii12_chronology', x_en='his 36th and last regnal year is 1279 (SII 12)', x_zh='其第36年即最后纪年为1279年（《南印度铭文》第12卷）', alt_en='Kopperunchinga II', alt_zh='科佩伦金加二世')
if SAM:
    LSM = ('EI 28; the Madhuravijayam introduction; enwiki "Sambuvarayar"', '《印度碑铭集》第28卷；《马杜赖征服记》导言；英文维基“桑布瓦拉亚”')
    R(SAM, None, 'Veṉṟumaṇkoṇḍa Sambuvarāya', '文鲁曼孔达·桑布瓦拉亚', 1322, 1337, CHK, lst=LSM, src='enwiki;ei28_kampana;madhuravijayam_intro', x_en='Sakalalōkacakravartin; acceded between May 1322 and May 1323 (EI 28); issued coins', x_zh='全世界转轮王；1322年5月至1323年5月间即位（《印度碑铭集》第28卷）；铸钱', alt_en='Venrumankonda Sambuvaraya', alt_zh='文鲁曼孔达·桑布瓦拉亚')
    R(SAM, None, 'Rājanārāyaṇa Sambuvarāya', '罗阇那罗衍那·桑布瓦拉亚', 1337, 1362, CHK, lst=LSM, src='enwiki;ei28_kampana;madhuravijayam_intro', x_en='son of Veṉṟumaṇkoṇḍa; records of his 14th to 26th regnal years (EI 28); allied with Vijayanagara against Madurai', x_zh='文鲁曼孔达之子；有其第14至26年之铭文（《印度碑铭集》第28卷）；与毗奢耶那伽罗结盟抗马杜赖', alt_en='Rajanarayana Sambuvaraya', alt_zh='罗阇那罗衍那·桑布瓦拉亚')
    R(SAM, None, 'Veṉṟumaṇkoṇḍān II', '文鲁曼孔丹二世', 1362, 1363, CHK, lst=LSM, src='madhuravijayam_intro', x_en='vanquished by Māraya Nāyaka, Kampaṇa\'s general (ARE 267 of 1919, Śaka 1285)', x_zh='为坎帕纳之将马拉亚·那耶伽所败（ARE 1919年第267号，塞种纪元1285年）', alt_en='Venrumankondan II', alt_zh='文鲁曼孔丹二世')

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
HIN, JAIN = 'rel.hinduism', 'rel.jainism'
SKT, TAM, ODI = 'lang.sanskrit', 'lang.tamil', 'lang.odia'
def basic(pid, seats, rels, langs, eth, enote=('', ''), ecert='probable', gnote=('Hereditary kings', '世袭国王')):
    s0, e0 = span_all(pid)
    att(pid, 'government_type', ABS, '', s0, e0, nen=gnote[0], nzh=gnote[1])
    for i, (seat, a, b, nen, nzh) in enumerate(seats):
        att(pid, 'capital', seat, 'seat', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert='disputed')
    for i, (val, a, b, nen, nzh, cert) in enumerate(rels):
        att(pid, 'religion', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(langs):
        att(pid, 'language', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    att(pid, 'ethnic_group', eth, 'ruling', s0, e0, nen=enote[0], nzh=enote[1], cert=ecert)
L_SK = (SKT, None, None, 'Sanskrit praśastis in bilingual grants', '双语铜版中之梵语颂铭', 'probable')
L_TA = lambda en, zh: (TAM, None, None, en, zh, 'probable')
HINR = lambda en, zh: (HIN, None, None, en, zh, 'probable')
basic(PN1, [('place.madurai', None, None, 'Madurai', '马杜赖')], [HINR('Śaiva and Vaiṣṇava kings; Jain influence before the bhakti saints', '湿婆派与毗湿奴派诸王；虔信派圣徒以前耆那教有影响')],
      [L_TA('Tamil inscriptions in the vaṭṭeḻuttu script and bilingual grants', '瓦泰卢图文字之泰米尔语铭文与双语铜版'), L_SK], 'eth.tamil')
basic(PN2, [('place.madurai', None, None, 'Madurai', '马杜赖')], [HINR('Śaiva and Vaiṣṇava kings (gilding of Srirangam and Chidambaram)', '湿婆派与毗湿奴派诸王（为斯里兰甘与吉丹伯勒姆贴金）')],
      [L_TA('Tamil inscriptions with royal meykkīrtti eulogies', '附王家颂词之泰米尔语铭文'), L_SK], 'eth.tamil')
basic(CHE, [('place.mahodayapuram', None, None, 'Mahōdayapuram (Makotai, Kodungallur)', '摩诃陀耶补罗（马科泰，科东格鲁尔）')], [HINR('Hindu kings and Nambudiri Brahmin temples; charters to Christian and Jewish merchants', '印度教诸王与南布迪里婆罗门神庙；赐基督徒与犹太商人之特许状')],
      [L_TA('Tamil (the western form from which Malayalam emerged) in vaṭṭeḻuttu; Sanskrit at court', '瓦泰卢图文字之泰米尔语（马拉雅拉姆语由之分出之西部形态）；宫廷用梵语'), L_SK], 'eth.tamil',
      ('Kerala\'s people before a separate Malayali identity is attested', '马拉雅利人另成一族以前之喀拉拉人'), 'disputed')
basic(CHO, [('place.thanjavur', None, 1025, 'Thanjavur', '坦贾武尔'), ('place.gangaikonda_cholapuram', 1025, None, 'Gaṅgaikoṇḍa Cōḻapuram, from Rājendra I', '自罗贞陀罗一世起之恒河征服者朱罗城')],
      [HINR('Śaiva royal religion with Vaiṣṇava and Buddhist grants (Nagapattinam vihāra)', '湿婆派王家宗教，兼赐毗湿奴派与佛教（纳加帕蒂南寺院）')],
      [L_TA('Tamil inscriptions with royal meykkīrtti eulogies', '附王家颂词之泰米尔语铭文'), L_SK], 'eth.tamil')
EGS = [('place.dantapura', None, 562, 'Dantapura', '檀多补罗'), ('place.kalinganagara', 562, 1135, 'Kaliṅganagara (Mukhalingam)', '羯陵伽城（穆卡林加姆）'), ('place.kataka', 1135, None, 'Kaṭaka (Cuttack)', '克塔克')] if D1 == 'a' else \
      [('place.kalinganagara', None, 1135, 'Kaliṅganagara (Mukhalingam)', '羯陵伽城（穆卡林加姆）'), ('place.kataka', 1135, None, 'Kaṭaka (Cuttack), from Coḍagaṅga', '自遮陀伽伽起之克塔克')]
basic(EGA, EGS, [HINR('Śaiva kings (Gokarṇeśvara of Mahendragiri), then the cult of Jagannātha from Coḍagaṅga', '湿婆派诸王（摩亨陀罗山之牛耳自在天），自遮陀伽伽起崇贾甘纳特')],
      [L_SK, (ODI, 1051, None, 'Odia inscriptions from the 11th century (Urajam inscription of Vajrahasta V, 1051)', '十一世纪起之奥里亚语铭文（跋折罗诃悉多五世之乌拉贾姆铭文，1051年）', 'probable')], 'eth.odia',
      ('a house of Kannada origin (from Gangavāḍi) ruling an Odia country', '出自恒伽瓦迪之坎纳达裔王族统治奥里亚地区'), 'disputed')
if KAD:
    basic(KAD, [('place.sendamangalam_kadava', None, None, 'Sēndamaṅgalam', '森丹曼加拉姆')], [HINR('Śaiva kings, devotees of Naṭarāja at Chidambaram', '湿婆派诸王，崇吉丹伯勒姆之舞王')], [L_TA('Tamil inscriptions', '泰米尔语铭文'), L_SK], 'eth.tamil',
          ('a house claiming Pallava descent (Kāḍava)', '自称帕拉瓦后裔之王族（卡达瓦）'), 'disputed')
if SAM:
    basic(SAM, [('place.padaividu', None, None, 'Paḍaivīḍu and the Rājagambhīram fort', '帕达伊维杜与罗阇甘毗兰堡')], [HINR('Hindu kings (Reṇukāmbāḷ temple at Paḍaivīḍu)', '印度教诸王（帕达伊维杜之雷努卡姆巴尔神庙）')], [L_TA('Tamil inscriptions', '泰米尔语铭文')], 'eth.tamil')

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
def LK(eid, pid, role, mark=''):
    """link an existing event, with the mark only where it holds"""
    e_ = d.event(eid); s, e = int(e_['start']), int(e_['end'] or e_['start'])
    if not _in(pid, s, e):
        return
    d.link_event(eid, pid, role, mark if (mark and _ok_mark(pid, mark, s, e)) else '', source=W)
EVS = []
E = EVS.append
# Pandyas
E(ev('Kaḍuṅkōṉ\'s overthrow of the Kalabhras', '卡敦贡推翻卡拉布拉', 'evt.war', 560, 590, [(PN1, 'party', 'start')],
     'Kaḍuṅkōṉ ended the rule of the Kalabhra kings in the Pandya country, as the Velvikudi grant (8th century) records; Simhaviṣṇu did the same in the Pallava north (Karashima: c. 560–590).', '据八世纪维尔维库迪铜版，卡敦贡结束卡拉布拉诸王在潘地亚国之统治；僧诃毗湿奴于北方帕拉瓦之地亦然（唐岛昇：约560—590年）。', certainty='disputed'))
E(ev('Varaguṇavarman I\'s conquest of Kongu and Venad', '瓦拉古纳跋摩一世征服孔古与韦纳德', 'evt.invasion', 765, 792, [(PN1, 'party', '')],
     'Jaṭila Parāntaka Varaguṇavarman I conquered the Kongu country, sacked the Āy port of Vizhinjam and destroyed the fort of Aruviyur (788–789), fighting the Chera warriors at Vizhinjam (792).', '贾蒂拉·帕兰塔卡·瓦拉古纳跋摩一世征服孔古，劫阿伊之港维津贾姆，毁阿鲁维尤尔堡（788—789年），并于维津贾姆与哲罗武士作战（792年）。', certainty='disputed'))
E(ev('Śrīmāra Śrīvallabha\'s invasion of Sri Lanka', '室利摩罗·室利跋罗婆入侵锡兰', 'evt.invasion', 835, 845, [(PN1, 'party', ''), (ANU, 'affected', '')],
     'Śrīmāra Śrīvallabha invaded Sri Lanka in the reign of Sena I and sacked Anuradhapura (Mahāvaṃsa; date disputed).', '室利摩罗·室利跋罗婆于塞纳一世时入侵锡兰并劫掠阿努拉德普勒（《大史》；年代有争议）。', certainty='disputed'))
E(ev('Sena II\'s sack of Madurai', '塞纳二世劫掠马杜赖', 'evt.invasion', 862, 862, [(ANU, 'party', ''), (PN1, 'affected', 'phase')],
     'Sena II of Anuradhapura, sheltering a rebel Pandya prince, invaded the Pandya country, sacked Madurai, killed Śrīmāra Śrīvallabha and set Varaguṇavarman II on the throne.', '阿努拉德普勒之塞纳二世收容一叛逃之潘地亚王子，入侵潘地亚国，劫掠马杜赖，杀室利摩罗·室利跋罗婆，立瓦拉古纳跋摩二世。', certainty='disputed'))
LK('E01762', PN1, 'affected'); LK('E01762', CHO, 'party')
E(ev('Parāntaka I\'s conquest of the Pandya country', '帕兰塔卡一世征服潘地亚国', 'evt.invasion', 910, 920, [(CHO, 'party', ''), (PN1, 'affected', 'end'), (ANU, 'affected', '')],
     'Parāntaka I took Madurai by his third year (Maturai Koṇṭāṉ) and defeated Rājasiṃha II and the army sent by Kassapa V at Vellur (c. 915); Rājasiṃha fled to Sri Lanka with the Pandya insignia.', '帕兰塔卡一世即位第三年取马杜赖（号马杜赖征服者），于韦卢尔败罗阇僧诃二世与迦叶波五世所遣之军（约915年）；罗阇僧诃携潘地亚王权信物逃往锡兰。'))
E(ev('Battle of Chevur', '谢武尔之战', 'evt.battle', 959, 966, [(CHO, 'party', ''), (PN1, 'affected', 'end')],
     'Parāntaka II and his son Āditya II defeated Vīra Pāṇḍya and his Sinhalese allies at Chevur; Āditya II killed Vīra Pāṇḍya, "sporting with his cut-off head" in the words of the Leiden grant (c. 966, EI 25).', '帕兰塔卡二世与其子阿迭多二世于谢武尔败维拉·潘地亚及其僧伽罗援军；阿迭多二世杀维拉·潘地亚，莱顿铜版谓其“戏弄其断首”（约966年，《印度碑铭集》第25卷）。', src='enwiki;ei25_vira_pandya', certainty='disputed'))
if A3:
    E(ev('Vīra Pāṇḍya\'s independence', '维拉·潘地亚之独立', 'evt.independence', 946, 947, [(PN1, 'party', 'start'), (CHO, 'affected', '')],
         'After the Chola defeat at Takkolam, Vīra Pāṇḍya ruled the Pandya country in his own regnal years, repulsed Gaṇḍarāditya and took the title "who took the head of the Chola" (EI 25).', '塔克科拉姆朱罗战败后，维拉·潘地亚以己之纪年统治潘地亚国，击退甘陀罗阿迭多，号“取朱罗之首”（《印度碑铭集》第25卷）。', src='enwiki;ei25_vira_pandya', certainty='disputed'))
E(ev('Māravarman Sundara Pāṇḍya I\'s invasion of the Chola country', '摩罗跋摩·孙陀罗·潘地亚一世入侵朱罗国', 'evt.invasion', 1218, 1219, [(PN2, 'party', ''), (CHO, 'affected', '')],
     'Māravarman Sundara Pāṇḍya I burnt Thanjavur and Uraiyur, drove Rājarāja III to flight, performed a coronation at Āyirattaḷi and gave back the Chola kingdom on terms of tribute.', '摩罗跋摩·孙陀罗·潘地亚一世焚坦贾武尔与乌拉尤尔，迫罗阇罗阇三世出逃，于阿伊拉塔利行加冕，以纳贡为条件归还朱罗王国。', src='enwiki;sii12_chronology'))
E(ev('Jaṭāvarman Sundara Pāṇḍya I\'s invasion of Sri Lanka', '贾塔跋摩·孙陀罗·潘地亚一世入侵锡兰', 'evt.invasion', 1258, 1264, [(PN2, 'party', ''), (DAM, 'affected', '')],
     'Jaṭāvarman Sundara Pāṇḍya I invaded Sri Lanka in 1258 and his brother Jaṭāvarman Vīra Pāṇḍya again in 1262–1264, defeating Chandrabhānu and imposing tribute.', '贾塔跋摩·孙陀罗·潘地亚一世于1258年入侵锡兰，其弟贾塔跋摩·维拉·潘地亚于1262—1264年再侵，败旃陀罗巴努并索贡。'))
E(ev('Defeat of Rājendra III and Rāmanātha', '败罗贞陀罗三世与罗摩那陀', 'evt.battle', 1279, 1279, [(PN2, 'party', ''), (CHO, 'affected', 'end'), (HOY, 'affected', '')],
     'Māravarman Kulaśēkhara I defeated the combined forces of the Hoysala Rāmanātha and Rājendra III; no Chola or Kadava record is known after 1279 (SII 12).', '摩罗跋摩·库拉塞卡拉一世败曷萨拉之罗摩那陀与罗贞陀罗三世之联军；1279年后不见朱罗与卡达瓦之铭文（《南印度铭文》第12卷）。', src='enwiki;sii12_chronology'))
E(ev('Pandya conquest of the Tooth Relic', '潘地亚夺取佛牙', 'evt.invasion', 1284, 1284, [(PN2, 'party', ''), (DAM, 'affected', '')],
     'A Pandya army under Āryacakravarti invaded Sri Lanka in the reign of Bhuvanaikabāhu I and carried the Tooth Relic to the Pandya country; the island paid tribute until c. 1308.', '潘地亚将领阿里亚恰克拉瓦尔蒂于菩婆奈迦巴忽一世时入侵锡兰，携佛牙归潘地亚国；锡兰纳贡至约1308年。', certainty='disputed'))
E(ev('Pandyan civil war of 1310', '1310年潘地亚内战', 'evt.civil_war', 1310, 1314, [(PN2, 'party', 'phase')],
     'After the death of Māravarman Kulaśēkhara I, his sons Vīra Pāṇḍya IV and Sundara Pāṇḍya IV fought for the throne; Sundara Pāṇḍya sought Khalji help and regained South Arcot by 1314.', '摩罗跋摩·库拉塞卡拉一世死后，其子维拉·潘地亚四世与孙陀罗·潘地亚四世争位；孙陀罗·潘地亚求助于卡尔吉，至1314年复得南阿尔果德。'))
E(ev('Malik Kafur\'s raid on Madurai', '马利克·卡富尔袭掠马杜赖', 'evt.invasion', 1311, 1311, [(DEL, 'party', ''), (PN2, 'affected', '')],
     'After subduing Ballāla III, Malik Kafur marched into the Pandya country (March 1311); the Pandya brothers fled and the Khaljis returned to Delhi with the plunder in April.', '平定婆罗罗三世后，马利克·卡富尔进入潘地亚国（1311年3月）；潘地亚兄弟出逃，卡尔吉军于4月携掠获返德里。', start_month=3, start_precision='exact', end_precision='exact'))
E(ev('Ulugh Khan\'s annexation of Maʿbar', '乌鲁格汗吞并马八儿', 'evt.annexation', 1323, 1323, [(DEL, 'party', ''), (PN2, 'affected', '')],
     'Ulugh Khan (later Muhammad bin Tughluq) annexed the Pandya country around Madurai as the province of Maʿbar; Jalāl ud-Dīn Ahsan Khān, its governor, declared independence c. 1334.', '乌鲁格汗（后之穆罕默德·宾·图格鲁克）将马杜赖周围之潘地亚国并为马八儿省；其总督贾拉勒丁·阿赫桑汗约1334年宣布独立。'))
# Cholas
E(ev('Vijayālaya\'s capture of Thanjavur', '毗阇耶罗耶夺取坦贾武尔', 'evt.war', 848, 852, [(CHO, 'party', 'start')],
     'During the war between the Pandyas and the Pallavas, Vijayālaya took Thanjavur from the Muttaraiyar, a Pandya feudatory, made it his capital and built a temple to Nisumbhasūdanī (Tiruvalangadu plates).', '潘地亚与帕拉瓦交战之际，毗阇耶罗耶自潘地亚藩臣穆塔拉亚尔手中夺取坦贾武尔，定为都城，建尼孙巴苏达尼神庙（蒂鲁瓦兰加杜铜版）。', src='enwiki;kngac_cholas', certainty='disputed'))
LK('E01763', CHO, 'party', 'start')
LK('E01765', CHO, 'party')
LK('E01157', CHO, 'party')
LK('E01840', CHO, 'affected', 'phase'); LK('E01840', WGA, 'party')
d.delete_event('E01764', reason_en='duplicate of E01840 (Battle of Takkolam, S158); the Western Ganga link moved there (S159 clean-up)', reason_zh='与E01840（塔克科拉姆之战，S158）重复；西恒伽之链接移至该条（S159清理）', source=W)
E(ev('Battle of Kandalur Salai', '坎达卢尔萨拉之战', 'evt.battle', 988, 1000, [(CHO, 'party', ''), (CHE, 'affected', '')],
     'Rājarāja I destroyed the Chera fleet at Kandalur Salai, the first of his conquests ("Kandalur Salai kalam arutta"); the Senur inscription of 1005 records his defeat of the kings of Kollam, Kolladesam and Kodungallur.', '罗阇罗阇一世于坎达卢尔萨拉摧毁哲罗舰队，为其首功；1005年之塞努尔铭文记其败奎隆、科拉德萨姆与科东格鲁尔诸王。', certainty='disputed'))
E(ev('Rājarāja I\'s conquest of northern Sri Lanka', '罗阇罗阇一世征服锡兰北部', 'evt.invasion', 993, 993, [(CHO, 'party', ''), (ANU, 'affected', '')],
     'Rājarāja I invaded Sri Lanka, sacked Anuradhapura and made northern Sri Lanka the Chola province of Mummuḍi-Cōḻa-maṇḍalam with its capital at Polonnaruwa.', '罗阇罗阇一世入侵锡兰，劫掠阿努拉德普勒，以锡兰北部为朱罗之穆穆迪-朱罗-曼达拉姆省，治波隆纳鲁沃。'))
E(ev('Rājendra I\'s conquest of Sri Lanka', '罗贞陀罗一世征服锡兰', 'evt.invasion', 1017, 1018, [(CHO, 'party', ''), (ANU, 'affected', 'end')],
     'Rājendra I completed the conquest of Rajarata, took Mahinda V prisoner and recovered the Pandya insignia kept in Rohana.', '罗贞陀罗一世完成征服罗阇罗塔，俘摩哂陀五世，取回藏于卢呼纳之潘地亚王权信物。'))
E(ev('Vijayabāhu I\'s expulsion of the Cholas', '维阇耶巴忽一世逐朱罗', 'evt.war', 1070, 1070, [(POL, 'party', ''), (CHO, 'affected', '')],
     'Vijayabāhu I took Polonnaruwa and ended Chola rule in Sri Lanka at the start of Kulottuṅga I\'s reign.', '维阇耶巴忽一世于俱罗同伽一世初年取波隆纳鲁沃，结束朱罗在锡兰之统治。'))
E(ev('Chola invasion of Kaliṅga', '朱罗入侵羯陵伽', 'evt.invasion', 1110, 1112, [(CHO, 'party', ''), (EGA, 'affected', '')],
     'Kulottuṅga I\'s general Karuṇākara Toṇḍaimāṉ invaded Kaliṅga against Anantavarman Coḍagaṅga, the campaign celebrated in the Kaliṅgattupparaṇi.', '俱罗同伽一世之将卡鲁纳卡拉·通代曼入侵羯陵伽，攻阿难多跋摩·遮陀伽伽，事见《羯陵伽战歌》。', certainty='disputed'))
E(ev('Pandyan civil war of 1169', '1169年潘地亚内战', 'evt.civil_war', 1169, 1177, [(CHO, 'party', ''), (POL, 'party', '')],
     'Parākrama Pāṇḍya and Kulaśēkhara Pāṇḍya fought for Madurai; Parākramabāhu I of Polonnaruwa sent armies for Parākrama\'s line and Rājādhirāja II backed Kulaśēkhara, whose victory restored Chola influence.', '帕拉克拉马·潘地亚与库拉塞卡拉·潘地亚争马杜赖；波隆纳鲁沃之波罗迦罗摩巴忽一世为帕拉克拉马一系出兵，罗阇地罗阇二世支持库拉塞卡拉，其胜利恢复朱罗之影响。', certainty='disputed'))
E(ev('Kulottuṅga III\'s sack of Madurai', '俱罗同伽三世劫掠马杜赖', 'evt.invasion', 1205, 1205, [(CHO, 'party', '')],
     'Kulottuṅga III invaded the Pandya country, sacked Madurai, held a coronation there and destroyed the Pandya coronation hall.', '俱罗同伽三世入侵潘地亚国，劫掠马杜赖，于其地加冕并毁潘地亚之加冕殿。', certainty='disputed'))
# Kadavas
E(ev('Kopperuñjiṅga I\'s capture of Rājarāja III', '科佩伦金加一世俘罗阇罗阇三世', 'evt.war', 1231, 1232, [(KAD, 'party', 'start'), (CHO, 'affected', ''), (HOY, 'party', '')],
     'Kopperuñjiṅga I defeated Rājarāja III at Tellaru and confined him and his ministers at Sēndamaṅgalam; the Hoysala Vīra Narasiṃha II sent two armies and the king was released at Tiruvendipuram (Rājarāja III\'s 16th year, EI 7).', '科佩伦金加一世于特拉鲁败罗阇罗阇三世，囚之及其诸臣于森丹曼加拉姆；曷萨拉之毗罗那罗僧诃二世遣两军，王于蒂鲁文迪普拉姆获释（罗阇罗阇三世第16年，《印度碑铭集》第7卷）。', src='enwiki;ei7_tiruvendipuram;sii12_chronology'))
E(ev('Battle of Perumbalur', '佩伦巴卢尔之战', 'evt.battle', 1241, 1241, [(KAD, 'party', ''), (HOY, 'affected', '')],
     'Kopperuñjiṅga I defeated the Hoysala army at Perumbalur near Tiruchi, killing the generals Keśava and Harihara-daṇḍanāyaka.', '科佩伦金加一世于蒂鲁吉附近之佩伦巴卢尔败曷萨拉军，杀将领克沙瓦与诃利诃罗。'))
E(ev('Siege of Sēndamaṅgalam', '森丹曼加拉姆之围', 'evt.siege', 1254, 1254, [(PN2, 'party', ''), (KAD, 'affected', '')],
     'Jaṭāvarman Sundara Pāṇḍya I besieged Sēndamaṅgalam, defeated Kopperuñjiṅga II and restored his territory to him (SII 5, no. 459; SII 12).', '贾塔跋摩·孙陀罗·潘地亚一世围森丹曼加拉姆，败科佩伦金加二世而复其领地（《南印度铭文》第5卷第459号；第12卷）。', src='enwiki;sii12_chronology'))
if KAD:
    LK(next(e_['event_id'] for e_ in d.t['events'] if e_['name_en'] == 'Defeat of Rājendra III and Rāmanātha'), KAD, 'affected', 'end')
# Sambuvarayas
E(ev('Kumāra Kampaṇa\'s conquest of the Sambuvaraya kingdom', '库马拉·坎帕纳征服桑布瓦拉亚王国', 'evt.invasion', 1361, 1363, [(VIJ, 'party', ''), (SAM, 'affected', 'end')],
     'After Rājanārāyaṇa\'s death, Kumāra Kampaṇa invaded Tondaimandalam, took the Rājagambhīram fort and his general Māraya Nāyaka vanquished Veṉṟumaṇkoṇḍān II (ARE 267 of 1919, Śaka 1285); the Madhuravijayam describes the duel.', '罗阇那罗衍那死后，库马拉·坎帕纳入侵通戴曼达拉姆，取罗阇甘毗兰堡，其将马拉亚·那耶伽败文鲁曼孔丹二世（ARE 1919年第267号，塞种纪元1285年）；《马杜赖征服记》述其决斗。', src='enwiki;ei28_kampana;madhuravijayam_intro'))
# Eastern Gangas
E(ev('Caturdanta-samara', '四牙象之战', 'evt.war', 498, 520, [(EGA, 'party', 'start'), (VKU, 'affected', '')],
     'Indravarman I, son of Mitavarman, led an alliance of the south Kaliṅga kings against the Vishnukundin Indrabhaṭṭāraka in the "war of the four-tusked elephants" and killed him (Godavari grant of Pṛthivīmūla); he then took the title lord of Trikaliṅga.', '密多跋摩之子因陀罗跋摩一世率南羯陵伽诸王联军，于“四牙象之战”中攻毗湿奴昆丁之因陀罗婆吒罗迦并杀之（普利蒂维穆拉之戈达瓦里铜版）；其后称三羯陵伽之主。', src='enwiki;ei25_jirjingi', certainty='disputed'))
LK('E01824', EGA, 'party')
LK('E01814', EGA, 'affected')
E(ev('Anaṅgabhīma III\'s defence against Bengal', '阿难伽毗摩三世抵御孟加拉', 'evt.war', 1220, 1227, [(EGA, 'party', ''), (DEL, 'affected', '')],
     'Anaṅgabhīma III repulsed Ghiyāsuddīn ʿIwaz Shāh, governor of Bengal; the Ṭabaqāt-i Nāṣirī claim of tribute is rejected by historians.', '阿难伽毗摩三世击退孟加拉总督吉亚斯丁·伊瓦兹沙；《纳西尔史话》所称纳贡之说为史家所否定。', certainty='disputed'))
E(ev('Narasiṃha I\'s invasion of Bengal', '那罗僧诃一世入侵孟加拉', 'evt.invasion', 1243, 1245, [(EGA, 'party', ''), (DEL, 'affected', '')],
     'Narasiṃha I defeated Tughral Tughan Khan at Katasin (1243), took Lakhnor and besieged Lakhnauti (1244–1245) until Delhi sent relief; he commemorated his wars with the Sun Temple at Konark.', '那罗僧诃一世于卡塔辛败图赫拉尔·图甘汗（1243年），取拉克诺尔，围勒克瑙蒂（1244—1245年）至德里援军至；以科纳克太阳神庙纪其武功。'))
E(ev('Fīrūz Shāh Tughluq\'s invasion of Odisha', '菲鲁兹沙·图格鲁克入侵奥里萨', 'evt.invasion', 1360, 1361, [(DEL, 'party', ''), (EGA, 'affected', '')],
     'Fīrūz Shāh Tughluq marched through Odisha, desecrated the Jagannātha temple at Puri and levied a tribute of elephants on Bhānudeva III.', '菲鲁兹沙·图格鲁克进兵奥里萨，亵渎普里贾甘纳特神庙，向婆奴提婆三世索取战象为贡。'))
E(ev('Kapilendra\'s seizure of the throne', '迦毗楞陀罗夺位', 'evt.coup', 1434, 1435, [(EGA, 'affected', 'end'), (GAJ, 'party', 'start')],
     'While Bhānudeva IV was at war with the Reddis of Rajahmundry, his minister Kapilendra seized the throne and was crowned at Bhubaneswar on 29 June 1435 (Mādaḷā Pāñji), founding the Sūryavaṃśī Gajapatis.', '婆奴提婆四世与拉贾蒙德里之雷迪交战时，其大臣迦毗楞陀罗夺位，于1435年6月29日在布巴内斯瓦尔加冕（《马达拉编年》），开创太阳族象王朝。', src='enwiki;das_history_odisha'))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Ay kingdom (Vizhinjam)', '阿伊王国（维津贾姆）', 765, 1000, 'i5_v3', PN1,
   'The medieval Āy kings of Vizhinjam (Karuṇantaḍakkaṉ Śrīvallabha c. 857–884, Vikramāditya Varaguṇa c. 884–920) bore Pandya royal names as Pandya vassals after Varaguṇavarman I took the Āy country (c. 765–788); their grants in their own regnal years are not read as independence under R1, because the borrowed Pandya name is itself the acknowledgment. Brief liberation after the Chola conquest of the Pandyas (c. 910) gave way to Chera (Venad) and then Chola rule (by 1005) (S151 C019, recorded in S159)',
   '维津贾姆之中世纪阿伊诸王（卡鲁南塔达坎·室利跋罗婆约857—884年，毗迦罗摩阿迭多·瓦拉古纳约884—920年）在瓦拉古纳跋摩一世取阿伊之地（约765—788年）后以潘地亚藩属身份冠潘地亚王号；其以己纪年颁赐，依R1不读为独立，因所冠潘地亚之名即为承认宗主。朱罗征服潘地亚（约910年）后之短暂自由旋为哲罗（韦纳德）继而朱罗统治（至1005年）所取代（S151 C019，S159记录）')
XC('Mushika kingdom (Ezhimala, medieval)', '穆希卡王国（埃齐马拉，中世纪）', 880, 1124, 'i5_v3', CHE,
   'The medieval Mūṣika kings of Kolladesam (the Mūṣikavaṃśa of Atula, 11th century) were the leading subordinates of the Chera Perumals, bound to send contingents to their wars against the Cholas; one fight with the Chera Jayarāga ended in a marriage settlement. Their kings are known from the chronicle and a few inscriptions without a datable independent period (R1 a); continuity with Kolathunadu (P01385 area, S151 C151) is tested in B14 (S151 C020, recorded in S159)',
   '科拉德萨姆之中世纪穆希卡诸王（阿图拉十一世纪之《穆希卡世系》）为哲罗佩鲁马尔之首要藩属，须为其对朱罗之战出兵；与哲罗之阇耶罗伽一战以联姻和解。其诸王见于编年与少数铭文，无可断代之独立时期（R1 a）；与科拉图纳杜之延续于B14检验（S151 C020，S159记录）')
XC('Tamil feudatory houses (Bāṇas, Vaidumbas, Kongu Cheras, Muttaraiyar)', '泰米尔藩属诸家（巴纳、韦敦巴、孔古哲罗、穆塔拉亚尔）', 650, 1000, 'i5_v3', CHO,
   'Hereditary feudatories of the Pallavas, Pandyas, Western Gangas, Rashtrakutas and Cholas: the Muttaraiyar held Thanjavur for the Pallavas and later the Pandyas until Vijayālaya took it (c. 848); the Bāṇas and Vaidumbas served the Rashtrakutas until Parāntaka I uprooted them; the Kongu Cheras are known from a few records. None had a lasting independent period (R1 a) (S151 C085 Tamil members, recorded in S159)',
   '帕拉瓦、潘地亚、西恒伽、罗湿陀罗拘陀与朱罗之世袭藩属：穆塔拉亚尔先为帕拉瓦、后为潘地亚据坦贾武尔，至毗阇耶罗耶取之（约848年）；巴纳与韦敦巴事罗湿陀罗拘陀，至帕兰塔卡一世拔除之；孔古哲罗仅见于少数记载。无一有持久之独立时期（R1 a）（S151 C085之泰米尔诸家，S159记录）')
XC('Pandya princes under Chola overlordship', '朱罗宗主下之潘地亚王子', 966 if A3 else 920, 1216, 'i5_v3', PN2,
   'After ' + ('Vīra Pāṇḍya\'s death (c. 966)' if A3 else 'the Chola conquest (c. 920)') + ' the Pandya country was ruled by the Cholas, from Rājendra I through Chola princes styled Cōḻa-Pāṇḍya (1018–1070). Pandya princes reappear from the 1070s (Śrīvallabha Mānakulācala, Māravarman Śrīvallabha, Parākrama, Kulaśēkhara, Jaṭāvarman Kulaśēkhara I) with grants in their own regnal years, but the Cholas and the Sinhalese chose between claimants in the civil war of 1169–1177 and Kulottuṅga III sacked Madurai (c. 1205): no lasting independent period before Māravarman Sundara Pāṇḍya I (1216, P01371). '
   + ('' if A3 else 'Vīra Pāṇḍya (c. 946–966), who ruled in his own regnal years and killed a Chola king, is recorded here (S159 D3 b: independence under one king and under 25 years). ') + '(S159)',
   ('维拉·潘地亚死后（约966年）' if A3 else '朱罗征服后（约920年）') + '潘地亚国归朱罗统治，自罗贞陀罗一世起由号“朱罗-潘地亚”之朱罗王子治之（1018—1070年）。1070年代起潘地亚王子复现（室利跋罗婆·摩那俱罗遮罗、摩罗跋摩·室利跋罗婆、帕拉克拉马、库拉塞卡拉、贾塔跋摩·库拉塞卡拉一世），以己纪年颁赐，然朱罗与僧伽罗于1169—1177年内战中择立王位争夺者，俱罗同伽三世劫掠马杜赖（约1205年）：摩罗跋摩·孙陀罗·潘地亚一世（1216年，P01371）以前无持久之独立时期。'
   + ('' if A3 else '维拉·潘地亚（约946—966年）以己纪年统治并杀一朱罗之王，记录于此（S159 D3 b：独立仅一王且不足二十五年）。') + '（S159）', src='enwiki;ei25_vira_pandya')
if D1 != 'a':
    XC('Gangas of Kalinganagara', '羯陵伽城之恒伽', 498, EG_S, 'i5_v3', EGA,
       'The Ganga kings of Kaliṅga from Indravarman I (Ganga era from 498, EI 25, EI 26) to ' + ('Rājarāja I (1077)' if D1 == 'b' else 'Madhukāmārṇava (1038)') + ' are counted as subordinate kings (S159 D1 ' + D1 + '): the Bhauma-Karas briefly ruled them (mid-9th century), the Eastern Chalukyas claimed supremacy (later 9th century), the Somavaṃśīs held them for a time (late 10th century)' + (' and the Cholas installed Coḍagaṅga under the protection of his Chola uncle (1070s)' if D1 == 'b' else '') + '. Their house continues in the polity (S159)',
       '自因陀罗跋摩一世（恒伽纪元始于498年，《印度碑铭集》第25、26卷）至' + ('罗阇罗阇一世（1077年）' if D1 == 'b' else '摩图迦摩罗那婆（1038年）') + '之羯陵伽恒伽诸王计为臣属之王（S159 D1 ' + D1 + '）：鲍玛-卡拉曾短暂统治之（九世纪中），东遮娄其称宗主（九世纪后期），苏摩婆姆希一度控制之（十世纪末）' + ('，朱罗于其朱罗舅父保护下立遮陀伽伽（1070年代）' if D1 == 'b' else '') + '。其王族延续于本政权（S159）', src='enwiki;ei25_jirjingi;ei26_ganga_era;das_history_odisha')
if not A4:
    XC('Kadava kingdom (Sendamangalam)', '卡达瓦王国（森丹曼加拉姆）', 1231, 1279, 'i5_v3', CHO,
       'Kopperuñjiṅga I and II, former Chola officers who imprisoned Rājarāja III (1231–1232), took the title Sakalabhuvanacakravartin and fought the Hoysalas and Telugu chiefs, are recorded as feudatories (S159 D4 b): their records keep the Chola regnal frame in part, and Jaṭāvarman Sundara Pāṇḍya restored Kopperuñjiṅga II after the siege of 1254 (SII 12; EI 7) (S159)',
       '曾为朱罗官员、囚罗阇罗阇三世（1231—1232年）、称全世界转轮王并与曷萨拉及泰卢固诸首领作战之科佩伦金加一世与二世记为藩属（S159 D4 b）：其铭文部分仍用朱罗纪年框架，且贾塔跋摩·孙陀罗·潘地亚于1254年围城后复立科佩伦金加二世（《南印度铭文》第12卷；《印度碑铭集》第7卷）（S159）', src='enwiki;sii12_chronology;ei7_tiruvendipuram')
if not A5:
    XC('Sambuvarayas (Tondaimandalam)', '桑布瓦拉亚（通戴曼达拉姆）', 1322, 1363, 'i5_v3', PN2,
       'Chola, then Pandya feudatories of northern Tondaimandalam; Veṉṟumaṇkoṇḍa (1322) and Rājanārāyaṇa Sambuvarāya ruled in their own regnal years with imperial titles and coins until Kumāra Kampaṇa\'s conquest (c. 1363), but are recorded (S159 D5 b): their records cease during the Delhi occupation, and the Sāḷuvābhyudaya has Sāḷuva Maṅgu subdue and restore them (EI 28) (S151 C100, recorded in S159)',
       '北通戴曼达拉姆之朱罗、后潘地亚藩属；文鲁曼孔达（1322年）与罗阇那罗衍那·桑布瓦拉亚以己纪年、帝号并铸钱统治，至库马拉·坎帕纳征服（约1363年），然记录之（S159 D5 b）：德里占领期间其铭文中断，且《萨卢瓦兴起记》谓萨卢瓦·曼古平之而复立之（《印度碑铭集》第28卷）（S151 C100，S159记录）', src='enwiki;ei28_kampana;madhuravijayam_intro')

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested (rows in notes/review/S3-G04-flag-check.csv)
# ------------------------------------------------------------------ 10. administrations (W10): none (Delhi, the Madurai Sultanate, Vijayanagara, the Gajapatis and the Kerala kingdoms follow)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-15)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(PN1, 'Pandya Dynasty', 'same', 'Q844910', 'Snapshots 592–921 (77.5 thousand km², one polygon); this polity is c. 560–920' + (' and c. 946–966' if A3 else '') + ' (date_check)', '快照592—921年（7.75万平方公里，单一多边形）；本政权为约560—920年' + ('及约946—966年' if A3 else '') + '（date_check）')
CW(PN2, 'Pandya Empire', 'same', 'Q844910', 'Snapshots 1216–1325 (25–220 thousand km²); this polity is 1216–c. 1345 (date_check)', '快照1216—1325年（2.5万至22万平方公里）；本政权为1216—约1345年（date_check）')
CW(CHO, 'Chola Empire', 'same', 'Q6806806', f'Snapshots 850–1259 (3–522 thousand km²; the peaks include Vengi and campaign areas); this polity is c. {CH_S}–1279 (date_check: Cliopatria ends in 1259)', f'快照850—1259年（3千至52.2万平方公里；峰值含文耆与征战地区）；本政权为约{CH_S}—1279年（date_check：Cliopatria止于1259年）')
CW(EGA, 'Eastern Ganga Kingdom', 'same', 'Q250515', f'Snapshots 1056–1351 (151–206 thousand km²); this polity is {"c. " if D1 == "a" else ""}{EG_S}–1435 (date_check)', f'快照1056—1351年（15.1万至20.6万平方公里）；本政权为{"约" if D1 == "a" else ""}{EG_S}—1435年（date_check）')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #7 Maurya Empire
RSRC = {PN1: 'enwiki;ei25_vira_pandya' if A3 else 'enwiki', PN2: 'enwiki;sii12_chronology', CHE: 'enwiki', CHO: 'enwiki;sii12_chronology',
        EGA: 'enwiki;das_history_odisha'}
if KAD:
    RSRC[KAD] = 'enwiki;sii12_chronology;ei7_tiruvendipuram'
if SAM:
    RSRC[SAM] = 'enwiki;ei28_kampana'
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
print('S159 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
