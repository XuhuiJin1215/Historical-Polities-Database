"""S304 — S3-G13-B7: the upper Niger and the Guinea highlands — the Kingdom of Kaarta (P00829), the Ségou Empire (P00866), the Kénédougou
Kingdom (P00841), the Kong Empire (P00865), the Imamate of Futa Jallon (P00875), the Caliphate of Hamdullahi (P00958), the Tukulor Empire
(P01009), the Samorian State (P01039) and the Kingdom of Koya (P00764); Baté, Kabadougou and Gwiriko (S297 C051), Tijani Tall's Massina
(C071), the Zabarma (C069) and the Sierra Leone–Liberia hinterland (C049) tested; the Bambara faamas after the Umarian conquests, the
French client rulers after 1890 and Ba Lobbo's rising noticed and tested. No polities added (B7 plan). Standards v1.60.
Every ruler row checked against the English Wikipedia ("Kaarta"; "Ségou Empire" § List of Faamas; "Kénédougou Kingdom"; "Kong Empire";
"Imamate of Futa Jallon", "Karamokho Alfa", "Ibrahima Sori", "Bokar Biro"; "Caliphate of Hamdullahi"; "Tukulor Empire", "Tidiani Tall";
"Samorian State"; "Kingdom of Koya" § List of Temne monarchs, after Stewart 2006) and an independent list: WorldStatesmen "Mali traditional
states" (Ka`arta, Segu, Dina, the Tijaniyya Jihad state, Kenedugu, Wassulu), "Guinea traditional states" (Fuuta Jaloo), "Côte d'Ivoire
traditional states" (Kong), "Burkinabe traditional states" (Gwiriko, Gurunsi) and "Sierra Leone Traditional States" (Temne, Kpaa Mende,
Sherbro, Kpaka), read 2026-11-25; the French Wikipedia ("Royaume du Kénédougou", "Royaume de Kaarta", "Empire de Kong"); for the ends and
spans Britannica ("The jihad of ʿUmar Tal", "Côte d'Ivoire: Precolonial kingdoms"), the Sierra Leone Web ("Nemgbana") and other search extracts.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations and ratings (rubric v2.1). No flags (§7c: the
Samorian State's infobox image is a "possible flag" without a source; Futa Jallon's is of the French protectorate, after the end; none for
the others); no administrations (W10: the French and British colonies are recorded elsewhere); no crosswalk (no Cliopatria layer, A7).
PROPOSED 2026-11-25 (S304). Report notes/sessions/2026-11-25-S304-G13-B7.md. Templates: changes/S303_G13_B6.py, changes/S302_G13_B5.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The end of the Kong Empire: 'a' 1895: after Monteil's retreat Kong pledged fealty to Samori (April 1895) and was absorbed into his
     state (enwiki "Samorian State": "their absorption into Samoridugu"); WorldStatesmen ends its list of famas in 1895 ("Destroyed by
     Samori Empire"), as do the frwiki infobox and enwiki "Kong, Ivory Coast" (1710–1895) | 'b' 1897: Samori destroyed the city after its
     revolt (23 May 1897; Britannica "Kong lasted until 1897") | 'c' 1898 as now (enwiki "Kong Empire" infobox; one date given for the
     destruction).
  D2 The tested states that pass I1–I3 with a dated list or a datable succession — Gwiriko, Kabadougou, Tijani Tall's Massina, the Zabarma
     emirate, the Kpaa Mende confederacy, and the Bambara faamas after the Umarian conquests: 'a' recorded `defer` and carried to the adds
     batch S3-G13-G1 (as S301 D6 a, S302 D6 a, S303 D3 a) | 'b' added now (+6 polities, ~14 phases, ~70 rows: over the W1 limits).
Run from the repo root:  python changes/S304_G13_B7.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S304')
DATE = '2026-11-25'
W = 'enwiki'
KAR, SEG, KEN, KON, FJA, HAM, TUK, SAM, KOY = 'P00829', 'P00866', 'P00841', 'P00865', 'P00875', 'P00958', 'P01009', 'P01039', 'P00764'
FTO, BUN, KAA = 'P00894', 'P02269', 'P00790'
TAG = ('S3-G13-B7 (S304): ', 'S3-G13-B7（S304）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI, FL, UN, EX, CE, DE = 'circa', 'floruit', 'unknown', 'exact', 'century', 'decade'
WMA = 'worldstatesmen_mali_native'

# ------------------------------------------------------------------ sources (2026-11-25)
S = dict(
    NG=('enwiki_upper_niger_g13b7', 'English Wikipedia, "Kaarta", "Ségou Empire", "Kénédougou Kingdom", "Kong Empire", "Kong, Ivory Coast", "Imamate of Futa '
        'Jallon", "Karamokho Alfa", "Ibrahima Sori", "Bokar Biro", "Caliphate of Hamdullahi", "Tukulor Empire", "Tidiani Tall", "Samorian State", "Kingdom of '
        'Koya", "Baté Empire", "Kabadougou Kingdom", "Gwiriko", "Zabarma Emirate", "Madam Yoko", "Sherbro people" (read through the API in the built-in browser, S304)',
        'https://en.wikipedia.org/wiki/Samorian_State',
        'Kaarta: Sounsan founded c. 1635, Massa 1650–1710, Foulakoro captured by Biton Coulibaly, re-founded by Sey Bamana 1754, Sira Bo 1761–1781, Desse Koro '
        'defeated by Mansong 1794, Bodian Moriba 1818–1832 (capital to Nioro), destroyed 1854 (Nioro seized April 1855 in "Tukulor Empire"). Ségou: Biton 1712, '
        'Kong invasion repulsed 1725, tondjon interregnum 1757–1766, Ngolo 1766, Noukouma 1818, Ségou fell 10 March 1861. Kénédougou: c. 1650, independent of Kong '
        '1825, Sikasso from 1877, siege by Samori 1887–1888, fell 1 May 1898. Kong: Seku Watara 1710, d. c. 1745, Famagan\'s siege of Ségou 1739, fealty to Samori '
        'April 1895, destroyed 23 May 1897 (or 18 May 1898). Futa Jallon: jihad from 1725, Talansan 1727, Karamokho Alfa d. c. 1751, Sori d. 1791 (c. 1784 in '
        '"Ibrahima Sori"), alternation agreed 1845, Porédaka 14 November 1896. Hamdullahi: Noukouma 1818, capital 1820, Timbuktu 1826/7, Hamdullahi taken 16 May '
        '1862. Tukulor: war on Tamba September 1852, Médine 1857, Ségou 10 March 1861, Hamdullahi May 1862, Umar killed February 1864, Ségou lost 1890, Nioro 1891, '
        'end 1893. Samori: faama 1878, almami 1884, Kenieba Koura 28 March 1886, Sikasso 1887–1888, Kankan 11 April 1891, moved east 1892, captured 29 September '
        '1898. Koya: c. 1505, Nembanga (1775–1793) and the treaty of 1788, war with the colony 1801–1807, British protectorate 31 August 1896.'),
    FR=('frwiki_upper_niger_g13b7', 'French Wikipedia, "Royaume du Kénédougou", "Royaume de Kaarta", "Empire de Kong" (built-in browser, S304)',
        'https://fr.wikipedia.org/wiki/Empire_de_Kong',
        'Kénédougou: Daoula\'s brother reigned to 1862, deposed by N\'Golo Kounanfan Traoré. Kaarta: Moussa Kourabo subdued Khasso in 1803; Bodian Mariba\'s apogee '
        '(1820s); Massa Demba of Ségou attacked again (1851–1854). Kong: Sékou d. 1745, Samanogo deposed by Koumbi three years later, Mori Maghari d. 1800; infobox '
        '"1895 Détruit par l\'Empire de Samory"; treaty with Binger signed by Karamokho-Oulé (10 January 1889).'),
    WG=('worldstatesmen_guinea_native', 'WorldStatesmen, "Guinea traditional states": Fuuta Jaloo (built-in browser, S304)',
        'https://www.worldstatesmen.org/Guinea_native.html',
        'The independent list for Futa Jallon: almaamis from Karamoko Alfa (c. 1727 – c. 1766) to Buubakar Biro (2nd time Jun 1894 – 14 Nov 1896), French '
        'protectorate 18 November 1896, state extinguished 1912.'),
    WC=('worldstatesmen_cote_divoire_native', 'WorldStatesmen, "Côte d\'Ivoire traditional states": Kong (Ouatara) (built-in browser, S304)',
        'https://www.worldstatesmen.org/Cote_dIvorie_native.html',
        'Kong founded 1690; famas from Sekou Ouatara (1690–1750) to Kombi Ouatara (1891–1895); "1895 Destroyed by Samori Empire"; briefly restored Sep 1898; '
        'divided between Côte d\'Ivoire and Upper Volta 1898; royalty suppressed 1913.'),
    WB=('worldstatesmen_burkina_native', 'WorldStatesmen, "Burkinabe traditional states": Gwiriko, Gurunsi (built-in browser, S304)',
        'https://www.worldstatesmen.org/Burkina_Faso_native.html',
        'Gwiriko founded 1714, rulers from Famaghan Wattara; Gurunsi conquered by Zerma horse traders c. 1870, rulers Alfa Hano (c. 1870 – c. 1874), Gazari '
        '(c. 1874–1883), Babatu (1883–1899), French occupation 1896–1897.'),
    WS=('worldstatesmen_sierra_leone_native', 'WorldStatesmen, "Sierra Leone Traditional States": Temne (Koya-Temne), Kpaa Mende, Sherbro, Kpaka (built-in '
        'browser, S304)', 'https://www.worldstatesmen.org/Sierra_Leone_native.html',
        'Temne kingdom c. 1505, British protectorate 31 August 1896; bais from Naimbanna I (1680–1720), Naimbanna II (1720 – 11 November 1793) to Bai Kompa '
        '(1890–1898); vacant 1872–1890 with Alimani Lahai Bundu regent; Bai Bureh in Kasseh 1887–1898. Kpaa Mende: Gbenyei, Gbanya Lango (d. 1878), Yoko '
        '(1878–1906). Sherbro: Bai Sherbro from 1825, kingdom ceased 1889. Kpaka (Gallinas): Siaka, Manna Siaka (to 1872), Jaya.'),
    IS=('upper_niger_independent_g13b7', 'Encyclopaedia Britannica, "The jihad of ʿUmar Tal" (western Africa) and "Côte d\'Ivoire: Precolonial kingdoms"; '
        'the Sierra Leone Web, "Nemgbana"; New World Encyclopedia, "Bamana Empire"; IRD (Horizon) on Kong (search extracts, S304)',
        'https://www.britannica.com/place/western-Africa/The-jihad-of-Umar-Tal',
        'Independent sources: "in 1854 the Bambara kingdom of Kaarta fell"; Ségou conquered 1861 (Britannica); Ségou seized 10 March 1861 (New World Encyclopedia); '
        '"Kong lasted until 1897, when it was destroyed by Samory Touré" (Britannica); Kong destroyed by Samory in 1897 (IRD); Nemgbana regent of Koya 1775–1793, '
        'by Koya custom the leading sub-rulers ruled as regents in turn after an obai\'s death until a new obai was crowned (Sierra Leone Web).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms (places)
for f_ in [dict(id='place.nioro', en='Nioro', zh='尼奥罗', note_en='Capital of Kaarta from Bodian Moriba (c. 1818) and of Umar Tall from 1855',
                note_zh='博迪安·莫里巴（约1818年）起为卡尔塔之都，1855年起为乌马尔·塔勒之都', modern_en='Nioro du Sahel', modern_zh='萨赫勒地区尼奥罗', country='MLI'),
           dict(id='place.sikasso', en='Sikasso', zh='锡卡索', note_en='Capital of Kénédougou from Tieba (1877), walled by the tata', note_zh='蒂耶巴（1877年）起为凯内杜古之都，筑有塔塔城墙',
                modern_en='Sikasso', modern_zh='锡卡索', country='MLI'),
           dict(id='place.dinguiraye', en='Dinguiraye', zh='丁吉拉耶', note_en='Umar Tall\'s town in Tamba (1851), base of the jihad', note_zh='乌马尔·塔勒于坦巴所建之城（1851年），圣战之根据地',
                modern_en='Dinguiraye', modern_zh='丁吉拉耶', country='GIN'),
           dict(id='place.bandiagara', en='Bandiagara', zh='班迪亚加拉', note_en='Tijani Tall\'s capital in Massina (1864), Ahmadu Tall\'s last seat (1891–1893)',
                note_zh='提贾尼·塔勒于马西纳之都（1864年），阿赫马杜·塔勒最后驻地（1891—1893年）', modern_en='Bandiagara', modern_zh='班迪亚加拉', country='MLI'),
           dict(id='place.dabakala', en='Dabakala', zh='达巴卡拉', note_en='Samori Ture\'s base in the east (1895–1898)', note_zh='萨摩里·杜尔东迁后之根据地（1895—1898年）',
                modern_en='Dabakala', modern_zh='达巴卡拉', country='CIV')]:
    d.add_term('places', source=W, **f_)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


SRC = {KAR: ';'.join((W, NG, FR, WMA, IS)), SEG: ';'.join((W, NG, WMA, IS)), KEN: ';'.join((W, NG, FR, WMA)), KON: ';'.join((W, NG, FR, WC, IS)),
       FJA: ';'.join((W, NG, WG)), HAM: ';'.join((W, NG, WMA)), TUK: ';'.join((W, NG, WMA, IS)), SAM: ';'.join((W, NG, WMA)), KOY: ';'.join((W, NG, WS, IS))}
ALL = (KAR, SEG, KEN, KON, FJA, HAM, TUK, SAM, KOY)

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. labels and spans
d.set_polity(KAR, source=SRC[KAR], enwiki='Kaarta', wikidata='Q924833', evidence_tier='A', founder_en='Sunsana', founder_zh='松萨纳', present_day_codes='MLI;MRT;SEN')
d.set_polity(SEG, source=SRC[SEG], enwiki='Ségou Empire', wikidata='Q762084', evidence_tier='A', founder_en='Mamary (Biton) Coulibaly', founder_zh='马马里（比顿）·库利巴利',
             present_day_codes='MLI')
d.set_polity(KEN, source=SRC[KEN], enwiki='Kénédougou Kingdom', wikidata='Q15824804', evidence_tier='B', founder_en='Nanka Traoré', founder_zh='南卡·特拉奥雷',
             present_day_codes='MLI;CIV;BFA')
d.set_polity(KON, source=SRC[KON], enwiki='Kong Empire', wikidata='Q1587244', evidence_tier='A', founder_en='Seku Watara', founder_zh='塞库·瓦塔拉',
             present_day_codes='CIV;BFA;MLI;GHA')
d.set_polity(FJA, source=SRC[FJA], enwiki='Imamate of Futa Jallon', wikidata='Q760741', evidence_tier='A', founder_en='Karamokho Alfa', founder_zh='卡拉莫科·阿尔法',
             present_day_codes='GIN;SEN;GNB')
d.set_polity(HAM, source=SRC[HAM], enwiki='Caliphate of Hamdullahi', wikidata='Q635394', evidence_tier='A', founder_en='Seku Amadu', founder_zh='塞古·阿马杜',
             present_day_codes='MLI')
d.set_polity(TUK, source=SRC[TUK], enwiki='Tukulor Empire', wikidata='Q536476', evidence_tier='A', founder_en='Umar Tall', founder_zh='乌玛·塔尔',
             present_day_codes='MLI;SEN;GIN;MRT')
d.set_polity(SAM, source=SRC[SAM], enwiki='Samorian State', wikidata='Q568712', evidence_tier='A', founder_en='Samori Ture', founder_zh='萨摩里·杜尔',
             present_day_codes='GIN;MLI;CIV;SLE')
d.set_polity(KOY, source=SRC[KOY], enwiki='Kingdom of Koya', wikidata='Q6412616', evidence_tier='A', present_day_codes='SLE')

assert [(s['start'], s['end']) for s in d.spans(KAR)] == [('1635', '1854')]
d.set_span(KAR, 1, start_precision=CI, end_precision=EX, certainty=DI, source=SRC[KAR],
           note_en=TAG[0] + 'The Bambara kingdom of the Massassi (Coulibaly) between the upper Senegal and the Niger: by tradition Sunsana founded Sounsan near Mourdiah '
           'about 1635 and his son Massa built a raiding kingdom (1650–1710); Benefali fought Biton Coulibaly of Ségou, who besieged and captured Foulakoro (1754). '
           'Sey Bamana, who had fled Ségou, re-established the kingdom the same year; Sira Bo (1761–1781) made it a regional power with a fixed capital at '
           'Diangounté and vassalised Diarra and Khasso (1777); Desse Koro lost Guemou to Mansong Diarra (1794); Musakura subdued Khasso (1803, frwiki); Bodian '
           'Moriba made peace with Ségou after thirty years of war and moved the capital to Nioro. Ends with al-Hajj Umar\'s conquest: Nioro taken and Mamady Kandian '
           'and his family put to death (1854; Britannica: "in 1854 the Bambara kingdom of Kaarta fell"; April 1855 in enwiki "Tukulor Empire"). The Massassi went on '
           'resisting under Diringa Mori and others, and the French restored a faama in 1888–1891 (recorded, D2 a). The re-founding of 1754 is not a gap (the same '
           'house re-established the state in the year of Foulakoro\'s capture). Evidence tier A (I4 v1.24): first contemporary record French reports of the upper '
           'Senegal in the 18th century and Mungo Park (1796), within the first half (midpoint 1745).',
           note_zh=TAG[1] + '塞内加尔河上游与尼日尔河之间马萨西（库利巴利）氏之班巴拉王国：依传说松萨纳约1635年于穆尔迪亚附近建松桑，其子马萨建劫掠为生之王国（1650—1710年）；'
           '贝内法利与塞古之比顿·库利巴利交战，比顿围攻并俘富拉科罗（1754年）。自塞古出奔之塞伊·巴马纳同年重建王国；西拉·博（1761—1781年）使之成为地区强国，定都贾贡泰，'
           '以迪亚拉与哈索为藩属（1777年）；德塞·科罗失格穆于曼松·迪亚拉（1794年）；穆萨库拉降服哈索（1803年，法文维基）；博迪安·莫里巴结束与塞古三十年之战，迁都尼奥罗。'
           '哈只乌马尔征服而止：尼奥罗陷落，马马迪·坎迪安及其家族被处死（1854年；不列颠百科：“1854年班巴拉王国卡尔塔陷落”；英文维基《图库勒尔帝国》作1855年4月）。马萨西人于'
           '迪林加·莫里等人领导下继续抵抗，法国于1888—1891年复立法马（已记录，D2 a）。1754年之重建非间断（同一家族于富拉科罗被俘之年重建国家）。证据等级A（I4 v1.24）：'
           '最早同时代记载为18世纪法国关于塞内加尔河上游之报告与蒙戈·帕克（1796年），在前半期内（中点1745年）。')

assert [(s['start'], s['end']) for s in d.spans(SEG)] == [('1712', '1861')]
d.set_span(SEG, 1, start_precision=CI, end_precision=EX, certainty=PR, source=SRC[SEG],
           note_en=TAG[0] + 'The Bambara (Bamana) empire of Ségou on the middle Niger: Kaladian Coulibaly led a small Bambara kingdom at Ségou from about 1640 (it '
           'disintegrated after him); his great-grandson Mamary Coulibaly, elected head of a tòn about 1712, made it a personal army of the tondjon, took the title '
           'bitòn and founded the empire, defeating Kong (1725) and Famagan\'s nine-month siege (1739–1740) and taking Massina, Djenné and the Mali rump of Niani '
           '(1751). After his death (1755) the tondjon made and unmade faamas until Ngolo Diarra seized the throne (1766); the Ngolosi ruled to the end, Mansong '
           'Diarra at the height of its power (Ségou about 30,000 people; Mungo Park, 1796). Seku Amadu\'s victory at Noukouma (1818) cost it Massina and Djenné. '
           'Ends with al-Hajj Umar\'s conquest: the battle of Witala (September 1860) and the fall of Ségou (10 March 1861; Britannica). The Ngolosi faamas went on '
           'resisting from the east until the French took Ségou (1890), and the French named two faamas in 1890–1893 (recorded, D2 a). Evidence tier A (I4 v1.24): '
           'first contemporary record the Timbuktu chronicles (Tarikh al-Fattash continuations) and French reports in the 18th century, within the first half '
           '(midpoint 1786).',
           note_zh=TAG[1] + '尼日尔河中游塞古之班巴拉（巴马纳）帝国：卡拉迪安·库利巴利约1640年起领塞古之小班巴拉王国（其死后解体）；其曾孙马马里·库利巴利约1712年被推为一“通”之首，'
           '改组为通琼私军，称比顿而建帝国，败孔格（1725年），挫法马甘九个月之围（1739—1740年），取马西纳、杰内及马里残部尼亚尼（1751年）。其死（1755年）后通琼废立法马，'
           '至恩戈洛·迪亚拉夺位（1766年）；恩戈洛西氏统治至终，曼松·迪亚拉时国力极盛（塞古约三万人；蒙戈·帕克，1796年）。塞古·阿马杜于努库马之胜（1818年）使其失马西纳与杰内。'
           '哈只乌马尔征服而止：维塔拉之战（1860年9月）与塞古陷落（1861年3月10日；不列颠百科）。恩戈洛西氏法马自东部继续抵抗，至法国取塞古（1890年），法国于1890—1893年立二法马'
           '（已记录，D2 a）。证据等级A（I4 v1.24）：最早同时代记载为廷巴克图编年史续编与18世纪法国报告，在前半期内（中点1786年）。')

assert [(s['start'], s['end']) for s in d.spans(KEN)] == [('1650', '1898')]
d.set_span(KEN, 1, start_precision=CI, end_precision=EX, certainty=DI, source=SRC[KEN],
           note_en=TAG[0] + 'The kingdom of the Traoré famas in the Senufo country of the upper Bani and Bagoé: founded in the 17th century by Nanka Traoré of a Dyula '
           'clan from near Kankan (c. 1650 in enwiki; 1600 in frwiki; before 1650 in WorldStatesmen); five to seven undated famas ruled before Daula Ba (enwiki). In '
           'the 18th century it was a far-flung dependency of Kong; under Daula Ba it established its independence about 1825 (enwiki) and fought Bobo-Dioulasso '
           '(Gwiriko) and Kong. The capital was Bougoula until Tieba moved it to Sikasso (1877) and built the tata; Samori besieged Sikasso for fifteen months '
           '(1887–1888) and failed; Tieba allied with the French. Ends when Babemba refused tribute and the French took Sikasso by assault (1 May 1898); he had his '
           'guards kill him. Evidence tier B (I4 v1.24): first contemporary record Binger\'s visit (1888), in the second half (midpoint 1774).',
           note_zh=TAG[1] + '巴尼河与巴戈埃河上游塞努福地区特拉奥雷氏法马之王国：17世纪由来自康康附近迪尤拉氏族之南卡·特拉奥雷所建（英文维基约1650年；法文维基1600年；'
           'WorldStatesmen作1650年以前）；达乌拉·巴之前有五至七位无年代之法马（英文维基）。18世纪为孔格之远方附庸；达乌拉·巴时约1825年独立（英文维基），与博博迪乌拉索（圭里科）'
           '及孔格交战。都布古拉，至蒂耶巴迁都锡卡索（1877年）并筑塔塔城墙；萨摩里围锡卡索十五个月（1887—1888年）未克；蒂耶巴与法国结盟。巴本巴拒纳贡、法军强攻锡卡索（1898年5月1日）'
           '而止；巴本巴令卫士杀己。证据等级B（I4 v1.24）：最早同时代记载为班热之访问（1888年），在后半期（中点1774年）。')

assert [(s['start'], s['end']) for s in d.spans(KON)] == [('1710', '1898')]
d.set_span(KON, 1, end=1895, start_precision=CI, end_precision=EX, certainty=DI, source=SRC[KON],
           note_en=TAG[0] + 'The Dyula state of the Watara (Ouattara) war house at Kong: Seku Watara overthrew Lasiri Gbambele and took Kong about 1710 (1690 in '
           'WorldStatesmen); his house took the trade routes from the Black Volta to the Bani, Famagan took Sya (Bobo-Dioulasso, 1737) and besieged Ségou (1739–1740). '
           'After Seku\'s death (c. 1745) the empire became a constellation of Watara fiefs (Gwiriko independent from c. 1740, recorded) under the senior branch in Kong; '
           'a stalemate with Asante left Kong independent. Its power and trade declined in the 19th century; Karamokho Oule dominated Kong from 1847 and signed '
           'Binger\'s treaty (10 January 1889; not acted on, R3 a). Ends when Monteil\'s column retreated and Kong pledged fealty to Samori (April 1895) and was '
           'absorbed into his state (D1 a: WorldStatesmen ends its famas in 1895; enwiki "Kong, Ivory Coast" 1710–1895); Samori destroyed the city after its revolt '
           '(23 May 1897; Britannica 1897; 1898 in enwiki "Kong Empire"); the French restored a fama in 1898 (recorded). Evidence tier A (I4 v1.24): first contemporary '
           'record the Kitab Ghunja (18th century), within the first half (midpoint 1802).',
           note_zh=TAG[1] + '孔格瓦塔拉武士家族之迪尤拉国家：塞库·瓦塔拉推翻拉西里·甘贝莱，约1710年取孔格（WorldStatesmen作1690年）；其家族控制自黑沃尔特河至巴尼河之商路，'
           '法马甘取西亚（博博迪乌拉索，1737年）并围塞古（1739—1740年）。塞库死（约1745年）后帝国成为以孔格长支为首之瓦塔拉诸封地之集合（圭里科约1740年起独立，已记录）；与阿散蒂'
           '相持，孔格保持独立。19世纪国力与贸易衰退；卡拉莫霍·乌莱1847年起主导孔格，签班热条约（1889年1月10日；未付诸实施，R3 a）。蒙泰伊纵队退却、孔格向萨摩里效忠（1895年4月）'
           '并被并入其国而止（D1 a：WorldStatesmen之法马表止于1895年；英文维基《孔格（科特迪瓦）》作1710—1895年）；萨摩里于孔格叛乱后毁城（1897年5月23日；不列颠百科作1897年；英文维基'
           '《孔格帝国》作1898年）；法国于1898年复立法马（已记录）。证据等级A（I4 v1.24）：最早同时代记载为《贡贾编年史》（18世纪），在前半期内（中点1802年）。')

assert [(s['start'], s['end']) for s in d.spans(FJA)] == [('1725', '1896')]
d.set_span(FJA, 1, start_precision=CI, end_precision=EX, certainty=PR, source=SRC[FJA],
           note_en=TAG[0] + 'The Fula almamyate of the Futa Jallon highlands: the Muslim Fulbe and Malinke revolt under Alfa Ba (1720s) and his son Ibrahima Sambegu, '
           'Karamokho Alfa, who defeated the Yalunka at Talansan (1727) and was installed at Fugumba as the first almamy, with Timbo as the capital; a federation of '
           'nine diwe under a council of elders. Ibrahima Sori, the military leader, became almamy after him (c. 1751) and made Futa Jallon a power; after Sori\'s '
           'death (1791) the Alfaya and Soriya contested the office until they agreed to alternate every two years (1845). The Hubbu revolt, the conquest of Kaabu '
           '(Kansala, 1867) and the alliance with Samori (1879) followed; the French treaties of 1881 and 1893 were read differently by the two sides (no protectorate '
           'in the Arabic text: not acted on, R3 a). Ends when the French deposed Bokar Biro, occupied Timbo (3 November 1896) and killed him at Porédaka (14 November '
           '1896); protectorate of 18 November 1896 (WorldStatesmen). Nominal end: 1912 (almamys named by the French under the protectorate; recorded). Evidence tier A (I4 v1.24): first '
           'contemporary record European reports from the coast in the 18th century (the British mission of 1794).',
           note_zh=TAG[1] + '富塔贾隆高原之富拉阿尔马米国：穆斯林富尔贝人与马林凯人于阿尔法·巴（1720年代）及其子伊卜拉希马·桑贝古（卡拉莫科·阿尔法）领导下起事，后者于塔兰桑败亚伦卡人'
           '（1727年），于富贡巴就任首任阿尔马米，以廷博为都；为长老会议下九省之联邦。军事首领伊卜拉希马·索里继之为阿尔马米（约1751年），使富塔贾隆成为强国；索里死（1791年）后'
           '阿尔法亚与索里亚两派争位，至1845年议定每二年轮替。其后有胡布起义、征服卡布（坎萨拉，1867年）与萨摩里结盟（1879年）；1881年与1893年法国条约双方理解不同（阿拉伯文本无保护'
           '条款：未付诸实施，R3 a）。法国废博卡尔·比罗、占廷博（1896年11月3日）并于波雷达卡杀之（1896年11月14日）而止；1896年11月18日保护（WorldStatesmen）。名义终止：1912年（保护国下由法国任命之阿尔马米；已记录）。证据等级A（I4 v1.24）：最早同时代记载为18世纪沿海欧洲人报告（1794年英国使团）。')

assert [(s['start'], s['end']) for s in d.spans(HAM)] == [('1818', '1862')]
d.set_span(HAM, 1, start_precision=EX, end_precision=EX, certainty=C, source=SRC[HAM],
           note_en=TAG[0] + 'The Fula caliphate (the Dina) of the inner Niger delta: the preacher Seku Amadu Lobbo defeated the Fulani ardos and Ségou at Noukouma (1818), '
           'took Djenné, built the capital Hamdullahi (1820), subdued the Fulani chiefs one by one and took Timbuktu (1826/7); a Grand Council of forty elected the '
           'almami, sharia was enforced and a code regulated the delta\'s herders and farmers. Amadu II (1845) lost Timbuktu\'s obedience; Amadu III (1853) was '
           'elected over his uncles and opposed al-Hajj Umar, aiding Ségou. Ends when Umar defeated Massina at Cayawal, executed Amadu III and entered Hamdullahi '
           '(16 May 1862; WorldStatesmen). Ba Lobbo\'s rising retook Hamdullahi (February 1864) without restoring the caliphate (recorded). Evidence tier A (I4 v1.24): '
           'Arabic chronicles and letters of the period (al-Bakkay, the Kunta) and Barth (1853).',
           note_zh=TAG[1] + '尼日尔河内三角洲之富拉哈里发国（迪纳）：传道者塞古·阿马杜·洛博于努库马败富拉阿尔多与塞古（1818年），取杰内，建都哈姆杜拉希（1820年），逐一降服富拉诸酋，'
           '取廷巴克图（1826/7年）；四十人大议会推选阿尔马米，施行沙里亚，以法典规范三角洲之牧民与农民。阿马杜二世（1845年）时廷巴克图不服；阿马杜三世（1853年）越其诸叔父当选，'
           '与哈只乌马尔为敌，援助塞古。乌马尔于卡亚瓦尔败马西纳，处死阿马杜三世，入哈姆杜拉希（1862年5月16日；WorldStatesmen）而止。巴·洛博之起事复取哈姆杜拉希（1864年2月），然未'
           '恢复哈里发国（已记录）。证据等级A（I4 v1.24）：同时代阿拉伯文编年史与书信（巴卡伊、昆塔氏）及巴尔特（1853年）。')

assert [(s['start'], s['end']) for s in d.spans(TUK)] == [('1852', '1893')]
d.set_span(TUK, 1, start_precision=EX, end_precision=EX, certainty=PR, source=SRC[TUK],
           note_en=TAG[0] + 'The Tijani jihad state of al-Hajj Umar Tall: from Dinguiraye, granted by the king of Tamba (1851), Umar defeated Tamba (September 1852) and '
           'took Bambuk, Kaarta (Nioro, 1854/1855) and the upper Senegal; repulsed by the French at Médine (1857), he agreed spheres with them (1860) and took '
           'Ségou (10 March 1861) and Hamdullahi (16 May 1862). Ba Lobbo\'s rising besieged him in Hamdullahi; he fled and was killed (February 1864). His son '
           'Ahmadu, named successor in 1860, ruled from Ségou against Bambara revolts and his brothers in Nioro and Koniakary; Tijani Tall held Massina from '
           'Bandiagara out of Ahmadu\'s reach (recorded, D2 a). Muntaga\'s revolt (1884) took Ahmadu to Nioro; Archinard took Ségou (6 April 1890) and Nioro (1 January '
           '1891), and Ahmadu moved to Bandiagara. Ends when the French took Bandiagara (29 April 1893, WorldStatesmen) and Ahmadu left for Sokoto; the French named '
           'Aguibou Tall in Massina (to 1902, recorded). Evidence tier A (I4 v1.24): French records and Umar\'s letters throughout.',
           note_zh=TAG[1] + '哈只乌马尔·塔勒之提加尼派圣战国家：乌马尔以坦巴王所赐之丁吉拉耶（1851年）为据，败坦巴（1852年9月），取班布克、卡尔塔（尼奥罗，1854/1855年）及塞内加尔河上游；'
           '于梅迪纳为法国所阻（1857年），与之划定势力范围（1860年），取塞古（1861年3月10日）与哈姆杜拉希（1862年5月16日）。巴·洛博之起事围之于哈姆杜拉希；其出逃被杀（1864年2月）。'
           '其子阿赫马杜1860年被立为继承人，自塞古统治，平班巴拉叛乱及其在尼奥罗与科尼亚卡里之诸兄弟；提贾尼·塔勒据班迪亚加拉守马西纳，阿赫马杜不能制（已记录，D2 a）。蒙塔加叛乱'
           '（1884年）使阿赫马杜移驻尼奥罗；阿希纳尔取塞古（1890年4月6日）与尼奥罗（1891年1月1日），阿赫马杜移驻班迪亚加拉。法军取班迪亚加拉（1893年4月29日，WorldStatesmen）、'
           '阿赫马杜出奔索科托而止；法国立阿吉布·塔勒于马西纳（至1902年，已记录）。证据等级A（I4 v1.24）：全程有法国记载与乌马尔书信。')

assert [(s['start'], s['end']) for s in d.spans(SAM)] == [('1878', '1898')]
d.set_span(SAM, 1, start_precision=EX, end_precision=EX, certainty=PR, source=SRC[SAM],
           note_en=TAG[0] + 'The Malinke state of Samori Ture (Samoridugu): from a warband in the Toron (1866–1873) and the alliance with Baté (1875), Samori took the '
           'Buré gold fields and declared himself faama with Bissandugu as his capital (1878); almami from 1884. He fought the French at Samaya (1882) and Woyo Wayanko '
           '(1883), won the treaty of Kenieba Koura (28 March 1886), put down the Wassoulou revolt and failed before Sikasso (1887–1888). Archinard took Kankan '
           '(11 April 1891) and Bissandugu; the council of Frankonedou (9 May 1892) moved the state east by scorched earth to Kabadougou and then Dabakala (1895), '
           'where it took Kong (1895) and Bouna (1897). Ends with Samori\'s capture at Guélémou (29 September 1898) and exile to Gabon (WorldStatesmen; enwiki). Before '
           '1878 Samori was a war leader without a state (WorldStatesmen\'s "fama 1870–1884" names him from his warband years, not entered). Evidence tier A (I4 v1.24): '
           'French records throughout.',
           note_zh=TAG[1] + '萨摩里·杜尔之马林凯国家（萨摩里杜古）：萨摩里自托龙之一支武装（1866—1873年）起，与巴泰结盟（1875年），取布雷金矿，以比桑杜古为都自称法马（1878年）；1884年起'
           '称阿尔马米。与法军战于萨马亚（1882年）与沃约·瓦扬科（1883年），得凯涅巴·库拉条约（1886年3月28日），平瓦苏卢叛乱，攻锡卡索未克（1887—1888年）。阿希纳尔取康康（1891年4月11日）'
           '与比桑杜古；弗兰科内杜会议（1892年5月9日）决定以焦土东迁至卡巴杜古，再至达巴卡拉（1895年），取孔格（1895年）与布纳（1897年）。萨摩里于盖莱穆被俘（1898年9月29日）、流放加蓬'
           '而止（WorldStatesmen；英文维基）。1878年前萨摩里为无国之武装首领（WorldStatesmen称其“1870—1884年为法马”，指其武装时期，未录入）。证据等级A（I4 v1.24）：全程有法国记载。')

assert [(s['start'], s['end']) for s in d.spans(KOY)] == [('1505', '1896')]
d.set_span(KOY, 1, start_precision=CI, end_precision=EX, certainty=DI, source=SRC[KOY],
           note_en=TAG[0] + 'The Temne kingdom of Koya around the Sierra Leone estuary, founded about 1505 by migrants from the north seeking the Portuguese trade '
           '(enwiki); the obai (bai) ruled over sub-kingdoms under nobles titled gbana, and by Koya custom the leading sub-rulers ruled as regents in turn after an '
           'obai\'s death until a new obai was crowned (Sierra Leone Web). The early kings are known only from Stewart\'s list (WorldStatesmen begins in 1680). Under '
           'Nembanga (Naimbanna II, regent 1775–1793) Koya signed the treaty of 1788 giving the Freetown peninsula to the colony; it fought the colony and the Susu '
           '(1801–1807), lost the northern shore and Port Loko, regained the port (1815) and defeated the Loko (1841); the Alikali of Port Loko held the kingship in '
           'the 19th century. Ends with the British protectorate over the hinterland (31 August 1896; WorldStatesmen; enwiki), after which the kings lost virtually all '
           'power; the Hut Tax War of Bai Bureh of Kasseh followed (1898). Evidence tier A (I4 v1.24): first contemporary record Portuguese reports of the Sierra Leone '
           'estuary in the 16th century (Almada, 1594).',
           note_zh=TAG[1] + '塞拉利昂河口一带滕姆尼人之科亚王国，约1505年由北方寻求葡萄牙贸易之移民所建（英文维基）；奥拜（拜）统辖由称“格巴纳”之贵族治理之诸属国，依科亚习惯，'
           '奥拜死后诸主要属国君主轮流摄政，至末一人死方加冕新奥拜（塞拉利昂网）。早期诸王仅见于斯图尔特之王表（WorldStatesmen始于1680年）。内姆巴纳（奈姆班纳二世，1775—1793年摄政）'
           '时科亚签1788年条约，将弗里敦半岛让与殖民地；与殖民地及苏苏人交战（1801—1807年），失北岸与洛科港，复得该港（1815年），败洛科人（1841年）；19世纪洛科港之阿利卡利掌王位。'
           '英国对内地之保护（1896年8月31日；WorldStatesmen；英文维基）而止，此后诸王几失全部权力；继之有卡塞之拜·布雷之茅屋税战争（1898年）。证据等级A（I4 v1.24）：最早同时代记载为'
           '16世纪葡萄牙关于塞拉利昂河口之报告（阿尔马达，1594年）。')

# relations (legacy succeeded_by Kaarta, Ségou, Hamdullahi → Tukulor are kept)
d.add_relation(KON, SAM, 'merged_into', start='1895', certainty=DI, source=SRC[KON], note_en='Kong pledged fealty to Samori and was absorbed into his state (D1 a)',
               note_zh='孔格向萨摩里效忠并被并入其国（D1 a）')
d.add_relation(KEN, KON, 'vassal_of', end='1825', certainty=DI, source=SRC[KEN], note_en='A far-flung dependency of Kong in the 18th century (enwiki)',
               note_zh='18世纪为孔格之远方附庸（英文维基）')

# ------------------------------------------------------------------ 3. re-phasing (§1a)
PH = {}
PH[KAR] = d.rephase(KAR, [
    P(1635, 1754, 'Sunsana, Massa and Benefali', '松萨纳、马萨与贝内法利',
      'From the founding of Sounsan by tradition (c. 1635): Massa\'s raiding kingdom, Benefali\'s long war with Ségou, Foulakoro besieging Mourdiah, until his capture '
      'by Biton Coulibaly (1754).', '自依传说建松桑（约1635年）起：马萨之劫掠王国，贝内法利与塞古之长期战争，富拉科罗围穆尔迪亚，至其为比顿·库利巴利所俘（1754年）止。'),
    P(1754, 1781, 'The re-founding and Sira Bo', '重建与西拉·博',
      'From Sey Bamana\'s re-establishment of the kingdom (1754): Deniba Bo, Sira Bo\'s capital at Diangounté, Diarra and Khasso vassalised (1777), until Sira Bo\'s '
      'death (1781).', '自塞伊·巴马纳重建王国（1754年）起：德尼巴·博，西拉·博定都贾贡泰，以迪亚拉与哈索为藩属（1777年），至西拉·博去世（1781年）止。'),
    P(1781, 1815, 'The wars with Ségou', '与塞古之战',
      'From Desse Koro (1781): the thirty years\' war with Ségou, Guemou taken by Mansong Diarra (1794), Mungo Park\'s passage (1796), Musakura\'s conquest of Khasso '
      '(1803), until Bodian Moriba (1815).', '自德塞·科罗（1781年）起：与塞古之三十年战争，格穆为曼松·迪亚拉所取（1794年），蒙戈·帕克途经（1796年），穆萨库拉征服哈索（1803年），'
      '至博迪安·莫里巴（1815年）止。'),
    P(1815, 1854, 'Bodian Moriba and Nioro', '博迪安·莫里巴与尼奥罗',
      'From Bodian Moriba (1815 in WorldStatesmen, 1818 in enwiki): peace with Ségou, the capital at Nioro, raids on Galam and Bambuk, the wars '
      'with the Diawara and Massina (1843–1844), until al-Hajj Umar\'s conquest (1854).',
      '自博迪安·莫里巴（WorldStatesmen作1815年，英文维基作1818年）起：与塞古言和，都尼奥罗，劫掠加拉姆与班布克，与迪亚瓦拉人及马西纳之战（1843—1844年），至哈只乌马尔征服（1854年）止。')],
    source=SRC[KAR])
PH[SEG] = d.rephase(SEG, [
    P(1712, 1755, 'Biton Coulibaly', '比顿·库利巴利',
      'From Mamary Coulibaly\'s election as head of the tòn (c. 1712): the tondjon army and the war-canoe fleet, Kong repulsed (1725) and Famagan\'s siege (1739–1740), '
      'Massina, Djenné and Niani taken, until his death (1755).',
      '自马马里·库利巴利被推为“通”之首（约1712年）起：通琼军与战舟舰队，击退孔格（1725年）与法马甘之围（1739—1740年），取马西纳、杰内与尼亚尼，至其去世（1755年）止。'),
    P(1755, 1766, 'The tondjon interregnum', '通琼空位期',
      'From Biton\'s death (1755): Dinkoro assassinated, the Muslim Ali deposed, faamas made and unmade by the tondjon, Kafa Dyougou at Gassin, until Ngolo Diarra '
      'seized the throne (1766).', '自比顿去世（1755年）起：丁科罗遇刺，穆斯林阿里被废，通琼废立法马，卡法·久古据加辛，至恩戈洛·迪亚拉夺位（1766年）止。'),
    P(1766, 1808, 'Ngolo and Mansong Diarra', '恩戈洛与曼松·迪亚拉',
      'From Ngolo Diarra\'s seizure of power (1766): Timbuktu and Massina taken, Mansong\'s cavalry and the war with Kaarta, Mungo Park at Ségou (1796), until '
      'Mansong\'s death (1808).', '自恩戈洛·迪亚拉夺权（1766年）起：取廷巴克图与马西纳，曼松之骑兵与对卡尔塔之战，蒙戈·帕克至塞古（1796年），至曼松去世（1808年）止。'),
    P(1808, 1839, 'Da Diarra and the loss of Massina', '达·迪亚拉与失马西纳',
      'From Da Diarra (1808): Noukouma (1818) and the loss of Massina and Djenné to Seku Amadu, peace with Kaarta, Tiéfolo, until his death (1839).',
      '自达·迪亚拉（1808年）起：努库马之战（1818年）及失马西纳与杰内于塞古·阿马杜，与卡尔塔言和，蒂耶福洛，至其去世（1839年）止。'),
    P(1839, 1861, 'The last faamas and al-Hajj Umar', '末代诸法马与哈只乌马尔',
      'From Tiéfolo\'s death (1839): faamas in rapid succession under the tondjon leaders, Massala Demba\'s war on Kaarta, Torokoro Mari executed, until Umar took '
      'Ségou (10 March 1861).', '自蒂耶福洛去世（1839年）起：通琼首领操纵下法马频繁更迭，马萨拉·登巴攻卡尔塔，托罗科罗·马里被处死，至乌马尔取塞古（1861年3月10日）止。')],
    source=SRC[SEG])
PH[KEN] = d.rephase(KEN, [
    P(1650, 1825, 'The Traoré under Kong', '孔格属下之特拉奥雷氏',
      'From Nanka Traoré\'s founding (c. 1650): the Senufo country of the plain, five to seven undated famas, Kénédougou a dependency of Kong in the 18th century, '
      'until its independence under Daula Ba (c. 1825).',
      '自南卡·特拉奥雷建国（约1650年）起：平原之塞努福地区，五至七位无年代之法马，18世纪为孔格之附庸，至达乌拉·巴时独立（约1825年）止。',
      long_=('the early famas are undated and no datable turning point is known before the independence from Kong', '早期诸法马无年代，脱离孔格独立前无可定之转折')),
    P(1825, 1877, 'Independence and Bougoula', '独立与布古拉',
      'From the independence from Kong (c. 1825): the famas at Bougoula, wars with Bobo-Dioulasso and Kong, Bléni and Tieba sold as a slave, Molokunansa\'s coup '
      '(1862), until Tieba\'s accession (1877).',
      '自脱离孔格独立（约1825年）起：布古拉之诸法马，与博博迪乌拉索及孔格交战，布莱尼之战与蒂耶巴被卖为奴，莫洛库南萨政变（1862年），至蒂耶巴即位（1877年）止。'),
    P(1877, 1898, 'Sikasso: Tieba and Babemba', '锡卡索：蒂耶巴与巴本巴',
      'From Tieba\'s accession and the move to Sikasso (1877): the tata, the war with Samori and the siege of 1887–1888, the French alliance, Babemba\'s conquests, '
      'until the fall of Sikasso (1 May 1898).', '自蒂耶巴即位并迁都锡卡索（1877年）起：塔塔城墙，与萨摩里之战及1887—1888年之围，与法国结盟，巴本巴之征服，至锡卡索陷落'
      '（1898年5月1日）止。')], source=SRC[KEN])
PH[KON] = d.rephase(KON, [
    P(1710, 1745, 'Seku Watara\'s conquests', '塞库·瓦塔拉之征服',
      'From Seku Watara\'s seizure of Kong (c. 1710): the Watara war house, the routes north to the Black Volta, Sya (1737), Famagan\'s campaign against Djenné and '
      'Ségou (1739–1740), until Seku\'s death (c. 1745).',
      '自塞库·瓦塔拉取孔格（约1710年）起：瓦塔拉武士家族，北至黑沃尔特河之商路，西亚（1737年），法马甘攻杰内与塞古（1739—1740年），至塞库去世（约1745年）止。'),
    P(1745, 1800, 'The war houses and the Asante wars', '武士家族与阿散蒂战争',
      'From Seku\'s death (c. 1745): Samandougou deposed by Kombi, Gwiriko independent, the war with Asante and the fall of Begho, Kong a centre of trade and '
      'learning, until Mori Maghari\'s death (1800, frwiki).',
      '自塞库去世（约1745年）起：萨曼杜古为孔比所废，圭里科独立，与阿散蒂之战及贝戈陷落，孔格为商业与学术中心，至莫里·马加里去世（1800年，法文维基）止。'),
    P(1800, 1847, 'The famas after Mori Maghari', '莫里·马加里之后之诸法马',
      'From 1800: famas in short succession facing resistance from subject peoples, Kénédougou\'s independence (c. 1825), control of the Lobi gold trade (1840), '
      'until Karamokho Oule (1847).', '自1800年起：法马更迭频繁，属民抵抗日增，凯内杜古独立（约1825年），控制洛比黄金贸易（1840年），至卡拉莫霍·乌莱（1847年）止。'),
    P(1847, 1895, 'Karamokho Oule and the end', '卡拉莫霍·乌莱与终结',
      'From Karamokho Oule (1847): trade turned away towards Salaga, wars between Gwiriko and Kénédougou, Binger\'s visit and treaty (1888–1889), Monteil\'s column, '
      'until the fealty to Samori (1895).', '自卡拉莫霍·乌莱（1847年）起：商路转向萨拉加，圭里科与凯内杜古之战，班热之访问与条约（1888—1889年），蒙泰伊纵队，至向萨摩里效忠'
      '（1895年）止。')], source=SRC[KON])
PH[FJA] = d.rephase(FJA, [
    P(1725, 1751, 'The jihad and Karamokho Alfa', '圣战与卡拉莫科·阿尔法',
      'From the jihad of Alfa Ba and Ibrahima Sambegu (c. 1725): Talansan (1727), the almamyate at Fugumba and Timbo, the nine diwe, Karamokho Alfa\'s illness (1748), '
      'until his death (c. 1751).', '自阿尔法·巴与伊卜拉希马·桑贝古之圣战（约1725年）起：塔兰桑之战（1727年），富贡巴与廷博之阿尔马米制，九省，卡拉莫科·阿尔法患病（1748年），'
      '至其去世（约1751年）止。'),
    P(1751, 1791, 'Ibrahima Sori Mawdo', '伊卜拉希马·索里·毛多',
      'From Ibrahima Sori\'s accession (c. 1751): victories over the Solima and the Wassoulou, the slave revolt of 1785, the Torodbe revolution inspired in Futa Toro, '
      'until Sori\'s death (1791).', '自伊卜拉希马·索里即位（约1751年）起：胜索利马人与瓦苏卢人，1785年奴隶起义，启发富塔托罗托罗德革命，至索里去世（1791年）止。'),
    P(1791, 1845, 'The Alfaya and Soriya contest', '阿尔法亚与索里亚之争',
      'From Sori\'s death (1791): almamys of the two houses deposing each other, the British mission from Sierra Leone (1794), the Hubbu movement, until the agreement '
      'to alternate (1845).', '自索里去世（1791年）起：两家阿尔马米相互废立，塞拉利昂英国使团（1794年），胡布运动，至议定轮替（1845年）止。'),
    P(1845, 1896, 'The alternating almamys', '轮替之阿尔马米',
      'From the agreement of 1845: two-year terms of the Alfaya and Soriya, the Hubbu war, the conquest of Kaabu (1867), the alliance with Samori (1879), the French '
      'treaties, Bokar Biro, until Porédaka (1896).', '自1845年协议起：阿尔法亚与索里亚二年一任，胡布战争，征服卡布（1867年），与萨摩里结盟（1879年），法国诸条约，博卡尔·比罗，'
      '至波雷达卡之战（1896年）止。')], source=SRC[FJA])
PH[HAM] = d.rephase(HAM, [
    P(1818, 1845, 'Seku Amadu', '塞古·阿马杜',
      'From Noukouma (1818): Djenné, the capital Hamdullahi (1820), the Fulani chiefs overthrown, Timbuktu (1826/7), the code of the delta, the war with Kaarta '
      '(1843–1844), until Seku Amadu\'s death (1845).', '自努库马之战（1818年）起：杰内，都哈姆杜拉希（1820年），推翻富拉诸酋，廷巴克图（1826/7年），三角洲法典，与卡尔塔之战'
      '（1843—1844年），至塞古·阿马杜去世（1845年）止。'),
    P(1845, 1862, 'Amadu II and Amadu III', '阿马杜二世与阿马杜三世',
      'From Amadu II\'s election (1845): Timbuktu\'s self-rule, Amadu III elected over his uncles (1853), rivalry with al-Hajj Umar and aid to Ségou, until Umar took '
      'Hamdullahi (16 May 1862).', '自阿马杜二世当选（1845年）起：廷巴克图自治，阿马杜三世越其诸叔父当选（1853年），与哈只乌马尔为敌并援塞古，至乌马尔取哈姆杜拉希'
      '（1862年5月16日）止。')], source=SRC[HAM])
PH[TUK] = d.rephase(TUK, [
    P(1852, 1864, 'Al-Hajj Umar\'s jihad', '哈只乌马尔之圣战',
      'From the war on Tamba (September 1852): Bambuk, Kaarta and Nioro, Médine (1857), the treaty of 1860, Ségou (1861), Hamdullahi (1862), Ba Lobbo\'s rising, until '
      'Umar\'s death (February 1864).', '自对坦巴之战（1852年9月）起：班布克、卡尔塔与尼奥罗，梅迪纳（1857年），1860年条约，塞古（1861年），哈姆杜拉希（1862年），巴·洛博起事，'
      '至乌马尔去世（1864年2月）止。'),
    P(1864, 1893, 'Ahmadu Tall', '阿赫马杜·塔勒',
      'From Umar\'s death (1864): Ahmadu at Ségou, Tijani\'s Massina apart, the revolts of Mokhtar, Aguibou and Muntaga, the move to Nioro (1884), the French conquest of '
      'Ségou (1890), Nioro (1891), until Bandiagara (1893).', '自乌马尔去世（1864年）起：阿赫马杜都塞古，提贾尼之马西纳自立，穆赫塔尔、阿吉布与蒙塔加之叛，移驻尼奥罗（1884年），'
      '法国征服塞古（1890年）与尼奥罗（1891年），至班迪亚加拉（1893年）止。')], source=SRC[TUK])
PH[SAM] = d.rephase(SAM, [
    P(1878, 1888, 'Bissandugu and the first empire', '比桑杜古与第一帝国',
      'From Samori\'s proclamation as faama (1878): the Buré gold fields, Samaya (1882), the almami title (1884), Kenieba Koura (1886), the Wassoulou revolt, until the '
      'siege of Sikasso was abandoned (1888).', '自萨摩里称法马（1878年）起：布雷金矿，萨马亚之战（1882年），称阿尔马米（1884年），凯涅巴·库拉条约（1886年），瓦苏卢叛乱，至放弃'
      '锡卡索之围（1888年）止。'),
    P(1888, 1898, 'Retreat and the eastern empire', '退却与东方帝国',
      'From the end of the siege of Sikasso (1888): the treaty of Niako (1889), Archinard\'s capture of Kankan (1891), the move east (1892), Dabakala, Kong and Bouna, '
      'until Samori\'s capture (1898).', '自锡卡索之围结束（1888年）起：尼亚科条约（1889年），阿希纳尔取康康（1891年），东迁（1892年），达巴卡拉、孔格与布纳，至萨摩里被俘（1898年）止。')],
    source=SRC[SAM])
PH[KOY] = d.rephase(KOY, [
    P(1505, 1680, 'The early kings', '早期诸王',
      'From the founding by tradition (c. 1505): the Temne in the Portuguese trade of the estuary, the Mane wars, the kings of Stewart\'s list, until Naimbanna I '
      '(1680).', '自依传说建国（约1505年）起：参与河口葡萄牙贸易之滕姆尼人，马内战争，斯图尔特王表所载诸王，至奈姆班纳一世（1680年）止。',
      long_=('the early kings are known only from one list and no datable turning point is known before Naimbanna I', '早期诸王仅见于一表，奈姆班纳一世前无可定之转折')),
    P(1680, 1788, 'The Naimbannas and the Atlantic trade', '奈姆班纳诸王与大西洋贸易',
      'From Naimbanna I (1680): the sub-kingdoms under the gbanas, the slave trade on the estuary, Ko-Fransa, Nembanga\'s regency (1775), until the treaty with the '
      'colony (1788).', '自奈姆班纳一世（1680年）起：格巴纳治理之诸属国，河口奴隶贸易，科-弗兰萨，内姆巴纳摄政（1775年），至与殖民地订约（1788年）止。'),
    P(1788, 1807, 'Freetown and the war with the colony', '弗里敦与对殖民地之战',
      'From the treaty of 1788: the Sierra Leone Company, the palavers over land, the attacks on Freetown (1801–1802) and the war with the colony and the Susu, until '
      'the peace of 1807.', '自1788年条约起：塞拉利昂公司，围绕土地之交涉，攻弗里敦（1801—1802年）及与殖民地和苏苏人之战，至1807年和约止。'),
    P(1807, 1872, 'The Alikalis of Port Loko', '洛科港之阿利卡利',
      'From the peace of 1807: Port Loko lost to the Susu and regained (1815), the Alikali kings, the defeat of the Loko (1841), the missionaries expelled from Magbele '
      '(1860), until Bai Kanta\'s death (1872).', '自1807年和约起：洛科港失于苏苏人而复得（1815年），阿利卡利诸王，败洛科人（1841年），自马格贝莱逐传教士（1860年），至拜·坎塔去世'
      '（1872年）止。'),
    P(1872, 1896, 'The regency and Bai Kompa', '摄政与拜·孔帕',
      'From Bai Kanta\'s death (1872): the throne vacant under the regent Alimani Lahai Bundu, Bai Kompa crowned (1890), Bai Bureh in Kasseh, until the protectorate '
      '(31 August 1896).', '自拜·坎塔去世（1872年）起：王位空缺，由阿利马尼·拉海·本杜摄政，拜·孔帕加冕（1890年），卡塞之拜·布雷，至保护国（1896年8月31日）止。')], source=SRC[KOY])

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
WW, WWZ = 'WorldStatesmen', 'WorldStatesmen'
EW, EWZ = 'enwiki', '英文维基'

# --- Kaarta: 9 legacy rows (enwiki "Kaarta"); WorldStatesmen (from 1690, a compressed chronology for the 18th century) fills 1781–1854: 5 added
FA = 'title.faama'
for rid, s, e, sp, ep, cert, nen, nzh in [
        ('R015861', 1635, 1650, CI, CI, DI, f'{EW}: founded Sounsan near Mourdiah around 1635 by legend, father of Massa; not in {WW}', f'{EWZ}：依传说约1635年于穆尔迪亚附近建松桑，马萨之父；{WWZ}未载'),
        ('R015862', 1650, 1710, CI, CI, PR, f'{EW} r. 1650–1710 (infobox and text); frwiki the same; not in {WW}, which begins with Sekolo "Bemfa" 1690–1700', f'{EWZ}作1650—1710年在位（信息框与正文）；法文维基同；{WWZ}未载，其表始于塞科洛“本法”1690—1700年'),
        ('R015863', 1710, 1745, CI, CI, DI, f'{EW} r. 1710–1745; {WW} "Sekolo Bemfa" 1690–1700 (another chronology)', f'{EWZ}作1710—1745年在位；{WWZ}作“塞科洛·本法”1690—1700年（另一纪年）'),
        ('R015864', 1745, 1754, CI, EX, DI, f'{EW} r. 1745–1754, captured by Biton Coulibaly and died in captivity; {WW} 1700–1709', f'{EWZ}作1745—1754年在位，为比顿·库利巴利所俘，死于囚中；{WWZ}作1700—1709年'),
        ('R015865', 1754, 1758, EX, CI, DI, f'{EW} 1754–1758 (infobox), re-founder of the kingdom; {WW} "Sebe" 1709–1760', f'{EWZ}作1754—1758年（信息框），王国之重建者；{WWZ}作“塞贝”1709—1760年'),
        ('R015866', 1758, 1761, CI, CI, DI, f'{EW} 1758–1761, Sey Bamana\'s brother; {WW} "Denibabo" 1760–1780', f'{EWZ}作1758—1761年，塞伊·巴马纳之弟；{WWZ}作“德尼巴博”1760—1780年'),
        ('R015867', 1761, 1781, CI, CI, DI, f'{EW} r. 1761–1781, capital at Diangounté, vassalised Diarra and Khasso (1777); {WW} "Sirabo" 1780–1799', f'{EWZ}作1761—1781年在位，都贾贡泰，以迪亚拉与哈索为藩属（1777年）；{WWZ}作“西拉博”1780—1799年'),
        ('R015868', 1815, 1832, CI, CI, PR, f'{WW} "Bodyan Moriba" 1815–1832; {EW} r. 1818–1832, peace with Ségou and the capital moved from Yélimané to Nioro', f'{WWZ}作“博迪扬·莫里巴”1815—1832年；{EWZ}作1818—1832年在位，与塞古言和，自耶利马内迁都尼奥罗'),
        ('R015869', 1843, 1854, CI, EX, PR, f'{WW} "Mamadi Kandyan" 1843–1854 (d. 1854); {EW}: put to death with his family by al-Hajj Umar at Nioro (1854)', f'{WWZ}作“马马迪·坎迪扬”1843—1854年（卒于1854年）；{EWZ}：于尼奥罗为哈只乌马尔与其家族一同处死（1854年）')]:
    chk(KAR, rid, s, e, cert, nen, nzh, FA, sp=sp, ep=ep)
for en, zh, s, e, cert, nen, nzh, extra in [
        ('Desse Koro', '德塞·科罗', 1781, 1799, DI, f'{EW}: succeeded Sira Bo, defeated by Mansong Diarra in 1794 (Guemou taken, frwiki); end unknown, entered to {WW}\'s next fama; not in {WW}',
         f'{EWZ}：继西拉·博，1794年为曼松·迪亚拉所败（格穆失守，法文维基）；终年不详，录至{WWZ}所载下一法马；{WWZ}未载', {}),
        ('Musakura', '穆萨库拉', 1799, 1808, PR, f'{WW} "Musakura Fulafo" 1799–1808; frwiki "Moussa Kourabo (Moussokoro Bô)", who subdued Khasso in 1803', f'{WWZ}作“穆萨库拉·富拉福”1799—1808年；法文维基作“穆萨·库拉博（穆索科罗·博）”，1803年降服哈索',
         dict(alt_name_en='Moussa Kourabo', alt_name_zh='穆萨·库拉博')),
        ('Ntinkoro', '恩廷科罗', 1808, 1811, PR, f'{WW} 1808–1811; not named in {EW}', f'{WWZ}作1808—1811年；{EWZ}未载其名', {}),
        ('Sakhaba', '萨卡巴', 1811, 1815, PR, f'{WW} 1811–1815; not named in {EW}', f'{WWZ}作1811—1815年；{EWZ}未载其名', {}),
        ('Nyaralen Garan', '尼亚拉伦·加兰', 1832, 1843, PR, f'{WW} 1832–1843; not named in {EW}, which has Bodian Moriba to 1832', f'{WWZ}作1832—1843年；{EWZ}未载其名，其表博迪安·莫里巴至1832年', {})]:
    add(KAR, en, zh, s, e, cert, nen, nzh, FA, **extra)

# --- Ségou: 16 legacy rows = enwiki § List of Faamas; WorldStatesmen has another chronology for the 18th century (in each note)
for rid, s, e, sp, ep, cert, nen, nzh in [
        ('R016231', 1712, 1755, CI, EX, PR, f'; {WW} "Mamari", biton 1710–1711, then De-Koro as fama from 1712', f'；{WWZ}作“马马里”，1710—1711年为比顿，1712年起法马为德-科罗'),
        ('R016232', 1755, 1757, EX, EX, PR, f', assassinated by the tondjon; {WW} "De-Koro" 1712–1736', f'，为通琼所杀；{WWZ}作“德-科罗”1712—1736年'),
        ('R016233', 1757, 1757, EX, EX, PR, f', a Muslim deposed by the tondjon; not in {WW}', f'，穆斯林，为通琼所废；{WWZ}未载'),
        ('R016234', 1757, 1760, EX, EX, DI, f'; {WW} "Tonmassa Dembele" 1736–1740', f'；{WWZ}作“通马萨·登贝莱”1736—1740年'),
        ('R016235', 1760, 1763, EX, EX, DI, f'; {WW} "Kanouba-Nyouma Bari" 1740–1744', f'；{WWZ}作“卡努巴-纽马·巴里”1740—1744年'),
        ('R016236', 1763, 1766, EX, EX, DI, f', ruled from Gassin; {WW} "Kafadyougou" 1744–1748, then anarchy 1748–1750', f'，据加辛；{WWZ}作“卡法久古”1744—1748年，其后1748—1750年无政府'),
        ('R016237', 1766, 1787, EX, EX, DI, f'; infobox 1766–1790; {WW} 1750–1787 (d. 1795)', f'；信息框作1766—1790年；{WWZ}作1750—1787年（卒于1795年）'),
        ('R016238', 1788, 1808, EX, EX, PR, f'; infobox 1790–1808; {WW} "Manson Makoto" 1787–1808, in Segu Sikoro only to 1792', f'；信息框作1790—1808年；{WWZ}作“曼松·马科托”1787—1808年，至1792年仅据塞古锡科罗'),
        ('R016239', 1808, 1827, EX, EX, C, f'; {WW} "Da Tonkomo" the same', f'；{WWZ}作“达·通科莫”，同'),
        ('R016240', 1827, 1839, EX, EX, C, f'; {WW} "Tyefolo" the same', f'；{WWZ}作“蒂耶福洛”，同'),
        ('R016241', 1839, 1841, EX, EX, PR, f'; {WW} "Nyenemba I" 1839, then the throne vacant 1839–1843', f'；{WWZ}作“尼耶内巴一世”1839年，其后1839—1843年王位空缺'),
        ('R016242', 1841, 1849, EX, EX, PR, f'; {WW} "Ben Keryengole" 1843–1849', f'；{WWZ}作“本·凯林戈莱”1843—1849年'),
        ('R016243', 1849, 1851, EX, EX, C, f'; {WW} "Kuma Naluma" the same', f'；{WWZ}作“库马·纳卢马”，同'),
        ('R016244', 1851, 1854, EX, EX, C, f'; {WW} "Masala Demba" the same', f'；{WWZ}作“马萨拉·登巴”，同'),
        ('R016245', 1854, 1859, EX, EX, PR, f', friendly with al-Hajj Umar, deposed and executed; {WW} "Turukoro Mari" 1854–1856', f'，与哈只乌马尔友好，被废并处死；{WWZ}作“图鲁科罗·马里”1854—1856年'),
        ('R016246', 1859, 1861, EX, EX, PR, f', driven out of Ségou by Umar (10 March 1861); {WW} "Bina Ali" 1856 – 10 March 1861', f'，为乌马尔逐出塞古（1861年3月10日）；{WWZ}作“比纳·阿里”1856年—1861年3月10日')]:
    chk(SEG, rid, s, e, cert, f'{EW} {s}–{e}{nen}', f'{EWZ}作{s}—{e}年{nzh}', FA, sp=sp, ep=ep)

# --- Kénédougou: 3 legacy rows; WorldStatesmen's list (with the 1862 coup in frwiki) replaces enwiki's single Daoula 1840–1877; 9 added
chk(KEN, 'R015985', 1845, 1860, DI, f'{WW} "Daula Ba" 1845–1860 (a second Daula Ba, c. 1750, earlier in the list); {EW} "Daoula Traoré" r. 1840–1877, under whom Kénédougou became independent c. 1825; frwiki: succeeded by his brother, who reigned to 1862',
    f'{WWZ}作“达乌拉·巴”1845—1860年（表中另有约1750年之达乌拉·巴）；{EWZ}作“达乌拉·特拉奥雷”1840—1877年在位，约1825年在其治下独立；法文维基：其弟继之，在位至1862年', FA, sp=EX, ep=EX)
chk(KEN, 'R015986', 1877, 1893, C, f'{WW} "Tyeba" 1877 – 28 January 1893; {EW} 1876/1877 – January 1893 (poisoned near Bama); frwiki from 1866', f'{WWZ}作“蒂耶巴”1877年—1893年1月28日；{EWZ}作1876/1877年—1893年1月（于巴马附近中毒身亡）；法文维基作1866年起', FA, sp=EX, ep=EX)
chk(KEN, 'R015987', 1893, 1898, C, f'{WW} 28 January 1893 – 1 May 1898; {EW} the same: had his guards kill him as Sikasso fell', f'{WWZ}作1893年1月28日—1898年5月1日；{EWZ}同：锡卡索陷落时令卫士杀己', FA, sp=EX, ep=EX)
for en, zh, s, e, sp, ep, cert, nen, nzh in [
        ('Nanka Traoré', '南卡·特拉奥雷', 1650, 1650, CI, FL, DI, f'{EW}: the first fama, founder of the Traoré dynasty; frwiki "Nianka Diabakane Traoré" from 1600; {WW} founder before 1650; end of reign unknown',
         f'{EWZ}：首位法马，特拉奥雷王朝之祖；法文维基作“尼扬卡·贾巴卡内·特拉奥雷”1600年起；{WWZ}作1650年以前之建国者；在位终年不详'),
        ('Daula Ba', '达乌拉·巴', 1750, 1750, CI, FL, DI, f'{WW} "Daula Ba Traore" c. 1750, preceded by unknown famas; {EW} counts five to seven famas before Daula Ba', f'{WWZ}作“达乌拉·巴·特拉奥雷”约1750年，此前诸法马不详；{EWZ}称达乌拉·巴之前有五至七位法马'),
        ('Tapri', '塔普里', 1800, 1800, CI, FL, PR, f'{WW} c. 1800', f'{WWZ}作约1800年'),
        ('Musa Toroma', '穆萨·托罗马', 1820, 1820, CI, FL, PR, f'{WW} c. 1820', f'{WWZ}作约1820年'),
        ('Famorhoba', '法莫尔霍巴', 1825, 1835, CI, EX, PR, f'{WW} 1825–1835; the independence from Kong c. 1825 ({EW}, under "Daoula Ba")', f'{WWZ}作1825—1835年；约1825年脱离孔格独立（{EWZ}，称在“达乌拉·巴”治下）'),
        ('Nyanamagha', '尼亚纳马加', 1835, 1845, EX, EX, PR, f'{WW} 1835–1845', f'{WWZ}作1835—1845年'),
        ('Tyemonkonko', '蒂耶蒙孔科', 1845, 1845, EX, EX, PR, f'{WW} 1845', f'{WWZ}作1845年'),
        ('Dauda', '达乌达', 1860, 1862, EX, EX, PR, f'{WW} 1860–1862; frwiki: Daoula\'s brother, reigned to 1862 and was deposed by N\'Golo Kounanfan Traoré', f'{WWZ}作1860—1862年；法文维基：达乌拉之弟，在位至1862年，为恩戈洛·库南凡·特拉奥雷所废'),
        ('Molokunansa', '莫洛库南萨', 1862, 1877, EX, EX, PR, f'{WW} 1862–1877; frwiki "N\'Golo Kounanfan Traoré", who deposed Daoula\'s brother in 1862 (to 1866 in frwiki)', f'{WWZ}作1862—1877年；法文维基作“恩戈洛·库南凡·特拉奥雷”，1862年废达乌拉之弟（法文维基至1866年）')]:
    add(KEN, en, zh, s, e, cert, nen, nzh, FA, sp=sp, ep=ep, **({'alt_name_en': 'N\'Golo Kounanfan Traoré', 'alt_name_zh': '恩戈洛·库南凡·特拉奥雷'} if en == 'Molokunansa' else {}))

# --- Kong: 2 legacy rows; WorldStatesmen's famas (from 1690) entered to 1895 (D1 a), the first reigns aligned on enwiki and frwiki; 19 added
chk(KON, 'R016229', 1710, 1745, DI, f'{EW}: took Kong about 1710, died around 1745; frwiki d. 1745; {WW} "Sekou Ouatara" 1690–1750', f'{EWZ}：约1710年取孔格，约1745年卒；法文维基卒于1745年；{WWZ}作“塞库·瓦塔拉”1690—1750年', FA)
chk(KON, 'R016230', 1756, 1762, DI, f'{WW} "Mori Ouatara" 1756–1762; frwiki "Mori Maghari", crowned after Koumbi, died 1800 (the legacy row "Maghari, 1800")', f'{WWZ}作“莫里·瓦塔拉”1756—1762年；法文维基作“莫里·马加里”，继孔比加冕，卒于1800年（旧行“马加里，1800年”）', FA,
    sp=EX, ep=EX, name_en='Mori Ouattara', name_zh='莫里·瓦塔拉', alt_name_en='Mori Maghari', alt_name_zh='莫里·马加里')
for en, zh, s, e, sp, ep, cert, nen, nzh in [
        ('Samandougou Ouattara', '萨曼杜古·瓦塔拉', 1745, 1748, CI, CI, DI, f'frwiki: Seku\'s son, succeeded 1745 and deposed by his brother Koumbi three years later; {WW} 1750 (4 months)', f'法文维基：塞库之子，1745年继位，三年后为其弟孔比所废；{WWZ}作1750年（四个月）'),
        ('Kombi Ouattara', '孔比·瓦塔拉', 1748, 1756, CI, EX, DI, f'frwiki: deposed Samandougou; academies and mosques founded under him; {WW} 1750–1756', f'法文维基：废萨曼杜古；其时建学院与清真寺；{WWZ}作1750—1756年'),
        ('Souma Finng', '苏马·芬', 1762, 1768, EX, EX, PR, f'{WW} 1762–1768', f'{WWZ}作1762—1768年'),
        ('Anzoumana Finnba', '安祖马纳·芬巴', 1768, 1774, EX, EX, PR, f'{WW} 1768–1774', f'{WWZ}作1768—1774年'),
        ('Asourouba', '阿苏鲁巴', 1774, '', EX, UN, PR, f'{WW} 1774 – 17..', f'{WWZ}作1774—17..年'),
        ('Ba Daba', '巴·达巴', '', 1790, UN, CI, PR, f'{WW} 17.. – 17.. (between Asourouba and Sori Farama); the end entered as "by c. 1790", the start of Sori Farama\'s reign being unknown', f'{WWZ}作17..—17..年（在阿苏鲁巴与索里·法拉马之间）；终年作“约1790年前”录入，因索里·法拉马即位年不详'),
        ('Sori Farama', '索里·法拉马', '', 1790, UN, CI, PR, f'{WW} 17.. – c. 1790', f'{WWZ}作17..—约1790年'),
        ('Bagui', '巴吉', 1790, 1793, CI, EX, PR, f'{WW} c. 1790 – 1793 (also Gouroungo-Dougoutougui)', f'{WWZ}作约1790—1793年（亦作古伦戈-杜古图吉）'),
        ('Bakari Sotigui', '巴卡里·索蒂吉', 1793, 1813, CI, CI, PR, f'{WW} c. 1793 – c. 1813', f'{WWZ}作约1793—约1813年'),
        ('Mori Sire', '莫里·西雷', 1813, 1821, CI, CI, PR, f'{WW} c. 1813 – c. 1821', f'{WWZ}作约1813—约1821年'),
        ('Lena', '莱纳', 1821, 1825, CI, CI, PR, f'{WW} c. 1821 – c. 1825', f'{WWZ}作约1821—约1825年'),
        ('Kese Fima', '凯塞·菲马', 1825, 1833, CI, CI, PR, f'{WW} c. 1825 – c. 1833', f'{WWZ}作约1825—约1833年'),
        ('Daba', '达巴', 1833, 1837, CI, CI, PR, f'{WW} c. 1833 – c. 1837', f'{WWZ}作约1833—约1837年'),
        ('Ba Dougoutigui', '巴·杜古蒂吉', 1837, 1844, CI, CI, PR, f'{WW} c. 1837 – c. 1844', f'{WWZ}作约1837—约1844年'),
        ('Sanisieba', '萨尼谢巴', 1844, 1846, CI, CI, PR, f'{WW} c. 1844 – c. 1846', f'{WWZ}作约1844—约1846年'),
        ('Ousse', '乌塞', 1846, 1846, CI, CI, PR, f'{WW} c. 1846', f'{WWZ}作约1846年'),
        ('Soukoulou Mori', '苏库卢·莫里', 1840, 1847, DE, EX, PR, f'{WW} 184. – 1847', f'{WWZ}作184.—1847年'),
        ('Karamokho Oule', '卡拉莫霍·乌莱', 1847, 1891, EX, EX, DI, f'{WW} "Karamokho Oule" 1847–1891; frwiki: the sovereign who signed Binger\'s treaty (10 January 1889); {EW}: dominated Kong in the second half of the century "who nevertheless did not serve officially as king"',
         f'{WWZ}作“卡拉莫霍·乌莱”1847—1891年；法文维基：签班热条约之君主（1889年1月10日）；{EWZ}：19世纪后半主导孔格，然“未正式为王”'),
        ('Kombi Ouattara', '孔比·瓦塔拉', 1891, 1895, EX, EX, PR, f'{WW} 1891–1895, the last fama before Samori (D1 a); the French restored Pinntie Ba in 1898 (recorded)', f'{WWZ}作1891—1895年，萨摩里之前末代法马（D1 a）；法国于1898年复立平蒂·巴（已记录）')]:
    add(KON, en, zh, s, e, cert, nen, nzh, FA, sp=sp, ep=ep)

# --- Futa Jallon: 44 legacy rows = WorldStatesmen; the first two reigns re-dated on enwiki ("Karamokho Alfa", "Imamate of Futa Jallon"); acting and opposition rows marked
FJ_OVR = {
    'R016317': (1727, 1751, CI, CI, DI, f'{EW} "Karamokho Alfa": installed after Talansan (1727), mentally ill from 1748, died c. 1751; infobox "Alfa Ibrahim 1725–1777"; {WW} c. 1727 – c. 1766',
                f'{EWZ}《卡拉莫科·阿尔法》：塔兰桑之战（1727年）后就任，1748年起患精神疾病，约1751年卒；信息框作“阿尔法·易卜拉欣1725—1777年”；{WWZ}作约1727—约1766年', {}),
    'R016318': (1751, 1791, CI, EX, DI, f'{EW} "Imamate of Futa Jallon": succeeded Karamokho Alfa in 1751, died 1791 ("Ibrahima Sori": c. 1751 – c. 1784); {WW} c. 1766 – c. 1791 with an interruption by Saalihu',
                f'{EWZ}《富塔贾隆伊玛目国》：1751年继卡拉莫科·阿尔法，1791年卒（《伊卜拉希马·索里》作约1751—约1784年）；{WWZ}作约1766—约1791年，其间为萨利胡所中断', {}),
    'R016319': (1791, 1791, CI, CI, DI, f'{WW} "Saalihu mo Karamoko Alfa (1st time)", 17.. – 17.., between Ibrahima Sori\'s two reigns; Karamokho Alfa\'s son, too young in 1751 ({EW})',
                f'{WWZ}作“萨利胡·莫·卡拉莫科·阿尔法（第一次）”，17..—17..年，在伊卜拉希马·索里两次在位之间；卡拉莫科·阿尔法之子，1751年尚幼（{EWZ}）', {}),
    'R016321': (1797, 1799, CI, CI, PR, f'{WW} c. 1797 – c. 1799, acting (2nd time)', f'{WWZ}作约1797—约1799年，代理（第二次）', {'acting': T}),
    'R016326': (1822, 1822, CI, CI, PR, f'{WW} c. 1822, "in opposition" during Abdul Qaadiri\'s second reign', f'{WWZ}作约1822年，阿卜杜勒·卡迪里第二次在位期间之“反对派”', {'role': 'rival_claimant'}),
    'R016328': (1827, 1828, CI, CI, PR, f'{WW} c. 1827 – c. 1828, acting', f'{WWZ}作约1827—约1828年，代理', {'acting': T}),
    'R016337': (1850, 1851, EX, EX, C, f'{WW} 1850 – 6 June 1851 (2nd time), then an unnamed acting almamy to 1852', f'{WWZ}作1850年—1851年6月6日（第二次），其后至1852年由未具名者代理', {}),
    'R016359': (1892, 1894, EX, EX, C, f'{WW} 1892 – June 1894 (6th time)', f'{WWZ}作1892年—1894年6月（第六次）', {}),
    'R016358': (1890, 1892, EX, EX, C, f'{WW} 1890–1892 (1st time); {EW} "Bokar Biro": took power in 1890 after the death of Ibrahima Sori Dongolfella, murdering his brother', f'{WWZ}作1890—1892年（第一次）；{EWZ}《博卡尔·比罗》：1890年伊卜拉希马·索里·栋戈尔费拉死后夺权，杀其兄', {}),
    'R016360': (1894, 1896, EX, EX, C, f'{WW} June 1894 – 14 November 1896 (2nd time); {EW}: defeated at Bantignel (13 December 1895), restored with French help, killed at Porédaka (14 November 1896)',
                f'{WWZ}作1894年6月—1896年11月14日（第二次）；{EWZ}：于班蒂涅尔战败（1895年12月13日），借法国之助复位，于波雷达卡被杀（1896年11月14日）', {})}
for r_ in sorted([x for x in d.t['rulers'] if x['polity_id'] == FJA], key=lambda x: x['ruler_id']):
    rid = r_['ruler_id']
    if rid in FJ_OVR:
        s, e, sp, ep, cert, nen, nzh, ex = FJ_OVR[rid]
        chk(FJA, rid, s, e, cert, nen, nzh, 'title.almami', sp=sp, ep=ep, **ex)
    else:
        s, e = int(r_['start']), int(r_['end'])
        p_ = CI if s < 1840 else EX
        chk(FJA, rid, s, e, PR if s < 1840 else C, f'{WW} {"c. " if s < 1840 else ""}{s} – {"c. " if e < 1840 else ""}{e}', f'{WWZ}作{"约" if s < 1840 else ""}{s}—{"约" if e < 1840 else ""}{e}年',
            'title.almami', sp=p_, ep=CI if e < 1840 else EX)

# --- Hamdullahi: 3 legacy rows (enwiki infobox), checked against WorldStatesmen (Dina)
for rid, s, e, sp, ep, cert, nen, nzh in [
        ('R017223', 1818, 1845, EX, EX, C, f'{WW} "Shaykhu Ahmadu ibn Muhammadu Lobbo" 1818 – 19 March 1845 (b. 1773); {EW} 1818–1845 (the text: died 1844)', f'{WWZ}作“谢胡·艾哈迈杜·伊本·穆罕默杜·洛博”1818年—1845年3月19日（生于1773年）；{EWZ}作1818—1845年（正文：卒于1844年）'),
        ('R017224', 1845, 1853, EX, EX, PR, f'{WW} "Ahmadu Shaykhu" 19 March 1845 – 27 February 1853; {EW} infobox 1845–1852, text died 1852', f'{WWZ}作“艾哈迈杜·谢胡”1845年3月19日—1853年2月27日；{EWZ}信息框作1845—1852年，正文作卒于1852年'),
        ('R017225', 1853, 1862, EX, EX, C, f'{WW} "Ahmadu ibn Ahmadu" February 1853 – 16 May 1862 (b. 1830); {EW}: elected 1853 over his uncles, captured and put to death after Cayawal', f'{WWZ}作“艾哈迈杜·伊本·艾哈迈杜”1853年2月—1862年5月16日（生于1830年）；{EWZ}：1853年越其诸叔父当选，卡亚瓦尔之战后被俘处死')]:
    chk(HAM, rid, s, e, cert, nen, nzh, 'title.almami', sp=sp, ep=ep)

# --- Tukulor: 2 legacy rows (enwiki infobox), checked against WorldStatesmen (the Tijaniyya Jihad state)
chk(TUK, 'R018545', 1852, 1864, C, f'{EW} 1852–1864 (war on Tamba September 1852; killed after fleeing Hamdullahi, February 1864); {WW} 10 March 1861 – 12 February 1864 (from Ségou)', f'{EWZ}作1852—1864年（1852年9月攻坦巴；1864年2月逃离哈姆杜拉希后被杀）；{WWZ}作1861年3月10日—1864年2月12日（自塞古起算）', 'title.caliph', sp=EX, ep=EX)
chk(TUK, 'R018546', 1864, 1893, C, f'{EW} 1864–1893; {WW} in Ségou 1864–1888, styled Amir al-Mu\'minin from 1869, and in Massina 1891 – 29 April 1893 (Tijani Tall\'s line at Bandiagara recorded apart, D2 a)', f'{EWZ}作1864—1893年；{WWZ}作1864—1888年在塞古，1869年起称信士的长官，1891年—1893年4月29日在马西纳（班迪亚加拉之提贾尼·塔勒一系另行记录，D2 a）', 'title.caliph', sp=EX, ep=EX)

# --- Samorian State: 2 legacy rows for one man under two titles; the faama row closed at 1884 (no gap)
chk(SAM, 'R019162', 1878, 1884, C, f'{EW}: declared himself faama by 1878, took the title almamy in 1884; {WW} fama 1870–1884 (from the warband years, before the state)', f'{EWZ}：1878年前已自称法马，1884年称阿尔马米；{WWZ}作法马1870—1884年（自武装时期起算，早于国家）', FA, sp=EX, ep=EX)
chk(SAM, 'R019163', 1884, 1898, C, f'{EW} almamy 1884 – 29 September 1898 (captured); {WW} "Almaami = Amir al-Mu\'minin" 1884 – 29 September 1898', f'{EWZ}作阿尔马米1884年—1898年9月29日（被俘）；{WWZ}作“阿尔马米＝信士的长官”1884年—1898年9月29日', 'title.almami', sp=EX, ep=EX)

# --- Koya: 18 legacy rows = enwiki (Stewart 2006); WorldStatesmen from 1680; Naimbanna II re-dated to his regency (1775–1793)
NWS = (f'; not in {WW}, which begins with Naimbanna I (1680)', f'；{WWZ}未载，其表始于奈姆班纳一世（1680年）')
for rid, s, e, sp, ep, cert, nen, nzh, title, extra in [
        ('R014933', 1505, 1550, CI, CI, DI, f'{EW} c. 1505 – c. 1550 (Stewart)' + NWS[0], f'{EWZ}作约1505—约1550年（斯图尔特）' + NWS[1], 'title.bai', {}),
        ('R014934', 1550, 1560, CI, CI, DI, f'{EW} c. 1550 – c. 1560 (Stewart)' + NWS[0], f'{EWZ}作约1550—约1560年（斯图尔特）' + NWS[1], 'title.bai', {}),
        ('R014935', 1560, 1605, CI, EX, DI, f'{EW} c. 1560 – 1605 (Stewart)' + NWS[0], f'{EWZ}作约1560—1605年（斯图尔特）' + NWS[1], 'title.bai', {}),
        ('R014936', 1605, 1610, EX, EX, DI, f'{EW} 1605–1610, "Sangrafare (or Pedro)" (Stewart)' + NWS[0], f'{EWZ}作1605—1610年，“桑格拉法雷（或佩德罗）”（斯图尔特）' + NWS[1], 'title.bai', dict(alt_name_en='Pedro', alt_name_zh='佩德罗')),
        ('R014937', 1610, 1630, EX, EX, DI, f'{EW} 1610–1630 (Stewart)' + NWS[0], f'{EWZ}作1610—1630年（斯图尔特）' + NWS[1], 'title.bai', {}),
        ('R014938', 1630, 1664, EX, EX, DI, f'{EW} 1630–1664 (Stewart)' + NWS[0], f'{EWZ}作1630—1664年（斯图尔特）' + NWS[1], 'title.bai', {}),
        ('R014939', 1664, 1680, EX, EX, DI, f'{EW} 1664–1680 (Stewart)' + NWS[0], f'{EWZ}作1664—1680年（斯图尔特）' + NWS[1], 'title.bai', {}),
        ('R014940', 1680, 1720, EX, EX, PR, f'{EW} and {WW} 1680–1720 ("in Port Lokko", {WW})', f'{EWZ}与{WWZ}作1680—1720年（“在洛科港”，{WWZ}）', 'title.bai', {}),
        ('R014941', 1775, 1793, EX, EX, DI, f'Regent of Koya 1775 – 11 November 1793 (Sierra Leone Web, "Nemgbana"; {EW} text "Nembanga\'s reign (1775–1793)", signed the treaty of 1788); {EW} list and {WW} 1720 – 11 November 1793 (1720 his birth year, {EW} "Naimbanna II")',
         f'1775年—1793年11月11日为科亚摄政（塞拉利昂网《内姆巴纳》；{EWZ}正文“内姆巴纳在位（1775—1793年）”，签1788年条约）；{EWZ}王表与{WWZ}作1720年—1793年11月11日（1720年为其生年，{EWZ}《奈姆班纳二世》）', 'title.bai', dict(alt_name_en='Nembanga', alt_name_zh='内姆巴纳')),
        ('R014942', 1793, 1807, EX, EX, PR, f'{EW} and {WW} 1793–1807 ("Farama", {WW})', f'{EWZ}与{WWZ}作1793—1807年（{WWZ}作“法拉马”）', 'title.bai', {}),
        ('R014943', 1807, 1817, EX, EX, PR, f'{EW} and {WW} 1807–1817', f'{EWZ}与{WWZ}作1807—1817年', 'title.bai', {}),
        ('R014944', 1817, 1825, EX, EX, PR, f'{EW} and {WW} 1817–1825 ("Moriba Kindo Bangura, Alikali", d. 1825, {WW})', f'{EWZ}与{WWZ}作1817—1825年（{WWZ}作“莫里巴·金多·邦古拉，阿利卡利”，卒于1825年）', 'title.bai', dict(alt_name_en='Moriba Kindo Bangura', alt_name_zh='莫里巴·金多·邦古拉')),
        ('R014945', 1825, 1826, EX, EX, PR, f'{EW} and {WW} 1825–1826 ("or Jack Coby"; Alikali, {WW})', f'{EWZ}与{WWZ}作1825—1826年（“或杰克·科比”；{WWZ}作阿利卡利）', 'title.bai', dict(alt_name_en='Jack Coby', alt_name_zh='杰克·科比')),
        ('R014946', 1826, 1840, EX, EX, PR, f'{EW} and {WW} 1826–1840 ("Fatima Brima Kama, Alikali", queen, {WW})', f'{EWZ}与{WWZ}作1826—1840年（{WWZ}作“法蒂玛·布里马·卡马，阿利卡利”，女王）', 'title.bai', dict(alt_name_en='Fatima Brima Kama', alt_name_zh='法蒂玛·布里马·卡马')),
        ('R014947', 1840, 1859, EX, EX, PR, f'{EW} and {WW} 1840–1859', f'{EWZ}与{WWZ}作1840—1859年', 'title.bai', {}),
        ('R014948', 1859, 1872, EX, EX, PR, f'{EW} and {WW} 1859–1872 ("or Alexander"; "Conteh", {WW})', f'{EWZ}与{WWZ}作1859—1872年（“或亚历山大”；{WWZ}作“孔特”）', 'title.bai', dict(alt_name_en='Alexander', alt_name_zh='亚历山大')),
        ('R014949', 1872, 1890, EX, EX, PR, f'{EW} regent 1872–1890; {WW}: the throne vacant 1872–1890, regent from 1872', f'{EWZ}作摄政1872—1890年；{WWZ}：1872—1890年王位空缺，1872年起摄政', 'title.regent_shezheng', {}),
        ('R014950', 1890, 1896, EX, EX, PR, f'{EW} and {WW} 1890–1898 ("or William Rowe"; "Bakari Bombolai", {WW}); entered to the protectorate (31 August 1896), his later reign in this note; Bai Bureh of Kasseh (1887–1898) not entered (a sub-ruler)',
         f'{EWZ}与{WWZ}作1890—1898年（“或威廉·罗”；{WWZ}作“巴卡里·邦博莱”）；录至保护国（1896年8月31日），其后之在位见此注；卡塞之拜·布雷（1887—1898年）未录入（属国君主）', 'title.bai', dict(alt_name_en='William Rowe', alt_name_zh='威廉·罗'))]:
    chk(KOY, rid, s, e, cert, nen, nzh, title, sp=sp, ep=ep, **extra)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
# Kaarta
A(KAR, 'government_type', 'gov.mon', '', 1635, 1854, 'A faama of the Massassi clan, which kept the tondjon loyal; succession rarely disputed (enwiki)', '马萨西氏之法马，掌控通琼之忠诚；继承少有争议（英文维基）')
A(KAR, 'language', 'lang.bambara', 'official', 1635, 1854, 'Bambara', '班巴拉语', cert=C)
A(KAR, 'ethnic_group', 'eth.bambara', 'ruling', 1635, 1854, 'The Massassi Bambara over Soninke, Khasso and Fula subjects', '马萨西班巴拉人，治下有索宁克、哈索与富拉人', cert=C)
A(KAR, 'religion', 'rel.bambara_religion', 'official', 1635, 1854, 'The royal cult of the clan\'s guardian spirit (enwiki)', '氏族守护神之王室崇拜（英文维基）', cert=C)
A(KAR, 'capital', 'place.diangounte', 'seat', 1761, 1815, 'Diangounté (or Guemou), the permanent capital of Sira Bo; later Yélimané (enwiki)', '贾贡泰（或格穆），西拉·博所定之常都；后迁耶利马内（英文维基）', cert=DI)
A(KAR, 'capital', 'place.nioro', 'seat', 1815, 1854, 'Nioro, the capital from Bodian Moriba (enwiki)', '尼奥罗，博迪安·莫里巴起为都（英文维基）')
# Ségou
A(SEG, 'government_type', 'gov.mon', '', 1712, 1861, 'A faama over the tondjon military aristocracy and a council of forty (enwiki)', '法马统辖通琼军事贵族与四十人议事会（英文维基）')
A(SEG, 'language', 'lang.bambara', 'official', 1712, 1861, 'Bambara', '班巴拉语', cert=C)
A(SEG, 'ethnic_group', 'eth.bambara', 'ruling', 1712, 1861, 'The Bambara Coulibaly, then the Diarra (Ngolosi)', '班巴拉库利巴利氏，后为迪亚拉氏（恩戈洛西）', cert=C)
A(SEG, 'religion', 'rel.bambara_religion', 'official', 1712, 1861, 'The faama head priest of the state cults and the four boliw; Muslim maraka traders tolerated (enwiki)', '法马为国家诸崇拜与四座博利祭坛之大祭司；容忍穆斯林马拉卡商人（英文维基）', cert=C)
A(SEG, 'capital', 'place.segou', 'seat', 1712, 1861, 'Ségou (Ségou-Koro under Biton), on both banks of the Niger', '塞古（比顿时为旧塞古），跨尼日尔河两岸', cert=C)
# Kénédougou
A(KEN, 'government_type', 'gov.mon', '', 1650, 1898, 'A faama of the Traoré dynasty (enwiki)', '特拉奥雷王朝之法马（英文维基）')
A(KEN, 'language', 'lang.senufo', 'major', 1650, 1898, 'Senufo, the language of most subjects; the kingdom\'s name Fǎngi Kenedugu is Cebaara Senufo', '塞努福语，多数臣民之语言；国名Fǎngi Kenedugu为切巴拉塞努福语', cert=C)
A(KEN, 'language', 'lang.dyula', 'official', 1650, 1898, 'Dyula of the Traoré court; Mande practices such as the faama title (enwiki)', '特拉奥雷宫廷之迪尤拉语；采用法马称号等曼德习俗（英文维基）', cert=DI)
A(KEN, 'ethnic_group', 'eth.dyula', 'ruling', 1650, 1898, 'The Traoré, a Dyula clan from near Kankan', '特拉奥雷氏，来自康康附近之迪尤拉氏族', cert=PR)
A(KEN, 'ethnic_group', 'eth.senufo', 'majority', 1650, 1898, 'The Senufo of the plain', '平原之塞努福人', cert=PR)
A(KEN, 'religion', 'rel.senufo_religion', 'official', 1650, 1898, 'Senufo traditional practices, at odds with the Muslims to the north (enwiki)', '塞努福传统宗教，与北方穆斯林相抵（英文维基）', cert=PR)
A(KEN, 'capital', 'place.bougoula', 'seat', 1650, 1877, 'Bougoula until 1877 (enwiki infobox "?–1877")', '至1877年都布古拉（英文维基信息框“？—1877年”）', cert=DI)
A(KEN, 'capital', 'place.sikasso', 'seat', 1877, 1898, 'Sikasso, Tieba\'s mother\'s city, with the tata', '锡卡索，蒂耶巴母亲之城，筑有塔塔', cert=C)
# Kong
A(KON, 'government_type', 'gov.mon', '', 1710, 1895, 'A fama of the senior Watara branch over largely separate war-house fiefs (enwiki)', '瓦塔拉长支之法马统辖大体各自为政之武士家族封地（英文维基）')
A(KON, 'language', 'lang.dyula', 'official', 1710, 1895, 'Dyula, the vehicular language adopted by Seku (frwiki)', '迪尤拉语，塞库所推行之通用语（法文维基）', cert=C)
A(KON, 'language', 'lang.senufo', 'major', 1710, 1895, 'Senufo of the farming population', '农业人口之塞努福语', cert=PR)
A(KON, 'ethnic_group', 'eth.dyula', 'ruling', 1710, 1895, 'The Watara war house and the Dyula merchant houses', '瓦塔拉武士家族与迪尤拉商家', cert=C)
A(KON, 'ethnic_group', 'eth.senufo', 'majority', 1710, 1895, 'The Senufo and Tyefo farmers', '塞努福与蒂耶福农民', cert=PR)
A(KON, 'religion', 'rel.sunni_islam', 'major', 1710, 1895, 'Islam of the merchants and scholars; the rulers derived no legitimacy from it and applied no sharia (enwiki)', '商人与学者之伊斯兰；统治者不以之为合法性来源，亦不施行沙里亚（英文维基）', cert=PR)
A(KON, 'religion', 'rel.african_traditional', 'majority', 1710, 1895, 'Mande traditions of the Sonanke warriors and Senufo religion of the farmers', '索南凯武士之曼德传统与农民之塞努福宗教', cert=PR)
A(KON, 'capital', 'place.kong', 'seat', 1710, 1895, 'Kong', '孔格', cert=C)
# Futa Jallon
A(FJA, 'government_type', 'gov.theocracy', '', 1725, 1896, 'An almamy installed at Fugumba and ruling from Timbo with a council of elders over nine diwe; from 1845 the Alfaya and Soriya alternating', '于富贡巴就任、在廷博与长老会议共治九省之阿尔马米；1845年起阿尔法亚与索里亚轮替')
A(FJA, 'language', 'lang.arabic', 'official', 1725, 1896, 'Arabic (enwiki infobox: official)', '阿拉伯语（英文维基信息框：官方）', cert=PR)
A(FJA, 'language', 'lang.fula', 'major', 1725, 1896, 'Pular, written in Arabic script', '普拉尔语，以阿拉伯字母书写', cert=C)
A(FJA, 'ethnic_group', 'eth.fula', 'ruling', 1725, 1896, 'The Muslim Fulbe of the Seidiyanke and Seriyanke lineages over Yalunka and Susu subjects and slaves', '赛迪扬凯与塞里扬凯家族之穆斯林富尔贝人，治下有亚伦卡、苏苏臣民与奴隶', cert=C)
A(FJA, 'religion', 'rel.sunni_islam', 'official', 1725, 1896, 'Maliki Sunni Islam; a leading religious centre of the 19th century', '马立克派逊尼伊斯兰；19世纪重要宗教中心', cert=C)
A(FJA, 'capital', 'place.timbo', 'seat', 1725, 1896, 'Timbo, the political capital; Fugumba the religious capital', '廷博为政治之都；富贡巴为宗教之都', cert=C)
# Hamdullahi
A(HAM, 'government_type', 'gov.theocracy', '', 1818, 1862, 'An almami elected by a Grand Council of forty scholars; sharia law (enwiki infobox: Caliphate)', '由四十名学者组成之大议会推选阿尔马米；沙里亚法（英文维基信息框：哈里发国）')
A(HAM, 'language', 'lang.fula', 'official', 1818, 1862, 'Maasina Fulfulde (enwiki infobox: official)', '马西纳富尔富尔德语（英文维基信息框：官方）', cert=C)
A(HAM, 'ethnic_group', 'eth.fula', 'ruling', 1818, 1862, 'The Fulbe of Massina (Seku Amadu of the Bari)', '马西纳之富尔贝人（巴里氏之塞古·阿马杜）', cert=C)
A(HAM, 'religion', 'rel.sunni_islam', 'official', 1818, 1862, 'Maliki Sunni Islam of the Qadiriyya', '卡迪里教团之马立克派逊尼伊斯兰', cert=C)
A(HAM, 'capital', 'place.hamdullahi', 'seat', 1820, 1862, 'Hamdullahi ("Praise God"), founded 1820', '哈姆杜拉希（“赞美真主”），建于1820年', cert=C)
# Tukulor
A(TUK, 'government_type', 'gov.theocracy', '', 1852, 1893, 'A Tijani caliph (amir al-mu\'minin) with qadis, governors and ministers appointed by the caliphate (enwiki)', '提加尼派哈里发（信士的长官），卡迪、总督与大臣由哈里发任命（英文维基）')
A(TUK, 'language', 'lang.arabic', 'official', 1852, 1893, 'Arabic (enwiki infobox: official)', '阿拉伯语（英文维基信息框：官方）', cert=PR)
A(TUK, 'language', 'lang.fula', 'major', 1852, 1893, 'Pulaar of the Futanke', '富塔人之普拉尔语', cert=C)
A(TUK, 'ethnic_group', 'eth.fula', 'ruling', 1852, 1893, 'The Torodbe (Futanke) of Futa Toro in the upper ranks', '上层为富塔托罗之托罗德人（富塔人）', cert=C)
A(TUK, 'religion', 'rel.sunni_islam', 'official', 1852, 1893, 'Sunni Islam of the Tijaniyya', '提加尼教团之逊尼伊斯兰', cert=C)
A(TUK, 'capital', 'place.dinguiraye', 'seat', 1852, 1855, 'Dinguiraye, the base of the jihad', '丁吉拉耶，圣战根据地', cert=PR)
A(TUK, 'capital', 'place.nioro', 'seat', 1855, 1861, 'Nioro, taken from Kaarta (April 1855)', '尼奥罗，取自卡尔塔（1855年4月）', cert=PR)
A(TUK, 'capital', 'place.segou', 'seat', 1861, 1884, 'Ségou (enwiki infobox), Ahmadu\'s capital', '塞古（英文维基信息框），阿赫马杜之都', cert=C)
A(TUK, 'capital', 'place.nioro', 'seat', 1884, 1891, 'Nioro, where Ahmadu moved his court after Muntaga\'s revolt', '尼奥罗，蒙塔加叛乱后阿赫马杜移驻之地', cert=PR, primary=F)
A(TUK, 'capital', 'place.bandiagara', 'seat', 1891, 1893, 'Bandiagara, Ahmadu\'s last seat', '班迪亚加拉，阿赫马杜最后驻地', cert=PR)
# Samorian State
A(SAM, 'government_type', 'gov.mon', '', 1878, 1898, 'A faama, almamy from 1884, with a council and provinces under kin and sofa commanders', '法马（1884年起为阿尔马米），有议事会，诸省由亲族与索法将领治理')
A(SAM, 'language', 'lang.arabic', 'official', 1878, 1898, 'Arabic (enwiki infobox: official)', '阿拉伯语（英文维基信息框：官方）', cert=PR)
A(SAM, 'language', 'lang.mandinka', 'major', 1878, 1898, 'Maninka (Mandinka)', '马宁卡语（曼丁戈语）', cert=C)
A(SAM, 'ethnic_group', 'eth.mandinka', 'ruling', 1878, 1898, 'The Malinke (Dyula) of Samori and his Camara kin', '萨摩里及其卡马拉亲族之马林凯（迪尤拉）人', cert=C)
A(SAM, 'religion', 'rel.sunni_islam', 'official', 1878, 1898, 'Sunni Islam, imposed by force from 1884', '逊尼伊斯兰，1884年起以武力推行', cert=C)
A(SAM, 'capital', 'place.bissandugu', 'seat', 1878, 1892, 'Bissandugu (enwiki infobox), taken by the French in 1891–1892', '比桑杜古（英文维基信息框），1891—1892年为法军所取', cert=C)
A(SAM, 'capital', 'place.dabakala', 'seat', 1895, 1898, 'Dabakala, the base in the east', '达巴卡拉，东方根据地', cert=PR)
# Koya
A(KOY, 'government_type', 'gov.mon', '', 1505, 1896, 'An obai (bai) over sub-kingdoms ruled by gbanas; regents in turn between obais (Sierra Leone Web)', '奥拜（拜）统辖格巴纳治理之诸属国；奥拜之间由诸君轮流摄政（塞拉利昂网）')
A(KOY, 'language', 'lang.temne', 'official', 1505, 1896, 'Temne', '滕姆尼语', cert=C)
A(KOY, 'ethnic_group', 'eth.temne', 'ruling', 1505, 1896, 'The Temne', '滕姆尼人', cert=C)
A(KOY, 'religion', 'rel.temne_religion', 'official', 1505, 1896, 'Temne religion, with Muslims within its borders (enwiki)', '滕姆尼宗教，境内亦有穆斯林（英文维基）', cert=PR)
A(KOY, 'capital', 'place.robaga', 'seat', 1505, 1896, 'Robaga by the Sierra Leone estuary; Port Loko of the Alikalis in the 19th century', '塞拉利昂河口之罗巴加；19世纪阿利卡利居洛科港', cert=DI)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (KAR, 'alternative', 'Massassi State', '马萨西国', 1635, 1854, 'After the ruling clan (enwiki, after Robinson)', '以统治氏族命名（英文维基，据罗宾逊）'),
        (SEG, 'alternative', 'Bambara Empire', '班巴拉帝国', 1712, 1861, 'Also Bamana Empire (Banbaran Fāmala)', '亦作巴马纳帝国（Banbaran Fāmala）'),
        (KEN, 'alternative', 'Kenedugu', '凯内杜古', 1650, 1898, '"Country of the plain"', '“平原之国”'),
        (KON, 'alternative', 'Wattara Empire', '瓦塔拉帝国', 1710, 1895, 'Also Ouattara Empire, after its founder', '亦作Ouattara帝国，以开国者命名'),
        (FJA, 'alternative', 'Fouta Djallon', '富塔贾隆', 1725, 1896, 'Also Fuuta Jaloo; "Emirate of Timbo"', '亦作Fuuta Jaloo；“廷博埃米尔国”'),
        (HAM, 'alternative', 'Dina of Massina', '马西纳之迪纳', 1818, 1862, 'The state\'s own name; "Sise Jihad state" in WorldStatesmen', '该国自称；WorldStatesmen作“西塞圣战国”'),
        (TUK, 'alternative', 'Toucouleur Empire', '图库勒尔帝国', 1852, 1893, 'French Empire toucouleur; al-khilafat al-tijania (enwiki infobox)', '法文Empire toucouleur；al-khilafat al-tijania（英文维基信息框）'),
        (SAM, 'alternative', 'Samoridugu', '萨摩里杜古', 1878, 1898, 'The state had no official name (enwiki)', '该国无正式名称（英文维基）'),
        (KOY, 'alternative', 'Koya Temne', '科亚滕姆尼', 1505, 1896, 'Also the Temne Kingdom', '亦作滕姆尼王国')]:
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
SAH = ('the Sahelian savanna, about 4–6 per km²; no published figure', '萨赫勒草原，每平方公里约4—6人；无公开数字')
NIG = ('the middle Niger valley and its savanna, about 6–8 per km²; no published figure', '尼日尔河中游河谷与草原，每平方公里约6—8人；无公开数字')
DEL = ('the inner Niger delta, about 8–10 per km²; no published figure', '尼日尔河内三角洲，每平方公里约8—10人；无公开数字')
SUD = ('the Sudanian savanna, about 5–8 per km²; no published figure', '苏丹草原，每平方公里约5—8人；无公开数字')
HIG = ('the Futa Jallon highlands, about 8–10 per km²; no published figure', '富塔贾隆高原，每平方公里约8—10人；无公开数字')
COA = ('the coast and estuary of Sierra Leone, about 8–12 per km²; no published figure', '塞拉利昂海岸与河口，每平方公里约8—12人；无公开数字')
MEAS = {
    KAR: [E(25, 1700, 'Massa\'s kingdom around Sounsan and Mourdiah', '松桑与穆尔迪亚一带之马萨王国', 0.12, 1700, *SAH),
          E(50, 1770, 'Kaarta of Sira Bo with Diarra and Khasso as vassals not counted', '西拉·博之卡尔塔，藩属迪亚拉与哈索不计', 0.25, 1770, *SAH),
          E(55, 1800, 'Kaarta in the wars with Ségou', '与塞古交战之卡尔塔', 0.25, 1800, *SAH),
          E(70, 1830, 'Kaarta of Bodian Moriba from Nioro', '以尼奥罗为中心之博迪安·莫里巴之卡尔塔', 0.3, 1830, *SAH)],
    SEG: [E(120, 1745, 'Ségou with Massina, Djenné and Bamako', '含马西纳、杰内与巴马科之塞古', 0.8, 1745, *NIG),
          E(100, 1760, 'Ségou under the tondjon', '通琼掌控下之塞古', 0.7, 1760, *NIG),
          E(160, 1795, 'Ségou of Ngolo and Mansong, with Timbuktu and Massina', '恩戈洛与曼松之塞古，含廷巴克图与马西纳', 1.0, 1795, NIG[0] + '; Ségou about 30,000 (enwiki)', NIG[1] + '；塞古城约三万人（英文维基）'),
          E(110, 1825, 'Ségou after the loss of Massina and Djenné', '失马西纳与杰内后之塞古', 0.8, 1825, *NIG),
          E(90, 1850, 'Ségou of the last faamas', '末代诸法马之塞古', 0.7, 1850, *NIG)],
    KEN: [E(12, 1750, 'Kénédougou of the plain under Kong', '孔格属下平原之凯内杜古', 0.08, 1750, *SUD),
          E(20, 1850, 'Kénédougou of Bougoula', '布古拉之凯内杜古', 0.12, 1850, *SUD),
          E(45, 1890, 'Kénédougou of Tieba with the Minianka country', '含米尼扬卡地区之蒂耶巴之凯内杜古', 0.3, 1890, *SUD)],
    KON: [E(60, 1740, 'Kong and the war-house routes to the Black Volta (the Watara fiefs counted)', '孔格及通往黑沃尔特河之武士家族商路（含瓦塔拉诸封地）', 0.35, 1740, *SUD),
          E(40, 1770, 'Kong and its fiefs without Gwiriko', '不含圭里科之孔格及其封地', 0.25, 1770, *SUD),
          E(30, 1820, 'Kong in decline', '衰退中之孔格', 0.2, 1820, *SUD),
          E(20, 1888, 'Kong at Binger\'s visit', '班热访问时之孔格', 0.15, 1888, *SUD)],
    FJA: [E(40, 1740, 'the Futa Jallon highlands of the nine diwe', '九省之富塔贾隆高原', 0.35, 1740, *HIG),
          E(60, 1780, 'Futa Jallon of Ibrahima Sori with the Solima frontier', '伊卜拉希马·索里之富塔贾隆，含索利马边境', 0.5, 1780, *HIG),
          E(65, 1820, 'Futa Jallon, tributaries not counted (§7b)', '富塔贾隆，纳贡国不计（§7b）', 0.6, 1820, *HIG),
          E(70, 1870, 'Futa Jallon with Fuladu\'s allegiance not counted', '富塔贾隆，富拉杜之归附不计', 0.7, 1870, *HIG)],
    HAM: [E(100, 1830, 'the inner Niger delta from Djenné to Timbuktu', '自杰内至廷巴克图之尼日尔河内三角洲', 0.9, 1830, *DEL),
          E(95, 1855, 'the Dina after Timbuktu\'s self-rule', '廷巴克图自治后之迪纳', 0.9, 1855, *DEL)],
    TUK: [E(250, 1862, 'from Dinguiraye and the upper Senegal to Ségou and Hamdullahi', '自丁吉拉耶与塞内加尔河上游至塞古与哈姆杜拉希', 2.0, 1862, *NIG),
          E(200, 1875, 'Ahmadu\'s Ségou, Nioro and Dinguiraye, Tijani\'s Massina not counted', '阿赫马杜之塞古、尼奥罗与丁吉拉耶，提贾尼之马西纳不计', 1.5, 1875, *NIG)],
    SAM: [E(200, 1886, 'the first empire from the Milo to the Niger and the Bagoé', '自米洛河至尼日尔河与巴戈埃河之第一帝国', 1.0, 1886, *SUD),
          E(150, 1896, 'the eastern empire from Kabadougou to Kong and Bouna', '自卡巴杜古至孔格与布纳之东方帝国', 0.6, 1896, *SUD)],
    KOY: [E(5, 1600, 'Koya around the Sierra Leone estuary', '塞拉利昂河口一带之科亚', 0.05, 1600, *COA),
          E(6, 1750, 'Koya with Port Loko and the peninsula', '含洛科港与半岛之科亚', 0.06, 1750, *COA),
          E(5.5, 1795, 'Koya less the Freetown peninsula', '除弗里敦半岛外之科亚', 0.06, 1795, *COA),
          E(5, 1840, 'Koya of the Alikalis', '阿利卡利之科亚', 0.06, 1840, *COA),
          E(4.5, 1885, 'Koya under the regency', '摄政期之科亚', 0.05, 1885, *COA)]}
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
# Kaarta and Ségou
ev('Biton Coulibaly\'s seizure of power in Ségou', '比顿·库利巴利于塞古夺权', 'evt.coup', 1712, 1712, [(SEG, 'party', ST_)],
   'Mamary Coulibaly, elected head of a youth association (tòn), turned it into a personal army with runaway slaves, took the title bitòn and overthrew the traditional order, becoming the first faama of Ségou (c. 1712).',
   '马马里·库利巴利被推为青年会社（通）之首，以逃奴扩充为私军，称比顿，推翻旧秩序，成为塞古首任法马（约1712年）。', SRC[SEG])
ev('Siege of Ségou by Kong', '孔格围攻塞古', 'evt.siege', 1739, 1740, [(SEG, 'party', ''), (KON, 'party', '')],
   'After Biton had repulsed a Kong invasion (1725), Famagan Watara marched west from Sya (November 1739), took Sofara and besieged Ségou for nine months; a Fula relief column broke the siege.',
   '比顿击退孔格入侵（1725年）后，法马甘·瓦塔拉自西亚西进（1739年11月），取索法拉，围塞古九个月；富拉援军解围。', X2(SRC[SEG], SRC[KON]))
ev('Capture of Foulakoro by Biton Coulibaly', '比顿·库利巴利俘富拉科罗', 'evt.siege', 1754, 1754, [(KAR, 'party', PH_), (SEG, 'party', '')],
   'Foulakoro of Kaarta besieged Mourdiah, whose people asked Ségou for help; Biton defeated and captured him, and he died in captivity. Sey Bamana, who had fled Ségou, re-established Kaarta the same year.',
   '卡尔塔之富拉科罗围穆尔迪亚，其民求援于塞古；比顿败而俘之，死于囚中。自塞古出奔之塞伊·巴马纳同年重建卡尔塔。', X2(SRC[KAR], SRC[SEG]))
ev('Ngolo Diarra\'s seizure of the throne of Ségou', '恩戈洛·迪亚拉夺塞古王位', 'evt.coup', 1766, 1766, [(SEG, 'party', PH_)],
   'Ngolo Diarra, a former slave and leader of the tondjon, seized the throne, ended the interregnum and founded the Ngolosi dynasty that ruled to 1861.',
   '前奴隶、通琼首领恩戈洛·迪亚拉夺位，结束空位，开创统治至1861年之恩戈洛西王朝。', SRC[SEG], start_precision=EX, end_precision=EX)
ev('Sack of Guemou by Mansong Diarra', '曼松·迪亚拉破格穆', 'evt.siege', 1794, 1794, [(KAR, 'affected', ''), (SEG, 'party', '')],
   'Mansong Diarra of Ségou defeated Desse Koro of Kaarta and took and destroyed his capital Guemou, in the thirty years\' war between the two Bambara kingdoms.',
   '塞古之曼松·迪亚拉败卡尔塔之德塞·科罗，取其都格穆而毁之，为两班巴拉王国三十年战争之一役。', X2(SRC[KAR], SRC[SEG]), start_precision=EX, end_precision=EX)
d.link_event('E06527', KAR, 'party', source=SRC[KAR])
ev('Peace between Kaarta and Ségou', '卡尔塔与塞古言和', 'evt.treaty', 1818, 1818, [(KAR, 'party', ''), (SEG, 'party', '')],
   'Bodian Moriba of Kaarta made an alliance with Ségou, ending thirty years of war, and moved his capital from Yélimané to Nioro.',
   '卡尔塔之博迪安·莫里巴与塞古结盟，结束三十年战争，自耶利马内迁都尼奥罗。', X2(SRC[KAR], SRC[SEG]), certainty=DI)
ev('Battle of Noukouma', '努库马之战', 'evt.battle', 1818, 1818, [(HAM, 'party', ST_), (SEG, 'party', '')],
   'Seku Amadu\'s small band routed the army of the Fulani ardos and Ségou, an event he took as a divine miracle; he went on to take Djenné and found the Dina of Massina.',
   '塞古·阿马杜之少数部众击溃富拉阿尔多与塞古之军，其视为神迹；继而取杰内，建马西纳之迪纳。', X2(SRC[HAM], SRC[SEG]), start_precision=EX, end_precision=EX)
ev('Umarian conquest of Kaarta', '乌马尔征服卡尔塔', 'evt.invasion', 1854, 1855, [(KAR, 'affected', EN_), (TUK, 'party', '')],
   'Al-Hajj Umar invaded Kaarta, seized Nioro (April 1855 in enwiki "Tukulor Empire") and put the faama Mamady Kandian and his family to death; the Bambara rose against the imposition of Islam in 1855–1856.',
   '哈只乌马尔入侵卡尔塔，取尼奥罗（英文维基《图库勒尔帝国》作1855年4月），处死法马马马迪·坎迪安及其家族；班巴拉人于1855—1856年起而反抗强制伊斯兰化。', X2(SRC[KAR], SRC[TUK]), start_precision=EX, end_precision=EX)
ev('Battle of Witala', '维塔拉之战', 'evt.battle', 1860, 1860, [(SEG, 'party', ''), (TUK, 'party', '')],
   'After taking Nyamina without a fight (25 May 1860), Umar defeated the Bambara army at Witala (September 1860), the cannon captured from the French proving decisive.',
   '乌马尔不战取尼亚米纳（1860年5月25日）后，于维塔拉败班巴拉军（1860年9月），缴自法国之火炮起决定作用。', X2(SRC[SEG], SRC[TUK]), start_precision=EX, end_precision=EX)
ev('Battle of Ségou', '塞古之战', 'evt.battle', 1861, 1861, [(SEG, 'party', EN_), (TUK, 'party', '')],
   'Umar\'s army crossed the Niger at night, crushed the forces of Ségou and Massina at Tio and took Ségou (10 March 1861), which became the capital of his state; Ali Diarra fled.',
   '乌马尔军夜渡尼日尔河，于蒂奥击溃塞古与马西纳联军，取塞古（1861年3月10日），以之为都；阿里·迪亚拉出逃。', X2(SRC[SEG], SRC[TUK]), start_precision=EX, end_precision=EX,
   start_month='3', start_day='10', certainty=C)
# Kénédougou
ev('Independence of Kénédougou from Kong', '凯内杜古脱离孔格独立', 'evt.independence', 1825, 1825, [(KEN, 'party', PH_), (KON, 'affected', '')],
   'As Kong\'s power declined in the region, Kénédougou under Daula Ba Traoré established its independence (c. 1825, enwiki).', '孔格在该地区势衰，凯内杜古于达乌拉·巴·特拉奥雷治下独立（约1825年，英文维基）。',
   X2(SRC[KEN], SRC[KON]), certainty=DI)
ev('Molokunansa\'s coup in Kénédougou', '莫洛库南萨于凯内杜古政变', 'evt.coup', 1862, 1862, [(KEN, 'party', '')],
   'N\'Golo Kounanfan (Molokunansa) Traoré deposed Daula Ba\'s brother and took the throne (frwiki; WorldStatesmen 1862).', '恩戈洛·库南凡（莫洛库南萨）·特拉奥雷废达乌拉·巴之弟而夺位（法文维基；WorldStatesmen作1862年）。',
   SRC[KEN], start_precision=EX, end_precision=EX)
ev('Siege of Sikasso by Samori', '萨摩里围攻锡卡索', 'evt.siege', 1887, 1888, [(KEN, 'party', ''), (SAM, 'party', PH_)],
   'Samori besieged Tieba\'s Sikasso with 12,000 men from April 1887 for fifteen months; dysentery and revolts in the Wassoulou forced him to abandon the siege at the end of the 1888 rains, the high-water mark of his empire.',
   '萨摩里率一万二千人自1887年4月围蒂耶巴之锡卡索十五个月；痢疾与瓦苏卢叛乱迫其于1888年雨季末撤围，为其帝国之顶点。', X2(SRC[KEN], SRC[SAM]), start_precision=EX, end_precision=EX)
ev('French capture of Sikasso', '法军攻陷锡卡索', 'evt.siege', 1898, 1898, [(KEN, 'affected', EN_)],
   'After Babemba stopped the tribute and attacked the French envoy, French artillery bombarded the tata of Sikasso from 15 April 1898 and the city fell on 1 May; Babemba had his guards kill him.',
   '巴本巴停纳贡并袭法国使者后，法军自1898年4月15日炮轰锡卡索塔塔，城于5月1日陷落；巴本巴令卫士杀己。', SRC[KEN], start_precision=EX, end_precision=EX, start_month='5', start_day='1', certainty=C)
# Kong
ev('Seku Watara\'s seizure of Kong', '塞库·瓦塔拉取孔格', 'evt.coup', 1710, 1710, [(KON, 'party', ST_)],
   'Seku Watara, a Dyula merchant turned warrior, united the forces of Dyula leaders, deposed and killed Lasiri Gbambele and took control of Kong (c. 1710; 1690 in WorldStatesmen).',
   '由商转武之迪尤拉人塞库·瓦塔拉联合迪尤拉诸首领，废杀拉西里·甘贝莱，掌控孔格（约1710年；WorldStatesmen作1690年）。', SRC[KON], certainty=DI)
ev('Death of Mori Maghari of Kong', '孔格之莫里·马加里去世', 'evt.succession', 1800, 1800, [(KON, 'party', PH_)],
   'After the death of the fama Maghari in 1800 the successive famas faced the growing resistance of the empire\'s ethnic and religious groups (frwiki); WorldStatesmen\'s famas change in quick succession from the 1790s.',
   '1800年法马马加里死后，历任法马面临帝国内各族群与宗教群体日增之抵抗（法文维基）；WorldStatesmen所载法马自1790年代起更迭频繁。', SRC[KON], certainty=DI)
ev('Binger\'s treaty with Kong', '班热与孔格之条约', 'evt.treaty', 1889, 1889, [(KON, 'party', '')],
   'Louis-Gustave Binger entered Kong (20 February 1888) and Karamokho Oule signed a treaty of protection with him (10 January 1889, frwiki); it was not acted on before Samori came (R3 a).',
   '路易-古斯塔夫·班热入孔格（1888年2月20日），卡拉莫霍·乌莱与之签保护条约（1889年1月10日，法文维基）；萨摩里至前未付诸实施（R3 a）。', SRC[KON], start_precision=EX, end_precision=EX)
ev('Kong\'s submission to Samori', '孔格归附萨摩里', 'evt.annexation', 1895, 1895, [(KON, 'affected', EN_), (SAM, 'party', '')],
   'Monteil\'s column fought Samori\'s sofas (14 March 1895) and retreated, abandoning Kong, which pledged fealty to Samori in April and was absorbed into his state (D1 a).',
   '蒙泰伊纵队与萨摩里之索法交战（1895年3月14日）后退却，放弃孔格，孔格于4月向萨摩里效忠并被并入其国（D1 a）。', X2(SRC[KON], SRC[SAM]), start_precision=EX, end_precision=EX)
ev('Destruction of Kong by Samori', '萨摩里毁孔格', 'evt.siege', 1897, 1897, [(SAM, 'party', '')],
   'When the Dyula of Kong intercepted Samori\'s arms caravans and invited the French back, Samori destroyed the city (23 May 1897; 18 May 1898 in another account); the Watara house fled to the Black Volta.',
   '孔格迪尤拉人截萨摩里军火商队并引法国人回来，萨摩里毁城（1897年5月23日；另说1898年5月18日）；瓦塔拉家族逃往黑沃尔特河。', X2(SRC[SAM], SRC[KON]), start_precision=EX, end_precision=EX, certainty=DI)
# Futa Jallon
ev('Fula jihad in Futa Jallon', '富塔贾隆富拉圣战', 'evt.revolution', 1725, 1727, [(FJA, 'party', ST_)],
   'The Muslim Fulbe and Malinke rose under Alfa Ba against the Yalunka and Susu; after his death (1725) his son Ibrahima Sambegu won the decisive battle of Talansan (1727) and was named the first almamy.',
   '穆斯林富尔贝人与马林凯人于阿尔法·巴领导下反抗亚伦卡人与苏苏人；其死（1725年）后其子伊卜拉希马·桑贝古于塔兰桑决战获胜（1727年），被推为首任阿尔马米。', SRC[FJA], end_precision=EX)
ev('Alfaya–Soriya alternation agreement', '阿尔法亚与索里亚轮替协议', 'evt.reform', 1845, 1845, [(FJA, 'party', PH_)],
   'After half a century of disputed successions the Alfaya and Soriya houses agreed that their chosen almamys would alternate in two-year terms, a rule respected until Bokar Biro (1896).',
   '经半个世纪之争位，阿尔法亚与索里亚两家议定所推阿尔马米每二年轮替，此规则一直遵守至博卡尔·比罗（1896年）。', SRC[FJA], start_precision=EX, end_precision=EX)
d.link_event('E06536', FJA, 'party', source=SRC[FJA])
d.link_event('E06538', FJA, 'party', source=SRC[FJA])
ev('Alliance of Futa Jallon and Samori', '富塔贾隆与萨摩里结盟', 'evt.treaty', 1879, 1879, [(FJA, 'party', ''), (SAM, 'party', '')],
   'The almamy Ibrahima Sori Dara allied with Samori, who needed access to the coastal arms trade; Samori was to put down the remnants of the Hubbu and balance the French.',
   '阿尔马米伊卜拉希马·索里·达拉与需通沿海军火贸易之萨摩里结盟；萨摩里负责剿灭胡布残部并制衡法国。', X2(SRC[FJA], SRC[SAM]), start_precision=EX, end_precision=EX)
ev('Battle of Porédaka', '波雷达卡之战', 'evt.battle', 1896, 1896, [(FJA, 'party', EN_)],
   'The French, deposing Bokar Biro on the pretext of his term, entered Timbo (3 November 1896) and routed his army at Porédaka (14 November), where he was killed; the protectorate followed (18 November).',
   '法国以任期为由废博卡尔·比罗，入廷博（1896年11月3日），于波雷达卡击溃其军（11月14日），比罗被杀；继之以保护国（11月18日）。', SRC[FJA], start_precision=EX, end_precision=EX,
   start_month='11', start_day='14', certainty=C)
# Hamdullahi and Tukulor
ev('Umar Tall\'s war on Tamba', '乌马尔·塔勒攻坦巴', 'evt.war', 1852, 1852, [(TUK, 'party', ST_)],
   'Yambi of Tamba, alarmed by Umar\'s stockpiling of arms at Dinguiraye, attacked his community and was defeated (September 1852); Umar then launched his jihad.',
   '坦巴王扬比忧乌马尔于丁吉拉耶囤积兵器，先发制人攻其社群而败（1852年9月）；乌马尔遂发动圣战。', SRC[TUK], start_precision=EX, end_precision=EX)
ev('Siege of Médine', '梅迪纳之围', 'evt.siege', 1857, 1857, [(TUK, 'party', '')],
   'Umar besieged the French fort at Médine in Khasso from April 1857; Faidherbe relieved it on 18 July, and Umar turned east.',
   '乌马尔自1857年4月围哈索之梅迪纳法国堡垒；费代尔布于7月18日解围，乌马尔转而东进。', SRC[TUK], start_precision=EX, end_precision=EX)
ev('Fall of Hamdullahi', '哈姆杜拉希陷落', 'evt.battle', 1862, 1862, [(HAM, 'party', EN_), (TUK, 'party', '')],
   'Umar defeated Massina in bloody battles, above all at Cayawal, where Amadu III was wounded, captured and beheaded; Djenné fell and Umar entered Hamdullahi on 16 May 1862.',
   '乌马尔于数场血战中败马西纳，尤以卡亚瓦尔为甚，阿马杜三世负伤被俘斩首；杰内陷落，乌马尔于1862年5月16日入哈姆杜拉希。', X2(SRC[HAM], SRC[TUK]), start_precision=EX, end_precision=EX,
   start_month='5', start_day='16', certainty=C)
ev('Ba Lobbo\'s rising in Massina', '巴·洛博于马西纳起事', 'evt.revolt', 1863, 1864, [(TUK, 'party', PH_)],
   'The Massina Fula under Ba Lobbo, with al-Bakkay of Timbuktu, besieged Umar in Hamdullahi (June 1863 – February 1864); Umar fled and was killed; Tijani Tall defeated the alliance and held Massina from Bandiagara.',
   '马西纳富拉人于巴·洛博领导下，联合廷巴克图之巴卡伊，围乌马尔于哈姆杜拉希（1863年6月—1864年2月）；乌马尔出逃被杀；提贾尼·塔勒败其联盟，据班迪亚加拉守马西纳。', SRC[TUK], start_precision=EX, end_precision=EX)
ev('French conquest of Ségou', '法国征服塞古', 'evt.siege', 1890, 1890, [(TUK, 'party', '')],
   'Archinard took Ségou from Ahmadu\'s son (6 April 1890; WorldStatesmen "Segu lost"), then Nioro (1 January 1891), and Ahmadu moved to Bandiagara.',
   '阿希纳尔自阿赫马杜之子手中取塞古（1890年4月6日；WorldStatesmen“失塞古”），继取尼奥罗（1891年1月1日），阿赫马杜移驻班迪亚加拉。', SRC[TUK], start_precision=EX, end_precision=EX)
ev('French capture of Bandiagara', '法军攻占班迪亚加拉', 'evt.siege', 1893, 1893, [(TUK, 'affected', EN_)],
   'The French took Bandiagara (29 April 1893, WorldStatesmen), ending the Tijani state; Ahmadu went into exile towards Sokoto and the French installed Aguibou Tall in Massina.',
   '法军取班迪亚加拉（1893年4月29日，WorldStatesmen），提加尼国家终结；阿赫马杜流亡索科托方向，法国立阿吉布·塔勒于马西纳。', SRC[TUK], start_precision=EX, end_precision=EX)
# Samorian State
ev('Proclamation of Samori Ture as faama', '萨摩里·杜尔称法马', 'evt.succession', 1878, 1878, [(SAM, 'party', ST_)],
   'Having taken the Buré gold district and allied with Baté and Dinguiraye, Samori declared himself faama with Bissandugu as his capital (1878).',
   '萨摩里取布雷金矿区并与巴泰及丁吉拉耶结盟后，自称法马，以比桑杜古为都（1878年）。', SRC[SAM], certainty=PR)
ev('Battle of Samaya', '萨马亚之战', 'evt.battle', 1882, 1882, [(SAM, 'party', '')],
   'After sacking Kiniéran, declared a French protectorate (21 February 1882), Samori\'s army fought the French relief column at Samaya (26 February) and harassed it back to the Niger.',
   '萨摩里洗劫被宣布为法国保护地之基涅兰（1882年2月21日）后，于萨马亚与法国援军交战（2月26日），袭扰其退回尼日尔河。', SRC[SAM], start_precision=EX, end_precision=EX)
ev('Treaty of Kenieba Koura', '凯涅巴·库拉条约', 'evt.treaty', 1886, 1886, [(SAM, 'party', '')],
   'After Samori forced the French from Niagassola, they signed the treaty of Kenieba Koura (28 March 1886), recognising the Niger as far upstream as Siguiri as the border.',
   '萨摩里迫法军退出尼亚加索拉后，双方签凯涅巴·库拉条约（1886年3月28日），承认上溯至锡吉里之尼日尔河为界。', SRC[SAM], start_precision=EX, end_precision=EX)
ev('French capture of Kankan', '法军攻占康康', 'evt.siege', 1891, 1891, [(SAM, 'affected', '')],
   'Archinard set out from Nyamina (10 March 1891) and took Kankan (11 April) and a deserted Bissandugu; Samori answered with a war of manoeuvre and scorched earth.',
   '阿希纳尔自尼亚米纳出发（1891年3月10日），取康康（4月11日）与空城比桑杜古；萨摩里以运动战与焦土应之。', SRC[SAM], start_precision=EX, end_precision=EX)
ev('Capture of Samori Ture', '萨摩里·杜尔被俘', 'evt.battle', 1898, 1898, [(SAM, 'affected', EN_)],
   'A French column surprised Samori\'s camp at Guélémou and captured him (29 September 1898); he was exiled to Gabon, where he died in 1900.',
   '法军一纵队奇袭萨摩里于盖莱穆之营地并俘之（1898年9月29日）；其被流放加蓬，1900年卒于该地。', SRC[SAM], start_precision=EX, end_precision=EX,
   start_month='9', start_day='29', certainty=C)
# Koya
ev('Koya\'s cession of the Freetown peninsula', '科亚让出弗里敦半岛', 'evt.treaty', 1788, 1788, [(KOY, 'party', PH_)],
   'After the sub-chief Tom had admitted the first settlers (1787), Nembanga (Naimbanna II) signed the treaty of 1788 giving the land on the peninsula to the colony; the Temne kept asserting rights to it in later palavers.',
   '属酋汤姆接纳首批移民（1787年）后，内姆巴纳（奈姆班纳二世）签1788年条约，将半岛土地让与殖民地；滕姆尼人于其后交涉中仍坚持其权利。', SRC[KOY], start_precision=EX, end_precision=EX)
ev('Temne war with the Sierra Leone colony', '滕姆尼人与塞拉利昂殖民地之战', 'evt.war', 1801, 1807, [(KOY, 'party', PH_)],
   'Koya attacked Freetown (1801, 1802) and fought the colony and the Susu until 1807, losing the northern shore of the estuary to the British and Port Loko to the Susu.',
   '科亚攻弗里敦（1801、1802年），与殖民地及苏苏人交战至1807年，失河口北岸于英国人、洛科港于苏苏人。', SRC[KOY], start_precision=EX, end_precision=EX)
ev('Death of Bai Kanta and the Koya regency', '拜·坎塔去世与科亚摄政', 'evt.succession', 1872, 1872, [(KOY, 'party', PH_)],
   'At Bai Kanta\'s death the throne of Koya was left vacant for eighteen years under the regent Alimani Lahai Bundu (WorldStatesmen), until Bai Kompa was crowned (1890).',
   '拜·坎塔死后科亚王位空缺十八年，由阿利马尼·拉海·本杜摄政（WorldStatesmen），至拜·孔帕加冕（1890年）。', SRC[KOY], start_precision=EX, end_precision=EX)
ev('British protectorate over the Sierra Leone hinterland', '英国对塞拉利昂内地之保护', 'evt.annexation', 1896, 1896, [(KOY, 'affected', EN_)],
   'Britain declared a protectorate over the hinterland of the colony (31 August 1896), after which the Koya kings lost virtually all power; the hut tax provoked the Temne and Mende risings of 1898.',
   '英国宣布对殖民地内地实行保护（1896年8月31日），此后科亚诸王几失全部权力；茅屋税引发1898年滕姆尼与门德起义。', SRC[KOY], start_precision=EX, end_precision=EX,
   start_month='8', start_day='31', certainty=C)

# ------------------------------------------------------------------ 9. records (exclusions.csv): S297 C049, C051, C069, C071; noticed in S304; D2 a
XS = []
G1 = ('carried to the adds batch S3-G13-G1 after B11 (S304 D2 a)', '移交B11之后之增补批次S3-G13-G1（S304 D2 a）')
for nen, nzh, s, e, sp, ep, out, rel_, ren, rzh, src in [
        ('Kingdom of Gwiriko at Bobo-Dioulasso (1714–1897)', '博博迪乌拉索之圭里科王国（1714—1897年）', 1714, 1897, EX, EX, 'defer', KON,
         'Tested on I1, I4 and V1–V3 (S297 C051; S284 R3 a): founded by Famagan Watara as Seku\'s representative in the bend of the Mouhoun (c. 1714); at Seku\'s death '
         'Famagan refused allegiance to his sons and ruled for himself (independent from c. 1740), a branch of the reigning house that settled for its part (S284 R3 a); '
         'collapsed after Diori (1839) and recovered under Bako Moru; the French replaced Tieba with Pintieba (1897). Its historiography is debated (no Juula tradition of '
         'a kingdom of that name, enwiki), but it has a dated list from 1714 (enwiki; WorldStatesmen): ' + G1[0],
         '依I1、I4与V1—V3检验（S297 C051；S284 R3 a）：法马甘·瓦塔拉以塞库代表之身份建于穆温河湾（约1714年）；塞库死后法马甘拒绝效忠其诸子而自立（约1740年起独立），属统治家族中满足于'
         '一隅之支系（S284 R3 a）；迪奥里死（1839年）后崩溃，巴科·莫鲁时恢复；法国以平蒂耶巴代蒂耶巴（1897年）。其史学有争议（英文维基：迪尤拉人无此名王国之传统），然有1714年起有年代'
         '之王表（英文维基；WorldStatesmen）：' + G1[1], ';'.join((W, NG, WB))),
        ('Kingdom of Kabadougou at Odienné (1848–1898)', '奥迭内之卡巴杜古王国（1848—1898年）', 1848, 1898, EX, EX, 'defer', SAM,
         'Tested on I1 and V1–V3 (S297 C051): the Malinke warrior kingdom of the Touré founded by Vakaba Touré (1848) on the ruins of the Diarrasouba kingdom of Nafana; '
         'allied with Samori, whose nephews ruled it (1881), as a periphery state that "retained its independence" (enwiki), and host to his empire in 1892; famas dated '
         'from 1848 (enwiki infobox); the French took Odienné (1898). Passes I1–I3: ' + G1[0],
         '依I1与V1—V3检验（S297 C051）：瓦卡巴·杜尔（1848年）于纳法纳之贾拉苏巴王国废墟上所建之杜尔氏马林凯武士王国；与萨摩里结盟（1881年，统治者为其外甥），为“保持独立”之边缘国家'
         '（英文维基），1892年为其帝国驻地；法马自1848年起有年代（英文维基信息框）；法国取奥迭内（1898年）。符合I1—I3：' + G1[1], ';'.join((W, NG))),
        ('Tijani Tall\'s Massina at Bandiagara (1864–1893)', '班迪亚加拉之提贾尼·塔勒之马西纳（1864—1893年）', 1864, 1893, EX, EX, 'defer', TUK,
         'Tested under S284 R3 a (S297 C071): Umar\'s nephew Tijani Tall defeated Ba Lobbo\'s alliance (1864), made Bandiagara his capital and held Massina; Ahmadu Tall '
         'at Ségou "was not able to re-establish control" over it (enwiki "Tidiani Tall"); amirs dated from 1864 (Tijani to 1887, Tapsirou, Muniru, then Ahmadu himself '
         'from 1891; WorldStatesmen), the French taking Bandiagara in 1893. A branch of the reigning house that settled for its part (S284 R3 a): ' + G1[0],
         '依S284 R3 a检验（S297 C071）：乌马尔之侄提贾尼·塔勒败巴·洛博联盟（1864年），以班迪亚加拉为都守马西纳；塞古之阿赫马杜·塔勒“未能恢复控制”（英文维基《提贾尼·塔勒》）；'
         '阿米尔自1864年起有年代（提贾尼至1887年、塔普西鲁、穆尼鲁，1891年起阿赫马杜本人；WorldStatesmen），1893年法军取班迪亚加拉。属统治家族中满足于一隅之支系（S284 R3 a）：' + G1[1],
         ';'.join((W, NG, WMA))),
        ('Zabarma emirate of Alfa Hano, Gazari and Babatu (c. 1870–1897)', '阿尔法·哈诺、加扎里与巴巴图之扎巴尔马埃米尔国（约1870—1897年）', 1870, 1897, CI, EX, 'defer', SAM,
         'Tested on I1 and I3 (S297 C069): Zarma horse traders and warriors in Dagbon broke with the Ya Naa and carved a state out of the Grunshi (Gurunsi) lands, its '
         'capital moved from Tumu to Sati (c. 1886); Babatu defeated Wala at Nasa and Wa (1890); French occupation 1896–1897 (WorldStatesmen). Leaders dated from c. 1870 '
         '(Alfa Hano, Gazari 1874–1883, Babatu 1883–1897; WorldStatesmen): ' + G1[0],
         '依I1与I3检验（S297 C069）：达贡巴之扎尔马马商与武士与亚纳决裂，于格鲁希（古伦西）之地自立一国，都城自图穆迁至萨蒂（约1886年）；巴巴图于纳萨与瓦败瓦拉（1890年）；法国占领'
         '1896—1897年（WorldStatesmen）。首领自约1870年起有年代（阿尔法·哈诺、加扎里1874—1883年、巴巴图1883—1897年；WorldStatesmen）：' + G1[1], ';'.join((W, NG, WB))),
        ('Kpaa Mende confederacy of Gbanya Lango and Madam Yoko (1850s–1896)', '格班亚·兰戈与约科夫人之卡帕门德联盟（1850年代—1896年）', 1850, 1896, DE, EX, 'defer', KOY,
         'Tested on I1 and I4 (S297 C049): the war chief Gbanya Lango (d. 1878) and his widow Madam Yoko united the fourteen Kpaa Mende chiefdoms by alliances and force '
         '(enwiki "Madam Yoko"); rulers dated from the 1850s (WorldStatesmen); a British ally under the protectorate of 1896. The one hinterland confederacy with a ruler '
         'over several chiefdoms and a dated list; its I1 status before 1896 (British stipends from the 1880s) to be settled: ' + G1[0],
         '依I1与I4检验（S297 C049）：武士首领格班亚·兰戈（卒于1878年）及其遗孀约科夫人以联盟与武力统一十四个卡帕门德酋邦（英文维基《约科夫人》）；统治者自1850年代起有年代'
         '（WorldStatesmen）；1896年保护国下为英国盟友。为内地唯一有统辖数酋邦之君主且有年代王表之联盟；其1896年前之I1地位（1880年代起受英国津贴）待定：' + G1[1], ';'.join((W, NG, WS))),
        ('Bambara faamas after the Umarian conquests: the Massassi of Kaarta (1854–1891) and the Ngolosi of Ségou (1861–1890)', '乌马尔征服后之班巴拉法马：卡尔塔之马萨西（1854—1891年）与塞古之恩戈洛西（1861—1890年）',
         1854, 1891, EX, EX, 'defer', SEG,
         'Noticed in S304: WorldStatesmen lists faamas of Kaarta after 1854 (Diringa Mori 1854–1867, Bussei and others) and of Ségou after 1861 (Kege Mari from 13 April 1861 '
         'to Mari, 1887–1890), who resisted the Tukulor from the countryside ("tonjon warlords commanding remnants of the Bamana armies resisted in pockets", enwiki "Tukulor '
         'Empire"). Whether they held territory for about a year as states of their own (I3; a rump as the Dendi Kingdom, S299 D4 a) is not described in the sources read: ' + G1[0],
         'S304所见：WorldStatesmen载1854年后卡尔塔之法马（迪林加·莫里1854—1867年、布塞伊等）与1861年后塞古之法马（凯格·马里1861年4月13日起至马里1887—1890年），自乡间抵抗图库勒尔'
         '（“统率巴马纳军残部之通琼军阀据点抵抗”，英文维基《图库勒尔帝国》）。其是否作为独立国家控制领土约一年（I3；如登迪王国之残部，S299 D4 a），所读资料未述：' + G1[1], ';'.join((W, NG, WMA))),
        ('Baté (the Kaba of Kankan; 17th century – 1879)', '巴泰（康康之卡巴氏；17世纪—1879年）', 1650, 1879, CE, CI, 'i4', SAM,
         'Tested on I4 (S297 C051): the Soninke and Malinke Muslim merchant state on the Milo, the Kaba founding Fadou (later Kankan) about 1680, ruled by a theocratic '
         'council rather than a monarchy, in exile in Futa Jallon 1763–1770; allied with Samori (1875), who took Kankan and installed a puppet (1879); restored by the '
         'French as their puppets (1891). No dated succession in the sources read (enwiki "Baté Empire"; not in WorldStatesmen) (S304)',
         '依I4检验（S297 C051）：米洛河畔索宁克与马林凯穆斯林商人国家，卡巴氏约1680年建法杜（后之康康），由神权议事会而非君主统治，1763—1770年流亡富塔贾隆；与萨摩里结盟（1875年），'
         '萨摩里取康康并立傀儡（1879年）；法国复之为其傀儡（1891年）。所读资料中无有年代之继承（英文维基《巴泰帝国》；WorldStatesmen未载）（S304）', ';'.join((W, NG))),
        ('Chiefdoms and confederations of the Sierra Leone–Liberia coast and hinterland without a continuous dated succession: the Sherbro, Kpaka (Gallinas), the Caulker '
         'chiefdoms, the Susu and Loko states, Ko-Fransa and the Condo confederation of Boporu (17th–19th centuries)', '无连续有年代继承之塞拉利昂—利比里亚沿海与内地诸酋邦与联盟：舍布罗、卡帕卡'
         '（加利纳斯）、考克尔诸酋邦、苏苏与洛科诸国、科-弗兰萨与博波鲁之孔多联盟（17—19世纪）', 1600, 1896, CE, EX, 'i4', KOY,
         'Tested on I1 and I4 (S297 C049): dozens of chiefdoms under the F1 threshold, checked singly; the Bai Sherbro are dated only from 1825 with gaps (the kingdom '
         'ceased 1889), Kpaka from Siaka (18.. – 184.), the Caulker chiefdoms annexed by Britain in parts from 1820 to 1861; Ko-Fransa was a sub-chiefdom of Koya; the '
         'Condo confederation has no enwiki article and no list in the sources read. No continuous dated succession (S304)',
         '依I1与I4检验（S297 C049）：数十酋邦，未达F1门槛，逐一检验；拜·舍布罗仅1825年起有年代且有缺（王国1889年终止），卡帕卡始于西亚卡（18..—184.），考克尔诸酋邦1820至1861年间分批'
         '为英国兼并；科-弗兰萨为科亚之属酋邦；孔多联盟无英文维基条目，所读资料中亦无王表。无连续有年代之继承（S304）', ';'.join((W, NG, WS))),
        ('Client rulers installed by the French after the conquests: Ségou (Mari and Bodian, 1890–1893), Kaarta (1888–1891), Massina under Aguibou Tall (1893–1902), '
         'Futa Jallon\'s almamys and Labé under Alfa Yaya (1896–1912), Kong under Pinntie Ba (1898–1913)', '法国征服后所立之附庸君主：塞古（马里与博迪安，1890—1893年）、卡尔塔（1888—1891年）、'
         '阿吉布·塔勒之马西纳（1893—1902年）、富塔贾隆之阿尔马米与阿尔法·亚亚之拉贝（1896—1912年）、平蒂·巴之孔格（1898—1913年）', 1888, 1913, EX, EX, 'i1', FJA,
         'Tested on I1 (noticed in S304): rulers named and removed by the French commandants (WorldStatesmen; enwiki "Imamate of Futa Jallon": "now serving as French clients '
         'rather than as independent rulers"); Labé was given "independence" by the French (1897) and its ruler exiled (1904). No de facto independence (S304)',
         '依I1检验（S304所见）：由法国司令官任免之君主（WorldStatesmen；英文维基《富塔贾隆伊玛目国》：“此后作为法国之附庸而非独立君主”）；拉贝由法国给予“独立”（1897年），其君被流放'
         '（1904年）。无事实独立（S304）', ';'.join((W, NG, WMA, WG, WC))),
        ('Ba Lobbo\'s rising in Massina (1863–1864)', '巴·洛博之马西纳起事（1863—1864年）', 1863, 1864, EX, EX, 'i3', HAM,
         'Tested on I3 (noticed in S304): Amadu III\'s brother Ba Lobbo, with al-Bakkay of Timbuktu and the Kunta, besieged Umar in Hamdullahi (June 1863) and took it '
         '(February 1864), but Tijani Tall defeated the alliance the same year; the caliphate was not restored. Territory held for under a year (S304)',
         '依I3检验（S304所见）：阿马杜三世之弟巴·洛博联合廷巴克图之巴卡伊与昆塔氏，围乌马尔于哈姆杜拉希（1863年6月），取之（1864年2月），然提贾尼·塔勒同年败其联盟；哈里发国未复。'
         '控制领土不足一年（S304）', ';'.join((W, NG)))]:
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
TE = g('C', 'Standard Sahelian iron, horses, cotton weaving and earthen building of the period.', '当时萨赫勒通行之铁器、马匹、棉织与土坯建筑。')
TF = g('C', 'Firearms bought from Europeans beside the standard Sahelian crafts.', '自欧洲人购入之火器，兼当时萨赫勒通行之工艺。')
TFC = g('C', 'Coastal trade goods and firearms; forest farming and iron.', '沿海贸易品与火器；林地农耕与铁器。')
CAST = g('C', 'A stratified society of nobles, free men, castes and slaves.', '贵族、自由民、种姓与奴隶分层之社会。')
SLV = g('D', 'Constant slave raiding of neighbours; many enslaved.', '不断劫掠邻邦为奴；被奴役者众。')
ISL = g('C', 'Islamic scholarship of the region.', '区域通行之伊斯兰学术。')
RT = {
  KAR: [CC(L('farming and raiding.', '农耕与劫掠。'), g('C', 'Raids on neighbours; defeated by Ségou.', '劫掠邻邦；为塞古所败。'), ORDY, TE, L('a clan chieftaincy.', '氏族酋邦。'), CAST),
        CC(g('C', 'Raids for captives; salt trade from Tagant and Hodh.', '劫掠俘虏；塔甘特与胡德之盐贸易。'), g('B', 'Vassalised Diarra and Khasso.', '以迪亚拉与哈索为藩属。'), ORDY, TE,
           g('C', 'Massassi control of the army; a fixed capital.', '马萨西氏掌军；定都。'), SLV),
        CC(g('C', 'Raiding economy in war.', '战时劫掠经济。'), g('C', 'Thirty years\' war with Ségou; Guemou lost.', '与塞古三十年战争；失格穆。'), ORDY, TE, g('C', 'Orderly successions within the clan.', '氏族内继承有序。'), SLV),
        CC(g('C', 'Salt transshipment at Nioro.', '尼奥罗之盐转运。'), g('C', 'Raids on Galam and Bambuk; defeats by the Diawara.', '劫掠加拉姆与班布克；败于迪亚瓦拉人。'), ORDY, TF,
           g('C', 'Peace with Ségou; capital at Nioro.', '与塞古言和；都尼奥罗。'), SLV)],
  SEG: [CC(g('B', 'Cowrie taxation and the Niger trade.', '贝币税制与尼日尔河贸易。'), g('A', 'A standing tondjon army and war-canoe navy; defeated Kong twice.', '常备通琼军与战舟水军；两败孔格。'),
           g('C', 'The boliw cults and the epics of Biton.', '博利崇拜与比顿史诗。'), TF, g('B', 'Biton\'s personal army and new tax system.', '比顿之私军与新税制。'), SLV),
        CC(g('C', 'Trade disrupted by the coups.', '贸易为政变所扰。'), g('C', 'The tondjon making and unmaking faamas.', '通琼废立法马。'), ORDY, TF, g('D', 'Faamas assassinated and deposed.', '法马遇刺被废。'), SLV),
        CC(g('B', 'Ségou of 30,000 people; the slave and river trades.', '塞古城三万人；奴隶与河上贸易。'), g('A', 'Took Timbuktu and Massina; a powerful cavalry.', '取廷巴克图与马西纳；强大骑兵。'),
           g('B', 'A great Sudanic capital (Mungo Park).', '苏丹地区之大都会（蒙戈·帕克）。'), TF, g('B', 'Stable rule of the Ngolosi.', '恩戈洛西氏之稳定统治。'), SLV),
        CC(g('C', 'Trade continued under Muslim maraka merchants.', '穆斯林马拉卡商人主导之贸易延续。'), g('C', 'Defeated at Noukouma; Massina lost.', '败于努库马；失马西纳。'), ORDY, TF,
           g('C', 'Royal power progressively declining.', '王权逐渐衰落。'), SLV),
        CC(g('C', 'Trade disrupted by war.', '贸易为战乱所扰。'), g('D', 'Unable to defend against Umar.', '无力抵御乌马尔。'), ORDY, TF, g('D', 'Faamas in rapid succession under tondjon leaders.', '通琼首领下法马频繁更迭。'), SLV)],
  KEN: [CC(L('farming and the exchange of desert and forest goods.', '农耕与沙漠森林物产之交换。'), L('a modest regional force.', '规模有限之地区武力。'), ORDY, TE,
           L('a dependency of Kong.', '孔格之附庸。'), g('C', 'Relative peace compared with its neighbours.', '较邻邦相对和平。')),
        CC(g('C', 'Trade between the Sahel and the forest.', '萨赫勒与森林间之贸易。'), g('C', 'Wars with Bobo-Dioulasso and Kong.', '与博博迪乌拉索及孔格交战。'), ORDY, TE,
           g('C', 'Administrative control consolidated; a coup in 1862.', '巩固行政控制；1862年政变。'), CAST),
        CC(g('C', 'War economy behind the tata.', '塔塔城墙后之战时经济。'), g('B', 'Held Sikasso against Samori\'s 15-month siege.', '坚守锡卡索，挫萨摩里十五个月之围。'), ORDY,
           g('B', 'The tata of Sikasso, among the strongest fortifications of West Africa.', '锡卡索塔塔，西非最坚固之防御工事之一。'), g('C', 'Strong faamas; alliance with the French.', '强势法马；与法国结盟。'),
           g('D', 'The Bagoé frontier depopulated by war.', '巴戈埃边境因战争而人烟断绝。'))],
  KON: [CC(g('B', 'Control of the gold and kola routes from Djenné to the coast.', '控制自杰内至海岸之黄金与可乐果商路。'), g('A', 'Took Sya and besieged Ségou for nine months.', '取西亚并围塞古九个月。'),
           g('C', 'Mosques and Quranic scholarship.', '清真寺与古兰经学术。'), TF, g('C', 'Seku\'s alliances of war houses.', '塞库之武士家族联盟。'), CAST),
        CC(g('B', 'A commercial centre for gold and kola.', '黄金与可乐果之商业中心。'), g('C', 'Stalemate with Asante.', '与阿散蒂相持。'), g('B', 'A centre of Islamic studies with academies.', '有学院之伊斯兰学术中心。'), TF,
           g('C', 'A constellation of separate Watara fiefs.', '各自为政之瓦塔拉封地集合。'), CAST),
        CC(g('C', 'Trade disrupted by the Asante wars.', '贸易为阿散蒂战争所扰。'), g('C', 'Growing resistance from subject peoples.', '属民抵抗日增。'), ISL, TF,
           g('D', 'Famas in short succession; fiefs drifting away.', '法马更迭频繁；封地离散。'), CAST),
        CC(g('C', 'Trade reoriented away to Salaga.', '商路转向萨拉加。'), g('C', 'Wars of the Watara branches with Kénédougou.', '瓦塔拉诸支与凯内杜古交战。'), ISL, TF,
           g('C', 'Karamokho Oule dominant beside the famas.', '卡拉莫霍·乌莱于法马之旁主导。'), CAST)],
  FJA: [CC(L('pastoralism and farming.', '游牧与农耕。'), g('B', 'Defeated the Yalunka at Talansan.', '于塔兰桑败亚伦卡人。'), g('B', 'The first Fulbe Muslim state; Quranic schools.', '富尔贝人首个穆斯林国家；古兰经学校。'), TE,
           g('B', 'A federation of nine diwe under an elected almamy.', '选任阿尔马米统辖九省之联邦。'), g('C', 'Non-Muslims reduced to a slave class.', '非穆斯林沦为奴隶阶层。')),
        CC(g('B', 'Slave, cattle and grain trade with the coast.', '与沿海之奴隶、牲畜与粮食贸易。'), g('A', 'Ibrahima Sori\'s victories made Futa Jallon a regional power.', '伊卜拉希马·索里之胜使富塔贾隆成为地区强国。'),
           ISL, TF, g('B', 'A strong almamy and council.', '强势阿尔马米与议事会。'), g('D', 'Slave revolt of 1785; widespread enslavement.', '1785年奴隶起义；奴役普遍。')),
        CC(g('B', 'Trade with the European factories of the coast.', '与沿海欧洲商馆之贸易。'), g('B', 'Control of the weaker coastal states.', '控制较弱之沿海诸国。'),
           g('B', 'Fulfulde poetry and Islamic learning.', '富尔富尔德语诗歌与伊斯兰学术。'), TF, g('D', 'Almamys deposing each other.', '阿尔马米相互废立。'), g('D', 'Heavy taxes; the Hubbu revolt.', '重税；胡布起义。')),
        CC(g('B', 'Trade with the coast; agriculture by slaves.', '与沿海贸易；奴隶耕作。'), g('B', 'Conquered Kaabu at Kansala.', '于坎萨拉征服卡布。'),
           g('A', 'A leading religious centre of West Africa; Fulfulde letters.', '西非重要宗教中心；富尔富尔德文学。'), TF, g('C', 'Alternation kept until 1896.', '轮替维持至1896年。'),
           g('D', 'Most farm work by slaves; Hubbu wars.', '农活多由奴隶承担；胡布战争。'))],
  HAM: [CC(g('B', 'Regulated herding and farming in the delta.', '规范三角洲之游牧与农耕。'), g('B', 'Took Djenné and Timbuktu.', '取杰内与廷巴克图。'),
           g('A', 'Six hundred madrasas; a model Islamic state.', '六百所伊斯兰学校；伊斯兰国家之典范。'), TE,
           g('A', 'Grand Council, provinces and a code of law; among the best-organised states of its time.', '大议会、诸省与法典；为当时组织最完善之国家之一。'), g('B', 'Welfare for widows and orphans.', '照顾寡妇与孤儿。')),
        CC(g('C', 'The delta economy continued.', '三角洲经济延续。'), g('C', 'Timbuktu lost; defeated by Umar.', '失廷巴克图；败于乌马尔。'), ISL, TE,
           g('C', 'Weaker almamys elected by the council.', '议会所选之阿尔马米渐弱。'), g('C', 'Laxer observance under Amadu III.', '阿马杜三世时戒律松弛。'))],
  TUK: [CC(g('C', 'Supplied by plunder and the arms trade.', '以劫掠与军火贸易为给。'), g('A', 'Conquered Kaarta, Ségou and Massina within a decade.', '十年内征服卡尔塔、塞古与马西纳。'),
           g('B', 'The Tijaniyya spread across the western Sudan.', '提加尼教团传遍西苏丹。'), TF, g('C', 'A conquest state of governors and qadis.', '由总督与卡迪治理之征服国家。'),
           g('D', 'More than 70,000 died in the wars with Massina.', '与马西纳之战死者逾七万。')),
        CC(g('C', 'Inflation and raiding; trade shifted east–west.', '通胀与劫掠；商路转为东西向。'), g('C', 'Bambara revolts and brothers\' rebellions.', '班巴拉叛乱与诸兄弟之叛。'), ISL, TF,
           g('C', 'Ministers and appointed governors at Ségou.', '塞古之大臣与委任总督。'), g('D', 'Endemic raiding and insecurity.', '劫掠与不安全普遍。'))],
  SAM: [CC(g('B', 'The Buré gold fields and the arms trade with Freetown.', '布雷金矿与通弗里敦之军火贸易。'), g('A', 'A professional sofa army that defeated French columns.', '击败法军纵队之职业索法军。'), ISL,
           g('B', 'Workshops copying European rifles.', '仿制欧洲步枪之作坊。'), g('B', 'Provinces under kin and sofa commanders.', '诸省由亲族与索法将领治理。'), g('D', 'Forced conversions and brutal repression of revolts.', '强迫改宗，残酷镇压叛乱。')),
        CC(g('C', 'Scorched earth and the loss of the gold fields.', '焦土与失金矿。'), g('B', 'A war of manoeuvre against the French for a decade.', '与法国周旋十年之运动战。'), ISL,
           g('B', 'Local manufacture and repair of firearms.', '本地制造与修理火器。'), g('C', 'A mobile state moving east.', '东迁之流动国家。'), g('D', 'Devastation of each area before evacuation.', '撤离前毁坏各地。'))],
  KOY: [CC(L('estuary trade with the Portuguese.', '与葡萄牙人之河口贸易。'), ORDY, ORDY, TFC, L('a kingdom of sub-kings.', '属国林立之王国。'), ORDY),
        CC(g('C', 'Slave and produce trade on the estuary.', '河口之奴隶与物产贸易。'), L('a small coastal kingdom.', '沿海小王国。'), ORDY, TFC, g('C', 'An obai over gbanas; regencies in turn.', '奥拜统辖诸格巴纳；轮流摄政。'), CAST),
        CC(g('C', 'Trade with Freetown.', '与弗里敦之贸易。'), g('C', 'Lost the war with the colony and the Susu.', '与殖民地及苏苏人之战失利。'), g('C', 'Nobles\' sons educated in England.', '贵族子弟赴英受教育。'), TFC,
           g('C', 'Land disputes with the colony.', '与殖民地之土地纠纷。'), CAST),
        CC(g('C', 'Trade at Port Loko.', '洛科港之贸易。'), g('C', 'Regained Port Loko; defeated the Loko.', '复得洛科港；败洛科人。'), ORDY, TFC, g('C', 'Alikali kings at Port Loko.', '洛科港之阿利卡利诸王。'), CAST),
        CC(g('C', 'Trade under the colony\'s shadow.', '殖民地阴影下之贸易。'), L('no major campaigns.', '无重大征战。'), ORDY, TFC, g('D', 'The throne vacant for eighteen years.', '王位空缺十八年。'), CAST)]}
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
