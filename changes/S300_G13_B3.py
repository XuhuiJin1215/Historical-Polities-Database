"""S300 — S3-G13-B3: Hausaland to the jihad — the Kingdom of Kano (P00440), the Kingdom of Zazzau (P00451), the Kingdom of Zamfara
(P00613); the Kingdom of Katsina, the Kingdom of Gobir and the Kingdom of Kebbi added (S297 C016, C022, C040); the other Hausa kingdoms
(C014), Kwararafa (C033) and Damagaram (C057) tested. Standards v1.60.
Every ruler row checked against the English Wikipedia articles ("List of rulers of Kano" after Stewart 2006, "Kingdom of Kano",
"Kingdom of Zazzau" § Rulers after Stewart 1989, "Kingdom of Zamfara" § Rulers after Hogben and Kirk-Greene, "Kingdom of Katsina"
§ Sarakunan Katsina after Hogben, "Gobir" § Rulers, "Kingdom of Kebbi" § Rulers, "Argungu Emirate" § Rulers) and an independent list:
WorldStatesmen "Nigerian Traditional States" (Kano from 1670, Katsina from 1684, Kebbi and Argungu from 1696, Zazzau from 1696, Zamfara
1715–1764, Gobir from 1694 with the kings of Tsibiri), read 2026-11-24 through the built-in browser; Britannica ("Kano", "Muhammad Korau",
"Kebbi") by search extract and web fetch.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations and ratings (rubric v2.1). No crosswalk
(Cliopatria v0.21, cloned 2026-11-24, has no Hausa layer: Bornu 1385–1804 and Sokoto from 1805 only). No flags (none attested, §7c);
no administrations (W10: Hausaland passes from polity to polity).
PROPOSED 2026-11-24 (S300). Report notes/sessions/2026-11-24-S300-G13-B3.md. Templates: changes/S299_G13_B2.py, changes/S298_G13_B1.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The end of Zamfara: 'a' 1804: Birnin Zamfara fell to Gobir (1762) but the kings held the fortress of Kiawa (Sarkin Gobir Yakubu was
     killed storming it in 1801; losing the capital while holding territory is not a gap, §3.3a); in 1804 Abarshi joined Usman dan Fodio's
     jihad, and the kings at Anka were members of the caliphate to 1903 (v1.60 R1 a; recorded i5_v1); nominal end 1903 | 'b' 1903 kept
     (the S2 reading: the Anka kings outside the flag system) | 'c' c. 1762 (WorldStatesmen: "state suppressed by Gobir" 1764–1804).
  D2 The start of Katsina: 'a' c. 1492, Muhammadu Korau, the first Muslim king (Hogben's dated list; Britannica "reigned late 15th
     century"; al-Maghili's visit 1493); the Katsina Chronicle's c. 1445 and the regnal list's 1015 in the note | 'b' c. 1445 (the
     Chronicle's date for Korau, with his row and the first phase moved back).
  D3 Gobir after the fall of Alkalawa: 'a' one polity with a second span 1810–1900: the house held the north-east under its own kings
     (Salihu from 1810, Ali dan Yakubu, the truce of 1830, Gawakuke 1836) and ruled at Tsibiri until the French (§3.3: same house and title,
     a gap of two years) | 'b' Gobir ends 1808; Tsibiri recorded or added later as a successor.
  D4 Kebbi and Argungu: 'a' one polity with two spans, 1516–1831 and 1849–1902: Karari's son Yakubu Nabame, who surrendered in 1831,
     renounced Sokoto in 1849 and restored the kingdom at Argungu (§3.3: same house and title, an 18-year gap; the treaty of 1867) |
     'b' Kebbi ends 1831 and Argungu (1849–1902) is a polity of its own (restoration_of).
  D5 Damagaram: 'a' deferred to G14 with Bornu (record): the test is V1–V3 against Bornu, whose overlordship is treated in G14 |
     'b' added now, 1731–1899, with the 20 sultans of the WorldStatesmen list.
Run from the repo root:  python changes/S300_G13_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S300')
DATE = '2026-11-24'
W = 'enwiki'
KANO, ZAZ, ZAM = 'P00440', 'P00451', 'P00613'
SOK, BORNU, SG, AG, KANEM = 'P00922', 'P00301', 'P00731', 'P00698', 'P00301'
TAG = ('S3-G13-B3 (S300): ', 'S3-G13-B3（S300）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI, FL, UN, EX, CE = 'circa', 'floruit', 'unknown', 'exact', 'century'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    HL=('enwiki_hausaland_g13b3', 'English Wikipedia, "Hausa Kingdoms", "Kingdom of Kano", "List of rulers of Kano" (after Stewart 2006), "Kano Chronicle", '
        '"Kingdom of Zazzau" (rulers after Stewart 1989), "Suleja Emirate", "Kingdom of Zamfara" (rulers after Hogben and Kirk-Greene), "Kingdom of Katsina" '
        '(rulers after Hogben), "Gobir", "Battle of Gawakuke", "Yakubu (Gobir ruler)", "Kingdom of Kebbi", "Kanta Kotal", "Argungu Emirate", "Gwandu Emirate", '
        '"Daura Emirate", "Rano", "Kwararafa Confederacy", "Wukari Federation", "Sultanate of Damagaram" (read through the API in the built-in browser, S300)',
        'https://en.wikipedia.org/wiki/Hausa_Kingdoms',
        'Kano: 999 (Kano Chronicle) to the Fulani capture of the city 1807, Yaji and the Wangara c. 1349, Bornu tribute under Abdullahi Burja, Rumfa '
        '1462–1498, Kwararafa attacks 1653 and 1671. Zazzau: Gunguma 1010, Bakwa Turunku and the founding of Zaria (1536), Amina\'s campaigns (tradition '
        '1576–1610), Fulani conquest December 1808; the Habe king at Zuba and Abuja. Zamfara: Birnin Zamfara destroyed by Gobir c. 1756 or 1762, Mairoki at '
        'Kiawa, Sarkin Gobir Yakubu killed storming Kiawa 1801. Katsina: Korau, al-Maghili 1493, Songhai 1512/13–1554 (Karfata), Bornu tribute, Halidu '
        '1806. Gobir: Babari from 1742, Alkalawa fell 3 October 1808, the truce of 1830, Gawakuke 9 March 1836, Tibiri. Kebbi: Kanta\'s revolt 1516 (Tarikh '
        'al-Sudan), Birnin Kebbi fell 1805, Karari died 1831, Yakubu Nabame restored Argungu 1849, treaty 1867.'),
    WG=('worldstatesmen_nigeria_native', 'WorldStatesmen, "Nigerian Traditional States": Kano, Katsina, Kebbi (Argungu), Zamfara, Zaria (Zazzau), Gobir, Daura, Abuja, '
        'Wukari (built-in browser, S300)', 'https://www.worldstatesmen.org/Nigeria_native.html',
        'The independent list: Kano from 1670 (Alwali II Dec 1781 – Mar 1807), Katsina from 1684 (Magajin Halidu 1805), Kebbi from 1696 (incorporated into '
        'Gwandu 1831–1849; British 1902), Zamfara 1715?–1764 ("state suppressed by Gobir" 1764–1804, restored within Sokoto 1804), Zazzau from 1696 (a '
        'different 18th-century succession from Stewart\'s; Makau Nov 1806 – 31 Dec 1808), Gobir from 1694 (Muhammadu dan Ciroma) with the kings from 1810 '
        'and at Tsibiri from 1858, partitioned 1900.'),
    BK=('britannica_kano_kingdom', 'Encyclopaedia Britannica, "Kano (historical kingdom, Nigeria)" (web fetch, S300)',
        'https://www.britannica.com/place/Kano-historical-kingdom-Nigeria',
        'Independent source for Kano: founded 999 by Bagauda (Kano Chronicle); Rumfa 1463–99; tributary of Bornu under Dauda (1421–38) and again by 1734; '
        'defeated by the Jukun 1653 and 1671; Kano city taken by the jihad in 1807 and Sulaimanu made emir.'),
    BR=('britannica_katsina_kebbi', 'Encyclopaedia Britannica, "Muhammad Korau" and "Kebbi" (search extracts, S300)',
        'https://www.britannica.com/biography/Muhammad-Korau',
        'Independent source for Katsina\'s start (Muhammad Korau "reigned late 15th century", Katsina\'s first Muslim king) and Kebbi (Kanta conquered Yauri; '
        'death c. 1561).'),
    SF=('sifawa_gobir_sabon_birni', 'A. A. Sifawa, "Gobir under British Rule: a study of the establishment of colonial administration in Sabon Birni District, '
        '1903–1960" (Sokoto State University; search extract, S300)', 'https://www.amsoshi.com/2022/09/gobir-under-british-rule-study-of.html',
        'Independent source: Sarkin Gobir Babari sacked Birnin Zamfara in 1762; Alkalawa fell to the jihadists in October 1808; the seat at Tsibiri fell '
        'under French influence and the Sabon Birni branch under Sokoto.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
WN = 'worldstatesmen_niger_native'

# ------------------------------------------------------------------ vocabulary terms (places)
for f_ in [dict(id='place.katsina', en='Katsina', zh='卡齐纳', modern_en='Katsina', modern_zh='卡齐纳', country='NGA'),
           dict(id='place.turunku', en='Turunku', zh='图伦库', note_en='Early capital of Zazzau south-east of Zaria', note_zh='扎里亚东南之扎造早期都城',
                modern_en='Turunku', modern_zh='图伦库', country='NGA'),
           dict(id='place.dutsi', en='Dutsi', zh='杜茨', note_en='First seat of the kings of Zamfara (now in Zurmi)', note_zh='扎姆法拉诸王最早之驻地（今属祖尔米）',
                modern_en='Dutsi', modern_zh='杜茨', country='NGA'),
           dict(id='place.birnin_zamfara', en='Birnin Zamfara', zh='比尔宁扎姆法拉', note_en='Walled capital of Zamfara east of Isa, destroyed by Gobir (1762)',
                note_zh='伊萨以东之扎姆法拉有城墙都城，1762年为戈比尔所毁', modern_en='', modern_zh='', country='NGA'),
           dict(id='place.kiawa', en='Kiawa', zh='基亚瓦', note_en='Hill fortress east of Kaura Namoda, refuge of the kings of Zamfara after 1762',
                note_zh='考拉纳莫达以东之山寨，1762年后扎姆法拉诸王避居于此', modern_en='Kiyawa', modern_zh='基亚瓦', country='NGA'),
           dict(id='place.birnin_lalle', en='Birnin Lalle', zh='比尔宁拉莱', note_en='Seat of the kings of Gobir after their move south from Asben',
                note_zh='戈比尔诸王自阿斯本南迁后之驻地', modern_en='Birnin Lalle', modern_zh='比尔宁拉莱', country='NER'),
           dict(id='place.goran_rami', en='Goran Rami', zh='戈兰拉米', note_en='Capital of Gobir in the 18th century, near Sabon Birni',
                note_zh='18世纪戈比尔都城，近萨邦比尔尼', modern_en='', modern_zh='', country='NGA'),
           dict(id='place.alkalawa', en='Alkalawa', zh='阿尔卡拉瓦', note_en='Capital of Gobir on the Rima from c. 1762, taken by the jihadists (1808)',
                note_zh='约1762年起戈比尔于里马河畔之都城，1808年为圣战者所取', modern_en='', modern_zh='', country='NGA'),
           dict(id='place.tsibiri', en='Tsibiri', zh='齐比里', note_en='Seat of the kings of Gobir north of Maradi from the 19th century',
                note_zh='19世纪起戈比尔诸王于马拉迪以北之驻地', modern_en='Tibiri', modern_zh='蒂比里', country='NER'),
           dict(id='place.surame', en='Surame', zh='苏拉梅', note_en='Walled first capital of Kanta\'s Kebbi, its walls still standing', note_zh='坎塔之凯比最早之有城墙都城，城墙尚存',
                modern_en='Surame', modern_zh='苏拉梅', country='NGA'),
           dict(id='place.birnin_kebbi', en='Birnin Kebbi', zh='比尔宁凯比', modern_en='Birnin Kebbi', modern_zh='比尔宁凯比', country='NGA'),
           dict(id='place.argungu', en='Argungu', zh='阿尔贡古', modern_en='Argungu', modern_zh='阿尔贡古', country='NGA')]:
    d.add_term('places', source=W, **f_)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


SRC = {KANO: ';'.join((W, HL, WG, BK)), ZAZ: ';'.join((W, HL, WG)), ZAM: ';'.join((W, HL, WG, SF))}

# ------------------------------------------------------------------ 1. legacy polities: labels and spans
d.set_polity(KANO, source=SRC[KANO], enwiki='Kingdom of Kano', wikidata='Q6412613', evidence_tier='B')
d.set_polity(ZAZ, source=SRC[ZAZ], enwiki='Kingdom of Zazzau', wikidata='Q8067629', evidence_tier='B')
d.set_polity(ZAM, source=SRC[ZAM], enwiki='Kingdom of Zamfara', wikidata='Q131105158', evidence_tier='B')
assert [(s['start'], s['end']) for s in d.spans(KANO)] == [('999', '1805')]
d.set_span(KANO, 1, end=1807, start_precision=CI, end_precision=EX, certainty=PR, source=SRC[KANO],
           note_en=TAG[0] + 'The Hausa kingdom of Kano under the Bagauda house: founded by Bagauda, a descendant of Bayajidda of Daura, at Dala (999, the date of '
           'the Kano Chronicle, compiled in the late 19th century; the kings before the 14th century are tradition, and M. G. Smith doubts that Bagauda was a '
           'historical person). Yaji (1349) received the Wangara Muslims of Mali and broke the old cult centre at Santolo; Abdullahi Burja began tribute to '
           'Bornu (1438; Britannica: under Dauda), and Muhammad Rumfa (1462–1498) built the palace, the Kurmi market and the council of nine. Tributary at times '
           'to Bornu, Kebbi and Kwararafa without losing its own succession and army (I5; the Jukun took the city in 1653 and 1671). Ends with the capture of '
           'Kano city by the jihad (1807; Britannica, WorldStatesmen, the enwiki list) and the flight of Muhammad Alwali II, killed at Burum-Burum; the Fulani '
           'emirs of Kano were members of the Sokoto Caliphate (v1.60 R1 a). Evidence tier B (I4 v1.24): first contemporary record the 1490s (al-Maghili\'s '
           'letter to Rumfa, 1492; Leo Africanus, 1526), after the midpoint (1403).',
           note_zh=TAG[1] + '巴高达家族之豪萨卡诺王国：多拉之巴亚吉达后裔巴高达于达拉建国（999年，《卡诺编年史》之年代，该史19世纪末编成；14世纪以前诸王出自传说，M. G. 史密斯疑巴高达'
           '是否实有其人）。亚吉（1349年）接纳自马里来之万加拉穆斯林，毁桑托洛旧祀；阿卜杜拉希·布尔贾始向博尔努纳贡（1438年；不列颠百科作达乌达时），穆罕默德·伦法（1462—1498年）'
           '建王宫、库尔米市场与九人议事会。曾数度向博尔努、凯比与夸拉拉法纳贡，然自有继承与军队（I5；朱昆人于1653与1671年攻入其城）。1807年圣战军攻取卡诺城（不列颠百科、'
           'WorldStatesmen、英文维基王表），穆罕默德·阿尔瓦利二世出逃并死于布鲁姆-布鲁姆而止；卡诺之富拉尼埃米尔为索科托哈里发国之成员（v1.60 R1 a）。证据等级B（I4 v1.24）：'
           '最早同时代记载为1490年代（马吉利1492年致伦法书；利奥·阿非利加努斯，1526年），在中点（1403年）之后。')
assert [(s['start'], s['end']) for s in d.spans(ZAZ)] == [('1010', '1808')]
d.set_span(ZAZ, 1, start_precision=CI, end_precision=EX, certainty=DI, source=SRC[ZAZ],
           note_en=TAG[0] + 'The Hausa kingdom of Zazzau: founded by Gunguma, a descendant of Bayajidda (1010, the date of the regnal list in the Chronicle of '
           'Zaria, compiled in the 20th century from oral tradition; the list has no dates until 1505). Bakwa of Turunku founded the town of Zaria (1536), named '
           'after her daughter, which became the capital by c. 1578; tradition makes Amina, Bakwa\'s daughter, the conqueror of the south to Nupe and Kwararafa '
           '(1576–1610; she is not in the regnal lists). Tributary at times to Songhai, Bornu and Kwararafa (I5). Ends with the capture of Zaria by the jihad '
           '(31 December 1808); the Fulani emirs of Zaria were members of the Sokoto Caliphate (v1.60 R1 a). Muhammad Makau fled to Zuba and kept the title '
           'Sarkin Zazzau; his brother Abu Ja founded Abuja (1828), which held out until the British (1902): tested in B4 with the Habe successor states (S297 '
           'C014). The 18th-century reigns follow Stewart; WorldStatesmen gives a different succession for 1696–1808. Evidence tier B (I4 v1.24): first '
           'contemporary record 1526 (Leo Africanus, "Zegzeg"), after the midpoint (1409).',
           note_zh=TAG[1] + '豪萨扎造王国：巴亚吉达后裔贡古马建国（1010年，系20世纪据口传编成之《扎里亚编年史》王表年代；王表至1505年无年代）。图伦库之巴克瓦建扎里亚城（1536年），以其女为名，'
           '约1578年成为都城；传说巴克瓦之女阿米娜南征至努佩与夸拉拉法（1576—1610年；不见于王表）。曾数度向桑海、博尔努与夸拉拉法纳贡（I5）。1808年12月31日圣战军攻取扎里亚'
           '而止；扎里亚之富拉尼埃米尔为索科托哈里发国之成员（v1.60 R1 a）。穆罕默德·马考逃往祖巴而保留扎造王号；其弟阿布·贾建阿布贾（1828年），至英国人至（1902年）未降：于B4'
           '与豪萨继承诸国一并检验（S297 C014）。18世纪诸王依斯图尔特；WorldStatesmen所载1696—1808年之继承不同。证据等级B（I4 v1.24）：最早同时代记载为1526年（利奥·阿非利加努斯，'
           '“泽格泽格”），在中点（1409年）之后。')
# D1 a: Zamfara ends in 1804
assert [(s['start'], s['end']) for s in d.spans(ZAM)] == [('1290', '1903')]
N_DEL = 0
for rid in ('R010284', 'R010285', 'R010286', 'R010287', 'R010288', 'R010289', 'R010290'):
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == ZAM and int(r_['start']) >= 1805, (rid, r_['start'])
    d.delete_ruler(rid, reason='D1 a (S300): the kings at Anka after 1804 were members of the Sokoto Caliphate (v1.60 R1 a; recorded with P00922)', source=SRC[ZAM])
    N_DEL += 1
d.set_span(ZAM, 1, end=1804, start_precision=CI, end_precision=CI, certainty=DI, source=SRC[ZAM], drop_phases=True,
           note_en=TAG[0] + 'The Hausa kingdom of Zamfara: the Zamfarawa of Dutsi appointed Dakka as their first king (before 1300; the six giant kings of Dutsi '
           'and Bakurukuru, c. 1300, are tradition); Birnin Zamfara near Isa was built perhaps in the early 16th century (Amadu). Under Kebbi from Kanta\'s '
           'conquests; with Gobir and Agadez it threw off Kebbi (c. 1715) and became a leading power. Babari of Gobir sacked Birnin Zamfara (1762; Sifawa; Barth '
           'c. 1756); Mairoki fled to the hill fortress of Kiawa, which held out against Gobir (Sarkin Gobir Yakubu was killed storming it in 1801): losing the '
           'capital while holding territory is not a gap (§3.3a). Ends when Abarshi joined Usman dan Fodio\'s jihad (1804, D1 a): the kings at Sabon Gari and '
           'Anka were members of the Sokoto Caliphate (v1.60 R1 a; WorldStatesmen "restored within Sokoto"; recorded with P00922). Nominal end: 1903 (the sarkin '
           'Zamfara at Anka, under Sokoto, when the British took Sokoto; the earlier S2 reading kept the span to 1903). Evidence tier B (I4 v1.24): first '
           'contemporary record 1526 (Leo Africanus, "Zanfara"), within 25 years of the midpoint (1547) and preceded only by the traditional list (borderline, '
           'rule 3).',
           note_zh=TAG[1] + '豪萨扎姆法拉王国：杜茨之扎姆法拉人立达卡为首位国王（1300年以前；杜茨六巨人王与约1300年之巴库鲁库鲁皆为传说）；伊萨附近之比尔宁扎姆法拉或建于16世纪初（阿马杜）。'
           '自坎塔征服后属凯比；约1715年与戈比尔、阿加德兹共摆脱凯比，跻身强国。戈比尔之巴巴里洗劫比尔宁扎姆法拉（1762年；西法瓦；巴尔特作约1756年）；迈罗基逃往山寨基亚瓦，抗戈比尔'
           '不下（戈比尔王亚库布1801年攻寨而死）：失都城而仍据领土不算中断（§3.3a）。1804年阿巴尔希加入奥斯曼·丹·福迪奥之圣战而止（D1 a）：萨邦加里与安卡之王为索科托哈里发国之成员'
           '（v1.60 R1 a；WorldStatesmen作“于索科托内复立”；与P00922一并记录）。名义终止：1903年（英国取索科托时，索科托治下之安卡扎姆法拉王；S2旧读法保留至1903年）。证据等级B'
           '（I4 v1.24）：最早同时代记载为1526年（利奥·阿非利加努斯，“赞法拉”），距中点（1547年）不足25年，其前仅有传说王表（临界，第3条）。')

# --- new polities: Katsina (D2 a), Gobir (D3 a), Kebbi (D4 a)
KAT_SRC = ';'.join((W, HL, WG, BR))
GOB_SRC = ';'.join((W, HL, WG, SF))
KEB_SRC = ';'.join((W, HL, WG, BR))
KAT = d.add_polity(
    fields=dict(name_en='Kingdom of Katsina', name_zh='卡齐纳王国', region_id='reg.west_africa', present_day_codes='NGA;NER', founder_en='Muhammadu Korau',
                founder_zh='穆罕默德·科劳', evidence_tier='A', enwiki='Kingdom of Katsina', wikidata='Q20190927'),
    spans=[dict(start=1492, end=1806, start_precision=CI, end_precision=CI, certainty=PR, source=KAT_SRC,
                note_en=TAG[0] + 'The Hausa kingdom of Katsina (S297 C016), one of the Hausa Bakwai, from Muhammadu Korau, its first Muslim king, who killed Sanau of '
                'the Durbawa and founded the walled town of Katsina (c. 1492, D2 a: Hogben\'s dated list, Britannica "reigned late 15th century"; al-Maghili '
                'visited him in 1493). Askia Muhammad of Songhai conquered Katsina (1512/13) and took tribute until the battle of Karfata (1554); from the late '
                '16th century each new king sent a hundred slaves to Bornu, "but this being done ... his sovereign rights" were not interfered with (Barth): '
                'tribute alone fails nothing (I5). The Jukun of Kwararafa broke into the city (c. 1671). Katsina was the leading city of Hausaland in the 17th and '
                '18th centuries. Ends with the jihad: Umaru Dallaji killed Mare Mawa Mahmudu at Sabon Birni (1805), and Magajin Halidu, defeated at Dankama, '
                'threw himself into a well (1806); the Fulani emirs of Katsina were members of the Sokoto Caliphate (v1.60 R1 a). The Korau line continued at '
                'Maradi (from 1807), tested in B4 (S297 C014). Traditional (nominal) start: c. 1445 (Korau\'s reign in the Katsina Chronicle; the regnal list '
                'begins with Kumayo, 1015). Evidence tier A (I4 v1.24): first contemporary record 1493 (al-Maghili\'s visit; Leo Africanus 1526), within the first '
                'half.',
                note_zh=TAG[1] + '豪萨卡齐纳王国（S297 C016），“豪萨七国”之一，始于首位穆斯林国王穆罕默德·科劳：其杀杜尔巴瓦人之萨瑙，建卡齐纳城（约1492年，D2 a：霍格本之有年代王表，'
                '不列颠百科作“15世纪末在位”；马吉利1493年来访）。桑海之阿斯基亚·穆罕默德征服卡齐纳（1512/13年）并征贡，至卡尔法塔之战（1554年）止；16世纪末起每位新王向博尔努献奴一百，'
                '“此后其主权未受干预”（巴尔特）：仅纳贡不失其政权（I5）。约1671年夸拉拉法之朱昆人攻入其城。17—18世纪卡齐纳为豪萨地区首要之城。圣战而止：乌马鲁·达拉吉于萨邦比尔尼杀'
                '马雷·马瓦·马赫穆杜（1805年），马加金·哈利杜败于丹卡马后投井（1806年）；卡齐纳之富拉尼埃米尔为索科托哈里发国之成员（v1.60 R1 a）。科劳一系于马拉迪延续（1807年起），'
                '于B4检验（S297 C014）。传统（名义）起始：约1445年（《卡齐纳编年史》所载科劳之在位；王表始于1015年之库马约）。证据等级A（I4 v1.24）：最早同时代记载为1493年（马吉利来访；'
                '利奥·阿非利加努斯1526年），在前半期内。')],
    phases=[P(1492, 1513, 'Muhammadu Korau and the coming of Islam', '穆罕默德·科劳与伊斯兰之来',
              'From Korau\'s seizure of the throne (c. 1492): the walled town of Katsina, the Gobirau mosque, al-Maghili\'s visit (1493), until the Songhai '
              'conquest (1512/13).', '自科劳夺位（约1492年）起：卡齐纳城墙，戈比劳清真寺，马吉利来访（1493年），至桑海征服（1512/13年）止。'),
            P(1513, 1554, 'Under Songhai', '桑海治下',
              'From Askia Muhammad\'s conquest (1512/13): Katsina a tributary of Gao with its own kings (Ibrahim Sura, Ali Murabus), until the victory of Karfata '
              '(1554).', '自阿斯基亚·穆罕默德征服（1512/13年）起：卡齐纳为加奥之纳贡者而自有国王（易卜拉欣·苏拉、阿里·穆拉布斯），至卡尔法塔之胜（1554年）止。'),
            P(1554, 1684, 'Between Bornu and Kwararafa', '博尔努与夸拉拉法之间',
              'From the victory of Karfata (1554): tribute to Bornu, the wars with Kano, the Jukun raids that broke into the city, until the accession of Muhammadu '
              'Toya Rero II (1684), with whom the independent list begins.',
              '自卡尔法塔之胜（1554年）起：向博尔努纳贡，与卡诺之战，朱昆人攻入城中，至穆罕默德·托亚·雷罗二世即位（1684年，独立王表自此始）止。'),
            P(1684, 1806, 'The leading city of Hausaland', '豪萨首要之城',
              'From the accession of Toya Rero II (1684): Katsina\'s commercial and scholarly height, the wars with Gobir, the end of tribute to Bornu under '
              'Agwaragi, until the jihad and the death of Magajin Halidu (1806).',
              '自托亚·雷罗二世即位（1684年）起：卡齐纳商业与学术之盛，与戈比尔之战，阿格瓦拉吉时停止向博尔努纳贡，至圣战与马加金·哈利杜之死（1806年）止。')],
    ratings={}, source=KAT_SRC, reason_en='S297 C016 add: the Hausa kingdom of Katsina (D2 a, from c. 1492)')
GOB = d.add_polity(
    fields=dict(name_en='Kingdom of Gobir', name_zh='戈比尔王国', region_id='reg.west_africa', present_day_codes='NER;NGA', evidence_tier='A', enwiki='Gobir',
                wikidata='Q1533541'),
    spans=[dict(start=1450, end=1808, start_precision=CI, end_precision=EX, certainty=PR, source=GOB_SRC,
                note_en=TAG[0] + 'The Hausa kingdom of Gobir (S297 C022), the northernmost of the Hausa Bakwai: pushed south from Asben by the Tuareg of Aïr, the house '
                'ruled from Birnin Lalle (15th century), where Leo Africanus knew "Guber" as a land of herdsmen and weavers; its long list of kings (the Bacirawa '
                'tradition of descent from Coptic Arabia) is undated before the 18th century. In the early 18th century the Gobirawa moved into Zamfara (Goran '
                'Rami); Soba campaigned to Ilorin and besieged Maradi, and Babari (1742–1770) sacked Birnin Zamfara (1762) and built Alkalawa on the Rima. Bawa Jan '
                'Gwarzo let Usman dan Fodio preach; Yunfa\'s attempt to expel him began the jihad (21 February 1804). Ends with the fall of Alkalawa and the death '
                'of Yunfa (3 October 1808). Traditional (nominal) start: 12th century (the first seat in Asben, enwiki infobox 1150). Evidence tier A (I4 v1.24): '
                'first contemporary record c. 1510s (Leo Africanus, "Guber"), within the first half.',
                note_zh=TAG[1] + '豪萨戈比尔王国（S297 C022），“豪萨七国”中最北者：为阿伊尔图阿雷格人自阿斯本南逐，王室驻比尔宁拉莱（15世纪），利奥·阿非利加努斯所知之“古贝尔”为牧人与织工之地；'
                '其漫长王表（巴奇拉瓦家族自称出自科普特阿拉伯之传说）18世纪以前无年代。18世纪初戈比尔人移入扎姆法拉（戈兰拉米）；索巴征至伊洛林并围马拉迪，巴巴里（1742—1770年）洗劫比尔宁'
                '扎姆法拉（1762年），于里马河畔建阿尔卡拉瓦。巴瓦·詹·瓜尔佐许奥斯曼·丹·福迪奥传道；云法欲逐之，遂起圣战（1804年2月21日）。1808年10月3日阿尔卡拉瓦陷落、云法战死而止。'
                '传统（名义）起始：12世纪（阿斯本之初驻地，英文维基信息框作1150年）。证据等级A（I4 v1.24）：最早同时代记载为约1510年代（利奥·阿非利加努斯，“古贝尔”），在前半期内。'),
           dict(start=1810, end=1900, start_precision=EX, end_precision=CI, certainty=DI, source=GOB_SRC,
                note_en='After a gap (1808–1810: the fall of Alkalawa and the death of Yunfa), the Gobir house ruled again under Salihu, son of Yakuba (1810; WorldStatesmen), '
                'in the north-east of the old kingdom (D3 a: the same house and title, a gap of two years, §3.3). ' + TAG[0] + 'Ali dan Yakubu fought the caliphate '
                'and agreed a truce with Muhammad Bello dividing the disputed land (1830); his revolt with Maradi was crushed at Gawakuke (9 March 1836), where he was '
                'killed. Mayaki built Tsibiri north of Maradi (1836) and, with the Katsina kings of Maradi, raided the caliphate for decades; from 1858 a rival branch '
                'held Sabon Birni under Sokoto (not entered). Ends with the partition of Gobir between the French territory of Zinder and British Northern Nigeria '
                '(1900; WorldStatesmen).',
                note_zh='经中断（1808—1810年：阿尔卡拉瓦陷落，云法战死）后，戈比尔王室于旧王国东北部复由亚库巴之子萨利胡统治（1810年；WorldStatesmen）（D3 a：同一王室与王号，中断两年，§3.3）。'
                + TAG[1] + '阿里·丹·亚库布与哈里发国交战，并与穆罕默德·贝洛议和分割争地（1830年）；其与马拉迪共举之叛于加瓦库凯被镇压（1836年3月9日），本人战死。马亚基于马拉迪以北建齐比里'
                '（1836年），与马拉迪之卡齐纳王袭扰哈里发国数十年；1858年起一支旁系据萨邦比尔尼而臣于索科托（不录）。1900年戈比尔为法属津德尔领地与英属北尼日利亚所分而止（WorldStatesmen）。')],
    phases=[P(1450, 1694, 'Gobir at Birnin Lalle', '比尔宁拉莱之戈比尔',
              'From the move south from Asben (15th century): the seat at Birnin Lalle, Leo Africanus\'s "Guber", subjection to Kanta of Kebbi, until the first '
              'dated king, Muhammadu dan Ciroma (1694).', '自阿斯本南迁（15世纪）起：驻比尔宁拉莱，利奥·阿非利加努斯所记“古贝尔”，臣于凯比之坎塔，至首位有年代之王穆罕默德·丹·奇罗马'
              '（1694年）止。', long_=('the kings before the 18th century are names without dates, so no turning point can be dated', '18世纪以前诸王有名无年，无从确定转折之年')),
            P(1694, 1742, 'The move into Zamfara', '移入扎姆法拉',
              'From Muhammadu dan Ciroma (1694): the revolt with Zamfara against Kebbi (c. 1715), the settlement at Goran Rami, Soba\'s wars against Katsina and '
              'Agadez, until Babari\'s accession (1742).', '自穆罕默德·丹·奇罗马（1694年）起：与扎姆法拉共叛凯比（约1715年），定居戈兰拉米，索巴征卡齐纳与阿加德兹，至巴巴里即位（1742年）止。'),
            P(1742, 1795, 'Babari, Bawa and Alkalawa', '巴巴里、巴瓦与阿尔卡拉瓦',
              'From Babari\'s accession (1742): the sack of Birnin Zamfara (1762) and the new capital at Alkalawa, Bawa Jan Gwarzo\'s wars and his tolerance of Usman '
              'dan Fodio, until Bawa\'s death (1795).', '自巴巴里即位（1742年）起：洗劫比尔宁扎姆法拉（1762年）而建新都阿尔卡拉瓦，巴瓦·詹·瓜尔佐之战事及其对奥斯曼·丹·福迪奥之容忍，'
              '至巴瓦去世（1795年）止。'),
            P(1795, 1808, 'The road to the jihad', '圣战之前夜',
              'From Yakuba\'s accession (1795): the siege of Kiawa (1801), Nafata\'s restrictions on the preachers, Yunfa\'s break with Usman dan Fodio and the war of '
              '1804, until the fall of Alkalawa (1808).', '自亚库巴即位（1795年）起：围基亚瓦（1801年），纳法塔限制传道者，云法与奥斯曼·丹·福迪奥决裂及1804年之战，至阿尔卡拉瓦陷落（1808年）止。'),
            P(1810, 1836, 'The kings in the north-east', '东北之诸王',
              'From Salihu\'s accession (1810): resistance to the caliphate, Ali dan Yakubu\'s truce with Muhammad Bello (1830), until his death at Gawakuke (1836).',
              '自萨利胡即位（1810年）起：抗拒哈里发国，阿里·丹·亚库布与穆罕默德·贝洛议和（1830年），至其战死于加瓦库凯（1836年）止。'),
            P(1836, 1900, 'Gobir at Tsibiri', '齐比里之戈比尔',
              'From Gawakuke and the building of Tsibiri (1836): Mayaki\'s alliance with Maradi, the Sabon Birni branch from 1858, the alternating kings of the '
              '1880s and 1890s, until the partition (1900).', '自加瓦库凯之战与建齐比里（1836年）起：马亚基与马拉迪结盟，1858年起萨邦比尔尼旁系，1880—1890年代诸王交替，至分割（1900年）止。')],
    ratings={}, source=GOB_SRC, reason_en='S297 C022 add: the Hausa kingdom of Gobir, with the kings of Tsibiri as a second span (D3 a)')
KEB = d.add_polity(
    fields=dict(name_en='Kingdom of Kebbi', name_zh='凯比王国', region_id='reg.west_africa', present_day_codes='NGA;NER', founder_en='Muhammadu Kanta',
                founder_zh='穆罕默德·坎塔', evidence_tier='A', enwiki='Kingdom of Kebbi', wikidata='Q135454990'),
    spans=[dict(start=1516, end=1831, start_precision=EX, end_precision=EX, certainty=PR, source=KEB_SRC,
                note_en=TAG[0] + 'The kingdom of Kebbi (S297 C040), one of the Banza Bakwai, in the Rima valley: Kanta, ruler of Leka and a captain in Askia Muhammad\'s '
                'army, revolted against the Dendi-fari over the spoils of Agadez (1516–17, Tarikh al-Sudan) and defeated the Songhai armies sent against him (Askia '
                'Muhammad Bonkana, 1531–1537). From Surame and Birnin Kebbi he took tribute from Gobir, Katsina, Kano, Zazzau, Yauri and Aïr and held off Bornu; after '
                'his death (c. 1561) the Hausa states stopped paying. Zamfara, Gobir and Agadez threw off Kebbi (c. 1715). The jihadists took Birnin Kebbi (1805) '
                'and Abdullahi dan Fodio founded Gwandu on its land, but Muhammadu Hodi fought on in the Zamfara valley and Karari at Argungu (losing the capital '
                'while holding territory is not a gap, §3.3a). Ends with Karari\'s death in battle (1831), after which his son Yakubu Nabame surrendered and lived in '
                'Sokoto (WorldStatesmen: incorporated into Gwandu 1831–1849). Evidence tier A (I4 v1.24): first contemporary record the Tarikh al-Sudan (c. 1655), '
                'within the first half.',
                note_zh=TAG[1] + '里马河谷之凯比王国（S297 C040），“班扎七国”之一：莱卡之主、阿斯基亚·穆罕默德军中将领坎塔，因阿加德兹战利品与登迪法里起争而叛（1516—1517年，《苏丹史》），'
                '击败桑海所遣之军（阿斯基亚·穆罕默德·邦卡纳，1531—1537年）。坎塔以苏拉梅与比尔宁凯比为据，向戈比尔、卡齐纳、卡诺、扎造、亚乌里与阿伊尔征贡，抵御博尔努；其死（约1561年）'
                '后豪萨诸国不复纳贡。约1715年扎姆法拉、戈比尔与阿加德兹摆脱凯比。圣战军取比尔宁凯比（1805年），阿卜杜拉希·丹·福迪奥于其地建关杜，然穆罕默德·霍迪于扎姆法拉河谷、卡拉里于'
                '阿尔贡古继续抵抗（失都城而仍据领土不算中断，§3.3a）。1831年卡拉里战死而止，其子亚库布·纳巴梅投降并居于索科托（WorldStatesmen：1831—1849年并入关杜）。证据等级A（I4 v1.24）：'
                '最早同时代记载为《苏丹史》（约1655年），在前半期内。'),
           dict(start=1849, end=1902, start_precision=EX, end_precision=EX, certainty=PR, source=KEB_SRC,
                note_en='After a gap (1831–1849: Kebbi incorporated into Gwandu after Karari\'s death), Karari\'s son Yakubu Nabame, allowed back to Argungu as a vassal, '
                'renounced his allegiance and proclaimed himself Sarkin Kebbi (1849; D4 a: the same house and title, an 18-year gap, §3.3). ' + TAG[0] + 'After a siege '
                'of Argungu Sokoto recognised the kingdom in practice, and a treaty with the Fulani recognised its independence (1867); the Kebbawa killed Emir '
                'Haliru of Gwandu (1860) and Sama\'ila won a string of victories against Gwandu (1883–1903). Ends with the British occupation (1902; WorldStatesmen), '
                'the treaty year of the protectorate (R3 a). The kingdom is known in this span also as the Argungu Emirate.',
                note_zh='经中断（1831—1849年：卡拉里死后凯比并入关杜）后，卡拉里之子亚库布·纳巴梅获准以附庸返回阿尔贡古，旋弃其效忠而自称凯比王（1849年；D4 a：同一王室与王号，中断18年，§3.3）。'
                + TAG[1] + '索科托围阿尔贡古不下后实际承认其王国，与富拉尼之条约承认其独立（1867年）；凯比人杀关杜埃米尔哈利鲁（1860年），萨马伊拉屡败关杜（1883—1903年）。1902年英国占领'
                '而止（WorldStatesmen），即保护国之条约年（R3 a）。此期亦称阿尔贡古埃米尔国。')],
    phases=[P(1516, 1561, 'Kanta\'s empire', '坎塔之帝国',
              'From Kanta\'s revolt against Songhai (1516): the victories over Songhai and Bornu, tribute from the Hausa states and Aïr, Surame and Birnin Kebbi, until '
              'Kanta\'s death (c. 1561).', '自坎塔叛桑海（1516年）起：胜桑海与博尔努，豪萨诸国与阿伊尔纳贡，苏拉梅与比尔宁凯比，至坎塔去世（约1561年）止。'),
            P(1561, 1715, 'Kebbi after Kanta', '坎塔之后之凯比',
              'From Kanta\'s death (c. 1561): the end of Hausa tribute and the loss of Aïr, Yauri\'s tribute, Agadez\'s conquest of Ader from Kebbi, until the revolt '
              'of Zamfara and Gobir (c. 1715).', '自坎塔去世（约1561年）起：豪萨不复纳贡，失阿伊尔，亚乌里纳贡，阿加德兹自凯比手中取阿德尔，至扎姆法拉与戈比尔之叛（约1715年）止。',
              long_=('the dated list runs on but records no turning point between Kanta\'s death and the revolt of Zamfara', '有年代之王表延续，然自坎塔之死至扎姆法拉之叛并无可定之转折')),
            P(1715, 1805, 'After the revolt of Zamfara', '扎姆法拉叛离之后',
              'From the defeat by Zamfara, Gobir and Agadez and the capture of Muhammadu dan Giwa (c. 1715): Kebbi a leading Hausa state of the second rank, until the '
              'fall of Birnin Kebbi to the jihad (1805).', '自败于扎姆法拉、戈比尔与阿加德兹而穆罕默德·丹·吉瓦被俘（约1715年）起：凯比为豪萨二等强国，至比尔宁凯比陷于圣战（1805年）止。'),
            P(1805, 1831, 'The war against Gwandu', '抗击关杜',
              'From the fall of Birnin Kebbi (1805): Muhammadu Hodi\'s alliance with Gobir, his war in the Zamfara valley, Karari\'s resistance at Argungu, until '
              'Karari\'s death (1831).', '自比尔宁凯比陷落（1805年）起：穆罕默德·霍迪与戈比尔结盟，于扎姆法拉河谷作战，卡拉里于阿尔贡古抵抗，至卡拉里战死（1831年）止。'),
            P(1849, 1902, 'Argungu', '阿尔贡古',
              'From Yakubu Nabame\'s revolt (1849): the wars with Gwandu and Sokoto, the treaty of 1867, Sama\'ila\'s victories, until the British occupation (1902).',
              '自亚库布·纳巴梅起事（1849年）起：与关杜及索科托之战，1867年之条约，萨马伊拉之胜，至英国占领（1902年）止。')],
    ratings={}, source=KEB_SRC, reason_en='S297 C040 add: the kingdom of Kebbi, with Argungu as a second span (D4 a)')
for p_ in (KAT, GOB, KEB):
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)
SRC[KAT], SRC[GOB], SRC[KEB] = KAT_SRC, GOB_SRC, KEB_SRC
ALL = (KANO, ZAZ, ZAM, KAT, GOB, KEB)

# relations
rel = next(x for x in d.t['relations'] if x['from_id'] == KANO and x['to_id'] == SOK and x['type'] == 'succeeded_by')
d.delete_relation(KANO, SOK, 'succeeded_by', rel['start'], reason='replaced: the city fell in 1807 (Britannica, WorldStatesmen)', source=SRC[KANO])
d.add_relation(KANO, SOK, 'succeeded_by', start='1807', certainty=C, source=SRC[KANO], note_en='Fulani jihad: the Kano Emirate under Sokoto',
               note_zh='富拉尼圣战：索科托治下之卡诺埃米尔国')
d.add_relation(KAT, SOK, 'succeeded_by', start='1806', certainty=C, source=KAT_SRC, note_en='Fulani jihad: the Katsina Emirate under Sokoto',
               note_zh='富拉尼圣战：索科托治下之卡齐纳埃米尔国')
d.add_relation(ZAM, SOK, 'succeeded_by', start='1804', certainty=PR, source=SRC[ZAM], note_en='Abarshi joined the jihad; the kings at Anka within the caliphate (D1 a)',
               note_zh='阿巴尔希加入圣战；安卡之王处哈里发国内（D1 a）')
d.add_relation(KEB, SG, 'split_from', start='1516', certainty=C, source=KEB_SRC, note_en='Kanta\'s revolt against the Dendi-fari (Tarikh al-Sudan)',
               note_zh='坎塔叛登迪法里（《苏丹史》）')

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[KANO] = d.rephase(KANO, [
    P(999, 1349, 'The early kings of Kano', '卡诺早期诸王',
      'From Bagauda (999, the Kano Chronicle): the walls begun under Gijimasu, wars with the old cult centre at Santolo, Naguji\'s land tax, Tsamiya\'s '
      'destruction of the Cibiri shrine, until Yaji\'s accession (1349).', '自巴高达（999年，《卡诺编年史》）起：吉吉马苏始筑城墙，与桑托洛旧祀中心交战，纳古吉之田赋，察米亚毁奇比里神祠，'
      '至亚吉即位（1349年）止。', long_=('the kings before the 14th century are known only from the Chronicle and the Song of Bagauda, with no datable turning point',
                                         '14世纪以前诸王仅见于《编年史》与《巴高达之歌》，无可定之转折')),
    P(1349, 1462, 'Islam and Bornu', '伊斯兰与博尔努',
      'From Yaji\'s accession (1349): the Wangara Muslims and the fall of Santolo, Kanajeji\'s armoured cavalry, the Kanuri scholars of Uthman Kalnama, '
      'tribute to Bornu and the kola road to Gonja, until Rumfa\'s accession (1462).', '自亚吉即位（1349年）起：万加拉穆斯林与桑托洛之陷，卡纳杰吉之甲骑，奥斯曼·卡尔纳马之卡努里学者，'
      '向博尔努纳贡与通贡贾之可乐果之路，至伦法即位（1462年）止。'),
    P(1462, 1564, 'Rumfa and Kisoki', '伦法与基索基',
      'From Muhammad Rumfa\'s accession (1462): the palace, the Kurmi market and the council of nine, al-Maghili\'s letter (1492), the wars with Katsina, '
      'Kisoki\'s campaigns, until Kisoki\'s death (1564).', '自穆罕默德·伦法即位（1462年）起：王宫、库尔米市场与九人议事会，马吉利之书（1492年），与卡齐纳之战，基索基之征伐，'
      '至基索基去世（1564年）止。'),
    P(1564, 1702, 'Under Bornu and Kwararafa', '博尔努与夸拉拉法之下',
      'From Kisoki\'s death (1564): short reigns, Kutumbi\'s rule, the Jukun attacks that entered the city (1653, 1671), Katsina overtaking Kano, until '
      'Muhammad Sharefa\'s accession (1702).', '自基索基去世（1564年）起：诸王在位短促，库通比之治，朱昆人两度攻入城中（1653、1671年），卡齐纳超越卡诺，至穆罕默德·沙雷法即位'
      '（1702年）止。'),
    P(1702, 1807, 'The Fulani clans and the jihad', '富拉尼诸氏与圣战',
      'From Sharefa\'s accession (1702): wars with the Fulani clans, renewed tribute to Bornu, Babba Zaki\'s cavalry, until the capture of Kano by the jihad '
      '(1807).', '自沙雷法即位（1702年）起：与富拉尼诸氏之战，再向博尔努纳贡，巴巴·扎基之骑兵，至圣战军攻取卡诺（1807年）止。')],
    source=SRC[KANO], reason='re-phased (§1a)')
PH[ZAZ] = d.rephase(ZAZ, [
    P(1010, 1505, 'The early kings of Zazzau', '扎造早期诸王',
      'From Gunguma (1010, the regnal list): the kings at Turunku known by name only, Islam brought c. 1456, until the first dated reign, Rabon Bawa\'s (1505).',
      '自贡古马（1010年，王表）起：图伦库诸王仅有其名，约1456年伊斯兰传入，至首个有年代之在位——拉邦·巴瓦（1505年）止。',
      long_=('the regnal list has no dates before 1505', '王表1505年以前无年代')),
    P(1505, 1576, 'Bakwa Turunku and the founding of Zaria', '巴克瓦·图伦库与扎里亚之建',
      'From Rabon Bawa (1505): the reigns of Bakwa Turunku, who founded Zaria (1536), and her successors Ibrahimu and Karama, until Karama\'s death (1576).',
      '自拉邦·巴瓦（1505年）起：巴克瓦·图伦库建扎里亚（1536年）及其继任者易卜拉希姆与卡拉马，至卡拉马去世（1576年）止。'),
    P(1576, 1610, 'The age of Amina', '阿米娜时代',
      'From Karama\'s death (1576): the campaigns tradition gives to Amina to Nupe and Kwararafa, the walls of Amina, the capital at Zaria, until her death in '
      'battle by tradition (1610).', '自卡拉马去世（1576年）起：传说归于阿米娜之南征努佩与夸拉拉法，阿米娜城墙，定都扎里亚，至传说中其战死（1610年）止。'),
    P(1610, 1710, 'The Bako kings', '巴科诸王',
      'From the end of Amina\'s campaigns (1610): the reigns of the Bako kings, tribute to Bornu and Kwararafa, until the accession of Bako (1710, Stewart); '
      'from 1696 WorldStatesmen gives a different succession.', '自阿米娜征战结束（1610年）起：巴科诸王在位，向博尔努与夸拉拉法纳贡，至巴科即位（1710年，斯图尔特）止；1696年起'
      'WorldStatesmen所载继承不同。'),
    P(1710, 1808, 'The eighteenth century and the jihad', '18世纪与圣战',
      'From the accession of Bako (1710): a succession recorded differently by Stewart and WorldStatesmen, the slave trade to Kano and Katsina, until the capture '
      'of Zaria by the jihad (1808).', '自巴科即位（1710年）起：斯图尔特与WorldStatesmen所载继承不同，向卡诺与卡齐纳输送奴隶，至圣战军攻取扎里亚（1808年）止。')],
    source=SRC[ZAZ], reason='re-phased (§1a)')
PH[ZAM] = d.rephase(ZAM, [
    P(1290, 1500, 'The kings of Dutsi', '杜茨诸王',
      'From Dakka (before 1300): the legendary kings of Dutsi, Bakurukuru (c. 1300), until the move to the Gagare and the building of Birnin Zamfara (early '
      '16th century, Amadu).', '自达卡（1300年以前）起：杜茨之传说诸王，巴库鲁库鲁（约1300年），至迁往加加雷河畔并建比尔宁扎姆法拉（16世纪初，阿马杜）止。',
      long_=('the kings of Dutsi are tradition without dates', '杜茨诸王为无年代之传说')),
    P(1500, 1715, 'Birnin Zamfara under Kebbi', '凯比治下之比尔宁扎姆法拉',
      'From the building of Birnin Zamfara (early 16th century): the campaign to Yauri, subjection to Kanta and his successors, Leo Africanus\'s "Zanfara", '
      'until the revolt against Kebbi (c. 1715).', '自建比尔宁扎姆法拉（16世纪初）起：远征亚乌里，臣于坎塔及其继任者，利奥·阿非利加努斯之“赞法拉”，至叛凯比（约1715年）止。',
      long_=('the kings of the 16th and 17th centuries are names without dates', '16—17世纪诸王有名无年')),
    P(1715, 1762, 'The revolt against Kebbi', '叛凯比之后',
      'From the revolt against Kebbi with Gobir and Agadez (c. 1715): Zamfara a first-rate power, the Gobirawa settling on its land, until Babari\'s sack of '
      'Birnin Zamfara (1762).', '自与戈比尔、阿加德兹共叛凯比（约1715年）起：扎姆法拉跻身一等强国，戈比尔人定居其地，至巴巴里洗劫比尔宁扎姆法拉（1762年）止。'),
    P(1762, 1804, 'Kiawa', '基亚瓦',
      'From the sack of Birnin Zamfara (1762): Mairoki\'s refuge at Kiawa, Bawa Jan Gwarzo\'s long siege, the death of Sarkin Gobir Yakubu before Kiawa (1801), '
      'until Abarshi joined the jihad (1804).', '自比尔宁扎姆法拉被劫（1762年）起：迈罗基避居基亚瓦，巴瓦·詹·瓜尔佐久围，戈比尔王亚库布死于基亚瓦城下（1801年），至阿巴尔希加入圣战'
      '（1804年）止。')],
    source=SRC[ZAM], reason='re-phased (§1a)')
for p_ in (KAT, GOB, KEB):
    PH[p_] = [x['phase_id'] for x in sorted(d.phases(p_), key=lambda p: int(p['start']))]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = 0
SK = 'title.sarkin'
def chk(pid_, rid, s, e, cert, nen, nzh, sp=CI, ep=CI, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, title_id=SK,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, sp=CI, ep=CI, role='monarch', src=None, **f):
    global N_ADD
    d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=SK, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1

# --- Kano: 44 legacy rows (enwiki list after Stewart 2006, the Kano Chronicle; WorldStatesmen from 1670; Britannica for Rumfa)
assert len(d.rulers(KANO)) == 44, len(d.rulers(KANO))
KL, KLZ = 'enwiki list (Stewart)', '英文维基王表（斯图尔特）'
KANOR = [  # rid, start, end, certainty, en, zh, extra fields
    ('R007445', 999, 1063, DI, 'December 998 – January 1063; first king by the Kano Chronicle and the Song of Bagauda', '998年12月—1063年1月；据《卡诺编年史》与《巴高达之歌》为首位国王', dict(alt_name_en='Yakano', alt_name_zh='亚卡诺')),
    ('R007446', 1063, 1095, DI, '1063–1095; son of Bagauda, died at Sheme', '1063—1095年；巴高达之子，卒于谢梅', dict(alt_name_en='Warisis', alt_name_zh='瓦里西斯')),
    ('R007447', 1095, 1133, DI, 'January 1095 – November 1133 (the article has 1095–1134); began the city walls', '1095年1月—1133年11月（条目正文作1095—1134年）；始筑城墙', dict(alt_name_en='Gajemasu', alt_name_zh='加杰马苏')),
    ('R007448', 1133, 1135, DI, '1133–1135, jointly with his twin Gawata', '1133—1135年，与孪生兄弟加瓦塔共治', {}),
    ('R007449', 1133, 1135, DI, '1133–1135, jointly with his twin Nawata', '1133—1135年，与孪生兄弟纳瓦塔共治', {}),
    ('R007450', 1135, 1193, DI, '1135–1193 (the article has 1136–1194); "Yusa (or Tsaraki)"', '1135—1193年（条目正文作1136—1194年）；“尤萨（或察拉基）”', dict(alt_name_en='Yusa', alt_name_zh='尤萨')),
    ('R007451', 1193, 1247, DI, '1193–1247; first to collect a land tax (Chronicle)', '1193—1247年；首征田赋（《编年史》）', {}),
    ('R007452', 1247, 1290, DI, '1247–1290; deposed after his blinding (Chronicle)', '1247—1290年；失明后被废（《编年史》）', dict(alt_name_en='Guguwa', alt_name_zh='古古瓦')),
    ('R007453', 1290, 1306, DI, '1290–1306 (the article has 1290–1307)', '1290—1306年（条目正文作1290—1307年）', {}),
    ('R007454', 1306, 1342, DI, '1306–1342 (the article has 1307–1343); destroyed the Cibiri shrine', '1306—1342年（条目正文作1307—1343年）；毁奇比里神祠', dict(alt_name_en='Barandamasu', alt_name_zh='巴兰达马苏')),
    ('R007455', 1342, 1349, DI, '1342–1349 (the article has 1343–1349); the first Muslim name in the list', '1342—1349年（条目正文作1343—1349年）；王表中首个穆斯林名', {}),
    ('R007456', 1349, 1385, PR, 'March 1349 – February 1385; received the Wangara and took Santolo', '1349年3月—1385年2月；接纳万加拉人并取桑托洛', dict(alt_name_en='Ali Yaji', alt_name_zh='阿里·亚吉')),
    ('R007457', 1385, 1389, PR, 'February 1385 – December 1389', '1385年2月—1389年12月', {}),
    ('R007458', 1389, 1409, PR, 'December 1389 – May 1409 (the article has 1390–1410)', '1389年12月—1409年5月（条目正文作1390—1410年）', dict(alt_name_en='Kanajeji', alt_name_zh='卡纳杰吉')),
    ('R007459', 1409, 1421, PR, 'May 1409 – January 1421 (the article has 1410–1421); resigned and went to Bornu', '1409年5月—1421年1月（条目正文作1410—1421年）；逊位赴博尔努', {}),
    ('R007460', 1421, 1437, PR, 'January 1421 – January 1437 (the article has 1421–1438)', '1421年1月—1437年1月（条目正文作1421—1438年）', {}),
    ('R007461', 1437, 1452, PR, 'January 1437 – January 1452; "the first in Hausaland to give Bornu tribute"', '1437年1月—1452年1月；“豪萨首个向博尔努纳贡者”', {}),
    ('R007462', 1452, 1452, PR, 'January 1452, one night (a full reign however short)', '1452年1月，仅一夜（在位虽短亦录）', {}),
    ('R007463', 1452, 1452, PR, 'January – February 1452', '1452年1月—2月', {}),
    ('R007464', 1452, 1462, PR, 'February 1452 – September 1462', '1452年2月—1462年9月', {}),
    ('R007465', 1462, 1498, C, 'September 1462 – August 1498; Britannica 1463–99; al-Maghili\'s letter (1492) names him', '1462年9月—1498年8月；不列颠百科作1463—1499年；马吉利之书（1492年）提及其名', dict(alt_name_en='Muhammadu Rumfa', alt_name_zh='穆罕默杜·伦法')),
    ('R007466', 1498, 1508, PR, 'August 1498 – May 1508', '1498年8月—1508年5月', {}),
    ('R007467', 1508, 1564, PR, 'May 1508 – August 1564', '1508年5月—1564年8月', {}),
    ('R007468', 1564, 1565, PR, 'August 1564 – January 1565', '1564年8月—1565年1月', {}),
    ('R007469', 1565, 1565, PR, 'January – March 1565', '1565年1月—3月', {}),
    ('R007470', 1565, 1572, PR, 'March 1565 – May 1572', '1565年3月—1572年5月', {}),
    ('R007471', 1572, 1582, PR, 'May 1572 – January 1582', '1572年5月—1582年1月', {}),
    ('R007472', 1582, 1617, PR, 'January 1582 – December 1617', '1582年1月—1617年12月', {}),
    ('R007473', 1617, 1622, PR, 'December 1617 – November 1622', '1617年12月—1622年11月', {}),
    ('R007474', 1622, 1648, PR, 'November 1622 – January 1648 (infobox 1623–1648)', '1622年11月—1648年1月（信息框作1623—1648年）', dict(alt_name_en='Muhammadu el-Kutumbi', alt_name_zh='穆罕默杜·库通比')),
    ('R007475', 1648, 1649, PR, 'January 1648 – January 1649', '1648年1月—1649年1月', {}),
    ('R007476', 1649, 1650, PR, 'January 1649 – December 1650', '1649年1月—1650年12月', dict(name_en='Shekarau II', name_zh='谢卡劳二世', alt_name_en='Shekkarau II', alt_name_zh='谢卡劳二世')),
    ('R007477', 1650, 1651, PR, 'December 1650 – December 1651 (first reign)', '1650年12月—1651年12月（第一次在位）', {}),
    ('R007478', 1651, 1651, PR, 'December 1651', '1651年12月', {}),
    ('R007479', 1651, 1659, PR, 'December 1651 – September 1659 (restored)', '1651年12月—1659年9月（复位）', {}),
    ('R007480', 1659, 1670, PR, 'September 1659 – 1670', '1659年9月—1670年', {}),
    ('R007481', 1670, 1702, C, '1670 – May 1702; WorldStatesmen the same (Muhamman Dadi dan Bawa)', '1670—1702年5月；WorldStatesmen同（穆罕曼·达迪·丹·巴瓦）', {}),
    ('R007482', 1702, 1730, C, 'May 1702 – July 1730; WorldStatesmen the same', '1702年5月—1730年7月；WorldStatesmen同', {}),
    ('R007483', 1730, 1743, C, 'July 1730 – February 1743; WorldStatesmen the same', '1730年7月—1743年2月；WorldStatesmen同', {}),
    ('R007484', 1743, 1752, PR, 'February 1743 – May 1752; WorldStatesmen to May 1753', '1743年2月—1752年5月；WorldStatesmen作至1753年5月', {}),
    ('R007485', 1752, 1768, PR, 'May 1752 – May 1768; WorldStatesmen from May 1753', '1752年5月—1768年5月；WorldStatesmen作1753年5月起', {}),
    ('R007486', 1768, 1776, C, 'May 1768 – February 1776; WorldStatesmen the same', '1768年5月—1776年2月；WorldStatesmen同', {}),
    ('R007487', 1776, 1780, C, 'February 1776 – December 1780; WorldStatesmen the same', '1776年2月—1780年12月；WorldStatesmen同', {}),
    ('R007488', 1780, 1807, C, 'December 1780 – March 1807; WorldStatesmen December 1781 – March 1807; fled when Kano fell and was killed at Burum-Burum (1807)',
     '1780年12月—1807年3月；WorldStatesmen作1781年12月—1807年3月；卡诺陷落时出逃，死于布鲁姆-布鲁姆（1807年）', {})]
for rid, s, e, cert, en, zh, kw in KANOR:
    sp, ep = (CI, CI) if s < 1349 else (EX, EX)
    chk(KANO, rid, s, e, cert, f'{KL} {en}', f'{KLZ}{zh}', sp=sp, ep=ep, **kw)

# --- Zazzau: 41 legacy rows (enwiki "Kingdom of Zazzau" after Stewart 1989; WorldStatesmen from 1696, a different succession)
assert len(d.rulers(ZAZ)) == 41, len(d.rulers(ZAZ))
ZL, ZLZ = 'enwiki "Kingdom of Zazzau" list (Stewart 1989)', '英文维基《扎造王国》王表（斯图尔特1989年）'
ZALT = {'R007596': ('Monan Abu', '莫南·阿布'), 'R007597': ('Gidan Dan Masukanan', '吉丹·丹·马苏卡南'), 'R007598': ('Nohir', '诺希尔'), 'R007599': ('Kawanissa', '卡瓦尼萨'),
        'R007607': ('Bako Mahama Gadi', '巴科·马哈马·加迪'), 'R007609': ('Bako Abdaku', '巴科·阿卜达库'), 'R007610': ('Bako Burema', '巴科·布雷马'), 'R007613': ('Bako Burema', '巴科·布雷马'),
        'R007621': ('Bako Ishaq', '巴科·伊斯哈克'), 'R007629': ('Yakuba', '亚库巴'), 'R007633': ('Ishaq Jatau', '伊斯哈克·贾陶'), 'R007634': ('Muhammad Makau', '穆罕默德·马考')}
ZNOTE = {'R007594': ('the founder by the regnal list (c. 1010); his successors to Sukana are listed without dates; the floruit year', '据王表为建国者（约1010年）；其后至苏卡纳诸王无年代；取在位可考年份'),
         'R007595': ('reigned until 1505; the start is unknown', '在位至1505年；始年不详'),
         'R007600': ('1536–1539; founded Zaria (1536); her gender is disputed; the list of the Amina tradition has c. 1536 – c. 1566', '1536—1539年；建扎里亚（1536年）；其性别有争议；阿米娜传说之王表作约1536—约1566年'),
         'R007603': ('1576–1578; Amina, by tradition ruler of her conquests from 1576 to 1610, is not in the regnal lists and is not entered', '1576—1578年；传说1576—1610年统治其所征之地之阿米娜不见于王表，不录'),
         'R007608': ('1611, one day (a full reign however short)', '1611年，仅一日（在位虽短亦录）'),
         'R007634': ('1802 – December 1808 (the list ends his reign in 1804); WorldStatesmen November 1806 – 31 December 1808; fled to Zuba when Zaria fell and kept the title',
                     '1802—1808年12月（王表止于1804年）；WorldStatesmen作1806年11月—1808年12月31日；扎里亚陷落时逃往祖巴而保留王号')}
for r_ in sorted(d.rulers(ZAZ), key=lambda x: (int(x['start']), x['ruler_id'])):
    rid, s, e = r_['ruler_id'], int(r_['start']), int(r_['end'])
    kw = {}
    if rid in ZALT:
        kw = dict(alt_name_en=ZALT[rid][0], alt_name_zh=ZALT[rid][1])
    xen, xzh = ZNOTE.get(rid, ('', ''))
    if rid == 'R007594':
        chk(ZAZ, rid, 1010, 1010, DI, f'{ZL}: {xen}', f'{ZLZ}：{xzh}', sp=CI, ep=FL, **kw)
    elif rid == 'R007595':
        chk(ZAZ, rid, '', 1505, DI, f'{ZL}: {xen}', f'{ZLZ}：{xzh}', sp=UN, ep=EX, **kw)
    elif rid == 'R007634':
        chk(ZAZ, rid, 1802, 1808, DI, f'{ZL}: {xen}', f'{ZLZ}：{xzh}', sp=EX, ep=EX, **kw)
    else:
        cert = PR if s < 1696 else DI
        ws = '' if s < 1696 else '; WorldStatesmen gives a different succession for 1696–1808'
        wsz = '' if s < 1696 else '；WorldStatesmen所载1696—1808年之继承不同'
        en = f'{ZL} {s}–{e}' + (f'; {xen}' if xen else '') + ws
        zh = f'{ZLZ}{s}—{e}年' + (f'；{xzh}' if xzh else '') + wsz
        chk(ZAZ, rid, s, e, cert, en, zh, sp=EX, ep=EX, **kw)

# --- Zamfara: 7 legacy rows kept (enwiki after Hogben and Kirk-Greene; WorldStatesmen 1715–1764), 5 added; the 7 rows after 1804 deleted (D1 a)
assert len(d.rulers(ZAM)) == 7, len(d.rulers(ZAM))
HK, HKZ = 'enwiki list (Hogben and Kirk-Greene, from Sarkin Zamfara Muhammadu Fari)', '英文维基王表（霍格本与柯克-格林，得自扎姆法拉王穆罕默杜·法里）'
chk(ZAM, 'R010277', 1300, 1300, DI, f'{HK}: the seventh king, "c. 1300"; the floruit year', f'{HKZ}：第七位国王，“约1300年”；取在位可考年份', sp=CI, ep=FL)
chk(ZAM, 'R010278', 1550, 1550, DI, f'{HK}: "c. 1550", twin of Burum II; the floruit year', f'{HKZ}：“约1550年”，布鲁姆二世之孪生兄弟；取在位可考年份', sp=CI, ep=FL)
chk(ZAM, 'R010279', 1550, 1550, DI, f'{HK}: "c. 1550", twin of Burum I; the floruit year', f'{HKZ}：“约1550年”，布鲁姆一世之孪生兄弟；取在位可考年份', sp=CI, ep=FL)
chk(ZAM, 'R010280', 1625, 1625, DI, f'{HK}: "c. 1625"; the floruit year; the kings after him have Muslim names', f'{HKZ}：“约1625年”；取在位可考年份；其后诸王用穆斯林名', sp=CI, ep=FL,
    alt_name_en='Zaudai', alt_name_zh='扎乌代')
chk(ZAM, 'R010281', 1715, 1715, PR, f'{HK}: "c. 1715"; WorldStatesmen "1715?" (Babba dan Muhammadu na Makaka); led the revolt against Kebbi; the floruit year',
    f'{HKZ}：“约1715年”；WorldStatesmen作“1715年？”（巴巴·丹·穆罕默杜·纳·马卡卡）；领导叛凯比；取在位可考年份', sp=CI, ep=FL)
add(ZAM, 'Faskare', '法斯卡雷', '', 1734, DI, f'WorldStatesmen: reigned until 1734 (Faskare dan Ya\'qubu); {HK} "Falkari (or Fashane)"; the start is unknown',
    f'WorldStatesmen：在位至1734年（法斯卡雷·丹·亚古布）；{HKZ}作“法尔卡里（或法沙内）”；始年不详', sp=UN, ep=EX, alt_name_en='Falkari', alt_name_zh='法尔卡里')
chk(ZAM, 'R010282', 1734, 1734, PR, f'{HK}: "c. 1734"; WorldStatesmen 1734 (Babba dan Jirau)', f'{HKZ}：“约1734年”；WorldStatesmen作1734年（巴巴·丹·吉劳）', sp=EX, ep=EX)
for en, zh, s, e, nen, nzh, kw in [
        ('Ya\'qubu II', '亚古布二世', 1734, 1739, 'WorldStatesmen 1734–1739 (Ya\'qubu dan Faskare); in the enwiki list Yakubu II, who moved "from Birnin Lalle to Zamfara"',
         'WorldStatesmen作1734—1739年（亚古布·丹·法斯卡雷）；英文维基王表作亚库布二世，“自比尔宁拉莱迁至扎姆法拉”', dict(alt_name_en='Yakubu II', alt_name_zh='亚库布二世')),
        ('Gigama', '吉加马', 1739, 1741, 'WorldStatesmen 1739–1741 (Gigama dan Ya\'qubu); not in the enwiki list', 'WorldStatesmen作1739—1741年（吉加马·丹·亚古布）；英文维基王表无', {}),
        ('Malo', '马洛', 1741, 1748, 'WorldStatesmen 1741–1748 (Malo dan Ya\'qubu); not in the enwiki list', 'WorldStatesmen作1741—1748年（马洛·丹·亚古布）；英文维基王表无', {}),
        ('Gado', '加多', 1748, 1754, 'WorldStatesmen 1748–1754 (Gado dan Gigama); not in the enwiki list', 'WorldStatesmen作1748—1754年（加多·丹·吉加马）；英文维基王表无', {})]:
    add(ZAM, en, zh, s, e, DI, nen, nzh, sp=EX, ep=EX, **kw)
chk(ZAM, 'R010283', 1754, 1764, PR, f'{HK} "c. 1756"; WorldStatesmen 1754–1764 (Maroki dan Malo); lost Birnin Zamfara to Gobir (1762) and held out at Kiawa, where '
    'Bawa Jan Gwarzo took him after a long siege (Bello); the end follows WorldStatesmen; the kings at Kiawa after him are not known before 1804',
    f'{HKZ}作“约1756年”；WorldStatesmen作1754—1764年（马罗基·丹·马洛）；失比尔宁扎姆法拉于戈比尔（1762年），据守基亚瓦，久围后为巴瓦·詹·瓜尔佐所获（贝洛）；止年依WorldStatesmen；'
    '其后基亚瓦诸王1804年以前不详', sp=EX, ep=EX, name_en='Mairoki', name_zh='迈罗基', alt_name_en='Maroki', alt_name_zh='马罗基')

# --- Katsina (new): enwiki list after Hogben (the Muslim years given as two Christian years: the first is entered); WorldStatesmen from 1684
HG, HGZ = 'enwiki list (Hogben)', '英文维基王表（霍格本）'
KATR = [('Muhammadu Korau', '穆罕默德·科劳', 1492, 1541, DI, '1492/3 – 1541/2; the first Muslim king; al-Maghili visited him (1493); the Katsina Chronicle has c. 1445–1495, Britannica "late 15th century"',
         '1492/3—1541/2年；首位穆斯林国王；马吉利来访（1493年）；《卡齐纳编年史》作约1445—1495年，不列颠百科作“15世纪末”', dict(alt_name_en='Korau', alt_name_zh='科劳')),
        ('Ibrahim Sura', '易卜拉欣·苏拉', 1541, 1543, DI, '1541/2 – 1543/4; likely from Mali; the article\'s text has 1493–1499 (Amadu)', '1541/2—1543/4年；或来自马里；条目正文作1493—1499年（阿马杜）', {}),
        ('Ali Murabus', '阿里·穆拉布斯', 1543, 1568, PR, '1543/4 – 1568/9; "the marabout", builder of the outer walls; Karfata (1554) in his reign', '1543/4—1568/9年；“马拉布特”，外城墙之建造者；卡尔法塔之战（1554年）在其时', {}),
        ('Muhammadu Toya Rero', '穆罕默德·托亚·雷罗', 1568, 1572, PR, '1568/9 – 1572/3', '1568/9—1572/3年', {}),
        ('Aliyu Karya Giwa', '阿利尤·卡尔亚·吉瓦', 1572, 1585, PR, '1572/3 – 1585; "elephant slayer"; an eclipse of the sun in his reign', '1572/3—1585年；“屠象者”；在位时有日食', {}),
        ('Usman Tsagarana', '乌斯曼·察加拉纳', 1585, 1589, PR, '1585 – 1589/90', '1585—1589/90年', {}),
        ('Aliyu Jan Hazo', '阿利尤·詹·哈佐', 1589, 1595, PR, '1589/90 – 1595/6', '1589/90—1595/6年', {}),
        ('Muhammadu Mai-sa-maza-gudu', '穆罕默德·迈萨马扎古杜', 1595, 1612, PR, '1595/6 – 1612/3; "the putter of men to flight"', '1595/6—1612/3年；“使人奔逃者”', {}),
        ('Aliyu Jan Hazo II', '阿利尤·詹·哈佐二世', 1612, 1614, PR, '1612/3 – 1614/5', '1612/3—1614/5年', {}),
        ('Maje Ibrahim', '马杰·易卜拉欣', 1614, 1631, PR, '1614/5 – 1631/2', '1614/5—1631/2年', {}),
        ('Abdulkarim', '阿卜杜勒卡里姆', 1631, 1634, PR, '1631/2 – 1634/5', '1631/2—1634/5年', {}),
        ('Ashafa', '阿沙法', 1634, 1634, PR, '1634/5', '1634/5年', {}),
        ('Ibrahim Gamda', '易卜拉欣·甘达', 1634, 1644, PR, '1634/5 – 1644/5', '1634/5—1644/5年', {}),
        ('Muhammad Wari', '穆罕默德·瓦里', 1644, 1655, PR, '1644/5 – 1655/6; son of Abdulkarim', '1644/5—1655/6年；阿卜杜勒卡里姆之子', {}),
        ('Sulaiman', '苏莱曼', 1655, 1667, PR, '1655/6 – 1667/8', '1655/6—1667/8年', {}),
        ('Usman Na yi Nawa', '乌斯曼·纳伊纳瓦', 1667, 1684, PR, '1667/8 – 1684/5; son of Tsagarana', '1667/8—1684/5年；察加拉纳之子', {})]
for en, zh, s, e, cert, nen, nzh, kw in KATR:
    add(KAT, en, zh, s, e, cert, f'{HG} {nen}', f'{HGZ}{nzh}', sp=CI, ep=CI, **kw)
for en, zh, s, e, nen, nzh, kw in [
        ('Muhammadu Toya Rero II', '穆罕默德·托亚·雷罗二世', 1684, 1701, '1684/5 – 1701/2; WorldStatesmen 1684–1701', '1684/5—1701/2年；WorldStatesmen作1684—1701年', {}),
        ('Muhammadu Wari II', '穆罕默德·瓦里二世', 1701, 1704, '1701/2 – 1704/5; WorldStatesmen 1701–1704 (Wari II Yanka Dari)', '1701/2—1704/5年；WorldStatesmen作1701—1704年（瓦里二世·扬卡·达里）', {}),
        ('Uban Yari', '乌班·亚里', 1704, 1706, '1704/5 – 1706/7; WorldStatesmen 1704–1706; also called Muhammadu dan Wari', '1704/5—1706/7年；WorldStatesmen作1704—1706年；又称穆罕默杜·丹·瓦里', dict(alt_name_en='Muhammadu dan Wari', alt_name_zh='穆罕默杜·丹·瓦里')),
        ('Karya Giwa II', '卡尔亚·吉瓦二世', 1706, 1715, '1706/7 – 1715/6; WorldStatesmen 1706–1715', '1706/7—1715/6年；WorldStatesmen作1706—1715年', {}),
        ('Jan Hazo III', '詹·哈佐三世', 1715, 1728, '1715/6 – 1728/9; WorldStatesmen 1715–1728', '1715/6—1728/9年；WorldStatesmen作1715—1728年', {}),
        ('Tsagarana Hassan', '察加拉纳·哈桑', 1728, 1740, '1728/9 – 1740/1; WorldStatesmen 1728–1740', '1728/9—1740/1年；WorldStatesmen作1728—1740年', {}),
        ('Muhammadu Kabiya', '穆罕默德·卡比亚', 1740, 1750, '1740/1 – 1750/1; WorldStatesmen 1740–1750; "Mai-kere"', '1740/1—1750/1年；WorldStatesmen作1740—1750年；“迈凯雷”', {}),
        ('Tsagarana Yahya', '察加拉纳·叶海亚', 1750, 1751, '1750/1 – 1751/2; WorldStatesmen 1750–1751', '1750/1—1751/2年；WorldStatesmen作1750—1751年', {}),
        ('Karya Giwa III', '卡尔亚·吉瓦三世', 1751, 1758, '1751/2 – 1758/9; WorldStatesmen 1751–1758', '1751/2—1758/9年；WorldStatesmen作1751—1758年', {}),
        ('Muhammadu Wari III', '穆罕默德·瓦里三世', 1758, 1767, '1758/9 – 1767/8; WorldStatesmen 1758–1767', '1758/9—1767/8年；WorldStatesmen作1758—1767年', {}),
        ('Karya Giwa IV', '卡尔亚·吉瓦四世', 1767, 1784, '1767/8 – 1784/5; WorldStatesmen 1767–1784', '1767/8—1784/5年；WorldStatesmen作1767—1784年', {}),
        ('Agwaragi', '阿格瓦拉吉', 1784, 1801, '1784/5 – 1801/2; WorldStatesmen 1784–1801; the last to send tribute to Bornu; took the sword of Yakubu of Gobir',
         '1784/5—1801/2年；WorldStatesmen作1784—1801年；末位向博尔努纳贡者；夺戈比尔亚库布之剑', {}),
        ('Tsagarana Gwozo', '察加拉纳·格沃佐', 1801, 1801, '1801/2; WorldStatesmen 1801', '1801/2年；WorldStatesmen作1801年', {}),
        ('Bawa dan Gima', '巴瓦·丹·吉马', 1801, 1804, '1801/2 – 1804/5; WorldStatesmen 1801–1804', '1801/2—1804/5年；WorldStatesmen作1801—1804年', {}),
        ('Mare Mawa Mahmudu', '马雷·马瓦·马赫穆杜', 1804, 1805, '1804/5 – 1805/6; WorldStatesmen 1804–1805; killed by Umaru Dallaji at Sabon Birni', '1804/5—1805/6年；WorldStatesmen作1804—1805年；为乌马鲁·达拉吉杀于萨邦比尔尼', {}),
        ('Magajin Halidu', '马加金·哈利杜', 1805, 1806, '1805/6; WorldStatesmen 1805 (died 1807); defeated at Dankama, he threw himself into a well, ending the Korau line at Katsina',
         '1805/6年；WorldStatesmen作1805年（卒于1807年）；败于丹卡马后投井，科劳一系于卡齐纳告终', {})]:
    add(KAT, en, zh, s, e, C if s >= 1684 else PR, f'{HG} {nen}', f'{HGZ}{nzh}', sp=EX, ep=EX, **kw)

# --- Gobir (new): WorldStatesmen from 1694; enwiki (Harris's Sokoto Gazetteer list; dates from Babari)
GW, GWZ = 'WorldStatesmen "Gobir"', 'WorldStatesmen“戈比尔”'
for en, zh, s, e, sp, ep, cert, nen, nzh, kw in [
        ('Muhammadu dan Ciroma', '穆罕默德·丹·奇罗马', 1694, 1720, EX, EX, PR, f'{GW} 1694–1720 (Muhammadu III); enwiki list "Muhammadu Dan Ciroma (c. 1715)"', f'{GWZ}作1694—1720年（穆罕默杜三世）；英文维基王表作“穆罕默杜·丹·奇罗马（约1715年）”', {}),
        ('Baciri VI', '巴奇里六世', 1720, '', EX, UN, DI, f'{GW} from 1720; the end and the next four kings (Muhamman Mai Gici, Akali, Arkal III, Muhammadu IV) are undated and not entered', f'{GWZ}作1720年起；止年与其后四王（穆罕曼·迈吉奇、阿卡利、阿尔卡勒三世、穆罕默杜四世）无年代，不录', {}),
        ('Uban Iche', '乌班·伊切', '', 1742, UN, EX, PR, f'{GW} to 1742 (son of Muhamman Mai Gici, successor of Soba, who is undated and not entered); murdered by his son Babari', f'{GWZ}作至1742年（穆罕曼·迈吉奇之子，继无年代之索巴，后者不录）；为其子巴巴里所杀', dict(alt_name_en='Ibn Ashe', alt_name_zh='伊本·阿谢')),
        ('Babari', '巴巴里', 1742, 1770, EX, EX, C, f'{GW} and enwiki 1742–1770; sacked Birnin Zamfara (1762) and built Alkalawa', f'{GWZ}与英文维基作1742—1770年；洗劫比尔宁扎姆法拉（1762年）并建阿尔卡拉瓦', {}),
        ('Dan Gudi', '丹·古迪', 1770, 1777, EX, EX, C, f'{GW} and enwiki 1770–1777', f'{GWZ}与英文维基作1770—1777年', {}),
        ('Gambai', '甘拜', 1777, 1777, EX, EX, C, f'{GW} and enwiki 1777', f'{GWZ}与英文维基作1777年', {}),
        ('Bawa Jan Gwarzo', '巴瓦·詹·瓜尔佐', 1777, 1795, EX, EX, C, f'{GW} and enwiki 1777–1795; invited Usman dan Fodio (1774, as prince or king) and besieged Kiawa', f'{GWZ}与英文维基作1777—1795年；招奥斯曼·丹·福迪奥（1774年）并围基亚瓦', {}),
        ('Yakuba', '亚库巴', 1795, 1801, EX, EX, C, f'{GW} and enwiki 1795–1801; killed storming the Zamfara fortress of Kiawa (enwiki "Yakubu (Gobir ruler)")', f'{GWZ}与英文维基作1795—1801年；攻扎姆法拉之基亚瓦寨时战死（英文维基《亚库布（戈比尔统治者）》）', dict(alt_name_en='Yakubu', alt_name_zh='亚库布')),
        ('Nafata', '纳法塔', 1801, 1803, EX, EX, C, f'{GW} and enwiki 1801–1803 (the article\'s text has 1797–98); restricted Usman dan Fodio\'s preaching', f'{GWZ}与英文维基作1801—1803年（条目正文作1797—1798年）；限制奥斯曼·丹·福迪奥传道', {}),
        ('Yunfa', '云法', 1803, 1808, EX, EX, C, f'{GW} 1803 – October 1808; enwiki 1803–1808; killed at the fall of Alkalawa', f'{GWZ}作1803—1808年10月；英文维基作1803—1808年；阿尔卡拉瓦陷落时战死', {}),
        ('Salihu', '萨利胡', 1810, 1814, EX, EX, PR, f'{GW} 1810–1814 (son of Ya\'quba)', f'{GWZ}作1810—1814年（亚古巴之子）', {}),
        ('Gwamki', '格万基', 1814, 1816, EX, EX, PR, f'{GW} 1814–1816 (son of Kura Gado)', f'{GWZ}作1814—1816年（库拉·加多之子）', {}),
        ('Ali dan Yakubu', '阿里·丹·亚库布', 1816, 1835, EX, EX, PR, f'{GW} 1816–1835; made a truce with Muhammad Bello (1830); killed at Gawakuke (9 March 1836, enwiki "Battle of Gawakuke")', f'{GWZ}作1816—1835年；与穆罕默德·贝洛议和（1830年）；战死于加瓦库凯（1836年3月9日，英文维基《加瓦库凯之战》）', {}),
        ('Jibon Tauba', '吉邦·陶巴', 1835, 1835, EX, EX, DI, f'{GW} 1835 (son of Ya\'quba)', f'{GWZ}作1835年（亚古巴之子）', {}),
        ('Baciri VII', '巴奇里七世', 1835, 1836, EX, EX, DI, f'{GW} 1835–1836 (son of Ya\'quba)', f'{GWZ}作1835—1836年（亚古巴之子）', {}),
        ('Mayaki', '马亚基', 1836, 1858, EX, EX, PR, f'{GW} 1836–1858; built Tsibiri with the help of the Katsina king of Maradi (enwiki, 1836)', f'{GWZ}作1836—1858年；得马拉迪之卡齐纳王相助建齐比里（英文维基，1836年）', {}),
        ('Bawa', '巴瓦', 1858, 1883, EX, EX, PR, f'{GW} 1858–1883 at Tsibiri (son of Gwamki)', f'{GWZ}作1858—1883年，驻齐比里（格万基之子）', {}),
        ('Ibrahimu', '易卜拉希穆', 1883, 1886, EX, EX, PR, f'{GW} 1883–1886 (first reign; at Sabon Birni he is Kasso)', f'{GWZ}作1883—1886年（第一次；于萨邦比尔尼称卡索）', {}),
        ('Maynassara Maji', '迈纳萨拉·马吉', 1886, 1889, EX, EX, PR, f'{GW} 1886–1889 (first reign)', f'{GWZ}作1886—1889年（第一次）', {}),
        ('Almu', '阿尔穆', 1889, 1890, EX, EX, PR, f'{GW} 1889–1890 (first reign; son of Mayaki)', f'{GWZ}作1889—1890年（第一次；马亚基之子）', {}),
        ('Ibrahimu', '易卜拉希穆', 1890, 1890, EX, EX, PR, f'{GW} 1890 (second reign)', f'{GWZ}作1890年（第二次）', {}),
        ('Maynassara Maji', '迈纳萨拉·马吉', 1890, 1894, EX, EX, PR, f'{GW} 1890–1894 (second reign)', f'{GWZ}作1890—1894年（第二次）', {}),
        ('Almu', '阿尔穆', 1894, 1897, EX, EX, PR, f'{GW} 1894–1897 (second reign)', f'{GWZ}作1894—1897年（第二次）', {}),
        ('Ibrahima na Mai Fura', '易卜拉希马·纳·迈富拉', 1897, 1898, EX, EX, PR, f'{GW} 1897 – April 1898 (son of Bawa)', f'{GWZ}作1897—1898年4月（巴瓦之子）', {}),
        ('Bakon Dare', '巴孔·达雷', 1898, 1899, EX, EX, PR, f'{GW} 1898 – January 1899', f'{GWZ}作1898—1899年1月', {}),
        ('Umaru Dacili', '乌马鲁·达奇利', 1899, 1900, EX, CI, PR, f'{GW} 1899–1904 (first reign); the end set at the partition (1900), after which he reigned under French rule', f'{GWZ}作1899—1904年（第一次）；止年取分割之年（1900年），其后于法国治下在位', {})]:
    add(GOB, en, zh, s, e, cert, nen, nzh, sp=sp, ep=ep, **kw)

# --- Kebbi (new): enwiki "Kingdom of Kebbi" and "Argungu Emirate" lists; WorldStatesmen from 1696
EL, ELZ = 'enwiki "Kingdom of Kebbi" list', '英文维基《凯比王国》王表'
for en, zh, s, e, sp, ep, cert, nen, nzh, kw in [
        ('Muhammadu Kanta', '穆罕默德·坎塔', 1516, 1561, EX, CI, C, f'{EL} 1516–1561 (Kanta Kotal); revolt 1516–17 in the Tarikh al-Sudan; Britannica death c. 1561, the article\'s text 1556; '
         'the Tarikh has a Kanta Kuta followed c. 1523 by Muhammad Kanta, one row here', f'{ELZ}作1516—1561年（坎塔·科塔勒）；《苏丹史》载1516—1517年起事；不列颠百科作约1561年卒，条目正文作1556年；《苏丹史》有坎塔·库塔，约1523年由穆罕默德·坎塔继之，此处合为一行',
         dict(alt_name_en='Kanta Kotal', alt_name_zh='坎塔·科塔勒')),
        ('Ahmadu I', '艾哈迈杜一世', 1561, 1596, CI, EX, PR, f'{EL} 1561–1596', f'{ELZ}作1561—1596年', {}),
        ('Dawuda', '达乌达', 1596, 1619, EX, EX, PR, f'{EL} 1596–1619', f'{ELZ}作1596—1619年', {}),
        ('Ibrahimu I', '易卜拉希穆一世', 1619, 1621, EX, EX, PR, f'{EL} 1619–1621', f'{ELZ}作1619—1621年', {}),
        ('Suleimanu I', '苏莱马努一世', 1621, 1636, EX, EX, PR, f'{EL} 1621–1636', f'{ELZ}作1621—1636年', {}),
        ('Muhammadu', '穆罕默杜', 1636, 1649, EX, EX, PR, f'{EL} 1636–1649', f'{ELZ}作1636—1649年', {}),
        ('Maliki dan Ibrahimu', '马利基·丹·易卜拉希穆', 1649, 1662, EX, EX, PR, f'{EL} 1649–1662', f'{ELZ}作1649—1662年', {}),
        ('Umarau Ciwa', '乌马劳·奇瓦', 1662, 1674, EX, EX, PR, f'{EL} 1662–1674', f'{ELZ}作1662—1674年', {}),
        ('Muhammadu Kaye', '穆罕默杜·卡耶', 1674, 1676, EX, EX, PR, f'{EL} 1674–1676', f'{ELZ}作1674—1676年', {}),
        ('Ibrahimu II', '易卜拉希穆二世', 1676, 1684, EX, EX, PR, f'{EL} 1676–1684', f'{ELZ}作1676—1684年', {}),
        ('Muhammadu na Sifawa', '穆罕默杜·纳·锡法瓦', 1684, 1686, EX, EX, PR, f'{EL} 1684–1686', f'{ELZ}作1684—1686年', {}),
        ('Ahmadu dan Amaru', '艾哈迈杜·丹·阿马鲁', 1686, 1696, EX, EX, PR, f'{EL} 1686–1696', f'{ELZ}作1686—1696年', {}),
        ('Tomo', '托莫', 1696, 1700, EX, EX, C, f'{EL} 1696–1700; WorldStatesmen the same', f'{ELZ}作1696—1700年；WorldStatesmen同', {}),
        ('Muhammadu dan Giwa', '穆罕默杜·丹·吉瓦', 1700, 1717, EX, EX, C, f'{EL} 1700–1717; WorldStatesmen the same; captured by Zamfara and Gobir (c. 1715)', f'{ELZ}作1700—1717年；WorldStatesmen同；约1715年为扎姆法拉与戈比尔所俘', {}),
        ('Samaila', '萨马伊拉', 1717, 1750, EX, EX, C, f'{EL} 1717–1750; WorldStatesmen the same (Muhammadu Isma\'ila Ta-Gandu)', f'{ELZ}作1717—1750年；WorldStatesmen同（穆罕默杜·伊斯玛伊拉·塔甘杜）', {}),
        ('Muhammadu dan Tagande', '穆罕默杜·丹·塔甘德', 1750, 1754, EX, EX, C, f'{EL} 1750–1754; WorldStatesmen the same', f'{ELZ}作1750—1754年；WorldStatesmen同', {}),
        ('Abdullahi Toga', '阿卜杜拉希·托加', 1754, 1775, EX, EX, C, f'{EL} 1754–1775; WorldStatesmen the same', f'{ELZ}作1754—1775年；WorldStatesmen同', {}),
        ('Suleimanu II', '苏莱马努二世', 1775, 1803, EX, EX, C, f'{EL} 1775–1803; WorldStatesmen the same (Sulemana)', f'{ELZ}作1775—1803年；WorldStatesmen同（苏莱马纳）', {}),
        ('Abubakar Ukar', '阿布巴卡尔·乌卡尔', 1803, 1803, EX, EX, C, f'{EL} 1803; WorldStatesmen the same', f'{ELZ}作1803年；WorldStatesmen同', {}),
        ('Muhammadu Hodi', '穆罕默杜·霍迪', 1803, 1826, EX, EX, C, f'{EL} 1803–1826 (Muhammadu Fodi); WorldStatesmen the same; driven from Birnin Kebbi (1805), fought on in the Zamfara valley',
         f'{ELZ}作1803—1826年（穆罕默杜·福迪）；WorldStatesmen同；1805年被逐出比尔宁凯比，于扎姆法拉河谷续战', dict(alt_name_en='Muhammadu Fodi', alt_name_zh='穆罕默杜·福迪')),
        ('Karari', '卡拉里', 1826, 1831, EX, EX, PR, f'{EL} "Samaila II" 1826–1827; enwiki "Argungu Emirate" Samaila (or Karari) 1827–1831; WorldStatesmen Karari Isma\'ila 1826–1831; killed at Galewa',
         f'{ELZ}作“萨马伊拉二世”1826—1827年；英文维基《阿尔贡古埃米尔国》作萨马伊拉（或卡拉里）1827—1831年；WorldStatesmen作卡拉里·伊斯玛伊拉1826—1831年；战死于加莱瓦', dict(alt_name_en='Samaila II', alt_name_zh='萨马伊拉二世'))]:
    add(KEB, en, zh, s, e, cert, nen, nzh, sp=sp, ep=ep, **kw)
AL, ALZ = 'enwiki "Argungu Emirate" list', '英文维基《阿尔贡古埃米尔国》王表'
for en, zh, s, e, ep, nen, nzh in [
        ('Yakubu Nabame', '亚库布·纳巴梅', 1849, 1854, EX, f'{AL} 1831–1854 (in exile 1831–1849); WorldStatesmen 1849–1854; killed by an arrow at Kibiari', f'{ALZ}作1831—1854年（1831—1849年流亡）；WorldStatesmen作1849—1854年；中箭死于基比亚里'),
        ('Yusufu Mainasara', '优素福·迈纳萨拉', 1854, 1859, EX, f'{AL} and WorldStatesmen 1854–1859; killed by Haliru, emir of Gwandu', f'{ALZ}与WorldStatesmen作1854—1859年；为关杜埃米尔哈利鲁所杀'),
        ('Muhammadu Ba Are', '穆罕默杜·巴阿雷', 1859, 1860, EX, f'{AL} and WorldStatesmen 1859–1860', f'{ALZ}与WorldStatesmen作1859—1860年'),
        ('Abdullahi Toga', '阿卜杜拉希·托加', 1860, 1883, EX, f'{AL} and WorldStatesmen 1860–1883 (son of Samaila)', f'{ALZ}与WorldStatesmen作1860—1883年（萨马伊拉之子）'),
        ('Sama\'ila', '萨马伊拉', 1883, 1902, CI, f'{AL} 1883 – September 1915 (Samaila II or Sama); WorldStatesmen the same; the end set at the British occupation (1902)', f'{ALZ}作1883—1915年9月（萨马伊拉二世或萨马）；WorldStatesmen同；止年取英国占领（1902年）')]:
    add(KEB, en, zh, s, e, C if en != 'Sama\'ila' else PR, nen, nzh, sp=EX, ep=ep)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in (KANO, ZAZ, ZAM):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {KANO: [(999, 1807)], ZAZ: [(1010, 1808)], ZAM: [(1290, 1804)], KAT: [(1492, 1806)], GOB: [(1450, 1808), (1810, 1900)], KEB: [(1516, 1831), (1849, 1902)]}
GOVN = ('The sarki chosen by the electors from the royal lineages and ruling through titled officials and a council (the sarauta system)',
        '萨尔基由选王者于王族诸支中推选，以有爵官员与议事会施政（萨劳塔制）')
for pid_, sps in SPANS.items():
    for s, e in sps:
        A(pid_, 'government_type', 'gov.mon.elective', '', s, e, *GOVN)
        A(pid_, 'language', 'lang.hausa', 'official', s, e, 'Hausa, the language of the court and the people', '豪萨语，朝廷与民间之语言', cert=C)
        A(pid_, 'ethnic_group', 'eth.hausa', 'ruling', s, e, 'Hausa ruling houses', '豪萨王室', cert=C)
# religion
A(KANO, 'religion', 'rel.hausa_animism', 'official', 999, 1349, 'The kings and the cult of Tsumburbura and Cibiri before the Wangara (Chronicle)', '万加拉人到来前诸王与聪布尔布拉、奇比里之崇拜（《编年史》）', cert=DI)
A(KANO, 'religion', 'rel.sunni_islam', 'official', 1349, 1807, 'From Yaji\'s conversion by the Wangara; Kanajeji\'s return to the old cult was brief; Rumfa\'s reforms under al-Maghili',
  '始于亚吉为万加拉人所化；卡纳杰吉复旧祀为时甚短；伦法依马吉利改制')
A(KANO, 'religion', 'rel.hausa_animism', 'majority', 1349, 1807, 'The Maguzawa and the countryside kept the old religion; Bori at court', '马古扎瓦人与乡村守旧教；宫中行博里', cert=DI)
A(ZAZ, 'religion', 'rel.hausa_animism', 'official', 1010, 1456, 'The kings before Islam (Chronicle of Zaria)', '伊斯兰传入前之诸王（《扎里亚编年史》）', cert=DI)
A(ZAZ, 'religion', 'rel.sunni_islam', 'official', 1456, 1808, 'Islam brought c. 1456 (Chronicle) and spreading slowly among the rulers', '约1456年传入（《编年史》），于统治者间缓慢传布', cert=DI)
A(ZAZ, 'religion', 'rel.hausa_animism', 'majority', 1456, 1808, 'Pagan rituals continued until the Fulani conquest (enwiki)', '异教仪式延续至富拉尼征服（英文维基）', cert=DI)
A(ZAM, 'religion', 'rel.hausa_animism', 'official', 1290, 1625, 'The giant kings of Dutsi and the kings before Zartai, with no Muslim names', '杜茨巨人诸王与扎尔泰以前诸王，无穆斯林名', cert=DI)
A(ZAM, 'religion', 'rel.sunni_islam', 'official', 1625, 1804, 'Kings with Muslim names after Zartai (Aliyu, Hamidu, Suleimana, Muhammadu)', '扎尔泰以后诸王用穆斯林名（阿利尤、哈米杜、苏莱马纳、穆罕默杜）', cert=DI)
A(ZAM, 'religion', 'rel.hausa_animism', 'majority', 1290, 1804, 'The Maguzawa hunters\' religion of the Zamfarawa', '扎姆法拉人所奉之马古扎瓦猎人宗教', cert=DI)
A(KAT, 'religion', 'rel.sunni_islam', 'official', 1492, 1806, 'From Korau, the first Muslim king; scholars of Timbuktu and the Gobirau mosque', '始于首位穆斯林国王科劳；廷巴克图学者与戈比劳清真寺', cert=C)
A(KAT, 'religion', 'rel.hausa_animism', 'majority', 1492, 1806, 'The Durbawa kept the knowledge of the old deities; Bori at court', '杜尔巴瓦人掌旧神之事；宫中行博里', cert=DI)
for s, e, nen, nzh in [(1450, 1808, 'Muslim kings with the Inna, priestess of Bori, second in rank', '穆斯林国王，博里女祭司因娜位居第二'),
                       (1810, 1900, 'Muslim kings at Tsibiri beside the Sarkin Anna, head of the old cult', '齐比里之穆斯林国王与旧教首领萨尔金安纳并立')]:
    A(GOB, 'religion', 'rel.sunni_islam', 'official', s, e, nen, nzh)
    A(GOB, 'religion', 'rel.hausa_animism', 'majority', s, e, 'Animism remained important in Gobir (enwiki)', '戈比尔泛灵信仰仍重（英文维基）', cert=DI)
for s, e in SPANS[KEB]:
    A(KEB, 'religion', 'rel.sunni_islam', 'official', s, e, 'Muslim kings of Kebbi', '凯比之穆斯林国王')
    A(KEB, 'religion', 'rel.hausa_animism', 'majority', s, e, 'The old religion among the Kebbawa (enwiki infobox)', '凯比人中之旧教（英文维基信息框）', cert=DI)
A(KANO, 'language', 'lang.classical_arabic', 'official', 1349, 1807, 'Arabic of the Muslim officials, the Chronicle and al-Maghili\'s letters', '穆斯林官员、《编年史》与马吉利书信所用之阿拉伯语')
A(KAT, 'language', 'lang.classical_arabic', 'official', 1492, 1806, 'Arabic of the scholars and the court', '学者与朝廷所用之阿拉伯语')
# capitals
for pid_, pl, s, e, nen, nzh, cert in [
        (KANO, 'place.kano', 999, 1807, 'Kano below Dala hill, walled from Gijimasu\'s time; Gidan Rumfa from the 15th century', '达拉山下之卡诺，自吉吉马苏时筑城；15世纪起有伦法宫', C),
        (ZAZ, 'place.turunku', 1010, 1578, 'Turunku and the early seats (Wuciciri, Rikoci, Kawar)', '图伦库及早期驻地（乌奇奇里、里科奇、卡瓦尔）', DI),
        (ZAZ, 'place.zazzau', 1578, 1808, 'Zaria, founded 1536 and the capital from c. 1578', '扎里亚，1536年建，约1578年起为都城', PR),
        (ZAM, 'place.dutsi', 1290, 1500, 'Dutsi, with the mounds of the first kings', '杜茨，有初代诸王之坟丘', DI),
        (ZAM, 'place.birnin_zamfara', 1500, 1762, 'Birnin Zamfara near Isa, with walls of eleven miles and fifty gates', '伊萨附近之比尔宁扎姆法拉，城墙十一英里、门五十', PR),
        (ZAM, 'place.kiawa', 1762, 1804, 'Kiawa, the hill fortress of the vassal Tsaidu', '基亚瓦，附庸察伊杜之山寨', PR),
        (KAT, 'place.katsina', 1492, 1806, 'Katsina, the walled town of Korau with the palace of Gidan Korau', '卡齐纳，科劳所筑之城，有科劳宫', C),
        (GOB, 'place.birnin_lalle', 1450, 1600, 'Birnin Lalle (enwiki infobox 1450–1600)', '比尔宁拉莱（英文维基信息框作1450—1600年）', DI),
        (GOB, 'place.goran_rami', 1694, 1762, 'Goran Rami near Sabon Birni (enwiki infobox 1685–1756)', '萨邦比尔尼附近之戈兰拉米（英文维基信息框作1685—1756年）', DI),
        (GOB, 'place.alkalawa', 1762, 1808, 'Alkalawa on the Rima, built on the farmlands of the chief alkali of Zamfara', '里马河畔之阿尔卡拉瓦，建于扎姆法拉首席法官之田', PR),
        (GOB, 'place.tsibiri', 1836, 1900, 'Tsibiri (Tibiri), 10 km north of Maradi', '马拉迪以北10公里之齐比里（蒂比里）', PR),
        (KEB, 'place.surame', 1516, 1561, 'Surame, Kanta\'s walled capital', '苏拉梅，坎塔之有城墙都城', DI),
        (KEB, 'place.birnin_kebbi', 1561, 1805, 'Birnin Kebbi, fortified by Kanta against Songhai', '比尔宁凯比，坎塔为御桑海而筑', PR),
        (KEB, 'place.argungu', 1827, 1831, 'Argungu, Karari\'s base', '阿尔贡古，卡拉里之据点', PR),
        (KEB, 'place.argungu', 1849, 1902, 'Argungu, the seat of the restored kingdom', '阿尔贡古，复国之驻地', C)]:
    A(pid_, 'capital', pl, 'seat', s, e, nen, nzh, cert=cert)
d.delete_term('places', 'place.anka', reason='unused after D1 a (S300): Anka was the seat of the Zamfara kings under Sokoto (recorded with P00922)', source=W)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (KANO, 'historiographic', 'Sultanate of Kano', '卡诺苏丹国', 1349, 1807, 'The kings from Yaji as sultans in the enwiki list (Stewart)', '英文维基王表（斯图尔特）称亚吉以降诸王为苏丹'),
        (KANO, 'alternative', 'Dala', '达拉', 999, 1500, 'The early name after the hill, used by Bornu sources to the 16th century', '以山为名之早期名称，博尔努史料沿用至16世纪'),
        (ZAZ, 'alternative', 'Kingdom of Zaria', '扎里亚王国', 1578, 1808, 'After the capital (the name changed at the end of the 16th century)', '以都城为名（16世纪末改称）'),
        (ZAZ, 'alternative', 'Zegzeg', '泽格泽格', 1505, 1808, 'Leo Africanus\'s name', '利奥·阿非利加努斯所用之名'),
        (ZAM, 'alternative', 'Zanfara', '赞法拉', 1500, 1804, 'Leo Africanus\'s name', '利奥·阿非利加努斯所用之名'),
        (KAT, 'alternative', 'Casena', '卡塞纳', 1492, 1806, 'Leo Africanus\'s name', '利奥·阿非利加努斯所用之名'),
        (GOB, 'alternative', 'Guber', '古贝尔', 1450, 1808, 'Leo Africanus\'s name', '利奥·阿非利加努斯所用之名'),
        (KEB, 'alternative', 'Kabi', '卡比', 1516, 1831, 'The Hausa form of the name', '豪萨语之名'),
        (KEB, 'alternative', 'Argungu Emirate', '阿尔贡古埃米尔国', 1849, 1902, 'The name of the restored kingdom after its seat', '复国后以驻地为名')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²); no Cliopatria layer
def MS(sid, a, ay, aen, azh, p, py, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method='estimate', area_source=W, area_certainty=DI,
                  population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=W, population_certainty=DI,
                  note_en=f'Area: about {a:g} thousand km² ({aen}; no Cliopatria layer). Population: about {p:g} million ({pen}; rough estimate).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}；Cliopatria无图层）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=W)
SAV = ('the Sudan savanna, about 10–20 per km²; no published figure', '苏丹草原，每平方公里约10—20人；无公开数字')
MEAS = {
    KANO: [(10, 1200, 'Kano city and the chiefdoms within a day\'s march', '卡诺城及一日行程内诸酋邦', 0.15, 1200, *SAV),
           (25, 1420, 'from Gaya and Dutse to Karaye and Farin Ruwa', '自加亚与杜采至卡拉耶与法林鲁瓦', 0.35, 1420, *SAV),
           (40, 1500, 'Kano with Dutse, Miga and the slave estates to the south', '卡诺及杜采、米加与南部奴隶庄园', 0.6, 1500, *SAV),
           (40, 1630, 'the kingdom under Kutumbi', '库通比时之王国', 0.6, 1630, *SAV),
           (40, 1750, 'the kingdom of the 18th century (Kano and Jigawa states today)', '18世纪之王国（今卡诺州与吉加瓦州）', 0.7, 1750, *SAV)],
    ZAZ: [(10, 1300, 'Turunku and the neighbouring city-states', '图伦库及邻近城邦', 0.1, 1300, *SAV),
          (30, 1540, 'Zazzau from Turunku and Kufena to the new town of Zaria', '自图伦库、库费纳至新城扎里亚之扎造', 0.3, 1540, *SAV),
          (70, 1600, 'with the tributaries tradition gives to Amina\'s campaigns', '含传说中阿米娜征战所得之纳贡者', 0.5, 1600, *SAV),
          (50, 1650, 'the kingdom of the Bako kings', '巴科诸王之王国', 0.45, 1650, *SAV),
          (50, 1750, 'the kingdom of the 18th century (the Zaria Emirate\'s core)', '18世纪之王国（扎里亚埃米尔国之核心）', 0.5, 1750, *SAV)],
    ZAM: [(5, 1400, 'Dutsi and its neighbours', '杜茨及其邻地', 0.05, 1400, *SAV),
          (15, 1600, 'Birnin Zamfara and the Gagare valley', '比尔宁扎姆法拉与加加雷河谷', 0.15, 1600, *SAV),
          (30, 1740, 'from Sabon Birni to Kwiambana at its height (enwiki)', '极盛时自萨邦比尔尼至奎安巴纳（英文维基）', 0.35, 1740, *SAV),
          (5, 1780, 'Kiawa and the surrounding villages', '基亚瓦及周围村落', 0.05, 1780, *SAV)],
    KAT: [(20, 1500, 'Katsina and the chiefdoms around Durbi', '卡齐纳及杜尔比周围诸酋邦', 0.3, 1500, *SAV),
          (20, 1530, 'Katsina under Songhai', '桑海治下之卡齐纳', 0.3, 1530, *SAV),
          (30, 1620, 'Katsina between Bornu and Kwararafa', '博尔努与夸拉拉法之间之卡齐纳', 0.45, 1620, *SAV),
          (40, 1750, 'from Maradi to Birnin Gwari at its height (enwiki); a city of perhaps 100,000 (Barth)', '极盛时自马拉迪至比尔宁瓜里（英文维基）；城中或有十万人（巴尔特）', 0.7, 1750, *SAV)],
    GOB: [(20, 1550, 'Gobir between the Aïr and Hausaland', '阿伊尔与豪萨地区之间之戈比尔', 0.15, 1550, *SAV),
          (20, 1720, 'Gobir moving into Zamfara', '移入扎姆法拉之戈比尔', 0.2, 1720, *SAV),
          (35, 1770, 'Gobir with the Rima valley after the fall of Birnin Zamfara', '比尔宁扎姆法拉陷落后含里马河谷之戈比尔', 0.4, 1770, *SAV),
          (35, 1800, 'Gobir on the eve of the jihad', '圣战前夕之戈比尔', 0.4, 1800, *SAV),
          (10, 1820, 'the north-east of the old kingdom', '旧王国之东北部', 0.1, 1820, *SAV),
          (10, 1870, 'Tsibiri and its villages', '齐比里及其村落', 0.08, 1870, *SAV)],
    KEB: [(50, 1540, 'Kebbi and the land Kanta held directly; the tributaries beyond are not counted', '凯比及坎塔直辖之地；以外之纳贡者不计', 0.5, 1540, *SAV),
          (30, 1650, 'the Rima valley kingdom', '里马河谷王国', 0.3, 1650, *SAV),
          (25, 1760, 'Kebbi after the loss of Zamfara and Ader', '失扎姆法拉与阿德尔后之凯比', 0.3, 1760, *SAV),
          (10, 1815, 'the lands still held against Gwandu', '尚抗关杜所据之地', 0.1, 1815, *SAV),
          (8, 1870, 'Argungu and the lower Rima', '阿尔贡古与里马河下游', 0.08, 1870, *SAV)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OURS = set()
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[5] <= e, (sid, s, e, v[1], v[5])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    kw.setdefault('start_precision', CI); kw.setdefault('end_precision', CI)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
ev('Wangara mission to Kano', '万加拉人传教卡诺', 'evt.conversion', 1349, 1385, [(KANO, 'party', PH_)],
   'Wangara scholars and traders from Mali came to Kano under Yaji, who became Muslim and appointed an imam and a judge (Kano Chronicle).',
   '马里之万加拉学者与商人于亚吉时至卡诺，亚吉皈依伊斯兰，立伊玛目与法官（《卡诺编年史》）。', SRC[KANO], certainty=DI)
ev('Kano conquest of Santolo', '卡诺攻取桑托洛', 'evt.invasion', 1380, 1380, [(KANO, 'party', '')],
   'With Mandinka support Yaji destroyed the last stronghold of the old cult at Santolo south-east of Kano (enwiki infobox c. 1380).',
   '亚吉得曼丁卡人之助，毁卡诺东南桑托洛之旧祀最后据点（英文维基信息框作约1380年）。', SRC[KANO], certainty=DI)
ev('Kano tribute to Bornu', '卡诺向博尔努纳贡', 'evt.treaty', 1438, 1438, [(KANO, 'party', ''), (BORNU, 'party', '')],
   'Abdullahi Burja was "the first in Hausaland to give Bornu tribute", and the roads from Bornu to Gonja were opened (Chronicle; Britannica dates the tribute to Dauda).',
   '阿卜杜拉希·布尔贾为“豪萨首个向博尔努纳贡者”，并开博尔努通贡贾之路（《编年史》；不列颠百科定纳贡于达乌达时）。', SRC[KANO], certainty=DI)
ev('Al-Maghili in Kano and Katsina', '马吉利至卡诺与卡齐纳', 'evt.religious', 1492, 1493, [(KANO, 'party', ''), (KAT, 'party', '')],
   'The Maliki scholar Muhammad al-Maghili of Tuat stayed with Rumfa at Kano, wrote for him on government, and visited Muhammadu Korau at Katsina.',
   '图瓦特之马立克派学者穆罕默德·马吉利居卡诺伦法处，为其著治国之书，并访卡齐纳之穆罕默德·科劳。', ';'.join((W, HL, BK, BR)))
ev('Jukun attacks on Kano and Katsina', '朱昆人攻卡诺与卡齐纳', 'evt.invasion', 1653, 1671, [(KANO, 'affected', ''), (KAT, 'affected', '')],
   'Kwararafa\'s armies entered Kano (1653, 1671; the sarki fled to Daura) and broke into Katsina without occupying either (Britannica; enwiki).',
   '夸拉拉法之军攻入卡诺（1653、1671年；国王逃往多拉），又破卡齐纳城，然皆未占据（不列颠百科；英文维基）。', ';'.join((W, HL, BK)))
ev('Fulani conquest of Kano', '富拉尼征服卡诺', 'evt.invasion', 1807, 1807, [(SOK, 'party', ''), (KANO, 'affected', EN_)],
   'The jihadists under Suleiman took Kano city; Muhammad Alwali II fled and was killed at Burum-Burum, and Suleiman became the first emir under Sokoto.',
   '苏莱曼率圣战军取卡诺城；穆罕默德·阿尔瓦利二世出逃，死于布鲁姆-布鲁姆，苏莱曼为索科托治下首任埃米尔。', SRC[KANO], certainty=C)
ev('Campaigns of Amina', '阿米娜之征战', 'evt.war', 1576, 1610, [(ZAZ, 'party', PH_)],
   'Tradition gives Bakwa\'s daughter Amina a 34-year war that took Zazzau\'s rule to Nupe and Kwararafa and walled its camps; she is not in the regnal lists.',
   '传说巴克瓦之女阿米娜征战34年，使扎造之势达于努佩与夸拉拉法，并筑营墙；其不见于王表。', SRC[ZAZ], certainty=DI)
ev('Fulani conquest of Zazzau', '富拉尼征服扎造', 'evt.invasion', 1808, 1808, [(SOK, 'party', ''), (ZAZ, 'affected', EN_)],
   'Malam Musa\'s jihadists took Zaria (31 December 1808; WorldStatesmen); Muhammad Makau fled south to Zuba with the Hausa nobility.',
   '马拉姆·穆萨之圣战军取扎里亚（1808年12月31日；WorldStatesmen）；穆罕默德·马考率豪萨贵族南逃祖巴。', SRC[ZAZ], start_precision=EX, end_precision=EX)
ev('Revolt of Zamfara against Kebbi', '扎姆法拉叛凯比', 'evt.revolt', 1715, 1715, [(ZAM, 'party', PH_), (GOB, 'party', ''), (KEB, 'affected', PH_)],
   'Zamfara, allied with Gobir and Agadez, defeated Kebbi at Tsamiya Maibaura and captured its king Muhammadu dan Giwa (enwiki "Kingdom of Zamfara").',
   '扎姆法拉联合戈比尔与阿加德兹，于察米亚迈鲍拉败凯比，俘其王穆罕默杜·丹·吉瓦（英文维基《扎姆法拉王国》）。', ';'.join((W, HL, WG)), certainty=DI)
ev('Gobir sack of Birnin Zamfara', '戈比尔洗劫比尔宁扎姆法拉', 'evt.invasion', 1762, 1762, [(GOB, 'party', ''), (ZAM, 'affected', PH_)],
   'Babari of Gobir sacked Birnin Zamfara, abandoned by its army, and built Alkalawa; Mairoki fled to Kiawa (Sifawa 1762; Barth c. 1756).',
   '戈比尔之巴巴里洗劫为守军所弃之比尔宁扎姆法拉，建阿尔卡拉瓦；迈罗基逃往基亚瓦（西法瓦作1762年；巴尔特作约1756年）。', ';'.join((W, HL, SF)))
ev('Siege of Kiawa', '围基亚瓦', 'evt.siege', 1801, 1801, [(GOB, 'party', ''), (ZAM, 'affected', '')],
   'Sarkin Gobir Yakubu was killed storming Kiawa, the fortress that still held out for the kings of Zamfara (enwiki "Yakubu (Gobir ruler)").',
   '戈比尔王亚库布攻基亚瓦寨时战死，该寨仍为扎姆法拉诸王固守（英文维基《亚库布（戈比尔统治者）》）。', ';'.join((W, HL)), certainty=DI)
ev('Zamfara joins the jihad', '扎姆法拉加入圣战', 'evt.treaty', 1804, 1804, [(ZAM, 'affected', EN_), (SOK, 'party', '')],
   'Sarkin Zamfara Abarshi joined Usman dan Fodio and made his garrison at Sabon Gari a base against Gobir and Kebbi; his house ruled Zamfara within the caliphate.',
   '扎姆法拉王阿巴尔希归附奥斯曼·丹·福迪奥，以萨邦加里之驻军为攻戈比尔与凯比之据点；其家族于哈里发国内治扎姆法拉。', ';'.join((W, HL, WG)), certainty=DI)
ev('Songhai conquest of Katsina', '桑海征服卡齐纳', 'evt.invasion', 1513, 1513, [(SG, 'party', ''), (KAT, 'affected', PH_)],
   'Askia Muhammad\'s campaign against the Hausa states made Katsina a tributary of Gao (1512/13; Kanta served in it).', '阿斯基亚·穆罕默德征豪萨诸国，卡齐纳成为加奥之纳贡者（1512/13年；坎塔从征）。', KAT_SRC)
ev('Battle of Karfata', '卡尔法塔之战', 'evt.battle', 1554, 1554, [(KAT, 'party', PH_), (SG, 'party', '')],
   'Four hundred horsemen of Katsina defeated Askia Dawud\'s detachment under the Hi-koi and sent the wounded back with honour; Katsina\'s tribute to Songhai ended (Tarikh al-Sudan).',
   '卡齐纳骑兵四百败海科伊所率阿斯基亚·达乌德之分遣队，礼还伤者；卡齐纳不再向桑海纳贡（《苏丹史》）。', KAT_SRC, start_precision=EX, end_precision=EX)
ev('Fulani conquest of Katsina', '富拉尼征服卡齐纳', 'evt.invasion', 1805, 1806, [(SOK, 'party', ''), (KAT, 'affected', EN_)],
   'Umaru Dallaji killed Mare Mawa Mahmudu at Sabon Birni; the Katsinawa counter-attack failed at Dankama and Magajin Halidu took his own life.',
   '乌马鲁·达拉吉于萨邦比尔尼杀马雷·马瓦·马赫穆杜；卡齐纳人反攻败于丹卡马，马加金·哈利杜自尽。', KAT_SRC)
ev('Fall of Alkalawa', '阿尔卡拉瓦陷落', 'evt.battle', 1808, 1808, [(SOK, 'party', ''), (GOB, 'affected', EN_)],
   'The jihadists stormed the Gobir capital and killed Sarki Yunfa (3 October 1808), ending the war of 1804–1808 in Hausaland.',
   '圣战军攻破戈比尔都城，杀云法王（1808年10月3日），豪萨地区1804—1808年之战至此告终。', GOB_SRC, start_precision=EX, end_precision=EX, certainty=C)
ev('Battle of Gawakuke', '加瓦库凯之战', 'evt.battle', 1836, 1836, [(SOK, 'party', ''), (GOB, 'party', PH_)],
   'Muhammad Bello routed Ali of Gobir and Rauda of Maradi at Gawakuke (9 March 1836); Ali was killed, and Mayaki built Tsibiri.',
   '穆罕默德·贝洛于加瓦库凯大败戈比尔之阿里与马拉迪之劳达（1836年3月9日）；阿里战死，马亚基建齐比里。', GOB_SRC, start_precision=EX, end_precision=EX, certainty=C)
ev('Partition of Gobir', '戈比尔之分割', 'evt.partition', 1900, 1900, [(GOB, 'affected', EN_)],
   'Gobir was divided between the French territory of Zinder (Tsibiri) and British Northern Nigeria (Sabon Birni) (WorldStatesmen).',
   '戈比尔为法属津德尔领地（齐比里）与英属北尼日利亚（萨邦比尔尼）所分（WorldStatesmen）。', GOB_SRC)
ev('Revolt of Kanta', '坎塔起事', 'evt.revolt', 1516, 1517, [(KEB, 'party', ST_), (SG, 'affected', '')],
   'Kanta of Leka, refused his share of the spoils of Agadez by the Dendi-fari, revolted and beat the Songhai army sent against him (Tarikh al-Sudan).',
   '莱卡之坎塔因登迪法里拒分阿加德兹战利品而起事，击败桑海讨伐之军（《苏丹史》）。', KEB_SRC, start_precision=EX, end_precision=EX, certainty=C)
ev('Kebbi occupation of Aïr', '凯比占领阿伊尔', 'evt.invasion', 1516, 1561, [(KEB, 'party', ''), (AG, 'affected', '')],
   'Kanta took Agadez and the Aïr from Songhai; Kebbi lost it after his death, when Kano and Katsina backed a claimant (enwiki "Kingdom of Kebbi", "Sultanate of Agadez").',
   '坎塔自桑海手中取阿加德兹与阿伊尔；其死后卡诺与卡齐纳扶持王位争夺者，凯比失之（英文维基《凯比王国》《阿加德兹苏丹国》）。', KEB_SRC, certainty=DI)
ev('Songhai defeat in Kebbi', '桑海败于凯比', 'evt.battle', 1531, 1537, [(KEB, 'party', ''), (SG, 'party', '')],
   'Kanta routed Askia Muhammad Bonkana, who barely escaped; no later askia campaigned against Kebbi (Tarikh al-Sudan).', '坎塔大败阿斯基亚·穆罕默德·邦卡纳，后者仅以身免；此后再无阿斯基亚征凯比（《苏丹史》）。', KEB_SRC)
ev('Fall of Birnin Kebbi', '比尔宁凯比陷落', 'evt.invasion', 1805, 1805, [(SOK, 'party', ''), (KEB, 'affected', PH_)],
   'The jihadists took Birnin Kebbi and drove out Muhammadu Hodi; Abdullahi dan Fodio made Gwandu his base on Kebbi land (enwiki "Gwandu Emirate").',
   '圣战军取比尔宁凯比，逐穆罕默杜·霍迪；阿卜杜拉希·丹·福迪奥以凯比地之关杜为据点（英文维基《关杜埃米尔国》）。', KEB_SRC)
ev('Death of Karari', '卡拉里之死', 'evt.battle', 1831, 1831, [(KEB, 'affected', EN_), (SOK, 'party', '')],
   'Sarkin Kebbi Karari was killed at Galewa; his son Yakubu Nabame surrendered and Kebbi was incorporated into Gwandu (WorldStatesmen).', '凯比王卡拉里战死于加莱瓦；其子亚库布·纳巴梅投降，凯比并入关杜（WorldStatesmen）。', KEB_SRC)
ev('Restoration of Kebbi at Argungu', '凯比于阿尔贡古复国', 'evt.restoration', 1849, 1849, [(KEB, 'party', ST_), (SOK, 'affected', '')],
   'Yakubu Nabame renounced his allegiance to Sokoto and proclaimed himself Sarkin Kebbi at Argungu, which withstood a Sokoto siege.',
   '亚库布·纳巴梅弃其对索科托之效忠，于阿尔贡古自称凯比王，并抵住索科托之围。', KEB_SRC, start_precision=EX, end_precision=EX)
ev('Treaty between Kebbi and Gwandu', '凯比与关杜之条约', 'evt.treaty', 1867, 1867, [(KEB, 'party', ''), (SOK, 'party', '')],
   'The Fulani recognised the independence of Kebbi in a formal treaty; war resumed in 1875 when Fanna went over to Gwandu (enwiki).', '富拉尼人以正式条约承认凯比独立；1875年凡纳改投关杜而战事复起（英文维基）。', KEB_SRC, start_precision=EX, end_precision=EX)
ev('British occupation of Argungu', '英国占领阿尔贡古', 'evt.annexation', 1902, 1902, [(KEB, 'affected', EN_)],
   'Argungu became part of the British Northern Nigeria Protectorate (WorldStatesmen); its western parts were ceded to French West Africa in 1906.',
   '阿尔贡古并入英属北尼日利亚保护国（WorldStatesmen）；其西部于1906年割与法属西非。', KEB_SRC)

# ------------------------------------------------------------------ 8. records (exclusions.csv): S297 C014, C033, C057; D1 a (Anka)
XS = []
for nen, nzh, s, e, sp, ep, out, rel_, ren, rzh, src in [
        ('Other Hausa kingdoms before the jihad (Daura, Rano, Biram or Garun Gabas, Konni)', '圣战前之其他豪萨王国（多拉、拉诺、比拉姆或加伦加巴斯、孔尼）', 1300, 1806, CE, CI, 'i4', KANO,
         'Tested (S297 C014): Daura\'s kings before Jirro (to 1798) are undated in WorldStatesmen and the enwiki list; Rano was taken by Kano under Yaji (1349–1385) and '
         '"never regained its sovereignty" (enwiki "Rano"); Biram and Konni have no dated succession in the sources read. No succession of two dated rulers before '
         'the jihad (I4). The Daura lineages at Zango and Baure after 1806 are tested in B4 with Abuja and Maradi (S300)',
         '检验（S297 C014）：WorldStatesmen与英文维基王表所载多拉吉罗（至1798年）以前诸王无年代；拉诺于亚吉时（1349—1385年）为卡诺所取，“始终未复主权”（英文维基《拉诺》）；比拉姆与孔尼于所读史料中'
         '无有年代之继承。圣战前无两代有年代之统治者（I4）。1806年后多拉于赞戈与鲍雷之支系于B4与阿布贾、马拉迪一并检验（S300）', ';'.join((W, HL, WG))),
        ('Kwararafa (the Jukun confederacy, c. 1500 – c. 1840)', '夸拉拉法（朱昆联盟，约1500—约1840年）', 1500, 1840, CE, CI, 'i4', KANO,
         'Tested on I1, I4 and I5 (S297 C033): the confederacy of the Benue valley that took Kano (1653, 1671) and broke into Katsina is known from outsiders (the Kano '
         'Chronicle, Bornu); its capitals moved between member groups and the Aku Uka\'s rule may have been ritual; the kings before Ashu Manu I (d. 1820) are undated '
         '(WorldStatesmen "Wukari"), and some scholars doubt the confederation existed as one state (enwiki). The Wukari kingdom of the Aku Uka (c. 1840–1900) is '
         'tested in B4 with the Middle Belt (S300)', '依I1、I4与I5检验（S297 C033）：贝努埃河谷之联盟曾取卡诺（1653、1671年）并破卡齐纳，然仅见于外人记载（《卡诺编年史》、博尔努）；其都城随成员部族转移，阿库·乌卡'
         '之统治或仅属仪式；阿舒·马努一世（卒于1820年）以前诸王无年代（WorldStatesmen“武卡里”），亦有学者疑其曾为一国（英文维基）。阿库·乌卡之武卡里王国（约1840—1900年）于B4与中部地带'
         '一并检验（S300）', ';'.join((W, HL, WG))),
        ('Sultanate of Damagaram (1731–1899)', '达马加拉姆苏丹国（1731—1899年）', 1731, 1899, EX, EX, 'defer', BORNU,
         'Tested on V1–V3 (S297 C057; D5 a): founded near Mirriah by Bornu nobles as a vassal of Bornu, it moved to Zinder (1736), absorbed 18 Bornu vassal states and '
         'under Tanimun (1851–1884) fielded the strongest army of the region, until the French took Zinder (30 July 1899). WorldStatesmen gives twenty sultans with '
         'dates from Malam Yunus (1731). Whether and until when Bornu confirmed its sultans or took tribute decides V1–V3 and is treated with Bornu\'s overlordship '
         'in G14: deferred (S300)', '依V1—V3检验（S297 C057；D5 a）：博尔努贵族于米里亚附近建为博尔努之附庸，1736年迁津德尔，并吞博尔努附庸18国，塔尼蒙（1851—1884年）时拥区域最强之军，至法国取津德尔'
         '（1899年7月30日）。WorldStatesmen载自马拉姆·尤努斯（1731年）以降有年代之苏丹二十位。博尔努是否及至何时册立其苏丹或征贡，决定V1—V3，于G14与博尔努之宗主权一并处理：暂缓（S300）',
         ';'.join((W, HL, WN))),
        ('Zamfara at Anka under the Sokoto Caliphate (1804–1903)', '索科托哈里发国治下之安卡扎姆法拉（1804—1903年）', 1804, 1903, EX, EX, 'i5_v1', SOK,
         'D1 a (S300): Abarshi joined Usman dan Fodio\'s jihad (1804) and his house, from Abarshi to Abdullahi Gado, ruled at Sabon Gari and Anka "within Sokoto state" '
         '(WorldStatesmen; Sarkin Banaga of Zamfara rose with Abd al-Salam in 1817): members of the caliphate under v1.60 R1 a, as the emirates. The seven legacy ruler '
         'rows of 1805–1903 were deleted from P00613 (S300)', 'D1 a（S300）：阿巴尔希加入奥斯曼·丹·福迪奥之圣战（1804年），其家族自阿巴尔希至阿卜杜拉希·加多于萨邦加里与安卡“在索科托国内”统治（WorldStatesmen；'
         '1817年扎姆法拉之萨尔金巴纳加随阿卜杜·萨拉姆起事）：依v1.60 R1 a与诸埃米尔国同为哈里发国之成员。P00613之1805—1903年七行旧统治者已删（S300）', ';'.join((W, HL, WG)))]:
    XS.append(d.add_exclusion(name_en=nen, name_zh=nzh, start=s, end=e, start_precision=sp, end_precision=ep, region_id='reg.west_africa', outcome=out,
                              related_polity_id=rel_, reason_en=ren, reason_zh=rzh, source=src))

# ------------------------------------------------------------------ 9. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ST = g('C', 'Standard Sudanic iron, cavalry, cotton weaving and earthen building of the period.', '当时苏丹地区通行之铁器、骑兵、棉织与土坯建筑。')
ORDY = L('ordinary for the period.', '同期一般水平。')
TRAD = L('the Chronicle\'s tradition only.', '仅有编年史传说。')
RT = {
  KANO: [CC(L('farming and iron-working around Dala.', '达拉周围之农耕与冶铁。'), L('wars on the pagan stronghold of Santolo.', '征桑托洛异教据点。'), TRAD, ST,
            L('a chiefship over immigrant and native clans.', '统辖移民与土著诸氏之酋长制。'), ORDY),
         CC(g('B', 'The kola road to Gonja, camels from Bornu and a growing market at Karabka.', '通贡贾之可乐果路，自博尔努引入骆驼，卡拉布卡市场兴起。'),
            g('B', 'Armoured cavalry of Kanajeji and the slave raids of Galadima Dauda.', '卡纳杰吉之甲骑与加拉迪马达乌德之掠奴。'),
            g('C', 'Islam brought by the Wangara; literacy from the Kanuri scholars.', '万加拉人传入伊斯兰；卡努里学者传播读写。'),
            g('B', 'Quilted armour, iron helmets and chain mail adopted.', '采用棉甲、铁盔与锁子甲。'),
            g('C', 'Senior offices of state formed; tribute to Bornu.', '国家高级官职成形；向博尔努纳贡。'), g('C', 'Slave estates around the city.', '城周之奴隶庄园。')),
         CC(g('A', 'Kurmi market and caravan trade made Kano a leading city of the central Sudan.', '库尔米市场与商队贸易使卡诺成为中苏丹之首要城市。'),
            g('B', 'Long wars with Katsina; Kisoki\'s campaigns over Hausaland.', '与卡齐纳之长期战争；基索基征伐豪萨地区。'),
            g('B', 'Al-Maghili\'s treatise on government; the Friday mosque.', '马吉利之治国论；聚礼清真寺。'), ST,
            g('B', 'Rumfa\'s council of nine, eunuch officials and palace administration.', '伦法之九人议事会、宦官官员与宫廷行政。'),
            g('C', 'A large palace household and servile estates.', '庞大宫廷与奴役庄园。')),
         CC(g('B', 'Commerce continued but Katsina overtook Kano.', '商业延续，然卡齐纳后来居上。'), g('C', 'The Jukun twice entered the city.', '朱昆人两度攻入城中。'),
            g('C', 'Muslim learning continued among the ruling class.', '统治阶层之伊斯兰学术延续。'), ST,
            g('C', 'Short reigns and civil strife after Kutumbi.', '库通比后诸王在位短促，内争不断。'), ORDY),
         CC(g('B', 'Crafts, cloth and local firearms; heavy taxes drove away Tuareg traders.', '手工业、布匹与本地火器；重税驱走图阿雷格商人。'),
            g('C', 'Battles with the Fulani clans; Babba Zaki\'s cavalry guard.', '与富拉尼诸氏交战；巴巴·扎基之骑兵卫队。'), ORDY, ST,
            g('C', 'A council of state with Fulani seats; overthrown in the jihad.', '有富拉尼席位之国务会议；于圣战中被推翻。'), ORDY)],
  ZAZ: [CC(L('farming in the city-states of the plain.', '平原城邦之农耕。'), L('rivalry among Turunku, Kufena and their neighbours.', '图伦库、库费纳及其邻邦之争。'), TRAD, ST,
           L('kings known by name only.', '诸王仅有其名。'), ORDY),
        CC(g('C', 'Slaves gathered for the Kano and Katsina markets.', '为卡诺与卡齐纳市场聚集奴隶。'), g('C', 'Wars of consolidation under Bakwa and Karama.', '巴克瓦与卡拉马时之整合战争。'),
           L('the founding of Zaria remembered in tradition.', '传说所记扎里亚之建。'), ST, g('C', 'A new capital at Zaria.', '新都扎里亚。'), ORDY),
        CC(g('C', 'Kola and slaves from the south; eunuchs from Nupe.', '自南方得可乐果与奴隶；自努佩得宦官。'), g('B', 'Tradition gives Amina conquests to Nupe and Kwararafa.', '传说阿米娜南征至努佩与夸拉拉法。'),
           TRAD, g('C', 'Earthen walls around towns and camps.', '城镇与营地筑土墙。'), L('rule over conquests by tradition only.', '其统治所征之地仅见传说。'), ORDY),
        CC(g('C', 'The slave trade to the northern markets.', '向北方市场之奴隶贸易。'), g('C', 'Tributary at times to Bornu and Kwararafa.', '数度向博尔努与夸拉拉法纳贡。'), ORDY, ST,
           L('a list of kings without events.', '王表有名无事。'), ORDY),
        CC(g('C', 'The slave trade to Kano and Katsina.', '向卡诺与卡齐纳之奴隶贸易。'), ORDY, ORDY, ST,
           g('C', 'A disputed succession in the sources; taken in the jihad.', '史料所载继承互异；于圣战中陷落。'), ORDY)],
  ZAM: [CC(L('hunting and farming at Dutsi.', '杜茨之狩猎与农耕。'), L('legendary giant kings.', '传说之巨人诸王。'), TRAD, ST, L('chiefs of a few villages.', '数村之酋长。'), ORDY),
        CC(g('C', 'Fertile farmland; a walled town of eleven miles.', '肥沃农田；周长十一英里之城。'), g('C', 'A raid to Yauri; subject to Kebbi.', '远征亚乌里；臣于凯比。'),
           L('names in a late list.', '晚出王表中之名。'), ST, L('kings known by name only.', '诸王仅有其名。'), ORDY),
        CC(g('B', 'Barth\'s "most flourishing country of Negroland".', '巴尔特所谓“黑人地区最繁荣之地”。'), g('B', 'Threw off Kebbi with Gobir and Agadez and saved Goran Rami.', '与戈比尔、阿加德兹共摆脱凯比，并解戈兰拉米之围。'),
           ORDY, ST, g('C', 'A first-rate power with vassal chiefs.', '有附庸酋长之一等强国。'), ORDY),
        CC(L('a besieged hill country.', '被围之山地。'), g('C', 'Held Kiawa against Gobir for decades.', '据基亚瓦抗戈比尔数十年。'), ORDY, ST,
           g('D', 'A king in refuge with his vassal; the kingdom overrun.', '国王避居附庸处；国土沦陷。'), ORDY)],
  KAT: [CC(g('B', 'A walled town at a crossroads of trade near an iron mine.', '近铁矿、居商路交汇处之城。'), g('C', 'Wars on Nupe and Kwararafa (Chronicle).', '征努佩与夸拉拉法（《编年史》）。'),
           g('B', 'Al-Maghili\'s visit and the Gobirau mosque school.', '马吉利来访与戈比劳清真寺学堂。'), ST, g('C', 'Korau\'s new dynasty and poll tax in iron bars.', '科劳之新王朝与铁条人头税。'), ORDY),
        CC(g('B', 'Leather-working from Agadez; scholars from Timbuktu.', '自阿加德兹传入皮革业；廷巴克图学者来居。'), g('C', 'A tributary of Songhai.', '桑海之纳贡者。'),
           g('B', 'Timbuktu scholars appointed judges in Katsina.', '廷巴克图学者任卡齐纳法官。'), ST, g('C', 'Own kings under Songhai tribute.', '纳贡桑海而自有国王。'), ORDY),
        CC(g('B', 'Caravan trade growing at Kano\'s expense.', '商队贸易日盛而夺卡诺之利。'), g('C', 'Wars with Kano; the Jukun broke into the city.', '与卡诺之战；朱昆人攻入城中。'),
           g('B', 'Dan Marina and the Katsina scholars.', '丹·马里纳与卡齐纳学者。'), ST, g('C', 'Tribute of a hundred slaves to Bornu at each accession.', '每位新王向博尔努献奴一百。'), ORDY),
        CC(g('A', 'The chief commercial city of Hausaland, with quarters for each trading people.', '豪萨地区首要商业城市，各商旅民族各有街区。'), g('B', 'Wars with Gobir and Kano; took the sword of Yakubu of Gobir.', '与戈比尔及卡诺之战；夺戈比尔亚库布之剑。'),
           g('A', 'Scholars preferred Katsina to Timbuktu; mathematics and the most refined Hausa.', '学者舍廷巴克图而就卡齐纳；数学与最雅之豪萨语。'), ST,
           g('C', 'Sarauta officials; tribute to Bornu ended under Agwaragi.', '萨劳塔官员；阿格瓦拉吉时停止向博尔努纳贡。'), g('B', 'Barth\'s polite manners and a city of perhaps 100,000.', '巴尔特所称之礼貌，城中或有十万人。'))],
  GOB: [CC(g('C', 'Herding, linen weaving and shoes sold to Timbuktu (Leo Africanus).', '畜牧、亚麻织造与售往廷巴克图之鞋（利奥·阿非利加努斯）。'), L('guarding the northern march against the Tuareg.', '守北疆御图阿雷格。'),
           L('a long undated king list.', '冗长而无年代之王表。'), ST, L('kings without dates.', '诸王无年代。'), ORDY),
        CC(g('C', 'Settlement on Zamfara\'s farmland.', '定居扎姆法拉之农田。'), g('B', 'Soba\'s raids to Ilorin and the siege of Maradi.', '索巴袭至伊洛林并围马拉迪。'), ORDY, ST,
           g('C', 'The Taran Gobir electors and the ubandawaki.', '戈比尔九选王者与骑兵统领。'), ORDY),
        CC(g('C', 'Plunder and the Rima valley farms.', '劫掠所得与里马河谷农田。'), g('A', 'Destroyed Birnin Zamfara and became the strongest Hausa power.', '毁比尔宁扎姆法拉，成为豪萨最强之国。'),
           g('C', 'Bawa\'s court tolerated Usman dan Fodio\'s teaching.', '巴瓦之朝廷容忍奥斯曼·丹·福迪奥之讲学。'), ST, g('C', 'A new capital at Alkalawa.', '新都阿尔卡拉瓦。'), ORDY),
        CC(g('C', 'Heavy taxes resented by the poor (Usman dan Fodio).', '重税为贫民所怨（奥斯曼·丹·福迪奥）。'), g('C', 'Won at Tsuntua but lost Alkalawa.', '胜于聪图阿而失阿尔卡拉瓦。'),
           ORDY, ST, g('C', 'Repression of the reformers provoked the jihad.', '镇压改革者而激起圣战。'), g('C', 'Discontent among Fulani and peasants.', '富拉尼人与农民之不满。')),
        CC(L('a war economy in the north-east.', '东北之战时经济。'), g('C', 'Guerrilla war against the caliphate; defeat at Gawakuke.', '对哈里发国之游击战；败于加瓦库凯。'), ORDY, ST,
           g('C', 'Kings in exile who made truce and war with Sokoto.', '流亡之王与索科托时和时战。'), ORDY),
        CC(L('raiding and caravan routes north of Maradi.', '马拉迪以北之劫掠与商路。'), g('C', 'Raids on the caliphate with Maradi.', '与马拉迪共袭哈里发国。'),
           L('the Sarkin Anna and the old regalia.', '萨尔金安纳与旧王器。'), ST, g('D', 'Rival branches and kings deposed and restored.', '旁系对立，诸王屡废屡立。'), ORDY)],
  KEB: [CC(g('B', 'Tribute from the Hausa states, Yauri and Aïr.', '豪萨诸国、亚乌里与阿伊尔之贡赋。'), g('A', 'Defeated Songhai and Bornu and dominated Hausaland.', '败桑海与博尔努，称雄豪萨地区。'),
           L('Kanta\'s legend and titles.', '坎塔之传说与官号。'), g('B', 'The great walls of Surame; fortified towns.', '苏拉梅之巨墙；设防城镇。'),
           g('B', 'Kanta\'s officers (Kokani, Inname, Galadima) and fortified towns.', '坎塔之官员（科卡尼、因纳梅、加拉迪马）与设防城镇。'), ORDY),
        CC(g('C', 'Tribute lost; Yauri\'s tribute to the 18th century.', '失豪萨之贡；亚乌里纳贡至18世纪。'), g('C', 'Lost Aïr and Ader.', '失阿伊尔与阿德尔。'), ORDY, ST,
           g('C', 'A stable dated succession at Birnin Kebbi.', '比尔宁凯比之有年代且稳定之继承。'), ORDY),
        CC(g('C', 'Farming and fishing in the Rima valley.', '里马河谷之农耕与渔业。'), g('C', 'Defeated by Zamfara; still a leading state in 1800.', '败于扎姆法拉；1800年时仍为强国。'), ORDY, ST,
           g('C', 'Long reigns of Samaila and Suleimanu.', '萨马伊拉与苏莱马努之久治。'), ORDY),
        CC(L('a country at war.', '战乱之地。'), g('B', 'Long resistance with Gobir against Gwandu.', '与戈比尔共抗关杜之长期抵抗。'), ORDY, ST,
           g('C', 'Kings without their capital.', '失都之王。'), ORDY),
        CC(L('fishing and farming of the lower Rima.', '里马河下游之渔农。'), g('B', 'Held Argungu against Sokoto and killed the emir of Gwandu.', '据阿尔贡古抗索科托，杀关杜埃米尔。'),
           ORDY, ST, g('C', 'A restored kingdom recognised by treaty (1867).', '经条约承认之复国（1867年）。'), ORDY)]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        assert grade_ in ('S', 'A', 'B', 'C', 'D'), (sid, dim, grade_)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 10. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS[0], '…', XS[-1])
