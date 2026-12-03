"""S342 — S3-G16-B7: Namibia before 1990. The tests of C038 (the Oorlam Afrikaner captaincy of Jonker Afrikaner), C043 (the Herero paramountcy
of Okahandja), C033 (the Nama and Oorlam captaincies and the Rehoboth Basters) and C026 (the Ovambo and Kavango kingdoms); German South West
Africa, the South African occupation and mandate and Walvis Bay as administrations (W10; S335 C011). No legacy polity: adds and records only.
Standards v1.63 (R1 a; the S322 R4 a reading of protection treaties; I4 v1.24 and the S49 case note on traditional starts; S284 R3 a on divisions
within a reigning house).
Every ruler row checked against the English Wikipedia (the articles named in the sources below) and an independent list: WorldStatesmen "Namibia
Traditional Polities" (Namibia_native.html) and "Namibia" (Namibia.htm), read 2026-11-30, with K. Dierks, Chronology of Namibian History, and the
German Wikipedia for the Herero and Nama successions.
PROPOSED 2026-11-30 (S342). Report notes/sessions/2026-11-30-S342-G16-B7.md. Templates: changes/S341_G16_B6.py, S340_G16_B5.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Oorlam Afrikaner captaincy (C038): 'a' passes, added for 1823-1870: from Jonker Afrikaner's succession and trek north to the Peace of
     Okahandja (1870), which left the Afrikaners at Windhoek as a fief of the Herero and made Jan Jonker a sub-chief under Maharero (V1-V3);
     nominal start c. 1800, nominal end 1889 | 'b' end 1881, when the Afrikaners lost Windhoek after Osona (+11 years).
  D2 The Herero paramountcy (C043): 'a' passes, added for 1863-1894: from Maharero's election as head of the Herero clans after Otjimbingwe
     (15 June 1863) to Leutwein's armed intervention that made Samuel Maharero paramount against his rivals (June 1894; the first German act on
     the protection treaties of 1885 and 1890 that installed a ruler, S322 R4 a); nominal end 1904 | 'b' end 1890, the renewed treaty and the
     German recognition of Samuel's claim (-4 years).
  D3 The Witbooi captaincy (C033): 'a' passes, added for 1863-1894, Gibeon and Hornkranz, to the Naukluft treaty of 15 September 1894 (a German
     garrison at Gibeon and military service; T1, T2); nominal start 1805, nominal end 1905 | 'b' start 1888, Hendrik Witbooi's captaincy (-25).
  D4 The Kai|khauan (Khauas Nama) captaincy (C033): 'a' passes, added for c. 1840-1894, from the settlement at Naosanabis to Leutwein's execution
     of Andreas Lambert and his installation of Eduard Lambert (March 1894; V1); nominal start 1814, nominal end 1896 | 'b' recorded `defer`.
  D5 The Red Nation of Hoachanas (C033): 'a' passes, added for c. 1840-1889, from ||Oaseb (the first chief in a record of his time) to the
     Witbooi conquest of Hoachanas and the installation of a rival chief (V1); traditional start 1695, nominal end 1905 | 'b' recorded `defer`.
  D6 The Rehoboth Basters (C033): 'a' pass, added for 1870-1893: the Paternal Laws (1872) and their own kaptein and raad, to the first German
     act on the protection treaty of 1885 (Baster men fought under von François at Hornkranz, May 1893, and German troops took the Baster
     waterholes of Gurumanas and Tsebris, October 1893); nominal start 1868, nominal end 1905 | 'b' end 1905, Germany's refusal of a successor (+12).
  D7 The other Nama and Oorlam captaincies (C033): 'a' `defer` to the Stage 3 close (X1513): Bethanie, Berseba, the Bondelswarts, the Swartboois,
     the Topnaars, the Veldskoendraers, the Fransman Nama, the Keetmanshoop Nama and the Groot Doden, whose first attested rulers or first German
     act the sources read do not settle | 'b' Bethanie (1814-1894) and the Bondelswarts (c. 1834-1894) added now on the dates read (+2).
  D8 The Ovambo kingdoms (C026): 'a' Ondonga (c. 1820-1915), Uukwanyama (1862-1917), Ongandjera (1862-1915), Uukwambi (1863-1915) and
     Uukwaluudhi (c. 1850-1915) pass, each from its first king in a record of his time (S49 rule 2), to the South African occupation of
     Ovamboland (1915) or Mandume's death (1917) | 'b' traditional starts from the oral king lists (Ondonga 1650, Uukwanyama c. 1550 ...).
  D9 Eastern Ondonga under Nehale (1885-1908): 'a' `i1` (X1512), a division within the reigning house of Ondonga (S284 R3 a) | 'b' a polity.
  D10 The Kavango kingdoms and the smaller Ovambo polities (C026): 'a' `defer` to the Stage 3 close (X1514, X1515) | 'b' Kwangali added for
     1886-1910 on the dates read (+1).
Run from the repo root:  python changes/S342_G16_B7.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S342')
DATE = '2026-11-30'
W = 'enwiki'
UK, GER, POR1, POR2, USA_, RSA = 'P00859', 'P01035', 'P00528', 'P01059', 'P01058', 'P01181'
TAG = ('S3-G16-B7 (S342): ', 'S3-G16-B7（S342）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    OAW=('enwiki_oorlam_g16b7', 'English Wikipedia, "Oorlam people", "Jager Afrikaner", "Jonker Afrikaner", "Christian Afrikaner", "Jan Jonker '
         'Afrikaner", "Tjamuaha", "Windhoek" (read through the API in the built-in browser, S342)', 'https://en.wikipedia.org/wiki/Jonker_Afrikaner',
         'Jager Afrikaner captain from about 1800 (outlawed 1799, north of the Orange 1803, converted 1815, died 18 August 1823); Jonker Afrikaner '
         'succeeded in 1823, left Blydeverwacht with some 300 followers for central Namibia, "from 1825 onwards he and his council played a dominant '
         'political role in Damaraland and Namaland, creating a de facto state"; Windhoek about 1840; Hahn (1852): 1,500 Oorlams, 2,000 Herero and '
         '2,000 Damara under him; Christian Afrikaner 1861 - 15 June 1863 (killed at Otjimbingwe); Jan Jonker from 1863, defeated 22 June 1864, '
         'Osona November 1881, died 10 August 1889; Tjamuaha "a close ally and subordinate of Jonker Afrikaner".'),
    HRW=('enwiki_herero_g16b7', 'English Wikipedia, "Herero people", "Maharero", "Samuel Maharero", "Kambazembi", "Okahandja" (built-in browser, S342)',
         'https://en.wikipedia.org/wiki/Maharero',
         'Maharero elected commander-in-chief of all Herero clans at Otjimbingwe (15 June 1863), later the first paramount chief; Green and Andersson '
         'led the Herero army; decisive battle of 22 June 1864; the peace brokered by Hahn (1870); Palgrave Commission and the Cape annexation of '
         'Walvis Bay (1878); renewed war 1880; protection treaty with Göring (21 October 1885), renounced 1888, reaffirmed May 1890; Maharero died '
         '7 October 1890; Samuel Maharero "assumed the position in 1892 with the aid of the German Administrative Governor Theodor Leutwein"; the '
         'rising of 12 January 1904 and Waterberg (11 August 1904).'),
    NMW=('enwiki_nama_g16b7', 'English Wikipedia, "Nama people", "ǀKhowesin", "Kido Witbooi", "Moses Witbooi", "Hendrik Witbooi (Nama chief)", '
         '"Amraal Lambert", "Andreas Lambert", "Red Nation (Namibia)", "Bondelswarts", "Topnaar people", "Bethanie, Namibia", "Gibeon, Namibia", '
         '"Hoachanas", "Gobabis" (built-in browser, S342)', 'https://en.wikipedia.org/wiki/Red_Nation_(Namibia)',
         'Kido Witbooi leader of the |Khowesin from 1805, north over the Orange about 1810, at Gibeon from 1863, died 31 December 1875; Moses de facto '
         'from 1870, deposed late 1887 by Paul Visser and executed early 1888; Amraal Lambert (c. 1774 - 13 February 1864) entered Namaland 1814, '
         'Naosanabis 1840, Gobabis 1855/1856; Andreas Lambert captain 1864, defeated at Naosanabis 6 March 1894 and executed two days later, '
         'Leutwein installed his brother Eduard; the Red Nation chiefs from |Hâb (1695) with ||Oaseb 1840-1867, Barnabas 1867-1871, Petrus 1871-1880, '
         'Manasse !Noreseb from 1880; Witbooi "installed a rival chief, !Hoeb ||Oasemab (Fritz Lazarus ||Oaseb) and confiscated the land of the Red '
         'Nation".'),
    RBW=('enwiki_basters_g16b7', 'English Wikipedia, "Basters", "Hermanus van Wyk", "Rehoboth, Namibia" (built-in browser, S342)',
         'https://en.wikipedia.org/wiki/Hermanus_van_Wyk',
         'The trek from De Tuin (1868); Abraham Swartbooi allowed the Basters to settle at Rehoboth (1870) for eight horses and a horse a year; the '
         'Paternal Laws (Vaderlike Wette); 800 people in 1876; war with the Herero 1880-1882; the "Treaty of Protection and Friendship" (15 September '
         '1885); Hermanus van Wyk died 1905, the German authorities approved no successor and set up the Basterrat.'),
    OVW=('enwiki_ovambo_g16b7', 'English Wikipedia, "Ovambo people", "Ondonga", "Nehale lyaMpingana", "Kambonde kaMpingana", "Oukwanyama", "Mandume '
         'ya Ndemufayo", "Ongandjera", "Uukwambi", "Iipumbu Ya Tshilongo", "Uukwaluudhi", "Ovamboland", "Ovambo Uprising", "Kavango people", '
         '"Uukwangali", "Nkurenkuru", "Gciriku", "Shambyu", "Mbunza", "Mbukushu" (built-in browser, S342)', 'https://en.wikipedia.org/wiki/Ondonga',
         'Ondonga ruled by an omukwaniilwa with a council, matrilineal succession; Kambonde II king from 26 September 1884, Nehale set up eastern '
         'Ondonga at Onayena (1885) until his death (14 April 1908), when Kambonde reunited it; the Upingtonia sale (1885); Namutoni attacked '
         '28 January 1904. Uukwanyama king list (Haimbili 1811-1858, Mweshipandeka 1862-1882, Weyulu 1884-1904, Nande 1904-1911, Mandume 1911-1917); '
         'the Battle of the Cunene (1904); Mongua (August 1915); Mandume killed 6 February 1917 and the kingship abolished. Ongandjera kings (Tsheya '
         '1862-1878, Iiyambo 1878-1887, Tshaanika 1887-1930); "In 1917, South Africa stripped the rulers of seven kingships ... of their authority". '
         'Iipumbu king of Uukwambi 1907-1932, deposed by South African forces. Kavango: five kingdoms; the Kwangali protection agreement of '
         '17 August 1909 and the German police station at Nkurenkuru (17 June 1910); Portuguese forts on the north bank.'),
    GSW=('enwiki_gswa_g16b7', 'English Wikipedia, "German South West Africa", "South West Africa", "Walvis Bay", "Herero and Nama genocide", '
         '"Upingtonia" (built-in browser, S342)', 'https://en.wikipedia.org/wiki/German_South_West_Africa',
         'Lüderitz\'s purchase at Angra Pequena and the protection of 24 April 1884; the German flag raised 7 August 1884; the Schutztruppe from 1888; '
         'a crown colony from 1890; the Caprivi Strip (1890); the rebellions of 1893-1894 and 1904-1908; South African conquest (9 July 1915); the '
         'League of Nations mandate (17 December 1920); the UN termination of the mandate (27 October 1966); independence (21 March 1990); Walvis Bay '
         'annexed by Britain (12 March 1878) and the Cape (1884), transferred to Namibia (1 March 1994).'),
    WNT=('worldstatesmen_namibia_native_g16b7', 'WorldStatesmen, "Namibia Traditional Polities" (Namibia_native.html), read 2026-11-30 (S342)',
         'https://www.worldstatesmen.org/Namibia_native.html',
         'Chiefs and dates of the Damara, the Nama captaincies (Red Nation, Afrikaner, Bondelswarts, Swartboois, the Oorlam Gei-Khauan and Hei-Khauan, '
         'Bethanie, Witbooi), the Ovambo kingdoms (Ondonga, Ongandjera, Uukwaluudhi, Uukwambi, Uukwangali, Uukwanyama), the Herero, the Kavango '
         '(Gciriku, Mbukushu, Shambyu), the Rehoboth Basters and the Caprivi; German protectorate dates (Afrikaner 8 January 1886, Bondelswarts 21 '
         'August 1890, Gei-Khauan 20 March 1894, Bethanie 21 October 1884, Herero 21 October 1885 - 30 October 1888 and from 21 October 1890, '
         'Rehoboth 15 September 1885); "All these polities may be more appropriately described as tribes".'),
    WNM=('worldstatesmen_namibia_g16b7', 'WorldStatesmen, "Namibia" (Namibia.htm), read 2026-11-30 (S342)', 'https://www.worldstatesmen.org/Namibia.htm',
         'Chronology (Angra Pequena 9 April 1883; protectorate 24 April 1884; the colonial company 1885-1889; crown colony 14 September 1892; South '
         'African occupation 9 July 1915; mandate 17 December 1920; the UN termination 27 October 1966; independence 21 March 1990; Walvis Bay 1878-1994) '
         'and the office-holders: Reichskommissare Nachtigal, Göring, Nels, von François; Landeshauptleute von François and Leutwein; governors '
         'Leutwein, von Trotha, von Lindequist, von Schuckmann, Seitz; military governors Botha and Beves; administrators from Gorges (31 October 1915).'),
    KDC=('dierks_chronology_g16b7', 'K. Dierks, Chronology of Namibian History: From Pre-historical Times to Independent Namibia (klausdierks.com, '
         'pages 15-55, read 2026-11-30)', 'https://klausdierks.com/Chronology/',
         'The Peace of Hoachanas (9 January 1858) ratified by 13 Nama chiefs, recognising Jonker as overlord of Hereroland; the death of ||Oaseb (1867), '
         'of Barnabas (1878) and of Petrus (1880); Kido Witbooi at Gibeon (1863); Green\'s visits to Nuyoma of Uukwambi and Shikongo shIipinge of '
         'Uukwaluudhi (1866) and Eriksson\'s to Mweshipandeka of Uukwanyama (1870/1871); the protection treaties of 1885 (Berseba 28 July, Hoachanas '
         '2 September, Rehoboth 15 September, Maharero 21 October, Omaruru 3 November) and 1890 (Bondelswarts and Veldskoendraers 21 August); Samuel '
         'Maharero the colonial authorities\' "first choice" (28 October 1890); the Hornkranz battles of 1893 (the second "together with some Basters '
         'from Rehoboth"; the Baster waterholes occupied in October); Manasse of Hoachanas under Maharero\'s protection at Seeis while Lazarus ||Oaseb '
         'joined Witbooi; the Tawana attack on the Gciriku and Shambyu (1893); "The Orlam Afrikaners\' polity ceases to exist" (1889).'),
    DEW=('dewiki_namibia_g16b7', 'German Wikipedia, "Jonker Afrikaner", "Jan Jonker Afrikaner", "Maharero", "Samuel Maharero", "Hendrik Witbooi", '
         '"Rote Nation", "Baster", "Hermanus van Wyk", "Andreas Lambert", "Hornkranz" (built-in browser, S342)',
         'https://de.wikipedia.org/wiki/Jan_Jonker_Afrikaner',
         'The Christmas peace of Okahandja (24 December 1842); the Peace of Hoachanas (9 January 1858) the height of Afrikaner power; the ten years\' '
         'peace of Okahandja (1870): "Den Afrikanern wurde Windhuk lehensweise als Stammsitz zugewiesen, Jan Jonker selbst wurde zum Mithäuptling '
         'der Herero ernannt und damit der ständigen Kontrolle Mahareros unterworfen"; Samuel Maharero, driven from Okahandja by other Herero leaders '
         'in June 1894, was helped to victory by Leutwein\'s troops; Paul Visser killed by Hendrik Witbooi (12 July 1888); the Naukluft treaty '
         '(September 1894: return to Gibeon, a German garrison, military service); Hornkranz (-23.35, 16.43).'),
    IND=('namibia_independent_g16b7', 'Independent sources (search extracts, 2026-11-30): F. Galton, The Narrative of an Explorer in Tropical South '
         'Africa (1853; "Nangoro, King of the Ovampo"); C. H. Hahn\'s report of October 1857 in the Cape Town Commercial Advertiser (Galton, appendix); '
         'P. Hayes, "The failure to realise human capital: Ovambo migrant labour and the early South African state, 1915-1938" (SAS-Space); Union of '
         'South Africa, UG 38-15, Report on Tour to Ovamboland, October 1915, by Maj. S. M. Pritchard (as cited); a UNAM thesis on Mandume (the '
         'protection treaty of September 1915, the Resident Commissioner from January 1916); the Köln dissertation on the Kavango, 1891-1921 (KUPS 1321, '
         '2004); S. Shiremo, The Reign of Hompa Nyangana over the Vagciriku, 1874-1924 (UNAM, 2009)', 'https://kups.ub.uni-koeln.de/1321/',
         'Nangolo met by Galton and Andersson (1851); the South African occupation of Ovamboland in 1915 and the Resident Commissioner; Mandume\'s '
         'treaty and his refusal of South African control; the Kwangali treaty (1909) and the German station at Kuring-Kuru (1910); Portuguese forts '
         'on the Kavango from August 1909; Dimbu I of the Mbukushu from 1850 and Diyeve II from about 1895; Nyangana of the Gciriku 1874-1924.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms (18 Wikidata requests; Hornkranz by hand)
for src, tid, en, zh, nen, nzh, gnd in [
        (HRW, 'title.paramount_chief', 'Paramount chief', '最高酋长', 'The chief over the chiefs of a people, elected or confirmed by them (the Herero of Okahandja)',
         '一族诸酋长之上之酋长，由彼等推举或认可（奥卡汉贾之赫雷罗）', 'm'),
        (OVW, 'title.omukwaniilwa', 'Omukwaniilwa', '奥穆夸尼尔瓦', 'The king of an Ovambo kingdom (Ondonga, Ongandjera, Uukwaluudhi, Uukwambi); kept untranslated (A.4)',
         '奥万博王国之王（翁东加、翁甘杰拉、乌夸卢迪、乌夸姆比）；保留原称（A.4）', 'n'),
        (OVW, 'title.ohamba', 'Ohamba', '奥汉巴', 'The king of Uukwanyama; kept untranslated (A.4)', '乌夸尼亚马之王；保留原称（A.4）', 'm')]:
    d.add_term('titles', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=gnd)
for src, tid, en, zh, par, nen, nzh, req in [
        (HRW, 'eth.herero', 'Herero', '赫雷罗', 'eth.bantu', 'The Bantu-speaking cattle people of central and north-western Namibia (Ovaherero, with the Mbanderu)',
         '纳米比亚中部与西北部讲班图语之牧牛民族（奥瓦赫雷罗，含姆班德鲁）', 'Herero people'),
        (NMW, 'eth.nama', 'Nama', '纳马', '', 'The Khoekhoe-speaking people of Great Namaqualand, with the Oorlam who joined them', '大纳马夸兰讲科伊科伊语之民族，含后来加入之奥尔拉姆人', 'Nama people'),
        (OAW, 'eth.oorlam', 'Oorlam', '奥尔拉姆', 'eth.nama', 'The Dutch-speaking Khoikhoi and mixed groups who left the Cape for Namaqualand under their captains (the Afrikaners, Witboois, Lamberts)',
         '率其首领离开开普前往纳马夸兰之讲荷兰语之科伊科伊及混血群体（阿非利卡内尔、维特博伊、兰伯特诸族）', 'Oorlam people'),
        (RBW, 'eth.baster', 'Basters', '巴斯特人', '', 'The Afrikaans-speaking people of mixed Khoikhoi and European descent who settled at Rehoboth (1870)', '1870年定居雷霍博特之讲阿非利卡语之科伊科伊与欧洲混血民族', 'Basters')]:
    d.add_term('ethnic_groups', source=src, id=tid, en=en, zh=zh, parent=par, note_en=nen, note_zh=nzh, level='people')
    d.request_wikidata('ethnic_groups', tid, req)
for src, tid, en, zh, par, nen, nzh, req in [
        (HRW, 'lang.herero', 'Herero (Otjiherero)', '赫雷罗语', 'lang.bantu', 'The Bantu language of the Herero and Mbanderu', '赫雷罗与姆班德鲁人之班图语', 'Herero language'),
        (NMW, 'lang.khoekhoe', 'Khoekhoe (Nama-Damara)', '科伊科伊语（纳马—达马拉语）', '', 'The click language of the Nama and Damara, written by the missionaries from the 1820s',
         '纳马与达马拉人之搭嘴音语言，传教士自19世纪20年代书写', 'Khoekhoe language'),
        (OVW, 'lang.oshiwambo', 'Oshiwambo (Ndonga, Kwanyama)', '奥希万博语（东加语、宽亚马语）', 'lang.bantu', 'The Bantu language of the Ovambo kingdoms, written in its Ndonga and Kwanyama forms by the Finnish and Rhenish missions',
         '奥万博诸王国之班图语，芬兰与莱茵传道会以其东加与宽亚马形式书写', 'Ovambo language')]:
    d.add_term('languages', source=src, id=tid, en=en, zh=zh, parent=par, note_en=nen, note_zh=nzh, level='language')
    d.request_wikidata('languages', tid, req)
for src, tid, en, zh, nen, nzh, cc, req in [
        (HRW, 'place.okahandja', 'Okahandja', '奥卡汉贾', 'Seat of Tjamuaha and of the Herero paramount chiefs', '贾穆阿哈与赫雷罗最高酋长之驻地', 'NAM', 'Okahandja'),
        (HRW, 'place.otjimbingwe', 'Otjimbingwe', '奥奇姆宾圭', 'Rhenish mission and Andersson\'s trading station; Maharero\'s seat after 1863', '莱茵传道会站与安德松之商站；1863年后马哈雷罗之驻地', 'NAM', 'Otjimbingwe'),
        (NMW, 'place.gibeon_nam', 'Gibeon', '吉贝翁', 'Khaxa-tsûs, the Witbooi seat from 1863 (Rhenish mission from 1863)', '哈沙楚斯，1863年起为维特博伊驻地（1863年起有莱茵传道会站）', 'NAM', 'Gibeon, Namibia'),
        (NMW, 'place.hoachanas', 'Hoachanas', '霍阿哈纳斯', 'The seat of the Red Nation (Khai||khaun)', '红族（凯考恩）之驻地', 'NAM', 'Hoachanas'),
        (NMW, 'place.naosanabis', 'Naosanabis', '瑙萨纳比斯', 'The Kai|khauan seat from 1840, modern Leonardville', '1840年起凯考安之驻地，今伦纳德维尔', 'NAM', '~Leonardville, Namibia'),
        (NMW, 'place.gobabis', 'Gobabis', '戈巴比斯', '‡Koabes, renamed by Amraal Lambert (1856)', '‡科阿贝斯，安拉尔·兰伯特更名（1856年）', 'NAM', 'Gobabis'),
        (RBW, 'place.rehoboth_nam', 'Rehoboth', '雷霍博特', 'The Baster town from 1870, on the old Swartbooi mission site', '1870年起之巴斯特城，在斯瓦特博伊旧传教站址', 'NAM', 'Rehoboth, Namibia'),
        (OVW, 'place.ondangwa', 'Ondangwa', '翁丹瓜', 'The Ondonga capital area (the kings\' residences moved: Omandongo, Olukonda, Onamungundo)', '翁东加之都区（王之居所屡迁：奥曼东戈、奥卢孔达、奥纳蒙贡多）', 'NAM', 'Ondangwa'),
        (OVW, 'place.ondjiva', 'Ondjiva', '翁吉瓦', 'The residence of the Uukwanyama kings, now in Angola', '乌夸尼亚马诸王之居所，今属安哥拉', 'AGO', 'Ondjiva'),
        (OVW, 'place.okahao', 'Okahao', '奥卡哈奥', 'The Ongandjera royal seat', '翁甘杰拉王驻地', 'NAM', 'Okahao'),
        (OVW, 'place.elim_nam', 'Elim', '埃利姆', 'The Uukwambi capital area (the royal homesteads at Iihanguti and Onatshiku)', '乌夸姆比之都区（王家宅院在伊汉古蒂与奥纳奇库）', 'NAM', 'Elim, Namibia'),
        (OVW, 'place.tsandi', 'Tsandi', '灿迪', 'The Uukwaluudhi royal homestead', '乌夸卢迪王家宅院', 'NAM', 'Tsandi')]:
    d.add_term('places', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=en if tid != 'place.naosanabis' else 'Leonardville',
               modern_zh=zh if tid != 'place.naosanabis' else '伦纳德维尔', country=cc)
    d.request_wikidata('places', tid, req)
d.add_term('places', source=X2(W, DEW), id='place.hornkranz', en='Hornkranz', zh='霍恩克兰茨', note_en='Hendrik Witbooi\'s fortified seat in the Khomas Highland (1888-1893); '
           'no enwiki article: coordinates from the German Wikipedia', note_zh='亨德里克·维特博伊于霍马斯高地之设防驻地（1888—1893年）；英文维基无条目：坐标取自德文维基',
           modern_en='Hornkranz', modern_zh='霍恩克兰茨', country='NAM', lat='-23.35', lon='16.43')


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n + 1 > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def NEW(fields, spans, phases, src):
    return d.add_polity(fields=dict(region_id='reg.south_africa', **fields), spans=spans, phases=phases, ratings={}, source=src)


def SPAN(s, e, sp, ep, cert, src, nen, nzh):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)


# ------------------------------------------------------------------ 1. new polities
AFSRC = X2(W, OAW, WNT, DEW, KDC)
AFR = NEW(dict(evidence_tier='A', name_en='Oorlam Afrikaner Captaincy', name_zh='奥尔拉姆阿非利卡内尔首领国', founder_en='Jonker Afrikaner', founder_zh='约恩克·阿非利卡内尔',
               present_day_codes='NAM', enwiki='', wikidata=''),
    [SPAN(1823, 1870, YR, YR, PB, AFSRC,
        'The captaincy of the |Aixa|aen (Orlam Afrikaners) under Jonker Afrikaner, who succeeded his father Jager in 1823, left Blydeverwacht with some '
        '300 followers and "from 1825 onwards ... and his council played a dominant political role in Damaraland and Namaland, creating a de facto '
        'state" (enwiki), tested on I1-I4 (S335 C038). D1 a: passes: a captain and council ruling a defined country from Windhoek (about 1840), with '
        'the Herero chiefs Tjamuaha and Kahitjene as dependants from the Christmas peace of 1842 and Nama recognition of its rule over Hereroland at '
        'the Peace of Hoachanas (9 January 1858); Hahn counted 1,500 Oorlams, 2,000 Herero and 2,000 Damara under Jonker (1852). Evidence tier A '
        '(I4 v1.24): first contemporary record 1823 (the Wesleyan and London missionaries\' letters on Jager\'s succession; Jonker in the Rhenish '
        'mission reports from 1842). Nominal start: c. 1800 (Jager Afrikaner captain of the band that crossed the Orange in 1803 and settled at '
        'Afrikaner\'s Kraal and Blydeverwacht). Ends at the ten years\' Peace of Okahandja (1870), which left the Afrikaners Windhoek as a fief of the '
        'Herero and made Jan Jonker a sub-chief "under the constant control of Maharero" (dewiki; V1-V3). D1 b: end 1881, when they lost Windhoek after '
        'Osona. Nominal end: 1889 (Jan Jonker Afrikaner led the remnant from the Gamsberg until his son shot him at Tsaobis; Dierks: "The Orlam '
        'Afrikaners\' polity ceases to exist"). No article of its own in enwiki (S312a).',
        '约恩克·阿非利卡内尔治下之|艾沙|艾恩（奥尔拉姆阿非利卡内尔）首领国：其于1823年继父亲雅赫尔之位，率约300人离布莱德费尔瓦赫特，“自1825年起……与其议会在达马拉兰与纳马兰居主导之政治地位，'
        '形成事实上之国家”（英文维基），依I1—I4检验（S335 C038）。D1 a：通过：首领与议会自温得和克（约1840年）治理一定之地，1842年圣诞和约后以赫雷罗酋长贾穆阿哈与卡希切内为附庸，霍阿哈纳斯'
        '和约（1858年1月9日）中纳马人承认其对赫雷罗兰之统治；哈恩计约恩克治下有奥尔拉姆人1,500、赫雷罗人2,000、达马拉人2,000（1852年）。证据等级A（I4 v1.24）：最早同时代记载为1823年（卫斯理宗'
        '与伦敦传道会关于雅赫尔继位之函件；1842年起约恩克见于莱茵传道会报告）。名义起始：约1800年（雅赫尔·阿非利卡内尔为1803年渡奥兰治河、居阿非利卡内尔村与布莱德费尔瓦赫特之部众首领）。止于'
        '十年期之奥卡汉贾和约（1870年）：阿非利卡内尔人以采邑形式获温得和克，扬·约恩克被任为赫雷罗之副酋长，“受马哈雷罗之持续控制”（德文维基；V1—V3）。D1 b：止于1881年，奥索纳之战后失温得和克。'
        '名义终止：1889年（扬·约恩克·阿非利卡内尔自加姆斯山率残部，至其子于察奥比斯将其射杀；迪尔克斯：“奥尔拉姆阿非利卡内尔之政权不复存在”）。英文维基无专条（S312a）。')],
    [P(1823, 1842, 'Jonker\'s trek and the Herero wars', '约恩克之迁徙与赫雷罗战争',
       'From Jonker Afrikaner\'s succession (1823): the trek from Blydeverwacht into central Namibia at the Red Nation\'s call against the Herero, the '
       'raids with Amraal Lambert, the settlement at Windhoek (about 1840) and the Wesleyan mission, until the Christmas peace of Okahandja with '
       'Tjamuaha and Kahitjene (24 December 1842).', '自约恩克·阿非利卡内尔继位（1823年）起：应红族之请抗赫雷罗而自布莱德费尔瓦赫特迁入纳米比亚中部，与安拉尔·兰伯特之劫掠，定居温得和克（约1840年）'
       '与卫斯理宗传教，至与贾穆阿哈及卡希切内之奥卡汉贾圣诞和约（1842年12月24日）止。'),
     P(1842, 1870, 'Windhoek and the hegemony over Hereroland', '温得和克与对赫雷罗兰之霸权',
       'From the Christmas peace: the Herero chiefs at Windhoek as dependants, the roads to Walvis Bay, the massacre of Okahandja (1850), the Peace of '
       'Hoachanas (1858), the raid on the Ovambo, Jonker\'s death (1861), the Herero rising at Otjimbingwe (1863) and the defeats of 1864, until the '
       'ten years\' Peace of Okahandja (1870).', '自圣诞和约起：赫雷罗诸酋长居温得和克为附庸，通往鲸湾之路，奥卡汉贾血案（1850年），霍阿哈纳斯和约（1858年），劫掠奥万博人，约恩克之卒（1861年），'
       '奥奇姆宾圭之赫雷罗起事（1863年）与1864年之败，至十年期之奥卡汉贾和约（1870年）止。')], AFSRC)

HRSRC = X2(W, HRW, WNT, DEW, KDC)
HER = NEW(dict(evidence_tier='A', name_en='Herero Paramountcy', name_zh='赫雷罗最高酋长国', founder_en='Maharero', founder_zh='马哈雷罗',
               present_day_codes='NAM', enwiki='', wikidata=''),
    [SPAN(1863, 1894, XA, XA, PB, HRSRC,
        'The paramountcy of Okahandja over the Herero chiefs, tested on I1 and on the S322 R4 a reading (S335 C043). D2 a: passes from 15 June 1863, '
        'when, after the battle of Otjimbingwe in which Christian Afrikaner fell, Maharero "was elected as the commander-in-chief of all Herero clans" '
        '(enwiki) and broke the Afrikaner hold; he led the war of 1863-1870 (with the traders Andersson and Green, whom he named commanders), dictated '
        'the Peace of Okahandja (1870) and treated with the Cape (the Palgrave Commission of 1876, which the Cape did not act on) and Germany for '
        'Hereroland. Evidence tier A (I4 v1.24): first contemporary record 1863 (Hahn\'s and Andersson\'s reports). Traditional (nominal) start: c. 1750 '
        '(the line of Okahandja chiefs from Mutjise, WorldStatesmen; before 1863 the Herero chiefs were dependants of the Afrikaners, ' + AFR + '). '
        'Maharero signed a protection treaty with Göring (21 October 1885), drove the German officials to Walvis Bay (1888) and renewed it in May 1890; '
        'Samuel Maharero, the Germans\' "first choice" among the heirs, renewed it again (October 1890; investiture, I5). Ends in June 1894, when '
        'Leutwein\'s troops restored Samuel, driven from Okahandja by the other Herero leaders, and made him paramount in dependence on Germany (dewiki; '
        'the first German act on the treaties that installed a ruler, S322 R4 a). D2 b: end 1890. Nominal end: 1904 (Samuel Maharero led the rising '
        'of 12 January 1904 until Waterberg and the flight to Bechuanaland). No article of its own in enwiki (S312a).',
        '奥卡汉贾对赫雷罗诸酋长之最高酋长权，依I1及S322 R4 a之解读检验（S335 C043）。D2 a：自1863年6月15日通过：奥奇姆宾圭之战克里斯蒂安·阿非利卡内尔阵亡后，马哈雷罗“被推举为赫雷罗各氏族之'
        '总指挥”（英文维基），挣脱阿非利卡内尔之控制；其领导1863—1870年之战（以商人安德松与格林为指挥），主导奥卡汉贾和约（1870年），并就赫雷罗兰与开普（1876年帕尔格雷夫委员会，开普未予施行）'
        '及德国交涉。证据等级A（I4 v1.24）：最早同时代记载为1863年（哈恩与安德松之报告）。传统（名义）起始：约1750年（WorldStatesmen所列自穆奇塞起之奥卡汉贾酋长世系；1863年前赫雷罗诸酋长为'
        '阿非利卡内尔人之附庸，' + AFR + '）。马哈雷罗与格林签订保护条约（1885年10月21日），将德国官员逐往鲸湾（1888年），1890年5月重订；塞缪尔·马哈雷罗为德方于诸继承人中之“首选”，再订之'
        '（1890年10月；授封，I5）。止于1894年6月：塞缪尔为其他赫雷罗首领逐出奥卡汉贾，洛伊特魏因之军队使之复位，并立为依附德国之最高酋长（德文维基；为德方依约首次扶立统治者之举，S322 R4 a）。'
        'D2 b：止于1890年。名义终止：1904年（塞缪尔·马哈雷罗领导1904年1月12日之起事，至瓦特贝格之战与逃往贝专纳兰）。英文维基无专条（S312a）。')],
    [P(1863, 1880, 'Maharero\'s war and the ten years\' peace', '马哈雷罗之战与十年和平',
       'From the election of June 1863: the war with the Afrikaners and their Nama allies (1863-1870), Otjimbingwe and Okahandja as seats, the Peace of '
       'Okahandja (1870), the traders and the Thirstland trekkers in the east, the Palgrave Commission (1876), until the renewed war with the Nama '
       '(August 1880).', '自1863年6月之推举起：与阿非利卡内尔人及其纳马盟友之战（1863—1870年），以奥奇姆宾圭与奥卡汉贾为驻地，奥卡汉贾和约（1870年），东部之商人与旱地迁徙者，帕尔格雷夫委员会'
       '（1876年），至与纳马人再战（1880年8月）止。'),
     P(1880, 1894, 'The Nama war and the German treaties', '纳马战争与德国条约',
       'From the massacre of the Nama at Okahandja (23 August 1880): the battles of Osona (1881, 1885), the war with Hendrik Witbooi, the German '
       'treaties of 1885 and 1890, Maharero\'s death (7 October 1890), the peace with Witbooi (November 1892) and the succession quarrel, until '
       'Leutwein\'s intervention (June 1894).', '自奥卡汉贾屠杀纳马人（1880年8月23日）起：奥索纳之战（1881、1885年），与亨德里克·维特博伊之战，1885与1890年之德国条约，马哈雷罗之卒'
       '（1890年10月7日），与维特博伊媾和（1892年11月）与继承之争，至洛伊特魏因之干预（1894年6月）止。')], HRSRC)

WBSRC = X2(W, NMW, WNT, DEW, KDC)
WIT = NEW(dict(evidence_tier='A', name_en='Witbooi Captaincy', name_zh='维特博伊首领国', founder_en='Kido Witbooi', founder_zh='基多·维特博伊',
               present_day_codes='NAM', enwiki='', wikidata=''),
    [SPAN(1863, 1894, XA, XA, PB, WBSRC,
        'The captaincy of the |Khowesin (Witbooi Oorlam), tested on I1-I4 and on the S322 R4 a reading (S335 C033). D3 a: passes from 1863, when Kido '
        'Witbooi settled his people at Khaxa-tsûs, which he named Gibeon, with a Rhenish missionary: a kaptein and raad ruling a defined country, '
        'which fought the Red Nation coalition (1864-1867), the Herero (1880-1892) and Germany (1893-1894). Evidence tier A (I4 v1.24): first '
        'contemporary record 1863 (the Rhenish mission at Gibeon). Nominal start: 1805 (the councils at Pella made Kido leader of the |Khowesin; '
        'north of the Orange about 1810, wandering without a fixed country until 1863; D3 b: start 1888). Moses Witbooi led from 1870 and was captain '
        'from 1875; Paul Visser deposed him (1887) and killed him (22 February 1888); Hendrik Witbooi killed Visser (12 July 1888), ruled from '
        'Hornkranz and refused every protection treaty. Ends with the Naukluft treaty (15 September 1894), which returned the Witbooi to Gibeon under '
        'a German garrison and bound them to military service (T1, T2). Nominal end: 1905 (Hendrik Witbooi kept his captaincy under the treaty, '
        'renounced it on 3 October 1904 and fell at Fahlgras on 29 October 1905). The article "|Khowesin" covers the clan, so no enwiki (S312a).',
        '|霍韦辛（维特博伊奥尔拉姆）首领国，依I1—I4及S322 R4 a之解读检验（S335 C033）。D3 a：自1863年通过：基多·维特博伊率众偕莱茵传教士定居哈沙楚斯，名之曰吉贝翁：首领与议会治理一定之地，'
        '与红族联盟（1864—1867年）、赫雷罗（1880—1892年）及德国（1893—1894年）交战。证据等级A（I4 v1.24）：最早同时代记载为1863年（吉贝翁之莱茵传道会）。名义起始：1805年（佩拉之议会立基多为|霍韦辛'
        '首领；约1810年移至奥兰治河以北，漂泊无定居之地至1863年；D3 b：起始1888年）。摩西·维特博伊自1870年主事，1875年起为首领；保罗·菲塞尔废之（1887年）并杀之（1888年2月22日）；亨德里克·维特博伊'
        '杀菲塞尔（1888年7月12日），以霍恩克兰茨为驻地，拒签一切保护条约。止于瑙克卢夫特条约（1894年9月15日）：维特博伊人返回吉贝翁，受德国驻军监管并负兵役之义务（T1、T2）。名义终止：1905年'
        '（亨德里克·维特博伊依约保有首领之位，1904年10月3日废约，1905年10月29日殁于法尔赫拉斯）。英文维基“|Khowesin”为氏族条目，故不设enwiki（S312a）。')],
    [P(1863, 1894, 'Gibeon and Hornkranz', '吉贝翁与霍恩克兰茨',
       'From the settlement at Gibeon (1863): the wars with ||Oaseb\'s coalition (1864-1867), the Orlam peace of 1867, Moses Witbooi\'s captaincy and '
       'the Herero war (from 1880), Hendrik Witbooi\'s treks north (1884, 1885), Paul Visser\'s coup (1887-1888), Hendrik\'s captaincy at Hornkranz and '
       'his claim to rule all the Nama, the German attacks on Hornkranz (from 12 April 1893) and the Naukluft campaign, until the treaty of 15 '
       'September 1894.', '自定居吉贝翁（1863年）起：与||奥塞布联盟之战（1864—1867年），1867年奥尔拉姆和约，摩西·维特博伊之首领任期与赫雷罗战争（1880年起），亨德里克·维特博伊北迁（1884、1885年），'
       '保罗·菲塞尔之政变（1887—1888年），亨德里克于霍恩克兰茨任首领并主张统辖全体纳马人，德军攻霍恩克兰茨（1893年4月12日起）与瑙克卢夫特之役，至1894年9月15日之条约止。')], WBSRC)

KKSRC = X2(W, NMW, WNT, DEW, KDC)
KAI = NEW(dict(evidence_tier='A', name_en='Kaiǀkhauan Captaincy', name_zh='凯考安首领国', founder_en='Amraal Lambert', founder_zh='安拉尔·兰伯特',
               present_day_codes='NAM', enwiki='', wikidata=''),
    [SPAN(1840, 1894, CA, XA, PB, KKSRC,
        'The captaincy of the Kai|khauan (Khauas Nama, the Lambert family with the Vlermuis clan), tested on I1-I4 and on the S322 R4 a reading (S335 '
        'C033). D4 a: passes from about 1840, when Amraal Lambert settled at Naosanabis (modern Leonardville) in alliance with ||Oaseb: a kaptein '
        'ruling the eastern Namaland and the roads to Lake Ngami, a cattle-raiding power beside Jonker Afrikaner (1830-1860) and, under Andreas '
        'Lambert, the master of the trade routes after a victory over a Tswana regiment (about 1884). Evidence tier A (I4 v1.24): first contemporary '
        'record 1840 (the Wesleyan and Rhenish missions; Amraal baptised by Schmelen in 1815). Nominal start: 1814 (Amraal Lambert\'s following entered '
        'Namaland with the missionary Schmelen). Andreas Lambert refused every protection treaty. Ends when Leutwein\'s Schutztruppe defeated him at '
        'Naosanabis (6 March 1894), executed him two days later and installed his brother Eduard, who signed a protection treaty (V1; WorldStatesmen: '
        'German protectorate 20 March 1894). Nominal end: 1896 (Eduard Lambert fell at Gobabis in the rising of 1896 and the clan "ceased to exist '
        'as a unit"). No article of its own in enwiki (S312a).',
        '凯考安（考阿斯纳马，兰伯特家族与弗莱尔穆伊斯氏族）首领国，依I1—I4及S322 R4 a之解读检验（S335 C033）。D4 a：自约1840年通过：时安拉尔·兰伯特与||奥塞布结盟定居瑙萨纳比斯（今伦纳德维尔）：'
        '首领统治纳马兰东部及通往恩加米湖之路，与约恩克·阿非利卡内尔并为劫牛之强权（1830—1860年）；在安德烈亚斯·兰伯特治下，约1884年胜茨瓦纳一团后控制商路。证据等级A（I4 v1.24）：最早同时代记载为'
        '1840年（卫斯理宗与莱茵传道会；安拉尔于1815年受施梅伦施洗）。名义起始：1814年（安拉尔·兰伯特之部众随传教士施梅伦进入纳马兰）。安德烈亚斯·兰伯特拒签一切保护条约。止于洛伊特魏因之保护军'
        '于瑙萨纳比斯击败之（1894年3月6日），两日后将其处决，立其弟爱德华，后者签订保护条约（V1；WorldStatesmen：1894年3月20日起为德国保护地）。名义终止：1896年（爱德华·兰伯特于1896年起事中殁于'
        '戈巴比斯，该氏族“不复作为一个整体存在”）。英文维基无专条（S312a）。')],
    [P(1840, 1894, 'Naosanabis and Gobabis', '瑙萨纳比斯与戈巴比斯',
       'From the settlement at Naosanabis (about 1840): the raids with Jonker Afrikaner, the move to Gobabis (1856), the smallpox and lung-sickness of '
       'the 1860s and Amraal\'s death (1864), Andreas Lambert\'s revival of the clan, the trade routes to Ngamiland and the arms for Witbooi, until '
       'Leutwein\'s attack and the execution of Andreas (March 1894).', '自定居瑙萨纳比斯（约1840年）起：与约恩克·阿非利卡内尔之劫掠，迁戈巴比斯（1856年），19世纪60年代之天花与牛肺疫及安拉尔之卒'
       '（1864年），安德烈亚斯·兰伯特振兴氏族，通往恩加米兰之商路与供给维特博伊之武器，至洛伊特魏因之进攻与安德烈亚斯被处决（1894年3月）止。')], KKSRC)

RNSRC = X2(W, NMW, WNT, DEW, KDC)
RED = NEW(dict(evidence_tier='A', name_en='Red Nation Captaincy of Hoachanas', name_zh='霍阿哈纳斯红族首领国', founder_en='‡Hâb', founder_zh='‡哈布',
               present_day_codes='NAM', enwiki='', wikidata=''),
    [SPAN(1840, 1889, CA, YR, DP, RNSRC,
        'The captaincy of the Khai||khaun (Red Nation) at Hoachanas, the senior Nama group, tested on I1-I4 and on the S322 R4 a reading (S335 C033). '
        'D5 a: passes from about 1840, the accession of ||Oaseb !Na-khomab, the first chief in records of his time (the missionaries and travellers; '
        'his treaties with Jonker Afrikaner, ratified at Hoachanas on 9 January 1858 by 13 Nama chiefs, Dierks): a kaptein ruling central Namaland, '
        'with his own wars against the Afrikaners (1850s) and the Witbooi (1864-1867). Evidence tier A (I4 v1.24): first contemporary record 1840s. '
        'Traditional (nominal) start: 1695 (|Hâb, who "unified most of the Nama clans at the end of the 17th century", enwiki; the earlier chiefs are '
        'known from the oral list only, S49 rule 2). The dates of Barnabas (1867-1878) and Petrus (1878-1880) follow WorldStatesmen and Dierks (enwiki: '
        '1867-1871, 1871-1880). Manasse !Noreseb (from 1880) signed a German protection treaty (2 September 1885) that "did not help". Ends when '
        'Hendrik Witbooi broke the Red Nation, installed the rival chief Fritz Lazarus ||Oaseb at Hoachanas and drove Manasse to Maharero\'s protection '
        'at Seeis (about 1889; V1); certainty disputed (the year is not fixed in the sources read). Nominal end: 1905 (Manasse returned to Hoachanas '
        'under German rule in 1895 and fell in the war of 1904-1905). The article "Red Nation (Namibia)" covers the clan, so no enwiki (S312a).',
        '霍阿哈纳斯之凯考恩（红族）首领国，纳马之长支，依I1—I4及S322 R4 a之解读检验（S335 C033）。D5 a：自约1840年||奥塞布·!纳霍马布继位起通过，其为首位见于同时代记载之酋长（传教士与旅行者；'
        '其与约恩克·阿非利卡内尔之约，1858年1月9日由13位纳马酋长于霍阿哈纳斯批准，迪尔克斯）：首领统治纳马兰中部，自与阿非利卡内尔人（19世纪50年代）及维特博伊人（1864—1867年）交战。证据等级A'
        '（I4 v1.24）：最早同时代记载为19世纪40年代。传统（名义）起始：1695年（|哈布，“于17世纪末统一大多数纳马氏族”，英文维基；此前诸酋长仅见于口传名单，S49第2条）。巴拿巴（1867—1878年）与'
        '彼得鲁斯（1878—1880年）之年代从WorldStatesmen与迪尔克斯（英文维基作1867—1871、1871—1880年）。马纳塞·!诺雷塞布（1880年起）签德国保护条约（1885年9月2日），然“无济于事”。止于亨德里克·维特博伊'
        '击破红族，于霍阿哈纳斯扶立对立酋长弗里茨·拉扎鲁斯·||奥塞布，迫马纳塞往塞伊斯投靠马哈雷罗（约1889年；V1）；可信度有争议（所读资料未定其年）。名义终止：1905年（马纳塞于1895年在德国统治下返回'
        '霍阿哈纳斯，殁于1904—1905年之战）。英文维基“Red Nation (Namibia)”为氏族条目，故不设enwiki（S312a）。')],
    [P(1840, 1889, 'The Red Nation at Hoachanas', '霍阿哈纳斯之红族',
       'From ||Oaseb\'s accession (about 1840): the alliance with Amraal Lambert, the rivalry with Jonker Afrikaner and the Peace of Hoachanas (1858), '
       'the war on the Witbooi (1864-1867) and ||Oaseb\'s death (1867), Barnabas and Petrus, the war of 1880 in which Petrus fell, Manasse !Noreseb and '
       'the German treaty (1885), until the Witbooi conquest of Hoachanas (about 1889).', '自||奥塞布继位（约1840年）起：与安拉尔·兰伯特结盟，与约恩克·阿非利卡内尔之争及霍阿哈纳斯和约'
       '（1858年），对维特博伊之战（1864—1867年）与||奥塞布之卒（1867年），巴拿巴与彼得鲁斯，1880年之战彼得鲁斯阵亡，马纳塞·!诺雷塞布与德国条约（1885年），至维特博伊攻取霍阿哈纳斯（约1889年）止。')], RNSRC)

RBSRC = X2(W, RBW, WNT, DEW, KDC)
REH = NEW(dict(evidence_tier='A', name_en='Baster Captaincy of Rehoboth', name_zh='雷霍博特巴斯特首领国', founder_en='Hermanus van Wyk', founder_zh='赫曼努斯·范维克',
               present_day_codes='NAM', enwiki='', wikidata=''),
    [SPAN(1870, 1893, XA, YR, PB, RBSRC,
        'The Rehoboth Basters under their kaptein and raad, tested on I1-I4 and on the S322 R4 a reading (S335 C033; no minimum size, as the Griqua '
        'captaincies under R2 a). D6 a: passes from October 1870, when they settled at Rehoboth on land Abraham Swartbooi let them have for eight '
        'horses and a horse a year (a rent, not vassalage): their own constitution, the Paternal Laws (Vaderlike Wette, 1872), courts and commando, '
        '800 people in 1876, wars with the Herero (1880-1882) and their Nama allies. Evidence tier A (I4 v1.24): first contemporary record 1870 (the '
        'Rhenish mission and the Paternal Laws). Nominal start: 1868 (the trek from De Tuin under Hermanus van Wyk). The "Treaty of Protection and '
        'Friendship" with Germany (15 September 1885) left them their land; it was first acted on in 1893, when Baster men under Hans Diergaardt '
        'fought under von François at Hornkranz (11 May 1893) and German troops took the Baster waterholes of Gurumanas and Tsebris (October 1893; '
        'Dierks; S322 R4 a); certainty probable. D6 b: end 1905. Nominal end: 1905 (Hermanus van Wyk kaptein under German protection until his death; '
        'Germany approved no successor and set up the Basterrat). The article "Basters" covers the people, so no enwiki (S312a).',
        '雷霍博特巴斯特人在其首领与议会治下，依I1—I4及S322 R4 a之解读检验（S335 C033；如R2 a下之格里夸首领国，无规模下限）。D6 a：自1870年10月通过：时其定居雷霍博特，亚伯拉罕·斯瓦特博伊以八匹马'
        '及每年一匹马之代价许其居住（为租金而非藩属）：自有宪法《父辈之法》（1872年）、法庭与民兵，1876年有800人，与赫雷罗人（1880—1882年）及其纳马盟友交战。证据等级A（I4 v1.24）：最早同时代记载为'
        '1870年（莱茵传道会与《父辈之法》）。名义起始：1868年（赫曼努斯·范维克率众自德泰因迁徙）。与德国之“保护与友好条约”（1885年9月15日）保留其土地；其首次施行在1893年：汉斯·迪尔哈特所率巴斯特人'
        '于霍恩克兰茨随冯·弗朗索瓦作战（1893年5月11日），德军占巴斯特人之古鲁马纳斯与采布里斯水源（1893年10月；迪尔克斯；S322 R4 a）；可信度为可能。D6 b：止于1905年。名义终止：1905年（赫曼努斯·范维克'
        '于德国保护下任首领至卒；德方未准继任者，另设巴斯特议会）。英文维基“Basters”为民族条目，故不设enwiki（S312a）。')],
    [P(1870, 1893, 'Hermanus van Wyk\'s Rehoboth', '赫曼努斯·范维克之雷霍博特',
       'From the settlement of October 1870: the Paternal Laws (1872), the flocks and the option on the land, the Herero war of 1880-1882 and the Nama '
       'raid of 1882, the German treaty (1885), the Witbooi war, until the Basters fought beside the Schutztruppe (1893).', '自1870年10月定居起：《父辈之法》（1872年），畜群与购地之约，1880—1882年'
       '赫雷罗战争与1882年纳马人之袭，德国条约（1885年），维特博伊战争，至巴斯特人随保护军作战（1893年）止。')], RBSRC)

ONSRC = X2(W, OVW, WNT, KDC, IND)
OND = NEW(dict(evidence_tier='A', name_en='Kingdom of Ondonga', name_zh='翁东加王国', founder_en='', founder_zh='',
               present_day_codes='NAM', enwiki='Ondonga', wikidata='Q7092216'),
    [SPAN(1820, 1915, CA, XA, PB, ONSRC,
        'The kingdom of the Aandonga, the easternmost of the Ovambo floodplain kingdoms, under an omukwaniilwa chosen within two matrilineal lines with '
        'a council, tested on I4 and V1-V3 (S335 C026; about 12 kingdoms, under the F1 threshold). D8 a: passes from about 1820, the accession of '
        'Nangolo dAmutenya, the first king in a record of his time: Galton and Andersson met "Nangoro, the king of the Ovampo" (1851) and Hahn '
        'approached him (1857); his successors received the Finnish mission (1870). Evidence tier A (I4 v1.24): first contemporary record 1851 '
        '(Galton). Traditional (nominal) start: 1650 (Nembulungu lyaNgwendha, the first king of the oral list, WorldStatesmen; the kings before Nangolo '
        'are known from the list only, S49 rule 2; D8 b). Kambonde kaMpingana sold the Grootfontein country to Jordan (1885, Upingtonia, X1511) and '
        'favoured a German protectorate (1898), which Germany never acted on north of the Etosha; Nehale held eastern Ondonga apart (1885-1908, X1512). '
        'Ends with the South African occupation of Ovamboland and the Resident Commissioner (1915; Pritchard\'s tour of October 1915). Nominal end: '
        'none (the kings reigned on under South African rule, stripped of their authority in 1917, and the kingship continues as a traditional authority).',
        '奥万博泛滥平原诸王国中最东之阿东加人王国，由奥穆夸尼尔瓦自两母系中择立并偕议会统治，依I4与V1—V3检验（S335 C026；约12国，低于F1门槛）。D8 a：自约1820年通过，即首位见于同时代记载之王'
        '纳恩戈洛·达穆滕亚继位：高尔顿与安德松会见“奥万博之王纳恩戈罗”（1851年），哈恩曾往访之（1857年）；其继承者接纳芬兰传道会（1870年）。证据等级A（I4 v1.24）：最早同时代记载为1851年（高尔顿）。'
        '传统（名义）起始：1650年（口传名单首王嫩布伦古·利亚恩圭恩达，WorldStatesmen；纳恩戈洛以前诸王仅见于名单，S49第2条；D8 b）。坎邦德·卡姆平加纳将格鲁特方丹之地售与乔丹（1885年，乌平顿尼亚，'
        'X1511），并赞同德国保护（1898年），然德国在埃托沙以北从未施行；内哈莱另据东翁东加（1885—1908年，X1512）。止于南非占领奥万博兰并设驻扎专员（1915年；普里查德1915年10月之巡视）。名义终止：无'
        '（诸王于南非统治下续位，1917年被剥夺权力，王位作为传统权威延续至今）。')],
    [P(1820, 1884, 'Nangolo and his successors', '纳恩戈洛及其继承者',
       'From Nangolo dAmutenya\'s accession (about 1820): the visits of Galton and Andersson (1851) and Hahn (1857), Nangolo\'s death (1857), Shikongo\'s '
       'seizure of the throne with Afrikaner help (1859), the trade with the Otjimbingwe merchants, the Finnish mission at Olukonda (1870), Kambonde I '
       'and Iitana, until Iitana\'s death (26 September 1884).', '自纳恩戈洛·达穆滕亚继位（约1820年）起：高尔顿与安德松（1851年）及哈恩（1857年）之访，纳恩戈洛之卒（1857年），希孔戈借阿非利卡内尔人之助'
       '夺位（1859年），与奥奇姆宾圭商人之贸易，芬兰传道会于奥卢孔达（1870年），坎邦德一世与伊塔纳，至伊塔纳之卒（1884年9月26日）止。'),
     P(1884, 1915, 'The divided kingdom', '分裂之王国',
       'From Kambonde kaMpingana\'s accession: Nehale\'s eastern kingdom (1885-1908), the Upingtonia sale and Jordan\'s killing (1885-1886), the German '
       'post at Namutoni and Nehale\'s attack on it (28 January 1904), the reunion under Kambonde (1908), Kambonde III and Martin Nambala, the famine of '
       '1915, until the South African occupation (1915).', '自坎邦德·卡姆平加纳继位起：内哈莱之东部王国（1885—1908年），乌平顿尼亚之售地与乔丹被杀（1885—1886年），德国纳穆托尼哨所与内哈莱之袭击'
       '（1904年1月28日），坎邦德复统一（1908年），坎邦德三世与马丁·南巴拉，1915年饥荒，至南非占领（1915年）止。')], ONSRC)

KWSRC = X2(W, OVW, WNT, KDC, IND)
KWA = NEW(dict(evidence_tier='A', name_en='Kingdom of Uukwanyama', name_zh='乌夸尼亚马王国', founder_en='', founder_zh='',
               present_day_codes='AGO;NAM', enwiki='Oukwanyama', wikidata='Q7903544'),
    [SPAN(1862, 1917, YR, XA, PB, KWSRC,
        'The largest Ovambo kingdom, astride the later border of Angola and South West Africa, under an ohamba, tested on I4 and V1-V3 (S335 C026). '
        'D8 a: passes from 1862, the accession of Mweshipandeka sha Shaningika, the first king in a record of his time (Eriksson\'s visit to Ondjiva, '
        '1870-1871; the Finnish missionary Tolonen, 1871). Evidence tier A (I4 v1.24): first contemporary record 1870 (Eriksson). Traditional (nominal) '
        'start: c. 1550 (WorldStatesmen; the oral list, with Haimbili yaHaufiku c. 1811-1858 and his two short-lived successors, S49 rule 2; D8 b). '
        'The Berlin settlement split the kingdom between Portugal and Germany (1886), neither of which ruled it; Uukwanyama and the Ombadja defeated '
        'the Portuguese on the Cunene (25 September 1904). After the Portuguese victory at Mongua (August 1915) Mandume moved his capital south to '
        'Oihole and signed a protection treaty with South Africa (September 1915), whose conditions he defied, raiding into Angola. Ends when South '
        'African forces killed Mandume (6 February 1917) and the kingship was abolished; it was not revived until 1998, so no later end is recorded.',
        '最大之奥万博王国，跨后来安哥拉与西南非洲之边界，由奥汉巴统治，依I4与V1—V3检验（S335 C026）。D8 a：自1862年通过，即首位见于同时代记载之王姆韦希潘德卡·沙·沙宁吉卡继位（埃里克松访翁吉瓦，'
        '1870—1871年；芬兰传教士托洛宁，1871年）。证据等级A（I4 v1.24）：最早同时代记载为1870年（埃里克松）。传统（名义）起始：约1550年（WorldStatesmen；口传名单，含约1811—1858年之海姆比利·亚豪菲库'
        '及其两位短祚继承者，S49第2条；D8 b）。柏林之划分将其王国分属葡萄牙与德国（1886年），然二者皆未统治之；乌夸尼亚马与翁巴贾人于库内内河击败葡军（1904年9月25日）。葡军于蒙瓜获胜（1915年8月）后，'
        '曼杜梅南迁其都于奥伊霍莱，与南非签保护条约（1915年9月），然违抗其条件，袭入安哥拉。止于南非军队击杀曼杜梅（1917年2月6日）、王位被废；王位至1998年方恢复，故不另记其后之终止。')],
    [P(1862, 1904, 'Mweshipandeka and Weyulu', '姆韦希潘德卡与韦尤卢',
       'From Mweshipandeka\'s accession (1862): the traders\' guns and the raids, the Finnish and Rhenish missions (1871, 1891), the Portuguese advance '
       'into the Kunene valley and the boundary of 1886, Namadi and Weyulu, until the battle of the Cunene (1904).', '自姆韦希潘德卡继位（1862年）起：商人之枪支与劫掠，芬兰与莱茵传道会（1871、1891年），'
       '葡萄牙推进库内内河谷与1886年之边界，纳马迪与韦尤卢，至库内内河之战（1904年）止。'),
     P(1904, 1917, 'The Portuguese wars and Mandume', '葡萄牙战争与曼杜梅',
       'From the defeat of the Portuguese on the Cunene (25 September 1904): Nande\'s reign, Mandume\'s reforms (1911), the German and Portuguese '
       'rivalry, the famine and the war of 1915, the move to Oihole and the South African treaty, until Mandume\'s death (6 February 1917).',
       '自库内内河击败葡军（1904年9月25日）起：南德之治，曼杜梅之改革（1911年），德葡之争，1915年之饥荒与战争，迁都奥伊霍莱与南非条约，至曼杜梅之死（1917年2月6日）止。')], KWSRC)

NGSRC = X2(W, OVW, WNT, KDC, IND)
NGA = NEW(dict(evidence_tier='A', name_en='Kingdom of Ongandjera', name_zh='翁甘杰拉王国', founder_en='', founder_zh='',
               present_day_codes='NAM', enwiki='Ongandjera', wikidata='Q3352721'),
    [SPAN(1862, 1915, YR, XA, PB, NGSRC,
        'The Ovambo kingdom of Okahao, tested on I4 and V1-V3 (S335 C026). D8 a: passes from 1862, the accession of Tsheya tshUutshona, the first king '
        'in a record of his time (the Finnish mission at Okahao, 30 April 1870, which left in 1873 over differences with the king, Dierks). Evidence '
        'tier A (I4 v1.24): first contemporary record 1870 (the Finnish mission). Traditional (nominal) start: 17th century (sixteen earlier kings in '
        'the oral list, "Earlier Ongandjera kings cannot be precisely dated", Dierks; S49 rule 2; D8 b). Ends with the South African occupation of '
        'Ovamboland (1915). Nominal end: none (Tshaanika tsha Natshilongo reigned on to 1930, stripped of his authority in 1917; the kingship continues '
        'as a traditional authority).',
        '奥卡哈奥之奥万博王国，依I4与V1—V3检验（S335 C026）。D8 a：自1862年通过，即首位见于同时代记载之王切亚·奇乌乔纳继位（芬兰传道会于1870年4月30日至奥卡哈奥，1873年因与王不和而去，迪尔克斯）。'
        '证据等级A（I4 v1.24）：最早同时代记载为1870年（芬兰传道会）。传统（名义）起始：17世纪（口传名单中此前有十六王，“早期翁甘杰拉诸王无法确切断代”，迪尔克斯；S49第2条；D8 b）。止于南非占领奥万博兰'
        '（1915年）。名义终止：无（查尼卡·查·纳奇隆戈续位至1930年，1917年被剥夺权力；王位作为传统权威延续）。')],
    [P(1862, 1915, 'The kings of Okahao', '奥卡哈奥诸王',
       'From Tsheya\'s accession (1862): the Finnish mission (1870-1873), Iiyambo yIileka (1878), Tshaanika tsha Natshilongo (1887) and the Rhenish '
       'missionaries stopped by Uukwambi (1890), until the South African occupation (1915).', '自切亚继位（1862年）起：芬兰传道会（1870—1873年），伊扬博·伊莱卡（1878年），查尼卡·查·纳奇隆戈'
       '（1887年）与为乌夸姆比所阻之莱茵传教士（1890年），至南非占领（1915年）止。')], NGSRC)

KBSRC = X2(W, OVW, WNT, KDC, IND)
KMB = NEW(dict(evidence_tier='A', name_en='Kingdom of Uukwambi', name_zh='乌夸姆比王国', founder_en='', founder_zh='',
               present_day_codes='NAM', enwiki='Uukwambi', wikidata='Q7903541'),
    [SPAN(1863, 1915, YR, XA, PB, KBSRC,
        'The Ovambo kingdom of Elim and Onatshiku, tested on I4 and V1-V3 (S335 C026). D8 a: passes from 1863, the accession of Nuyoma, the first king '
        'in a record of his time ("King Nuyoma of the Uukwambi area makes first contacts with European traders and hunters", Green, 1866, Dierks). '
        'Evidence tier A (I4 v1.24): first contemporary record 1866 (Green). Traditional (nominal) start: 17th century (the oral list from Nakwedhi, '
        'with Mukwambi d. 1750, WorldStatesmen; S49 rule 2; D8 b). Ends with the South African occupation of Ovamboland (1915). Nominal end: 1932 '
        '(Iipumbu ya Tshilongo refused the administration\'s taxes and labour demands until South African forces bombed his homestead and exiled him; '
        'the kingship was left vacant).',
        '埃利姆与奥纳奇库之奥万博王国，依I4与V1—V3检验（S335 C026）。D8 a：自1863年通过，即首位见于同时代记载之王努约马继位（“乌夸姆比之努约马王初与欧洲商人及猎人接触”，格林，1866年，迪尔克斯）。'
        '证据等级A（I4 v1.24）：最早同时代记载为1866年（格林）。传统（名义）起始：17世纪（自纳奎迪起之口传名单，含卒于1750年之穆夸姆比，WorldStatesmen；S49第2条；D8 b）。止于南非占领奥万博兰'
        '（1915年）。名义终止：1932年（伊普姆布·亚·奇隆戈拒交行政当局之税与劳役，至南非军队轰炸其宅院并将其流放；王位空缺）。')],
    [P(1863, 1915, 'Nuyoma, Negumbo and Iipumbu', '努约马、内贡博与伊普姆布',
       'From Nuyoma\'s accession (1863): the first traders (1866), the Finnish mission and its withdrawal (1870-1873), Negumbo lya Kandenge (1875), '
       'Iipumbu ya Tshilongo (1907) and his closed frontier, until the South African occupation (1915).', '自努约马继位（1863年）起：首批商人（1866年），芬兰传道会及其撤离（1870—1873年），'
       '内贡博·利亚·坎登格（1875年），伊普姆布·亚·奇隆戈（1907年）及其封闭之边界，至南非占领（1915年）止。')], KBSRC)

KLSRC = X2(W, OVW, WNT, KDC, IND)
KLU = NEW(dict(evidence_tier='A', name_en='Kingdom of Uukwaluudhi', name_zh='乌夸卢迪王国', founder_en='', founder_zh='',
               present_day_codes='NAM', enwiki='Uukwaluudhi', wikidata='Q7903539'),
    [SPAN(1850, 1915, CA, XA, PB, KLSRC,
        'The Ovambo kingdom of Tsandi, tested on I4 and V1-V3 (S335 C026). D8 a: passes from about 1850, the accession of Shikongo shIipinge, the first '
        'king in a record of his time (Green "reaches the Kunene River from the south after having visited the Uukwaluudhi King Shikongo shIipinge", '
        '19 February 1866, Dierks). Evidence tier A (I4 v1.24): first contemporary record 1866 (Green). Traditional (nominal) start: 18th century '
        '(seven earlier kings in the oral list, undated, WorldStatesmen; S49 rule 2; D8 b). Ends with the South African occupation of Ovamboland '
        '(1915). Nominal end: none (Mwaala gwa Nashilongo reigned on to 1959, stripped of his authority in 1917; the kingship continues as a '
        'traditional authority).',
        '灿迪之奥万博王国，依I4与V1—V3检验（S335 C026）。D8 a：自约1850年通过，即首位见于同时代记载之王希孔戈·希平格继位（格林“访乌夸卢迪王希孔戈·希平格后自南抵库内内河”，1866年2月19日，迪尔克斯）。'
        '证据等级A（I4 v1.24）：最早同时代记载为1866年（格林）。传统（名义）起始：18世纪（口传名单中此前有七王，未断代，WorldStatesmen；S49第2条；D8 b）。止于南非占领奥万博兰（1915年）。名义终止：无'
        '（姆瓦拉·瓜·纳希隆戈续位至1959年，1917年被剥夺权力；王位作为传统权威延续）。')],
    [P(1850, 1915, 'Shikongo shIipinge and his successors', '希孔戈·希平格及其继承者',
       'From Shikongo shIipinge\'s accession (about 1850): the hunters and traders from Damaraland (1866), the long reign to 1902, Niilenga, Iita and '
       'Mwaala, until the South African occupation (1915).', '自希孔戈·希平格继位（约1850年）起：来自达马拉兰之猎人与商人（1866年），至1902年之长期统治，尼伦加、伊塔与姆瓦拉，至南非占领（1915年）止。')], KLSRC)

NEWP = [AFR, HER, WIT, KAI, RED, REH, OND, KWA, NGA, KMB, KLU]
assert NEWP == [f'P0{n}' for n in range(2399, 2410)], NEWP
SRC = {AFR: AFSRC, HER: HRSRC, WIT: WBSRC, KAI: KKSRC, RED: RNSRC, REH: RBSRC, OND: ONSRC, KWA: KWSRC, NGA: NGSRC, KMB: KBSRC, KLU: KLSRC}

# ------------------------------------------------------------------ 2. RULERS (a source on every row)
N_ADD = 0
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=XA, ep=XA, role='monarch', acting=F, **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
KP, PC, OMK, OHB = 'title.kaptyn', 'title.paramount_chief', 'title.omukwaniilwa', 'title.ohamba'

# --- Afrikaner: WorldStatesmen ("Aich-Ai") against enwiki and dewiki
add(AFR, 'Jonker Afrikaner', '约恩克·阿非利卡内尔', 1823, 1861, CT, 'Kaptein from his father\'s death (18 August 1823) to his own (18 August 1861), having named his eldest son '
    'his successor (WorldStatesmen; enwiki; dewiki)', '自其父卒（1823年8月18日）至己卒（1861年8月18日）任首领，生前立长子为继（WorldStatesmen；英文维基；德文维基）', KP,
    alt_name_en='|Hara-mûb', alt_name_zh='|哈拉穆布')
add(AFR, 'Christian Afrikaner', '克里斯蒂安·阿非利卡内尔', 1861, 1863, CT, 'Kaptein from August 1861; killed attacking Maharero at Otjimbingwe (15 June 1863)', '1861年8月起任首领；'
    '进攻奥奇姆宾圭之马哈雷罗时阵亡（1863年6月15日）', KP)
add(AFR, 'Jan Jonker Afrikaner', '扬·约恩克·阿非利卡内尔', 1863, 1870, CT, 'Kaptein from August 1863 (WorldStatesmen), with Maharero\'s support; this row to the Peace of Okahandja (1870), '
    'after which he was a sub-chief under Maharero; died 10 August 1889', '1863年8月起任首领（WorldStatesmen），得马哈雷罗支持；本行至奥卡汉贾和约（1870年），此后为马哈雷罗属下之副酋长；'
    '卒于1889年8月10日', KP, ep=YR, alt_name_en='|Haramumab', alt_name_zh='|哈拉穆马布')
# --- Herero: WorldStatesmen against enwiki and dewiki
add(HER, 'Maharero', '马哈雷罗', 1863, 1890, CT, 'Elected commander-in-chief of the Herero clans (15 June 1863), later paramount chief, to his death at Okahandja (7 October '
    '1890); WorldStatesmen dates his chieftaincy from his father\'s death (December 1861)', '1863年6月15日被推举为赫雷罗各氏族之总指挥，后为最高酋长，至卒于奥卡汉贾（1890年10月7日）；'
    'WorldStatesmen自其父卒（1861年12月）起算其酋长任期', PC, alt_name_en='Maharero ua Tjamuaha', alt_name_zh='马哈雷罗·瓦·贾穆阿哈')
add(HER, 'Samuel Maharero', '塞缪尔·马哈雷罗', 1890, 1894, PB, 'Claimant from his father\'s death (October 1890), recognised by von François against Nikodemus Kavikunua and '
    'Riarua; this row to Leutwein\'s intervention (June 1894); paramount chief under German protection to 1904, in exile to his death (14 March 1923); '
    'enwiki dates his assumption to 1892', '自其父卒（1890年10月）为继承人，冯·弗朗索瓦认可之以抗尼科德穆斯·卡维库努阿与里亚鲁阿；本行至洛伊特魏因之干预（1894年6月）；其后于德国保护下任最高酋长'
    '至1904年，流亡至卒（1923年3月14日）；英文维基记其继位于1892年', PC)
# --- Witbooi: WorldStatesmen against enwiki and dewiki
add(WIT, 'Kido Witbooi', '基多·维特博伊', 1863, 1875, CT, 'Kaptein of the |Khowesin from 1805; this row from the settlement at Gibeon (1863) to his death (31 December 1875); '
    'his son Moses led in practice from 1870', '自1805年任|霍韦辛首领；本行自定居吉贝翁（1863年）至其卒（1875年12月31日）；其子摩西自1870年实际主事', KP,
    alt_name_en='Cupido Witbooi', alt_name_zh='丘比多·维特博伊')
add(WIT, 'Moses Witbooi', '摩西·维特博伊', 1875, 1887, CT, 'Kaptein from 31 December 1875, deposed by Paul Visser late in 1887 and executed (22 February 1888)', '1875年12月31日起任首领，'
    '1887年末为保罗·菲塞尔所废并被处死（1888年2月22日）', KP, ep=YR)
add(WIT, 'Paul Visser', '保罗·菲塞尔', 1887, 1888, PB, 'Seized the captaincy from his father-in-law Moses (late 1887) with the backing of Manasse !Noreseb and other Nama leaders, '
    'moved the seat to Hornkranz; killed by Hendrik Witbooi (12 July 1888) (dewiki; Dierks)', '得马纳塞·!诺雷塞布等纳马首领支持，自其岳父摩西手中夺取首领之位（1887年末），迁驻地于霍恩克兰茨；'
    '为亨德里克·维特博伊所杀（1888年7月12日）（德文维基；迪尔克斯）', KP, sp=YR)
add(WIT, 'Hendrik Witbooi', '亨德里克·维特博伊', 1888, 1894, CT, 'Kaptein from July 1888 (WorldStatesmen: from his father\'s death, 22 February 1888); this row to the Naukluft '
    'treaty (15 September 1894); kaptein under the treaty to October 1904; fell at Fahlgras (29 October 1905)', '1888年7月起任首领（WorldStatesmen自其父卒即1888年2月22日起算）；本行至瑙克卢夫特'
    '条约（1894年9月15日）；依约任首领至1904年10月；殁于法尔赫拉斯（1905年10月29日）', KP, alt_name_en='!Nanseb |Gabemab', alt_name_zh='!南塞布·|加贝马布')
# --- Kai|khauan: WorldStatesmen ("Gei-Khauan") against enwiki
add(KAI, 'Amraal Lambert', '安拉尔·兰伯特', 1840, 1864, CT, 'Kaptein from 1814 (WorldStatesmen); this row from the settlement at Naosanabis (about 1840) to his death of smallpox at '
    'Gobabis (13 February 1864)', '自1814年任首领（WorldStatesmen）；本行自定居瑙萨纳比斯（约1840年）至于戈巴比斯死于天花（1864年2月13日）', KP, sp=CA, alt_name_en='‡Gai|nub', alt_name_zh='‡盖|努布')
add(KAI, 'Andreas Lambert', '安德烈亚斯·兰伯特', 1864, 1894, PB, 'Kaptein after his grandfather Amraal (1864, enwiki and dewiki; WorldStatesmen puts Lambert Lambert 1865-1868 '
    'between them, not entered for want of a second source) to his defeat at Naosanabis (6 March 1894); executed 8 March 1894', '继其祖父安拉尔任首领（1864年，英文与德文维基；WorldStatesmen于二人'
    '之间列兰伯特·兰伯特1865—1868年，因无第二来源不录），至瑙萨纳比斯之败（1894年3月6日）；1894年3月8日被处决', KP, alt_name_en='!Nanib', alt_name_zh='!纳尼布')
# --- Red Nation: WorldStatesmen and Dierks against enwiki
add(RED, '||Oaseb !Na-khomab', '||奥塞布·!纳霍马布', 1840, 1867, PB, 'Kaptein about 1840 to his death at Hoachanas (1867) (WorldStatesmen; enwiki; Dierks)', '约1840年至卒于霍阿哈纳斯（1867年）'
    '任首领（WorldStatesmen；英文维基；迪尔克斯）', KP, sp=CA, alt_name_en='Cornelius Oasib', alt_name_zh='科内利乌斯·奥西布')
add(RED, '‡Goraxab ||Oasmab', '‡戈拉沙布·||奥斯马布', 1867, 1878, DP, 'Kaptein 1867 to his death in 1878 (WorldStatesmen; Dierks); enwiki gives 1867-1871', '1867年至1878年卒任首领'
    '（WorldStatesmen；迪尔克斯）；英文维基作1867—1871年', KP, alt_name_en='Barnabas', alt_name_zh='巴拿巴')
add(RED, '|Gôbeb ‡Goraxab', '|戈贝布·‡戈拉沙布', 1878, 1880, DP, 'Kaptein 1878, killed in the war with the Herero (1880; WorldStatesmen to 1881); enwiki gives 1871-1880',
    '1878年任首领，于与赫雷罗之战中被杀（1880年；WorldStatesmen作至1881年）；英文维基作1871—1880年', KP, alt_name_en='Petrus', alt_name_zh='彼得鲁斯')
add(RED, 'Manasse !Noreseb', '马纳塞·!诺雷塞布', 1880, 1889, PB, 'Kaptein from 1880 (WorldStatesmen 1881); this row to his flight to Seeis after the Witbooi conquest (about 1889); '
    'back at Hoachanas from 1895, fell in 1905', '1880年起任首领（WorldStatesmen作1881年）；本行至维特博伊攻取后出奔塞伊斯（约1889年）；1895年起复居霍阿哈纳斯，1905年阵亡', KP, ep=CA,
    alt_name_en='Manasse !Noreseb Gamab', alt_name_zh='马纳塞·!诺雷塞布·加马布')
# --- Rehoboth
add(REH, 'Hermanus van Wyk', '赫曼努斯·范维克', 1870, 1893, CT, 'Kaptein from 1868 (the trek); this row from the settlement at Rehoboth (October 1870) to 1893; kaptein under German '
    'protection to his death (1905) (WorldStatesmen; enwiki)', '自1868年（迁徙）任首领；本行自定居雷霍博特（1870年10月）至1893年；其后于德国保护下任首领至卒（1905年）（WorldStatesmen；英文维基）', KP, ep=YR)
# --- Ondonga: WorldStatesmen against enwiki and Dierks
for en, zh, s, e, cert, sp, ep, nen, nzh in [
        ('Nangolo dAmutenya', '纳恩戈洛·达穆滕亚', 1820, 1857, CT, CA, XA, 'Omukwaniilwa about 1820 to his death (31 July 1857); met by Galton and Andersson (1851)', '约1820年至卒（1857年7月31日）任王；高尔顿与安德松曾会见（1851年）'),
        ('Shipanga shAmukwiita', '希潘加·沙穆奎塔', 1857, 1859, CT, XA, XA, 'Omukwaniilwa 1857, overthrown by his nephew Shikongo with Afrikaner help (1859); died 1862', '1857年任王，为其甥希孔戈借阿非利卡内尔人之助推翻（1859年）；卒于1862年'),
        ('Shikongo sha Kalulu', '希孔戈·沙·卡卢卢', 1859, 1874, CT, XA, XA, 'Omukwaniilwa 1859 to his death (7 December 1874); invited the Finnish mission (1870)', '1859年至卒（1874年12月7日）任王；邀芬兰传道会（1870年）'),
        ('Kambonde I kaNankwaya', '坎邦德一世·卡南夸亚', 1874, 1883, CT, XA, XA, 'Omukwaniilwa 1874 to his death (5 December 1883)', '1874年至卒（1883年12月5日）任王'),
        ('Iitana yaNekwiyu', '伊塔纳·亚内奎尤', 1883, 1884, CT, XA, XA, 'Omukwaniilwa 1883 to his death (26 September 1884)', '1883年至卒（1884年9月26日）任王'),
        ('Kambonde II kaMpingana', '坎邦德二世·卡姆平加纳', 1884, 1909, CT, XA, XA, 'Omukwaniilwa from 27 September 1884 in western Ondonga, of the whole kingdom again after Nehale\'s death (1908), to his own (22 June 1909); Nehale\'s eastern kingdom is recorded (X1512)',
         '1884年9月27日起为西翁东加之王，内哈莱卒（1908年）后复为全国之王，至卒（1909年6月22日）；内哈莱之东部王国另有记录（X1512）'),
        ('Kambonde III kaNgula', '坎邦德三世·卡恩古拉', 1909, 1912, CT, XA, XA, 'Omukwaniilwa 1909 to his death (8 August 1912)', '1909年至卒（1912年8月8日）任王'),
        ('Martin Nambala yaKadhikwa', '马丁·南巴拉·亚卡迪奎', 1912, 1915, CT, XA, XA, 'Omukwaniilwa from 1912; this row to the South African occupation (1915); king under South African rule to his death (August 1942)', '1912年起任王；本行至南非占领（1915年）；其后于南非统治下任王至卒（1942年8月）')]:
    add(OND, en, zh, s, e, cert, nen, nzh, OMK, sp=sp, ep=ep)
# --- Uukwanyama: WorldStatesmen against enwiki
for en, zh, s, e, nen, nzh in [
        ('Mweshipandeka sha Shaningika', '姆韦希潘德卡·沙·沙宁吉卡', 1862, 1882, 'Ohamba 1862 to his death (1882); visited by Eriksson (1870-1871)', '1862年至卒（1882年）任王；埃里克松曾往访（1870—1871年）'),
        ('Namadi ya Mweihanyeka', '纳马迪·亚·姆韦汉耶卡', 1882, 1884, 'Ohamba 1882 to his death (1884)', '1882年至卒（1884年）任王'),
        ('Weyulu ya Hedimbi', '韦尤卢·亚·赫丁比', 1884, 1904, 'Ohamba 1884 to his death (1904); invited the Rhenish mission (1891)', '1884年至卒（1904年）任王；邀莱茵传道会（1891年）'),
        ('Nande ya Hedimbi', '南德·亚·赫丁比', 1904, 1911, 'Ohamba 1904 to his death (5 February 1911)', '1904年至卒（1911年2月5日）任王'),
        ('Mandume ya Ndemufayo', '曼杜梅·亚·恩德穆法约', 1911, 1917, 'Ohamba 1911 to his death in battle with South African forces (6 February 1917)', '1911年至与南非军队交战而死（1917年2月6日）任王')]:
    add(KWA, en, zh, s, e, CT, nen, nzh, OHB, sp=YR if s != 1862 else YR, ep=XA if e == 1917 else YR)
# --- Ongandjera, Uukwambi, Uukwaluudhi: WorldStatesmen against enwiki and Dierks
for pid_, en, zh, s, e, nen, nzh in [
        (NGA, 'Tsheya tshUutshona', '切亚·奇乌乔纳', 1862, 1878, 'Omukwaniilwa 1862 to his death (1878), after Amunyela (1858-1862) and the brief reigns of Ekandjo and Queen Nakashwa (1862)', '1862年至卒（1878年）任王，继阿穆涅拉（1858—1862年）及埃坎乔与娜卡什瓦女王（1862年）之短祚'),
        (NGA, 'Iiyambo yIileka', '伊扬博·伊莱卡', 1878, 1887, 'Omukwaniilwa 1878 to his death (1887)', '1878年至卒（1887年）任王'),
        (NGA, 'Tshaanika tsha Natshilongo', '查尼卡·查·纳奇隆戈', 1887, 1915, 'Omukwaniilwa from 1887; this row to the South African occupation (1915); king to his death (1930)', '1887年起任王；本行至南非占领（1915年）；任王至卒（1930年）'),
        (KMB, 'Nuyoma', '努约马', 1863, 1875, 'Omukwaniilwa 1863 to 1875, after Tshikesho tshEelu (1863); met traders in 1866 (Dierks)', '1863年至1875年任王，继奇凯绍·奇埃卢（1863年）；1866年会见商人（迪尔克斯）'),
        (KMB, 'Negumbo lya Kandenge', '内贡博·利亚·坎登格', 1875, 1907, 'Omukwaniilwa 1875 to his death (1907)', '1875年至卒（1907年）任王'),
        (KMB, 'Iipumbu ya Tshilongo', '伊普姆布·亚·奇隆戈', 1907, 1915, 'Omukwaniilwa from 1907; this row to the South African occupation (1915); deposed by South African forces (1932), died 1959', '1907年起任王；本行至南非占领（1915年）；1932年为南非军队所废，卒于1959年'),
        (KLU, 'Shikongo shIipinge', '希孔戈·希平格', 1850, 1902, 'Omukwaniilwa about 1850 to his death (1902); visited by Green (1866)', '约1850年至卒（1902年）任王；格林曾往访（1866年）'),
        (KLU, 'Niilenga yAmukwa', '尼伦加·亚穆夸', 1902, 1908, 'Omukwaniilwa 1902 to his death (1908)', '1902年至卒（1908年）任王'),
        (KLU, 'Iita ya Nalitoke', '伊塔·亚·纳利托克', 1908, 1909, 'Omukwaniilwa 1908 to his death (1909)', '1908年至卒（1909年）任王'),
        (KLU, 'Mwaala gwa Nashilongo', '姆瓦拉·瓜·纳希隆戈', 1909, 1915, 'Omukwaniilwa from 1909; this row to the South African occupation (1915); king to his death (1959)', '1909年起任王；本行至南非占领（1915年）；任王至卒（1959年）')]:
    add(pid_, en, zh, s, e, PB, nen, nzh, OMK, sp=CA if s == 1850 else YR, ep=XA if e == 1915 else YR)

# ------------------------------------------------------------------ 3. attributes (§7)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
def AF(pid_, attr, val, role, nen, nzh, cert=PB, sp=None, ep=None):
    s_, e_, sp_, ep_ = span1(pid_)
    A(pid_, attr, val, role, s_, e_, nen, nzh, cert=cert, sp=sp_, ep=ep_)
def span1(pid_):
    s_ = d.spans(pid_)[0]
    return int(s_['start']), int(s_['end']), s_['start_precision'], s_['end_precision']
ATR = 'rel.african_traditional'
NAMA_LIKE = [AFR, WIT, KAI, RED]
OVA = [OND, KWA, NGA, KMB, KLU]
for pid_ in NEWP:
    s, e, sp, ep = span1(pid_)
    g_ = ('A kaptein and raad (council) under written laws' if pid_ in NAMA_LIKE + [REH] else
          'A paramount chief over the clan chiefs, with his councillors' if pid_ == HER else
          'A sacred king chosen within the royal matrilineage, with a council of headmen (omalenga)')
    g_zh = ('首领与议会依成文法' if pid_ in NAMA_LIKE + [REH] else '最高酋长统驭诸氏族酋长，偕其参议' if pid_ == HER else '自王族母系中择立之神圣君主，偕头人议会（奥马伦加）')
    A(pid_, 'government_type', 'gov.mon', '', s, e, g_, g_zh, sp=sp, ep=ep)
for pid_ in NAMA_LIKE:
    s, e, sp, ep = span1(pid_)
    AF(pid_, 'language', 'lang.khoekhoe', 'official', 'Khoekhoe (Nama), the people\'s language', '科伊科伊语（纳马语），民众之语言', sp=sp, ep=ep)
    AF(pid_, 'language', 'lang.dutch', 'major', 'Cape Dutch, the language of the Oorlam captains, their letters and laws' if pid_ != RED else 'Cape Dutch, the language of the letters and treaties with the Oorlam and the missions',
      '开普荷兰语，奥尔拉姆首领之语言及其函件与法律' if pid_ != RED else '开普荷兰语，与奥尔拉姆人及传道会往来函件与条约之语言', sp=sp, ep=ep)
    AF(pid_, 'ethnic_group', 'eth.oorlam' if pid_ != RED else 'eth.nama', 'ruling', 'The Oorlam captaincy\'s people' if pid_ != RED else 'The Khai||khaun, the senior Nama clan',
      '奥尔拉姆首领国之民众' if pid_ != RED else '凯考恩，纳马之长支', CT, sp=sp, ep=ep)
for pid_, s, e, val, role, nen, nzh in [
        (AFR, 1823, 1842, 'rel.protestantism', 'official', 'The Wesleyan and London missions\' Christianity, which Jager had adopted (1815)', '卫斯理宗与伦敦传道会之基督教，雅赫尔于1815年皈依'),
        (AFR, 1842, 1870, 'rel.protestantism', 'official', 'Christianity of the Wesleyan and Rhenish missions at Windhoek, unevenly practised', '温得和克卫斯理宗与莱茵传道会之基督教，奉行不一'),
        (AFR, 1842, 1870, 'eth.herero', 'majority', 'Herero and Damara dependants outnumbered the Oorlams (Hahn 1852: 2,000 each against 1,500)', '赫雷罗与达马拉附庸多于奥尔拉姆人（哈恩1852年：各2,000对1,500）'),
        (WIT, 1863, 1894, 'rel.protestantism', 'official', 'The Rhenish mission at Gibeon (Kido baptised 1868); Hendrik Witbooi\'s prophetic Christianity', '吉贝翁之莱茵传道会（基多1868年受洗）；亨德里克·维特博伊之先知式基督教'),
        (KAI, 1840, 1894, 'rel.protestantism', 'official', 'Christianity of the missions (Amraal baptised 1815)', '传道会之基督教（安拉尔1815年受洗）'),
        (RED, 1840, 1889, ATR, 'official', 'Khoekhoe religion beside the missions\' Christianity', '科伊科伊宗教，与传道会之基督教并存'),
        (HER, 1863, 1894, ATR, 'official', 'The ancestral fire (okuruuo) kept by the chiefs; Christianity of the Rhenish mission among some, Samuel baptised 1869', '酋长所守之祖灵圣火（奥库鲁沃）；部分人信莱茵传道会之基督教，塞缪尔1869年受洗'),
        (HER, 1863, 1894, 'lang.herero', 'official', 'Otjiherero', '赫雷罗语', ),
        (HER, 1863, 1894, 'eth.herero', 'ruling', 'The Herero clans of Okahandja and their allies', '奥卡汉贾之赫雷罗诸氏族及其盟友'),
        (REH, 1870, 1893, 'lang.afrikaans', 'official', 'Cape Dutch (Afrikaans), the language of the Paternal Laws', '开普荷兰语（阿非利卡语），《父辈之法》之语言'),
        (REH, 1870, 1893, 'rel.protestantism', 'official', 'The Rhenish mission church at Rehoboth', '雷霍博特之莱茵传道会教会'),
        (REH, 1870, 1893, 'eth.baster', 'ruling', 'The Baster burghers', '巴斯特公民')]:
    sp_ = span1(pid_)
    A(pid_, {'rel': 'religion', 'eth': 'ethnic_group', 'lan': 'language'}[val[:3]], val, role, s, e, nen, nzh,
      sp=sp_[2] if s == sp_[0] else YR, ep=sp_[3] if e == sp_[1] else YR)
for pid_ in OVA:
    s, e, sp, ep = span1(pid_)
    AF(pid_, 'language', 'lang.oshiwambo', 'official', 'Oshiwambo (Kwanyama)' if pid_ == KWA else 'Oshiwambo (Ndonga)' if pid_ == OND else 'Oshiwambo, in its local form',
      '奥希万博语（宽亚马语）' if pid_ == KWA else '奥希万博语（东加语）' if pid_ == OND else '奥希万博语，当地形式', CT, sp=sp, ep=ep)
    AF(pid_, 'religion', ATR, 'official', 'The kings\' sacred office and the ancestral cults; the Finnish and Rhenish missions from 1870 and 1891', '王之神圣职位与祖灵崇拜；芬兰与莱茵传道会自1870与1891年起', sp=sp, ep=ep)
    AF(pid_, 'ethnic_group', 'eth.ovambo', 'ruling', 'The Aandonga' if pid_ == OND else 'The Ovakwanyama' if pid_ == KWA else 'The Ovambo of the kingdom', '阿东加人' if pid_ == OND else '奥瓦宽亚马人' if pid_ == KWA else '该王国之奥万博人', CT, sp=sp, ep=ep)
for pid_, val, s, e, nen, nzh, cert in [
        (AFR, 'place.windhoek', 1842, 1870, 'Windhoek (Klein Windhoek), Jonker\'s seat from about 1840, named by him', '温得和克（小温得和克），约恩克约1840年起之驻地，由其命名', PB),
        (HER, 'place.otjimbingwe', 1863, 1870, 'Otjimbingwe, where Maharero moved in 1863 beside Andersson\'s station', '奥奇姆宾圭，马哈雷罗1863年迁居于安德松商站旁', PB),
        (HER, 'place.okahandja', 1870, 1894, 'Okahandja, the paramount chiefs\' seat', '奥卡汉贾，最高酋长之驻地', CT),
        (WIT, 'place.gibeon_nam', 1863, 1888, 'Gibeon', '吉贝翁', CT),
        (WIT, 'place.hornkranz', 1888, 1893, 'Hornkranz, fortified by Hendrik Witbooi', '霍恩克兰茨，亨德里克·维特博伊所筑之设防驻地', CT),
        (KAI, 'place.naosanabis', 1840, 1856, 'Naosanabis', '瑙萨纳比斯', CT),
        (KAI, 'place.gobabis', 1856, 1894, 'Gobabis (the clan was back at Naosanabis in 1894)', '戈巴比斯（1894年该氏族复居瑙萨纳比斯）', PB),
        (RED, 'place.hoachanas', 1840, 1889, 'Hoachanas', '霍阿哈纳斯', CT),
        (REH, 'place.rehoboth_nam', 1870, 1893, 'Rehoboth', '雷霍博特', CT),
        (OND, 'place.ondangwa', 1820, 1915, 'The Ondangwa area; the royal residence moved with each king (Omandongo under Shikongo, Onayena for Nehale)', '翁丹瓜一带；王之居所随王而迁（希孔戈时在奥曼东戈，内哈莱在奥纳耶纳）', DP),
        (KWA, 'place.ondjiva', 1862, 1915, 'Ondjiva, the royal residence (Mandume moved to Oihole in 1915)', '翁吉瓦，王之居所（1915年曼杜梅迁奥伊霍莱）', PB),
        (NGA, 'place.okahao', 1862, 1915, 'Okahao', '奥卡哈奥', PB),
        (KMB, 'place.elim_nam', 1863, 1915, 'The Elim area (the royal homesteads at Iihanguti and Onatshiku)', '埃利姆一带（王家宅院在伊汉古蒂与奥纳奇库）', DP),
        (KLU, 'place.tsandi', 1850, 1915, 'Tsandi', '灿迪', PB)]:
    sp_ = span1(pid_)
    A(pid_, 'capital', val, 'seat', s, e, nen, nzh, cert=cert, sp=sp_[2] if s == sp_[0] else YR, ep=sp_[3] if e == sp_[1] else YR)

# ------------------------------------------------------------------ 4. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (AFR, 'alternative', 'Afrikaner Orlams', '阿非利卡内尔奥尔拉姆人', 1823, 1870, 'The |Aixa|aen (enwiki "Oorlam people")', '|艾沙|艾恩（英文维基“Oorlam people”）'),
        (AFR, 'historiographic', 'Jonker Afrikaner\'s state', '约恩克·阿非利卡内尔之国', 1823, 1870, '"a de facto state" (enwiki)', '“事实上之国家”（英文维基）'),
        (HER, 'alternative', 'Ovaherero', '奥瓦赫雷罗', 1863, 1894, 'The Herero under the Okahandja chiefs', '奥卡汉贾酋长治下之赫雷罗人'),
        (WIT, 'alternative', 'ǀKhowesin', '|霍韦辛', 1863, 1894, 'The clan name (enwiki)', '氏族名（英文维基）'),
        (WIT, 'alternative', 'Witbooi Nama', '维特博伊纳马', 1863, 1894, 'enwiki', '英文维基'),
        (KAI, 'alternative', 'Khauas Nama', '考阿斯纳马', 1840, 1894, 'enwiki; Dierks', '英文维基；迪尔克斯'),
        (KAI, 'alternative', 'Gei-Khauan', '盖考安', 1840, 1894, 'WorldStatesmen', 'WorldStatesmen'),
        (RED, 'alternative', 'Khaiǁkhaun', '凯考恩', 1840, 1889, 'The clan name, "great defenders" (enwiki)', '氏族名，“伟大之守卫者”（英文维基）'),
        (RED, 'alternative', 'Awa-Khoi', '阿瓦科伊', 1840, 1889, '"Red people" (Vedder; WorldStatesmen)', '“红色之人”（费德；WorldStatesmen）'),
        (REH, 'alternative', 'Rehoboth Gebiet', '雷霍博特地区', 1872, 1893, 'The territory of the Paternal Laws (1872)', '《父辈之法》之领域（1872年）'),
        (OND, 'alternative', 'Ondonga', '翁东加', 1820, 1915, 'enwiki', '英文维基'),
        (KWA, 'alternative', 'Oukwanyama', '奥夸尼亚马', 1862, 1917, 'The Kwanyama form (enwiki); also Kwanyama, Kuanhama', '宽亚马语形式（英文维基）；亦作宽亚马、宽哈马')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 5. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, aen, azh, p, py, pen, pzh, asrc):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method='estimate', area_source=asrc, area_certainty=DP,
                  population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=asrc, population_certainty=DP,
                  note_en=f'Area: about {a:g} thousand km² ({aen}; no Cliopatria layer). Population: about {p:g} million ({pen}; rough estimate).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}；Cliopatria无图层）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=asrc)
NF = ('no figure', '无数字')
MEAS = {
    AFR: [(30, 1830, 'the raiding country of central Namaland', '纳马兰中部之劫掠地域', 0.003, 1830, 'some 300 followers at the trek, growing with the raids', '迁徙时部众约300人，因劫掠而增'),
          (100, 1852, 'central Namibia from Windhoek to Okahandja and the Swakop, with Hereroland claimed', '自温得和克至奥卡汉贾与斯瓦科普河之纳米比亚中部，并主张赫雷罗兰', 0.0055, 1852,
           '1,500 Oorlams, 2,000 Herero and 2,000 Damara (Hahn 1852, enwiki)', '奥尔拉姆人1,500、赫雷罗人2,000、达马拉人2,000（哈恩1852年，英文维基）')],
    HER: [(120, 1870, 'Hereroland from Okahandja and Otjimbingwe to the Waterberg', '自奥卡汉贾、奥奇姆宾圭至瓦特贝格之赫雷罗兰', 0.07, 1870, *NF),
          (150, 1890, 'Hereroland claimed in the treaty of 1885', '1885年条约所主张之赫雷罗兰', 0.08, 1890, 'about 80,000 Herero before 1904 (common estimate)', '1904年前赫雷罗人约8万（通行估计）')],
    WIT: [(20, 1885, 'Gibeon and the Fish River country', '吉贝翁与鱼河地区', 0.004, 1885, 'some 600 men followed Hendrik north in 1885 (dewiki)', '1885年约600人随亨德里克北上（德文维基）')],
    KAI: [(25, 1870, 'eastern Namaland from Naosanabis to Gobabis', '自瑙萨纳比斯至戈巴比斯之纳马兰东部', 0.002, 1870, *NF)],
    RED: [(20, 1860, 'central Namaland around Hoachanas', '霍阿哈纳斯周边之纳马兰中部', 0.003, 1860, *NF)],
    REH: [(10, 1880, 'the Rehoboth country', '雷霍博特地区', 0.002, 1880, '800 in 1876 (enwiki); 3,000-4,000 Basters in 1894 (Dierks)', '1876年800人（英文维基）；1894年巴斯特人3,000—4,000（迪尔克斯）')],
    OND: [(6, 1860, 'the Ondonga floodplain', '翁东加泛滥平原', 0.03, 1860, *NF),
          (8, 1900, 'western and eastern Ondonga', '东西翁东加', 0.04, 1900, 'some 150,000 Ovambo in all about 1900 (common estimate)', '约1900年奥万博人共约15万（通行估计）')],
    KWA: [(15, 1880, 'Uukwanyama on both sides of the later border', '后来边界两侧之乌夸尼亚马', 0.05, 1880, *NF),
          (15, 1910, 'Uukwanyama on both sides of the border', '边界两侧之乌夸尼亚马', 0.06, 1910, 'the largest Ovambo kingdom', '奥万博最大之王国')],
    NGA: [(2, 1890, 'the Ongandjera area', '翁甘杰拉地区', 0.01, 1890, *NF)],
    KMB: [(2.5, 1890, 'the Uukwambi area', '乌夸姆比地区', 0.015, 1890, *NF)],
    KLU: [(2, 1880, 'the Uukwaluudhi area', '乌夸卢迪地区', 0.008, 1880, *NF)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
OURS = set()
for pid_ in NEWP:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), m in zip(rows_, MEAS[pid_]):
        a, ay, aen, azh, p, py, pen, pzh = m[:8]
        assert s <= ay <= e and s <= py <= e, (sid, s, e, ay, py)
        MS(sid, a, ay, aen, azh, p, py, pen, pzh, SRC[pid_])
        OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 6. events (§4a)
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', CT)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
    return EV_IDS[-1]
ev('Christmas peace of Okahandja (1842)', '奥卡汉贾圣诞和约（1842年）', 'evt.treaty', 1842, 1842, [(AFR, 'party', PH_)],
   'Jonker Afrikaner made peace with the Herero chiefs Tjamuaha and Kahitjene (24 December 1842); both moved to Windhoek and Maharero grew up there as a commander under '
   'Jonker (dewiki).', '约恩克·阿非利卡内尔与赫雷罗酋长贾穆阿哈及卡希切内媾和（1842年12月24日）；二人迁居温得和克，马哈雷罗在彼成长为约恩克属下之指挥（德文维基）。', SRC[AFR], certainty=PB)
ev('Peace of Hoachanas (1858)', '霍阿哈纳斯和约（1858年）', 'evt.treaty', 1858, 1858, [(AFR, 'party', ''), (RED, 'party', ''), (KAI, 'party', '')],
   'The treaty between Jonker Afrikaner and ||Oaseb of the Red Nation, ratified by 13 Nama chiefs (9 January 1858): Jonker recognised as equal in status and as overlord of '
   'Hereroland, his arbitration accepted in the south (Dierks; dewiki).', '约恩克·阿非利卡内尔与红族之||奥塞布之约，经13位纳马酋长批准（1858年1月9日）：承认约恩克地位平等且为赫雷罗兰之宗主，'
   '南部纠纷受其裁决（迪尔克斯；德文维基）。', SRC[AFR])
ev('Battle of Otjimbingwe (1863)', '奥奇姆宾圭之战（1863年）', 'evt.battle', 1863, 1863, [(AFR, 'party', ''), (HER, 'party', ST_)],
   'Christian Afrikaner attacked Maharero\'s camp at Otjimbingwe and was killed (15 June 1863); the Herero chiefs elected Maharero their commander-in-chief.',
   '克里斯蒂安·阿非利卡内尔进攻奥奇姆宾圭之马哈雷罗营地而阵亡（1863年6月15日）；赫雷罗诸酋长推举马哈雷罗为总指挥。', SRC[HER])
ev('Witbooi settlement at Gibeon', '维特博伊人定居吉贝翁', 'evt.unification', 1863, 1863, [(WIT, 'party', ST_)],
   'Kido Witbooi brought the |Khowesin to Khaxa-tsûs, which he named Gibeon, where the Rhenish missionary Knauer founded a station (1863).',
   '基多·维特博伊率|霍韦辛人至哈沙楚斯，名之曰吉贝翁，莱茵传教士克瑙尔在彼建站（1863年）。', SRC[WIT], certainty=PB)
ev('Peace of Okahandja (1870)', '奥卡汉贾和约（1870年）', 'evt.treaty', 1870, 1870, [(AFR, 'party', EN_), (HER, 'party', ''), (WIT, 'party', ''), (RED, 'party', '')],
   'The ten years\' peace brokered by Hahn between the Herero and the Nama and Oorlam (1870): the Afrikaners were left Windhoek as a fief and Jan Jonker made a sub-chief under '
   'Maharero.', '哈恩斡旋之赫雷罗与纳马、奥尔拉姆人十年和约（1870年）：阿非利卡内尔人以采邑获温得和克，扬·约恩克被任为马哈雷罗属下之副酋长。', SRC[AFR])
ev('Baster settlement at Rehoboth (1870)', '巴斯特人定居雷霍博特（1870年）', 'evt.treaty', 1870, 1870, [(REH, 'party', ST_)],
   'Abraham Swartbooi allowed Hermanus van Wyk\'s Basters to settle at Rehoboth for eight horses and a horse a year; they arrived in October 1870.',
   '亚伯拉罕·斯瓦特博伊以八匹马及每年一匹马之代价许赫曼努斯·范维克之巴斯特人定居雷霍博特；其于1870年10月抵达。', SRC[REH])
ev('Paternal Laws of Rehoboth', '雷霍博特《父辈之法》', 'evt.constitution', 1872, 1872, [(REH, 'party', '')],
   'The Basters\' constitution under the kaptein\'s council (Vaderlike Wette, 1872).', '首领议会下之巴斯特人宪法（《父辈之法》，1872年）。', SRC[REH], certainty=PB)
ev('Herero–Nama War (1880–1892)', '赫雷罗—纳马战争（1880—1892年）', 'evt.war', 1880, 1892, [(HER, 'party', PH_), (WIT, 'party', ''), (RED, 'party', ''), (REH, 'party', ''), (KAI, 'party', '')],
   'From Maharero\'s massacre of the Nama at Okahandja (23 August 1880) and the destruction of Windhoek: the battles of Barmen (1880) and Osona (1881, 1885), Hendrik Witbooi\'s '
   'guerrilla war, until his peace with the Herero (November 1892).', '自马哈雷罗于奥卡汉贾屠杀纳马人（1880年8月23日）并毁温得和克起：巴门（1880年）与奥索纳（1881、1885年）之战，亨德里克·维特博伊之'
   '游击战，至其与赫雷罗媾和（1892年11月）止。', SRC[HER])
ev('Division of Ondonga', '翁东加之分裂', 'evt.partition', 1884, 1885, [(OND, 'party', PH_)],
   'After Iitana\'s death (26 September 1884) Mpingana set his son Kambonde on the throne; Nehale refused him and set up an eastern kingdom at Onayena (1885), until his death '
   '(1908).', '伊塔纳卒（1884年9月26日）后，姆平加纳立其子坎邦德为王；内哈莱拒之，于奥纳耶纳另立东部王国（1885年），至其卒（1908年）。', SRC[OND])
ev('German protection treaties in Namaland and Hereroland (1885)', '纳马兰与赫雷罗兰之德国保护条约（1885年）', 'evt.treaty', 1885, 1885, [(RED, 'party', ''), (REH, 'party', ''), (HER, 'party', ''), (GER, 'party', '')],
   'Büttner and Göring concluded protection treaties with Berseba (28 July), Hoachanas (2 September), Rehoboth (15 September), Maharero (21 October) and Omaruru (3 November '
   '1885); Leutwein later reported that most were made under German pressure (Dierks).', '比特纳与格林与贝尔谢巴（7月28日）、霍阿哈纳斯（9月2日）、雷霍博特（9月15日）、马哈雷罗（10月21日）'
   '及奥马鲁鲁（1885年11月3日）订立保护条约；洛伊特魏因后称多在德方压力下订立（迪尔克斯）。', X2(SRC[HER], KDC))
ev('Paul Visser\'s coup', '保罗·菲塞尔之政变', 'evt.coup', 1887, 1888, [(WIT, 'party', '')],
   'Paul Visser deposed Moses Witbooi (late 1887), had him executed (22 February 1888) and moved to Hornkranz; Hendrik Witbooi killed him (12 July 1888).',
   '保罗·菲塞尔废摩西·维特博伊（1887年末），将其处死（1888年2月22日）并迁往霍恩克兰茨；亨德里克·维特博伊杀之（1888年7月12日）。', SRC[WIT], certainty=PB)
ev('Witbooi conquest of Hoachanas', '维特博伊攻取霍阿哈纳斯', 'evt.invasion', 1889, 1889, [(RED, 'affected', EN_), (WIT, 'party', '')],
   'Hendrik Witbooi broke the Red Nation, installed Fritz Lazarus ||Oaseb as chief at Hoachanas and confiscated its land; Manasse !Noreseb took refuge with Maharero at Seeis.',
   '亨德里克·维特博伊击破红族，于霍阿哈纳斯立弗里茨·拉扎鲁斯·||奥塞布为酋长并没收其地；马纳塞·!诺雷塞布投奔塞伊斯之马哈雷罗。', SRC[RED], certainty=DP, start_precision=CA, end_precision=CA)
ev('Witbooi–German War (1893–1894)', '维特博伊—德国战争（1893—1894年）', 'evt.war', 1893, 1894, [(WIT, 'party', ''), (REH, 'affected', EN_), (GER, 'party', '')],
   'Von François attacked Hornkranz (12 April 1893), again with Basters from Rehoboth (11 May 1893), and took the Baster waterholes of Gurumanas and Tsebris (October 1893); '
   'Witbooi held out in the Naukluft until Leutwein forced him to terms (September 1894).', '冯·弗朗索瓦进攻霍恩克兰茨（1893年4月12日），再偕雷霍博特之巴斯特人进攻（1893年5月11日），并占巴斯特人之'
   '古鲁马纳斯与采布里斯水源（1893年10月）；维特博伊据守瑙克卢夫特，至洛伊特魏因迫其议和（1894年9月）。', X2(SRC[WIT], KDC))
ev('Battle of Naosanabis (1894)', '瑙萨纳比斯之战（1894年）', 'evt.battle', 1894, 1894, [(KAI, 'affected', EN_), (GER, 'party', '')],
   'Leutwein\'s Schutztruppe and Tswana auxiliaries defeated the Kai|khauan at Naosanabis (6 March 1894); Andreas Lambert was executed (8 March) and his brother Eduard installed.',
   '洛伊特魏因之保护军与茨瓦纳辅助军于瑙萨纳比斯击败凯考安（1894年3月6日）；安德烈亚斯·兰伯特被处决（3月8日），其弟爱德华被立。', SRC[KAI])
ev('Leutwein\'s intervention at Okahandja (1894)', '洛伊特魏因干预奥卡汉贾（1894年）', 'evt.succession', 1894, 1894, [(HER, 'affected', EN_), (GER, 'party', '')],
   'Samuel Maharero, driven from Okahandja by other Herero leaders (June 1894), was restored by Leutwein\'s troops and secured as paramount in dependence on Germany (dewiki).',
   '塞缪尔·马哈雷罗为其他赫雷罗首领逐出奥卡汉贾（1894年6月），洛伊特魏因之军队使之复位，并确立为依附德国之最高酋长（德文维基）。', SRC[HER], certainty=PB)
ev('Treaty of Naukluft (1894)', '瑙克卢夫特条约（1894年）', 'evt.treaty', 1894, 1894, [(WIT, 'party', EN_), (GER, 'party', '')],
   'Hendrik Witbooi signed a protection treaty with Leutwein (15 September 1894): the Witbooi returned to Gibeon under a German garrison and owed military service.',
   '亨德里克·维特博伊与洛伊特魏因签订保护条约（1894年9月15日）：维特博伊人返回吉贝翁，受德国驻军监管并负兵役之义务。', SRC[WIT])
ev('Battle of the Cunene (1904)', '库内内河之战（1904年）', 'evt.battle', 1904, 1904, [(KWA, 'party', PH_), (POR1, 'party', '')],
   'The Kwanyama and Ombadja destroyed a Portuguese column at the Cunene fords (Vau de Pembe, 25 September 1904), one of the heaviest Portuguese colonial defeats.',
   '宽亚马与翁巴贾人于库内内河渡口（彭贝渡，1904年9月25日）歼灭葡军一部，为葡萄牙殖民史上最惨重之败绩之一。', SRC[KWA], certainty=PB)
ev('Battle of Mongua (1915)', '蒙瓜之战（1915年）', 'evt.battle', 1915, 1915, [(KWA, 'party', ''), (POR2, 'party', '')],
   'Mandume\'s Kwanyama resisted a Portuguese army for three days at Mongua (August 1915) before the Portuguese took Ondjiva; Mandume moved his capital to Oihole.',
   '曼杜梅之宽亚马人于蒙瓜抵御葡军三日（1915年8月），葡军遂取翁吉瓦；曼杜梅迁都奥伊霍莱。', SRC[KWA])
ev('South African occupation of Ovamboland (1915)', '南非占领奥万博兰（1915年）', 'evt.annexation', 1915, 1915, [(OND, 'affected', EN_), (NGA, 'affected', EN_), (KMB, 'affected', EN_), (KLU, 'affected', EN_), (KWA, 'party', ''), (UK, 'party', '')],
   'After the German surrender Major Pritchard toured Ovamboland (October 1915), the kings accepted the Union\'s authority and a Resident Commissioner was appointed (Manning, '
   'from 1915-1916); the famine of 1915 eased the occupation. In 1917 South Africa stripped the rulers of seven kingships of their authority.', '德军投降后，普里查德少校巡视奥万博兰'
   '（1915年10月），诸王接受联邦之权威，并任命驻扎专员（曼宁，1915—1916年起）；1915年饥荒使占领更易。1917年南非剥夺七个王位之统治权。', X2(SRC[OND], IND))
ev('Death of Mandume (1917)', '曼杜梅之死（1917年）', 'evt.battle', 1917, 1917, [(KWA, 'affected', EN_), (UK, 'party', '')],
   'South African forces attacked Mandume at Oihole after he refused their control (6 February 1917); he died in the battle and the Kwanyama kingship was abolished.',
   '曼杜梅拒受南非控制，南非军队于奥伊霍莱进攻之（1917年2月6日）；其殁于战中，宽亚马王位被废。', SRC[KWA])

# ------------------------------------------------------------------ 7. records (exclusions.csv): D9, D7, D10
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh, region='reg.south_africa'):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=region, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S342)', reason_zh=rzh + '（S342）'))
X('Eastern Ondonga under Nehale (1885–1908)', '内哈莱治下之东翁东加（1885—1908年）', 1885, 1908, XA, XA, 'i1', OND, X2(W, OVW, WNT),
  'Tested (S335 C026; S342 D9 a). Nehale lyaMpingana, brother of King Kambonde kaMpingana, refused his accession, settled at Oshitambi and ruled eastern Ondonga from Onayena '
  'as a parallel king (1885) until his death (14 April 1908), when Kambonde reunited the kingdom; he fought the Upingtonia trekkers (1886) and attacked Namutoni (1904). Both '
  'kings were sons of Mpingana of the same royal house and claimed the one kingdom, so under S284 R3 a it is a division within the reigning house, recorded with ' + OND + ' (I1). '
  'Under D9 b it would be added for 1885-1908',
  '依检验（S335 C026；S342 D9 a）。坎邦德·卡姆平加纳王之弟内哈莱·利亚姆平加纳拒认其继位，居奥希坦比，以奥纳耶纳为都并立为王统治东翁东加（1885年），至卒（1908年4月14日），坎邦德复统一王国；'
  '其抗击乌平顿尼亚迁徙者（1886年）并攻纳穆托尼（1904年）。二王同为王族姆平加纳之子，所争为同一王国，故依S284 R3 a为在位王族内部之分立，并记于' + OND + '（I1）。依D9 b，将作为1885—1908年之政权新增')
X('Other Nama and Oorlam captaincies (Bethanie, Berseba, Bondelswarts, Swartboois, Topnaars, Veldskoendraers, Fransman, Keetmanshoop, Groot Doden; c. 1800–1905)',
  '其他纳马与奥尔拉姆首领国（贝塔尼、贝尔谢巴、邦德尔斯瓦茨、斯瓦特博伊、托普纳尔、费尔德斯昆德拉尔、弗兰斯曼、基特曼斯胡普、格罗特多登；约1800—1905年）', 1800, 1905, CA, XA, 'defer', '',
  X2(W, NMW, WNT, KDC),
  'Tested (S335 C033; S342 D7 a). The !Aman of Bethanie (Frederiks captains from 1804, Schmelen\'s mission 1814; protection treaty 21 October 1884), the |Hai-|khauan of Berseba '
  '(from 1850; treaty 28 July 1885), the !Gami-‡nun (Bondelswarts) of Warmbad (Wesleyan mission 1834; treaty 21 August 1890, a German station at Warmbad by 1894), the ||Khau-|gõan '
  '(Swartboois: Rehoboth to 1864, Salem, Franzfontein; rising 1897-1898), the ‡Aonin (Topnaars) of the Kuiseb and Zesfontein, the ||Hawoben (Veldskoendraers; treaty 1890), the '
  '!Khara-khoen of Gochas (treaty 1894), the ‡Kharo-!oan of Keetmanshoop and the ||O-gain (Groot Doden, dispersed by Maharero in 1883): each had a kaptein and raad, but the '
  'sources read (enwiki, WorldStatesmen, Dierks) do not settle the first chief recorded in his time for most of them, nor the first German act on their treaties (S322 R4 a), '
  'and some (the Swartboois, the Groot Doden) may fail I3. Deferred to the Stage 3 close, to be decided from Dierks\'s chronology read in full, Vedder (Das alte Südwestafrika) '
  'and B. Lau (Namibia in Jonker Afrikaner\'s Time, 1987). Under D7 b Bethanie (1814-1894) and the Bondelswarts (c. 1834-1894) would be added now',
  '依检验（S335 C033；S342 D7 a）。贝塔尼之!阿曼人（弗雷德里克斯诸首领自1804年，施梅伦传道会1814年；保护条约1884年10月21日）、贝尔谢巴之|海|考安人（1850年起；条约1885年7月28日）、瓦姆巴德之!加米‡努恩人'
  '（邦德尔斯瓦茨；卫斯理宗传道会1834年；条约1890年8月21日，1894年前德国于瓦姆巴德设站）、||考|戈安人（斯瓦特博伊：至1864年居雷霍博特，后居萨莱姆、弗兰茨方丹；1897—1898年起事）、奎塞布河与'
  '泽斯方丹之‡奥宁人（托普纳尔）、||哈沃本人（费尔德斯昆德拉尔；条约1890年）、戈哈斯之!卡拉科恩人（条约1894年）、基特曼斯胡普之‡卡罗!奥安人及||奥盖恩人（格罗特多登，1883年为马哈雷罗所散）：'
  '皆有首领与议会，然所读资料（英文维基、WorldStatesmen、迪尔克斯）对其多数未能确定首位见于同时代记载之首领，亦未能确定德方首次施行其条约之举（S322 R4 a），且部分（斯瓦特博伊、格罗特多登）或不符I3。'
  '暂缓至第三阶段收尾，届时据迪尔克斯年表全文、费德《古西南非洲》与劳《约恩克·阿非利卡内尔时代之纳米比亚》（1987年）裁定。依D7 b，贝塔尼（1814—1894年）与邦德尔斯瓦茨（约1834—1894年）将即时新增')
X('Kavango kingdoms (Kwangali, Mbunza, Shambyu, Gciriku, Mbukushu; c. 1750–1915)', '卡万戈诸王国（夸加利、姆本扎、尚比尤、格奇里库、姆布库舒；约1750—1915年）', 1750, 1915, CA, XA, 'defer', '',
  X2(W, OVW, WNT, KDC, IND),
  'Tested (S335 C026; S342 D10 a). The five hompa and fumu kingdoms of the Okavango: the Kwangali (protection agreement with Germany 17 August 1909, German police station at '
  'Nkurenkuru 17 June 1910), the Mbunza, the Shambyu and the Gciriku (attacked by the Tawana king Sekgoma in 1893, Nyangana taken prisoner), and the Mbukushu (Dimbu I, "Libebe", '
  'from 1850, Diyeve II from about 1895, between the Tawana and the Lozi); Portuguese forts on the north bank from August 1909. The rulers before about 1880 are known from oral '
  'lists only in the sources read, and the effect of the Tawana attack and of the Portuguese forts (V1-V3, S322 R4 a) is not settled there. Deferred to the Stage 3 close, to be '
  'decided from the Köln dissertation on the Kavango, 1891-1921 (KUPS 1321) and Shiremo (UNAM, 2009). Under D10 b the Kwangali kingdom would be added for 1886-1910',
  '依检验（S335 C026；S342 D10 a）。奥卡万戈河之五个霍姆帕与富穆王国：夸加利（1909年8月17日与德国订保护协定，1910年6月17日德国于恩库伦库鲁设警察站）、姆本扎、尚比尤与格奇里库（1893年遭茨瓦纳'
  '塔瓦纳王塞克戈马进攻，尼扬加纳被俘）及姆布库舒（丁布一世“利贝贝”自1850年，约1895年起迪耶韦二世，处塔瓦纳与洛齐之间）；1909年8月起葡萄牙于北岸筑堡。约1880年前之统治者于所读资料中仅见于口传名单，'
  '塔瓦纳进攻与葡萄牙堡垒之影响（V1—V3，S322 R4 a）亦未能确定。暂缓至第三阶段收尾，届时据科隆大学关于1891—1921年卡万戈之博士论文（KUPS 1321）与希雷莫（纳米比亚大学，2009年）裁定。'
  '依D10 b，夸加利王国将作为1886—1910年之政权新增')
X('Smaller Ovambo polities (Ombalantu, Uukolonkadhi, Eunda; the Ombadja, Evale and Onkhumbi kingdoms north of the later border; c. 1750–1917)',
  '较小之奥万博政权（翁巴兰图、乌科隆卡迪、尤恩达；后来边界以北之翁巴贾、埃瓦莱与翁昆比诸王国；约1750—1917年）', 1750, 1917, CA, XA, 'defer', '',
  X2(W, OVW, WNT, KDC),
  'Tested (S335 C026; S342 D10 a). Ombalantu, said to have done away with its kings and been ruled by headmen, Uukolonkadhi and Eunda, and the Ovambo kingdoms of southern Angola '
  '(the two Ombadja kingdoms of Omhungu and Onaluheke, which attacked the Portuguese garrison of Humbe in 1885, Evale, Onkhumbi, occupied by Portugal in the early 1880s): the '
  'sources read give no dated list of their rulers or of the Portuguese acts that ended them. Deferred to the Stage 3 close with the Kavango kingdoms (Humbe is recorded in B2, '
  'S337)',
  '依检验（S335 C026；S342 D10 a）。据称废王而由头人治理之翁巴兰图、乌科隆卡迪与尤恩达，以及安哥拉南部之奥万博诸王国（翁洪古与奥纳卢赫克两翁巴贾王国，1885年攻洪贝之葡军驻地；埃瓦莱；19世纪80年代初为'
  '葡萄牙所占之翁昆比）：所读资料未给出其统治者或终结其国之葡方行动之年代。与卡万戈诸王国一并暂缓至第三阶段收尾（洪贝已于B2记录，S337）')

# ------------------------------------------------------------------ 8. administrations (W10; S335 C011)
AD = []
def ADM(**k):
    AD.append(d.add_administration(start_precision=XA, end_precision=XA, certainty=CT, **k))
ADM(name_en='German South West Africa (1884–1915)', name_zh='德属西南非洲（1884—1915年）', type='protectorate', start=1884, end=1915, admin_polity_ids=GER, native_polity_id='',
    present_day_codes='NAM', wikidata='Q153665', source=X2(W, GSW, WNM),
    note_en='W10 (S342; S335 C011): the protectorate proclaimed over Lüderitz\'s purchases (24 April 1884) and extended by protection treaties (from Bethanie, 21 October 1884), '
            'governed by Reichskommissare (Nachtigal, Göring), Landeshauptleute and governors (von François, Leutwein, von Trotha, von Lindequist, von Schuckmann, Seitz) from '
            'Otjimbingwe and, from 1891, Windhoek; a crown colony from 1890-1892. Its rule reached the Nama and Herero lands by stages (the Herero, Witbooi and Kai|khauan to 1894, '
            + HER + ', ' + WIT + ', ' + KAI + '; Rehoboth from 1893, ' + REH + ') and never the Ovambo kingdoms north of the Etosha (' + OND + ', ' + KWA + '); the Kavango from 1909-1910. Ended by '
            'the surrender to South Africa (9 July 1915).',
    note_zh='W10（S342；S335 C011）：对吕德里茨购地宣告之保护地（1884年4月24日），以保护条约扩展（自贝塔尼，1884年10月21日起），由帝国专员（纳赫蒂加尔、格林）、邦长与总督（冯·弗朗索瓦、洛伊特魏因、'
            '冯·特罗塔、冯·林德奎斯特、冯·舒克曼、赛茨）自奥奇姆宾圭及1891年起自温得和克治理；1890—1892年起为王室殖民地。其统治分阶段及于纳马与赫雷罗之地（赫雷罗、维特博伊与凯考安至1894年，'
            + HER + '、' + WIT + '、' + KAI + '；雷霍博特自1893年，' + REH + '），从未及于埃托沙以北之奥万博诸王国（' + OND + '、' + KWA + '）；卡万戈自1909—1910年。止于向南非投降（1915年7月9日）。')
ADM(name_en='South West Africa (1915–1990)', name_zh='西南非洲（1915—1990年）', type='mandate', start=1915, end=1990, admin_polity_ids=X2(UK, USA_, RSA), native_polity_id='',
    present_day_codes='NAM', wikidata='Q953068', source=X2(W, GSW, WNM),
    note_en='W10 (S342; S335 C011): the South African military occupation (9 July 1915; administrators from 31 October 1915), the League of Nations C-class mandate conferred on '
            'the King for the Union (17 December 1920), kept by South Africa after the UN refused its incorporation (1946) and after the General Assembly terminated the mandate '
            '(27 October 1966; "illegal occupation", 1970), with the second-tier ethnic authorities of 1968-1980 (S335 C049), to Namibia\'s independence (21 March 1990, P01302). '
            'Ovamboland under the Resident Commissioner from 1915 (' + OND + ', ' + KWA + '). Counted with the United Kingdom to 1931, then the Union of South Africa (P01058) and '
            'the Republic (P01181), as the Territory of New Guinea (A0206).',
    note_zh='W10（S342；S335 C011）：南非军事占领（1915年7月9日；1915年10月31日起设行政长官），国际联盟授予英王代联邦行使之丙类委任统治（1920年12月17日），联合国拒其并入后（1946年）及联合国大会终止'
            '委任统治后（1966年10月27日；1970年称“非法占领”）南非仍据之，1968—1980年设第二级民族当局（S335 C049），至纳米比亚独立（1990年3月21日，P01302）。奥万博兰自1915年属驻扎专员（' + OND + '、'
            + KWA + '）。1931年前计入英国，其后计入南非联邦（P01058）与共和国（P01181），同新几内亚领地（A0206）。')
ADM(name_en='Walvis Bay (1878–1994)', name_zh='鲸湾（1878—1994年）', type='colony', start=1878, end=1994, admin_polity_ids=X2(UK, USA_, RSA), native_polity_id='',
    present_day_codes='NAM', wikidata='Q220843', source=X2(W, GSW, WNM),
    note_en='W10 (S342; S335 C011): the port and its hinterland annexed for Britain (12 March 1878) and to the Cape Colony (1884), part of the Union of South Africa from 1910, '
            'administered with South West Africa 1922-1977 and again by South Africa from 1977, transferred to Namibia (1 March 1994). Counted with the United Kingdom to 1931, '
            'then South Africa.',
    note_zh='W10（S342；S335 C011）：港口及其腹地为英国所吞并（1878年3月12日），并入开普殖民地（1884年），1910年起属南非联邦，1922—1977年随西南非洲治理，1977年起复由南非治理，交予纳米比亚'
            '（1994年3月1日）。1931年前计入英国，其后计入南非。')
assert AD == ['A0797', 'A0798', 'A0799'], AD

# ------------------------------------------------------------------ 9. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
PAST = g('D', 'Pastoral and raiding economy.', '畜牧与劫掠经济。')
HERD = g('C', 'Large cattle herds and trade.', '大群牛畜与贸易。')
FLD = g('C', 'Floodplain millet and cattle, iron and salt trade.', '泛滥平原之粟与牛，铁盐贸易。')
GUN = g('C', 'Mounted gunmen.', '骑马枪手。')
SGUN = g('D', 'A small band of gunmen.', '小股枪手。')
KRD = g('C', 'Kaptein and raad.', '首领与议会。')
OVK = g('C', 'Sacred king with headmen.', '神圣君主偕头人。')
OVM = g('C', 'Royal levies with guns from traders.', '王家征兵，枪械得自商人。')
RAID = g('D', 'Raids and cattle seizure.', '劫掠与夺牛。')
RT = {
  AFR: [CC(PAST, GUN, OR, OR, KRD, RAID),
        CC(g('C', 'Cattle, roads and the Walvis Bay trade.', '牛畜、道路与鲸湾贸易。'), g('B', 'Dominant power of central Namibia.', '纳米比亚中部之主导力量。'), OR, OR, KRD, RAID)],
  HER: [CC(HERD, g('B', 'Broke the Afrikaner hegemony.', '击破阿非利卡内尔之霸权。'), OR, OR, g('C', 'Paramount over clan chiefs.', '统驭诸氏族酋长。'), OR),
        CC(HERD, g('C', 'Held Hereroland against Witbooi.', '抗维特博伊保有赫雷罗兰。'), OR, OR, g('D', 'Succession quarrel, German treaties.', '继承之争，德国条约。'), OR)],
  WIT: [CC(PAST, g('B', 'Long resistance to Herero and Germany.', '长期抵抗赫雷罗与德国。'), g('C', 'Witbooi\'s letters and diaries.', '维特博伊之书信与日记。'), OR, KRD, RAID)],
  KAI: [CC(g('C', 'Trade routes to Ngamiland.', '通往恩加米兰之商路。'), GUN, OR, OR, KRD, RAID)],
  RED: [CC(PAST, SGUN, OR, OR, KRD, OR)],
  REH: [CC(g('C', 'Sheep and cattle farming.', '牧羊养牛。'), SGUN, OR, OR, g('C', 'Written constitution (1872).', '成文宪法（1872年）。'), OR)],
  OND: [CC(FLD, OVM, OR, OR, OVK, OR),
        CC(FLD, OVM, OR, OR, g('D', 'Kingdom divided between two kings.', '王国分于二王。'), OR)],
  KWA: [CC(FLD, OVM, OR, OR, OVK, OR),
        CC(FLD, g('B', 'Defeated Portugal on the Cunene.', '库内内河击败葡萄牙。'), OR, OR, OVK, g('D', 'Famine and war (1915).', '饥荒与战争（1915年）。'))],
  NGA: [CC(FLD, OVM, OR, OR, OVK, OR)],
  KMB: [CC(FLD, OVM, OR, OR, OVK, OR)],
  KLU: [CC(FLD, g('D', 'A small kingdom\'s levies.', '小国之征兵。'), OR, OR, OVK, OR)]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        assert grade_ in ('S', 'A', 'B', 'C', 'D'), (sid, dim, grade_)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in NEWP:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    d.delete_rating(pid_, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=SRC[pid_])

# ------------------------------------------------------------------ 10. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in NEWP:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))
assert XS == ['X1512', 'X1513', 'X1514', 'X1515'], XS

d.save()
for pid_ in NEWP:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: (int(q['start']), int(q['end'] or 2026)))],
          'labels:', [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(pid_)])
print('rulers added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in NEWP})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
