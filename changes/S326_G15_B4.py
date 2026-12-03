"""S326 — S3-G15-B4: the Somali sultanates. The Sultanate of Mogadishu (P00420), the Ajuran Sultanate (P00592), the Hiraab Imamate (P00849),
the Sultanate of the Geledi (P00853), the Isaaq Sultanate (P00885), the Habr Yunis Sultanate (P00893), the Majeerteen Sultanate (P00936) and the
Sultanate of Hobyo (P01038) re-phased and their ruler lists checked; the Dervish State added (S322 C067, planned); the tests of S322 C033 (the
Warsangali Sultanate: passes, added under W12), C034 (the Tunni Sultanate and the Bardera jama'a: recorded) and C035 (the Gadabuursi Ughazate:
recorded); the Egyptian Somali coast, British Somaliland and Italian Somaliland as administrations (W10). Standards v1.62 (R4: protection
treaties end a state in the year the protecting power first acted on them).
Every ruler row checked against the English Wikipedia (the polity articles and their tables, named in the sources below) and an independent list:
WorldStatesmen "Somali Traditional States" and rulers.org "Somali traditional polities" (B. Schemmel), read 2026-11-30. Where the only dated list
is one of these, or the two disagree, the row stays at probable or below (standards §10). The enwiki articles on the Somali sultanates are heavily
edited and partly unsourced; spans rest on the independent sources named in each note (Cassanelli 1982 through the extracts read, the Cambridge
History of Africa as quoted, African History Extra, Hertslet's treaty list, the London Gazette of 1903, FRUS 1901). No Cliopatria layer covers the
pre-colonial Somali polities in a usable form (v0.21: "Majeerteen Sultanate" and "Sultanate of Hobyo" in the S322 screen only).
PROPOSED 2026-11-30 (S326). Report notes/sessions/2026-11-30-S326-G15-B4.md. Templates: changes/S325_G15_B3.py, changes/S324_G15_B2.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Sultanate of Mogadishu: 'a' c. 1250 – c. 1624: the Fakhr ad-Din sultans and then the Muzaffarids, tributary allies of the Ajuran who kept
     their own foreign relations (the peace with the Portuguese, 1542), until the Abgaal imam took the town (c. 1624) | 'b' c. 1250 – c. 1550 (the
     legacy end; Mogadishu counted to the Ajuran after it).
  D2 The Ajuran Sultanate: 'a' c. 1500 – c. 1650 (Cassanelli's late 15th to mid-17th century), tier B, one phase, no ruler rows (no ruler is named
     in the sources; as Xia) | 'b' c. 1250 – c. 1650 (the legacy start, from the Garen kingdom of enwiki).
  D3 The Hiraab Imamate: 'a' c. 1624 – 1893: from the Abgaal imam's seizure of Mogadishu to the Italian occupation of the town (October 1893); the
     coastal faction's treaty of 7 January 1889 was never acted on (R4) | 'b' c. 1680 – 1889 (the legacy span).
  D4 The start of the Sultanate of the Geledi: 'a' c. 1750 (WorldStatesmen; African History Extra: the Gobroon dominant from the second half of the
     18th century); traditional (nominal) start c. 1695 | 'b' c. 1695, as now.
  D5 The northern Somali ends under R4: 'a' the year the protecting power first acted on the treaty: a boundary agreement with a third power that
     disposed of the state's lands (the Anglo-Italian protocol of 5 May 1894: Majeerteen, Warsangali; the Anglo-Ethiopian treaty of 14 May 1897:
     Isaaq, Habr Yunis), or for Hobyo the British landing admitted by Italy (December 1902) and the deportation of Yusuf Ali (1903) |
     'b' the treaty years (Isaaq and Habr Yunis 1885, Majeerteen and Hobyo 1889, Warsangali 1886).
  D6 The tests: 'a' the Warsangali Sultanate added (c. 1613–1894, tier B); the Tunni Sultanate and the Bardera jama'a `i4`; the Gadabuursi Ughazate
     `i4` (one ughaz in contemporary records before the protectorate) | 'b' the Gadabuursi Ughazate added from enwiki's list (c. 1607–1888, tier B).
Run from the repo root:  python changes/S326_G15_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S326')
DATE = '2026-11-30'
W = 'enwiki'
MOG, AJU, HIR, GEL, ISA, HYS, MAJ, HOB = 'P00420', 'P00592', 'P00849', 'P00853', 'P00885', 'P00893', 'P00936', 'P01038'
ETH, EGY, UK, ITA, ZAN, OTT = 'P00602', 'P00924', 'P00859', 'P00870', 'P01014', 'P00621'
TAG = ('S3-G15-B4 (S326): ', 'S3-G15-B4（S326）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, UN, XA, CE, YR = 'circa', 'floruit', 'unknown', 'exact', 'century', ''

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    MGW=('enwiki_mogadishu_g15b4', 'English Wikipedia, "Sultanate of Mogadishu" (its list of sultans from the coins), "Muzaffarids (Somalia)" '
         '(read through the API in the built-in browser, S326)', 'https://en.wikipedia.org/wiki/Sultanate_of_Mogadishu',
         'The founding of the sultanate "variously dated to the mid-13th century or 1330"; Abu Bakr b. Fakhr ad-Din founder of the first dynasty; '
         'Ibn Battuta visited the sultan in 1331; at least 23 sultans known from coins, the first minted early in the 13th century and the last '
         'about the early 17th; the Portuguese under João de Sepúlveda bombarded Mogadishu (1542) and "compelled the sultan … to sign a peace '
         'treaty"; the Muzaffarids, "apparently related to the Somali Ajuran", ruled from the late 15th or early 16th century and "collapsed about '
         '1624" (Cambridge History of Africa, as quoted); their first attested ruler \'Umar al-Malik al-Muzaffar; conquered by the Abgaal.'),
    AJW=('enwiki_ajuran_g15b4', 'English Wikipedia, "Ajuran Sultanate", "Ajuran (clan)" (built-in browser and search extracts, S326)',
         'https://en.wikipedia.org/wiki/Ajuran_Sultanate',
         'The House of Garen, styled imam, with seasonal seats at Mareeg, Qelafo and Merca; a hegemony over the Shabelle valley and the Benadir '
         'ports; Cassanelli (1982): a formation "described in Somali oral traditions as having exercised authority over a large part of southern '
         'Somalia between approximately the late fifteenth and mid-seventeenth centuries"; overthrown by the Hiraab (Darandoolle) rising and the '
         'Shabelle clans; "by the early 1700s there was effectively no trace of Ajuran left in Banaadir".'),
    HRW=('enwiki_hiraab_g15b4', 'English Wikipedia, "Hiraab Imamate" (its two tables of imams), "Abgaal" (built-in browser and search extracts, S326)',
         'https://en.wikipedia.org/wiki/Hiraab_Imamate',
         'The Abgaal (Darandoolle) rose against the Ajuran and their imam took up residence in Mogadishu; table: Imam Umar I "the first imam of '
         'Mogadishu from the Yaqubi dynasty in 1624", Mahmud I 1646–1685, Ahmad I 1685–1702, Muhammad I 1702–1744, Ali, Mahmud II and Uthman '
         '(undated), Muhammad II 1808–1841, Ahmad II 1842–1849, Muhammad III 1850–1865, Mahmud III 1866–1907 ("signed the Italian protectorate for '
         'Mogadishu"); the text has the 9th imam Mohamed Ahmed dying in 1843 and a succession war that divided the imamate into a coastal faction '
         'at Adale and an inland faction; Sultan Abiker of the coastal faction signed a treaty with Italy on 7 January 1889 and was killed by his '
         'own clan.'),
    GLW=('enwiki_geledi_g15b4', 'English Wikipedia, "Sultanate of the Geledi" (its table of sultans), "Yusuf Mahamud Ibrahim" (built-in browser, S326)',
         'https://en.wikipedia.org/wiki/Sultanate_of_the_Geledi',
         'Ibrahim Adeer (late 17th – mid-18th century) defeated the Silcis vassals of the Ajuran; Mahamud Ibrahim (mid-18th century – 1828); Yusuf '
         'Mahamud Ibrahim (1828–1848) destroyed the Bardera jama\'a (1843) and received tribute from Said bin Sultan; Ahmed Yusuf (1848–1878); Osman '
         'Ahmed (1878–1910); incorporated into Italian Somaliland.'),
    ISW=('enwiki_isaaq_g15b4', 'English Wikipedia, "Isaaq Sultanate", "Habr Yunis Sultanate" (built-in browser, S326)', 'https://en.wikipedia.org/wiki/Isaaq_Sultanate',
         'Guled Abdi crowned in July 1750 after the battle of Lafaruug, reigned to his death in 1808; Farah Guled; Rigby (1848): "The Hubr Gajis '
         'tribe … are governed by two Sultans, named Sultan Deriah and Sultan Farah"; Egypt held Berbera and the coast 1870–1884; "In 1884–1886 the '
         'British signed treaties with the coastal subclans and had not yet penetrated the interior"; Sultan Deria Hassan "remained de facto master '
         'of Hargeisa". Habr Yunis: Sugulle son of Ainanshe, capital Wadhan; Hersi Aman met by Haggenmacher (1873); after his death the Baha Deria '
         'crowned Awad Deria and the Bah Makahil Nur Ahmed Aman; F. L. James visited Sultan Awad at Burao (1884); Madar Hersi "propagated as the '
         'legitimate Sultan by British authorities" after Nur joined the Dervishes (1899).'),
    MJW=('enwiki_majeerteen_g15b4', 'English Wikipedia, "Majeerteen Sultanate" (its table of sultans), "Sultanate of Hobyo", "Yusuf Ali Kenadid", '
         '"Osman Mohamoud (king)", "Italian Somaliland" (built-in browser, S326)', 'https://en.wikipedia.org/wiki/Majeerteen_Sultanate',
         'Majeerteen: origins variously 1420 (Guillain), the late 15th or 16th century (oral tradition) or the mid-18th century; sultans Osman '
         '"Bah-Dir" 1815–1842, Yusuf "Bah-Yaaquub" 1842–1844, Mahmud son of Osman 1844–1860, Osman Mahamuud 1860–1927; Italian protectorate 7 April '
         '1889, "rather nominal"; the treaties bound Italy "to steer clear of any interference in the sultanates\' respective administrations"; '
         'Anglo-Italian border protocol of 5 May 1894. Hobyo: founded by Yusuf Ali Kenadid in 1878 after his break with Boqor Osman; Italian '
         'protectorate 9 February 1889; he refused the British landing against the Dervishes and was exiled by the Italians to Aden and Eritrea; '
         'the Italians occupied Mogadishu, Merca, Barawa and Warsheekh in October and November 1893 and Afgooye in 1907–1908.'),
    DVW=('enwiki_dervish_g15b4', 'English Wikipedia, "Dervish State (Horn of Africa)", "Mohammed Abdullah (Sayyid)", "Dervish War", "Taleh" '
         '(built-in browser and search extracts, S326)', 'https://en.wikipedia.org/wiki/Dervish_State_(Horn_of_Africa)',
         'Mohammed Abdullah Hassan declared war from Burao on 1 September 1899; a council (Khususi); the attack on Jigjiga (1900); four British '
         'expeditions (1901–1904); the Illig agreement with Italy (5 March 1905) gave the Dervishes the Nugaal and Eyl; forts at Taleh built from '
         '1909–1910; the victory at Dul Madoba (1913); Ottoman and Lij Iyasu contacts in the First World War; the air and ground campaign took Taleh '
         '(February 1920); the Sayyid died on 21 December 1920.'),
    WRW=('enwiki_warsangali_g15b4', 'English Wikipedia, "Warsangali Sultanate", "Warsangali", "Mohamoud Ali Shire" (built-in browser and search '
         'extracts, S326)', 'https://en.wikipedia.org/wiki/Warsangali_Sultanate',
         'Garaad Abdulle Mahmud I (1613–1672) united the Maakhir garaads; capital Durduri, from Mohamed II (1721–1764) Las Khorey; title sultan from '
         '1764; Cruttenden and Guillain (1847–1848) recorded "the Guerad Abdallah, the sovereign family"; British treaty of 27 January 1886 signed by '
         '"Muhammad Mahmud Ali, The Gerad of all Warsangali"; British troops occupied Las Khorey (1916); the sultan deported to the Seychelles (1920).'),
    GDW=('enwiki_gadabuursi_g15b4', 'English Wikipedia, "Gadabuursi Ughazate" (its list of ughazes), "Tunni Sultanate", "Bardere", "Reconquest of '
         'Jubaland" (built-in browser and search extracts, S326)', 'https://en.wikipedia.org/wiki/Gadabuursi_Ughazate',
         'Gadabuursi: ughazes from Ali Makail Dera (1607) to Nur II (crowned 1848, reigned to 1898), with exact years in enwiki\'s list only; Nur II '
         'signed with Egypt (1876), Britain (December 1884) and France (25 March 1885); the Anglo-French agreement of 1888 drew the frontier through '
         'Gadabuursi country. Tunni: a sultanate at Qoryoley and Barawa in tradition, conquered by the Garen in the 13th century; no ruler named. '
         'Bardera: a jama\'a founded in 1819 by Sheikh Ibrahim Hassan, ruled Bardera and subdued Barawa (1840), destroyed by the Geledi (1843).'),
    COW=('enwiki_somalicol_g15b4', 'English Wikipedia, "British Somaliland", "Italian Somaliland", "Khedivate\'s Somali Coast", "Obock Territory" '
         '(built-in browser, S326)', 'https://en.wikipedia.org/wiki/British_Somaliland',
         'British Somaliland: British control 1884, protection treaties 1884–1886, protectorate notified 20 July 1887, administered from Aden and India '
         'to 1898, a Crown protectorate after the Dervish war; Italian occupation 3 August 1940 – 8 April 1941; independence 26 June 1960. Italian '
         'Somaliland: protectorates over Hobyo and the Majeerteen (1889), the Benadir ports leased from Zanzibar and occupied (1893), colony of '
         'Somalia (1905/1908), Oltre Giuba (1925), the northern sultanates annexed (1925–1927), part of Italian East Africa (1936–1941). Khedivate\'s '
         'Somali Coast: Egypt at Berbera and Zeila from the early 1870s to the evacuation of 1884.'),
    WSS=('worldstatesmen_somalia_native', 'WorldStatesmen, "Somali Traditional States" (Somalia_native.html), read 2026-11-30 (S326)',
         'https://www.worldstatesmen.org/Somalia_native.html',
         'Muqdisho (later Hiraab) sultanate before 1331, under Zanzibar\'s suzerainty 1871–1905, leased to Italy 1892, annexed 1905, sultans Umar, '
         'Ahmad I, Muhammad I, Ahmad II, Mahmud, Ali, Uthman, Muhammad II (undated), Ahmad III 1860?; Majerteen founded c. 1800, Mahmud IV –1815, '
         'Uthman II 1815–1842, Yusuf IV 1842–1844, Mahmud V ibn Yusuf 1844–1860, Uthman III ibn Mahmud 1860–1927, Italian protectorate 7 April 1889; '
         'Hobyo split off 1878, Yusuf Ali April 1878 – 28 September 1911, Ali Yusuf 1911 – October 1925; Geledi c. 1750, Ibrahim Adeer 17..–17.., '
         'Mahamud 17..–1828, Yusuf 1828–1848, Ahmad 1848–1878, Uthman 1878 – 3 September 1908; Habr Yunis c. 1769, Sugulleh c. 1769–1797, Diiriye '
         '1797–1854, Hersi Aman 1854–1879, Nur Ahmed Aman 1879–1907, Awad Diiriye 1881–1892 and Madar Hersi 1890–1938 "in dissidence"; Isaaq: Guled '
         'Abdi July 1750–1808, Farah 1808–1845, Hassan 1845–1870, Deria Hassan 1870–1943; Nugal: the Mahdi 1905–1911; Warsangeli c. 1613, garaads '
         'Abdulle Mahmud 1613–1672, Ali 1672–1694, Naleye 1694–1721, Mohamed 1721–1764, Mohamud Ali 1764–1804, Mohamud 1804–1840, Mohamed 1840–1890, '
         'Ali Shire 1890–1910, British treaty 27 January 1886.'),
    RLS=('rulers_somali_traditional', 'Rulers.org (B. Schemmel), "Somali traditional polities" (somatrad.html), read 2026-11-30 (S326)',
         'https://www.rulers.org/somatrad.html',
         'Muqdisho before 1331 (sultans of the Abgaal lineage, undated, Ahmad III c. 1860); Majerteen founded c. 1600, sultans of the Keenadiid clan '
         'from Mahmud IV (to 1815) to Uthman III (1860–1927); Hobyo 1878, Yusuf Ali 1878 – 28 September 1911, Ali Yusuf 1911 – October 1925; Geledi '
         'from Yusuf (c. 1843–1848) to Uthman (1878 – 3 September 1908); Nugal: the Mahdi 3 March 1905 – 1911.'),
    AHX=('africanhistoryextra_somalia', 'African History Extra (I. Mugabe): "State building in pre-colonial Somalia: the Sultanate of Geledi (ca. '
         '1750–1908)", "Centralizing power in an African pastoral society: the Ajuran Empire of Somalia (16th–17th century)", "A complete history of '
         'Mogadishu (ca. 1100–1892)" (search extracts, 2026-11-30)', 'https://www.africanhistoryextra.com/p/state-building-in-pre-colonial-somalia',
         'Independent secondary syntheses after Cassanelli: the Gobroon became dominant in the Geledi clan in the second half of the 18th century; '
         'Sultan Yusuf hosted William Christopher of the East India Company in 1843 and stormed Bardera the same year; the Ajuran state established '
         'around the 16th century by clans led by the Gareen lineage; Mogadishu under its Muzaffar dynasty in the 16th and 17th centuries; mosques '
         'of 1238 and 1269.'),
    HTL=('hertslet_somali_treaties', 'E. Hertslet, The Map of Africa by Treaty (3rd ed., 1909), "Somali Coast" (Taylor & Francis chapter extract, '
         'read 2026-11-30)', 'https://www.taylorfrancis.com/books/9781136018541/chapters/10.4324/9780203607800-51',
         'British protection treaties "by which they agreed … not to cede, sell, mortgage, or otherwise give for occupation, save to the British '
         'Government, any portion of their territory": Mijjertayn 1 May 1884, Habr-Awal 14 July 1884, Gadabursi 11 December 1884, Habr-Toljaala 26 '
         'December 1884, Eesa-Somal 31 December 1884, Habr-Gerhajis 13 January 1885, Warsangali 27 January 1886, renewals of February–March 1886; '
         'Italian protectorates over Obbia (8 February 1889) and the Migiurtini (7 April 1889), notified to the Berlin signatories (Paris Peace '
         'Conference memorandum, 1919).'),
    LGZ=('london_gazette_1903_obbia', 'The London Gazette, no. 27584 (1903), dispatches of the Somaliland Field Force: Brigadier-General Manning to '
         'Count Lovatelli, Royal Italian Navy, Galkayu, 14 March 1903 (read 2026-11-30)', 'https://www.thegazette.co.uk/London/issue/27584/page/4966',
         'British troops arrived at Obbia on 26 December 1902 with Italian co-operation; "great difficulties were experienced in endeavouring to work '
         'smoothly with Yusuf Ali".'),
    WHB=('worldhistory_british_somaliland', 'World History Encyclopedia (M. Cartwright), "British Somaliland" (2026), read 2026-11-30',
         'https://www.worldhistory.org/British_Somaliland/',
         'The protectorate created in 1884 when Britain took over from Egypt; vice-consuls at Berbera, Zeila and Bulhar; treaties of 1886; "In 1894 '
         'and 1897, the border between British Somaliland and Abyssinia (Ethiopia) was agreed upon, with the former conceding pastureland to the '
         'latter, ignoring the Somali people who lived there"; administration did not reach beyond the coast before the Dervish war.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms
d.add_term('titles', id='title.garaad', en='Garaad', zh='加拉德', note_en='Somali title of a clan lord or ruler (gerad), used by the Warsangali '
           'rulers before the style of sultan (1764)', note_zh='索马里氏族领主或统治者之称号，瓦尔桑格利统治者于称苏丹（1764年）前所用', gender='m', source=WRW)
PLACES = [('place.mareeg', 'Mareeg', '马雷格', 'A seat of the Garen imams of the Ajuran', '阿朱兰之加伦伊玛目之驻地', 'Mareeg', '马雷格', 'Mareeg', AJW),
          ('place.bargal', 'Bargal', '巴尔加勒', 'Seat of the Majeerteen sultans near Cape Hafun', '哈丰角附近马吉尔廷苏丹之驻地', 'Bargal', '巴尔加勒', 'Bargal', MJW),
          ('place.eyl', 'Eyl', '埃勒', 'Illig of the Illig agreement (1905), Dervish headquarters in the Nugaal', '1905年伊利格协定之伊利格，努加尔之苦行僧总部', 'Eyl', '埃勒', 'Eyl', DVW),
          ('place.taleh', 'Taleh', '塔勒', 'Fortified capital of the Dervish State (1913–1920)', '苦行僧国之设防都城（1913—1920年）', 'Taleh', '塔勒', 'Taleh', DVW),
          ('place.las_khorey', 'Las Khorey', '拉斯科雷', 'Port and capital of the Warsangali sultans', '瓦尔桑格利苏丹之港口与都城', 'Las Khorey', '拉斯科雷', 'Las Khorey', WRW)]
for pid_, en, zh, nen, nzh, men, mzh, wiki, src in PLACES:
    d.add_term('places', source=src, id=pid_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country='SOM')
    d.request_wikidata('places', pid_, wiki)

SRC = {MOG: X2(W, MGW, AHX, WSS, RLS), AJU: X2(W, AJW, AHX), HIR: X2(W, HRW, WSS, RLS), GEL: X2(W, GLW, WSS, RLS, AHX), ISA: X2(W, ISW, WSS, HTL, WHB),
       HYS: X2(W, ISW, WSS, HTL, WHB), MAJ: X2(W, MJW, WSS, RLS, HTL), HOB: X2(W, MJW, WSS, RLS, HTL, LGZ)}


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [MOG, AJU, HIR, GEL, ISA, HYS, MAJ, HOB]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. new polities: the Dervish State (C067, planned) and the Warsangali Sultanate (C033, W12)
def NEW(fields, s, e, sp, ep, cert, src, nen, nzh, phases, reason):
    return d.add_polity(fields={**dict(region_id='reg.east_africa', present_day_codes='SOM', evidence_tier='A'), **fields},
                        spans=[dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)],
                        phases=phases, ratings={}, source=src, reason_en=reason)
DVSRC = X2(W, DVW, WSS, RLS, WHB)
DER = NEW(dict(name_en='Dervish State', name_zh='苦行僧国', founder_en='Mohammed Abdullah Hassan', founder_zh='穆罕默德·阿卜杜拉·哈桑',
               enwiki='Dervish State (Horn of Africa)', wikidata='Q1106424', present_day_codes='SOM;ETH'),
          1899, 1920, XA, XA, CT, DVSRC,
          'The state of Sayyid Mohammed Abdullah Hassan and his Salihiyya Dervishes, planned as an add in S322 (C067). Declared at Burao on 1 '
          'September 1899 with Sultan Nur of the Habr Yunis, it fought Britain, Italy and Ethiopia for two decades, governed through the Sayyid and his '
          'council (Khususi), raised its own forces and levies, and held the Nugaal and the Sool plateau: under the Illig agreement with Italy (5 March '
          '1905) the Nugaal and Eyl, then the fortified capital of Taleh (forts from 1909–1910) with Jidali and other forts. The Illig agreement placed '
          'the Dervishes under Italian protection on paper, but Italy never acted on it (R4): the Sayyid kept his own war and diplomacy (the Ottomans '
          'and Lij Iyasu, 1914–1916). I3 passes: a proclaimed Islamic government with a territory held for years beyond the reach of the colonial '
          'administrations (WorldStatesmen and rulers.org list "Noogal/Nugal" under the Mahdi, 1905–1911). Ends with the air and ground campaign that '
          'took Taleh (February 1920); the Sayyid died in the Ogaden on 21 December 1920. Evidence tier A (I4 v1.24): contemporary British and Italian '
          'records from 1899.',
          '赛义德穆罕默德·阿卜杜拉·哈桑及其萨利希耶派苦行僧之国，S322（C067）计划增补。1899年9月1日偕哈布尔尤尼斯之苏丹努尔于布劳宣布，与英国、意大利及埃塞俄比亚作战二十年，'
          '由赛义德及其议会（胡苏西）治理，自募军队与征课，据有努加尔与索勒高原：依1905年3月5日与意大利之伊利格协定据努加尔与埃勒，后以设防之塔勒为都（堡垒始建于1909—1910年），'
          '另有吉达利诸堡。伊利格协定在纸面上将苦行僧置于意大利保护之下，然意大利从未据之行事（R4）：赛义德自主战和与外交（1914—1916年与奥斯曼及利杰·伊亚苏往来）。符合I3：'
          '已宣布之伊斯兰政府，据有殖民行政多年所不及之领土（WorldStatesmen与rulers.org于马赫迪名下列“努加尔”，1905—1911年）。1920年2月空地联合作战攻取塔勒而止；赛义德于1920年'
          '12月21日卒于欧加登。证据等级A（I4 v1.24）：自1899年起有英国与意大利之同时代记载。',
          [P(1899, 1910, 'Rising and the Nugaal', '起事与努加尔',
             'From the declaration at Burao (1 September 1899): the attack on Jigjiga (1900), four British expeditions (1901–1904) with Italian and '
             'Ethiopian help, the defeat at Jidballi (January 1904), the Illig agreement (1905) and the Nugaal state at Eyl, until the Salihiyya\'s '
             'condemnation and the move towards Taleh (1909–1910).',
             '自布劳宣布（1899年9月1日）起：袭击吉吉加（1900年），英国在意大利与埃塞俄比亚协助下四次远征（1901—1904年），吉德巴利之败（1904年1月），伊利格协定（1905年）'
             '与埃勒之努加尔国，至萨利希耶派之谴责与移往塔勒（1909—1910年）止。'),
           P(1910, 1920, 'Taleh and the forts', '塔勒与诸堡',
             'From the British withdrawal to the coast (1910): the fort-building at Taleh and Jidali, the victory at Dul Madoba (1913), Ottoman and '
             'Lij Iyasu contacts in the First World War, until the campaign of January–February 1920 took Taleh.',
             '自英国撤至沿海（1910年）起：塔勒与吉达利之筑堡，杜尔马多巴之胜（1913年），第一次世界大战中与奥斯曼及利杰·伊亚苏之往来，至1920年1—2月之战役攻取塔勒止。')],
          'S322 C067 planned add: the Dervish State, 1899–1920')
WRSRC = X2(W, WRW, WSS, HTL, WHB)
WAR = NEW(dict(name_en='Warsangali Sultanate', name_zh='瓦尔桑格利苏丹国', founder_en='Abdulle Mahmud', founder_zh='阿卜杜勒·马哈茂德',
               enwiki='Warsangali Sultanate', wikidata='Q889374', evidence_tier='B'),
          1613, 1894, CA, XA, DP, WRSRC,
          'The sultanate of the Warsangali garaads of Maakhir on the Gulf of Aden, tested under S322 C033 and added (D6 a): a ruling house (Reer '
          'Garaad) that collected tolls and taxes through provincial garaads, held the frankincense and gum ports from Durduri and, from Mohamed II '
          '(1721–1764), Las Khorey, and dealt with Aden and the Banians on its own. Successive rulers are named in their own time from the 1840s '
          '(Cruttenden and Guillain on "the Guerad Abdallah, the sovereign family"; the treaty of 1886 signed by "Muhammad Mahmud Ali, The Gerad of '
          'all Warsangali"). Start from the narrative tradition of Garaad Abdulle Mahmud\'s campaigns that united the garaads (S49 rule 1, circa and '
          'disputed; WorldStatesmen and enwiki give the same dated list). Ends under R4 (D5 a): the British treaty of 27 January 1886 bound it to '
          'cede no land save to Britain, and Britain first acted on it in the Anglo-Italian protocol of 5 May 1894, which fixed its eastern frontier '
          'with the Majeerteen; the sultans ruled on at Las Khorey, joined the Dervishes (1908–1920) and Mahmud Ali Shire was deported in 1920. '
          'Nominal end: 1920 (the sultan deported to the Seychelles). Evidence tier B (I4 v1.24): first contemporary record 1847–1848 (Guillain, '
          'Cruttenden), after the midpoint 1753; the list before is tradition.',
          '马希尔之瓦尔桑格利加拉德之苏丹国，濒亚丁湾，依S322 C033检验而增补（D6 a）：统治家族（雷尔加拉德）经各省加拉德征收关税与赋税，自杜尔杜里、后自穆罕默德二世'
          '（1721—1764年）时之拉斯科雷掌握乳香与树胶港口，并自行与亚丁及印度商人往来。自19世纪40年代起有同时代记载载其相继之统治者（克鲁滕登与吉兰记“加拉德·阿卜杜拉家族，'
          '君主之族”；1886年条约由“全瓦尔桑格利之加拉德穆罕默德·马哈茂德·阿里”签署）。起始依加拉德阿卜杜勒·马哈茂德统一诸加拉德之征战之叙事传说（S49规则1，约数且存疑；'
          'WorldStatesmen与英文维基所列年表相同）。依R4而止（D5 a）：1886年1月27日之英国条约约定除英国外不割让土地，英国首次据之行事为1894年5月5日之英意议定书，定其与马吉尔廷之'
          '东界；其后苏丹仍治于拉斯科雷，加入苦行僧（1908—1920年），马哈茂德·阿里·希雷于1920年被流放。名义终止：1920年（苏丹被流放至塞舌尔）。证据等级B（I4 v1.24）：最早同时代'
          '记载为1847—1848年（吉兰、克鲁滕登），晚于中点1753年；其前之王表为传说。',
          [P(1613, 1721, 'Garaads at Durduri', '杜尔杜里之加拉德',
             'From Garaad Abdulle Mahmud (c. 1613): the union of the Maakhir garaads, Durduri as the capital and port (on Janssonius\'s map of 1658), '
             'until Garaad Mohamed II\'s accession (1721).',
             '自加拉德阿卜杜勒·马哈茂德（约1613年）起：马希尔诸加拉德之联合，以杜尔杜里为都与港（见1658年扬松纽斯地图），至加拉德穆罕默德二世即位（1721年）止。'),
           P(1721, 1804, 'Las Khorey and the sultan\'s style', '拉斯科雷与苏丹称号',
             'From Mohamed II (1721): the move to Las Khorey, its towers and the frankincense trade, the style of sultan from Ali II (1764), until '
             'Ali II\'s death (1804).',
             '自穆罕默德二世（1721年）起：迁都拉斯科雷，其塔楼与乳香贸易，阿里二世（1764年）起称苏丹，至阿里二世卒（1804年）止。'),
           P(1804, 1894, 'Mahmud II, Mohamed III and Ali Shire', '马哈茂德二世、穆罕默德三世与阿里·希雷',
             'From Mahmud II (1804): Henry Salt\'s description of Las Khorey (1809), the visits of Cruttenden and Guillain (1847–1848), the treaty '
             'with Britain (1886), until the Anglo-Italian protocol (1894) (D5 a).',
             '自马哈茂德二世（1804年）起：亨利·索尔特对拉斯科雷之记述（1809年），克鲁滕登与吉兰之访（1847—1848年），与英国订约（1886年），至英意议定书（1894年）止（D5 a）。')],
          'S322 C033 tested and added (D6 a): the Warsangali Sultanate, c. 1613–1894')
NEWP = [DER, WAR]
SRC[DER], SRC[WAR] = DVSRC, WRSRC

# ------------------------------------------------------------------ 3. re-phasing (§1a) and spans of the eight polities in the data
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh, tag=True):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=(TAG[0] if tag else '') + nen, note_zh=(TAG[1] if tag else '') + nzh, drop_phases=True)
d.set_polity(MOG, source=SRC[MOG], enwiki='Sultanate of Mogadishu', wikidata='Q861784', founder_en='Abu Bakr ibn Fakhr ad-Din', founder_zh='阿布·伯克尔·伊本·法赫尔丁')
SP(MOG, 1, 1250, 1624, CA, CA, DP,
   'The sultanate of Mogadishu, the leading town of the Benadir coast, under the Fakhr ad-Din dynasty and then the Muzaffarids, with its own coinage '
   '(at least 23 sultans), trade with Arabia, India and China, and influence on the coast to Sofala. Start: the founding "variously dated to the '
   'mid-13th century or 1330"; the mosques of 1238 and 1269 and Ibn Sa\'id\'s description precede it. Traditional (nominal) start: the 10th century '
   '(the town\'s rise; the legacy start 950). The Muzaffarids, "apparently related to the Somali Ajuran", paid tribute to the Ajuran but kept their own '
   'foreign relations (the peace with Sepúlveda, 1542, and dealings with the Ottomans), so Mogadishu counts as its own polity until the dynasty '
   '"collapsed about 1624" when the Abgaal imam took the town (D1 a; Cambridge History of Africa as quoted in enwiki). Mogadishu, Merca and Barawa '
   'held other towns and the hinterland trade, so the town passes R1 (F3). Evidence tier A (I4 v1.24): first contemporary record 1331 (Ibn Battuta '
   'on Sultan Abu Bakr), within the first half (midpoint 1437); the coins are undated.',
   '贝纳迪尔沿岸首要城镇摩加迪沙之苏丹国，先后由法赫尔丁王朝与穆扎法尔王朝统治，自铸钱币（至少二十三位苏丹），与阿拉伯、印度及中国贸易，影响远及索法拉。起始：建国“或定于'
   '13世纪中叶，或定于1330年”；1238年与1269年之清真寺及伊本·赛义德之记述早于此。传统（名义）起始：10世纪（城镇兴起；旧起始950年）。穆扎法尔王朝“似与索马里阿朱兰人有亲缘”，'
   '向阿朱兰纳贡而自主外交（1542年与塞普尔韦达议和，并与奥斯曼往来），故摩加迪沙自为一政体，至王朝“约1624年崩溃”、阿布加尔伊玛目取城止（D1 a；英文维基所引《剑桥非洲史》）。'
   '摩加迪沙、马尔卡与巴拉韦控制他城与内地贸易，符合R1（F3）。证据等级A（I4 v1.24）：最早同时代记载为1331年（伊本·白图泰记苏丹阿布·伯克尔），在前半期内（中点1437年）；钱币无年代。')
d.set_polity(AJU, source=SRC[AJU], enwiki='Ajuran Sultanate', wikidata='Q862532', evidence_tier='B', founder_en='House of Garen', founder_zh='加伦家族')
SP(AJU, 1, 1500, 1650, CA, CA, DP,
   'The Ajuran hegemony of the Garen imams over the Shabelle valley and the Benadir hinterland, known from Somali oral traditions collected by '
   'Cassanelli: control of the wells and the river\'s waters, tribute from the clans and the coastal towns, seasonal seats at Mareeg, Qelafo and '
   'Merca. Span from Cassanelli\'s "late fifteenth and mid-seventeenth centuries" (D2 a); enwiki\'s "13th century" rests on the Garen kingdom of '
   'tradition. Traditional (nominal) start: the 13th century (the Garen kingdom). Ends as the Hiraab and the Shabelle clans drove the Ajuran out '
   '(mid-17th century; "by the early 1700s there was effectively no trace of Ajuran left in Banaadir"). No ruler is named in the sources read, so no '
   'ruler rows are entered (as Xia, S189 D1 b). Evidence tier B (I4 v1.24): no contemporary written record names the Ajuran; the Portuguese reports of '
   'the 16th century describe the Benadir towns, and wells, cisterns and ruins support the tradition.',
   '加伦伊玛目对谢贝利河谷与贝纳迪尔内地之阿朱兰霸权，见于卡萨内利所采集之索马里口传：控制水井与河水，征诸部与沿海城镇之贡，季节性驻于马雷格、凯拉福与马尔卡。年代依卡萨内利'
   '“15世纪末至17世纪中叶”（D2 a）；英文维基之“13世纪”依传说中之加伦王国。传统（名义）起始：13世纪（加伦王国）。至希拉卜与谢贝利诸部逐阿朱兰人（17世纪中叶；“至18世纪初'
   '贝纳迪尔已几无阿朱兰之迹”）而止。所读资料无一统治者之名，故不录统治者（如夏，S189 D1 b）。证据等级B（I4 v1.24）：无同时代文字记载阿朱兰之名；16世纪葡萄牙记载述及'
   '贝纳迪尔诸城，水井、蓄水池与遗址可佐传说。')
d.set_polity(HIR, source=SRC[HIR], enwiki='Hiraab Imamate', wikidata='Q11950515', founder_en='Imam Umar', founder_zh='伊玛目奥马尔')
SP(HIR, 1, 1624, 1893, CA, XA, DP,
   'The imamate of the Yacquubi imams of the Abgaal, heads of the Hiraab clans of the Hawiye, with their seat at Mogadishu after the fall of the '
   'Muzaffarids. Start at the Abgaal seizure of Mogadishu (c. 1624; enwiki\'s table: Imam Umar "the first imam of Mogadishu from the Yaqubi dynasty '
   'in 1624"; the Cambridge History of Africa: the Muzaffarids "collapsed about 1624") (D3 a; the legacy c. 1680 follows enwiki\'s infobox). After the '
   'succession war of 1843 the imamate split between a coastal faction at Adale and the imams of Mogadishu and the interior; a Zanzibari governor and '
   'garrison sat in the town from about 1871, paying dues to the Hiraab (WorldStatesmen: "under suzerainty of Zanzibar"; tribute from a garrison is no '
   'failure). The coastal faction\'s treaty with Italy (7 January 1889) was never acted on, its signatory killed by his own clan (R4); the imamate ends '
   'when Filonardi and the Italian navy occupied Mogadishu and the Benadir ports leased from Zanzibar (October 1893). Evidence tier B (I4 v1.24): first '
   'contemporary record of the imams in the 1840s (Guillain at Mogadishu, 1847), after the midpoint 1758.',
   '阿布加尔之雅库比伊玛目之伊玛目国，为哈维耶之希拉卜诸部之首，穆扎法尔王朝覆亡后驻于摩加迪沙。起始于阿布加尔夺取摩加迪沙（约1624年；英文维基表：伊玛目奥马尔“1624年'
   '雅库比王朝首位摩加迪沙伊玛目”；《剑桥非洲史》：穆扎法尔王朝“约1624年崩溃”）（D3 a；旧起始约1680年依英文维基信息框）。1843年继承之战后伊玛目国分为阿代勒之沿海派与'
   '摩加迪沙及内地之伊玛目；约1871年起桑给巴尔总督与驻军驻城，向希拉卜纳费（WorldStatesmen：“受桑给巴尔宗主权”；驻军纳贡不构成不符）。沿海派与意大利之条约（1889年1月7日）'
   '从未施行，签约者为本族所杀（R4）；1893年10月菲洛纳尔迪与意大利海军占领摩加迪沙及向桑给巴尔租借之贝纳迪尔诸港，伊玛目国遂止。证据等级B（I4 v1.24）：最早同时代记载伊玛目'
   '为19世纪40年代（吉兰1847年访摩加迪沙），晚于中点1758年。')
d.set_polity(GEL, source=SRC[GEL], enwiki='Sultanate of the Geledi', wikidata='Q862518')
SP(GEL, 1, 1750, 1908, CA, XA, PB,
   'The sultanate of the Gobroon house of the Geledi at Afgooye on the lower Shabelle, which led a confederation of the Digil and Hawiye clans of the '
   'river, controlled the grain and ivory trade to Mogadishu, Merca and Barawa and destroyed the Bardera jama\'a (1843). Start c. 1750 (D4 a): '
   'WorldStatesmen\'s founding date, and the Gobroon became dominant in the second half of the 18th century (African History Extra after Luling and '
   'Cassanelli). Traditional (nominal) start: c. 1695 (enwiki: Ibrahim Adeer\'s revolt against the Silcis). Tribute from Said bin Sultan\'s Zanzibar '
   'is noted, not a failure. Italy\'s protectorate agreement (1902 in enwiki\'s Italian Somaliland) was not acted on before the occupation of '
   'Afgooye (R4); ends with the Italian occupation of Afgooye (3 September 1908; WorldStatesmen and rulers.org). Evidence tier B (I4 v1.24): first '
   'contemporary record 1843 (William Christopher at the court of Sultan Yusuf), after the midpoint 1829.',
   '谢贝利河下游阿夫戈耶之格勒迪戈布龙家族之苏丹国，统率河岸迪吉尔与哈维耶诸部之联合，掌控输往摩加迪沙、马尔卡与巴拉韦之谷物与象牙贸易，并摧毁巴尔德拉宗教团（1843年）。'
   '起始约1750年（D4 a）：WorldStatesmen之建国年份，且戈布龙于18世纪下半叶始占优（非洲历史补遗，据卢林与卡萨内利）。传统（名义）起始：约1695年（英文维基：易卜拉欣·阿迪尔'
   '反西尔奇斯）。赛义德·本·苏丹之桑给巴尔所纳之贡仅作记录，不构成不符。意大利之保护协定（英文维基《意属索马里兰》作1902年）于占领阿夫戈耶前未施行（R4）；1908年9月3日意大利'
   '占领阿夫戈耶而止（WorldStatesmen与rulers.org）。证据等级B（I4 v1.24）：最早同时代记载为1843年（威廉·克里斯托弗至苏丹优素福之廷），晚于中点1829年。')
d.set_polity(ISA, source=SRC[ISA], enwiki='Isaaq Sultanate', wikidata='Q105582386', evidence_tier='B')
SP(ISA, 1, 1750, 1897, XA, XA, PB,
   'The sultanate of the Rer Guled of the Eidagale over the Isaaq clans of the northern Somali interior, with its seat at Toon and later Hargeisa, '
   'founded when Guled Abdi was crowned after the battle of Lafaruug (July 1750). The Habr Yunis broke away under their own sultan, and by the 1880s '
   'the sultan ruled the Eidagale confederation while keeping prestige among all the Isaaq. Egypt held Berbera and the coast (1870–1884) but not the '
   'sultan\'s country. Ends under R4 (D5 a): the British treaties with the Habr Gerhajis (13 January 1885, renewed 1 February 1886) bound the clans to '
   'cede no land save to Britain, and Britain first acted on them in the Anglo-Ethiopian treaty of 14 May 1897, which gave Ethiopia the Haud '
   'grazing grounds of the Isaaq without them (the coast was administered from 1884, the interior not before the Dervish war). Nominal end: 1943 '
   '(Deria Hassan reigned as sultan under the protectorate until his death). Evidence tier B (I4 v1.24): first contemporary record 1848 (Rigby on the '
   'two sultans of the Habr Gerhajis), within 25 years of the midpoint 1823 (borderline, rule 3: the list before is tradition).',
   '伊达加莱之雷尔古莱德统治北部索马里内陆伊萨克诸部之苏丹国，驻于通，后驻哈尔格萨，拉法鲁格之战后古莱德·阿卜迪加冕（1750年7月）而建。哈布尔尤尼斯另立苏丹分离，至19世纪80年代'
   '苏丹统治伊达加莱联合，仍为全体伊萨克所尊。埃及据柏培拉与沿海（1870—1884年），未及苏丹之地。依R4而止（D5 a）：与哈布尔格尔哈吉斯之英国条约（1885年1月13日，1886年2月1日'
   '续订）约定除英国外不割让土地，英国首次据之行事为1897年5月14日之英国—埃塞俄比亚条约，未经伊萨克而以其豪德牧地予埃塞俄比亚（沿海自1884年治理，内陆于苦行僧战争前未及）。'
   '名义终止：1943年（迪里耶·哈桑于保护国下为苏丹至卒）。证据等级B（I4 v1.24）：最早同时代记载为1848年（里格比记哈布尔格尔哈吉斯之二苏丹），距中点1823年25年内（临界情形，'
   '规则3：其前之王表为传说）。')
d.set_polity(HYS, source=SRC[HYS], enwiki='Habr Yunis Sultanate', wikidata='Q105730756', evidence_tier='B')
SP(HYS, 1, 1769, 1897, CA, XA, DP,
   'The sultanate of the Rer Ainanshe over the Habr Yunis clans of the Isaaq, which broke from the Isaaq Sultanate under Sugulleh Ainanshe (c. 1769, '
   'WorldStatesmen; enwiki\'s Isaaq article places the break in Farah Guled\'s reign, 1808–1845: start disputed), with its capital at Wadhan near the '
   'Sheikh pass and later Burao, and its own taxes and wars (the Rayyad wars from 1870). After Hersi Aman\'s death (1879) two sultans divided the '
   'country. Ends under R4 (D5 a): the treaties with the Habr Gerhajis (1885–1886) were first acted on in the Anglo-Ethiopian treaty of 14 May 1897; '
   'from 1899 the British raised Madar Hersi against Sultan Nur, who led his clans into the Dervish movement. Evidence tier B (I4 v1.24): first '
   'contemporary record 1848 (Rigby on "Sultan Deriah"), within 25 years of the midpoint 1833 (borderline, rule 3: the list before is tradition).',
   '雷尔艾纳什统治伊萨克之哈布尔尤尼斯诸部之苏丹国，于苏古莱·艾纳什时脱离伊萨克苏丹国（约1769年，WorldStatesmen；英文维基伊萨克条目定于法拉赫·古莱德在位时，1808—1845年：'
   '起始存疑），都于谢赫山口附近之瓦丹，后都布劳，自征赋税、自行征战（1870年起之雷亚德之战）。赫尔西·阿曼卒（1879年）后二苏丹分治。依R4而止（D5 a）：与哈布尔格尔哈吉斯之条约'
   '（1885—1886年）首次施行于1897年5月14日之英国—埃塞俄比亚条约；1899年起英国扶立马达尔·赫尔西以抗苏丹努尔，后者率其部加入苦行僧运动。证据等级B（I4 v1.24）：最早同时代记载为'
   '1848年（里格比记“苏丹迪里亚”），距中点1833年25年内（临界情形，规则3：其前之王表为传说）。')
d.set_polity(MAJ, source=SRC[MAJ], enwiki='Majeerteen Sultanate', wikidata='Q2257830', founder_en='Mahmud IV', founder_zh='马哈茂德四世')
SP(MAJ, 1, 1800, 1894, CA, XA, PB,
   'The sultanate (boqortooyo) of the Bah Dir line of the Majeerteen Darod on the north-eastern Somali coast, with seats at Alula and Bargal, living '
   'on the frankincense, salvage and coastal trade. Start c. 1800 with Mahmud IV, the first ruler with a date (WorldStatesmen: founded c. 1800; '
   'rulers.org c. 1600). Traditional (nominal) start: the late 15th or 16th century (oral traditions; Guillain\'s 1420). Ends under R4 (D5 a): the '
   'Italian protectorate treaty (7 April 1889) left the administration to the sultan and was "rather nominal", and Italy first acted on it in the '
   'Anglo-Italian protocol of 5 May 1894, which fixed the sultanate\'s frontier with British Somaliland. Nominal end: 1927 (the Campaign of the '
   'Sultanates). Evidence tier A (I4 v1.24): first contemporary record in the 1840s (Cruttenden and Guillain on the Majeerteen coast), within 25 '
   'years of the midpoint 1847 (borderline, kept A as in Stage 2; for the calibration list).',
   '马吉尔廷达鲁德之巴迪尔一系于索马里东北海岸之苏丹国（博戈尔王国），驻阿卢拉与巴尔加勒，以乳香、船难打捞与沿海贸易为生。起始约1800年，始于首位有年代之统治者马哈茂德四世'
   '（WorldStatesmen：约1800年建国；rulers.org作约1600年）。传统（名义）起始：15世纪末或16世纪（口传；吉兰作1420年）。依R4而止（D5 a）：意大利保护条约（1889年4月7日）将行政留与'
   '苏丹，且“颇为名义”，意大利首次据之行事为1894年5月5日之英意议定书，定苏丹国与英属索马里兰之边界。名义终止：1927年（苏丹国之战）。证据等级A（I4 v1.24）：最早同时代记载为'
   '19世纪40年代（克鲁滕登与吉兰记马吉尔廷沿岸），距中点1847年25年内（临界情形，按第二阶段保留A；列入校准清单）。')
d.set_polity(HOB, source=SRC[HOB], enwiki='Sultanate of Hobyo', wikidata='Q862404')
SP(HOB, 1, 1878, 1903, XA, YR, PB,
   'The sultanate founded by Yusuf Ali Kenadid at Hobyo after his break with his cousin Boqor Osman of the Majeerteen: with Hadrami musketeers he '
   'overpowered the Habr Gidir of Mudug and took the coast south of the Nugaal (April 1878, WorldStatesmen; enwiki "between the 1870s and 1884"). '
   'Under the Italian protectorate treaty (8–9 February 1889) Italy was "to steer clear of any interference" in its administration. Ends under R4 '
   '(D5 a): Italy first acted on the treaty when it admitted the British Somaliland Field Force at Obbia against the Dervishes (26 December 1902, '
   'London Gazette) and deported Yusuf Ali, who had refused the landing, to Aden and Eritrea (1903). Nominal end: 1925 (Ali Yusuf deposed in the '
   'Campaign of the Sultanates). Evidence tier A (I4 v1.24): first contemporary record the 1880s (the treaties of 1884–1889), within the first half '
   '(midpoint 1890).',
   '优素福·阿里·凯纳迪德与马吉尔廷之堂兄博戈尔·奥斯曼决裂后于霍比奥所建之苏丹国：率哈德拉毛火绳枪手制服穆杜格之哈布尔吉迪尔，据努加尔以南海岸（1878年4月，WorldStatesmen；'
   '英文维基作“19世纪70年代至1884年间”）。依意大利保护条约（1889年2月8—9日）意大利应“不干涉”其行政。依R4而止（D5 a）：意大利首次据约行事为准许英属索马里兰野战军于奥比亚登陆'
   '以攻苦行僧（1902年12月26日，《伦敦宪报》），并将拒绝登陆之优素福·阿里流放至亚丁与厄立特里亚（1903年）。名义终止：1925年（苏丹国之战中阿里·优素福被废）。证据等级A（I4 v1.24）：'
   '最早同时代记载为19世纪80年代（1884—1889年诸条约），在前半期内（中点1890年）。')


PH = {}
PH[MOG] = d.rephase(MOG, [
    P(1250, 1500, 'Fakhr ad-Din dynasty', '法赫尔丁王朝',
      'From the founding of the sultanate (mid-13th century): the mosques of 1238 and 1269, the coinage of the sultans, Ibn Battuta\'s visit to Sultan '
      'Abu Bakr (1331), the Ming embassies, Fra Mauro\'s "very large city", until the rise of the Muzaffarids (c. 1500).',
      '自苏丹国建立（13世纪中叶）起：1238年与1269年之清真寺，诸苏丹之铸币，伊本·白图泰访苏丹阿布·伯克尔（1331年），明朝使团，弗拉·毛罗之“极大之城”，至穆扎法尔王朝兴起（约1500年）止。',
      long_=('the sultans of this dynasty are known from coins without dates and from one traveller, so no boundary inside these years rests on a dated event',
             '该王朝诸苏丹见于无年代之钱币与一位旅行者，其间无可据之有年代事件为分界')),
    P(1500, 1624, 'Muzaffarid sultans', '穆扎法尔王朝诸苏丹',
      'From the Muzaffarids (late 15th or early 16th century): alliance and tribute to the Ajuran, the Portuguese attacks and Sepúlveda\'s peace '
      '(1542), trade with the Ottomans, until the Abgaal took the town and the dynasty collapsed (c. 1624) (D1 a).',
      '自穆扎法尔王朝（15世纪末或16世纪初）起：与阿朱兰结盟并纳贡，葡萄牙之攻击与塞普尔韦达之和约（1542年），与奥斯曼之贸易，至阿布加尔取城、王朝崩溃（约1624年）止（D1 a）。')],
    source=SRC[MOG], reason='S326: re-cut under §1a at the Muzaffarid accession (D1 a)')
PH[AJU] = d.rephase(AJU, [
    P(1500, 1650, 'Ajuran hegemony', '阿朱兰霸权',
      'From the rise of the Garen imams over the Shabelle valley (late 15th century): control of the wells and the river, tribute from the Benadir '
      'ports, wars with the Oromo, the rebellions of the Hiraab and the Shabelle clans, until the hegemony broke up (mid-17th century).',
      '自加伦伊玛目统御谢贝利河谷（15世纪末）起：控制水井与河流，贝纳迪尔诸港之贡赋，与奥罗莫人之战，希拉卜与谢贝利诸部之叛，至霸权瓦解（17世纪中叶）止。')],
    source=SRC[AJU], reason='S326: one phase over the tradition-attested span (D2 a; as Xia)')
PH[HIR] = d.rephase(HIR, [
    P(1624, 1702, 'First Yacquubi imams', '雅库比王朝早期伊玛目',
      'From the Abgaal seizure of Mogadishu (c. 1624): Umar I, Mahmud I and Ahmad I in the town and over the Hiraab of the interior, the French '
      'ships repulsed (1701), until Ahmad I\'s death (1702).',
      '自阿布加尔夺取摩加迪沙（约1624年）起：奥马尔一世、马哈茂德一世与艾哈迈德一世治城并统内地希拉卜，击退法国舰船（1701年），至艾哈迈德一世卒（1702年）止。'),
    P(1702, 1843, 'Imams of the 18th and early 19th centuries', '18世纪至19世纪初诸伊玛目',
      'From Muhammad I (1702): imams known mostly by name, the Hiraab dominant from the Shabelle to Mudug, the Omani bombardment (1828), until the '
      'death of Imam Muhammad (1843).',
      '自穆罕默德一世（1702年）起：多仅知其名之伊玛目，希拉卜自谢贝利河至穆杜格占优，阿曼之炮击（1828年），至伊玛目穆罕默德卒（1843年）止。'),
    P(1843, 1893, 'Divided imamate', '分裂之伊玛目国',
      'From the succession war of 1843: the coastal faction at Adale and the imams of Mogadishu, Guillain\'s visit (1847), the Zanzibari office in '
      'Mogadishu (from 1871), Sultan Abiker\'s treaty (1889), until the Italians occupied Mogadishu (October 1893) (D3 a).',
      '自1843年继承之战起：阿代勒之沿海派与摩加迪沙之伊玛目，吉兰之访（1847年），桑给巴尔驻摩加迪沙之机构（1871年起），苏丹阿比克尔之条约（1889年），至意大利占领摩加迪沙（1893年10月）止（D3 a）。')],
    source=SRC[HIR], reason='S326: re-cut under §1a at Ahmad I\'s death and the succession war of 1843 (D3 a)')
PH[GEL] = d.rephase(GEL, [
    P(1750, 1828, 'Ibrahim Adeer and Mahamud Ibrahim', '易卜拉欣·阿迪尔与马哈茂德·易卜拉欣',
      'From the Gobroon rise (c. 1750): the defeat of the Silcis, the sultanate at Afgooye, Mahamud Ibrahim\'s alliances with the Wa\'daan and '
      'Murusade, until his death (1828).',
      '自戈布龙兴起（约1750年）起：击败西尔奇斯，阿夫戈耶之苏丹国，马哈茂德·易卜拉欣与瓦丹及穆鲁萨德之联盟，至其卒（1828年）止。'),
    P(1828, 1848, 'Yusuf Mahamud Ibrahim', '优素福·马哈茂德·易卜拉欣',
      'From Yusuf\'s accession (1828): the farming and trade of the lower Shabelle, Christopher\'s visit (1843), the destruction of the Bardera jama\'a '
      '(1843), tribute from Said bin Sultan, until his death in battle with the Bimaal (1848).',
      '自优素福即位（1828年）起：谢贝利河下游之农业与贸易，克里斯托弗之访（1843年），摧毁巴尔德拉宗教团（1843年），赛义德·本·苏丹之贡，至其战死于比马尔之役（1848年）止。'),
    P(1848, 1878, 'Ahmed Yusuf', '艾哈迈德·优素福',
      'From Ahmed Yusuf\'s accession (1848): the Gobroon power restored, defence of the Benadir coast, ties with Witu and Zanzibar, until his death '
      '(1878).',
      '自艾哈迈德·优素福即位（1848年）起：戈布龙势力之恢复，保卫贝纳迪尔沿岸，与维图及桑给巴尔之联系，至其卒（1878年）止。'),
    P(1878, 1908, 'Osman Ahmed', '奥斯曼·艾哈迈德',
      'From Osman Ahmed\'s accession (1878): declining power over the clans, the Italian ports on the coast (1893) and the Lafoole killings (1896), '
      'until the Italian occupation of Afgooye (3 September 1908).',
      '自奥斯曼·艾哈迈德即位（1878年）起：对诸部控制之衰退，意大利据沿海诸港（1893年）与拉福莱之杀戮（1896年），至意大利占领阿夫戈耶（1908年9月3日）止。')],
    source=SRC[GEL], reason='S326: re-cut under §1a by reigns; the start c. 1750 (D4 a)')
PH[ISA] = d.rephase(ISA, [
    P(1750, 1808, 'Guled Abdi', '古莱德·阿卜迪',
      'From Guled\'s coronation after Lafaruug (July 1750), with his father Abdi as regent, until his death (1808).',
      '自拉法鲁格之战后古莱德加冕（1750年7月）起，其父阿卜迪摄政，至其卒（1808年）止。'),
    P(1808, 1845, 'Farah Guled', '法拉赫·古莱德',
      'From the succession dispute among Guled\'s sons (1808): Farah crowned, the Habr Yunis under their own sultan, Rigby\'s two sultans of the '
      'Habr Gerhajis, until Farah\'s death (1845).',
      '自古莱德诸子之继承之争（1808年）起：法拉赫加冕，哈布尔尤尼斯另立苏丹，里格比所记哈布尔格尔哈吉斯之二苏丹，至法拉赫卒（1845年）止。'),
    P(1845, 1870, 'Hassan Farah', '哈桑·法拉赫',
      'From Hassan Farah\'s accession (1845): Burton\'s journey to Harar (1854–1855), the blockade of Berbera (1855–1856), until his death (1870).',
      '自哈桑·法拉赫即位（1845年）起：伯顿赴哈勒尔（1854—1855年），柏培拉之封锁（1855—1856年），至其卒（1870年）止。'),
    P(1870, 1897, 'Deria Hassan', '迪里耶·哈桑',
      'From Deria Hassan\'s accession (1870): the Egyptian coast (1870–1884), the sultanate reduced to the Eidagale confederation, the British '
      'treaties (1884–1886), until the Anglo-Ethiopian treaty disposed of the Haud (1897) (D5 a).',
      '自迪里耶·哈桑即位（1870年）起：埃及据沿海（1870—1884年），苏丹国缩为伊达加莱联合，英国条约（1884—1886年），至英埃条约处置豪德（1897年）止（D5 a）。')],
    source=SRC[ISA], reason='S326: re-cut under §1a by reigns; the end under R4 (D5 a)')
PH[HYS] = d.rephase(HYS, [
    P(1769, 1854, 'Sugulleh and Deria', '苏古莱与迪里耶',
      'From Sugulleh\'s break with the Isaaq sultan (c. 1769): the capital at Wadhan near the Sheikh pass, the Burao and Sheikh trade routes, '
      'Deria\'s long reign, until his death (1854).',
      '自苏古莱与伊萨克苏丹决裂（约1769年）起：都于谢赫山口附近之瓦丹，布劳与谢赫商路，迪里耶之长期在位，至其卒（1854年）止。'),
    P(1854, 1879, 'Hersi Aman and the Rayyad wars', '赫尔西·阿曼与雷亚德之战',
      'From Hersi Aman\'s accession (1854): the Rayyad wars against the Darod of the Haud (from 1870), Haggenmacher\'s visit (1873), until he was '
      'killed in the first civil war (1879).',
      '自赫尔西·阿曼即位（1854年）起：对豪德之达鲁德人之雷亚德之战（1870年起），哈根马赫之访（1873年），至其死于第一次内战（1879年）止。'),
    P(1879, 1897, 'Dual sultans', '双苏丹时期',
      'From Hersi Aman\'s death (1879): Nur Ahmed Aman and the rival Awad Deria at Burao (James, 1884), then Madar Hersi, the British treaties of '
      '1885–1886, until the Anglo-Ethiopian treaty (1897) (D5 a).',
      '自赫尔西·阿曼卒（1879年）起：努尔·艾哈迈德·阿曼与布劳之对立苏丹阿瓦德·迪里耶（詹姆斯，1884年），继之以马达尔·赫尔西，1885—1886年之英国条约，至英埃条约（1897年）止（D5 a）。')],
    source=SRC[HYS], reason='S326: re-cut under §1a by reigns; the end under R4 (D5 a)')
PH[MAJ] = d.rephase(MAJ, [
    P(1800, 1860, 'Sultans before Osman Mahamuud', '奥斯曼·马哈茂德以前诸苏丹',
      'From Mahmud IV (c. 1800): Osman "Bah-Dir", the brief Yusuf and Mahmud, the trade of Alula and Bargal, the shipwreck agreement with Britain, '
      'until Osman Mahamuud\'s accession (1860).',
      '自马哈茂德四世（约1800年）起：奥斯曼“巴迪尔”，短暂之优素福与马哈茂德，阿卢拉与巴尔加勒之贸易，与英国之船难协议，至奥斯曼·马哈茂德即位（1860年）止。'),
    P(1860, 1894, 'Osman Mahamuud', '奥斯曼·马哈茂德',
      'From Osman Mahamuud\'s accession (1860): the war with his cousin Yusuf Ali Kenadid, the Italian protectorate treaty (7 April 1889), until the '
      'Anglo-Italian protocol (5 May 1894) (D5 a).',
      '自奥斯曼·马哈茂德即位（1860年）起：与其堂弟优素福·阿里·凯纳迪德之战，意大利保护条约（1889年4月7日），至英意议定书（1894年5月5日）止（D5 a）。')],
    source=SRC[MAJ], reason='S326: re-cut under §1a at Osman Mahamuud\'s accession; the end under R4 (D5 a)')
PH[HOB] = d.rephase(HOB, [
    P(1878, 1889, 'Founding of Hobyo', '霍比奥之建立',
      'From Yusuf Ali Kenadid\'s return with Hadrami musketeers (1878): the conquest of the Habr Gidir lands of Mudug, the port of Hobyo, until the '
      'Italian treaty (February 1889).',
      '自优素福·阿里·凯纳迪德率哈德拉毛火绳枪手归来（1878年）起：征服穆杜格之哈布尔吉迪尔之地，霍比奥港，至意大利条约（1889年2月）止。'),
    P(1889, 1903, 'Yusuf Ali under the treaty', '条约下之优素福·阿里',
      'From the Italian treaty (1889): subsidies and Italian arms, the rivalry with the Majeerteen and Zanzibar, the first Dervish raids, until the '
      'British landing at Obbia (December 1902) and Yusuf Ali\'s deportation (1903) (D5 a).',
      '自意大利条约（1889年）起：津贴与意大利军火，与马吉尔廷及桑给巴尔之对立，苦行僧首次袭掠，至英军于奥比亚登陆（1902年12月）与优素福·阿里被流放（1903年）止（D5 a）。')],
    source=SRC[HOB], reason='S326: re-cut under §1a at the Italian treaty; the end under R4 (D5 a)')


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
    d.delete_ruler(rid, source=SRC[pid_], reason='S326: ' + reason)
    N_DEL += 1
SU, IM, BQ, GA, SY = 'title.sultan', 'title.imam', 'title.boqor', 'title.garaad', 'title.sayyid'

# --- Mogadishu: Ibn Battuta (1331) and the coins (enwiki's list, from the mints; undated); WorldStatesmen and rulers.org list no sultan before the Abgaal
chk(MOG, 'R007173', 1331, 1331, CT, 'Abu Bakr ibn Shaikh Umar, the sultan whom Ibn Battuta visited (1331); "Barbara" by origin and speaking Maqdishi and Arabic',
    '伊本·白图泰所访之苏丹（1331年）；出身“巴尔巴拉”，操摩加迪沙语与阿拉伯语', SU, sp=FL, ep=FL)
add(MOG, 'Abu Bakr ibn Fakhr ad-Din', '阿布·伯克尔·伊本·法赫尔丁', 1250, 1250, DP, 'Founder of the first dynasty, first of the sultans on the coins (enwiki); the date is the '
    'founding "variously dated to the mid-13th century or 1330"', '第一王朝之开创者，钱币所见诸苏丹之首（英文维基）；年代为建国之“13世纪中叶或1330年”之说', SU, sp=FL, ep=FL)
add(MOG, '\'Umar al-Malik al-Muzaffar', '奥马尔·马利克·穆扎法尔', 1500, 1500, DP, 'First attested ruler of the Muzaffarid dynasty, on its coins (enwiki "Muzaffarids '
    '(Somalia)"); the dynasty began in the late 15th or early 16th century', '穆扎法尔王朝首位有据之统治者，见于其钱币（英文维基《穆扎法尔王朝（索马里）》）；王朝始于15世纪末或16世纪初',
    SU, sp=FL, ep=FL)

# --- Hiraab: enwiki's second table (the imams of Mogadishu); WorldStatesmen and rulers.org list the same names undated and in another order (Umar,
#     Ahmad I, Muhammad I, Ahmad II, Mahmud, Ali, Uthman, Muhammad II, Ahmad III c. 1860): every row disputed. Ali, Mahmud II and Uthman (between 1744
#     and 1808) are undated and not entered; the first table (Hilowle II 1814–1870, Amir II 1870–1928) is the line of the Mudulood imams inland.
DIS = (' (enwiki\'s table; WorldStatesmen and rulers.org list the imams undated and in another order)', '（英文维基表；WorldStatesmen与rulers.org所列伊玛目无年代且次序不同）')
for en, zh, s, e, sp, ep, cert, nen, nzh in [
        ('Umar I', '奥马尔一世', 1624, 1646, CA, YR, DP, 'Son of Hilowle; "the first imam of Mogadishu from the Yaqubi dynasty in 1624"', '希洛勒之子；“1624年雅库比王朝首位摩加迪沙伊玛目”'),
        ('Mahmud I', '马哈茂德一世', 1646, 1685, YR, YR, DP, 'Son of Umar I', '奥马尔一世之子'),
        ('Ahmad I', '艾哈迈德一世', 1685, 1702, YR, YR, DP, 'Son of Mahmud I', '马哈茂德一世之子'),
        ('Muhammad I', '穆罕默德一世', 1702, 1744, YR, YR, DP, 'Son of Ahmad I', '艾哈迈德一世之子'),
        ('Muhammad II', '穆罕默德二世', 1808, 1843, YR, YR, DP, 'Son of Uthman; to 1841 in the table, 1843 in the text (his death opened the succession war)',
         '奥斯曼之子；表作至1841年，正文作1843年（其卒引发继承之战）'),
        ('Ahmad II', '艾哈迈德二世', 1843, 1849, YR, YR, DP, 'Son of Muhammad II; Guillain visited Mogadishu in his reign (1847)', '穆罕默德二世之子；其在位时吉兰访摩加迪沙（1847年）'),
        ('Muhammad III', '穆罕默德三世', 1850, 1865, YR, YR, DP, 'Son of Sultan Nur', '苏丹努尔之子')]:
    add(HIR, en, zh, s, e, cert, nen + DIS[0], nzh + DIS[1], IM, sp=sp, ep=ep)
chk(HIR, 'R016085', 1866, 1893, DP, 'Mahmud III, son of Sultan Binyamin (legacy "Mahmood", 1873–1889); enwiki\'s table 1866–1907, "the imam who signed the Italian '
    'protectorate for Mogadishu"; to the Italian occupation of Mogadishu (1893); WorldStatesmen and rulers.org have Ahmad III c. 1860 here',
    '马哈茂德三世，苏丹宾亚明之子（旧作“Mahmood”，1873—1889年）；英文维基表作1866—1907年，“为摩加迪沙签署意大利保护之伊玛目”；至意大利占领摩加迪沙（1893年）；WorldStatesmen与'
    'rulers.org此处作约1860年之艾哈迈德三世', IM, name_en='Mahmud III', name_zh='马哈茂德三世', alt_name_en='Mahmood', alt_name_zh='马哈茂德', ep=XA)

# --- Geledi: WorldStatesmen and enwiki's table; rulers.org from Yusuf (c. 1843)
for rid, s, e, sp, ep, cert, nen, nzh in [
        ('R016108', 1750, 1770, CA, CA, DP, 'Defeated the Silcis vassals of the Ajuran and founded the Gobroon sultanate (WorldStatesmen "17..–17.."; enwiki late 17th – mid-18th century)',
         '击败阿朱兰之西尔奇斯附庸，建立戈布龙苏丹国（WorldStatesmen作“17..—17..”；英文维基作17世纪末至18世纪中叶）'),
        ('R016109', 1770, 1828, CA, YR, PB, 'Consolidated the Gobroon power and allied with the Murusade (to 1828 in WorldStatesmen and enwiki; legacy 1750–1798)',
         '巩固戈布龙势力并与穆鲁萨德结盟（WorldStatesmen与英文维基作至1828年；旧作1750—1798年）'),
        ('R016110', 1828, 1848, YR, YR, CT, 'Destroyed the Bardera jama\'a (1843) and fell in battle with the Bimaal (1848); 1828–1848 in WorldStatesmen and enwiki\'s table (legacy '
         '1798, from the infobox of his enwiki article)', '摧毁巴尔德拉宗教团（1843年），战死于比马尔之役（1848年）；WorldStatesmen与英文维基表作1828—1848年（旧作1798年，依其英文维基条目之信息框）'),
        ('R016111', 1848, 1878, YR, YR, CT, 'Son of Yusuf; died 1878 (WorldStatesmen, rulers.org, enwiki)', '优素福之子；1878年卒（WorldStatesmen、rulers.org、英文维基）'),
        ('R016112', 1878, 1908, YR, XA, CT, 'Son of Ahmed; to the Italian occupation of Afgooye (3 September 1908, WorldStatesmen and rulers.org; enwiki 1910)',
         '艾哈迈德之子；至意大利占领阿夫戈耶（1908年9月3日，WorldStatesmen与rulers.org；英文维基作1910年）')]:
    chk(GEL, rid, s, e, cert, nen, nzh, SU, sp=sp, ep=ep)

# --- Isaaq: enwiki and WorldStatesmen agree
for rid, s, e, sp, ep, cert, nen, nzh in [
        ('R016412', 1750, 1808, XA, YR, CT, 'Crowned in July 1750 after Lafaruug, his father Abdi regent; reigned to his death (1808)', '拉法鲁格之战后于1750年7月加冕，其父阿卜迪摄政；在位至卒（1808年）'),
        ('R016413', 1808, 1845, YR, YR, PB, 'Son of Guled, crowned after the succession dispute; died 1845 (WorldStatesmen)', '古莱德之子，继承之争后加冕；1845年卒（WorldStatesmen）'),
        ('R016414', 1845, 1870, YR, YR, PB, 'Son of Farah; died 1870 (WorldStatesmen)', '法拉赫之子；1870年卒（WorldStatesmen）'),
        ('R016415', 1870, 1897, YR, XA, CT, 'Son of Hassan (b. 1855); "de facto master of Hargeisa" under the protectorate treaties; to the end of the span (1897); reigned to his death (1943)',
         '哈桑之子（生于1855年）；保护条约下“哈尔格萨之实际主人”；至本时段末（1897年）；在位至卒（1943年）')]:
    chk(ISA, rid, s, e, cert, nen, nzh, SU, sp=sp, ep=ep)

# --- Habr Yunis: WorldStatesmen (dated) and enwiki's list (order only); the dual sultans as monarch and rival_claimant
for rid, s, e, sp, ep, cert, nen, nzh, role in [
        ('R016482', 1769, 1797, CA, YR, DP, 'Son of the chieftain Ainanshe Hersi; the first sultan (WorldStatesmen c. 1769–1797)', '首领艾纳什·赫尔西之子；首任苏丹（WorldStatesmen作约1769—1797年）', None),
        ('R016483', 1797, 1854, YR, YR, PB, 'Son of Sugulleh; capital at Wadhan; died 1854 (WorldStatesmen; enwiki "in the 1850s")', '苏古莱之子；都瓦丹；1854年卒（WorldStatesmen；英文维基作“19世纪50年代”）', None),
        ('R016484', 1854, 1879, YR, YR, CT, 'Grandson of Deria (b. 1824); met by Haggenmacher (1873); killed in the first civil war (1879) (legacy start 1855)',
         '迪里耶之孙（生于1824年）；哈根马赫所见（1873年）；死于第一次内战（1879年）（旧起始1855年）', None),
        ('R016486', 1879, 1897, YR, XA, PB, 'Nephew of Hersi Aman, crowned by the Bah Makahil; sole sultan after Awad\'s death; to the end of the span (1897); a Dervish leader from 1899, died 1907',
         '赫尔西·阿曼之侄，由巴马卡希勒拥立；阿瓦德死后为唯一苏丹；至本时段末（1897年）；1899年起为苦行僧首领，1907年卒', None),
        ('R016485', 1881, 1892, YR, YR, PB, 'Son of Deria, crowned by the Baha Deria; ruled from Burao (F. L. James, 1884); killed fighting the Reer Ali in the Ogaden (WorldStatesmen 1881–1892 '
         '"in dissidence"; legacy 1879–1884)', '迪里耶之子，由巴哈迪里耶拥立；治于布劳（F. L. 詹姆斯，1884年）；与雷尔阿里战于欧加登而死（WorldStatesmen作1881—1892年“对立”；旧作1879—1884年）', 'rival_claimant')]:
    chk(HYS, rid, s, e, cert, nen, nzh, SU, sp=sp, ep=ep, role=role)
add(HYS, 'Madar Hersi', '马达尔·赫尔西', 1890, 1897, DP, 'Nephew of Awad Deria, chosen by the Baha Deria; "in dissidence to 1917" (WorldStatesmen 1890–1938); raised by the British '
    'against Nur from 1899; to the end of the span (1897)', '阿瓦德·迪里耶之侄，由巴哈迪里耶拥立；“对立至1917年”（WorldStatesmen作1890—1938年）；1899年起英国扶之以抗努尔；至本时段末（1897年）', SU,
    role='rival_claimant')

# --- Majeerteen: WorldStatesmen and rulers.org (dated) and enwiki's table (from 1815). The legacy rows had the names out of order: re-dated by name.
for rid, s, e, sp, ep, cert, nen, nzh, nm in [
        ('R016836', 1815, 1842, YR, YR, CT, 'Osman "Bah-Dir" (WorldStatesmen and rulers.org Uthman II 1815–1842; legacy "Osman Mohamoud" 1835–1837)',
         '奥斯曼“巴迪尔”（WorldStatesmen与rulers.org作奥斯曼二世1815—1842年；旧作“Osman Mohamoud”1835—1837年）', ('Osman II', '奥斯曼二世')),
        ('R016834', 1842, 1844, YR, YR, CT, 'Yusuf "Bah-Yaaquub", a brief reign (Yusuf IV in WorldStatesmen and rulers.org; legacy "Yusuf Ali" 1809–1818, a confusion with Yusuf Ali Kenadid)',
         '优素福“巴雅古卜”，在位短暂（WorldStatesmen与rulers.org作优素福四世；旧作“Yusuf Ali”1809—1818年，与优素福·阿里·凯纳迪德相混）', ('Yusuf IV', '优素福四世')),
        ('R016837', 1844, 1860, YR, YR, CT, 'Mahmud V, son of Osman in enwiki, of Yusuf in WorldStatesmen and rulers.org (legacy "Mahmud Osman" 1837–1860)',
         '马哈茂德五世，英文维基作奥斯曼之子，WorldStatesmen与rulers.org作优素福之子（旧作“Mahmud Osman”1837—1860年）', ('Mahmud V', '马哈茂德五世')),
        ('R016838', 1860, 1894, YR, XA, CT, 'Osman Mahamuud (Uthman III); signed the Italian treaty (1889); to the end of the span (1894); reigned to the Italian conquest (1927)',
         '奥斯曼·马哈茂德（奥斯曼三世）；签署意大利条约（1889年）；至本时段末（1894年）；在位至意大利征服（1927年）', ('Osman Mahamuud', '奥斯曼·马哈茂德'))]:
    chk(MAJ, rid, s, e, cert, nen, nzh, BQ, sp=sp, ep=ep, name_en=nm[0], name_zh=nm[1])
dele(MAJ, 'R016835', '"Mahmud Yusuf" (1818–1835) is the same reign as Mahmud V (1844–1860), kept as R016837; no ruler of this name in 1818–1835 in any list')
add(MAJ, 'Mahmud IV', '马哈茂德四世', 1800, 1815, DP, 'The first sultan with a date ("…–1815" in WorldStatesmen and rulers.org)', '首位有年代之苏丹（WorldStatesmen与rulers.org作“……—1815年”）',
    BQ, sp=CA)

# --- Hobyo: WorldStatesmen, rulers.org and enwiki
chk(HOB, 'R019161', 1878, 1903, PB, 'From April 1878 (WorldStatesmen); deported by the Italians after the British landing (1903); sultan in name to his death (28 September 1911)',
    '1878年4月起（WorldStatesmen）；英军登陆后为意大利人流放（1903年）；名义上为苏丹至卒（1911年9月28日）', SU, sp=XA, ep=YR)

# --- the new polities
add(DER, 'Mohammed Abdullah Hassan', '穆罕默德·阿卜杜拉·哈桑', 1899, 1920, CT, 'Sayyid of the Salihiyya, "Emir of the Somali People" to the Ottomans (1917); from the declaration at Burao (1 September '
    '1899) to the fall of Taleh (February 1920); died 21 December 1920', '萨利希耶派之赛义德，奥斯曼称之为“索马里人民之埃米尔”（1917年）；自布劳宣布（1899年9月1日）至塔勒陷落（1920年2月）；1920年12月21日卒',
    SY, sp=XA, ep=XA, alt_name_en='Sayyid Mohammed', alt_name_zh='赛义德穆罕默德')
for en, zh, s, e, sp, ep, cert, nen, nzh, ti in [
        ('Abdulle Mahmud', '阿卜杜勒·马哈茂德', 1613, 1672, CA, YR, DP, 'United the Maakhir garaads; capital Durduri', '统一马希尔诸加拉德；都杜尔杜里', GA),
        ('Ali', '阿里', 1672, 1694, YR, YR, DP, 'WorldStatesmen and enwiki', 'WorldStatesmen与英文维基', GA),
        ('Naleye', '纳莱耶', 1694, 1721, YR, YR, DP, 'Mohamed Nalaye I in enwiki', '英文维基作穆罕默德·纳莱耶一世', GA),
        ('Mohamed', '穆罕默德', 1721, 1764, YR, YR, DP, 'Mohamed II in enwiki; moved the capital to Las Khorey', '英文维基作穆罕默德二世；迁都拉斯科雷', GA),
        ('Mohamud Ali', '马哈茂德·阿里', 1764, 1804, YR, YR, DP, 'Ali II in enwiki; took the style of sultan (1764)', '英文维基作阿里二世；改称苏丹（1764年）', SU),
        ('Mohamud', '马哈茂德', 1804, 1840, YR, YR, PB, 'Mahmud II in enwiki', '英文维基作马哈茂德二世', SU),
        ('Mohamed', '穆罕默德', 1840, 1890, YR, YR, PB, 'Mohamed Awl III in enwiki; visited by Cruttenden and Guillain (1847–1848); signed the British treaty (1886) as "Muhammad Mahmud Ali, The Gerad of all Warsangali"',
         '英文维基作穆罕默德·阿韦勒三世；克鲁滕登与吉兰所访（1847—1848年）；以“全瓦尔桑格利之加拉德穆罕默德·马哈茂德·阿里”签署英国条约（1886年）', SU),
        ('Ali Shire', '阿里·希雷', 1890, 1894, YR, XA, PB, 'To the end of the span (1894); reigned to 1910 (WorldStatesmen and enwiki)', '至本时段末（1894年）；在位至1910年（WorldStatesmen与英文维基）', SU)]:
    add(WAR, en, zh, s, e, cert, nen + ' (WorldStatesmen and enwiki)' if 'WorldStatesmen' not in nen else nen,
        nzh + '（WorldStatesmen与英文维基）' if 'WorldStatesmen' not in nzh else nzh, ti, sp=sp, ep=ep)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
GM = 'gov.mon'
SPANS = {MOG: [(1250, 1624, CA, CA)], AJU: [(1500, 1650, CA, CA)], HIR: [(1624, 1893, CA, XA)], GEL: [(1750, 1908, CA, XA)], ISA: [(1750, 1897, XA, XA)],
         HYS: [(1769, 1897, CA, XA)], MAJ: [(1800, 1894, CA, XA)], HOB: [(1878, 1903, XA, YR)], DER: [(1899, 1920, XA, XA)], WAR: [(1613, 1894, CA, XA)]}
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    for s, e, sp, ep in SPANS[pid_]:
        A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
SOM = ('ethnic_group', 'eth.somali', 'ruling')
SOML = ('language', 'lang.somali', 'official')
SUN = ('religion', 'rel.sunni_islam', 'official')
AT = {
    MOG: [('government_type', GM, '', 'Sultans of the Fakhr ad-Din and Muzaffar dynasties with a council of the town\'s lineages', '法赫尔丁与穆扎法尔王朝之苏丹，设城中诸世系之议会', PB),
          ('language', 'lang.arabic', 'official', 'Arabic of the coins, inscriptions and courts', '钱币、铭文与法庭之阿拉伯语', CT),
          ('language', 'lang.somali', 'predominant', 'Maqdishi, "likely Somali" (Ibn Battuta: the sultan spoke Maqdishi and Arabic)', '摩加迪沙语，“或为索马里语”（伊本·白图泰：苏丹操摩加迪沙语与阿拉伯语）', PB),
          (*SUN, 'Sunni Islam of the Shafi\'i school', '沙斐仪派逊尼伊斯兰教', CT), (*SOM, 'Somali and Arab lineages of the town', '城中之索马里与阿拉伯世系', PB),
          ('capital', 'place.mogadishu', 'seat', 'Mogadishu (Hamar Weyne and Shingani)', '摩加迪沙（哈马尔韦内与辛加尼）', CT)],
    AJU: [('government_type', GM, '', 'Hereditary imams of the House of Garen with emirs, na\'ibs and qadis (tradition)', '加伦家族之世袭伊玛目，设埃米尔、纳伊卜与卡迪（传说）', DP),
          (*SOML, 'Somali', '索马里语', PB), (*SUN, 'Sunni Islam', '逊尼伊斯兰教', CT), (*SOM, 'The Ajuran clan of the Hawiye', '哈维耶之阿朱兰氏族', PB),
          ('capital', 'place.mareeg', 'seat', 'Mareeg, with seasonal seats at Qelafo and Merca', '马雷格，另于凯拉福与马尔卡季节性驻跸', DP)],
    HIR: [('government_type', GM, '', 'Hereditary imams of the Yacquubi house over the Hiraab clans', '雅库比家族对希拉卜诸部之世袭伊玛目', PB),
          (*SOML, 'Somali', '索马里语', CT), ('language', 'lang.arabic', 'liturgical', 'Arabic of the courts and scholars', '法庭与学者之阿拉伯语', PB),
          (*SUN, 'Sunni Islam with Sufi orders', '逊尼伊斯兰教与苏非教团', CT), (*SOM, 'The Abgaal and the other Hiraab clans of the Hawiye', '哈维耶之阿布加尔及其他希拉卜诸部', CT),
          ('capital', 'place.mogadishu', 'seat', 'Mogadishu (Shingani)', '摩加迪沙（辛加尼）', PB)],
    GEL: [('government_type', GM, '', 'Sultans of the Gobroon house, also sheikhs and imams, over a confederation of clans', '戈布龙家族之苏丹，兼为谢赫与伊玛目，统率诸部联合', CT),
          ('language', 'lang.somali', 'official', 'Maay and Somali', '迈语与索马里语', PB), ('language', 'lang.arabic', 'liturgical', 'Arabic of the scholars', '学者之阿拉伯语', PB),
          (*SUN, 'Sunni Islam of the Qadiriyya', '卡迪里耶派逊尼伊斯兰教', CT), (*SOM, 'The Geledi of the Digil and their allies', '迪吉尔之格勒迪人及其盟部', CT),
          ('capital', 'place.afgooye', 'seat', 'Afgooye', '阿夫戈耶', CT)],
    ISA: [('government_type', GM, '', 'Sultans of the Rer Guled crowned by the Isaaq elders', '由伊萨克长老加冕之雷尔古莱德苏丹', CT),
          (*SOML, 'Somali', '索马里语', CT), (*SUN, 'Sunni Islam', '逊尼伊斯兰教', CT), (*SOM, 'The Isaaq clans, led by the Eidagale', '以伊达加莱为首之伊萨克诸部', CT),
          ('capital', 'place.toon', 'seat', 'Toon (Rigby\'s "Toro")', '通（里格比之“Toro”）', PB)],
    HYS: [('government_type', GM, '', 'Sultans of the Rer Ainanshe with the clan assembly (shir)', '雷尔艾纳什之苏丹，设部族大会（希尔）', CT),
          (*SOML, 'Somali', '索马里语', CT), (*SUN, 'Sunni Islam', '逊尼伊斯兰教', CT), (*SOM, 'The Habr Yunis of the Isaaq', '伊萨克之哈布尔尤尼斯', CT)],
    MAJ: [('government_type', GM, '', 'Sultans (boqor) of the Bah Dir line with governors (na\'ib)', '巴迪尔一系之苏丹（博戈尔），设长官（纳伊卜）', CT),
          (*SOML, 'Somali', '索马里语', CT), (*SUN, 'Sunni Islam', '逊尼伊斯兰教', CT), (*SOM, 'The Majeerteen of the Darod', '达鲁德之马吉尔廷人', CT)],
    HOB: [('government_type', GM, '', 'A sultan with governors (na\'ib) and Hadrami musketeers', '有长官（纳伊卜）与哈德拉毛火绳枪手之苏丹', CT),
          (*SOML, 'Somali', '索马里语', CT), (*SUN, 'Sunni Islam', '逊尼伊斯兰教', CT), (*SOM, 'The Majeerteen of Yusuf Ali\'s following and the Habr Gidir he ruled', '优素福·阿里所部之马吉尔廷人及其所治之哈布尔吉迪尔', CT),
          ('capital', 'place.hobyo', 'seat', 'Hobyo (Obbia)', '霍比奥（奥比亚）', CT)],
    DER: [('government_type', 'gov.theocracy', '', 'The Sayyid of the Salihiyya with his council (Khususi)', '萨利希耶派之赛义德及其议会（胡苏西）', CT),
          (*SOML, 'Somali, the language of the Sayyid\'s poetry and letters', '索马里语，赛义德之诗与书信之语', CT), ('language', 'lang.arabic', 'liturgical', 'Arabic of his letters and the Salihiyya', '其书信与萨利希耶派之阿拉伯语', CT),
          (*SUN, 'Sunni Islam of the Salihiyya order', '萨利希耶教团之逊尼伊斯兰教', CT), (*SOM, 'The Dervishes of the Dhulbahante, Ogaden, Habr Yunis and other clans', '杜尔巴汉特、欧加登、哈布尔尤尼斯等部之苦行僧', CT)],
    WAR: [('government_type', GM, '', 'Garaads, later sultans, of the Reer Garaad with provincial garaads', '雷尔加拉德之加拉德，后称苏丹，设各省加拉德', PB),
          (*SOML, 'Somali', '索马里语', CT), (*SUN, 'Sunni Islam', '逊尼伊斯兰教', CT), (*SOM, 'The Warsangali of the Harti Darod', '哈尔蒂达鲁德之瓦尔桑格利人', CT)]}
for pid_, rows_ in AT.items():
    for attr, val, role, nen, nzh, cert in rows_:
        AS(pid_, attr, val, role, nen, nzh, cert=cert)
# dated capitals within the spans
for pid_, val, s, e, sp, ep, nen, nzh, cert in [
        (ISA, 'place.hargeisa', 1870, 1897, YR, XA, 'Hargeisa, of which Deria Hassan was "de facto master"', '哈尔格萨，迪里耶·哈桑为其“实际主人”', PB),
        (HYS, 'place.burao', 1879, 1897, YR, XA, 'Burao, the seat of Awad and then of Nur (Wadhan near the Sheikh pass before, without an article of its own)', '布劳，阿瓦德继而努尔之驻地（此前为谢赫山口附近之瓦丹，无专条）', PB),
        (MAJ, 'place.alula', 1800, 1894, CA, XA, 'Alula, where the treaty of 1889 was signed', '阿卢拉，1889年条约于此签署', PB),
        (MAJ, 'place.bargal', 1800, 1894, CA, XA, 'Bargal, the sultan\'s seat near Cape Hafun', '巴尔加勒，哈丰角附近之苏丹驻地', PB),
        (AJU, 'place.merca', 1500, 1650, CA, CA, 'Merca, a seasonal seat and port of the Garen rulers', '马尔卡，加伦统治者之季节性驻地与港口', DP),
        (DER, 'place.eyl', 1905, 1910, YR, YR, 'Illig (Eyl) in the Nugaal under the Illig agreement', '伊利格协定下努加尔之伊利格（埃勒）', CT),
        (DER, 'place.taleh', 1910, 1920, YR, XA, 'Taleh, its forts built from 1909–1910', '塔勒，其堡垒始建于1909—1910年', CT),
        (WAR, 'place.las_khorey', 1721, 1894, YR, XA, 'Las Khorey from Mohamed II (Durduri before, without an article of its own)', '穆罕默德二世起都拉斯科雷（此前为杜尔杜里，无专条）', PB)]:
    A(pid_, 'capital', val, 'secondary' if val in ('place.bargal', 'place.hargeisa', 'place.merca') else 'seat', s, e, nen, nzh, cert=cert, sp=sp, ep=ep)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (MOG, 'alternative', 'Kingdom of Magadazo', '马加达佐王国', 1250, 1624, 'The European name (enwiki)', '欧洲人之称（英文维基）'),
        (AJU, 'alternative', 'Ajuuraan', '阿朱兰', 1500, 1650, 'The Somali name', '索马里语名'),
        (HIR, 'alternative', 'Yacquubi dynasty', '雅库比王朝', 1624, 1893, 'enwiki', '英文维基'),
        (HIR, 'alternative', 'Muqdisho', '摩加迪沙', 1624, 1893, 'WorldStatesmen and rulers.org list the imams under the town', 'WorldStatesmen与rulers.org以城名列其伊玛目'),
        (GEL, 'alternative', 'Gobroon dynasty', '戈布龙王朝', 1750, 1908, 'enwiki', '英文维基'),
        (GEL, 'alternative', 'Jaladi', '贾拉迪', 1750, 1908, 'WorldStatesmen', 'WorldStatesmen'),
        (HYS, 'alternative', 'Habar Yoonis', '哈巴尔尤尼斯', 1769, 1897, 'The Somali spelling (WorldStatesmen)', '索马里语拼法（WorldStatesmen）'),
        (MAJ, 'alternative', 'Migiurtinia', '米朱尔蒂尼亚', 1889, 1894, 'The Italian name of the protectorate', '意大利对该保护地之称'),
        (MAJ, 'alternative', 'Majerteen', '马杰尔廷', 1800, 1894, 'WorldStatesmen', 'WorldStatesmen'),
        (HOB, 'alternative', 'Sultanate of Obbia', '奥比亚苏丹国', 1878, 1903, 'The Italian name (enwiki)', '意大利语之称（英文维基）'),
        (DER, 'alternative', 'Dervish Movement', '苦行僧运动', 1899, 1920, 'enwiki', '英文维基'),
        (DER, 'alternative', 'Nugal', '努加尔', 1905, 1910, 'WorldStatesmen and rulers.org ("Noogal/Nugal")', 'WorldStatesmen与rulers.org（“Noogal/Nugal”）'),
        (WAR, 'alternative', 'Maakhir', '马希尔', 1613, 1894, 'The region and state (enwiki)', '地区与国家之名（英文维基）'),
        (WAR, 'alternative', 'Gerad', '盖拉德', 1613, 1894, 'WorldStatesmen ("Warsangeli/Gerad")', 'WorldStatesmen（“Warsangeli/Gerad”）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²); no Cliopatria layer
def MS(sid, a, ay, aen, azh, p, py, pen, pzh, asrc):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method='estimate', area_source=asrc, area_certainty=DP,
                  population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=asrc, population_certainty=DP,
                  note_en=f'Area: about {a:g} thousand km² ({aen}; no Cliopatria layer). Population: about {p:g} million ({pen}; rough estimate).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}；Cliopatria无图层）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=asrc)
NF = ('no figure', '无数字')
SAME = ('the same', '疆土同前')
MEAS = {
    MOG: [(5, 1331, 'the town, its farmland and the nearby ports', '城镇、其农田与附近港口', 0.05, 1331, *NF),
          (5, 1550, *SAME, 0.05, 1550, *NF)],
    AJU: [(150, 1580, 'the Shabelle valley and the Benadir hinterland of the tradition', '传说中之谢贝利河谷与贝纳迪尔内地', 0.5, 1580, *NF)],
    HIR: [(20, 1650, 'Mogadishu and the Abgaal lands of the lower Shabelle', '摩加迪沙及谢贝利河下游之阿布加尔之地', 0.1, 1650, *NF),
          (60, 1750, 'the Hiraab lands from the Shabelle to Mudug', '自谢贝利河至穆杜格之希拉卜之地', 0.2, 1750, *NF),
          (30, 1870, 'the divided imamate around Mogadishu, Adale and the middle Shabelle', '摩加迪沙、阿代勒与谢贝利河中游周围之分裂伊玛目国', 0.15, 1870, *NF)],
    GEL: [(15, 1790, 'Afgooye and the lower Shabelle', '阿夫戈耶与谢贝利河下游', 0.1, 1790, *NF),
          (30, 1843, 'the lower Shabelle with the routes to Bardera and Luuq', '谢贝利河下游及通往巴尔德拉与卢格之路', 0.2, 1843, *NF),
          (30, 1860, *SAME, 0.2, 1860, *NF),
          (20, 1890, 'the lower Shabelle, losing the clans', '谢贝利河下游，诸部渐离', 0.15, 1890, *NF)],
    ISA: [(40, 1780, 'the Isaaq lands of the northern plateau', '北部高原之伊萨克之地', 0.1, 1780, *NF),
          (30, 1830, 'without the Habr Yunis', '不含哈布尔尤尼斯', 0.1, 1830, *NF),
          (30, 1860, *SAME, 0.1, 1860, *NF),
          (25, 1885, 'the Eidagale confederation around Hargeisa', '哈尔格萨周围之伊达加莱联合', 0.08, 1885, *NF)],
    HYS: [(30, 1800, 'the Habr Yunis lands around Wadhan and Burao', '瓦丹与布劳周围之哈布尔尤尼斯之地', 0.1, 1800, *NF),
          (40, 1870, 'with the Haud grazing of the Rayyad wars', '连同雷亚德之战之豪德牧地', 0.12, 1870, *NF),
          (40, 1890, *SAME, 0.12, 1890, *NF)],
    MAJ: [(30, 1830, 'the north-eastern coast from Alula to the Nugaal', '自阿卢拉至努加尔之东北海岸', 0.05, 1830, *NF),
          (50, 1880, 'the coast and interior of the later Migiurtinia', '后之米朱尔蒂尼亚之沿海与内陆', 0.08, 1880, *NF)],
    HOB: [(40, 1883, 'Hobyo and the Mudug plain', '霍比奥与穆杜格平原', 0.05, 1883, *NF),
          (50, 1895, 'Hobyo and Mudug to the Nugaal', '霍比奥与穆杜格至努加尔', 0.06, 1895, *NF)],
    DER: [(60, 1905, 'the Nugaal and the Sool plateau under the Illig agreement', '伊利格协定下之努加尔与索勒高原', 0.1, 1905, *NF),
          (50, 1915, 'the forts of Taleh and Jidali and their grazing lands', '塔勒与吉达利诸堡及其牧地', 0.08, 1915, *NF)],
    WAR: [(15, 1650, 'the Maakhir coast and the Cal Madow', '马希尔沿岸与卡勒马多', 0.03, 1650, *NF),
          (20, 1760, 'the coast from Las Khorey with the hinterland', '拉斯科雷沿岸及腹地', 0.04, 1760, *NF),
          (25, 1850, 'the Warsangali country of Sanaag', '萨纳格之瓦尔桑格利地方', 0.05, 1850, *NF)]}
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
ev('Sepúlveda\'s attack on Mogadishu', '塞普尔韦达攻摩加迪沙', 'evt.battle', 1542, 1542, [(MOG, 'party', '')],
   'A Portuguese squadron under João de Sepúlveda bombarded Mogadishu and captured Ottoman ships, compelling the sultan to sign a peace treaty with the Portuguese.',
   '若昂·德·塞普尔韦达率葡萄牙舰队炮击摩加迪沙并俘获奥斯曼船只，迫使苏丹与葡萄牙人议和。', SRC[MOG])
ev('Abgaal seizure of Mogadishu', '阿布加尔夺取摩加迪沙', 'evt.revolt', 1624, 1624, [(MOG, 'affected', EN_), (HIR, 'party', ST_)],
   'The Abgaal, rising against the Ajuran, took Mogadishu; the Muzaffarid dynasty collapsed and the Yacquubi imam took up residence in the town.',
   '反阿朱兰之阿布加尔人夺取摩加迪沙；穆扎法尔王朝崩溃，雅库比伊玛目移驻城中。', SRC[HIR], certainty=DP, start_precision=CA, end_precision=CA)
ev('Fall of the Ajuran', '阿朱兰之覆亡', 'evt.revolt', 1650, 1650, [(AJU, 'affected', EN_), (HIR, 'party', '')],
   'After the Hiraab killed the Ajuran imam at the well of Ceel Cawl, the Gaaljecel, Baadicade and Xawaadle of the Shabelle and the Habar Gidir and Duduble of Mudug drove the Ajuran out (mid-17th century).',
   '希拉卜人于埃勒阿韦勒井杀阿朱兰伊玛目后，谢贝利河之加尔杰埃勒、巴迪卡德与哈瓦德勒及穆杜格之哈巴尔吉迪尔与杜杜布莱诸部逐出阿朱兰人（17世纪中叶）。', SRC[AJU],
   certainty=DP, start_precision=CA, end_precision=CA)
ev('Hiraab succession war', '希拉卜继承之战', 'evt.civil_war', 1843, 1843, [(HIR, 'party', PH_)],
   'At the death of Imam Muhammad the sons of Ali Mohamed and of Mahmud Mohamed fought for the imamate, with about five hundred dead; the Omar Egalle mediated a division between a coastal faction and an inland faction.',
   '伊玛目穆罕默德卒，阿里·穆罕默德与马哈茂德·穆罕默德之子孙争夺伊玛目之位，死者约五百；奥马尔·埃加勒调停，分为沿海派与内地派。', SRC[HIR], certainty=DP)
ev('Italian occupation of the Benadir ports', '意大利占领贝纳迪尔诸港', 'evt.annexation', 1893, 1893, [(HIR, 'affected', EN_), (ITA, 'party', '')],
   'Vincenzo Filonardi and the Italian navy occupied Merca, Mogadishu, Barawa and Warsheekh (October–November 1893), leased from the Sultan of Zanzibar; the first recorded Somali resistance followed at Merca on 2 October.',
   '文森佐·菲洛纳尔迪与意大利海军占领向桑给巴尔苏丹租借之马尔卡、摩加迪沙、巴拉韦与瓦尔谢赫（1893年10—11月）；10月2日马尔卡发生有记载之首次索马里抵抗。', SRC[HIR])
ev('Geledi conquest of Bardera', '格勒迪攻取巴尔德拉', 'evt.siege', 1843, 1843, [(GEL, 'party', '')],
   'Sultan Yusuf Mahamud led an army of many allied clans against the Bardera jama\'a, which had sacked Barawa and blocked the ivory trade; after a siege of several days his forces stormed and sacked the town.',
   '苏丹优素福·马哈茂德率诸盟部之军攻巴尔德拉宗教团，后者曾劫掠巴拉韦并断绝象牙贸易；围城数日后攻破并劫掠其城。', SRC[GEL])
ev('Italian occupation of Afgooye', '意大利占领阿夫戈耶', 'evt.annexation', 1908, 1908, [(GEL, 'affected', EN_), (ITA, 'party', '')],
   'Italian troops occupied Afgooye and the lower Shabelle (1907–1908); Sultan Osman Ahmed\'s sultanate was incorporated into the colony on 3 September 1908.',
   '意大利军队占领阿夫戈耶与谢贝利河下游（1907—1908年）；1908年9月3日苏丹奥斯曼·艾哈迈德之苏丹国并入殖民地。', SRC[GEL])
ev('Coronation of Sultan Guled', '苏丹古莱德加冕', 'evt.succession', 1750, 1750, [(ISA, 'party', ST_)],
   'After the Isaaq victory over the Absame at Lafaruug, the Isaaq chiefs offered the leadership to Abdi Eisa, who declined in favour of his young son Guled, crowned first sultan in July 1750 with his father as regent.',
   '伊萨克人于拉法鲁格战胜阿布萨梅人后，诸首领推阿卜迪·伊萨为首，其辞让于幼子古莱德，1750年7月古莱德加冕为首任苏丹，其父摄政。', SRC[ISA])
ev('Secession of the Habr Yunis', '哈布尔尤尼斯之分离', 'evt.independence', 1769, 1769, [(HYS, 'party', ST_), (ISA, 'affected', '')],
   'The Habr Yunis broke from the Isaaq Sultanate under Sugulleh, son of their chieftain Ainanshe Hersi, and set up their own sultan and capital at Wadhan.',
   '哈布尔尤尼斯于其首领艾纳什·赫尔西之子苏古莱时脱离伊萨克苏丹国，自立苏丹，都于瓦丹。', SRC[HYS], certainty=DP, start_precision=CA, end_precision=CA)
ev('British protection treaties with the Somali clans', '英国与索马里诸部之保护条约', 'evt.treaty', 1884, 1886,
   [(ISA, 'party', ''), (HYS, 'party', ''), (WAR, 'party', ''), (UK, 'party', '')],
   'Britain took over the coast from Egypt and signed treaties with the Habr Awal, Gadabuursi, Habr Toljaala, Issa, Habr Gerhajis and Warsangali (1884–1886), by which they would cede no land save to the British Government.',
   '英国自埃及接管沿海，并与哈布尔阿瓦勒、加达布尔西、哈布尔托尔贾拉、伊萨、哈布尔格尔哈吉斯与瓦尔桑格利诸部订约（1884—1886年），约定除英国政府外不割让任何土地。', X2(W, HTL, COW), certainty=CT)
ev('Italian protectorate treaties with Hobyo and the Majeerteen', '意大利与霍比奥及马吉尔廷之保护条约', 'evt.treaty', 1889, 1889,
   [(HOB, 'party', PH_), (MAJ, 'party', ''), (ITA, 'party', '')],
   'Yusuf Ali Kenadid of Hobyo (8–9 February 1889) and Boqor Osman of the Majeerteen (7 April 1889, at Alula) accepted Italian protection, with subsidies and arms, Italy undertaking not to interfere in their administration.',
   '霍比奥之优素福·阿里·凯纳迪德（1889年2月8—9日）与马吉尔廷之博戈尔·奥斯曼（1889年4月7日，于阿卢拉）接受意大利保护，得津贴与军火，意大利承诺不干涉其行政。', X2(W, MJW, HTL), certainty=CT)
ev('Founding of the Sultanate of Hobyo', '霍比奥苏丹国之建立', 'evt.independence', 1878, 1878, [(HOB, 'party', ST_), (MAJ, 'affected', '')],
   'Yusuf Ali Kenadid returned from Yemen with Hadrami musketeers, broke away from the Majeerteen Sultanate, overpowered the Habr Gidir of Mudug and established his sultanate at Hobyo.',
   '优素福·阿里·凯纳迪德率哈德拉毛火绳枪手自也门归来，脱离马吉尔廷苏丹国，制服穆杜格之哈布尔吉迪尔，于霍比奥建立苏丹国。', SRC[HOB])
ev('Anglo-Italian protocol of 1894', '1894年英意议定书', 'evt.treaty', 1894, 1894, [(MAJ, 'affected', EN_), (WAR, 'affected', EN_), (UK, 'party', ''), (ITA, 'party', '')],
   'Britain and Italy fixed the frontier between their Somali protectorates (5 May 1894), dividing the Majeerteen and Warsangali lands without the sultans.',
   '英国与意大利确定其索马里保护地间之边界（1894年5月5日），未经诸苏丹而划分马吉尔廷与瓦尔桑格利之地。', X2(W, MJW, WHB))
ev('Anglo-Ethiopian Treaty of 1897', '1897年英埃条约', 'evt.treaty', 1897, 1897, [(ISA, 'affected', EN_), (HYS, 'affected', EN_), (UK, 'party', ''), (ETH, 'party', '')],
   'Rennell Rodd\'s treaty with Menelik II (14 May 1897) fixed the frontier of British Somaliland, conceding the Haud grazing lands of the Isaaq clans to Ethiopia with grazing rights only.',
   '伦内尔·罗德与孟尼利克二世之条约（1897年5月14日）确定英属索马里兰之边界，以伊萨克诸部之豪德牧地让予埃塞俄比亚，仅保留放牧权。', X2(W, ISW, WHB), certainty=CT, wikidata='Q1567243')
ev('British landing at Obbia', '英军于奥比亚登陆', 'evt.invasion', 1902, 1903, [(HOB, 'affected', EN_), (UK, 'party', ''), (ITA, 'party', ''), (DER, 'affected', '')],
   'With Italy\'s consent the Somaliland Field Force landed at Obbia (26 December 1902) to march on the Dervishes; Sultan Yusuf Ali, who had refused the landing, was deported by the Italians to Aden and Eritrea (1903).',
   '经意大利同意，索马里兰野战军于奥比亚登陆（1902年12月26日）以进攻苦行僧；拒绝登陆之苏丹优素福·阿里为意大利人流放至亚丁与厄立特里亚（1903年）。', X2(W, MJW, LGZ))
ev('Dervish declaration of war at Burao', '苦行僧于布劳宣战', 'evt.revolt', 1899, 1899, [(DER, 'party', ST_)],
   'Mohammed Abdullah Hassan and Sultan Nur of the Habr Yunis assembled the Dervishes at Burao and declared war on the British and their allies (1 September 1899).',
   '穆罕默德·阿卜杜拉·哈桑与哈布尔尤尼斯之苏丹努尔于布劳集结苦行僧，向英国及其盟友宣战（1899年9月1日）。', SRC[DER], certainty=CT)
ev('Battle of Jidballi', '吉德巴利之战', 'evt.battle', 1904, 1904, [(DER, 'party', ''), (UK, 'party', '')],
   'A British force under General Egerton defeated the Dervishes at Jidballi (10 January 1904), the heaviest Dervish loss of the first campaigns.',
   '埃杰顿将军所率英军于吉德巴利击败苦行僧（1904年1月10日），为早期诸役中苦行僧最重之损失。', SRC[DER])
ev('Illig agreement', '伊利格协定', 'evt.treaty', 1905, 1905, [(DER, 'party', ''), (ITA, 'party', '')],
   'Through Italian mediation the Sayyid accepted Italian protection over a territory between the Majeerteen and Hobyo sultanates, with Illig (Eyl) on the coast (5 March 1905); Italy never enforced it.',
   '经意大利斡旋，赛义德接受意大利对马吉尔廷与霍比奥两苏丹国间之地及沿海伊利格（埃勒）之保护（1905年3月5日）；意大利从未执行。', SRC[DER])
ev('Battle of Dul Madoba', '杜尔马多巴之战', 'evt.battle', 1913, 1913, [(DER, 'party', ''), (UK, 'party', '')],
   'The Dervishes destroyed the Somaliland Camel Constabulary at Dul Madoba (9 August 1913), killing its commander Richard Corfield.',
   '苦行僧于杜尔马多巴歼灭索马里兰骆驼警队（1913年8月9日），击毙其指挥官理查德·科菲尔德。', SRC[DER], wikidata='Q109561628')
ev('Fall of Taleh', '塔勒之陷落', 'evt.battle', 1920, 1920, [(DER, 'affected', EN_), (UK, 'party', '')],
   'A British air and ground campaign (from 21 January 1920) bombed the Dervish forts at Medishe, Jidali and Taleh; Taleh fell in February and the Sayyid fled to the Ogaden, where he died in December.',
   '英国空地联合作战（1920年1月21日起）轰炸梅迪舍、吉达利与塔勒之苦行僧堡垒；塔勒于2月陷落，赛义德逃往欧加登，12月卒。', SRC[DER], certainty=CT)

# ------------------------------------------------------------------ 9. records (exclusions.csv): the tests of C034 and C035 (D6 a)
XS = []
XS.append(d.add_exclusion(name_en='Tunni Sultanate and the Bardera jama\'a of the Juba (c. 1250–1843)', name_zh='通尼苏丹国与朱巴河之巴尔德拉宗教团（约1250—1843年）',
    start=1250, end=1843, start_precision=CE, end_precision=XA, region_id='reg.east_africa', outcome='i4', related_polity_id=GEL, source=X2(W, GDW, AHX),
    reason_en='Tested on I4 (S322 C034; S326 D6 a). The Tunni Sultanate of Qoryoley and Barawa is known from tradition only: enwiki\'s short article names '
              'no ruler and has it conquered by the Garen in the 13th century, and Barawa appears as a town (Ibn Sa\'id, al-Idrisi), not as the seat of '
              'a dated dynasty. The Bardera jama\'a, founded in 1819 by Sheikh Ibrahim Hassan, ruled Bardera, raided as far as Baidoa and subdued Barawa '
              '(1840) until the Geledi destroyed it (1843); its successive sheikhs (Ali Dure, Abiker Aden Durow, the sharifs Abdurahman and Ibrahim) are '
              'known from later tradition, and it was a religious settlement whose government did not outlast 24 years. No record names two '
              'successive rulers of either in their own time (S326)',
    reason_zh='依I4检验（S322 C034；S326 D6 a）。科里奥莱与巴拉韦之通尼苏丹国仅见于传说：英文维基短条无一统治者之名，并称其于13世纪为加伦所征服；巴拉韦以城镇见于记载（伊本·'
              '赛义德、伊德里西），而非有年代之王朝之驻地。巴尔德拉宗教团由谢赫易卜拉欣·哈桑于1819年建立，治巴尔德拉，袭至拜多阿并降服巴拉韦（1840年），至1843年为格勒迪所灭；其相继之'
              '谢赫（阿里·杜雷、阿比克尔·阿丹·杜罗、谢里夫阿卜杜拉赫曼与易卜拉欣）见于后世传说，且为宗教聚落，其政权未逾24年。两者皆无当时记载载有两位相继统治者（S326）'))
XS.append(d.add_exclusion(name_en='Gadabuursi Ughazate (c. 1607–1888)', name_zh='加达布尔西乌加兹国（约1607—1888年）',
    start=1607, end=1888, start_precision=CA, end_precision=XA, region_id='reg.east_africa', outcome='i4', related_polity_id=ISA, source=X2(W, GDW, HTL),
    reason_en='Tested on I4 and under R4 (S322 C035; S326 D6 a). The ughazes of the Gadabuursi of the Awdal plateau have a list with exact years from Ali '
              'Makail Dera (1607) in enwiki only (no WorldStatesmen or rulers.org list); before the protectorate the contemporary records name one ughaz, '
              'Nur II (crowned 1848), who signed with Egypt (1876), Britain (11 December 1884) and France (25 March 1885); Britain first acted on its '
              'treaty in the Anglo-French agreement of 1888, which drew the frontier through Gadabuursi country, so the ughazate as a state ends there '
              'with a single attested ruler. Recorded i4: the earlier ughazes rest on genealogy. Adding it from enwiki\'s list (c. 1607–1888, tier B) is '
              'the alternative (D6 b) (S326)',
    reason_zh='依I4及R4检验（S322 C035；S326 D6 a）。阿乌达勒高原加达布尔西之乌加兹自阿里·马凯勒·德拉（1607年）起之确年表仅见于英文维基（无WorldStatesmen或rulers.org表）；保护国'
              '以前同时代记载仅载一位乌加兹，即努尔二世（1848年加冕），其与埃及（1876年）、英国（1884年12月11日）及法国（1885年3月25日）订约；英国首次据约行事为1888年英法协定，'
              '边界穿越加达布尔西地方，故作为国家之乌加兹国止于此时，仅有一位有据之统治者。记为i4：此前诸乌加兹依谱系。依英文维基表增补（约1607—1888年，B级）为替代方案（D6 b）（S326）'))

# ------------------------------------------------------------------ 10. relations
for a_, b_, t_, s_, e_, c_, nen, nzh in [
        (MOG, AJU, 'vassal_of', '1500', '1624', PB, 'The Muzaffarids paid tribute to the Ajuran, their kin, while keeping their own foreign relations', '穆扎法尔王朝向其亲族阿朱兰纳贡，而自主外交'),
        (MOG, HIR, 'succeeded_by', '1624', '', PB, 'The Abgaal imam took Mogadishu as the Muzaffarids collapsed', '穆扎法尔王朝崩溃，阿布加尔伊玛目取摩加迪沙'),
        (HIR, AJU, 'split_from', '1624', '', DP, 'The Hiraab rose against the Ajuran and took Mogadishu', '希拉卜反阿朱兰并取摩加迪沙')]:
    d.add_relation(a_, b_, t_, start=s_, end=e_, certainty=c_, source=SRC[a_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. administrations (W10)
AD = []
AD.append(d.add_administration(name_en='Egyptian Somali coast (1870–1884)', name_zh='埃及治下之索马里海岸（1870—1884年）',
    type='colony', start=1870, end=1884, start_precision=CA, end_precision=XA, admin_polity_ids=X2(EGY, UK), native_polity_id='', present_day_codes='SOM;DJI',
    wikidata='Q85774247', certainty=CT, source=X2(W, COW, ISW),
    note_en='W10 (S326): the Khedive\'s Somali coast with Berbera as its capital and Zeila, Bulhar and Tadjoura, after the Ottoman Habesh coast (A0740): '
            'Egypt occupied Berbera and the coast from about 1870 and held Zeila from 1875, rebuilt the ports and lighthouses, and evacuated the coast in '
            '1884 under British pressure (Berbera in October 1884). The Isaaq interior stayed with its sultans. Egypt (P00924) ends in 1882 in the data, '
            'so Britain is listed with it.',
    note_zh='W10（S326）：赫迪夫之索马里海岸，以柏培拉为首府，并辖泽拉、布尔哈尔与塔朱拉，继奥斯曼哈贝什沿岸（A0740）之后：埃及约1870年起占柏培拉与沿岸，1875年起据泽拉，修建港口'
            '与灯塔，1884年在英国压力下撤离（柏培拉于1884年10月）。伊萨克内陆仍属其苏丹。数据中埃及（P00924）止于1882年，故并列英国。'))
AD.append(d.add_administration(name_en='British Somaliland (1884–1960)', name_zh='英属索马里兰（1884—1960年）',
    type='protectorate', start=1884, end=1960, start_precision=XA, end_precision=XA, admin_polity_ids=UK, native_polity_id='', present_day_codes='SOM',
    wikidata='Q662653', certainty=CT, source=X2(W, COW, HTL, WHB),
    note_en='W10 (S326): the Somaliland Protectorate, from the British occupation of the coast after the Egyptian withdrawal (1884) and the treaties with '
            'the clans (1884–1886), notified to the powers on 20 July 1887, governed from Aden and India to 1898 and by the Foreign and then the Colonial '
            'Office; vice-consuls at Berbera, Zeila and Bulhar; the interior administered only after the Dervish war (1920). The native states ended '
            'under R4 when Britain first acted on the treaties: the Warsangali (1894), the Isaaq and Habr Yunis (1897). Occupied by Italy from 3 August '
            '1940 to 8 April 1941 (part of Italian East Africa); independent as the State of Somaliland on 26 June 1960.',
    note_zh='W10（S326）：索马里兰保护国，始于埃及撤离后英国占领沿海（1884年）及与诸部订约（1884—1886年），1887年7月20日通告列强，1898年前由亚丁与印度管辖，后由外交部、再由殖民部'
            '管辖；副领事驻柏培拉、泽拉与布尔哈尔；内陆至苦行僧战争结束（1920年）后方行治理。当地诸国依R4于英国首次据约行事时终止：瓦尔桑格利（1894年），伊萨克与哈布尔尤尼斯'
            '（1897年）。1940年8月3日至1941年4月8日为意大利占领（属意属东非）；1960年6月26日以索马里兰国独立。'))
AD.append(d.add_administration(name_en='Italian Somaliland (1889–1941)', name_zh='意属索马里兰（1889—1941年）',
    type='colony', start=1889, end=1941, start_precision=XA, end_precision=XA, admin_polity_ids=ITA, native_polity_id='', present_day_codes='SOM;ETH',
    wikidata='Q319984', certainty=CT, source=X2(W, COW, MJW, HTL),
    note_en='W10 (S326): Italy\'s Somali possessions, from the protectorate treaties with Hobyo and the Majeerteen (1889) and the Benadir ports leased from '
            'Zanzibar and occupied (1893; the Filonardi company, then the Benadir Company 1896–1905), the colony of Somalia (1905/1908), the occupation '
            'of the Shabelle and Juba interior (1907–1914), Oltre Giuba ceded by Britain (1925) and the northern sultanates annexed in the Campaign of the '
            'Sultanates (1925–1927); from 1936 the Governorate of Somalia of Italian East Africa with the Ogaden, to the British conquest (February 1941). '
            'The native states ended under R4: the Hiraab Imamate (1893), the Majeerteen (1894), Hobyo (1903), the Geledi (1908).',
    note_zh='W10（S326）：意大利之索马里属地，始于与霍比奥及马吉尔廷之保护条约（1889年）及向桑给巴尔租借并占领之贝纳迪尔诸港（1893年；菲洛纳尔迪公司，后为贝纳迪尔公司，1896—1905年），'
            '索马里殖民地（1905/1908年），占领谢贝利河与朱巴河内地（1907—1914年），英国割让外朱巴（1925年），苏丹国之战中兼并北方诸苏丹国（1925—1927年）；1936年起为意属东非之索马里省，'
            '含欧加登，至英国征服（1941年2月）。当地诸国依R4终止：希拉卜伊玛目国（1893年），马吉尔廷（1894年），霍比奥（1903年），格勒迪（1908年）。'))

# ------------------------------------------------------------------ 12. flags (§7c): none attested (see s326_flag_check.py)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
PAST = g('C', 'Camel and cattle pastoralism with caravan trade.', '骆驼与牛之游牧及商队贸易。')
CLAN = g('C', 'A sultan with the clan assembly (shir) and customary law (xeer).', '设部族大会（希尔）与习惯法（希尔）之苏丹。')
POET = g('B', 'A rich oral poetry (gabay) and Islamic learning.', '丰富之口头诗歌（加拜）与伊斯兰学术。')
SPEAR = g('C', 'Clan levies with spears and some matchlocks.', '持矛与少量火绳枪之氏族征兵。')
RT = {
  MOG: [CC(g('A', 'Leading port of the coast; its own coinage; gold of Sofala.', '沿岸首要港口；自铸钱币；索法拉之黄金。'), L('a town with walls and allies.', '有城墙与盟友之城镇。'),
           g('B', 'Mosques of 1238 and 1269; Islamic scholarship.', '1238年与1269年之清真寺；伊斯兰学术。'), g('B', 'Weaving of toob benadir; coral-stone building.', '贝纳迪尔布之织造；珊瑚石建筑。'),
           g('C', 'Sultans with a council of the leading lineages.', '设首要世系议会之苏丹。'), ORDY),
        CC(g('B', 'Cloth exports to Egypt and Arabia; Cambay ships.', '布匹输往埃及与阿拉伯；坎贝船只。'), g('C', 'Resisted the Portuguese; bombarded in 1542.', '抵御葡萄牙；1542年遭炮击。'),
           g('B', 'Islamic learning and coinage.', '伊斯兰学术与钱币。'), g('B', 'Multi-storey stone houses (da Gama).', '多层石屋（达伽马）。'),
           g('C', 'Sultans tributary to the Ajuran.', '向阿朱兰纳贡之苏丹。'), ORDY)],
  AJU: [CC(g('B', 'Control of wells and river farming; tribute of the ports.', '控制水井与河岸农业；诸港之贡。'), g('B', 'Wars with the Oromo; resisted the Portuguese inland.', '与奥罗莫交战；于内地抵御葡萄牙。'),
           L('tradition only.', '仅见传说。'), g('C', 'Wells and cisterns attributed to the Ajuran.', '归于阿朱兰之水井与蓄水池。'),
           L('hereditary imams in tradition.', '传说中之世袭伊玛目。'), g('D', 'Tradition of oppressive levies and taxes.', '传说中之苛征重税。'))],
  HIR: [CC(g('C', 'Mogadishu\'s trade with the Hiraab hinterland.', '摩加迪沙与希拉卜内地之贸易。'), g('C', 'Drove out the Ajuran; repulsed French ships (1701).', '逐阿朱兰；击退法国舰船（1701年）。'),
           ORDY, ORDY, g('C', 'Imams heading a clan confederation.', '统率氏族联合之伊玛目。'), ORDY),
        CC(g('C', 'Pastoral and coastal trade of Mogadishu.', '摩加迪沙之游牧与沿海贸易。'), ORDY, ORDY, ORDY, L('imams known by name only.', '伊玛目仅知其名。'), ORDY),
        CC(g('C', 'Trade of Mogadishu through a Zanzibari office.', '经桑给巴尔机构之摩加迪沙贸易。'), g('D', 'Civil war of 1843; Italians took the town.', '1843年内战；意大利取城。'),
           ORDY, ORDY, g('D', 'A divided imamate.', '分裂之伊玛目国。'), g('D', 'About 500 dead in the succession war.', '继承之战死者约五百。'))],
  GEL: [CC(g('C', 'Grain of the lower Shabelle.', '谢贝利河下游之谷物。'), g('C', 'Defeated the Silcis.', '击败西尔奇斯。'), ORDY, ORDY,
           g('C', 'Sultans who were also sheikhs and imams.', '兼为谢赫与伊玛目之苏丹。'), ORDY),
        CC(g('B', 'Grain, cotton and ivory for the coast; tribute from Zanzibar.', '供沿海之谷物、棉花与象牙；桑给巴尔之贡。'), g('B', 'Destroyed the Bardera jama\'a (1843).', '摧毁巴尔德拉宗教团（1843年）。'),
           g('C', 'Qadiriyya learning at Barawa.', '巴拉韦之卡迪里耶学术。'), ORDY, g('B', 'A confederation of clans under the sultan.', '苏丹统率之氏族联合。'),
           g('D', 'Slave labour on the river farms.', '河岸农场之奴隶劳动。')),
        CC(g('B', 'Plantations of the Shabelle with slave labour.', '谢贝利河之种植园与奴隶劳动。'), g('C', 'Defended the Benadir coast.', '保卫贝纳迪尔沿岸。'), ORDY, ORDY,
           g('C', 'Gobroon power restored after 1848.', '1848年后戈布龙势力恢复。'), g('D', 'Slave labour on the river farms.', '河岸农场之奴隶劳动。')),
        CC(g('C', 'Trade declining with the Italian ports.', '意大利据港后贸易衰退。'), g('C', 'Battles of Luuq and Hudur in tradition.', '传说中之卢格与胡杜尔之战。'), ORDY, ORDY,
           g('D', 'The clans drifting away.', '诸部渐离。'), g('D', 'Slave labour on the river farms.', '河岸农场之奴隶劳动。'))],
  ISA: [CC(PAST, SPEAR, POET, ORDY, CLAN, ORDY),
        CC(PAST, SPEAR, POET, ORDY, g('D', 'Succession dispute; the Habr Yunis broke away.', '继承之争；哈布尔尤尼斯分离。'), ORDY),
        CC(g('C', 'Caravans to Berbera and Harar.', '通往柏培拉与哈勒尔之商队。'), SPEAR, POET, ORDY, CLAN, ORDY),
        CC(g('C', 'Caravans to Berbera under Egypt and Britain.', '埃及与英国治下通往柏培拉之商队。'), SPEAR, POET, ORDY,
           g('C', 'Reduced to the Eidagale confederation.', '缩为伊达加莱联合。'), ORDY)],
  HYS: [CC(g('C', 'Trade routes to the Sheikh pass and Burao.', '通往谢赫山口与布劳之商路。'), SPEAR, POET, ORDY, CLAN, ORDY),
        CC(g('C', 'Loot of the Haud; at least 10,000 camels (Haggenmacher).', '豪德之掳获；至少万匹骆驼（哈根马赫）。'), g('B', 'Rayyad wars against the Darod of the Haud.', '对豪德达鲁德人之雷亚德之战。'),
           POET, ORDY, CLAN, ORDY),
        CC(PAST, g('C', 'Civil war between the two sultans.', '二苏丹之内战。'), POET, ORDY, g('D', 'Two rival sultans dividing the country.', '二对立苏丹分治。'), ORDY)],
  MAJ: [CC(g('C', 'Frankincense, gum and salvage on the north-east coast.', '东北海岸之乳香、树胶与船难打捞。'), SPEAR, ORDY, ORDY,
           g('C', 'Sultans with governors (na\'ib).', '设长官（纳伊卜）之苏丹。'), ORDY),
        CC(g('B', 'Frankincense trade and Italian subsidies.', '乳香贸易与意大利津贴。'), g('C', 'Five years\' war with Yusuf Ali.', '与优素福·阿里五年之战。'), ORDY, ORDY,
           g('B', 'Osman Mahamuud\'s centralised rule.', '奥斯曼·马哈茂德之集权统治。'), ORDY)],
  HOB: [CC(g('C', 'Port of Hobyo and the Mudug grazing.', '霍比奥港与穆杜格牧地。'), g('C', 'Hadrami musketeers conquered Mudug.', '哈德拉毛火绳枪手征服穆杜格。'), ORDY, ORDY,
           g('C', 'Sultan with governors (na\'ib).', '设长官（纳伊卜）之苏丹。'), ORDY),
        CC(g('C', 'Italian subsidies and arms.', '意大利津贴与军火。'), g('C', 'Wars with the Majeerteen and the Dervishes.', '与马吉尔廷及苦行僧之战。'),
           g('B', 'Osman Yusuf Kenadid\'s circle (the Osmanya script later).', '奥斯曼·优素福·凯纳迪德之圈子（后创奥斯曼亚文字）。'), ORDY,
           g('C', 'Sultan with governors (na\'ib).', '设长官（纳伊卜）之苏丹。'), ORDY)],
  DER: [CC(g('D', 'Livestock raiding; war economy.', '掠畜；战时经济。'), g('A', 'Held off British, Italian and Ethiopian forces.', '抵御英国、意大利与埃塞俄比亚军队。'),
           g('A', 'The Sayyid\'s poetry, a classic of Somali literature.', '赛义德之诗，为索马里文学经典。'), ORDY,
           g('C', 'The Sayyid with the Khususi council.', '赛义德与胡苏西议会。'), g('D', 'Famine and massacres of rival clans.', '饥荒与屠戮敌对诸部。')),
        CC(g('D', 'Livestock raiding; war economy.', '掠畜；战时经济。'), g('A', 'Victory at Dul Madoba (1913).', '杜尔马多巴之胜（1913年）。'),
           g('A', 'The Sayyid\'s poetry, a classic of Somali literature.', '赛义德之诗，为索马里文学经典。'), g('B', 'Stone forts at Taleh built by Yemeni masons.', '也门石匠所建塔勒石堡。'),
           g('C', 'The Sayyid with the Khususi council.', '赛义德与胡苏西议会。'), g('D', 'Mass deaths in the war; the 1920 bombing.', '战争中大量死亡；1920年轰炸。'))],
  WAR: [CC(g('C', 'Frankincense and gum ports.', '乳香与树胶港口。'), SPEAR, ORDY, ORDY, L('garaads known from tradition.', '加拉德见于传说。'), ORDY),
        CC(g('B', 'Las Khorey\'s frankincense trade and shipbuilding.', '拉斯科雷之乳香贸易与造船。'), SPEAR, ORDY, g('C', 'Stone towers of Las Khorey.', '拉斯科雷之石塔。'),
           g('C', 'Provincial garaads collecting for the ruler.', '为统治者征收之各省加拉德。'), ORDY),
        CC(g('B', 'Frankincense exports through the Banians.', '经印度商人之乳香输出。'), SPEAR, ORDY, g('C', 'Stone towers of Las Khorey.', '拉斯科雷之石塔。'),
           g('C', 'Provincial garaads collecting for the ruler.', '为统治者征收之各省加拉德。'), ORDY)]}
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
