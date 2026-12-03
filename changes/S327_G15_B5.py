"""S327 — S3-G15-B5: the Swahili coast, Zanzibar and the Comoros. The Kilwa Sultanate (P00425) and the Sultanate of Zanzibar (P01014) re-phased
and their ruler lists checked; the planned adds of S322 (C026 Pate, C053 the Mazrui of Mombasa, C023 Angoche); the tests of C009 (the Swahili towns
that may pass), C010 (the other towns: recorded), C027 (the Comorian sultanates: Anjouan passes and is added under W12), C036 (the Mozambique
sheikhdoms), C062 (Witu) and C066 (the independent sultanate of 1963–1964); Portuguese Mozambique, the Zanzibar Protectorate and the French Comoros
as administrations (W10). Standards v1.62 (R1: the Swahili city-states F3 alone; R4: protection treaties end a state in the year the protecting
power first acted on them).
Every ruler row checked against the English Wikipedia (the polity articles and lists named in the sources below) and an independent list:
WorldStatesmen "Tanzania", "Tanganyika Traditional Polities", "Kenyan Traditional States", "Mozambique Traditional States" and "Comoros", read
2026-11-30. Kilwa's medieval list is the Barros–Zanzibar chronicle tradition only (no independent list with dates): its rows stay at probable or
below, and the start rests on the coins of Ali b. al-Hasan and the archaeology (Chittick; African History Extra after Horton and Wynne-Jones).
PROPOSED 2026-11-30 (S327). Report notes/sessions/2026-11-30-S327-G15-B5.md. Templates: changes/S326_G15_B4.py, changes/S325_G15_B3.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The start of the Kilwa Sultanate: 'a' c. 1100, at the first attested ruler, Ali b. al-Hasan, whose coins are dated to the late 11th or
     the 12th century; traditional (nominal) start 957 (Barros's backward reckoning); the six chronicle reigns dated 957–1083 deleted |
     'b' 957, as now (+1 phase, +6 rows).
  D2 Kilwa's last years: 'a' a dual-rule phase (gov.mon.dual) from 1479, when Emir Muhammad Kiwabi made and unmade sultans, with Kiwabi and
     Emir Ibrahim as effective rulers (Ibrahim ruled as emir in an absent prince's name, so his row becomes an effective_ruler row) |
     'b' a plain monarchy to 1505, Ibrahim kept as sultan.
  D3 The span of the Sultanate of Pate: 'a' c. 1600 – 1821: from the Nabahani sultans' hold over the Lamu archipelago (the most important
     state there in the 17th and early 18th centuries) to the Omani suzerainty of 1821, after which Oman and the Mazrui set up its sultans in
     turn (V1); traditional (nominal) start 1203; nominal end 1870 | 'b' c. 1600 – 1856, to the Zanzibari expulsion of Ahmad Simba.
  D4 The Mazrui of Mombasa: 'a' 1746 – 1837; Owen's protectorate (1824–1826) was disavowed by London and never ended the state |
     'b' end 1824 at Owen's protectorate.
  D5 The start of the Angoche Sultanate: 'a' 1795, its first dated sultan ('Alawi ibn Muhsini); traditional (nominal) start 1485 |
     'b' c. 1750 (Pereira's account of 1752).
  D6 Anjouan (C027, passes F3 by its hold on Mohéli): 'a' added, c. 1676 – 1886, the end at the French resident posted at Mutsamudu
     (August 1886, R4) | 'b' end 1891, when France installed Saidi Omar.
  D7 The other tests: 'a' X1432–X1440 recorded (Mombasa before 1593 and Malindi i4; Sofala and Mafia i1; the other towns filter; Mohéli,
     Mayotte and the Grande Comore sultanates filter; Bambao i4; Sancul and Quitangonha filter; Sangage i4; Witu i4; the independent
     sultanate of 1963–1964 i3) | 'b' Witu added (1858–1890, reading the German protectorate as not acted on).
Run from the repo root:  python changes/S327_G15_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S327')
DATE = '2026-11-30'
W = 'enwiki'
KIL, ZAN = 'P00425', 'P01014'
OMA, POR, PORR, UK, GER = 'P00882', 'P00528', 'P01059', 'P00859', 'P01035'
FRA = ['P00972', 'P01001', 'P01008', 'P01033', 'P01115', 'P01157']
TAG = ('S3-G15-B5 (S327): ', 'S3-G15-B5（S327）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, XA, CE, YR = 'circa', 'floruit', 'exact', 'century', ''

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    KLW=('enwiki_kilwa_g15b5', 'English Wikipedia, "Kilwa Sultanate" (its list of rulers after Barros and the Zanzibar chronicle), "Kilwa Kisiwani", '
         '"Al-Hasan ibn Sulaiman" (read through the API in the built-in browser, S327)', 'https://en.wikipedia.org/wiki/Kilwa_Sultanate',
         'The chronology "reported in a chronicle translated into Portuguese in the 16th century, and recorded by the chronicler João de Barros", with '
         'the Zanzibar chronicle (compiled 1862), "not always in concordance"; dates are "approximate years of ascension"; Ali ibn al-Hassan (957) to '
         'Ali ibn Dawud (1263); the Mahdali from al-Hassan ibn Talut (1277); Emir Muhammad Kiwabi ruled "for nearly two decades through several '
         'sultans"; Emir Ibrahim murdered al-Fudail (1499) and ruled "not as sultan, but in the name of an absent son"; Almeida drove him out (1505) '
         'and installed Muhammad Arcone as "Portuguese vassal sultan"; Suleiman Hassan "wrested control of the southerly city of Sofala".'),
    KLX=('kilwa_coins_archaeology', 'Kilwa chronology and coinage: N. Chittick, "The \'Shirazi\' Colonization of East Africa" (JAH 6, 1965) and "On '
         'the Chronology and Coinage of the Sultans of Kilwa" (Numismatic Chronicle 1973), through the Cambridge Core abstracts; African History Extra, '
         '"Kilwa: the complete chronological history"; Wynne-Jones et al., "The Chronology of Kilwa Kisiwani, AD 800–1500" (White Rose eprint) (search '
         'extracts, 2026-11-30)', 'https://www.africanhistoryextra.com/p/kilwa-the-complete-chronological',
         'The coins of \'Ali b. al-Hasan "are shown to be the earliest" (Chittick); Kilwa\'s "first attested ruler (sultan) named Ali bin al-Hassan, '
         'whose reign is mostly known from his silver coins, tentatively dated to the late 11th century"; the Mahdali founded by al-Hassan ibn Talut '
         'in the late 13th century; Chittick\'s excavations "did not show Kilwa important enough to have been the site of a kingdom prior to the '
         'thirteenth century"; Ibn Battuta visited Sultan Abu al-Muzaffar Hasan in 1331; the first strata of Kilwa date from the ninth century.'),
    ZNW=('enwiki_zanzibar_g15b5', 'English Wikipedia, "Sultanate of Zanzibar", "List of sultans of Zanzibar", "Heligoland–Zanzibar Treaty", "Zanzibar '
         'Revolution" (built-in browser, S327)', 'https://en.wikipedia.org/wiki/Sultanate_of_Zanzibar',
         'After Said bin Sultan\'s death (1856) Majid became the first sultan of Zanzibar, "obliged to pay an annual tribute to the Omani court"; '
         'Barghash (1870–1888), Khalifa (1888–1890); the British and Germans met in 1886 and took the mainland possessions; "With the signing of the '
         'Heligoland-Zanzibar Treaty … in 1890 during Ali bin Said\'s reign, Zanzibar became a British protectorate"; under the agreement of 8 '
         'October 1963 the sultan gave up the mainland strip; the revolution of 12 January 1964 deposed Jamshid bin Abdullah.'),
    WTZ=('worldstatesmen_tanzania', 'WorldStatesmen, "Tanzania" (Tanzania.html) and "Tanganyika Traditional Polities" (Tanzania_native.html), read '
         '2026-11-30 (S327)', 'https://www.worldstatesmen.org/Tanzania.html',
         'Zanzibar: proclamation of an independent ruler 2 November 1856; the Canning Award 2 April 1861; treaty against the slave trade 5 July 1873; '
         'British protectorate formally proclaimed 7 November 1890; protectorate terminated 10 December 1963; sultans Majid 19 October 1856 – 7 '
         'October 1870, Barghash 7 October 1870 – 26 March 1888, Khalifa I 27 March 1888 – 13 February 1890, \'Ali bin Sa\'id 13 February 1890 – 5 '
         'March 1893; the Mwinyi Mkuu of Zanzibar island from c. 1653 under Oman. Kilwa Kisiwani: founded 957, occupied by Portugal 1505–1512, under '
         'Portuguese suzerainty 1597–1680, Omani protectorate 1784, conquered by Zanzibar 1842, its 18th-century sultans listed; Hadimu, Tumbatu and '
         'Pemba under Omani governors.'),
    PTW=('enwiki_pate_g15b5', 'English Wikipedia, "Pate Island", "List of rulers of Pate", "Bwana Mkuu", "Bwana Tamu", "Battle of Shela", "Wituland" '
         '(built-in browser, S327)', 'https://en.wikipedia.org/wiki/Pate_Island',
         'The Pate Chronicle has the town re-founded in 1203 by the Nabhani, but "recent archaeological findings (by Neville Chittick and later, Mark '
         'Horton) suggest that the references in the Chronicle to Pate\'s early history are wrong"; the 18th century "known as the Golden Age of Pate"; '
         'Bwana Mkuu: "At the time Pate dominated Lamu"; the Battle of Shela (1812 or 1813), Pate and the Mazrui against Lamu; the list of rulers '
         'gives Bwana Mkuu 1689–1713 and Bwana Tamu 1713–1722 (after Martin); Wituland founded by the former rulers of Pate, independent from 1858; '
         'German protectorate 27 May 1885 with the Denhardt brothers as residents; British protectorate 18 June 1890.'),
    PTX=('tolmacheva_chittick_pate', 'Pate historiography: M. Tolmacheva, "Reflections on historiography and pre-nineteenth-century history from the '
         'Pate Chronicles" (History in Africa) and R. Pouwels, "The Pate Chronicles revisited" (History in Africa); N. Chittick, "A new look at the '
         'history of Pate" (JAH 10, 1969) (Cambridge Core extracts, 2026-11-30)', 'https://www.cambridge.org/core/journals/history-in-africa',
         'Pate "does not seem to have become sufficiently important regionally to be given more than passing attention in Portuguese sources until '
         '1569"; "In the seventeenth and early eighteenth centuries Pate clearly was the most important state in the Lamu archipelago"; the Mazrui '
         'were "invited in to adjudicate the rift" over the succession (Guillain, in Pouwels); Chittick: the origins of Pate "do not go back before '
         'the fourteenth century", the Batawi dynasty to around the 17th century, then the Nabahani.'),
    WKE=('worldstatesmen_kenya_native', 'WorldStatesmen, "Kenyan Traditional States" (Kenya_native.html), read 2026-11-30 (S327)',
         'https://www.worldstatesmen.org/Kenya_native.html',
         'Pate: independent from Kilwa 1203 (tradition), under Omani suzerainty 1821, state extinguished 1870; sultans from Muhammad (1565–1594) to '
         'Ahmad Simba (1857–1870). Witu: founded 1858 by the former ruler of Pate; German protectorate 27 May 1885 – 1 July 1890, German residents '
         'Gustav and Clemens Denhardt; British protectorate 18 June 1890; sultans Ahmad ibn Fumo Bakari 1858–1888, Fumo Bakari 1888–1890. Mombasa: '
         'Portuguese fort 1593, Omani from 1698, "1746 Independent (disputed by Oman)", British provisional protectorate 8 February 1824 – 25 July '
         '1826, annexed by Zanzibar 24 June 1837; Mazrui sultans 1746–1837; the sultans of 1593–1632 of the Malindi house under the Portuguese.'),
    MBW=('enwiki_mombasa_g15b5', 'English Wikipedia, "Mombasa", "Mazrui", "Fort Jesus", "Siege of Mombasa (1696–1698)" (built-in browser, S327)',
         'https://en.wikipedia.org/wiki/Mombasa',
         'Omani governors from 1698; Portuguese again 1728–1729; "until 1746, when the last of them made it independent again (disputed by Oman), as '
         'the first of its recorded Sultans": \'Ali ibn Uthman 1746–1755 to Sulayman ibn \'Ali 1823–1826; "From 9 February 1824 to 25 July 1826, '
         'there was a British protectorate over Mombasa"; annexed by Said bin Sultan on 24 June 1837; the Mazrui "governed Mombasa and other coastal '
         'places and opposed the Omani Al Bu Sa\'id Dynasty".'),
    QDL=('qdl_mombasa_protectorate', 'Qatar Digital Library, "Mombasa: Britain\'s Shortest-Lived Protectorate?" and the Bombay précis on Zanzibar '
         '(IOR, through qdl.qa), read 2026-11-30', 'https://www.qdl.qa/en/mombasa-britain%E2%80%99s-shortest-lived-protectorate',
         'On 8 February 1824 Captain Owen of HMS Leven took Mombasa under British protection; the Mazrui welcomed it, but "British officials, who had '
         'hitherto endeavoured to foster friendly relations with Sa\'id bin Sultan, were left in a fix", and the protectorate was disavowed; the '
         'Sultan of Mombasa Sulayman bin Ali had hoisted the British flag on 3 December 1823; Said had taken Pemba.'),
    AGW=('enwiki_angoche_g15b5', 'English Wikipedia, "Angoche Sultanate", "Sangage Sultanate" (built-in browser, S327)', 'https://en.wikipedia.org/wiki/Angoche_Sultanate',
         'Founded in the late 15th century by dissidents from Kilwa; Portuguese control by the late 16th century, later relinquished; Pereira (1752) '
         'found the sultanate restored and its influence from M\'lela to the São António river; from the 1830s a centre of the slave and ivory trade; '
         'Musa Muhammad Sahib (Musa Quanto) conquered the Marrevoni Lomwe and Maganja da Costa; João Bonifácio da Silva entered Catamoyo (1861) and '
         'handed it to Portugal, but Musa "soon restored the Sultanate"; at Musa\'s death (1877) it held "most of the coast from the Licungo River to '
         'the south and Mozambique Island to the north and inland about 100 miles"; a seven-sided civil war; Farelay ruled from 1890 until the '
         'Portuguese conquest of 1910. Sangage: founded in the mid-1600s, held the chiefs of Mogincual and Mpamella as vassals, a Portuguese garrison '
         'imposed, conquered 1913.'),
    WMZ=('worldstatesmen_mozambique_native', 'WorldStatesmen, "Mozambique Traditional States" (Mozambique_native.html), read 2026-11-30 (S327)',
         'https://www.worldstatesmen.org/Mozambique_native.html',
         'Angoshe: established 1485, extinguished 1910; sultans \'Alawi ibn Muhsini 1795–1817, Hasan Camakama 1817–1821, \'Alawi Mugosirima '
         '1821–18.., Ahmadi ibn Sulayman 18..–1849, Hasani Usufu 1849–1861, Musa Muhammad Sahib "Musa Quanto" 1861–1877, Sulayman ibn Raja '
         '1877–1884, Husayn Ibrahimu 1884–1889, Ibrahimu ibn Sulayman 1889–1910. Kitangonya (Quitangonha): sheikhdom before 1750, sheikhs from c. '
         '1775. Sankul (Sancul): sheikhdom 1753, sheikhs from 1797; both extinguished by the Portuguese (1906, 1910).'),
    AGX=('newitt_bonate_angoche', 'M. Newitt, "The Early History of the Sultanate of Angoche" (JAH 13, 1972) and L. Bonate, "The Ascendance of Angoche" '
         '(CMI, 2003), as cited and summarised in enwiki and the Cambridge Core abstract (2026-11-30)', 'https://doi.org/10.1017/S0021853700011713',
         'Newitt reconstructs the founding from Kilwa and the Portuguese records; Bonate traces the 19th-century expansion under the inhapakho families '
         'from the Portuguese archives.'),
    CMW=('enwiki_comoros_g15b5', 'English Wikipedia, "Anjouan", "Mohéli", "Mayotte", "Grande Comore", "Sultanate of Bambao", "History of the '
         'Comoros", "Territory of the Comoros" (built-in browser, S327)', 'https://en.wikipedia.org/wiki/Anjouan',
         'Anjouan: a sultanate "that extended its control over the entire island and occasionally extending their influence to the neighboring island '
         'of Mwali and Mayotte"; Alawi bin Husain asked for British help against Malagasy slavers (1812); "In 1886 France, already present in Mayotte, '
         'established a protectorate over the island"; annexed 1912. Grande Comore divided among about ten sultanates until Said Ali of Bambao '
         'declared a "state of Ngazidja" and accepted a French protectorate (1886).'),
    WCO=('worldstatesmen_comoros', 'WorldStatesmen, "Comoros" (Comoros.html: Ndzuwani, Mwali, Ngazidja), read 2026-11-30 (S327)',
         'https://www.worldstatesmen.org/Comoros.html',
         'Ndzuwani: sultanate founded 1500; French protectorate 21 April 1886; annexed 25 July 1912; capital Mutsamudu (Domoni 16..–179.); sultans '
         'Alimah III c. 1676 – c. 1711 to Saidi Mohamed bin Saidi Omar (1892–1912); French residents from 2 August 1886 (Troupel). Mwali: a separate '
         'sultanate from 1830 ("previously Mwali was subject to Anjouan"), French protectorate 26 April 1886. Ngazidja: the ruler of Bambao unified '
         'the island in 1886, protectorate 24 June 1886; the Bambao sultans undated before Saidi Ali. Mayotte purchased by France 25 April 1841.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms
d.add_term('ethnic_groups', source=AGW, id='eth.makua', en='Makua', zh='马库阿', parent='eth.bantu', note_en='The Makhuwa-speaking peoples of northern '
           'Mozambique', note_zh='莫桑比克北部操马库阿语之诸民族', level='people')
d.request_wikidata('ethnic_groups', 'eth.makua', 'Makua people')
PLACES = [('place.mombasa', 'Mombasa', '蒙巴萨', 'Seat of the Mazrui governors in Fort Jesus', '马兹鲁伊长官驻耶稣堡之所在', 'Mombasa', '蒙巴萨', 'KEN', 'Mombasa', MBW),
          ('place.pate', 'Pate', '帕泰', 'Seat of the Nabahani sultans on Pate Island. Point entered by its island (no enwiki article for the town)',
           '帕泰岛上纳巴哈尼苏丹之驻地。以所在之岛定点（该镇无英文维基专条）', 'Pate Island', '帕泰岛', 'KEN', '~Pate Island', PTW),
          ('place.angoche', 'Angoche', '安戈谢', 'Seat of the sultans of Angoche on Catamoyo and the Angoche islands', '安戈谢苏丹于卡塔莫约及安戈谢诸岛之驻地', 'Angoche', '安戈谢', 'MOZ', 'Angoche', AGW),
          ('place.mutsamudu', 'Mutsamudu', '穆察穆杜', 'Capital of the sultans of Anjouan from the 1790s', '18世纪90年代起昂儒昂苏丹之都', 'Mutsamudu', '穆察穆杜', 'COM', 'Mutsamudu', WCO),
          ('place.domoni', 'Domoni', '多莫尼', 'Earlier capital of the sultans of Anjouan', '昂儒昂苏丹之早期都城', 'Domoni', '多莫尼', 'COM', 'Domoni', WCO)]
for pid_, en, zh, nen, nzh, men, mzh, cc, wiki, src in PLACES:
    d.add_term('places', source=src, id=pid_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc)
    d.request_wikidata('places', pid_, wiki)

SRC = {KIL: X2(W, KLW, KLX, WTZ), ZAN: X2(W, ZNW, WTZ)}


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [KIL, ZAN]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. new polities: Pate (C026), the Mazrui of Mombasa (C053), Angoche (C023), Anjouan (C027, W12)
def NEW(fields, s, e, sp, ep, cert, src, nen, nzh, phases, reason):
    return d.add_polity(fields={**dict(region_id='reg.east_africa', evidence_tier='A'), **fields},
                        spans=[dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)],
                        phases=phases, ratings={}, source=src, reason_en=reason)

PTSRC = X2(W, PTW, PTX, WKE)
PAT = NEW(dict(name_en='Sultanate of Pate', name_zh='帕泰苏丹国', founder_en='Nabahani dynasty', founder_zh='纳巴哈尼王朝', present_day_codes='KEN'),
          1600, 1821, CA, YR, DP, PTSRC,
          'The sultanate of the Nabahani at Pate in the Lamu archipelago, planned as an add in S322 (C026). Its sultans (mfalume) held Faza, Siyu, '
          'Manda and for long periods Lamu and the mainland coast, fought and traded with the Portuguese, and allied with the Mazrui of Mombasa: "in '
          'the seventeenth and early eighteenth centuries Pate clearly was the most important state in the Lamu archipelago" (Tolmacheva), so it passes '
          'R1 (F3). Start c. 1600 (D3 a): Pate is "barely mentioned" by the Portuguese before 1569, the Nabahani took the sultanate from the Batawi '
          'around the 17th century (Chittick), and WorldStatesmen\'s list is dated from 1565. Traditional (nominal) start: 1203 (the Pate Chronicle\'s '
          're-founding by the Nabahani; Chittick and Horton reject the early chronicle). Pate lost Lamu after the Battle of Shela (1812–1813), when Lamu '
          'called in Oman. Ends in 1821 (D3 a): WorldStatesmen has Pate "under Omani suzerainty" from 1821, after which its sultans were set up and '
          'removed in turn by Oman and by the Mazrui, invited "to adjudicate the rift" (Guillain, in Pouwels) (V1). Nominal end: 1870 (WorldStatesmen: '
          'the Pate state extinguished; its line had moved to Witu in 1858). Evidence tier A (I4 v1.24): Portuguese records name its kings from 1569, '
          'within the first half (midpoint 1710).',
          '纳巴哈尼家族于拉穆群岛帕泰之苏丹国，S322（C026）计划增补。其苏丹（姆法卢梅）控有法扎、西尤、曼达，并长期控有拉穆与大陆沿岸，与葡萄牙人交战与通商，并与蒙巴萨之马兹鲁伊结盟：'
          '“17世纪与18世纪初帕泰显然为拉穆群岛最重要之国”（托尔马切娃），故符合R1（F3）。起始约1600年（D3 a）：1569年前葡萄牙记载“几未提及”帕泰，纳巴哈尼约于17世纪自巴塔维家族'
          '取得苏丹之位（奇蒂克），WorldStatesmen之王表自1565年起有年代。传统（名义）起始：1203年（《帕泰编年史》所记纳巴哈尼重建该城；奇蒂克与霍顿否定编年史之早期部分）。谢拉之战'
          '（1812—1813年）后帕泰失拉穆，拉穆召阿曼人。1821年止（D3 a）：WorldStatesmen记帕泰自1821年“受阿曼宗主权”，其后其苏丹由阿曼与马兹鲁伊轮番拥立废黜，马兹鲁伊受邀“裁决纷争”'
          '（吉兰，见波韦尔斯）（V1）。名义终止：1870年（WorldStatesmen：帕泰国灭；其王系已于1858年移往维图）。证据等级A（I4 v1.24）：葡萄牙记载自1569年起载其国王，在前半期内（中点1710年）。',
          [P(1600, 1699, 'Sultans under Portuguese pressure', '葡萄牙压力下之苏丹',
             'From the Nabahani sultans of the 17th century (Bwana Bakari, Abu Bakr Bwana Gogo, Bwana Mkuu): the Portuguese customs house and the risings '
             'against Portugal, until the accession of Abu Bakr Bwana Tamu Mkuu (1699) after the fall of Fort Jesus to Oman.',
             '自17世纪之纳巴哈尼苏丹（布瓦纳·巴卡里、阿布·伯克尔·布瓦纳·戈戈、布瓦纳·姆库）起：葡萄牙海关与反葡起事，至阿曼取耶稣堡后阿布·伯克尔·布瓦纳·塔穆·姆库即位（1699年）止。'),
           P(1699, 1777, 'Bwana Tamu Mkuu and his successors', '布瓦纳·塔穆·姆库及其继任者',
             'From Bwana Tamu Mkuu\'s accession (1699): Pate\'s hold over Lamu and the archipelago, the Yunga palace, the Utendi wa Tambuka and the arts '
             'of the "Golden Age of Pate", until Fumo Madi\'s accession (1777).',
             '自布瓦纳·塔穆·姆库即位（1699年）起：帕泰控制拉穆与群岛，雍加宫，《坦布卡之歌》与“帕泰黄金时代”之工艺，至富莫·马迪即位（1777年）止。'),
           P(1777, 1821, 'Fumo Madi and the wars with Lamu', '富莫·马迪与对拉穆之战',
             'From Fumo Madi\'s accession (1777): the succession war after his death with the Mazrui backing Ahmad ibn Shaykh, the defeat at Shela '
             '(1812–1813) and the loss of Lamu to Oman, until the Omani suzerainty of 1821 (D3 a).',
             '自富莫·马迪即位（1777年）起：其卒后之继承之战，马兹鲁伊支持艾哈迈德·本·谢赫，谢拉之败（1812—1813年）与拉穆归阿曼，至1821年之阿曼宗主权止（D3 a）。')],
          'S322 C026 planned add: the Sultanate of Pate, c. 1600–1821')

MZSRC = X2(W, MBW, WKE, QDL)
MAZ = NEW(dict(name_en='Mazrui Sultanate of Mombasa', name_zh='蒙巴萨马兹鲁伊苏丹国', founder_en='Ali ibn Uthman al-Mazrui', founder_zh='阿里·本·奥斯曼·马兹鲁伊',
               present_day_codes='KEN;TZA'),
          1746, 1837, YR, XA, PB, MZSRC,
          'The state of the Mazrui governors (liwali) of Mombasa, planned as an add in S322 (C053). Omani governors since 1698, the Mazrui ruled Fort '
          'Jesus by their own succession from 1746, when \'Ali ibn Uthman refused to recognise the Al Bu Said imam and "made it independent again '
          '(disputed by Oman)". They held Pemba and the coast from Malindi to Pangani, intervened at Pate (1807–1813) and fought Said bin Sultan, so '
          'they pass R1 (F3) and I1 (the hereditary governors made their own wars and succession; a case for the Stage 3 close item on hereditary '
          'governors). Owen\'s protectorate (8 February 1824 – 25 July 1826), with British officers in the fort, was never approved and was disavowed '
          'by London; it did not end the state (D4 a; as a request never ratified, S147). Ends when Said bin Sultan\'s forces took Fort Jesus and '
          'deported the Mazrui leaders (24 June 1837); the Mazrui governed Takaungu and Gazi under Zanzibar afterwards. Evidence tier A (I4 v1.24): '
          'Omani and Portuguese records name the governors from the 1740s, and Owen and Guillain the later ones.',
          '蒙巴萨马兹鲁伊长官（利瓦利）之国，S322（C053）计划增补。马兹鲁伊自1698年起为阿曼之长官，1746年阿里·本·奥斯曼拒认布赛义德伊玛目，蒙巴萨“再度独立（阿曼有异议）”，此后马兹'
          '鲁伊以自身继承统治耶稣堡。其控有奔巴与自马林迪至潘加尼之海岸，干预帕泰（1807—1813年），并与赛义德·本·苏丹作战，故符合R1（F3）与I1（世袭长官自主战和与继承；属第三阶段'
          '收尾之世袭长官事项）。欧文之保护（1824年2月8日—1826年7月25日）有英国军官驻堡，然从未获批准而为伦敦否认，不终结此国（D4 a；如未经批准之请求，S147）。1837年6月24日赛义德·'
          '本·苏丹之军取耶稣堡并放逐马兹鲁伊首领而止；其后马兹鲁伊于桑给巴尔治下统治塔考恩古与加齐。证据等级A（I4 v1.24）：18世纪40年代起阿曼与葡萄牙记载载其长官，其后有欧文与吉兰之记载。',
          [P(1746, 1782, 'First Mazrui governors', '早期马兹鲁伊长官',
             'From \'Ali ibn Uthman\'s break with the Al Bu Said (1746): Mombasa and Pemba held against Oman under \'Ali, Masud ibn Nasir and Abdallah '
             'ibn Muhammad, until Ahmad ibn Muhammad\'s accession (1782).',
             '自阿里·本·奥斯曼与布赛义德决裂（1746年）起：阿里、马苏德·本·纳绥尔与阿卜杜拉·本·穆罕默德据蒙巴萨与奔巴以抗阿曼，至艾哈迈德·本·穆罕默德即位（1782年）止。'),
           P(1782, 1823, 'Ahmad ibn Muhammad and Abdallah ibn Ahmad', '艾哈迈德·本·穆罕默德与阿卜杜拉·本·艾哈迈德',
             'From Ahmad ibn Muhammad\'s accession (1782): the coast from Malindi to Pangani, the intervention at Pate and the defeat at Shela (1812–1813), '
             'Abdallah ibn Ahmad\'s defiance of Said bin Sultan, until Sulayman ibn \'Ali\'s accession (1823).',
             '自艾哈迈德·本·穆罕默德即位（1782年）起：自马林迪至潘加尼之海岸，干预帕泰与谢拉之败（1812—1813年），阿卜杜拉·本·艾哈迈德抗赛义德·本·苏丹，至苏莱曼·本·阿里即位（1823年）止。'),
           P(1823, 1837, 'War with Said bin Sultan', '与赛义德·本·苏丹之战',
             'From Sulayman ibn \'Ali\'s accession (1823): the loss of Pemba, Owen\'s protectorate (1824–1826), the Omani sieges and the garrison of '
             '1828, until Said\'s forces took Fort Jesus (1837).',
             '自苏莱曼·本·阿里即位（1823年）起：失奔巴，欧文之保护（1824—1826年），阿曼之围攻与1828年之驻军，至赛义德之军取耶稣堡（1837年）止。')],
          'S322 C053 planned add: the Mazrui Sultanate of Mombasa, 1746–1837')

AGSRC = X2(W, AGW, WMZ, AGX)
ANG = NEW(dict(name_en='Angoche Sultanate', name_zh='安戈谢苏丹国', founder_en='Xosa', founder_zh='绍萨', enwiki='Angoche Sultanate', wikidata='Q1949848',
               present_day_codes='MOZ'),
          1795, 1910, YR, YR, PB, AGSRC,
          'The sultanate of the inhapakho families on the Angoche islands and the coast of northern Mozambique, planned as an add in S322 (C023). In '
          'the 19th century it ruled the coast from the Licungo to Mozambique Island and about 100 miles inland over Makua and Lomwe chiefdoms, raised '
          'its own forces with firearms and fought Portugal and the prazo of Maganja da Costa, so it passes R1 (F3) and V1–V3. Start at its first '
          'dated sultan, \'Alawi ibn Muhsini (1795; WorldStatesmen) (D5 a). Traditional (nominal) start: 1485 (the founding from Kilwa; Newitt). The '
          'town of the 16th century was described as a vassal of Kilwa and fell under Portuguese control by the century\'s end (below F3 then); Pereira '
          '(1752) found the sultanate restored with Portuguese help. In 1861 João Bonifácio da Silva took the sultan\'s seat on Catamoyo and handed it '
          'to Portugal, but Musa Quanto soon restored the sultanate (an interruption of months). Ends with the Portuguese conquest (1910); no protection '
          'treaty was acted on before it (R4). Evidence tier A (I4 v1.24): Portuguese records name its sultans from the early 19th century, within the '
          'first half (midpoint 1852).',
          '北莫桑比克安戈谢诸岛与沿岸伊纳帕科诸家族之苏丹国，S322（C023）计划增补。19世纪统治自利昆戈河至莫桑比克岛之海岸及内陆约百英里之马库阿与洛姆韦诸酋邦，以火器自建军队，'
          '与葡萄牙及马甘贾达科斯塔普拉佐作战，故符合R1（F3）与V1—V3。起始于首位有年代之苏丹阿拉维·本·穆赫辛（1795年；WorldStatesmen）（D5 a）。传统（名义）起始：1485年（自基尔瓦'
          '建立；纽伊特）。16世纪之城镇被记为基尔瓦之附庸，至该世纪末为葡萄牙所控（时不符F3）；佩雷拉（1752年）见苏丹国在葡萄牙协助下复立。1861年若昂·博尼法西奥·达席尔瓦占卡塔莫约之'
          '苏丹驻地并交予葡萄牙，然穆萨·宽托旋即复立苏丹国（数月之中断）。1910年葡萄牙征服而止；此前无保护条约施行（R4）。证据等级A（I4 v1.24）：葡萄牙记载自19世纪初起载其苏丹，在前半期'
          '内（中点1852年）。',
          [P(1795, 1861, 'Sultans before Musa Quanto', '穆萨·宽托以前诸苏丹',
             'From \'Alawi ibn Muhsini (1795): the revival of the slave and ivory trade from the 1830s, the merchants who left Mozambique Island for '
             'Angoche (1847), and Musa\'s campaigns as inhapakho under Hasani Usufu, until Musa\'s accession (1861).',
             '自阿拉维·本·穆赫辛（1795年）起：19世纪30年代起奴隶与象牙贸易之复兴，商人自莫桑比克岛迁往安戈谢（1847年），穆萨以伊纳帕科身份于哈萨尼·优素福治下之征战，至穆萨即位（1861年）止。'),
           P(1861, 1877, 'Musa Quanto', '穆萨·宽托',
             'From Musa Quanto\'s accession after the da Silva capture of Catamoyo (1861): the restored sultanate, the war on Sangage and the Impamella '
             '(1870–1876), until Musa\'s death (1877).',
             '自达席尔瓦占卡塔莫约后穆萨·宽托即位（1861年）起：复立之苏丹国，对桑加热与因帕梅拉之战（1870—1876年），至穆萨卒（1877年）止。'),
           P(1877, 1910, 'Civil war and Farelay', '内战与法雷莱',
             'From Musa\'s death (1877): the seven-sided civil war, the rule of Ibrahimu ibn Sulayman (Farelay) from 1889–1890 against the Portuguese '
             'advance, until the Portuguese conquest (1910).',
             '自穆萨卒（1877年）起：七方内战，1889—1890年起伊卜拉欣·本·苏莱曼（法雷莱）抵御葡萄牙之推进，至葡萄牙征服（1910年）止。')],
          'S322 C023 planned add: the Angoche Sultanate, 1795–1910')

AJSRC = X2(W, CMW, WCO)
ANJ = NEW(dict(name_en='Sultanate of Anjouan', name_zh='昂儒昂苏丹国', founder_en='Alimah III', founder_zh='阿利玛三世', present_day_codes='COM'),
          1676, 1886, CA, XA, PB, AJSRC,
          'The sultanate of Ndzuwani (Anjouan, "Johanna" to English ships), tested under S322 C027 and added (D6 a): a dynasty of Hadrami and Shirazi '
          'descent that ruled the whole island from Domoni and later Mutsamudu, held Mohéli as a dependency until 1830 and at times Mayotte, and dealt '
          'with the East India Company ships on its own, so it passes R1 (F3) and V1–V3. Start at its first dated sultan, Alimah III (c. 1676; '
          'WorldStatesmen). Traditional (nominal) start: c. 1500 (WorldStatesmen: the sultanate founded). Ends under R4 (D6 a): the protectorate treaty '
          'of 21 April 1886 was first acted on when France posted a resident at Mutsamudu (Troupel, 2 August 1886) and conducted its foreign relations; '
          'France installed Saidi Omar in 1891 and annexed the island in 1912. Nominal end: 1912. Evidence tier A (I4 v1.24): English and French ships\' '
          'records name its rulers from the 17th century, within the first half (midpoint 1781).',
          '恩祖瓦尼（昂儒昂，英船称“乔安娜”）之苏丹国，依S322 C027检验而增补（D6 a）：哈德拉毛与设拉子血统之王朝，先后自多莫尼与穆察穆杜统治全岛，至1830年以莫埃利为附属，时或控有'
          '马约特，并自行与东印度公司船只往来，故符合R1（F3）与V1—V3。起始于首位有年代之苏丹阿利玛三世（约1676年；WorldStatesmen）。传统（名义）起始：约1500年（WorldStatesmen：苏丹国'
          '建立）。依R4而止（D6 a）：1886年4月21日之保护条约首次施行于法国派驻穆察穆杜之驻扎官（特鲁佩尔，1886年8月2日）并主其外交；法国于1891年立赛义迪·奥马尔，1912年并吞该岛。名义'
          '终止：1912年。证据等级A（I4 v1.24）：英法船只记载自17世纪起载其统治者，在前半期内（中点1781年）。',
          [P(1676, 1741, 'Alimah III and Salim', '阿利玛三世与萨利姆',
             'From Alimah III (c. 1676): the sultanate at Domoni, the calls of East India Company ships at Johanna, until Salim\'s death (1741).',
             '自阿利玛三世（约1676年）起：都多莫尼之苏丹国，东印度公司船只停靠乔安娜，至萨利姆卒（1741年）止。'),
           P(1741, 1796, 'Saidi Ahmad and Abdallah I', '赛义迪·艾哈迈德与阿卜杜拉一世',
             'From Saidi Ahmad\'s accession (1741): the long reign over Anjouan and Mohéli, the contested reigns of Abdallah I and Halimah, until '
             'Alawi bin Husain\'s accession (1796).',
             '自赛义迪·艾哈迈德即位（1741年）起：统治昂儒昂与莫埃利之长期在位，阿卜杜拉一世与哈利玛之争位，至阿拉维·本·侯赛因即位（1796年）止。'),
           P(1796, 1837, 'Mutsamudu and the Malagasy raids', '穆察穆杜与马达加斯加人之袭掠',
             'From Alawi bin Husain\'s accession (1796): the capital at Mutsamudu, the Malagasy slave raids and the appeal to Britain (1812), the loss '
             'of Mohéli to Ramanetaka (1830), until Salim bin Alawi\'s accession (1837).',
             '自阿拉维·本·侯赛因即位（1796年）起：都穆察穆杜，马达加斯加人之掠奴与向英国求援（1812年），莫埃利为拉马内塔卡所夺（1830年），至萨利姆·本·阿拉维即位（1837年）止。'),
           P(1837, 1886, 'Salim and Abdallah III', '萨利姆与阿卜杜拉三世',
             'From Salim bin Alawi\'s accession (1837): Abdallah III\'s sugar estates and British consuls, until the French resident at Mutsamudu (1886) '
             '(D6 a).',
             '自萨利姆·本·阿拉维即位（1837年）起：阿卜杜拉三世之糖业种植园与英国领事，至法国驻扎官驻穆察穆杜（1886年）止（D6 a）。')],
          'S322 C027 tested and added (D6 a): the Sultanate of Anjouan, c. 1676–1886')
NEWP = [PAT, MAZ, ANG, ANJ]
SRC[PAT], SRC[MAZ], SRC[ANG], SRC[ANJ] = PTSRC, MZSRC, AGSRC, AJSRC

# ------------------------------------------------------------------ 3. re-phasing (§1a) and spans of the two polities in the data
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)
d.set_polity(KIL, source=SRC[KIL], enwiki='Kilwa Sultanate', wikidata='Q3107156')
SP(KIL, 1, 1100, 1505, CA, XA, DP,
   'The sultanate of Kilwa Kisiwani, which from the conquest of Sofala held the gold trade of the southern coast and claimed Mafia, Pemba, '
   'Zanzibar, Mombasa, Malindi, the Comoros and Mozambique Island through governors and allied rulers; it passes R1 (F3). Start c. 1100 (D1 a): the '
   'coins of the founder Ali b. al-Hasan are the earliest of the dynasty and are dated to the late 11th century (Horton, after the Mtambwe Mkuu hoard) '
   'or the 12th (Chittick), and Chittick found no town of a kingdom\'s size before the 13th century. Traditional (nominal) start: 957 (Barros\'s '
   'backward reckoning of the chronicle\'s reign lengths; the six reigns dated 957–1083 are not entered). The Mahdali took the throne c. 1277; from '
   '1479 the emirs made and unmade sultans (D2 a). Vasco da Gama imposed tribute (1502), which does not end it (tribute is no failure). Ends in 1505, '
   'when Francisco de Almeida drove out Emir Ibrahim, built Fort Santiago and installed Muhammad Arcone as a Portuguese vassal (V1). The later '
   'sultanate of Kilwa Kisiwani (1512–1842: under Portuguese suzerainty 1597–1680, an Omani protectorate from 1784) held no towns beyond its island '
   'and is recorded with the other towns (X1434, R1). Evidence tier A (I4 v1.24): first contemporary record 1331 (Ibn Battuta on Sultan Abu '
   'al-Muzaffar Hasan), within 25 years of the midpoint 1302 (borderline, kept A as in Stage 2; the coins are undated; for the calibration list).',
   '基尔瓦基斯瓦尼之苏丹国，自征服索法拉起掌握南部海岸之黄金贸易，并经长官与盟邦统治者宣称统辖马菲亚、奔巴、桑给巴尔、蒙巴萨、马林迪、科摩罗与莫桑比克岛；符合R1（F3）。起始约1100年'
   '（D1 a）：开创者阿里·本·哈桑之钱币为该王朝最早者，或定于11世纪末（霍顿，据姆坦布韦姆库窖藏），或定于12世纪（奇蒂克），且奇蒂克未见13世纪以前有王国规模之城镇。传统（名义）'
   '起始：957年（巴罗斯据编年史在位年数逆推；957—1083年之六代不录）。约1277年马赫达利家族取得王位；1479年起埃米尔废立苏丹（D2 a）。1502年瓦斯科·达伽马强征贡赋，不终结政体（纳贡'
   '不构成不符）。1505年弗朗西斯科·德·阿尔梅达逐埃米尔易卜拉欣、筑圣地亚哥堡并立穆罕默德·阿尔科内为葡萄牙之附庸而止（V1）。其后之基尔瓦基斯瓦尼苏丹国（1512—1842年：1597—1680年'
   '受葡萄牙宗主权，1784年起为阿曼保护地）未控有本岛以外之城镇，与其他城镇一并记录（X1434，R1）。证据等级A（I4 v1.24）：最早同时代记载为1331年（伊本·白图泰记苏丹阿布·穆扎法尔·'
   '哈桑），距中点1302年25年内（临界情形，如第二阶段保留A；钱币无年代；列入校准清单）。')
d.set_polity(ZAN, source=SRC[ZAN], enwiki='Sultanate of Zanzibar', wikidata='Q157904')
SP(ZAN, 1, 1856, 1890, XA, XA, CT,
   'The sultanate of the Al Bu Said at Zanzibar, formed when Said bin Sultan\'s dominions were divided at his death (19 October 1856): Majid ruled '
   'Zanzibar, Pemba and the coast from Mogadishu to Cape Delgado with the caravan routes inland, and the Canning Award (2 April 1861) confirmed the '
   'division with an annual payment to Muscat (tribute is no failure). From 1884–1886 Germany and Britain took the mainland, and the blockade of '
   '1888–1889 enforced the treaties against the slave trade. Ends under R4: Sultan Ali bin Said accepted British protection (14 June 1890), Britain '
   'disposed of the sultanate\'s claims in the Heligoland–Zanzibar Treaty (1 July 1890) and proclaimed the protectorate (7 November 1890). Nominal '
   'end: 1964 (the sultans reigned under the protectorate, independent from 10 December 1963 for a month, recorded as X1440, until the revolution '
   'of 12 January 1964). Evidence tier A (I4 v1.24): contemporary records throughout.',
   '桑给巴尔之布赛义德苏丹国，赛义德·本·苏丹卒（1856年10月19日）后其领地分治而成：马吉德统治桑给巴尔、奔巴及自摩加迪沙至德尔加杜角之海岸与内陆商路，坎宁裁决（1861年4月2日）'
   '确认分治并每年向马斯喀特付款（纳贡不构成不符）。1884—1886年起德英两国取其大陆领地，1888—1889年之封锁迫其执行禁奴条约。依R4而止：苏丹阿里·本·赛义德接受英国保护（1890年6月14日），'
   '英国于赫尔戈兰—桑给巴尔条约（1890年7月1日）处置苏丹国之主张，并宣布保护国（1890年11月7日）。名义终止：1964年（保护国下苏丹在位，1963年12月10日起独立一月，记为X1440，至1964年'
   '1月12日革命）。证据等级A（I4 v1.24）：全程有同时代记载。')

PH = {}
PH[KIL] = d.rephase(KIL, [
    P(1100, 1170, 'Early Shirazi sultans', '早期设拉子苏丹',
      'From the founder Ali b. al-Hasan, known from his coins (c. 1100): the island town and its mint, the sultans of the chronicle from Ali ibn Dawud '
      'II to Dawud ibn Suleiman, until Suleiman ibn al-Hassan\'s accession (1170).',
      '自以钱币见知之开创者阿里·本·哈桑（约1100年）起：岛城及其铸币，编年史所载自阿里·本·达伍德二世至达伍德·本·苏莱曼诸苏丹，至苏莱曼·本·哈桑即位（1170年）止。'),
    P(1170, 1277, 'From the conquest of Sofala', '自征服索法拉起',
      'From Suleiman ibn al-Hassan\'s accession (1170): the conquest of Sofala and the gold trade, the stone buildings of Kilwa and the hold over '
      'Pemba, Zanzibar and the mainland, until the Shirazi line ended (c. 1277).',
      '自苏莱曼·本·哈桑即位（1170年）起：征服索法拉与黄金贸易，基尔瓦之石构建筑，控有奔巴、桑给巴尔与大陆，至设拉子一系终（约1277年）止。'),
    P(1277, 1333, 'Mahdali sultans to Abu al-Mawahib', '马赫达利苏丹至阿布·马瓦希卜',
      'From al-Hassan ibn Talut\'s seizure of the throne (c. 1277): the Mahdali house, Husuni Kubwa and the enlarged Great Mosque under al-Hasan ibn '
      'Sulaiman, whom Ibn Battuta visited (1331), until his death (1333).',
      '自哈桑·本·塔卢特夺位（约1277年）起：马赫达利家族，哈桑·本·苏莱曼时之胡苏尼库布瓦宫与扩建之大清真寺，伊本·白图泰来访（1331年），至其卒（1333年）止。'),
    P(1333, 1479, 'Later Mahdali sultans', '后期马赫达利苏丹',
      'From Dawud ibn Suleiman\'s second reign (1333): the war with the mainland "Almuli", the Zanzibari-backed pretender (1440s) and the first coups by '
      'viziers (1454, 1476), until Emir Muhammad Kiwabi installed al-Hassan ibn Suleiman (1479).',
      '自达伍德·本·苏莱曼第二次在位（1333年）起：与大陆“阿尔穆利”之战，桑给巴尔所支持之觊觎者（15世纪40年代）与维齐尔之首次政变（1454年、1476年），至埃米尔穆罕默德·基瓦比立哈桑·'
      '本·苏莱曼（1479年）止。'),
    P(1479, 1505, 'Emirs as kingmakers', '埃米尔废立苏丹',
      'From Emir Muhammad Kiwabi\'s first appointment (1479): sultans made and unmade by the emirs, the war with the pretender al-Hassan, Emir Ibrahim\'s '
      'rule in an absent prince\'s name (1499), Vasco da Gama\'s tribute (1502), until Almeida\'s capture of Kilwa (1505) (D2 a).',
      '自埃米尔穆罕默德·基瓦比首次立君（1479年）起：苏丹由埃米尔废立，与觊觎者哈桑之战，埃米尔易卜拉欣以缺席王子之名统治（1499年），瓦斯科·达伽马之贡赋（1502年），至阿尔梅达攻取基尔瓦'
      '（1505年）止（D2 a）。')],
    source=SRC[KIL], reason='S327: re-cut under §1a at the change of house (c. 1277), the conquest of Sofala and the emirs\' regime; start c. 1100 (D1 a)')
PH[ZAN] = d.rephase(ZAN, [
    P(1856, 1870, 'Reign of Majid', '马吉德在位',
      'From Said bin Sultan\'s death and the division of his realm (1856): Thuwaini\'s expedition (1859), the Canning Award (1861) and the growth of '
      'the clove and caravan trade, until Majid\'s death (1870).',
      '自赛义德·本·苏丹卒与其领地分治（1856年）起：苏韦尼之远征（1859年），坎宁裁决（1861年）与丁香及商队贸易之增长，至马吉德卒（1870年）止。'),
    P(1870, 1890, 'Barghash to the protectorate', '巴尔加什至保护国',
      'From Barghash\'s accession (1870): the treaty against the slave trade (1873), the Anglo-German partition of the mainland (1886), Khalifa\'s reign '
      'and the blockade (1888–1889), until the British protectorate (1890).',
      '自巴尔加什即位（1870年）起：禁奴条约（1873年），英德瓜分大陆（1886年），哈利法在位与封锁（1888—1889年），至英国保护国（1890年）止。')],
    source=SRC[ZAN], reason='S327: re-cut under §1a by reigns')


# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added and deleted (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=YR, ep=YR, role=None, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=YR, ep=YR, role='monarch', **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def dele(pid_, rid, reason):
    global N_DEL
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.delete_ruler(rid, source=SRC[pid_], reason='S327: ' + reason)
    N_DEL += 1
SU, EM, WA = 'title.sultan', 'title.emir', 'title.wali'

# --- Kilwa: the chronicle list (Barros with the Zanzibar chronicle, through enwiki); the dates are Barros's reckoning of reign lengths, "approximate
#     years of ascension". No independent dated list exists (WorldStatesmen gives only the sultans after 1700); the coins confirm names, not dates.
chk(KIL, 'R007194', 1100, 1100, DP, 'The founder; "Ali b. al-Hasan", whose coins are the earliest of the dynasty, dated to the late 11th or the 12th century '
    '(Chittick; African History Extra); 957 in Barros\'s reckoning', '开创者；其钱币为该王朝最早者，定于11世纪末或12世纪（奇蒂克；非洲历史补遗）；巴罗斯推算作957年', SU, sp=FL, ep=FL,
    alt_name_en='Ali bin al-Hasan', alt_name_zh='阿里·本·哈桑')
for rid, nm in [('R007195', 'Muhammad ibn Ali'), ('R007196', 'Ali ibn Bashat'), ('R007197', 'Dawud ibn Ali'), ('R007198', 'Khalid ibn Bakr'),
                ('R007199', 'al-Hassan ibn Suleiman ibn Ali'), ('R007200', 'Ali ibn Dawud I')]:
    dele(KIL, rid, f'{nm}: a reign dated before the span start (c. 1100) only by Barros\'s backward reckoning of the chronicle (D1 a; as Haboba and Badit, S323 D2 a)')
BAR = (' (Barros\'s reckoning, through enwiki; no independent dated list)', '（巴罗斯推算，据英文维基；无独立之有年代王表）')
KIL_SH = [('R007201', 1100, 1106, 'Ali ibn Dawud II: a tyrant deposed by the people (from 1083 in Barros; from the span start here)', '阿里·本·达伍德二世：为民所废之暴君（巴罗斯作1083年起；此处自时段起始）'),
          ('R007202', 1106, 1129, 'al-Hassan ibn Dawud, raised by the people in his brother\'s place', '哈桑·本·达伍德，民众立之以代其兄'),
          ('R007203', 1129, 1131, 'Suleiman "of royal lineage", deposed and beheaded after two years', '“王族”苏莱曼，二年后被废并斩首'),
          ('R007204', 1131, 1170, 'Dawud ibn Suleiman, recalled from Sofala', '达伍德·本·苏莱曼，自索法拉召回'),
          ('R007205', 1170, 1189, 'Suleiman ibn al-Hassan: conquered Sofala, Pemba and Zanzibar (enwiki\'s text: c. 1178–1195)', '苏莱曼·本·哈桑：征服索法拉、奔巴与桑给巴尔（英文维基正文：约1178—1195年）'),
          ('R007206', 1189, 1190, 'Dawud ibn Suleiman, son of the previous', '达伍德·本·苏莱曼，前者之子'),
          ('R007207', 1190, 1191, 'Talut ibn Suleiman', '塔卢特·本·苏莱曼'),
          ('R007208', 1191, 1215, 'Hussein ibn Suleiman, died without heirs', '侯赛因·本·苏莱曼，无嗣而卒'),
          ('R007209', 1215, 1225, 'Khalid ibn Suleiman', '哈立德·本·苏莱曼'),
          ('R007210', 1225, 1263, 'Bone Suleiman, "ruled 40 years"', '博内·苏莱曼，“在位四十年”'),
          ('R007211', 1263, 1277, 'Ali ibn Dawud, the last of the Shirazi line', '阿里·本·达伍德，设拉子一系之末')]
for rid, s, e, nen, nzh in KIL_SH:
    chk(KIL, rid, s, e, DP, nen + BAR[0], nzh + BAR[1], SU)
MAH = (' (Barros and the Zanzibar chronicle, through enwiki)', '（巴罗斯与桑给巴尔编年史，据英文维基）')
KIL_MA = [('R007212', 1277, 1294, 'al-Hassan ibn Talut, founder of the Mahdali line, "seized power by force"', '哈桑·本·塔卢特，马赫达利一系之开创者，“以武力夺权”'),
          ('R007213', 1294, 1308, 'Suleiman ibn Hassan, murdered leaving a mosque', '苏莱曼·本·哈桑，出清真寺时遇刺'),
          ('R007214', 1308, 1310, 'Dawud ibn Suleiman, reigned for his brother on pilgrimage', '达伍德·本·苏莱曼，其兄朝觐时代为在位'),
          ('R007215', 1310, 1333, 'Abu al-Mawahib al-Hasan ibn Sulaiman, builder of Husuni Kubwa; visited by Ibn Battuta (1331), who calls him Abu al-Muzaffar Hasan',
           '阿布·马瓦希卜·哈桑·本·苏莱曼，胡苏尼库布瓦宫之建造者；伊本·白图泰来访（1331年），称之为阿布·穆扎法尔·哈桑'),
          ('R007216', 1333, 1356, 'Dawud ibn Suleiman, second reign', '达伍德·本·苏莱曼，第二次在位'),
          ('R007217', 1356, 1362, 'Hussein ibn Suleiman al-Mat\'un, killed fighting the "Almuli" of the mainland', '侯赛因·本·苏莱曼·马图恩，与大陆之“阿尔穆利”战死'),
          ('R007218', 1362, 1364, 'Talut ibn Dawud, deposed by his brother', '塔卢特·本·达伍德，为其弟所废'),
          ('R007219', 1364, 1366, 'Suleiman ibn Dawud, second reign (first reign of 20 days in 1356)', '苏莱曼·本·达伍德，第二次在位（1356年首次在位二十日）'),
          ('R007220', 1366, 1389, 'Suleiman ibn Suleiman ibn Hussein', '苏莱曼·本·苏莱曼·本·侯赛因'),
          ('R007221', 1389, 1412, 'Hussein ibn Suleiman', '侯赛因·本·苏莱曼'),
          ('R007222', 1412, 1421, 'Muhammad ibn Suleiman al-Adil', '穆罕默德·本·苏莱曼·阿迪勒'),
          ('R007223', 1421, 1442, 'Suleiman ibn Muhammad, said to have rebuilt the mosque', '苏莱曼·本·穆罕默德，传重建清真寺'),
          ('R007224', 1442, 1454, 'Ismail ibn Hussein; a Zanzibari-backed pretender failed', '伊斯玛仪·本·侯赛因；桑给巴尔支持之觊觎者失败'),
          ('R007225', 1454, 1454, 'The vizier Suleiman, the first ministerial usurper, who passed the throne on', '维齐尔苏莱曼，首位篡位之大臣，旋即让位'),
          ('R007226', 1454, 1455, 'Emir Muhammad al-Mazlum, deposed within the year', '埃米尔穆罕默德·马兹卢姆，当年被废'),
          ('R007227', 1455, 1456, 'Ahmad ibn Suleiman (omitted by Barros)', '艾哈迈德·本·苏莱曼（巴罗斯未载）'),
          ('R007228', 1456, 1466, 'al-Hassan ibn Ismail, installed by a coup', '哈桑·本·伊斯玛仪，经政变而立'),
          ('R007229', 1466, 1476, 'Sa\'id ibn al-Hassan', '赛义德·本·哈桑'),
          ('R007230', 1476, 1477, 'The vizier Suleiman ibn Muhammad, who made his brother Muhammad Kiwabi emir', '维齐尔苏莱曼·本·穆罕默德，以其弟穆罕默德·基瓦比为埃米尔'),
          ('R007231', 1477, 1478, 'Abdullah ibn al-Hassan, raised by the people against the vizier', '阿卜杜拉·本·哈桑，民众立之以抗维齐尔'),
          ('R007232', 1478, 1479, 'Ali ibn Hassan', '阿里·本·哈桑'),
          ('R007233', 1479, 1485, 'al-Hassan ibn Suleiman, installed by his uncle Emir Muhammad Kiwabi (first time)', '哈桑·本·苏莱曼，由其叔埃米尔穆罕默德·基瓦比所立（第一次）'),
          ('R007234', 1485, 1486, 'Sabhat ibn Muhammad, installed by Kiwabi', '萨巴特·本·穆罕默德，基瓦比所立'),
          ('R007235', 1486, 1490, 'al-Hassan ibn Suleiman (second time), installed and deposed by Kiwabi', '哈桑·本·苏莱曼（第二次），基瓦比立而复废'),
          ('R007236', 1490, 1495, 'Ibrahim ibn Muhammad, installed and deposed by Kiwabi', '易卜拉欣·本·穆罕默德，基瓦比立而复废'),
          ('R007237', 1495, 1495, 'Emir Muhammad Kiwabi himself, briefly sultan before he abdicated', '埃米尔穆罕默德·基瓦比本人，短暂称苏丹后逊位'),
          ('R007238', 1495, 1499, 'al-Fudail ibn Suleiman, installed by Kiwabi; murdered by Emir Ibrahim', '法达伊勒·本·苏莱曼，基瓦比所立；为埃米尔易卜拉欣所杀')]
for rid, s, e, nen, nzh in KIL_MA:
    chk(KIL, rid, s, e, PB if rid != 'R007215' else CT, nen + MAH[0], nzh + MAH[1], SU)
chk(KIL, 'R007239', 1499, 1505, PB, 'Emir Ibrahim (Mir Habrahemo), who murdered al-Fudail and ruled "not as sultan, but in the name of an absent son" of an earlier '
    'sultan; driven out by Almeida (1505) (legacy: sultan 1499–1505; D2 a)', '埃米尔易卜拉欣（米尔·哈布拉埃莫），杀法达伊勒，“不称苏丹，而以前苏丹一缺席之子之名”统治；1505年为阿尔梅达所逐（旧作苏丹1499—1505年；D2 a）',
    EM, role='effective_ruler', alt_name_en='Mir Habrahemo', alt_name_zh='米尔·哈布拉埃莫')
add(KIL, 'Muhammad Kiwabi', '穆罕默德·基瓦比', 1479, 1495, PB, 'Emir, brother of the vizier-sultan Suleiman; "ruled Kilwa for nearly two decades through several sultans", '
    'installing and deposing them, until his death (1495) (D2 a)', '埃米尔，维齐尔苏丹苏莱曼之弟；“经数位苏丹统治基尔瓦近二十年”，废立苏丹，至卒（1495年）（D2 a）', EM, role='effective_ruler',
    alt_name_en='Emir Muhammad', alt_name_zh='埃米尔穆罕默德')

# --- Zanzibar: enwiki and WorldStatesmen agree
WSZ = (' (enwiki and WorldStatesmen)', '（英文维基与WorldStatesmen）')
chk(ZAN, 'R018577', 1856, 1870, CT, 'From his father\'s death (19 October 1856; independent ruler proclaimed 2 November 1856) to his death (7 October 1870)' + WSZ[0],
    '自其父卒（1856年10月19日；1856年11月2日宣布为独立统治者）至其卒（1870年10月7日）' + WSZ[1], SU, sp=XA, ep=XA)
chk(ZAN, 'R018578', 1870, 1888, CT, '7 October 1870 – 26 March 1888; signed the treaty against the slave trade (1873)' + WSZ[0],
    '1870年10月7日—1888年3月26日；签署禁奴条约（1873年）' + WSZ[1], SU, sp=XA, ep=XA, name_en='Barghash bin Said', name_zh='巴尔加什·本·赛义德')
chk(ZAN, 'R018579', 1888, 1890, CT, '27 March 1888 – 13 February 1890' + WSZ[0], '1888年3月27日—1890年2月13日' + WSZ[1], SU, sp=XA, ep=XA)
add(ZAN, 'Ali bin Said', '阿里·本·赛义德', 1890, 1890, CT, 'From 13 February 1890; accepted British protection; to the end of the span (1890); reigned to 5 March 1893' + WSZ[0],
    '1890年2月13日起；接受英国保护；至本时段末（1890年）；在位至1893年3月5日' + WSZ[1], SU, sp=XA, ep=XA)

# --- Pate: WorldStatesmen (dated); enwiki's list (after Martin) dates Bwana Mkuu 1689–1713 and Bwana Tamu 1713–1722 differently: every row disputed
WSP = (' (WorldStatesmen; the enwiki list after Martin dates the reigns differently)', '（WorldStatesmen；英文维基据马丁所列年代不同）')
for en, zh, s, e, sp, nen, nzh in [
        ('Bwana Bakari', '布瓦纳·巴卡里', 1600, 1602, CA, 'From 1594 in WorldStatesmen; from the span start here', 'WorldStatesmen作1594年起；此处自时段起始'),
        ('Abu Bakr Bwana Gogo', '阿布·伯克尔·布瓦纳·戈戈', 1602, 1651, YR, 'The Portuguese customs house at Pate in his time', '其时葡萄牙于帕泰设海关'),
        ('Bwana Mkuu', '布瓦纳·姆库', 1651, 1689, YR, 'Sultan Abubakar; enwiki dates him 1688–1713, with residence at Lamu', '苏丹阿布巴卡尔；英文维基作1688—1713年，驻于拉穆'),
        ('Bwana Bakari', '布瓦纳·巴卡里', 1689, 1692, YR, 'WorldStatesmen leaves 1692–1699 blank', 'WorldStatesmen于1692—1699年空缺'),
        ('Abu Bakr Bwana Tamu Mkuu', '阿布·伯克尔·布瓦纳·塔穆·姆库', 1699, 1739, YR, 'The "Golden Age of Pate"; enwiki has Bwana Tamu from 1713', '“帕泰黄金时代”；英文维基作布瓦纳·塔穆1713年起'),
        ('Ahmad', '艾哈迈德', 1739, 1747, YR, 'enwiki 1737–1763', '英文维基作1737—1763年'),
        ('Abu Bakr Bwana Tamu Mtoto', '阿布·伯克尔·布瓦纳·塔穆·姆托托', 1747, 1763, YR, 'Bwana Tamu "the younger"', '“小”布瓦纳·塔穆'),
        ('Mwana Khadija', '姆瓦纳·哈迪贾', 1763, 1773, YR, 'A queen; Mwana Mimi in enwiki\'s list', '女王；英文维基列表作姆瓦纳·米米'),
        ('Bwana Mkuu', '布瓦纳·姆库', 1773, 1777, YR, 'Fumo Luti bin Shaykh in enwiki\'s list (1773–1776)', '英文维基列表作富莫·卢蒂·本·谢赫（1773—1776年）'),
        ('Fumo Madi ibn Abi Bakr', '富莫·马迪·本·阿比·伯克尔', 1777, 1809, YR, 'Died 1809 (WorldStatesmen; the Bombay précis on Zanzibar has 28 January 1807)', '1809年卒（WorldStatesmen；孟买关于桑给巴尔之摘要作1807年1月28日）'),
        ('Ahmad ibn Shaykh', '艾哈迈德·本·谢赫', 1809, 1815, YR, 'A cousin raised with Mazrui troops against Fumo Luti Kipunga; defeated at Shela (1812–1813)', '堂兄弟，借马兹鲁伊兵与富莫·卢蒂·基蓬加争位；败于谢拉（1812—1813年）'),
        ('Fumo Luti Kipunga ibn Fumo Madi', '富莫·卢蒂·基蓬加·本·富莫·马迪', 1815, 1821, YR, 'To the Omani suzerainty (1821); later sultans set up by Oman and the Mazrui (D3 a)', '至阿曼宗主权（1821年）；其后苏丹由阿曼与马兹鲁伊所立（D3 a）')]:
    add(PAT, en, zh, s, e, DP, nen + WSP[0], nzh + WSP[1], SU, sp=sp)

# --- the Mazrui of Mombasa: WorldStatesmen and enwiki ("Mombasa") agree to 1826; WorldStatesmen alone after (rows probable)
for en, zh, s, e, cert, nen, nzh in [
        ('\'Ali ibn Uthman al-Mazrui', '阿里·本·奥斯曼·马兹鲁伊', 1746, 1755, PB, 'Made Mombasa independent of the Al Bu Said (1746); his brother Muhammad, governor from 1739, had been killed by Omani agents',
         '使蒙巴萨脱离布赛义德而独立（1746年）；其兄穆罕默德自1739年为长官，为阿曼刺客所杀'),
        ('Masud ibn Nasir al-Mazrui', '马苏德·本·纳绥尔·马兹鲁伊', 1755, 1773, PB, '', ''),
        ('Abdallah ibn Muhammad al-Mazrui', '阿卜杜拉·本·穆罕默德·马兹鲁伊', 1773, 1782, PB, '', ''),
        ('Ahmad ibn Muhammad al-Mazrui', '艾哈迈德·本·穆罕默德·马兹鲁伊', 1782, 1811, PB, 'Held Pemba and the coast; intervened at Pate; died 1814', '控有奔巴与沿海；干预帕泰；1814年卒'),
        ('Abdallah ibn Ahmad al-Mazrui', '阿卜杜拉·本·艾哈迈德·马兹鲁伊', 1812, 1823, PB, 'Defied Said bin Sultan; died 1823', '抗赛义德·本·苏丹；1823年卒'),
        ('Sulayman ibn \'Ali al-Mazrui', '苏莱曼·本·阿里·马兹鲁伊', 1823, 1826, PB, 'Hoisted the British flag (3 December 1823) and accepted Owen\'s protectorate (1824)', '升英国旗（1823年12月3日）并接受欧文之保护（1824年）'),
        ('Salim ibn Ahmad al-Mazrui', '萨利姆·本·艾哈迈德·马兹鲁伊', 1826, 1835, PB, 'Faced the Omani sieges; died March 1835', '抵御阿曼之围攻；1835年3月卒'),
        ('Nasir ibn Ahmad al-Mazrui', '纳绥尔·本·艾哈迈德·马兹鲁伊', 1835, 1836, PB, '', ''),
        ('Rashid ibn Salim al-Mazrui', '拉希德·本·萨利姆·马兹鲁伊', 1836, 1837, PB, 'Deported by Said bin Sultan; died 1839', '为赛义德·本·苏丹所放逐；1839年卒'),
        ('Khamis ibn Rashid al-Mazrui', '哈米斯·本·拉希德·马兹鲁伊', 1837, 1837, DP, 'Briefly in 1837 to the fall of Fort Jesus (24 June) (WorldStatesmen only)', '1837年短暂在位，至耶稣堡陷落（6月24日）（仅见WorldStatesmen）')]:
    add(MAZ, en, zh, s, e, cert, (nen + '; ' if nen else '') + 'WorldStatesmen and enwiki "Mombasa"' if e <= 1826 else (nen + '; ' if nen else '') + 'WorldStatesmen',
        (nzh + '；' if nzh else '') + 'WorldStatesmen与英文维基《蒙巴萨》' if e <= 1826 else (nzh + '；' if nzh else '') + 'WorldStatesmen', WA, ep=XA if en.startswith('Khamis') else YR)

# --- Angoche: WorldStatesmen; enwiki names Hasani Usufu, Musa (d. 1877) and Farelay (from 1890)
for en, zh, s, e, ep, cert, nen, nzh in [
        ('\'Alawi ibn Muhsini', '阿拉维·本·穆赫辛', 1795, 1817, YR, PB, 'The first dated sultan', '首位有年代之苏丹'),
        ('Hasan Camakama', '哈桑·卡马卡马', 1817, 1821, YR, PB, '', ''),
        ('\'Alawi Mugosirima', '阿拉维·穆戈西里马', 1821, '', 'unknown', DP, 'End year not given ("18..")', '终年未详（“18..”）'),
        ('Ahmadi ibn Sulayman', '艾哈迈迪·本·苏莱曼', '', 1849, YR, DP, '"Bari Bwana Mkuu"; start year not given ("18..")', '“巴里·布瓦纳·姆库”；起年未详（“18..”）'),
        ('Hasani Usufu', '哈萨尼·优素福', 1849, 1861, YR, PB, 'Musa\'s campaigns as inhapakho in his reign; fled when da Silva took Catamoyo (1861)', '其在位时穆萨以伊纳帕科身份征战；达席尔瓦取卡塔莫约时出走（1861年）'),
        ('Musa Muhammad Sahib', '穆萨·穆罕默德·萨希卜', 1861, 1877, YR, CT, '"Musa Quanto"; restored the sultanate and expanded it inland; died 1877', '“穆萨·宽托”；复立苏丹国并向内陆扩张；1877年卒'),
        ('Sulayman ibn Raja', '苏莱曼·本·拉贾', 1877, 1884, YR, PB, 'In the civil war after Musa\'s death', '穆萨卒后之内战中'),
        ('Husayn Ibrahimu', '侯赛因·伊卜拉欣', 1884, 1889, YR, PB, 'Usseni Ibrahimo, who besieged Sangage (enwiki "Sangage Sultanate")', '乌塞尼·伊卜拉欣莫，围攻桑加热（英文维基《桑加热苏丹国》）'),
        ('Ibrahimu ibn Sulayman', '伊卜拉欣·本·苏莱曼', 1889, 1910, YR, PB, 'Farelay (Mahamuieva), victor of the civil war (enwiki: from 1890), until the Portuguese conquest', '法雷莱（马哈穆耶瓦），内战之胜者（英文维基作1890年起），至葡萄牙征服')]:
    add(ANG, en, zh, s, e, cert, (nen + '; ' if nen else '') + 'WorldStatesmen', (nzh + '；' if nzh else '') + 'WorldStatesmen', SU, ep=ep,
        sp='unknown' if s == '' else YR)

# --- Anjouan: WorldStatesmen (dated); enwiki names no sultans: rows probable at most
for en, zh, s, e, sp, ep, nen, nzh in [
        ('Alimah III', '阿利玛三世', 1676, 1711, CA, CA, 'A queen (Halimah); the first dated ruler', '女王（哈利玛）；首位有年代之统治者'),
        ('Salim', '萨利姆', 1711, 1741, CA, YR, 'Died 1741', '1741年卒'),
        ('Saidi Ahmad', '赛义迪·艾哈迈德', 1741, 1782, YR, YR, '', ''),
        ('Abdallah I', '阿卜杜拉一世', 1782, 1788, YR, YR, 'First reign', '第一次在位'),
        ('Halimah', '哈利玛', 1788, 1792, YR, YR, 'A queen', '女王'),
        ('Abdallah I', '阿卜杜拉一世', 1792, 1796, YR, YR, 'Second reign', '第二次在位'),
        ('Alawi bin Husain', '阿拉维·本·侯赛因', 1796, 1816, YR, YR, '"Mwinye Fani"; asked Britain for help against the Malagasy raiders (1812)', '“姆维涅·法尼”；向英国求援以抗马达加斯加袭掠者（1812年）'),
        ('Abdallah II bin Alawi', '阿卜杜拉二世·本·阿拉维', 1816, 1832, YR, YR, 'First reign; Mohéli lost to Ramanetaka (1830)', '第一次在位；莫埃利为拉马内塔卡所夺（1830年）'),
        ('Ali bin Salim', '阿里·本·萨利姆', 1832, 1833, YR, YR, '', ''),
        ('Abdallah II bin Alawi', '阿卜杜拉二世·本·阿拉维', 1833, 1836, YR, YR, 'Second reign; died 1836', '第二次在位；1836年卒'),
        ('Saidi Alawi bin Abdallah', '赛义迪·阿拉维·本·阿卜杜拉', 1836, 1837, YR, YR, 'Died 1842', '1842年卒'),
        ('Salim bin Alawi', '萨利姆·本·阿拉维', 1837, 1852, YR, YR, '', ''),
        ('Saidi Abdallah bin Salim', '赛义迪·阿卜杜拉·本·萨利姆', 1852, 1886, YR, XA, 'Abdallah III; signed the French protectorate (21 April 1886); to the end of the span (1886); reigned to his death (2 February 1891)',
         '阿卜杜拉三世；签署法国保护条约（1886年4月21日）；至本时段末（1886年）；在位至卒（1891年2月2日）')]:
    add(ANJ, en, zh, s, e, PB if s >= 1741 else DP, (nen + '; ' if nen else '') + 'WorldStatesmen', (nzh + '；' if nzh else '') + 'WorldStatesmen', SU, sp=sp, ep=ep)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {KIL: [(1100, 1505, CA, XA)], ZAN: [(1856, 1890, XA, XA)], PAT: [(1600, 1821, CA, YR)], MAZ: [(1746, 1837, YR, XA)],
         ANG: [(1795, 1910, YR, YR)], ANJ: [(1676, 1886, CA, XA)]}
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    for s, e, sp, ep in SPANS[pid_]:
        A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
GM = 'gov.mon'
SWA = ('language', 'lang.swahili', 'predominant')
ARA = ('language', 'lang.arabic', 'official')
SUN = ('religion', 'rel.sunni_islam', 'official')
AT = {
    KIL: [('language', 'lang.arabic', 'official', 'Arabic of the coins, inscriptions and the chronicle', '钱币、铭文与编年史之阿拉伯语', CT),
          (*SWA, 'Swahili, the language of the town', '城中之斯瓦希里语', PB), (*SUN, 'Sunni Islam of the Shafi\'i school (Ibn Battuta)', '沙斐仪派逊尼伊斯兰教（伊本·白图泰）', CT),
          ('ethnic_group', 'eth.swahili', 'ruling', 'The "Shirazi" and Mahdali patricians of the Swahili town', '斯瓦希里城镇之“设拉子”与马赫达利贵族', PB),
          ('capital', 'place.kilwa_kisiwani', 'seat', 'Kilwa Kisiwani', '基尔瓦基斯瓦尼', CT)],
    ZAN: [(*ARA, 'Arabic of the court and the treaties', '宫廷与条约之阿拉伯语', CT), (*SWA, 'Swahili', '斯瓦希里语', CT),
          ('religion', 'rel.ibadi_islam', 'ruling', 'Ibadi Islam of the Al Bu Said dynasty', '布赛义德王朝之伊巴德派伊斯兰教', CT),
          ('religion', 'rel.sunni_islam', 'predominant', 'Sunni Islam of most of the Swahili population', '多数斯瓦希里居民之逊尼伊斯兰教', PB),
          ('ethnic_group', 'eth.arab', 'ruling', 'The Omani Arab elite', '阿曼阿拉伯精英', CT),
          ('capital', 'place.stone_town', 'seat', 'Zanzibar Town (Stone Town)', '桑给巴尔城（石头城）', CT)],
    PAT: [(*SWA, 'Swahili of the Kiamu dialect, the language of the Utendi wa Tambuka', '基阿穆方言之斯瓦希里语，《坦布卡之歌》之语', CT),
          ('language', 'lang.arabic', 'liturgical', 'Arabic of the chronicle and the scholars', '编年史与学者之阿拉伯语', PB), (*SUN, 'Sunni Islam', '逊尼伊斯兰教', CT),
          ('ethnic_group', 'eth.swahili', 'ruling', 'The Nabahani and the patrician lineages of Pate', '纳巴哈尼与帕泰之贵族世系', PB),
          ('capital', 'place.pate', 'seat', 'Pate town', '帕泰镇', CT)],
    MAZ: [(*ARA, 'Arabic of the Mazrui governors', '马兹鲁伊长官之阿拉伯语', PB), (*SWA, 'Swahili of Mombasa\'s Twelve Nations', '蒙巴萨十二族之斯瓦希里语', CT),
          ('religion', 'rel.sunni_islam', 'predominant', 'Sunni Islam of the Swahili population', '斯瓦希里居民之逊尼伊斯兰教', PB),
          ('ethnic_group', 'eth.arab', 'ruling', 'The Mazrui, an Omani Arab clan', '马兹鲁伊，阿曼阿拉伯氏族', CT),
          ('capital', 'place.mombasa', 'seat', 'Mombasa, from Fort Jesus', '蒙巴萨，驻耶稣堡', CT)],
    ANG: [('language', 'lang.swahili', 'official', 'Swahili and the Koti of Angoche', '斯瓦希里语与安戈谢之科蒂语', PB), (*SUN, 'Sunni Islam of the Qadiriyya and Shadhiliyya', '卡迪里耶与沙兹利耶之逊尼伊斯兰教', PB),
          ('ethnic_group', 'eth.swahili', 'ruling', 'The inhapakho families of Swahili and Makua descent', '斯瓦希里与马库阿血统之伊纳帕科诸家族', PB),
          ('ethnic_group', 'eth.makua', 'predominant', 'The Makua and Lomwe of the mainland', '大陆之马库阿人与洛姆韦人', PB),
          ('capital', 'place.angoche', 'seat', 'The Angoche islands (Catamoyo)', '安戈谢诸岛（卡塔莫约）', PB)],
    ANJ: [('language', 'lang.comorian', 'predominant', 'Comorian (Shindzuani)', '科摩罗语（恩祖瓦尼方言）', CT), ('language', 'lang.arabic', 'official', 'Arabic of the court and correspondence', '宫廷与书信之阿拉伯语', PB),
          (*SUN, 'Sunni Islam of the Shafi\'i school', '沙斐仪派逊尼伊斯兰教', CT), ('ethnic_group', 'eth.comorian', 'ruling', 'The Arab-Shirazi ruling lineages of Anjouan', '昂儒昂之阿拉伯—设拉子统治世系', PB)]}
for pid_, rows_ in AT.items():
    for attr, val, role, nen, nzh, cert in rows_:
        AS(pid_, attr, val, role, nen, nzh, cert=cert)
for pid_, s, e, sp, ep, nen, nzh in [(KIL, 1100, 1479, CA, YR, 'Sultans of the Shirazi and Mahdali houses with viziers and emirs', '设拉子与马赫达利家族之苏丹，设维齐尔与埃米尔'),
                                     (ZAN, 1856, 1890, XA, XA, 'Sultans of the Al Bu Said with their council', '布赛义德苏丹及其议会'),
                                     (PAT, 1600, 1821, CA, YR, 'Nabahani sultans (mfalume) with the council of the leading lineages', '纳巴哈尼苏丹（姆法卢梅），设首要世系之议会'),
                                     (MAZ, 1746, 1837, YR, XA, 'Hereditary Mazrui governors (liwali) with the Twelve Nations\' elders', '世袭马兹鲁伊长官（利瓦利），设十二族长老'),
                                     (ANG, 1795, 1910, YR, YR, 'Sultans alternating between the inhapakho families, with a wazir', '苏丹于伊纳帕科诸家族间轮替，设瓦齐尔'),
                                     (ANJ, 1676, 1886, CA, XA, 'Sultans with the council of the ruling lineages', '设统治世系议会之苏丹')]:
    A(pid_, 'government_type', GM, '', s, e, nen, nzh, cert=CT if pid_ == ZAN else PB, sp=sp, ep=ep)
A(KIL, 'government_type', 'gov.mon.dual', '', 1479, 1505, 'Emirs (Muhammad Kiwabi, Ibrahim) who made and unmade the sultans or ruled in an absent prince\'s name (D2 a)',
  '埃米尔（穆罕默德·基瓦比、易卜拉欣）废立苏丹或以缺席王子之名统治（D2 a）', cert=PB, primary=F, ep=XA)
A(ANJ, 'capital', 'place.domoni', 'seat', 1676, 1796, 'Domoni (WorldStatesmen: "Domoni 16..–179.")', '多莫尼（WorldStatesmen：“多莫尼16..—179.”）', cert=PB, sp=CA)
A(ANJ, 'capital', 'place.mutsamudu', 'seat', 1796, 1886, 'Mutsamudu', '穆察穆杜', cert=PB, ep=XA)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (KIL, 'alternative', 'Quíloa', '基洛阿', 1100, 1505, 'The Portuguese name', '葡萄牙语之称'),
        (ZAN, 'alternative', 'Zanzibar Sultanate', '桑给巴尔苏丹国', 1856, 1890, 'enwiki', '英文维基'),
        (PAT, 'alternative', 'Pate Sultanate', '帕泰苏丹国', 1600, 1821, 'enwiki ("Pate Island")', '英文维基（《帕泰岛》）'),
        (PAT, 'alternative', 'Nabahani Sultanate', '纳巴哈尼苏丹国', 1600, 1821, 'After its ruling house', '以其统治家族名之'),
        (MAZ, 'alternative', 'Mvita', '姆维塔', 1746, 1837, 'The Swahili name of Mombasa (WorldStatesmen)', '蒙巴萨之斯瓦希里语名（WorldStatesmen）'),
        (ANG, 'alternative', 'Angoshe', '安戈谢', 1795, 1910, 'WorldStatesmen', 'WorldStatesmen'),
        (ANJ, 'alternative', 'Ndzuwani', '恩祖瓦尼', 1676, 1886, 'The Comorian name', '科摩罗语名'),
        (ANJ, 'alternative', 'Johanna', '乔安娜', 1676, 1886, 'The name used by English ships', '英国船只所用之名')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²); no usable Cliopatria layer
def MS(sid, a, ay, aen, azh, p, py, pen, pzh, asrc):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method='estimate', area_source=asrc, area_certainty=DP,
                  population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=asrc, population_certainty=DP,
                  note_en=f'Area: about {a:g} thousand km² ({aen}; no usable Cliopatria layer). Population: about {p:g} million ({pen}; rough estimate).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}；Cliopatria无可用图层）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=asrc)
NF = ('no figure', '无数字')
SAME = ('the same', '疆土同前')
MEAS = {
    KIL: [(1, 1130, 'Kilwa island and its mainland shore', '基尔瓦岛及其对岸', 0.01, 1130, *NF),
          (5, 1220, 'Kilwa, Mafia and the towns held to Sofala (the land area of the towns, not the sea between)', '基尔瓦、马菲亚及远至索法拉之所辖城镇（城镇之陆地面积，不含其间海域）', 0.05, 1220, *NF),
          (6, 1310, 'Kilwa and its dependent towns from Mafia to Sofala', '基尔瓦及自马菲亚至索法拉之附属城镇', 0.06, 1310, 'Kilwa town perhaps 10,000–20,000', '基尔瓦城或一万至二万'),
          (6, 1400, *SAME, 0.06, 1400, *NF),
          (3, 1490, 'Kilwa and the towns still loyal, as the governors broke away', '基尔瓦及仍效忠之城镇，诸长官相继自立', 0.04, 1490, 'Kilwa about 12,000 (Portuguese estimates)', '基尔瓦约一万二千（葡萄牙估计）')],
    ZAN: [(30, 1860, 'Zanzibar, Pemba and the coastal strip from Mogadishu to Cape Delgado', '桑给巴尔、奔巴及自摩加迪沙至德尔加杜角之沿海地带', 0.4, 1860, 'the islands about 300,000 with the coast', '诸岛约三十万，连同海岸'),
          (20, 1880, 'the islands and the coastal strip before the partition of 1886', '1886年瓜分前之诸岛与沿海地带', 0.45, 1880, *NF)],
    PAT: [(3, 1650, 'Pate island, Manda and the mainland shore', '帕泰岛、曼达与大陆沿岸', 0.03, 1650, *NF),
          (5, 1720, 'the Lamu archipelago with Lamu and the mainland coast', '拉穆群岛连同拉穆与大陆海岸', 0.05, 1720, 'Pate town perhaps 7,000', '帕泰城或七千'),
          (3, 1800, 'Pate island and the mainland shore, without Lamu after 1813', '帕泰岛与大陆沿岸，1813年后不含拉穆', 0.03, 1800, *NF)],
    MAZ: [(6, 1760, 'Mombasa, Pemba and the coast near Mombasa', '蒙巴萨、奔巴及其附近海岸', 0.06, 1760, *NF),
          (10, 1800, 'Mombasa, Pemba and the coast from Malindi to Pangani', '蒙巴萨、奔巴及自马林迪至潘加尼之海岸', 0.08, 1800, *NF),
          (3, 1830, 'Mombasa island and the nearby coast after the loss of Pemba', '失奔巴后之蒙巴萨岛及附近海岸', 0.04, 1830, *NF)],
    ANG: [(5, 1820, 'the Angoche islands and the coast', '安戈谢诸岛与海岸', 0.05, 1820, *NF),
          (25, 1870, 'the coast from the Licungo to Mozambique Island and about 100 miles inland', '自利昆戈河至莫桑比克岛之海岸及内陆约百英里', 0.2, 1870, *NF),
          (15, 1895, 'the divided sultanate during the civil war', '内战中之分裂苏丹国', 0.15, 1895, *NF)],
    ANJ: [(0.6, 1700, 'Anjouan (424 km²) with Mohéli (211 km²)', '昂儒昂（424平方公里）连同莫埃利（211平方公里）', 0.03, 1700, *NF),
          (0.6, 1770, *SAME, 0.03, 1770, *NF),
          (0.6, 1810, 'Anjouan with Mohéli until 1830', '1830年前昂儒昂连同莫埃利', 0.03, 1810, *NF),
          (0.4, 1860, 'Anjouan alone', '仅昂儒昂', 0.03, 1860, *NF)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = OLD + NEWP
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[5] <= e, (sid, s, e, v[1], v[5])
        MS(sid, *v, asrc=SRC[pid_]); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
ev('Kilwa\'s conquest of Sofala', '基尔瓦征服索法拉', 'evt.annexation', 1170, 1170, [(KIL, 'party', '')],
   'Sultan Suleiman ibn al-Hassan wrested Sofala, the outlet of the gold of the Zimbabwe plateau, from Mogadishu\'s merchants, and brought Pemba and Zanzibar under Kilwa (chronicle tradition).',
   '苏丹苏莱曼·本·哈桑自摩加迪沙商人手中夺取津巴布韦高原黄金之出口索法拉，并使奔巴与桑给巴尔归属基尔瓦（编年史传说）。', SRC[KIL], certainty=DP, start_precision=CA, end_precision=CA)
ev('Mahdali seizure of the Kilwa throne', '马赫达利家族夺取基尔瓦王位', 'evt.coup', 1277, 1277, [(KIL, 'party', '')],
   'Al-Hassan ibn Talut, of a line of Yemeni sayyids from Tumbatu, "seized power by force" and founded the Mahdali dynasty of Kilwa.',
   '出自通巴图之也门赛义德一系之哈桑·本·塔卢特“以武力夺权”，建立基尔瓦之马赫达利王朝。', SRC[KIL], certainty=PB, start_precision=CA, end_precision=CA)
ev('Vasco da Gama\'s tribute from Kilwa', '瓦斯科·达伽马向基尔瓦强征贡赋', 'evt.treaty', 1502, 1502, [(KIL, 'affected', ''), (POR, 'party', '')],
   'The Fourth Portuguese India Armada under Vasco da Gama brought its guns to bear on Kilwa and extorted a sizeable yearly tribute from Emir Ibrahim.',
   '瓦斯科·达伽马所率第四次葡萄牙印度舰队以炮威逼基尔瓦，向埃米尔易卜拉欣勒索大笔年贡。', SRC[KIL])
ev('Almeida\'s capture of Kilwa', '阿尔梅达攻取基尔瓦', 'evt.invasion', 1505, 1505, [(KIL, 'affected', EN_), (POR, 'party', '')],
   'Francisco de Almeida landed about 500 soldiers at Kilwa (24–25 July 1505), drove out Emir Ibrahim, built Fort Santiago and installed Muhammad Arcone as a Portuguese vassal sultan.',
   '弗朗西斯科·德·阿尔梅达于基尔瓦登陆约五百士兵（1505年7月24—25日），逐埃米尔易卜拉欣，筑圣地亚哥堡，立穆罕默德·阿尔科内为葡萄牙附庸苏丹。', X2(SRC[KIL], WTZ), place_id='place.kilwa_kisiwani')
ev('Canning Award', '坎宁裁决', 'evt.treaty', 1861, 1861, [(ZAN, 'party', ''), ('P01015', 'party', ''), (UK, 'party', '')],
   'The Viceroy of India, Lord Canning, settled the dispute between Majid and Thuwaini (2 April 1861): Zanzibar was separated from Muscat, its sultan to pay an annual subsidy to Muscat.',
   '印度总督坎宁勋爵裁决马吉德与苏韦尼之争（1861年4月2日）：桑给巴尔与马斯喀特分离，其苏丹每年向马斯喀特支付津贴。', SRC[ZAN])
ev('Anglo-Zanzibari treaty of 1873', '1873年英国—桑给巴尔条约', 'evt.treaty', 1873, 1873, [(ZAN, 'party', ''), (UK, 'party', '')],
   'Under the threat of a naval blockade (Frere mission), Sultan Barghash signed a treaty with Britain forbidding the import and export of slaves (5 July 1873); the Zanzibar slave market was closed.',
   '在海上封锁威胁下（弗里尔使团），苏丹巴尔加什与英国签约禁止奴隶输入与输出（1873年7月5日）；桑给巴尔奴隶市场关闭。', SRC[ZAN])
ev('Anglo-German agreement on Zanzibar (1886)', '1886年英德关于桑给巴尔之协定', 'evt.treaty', 1886, 1886, [(ZAN, 'affected', ''), (UK, 'party', ''), (GER, 'party', '')],
   'Britain and Germany limited the sultan\'s mainland dominions to a ten-mile coastal strip and divided the interior into their spheres (October–November 1886).',
   '英国与德国将苏丹之大陆领地限于沿海十英里之地带，并将内陆划为其势力范围（1886年10—11月）。', SRC[ZAN])
ev('Heligoland–Zanzibar Treaty', '赫尔戈兰—桑给巴尔条约', 'evt.treaty', 1890, 1890, [(ZAN, 'affected', EN_), (UK, 'party', ''), (GER, 'party', '')],
   'Germany recognised a British protectorate over Zanzibar and Pemba in exchange for Heligoland (1 July 1890); Sultan Ali bin Said had accepted British protection on 14 June, and the protectorate was proclaimed on 7 November 1890.',
   '德国承认英国对桑给巴尔与奔巴之保护以换取赫尔戈兰（1890年7月1日）；苏丹阿里·本·赛义德已于6月14日接受英国保护，保护国于1890年11月7日宣布。', SRC[ZAN], wikidata='Q705537', certainty=CT)
ev('Battle of Shela', '谢拉之战', 'evt.battle', 1812, 1813, [(PAT, 'party', ''), (MAZ, 'party', '')],
   'An army of Pate and its Mazrui allies of Mombasa landed at Shela to subject Lamu and was destroyed; Lamu then called in the Omani sultan, who built its fort.',
   '帕泰及其蒙巴萨马兹鲁伊盟军于谢拉登陆欲征服拉穆，全军覆没；拉穆随后召阿曼苏丹，后者为之筑堡。', X2(PTSRC, MZSRC), wikidata='Q17110449', certainty=PB, start_precision=YR, end_precision=YR)
ev('Omani suzerainty over Pate', '阿曼对帕泰之宗主权', 'evt.annexation', 1821, 1821, [(PAT, 'affected', EN_), (OMA, 'party', '')],
   'After the defeat at Shela and the succession disputes, Pate came under the suzerainty of Said bin Sultan, whose forces and the Mazrui set up its sultans in turn in the 1820s.',
   '谢拉之败与继承纷争后，帕泰归赛义德·本·苏丹宗主，19世纪20年代其军与马兹鲁伊轮番拥立帕泰苏丹。', PTSRC, certainty=DP)
ev('Mazrui break with the Al Bu Said', '马兹鲁伊与布赛义德决裂', 'evt.independence', 1746, 1746, [(MAZ, 'party', ST_), (OMA, 'affected', '')],
   'After the murder of the governor Muhammad ibn Uthman by agents of Ahmad bin Said, his brother \'Ali ibn Uthman took Fort Jesus and ruled Mombasa without recognising the Al Bu Said.',
   '长官穆罕默德·本·奥斯曼为艾哈迈德·本·赛义德之人所杀后，其弟阿里·本·奥斯曼据耶稣堡，统治蒙巴萨而不承认布赛义德。', MZSRC)
ev('Owen\'s protectorate over Mombasa', '欧文对蒙巴萨之保护', 'evt.treaty', 1824, 1826, [(MAZ, 'party', ''), (UK, 'party', '')],
   'Captain William Owen of HMS Leven took Mombasa under British protection (8 February 1824) and left officers in Fort Jesus; London disavowed the arrangement, which ended on 25 July 1826.',
   '英舰利文号之威廉·欧文上校将蒙巴萨置于英国保护之下（1824年2月8日）并留军官驻耶稣堡；伦敦否认此安排，1826年7月25日终止。', X2(MZSRC, QDL), certainty=CT)
ev('Omani capture of Fort Jesus (1837)', '阿曼攻取耶稣堡（1837年）', 'evt.siege', 1837, 1837, [(MAZ, 'affected', EN_), (OMA, 'party', '')],
   'Exploiting a Mazrui succession quarrel, Said bin Sultan\'s forces took Fort Jesus (24 June 1837) and deported the leading Mazrui to Bandar Abbas.',
   '赛义德·本·苏丹之军利用马兹鲁伊继承之争攻取耶稣堡（1837年6月24日），并将马兹鲁伊首领放逐至阿巴斯港。', MZSRC)
ev('Da Silva capture of Catamoyo', '达席尔瓦攻占卡塔莫约', 'evt.invasion', 1861, 1861, [(ANG, 'affected', '')],
   'João Bonifácio da Silva, master of the prazo of Maganja da Costa, entered the sultan\'s seat on Catamoyo island with limited Portuguese help and handed it to Portugal; Musa Quanto soon restored the sultanate.',
   '马甘贾达科斯塔普拉佐之主若昂·博尼法西奥·达席尔瓦在葡萄牙有限协助下攻入卡塔莫约岛之苏丹驻地并交予葡萄牙；穆萨·宽托旋即复立苏丹国。', AGSRC, place_id='place.angoche')
ev('Portuguese conquest of Angoche', '葡萄牙征服安戈谢', 'evt.invasion', 1910, 1910, [(ANG, 'affected', EN_), (PORR, 'party', '')],
   'A well-equipped Portuguese expedition conquered the Angoche Sultanate and deposed Farelay (1910).',
   '装备精良之葡萄牙远征军征服安戈谢苏丹国并废法雷莱（1910年）。', AGSRC, place_id='place.angoche')
ev('Secession of Mohéli', '莫埃利之分离', 'evt.independence', 1830, 1830, [(ANJ, 'affected', '')],
   'Malagasy migrants under Ramanetaka took Mohéli, until then subject to Anjouan, and made it a separate sultanate.',
   '拉马内塔卡所率马达加斯加移民夺取此前属昂儒昂之莫埃利，自立苏丹国。', AJSRC)
ev('French protectorate over Anjouan', '法国对昂儒昂之保护', 'evt.treaty', 1886, 1886, [(ANJ, 'affected', EN_), ('P01033', 'party', '')],
   'Sultan Abdallah III accepted a French protectorate (21 April 1886); the first French resident, Théodore Troupel, took up his post at Mutsamudu on 2 August 1886.',
   '苏丹阿卜杜拉三世接受法国保护（1886年4月21日）；首任法国驻扎官特奥多尔·特鲁佩尔于1886年8月2日在穆察穆杜就任。', AJSRC, place_id='place.mutsamudu')

# ------------------------------------------------------------------ 9. records (exclusions.csv): the tests of C009, C010, C027, C036, C062 and C066 (D7 a)
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id='reg.east_africa', outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S327)', reason_zh=rzh + '（S327）'))
X('Mombasa before 1593 and the Kingdom of Malindi (c. 1100–1593)', '1593年以前之蒙巴萨与马林迪王国（约1100—1593年）', 1100, 1593, CA, XA, 'i4', KIL, X2(W, MBW, WKE, KLW),
  'Tested under R1 and on I4 (S322 C009; S327 D7 a). Mombasa (Mvita) broke from Kilwa about 1502, was sacked by the Portuguese (1505, 1528, 1589) and '
  'under Ottoman suzerainty in 1585–1588; Malindi allied with Portugal from 1498. Either may have held other towns (a nephew of the Mombasa ruler in '
  'Pemba and Zanzibar, 1522), but no list of their rulers exists in enwiki, WorldStatesmen or rulers.org, and the Portuguese accounts read speak of '
  '"the king" of each town without a succession that can be checked: no two successive rulers are named in a record of their time. From 1593 the '
  'Portuguese installed the Malindi house at Mombasa under the captain of Fort Jesus (V1)',
  '依R1及I4检验（S322 C009；S327 D7 a）。蒙巴萨（姆维塔）约1502年脱离基尔瓦，屡为葡萄牙所掠（1505、1528、1589年），1585—1588年受奥斯曼宗主权；马林迪自1498年与葡萄牙结盟。'
  '两者或曾控有他城（1522年蒙巴萨统治者之侄据奔巴与桑给巴尔），然英文维基、WorldStatesmen与rulers.org皆无其统治者之表，所读葡萄牙记述仅言各城之“国王”，无可核之继承：无同时代记载'
  '载有两位相继之统治者。1593年起葡萄牙于耶稣堡长官之下立马林迪家族于蒙巴萨（V1）')
X('Sofala and Mafia under Kilwa (c. 1170–1505)', '基尔瓦治下之索法拉与马菲亚（约1170—1505年）', 1170, 1505, CA, XA, 'i1', KIL, X2(W, KLW),
  'Tested under R1 (S322 C009; S327 D7 a). Mafia was ruled by princes of the Kilwa house from the founding, and Sofala by governors of Kilwa from its '
  'conquest; Sheikh Isuf of Sofala broke away after Emir Ibrahim\'s coup, signed with the Portuguese (1502) and admitted their fort (1505), so '
  'Sofala\'s brief independence ended at once under Portuguese protection. Offices of Kilwa (I1)',
  '依R1检验（S322 C009；S327 D7 a）。马菲亚自建国起由基尔瓦王族统治，索法拉自被征服起由基尔瓦长官治理；埃米尔易卜拉欣政变后索法拉谢赫伊苏夫自立，与葡萄牙订约（1502年）并允其筑堡'
  '（1505年），故索法拉短暂之独立旋即于葡萄牙保护下终止。为基尔瓦之官署（I1）')
X('Other Swahili towns, with Pemba, Zanzibar under the Mwinyi Mkuu, Tumbatu and the later Kilwa Kisiwani (c. 1100–1890)',
  '其他斯瓦希里城镇，连同奔巴、姆维尼·姆库治下之桑给巴尔、通巴图与后期之基尔瓦基斯瓦尼（约1100—1890年）', 1100, 1890, CA, YR, 'filter', KIL, X2(W, PTW, WTZ, WKE),
  'Below F3 under R1 a (S322 C010 and C009; S327 D7 a): Lamu, Siyu, Faza, Manda, Ungwana, Barawa, Merca, Kismayo, Mtwapa, Vumba Kuu and the other '
  'towns each ruled a town and its hinterland, most under Pate, Mombasa, Kilwa, Portugal or Oman for long periods (Siyu held out against Zanzibar '
  'until 1863, Lamu called in Oman after 1813); Pemba (Portuguese 1525–1606, then Malindi and Oman, its diwani under Omani governors), the Mwinyi '
  'Mkuu of Zanzibar island (from c. 1653, under Oman from 1698) and Tumbatu held no other towns; the sultans of Kilwa Kisiwani after 1512 (under '
  'Portuguese suzerainty 1597–1680, an Omani protectorate from 1784, conquered by Zanzibar 1842) ruled only their island',
  '依R1 a不符F3（S322 C010与C009；S327 D7 a）：拉穆、西尤、法扎、曼达、温瓜纳、巴拉韦、马尔卡、基斯马尤、姆特瓦帕、武姆巴库及其他城镇各治一城及其腹地，多长期受帕泰、蒙巴萨、基尔瓦、'
  '葡萄牙或阿曼控制（西尤抗桑给巴尔至1863年，拉穆1813年后召阿曼）；奔巴（1525—1606年属葡萄牙，后属马林迪与阿曼，其迪瓦尼受阿曼长官节制）、桑给巴尔岛之姆维尼·姆库（约1653年起，'
  '1698年起受阿曼统治）与通巴图未控他城；1512年后之基尔瓦基斯瓦尼苏丹（1597—1680年受葡萄牙宗主权，1784年起为阿曼保护地，1842年为桑给巴尔所征服）仅治本岛')
X('Mohéli, Mayotte and the sultanates of Grande Comore (c. 1500–1912)', '莫埃利、马约特与大科摩罗诸苏丹国（约1500—1912年）', 1500, 1912, CA, XA, 'filter', ANJ, X2(W, CMW, WCO),
  'Below F3 under R1 a (S322 C027; S327 D7 a): Mohéli was subject to Anjouan until Ramanetaka\'s Malagasy took it (1830) and then ruled only its own '
  'island until the French protectorate (26 April 1886), with a French regent in 1868–1871; Mayotte was contested by Anjouan and Madagascar and sold '
  'to France by Andriantsoly (1841); the ten or so sultanates of Grande Comore (Itsandra, Mitsamihuli, Mbadjini, Hambuu, Washili and the others) '
  'each held a district of the island',
  '依R1 a不符F3（S322 C027；S327 D7 a）：莫埃利在拉马内塔卡之马达加斯加人夺取（1830年）前属昂儒昂，此后至法国保护（1886年4月26日）仅治本岛，1868—1871年有法国摄政；马约特为昂儒昂与'
  '马达加斯加所争，1841年由安德里安措利售予法国；大科摩罗之约十个苏丹国（伊灿德拉、米察米乌利、姆巴吉尼、汉布乌、瓦希利等）各治岛上一区')
X('Sultanate of Bambao (to 1886)', '班巴奥苏丹国（至1886年）', 1500, 1886, CA, XA, 'i4', ANJ, X2(W, CMW, WCO),
  'Tested under R1 and on I4 (S322 C027; S327 D7 a). The sultans of Bambao at Iconi, some with the paramount style tibe, are listed undated in '
  'WorldStatesmen before Saidi Ali, who united Grande Comore as the "state of Ngazidja" in 1886 and accepted the French protectorate the same year '
  '(24 June 1886): the unification did not outlast the protectorate, and no two successive rulers are dated in a record of their time',
  '依R1及I4检验（S322 C027；S327 D7 a）。伊科尼之班巴奥苏丹，部分有最高称号提贝，WorldStatesmen所列于赛义迪·阿里以前皆无年代；赛义迪·阿里于1886年统一大科摩罗为“恩加济贾国”，'
  '同年（1886年6月24日）接受法国保护：统一未能先于保护而存续，且无同时代记载载有两位有年代之相继统治者')
X('Sheikhdoms of Sancul and Quitangonha (c. 1750–1910)', '桑库尔与基坦贡亚谢赫国（约1750—1910年）', 1750, 1910, CA, YR, 'filter', ANG, X2(W, AGW, WMZ),
  'Below F3 under R1 a (S322 C036; S327 D7 a): the Swahili-Makua sheikhdoms of the mainland opposite Mozambique Island (Quitangonha before 1750, '
  'Sancul from 1753; WorldStatesmen lists their sheikhs from c. 1775 and 1797) each held a stretch of coast with its Makua hinterland, beside the '
  'Portuguese capital, until the Portuguese extinguished them (1906, 1910)',
  '依R1 a不符F3（S322 C036；S327 D7 a）：莫桑比克岛对岸大陆之斯瓦希里—马库阿谢赫国（基坦贡亚始于1750年前，桑库尔始于1753年；WorldStatesmen列其谢赫自约1775年与1797年起），各据'
  '一段海岸及其马库阿腹地，邻葡萄牙首府，至葡萄牙灭之（1906、1910年）')
X('Sangage Sultanate (c. 1650–1913)', '桑加热苏丹国（约1650—1913年）', 1650, 1913, CA, XA, 'i4', ANG, X2(W, AGW),
  'Tested under R1 and on I4 (S322 C036; S327 D7 a). Founded by Shirazi clans from Mozambique Island in the mid-1600s, Sangage held the chiefs of '
  'Mogincual and Mpamella as vassals and rivalled Angoche in the slave trade, until Portugal imposed a garrison and the title of regidor and '
  'conquered it (1913). enwiki names one sultan (Musa Ibrahimo Phiri, 1904–1912) and WorldStatesmen lists none: no two successive rulers are named '
  'in a record of their time',
  '依R1及I4检验（S322 C036；S327 D7 a）。17世纪中叶由来自莫桑比克岛之设拉子氏族建立，以莫金夸尔与姆帕梅拉之酋长为附庸，与安戈谢争夺奴隶贸易，至葡萄牙驻军、授雷吉多尔之衔并征服之'
  '（1913年）。英文维基仅载一位苏丹（穆萨·伊卜拉欣莫·菲里，1904—1912年），WorldStatesmen未列：无同时代记载载有两位相继之统治者')
X('Sultanate of Witu (1858–1890)', '维图苏丹国（1858—1890年）', 1858, 1890, YR, XA, 'i4', PAT, X2(W, PTW, WKE),
  'Tested on I1–I4 and under R4 (S322 C062; S327 D7 a). Ahmad Simba of the Pate house set up a sultanate at Witu on the mainland (1858) that held '
  'the forest country behind Lamu and sheltered runaway slaves against Zanzibar. Germany declared a protectorate (27 May 1885) with the Denhardt '
  'brothers as residents and first acted on it in the Anglo-German agreement of 1886, which fixed Witu\'s coast and Zanzibar\'s ten-mile strip '
  'without the sultan (R4, the S326 reading of a boundary treaty with a third power); before then Ahmad Simba (1858–1888) is its only ruler, and '
  'his predecessors at Siyu and Pate belong to the Pate house. One ruler before the end, as the Gadabuursi (X1431). Adding Witu for 1858–1890 '
  '(reading the German protectorate as not acted on before the British) is the alternative (D7 b)',
  '依I1—I4及R4检验（S322 C062；S327 D7 a）。帕泰家族之艾哈迈德·辛巴于大陆维图建立苏丹国（1858年），据拉穆后方之林地，庇护逃奴以抗桑给巴尔。德国宣布保护（1885年5月27日），以登哈特'
  '兄弟为驻扎官，首次据之行事为1886年英德协定，未经苏丹而定维图之海岸与桑给巴尔之十英里地带（R4，S326关于与第三国之边界条约之解读）；此前其唯一统治者为艾哈迈德·辛巴（1858—1888年），'
  '其在西尤与帕泰之先辈属帕泰家族。止时仅一位统治者，如加达布尔西（X1431）。将维图作1858—1890年增补（视德国保护于英国以前未施行）为备选（D7 b）')
X('Independent Sultanate of Zanzibar (10 December 1963 – 12 January 1964)', '桑给巴尔独立苏丹国（1963年12月10日—1964年1月12日）', 1963, 1964, XA, XA, 'i3', ZAN,
  X2(W, ZNW, WTZ),
  'Tested under I3 (S322 C066; S327 D7 a). The protectorate ended on 10 December 1963 and the sultanate of Jamshid bin Abdullah was recognised and '
  'admitted to the United Nations, but it held its territory as an independent state for about a month before the revolution of 12 January 1964 '
  '(I3: under about a year; the Mali Federation precedent, S308). The protectorate years (1890–1963) are an administration (W10, A0748)',
  '依I3检验（S322 C066；S327 D7 a）。保护国于1963年12月10日终止，贾姆希德·本·阿卜杜拉之苏丹国获承认并加入联合国，然作为独立国家据有领土约一月即遇1964年1月12日革命（I3：不足约'
  '一年；马里联邦先例，S308）。保护国时期（1890—1963年）为行政实体（W10，A0748）')

# ------------------------------------------------------------------ 10. relations
for a_, b_, t_, s_, e_, c_, nen, nzh in [
        (MAZ, OMA, 'split_from', '1746', '', PB, 'The Mazrui governor of Mombasa refused to recognise the Al Bu Said', '蒙巴萨之马兹鲁伊长官拒认布赛义德')]:
    d.add_relation(a_, b_, t_, start=s_, end=e_, certainty=c_, source=SRC[a_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. administrations (W10)
AD = []
AD.append(d.add_administration(name_en='Portuguese Mozambique (1505–1975)', name_zh='葡属莫桑比克（1505—1975年）',
    type='colony', start=1505, end=1975, start_precision=XA, end_precision=XA, admin_polity_ids=X2(POR, PORR), native_polity_id='', present_day_codes='MOZ',
    wikidata='Q889394', certainty=CT, source=X2(W, KLW, AGW, WMZ),
    note_en='W10 (S327): Portugal\'s East African possessions, from the forts at Sofala and Kilwa (1505) and Mozambique Island (1507), through the '
            'captaincy of Mozambique and Sofala, the Zambezi prazos and the companies of Mozambique and Niassa, to the colony and overseas province '
            'and independence (25 June 1975). The northern coast was Portuguese at Kilwa (1505–1512) and Mombasa (1593–1698, 1728–1729); the '
            'native states it absorbed (Angoche 1910, the sheikhdoms 1906–1913, the Gaza and Shona states) are treated in their batches.',
    note_zh='W10（S327）：葡萄牙之东非属地，始于索法拉与基尔瓦之堡（1505年）及莫桑比克岛（1507年），历莫桑比克与索法拉总督辖区、赞比西河普拉佐、莫桑比克公司与尼亚萨公司，至殖民地与海外'
            '省及独立（1975年6月25日）。北部海岸之基尔瓦（1505—1512年）与蒙巴萨（1593—1698年、1728—1729年）曾属葡萄牙；其所并之当地诸国（安戈谢1910年，诸谢赫国1906—1913年，加扎与'
            '绍纳诸国）于各自批次处理。'))
AD.append(d.add_administration(name_en='Zanzibar Protectorate (1890–1963)', name_zh='桑给巴尔保护国（1890—1963年）',
    type='protectorate', start=1890, end=1963, start_precision=XA, end_precision=XA, admin_polity_ids=UK, native_polity_id=ZAN, present_day_codes='TZA;KEN',
    certainty=CT, source=X2(W, ZNW, WTZ),
    note_en='W10 (S327): the British protectorate over the Sultanate of Zanzibar, from the agreement of 14 June 1890 and the proclamation of 7 November '
            '1890 to its end on 10 December 1963; a British first minister from 1891, the war of 27 August 1896 that installed Hamud bin Muhammad, and '
            'a resident under the Colonial Office from 1913. The mainland strip was administered by the British East Africa Company (1888) and the '
            'Kenya protectorate (1895–1963); Witu was added in 1890.',
    note_zh='W10（S327）：英国对桑给巴尔苏丹国之保护，始于1890年6月14日之协定与1890年11月7日之宣布，至1963年12月10日终止；1891年起设英国首席大臣，1896年8月27日之战立哈穆德·本·'
            '穆罕默德，1913年起由殖民部之驻扎官管辖。大陆沿海地带先后由英属东非公司（1888年）与肯尼亚保护地（1895—1963年）管理；维图于1890年并入。'))
AD.append(d.add_administration(name_en='French Comoros (1841–1975)', name_zh='法属科摩罗（1841—1975年）',
    type='colony', start=1841, end=1975, start_precision=XA, end_precision=XA, admin_polity_ids=X2(*FRA), native_polity_id='', present_day_codes='COM',
    certainty=CT, source=X2(W, CMW, WCO),
    note_en='W10 (S327): France\'s Comorian possessions, from the purchase of Mayotte (25 April 1841) and the protectorates over Anjouan, Mohéli and '
            'Grande Comore (April–June 1886), administered from Mayotte, a dependency of Madagascar from 1908, annexed in 1912, the Territory of the '
            'Comoros from 1946–1947, until the declaration of independence of 6 July 1975 (Mayotte remained French). The protected sultanates ended '
            'under R4 (Anjouan 1886).',
    note_zh='W10（S327）：法国之科摩罗属地，始于购得马约特（1841年4月25日）及对昂儒昂、莫埃利与大科摩罗之保护（1886年4—6月），由马约特管辖，1908年起附属马达加斯加，1912年并吞，'
            '1946—1947年起为科摩罗领地，至1975年7月6日宣布独立（马约特仍属法国）。受保护诸苏丹国依R4终止（昂儒昂1886年）。'))

# ------------------------------------------------------------------ 12. flags (§7c): none attested (see s327_flag_check.py)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
TRADE = g('B', 'Indian Ocean trade in ivory, gold and cloth.', '印度洋之象牙、黄金与布匹贸易。')
CORAL = g('B', 'Coral-stone mosques and houses; ocean-going dhows.', '珊瑚石清真寺与宅第；远洋独桅帆船。')
ISL = g('B', 'Islamic learning and Swahili literature.', '伊斯兰学术与斯瓦希里文学。')
SLV = g('D', 'Slave trading and slave labour.', '奴隶贸易与奴隶劳动。')
TOWN = g('C', 'Sultan with a council of the patrician lineages.', '设贵族世系议会之苏丹。')
FORT = g('C', 'Fort Jesus and its guns.', '耶稣堡及其火炮。')
HGOV = g('C', 'Hereditary governors with the Twelve Nations.', '世袭长官与十二族。')
RT = {
  KIL: [CC(g('C', 'Island trade; the first local coinage.', '岛屿贸易；最早之本地铸币。'), L('little known.', '所知甚少。'), L('chronicle tradition only.', '仅有编年史传说。'),
           g('C', 'Silver and copper coins minted.', '铸造银币与铜币。'), L('chronicle tradition only.', '仅有编年史传说。'), ORDY),
        CC(g('A', 'Control of the Sofala gold trade.', '掌控索法拉黄金贸易。'), g('B', 'Conquered Sofala, Pemba and Zanzibar.', '征服索法拉、奔巴与桑给巴尔。'),
           g('B', 'Great Mosque begun; Islamic learning.', '始建大清真寺；伊斯兰学术。'), CORAL, g('C', 'Sultan with governors in dependent towns.', '苏丹于附属城镇设长官。'), ORDY),
        CC(g('A', 'Gold trade; gold and copper coins; Chinese porcelain imports.', '黄金贸易；金币与铜币；输入中国瓷器。'), g('B', 'Held the coast from Mafia to Sofala.', '控有自马菲亚至索法拉之海岸。'),
           g('A', 'Husuni Kubwa and the Great Mosque\'s domed extension.', '胡苏尼库布瓦宫与大清真寺之穹顶扩建。'), g('B', 'Monumental coral architecture; navigation.', '巨型珊瑚石建筑；航海术。'), TOWN, ORDY),
        CC(g('B', 'Gold trade continued with Cambay and Arabia.', '与坎贝及阿拉伯之黄金贸易延续。'), g('C', 'Wars with the mainland Almuli.', '与大陆阿尔穆利之战。'), ISL, CORAL,
           g('C', 'Vizier coups from 1454.', '1454年起之维齐尔政变。'), ORDY),
        CC(g('B', 'Gold trade declining; Portuguese tribute.', '黄金贸易衰退；葡萄牙贡赋。'), g('D', 'Civil war with the pretender; captured in 1505.', '与觊觎者之内战；1505年被攻取。'), ISL, CORAL,
           g('D', 'Emirs making and unmaking sultans; governors broke away.', '埃米尔废立苏丹；诸长官自立。'), ORDY)],
  ZAN: [CC(g('A', 'Cloves and the caravan trade of East Africa.', '丁香与东非商队贸易。'), g('C', 'Repelled Thuwaini\'s expedition (1859).', '击退苏韦尼之远征（1859年）。'), ISL,
           g('C', 'Steamers and plantations.', '轮船与种植园。'), g('C', 'Sultan with an Arab council; British arbitration.', '设阿拉伯议会之苏丹；英国仲裁。'),
           g('D', 'The largest slave market of the coast.', '沿海最大奴隶市场。')),
        CC(g('A', 'Cloves, ivory and the caravan routes to the Congo.', '丁香、象牙与通往刚果之商路。'), g('C', 'A regular army under Mathews; the mainland lost.', '马修斯所练常备军；大陆丧失。'), ISL,
           g('B', 'Piped water, telegraph and steamships under Barghash.', '巴尔加什时之自来水、电报与轮船。'), g('C', 'Sultan under growing British and German pressure.', '英德压力日增下之苏丹。'),
           g('D', 'Plantation slavery continued after 1873.', '1873年后种植园奴隶制延续。'))],
  PAT: [CC(TRADE, g('C', 'Risings against the Portuguese.', '反葡起事。'), ORDY, CORAL, TOWN, ORDY),
        CC(g('B', 'Trade of the archipelago; silk weaving and goldsmiths.', '群岛贸易；丝织与金匠。'), g('B', 'Held Lamu and the archipelago.', '控有拉穆与群岛。'),
           g('A', 'Utendi wa Tambuka; Kiamu poetry; siwa horns.', '《坦布卡之歌》；基阿穆诗歌；锡瓦号角。'), g('B', 'Fine plasterwork and carved furniture.', '精美灰泥工艺与雕刻家具。'), TOWN, ORDY),
        CC(g('C', 'Trade declining with the wars.', '贸易因战事衰退。'), g('D', 'Defeated at Shela (1812–1813).', '败于谢拉（1812—1813年）。'), ISL, CORAL,
           g('D', 'Succession wars with outside backing.', '借外力之继承之战。'), ORDY)],
  MAZ: [CC(TRADE, g('B', 'Held Fort Jesus and Pemba against Oman.', '据耶稣堡与奔巴以抗阿曼。'), ORDY, FORT, HGOV, SLV),
        CC(g('B', 'Grain of Pemba and the coastal trade.', '奔巴之谷物与沿海贸易。'), g('B', 'Coast from Malindi to Pangani; intervened at Pate.', '自马林迪至潘加尼之海岸；干预帕泰。'), ORDY, FORT, HGOV, SLV),
        CC(g('C', 'Trade cut by the loss of Pemba and the sieges.', '失奔巴与围攻致贸易中断。'), g('C', 'Held out against Oman for over a decade.', '抵御阿曼十余年。'), ORDY, FORT,
           g('D', 'Succession quarrels opened the fort to Oman.', '继承之争使耶稣堡落入阿曼之手。'), SLV)],
  ANG: [CC(g('C', 'Coastal trade in ivory and slaves.', '沿海象牙与奴隶贸易。'), L('little recorded.', '记载甚少。'), ORDY, ORDY, g('C', 'Sultans alternating between noble families.', '苏丹于贵族家族间轮替。'), SLV),
        CC(g('B', 'Slave, ivory and rubber trade beyond Portuguese control.', '葡萄牙控制以外之奴隶、象牙与橡胶贸易。'), g('B', 'Firearms; conquered the Lomwe and Maganja da Costa.', '火器；征服洛姆韦与马甘贾达科斯塔。'),
           ISL, g('C', 'Firearms and dhow shipping.', '火器与独桅帆船航运。'), g('C', 'Musa\'s rule over mainland chiefdoms.', '穆萨统治大陆诸酋邦。'), g('D', 'Mass enslavement of the Lomwe.', '大规模奴役洛姆韦人。')),
        CC(g('C', 'Slave trade under pressure.', '奴隶贸易受压。'), g('C', 'Civil war; resistance to Portugal to 1910.', '内战；抗葡至1910年。'), ISL, ORDY, g('D', 'Seven-sided civil war.', '七方内战。'), SLV)],
  ANJ: [CC(g('C', 'Provisions for East India Company ships.', '为东印度公司船只供给。'), ORDY, ORDY, CORAL, TOWN, ORDY),
        CC(g('C', 'Provisioning trade and slaves.', '补给贸易与奴隶。'), g('C', 'Held Mohéli.', '控有莫埃利。'), ORDY, CORAL, g('D', 'Contested reigns.', '争位。'), ORDY),
        CC(g('C', 'Provisioning trade disrupted by raids.', '补给贸易因袭掠受阻。'), g('D', 'Malagasy raids; Mohéli lost (1830).', '马达加斯加人袭掠；失莫埃利（1830年）。'), ORDY,
           g('C', 'Walled town and citadel of Mutsamudu.', '穆察穆杜之城墙与城堡。'), TOWN, g('D', 'Raids carried off islanders as slaves.', '袭掠掳岛民为奴。')),
        CC(g('C', 'Sugar estates with slave labour.', '使用奴隶劳动之糖业种植园。'), ORDY, ORDY, g('C', 'Sugar mills.', '制糖厂。'), TOWN, SLV)]}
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
for pid_ in NEWP:
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years asserted (V46); rulers inside spans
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
