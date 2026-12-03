"""S330 — S3-G15-B8: Madagascar. The Kingdom of Imerina (P00792) and the Kingdom of Boina (P00851) re-phased and their ruler lists checked; the
Malagasy Republic (P01164), the Democratic Republic of Madagascar (P01253) and the Republic of Madagascar (P01332) re-phased by government type;
the tests of S322 C041 (the Sakalava kingdoms), C050 (the Antankarana kingdom), C051 (the Betsimisaraka confederation) and C031 (the Betsileo and
southern kingdoms); the French posts and French Madagascar as administrations (W10; S322 C038, C064). Standards v1.62 (R4: a protection treaty
ends a state in the year the protecting power first acted on it; S284 R3 a: divisions within a reigning house; S217 R3 a: rival governments).
Every ruler row checked against the English Wikipedia (the articles named in the sources below) and an independent list: WorldStatesmen
"Madagascar Traditional States" and "Madagascar", read 2026-11-30; the constitutions in the Digithèque MJP.
PROPOSED 2026-11-30 (S330). Report notes/sessions/2026-11-30-S330-G15-B8.md. Templates: changes/S329_G15_B7.py, changes/S321_G14_B7.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Imerina's start, tier and division: 'a' start c. 1540 at Andriamanelo (the traditional date, kept); tier B under the midpoint test (no
     record of the kingdom before Mayeur, 1777); the division of c. 1710–1787 a phase with the Antananarivo and Ambohidratrimo kings as
     rival_claimant rows (S322: S284 R3 a) | 'b' keep tier A.
  D2 Imerina 1863–1895: 'a' gov.mon.dual, the prime ministers Rainivoninahitriniony and Rainilaiarivony as effective rulers | 'b'
     gov.mon.constitutional with the prime ministers as heads of government.
  D3 Imerina's end under R4: 'a' 1895 (the French conquest; the treaty of 17 December 1885 not acted on in a way the court obeyed) | 'b' 1886
     (the resident-general at Antananarivo, 14 May 1886, as the first act).
  D4 Boina's end: 'a' 1824 (the Merina capture of Mahajanga; nominal end 1840) | 'b' 1840 (Tsiomeko's cession of Nosy Be to France).
  D5 The Kingdom of Menabe (C041): 'a' added, c. 1660–1897 (Andriandahifotsy to Toera, the northern kingdom outside Merina rule after 1846) |
     'b' added, c. 1660–1846 (the Merina victory and garrisons in the south as the end).
  D6 The Antankarana kingdom (C050): 'a' added, c. 1692–1823, tier B (to the Merina conquest of the Ankarana) | 'b' recorded `i4`.
  D7 The Betsimisaraka confederation (C051): 'a' added, 1712–1803 (Ratsimilaho to Zakavola) | 'b' 1712–1750 (Ratsimilaho's reign only).
  D8 The Fourth Republic (2014–2025): 'a' premier-presidential (art. 54 of 2010: the president ends the prime minister's functions only on the
     government's resignation or for grave fault): prime ministers entered | 'b' president-parliamentary: president only (−4 rows).
  D9 The other tests: 'a' X1462–X1467 as listed in the report | 'b' see the report.
Run from the repo root:  python changes/S330_G15_B8.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S330')
DATE = '2026-11-30'
W = 'enwiki'
IMR, BOI, MGR, DRM, RMG = 'P00792', 'P00851', 'P01164', 'P01253', 'P01332'
UK, FRK, FR3, FR4, FR5 = 'P00859', 'P00339', 'P01033', 'P01115', 'P01157'
TAG = ('S3-G15-B8 (S330): ', 'S3-G15-B8（S330）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR, UN = 'circa', 'exact', '', 'unknown'

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    IMW=('enwiki_imerina_g15b8', 'English Wikipedia, "Imerina" (Merina Kingdom), "Andriamasinavalona", "Imerina efa-toko", "Imerina enin-toko", '
         '"Andrianampoinimerina", "Radama I", "Ranavalona III", "Franco-Hova Wars", "Malagasy Protectorate", "Prime Minister of Madagascar" (built-in '
         'browser, through the API, S330)', 'https://en.wikipedia.org/wiki/Imerina',
         'Kingdom of Imerina c. 1540–1897; Andriamanelo (r. 1540–1575), "traditionally credited with founding Imerina in 1540", Ralambo (1575–1612), '
         'Andrianjaka (1612–1630) who took Analamanga and founded the Rova of Antananarivo; Andriamasinavalona (1675–1710), made Prince of Alasora '
         'when his father died in 1670 and his brother Andrianjaka Razakatsitakatrandriana was named king; he divided the kingdom into four quadrants '
         'for four sons (1710: Avaradrano at Ambohimanga, Ambohitrabiby, Ambohidratrimo, Antananarivo), "triggering 77 years of civil war"; in 1787 '
         'Ramboasalama expelled his uncle Andrianjafy of Ambohimanga and took the throne as Andrianampoinimerina; he conquered Antananarivo in 1793, '
         'moved the capital there in 1794, held all the former Imerina by 1795 and reconquered Antananarivo (1797) and Ambohidratrimo; Radama I king '
         '1810–1828; the 1863 coup ("Aristocratic Revolution") put Rasoherina on the throne on condition that power over governance and foreign affairs '
         'rested with the prime minister; Rainilaiarivony governed for 30 years and married each queen; Ranavalona III queen 30 July 1883 – 28 February '
         '1897; the treaty of 17 December 1885 (Tamatave) was interpreted by France as a protectorate and denied by the queen and prime minister; '
         'British engagement was transacted through the French resident but "not officially recognized" by the court; diplomatic relations broken off '
         'November 1894; the column reached the capital in September 1895; protectorate treaty 1 October 1895; annexation 1896; exile 1897. Prime '
         'ministers: Andriamihaja 1828–1833, Rainiharo 1833–1852, Rainivoninahitriniony 1852–14 July 1864, Rainilaiarivony 14 July 1864 – 14 October '
         '1895.'),
    WSN=('worldstatesmen_madagascar_native', 'WorldStatesmen, "Madagascar Traditional States" (Madagascar_native.html), read 2026-11-30 (S330)',
         'https://www.worldstatesmen.org/Madagascar_native.html',
         'Ambohimanga (Imerina): c.1675–c.1710 Andriamasinavalona, c.1710–c.1730 Andriantsimitoviaminiandriandrazaka, c.1730–c.1770 Andriambelomasina, '
         'c.1770–1787 Andrianjafy, 1787–1810 Andrianampoinmerina, 1810–23 Oct 1817 Radama I (then the kings and queens of Madagascar); 1 Oct 1895 queen '
         'accepts French protectorate; 28 Jan 1897 royalty abolished. Tananarive (c.1710–1794): Andrianjakanavalomandimby c.1710–1727, Andrianamponimerina '
         'c.1727–1747, Andrianavalonibemihisatra c.1747–1767, Andriamabalohery c.1767–1774, Andrianamboatsimarofy c.1774–1794. Ambohidratrimo (to 1797): '
         'Andriantompoinimerina I c.1710–1737, Andriantrimonibemihisatra c.1737–1747, Andriamanananimerina c.1747–17.., then four undated rulers and '
         'Queen Rabehety to 1797. Iboina: c.1690–1720 Andriamandisoarivo (Tsimanata), c.1720–1730 Andrianamboniarivo, c.1730–1760 Andriamahatindriarivo, '
         'c.1760–1767 Andrianahilitsy, 1767–1770 Andrianiveniarivo, 1770–1771 Andrianihoatra, 1771–1777 Andrianikeniarivo, 1777–1778 Andrianaginarivo (f), '
         '1778 Tombola, c.1778–1808 Ravahiny, 1808–c.1822 Tsimalomo, 1808 Maka Andrianaresy (pretender), 1822–1832 Andriantsoly, 1832–1840 Tsiomeko; '
         'c.1820 tributary of Imerina, 1832 occupied, 1840 incorporated. Menabe: c.1685 kingdom under the Volamena dynasty; c.1685–1710 Andriamanetriarivo, '
         '.... 1812–1834 Ramitraho, 1834 Rainasa, 1834–1837 Kelisambay (pretender), 1858–29 Aug 1897 Toera; 1860 accepts French protectorate. Antankarana: '
         '1710–c.1750 Andriantsirotso, Lamboina, Tshimbola, 1812–1825 Tsialana I, 1825–1882 Tsimiharo, 1882–1895 Tsialana II; 1843–1891 French '
         'protectorate. Tamatave (Betsimisaraka): 1712 kingdom set up by Ratsimilaho; 1712–1754? Ratsimilaho, 1754?–1772 Bety jointly with 1754–1767 '
         'Zanahary, 1767–1791 Iavy, 1791–1803 Zakavola, 1803–1811 anarchy; 1817 vassal of Imerina. Betsileo states (Anrindrano, Fisakana, Isandra, '
         'Lalangina, Manandriana), Ibara, Imamo and Imarovatana with mostly undated lists; Bemihisatra from 1869, Bemazava from c.1820; Antongila '
         '(Benyovszky 1774–1776, 1785–1786).'),
    WSM=('worldstatesmen_madagascar', 'WorldStatesmen, "Madagascar" (Madagascar.htm), read 2026-11-30 (S330)', 'https://www.worldstatesmen.org/Madagascar.htm',
         'Radama I 23 Oct 1817 – 27 Jul 1828; Ranavalona I 3 Aug 1828 – 16 Aug 1861; Radama II 16 Aug 1861 – 12 May 1863; Rasoherina 13 May 1863 – 1 Apr '
         '1868; Ranavalona II 2 Apr 1868 – 13 Jul 1883; Ranavalona III 13 Jul 1883 – 27 Sep 1896 (in Imerina to 27 Feb 1897); prime ministers '
         'Rainivoninahitriniony Oct 1852 – 14 Jul 1864, Rainilaiarivony 14 Jul 1864 – 14 Oct 1895; 17 Dec 1885 treaty of Tamatave "(not effected)"; '
         'residents-general from 14 May 1886 (Le Myre de Vilers); 1 Mar 1895 invasion, Antananarivo occupied 30 Sep 1895; 27 Sep 1896 colony; 28 Jan 1897 '
         'kingship abolished. Presidents: Tsiranana 1 May 1959 – 11 Oct 1972; heads of government Ramanantsoa 18 May 1972 – 5 Feb 1975, Ratsimandrava 5–11 '
         'Feb 1975; Andriamahazo 12 Feb – 15 Jun 1975; Ratsiraka 15 Jun 1975 – 27 Mar 1993 (president from 4 Jan 1976); Zafy 27 Mar 1993 – 4 Sep 1996; '
         'Ratsirahonana 4 Sep 1996 – 9 Feb 1997; Ratsiraka 9 Feb 1997 – 6 May 2002 (in dissidence at Toamasina to 5 Jul 2002); Ravalomanana 22 Feb 2002 '
         '(in dissidence to 6 May 2002) – 17 Mar 2009; Rajoelina (High Transitional Authority) 17 Mar 2009 – 24 Jan 2014; Rajaonarimampianina 24 Jan 2014 '
         '– 7 Sep 2018; Rakotovao (acting) to 19 Jan 2019; Rajoelina 19 Jan 2019 – 9 Sep 2023; Ntsay (acting) to 27 Oct 2023; R. Ravalomanana (acting) to '
         '16 Dec 2023; Rajoelina 16 Dec 2023 – 14 Oct 2025; Randrianirina from 14 Oct 2025. Prime ministers 1976–2026 with dates; FNDR the only legal '
         'political organisation 1976–1990; the French posts Fort-Dauphin (1642–1674), Sainte-Marie (1750–1754, 1818–1896), Nossi-Bé (1840–1896), '
         'Diégo-Suarez (1885–1896).'),
    IMX=('imerina_independent_g15b8', 'Imerina independent sources: Encyclopaedia Britannica, "Madagascar: Political evolution from 1650 to 1810" and '
         '"Outside influences (1861–95)"; FRUS 1886 no. 142 and Hansard HC Deb 25 February 1886 (the treaty of 17 December 1885, read in S322); '
         'History Files "Kings of Imerina" (search extracts, 2026-11-30)', 'https://www.britannica.com/place/Madagascar/Political-evolution-from-1650-to-1810',
         'The Merina dynasties formed "unknown to the early coastal visitors from Europe"; "In the 18th century Imerina was divided among four warring '
         'kings"; the first Franco-Merina war ended with "an ambiguous treaty: France was given a settlement at Diégo-Suarez and a resident at '
         'Antananarivo"; the French text gave the resident-general the representation of Madagascar in all its external relations (FRUS 1886).'),
    SKW=('enwiki_sakalava_g15b8', 'English Wikipedia, "Sakalava empire", "Boina Kingdom", "Sakalava people", "Menabe" (built-in browser, S330)',
         'https://en.wikipedia.org/wiki/Sakalava_empire',
         'Menabe founded before 1600 on the Morondava; Andriandahifotsy (r. from 1610 by tradition) made Mahabo his capital and Morondava his port; '
         'Andriamanetriarivo drove his brothers out in 1683 and reigned to about 1712; Andriamandisoarivo founded Boina (Tongay the capital, Majunga the '
         'port; 1685 the Antalaotra sultan killed), died about 1710; Toakafo of Boina "the most powerful king in Madagascar", reports of 1715; Toakafo '
         'died c. 1733 and Ndramahatindriarivo moved the capital to Marovoay; Ravahiny (1778–1808); after the death of Menabe\'s king in 1809 Ramitraho '
         'won the succession; Radama obtained Ramitraho\'s submission in 1822 after failed attacks in 1820 and 1821, but his rule over Menabe "was only '
         'nominal" and they revolted in 1825; Radama captured Majunga from Andriantsouly in 1824 and Iboina "rapidly" fragmented; Andriantsouly returned '
         'after 1828 and was deposed in 1832 in favour of his sister; Ranavalona attacked Iboina in 1835; Tsiomeko on Nosy Be ceded it and part of the '
         'mainland to France (1840); in 1897 the French massacred King Toera and his chiefs at Ambiky, Ingereza resisted to 1902. "Menabe": the Merina '
         'conquered southern Menabe in 1834, victory in 1846, garrisons; "the northern Menabe largely escaped Merina authority and stayed independent"; '
         'Andriandrainarivo (1718–1727) known from Drury, the Barneveld (1719) and Valentijn. "Boina Kingdom": the list of rulers as WorldStatesmen, '
         'Andriantsoly 1822–1832, Oantitsy 1832–1836, Tsiomeko 1836–1840.'),
    SKX=('sakalava_independent', 'Sakalava independent sources: Encyclopaedia Britannica, "Menabé" (founded by Andriandahifotsy, d. 1685; "1660, the '
         'year the Maroserana ruler, King Andriandahifotsy, founded Menabé"); L\'Express de Madagascar, "Les rois du Menabe affaiblis par les luttes '
         'féodales" (7 February 2020; Flacourt calls Menabe "le pays d\'Andriandahifotsy") and the note on Andriantsoli (2 August 2016: Radama\'s '
         'expedition of May 1824; Oantsitsy died 13 March 1836); P. Kneitz, "Boeny Kingdom" (Anthropos 109, 2014), abstract; frwiki "Toera" (built-in '
         'browser) (search extracts, 2026-11-30)', 'https://www.britannica.com/place/Menabe',
         'Menabé c. 1685 – c. 1850 (Britannica date line); Boina founded at the end of the 17th century, the island\'s most impressive polity for more '
         'than a century (Kneitz); Toera, king of Menabe, killed 30 August 1897; his half-brother Ingereza held power 1890–1895 (Smith, 1896).'),
    ANW=('enwiki_antankarana_g15b8', 'English Wikipedia, "Antankarana" (built-in browser, S330)', 'https://en.wikipedia.org/wiki/Antankarana',
         'Kozobe (1614–1639) first king; his son Andriantsirotso (1692–1710) "founded the Antankarana kingdom"; Lamboeny (1710–1790), Tehimbola '
         '(1790–1802), Boanahajy (1802–1809), Tsialana I (1809–1822); Merina posts and administrators, "Tsialana I was forced to become a vassal of the '
         'Merina sovereign"; Tsimiaro I (1822–1882) tried to expel the Merina 1835–1837, took refuge in the Ankarana rocks (1837/1838) and on Nosy '
         'Mitsio; treaty with France 5 April 1841 (protection for four islands); Tsialana II (1883–1924); the line continues.'),
    ANX=('antankarana_independent', 'Antankarana independent sources: K. Middleton, Ancestors, Power, and History in Madagascar (Brill, 1999), extracts; '
         'the paper on the Ankarana caves (hal.univ-reunion.fr, hal-02186036: "les sources s\'accordent à mentionner une première réduction de ces grottes '
         'en 1823"); L\'Express de Madagascar (2 August 2016; 11 August 2023: possession of Nosy Faly and Nosy Mitsio in 1889 "en vertu de la cession faite '
         'par le roi des Antankarana, Tsimiaro, en 1841") (search extracts, 2026-11-30)', 'https://hal.univ-reunion.fr/hal-02186036v1/document',
         'The Merina reduced the Ankarana caves in 1823; Tsimiaro withdrew to the Mitsio islands with 5,000 followers (1840); the treaty of 5 April 1841 '
         'gave France four islands.'),
    BTW=('enwiki_betsimisaraka_g15b8', 'English Wikipedia, "Betsimisaraka people", "Ratsimilaho", "Bety of Betsimisaraka" (built-in browser and search '
         'extract, S330)', 'https://en.wikipedia.org/wiki/Betsimisaraka_people',
         'Ratsimilaho captured Fenerive in 1712 and was elected king of all the Betsimisaraka at Foulpointe; "by 1730 he was one of the most powerful '
         'kings of Madagascar"; died 1750 ("Ratsimilaho") or 1754; Bety ceded Île Sainte-Marie to the French East India Company (30 July 1750); Zanahary '
         'succeeded in 1755, assassinated 1767; Iavy 1767–1791; Zakavola 1791, deposed by his subjects in 1803 with the help of Governor-General '
         'Magallon; Radama I took Toamasina in 1817.'),
    BTX=('betsimisaraka_independent', 'Betsimisaraka independent sources: "The Transformation of an Island Queen: Queen Béti of Madagascar", in A '
         'Companion to Global Queenship (Cambridge, 2021), chapter summary; Encyclopaedia Britannica, "Madagascar: Political evolution from 1650 to '
         '1810"; A. Bialuschewski, "Pirates, Malata, and the Betsimisaraka Confederation" (cited) (search extracts, 2026-11-30)',
         'https://www.cambridge.org/core/books/companion-to-global-queenship/transformation-of-an-island-queen-queen-beti-of-madagascar/FDA8C499F853DDDD098088BB85ED4A29',
         'In 1750 a French vessel carried orders to conclude an agreement with the king of Foulpointe, "Tamsimalo" (Ratsimilaho); the confederation '
         '"extended along more than 200 miles of coastline"; "After Ratsimilaho\'s death in 1750, the confederation began an abrupt, though prolonged, '
         'disintegration" (Britannica).'),
    MGW=('enwiki_madagascar_g15b8', 'English Wikipedia, "List of presidents of Madagascar", "Prime Minister of Madagascar" (rendered tables), "Malagasy '
         'Republic", "Democratic Republic of Madagascar", "Madagascar", "Demographics of Madagascar", "French Madagascar" (built-in browser, S330)',
         'https://en.wikipedia.org/wiki/List_of_presidents_of_Madagascar',
         'Presidents and prime ministers with dates as entered in the rows; Ratsimandrava 5–11 February 1975; Hyppolite Ramaroson several hours (17 '
         'March 2009); Manorohanta 18–20 December 2009; Zafisambo 6–20 October 2025; Rajaonarivelo 20 October 2025 – 9 March 2026; Rajaonarison from 15 '
         'March 2026; Randrianirina from 17 October 2025 as head of the Council of the Presidency for the Re-Foundation; UN population 1960 5.104, 1965 '
         '5.764, 1975 7.502, 1980 8.609, 1990 11.281, 1995 13.129, 2000 15.364, 2005 17.886, 2010 20.714 million; projections 2015 23.852, 2025 31.217.'),
    MJP=('mjp_madagascar', 'Digithèque MJP, constitutions of Madagascar 1959, 1975, 1992 (with the revision of 1995 described), 1998, 2007 and 2010 '
         '(built-in browser, S330)', 'https://mjp.univ-perp.fr/constit/mg.htm',
         '1959 art. 4: "le Président de la République, Chef du Gouvernement"; 1975: the president names the prime minister after consulting the Supreme '
         'Revolutionary Council; 1992: the National Assembly designates the prime minister (art. 90) and the president appoints the one it invested; '
         'the revision of 13 October 1995 (referendum of 17 September) changed art. 53 and 90; 1998 and 2007 art. 53: "Le président de la République '
         'nomme le premier ministre. Il met fin à ses fonctions pour toute cause déterminante"; 2010 art. 54: the president appoints the prime minister '
         'presented by the majority and "met fin aux fonctions du Premier ministre, soit sur la présentation par celui-ci de la démission du '
         'Gouvernement, soit en cas de faute grave ou de défaillance manifeste".'),
    NWS=('madagascar_news_2026', 'Madagascar 2025–2026: Al Jazeera, AllAfrica, Africanews, myjoyonline (15–16 March 2026: Rajaonarison appointed after '
         'Rajaonarivelo and the cabinet were dismissed on 9–10 March); CIA World Leaders (10 August 2026); The Rio Times (5 and 18 November 2026: the High '
         'Constitutional Court allowed a referendum before the presidential election; no date set); L\'Express de Madagascar (November 2026) (web search '
         '2026-11-30)', 'https://www.aljazeera.com/news/2026/3/16/madagascar-names-anticorruption-chief-as-pm-days-after-cabinet-dissolved',
         'Colonel Michael Randrianirina, President of the Refoundation of the Republic of Madagascar since 17 October 2025, with Prime Minister Mamitiana '
         'Rajaonarison since 15 March 2026; the transition to end with a new constitution (the Fifth Republic) and a presidential election in 2027.'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
CLIO = 'cliopatria'

# ------------------------------------------------------------------ vocabulary terms
for tid, en, zh, nen, nzh, g, src in [
        ('title.president_of_the_military_directorate_madagascar', 'President of the National Military Directorate', '全国军事执政团主席',
         'Head of the military directorate of Madagascar, February–June 1975', '马达加斯加军事执政团首脑，1975年2—6月', 'n', X2(MGW, WSM)),
        ('title.president_of_the_supreme_revolutionary_council_madagascar', 'President of the Supreme Revolutionary Council', '最高革命委员会主席',
         'Head of state and government of Madagascar, June–December 1975', '马达加斯加国家元首兼政府首脑，1975年6—12月', 'n', X2(MGW, WSM)),
        ('title.president_of_the_high_transitional_authority', 'President of the High Transitional Authority', '最高过渡当局主席',
         'Head of the transitional regime of Madagascar, 2009–2014', '马达加斯加过渡政权首脑，2009—2014年', 'n', X2(MGW, WSM)),
        ('title.president_of_the_refoundation_madagascar', 'President of the Refoundation of the Republic of Madagascar', '马达加斯加共和国重建总统',
         'Head of state of the military-led transition from October 2025', '2025年10月起军方主导之过渡期国家元首', 'n', X2(MGW, NWS))]:
    d.add_term('titles', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=g)
for tab, tid, en, zh, parent, nen, nzh, lvl, wiki, src in [
        ('ethnic_groups', 'eth.betsimisaraka', 'Betsimisaraka', '贝齐米萨拉卡人', 'eth.malagasy', 'The people of the east coast of Madagascar',
         '马达加斯加东海岸之民', 'people', 'Betsimisaraka people', BTW),
        ('ethnic_groups', 'eth.antankarana', 'Antankarana', '安坦卡拉纳人', 'eth.malagasy', 'The people of the far north of Madagascar, "people of the rocks"',
         '马达加斯加极北之民，意为“岩石之民”', 'people', 'Antankarana', ANW)]:
    d.add_term(tab, source=src, id=tid, en=en, zh=zh, parent=parent, note_en=nen, note_zh=nzh, level=lvl)
    d.request_wikidata(tab, tid, wiki)
PLACES = [('place.alasora', 'Alasora', '阿拉索拉', 'Andriamanelo\'s fortified capital south-east of Antananarivo', '安塔那那利佛东南安德里亚马内洛之设防都城',
           'Alasora', '阿拉索拉', 'MDG', 'Alasora', IMW),
          ('place.ambohimanga', 'Ambohimanga', '安布希曼加', 'The royal hill town of Avaradrano and, from 1794, the spiritual capital of Imerina',
           '阿瓦拉德拉诺之王城山，1794年起为伊默里纳之精神首都', 'Ambohimanga', '安布希曼加', 'MDG', 'Ambohimanga', IMW),
          ('place.marovoay', 'Marovoay', '马鲁沃艾', 'The capital of Boina from Ndramahatindriarivo (c. 1733)', '自恩德拉马哈廷德里亚里沃起（约1733年）博伊纳之都',
           'Marovoay', '马鲁沃艾', 'MDG', 'Marovoay', SKW),
          ('place.mahabo', 'Mahabo', '马哈博', 'Andriandahifotsy\'s capital inland from Morondava, the royal town of Menabe', '莫龙达瓦内陆安德里安达希福奇之都，梅纳贝之王城',
           'Mahabo', '马哈博', 'MDG', 'Mahabo', SKW),
          ('place.ambiky', 'Ambiky', '安比基', 'Toera\'s royal village on the Tsiribihina. Point entered by its town (no enwiki article for the site)',
           '齐里比希纳河畔托埃拉之王村。以所在之城定点（该地无英文维基专条）', 'Belon\'i Tsiribihina', '齐里比希纳河畔贝卢', 'MDG', '~Belon\'i Tsiribihina', SKW),
          ('place.foulpointe', 'Foulpointe', '富尔普安特', 'Ratsimilaho\'s capital on the east coast (Mahavelona)', '东海岸拉齐米拉胡之都（马哈韦卢纳）',
           'Mahavelona', '马哈韦卢纳', 'MDG', 'Mahavelona', BTW)]
for pid_, en, zh, nen, nzh, men, mzh, cc, wiki, src in PLACES:
    d.add_term('places', source=src, id=pid_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc)
    d.request_wikidata('places', pid_, wiki)

SRC = {IMR: X2(W, IMW, WSN, WSM, IMX), BOI: X2(W, SKW, WSN, SKX), MGR: X2(W, MGW, WSM, MJP), DRM: X2(W, MGW, WSM, MJP),
       RMG: X2(W, MGW, WSM, MJP, NWS)}


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [IMR, BOI, MGR, DRM, RMG]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. new polities (D5 a, D6 a, D7 a)
MNSRC = X2(W, SKW, WSN, SKX)
MEN = d.add_polity(fields=dict(region_id='reg.east_africa', evidence_tier='A', name_en='Kingdom of Menabe', name_zh='梅纳贝王国',
                               founder_en='Andriandahifotsy', founder_zh='安德里安达希福奇', present_day_codes='MDG'),
    spans=[dict(start=1660, end=1897, start_precision=CA, end_precision=XA, certainty=DP, source=MNSRC, note_en=TAG[0] +
        'The Sakalava kingdom of the Maroserana between the Mangoky and the Manambolo in western Madagascar, tested in S322 (C041). Start c. 1660 '
        '(D5 a): Andriandahifotsy, who made Mahabo his capital and Morondava his port and spread his rule north beyond the Mangoky with firearms bought '
        'in the slave trade, is the first king named in records of his time (Flacourt and his contemporaries call Menabe "the country of '
        'Andriandahifotsy"; Britannica dates the foundation to 1660). Traditional (nominal) start: c. 1600 (Andriamandazoala, who founded the kingdom '
        'on the Morondava before 1600 by tradition; Andriandahifotsy reigned "from 1610 according to tradition"). Andriamanetriarivo drove his '
        'brothers out (1683), one of whom founded Boina (P00851); the kings of Menabe and Boina together held most of western Madagascar in the 18th '
        'century and took tribute from the highlands. Radama I attacked in 1820 and 1821 and obtained Ramitraho\'s submission (1822), but his rule '
        'was "only nominal" and Menabe revolted (1825); after Ramitraho\'s death (1834) the Merina conquered the south, winning in 1846 and '
        'garrisoning the towns, while "the northern Menabe largely escaped Merina authority and stayed independent" under the same house. A French '
        'protectorate is dated 1860 by WorldStatesmen; no act of France on it before the conquest is recorded (R4). Ends (D5 a) with the French '
        'massacre of King Toera and his chiefs at Ambiky (30 August 1897); Ingereza resisted until 1902 without a state of his own. Nominal end: 1902 '
        '(Ingereza\'s resistance; the Sakalava royal lines of Menabe continue as traditional rulers). Evidence tier A (I4 v1.24): first contemporary '
        'record in the 1650s (Flacourt\'s account of the country of Andriandahifotsy).',
        note_zh=TAG[1] + '马达加斯加西部曼戈基河与马南博卢河之间马罗塞拉纳家族之萨卡拉瓦王国，S322（C041）检验。起始约1660年（D5 a）：以马哈博为都、莫龙达瓦为港，凭奴隶贸易所购火器将其统治北扩至'
        '曼戈基河以北之安德里安达希福奇，为同时代记载所载之首位国王（弗拉库尔及其同时代人称梅纳贝为“安德里安达希福奇之国”；大英百科定其建国于1660年）。传统（名义）起始：约1600年（依传说'
        '安德里亚曼达佐阿拉于1600年前建国于莫龙达瓦河畔；安德里安达希福奇“依传说自1610年”在位）。安德里亚马内特里亚里沃逐其诸弟（1683年），其一建立博伊纳（P00851）；18世纪梅纳贝与博伊纳'
        '诸王共据马达加斯加西部大半并向高原收贡。拉达马一世于1820与1821年进攻，使拉米特拉霍臣服（1822年），然其统治“仅属名义”，梅纳贝复叛（1825年）；拉米特拉霍卒（1834年）后梅里纳征服南部，'
        '1846年获胜并驻军诸城，而“梅纳贝北部大体未受梅里纳管辖，仍保持独立”，由同一家族统治。WorldStatesmen载1860年法国保护；未见法国在征服前据之施行任何行动（R4）。依D5 a止于法军于安比基'
        '屠杀托埃拉王及其首领（1897年8月30日）；英格雷扎抵抗至1902年，未建国家。名义终止：1902年（英格雷扎之抵抗；梅纳贝萨卡拉瓦王系作为传统统治者延续）。证据等级A（I4 v1.24）：最早同时代'
        '记载为17世纪50年代（弗拉库尔对安德里安达希福奇之国之记述）。')],
    phases=[P(1660, 1685, 'Andriandahifotsy\'s conquests', '安德里安达希福奇之征服',
              'From Andriandahifotsy\'s rule at Mahabo (c. 1660): the port of Morondava, the conquests north of the Mangoky with firearms from the '
              'slave trade, the tribute of the Mahafaly and the peoples of the interior, until his death (c. 1685).',
              '自安德里安达希福奇治于马哈博（约1660年）起：莫龙达瓦港，凭奴隶贸易所得火器征服曼戈基河以北，马哈法利人与内陆诸族之贡，至其卒（约1685年）止。'),
            P(1685, 1712, 'Andriamanetriarivo', '安德里亚马内特里亚里沃',
              'From Andriandahifotsy\'s death (c. 1685): Andriamanetriarivo\'s victory over his brothers, Andriamandisoarivo\'s march north to found '
              'Boina, the alliance of the two kingdoms and the control of the west-coast trade, until his death (c. 1712).',
              '自安德里安达希福奇卒（约1685年）起：安德里亚马内特里亚里沃胜其诸弟，安德里亚曼迪苏阿里武北上建立博伊纳，两国结盟并控制西海岸贸易，至其卒（约1712年）止。'),
            P(1712, 1822, 'The Sakalava hegemony and the succession wars', '萨卡拉瓦霸权与继承之战',
              'From Andriamanetriarivo\'s death (c. 1712): Andriandrainarivo (1718–1727) in the European accounts, the tribute of the highlands, civil '
              'wars at each death, the succession war of 1809 won by Ramitraho, until Radama I obtained his submission (1822).',
              '自安德里亚马内特里亚里沃卒（约1712年）起：欧洲记载中之安德里安德赖纳里沃（1718—1727年），高原之贡，每逢君主卒即有内战，1809年继承之战拉米特拉霍获胜，至拉达马一世使其臣服'
              '（1822年）止。'),
            P(1822, 1846, 'The Merina wars', '对梅里纳之战',
              'From Ramitraho\'s submission (1822): the revolt of 1825, Ramitraho\'s death and the Merina conquest of the south (1834), the pretender '
              'Kelisambay, until the Merina victory and garrisons (1846).',
              '自拉米特拉霍臣服（1822年）起：1825年复叛，拉米特拉霍卒与梅里纳征服南部（1834年），觊觎者凯利桑拜，至梅里纳获胜并驻军（1846年）止。'),
            P(1846, 1897, 'Northern Menabe', '北梅纳贝',
              'From the Merina victory in the south (1846): the kings of the north beyond Merina rule, the Merina expeditions of the 1870s, Toera and '
              'his half-brother Ingereza, the French conquest of Imerina, until the massacre at Ambiky (30 August 1897) (D5 a).',
              '自梅里纳于南部获胜（1846年）起：北部诸王在梅里纳统治之外，19世纪70年代梅里纳之远征，托埃拉与其异母兄英格雷扎，法国征服伊默里纳，至安比基屠杀（1897年8月30日）止（D5 a）。')],
    ratings={}, source=MNSRC, reason_en='S322 C041 tested (S330 D5 a): the Kingdom of Menabe, c. 1660–1897')

ANSRC = X2(W, ANW, WSN, ANX)
ANT = d.add_polity(fields=dict(region_id='reg.east_africa', evidence_tier='B', name_en='Antankarana Kingdom', name_zh='安坦卡拉纳王国',
                               founder_en='Andriantsirotso', founder_zh='安德里安齐罗措', present_day_codes='MDG'),
    spans=[dict(start=1692, end=1823, start_precision=CA, end_precision=YR, certainty=DP, source=ANSRC, note_en=TAG[0] +
        'The kingdom of the Zafin\'i\'fotsy kings over the peoples of the far north of Madagascar around the Ankarana massif, tested in S322 (C050). '
        'Start c. 1692 (D6 a): Andriantsirotso led the Zafin\'i\'fotsy north and "founded the Antankarana kingdom", declaring his sovereignty over the '
        'north, with an administration and military cooperation among the clans (enwiki, 1692–1710; WorldStatesmen dates his reign 1710 – c. 1750). '
        'Traditional (nominal) start: 1614 (Kozobe, the first Antankarana king of tradition, who split the north into five provinces for his sons). '
        'The kingdom paid tribute to Boina in the 18th century (no failure). Ends (D6 a) in 1823, when Radama I\'s army reduced the Ankarana caves '
        '(the first reduction, 1823) and Merina posts and administrators governed the land: "Tsialana I was forced to become a vassal of the Merina '
        'sovereign" (V1). Tsimiaro I tried to expel the Merina (1835–1837), took refuge in the Ankarana rocks and on Nosy Mitsio (1838–1840) and '
        'placed himself under French protection by the treaty of 5 April 1841, which France acted on (R4: possession of the islands). Nominal end: '
        '1895 (Tsialana II under French protection until the colony; the Antankarana kings continue as traditional rulers). Evidence tier B (I4 '
        'v1.24): the king-list before the Merina conquest is tradition (Lamboeny\'s 80-year reign is a sign of a schematic chronology); the first '
        'dated outside records are the Merina campaigns of 1823.',
        note_zh=TAG[1] + '马达加斯加极北安卡拉纳山周边扎芬伊福奇诸王之王国，S322（C050）检验。起始约1692年（D6 a）：安德里安齐罗措率扎芬伊福奇北迁，“建立安坦卡拉纳王国”，宣布对北方之主权，'
        '设行政并组织诸氏族之军事合作（英文维基1692—1710年；WorldStatesmen作1710年至约1750年）。传统（名义）起始：1614年（传说中首位安坦卡拉纳王科佐贝，分北方为五省予其诸子）。18世纪向'
        '博伊纳纳贡（不构成不符）。依D6 a止于1823年：拉达马一世之军攻克安卡拉纳洞穴（首次攻克，1823年），梅里纳哨所与官员治其地：“齐亚拉纳一世被迫为梅里纳君主之附庸”（V1）。齐米亚罗一世'
        '图逐梅里纳（1835—1837年），避入安卡拉纳岩区与诺西米佐岛（1838—1840年），依1841年4月5日之约受法国保护，法国据之施行（R4：占有诸岛）。名义终止：1895年（齐亚拉纳二世受法国保护至殖民地'
        '成立；安坦卡拉纳诸王作为传统统治者延续）。证据等级B（I4 v1.24）：梅里纳征服前之王表属传说（兰博埃尼在位80年显示其年代为推算）；最早有年代之外部记载为1823年梅里纳之征战。')],
    phases=[P(1692, 1790, 'Andriantsirotso and Lamboeny', '安德里安齐罗措与兰博埃尼',
              'From Andriantsirotso\'s kingdom in the north (c. 1692): the war with the Sakalava and the refuge at Maroantsetra, the clans united under '
              'one king, tribute to Boina, Lamboeny\'s long reign of tradition, until Tehimbola\'s accession (1790).',
              '自安德里安齐罗措于北方立国（约1692年）起：与萨卡拉瓦之战及避难马鲁安采特拉，诸氏族合于一王，向博伊纳纳贡，传说中兰博埃尼之长期在位，至特欣博拉即位（1790年）止。'),
            P(1790, 1823, 'Tehimbola to Tsialana I', '特欣博拉至齐亚拉纳一世',
              'From Tehimbola\'s accession (1790): Boanahajy and Tsialana I, the Merina advance to the north under Radama I, until the reduction of the '
              'Ankarana caves and the Merina administrators (1823) (D6 a).',
              '自特欣博拉即位（1790年）起：博阿纳哈吉与齐亚拉纳一世，梅里纳于拉达马一世时北进，至攻克安卡拉纳洞穴与梅里纳官员设治（1823年）止（D6 a）。')],
    ratings={}, source=ANSRC, reason_en='S322 C050 tested (S330 D6 a): the Antankarana Kingdom, c. 1692–1823')

BTSRC = X2(W, BTW, WSN, BTX)
BET = d.add_polity(fields=dict(region_id='reg.east_africa', evidence_tier='A', name_en='Betsimisaraka Confederation', name_zh='贝齐米萨拉卡联盟',
                               founder_en='Ratsimilaho', founder_zh='拉齐米拉胡', present_day_codes='MDG'),
    spans=[dict(start=1712, end=1803, start_precision=YR, end_precision=YR, certainty=PB, source=BTSRC, note_en=TAG[0] +
        'The union of the clans of the east coast of Madagascar under Ratsimilaho, son of a pirate and a local princess, and his line at Foulpointe, '
        'tested in S322 (C051). Start 1712 (D7 a): Ratsimilaho took Fenerive from the Tsikoa (Betanimena) and was elected king of all the '
        'Betsimisaraka at Foulpointe, then retook Tamatave and allied the southern Betsimisaraka and the Bezanozano, whose chiefs kept their rule and '
        'paid tribute; "by 1730 he was one of the most powerful kings of Madagascar". Traditional (nominal) start: 1712 (the stored start; the year of the '
        'capture of Fenerive and the election comes from later accounts, the first record of his time being of 1715). It is one kingdom under an elected and then hereditary paramount king, not a league of separate states (I5 v1.12). After his death '
        '(1750) his daughter Bety ceded Île Sainte-Marie to the French East India Company (30 July 1750); Zanahary (1755–1767), Iavy (1767–1791) and '
        'Zakavola (1791–1803) ruled a shrinking realm. Ends in 1803, when his subjects deposed Zakavola with the help of the French governor-general '
        'Magallon and the coast fell into anarchy (Zakavola was later killed); Radama I took Tamatave in 1817. Nominal end: 1828 (Jean René and his '
        'regent at Tamatave under Merina suzerainty until the annexation). Evidence tier A (I4 v1.24): first contemporary records 1715 (reports of '
        '"Simialoe", Toakafo\'s ally, read as Ratsimilaho) and 1750 (the French orders to treat with "Tamsimalo", king of Foulpointe).',
        note_zh=TAG[1] + '马达加斯加东海岸诸氏族于海盗与当地公主之子拉齐米拉胡及其一系治下之联合，都富尔普安特，S322（C051）检验。起始1712年（D7 a）：拉齐米拉胡自齐科阿人（贝塔尼梅纳）手中夺取'
        '费内里夫，于富尔普安特被推举为全体贝齐米萨拉卡之王，复夺塔马塔夫，与南贝齐米萨拉卡及贝扎诺扎诺结盟，其首领保留治权并纳贡；“至1730年已为马达加斯加最强诸王之一”。传统（名义）起始：1712年'
        '（即所存起始；攻取费内里夫与推举之年出自后世记述，其同时代最早记载为1715年）。此为由推举而后世袭之最高国王统治之一国，非诸国之同盟（I5 v1.12）。其卒（1750年）后其女贝蒂将圣玛丽岛割予法国东印度公司（1750年7月30日）；扎纳哈里（1755—1767年）、'
        '亚维（1767—1791年）与扎卡沃拉（1791—1803年）所治日蹙。止于1803年：其臣民借法国总督马加隆之助废扎卡沃拉，海岸陷于无政府（扎卡沃拉后被杀）；拉达马一世于1817年取塔马塔夫。名义终止：'
        '1828年（让·勒内及其摄政于梅里纳宗主下治塔马塔夫，至被兼并）。证据等级A（I4 v1.24）：最早同时代记载为1715年（关于托阿卡福盟友“西米亚洛”之报告，读为拉齐米拉胡）与1750年（法国命'
        '与富尔普安特王“坦西马洛”订约）。')],
    phases=[P(1712, 1750, 'Ratsimilaho', '拉齐米拉胡',
              'From Ratsimilaho\'s capture of Fenerive and his election at Foulpointe (1712): Tamatave retaken, the alliances with the southern '
              'Betsimisaraka and the Bezanozano, the rice, cattle and slave trade with the French islands, until his death (1750).',
              '自拉齐米拉胡夺取费内里夫并于富尔普安特被推举（1712年）起：复夺塔马塔夫，与南贝齐米萨拉卡及贝扎诺扎诺结盟，与法属诸岛之稻米、牛只与奴隶贸易，至其卒（1750年）止。'),
            P(1750, 1791, 'Bety, Zanahary and Iavy', '贝蒂、扎纳哈里与亚维',
              'From Ratsimilaho\'s death (1750): the cession of Île Sainte-Marie, Bety\'s exile, Zanahary\'s attacks on his own villages and his '
              'murder (1767), Iavy and the French slave trade, Benyovszky\'s settlement at Antongil Bay (1774–1786), until Iavy\'s death (1791).',
              '自拉齐米拉胡卒（1750年）起：割让圣玛丽岛，贝蒂流亡，扎纳哈里攻掠其本国村落并被杀（1767年），亚维与法国之奴隶贸易，贝尼奥夫斯基于安通吉尔湾之定居点（1774—1786年），至亚维卒'
              '（1791年）止。'),
            P(1791, 1803, 'Zakavola', '扎卡沃拉',
              'From Zakavola\'s accession (1791): the realm reduced to the country of Fenerive, until his subjects deposed him with French help (1803).',
              '自扎卡沃拉即位（1791年）起：疆土缩至费内里夫一带，至其臣民借法国之助废之（1803年）止。')],
    ratings={}, source=BTSRC, reason_en='S322 C051 tested (S330 D7 a): the Betsimisaraka Confederation, 1712–1803')
assert (MEN, ANT, BET) == ('P02365', 'P02366', 'P02367'), (MEN, ANT, BET)
NEWP = [MEN, ANT, BET]
SRC.update({MEN: MNSRC, ANT: ANSRC, BET: BTSRC})

# ------------------------------------------------------------------ 3. spans and re-phasing of the five polities in the data
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)

d.set_polity(IMR, source=SRC[IMR], enwiki='Imerina', wikidata='Q1071439', evidence_tier='B')
SP(IMR, 1, 1540, 1895, CA, XA, PB,
   'The kingdom of the Andriana of Imerina in the central highlands, from 1817 the Kingdom of Madagascar, which by 1840 ruled about two-thirds of the '
   'island. Start c. 1540 (D1 a): Andriamanelo, son of the Vazimba queen and of a Hova, made war on the Vazimba from his fortified capital at Alasora. '
   'Traditional (nominal) start: c. 1540 (the stored start is the traditional date: "traditionally credited with founding Imerina in 1540"; the '
   'kings before him and the Vazimba queens Rafohy and Rangita are legend). Andrianjaka took Analamanga and founded Antananarivo (c. 1610); '
   'Andriamasinavalona divided the kingdom among four sons (c. 1710), whose principalities fought for 77 years (a phase with the kings of '
   'Antananarivo and Ambohidratrimo as rival claimants; the Ambohimanga line is followed, S322 under S284 R3 a). Andrianampoinimerina seized '
   'Ambohimanga (1787) and reunited Imerina (1793–1797); Radama I was recognised by Britain as King of Madagascar (23 October 1817) and took the '
   'coasts. From 1863 the prime ministers governed (D2 a). By the treaty of 17 December 1885 the French text gave France the representation of '
   'Madagascar in all its foreign relations through a resident-general, while the queen and Rainilaiarivony denied it was a protectorate; the '
   'resident arrived in 1886 and Britain dealt through him, but the court never recognised his communications, kept its own envoys and refused the '
   'protectorate in 1894: the treaty was not acted on in a way the court obeyed (R4; D3 a). Ends with the French conquest: Antananarivo taken on 30 '
   'September 1895 and the protectorate accepted by treaty on 1 October 1895 (I2). Nominal end: 1897 (Ranavalona III reigned under the '
   'protectorate and the colony of 1896 until she was exiled and the monarchy abolished, 28 February 1897). Evidence tier B (I4 v1.24; D1 a): the '
   'first contemporary record of the kingdom is Mayeur\'s journey (1777), long after the midpoint (1717); the earlier reigns are known from the '
   'royal traditions compiled in the 19th century (Tantara ny Andriana).',
   '伊默里纳中央高原安德里亚纳之王国，1817年起称马达加斯加王国，至1840年统治全岛约三分之二。起始约1540年（D1 a）：瓦金巴女王与霍瓦人之子安德里亚马内洛据设防都城阿拉索拉，征伐瓦金巴人。'
   '传统（名义）起始：约1540年（所存起始即传统年代：“传统上认为于1540年建立伊默里纳”；其前诸王及瓦金巴女王拉福希与兰吉塔属传说）。安德里安贾卡取阿纳拉曼加，建安塔那那利佛（约1610年）；'
   '安德里亚马西纳瓦洛纳分国于四子（约1710年），诸公国相争77年（列为一阶段，安塔那那利佛与安布希德拉特里莫诸王为对立君主；以安布希曼加一系承续，S322依S284 R3 a）。安德里亚南普安梅里纳夺取'
   '安布希曼加（1787年），重新统一伊默里纳（1793—1797年）；拉达马一世获英国承认为马达加斯加国王（1817年10月23日），并取沿海诸地。1863年起由首相执政（D2 a）。依1885年12月17日之约，法文本'
   '使法国经总驻扎官代表马达加斯加一切对外关系，而女王与赖尼莱阿里武尼否认其为保护关系；驻扎官于1886年到任，英国经其往来，然朝廷始终不承认其所传文书，自遣使节，并于1894年拒绝保护：'
   '该约未以朝廷所服从之方式施行（R4；D3 a）。止于法国征服：1895年9月30日攻陷安塔那那利佛，10月1日以条约接受保护（I2）。名义终止：1897年（拉纳瓦洛娜三世于保护国与1896年殖民地下在位，'
   '至1897年2月28日被流放、君主制被废）。证据等级B（I4 v1.24；D1 a）：该王国最早之同时代记载为马耶尔之行（1777年），远晚于中点（1717年）；此前诸王见于19世纪编纂之王室传说（《安德里亚纳史》）。')

d.set_polity(BOI, source=SRC[BOI], enwiki='Boina Kingdom', wikidata='Q557842')
SP(BOI, 1, 1690, 1824, CA, YR, PB,
   'The northern Sakalava kingdom of the Maroserana on the north-west coast of Madagascar, with its capital at Tongay on Boina Bay and from about '
   '1733 at Marovoay, and Majunga (Mahajanga) as its port. Start c. 1690: Andriamandisoarivo (Tsimanata), driven from Menabe by his brother, '
   'conquered the Antalaotra towns (1685) and founded the kingdom. Traditional (nominal) start: c. 1690 (the stored start is the traditional date, given in both lists read; "Sakalava empire" has the conquest from 1685). Under '
   'Toakafo (c. 1720–1730) it may have held the whole northern third of the island, and Antankarana and the Merina princes paid it tribute; Ravahiny '
   '(1778–1808) kept the coast at peace and made alliances with the Comorian and East African sultans. Ends (D4 a) in 1824, when Radama I took '
   'Majunga from Andriantsoly, placed a Merina governor and garrison there and drove him out (the expedition of May 1824); "the lack of a supreme '
   'ruler in Iboina caused it to rapidly fragment". Andriantsoly failed to return (1828–1832) and went to Mayotte; his sister Oantitsy (to 1836) and '
   'her daughter Tsiomeko held the remnant until Ranavalona\'s attack (1835) drove them to the islands. Nominal end: 1840 (Tsiomeko ceded Nosy Be '
   'and part of the mainland to France; the Bemihisatra and Bemazava lines continue, X1464). Evidence tier A (I4 v1.24): first contemporary records '
   'in the 1690s–1715 (the pirates\' and traders\' reports of the Boina kings; reports of 1715 on Toakafo).',
   '马达加斯加西北海岸马罗塞拉纳家族之北萨卡拉瓦王国，都博伊纳湾之通盖，约1733年起都马鲁沃艾，以马任加（马哈赞加）为港。起始约1690年：为其兄逐出梅纳贝之安德里亚曼迪苏阿里武（齐马纳塔）'
   '征服安塔劳特拉诸镇（1685年）而建国。传统（名义）起始：约1690年（所存起始即传统年代，所读两份王表皆同；《萨卡拉瓦帝国》作1685年起征服）。托阿卡福时（约1720—1730年）或据全岛北部三分之一，安坦卡拉纳与梅里纳诸王子向其纳贡；拉瓦希尼'
   '（1778—1808年）保海岸安宁，与科摩罗及东非诸苏丹结盟。依D4 a止于1824年：拉达马一世自安德里安措利手中夺取马任加，设梅里纳总督与驻军，逐之（1824年5月之远征）；“伊博伊纳无最高统治者，'
   '遂迅速分裂”。安德里安措利返国未果（1828—1832年），往马约特；其妹奥安蒂齐（至1836年）及其女齐奥梅科据残余之地，至拉纳瓦洛娜进攻（1835年）将其逐往诸岛。名义终止：1840年（齐奥梅科'
   '将诺西贝及部分本岛之地割予法国；贝米希萨特拉与贝马扎瓦两系延续，X1464）。证据等级A（I4 v1.24）：最早同时代记载为1690年代至1715年（海盗与商人关于博伊纳诸王之报告；1715年关于托阿卡福之报告）。')

d.set_polity(MGR, source=SRC[MGR], enwiki='Malagasy Republic', wikidata='Q6740997', founder_en='Philibert Tsiranana', founder_zh='菲利贝尔·齐拉纳纳')
SP(MGR, 1, 1960, 1975, XA, XA, CT,
   'The First Republic of Madagascar from independence (26 June 1960). Nominal start: 1958 (the Malagasy Republic proclaimed on 14 October 1958 as '
   'a member state of the French Community, autonomous but not independent: I2). Tsiranana\'s presidential republic under the constitution of 1959 '
   '(the president head of the government) gave way, after the rotaka of May 1972, to the military government of General Ramanantsoa (full powers '
   'from 18 May 1972, confirmed by the referendum of 8 October 1972), the National Military Directorate (February–June 1975) and the Supreme '
   'Revolutionary Council of Didier Ratsiraka (from 15 June 1975). Ends with the Democratic Republic proclaimed under the Charter of the Socialist '
   'Revolution, approved by referendum on 21 December 1975 (v1.14). The state lived on as the Democratic Republic (P01253), so no later end is recorded '
   'for it.',
   '马达加斯加第一共和国，自独立（1960年6月26日）起。名义起始：1958年（1958年10月14日宣布之马尔加什共和国为法兰西共同体成员国，自治而未独立：I2）。齐拉纳纳依1959年宪法之总统制共和国'
   '（总统兼政府首脑）于1972年5月“罗塔卡”运动后让位于拉马南措阿将军之军政府（1972年5月18日起掌全权，经1972年10月8日公投确认）、全国军事执政团（1975年2—6月）与迪迪埃·拉齐拉卡之最高革命'
   '委员会（1975年6月15日起）。止于依公投（1975年12月21日）通过之《社会主义革命宪章》宣布之民主共和国（v1.14）。国家以民主共和国（P01253）延续，故不另记其后之终止。')

d.set_polity(DRM, source=SRC[DRM], enwiki='Democratic Republic of Madagascar', wikidata='Q3456447')
SP(DRM, 1, 1975, 1992, XA, XA, CT,
   'Didier Ratsiraka\'s Democratic Republic of Madagascar, a socialist state under the Charter of the Malagasy Socialist Revolution and the '
   'constitution approved by referendum on 21 December 1975 and promulgated on 31 December (v1.14). The stored start is the proclamation itself (no '
   'earlier start is claimed). From 29 December 1976 the National Front for the Defence of the Revolution (FNDR), led by Ratsiraka\'s AREMA, was the '
   'only legal political organisation; multiparty politics were allowed from March 1990, and the Panorama Convention (31 October 1991) set up the '
   'High Authority of the State under Albert Zafy beside the president. Ends with the constitution of the Third Republic, approved by referendum '
   'on 19 August 1992 and promulgated on 18 September (v1.14). The state lived on as the Republic of Madagascar (P01332), so no later end is recorded '
   'for it.',
   '迪迪埃·拉齐拉卡之马达加斯加民主共和国，依《马达加斯加社会主义革命宪章》及1975年12月21日公投通过、12月31日颁布之宪法为社会主义国家（v1.14）。所存起始即宣布本身（未有更早之起始）。'
   '1976年12月29日起以拉齐拉卡之马达加斯加革命先锋队为首之保卫革命全国阵线为唯一合法政治组织；1990年3月起允许多党，帕诺拉马协定（1991年10月31日）于总统之外设阿尔贝·扎菲领导之国家最高'
   '权力机构。止于1992年8月19日公投通过、9月18日颁布之第三共和国宪法（v1.14）。国家以马达加斯加共和国（P01332）延续，故不另记其后之终止。')

d.set_polity(RMG, source=SRC[RMG], enwiki='Madagascar', wikidata='Q1019', founder_en='Albert Zafy', founder_zh='阿尔贝·扎菲')
SP(RMG, 1, 1992, '', XA, '', CT,
   'The Republic of Madagascar from the constitution of the Third Republic (promulgated 18 September 1992), which ended the socialist order '
   '(v1.14). The stored start is the constitution itself (no earlier start is claimed). Phases follow the government type (A.3; D8): the transition '
   'under the Panorama Convention (to March 1993), the premier-presidential text of 1992, the presidential revisions of 1995, 1998 and 2007, the '
   'crisis of 2002 with rival presidents (Ratsiraka a rival claimant, S217 R3 a), the High Transitional Authority after the coup of March 2009, the '
   'Fourth Republic (constitution of 11 December 2010, in force with the elected president of January 2014) and the military-led Refoundation '
   'after the takeover of 14 October 2025 (Colonel Michael Randrianirina; a new constitution and elections are promised for 2027). The state '
   'continues, so no end is recorded.',
   '马达加斯加共和国，自第三共和国宪法（1992年9月18日颁布）起，终结社会主义秩序（v1.14）。所存起始即该宪法本身（未有更早之起始）。阶段依政体划分（A.3；D8）：帕诺拉马协定下之过渡（至1993年3月）、'
   '1992年总理—总统制宪法文本、1995、1998与2007年之总统制修宪、2002年对立总统之危机（拉齐拉卡为对立者，S217 R3 a）、2009年3月政变后之最高过渡当局、第四共和国（2010年12月11日宪法，'
   '2014年1月民选总统就职后施行）以及2025年10月14日接管后军方主导之“重建”（米夏埃尔·兰德里安尼里纳上校；承诺2027年制定新宪法并举行选举）。国家延续，故未记终止。')

PH = {}
PH[IMR] = d.rephase(IMR, [
    P(1540, 1612, 'Andriamanelo and Ralambo', '安德里亚马内洛与拉兰博',
      'From Andriamanelo\'s war on the Vazimba from Alasora (c. 1540): the fortified rova, the andriana caste, Ralambo\'s name of Imerina, his '
      'standing army, capitation tax and royal sampy, until Andrianjaka\'s accession (1612).',
      '自安德里亚马内洛据阿拉索拉征伐瓦金巴人（约1540年）起：设防王宫，安德里亚纳等级，拉兰博定名伊默里纳，其常备军、人头税与王室护符，至安德里安贾卡即位（1612年）止。'),
    P(1612, 1710, 'The kingdom at Antananarivo', '都于安塔那那利佛之王国',
      'From Andrianjaka\'s accession (1612): the capture of Analamanga and the Rova of Antananarivo, firearms from the coast, the twelve sacred '
      'hills, the kings to Andriamasinavalona, his expansion and his new noble castes, until the division of Imerina (c. 1710).',
      '自安德里安贾卡即位（1612年）起：取阿纳拉曼加并建安塔那那利佛王宫，自沿海获火器，十二圣山，至安德里亚马西纳瓦洛纳诸王，其扩张与新设贵族等级，至伊默里纳分国（约1710年）止。'),
    P(1710, 1787, 'The division of Imerina', '伊默里纳之分裂',
      'From Andriamasinavalona\'s division among his four sons (c. 1710): Avaradrano at Ambohimanga (the line followed), Antananarivo, '
      'Ambohidratrimo and Ambohitrabiby, annexed by Ambohimanga after his death; 77 years of war and Sakalava tribute, until Andrianampoinimerina '
      'seized Ambohimanga (1787) (D1 a).',
      '自安德里亚马西纳瓦洛纳分国于四子（约1710年）起：安布希曼加之阿瓦拉德拉诺（所承续之一系）、安塔那那利佛、安布希德拉特里莫与其卒后为安布希曼加所并之安布希特拉比比；77年战乱与向萨卡拉瓦'
      '纳贡，至安德里亚南普安梅里纳夺取安布希曼加（1787年）止（D1 a）。'),
    P(1787, 1810, 'Andrianampoinimerina\'s reunification', '安德里亚南普安梅里纳之重新统一',
      'From Andrianampoinimerina\'s seizure of Ambohimanga (1787): the conquest of Antananarivo (1793) and the capital moved there (1794), the '
      'reconquest of Antananarivo and Ambohidratrimo (1797), the six toko, the Betsileo kingdoms, until his death (1810).',
      '自安德里亚南普安梅里纳夺取安布希曼加（1787年）起：征服安塔那那利佛（1793年）并迁都于此（1794年），再征安塔那那利佛与安布希德拉特里莫（1797年），六省之制，贝齐雷奥诸王国，至其卒'
      '（1810年）止。'),
    P(1810, 1828, 'Radama I and the Kingdom of Madagascar', '拉达马一世与马达加斯加王国',
      'From Radama I\'s accession (1810): the treaty with Britain and the title of King of Madagascar (1817), the army trained by British officers, '
      'the taking of Tamatave (1817), Menabe\'s submission (1822) and Majunga (1824), the missionaries\' schools, until his death (27 July 1828).',
      '自拉达马一世即位（1810年）起：与英国订约并获马达加斯加国王之号（1817年），英国军官训练之军队，取塔马塔夫（1817年），梅纳贝臣服（1822年）与马任加（1824年），传教士之学校，至其卒'
      '（1828年7月27日）止。'),
    P(1828, 1861, 'Ranavalona I', '拉纳瓦洛娜一世',
      'From Ranavalona I\'s accession (August 1828): the end of the British alliance, the campaigns against the Sakalava, Betsimisaraka and '
      'Antankarana, forced labour and the persecution of Christians, the French and British attack on Tamatave (1845), until her death (16 August 1861).',
      '自拉纳瓦洛娜一世即位（1828年8月）起：终止英国同盟，征伐萨卡拉瓦、贝齐米萨拉卡与安坦卡拉纳，强制劳役与迫害基督徒，英法攻塔马塔夫（1845年），至其卒（1861年8月16日）止。'),
    P(1861, 1863, 'Radama II', '拉达马二世',
      'From Radama II\'s accession (16 August 1861): freedom of religion, the Lambert Charter and the treaties with France and Britain, until he was '
      'strangled in the coup of 12 May 1863.',
      '自拉达马二世即位（1861年8月16日）起：宗教自由，兰贝尔特许状与对英法之约，至其于1863年5月12日之政变中被缢杀止。',
      short=('a reign of under two years ended by the coup', '不足两年之在位以政变告终')),
    P(1863, 1883, 'The government of the prime ministers', '首相执政',
      'From the coup of May 1863 (D2 a): Rasoherina on the throne on condition that the prime minister held the government and foreign affairs, '
      'Rainilaiarivony from 1864, the treaties with Britain, the United States and France, the conversion of Ranavalona II and the burning of the '
      'sampy (1869), the code of 305 articles (1881), until Ranavalona II\'s death (13 July 1883).',
      '自1863年5月政变（D2 a）起：拉索赫里娜以首相掌政府与外交为条件登位，1864年起赖尼莱阿里武尼，与英美法之约，拉纳瓦洛娜二世皈依并焚护符（1869年），305条法典（1881年），至拉纳瓦洛娜二世卒'
      '（1883年7月13日）止。'),
    P(1883, 1895, 'Ranavalona III and the French wars', '拉纳瓦洛娜三世与对法战争',
      'From Ranavalona III\'s accession (13 July 1883): the first Franco-Hova war and the treaty of 17 December 1885, the resident-general\'s '
      'contested claims, the Anglo-French agreement (1890), the rupture of November 1894 and the second war, until Antananarivo fell and the '
      'protectorate was accepted (30 September – 1 October 1895) (D3 a).',
      '自拉纳瓦洛娜三世即位（1883年7月13日）起：第一次法国—霍瓦战争与1885年12月17日之约，总驻扎官之争议主张，英法协定（1890年），1894年11月断交与第二次战争，至安塔那那利佛陷落并接受保护'
      '（1895年9月30日至10月1日）止（D3 a）。')],
    source=SRC[IMR], reason='S330: re-cut under §1a; span c. 1540–1895 kept (D1 a, D3 a)')
PH[BOI] = d.rephase(BOI, [
    P(1690, 1730, 'Andriamandisoarivo and Toakafo', '安德里亚曼迪苏阿里武与托阿卡福',
      'From Andriamandisoarivo\'s conquest of the north-west (c. 1690): the capital at Tongay and the port of Majunga, the pirates and the '
      'Antalaotra traders, Toakafo\'s hegemony over the northern third of the island, until his death (c. 1730).',
      '自安德里亚曼迪苏阿里武征服西北（约1690年）起：都通盖，港马任加，海盗与安塔劳特拉商人，托阿卡福对全岛北部三分之一之霸权，至其卒（约1730年）止。'),
    P(1730, 1778, 'Marovoay and the contested successions', '马鲁沃艾与继承之争',
      'From Ndramahatindriarivo\'s accession and the capital moved to Marovoay (c. 1730): the split of the royal line into the Bemihisatra and '
      'Bemazava branches, the raids on Antongil Bay and the wars with the French, six rulers in eleven years (1767–1778), until Ravahiny\'s accession (1778).',
      '自恩德拉马哈廷德里亚里沃即位并迁都马鲁沃艾（约1730年）起：王系分为贝米希萨特拉与贝马扎瓦两支，袭掠安通吉尔湾并与法国交战，十一年间六易其主（1767—1778年），至拉瓦希尼即位（1778年）止。'),
    P(1778, 1808, 'Queen Ravahiny', '拉瓦希尼女王',
      'From Ravahiny\'s accession (1778): peace and prosperity on the west coast, the alliances with the Comorian and East African sultans, the '
      'spread of Islam, Andrianampoinimerina\'s failed attacks, until her death (1808).',
      '自拉瓦希尼即位（1778年）起：西海岸之安宁与繁荣，与科摩罗及东非诸苏丹结盟，伊斯兰教传布，安德里亚南普安梅里纳之进攻未果，至其卒（1808年）止。'),
    P(1808, 1824, 'Tsimalomo, Andriantsoly and the Merina conquest', '齐马洛莫、安德里安措利与梅里纳之征服',
      'From Ravahiny\'s death (1808): Maka\'s claim, Tsimalomo, the British alliance with Radama I (1817), Andriantsoly\'s conversion to Islam, until '
      'Radama took Majunga (1824) (D4 a).',
      '自拉瓦希尼卒（1808年）起：马卡之争位，齐马洛莫，英国与拉达马一世结盟（1817年），安德里安措利皈依伊斯兰教，至拉达马取马任加（1824年）止（D4 a）。')],
    source=SRC[BOI], reason='S330: re-cut under §1a; end 1824 (D4 a)')
PH[MGR] = d.rephase(MGR, [
    P(1960, 1972, 'Tsiranana\'s First Republic', '齐拉纳纳之第一共和国',
      'From independence (26 June 1960): Tsiranana\'s presidential government with the PSD, the co-operation agreements with France, the peasant '
      'revolt in the south (1971), until the rotaka and the transfer of power to General Ramanantsoa (18 May 1972).',
      '自独立（1960年6月26日）起：齐拉纳纳与社会民主党之总统制政府，与法国之合作协定，南部农民起事（1971年），至“罗塔卡”运动与权力移交拉马南措阿将军（1972年5月18日）止。'),
    P(1972, 1975, 'The military government', '军政府',
      'From Ramanantsoa\'s full powers (18 May 1972): the referendum of October 1972, the revision of the agreements with France and the leaving of '
      'the franc zone, Ratsimandrava\'s six days and his assassination (February 1975), the National Military Directorate and the Supreme '
      'Revolutionary Council (June 1975), until the Democratic Republic was proclaimed (December 1975).',
      '自拉马南措阿掌全权（1972年5月18日）起：1972年10月公投，修订对法协定并退出法郎区，拉齐曼德拉瓦之六日与其遇刺（1975年2月），全国军事执政团与最高革命委员会（1975年6月），至宣布民主'
      '共和国（1975年12月）止。',
      short=('three years of military rule before the Democratic Republic', '民主共和国之前三年军政'))],
    source=SRC[MGR], reason='S330: re-cut by government type (A.3)')
PH[DRM] = d.rephase(DRM, [
    P(1975, 1990, 'The socialist revolution', '社会主义革命',
      'From the Charter of the Socialist Revolution (December 1975): the FNDR as the only legal political organisation (1976), nationalisations, '
      'malgachisation, the economic crisis and the IMF programmes of the 1980s, until multiparty politics were allowed (March 1990).',
      '自《社会主义革命宪章》（1975年12月）起：保卫革命全国阵线为唯一合法政治组织（1976年），国有化，马达加斯加化，20世纪80年代之经济危机与国际货币基金组织计划，至允许多党（1990年3月）止。'),
    P(1990, 1992, 'The democratic opening', '民主开放',
      'From the restoration of multiparty politics (March 1990): the Forces Vives strikes, the shooting at Iavoloha (10 August 1991), the Panorama '
      'Convention and the High Authority of the State (31 October 1991), until the constitution of the Third Republic (August–September 1992).',
      '自恢复多党（1990年3月）起：“生力军”罢工，伊阿沃洛哈枪击（1991年8月10日），帕诺拉马协定与国家最高权力机构（1991年10月31日），至第三共和国宪法（1992年8—9月）止。',
      short=('two years of transition to the Third Republic', '向第三共和国过渡之两年'))],
    source=SRC[DRM], reason='S330: re-cut by government type (A.3)')
PH[RMG] = d.rephase(RMG, [
    P(1992, 1993, 'The transition under the Panorama Convention', '帕诺拉马协定下之过渡',
      'From the constitution of the Third Republic (September 1992): Ratsiraka still president with Razanamasy\'s government and the High Authority '
      'of the State, the elections of November 1992 and February 1993, until Zafy took office (27 March 1993).',
      '自第三共和国宪法（1992年9月）起：拉齐拉卡仍任总统，拉扎纳马西政府与国家最高权力机构并存，1992年11月与1993年2月选举，至扎菲就职（1993年3月27日）止。',
      short=('the months between the constitution and the elected president', '宪法颁布至民选总统就职之数月')),
    P(1993, 1995, 'Zafy\'s Third Republic', '扎菲之第三共和国',
      'From Zafy\'s inauguration (27 March 1993): the prime minister designated by the National Assembly (Ravony), the conflicts between president '
      'and prime minister, until the constitutional referendum of 17 September 1995.',
      '自扎菲就职（1993年3月27日）起：国民议会指定之总理（拉沃尼），总统与总理之冲突，至1995年9月17日修宪公投止。',
      short=('the premier-presidential text in force until the revision of 1995', '总理—总统制文本施行至1995年修宪')),
    P(1995, 2002, 'The presidential revisions', '总统制修宪',
      'From the referendum of 1995: the president appointing the prime minister, Zafy\'s impeachment (September 1996) and Ratsirahonana\'s interim, '
      'Ratsiraka\'s return (February 1997) and the revision of 1998 with autonomous provinces, until the disputed election of December 2001 and the '
      'crisis of 2002.',
      '自1995年公投起：总统任命总理，扎菲被弹劾（1996年9月）与拉齐拉霍纳纳之临时执政，拉齐拉卡复任（1997年2月）与1998年设自治省之修宪，至2001年12月之争议选举与2002年危机止。',
      short=('seven years under the revisions, ended by the crisis of 2002', '修宪后七年，以2002年危机告终')),
    P(2002, 2009, 'Ravalomanana\'s presidency', '拉瓦卢马纳纳之总统任期',
      'From the crisis of 2002: Ravalomanana proclaimed president (22 February), confirmed after the recount (6 May) and holding the island after '
      'Ratsiraka left (5 July 2002), the revision of 2007, until the coup of 17 March 2009.',
      '自2002年危机起：拉瓦卢马纳纳自宣为总统（2月22日），重新计票后获确认（5月6日），拉齐拉卡出走（2002年7月5日）后据有全岛，2007年修宪，至2009年3月17日政变止。',
      short=('seven years between the crisis of 2002 and the coup of 2009', '2002年危机至2009年政变之七年')),
    P(2009, 2014, 'The High Transitional Authority', '最高过渡当局',
      'From the coup of 17 March 2009: Rajoelina\'s High Transitional Authority, the Maputo and Addis Ababa accords, the constitution of the Fourth '
      'Republic adopted by referendum (17 November 2010), the road map of 2011, until the elected president took office (25 January 2014).',
      '自2009年3月17日政变起：拉乔利纳之最高过渡当局，马普托与亚的斯亚贝巴协定，第四共和国宪法经公投通过（2010年11月17日），2011年路线图，至民选总统就职（2014年1月25日）止。',
      short=('the five years of the transitional regime', '过渡政权之五年')),
    P(2014, 2025, 'The Fourth Republic', '第四共和国',
      'From Rajaonarimampianina\'s inauguration (25 January 2014): the constitution of 2010 in force, the crisis of 2018, Rajoelina\'s presidencies '
      '(2019–2023, 2023–2025) with the interims of 2018–2019 and 2023, until the Gen Z protests and the military takeover (14 October 2025).',
      '自拉乔纳里马曼皮亚尼纳就职（2014年1月25日）起：2010年宪法施行，2018年危机，拉乔利纳两任总统（2019—2023年、2023—2025年）及2018—2019年与2023年之临时执政，至“Z世代”抗议与军方接管'
      '（2025年10月14日）止。'),
    P(2025, '', 'The Refoundation', '重建',
      'From the military takeover (14 October 2025): Colonel Randrianirina sworn in as President of the Refoundation (17 October), the civilian '
      'prime ministers Rajaonarivelo (October 2025) and Rajaonarison (March 2026), the national consultations towards a new constitution and the '
      'elections promised for 2027.',
      '自军方接管（2025年10月14日）起：兰德里安尼里纳上校宣誓就任重建总统（10月17日），文官总理拉乔纳里韦卢（2025年10月）与拉乔纳里松（2026年3月），为新宪法进行之全国协商，承诺于2027年举行选举。',
      short=('the military-led transition in progress', '进行中之军方主导过渡'))],
    source=SRC[RMG], reason='S330: re-cut by government type (A.3; D8 a)')

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=YR, ep=YR, role=None, acting=F, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=acting, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=YR, ep=YR, role='monarch', acting=F, **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
K, Q, PRES, PM = 'title.king', 'title.queen', 'title.president', 'title.prime_minister'
TRAD = ('reign dates of the royal traditions (enwiki; not in WorldStatesmen, whose Imerina list starts c. 1675)', '王室传说之在位年代（英文维基；WorldStatesmen之伊默里纳王表始于约1675年）')

# --- Imerina: enwiki ("Imerina", the king articles) against WorldStatesmen ("Ambohimanga (Imerina)", "Tananarive", "Ambohidratrimo", "Madagascar")
chk(IMR, 'R015374', 1540, 1575, DP, 'Andriamanelo, founder; ' + TRAD[0], '安德里亚马内洛，建国者；' + TRAD[1], K, sp=CA, ep=CA)
chk(IMR, 'R015375', 1575, 1612, DP, 'Ralambo, who first named Imerina; ' + TRAD[0], '拉兰博，首定伊默里纳之名；' + TRAD[1], K, sp=CA, ep=CA)
chk(IMR, 'R015376', 1612, 1630, DP, 'Andrianjaka, who took Analamanga and founded the Rova of Antananarivo; ' + TRAD[0],
    '安德里安贾卡，取阿纳拉曼加并建安塔那那利佛王宫；' + TRAD[1], K, sp=CA, ep=CA)
chk(IMR, 'R015377', 1630, 1650, DP, 'Andriantsitakatrandriana; ' + TRAD[0], '安德里安齐塔卡特兰德里亚纳；' + TRAD[1], K, sp=CA, ep=CA)
chk(IMR, 'R015378', 1650, 1670, DP, 'Andriantsimitoviaminandriandehibe, who died in 1670 ("Andriamasinavalona"); ' + TRAD[0],
    '安德里安齐米托维亚米南德里安德希贝，卒于1670年（《安德里亚马西纳瓦洛纳》）；' + TRAD[1], K, sp=CA)
chk(IMR, 'R015379', 1670, 1675, DP, 'Andrianjaka Razakatsitakatrandriana, the elder son named king in 1670, deposed in favour of his brother ("Andriamasinavalona")',
    '安德里安贾卡·拉扎卡齐塔卡特兰德里亚纳，1670年立为王之长子，被废而立其弟（《安德里亚马西纳瓦洛纳》）', K, ep=CA)
chk(IMR, 'R015380', 1675, 1710, PB, 'Andriamasinavalona (Andrianjakanavalondambo), 1675–1710 (enwiki; WorldStatesmen c. 1675 – c. 1710); divided the kingdom among four sons',
    '安德里亚马西纳瓦洛纳（安德里安贾卡纳瓦隆丹博），1675—1710年（英文维基；WorldStatesmen约1675年至约1710年）；分国于四子', K, sp=CA, ep=CA,
    alt_name_en='Andrianjakanavalondambo', alt_name_zh='安德里安贾卡纳瓦隆丹博')
chk(IMR, 'R015381', 1710, 1730, PB, 'King of Avaradrano at Ambohimanga, the line followed (WorldStatesmen "Andriantsimitoviaminiandriandrazaka", c. 1710 – c. 1730; enwiki gives him the largest share)',
    '安布希曼加阿瓦拉德拉诺之王，所承续之一系（WorldStatesmen作约1710年至约1730年；英文维基称其得地最多）', K, sp=CA, ep=CA)
chk(IMR, 'R015382', 1730, 1770, PB, 'Andriambelomasina of Ambohimanga, c. 1730 – c. 1770 (WorldStatesmen; enwiki "Andrianampoinimerina")',
    '安布希曼加之安德里安贝卢马西纳，约1730年至约1770年（WorldStatesmen；英文维基《安德里亚南普安梅里纳》）', K, sp=CA, ep=CA)
chk(IMR, 'R015383', 1770, 1787, PB, 'Andrianjafy, king of Avaradrano 1770–1787, expelled by his nephew (enwiki; WorldStatesmen c. 1770–1787)',
    '安德里安贾菲，阿瓦拉德拉诺之王1770—1787年，为其甥所逐（英文维基；WorldStatesmen约1770—1787年）', K, sp=CA)
chk(IMR, 'R015384', 1787, 1810, CT, 'Andrianampoinimerina (Ramboasalama), 1787–1810 (enwiki; WorldStatesmen)', '安德里亚南普安梅里纳（拉姆布阿萨拉马），1787—1810年（英文维基；WorldStatesmen）',
    K, alt_name_en='Ramboasalama', alt_name_zh='拉姆布阿萨拉马')
chk(IMR, 'R015385', 1810, 1828, CT, 'Radama I, 1810 – 27 July 1828; King of Madagascar by the treaty with Britain of 23 October 1817 (enwiki; WorldStatesmen)',
    '拉达马一世，1810年—1828年7月27日；依1817年10月23日对英条约称马达加斯加国王（英文维基；WorldStatesmen）', K, ep=XA)
chk(IMR, 'R015386', 1828, 1861, CT, 'Ranavalona I, August 1828 (3 August, WorldStatesmen) – 16 August 1861', '拉纳瓦洛娜一世，1828年8月（WorldStatesmen作8月3日）—1861年8月16日', Q, sp=XA, ep=XA)
chk(IMR, 'R015387', 1861, 1863, CT, 'Radama II, 16 August 1861 – 12 May 1863, strangled in the coup', '拉达马二世，1861年8月16日—1863年5月12日，于政变中被缢杀', K, sp=XA, ep=XA)
chk(IMR, 'R015388', 1863, 1868, CT, 'Rasoherina, 13 May 1863 – 1 April 1868, under the prime minister\'s government (D2 a)', '拉索赫里娜，1863年5月13日—1868年4月1日，首相执政（D2 a）', Q, sp=XA, ep=XA)
chk(IMR, 'R015389', 1868, 1883, CT, 'Ranavalona II, 2 April 1868 – 13 July 1883; converted in 1869', '拉纳瓦洛娜二世，1868年4月2日—1883年7月13日；1869年皈依', Q, sp=XA, ep=XA)
chk(IMR, 'R015390', 1883, 1895, CT, 'Ranavalona III, 13 July 1883 (proclaimed; enwiki counts her reign from 30 July) to the end of the span (1 October 1895); she reigned under the protectorate '
    'and the colony until exiled on 28 February 1897', '拉纳瓦洛娜三世，1883年7月13日（宣布；英文维基自7月30日计）至本时段末（1895年10月1日）；此后于保护国与殖民地下在位，至1897年2月28日被流放',
    Q, sp=XA, ep=XA)
RIV = ('a king of the division of Imerina, rival to the Ambohimanga line (S284 R3 a; S322)', '伊默里纳分裂时期之王，与安布希曼加一系对立（S284 R3 a；S322）')
add(IMR, 'Andrianjakanavalomandimby', '安德里安贾卡纳瓦卢曼丁比', 1710, 1727, DP, 'King of Antananarivo c. 1710–1727 (WorldStatesmen "Tananarive"); enwiki gives the Antananarivo share to '
    'Andriantomponimerina; ' + RIV[0], '安塔那那利佛之王约1710—1727年（WorldStatesmen“塔那那利佛”）；英文维基以安塔那那利佛之份归安德里安通波尼梅里纳；' + RIV[1], K, sp=CA, ep=CA, role='rival_claimant')
add(IMR, 'Andrianamponimerina', '安德里亚南蓬尼梅里纳', 1727, 1747, DP, 'King of Antananarivo c. 1727–1747 (WorldStatesmen); ' + RIV[0], '安塔那那利佛之王约1727—1747年（WorldStatesmen）；' + RIV[1],
    K, sp=CA, ep=CA, role='rival_claimant')
add(IMR, 'Andrianavalonibemihisatra', '安德里亚纳瓦洛尼贝米希萨特拉', 1747, 1767, DP, 'King of Antananarivo c. 1747–1767 (WorldStatesmen); ' + RIV[0], '安塔那那利佛之王约1747—1767年（WorldStatesmen）；' + RIV[1],
    K, sp=CA, ep=CA, role='rival_claimant')
add(IMR, 'Andriamabalohery', '安德里亚马巴卢赫里', 1767, 1774, DP, 'King of Antananarivo c. 1767–1774 (WorldStatesmen); ' + RIV[0], '安塔那那利佛之王约1767—1774年（WorldStatesmen）；' + RIV[1],
    K, sp=CA, ep=CA, role='rival_claimant')
add(IMR, 'Andrianamboatsimarofy', '安德里亚南布阿齐马罗菲', 1774, 1794, DP, 'King of Antananarivo c. 1774–1794 (WorldStatesmen); Andrianampoinimerina took the city in 1793 and finished its '
    'resistance in 1797 (enwiki); ' + RIV[0], '安塔那那利佛之王约1774—1794年（WorldStatesmen）；安德里亚南普安梅里纳于1793年取其城，1797年平其抵抗（英文维基）；' + RIV[1], K, sp=CA, role='rival_claimant')
add(IMR, 'Andriantompoinimerina I', '安德里安通波伊尼梅里纳一世', 1710, 1737, DP, 'King of Ambohidratrimo c. 1710–1737 (WorldStatesmen; the "Andriantomponimerina" of enwiki); ' + RIV[0],
    '安布希德拉特里莫之王约1710—1737年（WorldStatesmen；即英文维基之“安德里安通波尼梅里纳”）；' + RIV[1], K, sp=CA, ep=CA, role='rival_claimant')
add(IMR, 'Andriantrimonibemihisatra', '安德里安特里莫尼贝米希萨特拉', 1737, 1747, DP, 'King of Ambohidratrimo c. 1737–1747 (WorldStatesmen); ' + RIV[0], '安布希德拉特里莫之王约1737—1747年（WorldStatesmen）；' + RIV[1],
    K, sp=CA, ep=CA, role='rival_claimant')
add(IMR, 'Andriamanananimerina', '安德里亚马纳纳尼梅里纳', 1747, '', DP, 'King of Ambohidratrimo from c. 1747 (WorldStatesmen, end undated); his successors Andriantompoinimerina II, Andriambelo, '
    'Andrianbelanonona and Queen Ramananandrianjaka are undated; ' + RIV[0], '安布希德拉特里莫之王，约1747年起（WorldStatesmen，终年未载）；其后继者安德里安通波伊尼梅里纳二世、安德里安贝卢、安德里安贝拉诺诺纳与'
    '拉马纳南德里安贾卡女王皆无年代；' + RIV[1], K, sp=CA, ep=UN, role='rival_claimant')
add(IMR, 'Rabehety', '拉贝赫蒂', '', 1797, DP, 'Queen of Ambohidratrimo to 1797, when Andrianampoinimerina reconquered it (WorldStatesmen; enwiki "shortly afterward" 1797); ' + RIV[0],
    '安布希德拉特里莫之女王，至1797年安德里亚南普安梅里纳再征其地（WorldStatesmen；英文维基作1797年后不久）；' + RIV[1], Q, sp=UN, role='rival_claimant')
EFF = ('effective ruler as prime minister (gov.mon.dual; D2 a)', '以首相身份之实际统治者（二元统治；D2 a）')
add(IMR, 'Rainivoninahitriniony', '赖尼沃尼纳希特里尼乌尼', 1863, 1864, CT, 'Prime minister from 1852, who made the coup of 12 May 1863 and governed for Rasoherina until he was deposed '
    '(14 July 1864); ' + EFF[0], '1852年起任首相，发动1863年5月12日政变并代拉索赫里娜执政，至被废（1864年7月14日）；' + EFF[1], PM, sp=XA, ep=XA, role='effective_ruler')
add(IMR, 'Rainilaiarivony', '赖尼莱阿里武尼', 1864, 1895, CT, 'Prime minister 14 July 1864 – 14 October 1895, husband of Rasoherina, Ranavalona II and Ranavalona III; exiled to Algiers '
    '(1896); ' + EFF[0], '首相，1864年7月14日—1895年10月14日，拉索赫里娜、拉纳瓦洛娜二世与三世之夫；流放阿尔及尔（1896年）；' + EFF[1], PM, sp=XA, ep=XA, role='effective_ruler')

# --- Boina: enwiki "Boina Kingdom" against WorldStatesmen ("Iboina"); the dates of "Sakalava people" differ and are noted
BL = ('enwiki "Boina Kingdom" and WorldStatesmen; "Sakalava people" gives another order', '英文维基《博伊纳王国》与WorldStatesmen；《萨卡拉瓦人》所列次序不同')
chk(BOI, 'R016092', 1690, 1720, PB, 'Andriamandisoarivo (Tsimanata), c. 1690–1720 (both lists; died about 1710 in "Sakalava empire")', '安德里亚曼迪苏阿里武（齐马纳塔），约1690—1720年（两表；《萨卡拉瓦帝国》作约1710年卒）',
    K, sp=CA, ep=CA, alt_name_en='Tsimanata', alt_name_zh='齐马纳塔')
chk(BOI, 'R016093', 1720, 1730, PB, 'Andrianamboniarivo (Toakafo), c. 1720–1730; "the most powerful king in Madagascar", died c. 1733 ("Sakalava empire")',
    '安德里亚南博尼亚里沃（托阿卡福），约1720—1730年；“马达加斯加最强之王”，约1733年卒（《萨卡拉瓦帝国》）', K, sp=CA, ep=CA, alt_name_en='Toakafo', alt_name_zh='托阿卡福')
chk(BOI, 'R016094', 1730, 1760, DP, 'Andriamahatindriarivo, c. 1730–1760; moved the capital to Marovoay; ' + BL[0], '安德里亚马哈廷德里亚里沃，约1730—1760年；迁都马鲁沃艾；' + BL[1], K, sp=CA, ep=CA)
chk(BOI, 'R016095', 1760, 1767, DP, 'Andrianahilitsy, c. 1760–1767; ' + BL[0], '安德里亚纳希利齐，约1760—1767年；' + BL[1], K, sp=CA)
chk(BOI, 'R016096', 1767, 1770, PB, 'Andrianiveniarivo, 1767–1770; ' + BL[0], '安德里亚尼韦尼亚里沃，1767—1770年；' + BL[1], K)
chk(BOI, 'R016097', 1770, 1771, PB, 'Andrianihoatra, 1770–1771; ' + BL[0], '安德里亚尼霍阿特拉，1770—1771年；' + BL[1], K)
chk(BOI, 'R016098', 1771, 1777, PB, 'Andrianikeniarivo, 1771–1777; ' + BL[0], '安德里亚尼凯尼亚里沃，1771—1777年；' + BL[1], K)
chk(BOI, 'R016099', 1777, 1778, PB, 'Andrianaginarivo (f), 1777–1778; ' + BL[0], '安德里亚纳吉纳里沃（女），1777—1778年；' + BL[1], Q)
chk(BOI, 'R016100', 1778, 1778, DP, 'Tombola (f), 1778 (both lists, length of reign unknown)', '通博拉（女），1778年（两表，在位长短不详）', Q)
chk(BOI, 'R016101', 1778, 1808, CT, 'Ravahiny (f), c. 1778–1808 (both lists; "Sakalava empire" 1778–1808)', '拉瓦希尼（女），约1778—1808年（两表；《萨卡拉瓦帝国》1778—1808年）', Q, sp=CA)
chk(BOI, 'R016102', 1808, 1808, PB, 'Maka (Andrianaresy, f), who claimed the throne in 1808 (WorldStatesmen "pretender")', '马卡（安德里亚纳雷西，女），1808年争位（WorldStatesmen“觊觎者”）',
    Q, role='rival_claimant', alt_name_en='Andrianaresy', alt_name_zh='安德里亚纳雷西')
chk(BOI, 'R016103', 1808, 1822, PB, 'Tsimalomo, 1808 – c. 1822 (both lists)', '齐马洛莫，1808年至约1822年（两表）', K, ep=CA)
add(BOI, 'Andriantsoly', '安德里安措利', 1822, 1824, PB, 'Andriantsoly (Andriamanavakarivo), 1822 to the fall of Majunga (1824); WorldStatesmen and "Boina Kingdom" count his reign to 1832, after '
    'which he was sultan of Mayotte (D4 a)', '安德里安措利（安德里亚马纳瓦卡里沃），1822年至马任加陷落（1824年）；WorldStatesmen与《博伊纳王国》计其在位至1832年，此后为马约特苏丹（D4 a）', K,
    alt_name_en='Andriamanavakarivo', alt_name_zh='安德里亚马纳瓦卡里沃')

# --- Menabe: "Sakalava empire", "Menabe" and Britannica against WorldStatesmen ("Menabe"); the kings between 1727 and 1809 are not named with years
add(MEN, 'Andriandahifotsy', '安德里安达希福奇', 1660, 1685, PB, 'From c. 1660 (Britannica; "from 1610 according to tradition", enwiki) to his death c. 1685 (Britannica)',
    '约1660年起（大英百科；英文维基“依传说自1610年”）至约1685年卒（大英百科）', K, sp=CA, ep=CA)
add(MEN, 'Andriamanetriarivo', '安德里亚马内特里亚里沃', 1685, 1712, PB, 'c. 1685–1710 (WorldStatesmen, "Trimanongarivo"); drove out his brothers in 1683 and reigned to about 1712 ("Sakalava empire")',
    '约1685—1710年（WorldStatesmen，“特里马农加里沃”）；1683年逐其诸弟，在位至约1712年（《萨卡拉瓦帝国》）', K, sp=CA, ep=CA)
add(MEN, 'Andriandrainarivo', '安德里安德赖纳里沃', 1718, 1727, PB, 'Ranaimo, 1718–1727, known from Drury, the Barneveld (1719) and Valentijn (1726) ("Menabe"); not in WorldStatesmen',
    '拉奈莫，1718—1727年，见于德鲁里、巴内费尔德号（1719年）与瓦伦泰因（1726年）（《梅纳贝》）；WorldStatesmen未载', K, alt_name_en='Ranaimo', alt_name_zh='拉奈莫')
add(MEN, 'Ramitraho', '拉米特拉霍', 1812, 1834, PB, '1812–1834 (WorldStatesmen); won the succession war after the king\'s death in 1809 ("Sakalava empire"); submitted to Radama I in 1822 and died 1834',
    '1812—1834年（WorldStatesmen）；1809年先王卒后于继承之战中获胜（《萨卡拉瓦帝国》）；1822年臣服拉达马一世，1834年卒', K)
add(MEN, 'Toera', '托埃拉', 1858, 1897, DP, '1858 – 30 August 1897 (WorldStatesmen 29 August; frwiki 30 August), killed at Ambiky; his half-brother Ingereza held power 1890–1895 (Smith, 1896, in frwiki)',
    '1858年—1897年8月30日（WorldStatesmen作8月29日；法文维基作8月30日），于安比基被杀；其异母兄英格雷扎于1890—1895年掌权（史密斯，1896年，见法文维基）', K, ep=XA, alt_name_en='Itoera', alt_name_zh='伊托埃拉')
add(MEN, 'Ingereza', '英格雷扎', 1890, 1895, DP, 'Toera\'s half-brother, who held power 1890–1895 and led the resistance after Toera\'s death to 1902 (frwiki "Toera"; "Sakalava empire")',
    '托埃拉之异母兄，1890—1895年掌权，托埃拉死后领导抵抗至1902年（法文维基《托埃拉》；《萨卡拉瓦帝国》）', K, role='rival_claimant')

# --- Antankarana: enwiki "Antankarana" against WorldStatesmen ("Antankarana")
add(ANT, 'Andriantsirotso', '安德里安齐罗措', 1692, 1710, DP, '1692–1710 (enwiki); WorldStatesmen 1710 – c. 1750', '1692—1710年（英文维基）；WorldStatesmen作1710年至约1750年', K, sp=CA)
add(ANT, 'Lamboeny', '兰博埃尼', 1710, 1790, DP, '1710–1790 (enwiki, a reign of 80 years of tradition); WorldStatesmen "Lamboina", undated', '1710—1790年（英文维基，传说在位80年）；WorldStatesmen作“兰博伊纳”，无年代',
    K, alt_name_en='Lamboina', alt_name_zh='兰博伊纳')
add(ANT, 'Tehimbola', '特欣博拉', 1790, 1802, DP, '1790–1802 (enwiki); WorldStatesmen "Tshimbola", undated', '1790—1802年（英文维基）；WorldStatesmen作“钦博拉”，无年代', K)
add(ANT, 'Boanahajy', '博阿纳哈吉', 1802, 1809, DP, '1802–1809 (enwiki); not in WorldStatesmen', '1802—1809年（英文维基）；WorldStatesmen未载', K)
add(ANT, 'Tsialana I', '齐亚拉纳一世', 1809, 1823, DP, '1809–1822 (enwiki); 1812–1825 (WorldStatesmen); forced to become a Merina vassal (D6 a: to 1823)',
    '1809—1822年（英文维基）；1812—1825年（WorldStatesmen）；被迫为梅里纳附庸（D6 a：至1823年）', K)

# --- Betsimisaraka: enwiki against WorldStatesmen ("Tamatave (Betsimisaraka)")
add(BET, 'Ratsimilaho', '拉齐米拉胡', 1712, 1750, PB, '1712–1750 (enwiki "Ratsimilaho", Britannica); WorldStatesmen 1712–1754?; took the name Ramaromanompo', '1712—1750年（英文维基《拉齐米拉胡》、大英百科）；'
    'WorldStatesmen作1712—1754?年；改名拉马罗马农波', K, alt_name_en='Ramaromanompo', alt_name_zh='拉马罗马农波')
add(BET, 'Bety', '贝蒂', 1750, 1755, DP, 'Ratsimilaho\'s daughter, queen from 1750 (ceded Sainte-Marie 30 July 1750; enwiki) until Zanahary\'s accession (1755); WorldStatesmen 1754?–1772 jointly',
    '拉齐米拉胡之女，1750年起为女王（1750年7月30日割让圣玛丽岛；英文维基），至扎纳哈里即位（1755年）；WorldStatesmen作1754?—1772年共治', Q,
    alt_name_en='Marie Elisabeth Bety', alt_name_zh='玛丽·伊丽莎白·贝蒂')
add(BET, 'Zanahary', '扎纳哈里', 1755, 1767, PB, '1755–1767, assassinated by his subjects (enwiki); WorldStatesmen 1754–1767', '1755—1767年，为其臣民所杀（英文维基）；WorldStatesmen作1754—1767年', K)
add(BET, 'Iavy', '亚维', 1767, 1791, CT, '1767–1791 (enwiki; WorldStatesmen)', '1767—1791年（英文维基；WorldStatesmen）', K)
add(BET, 'Zakavola', '扎卡沃拉', 1791, 1803, CT, '1791–1803, deposed with French help (enwiki; WorldStatesmen)', '1791—1803年，借法国之助被废（英文维基；WorldStatesmen）', K)

# --- the modern republics: enwiki's rendered lists against WorldStatesmen; roles by government type (A.3)
chk(MGR, 'R021462', 1960, 1972, CT, 'PSD; president from 1 May 1959, of the independent republic from 26 June 1960 to 11 October 1972; president and head of the government '
    '(constitution of 1959 art. 4); from 18 May 1972 power lay with Ramanantsoa', '社会民主党；1959年5月1日起任总统，独立共和国总统自1960年6月26日至1972年10月11日；总统兼政府首脑（1959年宪法第4条）；'
    '1972年5月18日起权在拉马南措阿', PRES, sp=XA, ep=XA)
chk(MGR, 'R021463', 1972, 1975, CT, 'General; head of the government with full powers from 18 May 1972 and head of state from 11 October 1972 after the referendum, to 5 February 1975 (military '
    'regime: the junta chief, A.3); Ratsimandrava, who followed for six days and was assassinated (11 February), is not entered', '将军；1972年5月18日起掌全权之政府首脑，公投后自1972年10月11日为国家元首，'
    '至1975年2月5日（军政府：军政首脑，A.3）；继任六日即遇刺（2月11日）之拉齐曼德拉瓦不录', PRES, sp=XA, ep=XA)
chk(MGR, 'R021464', 1975, 1975, CT, 'General; President of the National Military Directorate 12 February – 15 June 1975', '将军；全国军事执政团主席，1975年2月12日—6月15日',
    'title.president_of_the_military_directorate_madagascar', sp=XA, ep=XA)
chk(MGR, 'R021465', 1975, 1975, CT, 'Frigate captain; President of the Supreme Revolutionary Council, head of state and government, 15 June 1975 to the Democratic Republic (31 December 1975)',
    '海军中校；最高革命委员会主席，国家元首兼政府首脑，1975年6月15日至民主共和国成立（1975年12月31日）', 'title.president_of_the_supreme_revolutionary_council_madagascar', sp=XA, ep=XA)
chk(DRM, 'R022271', 1975, 1992, CT, 'AREMA, leader of the FNDR; president from 31 December 1975 (sworn in 4 January 1976) to the end of the span (1992); he stayed president under the Third '
    'Republic\'s transition to 27 March 1993 (row in P01332); the president led the single front, so no separate party-leader row (A.3)', '马达加斯加革命先锋队，保卫革命全国阵线领导人；1975年12月31日起'
    '任总统（1976年1月4日宣誓）至本时段末（1992年）；第三共和国过渡期仍任总统至1993年3月27日（见P01332）；总统领导唯一阵线，故不另列党领导人（A.3）', PRES, sp=XA, ep=XA)
OPM = ('AREMA (FNDR); head of government of the one-party state (A.3)', '马达加斯加革命先锋队（保卫革命全国阵线）；一党制国家之政府首脑（A.3）')
add(DRM, 'Joël Rakotomalala', '若埃尔·拉科托马拉拉', 1976, 1976, CT, OPM[0] + '; 11 January – 30 July 1976, killed in a helicopter crash', OPM[1] + '；1976年1月11日—7月30日，死于直升机失事',
    PM, sp=XA, ep=XA, role='head_of_government')
add(DRM, 'Justin Rakotoniaina', '朱斯坦·拉科托尼亚伊纳', 1976, 1977, CT, OPM[0] + '; 12 August 1976 – 1 August 1977', OPM[1] + '；1976年8月12日—1977年8月1日', PM, sp=XA, ep=XA, role='head_of_government')
add(DRM, 'Désiré Rakotoarijaona', '德西雷·拉科托阿里贾奥纳', 1977, 1988, CT, 'Lieutenant-colonel; ' + OPM[0] + '; 1 August 1977 – 12 February 1988', '中校；' + OPM[1] + '；1977年8月1日—1988年2月12日',
    PM, sp=XA, ep=XA, role='head_of_government')
add(DRM, 'Victor Ramahatra', '维克托·拉马哈特拉', 1988, 1991, CT, 'Colonel; ' + OPM[0] + ', then of the transition (gov.provisional); 12 February 1988 – 8 August 1991', '上校；' + OPM[1] + '，后为过渡期'
    '（临时政府）；1988年2月12日—1991年8月8日', PM, sp=XA, ep=XA, role='head_of_government')
add(DRM, 'Guy Razanamasy', '居伊·拉扎纳马西', 1991, 1992, CT, 'Prime minister of the transition (gov.provisional, A.3) from 8 August 1991 to the end of the span (1992); continued to 9 August 1993 (row in P01332)',
    '过渡期总理（临时政府，A.3），1991年8月8日至本时段末（1992年）；续任至1993年8月9日（见P01332）', PM, sp=XA, ep=XA, role='head_of_government')
chk(RMG, 'R023225', 1992, 1993, CT, 'AREMA; president during the transition under the Panorama Convention, from the constitution (18 September 1992) to 27 March 1993; earlier row in P01253',
    '马达加斯加革命先锋队；帕诺拉马协定下过渡期之总统，自宪法颁布（1992年9月18日）至1993年3月27日；此前见P01253', PRES, sp=XA, ep=XA)
add(RMG, 'Guy Razanamasy', '居伊·拉扎纳马西', 1992, 1993, CT, 'Prime minister of the transition (gov.provisional, A.3) to 9 August 1993; earlier row in P01253', '过渡期总理（临时政府，A.3），至1993年8月9日；此前见P01253',
    PM, sp=XA, ep=XA, role='head_of_government')
chk(RMG, 'R023228', 1997, 2002, CT, 'AREMA; president 9 February 1997 to 6 May 2002, when the High Constitutional Court\'s recount made Ravalomanana president; then a rival claimant at Toamasina '
    '(next row)', '马达加斯加革命先锋队；1997年2月9日任总统，至2002年5月6日最高宪法法院重新计票确认拉瓦卢马纳纳为总统；此后于图阿马西纳为对立者（见下行）', PRES, sp=XA, ep=XA)
chk(RMG, 'R023226', 1993, 1996, CT, 'UNDD; 27 March 1993 – 5 September 1996 (resigned after his impeachment; WorldStatesmen 4 September)', '全国发展与民主联盟；1993年3月27日—1996年9月5日（被弹劾后辞职；'
    'WorldStatesmen作9月4日）', PRES, sp=XA, ep=XA)
chk(RMG, 'R023227', 1996, 1997, CT, 'AVI; prime minister and acting head of state 5 September 1996 – 9 February 1997', '劳动即评判党；总理兼代理国家元首，1996年9月5日—1997年2月9日', PRES, sp=XA, ep=XA, acting=T)
chk(RMG, 'R023229', 2002, 2009, CT, 'TIM; president from 6 May 2002, after the recount (sworn in that day; he had proclaimed himself on 22 February), to the coup of 17 March 2009',
    '我爱马达加斯加党；重新计票后自2002年5月6日任总统（当日宣誓；2月22日曾自宣为总统），至2009年3月17日政变', PRES, sp=XA, ep=XA)
add(RMG, 'Marc Ravalomanana', '马克·拉瓦卢马纳纳', 2002, 2002, CT, 'Proclaimed himself president on 22 February 2002 and held Antananarivo against Ratsiraka until the recount (6 May): a rival claimant (S217 R3 a)',
    '2002年2月22日自宣为总统，据安塔那那利佛与拉齐拉卡对抗至重新计票（5月6日）：对立者（S217 R3 a）', PRES, sp=XA, ep=XA, role='rival_claimant')
add(RMG, 'Didier Ratsiraka', '迪迪埃·拉齐拉卡', 2002, 2002, CT, 'Refused the court\'s ruling and held out at Toamasina with the governors of the coastal provinces from 6 May until he left for France '
    '(5 July 2002): a rival claimant (S217 R3 a)', '拒绝法院裁决，与沿海诸省省长据图阿马西纳，自5月6日至其出走法国（2002年7月5日）：对立者（S217 R3 a）', PRES, sp=XA, ep=XA, role='rival_claimant')
chk(RMG, 'R023230', 2009, 2014, CT, 'TGV; President of the High Transitional Authority 17 March 2009 – 25 January 2014 (gov.provisional); the military directorate of a few hours (Ramaroson) is not entered',
    '“决心青年”党；最高过渡当局主席，2009年3月17日—2014年1月25日（临时政府）；数小时之军事执政团（拉马鲁松）不录', 'title.president_of_the_high_transitional_authority', sp=XA, ep=XA)
PROV = ('prime minister of the transition (gov.provisional, A.3)', '过渡期总理（临时政府，A.3）')
add(RMG, 'Monja Roindefo', '蒙贾·鲁因德福', 2009, 2009, CT, 'MONIMA; ' + PROV[0] + ', 17 March – 10 October 2009', '马达加斯加民族独立运动；' + PROV[1] + '，2009年3月17日—10月10日', PM, sp=XA, ep=XA, role='head_of_government')
add(RMG, 'Eugène Mangalaza', '欧仁·曼加拉扎', 2009, 2009, CT, 'Independent; ' + PROV[0] + ', 10 October – 18 December 2009; Manorohanta acted two days', '无党派；' + PROV[1] + '，2009年10月10日—12月18日；'
    '马诺罗汉塔代理两日', PM, sp=XA, ep=XA, role='head_of_government')
add(RMG, 'Albert Camille Vital', '阿尔贝·卡米耶·维塔尔', 2009, 2011, CT, 'Colonel; ' + PROV[0] + ', 20 December 2009 – 2 November 2011', '上校；' + PROV[1] + '，2009年12月20日—2011年11月2日', PM, sp=XA, ep=XA,
    role='head_of_government')
add(RMG, 'Omer Beriziky', '奥梅尔·贝里齐基', 2011, 2014, CT, 'LEADER-Fanilo; ' + PROV[0] + ' from 2 November 2011, kept by the elected president to 16 April 2014', '“领袖—火炬”党；' + PROV[1] + '，2011年11月2日起，'
    '民选总统留任至2014年4月16日', PM, sp=XA, ep=XA, role='head_of_government')
chk(RMG, 'R023231', 2014, 2018, CT, 'HVM; 25 January 2014 – 7 September 2018, resigned to stand again', '马达加斯加新力量党；2014年1月25日—2018年9月7日，为再度参选而辞职', PRES, sp=XA, ep=XA)
chk(RMG, 'R023232', 2018, 2019, CT, 'HVM; President of the Senate, acting president 7 September 2018 – 19 January 2019', '马达加斯加新力量党；参议院议长，代理总统，2018年9月7日—2019年1月19日', PRES, sp=XA, ep=XA, acting=T)
chk(RMG, 'R023233', 2019, 2023, CT, 'TGV; 19 January 2019 – 9 September 2023, resigned to stand again', '“决心青年”党；2019年1月19日—2023年9月9日，为再度参选而辞职', PRES, sp=XA, ep=XA)
chk(RMG, 'R023234', 2023, 2023, CT, 'Prime minister; the government acting collegially for the president 9 September – 27 October 2023 (48 days)', '总理；政府集体代行总统职权，2023年9月9日—10月27日（48日）',
    PRES, sp=XA, ep=XA, acting=T)
chk(RMG, 'R023235', 2023, 2023, CT, 'TGV; President of the Senate, acting president 27 October – 16 December 2023 (50 days)', '“决心青年”党；参议院议长，代理总统，2023年10月27日—12月16日（50日）',
    PRES, sp=XA, ep=XA, acting=T)
chk(RMG, 'R023236', 2023, 2025, CT, 'TGV; 16 December 2023 – 14 October 2025, impeached by the National Assembly after he fled the country', '“决心青年”党；2023年12月16日—2025年10月14日，出逃后遭国民议会弹劾',
    PRES, sp=XA, ep=XA)
chk(RMG, 'R023237', 2025, '', CT, 'Colonel (CAPSAT); head of the military council from 14 October 2025, sworn in as President of the Refoundation on 17 October; the prime ministers of the '
    'military-led transition (Rajaonarivelo, 20 October 2025 – 9 March 2026; Rajaonarison from 15 March 2026) are not entered (the junta chief only, S321)', '上校（陆军人员与技术行政中心）；'
    '2025年10月14日起为军事委员会首脑，10月17日宣誓就任重建总统；军方主导过渡期之总理（拉乔纳里韦卢，2025年10月20日—2026年3月9日；拉乔纳里松，2026年3月15日起）不录（仅录军政首脑，S321）',
    'title.president_of_the_refoundation_madagascar', sp=XA)
PRP = ('prime minister responsible to the National Assembly (premier-presidential, A.3)', '对国民议会负责之总理（总理—总统制，A.3）')
add(RMG, 'Francisque Ravony', '弗朗西斯克·拉沃尼', 1993, 1995, CT, 'CSDDM; ' + PRP[0] + ', designated by the Assembly (constitution of 1992 art. 90), 9 August 1993 – 30 October 1995; his successors under '
    'the revisions of 1995 and 1998 (Rakotovahiny, Ratsirahonana, Rakotomavo, Andrianarivo, Sylla, Rabemananjara) are not entered (president-parliamentary)',
    '民主与发展支持委员会；' + PRP[1] + '，由议会指定（1992年宪法第90条），1993年8月9日—1995年10月30日；1995与1998年修宪后之继任者（拉科托瓦希尼、拉齐拉霍纳纳、拉科托马沃、安德里亚纳里沃、'
    '西拉、拉贝马南贾拉）不录（总统—议会制）', PM, sp=XA, ep=XA, role='head_of_government')
FRP = ('prime minister under art. 54 of the constitution of 2010 (premier-presidential, A.3; D8 a)', '依2010年宪法第54条之总理（总理—总统制，A.3；D8 a）')
add(RMG, 'Roger Kolo', '罗歇·科洛', 2014, 2015, CT, 'Independent; ' + FRP[0] + ', 16 April 2014 – 17 January 2015', '无党派；' + FRP[1] + '，2014年4月16日—2015年1月17日', PM, sp=XA, ep=XA, role='head_of_government')
add(RMG, 'Jean Ravelonarivo', '让·拉韦卢纳里沃', 2015, 2016, CT, 'General; ' + FRP[0] + ', 17 January 2015 – 13 April 2016', '将军；' + FRP[1] + '，2015年1月17日—2016年4月13日', PM, sp=XA, ep=XA, role='head_of_government')
add(RMG, 'Olivier Mahafaly Solonandrasana', '奥利维耶·马哈法利·索洛南德拉萨纳', 2016, 2018, CT, 'Independent (HVM-backed); ' + FRP[0] + ', 13 April 2016 – 4 June 2018', '无党派（新力量党支持）；' + FRP[1] +
    '，2016年4月13日—2018年6月4日', PM, sp=XA, ep=XA, role='head_of_government')
add(RMG, 'Christian Ntsay', '克里斯蒂安·恩察伊', 2018, 2025, CT, 'Independent; ' + FRP[0] + ', 4 June 2018 – 6 October 2025 (also acting head of state in 2023, row above); Zafisambo (6–20 October 2025) is not entered',
    '无党派；' + FRP[1] + '，2018年6月4日—2025年10月6日（2023年曾代行国家元首，见上行）；扎菲桑博（2025年10月6—20日）不录', PM, sp=XA, ep=XA, role='head_of_government')

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {IMR: (1540, 1895, CA, XA), BOI: (1690, 1824, CA, YR), MEN: (1660, 1897, CA, XA), ANT: (1692, 1823, CA, YR), BET: (1712, 1803, YR, YR),
         MGR: (1960, 1975, XA, XA), DRM: (1975, 1992, XA, XA), RMG: (1992, '', XA, '')}
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    s, e, sp, ep = SPANS[pid_]
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
TR = ('rel.malagasy_traditional_religion', 'official')
for pid_, eth, enote, znote in [(IMR, 'eth.merina', 'The Andriana kings of the Merina', '梅里纳人之安德里亚纳诸王'),
                                 (BOI, 'eth.sakalava', 'The Maroserana (Zafimbolamena) kings of the northern Sakalava', '北萨卡拉瓦之马罗塞拉纳（扎芬博拉梅纳）诸王'),
                                 (MEN, 'eth.sakalava', 'The Maroserana (Zafimbolamena) kings of the southern Sakalava', '南萨卡拉瓦之马罗塞拉纳（扎芬博拉梅纳）诸王'),
                                 (ANT, 'eth.antankarana', 'The Zafin\'i\'fotsy kings of the Antankarana', '安坦卡拉纳之扎芬伊福奇诸王'),
                                 (BET, 'eth.betsimisaraka', 'Ratsimilaho\'s Zana-Malata line among the Betsimisaraka', '贝齐米萨拉卡人中拉齐米拉胡之扎纳马拉塔一系')]:
    AS(pid_, 'language', 'lang.malagasy', 'predominant', 'Malagasy, the language of the court and of almost all subjects', '马达加斯加语，宫廷与几乎全体臣民之语', CT)
    AS(pid_, 'ethnic_group', eth, 'ruling', enote, znote, CT)
for pid_, nen, nzh in [(BOI, 'The royal ancestor cult of the dady relics and the ombiasy diviners', '王室遗物“达迪”之祖先崇拜与“翁比亚西”占卜者'),
                       (MEN, 'The royal ancestor cult of the dady relics and the ombiasy diviners', '王室遗物“达迪”之祖先崇拜与“翁比亚西”占卜者'),
                       (ANT, 'The royal ancestor cult of the Zafin\'i\'fotsy (Islam came after the 1840s)', '扎芬伊福奇王室祖先崇拜（伊斯兰教于19世纪40年代后传入）'),
                       (BET, 'The ancestor cult of the coastal clans', '沿海诸氏族之祖先崇拜')]:
    AS(pid_, 'religion', *TR, nen, nzh)
A(IMR, 'religion', *TR, 1540, 1869, 'The royal sampy talismans and the ancestor cult, until Ranavalona II had the sampy burned', '王室护符“桑皮”与祖先崇拜，至拉纳瓦洛娜二世焚护符',
  cert=CT, sp=CA)
A(IMR, 'religion', 'rel.protestantism', 'official', 1869, 1895, 'The Protestant state church from the conversion of Ranavalona II and Rainilaiarivony (1869)', '自拉纳瓦洛娜二世与赖尼莱阿里武尼皈依（1869年）起之新教国教会',
  cert=CT, ep=XA)
A(IMR, 'government_type', 'gov.mon', '', 1540, 1787, 'Andriana kings over the hill fiefs of the noble castes, divided among rival kings from c. 1710', '安德里亚纳诸王统辖贵族等级之山地采邑，约1710年起分属敌对诸王',
  cert=PB, sp=CA)
A(IMR, 'government_type', 'gov.mon.absolute', '', 1787, 1863, 'The reunited kingdom under kings and a queen who held the government, with prime ministers as their servants from 1828',
  '重新统一之王国，国王与女王亲掌政府，1828年起首相为其臣仆', cert=CT)
A(IMR, 'government_type', 'gov.mon.dual', '', 1863, 1895, 'The prime minister held the government and foreign affairs and married the queens (the coup of 1863; D2 a)', '首相掌政府与外交并娶历代女王（1863年政变；D2 a）',
  cert=CT, ep=XA)
for pid_, nen, nzh in [(BOI, 'Mpanjaka be with the manantany (first minister) and the council of elders; kinsmen as minor rulers', '大君主与首席大臣“马南塔尼”及长老会议；宗亲为小统治者'),
                       (MEN, 'Mpanjaka be with the manantany and the ombiasy; kinsmen as minor rulers and tributaries bound by fatidra', '大君主与马南塔尼及翁比亚西；宗亲为小统治者，纳贡者以血盟“法蒂德拉”相系'),
                       (ANT, 'King of the Zafin\'i\'fotsy over the allied clans', '扎芬伊福奇之王统辖结盟诸氏族'),
                       (BET, 'An elected, then hereditary paramount king over chiefs who kept their rule and paid tribute', '先推举后世袭之最高国王，统辖保留治权并纳贡之诸首领')]:
    s, e, sp, ep = SPANS[pid_]
    A(pid_, 'government_type', 'gov.mon', '', s, e, nen, nzh, cert=PB, sp=sp, ep=ep)
A(IMR, 'capital', 'place.alasora', 'seat', 1540, 1612, 'Alasora, Andriamanelo\'s fortified rova', '阿拉索拉，安德里亚马内洛之设防王宫', cert=PB, sp=CA)
A(IMR, 'capital', 'place.antananarivo', 'seat', 1612, 1710, 'Antananarivo, from Andrianjaka\'s Rova on Analamanga', '安塔那那利佛，自安德里安贾卡建于阿纳拉曼加之王宫起', cert=PB, ep=CA)
A(IMR, 'capital', 'place.ambohimanga', 'seat', 1710, 1794, 'Ambohimanga, capital of Avaradrano, the line followed (WorldStatesmen: "Ambohimanga 1710–1794")', '安布希曼加，阿瓦拉德拉诺之都，所承续之一系'
  '（WorldStatesmen：“安布希曼加1710—1794年”）', cert=PB, sp=CA)
A(IMR, 'capital', 'place.antananarivo', 'seat', 1794, 1895, 'Antananarivo again from 1794', '1794年起复都安塔那那利佛', cert=CT, ep=XA)
A(IMR, 'capital', 'place.ambohimanga', 'secondary', 1794, 1895, 'Ambohimanga, the spiritual capital from 1794', '安布希曼加，1794年起之精神首都', cert=CT, ep=XA)
A(BOI, 'capital', 'place.boina_bay', 'seat', 1690, 1730, 'Tongay on Boina Bay ("Sakalava empire": Tongay 1700 – mid-18th century)', '博伊纳湾畔之通盖（《萨卡拉瓦帝国》：通盖，1700年至18世纪中叶）', cert=PB, sp=CA, ep=CA)
A(BOI, 'capital', 'place.marovoay', 'seat', 1730, 1824, 'Marovoay, from Ndramahatindriarivo (c. 1733)', '马鲁沃艾，自恩德拉马哈廷德里亚里沃起（约1733年）', cert=PB, sp=CA)
A(MEN, 'capital', 'place.mahabo', 'seat', 1660, 1834, 'Mahabo, Andriandahifotsy\'s capital, until the Merina conquest of the south', '马哈博，安德里安达希福奇之都，至梅里纳征服南部', cert=PB, sp=CA)
A(MEN, 'capital', 'place.ambiky', 'seat', 1846, 1897, 'Ambiky on the Tsiribihina, Toera\'s royal village', '齐里比希纳河畔之安比基，托埃拉之王村', cert=DP, ep=XA)
A(BET, 'capital', 'place.foulpointe', 'seat', 1712, 1803, 'Foulpointe (Mahavelona), Ratsimilaho\'s capital', '富尔普安特（马哈韦卢纳），拉齐米拉胡之都', cert=PB)
# the republics
for pid_ in (MGR, DRM, RMG):
    AS(pid_, 'language', 'lang.malagasy', 'official', 'Malagasy, the national and official language', '马达加斯加语，国语与官方语言', CT)
    AS(pid_, 'ethnic_group', 'eth.merina', 'major', 'Merina, the largest group (26.6%)', '梅里纳人，最大族群（26.6%）', PB)
    AS(pid_, 'ethnic_group', 'eth.betsimisaraka', 'minor', 'Betsimisaraka (13.4%)', '贝齐米萨拉卡人（13.4%）', PB)
    AS(pid_, 'ethnic_group', 'eth.sakalava', 'small', 'Sakalava (5.9%)', '萨卡拉瓦人（5.9%）', PB)
    AS(pid_, 'religion', 'rel.protestantism', 'major', 'The Church of Jesus Christ in Madagascar, the Lutheran and Anglican churches (34%, 2021)', '马达加斯加耶稣基督教会、路德宗与圣公会（34%，2021年）', PB)
    AS(pid_, 'religion', 'rel.catholicism', 'major', 'Catholics (32.3%, 2021)', '天主教徒（32.3%，2021年）', PB)
    AS(pid_, 'capital', 'place.antananarivo', 'seat', 'Antananarivo (Tananarive to 1975)', '安塔那那利佛（1975年前称塔那那利佛）', CT)
A(MGR, 'language', 'lang.french', 'official', 1960, 1975, 'French, official with Malagasy under the constitution of 1959', '法语，依1959年宪法与马达加斯加语同为官方语言', cert=CT, sp=XA, ep=XA)
A(DRM, 'language', 'lang.french', 'major', 1975, 1992, 'French, kept in administration and higher education under malgachisation (not official in the Charter; probable)',
  '法语，马达加斯加化期间仍用于行政与高等教育（《宪章》未定为官方语言；或然）', cert=PB, sp=XA, ep=XA)
A(RMG, 'language', 'lang.french', 'official', 1992, '', 'French, official with Malagasy (English also official 2007–2010)', '法语，与马达加斯加语同为官方语言（2007—2010年英语亦为官方语言）', cert=CT, sp=XA)
PREM = ('Premier-presidential: the prime minister is designated by, or responsible to, the National Assembly and the president cannot dismiss him at will (A.3; S321 D1 a)',
        '总理—总统制：总理由国民议会指定或对其负责，总统不得任意免职（A.3；S321 D1 a）')
PPAR = ('President-parliamentary: the president appoints the prime minister and "met fin à ses fonctions pour toute cause déterminante" (A.3; S321 D1 a)',
        '总统—议会制：总统任命总理并“因任何决定性事由终止其职务”（A.3；S321 D1 a）')
for pid_, val, s, e, nen, nzh, cert, sp, ep in [
        (MGR, 'gov.rep.presidential', 1960, 1972, 'The constitution of 1959: the president is head of the government (art. 4), with the PSD dominant', '1959年宪法：总统为政府首脑（第4条），社会民主党居主导', CT, XA, YR),
        (MGR, 'gov.military', 1972, 1975, 'Ramanantsoa\'s military government, the National Military Directorate and the Supreme Revolutionary Council', '拉马南措阿之军政府、全国军事执政团与最高革命委员会', CT, YR, XA),
        (DRM, 'gov.party', 1975, 1990, 'The FNDR, led by AREMA, the only legal political organisation (29 December 1976 – March 1990)', '以马达加斯加革命先锋队为首之保卫革命全国阵线为唯一合法政治组织（1976年12月29日—1990年3月）', CT, XA, YR),
        (DRM, 'gov.provisional', 1990, 1992, 'The opening to several parties and the transition of the Panorama Convention (1991)', '向多党开放与帕诺拉马协定之过渡（1991年）', CT, YR, XA),
        (RMG, 'gov.provisional', 1992, 1993, 'The transitional institutions of the Panorama Convention until the elected president took office', '帕诺拉马协定之过渡机构，至民选总统就职', CT, XA, YR),
        (RMG, 'gov.rep.semi_presidential', 1993, 1995, PREM[0] + ' (constitution of 1992 art. 90)', PREM[1] + '（1992年宪法第90条）', CT, YR, YR),
        (RMG, 'gov.rep.semi_presidential', 1995, 2002, PPAR[0] + ' (art. 53 as revised in 1995, the text of 1998; the text of 1995 not read)', PPAR[1] + '（1995年修订之第53条，1998年文本；未读1995年原文）', PB, YR, YR),
        (RMG, 'gov.rep.semi_presidential', 2002, 2009, PPAR[0] + ' (art. 53 of 1998 and 2007)', PPAR[1] + '（1998与2007年第53条）', CT, YR, YR),
        (RMG, 'gov.provisional', 2009, 2014, 'The High Transitional Authority and its charters', '最高过渡当局及其宪章', CT, YR, YR),
        (RMG, 'gov.rep.semi_presidential', 2014, 2025, PREM[0] + ' (art. 54 of 2010: dismissal only on the government\'s resignation or for "faute grave ou défaillance manifeste"; D8 a)',
         PREM[1] + '（2010年第54条：仅于政府辞职或“严重过失或明显失职”时免职；D8 a）', PB, YR, YR),
        (RMG, 'gov.military', 2025, '', 'The military-led Refoundation under the Council of the Presidency for the Re-Foundation', '重建总统委员会下军方主导之“重建”', CT, YR, '')]:
    A(pid_, 'government_type', val, '', s, e, nen, nzh, cert=cert, sp=sp, ep=ep)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (IMR, 'alternative', 'Merina Kingdom', '梅里纳王国', 1540, 1895, 'enwiki', '英文维基'),
        (IMR, 'alternative', 'Fanjakan\'Imerina', '伊默里纳王国（马达加斯加语）', 1540, 1895, 'The Malagasy name', '马达加斯加语名称'),
        (BOI, 'alternative', 'Iboina', '伊博伊纳', 1690, 1824, 'WorldStatesmen', 'WorldStatesmen'),
        (BOI, 'alternative', 'Boeny', '博埃尼', 1690, 1824, 'The Sakalava name', '萨卡拉瓦语名称'),
        (MEN, 'alternative', 'Sakalava kingdom of Menabe', '梅纳贝萨卡拉瓦王国', 1660, 1897, 'enwiki "Sakalava empire"', '英文维基《萨卡拉瓦帝国》'),
        (ANT, 'alternative', 'Kingdom of the Antankarana', '安坦卡拉纳王国', 1692, 1823, 'After its people', '以其民名之'),
        (BET, 'alternative', 'Kingdom of Foulpointe', '富尔普安特王国', 1712, 1803, 'The French name of Ratsimilaho\'s kingdom (Cambridge)', '法国人对拉齐米拉胡王国之称（剑桥）'),
        (MGR, 'official', 'Repoblika Malagasy', '马尔加什共和国（马达加斯加语）', 1960, 1975, 'The Malagasy official name (République malgache, from 1965 République malagasy; WorldStatesmen)',
         '马达加斯加语正式名称（法语République malgache，1965年起作République malagasy；WorldStatesmen）'),
        (DRM, 'official', 'Repoblika Demokratika Malagasy', '马达加斯加民主共和国（马达加斯加语）', 1975, 1992, 'The Malagasy official name (WorldStatesmen)', '马达加斯加语正式名称（WorldStatesmen）'),
        (RMG, 'official', 'Repoblikan\'i Madagasikara', '马达加斯加共和国（马达加斯加语）', 1992, '', 'The Malagasy official name (WorldStatesmen)', '马达加斯加语正式名称（WorldStatesmen）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
def E(a, ay, aen, azh, p, py, pen='rough estimate', pzh='粗略估计', src=None):
    return ('E', a, ay, aen, azh, p, py, pen, pzh)
def C(a, ay, p, py, pen='rough estimate', pzh='粗略估计'):
    return ('C', a, ay, f'Cliopatria v0.21 layer "Merina Kingdom" for {ay}', f'Cliopatria v0.21“梅里纳王国”{ay}年图层', p, py, pen, pzh)
def U(p, py, pm='estimate', pen=None, pzh=None):
    return ('U', 587.041, py, 'enwiki "Madagascar": 587,041 km²', '英文维基“Madagascar”：587,041平方公里', p, py,
            pen or f'UN estimate for {py} (enwiki "Demographics of Madagascar")', pzh or f'联合国{py}年估计（英文维基“马达加斯加人口”）', pm)
MEAS = {
    IMR: [E(1.5, 1575, 'Alasora and the hills around it', '阿拉索拉及其周围诸山', 0.03, 1575), E(12, 1690, 'Imerina at its largest under Andriamasinavalona', '安德里亚马西纳瓦洛纳时伊默里纳最大疆域', 0.2, 1690),
          E(12, 1750, 'the four principalities of Imerina together', '伊默里纳四公国合计', 0.3, 1750), C(113.221, 1803, 0.75, 1803), C(374.265, 1825, 1.5, 1825),
          C(427.186, 1840, 2, 1840), C(427.186, 1862, 2.2, 1862), C(427.186, 1870, 2.4, 1870), C(427.186, 1890, 2.5, 1890)],
    BOI: [E(70, 1715, 'the north-west coast from Ampasindava Bay to the Namakia', '自安帕辛达瓦湾至纳马基亚河之西北海岸', 0.2, 1715),
          E(130, 1750, 'Iboina with the tributary north', '伊博伊纳连同纳贡之北部', 0.4, 1750), E(120, 1795, 'Iboina under Ravahiny', '拉瓦希尼治下之伊博伊纳', 0.4, 1795),
          E(80, 1815, 'Iboina before the Merina conquest', '梅里纳征服前之伊博伊纳', 0.3, 1815)],
    MEN: [E(40, 1675, 'the lands between the Mangoky and the Tsiribihina', '曼戈基河与齐里比希纳河之间之地', 0.15, 1675), E(85, 1700, 'Menabe with the conquests to the Manambolo', '梅纳贝连同至马南博卢河之征服', 0.25, 1700),
          E(85, 1750, 'Menabe between the Mangoky and the Manambolo', '曼戈基河与马南博卢河之间之梅纳贝', 0.3, 1750), E(50, 1835, 'Menabe without the south taken by the Merina', '不含梅里纳所取南部之梅纳贝', 0.2, 1835),
          E(25, 1870, 'northern Menabe on the Tsiribihina and the Manambolo', '齐里比希纳河与马南博卢河畔之北梅纳贝', 0.12, 1870)],
    ANT: [E(15, 1750, 'the far north around the Ankarana massif', '安卡拉纳山周边之极北', 0.03, 1750), E(15, 1810, 'the same', '疆土同前', 0.04, 1810)],
    BET: [E(35, 1740, 'the east coast from Antongil Bay to Tamatave and beyond', '自安通吉尔湾至塔马塔夫及其以南之东海岸', 0.2, 1740),
          E(25, 1770, 'the coast around Foulpointe and Fenerive', '富尔普安特与费内里夫一带海岸', 0.18, 1770), E(8, 1795, 'the country of Fenerive', '费内里夫一带', 0.08, 1795)],
    MGR: [U(5.764, 1965), U(7.502, 1975)],
    DRM: [U(8.609, 1980), U(11.281, 1990)],
    RMG: [U(12.39, 1993, 'derived', 'interpolated between the UN estimates of 1990 (11.281) and 1995 (13.129)', '据联合国1990年（11.281）与1995年（13.129）之估计插值'),
          U(13.129, 1995), U(15.364, 2000), U(17.886, 2005), U(20.714, 2010), U(23.852, 2015, pen='UN projection for 2015 (enwiki "Demographics of Madagascar")', pzh='联合国2015年预测（英文维基“马达加斯加人口”）'),
          U(31.217, 2025, pen='UN projection for 2025 (enwiki "Demographics of Madagascar")', pzh='联合国2025年预测（英文维基“马达加斯加人口”）')]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = OLD + NEWP
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        kind, a, ay, aen, azh, p, py, pen, pzh = v[:9]
        assert s <= ay <= e and s <= py <= e, (sid, s, e, ay, py)
        if kind == 'E':
            MS(sid, a, ay, 'estimate', SRC[pid_], DP, aen + '; no usable Cliopatria layer', azh + '；Cliopatria无可用图层', p, py, 'estimate', SRC[pid_], DP, pen, pzh)
        elif kind == 'C':
            MS(sid, a, ay, 'published', CLIO, PB, aen, azh, p, py, 'estimate', SRC[pid_], DP, pen, pzh)
        else:
            pm = v[9]
            MS(sid, a, ay, 'published', SRC[pid_], CT, aen, azh, p, py, pm, SRC[pid_], PB, pen, pzh)
        OURS.add(sid)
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
ev('Andrianjaka\'s capture of Analamanga', '安德里安贾卡攻取阿纳拉曼加', 'evt.invasion', 1610, 1610, [(IMR, 'party', '')],
   'Andrianjaka took the last major Vazimba stronghold, the hill of Analamanga, and built the Rova that became the heart of Antananarivo.',
   '安德里安贾卡攻取瓦金巴人最后之重要据点阿纳拉曼加山，所建王宫成为安塔那那利佛之核心。', SRC[IMR], certainty=DP, start_precision=CA, end_precision=CA)
ev('Division of Imerina', '伊默里纳之分裂', 'evt.partition', 1710, 1710, [(IMR, 'affected', '')],
   'Andriamasinavalona divided Imerina into four principalities for his sons (Avaradrano at Ambohimanga, Ambohitrabiby, Ambohidratrimo, Antananarivo); after his death they made war on one another for 77 years.',
   '安德里亚马西纳瓦洛纳将伊默里纳分为四公国予其诸子（安布希曼加之阿瓦拉德拉诺、安布希特拉比比、安布希德拉特里莫、安塔那那利佛）；其卒后诸国相攻77年。', SRC[IMR], start_precision=CA, end_precision=CA)
ev('Andrianampoinimerina\'s conquest of Antananarivo', '安德里亚南普安梅里纳征服安塔那那利佛', 'evt.unification', 1793, 1797, [(IMR, 'party', '')],
   'Andrianampoinimerina of Ambohimanga took Antananarivo (1793), moved his capital there (1794) and, after renewed resistance, finally subdued Antananarivo and Ambohidratrimo (1797), reuniting Imerina.',
   '安布希曼加之安德里亚南普安梅里纳攻取安塔那那利佛（1793年），迁都于此（1794年），经再度抵抗后终平安塔那那利佛与安布希德拉特里莫（1797年），重新统一伊默里纳。', SRC[IMR], start_precision=YR, end_precision=YR)
ev('Anglo-Merina treaty of 1817', '1817年英国—梅里纳条约', 'evt.treaty', 1817, 1817, [(IMR, 'party', ''), (UK, 'party', '')],
   'By the treaty of 23 October 1817 with the governor of Mauritius, Radama I agreed to end the export of slaves in return for arms, training and an annual subsidy, and was recognised as King of Madagascar.',
   '依1817年10月23日与毛里求斯总督之约，拉达马一世同意停止输出奴隶，以换取军械、训练与年度津贴，并获承认为马达加斯加国王。', SRC[IMR], certainty=CT)
ev('Radama I\'s campaigns against Menabe', '拉达马一世征伐梅纳贝', 'evt.war', 1820, 1822, [(IMR, 'party', ''), (MEN, 'affected', PH_)],
   'After failed attacks in 1820 and 1821, Radama I obtained the submission of King Ramitraho of Menabe (1822), who gave him his daughter Rasalimo; Merina rule stayed nominal and Menabe revolted in 1825.',
   '拉达马一世于1820与1821年进攻未果后，使梅纳贝王拉米特拉霍臣服（1822年），后者以其女拉萨利莫妻之；梅里纳之统治仅属名义，梅纳贝于1825年复叛。', X2(SRC[IMR], MNSRC), start_precision=YR, end_precision=YR)
ev('Death of Andriamanetriarivo', '安德里亚马内特里亚里沃之死', 'evt.succession', 1712, 1712, [(MEN, 'affected', PH_)],
   'The reign of Andriamanetriarivo of Menabe, remembered as a cruel and authoritarian king, ended around 1712; the deaths of his successors brought civil wars that disrupted trade.',
   '梅纳贝之安德里亚马内特里亚里沃，传说为残暴专断之王，约1712年在位终结；其后继者之卒屡致内战，扰乱贸易。', MNSRC, certainty=DP, start_precision=CA, end_precision=CA)
ev('Merina capture of Mahajanga', '梅里纳攻取马哈赞加', 'evt.invasion', 1824, 1824, [(IMR, 'party', ''), (BOI, 'affected', EN_)],
   'Radama I\'s army, with British naval support, took Majunga from King Andriantsoly (1824), placed a governor and garrison there and drove the king out; Iboina fragmented.',
   '拉达马一世之军在英国海军支援下自安德里安措利王手中夺取马任加（1824年），设总督与驻军并逐其王；伊博伊纳遂分裂。', X2(SRC[IMR], SRC[BOI]), start_precision=YR, end_precision=YR)
ev('Merina conquest of the Ankarana', '梅里纳征服安卡拉纳', 'evt.invasion', 1823, 1823, [(IMR, 'party', ''), (ANT, 'affected', EN_)],
   'Radama I\'s expeditions to the north set up posts at Vohemar and Diego Suarez and reduced the Ankarana caves where the Antankarana took refuge (1823); Merina administrators governed the land and King Tsialana I became a vassal.',
   '拉达马一世北征，于沃海马尔与迪耶果苏亚雷斯设哨所，攻克安坦卡拉纳人避难之安卡拉纳洞穴（1823年）；梅里纳官员治其地，齐亚拉纳一世王沦为附庸。', X2(SRC[IMR], ANSRC), certainty=DP, start_precision=YR, end_precision=YR)
ev('Merina conquest of southern Menabe', '梅里纳征服南梅纳贝', 'evt.war', 1834, 1846, [(IMR, 'party', ''), (MEN, 'affected', PH_)],
   'After King Ramitraho\'s death (1834) the Merina conquered southern Menabe and, after years of war, won in 1846 and garrisoned its towns; the kings of the north stayed outside Merina rule.',
   '拉米特拉霍王卒（1834年）后，梅里纳征服南梅纳贝，经多年战争于1846年获胜并驻军诸城；北部诸王仍在梅里纳统治之外。', X2(SRC[IMR], MNSRC), start_precision=YR, end_precision=YR)
ev('Aristocratic Revolution of 1863', '1863年贵族革命', 'evt.coup', 1863, 1863, [(IMR, 'affected', '')],
   'Prime Minister Rainivoninahitriniony and the army officers had Radama II strangled (12 May 1863) and placed his widow Rasoherina on the throne on condition that the prime minister held the government and foreign affairs.',
   '首相赖尼沃尼纳希特里尼乌尼与军官缢杀拉达马二世（1863年5月12日），以首相掌政府与外交为条件立其遗孀拉索赫里娜为女王。', SRC[IMR], certainty=CT)
ev('First Franco-Hova War', '第一次法国—霍瓦战争', 'evt.war', 1883, 1885, [(IMR, 'party', ''), (FR3, 'party', '')],
   'France bombarded the north-west coast, occupied Majunga and Tamatave (1883) and fought the Merina for two years, ending with the treaty of Tamatave (17 December 1885).',
   '法国炮击西北海岸，占领马任加与塔马塔夫（1883年），与梅里纳交战两年，以塔马塔夫条约（1885年12月17日）告终。', SRC[IMR], certainty=CT)
ev('Treaty of Tamatave (1885)', '塔马塔夫条约（1885年）', 'evt.treaty', 1885, 1885, [(IMR, 'party', ''), (FR3, 'party', '')],
   'By the treaty of 17 December 1885 Madagascar ceded Diego-Suarez, paid 10 million francs and accepted a French resident; the French text gave him the representation of Madagascar in all its foreign relations, which the queen and her prime minister denied (R4).',
   '依1885年12月17日之约，马达加斯加割让迪耶果苏亚雷斯，赔款一千万法郎并接受法国驻扎官；法文本使其代表马达加斯加一切对外关系，女王与首相否认之（R4）。', SRC[IMR], certainty=CT)
ev('Second Franco-Hova War', '第二次法国—霍瓦战争', 'evt.invasion', 1894, 1895, [(IMR, 'affected', EN_), (FR3, 'party', '')],
   'After the queen refused a protectorate and relations were broken off (November 1894), the French took Tamatave and Majunga, marched on the capital and took Antananarivo (30 September 1895); the queen accepted the protectorate on 1 October.',
   '女王拒绝保护、两国断交（1894年11月）后，法军取塔马塔夫与马任加，进军首都，攻陷安塔那那利佛（1895年9月30日）；女王于10月1日接受保护。', SRC[IMR], certainty=CT)
ev('Massacre at Ambiky', '安比基屠杀', 'evt.mass_atrocity', 1897, 1897, [(MEN, 'affected', EN_), (FR3, 'party', '')],
   'A French column under Gérard killed King Toera of Menabe, his chiefs and hundreds of others at Ambiky as they were about to lay down their arms (30 August 1897); Ingereza fought on until 1902.',
   '热拉尔率法军于安比基杀梅纳贝王托埃拉、其诸首领及数百人，彼等正欲缴械（1897年8月30日）；英格雷扎抗战至1902年。', MNSRC, certainty=CT)
ev('Ratsimilaho\'s capture of Fenerive', '拉齐米拉胡攻取费内里夫', 'evt.invasion', 1712, 1712, [(BET, 'party', ST_)],
   'Ratsimilaho led the northern clans against the Tsikoa, took Fenerive and was elected king of all the Betsimisaraka at Foulpointe.',
   '拉齐米拉胡率北部诸氏族攻齐科阿人，取费内里夫，于富尔普安特被推举为全体贝齐米萨拉卡之王。', BTSRC, start_precision=YR, end_precision=YR)
ev('Cession of Île Sainte-Marie (1750)', '割让圣玛丽岛（1750年）', 'evt.treaty', 1750, 1750, [(BET, 'party', ''), (FRK, 'party', '')],
   'Queen Bety, Ratsimilaho\'s daughter, ceded Île Sainte-Marie (Nosy Boraha) to the French East India Company (30 July 1750); the French post was abandoned in 1754.',
   '拉齐米拉胡之女贝蒂女王将圣玛丽岛（诺西布拉哈）割予法国东印度公司（1750年7月30日）；法国据点于1754年被弃。', BTSRC, certainty=CT)
ev('Deposition of Zakavola', '扎卡沃拉被废', 'evt.coup', 1803, 1803, [(BET, 'affected', EN_)],
   'The Betsimisaraka deposed their king Zakavola with the help of the French governor-general Magallon (1803) and later killed him; the coast fell into anarchy until Radama I took Tamatave (1817).',
   '贝齐米萨拉卡人借法国总督马加隆之助废其王扎卡沃拉（1803年），后杀之；海岸陷于无政府，至拉达马一世取塔马塔夫（1817年）。', BTSRC, start_precision=YR, end_precision=YR)
ev('Independence of Madagascar', '马达加斯加独立', 'evt.independence', 1960, 1960, [(MGR, 'party', ST_), (FR5, 'party', '')],
   'The Malagasy Republic, a member state of the French Community since October 1958, became independent on 26 June 1960 under President Tsiranana.',
   '1958年10月起为法兰西共同体成员国之马尔加什共和国，于1960年6月26日在齐拉纳纳总统领导下独立。', SRC[MGR], certainty=CT)
ev('Rotaka of 1972', '1972年“罗塔卡”运动', 'evt.revolt', 1972, 1972, [(MGR, 'affected', PH_)],
   'Student strikes from April 1972 grew into a general uprising in Antananarivo (13 May, the shooting at the town hall); Tsiranana gave full powers to General Ramanantsoa (18 May 1972).',
   '1972年4月起之学生罢课发展为安塔那那利佛之全面起事（5月13日市政厅枪击）；齐拉纳纳授全权于拉马南措阿将军（1972年5月18日）。', SRC[MGR], certainty=CT)
ev('Assassination of Richard Ratsimandrava', '理查德·拉齐曼德拉瓦遇刺', 'evt.assassination', 1975, 1975, [(MGR, 'affected', '')],
   'Colonel Ratsimandrava, head of state and government for six days after Ramanantsoa\'s resignation, was shot dead in Antananarivo (11 February 1975); a National Military Directorate under Andriamahazo followed.',
   '拉马南措阿辞职后任国家元首兼政府首脑六日之拉齐曼德拉瓦上校于安塔那那利佛遇刺身亡（1975年2月11日）；随后由安德里亚马哈佐领导全国军事执政团。', SRC[MGR], certainty=CT)
ev('Malagasy constitutional referendum of 1975', '1975年马达加斯加宪法公投', 'evt.election', 1975, 1975, [(MGR, 'affected', EN_), (DRM, 'party', ST_)],
   'The referendum of 21 December 1975 approved the Charter of the Socialist Revolution, the new constitution and Ratsiraka as president; the Democratic Republic was proclaimed on 30–31 December.',
   '1975年12月21日之公投通过《社会主义革命宪章》、新宪法及拉齐拉卡任总统；民主共和国于12月30—31日宣布成立。', SRC[DRM], certainty=CT)
ev('Restoration of multiparty politics in Madagascar', '马达加斯加恢复多党制', 'evt.reform', 1990, 1990, [(DRM, 'affected', PH_)],
   'In March 1990 the obligation for parties to belong to the FNDR was lifted and independent parties were allowed, opening the way to the Forces Vives movement of 1991.',
   '1990年3月取消政党须加入保卫革命全国阵线之规定，允许独立政党，为1991年“生力军”运动开路。', SRC[DRM], start_precision=YR, end_precision=YR)
ev('Panorama Convention', '帕诺拉马协定', 'evt.treaty', 1991, 1991, [(DRM, 'affected', '')],
   'After months of strikes and the shooting at Iavoloha (10 August 1991), the convention of 31 October 1991 left Ratsiraka as president beside a High Authority of the State under Albert Zafy and a transitional government, to prepare a new constitution.',
   '经数月罢工与伊阿沃洛哈枪击（1991年8月10日）后，1991年10月31日之协定保留拉齐拉卡之总统职位，另设阿尔贝·扎菲领导之国家最高权力机构与过渡政府，以筹备新宪法。', SRC[DRM], certainty=CT)
ev('Malagasy constitutional referendum of 1992', '1992年马达加斯加宪法公投', 'evt.election', 1992, 1992, [(DRM, 'affected', EN_), (RMG, 'party', ST_)],
   'The referendum of 19 August 1992 approved the constitution of the Third Republic, promulgated on 18 September 1992.',
   '1992年8月19日之公投通过第三共和国宪法，1992年9月18日颁布。', SRC[RMG], certainty=CT)
ev('Malagasy constitutional referendum of 1995', '1995年马达加斯加宪法公投', 'evt.election', 1995, 1995, [(RMG, 'affected', PH_)],
   'The referendum of 17 September 1995, called by President Zafy, transferred the appointment of the prime minister from the National Assembly to the president (constitutional law of 13 October 1995).',
   '扎菲总统召集之1995年9月17日公投，将总理任命权自国民议会移交总统（1995年10月13日宪法性法律）。', SRC[RMG], certainty=CT)
ev('Impeachment of Albert Zafy', '阿尔贝·扎菲被弹劾', 'evt.constitution', 1996, 1996, [(RMG, 'affected', '')],
   'The National Assembly impeached President Zafy (July 1996); the High Constitutional Court confirmed it and he left office on 5 September 1996, Prime Minister Ratsirahonana acting as head of state.',
   '国民议会弹劾扎菲总统（1996年7月）；最高宪法法院予以确认，扎菲于1996年9月5日去职，由总理拉齐拉霍纳纳代行国家元首。', SRC[RMG], certainty=CT)
ev('Malagasy political crisis of 2002', '2002年马达加斯加政治危机', 'evt.civil_war', 2002, 2002, [(RMG, 'affected', PH_)],
   'After the disputed election of December 2001, Ravalomanana proclaimed himself president (22 February 2002) while Ratsiraka held out at Toamasina with the coastal governors; the court\'s recount (April–May) and the fighting ended with Ratsiraka\'s departure (5 July 2002).',
   '2001年12月选举有争议后，拉瓦卢马纳纳自宣为总统（2002年2月22日），拉齐拉卡则与沿海诸省省长据图阿马西纳；法院重新计票（4—5月）及战事以拉齐拉卡出走（2002年7月5日）告终。', SRC[RMG], certainty=CT)
ev('Malagasy coup of 2009', '2009年马达加斯加政变', 'evt.coup', 2009, 2009, [(RMG, 'affected', '')],
   'After months of protests led by Antananarivo\'s mayor Andry Rajoelina, Ravalomanana handed power to the military (17 March 2009), who passed it to Rajoelina as President of the High Transitional Authority.',
   '经安塔那那利佛市长安德里·拉乔利纳领导之数月抗议后，拉瓦卢马纳纳将权力交予军方（2009年3月17日），军方转交拉乔利纳任最高过渡当局主席。', SRC[RMG], certainty=CT)
ev('Malagasy constitutional referendum of 2010', '2010年马达加斯加宪法公投', 'evt.election', 2010, 2010, [(RMG, 'affected', '')],
   'The referendum of 17 November 2010 approved the constitution of the Fourth Republic, promulgated on 11 December 2010.',
   '2010年11月17日之公投通过第四共和国宪法，2010年12月11日颁布。', SRC[RMG], certainty=CT)
ev('Gen Z protests and the military takeover in Madagascar', '马达加斯加“Z世代”抗议与军方接管', 'evt.coup', 2025, 2025, [(RMG, 'affected', '')],
   'Protests over water and power cuts from 25 September 2025 grew into a movement against Rajoelina; the CAPSAT unit joined it (11 October), Rajoelina fled, the National Assembly impeached him and Colonel Randrianirina took power (14 October), sworn in on 17 October.',
   '2025年9月25日起因停水停电而起之抗议发展为反拉乔利纳运动；陆军人员与技术行政中心部队加入（10月11日），拉乔利纳出逃，国民议会弹劾之，兰德里安尼里纳上校掌权（10月14日），10月17日宣誓就职。',
   X2(SRC[RMG], NWS), certainty=CT)

# ------------------------------------------------------------------ 9. records (exclusions.csv): the tests of C031 and the related candidates (D9 a)
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh, region='reg.east_africa'):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=region, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S330)', reason_zh=rzh + '（S330）'))
X('Betsileo kingdoms (Isandra, Lalangina, Manandriana, Arindrano, Fisakana; c. 1650–1815)', '贝齐雷奥诸王国（伊桑德拉、拉兰吉纳、马南德里亚纳、阿林德拉诺、菲萨卡纳；约1650—1815年）',
  1650, 1815, CA, YR, 'i4', IMR, X2(W, IMW, WSN),
  'Fails I4 (S322 C031; S330 D9 a). The kingdoms of the southern highlands each had a king-list of tradition (WorldStatesmen: Isandra from '
  'Ralambovitaony to Andriamanalina III, Lalangina from Rahasamanarivo to Raindratsara, d. 1805, Manandriana from the 17th century, Arindrano, '
  'Fisakana), but no reign is dated before the Merina conquest (Lalangina and Isandra 1810; Andrianampoinimerina executed Andriamanalina) and no '
  'record of their time names two successive kings; the enwiki articles are stubs',
  '不符I4（S322 C031；S330 D9 a）。南部高原诸王国各有传说王表（WorldStatesmen：伊桑德拉自拉兰博维塔乌尼至安德里亚马纳利纳三世，拉兰吉纳自拉哈萨马纳里沃至赖因德拉察拉（1805年卒），马南德里亚纳自17世纪，'
  '阿林德拉诺，菲萨卡纳），然梅里纳征服（拉兰吉纳与伊桑德拉1810年；安德里亚南普安梅里纳处死安德里亚马纳利纳）前无一在位可系年，亦无同时代记载载两位相继之王；英文维基条目皆为简短条目')
X('Southern and south-eastern kingdoms of Madagascar (the Antemoro, Antanosy, Antesaka, Bara, Mahafaly, Antandroy and Tanala; c. 1500–1890)',
  '马达加斯加南部与东南部诸王国（安泰莫罗、安塔诺西、安泰萨卡、巴拉、马哈法利、安坦德罗伊与塔纳拉；约1500—1890年）', 1500, 1890, CA, YR, 'i4', MEN, X2(W, IMW, WSN, SKW),
  'Fails I4 (S322 C031; S330 D9 a). The Antemoro kings and ombiasy of the Matitanana with their sorabe manuscripts, the Zafiraminia chiefs of '
  'Anosy whom Flacourt knew at Fort-Dauphin, the Antesaka kingdom of Nosipandra, the Bara of the Zafimanely, the Mahafaly and Antandroy kingdoms '
  'and the Tanala are known from tradition and from European accounts of single chiefs; no source read gives a dated succession of two or more '
  'rulers over one kingdom (WorldStatesmen\'s Ibara list has three undated or approximate names and three rival chiefs of c. 1837). They may be '
  're-tested at the Stage 3 close if a dated list is found',
  '不符I4（S322 C031；S330 D9 a）。马蒂塔纳纳之安泰莫罗诸王与翁比亚西及其“索拉贝”手稿、弗拉库尔于多芬堡所识之阿诺西扎菲拉米尼亚诸首领、诺西潘德拉之安泰萨卡王国、扎菲马内利之巴拉人、马哈法利与'
  '安坦德罗伊诸王国以及塔纳拉人，皆见于传说及欧洲人关于个别首领之记述；所读资料未见任何一国有两位以上统治者之有年代之相继（WorldStatesmen之伊巴拉王表仅三个无年代或约年之名及约1837年三位'
  '对立首领）。若觅得有年代之王表，可于第三阶段收尾时重新检验')
X('Highland principalities annexed by Andrianampoinimerina (Imamo, Marovatana, Vonizongo; c. 1590–1800)', '安德里亚南普安梅里纳所并之高原诸公国（伊马莫、马罗瓦塔纳、沃尼宗戈；约1590—1800年）',
  1590, 1800, CA, CA, 'i4', IMR, X2(W, IMW, WSN),
  'Fails I4 (S330 D9 a). Imamo (WorldStatesmen: two kings at Manazary and Ambonihaza c. 1590 – 16.., two in 1796), Imarovatana (three rulers to '
  'after 1732, largely the Ambohidratrimo line) and Vonizongo are known only from the Merina traditions; their rulers paid tribute to or were '
  'kin of the Merina kings and were annexed in the 1790s. The four principalities of the division of Imerina (c. 1710–1797) are rival claimants '
  'within P00792 (S284 R3 a)',
  '不符I4（S330 D9 a）。伊马莫（WorldStatesmen：约1590年至16..年马纳扎里与安博尼哈扎二王，1796年二王）、伊马罗瓦塔纳（至1732年后之三位统治者，多属安布希德拉特里莫一系）与沃尼宗戈仅见于梅里纳传说；'
  '其统治者向梅里纳诸王纳贡或为其宗亲，于18世纪90年代被兼并。伊默里纳分裂时期之四公国（约1710—1797年）为P00792之对立君主（S284 R3 a）')
X('Northern Sakalava kingdoms after Boina (Bemihisatra and Bemazava, c. 1824–1896)', '博伊纳以后之北萨卡拉瓦诸王国（贝米希萨特拉与贝马扎瓦，约1824—1896年）', 1824, 1896, CA, YR, 'i2_t1', BOI,
  X2(W, SKW, WSN, SKX),
  'Fails I2 T1 (S322 C041; S330 D9 a). The two branches of the Boina line that split in the 18th century: the Bemihisatra of Oantitsy and Tsiomeko '
  'held the remnant of Boina to 1835–1840 (Boina\'s nominal years, P00851), and Tsiomeko ceded Nosy Be and part of the mainland to France (1840), '
  'which occupied the island (commandants from February 1841) and declared a protectorate over the Sakalava coast; the Bemazava of the Sambirano '
  'and Nosy Faly (from c. 1820) came under the same protection (1840–1841). France acted on the treaties at once (R4), so their later queens '
  '(Safy Mozongo, Binao) and kings ruled under French protection',
  '不符I2 T1（S322 C041；S330 D9 a）。18世纪自博伊纳王系分出之两支：奥安蒂齐与齐奥梅科之贝米希萨特拉据博伊纳残余之地至1835—1840年（博伊纳之名义年代，P00851），齐奥梅科将诺西贝及部分本岛之地'
  '割予法国（1840年），法国即占该岛（1841年2月起设指挥官）并宣布保护萨卡拉瓦海岸；桑比拉诺与诺西法利之贝马扎瓦（约1820年起）亦受同一保护（1840—1841年）。法国即据条约施行（R4），故其后诸女王'
  '（萨菲·莫宗戈、比瑙）与诸王皆在法国保护下统治')
X('Benyovszky\'s settlement at Antongil Bay (1774–1786)', '贝尼奥夫斯基之安通吉尔湾定居点（1774—1786年）', 1774, 1786, XA, XA, 'i1', BET, X2(W, BTW, WSN),
  'Fails I1 (S330 D9 a). Maurice Benyovszky founded a French post at Antongil Bay under a royal commission (February 1774), was proclaimed '
  'ampansacabe by some local chiefs and left in December 1776; the post was dismantled by French order (1779); his return with merchant backing '
  '(June 1785) ended when French troops killed him (24 May 1786): a commissioned post and then an adventurer\'s camp for less than a year, not a '
  'polity',
  '不符I1（S330 D9 a）。贝尼奥夫斯基奉王室委任于安通吉尔湾建法国据点（1774年2月），为部分当地首领尊为“安潘萨卡贝”，1776年12月离去；据点奉法国之命拆除（1779年）；其得商人支持再至（1785年6月），'
  '至法军杀之（1786年5月24日）而终：先为受委任之据点，后为不足一年之冒险者营地，非政权')
X('Kingdom of Tamatave under Jean René (1811–1828)', '让·勒内治下之塔马塔夫王国（1811—1828年）', 1811, 1828, YR, YR, 'i5_v1', IMR, X2(W, BTW, WSN),
  'Fails I5 V1 (S330 D9 a). After the anarchy of 1803–1811 the zana-malata trader Jean René ruled Tamatave (from February 1811, WorldStatesmen), '
  'with the British occupation of 1811 and the French agent Sylvain Roux holding the trade; Radama I took the town (1817) and kept Jean René as '
  'his agent with a regent named in 1822, until the annexation (1828): a local ruler under a foreign hold and then Radama\'s appointee. The '
  'Betsimisaraka Confederation (P02367) ended in 1803',
  '不符I5 V1（S330 D9 a）。1803—1811年无政府之后，扎纳马拉塔商人让·勒内治塔马塔夫（1811年2月起，WorldStatesmen），其间有1811年英国占领，法国代理人西尔万·鲁掌其贸易；拉达马一世取其城（1817年），'
  '留让·勒内为其代理人，1822年另立摄政，至被兼并（1828年）：先为外力控制下之地方统治者，后为拉达马所任命。贝齐米萨拉卡联盟（P02367）终于1803年')

# ------------------------------------------------------------------ 10. relations: none new (P01164 → P01253 → P01332 are in the data)

# ------------------------------------------------------------------ 11. administrations (W10)
ADS = X2(W, WSM, IMW, MGW)
AD = []
for nm, nz, typ, s_, e_, sp, ep, ids, nat, cc, q, cert, nen, nzh in [
        ('Fort-Dauphin (1642–1674)', '多芬堡（1642—1674年）', 'colony', 1642, 1674, XA, XA, FRK, '', 'MDG', '', CT,
         'W10 (S330; S322 C038): the French Company of the East\'s fort at Tolagnaro in Anosy (24 September 1642), governed by Pronis, Flacourt and '
         'their successors, renamed Eastern France (1664) under the Compagnie royale des Indes orientales, abandoned on 27 August 1674 after the '
         'massacre of the settlers; a re-settlement of 1768–1771 is in the note of WorldStatesmen.',
         'W10（S330；S322 C038）：法国东方公司于阿诺西之托拉尼亚鲁所建要塞（1642年9月24日），由普罗尼斯、弗拉库尔及其继任者治理，1664年于法国东印度公司下改称“东方法兰西”，1674年8月27日殖民者被屠后放弃；'
         '1768—1771年之再定居见WorldStatesmen注。'),
        ('Sainte-Marie de Madagascar (1818–1896)', '马达加斯加圣玛丽岛（1818—1896年）', 'colony', 1818, 1896, XA, XA, 'P00949;P00972;P01001;P01008;P01033', '', 'MDG', '', CT,
         'W10 (S330; S322 C038): Île Sainte-Marie (Nosy Boraha), ceded by Queen Bety (30 July 1750) and abandoned in 1754, French again from 15 '
         'October 1818 with posts at Tamatave, Foulpointe and Tintingue to 1831, under Bourbon (Réunion), then Mayotte (1843), a colony of its own '
         '(1853), then Réunion (1876) and Diego-Suarez (1888), until it was joined to Madagascar (28 January 1896).',
         'W10（S330；S322 C038）：圣玛丽岛（诺西布拉哈），贝蒂女王割让（1750年7月30日），1754年被弃，1818年10月15日起复归法国，至1831年并设塔马塔夫、富尔普安特与廷廷盖诸站，先隶波旁岛（留尼汪），后隶马约特'
         '（1843年），1853年自为殖民地，后隶留尼汪（1876年）与迪耶果苏亚雷斯（1888年），至并入马达加斯加（1896年1月28日）。'),
        ('Nossi-Bé (1840–1896)', '诺西贝（1840—1896年）', 'colony', 1840, 1896, XA, XA, 'P00972;P01001;P01008;P01033', '', 'MDG', '', CT,
         'W10 (S330; S322 C038): Nosy Be and its islets, ceded by the Sakalava queen Tsiomeko (14 July 1840) and by the Antankarana king Tsimiaro '
         '(5 April 1841), governed by French commandants from February 1841, under Mayotte (1843), a colony of its own (1877), until it was joined '
         'to Madagascar (6 August 1896); the base of France\'s protectorate claims over the Sakalava and Antankarana.',
         'W10（S330；S322 C038）：诺西贝及其小岛，由萨卡拉瓦女王齐奥梅科（1840年7月14日）与安坦卡拉纳王齐米亚罗（1841年4月5日）割让，1841年2月起由法国指挥官治理，隶马约特（1843年），1877年自为殖民地，'
         '至并入马达加斯加（1896年8月6日）；为法国对萨卡拉瓦与安坦卡拉纳主张保护之基地。'),
        ('Diego-Suarez (1885–1896)', '迪耶果苏亚雷斯（1885—1896年）', 'colony', 1885, 1896, XA, XA, FR3, '', 'MDG', '', CT,
         'W10 (S330): the bay and port of Antsiranana, ceded by Madagascar in the treaty of 17 December 1885 (Établissements français de '
         'Diego-Suarez), under French commandants (1886–1896), until it was joined to Madagascar (6 August 1896).',
         'W10（S330）：安齐拉纳纳湾与港，依1885年12月17日之约由马达加斯加割让（迪耶果苏亚雷斯法属据点），由法国指挥官治理（1886—1896年），至并入马达加斯加（1896年8月6日）。'),
        ('French Madagascar (1895–1960)', '法属马达加斯加（1895—1960年）', 'colony', 1895, 1960, XA, XA, f'{FR3};P02099;{UK};{FR4};{FR5}', IMR, 'MDG;COM', 'Q5501842', CT,
         'W10 (S330; S322 C064): the protectorate accepted by Ranavalona III (1 October 1895), annexed (1 January 1896) and made the Colony of '
         'Madagascar and Dependencies (law of 6 August 1896; colony from 27 September 1896), the monarchy abolished (28 February 1897), governed by '
         'Gallieni and his successors, with the Comoros attached (1912–1946); under Vichy (1940–1942) until the British occupation (May–November 1942; '
         'Free French civil administration from January 1943), an overseas territory (1946), the Malagasy uprising (1947–1948), the Malagasy '
         'Republic within the French Community (14 October 1958), until independence (26 June 1960). The Kingdom of Imerina ends in it (1895), as '
         'do the last Sakalava kingdom of Menabe (1897).',
         'W10（S330；S322 C064）：拉纳瓦洛娜三世接受之保护国（1895年10月1日），被兼并（1896年1月1日）并设为马达加斯加及属地殖民地（1896年8月6日法律；1896年9月27日起为殖民地），君主制被废（1897年2月28日），'
         '由加列尼及其继任者治理，1912—1946年附科摩罗；维希政权治下（1940—1942年）至英国占领（1942年5—11月；1943年1月起自由法国文官治理），1946年为海外领地，1947—1948年马达加斯加起义，'
         '1958年10月14日为法兰西共同体内之马尔加什共和国，至独立（1960年6月26日）。伊默里纳王国终于其中（1895年），梅纳贝之最后萨卡拉瓦王国亦然（1897年）。')]:
    AD.append(d.add_administration(name_en=nm, name_zh=nz, type=typ, start=s_, end=e_, start_precision=sp, end_precision=ep, admin_polity_ids=ids,
                                   native_polity_id=nat, present_day_codes=cc, wikidata=q, certainty=cert, source=ADS, note_en=nen, note_zh=nzh))

# ------------------------------------------------------------------ 11b. Cliopatria crosswalk (v0.21, cloned 2026-11-30)
for pid_, name, rel_, q, nen, nzh in [
        (IMR, 'Merina Kingdom', 'same', 'Q1071439', 'Snapshots 1792–1897 (67.3 in 1792, 113.2 in 1803, 374.3 in 1825, 427.2 from 1840); the polity starts c. 1540 and ends in 1895 (date_check)',
         '快照1792—1897年（1792年67.3，1803年113.2，1825年374.3，1840年起427.2）；本政体约始于1540年，止于1895年（date_check）'),
        (MGR, 'Madagascar', 'part', 'Q1019', 'One layer 1960–2024 (616.4) runs through the three republics; this polity is 1960–1975 (date_check)', '一个图层1960—2024年（616.4）贯穿三个共和国；本政体为1960—1975年（date_check）'),
        (DRM, 'Madagascar', 'part', 'Q1019', 'One layer 1960–2024 (616.4) runs through the three republics; this polity is 1975–1992', '一个图层1960—2024年（616.4）贯穿三个共和国；本政体为1975—1992年'),
        (RMG, 'Madagascar', 'part', 'Q1019', 'One layer 1960–2024 (616.4) runs through the three republics; this polity is from 1992', '一个图层1960—2024年（616.4）贯穿三个共和国；本政体自1992年起')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11c. flags (§7c): the national flag of the republics
for pid_, s_, e_ in [(MGR, 1960, 1975), (DRM, 1975, 1992), (RMG, 1992, '')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file='Flag of Madagascar.svg', evidence='official', source=SRC[pid_], name_en='Flag of Madagascar', name_zh='马达加斯加国旗',
               certainty=CT, note_en='A vertical white band beside horizontal red and green, adopted on 21 October 1958 (WorldStatesmen) and kept since.',
               note_zh='白色竖条与红绿两横条，1958年10月21日采用（WorldStatesmen），沿用至今。')

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
TRADN = L('royal traditions only.', '仅有王室传说。')
RICE = g('C', 'Rice paddies and cattle.', '稻田与牛只。')
CATT = g('C', 'Zebu herding and tribute in cattle.', '瘤牛放牧与以牛纳贡。')
IRON = g('C', 'Ironworking and hoe farming.', '冶铁与锄耕。')
ANC = g('C', 'Royal ancestor cult and diviners.', '王室祖先崇拜与占卜者。')
SLV = g('D', 'Slave raids and slave trading.', '掠奴与奴隶贸易。')
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
POOR = g('D', 'Widespread poverty.', '普遍贫困。')
RT = {
  IMR: [CC(RICE, g('C', 'Wars on the Vazimba.', '征伐瓦金巴人。'), g('C', 'Sampy cult and the fandroana.', '护符崇拜与王室沐浴节。'), IRON, g('C', 'Andriana caste and capitation tax.', '安德里亚纳等级与人头税。'), TRADN),
        CC(g('C', 'Rice fields of Betsimitatatra extended.', '扩建贝齐米塔塔特拉稻田。'), g('C', 'Firearms from the coast; Sakalava tribute.', '自沿海获火器；向萨卡拉瓦纳贡。'), ANC, IRON,
           g('B', 'Noble castes and fiefs defined by the king.', '国王定贵族等级与采邑。'), TRADN),
        CC(RICE, g('D', 'War among the four principalities.', '四公国相互征战。'), ANC, IRON, g('D', 'Kingdom divided among rival kings.', '王国分属敌对诸王。'), g('D', 'Civil war and slave raids.', '内战与掠奴。')),
        CC(g('B', 'Irrigation and markets organised by the king.', '国王组织灌溉与市场。'), g('B', 'Reunited Imerina; conquered the Betsileo.', '重新统一伊默里纳；征服贝齐雷奥。'), ANC, IRON,
           g('B', 'Six toko, laws and fanompoana labour.', '六省之制、法律与王室劳役。'), g('D', 'Slave exports to the coast.', '向沿海输出奴隶。')),
        CC(g('B', 'British subsidy and workshops.', '英国津贴与工场。'), g('A', 'British-trained army took most of the island.', '英国训练之军队取全岛大部。'), g('B', 'Missionary schools and Malagasy writing.', '传教士学校与马达加斯加文字。'),
           g('B', 'Firearms, crafts and printing introduced.', '引入火器、工艺与印刷。'), g('B', 'King of Madagascar; provinces under governors.', '马达加斯加国王；诸省设总督。'), g('C', 'Slave export banned; forced labour.', '禁奴隶输出；强制劳役。')),
        CC(g('C', 'Laborde\'s works; trade restricted.', '拉博德之工厂；贸易受限。'), g('B', 'Campaigns held the island; repelled French and British attacks.', '征战据岛；击退英法进攻。'),
           g('D', 'Christians persecuted.', '迫害基督徒。'), g('B', 'Laborde\'s foundries at Mantasoa.', '曼塔索阿拉博德之铸造厂。'), g('C', 'Queen\'s rule with prime ministers.', '女王与首相统治。'), g('D', 'Executions, forced labour and famine.', '处决、强制劳役与饥荒。')),
        CC(g('C', 'Lambert Charter concessions.', '兰贝尔特许状之特许权。'), OR, g('B', 'Freedom of religion restored.', '恢复宗教自由。'), OR, g('D', 'King strangled in a coup.', '国王于政变中被缢杀。'), OR),
        CC(g('C', 'Trade treaties with Britain, the US and France.', '与英美法之贸易条约。'), OR, g('B', 'Christian state church; schools spread.', '基督教国教会；学校普及。'), OR,
           g('B', 'Code of 305 articles; ministries (1881).', '305条法典；设各部（1881年）。'), g('C', 'Slavery continued until 1896.', '奴隶制延续至1896年。')),
        CC(g('D', 'Indemnity and loss of Diego-Suarez.', '赔款与失迪耶果苏亚雷斯。'), g('C', 'Held off France 1883–1885; defeated 1895.', '1883—1885年抵御法国；1895年战败。'), g('B', 'Literacy and churches widespread.', '识字与教会普及。'), OR,
           g('C', 'Prime minister\'s diplomacy between powers.', '首相周旋列强之外交。'), g('D', 'Fanompoana burdens; revolts and brigandage.', '王室劳役之重；起事与盗匪。'))],
  BOI: [CC(g('B', 'Majunga trade with Swahili and European ships.', '马任加与斯瓦希里及欧洲船只贸易。'), g('B', 'Conquered the north-west; hegemony to the far north.', '征服西北；霸权及于极北。'), ANC, IRON,
           g('C', 'King with manantany and council.', '国王与马南塔尼及会议。'), SLV),
        CC(g('B', 'Slave and cattle exports through Majunga.', '经马任加输出奴隶与牛只。'), g('C', 'Raids on Antongil Bay; wars with the French.', '袭掠安通吉尔湾；与法国交战。'), ANC, IRON,
           g('D', 'Royal line split; short reigns.', '王系分裂；在位短暂。'), SLV),
        CC(g('B', 'Prosperous trade with the Comoros and East Africa.', '与科摩罗及东非之繁荣贸易。'), g('C', 'Held off Andrianampoinimerina.', '抵御安德里亚南普安梅里纳。'), g('C', 'Islam spread at court.', '伊斯兰教传入宫廷。'), IRON,
           g('B', 'Ravahiny\'s alliances kept the peace.', '拉瓦希尼之联盟保持和平。'), ORDY),
        CC(g('C', 'Slaves imported from East Africa.', '自东非输入奴隶。'), g('D', 'Lost Majunga to Radama.', '为拉达马所夺马任加。'), g('C', 'Muslim and traditionalist elites divided.', '穆斯林与传统派精英分裂。'), IRON,
           g('D', 'Disputed succession and conquest.', '继承之争与被征服。'), SLV)],
  MEN: [CC(CATT, g('B', 'Conquests north of the Mangoky with firearms.', '凭火器征服曼戈基河以北。'), ANC, IRON, g('C', 'King at Mahabo with ombiasy.', '国王居马哈博，有翁比亚西。'), SLV),
        CC(g('B', 'Controlled the west-coast trade.', '控制西海岸贸易。'), g('B', 'Drove out rivals; Boina founded.', '逐敌手；博伊纳建立。'), ANC, IRON, g('C', 'Authoritarian king over the old institutions.', '国王专断凌驾旧制。'), SLV),
        CC(g('C', 'Slave and cattle trade; highland tribute.', '奴隶与牛只贸易；高原之贡。'), g('C', 'Raids on the highlands; succession wars.', '袭掠高原；继承之战。'), ANC, IRON, g('D', 'Civil war at each death.', '每逢君主卒即有内战。'), SLV),
        CC(CATT, g('D', 'Lost the south to the Merina.', '南部失于梅里纳。'), ANC, IRON, g('D', 'Nominal submission and revolt.', '名义臣服与复叛。'), g('D', 'War and garrisons.', '战争与驻军。')),
        CC(CATT, g('C', 'Raids into the highlands; resisted France.', '袭入高原；抵抗法国。'), ANC, IRON, g('C', 'Kings of the north beyond Merina rule.', '北部诸王在梅里纳统治之外。'), g('D', 'Slave trade until 1896.', '奴隶贸易至1896年。'))],
  ANT: [CC(CATT, g('C', 'Repelled the Sakalava with allies.', '借盟友击退萨卡拉瓦。'), ANC, IRON, g('C', 'Clans united under one king.', '诸氏族合于一王。'), TRADN),
        CC(CATT, g('D', 'Defeated by Radama\'s army.', '为拉达马之军所败。'), ANC, IRON, g('C', 'King over the clans until conquest.', '国王统辖诸氏族至被征服。'), ORDY)],
  BET: [CC(g('B', 'Rice, cattle and slaves sold to the French islands.', '向法属诸岛出售稻米、牛只与奴隶。'), g('B', 'Defeated the Tsikoa; held 200 miles of coast.', '败齐科阿人；据海岸二百英里。'), ANC,
           g('C', 'Firearms from the pirates and the French.', '自海盗与法国获火器。'), g('B', 'Uniform laws over allied chiefs.', '对结盟首领施行统一法律。'), SLV),
        CC(g('C', 'Slave trade with the French.', '与法国之奴隶贸易。'), g('D', 'Sainte-Marie ceded; Sakalava raids.', '割让圣玛丽岛；萨卡拉瓦袭掠。'), ANC, OR, g('D', 'Despotic kings; one assassinated.', '暴君；一王被杀。'), SLV),
        CC(g('D', 'Trade in French hands.', '贸易落入法国之手。'), g('D', 'Unable to hold the coast.', '无力保有海岸。'), ANC, OR, g('D', 'King deposed with French help.', '国王借法国之助被废。'), SLV)],
  MGR: [CC(g('C', 'Export crops; close ties with France.', '出口作物；与法国关系紧密。'), OR, OR, OR, g('C', 'Presidential rule with a dominant party.', '一党独大之总统制统治。'), g('C', 'Southern peasant revolt (1971).', '南部农民起事（1971年）。')),
        CC(g('C', 'Left the franc zone; nationalisations began.', '退出法郎区；开始国有化。'), OR, OR, OR, g('D', 'Military rule; a head of state assassinated.', '军政；一国家元首遇刺。'), OR)],
  DRM: [CC(g('D', 'Nationalisations; debt crisis and shortages.', '国有化；债务危机与短缺。'), OR, g('C', 'Malgachisation of schooling.', '教育马达加斯加化。'), OR, g('D', 'One-front socialist state.', '单一阵线之社会主义国家。'), POOR),
        CC(g('D', 'Structural adjustment; strikes.', '结构调整；罢工。'), OR, OR, OR, g('C', 'Transition by national convention.', '经全国协定过渡。'), POOR)],
  RMG: [CC(g('D', 'Economy in crisis.', '经济陷于危机。'), OR, OR, OR, g('C', 'Transitional institutions.', '过渡机构。'), POOR),
        CC(g('D', 'Stagnation and deficits.', '停滞与赤字。'), OR, OR, OR, g('C', 'President and prime minister in conflict.', '总统与总理冲突。'), POOR),
        CC(g('C', 'Export processing zones grew.', '出口加工区发展。'), OR, OR, OR, g('C', 'Impeachment and presidential revisions.', '弹劾与总统制修宪。'), POOR),
        CC(g('C', 'Growth until 2008; mining projects.', '至2008年增长；矿业项目。'), OR, OR, OR, g('C', 'Strong presidency after the 2002 crisis.', '2002年危机后之强势总统。'), POOR),
        CC(g('D', 'Aid suspended; economy contracted.', '援助中止；经济萎缩。'), OR, OR, OR, g('D', 'Unconstitutional transitional regime.', '违宪之过渡政权。'), POOR),
        CC(g('C', 'Slow recovery; vanilla and nickel exports.', '缓慢复苏；香草与镍出口。'), OR, OR, OR, g('C', 'Elected presidents; recurrent crises.', '民选总统；危机反复。'), POOR),
        CC(g('D', 'Power and water shortages.', '电力与供水短缺。'), OR, OR, OR, g('D', 'Military takeover; AU suspension.', '军方接管；被非盟停权。'), POOR)]}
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
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))],
          'labels:', [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(pid_)])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
