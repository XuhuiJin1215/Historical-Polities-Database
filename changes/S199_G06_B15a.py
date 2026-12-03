"""S199 — S3-G06-B15a: the Seljuks and Anatolia after Manzikert, 1037–1277 (the Great Seljuk Empire, the Danishmendids, the Sultanate of Rum and the
County of Edessa; adds the Seljuks of Kerman (R4, C148), the Saltukids (C151), the Mengujekids (C153) and the Shah-Armens (C162); tests the Malatya
Danishmendids (C171), the Mengujek line of Divriği (C153), Philaretos Brachamios (C152), Çaka of Smyrna (C158), the Armenian lordships (C156), the
Dilmaç and Çubuk beyliks (C157), Theodore Mangaphas (C171); C168 kept as part of P00471).
PROPOSED 2026-11-17. Report notes/sessions/2026-11-17-S199-G06-B15a.md. Template: changes/S198_G06_B14.py.
B15 was split by Xuhui's choice (2026-11-17): B15a here; B15b (the Artuqids, Cilicia, the Latin Empire, Trebizond) next.
West Asia Rules R1–R8 (standards v1.51). Batch size: 33 phases under the defaults (W1 guide about 45); about 110 ruler rows researched.

Switches (recommendation first; see the report):
  D1 Seljuks of Kerman (R4), start: 'a' 1048 (Qavurt's melikate at Bardasir with its own army and revenue, wars on its own account; TDV/İA date) |
     'b' 1041 (enwiki; the first raids into Kerman).
  D2 The Danishmend partition of 1142 (C171): 'a' the Sivas meliks continue P00490 (title and core lands) to 1175; the Malatya emirs added 1142–1178 |
     'b' one polity to 1178 (legacy), the Malatya emirs as co-monarchs.
  D3 Founders known only from later sources (Saltukids, Mengujekids): 'a' start at the founders' grants after Manzikert, c. 1072 (TDV; Rashid al-Din) |
     'b' start at the first dated record (Saltukids 1102, Ali in Ibn al-Athir; Mengujekids 1118, Ishak).
  D4 The Mengujek line of Divriği (C153): 'a' added 1142–1277 (own succession, coins, the Great Mosque and Hospital) | 'b' recorded i5_v3.
  D5 Philaretos Brachamios (C152): 'a' added 1072–1087 (claimed the empire against Michael VII, then the emperor's nominal doux of Antioch; appointed his
     own doukes) | 'b' recorded i1 (a Byzantine commander and governor).
  D6 Çaka of Smyrna (C158): 'a' added c. 1081–1097 (a Turkish emirate with a fleet; EI3 "an Islamic polity") | 'b' recorded defer (one narrative source).

Run from the repo root:  python changes/S199_G06_B15a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')
SW = {k: os.environ.get(f'S199_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S199')
SEL, DAN, RUM, EDE = 'P00471', 'P00490', 'P00493', 'P00499'
LEG_R = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in (SEL, DAN, RUM, EDE)}
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
BYZ, ABB, GHA, KHW, JER, ANT, AYY, MON, ILK, ELD, ZSY, SSY, UQA = ('P00176', 'P00313', 'P00433', 'P00492', 'P00501', 'P00500', 'P00541', 'P00561',
                                                                  'P00598', 'P00524', 'P01912', 'P01915', 'P00439')
TAG = ('S3-G06-B15a (S199): ', 'S3-G06-B15a（S199）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

TKIR, IDIN, TSAL, TMEN, TAHL, TCAK, ECAK, BDAN, TZUN, DOAKS = (
    'tdv_selcuklular_kirman', 'iranica_dinar_malek', 'tdv_saltuklular', 'tdv_mengucukluler', 'tdv_ahlatsahlar', 'tdv_caka_bey', 'ei3_caka_bey',
    'britannica_danishmend', 'tdv_zunnun', 'doaks_philaretos')
TDV = 'TDV İslâm Ansiklopedisi (Türkiye Diyanet Vakfı), '
for args in [
        (TKIR, TDV + 'F. Sümer, "SELÇUKLULAR" §II "Kirman Selçukluları (1048-1187)", and E. Merçil, "KİRMAN" (read through search extracts)',
         'https://islamansiklopedisi.org.tr/selcuklular', DATE,
         'Read through search extracts: section II of the article is headed "Kirman Selçukluları (1048-1187)"; Qavurd began raiding Kerman in 434 (1042-43), then conquered '
         'northern Kerman (Sardsir), then under the Buyids, founding the Kirman Seljuk state (440/1048); a YÖK thesis abstract adds that he rebelled against Alp Arslan several '
         'times and that the Kerman meliks were subject to the Great Seljuks until Sanjar\'s captivity and death.'),
        (IDIN, 'Encyclopaedia Iranica, C. E. Bosworth, "DĪNĀR, MALEK" (read through search extracts)', 'https://www.iranicaonline.org/articles/dinar-malek', DATE,
         'Read through search extracts: Malek Dinar (d. 591/1195), a leader of the Oghuz Turkmen in Khorasan, ruler of Kerman in the latter years of the 12th century; he married '
         'a daughter of the Seljuk Toghrel-Shah b. Mohammad (r. 551-65/1156-70) to legitimise his rule.'),
        (TSAL, TDV + 'A. Özaydın, "SALTUKLULAR" (read through a search extract)', 'https://islamansiklopedisi.org.tr/saltuklular', DATE,
         'Read through a search extract: one of the first Turkish beyliks of Anatolia; nothing is known of the founder Abu\'l-Qasim Izz al-Din Saltuk\'s life before Manzikert; '
         'Saltuk was followed by his son Ali, whom Ibn al-Athir names as head of the beylik in 496 (1102-03); dynasty 1071-1202 (TDV related-articles list).'),
        (TMEN, TDV + 'F. Sümer, "MENGÜCÜKLÜLER", with A. Balgalmış, "DİVRİĞİ", and İ. Miroğlu, "ERZİNCAN" (read through search extracts)',
         'https://islamansiklopedisi.org.tr/mengucukluler', DATE,
         'Read through search extracts: Rashid al-Din names Mengüjek Gazi among Alp Arslan\'s beys who took Erzincan, Kemah and Kögonya after Manzikert; after Ishak\'s death (1142) '
         'the Mengujekids split into the Kemah-Erzincan and Divriği branches, Ishak\'s son Süleyman heading Divriği (later beys Şehinşah, Süleyman Şah II, Ahmed Şah, Melik '
         'Sâlih); Kayqubad I annexed Erzincan (1228).'),
        (TAHL, TDV + 'F. Sümer, "AHLATŞAHLAR" (read through a search extract)', 'https://islamansiklopedisi.org.tr/ahlatsahlar', DATE,
         'Read through a search extract: the founder Sökmen al-Qutbi was a Turkish mamluk of the Seljuk prince Qutb al-Din Isma\'il; according to Abu\'l-Fida the people of Ahlat, '
         'tired of the Marwanids, called him in and surrendered the city in 1100, the founding date of the Ahlatshah state; he took Mayyafariqin in 1109.'),
        (TCAK, TDV + 'M. İlgürel, "ÇAKA BEY" (read through a search extract)', 'https://islamansiklopedisi.org.tr/caka-bey', DATE,
         'Read through a search extract: deprived of his privileges by Alexios Komnenos, Çaka later took Smyrna (the date is unknown); he defeated a Byzantine fleet, and in spring '
         '1092 the emperor sent John Doukas by land and Dalassenos by sea to retake Mytilene, which Çaka had left to his brother Yalvaç.'),
        (ECAK, 'Encyclopaedia of Islam THREE, A. Mallett, "Çaka Bey" (read through a catalogue extract and a Turkish translation, İzmir Araştırmaları Dergisi 3, 2016)',
         'https://lib.ir/fa/book/90422800/Caka-Bey-Encyclopaedia-of-Islam-THREE', DATE,
         'Read through extracts: Çaka (or Çakan) Bey was a Turkish emir who founded an Islamic polity based on Smyrna in or just before 473-4/1081; he took Chios, Samos, Mytilene '
         'and Rhodes and built a fleet; the Byzantines retook most of the islands in 1091-1092; some date his death to 1093 (Kilij Arslan I), others to after 1096.'),
        (BDAN, 'Encyclopaedia Britannica, "Dānishmend dynasty" (read through a search extract)', 'https://www.britannica.com/topic/Danishmend-dynasty', DATE,
         'Read through a search extract: Turkmen dynasty in the Sivas-Kayseri-Malatya-Kastamonu region from about 1071 to 1178; in 1102 Danishmend took Malatya and died in 1104; '
         'on Mehmed\'s death (1142) the territory was divided between Yağıbasan in Sivas, Ayn al-Dawla in Malatya-Elbistan and Dhu\'n-Nun in Kayseri; Kilij Arslan II took Sivas, '
         'Tokat and Amasya (1175); the Malatya branch came under Seljuk control in 1178.'),
        (TZUN, TDV + 'M. Kesik, "ZÜNNÛN" (read through an extract of the Küre Ansiklopedi copy)', 'https://kureansiklopedi.com/tr/detay/zunnun', DATE,
         'Read through an extract: founder of the Kayseri branch (1143, 1172-1175); after Mehmed\'s death Ayn al-Dawla took Malatya with Mehmed\'s other son Yunus, Mesud I '
         'restored Zünnun at Kayseri, and the Danishmend beylik was thus divided into the Sivas, Malatya and Kayseri branches (1143).'),
        (DOAKS, 'Dumbarton Oaks, Byzantine seals BZS.1955.1.3396 (Philaretos Brachamios, magistros and doux) and "New Byzantine Seals" (newsletter) (read through search extracts)',
         'https://www.doaks.org/resources/seals/byzantine-seals/BZS.1955.1.3396/view', DATE,
         'Read through search extracts: Philaretos "effectively became an independent warlord living between the remnants of the Byzantine Empire and the Seljuk sultanate"; it was '
         'he, not the emperor, who appointed Theodore Chetames doux of Melitene; Basil Apokapes seized Edessa for him in 1077-78; he held Edessa 1083-1086; he is attested as '
         'kouropalates from the first year of Botaneiates (1078).')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='circa', ep='circa', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': ((TAG[0] if tag else '') + en).strip(), 'note_zh': ((TAG[1] if tag else '') + zh).strip()}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API; Niksar a hand point)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.niksar', 'Niksar', '尼克萨尔', 'Niksar, Tokat', '托卡特省尼克萨尔', 'TUR', '40.5917', '36.9517', 'Q513980',
         'Neocaesarea, an early Danishmend seat (hand point; the enwiki API has no coordinates)', '新凯撒里亚，达尼什曼德家早期驻地（手标；英文维基API无坐标）'),
        ('place.malatya', 'Malatya', '马拉蒂亚', 'Malatya', '马拉蒂亚', 'TUR', '38.3502', '38.3167', 'Q165995', 'Melitene, seat of the Malatya Danishmendids (1142–1178)',
         '梅利泰内，马拉蒂亚达尼什曼德家之驻地（1142—1178年）'),
        ('place.nicaea', 'Nicaea', '尼西亚', 'İznik, Bursa', '布尔萨省伊兹尼克', 'TUR', '40.4292', '29.7211', 'Q217125', 'First capital of the Seljuks of Rum (to 1097)',
         '罗姆塞尔柱首个都城（至1097年）'),
        ('place.erzurum', 'Erzurum', '埃尔祖鲁姆', 'Erzurum', '埃尔祖鲁姆', 'TUR', '39.9086', '41.2769', 'Q122803', 'Seat of the Saltukids (to 1202)', '萨尔图克家之驻地（至1202年）'),
        ('place.divrigi', 'Divriği', '迪夫里伊', 'Divriği, Sivas', '锡瓦斯省迪夫里伊', 'TUR', '39.3667', '38.1167', 'Q743587', 'Seat of the Mengujek line of Divriği (1142–1277)',
         '门居切克家迪夫里伊支之驻地（1142—1277年）'),
        ('place.ahlat', 'Ahlat', '阿赫拉特', 'Ahlat, Bitlis', '比特利斯省阿赫拉特', 'TUR', '38.7528', '42.4944', 'Q400362', 'Khilat on Lake Van, seat of the Shah-Armens (1100–1207)',
         '凡湖畔之希拉特，沙阿尔门家之驻地（1100—1207年）'),
        ('place.smyrna', 'Smyrna', '士麦那', 'İzmir', '伊兹密尔', 'TUR', '38.4244', '27.1322', 'Q35997', 'Seat of Çaka Bey (c. 1081–1097)', '查卡贝伊之驻地（约1081—1097年）'),
        ('place.merv', 'Merv', '梅尔夫', 'Mary, Turkmenistan', '土库曼斯坦马雷', 'TKM', '37.6628', '62.1925', 'Q193325', 'Sanjar\'s capital (1097–1157)', '桑贾尔之都城（1097—1157年）'),
        ('place.bam', 'Bam', '巴姆', 'Bam, Kerman', '克尔曼省巴姆', 'IRN', '29.0994', '58.3436', 'Q106636', 'Last capital of the Seljuks of Kerman (1183–1186)', '克尔曼塞尔柱末代都城（1183—1186年）'),
        ('place.turbessel', 'Turbessel', '图尔贝塞尔', 'Tell Bashir (Gündoğan), Gaziantep', '加济安泰普省泰勒巴希尔（京多安）', 'TUR', '36.8789', '37.5456', 'Q49353046',
         'Fortress west of the Euphrates, seat of the counts of Edessa after 1144', '幼发拉底河以西之要塞，1144年后埃德萨伯爵之驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.kerman', '30.2625', '57.0575', 'Q171714'), ('place.sivas', '39.7506', '37.015', 'Q107401'), ('place.konya', '37.8744', '32.4931', 'Q79857'),
                            ('place.erzincan', '39.7464', '39.4914', 'Q136217'), ('place.antioch', '36.2025', '36.1606', 'Q80561')):
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S199)')
d.add_term('titles', id='title.melike', en='Melike', zh='女麦立克', gender='f', source=W, note_en='Female form of melik (malik), for a ruling queen of a Turkish beylik',
           note_zh='麦立克之阴性形式，用于突厥贝伊国之女性统治者')
d.add_term('titles', id='title.pervane', en='Pervane', zh='帕尔瓦内', gender='m', source=W, note_en='Keeper of the seal of the Seljuks of Rum, the effective head of government under the Mongols',
           note_zh='罗姆塞尔柱之掌玺官，蒙古统治下之实际政府首脑')
if A5:
    d.add_term('titles', id='title.doux', en='Doux', zh='都督', gender='m', source=W, note_en='Byzantine military governor of a frontier command (duke)', note_zh='拜占庭边区军事长官（公爵）')

# ------------------------------------------------------------------ 1. adds
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
KER = MAL = SAL = MEN = DIV = SHA = PHI = SMY = None

# --- Seljuks of Kerman (S184 C148; R4 a; D1)
KS = 1048 if A1 else 1041
KR_EN = ('S184 C148 (R4 a). The Seljuk melikate of Kerman, held by the line of Qavurt, son of Chaghri Beg, with its capital at Bardasir (Kerman). Qavurt raided Kerman from c. 1041 '
         '(enwiki) and in 1042-43 (TDV) and took northern Kerman from the Buyid governor in 1048. ' + (
         'Starts in 1048 (TDV), when Qavurt, with his own army and revenue, made Bardasir the seat of a melikate in the Seljuk family confederation and made war on his own account '
         '(the Kufs, Hormuz, Oman, Fars in 1062); he struck coins in his own name and rebelled against Alp Arslan (1067) and Malik-Shah (Kerj Abu Dulaf, 1073) (S199 D1 a). '
         'Nominal start: 1041 (the first raids). ' if A1 else
         'Starts c. 1041, when Qavurt defeated the Buyid army in Kerman and Makran (enwiki; S199 D1 b); TDV dates the founding of the state to his taking of Bardasir in 1048. ')
         + 'His sons kept the melikate after Malik-Shah executed him; under Arslan-Shah I and Muhammad-Shah I (1101–1156) it ruled Oman and the ports of the Gulf trade and was '
         'subject to the Great Seljuks until Sanjar\'s death (TDV). The war among Tughril-Shah\'s sons (1170–1177) and the Ghuzz bands (from c. 1179) wrecked the province. '
         'Ends c. 1186, when Muhammad-Shah II abandoned Bam and the Ghuzz chief Malik Dinar took Kerman (Iranica; enwiki has 1187). ' + T_A[0] + '1048 (coins of Qavurt; '
         'Ibn al-Athir; Muhammad b. Ibrahim, Tarikh-i Saljuqiyan-i Kirman, later but from Kerman records).')
KR_ZH = ('S184 C148（R4 a）。察格里伯克之子卡乌尔特一系所据之克尔曼塞尔柱王国，都巴尔达西尔（克尔曼）。卡乌尔特约1041年起（英文维基）及1042—43年（土耳其宗教基金会伊斯兰百科全书）袭克尔曼，1048年自布韦希家总督手中取北克尔曼。' + (
         '以1048年为始（土耳其宗教基金会伊斯兰百科全书）：时卡乌尔特自有军队与税收，以巴尔达西尔为塞尔柱家族联合体内一王国之驻地，并自主征战（库夫斯人、霍尔木兹、阿曼、1062年之法尔斯）；其以己名铸币，叛阿尔普·阿尔斯兰（1067年）与马利克沙（卡拉吉·阿布·杜拉夫，1073年）'
         '（S199 D1 a）。名义起始：1041年（最初之侵袭）。' if A1 else
         '约以1041年为始：时卡乌尔特于克尔曼与莫克兰败布韦希军（英文维基；S199 D1 b）；土耳其宗教基金会伊斯兰百科全书以1048年取巴尔达西尔为建国之年。')
         + '马利克沙处死卡乌尔特后其诸子仍保其国；阿尔斯兰沙一世与穆罕默德沙一世时（1101—1156年）领阿曼及海湾贸易诸港，至桑贾尔卒前臣属大塞尔柱（土耳其宗教基金会伊斯兰百科全书）。图格里勒沙诸子之战（1170—1177年）与古兹人（约1179年起）毁其省。'
         '约1186年穆罕默德沙二世弃巴姆、古兹首领马利克·迪纳尔取克尔曼而终（伊朗百科全书；英文维基作1187年）。' + T_A[1] + '1048年（卡乌尔特之钱币；伊本·艾西尔；穆罕默德·本·易卜拉欣《克尔曼塞尔柱史》，晚出而据克尔曼档案）。')
KER = add('ker', {'evidence_tier': 'A', 'present_day_codes': 'IRN;OMN', 'name_en': 'Seljuks of Kerman', 'name_zh': '克尔曼塞尔柱王朝', 'enwiki': 'Kerman Seljuk Sultanate',
                  'wikidata': 'Q491790', 'founder_en': 'Qavurt', 'founder_zh': '卡乌尔特'},
          [SP(KS, 1186, 'enwiki;' + TKIR + ';' + IDIN, KR_EN, KR_ZH, sp='exact' if A1 else 'circa')],
          [P(KS, 1073, 'Qavurt', '卡乌尔特',
             ('From the taking of Bardasir (1048): ' if A1 else 'From the first conquests (c. 1041): Bardasir (1048), ') + 'the Kufs and Hormuz, Fars (1062–1065), the revolts of 1067 and 1073, until Qavurt\'s defeat at Kerj Abu Dulaf (1073).',
             ('自取巴尔达西尔（1048年）起：' if A1 else '自最初之征服（约1041年）起：巴尔达西尔（1048年），') + '库夫斯人与霍尔木兹，法尔斯（1062—1065年），1067与1073年之叛，至卡乌尔特败于卡拉吉·阿布·杜拉夫（1073年）止。'),
           P(1073, 1170, 'Qavurt\'s sons and grandsons', '卡乌尔特之子孙',
             'From Qavurt\'s death (1073): Sultan-Shah\'s submission, Turan-Shah I, the Ismaili Iran-Shah, the long reigns of Arslan-Shah I and Muhammad-Shah I, Oman and the Gulf ports, until Tughril-Shah\'s death (1170).',
             '自卡乌尔特卒（1073年）起：苏尔坦沙称臣，图兰沙一世，信伊斯玛仪派之伊朗沙，阿尔斯兰沙一世与穆罕默德沙一世之长期统治，阿曼与海湾诸港，至图格里勒沙卒（1170年）止。'),
           P(1170, 1186, 'Civil war and the Ghuzz', '内战与古兹人',
             'From Tughril-Shah\'s death (1170): the war of Bahram-Shah, Arslan-Shah II and Turan-Shah II, the Ghuzz bands, the move to Bam, until Malik Dinar took Kerman (1186).',
             '自图格里勒沙卒（1170年）起：巴赫拉姆沙、阿尔斯兰沙二世与图兰沙二世之战，古兹人，迁都巴姆，至马利克·迪纳尔取克尔曼（1186年）止。')],
          'enwiki;' + TKIR, TAG[0] + 'S184 C148 (R4 a; D1)')

# --- Malatya Danishmendids (S184 C171; D2)
if A2:
    ML_EN = ('S184 C171 (S199 D2 a). The Danishmend emirate of Malatya (Melitene) and Elbistan, held by the line of Emir Gazi\'s son Ayn al-Dawla. Starts in 1142, when on Melik '
             'Mehmed Gazi\'s death the Danishmend lands were divided (Britannica: Yağıbasan in Sivas, Ayn al-Dawla in Malatya-Elbistan, Dhu\'n-Nun in Kayseri; TDV "Zünnûn": '
             'three branches by 1143): the Sivas meliks kept the title and the core (P00490), and Ayn al-Dawla took Malatya with Mehmed\'s son Yunus and ruled it with his own '
             'succession and army, an emir among the Byzantines, the Rum sultans and the Zengids. His sons and grandsons fought over it (Fahreddin, Efridun); Nasreddin Muhammad '
             'returned (1175) and ruled as a Seljuk vassal. Ends in 1178, when Kilij Arslan II took Malatya (Britannica). ' + T_A[0] + '1142 (coins; Michael the Syrian, '
             'whose patriarchal see was in the emirate).')
    ML_ZH = ('S184 C171（S199 D2 a）。埃米尔·加齐之子艾因·道拉一系所据之马拉蒂亚（梅利泰内）与埃尔比斯坦达尼什曼德家埃米尔国。以1142年为始：时麦立克·穆罕默德·加齐卒，达尼什曼德之地被分（大英百科全书：亚吉巴桑据锡瓦斯，艾因·道拉据马拉蒂亚—埃尔比斯坦，'
             '祖努恩据开塞利；土耳其宗教基金会伊斯兰百科全书“祖努恩”：1143年已分三支）：锡瓦斯诸麦立克保有称号与核心（P00490），艾因·道拉与穆罕默德之子尤努斯取马拉蒂亚，自有继承与军队而治之，周旋于拜占庭、罗姆苏丹与赞吉家之间。'
             '其子孙争之（法赫尔丁、埃夫里敦）；纳斯尔丁·穆罕默德复归（1175年），为塞尔柱附庸。1178年基利杰·阿尔斯兰二世取马拉蒂亚而终（大英百科全书）。' + T_A[1] + '1142年（钱币；叙利亚人米海尔，其宗主教座即在此埃米尔国内）。')
    MAL = add('mal', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Danishmendids', 'name_zh': '达尼什曼德王朝', 'qualifier_en': 'Malatya', 'qualifier_zh': '马拉蒂亚',
                      'enwiki': 'Danishmendids', 'founder_en': 'Ayn al-Dawla', 'founder_zh': '艾因·道拉'},
              [SP(1142, 1178, 'enwiki;' + BDAN + ';' + TZUN, ML_EN, ML_ZH, sp='exact', ep='exact')],
              [P(1142, 1178, 'The Malatya emirs', '马拉蒂亚诸埃米尔',
                 'The whole polity: from the partition (1142): Ayn al-Dawla, Zülkarneyn, Nasreddin Muhammad, the family wars of the 1170s, until Kilij Arslan II took Malatya (1178).',
                 '整个政权：自分国（1142年）起：艾因·道拉，祖勒卡尔奈因，纳斯尔丁·穆罕默德，1170年代之家族战争，至基利杰·阿尔斯兰二世取马拉蒂亚（1178年）止。')],
              'enwiki;' + BDAN, TAG[0] + 'S184 C171 (D2 a: the Malatya line)')

# --- Saltukids (S184 C151; D3)
SS = 1072 if A3 else 1102
SA_EN = ('S184 C151. The Saltukid emirate of Erzurum, one of the first Turkish beyliks of Anatolia. ' + (
         'Starts c. 1072, when after Manzikert Alp Arslan gave Erzurum and its region to his commander Abu\'l-Qasim Izz al-Din Saltuk (TDV; Bosworth); nothing is known of Saltuk\'s '
         'rule, and the first dated record is his son Ali at the head of the beylik in 1102-03 (Ibn al-Athir) (S199 D3 a). ' if A3 else
         'Starts in 1102, the first dated record of the house, when Ibn al-Athir names Ali, son of the founder Saltuk, at the head of the beylik (TDV; S199 D3 b). Traditional (nominal) '
         'start: 1072 (Alp Arslan\'s grant of Erzurum to Saltuk after Manzikert). ')
         + 'The emirs owed allegiance to the Great Seljuks, then to the sultans of Iraq and the Eldiguzid atabegs, and fought the Georgians for Kars and Ani on their own account '
         '(Saltuk II captured by Demetrius I, 1153/54; Ani, 1161; Erzurum besieged by George III, 1184). Melike Mama Hatun ruled about 1191–1200. Ends in 1202, when the Rum sultan '
         'Süleymanshah II deposed Ala al-Din Muhammad on his way to Georgia and gave Erzurum to his brother Tughril-Shah. ' + T_A[0] + '1102 (Ibn al-Athir; coins of Saltuk II).')
SA_ZH = ('S184 C151。埃尔祖鲁姆之萨尔图克家埃米尔国，安纳托利亚最早之突厥贝伊国之一。' + (
         '约以1072年为始：时曼齐刻尔特之战后阿尔普·阿尔斯兰以埃尔祖鲁姆及其地授其将阿布勒·卡西姆·伊兹丁·萨尔图克（土耳其宗教基金会伊斯兰百科全书；博斯沃思）；萨尔图克之治无所知，最早之纪年记载为其子阿里于1102—03年为贝伊国之首（伊本·艾西尔）（S199 D3 a）。' if A3 else
         '以1102年为始：为该家族最早之纪年记载，伊本·艾西尔载创立者萨尔图克之子阿里为贝伊国之首（土耳其宗教基金会伊斯兰百科全书；S199 D3 b）。传统（名义）起始：1072年（曼齐刻尔特之战后阿尔普·阿尔斯兰以埃尔祖鲁姆授萨尔图克）。')
         + '诸埃米尔先后奉大塞尔柱、伊拉克苏丹与埃尔迪古兹家阿塔伯克，并自主与格鲁吉亚争卡尔斯与阿尼（萨尔图克二世为德米特里一世所擒，1153/54年；阿尼，1161年；格奥尔基三世围埃尔祖鲁姆，1184年）。女麦立克玛玛哈屯约1191—1200年在位。'
         '1202年罗姆苏丹苏莱曼沙二世征格鲁吉亚途中废阿拉丁·穆罕默德、以埃尔祖鲁姆授其弟图格里勒沙而终。' + T_A[1] + '1102年（伊本·艾西尔；萨尔图克二世之钱币）。')
SAL = add('sal', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Saltukids', 'name_zh': '萨尔图克王朝', 'enwiki': 'Saltukids', 'wikidata': 'Q2031186',
                  'founder_en': 'Saltuk' if A3 else 'Ali ibn Saltuk', 'founder_zh': '萨尔图克' if A3 else '阿里·本·萨尔图克'},
          [SP(SS, 1202, 'enwiki;' + TSAL, SA_EN, SA_ZH, cert='probable' if A3 else 'probable', sp='circa', ep='exact')],
          [P(SS, 1132, 'Saltuk and his sons' if A3 else 'Ali and Ghazi', '萨尔图克及其诸子' if A3 else '阿里与加齐',
             ('From the grant of Erzurum (c. 1072): Saltuk, ' if A3 else 'From the first record (1102): ') + 'Ali\'s campaigns with Togan Arslan of Bitlis against Georgia (1121), Ghazi\'s Tepsi Minare, until Saltuk II\'s accession (1132).',
             ('自授埃尔祖鲁姆（约1072年）起：萨尔图克，' if A3 else '自最早记载（1102年）起：') + '阿里与比特利斯之托甘·阿尔斯兰攻格鲁吉亚（1121年），加齐之盘形宣礼塔，至萨尔图克二世即位（1132年）止。'),
           P(1132, 1191, 'Saltuk II and Nasir al-Din Muhammad', '萨尔图克二世与纳赛尔丁·穆罕默德',
             'From Saltuk II\'s accession (1132): the wars with Georgia for Kars and Ani, his capture (1153/54), the siege of Erzurum (1184), until Nasir al-Din Muhammad\'s death (1191).',
             '自萨尔图克二世即位（1132年）起：与格鲁吉亚争卡尔斯与阿尼之战，其被擒（1153/54年），埃尔祖鲁姆之围（1184年），至纳赛尔丁·穆罕默德卒（1191年）止。'),
           P(1191, 1202, 'Mama Hatun and the end', '玛玛哈屯与终结',
             'From Mama Hatun\'s accession (c. 1191): her buildings at Tercan, her deposition (1200), until Süleymanshah II took Erzurum (1202).',
             '自玛玛哈屯即位（约1191年）起：其于泰尔詹之营建，其被废（1200年），至苏莱曼沙二世取埃尔祖鲁姆（1202年）止。')],
          'enwiki;' + TSAL, TAG[0] + 'S184 C151 (D3)')

# --- Mengujekids (S184 C153; D3, D4)
MS = 1072 if A3 else 1118
MN_EN = ('S184 C153. The Mengujek beylik of Erzincan and Kemah (with Divriği and Şebinkarahisar until 1142). ' + (
         'Starts c. 1072, when Mengüjek Gazi, one of Alp Arslan\'s beys, took Erzincan, Kemah and Kögonya after Manzikert (Rashid al-Din, after TDV); little is known of his rule, and '
         'his son Ishak, the first bey with a dated record, followed c. 1118 (S199 D3 a). ' if A3 else
         'Starts c. 1118, when Ishak, the first bey of the house with a dated record, succeeded Mengüjek Gazi (S199 D3 b). Traditional (nominal) start: 1072 (Mengüjek Gazi\'s '
         'conquests after Manzikert, Rashid al-Din). ')
         + 'On Ishak\'s death (1142) the beylik divided: the elder line kept Erzincan and Kemah, Ishak\'s son Süleyman took Divriği (TDV; ' + (
         'P' + '{DIV}' + ', S199 D4 a). ' if A4 else 'recorded i5_v3, S199 D4 b). ')
         + 'Fahreddin Behramshah (1162–1225), patron of Nizami\'s Makhzan al-asrar, married a daughter of Kilij Arslan II and served the Rum sultans in their wars (1202). Ends in '
         '1228, when Kayqubad I annexed Erzincan and Kemah from Ala al-Din Dawudshah II (TDV). ' + T_A[0] + '1118 (Ibn al-Athir; inscriptions of Erzincan and Kemah).')
MN_ZH = ('S184 C153。埃尔津詹与凯马赫之门居切克贝伊国（1142年前兼有迪夫里伊与谢宾卡拉希萨尔）。' + (
         '约以1072年为始：时阿尔普·阿尔斯兰麾下贝伊门居切克·加齐于曼齐刻尔特之战后取埃尔津詹、凯马赫与科贡亚（拉施特，据土耳其宗教基金会伊斯兰百科全书）；其治所知甚少，其子伊斯哈克为首位有纪年记载之贝伊，约1118年继之（S199 D3 a）。' if A3 else
         '约以1118年为始：时该家族首位有纪年记载之贝伊伊斯哈克继门居切克·加齐（S199 D3 b）。传统（名义）起始：1072年（门居切克·加齐于曼齐刻尔特之战后之征服，拉施特）。')
         + '伊斯哈克卒（1142年）后贝伊国分裂：长支保埃尔津詹与凯马赫，伊斯哈克之子苏莱曼取迪夫里伊（土耳其宗教基金会伊斯兰百科全书；' + (
         'P' + '{DIV}' + '，S199 D4 a）。' if A4 else '记为i5_v3，S199 D4 b）。')
         + '法赫尔丁·贝赫拉姆沙（1162—1225年）为内扎米《秘密宝库》之赞助者，娶基利杰·阿尔斯兰二世之女，为罗姆苏丹出征（1202年）。1228年凯库巴德一世自阿拉丁·达乌德沙二世手中吞并埃尔津詹与凯马赫而终（土耳其宗教基金会伊斯兰百科全书）。'
         + T_A[1] + '1118年（伊本·艾西尔；埃尔津詹与凯马赫之铭文）。')
MEN = add('men', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Mengujekids', 'name_zh': '门居切克王朝', 'enwiki': 'House of Mengüjek', 'wikidata': 'Q1920525',
                  'founder_en': 'Mengüjek Gazi' if A3 else 'Ishak', 'founder_zh': '门居切克·加齐' if A3 else '伊斯哈克'},
          [SP(MS, 1228, 'enwiki;' + TMEN, MN_EN, MN_ZH, cert='disputed' if A3 else 'probable', sp='circa', ep='exact')],
          [P(MS, 1142, 'Mengüjek Gazi and Ishak' if A3 else 'Ishak', '门居切克·加齐与伊斯哈克' if A3 else '伊斯哈克',
             ('From the conquests after Manzikert (c. 1072): Mengüjek Gazi, ' if A3 else 'From Ishak\'s accession (c. 1118): ') + 'Ishak\'s wars with the Danishmendids and his marriage alliance with the Rum sultans, until his death and the division of the beylik (1142).',
             ('自曼齐刻尔特之战后之征服（约1072年）起：门居切克·加齐，' if A3 else '自伊斯哈克即位（约1118年）起：') + '伊斯哈克与达尼什曼德家之战及与罗姆苏丹之联姻，至其卒与贝伊国分裂（1142年）止。'),
           P(1142, 1228, 'The Erzincan line', '埃尔津詹支',
             'From the division (1142): Dawudshah and Süleymanshah, Behramshah\'s long reign and court at Erzincan, the service of Rum, until Kayqubad I\'s annexation (1228).',
             '自分裂（1142年）起：达乌德沙与苏莱曼沙，贝赫拉姆沙之长期统治与埃尔津詹宫廷，为罗姆效力，至凯库巴德一世吞并（1228年）止。')],
          'enwiki;' + TMEN, TAG[0] + 'S184 C153 (D3)')
if A4:
    DV_EN = ('S199 D4 a (S184 C153). The Mengujek beylik of Divriği, the line of Ishak\'s son Süleyman. Starts in 1142, when the beylik divided on Ishak\'s death and Süleyman took '
             'Divriği with his own succession, revenue and troops (TDV). Seyfeddin Şahinşah first struck copper coins naming Kilij Arslan II as overlord (1171–72), then coins without '
             'him after 1192; Ahmedshah and Turan Melik built the Great Mosque and Hospital (1228–29). TDV calls it the oldest and longest-lived of the first Anatolian beyliks. Ends '
             'in 1277, when the Ilkhanid reprisal after Baybars\' campaign struck Divriği and Melik Salih\'s line ended (enwiki). ' + T_A[0] + '1171 (coins of Şahinşah; inscriptions).')
    DV_ZH = ('S199 D4 a（S184 C153）。伊斯哈克之子苏莱曼一系之迪夫里伊门居切克贝伊国。以1142年为始：时伊斯哈克卒，贝伊国分裂，苏莱曼取迪夫里伊，自有继承、税收与军队（土耳其宗教基金会伊斯兰百科全书）。塞夫丁·沙欣沙先铸奉基利杰·阿尔斯兰二世为宗主之铜币（1171—72年），'
             '1192年后则铸无其名之币；艾哈迈德沙与图兰·麦立克建大清真寺与医院（1228—29年）。土耳其宗教基金会伊斯兰百科全书称其为最早一批安纳托利亚贝伊国中最古老且存续最久者。1277年拜巴尔斯出征后伊利汗国之报复波及迪夫里伊、麦立克·萨利赫一系告终而终（英文维基）。'
             + T_A[1] + '1171年（沙欣沙之钱币；铭文）。')
    DIV = add('div', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Mengujekids', 'name_zh': '门居切克王朝', 'qualifier_en': 'Divriği', 'qualifier_zh': '迪夫里伊',
                      'enwiki': 'House of Mengüjek', 'founder_en': 'Süleyman', 'founder_zh': '苏莱曼'},
              [SP(1142, 1277, 'enwiki;' + TMEN, DV_EN, DV_ZH, sp='exact', ep='exact')],
              [P(1142, 1198, 'Süleyman and Şahinşah', '苏莱曼与沙欣沙',
                 'From the division (1142): Süleyman, Şahinşah\'s coins under Kilij Arslan II and after him, until Şahinşah\'s death (1198).',
                 '自分裂（1142年）起：苏莱曼，沙欣沙于基利杰·阿尔斯兰二世时及其后之钱币，至沙欣沙卒（1198年）止。'),
               P(1198, 1277, 'Süleyman II, Ahmedshah and Melik Salih', '苏莱曼二世、艾哈迈德沙与麦立克·萨利赫',
                 'From Süleyman II\'s accession (1198): the Great Mosque and Hospital (1228–29), Rum\'s and then the Mongols\' overlordship, until the Ilkhanid blow (1277).',
                 '自苏莱曼二世即位（1198年）起：大清真寺与医院（1228—29年），先后奉罗姆与蒙古为宗主，至伊利汗国之打击（1277年）止。')],
              'enwiki;' + TMEN, TAG[0] + 'S199 D4 a (Divriği)')
    d.set_span(MEN, 1, note_en=(TAG[0] + MN_EN).replace('{DIV}', DIV[1:]), note_zh=(TAG[1] + MN_ZH).replace('{DIV}', DIV[1:]), source='enwiki;' + TMEN)

# --- Shah-Armens (S184 C162)
SH_EN = ('S184 C162. The Shah-Armens (Ahlatshahs) of Ahlat on Lake Van, founded by Sökmen al-Qutbi, a Turkish mamluk of the Seljuk prince Qutb al-Din Isma\'il. Starts in 1100, when '
         'the people of Ahlat, weary of the Marwanids, surrendered the city to him (TDV after Abu\'l-Fida; Muhammad Tapar confirmed it as his iqta\' in 1110). Sökmen took Mayyafariqin '
         '(1109); his line, the "kings of Armenia", warred with Georgia and allied with the Saltukids and the Artuqids, reaching its height under Sökmen II (1128–1185). On his '
         'childless death his mamluks ruled one after another (from 1185: Begtimur, Aqsunqur, Qutlugh, Muhammad, Balaban), an internal takeover kept as a phase (v1.11). Ends in '
         '1207, when, after Tughril-Shah of Erzurum had killed Balaban, the people of Ahlat called in the Ayyubids. ' + T_A[0] + '1100 (Ibn al-Athir; Ibn al-Azraq).')
SH_ZH = ('S184 C162。凡湖畔阿赫拉特之沙阿尔门家（阿赫拉特沙家），由塞尔柱王子库特卜丁·伊斯玛仪之突厥马穆鲁克索克曼·库特比所建。以1100年为始：时厌马尔万家之阿赫拉特人以城降之（土耳其宗教基金会伊斯兰百科全书据阿布勒·菲达；穆罕默德·塔帕尔于1110年确认为其采邑）。'
         '索克曼取马亚法里金（1109年）；其一系号“亚美尼亚诸王”，与格鲁吉亚交战，与萨尔图克家及阿尔图格家结盟，索克曼二世时（1128—1185年）臻于极盛。其无嗣而卒，其马穆鲁克相继执政（1185年起：贝格提木尔、阿克孙古尔、库特卢格、穆罕默德、巴拉班），属内部夺权，记为阶段（v1.11）。'
         '1207年埃尔祖鲁姆之图格里勒沙杀巴拉班后，阿赫拉特人召阿尤布家而终。' + T_A[1] + '1100年（伊本·艾西尔；伊本·阿兹拉克）。')
SHA = add('sha', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Shah-Armens', 'name_zh': '沙阿尔门王朝', 'enwiki': 'Shah-Armens', 'wikidata': 'Q400360',
                  'founder_en': 'Sökmen al-Qutbi', 'founder_zh': '索克曼·库特比'},
          [SP(1100, 1207, 'enwiki;' + TAHL, SH_EN, SH_ZH, sp='exact', ep='exact')],
          [P(1100, 1185, 'The house of Sökmen', '索克曼家',
             'From the surrender of Ahlat (1100): Sökmen al-Qutbi, Ibrahim, Sökmen II\'s long reign and the wars with Georgia, until his childless death (1185).',
             '自阿赫拉特归降（1100年）起：索克曼·库特比，易卜拉欣，索克曼二世之长期统治与对格鲁吉亚之战，至其无嗣而卒（1185年）止。'),
           P(1185, 1207, 'The mamluk beys', '马穆鲁克诸贝伊',
             'From Sökmen II\'s death (1185): Begtimur, Aqsunqur and their successors, Saladin\'s siege (1185), until the Ayyubid takeover (1207).',
             '自索克曼二世卒（1185年）起：贝格提木尔、阿克孙古尔及其继者，萨拉丁之围（1185年），至阿尤布家接管（1207年）止。')],
          'enwiki;' + TAHL, TAG[0] + 'S184 C162')

# --- Philaretos Brachamios (S184 C152; D5)
if A5:
    PH_EN = ('S199 D5 a (S184 C152). The Armenian principality of Philaretos Brachamios in Cilicia, the Euphrates lands and northern Syria, centred on Marash. After Manzikert he held '
             'the Byzantine troops of the south-east and refused to recognise Michael VII; starts c. 1072, when on Romanos IV\'s death he set up his own rule and claimed the empire, '
             'with a core of 8,000 Normans. In 1078 he gave up the imperial claim for appointment by Botaneiates as doux of Antioch and domestikos of the East, an investiture that left '
             'him ruling in his own right: he appointed his own doukes (Theodore Chetames at Melitene) and had Basil Apokapes seize Edessa for him (Dumbarton Oaks seals: "effectively '
             'an independent warlord"). Suleiman of Rum took Antioch (December 1084). Ends in 1087, when Edessa fell to Malik-Shah\'s army and his principality broke up among Armenian '
             'lords (some sources date his death to 1086). ' + T_A[0] + '1072 (his seals; Michael Attaleiates; Matthew of Edessa).')
    PH_ZH = ('S199 D5 a（S184 C152）。菲拉雷托斯·布拉哈米奥斯于奇里乞亚、幼发拉底河诸地与北叙利亚之亚美尼亚公国，以马拉什为中心。曼齐刻尔特之战后其统东南之拜占庭军，不承认米海尔七世；约以1072年为始：时罗曼努斯四世卒，其自立并称帝，以八千诺曼人为核心。'
             '1078年其放弃帝号，换得博塔尼亚特斯任命为安条克都督与东方总司令，此为册封，其仍以己权统治：自委都督（梅利泰内之狄奥多尔·切塔梅斯），使巴西尔·阿波卡佩斯为其取埃德萨（敦巴顿橡树园印章：“实为独立军阀”）。罗姆之苏莱曼取安条克（1084年12月）。'
             '1087年埃德萨陷于马利克沙之军、其公国为亚美尼亚诸领主所分而终（或谓其卒于1086年）。' + T_A[1] + '1072年（其印章；米海尔·阿塔莱亚特斯；埃德萨的马太）。')
    PHI = add('phi', {'evidence_tier': 'A', 'present_day_codes': 'TUR;SYR', 'name_en': 'Principality of Philaretos', 'name_zh': '菲拉雷托斯公国', 'enwiki': 'Philaretos Brachamios',
                      'wikidata': 'Q737957', 'founder_en': 'Philaretos Brachamios', 'founder_zh': '菲拉雷托斯·布拉哈米奥斯'},
              [SP(1072, 1087, 'enwiki;' + DOAKS, PH_EN, PH_ZH)],
              [P(1072, 1078, 'Philaretos against Michael VII', '菲拉雷托斯拒米海尔七世',
                 'From Romanos IV\'s death (c. 1072): the claim to the empire, Marash, Melitene and Cilicia, Edessa seized for him (1077–78), until his appointment as doux (1078).',
                 '自罗曼努斯四世卒（约1072年）起：称帝，马拉什、梅利泰内与奇里乞亚，为其取得之埃德萨（1077—78年），至其受任都督（1078年）止。'),
               P(1078, 1087, 'Doux of Antioch', '安条克都督',
                 'From Botaneiates\' appointment (1078): Antioch and Edessa, his own doukes, the loss of Antioch to Suleiman (1084), until Edessa fell to the Seljuks (1087).',
                 '自博塔尼亚特斯之任命（1078年）起：安条克与埃德萨，自委之都督，安条克失于苏莱曼（1084年），至埃德萨陷于塞尔柱（1087年）止。')],
              'enwiki;' + DOAKS, TAG[0] + 'S199 D5 a (Philaretos)')

# --- Çaka of Smyrna (S184 C158; D6)
if A6:
    CK_EN = ('S199 D6 a (S184 C158). The Turkish emirate of Smyrna founded by Çaka (Tzachas), a raider taken captive under Botaneiates who rose in Byzantine service and fled when '
             'Alexios I came to power (1081). Starts c. 1081, when he took Smyrna (EI3: an Islamic polity founded in or just before 473-4/1081; TDV: the date is unknown); with a fleet '
             'built by Christian craftsmen he took Phocaea, Mytilene, Chios, Samos and Rhodes, beat a Byzantine fleet and styled himself emperor, seeking an alliance with the '
             'Pechenegs (1090/91). Dalassenos and John Doukas retook the islands (1091–1092); Kilij Arslan I, his son-in-law, had him killed at Abydos (1093), but a Tzachas, perhaps '
             'his son, still held Smyrna. Ends c. 1097, when John Doukas retook Smyrna. The account rests on the Alexiad alone. ' + T_A[0] + 'c. 1088 (Anna Komnene, Alexiad, a '
             'contemporary at court).')
    CK_ZH = ('S199 D6 a（S184 C158）。查卡（察哈斯）所建之士麦那突厥埃米尔国。其为博塔尼亚特斯时被俘之袭掠者，于拜占庭任职而显，阿历克塞一世即位（1081年）时出逃。约以1081年为始：时其取士麦那（伊斯兰百科全书第三版：约473—4年/1081年或稍前所建之伊斯兰政权；'
             '土耳其宗教基金会伊斯兰百科全书：年代不详）；其以基督徒工匠所造之船队取福西亚、米蒂利尼、希俄斯、萨摩斯与罗得，败拜占庭船队，自称皇帝，欲与佩切涅格人结盟（1090/91年）。达拉塞诺斯与约翰·杜卡斯收复诸岛（1091—1092年）；其婿基利杰·阿尔斯兰一世杀之于阿比多斯（1093年），'
             '然一察哈斯（或为其子）仍据士麦那。约1097年约翰·杜卡斯收复士麦那而终。其事仅见于《阿历克塞传》。' + T_A[1] + '约1088年（安娜·科穆宁《阿历克塞传》，宫廷同时代人）。')
    SMY = add('smy', {'evidence_tier': 'A', 'present_day_codes': 'TUR;GRC', 'name_en': 'Emirate of Smyrna', 'name_zh': '士麦那埃米尔国', 'qualifier_en': 'Çaka', 'qualifier_zh': '查卡',
                      'enwiki': 'Chaka Bey', 'wikidata': 'Q272334', 'founder_en': 'Çaka Bey', 'founder_zh': '查卡贝伊'},
              [SP(1081, 1097, 'enwiki;' + ECAK + ';' + TCAK, CK_EN, CK_ZH, cert='disputed')],
              [P(1081, 1097, 'Çaka and his son', '查卡及其子',
                 'The whole polity: from the taking of Smyrna (c. 1081): the fleet and the islands, the imperial claim, Mytilene lost (1092), Çaka\'s murder (1093), until Smyrna fell (c. 1097).',
                 '整个政权：自取士麦那（约1081年）起：船队与诸岛，称帝，米蒂利尼之失（1092年），查卡遇害（1093年），至士麦那陷落（约1097年）止。')],
              'enwiki;' + ECAK, TAG[0] + 'S199 D6 a (Smyrna)')

# ------------------------------------------------------------------ 1b. names
NAMES = [(SEL, 'historiographic', 'Great Seljuk Empire', '大塞尔柱帝国', '', '', 'Distinguishes the sultanate from the Seljuks of Rum and Kerman', '以别于罗姆与克尔曼塞尔柱'),
         (SEL, 'historiographic', 'Seljuk Sultanate of Iraq', '伊拉克塞尔柱苏丹国', '1118', '1194', 'The western sultanate of Mahmud II\'s line (S184 C168: part)', '马哈茂德二世一系之西部苏丹国（S184 C168：部分）'),
         (KER, 'alternative', 'Qavurtids', '卡乌尔特家', '', '', 'After the founder Qavurt', '依创立者卡乌尔特'),
         (DAN, 'alternative', 'Danishmendid Beylik', '达尼什曼德贝伊国', '', '', 'The Turkish name of the state', '该国之土耳其名'),
         (RUM, 'alternative', 'Anatolian Seljuk Sultanate', '安纳托利亚塞尔柱苏丹国', '', '', 'The Turkish name (Anadolu Selçuklu Devleti)', '土耳其名（Anadolu Selçuklu Devleti）'),
         (SAL, 'alternative', 'Beylik of Erzurum', '埃尔祖鲁姆贝伊国', '', '', 'After the seat', '依其驻地'),
         (MEN, 'alternative', 'Beylik of Erzincan', '埃尔津詹贝伊国', '', '', 'After the seat', '依其驻地'),
         (SHA, 'alternative', 'Ahlatshahs', '阿赫拉特沙家', '', '', 'After the seat', '依其驻地'),
         (SHA, 'historiographic', 'Sökmenids', '索克曼家', '', '', 'After the founder Sökmen al-Qutbi', '依创立者索克曼·库特比')]
if A2:
    NAMES.append((DAN, 'historiographic', 'Danishmendids of Sivas', '锡瓦斯达尼什曼德家', '1142', '1175', 'The senior line after the partition (S199 D2 a)', '分国后之长支（S199 D2 a）'))
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Seljuk Empire (P00471; S184 C168 part)
SE_EN = ('The Great Seljuk sultanate of the Qïnïq Oghuz house of Seljuk, with its capitals at Nishapur, Ray, Isfahan, Merv and Hamadan. Starts in 1037, when Tughril and Chaghri '
         'took Merv and Nishapur from the Ghaznavids (1037–1038) and Tughril was proclaimed there; Dandanaqan (1040) gave them Khorasan, and the caliph recognised their rule (1046). '
         'Tughril entered Baghdad (1055) and was named sultan; Alp Arslan won at Manzikert (1071); under Malik-Shah and Nizam al-Mulk the empire reached from Transoxiana to Syria and '
         'Anatolia, its princes holding appanages under the sultan (R4: the Seljuks of Kerman, Syria and Rum are separate polities from the years they acted on their own account). '
         'After the succession wars (1092–1105) Sanjar ruled Khorasan as supreme sultan (1118–1157) over Mahmud II\'s line in Iraq and western Iran (S184 C168: part of this polity); '
         'Qatwan (1141) lost the east, and Sanjar was the captive of the Ghuzz (1153–1156). From 1157 the sultanate of Iraq continued under the Eldiguzid atabegs. Ends in 1194, when '
         'the Khwarazmshah Tekish killed Toghrul III near Ray. ' + T_A[0] + '1037 (Bayhaqi, a Ghaznavid secretary).')
SE_ZH = ('乌古斯克尼克部塞尔柱家之大塞尔柱苏丹国，先后都内沙布尔、赖伊、伊斯法罕、梅尔夫与哈马丹。以1037年为始：时图格里勒与察格里自伽色尼家取梅尔夫与内沙布尔（1037—1038年），图格里勒于彼受拥立；丹丹坎之战（1040年）使其得呼罗珊，哈里发承认其统治（1046年）。'
         '图格里勒入巴格达（1055年）受封苏丹；阿尔普·阿尔斯兰胜于曼齐刻尔特（1071年）；马利克沙与尼扎姆·穆勒克时帝国自河中延至叙利亚与安纳托利亚，诸王子于苏丹下领封地（R4：克尔曼、叙利亚与罗姆塞尔柱自其自主行动之年起各为政权）。'
         '继位战争（1092—1105年）后桑贾尔以最高苏丹治呼罗珊（1118—1157年），统伊拉克与西伊朗之马哈茂德二世一系（S184 C168：本政权之一部）；卡特万之战（1141年）失东方，桑贾尔为古兹人所俘（1153—1156年）。1157年起伊拉克苏丹国于埃尔迪古兹家阿塔伯克下延续。'
         '1194年花剌子模沙塔卡什杀图格里勒三世于赖伊附近而终。' + T_A[1] + '1037年（伽色尼家书记拜哈基）。')
d.set_polity(SEL, enwiki='Seljuk Empire', wikidata='Q3708094', founder_en='Tughril', founder_zh='图格里勒', present_day_codes='IRN;IRQ;TKM;AZE;TUR;SYR;AFG;UZB', source=W)
SPN(SEL, 1, W, SE_EN, SE_ZH, start=1037, end=1194, start_precision='exact', end_precision='exact', certainty='probable')
rp(SEL, [P(1037, 1055, 'Tughril and Chaghri', '图格里勒与察格里',
           'From the taking of Merv and Nishapur (1037): Dandanaqan (1040), the conquest of Iran, Isfahan (1051), until Tughril entered Baghdad (1055).',
           '自取梅尔夫与内沙布尔（1037年）起：丹丹坎之战（1040年），征服伊朗，伊斯法罕（1051年），至图格里勒入巴格达（1055年）止。'),
         P(1055, 1072, 'Sultans at Baghdad: Tughril and Alp Arslan', '巴格达之苏丹：图格里勒与阿尔普·阿尔斯兰',
           'From the entry into Baghdad (1055): al-Basasiri\'s revolt, Alp Arslan and Nizam al-Mulk, Ani (1064), Manzikert (1071), until Alp Arslan\'s death (1072).',
           '自入巴格达（1055年）起：巴萨西里之叛，阿尔普·阿尔斯兰与尼扎姆·穆勒克，阿尼（1064年），曼齐刻尔特（1071年），至阿尔普·阿尔斯兰卒（1072年）止。'),
         P(1072, 1092, 'Malik-Shah', '马利克沙',
           'From Malik-Shah\'s accession (1072): Qavurt\'s revolt, the Nizamiyya madrasas and the Jalali calendar, Syria and Transoxiana, until his death (1092).',
           '自马利克沙即位（1072年）起：卡乌尔特之叛，尼扎米亚经学院与贾拉里历，叙利亚与河中，至其卒（1092年）止。'),
         P(1092, 1118, 'The succession wars', '继位战争',
           'From Malik-Shah\'s death (1092): Terken Khatun and Mahmud I, Barkiyaruq against Tutush and Muhammad Tapar, the Crusade, Muhammad\'s sole rule (1105), until his death (1118).',
           '自马利克沙卒（1092年）起：特尔肯哈屯与马哈茂德一世，巴尔基雅鲁克与突突什及穆罕默德·塔帕尔之争，十字军，穆罕默德独治（1105年），至其卒（1118年）止。'),
         P(1118, 1157, 'Sanjar\'s supremacy', '桑贾尔之最高统治',
           'From Muhammad\'s death (1118): Sanjar at Merv over the sultans of Iraq, the battle of Saveh (1119), Qatwan (1141), the Ghuzz captivity (1153–1156), until Sanjar\'s death (1157).',
           '自穆罕默德卒（1118年）起：桑贾尔据梅尔夫统伊拉克诸苏丹，萨韦之战（1119年），卡特万（1141年），为古兹人所俘（1153—1156年），至桑贾尔卒（1157年）止。'),
         P(1157, 1194, 'The sultanate of Iraq under the atabegs', '阿塔伯克下之伊拉克苏丹国',
           'From Sanjar\'s death (1157): the sultans at Hamadan under the Eldiguzid atabegs, Qizil Arslan\'s usurpation (1191), until Tekish killed Toghrul III (1194).',
           '自桑贾尔卒（1157年）起：埃尔迪古兹家阿塔伯克下哈马丹之苏丹，奇齐尔·阿尔斯兰篡位（1191年），至塔卡什杀图格里勒三世（1194年）止。')], src=W)

# Danishmendids (P00490; D2)
DE = 1175 if A2 else 1178
DA_EN = ('The Danishmendid beylik of central and north-eastern Anatolia, with its seats at Amasya, Niksar, Sivas and Kayseri. Starts c. 1071, when after Manzikert Danishmend Gazi, '
         'a Turkoman emir of obscure origin, took Sivas, Tokat and Niksar (Britannica: about 1071; enwiki: 1071/1075). His house captured Bohemond of Antioch (1100), destroyed the '
         'Crusade of 1101, took Malatya (1101–1102) and fought Byzantium and the Rum sultans; the caliph gave Emir Gazi the title of melik (1134). The genealogy of the first rulers is '
         'disputed: Britannica makes Danishmend himself the ruler who died in 1104. ' + (
         'On Melik Mehmed\'s death (1142) the lands were divided: the Sivas meliks, Yağıbasan and his successors, kept the title and the core, and continue this polity; Ayn al-Dawla\'s '
         'Malatya line is P' + '{MAL}' + ' and Dhu\'n-Nun held Kayseri as Mesud I\'s son-in-law (S199 D2 a). Ends in 1175, when after Nur al-Din\'s death Kilij Arslan II took Sivas, '
         'Tokat and Amasya and Dhu\'n-Nun was killed (Britannica). ' if A2 else
         'After Melik Mehmed\'s death (1142) Yağıbasan\'s line ruled Sivas and Ayn al-Dawla\'s line Malatya, counted here as one polity with co-monarchs (S199 D2 b); Kilij Arslan II took '
         'Sivas (1175). Ends in 1178, when he took Malatya (Britannica). ')
         + T_A[0] + 'c. 1097 (Gümüshtigin at Dorylaeum; the Gesta Francorum).')
DA_ZH = ('安纳托利亚中部与东北部之达尼什曼德贝伊国，先后驻阿马西亚、尼克萨尔、锡瓦斯与开塞利。约以1071年为始：时曼齐刻尔特之战后出身不明之突厥曼埃米尔达尼什曼德·加齐取锡瓦斯、托卡特与尼克萨尔（大英百科全书：约1071年；英文维基：1071/1075年）。'
         '其家族擒安条克之博希蒙德（1100年），歼1101年之十字军，取马拉蒂亚（1101—1102年），与拜占庭及罗姆苏丹交战；哈里发授埃米尔·加齐麦立克之号（1134年）。早期统治者之世系有争议：大英百科全书以达尼什曼德本人为卒于1104年之统治者。' + (
         '麦立克·穆罕默德卒（1142年）后其地被分：锡瓦斯诸麦立克（亚吉巴桑及其继者）保有称号与核心，延续本政权；艾因·道拉之马拉蒂亚一系为P' + '{MAL}' + '，祖努恩以马苏德一世之婿据开塞利（S199 D2 a）。'
         '1175年努尔丁卒后基利杰·阿尔斯兰二世取锡瓦斯、托卡特与阿马西亚、祖努恩被杀而终（大英百科全书）。' if A2 else
         '麦立克·穆罕默德卒（1142年）后亚吉巴桑一系治锡瓦斯，艾因·道拉一系治马拉蒂亚，此处计为共治之一政权（S199 D2 b）；基利杰·阿尔斯兰二世取锡瓦斯（1175年）。1178年其取马拉蒂亚而终（大英百科全书）。')
         + T_A[1] + '约1097年（居米什提金于多里来翁；《法兰克人事迹》）。')
d.set_polity(DAN, enwiki='Danishmendids', wikidata='Q846670', founder_en='Danishmend Gazi', founder_zh='达尼什曼德·加齐', present_day_codes='TUR', source='enwiki;' + BDAN)
SPN(DAN, 1, 'enwiki;' + BDAN, DA_EN.replace('{MAL}', (MAL or '')[1:]), DA_ZH.replace('{MAL}', (MAL or '')[1:]), start=1071, end=DE, start_precision='circa', end_precision='exact', certainty='probable')
rp(DAN, [P(1071, 1104, 'Danishmend Gazi and Gümüshtigin', '达尼什曼德·加齐与居米什提金',
           'From the conquests after Manzikert (c. 1071): Sivas, Tokat and Niksar, the First Crusade, Bohemond\'s capture (1100), the Crusade of 1101, Malatya, until 1104.',
           '自曼齐刻尔特之战后之征服（约1071年）起：锡瓦斯、托卡特与尼克萨尔，第一次十字军，擒博希蒙德（1100年），1101年之十字军，马拉蒂亚，至1104年止。'),
         P(1104, 1142, 'Emir Gazi and Melik Mehmed', '埃米尔·加齐与麦立克·穆罕默德',
           'From Gümüshtigin\'s death (1104): Emir Gazi\'s wars, Mesud I\'s accession at Konya (1116), Bohemond II killed (1130), the melik title (1134), until Mehmed\'s death (1142).',
           '自居米什提金卒（1104年）起：埃米尔·加齐之战，马苏德一世于科尼亚即位（1116年），博希蒙德二世被杀（1130年），麦立克之号（1134年），至穆罕默德卒（1142年）止。'),
         P(1142, DE, 'The Sivas meliks' if A2 else 'The divided beylik', '锡瓦斯诸麦立克' if A2 else '分裂之贝伊国',
           'From the partition (1142): Yağıbasan against Mesud I and Kilij Arslan II, Byzantine support, Nur al-Din\'s protection, ' + (
           'until Kilij Arslan II took Sivas (1175).' if A2 else 'the Malatya line, until Kilij Arslan II took Sivas (1175) and Malatya (1178).'),
           '自分国（1142年）起：亚吉巴桑与马苏德一世及基利杰·阿尔斯兰二世之争，拜占庭之支持，努尔丁之庇护，' + ('至基利杰·阿尔斯兰二世取锡瓦斯（1175年）止。' if A2 else '马拉蒂亚一系，至基利杰·阿尔斯兰二世取锡瓦斯（1175年）与马拉蒂亚（1178年）止。'))],
   src='enwiki;' + BDAN)

# Sultanate of Rum (P00493)
RU_EN = ('The Seljuk sultanate of Rum in Anatolia, of the line of Qutalmish, with its capital at Nicaea and from 1097 at Konya. Suleiman ibn Qutalmish led the Turkmen of western '
         'Anatolia from c. 1075 (al-Azimi dates his taking of Nicaea to 1075; others 1078–1081). Starts in 1077, when Malik-Shah recognised him as ruler of Rum; he struck no coins of '
         'his own, but made war and treaties on his own account (Botaneiates, Antioch 1084), and was killed at Ain Salm (1086). His kinsman Abu\'l-Qasim held Nicaea until Kilij Arslan '
         'I, released from Isfahan, returned (1092); the throne was vacant again while Malik Shah was a captive (1107–1110). The First Crusade took Nicaea (1097) and the court moved to '
         'Konya; Kilij Arslan II beat Manuel I at Myriokephalon (1176) and annexed the Danishmend lands; Kaykhusraw I, Kaykaus I and Kayqubad I took Antalya, Sinop and Alanya and '
         'built the caravanserai network. After Köse Dağ (1243) the sultans were Mongol vassals with their own administration under the Pervane Mu\'in al-Din Suleyman. Ends in 1277, '
         'when after Baybars\' invasion Abaqa had the Pervane executed and the Ilkhans took over the administration (S30). Nominal end: 1308 (Mesud II, the last sultan, under the '
         'Ilkhans). ' + T_A[0] + '1077 (Byzantine and Arabic chroniclers: Attaleiates, al-Azimi).')
RU_ZH = ('古特卢米什一系之安纳托利亚罗姆塞尔柱苏丹国，都尼西亚，1097年起都科尼亚。苏莱曼·本·古特卢米什约1075年起统安纳托利亚西部之土库曼人（阿齐米以其取尼西亚在1075年；他说作1078—1081年）。以1077年为始：时马利克沙承认其为罗姆之主；其未以己名铸币，'
         '然自主征战与缔约（博塔尼亚特斯，1084年之安条克），战死于艾因萨勒姆（1086年）。其族人阿布勒·卡西姆据尼西亚，至基利杰·阿尔斯兰一世自伊斯法罕获释返国（1092年）；马利克沙被俘时（1107—1110年）王位再虚。第一次十字军取尼西亚（1097年），宫廷迁科尼亚；'
         '基利杰·阿尔斯兰二世于密列奥塞法隆败曼努埃尔一世（1176年）并吞达尼什曼德之地；凯霍斯劳一世、凯卡乌斯一世与凯库巴德一世取安塔利亚、锡诺普与阿拉尼亚，建驿站网络。克塞山之战（1243年）后诸苏丹为蒙古附庸，于帕尔瓦内穆因丁·苏莱曼下保有自身行政。'
         '1277年拜巴尔斯入侵后阿八哈处死帕尔瓦内、伊利汗国接管行政而终（S30）。名义终止：1308年（末代苏丹马苏德二世，伊利汗国下）。' + T_A[1] + '1077年（拜占庭与阿拉伯编年史家：阿塔莱亚特斯、阿齐米）。')
d.set_polity(RUM, enwiki='Sultanate of Rum', wikidata='Q975405', founder_en='Suleiman ibn Qutalmish', founder_zh='苏莱曼·本·古特卢米什', present_day_codes='TUR', source=W)
SPN(RUM, 1, W, RU_EN, RU_ZH, start=1077, end=1277, start_precision='circa', end_precision='exact', certainty='probable')
rp(RUM, [P(1077, 1097, 'Suleiman and Nicaea', '苏莱曼与尼西亚',
           'From Malik-Shah\'s recognition (1077): Nicaea, Antioch (1084), Ain Salm (1086), Abu\'l-Qasim, Kilij Arslan I\'s return (1092), until the Crusaders took Nicaea (1097).',
           '自马利克沙之承认（1077年）起：尼西亚，安条克（1084年），艾因萨勒姆（1086年），阿布勒·卡西姆，基利杰·阿尔斯兰一世返国（1092年），至十字军取尼西亚（1097年）止。'),
         P(1097, 1156, 'The sultans at Konya', '科尼亚之苏丹',
           'From the loss of Nicaea (1097): Dorylaeum, the Crusade of 1101, Kilij Arslan I\'s death on the Khabur (1107), Malik Shah, Mesud I and the Second Crusade, until Mesud\'s death (1156).',
           '自失尼西亚（1097年）起：多里来翁，1101年之十字军，基利杰·阿尔斯兰一世卒于哈布尔河（1107年），马利克沙，马苏德一世与第二次十字军，至马苏德卒（1156年）止。'),
         P(1156, 1220, 'Kilij Arslan II and his sons', '基利杰·阿尔斯兰二世及其诸子',
           'From Kilij Arslan II\'s accession (1156): Myriokephalon (1176), the Danishmend lands, the division among his sons, Antalya (1207) and Sinop (1214), until Kaykaus I\'s death (1220).',
           '自基利杰·阿尔斯兰二世即位（1156年）起：密列奥塞法隆（1176年），达尼什曼德之地，诸子分国，安塔利亚（1207年）与锡诺普（1214年），至凯卡乌斯一世卒（1220年）止。'),
         P(1220, 1243, 'Kayqubad I and Kaykhusraw II', '凯库巴德一世与凯霍斯劳二世',
           'From Kayqubad I\'s accession (1220): Alanya, the caravanserais, Sudak, Erzincan (1228) and Erzurum (1230), the Babai revolt (1240), until Köse Dağ (1243).',
           '自凯库巴德一世即位（1220年）起：阿拉尼亚，驿站，苏达克，埃尔津詹（1228年）与埃尔祖鲁姆（1230年），巴拜起义（1240年），至克塞山之战（1243年）止。'),
         P(1243, 1277, 'Mongol vassals under the Pervane', '帕尔瓦内下之蒙古附庸',
           'From Köse Dağ (1243): tribute to the Mongols, the joint sultans, the Pervane\'s government, Rumi at Konya, Baybars at Elbistan, until the Pervane\'s execution (1277).',
           '自克塞山之战（1243年）起：向蒙古纳贡，共治诸苏丹，帕尔瓦内之政府，鲁米于科尼亚，拜巴尔斯于埃尔比斯坦，至帕尔瓦内被处死（1277年）止。')], src=W)

# County of Edessa (P00499)
ED_EN = ('The Crusader county of Edessa in Upper Mesopotamia, with its seat at Edessa and from 1144 at Turbessel. Starts in 1098, when Baldwin of Boulogne, adopted by the Armenian '
         'lord Thoros, succeeded him on his removal (March 1098) and took the title of count. Baldwin of Bourcq (1100–1118) and Joscelin of Courtenay ruled it; Baldwin and Joscelin were '
         'captured at Harran (1104), Tancred acting as regent (1104–1108), and again by Balak (1122–1123). Zangi took Edessa (24 December 1144); Joscelin II held the lands west of '
         'the Euphrates from Turbessel. Ends in 1150, when Nur al-Din captured Joscelin II and his wife Beatrice sold the remnant to Manuel I, whose garrisons the Zengids and the Rum '
         'sultan overran within a year. ' + T_A[0] + '1098 (Fulcher of Chartres, Baldwin\'s chaplain at Edessa).')
ED_ZH = ('上美索不达米亚之十字军埃德萨伯国，驻埃德萨，1144年起驻图尔贝塞尔。以1098年为始：时布洛涅的鲍德温为亚美尼亚领主托罗斯收养，于后者被除（1098年3月）时继之，取伯爵之号。布尔克的鲍德温（1100—1118年）与考特尼的乔斯林相继统治；鲍德温与乔斯林于哈兰被擒（1104年），'
         '坦克雷德摄政（1104—1108年），又为巴拉克所擒（1122—1123年）。赞吉取埃德萨（1144年12月24日）；乔斯林二世据图尔贝塞尔保幼发拉底河以西之地。1150年努尔丁擒乔斯林二世、其妻贝阿特丽斯以余地售予曼努埃尔一世而终，赞吉家与罗姆苏丹一年内即克其守军。'
         + T_A[1] + '1098年（鲍德温于埃德萨之随军司铎沙特尔的富尔彻）。')
d.set_polity(EDE, enwiki='County of Edessa', wikidata='Q232806', founder_en='Baldwin of Boulogne', founder_zh='布洛涅的鲍德温', present_day_codes='TUR;SYR', source=W)
SPN(EDE, 1, W, ED_EN, ED_ZH, start=1098, end=1150, start_precision='exact', end_precision='exact', certainty='probable')
rp(EDE, [P(1098, 1118, 'Baldwin I and Baldwin II', '鲍德温一世与鲍德温二世',
           'From Baldwin of Boulogne\'s succession (1098): Baldwin of Bourcq, Harran and the captivity (1104–1108), the war with Tancred, until Baldwin II became king of Jerusalem (1118).',
           '自布洛涅的鲍德温继位（1098年）起：布尔克的鲍德温，哈兰与被俘（1104—1108年），与坦克雷德之战，至鲍德温二世为耶路撒冷国王（1118年）止。'),
         P(1118, 1144, 'The Courtenay counts', '考特尼家诸伯爵',
           'From Joscelin I\'s succession (1118): Balak\'s captivity (1122–1123), Joscelin II and the Artuqid alliance, until Zangi took Edessa (1144).',
           '自乔斯林一世继位（1118年）起：为巴拉克所俘（1122—1123年），乔斯林二世与阿尔图格家之盟，至赞吉取埃德萨（1144年）止。'),
         P(1144, 1150, 'Turbessel', '图尔贝塞尔',
           'From the fall of Edessa (1144): the lands west of the Euphrates, the brief recovery of the city (1146), until Joscelin II\'s capture and the sale to Manuel I (1150).',
           '自埃德萨陷落（1144年）起：幼发拉底河以西之地，短暂收复其城（1146年），至乔斯林二世被擒与售予曼努埃尔一世（1150年）止。')], src=W)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.sultan', role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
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
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); DROP.add(rid)
SU, ML, MLK, EM, BEY, CNT, ATB, RG = 'title.sultan', 'title.malik', 'title.melik', 'title.emir', 'title.bey', 'title.count_bojue', 'title.atabeg', 'title.regent_shezheng'

# --- Great Seljuks (enwiki "List of sultans of the Seljuk Empire")
LS = ('enwiki "List of sultans of the Seljuk Empire"', '英文维基“塞尔柱帝国苏丹列表”')
for rid, en, zh, s, e, sp, ep, alt, altz, xe, xz in [
        ('R007897', 'Toghrul I', '图格里勒一世', 1037, 1063, 'exact', 'exact', 'Rukn al-Din Abu Talib Muhammad Tughril', '鲁克努丁·阿布·塔利卜·穆罕默德·图格里勒',
         'proclaimed at Nishapur; sultan at Baghdad from 1055; died 4 October 1063', '于内沙布尔受拥立；1055年起为巴格达之苏丹；1063年10月4日卒'),
        ('R007898', 'Alp Arslan', '阿尔普·阿尔斯兰', 1063, 1072, 'exact', 'exact', 'Muhammad ibn Dawud Chaghri', '穆罕默德·本·达乌德·察格里',
         'nephew of Toghrul; won at Manzikert (1071); assassinated (15 December 1072)', '图格里勒之侄；胜于曼齐刻尔特（1071年）；遇刺（1072年12月15日）'),
        ('R007899', 'Malik-Shah I', '马利克沙一世', 1072, 1092, 'exact', 'exact', 'Jalal al-Dawla Hasan', '贾拉勒·道拉·哈桑', 'son of Alp Arslan; died 19 November 1092', '阿尔普·阿尔斯兰之子；1092年11月19日卒'),
        ('R007900', 'Mahmud I', '马哈茂德一世', 1092, 1094, 'exact', 'exact', '', '', 'infant son of Malik-Shah; his mother Terken Khatun ruled as regent', '马利克沙之幼子；其母特尔肯哈屯摄政'),
        ('R007901', 'Barkiyaruq', '巴尔基雅鲁克', 1094, 1105, 'exact', 'exact', '', '', 'fought Tutush and his brother Muhammad Tapar; died 1105', '与突突什及其弟穆罕默德·塔帕尔交战；1105年卒'),
        ('R007902', 'Malik-Shah II', '马利克沙二世', 1105, 1105, 'exact', 'exact', '', '', 'infant son of Barkiyaruq (22 December 1104 – 13 February 1105); deposed by Muhammad Tapar', '巴尔基雅鲁克之幼子（1104年12月22日至1105年2月13日）；为穆罕默德·塔帕尔所废'),
        ('R007903', 'Muhammad I Tapar', '穆罕默德一世·塔帕尔', 1105, 1118, 'exact', 'exact', '', '', 'sole sultan from 1105; died 18 April 1118', '1105年起独为苏丹；1118年4月18日卒'),
        ('R007905', 'Ahmad Sanjar', '艾哈迈德·桑贾尔', 1118, 1157, 'exact', 'exact', 'Mu\'izz al-Din Sanjar', '穆伊兹丁·桑贾尔',
         'ruler of Khorasan from 1097; senior sultan over the sultans of Iraq; captive of the Ghuzz 1153–1156; died 8 May 1157', '1097年起治呼罗珊；为伊拉克诸苏丹之上之最高苏丹；1153—1156年为古兹人所俘；1157年5月8日卒'),
        ('R007904', 'Mahmud II', '马哈茂德二世', 1118, 1131, 'exact', 'exact', '', '', 'son of Muhammad I; sultan of Iraq and western Iran under Sanjar', '穆罕默德一世之子；桑贾尔下之伊拉克与西伊朗苏丹'),
        ('R007906', 'Dawud', '达乌德', 1131, 1132, 'exact', 'exact', '', '', 'son of Mahmud II; overthrown by Toghrul II', '马哈茂德二世之子；为图格里勒二世所推翻'),
        ('R007907', 'Toghrul II', '图格里勒二世', 1132, 1134, 'exact', 'exact', '', '', 'son of Muhammad I, backed by Sanjar; died 24 October 1134', '穆罕默德一世之子，得桑贾尔支持；1134年10月24日卒'),
        ('R007908', 'Mas\'ud', '马苏德', 1134, 1152, 'exact', 'exact', '', '', 'son of Muhammad I; captured the caliph al-Mustarshid (1135); died 10 October 1152', '穆罕默德一世之子；擒哈里发穆斯塔尔希德（1135年）；1152年10月10日卒'),
        ('R007909', 'Malik-Shah III', '马利克沙三世', 1152, 1153, 'exact', 'exact', '', '', 'son of Mahmud II; deposed by his brother', '马哈茂德二世之子；为其弟所废'),
        ('R007910', 'Muhammad II', '穆罕默德二世', 1153, 1159, 'exact', 'exact', '', '', 'son of Mahmud II; died 1159/60', '马哈茂德二世之子；1159/60年卒'),
        ('R007911', 'Suleiman-Shah', '苏莱曼沙', 1159, 1160, 'exact', 'exact', '', '', 'son of Muhammad I; installed with Qutb al-Din Mawdud\'s support; murdered at Hamadan (1161)', '穆罕默德一世之子；得库特卜丁·毛杜德之助而立；被杀于哈马丹（1161年）'),
        ('R007912', 'Arslan-Shah', '阿尔斯兰沙', 1160, 1176, 'exact', 'exact', '', '', 'son of Toghrul II; installed by the atabeg Eldiguz, who held real power', '图格里勒二世之子；为阿塔伯克埃尔迪古兹所立，实权在后者'),
        ('R007913', 'Toghrul III', '图格里勒三世', 1176, 1191, 'exact', 'exact', '', '', 'first reign; deposed by Qizil Arslan (1191)', '第一次在位；为奇齐尔·阿尔斯兰所废（1191年）'),
        ('R007914', 'Qizil Arslan', '奇齐尔·阿尔斯兰', 1191, 1191, 'exact', 'exact', 'Muzaffar al-Din Uthman', '穆扎法尔丁·奥斯曼', 'Eldiguzid atabeg who usurped the title; died September 1191', '篡称苏丹之埃尔迪古兹家阿塔伯克；1191年9月卒'),
        ('R007915', 'Toghrul III', '图格里勒三世', 1192, 1194, 'exact', 'exact', '', '', 'second reign; killed near Ray fighting the Khwarazmshah Tekish (19 March 1194)', '第二次在位；于赖伊附近与花剌子模沙塔卡什交战被杀（1194年3月19日）')]:
    R(SEL, rid, en, zh, s, e, SU, sp=sp, ep=ep, lst=LS, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz)
R(SEL, None, 'Chaghri Beg', '察格里伯克', 1037, 1060, ML, sp='exact', ep='circa', lst=('enwiki "Seljuk Empire", "Chaghri Beg"', '英文维基“塞尔柱帝国”“察格里伯克”'), alt_en='Dawud ibn Mika\'il', alt_zh='达乌德·本·米卡伊勒',
  x_en='co-ruler with his brother Toghrul, holding Khorasan from Merv; died 1060', x_zh='与其弟图格里勒共治，据梅尔夫治呼罗珊；1060年卒')
R(SEL, None, 'Terken Khatun', '特尔肯哈屯', 1092, 1094, RG, role='regent', lst=LS, x_en='mother of Mahmud I, regent for him', x_zh='马哈茂德一世之母，为其摄政')
for en, zh, s, e, xe, xz in (('Eldiguz', '埃尔迪古兹', 1160, 1175, 'Shams al-Din, atabeg of Arslan-Shah, the real power at Hamadan', '沙姆斯丁，阿尔斯兰沙之阿塔伯克，哈马丹之实权者'),
                             ('Muhammad Jahan Pahlavan', '穆罕默德·贾汉·帕赫拉万', 1175, 1186, 'son of Eldiguz, atabeg of Toghrul III', '埃尔迪古兹之子，图格里勒三世之阿塔伯克'),
                             ('Qizil Arslan', '奇齐尔·阿尔斯兰', 1186, 1191, 'brother of Jahan Pahlavan, atabeg until he took the title', '贾汉·帕赫拉万之弟，称苏丹前为阿塔伯克')):
    R(SEL, None, en, zh, s, e, ATB, role='effective_ruler', sp='circa', ep='circa', lst=LS, x_en=xe, x_zh=xz)

# --- Seljuks of Kerman (enwiki "Kerman Seljuk Sultanate", ruler table)
LK = ('enwiki "Kerman Seljuk Sultanate"', '英文维基“克尔曼塞尔柱苏丹国”')
R(KER, None, 'Qavurt', '卡乌尔特', KS, 1073, ML, sp='exact' if A1 else 'circa', lst=LK, alt_en='Imad al-Din Kara Arslan Ahmad', alt_zh='伊马德丁·卡拉·阿尔斯兰·艾哈迈德', src='enwiki;' + TKIR,
  x_en=('in Kerman from c. 1041; ' if A1 else '') + 'took Bardasir (1048); rebelled against Alp Arslan (1067) and Malik-Shah; executed after Kerj Abu Dulaf (1073)',
  x_zh=('约1041年起在克尔曼；' if A1 else '') + '取巴尔达西尔（1048年）；叛阿尔普·阿尔斯兰（1067年）与马利克沙；卡拉吉·阿布·杜拉夫之战后被处死（1073年）')
for en, zh, s, e, sp, ep, cert, xe, xz in [
        ('Kerman-Shah', '克尔曼沙', 1073, 1074, 'exact', 'exact', 'probable', 'son of Qavurt; regent when his father left for battle', '卡乌尔特之子；其父出征时摄政'),
        ('Husayn', '侯赛因', 1074, 1074, 'circa', 'circa', 'disputed', 'son of Kerman-Shah (the table also gives him as a son of Qavurt); a few months', '克尔曼沙之子（列表亦作卡乌尔特之子）；在位数月'),
        ('Sultan-Shah', '苏尔坦沙', 1074, 1085, 'exact', 'exact', 'probable', 'son of Qavurt; submitted to Malik-Shah after a punitive expedition', '卡乌尔特之子；惩罚性远征后向马利克沙称臣'),
        ('Turan-Shah I', '图兰沙一世', 1085, 1096, 'exact', 'exact', 'probable', 'son of Qavurt; retook Fars', '卡乌尔特之子；复取法尔斯'),
        ('Iran-Shah', '伊朗沙', 1096, 1101, 'exact', 'exact', 'probable', 'son of Turan-Shah I; killed for his Ismaili leanings', '图兰沙一世之子；因倾向伊斯玛仪派被杀'),
        ('Arslan-Shah I', '阿尔斯兰沙一世', 1101, 1142, 'exact', 'exact', 'probable', 'son of Kerman-Shah; acceded 16 November 1101; dethroned by his son', '克尔曼沙之子；1101年11月16日即位；为其子所废'),
        ('Muhammad-Shah I', '穆罕默德沙一世', 1142, 1156, 'exact', 'exact', 'probable', 'built libraries at Kerman; died 27 June 1156', '于克尔曼建图书馆；1156年6月27日卒'),
        ('Tughril-Shah', '图格里勒沙', 1156, 1170, 'exact', 'exact', 'probable', 'son of Muhammad-Shah I; died March 1170', '穆罕默德沙一世之子；1170年3月卒'),
        ('Bahram-Shah', '巴赫拉姆沙', 1170, 1175, 'exact', 'exact', 'probable', 'son of Tughril-Shah; three intermittent reigns against Arslan-Shah II; died March 1175', '图格里勒沙之子；与阿尔斯兰沙二世相争，三度断续在位；1175年3月卒'),
        ('Arslan-Shah II', '阿尔斯兰沙二世', 1170, 1177, 'circa', 'exact', 'probable', 'son of Tughril-Shah; three intermittent reigns; killed fighting Turan-Shah II (3 March 1177)', '图格里勒沙之子；三度断续在位；与图兰沙二世交战被杀（1177年3月3日）'),
        ('Turan-Shah II', '图兰沙二世', 1177, 1183, 'exact', 'exact', 'probable', 'son of Tughril-Shah, backed by the Salghurids; assassinated (June 1183)', '图格里勒沙之子，得萨尔古尔家支持；遇刺（1183年6月）'),
        ('Muhammad-Shah II', '穆罕默德沙二世', 1183, 1186, 'exact', 'circa', 'probable', 'son of Bahram-Shah; moved to Bam; left Kerman to Malik Dinar (the table gives September 1187)', '巴赫拉姆沙之子；迁巴姆；弃克尔曼于马利克·迪纳尔（列表作1187年9月）')]:
    R(KER, None, en, zh, s, e, ML, sp=sp, ep=ep, cert=cert, lst=LK, x_en=xe, x_zh=xz)

# --- Danishmendids (enwiki "Danishmendids", ruler table; Britannica)
LD = ('enwiki "Danishmendids"', '英文维基“达尼什曼德王朝”')
R(DAN, 'R008139', 'Danishmend Gazi', '达尼什曼德·加齐', 1071, 1084, EM, sp='circa', ep='exact', cert='disputed', lst=LD, alt_en='Danishmend Taylu', alt_zh='达尼什曼德·泰卢', src='enwiki;' + BDAN,
  x_en='the table has 1075–1084; Britannica makes Danishmend the ruler who took Malatya (1102) and died in 1104', x_zh='列表作1075—1084年；大英百科全书以达尼什曼德为取马拉蒂亚（1102年）、卒于1104年之统治者')
R(DAN, 'R008140', 'Gazi Gümüshtigin', '加齐·居米什提金', 1084, 1104, EM, cert='disputed', lst=LD, src='enwiki;' + BDAN,
  x_en='"the great amir" on his Greek coins; captured Bohemond (1100) and Melitene (1101); died 1104', x_zh='其希腊文钱币称“大埃米尔”；擒博希蒙德（1100年），取梅利泰内（1101年）；1104年卒')
R(DAN, 'R008141', 'Emir Gazi', '埃米尔·加齐', 1104, 1134, MLK, lst=LD, x_en='recognised as melik by the caliph al-Mustarshid shortly before his death (1134)', x_zh='卒前不久受哈里发穆斯塔尔希德承认为麦立克（1134年）')
R(DAN, 'R008142', 'Melik Mehmed Gazi', '麦立克·穆罕默德·加齐', 1134, 1142, MLK, lst=LD, x_en='builder of Turkish Kayseri', x_zh='突厥开塞利之营建者')
R(DAN, 'R008143', 'Melik Zünnun', '麦立克·祖努恩', 1142, 1143, MLK, lst=LD, alt_en='Dhu\'n-Nun', alt_zh='祖努恩', src='enwiki;' + TZUN, x_en='son of Mehmed; driven out by Yağıbasan, then held Kayseri under Mesud I', x_zh='穆罕默德之子；为亚吉巴桑所逐，后于马苏德一世下据开塞利')
R(DAN, 'R008144', 'Yağıbasan', '亚吉巴桑', 1143, 1164, MLK, lst=LD, x_en='son of Emir Gazi; ruled from Sivas with the melik title', x_zh='埃米尔·加齐之子；以麦立克之号治锡瓦斯')
for en, zh, s, e, xe, xz in (('Melik Mücahid Gazi', '麦立克·穆贾希德·加齐', 1164, 1166, '', ''), ('Melik İbrahim', '麦立克·易卜拉欣', 1166, 1166, '', ''),
                             ('Melik İsmail', '麦立克·伊斯玛仪', 1166, 1172, 'killed in a palace revolt', '死于宫廷之变')):
    R(DAN, None, en, zh, s, e, MLK, lst=LD, x_en=xe, x_zh=xz)
R(DAN, 'R008145', 'Melik Zünnun', '麦立克·祖努恩', 1172, 1175, MLK, ep='exact', lst=LD, alt_en='Dhu\'n-Nun', alt_zh='祖努恩', src='enwiki;' + BDAN + ';' + TZUN,
  x_en='second rule, at Sivas; killed when Kilij Arslan II took Sivas (1175; the table gives 1174)', x_zh='第二次在位，据锡瓦斯；基利杰·阿尔斯兰二世取锡瓦斯时被杀（1175年；列表作1174年）')
MLP = MAL if A2 else DAN
if A2:
    d.move_rulers(['R008146'], MAL, reason='the Malatya line after the partition of 1142 (S199 D2 a)', source='enwiki;' + BDAN)
for en, zh, s, e, xe, xz in (('Ayn al-Dawla', '艾因·道拉', 1142, 1152, 'son of Emir Gazi; took Malatya with Mehmed\'s son Yunus (TDV)', '埃米尔·加齐之子；与穆罕默德之子尤努斯取马拉蒂亚（土耳其宗教基金会伊斯兰百科全书）'),
                             ('Zülkarneyn', '祖勒卡尔奈因', 1152, 1162, '', ''),
                             ('Nasreddin Muhammed', '纳斯尔丁·穆罕默德', 1162, 1170, 'first reign', '第一次在位'),
                             ('Fahreddin', '法赫尔丁', 1170, 1172, 'died in a riding accident', '死于坠马'),
                             ('Efridun', '埃夫里敦', 1172, 1175, 'brother of Fahreddin', '法赫尔丁之弟')):
    R(MLP, None, en, zh, s, e, EM, lst=LD, src='enwiki;' + BDAN, x_en=xe + ('' if A2 else ('; ' if xe else '') + 'Malatya line'), x_zh=xz + ('' if A2 else ('；' if xz else '') + '马拉蒂亚支'))
R(MLP, 'R008146', 'Nasreddin Muhammed', '纳斯尔丁·穆罕默德', 1175, 1178, EM, lst=LD, src='enwiki;' + BDAN,
  x_en='second reign, as a Seljuk vassal; Malatya taken by Kilij Arslan II (1178)' + ('' if A2 else '; Malatya line'), x_zh='第二次在位，为塞尔柱附庸；马拉蒂亚为基利杰·阿尔斯兰二世所取（1178年）' + ('' if A2 else '；马拉蒂亚支'))

# --- Sultanate of Rum (enwiki "Sultanate of Rum" ruler table and the rulers' articles)
LR = ('enwiki "Sultanate of Rum"', '英文维基“罗姆苏丹国”')
for rid, en, zh, s, e, sp, ep, xe, xz in [
        ('R008160', 'Suleiman I', '苏莱曼一世', 1077, 1086, 'circa', 'exact', 'Suleiman ibn Qutalmish; de facto leader of the Turkmen at Nicaea from 1075 (al-Azimi); killed at Ain Salm (1086)', '苏莱曼·本·古特卢米什；1075年起实为尼西亚土库曼人之首领（阿齐米）；战死于艾因萨勒姆（1086年）'),
        ('R008161', 'Kilij Arslan I', '基利杰·阿尔斯兰一世', 1092, 1107, 'exact', 'exact', 'released from Isfahan on Malik-Shah\'s death; drowned in the Khabur (1107)', '马利克沙卒后自伊斯法罕获释；溺死于哈布尔河（1107年）'),
        ('R008162', 'Malik Shah', '马利克沙', 1110, 1116, 'exact', 'exact', 'Şahinşah; a prisoner at Isfahan 1107–1110 while the throne was vacant; deposed and strangled (1116)', '沙欣沙；1107—1110年囚于伊斯法罕，王位虚悬；被废而缢死（1116年）'),
        ('R008163', 'Mesud I', '马苏德一世', 1116, 1156, 'exact', 'exact', 'raised by his father-in-law Emir Gazi', '为其岳父埃米尔·加齐所立'),
        ('R008164', 'Kilij Arslan II', '基利杰·阿尔斯兰二世', 1156, 1192, 'exact', 'exact', 'won at Myriokephalon (1176); divided the realm among his sons', '胜于密列奥塞法隆（1176年）；分国于诸子'),
        ('R008165', 'Kaykhusraw I', '凯霍斯劳一世', 1192, 1196, 'exact', 'exact', 'first reign', '第一次在位'),
        ('R008166', 'Suleiman II', '苏莱曼二世', 1196, 1204, 'exact', 'exact', 'Rukn al-Din; took Erzurum from the Saltukids (1202)', '鲁克努丁；自萨尔图克家取埃尔祖鲁姆（1202年）'),
        ('R008167', 'Kilij Arslan III', '基利杰·阿尔斯兰三世', 1204, 1205, 'exact', 'exact', 'child son of Suleiman II', '苏莱曼二世之幼子'),
        ('R008168', 'Kaykhusraw I', '凯霍斯劳一世', 1205, 1211, 'exact', 'exact', 'second reign; took Antalya (1207)', '第二次在位；取安塔利亚（1207年）'),
        ('R008169', 'Kaykaus I', '凯卡乌斯一世', 1211, 1220, 'exact', 'exact', 'took Sinop (1214)', '取锡诺普（1214年）'),
        ('R008170', 'Kayqubad I', '凯库巴德一世', 1220, 1237, 'exact', 'exact', 'Ala al-Din; annexed Erzincan (1228) and Erzurum (1230)', '阿拉丁；吞并埃尔津詹（1228年）与埃尔祖鲁姆（1230年）'),
        ('R008171', 'Kaykhusraw II', '凯霍斯劳二世', 1237, 1246, 'exact', 'exact', 'defeated by the Mongols at Köse Dağ (1243)', '于克塞山败于蒙古（1243年）'),
        ('R008172', 'Kaykaus II', '凯卡乌斯二世', 1246, 1262, 'exact', 'exact', 'joint sultan with his brothers 1249–1254 and with Kilij Arslan IV after 1257; fled to Byzantium (1262)', '1249—1254年与诸弟共治，1257年后与基利杰·阿尔斯兰四世共治；逃往拜占庭（1262年）'),
        ('R008173', 'Kayqubad II', '凯库巴德二世', 1249, 1254, 'exact', 'exact', 'joint sultan with his brothers', '与诸兄共治'),
        ('R008174', 'Kilij Arslan IV', '基利杰·阿尔斯兰四世', 1249, 1254, 'exact', 'exact', 'joint sultan with his brothers', '与诸兄弟共治'),
        ('R008175', 'Kilij Arslan IV', '基利杰·阿尔斯兰四世', 1257, 1266, 'exact', 'exact', 'restored with Mongol backing; sole sultan from 1262; executed on the Pervane\'s orders (1266)', '得蒙古之助复位；1262年起独为苏丹；奉帕尔瓦内之命被处死（1266年）'),
        ('R008176', 'Kaykhusraw III', '凯霍斯劳三世', 1266, 1277, 'exact', 'exact', 'a child figurehead; reigned in name until his execution (1284) under the Ilkhans', '幼年傀儡；伊利汗国下名义在位至被处死（1284年）')]:
    R(RUM, rid, en, zh, s, e, SU, sp=sp, ep=ep, lst=LR, x_en=xe, x_zh=xz)
R(RUM, None, 'Abu\'l-Qasim', '阿布勒·卡西姆', 1086, 1092, EM, role='effective_ruler', sp='exact', ep='exact', lst=('enwiki "Suleiman ibn Qutalmish"', '英文维基“苏莱曼·本·古特卢米什”'),
  x_en='Suleiman\'s kinsman, left in charge of Nicaea (1084); held it while Kilij Arslan I was a captive at Isfahan', x_zh='苏莱曼之族人，受命留守尼西亚（1084年）；基利杰·阿尔斯兰一世囚于伊斯法罕时据之')
R(RUM, None, 'Mu\'in al-Din Suleyman', '穆因丁·苏莱曼', 1261, 1277, 'title.pervane', role='effective_ruler', sp='circa', ep='exact', lst=('enwiki "Kaykhusraw III"', '英文维基“凯霍斯劳三世”'),
  alt_en='the Pervane', alt_zh='帕尔瓦内', x_en='the Pervane, empowered by Abaqa; executed by the Mongols (1277)', x_zh='帕尔瓦内，受阿八哈授权；为蒙古人处死（1277年）')

# --- County of Edessa (enwiki "County of Edessa", counts list)
LE = ('enwiki "County of Edessa"', '英文维基“埃德萨伯国”')
R(EDE, 'R008226', 'Baldwin I', '鲍德温一世', 1098, 1100, CNT, lst=LE, alt_en='Baldwin of Boulogne', alt_zh='布洛涅的鲍德温', x_en='king of Jerusalem from 1100', x_zh='1100年起为耶路撒冷国王')
R(EDE, 'R008227', 'Baldwin II', '鲍德温二世', 1100, 1118, CNT, lst=LE, alt_en='Baldwin of Bourcq', alt_zh='布尔克的鲍德温', x_en='captive 1104–1108; king of Jerusalem from 1118', x_zh='1104—1108年被俘；1118年起为耶路撒冷国王')
R(EDE, 'R008228', 'Joscelin I', '乔斯林一世', 1119, 1131, CNT, lst=LE, alt_en='Joscelin of Courtenay', alt_zh='考特尼的乔斯林', x_en='given Edessa in 1119 (the list has 1118); captive 1122–1123', x_zh='1119年受封埃德萨（列表作1118年）；1122—1123年被俘')
R(EDE, 'R008229', 'Joscelin II', '乔斯林二世', 1131, 1150, CNT, lst=LE, x_en='lost Edessa (1144); captured by Nur al-Din (1150); died in prison at Aleppo (1159)', x_zh='失埃德萨（1144年）；为努尔丁所擒（1150年）；卒于阿勒颇狱中（1159年）')
R(EDE, None, 'Tancred', '坦克雷德', 1104, 1108, RG, role='regent', lst=LE, alt_en='Tancred of Galilee', alt_zh='加利利的坦克雷德', x_en='regent while Baldwin II was a captive; Richard of Salerno governed for him', x_zh='鲍德温二世被俘时摄政；萨莱诺的理查德代其治理')

# --- Saltukids (enwiki "Saltukids"; TDV)
LT = ('enwiki "Saltukids"', '英文维基“萨尔图克王朝”')
if A3:
    R(SAL, None, 'Saltuk I', '萨尔图克一世', 1072, 1102, EM, sp='circa', ep='circa', cert='disputed', lst=LT, alt_en='Abu\'l-Qasim Izz al-Din Saltuk', alt_zh='阿布勒·卡西姆·伊兹丁·萨尔图克', src='enwiki;' + TSAL,
      x_en='Alp Arslan\'s commander, given Erzurum after Manzikert; the list has 1071–1102; nothing is known of his rule (TDV)', x_zh='阿尔普·阿尔斯兰之将，曼齐刻尔特之战后受埃尔祖鲁姆；列表作1071—1102年；其治无所知（土耳其宗教基金会伊斯兰百科全书）')
for en, zh, s, e, sp, ep, title, alt, altz, xe, xz in [
        ('Ali', '阿里', 1102, 1124, 'circa', 'circa', EM, '', '', 'son of Saltuk; at the head of the beylik in 496 (1102–03) (Ibn al-Athir); the genealogy has 1102–1123', '萨尔图克之子；496年（1102—03年）为贝伊国之首（伊本·艾西尔）；世系表作1102—1123年'),
        ('Ziya al-Din Ghazi', '齐亚丁·加齐', 1124, 1132, 'circa', 'circa', EM, 'Muzaffer Gazi', '穆扎法尔·加齐', 'brother of Ali; built the Tepsi Minare', '阿里之弟；建盘形宣礼塔'),
        ('Izz al-Din Saltuk II', '伊兹丁·萨尔图克二世', 1132, 1168, 'circa', 'exact', EM, '', '', 'captured by the Georgians (1153/54); died April 1168', '为格鲁吉亚人所擒（1153/54年）；1168年4月卒'),
        ('Nasir al-Din Muhammad', '纳赛尔丁·穆罕默德', 1168, 1191, 'exact', 'circa', EM, '', '', 'son of Saltuk II', '萨尔图克二世之子'),
        ('Mama Hatun', '玛玛哈屯', 1191, 1200, 'circa', 'circa', 'title.melike', 'Melike Mama Hatun', '女麦立克玛玛哈屯', 'daughter of Saltuk II; built at Tercan; deposed by the beys (1200)', '萨尔图克二世之女；营建泰尔詹；为诸贝伊所废（1200年）'),
        ('Ala al-Din Muhammad', '阿拉丁·穆罕默德', 1200, 1202, 'circa', 'exact', EM, '', '', 'deposed by Süleymanshah II (1202); Mama Hatun\'s article names her son Malik-Shah as successor', '为苏莱曼沙二世所废（1202年）；玛玛哈屯条目称其子马利克沙继之')]:
    R(SAL, None, en, zh, s, e, title, sp=sp, ep=ep, lst=LT, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + TSAL if en == 'Ali' else W)

# --- Mengujekids (enwiki "House of Mengüjek"; TDV)
LM = ('enwiki "House of Mengüjek"', '英文维基“门居切克家族”')
if A3:
    R(MEN, None, 'Mengüjek Gazi', '门居切克·加齐', 1072, 1118, BEY, sp='circa', ep='circa', cert='disputed', lst=LM, src='enwiki;' + TMEN,
      x_en='one of Alp Arslan\'s beys (Rashid al-Din); death date 512/1118 uncertain (TDV)', x_zh='阿尔普·阿尔斯兰麾下贝伊之一（拉施特）；卒年512/1118年不确（土耳其宗教基金会伊斯兰百科全书）')
for en, zh, s, e, sp, ep, cert, xe, xz in [
        ('Ishak', '伊斯哈克', 1118, 1142, 'circa', 'exact', 'probable', 'son of Mengüjek Gazi', '门居切克·加齐之子'),
        ('Dawudshah', '达乌德沙', 1142, 1162, 'exact', 'exact', 'probable', 'Erzincan line', '埃尔津詹支'),
        ('Süleymanshah', '苏莱曼沙', 1151, 1162, 'exact', 'exact', 'disputed', 'Erzincan line, beside Dawudshah', '埃尔津詹支，与达乌德沙并立'),
        ('Fahreddin Behramshah', '法赫尔丁·贝赫拉姆沙', 1162, 1225, 'exact', 'exact', 'probable', 'married a daughter of Kilij Arslan II; patron of Nizami', '娶基利杰·阿尔斯兰二世之女；内扎米之赞助者'),
        ('Ala al-Din Dawudshah II', '阿拉丁·达乌德沙二世', 1225, 1228, 'exact', 'exact', 'probable', 'deposed by Kayqubad I (1228)', '为凯库巴德一世所废（1228年）')]:
    R(MEN, None, en, zh, s, e, BEY, sp=sp, ep=ep, cert=cert, lst=LM, x_en=xe, x_zh=xz, src='enwiki;' + TMEN if en == 'Ishak' else W)
if A4:
    for en, zh, s, e, xe, xz in [('Süleyman', '苏莱曼', 1142, 1162, 'son of Ishak; first bey at Divriği (TDV)', '伊斯哈克之子；迪夫里伊首位贝伊（土耳其宗教基金会伊斯兰百科全书）'),
                                 ('Seyfeddin Şahinşah', '塞夫丁·沙欣沙', 1162, 1198, 'coins naming Kilij Arslan II (1171–72), later without him', '铸奉基利杰·阿尔斯兰二世之钱币（1171—72年），后不奉其名'),
                                 ('Süleymanshah II', '苏莱曼沙二世', 1198, 1227, '', ''),
                                 ('Hüsameddin Ahmedshah', '侯萨姆丁·艾哈迈德沙', 1227, 1251, 'built the Great Mosque of Divriği (1228–29)', '建迪夫里伊大清真寺（1228—29年）'),
                                 ('Melik Salih', '麦立克·萨利赫', 1251, 1277, 'Melik Mu\'ayyad Salih (TDV)', '麦立克·穆艾耶德·萨利赫（土耳其宗教基金会伊斯兰百科全书）')]:
        R(DIV, None, en, zh, s, e, BEY, lst=LM, x_en=xe, x_zh=xz, src='enwiki;' + TMEN)

# --- Shah-Armens (enwiki "Shah-Armens", ruler table; TDV)
LH = ('enwiki "Shah-Armens"', '英文维基“沙阿尔门王朝”')
for en, zh, s, e, sp, ep, title, alt, altz, xe, xz in [
        ('Sökmen al-Qutbi', '索克曼·库特比', 1100, 1111, 'exact', 'exact', 'title.shah', 'Sökmen I', '索克曼一世', 'given Ahlat by its people (1100); Muhammad Tapar\'s iqta\' (1110); took Mayyafariqin (1109)', '阿赫拉特人以城献之（1100年）；穆罕默德·塔帕尔授为采邑（1110年）；取马亚法里金（1109年）'),
        ('Zahir al-Din Ibrahim', '扎希尔丁·易卜拉欣', 1111, 1127, 'exact', 'exact', 'title.shah', '', '', 'son of Sökmen', '索克曼之子'),
        ('Ahmad', '艾哈迈德', 1127, 1128, 'exact', 'exact', 'title.shah', '', '', 'son of Sökmen', '索克曼之子'),
        ('Nasir al-Din Sökmen II', '纳赛尔丁·索克曼二世', 1128, 1185, 'exact', 'exact', 'title.shah', '', '', 'son of Ibrahim; married a Saltukid princess; died without heirs', '易卜拉欣之子；娶萨尔图克家公主；无嗣而卒'),
        ('Sayf al-Din Begtimur', '赛义夫丁·贝格提木尔', 1185, 1193, 'exact', 'exact', BEY, '', '', 'a mamluk of Sökmen II; coins of 1183–1193', '索克曼二世之马穆鲁克；1183—1193年之钱币'),
        ('Badr al-Din Aqsunqur', '拜德尔丁·阿克孙古尔', 1193, 1198, 'exact', 'exact', BEY, '', '', '', ''),
        ('Shuja al-Din Qutlugh', '舒贾丁·库特卢格', 1198, 1198, 'exact', 'exact', BEY, '', '', '', ''),
        ('al-Malik al-Mansur Muhammad', '马利克·曼苏尔·穆罕默德', 1198, 1206, 'exact', 'exact', BEY, '', '', 'son of Begtimur', '贝格提木尔之子'),
        ('Izz al-Din Balaban', '伊兹丁·巴拉班', 1206, 1207, 'exact', 'exact', BEY, '', '', 'killed by Tughril-Shah of Erzurum', '为埃尔祖鲁姆之图格里勒沙所杀')]:
    R(SHA, None, en, zh, s, e, title, sp=sp, ep=ep, lst=LH, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + TAHL if en == 'Sökmen al-Qutbi' else W)

# --- Philaretos (D5 a; enwiki "Philaretos Brachamios"; Dumbarton Oaks)
if A5:
    R(PHI, None, 'Philaretos Brachamios', '菲拉雷托斯·布拉哈米奥斯', 1072, 1087, 'title.doux', sp='circa', ep='circa', lst=('enwiki "Philaretos Brachamios"', '英文维基“菲拉雷托斯·布拉哈米奥斯”'),
      alt_en='Philaretos Varajnuni', alt_zh='菲拉雷托斯·瓦拉日努尼', src='enwiki;' + DOAKS,
      x_en='claimed the empire against Michael VII; doux of Antioch, kouropalates and domestikos of the East from 1078; some sources date his death to 1086',
      x_zh='称帝以拒米海尔七世；1078年起为安条克都督、宫廷总管与东方总司令；或谓其卒于1086年')

# --- Çaka (D6 a; enwiki "Chaka Bey"; EI3; TDV)
if A6:
    R(SMY, None, 'Çaka Bey', '查卡贝伊', 1081, 1093, BEY, sp='circa', ep='exact', cert='probable', lst=('enwiki "Chaka Bey"', '英文维基“查卡贝伊”'), alt_en='Tzachas', alt_zh='察哈斯',
      src='enwiki;' + ECAK, x_en='styled himself emperor (1090/91); murdered by Kilij Arslan I at Abydos (1093)', x_zh='自称皇帝（1090/91年）；为基利杰·阿尔斯兰一世杀于阿比多斯（1093年）')
    R(SMY, None, 'Son of Çaka', '查卡之子', 1093, 1097, BEY, sp='exact', ep='circa', cert='disputed', lst=('enwiki "Chaka Bey"', '英文维基“查卡贝伊”'),
      x_en='a "Tzachas", perhaps the son, held Smyrna until John Doukas retook it (c. 1097); name unknown', x_zh='一“察哈斯”（或为其子）据士麦那至约翰·杜卡斯收复（约1097年）；名不详')

left = sorted(LEG_R - USED - DROP)
assert not left, left

# ------------------------------------------------------------------ 4. attributes (§7)
LEGA = [SEL, DAN, RUM, EDE]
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
ABS = 'gov.mon.absolute'
def S(pid, gov, caps, rel, lang, eth, gov_t=ABS):
    s_, e_ = whole(pid)
    att_rng(pid, 'government_type', gov_t, '', s_, e_, 'true', gov[0], gov[1])
    for i, c in enumerate(caps):
        p_, a, b = c[0], c[1] or s_, c[2] or e_
        att_rng(pid, 'capital', p_, c[5] if len(c) > 5 else 'seat', a, b, 'true' if i == 0 else 'false', c[3], c[4])
    for attr, rows, role in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling')):
        for i, r in enumerate(rows):
            v, en, zh = r[:3]
            att_rng(pid, attr, v, role, s_, e_, 'true' if i == 0 else 'false', en, zh, r[3] if len(r) > 3 else 'probable')
SU_ = ('rel.sunni_islam', 'Sunni Islam', '逊尼派伊斯兰教')
PER = ('lang.persian', 'Persian, the language of the court and the chancery', '波斯语，宫廷与文书之语言')
ARA = ('lang.classical_arabic', 'Arabic, for religion, law and many coins and inscriptions', '阿拉伯语，用于宗教、法律及诸多钱币与铭文')
OAT = ('lang.ottoman_turkish', 'Turkish (Old Anatolian Turkish), the spoken language of the house and its troops', '突厥语（古安纳托利亚突厥语），家族及其部众之口语')
OG = ('eth.oghuz_turk', 'The Seljuk house of the Oghuz', '乌古斯之塞尔柱家')
TKM = ('eth.turkoman', 'A Turkoman house', '突厥曼家族')
SB = ('Sultanate of the house of Seljuk, ruled with a Persian bureaucracy and iqta\'-holding emirs', '塞尔柱家之苏丹制，以波斯官僚与领采邑之埃米尔治理')
BB = ('Hereditary beylik with a Turkish military household', '有突厥军事扈从之世袭贝伊制')
S(SEL, SB, [('place.nishapur', 1037, 1043, 'Nishapur', '内沙布尔'), ('place.ray', 1043, 1051, 'Ray', '赖伊'), ('place.isfahan', 1051, 1118, 'Isfahan', '伊斯法罕'),
            ('place.merv', 1118, 1157, 'Merv, Sanjar\'s capital', '梅尔夫，桑贾尔之都城'), ('place.hamadan', 1157, 0, 'Hamadan, the capital of the sultans of Iraq', '哈马丹，伊拉克苏丹之都城'),
            ('place.baghdad', 1055, 1157, 'Baghdad, seat of the caliph and the sultan\'s shihna', '巴格达，哈里发之驻地与苏丹之沙赫纳', 'secondary'),
            ('place.hamadan', 1118, 1157, 'Hamadan, the capital of the sultans of Iraq under Sanjar', '哈马丹，桑贾尔下伊拉克苏丹之都城', 'secondary')],
  [SU_], [PER, ARA], [OG])
S(KER, ('Melikate of a Seljuk branch, ruled with a Persian bureaucracy', '塞尔柱支系之王国，以波斯官僚治理'),
  [('place.kerman', 0, 1183, 'Bardasir (Kerman)', '巴尔达西尔（克尔曼）'), ('place.bam', 1183, 0, 'Bam', '巴姆')], [SU_], [PER], [OG])
S(DAN, BB, [('place.sivas', 0, 0, 'Sivas (Amasya and Niksar earlier)', '锡瓦斯（早期为阿马西亚与尼克萨尔）'), ('place.niksar', 0, 1142, 'Niksar, an early seat', '尼克萨尔，早期驻地', 'secondary'),
            ('place.mazaca', 1134, 1142, 'Kayseri under Melik Mehmed', '麦立克·穆罕默德时之开塞利', 'secondary')],
  [SU_], [OAT, ('lang.persian', 'Persian, in the chancery', '波斯语，用于文书', 'disputed')], [TKM])
if A2:
    S(MAL, BB, [('place.malatya', 0, 0, 'Malatya', '马拉蒂亚')], [SU_], [OAT], [('eth.turkoman', 'The Danishmend house', '达尼什曼德家')])
else:
    att_rng(DAN, 'capital', 'place.malatya', 'seat', 1142, 1178, 'false', 'Malatya, seat of the Malatya line', '马拉蒂亚，马拉蒂亚支之驻地')
S(RUM, SB, [('place.nicaea', 0, 1097, 'Nicaea', '尼西亚'), ('place.konya', 1097, 0, 'Konya', '科尼亚'), ('place.mazaca', 1220, 1243, 'Kayseri, a second royal seat', '开塞利，第二王都', 'secondary')],
  [SU_], [PER, OAT], [OG])
S(EDE, ('Feudal county of Frankish lords', '法兰克领主之封建伯国'), [('place.edessa', 0, 1144, 'Edessa', '埃德萨'), ('place.turbessel', 1144, 0, 'Turbessel', '图尔贝塞尔')],
  [('rel.catholicism', 'Latin Christianity of the counts (the subjects mostly Armenian and Syriac)', '伯爵之拉丁基督教（臣民多为亚美尼亚与叙利亚基督徒）')],
  [('lang.latin', 'Latin, for charters', '拉丁语，用于特许状')], [('eth.frank', 'The Frankish counts', '法兰克伯爵')], gov_t='gov.mon.feudal')
S(SAL, BB, [('place.erzurum', 0, 0, 'Erzurum', '埃尔祖鲁姆')], [SU_], [PER], [TKM])
S(MEN, BB, [('place.erzincan', 0, 0, 'Erzincan (at times Kemah)', '埃尔津詹（时为凯马赫）')], [SU_], [PER], [TKM])
if A4:
    S(DIV, BB, [('place.divrigi', 0, 0, 'Divriği', '迪夫里伊')], [SU_], [ARA], [TKM])
S(SHA, ('Hereditary rule of a mamluk house, later of its mamluks', '马穆鲁克家族之世袭统治，后为其马穆鲁克'), [('place.ahlat', 0, 0, 'Ahlat', '阿赫拉特')], [SU_], [PER],
  [('eth.turkic', 'Sökmen al-Qutbi\'s Turkish house and its mamluks', '索克曼·库特比之突厥家族及其马穆鲁克')])
if A5:
    S(PHI, ('Personal rule of a Byzantine general, later the emperor\'s nominal doux', '拜占庭将领之个人统治，后为皇帝之名义都督'), [('place.marqas', 0, 0, 'Marash (Germanicia)', '马拉什（日耳曼尼基亚）'),
                                                                                       ('place.antioch', 1078, 1084, 'Antioch, the seat of the doukate', '安条克，都督府驻地', 'secondary')],
      [('rel.eastern_orthodoxy', 'Chalcedonian (Greek Orthodox) Christianity of Philaretos; most subjects Armenian Apostolic', '菲拉雷托斯之卡尔西顿派（希腊正教）基督教；臣民多为亚美尼亚使徒教会')],
      [('lang.armenian', 'Armenian, of the ruler and most subjects', '亚美尼亚语，统治者与多数臣民之语言')], [('eth.armenian', 'Philaretos, an Armenian of the Byzantine service', '菲拉雷托斯，拜占庭任职之亚美尼亚人')])
if A6:
    S(SMY, ('Personal rule of a Turkish emir', '突厥埃米尔之个人统治'), [('place.smyrna', 0, 0, 'Smyrna', '士麦那')], [('rel.sunni_islam', 'Islam (he may have been baptised in Byzantine service)', '伊斯兰教（其于拜占庭任职时或曾受洗）', 'disputed')],
      [('lang.oghuz_turkic', 'Turkish, of the emir and his troops', '突厥语，埃米尔及其部众之语言')], [('eth.oghuz_turk', 'Çaka, a Turk of the Oghuz (Çavuldur, in the Danishmendname)', '查卡，乌古斯突厥人（《达尼什曼德传》作查武勒杜尔部）')])

d.delete_term('places', 'place.iconium', reason='unused after the Rum capital rows moved to place.konya (S199)', source=W)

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
GS = 'Great Seljuk Empire'
MEAS = {
    SEL: [G(2432.3, 1050, 12, GS, '1046–1055'), G(2752.3, 1068, 16, GS, '1066–1071'), G(4142.7, 1090, 22, GS, '1085–1093', 'The polygon includes the appanages and vassals.', '多边形含诸封地与附庸。', cert='disputed'),
          G(3043.9, 1105, 18, GS, '1099–1110', 'Includes Syria and Anatolian claims.', '含叙利亚与安纳托利亚之名义领土。', cert='disputed'),
          G(2536.0, 1142, 15, GS, '1139–1146', 'Sanjar\'s Khorasan and the sultanate of Iraq together.', '桑贾尔之呼罗珊与伊拉克苏丹国合计。', cert='disputed'),
          E(820, 1175, 6, 'Jibal, Iraq, Azerbaijan and Arran under the sultans of Iraq and the Eldiguzids (Cliopatria\'s polygon 1177–1187, 1,649.1 thousand km², still draws Khorasan).',
            '伊拉克苏丹与埃尔迪古兹家下之吉巴勒、伊拉克、阿塞拜疆与阿兰（Cliopatria 1177—1187年多边形164.91万平方公里仍含呼罗珊）。')],
    KER: [E(215, 1060, 0.9, 'Kerman and Makran, with Fars 1062–1065.', '克尔曼与莫克兰，1062—1065年兼法尔斯。'),
          E(235, 1120, 1.1, 'Kerman, Makran and Oman, with Hormuz and Kish.', '克尔曼、莫克兰与阿曼，兼霍尔木兹与基什。'),
          E(175, 1178, 0.7, 'Kerman, wasted by the civil war and the Ghuzz.', '为内战与古兹人所毁之克尔曼。')],
    DAN: [G(71.0, 1100, 0.5, 'Danishmendids', '1099–1110'), G(77.5, 1120, 0.6, 'Danishmendids', '1111–1138'),
          (E(58, 1160, 0.45, 'The Sivas lands (Sivas, Tokat, Niksar, Amasya); Cliopatria\'s 1152–1168 polygon (85.8 thousand km²) includes Malatya.',
             '锡瓦斯诸地（锡瓦斯、托卡特、尼克萨尔、阿马西亚）；Cliopatria 1152—1168年多边形（8.58万平方公里）含马拉蒂亚。') if A2 else
           G(85.8, 1160, 0.65, 'Danishmendids', '1152–1168', 'Sivas and Malatya together.', '锡瓦斯与马拉蒂亚合计。'))],
    RUM: [G(367.0, 1095, 1.5, 'Sultanate of Rum', '1094–1098', 'The polygon draws Turkish-held Anatolia before the First Crusade.', '多边形绘第一次十字军前突厥人所据之安纳托利亚。', cert='disputed'),
          G(128.9, 1120, 1.0, 'Sultanate of Rum', '1099–1138'), G(258.1, 1195, 2.0, 'Sultanate of Rum', '1192–1201'), G(347.3, 1235, 2.8, 'Sultanate of Rum', '1227–1249'),
          G(192.1, 1255, 2.2, 'Sultanate of Rum', '1250–1259')],
    EDE: [G(17.2, 1105, 0.15, 'County of Edessa', '1099–1110'), G(40.9, 1130, 0.22, 'County of Edessa', '1126–1138'), G(23.4, 1148, 0.12, 'County of Edessa', '1147–1151')],
    SAL: [E(24, 1100 if A3 else 1110, 0.25, 'Erzurum and its region.', '埃尔祖鲁姆及其地区。'), E(31, 1160, 0.3, 'Erzurum, Bayburt, Tercan and parts of Kars at the height.', '极盛时之埃尔祖鲁姆、巴伊布尔特、泰尔詹与卡尔斯部分。'),
          E(27, 1195, 0.28, 'Erzurum and Tercan.', '埃尔祖鲁姆与泰尔詹。')],
    MEN: [E(21, 1120, 0.18, 'Erzincan, Kemah, Divriği and Şebinkarahisar.', '埃尔津詹、凯马赫、迪夫里伊与谢宾卡拉希萨尔。'), E(14.5, 1200, 0.15, 'Erzincan and Kemah.', '埃尔津詹与凯马赫。')],
    SHA: [E(18, 1150, 0.3, 'Ahlat and the lands north and west of Lake Van.', '阿赫拉特及凡湖以北与以西诸地。'), E(16, 1195, 0.28, 'Ahlat and the Van basin.', '阿赫拉特与凡湖盆地。')]}
if A2:
    MEAS[MAL] = [E(22, 1160, 0.2, 'Malatya and Elbistan.', '马拉蒂亚与埃尔比斯坦。')]
if A4:
    MEAS[DIV] = [E(4.2, 1170, 0.04, 'Divriği and its district.', '迪夫里伊及其地区。'), E(3.6, 1230, 0.035, 'Divriği.', '迪夫里伊。')]
if A5:
    MEAS[PHI] = [E(63, 1075, 0.62, 'Marash, Melitene and Cilicia.', '马拉什、梅利泰内与奇里乞亚。'), E(90, 1082, 0.9, 'Antioch, Edessa, Marash, Melitene and Cilicia.', '安条克、埃德萨、马拉什、梅利泰内与奇里乞亚。')]
if A6:
    MEAS[SMY] = [E(6.7, 1090, 0.085, 'Smyrna, Phocaea and the islands of Chios, Samos, Lesbos and Rhodes at the height.', '极盛时之士麦那、福西亚及希俄斯、萨摩斯、莱斯博斯与罗得诸岛。')]
NEW = [x for x in (KER, MAL, SAL, MEN, DIV, SHA, PHI, SMY) if x]
GRADED = LEGA + NEW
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
ev('Seljuk capture of Merv and Nishapur', '塞尔柱取梅尔夫与内沙布尔', 'evt.invasion', 1037, 1038, [(SEL, 'party', 'start'), (GHA, 'affected', '')],
   'Tughril and Chaghri took Merv and Nishapur from the Ghaznavids; Tughril was proclaimed at Nishapur.', '图格里勒与察格里自伽色尼家取梅尔夫与内沙布尔；图格里勒于内沙布尔受拥立。', place_id='place.nishapur')
d.link_event('E03041', SEL, role='party', marks='phase', source=W)
ev('Battle of Manzikert', '曼齐刻尔特之战', 'evt.battle', 1071, 1071, [(SEL, 'party', ''), (BYZ, 'affected', '')],
   'Alp Arslan defeated and captured Romanos IV Diogenes (26 August 1071), opening Anatolia to the Turkmen and their beys.', '阿尔普·阿尔斯兰败擒罗曼努斯四世（1071年8月26日），安纳托利亚由此向土库曼人及其诸贝伊敞开。')
ev('Battle of Kerj Abu Dulaf', '卡拉吉·阿布·杜拉夫之战', 'evt.battle', 1073, 1073, [(SEL, 'party', ''), (KER, 'affected', 'phase')],
   'Malik-Shah defeated his uncle Qavurt near Hamadan (16 May 1073); Qavurt was captured and executed, but his sons kept Kerman.', '马利克沙于哈马丹附近败其叔卡乌尔特（1073年5月16日）；卡乌尔特被擒处死，然其诸子保克尔曼。',
   place_id='place.hamadan')
ev('Death of Malik-Shah I', '马利克沙一世之死', 'evt.succession', 1092, 1094, [(SEL, 'affected', 'phase'), (SSY, 'party', '')],
   'Malik-Shah died weeks after Nizam al-Mulk\'s murder (November 1092); Terken Khatun raised the infant Mahmud, and Tutush and Barkiyaruq fought for the throne.', '尼扎姆·穆勒克遇刺数周后马利克沙卒（1092年11月）；特尔肯哈屯立幼子马哈茂德，突突什与巴尔基雅鲁克争位。')
ev('Death of Sanjar', '桑贾尔之死', 'evt.succession', 1157, 1157, [(SEL, 'affected', 'phase')],
   'Sanjar died at Merv a year after escaping from the Ghuzz (8 May 1157); Khorasan fell to his amirs, and the sultanate of Iraq carried on alone.', '桑贾尔逃出古兹人一年后卒于梅尔夫（1157年5月8日）；呼罗珊归其诸埃米尔，伊拉克苏丹国独存。', place_id='place.merv')
ev('Qavurt takes Bardasir', '卡乌尔特取巴尔达西尔', 'evt.invasion', 1048, 1048, [(KER, 'party', 'start' if A1 else ''), (SEL, 'party', '')],
   'The Buyid governor Bahram ibn Lashkaristan surrendered Bardasir to Qavurt, who made it the seat of the Seljuk melikate of Kerman (TDV).', '布韦希家总督巴赫拉姆·本·拉什卡里斯坦以巴尔达西尔降卡乌尔特，后者以之为克尔曼塞尔柱王国之驻地（土耳其宗教基金会伊斯兰百科全书）。',
   src='enwiki;' + TKIR, place_id='place.kerman')
ev('Malik Dinar takes Kerman', '马利克·迪纳尔取克尔曼', 'evt.invasion', 1186, 1186, [(KER, 'affected', 'end')],
   'Unable to master the Ghuzz bands, Muhammad-Shah II abandoned Bam; the Ghuzz chief Malik Dinar took Kerman and ruled it until 1195 (Iranica).', '穆罕默德沙二世不能制古兹人，弃巴姆；古兹首领马利克·迪纳尔取克尔曼，治之至1195年（伊朗百科全书）。',
   src='enwiki;' + IDIN, place_id='place.bam', start_precision='circa', end_precision='circa')
ev('Capture of Bohemond by the Danishmendids', '达尼什曼德家擒博希蒙德', 'evt.battle', 1100, 1100, [(DAN, 'party', ''), (ANT, 'affected', '')],
   'Gümüshtigin defeated and captured Bohemond of Antioch near Melitene (August 1100); he was ransomed in 1103.', '居米什提金于梅利泰内附近败擒安条克之博希蒙德（1100年8月）；1103年赎还。', place_id='place.malatya')
ev('Crusade of 1101', '1101年十字军', 'evt.battle', 1101, 1101, [(DAN, 'party', ''), (RUM, 'party', '')],
   'The Danishmendids and Kilij Arslan I destroyed the Lombard, Nivernais and Aquitanian armies of the Crusade of 1101 in Anatolia (Mersivan, Heraclea).', '达尼什曼德家与基利杰·阿尔斯兰一世于安纳托利亚歼灭1101年十字军之伦巴第、讷韦尔与阿基坦诸军（梅尔西万、赫拉克利亚）。')
ev('Danishmend partition of 1142', '1142年达尼什曼德分国', 'evt.partition', 1142, 1143, [(DAN, 'affected', 'phase'), (MAL, 'party', 'start')],
   'On Melik Mehmed\'s death the Danishmend lands were divided among Yağıbasan at Sivas, Ayn al-Dawla at Malatya and Dhu\'n-Nun at Kayseri (Britannica; TDV).', '麦立克·穆罕默德卒，达尼什曼德之地分归锡瓦斯之亚吉巴桑、马拉蒂亚之艾因·道拉与开塞利之祖努恩（大英百科全书；土耳其宗教基金会伊斯兰百科全书）。',
   src='enwiki;' + BDAN)
ev('Kilij Arslan II takes Sivas', '基利杰·阿尔斯兰二世取锡瓦斯', 'evt.annexation', 1175, 1175, [(DAN, 'affected', 'end' if A2 else ''), (RUM, 'party', '')],
   'After Nur al-Din\'s death Kilij Arslan II took Sivas, the Yeşilırmak valley, Tokat and Amasya; Dhu\'n-Nun was killed (Britannica).', '努尔丁卒后基利杰·阿尔斯兰二世取锡瓦斯、耶希尔河谷、托卡特与阿马西亚；祖努恩被杀（大英百科全书）。',
   src='enwiki;' + BDAN, place_id='place.sivas')
ev('Seljuk occupation of Malatya', '塞尔柱占领马拉蒂亚', 'evt.annexation', 1178, 1178, [(MAL if A2 else DAN, 'affected', 'end'), (RUM, 'party', '')],
   'Kilij Arslan II took Malatya, ending the last Danishmend line (Britannica).', '基利杰·阿尔斯兰二世取马拉蒂亚，达尼什曼德家末支告终（大英百科全书）。', src='enwiki;' + BDAN, place_id='place.malatya')
ev('Suleiman takes Antioch', '苏莱曼取安条克', 'evt.siege', 1084, 1084, [(RUM, 'party', ''), (PHI, 'affected', '')],
   'Suleiman ibn Qutalmish took Antioch from Philaretos Brachamios (December 1084).', '苏莱曼·本·古特卢米什自菲拉雷托斯·布拉哈米奥斯手中取安条克（1084年12月）。', place_id='place.antioch')
ev('Battle of Ain Salm', '艾因萨勒姆之战', 'evt.battle', 1086, 1086, [(RUM, 'affected', ''), (SEL, 'party', '')],
   'Tutush, coming to relieve Aleppo, defeated Suleiman near Aleppo; Suleiman was killed and his sons taken captive.', '突突什援阿勒颇，于其附近败苏莱曼；苏莱曼战死，其诸子被俘。', place_id='place.aleppo')
ev('Siege of Nicaea (1097)', '尼西亚之围（1097年）', 'evt.siege', 1097, 1097, [(RUM, 'affected', 'phase'), (BYZ, 'party', '')],
   'The First Crusade besieged Nicaea, which surrendered to Alexios I\'s men (19 June 1097); the Seljuk court moved to Konya.', '第一次十字军围尼西亚，城降于阿历克塞一世之部（1097年6月19日）；塞尔柱宫廷迁科尼亚。', place_id='place.nicaea')
ev('Battle of Dorylaeum (1097)', '多里来翁之战（1097年）', 'evt.battle', 1097, 1097, [(RUM, 'party', ''), (DAN, 'party', '')],
   'Kilij Arslan I and the Danishmendid Gümüshtigin attacked the First Crusade near Dorylaeum and were defeated (1 July 1097).', '基利杰·阿尔斯兰一世与达尼什曼德家之居米什提金于多里来翁附近袭第一次十字军而败（1097年7月1日）。')
ev('Battle of Myriokephalon', '密列奥塞法隆之战', 'evt.battle', 1176, 1176, [(RUM, 'party', ''), (BYZ, 'affected', '')],
   'Kilij Arslan II ambushed and defeated Manuel I\'s army in a pass in Phrygia (17 September 1176), ending Byzantine hopes of retaking central Anatolia.', '基利杰·阿尔斯兰二世于弗里吉亚山口伏击并败曼努埃尔一世之军（1176年9月17日），拜占庭收复安纳托利亚中部之望由此断绝。')
ev('Seljuk conquest of Antalya', '塞尔柱取安塔利亚', 'evt.siege', 1207, 1207, [(RUM, 'party', '')],
   'Kaykhusraw I took Antalya, giving the sultanate its first Mediterranean port.', '凯霍斯劳一世取安塔利亚，苏丹国始得地中海港口。')
ev('Battle of Köse Dağ', '克塞山之战', 'evt.battle', 1243, 1243, [(RUM, 'affected', 'phase'), (MON, 'party', '')],
   'The Mongols under Baiju routed Kaykhusraw II (26 June 1243); the sultanate became a Mongol tributary.', '拜住率蒙古军大败凯霍斯劳二世（1243年6月26日）；苏丹国成为蒙古之纳贡国。')
ev('Execution of the Pervane', '帕尔瓦内被处死', 'evt.annexation', 1277, 1277, [(RUM, 'affected', 'end'), (ILK, 'party', '')],
   'After Baybars\' victory at Elbistan Abaqa marched into Anatolia, had the Pervane Mu\'in al-Din Suleyman executed and took over the sultanate\'s administration.', '拜巴尔斯胜于埃尔比斯坦后，阿八哈入安纳托利亚，处死帕尔瓦内穆因丁·苏莱曼，接管苏丹国之行政。')
ev('Baldwin of Boulogne takes Edessa', '布洛涅的鲍德温取埃德萨', 'evt.coup', 1098, 1098, [(EDE, 'party', 'start')],
   'Adopted by the Armenian lord Thoros, Baldwin succeeded him when Thoros was removed by the townspeople (March 1098) and took the title of count.', '为亚美尼亚领主托罗斯所收养之鲍德温，于托罗斯为城民所除时（1098年3月）继之，取伯爵之号。', place_id='place.edessa')
ev('Battle of Harran (1104)', '哈兰之战（1104年）', 'evt.battle', 1104, 1104, [(EDE, 'affected', ''), (ANT, 'affected', '')],
   'The Artuqid Sökmen and Jikirmish of Mosul defeated Edessa and Antioch; Baldwin II and Joscelin were taken captive (until 1108).', '阿尔图格家之索克曼与摩苏尔之吉基尔米什败埃德萨与安条克；鲍德温二世与乔斯林被俘（至1108年）。', place_id='place.harran')
d.link_event('E03092', EDE, role='affected', marks='phase', source=W)
ev('Capture of Joscelin II', '乔斯林二世被擒', 'evt.battle', 1150, 1150, [(EDE, 'affected', 'end'), (ZSY, 'party', '')],
   'Nur al-Din\'s men captured Joscelin II; his wife Beatrice sold Turbessel and the remnant of the county to Manuel I, whose garrisons were overrun within a year.', '努尔丁之部擒乔斯林二世；其妻贝阿特丽斯以图尔贝塞尔及伯国余地售予曼努埃尔一世，其守军一年内被克。')
ev('Süleymanshah II takes Erzurum', '苏莱曼沙二世取埃尔祖鲁姆', 'evt.annexation', 1202, 1202, [(SAL, 'affected', 'end'), (RUM, 'party', '')],
   'On his way to Georgia the Rum sultan deposed the last Saltukid and gave Erzurum to his brother Tughril-Shah.', '罗姆苏丹征格鲁吉亚途中废末代萨尔图克贝伊，以埃尔祖鲁姆授其弟图格里勒沙。', place_id='place.erzurum')
ev('Kayqubad I annexes Erzincan', '凯库巴德一世吞并埃尔津詹', 'evt.annexation', 1228, 1228, [(MEN, 'affected', 'end'), (RUM, 'party', '')],
   'Kayqubad I took Erzincan and Kemah from the Mengujek Dawudshah II (TDV).', '凯库巴德一世自门居切克之达乌德沙二世手中取埃尔津詹与凯马赫（土耳其宗教基金会伊斯兰百科全书）。', src='enwiki;' + TMEN, place_id='place.erzincan')
if A4:
    ev('End of the Divriği Mengujekids', '迪夫里伊门居切克家之终', 'evt.invasion', 1277, 1277, [(DIV, 'affected', 'end'), (ILK, 'party', '')],
       'In the Ilkhanid reprisals after Baybars\' Anatolian campaign Divriği was struck and the Mengujek line of Melik Salih ended.', '拜巴尔斯征安纳托利亚后伊利汗国之报复波及迪夫里伊，麦立克·萨利赫之门居切克一系告终。', place_id='place.divrigi',
       certainty='disputed')
ev('Sökmen al-Qutbi takes Ahlat', '索克曼·库特比取阿赫拉特', 'evt.coup', 1100, 1100, [(SHA, 'party', 'start')],
   'The people of Ahlat, weary of the Marwanids, surrendered the city to Sökmen al-Qutbi (TDV after Abu\'l-Fida).', '厌马尔万家之阿赫拉特人以城降索克曼·库特比（土耳其宗教基金会伊斯兰百科全书据阿布勒·菲达）。', src='enwiki;' + TAHL, place_id='place.ahlat')
ev('Ayyubid takeover of Ahlat', '阿尤布家接管阿赫拉特', 'evt.annexation', 1207, 1207, [(SHA, 'affected', 'end'), (AYY, 'party', '')],
   'After Tughril-Shah of Erzurum killed the last Shah-Armen bey Balaban, the people of Ahlat invited the Ayyubid al-Awhad.', '埃尔祖鲁姆之图格里勒沙杀末代沙阿尔门贝伊巴拉班后，阿赫拉特人迎阿尤布家之奥哈德。', place_id='place.ahlat')
if A5:
    ev('Philaretos becomes doux of Antioch', '菲拉雷托斯为安条克都督', 'evt.treaty', 1078, 1078, [(PHI, 'party', 'phase'), (BYZ, 'party', '')],
       'Philaretos gave up his imperial claim in return for Nikephoros III\'s appointment as doux of Antioch, which included Edessa.', '菲拉雷托斯放弃帝号，换得尼基弗鲁斯三世任命为包括埃德萨之安条克都督。', place_id='place.antioch')
    ev('Fall of Edessa to the Seljuks (1087)', '埃德萨陷于塞尔柱（1087年）', 'evt.invasion', 1087, 1087, [(PHI, 'affected', 'end'), (SEL, 'party', '')],
       'Malik-Shah\'s army took Edessa; Philaretos withdrew to Marash and his principality fell apart among Armenian lords.', '马利克沙之军取埃德萨；菲拉雷托斯退往马拉什，其公国为亚美尼亚诸领主所分。', place_id='place.edessa')
if A6:
    ev('Byzantine recovery of Mytilene', '拜占庭收复米蒂利尼', 'evt.siege', 1092, 1092, [(SMY, 'affected', ''), (BYZ, 'party', '')],
       'John Doukas and Constantine Dalassenos besieged Mytilene for three months and forced Çaka\'s garrison to surrender; his fleet was destroyed on its way back (TDV).', '约翰·杜卡斯与君士坦丁·达拉塞诺斯围米蒂利尼三月，迫查卡之守军投降；其船队归途中被毁（土耳其宗教基金会伊斯兰百科全书）。',
       src='enwiki;' + TCAK)
    ev('Byzantine recapture of Smyrna', '拜占庭收复士麦那', 'evt.siege', 1097, 1097, [(SMY, 'affected', 'end'), (BYZ, 'party', '')],
       'John Doukas retook Smyrna from a Tzachas, perhaps Çaka\'s son, and the coast of Ionia.', '约翰·杜卡斯自一察哈斯（或为查卡之子）手中收复士麦那及伊奥尼亚沿岸。', place_id='place.smyrna', start_precision='circa', end_precision='circa')

# ------------------------------------------------------------------ 7. records (exclusions.csv)
REC = [dict(name_en='Lordship of Kogh Vasil', name_zh='科赫·瓦西尔之领地', start=1086, end=1112, outcome='i5_v3', related_polity_id=EDE, source=W,
            reason_en='Tested (S184 C156): the Armenian lord of Kaisun, Raban and Hromkla after Philaretos (from c. 1086), with vassals of his own and a victory over Sökmen al-Qutbi '
                      '(1109); he submitted to Baldwin of Edessa (1098) and kept his castles as the counts\' vassal until his death (1112), his lands passing to Edessa (V3) (S199)',
            reason_zh='经检验（S184 C156）：菲拉雷托斯之后（约1086年起）凯孙、拉班与赫罗姆克拉之亚美尼亚领主，自有附庸，曾胜索克曼·库特比（1109年）；其向埃德萨之鲍德温称臣（1098年），以伯爵附庸身份保其城堡至卒（1112年），其地归埃德萨（V3）（S199）'),
       dict(name_en='Lordship of Tatoul of Marash', name_zh='马拉什之塔图尔领地', start=1097, end=1104, outcome='i1', related_polity_id=BYZ, source=W,
            reason_en='Tested (S184 C156): a Greek Orthodox Armenian of the Pakourianoi who held Marash as the emperor\'s governor (appointed by Tatikios in 1097 or after 1099, '
                      'per Cheynet and others) until he ceded it to Joscelin of Courtenay (1104) (I1) (S199)',
            reason_zh='经检验（S184 C156）：帕库里亚诺斯家之希腊正教亚美尼亚人，以皇帝之总督据马拉什（据谢内等，1097年或1099年后由塔提基奥斯任命），至让与考特尼的乔斯林（1104年）（I1）（S199）'),
       dict(name_en='Beylik of the Çubukoğulları', name_zh='丘布克家贝伊国', start=1085, end=1112, outcome='i5_v3', related_polity_id=SEL, source=W,
            reason_en='Tested (S184 C157): Çubuk, a Seljuk commander, held Kharput, Palu and Çemişgezek under the sultans and served Suleiman of Rum and then Tutush in their '
                      'battles (1085, 1086); his son Mehmet followed (after 1092) until the Artuqids took the beylik (1112/13): a military iqta\' without wars of its own (V3) (S199)',
            reason_zh='经检验（S184 C157）：塞尔柱将领丘布克于苏丹下据哈尔普特、帕卢与切米什盖扎克，先后为罗姆之苏莱曼与突突什出战（1085、1086年）；其子穆罕默德继之（1092年后），至阿尔图格家取其国（1112/13年）：无自主战事之军事采邑（V3）（S199）'),
       dict(name_en='Beylik of Dilmaç (Bitlis)', name_zh='迪尔马奇贝伊国（比特利斯）', start=1085, end=1410, outcome='defer', related_polity_id=SEL, source=W,
            reason_en='Tested (S184 C157): Bitlis was given to Mehmed, son of Dilmaç, as a Seljuk iqta\' (1085); his son Togan Arslan (1104–c. 1134) acted on his own (Ager Sanguinis '
                      'with the Artuqids, 1119; wars with the Shah-Armens), but his successors are hardly known and the beylik lived on under the Ayyubids, Khwarazmians, Ilkhans and '
                      'Timur until the Aq Qoyunlu (c. 1410): deferred until a dated ruler list can be read (EI3 "Dilmaçoğulları beyliği") (S199)',
            reason_zh='经检验（S184 C157）：比特利斯为塞尔柱采邑授迪尔马奇之子穆罕默德（1085年）；其子托甘·阿尔斯兰（1104—约1134年）自主行事（1119年与阿尔图格家战于血地；与沙阿尔门家交战），然其继者几无所知，该贝伊国于阿尤布家、花剌子模、伊利汗国与帖木儿下延续至白羊王朝（约1410年）：待读得有纪年之统治者列表后再定（伊斯兰百科全书第三版“迪尔马奇家贝伊国”）（S199）'),
       dict(name_en='Theodore Mangaphas at Philadelphia', name_zh='菲拉德尔斐亚之狄奥多尔·曼加法斯', start=1188, end=1205, outcome='i3', related_polity_id=BYZ, source=W,
            reason_en='Tested (S184 C171): Mangaphas proclaimed himself emperor at Philadelphia twice, c. 1188–1189 (pardoned by Isaac II and left as governor) and 1204–1205 (crushed '
                      'at Adramyttium, his lands overrun by Theodore Laskaris), each time for about a year at most (I3) (S199)',
            reason_zh='经检验（S184 C171）：曼加法斯两度于菲拉德尔斐亚称帝，约1188—1189年（为伊萨克二世赦免，留任总督）与1204—1205年（败于阿德拉米提翁，其地为狄奥多尔·拉斯卡利斯所克），每次至多约一年（I3）（S199）')]
if not A4:
    REC.append(dict(name_en='Mengujek beylik of Divriği', name_zh='迪夫里伊门居切克贝伊国', start=1142, end=1277, outcome='i5_v3', related_polity_id=MEN, source=W + ';' + TMEN,
                    reason_en='Tested (S184 C153; S199 D4 b): the line of Ishak\'s son Süleyman at Divriği, a small branch that took no part in wars on its own account (TDV) and named Kilij '
                              'Arslan II as overlord on its coins from 1171 (V3) (S199 D4 b)',
                    reason_zh='经检验（S184 C153；S199 D4 b）：伊斯哈克之子苏莱曼一系据迪夫里伊，为不自主参与战事之小支（土耳其宗教基金会伊斯兰百科全书），1171年起于钱币上奉基利杰·阿尔斯兰二世为宗主（V3）（S199 D4 b）'))
if not A5:
    REC.append(dict(name_en='Principality of Philaretos Brachamios', name_zh='菲拉雷托斯·布拉哈米奥斯公国', start=1072, end=1087, outcome='i1', related_polity_id=BYZ, source=W + ';' + DOAKS,
                    reason_en='Tested (S184 C152; S199 D5 b): a Byzantine general who refused Michael VII after Manzikert and then ruled Antioch, Edessa and Marash as the emperor\'s '
                              'doux and domestikos (1078–1087), never founding a state of his own or a succession (I1) (S199 D5 b)',
                    reason_zh='经检验（S184 C152；S199 D5 b）：曼齐刻尔特之战后拒米海尔七世之拜占庭将领，后以皇帝之都督与总司令治安条克、埃德萨与马拉什（1078—1087年），未建己国亦无继承（I1）（S199 D5 b）'))
if not A6:
    REC.append(dict(name_en='Emirate of Smyrna (Çaka Bey)', name_zh='士麦那埃米尔国（查卡贝伊）', start=1081, end=1097, outcome='defer', related_polity_id=BYZ, source=W + ';' + ECAK,
                    reason_en='Tested (S184 C158; S199 D6 b): the emirate is known almost only from the Alexiad, its start (in or before 1081) and its end (1093 or c. 1097) are uncertain, and '
                              'its relation to the Rum sultan unclear: deferred (S199 D6 b)',
                    reason_zh='经检验（S184 C158；S199 D6 b）：该埃米尔国几仅见于《阿历克塞传》，其起（1081年或稍前）讫（1093年或约1097年）不确，与罗姆苏丹之关系不明：暂缓（S199 D6 b）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', region_id=WA, **r)

# ------------------------------------------------------------------ 8. administrations (W10): none — the lands pass to polities in the data (the Seljuks, the Ayyubids, the Zengids,
#     Byzantium, the Ilkhans); Kerman under Malik Dinar's Ghuzz (1186–1196) until the Khwarazmians is left for B17 (Iran under the atabegs).

# ------------------------------------------------------------------ 9. relations
REL = [(SEL, KHW, 'merged_into', 1194, '', 'The Khwarazmshah Tekish killed Toghrul III and annexed Hamadan.', '花剌子模沙塔卡什杀图格里勒三世，吞并哈马丹。', 'certain'),
       (KER, SEL, 'split_from', KS, '', 'Qavurt\'s appanage in the Seljuk family confederation (R4).', '塞尔柱家族联合体中卡乌尔特之封地（R4）。', 'probable'),
       (KER, SEL, 'vassal_of', 1074, 1157, 'The Kerman meliks were subject to the Great Seljuks until Sanjar\'s death (TDV thesis abstract).', '克尔曼诸麦立克至桑贾尔卒前臣属大塞尔柱（土耳其宗教基金会伊斯兰百科全书所引论文摘要）。', 'probable'),
       (DAN, RUM, 'merged_into', DE, '', 'Kilij Arslan II took Sivas' + ('.' if A2 else ' (1175) and Malatya (1178).'), '基利杰·阿尔斯兰二世取锡瓦斯' + ('。' if A2 else '（1175年）与马拉蒂亚（1178年）。'), 'certain'),
       (RUM, SEL, 'vassal_of', 1077, 1092, 'Suleiman was recognised by Malik-Shah and struck no coins in his own name.', '苏莱曼受马利克沙承认，未以己名铸币。', 'probable'),
       (RUM, MON, 'vassal_of', 1243, 1256, 'Tribute to the Mongols after Köse Dağ.', '克塞山之战后向蒙古纳贡。', 'certain'),
       (RUM, ILK, 'vassal_of', 1256, 1277, 'Vassals of Hülegü and Abaqa with their own administration.', '为旭烈兀与阿八哈之附庸，保有自身行政。', 'certain'),
       (RUM, ILK, 'merged_into', 1277, '', 'Abaqa took over the administration after executing the Pervane.', '阿八哈处死帕尔瓦内后接管行政。', 'probable'),
       (EDE, JER, 'vassal_of', 1118, 1150, 'The counts did homage to the kings of Jerusalem (debated).', '诸伯爵向耶路撒冷国王行臣礼（有争议）。', 'disputed'),
       (EDE, BYZ, 'merged_into', 1150, '', 'Beatrice sold Turbessel and the remnant to Manuel I.', '贝阿特丽斯以图尔贝塞尔及余地售予曼努埃尔一世。', 'probable'),
       (SAL, SEL, 'vassal_of', SS, 1194, 'Allegiance to the Great Seljuks, the sultans of Iraq and their atabegs.', '奉大塞尔柱、伊拉克苏丹及其阿塔伯克。', 'probable'),
       (SAL, RUM, 'merged_into', 1202, '', 'Süleymanshah II took Erzurum.', '苏莱曼沙二世取埃尔祖鲁姆。', 'certain'),
       (MEN, RUM, 'vassal_of', 1178, 1228, 'Behramshah\'s marriage and service to the Rum sultans.', '贝赫拉姆沙之联姻及为罗姆苏丹效力。', 'probable'),
       (MEN, RUM, 'merged_into', 1228, '', 'Kayqubad I annexed Erzincan.', '凯库巴德一世吞并埃尔津詹。', 'certain'),
       (SHA, SEL, 'vassal_of', 1110, 1157, 'Muhammad Tapar\'s iqta\'; close ties to the Great Seljuks.', '穆罕默德·塔帕尔之采邑；与大塞尔柱关系密切。', 'probable'),
       (SHA, AYY, 'merged_into', 1207, '', 'The people of Ahlat called in the Ayyubids.', '阿赫拉特人召阿尤布家。', 'certain')]
if A2:
    REL += [(MAL, DAN, 'split_from', 1142, '', 'The partition on Melik Mehmed\'s death.', '麦立克·穆罕默德卒后之分国。', 'certain'),
            (MAL, RUM, 'vassal_of', 1175, 1178, 'Nasreddin Muhammad ruled as a Seljuk vassal.', '纳斯尔丁·穆罕默德为塞尔柱附庸。', 'probable'),
            (MAL, RUM, 'merged_into', 1178, '', 'Kilij Arslan II took Malatya.', '基利杰·阿尔斯兰二世取马拉蒂亚。', 'certain')]
if A4:
    REL += [(DIV, MEN, 'split_from', 1142, '', 'The division on Ishak\'s death.', '伊斯哈克卒后之分裂。', 'certain'),
            (DIV, RUM, 'vassal_of', 1171, 1243, 'Şahinşah named Kilij Arslan II as overlord on his coins.', '沙欣沙于钱币上奉基利杰·阿尔斯兰二世为宗主。', 'probable'),
            (DIV, ILK, 'vassal_of', 1256, 1277, 'Under the Mongols with the rest of Rum.', '与罗姆其余诸地同在蒙古之下。', 'probable'),
            (DIV, ILK, 'merged_into', 1277, '', 'The Ilkhanid blow of 1277.', '1277年伊利汗国之打击。', 'disputed')]
if A5:
    REL += [(PHI, BYZ, 'vassal_of', 1078, 1087, 'Nikephoros III\'s and Alexios I\'s doux of Antioch (nominal).', '尼基弗鲁斯三世与阿历克塞一世之安条克都督（名义）。', 'probable'),
            (PHI, SEL, 'merged_into', 1087, '', 'Malik-Shah\'s army took Edessa.', '马利克沙之军取埃德萨。', 'probable')]
if A6:
    REL += [(SMY, BYZ, 'merged_into', 1097, '', 'John Doukas retook Smyrna.', '约翰·杜卡斯收复士麦那。', 'probable')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(SEL, 'Great Seljuk Empire', 'same', 'Q3708094', 'Snapshots 1040–1201 (988.6–4,142.7 thousand km²) (date_check: the data has 1037–1194; the polygons after 1157 still draw Khorasan)',
   '快照1040—1201年（98.86万至414.27万平方公里）（date_check：本数据为1037—1194年；1157年后之多边形仍含呼罗珊）')
CW(RUM, 'Sultanate of Rum', 'same', 'Q975405', 'Snapshots 1094–1313 (71.8–367.5 thousand km²) (date_check: the data has 1077–1277, nominal end 1308)',
   '快照1094—1313年（7.18万至36.75万平方公里）（date_check：本数据为1077—1277年，名义终止1308年）')
CW(DAN, 'Danishmendids', 'part' if A2 else 'same', 'Q846670', 'Snapshots 1094–1187 (41.7–85.8 thousand km²), Sivas and Malatya together (date_check: the data has ' +
   ('the Sivas line c. 1071–1175)' if A2 else 'c. 1071–1178)'), '快照1094—1187年（4.17万至8.58万平方公里），锡瓦斯与马拉蒂亚合计（date_check：本数据为' + ('锡瓦斯支约1071—1175年）' if A2 else '约1071—1178年）'))
if A2:
    CW(MAL, 'Danishmendids', 'part', 'Q846670', 'Snapshots 1094–1187, Sivas and Malatya together (date_check: the data has the Malatya line 1142–1178; the 1177–1187 polygon is Malatya after its fall)',
       '快照1094—1187年，锡瓦斯与马拉蒂亚合计（date_check：本数据之马拉蒂亚支为1142—1178年；1177—1187年多边形为陷落后之马拉蒂亚）')
CW(EDE, 'County of Edessa', 'same', 'Q232806', 'Snapshots 1099–1151 (17.2–40.9 thousand km²)', '快照1099—1151年（1.72万至4.09万平方公里）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); the S196–S198 amirates and the Zengids for regional dynasties of the period.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOC = g('C', 'Holds its own in local wars.', '于地方战事中自保。')
CU = g('C', 'Ordinary output in the Islamic tradition of its region.', '本地区伊斯兰传统中之一般成就。')
GC = g('C', 'Rule through the house and its military household.', '经家族与军事扈从统治。')
SC = g('C', 'Ordinary for the medieval Near East.', '中世纪近东之一般水平。')
AGR = g('C', 'Farming, herding and local trade.', '农业、畜牧与地方贸易。')
VAS = g('D', 'Survives by tribute and a stronger patron.', '依纳贡与强援存续。')
RT = {}
RT[SEL] = [CC(g('B', 'Khorasan\'s cities and trade under new masters.', '新主下之呼罗珊城市与贸易。'), g('B', 'Beat the Ghaznavids at Dandanaqan and conquered Iran.', '于丹丹坎败伽色尼家并征服伊朗。'), CU, TC,
              g('C', 'Tribal leadership adopting a Persian bureaucracy.', '部落领导采用波斯官僚。'), SC),
           CC(g('B', 'Iran and Iraq united under one sultan.', '伊朗与伊拉克统一于一苏丹。'), g('A', 'Took Baghdad, Ani and won at Manzikert.', '取巴格达与阿尼，胜于曼齐刻尔特。'),
              g('B', 'Nizam al-Mulk\'s patronage; the first Nizamiyya madrasas.', '尼扎姆·穆勒克之赞助；最早之尼扎米亚经学院。'), TC, g('B', 'Nizam al-Mulk\'s vizierate and the iqta\' system.', '尼扎姆·穆勒克之维齐尔制与采邑制。'), SC),
           CC(g('A', 'Peace and trade from Transoxiana to Syria; caravanserais.', '自河中至叙利亚之和平与贸易；驿站。'), g('A', 'Supreme from Kashgar\'s borders to Anatolia and Syria.', '自喀什噶尔边境至安纳托利亚与叙利亚称雄。'),
              g('A', 'Omar Khayyam, al-Ghazali and the Isfahan mosque.', '欧玛尔·海亚姆、加扎利与伊斯法罕清真寺。'), g('B', 'The Jalali calendar and the Isfahan observatory.', '贾拉里历与伊斯法罕天文台。'),
              g('A', 'The Siyasatnama state: viziers, diwans and madrasas.', '《治国策》之国家：维齐尔、迪万与经学院。'), g('B', 'Order and endowments across the empire.', '帝国各地之秩序与宗教基金。')),
           CC(g('B', 'Trade continued despite the wars.', '战乱中贸易延续。'), g('C', 'Brothers at war; lost Syria and Anatolia to the Crusaders and princes.', '兄弟相争；叙利亚与安纳托利亚失于十字军与诸王子。'),
              g('B', 'Al-Ghazali\'s works and the Nizamiyya.', '加扎利之著作与尼扎米亚。'), TC, g('D', 'Rival sultans and the Nizari assassins.', '诸苏丹并立与尼扎里刺客。'), SC),
           CC(g('B', 'Merv and Khorasan\'s cities flourished.', '梅尔夫与呼罗珊诸城繁荣。'), g('B', 'Sanjar dominated Ghazni and Transoxiana until Qatwan.', '卡特万之战前桑贾尔压制伽色尼与河中。'),
              g('B', 'Anvari, Mu\'izzi and the court of Merv.', '安瓦里、穆伊兹与梅尔夫宫廷。'), TC, g('C', 'Supreme sultan over quarrelling sultans of Iraq.', '最高苏丹统争衡之伊拉克诸苏丹。'), SC),
           CC(AGR, g('C', 'The atabegs\' wars in Iran and Azerbaijan.', '阿塔伯克于伊朗与阿塞拜疆之战。'), g('B', 'Persian poetry at the atabegs\' courts.', '阿塔伯克宫廷之波斯诗歌。'), TC,
              g('D', 'Puppet sultans under the Eldiguzid atabegs.', '埃尔迪古兹家阿塔伯克下之傀儡苏丹。'), SC)]
RT[KER] = [CC(AGR, g('B', 'Conquered Kerman, Hormuz, Oman and Fars on its own.', '自主征服克尔曼、霍尔木兹、阿曼与法尔斯。'), CU, TC, GC, SC),
           CC(g('B', 'The Gulf trade through Hormuz and Kish.', '经霍尔木兹与基什之海湾贸易。'), LOC, g('B', 'Libraries and learning at Kerman under Muhammad-Shah I.', '穆罕默德沙一世时克尔曼之图书馆与学术。'), TC, GC, SC),
           CC(g('D', 'The province wasted by war and the Ghuzz.', '其省为战争与古兹人所毁。'), g('D', 'Brothers at war; lost Kerman to the Ghuzz.', '兄弟相争；克尔曼失于古兹人。'), CU, TC,
              g('D', 'Succession wars backed by outside atabegs.', '外部阿塔伯克支持之继位战争。'), SC)]
RT[DAN] = [CC(AGR, g('B', 'Captured Bohemond and destroyed the Crusade of 1101.', '擒博希蒙德，歼1101年之十字军。'), CU, TC, GC, SC),
           CC(AGR, g('B', 'Killed Bohemond II; raised Mesud I to the Rum throne.', '杀博希蒙德二世；立马苏德一世为罗姆苏丹。'), g('C', 'Bilingual coins and the first Turkish Kayseri.', '双语钱币与最早之突厥开塞利。'), TC, GC, SC),
           CC(AGR, g('C' if A2 else 'D', 'Held Sivas with Byzantine and Zengid help.' if A2 else 'Divided, and lost to Kilij Arslan II.', '借拜占庭与赞吉家之助保锡瓦斯。' if A2 else '分裂，终亡于基利杰·阿尔斯兰二世。'), CU, TC,
              g('D', 'Succession fights among the meliks.', '诸麦立克之继位争斗。'), SC)]
if A2:
    RT[MAL] = [CC(AGR, VAS, CU, TC, g('D', 'Family wars over Malatya.', '马拉蒂亚之家族战争。'), SC)]
RT[RUM] = [CC(AGR, g('B', 'Seized Bithynia and Antioch from Byzantium.', '自拜占庭取比提尼亚与安条克。'), CU, TC, g('D', 'A Turkmen war band; captivity and interregnum.', '土库曼军团；被俘与王位虚悬。'), SC),
           CC(AGR, g('C', 'Lost Nicaea; beat the Crusade of 1101.', '失尼西亚；败1101年之十字军。'), CU, TC, GC, SC),
           CC(g('B', 'Trade through Antalya and Sinop.', '经安塔利亚与锡诺普之贸易。'), g('A', 'Won at Myriokephalon; took the Danishmend lands and the coasts.', '胜于密列奥塞法隆；取达尼什曼德之地与沿海。'),
              g('B', 'Persian letters at Konya; the first great mosques.', '科尼亚之波斯文学；最早之大清真寺。'), TC, g('C', 'Sons\' appanages and civil war (1192–1205).', '诸子封地与内战（1192—1205年）。'), SC),
           CC(g('A', 'The caravanserai network and the Black Sea and Mediterranean trade.', '驿站网络与黑海、地中海贸易。'), g('B', 'Took Alanya, Sudak, Erzincan and Erzurum.', '取阿拉尼亚、苏达克、埃尔津詹与埃尔祖鲁姆。'),
              g('B', 'Konya\'s and Kayseri\'s madrasas, palaces and tilework.', '科尼亚与开塞利之经学院、宫殿与瓷砖。'), g('B', 'Caravanserai and fortification building.', '驿站与城防营建。'),
              g('B', 'A Persian bureaucracy and a strong sultan.', '波斯官僚与强势苏丹。'), g('B', 'Endowed hospitals and caravanserais.', '有基金之医院与驿站。')),
           CC(g('B', 'Trade continued under Mongol tribute.', '蒙古贡赋下贸易延续。'), g('D', 'A Mongol vassal; lost the frontier to the Turkmen.', '蒙古附庸；边地失于土库曼人。'),
              g('A', 'Rumi composed the Masnavi at Konya.', '鲁米于科尼亚撰《玛斯纳维》。'), TC, g('C', 'The Pervane\'s government under the Mongols.', '蒙古下帕尔瓦内之政府。'), SC)]
RT[EDE] = [CC(AGR, g('C', 'Frontier wars; Harran lost.', '边境之战；哈兰之败。'), CU, TC, g('C', 'Frankish counts over Armenian and Syriac subjects.', '法兰克伯爵统亚美尼亚与叙利亚臣民。'), SC),
           CC(AGR, LOC, CU, TC, g('C', 'Frankish counts over Armenian and Syriac subjects.', '法兰克伯爵统亚美尼亚与叙利亚臣民。'), SC),
           CC(g('D', 'A remnant west of the Euphrates.', '幼发拉底河以西之残余。'), g('D', 'Lost Edessa and the count.', '失埃德萨与伯爵。'), CU, TC, g('D', 'A shrinking lordship sold off.', '日蹙之领地终被出售。'), SC)]
RT[SAL] = [CC(AGR, LOC, CU, TC, GC, SC),
           CC(AGR, g('C', 'Fought Georgia for Kars and Ani; often beaten.', '与格鲁吉亚争卡尔斯与阿尼；屡败。'), g('C', 'The Tepsi Minare and Erzurum\'s mosques.', '盘形宣礼塔与埃尔祖鲁姆之清真寺。'), TC, GC, SC),
           CC(AGR, LOC, g('C', 'Mama Hatun\'s caravanserai and tomb at Tercan.', '玛玛哈屯于泰尔詹之驿站与陵墓。'), TC, g('D', 'The beys deposed the queen.', '诸贝伊废女王。'), SC)]
RT[MEN] = [CC(AGR, LOC, CU, TC, GC, SC),
           CC(AGR, LOC, g('B', 'Behramshah\'s court: Nizami\'s Makhzan al-asrar, the Erzincan buildings.', '贝赫拉姆沙之宫廷：内扎米《秘密宝库》，埃尔津詹之建筑。'), TC, GC, SC)]
if A4:
    RT[DIV] = [CC(AGR, VAS, CU, TC, GC, SC),
               CC(AGR, VAS, g('B', 'The Great Mosque and Hospital of Divriği (UNESCO).', '迪夫里伊大清真寺与医院（世界遗产）。'), g('B', 'Stone carving and vaulting of the Divriği complex.', '迪夫里伊建筑群之石雕与拱顶。'), GC, SC)]
RT[SHA] = [CC(AGR, g('C', 'Wars with Georgia; took Mayyafariqin.', '与格鲁吉亚交战；取马亚法里金。'), g('C', 'The Ahlat tombstones and Armenian-Turkish court culture.', '阿赫拉特墓碑与亚美尼亚—突厥宫廷文化。'), TC, GC, SC),
           CC(AGR, LOC, CU, TC, g('D', 'Mamluk beys succeeding by force.', '马穆鲁克诸贝伊以武力相继。'), SC)]
if A5:
    RT[PHI] = [CC(AGR, g('C', 'Held the south-east with Norman mercenaries.', '以诺曼佣兵据东南。'), CU, TC, g('C', 'A general\'s personal rule.', '将领之个人统治。'), SC),
               CC(AGR, g('D', 'Lost Antioch and Edessa to the Turks.', '安条克与埃德萨失于突厥人。'), CU, TC, g('C', 'Byzantine titles; his own doukes.', '拜占庭之衔；自委之都督。'), SC)]
if A6:
    RT[SMY] = [CC(AGR, g('B', 'The first Turkish fleet; beat a Byzantine fleet.', '最早之突厥船队；败拜占庭船队。'), CU, TC, g('C', 'A warlord\'s personal rule.', '军阀之个人统治。'), SC)]
RSRC = {SEL: W, KER: 'enwiki;' + TKIR, DAN: 'enwiki;' + BDAN, RUM: W, EDE: W, SAL: 'enwiki;' + TSAL, MEN: 'enwiki;' + TMEN, SHA: 'enwiki;' + TAHL}
for k_, v_ in ((MAL, 'enwiki;' + BDAN), (DIV, 'enwiki;' + TMEN), (PHI, 'enwiki;' + DOAKS), (SMY, 'enwiki;' + ECAK)):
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
for pid in GRADED:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
