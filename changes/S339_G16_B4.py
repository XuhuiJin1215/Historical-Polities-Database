"""S339 — S3-G16-B4: the Nguni kingdoms, the Xhosa and the Tsonga (R1). The Zulu Kingdom (P00957) and Mthwakazi (P00993) re-phased and their
ruler lists checked; the planned add of S335 (C021, the Swazi Kingdom); the tests of C023 (the Xhosa kingdom and the Rharhabe), C028 (the
Mthethwa paramountcy and the Ndwandwe kingdom), C032 (the Mpondo and Thembu kingdoms), C015 (X1461, the Tembe kingdom and the Tsonga kingdoms of
Delagoa Bay, carried from G15) and C024 (the other Nguni and Xhosa chiefdoms); the Colony of Natal, Zululand, British Kaffraria and Amatongaland
as administrations (W10). Standards v1.63 (R1: F1 applies to the southern African chiefdoms, F3 alone; the S322 R4 a reading of protection
treaties; the S284 R3 a reading of divisions within a reigning house).
Every ruler row checked against the English Wikipedia (the articles named in the sources below) and an independent list: WorldStatesmen "South
African Traditional States", "Eswatini" and "Zimbabwe Traditional States" (read 2026-11-30); the Tembe also against Hedges (1978).
PROPOSED 2026-11-30 (S339). Report notes/sessions/2026-11-30-S339-G16-B4.md. Templates: changes/S338_G16_B3.py, changes/S337_G16_B2.py,
changes/S336_G16_B1.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The start of the Zulu Kingdom (R1 a, F3): 'a' c. 1817, when Shaka took over the Mthethwa alliance after Dingiswayo's death; before it the
     Zulu chiefdom was a Mthethwa dependant that Dingiswayo had given Shaka (V1); Shaka's accession (1816) is the nominal start | 'b' 1816 kept
     (+1 year).
  D2 The end of the Zulu Kingdom: 'a' 1879 kept; Natalia's claim of protection (1840) and the British "protectorate" (1842) were not acted on in
     Zululand (border and land cessions only, S322 R4 a); Cetshwayo's restoration under a British resident (1883) and Dinuzulu's kingship with the
     Boers (1884–1887) recorded `i5_v1` (X1502); nominal end 1887 | 'b' a second span 1883–1887 (+1 span, +1 phase, +2 rows).
  D3 Mthwakazi: 'a' c. 1823–1894 kept, one state across the trek of 1837–1840; the Rudd Concession (1888) and the protectorate of 1891 were not
     obeyed in Matabeleland; ends with the Company's conquest and the izinduna's submission after Lobengula's death (January 1894) | 'b' end 1888,
     the Rudd Concession (WorldStatesmen: "imposes a protectorate") (-6 years, -1 phase).
  D4 The Swazi Kingdom (C021, add): 'a' c. 1745–1895: Ngwane III conquered the country and incorporated "more than a dozen smaller chiefdoms led by
     chiefs from other clans" (F3); ends when the South African Republic's administration took office under the convention of 1894 (21 February
     1895) | 'b' start c. 1815, Sobhuza I's conquest of the Emakhandzambili (-70 years, -1 phase, -4 rows).
  D5 The Xhosa kingdom (C023, test): 'a' passes (F3: the great house held the junior Tshawe chiefdoms and the incorporated Gqunukhwebe as
     dependants; I4 from Beutler's expedition, 1752) and is added for c. 1736–1858 and 1865–1878 (Sarili expelled across the Mbashe, 1858;
     allowed back, 1865) | 'b' recorded `filter` (the king's authority over the junior chiefs a precedence only) (-1 polity, -5 phases, -7 rows).
  D6 Divisions within a reigning house (S284 R3 a): 'a' the Rharhabe right-hand house (c. 1775–1847) and Western Pondoland (1867–1894) recorded
     `i1`, divisions of the Xhosa and Mpondo kingdoms whose senior house claimed both | 'b' each tested as a kingdom (Rharhabe +1 polity, +3 phases,
     +5 rows; Western Pondoland +1 polity, +1 phase, +2 rows).
  D7 The Thembu and Mpondo kingdoms (C032, test): 'a' both pass (F3 and I4) and are added: the Thembu Kingdom c. 1810–1875 (ends when Ngangelizwe
     accepted the Cape's control, 1875), the Mpondo Kingdom c. 1815–1894 | 'b' the Thembu end at the completed annexation, 1885 (+10 years).
  D8 The Mthethwa paramountcy and the Ndwandwe kingdom (C028, test): 'a' both `i4` (no two successive rulers in a record of their time; the
     Ndwandwe also held their dependants for under 25 years, F3) | 'b' the Ndwandwe added for c. 1805–1826 (+1 polity, +1 phase, +2 rows).
  D9 The Tembe kingdom (X1461, C015, test): 'a' passes and is added for c. 1720–1895 (the Dutch post at Delagoa Bay, 1721–1730, names two
     successive Tembe rulers; tribute to the Ndwandwe and the Zulu is no failure; ends with the British protectorate over Amatongaland, 1895);
     X1461 re-read for the other Tsonga kingdoms of Delagoa Bay, `i4` | 'b' start c. 1554, the ruler Tembe named by the Portuguese (+166 years,
     +1 phase).
  D10 The other Nguni and Xhosa chiefdoms (C024): 'a' recorded `filter` (X1501) | 'b' `defer` to the Stage 3 close.
Run from the repo root:  python changes/S339_G16_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S339')
DATE = '2026-11-30'
W = 'enwiki'
ZUL, NDB = 'P00957', 'P00993'
GBR, POR, NTL, SAR = 'P00859', 'P00528', 'P00987', 'P01010'
TAG = ('S3-G16-B4 (S339): ', 'S3-G16-B4（S339）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, XA, CE, YR, UN = 'circa', 'floruit', 'exact', 'century', '', 'unknown'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    ZUW=('enwiki_zulu_g16b4', 'English Wikipedia, "Zulu Kingdom", "Shaka", "Dingane", "Mpande kaSenzangakhona", "Cetshwayo", "Dingiswayo", "Battle of '
         'Ndondakusuka", "Dinuzulu KaCetshwayo" (read through the API in the built-in browser, S339)', 'https://en.wikipedia.org/wiki/Zulu_Kingdom',
         'Shaka king 1816–1828, placed by Dingiswayo; after Dingiswayo\'s death at Zwide\'s hands (1817 in "Mthethwa Kingdom", "around 1816" in "Zulu '
         'Kingdom") Shaka led the Mthethwa alliance; Gqokli Hill (1818), Mhlatuze (1820); about 210,000 km2 by 1822; Shaka killed 24 September 1828; '
         'Dingane 1828-29 January 1840, uMgungundlovu, Blood River (16 December 1838); Mpande\'s flight to Natalia (September 1839), Maqongqo (January '
         '1840), proclaimed king; the treaty of October 1843 on the Natal border; invasion of Swaziland (1852); Ndondakusuka (2 December 1856), '
         'Cetshwayo de facto ruler from 1856; Mpande died 18 October 1872, Cetshwayo acclaimed 1873; the ultimatum (11 December 1878), Isandlwana, '
         'Ulundi (4 July 1879), capture (28 August 1879), thirteen chiefdoms; Cetshwayo restored over a reduced territory (1883), attacked by Zibhebhu '
         '(22 July 1883), died February 1884; Dinuzulu with the Boers (1884), the New Republic; British annexation (1887).'),
    NDW=('enwiki_ndebele_g16b4', 'English Wikipedia, "Mzilikazi", "Lobengula", "Mthwakazi", "First Matabele War", "Battle of Vegkop" (built-in browser, S339)',
         'https://en.wikipedia.org/wiki/Mzilikazi',
         'Mzilikazi left Zululand in 1823, moved into the Transvaal (1826 in one account), dominated it for ten years from strongholds on the Apies '
         'River and at Mosega; Vegkop (16 October 1836); driven across the Limpopo by early 1838; Nkulumane hailed as successor by the northern party; '
         'settled in Matabeleland (1840), capitals Inyathi (to 1859) and Mhlahlandlela; died 9 September 1868 (5 September in one section); Lobengula '
         'chosen after Mbiko Masuku\'s revolt, king 1870–1894; the Tati Concession (1870), the Rudd Concession (30 October 1888), the Pioneer Column '
         '(1890); the war from October 1893, Bulawayo taken (3-4 November 1893), the Shangani Patrol (4 December 1893), Lobengula died 22 or 23 '
         'January 1894 and the izinduna submitted.'),
    SZW=('enwiki_swazi_g16b4', 'English Wikipedia, "History of Eswatini", "Sobhuza I", "Mswati II", "Mbandzeni", "Bhunu", "List of monarchs of Eswatini" '
         '(built-in browser, S339)', 'https://en.wikipedia.org/wiki/History_of_Eswatini',
         'Ngwane III (1745–1780), "the first King of the modern Swazi unitary structure", crossed the Pongola, built Zombodze and "conquered and '
         'established the country Sobhuza inherited, incorporating more than a dozen smaller chiefdoms led by chiefs from other clans" (ca. 1750); '
         'Ndvungunye (1780–1815, killed by lightning); Sobhuza I (1815–1836 in the lead, 1839 elsewhere) moved north to the central Zombodze and '
         'incorporated the Emakhandzambili; Lojiba regent; Mswati II (1840, died August 1865 in the article\'s body, 1868 in its lead), Hhohho; '
         'Tsandzile regent to 1875, Ludvonga II died 1874; Mbandzeni 1875–1889 (1872 in his article), the concessions; the Pretoria (1881) and London '
         '(1884) Conventions; the provisional government of December 1889; the convention of 1894 signed by the Queen Regent and council in December '
         '1894, a protected state of the South African Republic under Krogh; Bhunu installed 1895, died 10 December 1899.'),
    XHW=('enwiki_xhosa_g16b4', 'English Wikipedia, "Gcaleka House", "Rharhabe", "Ngqika", "Hintsa kaKhawuta", "Sarili kaHintsa", "British Kaffraria" '
         '(built-in browser, S339)', 'https://en.wikipedia.org/wiki/Gcaleka_House',
         'The Great House and the Right Hand House of Phalo; Rharhabe crossed the Kei with Phalo\'s blessing and the right-hand heir "still recognizes '
         'the IKumkani as senior"; list: Phalo 1736–1775, Gcaleka 1775–1792, Khawuta 1792–1804, Nqoko (acting) 1804–1820, Hintsa 1820–1835, Sarili '
         '1835–1893 (1892); Hintsa king from 1804, crowned 1820, killed 12 May 1835, capital at Gcuwa (Butterworth); Sarili\'s Great Place at Hohita, '
         'the cattle-killing (1856–1857), exiled beyond the Mbashe and allowed back in 1865, Ngcayechibi\'s War (1877–1878); Ngqika\'s regent '
         'Ndlambe (1782–1796); Queen Adelaide Province (1835–1836) and British Kaffraria (17 December 1847; a crown colony 1860; to the Cape 17 April '
         '1866).'),
    THW=('enwiki_thembu_g16b4', 'English Wikipedia, "Thembu", "Thembuland", "Ngubengcuka" (built-in browser, S339)', 'https://en.wikipedia.org/wiki/Thembuland',
         'Thembuland an independent kingdom of the Hala royal clan; Ngubengcuka (c. 1790 - 10 August 1830) king from 1810, "united the Thembu kingdom"; '
         'Ngangelizwe sought to unite the Xhosa federations, was invaded by Sarili and approached the Cape for incorporation; the Tembuland Annexation '
         'Act (1876) with four magistracies; annexation completed 1885 (Thembuland between Umtata and the Tsomo, 60,000 people).'),
    PDW=('enwiki_mpondo_g16b4', 'English Wikipedia, "Mpondo people", "Pondoland", "Faku kaNgqungqushe" (built-in browser, S339)', 'https://en.wikipedia.org/wiki/Faku_kaNgqungqushe',
         'Faku (born c. 1780) succeeded Ngqungqushe (killed c. 1810–1815), reigned about 50 years; his brothers Cingo and Sitata subordinate rulers; '
         'Ngoza\'s Thembu remnants "assimilated into the Mpondo polity as vassals"; Ncaphayi\'s Bhaca a "semi-autonomous tributary chiefdom" (mid-1820s '
         'to 1845); the Xesibe "another amaMpondo vassal"; the Zulu invasions of 1824 and 1828; Mbolompo (1829); the Wesleyan mission (Jenkins from '
         '1838); the treaty of 1844; Ndamase effectively independent in the west, the kingdom split on Faku\'s death (1867); Xesibeland annexed '
         '(1886); Pondoland annexed to the Cape (1894).'),
    TBW=('enwiki_tembe_g16b4', 'English Wikipedia, "Tembe Kingdom" (with its list of rulers), "Mabudu Tembe", "Tsonga Kingdoms", "Amatongaland", "Maputaland" '
         '(built-in browser, S339)', 'https://en.wikipedia.org/wiki/Tembe_Kingdom',
         'A ruler Tembe recorded by the Portuguese in 1554; ivory trade with the Portuguese, Dutch and British at Delagoa Bay; the split after '
         'Silamboya (1746), Mabudu\'s branch east of the Maputo River; the kingdom from the Maputo River to the sea and from Delagoa Bay to Lake St Lucia '
         'by the early 1800s; tribute or gifts to the Ndwandwe, Mthethwa and Zulu without loss of independence; list (in 18-year steps before 1800): '
         'Sikuke c. 1692–1710, Ludahumba 1710–1728, Silamboya 1728–1746, Mangobe 1746–1764, Mabudu 1764–1782, Mwayi 1782–1800, Makasana 1800–1854, '
         'Noziyingile 1854–1886, Zambili (regent) 1886–1894, Ngwanase 1894–1928; Zambili\'s treaty with Britain (1887), 38,000 people, the British '
         'protectorate over Amatongaland (11 June 1895), the Order in Council of 1896, annexed to Zululand (27 December 1897); about twenty Tsonga '
         'kingdoms c. 1800 (Maputo, Niaca, Matola, Tembe, Mafumo, Mabotsa, Magaia).'),
    MNW=('enwiki_mthethwa_ndwandwe_g16b4', 'English Wikipedia, "Mthethwa Kingdom", "Zwide kaLanga", "Ndwandwe" (built-in browser, S339)',
         'https://en.wikipedia.org/wiki/Mthethwa_Kingdom',
         'The Mthethwa Paramountcy "consisted of roughly 30 Nguni chiefdoms", consolidated by Dingiswayo (killed 1817); the Ndwandwe under Yaka and Zwide '
         '(c. 1805–1820), defeated at Gqokli (1818) and the Mhlatuze (1820); Zwide died 1825 by one account; Soshangane and Zwangendaba led sections '
         'north.'),
    NTW=('enwiki_natal_g16b4', 'English Wikipedia, "Colony of Natal" (built-in browser, S339)', 'https://en.wikipedia.org/wiki/Colony_of_Natal',
         'Farewell\'s cession from Shaka (7 August 1824); Durban laid out (1835); Natalia annexed, the colony proclaimed 4 May 1843; part of the Union '
         '31 May 1910; Zululand added (1897).'),
    WSB=('worldstatesmen_south_africa_bantu', 'WorldStatesmen, "South African Traditional States" (South_Africa_Bantu.html) and "South Africa" (South_Africa.html), '
         'read 2026-11-30 (S339)', 'https://www.worldstatesmen.org/South_Africa_Bantu.html',
         'kwaZulu: Shaka 1816-24 Sep 1828, Dingane Nov 1828-29 Jan 1840, Mpande 10 Feb 1840-18 Oct 1872, Cetshwayo 18 Oct 1872-28 Aug 1879, thirteen '
         'chiefs, Cetshwayo 29 Jan 1883-8 Feb 1884, Dinuzulu from 21 May 1884; "1840 Protectorate of the Boer Republic of Natal; 1842 British '
         'protectorate"; capitals kwaBulawayo c. 1820–1829, uMgungundlovu 1829–1840, uluNdi 1873–1879; British Zululand 21 Jun 1887-1 Dec 1897, the '
         'Zulu Native Reserve 1883. Mthethwa: Jobe 1789–1807, Dingiswayo 1807–1818, Somveli 1818–1824. Ndwandwe: Zwide 1805–1824, Sikhunyane '
         '1824–1826. amaGcaleka "the senior line, to some extent deferred to by all the others": Phalo 1736–1775 ... Sarili 19 May 1835-Feb 1893; '
         'amaRharhabe: Rharhabe 1773–1782, Ndlambe 1782–1796, Ngqika 1796–1829, Maqoma (acting) 1829–1840, Sandile 1840–1878. abaThembu: Ndaba c. '
         '1756-c. 1800, Ngubengcuka 1800-10 Aug 1830, Fadana (acting) 1830–1840, Mthikrakra 1840–1849, Joyi (acting) 1849–1863, Ngangelizwe '
         '1863-31 Dec 1884; incorporated into the Cape 1875; Emigrant Thembuland split 1865. amaPondo: Ngqungqushe d. 1815/20, Faku c. 1820-29 Oct '
         '1867, divided 29 Oct 1867 (East: Mqikela 1867-28 Oct 1887, Sigcau 28 Oct 1887–1905; West: Ndamase 1867–1876, Nqwiliso 1876–1899); '
         'incorporated 17 Mar 1894. Natal: colony 28 Sep 1843 (proclaimed 4 May), Port Natal 1824–1839; British Kaffraria 1847–1866; Amatongaland a '
         'protectorate 11 Jun 1895, annexed to Zululand 31 Dec 1897.'),
    WSZ=('worldstatesmen_swaziland', 'WorldStatesmen, "Eswatini (Swaziland)" (Swaziland.html), read 2026-11-30 (S339)', 'https://www.worldstatesmen.org/Swaziland.html',
         'Ngwane III c. 1760-c. 1780, Queen laYaka regent c. 1780, Ndvungunye c. 1780-c. 1815, Lomvula regent c. 1815, Sobhuza I c. 1815–1839, Lojiba '
         'regent 1839–1840, Mswati II 1840-Aug 1865, Thandile (Tsandzile) regent Aug 1865-Jun 1875, Ludvonga II 1865-18 Mar 1874 (not allowed to '
         'accede), Mbandzeni Jun 1875-7 Oct 1889, Tibati regent 7 Oct 1889-Feb 1895, Ngwane V (Bhunu) 19 Feb 1895-10 Dec 1899; conventions of 1881, '
         '1884, 1890; convention of 10 Dec 1894; protectorate of the South African Republic 21 Feb 1895–1902; capital Enkanini c. 1818–1890.'),
    WSN=('worldstatesmen_zimbabwe_native', '', '', ''),
    HDG=('hedges_trade_politics_1978', 'D. W. Hedges, "Trade and politics in southern Mozambique and Zululand in the eighteenth and early nineteenth centuries" '
         '(PhD thesis, University of London, 1978), read through the web fetch tool (FHYA depot PDF), 2026-11-30', 'https://emandulo.cs.uct.ac.za/collection/FHYA%20Depot/Hedges_Thesis.pdf',
         'The rise of the southern Ronga kingdom of Mabudu from c. 1750 through its control of the coastal trade; the Dutch material of the 1720s-1730s '
         'names Madonmiadom and Mangobe of the Tembe dynasty; Mangobe died about 1758–1765; Nkupo succeeded him and his brothers, Mabudu among them, '
         'declared themselves independent; Mabudu "founded the kingdom" (tradition); the Austrian factory of Bolts (1777–1781) treated separately with '
         'Mabudu; Makhasane succeeded Mabudu "in the last years of the eighteenth century"; Mabudu brought under Ndwandwe control after Dingiswayo\'s '
         'death and in contact with Shaka.'),
    PRS=('xhosa_thembu_independent_g16b4', 'Independent extracts on the Xhosa and Thembu kingdoms: J. B. Peires, "Talking to the Xhosa genealogy" (Toposcope, '
         'Rhodes University; Beutler "the first literate observer" in 1752); Crampton, Peires and Vernon (eds), Into the Hitherto Unknown: Ensign Beutler\'s '
         'Expedition (Van Riebeeck Society, 2013), as catalogued; M. W. Spicer, The War of Ngcayecibi, 1877-8 (MA, Rhodes, 1978); the Rhodes thesis on '
         'Qwathi-Thembu relations ("In 1875, when Ngangelizwe accepted colonial control"); Encyclopaedia Africana, "Sarili" (search extracts, 2026-11-30)',
         'https://journal.ru.ac.za/index.php/toposcope/article/download/2571/1417/1917',
         'Beutler\'s expedition (1752) reached the Xhosa and the "Tambookies"; Sarili the last independent ruler of the amaGcaleka, expelled across the '
         'Mbashe after the cattle-killing, at war with the Thembu in 1858 and 1875, defeated in 1877–1878 and given locations in 1885; Ngangelizwe '
         '(c. 1840–1884) accepted colonial control in 1875 and the Qwathi chief Dalasile, a Thembu dependant, gave in under pressure.'),
    SAH=('nguni_independent_g16b4', 'Independent extracts on the Ndebele and Zulu: South African History Online, "King Mzilikazi" and the 1820s timeline; '
         'Encyclopedia.com, "Mzilikazi"; the Zimbabwe Field Guide (Ekuphumuleni on the upper Olifants about 1823); Rasmussen, Migrant Kingdom (1978), as '
         'cited (search extracts, 2026-11-30)', 'https://www.sahistory.org.za/people/king-mzilikazi',
         'Mzilikazi fled Zululand in 1823 (1821 in the SAHO timeline), built the royal kraal ekuPhumuleni among the Ndzundza on the upper Olifants, '
         'conquered the Pedi, moved to the Vaal (1825) and to the Apies (1827), to Mosega (1832); Mosega sacked (January 1837), defeated in a nine-day '
         'battle (November 1837), across the Limpopo by early 1838.'))
for k, (sid, cit, url, note) in S.items():
    if cit:
        d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms (9 Wikidata requests)
d.add_term('titles', source=WSZ, id='title.ngwenyama', en='Ngwenyama', zh='恩圭尼亚马', note_en='The Swazi king, "the lion" (iNgwenyama), who reigns with the queen mother (Ndlovukati); kept untranslated (A.4)',
           note_zh='斯威士国王，“狮”（伊恩圭尼亚马），与太后（恩德洛武卡蒂）共治；保留原称（A.4）', gender='m')
d.add_term('titles', source=WSB, id='title.inkosi_enkhulu', en='Inkosi enkhulu', zh='因科西恩库卢', note_en='The paramount of a Xhosa, Thembu or Mpondo kingdom ("great chief"; the Xhosa king also Ukumkani); kept untranslated (A.4)',
           note_zh='科萨、滕布或姆蓬多王国之最高首领（“大酋长”；科萨王亦称乌昆卡尼）；保留原称（A.4）', gender='m')
d.add_term('ethnic_groups', source=XHW, id='eth.xhosa', en='Xhosa', zh='科萨', parent='eth.nguni', note_en='The people of the house of Tshawe and Phalo, between the Mbashe and the Fish rivers',
           note_zh='查韦与帕洛王室之民，居姆巴舍河与菲什河之间', level='people')
d.request_wikidata('ethnic_groups', 'eth.xhosa', 'Xhosa people')
d.add_term('ethnic_groups', source=THW, id='eth.thembu', en='Thembu', zh='滕布', parent='eth.nguni', note_en='The Xhosa-speaking people of the Hala royal clan, Thembuland',
           note_zh='哈拉王族之讲科萨语民族，滕布兰', level='people')
d.request_wikidata('ethnic_groups', 'eth.thembu', 'Thembu')
d.add_term('ethnic_groups', source=PDW, id='eth.mpondo', en='Mpondo', zh='姆蓬多', parent='eth.nguni', note_en='The Xhosa-speaking people of the Nyawuza royal clan, Pondoland',
           note_zh='尼亚武扎王族之讲科萨语民族，蓬多兰', level='people')
d.request_wikidata('ethnic_groups', 'eth.mpondo', 'Mpondo people')
d.add_term('languages', source=XHW, id='lang.xhosa', en='Xhosa', zh='科萨语', parent='lang.bantu', note_en='The Nguni language of the Xhosa, Thembu and Mpondo',
           note_zh='科萨、滕布与姆蓬多人之恩古尼语言', level='language', iso639_3='xho', glottocode='xhos1239')
d.request_wikidata('languages', 'lang.xhosa', 'Xhosa language')
for pid_src, tid, en, zh, nen, nzh, men, mzh, cc, req in [
        (ZUW, 'place.kwabulawayo', 'KwaBulawayo', '夸布拉瓦约', 'Shaka\'s capital near the Mhlathuze (c. 1820–1829)', '恰卡于姆拉图泽河畔之都（约1820—1829年）', 'Eshowe', '埃绍韦', 'ZAF', 'Bulawayo (Zulu empire)'),
        (ZUW, 'place.umgungundlovu', 'uMgungundlovu', '乌姆贡贡德洛武', 'Dingane\'s capital in the eMakhosini valley (1829–1838)', '丁干于埃马科西尼河谷之都（1829—1838年）', 'Ulundi', '乌伦迪', 'ZAF', 'UMgungundlovu'),
        (NDW, 'place.inyathi', 'Inyathi', '伊尼亚蒂', 'Mzilikazi\'s first capital in Matabeleland (to 1859)', '姆齐利卡齐于马塔贝莱兰之首都（至1859年）', 'Inyathi', '伊尼亚蒂', 'ZWE', 'Inyathi'),
        (SZW, 'place.zombodze', 'Zombodze', '宗博泽', 'Sobhuza I\'s royal town in central Swaziland, later Bhunu\'s', '索布扎一世于斯威士兰中部之王城，后为布努之都', 'Zombodze', '宗博泽', 'SWZ', 'Zombodze'),
        (XHW, 'place.butterworth', 'Gcuwa (Butterworth)', '古瓦（巴特沃思）', 'Hintsa\'s Great Place on the Gcuwa', '欣察于古瓦河畔之王庭', 'Butterworth', '巴特沃思', 'ZAF', 'Butterworth, South Africa')]:
    d.add_term('places', source=pid_src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc)
    d.request_wikidata('places', tid, req)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n + 1 > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


SRC = {ZUL: X2(W, ZUW, WSB, SAH), NDB: X2(W, NDW, WSN, SAH)}

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [ZUL, NDB]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing (§1a)
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh, tag=True):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=(TAG[0] if tag else '') + nen, note_zh=(TAG[1] if tag else '') + nzh, drop_phases=True)
PH = {}

# --- Zulu (D1 a, D2 a)
d.set_polity(ZUL, source=SRC[ZUL], enwiki='Zulu Kingdom', wikidata='Q729768')
SP(ZUL, 1, 1817, 1879, CA, YR, PB,
   'The Zulu kingdom of Shaka and his successors between the Thukela and the Phongolo, built on the age-regiments (amabutho) and the incorporation '
   'of the conquered chiefdoms under appointed izinduna. D1 a: the start is set at c. 1817 under R1 a (F3): Dingiswayo of the Mthethwa had placed '
   'Shaka over the Zulu chiefdom (1816), which stayed a member of the Mthethwa alliance until Dingiswayo was killed by Zwide of the Ndwandwe (1817 '
   'in "Mthethwa Kingdom", 1818 in WorldStatesmen); Shaka then took over the alliance, survived the Ndwandwe at Gqokli Hill (1818) and broke them '
   'on the Mhlatuze (1820). Nominal start: 1816 (Shaka\'s accession as chief of the Zulu, the year of WorldStatesmen\'s list; D1 b). Dingane '
   'killed Shaka (1828) and was overthrown by Mpande with the Boers of Natalia (1840); the Volksraad\'s claim of a protectorate over Zululand '
   '(1840) and the British "protectorate" of 1842 in WorldStatesmen were not acted on inside the kingdom: they gave borders and land cessions, '
   'and the king kept his own succession, armies and wars (S322 R4 a; D2 a). Cetshwayo, de facto ruler after Ndondakusuka (1856) and king from '
   'Mpande\'s death (1872), was invaded under Frere\'s ultimatum, won at Isandlwana and was defeated at Ulundi (4 July 1879). Ends in 1879: '
   'Cetshwayo was captured (28 August 1879) and Wolseley divided the kingdom among thirteen appointed chiefs. Nominal end: 1887 (Cetshwayo restored '
   'by the British over a reduced territory beside a reserve under a resident (1883) and Dinuzulu installed with the Boers (1884), recorded '
   '`i5_v1` (X1502); British annexation of Zululand, 1887; the King of the Zulu Nation reigns on; D2 b: a second span 1883–1887). Evidence tier A '
   '(I4 v1.24): the Port Natal traders recorded Shaka from 1824 (Farewell\'s cession of 7 August 1824; Fynn and Isaacs), before the midpoint.',
   '恰卡及其继任者于图盖拉河与蓬戈拉河之间之祖鲁王国，建于年龄团营（阿马布托）与由委任之伊津杜纳治理所吞并之酋邦。D1 a：依R1 a（F3）起始定于约1817年：姆特特瓦之丁吉斯瓦约曾立恰卡为祖鲁酋长'
   '（1816年），祖鲁酋邦仍为姆特特瓦联盟之成员，至丁吉斯瓦约为恩德万德韦之兹威德所杀（《姆特特瓦王国》作1817年，WorldStatesmen作1818年）；恰卡遂接掌联盟，于格科克利山抵御恩德万德韦人（1818年），'
   '并于姆拉图泽河击溃之（1820年）。名义起始：1816年（恰卡即祖鲁酋长位，WorldStatesmen名单之年；D1 b）。丁干杀恰卡（1828年），后为姆潘德借纳塔利亚布尔人之助推翻（1840年）；WorldStatesmen所记'
   '人民议会对祖鲁兰之保护主张（1840年）与1842年之英国“保护”均未在王国境内施行：仅涉边界与割地，国王保有自主继承、军队与战争（S322 R4 a；D2 a）。塞奇瓦约于恩东达库苏卡之战（1856年）后为实际统治者，'
   '姆潘德卒（1872年）后为王，因弗里尔之最后通牒遭入侵，胜于伊散德尔瓦纳，败于乌伦迪（1879年7月4日）。止于1879年：塞奇瓦约被俘（1879年8月28日），沃尔斯利将王国分予十三名委任酋长。名义终止：1887年'
   '（1883年英国使塞奇瓦约复位统治缩小之领土，旁设驻扎官治下之保留地，1884年迪努祖鲁借布尔人之助即位，录为`i5_v1`（X1502）；1887年英国吞并祖鲁兰；祖鲁国王延续至今；D2 b：第二时段1883—1887年）。'
   '证据等级A（I4 v1.24）：纳塔尔港商人自1824年起记载恰卡（1824年8月7日法韦尔所获割让；芬恩与艾萨克斯），在中点之前。')
PH[ZUL] = d.rephase(ZUL, [
    P(1817, 1828, 'Shaka\'s conquests', '恰卡之征服',
      'From Shaka\'s leadership of the Mthethwa alliance (c. 1817): the Ndwandwe war, the new regiments and the stabbing spear, the incorporation of the '
      'Qwabe, Hlubi and other chiefdoms, kwaBulawayo, the Port Natal traders, the Mpondo and Gaza campaigns, until his assassination (1828).',
      '自恰卡接掌姆特特瓦联盟（约1817年）起：恩德万德韦之战，新团营与短矛，吞并夸贝、赫卢比等酋邦，夸布拉瓦约，纳塔尔港商人，对姆蓬多与加扎之征，至其遇刺（1828年）止。'),
    P(1828, 1840, 'Dingane', '丁干',
      'From Dingane\'s seizure of power (1828): uMgungundlovu, the war on Mzilikazi (1832), the killing of Retief (1838), Blood River, the flight north '
      'and Mpande\'s revolt, until Dingane\'s overthrow (1840).',
      '自丁干夺权（1828年）起：乌姆贡贡德洛武，攻姆齐利卡齐（1832年），杀雷蒂夫（1838年），血河之战，北逃与姆潘德之叛，至丁干被推翻（1840年）止。'),
    P(1840, 1856, 'Mpande', '姆潘德',
      'From Mpande\'s proclamation (1840): the cession to Natalia, the Natal border treaty (1843), the purge of Gqugqu, the invasion of Swaziland '
      '(1852), until the succession war of his sons (1856).',
      '自姆潘德受拥立（1840年）起：割地予纳塔利亚，纳塔尔边界条约（1843年），诛格古古，入侵斯威士兰（1852年），至其诸子之继承战争（1856年）止。'),
    P(1856, 1872, 'Cetshwayo\'s ascendancy', '塞奇瓦约之崛起',
      'From Ndondakusuka (1856): Cetshwayo the effective ruler beside his father, recognised heir (1861), the Utrecht border dispute and the '
      'firearms trade through Dunn, until Mpande\'s death (1872).',
      '自恩东达库苏卡之战（1856年）起：塞奇瓦约与其父并立而掌实权，被立为继承人（1861年），乌得勒支边界之争与经邓恩之火器贸易，至姆潘德卒（1872年）止。'),
    P(1872, 1879, 'Cetshwayo and the British war', '塞奇瓦约与对英之战',
      'From Mpande\'s death (1872): Cetshwayo\'s installation (1873) and new regiments, the Transvaal border commission, Frere\'s ultimatum (1878), '
      'Isandlwana and Ulundi, until his capture (1879).', '自姆潘德卒（1872年）起：塞奇瓦约即位（1873年）与新团营，德兰士瓦边界委员会，弗里尔之最后通牒（1878年），伊散德尔瓦纳与乌伦迪，至其被俘（1879年）止。',
      short=('the last reign of the independent kingdom, ended by the Anglo-Zulu War', '独立王国之末代统治，止于英祖战争'))],
    source=SRC[ZUL], reason='S339: re-cut under §1a; start c. 1817 (D1 a), end 1879 kept (D2 a)')

# --- Mthwakazi (D3 a)
d.set_polity(NDB, source=SRC[NDB], enwiki='Mthwakazi', wikidata='Q1193853')
SP(NDB, 1, 1823, 1894, CA, YR, PB,
   'The Ndebele (Matabele) kingdom of Mzilikazi and Lobengula, a regimental state on the Zulu model that incorporated the conquered Sotho, Tswana, '
   'Kalanga and Shona as subjects and tributaries. Mzilikazi broke with Shaka and fled Zululand (1823; 1821 in WorldStatesmen), built his first '
   'royal kraal at ekuPhumuleni on the upper Olifants and conquered the Pedi (about 1823), moved to the Vaal (1825), the Apies (1827) and Mosega '
   '(1832), and dominated the Transvaal highveld until the Voortrekkers and their Griqua and Rolong allies sacked Mosega (January 1837) and beat '
   'him in the nine-day battle of November 1837. The start c. 1823 is the first settlement with a defined territory (I3, as the Kololo, S338 D3 a). Nominal start: 1821 (Mzilikazi\'s break with Shaka in '
   'WorldStatesmen; 1823 in enwiki). '
   'D3 a: one state across the trek of 1837–1840 (the S335 reading of migrating states): the northern party installed Nkulumane while Mzilikazi '
   'was missing, and Mzilikazi reunited the nation in Matabeleland (1840), where it repelled the Boers (peace of 1852) and took tribute from the '
   'Shona. Lobengula succeeded after the regency and Mbiko Masuku\'s revolt (1870); the Moffat treaty and the Rudd Concession (1888) and the '
   'protectorate declared in 1891 were not obeyed in Matabeleland, where the king kept his regiments and his raids (S322 R4 a; D3 b: end 1888). '
   'Ends in 1894: the British South Africa Company took Bulawayo (November 1893), Lobengula died a fugitive (22 or 23 January 1894) and the '
   'izinduna submitted. Nominal end: none (no king was installed; the risings of 1896 failed). Evidence tier A (I4 v1.24): the missionaries and '
   'traders met Mzilikazi from 1829 (Moffat; Mosega, 1832), before the midpoint.',
   '姆齐利卡齐与洛本古拉之恩德贝莱（马塔贝莱）王国，一仿祖鲁之团营国家，吸纳被征服之索托、茨瓦纳、卡兰加与绍纳人为臣民与纳贡者。姆齐利卡齐与恰卡决裂出走祖鲁兰（1823年；WorldStatesmen作1821年），'
   '于奥利凡茨河上游建首座王营埃库普穆莱尼并征服佩迪人（约1823年），移居瓦尔河（1825年）、阿皮斯河（1827年）与莫塞加（1832年），称霸德兰士瓦高原，至开拓者及其格里夸与罗隆盟军攻掠莫塞加'
   '（1837年1月）并于1837年11月九日之战中击败之。起始约1823年为首次定居而有确定领土之时（I3，同科洛洛，S338 D3 a）。名义起始：1821年（WorldStatesmen所记姆齐利卡齐与恰卡决裂之年；英文维基作1823年）。D3 a：1837—1840年之迁徙中为同一国家（S335对迁徙国家之解读）：北路人马于'
   '姆齐利卡齐下落不明时立恩库卢马内，姆齐利卡齐于马塔贝莱兰重聚其民（1840年），击退布尔人（1852年议和），并向绍纳人收贡。洛本古拉于摄政与姆比科·马苏库之叛后继位（1870年）；莫法特条约与拉德'
   '特许（1888年）及1891年宣布之保护地均未在马塔贝莱兰得到服从，国王保有团营与袭掠（S322 R4 a；D3 b：止于1888年）。止于1894年：英国南非公司攻取布拉瓦约（1893年11月），洛本古拉逃亡中卒'
   '（1894年1月22或23日），诸伊津杜纳归降。名义终止：无（未立新王；1896年诸起事失败）。证据等级A（I4 v1.24）：传教士与商人自1829年起见姆齐利卡齐（莫法特；莫塞加，1832年），在中点之前。')
PH[NDB] = d.rephase(NDB, [
    P(1823, 1837, 'The kingdom on the highveld', '高原上之王国',
      'From the settlement at ekuPhumuleni (c. 1823): the conquest of the Pedi, the moves to the Vaal, the Apies and Mosega, the wars with the Griqua, '
      'Korana and Dingane\'s Zulu, until the Voortrekker victories (1837).',
      '自定居埃库普穆莱尼（约1823年）起：征服佩迪人，移居瓦尔河、阿皮斯河与莫塞加，与格里夸、科拉纳及丁干之祖鲁人交战，至开拓者获胜（1837年）止。'),
    P(1837, 1840, 'The trek across the Limpopo', '越林波波河之迁徙',
      'From the defeat of November 1837: the two parties across the Limpopo, Nkulumane installed by the northern party, Mzilikazi\'s detour by the '
      'Zambezi, until the reunion in Matabeleland (1840).', '自1837年11月之败起：两路人马越林波波河，北路立恩库卢马内，姆齐利卡齐绕道赞比西河，至于马塔贝莱兰重聚（1840年）止。',
      short=('the migration between the highveld and Matabeleland', '高原与马塔贝莱兰间之迁徙')),
    P(1840, 1868, 'Mzilikazi in Matabeleland', '姆齐利卡齐统治马塔贝莱兰',
      'From the reunion (1840): Inyathi and the regimental towns, the conquest of the Rozvi houses and the Shona tribute, the Boer raids and the peace '
      'of 1852, Moffat\'s mission (1859), until Mzilikazi\'s death (1868).',
      '自重聚（1840年）起：伊尼亚蒂与诸团营城镇，征服罗兹维诸家与绍纳之贡，布尔人袭扰与1852年议和，莫法特之传教团（1859年），至姆齐利卡齐卒（1868年）止。'),
    P(1868, 1870, 'Regency and succession war', '摄政与继承之战',
      'From Mzilikazi\'s death (1868): Mncumbathe\'s regency, the search for Nkulumane, Lobengula\'s acclamation and the revolt of the Zwangendaba '
      'regiment under Mbiko Masuku, until his installation (1870).', '自姆齐利卡齐卒（1868年）起：姆尊巴塔摄政，寻找恩库卢马内，洛本古拉受拥立与姆比科·马苏库率兹万根达巴团营之叛，至其即位（1870年）止。',
      short=('the interregnum between the two kings', '两王之间之空位期')),
    P(1870, 1888, 'Lobengula', '洛本古拉',
      'From Lobengula\'s installation (1870): the Tati Concession, Mangwane\'s invasion (1872), the new Bulawayo (1881), the raids on the Shona and '
      'the Tswana, the hunters and missionaries, until the concessions of 1888.',
      '自洛本古拉即位（1870年）起：塔蒂特许，曼格瓦内之入侵（1872年），新布拉瓦约（1881年），袭掠绍纳与茨瓦纳人，猎人与传教士，至1888年之诸特许止。'),
    P(1888, 1894, 'The concessions and the war', '特许与战争',
      'From the Moffat treaty and the Rudd Concession (1888): the charter (1889), the Pioneer Column (1890), the Victoria incident and the war (1893), '
      'until Lobengula\'s death and the submission (1894).', '自莫法特条约与拉德特许（1888年）起：特许状（1889年），先遣纵队（1890年），维多利亚堡事件与战争（1893年），至洛本古拉卒与归降（1894年）止。',
      short=('the concessions and the Company\'s war that ended the kingdom', '终结王国之特许与公司之战'))],
    source=SRC[NDB], reason='S339: re-cut under §1a; c. 1823–1894 kept as one state across the trek (D3 a)')

# ------------------------------------------------------------------ 2b. new polities: Swazi (C021, D4 a), Xhosa (C023, D5 a), Thembu and Mpondo (C032, D7 a), Tembe (X1461, D9 a)
SZSRC = X2(W, SZW, WSZ)
SWZ = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='B', name_en='Swazi Kingdom', name_zh='斯威士王国', qualifier_en='1745–1895',
                               qualifier_zh='1745—1895年', founder_en='Ngwane III', founder_zh='恩格瓦内三世', present_day_codes='SWZ;ZAF;MOZ'),
    spans=[dict(start=1745, end=1895, start_precision=CA, end_precision=YR, certainty=PB, source=SZSRC, note_en=TAG[0] +
        'The kingdom of the Dlamini kings of the Ngwane (Swazi) north of the Phongolo, planned as an add in S335 (C021, an S41 candidate) under R1 a. '
        'D4 a: the start is set at c. 1745, the accession of Ngwane III, "the first King of the modern Swazi unitary structure", who crossed the '
        'Phongolo, built Zombodze and Hhohho and "conquered and established the country Sobhuza inherited, incorporating more than a dozen smaller '
        'chiefdoms led by chiefs from other clans" (enwiki, "Sobhuza I"): other chiefdoms held as dependants for well over 25 years (F3). Nominal '
        'start: c. 1685 (the Embo-Dlamini chiefs of the list from Ludvonga I in the Lubombo, and Dlamini III, c. 1720–1744; the chiefs before them '
        'are undated tradition). Ndvungunye kept the kingdom against the Ndwandwe; Sobhuza I moved north to the central Zombodze (c. 1820) and '
        'incorporated the Emakhandzambili; Mswati II raided as far as the Soutpansberg and set royal villages to the north; after the regency of '
        'Tsandzile, Mbandzeni granted the concessions that brought the conventions of 1881, 1884 and 1890 (each confirming Swazi independence) and '
        'the provisional government of 1889, which the Swazi council itself appointed. Ends in 1895 (D4 a, S322 R4 a): under the convention of 10 '
        'December 1894, which the Queen Regent and council signed, the South African Republic\'s special commissioner Krogh took over the '
        'administration on 21 February 1895, two days after Bhunu\'s installation (D4 b: start c. 1815 at Sobhuza I). Nominal end: none (the '
        'Ngwenyama reigned on under the South African Republic and the British; the Kingdom of Eswatini, P01218, is the kingdom restored in 1968, '
        'after 73 years, §3.3). Evidence tier B (I4 v1.24): the first contemporary records read are the Port Natal traders\' and missionaries\' '
        'accounts of Sobhuza I in the 1820s-1840s, within 25 years of the midpoint 1820, and the kings before him are known from the lists collected '
        'by Gama, Shepstone and Stuart from the 1890s (borderline, decided as tradition).',
        note_zh=TAG[1] + '蓬戈拉河以北恩格瓦内（斯威士）人德拉米尼诸王之王国，S335依R1 a计划增补（C021，S41候选）。D4 a：起始定于约1745年，即恩格瓦内三世即位，其为“现代斯威士统一体制之首位国王”，'
        '渡蓬戈拉河，建宗博泽与霍霍，并“征服并建立索布扎所继承之国土，吸纳十余个由他族酋长统领之较小酋邦”（英文维基《索布扎一世》）：以他酋邦为附庸远逾25年（F3）。名义起始：约1685年（名单中自卢邦博'
        '山之卢德翁加一世起之恩博—德拉米尼酋长，及德拉米尼三世，约1720—1744年；其前诸酋为无年代之传说）。恩德翁贡耶抵御恩德万德韦人保全王国；索布扎一世北迁中部之宗博泽（约1820年），吸纳埃马坎赞比利'
        '诸氏族；姆斯瓦蒂二世袭掠远至苏特潘斯山，并于北方设王村；灿齐莱摄政后，姆班泽尼所授诸特许引致1881、1884与1890年诸公约（每次皆确认斯威士独立）及1889年由斯威士议会自行任命之临时政府。止于1895年'
        '（D4 a，S322 R4 a）：依太后摄政与议会所签之1894年12月10日公约，南非共和国特别专员克罗格于1895年2月21日接管行政，时布努即位方两日（D4 b：起始约1815年，索布扎一世）。名义终止：无（恩圭尼亚马于'
        '南非共和国与英国治下延续；斯威士兰王国P01218为1968年复立之王国，相隔73年，§3.3）。证据等级B（I4 v1.24）：所读最早同时代记载为19世纪20至40年代纳塔尔港商人与传教士关于索布扎一世之记述，距中点'
        '1820年不足25年，其前诸王据19世纪90年代起甘马、谢普斯通与斯图尔特所辑名单而知（临界，判为传说）。')],
    phases=[P(1745, 1815, 'Ngwane III and Ndvungunye', '恩格瓦内三世与恩德翁贡耶',
              'From Ngwane III\'s accession (c. 1745): the crossing of the Phongolo, Zombodze and Hhohho, the incorporated chiefdoms, the regency of '
              'laYaka and the Ndwandwe wars, until Ndvungunye\'s death by lightning (1815).',
              '自恩格瓦内三世即位（约1745年）起：渡蓬戈拉河，宗博泽与霍霍，诸被吸纳之酋邦，拉亚卡摄政与恩德万德韦之战，至恩德翁贡耶遭雷击身亡（1815年）止。'),
            P(1815, 1840, 'Sobhuza I', '索布扎一世',
              'From Sobhuza I\'s accession (1815): the Ndwandwe pressure and the marriage alliance with Zwide, the move to the central Zombodze, the '
              'Emakhandzambili incorporated, the accommodation with Shaka, until Mswati\'s installation (1840).',
              '自索布扎一世即位（1815年）起：恩德万德韦之压迫与同兹威德之联姻，迁都中部之宗博泽，吸纳埃马坎赞比利诸氏族，与恰卡周旋，至姆斯瓦蒂即位（1840年）止。'),
            P(1840, 1865, 'Mswati II', '姆斯瓦蒂二世',
              'From Mswati II\'s installation (1840): the revolts of his brothers, the regiments and the northern outposts, the Zulu invasion (1852), the '
              'cessions to the Lydenburg Boers, until his death (1865).',
              '自姆斯瓦蒂二世即位（1840年）起：诸兄弟之叛，团营与北方戍所，祖鲁入侵（1852年），割地予莱登堡布尔人，至其卒（1865年）止。'),
            P(1865, 1889, 'Regency and Mbandzeni', '摄政与姆班泽尼',
              'From Mswati\'s death (1865): Tsandzile\'s regency and Ludvonga\'s death, Mbandzeni (1875), the Sekhukhune campaign (1879), the conventions '
              'of 1881 and 1884 and the concessions, until his death (1889).',
              '自姆斯瓦蒂卒（1865年）起：灿齐莱摄政与卢德翁加之死，姆班泽尼（1875年），塞库库内之役（1879年），1881与1884年诸公约与诸特许，至其卒（1889年）止。'),
            P(1889, 1895, 'Regency and the conventions', '摄政与诸公约',
              'From Mbandzeni\'s death (1889): Tibati\'s regency, the provisional government and the concessions court, the convention of 1890, the '
              'convention of 1894, until the South African Republic\'s administration (1895).',
              '自姆班泽尼卒（1889年）起：蒂巴蒂摄政，临时政府与特许法庭，1890年公约，1894年公约，至南非共和国接管行政（1895年）止。',
              short=('the regency in which the conventions ended the kingdom', '诸公约终结王国之摄政期'))],
    ratings={}, source=SZSRC, reason_en='S335 C021 planned add: the Swazi Kingdom, c. 1745–1895')

XHSRC = X2(W, XHW, WSB, PRS)
XHO = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='A', name_en='Xhosa Kingdom', name_zh='科萨王国',
                               founder_en='', founder_zh='', present_day_codes='ZAF'),
    spans=[dict(start=1736, end=1858, start_precision=CA, end_precision=YR, certainty=PB, source=XHSRC, note_en=TAG[0] +
        'The kingdom of the house of Tshawe among the Xhosa between the Mbashe and the Fish rivers, tested in G16 B4 (S335 C023) under R1 a. D5 a: it '
        'passes F3: the king of the great house was the senior lord of the junior Tshawe chiefdoms (the Ntinde, Mbalu, Gwali, Dange and Ndlambe '
        'lines, "to some extent deferred to by all the others", WorldStatesmen) and of incorporated Khoikhoi groups such as the Gqunukhwebe, for far '
        'more than 25 years; and I4, from Ensign Beutler\'s expedition (1752), "the first literate observer" (Peires). The start is set at c. 1736, '
        'Phalo\'s accession after the regency of Mdange (the first king of the lists whose reign a contemporary record meets). Nominal start: c. 1695 '
        '(Ngconde, the first king of the lists with a date; Tshawe and the kings before him are tradition, recorded C002 `i4`). After Phalo the house '
        'divided: Rharhabe, of the right-hand house, crossed the Kei with Phalo\'s blessing (c. 1775) and his successors ruled the western chiefdoms, '
        'while the great house of Gcaleka kept the kingship; under D6 a the right-hand house is a division of this kingdom whose king it acknowledged '
        'as senior (S284 R3 a; X1499). Hintsa (king from 1804, installed 1820) was killed as a hostage of D\'Urban (12 May 1835) and the land west '
        'of the Kei was annexed as Queen Adelaide Province (1835–1836) and as British Kaffraria (1847). Sarili survived the frontier wars, but the '
        'cattle-killing (1856–1857) starved his people, and in February 1858 the Cape police drove him across the Mbashe and held Gcalekaland. Ends '
        'in 1858. Evidence tier A (I4 v1.24): Beutler\'s record (1752) is before the midpoint 1797.',
        note_zh=TAG[1] + '科萨人中查韦王室之王国，居姆巴舍河与菲什河之间，于G16 B4依R1 a检验（S335 C023）。D5 a：符合F3：大宅之王为查韦诸幼支酋邦（恩廷德、姆巴卢、格瓦利、丹格与恩德兰贝诸支，'
        '“其他诸支皆在某种程度上尊之”，WorldStatesmen）及被吸纳之科伊科伊诸群（如古努赫韦贝人）之宗主，远逾25年；亦符合I4，自博伊特勒少尉之考察（1752年）起，即“首位识字之观察者”（皮雷斯）。起始定于约'
        '1736年，即姆丹格摄政后帕洛即位（名单中首位其统治为同时代记载所及之王）。名义起始：约1695年（恩贡德，名单中首位有年代之王；查韦及其前诸王为传说，录为C002 `i4`）。帕洛之后王室分裂：右手宅之'
        '拉哈贝经帕洛允许渡凯河（约1775年），其继任者统治西部诸酋邦，而加莱卡之大宅保有王位；依D6 a，右手宅为本王国之分支，承认其王为长（S284 R3 a；X1499）。欣察（1804年为王，1820年就位）为德班所扣'
        '为人质而被杀（1835年5月12日），凯河以西之地先后被并为阿德莱德王后省（1835—1836年）与英属卡弗拉里亚（1847年）。萨里利历经边境诸战，然杀牛运动（1856—1857年）使其民饥馑，1858年2月开普警察'
        '将其逐过姆巴舍河并据有加莱卡兰。止于1858年。证据等级A（I4 v1.24）：博伊特勒之记载（1752年）在中点1797年之前。'),
           dict(start=1865, end=1878, start_precision=YR, end_precision=YR, certainty=PB, source=XHSRC, note_en=
        'After a gap (1858–1865: Sarili expelled beyond the Mbashe and Gcalekaland held by the Cape police after the cattle-killing), Sarili was '
        'allowed back to the coastal part of Gcalekaland (1865) and ruled it as the last independent Xhosa kingdom, between the Mfengu settled in '
        'Fingoland and the Thembu, whose king he fought in 1872 and 1875 (same king and house after 7 years). A fight at Ngcayechibi\'s feast '
        '(1877) turned into war with the Mfengu and the Cape; Frere, wanting the country for his confederation, sent in colonial and imperial forces, '
        'and the Gcaleka were defeated in the Ninth Frontier War. Ends in 1878, when Sarili fled across the Mbashe and Gcalekaland was occupied. '
        'Nominal end: 1885 (Gcalekaland annexed to the Cape; Sarili reigned in exile among the Bomvana until his death, 1892, and the Xhosa king '
        'reigns on).',
        note_zh='经中断（1858—1865年：杀牛运动后萨里利被逐至姆巴舍河外，加莱卡兰由开普警察据有）后，萨里利获准返回加莱卡兰沿海部分（1865年），以最后之独立科萨王国统治之，介于芬戈兰之'
        '姆芬古人与滕布人之间，曾于1872与1875年与滕布王交战（7年后同王同王室）。恩盖耶奇比宴会上之斗殴（1877年）演为与姆芬古人及开普之战；弗里尔欲取其地以成邦联，遣殖民地与帝国军队入境，加莱卡人'
        '于第九次边境战争中战败。止于1878年：萨里利逃过姆巴舍河，加莱卡兰被占领。名义终止：1885年（加莱卡兰并入开普；萨里利流亡于邦瓦纳人中在位至1892年卒，科萨国王延续至今）。')],
    phases=[P(1736, 1775, 'Phalo', '帕洛',
              'From Phalo\'s accession (c. 1736): the westward expansion to the Fish River, the Gqunukhwebe and the Khoikhoi of Hoho, Beutler\'s '
              'expedition (1752), the quarrel of Gcaleka and Rharhabe, until Phalo\'s death (1775).',
              '自帕洛即位（约1736年）起：西拓至菲什河，古努赫韦贝人与霍霍之科伊科伊人，博伊特勒之考察（1752年），加莱卡与拉哈贝之争，至帕洛卒（1775年）止。'),
            P(1775, 1804, 'Gcaleka and Khawuta', '加莱卡与卡武塔',
              'From Gcaleka\'s accession (1775): the great house east of the Kei, Rharhabe\'s house to the west, the first frontier wars with the '
              'colony, until Khawuta\'s death (1804).', '自加莱卡即位（1775年）起：凯河以东之大宅，河西之拉哈贝宅，与殖民地之首轮边境战争，至卡武塔卒（1804年）止。'),
            P(1804, 1835, 'Nqoko\'s regency and Hintsa', '恩科科摄政与欣察',
              'From Khawuta\'s death (1804): Nqoko\'s regency, Hintsa installed (1820), Amalinde and the expulsion from the Zuurveld, the Mfecane '
              'refugees, the Sixth Frontier War and Hintsa\'s killing (1835).',
              '自卡武塔卒（1804年）起：恩科科摄政，欣察就位（1820年），阿马林德之战与被逐出祖尔费尔德，姆菲卡尼难民，第六次边境战争与欣察被杀（1835年）。'),
            P(1835, 1858, 'Sarili and the cattle-killing', '萨里利与杀牛运动',
              'From Sarili\'s accession (1835): Hohita, the War of the Axe and the Mlanjeni war, British Kaffraria (1847), Nongqawuse\'s prophecies and '
              'the cattle-killing (1856–1857), until his expulsion (1858).',
              '自萨里利即位（1835年）起：霍希塔，斧头之战与姆兰杰尼之战，英属卡弗拉里亚（1847年），农卡乌塞之预言与杀牛运动（1856—1857年），至其被逐（1858年）止。'),
            P(1865, 1878, 'Sarili\'s restored kingdom', '萨里利复立之王国',
              'From Sarili\'s return (1865): the coastal Gcalekaland, the wars with Ngangelizwe\'s Thembu (1872, 1875), the Cape resident, '
              'Ngcayechibi\'s War (1877), until the Gcaleka defeat (1878).',
              '自萨里利返回（1865年）起：沿海之加莱卡兰，与恩甘格利兹韦之滕布人之战（1872年、1875年），开普驻扎官，恩盖耶奇比之战（1877年），至加莱卡战败（1878年）止。')],
    ratings={}, source=XHSRC, reason_en='S335 C023 tested and passing (W12): the Xhosa Kingdom, c. 1736–1858 and 1865–1878')

THSRC = X2(W, THW, WSB, PRS)
THB = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='A', name_en='Thembu Kingdom', name_zh='滕布王国',
                               founder_en='Ngubengcuka', founder_zh='恩古本库卡', present_day_codes='ZAF'),
    spans=[dict(start=1810, end=1875, start_precision=CA, end_precision=YR, certainty=PB, source=THSRC, note_en=TAG[0] +
        'The kingdom of the Hala royal clan of the Thembu between the Mthatha and the upper Kei, tested in G16 B4 (S335 C032) under R1 a. D7 a: it '
        'passes F3: Ngubengcuka "united the Thembu kingdom" and the paramount held the lesser Thembu chiefdoms (the Qwathi of Dalasile, the Tshatshu '
        'and the right-hand and Ixhiba houses) as dependants for more than 25 years; and I4, the kings from Ngubengcuka in the records of the '
        'Wesleyan missions (Clarkebury, 1830) and the Cape. The start is set at c. 1810, Ngubengcuka\'s accession (enwiki; 1800 in WorldStatesmen). '
        'Nominal start: c. 1756 (Ndaba, the first king of WorldStatesmen\'s list with a date; Madiba, Thato and the Hala kings before him are '
        'tradition). The Thembu helped destroy Matiwane\'s Ngwane at Mbolompo (1828); under the regents Fadana and Joyi and the king Mthikrakra they '
        'lost ground to the Gcaleka, and the Emigrant Thembu west of the Indwe broke away (1852–1865). Ngangelizwe (1863), pressed by Sarili after '
        'his ill-treatment of Sarili\'s daughter, sought the Cape\'s protection. Ends in 1875 (D7 a, S322 R4 a): Ngangelizwe accepted colonial '
        'control and a Cape resident (1875), and the Tembuland Annexation Act (1876) created four magistracies (D7 b: 1885). Nominal end: 1885 (the '
        'annexation completed; the Thembu king reigns on). Evidence tier A (I4 v1.24): the first contemporary record read is the missionaries\' of '
        'the 1820s, before the midpoint 1842.',
        note_zh=TAG[1] + '滕布人哈拉王族之王国，居姆塔塔河与凯河上游之间，于G16 B4依R1 a检验（S335 C032）。D7 a：符合F3：恩古本库卡“统一滕布王国”，最高首领以滕布诸小酋邦（达拉西莱之夸蒂、查楚及'
        '右手宅与伊希巴宅）为附庸逾25年；亦符合I4，自恩古本库卡起诸王见于卫斯理宗传教站（克拉克伯里，1830年）与开普之记载。起始定于约1810年，即恩古本库卡即位（英文维基；WorldStatesmen作1800年）。'
        '名义起始：约1756年（恩达巴，WorldStatesmen名单中首位有年代之王；马迪巴、塔托及其前哈拉诸王为传说）。滕布人助歼马蒂瓦内之恩瓜内人于姆博隆波（1828年）；在摄政法达纳、乔伊与国王姆蒂克拉克拉治下'
        '屡失地于加莱卡人，因德韦河以西之移居滕布人分离（1852—1865年）。恩甘格利兹韦（1863年）因虐待萨里利之女而遭萨里利进逼，遂求开普保护。止于1875年（D7 a，S322 R4 a）：恩甘格利兹韦接受殖民控制与'
        '开普驻扎官（1875年），1876年《滕布兰兼并法》设四个治安区（D7 b：1885年）。名义终止：1885年（兼并完成；滕布国王延续至今）。证据等级A（I4 v1.24）：所读最早同时代记载为19世纪20年代传教士之记述，'
        '在中点1842年之前。')],
    phases=[P(1810, 1830, 'Ngubengcuka', '恩古本库卡',
              'From Ngubengcuka\'s accession (c. 1810): the uniting of the Thembu chiefdoms, the Bhaca and Ngwane invasions and Mbolompo (1828), the '
              'first missions, until his death (1830).', '自恩古本库卡即位（约1810年）起：统一滕布诸酋邦，巴卡与恩瓜内之入侵与姆博隆波之战（1828年），首批传教站，至其卒（1830年）止。'),
            P(1830, 1849, 'Fadana\'s regency and Mthikrakra', '法达纳摄政与姆蒂克拉克拉',
              'From Ngubengcuka\'s death (1830): Fadana\'s regency, Mthikrakra (1840), the wars with Sarili\'s Gcaleka (1839, 1843), until Mthikrakra\'s '
              'death (1849).', '自恩古本库卡卒（1830年）起：法达纳摄政，姆蒂克拉克拉（1840年），与萨里利之加莱卡人之战（1839年、1843年），至姆蒂克拉克拉卒（1849年）止。'),
            P(1849, 1875, 'Joyi\'s regency and Ngangelizwe', '乔伊摄政与恩甘格利兹韦',
              'From Mthikrakra\'s death (1849): Joyi\'s regency, the Emigrant Thembu, the cattle-killing years, Ngangelizwe (1863), the wars with Sarili '
              '(1872, 1875), until the Cape\'s control (1875).',
              '自姆蒂克拉克拉卒（1849年）起：乔伊摄政，移居滕布人，杀牛之年，恩甘格利兹韦（1863年），与萨里利之战（1872年、1875年），至开普控制（1875年）止。')],
    ratings={}, source=THSRC, reason_en='S335 C032 tested and passing (W12): the Thembu Kingdom, c. 1810–1875')

PDSRC = X2(W, PDW, WSB)
MPD = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='A', name_en='Mpondo Kingdom', name_zh='姆蓬多王国',
                               founder_en='', founder_zh='', present_day_codes='ZAF'),
    spans=[dict(start=1815, end=1894, start_precision=CA, end_precision=YR, certainty=PB, source=PDSRC, note_en=TAG[0] +
        'The kingdom of the Mpondo between the Mthatha and the Mtamvuna, tested in G16 B4 (S335 C032) under R1 a. D7 a: it passes F3: Faku\'s '
        'brothers Cingo and Sitata ruled large sections under him, Ngoza\'s Thembu remnants stayed as vassals, Ncaphayi\'s Bhaca were "a '
        'semi-autonomous tributary chiefdom" (mid-1820s to 1845) and the Xesibe "another amaMpondo vassal"; and I4, Faku and his successors in the '
        'records of the Port Natal traders (Fynn, 1824) and the Wesleyans (Jenkins from 1838). The start is set at c. 1815, Faku\'s accession after '
        'his father Ngqungqushe was killed against the Bomvana (c. 1810–1815 in enwiki; c. 1820 in WorldStatesmen). Nominal start: 1028 (the founding '
        'of Mpondo tradition; the kings before Ngqungqushe are tradition, recorded C002 `i4`). Faku beat Shaka\'s armies (1824, 1828), joined the '
        'rout of the Ngwane at Mbolompo (1829) and kept his kingdom between Natal and the Cape by treaty (1844). After his death (1867) the right-hand '
        'house of Ndamase ruled Western Pondoland in its own right; under D6 a it is a division of this kingdom, whose great house claimed both '
        '(X1500). Mqikela lost Port St Johns (1878) and Xesibeland (1886). Ends in 1894 (S322 R4 a): Sigcau accepted annexation to the Cape Colony (17 '
        'March 1894). Nominal end: none (the Mpondo king reigns on). Evidence tier A (I4 v1.24): Fynn\'s record (1824) is before the midpoint 1854.',
        note_zh=TAG[1] + '姆蓬多人之王国，居姆塔塔河与姆坦武纳河之间，于G16 B4依R1 a检验（S335 C032）。D7 a：符合F3：法库之弟钦戈与西塔塔于其下统治大片地区，恩戈扎之滕布余众留为附庸，恩卡帕伊之'
        '巴卡人为“半自治之纳贡酋邦”（19世纪20年代中至1845年），谢西贝人为“另一姆蓬多附庸”；亦符合I4，法库及其继任者见于纳塔尔港商人（芬恩，1824年）与卫斯理宗（1838年起詹金斯）之记载。起始定于约1815年，'
        '即其父恩衮古舍于征邦瓦纳人时被杀后法库即位（英文维基作约1810—1815年；WorldStatesmen作约1820年）。名义起始：1028年（姆蓬多传说之建国年；恩衮古舍之前诸王为传说，录为C002 `i4`）。法库击败'
        '恰卡之军（1824年、1828年），参与于姆博隆波击溃恩瓜内人（1829年），并以条约（1844年）于纳塔尔与开普之间保全王国。其卒（1867年）后恩达马塞之右手宅自行统治西蓬多兰；依D6 a为本王国之分支，'
        '其大宅主张兼领两者（X1500）。姆奇凯拉失圣约翰斯港（1878年）与谢西贝兰（1886年）。止于1894年（S322 R4 a）：西格考接受并入开普殖民地（1894年3月17日）。名义终止：无（姆蓬多国王延续至今）。'
        '证据等级A（I4 v1.24）：芬恩之记载（1824年）在中点1854年之前。')],
    phases=[P(1815, 1844, 'Faku\'s wars', '法库之战',
              'From Faku\'s accession (c. 1815): the war on the Bomvana, Ngoza\'s defeat, the Bhaca as tributaries, the Zulu invasions (1824, 1828), '
              'Mbolompo (1829), the Boer raid on the Bhaca (1840), until the treaty of 1844.',
              '自法库即位（约1815年）起：征邦瓦纳人，败恩戈扎，巴卡人纳贡，祖鲁入侵（1824年、1828年），姆博隆波之战（1829年），布尔人袭巴卡（1840年），至1844年之约止。'),
            P(1844, 1867, 'Faku\'s treaty state', '法库之条约国',
              'From the treaty with the Cape (1844): the Bhaca war and Ncaphayi\'s death (1845), Jenkins\'s mission, Ndamase in the west, until Faku\'s '
              'death (1867).', '自与开普订约（1844年）起：巴卡之战与恩卡帕伊之死（1845年），詹金斯之传教，恩达马塞据西部，至法库卒（1867年）止。'),
            P(1867, 1894, 'Mqikela and Sigcau', '姆奇凯拉与西格考',
              'From Faku\'s death (1867): the division of the houses, Mqikela\'s wars with the Bhaca, the loss of Port St Johns (1878) and Xesibeland '
              '(1886), Sigcau (1887), until the annexation (1894).',
              '自法库卒（1867年）起：两宅分立，姆奇凯拉与巴卡人之战，失圣约翰斯港（1878年）与谢西贝兰（1886年），西格考（1887年），至被兼并（1894年）止。')],
    ratings={}, source=PDSRC, reason_en='S335 C032 tested and passing (W12): the Mpondo Kingdom, c. 1815–1894')

TBSRC = X2(W, TBW, HDG, WSB)
TMB = d.add_polity(fields=dict(region_id='reg.south_africa', region2_id='reg.east_africa', evidence_tier='A', name_en='Tembe Kingdom', name_zh='滕贝王国',
                               founder_en='', founder_zh='', present_day_codes='MOZ;ZAF', enwiki='Tembe Kingdom', wikidata='Q136995049'),
    spans=[dict(start=1720, end=1895, start_precision=CA, end_precision=YR, certainty=PB, source=TBSRC, note_en=TAG[0] +
        'The Tsonga (Ronga) kingdom of the Tembe on the south shore of Delagoa Bay and in Maputaland, carried from G15 (S329 `defer`, X1461) and tested '
        'in G16 B4 (S335 C015); the Tsonga kingdoms ("about twenty" c. 1800) are under the F1 threshold, so each is tested singly. D9 a: it passes I4: '
        'the Dutch post at Delagoa Bay (1721–1730) names two successive Tembe rulers, Madonmiadom and Mangobe (Hedges), and the Austrian factory of '
        'Bolts (1777–1781) treated with Mabudu; V1-V3 pass, since the tribute or gifts sent to the Ndwandwe and the Zulu left the kingdom its own '
        'succession, wars and trade. The start is set at c. 1720, the Dutch records. Nominal start: c. 1554 (the ruler Tembe recorded by a Portuguese '
        'chronicler; D9 b). After Mangobe the house divided and Mabudu, his son, "founded the kingdom" east of the Maputo River (Hedges: its rise from '
        'c. 1750), which by the early 1800s reached from Delagoa Bay to Lake St Lucia; the western branch is recorded with the other Tsonga kingdoms '
        '(X1461). The boundary award of 1875 put the northern lands in Portuguese Mozambique; Queen Regent Zambili made a treaty with Britain (1887), '
        'and the British protectorate over Amatongaland (11 June 1895) and the Portuguese campaign of 1895 ended the kingdom. Ends in 1895. Nominal '
        'end: none (Ngwanase ruled the British side under the Special Commissioner; the Tembe chiefs reign on). Evidence tier A (I4 v1.24): the Dutch '
        'record (1720s) is before the midpoint 1807. The dates of enwiki\'s list before 1800 are generation estimates in 18-year steps.',
        note_zh=TAG[1] + '滕贝人于德拉瓜湾南岸与马普塔兰之聪加（龙加）王国，自G15移交（S329 `defer`，X1461），于G16 B4检验（S335 C015）；聪加诸王国（约1800年“约二十个”）未达F1阈值，故逐一检验。'
        'D9 a：符合I4：德拉瓜湾之荷兰据点（1721—1730年）记有两位相继之滕贝统治者马东米亚东与曼戈贝（赫奇斯），博尔茨之奥地利商站（1777—1781年）曾与马布杜订约；V1—V3亦合，因向恩德万德韦与祖鲁所献'
        '之贡赋或礼物未夺其自主继承、战争与贸易。起始定于约1720年，即荷兰记载。名义起始：约1554年（葡萄牙编年史家所记之统治者滕贝；D9 b）。曼戈贝之后王室分裂，其子马布杜“建立王国”于马普托河以东'
        '（赫奇斯：约1750年起兴），19世纪初自德拉瓜湾延至圣卢西亚湖；西支与其他聪加王国同录（X1461）。1875年之划界裁决将北部之地划归葡属莫桑比克；摄政太后赞比利与英国订约（1887年），英国对阿马通加兰之'
        '保护（1895年6月11日）与1895年葡萄牙之役终结王国。止于1895年。名义终止：无（恩瓦纳塞于特别专员下统治英方一侧；滕贝酋长延续至今）。证据等级A（I4 v1.24）：荷兰记载（18世纪20年代）在中点1807年之前。'
        '英文维基名单1800年以前之年代系以18年为一代之推算。')],
    phases=[P(1720, 1760, 'Tembe kings of the Dutch records', '荷兰记载中之滕贝诸王',
              'From the Dutch post at Delagoa Bay (c. 1720): the ivory trade, Madonmiadom and Mangobe, the division of the house after Mangobe, until '
              'Mabudu\'s rise (c. 1760).', '自德拉瓜湾荷兰据点（约1720年）起：象牙贸易，马东米亚东与曼戈贝，曼戈贝后王室分裂，至马布杜兴起（约1760年）止。'),
            P(1760, 1800, 'Mabudu', '马布杜',
              'From Mabudu\'s ascendancy (c. 1760): the kingdom east of the Maputo River, the Austrian factory (1777–1781), the Portuguese return to the '
              'bay, until Makhasane\'s accession (c. 1800).', '自马布杜崛起（约1760年）起：马普托河以东之王国，奥地利商站（1777—1781年），葡萄牙人重返海湾，至马卡萨内即位（约1800年）止。'),
            P(1800, 1854, 'Makhasane', '马卡萨内',
              'From Makhasane\'s accession (c. 1800): the kingdom to Lake St Lucia, Madingi at Kosi Bay, the Ndwandwe and Zulu overlordship, the British '
              'survey (1822), until his death (1854).', '自马卡萨内即位（约1800年）起：王国延至圣卢西亚湖，马丁吉于科西湾，恩德万德韦与祖鲁之宗主，英国勘测（1822年），至其卒（1854年）止。'),
            P(1854, 1895, 'Noziyingile, Zambili and Ngwanase', '诺齐因吉莱、赞比利与恩瓦纳塞',
              'From Noziyingile\'s accession (1854): the boundary award (1875), Zambili\'s regency (1886) and treaty with Britain (1887), the Makhuza '
              'secession, Ngwanase (1894), until the protectorate (1895).',
              '自诺齐因吉莱即位（1854年）起：划界裁决（1875年），赞比利摄政（1886年）及与英国之约（1887年），马库扎分立，恩瓦纳塞（1894年），至保护（1895年）止。')],
    ratings={}, source=TBSRC, reason_en='X1461 tested (S335 C015; D9 a): the Tembe Kingdom, c. 1720–1895')
NEWP = [SWZ, XHO, THB, MPD, TMB]
SRC.update({SWZ: SZSRC, XHO: XHSRC, THB: THSRC, MPD: PDSRC, TMB: TBSRC})
assert NEWP == ['P02381', 'P02382', 'P02383', 'P02384', 'P02385'], NEWP   # the records name them
d.add_relation(NDB, ZUL, 'split_from', start=1823, certainty=CT, source=SRC[NDB],
               note_en='Mzilikazi, a Khumalo chief under Shaka, refused to give up captured cattle and fled Zululand with his regiment (1823)',
               note_zh='恰卡麾下之库马洛酋长姆齐利卡齐拒交所获之牛，率其团营出走祖鲁兰（1823年）')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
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
KG, NW, IE, NK, RG, QR = 'title.king', 'title.ngwenyama', 'title.inkosi_enkhulu', 'title.nkosi', 'title.regent', 'title.queen_regent'
def both(x='', y=''):
    return ('enwiki and WorldStatesmen' + (f'; {x}' if x else ''), '英文维基与WorldStatesmen' + (f'；{y}' if y else ''))

# --- Zulu: enwiki (the kingdom and the kings' articles) against WorldStatesmen
n, z = both('chief of the Zulu from 1816 with Dingiswayo\'s backing (WorldStatesmen 1816); the row starts with the polity (c. 1817); killed 24 September 1828',
            '1816年起借丁吉斯瓦约之助为祖鲁酋长（WorldStatesmen作1816年）；本行始于政体起始（约1817年）；1828年9月24日遇刺')
chk(ZUL, 'R017218', 1817, 1828, CT, n, z, KG, sp=CA, alt_name_en='Shaka Zulu', alt_name_zh='恰卡·祖鲁')
n, z = both('November 1828 (WorldStatesmen) after killing Shaka and Mhlangana; fled after Maqongqo and killed in the Hlatikhulu forest (29 January 1840)',
            '1828年11月（WorldStatesmen）杀恰卡与姆兰加纳后即位；马孔戈之战后出逃，于赫拉蒂库卢林中被杀（1840年1月29日）')
chk(ZUL, 'R017219', 1828, 1840, CT, n, z, KG, alt_name_en='Dingaan', alt_name_zh='丁甘')
n, z = both('proclaimed by the Boers after Maqongqo (10 February 1840, WorldStatesmen); king in name only after 1856; died 18 October 1872',
            '马孔戈之战后由布尔人拥立（1840年2月10日，WorldStatesmen）；1856年后仅具王名；1872年10月18日卒')
chk(ZUL, 'R017220', 1840, 1872, CT, n, z, KG)
n, z = both('from Mpande\'s death (18 October 1872, WorldStatesmen), acclaimed and installed 1873 (enwiki); captured 28 August 1879; restored 1883 (X1502), died 8 February 1884',
            '自姆潘德卒（1872年10月18日，WorldStatesmen）起，1873年受拥立即位（英文维基）；1879年8月28日被俘；1883年复位（X1502），1884年2月8日卒')
chk(ZUL, 'R017221', 1872, 1879, CT, n, z, KG)

# --- Mthwakazi: enwiki against WorldStatesmen ("Zimbabwe Traditional States", amaNdebele)
n, z = both('fled Zululand 1823 (enwiki; 1821 in WorldStatesmen); died 9 September 1868 (5 September in WorldStatesmen and one enwiki section)',
            '1823年出走祖鲁兰（英文维基；WorldStatesmen作1821年）；1868年9月9日卒（WorldStatesmen与英文维基一节作9月5日）')
chk(NDB, 'R018162', 1823, 1868, CT, n, z, KG, sp=CA, alt_name_en='Moselekatse', alt_name_zh='莫塞莱卡策')
n, z = both('eldest son, installed as acting king by the northern party while Mzilikazi was missing (1837–1839 in WorldStatesmen); deposed on his father\'s return, died 1883',
            '长子，姆齐利卡齐下落不明时由北路人马立为代王（WorldStatesmen作1837—1839年）；其父归来后被废，1883年卒')
add(NDB, 'Nkulumane', '恩库卢马内', 1838, 1840, PB, n, z, KG, sp=CA, ep=CA, role='rival_claimant')
n, z = both('Mncumbathe Khumalo, regent 9 September 1868 – 24 January 1870 (WorldStatesmen) while the izinduna sought Nkulumane',
            '姆尊巴塔·库马洛，1868年9月9日至1870年1月24日摄政（WorldStatesmen），时诸伊津杜纳寻找恩库卢马内')
add(NDB, 'Mncumbathe', '姆尊巴塔', 1868, 1870, CT, n, z, RG, role='regent')
n, z = both('installed 24 January 1870 (WorldStatesmen) after crushing Mbiko Masuku\'s revolt; died a fugitive, 22 or 23 January 1894',
            '1870年1月24日即位（WorldStatesmen），此前平定姆比科·马苏库之叛；1894年1月22或23日逃亡中卒')
chk(NDB, 'R018163', 1870, 1894, CT, n, z, KG)

# --- Swazi: enwiki (the list and the kings' articles) against WorldStatesmen ("Eswatini")
add(SWZ, 'Ngwane III', '恩格瓦内三世', 1745, 1780, DP, 'enwiki list 1745–1780; WorldStatesmen c. 1760-c. 1780; the first king of the modern Swazi state; buried at Mbilaneni',
    '英文维基名单1745—1780年；WorldStatesmen约1760—约1780年；现代斯威士国家之首位国王；葬于姆比拉内尼', NW, sp=CA, ep=CA)
add(SWZ, 'LaYaka Ndwandwe', '拉亚卡·恩德万德韦', 1780, 1780, PB, 'Mother of Ngwane III, regent c. 1780 until Ndvungunye\'s accession (enwiki; WorldStatesmen "Queen Nxumalo (Ndwandwe)")',
    '恩格瓦内三世之母，约1780年摄政至恩德翁贡耶即位（英文维基；WorldStatesmen作“纳克苏马洛（恩德万德韦）女王”）', QR, sp=CA, ep=CA, role='regent')
add(SWZ, 'Ndvungunye', '恩德翁贡耶', 1780, 1815, PB, 'enwiki 1780–1815, killed by lightning; WorldStatesmen c. 1780-c. 1815',
    '英文维基1780—1815年，遭雷击身亡；WorldStatesmen约1780—约1815年', NW, sp=CA, alt_name_en='Zikodze', alt_name_zh='齐科泽')
add(SWZ, 'Lomvula Mndzebele', '隆武拉·姆增贝莱', 1815, 1815, PB, 'Regent in 1815 before Sobhuza\'s accession (enwiki list; WorldStatesmen c. 1815)',
    '1815年索布扎即位前摄政（英文维基名单；WorldStatesmen约1815年）', QR, role='regent')
add(SWZ, 'Sobhuza I', '索布扎一世', 1815, 1836, DP, 'enwiki 1815–1836 (death 1839 in WorldStatesmen, 1850 in one section of his article); also Ngwane IV and Somhlolo',
    '英文维基1815—1836年（WorldStatesmen作1839年卒，其条目一节作1850年）；又称恩格瓦内四世与索姆赫洛洛', NW, ep=CA, alt_name_en='Somhlolo', alt_name_zh='索姆赫洛洛')
add(SWZ, 'Lojiba Simelane', '洛吉巴·西梅拉内', 1836, 1840, PB, 'Queen mother and regent until Mswati\'s installation (enwiki list 1836–1840; WorldStatesmen 1839–1840)',
    '太后，摄政至姆斯瓦蒂即位（英文维基名单1836—1840年；WorldStatesmen 1839—1840年）', QR, sp=CA, role='regent')
add(SWZ, 'Mswati II', '姆斯瓦蒂二世', 1840, 1865, DP, 'Installed 1840; died at Hhohho in August 1865 (WorldStatesmen and the body of his enwiki article; August 1868 in its lead)',
    '1840年即位；1865年8月卒于霍霍（WorldStatesmen与其英文维基条目正文；导言作1868年8月）', NW, alt_name_en='Mavuso III', alt_name_zh='马武索三世')
add(SWZ, 'Tsandzile Ndwandwe', '灿齐莱·恩德万德韦', 1865, 1875, CT, 'Queen mother and regent August 1865 – June 1875 (WorldStatesmen "Thandile"; enwiki list 1868–1875), for Ludvonga II, who died in 1874 before installation',
    '太后，1865年8月至1875年6月摄政（WorldStatesmen作“坦迪莱”；英文维基名单1868—1875年），为1874年未即位而卒之卢德翁加二世摄政', QR, role='regent', alt_name_en='LaZidze', alt_name_zh='拉齐泽')
add(SWZ, 'Mbandzeni', '姆班泽尼', 1875, 1889, CT, 'June 1875 – 7 October 1889 (WorldStatesmen; enwiki list 1875; 1872 in his article, the year he was chosen); also Dlamini IV',
    '1875年6月至1889年10月7日（WorldStatesmen；英文维基名单1875年；其条目作1872年，即被选立之年）；又称德拉米尼四世', NW, alt_name_en='Dlamini IV', alt_name_zh='德拉米尼四世')
add(SWZ, 'Tibati Nkambule', '蒂巴蒂·恩坎布莱', 1889, 1895, CT, 'Queen regent 7 October 1889 – February 1895 (WorldStatesmen; enwiki list from 7 April 1889); signed the convention of 1894',
    '摄政太后，1889年10月7日至1895年2月（WorldStatesmen；英文维基名单自1889年4月7日）；签署1894年公约', QR, role='regent')
add(SWZ, 'Bhunu', '布努', 1895, 1895, CT, 'Installed 19 February 1895 (WorldStatesmen; January 1895 in the enwiki list); the row ends with the polity (21 February 1895); reigned under the South African Republic to his death, 10 December 1899',
    '1895年2月19日即位（WorldStatesmen；英文维基名单作1895年1月）；本行止于政体终止（1895年2月21日）；在南非共和国治下在位至1899年12月10日卒', NW, alt_name_en='Ngwane V', alt_name_zh='恩格瓦内五世')

# --- Xhosa: enwiki (the Gcaleka House list, Hintsa, Sarili) against WorldStatesmen (amaGcaleka)
n, z = both('1736–1775; met by Beutler\'s expedition in 1752', '1736—1775年；1752年博伊特勒考察队曾至其处')
add(XHO, 'Phalo', '帕洛', 1736, 1775, PB, n, z, IE, sp=CA)
n, z = both('1775–1792; founder of the great house; father of Khawuta', '1775—1792年；大宅之创立者；卡武塔之父')
add(XHO, 'Gcaleka', '加莱卡', 1775, 1792, PB, n, z, IE)
n, z = both('1792–1804', '1792—1804年')
add(XHO, 'Khawuta', '卡武塔', 1792, 1804, PB, n, z, IE)
n, z = both('brother of Khawuta, acting during Hintsa\'s minority 1804–1820', '卡武塔之弟，于欣察年幼时代理，1804—1820年')
add(XHO, 'Nqoko', '恩科科', 1804, 1820, PB, n, z, RG, role='regent')
n, z = both('king from 1804 and installed 1820 (enwiki; WorldStatesmen from 1820); killed as D\'Urban\'s hostage, 12 May 1835', '1804年为王，1820年就位（英文维基；WorldStatesmen自1820年）；为德班所扣为人质而被杀，1835年5月12日')
add(XHO, 'Hintsa', '欣察', 1804, 1835, CT, n, z, IE, alt_name_en='Hintsa kaKhawuta', alt_name_zh='欣察·卡卡武塔')
n, z = both('from 19 May 1835 (WorldStatesmen); the first row ends with his expulsion across the Mbashe (1858)', '自1835年5月19日（WorldStatesmen）；第一行止于其被逐过姆巴舍河（1858年）')
add(XHO, 'Sarili', '萨里利', 1835, 1858, CT, n, z, IE, alt_name_en='Kreli', alt_name_zh='克雷利')
n, z = both('allowed back in 1865; the second row ends with the defeat of 1878; reigned in exile to his death (1892; February 1893 in WorldStatesmen)', '1865年获准返回；第二行止于1878年之败；流亡中在位至卒（1892年；WorldStatesmen作1893年2月）')
add(XHO, 'Sarili', '萨里利', 1865, 1878, CT, n, z, IE, alt_name_en='Kreli', alt_name_zh='克雷利')

# --- Thembu: enwiki against WorldStatesmen (abaThembu)
n, z = both('king from 1810 (enwiki; 1800 in WorldStatesmen); died 10 August 1830', '1810年为王（英文维基；WorldStatesmen作1800年）；1830年8月10日卒')
add(THB, 'Ngubengcuka', '恩古本库卡', 1810, 1830, PB, n, z, IE, sp=CA, alt_name_en='Vusani', alt_name_zh='武萨尼')
n, z = both('acting 1830–1840 (WorldStatesmen) during Mthikrakra\'s minority', '1830—1840年代理（WorldStatesmen），时姆蒂克拉克拉年幼')
add(THB, 'Fadana', '法达纳', 1830, 1840, PB, n, z, RG, role='regent')
n, z = both('1840–1849 (WorldStatesmen); also Mtirara', '1840—1849年（WorldStatesmen）；又作姆蒂拉拉')
add(THB, 'Mthikrakra', '姆蒂克拉克拉', 1840, 1849, PB, n, z, IE, alt_name_en='Mtirara', alt_name_zh='姆蒂拉拉')
n, z = both('acting 1849–1863 (WorldStatesmen) during Ngangelizwe\'s minority', '1849—1863年代理（WorldStatesmen），时恩甘格利兹韦年幼')
add(THB, 'Joyi', '乔伊', 1849, 1863, PB, n, z, RG, role='regent')
n, z = both('1863 – 31 December 1884 (WorldStatesmen); the row ends with the polity (1875, when he accepted colonial control)', '1863年至1884年12月31日（WorldStatesmen）；本行止于政体终止（1875年，接受殖民控制）')
add(THB, 'Ngangelizwe', '恩甘格利兹韦', 1863, 1875, CT, n, z, IE, alt_name_en='Qeya', alt_name_zh='凯亚')

# --- Mpondo: enwiki against WorldStatesmen (amaPondo, East amaPondo)
n, z = both('accession after Ngqungqushe\'s death (c. 1810–1815 in enwiki; c. 1820 in WorldStatesmen); died 29 October 1867', '恩衮古舍卒后即位（英文维基作约1810—1815年；WorldStatesmen作约1820年）；1867年10月29日卒')
add(MPD, 'Faku', '法库', 1815, 1867, CT, n, z, IE, sp=CA, alt_name_en='Faku kaNgqungqushe', alt_name_zh='法库·卡恩衮古舍')
n, z = both('29 October 1867 – 28 October 1887 (WorldStatesmen, East amaPondo, the great house)', '1867年10月29日至1887年10月28日（WorldStatesmen，东姆蓬多即大宅）')
add(MPD, 'Mqikela', '姆奇凯拉', 1867, 1887, CT, n, z, IE)
n, z = both('from 28 October 1887 (WorldStatesmen); the row ends with the annexation (17 March 1894); died 7 August 1905', '自1887年10月28日（WorldStatesmen）；本行止于兼并（1894年3月17日）；1905年8月7日卒')
add(MPD, 'Sigcau', '西格考', 1887, 1894, CT, n, z, IE)

# --- Tembe: enwiki (the list) against Hedges (1978); dates before 1800 are generation estimates
add(TMB, 'Mangobe', '曼戈贝', 1730, 1760, DP, 'Named in the Dutch records of the 1720s-1730s (Hedges), died about 1758–1765; enwiki\'s list 1746–1764 (a generation estimate); Madonmiadom, named before him by the Dutch, is not entered (no dates)',
    '见于18世纪20至30年代之荷兰记载（赫奇斯），约1758—1765年卒；英文维基名单作1746—1764年（世代推算）；荷兰人在其前所记之马东米亚东不录（无年代）', NK, sp=FL, ep=CA)
add(TMB, 'Mabudu', '马布杜', 1760, 1800, DP, 'Son of Mangobe; ascendancy from the late 1740s or 1750s, treated with Bolts (1777–1781), succeeded by Makhasane in the last years of the 18th century (Hedges); enwiki 1764–1782, with Mwayi 1782–1800, whom Hedges does not name (not entered)',
    '曼戈贝之子；自18世纪40年代末或50年代崛起，曾与博尔茨订约（1777—1781年），18世纪最后数年由马卡萨内继位（赫奇斯）；英文维基作1764—1782年，其后为姆瓦伊1782—1800年，赫奇斯未提及（不录）', NK, sp=CA, ep=CA)
add(TMB, 'Makhasane', '马卡萨内', 1800, 1854, PB, 'enwiki 1800–1854; Hedges: succeeded Mabudu in the last years of the 18th century; tributary to the Ndwandwe and the Zulu kings',
    '英文维基1800—1854年；赫奇斯：18世纪最后数年继马布杜；向恩德万德韦与祖鲁诸王纳贡', NK, sp=CA, alt_name_en='Makasana', alt_name_zh='马卡萨纳')
add(TMB, 'Noziyingile', '诺齐因吉莱', 1854, 1886, PB, 'enwiki 1854–1886; son of Makhasane, father of Ngwanase', '英文维基1854—1886年；马卡萨内之子，恩瓦纳塞之父', NK)
add(TMB, 'Zambili', '赞比利', 1886, 1894, CT, 'Queen regent 1886–1894 for Ngwanase (enwiki); made the treaty with Britain (1887; enwiki "Amatongaland")', '1886—1894年为恩瓦纳塞摄政之太后（英文维基）；与英国订约（1887年；英文维基《阿马通加兰》）',
    QR, role='regent', alt_name_en='Zambili Dlamini', alt_name_zh='赞比利·德拉米尼')
add(TMB, 'Ngwanase', '恩瓦纳塞', 1894, 1895, CT, 'Installed after the regency (enwiki 1894–1928); the row ends with the polity (the protectorate, 1895); recognised by the British as chief of the Tembe',
    '摄政后即位（英文维基1894—1928年）；本行止于政体终止（保护，1895年）；英国承认其为滕贝酋长', NK)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows (split at gaps, V10)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
def spans_of(pid_):
    return [(int(s['start']), int(s['end']), s['start_precision'], s['end_precision']) for s in sorted(d.spans(pid_), key=lambda x: int(x['start']))]
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    for s, e, sp, ep in spans_of(pid_):
        A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
NGR = ('rel.nguni_religion', 'official')
AT = {
    ZUL: [('language', 'lang.zulu', 'official', 'Zulu, the language of the court and the regiments', '祖鲁语，宫廷与团营之语言', CT),
          ('religion', 'rel.zulu_religion', 'official', 'The royal ancestors (amadlozi), Unkulunkulu and the first-fruits ceremony (umkhosi)', '王家祖灵（阿马德洛齐）、乌恩库伦库卢与初果节（乌姆科西）', CT),
          ('ethnic_group', 'eth.zulu', 'ruling', 'The Zulu royal house and the incorporated Nguni chiefdoms', '祖鲁王室与被吸纳之恩古尼诸酋邦', CT)],
    NDB: [('language', 'lang.northern_ndebele', 'official', 'Ndebele (Sindebele), the Nguni speech of the regiments', '恩德贝莱语（辛德贝莱语），团营之恩古尼语', CT),
          ('religion', 'rel.nguni_religion', 'official', 'Nguni ancestor cults and the inxwala first-fruits ceremony; the Mwari shrines of the Kalanga respected', '恩古尼祖先崇拜与因克斯瓦拉初果节；尊重卡兰加人之姆瓦里神龛', PB),
          ('ethnic_group', 'eth.northern_ndebele', 'ruling', 'The Zansi aristocracy of Nguni origin, over the Enhla (Sotho, Tswana) and Holi (Shona, Kalanga) castes', '源出恩古尼之赞西贵族，统驭恩赫拉（索托、茨瓦纳）与霍利（绍纳、卡兰加）两等级', CT)],
    SWZ: [('language', 'lang.swazi', 'official', 'Swati (siSwati)', '斯瓦蒂语（西斯瓦蒂语）', CT),
          ('religion', 'rel.nguni_religion', 'official', 'The royal ancestors and the incwala kingship ceremony', '王家祖灵与因克瓦拉王权仪式', CT),
          ('ethnic_group', 'eth.swazi', 'ruling', 'The Dlamini royal clan and the Bemdzabuko, over the incorporated Emakhandzambili and Emafikamuva', '德拉米尼王族与本赞布库，统驭被吸纳之埃马坎赞比利与埃马菲卡穆瓦', CT)],
    XHO: [('language', 'lang.xhosa', 'official', 'Xhosa (isiXhosa)', '科萨语（伊西科萨语）', CT),
          ('religion', 'rel.nguni_religion', 'official', 'The ancestors (iminyanya), the diviners and the first-fruits ceremony; the prophets of the 1850s', '祖灵（伊明亚尼亚）、占卜者与初果节；19世纪50年代之先知', PB),
          ('ethnic_group', 'eth.xhosa', 'ruling', 'The Tshawe royal clan', '查韦王族', CT)],
    THB: [('language', 'lang.xhosa', 'official', 'Xhosa (the Thembu dialect)', '科萨语（滕布方言）', CT),
          ('religion', 'rel.nguni_religion', 'official', 'The ancestors and the diviners', '祖灵与占卜者', PB),
          ('ethnic_group', 'eth.thembu', 'ruling', 'The Hala royal clan', '哈拉王族', CT)],
    MPD: [('language', 'lang.xhosa', 'official', 'Xhosa (the Mpondo dialect)', '科萨语（姆蓬多方言）', CT),
          ('religion', 'rel.nguni_religion', 'official', 'The ancestors and the diviners; the Wesleyan mission tolerated', '祖灵与占卜者；容许卫斯理宗传教', PB),
          ('ethnic_group', 'eth.mpondo', 'ruling', 'The Nyawuza royal clan', '尼亚武扎王族', CT)],
    TMB: [('language', 'lang.tsonga', 'official', 'Ronga (Tsonga) of the Tembe', '滕贝人之龙加语（聪加语）', PB),
          ('religion', 'rel.african_traditional', 'official', 'The royal ancestors and rain-making', '王家祖灵与祈雨', PB),
          ('ethnic_group', 'eth.tsonga', 'ruling', 'The Tembe (abakwaMabudu) royal house', '滕贝（阿巴夸马布杜）王室', CT)]}
for pid_, rows_ in AT.items():
    for attr, val, role, nen, nzh, cert in rows_:
        AS(pid_, attr, val, role, nen, nzh, cert=cert)
A(ZUL, 'language', 'lang.zulu', 'majority', 1817, 1879, 'Zulu and related Nguni speech of the incorporated chiefdoms', '被吸纳诸酋邦之祖鲁语与相近之恩古尼语', cert=PB, primary=F, sp=CA)
A(NDB, 'ethnic_group', 'eth.sotho', 'major', 1823, 1837, 'The Sotho and Tswana incorporated on the highveld (Enhla)', '于高原所吸纳之索托与茨瓦纳人（恩赫拉）', cert=PB, sp=CA)
A(NDB, 'ethnic_group', 'eth.shona', 'majority', 1840, 1894, 'The Kalanga and Shona of Matabeleland and the tributary chiefdoms (Holi)', '马塔贝莱兰与纳贡诸酋邦之卡兰加与绍纳人（霍利）', cert=PB)
for pid_, nen, nzh in [(ZUL, 'King with the izinduna and the great council; the age-regiments under royal command', '国王与诸伊津杜纳及大议会；王所统领之年龄团营'),
                       (NDB, 'King with the izinduna of the regimental towns', '国王与诸团营城镇之伊津杜纳'),
                       (SWZ, 'Ngwenyama with the queen mother (Ndlovukati) and the council (Liqoqo)', '恩圭尼亚马与太后（恩德洛武卡蒂）及议会（利科科）'),
                       (XHO, 'King of the great house with the councillors (amaphakathi); the junior chiefdoms ruled by princes of the house', '大宅之王与议事者（阿马帕卡蒂）；幼支酋邦由王室诸子治理'),
                       (THB, 'Paramount with the great council; regents during minorities', '最高首领与大议会；君幼时由摄政'),
                       (MPD, 'King with the councillors and the subordinate royal chiefs', '国王与议事者及从属之王族酋长'),
                       (TMB, 'King with the royal princes over the districts', '国王与治理诸区之王子')]:
    for s, e, sp, ep in spans_of(pid_):
        A(pid_, 'government_type', 'gov.mon', '', s, e, nen, nzh, cert=PB, sp=sp, ep=ep)
A(ZUL, 'capital', 'place.kwabulawayo', 'seat', 1820, 1829, 'Shaka\'s kwaBulawayo (WorldStatesmen c. 1820–1829)', '恰卡之夸布拉瓦约（WorldStatesmen约1820—1829年）', cert=PB, sp=CA)
A(ZUL, 'capital', 'place.umgungundlovu', 'seat', 1829, 1838, 'Dingane\'s uMgungundlovu, burnt after Blood River (1838)', '丁干之乌姆贡贡德洛武，血河之战后焚毁（1838年）', cert=CT)
A(ZUL, 'capital', 'place.ulundi', 'seat', 1873, 1879, 'Cetshwayo\'s oNdini (Ulundi), burnt after the battle (1879)', '塞奇瓦约之翁迪尼（乌伦迪），战后焚毁（1879年）', cert=CT)
A(NDB, 'capital', 'place.inyathi', 'seat', 1840, 1859, 'Inyathi, Mzilikazi\'s first capital in Matabeleland, abandoned in 1859', '伊尼亚蒂，姆齐利卡齐于马塔贝莱兰之首都，1859年放弃', cert=PB, sp=CA)
A(NDB, 'capital', 'place.bulawayo', 'seat', 1870, 1893, 'Lobengula\'s kwaBulawayo (old Bulawayo from 1870, the new town from 1881), burnt on his flight', '洛本古拉之夸布拉瓦约（1870年起旧布拉瓦约，1881年起新城），出逃时焚毁', cert=CT)
A(SWZ, 'capital', 'place.zombodze', 'seat', 1820, 1840, 'Sobhuza I\'s Zombodze in central Swaziland', '索布扎一世于斯威士兰中部之宗博泽', cert=PB, sp=CA)
A(XHO, 'capital', 'place.butterworth', 'seat', 1820, 1835, 'Hintsa\'s Great Place at Gcuwa (Butterworth)', '欣察于古瓦（巴特沃思）之王庭', cert=PB, sp=CA)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (ZUL, 'alternative', 'KwaZulu', '夸祖鲁', 1817, 1879, 'The Zulu name, "place of the Zulu" (enwiki)', '祖鲁语名，“祖鲁人之地”（英文维基）'),
        (ZUL, 'alternative', 'Zululand', '祖鲁兰', 1817, 1879, 'The English name of the kingdom and its country', '王国及其地之英语名'),
        (NDB, 'alternative', 'Matabeleland', '马塔贝莱兰', 1840, 1894, 'The English name of the kingdom north of the Limpopo (enwiki)', '林波波河以北王国之英语名（英文维基）'),
        (SWZ, 'alternative', 'KaNgwane', '卡恩格瓦内', 1745, 1895, 'The Swazi name, "country of Ngwane" (enwiki)', '斯威士语名，“恩格瓦内之国”（英文维基）'),
        (SWZ, 'alternative', 'Swaziland', '斯威士兰', 1850, 1895, 'The European name, from Mswati (WorldStatesmen: coined c. 1850)', '欧洲人所用之名，源自姆斯瓦蒂（WorldStatesmen：约1850年创）'),
        (XHO, 'alternative', 'Gcalekaland', '加莱卡兰', 1775, 1878, 'The country of the great house east of the Kei', '凯河以东大宅之地'),
        (XHO, 'historiographic', 'House of Phalo', '帕洛之宅', 1736, 1858, 'Peires\'s title for the Xhosa kingdom before the cattle-killing', '皮雷斯对杀牛运动前科萨王国之称'),
        (THB, 'alternative', 'Thembuland', '滕布兰', 1810, 1875, 'The country of the Thembu (enwiki)', '滕布人之地（英文维基）'),
        (THB, 'alternative', 'Tambookieland', '坦布基兰', 1810, 1875, 'The 19th-century colonial name (enwiki)', '19世纪之殖民地称呼（英文维基）'),
        (MPD, 'alternative', 'Pondoland', '蓬多兰', 1815, 1894, 'The country of the Mpondo (enwiki)', '姆蓬多人之地（英文维基）'),
        (TMB, 'alternative', 'Mabudu Kingdom', '马布杜王国', 1760, 1895, 'The Mabudu-Tembe branch; Maputo and Maputaland take its name (enwiki, Hedges)', '马布杜—滕贝支；马普托与马普塔兰由此得名（英文维基，赫奇斯）'),
        (TMB, 'alternative', 'Amatongaland', '阿马通加兰', 1887, 1895, 'The British name in the treaty of 1887 (enwiki)', '1887年条约中之英国称呼（英文维基）')]:
    for a_, b_, _, _ in spans_of(pid_):
        if a_ <= e and s <= b_:
            d.add_name(pid_, typ, en, zh, start=max(s, a_), end=min(e, b_), source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, aen, azh, p, py, pen, pzh, asrc, gis=False):
    if gis:
        d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method='gis', area_source=CLIO, area_certainty=PB,
                      population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=asrc, population_certainty=DP,
                      note_en=f'Area: about {a:g} thousand km² (Cliopatria {aen}). Population: about {p:g} million ({pen}; rough estimate).',
                      note_zh=f'面积：约{a:g}千平方公里（Cliopatria{azh}）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=X2(asrc, CLIO))
    else:
        d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method='estimate', area_source=asrc, area_certainty=DP,
                      population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=asrc, population_certainty=DP,
                      note_en=f'Area: about {a:g} thousand km² ({aen}; no Cliopatria layer). Population: about {p:g} million ({pen}; rough estimate).',
                      note_zh=f'面积：约{a:g}千平方公里（{azh}；Cliopatria无图层）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=asrc)
NF = ('no figure', '无数字')
MEAS = {
    ZUL: [(25.9, 1825, '"Zululand" 1820 to 1839; enwiki gives about 210,000 km² of conquest and raiding by 1822', '“Zululand”1820—1839年；英文维基称1822年征服与袭掠所及约21万平方公里', 0.15, 1825, *NF, True),
          (25.9, 1835, '"Zululand" 1820 to 1839', '“Zululand”1820—1839年', 0.2, 1835, *NF, True),
          (25.6, 1848, '"Zululand" 1840 to 1855', '“Zululand”1840—1855年', 0.25, 1848, *NF, True),
          (25.1, 1865, '"Zululand" 1856 to 1884', '“Zululand”1856—1884年', 0.28, 1865, *NF, True),
          (25.1, 1876, '"Zululand" 1856 to 1884', '“Zululand”1856—1884年', 0.3, 1876, 'Zululand about 230,000 in 1896 (WorldStatesmen)', '1896年祖鲁兰约23万（WorldStatesmen）', True)],
    NDB: [(80, 1830, 'the highveld between the Vaal and the Limpopo held from the military towns', '自诸军镇控制之瓦尔河与林波波河间高原', 0.05, 1830, *NF),
          (30, 1838, 'the two migrating parties and their camps', '两路迁徙人马及其营地', 0.04, 1838, *NF),
          (120, 1855, 'Matabeleland with the tributary Kalanga and Shona chiefdoms', '马塔贝莱兰连同纳贡之卡兰加与绍纳酋邦', 0.1, 1855, *NF),
          (120, 1869, 'Matabeleland at Mzilikazi\'s death', '姆齐利卡齐卒时之马塔贝莱兰', 0.1, 1869, *NF),
          (130, 1880, 'Matabeleland with the raided Shona country to the east', '马塔贝莱兰连同东部被袭掠之绍纳地区', 0.15, 1880, *NF),
          (130, 1891, 'Matabeleland after the Pioneer Column took Mashonaland', '先遣纵队占取马绍纳兰后之马塔贝莱兰', 0.15, 1891, *NF)],
    SWZ: [(10, 1780, 'the Phongolo and Lubombo country', '蓬戈拉河与卢邦博山一带', 0.03, 1780, *NF),
          (15, 1830, 'southern and central Swaziland', '斯威士兰南部与中部', 0.05, 1830, *NF),
          (25, 1855, 'to Barberton and Carolina with the northern outposts (enwiki: larger than the present state)', '至巴伯顿与卡罗来纳连同北方戍所（英文维基：大于今国）', 0.07, 1855, *NF),
          (17.2, 1885, '"Swaziland" 1885 to 1894', '“Swaziland”1885—1894年', 0.07, 1885, *NF, True),
          (17.2, 1892, '"Swaziland" 1885 to 1894', '“Swaziland”1885—1894年', 0.08, 1892, 'about 85,000 Swazi at the census of 1904', '1904年人口普查斯威士人约8.5万', True)],
    XHO: [(30, 1755, 'from the Mbashe to the Fish River', '自姆巴舍河至菲什河', 0.08, 1755, *NF),
          (30, 1790, 'the great house east of the Kei with the right-hand house to the west', '凯河以东之大宅连同河西之右手宅', 0.1, 1790, *NF),
          (25, 1820, 'the Kei country after the loss of the Zuurveld (1812)', '失去祖尔费尔德（1812年）后之凯河地区', 0.12, 1820, *NF),
          (12, 1850, 'Gcalekaland between the Kei and the Mbashe', '凯河与姆巴舍河间之加莱卡兰', 0.1, 1850, *NF),
          (5, 1870, 'the coastal part of Gcalekaland allowed back', '获准返回之加莱卡兰沿海部分', 0.06, 1870, *NF)],
    THB: [(12, 1820, 'Thembuland between the Mthatha and the upper Kei', '姆塔塔河与凯河上游间之滕布兰', 0.04, 1820, *NF),
          (12, 1840, 'Thembuland under the regents', '摄政时之滕布兰', 0.05, 1840, *NF),
          (10, 1865, 'Thembuland after the Emigrant Thembu left', '移居滕布人离去后之滕布兰', 0.06, 1865, '60,000 at the annexation (enwiki)', '兼并时6万（英文维基）')],
    MPD: [(15, 1830, 'Pondoland with the tributary Bhaca and Xesibe', '蓬多兰连同纳贡之巴卡与谢西贝人', 0.1, 1830, *NF),
          (15, 1855, 'Pondoland between the Mthatha and the Mtamvuna', '姆塔塔河与姆坦武纳河间之蓬多兰', 0.15, 1855, *NF),
          (12, 1880, 'Pondoland without Xesibeland and Port St Johns', '失谢西贝兰与圣约翰斯港后之蓬多兰', 0.2, 1880, *NF)],
    TMB: [(6, 1740, 'the south shore of Delagoa Bay', '德拉瓜湾南岸', 0.02, 1740, *NF),
          (8, 1780, 'from the Maputo River to the sea', '自马普托河至海', 0.03, 1780, *NF),
          (10, 1825, 'from Delagoa Bay to Lake St Lucia (enwiki)', '自德拉瓜湾至圣卢西亚湖（英文维基）', 0.04, 1825, *NF),
          (8, 1880, 'Maputaland north and south of the boundary of 1875', '1875年界线南北之马普塔兰', 0.04, 1880, '38,000 in Amatongaland in 1887 (enwiki)', '1887年阿马通加兰3.8万（英文维基）')]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = OLD + NEWP
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[5] <= e, (sid, s, e, v[1], v[5])
        MS(sid, *v[:8], asrc=SRC[pid_], gis=(len(v) > 8 and v[8]))
        OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries; two earlier events linked
ST_, EN_, PH_ = 'start', 'end', 'phase'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
CAx = dict(start_precision=CA, end_precision=YR)
ev('Ndwandwe–Zulu War', '恩德万德韦—祖鲁战争', 'evt.war', 1817, 1820, [(ZUL, 'party', ST_)],
   'After Zwide\'s Ndwandwe killed Dingiswayo and broke the Mthethwa (1817), Shaka gathered the alliance, held Gqokli Hill (1818), drew the second Ndwandwe invasion into his country (1819) and destroyed it at the Mhlatuze (1820); the Ndwandwe nation fragmented, its generals leading sections north.',
   '兹威德之恩德万德韦人杀丁吉斯瓦约、击溃姆特特瓦（1817年）后，恰卡聚合联盟，守住格科克利山（1818年），诱恩德万德韦第二次入侵深入其境（1819年），于姆拉图泽河歼之（1820年）；恩德万德韦民族瓦解，其将领率部北去。',
   X2(SRC[ZUL], MNW), wikidata='Q9294875', **CAx)
ev('Zulu invasions of Mpondoland', '祖鲁入侵蓬多兰', 'evt.invasion', 1824, 1828, [(ZUL, 'party', ''), (MPD, 'party', '')],
   'Shaka\'s regiments invaded Mpondoland in 1824 (the "watermelon war", repulsed by Ndamase) and again in 1828 with the Port Natal traders\' muskets, taking cattle but failing to break Faku\'s kingdom.',
   '恰卡之团营于1824年入侵蓬多兰（“西瓜之战”，为恩达马塞击退），1828年再携纳塔尔港商人之火枪来犯，掠牛而未能摧破法库之王国。', X2(SRC[ZUL], PDSRC))
ev('Assassination of Shaka', '恰卡遇刺', 'evt.assassination', 1828, 1828, [(ZUL, 'affected', PH_)],
   'Shaka was stabbed to death at kwaDukuza on 24 September 1828 by his half-brothers Dingane and Mhlangana and his servant Mbopa; Dingane then killed Mhlangana and the royal kin and took the kingship.',
   '1828年9月24日，恰卡于夸杜库扎为其异母弟丁干、姆兰加纳与侍从姆博帕刺杀；丁干旋杀姆兰加纳与王族亲属而得王位。', SRC[ZUL], certainty=CT)
ev('Battle of Blood River', '血河之战', 'evt.battle', 1838, 1838, [(ZUL, 'party', '')],
   'On 16 December 1838 Andries Pretorius\'s laager of about 470 Voortrekkers beat off Dingane\'s army on the Ncome, avenging the killing of Retief\'s party; Dingane burnt uMgungundlovu and moved north.',
   '1838年12月16日，安德烈斯·比勒陀利乌斯约470名开拓者之车阵于恩科梅河击退丁干之军，为雷蒂夫一行之被杀复仇；丁干焚乌姆贡贡德洛武北去。', SRC[ZUL], wikidata='Q1392699', certainty=CT)
ev('Mpande\'s revolt against Dingane', '姆潘德反丁干之叛', 'evt.civil_war', 1839, 1840, [(ZUL, 'affected', PH_), (NTL, 'party', '')],
   'Mpande crossed into Natalia with thousands of followers (September 1839); with the Boers\' support his army under Nongalaza beat Dingane at Maqongqo (January 1840), Dingane was killed in the Hlatikhulu forest and the Boers proclaimed Mpande king, taking land in return.',
   '姆潘德率数千人越入纳塔利亚（1839年9月）；在布尔人支持下，其军由农加拉扎统领于马孔戈击败丁干（1840年1月），丁干于赫拉蒂库卢林中被杀，布尔人拥立姆潘德为王并以此取地。', SRC[ZUL], certainty=CT)
ev('Zulu invasion of Swaziland (1852)', '祖鲁入侵斯威士兰（1852年）', 'evt.invasion', 1852, 1852, [(ZUL, 'party', ''), (SWZ, 'affected', '')],
   'Mpande\'s regiments invaded Swaziland and took cattle (1852) but withdrew under British pressure; Mswati held his kingdom.',
   '姆潘德之团营入侵斯威士兰并掠牛（1852年），于英国压力下撤退；姆斯瓦蒂保全其国。', X2(SRC[ZUL], SZSRC))
ev('Battle of Ndondakusuka', '恩东达库苏卡之战', 'evt.succession', 1856, 1856, [(ZUL, 'affected', PH_)],
   'On 2 December 1856 Cetshwayo\'s uSuthu destroyed his brother Mbuyazi\'s iziGqoza by the lower Thukela; Mbuyazi and five other sons of Mpande were killed, and Cetshwayo became the effective ruler of the kingdom.',
   '1856年12月2日，塞奇瓦约之乌苏图派于图盖拉河下游歼灭其弟姆布亚齐之伊齐格科扎派；姆布亚齐与姆潘德另五子被杀，塞奇瓦约成为王国之实际统治者。', SRC[ZUL], wikidata='Q9173320', certainty=CT)
ev('Anglo-Zulu War', '英祖战争', 'evt.war', 1879, 1879, [(ZUL, 'party', EN_), (GBR, 'party', '')],
   'Frere\'s ultimatum (11 December 1878) demanded the disbanding of the Zulu army; the British invaded in January 1879, lost at Isandlwana (22 January), won at Ulundi (4 July) and captured Cetshwayo (28 August), and Wolseley divided the kingdom among thirteen chiefs.',
   '弗里尔之最后通牒（1878年12月11日）要求解散祖鲁军队；英军于1879年1月入侵，败于伊散德尔瓦纳（1月22日），胜于乌伦迪（7月4日），俘塞奇瓦约（8月28日），沃尔斯利将王国分予十三名酋长。', SRC[ZUL], wikidata='Q228911', certainty=CT)
ev('Voortrekker–Ndebele War', '开拓者—恩德贝莱战争', 'evt.war', 1836, 1837, [(NDB, 'affected', PH_)],
   'After Ndebele regiments attacked trekker parties on the Vaal and were beaten off at Vegkop (16 October 1836), the Voortrekkers with Griqua and Rolong allies sacked Mosega (January 1837) and defeated Mzilikazi in a nine-day campaign on the Marico (November 1837), driving the Ndebele north across the Limpopo.',
   '恩德贝莱团营袭击瓦尔河畔之迁徙队伍并于韦格科普被击退（1836年10月16日）后，开拓者偕格里夸与罗隆盟军攻掠莫塞加（1837年1月），并于马里科河九日之战击败姆齐利卡齐（1837年11月），迫恩德贝莱人北越林波波河。',
   X2(SRC[NDB], SAH), **CAx)
ev('Ndebele succession war', '恩德贝莱继承之战', 'evt.succession', 1870, 1870, [(NDB, 'affected', PH_)],
   'Several regiments led by Mbiko Masuku of the Zwangendaba town rejected Lobengula and held out for Nkulumane; Lobengula crushed them (June 1870) and was installed; Mangwane\'s invasion with a pretender backed from Natal was repelled in 1872.',
   '兹万根达巴镇之姆比科·马苏库率数团营拒立洛本古拉，坚持拥立恩库卢马内；洛本古拉击溃之（1870年6月）并即位；1872年曼格瓦内携纳塔尔所支持之冒称者入侵，被击退。', SRC[NDB])
ev('Rudd Concession', '拉德特许', 'evt.treaty', 1888, 1888, [(NDB, 'party', PH_)],
   'After the Moffat treaty (February 1888) bound him to cede no land without British consent, Lobengula granted Rudd, Maguire and Thompson the mineral rights of his kingdom (30 October 1888) for rifles and a monthly payment; he protested to the Queen when he learnt its terms (1889), and the Company used it for its charter.',
   '莫法特条约（1888年2月）约束其未经英国同意不得割地后，洛本古拉以步枪与月金为代价，将其王国之矿权授予拉德、马圭尔与汤普森（1888年10月30日）；获知其条款后向女王抗议（1889年），公司则以之取得特许状。', SRC[NDB], wikidata='Q7376831', certainty=CT)
ev('First Matabele War', '第一次马塔贝莱战争', 'evt.war', 1893, 1894, [(NDB, 'party', EN_), (GBR, 'party', '')],
   'After the Victoria incident the British South Africa Company\'s columns invaded Matabeleland (October 1893), beat the regiments on the Shangani and at Bembesi with Maxim guns and took Bulawayo; Lobengula fled north, the Shangani Patrol was destroyed, and after his death (January 1894) the izinduna submitted.',
   '维多利亚堡事件后，英国南非公司之纵队入侵马塔贝莱兰（1893年10月），以马克沁机枪于尚加尼河与本贝西击败诸团营，攻取布拉瓦约；洛本古拉北逃，尚加尼巡逻队覆没，其卒（1894年1月）后诸伊津杜纳归降。', SRC[NDB], wikidata='Q857982', certainty=CT)
ev('Swaziland Convention (1894)', '斯威士兰公约（1894年）', 'evt.treaty', 1894, 1895, [(SWZ, 'party', EN_), (SAR, 'party', ''), (GBR, 'party', '')],
   'The convention between Britain and the South African Republic (10 December 1894), accepted by the Queen Regent and the Swazi council, made Swaziland a protected dependency of the Republic while recognising the king and Swazi law; the Republic\'s special commissioner took over the administration on 21 February 1895.',
   '英国与南非共和国之公约（1894年12月10日）经摄政太后与斯威士议会接受，使斯威士兰成为共和国之受保护属地，同时承认国王与斯威士法律；共和国特别专员于1895年2月21日接管行政。', X2(SZSRC, WSZ), certainty=CT)
ev('Sixth Xhosa War', '第六次科萨战争', 'evt.war', 1834, 1836, [(XHO, 'party', PH_), (GBR, 'party', '')],
   'The Rharhabe chiefs invaded the colony (December 1834); D\'Urban and Smith drove them back, invaded Gcalekaland, held Hintsa as a hostage and killed him when he tried to escape (12 May 1835), and annexed the land to the Kei as Queen Adelaide Province, given up in December 1836.',
   '拉哈贝诸酋长侵入殖民地（1834年12月）；德班与史密斯击退之，入侵加莱卡兰，扣欣察为人质并于其试图逃脱时杀之（1835年5月12日），将直至凯河之地并为阿德莱德王后省，1836年12月放弃。', X2(XHSRC, W), **CAx)
ev('Xhosa cattle-killing', '科萨杀牛运动', 'evt.famine', 1856, 1858, [(XHO, 'affected', EN_)],
   'Following the prophecies of Nongqawuse (from April 1856), which Sarili accepted, the Xhosa killed some 400,000 cattle and destroyed their crops; tens of thousands starved, and Grey dispersed the survivors as labourers in the colony.',
   '依农卡乌塞之预言（1856年4月起），萨里利亦接受之，科萨人宰杀约40万头牛并毁其庄稼；数万人饿死，格雷将幸存者分散至殖民地为劳工。', XHSRC, **CAx)
ev('Expulsion of Sarili across the Mbashe', '萨里利被逐过姆巴舍河', 'evt.invasion', 1858, 1858, [(XHO, 'affected', EN_), (GBR, 'party', '')],
   'In February 1858 the Cape\'s Frontier Armed and Mounted Police under Walter Currie drove Sarili and the starving Gcaleka across the Mbashe; Gcalekaland was held as a buffer until Sarili was allowed back to its coastal part (1865).',
   '1858年2月，沃尔特·柯里统领之开普边境武装骑警将萨里利与饥饿之加莱卡人逐过姆巴舍河；加莱卡兰被据为缓冲区，至萨里利获准返回其沿海部分（1865年）。', XHSRC)
ev('Return of Sarili to Gcalekaland', '萨里利返回加莱卡兰', 'evt.restoration', 1865, 1865, [(XHO, 'party', ST_), (GBR, 'party', '')],
   'The Cape allowed Sarili back to the coastal part of Gcalekaland (1865), while the inland part was given to the Mfengu (Fingoland) and the Thembu.',
   '开普准萨里利返回加莱卡兰沿海部分（1865年），内陆部分则给予姆芬古人（芬戈兰）与滕布人。', XHSRC)
ev('Ninth Xhosa War', '第九次科萨战争', 'evt.war', 1877, 1878, [(XHO, 'party', EN_), (GBR, 'party', '')],
   'A fight between Mfengu and Gcaleka at Ngcayechibi\'s feast (August 1877) turned into war; Frere sent colonial and imperial troops into Gcalekaland, the Ngqika under Sandile joined, and the Gcaleka were defeated (1878); Sarili fled across the Mbashe and Sandile was killed.',
   '姆芬古人与加莱卡人于恩盖耶奇比之宴会上斗殴（1877年8月），演为战争；弗里尔遣殖民地与帝国军队入加莱卡兰，桑迪莱之恩吉卡人参战，加莱卡人战败（1878年）；萨里利逃过姆巴舍河，桑迪莱被杀。', X2(XHSRC, PRS), certainty=CT)
ev('Battle of Mbolompo', '姆博隆波之战', 'evt.battle', 1828, 1828, [(THB, 'party', ''), (MPD, 'party', ''), (GBR, 'party', '')],
   'At Mbolompo near the Mthatha (August 1828) a colonial force with Thembu, Xhosa and Mpondo allies routed Matiwane\'s Ngwane, mistaken for a Zulu invasion; the survivors were scattered or taken as vassals.',
   '于姆塔塔河附近之姆博隆波（1828年8月），殖民地军队偕滕布、科萨与姆蓬多盟军击溃马蒂瓦内之恩瓜内人（误以为祖鲁入侵）；幸存者或散或被收为附庸。', X2(THSRC, PDSRC))
ev('Gcaleka–Thembu wars (1872–1875)', '加莱卡—滕布战争（1872—1875年）', 'evt.war', 1872, 1875, [(XHO, 'party', ''), (THB, 'party', EN_)],
   'Sarili, angered by Ngangelizwe\'s ill-treatment of his daughter Novili, invaded Thembuland (1872, 1875); the beaten Thembu king turned to the Cape for protection.',
   '萨里利因恩甘格利兹韦虐待其女诺维利而怒，入侵滕布兰（1872年、1875年）；战败之滕布国王转求开普保护。', X2(XHSRC, THSRC))
ev('Thembu submission to the Cape Colony', '滕布归附开普殖民地', 'evt.annexation', 1875, 1876, [(THB, 'affected', EN_), (GBR, 'party', '')],
   'Ngangelizwe and his councillors accepted colonial control and a resident (1875) on terms that kept the chiefs and Thembu land; the Tembuland Annexation Act (1876) created four magistracies, and the annexation was completed in 1885.',
   '恩甘格利兹韦及其议事者以保留酋长与滕布土地为条件接受殖民控制与驻扎官（1875年）；1876年《滕布兰兼并法》设四个治安区，兼并于1885年完成。', X2(THSRC, PRS))
ev('Treaty between the Cape and Faku (1844)', '开普与法库之约（1844年）', 'evt.treaty', 1844, 1844, [(MPD, 'party', PH_), (GBR, 'party', '')],
   'Governor Maitland\'s treaty recognised Faku as ruler of the country between the Mzimvubu and the Mtamvuna and as an ally of the Cape; Faku used it to keep Natal\'s settlers out and refused to send his army into the colony\'s wars.',
   '总督梅特兰之约承认法库为姆津武布河与姆坦武纳河间之统治者及开普之盟友；法库借此阻纳塔尔移民入境，并拒派兵参与殖民地之战。', PDSRC)
ev('Division of Pondoland (1867)', '蓬多兰之分立（1867年）', 'evt.partition', 1867, 1867, [(MPD, 'affected', PH_)],
   'On Faku\'s death (29 October 1867) the great house of Mqikela kept Eastern Pondoland and the right-hand house of Ndamase ruled Western Pondoland, where it had been effectively independent in Faku\'s old age.',
   '法库卒（1867年10月29日）后，姆奇凯拉之大宅保有东蓬多兰，恩达马塞之右手宅统治西蓬多兰，其于法库晚年已实际自立。', PDSRC, certainty=CT)
ev('Annexation of Pondoland', '蓬多兰被兼并', 'evt.annexation', 1894, 1894, [(MPD, 'affected', EN_), (GBR, 'party', '')],
   'Pressed by Rhodes\'s government, Sigcau of Eastern Pondoland and Nqwiliso of Western Pondoland accepted annexation to the Cape Colony (March 1894), the last independent territory between the Cape and Natal.',
   '在罗兹政府施压下，东蓬多兰之西格考与西蓬多兰之恩奎利索接受并入开普殖民地（1894年3月），为开普与纳塔尔间最后之独立地区。', X2(PDSRC, WSB), certainty=CT)
ev('Austrian treaties at Delagoa Bay (1777)', '德拉瓜湾奥地利条约（1777年）', 'evt.treaty', 1777, 1777, [(TMB, 'party', '')],
   'William Bolts, for the Austrian Imperial Asiatic Company, set up a factory at Delagoa Bay (1777–1781) and made separate treaties with the rulers of the shore, Mabudu among them, until the Portuguese expelled it.',
   '威廉·博尔茨代表奥地利帝国亚洲公司于德拉瓜湾设商站（1777—1781年），与沿岸诸统治者（其中有马布杜）分别订约，至葡萄牙人逐之。', TBSRC)
ev('Delagoa Bay arbitration (1875)', '德拉瓜湾仲裁（1875年）', 'evt.treaty', 1875, 1875, [(TMB, 'affected', ''), (POR, 'party', ''), (GBR, 'party', '')],
   'President MacMahon of France awarded the south shore of Delagoa Bay to Portugal against the British claim (24 July 1875), drawing the boundary through the Tembe kingdom along 26°30′ S.',
   '法国总统麦克马洪就德拉瓜湾南岸作出有利于葡萄牙、不利于英国主张之裁决（1875年7月24日），沿南纬26°30′穿过滕贝王国划界。', TBSRC)
ev('Treaty of Zambili with Britain (1887)', '赞比利与英国之约（1887年）', 'evt.treaty', 1887, 1887, [(TMB, 'party', ''), (GBR, 'party', '')],
   'Queen Regent Zambili agreed with Britain (1887) to make no treaty and cede no land without British consent, asserting British suzerainty over Amatongaland against the Boers\' search for a port.',
   '摄政太后赞比利与英国约定（1887年）未经英国同意不订约、不割地，以英国对阿马通加兰之宗主权阻布尔人寻求出海口。', TBSRC)
ev('British protectorate over Amatongaland', '英国保护阿马通加兰', 'evt.annexation', 1895, 1895, [(TMB, 'affected', EN_), (GBR, 'party', '')],
   'Britain placed Amatongaland under its protection on 11 June 1895; an Order in Council (1896) gave the Special Commissioner, the Governor of Zululand, power to legislate, and the country was annexed to Zululand and Natal in 1897.',
   '英国于1895年6月11日置阿马通加兰于其保护之下；1896年枢密院令授予特别专员（祖鲁兰总督）立法之权，该地于1897年并入祖鲁兰与纳塔尔。', X2(TBSRC, WSB), certainty=CT)
ev('Death of Mzilikazi', '姆齐利卡齐之死', 'evt.succession', 1868, 1868, [(NDB, 'affected', PH_)],
   'Mzilikazi died at eNqameni near Gwanda in September 1868; the izinduna made Mncumbathe regent and sent to Natal to find Nkulumane before offering the kingship to Lobengula.',
   '姆齐利卡齐于1868年9月卒于关达附近之恩卡梅尼；诸伊津杜纳立姆尊巴塔为摄政，并遣人赴纳塔尔寻找恩库卢马内，后乃奉洛本古拉为王。', SRC[NDB], certainty=CT)
ev('Death of Mswati II', '姆斯瓦蒂二世之死', 'evt.succession', 1865, 1865, [(SWZ, 'affected', PH_)],
   'Mswati II died at Hhohho in August 1865 (1868 in some accounts); his mother Tsandzile ruled as regent for the boy Ludvonga II, who died in 1874 before installation, and the council then chose Mbandzeni (1875).',
   '姆斯瓦蒂二世于1865年8月卒于霍霍（一说1868年）；其母灿齐莱为幼主卢德翁加二世摄政，卢德翁加于1874年未即位而卒，议会遂选立姆班泽尼（1875年）。', SZSRC, certainty=PB)
ev('Death of Mbandzeni and the provisional government', '姆班泽尼之死与临时政府', 'evt.succession', 1889, 1889, [(SWZ, 'affected', PH_)],
   'Mbandzeni died on 7 October 1889; the Queen Regent Tibati and the council appointed a provisional government of Swazi, South African Republic and British members (December 1889) to deal with the concessions and the white residents.',
   '姆班泽尼于1889年10月7日卒；摄政太后蒂巴蒂与议会任命由斯威士、南非共和国与英国成员组成之临时政府（1889年12月），以处理诸特许与白人居民。', X2(SZSRC, WSZ), certainty=CT)
ev('Death of Ngubengcuka', '恩古本库卡之死', 'evt.succession', 1830, 1830, [(THB, 'affected', PH_)],
   'Ngubengcuka died on 10 August 1830; his heir Mthikrakra being a child, Fadana ruled as regent until 1840.',
   '恩古本库卡于1830年8月10日卒；其继承人姆蒂克拉克拉年幼，由法达纳摄政至1840年。', THSRC, certainty=CT)
ev('Death of Mthikrakra', '姆蒂克拉克拉之死', 'evt.succession', 1849, 1849, [(THB, 'affected', PH_)],
   'Mthikrakra died in 1849, leaving the child Ngangelizwe; his brother Joyi ruled as regent until 1863.',
   '姆蒂克拉克拉于1849年卒，遗幼子恩甘格利兹韦；其弟乔伊摄政至1863年。', THSRC)
d.link_event('E07192', ZUL, 'party', note_en='Shaka\'s army against Soshangane (1828)', note_zh='恰卡之军攻索尚加内（1828年）', source=SRC[ZUL])

# ------------------------------------------------------------------ 8. records (exclusions.csv): X1461 re-read; C023 (Rharhabe), C024, C028; the Zulu settlements
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh, region='reg.south_africa'):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=region, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S339)', reason_zh=rzh + '（S339）'))
d.set_exclusion('X1461', source=X2(W, 'enwiki_zambezi_g15b7', TBW, HDG), outcome='i4', related_polity_id=TMB, start=1550, end=1895, start_precision=CA,
    name_en='Tsonga kingdoms of Delagoa Bay other than the Tembe (the western Tembe branch, Matola, Mpfumo, Nondwane, Magaia, Mabota, Nyaka; c. 1550–1895)',
    name_zh='滕贝以外之德拉瓜湾聪加诸王国（滕贝西支、马托拉、姆普富莫、农德瓦内、马盖亚、马博塔、尼亚卡；约1550—1895年）',
    reason_en='Decided in G16 B4 (S329 D7 a deferred it here; S335 C015; S339 D9 a). The Tembe kingdom passes I4 (the Dutch records of the 1720s name '
              'two successive rulers) and is added (P02385, c. 1720–1895). The other Tsonga kingdoms of the bay, "about twenty" c. 1800 and under the F1 '
              'threshold, were tested singly: the western Tembe branch after the division of the 1750s, Matola, Mpfumo, Nondwane, Magaia, Mabota and the '
              'Nyaka of Inhaca appear in Portuguese, Dutch and English records as names of lands and chiefs, but the sources read give no two successive '
              'rulers of any of them in a record of their time (I4); the Portuguese subdued them in the campaigns of 1895 (S339)',
    reason_zh='于G16 B4判定（S329 D7 a暂缓至此；S335 C015；S339 D9 a）。滕贝王国符合I4（18世纪20年代荷兰记载有两位相继之统治者），已增补（P02385，约1720—1895年）。湾区其他聪加王国约1800年'
              '“约二十个”，未达F1阈值，逐一检验：18世纪50年代分裂后之滕贝西支、马托拉、姆普富莫、农德瓦内、马盖亚、马博塔与伊尼亚卡之尼亚卡人，见于葡萄牙、荷兰与英国记载之地名与酋长名，然所读资料中均无两位'
              '相继之统治者见于其当时记载（I4）；葡萄牙人于1895年诸役中征服之（S339）')
X('Mthethwa paramountcy (c. 1780–1818)', '姆特特瓦最高酋长国（约1780—1818年）', 1780, 1818, CA, YR, 'i4', ZUL, X2(W, MNW, WSB, ZUW),
  'Tested (S335 C028; S339 D8 a). Jobe and Dingiswayo made the Mthethwa the senior power of "roughly 30 Nguni chiefdoms" south of Delagoa Bay, '
  'trading ivory with the Portuguese; Dingiswayo was killed by Zwide (1817 or 1818) and the alliance passed to Shaka. WorldStatesmen\'s dates '
  '(Xaba to 1753 … Dingiswayo 1807–1818, Somveli to 1824) are generation estimates from tradition, and no ruler is named in a record of his time: '
  'the first written accounts (Fynn, Isaacs) begin with the Port Natal traders in 1824, after the paramountcy had ended (I4). Under D8 b nothing '
  'changes for the Mthethwa',
  '已检验（S335 C028；S339 D8 a）。约贝与丁吉斯瓦约使姆特特瓦成为德拉瓜湾以南“约30个恩古尼酋邦”之首，与葡萄牙人交易象牙；丁吉斯瓦约为兹威德所杀（1817或1818年），联盟归于恰卡。WorldStatesmen之年代'
  '（夏巴至1753年……丁吉斯瓦约1807—1818年，索姆韦利至1824年）系据传说之世代推算，且无统治者见于其当时记载：最早之文字记述（芬恩、艾萨克斯）始于1824年纳塔尔港商人，时最高酋长国已终（I4）。依D8 b姆特特瓦不变')
X('Ndwandwe kingdom (c. 1780–1826)', '恩德万德韦王国（约1780—1826年）', 1780, 1826, CA, YR, 'i4', ZUL, X2(W, MNW, WSB, HDG),
  'Tested (S335 C028; S339 D8 a). Under Yaka and Zwide (c. 1805–1820) the Ndwandwe north of the Black Mfolozi subjugated the Khumalo and their '
  'neighbours, broke the Mthethwa and held the Mabudu under their control (Hedges), but were destroyed by Shaka on the Mhlatuze (1820); Zwide '
  'died on the Nkomati (1825 by one account) and Sikhunyana was beaten by Shaka and the Port Natal traders (1826). Only Sikhunyana is in a record '
  'of his time (the traders\' accounts of 1826), and the Ndwandwe held conquered chiefdoms for well under 25 years (F3): I4, and F3 under R1 a. '
  'Under D8 b they would be added for c. 1805–1826',
  '已检验（S335 C028；S339 D8 a）。在亚卡与兹威德治下（约1805—1820年），黑姆福洛济河以北之恩德万德韦人征服库马洛及其邻族，击溃姆特特瓦，并控制马布杜（赫奇斯），然于姆拉图泽河为恰卡所灭（1820年）；'
  '兹威德卒于恩科马蒂河（一说1825年），西昆亚纳为恰卡与纳塔尔港商人所败（1826年）。仅西昆亚纳见于其当时记载（1826年商人之记述），且恩德万德韦以被征服酋邦为附庸远不足25年（F3）：依R1 a不符I4与F3。'
  '依D8 b则增补为约1805—1826年')
X('Rharhabe (right-hand) house of the Xhosa (c. 1775–1847)', '科萨之拉哈贝（右手）宅（约1775—1847年）', 1775, 1847, CA, YR, 'i1', XHO, X2(W, XHW, WSB, PRS),
  'Recorded with the Xhosa Kingdom (S335 C023; S339 D6 a, S284 R3 a). Rharhabe, Phalo\'s eldest son of the right-hand house, crossed the Kei with '
  'his father\'s blessing (c. 1775), and his successors (the regent Ndlambe, Ngqika, the regent Maqoma, Sandile) ruled the western Xhosa '
  'chiefdoms, fought the colony in the frontier wars and fought each other (Amalinde, 1818); the right-hand heir "still recognizes the IKumkani '
  'as senior", and WorldStatesmen calls the Gcaleka "the senior line, to some extent deferred to by all the others". A division within the '
  'reigning house of Tshawe whose great house claimed both: part of the Xhosa Kingdom (P02382) until British Kaffraria (1847). Under D6 b the '
  'Rharhabe would be tested as a kingdom (c. 1775–1847: +1 polity, +3 phases, +5 rows)',
  '与科萨王国同录（S335 C023；S339 D6 a，S284 R3 a）。帕洛右手宅之长子拉哈贝经其父允许渡凯河（约1775年），其继任者（摄政恩德兰贝、恩吉卡、摄政马科马、桑迪莱）统治西部科萨诸酋邦，于边境诸战与殖民地交战，'
  '亦互相攻伐（阿马林德，1818年）；右手宅继承人“仍承认伊昆卡尼为长”，WorldStatesmen称加莱卡为“长支，其他诸支皆在某种程度上尊之”。属大宅主张兼领两者之查韦统治王室之分支：至英属卡弗拉里亚（1847年）为'
  '科萨王国（P02382）之一部。依D6 b则拉哈贝作为王国检验（约1775—1847年：+1政体，+3阶段，+5行）')
X('Western Pondoland (the Nyandeni right-hand house, 1867–1894)', '西蓬多兰（尼扬代尼右手宅，1867—1894年）', 1867, 1894, YR, YR, 'i1', MPD, X2(W, PDW, WSB),
  'Recorded with the Mpondo Kingdom (S335 C032; S339 D6 a, S284 R3 a). Ndamase, Faku\'s right-hand son, was effectively independent west of the '
  'Mzimvubu in Faku\'s old age and ruled Western Pondoland after his death (1867); Nqwiliso (1876–1899) treated with the Cape and ceded Port St '
  'Johns (1878). The Qawukeni great house of Mqikela and Sigcau kept the paramountcy and claimed both: a division within the reigning house, part '
  'of the Mpondo Kingdom (P02384) until the annexation of 1894. Under D6 b Western Pondoland would be tested as a kingdom (1867–1894: +1 polity, '
  '+1 phase, +2 rows)',
  '与姆蓬多王国同录（S335 C032；S339 D6 a，S284 R3 a）。法库右手宅之子恩达马塞于法库晚年在姆津武布河以西实际自立，法库卒（1867年）后统治西蓬多兰；恩奎利索（1876—1899年）与开普交涉并割让圣约翰斯港'
  '（1878年）。姆奇凯拉与西格考之卡武凯尼大宅保有最高首领之位并主张兼领两者：属统治王室之分支，至1894年兼并为姆蓬多王国（P02384）之一部。依D6 b则西蓬多兰作为王国检验（1867—1894年：+1政体，+1阶段，+2行）')
X('Other Nguni and Xhosa chiefdoms (the Qwabe, Hlubi, Bhaca, Mpondomise, Xesibe, Bomvana and Ngwane of Matiwane; the Ndlambe, Gqunukhwebe, Ntinde, Mbalu, Gwali and other Xhosa chiefdoms; the Emigrant Thembu; c. 1750–1900)',
  '其他恩古尼与科萨酋邦（夸贝、赫卢比、巴卡、姆蓬多米塞、谢西贝、邦瓦纳与马蒂瓦内之恩瓜内；恩德兰贝、古努赫韦贝、恩廷德、姆巴卢、格瓦利及其他科萨酋邦；移居滕布人；约1750—1900年）', 1750, 1900, CA, YR, 'filter', ZUL,
  X2(W, WSB, XHW, PDW, THW),
  'Recorded (S335 C024; S339 D10 a) under R1 a: chiefdoms of one people and country that did not hold other chiefdoms as dependants for about 25 '
  'years (F3), among some 45 ruling lines of WorldStatesmen\'s South African page. The Hlubi under Mpangazitha and the Ngwane under Matiwane fought '
  'their way across the highveld in the 1820s without holding conquered chiefdoms; the Bhaca and Xesibe were Mpondo tributaries; the Xhosa '
  'chiefdoms of the Tshawe junior lines deferred to the Xhosa king (P02382); the Emigrant Thembu broke from the Thembu paramount (1852–1865) and '
  'were recognised by the Cape (1870). Many have dated chiefs in the Cape records. Under D10 b they would be deferred to the Stage 3 close',
  '依R1 a记录（S335 C024；S339 D10 a）：一族一地、未以他酋邦为附庸约25年之酋邦（F3），属WorldStatesmen南非页约45条统治世系之列。姆潘加齐塔之赫卢比与马蒂瓦内之恩瓜内于19世纪20年代转战高原，'
  '未据被征服之酋邦；巴卡与谢西贝为姆蓬多之纳贡者；查韦诸幼支之科萨酋邦尊科萨王（P02382）；移居滕布人脱离滕布最高首领（1852—1865年），为开普所承认（1870年）。其中多有见于开普记载之有年代酋长。'
  '依D10 b则延至第三阶段收尾')
X('Zulu kingship under the British settlements (1879–1887: the thirteen chiefdoms, Cetshwayo\'s restoration of 1883, Dinuzulu with the Boers)',
  '英国安排下之祖鲁王权（1879—1887年：十三酋邦、1883年塞奇瓦约复位、迪努祖鲁与布尔人）', 1879, 1887, YR, YR, 'i5_v1', ZUL, X2(W, ZUW, WSB),
  'Recorded with the Zulu Kingdom (S339 D2 a). After the capture of Cetshwayo, Wolseley divided Zululand among thirteen appointed chiefs under a '
  'British resident (1879); the British restored Cetshwayo (29 January 1883) over central Zululand only, beside a reserve under a resident '
  'commissioner and Zibhebhu\'s chiefdom, on conditions he could not raise regiments; Zibhebhu drove him out (22 July 1883) and he died at Eshowe '
  '(February 1884); Dinuzulu was installed with the help of Boer volunteers (21 May 1884), who took half the country as the New Republic and '
  'claimed a protectorate over the rest, until Britain annexed Zululand (1887). Each ruler was installed by a foreign power on its terms (I5 V1). '
  'Under D2 b the years 1883–1887 would be a second span of the Zulu Kingdom',
  '与祖鲁王国同录（S339 D2 a）。塞奇瓦约被俘后，沃尔斯利将祖鲁兰分予英国驻扎官下十三名委任酋长（1879年）；英国使塞奇瓦约复位（1883年1月29日），仅统治祖鲁兰中部，旁有驻扎专员治下之保留地与齐布赫布'
  '之酋邦，且条件为不得组建团营；齐布赫布逐之（1883年7月22日），其卒于埃绍韦（1884年2月）；迪努祖鲁借布尔志愿者之助即位（1884年5月21日），布尔人取其半地建新共和国并主张保护其余，至英国吞并祖鲁兰（1887年）。'
  '每位统治者皆由外国按其条件扶立（I5 V1）。依D2 b则1883—1887年为祖鲁王国之第二时段')
assert XS == ['X1497', 'X1498', 'X1499', 'X1500', 'X1501', 'X1502'], XS   # the span notes name them

# ------------------------------------------------------------------ 9. administrations (W10): Natal, Zululand, British Kaffraria, Amatongaland
AD = []
AD.append(d.add_administration(name_en='Colony of Natal (1843–1910)', name_zh='纳塔尔殖民地（1843—1910年）', type='colony', start=1843, end=1910,
    start_precision=XA, end_precision=XA, admin_polity_ids=GBR, native_polity_id='', present_day_codes='ZAF', wikidata='Q1301901', certainty=CT, source=X2(W, NTW, WSB),
    note_en='W10 (S339; S335 C011): the British colony proclaimed on 4 May 1843 over the Natalia Republic (P00987), with Port Natal (Durban), where '
            'Farewell\'s traders had settled under Shaka from 1824; annexed to the Cape (1844–1845), a separate colony from 1845 and reconstituted '
            '1856, responsible government from 1893; Zululand and Amatongaland were added in December 1897; a province of the Union of South Africa '
            'from 31 May 1910. Its border with the Zulu Kingdom (P00957) was the Thukela and Buffalo rivers.',
    note_zh='W10（S339；S335 C011）：1843年5月4日于纳塔利亚共和国（P00987）宣布成立之英国殖民地，含纳塔尔港（德班），法韦尔之商人自1824年起于恰卡治下居此；1844—1845年并入开普，1845年起为单独殖民地，'
            '1856年重组，1893年起责任政府；1897年12月并入祖鲁兰与阿马通加兰；1910年5月31日起为南非联邦之一省。其与祖鲁王国（P00957）以图盖拉河与布法罗河为界。'))
AD.append(d.add_administration(name_en='Zululand (1883–1897)', name_zh='祖鲁兰（1883—1897年）', type='colony', start=1883, end=1897,
    start_precision=XA, end_precision=XA, admin_polity_ids=GBR, native_polity_id='', present_day_codes='ZAF', wikidata='', certainty=PB, source=X2(W, ZUW, WSB),
    note_en='W10 (S339): the Zulu Native Reserve under a British resident commissioner (Osborn) from the settlement of January 1883, and from 21 June '
            '1887 the British crown colony of Zululand, declared over the country of the former Zulu Kingdom (P00957, ends 1879) east of the New '
            'Republic, with its capital at Eshowe and the Governor of Natal as Supreme Chief; Dinuzulu exiled to St Helena (1890–1897); Amatongaland '
            'annexed to it and the whole incorporated into Natal (December 1897). The thirteen chiefdoms of 1879–1883 and Cetshwayo\'s and '
            'Dinuzulu\'s kingship are recorded (X1502).',
    note_zh='W10（S339）：自1883年1月之安排起由英国驻扎专员（奥斯本）治理之祖鲁土著保留地，1887年6月21日起为英国王室殖民地祖鲁兰，宣布于新共和国以东之前祖鲁王国（P00957，止于1879年）故地，'
            '都埃绍韦，纳塔尔总督为最高酋长；迪努祖鲁流放圣赫勒拿（1890—1897年）；阿马通加兰并入其中，全境于1897年12月并入纳塔尔。1879—1883年之十三酋邦与塞奇瓦约及迪努祖鲁之王权另录（X1502）。'))
AD.append(d.add_administration(name_en='British Kaffraria (1847–1866)', name_zh='英属卡弗拉里亚（1847—1866年）', type='colony', start=1847, end=1866,
    start_precision=XA, end_precision=XA, admin_polity_ids=GBR, native_polity_id='', present_day_codes='ZAF', wikidata='Q918121', certainty=CT, source=X2(W, XHW, WSB),
    note_en='W10 (S339): the land between the Keiskamma and the Kei, the Rharhabe country of the Xhosa Kingdom (P02382), annexed by Harry Smith after '
            'the War of the Axe (17 December 1847) under a chief commissioner with magistrates beside the chiefs, King William\'s Town its capital; '
            'German settlers from 1857; a separate crown colony from 7 March 1860; incorporated into the Cape Colony on 17 April 1866. Its forerunner, '
            'Queen Adelaide Province (May 1835 - December 1836), was given up within two years.',
    note_zh='W10（S339）：凯斯卡马河与凯河间之地，即科萨王国（P02382）之拉哈贝地区，斧头之战后由哈里·史密斯兼并（1847年12月17日），由首席专员与酋长旁之治安官治理，都威廉王城；1857年起德国移民；'
            '1860年3月7日起为单独之王室殖民地；1866年4月17日并入开普殖民地。其前身阿德莱德王后省（1835年5月—1836年12月）不足两年即放弃。'))
AD.append(d.add_administration(name_en='Amatongaland (1895–1897)', name_zh='阿马通加兰（1895—1897年）', type='protectorate', start=1895, end=1897,
    start_precision=XA, end_precision=XA, admin_polity_ids=GBR, native_polity_id='', present_day_codes='ZAF', wikidata='Q4740621', certainty=CT, source=X2(W, TBW, WSB),
    note_en='W10 (S339): the British protectorate declared on 11 June 1895 over the part of the Tembe Kingdom (P02385, ends 1895) south of the '
            'Portuguese boundary of 1875, administered from 1896 by the Governor of Zululand as Special Commissioner, who could legislate by '
            'proclamation "having regard in civil matters to native law"; annexed to Zululand (27 December 1897) and with it to Natal. The '
            'northern part of the kingdom was in Portuguese Mozambique (A0747).',
    note_zh='W10（S339）：1895年6月11日对滕贝王国（P02385，止于1895年）1875年葡萄牙界线以南部分宣布之英国保护地，1896年起由祖鲁兰总督以特别专员身份治理，可以公告立法，“民事上顾及土著法律”；'
            '1897年12月27日并入祖鲁兰，随之并入纳塔尔。王国北部属葡属莫桑比克（A0747）。'))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-30): the two unmatched rows of S335 (a)
for pid_, name, rel_, q, nen, nzh in [
        (ZUL, 'Zululand', 'same', 'Q729768', 'Snapshots 1820–1839 (25.9 thousand km²), 1840–1855 (25.6), 1856–1884 (25.1), 1885–1894 (24.9) and 1895–1897 (24.9), linked to "Zulu Kingdom"; the data has c. 1817–1879 (date_check: start +3, end +18: the later snapshots are the reserve and the British colony, A0782)',
         '快照1820—1839年（25.9千平方公里）、1840—1855年（25.6）、1856—1884年（25.1）、1885—1894年（24.9）与1895—1897年（24.9），链接“Zulu Kingdom”；本数据为约1817—1879年（date_check：起始+3，终止+18：后期快照为保留地与英国殖民地，A0782）'),
        (SWZ, 'Swaziland', 'same', 'Q1050', 'Snapshots 1885–1894 (17.2 thousand km²) and 1900–1907 (17.0), linked to "Eswatini"; the data has c. 1745–1895 (date_check: start +140, end +12: the second snapshot is the protectorate)',
         '快照1885—1894年（17.2千平方公里）与1900—1907年（17.0），链接“Eswatini”；本数据为约1745—1895年（date_check：起始+140，终止+12：第二快照为保护地时期）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)
assert AD == ['A0781', 'A0782', 'A0783', 'A0784'], AD   # the crosswalk note names A0782

# ------------------------------------------------------------------ 11. flags (§7c): none attested in the sources read (see the flag check)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
CATTLE = g('C', 'Cattle, sorghum and maize; tribute in cattle.', '牛、高粱与玉米；以牛纳贡。')
SPEAR = g('C', 'Iron spears and hide shields; few firearms.', '铁矛与皮盾；火器稀少。')
ANCES = g('C', 'Ancestor cults, diviners and the first-fruits rites.', '祖先崇拜、占卜者与初果仪式。')
HOMES = g('C', 'Homesteads of chiefdoms under a king; commoners and clients.', '国王之下诸酋邦之家园；平民与依附者。')
REGT = g('C', 'Young men bound to royal regiments; captives incorporated.', '青年束于王家团营；俘虏被吸纳。')
RT = {
  ZUL: [CC(g('B', 'Cattle seized in war redistributed by the king.', '战获之牛由国王再分配。'), g('A', 'Shaka\'s regiments broke the Ndwandwe and dominated the region.', '恰卡之团营击溃恩德万德韦人，称霸一方。'),
           g('C', 'Praise poetry and royal ceremonies.', '颂诗与王家仪式。'), g('B', 'Short stabbing spear and the horns tactic.', '短刺矛与牛角阵。'), g('B', 'Centralised kingship over appointed izinduna.', '委任伊津杜纳之上之集权王政。'), REGT),
        CC(g('C', 'Cattle and the ivory trade with Port Natal.', '牛与经纳塔尔港之象牙贸易。'), g('C', 'Beat Mzilikazi; lost at Blood River.', '败姆齐利卡齐；败于血河。'), g('C', 'Missionaries tolerated at uMgungundlovu.', '容许传教士于乌姆贡贡德洛武。'), SPEAR,
           g('D', 'Purges, despotism and civil war.', '清洗、专制与内战。'), REGT),
        CC(CATTLE, g('B', 'Regiments raided Swaziland and the north.', '团营袭掠斯威士兰与北方。'), ANCES, SPEAR, g('C', 'Peaceful reign; purges of rivals.', '统治平和；清除对手。'), HOMES),
        CC(g('C', 'Firearms trade through Dunn.', '经邓恩之火器贸易。'), g('C', 'Civil war; border watch with the Boers.', '内战；与布尔人对峙于边界。'), ANCES, g('C', 'Some muskets acquired.', '获得若干火枪。'),
           g('C', 'Two centres of power, king and heir.', '国王与继承人两个权力中心。'), HOMES),
        CC(CATTLE, g('A', 'Won Isandlwana; lost the war to Britain.', '胜于伊散德尔瓦纳；对英战败。'), ANCES, SPEAR, g('B', 'Revived regiments under Cetshwayo.', '塞奇瓦约复兴团营。'), REGT)],
  NDB: [CC(g('C', 'Cattle raids and tribute from the Tswana.', '掠牛与茨瓦纳之贡。'), g('B', 'Dominated the highveld for a decade.', '称霸高原十年。'), ANCES, SPEAR, g('C', 'Military towns under the king.', '国王之下之军镇。'), REGT),
        CC(g('D', 'Herds lost in war and flight.', '畜群于战争与迁徙中丧失。'), g('D', 'Defeated by the Voortrekkers; divided.', '为开拓者所败；分裂。'), ANCES, SPEAR, g('D', 'Rival king installed in the north.', '北路另立国王。'), REGT),
        CC(g('C', 'Cattle and Shona tribute.', '牛与绍纳之贡。'), g('B', 'Repelled the Boers; raided the Shona.', '击退布尔人；袭掠绍纳人。'), g('C', 'Moffat\'s mission at Inyathi (1859).', '莫法特于伊尼亚蒂之传教团（1859年）。'), SPEAR,
           g('B', 'Regimental towns under izinduna.', '伊津杜纳统领之团营城镇。'), g('D', 'Caste order of Zansi, Enhla and Holi.', '赞西、恩赫拉与霍利之等级秩序。')),
        CC(CATTLE, g('C', 'Revolt of the Zwangendaba regiment.', '兹万根达巴团营之叛。'), ANCES, SPEAR, g('D', 'Regency and contested succession.', '摄政与继承之争。'), g('D', 'Caste order of Zansi, Enhla and Holi.', '赞西、恩赫拉与霍利之等级秩序。')),
        CC(g('C', 'Cattle, tribute and concessions for guns.', '牛、贡赋与以特许换枪。'), g('B', 'Raids from Zambezi to Limpopo.', '自赞比西河至林波波河之袭掠。'), ANCES, g('C', 'Martini-Henry rifles acquired.', '获得马蒂尼—亨利步枪。'),
           g('C', 'King with the izinduna and the council.', '国王与伊津杜纳及议会。'), g('D', 'Caste order and raiding for captives.', '等级秩序与掠俘。')),
        CC(g('C', 'Concessions for rifles and gold.', '以特许换步枪与黄金。'), g('D', 'Crushed by Maxim guns (1893).', '为马克沁机枪所败（1893年）。'), ANCES, g('C', 'Rifles poorly used against machine guns.', '步枪运用不善，难敌机枪。'),
           g('C', 'King resisting the Company by diplomacy.', '国王以外交抵御公司。'), g('D', 'Caste order and raiding for captives.', '等级秩序与掠俘。'))],
  SWZ: [CC(CATTLE, L('wars with the Ndwandwe in tradition.', '传说中与恩德万德韦之战。'), ANCES, SPEAR, L('king and incorporated chiefs in tradition.', '传说中之国王与被吸纳酋长。'), HOMES),
        CC(CATTLE, g('C', 'Survived the Ndwandwe and Zulu by diplomacy.', '以外交周旋于恩德万德韦与祖鲁之间。'), g('C', 'Incwala kingship ceremony.', '因克瓦拉王权仪式。'), SPEAR,
           g('B', 'Incorporated the Emakhandzambili under the king.', '于王下吸纳埃马坎赞比利。'), HOMES),
        CC(g('B', 'Cattle and captives from wide raids.', '远程袭掠所得之牛与俘虏。'), g('B', 'Regiments raided far north; held off the Zulu.', '团营北掠远方；抵御祖鲁。'), g('C', 'Incwala; a Wesleyan mission (1844).', '因克瓦拉；卫斯理宗传教团（1844年）。'), SPEAR,
           g('B', 'Royal villages and princes over the north.', '王村与王子统治北方。'), g('D', 'Raiding for captives.', '掠俘。')),
        CC(g('C', 'Concessions sold to whites.', '向白人出售特许。'), g('C', 'Aided the British against Sekhukhune.', '助英国攻塞库库内。'), ANCES, g('C', 'Some firearms.', '若干火器。'), g('C', 'Regency; concessions eroded authority.', '摄政；特许削弱权威。'), HOMES),
        CC(g('D', 'Concessions covered most of the country.', '特许几乎覆盖全国。'), g('C', 'No war; diplomacy with two powers.', '无战事；周旋于两强之间。'), ANCES, g('C', 'Some firearms.', '若干火器。'),
           g('C', 'Regency with a provisional government.', '摄政与临时政府并立。'), HOMES)],
  XHO: [CC(CATTLE, g('B', 'Expanded west; absorbed Khoikhoi groups.', '西拓；吸纳科伊科伊诸群。'), ANCES, SPEAR, g('C', 'King of the great house over junior chiefs.', '大宅之王统领幼支酋长。'), HOMES),
        CC(CATTLE, g('C', 'First frontier wars with the colony.', '与殖民地之首轮边境战争。'), ANCES, SPEAR, g('C', 'House divided between great and right hand.', '王室分为大宅与右手宅。'), HOMES),
        CC(CATTLE, g('C', 'Frontier wars; Hintsa killed (1835).', '边境战争；欣察被杀（1835年）。'), g('C', 'Missions on the frontier.', '边境之传教站。'), g('C', 'Some muskets.', '若干火枪。'), g('C', 'Regency, then Hintsa.', '摄政，继而欣察。'), HOMES),
        CC(g('D', 'Cattle-killing brought mass starvation.', '杀牛运动致大饥荒。'), g('C', 'Indirect aid in the frontier wars.', '间接援助边境战争。'), g('C', 'Millenarian prophecy movement.', '千禧年预言运动。'), g('C', 'Some muskets.', '若干火枪。'),
           g('C', 'Sarili\'s diplomacy; kingdom collapsed in 1858.', '萨里利之外交；王国于1858年崩溃。'), g('D', 'Famine; survivors dispersed as labourers.', '饥荒；幸存者散为劳工。')),
        CC(g('C', 'Crowded coastal strip; drought.', '拥挤之沿海地带；干旱。'), g('C', 'Defeated in the Ninth Frontier War.', '于第九次边境战争中战败。'), ANCES, g('C', 'Some firearms.', '若干火器。'), g('C', 'Last independent Xhosa kingdom.', '最后之独立科萨王国。'), HOMES)],
  THB: [CC(CATTLE, g('C', 'Joined the rout of the Ngwane (1828).', '参与击溃恩瓜内人（1828年）。'), g('C', 'First Wesleyan missions.', '首批卫斯理宗传教站。'), SPEAR, g('C', 'United the Thembu chiefdoms.', '统一滕布诸酋邦。'), HOMES),
        CC(CATTLE, g('C', 'Lost ground to the Gcaleka.', '屡失地于加莱卡人。'), ANCES, SPEAR, g('C', 'Regency and a young king.', '摄政与幼主。'), HOMES),
        CC(CATTLE, g('D', 'Beaten by Sarili; sought Cape protection.', '为萨里利所败；求开普保护。'), ANCES, g('C', 'Some firearms.', '若干火器。'), g('D', 'Fragmented paramountcy; secession.', '最高首领权分裂；分离。'), HOMES)],
  MPD: [CC(CATTLE, g('B', 'Repelled Shaka twice; held tributaries.', '两拒恰卡；据有纳贡者。'), ANCES, SPEAR, g('B', 'Royal brothers over large sections.', '王弟统领大片地区。'), HOMES),
        CC(g('C', 'Cattle and trade through the missions.', '牛与经传教站之贸易。'), g('C', 'Wars with the Bhaca; avoided colonial wars.', '与巴卡之战；避免卷入殖民地战争。'), g('C', 'Jenkins\'s Wesleyan mission.', '詹金斯之卫斯理宗传教团。'), SPEAR,
           g('B', 'Treaty diplomacy with Cape and Natal.', '与开普及纳塔尔之条约外交。'), HOMES),
        CC(CATTLE, g('C', 'Defeated by the Bhaca (1866).', '为巴卡所败（1866年）。'), ANCES, g('C', 'Some firearms.', '若干火器。'), g('C', 'Divided houses; territory lost.', '两宅分立；失地。'), HOMES)],
  TMB: [CC(g('B', 'Ivory trade with Dutch and Portuguese ships.', '与荷兰及葡萄牙船只之象牙贸易。'), L('coastal wars in tradition.', '传说中之沿海战事。'), ANCES, g('C', 'Ironworking and canoes.', '冶铁与独木舟。'), L('king and princes in tradition.', '传说中之国王与王子。'), HOMES),
        CC(g('B', 'Controlled the coastal ivory routes.', '控制沿海象牙商路。'), g('B', 'Expanded east of the Maputo River.', '于马普托河以东扩张。'), ANCES, g('C', 'Ironworking and canoes.', '冶铁与独木舟。'), g('C', 'Mabudu\'s house over the branches.', '马布杜之宅统领诸支。'), HOMES),
        CC(g('C', 'Ivory, trade and Zulu tribute.', '象牙、贸易与向祖鲁纳贡。'), g('C', 'Extended to Lake St Lucia.', '扩至圣卢西亚湖。'), ANCES, g('C', 'Ironworking and canoes.', '冶铁与独木舟。'), g('C', 'Princes over the districts.', '王子统治诸区。'), HOMES),
        CC(g('C', 'Trade and labour migration to the mines.', '贸易与赴矿山之劳工迁移。'), g('C', 'No major war; boundary diplomacy.', '无大战；边界外交。'), ANCES, g('C', 'Some firearms.', '若干火器。'), g('C', 'Regency and a split house.', '摄政与王室分裂。'), HOMES)]}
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

# ------------------------------------------------------------------ 13. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'spans:', [(s['start'], s['end']) for s in sorted(d.spans(pid_), key=lambda x: int(x['start']))],
          'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '+ X1461 | administrations', AD)
