"""S319 — S3-G14-B5: the savanna kingdoms (S314 R3 a) — the Luba Empire (P00811), the Lunda Empire (P00758) and the Kuba Kingdom (P00825)
re-phased and their ruler lists checked; the Yeke Kingdom (P01016) re-phased; P01019 relabelled Tippu Tip's state and re-dated; the Kingdom
of Kazembe added from its first ruler installed at the Luapula court (S314 C030, R3 a); the Yaka Kingdom (C020) and the Vira Kingdom (C028)
added after their tests; Kazembe before 1805, the Luba and Lunda satellites (C021), the Luba fire kingdoms, the Boma Kingdom and Mwene Muji
(C016), Ngongo Lutete's Tetela state (C038) and the other Kivu kingdoms (C028) tested and recorded.
Standards v1.61.
Every ruler row checked against the English Wikipedia ("List of rulers of Luba", "Luba Empire", "List of rulers of the Lunda Empire",
"Lunda Empire", "List of kings of Kuba", "Kuba Kingdom", "Yeke Kingdom", "Msiri", "Tippu Tip's state", "Tippu Tip", "Kazembe",
"Kasongo Lunda Territory", "Yaka people", "Vira people") and an independent list: WorldStatesmen "Congo (Kinshasa) traditional states"
(Luba, Ruund, Kuba, Katanga, Kasongo Luunda, Kabare, Ngweshe, Vira and the others) and "Zambian traditional states" (Kazembe), read
2026-11-29; independent extracts: Encyclopaedia Africana (Mushid a Nambing, Kasongo Nyembo I, Lukwesa Ilunga), Cunnison (JAH 1961),
Reefe (The Rainbow and the Kings, to 1891), Britannica (Lunda empire, Kazembe), Torday (1922) on the Kiamfu. Cliopatria v0.21:
"Kingdom of Lunda" 1709–1889 (crosswalked); nothing for Luba, Kuba, Yeke, Tippu Tip, Kazembe, Yaka or Vira.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations, crosswalk and ratings (rubric v2.1).
No flags (§7c: none attested). No administrations: the Congo Free State is a polity (S314 R1 a, added in B6); North-Eastern Rhodesia
and Portuguese Lunda go to G16.
PROPOSED and APPLIED 2026-11-29 (S319; Xuhui: "All approved", D1–D6 a). Report notes/sessions/2026-11-29-S319-G14-B5.md. Templates: changes/S318_G14_B4.py, changes/S316_G14_B2.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The end of Lunda: 'a' 1896 (the Chokwe held the capital 1887–1897 while the Mwaant Yav Mushid held the country; his treaty with
     Michaux, by which the Congo Free State took up the war against the Chokwe, R4 a) | 'b' 1887 (the Chokwe victory at Kawend).
  D2 The end of Luba: 'a' 1891 (Kasongo Nyembo recognised the Free State's suzerainty and Delcommune made war on his rival Kabongo,
     R4 a; Reefe ends the empire in 1891) | 'b' 1889 (the division into two lines, the legacy end).
  D3 Kazembe's start (R3 a): 'a' 1805 (Kazembe IV, the first Mwata Kazembe chosen at the Luapula court; Lukwesa Ilunga had been designated
     by the Mwaant Yav, c. 1750) | 'b' c. 1760 (Lukwesa's designation read as investiture within the house).
  D4 Kazembe under Msiri (1870–1891): 'a' one span (no Mwata Kazembe named as chosen by Msiri; Lukwesa Mpanga and Kanyembo Ntemena took
     the throne by war) | 'b' a gap 1870–1891 (Msiri "influenced the appointment of his successors", V1).
  D5 The Shi kingdoms of Kabare and Ngweshe: 'a' recorded `defer` to the G15 Rwanda batch (Rwabugiri's conquest of Bushi and his
     tribute chiefs to be read with Rwanda's sources) | 'b' added now (Kabare c. 1760–1900, Ngweshe c. 1850–1900).
  D6 The end of Tippu Tip's state: 'a' 1887 (Tippu Tip accepted the Free State governorship of Stanley Falls, 24 February 1887; S41) |
     'b' 1893 (Kasongo taken by Dhanis, Sefu killed).
Run from the repo root:  python changes/S319_G14_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S319')
DATE = '2026-11-29'
W = 'enwiki'
LUB, LUN, KUB, YEK, TIP = 'P00811', 'P00758', 'P00825', 'P01016', 'P01019'
POR, UK, ZAN, RWA, BEL = 'P00528', 'P00859', 'P01014', 'P00594', 'P00974'
TAG = ('S3-G14-B5 (S319): ', 'S3-G14-B5（S319）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, UN, XA = 'circa', 'floruit', 'unknown', 'exact'

# ------------------------------------------------------------------ sources (2026-11-29); keys must not shadow the precision constants (S304)
S = dict(
    LBW=('enwiki_luba_g14b5', 'English Wikipedia, "List of rulers of Luba" (table), "Luba Empire" (read through the API in the built-in browser, S319)',
         'https://en.wikipedia.org/wiki/List_of_rulers_of_Luba',
         'List: foundation 1585; Kongolo c. 1585–c. 1620, Ilunga Kalala c. 1620–c. 1640, Kasongo Mwine Kibanza c. 1640–c. 1650, Ngoi Sanza c. 1650–c. 1670, '
         'Kasongo Kabundulu c. 1670–c. 1685, Kumwimba c. 1685–c. 1700, Kasongo Bonswe c. 1700–c. 1715, Mwine Kombe Dai c. 1715–c. 1740, Kadilo c. 1740–c. 1742, '
         'Kekenya c. 1742–c. 1749, Kaumbo c. 1749–c. 1769, Miketo (Nkongolo Mwamba) c. 1769–c. 1780, Ilunga Sunga c. 1780–1809, Kasongo Mukaya c. 1800 (in '
         'rebellion), Kumwimba Ngombe 1809–1837, Ndai Mujinga 1837 (usurper), Ilunga Kabale 1837–1864, Muloba 1864–1865, Kitamba 1865–1869, Kasongo a Kalombo '
         '1869–1886, Nday a Mande 1886–1889; division into the Kasongo and Kabongo lineages 1889 (Kasong\'wa Nyembo 1889 – October 1917). Luba Empire: founding '
         'dated from the 8th to the 15th century by Congolese historians, the 18th by Reefe; Nkongolo a mukalanga, Kalala Ilunga the sacred king (mulopwe) at '
         'Mwibele and Munza; Kasongo Bisonwe became Kasongo Kabundulu; expansion 1700–1860 by tribute; the fire kingdoms of Kyombo Mkubwa (before 1810), Buki and '
         'Katondo; Kanyok and Kalundwe resisted; split in 1889 by a succession dispute, then the Congo Free State.'),
    LNW=('enwiki_lunda_g14b5', 'English Wikipedia, "List of rulers of the Lunda Empire", "Lunda Empire", "Mwata Yamvo" (built-in browser, S319)',
         'https://en.wikipedia.org/wiki/List_of_rulers_of_the_Lunda_Empire',
         'Mwaantaangaand Mwaaka c. 1500 … Yaav II a Nawej c. 1660–c. 1687; Mwaant Yaav Mbal I c. 1687–c. 1719, Mukas Munying Kabalond c. 1719–c. 1720, Muteb I '
         'Kat Kateng c. 1720–c. 1748, Mukas Waranankong c. 1748–c. 1766, Naweej I c. 1766–1775, Cikomb Yaav Italesh 1775–1800, Naweej II a Ditend 1800–1852, '
         'Mulaj a Namwan 1852–1857, Cakasekene Naweej 1857, Muteb II a Cikomb 1857–1873, Mbal II 1873–1874, Mbumb I Muteb a Kat 1874–1883, Cimbindu a Kasang '
         '1883–1884, Kangapu Naweej 1884–1885, Mudib 1885–1886, Mutand Mukaz 1886–1887, Mbal III a Kalong 1887; under the Congo Free State Mushidi I a Nambing '
         '1887–1907, Muteb a Kasang 1907–1920 (in rebellion from 1898). Lunda Empire: the title Mwant Yav c. 1665, the first well-attested ruler Nawej c. 1695; '
         'Kanyok killed Nawej; 150,000 km² by 1680, about 300,000 at its height; the Musumba; ended by the Chokwe invasion; 1884 divided between Angola, the '
         'Free State and British Rhodesia.'),
    KBW=('enwiki_kuba_g14b5', 'English Wikipedia, "List of kings of Kuba", "Kuba Kingdom" (built-in browser, S319)', 'https://en.wikipedia.org/wiki/List_of_kings_of_Kuba',
         'List after Torday and Joyce (1910) and Vansina: Shamba Bolongongo (Shyaam aMbul aNgoong) c. 1630, Bongo Lenge c. 1640, Golo Bosh c. 1650, Bom Bosh, Kongo '
         'Kama Bomanchala, Bo Kama Bomanchala c. 1680 (a solar eclipse in his reign), Golo Boke, Bokere Boke, Kotem Boke c. 1695, Golo Shanga, Misha Mishanga '
         'Shanga c. 1710, Bokare Che, Bushabun Che, Koto Che c. 1740, Misha Pelenge Che, Bope Pelenge I c. 1775, Kata Mbula c. 1785, Mikope Mbula c. 1800, Bope '
         'Mobinji c. 1835–late 1885/1886, Mikope Mobinji 1885/86–before 1892, Koto Mboke before 1892–1896, Mishanga Pelenge 1896–1900, five kings in 1900, Kwete '
         'Peshanga Kena 1902–1916. Kuba Kingdom: Shyaam a-Mbul united the chiefdoms about 1625; a king (nyim) of the Bushoong with a council of the subgroups, '
         'titled offices, courts; Misha mi-Shyaang a-Mbul introduced the ndop figures after 1700; Kuete Mbogi and Koto Nche extended Kuba south along the Kasai '
         'in the 18th century; apex in the mid-19th century; Europeans first arrived 1884.'),
    YTW=('enwiki_yeke_tippu_g14b5', 'English Wikipedia, "Yeke Kingdom", "Msiri", "Tippu Tip\'s state", "Tippu Tip", "Gongo Lutete" (built-in browser, S319)',
         'https://en.wikipedia.org/wiki/Yeke_Kingdom',
         'Yeke: from about 1856 to 1891 under one king, Msiri, a Nyamwezi appointed successor to a Wasanga chief; about half a million km² at its height; capital '
         'Bunkeya (60,000–80,000 people in 1891); with Tippu Tip killed Mwata Kazembe in 1870 and influenced the appointment of his successors; Arnot 1886; '
         'Sharpe\'s treaty refused (November 1890); the Stairs expedition killed Msiri on 20 December 1891 and installed Mukanda-Bantu as a chief. Tippu Tip\'s '
         'state (1860–1894): capital Kasongo; Tippu Tip took Utetera between 1867 and 1874 and ruled it with a tributary system, loyal in name to Zanzibar; set '
         'out on 12 May 1867; accepted the governorship of the Stanley Falls district on 24 February 1887; retired to Zanzibar 1891; Sefu killed 20 October 1893. '
         'Ngongo Lutete controlled Ngandu on the upper Lomami, joined Tippu Tip (1886), fought for Sefu, changed sides late in 1892 and was executed in September 1893.'),
    KZW=('enwiki_kazembe_g14b5', 'English Wikipedia, "Kazembe" (text and the list of Mwata Kazembe chiefs) (built-in browser, S319)', 'https://en.wikipedia.org/wiki/Kazembe',
         'List: I Ng\'anga Bilonda 1740–5, II Kanyembo Mpemba 1745–60, III Lukwesa Ilunga 1760–1805, IV Kanyembo Keleka Mayi 1805–1850, V Kapumba Mwongo Mfwama '
         '1850–1854, VI Chinyanta Munona 1854–1862, VII Mwonga Nsemba 1862–70, VIII Chinkonkole Kafuti 1870–72, IX Lukwesa Mpanga 1872–83 and 1885–86, X Kanyembo '
         'Ntemena 1883–85 and 1886–1904. Text: Kazembe II crossed the Luapula and conquered the Shila; the Portuguese reported a force of 20,000; expeditions 1796, '
         '1798 (Lacerda), 1802, 1831 (Monteiro and Gamitto) rebuffed; Livingstone at the capital 1867–1868; Msiri took the western territory in the 1860s; the '
         'Luapula divided 1894; Kazembe X signed Sharpe\'s treaty (1890), refused the BSAC tax collector and defeated his force (1897); the 1899 expedition burnt '
         'the capital and Kazembe accepted British rule; the capital rebuilt at Mwansabombwe.'),
    YVW=('enwiki_yaka_vira_g14b5', 'English Wikipedia, "Kasongo Lunda Territory" (list of rulers), "Yaka people", "Vira people", "Uvira", "Boma Kingdom", "Mwene '
         'Muji", "Kanyok Kingdom", "Bushi (region)" (built-in browser and search extracts, S319)', 'https://en.wikipedia.org/wiki/Kasongo_Lunda_Territory',
         'Kasongo Lunda: foundation c. 1700; Muteeba Kadi ?–1859, Naweesi 1859–1886, Tsiimba Mukuumbi 1886–1894, Lukookisa 1894–1902. Yaka people: the Lunda '
         'under Kabamba conquered the Kwango in the 17th century (or subordinated an earlier kingdom in the 1730s); Dhanis\'s negotiation (1890) and two wars with '
         'the Free State (1892, 1893), the kabamba killed in 1893. Vira: the BeneLenghe dynasty from 1645: Lenghe I Ilunga 1645–1670, Mubila Munanila 1671–1709, '
         'Kibwe Mabingo 1709–1735, Muluta I Kibwe 1735–1763, Kinyunda Kye Lugongo 1763–1798, Mbuti II Lenge 1798–1830, Muluta II Muvuluma 1830–1871, Nambuza '
         'Mukangwa 1871–1897, Muluta III Nakumika 1898–1932; the king took up Islam and supported the slave traders (19th century). Uvira: a Free State post founded '
         'by Lieutenant Chargeois in 1898. Boma: split from Mwene Muji in the early 17th century, fifteen "kings" in the 1640s; Mwene Muji\'s earliest remembered '
         'king Dwantole in the mid-19th century. Kanyok: refused Kalundwe\'s tribute and killed Nawej of Lunda in the early 18th century. Bushi: four kingdoms about '
         '1880 (Nabushi, Ngweshe, Katana, Karhongo).'),
    WSC=('worldstatesmen_congo_zambia_g14b5', 'WorldStatesmen, "Congo (Kinshasa) traditional states" and "Zambian traditional states" (built-in browser, S319)',
         'https://www.worldstatesmen.org/Congo-Kinshasa_native.html',
         'Luba: founded 1585; kings undated to Kekenya (Kalala Ilunga, Ilunga Mwila, Kasongo Mwine Kibanza, Kasongo Bunswe, Kasongo Kabundulu, Ngoye Sanza, Kumwinibe '
         'Mputu, Ndaye Mwine Nkombe, Kadilo, Kekenya), Ilunga Nsungu 1781–1809, Kasongo Kukaya c. 1800 in rebellion, Kumwimba Ngombe 1809–1837, Ndaye Muzinga 1837 '
         '(usurper), Ilunga Kabale 1837–1864, Maloba Konkola 1864–1865, Kitamba 1865–1869, Kasongo Kalombo 1869–1886, Nday Mande 1886–1889; the Kasongo line from '
         '1889 (Kasongo Ngembo to October 1917) and the Kabongo line (Kabongo Kumwimba Tshimbu 1889–1946). Ruund: the same names and dates as the enwiki list, '
         'style Mwaant Yaav from 1690; Mushid I a Nambing 1887–1907. Kuba: Kot aMbul 1776–1810, Miko miMbul 1810–1840, Mbop aMabiinc maMbul 1840–1885, Miko '
         'aMabiinc maMbul 1885–1890, Kot aMbweeky aMileng 1890–1896, Misha aPelyeeng 1896–1900, four kings 1900, Mbop aKyeen 1900–1901. Katanga (Gareganze): '
         'Panda ?–1856, Msiri ruler 1856–1880 and mwami 1880 – 20 December 1891, Mukanda-Bantu from 20 December 1891. Kasongo Luunda (Yaka): founded c. 1700; kyambvu '
         'Muteeba Kadi ?–1859, Naweesi 1859–1886, Tsiimba Mukuumbi 1886–1894, Lukookisa 1894–1902. Vira: founded 1645 under the BeneLenghe dynasty, the same rulers '
         'and dates as enwiki. Kabare: c. 1380; undated Nabushi I–XVIII, Nabushi XIX Mwerwe (d. 1760), XX Birhenjira 1760–1799, XXI Buhongera 1799–c. 1809, XXII '
         'Makombe c. 1809–1859, XXIII Byaterana 1859–1889, XXIV Rutaganda 1889–1919 (regent Mugenyi 1889–1892). Ngweshe: undated I–V, VI Bichinga ?–c. 1850, VII '
         'Chirimwentale c. 1850–c. 1860, VIII Kwibuka II c. 1860–1863, IX Rugenge II 1863–1889, X Lushamba 1889–c. 1890, XI Lirangwe c. 1890–1892, XII Ruhongeka '
         'c. 1892–1913. Buhavu: undated kings (Lukara Kamarogosa I c. 1800). Masisi (Bahunde): undated to Biiri Lukeba (d. 1922). Basibula: Mwendanga 1796–18.., '
         'Kabego 18..–1896. Banyarwanda: Natte Rugamba I 1796–1850, Kabego c. 1850–18... Zambia, Kazembe: c. 1710 founded; Kazembe I c. 1710–c. 1740, II c. '
         '1740–c. 1760, III Ilunga Lukwesa c. 1760 – October 1805, IV Kanyembo II Keleka Mayi 1805–1850, V Kapumba Mwonga I 1850–1854, VI Cinyanta I Munona '
         '1854–1862, VII Mwonga II Nsemba 1862–1870, VIII Cinkonkole Kafuti 1870–1872, IX Lukwesa I Mpanga 1872–1883 and 1885–1886, X Kanyembo III Ntemena '
         '1883–1885 and 1886–1904; British South Africa Company protectorate 1899.'),
    INS=('savanna_independent_g14b5', 'Encyclopaedia Africana, "Mushid a Nambing", "Kasongo Nyembo I", "Lukwesa Ilunga" (web fetch); Cunnison, "Kazembe and the '
         'Portuguese 1798–1832", JAH 2 (1961) (Cambridge abstract); Reefe, The Rainbow and the Kings: A History of the Luba Empire to 1891 (contents page); '
         'Britannica, "Lunda empire", "Kazembe", "Kibangu Keleka"; Chama, UNZA dissertation on tribute in Mwata Kazembe\'s kingdom; Torday, Notes ethnographiques '
         '(1922, congoforum.be) (search extracts, S319)', 'https://encyclopaediaafricana.com/?p=15814',
         'Mushid a Nambing seized power with Chokwe help and assumed it in 1887 after Mbal a Kalong\'s two months; his capital Kawend; the Chokwe defeated him at '
         'Kawend (1887) and occupied the Lunda country 1887–1897; at Kalambakatshak (1896) he recognised the Free State\'s sovereignty in return for help against '
         'the Chokwe; Kapanga post 1902; revolt 1903, the Free State backed Muteb a Kasang, Mushid executed 1907. Britannica: Free State forces in the north-east '
         '1898; guerrilla war to 1909. Kasongo Nyembo came to power about 1885 against his brothers; by 1891 five pretenders killed and his brother Kabongo '
         'proclaimed himself mulopwe over the north; in 1891–1892 the expeditions of Delcommune, Bia and Francqui; Kasongo Nyembo recognised the state\'s '
         'suzerainty and Delcommune attacked Kabongo; the Batetela mutineers with Kabongo (1896); arrested October 1917. Reefe ends the Luba empire in 1891. '
         'Lukwesa Ilunga: designated at about ten years old by the Mwant Yav (c. 1750) as the next Kazembe; succeeded Kanyimbu about 1760; sent gifts to the Mwant '
         'Yav; turned back Lacerda\'s party (1798); died October 1805, succeeded by his son Chibang Chelek (Kazembe IV). Cunnison: 1760–1860 under "two powerful '
         'monarchs, Mwata Yamvo in the west and Kazembe in the east", Mwata Yamvo the senior. Torday: the Kiamfu\'s power was broken by the Congo State a few years '
         'earlier; any tribute to the Muata Yamvo nominal.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms
for f_, wiki, src in [
        (dict(id='place.mwansabombwe', en='Mwansabombwe', zh='姆万萨邦布韦', note_en='Seat of the Mwata Kazembe in the Luapula valley; earlier capitals stood near the Mofwe lagoon (Kanyembo, visited by Livingstone in 1867)', note_zh='卢阿普拉河谷姆瓦塔卡宗贝之驻地；早期都城位于莫夫韦潟湖附近（坎延博，1867年利文斯通所访）',
              modern_en='Mwansabombwe', modern_zh='姆万萨邦布韦', country='ZMB'), 'Kazembe (Mwansabombwe)', 'KZW'),
        (dict(id='place.kasongo_lunda', en='Kasongo Lunda', zh='卡松戈隆达', note_en='Seat of the kyambvu of the Yaka on the Kwango', note_zh='宽果河畔亚卡人之基安布武驻地',
              modern_en='Kasongo Lunda', modern_zh='卡松戈隆达', country='COD'), 'Kasongo Lunda', 'YVW'),
        (dict(id='place.uvira', en='Uvira', zh='乌维拉', note_en='The country of the Bavira on the north-west shore of Lake Tanganyika; the BeneLenghe kings at Lugongo and Kala (the point is that of Uvira)', note_zh='坦噶尼喀湖西北岸巴维拉人之地；贝内伦盖诸王居卢贡戈与卡拉（坐标取乌维拉）',
              modern_en='Uvira', modern_zh='乌维拉', country='COD'), 'Uvira', 'YVW')]:
    d.add_term('places', source=globals()[src], **f_)
    d.request_wikidata('places', f_['id'], wiki)
for vid, en, zh, iso, wiki, src in [('lang.bemba', 'Bemba', '本巴语', 'bem', 'Bemba language', 'KZW'),
                                    ('lang.yaka', 'Yaka', '亚卡语', 'yaf', 'Yaka language (Congo–Angola)', 'YVW'),
                                    ('lang.fuliiru', 'Fuliiru (Kivira)', '富利鲁语（基维拉语）', 'flr', 'Fuliiru language', 'YVW')]:
    d.add_term('languages', source=globals()[src], id=vid, en=en, zh=zh, parent='lang.bantu', level='language', iso639_3=iso)
    d.request_wikidata('languages', vid, wiki)
for vid, en, zh, wiki in [('eth.yaka', 'Yaka', '亚卡', 'Yaka people'), ('eth.vira', 'Vira (Bavira)', '维拉（巴维拉）', 'Vira people')]:
    d.add_term('ethnic_groups', source=YVW, id=vid, en=en, zh=zh, parent='eth.bantu', level='people')
    d.request_wikidata('ethnic_groups', vid, wiki)
for tid, en, zh, nen, nzh, src in [
        ('title.mwata_kazembe', 'Mwata Kazembe', '姆瓦塔卡宗贝', 'Ruler of the eastern Lunda kingdom on the Luapula; mwata ("general") Kazembe, a title first given by the Mwaant Yav; kept untranslated (A.4)', '卢阿普拉河东隆达王国之统治者；“姆瓦塔”（将军）卡宗贝，初由姆万特亚夫所授之称号；保留原称（A.4）', 'KZW'),
        ('title.kyambvu', 'Kyambvu', '基安布武', 'Ruler of the Yaka of Kasongo Lunda on the Kwango ("Kiamfu" in colonial sources), a Lunda title; kept untranslated (A.4)', '宽果河卡松戈隆达亚卡人之统治者（殖民资料作“基安富”），隆达称号；保留原称（A.4）', 'YVW')]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='m', source=globals()[src])


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def SP(s, e, sp, ep, cert, src, nen, nzh):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)


SRC_LUB = ';'.join((W, LBW, WSC, INS))
SRC_LUN = ';'.join((W, LNW, WSC, INS))
SRC_KUB = ';'.join((W, KBW, WSC))
SRC_YEK = ';'.join((W, YTW, WSC))
SRC_TIP = ';'.join((W, YTW))
SRC_KAZ = ';'.join((W, KZW, WSC, INS))
SRC_YAK = ';'.join((W, YVW, WSC, INS))
SRC_VIR = ';'.join((W, YVW, WSC))

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = (LUB, LUN, KUB, YEK, TIP)
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. legacy polities: labels and spans (D1 a, D2 a, D6 a)
d.set_polity(LUB, source=SRC_LUB, enwiki='Luba Empire', wikidata='Q1768252', evidence_tier='B', present_day_codes='COD')
assert [(s['start'], s['end']) for s in d.spans(LUB)] == [('1585', '1889')]
d.set_span(LUB, 1, start=1585, end=1891, start_precision=CA, end_precision=XA, certainty=DP, source=SRC_LUB,
           note_en=TAG[0] + 'The kingdom of the mulopwe in the Upemba depression and the grasslands between the Lualaba and the Lomami. Counted from c. 1585, the '
           'traditional founding (both lists): Kalala Ilunga, the hunter-king of the tradition, overthrew the conqueror Nkongolo and ruled as sacred king at Munza; '
           'Congolese historians date the founding from the 8th to the 15th century, Reefe and Roberts treat the founders as myth and the kingdom as an 18th-century '
           'state (kept under I4 v1.16, clause 1; disputed). The mulopwe ruled with the bamfumu nobles and the Mbudye society; dead kings\' villages became shrines '
           '(kitenta). From about 1700 Luba armies raised tribute from the Songye and the lands east to Lake Tanganyika, and in the 19th century fire kingdoms held '
           'the royal embers for a reign (I5, X1394). Swahili and Nyamwezi traders and the Yeke wars weakened the kingdom from the 1860s; after Kasongo Kalombo '
           '(d. 1886) his brothers fought for the throne and in 1889 Kasongo Nyembo and Kabongo divided it. D2 a: ends when Kasongo Nyembo recognised the '
           'suzerainty of the Congo Free State and Delcommune\'s expedition made war on his rival Kabongo (1891; R4 a); Reefe ends the empire in 1891 (the legacy end '
           '1889 is the division). Nominal end: none (the Kasongo and Kabongo lines kept the title of mulopwe as chiefs; Kasongo Nyembo arrested in 1917). Evidence '
           'tier B (I4 v1.24): first contemporary record 1874 (Cameron at Kasongo Kalombo\'s court), after the midpoint (1738).',
           note_zh=TAG[1] + '乌朋巴洼地及卢阿拉巴河与洛马米河间草原上穆洛佩之王国。自约1585年起算，即传统立国之年（两表皆然）：传说中之猎人王卡拉拉·伊隆加推翻征服者恩孔戈洛，于蒙扎为神圣'
           '之王；刚果史家定立国于8至15世纪，里夫与罗伯茨视开国诸王为神话、王国为18世纪国家（依I4 v1.16第1款保留；存疑）。穆洛佩与班富穆贵族及姆布迪耶会共治；先王之村成为圣祠'
           '（基滕塔）。约1700年起卢巴军向松耶人及东至坦噶尼喀湖之地征取贡赋，19世纪“火之王国”于一王在位期间持王家余烬（I5，X1394）。1860年代起斯瓦希里与尼扬韦齐商人及耶凯之战削弱王国；'
           '卡松戈·卡隆博（卒于1886年）死后诸弟争位，1889年卡松戈·恩耶姆博与卡邦戈分治之。D2 a：以卡松戈·恩耶姆博承认刚果自由邦宗主权、德尔孔米纳远征军攻其对手卡邦戈而止（1891年；'
           'R4 a）；里夫亦以1891年为帝国之终（旧有终年1889年为分裂之年）。名义终止：无（卡松戈与卡邦戈两支以酋长身份保留穆洛佩称号；卡松戈·恩耶姆博于1917年被捕）。证据等级B（I4 '
           'v1.24）：最早同时代记载为1874年（卡梅伦至卡松戈·卡隆博之廷），在中点（1738年）之后。')

d.set_polity(LUN, source=SRC_LUN, enwiki='Lunda Empire', wikidata='Q1796223', evidence_tier='B', present_day_codes='COD;AGO')
assert [(s['start'], s['end']) for s in d.spans(LUN)] == [('1665', '1887')]
d.set_span(LUN, 1, start=1665, end=1896, start_precision=CA, end_precision=XA, certainty=DP, source=SRC_LUN,
           note_en=TAG[0] + 'The Lunda (Ruund) kingdom of the Mwaant Yaav at the Musumba on the upper Kasai tributaries, the senior court of the Lunda '
           'commonwealth. Counted from c. 1665, when the son of Cibind Yirung and Ruwej took the paramount title (enwiki; the first well-attested ruler, Nawej, c. '
           '1695): the earlier Mwaantaangaand are known only from the king lists (I4 v1.16, clause 2; S34). Perpetual kingship and positional succession tied the '
           'title-holders sent out with armies to the court; the karula electors and the queen mother (Rukonkesh) chose the king. The kingdom pushed west past the '
           'Kasai and sent title-holders east to the Luapula (Kazembe, separate from 1805, R3 a) and west to the Kwango (the Yaka kingdom); satellites that kept '
           'the Mwaant Yaav\'s appointment are members (I5, X1393). From the 1850s the succession wars drew in Chokwe mercenaries; in 1887 Mushid a Nambing took power '
           'with Chokwe help, and his former allies defeated him at Kawend and held the capital for ten years while he and his brother Kawel held the country (not a '
           'gap, §3.3a). D1 a: ends with Mushid\'s treaty with Lieutenant Michaux at Kalambakatshak (1896), recognising the Free State\'s sovereignty in return for its '
           'war against the Chokwe (R4 a; the legacy end 1887 is the Chokwe victory). Traditional (nominal) start: c. 1500 (Mwaaka, the first Mwaantaangaand in '
           'both lists). Nominal end: none (the Mwaant Yaav continued as a paramount chief; Mushid deposed by the Free State in 1903 and executed in 1907). Evidence '
           'tier B (I4 v1.24): first contemporary record 1806 (the pombeiros at the Musumba), after the midpoint (1780).',
           note_zh=TAG[1] + '姆万特亚夫于开赛河上游诸支流间穆松巴所建之隆达（鲁恩德）王国，隆达共同体之宗主朝廷。自约1665年起算，时契宾德·伊伦与鲁韦之子取得最高称号（英文维基；最早'
           '确证之统治者纳韦杰约在1695年）：此前之姆万坦岗德仅见于王表（I4 v1.16第2款；S34）。永续王权与位置继承将率军外派之持衔者系于朝廷；卡鲁拉选王者与王太后（鲁孔凯什）推选国王。王国'
           '西越开赛河，向东派持衔者至卢阿普拉河（卡宗贝，1805年起分立，R3 a），向西至宽果河（亚卡王国）；仍受姆万特亚夫委任之附属国为成员（I5，X1393）。1850年代起继承战争引入乔奎'
           '雇佣兵；1887年穆希德·阿·南宾借乔奎人之助掌权，其昔日盟友于卡文德败之并据都城十年，其间穆希德与其弟卡韦尔据守国土（非中断，§3.3a）。D1 a：以穆希德于卡兰巴卡查克与米肖中尉'
           '所订条约而止（1896年），承认自由邦主权以换取其对乔奎人作战（R4 a；旧有终年1887年为乔奎人之胜）。传统（名义）起始：约1500年（两表首位姆万坦岗德姆瓦卡）。名义终止：无（姆万特亚夫'
           '以最高酋长身份延续；穆希德于1903年为自由邦所废，1907年被处决）。证据等级B（I4 v1.24）：最早同时代记载为1806年（庞贝罗商队至穆松巴），在中点（1780年）之后。')

d.set_polity(KUB, source=SRC_KUB, enwiki='Kuba Kingdom', wikidata='Q209327', evidence_tier='B', present_day_codes='COD')
assert [(s['start'], s['end']) for s in d.spans(KUB)] == [('1625', '1900')]
d.set_span(KUB, 1, start=1625, end=1900, start_precision=CA, end_precision=XA, certainty=PB, source=SRC_KUB,
           note_en=TAG[0] + 'The Kuba kingdom of the nyim of the Bushoong between the Sankuru, the Lulua and the Kasai, over the Kete, Coofa, Mbeengi and '
           'other peoples. Counted from c. 1625, when Shyaam aMbul aNgoong united the chiefdoms (enwiki; c. 1630 in the list, 1600 in WorldStatesmen); the kings '
           'before him in Torday\'s list are tradition. A council of the subgroups, titled offices held by half the Bushoong men in the 1880s, courts and a police '
           'gave the kingdom its institutions; the kings before the 19th century are dated by tradition and an eclipse in the reign of Bo Kama Bomanchala. Wissmann '
           'and Wolf reached the area in 1884–1885 and the Presbyterian Sheppard the capital in 1892. Ends with the conquest by the Congo Free State (1900): tax '
           'demands from Luluabourg with Zappo Zap levies (1899) and the Free State\'s expedition to the capital in 1900, the year of five kings (both lists). '
           'Nominal end: none (the nyim continued under indirect rule and reigns today; Kot áMbweeky III from 1969). Evidence tier B (I4 v1.24): first contemporary '
           'record 1884 (Wissmann), after the midpoint (1762).',
           note_zh=TAG[1] + '桑库鲁河、卢卢阿河与开赛河之间布雄族尼姆所建之库巴王国，统辖凯特、科法、姆本吉诸族。自约1625年起算，时沙阿姆·阿姆布尔·阿恩贡统一诸酋邦（英文维基；列表作'
           '约1630年，WorldStatesmen作1600年）；托尔代王表中其前诸王为传说。诸族会议、1880年代布雄族男子半数所持之封衔、法庭与警察构成王国制度；19世纪以前诸王据传说及博·卡马·博曼'
           '查拉在位时之日食系年。魏斯曼与沃尔夫于1884—1885年抵达，长老会传教士谢泼德于1892年至都城。以刚果自由邦之征服而止（1900年）：卢卢阿堡借扎波扎普人征税（1899年），自由邦远征军'
           '于1900年抵都城，是年五王相继（两表皆然）。名义终止：无（尼姆于间接统治下延续，至今在位；1969年起为科特·阿姆布韦基三世）。证据等级B（I4 v1.24）：最早同时代记载为1884年'
           '（魏斯曼），在中点（1762年）之后。')

d.set_polity(YEK, source=SRC_YEK, enwiki='Yeke Kingdom', wikidata='Q3321385', evidence_tier='A', present_day_codes='COD')
assert [(s['start'], s['end']) for s in d.spans(YEK)] == [('1856', '1891')]
d.set_span(YEK, 1, start=1856, end=1891, start_precision=CA, end_precision=XA, certainty=PB, source=SRC_YEK,
           note_en=TAG[0] + 'The Garanganze (Yeke) kingdom of Msiri in south-eastern Katanga, its capital Bunkeya. Counted from c. 1856, when Msiri, a Nyamwezi '
           'trader, settled among the Wasanga with Kazembe\'s leave and was made successor to the chief Panda after defeating his enemies (both sources; '
           'WorldStatesmen gives earlier Katanga chiefs from c. 1700, a chiefdom under Kazembe). With Yeke traders\' guns he conquered his neighbours and Kazembe\'s '
           'lands west of the Luapula, took the style mwami (1880, WorldStatesmen) and held the copper and ivory route between Benguela and the east coast, about '
           'half a million km² at his height (enwiki). Ends when the Stairs expedition of the Congo Free State killed Msiri at Bunkeya (20 December 1891) and made '
           'his adopted son Mukanda-Bantu a chief over the country within some 20 km of Bunkeya. Nominal end: none (the Mwami Mwenda line continues as chiefs). '
           'Evidence tier A (I4 v1.24): first contemporary record 1867–1868 (Livingstone on Msiri\'s conquests), before the midpoint (1873).',
           note_zh=TAG[1] + '姆西里于加丹加东南部所建之加兰甘泽（耶凯）王国，都本凯亚。自约1856年起算，时尼扬韦齐商人姆西里得卡宗贝许可定居瓦桑加人中，击败酋长潘达之敌后被立为其继承人'
           '（两源皆然；WorldStatesmen另列约1700年起之加丹加诸酋长，为卡宗贝属下酋邦）。凭耶凯商人之枪械征服四邻及卢阿普拉河以西卡宗贝之地，取姆瓦米称号（1880年，WorldStatesmen），控制'
           '本格拉至东非海岸之铜与象牙商路，极盛时约50万平方公里（英文维基）。以刚果自由邦斯泰尔斯远征队于本凯亚杀姆西里（1891年12月20日）、立其养子穆坎达-班图为本凯亚周围约20公里之'
           '酋长而止。名义终止：无（姆瓦米姆文达一系以酋长身份延续）。证据等级A（I4 v1.24）：最早同时代记载为1867—1868年（利文斯通记姆西里之征服），在中点（1873年）之前。')

d.set_polity(TIP, source=SRC_TIP, name_en="Tippu Tip's state", name_zh='提普·提普之国', enwiki="Tippu Tip's state", wikidata='Q60775599', evidence_tier='A')
assert [(s['start'], s['end']) for s in d.spans(TIP)] == [('1860', '1887')]
d.set_span(TIP, 1, start=1870, end=1887, start_precision=CA, end_precision=XA, certainty=DP, source=SRC_TIP,
           note_en=TAG[0] + 'The domain of the Swahili-Arab trader Tippu Tip (Hamad al-Murjebi) between the Lualaba and the Lomami, its capital Kasongo, '
           'loyal in name to the Sultan of Zanzibar. Counted from c. 1870: Tippu Tip set out for the interior in May 1867 and took over the small Tetela '
           'sultanate of Utetera between 1867 and 1874, deposing Kassongo Rushie and restoring Pange Bondo as a tributary, then ruled the region in his own right '
           'with a tribute system over the local sultans and the trading towns of Nyangwe and Kasongo (the legacy start 1860 is the enwiki infobox year, before '
           'his arrival). D6 a: ends when Tippu Tip accepted the Congo Free State\'s governorship of the Stanley Falls district (24 February 1887), with a Free '
           'State resident, as S41 decided (V1: the office came from another state); his son Sefu kept Kasongo until the Free State took it in 1893 (D6 b). The '
           'label follows the enwiki title; "Sultanate of Utetera" (the small state he took over) is kept as an alternative name. Evidence tier A (I4 v1.24): '
           'Livingstone\'s and Cameron\'s journals (1867–1874).',
           note_zh=TAG[1] + '斯瓦希里—阿拉伯商人提普·提普（哈马德·穆尔杰比）于卢阿拉巴河与洛马米河之间所建之领地，都卡松戈，名义上效忠桑给巴尔苏丹。自约1870年起算：提普·提普于1867年'
           '5月出发深入内陆，于1867至1874年间接管特特拉小苏丹国乌特特拉，废卡松戈·鲁希，复立潘格·邦多为纳贡者，此后以己名统治该地区，对诸地方苏丹及尼扬圭与卡松戈商镇行贡赋制（旧有起点'
           '1860年为英文维基信息框之年，早于其到来）。D6 a：以提普·提普接受刚果自由邦斯坦利瀑布区总督之职（1887年2月24日）、自由邦设驻扎官而止，依S41之决定（V1：其职出自他国）；其子'
           '塞富据卡松戈至1893年为自由邦所取（D6 b）。标签从英文维基标题；“乌特特拉苏丹国”（其所接管之小国）保留为别名。证据等级A（I4 v1.24）：利文斯通与卡梅伦之日志（1867—1874年）。')
# the legacy alternative name "Tippu Tip's state" is now the label: the row is turned into the former label (logged; no edit_ops call exists for it)
for r in d.t['polity_names']:
    if r['polity_id'] == TIP and r['name_type'] == 'alternative' and r['name_en'] == "Tippu Tip's state":
        r.update(name_en='Sultanate of Utetera', name_zh='乌特特拉苏丹国', start='1870', end='1887', source=SRC_TIP,
                 note_en='The label before S319 (S41); Utetera was the Tetela sultanate that Tippu Tip took over', note_zh='S319以前之标签（S41）；乌特特拉为提普·提普所接管之特特拉苏丹国')
        d._touch('polity_names')
        d._note('set_name', TIP, "alternative: Tippu Tip's state -> Sultanate of Utetera (the new label is Tippu Tip's state)", SRC_TIP)


# ------------------------------------------------------------------ 3. new polities
def ADD(fields, spans, phases, src, reason, codes, region='reg.central_africa'):
    f = dict(region_id=region, present_day_codes=codes)
    f.update(fields)
    return d.add_polity(fields=f, spans=spans, phases=phases, ratings={}, source=src, reason_en=reason)


KAZ = ADD(dict(name_en='Kingdom of Kazembe', name_zh='卡宗贝王国', founder_en='Kanyembo Keleka Mayi', founder_zh='坎延博·凯莱卡·马伊', evidence_tier='A',
               enwiki='Kazembe', wikidata='Q5675285'),
    [SP(1805, 1899, XA, XA, PB, SRC_KAZ,
        'The eastern Lunda kingdom of the Mwata Kazembe in the Luapula valley and around Lake Mweru, from the Lualaba to the Chambeshi at its height (S314 '
        'C030). Ng\'anda Bilonda (c. 1740), Kanyembo Mpemba, who crossed the Luapula and conquered the Shila, and Lukwesa Ilunga were title-holders of the '
        'Mwaant Yaav; Lukwesa was designated as a boy by the Mwaant Yaav (c. 1750) and invested at about 1760 (Encyclopaedia Africana), so the line before 1805 '
        'is a member of Lunda (R3 a; X1392). D3 a: counted from Lukwesa\'s death (October 1805) and the succession of his son Kanyembo Keleka Mayi at the '
        'Luapula court, the first Mwata Kazembe not appointed by the Mwaant Yaav; the kingdom went on sending gifts and tribute west, which R3 a does not count '
        'against it (Cunnison: two monarchs side by side, Mwata Yamvo the senior). Kazembe IV received the Portuguese of Monteiro and Gamitto (1831) and '
        'controlled the trade to Tete and Angola; after 1850 succession wars, Msiri\'s seizure of the west bank (1860s) and his and Tippu Tip\'s attack that '
        'killed Kazembe VII (1870) reduced the kingdom (D4 a: the later kings won the throne by war, and no Mwata Kazembe is named as chosen by Msiri, so no '
        'gap). The Luapula was divided between the Free State and the British South Africa Company (1894); Kazembe X refused the Company\'s tax collector and '
        'defeated his force (1897). Ends when the Company\'s expedition burnt the capital and Kazembe X accepted British rule (1899; R4 a: the treaty with '
        'Sharpe of 1890 had no act he obeyed before). Nominal start: c. 1740 (Ng\'anda Bilonda, the first Mwata Kazembe; c. 1710 in WorldStatesmen). Nominal '
        'end: none (the Mwata Kazembe ruled a native authority under the British and reigns today). Evidence tier A (I4 v1.24): first contemporary record 1798 '
        '(Lacerda\'s journal), before the midpoint (1852).',
        '卢阿普拉河谷及姆韦鲁湖周围姆瓦塔卡宗贝之东隆达王国，极盛时自卢阿拉巴河至尚贝希河（S314 C030）。恩甘达·比隆达（约1740年）、渡卢阿普拉河征服希拉人之坎延博·姆彭巴及卢克韦萨·'
        '伊隆加皆为姆万特亚夫之持衔者；卢克韦萨幼时为姆万特亚夫所指定（约1750年），约1760年受封（《非洲百科》），故1805年以前之世系为隆达之成员（R3 a；X1392）。D3 a：自卢克韦萨之死'
        '（1805年10月）及其子坎延博·凯莱卡·马伊于卢阿普拉朝廷继位起算，此为首位非由姆万特亚夫委任之姆瓦塔卡宗贝；王国仍向西进献礼物与贡赋，R3 a不以此为失格（坎尼森：两君并立，姆瓦塔'
        '扬沃居长）。卡宗贝四世接待蒙泰罗与加米托之葡萄牙使团（1831年），控制通往太特与安哥拉之贸易；1850年后继承战争、姆西里夺取西岸（1860年代）及其与提普·提普杀卡宗贝七世之役（1870年）'
        '削弱王国（D4 a：后诸王以战争得位，所读资料无姆西里选立卡宗贝之记载，故不作中断）。卢阿普拉河由自由邦与英国南非公司瓜分（1894年）；卡宗贝十世拒公司收税官并击败其部队（1897年）。'
        '以公司远征军焚毁都城、卡宗贝十世接受英国统治而止（1899年；R4 a：1890年与夏普所订条约此前无其所遵行之举）。名义起始：约1740年（首位姆瓦塔卡宗贝恩甘达·比隆达；WorldStatesmen作'
        '约1710年）。名义终止：无（姆瓦塔卡宗贝于英治下主持土著当局，至今在位）。证据等级A（I4 v1.24）：最早同时代记载为1798年（拉塞尔达日志），在中点（1852年）之前。')],
    [P(1805, 1850, 'Kanyembo Keleka Mayi', '坎延博·凯莱卡·马伊',
       'From Kazembe IV\'s succession at the Luapula court (1805): tribute from the Luapula and Katanga chiefs, the Portuguese and Angolan traders, Gamitto\'s embassy (1831), until his death (1850).',
       '自卡宗贝四世于卢阿普拉朝廷继位（1805年）起：卢阿普拉与加丹加诸酋长之贡赋，葡萄牙与安哥拉商人，加米托使团（1831年），至其死（1850年）止。'),
     P(1850, 1872, 'Succession wars and Msiri', '继承战争与姆西里',
       'From Kazembe V\'s accession (1850): short reigns and succession wars, Msiri\'s seizure of the west bank, Livingstone\'s visits (1867–1868), the attack of Msiri and Tippu Tip (1870), until Lukwesa Mpanga\'s restoration (1872).',
       '自卡宗贝五世即位（1850年）起：短暂在位与继承战争，姆西里夺取西岸，利文斯通之访（1867—1868年），姆西里与提普·提普之攻（1870年），至卢克韦萨·姆潘加复位（1872年）止。'),
     P(1872, 1899, 'Lukwesa Mpanga and Kanyembo Ntemena', '卢克韦萨·姆潘加与坎延博·恩特梅纳',
       'From Lukwesa Mpanga\'s restoration (1872): the rivalry with Kanyembo Ntemena, the kingdom east of the Luapula, Sharpe\'s treaty (1890), the partition (1894), until the British expedition (1899).',
       '自卢克韦萨·姆潘加复位（1872年）起：与坎延博·恩特梅纳之争，卢阿普拉河以东之王国，夏普条约（1890年），瓜分（1894年），至英国远征（1899年）止。')],
    SRC_KAZ, 'S314 C030 added (W12): the Kingdom of Kazembe, 1805–1899 (D3 a, D4 a)', 'ZMB;COD', region='reg.south_africa')

YAK = ADD(dict(name_en='Yaka Kingdom', name_zh='亚卡王国', founder_en='', founder_zh='', evidence_tier='B'),
    [SP(1859, 1893, XA, XA, DP, SRC_YAK,
        'The kingdom of the kyambvu of the Yaka at Kasongo Lunda between the Kwango and the Wamba, founded by Lunda conquerors who took the title Mwene Putu '
        'Kasongo and ruled the Kongo-speaking peoples of the Kwango (S314 C020). Tested under R3 a: the sources read name no kyambvu appointed by the Mwaant '
        'Yaav (Torday: any tribute to him was nominal), and the kingdom made its own wars; the earlier kyambvu are undated, so it counts from Naweesi (1859), the '
        'first of two successive dated rulers in both lists (I4; Muteeba Kadi, d. 1859, is the first named). Ends when the Congo Free State, after Dhanis\'s '
        'negotiation (1890) and a first war (1892), killed the kyambvu in the second war (1893; enwiki; 1894 in the lists); later kings resisted from exile and '
        'the colonial administration held the Kwango by force. Traditional (nominal) start: c. 1650 (the Lunda conquest of the Kwango in the traditions; c. 1700 '
        'in the lists). Nominal end: none (the kyambvu continued as chiefs, some in exile in Angola). Evidence tier B (I4 v1.24): no outside record of the kings '
        'before the Free State\'s arrival in the sources read.',
        '宽果河与万巴河间卡松戈隆达亚卡人基安布武之王国，由取“姆韦内·普图·卡松戈”称号之隆达征服者所建，统治宽果河之刚果语诸族（S314 C020）。依R3 a检验：所读资料无姆万特亚夫委任基安布武'
        '之记载（托尔代：向其纳贡仅属名义），王国自行征战；早期基安布武无年代，故自两表中首位相继有年代之统治者纳韦西（1859年）起算（I4；首位有名者为穆特巴·卡迪，卒于1859年）。以刚果'
        '自由邦于丹尼斯谈判（1890年）及首次战争（1892年）后、于第二次战争中杀基安布武而止（1893年；英文维基；两表作1894年）；其后诸王流亡抵抗，殖民当局以武力据守宽果。传统（名义）起始：'
        '约1650年（传说中隆达征服宽果之年；两表作约1700年）。名义终止：无（基安布武以酋长身份延续，部分流亡安哥拉）。证据等级B（I4 v1.24）：所读资料中自由邦到来以前无诸王之外部记载。')],
    [P(1859, 1886, 'Naweesi', '纳韦西',
       'From Naweesi\'s accession (1859): the kyambvu over the Lunda and Kongo of the Kwango, the Basuku of Feshi apart, the trade between the Kwango and Angola, until his death (1886).',
       '自纳韦西即位（1859年）起：基安布武统辖宽果之隆达与刚果诸族，费希之巴苏库人自立，宽果与安哥拉间之贸易，至其死（1886年）止。'),
     P(1886, 1893, 'Tsiimba Mukuumbi and the Free State wars', '齐姆巴·穆昆比与对自由邦之战',
       'From Tsiimba Mukuumbi\'s accession (1886): Dhanis\'s negotiation (1890), the wars of 1892 and 1893 against the Free State, until his death (1893).',
       '自齐姆巴·穆昆比即位（1886年）起：丹尼斯之谈判（1890年），1892与1893年对自由邦之战，至其死（1893年）止。',
       short=('two wars with the Congo Free State', '与刚果自由邦之两次战争'))],
    SRC_YAK, 'S314 C020 tested and added (W12): the Yaka Kingdom, 1859–1893 (R3 a; I4 from the first dated kyambvu)', 'COD')

VIR = ADD(dict(name_en='Vira Kingdom', name_zh='维拉王国', founder_en='Lenghe I Ilunga', founder_zh='伦盖一世·伊隆加', evidence_tier='B'),
    [SP(1645, 1898, CA, XA, PB, SRC_VIR,
        'The kingdom of the Bavira on the north-west shore of Lake Tanganyika around Uvira, under the BeneLenghe dynasty (S314 C028, tested with the Kivu '
        'kingdoms). Counted from c. 1645, when Lenghe I Ilunga, son of the last king of the older Balabwe line, took the kingship (both lists, after the court '
        'tradition): the kings form a dated succession in both lists (I4), the reigns computed by tradition. The Fuliiru settled north of the Bavira and partly in '
        'their country under their own chiefs; in the 19th century the king took up Islam and supported the Swahili slave traders of the lake. Ends when '
        'Lieutenant Chargeois founded the Congo Free State post at Uvira (1898), after Nambuza Mukangwa\'s death (1897); Muluta III reigned under the Free State. '
        'Nominal end: none (the mwami of the Bavira continues as a customary chief). Evidence tier B (I4 v1.24): no outside record before the 19th century in the '
        'sources read.',
        '坦噶尼喀湖西北岸乌维拉周围巴维拉人之王国，贝内伦盖王朝（S314 C028，与基伍诸王国一并检验）。自约1645年起算，时旧巴拉布韦世系末王之子伦盖一世·伊隆加取得王位（两表皆然，据'
        '宫廷传说）：两表中诸王构成有年代之继承序列（I4），在位年数据传说推算。富利鲁人定居巴维拉人以北并部分入其境，自有酋长；19世纪国王改信伊斯兰教并支持湖上之斯瓦希里奴隶商人。以沙'
        '尔热瓦中尉建刚果自由邦乌维拉哨所而止（1898年），时南布扎·穆坎圭已卒（1897年）；穆卢塔三世于自由邦治下在位。名义终止：无（巴维拉之姆瓦米以习惯酋长身份延续）。证据等级B（I4 v1.24）：'
        '所读资料中19世纪以前无外部记载。')],
    [P(1645, 1735, 'Lenghe I and the first BeneLenghe kings', '伦盖一世与早期贝内伦盖诸王',
       'From Lenghe I Ilunga\'s accession (c. 1645): the BeneLenghe dynasty over the fifty clans of the Bavira, Mubila Munanila and Kibwe Mabingo, until Muluta I (1735).',
       '自伦盖一世·伊隆加即位（约1645年）起：贝内伦盖王朝统辖巴维拉五十氏族，穆比拉·穆纳尼拉与基布韦·马宾戈，至穆卢塔一世（1735年）止。'),
     P(1735, 1830, 'Muluta I to Mbuti II', '自穆卢塔一世至姆布蒂二世',
       'From Muluta I Kibwe\'s accession (1735): Kinyunda Kye Lugongo and Mbuti II Lenge, the Fuliiru settlement to the north, until Muluta II (1830).',
       '自穆卢塔一世·基布韦即位（1735年）起：金云达·凯·卢贡戈与姆布蒂二世·伦盖，北方富利鲁人之定居，至穆卢塔二世（1830年）止。'),
     P(1830, 1898, 'Muluta II, Nambuza and the lake trade', '穆卢塔二世、南布扎与湖上贸易',
       'From Muluta II Muvuluma\'s accession (1830): the Swahili slave and ivory trade on Lake Tanganyika, the king\'s conversion to Islam, Nambuza Mukangwa, until the Free State post at Uvira (1898).',
       '自穆卢塔二世·穆武卢马即位（1830年）起：坦噶尼喀湖上斯瓦希里之奴隶与象牙贸易，国王改信伊斯兰教，南布扎·穆坎圭，至自由邦乌维拉哨所（1898年）止。')],
    SRC_VIR, 'S314 C028 tested and added (W12): the Vira Kingdom, c. 1645–1898 (I4 on the dated BeneLenghe succession)', 'COD')

ALL_NEW = [KAZ, YAK, VIR]
ALL = [LUB, LUN, KUB, YEK, TIP] + ALL_NEW
SRC = {LUB: SRC_LUB, LUN: SRC_LUN, KUB: SRC_KUB, YEK: SRC_YEK, TIP: SRC_TIP, KAZ: SRC_KAZ, YAK: SRC_YAK, VIR: SRC_VIR}
for p_ in ALL_NEW:   # the polity-level ratings rows written by add_polity: every phase is graded below (V45)
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 4. re-phasing the legacy polities (§1a)
d.rephase(LUB, [
    P(1585, 1700, 'The founding kings of the tradition', '传说中之开国诸王',
      'From the traditional founding (c. 1585): Nkongolo and Kalala Ilunga, the sacred kingship at Munza, the succession wars of Kasongo Kabundulu\'s time, until the expansion north of the Upemba (c. 1700).',
      '自传统立国（约1585年）起：恩孔戈洛与卡拉拉·伊隆加，蒙扎之神圣王权，卡松戈·卡本杜卢时之继承战争，至向乌朋巴以北扩张（约1700年）止。'),
    P(1700, 1780, 'Expansion by tribute', '以贡赋扩张',
      'From about 1700: raids on the Songye, consolidation north of the Upemba depression, tribute rather than conquest, Kadilo to Miketo, until Ilunga Sungu (c. 1780).',
      '自约1700年起：袭击松耶人，巩固乌朋巴洼地以北，重贡赋而轻征服，自卡迪洛至米凯托，至伊隆加·松古（约1780年）止。'),
    P(1780, 1837, 'Ilunga Sungu and Kumwimba Ngombe', '伊隆加·松古与库姆温巴·恩贡贝',
      'From Ilunga Sungu\'s accession (c. 1780): the eastward expansion to the Lukuga, the fire kingdoms of Kyombo Mkubwa and Buki, the war with Kazembe, until Kumwimba Ngombe\'s death (1837).',
      '自伊隆加·松古即位（约1780年）起：东向扩张至卢库加河，基永博·姆库布瓦与布基之“火之王国”，与卡宗贝之战，至库姆温巴·恩贡贝之死（1837年）止。'),
    P(1837, 1886, 'Ilunga Kabale and the caravan trade', '伊隆加·卡巴莱与商队贸易',
      'From Ilunga Kabale\'s accession (1837): the kingdom at its widest, Katondo\'s chiefdom, the Swahili and Nyamwezi caravans, Cameron\'s visit (1874), until Kasongo Kalombo\'s death (1886).',
      '自伊隆加·卡巴莱即位（1837年）起：王国疆域最广，卡通多酋邦，斯瓦希里与尼扬韦齐商队，卡梅伦之访（1874年），至卡松戈·卡隆博之死（1886年）止。'),
    P(1886, 1891, 'The succession war and the division', '继承战争与分裂',
      'From Kasongo Kalombo\'s death (1886): Nday a Mande, Kasongo Nyembo\'s war against his brothers, Kabongo\'s rival kingdom in the north (1889), until the Free State expeditions (1891).',
      '自卡松戈·卡隆博之死（1886年）起：恩代·阿·曼德，卡松戈·恩耶姆博与诸弟之战，北方卡邦戈之对立王国（1889年），至自由邦远征（1891年）止。',
      short=('the five years of the succession war', '继承战争之五年'))],
    source=SRC_LUB, reason='S3-G14-B5: re-phased by reigns and the succession war (§1a)')
d.rephase(LUN, [
    P(1665, 1720, 'The first Mwaant Yaav', '早期姆万特亚夫',
      'From the paramount title (c. 1665): Yaav II and Nawej, the Kanyok invasion and Nawej\'s death, Mbal I and the hereditary succession, until Muteb I (c. 1720).',
      '自最高称号之设（约1665年）起：亚夫二世与纳韦杰，卡尼奥克入侵与纳韦杰之死，姆巴尔一世与世袭继承，至穆特布一世（约1720年）止。'),
    P(1720, 1775, 'Muteb I and the expansion', '穆特布一世与扩张',
      'From Muteb I\'s accession (c. 1720): the karula Mai\'s campaigns past the Kasai, the title-holders sent to the Kwango and the Luapula, Mukas Waranankong, Naweej I, until Cikomb Yaav (1775).',
      '自穆特布一世即位（约1720年）起：卡鲁拉麦越过开赛河之征，派往宽果与卢阿普拉之持衔者，穆卡斯·瓦拉南孔，纳韦杰一世，至奇孔布·亚夫（1775年）止。'),
    P(1775, 1852, 'Cikomb Yaav and Naweej II', '奇孔布·亚夫与纳韦杰二世',
      'From Cikomb Yaav\'s accession (1775): the Musumba at its height, the pombeiros (1806), the trade to Angola and the Luapula, Naweej II\'s long reign, until his death (1852).',
      '自奇孔布·亚夫即位（1775年）起：穆松巴之极盛，庞贝罗商队（1806年），通往安哥拉与卢阿普拉之贸易，纳韦杰二世之长期在位，至其死（1852年）止。'),
    P(1852, 1887, 'Succession wars and the Chokwe', '继承战争与乔奎人',
      'From Mulaj a Namwan\'s accession (1852): short reigns, Chokwe mercenaries in the succession wars, Pogge and Buchner at the Musumba, until Mushid\'s seizure of power (1887).',
      '自穆拉伊·阿·纳姆万即位（1852年）起：短暂在位，乔奎雇佣兵介入继承战争，波格与布赫纳至穆松巴，至穆希德夺权（1887年）止。'),
    P(1887, 1896, 'Mushid and the Chokwe occupation', '穆希德与乔奎占领',
      'From Mushid a Nambing\'s accession (1887): the Chokwe victory at Kawend and their occupation of the capital, Mushid and Kawel in the country, until the treaty with Michaux (1896).',
      '自穆希德·阿·南宾即位（1887年）起：乔奎人于卡文德之胜及其占据都城，穆希德与卡韦尔据守国土，至与米肖所订条约（1896年）止。',
      short=('the Chokwe occupation of the capital', '乔奎人占据都城'))],
    source=SRC_LUN, reason='S3-G14-B5: re-phased by reigns, the succession wars and the Chokwe occupation (§1a)')
d.rephase(KUB, [
    P(1625, 1700, 'Shyaam aMbul and the early kings', '沙阿姆·阿姆布尔与早期诸王',
      'From Shyaam aMbul\'s union of the chiefdoms (c. 1625): the titled offices and the council, Mboong aLeeng and Mbó Mbóósh, the eclipse in Bo Kama Bomanchala\'s reign, until Mishe miShyaang (c. 1700).',
      '自沙阿姆·阿姆布尔统一诸酋邦（约1625年）起：封衔官职与会议，姆邦·阿伦与姆博·姆博什，博·卡马·博曼查拉在位时之日食，至米谢·米沙安（约1700年）止。'),
    P(1700, 1776, 'The ndop kings and the southward expansion', '恩多普诸王与南向扩张',
      'From about 1700: Mishe miShyaang\'s ndop royal figures, Kuete Mbogi and Kot aNce\'s expansion south along the Kasai, until Kot aMbul (1776).',
      '自约1700年起：米谢·米沙安之恩多普王像，奎特·姆博吉与科特·阿恩采沿开赛河南向扩张，至科特·阿姆布尔（1776年）止。'),
    P(1776, 1885, 'Kot aMbul to Mbop Mabiinc', '自科特·阿姆布尔至姆博普·马宾奇',
      'From Kot aMbul\'s accession (1776): new American crops, the court arts and titles at their height, the long reign of Mbop Mabiinc maMbul, Wissmann\'s arrival (1884), until his death (1885).',
      '自科特·阿姆布尔即位（1776年）起：美洲新作物，宫廷艺术与封衔之极盛，姆博普·马宾奇·马姆布尔之长期在位，魏斯曼到来（1884年），至其死（1885年）止。'),
    P(1885, 1900, 'Missionaries, raids and conquest', '传教士、劫掠与征服',
      'From Mbop Mabiinc\'s death (1885): Wolf and Sheppard at the capital, Kot aMbweeky II and Mishaape II, the Zappo Zap levies (1899), until the Free State\'s conquest (1900).',
      '自姆博普·马宾奇之死（1885年）起：沃尔夫与谢泼德至都城，科特·阿姆布韦基二世与米沙佩二世，扎波扎普人之征收（1899年），至自由邦之征服（1900年）止。')],
    source=SRC_KUB, reason='S3-G14-B5: re-phased by reigns and the colonial approach (§1a)')
d.rephase(YEK, [
    P(1856, 1870, 'Msiri\'s rise in Katanga', '姆西里崛起于加丹加',
      'From Msiri\'s settlement among the Wasanga (c. 1856): succession to Panda, the conquest of the neighbouring chiefs and of Kazembe\'s west bank, until the attack on Kazembe with Tippu Tip (1870).',
      '自姆西里定居瓦桑加人中（约1856年）起：继承潘达，征服邻近酋长及卡宗贝之西岸，至与提普·提普攻卡宗贝（1870年）止。'),
    P(1870, 1891, 'Msiri\'s kingdom at Bunkeya', '本凯亚之姆西里王国',
      'From the attack on Kazembe (1870): the style mwami (1880), the copper and ivory route to Benguela, Arnot\'s mission (1886), the Sanga revolt, the treaty missions of Sharpe and Le Marinel, until the Stairs expedition (1891).',
      '自攻卡宗贝（1870年）起：取姆瓦米称号（1880年），通往本格拉之铜与象牙商路，阿诺特之传教（1886年），桑加人之叛，夏普与勒马里内之条约使团，至斯泰尔斯远征（1891年）止。')],
    source=SRC_YEK, reason='S3-G14-B5: re-phased at the attack on Kazembe (§1a)')
d.rephase(TIP, [
    P(1870, 1887, 'Tippu Tip at Kasongo', '卡松戈之提普·提普',
      'From the taking of Utetera (c. 1870): the tributary sultans, the trading towns of Nyangwe and Kasongo, Stanley\'s passage (1876), the claim to the eastern Congo, until the Free State governorship (1887).',
      '自接管乌特特拉（约1870年）起：纳贡之诸苏丹，尼扬圭与卡松戈商镇，斯坦利途经（1876年），主张刚果东部，至出任自由邦总督（1887年）止。')],
    source=SRC_TIP, reason='S3-G14-B5: one phase from the taking of Utetera (§1a)')

# ------------------------------------------------------------------ 5. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=CA, ep=CA, role=None, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=CA, ep=CA, role='monarch', **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1

RC = 'rival_claimant'
# --- Luba: enwiki "List of rulers of Luba"; WorldStatesmen "Luba"
MU = 'title.mulopwe'
WSU = ('enwiki c. {0}; WorldStatesmen undated{1}', '英文维基作约{0}年；WorldStatesmen无年代{1}')
chk(LUB, 'R015604', 1585, 1620, DP, 'enwiki c. 1585 – c. 1620; not in WorldStatesmen, which begins with Kalala Ilunga; in the tradition Nkongolo is a mukalanga (self-made conqueror), not a sacred king',
    '英文维基作约1585—约1620年；WorldStatesmen未载，其列表始于卡拉拉·伊隆加；传说中恩孔戈洛为穆卡兰加（自立之征服者），非神圣之王', MU)
for rid, a, b, ws_en, ws_zh in [
        ('R015605', 1620, 1640, ' (first, as Kalala Ilunga, Mwine Munza)', '（列首位，作卡拉拉·伊隆加，姆维内·蒙扎）'),
        ('R015606', 1640, 1650, ' (third, after Ilunga Mwila)', '（列第三，在伊隆加·姆维拉之后）'),
        ('R015607', 1650, 1670, ' (Ngoye Sanza, after Kasongo Kabundulu)', '（作恩戈耶·桑扎，在卡松戈·卡本杜卢之后）'),
        ('R015608', 1670, 1685, ' (after Kasongo Bunswe); in "Luba Empire" Kasongo Bisonwe took the name Kasongo Kabundulu', '（在卡松戈·邦斯韦之后）；《卢巴帝国》谓卡松戈·比索韦改名卡松戈·卡本杜卢'),
        ('R015609', 1685, 1700, ' (Kumwinibe Mputu)', '（作库姆温贝·姆普图）'),
        ('R015610', 1700, 1715, ' (Kasongo Bunswe, before Kasongo Kabundulu: perhaps the same king, see "Luba Empire")', '（作卡松戈·邦斯韦，在卡松戈·卡本杜卢之前：或为同一王，见《卢巴帝国》）'),
        ('R015611', 1715, 1740, ' (Ndaye Mwine Nkombe)', '（作恩达耶·姆维内·恩孔贝）'),
        ('R015612', 1740, 1742, ' (Kadilo, Kaplio)', '（作卡迪洛、卡普利奥）'),
        ('R015613', 1742, 1749, '', '')]:
    chk(LUB, rid, a, b, DP, WSU[0].format(f'{a}–c. {b}', ws_en), WSU[1].format(f'{a}—约{b}', ws_zh), MU)
for rid, a, b in [('R015614', 1749, 1769), ('R015615', 1769, 1780)]:
    chk(LUB, rid, a, b, DP, f'enwiki c. {a}–c. {b}; not in WorldStatesmen, which goes from Kekenya to Ilunga Nsungu', f'英文维基作约{a}—约{b}年；WorldStatesmen未载，其列表自凯肯亚直接至伊隆加·恩松古', MU)
chk(LUB, 'R015616', 1780, 1809, PB, 'enwiki c. 1780–1809, WorldStatesmen 1781–1809 (Ilunga Nsungu); Wilson (JAH) notes that 1805 is often assumed for his death', '英文维基作约1780—1809年，WorldStatesmen作1781—1809年（伊隆加·恩松古）；威尔逊（《非洲史杂志》）指出其卒年常被假定为1805年', MU, ep=XA)
chk(LUB, 'R015617', 1800, 1800, DP, 'both lists: c. 1800, in rebellion against Ilunga Sungu', '两表：约1800年，叛伊隆加·松古', MU, sp=FL, ep=FL, role=RC)
chk(LUB, 'R015618', 1809, 1837, PB, 'both lists 1809–1837 (Reefe: the generation of c. 1810 – c. 1840); warred with Kazembe IV', '两表皆作1809—1837年（里夫：约1810—约1840年之世代）；与卡宗贝四世交战', MU, sp=XA, ep=XA)
chk(LUB, 'R015619', 1837, 1837, PB, 'both lists 1837, a usurper', '两表皆作1837年，篡位者', MU, sp=XA, ep=XA)
chk(LUB, 'R015620', 1837, 1864, PB, 'both lists 1837–1864 (Reefe: the generation of c. 1840 – c. 1870)', '两表皆作1837—1864年（里夫：约1840—约1870年之世代）', MU, sp=XA, ep=XA)
chk(LUB, 'R015621', 1864, 1865, PB, 'both lists 1864–1865 (Maloba Konkola)', '两表皆作1864—1865年（马洛巴·孔科拉）', MU, sp=XA, ep=XA)
chk(LUB, 'R015622', 1865, 1869, PB, 'both lists 1865–1869', '两表皆作1865—1869年', MU, sp=XA, ep=XA)
chk(LUB, 'R015623', 1869, 1886, CT, 'both lists 1869–1886; received Cameron (1874)', '两表皆作1869—1886年；接见卡梅伦（1874年）', MU, sp=XA, ep=XA)
chk(LUB, 'R015624', 1886, 1889, DP, 'both lists 1886–1889 (Nday Mande); Encyclopaedia Africana: Kasongo Nyembo fought his brother Dia Mande and came to power about 1885', '两表皆作1886—1889年（恩代·曼德）；《非洲百科》：卡松戈·恩耶姆博与其兄弟迪亚·曼德交战，约1885年掌权', MU, sp=XA, ep=XA)
add(LUB, 'Kasongo Nyembo', '卡松戈·恩耶姆博', 1889, 1891, PB, 'both lists from 1889 (to October 1917, the Kasongo line); Encyclopaedia Africana: recognised the Free State\'s suzerainty (1891–1892); the row ends with the polity',
    '两表皆作1889年起（至1917年10月，卡松戈支）；《非洲百科》：承认自由邦宗主权（1891—1892年）；本行止于政体终止', MU, sp=XA, ep=XA)
add(LUB, 'Kabongo Kumwimba Tshimbu', '卡邦戈·库姆温巴·琴布', 1889, 1891, PB, 'WorldStatesmen 1889–1946 (the Kabongo line); Encyclopaedia Africana: proclaimed himself mulopwe over the northern part of the empire; attacked by Delcommune (1891); the row ends with the polity',
    'WorldStatesmen作1889—1946年（卡邦戈支）；《非洲百科》：自立为帝国北部之穆洛佩；遭德尔孔米纳攻击（1891年）；本行止于政体终止', MU, sp=XA, ep=XA, role=RC)

# --- Lunda: enwiki "List of rulers of the Lunda Empire"; WorldStatesmen "Ruund"
MY, MG = 'title.mwaant_yaav', 'title.mwaantaangaand'
SAMEC = ('both lists c. {0}', '两表皆作约{0}')
chk(LUN, 'R014836', 1665, 1687, DP, 'both lists c. 1660–c. 1687 (Yaav II a Nawej, the last Mwaantaangaand); enwiki "Lunda Empire": the paramount title c. 1665, Nawej attested c. 1695; the row starts with the polity',
    '两表皆作约1660—约1687年（亚夫二世，末位姆万坦岗德）；英文维基《隆达帝国》：约1665年设最高称号，纳韦杰见于约1695年；本行始于政体起始', MG)
for rid, a, b in [('R014837', 1687, 1719), ('R014838', 1719, 1720), ('R014839', 1720, 1748), ('R014840', 1748, 1766)]:
    chk(LUN, rid, a, b, DP, SAMEC[0].format(f'{a}–c. {b}'), SAMEC[1].format(f'{a}—约{b}年'), MY)
chk(LUN, 'R014841', 1766, 1775, PB, 'both lists c. 1766–1775', '两表皆作约1766—1775年', MY, ep=XA)
for rid, a, b, ex_en, ex_zh in [
        ('R014842', 1775, 1800, '', ''), ('R014843', 1800, 1852, '; the pombeiros at his Musumba (1806)', '；庞贝罗商队至其穆松巴（1806年）'),
        ('R014844', 1852, 1857, '', ''), ('R014845', 1857, 1857, '', ''), ('R014846', 1857, 1873, '', ''), ('R014847', 1873, 1874, '', ''),
        ('R014848', 1874, 1883, '', ''), ('R014849', 1883, 1884, '', ''), ('R014850', 1884, 1885, '', ''), ('R014851', 1885, 1886, '', ''),
        ('R014852', 1886, 1887, '', '')]:
    chk(LUN, rid, a, b, PB, f'both lists {a}–{b}' + ex_en if a != b else f'both lists {a}', f'两表皆作{a}—{b}年' + ex_zh if a != b else f'两表皆作{a}年', MY, sp=XA, ep=XA)
chk(LUN, 'R014853', 1887, 1887, PB, 'both lists 1887; Encyclopaedia Africana: chosen by the electors, eliminated after two months by Mushid', '两表皆作1887年；《非洲百科》：由选王者推立，两月后为穆希德所除', MY, sp=XA, ep=XA)
add(LUN, 'Mushid a Nambing', '穆希德·阿·南宾', 1887, 1896, PB, 'both lists 1887–1907 (Mushidi I); Encyclopaedia Africana: took power with Chokwe help (1887), defeated at Kawend, held the country during the occupation, treaty with Michaux (1896); the row ends with the polity',
    '两表皆作1887—1907年（穆希迪一世）；《非洲百科》：借乔奎人之助掌权（1887年），败于卡文德，占领期间据守国土，与米肖订约（1896年）；本行止于政体终止', MY, sp=XA, ep=XA)

# --- Kuba: enwiki "List of kings of Kuba"; WorldStatesmen "Kuba kingdom" (from 1776)
NY = 'title.nyim'
FLR = ('enwiki list c. {0} ({1}); not in WorldStatesmen, which dates kings only from 1776', '英文维基列表作约{0}年（{1}）；WorldStatesmen未载，其仅自1776年起系年')
chk(KUB, 'R015828', 1625, 1625, PB, 'enwiki list c. 1630 (Shyaam aMbul aNgoong), "Kuba Kingdom" about 1625; WorldStatesmen: the kingdom consolidated 1600; the row marks his floruit at the founding',
    '英文维基列表作约1630年（沙阿姆·阿姆布尔·阿恩贡），《库巴王国》作约1625年；WorldStatesmen：1600年王国巩固；本行标其立国时之在世年', NY, sp=FL, ep=FL)
for rid, y, alt_en, alt_zh in [('R015829', 1640, 'Mboong áLeeng', '姆邦·阿伦'), ('R015830', 1650, 'Mbó Mbóósh', '姆博·姆博什'),
                               ('R015831', 1680, 'a solar eclipse in his reign', '在位时有日食'), ('R015832', 1695, 'Kot áMbweeky I', '科特·阿姆布韦基一世'),
                               ('R015833', 1710, 'Mishé miShyààng máMbúl, who introduced the ndop figures', '米谢·米沙安·马姆布尔，创恩多普王像'),
                               ('R015834', 1740, 'Kot áNće, who extended Kuba south along the Kasai', '科特·阿恩采，沿开赛河向南扩张'),
                               ('R015835', 1775, 'Mbó Pelyeeng áNće', '姆博·佩连·阿恩采')]:
    chk(KUB, rid, y, y, DP if y < 1700 else PB, FLR[0].format(y, alt_en), FLR[1].format(y, alt_zh), NY, sp=FL, ep=FL)
chk(KUB, 'R015836', 1776, 1810, DP, 'WorldStatesmen 1776–1810 (Kot aMbul); enwiki list c. 1785 (the legacy row had 1785 only)', 'WorldStatesmen作1776—1810年（科特·阿姆布尔）；英文维基列表作约1785年（旧行仅作1785年）', NY)
chk(KUB, 'R015837', 1810, 1835, DP, 'WorldStatesmen 1810–1840 (Miko miMbul); enwiki list c. 1800; ends where enwiki starts Bope Mobinji (c. 1835)', 'WorldStatesmen作1810—1840年（米科·米姆布尔）；英文维基列表作约1800年；止于英文维基所定博佩·莫宾吉起始（约1835年）', NY)
chk(KUB, 'R015838', 1835, 1885, PB, 'enwiki list c. 1835 – late 1885/1886, WorldStatesmen 1840–1885 (Mbop aMabiinc maMbul); king when Wissmann arrived (1884)', '英文维基列表作约1835年—1885年末/1886年，WorldStatesmen作1840—1885年（姆博普·阿马宾奇·马姆布尔）；魏斯曼到来时（1884年）在位', NY, ep=XA)
chk(KUB, 'R023864', 1885, 1890, PB, 'enwiki list late 1885/1886 – before 1892, WorldStatesmen 1885–1890', '英文维基列表作1885年末/1886年—1892年前，WorldStatesmen作1885—1890年', NY, sp=XA)
chk(KUB, 'R023865', 1890, 1896, PB, 'enwiki list before 1892 – 1896, WorldStatesmen 1890–1896 (Kot aMbweeky aMileng); received Sheppard (1892)', '英文维基列表作1892年前—1896年，WorldStatesmen作1890—1896年（科特·阿姆布韦基·阿米伦）；接见谢泼德（1892年）', NY, ep=XA)
chk(KUB, 'R023866', 1896, 1900, CT, 'both lists 1896–1900 (Misha aPelyeeng); the row ends with the polity', '两表皆作1896—1900年（米沙·阿佩连）；本行止于政体终止', NY, sp=XA, ep=XA)

# --- Yeke: enwiki "Yeke Kingdom", "Msiri"; WorldStatesmen "Katanga (Gareganze)"
chk(YEK, 'R018585', 1856, 1891, CT, 'enwiki c. 1856 – 20 December 1891, killed by the Stairs expedition; WorldStatesmen ruler from 1856, mwami 1880 – 20 December 1891', '英文维基作约1856年—1891年12月20日，为斯泰尔斯远征队所杀；WorldStatesmen作1856年起为统治者，1880年—1891年12月20日为姆瓦米', 'title.mwami', ep=XA)
# --- Tippu Tip: enwiki "Tippu Tip's state", "Tippu Tip"
chk(TIP, 'R018652', 1870, 1887, PB, 'enwiki: took over Utetera between 1867 and 1874 and ruled in his own right; accepted the Free State governorship of Stanley Falls on 24 February 1887; the row ends with the polity (D6 a)', '英文维基：于1867至1874年间接管乌特特拉并以己名统治；1887年2月24日接受自由邦斯坦利瀑布区总督之职；本行止于政体终止（D6 a）', 'title.sultan', ep=XA)

# --- Kazembe: enwiki "Kazembe" (list); WorldStatesmen "Kazembe"
KZ = 'title.mwata_kazembe'
chk_kz = [('Kanyembo Keleka Mayi', '坎延博·凯莱卡·马伊', 1805, 1850, CT, 'both lists 1805–1850 (Kazembe IV; Kibangu Keleka in Britannica); Encyclopaedia Africana: Lukwesa\'s son, succeeded in October 1805 aged 27', '两表皆作1805—1850年（卡宗贝四世；不列颠百科作基班古·凯莱卡）；《非洲百科》：卢克韦萨之子，1805年10月继位，时年27岁'),
          ('Kapumba Mwonga Mfwama', '卡蓬巴·姆翁加·姆夫瓦马', 1850, 1854, CT, 'both lists 1850–1854 (Kazembe V)', '两表皆作1850—1854年（卡宗贝五世）'),
          ('Chinyanta Munona', '钦扬塔·穆诺纳', 1854, 1862, CT, 'both lists 1854–1862 (Kazembe VI); let Msiri settle in Katanga (enwiki)', '两表皆作1854—1862年（卡宗贝六世）；许姆西里定居加丹加（英文维基）'),
          ('Mwonga Nsemba', '姆翁加·恩森巴', 1862, 1870, CT, 'both lists 1862–1870 (Kazembe VII); received Livingstone (1867–1868); killed in the attack of Msiri and Tippu Tip (1870, enwiki "Msiri")', '两表皆作1862—1870年（卡宗贝七世）；接见利文斯通（1867—1868年）；死于姆西里与提普·提普之攻（1870年，英文维基《姆西里》）'),
          ('Chinkonkole Kafuti', '钦孔科莱·卡富蒂', 1870, 1872, CT, 'both lists 1870–1872 (Kazembe VIII); overthrown by Lukwesa Mpanga (1872)', '两表皆作1870—1872年（卡宗贝八世）；为卢克韦萨·姆潘加所推翻（1872年）'),
          ('Lukwesa Mpanga', '卢克韦萨·姆潘加', 1872, 1883, CT, 'both lists 1872–1883 (Kazembe IX, first time); took the throne by war (UNZA)', '两表皆作1872—1883年（卡宗贝九世，首次）；以战争得位（赞比亚大学）'),
          ('Kanyembo Ntemena', '坎延博·恩特梅纳', 1883, 1885, CT, 'both lists 1883–1885 (Kazembe X, first time)', '两表皆作1883—1885年（卡宗贝十世，首次）'),
          ('Lukwesa Mpanga', '卢克韦萨·姆潘加', 1885, 1886, CT, 'both lists 1885–1886 (Kazembe IX, second time)', '两表皆作1885—1886年（卡宗贝九世，第二次）'),
          ('Kanyembo Ntemena', '坎延博·恩特梅纳', 1886, 1899, CT, 'both lists 1886–1904 (Kazembe X, second time); signed Sharpe\'s treaty (1890), accepted British rule after the expedition of 1899; the row ends with the polity', '两表皆作1886—1904年（卡宗贝十世，第二次）；签署夏普条约（1890年），1899年远征后接受英国统治；本行止于政体终止')]
for en, zh, a, b, c_, nen, nzh in chk_kz:
    add(KAZ, en, zh, a, b, c_, nen, nzh, KZ, sp=XA, ep=XA)

# --- Yaka: enwiki "Kasongo Lunda Territory"; WorldStatesmen "Kasongo Luunda (Yaka)"
KY = 'title.kyambvu'
add(YAK, 'Naweesi', '纳韦西', 1859, 1886, PB, 'both lists 1859–1886; successor of Muteeba Kadi (?–1859)', '两表皆作1859—1886年；穆特巴·卡迪（?—1859年）之继承者', KY, sp=XA, ep=XA)
add(YAK, 'Tsiimba Mukuumbi', '齐姆巴·穆昆比', 1886, 1893, DP, 'both lists 1886–1894; enwiki "Yaka people": the kabamba Tsiimba Nkumbi killed in the second war with the Free State (1893); the row ends with the polity', '两表皆作1886—1894年；英文维基《亚卡人》：卡班巴齐姆巴·恩昆比死于与自由邦之第二次战争（1893年）；本行止于政体终止', KY, sp=XA, ep=XA)

# --- Vira: enwiki "Vira people"; WorldStatesmen "Vira (Bavira)" (the same dates)
VM = 'title.mwami'
for en, zh, a, b, ex_en, ex_zh in [('Lenghe I Ilunga', '伦盖一世·伊隆加', 1645, 1670, '; son of Mbuti Ilunga, the last Balabwe king', '；末代巴拉布韦王姆布蒂·伊隆加之子'),
                                   ('Mubila Munanila', '穆比拉·穆纳尼拉', 1671, 1709, '', ''), ('Kibwe Mabingo', '基布韦·马宾戈', 1709, 1735, '', ''),
                                   ('Muluta I Kibwe', '穆卢塔一世·基布韦', 1735, 1763, '', ''), ('Kinyunda Kye Lugongo', '金云达·凯·卢贡戈', 1763, 1798, '', ''),
                                   ('Mbuti II Lenge', '姆布蒂二世·伦盖', 1798, 1830, '', ''), ('Muluta II Muvuluma', '穆卢塔二世·穆武卢马', 1830, 1871, '', ''),
                                   ('Nambuza Mukangwa', '南布扎·穆坎圭', 1871, 1897, '; the Free State post at Uvira followed his death (1898)', '；其死后自由邦设乌维拉哨所（1898年）')]:
    add(VIR, en, zh, a, b, PB, f'both lists {a}–{b} (the court tradition; reigns computed){ex_en}', f'两表皆作{a}—{b}年（宫廷传说；在位年数推算）{ex_zh}', VM, sp=CA if a < 1800 else XA, ep=CA if b < 1800 else XA)


# ------------------------------------------------------------------ 6. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=CA, ep=XA):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
A(LUB, 'government_type', 'gov.mon.absolute', '', 1585, 1891, 'The sacred king (mulopwe) of Kalala Ilunga\'s line with the bamfumu nobles and the Mbudye society; succession contested among the royal sons', '卡拉拉·伊隆加一系之神圣之王（穆洛佩）与班富穆贵族及姆布迪耶会；王子间争位')
A(LUB, 'language', 'lang.luba_katanga', 'official', 1585, 1891, 'Kiluba (Luba-Katanga)', '基卢巴语（卢巴-加丹加语）', cert=CT)
A(LUB, 'ethnic_group', 'eth.luba', 'ruling', 1585, 1891, 'The Luba of the Upemba and the grasslands', '乌朋巴与草原之卢巴人', cert=CT)
A(LUB, 'religion', 'rel.luba_religion', 'official', 1585, 1891, 'The cult of the royal ancestors in the kitenta villages, the Mbudye and the spirit mediums', '基滕塔诸村之王家祖灵崇拜、姆布迪耶会与灵媒', cert=CT)
A(LUB, 'capital', 'place.mwibele', 'seat', 1585, 1891, 'The king\'s village moved with each reign (Mwibele, Munza and others in the Upemba and Kabongo region); the old capital a shrine', '王村随每代迁移（乌朋巴与卡邦戈一带之姆维贝莱、蒙扎等）；旧都成为圣祠', cert=DP)
A(LUN, 'government_type', 'gov.mon.elective', '', 1665, 1896, 'The Mwaant Yaav chosen by the karula electors and the queen mother (Rukonkesh) with the Swan Mulunda; perpetual kinship and positional succession of the title-holders', '由卡鲁拉选王者与王太后（鲁孔凯什）及斯万穆伦达推选之姆万特亚夫；持衔者之永续亲属关系与位置继承')
A(LUN, 'language', 'lang.lunda', 'official', 1665, 1896, 'Ruund (northern Lunda)', '鲁恩德语（北隆达语）', cert=CT)
A(LUN, 'ethnic_group', 'eth.lunda', 'ruling', 1665, 1896, 'The Ruund (Lunda) of the Kalanyi valley', '卡兰伊河谷之鲁恩德（隆达）人', cert=CT)
A(LUN, 'religion', 'rel.lunda_religion', 'official', 1665, 1896, 'The cult of the royal ancestors and the sacred bracelet (lukano)', '王家祖灵崇拜与神圣手镯（卢卡诺）', cert=CT)
A(LUN, 'capital', 'place.musumba', 'seat', 1665, 1887, 'The Musumba, the moated royal town that moved with each Mwaant Yaav between the Kalanyi and the Lulua', '穆松巴，筑壕之王城，随每代姆万特亚夫于卡兰伊河与卢卢阿河间迁移', cert=PB)
A(KUB, 'government_type', 'gov.mon', '', 1625, 1900, 'The nyim of the Bushoong clan with the council of the subgroups and a merit-based system of titled offices', '布雄族氏族之尼姆，与诸族会议及以功授衔之官职制度', cert=CT)
A(KUB, 'language', 'lang.bushong', 'official', 1625, 1900, 'Bushoong (Kuba)', '布雄语（库巴语）', cert=CT)
A(KUB, 'ethnic_group', 'eth.bushongo', 'ruling', 1625, 1900, 'The Bushoong, over the Kete, Coofa, Mbeengi, Kasai Twa and others', '布雄人，统辖凯特、科法、姆本吉、开赛特瓦等族', cert=CT)
A(KUB, 'religion', 'rel.bushongo_religion', 'official', 1625, 1900, 'Bumba and Woot, the culture hero, with nature spirits and the sacred kingship', '本巴与文化英雄沃特，及自然神灵与神圣王权', cert=CT)
A(KUB, 'capital', 'place.nsheng', 'seat', 1625, 1900, 'Nsheng (Mushenge), the royal town rebuilt by each king', '恩申（穆申盖），每王重建之王城')
A(YEK, 'government_type', 'gov.mon.absolute', '', 1856, 1891, 'Msiri\'s warlord kingship over conquered chiefdoms, with alliances by marriage and a gun-armed following', '姆西里对所征服酋邦之军阀王权，以联姻结盟并有持枪部众', cert=CT)
A(YEK, 'language', 'lang.yeke', 'official', 1856, 1891, 'Yeke (Nyamwezi) at court; Sanga and Luba among the subjects', '宫廷用耶凯语（尼扬韦齐语）；臣民中有桑加语与卢巴语')
A(YEK, 'ethnic_group', 'eth.nyamwezi', 'ruling', 1856, 1891, 'The Yeke (Nyamwezi) of Msiri\'s following', '姆西里部众之耶凯（尼扬韦齐）人', cert=CT)
A(YEK, 'religion', 'rel.yeke_religion', 'official', 1856, 1891, 'The Nyamwezi and local ancestor cults; Arnot\'s mission from 1886', '尼扬韦齐与本地祖灵崇拜；1886年起阿诺特之传教')
A(YEK, 'capital', 'place.bunkeya', 'seat', 1856, 1891, 'Bunkeya, 60,000–80,000 people with its villages in 1891 (enwiki)', '本凯亚，1891年连同周围村落有6万至8万人（英文维基）', cert=CT)
A(TIP, 'government_type', 'gov.mon.absolute', '', 1870, 1887, 'Tippu Tip\'s personal rule over tributary sultans and trading towns, loyal in name to Zanzibar', '提普·提普对纳贡苏丹与商镇之个人统治，名义上效忠桑给巴尔')
A(TIP, 'language', 'lang.swahili', 'official', 1870, 1887, 'Swahili; Tetela and other languages among the subjects', '斯瓦希里语；臣民中有特特拉语等', cert=CT)
A(TIP, 'ethnic_group', 'eth.swahili', 'ruling', 1870, 1887, 'The Swahili-Arab traders of the Zanzibar coast', '桑给巴尔海岸之斯瓦希里—阿拉伯商人', cert=CT)
A(TIP, 'religion', 'rel.sunni_islam', 'official', 1870, 1887, 'Sunni Islam of the ruling traders; no conversion of the subjects', '统治商人之逊尼派伊斯兰教；未令臣民改宗', cert=CT)
A(TIP, 'capital', 'place.kasongo', 'seat', 1870, 1887, 'Kasongo on the Lualaba', '卢阿拉巴河畔之卡松戈', cert=CT)
A(KAZ, 'government_type', 'gov.mon', '', 1805, 1899, 'The Mwata Kazembe with senior chiefs (Lukwesa, Kashiba, Kambwali, Kanyembo) of the royal family and a council, after the Luba and Lunda model', '姆瓦塔卡宗贝，与王族高级酋长（卢克韦萨、卡希巴、坎布瓦利、坎延博）及会议，仿卢巴与隆达之制', cert=CT, sp=XA)
A(KAZ, 'language', 'lang.bemba', 'official', 1805, 1899, 'Bemba, adopted by the Lunda aristocracy, with Lunda court terms', '隆达贵族所采用之本巴语，兼用隆达宫廷用语', sp=XA)
A(KAZ, 'ethnic_group', 'eth.lunda', 'ruling', 1805, 1899, 'The eastern Lunda aristocracy over the Shila and other peoples of the valley', '东隆达贵族统治河谷之希拉等族', cert=CT, sp=XA)
A(KAZ, 'religion', 'rel.lunda_religion', 'official', 1805, 1899, 'The royal ancestor cult and the sacred kingship', '王家祖灵崇拜与神圣王权', cert=CT, sp=XA)
A(KAZ, 'capital', 'place.mwansabombwe', 'seat', 1805, 1899, 'The capital near the Mofwe lagoon in the Luapula valley (at Kanyembo in 1867); rebuilt at Mwansabombwe after 1899', '卢阿普拉河谷莫夫韦潟湖附近之都城（1867年在坎延博）；1899年后于姆万萨邦布韦重建', sp=XA)
A(YAK, 'government_type', 'gov.mon', '', 1859, 1893, 'The kyambvu of the Lunda conquerors over Lunda and Kongo title-holders on the Musumba model', '隆达征服者之基安布武，按穆松巴模式统辖隆达与刚果持衔者', sp=XA)
A(YAK, 'language', 'lang.yaka', 'official', 1859, 1893, 'Kiyaka, a Kikongo language adopted by the Lunda', '基亚卡语，隆达人所采用之刚果语支', cert=CT, sp=XA)
A(YAK, 'ethnic_group', 'eth.yaka', 'ruling', 1859, 1893, 'The Yaka: Lunda rulers and Kongo subjects', '亚卡人：隆达统治者与刚果臣民', cert=CT, sp=XA)
A(YAK, 'religion', 'rel.african_traditional', 'official', 1859, 1893, 'Ancestor cults, the mbwoolo figures and the healing societies', '祖灵崇拜、姆布沃洛像与疗愈社团', cert=CT, sp=XA)
A(YAK, 'capital', 'place.kasongo_lunda', 'seat', 1859, 1893, 'Kasongo Lunda near the Kwango', '近宽果河之卡松戈隆达', sp=XA)
A(VIR, 'government_type', 'gov.mon', '', 1645, 1898, 'The mwami of the BeneLenghe over the fifty clans of the Bavira', '贝内伦盖之姆瓦米统辖巴维拉五十氏族')
A(VIR, 'language', 'lang.fuliiru', 'official', 1645, 1898, 'Kivira, a dialect of Fuliiru', '基维拉语，富利鲁语之方言')
A(VIR, 'ethnic_group', 'eth.vira', 'ruling', 1645, 1898, 'The Bavira', '巴维拉人', cert=CT)
A(VIR, 'religion', 'rel.african_traditional', 'official', 1645, 1898, 'Ancestor and clan cults; a 19th-century king took up Islam', '祖灵与氏族崇拜；19世纪一位国王改信伊斯兰教')
A(VIR, 'capital', 'place.uvira', 'seat', 1645, 1898, 'The BeneLenghe seats at Lugongo and Kala in the Uvira country', '乌维拉地区卢贡戈与卡拉之贝内伦盖驻地', cert=DP)

# ------------------------------------------------------------------ 7. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (LUB, 'alternative', 'Kingdom of Luba', '卢巴王国', 1585, 1891, 'The other enwiki name', '英文维基另一名称'),
        (LUN, 'alternative', 'Ruund', '鲁恩德', 1665, 1896, 'The kingdom\'s own name (WorldStatesmen)', '本国自称（WorldStatesmen）'),
        (LUN, 'historiographic', 'Lunda Commonwealth', '隆达共同体', 1665, 1896, 'The kingdom with its satellites (enwiki)', '王国连同其附属国（英文维基）'),
        (KUB, 'alternative', 'Bushongo', '布雄戈', 1625, 1900, 'Torday\'s name (enwiki)', '托尔代所用之名（英文维基）'),
        (KAZ, 'alternative', 'Cazembe', '卡曾贝', 1805, 1899, 'The Portuguese spelling', '葡萄牙文拼法'),
        (KAZ, 'historiographic', 'Eastern Lunda', '东隆达', 1805, 1899, 'Cunnison\'s and the court histories\' name for the people and kingdom', '坎尼森与宫廷史书对该族与王国之称'),
        (YAK, 'alternative', 'Kasongo Lunda', '卡松戈隆达', 1859, 1893, 'After the capital and the founder (WorldStatesmen "Kasongo Luunda")', '以都城与开国者命名（WorldStatesmen“Kasongo Luunda”）'),
        (VIR, 'alternative', 'Bavira', '巴维拉', 1645, 1898, 'After the people (WorldStatesmen "Vira (Bavira)")', '以其族名（WorldStatesmen“Vira (Bavira)”）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 8. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def E(a, ay, aen, azh, p, py, pen, pzh, asrc=W, clio=False, psrc=None):
    psrc = psrc or asrc
    if clio:
        return (a, ay, 'gis', 'cliopatria', PB, aen, azh, p, py, 'estimate', psrc, DP, pen, pzh)
    return (a, ay, 'estimate', asrc, DP, aen + '; no Cliopatria layer', azh + '；Cliopatria无图层', p, py, 'estimate', psrc, DP, pen, pzh)
LP = ('a base of about 175,000 inhabitants (enwiki); the Musumba about 50,000 (Magyar, 1850s)', '约17.5万居民之根基（英文维基）；穆松巴约5万人（马扎尔，1850年代）')
MEAS = {
    LUB: [E(30, 1640, 'the Upemba depression and the Kabongo grasslands', '乌朋巴洼地与卡邦戈草原', 0.2, 1640, 'no figure', '无数字'),
          E(60, 1740, 'north of the Upemba and the tributary chiefdoms', '乌朋巴以北及纳贡酋邦', 0.4, 1740, 'no figure', '无数字'),
          E(120, 1810, 'east to the Lukuga and the Luvua; the fire kingdoms outside', '东至卢库加河与卢武阿河；火之王国不计', 0.7, 1810, 'no figure', '无数字'),
          E(150, 1860, 'the kingdom at its widest, the territory doubled in the first half of the 19th century (africanhistoryextra)', '王国疆域最广，19世纪上半叶疆土倍增（africanhistoryextra）', 1.0, 1860, 'no figure', '无数字'),
          E(80, 1889, 'the lands of the two lines', '两支所据之地', 0.6, 1889, 'war and slave raids', '战争与劫奴')],
    LUN: [E(112.3, 1709, 'Cliopatria "Kingdom of Lunda" 1709–1855; 150 thousand km² by 1680 in enwiki', 'Cliopatria“Kingdom of Lunda”1709—1855年；英文维基作1680年约15万平方公里', 0.3, 1709, *LP, clio=True, psrc=LNW),
          E(112.3, 1750, 'Cliopatria "Kingdom of Lunda" 1709–1855', 'Cliopatria“Kingdom of Lunda”1709—1855年', 0.4, 1750, *LP, clio=True, psrc=LNW),
          E(112.3, 1806, 'Cliopatria "Kingdom of Lunda" 1709–1855; enwiki gives about 300 thousand km² with the commonwealth', 'Cliopatria“Kingdom of Lunda”1709—1855年；英文维基连同共同体作约30万平方公里', 0.5, 1806, *LP, clio=True, psrc=LNW),
          E(109.2, 1870, 'Cliopatria "Kingdom of Lunda" 1856–1884', 'Cliopatria“Kingdom of Lunda”1856—1884年', 0.4, 1870, 'succession wars and Chokwe raids', '继承战争与乔奎人劫掠', clio=True, psrc=LNW),
          E(60, 1890, 'the country held by Mushid and Kawel, the capital in Chokwe hands (Cliopatria 109.3 for 1885–1889 is the whole kingdom)', '穆希德与卡韦尔所据之地，都城在乔奎人手中（Cliopatria 1885—1889年之109.3为全国）', 0.25, 1890, 'war and occupation', '战争与占领', asrc=LNW)],
    KUB: [E(15, 1650, 'the Bushoong heartland between the Sankuru and the Kasai', '桑库鲁河与开赛河间之布雄核心区', 0.1, 1650, 'no figure', '无数字', asrc=KBW),
          E(22, 1740, 'with the lands south along the Kasai; "about the size of New Jersey" (Vansina)', '含沿开赛河之南方诸地；“约新泽西州大小”（万西纳）', 0.15, 1740, 'no figure', '无数字', asrc=KBW),
          E(22, 1850, 'the kingdom at its apex', '王国极盛', 0.17, 1850, 'no figure', '无数字', asrc=KBW),
          E(22, 1890, 'the same lands', '疆土同前', 0.16, 1890, 'no figure', '无数字', asrc=KBW)],
    YEK: [E(150, 1865, 'Katanga with Kazembe\'s west bank', '加丹加及卡宗贝之西岸', 0.4, 1865, 'no figure', '无数字', asrc=YTW),
          E(500, 1886, '"about half a million square kilometres" at its height (enwiki), a sphere of raiding and tribute', '极盛时“约50万平方公里”（英文维基），为劫掠与贡赋之势力范围', 0.6, 1886, 'Bunkeya 60,000–80,000 in 1891 (enwiki)', '1891年本凯亚6万至8万人（英文维基）', asrc=YTW)],
    TIP: [E(300, 1880, 'from the Lualaba to eastern Kasai and the Aruwimi (enwiki), a sphere of tribute; the legacy figure 400', '自卢阿拉巴河至开赛东部与阿鲁维米河（英文维基），为贡赋势力范围；旧有数字400', 0.5, 1880, 'no figure', '无数字', asrc=YTW)],
    KAZ: [E(100, 1830, 'from the Lualaba to the Chambeshi with the tributary chiefdoms (enwiki)', '自卢阿拉巴河至尚贝希河，含纳贡酋邦（英文维基）', 0.3, 1830, 'an army of 20,000 in the Portuguese reports (enwiki)', '葡萄牙报告称兵力两万（英文维基）', asrc=KZW),
          E(70, 1860, 'the kingdom less the west bank taken by Msiri', '王国减去为姆西里所夺之西岸', 0.25, 1860, 'Livingstone doubted he could raise a thousand men (1867)', '利文斯通疑其难集千人（1867年）', asrc=KZW),
          E(40, 1885, 'the Luapula valley and the lands east of Lake Mweru', '卢阿普拉河谷及姆韦鲁湖以东之地', 0.15, 1885, 'no figure', '无数字', asrc=KZW)],
    YAK: [E(40, 1870, 'between the Kwango and the Wamba (the Kasongo Lunda, Kenge and Popokabaka territories, enwiki)', '宽果河与万巴河之间（卡松戈隆达、肯盖与波波卡巴卡诸领地，英文维基）', 0.2, 1870, 'the Yaka number about 300,000 today (enwiki)', '今亚卡人约30万（英文维基）', asrc=YVW),
          E(40, 1890, 'the same lands', '疆土同前', 0.2, 1890, 'the Yaka number about 300,000 today (enwiki)', '今亚卡人约30万（英文维基）', asrc=YVW)],
    VIR: [E(2, 1690, 'the lake shore between Makobola and Kavimvira and its hinterland', '马科博拉至卡维姆维拉间之湖岸及其腹地', 0.02, 1690, 'no figure', '无数字', asrc=YVW),
          E(2, 1780, 'the same lands', '疆土同前', 0.02, 1780, 'no figure', '无数字', asrc=YVW),
          E(1.5, 1860, 'the Bavira country after the Fuliiru settled in its north', '富利鲁人定居其北后之巴维拉地区', 0.03, 1860, 'no figure', '无数字', asrc=YVW)]}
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

# ------------------------------------------------------------------ 9. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', CA); kw.setdefault('end_precision', CA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
XEX = dict(start_precision=XA, end_precision=XA)
ev('Kanyok invasion of Lunda', '卡尼奥克入侵隆达', 'evt.invasion', 1700, 1700, [(LUN, 'affected', '')],
   'Forces of the Kanyok kingdom invaded Lunda while Nawej campaigned against the Sala Mpasu, killed him and built a fortress in Lunda territory; his elected successor Muland drove them out (early 18th century).',
   '卡尼奥克王国之军趁纳韦杰征讨萨拉姆帕苏时入侵隆达，杀之并于隆达境内筑堡；其推选之继承者穆兰德逐之（18世纪初）。', X2(SRC_LUN, YVW), certainty=DP)
ev('Luba–Kazembe war', '卢巴—卡宗贝战争', 'evt.war', 1820, 1840, [(LUB, 'party', ''), (KAZ, 'party', '')],
   'Kumwimba Ngombe of Luba fought Kazembe IV over the lands between the upper Lualaba and the Luvua; Katondo\'s chiefdom among the Zela followed the war (Reefe).',
   '卢巴之库姆温巴·恩贡贝与卡宗贝四世争夺卢阿拉巴河上游与卢武阿河间之地；战后于泽拉人中立卡通多酋邦（里夫）。', X2(SRC_LUB, SRC_KAZ), certainty=DP)
ev('Msiri and Tippu Tip\'s attack on Kazembe', '姆西里与提普·提普攻卡宗贝', 'evt.battle', 1870, 1870, [(KAZ, 'affected', ''), (YEK, 'party', PH_), (TIP, 'party', '')],
   'Tippu Tip, avenging six of his men killed by Kazembe, allied with Msiri and attacked the Luapula capital; Mwata Kazembe VII was killed (1870), and Msiri influenced the choice of the next kings (enwiki "Msiri").',
   '提普·提普为报卡宗贝杀其六人之仇，与姆西里结盟攻卢阿普拉都城；姆瓦塔卡宗贝七世被杀（1870年），姆西里干预其后诸王之选立（英文维基《姆西里》）。', X2(SRC_KAZ, SRC_YEK), certainty=PB, **XEX)
ev('Kuba expansion along the Kasai', '库巴沿开赛河扩张', 'evt.invasion', 1700, 1760, [(KUB, 'party', PH_)],
   'Early in the 18th century Kuete Mbogi extended Kuba power south along the Kasai, and Kot aNce continued the expansion later in the century (enwiki).',
   '18世纪初奎特·姆博吉沿开赛河向南扩展库巴势力，同世纪稍后科特·阿恩采继续扩张（英文维基）。', SRC_KUB, certainty=DP)
ev('Restoration of Lukwesa Mpanga', '卢克韦萨·姆潘加复位', 'evt.succession', 1872, 1872, [(KAZ, 'party', PH_)],
   'Lukwesa Mpanga, displaced by Chinkonkole Kafuti in 1870, defeated him and took the throne of Kazembe (1872).',
   '1870年为钦孔科莱·卡富蒂所取代之卢克韦萨·姆潘加击败之，登卡宗贝王位（1872年）。', SRC_KAZ, certainty=PB, **XEX)
ev('British South Africa Company expedition against Kazembe', '英国南非公司讨伐卡宗贝', 'evt.invasion', 1899, 1899, [(KAZ, 'affected', EN_), (UK, 'party', '')],
   'After Kazembe X refused the Company\'s flag and taxes and defeated its collector\'s force (1897), Sharpe and Codrington sent officers with Sikh and Nyasaland troops who burnt his capital (1899); he took refuge at Johnston Falls mission and then accepted British rule.',
   '卡宗贝十世拒悬公司旗帜、拒纳税并击败其收税官部队（1897年）后，夏普与科德林顿遣军官率锡克与尼亚萨兰部队焚其都城（1899年）；其避入约翰斯顿瀑布传教站，后接受英国统治。', SRC_KAZ, certainty=CT, **XEX)
ev('Chokwe occupation of Lunda', '乔奎占领隆达', 'evt.invasion', 1887, 1897, [(LUN, 'affected', PH_)],
   'Chokwe warriors, once Mushid a Nambing\'s allies, defeated him at Kawend (1887) and held the Lunda capital for ten years; Mushid and Kawel fought from the countryside and with Free State help defeated the war leader Mawoka (1898).',
   '曾为穆希德·阿·南宾盟友之乔奎武士于卡文德败之（1887年），据隆达都城十年；穆希德与卡韦尔自乡野作战，得自由邦之助击败军事首领马沃卡（1898年）。', SRC_LUN, certainty=PB, **XEX)
ev('Michaux treaty with the Mwaant Yaav', '米肖与姆万特亚夫之条约', 'evt.treaty', 1896, 1896, [(LUN, 'party', EN_)],
   'At Kalambakatshak on the Kasidishi, Lieutenant Oscar Michaux of the Congo Free State signed a treaty with Mushid a Nambing (1896), who recognised the Free State\'s sovereignty in return for its help against the Chokwe.',
   '刚果自由邦奥斯卡·米肖中尉于卡西迪希河畔之卡兰巴卡查克与穆希德·阿·南宾订约（1896年），穆希德承认自由邦主权以换取其助攻乔奎人。', SRC_LUN, certainty=CT, **XEX)
ev('Luba succession war of 1886–1891', '1886—1891年卢巴继承战争', 'evt.civil_war', 1886, 1891, [(LUB, 'party', PH_)],
   'After Kasongo Kalombo\'s death the royal sons fought for the throne; Kasongo Nyembo killed five pretenders by 1891, while his brother Kabongo proclaimed himself mulopwe over the north (1889).',
   '卡松戈·卡隆博死后诸王子争位；至1891年卡松戈·恩耶姆博已杀五名争位者，其弟卡邦戈则自立为北部之穆洛佩（1889年）。', SRC_LUB, certainty=PB, **XEX)
ev('Free State expeditions to Luba', '自由邦远征卢巴', 'evt.invasion', 1891, 1892, [(LUB, 'affected', EN_)],
   'The Congo Free State expeditions of Delcommune, Bia and Francqui crossed the Luba lands (1891–1892); Kasongo Nyembo recognised the state\'s suzerainty and Delcommune broke off his march to attack Kabongo.',
   '刚果自由邦德尔孔米纳、比亚与弗朗基之远征队穿越卢巴之地（1891—1892年）；卡松戈·恩耶姆博承认其宗主权，德尔孔米纳中途攻打卡邦戈。', SRC_LUB, certainty=CT, **XEX)
ev('Stairs Expedition to Katanga', '斯泰尔斯远征加丹加', 'evt.invasion', 1891, 1892, [(YEK, 'affected', EN_)],
   'The Congo Free State expedition under William Stairs reached Bunkeya (14 December 1891); Lieutenant Bodson shot Msiri during an attempted arrest (20 December), and Stairs installed Mukanda-Bantu as a chief over a reduced country.',
   '威廉·斯泰尔斯所率刚果自由邦远征队抵本凯亚（1891年12月14日）；博德松中尉于拘捕时射杀姆西里（12月20日），斯泰尔斯立穆坎达-班图为辖地大减之酋长。', SRC_YEK, certainty=CT, start_month='12', start_day='14', **XEX)
ev('Kuba conquest by the Congo Free State', '刚果自由邦征服库巴', 'evt.invasion', 1899, 1900, [(KUB, 'affected', EN_)],
   'The Free State commander at Luluabourg demanded rubber taxes from the Kuba and sent Zappo Zap levies, who massacred villagers (1899); a Free State expedition reached the capital in 1900, the year of five kings, and the kingdom came under the Free State and the Compagnie du Kasai.',
   '卢卢阿堡之自由邦指挥官向库巴征收橡胶税，遣扎波扎普人征收，屠戮村民（1899年）；自由邦远征军于1900年抵都城，是年五王相继，王国归于自由邦与开赛公司。', SRC_KUB, certainty=PB, **XEX)
ev('Tippu Tip takes Utetera', '提普·提普接管乌特特拉', 'evt.coup', 1870, 1870, [(TIP, 'party', ST_)],
   'Tippu Tip restored the deposed sultan Pange Bondo of Utetera and took over the sultanate from Kassongo Rushie (between 1867 and 1874), then ruled the region with a tribute system over the local sultans.',
   '提普·提普复立被废之乌特特拉苏丹潘格·邦多，自卡松戈·鲁希手中接管苏丹国（1867至1874年间），此后以贡赋制统治诸地方苏丹。', SRC_TIP, certainty=DP)
ev('Tippu Tip appointed governor of Stanley Falls', '提普·提普出任斯坦利瀑布总督', 'evt.treaty', 1887, 1887, [(TIP, 'party', EN_), (ZAN, 'party', '')],
   'At Stanley\'s proposal, agreed by Leopold II and Sultan Barghash, Tippu Tip accepted the governorship of the Stanley Falls district of the Congo Free State (24 February 1887).',
   '经斯坦利提议，利奥波德二世与巴尔加什苏丹同意，提普·提普接受刚果自由邦斯坦利瀑布区总督之职（1887年2月24日）。', SRC_TIP, certainty=CT, start_month='2', start_day='24', **XEX)
ev('Yaka wars with the Congo Free State', '亚卡对刚果自由邦之战', 'evt.war', 1892, 1893, [(YAK, 'affected', EN_)],
   'After Dhanis\'s negotiation (1890), Free State forces fought two wars with the kyambvu of Kasongo Lunda: the principal Belgian agent died in the first (1892), and the kyambvu was killed in the second (1893); resistance went on in passive form.',
   '丹尼斯谈判（1890年）后，自由邦军与卡松戈隆达之基安布武两度交战：首战（1892年）比方主要官员身亡，第二战（1893年）基安布武被杀；其后抵抗转为消极形式。', SRC_YAK, certainty=PB, **XEX)
ev('Free State post at Uvira', '自由邦乌维拉哨所', 'evt.annexation', 1898, 1898, [(VIR, 'affected', EN_)],
   'Lieutenant Chargeois founded a Congo Free State post at Uvira on Lake Tanganyika (1898), and the kings of the Bavira reigned under the Free State.',
   '沙尔热瓦中尉于坦噶尼喀湖畔乌维拉建立刚果自由邦哨所（1898年），巴维拉诸王此后于自由邦治下在位。', SRC_VIR, certainty=PB, **XEX)

# ------------------------------------------------------------------ 10. records (exclusions.csv)
XS = []
def X(**kw):
    XS.append(d.add_exclusion(**kw))
X(name_en='Kazembe under the Mwaant Yaav\'s appointment (c. 1740–1805)', name_zh='受姆万特亚夫委任之卡宗贝（约1740—1805年）', start=1740, end=1805, start_precision=CA, end_precision=XA,
  region_id='reg.south_africa', outcome='i5_v1', related_polity_id=LUN, source=SRC_KAZ,
  reason_en='Tested under S314 R3 a (D3 a): Ng\'anda Bilonda (c. 1740) and Kanyembo Mpemba, who conquered the Shila of the Luapula, held the title Kazembe '
            'from the Mwaant Yaav, and Lukwesa Ilunga was designated by the Mwaant Yaav as a boy (c. 1750) and invested about 1760 (Encyclopaedia Africana); '
            'the line was a member of Lunda (V1) until his son succeeded at the Luapula court in October 1805, from which the Kingdom of Kazembe is a polity. '
            'Lacerda\'s journal (1798) falls in these years (S319)',
  reason_zh='依S314 R3 a检验（D3 a）：恩甘达·比隆达（约1740年）与征服卢阿普拉希拉人之坎延博·姆彭巴持姆万特亚夫所授卡宗贝称号，卢克韦萨·伊隆加幼时为姆万特亚夫所指定（约1750年）、'
            '约1760年受封（《非洲百科》）；此世系为隆达之成员（V1），至1805年10月其子于卢阿普拉朝廷继位，自此卡宗贝王国为政体。拉塞尔达日志（1798年）属此期间（S319）')
X(name_en='Luba and Lunda satellite kingdoms (Kanyok, Kalundwe, the Songye chiefdoms, the Ndembu and Luvale chiefdoms; c. 1650–1900)', name_zh='卢巴与隆达之卫星王国（卡尼奥克、卡隆德韦、松耶酋邦、恩登布与卢瓦莱酋邦；约1650—1900年）',
  start=1650, end=1900, start_precision=CA, end_precision=CA, region_id='reg.central_africa', outcome='i4', related_polity_id=LUB, source=';'.join((W, LBW, LNW, YVW, INS)),
  reason_en='Tested singly under S314 R3 a and I4 (C021): Kanyok, a Luba-speaking kingdom, refused Kalundwe\'s tribute and killed Nawej of Lunda in the '
            'early 18th century, and with Kalundwe resisted the Luba in the 19th; the Songye chiefdoms paid tribute to Luba raids; the Ndembu (Kanongesha), '
            'Luvale and other upper Zambezi chiefs held Lunda titles and sent gifts through Kazembe; none has a succession of two dated rulers in the sources read '
            '(`i4`); the Lunda title-holders who kept the Mwaant Yaav\'s appointment are members (I5 V1) (S319)',
  reason_zh='依S314 R3 a与I4逐一检验（C021）：讲卢巴语之卡尼奥克王国于18世纪初拒向卡隆德韦纳贡并杀隆达之纳韦杰，19世纪与卡隆德韦共抗卢巴；松耶诸酋邦受卢巴劫掠而纳贡；'
            '恩登布（卡农盖沙）、卢瓦莱与赞比西河上游诸酋长持隆达称号并经卡宗贝进献；所读资料中均无两位有年代之相继统治者（`i4`）；仍受姆万特亚夫委任之隆达持衔者为成员（I5 V1）（S319）')
X(name_en='Luba fire kingdoms (Kyombo Mkubwa, Buki, Katondo; c. 1800–1880)', name_zh='卢巴火之王国（基永博·姆库布瓦、布基、卡通多；约1800—1880年）', start=1800, end=1880,
  start_precision=CA, end_precision=CA, region_id='reg.central_africa', outcome='i5_v1', related_polity_id=LUB, source=SRC_LUB,
  reason_en='Vassal kingdoms on the Luba frontier that received the royal embers from the mulopwe for the length of his reign: Kyombo Mkubwa, founded by a '
            'son of Ilunga Sungu between the Lukuga and the Luvua (before 1810), Buki among the Songye, Katondo north-west of Lake Mweru (embers of Ilunga '
            'Kabale); their status lapsed with the king\'s death and had to be renewed by the next (V1: the overlord made their rulers) (S319)',
  reason_zh='卢巴边疆之附庸王国，于穆洛佩在位期间受其王家余烬：伊隆加·松古之子于卢库加河与卢武阿河间所建之基永博·姆库布瓦（1810年前），松耶人中之布基，姆韦鲁湖西北之卡通多（受伊隆加·'
            '卡巴莱之余烬）；其地位随国王之死而失效，须由继位者重授（V1：其统治者由宗主所立）（S319）')
X(name_en='Boma Kingdom and Mwene Muji (c. 1400–1900)', name_zh='博马王国与姆韦内穆吉（约1400—1900年）', start=1400, end=1900, start_precision=CA, end_precision=CA,
  region_id='reg.central_africa', outcome='i4', related_polity_id=KUB, source=';'.join((W, YVW)),
  reason_en='Tested on I4 and V1–V3 (S314 C016): Mwene Muji of the BaNunu on the lower Kasai (Pigafetta\'s "Monemugi", 1591) and the Boma kingdom that split '
            'from it in the early 17th century (fifteen "kings" in the 1640s; the ngeliboma elected by the spirits) are known from Thornton\'s reconstruction and '
            'Vansina\'s traditions; Mwene Muji\'s earliest remembered king is of the mid-19th century and no Boma ruler is dated; no succession of two dated '
            'rulers (`i4`) (S319)',
  reason_zh='依I4与V1—V3检验（S314 C016）：下开赛河巴努努人之姆韦内穆吉（皮加费塔之“Monemugi”，1591年）及17世纪初自其分出之博马王国（1640年代有十五“王”；恩盖利博马由神灵选立）'
            '仅见于桑顿之重建与万西纳所录传说；姆韦内穆吉最早被记得之王属19世纪中叶，博马无一统治者有年代；无两位有年代之相继统治者（`i4`）（S319）')
X(name_en='Ngongo Lutete\'s Tetela state (c. 1880–1893)', name_zh='恩贡戈·卢特特之特特拉国（约1880—1893年）', start=1880, end=1893, start_precision=CA, end_precision=XA,
  region_id='reg.central_africa', outcome='i5_v3', related_polity_id=TIP, source=SRC_TIP,
  reason_en='Tested on V3 (S314 C038): Ngongo Lutete, freed from slavery, controlled the region around Ngandu on the upper Lomami, joined Tippu Tip (1886) and '
            'fought the Congo Arab war under Sefu\'s command, then changed sides late in 1892 and fought for the Free State until his execution (September '
            '1893); his wars were made for his patrons, first the Arabs, then the Free State (`i5_v3`). The label of P01019 is now Tippu Tip\'s state (S319)',
  reason_zh='依V3检验（S314 C038）：脱离奴籍之恩贡戈·卢特特控制洛马米河上游恩甘杜一带，归附提普·提普（1886年），于塞富麾下参与刚果阿拉伯战争，1892年末倒戈，为自由邦作战至被处决'
            '（1893年9月）；其战争皆为庇护者而战，先为阿拉伯人，后为自由邦（`i5_v3`）。P01019之标签今为提普·提普之国（S319）')
X(name_en='Shi kingdoms of Kabare and Ngweshe (c. 1760–1900)', name_zh='卡巴雷与恩圭舍之希人王国（约1760—1900年）', start=1760, end=1900, start_precision=CA, end_precision=CA,
  region_id='reg.central_africa', outcome='defer', related_polity_id=RWA, source=';'.join((W, YVW, WSC)),
  reason_en='Tested on I4 and V1–V3 against Rwanda (S314 C028; D5 a): both pass I4 on WorldStatesmen\'s dated successions (Kabare from Nabushi XX Birhenjira, '
            '1760; Ngweshe from Chirimwentale, c. 1850), but Kigeli IV Rwabugiri\'s campaigns in Bushi (Bunyabungo) in the 1880s–1895, in which he put down '
            'Rutaganda\'s revolt and installed Rwandan chiefs to collect tribute, may make the kingdoms Rwanda\'s dependants (V1–V2) for those years, and the '
            'Free State\'s first act in Bushi is not dated in the sources read; deferred to the G15 Rwanda batch, where Rwanda\'s conquests are read with its '
            'sources (D5 b would add both now) (S319)',
  reason_zh='依I4与V1—V3对照卢旺达检验（S314 C028；D5 a）：二者依WorldStatesmen之有年代继承序列皆过I4（卡巴雷自1760年纳布希二十世比亨吉拉起；恩圭舍自约1850年奇里姆文塔莱起），然基加利'
            '四世鲁瓦布吉里于1880年代至1895年征讨布希（布尼亚邦戈），平定鲁塔甘达之叛并立卢旺达酋长收贡，或使诸王国于此期间为卢旺达之附庸（V1—V2），且所读资料未载自由邦于布希之首次行动年份；'
            '暂缓至G15卢旺达批次，届时以卢旺达资料解读其征服（D5 b则现即增补二国）（S319）')
X(name_en='Kivu chiefdoms of Buhavu, Bahunde, Basibula and the Banyarwanda of Bwisha (c. 1700–1900)', name_zh='基伍之布哈武、巴洪德、巴西布拉诸酋邦与布维沙之巴尼亚卢旺达（约1700—1900年）',
  start=1700, end=1900, start_precision=CA, end_precision=CA, region_id='reg.central_africa', outcome='i4', related_polity_id=RWA, source=';'.join((W, WSC)),
  reason_en='Tested singly on I4 (S314 C028): WorldStatesmen lists the Havu kings of Buhavu undated (Lukara Kamarogosa I c. 1800), the Hunde chiefs of Masisi '
            'undated before 1922, the Basibula of Idjwi with one dated end (Kabego to 1896) and the Banyarwanda of Bwisha with one dated reign (Natte Rugamba I, '
            '1796–1850); no succession of two dated rulers before the colonial administration (`i4`) (S319)',
  reason_zh='依I4逐一检验（S314 C028）：WorldStatesmen所列布哈武之哈武诸王无年代（卢卡拉·卡马罗戈萨一世约1800年），马西西之洪德酋长1922年前无年代，伊杰维岛之巴西布拉仅一终年有记'
            '（卡贝戈至1896年），布维沙之巴尼亚卢旺达仅一王有年代（纳特·鲁甘巴一世，1796—1850年）；殖民统治以前均无两位有年代之相继统治者（`i4`）（S319）')

# ------------------------------------------------------------------ 11. relations
d.add_relation(KAZ, LUN, 'split_from', start='1805', certainty=PB, source=SRC_KAZ,
               note_en='The Kazembe title-holders were sent and appointed by the Mwaant Yaav until Kazembe IV succeeded at the Luapula court (1805); gifts and tribute went on (R3 a)', note_zh='卡宗贝持衔者由姆万特亚夫派遣委任，至卡宗贝四世于卢阿普拉朝廷继位（1805年）；进献与贡赋照旧（R3 a）')
d.add_relation(YAK, LUN, 'split_from', start='1859', certainty=DP, source=SRC_YAK,
               note_en='A Lunda conquest state on the Kwango whose kyambvu held a Lunda title; any tribute to the Mwaant Yaav nominal (Torday)', note_zh='宽果河之隆达征服国，其基安布武持隆达称号；向姆万特亚夫之贡赋仅属名义（托尔代）')

# ------------------------------------------------------------------ 12. crosswalk (Cliopatria v0.21)
d.set_crosswalk(LUN, 'Kingdom of Lunda', relation='same', wikidata='Q1796223', source=W,
                note_en='Snapshots 1709 to 1889 (112.3, 109.2 and 109.3 thousand km²); the data has c. 1665–1896 (date_check: the layer starts 44 years late and ends 7 years early)',
                note_zh='快照1709—1889年（11.23万、10.92万与10.93万平方公里）；本数据为约1665—1896年（date_check：图层起始晚44年，终止早7年）')

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = g('C', 'Ordinary for the period.', '同期一般水平。')
STE = g('C', 'Iron, copper and salt working; no wheel or plough.', '冶铁、炼铜与制盐；无轮无犁。')
SSO = g('C', 'Royal kin, titled nobles, free villagers and slaves.', '王族、持衔贵族、自由村民与奴隶。')
SSL = g('D', 'Slave raiding and sale to the caravans.', '劫奴并售与商队。')
TRB = g('C', 'Tribute in salt, copper, fish and cloth.', '以盐、铜、鱼与布纳贡。')
RT = {
  LUB: [CC(TRB, L('wars of succession in tradition.', '传说中之继承战争。'), g('B', 'Sacred kingship, kitenta shrines and the Mbudye memory.', '神圣王权、基滕塔圣祠与姆布迪耶之记忆。'), STE,
           L('kings known from tradition.', '诸王仅见于传说。'), SSO),
        CC(TRB, g('C', 'Raids on the Songye for tribute.', '袭击松耶人以征贡。'), g('B', 'Luba court sculpture and memory boards.', '卢巴宫廷雕刻与记忆板。'), STE,
           g('C', 'A mulopwe with bamfumu nobles.', '穆洛佩与班富穆贵族。'), SSO),
        CC(g('B', 'Copper, salt and iron trade across the savanna.', '跨草原之铜、盐与铁贸易。'), g('B', 'Expansion east to the Lukuga; war with Kazembe.', '东扩至卢库加河；与卡宗贝交战。'),
           g('B', 'Royal staffs, headrests and the Mbudye society.', '王杖、头枕与姆布迪耶会。'), STE, g('B', 'Fire kingdoms and titled governors.', '火之王国与持衔长官。'), SSO),
        CC(g('B', 'Ivory and slaves to the Swahili caravans.', '向斯瓦希里商队输出象牙与奴隶。'), g('B', 'The widest extent under Ilunga Kabale.', '伊隆加·卡巴莱时疆域最广。'),
           g('B', 'Court arts and kasala poetry.', '宫廷艺术与卡萨拉诗歌。'), STE, g('C', 'Wide but loose tributary rule.', '广而松散之贡赋统治。'), SSL),
        CC(g('D', 'Trade broken by war and raiders.', '贸易为战争与劫掠者所断。'), g('D', 'Five pretenders killed; the realm divided.', '五名争位者被杀；国土分裂。'), ORDY, STE,
           g('D', 'Rival kings in north and south.', '南北对立之王。'), SSL)],
  LUN: [CC(TRB, g('C', 'Wars with Kanyok and the Sala Mpasu.', '与卡尼奥克及萨拉姆帕苏交战。'), L('court offices attested only later.', '宫廷官职仅见于后世记载。'), STE,
           g('B', 'Perpetual kinship and positional succession.', '永续亲属关系与位置继承。'), SSO),
        CC(g('B', 'Tribute from a widening ring of title-holders.', '日益扩大之持衔者圈层之贡赋。'), g('B', 'Conquests past the Kasai, to the Kwango and the Luapula.', '越开赛河、至宽果河与卢阿普拉河之征服。'),
           g('C', 'The lukano bracelet and the royal legend.', '卢卡诺手镯与王室传说。'), STE, g('B', 'A model of government copied across the savanna.', '为草原各地仿效之治理模式。'), SSO),
        CC(g('B', 'The Musumba a hub of the trade to Angola.', '穆松巴为通往安哥拉贸易之枢纽。'), g('C', 'Defended the commonwealth\'s core.', '保卫共同体核心。'),
           g('B', 'The planned Musumba with moats and courts.', '设壕与庭院之规划王城穆松巴。'), STE, g('B', 'Electors, queen mother and a stable long reign.', '选王者、王太后与稳定之长期在位。'), SSL),
        CC(g('C', 'Ivory and wax traded through the Chokwe.', '经乔奎人交易象牙与蜡。'), g('D', 'Chokwe mercenaries decided the wars.', '乔奎雇佣兵左右战局。'), ORDY, STE,
           g('D', 'Eleven kings in 35 years.', '35年间十一王。'), SSL),
        CC(g('D', 'The capital occupied; trade lost.', '都城被占；贸易尽失。'), g('D', 'Defeated at Kawend; guerrilla resistance.', '败于卡文德；游击抵抗。'), ORDY, STE,
           g('D', 'A king in the countryside.', '国王流居乡野。'), SSL)],
  KUB: [CC(g('C', 'Raffia cloth and farming in the forest edge.', '森林边缘之酒椰布与农耕。'), L('known from tradition.', '仅见于传说。'),
           g('B', 'Shyaam\'s legend and the titled court.', '沙阿姆之传说与持衔宫廷。'), STE, g('B', 'A council of the subgroups and titled offices.', '诸族会议与封衔官职。'), SSO),
        CC(g('C', 'Raffia and new crops.', '酒椰与新作物。'), g('C', 'Expansion south along the Kasai.', '沿开赛河南扩。'),
           g('A', 'The ndop royal figures and raffia textiles.', '恩多普王像与酒椰织品。'), g('B', 'Fine carving, weaving and smithing.', '精湛之雕刻、编织与锻造。'),
           g('B', 'Merit titles under the nyim.', '尼姆治下之功绩封衔。'), SSO),
        CC(g('B', 'American crops and a prosperous raffia trade.', '美洲作物与繁荣之酒椰贸易。'), ORDY,
           g('B', 'Court arts, masks and palm-wine cups.', '宫廷艺术、面具与棕榈酒杯。'), g('B', 'Fine carving, weaving and smithing.', '精湛之雕刻、编织与锻造。'),
           g('B', 'Courts, juries, police and taxation.', '法庭、陪审、警察与税收。'), g('B', 'Half the Bushoong men held titles; little slave trade.', '布雄男子半数持衔；奴隶贸易甚少。')),
        CC(g('C', 'Rubber taxes from 1899.', '1899年起之橡胶税。'), g('D', 'Raided by the Zappo Zap; conquered.', '遭扎波扎普人劫掠；被征服。'),
           g('B', 'Masks and textiles collected by visitors.', '为访客所收藏之面具与织品。'), STE, g('C', 'Rapid successions under pressure.', '外压下之频繁继位。'), SSO)],
  YEK: [CC(g('B', 'Katanga copper, ivory and slaves for guns.', '以加丹加铜、象牙与奴隶换枪械。'), g('B', 'Conquered Kazembe\'s west bank.', '征服卡宗贝之西岸。'), ORDY, STE,
           g('C', 'A warlord over conquered chiefs.', '统辖被征服酋长之军阀。'), SSL),
        CC(g('B', 'The only east–west route across the continent.', '横贯大陆之唯一东西商路。'), g('B', 'The strongest power in south-central Africa.', '中南部非洲最强之势力。'), ORDY,
           g('C', 'Firearms and copper working.', '火器与炼铜。'), g('C', 'Personal rule; the Sanga revolt.', '个人统治；桑加人之叛。'), SSL)],
  TIP: [CC(g('B', 'Ivory and slaves to Zanzibar.', '向桑给巴尔输出象牙与奴隶。'), g('B', 'Gun-armed caravans over many sultans.', '持枪商队凌驾诸苏丹。'), ORDY,
           g('C', 'Firearms and coastal crafts.', '火器与海岸工艺。'), g('C', 'Tribute over local sultans.', '对地方苏丹之贡赋统治。'), g('D', 'A slave-raiding state.', '劫奴之国。'))],
  KAZ: [CC(g('B', 'Copper, ivory and slaves to Tete and Angola.', '向太特与安哥拉输出铜、象牙与奴隶。'), g('B', 'An army of thousands (Portuguese reports).', '兵以千计（葡萄牙报告）。'),
           g('B', 'A court of pomp that impressed Gamitto.', '令加米托惊叹之盛大宫廷。'), STE, g('B', 'Senior chiefs and tribute from Katanga.', '高级酋长与加丹加之贡赋。'), SSO),
        CC(g('C', 'Trade taken over by Msiri and the Swahili.', '贸易为姆西里与斯瓦希里人所夺。'), g('D', 'Lost the west bank; a king killed.', '失西岸；一王被杀。'), ORDY, STE,
           g('D', 'Succession wars and a harsh court.', '继承战争与严酷宫廷。'), SSL),
        CC(g('C', 'Fisheries of Lake Mweru and the Luapula.', '姆韦鲁湖与卢阿普拉河之渔业。'), g('C', 'Defeated the Company\'s force (1897).', '击败公司部队（1897年）。'), ORDY, STE,
           g('C', 'Rival kings; then a single court.', '诸王相争；后归一廷。'), SSO)],
  YAK: [CC(g('C', 'Trade between the Kwango and Angola.', '宽果与安哥拉间之贸易。'), L('no dated wars.', '无有年代之战事。'), g('C', 'Mbwoolo figures and slit drums.', '姆布沃洛像与裂缝鼓。'), STE,
           g('C', 'A Lunda court over Kongo title-holders.', '统辖刚果持衔者之隆达宫廷。'), SSO),
        CC(g('C', 'Trade between the Kwango and Angola.', '宽果与安哥拉间之贸易。'), g('C', 'Killed a Belgian officer in 1892.', '1892年击毙一名比利时官员。'), ORDY, STE,
           g('C', 'Resisted colonial demands.', '抗拒殖民要求。'), SSO)],
  VIR: [CC(g('C', 'Fishing and farming on the lake shore.', '湖岸之渔业与农耕。'), L('known from tradition.', '仅见于传说。'), L('known from tradition.', '仅见于传说。'), STE,
           g('C', 'A mwami over fifty clans.', '统辖五十氏族之姆瓦米。'), SSO),
        CC(g('C', 'Fishing and farming on the lake shore.', '湖岸之渔业与农耕。'), L('the Fuliiru settled in the north.', '富利鲁人定居北部。'), L('known from tradition.', '仅见于传说。'), STE,
           g('C', 'A mwami over fifty clans.', '统辖五十氏族之姆瓦米。'), SSO),
        CC(g('C', 'Slaves and ivory on the lake routes.', '湖上商路之奴隶与象牙。'), ORDY, g('C', 'Islam at court.', '宫廷之伊斯兰教。'), STE,
           g('C', 'A small kingdom allied with the traders.', '与商人结盟之小王国。'), SSL)]}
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS)
