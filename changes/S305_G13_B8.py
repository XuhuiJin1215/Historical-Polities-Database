"""S305 — S3-G13-B8: the Volta basin and the Akan (R2) — Bono (P00505), the Akwamu Empire (P00797), the Kingdom of Denkyira (P00822), the
Asante Empire (P00857) and the Fante Confederacy (P01031); the Kingdom of Dagbon, the Mossi kingdoms of Wogodogo and Yatenga and the Kingdom
of Gonja added (S297 C031, C032, C042, C053); Tenkodogo, the Gurma (Nungu), Mamprugu, Nanumba, Wala and the lesser Mossi principalities
(C015), Gyaman (C055), the Akan and Gold Coast states before c. 1730 (C029, R2 a: Akyem, the Fante, Accra and Aowin by F3) and the Akan and
Ewe states after c. 1730 (C024) tested. Standards v1.60.
Every ruler row checked against the English Wikipedia ("List of rulers of Asante"; "Asante Empire"; "Bono State"; "Akwamu Empire"; "Kingdom
of Denkyira"; "Fante Confederacy"; "Yaa Naa" § List of the Yaa Naas and "List of kings of Dagbon"; "List of rulers of Wogodogo"; "List of
rulers of the Mossi state of Yatenga"; "List of rulers of the Northern state of Gonja"; "Kingdom of Gonja") and an independent list:
WorldStatesmen "Ghana traditional states" (Asanteman, Akwamu, Denkyira, Bono-Tekyiman, the Fanti Confederation, Dagomba, Gonja, Mamprusi,
Nanumba, Wa, Gyaaman, Akyem, Gã, Anlo) and "Burkinabe traditional states" (Wogodogo, Yatenga, Tenkodogo, Nungu), read 2026-11-25; the
French Wikipedia ("Mogho Naaba", "Royaume du Yatenga"); Britannica ("Wagadugu kingdom", "Ouagadougou": search extracts); Cliopatria v0.21
("Ashanti Empire").
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations, a crosswalk row and ratings (rubric v2.1).
No flags (§7c: Asante's infobox image is the Asanteman flag of 1935, after the end; none for the others); no administrations (W10: the Gold
Coast colony, the Ashanti protectorate, the Northern Territories and German Togoland go with the modern states in B11).
PROPOSED 2026-11-25 (S305). Report notes/sessions/2026-11-25-S305-G13-B8.md. Templates: changes/S304_G13_B7.py, changes/S303_G13_B6.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The chronology of Wogodogo: 'a' the short chronology (Oubri c. 1495, as the screening; Britannica "founded in the 15th century",
     Dulugu "1796?–1825?"): the span from c. 1495, Oubri as a floruit row and the dated rows from Naaba Zana (c. 1690, WorldStatesmen);
     Tiendrebeogo's 18 reigns between them (1244–1605 in his long chronology) named in the span note, not entered | 'b' the long chronology
     (enwiki and frwiki after Tiendrebeogo): start 1182, all 32 rulers to Wobgo with his dates (`disputed`), first phase 1182–1495 added.
  D2 The end of Dagbon: 'a' 1899: Andani II died in August 1899 and Dagbon was partitioned between the Gold Coast and German Togoland (14
     November 1899); the Germans installed his successor by force (April 1900, V1) | 'b' 1896: the Battle of Adibo, the Germans' sack of
     Yendi and their occupation of the capital and the east (WorldStatesmen, 5 December 1896).
  D3 Eight tested states that may pass — DECIDED by Xuhui (2026-11-25) after the W3/W7 trace (report §3a): Akwamu continues at Akwamufie to
     1886 (P00797 extended); Mamprugu, Nungu and Gyaman added in this batch (W3: a tested state that passes is added in the batch that tests
     it); Anlo carried to B9 (the Ewe and Popo coast); the Fante, Akyem Abuakwa and Sanwi carried to B11 (the Gold Coast and Côte d'Ivoire);
     none to an adds-only batch.
Run from the repo root:  python changes/S305_G13_B8.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S305')
DATE = '2026-11-25'
W, CLIO = 'enwiki', 'cliopatria'
BON, AKW, DEN, ASA, FAN = 'P00505', 'P00797', 'P00822', 'P00857', 'P01031'
SON, KON, SAM = 'P00731', 'P00865', 'P01039'
TAG = ('S3-G13-B8 (S305): ', 'S3-G13-B8（S305）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI, FL, UN, EX, CE, DE = 'circa', 'floruit', 'unknown', 'exact', 'century', 'decade'

# ------------------------------------------------------------------ sources (2026-11-25); keys must not shadow the precision constants (S304)
S = dict(
    AK=('enwiki_akan_g13b8', 'English Wikipedia, "Asante Empire", "List of rulers of Asante", "Bono State", "Akwamu Empire", "Kingdom of Denkyira", "Fante '
        'Confederacy", "Fante people", "Old Akyem", "Akyem Abuakwa", "Kingdom of Aowin", "Adanse", "Wasa people", "Kingdom of Sanwi", "Anlo Ewe", "Kingdom of '
        'Notsé", "Kingdom of Gyaman", "Bondoukou", "Akwamufie", "List of rulers of Gã (Nkran)" (read through the API in the built-in browser, S305)',
        'https://en.wikipedia.org/wiki/Asante_Empire',
        'Asante: Feyiase 1701, Osei Tutu d. c. 1717, defeat on the Pra 1717, Bono conquered 1722–1723, war with Akyem 1742, Gonja (Kpembe) 1745 and 1751, '
        'Dagomba conquered in the early 1770s, the Ashanti–Fante War 1807, Fante absorbed by 1816, Bowdich 1817, the Anglo-Ashanti wars from 1824, Prempeh I '
        'surrendered 20 January 1896; infobox 259,000 km², 3–4 million (19th century), "constitutional elective monarchy". Bono: expanded under Ameyaw and '
        'Obunumankoma in the second half of the 15th century, declined in the 17th, conquered 1722–1723, "Bonnoe" on the Dutch map of 1629; Meyerowitz\'s '
        'list of 37 rulers from 1295 rejected (Warren). Akwamu: "diefachtich volck" on the 1629 map, Ansa Sasraku I attacked Accra 1677, Ladoku 1679, Small '
        'Accra, Osu and Labadi 1680–1681, Agona 1689, joint rule of Addo Panin and Basua, Christiansborg 1693, Ado, Akonno from 1703, Whydah tributary, peak '
        'c. 1710, Nyanaoase destroyed 1730, a smaller state at Akwamufie in the early 1730s (infobox: 1730 as empire, 1886 as independent kingdom). Denkyira: '
        'capital Abankeseso, Aowin defeated c. 1677, embassies of 1692, Boamponsem d. 1694, Assin conquered 1698, Feyiase 1701, risings 1706–1707 and 1823. '
        'Fante Confederacy: Mankessim January 1868, constitution of November 1871, collapsed by 1873.'),
    VO=('enwiki_volta_g13b8', 'English Wikipedia, "Kingdom of Dagbon", "Yaa Naa", "List of kings of Dagbon", "Mossi Kingdoms", "List of rulers of Wogodogo", '
        '"List of rulers of the Mossi state of Yatenga", "List of rulers of the Mossi state of Tenkodogo", "List of rulers of the Gurma Mossi state of Nungu", '
        '"Kingdom of Gonja", "List of rulers of the Northern state of Gonja", "Mamprusi people", "Nalerigu", "Gambaga", "Fada N\'gourma", "Nanumba people", "Kingdom of Wala" (built-in browser, S305)',
        'https://en.wikipedia.org/wiki/Yaa_Naa',
        'Dagbon: Yaa Naas from Nyagse (1416) to Andani (1876–1899), Yendi bigger than Kumasi by 1788, Salaga neutral zone 1888, the Germans at Adibo and Yendi '
        '1896, partition 1899, Alasan installed by a German expedition (April 1900). Mossi: Askia Muhammad\'s holy war 1497; Tiendrebeogo\'s chronology (Oubri '
        '1182) and the shorter one (Oubri c. 1495); Zombré moved the capital to Ouagadougou; Ferguson\'s treaty 1894; the French took the kingdoms 1896. Yatenga: '
        'Yadega c. 1540, Kango 1754–1787, Baongo to May 1894. Gonja: Jakpa Yagbongwura 1675, Daboya taken from Dagomba, Abbas sacked Buna 1709, Asante wars on '
        'Kpembe 1745 and 1751, independent again 1874, the Kpembe–Dagbon war and Salaga destroyed 1892, British occupation 1897, the last chief joined the Gold '
        'Coast 1899; the Kitab Ghunja written in the mid-1700s.'),
    FR=('frwiki_mossi_g13b8', 'French Wikipedia, "Mogho Naaba", "Royaume du Yatenga" (built-in browser, S305)', 'https://fr.wikipedia.org/wiki/Royaume_du_Yatenga',
        'Mogho Naaba: the court list recited each morning (Ouedraogo to Baongo II, Oubri 1182–1244); no authority over Tenkodogo, Fada N\'Gourma, Boussouma and '
        'Ouahigouya. Yatenga: Fage (1964) overturned the colonial chronology; Yadega, Yolomfaogoma and Kourita in conflict with Songhai; Askia Muhammad\'s defeat '
        'of 1498; Ouahigouya founded by Naaba Kango in 1787; French protectorate (1895/1896).'),
    WGH=('worldstatesmen_ghana_native', 'WorldStatesmen, "Ghana traditional states": Asanteman, Akwamu, Akyem Abuakwa and Kotoku, Bono-Tekyiman, Denkyira, '
         'Fanti Confederation, Gã (Nkran), Gyaaman, Dagomba, Gonja, Mamprusi, Nanumba, Wa, Anlo (built-in browser, S305)',
         'https://www.worldstatesmen.org/Ghana_native.html',
         'The independent list: Asantehenes from Osei Tutu I (1701–1717, Kumasehene from 1675) to Kwaku Dua III Asamu (26 March 1888 – 20 January 1896), '
         'regents and councils; Akwamuhenes from 1699; Denkyirahenes from Mumunumfi (1620, Agonahene from 1588); Ya-Nas from 1699 in fifteen-year steps; '
         'Yagbongwuras from Jakpa (1675) with a gap 1712–1835; Nayiiris of Mamprusi from 1688; Gyaamanhenes from c. 1701; Gã Mantses from 1635.'),
    WMO=('worldstatesmen_burkina_native_mossi', 'WorldStatesmen, "Burkinabe traditional states": Wogodogo, Yatenga, Tenkodogo, Nungu (built-in browser, S305)',
         'https://www.worldstatesmen.org/Burkina_Faso_native.html',
         'Moogo-naabas from Naaba Zana (c. 1690) to Wobgo (1889 – 21 January 1897; Gold Coast exile from 1 September 1896); French occupation 1 September 1896, '
         'protectorate 20 January 1897. Yatenga naabas from Piiyo I (to 1754) to Bulli (June 1895 – 1899); French protectorate 18 May 1895. Tenkodogo: no '
         'dated ruler before Naaba Korongo (c. 1894). Nungu: nunbados from Lissoangui (1684–1709); French protectorate 20 January 1895.'),
    IND=('volta_akan_independent_g13b8', 'Encyclopaedia Britannica, "Wagadugu kingdom" and "Ouagadougou" (search extracts, S305)',
         'https://www.britannica.com/place/Wagadugu-kingdom',
         'Independent: the Mossi kingdoms such as Wagadugu and Yatenga "seem to have been erected about the 15th" century; Ouagadougou the seat of the historic '
         'kingdom of Wagadugu (founded in the 15th century); "Islam became the religion of the kings under Naba Dulugu (ruled 1796?–1825?)".'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms
for f_ in [dict(id='place.yendi', en='Yendi', zh='延迪', note_en='Capital of Dagbon (the Ya Naa\'s seat)', note_zh='达戈姆巴王国之都（亚纳驻地）', modern_en='Yendi',
                modern_zh='延迪', country='GHA'),
           dict(id='place.ouahigouya', en='Ouahigouya', zh='瓦希古亚', note_en='Capital of Yatenga, founded by Naaba Kango (1787, frwiki)', note_zh='亚滕加之都，纳巴·康戈所建（1787年，法文维基）',
                modern_en='Ouahigouya', modern_zh='瓦希古亚', country='BFA'),
           dict(id='place.yagbum', en='Yagbum', zh='亚格布姆', note_en='Seat of the Yagbongwura of Gonja (with Old Buipe)', note_zh='贡贾亚邦乌拉驻地（与旧布伊佩）',
                modern_en='Yagbum, near Damongo', modern_zh='达蒙戈附近之亚格布姆', country='GHA')]:
    d.add_term('places', source=VO, **f_)
d.add_term('languages', source=VO, id='lang.dagbani', en='Dagbani', zh='达格巴尼语', parent='lang.atlantic_congo', level='language', iso639_3='dag')
d.add_term('languages', source=VO, id='lang.gonja', en='Gonja', zh='贡贾语', parent='lang.atlantic_congo', level='language', iso639_3='gjn')
d.add_term('ethnic_groups', source=VO, id='eth.dagomba', en='Dagomba', zh='达戈姆巴', parent='eth.atlantic_congo_peoples', level='people')
d.add_term('ethnic_groups', source=VO, id='eth.gonja', en='Gonja', zh='贡贾', parent='eth.atlantic_congo_peoples', level='people',
           note_en='The Ngbanya ruling estate of Mande origin and the peoples under it', note_zh='曼德起源之恩巴尼亚统治阶层及其治下诸民族')
for tid, en, zh, nen, nzh in [('title.mogho_naaba', 'Mogho Naaba', '莫戈纳巴', 'King of Wogodogo (Ouagadougou), "ruler of the world"', '瓦加杜古王，“世界之主”'),
                              ('title.yatenga_naaba', 'Yatenga Naaba', '亚滕加纳巴', 'King of Yatenga; some styled rima', '亚滕加王；部分称“里马”'),
                              ('title.ya_naa', 'Ya Naa', '亚纳', 'King of Dagbon, "king of strength"', '达戈姆巴王，“力量之王”'),
                              ('title.yagbongwura', 'Yagbongwura', '亚邦乌拉', 'Paramount ruler of Gonja (from 1675)', '贡贾最高统治者（1675年起）')]:
    d.add_term('titles', source=VO, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='m')


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


SRC = {BON: ';'.join((W, AK, WGH)), AKW: ';'.join((W, AK, WGH)), DEN: ';'.join((W, AK, WGH)), ASA: ';'.join((W, AK, WGH, CLIO)), FAN: ';'.join((W, AK, WGH))}
LEG = (BON, AKW, DEN, ASA, FAN)

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. labels and spans (legacy)
d.set_polity(BON, source=SRC[BON], enwiki='Bono State', wikidata='Q1248546', evidence_tier='B', present_day_codes='GHA')
d.set_polity(AKW, source=SRC[AKW], enwiki='Akwamu Empire', wikidata='Q1791839', evidence_tier='A', founder_en='Otomfo Asare', founder_zh='奥托姆福·阿萨雷',
             present_day_codes='GHA;TGO;BEN')
d.set_polity(DEN, source=SRC[DEN], enwiki='Kingdom of Denkyira', wikidata='Q1164302', evidence_tier='A', present_day_codes='GHA')
d.set_polity(ASA, source=SRC[ASA], enwiki='Asante Empire', wikidata='Q722071', evidence_tier='A', founder_en='Osei Tutu I', founder_zh='奥塞·图图一世',
             present_day_codes='GHA;CIV;TGO')
d.set_polity(FAN, source=SRC[FAN], enwiki='Fante Confederacy', wikidata='Q1395929', evidence_tier='A', present_day_codes='GHA')

assert [(s['start'], s['end']) for s in d.spans(BON)] == [('1450', '1723')]
d.set_span(BON, 1, start_precision=CI, end_precision=EX, certainty=DI, source=SRC[BON],
           note_en=TAG[0] + 'The first Akan state, centred on Bono Manso north of the forest: Bono traditions trace the people from Amowi near Nkoranza to Yefri and '
           'Bono Manso, which archaeology dates as settled by the 13th century and a centre of trade by the 14th–15th (Effah-Gyamfi). Counted from c. 1450, when '
           'Ameyaw and Obunumankoma expanded the state over the surrounding settlements (second half of the 15th century, enwiki); it traded gold and kola through '
           'Begho, and Dewoman and Nyafoman owed it allegiance. It declined in the 17th century (drought, dynastic disputes, changing trade). Ends with the Asante '
           'conquest under Opoku Ware (1722–1723; the Kitab Ghunja records the attack on Takyiman in 1722/23, a Dutch letter of 1724 the battle); the royal line '
           'was re-established at Takyiman under Asante by 1740 (recorded by WorldStatesmen as Bono-Tekyiman). Meyerowitz\'s list of 37 rulers from 1295 could '
           'not be confirmed at Techiman (Rattray, Warren; enwiki) and is not used (I4 v1.16). Traditional (nominal) start: 1000 (Bono Manso settled about 1000 '
           'by tradition; Asaman led the Bono from Amowi). Evidence tier B (I4 v1.24): first contemporary record 1629 ("Bonnoe" on a Dutch map), in the second '
           'half (midpoint 1586).',
           note_zh=TAG[1] + '森林以北以博诺曼索为中心之首个阿坎国家：博诺传说谓其民自恩科兰扎附近之阿莫维迁至耶弗里与博诺曼索，考古定其13世纪已有人居、14—15世纪为商业中心（埃法-加姆菲）。'
           '自约1450年起算，时阿梅亚乌与奥布努曼科马扩张国家于周围聚落（15世纪后半，英文维基）；经贝戈贸易黄金与可乐果，德沃曼与尼亚福曼效忠之。17世纪衰落（干旱、王族纷争、贸易变迁）。'
           '奥波库·瓦雷治下阿散蒂征服而止（1722—1723年；《贡贾编年史》载1722/23年攻塔基曼，1724年荷兰书信载其战）；王系至1740年于阿散蒂治下在塔基曼重建（WorldStatesmen作博诺-'
           '特基曼）。迈耶罗维茨1295年起37王之表未能于特奇曼证实（拉特雷、沃伦；英文维基），不采用（I4 v1.16）。传统（名义）起始：1000年（依传说博诺曼索约1000年建；阿萨曼率博诺人出'
           '阿莫维）。证据等级B（I4 v1.24）：最早同时代记载为1629年（荷兰地图上之“Bonnoe”），在后半期（中点1586年）。')

assert [(s['start'], s['end']) for s in d.spans(AKW)] == [('1550', '1730')]
d.set_span(AKW, 1, end=1886, start_precision=CI, end_precision=EX, certainty=DI, source=SRC[AKW],
           note_en=TAG[0] + 'The Akan state of the Akwamu: by tradition a branch of the ruling lineage of Twifo-Heman under Otomfo Asare broke away and founded '
           'Asamankese (16th century; "1505" in WorldStatesmen); the capital moved to Nyanaoase (c. 1620s–1630s). The Dutch map of 1629 calls the Akwamu "a '
           'predatory nation" for their control of the trade routes; a report of 1646 places "Oquie" north of Great Accra. Under Ansa Sasraku I it conquered the '
           'Ga kingdom of Accra (1677–1681) and Ladoku (1679) and Agona (1689); under Basua it seized Christiansborg (1693); under Ado it crossed the Volta (1702) '
           'and made Whydah a tributary; under Akonno (from 1703) it reached its peak about 1710, from Ouidah to Winneba (R2 a: F3 met as the holder of Accra and '
           'Ladoku). A coalition led by Akyem destroyed Nyanaoase and occupied the western lands (1730–1731); the same house formed a smaller state at Akwamufie in '
           'the early 1730s, its Akwamuhenes dated without a break (WorldStatesmen), regained some influence east of the Volta in the later 18th century and kept '
           'its autonomy in the 19th, allied with Asante (tested singly after c. 1730, R2 a; S305 D3: not a gap, the same house and the same year). Ends with its '
           'incorporation into the Gold Coast colony (1886; enwiki infobox "1886 as independent kingdom"); an agreement with Britain (1867) had preceded it. '
           'Evidence tier A (I4 v1.24): first contemporary record 1629 (the Dutch map), within the first half (midpoint 1718).',
           note_zh=TAG[1] + '阿克瓦穆人之阿坎国家：依传说特威福-赫曼统治世系一支于奥托姆福·阿萨雷率领下分出，建阿萨曼凯塞（16世纪；WorldStatesmen作1505年）；后迁都尼亚诺阿塞'
           '（约1620—1630年代）。1629年荷兰地图称阿克瓦穆人为“掠夺之民”，因其控制商路；1646年报告置“奥基”于大阿克拉以北。安萨·萨斯拉库一世时征服阿克拉之加王国（1677—1681年）、'
           '拉多库（1679年）与阿戈纳（1689年）；巴苏阿时夺克里斯蒂安斯堡（1693年）；阿多时渡沃尔特河（1702年），以维达为藩属；阿孔诺（1703年起）时约1710年达于极盛，自维达至温尼巴'
           '（R2 a：作为阿克拉与拉多库之主符合F3）。阿基姆所领联军毁尼亚诺阿塞、占西部之地（1730—1731年）；同一家族1730年代初于阿克瓦穆菲立一较小国家，其王连续有年代（WorldStatesmen），'
           '18世纪后期于沃尔特河以东复有影响，19世纪保持自治，与阿散蒂结盟（约1730年后单独检验，R2 a；S305 D3：非中断，同一家族、同年延续）。并入黄金海岸殖民地（1886年；英文维基信息框'
           '“1886年止，作为独立王国”）而止；此前曾与英国订约（1867年）。证据等级A（I4 v1.24）：最早同时代记载为1629年（荷兰地图），在前半期内（中点1718年）。')

assert [(s['start'], s['end']) for s in d.spans(DEN)] == [('1620', '1701')]
d.set_span(DEN, 1, start_precision=CI, end_precision=EX, certainty=PR, source=SRC[DEN],
           note_en=TAG[0] + 'The Akan kingdom of Denkyira in the Ofin–Pra basin: the Agona state of Mumunumfi (Agonahene from 1588) took the name Denkyira about 1620 '
           '(WorldStatesmen); its capital Abankeseso became an "imperial capital" by about 1680 (Kea). By the mid-17th century the dominant Akan power of the basin, '
           'it defeated Sefwi, Wassa and Aowin (c. 1677) and held the western gold routes to the forts between Komenda and Assini, conquered Assin (1698) and '
           'received Dutch, English and Brandenburg envoys (1692) (R2 a: F3 met). After Boa Amponsem I\'s death (1694) Ntim Gyakari attacked Kwaaman (1701). '
           'Ends with Osei Tutu\'s victory at Feyiase (1701), after which Denkyira paid tribute to Asante; its risings of 1706–1707 and 1823 failed (recorded). '
           'Evidence tier A (I4 v1.24): first contemporary record 1629 (the Dutch map), within the first half (midpoint 1660).',
           note_zh=TAG[1] + '奥芬—普拉河流域之阿坎王国登基拉：穆穆恩菲之阿戈纳国（1588年起为阿戈纳王）约1620年改称登基拉（WorldStatesmen）；其都阿班凯塞索约1680年已成“帝都”（基亚）。'
           '17世纪中叶为该流域之首强，败塞夫维、瓦萨与阿奥温（约1677年），掌通往科门达至阿西尼间诸堡之西部金路，征服阿辛（1698年），接待荷兰、英格兰与勃兰登堡使节（1692年）（R2 a：'
           '符合F3）。博阿·安蓬塞姆一世死（1694年）后，恩蒂姆·贾卡里攻夸曼，奥塞·图图于费亚塞获胜（1701年）而止，此后登基拉向阿散蒂纳贡；其1706—1707年与1823年之起事皆败'
           '（已记录）。证据等级A（I4 v1.24）：最早同时代记载为1629年（荷兰地图），在前半期内（中点1660年）。')

assert [(s['start'], s['end']) for s in d.spans(ASA)] == [('1701', '1896')]
d.set_span(ASA, 1, start_precision=EX, end_precision=EX, certainty=C, source=SRC[ASA],
           note_en=TAG[0] + 'The Akan union of Asanteman under the Asantehene at Kumasi: Osei Tutu, Kumasehene from about 1675–1695, and Okomfo Anokye united the '
           'Oyoko and allied states under the Golden Stool and defeated Denkyira at Feyiase (1701). Opoku Ware conquered Bono (1722–1723), Akyem (1742) and '
           'eastern Gonja (1745, 1751); Dagomba was conquered in the early 1770s; Osei Bonsu absorbed the Fante (1807–1816) and reached the coast. The five '
           'Anglo-Ashanti wars followed from 1823; Kumasi was burnt in 1874 (Treaty of Fomena) and civil war divided the state (1883–1888). Ends when the British '
           'occupied Kumasi and Prempeh I surrendered (20 January 1896; protectorate 27 August 1896, WorldStatesmen); the War of the Golden Stool (1900) and the '
           'annexation (1 January 1902) followed. Nominal end: 1935 (the Asanteman Confederacy and the Asantehene restored under British rule). The Kwaaman and '
           'Kumaseman chiefs before 1701 (from c. 1570, enwiki) are not entered (a Denkyira tributary before Feyiase). Evidence tier A (I4 v1.24): first '
           'contemporary record Dutch reports from 1701 (Bosman), within the first half (midpoint 1798).',
           note_zh=TAG[1] + '库马西阿散蒂王治下阿散蒂曼之阿坎联盟：约1675—1695年起为库马塞王之奥塞·图图与奥孔福·阿诺基以金凳统合奥约科及诸盟邦，于费亚塞败登基拉（1701年）。'
           '奥波库·瓦雷征服博诺（1722—1723年）、阿基姆（1742年）与贡贾东部（1745、1751年）；1770年代初征服达戈姆巴；奥塞·邦苏并芳蒂（1807—1816年），达于海岸。1823年起有五次英阿'
           '战争；1874年库马西被焚（福梅纳条约），内战分裂其国（1883—1888年）。英军占库马西、普伦佩一世投降（1896年1月20日；1896年8月27日保护，WorldStatesmen）而止；其后为金凳之战'
           '（1900年）与吞并（1902年1月1日）。名义终止：1935年（英国统治下恢复阿散蒂曼联盟与阿散蒂王）。1701年前之夸曼与库马塞曼诸酋（约1570年起，英文维基）未录入（费亚塞之前为登基拉'
           '之纳贡者）。证据等级A（I4 v1.24）：最早同时代记载为1701年起之荷兰报告（博斯曼），在前半期内（中点1798年）。')

assert [(s['start'], s['end']) for s in d.spans(FAN)] == [('1868', '1873')]
d.set_span(FAN, 1, start_precision=EX, end_precision=EX, certainty=C, source=SRC[FAN],
           note_en=TAG[0] + 'The constitutional confederation of the Fante states and their neighbours: after the Anglo-Dutch exchange of forts (1867) a meeting at '
           'Mankessim (January 1868) joined the Fante paramount chiefs with Twifo and Assin; the confederation raised 15,000 men and blocked the Dutch at Komenda '
           '(February 1868), and the constitution of Mankessim (18 November 1871) set up king-presidents, an executive council of educated merchants and a '
           'representative assembly (I5 confederation, v1.12). Ends when, without British or merchant support, it collapsed (1873) and Fanteland was incorporated '
           'into the Gold Coast colony (protectorate 1874). Evidence tier A (I4 v1.24): its own constitution and letters, and British records.',
           note_zh=TAG[1] + '芳蒂诸国及其邻邦之立宪联盟：英荷交换诸堡（1867年）后，曼凯西姆会议（1868年1月）联合芳蒂诸大酋与特威福、阿辛；联盟集兵一万五千，于科门达阻荷兰人（1868年2月），'
           '曼凯西姆宪法（1871年11月18日）设王-总统、受教育商人主导之行政会议与代表大会（I5联盟，v1.12）。失英国与商人支持而瓦解（1873年）、芳蒂之地并入黄金海岸殖民地（1874年保护）而止。'
           '证据等级A（I4 v1.24）：其本身之宪法与书信，及英国记载。')

# --- new polities (S297 C031, C032, C042, C053; D1 a, D2 a)
DAG_SRC = ';'.join((W, VO, WGH))
WOG_SRC = ';'.join((W, VO, FR, WMO, IND))
YAT_SRC = ';'.join((W, VO, FR, WMO))
GON_SRC = ';'.join((W, VO, WGH))
DAG = d.add_polity(
    fields=dict(name_en='Kingdom of Dagbon', name_zh='达戈姆巴王国', region_id='reg.west_africa', present_day_codes='GHA;TGO', founder_en='Nyagse',
                founder_zh='尼亚格塞', evidence_tier='B', enwiki='Kingdom of Dagbon', wikidata='Q24697413'),
    spans=[dict(start=1416, end=1899, start_precision=CI, end_precision=EX, certainty=DI, source=DAG_SRC,
                note_en=TAG[0] + 'The kingdom of the Dagomba under the Ya Naa (S297 C031): by tradition Naa Gbewaa\'s line came from the north-east and his '
                'grandson Nyagse (1416–1432) conquered the Tindaamba earth-priests and founded the kingdom; the court list of the Yaa Naas (enwiki "Yaa Naa") '
                'dates every reign from Nyagse, reconstructed backwards from the 18th century (`disputed` before 1700). The Gonja under Jakpa took Daboya and the '
                'salt lands (17th century); by 1788 Yendi was said to be bigger than Kumasi and Salaga. Asante conquered Dagomba in the early 1770s and took a '
                'yearly tribute of slaves, cattle and cloth to 1874 (tribute is no failure, R2 a; WorldStatesmen "subjected" from c. 1680). Placed in the Salaga '
                'neutral zone by Britain and Germany (1888), sacked by the Germans at Adibo and Yendi (1896). Ends with Andani II\'s death (August 1899) and the '
                'Anglo-German partition between the Gold Coast and Togoland (14 November 1899; D2 a); a German expedition installed Alasan as Ya Naa (April '
                '1900, V1). The screening\'s c. 1480 had no source; the list\'s first reign is used. Evidence tier B (I4 v1.24): first contemporary record the '
                'Kitab Ghunja (mid-18th century), in the second half (midpoint 1657).',
                note_zh=TAG[1] + '亚纳治下达戈姆巴人之王国（S297 C031）：依传说纳·格贝瓦一系自东北来，其孙尼亚格塞（1416—1432年）征服廷达姆巴土地祭司而建国；亚纳宫廷王表（英文维基'
                '《亚纳》）自尼亚格塞起逐一纪年，系自18世纪上推所得（1700年前`disputed`）。贾克帕治下之贡贾人取达博亚及产盐之地（17世纪）；1788年时称延迪大于库马西与萨拉加。阿散蒂于'
                '1770年代初征服达戈姆巴，岁取奴隶、牲畜与布匹之贡至1874年（纳贡不构成不符，R2 a；WorldStatesmen作约1680年起“臣服”）。1888年英德划为萨拉加中立区，1896年德军于阿迪博与'
                '延迪劫掠。安达尼二世去世（1899年8月）与英德于黄金海岸与多哥间之瓜分（1899年11月14日；D2 a）而止；德国远征军立阿拉桑为亚纳（1900年4月，V1）。筛选所作约1480年无出处；'
                '取王表首个在位。证据等级B（I4 v1.24）：最早同时代记载为《贡贾编年史》（18世纪中叶），在后半期（中点1657年）。')],
    phases=[P(1416, 1648, 'Nyagse and the early Ya Naas', '尼亚格塞与早期诸亚纳',
              'From Nyagse\'s conquests (c. 1416): the earth-priests subdued, the line of Ya Naas from Zuulande to Gungoble, until Zangina (1648).',
              '自尼亚格塞之征服（约1416年）起：降服土地祭司，自祖兰德至贡戈布莱之亚纳世系，至赞吉纳（1648年）止。',
              long_=('the reigns are dated only by the reconstructed court list and no turning point before Zangina is dated', '诸在位仅凭重建之宫廷王表纪年，赞吉纳前无可定之转折')),
            P(1648, 1765, 'Zangina to Andani Jengbariga', '自赞吉纳至安达尼·詹巴里加',
              'From Zangina (1648): the wars with Gonja and the loss of Daboya, the court at Yendi, until Mahami\'s accession (1765).',
              '自赞吉纳（1648年）起：与贡贾之战及失达博亚，延迪之宫廷，至马哈米即位（1765年）止。'),
            P(1765, 1876, 'Tributary of Asante', '阿散蒂之纳贡国',
              'From Mahami (1765): the Asante conquest of the early 1770s and the yearly tribute, Yendi\'s growth, Yakubu and Abdulai, until Andani II (1876).',
              '自马哈米（1765年）起：1770年代初阿散蒂征服与岁贡，延迪之兴，雅库布与阿卜杜拉伊，至安达尼二世（1876年）止。'),
            P(1876, 1899, 'Andani II and the partition', '安达尼二世与瓜分',
              'From Andani II (1876): independence after Asante\'s defeat, the Salaga neutral zone (1888), the war with Kpembe (1892), Adibo (1896), until the '
              'partition (1899).', '自安达尼二世（1876年）起：阿散蒂战败后之独立，萨拉加中立区（1888年），与克彭贝之战（1892年），阿迪博（1896年），至瓜分（1899年）止。')],
    ratings={}, source=DAG_SRC, reason_en='S297 C031 add: the Kingdom of Dagbon (D2 a, to 1899)')
WOG = d.add_polity(
    fields=dict(name_en='Mossi Kingdom of Wogodogo', name_zh='莫西瓦加杜古王国', region_id='reg.west_africa', present_day_codes='BFA', founder_en='Oubri',
                founder_zh='乌布里', evidence_tier='B', enwiki='List of rulers of Wogodogo', wikidata='Q8029064'),
    spans=[dict(start=1495, end=1896, start_precision=CI, end_precision=EX, certainty=DI, source=WOG_SRC,
                note_en=TAG[0] + 'The Mossi kingdom of the Mogho Naaba (S297 C032), the most powerful of the Mossi kingdoms though without authority over '
                'Tenkodogo, Yatenga, Boussouma or the Gurma (enwiki; frwiki): founded by Oubri, grandson of Ouedraogo, as Oubritenga around Guilongou; '
                'Naaba Zombré moved the capital to Ouagadougou. Its chronology is unclear: the court list of 37 reigns recited each morning gives '
                'Tiendrebeogo\'s long chronology (Oubri 1182–1244); other scholars place Oubri about 1495 with shorter reigns (enwiki), and Britannica dates '
                'the kingdom to the 15th century. Counted from c. 1495 on the short chronology (D1 a): the 18 reigns from Naskiemdé to Guirga (1244–1605 in '
                'Tiendrebeogo) are named in the court list but cannot be dated on it and are not entered; WorldStatesmen dates the kings from Naaba Zana (c. '
                '1690). Askia Muhammad of Songhai waged a holy war on the Mossi (1497). Islam became the religion of the kings under Dulugu (Britannica). '
                'Ferguson\'s British treaty (1894) was not acted on (R3 a). Ends when Voulet\'s column took Ouagadougou and Wobgo fled (1 September 1896; '
                'protectorate 20 January 1897, WorldStatesmen); the French installed Sigiri (1897). Evidence tier B (I4 v1.24): no contemporary written record '
                'names its rulers before the 19th century (the Timbuktu chronicles name "the Mossi" without the kingdom).',
                note_zh=TAG[1] + '莫戈纳巴之莫西王国（S297 C032），莫西诸王国中最强者，然于滕科多戈、亚滕加、布苏马或古尔马无权（英文维基；法文维基）：乌埃德拉奥果之孙乌布里于吉隆古一带'
                '所建之乌布里滕加；纳巴·宗布雷迁都瓦加杜古。其纪年不明：每晨诵读之37王宫廷王表给出廷德雷贝奥果之长纪年（乌布里1182—1244年）；他家置乌布里于约1495年而诸王在位较短'
                '（英文维基），不列颠百科定王国于15世纪。依短纪年自约1495年起算（D1 a）：自纳斯基姆德至吉尔加18王（廷德雷贝奥果作1244—1605年）宫廷王表有名，然无从据之纪年，未录入；'
                'WorldStatesmen自纳巴·扎纳（约1690年）起纪年。桑海之阿斯基亚·穆罕默德对莫西人发动圣战（1497年）。杜卢古时伊斯兰成为王室之宗教（不列颠百科）。费格森之英国条约（1894年）'
                '未付诸实施（R3 a）。沃莱纵队取瓦加杜古、沃布戈出逃（1896年9月1日；1897年1月20日保护，WorldStatesmen）而止；法国立西吉里（1897年）。证据等级B（I4 v1.24）：19世纪前无同时代'
                '文字记载其君主（廷巴克图编年史仅称“莫西人”而不及其国）。')],
    phases=[P(1495, 1744, 'Oubritenga and the court list', '乌布里滕加与宫廷王表',
              'From Oubri (c. 1495, short chronology): the kingdom around Guilongou with capitals moving at each accession, Askia Muhammad\'s holy war (1497), the '
              'reigns of the court list, until Zombré (1744).',
              '自乌布里（约1495年，短纪年）起：以吉隆古为中心、都城随即位而迁之王国，阿斯基亚·穆罕默德之圣战（1497年），宫廷王表所载诸王，至宗布雷（1744年）止。',
              long_=('the short chronology dates no reign before Naaba Zana (c. 1690) and no turning point before Zombré', '短纪年于纳巴·扎纳（约1690年）前无可纪之在位，宗布雷前无可定之转折')),
            P(1744, 1783, 'Zombré and the capital at Ouagadougou', '宗布雷与瓦加杜古之都',
              'From Zombré (1744, WorldStatesmen): the capital fixed at Ouagadougou, succession passing to sons, Koom I and Saaga I, until Dulugu (1783).',
              '自宗布雷（1744年，WorldStatesmen）起：定都瓦加杜古，王位改传诸子，库姆一世与萨加一世，至杜卢古（1783年）止。'),
            P(1783, 1850, 'Dulugu, Sawadogo and Islam at court', '杜卢古、萨瓦多果与宫廷之伊斯兰',
              'From Dulugu (1783): Islam the religion of the kings, an imam at court, Sawadogo, Karfo and Baongo I, until Kutu (1850).',
              '自杜卢古（1783年）起：伊斯兰成为王室宗教，宫廷设伊玛目，萨瓦多果、卡尔福与巴翁戈一世，至库图（1850年）止。'),
            P(1850, 1896, 'Kutu, Sanem and Wobgo', '库图、萨内姆与沃布戈',
              'From Kutu (1850): wars among the Mossi, Krause (1888) and Monteil (1891) refused, Ferguson\'s treaty (1894), until Voulet took Ouagadougou (1896).',
              '自库图（1850年）起：莫西诸国相争，拒克劳泽（1888年）与蒙泰伊（1891年），费格森条约（1894年），至沃莱取瓦加杜古（1896年）止。')],
    ratings={}, source=WOG_SRC, reason_en='S297 C032 add: the Mossi Kingdom of Wogodogo (D1 a, short chronology)')
YAT = d.add_polity(
    fields=dict(name_en='Mossi Kingdom of Yatenga', name_zh='莫西亚滕加王国', region_id='reg.west_africa', present_day_codes='BFA;MLI', founder_en='Yadega',
                founder_zh='亚德加', evidence_tier='B', enwiki='List of rulers of the Mossi state of Yatenga', wikidata='Q23668714'),
    spans=[dict(start=1540, end=1895, start_precision=CI, end_precision=EX, certainty=DI, source=YAT_SRC,
                note_en=TAG[0] + 'The northern Mossi kingdom of the Yatenga Naaba (S297 C042), formerly Rawatenga and Gitti (Zandoma), its armies of cavalry the '
                'strongest of the Mossi: counted from Naaba Yadega (c. 1540, enwiki), sometimes considered its founder. The colonial chronology placed its origin '
                'in the 11th century and tied it to the Mossi capture of Timbuktu in the Tarikh al-Sudan; Fage (1964) overturned it (frwiki), and Askia '
                'Muhammad\'s defeat of the Mossi (1497–1498) falls before Yadega. Kango, exiled to Ségou by his cousin Wabgho, returned (1757) and founded the '
                'capital Ouahigouya (1787, frwiki); the rima of the following reigns resisted the Fula jihads. Divided by civil war from 1877 (Woboga exiled). '
                'Ends with the French protectorate (18 May 1895; WorldStatesmen), the French having taken Bulli\'s side against Sidiyete (R3 a: acted on). '
                'Evidence tier B (I4 v1.24): no contemporary written record names its rulers before the 19th century.',
                note_zh=TAG[1] + '亚滕加纳巴之北方莫西王国（S297 C042），旧称拉瓦滕加与吉蒂（赞多马），其骑兵为莫西诸国最强：自纳巴·亚德加（约1540年，英文维基）起算，或视之为开国者。殖民时代'
                '纪年将其起源置于11世纪，并系之于《苏丹史》所载莫西人取廷巴克图；法格（1964年）推翻之（法文维基），阿斯基亚·穆罕默德败莫西人（1497—1498年）在亚德加之前。康戈为其堂兄弟'
                '瓦布戈逐至塞古，后复位（1757年），建都瓦希古亚（1787年，法文维基）；其后称“里马”诸王抗拒富拉圣战。1877年起内战分裂（沃博加出亡）。法国保护（1895年5月18日；'
                'WorldStatesmen）而止，法国已助布利攻西迪耶特（R3 a：已付诸实施）。证据等级B（I4 v1.24）：19世纪前无同时代文字记载其君主。')],
    phases=[P(1540, 1754, 'Yadega and the early naabas', '亚德加与早期诸纳巴',
              'From Yadega (c. 1540): the conquest of Zondoma, the naabas of the court list, until Piiyo I\'s death (1754).',
              '自亚德加（约1540年）起：征服宗多马，宫廷王表所载诸纳巴，至皮约一世去世（1754年）止。',
              long_=('the naabas before Piiyo I are undated in both lists and no turning point is dated', '皮约一世前诸纳巴两表皆无年代，亦无可定之转折')),
            P(1754, 1787, 'Kango\'s wars and Ouahigouya', '康戈之战与瓦希古亚',
              'From the succession war of 1754: Kango exiled by Wabgho, his return with Bambara help (1757), until the founding of Ouahigouya and his death (1787).',
              '自1754年继位之战起：康戈为瓦布戈所逐，借班巴拉之助复位（1757年），至建瓦希古亚并去世（1787年）止。'),
            P(1787, 1850, 'The rima from Saaga to Totebaldbo', '自萨加至托特巴尔德博之里马',
              'From Saaga (1787): the rima, the Fula jihads repulsed, short reigns after 1822, until Totebaldbo\'s death (1850).',
              '自萨加（1787年）起：诸里马，击退富拉圣战，1822年后在位短促，至托特巴尔德博去世（1850年）止。'),
            P(1850, 1895, 'Yemde, the civil wars and the French', '耶姆德、内战与法国',
              'From Yemde (1850): the long reign of Yemde, the civil wars from 1877, Baongo and Bulli, until the French protectorate (1895).',
              '自耶姆德（1850年）起：耶姆德之长治，1877年起之内战，巴翁戈与布利，至法国保护（1895年）止。')],
    ratings={}, source=YAT_SRC, reason_en='S297 C042 add: the Mossi Kingdom of Yatenga (to 1895)')
GON = d.add_polity(
    fields=dict(name_en='Kingdom of Gonja', name_zh='贡贾王国', region_id='reg.west_africa', present_day_codes='GHA', founder_en='Sumaila Ndewura Jakpa',
                founder_zh='苏迈拉·恩德乌拉·贾克帕', evidence_tier='A', enwiki='Kingdom of Gonja', wikidata='Q131543233'),
    spans=[dict(start=1675, end=1897, start_precision=CI, end_precision=EX, certainty=PR, source=GON_SRC,
                note_en=TAG[0] + 'The kingdom of the Ngbanya estate of Mande origin between the Black and White Volta (S297 C053): a Mande expedition from Mali settled '
                'at Buipe in the mid-16th century (Naba, 1552–1582, in one written history), and the Ngbanya under Sumaila Ndewura Jakpa conquered the country, '
                'took Daboya and the salt lands from Dagomba and established the paramount Yagbongwura (1675, WorldStatesmen; the divisional chiefs rotating to '
                'the paramountcy), with Yagbum and Buipe as seats. Abbas sacked Buna (1709); the succession was contested in the 18th century, and the Kitab '
                'Ghunja, its chronicle, was written at Buipe in the mid-1700s. Asante made war on the eastern division of Kpembe (1745, 1751) and held Gonja as a '
                'tributary to 1874 (tribute is no failure); independent again after the Anglo-Asante war, it lost the east in the Kpembe–Dagbon war (1892, '
                'Salaga destroyed) and its west to Samori\'s son (late 1880s). Ends when Britain occupied most of Gonja and compelled the chiefs to join the Gold '
                'Coast colony (1897; Kpembe and Bole\'s treaty of 1895 acted on, R3 a); the last independent chief at Salaga joined in 1899 (enwiki). Nominal '
                'start: 1552 (Naba\'s settlement at Buipe). Evidence tier A (I4 v1.24): first contemporary record Delisle\'s map (1709) and the Kitab Ghunja '
                '(mid-18th century), within the first half (midpoint 1786).',
                note_zh=TAG[1] + '黑、白沃尔特河间曼德起源之恩巴尼亚阶层之王国（S297 C053）：一支来自马里之曼德远征队16世纪中叶定居布伊佩（某成文史载纳巴1552—1582年），恩巴尼亚人于苏迈拉·'
                '恩德乌拉·贾克帕率领下征服其地，自达戈姆巴取达博亚及产盐之地，立最高统治者亚邦乌拉（1675年，WorldStatesmen；由诸分区酋长轮任），以亚格布姆与布伊佩为驻地。阿巴斯劫布纳'
                '（1709年）；18世纪继位有争，其编年史《贡贾编年史》于18世纪中叶写于布伊佩。阿散蒂攻东部之克彭贝分区（1745、1751年），以贡贾为纳贡国至1874年（纳贡不构成不符）；英阿战后复独立，'
                '于克彭贝—达戈姆巴之战失东部（1892年，萨拉加被毁），于萨摩里之子失西部（1880年代末）。英国占贡贾大部并迫诸酋加入黄金海岸殖民地（1897年；1895年克彭贝与博莱之条约已付诸实施，'
                'R3 a）而止；萨拉加末一独立酋长1899年加入（英文维基）。名义起始：1552年（纳巴定居布伊佩）。证据等级A（I4 v1.24）：最早同时代记载为德利尔地图（1709年）与《贡贾编年史》'
                '（18世纪中叶），在前半期内（中点1786年）。')],
    phases=[P(1675, 1712, 'Jakpa and the conquests', '贾克帕与征服',
              'From the first Yagbongwura (1675): Jakpa\'s conquests and Daboya, the contested successions of 1697–1699, Abbas and the sack of Buna (1709), until '
              'Mahama Labayiru\'s death (1712).',
              '自首任亚邦乌拉（1675年）起：贾克帕之征服与达博亚，1697—1699年之继位纷争，阿巴斯与劫布纳（1709年），至马哈马·拉巴伊鲁去世（1712年）止。'),
            P(1712, 1751, 'The rotating paramountcy', '轮任之最高统治',
              'From Bure Lanyon (1712): the divisions rotating to the paramountcy, the contest of Safo and Kali, the Kitab Ghunja, until the Asante war on Kpembe '
              '(1751).', '自布雷·兰扬（1712年）起：诸分区轮任最高统治，萨福与卡利之争，《贡贾编年史》，至阿散蒂攻克彭贝（1751年）止。'),
            P(1751, 1874, 'Tributary of Asante', '阿散蒂之纳贡国',
              'From the Asante war of 1751: tribute to Kumasi, the Salaga market, the Yagbongwuras of the 19th century, until Asante\'s defeat (1874).',
              '自1751年阿散蒂之战起：向库马西纳贡，萨拉加市场，19世纪诸亚邦乌拉，至阿散蒂战败（1874年）止。'),
            P(1874, 1897, 'Independence, Salaga and the partition', '独立、萨拉加与瓜分',
              'From Danyagri (1874): independence after the Anglo-Asante war, Samori\'s son in the west, the Kpembe–Dagbon war and Salaga destroyed (1892), the '
              'interregnum, until the British occupation (1897).',
              '自丹亚格里（1874年）起：英阿战后之独立，萨摩里之子据西部，克彭贝—达戈姆巴之战与萨拉加被毁（1892年），空位，至英国占领（1897年）止。')],
    ratings={}, source=GON_SRC, reason_en='S297 C053 add: the Kingdom of Gonja (to 1897)')
for f_ in [dict(id='place.nalerigu', en='Nalerigu', zh='纳莱里古', note_en='Seat of the Nayiiri of Mamprugu, walled by Naa Jeringa', note_zh='曼普鲁古纳伊里驻地，纳·杰林加筑墙',
                modern_en='Nalerigu', modern_zh='纳莱里古', country='GHA'),
           dict(id='place.fada_ngourma', en='Fada N\'Gourma', zh='法达恩古尔马', note_en='Capital of Nungu, the Gurma kingdom', note_zh='古尔马王国农古之都',
                modern_en='Fada N\'Gourma', modern_zh='法达恩古尔马', country='BFA'),
           dict(id='place.bondoukou', en='Bondoukou', zh='邦杜库', note_en='The commercial and administrative centre of Gyaman (Bonduku)', note_zh='贾曼之商业与行政中心（邦杜库）',
                modern_en='Bondoukou', modern_zh='邦杜库', country='CIV'),
           dict(id='place.akwamufie', en='Akwamufie', zh='阿克瓦穆菲', note_en='Seat of the Akwamuhene from the early 1730s', note_zh='1730年代初起为阿克瓦穆王驻地',
                modern_en='Akwamufie', modern_zh='阿克瓦穆菲', country='GHA')]:
    d.add_term('places', source=VO, **f_)
d.add_term('languages', source=VO, id='lang.mampruli', en='Mampruli', zh='曼普鲁利语', parent='lang.atlantic_congo', level='language', iso639_3='maw')
d.add_term('languages', source=VO, id='lang.gurmantche', en='Gourmanchéma', zh='古尔芒切语', parent='lang.atlantic_congo', level='language', iso639_3='gux')
d.add_term('ethnic_groups', source=VO, id='eth.mamprusi', en='Mamprusi', zh='曼普鲁西', parent='eth.atlantic_congo_peoples', level='people')
d.add_term('ethnic_groups', source=VO, id='eth.gurma', en='Gurma', zh='古尔马', parent='eth.atlantic_congo_peoples', level='people')
for tid, en, zh, nen, nzh in [('title.nayiiri', 'Nayiiri', '纳伊里', 'King of Mamprugu (also Mampurugu Naa)', '曼普鲁古王（亦称曼普鲁古纳）'),
                              ('title.nunbado', 'Nunbado', '农巴多', 'King of Nungu, the premier Gurma state', '古尔马诸国之首农古之王'),
                              ('title.gyaamanhene', 'Gyaamanhene', '贾曼王', 'King of Gyaman (also Bronhene)', '贾曼王（亦称布隆王）')]:
    d.add_term('titles', source=VO, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='m')
MAM_SRC = ';'.join((W, VO, WGH))
NUN_SRC = ';'.join((W, VO, WMO))
GYA_SRC = ';'.join((W, AK, WGH))
MAM = d.add_polity(
    fields=dict(name_en='Kingdom of Mamprugu', name_zh='曼普鲁古王国', region_id='reg.west_africa', present_day_codes='GHA;TGO;BFA', founder_en='Atabia',
                founder_zh='阿塔比亚', evidence_tier='B', enwiki='Mamprusi people', wikidata=''),
    spans=[dict(start=1688, end=1899, start_precision=CI, end_precision=EX, certainty=DI, source=MAM_SRC,
                note_en=TAG[0] + 'The kingdom of the Mamprusi under the Nayiiri (Mampurugu Naa), the senior kingdom of the Naa Gbewaa tradition, with its seat at '
                'Nalerigu and Gambaga (S297 C015; S305 D3): counted from Atabia (1688–1742), the first king dated in both lists (enwiki "Mamprusi people"; '
                'WorldStatesmen). The Mamprusi began converting to Islam in the 17th century through Dyula merchants (enwiki). WorldStatesmen names four kings '
                'between Yamusa Jeringa and Mahama Kuluguba without dates (Mahaman Kurugu, Sulimani Apisi, Haruna Bono, Andani Yahaya); enwiki omits them and the '
                'kings of 1850–1901. Ends when the Anglo-German convention placed it in the British sphere (14 November 1899); Gambaga was the capital of the '
                'Northern Territories protectorate from 1901. Traditional (nominal) start: 1450 (the state founded c. 1450, WorldStatesmen). Evidence tier B '
                '(I4 v1.24): no contemporary written record names its rulers before the 19th century.',
                note_zh=TAG[1] + '纳伊里（曼普鲁古纳）治下曼普鲁西人之王国，纳·格贝瓦传统之长王国，以纳莱里古与甘巴加为驻地（S297 C015；S305 D3）：自阿塔比亚（1688—1742年）起算，为两表皆有'
                '年代之首王（英文维基《曼普鲁西人》；WorldStatesmen）。曼普鲁西人17世纪经迪尤拉商人开始改宗伊斯兰（英文维基）。WorldStatesmen于亚穆萨·杰林加与马哈马·库卢古巴之间列四王而无年代'
                '（马哈曼·库鲁古、苏利马尼·阿皮西、哈鲁纳·博诺、安达尼·亚哈亚）；英文维基缺之及1850—1901年诸王。英德协定置之于英国势力范围（1899年11月14日）而止；1901年起甘巴加为北部领地保护地'
                '之首府。传统（名义）起始：1450年（WorldStatesmen：约1450年建国）。证据等级B（I4 v1.24）：19世纪前无同时代文字记载其君主。')],
    phases=[P(1688, 1742, 'Atabia', '阿塔比亚',
              'From Atabia (c. 1688): the long reign of the first dated Nayiiri, Islam among the court and the traders, until his death (1742).',
              '自阿塔比亚（约1688年）起：首位有年代之纳伊里之长治，伊斯兰行于宫廷与商人，至其去世（1742年）止。'),
            P(1742, 1790, 'Yamusa Jeringa and the undated Nayiiris', '亚穆萨·杰林加与无年代诸纳伊里',
              'From Yamusa Jeringa (1742): the walls of Nalerigu, four reigns without dates, until Salifu Saatankugri (1790).',
              '自亚穆萨·杰林加（1742年）起：纳莱里古之城墙，四王无年代，至萨利富·萨坦库格里（1790年）止。'),
            P(1790, 1864, 'Salifu Saatankugri to Azabu Pagri', '自萨利富·萨坦库格里至阿扎布·帕格里',
              'From Salifu Saatankugri (1790): his long reign, Abdurahamani, Dawura and Azabu, until Yamusa Barga (1864).',
              '自萨利富·萨坦库格里（1790年）起：其长治，阿卜杜拉哈马尼、达乌拉与阿扎布，至亚穆萨·巴尔加（1864年）止。'),
            P(1864, 1899, 'Yamusa Barga and the partition', '亚穆萨·巴尔加与瓜分',
              'From Yamusa Barga (1864): the zone between the Gold Coast and Togoland, Ferguson\'s treaties, until the Anglo-German convention (1899).',
              '自亚穆萨·巴尔加（1864年）起：黄金海岸与多哥之间地带，费格森条约，至英德协定（1899年）止。')],
    ratings={}, source=MAM_SRC, reason_en='S297 C015 test passed: the Kingdom of Mamprugu (S305 D3, 1688–1899)')
NUN = d.add_polity(
    fields=dict(name_en='Gurma Kingdom of Nungu', name_zh='古尔马农古王国', region_id='reg.west_africa', present_day_codes='BFA;NER;TGO', founder_en='Lissoangui',
                founder_zh='利索安吉', evidence_tier='B', enwiki='List of rulers of the Gurma Mossi state of Nungu', wikidata=''),
    spans=[dict(start=1684, end=1895, start_precision=CI, end_precision=EX, certainty=DI, source=NUN_SRC,
                note_en=TAG[0] + 'The premier Gurma (Gourmantché) state, centred on Fada N\'Gourma, among a cluster of Gurma states (Bilanga, Pama, Con, Macakoali and '
                'others; not screened in S297, noticed for the G13 close) (S297 C015; S305 D3): in the 16th and 17th centuries the capital of a Gurma state at war with Songhai (enwiki "Fada N\'gourma"). '
                'Counted from Lissoangui (1684–1709), the first nunbado dated in both lists (WorldStatesmen; enwiki "List of rulers of the Gurma Mossi state of '
                'Nungu"); the Buricimba dynasty followed from 1709. enwiki\'s 13 earlier kings from Diaba Lompo (1204) stand on a long chronology of even reigns; '
                'the two lists differ by up to 30 years in the 18th and 19th centuries. Ends when the French arrived at Fada N\'Gourma and the nunbado accepted '
                'their protection (January 1895; 20 January in WorldStatesmen; R3 a: acted on). Traditional (nominal) start: 1204 (Diaba Lompo, enwiki). Evidence '
                'tier B (I4 v1.24): no contemporary written record names its rulers before the 19th century.',
                note_zh=TAG[1] + '以法达恩古尔马为中心之古尔马（古尔芒切）诸国之首，周围有比兰加、帕马、孔、马卡夸利等古尔马诸国（S297未筛选，留待G13收尾）（S297 C015；S305 D3）：16—17世纪为与桑海交战之古尔马'
                '国家之都（英文维基《法达恩古尔马》）。自利索安吉（1684—1709年）起算，为两表皆有年代之首位农巴多（WorldStatesmen；英文维基《古尔马莫西农古国统治者列表》）；1709年起为布里钦巴'
                '王朝。英文维基另列自迪亚巴·隆波（1204年）起13王，依在位整齐之长纪年；两表于18—19世纪相差至30年。法国人至法达恩古尔马、农巴多接受其保护（1895年1月；WorldStatesmen作1月20日；'
                'R3 a：已付诸实施）而止。传统（名义）起始：1204年（迪亚巴·隆波，英文维基）。证据等级B（I4 v1.24）：19世纪前无同时代文字记载其君主。')],
    phases=[P(1684, 1709, 'Lissoangui', '利索安吉',
              'From Lissoangui (c. 1684): the last king before the Buricimba, until Yendabri (1709).', '自利索安吉（约1684年）起：布里钦巴王朝前之末王，至延达布里（1709年）止。'),
            P(1709, 1850, 'The Buricimba dynasty', '布里钦巴王朝',
              'From Yendabri (1709): the Buricimba nunbados from Yembrima to Yempaabu, until Yaabinparigu (1850).', '自延达布里（1709年）起：自延布里马至延帕布之布里钦巴诸农巴多，至亚宾帕里古（1850年）止。'),
            P(1850, 1895, 'Yaabinparigu to the French', '自亚宾帕里古至法国',
              'From Yaabinparigu (1850): his long reign, Yenkoari and Yentugri, Bancandi, until the French protectorate (1895).', '自亚宾帕里古（1850年）起：其长治，延科阿里与延图格里，班坎迪，至法国保护（1895年）止。')],
    ratings={}, source=NUN_SRC, reason_en='S297 C015 test passed: the Gurma kingdom of Nungu (S305 D3, 1684–1895)')
GYA = d.add_polity(
    fields=dict(name_en='Kingdom of Gyaman', name_zh='贾曼王国', region_id='reg.west_africa', present_day_codes='CIV;GHA', founder_en='Kosounou',
                founder_zh='科苏努', evidence_tier='B', enwiki='Kingdom of Gyaman', wikidata='Q1644002'),
    spans=[dict(start=1690, end=1819, start_precision=CI, end_precision=EX, certainty=DI, source=GYA_SRC,
                note_en=TAG[0] + 'The Abron (Bono) kingdom of Gyaman between the Black Volta and the Comoé, with its royal seat at Amanvi and Bonduku as its '
                'commercial centre (S297 C055; S305 D3): Aduana migrants who left Akwamu after a succession dispute in the 17th century extended their authority over '
                'Banda, Jaman and Bonduku (enwiki); counted from Kosounou (to c. 1701), the first Gyamanhene in WorldStatesmen\'s list. Asante defeated Gyaman and '
                'destroyed its capital (1740–1741) and took tribute (tribute is no failure, R2 a); after the revolt of Kwadwo Adinkra Asante invaded (1818) and '
                'declared Gyaman a province with a military occupation and no trade with the coast (1819: V3, a dependency gap begins). Evidence tier B (I4 v1.24): '
                'first contemporary record Bowdich and Dupuis (1817–1820), in the second half (midpoint 1764).',
                note_zh=TAG[1] + '黑沃尔特河与科莫埃河之间阿布隆（博诺）人之贾曼王国，王室驻阿曼维，以邦杜库为商业中心（S297 C055；S305 D3）：17世纪因继位之争离开阿克瓦穆之阿杜阿纳氏移民将其权威'
                '扩及班达、贾曼与邦杜库（英文维基）；自科苏努（至约1701年）起算，为WorldStatesmen王表之首位贾曼王。阿散蒂败贾曼并毁其都（1740—1741年），取其贡（纳贡不构成不符，R2 a）；夸德沃·'
                '阿丁克拉起事后阿散蒂入侵（1818年），宣布贾曼为省，驻军占领，禁其与海岸贸易（1819年：V3，依附中断始）。证据等级B（I4 v1.24）：最早同时代记载为鲍迪奇与杜普伊（1817—1820年），在后半期'
                '（中点1764年）。'),
           dict(start=1875, end=1895, start_precision=CI, end_precision=EX, certainty=DI, source=GYA_SRC,
                note_en='After a dependency gap (1819–1875: an Asante province under military occupation, its war and trade under Asante while its own house went on reigning, WorldStatesmen\'s list unbroken; §3.3a, `disputed`), Gyaman\'s autonomy revived as Asante declined after the British '
                'invasion of Kumasi (1874), tribute ending in 1875 (enwiki). The Gyamanhene signed a French protection treaty (13 November 1888, not acted on: R3 a). '
                'Ends when Samori invaded, burnt the towns and captured the chiefs, and took Bondoukou (1895; held to 1897); WorldStatesmen has the imam of Bonduku '
                'ruling 1895–1898. The French expelled Samori (1897) and divided Gyaman with Britain.',
                note_zh='经依附中断（1819—1875年：阿散蒂驻军占领之省，战和与贸易受制于阿散蒂，本族仍继续在位，WorldStatesmen王表未断；§3.3a，`disputed`），英军入库马西（1874年）后阿散蒂衰落，贾曼复自治，1875年贡止（英文维基）。贾曼王签法国保护条约（1888年11月13日，未付诸实施：'
                'R3 a）。萨摩里入侵、焚其城镇、俘其诸酋并取邦杜库（1895年；据至1897年）而止；WorldStatesmen作1895—1898年由邦杜库伊玛目治理。法国逐萨摩里（1897年），与英国分贾曼。')],
    phases=[P(1690, 1741, 'Kosounou to Abo Kofi', '自科苏努至阿博·科菲',
              'From Kosounou (c. 1690): the Aduana kingdom over Banda, Jaman and Bonduku, Biri Kofi Panyin and Abo Kofi, until the Asante conquest (1741).',
              '自科苏努（约1690年）起：统辖班达、贾曼与邦杜库之阿杜阿纳王国，比里·科菲·潘因与阿博·科菲，至阿散蒂征服（1741年）止。'),
            P(1741, 1819, 'Tributary of Asante', '阿散蒂之纳贡国',
              'From the Asante conquest (1741): tribute to Kumasi, Gyaman\'s gold known in Kumasi, Kwadwo Adinkra\'s revolt, until the province (1819).',
              '自阿散蒂征服（1741年）起：向库马西纳贡，贾曼之金闻于库马西，夸德沃·阿丁克拉之起事，至改为省（1819年）止。'),
            P(1875, 1895, 'The revival and Samori', '复兴与萨摩里',
              'From the end of the tribute (1875): Kwadwo Agyeman, the French treaty (1888), until Samori\'s invasion (1895).',
              '自贡止（1875年）起：夸德沃·阿吉曼，法国条约（1888年），至萨摩里入侵（1895年）止。')],
    ratings={}, source=GYA_SRC, reason_en='S297 C055 test passed: the Kingdom of Gyaman (S305 D3, c. 1690–1819 and 1875–1895)')
for p_ in (DAG, WOG, YAT, GON, MAM, NUN, GYA):
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)
SRC[DAG], SRC[WOG], SRC[YAT], SRC[GON], SRC[MAM], SRC[NUN], SRC[GYA] = DAG_SRC, WOG_SRC, YAT_SRC, GON_SRC, MAM_SRC, NUN_SRC, GYA_SRC
ALL = (BON, AKW, DEN, ASA, FAN, DAG, WOG, YAT, GON, MAM, NUN, GYA)

# relations (the legacy P00822 succeeded_by P00857, 1701, is kept)
d.add_relation(BON, ASA, 'merged_into', start='1723', certainty=PR, source=SRC[BON], note_en='Conquered by Opoku Ware (1722–1723)', note_zh='为奥波库·瓦雷所征服（1722—1723年）')
d.add_relation(DAG, ASA, 'vassal_of', start='1772', end='1874', certainty=DI, source=SRC[DAG], note_en='Tributary from the conquest of the early 1770s to 1874 (enwiki "Asante Empire")',
               note_zh='自1770年代初之征服至1874年为纳贡国（英文维基《阿散蒂帝国》）')
d.add_relation(GYA, ASA, 'vassal_of', start='1741', end='1819', certainty=PR, source=GYA_SRC, note_en='Tributary after the conquest of 1740–1741, a province from 1819 (the gap)',
               note_zh='1740—1741年征服后为纳贡国，1819年起为省（中断期）')
d.add_relation(GON, ASA, 'vassal_of', start='1751', end='1874', certainty=PR, source=SRC[GON], note_en='Tributary after the wars on Kpembe (1745, 1751) to 1874',
               note_zh='克彭贝之战（1745、1751年）后至1874年为纳贡国')

# ------------------------------------------------------------------ 3. re-phasing (§1a)
PH = {}
PH[BON] = d.rephase(BON, [
    P(1450, 1723, 'Bonoman from Ameyaw to the Asante conquest', '自阿梅亚乌至阿散蒂征服之博诺曼',
      'From the expansion under Ameyaw and Obunumankoma (c. 1450): the Begho trade in gold and kola, Dewoman and Nyafoman as dependants, the decline of the '
      '17th century, until the Asante conquest (1723).', '自阿梅亚乌与奥布努曼科马之扩张（约1450年）起：贝戈之黄金与可乐果贸易，德沃曼与尼亚福曼为属邦，17世纪之衰落，至阿散蒂征服（1723年）止。',
      long_=('the decline is dated only to the 17th century and no reign between Obunumankoma and Ameyaw Kwakye I is dated', '其衰落仅可定于17世纪，奥布努曼科马与阿梅亚乌·夸克耶一世间无可纪之在位'))],
    source=SRC[BON])
PH[AKW] = d.rephase(AKW, [
    P(1550, 1677, 'Asamankese and Nyanaoase', '阿萨曼凯塞与尼亚诺阿塞',
      'From the founding by Otomfo Asare (c. 1550): the capital at Nyanaoase, control of the routes north of Accra ("a predatory nation", 1629), until the war on '
      'Accra (1677).', '自奥托姆福·阿萨雷建国（约1550年）起：都尼亚诺阿塞，控制阿克拉以北商路（“掠夺之民”，1629年），至攻阿克拉（1677年）止。'),
    P(1677, 1703, 'Ansa Sasraku and the conquest of the coast', '安萨·萨斯拉库与征服海岸',
      'From the attack on Accra (1677): Ladoku (1679), Small Accra, Osu and Labadi (1680–1681), Agona (1689), the joint rule of Addo and Basua, Christiansborg '
      '(1693), Whydah (1702), until Akonno (1703).',
      '自攻阿克拉（1677年）起：拉多库（1679年），小阿克拉、奥苏与拉巴迪（1680—1681年），阿戈纳（1689年），阿多与巴苏阿共治，克里斯蒂安斯堡（1693年），维达（1702年），至阿孔诺（1703年）止。'),
    P(1703, 1730, 'Akonno and the empire to the Volta', '阿孔诺与至沃尔特河之帝国',
      'From Akonno (1703): Krepi and Kwahu, the peak about 1710, internal divisions in the 1720s, until Akyem\'s destruction of Nyanaoase (1730).',
      '自阿孔诺（1703年）起：克雷皮与夸胡，约1710年之极盛，1720年代之内部分裂，至阿基姆毁尼亚诺阿塞（1730年）止。'),
    P(1730, 1781, 'Akwamufie and the regency', '阿克瓦穆菲与摄政',
      'From the destruction of Nyanaoase (1730): the smaller state at Akwamufie, Akonno Kuma\'s regency, Opoku Kuma and Darko Yaw Panyin, until Akoto Panyin (1781).',
      '自尼亚诺阿塞被毁（1730年）起：阿克瓦穆菲之较小国家，阿孔诺·库马摄政，奥波库·库马与达尔科·亚乌·潘因，至阿科托·潘因（1781年）止。'),
    P(1781, 1835, 'Akoto Panyin and the east', '阿科托·潘因与东方',
      'From Akoto Panyin (1781): influence regained east of the Volta, his long reign, until Dako Yaw Kuma (1835).',
      '自阿科托·潘因（1781年）起：于沃尔特河以东复有影响，其长治，至达科·亚乌·库马（1835年）止。'),
    P(1835, 1886, 'Between Asante and the colony', '处阿散蒂与殖民地之间',
      'From Dako Yaw Kuma (1835): alliance with Asante, the agreement with Britain (1867), the Krepi War (1869), until the incorporation into the Gold Coast colony (1886).',
      '自达科·亚乌·库马（1835年）起：与阿散蒂结盟，与英国订约（1867年），克雷皮战争（1869年），至并入黄金海岸殖民地（1886年）止。')], source=SRC[AKW])
PH[DEN] = d.rephase(DEN, [
    P(1620, 1637, 'Mumunumfi and Werempe Ampem', '穆穆恩菲与韦伦佩·安彭',
      'From the Agona state\'s renaming as Denkyira (c. 1620): Mumunumfi and Werempe Ampem, until Boa Amponsem I (1637).',
      '自阿戈纳国改称登基拉（约1620年）起：穆穆恩菲与韦伦佩·安彭，至博阿·安蓬塞姆一世（1637年）止。'),
    P(1637, 1695, 'Boa Amponsem I and the western conquests', '博阿·安蓬塞姆一世与西部征服',
      'From Boa Amponsem I (1637): Abankeseso as an imperial capital, Sefwi, Wassa and Aowin defeated (c. 1677), the embassies of 1692, Assin (1698 under his '
      'successor), until his death (1694) and Ntim Gyakari (1695).',
      '自博阿·安蓬塞姆一世（1637年）起：阿班凯塞索成为帝都，败塞夫维、瓦萨与阿奥温（约1677年），1692年之使节，至其去世（1694年）与恩蒂姆·贾卡里（1695年）止。'),
    P(1695, 1701, 'Ntim Gyakari and Feyiase', '恩蒂姆·贾卡里与费亚塞',
      'From Ntim Gyakari (1695): the conquest of Assin (1698), the wars with Twifo-Heman, the campaign against Kwaaman, until the defeat at Feyiase (1701).',
      '自恩蒂姆·贾卡里（1695年）起：征服阿辛（1698年），与特威福-赫曼之战，攻夸曼，至费亚塞之败（1701年）止。',
      short=('the reign of Ntim Gyakari, from Boa Amponsem I\'s death to the defeat that ended the state', '自博阿·安蓬塞姆一世去世至亡国之败之恩蒂姆·贾卡里在位'))], source=SRC[DEN])
PH[ASA] = d.rephase(ASA, [
    P(1701, 1720, 'Osei Tutu and the union', '奥塞·图图与联盟',
      'From Feyiase (1701): the Golden Stool, the wars with Akyem and Aowin, Osei Tutu\'s death (c. 1717) and the defeat on the Pra, the regency, until Opoku '
      'Ware (1720).', '自费亚塞（1701年）起：金凳，与阿基姆及阿奥温之战，奥塞·图图去世（约1717年）与普拉河之败，摄政，至奥波库·瓦雷（1720年）止。'),
    P(1720, 1764, 'Opoku Ware and the conquests', '奥波库·瓦雷与征服',
      'From Opoku Ware (1720): Bono (1723), Wassa, Akyem (1742), Gonja\'s Kpembe (1745, 1751), Kusi Obodom, until his forced abdication (1764).',
      '自奥波库·瓦雷（1720年）起：博诺（1723年），瓦萨，阿基姆（1742年），贡贾之克彭贝（1745、1751年），库西·奥博多姆，至其被迫退位（1764年）止。'),
    P(1764, 1804, 'Osei Kwadwo and Osei Kwame', '奥塞·夸德沃与奥塞·夸梅',
      'From Osei Kwadwo (1764): Dagomba conquered in the early 1770s, the administration of the provinces, Osei Kwame, Opoku Fofie, until Osei Bonsu (1804).',
      '自奥塞·夸德沃（1764年）起：1770年代初征服达戈姆巴，诸省之治理，奥塞·夸梅，奥波库·福菲，至奥塞·邦苏（1804年）止。'),
    P(1804, 1824, 'Osei Bonsu and the coast', '奥塞·邦苏与海岸',
      'From Osei Bonsu (1804): the Ashanti–Fante War (1807), the campaigns of 1811 and 1814–1816 that absorbed the Fante, Gyaman (1818), Bowdich (1817), until his '
      'death (1824).', '自奥塞·邦苏（1804年）起：阿散蒂—芳蒂战争（1807年），1811年与1814—1816年并芳蒂之役，贾曼（1818年），鲍迪奇（1817年），至其去世（1824年）止。'),
    P(1824, 1867, 'Nsamankow, Katamanso and Kwaku Dua I', '恩萨曼科、卡塔曼索与夸库·杜阿一世',
      'From Osei Yaw Akoto (1824): Nsamankow (1824), the defeat at Katamanso (1826), the peace of 1831 on the Pra, Kwaku Dua I\'s long peace, until his death (1867).',
      '自奥塞·亚乌·阿科托（1824年）起：恩萨曼科（1824年），卡塔曼索之败（1826年），1831年以普拉河为界之和约，夸库·杜阿一世之久和，至其去世（1867年）止。'),
    P(1867, 1888, 'Kofi Karikari to the civil war', '自科菲·卡里卡里至内战',
      'From Kofi Karikari (1867): the war of 1873–1874 and Kumasi burnt, the Treaty of Fomena, Mensa Bonsu, the civil war and the council (1883–1888), until '
      'Prempeh I (1888).', '自科菲·卡里卡里（1867年）起：1873—1874年之战与库马西被焚，福梅纳条约，门萨·邦苏，内战与议会（1883—1888年），至普伦佩一世（1888年）止。'),
    P(1888, 1896, 'Prempeh I', '普伦佩一世',
      'From Prempeh I\'s installation (1888): the reunion of the provinces, the refusal of a British protectorate (1891), until the occupation of Kumasi (1896).',
      '自普伦佩一世即位（1888年）起：重整诸省，拒英国保护（1891年），至库马西被占（1896年）止。',
      short=('the reign of Prempeh I between the civil war and the British occupation', '内战与英国占领之间普伦佩一世之在位'))], source=SRC[ASA])
PH[FAN] = d.rephase(FAN, [
    P(1868, 1873, 'The Mankessim confederation', '曼凯西姆联盟',
      'From the meeting at Mankessim (1868): the war with the Dutch at Komenda, the presidency of Ghartey, the constitution of 1871, until the collapse (1873).',
      '自曼凯西姆会议（1868年）起：于科门达与荷兰人之战，加泰之总统任期，1871年宪法，至瓦解（1873年）止。',
      short=('the whole life of the confederation', '联盟之全部存续期'))], source=SRC[FAN])

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=CI, ep=CI, acting=F, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=acting, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=CI, ep=CI, role='monarch', src=None, **f):
    global N_ADD
    d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def dele(pid_, rid, en, zh):
    global N_DEL
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.delete_ruler(rid, reason=en, source=SRC[pid_])
    N_DEL += 1
WW, WWZ = 'WorldStatesmen', 'WorldStatesmen'
EW, EWZ = 'enwiki', '英文维基'

# --- Bono: 4 legacy rows; Meyerowitz's list is rejected in enwiki (Warren), so the two rows found only there are deleted; Ameyaw added
chk(BON, 'R008451', 1450, 1475, DI, f'{EW}: Ameyaw and Obunumankoma expanded Bonoman in the second half of the 15th century; the years are the legacy row\'s (Meyerowitz), not in {WW}, whose Bono list begins at Takyiman c. 1740',
    f'{EWZ}：阿梅亚乌与奥布努曼科马于15世纪后半扩张博诺曼；年份沿用旧行（迈耶罗维茨），{WWZ}未载，其博诺表始于约1740年之塔基曼', 'title.bonohene')
add(BON, 'Ameyaw', '阿梅亚乌', 1475, 1475, DI, f'{EW}: expanded Bonoman with Obunumankoma in the second half of the 15th century; order and years not given', f'{EWZ}：与奥布努曼科马于15世纪后半扩张博诺曼；先后与年份不详',
    'title.bonohene', sp=CI, ep=FL)
dele(BON, 'R008452', 'Ali Kwame (1550–1560): found only in Meyerowitz\'s list, which enwiki ("Bono State", after Warren and Rattray) rejects; not in WorldStatesmen; no other source (§10)', '')
dele(BON, 'R008453', 'Owusu Aduam (1650): found only in Meyerowitz\'s list, which enwiki ("Bono State", after Warren and Rattray) rejects; not in WorldStatesmen; no other source (§10)', '')
chk(BON, 'R008454', '', 1723, PR, f'{EW} infobox: "d. 1723", the last independent Bonohene, killed in the Asante conquest; the legacy start 1712 has no source; not in {WW}',
    f'{EWZ}信息框：“卒于1723年”，末代独立博诺王，死于阿散蒂征服；旧行起始1712年无出处；{WWZ}未载', 'title.bonohene', sp=UN, ep=EX)

# --- Akwamu: 10 legacy rows; enwiki's narrative (Ansa Sasraku I by 1677 – c. 1689, Addo and Basua, Ado, Akonno from 1703) and WorldStatesmen (from
#     1699) replace the undated legacy list: 3 kept, 7 without any source deleted, 3 added
chk(AKW, 'R015474', 1550, 1575, DI, f'{EW}: Otomfo Asare led the branch of the Twifo-Heman lineage that founded Asamankese (16th century); years the legacy row\'s; {WW} "1505 Chief of Twifo-Heman founds Akwamu state"',
    f'{EWZ}：奥托姆福·阿萨雷率特威福-赫曼世系一支建阿萨曼凯塞（16世纪）；年份沿用旧行；{WWZ}作“1505年特威福-赫曼酋长建阿克瓦穆国”', 'title.akwamuhene', name_en='Otomfo Asare', name_zh='奥托姆福·阿萨雷', alt_name_en='Asare', alt_name_zh='阿萨雷')
chk(AKW, 'R015476', '', 1689, PR, f'{EW}: Akwamuhene who attacked Accra in 1677, protected Osei Tutu and led his last campaign against Agona in 1689, then died; the legacy "1585–1600" contradicts this; not in {WW} (from 1699)',
    f'{EWZ}：1677年攻阿克拉、庇护奥塞·图图、1689年最后征阿戈纳后去世之阿克瓦穆王；旧行“1585—1600年”与之相悖；{WWZ}未载（始于1699年）', 'title.akwamuhene', sp=UN, ep=CI,
    name_en='Ansa Sasraku I', name_zh='安萨·萨斯拉库一世', alt_name_en='Ansa Saseraku I', alt_name_zh='安萨·萨塞拉库一世')
chk(AKW, 'R015482', 1703, 1725, PR, f'{EW}: "Ado was succeeded by Akonno in 1703"; {WW} "Akonno Panyin" 1702–1725', f'{EWZ}：“阿多于1703年由阿孔诺继位”；{WWZ}作“阿孔诺·潘因”1702—1725年', 'title.akwamuhene',
    sp=EX, name_en='Akonno Panyin', name_zh='阿孔诺·潘因', alt_name_en='Akwano Panyini', alt_name_zh='阿夸诺·潘伊尼')
for rid, nm in [('R015475', 'Akotia (1575–1585)'), ('R015477', 'Ansa Saseraku II (1600–1620)'), ('R015478', 'Ansa Saseraku III (1620–1640)'), ('R015479', 'Abuako Dako (1640–1660)'),
                ('R015480', 'Afera Kuma (1660–1680)'), ('R015481', 'Manukure (1680–1702)'), ('R015483', 'Dako Booman (1726–1730)')]:
    dele(AKW, rid, f'{nm}: not in enwiki ("Akwamu Empire", whose narrative names Ansa Sasraku I in 1677–1689, Addo, Basua and Akonno) nor in WorldStatesmen (from 1699: Ansa Sasraku IV, Akonno Panyin, Ansa Kwao); no source (§10)', '')
add(AKW, 'Basua', '巴苏阿', 1689, 1699, DI, f'{EW}: ruled jointly with Addo Panin after Ansa Sasraku\'s death and directed the seizure of Christiansborg (1693); died before Ado ruled alone; not in {WW}',
    f'{EWZ}：安萨·萨斯拉库死后与阿多·潘宁共治，主持夺取克里斯蒂安斯堡（1693年）；卒于阿多独治之前；{WWZ}未载', 'title.akwamuhene')
add(AKW, 'Ado', '阿多', 1689, 1703, PR, f'{EW}: "Addo Panin", joint ruler with Basua, then alone; crossed the Volta (1702); succeeded by Akonno in 1703; {WW} "Ansa Sasraku IV (Addo)" 1699–1702',
    f'{EWZ}：“阿多·潘宁”，与巴苏阿共治，后独治；渡沃尔特河（1702年）；1703年由阿孔诺继位；{WWZ}作“安萨·萨斯拉库四世（阿多）”1699—1702年', 'title.akwamuhene', ep=EX,
    alt_name_en='Ansa Sasraku IV', alt_name_zh='安萨·萨斯拉库四世')
add(AKW, 'Ansa Kwao', '安萨·夸奥', 1725, 1730, PR, f'{WW} "Ansa Sasraku V (= Ansa Kwao)" 1725–1730, ruling when Akyem destroyed Nyanaoase; {EW}: internal divisions in the 1720s',
    f'{WWZ}作“安萨·萨斯拉库五世（＝安萨·夸奥）”1725—1730年，阿基姆毁尼亚诺阿塞时在位；{EWZ}：1720年代内部分裂', 'title.akwamuhene', ep=EX, alt_name_en='Ansa Sasraku V', alt_name_zh='安萨·萨斯拉库五世')
for en, zh, s_, e_, sp, ep, cert, nen, nzh, role, ex in [
        ('Akonno Kuma', '阿孔诺·库马', 1730, 1744, CI, CI, PR, f'{WW} "Nana Otumfuo Akonno Kuma -Regent" 1730–1744; {EW}: the smaller state at Akwamufie formed in the early 1730s', f'{WWZ}作“阿孔诺·库马（摄政）”1730—1744年；{EWZ}：1730年代初于阿克瓦穆菲立较小国家', 'regent', {}),
        ('Opoku Kuma', '奥波库·库马', 1744, 1747, CI, CI, PR, f'{WW} 1744–1747; not named in {EW}', f'{WWZ}作1744—1747年；{EWZ}未载其名', 'monarch', {}),
        ('Darko Yaw Panyin', '达尔科·亚乌·潘因', 1747, 1781, CI, CI, PR, f'{WW} 1747–1781; not named in {EW}', f'{WWZ}作1747—1781年；{EWZ}未载其名', 'monarch', {}),
        ('Akoto Panyin', '阿科托·潘因', 1781, 1835, CI, CI, PR, f'{WW} 1781–1835; not named in {EW} (influence regained east of the Volta in the late 18th century)', f'{WWZ}作1781—1835年；{EWZ}未载其名（18世纪后期于沃尔特河以东复有影响）', 'monarch', {}),
        ('Dako Yaw Kuma', '达科·亚乌·库马', 1835, 1866, CI, CI, PR, f'{WW} 1835–1866; not named in {EW}', f'{WWZ}作1835—1866年；{EWZ}未载其名', 'monarch', {}),
        ('Kwafo Akoto I', '夸福·阿科托一世', 1866, 1882, CI, CI, PR, f'{WW} 1866–1882 ("Okorforboo"); {EW}: the agreement with Britain (1867) and the Krepi War (1869) in his reign', f'{WWZ}作1866—1882年（“奥科福博”）；{EWZ}：其在位时与英国订约（1867年）、有克雷皮战争（1869年）', 'monarch', dict(alt_name_en='Okorforboo', alt_name_zh='奥科福博')),
        ('Akoto Ababio I', '阿科托·阿巴比奥一世', 1882, 1886, CI, EX, PR, f'{WW} 1882–1887 ("Kwame Kenseng"); entered to the incorporation into the Gold Coast colony (1886, {EW} infobox)', f'{WWZ}作1882—1887年（“夸梅·肯森”）；录至并入黄金海岸殖民地（1886年，{EWZ}信息框）', 'monarch', dict(alt_name_en='Kwame Kenseng', alt_name_zh='夸梅·肯森'))]:
    add(AKW, en, zh, s_, e_, cert, nen, nzh, 'title.regent_shezheng' if role == 'regent' else 'title.akwamuhene', sp=sp, ep=ep, role=role, **ex)

# --- Denkyira: 4 legacy rows = WorldStatesmen; enwiki for Boa Amponsem's death (1694)
for rid, s, e, sp, ep, cert, nen, nzh in [
        ('R015803', 1620, 1624, CI, CI, PR, f'{WW} 1620–1624 ("had been Agonahene from 1588"); {EW}: earliest rulers in the early 17th century', f'{WWZ}作1620—1624年（“1588年起为阿戈纳王”）；{EWZ}：最早诸王在17世纪初'),
        ('R015804', 1624, 1637, CI, CI, PR, f'{WW} 1624–1637', f'{WWZ}作1624—1637年'),
        ('R015805', 1637, 1694, CI, EX, PR, f'{WW} 1637–1694 (d. 1694); {EW}: received the Dutch, English and Brandenburg envoys (1692), died 1694', f'{WWZ}作1637—1694年（卒于1694年）；{EWZ}：接待荷兰、英格兰与勃兰登堡使节（1692年），1694年卒'),
        ('R015806', 1695, 1701, EX, EX, C, f'{WW} 1695–1701 (d. 1701); {EW}: killed at Feyiase (1701)', f'{WWZ}作1695—1701年（卒于1701年）；{EWZ}：死于费亚塞（1701年）')]:
    chk(DEN, rid, s, e, cert, nen, nzh, 'title.denkyirahene', sp=sp, ep=ep)

# --- Asante: 13 legacy rows = enwiki "List of rulers of Asante" and WorldStatesmen; two regencies of a year or more added
for rid, s, e, sp, ep, cert, nen, nzh, extra in [
        ('R016133', 1701, 1717, EX, CI, C, f'{EW} 1701 – c. 1717, died in battle; {WW} 1701–1717 (Kumasehene from 1675; enwiki c. 1680/1695)', f'{EWZ}作1701—约1717年，战死；{WWZ}作1701—1717年（1675年起为库马塞王；英文维基作约1680/1695年）', {}),
        ('R016134', 1720, 1750, EX, CI, C, f'{EW} 1720–1750; {WW} the same ("Opoku Tenten", d. c. 1750)', f'{EWZ}作1720—1750年；{WWZ}同（“奥波库·滕滕”，约1750年卒）', {}),
        ('R016135', 1750, 1764, CI, EX, C, f'{EW} 1750–1764, forced to abdicate after a disastrous battle; {WW} the same', f'{EWZ}作1750—1764年，大败后被迫退位；{WWZ}同', {}),
        ('R016136', 1764, 1777, EX, EX, C, f'{EW} and {WW} 1764–1777', f'{EWZ}与{WWZ}作1764—1777年', {}),
        ('R016137', 1777, 1803, EX, EX, C, f'{EW} and {WW} 1777–1803', f'{EWZ}与{WWZ}作1777—1803年', {}),
        ('R016138', 1803, 1804, EX, EX, C, f'{EW} and {WW} December 1803 – March 1804', f'{EWZ}与{WWZ}作1803年12月—1804年3月', {}),
        ('R016139', 1804, 1824, EX, EX, C, f'{EW} and {WW} 1804 – 21 January 1824 (Osei Bonsu from 1807)', f'{EWZ}与{WWZ}作1804年—1824年1月21日（1807年起称奥塞·邦苏）', {}),
        ('R016140', 1824, 1834, EX, EX, C, f'{EW} and {WW} 1824 – 21 February 1834', f'{EWZ}与{WWZ}作1824年—1834年2月21日', {}),
        ('R016141', 1834, 1867, EX, EX, C, f'{EW} and {WW} 25 August 1834 – 27 April 1867', f'{EWZ}与{WWZ}作1834年8月25日—1867年4月27日', {}),
        ('R016142', 1867, 1874, EX, EX, C, f'{EW} and {WW} 28 May 1867 – 26 October 1874, forced to abdicate', f'{EWZ}与{WWZ}作1867年5月28日—1874年10月26日，被迫退位', {}),
        ('R016143', 1874, 1883, EX, EX, C, f'{EW} and {WW} 1874 – 8 March 1883, forced to abdicate; then the council (Kwasafomanhyiamu) to April 1884', f'{EWZ}与{WWZ}作1874年—1883年3月8日，被迫退位；其后至1884年4月由议会治理', {}),
        ('R016144', 1884, 1884, EX, EX, C, f'{EW} and {WW} 28 April – 11 June 1884; then the interim council under Owusu Koko and Akyampon Panyin to 1887 (not entered: a council)', f'{EWZ}与{WWZ}作1884年4月28日—6月11日；其后至1887年由奥乌苏·科科与阿基亚姆蓬·潘因主持之临时议会治理（议会，未录入）', {}),
        ('R016145', 1888, 1896, EX, EX, C, f'{EW} 26 March 1888 – 19 November 1895 (sic) and {WW} 26 March 1888 – 20 January 1896 ("Kwaku Dua III Asamu"); surrendered 20 January 1896, exiled; Kumasehene 1926',
         f'{EWZ}作1888年3月26日—1895年11月19日，{WWZ}作1888年3月26日—1896年1月20日（“夸库·杜阿三世·阿萨穆”）；1896年1月20日投降，被流放；1926年为库马塞王', dict(alt_name_en='Kwaku Dua III Asamu', alt_name_zh='夸库·杜阿三世·阿萨穆'))]:
    chk(ASA, rid, s, e, cert, nen, nzh, 'title.asantehene', sp=sp, ep=ep, **extra)
add(ASA, 'Akuamoa Panin', '阿夸莫阿·潘宁', 1717, 1720, PR, f'{WW} regent 1717–1720 (d. c. 1735); {EW} "Regent c. 1717 to 1720 Amaniampon, the mamponghene" (another name)', f'{WWZ}作1717—1720年摄政（约1735年卒）；{EWZ}作“约1717至1720年摄政阿马尼亚姆蓬，曼蓬王”（另一名）',
    'title.regent_shezheng', role='regent', alt_name_en='Amaniampon', alt_name_zh='阿马尼亚姆蓬')
add(ASA, 'Owusu Sekyere II', '奥乌苏·塞基雷二世', 1887, 1888, C, f'{EW} and {WW}: regent 1887 – 26 March 1888, the mamponghene', f'{EWZ}与{WWZ}：1887年—1888年3月26日摄政，曼蓬王', 'title.regent_shezheng', role='regent', ep=EX)

# --- Fante Confederacy: 6 legacy rows checked against WorldStatesmen and enwiki
for rid, s, e, cert, nen, nzh, title in [
        ('R018955', 1868, 1869, C, f'{WW}: president 1868–1869 with Anfo Oto of Abura and Ortabil of Gomoa ("Kwasi Edo, Omanhene of Mankessim")', f'{WWZ}：1868—1869年与阿布拉之安福·奥托及戈莫阿之奥塔比尔共任总统（“曼凯西姆王夸西·埃多”）', 'title.president'),
        ('R018956', 1868, 1869, C, f'{WW}: president 1868–1869 ("Anfo Oto, Omanhene of Abura")', f'{WWZ}：1868—1869年总统（“阿布拉王安福·奥托”）', 'title.president'),
        ('R018957', 1868, 1869, C, f'{WW}: president 1868–1869 ("Ortabil, Omanhene of Gomoa")', f'{WWZ}：1868—1869年总统（“戈莫阿王奥塔比尔”）', 'title.president'),
        ('R018958', 1869, 1871, C, f'{WW}: president December 1869 – 18 November 1871 ("Gyateh Kuma (= R.J. Ghartey) of Winneba")', f'{WWZ}：1869年12月—1871年11月18日总统（“温尼巴之贾特·库马（＝R.J.加泰）”）', 'title.president'),
        ('R018959', 1871, 1873, DI, f'{EW}: co-president with Kwesi Edu under the constitution of 1871, "until Otu became sole head in 1872"; {WW}: king-president 18 November 1871 – July 1872 only', f'{EWZ}：依1871年宪法与奎西·埃杜共任总统，“1872年奥图成为唯一首脑”；{WWZ}：仅1871年11月18日—1872年7月为王-总统', 'title.king_president'),
        ('R018960', 1871, 1873, DI, f'{WW}: king-president 18 November 1871 – 1873, alone from July 1872; {EW}: co-president until 1872 (Otu then sole head)', f'{WWZ}：1871年11月18日—1873年为王-总统，1872年7月起独任；{EWZ}：至1872年共任（其后奥图独任）', 'title.king_president')]:
    chk(FAN, rid, s, e, cert, nen, nzh, title, sp=EX, ep=EX)

# --- Dagbon: 28 rows from enwiki "Yaa Naa" § List of the Yaa Naas (the court list); WorldStatesmen from 1699 in fifteen-year steps, in each note
YN = 'title.ya_naa'
WSD = {'Zangina': '"Zangyina" 1699–1714', 'Andani Sigile': '"Andan\' Sighle Bangumanga" 1714–1729', 'Gariba': '"Gareba" 1744–1759 (after "Djingle" 1729–1744, not in enwiki)',
       'Salan Zeblim': '"Ziblim Saa" 1759–1774', 'Zeblim Bandamda': '1774–1789', 'Andani Jengbariga': '"Andani I Djangbarga" 1789–1804', 'Mahami': '"Mahama I Korgu" 1804–1819',
       'Sumani Zoli': '"Sumani Zwole" 1834–1849, after Ziblim Kulunku', 'Zablim Kulunku': '"Ziblim Kulunku" 1819–1834', 'Yakubu Nantoo': '"Yakuba I" 1849–1864',
       'Abdulai Nagbiogu': '"Abdulai I" 1864–1876', 'Andani Naanigoe': '"Andani II" 1876–1899'}
WSDZ = {'Zangina': '作“赞吉纳”1699—1714年', 'Andani Sigile': '作“安丹·西格勒·邦古曼加”1714—1729年', 'Gariba': '作“加雷巴”1744—1759年（前有“金格勒”1729—1744年，英文维基未载）',
        'Salan Zeblim': '作“齐布利姆·萨”1759—1774年', 'Zeblim Bandamda': '作1774—1789年', 'Andani Jengbariga': '作“安达尼一世·詹巴尔加”1789—1804年', 'Mahami': '作“马哈马一世·科尔古”1804—1819年',
        'Sumani Zoli': '作“苏马尼·兹沃勒”1834—1849年，在齐布利姆·库伦库之后', 'Zablim Kulunku': '作“齐布利姆·库伦库”1819—1834年', 'Yakubu Nantoo': '作“雅库巴一世”1849—1864年',
        'Abdulai Nagbiogu': '作“阿卜杜拉伊一世”1864—1876年', 'Andani Naanigoe': '作“安达尼二世”1876—1899年'}
for en, zh, s, e, alt, altz in [
        ('Nyagse', '尼亚格塞', 1416, 1432, 'Nyaɣisi', '尼亚伊西'), ('Zuulande', '祖兰德', 1432, 1442, 'Zulandi', '祖兰迪'), ('Beriguyumda', '贝里古尤姆达', 1442, 1456, 'Biriyɔmda', '比里约姆达'),
        ('Daligudamda', '达利古达姆达', 1456, 1469, '', ''), ('Zoligu', '佐利古', 1469, 1486, '', ''), ('Zong', '宗', 1486, 1506, '', ''), ('Neng-Mitong', '能米通', 1506, 1514, 'Niŋmitooni', '宁米托尼'),
        ('Dimani', '迪马尼', 1514, 1527, '', ''), ('Yanzo', '扬佐', 1527, 1543, 'Yɛnzoo', '延佐'), ('Darizeugu', '达里泽古', 1543, 1554, '', ''), ('Luro', '卢罗', 1554, 1570, '', ''),
        ('Tutugri', '图图格里', 1570, 1589, 'Titugri', '蒂图格里'), ('Zagle', '扎格勒', 1589, 1609, 'Zaɣili', '扎伊利'), ('Zolkugli', '佐尔库格利', 1609, 1627, 'Zokuli', '佐库利'),
        ('Gungoble', '贡戈布莱', 1627, 1648, 'Gungobili', '贡戈比利'), ('Zangina', '赞吉纳', 1648, 1677, '', ''), ('Andani Sigile', '安达尼·西吉勒', 1677, 1687, 'Bangumanga', '邦古曼加'),
        ('Binbegu', '宾贝古', 1687, 1700, '', ''), ('Gariba', '加里巴', 1700, 1720, '', ''), ('Salan Zeblim', '萨兰·泽布利姆', 1720, 1735, 'Ziblim Saa', '齐布利姆·萨'),
        ('Zeblim Bandamda', '泽布利姆·班丹姆达', 1735, 1749, '', ''), ('Andani Jengbariga', '安达尼·詹巴里加', 1749, 1765, '', ''), ('Mahami', '马哈米', 1765, 1785, 'Mahami Koringa', '马哈米·科林加'),
        ('Sumani Zoli', '苏马尼·佐利', 1785, 1806, '', ''), ('Zablim Kulunku', '扎布利姆·库伦库', 1806, 1824, '', ''), ('Yakubu Nantoo', '雅库布·南托', 1824, 1849, '', ''),
        ('Abdulai Nagbiogu', '阿卜杜拉伊·纳格比奥古', 1849, 1876, '', ''), ('Andani Naanigoe', '安达尼·纳尼戈', 1876, 1899, 'Andani II', '安达尼二世')]:
    ws_en = f'; {WW} {WSD[en]}' if en in WSD else (f'; not in {WW}, whose list begins in 1699' if s < 1700 else f'; not in {WW}')
    ws_zh = f'；{WWZ}{WSDZ[en]}' if en in WSDZ else (f'；{WWZ}未载，其表始于1699年' if s < 1700 else f'；{WWZ}未载')
    cert = C if en == 'Andani Naanigoe' else DI
    ex = dict(alt_name_en=alt, alt_name_zh=altz) if alt else {}
    add(DAG, en, zh, s, e, cert, f'{EW} "Yaa Naa" {s}–{e} (the court list){ws_en}', f'{EWZ}《亚纳》作{s}—{e}年（宫廷王表）{ws_zh}', YN, ep=EX if en == 'Andani Naanigoe' else CI, **ex)

# --- Wogodogo (D1 a): Oubri as a floruit row; WorldStatesmen's dated kings from Zana (c. 1690); enwiki's long chronology in each note
MN = 'title.mogho_naaba'
for en, zh, s, e, sp, ep, cert, nen, nzh, ex in [
        ('Oubri', '乌布里', 1495, 1495, CI, FL, DI, f'{EW}: grandson of Ouedraogo and first mogho naba of Oubritenga, "around 1495" on the short chronology, 1182–1244 in Tiendrebeogo\'s; not in {WW}',
         f'{EWZ}：乌埃德拉奥果之孙，乌布里滕加首任莫戈纳巴，短纪年作“约1495年”，廷德雷贝奥果作1182—1244年；{WWZ}未载', {}),
        ('Zana', '扎纳', 1690, '', CI, UN, DI, f'{WW} "Naaba Zana" c. 1690 – ....; {EW} "Zanna" 1605–1633 (long chronology)', f'{WWZ}作“纳巴·扎纳”约1690年—....；{EWZ}作“赞纳”1605—1633年（长纪年）', {}),
        ('Giliga', '吉利加', '', 1729, UN, CI, DI, f'{WW} "Naaba Giliga" .... – ...., before Ubra (to 1729): the end entered as "by c. 1729"; perhaps {EW}\'s "Guirga" (1599–1605), placed there before Zanna',
         f'{WWZ}作“纳巴·吉利加”....—....，在乌布拉（至1729年）之前，终年作“约1729年前”录入；或即{EWZ}之“吉尔加”（1599—1605年），置于赞纳之前', {}),
        ('Ubra', '乌布拉', '', 1729, UN, CI, DI, f'{WW} "Naaba Ubra" .... – 1729; {EW} "Oubi" 1633–1659', f'{WWZ}作“纳巴·乌布拉”....—1729年；{EWZ}作“乌比”1633—1659年', dict(alt_name_en='Oubi', alt_name_zh='乌比')),
        ('Muatiba', '穆阿蒂巴', 1729, 1737, CI, CI, DI, f'{WW} 1729–1737; {EW} "Motiba" 1659–1666', f'{WWZ}作1729—1737年；{EWZ}作“莫蒂巴”1659—1666年', dict(alt_name_en='Motiba', alt_name_zh='莫蒂巴')),
        ('Warga', '瓦尔加', 1737, 1744, CI, CI, DI, f'{WW} 1737–1744; {EW} 1666–1681', f'{WWZ}作1737—1744年；{EWZ}作1666—1681年', {}),
        ('Zombré', '宗布雷', 1744, '', CI, UN, DI, f'{WW} "Naaba Zombre" 1744 – 17..; {EW} 1681–1744, who moved the capital to Ouagadougou', f'{WWZ}作“纳巴·宗布雷”1744—17..年；{EWZ}作1681—1744年，迁都瓦加杜古', {}),
        ('Koom I', '库姆一世', '', 1783, UN, CI, DI, f'{WW} "Naaba Koom I" 17.. – 17.., before Saaga I, the end entered as "by 1783"; {EW} "Kom I" 1762–1783, after Saga I', f'{WWZ}作“纳巴·库姆一世”17..—17..年，在萨加一世之前，终年作“1783年前”录入；{EWZ}作“科姆一世”1762—1783年，在萨加一世之后', {}),
        ('Saaga I', '萨加一世', '', 1783, UN, CI, DI, f'{WW} "Naaba Saaga I" 17.. – 17.., before Dulugu (1783); {EW} "Saga I" 1744–1762', f'{WWZ}作“纳巴·萨加一世”17..—17..年，在杜卢古（1783年）之前；{EWZ}作“萨加一世”1744—1762年', {}),
        ('Dulugu', '杜卢古', 1783, 1802, CI, CI, DI, f'{WW} and {EW} 1783–1802; Britannica "ruled 1796?–1825?", under whom Islam became the religion of the kings', f'{WWZ}与{EWZ}作1783—1802年；不列颠百科作“约1796?—1825?年在位”，其时伊斯兰成为王室宗教', dict(alt_name_en='Doulougou', alt_name_zh='杜卢古')),
        ('Sawadogo', '萨瓦多果', 1802, 1834, CI, CI, PR, f'{WW} and {EW} 1802–1834', f'{WWZ}与{EWZ}作1802—1834年', {}),
        ('Karfo', '卡尔福', 1834, 1842, CI, CI, PR, f'{WW} and {EW} 1834–1842', f'{WWZ}与{EWZ}作1834—1842年', {}),
        ('Baongo I', '巴翁戈一世', 1842, 1850, CI, CI, PR, f'{WW} and {EW} 1842–1850', f'{WWZ}与{EWZ}作1842—1850年', {}),
        ('Kutu', '库图', 1850, 1871, CI, CI, PR, f'{WW} and {EW} 1850–1871', f'{WWZ}与{EWZ}作1850—1871年', dict(alt_name_en='Koutou', alt_name_zh='库图')),
        ('Sanem', '萨内姆', 1871, 1889, CI, EX, PR, f'{WW} 1871–1889 (d. 1889); {EW} the same', f'{WWZ}作1871—1889年（卒于1889年）；{EWZ}同', dict(alt_name_en='Sanum', alt_name_zh='萨努姆')),
        ('Wobgo', '沃布戈', 1889, 1896, EX, EX, C, f'{WW} 1889 – 21 January 1897 (Gold Coast exile from 1 September 1896); {EW} 1889 – 21 January 1897 ("Boukari Koutou"); entered to the French occupation (1896), the rest in this note',
         f'{WWZ}作1889年—1897年1月21日（1896年9月1日起流亡黄金海岸）；{EWZ}作1889年—1897年1月21日（“布卡里·库图”）；录至法国占领（1896年），其余见此注', dict(alt_name_en='Boukari Koutou', alt_name_zh='布卡里·库图'))]:
    add(WOG, en, zh, s, e, cert, nen, nzh, MN, sp=sp, ep=ep, **ex)

# --- Yatenga: enwiki list and WorldStatesmen agree from 1754; the early naabas without dates in either are in the span note
YNB = 'title.yatenga_naaba'
for en, zh, s, e, sp, ep, cert, nen, nzh, ex in [
        ('Yadega', '亚德加', 1540, 1540, CI, FL, DI, f'{EW} "c. 1540–?", sometimes considered the founder (frwiki); not in {WW}', f'{EWZ}作“约1540—?年”，或视为开国者（法文维基）；{WWZ}未载', {}),
        ('Nassodoba', '纳索多巴', '', 1650, UN, CI, DI, f'{EW} "?–c. 1650", the fifteenth in its list; not in {WW}', f'{EWZ}作“?—约1650年”，其表第十五位；{WWZ}未载', {}),
        ('Lammbwegha', '兰布韦加', 1650, '', CI, UN, DI, f'{EW} "c. 1650–?"; not in {WW}; followed by Niago, Parima, Kumpaugum, Nabassere, Tusuru (and Sini in {WW}), undated in both lists', f'{EWZ}作“约1650—?年”；{WWZ}未载；其后尼亚戈、帕里马、昆保古姆、纳巴塞雷、图苏鲁（{WWZ}另有西尼），两表皆无年代', {}),
        ('Piiyo I', '皮约一世', '', 1754, UN, CI, PR, f'{WW} 17.. – 1754; {EW} "Piga I or Piiyo I ?–1754"', f'{WWZ}作17..—1754年；{EWZ}作“皮加一世或皮约一世?—1754年”', dict(alt_name_en='Piga I', alt_name_zh='皮加一世')),
        ('Kango', '康戈', 1754, 1754, CI, CI, PR, f'{WW} and {EW} 1754 (1st time), exiled to Ségou by his cousin Wabgho', f'{WWZ}与{EWZ}作1754年（第一次），为其堂兄弟瓦布戈逐至塞古', {}),
        ('Wabgho', '瓦布戈', 1754, 1757, CI, CI, PR, f'{WW} and {EW} 1754–1757, defeated and exiled by Kango', f'{WWZ}与{EWZ}作1754—1757年，为康戈所败并放逐', {}),
        ('Kango', '康戈', 1757, 1787, CI, CI, PR, f'{WW} and {EW} 1757–1787 (2nd time); founded Ouahigouya in 1787 (frwiki)', f'{WWZ}与{EWZ}作1757—1787年（第二次）；1787年建瓦希古亚（法文维基）', {}),
        ('Saaga', '萨加', 1787, 1803, CI, EX, PR, f'{WW} and {EW} 1787–1803 (rima; d. 1803)', f'{WWZ}与{EWZ}作1787—1803年（里马；卒于1803年）', dict(alt_name_en='Sagha', alt_name_zh='萨加')),
        ('Kaongo', '卡翁戈', 1803, 1806, EX, EX, PR, f'{WW} and {EW} 1803–1806 (rima)', f'{WWZ}与{EWZ}作1803—1806年（里马）', dict(alt_name_en='Kaogho', alt_name_zh='卡奥戈')),
        ('Tuguri', '图古里', 1806, 1822, EX, CI, PR, f'{WW} and {EW} 1806–1822 (rima)', f'{WWZ}与{EWZ}作1806—1822年（里马）', dict(alt_name_en='Tougouri', alt_name_zh='图古里')),
        ('Koom I', '库姆一世', 1822, 1825, CI, EX, PR, f'{WW} and {EW} 1822–1825 (d. 1825)', f'{WWZ}与{EWZ}作1822—1825年（卒于1825年）', {}),
        ('Korogo', '科罗戈', 1825, 1825, EX, EX, PR, f'{WW} 1825; not in {EW}', f'{WWZ}作1825年；{EWZ}未载', {}),
        ('Ragongo', '拉贡戈', 1825, 1831, EX, EX, PR, f'{WW} and {EW} 1825–1831', f'{WWZ}与{EWZ}作1825—1831年', {}),
        ('Wobgo II', '沃布戈二世', 1831, 1831, EX, EX, PR, f'{WW} and {EW} 1831 ("Ridimba")', f'{WWZ}与{EWZ}作1831年（“里丁巴”）', dict(alt_name_en='Ridimba', alt_name_zh='里丁巴')),
        ('Nyambe Moogo', '尼扬贝·莫戈', 1831, 1834, EX, EX, PR, f'{WW} and {EW} 1831–1834 ("Diogore")', f'{WWZ}与{EWZ}作1831—1834年（“迪奥戈雷”）', dict(alt_name_en='Diogore', alt_name_zh='迪奥戈雷')),
        ('Totebaldbo', '托特巴尔德博', 1834, 1850, EX, EX, PR, f'{WW} and {EW} 1834–1850 (rima)', f'{WWZ}与{EWZ}作1834—1850年（里马）', dict(alt_name_en='Totebalobo', alt_name_zh='托特巴洛博')),
        ('Yemde', '耶姆德', 1850, 1877, EX, EX, PR, f'{WW} 1850–1877 (rima); {EW} 1851–1877 after an interregnum of 1850–1851', f'{WWZ}作1850—1877年（里马）；{EWZ}作1851—1877年，此前1850—1851年空位', {}),
        ('Sanum', '萨努姆', 1877, 1879, EX, EX, PR, f'{WW} and {EW} 1877–1879', f'{WWZ}与{EWZ}作1877—1879年', dict(alt_name_en='Sanem', alt_name_zh='萨内姆')),
        ('Woboga', '沃博加', 1879, 1884, EX, EX, PR, f'{WW} and {EW} 1879–1884 (rima), driven into exile in the civil wars (frwiki)', f'{WWZ}与{EWZ}作1879—1884年（里马），内战中被逐出亡（法文维基）', dict(alt_name_en='Noboga', alt_name_zh='诺博加')),
        ('Piiyo II', '皮约二世', 1884, 1885, EX, EX, PR, f'{WW} and {EW} 1884–1885', f'{WWZ}与{EWZ}作1884—1885年', dict(alt_name_en='Piga II', alt_name_zh='皮加二世')),
        ('Baongo', '巴翁戈', 1885, 1894, EX, EX, DI, f'{EW} 1885 – May 1894 (rima); {WW} 1885–1895 (d. 1895)', f'{EWZ}作1885年—1894年5月（里马）；{WWZ}作1885—1895年（卒于1895年）', dict(alt_name_en='Baogho', alt_name_zh='巴奥戈')),
        ('Bulli', '布利', 1894, 1895, EX, EX, DI, f'{EW} June 1894 – 27 January 1899; {WW} June 1895 – 27 January 1899; entered to the French protectorate (18 May 1895), against Sidiyete Wedraogo (in rebellion November 1895 – December 1896)',
         f'{EWZ}作1894年6月—1899年1月27日；{WWZ}作1895年6月—1899年1月27日；录至法国保护（1895年5月18日），其对手西迪耶特·韦德拉奥果（1895年11月—1896年12月叛）', dict(alt_name_en='Boulli', alt_name_zh='布利'))]:
    add(YAT, en, zh, s, e, cert, nen, nzh, YNB, sp=sp, ep=ep, **ex)

# --- Gonja: WorldStatesmen (from 1675, a gap 1712–1835) and enwiki "List of rulers of the Northern state of Gonja" (gaps in the 18th and 19th centuries)
YW = 'title.yagbongwura'
for en, zh, s, e, sp, ep, cert, nen, nzh, ex in [
        ('Sumaila Ndewura Jakpa', '苏迈拉·恩德乌拉·贾克帕', 1675, 1697, CI, CI, PR, f'{WW} 1675–1697; {EW} 1675–1698 (the "Kingdom of Gonja" text: r. 1622–1699 by another reckoning)', f'{WWZ}作1675—1697年；{EWZ}作1675—1698年（《贡贾王国》正文另作1622—1699年在位）', {}),
        ('Lemu', '莱穆', 1697, 1697, CI, CI, PR, f'{WW} 1697; {EW} "Limu" 1698', f'{WWZ}作1697年；{EWZ}作“利穆”1698年', dict(alt_name_en='Limu', alt_name_zh='利穆')),
        ('Banga', '班加', 1697, 1698, CI, CI, PR, f'{WW} 1697–1698; not in {EW}', f'{WWZ}作1697—1698年；{EWZ}未载', {}),
        ('Lanyon', '兰扬', 1698, 1699, CI, CI, PR, f'{WW} and {EW}: regent 1698, then Yagbongwura 1698–1699', f'{WWZ}与{EWZ}：1698年摄政，后为亚邦乌拉1698—1699年', {}),
        ('Abbas', '阿巴斯', 1699, 1709, CI, EX, PR, f'{WW} 1699 – 25 May 1709, without the Yagbongwura title to February 1709; {EW} the same; sacked Buna (1709)', f'{WWZ}作1699年—1709年5月25日，至1709年2月未称亚邦乌拉；{EWZ}同；劫布纳（1709年）', {}),
        ('Mahama Labayiru', '马哈马·拉巴伊鲁', 1709, 1712, EX, EX, PR, f'{WW} and {EW} 1709–1712 (d. 1712)', f'{WWZ}与{EWZ}作1709—1712年（卒于1712年）', {}),
        ('Bure Lanyon', '布雷·兰扬', 1712, '', EX, UN, PR, f'{WW} regent 1712, then Yagbongwura 1712 – ....; {EW} "Bur\' Lanyon", regent 1712 – ????', f'{WWZ}作1712年摄政，后为亚邦乌拉1712—....；{EWZ}作“布尔·兰扬”，1712—????年摄政', {}),
        ('Kankanga', '坎坎加', '', 1835, UN, EX, DI, f'{WW} "Chanchanga (Kankanga)" .... – 1835 (d. 1835); {EW} undated', f'{WWZ}作“钱昌加（坎坎加）”....—1835年（卒于1835年）；{EWZ}无年代', dict(alt_name_en='Chanchanga', alt_name_zh='钱昌加')),
        ('Safo', '萨福', 1835, 1841, EX, EX, DI, f'{WW} 1835–1841; {EW} list undated, and the "Kingdom of Gonja" text puts the contest of Safo of Bole and Kali of Tuluwe in the early 1730s', f'{WWZ}作1835—1841年；{EWZ}王表无年代，《贡贾王国》正文置博莱之萨福与图卢韦之卡利之争于1730年代初', dict(alt_name_en='Safu', alt_name_zh='萨富')),
        ('Kali', '卡利', 1841, 1844, EX, EX, DI, f'{WW} 1841–1844 (d. 1844); {EW} undated (the early 1730s in the article text)', f'{WWZ}作1841—1844年（卒于1844年）；{EWZ}无年代（正文作1730年代初）', {}),
        ('Jakpa II', '贾克帕二世', 1844, 1856, EX, EX, DI, f'{WW} 1844–1856; {EW} "Jakpa" ???? – 1858', f'{WWZ}作1844—1856年；{EWZ}作“贾克帕”????—1858年', {}),
        ('Seidu Nyantachi', '塞杜·尼扬塔奇', 1856, 1861, EX, EX, DI, f'{WW} 1856–1861 (d. 1873); {EW} "Nyantachi" 1858–1873', f'{WWZ}作1856—1861年（卒于1873年）；{EWZ}作“尼扬塔奇”1858—1873年', {}),
        ('Jau', '焦', 1861, 1861, EX, EX, DI, f'{WW} 1861 (d. 1861); {EW} "Jiau" 1873 – 18??', f'{WWZ}作1861年（卒于1861年）；{EWZ}作“焦”1873—18??年', dict(alt_name_en='Jiau', alt_name_zh='焦')),
        ('Mahama Pirku', '马哈马·皮尔库', 1861, 1874, EX, CI, DI, f'{WW} 1861 – c. 1874; {EW} "Kpirku" 18?? – 18??', f'{WWZ}作1861—约1874年；{EWZ}作“克皮尔库”18??—18??年', dict(alt_name_en='Kpirku', alt_name_zh='克皮尔库')),
        ('Danyagri', '丹亚格里', 1874, 1886, CI, EX, PR, f'{WW} 1874–1886 (d. 1886); not in {EW}', f'{WWZ}作1874—1886年（卒于1886年）；{EWZ}未载', {}),
        ('Seidu Dushi Kurbang', '塞杜·杜希·库尔邦', 1886, 1891, EX, EX, PR, f'{WW} 1886–1891 (d. 1891); {EW} "Kurbang" 18?? – 1891, then an interregnum 1891–1896', f'{WWZ}作1886—1891年（卒于1891年）；{EWZ}作“库尔邦”18??—1891年，其后1891—1896年空位', dict(alt_name_en='Kurbang', alt_name_zh='库尔邦')),
        ('Abudu Pontopron', '阿布杜·蓬托普朗', 1896, 1897, EX, EX, PR, f'{WW} 1896–1908; {EW} "Pontomprong" 1896–1907; entered to the British occupation (1897), his later reign in this note', f'{WWZ}作1896—1908年；{EWZ}作“蓬通普朗”1896—1907年；录至英国占领（1897年），其后之在位见此注', dict(alt_name_en='Pontomprong', alt_name_zh='蓬通普朗'))]:
    add(GON, en, zh, s, e, cert, nen, nzh, YW, sp=sp, ep=ep, **ex)
add(GON, 'Sulemana Jakpa', '苏莱马纳·贾克帕', 1698, 1709, PR, f'{WW} and {EW}: 1698–1709 "in rebellion"', f'{WWZ}与{EWZ}：1698—1709年“叛立”', YW, role='rival_claimant')

# --- Mamprugu (S305 D3): enwiki "Mamprusi people" (to 1850) and WorldStatesmen (Mamprusi) agree from 1688
for en, zh, s_, e_, sp, ep, cert, nen, nzh in [
        ('Atabia Zontuua', '阿塔比亚·宗图阿', 1688, 1742, CI, CI, PR, f'{EW} and {WW} 1688–1742', f'{EWZ}与{WWZ}作1688—1742年'),
        ('Yamusa Jeringa', '亚穆萨·杰林加', 1742, 1750, CI, CI, DI, f'{EW} 1742–1750; {WW} 1742 – 17..; {EW} "Nalerigu" ascribes the town walls to Naa Jaringa in the 16th century', f'{EWZ}作1742—1750年；{WWZ}作1742—17..年；{EWZ}《纳莱里古》将城墙归于16世纪之纳·贾林加'),
        ('Mahama Kuluguba', '马哈马·库卢古巴', '', 1790, UN, CI, DI, f'{EW} 17?? – 1790; {WW} 17.. – 1790, after four undated kings (Mahaman Kurugu, Sulimani Apisi, Haruna Bono, Andani Yahaya) not in {EW}', f'{EWZ}作17??—1790年；{WWZ}作17..—1790年，前有四王无年代（马哈曼·库鲁古、苏利马尼·阿皮西、哈鲁纳·博诺、安达尼·亚哈亚），{EWZ}未载'),
        ('Salifu Saatankugri', '萨利富·萨坦库格里', 1790, 1830, CI, CI, PR, f'{EW} and {WW} 1790–1830', f'{EWZ}与{WWZ}作1790—1830年'),
        ('Abdurahamani Dambono', '阿卜杜拉哈马尼·丹博诺', 1830, 1833, CI, CI, PR, f'{EW} and {WW} 1830–1833 ("Dahmani Gyambongo", {WW})', f'{EWZ}与{WWZ}作1830—1833年（{WWZ}作“达马尼·詹邦戈”）'),
        ('Dawura Nyongo', '达乌拉·尼翁戈', 1833, 1850, CI, CI, PR, f'{EW} and {WW} 1833–1850', f'{EWZ}与{WWZ}作1833—1850年'),
        ('Azabu Pagri', '阿扎布·帕格里', 1850, 1864, CI, CI, PR, f'{WW} 1850–1864; not in {EW}, whose list resumes in 1902', f'{WWZ}作1850—1864年；{EWZ}未载，其表至1902年方续'),
        ('Yamusa Barga', '亚穆萨·巴尔加', 1864, 1899, CI, EX, PR, f'{WW} 1864–1901; not in {EW}; entered to the Anglo-German convention (1899), his later reign in this note', f'{WWZ}作1864—1901年；{EWZ}未载；录至英德协定（1899年），其后之在位见此注')]:
    add(MAM, en, zh, s_, e_, cert, nen, nzh, 'title.nayiiri', sp=sp, ep=ep)

# --- Nungu (S305 D3): WorldStatesmen's years, enwiki's in each note
for en, zh, s_, e_, sp, ep, cert, nen, nzh in [
        ('Lissoangui', '利索安吉', 1684, 1709, CI, CI, PR, f'{WW} and {EW} 1684–1709', f'{WWZ}与{EWZ}作1684—1709年'),
        ('Yendabri', '延达布里', 1709, 1736, CI, CI, PR, f'{WW} 1709–1736; {EW} 1709 – 1736?, the first of the Buricimba dynasty', f'{WWZ}作1709—1736年；{EWZ}作1709—1736?年，布里钦巴王朝之首'),
        ('Yembrima', '延布里马', 1736, 1761, CI, CI, DI, f'{WW} 1736–1761; {EW} 1736–1791', f'{WWZ}作1736—1761年；{EWZ}作1736—1791年'),
        ('Baahamma', '巴哈马', 1761, 1791, CI, CI, DI, f'{WW} 1761–1791; {EW} 1791–1822', f'{WWZ}作1761—1791年；{EWZ}作1791—1822年'),
        ('Yenhamma', '延哈马', 1791, 1820, CI, CI, DI, f'{WW} 1791–1820; {EW} 1822–1831', f'{WWZ}作1791—1820年；{EWZ}作1822—1831年'),
        ('Yencirima', '延奇里马', 1820, 1843, CI, CI, DI, f'{WW} 1820–1843; {EW} 1831–1843', f'{WWZ}作1820—1843年；{EWZ}作1831—1843年'),
        ('Yencabri', '延卡布里', 1843, 1846, CI, CI, PR, f'{WW} and {EW} 1843–1846', f'{WWZ}与{EWZ}作1843—1846年'),
        ('Yempaabu', '延帕布', 1846, 1850, CI, CI, DI, f'{WW} 1846–1850; {EW} "Yempabu" 1846–1856', f'{WWZ}作1846—1850年；{EWZ}作“延帕布”1846—1856年'),
        ('Taja', '塔贾', 1850, 1850, CI, CI, PR, f'{WW} 1850; not in {EW}', f'{WWZ}作1850年；{EWZ}未载'),
        ('Yaabinparigu', '亚宾帕里古', 1850, 1880, CI, CI, DI, f'{WW} 1850–1880; {EW} "Yempadigu" 1856–1883', f'{WWZ}作1850—1880年；{EWZ}作“延帕迪古”1856—1883年'),
        ('Yenkoari', '延科阿里', 1880, 1892, CI, CI, PR, f'{WW} 1880–1892; not in {EW}', f'{WWZ}作1880—1892年；{EWZ}未载'),
        ('Yentugri', '延图格里', 1892, 1892, CI, CI, DI, f'{WW} 1892; {EW} "Yentuguri" 1883–1892', f'{WWZ}作1892年；{EWZ}作“延图古里”1883—1892年'),
        ('Bancandi', '班坎迪', 1892, 1895, CI, EX, PR, f'{WW} and {EW} 1892–1911; entered to the French protectorate (January 1895), his later reign in this note', f'{WWZ}与{EWZ}作1892—1911年；录至法国保护（1895年1月），其后之在位见此注')]:
    add(NUN, en, zh, s_, e_, cert, nen, nzh, 'title.nunbado', sp=sp, ep=ep)

# --- Gyaman (S305 D3): WorldStatesmen (Gyaaman); the rulers of the dependency gap 1819–1875 (Fofie 1820–1830, Kwasi Yeboa 1830–1850) not entered (§3.3a)
for en, zh, s_, e_, sp, ep, cert, nen, nzh in [
        ('Kosounou', '科苏努', '', 1701, UN, CI, PR, f'{WW} .... – c. 1701; not in {EW}', f'{WWZ}作....—约1701年；{EWZ}未载'),
        ('Biri Kofi Panyin', '比里·科菲·潘因', 1701, 1720, CI, CI, PR, f'{WW} 1701–1720; not named in {EW}', f'{WWZ}作1701—1720年；{EWZ}未载其名'),
        ('Abo Kofi', '阿博·科菲', 1720, 1746, CI, CI, PR, f'{WW} 1720–1746, ruling when Asante destroyed the capital (1740–1741, {EW})', f'{WWZ}作1720—1746年，阿散蒂毁其都时在位（1740—1741年，{EWZ}）'),
        ('Kofi Sono', '科菲·索诺', 1746, 1760, CI, CI, PR, f'{WW} 1746–1760', f'{WWZ}作1746—1760年'),
        ('Agyeman', '阿吉曼', 1760, 1790, CI, CI, PR, f'{WW} 1760–1790', f'{WWZ}作1760—1790年'),
        ('Biri Kofi Kadyo', '比里·科菲·卡迪奥', 1790, 1810, CI, CI, DI, f'{WW} 1790–1810; {EW}: Kwadwo Adinkra came to power around 1800', f'{WWZ}作1790—1810年；{EWZ}：夸德沃·阿丁克拉约1800年掌权'),
        ('Kwadwo Adinkra Kadyo', '夸德沃·阿丁克拉·卡迪奥', 1810, 1819, CI, EX, DI, f'{WW} 1810–1820; {EW}: came to power around 1800, revolted (1817–1818); entered to the Asante province (1819)', f'{WWZ}作1810—1820年；{EWZ}：约1800年掌权，起事（1817—1818年）；录至改为阿散蒂之省（1819年）'),
        ('Kwadwo Agyeman I', '夸德沃·阿吉曼一世', 1875, 1895, CI, EX, PR, f'{WW} 1850–1895 (1st time), entered from the end of the tribute (1875); {EW} "Kwaku Agyeman", Gyamanhene on the eve of Samori\'s invasion', f'{WWZ}作1850—1895年（第一次），自贡止（1875年）录入；{EWZ}作“夸库·阿吉曼”，萨摩里入侵前夕之贾曼王')]:
    add(GYA, en, zh, s_, e_, cert, nen, nzh, 'title.gyaamanhene', sp=sp, ep=ep)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
AKA = ('Akan (Twi); the dialect of the state', '阿坎语（契维语）；本国方言')
for pid_, s, e, gov, gen, gzh, cap, cs, ce, cen, czh in [
        (BON, 1450, 1723, 'gov.mon', 'A Bonohene over the towns of the state with a council of chiefs (enwiki infobox)', '博诺王统辖国中诸城，有酋长会议（英文维基信息框）', 'place.bono_manso', 1450, 1723,
         'Bono Manso, "the seat of the Bono state"', '博诺曼索，“博诺国之驻地”'),
        (AKW, 1550, 1886, 'gov.mon', 'An Akwamuhene of the Abrade lineage with a professional army of musketeers by 1700 (enwiki)', '阿布拉德世系之阿克瓦穆王，1700年已有职业火枪军（英文维基）', 'place.nyanoase', 1625, 1730,
         'Nyanaoase, the imperial seat from the 1620s–1630s until its destruction (1730)', '尼亚诺阿塞，1620—1630年代起为帝都，至被毁（1730年）'),
        (DEN, 1620, 1701, 'gov.mon', 'A Denkyirahene ruling an integrated military and administrative state over subordinate towns (enwiki, after Kea)', '登基拉王统辖诸属城之军政一体国家（英文维基，据基亚）', 'place.abankeseso', 1620, 1701,
         'Abankeseso, the imperial capital (Kea)', '阿班凯塞索，帝都（基亚）'),
        (ASA, 1701, 1896, 'gov.mon.elective', 'An Asantehene elected from the Oyoko royal house by the council of chiefs (enwiki infobox: constitutional elective monarchy); the Mamponghene regent between reigns',
         '议会自奥约科王族中选立之阿散蒂王（英文维基信息框：立宪选举君主制）；两王之间由曼蓬王摄政', 'place.kumasi', 1701, 1896, 'Kumasi', '库马西'),
        (FAN, 1868, 1873, 'gov.mon.elective', 'King-presidents chosen from the kings of the member states, with an executive council and a representative assembly (constitution of 1871)', '自成员国诸王中选出之王-总统，设行政会议与代表大会（1871年宪法）',
         'place.mankessim', 1868, 1873, 'Mankessim', '曼凯西姆')]:
    A(pid_, 'government_type', gov, '', s, e, gen, gzh)
    A(pid_, 'language', 'lang.akan', 'official', s, e, *AKA, cert=C)
    A(pid_, 'ethnic_group', 'eth.akan', 'ruling', s, e, 'Akan' + (' (Fante)' if pid_ == FAN else ''), '阿坎人' + ('（芳蒂）' if pid_ == FAN else ''), cert=C)
    A(pid_, 'religion', 'rel.akan_religion', 'official', s, e, 'Akan religion' + (', centred on the shrine of Nananom Mpow' if pid_ == FAN else ''), '阿坎宗教' + ('，以纳纳诺姆·姆波圣所为中心' if pid_ == FAN else ''), cert=C)
    A(pid_, 'capital', cap, 'seat', cs, ce, cen, czh, cert=C if pid_ in (ASA, FAN, DEN) else PR)
A(AKW, 'capital', 'place.akwamufie', 'seat', 1730, 1886, 'Akwamufie, the seat from the early 1730s (enwiki)', '阿克瓦穆菲，1730年代初起为驻地（英文维基）', cert=PR)
A(ASA, 'language', 'lang.hausa', 'major', 1701, 1896, 'Hausa of the northern traders (enwiki infobox)', '北方商人之豪萨语（英文维基信息框）', primary=F)
A(ASA, 'language', 'lang.dyula', 'major', 1701, 1896, 'Dyula of the northern traders (enwiki infobox)', '北方商人之迪尤拉语（英文维基信息框）', primary=F)
# Dagbon
A(DAG, 'government_type', 'gov.mon', '', 1416, 1899, 'A Ya Naa chosen among the sons of former kings who held the gates of Karaga, Savelugu or Mion', '亚纳由据有卡拉加、萨韦卢古或米翁诸门之前王诸子中选立')
A(DAG, 'language', 'lang.dagbani', 'official', 1416, 1899, 'Dagbani', '达格巴尼语', cert=C)
A(DAG, 'ethnic_group', 'eth.dagomba', 'ruling', 1416, 1899, 'The Dagomba (Dagbamba)', '达戈姆巴人', cert=C)
A(DAG, 'religion', 'rel.african_traditional', 'official', 1416, 1899, 'Dagomba traditional religion with the earth-priests (tindaamba)', '达戈姆巴传统宗教，有土地祭司', cert=PR)
A(DAG, 'religion', 'rel.sunni_islam', 'major', 1416, 1899, 'Islam at court and among the traders, from an undated time (enwiki infobox: "Traditional, Sunni Islam")', '宫廷与商人中之伊斯兰，始于何时不详（英文维基信息框：“传统宗教、逊尼伊斯兰”）', cert=DI, primary=F)
A(DAG, 'capital', 'place.yendi', 'seat', 1416, 1899, 'Yendi (enwiki infobox), "bigger than Kumasi and Salaga" by 1788; the date of the move from Yendi Dabari is not given', '延迪（英文维基信息框），1788年时“大于库马西与萨拉加”；自延迪达巴里迁来之年不详', cert=DI)
# Wogodogo
A(WOG, 'government_type', 'gov.mon', '', 1495, 1896, 'A mogho naaba chosen by a council of court dignitaries, the real power with the court ministers (enwiki; frwiki)', '由宫廷重臣会议选立之莫戈纳巴，实权在朝臣（英文维基；法文维基）')
A(WOG, 'language', 'lang.moore', 'official', 1495, 1896, 'Mooré', '莫西语', cert=C)
A(WOG, 'ethnic_group', 'eth.mossi', 'ruling', 1495, 1896, 'The Nakomse ruling estate of the Mossi over the Nyonyose', '莫西人之纳孔塞统治阶层，治下有尼奥尼奥塞人', cert=C)
A(WOG, 'religion', 'rel.african_traditional', 'official', 1495, 1896, 'Mossi religion (enwiki infobox)', '莫西宗教（英文维基信息框）', cert=C)
A(WOG, 'religion', 'rel.sunni_islam', 'major', 1783, 1896, 'Islam the religion of the kings from Dulugu, an imam at court (Britannica; enwiki)', '杜卢古起伊斯兰为王室宗教，宫廷设伊玛目（不列颠百科；英文维基）', cert=PR, primary=F)
A(WOG, 'capital', 'place.ouagadougou', 'seat', 1744, 1896, 'Ouagadougou, the capital from Zombré; before him it moved with each accession (enwiki)', '瓦加杜古，宗布雷起为都；此前随即位而迁（英文维基）', cert=PR)
# Yatenga
A(YAT, 'government_type', 'gov.mon', '', 1540, 1895, 'A Yatenga naaba chosen among the royal princes; the rima of the 18th–19th centuries', '自王子中选立之亚滕加纳巴；18—19世纪之里马')
A(YAT, 'language', 'lang.moore', 'official', 1540, 1895, 'Mooré', '莫西语', cert=C)
A(YAT, 'ethnic_group', 'eth.mossi', 'ruling', 1540, 1895, 'The Mossi of Yatenga', '亚滕加之莫西人', cert=C)
A(YAT, 'religion', 'rel.african_traditional', 'official', 1540, 1895, 'Mossi religion; hostile to Islam until its late conversion in the 19th century (frwiki)', '莫西宗教；敌视伊斯兰，至19世纪方晚近改宗（法文维基）', cert=C)
A(YAT, 'capital', 'place.ouahigouya', 'seat', 1787, 1895, 'Ouahigouya, founded by Kango (1787)', '瓦希古亚，康戈所建（1787年）', cert=PR)
# Gonja
A(GON, 'government_type', 'gov.mon', '', 1675, 1897, 'A Yagbongwura, the office rotating among the chiefs of the divisions (Kpembe, Bole, Tuluwe, Kong, Wasipe)', '亚邦乌拉，由诸分区（克彭贝、博莱、图卢韦、孔、瓦西佩）酋长轮任')
A(GON, 'language', 'lang.gonja', 'official', 1675, 1897, 'Gonja (enwiki infobox)', '贡贾语（英文维基信息框）', cert=C)
A(GON, 'ethnic_group', 'eth.gonja', 'ruling', 1675, 1897, 'The Ngbanya ruling estate, with Muslim scholars and commoners of several peoples', '恩巴尼亚统治阶层，另有穆斯林学者及多族平民', cert=C)
A(GON, 'religion', 'rel.sunni_islam', 'official', 1675, 1897, 'Islam (enwiki infobox), the mosques of Buipe and Larabanga', '伊斯兰（英文维基信息框），布伊佩与拉拉班加之清真寺', cert=PR)
A(GON, 'religion', 'rel.african_traditional', 'majority', 1675, 1897, 'Traditional religions of the commoners', '平民之传统宗教', cert=DI, primary=F)
A(GON, 'capital', 'place.yagbum', 'seat', 1675, 1897, 'Yagbum and Old Buipe (enwiki infobox)', '亚格布姆与旧布伊佩（英文维基信息框）', cert=PR)

# Mamprugu, Nungu, Gyaman (S305 D3)
A(MAM, 'government_type', 'gov.mon', '', 1688, 1899, 'A Nayiiri chosen among the royal lineages of the Naa Gbewaa tradition', '自纳·格贝瓦传统诸王族中选立之纳伊里')
A(MAM, 'language', 'lang.mampruli', 'official', 1688, 1899, 'Mampruli', '曼普鲁利语', cert=C)
A(MAM, 'ethnic_group', 'eth.mamprusi', 'ruling', 1688, 1899, 'The Mamprusi', '曼普鲁西人', cert=C)
A(MAM, 'religion', 'rel.african_traditional', 'official', 1688, 1899, 'Traditional religion of the Naa Gbewaa kingdoms', '纳·格贝瓦诸王国之传统宗教', cert=PR)
A(MAM, 'religion', 'rel.sunni_islam', 'major', 1688, 1899, 'Islam spreading from the 17th century through Dyula merchants (enwiki)', '17世纪起经迪尤拉商人传播之伊斯兰（英文维基）', cert=PR, primary=F)
A(MAM, 'capital', 'place.nalerigu', 'seat', 1688, 1899, 'Nalerigu (with Gambaga)', '纳莱里古（与甘巴加）', cert=PR)
A(NUN, 'government_type', 'gov.mon', '', 1684, 1895, 'A nunbado over the Gurma, the premier of several Gurma states', '古尔马人之农巴多，古尔马诸国之首', cert=PR)
A(NUN, 'language', 'lang.gurmantche', 'official', 1684, 1895, 'Gourmanchéma', '古尔芒切语', cert=C)
A(NUN, 'ethnic_group', 'eth.gurma', 'ruling', 1684, 1895, 'The Gurma (Gourmantché)', '古尔马人（古尔芒切人）', cert=C)
A(NUN, 'religion', 'rel.african_traditional', 'official', 1684, 1895, 'Gurma traditional religion', '古尔马传统宗教', cert=PR)
A(NUN, 'capital', 'place.fada_ngourma', 'seat', 1684, 1895, 'Fada N\'Gourma', '法达恩古尔马', cert=PR)
for s_, e_ in ((1690, 1819), (1875, 1895)):
    A(GYA, 'government_type', 'gov.mon', '', s_, e_, 'A Gyamanhene of the Aduana (Abron) with the chiefs; daily administration by lesser dignitaries (enwiki)', '阿杜阿纳（阿布隆）氏之贾曼王与诸酋共治；日常行政由次级显贵执行（英文维基）')
    A(GYA, 'language', 'lang.akan', 'official', s_, e_, 'Akan (Abron)', '阿坎语（阿布隆方言）', cert=C)
    A(GYA, 'ethnic_group', 'eth.akan', 'ruling', s_, e_, 'The Abron (Bono) over Kulango, Nafana, Mande and Dyula subjects', '阿布隆（博诺）人，治下有库兰戈、纳法纳、曼德与迪尤拉人', cert=C)
    A(GYA, 'religion', 'rel.akan_religion', 'official', s_, e_, 'Akan religion, with Dyula marabouts at court (enwiki)', '阿坎宗教，宫廷有迪尤拉马拉布（英文维基）', cert=PR)
    A(GYA, 'capital', 'place.bondoukou', 'seat', s_, e_, 'Royal seat at Amanvi, Bonduku the administrative and commercial centre (enwiki infobox)', '王室驻阿曼维，邦杜库为行政与商业中心（英文维基信息框）', cert=DI)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (AKW, 'alternative', 'Aquamboe', '阿昆博', 1550, 1730, 'In European records ("Aquamboe", "Oquie")', '欧洲人记载作“Aquamboe”“Oquie”'),
        (DAG, 'alternative', 'Dagomba', '达戈姆巴', 1416, 1899, 'The name used by others (WorldStatesmen)', '他称（WorldStatesmen）'),
        (WOG, 'alternative', 'Kingdom of Ouagadougou', '瓦加杜古王国', 1495, 1896, 'Also Wagadugu (Britannica); Oubritenga, "Oubri\'s land", for the early kingdom', '亦作Wagadugu（不列颠百科）；早期称乌布里滕加，“乌布里之地”'),
        (YAT, 'alternative', 'Rawatenga', '拉瓦滕加', 1540, 1895, 'The earlier name, with Gitti (enwiki)', '旧称，亦作吉蒂（英文维基）'),
        (MAM, 'alternative', 'Dagbamba', '达格巴姆巴', 1688, 1899, 'WorldStatesmen "Mamprusi (Dagbamba)"', 'WorldStatesmen作“曼普鲁西（达格巴姆巴）”'),
        (NUN, 'alternative', 'Gulmu', '古尔穆', 1684, 1895, 'The Gurma country; the kingdom of Fada N\'Gourma', '古尔马之地；法达恩古尔马王国'),
        (GYA, 'alternative', 'Abron kingdom', '阿布隆王国', 1690, 1819, 'Also Bonduku (WorldStatesmen)', '亦作邦杜库（WorldStatesmen）'),
        (GYA, 'alternative', 'Abron kingdom', '阿布隆王国', 1875, 1895, 'Also Bonduku (WorldStatesmen)', '亦作邦杜库（WorldStatesmen）'),
        (GON, 'alternative', 'Ghunja', '贡贾', 1675, 1897, 'As in the Kitab Ghunja; "Gonje" on 18th-century maps', '见《贡贾编年史》；18世纪地图作“Gonje”')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def E(a, ay, aen, azh, p, py, pen, pzh):
    return (a, ay, 'estimate', W, DI, aen + '; no Cliopatria layer', azh + '；Cliopatria无图层', p, py, 'estimate', W, DI, pen, pzh)
def GA(yrs_, xen='', xzh=''):
    return (f'Cliopatria "Ashanti Empire" {yrs_}' + (f'; {xen}' if xen else ''), f'Cliopatria“阿散蒂帝国”{yrs_}年' + (f'；{xzh}' if xzh else ''))
FOR = ('the forest and its northern fringe, about 6–10 per km²; no published figure', '森林及其北缘，每平方公里约6—10人；无公开数字')
COA = ('the coast and its hinterland, about 10–15 per km²; no published figure', '海岸及其腹地，每平方公里约10—15人；无公开数字')
SAV = ('the Guinea savanna, about 5–8 per km²; no published figure', '几内亚草原，每平方公里约5—8人；无公开数字')
MOS = ('the Mossi plateau, among the densest savannas, about 10–15 per km²; no published figure', '莫西高原，为人口最密之草原之一，每平方公里约10—15人；无公开数字')
ASP = ('enwiki infobox "3,000,000–4,000,000" for the 19th century, taken low; no census', '英文维基信息框19世纪作“三百万至四百万”，取低值；无普查')
MEAS = {
    BON: [E(20, 1600, 'Bono Manso, Begho\'s hinterland and the dependent towns', '博诺曼索、贝戈腹地及诸属城', 0.15, 1600, *FOR)],
    AKW: [E(8, 1650, 'the Akwamu hills north of Accra to Latebe', '阿克拉以北之阿克瓦穆山地至拉特贝', 0.1, 1650, *COA),
          E(25, 1695, 'Akwamu with Accra, Ladoku and Agona', '含阿克拉、拉多库与阿戈纳之阿克瓦穆', 0.3, 1695, *COA),
          E(40, 1710, 'from Winneba to the Volta and beyond, Whydah\'s tribute not counted (§7b)', '自温尼巴至沃尔特河以东，维达之贡不计（§7b）', 0.4, 1710, *COA),
          E(8, 1750, 'Akwamu at Akwamufie east of the Densu', '登苏河以东阿克瓦穆菲之阿克瓦穆', 0.08, 1750, *COA),
          E(12, 1800, 'Akwamu with influence east of the Volta, dependants not counted', '于沃尔特河以东有影响之阿克瓦穆，属地不计', 0.12, 1800, *COA),
          E(12, 1860, 'Akwamu before the Krepi War', '克雷皮战争前之阿克瓦穆', 0.12, 1860, *COA)],
    DEN: [E(10, 1630, 'the Agona–Denkyira country of the Ofin', '奥芬河之阿戈纳—登基拉地区', 0.08, 1630, *FOR),
          E(35, 1690, 'Denkyira with Sefwi, Wassa and Aowin as dependants not counted', '登基拉，属邦塞夫维、瓦萨与阿奥温不计', 0.3, 1690, *FOR),
          E(40, 1698, 'Denkyira with Assin', '含阿辛之登基拉', 0.3, 1698, *FOR)],
    ASA: [(33.1, 1710, 'gis', CLIO, PR, *GA('1702–1726'), 0.6, 1710, 'estimate', W, DI, *FOR),
          (181.4, 1760, 'gis', CLIO, PR, *GA('1757–1761', '73.5 for 1727–1743, 154.5 for 1744–1756', '1727—1743年为7.35万，1744—1756年为15.45万'), 1.2, 1760, 'estimate', W, DI, *FOR),
          (186.7, 1765, 'gis', CLIO, PR, *GA('1762–1768', '153.3 for 1769–1835', '1769—1835年为15.33万'), 1.5, 1765, 'estimate', W, DI, *FOR),
          (153.3, 1815, 'gis', CLIO, PR, *GA('1769–1835', 'the Fante coast not drawn', '未绘芳蒂海岸'), 2.5, 1815, 'estimate', W, DI, *ASP),
          (154.5, 1840, 'gis', CLIO, PR, *GA('1836–1867'), 2.5, 1840, 'estimate', W, DI, *ASP),
          (154.4, 1880, 'gis', CLIO, PR, *GA('1873–1884', '154.3 for 1868–1872', '1868—1872年为15.43万'), 2.0, 1880, 'estimate', W, DI, *ASP),
          (152.3, 1892, 'gis', CLIO, PR, *GA('1890–1894', '153.9 for 1885–1889, 121.0 for 1895–1897; enwiki infobox 259,000 km²', '1885—1889年为15.39万，1895—1897年为12.10万；英文维基信息框作25.9万平方公里'), 1.5, 1892, 'estimate', W, DI, *ASP)],
    MAM: [E(20, 1700, 'Mamprugu around Nalerigu and Gambaga', '纳莱里古与甘巴加一带之曼普鲁古', 0.1, 1700, *SAV),
          E(20, 1760, 'Mamprugu of the undated Nayiiris', '无年代诸纳伊里时之曼普鲁古', 0.1, 1760, *SAV),
          E(22, 1820, 'Mamprugu of Salifu Saatankugri', '萨利富·萨坦库格里之曼普鲁古', 0.12, 1820, *SAV),
          E(22, 1880, 'Mamprugu under Yamusa Barga', '亚穆萨·巴尔加之曼普鲁古', 0.12, 1880, *SAV)],
    NUN: [E(25, 1700, 'Nungu around Fada N\'Gourma, the other Gurma states not counted', '法达恩古尔马一带之农古，其他古尔马国不计', 0.12, 1700, *SAV),
          E(30, 1800, 'Nungu of the Buricimba', '布里钦巴王朝之农古', 0.15, 1800, *SAV),
          E(30, 1870, 'Nungu of Yaabinparigu', '亚宾帕里古之农古', 0.15, 1870, *SAV)],
    GYA: [E(15, 1720, 'Gyaman over Banda, Jaman and Bonduku', '统辖班达、贾曼与邦杜库之贾曼', 0.08, 1720, *FOR),
          E(15, 1790, 'Gyaman as Asante\'s tributary', '作为阿散蒂纳贡国之贾曼', 0.08, 1790, *FOR),
          E(12, 1885, 'Gyaman after the revival', '复兴后之贾曼', 0.08, 1885, 'enwiki: estimates of the 1880s about 80,000 inhabitants', '英文维基：1880年代估计约八万居民')],
    FAN: [E(15, 1870, 'the Fante states with Twifo and Assin', '含特威福与阿辛之芳蒂诸国', 0.3, 1870, *COA)],
    DAG: [E(25, 1550, 'the Dagomba kingdom around Yendi Dabari and the Nasia', '延迪达巴里与纳西亚河一带之达戈姆巴王国', 0.15, 1550, *SAV),
          E(30, 1700, 'Dagbon after the loss of Daboya to Gonja', '失达博亚于贡贾后之达戈姆巴', 0.2, 1700, *SAV),
          E(35, 1800, 'Dagbon from Yendi to Savelugu and Karaga', '自延迪至萨韦卢古与卡拉加之达戈姆巴', 0.25, 1800, *SAV),
          E(35, 1885, 'Dagbon at Andani II\'s accession', '安达尼二世即位时之达戈姆巴', 0.25, 1885, *SAV)],
    WOG: [E(20, 1600, 'Oubritenga around Guilongou and Ziniaré', '吉隆古与济尼亚雷一带之乌布里滕加', 0.25, 1600, *MOS),
          E(30, 1760, 'Wogodogo with its provinces under dimas', '含迪马所治诸省之瓦加杜古', 0.4, 1760, *MOS),
          E(32, 1820, 'Wogodogo under Sawadogo', '萨瓦多果时之瓦加杜古', 0.45, 1820, *MOS),
          E(32, 1880, 'Wogodogo at Krause\'s and Monteil\'s visits', '克劳泽与蒙泰伊来访时之瓦加杜古', 0.45, 1880, *MOS)],
    YAT: [E(15, 1650, 'Yatenga with Zondoma', '含宗多马之亚滕加', 0.2, 1650, *MOS),
          E(20, 1770, 'Yatenga of Kango', '康戈之亚滕加', 0.25, 1770, *MOS),
          E(22, 1820, 'Yatenga of the rima', '诸里马之亚滕加', 0.3, 1820, *MOS),
          E(18, 1880, 'Yatenga reduced by the civil wars', '内战削弱之亚滕加', 0.25, 1880, *MOS)],
    GON: [E(40, 1700, 'Gonja from the Black Volta to Daboya and Kpembe', '自黑沃尔特河至达博亚与克彭贝之贡贾', 0.15, 1700, *SAV),
          E(40, 1730, 'Gonja of the rotating paramountcy', '轮任最高统治时之贡贾', 0.15, 1730, *SAV),
          E(38, 1820, 'Gonja under Asante, with the Salaga market', '阿散蒂治下含萨拉加市场之贡贾', 0.15, 1820, *SAV),
          E(30, 1885, 'Gonja before the Kpembe–Dagbon war', '克彭贝—达戈姆巴之战前之贡贾', 0.12, 1885, *SAV)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')
d.set_crosswalk(ASA, 'Ashanti Empire', relation='same', wikidata='Q722071', source=CLIO,
                note_en='Snapshots 1702–1897 (33.1, 73.5, 154.5, 181.4, 186.7, 153.3, 154.5, 154.3, 154.4, 153.9, 152.3, 121.0 thousand km²); the data has 1701–1896 '
                '(date_check: start +1, end +1)', note_zh='快照1702—1897年（3.31万、7.35万、15.45万、18.14万、18.67万、15.33万、15.45万、15.43万、15.44万、15.39万、15.23万、12.10万平方公里）；'
                '本数据为1701—1896年（date_check：起始+1，终止+1）')

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    kw.setdefault('start_precision', CI); kw.setdefault('end_precision', CI)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
X2 = lambda a, b: ';'.join(dict.fromkeys((a + ';' + b).split(';')))
XEX = dict(start_precision=EX, end_precision=EX)
# Akan
ev('Asante conquest of Bono', '阿散蒂征服博诺', 'evt.annexation', 1722, 1723, [(BON, 'affected', EN_), (ASA, 'party', '')],
   'Opoku Ware\'s armies took Bono by subterfuge with the help of Bafo Pim and the Nkoranza (1722–1723); the Kitab Ghunja records the attack on Takyiman and a Dutch letter of 1724 a great Asante victory over a district "3 times stronger".',
   '奥波库·瓦雷之军借巴福·皮姆与恩科兰扎人之助以计取博诺（1722—1723年）；《贡贾编年史》载攻塔基曼，1724年荷兰书信载阿散蒂大胜一“强三倍”之地。', X2(SRC[BON], SRC[ASA]), **XEX)
ev('Akwamu conquest of Accra', '阿克瓦穆征服阿克拉', 'evt.war', 1677, 1681, [(AKW, 'party', PH_)],
   'Ansa Sasraku I attacked the Ga kingdom of Accra (1677), destroyed its inland capital and executed Okai Koi; Ladoku fell in 1679 and Small Accra, Osu and Labadi in 1680–1681, giving Akwamu the coast and its revenues.',
   '安萨·萨斯拉库一世攻阿克拉之加王国（1677年），毁其内陆都城并处死奥凯·科伊；拉多库1679年陷落，小阿克拉、奥苏与拉巴迪1680—1681年陷落，阿克瓦穆遂得海岸及其收入。', SRC[AKW], **XEX)
ev('Akwamu seizure of Christiansborg', '阿克瓦穆夺取克里斯蒂安斯堡', 'evt.siege', 1693, 1694, [(AKW, 'party', '')],
   'Under Basua\'s direction the Akwamu broker Asameni took the Danish Christiansborg Castle by an ambush (1693); Akwamu held it for about a year, trading under the Danish flag, before selling it back.',
   '巴苏阿主持下，阿克瓦穆经纪人阿萨梅尼以伏击取丹麦之克里斯蒂安斯堡（1693年）；阿克瓦穆据之约一年，以丹麦旗号贸易，后售还。', SRC[AKW], **XEX)
ev('Destruction of Nyanaoase', '尼亚诺阿塞被毁', 'evt.invasion', 1730, 1730, [(AKW, 'affected', PH_)],
   'A coalition led by Akyem destroyed Nyanaoase and occupied the western lands of the empire (1730–1731); a smaller state of the same house was formed at Akwamufie in the early 1730s.',
   '阿基姆所领联军毁尼亚诺阿塞，占帝国西部之地（1730—1731年）；同一家族于1730年代初在阿克瓦穆菲立一较小国家。', SRC[AKW], **XEX)
ev('Incorporation of Akwamu into the Gold Coast colony', '阿克瓦穆并入黄金海岸殖民地', 'evt.annexation', 1886, 1886, [(AKW, 'affected', EN_)],
   'After an agreement with Britain (1867) and its part beside Asante in the Krepi War (1869), Akwamu was incorporated into the Gold Coast colony (1886; enwiki infobox "1886 as independent kingdom").',
   '与英国订约（1867年）并随阿散蒂参与克雷皮战争（1869年）后，阿克瓦穆并入黄金海岸殖民地（1886年；英文维基信息框“1886年止，作为独立王国”）。', SRC[AKW], certainty=DI, **XEX)
ev('Asante conquest of Gyaman', '阿散蒂征服贾曼', 'evt.war', 1740, 1741, [(ASA, 'party', ''), (GYA, 'affected', PH_)],
   'After intermittent wars from the reign of Opoku Ware, Asante defeated Gyaman decisively and destroyed its capital (1740–1741), reducing it to a tributary.',
   '奥波库·瓦雷在位起时断时续之战后，阿散蒂决定性地击败贾曼并毁其都（1740—1741年），降为纳贡国。', X2(SRC[ASA], SRC[GYA]), **XEX)
ev('Asante occupation of Gyaman', '阿散蒂占领贾曼', 'evt.invasion', 1818, 1819, [(ASA, 'party', ''), (GYA, 'affected', EN_)],
   'After Kwadwo Adinkra\'s revolt Osei Bonsu invaded Gyaman (1818); Asante declared it a province rather than a tributary, imposed a military occupation and barred its direct trade with the coast (1819).',
   '夸德沃·阿丁克拉起事后奥塞·邦苏入侵贾曼（1818年）；阿散蒂宣布其为省而非纳贡国，驻军占领，禁其与海岸直接贸易（1819年）。', X2(SRC[ASA], SRC[GYA]), **XEX)
ev('End of Gyaman\'s tribute to Asante', '贾曼停止向阿散蒂纳贡', 'evt.independence', 1875, 1875, [(GYA, 'party', ST_)],
   'After the British invasion of Kumasi (1874) and Asante\'s internal decline, Gyaman\'s autonomy revived and its regular tribute to Asante, paid from about 1740, ended in 1875 (enwiki).',
   '英军入库马西（1874年）与阿散蒂内衰后，贾曼复自治，约1740年起之常贡于1875年停止（英文维基）。', SRC[GYA])
ev('Samori\'s invasion of Gyaman', '萨摩里入侵贾曼', 'evt.invasion', 1895, 1897, [(SAM, 'party', ''), (GYA, 'affected', EN_)],
   'Samori launched a devastating campaign against Gyaman, burning towns and capturing chiefs (1895), and held Bondoukou from September 1895 to July 1897; the French expelled him and divided Gyaman with Britain.',
   '萨摩里对贾曼发动毁灭性征战，焚城镇、俘诸酋（1895年），据邦杜库自1895年9月至1897年7月；法国逐之，与英国分贾曼。', X2(SRC[GYA], 'enwiki_upper_niger_g13b7'), **XEX)
ev('French protectorate over Nungu', '法国保护农古', 'evt.annexation', 1895, 1895, [(NUN, 'affected', EN_)],
   'The French arrived at Fada N\'Gourma in January 1895 and the Gurma ruler accepted French protection (20 January 1895, WorldStatesmen); Nungu became part of Upper Volta.',
   '法国人1895年1月至法达恩古尔马，古尔马统治者接受法国保护（1895年1月20日，WorldStatesmen）；农古其后并入上沃尔特。', SRC[NUN], start_month='1', start_day='20', **XEX)
ev('Denkyira\'s western conquests', '登基拉之西部征服', 'evt.war', 1677, 1698, [(DEN, 'party', '')],
   'Denkyira defeated Aowin near the Ofin (c. 1677) under its general Agya Ananse Obooman, then Sefwi and Wassa, securing the western gold routes, and conquered Assin (1698), destroying its towns and markets.',
   '登基拉于奥芬河附近由其将军阿贾·阿南塞·奥博曼败阿奥温（约1677年），继败塞夫维与瓦萨，掌西部金路，并征服阿辛（1698年），毁其城镇与市场。', SRC[DEN])
ev('Battle of Feyiase', '费亚塞之战', 'evt.battle', 1701, 1701, [(DEN, 'affected', EN_), (ASA, 'party', ST_)],
   'Osei Tutu and Okomfo Anokye led a coalition of Asante states against Denkyira, which had marched north to punish Kwaaman, and defeated it at Feyiase; Ntim Gyakari was killed and Denkyira became tributary to Asante.',
   '奥塞·图图与奥孔福·阿诺基率阿散蒂诸邦联军抗北上惩罚夸曼之登基拉，败之于费亚塞；恩蒂姆·贾卡里被杀，登基拉成为阿散蒂之纳贡国。', X2(SRC[DEN], SRC[ASA]), wikidata='Q2888493', **XEX)
ev('Asante–Akyem war of 1717', '1717年阿散蒂—阿基姆之战', 'evt.war', 1717, 1718, [(ASA, 'party', '')],
   'War broke out between Asante and Akyem (1717) and the Asante were defeated on the Pra, Osei Tutu dying in the campaign; in 1718 Wassa, Denkyira and Twifo sought Akyem\'s help against Asante, and the two made peace (1720).',
   '阿散蒂与阿基姆开战（1717年），阿散蒂于普拉河战败，奥塞·图图死于是役；1718年瓦萨、登基拉与特威福求阿基姆助攻阿散蒂，两国其后言和（1720年）。', SRC[ASA])
ev('Asante conquest of Akyem', '阿散蒂征服阿基姆', 'evt.war', 1742, 1742, [(ASA, 'party', '')],
   'Alarmed by Akyem\'s expansion after its conquest of Akwamu, Opoku Ware went to war with Akyem again (1742) and took its lands and its rights over the Danish and Dutch forts of Accra.',
   '阿基姆灭阿克瓦穆后之扩张令库马西不安，奥波库·瓦雷再与阿基姆开战（1742年），取其地及其对阿克拉丹麦与荷兰诸堡之权利。', SRC[ASA])
ev('Asante wars on Kpembe', '阿散蒂攻克彭贝', 'evt.war', 1745, 1751, [(ASA, 'party', ''), (GON, 'affected', PH_)],
   'Asante made war on the eastern Gonja division of Kpembe in 1745 and 1751; Gonja became Asante\'s tributary, a conquest its chronicler Sidi Umar first resented and the 19th century saw as securing the trade of Salaga.',
   '阿散蒂于1745年与1751年攻贡贾东部之克彭贝分区；贡贾成为阿散蒂之纳贡国，其编年史家西迪·乌马尔初怨之，19世纪则视为保障萨拉加之贸易。', X2(SRC[ASA], SRC[GON]))
ev('Asante conquest of Dagomba', '阿散蒂征服达戈姆巴', 'evt.war', 1772, 1772, [(ASA, 'party', ''), (DAG, 'affected', '')],
   'Asante conquered Dagomba in the early 1770s and imposed a yearly tribute of 500 slaves, 200 cattle, 400 sheep, 400 cotton cloths and 200 silk cloths (enwiki "Asante Empire"); WorldStatesmen dates the subjection from c. 1680.',
   '阿散蒂于1770年代初征服达戈姆巴，岁取奴隶五百、牛二百、羊四百、棉布四百、丝布二百（英文维基《阿散蒂帝国》）；WorldStatesmen作约1680年起臣服。', X2(SRC[ASA], SRC[DAG]), certainty=DI)
ev('Ashanti–Fante War', '阿散蒂—芳蒂战争', 'evt.war', 1806, 1807, [(ASA, 'party', '')],
   'Pursuing two rebel leaders through Fante territory to the coast (1806), Osei Bonsu\'s army fought the Fante and reached Anomabu (1807); the campaigns of 1811 and 1814–1816 completed the absorption of the Fante.',
   '奥塞·邦苏之军追两叛首经芳蒂之地至海岸（1806年），与芳蒂人交战，至阿诺马布（1807年）；1811年与1814—1816年之役完成并芳蒂。', SRC[ASA], wikidata='Q722047')
ev('Battle of Nsamankow', '恩萨曼科之战', 'evt.battle', 1824, 1824, [(ASA, 'party', PH_)],
   'In the first Anglo-Ashanti war the Asante army defeated the British under Governor Sir Charles MacCarthy at Nsamankow (21 January 1824), the day Osei Bonsu died; MacCarthy\'s skull was kept as a trophy.',
   '第一次英阿战争中阿散蒂军于恩萨曼科败总督查尔斯·麦卡锡爵士之英军（1824年1月21日），是日奥塞·邦苏去世；麦卡锡之头骨被留为战利品。', SRC[ASA], wikidata='Q2887988', **XEX)
ev('Battle of Katamanso', '卡塔曼索之战', 'evt.battle', 1826, 1826, [(ASA, 'party', '')],
   'Osei Yaw Akoto\'s army was defeated by the British, Ga, Fante and Akyem near Accra at Katamanso (Dodowa, 7 August 1826); the peace of 1831 made the Pra the frontier and freed the southern states from Asante.',
   '奥塞·亚乌·阿科托之军于阿克拉附近之卡塔曼索（多多瓦，1826年8月7日）为英、加、芳蒂与阿基姆联军所败；1831年和约以普拉河为界，南方诸邦脱离阿散蒂。', SRC[ASA], **XEX)
ev('Third Anglo-Ashanti War', '第三次英阿战争', 'evt.war', 1873, 1874, [(ASA, 'party', '')],
   'After Kofi Karikari\'s invasion of the Gold Coast (1873), Wolseley\'s expedition burnt Kumasi (February 1874); the Treaty of Fomena (March 1874) took Asante\'s claims to the south, and Kofi Karikari was destooled (26 October 1874).',
   '科菲·卡里卡里侵黄金海岸（1873年）后，沃尔斯利远征军焚库马西（1874年2月）；福梅纳条约（1874年3月）剥夺阿散蒂对南方之主张，科菲·卡里卡里被废（1874年10月26日）。', SRC[ASA], **XEX)
ev('Asante civil war of 1883–1888', '1883—1888年阿散蒂内战', 'evt.civil_war', 1883, 1888, [(ASA, 'party', '')],
   'Mensa Bonsu\'s deposition (8 March 1883) and Kwaku Dua II\'s death after six weeks (June 1884) left the state to councils while the provinces broke away and the claimants fought, until Prempeh I was installed (26 March 1888).',
   '门萨·邦苏被废（1883年3月8日）与夸库·杜阿二世六周后去世（1884年6月）后，国家由议会治理，诸省离散，诸觊觎者相争，至普伦佩一世即位（1888年3月26日）。', SRC[ASA], **XEX)
ev('British occupation of Kumasi', '英国占领库马西', 'evt.annexation', 1896, 1896, [(ASA, 'affected', EN_)],
   'A British expedition entered Kumasi unopposed; Prempeh I surrendered to the governor (20 January 1896) and was exiled; a protectorate was declared (27 August 1896, WorldStatesmen) and Asante annexed after the War of the Golden Stool (1 January 1902).',
   '英国远征军兵不血刃入库马西；普伦佩一世向总督投降（1896年1月20日）并被流放；宣布保护（1896年8月27日，WorldStatesmen），金凳之战后吞并阿散蒂（1902年1月1日）。', SRC[ASA], start_month='1', start_day='20', certainty=C, **XEX)
ev('Meeting at Mankessim', '曼凯西姆会议', 'evt.congress', 1868, 1868, [(FAN, 'party', ST_)],
   'In January 1868, after the Anglo-Dutch exchange of forts, the Fante paramount chiefs and the representatives of Twifo and Assin met at Mankessim and formed the confederation; it raised 15,000 men against the Dutch at Komenda (February 1868).',
   '1868年1月英荷交换诸堡后，芳蒂诸大酋与特威福、阿辛代表会于曼凯西姆而立联盟；联盟集兵一万五千于科门达抗荷兰人（1868年2月）。', SRC[FAN], **XEX)
ev('Constitution of Mankessim', '曼凯西姆宪法', 'evt.constitution', 1871, 1871, [(FAN, 'party', '')],
   'The constitution signed at Mankessim (18 November 1871) set up king-presidents, an executive council dominated by educated merchants and a representative assembly with powers to tax and build roads and schools.',
   '曼凯西姆所签宪法（1871年11月18日）设王-总统、受教育商人主导之行政会议及有权征税、修路与办学之代表大会。', SRC[FAN], start_month='11', start_day='18', certainty=C, **XEX)
ev('Dissolution of the Fante Confederacy', '芳蒂联盟解散', 'evt.annexation', 1873, 1873, [(FAN, 'affected', EN_)],
   'Without the support of Britain, which arrested its officers in 1871 as conspirators, or of the merchants, the confederation collapsed (1873) and Fanteland was incorporated into the Gold Coast colony and protectorate (1874).',
   '既失英国（1871年以同谋罪名逮捕其官员）又失商人之支持，联盟瓦解（1873年），芳蒂之地并入黄金海岸殖民地与保护地（1874年）。', SRC[FAN], **XEX)
# Volta
ev('Askia Muhammad\'s holy war on the Mossi', '阿斯基亚·穆罕默德对莫西人之圣战', 'evt.war', 1497, 1498, [(SON, 'party', ''), (WOG, 'party', '')],
   'Askia Muhammad I of Songhai, wishing to spread Islam, waged a holy war against the Mossi kingdoms (1497); frwiki counts his victory of 1498 the heaviest defeat of the Mossi of Yatenga\'s country.',
   '桑海之阿斯基亚·穆罕默德一世欲传伊斯兰，对莫西诸王国发动圣战（1497年）；法文维基以其1498年之胜为亚滕加一带莫西人最重之败。', X2(SRC[WOG], SRC[YAT]), certainty=PR)
ev('French occupation of Ouagadougou', '法国占领瓦加杜古', 'evt.invasion', 1896, 1896, [(WOG, 'affected', EN_)],
   'Voulet\'s column entered Ouagadougou (1 September 1896) and Naaba Wobgo fled to the Gold Coast after a failed resistance; the French installed his brother Sigiri as Mogho Naaba (1897) and declared a protectorate (20 January 1897).',
   '沃莱纵队入瓦加杜古（1896年9月1日），纳巴·沃布戈抵抗未果出逃黄金海岸；法国立其弟西吉里为莫戈纳巴（1897年）并宣布保护（1897年1月20日）。', SRC[WOG], start_month='9', start_day='1', certainty=C, **XEX)
ev('French protectorate over Yatenga', '法国保护亚滕加', 'evt.annexation', 1895, 1895, [(YAT, 'affected', EN_)],
   'Amid the civil war between Naaba Bulli and Sidiyete Wedraogo, the French backed Bulli and placed Yatenga under a protectorate (18 May 1895, WorldStatesmen); it became part of Upper Volta.',
   '纳巴·布利与西迪耶特·韦德拉奥果内战之际，法国支持布利，置亚滕加于保护之下（1895年5月18日，WorldStatesmen）；其后并入上沃尔特。', SRC[YAT], start_month='5', start_day='18', **XEX)
ev('Battle of Adibo', '阿迪博之战', 'evt.battle', 1896, 1896, [(DAG, 'affected', '')],
   'A German expedition under von Massow, Gruner and Thierry defeated the Dagomba at Adibo, destroyed Yendi and carried off its valuables (1896); WorldStatesmen dates the German occupation of Yendi and the east from 5 December 1896.',
   '冯·马索、格鲁纳与蒂埃里所率德国远征军于阿迪博败达戈姆巴人，毁延迪并掠其财物（1896年）；WorldStatesmen作1896年12月5日起德国占领延迪与东部。', SRC[DAG], wikidata='Q2887801', **XEX)
ev('Anglo-German partition of Dagbon', '英德瓜分达戈姆巴', 'evt.partition', 1899, 1899, [(DAG, 'affected', EN_), (MAM, 'affected', EN_)],
   'After Ya Naa Andani II\'s death (August 1899) the Salaga neutral zone was divided and Dagbon split between the Gold Coast and German Togoland (14 November 1899); a German expedition installed Alasan at Yendi (April 1900). The same convention placed Mamprugu in the British sphere.',
   '亚纳安达尼二世去世（1899年8月）后，萨拉加中立区被分，达戈姆巴分属黄金海岸与德属多哥（1899年11月14日）；德国远征军立阿拉桑于延迪（1900年4月）。同一协定置曼普鲁古于英国势力范围。', SRC[DAG], **XEX)
ev('Establishment of the Yagbongwura', '亚邦乌拉之设立', 'evt.unification', 1675, 1675, [(GON, 'party', ST_)],
   'After the Ngbanya under Sumaila Ndewura Jakpa conquered the country and took Daboya from Dagomba, Gonja established a paramount ruler, the Yagbongwura, over its divisions (1675, WorldStatesmen; "by 1675", enwiki).',
   '苏迈拉·恩德乌拉·贾克帕率恩巴尼亚人征服其地并自达戈姆巴取达博亚后，贡贾于诸分区之上设最高统治者亚邦乌拉（1675年，WorldStatesmen；英文维基作“至1675年”）。', SRC[GON])
ev('Sack of Buna by Gonja', '贡贾劫布纳', 'evt.war', 1709, 1709, [(GON, 'party', '')],
   'Abbas, before taking the Yagbongwura title, sacked Buna and Fugula (1709) and died the same year (25 May 1709).', '阿巴斯于称亚邦乌拉前劫布纳与富古拉（1709年），同年去世（1709年5月25日）。', SRC[GON], **XEX)
ev('Kpembe–Dagbon war and the destruction of Salaga', '克彭贝—达戈姆巴之战与萨拉加被毁', 'evt.war', 1892, 1892, [(GON, 'party', ''), (DAG, 'party', '')],
   'A war between the Gonja division of Kpembe and Dagbon broke out in the east of Gonja (16 December 1892) and destroyed Salaga, the great kola market; Gonja\'s civil war lasted to 1896 (WorldStatesmen).',
   '贡贾克彭贝分区与达戈姆巴之战于贡贾东部爆发（1892年12月16日），毁可乐果大市萨拉加；贡贾内战延至1896年（WorldStatesmen）。', X2(SRC[GON], SRC[DAG]), **XEX)
ev('British occupation of Gonja', '英国占领贡贾', 'evt.annexation', 1897, 1897, [(GON, 'affected', EN_)],
   'After the friendship treaty of Kpembe and Bole (1895) and the German raid on Kpembe (1896), Britain occupied most of Gonja and compelled the chiefs to join the Gold Coast colony (1897); the last independent chief at Salaga joined in 1899.',
   '克彭贝与博莱之友好条约（1895年）及德国袭克彭贝（1896年）后，英国占贡贾大部，迫诸酋加入黄金海岸殖民地（1897年）；萨拉加末一独立酋长1899年加入。', SRC[GON], **XEX)

# ------------------------------------------------------------------ 9. records (exclusions.csv): S297 C015, C024, C029, C055; D3 a
XS = []
B9 = ('carried to S3-G13-B9 with the Ewe and Popo coast (S305 D3)', '移交S3-G13-B9与埃维及波波海岸一并处理（S305 D3）')
B11 = ('carried to S3-G13-B11 with the Gold Coast and Côte d\'Ivoire (S305 D3)', '移交S3-G13-B11与黄金海岸及科特迪瓦一并处理（S305 D3）')
SG, SB = ';'.join((W, AK, WGH)), ';'.join((W, VO, WGH, WMO))
for nen, nzh, s, e, sp, ep, out, rel_, ren, rzh, src in [
        ('Akan and Gold Coast states before c. 1730 without F3: Adansi, Assin, Twifo, Wassa, Sefwi; the coastal kingdoms of Fetu, Eguafo, Asebu, Agona and Jabi; the '
         'commonwealths of Axim, Ahanta and Adom', '约1730年前未符F3之阿坎与黄金海岸诸国：阿丹西、阿辛、特威福、瓦萨、塞夫维；沿海之费图、埃瓜福、阿塞布、阿戈纳与贾比诸王国；阿克西姆、阿汉塔与'
         '阿多姆诸共同体', 1470, 1730, CI, CI, 'filter', ASA,
         'Under R2 a (S297 C029) F1 applies to c. 1730 with F3 alone: none held other states as dependants or ruled well beyond its hinterland for about 25 years in '
         'the sources read (Denkyira took Sefwi, Wassa and Assin; the Fante took Asebu, Fetu and Acron, 1700–1724; Akwamu took Agona; Asante the rest) (S305)',
         '依R2 a（S297 C029），F1适用至约1730年，仅用F3：所读资料中皆未以他国为属邦或统治远超其腹地达约25年（登基拉取塞夫维、瓦萨与阿辛；芳蒂取阿塞布、费图与阿克龙，1700—1724年；'
         '阿克瓦穆取阿戈纳；余者为阿散蒂所取）（S305）', SG),
        ('Old Akyem before 1730', '1730年前之旧阿基姆', 1629, 1730, EX, EX, 'filter', AKW,
         'Tested by F3 (R2 a): "Akim or Great Acani" on the Dutch map of 1629, Denkyira\'s ally against Asante (1699–1701), at war with Asante, Agona and Akwamu '
         '(1715–1717); its rule over Akwamu\'s western lands, Accra and Ladoku begins only with the conquest of 1730 (to 1742). No dependants for about 25 years before '
         '1730 (enwiki "Old Akyem"); its later years are tested with Akyem Abuakwa (S305)',
         '依F3检验（R2 a）：1629年荷兰地图之“阿基姆或大阿卡尼”，登基拉抗阿散蒂之盟友（1699—1701年），与阿散蒂、阿戈纳及阿克瓦穆交战（1715—1717年）；其对阿克瓦穆西部、阿克拉与拉多库之'
         '统治始于1730年之征服（至1742年）。1730年前无约25年之属邦（英文维基《旧阿基姆》）；其后之年份随阿基姆阿布阿夸检验（S305）', SG),
        ('Gã kingdom of Accra (1510–1681)', '阿克拉之加王国（1510—1681年）', 1510, 1681, CI, EX, 'filter', AKW,
         'Tested by F3 (R2 a): the Gã Mantses are dated from 1510 at 25-year intervals before 1635 (enwiki "List of rulers of Gã (Nkran)"; WorldStatesmen from 1635); '
         'Great Accra ruled the Ga towns of its own coast, and no dependants beyond its hinterland are recorded; conquered by Akwamu (1677–1681). After 1730 the Ga '
         'Mantse ruled under Akyem, Asante and the forts (S305)',
         '依F3检验（R2 a）：加王自1510年起有年代，1635年前为每25年一王（英文维基《加（恩克兰）统治者列表》；WorldStatesmen始于1635年）；大阿克拉统治其本身海岸之加人诸镇，无超出腹地之属邦'
         '记载；为阿克瓦穆所征服（1677—1681年）。1730年后加王处于阿基姆、阿散蒂与诸堡之下（S305）', SG),
        ('Kingdom of Aowin before 1715', '1715年前之阿奥温王国', 1500, 1715, CE, EX, 'filter', DEN,
         'Tested by F3 (R2 a): a gold-trading state of the 16th century on the routes from Begho to Apollonia, defeated by Denkyira (c. 1677) and Asante (1715); no '
         'dependants recorded; its elites founded the Agni states to the west after 1721 (enwiki "Kingdom of Aowin") (S305)',
         '依F3检验（R2 a）：16世纪自贝戈至阿波罗尼亚商路上之黄金贸易国，为登基拉（约1677年）与阿散蒂（1715年）所败；无属邦记载；其上层于1721年后在西方建阿尼诸国（英文维基《阿奥温王国》）（S305）', SG),
        ('The Fante coalition at Mankessim (c. 1700–1816)', '曼凯西姆之芳蒂联合（约1700—1816年）', 1700, 1816, CI, EX, 'defer', FAN,
         'Tested by F3 (R2 a): the Fante conquered Asebu, Fetu, Cabesterra and Acron (1700–1724, Sanders) and controlled the coast from the Pra to the Ga kingdom in the '
         '1750s, closing the paths to Asante (1778, 1789) until Asante absorbed them (1807–1816): F3 met. Whether the Fante states with the Braffo at Mankessim formed '
         'one polity (I5 confederation) is to be settled: ' + B11[0],
         '依F3检验（R2 a）：芳蒂人征服阿塞布、费图、卡贝斯特拉与阿克龙（1700—1724年，桑德斯），1750年代控制自普拉河至加王国之海岸，阻阿散蒂之路（1778、1789年），至阿散蒂并之（1807—1816年）：'
         '符合F3。曼凯西姆布拉福下之芳蒂诸国是否为一政体（I5联盟）待定：' + B11[1], SG),
        ('Akyem Abuakwa after 1730', '1730年后之阿基姆阿布阿夸', 1730, 1874, EX, EX, 'defer', ASA,
         'Tested singly after c. 1730 (R2 a): the Okyenhenes are dated from Ofori Panyin (1704–1727, WorldStatesmen); Akyem ruled Accra and Akwamu\'s west to 1742, '
         'then paid tribute to Asante and rose against it (1811, 1816), fought at Katamanso (1826) and came under the British protectorate (1874). Its years of own war '
         'and diplomacy under Asante are to be tested (V1–V3): ' + B11[0],
         '约1730年后单独检验（R2 a）：阿基姆王自奥福里·潘因（1704—1727年，WorldStatesmen）起有年代；阿基姆统治阿克拉与阿克瓦穆西部至1742年，后向阿散蒂纳贡并起而反之（1811、1816年），'
         '战于卡塔曼索（1826年），入英国保护（1874年）。其在阿散蒂之下自主战和之年份待依V1—V3检验：' + B11[1], SG),
        ('Denkyira under Asante (1701–1824) and south of the Ofin (from 1824)', '阿散蒂治下之登基拉（1701—1824年）及奥芬河以南（1824年起）', 1701, 1874, EX, EX, 'i5_v3', DEN,
         'Tested on V1–V3 (noticed in S305): after Feyiase Denkyira became Asante\'s vassal and "remained under Asante dominance thereafter"; its risings of 1706–1707 '
         'and 1823 were crushed, and it fought otherwise in Asante\'s wars; from 1824 it lived south of the Ofin under British protection and joined the Fante '
         'Confederacy (1868). No war or diplomacy of its own for about 25 years (enwiki "Kingdom of Denkyira") (S305)',
         '依V1—V3检验（S305所见）：费亚塞之后登基拉成为阿散蒂之附庸，“此后始终处于阿散蒂支配之下”；其1706—1707年与1823年之起事皆被镇压，余则从阿散蒂征战；1824年起居奥芬河以南受英国保护，'
         '加入芳蒂联盟（1868年）。无约25年之自主战和（英文维基《登基拉王国》）（S305）', SG),
        ('Akan states after c. 1730 under Asante or the forts: Wassa, Sefwi (Wiawso), Adansi, Assin, Twifo, Akuapem, Gomoa, Effutu, Bono-Tekyiman', '约1730年后处于阿散蒂或诸堡之下之阿坎诸国：瓦萨、塞夫维'
         '（维亚索）、阿丹西、阿辛、特威福、阿夸皮姆、戈莫阿、埃富图、博诺-特基曼', 1730, 1874, CI, EX, 'i5_v3', ASA,
         'Tested singly after c. 1730 (S297 C024): Asante provinces or tributaries whose forces served in Asante\'s campaigns (Wassa and Sefwi with Amankwatia, 1715–1726; '
         'Adansi) and whose risings were put down, then from the peace of 1831 and the Bond of 1844 under the protection of the British forts; Akuapem, formed under an '
         'Akyem dynasty against Akwamu (1733), fought as Akyem\'s and the British allies. None shows war and diplomacy of its own for about 25 years in the sources read '
         '(WorldStatesmen lists from the 18th century) (S305)',
         '约1730年后单独检验（S297 C024）：阿散蒂之省或纳贡国，其兵从阿散蒂征战（瓦萨与塞夫维随阿曼夸蒂亚，1715—1726年；阿丹西），起事被平，1831年和约与1844年盟约后受英国诸堡保护；阿夸皮姆'
         '由阿基姆王朝为抗阿克瓦穆所建（1733年），为阿基姆与英国之盟友作战。所读资料中皆无约25年之自主战和（WorldStatesmen王表始于18世纪）（S305）', SG),
        ('Kingdom of Sanwi (c. 1740–1843)', '桑维王国（约1740—1843年）', 1740, 1843, CI, EX, 'defer', None,
         'Tested singly (S297 C024): the Agni kingdom founded by the Aowin migrants at Krinjabo, with French contacts from 1701 and treaties "by the mid-18th century" '
         '(enwiki "Kingdom of Aowin"); its end under R3 a at the French treaty of 1843 (screening); the list is on WorldStatesmen\'s Côte d\'Ivoire page, not read: ' + B11[0],
         '单独检验（S297 C024）：阿奥温移民于克林贾博所建之阿尼王国，1701年起与法国人往来，“至18世纪中叶”已签数约（英文维基《阿奥温王国》）；依R3 a终于1843年法国条约（筛选）；王表在'
         'WorldStatesmen科特迪瓦页，本批未读：' + B11[1], ';'.join((W, AK))),
        ('Anlo (c. 1650–1874)', '安洛（约1650—1874年）', 1650, 1874, CI, EX, 'defer', None,
         'Tested singly (S297 C024): the Ewe state of the Awoamefia at Anloga, its rulers dated from 1780 (WorldStatesmen: Togbui Sri I c. 1650 and eight undated '
         'before Atsa); at war with the Ada, the Danes (1784) and the British (1874). Dated succession from 1780 only; its independent years are to be tested: ' + B9[0],
         '单独检验（S297 C024）：安洛加阿沃阿梅菲亚之埃维国家，统治者自1780年起有年代（WorldStatesmen：约1650年之托格布伊·斯里一世及阿察前八位无年代者）；与阿达人、丹麦人（1784年）及英国人'
         '（1874年）交战。仅1780年起有年代之继承；其独立之年待检验：' + B9[1], SG),
        ('Kingdom of Notsé before c. 1720', '约1720年前之诺采王国', 1600, 1720, CE, CI, 'i4', None,
         'Tested on I4 (S297 C024): the walled Ewe town from which the Ewe dispersed under King Agokoli; no dated succession in the sources read (enwiki "Kingdom of '
         'Notsé"; not in WorldStatesmen) (S305)', '依I4检验（S297 C024）：埃维人于阿戈科利王时自此分散之有城墙之埃维城镇；所读资料中无有年代之继承（英文维基《诺采王国》；WorldStatesmen未载）（S305）',
         ';'.join((W, AK))),
        ('Tenkodogo, Boussouma and the lesser Mossi principalities', '滕科多戈、布苏马及较小之莫西诸公国', 1500, 1896, CE, EX, 'i4', WOG,
         'Tested on I4 (S297 C015): Tenkodogo, the senior Mossi kingdom by tradition (c. 1120), has no dated ruler before Naaba Korongo (c. 1894) in enwiki or '
         'WorldStatesmen; Boussouma and the principalities of Yako, Riziam and Zitenga have no list in the sources read. No dated succession (S305)',
         '依I4检验（S297 C015）：依传说为莫西长王国之滕科多戈（约1120年），英文维基与WorldStatesmen于纳巴·科隆戈（约1894年）前皆无有年代之君主；布苏马及亚科、里齐亚姆、齐滕加诸公国所读资料中'
         '无王表。无有年代之继承（S305）', SB),
        ('Nanumba (the Bimbilla Naa)', '纳农巴（宾比拉纳）', 1600, 1896, CE, EX, 'i4', DAG,
         'Tested on I4 (S297 C015): a kingdom of the Naa Gbewaa tradition; the Bimbilla Naas are dated only from Abalsi (18.. – 1896) (WorldStatesmen; enwiki '
         '"Nanumba people" has no list). No dated succession before the colonial period (S305)',
         '依I4检验（S297 C015）：纳·格贝瓦传统之王国；宾比拉纳仅自阿巴尔西（18..—1896年）起有年代（WorldStatesmen；英文维基《纳农巴人》无王表）。殖民前无有年代之继承（S305）', SB),
        ('Wala (the Wa Naa)', '瓦拉（瓦纳）', 1650, 1898, CE, EX, 'i4', DAG,
         'Tested on I4 (S297 C015): the Wa Naas are listed from Saliya I, but only Pelepuo I (1680–1696) is dated before Mahama Fua (1887–1888) (WorldStatesmen); enwiki '
         '"Kingdom of Wala" is a stub; Babatu defeated Wa (1890) and Samori\'s son took it (late 1880s). No continuous dated succession (S305)',
         '依I4检验（S297 C015）：瓦纳自萨利亚一世起有表，然马哈马·富阿（1887—1888年）前仅佩勒普奥一世（1680—1696年）有年代（WorldStatesmen）；英文维基《瓦拉王国》为小作品；巴巴图败瓦'
         '（1890年），萨摩里之子取之（1880年代末）。无连续有年代之继承（S305）', SB)]:
    kw = dict(related_polity_id=rel_) if rel_ else {}
    XS.append(d.add_exclusion(name_en=nen, name_zh=nzh, start=s, end=e, start_precision=sp, end_precision=ep, region_id='reg.west_africa', outcome=out,
                              reason_en=ren, reason_zh=rzh, source=src, **kw))

# ------------------------------------------------------------------ 10. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
TFO = g('C', 'Forest farming, iron, gold mining and brass casting of the period.', '当时之林地农耕、冶铁、采金与铜铸。')
TFG = g('C', 'Firearms bought on the coast beside the forest crafts.', '沿海购入之火器，兼森林地区之工艺。')
TSV = g('C', 'Savanna farming, iron, cotton weaving and earthen building of the period.', '当时之草原农耕、冶铁、棉织与土坯建筑。')
TCV = g('C', 'Cavalry, iron and savanna crafts of the period.', '当时之骑兵、冶铁与草原工艺。')
STR = g('C', 'A society of royals, commoners and slaves.', '王族、平民与奴隶之社会。')
SLV = g('D', 'Slave raiding and the Atlantic slave trade; many enslaved.', '劫掠奴隶与大西洋奴隶贸易；被奴役者众。')
TRI = g('D', 'Slaves paid as tribute to Asante; raiding of neighbours.', '以奴隶向阿散蒂纳贡；劫掠邻邦。')
ISC = g('C', 'Islamic learning at court beside the royal cults.', '宫廷之伊斯兰学术兼王室崇拜。')
RT = {
  BON: [CC(g('B', 'Gold and kola traded through Begho with the north.', '经贝戈与北方贸易黄金与可乐果。'), L('expansion over the surrounding towns.', '扩张于周围诸城。'),
           g('C', 'Brass, textiles and the Apɔɔ festival.', '铜器、织物与阿波节。'), TFO, L('a kingdom of dependent towns.', '诸属城之王国。'), STR)],
  AKW: [CC(L('control of the trade paths north of Accra.', '控制阿克拉以北商路。'), g('C', 'A "predatory nation" on the paths.', '商路上之“掠夺之民”。'), ORDY, TFO,
           L('a kingdom of the Abrade lineage.', '阿布拉德世系之王国。'), STR),
        CC(g('B', 'Coastal revenues of Accra and the forts.', '阿克拉与诸堡之海岸收入。'), g('A', 'Conquered Accra, Ladoku and Agona; took Christiansborg.', '征服阿克拉、拉多库与阿戈纳；夺克里斯蒂安斯堡。'),
           ORDY, g('B', 'Musketeers replaced archers: the coast\'s military revolution.', '火枪手取代弓手：海岸之军事革命。'), g('C', 'Joint rule after Ansa Sasraku.', '安萨·萨斯拉库后共治。'), SLV),
        CC(g('B', 'Tribute from Whydah to Winneba.', '自维达至温尼巴之贡赋。'), g('B', 'Campaigns to Krepi and Kwahu; peak about 1710.', '征克雷皮与夸胡；约1710年极盛。'), ORDY,
           g('B', 'Musket armies of 25,000 or more.', '两万五千以上之火枪军。'), g('D', 'Internal divisions in the 1720s.', '1720年代内部分裂。'), SLV),
        CC(g('C', 'The Densu basin depopulated after 1730.', '1730年后登苏河流域人烟稀少。'), g('C', 'A reduced state after its defeat by Akyem.', '败于阿基姆后之缩小国家。'), ORDY, TFG,
           g('C', 'A regency, then the same house restored.', '摄政，后同一家族复位。'), SLV),
        CC(L('trade east of the Volta.', '沃尔特河以东之贸易。'), L('influence regained east of the Volta.', '于沃尔特河以东复有影响。'), ORDY, TFG, L('a long reign.', '长期在位。'), STR),
        CC(g('C', 'Palm-oil trade with the coast.', '与海岸之棕榈油贸易。'), g('C', 'Fought beside Asante in the Krepi War.', '随阿散蒂参与克雷皮战争。'), ORDY, TFG,
           g('C', 'Balanced between Asante and Britain.', '周旋于阿散蒂与英国之间。'), STR)],
  DEN: [CC(L('gold of the Ofin basin.', '奥芬河流域之黄金。'), L('a rising Akan kingdom.', '新兴阿坎王国。'), ORDY, TFO, L('a kingdom formed from Agona.', '由阿戈纳形成之王国。'), STR),
        CC(g('A', 'The leading gold producer and the western routes to the forts.', '首要产金国，掌通往诸堡之西部商路。'), g('A', 'Conquered Sefwi, Wassa and Aowin.', '征服塞夫维、瓦萨与阿奥温。'),
           g('C', 'Abankeseso\'s court and regalia.', '阿班凯塞索之宫廷与王器。'), TFG, g('B', 'An imperial capital over subordinate towns (Kea).', '统辖诸属城之帝都（基亚）。'), SLV),
        CC(g('C', 'Heavy tribute from Assin.', '阿辛之重贡。'), g('C', 'Took Assin; destroyed at Feyiase.', '取阿辛；覆于费亚塞。'), ORDY, TFG, g('D', 'Instability after Boa Amponsem\'s death.', '博阿·安蓬塞姆死后动荡。'), SLV)],
  ASA: [CC(g('C', 'Trade disrupted by the wars of the union.', '贸易为联盟之战所扰。'), g('B', 'Defeated Denkyira; checked on the Pra.', '败登基拉；受挫于普拉河。'),
           g('B', 'The Golden Stool and Okomfo Anokye\'s constitution.', '金凳与奥孔福·阿诺基之法度。'), TFG, g('B', 'A union of states under the Golden Stool.', '金凳下诸邦之联盟。'), SLV),
        CC(g('B', 'Gold, kola and the northern trade.', '黄金、可乐果与北方贸易。'), g('A', 'Conquered Bono, Akyem and eastern Gonja.', '征服博诺、阿基姆与贡贾东部。'),
           g('B', 'Royal arts of gold and kente.', '黄金与肯特布之王室工艺。'), TFG, g('B', 'Conquered states made provinces.', '所征诸国改为省。'), SLV),
        CC(g('B', 'Tribute from the northern provinces.', '北方诸省之贡赋。'), g('A', 'Took Dagomba; held the north.', '取达戈姆巴；控制北方。'), g('B', 'Royal arts and the Odwira festival.', '王室工艺与奥德维拉节。'),
           TFG, g('A', 'Kwadwo\'s appointed officials and the great roads.', '夸德沃之委任官员与大道。'), SLV),
        CC(g('A', 'Gold and the northern trade; direct access to the coast.', '黄金与北方贸易；直达海岸。'), g('S', 'Absorbed the Fante and reached the coast.', '并芳蒂，达于海岸。'),
           g('B', 'Bowdich\'s Kumasi of palaces and gold.', '鲍迪奇所见宫殿与黄金之库马西。'), TFG, g('A', 'A bureaucracy of appointed officials and the council.', '委任官员与议会之官僚体系。'), SLV),
        CC(g('B', 'Kola trade to the north; gold.', '北销之可乐果贸易；黄金。'), g('B', 'Won Nsamankow; lost at Katamanso.', '胜于恩萨曼科；败于卡塔曼索。'), g('B', 'Kumasi\'s court arts.', '库马西之宫廷工艺。'),
           TFG, g('A', 'Kwaku Dua I\'s long peace and central control.', '夸库·杜阿一世之久和与中央控制。'), SLV),
        CC(g('C', 'Trade cut by the wars and the civil war.', '贸易为战争与内战所断。'), g('C', 'Kumasi burnt in 1874.', '1874年库马西被焚。'), ORDY, TFG,
           g('D', 'Kings deposed; councils and civil war.', '国王被废；议会与内战。'), g('D', 'War, slavery and depopulation.', '战乱、奴役与人口减少。')),
        CC(g('C', 'A reduced economy under British pressure.', '英国压迫下萎缩之经济。'), g('C', 'No resistance in 1896.', '1896年未抵抗。'), ORDY, TFG,
           g('C', 'Prempeh reunited the provinces.', '普伦佩重整诸省。'), STR)],
  FAN: [CC(g('C', 'The coastal palm-oil and merchant economy.', '沿海棕榈油与商人经济。'), g('C', 'Raised 15,000 men against the Dutch.', '集兵一万五千抗荷兰人。'),
           g('B', 'Educated Fante leaders; an early African constitution.', '受教育之芳蒂领袖；早期非洲宪法。'), g('C', 'Coastal trade goods and firearms.', '沿海贸易品与火器。'),
           g('B', 'A written constitution with council and assembly.', '设议会与大会之成文宪法。'), g('C', 'Plans for roads and schools.', '修路与办学之计划。'))],
  DAG: [CC(L('savanna farming and trade.', '草原农耕与贸易。'), L('conquest of the earth-priests.', '征服土地祭司。'), ORDY, TSV, L('a kingdom of royal gates.', '诸王门之王国。'), ORDY),
        CC(g('C', 'Trade on the routes to Hausaland.', '通豪萨地区之商路贸易。'), g('C', 'Lost Daboya to Gonja.', '失达博亚于贡贾。'), ISC, TSV, g('C', 'Ya Naas chosen from the gates.', '自诸王门选立亚纳。'), STR),
        CC(g('C', 'Yendi a great market by 1788.', '1788年延迪为大市。'), g('D', 'Conquered by Asante.', '为阿散蒂所征服。'), ISC, TSV, g('C', 'Its own succession under tribute.', '纳贡下自主继承。'), TRI),
        CC(g('C', 'The Salaga trade disrupted.', '萨拉加贸易受扰。'), g('C', 'War with Kpembe; defeated at Adibo.', '与克彭贝交战；败于阿迪博。'), ISC, TSV, g('C', 'Andani II\'s long reign.', '安达尼二世之长治。'), STR)],
  WOG: [CC(L('farming of the Mossi plateau.', '莫西高原之农耕。'), L('cavalry raids; Askia\'s war.', '骑兵劫掠；阿斯基亚之战。'), ORDY, TCV, L('a kingdom with moving capitals.', '都城迁移之王国。'), ORDY),
        CC(g('C', 'Farming and the kola and salt trade.', '农耕与可乐果、盐贸易。'), L('no major campaigns recorded.', '无重大征战记载。'), ORDY, TCV,
           g('B', 'Court ministers and provinces under dimas.', '朝臣与迪马所治诸省。'), STR),
        CC(g('C', 'Trade with Muslim merchants.', '与穆斯林商人之贸易。'), L('wars among the Mossi.', '莫西诸国相争。'), ISC, TCV, g('B', 'A stable court; the Friday ceremony.', '稳定之宫廷；周五仪式。'), STR),
        CC(g('C', 'Farming and the northern trade.', '农耕与北方贸易。'), g('C', 'Wars among the Mossi; fell to Voulet.', '莫西诸国相争；陷于沃莱。'), ISC, TCV,
           g('C', 'Wobgo kept the Europeans out until 1896.', '沃布戈拒欧洲人至1896年。'), STR)],
  YAT: [CC(L('farming of the northern plateau.', '北部高原之农耕。'), g('B', 'The strongest Mossi cavalry; took Zondoma.', '莫西最强之骑兵；取宗多马。'), ORDY, TCV, L('a kingdom of naabas.', '诸纳巴之王国。'), ORDY),
        CC(g('C', 'Farming and trade with Ségou.', '农耕与对塞古之贸易。'), g('C', 'A succession war won with Bambara help.', '借班巴拉之助赢得继位之战。'), ORDY, TCV,
           g('C', 'Kango founded Ouahigouya.', '康戈建瓦希古亚。'), STR),
        CC(g('C', 'Farming and the northern trade.', '农耕与北方贸易。'), g('B', 'Repulsed the Fula jihads.', '击退富拉圣战。'), g('C', 'Traditional religion held against Islam.', '坚守传统宗教以抗伊斯兰。'), TCV,
           g('C', 'The rima; short reigns after 1822.', '诸里马；1822年后在位短促。'), STR),
        CC(g('C', 'Farming in a divided kingdom.', '分裂王国之农耕。'), g('D', 'Defeats by Yako, the Jelgoji and Riziam.', '败于亚科、杰尔戈吉与里齐亚姆。'), ORDY, TCV,
           g('D', 'Civil wars and a king in exile.', '内战与出亡之王。'), STR)],
  MAM: [CC(L('savanna farming and trade.', '草原农耕与贸易。'), L('a kingdom of the Gbewaa tradition.', '格贝瓦传统之王国。'), ISC, TSV, L('a senior kingdom of royal lineages.', '诸王族之长王国。'), ORDY),
        CC(L('savanna farming and trade.', '草原农耕与贸易。'), L('the walls of Nalerigu.', '纳莱里古之城墙。'), ISC, TSV, L('four reigns without dates.', '四王无年代。'), ORDY),
        CC(g('C', 'Trade on the routes to Hausaland.', '通豪萨地区之商路贸易。'), L('no major campaigns recorded.', '无重大征战记载。'), ISC, TSV, g('C', 'A long reign and short successions.', '长治与短暂之继位。'), STR),
        CC(g('C', 'Savanna trade disrupted by the raiders.', '草原贸易为劫掠者所扰。'), L('no major campaigns recorded.', '无重大征战记载。'), ISC, TSV, g('C', 'One long reign to the partition.', '一王长治至瓜分。'), STR)],
  NUN: [CC(L('savanna farming.', '草原农耕。'), L('wars with neighbours.', '与邻邦交战。'), ORDY, TSV, L('the premier Gurma state.', '古尔马诸国之首。'), ORDY),
        CC(L('savanna farming and trade.', '草原农耕与贸易。'), L('no major campaigns recorded.', '无重大征战记载。'), ORDY, TSV, g('C', 'The Buricimba dynasty\'s orderly successions.', '布里钦巴王朝之有序继位。'), STR),
        CC(L('savanna farming and trade.', '草原农耕与贸易。'), L('raids by the Fula of Liptako.', '利普塔科富拉人之劫掠。'), ORDY, TSV, g('C', 'A long reign, then a contested succession.', '长治后继位有争。'), STR)],
  GYA: [CC(g('B', 'Gold of Banda and the Bonduku trade.', '班达之金与邦杜库贸易。'), g('C', 'Extended over Banda, Jaman and Bonduku.', '扩及班达、贾曼与邦杜库。'), ORDY, TFO, L('an Aduana kingdom.', '阿杜阿纳王国。'), STR),
        CC(g('B', 'Gold production known as far as Fezzan.', '其产金之名远播费赞。'), g('D', 'Defeated by Asante; its capital destroyed.', '败于阿散蒂；都城被毁。'), g('C', 'Dyula marabouts beside the Akan cults.', '迪尤拉马拉布兼阿坎崇拜。'), TFO,
           g('C', 'Its own succession under tribute.', '纳贡下自主继承。'), TRI),
        CC(g('C', 'Gold and the Bonduku market; cattle losses (1892).', '黄金与邦杜库市场；牲畜损失（1892年）。'), g('D', 'Overrun by Samori.', '为萨摩里所破。'), g('C', 'Dyula scholars at Bonduku.', '邦杜库之迪尤拉学者。'), TFO,
           g('C', 'Autonomy revived; a French treaty.', '复自治；与法订约。'), g('D', 'Devastation of the towns in 1895.', '1895年城镇被毁。'))],
  GON: [CC(g('C', 'The salt of Daboya and the kola trade.', '达博亚之盐与可乐果贸易。'), g('B', 'Jakpa\'s conquests; Buna sacked.', '贾克帕之征服；劫布纳。'),
           g('B', 'Mosques of Buipe and Larabanga.', '布伊佩与拉拉班加之清真寺。'), TSV, g('C', 'Contested successions after Jakpa.', '贾克帕后继位有争。'), STR),
        CC(g('C', 'The kola trade to Hausaland.', '通豪萨地区之可乐果贸易。'), L('no major campaigns recorded.', '无重大征战记载。'), g('B', 'The Kitab Ghunja, a chronicle of the kingdom.', '王国之编年史《贡贾编年史》。'),
           TSV, g('C', 'A paramountcy rotating among the divisions.', '诸分区轮任之最高统治。'), STR),
        CC(g('B', 'Salaga, the great kola market.', '可乐果大市萨拉加。'), g('D', 'Conquered by Asante.', '为阿散蒂所征服。'), ISC, TSV, g('C', 'Its own succession under tribute.', '纳贡下自主继承。'), TRI),
        CC(g('C', 'Salaga destroyed in 1892.', '萨拉加于1892年被毁。'), g('D', 'Lost the east and the west to its neighbours.', '失东部与西部于邻邦。'), ISC, TSV,
           g('D', 'Civil war and an interregnum.', '内战与空位。'), g('D', 'Raids by Samori\'s and Babatu\'s armies.', '萨摩里与巴巴图之军劫掠。'))]}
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

# ------------------------------------------------------------------ 11. nominal years asserted (V46); rulers inside spans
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
