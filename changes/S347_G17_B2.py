"""S347 — S3-G17-B2: Brazil and the Guianas. The Empire of Brazil (P00964), the Brazilian republic (P01046), Guyana (P01208, the realm of
1966–1970) and the Co-operative Republic of Guyana (P01229) and the Republic of Suriname (P01260) re-phased by government type and their ruler
lists checked; the Riograndense Republic added (S345 C044); the Cabanagem tested (C042); the Dutch, British, English, French and Portuguese
colonies of the Guianas and the French colonies in Brazil as administrations (W10; S345 C013, C041).
Standards v1.64 (S309 D1: prime ministers by the dismissal test pending the Stage 3 close, Guyana and Suriname listed there by S345; the S328
labels: every span note states its start and end status in both languages; v1.57 I3: proclaimed governments; S322 R5 a: a government that claims
only to govern a unit of a state is not a polity).
Every ruler row checked against the English Wikipedia (the lists named in the sources below) and an independent list: WorldStatesmen "Brazil",
"Guyana" and "Suriname", read 2026-12-01; office changes after June 2026 checked by web search.
PROPOSED 2026-12-01 (S347). Report notes/sessions/2026-12-01-S347-G17-B2.md. Templates: changes/S346_G17_B1.py, changes/S344_G16_B9.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Empire's presidents of the Council of Ministers (1847–1889): 'a' entered as heads of government (32 rows; enwiki's "semi-parliamentary"
     government, the cabinet needing the confidence of the Chamber and of the emperor) | 'b' not entered: the 1824 constitution gave the executive to
     the emperor (−32 rows).
  D2 The republic 1889–1891: 'a' gov.provisional under Deodoro's Provisional Government to the constitution (24 February 1891) | 'b'
     gov.rep.presidential from 1889 (−1 phase).
  D3 Vargas's Estado Novo (1937–1945): 'a' gov.personalist (parties banned, the 1937 charter never put to its plebiscite) | 'b' gov.auth.
  D4 1961–1963: 'a' gov.rep.parliamentary with the three presidents of the Council of Ministers (+3 rows) | 'b' gov.rep.semi_presidential,
     president-parliamentary (president only).
  D5 The junta of 1969: 'a' its three members entered as acting heads of state (31 August – 30 October 1969, 60 days; +3 rows) | 'b' noted on
     Costa e Silva's and Médici's rows only.
  D6 Suriname, December 1990 – September 1991: 'a' gov.military (the "telephone coup": the army dismissed the government and the Assembly
     elected Kraag; Bouterse reinstated as commander on 31 December) | 'b' gov.provisional.
  D7 Bouterse 1980–1988: 'a' entered as effective ruler (chairman of the National Military Council; WorldStatesmen "de facto leader"; +1 row)
     | 'b' not entered (the presidents and prime ministers only).
  D8 The Cabanagem (C042): 'a' `i3` (X1538): the cabanos replaced the president of Grão-Pará and told the Court to send no more presidents
     until Pedro II's majority; no state was proclaimed (S322 R5 a) | 'b' added January 1835 – May 1836 (+1 polity).
  D9 The Riograndense Republic (C044): 'a' added 1836–1845, one phase, with José Gomes de Vasconcelos Jardim as acting president 1836–1837
     while Bento Gonçalves was a prisoner (WorldStatesmen) | 'b' Bento's row from his election (6 November 1836), Gomes Jardim not entered
     for 1836–1837 (−1 row).
  D10 The Brazilian federal territories (Acre 1904–1962, Iguaçu and Ponta Porã 1943–1946; C041): 'a' not entered as administrations: they
     were territories of the Brazilian federal state itself, inside its area (I1 units, as X1525) | 'b' entered as three administrations.
Run from the repo root:  python changes/S347_G17_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S347')
DATE = '2026-12-01'
W = 'enwiki'
EMP, REP, GUR, GUY, SUR = 'P00964', 'P01046', 'P01208', 'P01229', 'P01260'
POR, UK, NLD, DUT, BAT = 'P00528', 'P00859', 'P00950', 'P00812', 'P00905'
ENG, CWE = 'P00487', 'P01429'
FRA_K, FRA_R1, FRA_E1, FRA_K2, FRA_K3, FRA_R2, FRA_E2, FRA_R3, FRA_R4, FRA_R5 = (
    'P00339', 'P00904', 'P00920', 'P00949', 'P00972', 'P01001', 'P01008', 'P01033', 'P01115', 'P01157')
TAG = ('S3-G17-B2 (S347): ', 'S3-G17-B2（S347）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.south_america'
CLIO = 'cliopatria'
EP = ''

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    BRW=('enwiki_brazil_g17b2', 'English Wikipedia, "Empire of Brazil", "Brazil", "First Brazilian Republic", "Revolution of 1930", "Second Brazilian Republic", '
         '"Estado Novo (Brazil)", "Fourth Brazilian Republic", "Military dictatorship in Brazil", "History of Brazil (1985–present)", "Constitution of Brazil", '
         '"Demographics of Brazil", "Race and ethnicity in Brazil", "Religion in Brazil", "Flag of Brazil" (built-in browser, through the API, S347)',
         'https://en.wikipedia.org/wiki/Empire_of_Brazil',
         'Independence 7 September 1822, Pedro I acclaimed 12 October 1822, "a constitutional monarchy"; Pedro I abdicated on 7 April 1831; "A regency was '
         'elected to rule the country in the interim ... completely subordinated to the General Assembly"; the Additional Act of 1834; "The Emperor was declared '
         'fit to rule in July 1840"; the Eusébio de Queirós Law of 4 September 1850; the Paraguayan War; area 1889: 8,337,218 km²; population 4,000,000 (1823, '
         'government estimate), 7,000,700 (1854), the census of 1872: 9,930,478 (38.1% whites, 38.3% browns, 19.7% blacks, 3.9% Indians), of 1890: 14,333,915; the '
         'censuses of 1920–2022 (30,635,605; 41,236,315; 51,944,397; 94,508,583; 121,150,573; 146,917,459; 169,872,856; 190,755,799; 203,080,756); the colour '
         'census series (brancos 43.97% 1890, 63.47% 1940, 53.74% 2000, 47.73% 2010, 43.46% 2022; pardos 32.36%, 21.21%, 38.45%, 43.13%, 45.34%; pretos '
         '14.63%, 14.64%, 6.21%, 7.61%, 10.17%); Catholics 64.6% and Protestants 22.2% (2010); area 8,515,767 km²; the flags of 1822, 1853, 1889, 1960, 1968 '
         'and 1992.'),
    BRP=('enwiki_brazil_lists_g17b2', 'English Wikipedia, "List of presidents of Brazil", "List of prime ministers of Brazil", "Prime Minister of Brazil", '
         '"Diogo Antônio Feijó", "Pedro de Araújo Lima, Marquis of Olinda", "Francisco de Lima e Silva", "José da Costa Carvalho, Marquis of Monte Alegre", '
         '"João Bráulio Muniz", "José Joaquim Carneiro de Campos, Marquis of Caravelas" (built-in browser, through the API, S347)',
         'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Brazil',
         'Thirty-two presidents of the Council of Ministers 20 July 1847 – 15 November 1889 (Alves Branco to Ouro Preto) and three 8 September 1961 – 23 January '
         '1963 (Tancredo Neves, Brochado da Rocha, Hermes Lima); "the parliamentary system that was put in place in the reign of Pedro II can be termed a '
         'semi-parliamentary government"; presidents 15 November 1889 – present with the juntas of 1930 (10 days) and 1969 (31 August – 30 October 1969) and the '
         'acting presidents Linhares (94 days), Carlos Luz (3 days), Nereu Ramos (81 days) and Mazzilli (13 days, twice); the Provisional Triumviral Regency of 7 '
         'April – 17 June 1831 (Lima e Silva, Caravelas, Vergueiro), the Permanent Triune Regency (Lima e Silva, Bráulio Muniz, Costa Carvalho), Feijó regent 12 '
         'October 1835 – 18 September 1837, Araújo Lima 1837–1840; Lula "elected 2022, 2026".'),
    WSB=('worldstatesmen_brazil_g17b2', 'WorldStatesmen, "Brazil" (Brazil.html, with the Cabanagem, the Rio Grande Republic, the Catarina Republic, Acre and '
         'Counani), read 2026-12-01 (S347)', 'https://www.worldstatesmen.org/Brazil.html',
         '"12 Oct 1822 Empire of Brazil"; emperors Pedro I 12 Oct 1822 – 7 Apr 1831, Pedro II 7 Apr 1831 – 15 Nov 1889; the Provisional Regency 7 Apr – 18 Jun '
         '1831, the Permanent Regency 18 Jun 1831 – 12 Oct 1835 (Bráulio Muniz to 20 Sep 1835), Feijó 12 Oct 1835 – 19 Sep 1837, Araújo Lima 19 Sep 1837 – 23 Jul '
         '1840 (interim to 7 Oct 1838), Princess Isabel regent 25 May 1871 – 30 Mar 1872, 26 Mar 1876 – 26 Sep 1877, 30 Jun 1887 – 22 Aug 1888; the chairmen of the '
         'Council of Ministers from 20 Jul 1847 (with short ministries of 1847–1848 not in enwiki: Paula Sousa, Vergueiro, Sousa Franco) and of 1961–1963 (Moura '
         'Andrade 3–10 Jul 1962); presidents as enwiki, Deodoro "chief of the Provisional Government to 26 Feb 1891", Manuel Vitorino acting for Morais 10 Nov 1896 '
         '– 4 Mar 1897, Vargas "head of Provisional Government to 20 Jul 1934", the junta "acting for incapacitated Costa e Silva from 31 Aug 1969" to 30 Oct '
         '1969, Aureliano Chaves acting for Figueiredo 23 Sep – 12 Nov 1981 and 14 Jul – 26 Aug 1983, Itamar Franco acting from 2 Oct 1992, Temer acting from 12 '
         'May 2016; "political parties banned 2 Dec 1937 – 28 May 1945"; the Cabanagem: "The record does not suggest that the intent was to have Pará secede from '
         'the empire"; Rio Grande Republic 6 Nov 1836 – 28 Feb 1845, presidents José Gomes de Vasconcelos Jardim 6 Nov 1836 – 16 Dec 1837, Bento Gonçalves da '
         'Silva 16 Dec 1837 – 4 Aug 1843, Gomes Jardim 4 Aug 1843 – 28 Feb 1845, capitals Piratini 1836–1839, Caçapava do Sul 1839–1841, São Gabriel 1841–1842, '
         'Alegrete 1842–1845, population 260,000 (1851); "25 Feb 1904 Annexation of Acre".'),
    BRX=('brazil_independent_g17b2', 'Brazil independent sources: Gapminder and UN DESA via Statista, "Population of Brazil from 1800 to 2020"; Bethell (ed.), '
         'Brazil: Empire and Republic, 1822–1930 (Cambridge, chapters 2–3 summaries); Encyclopedia of Latin American History and Culture, "Cabanagem" '
         '(encyclopedia.com); ANPUH, "A quebra das garantias constitucionais no Pará" (after Raiol); news of October 2026 (NPR, Al Jazeera, AP via GPB, Xinhua '
         'via Global Times, 25–26 October 2026) (search extracts, 2026-12-01)', 'https://www.encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/cabanagem',
         'Brazil 1832 5.47, 1835 5.74, 1850 7.25, 1932 35.3, 1935 37.5, 1962 76.51, 1963 78.77 million (Gapminder/UN); "At the time of its independence from '
         'Portugal in 1822 Brazil had a population of between 4 and 5 million"; "In the early 1850s Brazil\'s population numbered a little over seven and a half '
         'million" (Bethell); the cabanos "sent a message to the imperial court in Rio de Janeiro, telling the government to send no more governors to Pará" '
         '(Encyclopedia); "a afirmação de que não seriam aceitos novos presidentes enviados pela Corte até a maioridade de D. Pedro II" (ANPUH, after Raiol); "In a '
         'stunning political comeback, Luiz Inácio Lula da Silva has been elected president of Brazil ... Sunday\'s runoff" (25 October 2026), Flávio Bolsonaro '
         'pledging to contest it.'),
    RGW=('enwiki_riograndense_g17b2', 'English Wikipedia, "Riograndense Republic", "Ragamuffin War", "Cabanagem", "Bento Gonçalves da Silva" (built-in browser, '
         'through the API, S347)', 'https://en.wikipedia.org/wiki/Riograndense_Republic',
         'Riograndense: "proclaimed on 11 September 1836 by general Antônio de Sousa Neto" after Seival; "Its first President, Bento Gonçalves, was appointed by '
         'the Ragamuffin Assembly and took office on 6 November 1836"; a constitution "signed ... in Alegrete ... on 8 February 1843"; "recognised only by the '
         'United Kingdom, France, and Uruguay"; five capitals; "on 1 March 1845, peace was signed: the Ponche Verde Treaty"; "With the Imperials controlling the '
         'key cities, the rebels were limited to the interior"; the Juliana Republic 29 July – 1 November 1839. Cabanagem: Belém taken 6–7 January 1835, Malcher '
         'chosen as president of the province, killed (February 1835), Vinagre, Angelim from August 1835; Belém abandoned in May 1836; amnesty 1839–1840.'),
    GYW=('enwiki_guyana_g17b2', 'English Wikipedia, "Guyana", "Guyana (1966–1970)", "President of Guyana", "Prime Minister of Guyana", "List of heads of state of '
         'Guyana", "Demographics of Guyana", "Religion in Guyana", "Languages of Guyana", "Flag of Guyana" (built-in browser, through the API, S347)',
         'https://en.wikipedia.org/wiki/Guyana',
         'Independence "as a dominion on 26 May 1966", a republic on 23 February 1970; governors-general Luyt 26 May – 16 December 1966, Rose 16 December 1966 – 10 '
         'November 1969 (died), Luckhoo (acting) 10 November 1969 – 23 February 1970; presidents Chung 17 March 1970 – 6 October 1980 (ceremonial), Burnham 6 '
         'October 1980 – 6 August 1985 (died), Hoyte to 9 October 1992, C. Jagan to 6 March 1997 (died), Hinds to 19 December 1997, J. Jagan to 11 August 1999 '
         '(resigned), Jagdeo to 3 December 2011, Ramotar to 16 May 2015, Granger to 2 August 2020, Ali from 2 August 2020 (re-elected 2025); "the president of '
         'Guyana is both head of state and head of government"; prime ministers from 1966 (Burnham, Reid, Hoyte, Green, Hinds, J. Jagan, Jagdeo, Nagamootoo, '
         'Phillips); area 214,969 km²; the censuses of 1970 (701,718), 1980 (759,567), 1991 (723,673), 2002 (751,223), 2012 (746,955), 2022 (878,674); UN 1985 '
         '752,000, 2020 750,000; Indians 51.9% (1980), 39.8% (2012), Blacks 30.8%, 29.3%; Christians about 61%, Hindus about a quarter (2012); English official, '
         'Guyanese Creole the vernacular.'),
    WSG=('worldstatesmen_guyana_g17b2', 'WorldStatesmen, "Guyana" (Guyana.htm: Berbice, Demerara-Essequibo, Pomeroon, British Guiana, Guyana), read 2026-12-01 '
         '(S347)', 'https://www.worldstatesmen.org/Guyana.htm',
         '"21 Jul 1831 Demerara-Essequibo, and Berbice united as the British Guiana colony"; "26 May 1966 Independence from U.K. (Guyana)"; "23 Feb 1970 Republic of '
         'Guyana (in occasional official, but not constitutional, use: Co-operative Republic of Guyana)"; "6 Oct 1980 Co-operative Republic of Guyana"; British '
         'occupations of the Dutch colonies 1781–1782, 1796–1802 and from 20/23 Sep 1803, British colonies 13 Aug 1814, ceded 20 Nov 1815; governors-general Luyt, '
         '"Sir Kenneth Sievewright Stoby (acting for Luyt)" 1 Nov – 15 Dec 1966, Rose, Luckhoo (acting) 10 Nov 1969 – 22 Feb 1970; presidents "Sir Edward Victor '
         'Luckhoo (acting)" 23 Feb – 17 Mar 1970, Chung, Burnham, Hoyte, C. Jagan, Hinds, J. Jagan, Jagdeo as enwiki.'),
    SRW=('enwiki_suriname_g17b2', 'English Wikipedia, "Suriname", "History of Suriname", "President of Suriname", "List of prime ministers of Suriname", "Vice '
         'President of Suriname", "National Military Council (Suriname)", "1990 Surinamese coup d\'état", "Demographics of Suriname", "Religion in Suriname", '
         '"Languages of Suriname", "Flag of Suriname" (built-in browser, through the API, S347)', 'https://en.wikipedia.org/wiki/Suriname',
         'Independence 25 November 1975; "Until 1987, the presidency was mostly a ceremonial post ... real power was vested in the prime minister"; the coup of 25 '
         'February 1980; the NMR "was the ruling military junta of Suriname between the 1980 Sergeants\' Coup and the 1987 general election ... chaired by Dési '
         'Bouterse" (Sital chairman at first, Bouterse "soon emerged as the strongman"); "From then until 1988, the presidents were essentially army-installed '
         'puppets of army commander Dési Bouterse"; the constitution of 1987, the president "head of state and head of government", elected by the Assembly, "an '
         'installed assembly-independent system"; the telephone coup of 24 December 1990 ("parliament and government were disbanded", Kraag president 29 December, '
         '"On 31 December, Bouterse was reappointed as commander-in-chief"); presidents and prime ministers as WorldStatesmen; area 163,820 km²; the censuses of '
         '1980 (354,860), 2004 (492,464), 2012 (541,638); UN 1975 364,000, 1990 407,000; 2022 estimate 632,638; Indians 37.6% (1972), 27.4% (2012), Creoles 31.4%, '
         '15.7%, Maroons 9.4%, 21.7%, Javanese 15.2%, 13.7%; Christians 48.4%, Hindus 22.3%, Muslims 13.9% (2012); Dutch official, Sranan Tongo the lingua franca.'),
    WSS=('worldstatesmen_suriname_g17b2', 'WorldStatesmen, "Suriname" (Suriname.html), read 2026-12-01 (S347)', 'https://www.worldstatesmen.org/Suriname.html',
         '"1650 - 6 Mar 1667 English settlement at Willoughby-Land"; "6 Mar 1667 Suriname colony"; British occupations 20 Aug 1799 – 4 Dec 1802 and 9 May 1804 – 27 '
         'Feb 1816; "15 Dec 1954 Autonomous part of The Netherlands, end of colonial status"; "25 Nov 1975 Independence"; "Chairman of the National Military '
         'Council (de facto leader) 25 Feb 1980 - 25 Jan 1988 Désiré \'Dési\' Delano Bouterse"; presidents Ferrier to 13 Aug 1980, Chin A Sen 13 Aug 1980 – 4 Feb '
         '1982, Ramdat Misier (acting) 7 Feb 1982 – 25 Jan 1988, Shankar 25 Jan 1988 – 29 Dec 1990, Kraag 29 Dec 1990 – 15 Sep 1991, Venetiaan, Wijdenbosch, '
         'Venetiaan, Bouterse 12 Aug 2010 – 16 Jul 2020, Santokhi 16 Jul 2020 – 16 Jul 2025 ("b. 1959 - d. 2026"), Geerlings-Simons from 16 Jul 2025; prime '
         'ministers Arron to 25 Feb 1980, Chin A Sen 15 Mar 1980 – 4 Feb 1982, Neijhorst, Alibux, Udenhout, Radhakishun, Wijdenbosch 7 Apr 1987 – 26 Jan 1988; '
         '"Vice Presidents (chairing the Council of Ministers ex officio)" from 26 Jan 1988.'),
    SRX=('suriname_guyana_independent_g17b2', 'Suriname and Guyana: news of 2026 (Reuters via AOL and Internazionale, AP via WTOP, Bloomberg, 30–31 March 2026) '
         '(search extracts, 2026-12-01)', 'https://wtop.com/world/2026/03/suriname-ex-president-chandrikapersad-santokhi-who-probed-the-1982-political-killings-dies-at-67/',
         '"Suriname\'s former president Chandrikapersad Santokhi, who governed from 2020 to 2025, died suddenly on Monday [30 March 2026] at the age of 67, his '
         'successor and the South American country\'s current president said" (Reuters).'),
    COW=('enwiki_guianas_colonies_g17b2', 'English Wikipedia, "British Guiana", "Essequibo (colony)", "Berbice", "Demerara", "Surinam (English colony)", "Surinam '
         '(Dutch colony)", "French Guiana", "Inini", "Portuguese conquest of French Guiana", "France Antarctique", "Equinoctial France", "Federal territories of '
         'Brazil", "Federal Territory of Iguaçu", "Federal Territory of Ponta Porã", "Acre (state)" (built-in browser, through the API, S347)',
         'https://en.wikipedia.org/wiki/British_Guiana',
         'Essequibo "a colony of the Dutch West India Company between 1616 and 1792 and a colony of the Dutch state from 1792 until 1815"; Demerara a separate '
         'colony from 18 October 1745, combined with Essequibo by the British on 28 April 1812; Berbice "between 1627 and 1792 a colony of the Dutch West India '
         'Company", the Van Peere fief to 1714, the Society of Berbice; "In 1831, the administration Essequibo-Demerara and Berbice was combined" as British Guiana; '
         'the Crown colony constitution of 1928; the constitution suspended 9 October 1953; "Upon the 1961 election, British Guiana also became self-governing, '
         'except as to defence and external matters"; Willoughbyland "founded in 1650"; Dutch Surinam "from 26 February 1667 ... until 15 December 1954, when '
         'Surinam became a constituent country of the Kingdom of the Netherlands", British occupation 1799–1802 and 1804–1816; French Guiana: "France did not '
         'establish a durable presence until colonists founded Cayenne in 1643", the Portuguese-British conquest of January 1809 and the Portuguese presence "until '
         '1817", Inini "administered separately between 6 June 1930 and 19 March 1946", a department "on 19 March 1946"; France Antarctique 1555–1567 "from Rio de '
         'Janeiro to Cabo Frio"; Equinoctial France at São Luís "lasted for 3 years" (1612–1615); the federal territories (Acre from 25 February 1904 to the state '
         'of 1962; Iguaçu 1943–1946; Ponta Porã "established in 1944") administered "directly by the federal government".'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests)
for vocab, src, tid, en, zh, parent, nen, nzh, extra, req in [
        ('languages', GYW, 'lang.guyanese_creole', 'Guyanese Creole', '圭亚那克里奥尔语', 'lang.germanic', 'The English-based creole of coastal Guyana (Creolese), the vernacular of most Guyanese',
         '圭亚那沿海之英语克里奥尔语（克里奥莱斯语），多数圭亚那人之日常语言', dict(level='language', iso639_3='gyn'), 'Guyanese Creole'),
        ('languages', SRW, 'lang.sranan_tongo', 'Sranan Tongo', '苏里南汤加语', 'lang.germanic', 'The English-based creole of coastal Suriname, the lingua franca of the country',
         '苏里南沿海之英语克里奥尔语，全国通用语', dict(level='language', iso639_3='srn'), 'Sranan Tongo'),
        ('languages', SRW, 'lang.caribbean_hindustani', 'Caribbean Hindustani', '加勒比印度斯坦语', 'lang.indo_aryan', 'The Bhojpuri-Awadhi koiné of the Indian Surinamese (Sarnami) and Guyanese',
         '苏里南（萨尔纳米语）与圭亚那印度裔之博杰普尔—阿瓦德混合语', dict(level='language', iso639_3='hns'), 'Caribbean Hindustani'),
        ('ethnic_groups', BRW, 'eth.branco', 'Branco (Brazilian census)', '白人（巴西人口普查）', '', 'Census category: prevalence rows only, with the census as source (S70 D9); "whites" of the Brazilian colour census',
         '人口普查类别：仅用于占比行，并以普查为来源（S70 D9）；巴西肤色普查之“白人”', dict(level='people'), 'White Brazilians'),
        ('ethnic_groups', BRW, 'eth.preto', 'Preto (Brazilian census)', '黑人（巴西人口普查）', '', 'Census category: prevalence rows only, with the census as source (S70 D9); "blacks" of the Brazilian colour census',
         '人口普查类别：仅用于占比行，并以普查为来源（S70 D9）；巴西肤色普查之“黑人”', dict(level='people'), 'Afro-Brazilians'),
        ('ethnic_groups', GYW, 'eth.indo_guyanese', 'Indo-Guyanese', '印度裔圭亚那人', 'eth.indo_aryan', 'Guyanese of Indian descent, from the indentured labourers of 1838–1917 (census category "Indian")',
         '印度裔圭亚那人，源自1838—1917年之契约劳工（人口普查类别“Indian”）', dict(level='people'), 'Indo-Guyanese'),
        ('ethnic_groups', GYW, 'eth.afro_guyanese', 'Afro-Guyanese', '非洲裔圭亚那人', '', 'Guyanese of African descent (census category "Black" / "African")',
         '非洲裔圭亚那人（人口普查类别“Black”/“African”）', dict(level='people'), 'Afro-Guyanese'),
        ('ethnic_groups', SRW, 'eth.indo_surinamese', 'Indo-Surinamese (Hindustanis)', '印度裔苏里南人（印度斯坦人）', 'eth.indo_aryan', 'Surinamese of Indian descent, from the indentured labourers of 1873–1916',
         '印度裔苏里南人，源自1873—1916年之契约劳工', dict(level='people'), 'Indo-Surinamese'),
        ('ethnic_groups', SRW, 'eth.surinamese_creole', 'Surinamese Creoles', '苏里南克里奥尔人', '', 'Afro-Surinamese of the coast (census category "Creole"), as distinct from the Maroons',
         '沿海之非洲裔苏里南人（人口普查类别“Creole”），有别于逃奴后裔', dict(level='people'), 'Afro-Surinamese'),
        ('ethnic_groups', SRW, 'eth.surinamese_maroons', 'Surinamese Maroons', '苏里南逃奴后裔', '', 'The Ndyuka, Saramaka, Matawai, Aluku, Paramaccan and Kwinti peoples (census category "Maroon")',
         '恩丢卡、萨拉马卡、马塔瓦伊、阿卢库、帕拉马卡与昆蒂诸民族（人口普查类别“Maroon”）', dict(level='people'), 'Surinamese Maroons')]:
    d.add_term(vocab, source=src, id=tid, en=en, zh=zh, parent=parent, note_en=nen, note_zh=nzh, **extra)
    d.request_wikidata(vocab, tid, req)
for src, tid, en, zh, nen, nzh, men, mzh, req in [
        (RGW, 'place.piratini', 'Piratini', '皮拉蒂尼', 'The first capital of the Riograndense Republic (1836–1839)', '南里奥格兰德共和国首都（1836—1839年）', 'Piratini, Rio Grande do Sul', '皮拉蒂尼（南里奥格兰德州）', 'Piratini (city)'),
        (RGW, 'place.cacapava_do_sul', 'Caçapava do Sul', '卡萨帕瓦杜苏尔', 'The capital of the Riograndense Republic 1839–1841', '南里奥格兰德共和国首都（1839—1841年）', 'Caçapava do Sul', '卡萨帕瓦杜苏尔', 'Caçapava do Sul'),
        (RGW, 'place.sao_gabriel_rs', 'São Gabriel', '圣加布里埃尔', 'The capital of the Riograndense Republic 1841–1842', '南里奥格兰德共和国首都（1841—1842年）', 'São Gabriel, Rio Grande do Sul', '圣加布里埃尔（南里奥格兰德州）',
         'São Gabriel, Rio Grande do Sul'),
        (RGW, 'place.alegrete', 'Alegrete', '阿雷格里蒂', 'The capital of the Riograndense Republic 1842–1845, where its constitution was signed (1843)', '南里奥格兰德共和国首都（1842—1845年），其宪法于此签署（1843年）',
         'Alegrete', '阿雷格里蒂', 'Alegrete')]:
    d.add_term('places', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country='BRA')
    d.request_wikidata('places', tid, req)
d.add_term('titles', source=BRP, id='title.member_of_the_military_junta', en='Member of the Military Junta', zh='军政府委员', note_en='A member of a ruling junta of '
           'service chiefs or ministers (Brazil 1969)', note_zh='由各军种首长或部长组成之执政军政府之成员（1969年巴西）', gender='n')


def P(s, e, en, zh, nen, nzh, short=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [EMP, REP, GUR, GUY, SUR]
SRC = {EMP: X2(W, BRW, BRP, WSB, BRX), REP: X2(W, BRW, BRP, WSB, BRX), GUR: X2(W, GYW, WSG), GUY: X2(W, GYW, WSG), SUR: X2(W, SRW, WSS, SRX)}
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)

d.set_polity(EMP, source=SRC[EMP], enwiki='Empire of Brazil', wikidata='Q217230')
SP(EMP, 1, 1822, 1889, XA, XA, CT,
   'The Empire of Brazil from the independence proclaimed by the Prince Regent Pedro (7 September 1822), acclaimed Pedro I on 12 October 1822, when the '
   'Kingdom of Brazil left the United Kingdom of Portugal (A0808); a constitutional monarchy under the charter of 25 March 1824 with the emperor\'s Moderating '
   'Power. The stored start is independence (no earlier start is claimed: Portuguese Brazil is an administration). Phases follow the government (A.3): Pedro I '
   'and the Cisplatine War; the Regency (1831–1840), elected by the General Assembly during Pedro II\'s minority; Pedro II\'s early reign; the parliamentary '
   'system with presidents of the Council of Ministers from 1847 (D1 a) and the Conciliation; the reforms and abolition from the Law of Free Birth (1871). '
   'Ends with the military coup that proclaimed the republic (15 November 1889; R1), the same state continuing as P01046; no later end is recorded (the '
   'imperial family went into exile without a government).',
   '巴西帝国，自摄政王佩德罗宣布独立（1822年9月7日）、1822年10月12日被拥立为佩德罗一世、巴西王国脱离葡萄牙联合王国（A0808）起；依1824年3月25日宪章之君主立宪制，皇帝握有调节权。'
   '所存起始即独立（未有更早之起始：葡属巴西为治理区）。阶段依政府划分（A.3）：佩德罗一世与西斯普拉丁战争；佩德罗二世未成年期间由大议会选出之摄政时期（1831—1840年）；佩德罗二世之早期统治；'
   '1847年起设部长会议主席之议会制（D1 a）与“和解”；自《自由腹法》（1871年）起之改革与废奴。止于宣布共和之军事政变（1889年11月15日；R1），同一国家延续为P01046；不另记其后之终止（皇室流亡，无政府）。')
d.set_polity(REP, source=SRC[REP], enwiki='Brazil', wikidata='Q155')
SP(REP, 1, 1889, '', XA, '', CT,
   'The Brazilian republic from the coup of 15 November 1889, when Deodoro da Fonseca\'s Provisional Government proclaimed the Republic of the United States of '
   'Brazil (Federative Republic of Brazil from 1967); the numbered "republics" of Brazilian historiography are regimes of the same federal state (v1.9, S56). '
   'The stored start is the proclamation (no earlier start is claimed: the Empire is P00964). Phases follow the government type (A.3): the Provisional '
   'Government to the constitution of 1891 (D2 a); the Old Republic; Vargas\'s provisional government from the Revolution of 1930; the constitution of 1934; '
   'the Estado Novo (1937–1945; D3 a); the Fourth Republic; the parliamentary interlude of 1961–1963 (D4 a); Goulart\'s presidency; the military regime of '
   '1964–1985, divided at Geisel\'s opening (1974); and the New Republic, divided by the governing presidents. The state continues, so no end is recorded.',
   '巴西共和国，自1889年11月15日政变、德奥多罗·达丰塞卡之临时政府宣布巴西合众国共和国（1967年起为巴西联邦共和国）起；巴西史学之编号“共和国”为同一联邦国家之不同政权（v1.9，S56）。'
   '所存起始即宣布共和（未有更早之起始：帝国为P00964）。阶段依政体划分（A.3）：至1891年宪法之临时政府（D2 a）；旧共和国；1930年革命后瓦加斯之临时政府；1934年宪法；“新国家”（1937—1945年；D3 a）；'
   '第四共和国；1961—1963年之议会制插曲（D4 a）；古拉特之总统任期；1964—1985年之军政权，以盖泽尔之开放（1974年）为界分为二；以及新共和国，依执政总统划分。国家延续，故未记终止。')
d.set_polity(GUR, source=SRC[GUR], enwiki='Guyana (1966–1970)', wikidata='Q5622720')
SP(GUR, 1, 1966, 1970, XA, XA, CT,
   'Guyana from independence (26 May 1966), when British Guiana (A0815) became a Commonwealth realm with Elizabeth II as queen, a governor-general and Forbes '
   'Burnham\'s PNC–UF coalition government. The stored start is independence (no earlier start is claimed: the Dutch and British colonies are administrations). '
   'One phase. Ends with the republic (23 February 1970, R1); the same state continued as P01229, so no later end of the realm is recorded.',
   '圭亚那，自独立（1966年5月26日）英属圭亚那（A0815）成为英联邦王国、以伊丽莎白二世为女王、设总督并由福布斯·伯纳姆之人民全国大会党—联合力量联合政府执政起。所存起始即独立（未有更早之起始：'
   '荷兰与英国殖民地为治理区）。一个阶段。止于共和（1970年2月23日，R1）；同一国家延续为P01229，故不另记王国其后之终止。')
d.set_polity(GUY, source=SRC[GUY], enwiki='Guyana', wikidata='Q734')
SP(GUY, 1, 1970, '', XA, '', CT,
   'The Republic of Guyana from 23 February 1970 (R1), styled the Co-operative Republic, constitutionally from 6 October 1980. The stored start is the republic '
   '(no earlier start is claimed: the realm of 1966–1970 is P01208). Phases follow the government type and the governing party (A.3): Burnham\'s premiership '
   'under a ceremonial president; the executive presidency of the constitution of 1980, under Burnham and then Hoyte (the PNC\'s rule to 1992); the PPP/C '
   'governments from the elections of 1992; Granger\'s APNU–AFC coalition (2015–2020); and Ali\'s PPP/C government from 2020, re-elected in 2025. Prime '
   'ministers after 1980 are appointed by the president and not entered (S309 D1, listed for the Stage 3 close). The state continues, so no end is recorded.',
   '圭亚那共和国，自1970年2月23日起（R1），称合作共和国，1980年10月6日起入宪。所存起始即共和（未有更早之起始：1966—1970年之王国为P01208）。阶段依政体与执政党划分（A.3）：礼仪性总统下伯纳姆之总理任期；'
   '1980年宪法之行政总统制，先后由伯纳姆与霍伊特执掌（人民全国大会党执政至1992年）；1992年选举后之人民进步党/公民政府；格兰杰之团结与变革联盟（2015—2020年）；以及2020年起、2025年连任之阿里之'
   '人民进步党/公民政府。1980年后之总理由总统任命，不录（S309 D1，列入第三阶段收尾事项）。国家延续，故未记终止。')
d.set_polity(SUR, source=SRC[SUR], enwiki='Suriname', wikidata='Q730')
SP(SUR, 1, 1975, '', XA, '', CT,
   'The Republic of Suriname from independence (25 November 1975), when the autonomous country of the Kingdom of the Netherlands (A0818) left the Kingdom. The '
   'stored start is independence (no earlier start is claimed: the English and Dutch colonies are administrations). Phases follow the government type (A.3): '
   'the parliamentary republic under Ferrier and Arron; military rule after the Sergeants\' Coup (25 February 1980) under the National Military Council and '
   'Bouterse (D7 a), with civilian presidents and prime ministers; the constitution of 1987, which made the president, elected by the National Assembly, head '
   'of state and government (president only, S309 D1); the army\'s "telephone coup" and Kraag\'s government (24 December 1990 – 16 September 1991; D6 a); the '
   'New Front and Wijdenbosch governments; Bouterse\'s elected presidency (2010–2020); and the governments of Santokhi and Geerlings-Simons. The state '
   'continues, so no end is recorded.',
   '苏里南共和国，自独立（1975年11月25日）荷兰王国之自治国（A0818）脱离王国起。所存起始即独立（未有更早之起始：英国与荷兰殖民地为治理区）。阶段依政体划分（A.3）：费里埃与阿伦之议会共和国；'
   '“中士政变”（1980年2月25日）后国家军事委员会与鲍特瑟之军人统治（D7 a），设文职总统与总理；1987年宪法，由国民议会选出之总统兼国家元首与政府首脑（仅录总统，S309 D1）；军队之“电话政变”与'
   '克拉格政府（1990年12月24日—1991年9月16日；D6 a）；新阵线与韦登博斯政府；鲍特瑟之民选总统任期（2010—2020年）；以及桑托希与赫尔林斯-西蒙斯之政府。国家延续，故未记终止。')

PH = {}
PH[EMP] = d.rephase(EMP, [
    P(1822, 1831, 'Pedro I', '佩德罗一世',
      'From independence (1822): the war of independence to 1824, the dissolution of the Constituent Assembly (November 1823) and the charter of 1824, the '
      'Confederation of the Equator, the Cisplatine War and the loss of Uruguay (1825–1828), the opening of the General Assembly (1826), until Pedro I '
      'abdicated for his son (7 April 1831).',
      '自独立（1822年）起：至1824年之独立战争，解散制宪会议（1823年11月）与1824年宪章，赤道邦联，西斯普拉丁战争与失去乌拉圭（1825—1828年），大议会开幕（1826年），至佩德罗一世为其子退位（1831年4月7日）止。',
      short=('the first emperor\'s reign', '第一位皇帝之统治')),
    P(1831, 1840, 'The Regency', '摄政时期',
      'From the abdication (7 April 1831): the provisional and permanent triune regencies, the Additional Act of 1834 and the single regencies of Feijó and '
      'Araújo Lima, the provincial revolts (the Cabanagem, the Ragamuffin War, the Sabinada, the Balaiada), until Pedro II was declared of age (23 July 1840).',
      '自退位（1831年4月7日）起：临时与常设三人摄政，1834年补充法案，费若与阿劳若·利马之单人摄政，诸省叛乱（卡巴纳任、破衫汉战争、萨比纳达、巴拉亚达），至佩德罗二世被宣布成年（1840年7月23日）止。',
      short=('the minority of Pedro II, a constitutional boundary at each end', '佩德罗二世未成年期，两端皆为宪制界线')),
    P(1840, 1850, 'Pedro II\'s early reign', '佩德罗二世之早期统治',
      'From the declaration of majority (1840): the courtier cabinets, the liberal revolts of 1842, the end of the Ragamuffin War (1845), the creation of the '
      'presidency of the Council of Ministers (1847), the Praieira revolt (1848–1849), until the Eusébio de Queirós Law ended the slave trade (4 September 1850).',
      '自宣布成年（1840年）起：宫廷派内阁，1842年自由派起事，破衫汉战争结束（1845年），设部长会议主席（1847年），海滨起义（1848—1849年），至《欧塞比奥·德凯罗斯法》终结奴隶贸易（1850年9月4日）止。'),
    P(1850, 1871, 'The Conciliation and the Paraguayan War', '和解与巴拉圭战争',
      'From the end of the slave trade (1850): the Platine War and Rosas\'s fall (1852), Paraná\'s Conciliation cabinet (1853–1856), the railways and '
      'telegraph, the Christie Question, the Uruguayan and Paraguayan wars (1864–1870), until the Law of Free Birth (28 September 1871).',
      '自奴隶贸易终止（1850年）起：普拉塔战争与罗萨斯倒台（1852年），巴拉那之和解内阁（1853—1856年），铁路与电报，克里斯蒂问题，乌拉圭与巴拉圭战争（1864—1870年），至《自由腹法》（1871年9月28日）止。'),
    P(1871, 1889, 'Reform and abolition', '改革与废奴',
      'From the Law of Free Birth (1871): Rio Branco\'s cabinet, Princess Isabel\'s regencies, the religious question, the Saraiva electoral law (1881), the '
      'Sexagenarian Law (1885), the Golden Law abolishing slavery (13 May 1888), until the coup of 15 November 1889.',
      '自《自由腹法》（1871年）起：里约布朗库内阁，伊莎贝尔公主之摄政，宗教问题，萨拉伊瓦选举法（1881年），《六十岁法》（1885年），废除奴隶制之《黄金法》（1888年5月13日），至1889年11月15日政变止。')],
    source=SRC[EMP], reason='S347: five phases by government and reign')
PH[REP] = d.rephase(REP, [
    P(1889, 1891, 'The Provisional Government', '临时政府',
      'From the coup of 15 November 1889: Deodoro\'s Provisional Government, the federal decree, the separation of church and state, the Encilhamento, the '
      'Constituent Congress, until the constitution of 24 February 1891 and Deodoro\'s election as president (25 February 1891).',
      '自1889年11月15日政变起：德奥多罗之临时政府，联邦法令，政教分离，“上鞍”投机风潮，制宪议会，至1891年2月24日宪法与德奥多罗当选总统（1891年2月25日）止。',
      short=('the provisional government between the coup and the constitution (D2 a)', '政变与宪法之间之临时政府（D2 a）')),
    P(1891, 1930, 'The Old Republic', '旧共和国',
      'From the constitution of 1891: Deodoro\'s resignation and Floriano Peixoto\'s rule (the Federalist and Naval revolts, 1893–1895), the oligarchic '
      '"politics of the governors" and café com leite, Canudos, the annexation of Acre (1904), the tenentes\' revolts (1922, 1924) and the Prestes Column, until '
      'Washington Luís was deposed (24 October 1930).',
      '自1891年宪法起：德奥多罗辞职与弗洛里亚诺·佩肖托之统治（联邦主义者与海军叛乱，1893—1895年），寡头之“州长政治”与“咖啡加牛奶”，卡努杜斯，兼并阿克里（1904年），尉官起义（1922、1924年）与'
      '普雷斯特斯纵队，至华盛顿·路易斯被推翻（1930年10月24日）止。'),
    P(1930, 1934, 'Vargas\'s Provisional Government', '瓦加斯之临时政府',
      'From the Revolution of 1930: the junta and Vargas\'s Provisional Government (3 November 1930), rule by decree with interventors in the states, the '
      'Constitutionalist Revolution of São Paulo (1932), until the constitution of 16 July 1934 and Vargas\'s election by the Constituent Assembly.',
      '自1930年革命起：军政府与瓦加斯之临时政府（1930年11月3日），以法令统治并向各州派驻干预官，圣保罗护宪革命（1932年），至1934年7月16日宪法与瓦加斯由制宪议会选出止。',
      short=('the provisional government between the revolution and the constitution', '革命与宪法之间之临时政府')),
    P(1934, 1937, 'The constitutional republic of 1934', '1934年之立宪共和国',
      'From the constitution of 1934: the Integralists and the National Liberation Alliance, the communist uprising (November 1935) and the state of siege, '
      'until Vargas\'s self-coup (10 November 1937).',
      '自1934年宪法起：整体主义者与民族解放联盟，共产党起义（1935年11月）与戒严，至瓦加斯之自我政变（1937年11月10日）止。',
      short=('the constitution of 1934, ended by the self-coup', '1934年宪法，止于自我政变')),
    P(1937, 1945, 'The Estado Novo', '“新国家”',
      'From the self-coup of 10 November 1937: the corporatist charter, parties banned (2 December 1937), the Integralist putsch (1938), industrialisation, '
      'Brazil\'s entry into the Second World War (1942) and the expeditionary force in Italy, until the army deposed Vargas (29 October 1945).',
      '自1937年11月10日自我政变起：社团主义宪章，取缔政党（1937年12月2日），整体主义者政变（1938年），工业化，巴西参加第二次世界大战（1942年）与赴意远征军，至军队推翻瓦加斯（1945年10月29日）止。',
      short=('Vargas\'s dictatorship (D3 a)', '瓦加斯之独裁（D3 a）')),
    P(1945, 1961, 'The Fourth Republic', '第四共和国',
      'From Vargas\'s deposition (1945): Linhares\'s caretaker presidency, the elections of December 1945, the constitution of 18 September 1946, Dutra, Vargas\'s '
      'return and suicide (1954), the "preventive coup" of 1955, Kubitschek\'s Targets Plan and Brasília (1960), Quadros\'s resignation (25 August 1961), '
      'until the parliamentary amendment (in force 8 September 1961).',
      '自瓦加斯被推翻（1945年）起：利尼亚雷斯之看守总统任期，1945年12月选举，1946年9月18日宪法，杜特拉，瓦加斯复出与自杀（1954年），1955年“预防性政变”，库比契克之目标计划与巴西利亚（1960年），'
      '夸德罗斯辞职（1961年8月25日），至议会制修正案（1961年9月8日生效）止。'),
    P(1961, 1963, 'The parliamentary interlude', '议会制插曲',
      'From the Additional Act (8 September 1961): Goulart as president with a Council of Ministers responsible to the Chamber under Tancredo Neves, Brochado da '
      'Rocha and Hermes Lima (D4 a), until the plebiscite of 6 January 1963 restored the presidential system (in force 23 January 1963).',
      '自补充法案（1961年9月8日）起：古拉特任总统，设对众议院负责之部长会议，先后由坦克雷多·内维斯、布罗沙多·达罗沙与埃尔梅斯·利马主持（D4 a），至1963年1月6日公投恢复总统制（1963年1月23日生效）止。',
      short=('the parliamentary system of 1961–1963', '1961—1963年之议会制')),
    P(1963, 1964, 'Goulart\'s presidency', '古拉特之总统任期',
      'From the plebiscite (January 1963): Goulart\'s Basic Reforms, the Three-Year Plan, the sergeants\' revolt in Brasília and the Central do Brasil rally '
      '(13 March 1964), until the military coup (31 March – 2 April 1964).',
      '自公投（1963年1月）起：古拉特之基本改革，三年计划，巴西利亚中士叛乱与巴西中央车站集会（1964年3月13日），至军事政变（1964年3月31日—4月2日）止。',
      short=('the restored presidency ended by the coup', '恢复之总统制，止于政变')),
    P(1964, 1974, 'The military regime: the hard line', '军政权：强硬时期',
      'From the coup of 1964: the Institutional Acts, Castelo Branco, the two-party system of ARENA and the MDB (1965), the constitution of 1967, Costa e '
      'Silva and AI-5 (13 December 1968), the junta of 1969 (D5 a), Médici\'s "years of lead" and the economic miracle, until Geisel\'s inauguration (15 March '
      '1974).',
      '自1964年政变起：诸制度法令，卡斯特洛·布朗库，国家革新联盟与巴西民主运动之两党制（1965年），1967年宪法，科斯塔—席尔瓦与第五号制度法令（1968年12月13日），1969年军政府（D5 a），梅迪西之“铅灰年代”'
      '与经济奇迹，至盖泽尔就职（1974年3月15日）止。'),
    P(1974, 1985, 'The military regime: the opening', '军政权：开放时期',
      'From Geisel\'s inauguration (1974): the "slow, gradual and safe" distensão, the MDB\'s gains of 1974, the oil shocks and debt, AI-5 revoked (1978), '
      'Figueiredo\'s abertura and amnesty (1979), the multiparty reform, the Diretas Já campaign (1984), until the indirect election of Tancredo Neves and '
      'Sarney\'s inauguration (15 March 1985).',
      '自盖泽尔就职（1974年）起：“缓慢、渐进、稳妥”之缓和，巴西民主运动1974年之进展，石油危机与债务，撤销第五号制度法令（1978年），菲格雷多之开放与大赦（1979年），多党改革，“立即直选”运动（1984年），'
      '至坦克雷多·内维斯间接当选与萨尔内就职（1985年3月15日）止。'),
    P(1985, 1995, 'The New Republic: transition and inflation', '新共和国：过渡与通胀',
      'From the return of civilian rule (1985): Sarney\'s presidency and the Cruzado Plan, the constitution of 5 October 1988, Collor\'s election (1989) and '
      'impeachment (1992), Itamar Franco and the Real Plan (1994), until Cardoso\'s inauguration (1 January 1995).',
      '自恢复文官统治（1985年）起：萨尔内之总统任期与克鲁扎多计划，1988年10月5日宪法，科洛尔当选（1989年）与弹劾（1992年），伊塔马尔·佛朗哥与雷亚尔计划（1994年），至卡多佐就职（1995年1月1日）止。'),
    P(1995, 2003, 'Cardoso\'s presidency', '卡多佐之总统任期',
      'From Cardoso\'s inauguration (1995): stabilisation and privatisation, the re-election amendment (1997), the devaluation of 1999 and the Fiscal '
      'Responsibility Law, until Lula\'s inauguration (1 January 2003).',
      '自卡多佐就职（1995年）起：稳定与私有化，连任修正案（1997年），1999年货币贬值与《财政责任法》，至卢拉就职（2003年1月1日）止。',
      short=('the PSDB\'s two terms', '巴西社会民主党之两个任期')),
    P(2003, 2016, 'The Workers\' Party governments', '劳工党政府',
      'From Lula\'s inauguration (2003): Bolsa Família and the commodity boom, the Mensalão scandal, Rousseff\'s election (2010), the protests of 2013, the Lava '
      'Jato investigation and the recession, until Rousseff\'s suspension (12 May 2016) and removal (31 August 2016).',
      '自卢拉就职（2003年）起：家庭补助金计划与大宗商品繁荣，月费丑闻，罗塞夫当选（2010年），2013年抗议，洗车行动调查与衰退，至罗塞夫被停职（2016年5月12日）与罢免（2016年8月31日）止。'),
    P(2016, '', 'Temer, Bolsonaro and Lula\'s return', '特梅尔、博索纳罗与卢拉之回归',
      'From Rousseff\'s removal (2016): Temer\'s presidency, Bolsonaro\'s election (2018) and the pandemic, Lula\'s third term from 2023 after the riots of 8 '
      'January 2023, Bolsonaro\'s conviction for the coup plot, and Lula\'s re-election in the run-off of 25 October 2026; in office in November 2026.',
      '自罗塞夫被罢免（2016年）起：特梅尔之总统任期，博索纳罗当选（2018年）与疫情，2023年1月8日骚乱后卢拉之第三任期，博索纳罗因政变阴谋被定罪，以及卢拉于2026年10月25日决选中连任；2026年11月仍在任。',
      short=('the presidents since the impeachment of 2016', '2016年弹劾以来之诸总统'))],
    source=SRC[REP], reason='S347: fourteen phases by government type and governing party')
PH[GUR] = d.rephase(GUR, [
    P(1966, 1970, 'The independent realm', '独立之王国',
      'From independence (1966): Burnham\'s PNC–UF coalition, the Rupununi uprising (January 1969), the PNC\'s majority in the disputed elections of December '
      '1968, the Port of Spain Protocol with Venezuela (June 1970, signed after), until the republic (23 February 1970).',
      '自独立（1966年）起：伯纳姆之人民全国大会党—联合力量联合政府，鲁普努尼起事（1969年1月），人民全国大会党于有争议之1968年12月选举中取得多数，与委内瑞拉之《西班牙港议定书》（1970年6月，其后签署），至共和（1970年2月23日）止。',
      short=('the realm between independence and the republic', '独立与共和之间之王国'))],
    source=SRC[GUR], reason='S347: one phase')
PH[GUY] = d.rephase(GUY, [
    P(1970, 1980, 'Burnham\'s premiership', '伯纳姆之总理任期',
      'From the republic (1970): the "co-operative socialism" and the nationalisation of bauxite (1971) and sugar (1976), the Declaration of Sophia on the '
      'paramountcy of the party (1974), the referendum of 1978, Jonestown, Walter Rodney\'s murder (June 1980), until the constitution of 6 October 1980.',
      '自共和（1970年）起：“合作社会主义”与铝土矿（1971年）及蔗糖（1976年）之国有化，关于党之至高地位之《索菲亚宣言》（1974年），1978年公投，琼斯镇，沃尔特·罗德尼遇害（1980年6月），至1980年10月6日宪法止。'),
    P(1980, 1985, 'Burnham\'s executive presidency', '伯纳姆之行政总统任期',
      'From the constitution of 1980: the executive presidency, the rigged elections of December 1980, the economic collapse and shortages, until Burnham\'s '
      'death (6 August 1985).',
      '自1980年宪法起：行政总统制，1980年12月之舞弊选举，经济崩溃与物资短缺，至伯纳姆去世（1985年8月6日）止。',
      short=('the founder\'s last years, ended by his death', '开国者之最后岁月，止于其去世')),
    P(1985, 1992, 'Hoyte\'s presidency', '霍伊特之总统任期',
      'From Burnham\'s death (1985): the Economic Recovery Programme with the IMF, liberalisation and the electoral reforms, until the PNC lost the free '
      'elections of 5 October 1992.',
      '自伯纳姆去世（1985年）起：与国际货币基金组织合作之经济复苏计划，自由化与选举改革，至人民全国大会党于1992年10月5日自由选举中落败止。',
      short=('the PNC\'s last government', '人民全国大会党之最后政府')),
    P(1992, 2015, 'The PPP/C governments', '人民进步党/公民政府',
      'From the elections of 1992: Cheddi Jagan, Hinds and Janet Jagan, Jagdeo\'s presidency (1999–2011) and the constitution reform of 2001, Ramotar\'s '
      'minority government and the prorogation of 2014, until the PPP/C lost the election of 11 May 2015.',
      '自1992年选举起：切迪·贾根、欣兹与珍妮特·贾根，贾格迪奥之总统任期（1999—2011年）与2001年修宪，拉莫塔尔之少数政府与2014年议会休会，至人民进步党/公民于2015年5月11日选举中落败止。'),
    P(2015, 2020, 'Granger\'s coalition', '格兰杰之联合政府',
      'From the election of 2015: the APNU–AFC government, the discovery of oil (2015), the no-confidence vote of December 2018, until the disputed election of '
      'March 2020 and the recount, which ended with Ali\'s inauguration (2 August 2020).',
      '自2015年选举起：团结与变革联盟政府，发现石油（2015年），2018年12月不信任投票，至2020年3月有争议之选举与重新计票，以阿里就职（2020年8月2日）告终。',
      short=('one coalition term', '一届联合政府任期')),
    P(2020, '', 'Ali\'s PPP/C government', '阿里之人民进步党/公民政府',
      'From Ali\'s inauguration (2020): oil production from December 2019 and the fastest growth in the world, the Essequibo dispute with Venezuela (the '
      'referendum of December 2023 and the Argyle Declaration), Ali\'s re-election (1 September 2025); in office in November 2026.',
      '自阿里就职（2020年）起：2019年12月起之石油生产与全球最快增长，与委内瑞拉之埃塞奎博争端（2023年12月公投与《阿盖尔宣言》），阿里连任（2025年9月1日）；2026年11月仍在任。',
      short=('the government of the present president', '现任总统之政府'))],
    source=SRC[GUY], reason='S347: six phases by government type and governing party')
PH[SUR] = d.rephase(SUR, [
    P(1975, 1980, 'The parliamentary republic', '议会共和国',
      'From independence (1975): the emigration of about a third of the population to the Netherlands, Dutch aid, Arron\'s NPK governments and the elections of '
      '1977, until the Sergeants\' Coup (25 February 1980).',
      '自独立（1975年）起：约三分之一人口移居荷兰，荷兰援助，阿伦之民族党联合政府与1977年选举，至“中士政变”（1980年2月25日）止。',
      short=('the first constitution, ended by the coup', '首部宪法，止于政变')),
    P(1980, 1988, 'Military rule', '军人统治',
      'From the coup (1980): the National Military Council and Bouterse (D7 a), the civilian governments of Chin A Sen and the presidents under the army, the '
      'December murders (8 December 1982) and the end of Dutch aid, the Interior War with Brunswijk\'s Jungle Commando (from 1986), the constitution approved '
      'on 30 September 1987 and the elections of 25 November 1987, until Shankar\'s inauguration (25 January 1988).',
      '自政变（1980年）起：国家军事委员会与鲍特瑟（D7 a），陈亚先之文官政府及军队下之诸总统，“十二月谋杀”（1982年12月8日）与荷兰援助中止，与布伦斯韦克之丛林突击队之内战（1986年起），1987年9月30日通过之宪法与'
      '1987年11月25日选举，至尚卡尔就职（1988年1月25日）止。',
      short=('the military regime of 1980–1988', '1980—1988年之军政权')),
    P(1988, 1990, 'Shankar\'s presidency', '尚卡尔之总统任期',
      'From the constitution of 1987 in force: Shankar and the Front for Democracy and Development, the Interior War and the Kourou Accord (1989), until the '
      'telephone coup (24 December 1990).',
      '自1987年宪法施行起：尚卡尔与民主与发展阵线，内战与库鲁协议（1989年），至“电话政变”（1990年12月24日）止。',
      short=('the first government under the constitution of 1987, ended by a coup', '1987年宪法下之首届政府，止于政变')),
    P(1990, 1991, 'The army\'s interim government', '军队之过渡政府',
      'From the telephone coup (24 December 1990): Graanoogst\'s five days, Kraag\'s government installed by the army (29 December 1990), Bouterse back as '
      'commander, the observed elections of 25 May 1991, until Venetiaan\'s inauguration (16 September 1991).',
      '自“电话政变”（1990年12月24日）起：格兰奥格斯特之五日，军队所立之克拉格政府（1990年12月29日），鲍特瑟复任司令，1991年5月25日受观察之选举，至韦内蒂安就职（1991年9月16日）止。',
      short=('the interim of the telephone coup (D6 a)', '“电话政变”之过渡（D6 a）')),
    P(1991, 2010, 'The New Front and Wijdenbosch', '新阵线与韦登博斯',
      'From Venetiaan\'s inauguration (1991): the peace accord with the Jungle Commando (1992), the constitutional amendment curbing the army, Wijdenbosch\'s NDP '
      'government (1996–2000) and the crisis of 1999, Venetiaan\'s second and third terms, until the NDP\'s return in the elections of May 2010.',
      '自韦内蒂安就职（1991年）起：与丛林突击队之和平协议（1992年），限制军队之修宪，韦登博斯之民族民主党政府（1996—2000年）与1999年危机，韦内蒂安之第二与第三任期，至民族民主党于2010年5月选举中复出止。'),
    P(2010, 2020, 'Bouterse\'s presidency', '鲍特瑟之总统任期',
      'From Bouterse\'s election by the Assembly (12 August 2010): the amnesty law of 2012, re-election (2015), the debt crisis and devaluation, his conviction '
      'for the December murders (November 2019), until the NDP lost the election of 25 May 2020.',
      '自鲍特瑟由议会选出（2010年8月12日）起：2012年大赦法，连任（2015年），债务危机与货币贬值，其因“十二月谋杀”被定罪（2019年11月），至民族民主党于2020年5月25日选举中落败止。',
      short=('the former dictator\'s two elected terms', '前独裁者之两个民选任期')),
    P(2020, '', 'Santokhi and Geerlings-Simons', '桑托希与赫尔林斯-西蒙斯',
      'From Santokhi\'s inauguration (16 July 2020): the IMF programme and debt restructuring, the offshore oil discoveries, Bouterse\'s flight and death '
      '(2024), the election of 25 May 2025, Geerlings-Simons\'s NDP government from 16 July 2025; Santokhi died on 30 March 2026; in office in November 2026.',
      '自桑托希就职（2020年7月16日）起：国际货币基金组织计划与债务重组，海上石油发现，鲍特瑟出逃与去世（2024年），2025年5月25日选举，2025年7月16日起赫尔林斯-西蒙斯之民族民主党政府；桑托希于2026年3月30日去世；'
      '2026年11月仍在任。', short=('the two governments since 2020', '2020年以来之两届政府'))],
    source=SRC[SUR], reason='S347: seven phases by government type and governing party')

# ------------------------------------------------------------------ 3. the Riograndense Republic (C044; D9 a)
RGSRC = X2(W, RGW, WSB, BRW)
RGR = d.add_polity(fields=dict(region_id=REG, evidence_tier='A', name_en='Riograndense Republic', name_zh='南里奥格兰德共和国', founder_en='Bento Gonçalves',
                               founder_zh='本托·贡萨尔维斯', present_day_codes='BRA', enwiki='Riograndense Republic', wikidata='Q162192'),
    spans=[dict(start=1836, end=1845, start_precision=XA, end_precision=XA, certainty=CT, source=RGSRC,
        note_en=TAG[0] + 'The republic proclaimed by the Ragamuffin (Farroupilha) rebels of the province of São Pedro do Rio Grande do Sul (S345 C044; D9 a): '
        'after the victory at Seival, Antônio de Sousa Neto read the proclamation on 11 September 1836, and the assembly of Piratini chose Bento Gonçalves as '
        'president with ministers and four vice-presidents (6 November 1836). It had its own army and navy, capitals at Piratini, Caçapava, São Gabriel and '
        'Alegrete, a constituent assembly and a constitution (Alegrete, 8 February 1843), an apostolic vicar, and was recognised de facto by Uruguay, France and '
        'Britain; it held the campanha while the Empire held Porto Alegre, Rio Grande and the lagoon (enwiki; WorldStatesmen "in dissidence in most of the '
        'province"): a proclaimed state holding a defined territory behind a front for nine years (I3, v1.57 note). The stored start is the proclamation '
        '(1836); no earlier start is claimed (the rising of 20 September 1835 claimed only to change the provincial government). Ends with the Ponche Verde '
        'Treaty (1 March 1845; WorldStatesmen 28 February), the amnesty and the reincorporation of the province (I2); the state did not live on, so no later '
        'end is recorded. Evidence tier A (I4 v1.24).',
        note_zh=TAG[1] + '南里奥格兰德州圣佩德罗省破衫汉（法鲁皮利亚）起事者所宣布之共和国（S345 C044；D9 a）：塞瓦尔大捷后，安东尼奥·德索萨·内托于1836年9月11日宣读宣言，皮拉蒂尼议会推举本托·贡萨尔维斯'
        '为总统，设部长与四位副总统（1836年11月6日）。其自有陆军与海军，先后以皮拉蒂尼、卡萨帕瓦、圣加布里埃尔与阿雷格里蒂为都，设制宪议会并订宪法（阿雷格里蒂，1843年2月8日），设宗座代牧，获乌拉圭、法国与'
        '英国事实承认；其据有坎帕尼亚，帝国则据阿雷格里港、里奥格兰德与潟湖（英文维基；WorldStatesmen“在该省大部分地区分立”）：为宣布成立、隔前线据有明确领土九年之国家（I3，v1.57注解）。所存起始即宣布'
        '（1836年）；不另立更早之起始（1835年9月20日之起事仅求更换省政府）。止于蓬切维尔德条约（1845年3月1日；WorldStatesmen作2月28日）、大赦与该省重归帝国（I2）；国家未延续，故不另记其后之终止。'
        '证据等级A（I4 v1.24）。')],
    phases=[P(1836, 1845, 'The Ragamuffin republic', '破衫汉共和国',
              'From the proclamation (1836): Bento Gonçalves\'s capture at Fanfa and escape (1837), the Riograndense navy and the Juliana Republic (1839), the '
              'loss of Laguna and the retreat to the interior (1840), the constituent assembly and the constitution of 1843, Caxias\'s campaigns, until the '
              'Ponche Verde Treaty (1845).',
              '自宣布（1836年）起：本托·贡萨尔维斯于范法被俘与脱逃（1837年），南里奥格兰德海军与朱利安娜共和国（1839年），失去拉古纳并退守内地（1840年），制宪议会与1843年宪法，卡希亚斯之征讨，至蓬切维尔德条约（1845年）止。',
              short=('the whole polity, nine years', '政体之全部，九年'))],
    ratings={}, source=RGSRC, reason_en='S347 D9 a: added (S345 C044)')
SRC[RGR] = RGSRC
ALL = OLD + [RGR]

# ------------------------------------------------------------------ 4. RULERS (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=XA, ep=XA, role=None, acting=F, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=acting, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=XA, ep=XA, role='head_of_state', acting=F, **f):
    global N_ADD
    if '（' in zh:   # a title in brackets goes to alt_name_zh (schema v1.3: no brackets in names)
        zh, t_ = zh.rstrip('）').split('（', 1)
        f.setdefault('alt_name_zh', t_)
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
EMPT, REG_T, PCM, PRES, PM, Q, GG = ('title.emperor', 'title.regent_shezheng', 'title.president_of_the_council_of_ministers', 'title.president',
                                     'title.prime_minister', 'title.queen', 'title.governor_general')
HG, GGR, MON, RGT, EFF = 'head_of_government', 'governor_general', 'monarch', 'regent', 'effective_ruler'

# --- the Empire: emperors, regents (WorldStatesmen and enwiki) and the presidents of the Council (D1 a)
chk(EMP, 'R017320', 1822, 1831, CT, 'Acclaimed emperor 12 October 1822 (crowned 1 December 1822) – abdicated for his son 7 April 1831; briefly also Pedro IV of Portugal (1826)',
    '1822年10月12日被拥立为皇帝（1822年12月1日加冕）—1831年4月7日为其子退位；1826年曾短暂兼为葡萄牙国王佩德罗四世', EMPT, alt_name_en='Pedro de Alcântara', alt_name_zh='佩德罗·德阿尔坎塔拉')
chk(EMP, 'R017321', 1831, 1889, CT, 'Emperor from his father\'s abdication (7 April 1831), aged five; the regents governed until he was declared of age (23 July 1840); deposed '
    '15 November 1889, died in Paris 1891', '自其父退位（1831年4月7日）起为皇帝，时年五岁；摄政治国至其被宣布成年（1840年7月23日）；1889年11月15日被废，1891年卒于巴黎', EMPT,
    alt_name_en='Pedro de Alcântara', alt_name_zh='佩德罗·德阿尔坎塔拉')
for en, zh, s, e, cert, nen, nzh, ext in [
        ('Francisco de Lima e Silva', '弗朗西斯科·德利马—席尔瓦', 1831, 1835, CT, 'Military; member of the provisional triune regency (7 April 1831) and president of the permanent triune regency '
         '(17/18 June 1831 – 12 October 1835), elected by the General Assembly', '军人；临时三人摄政成员（1831年4月7日）与常设三人摄政主席（1831年6月17/18日—1835年10月12日），由大议会选出', {}),
        ('José Joaquim Carneiro de Campos, Marquis of Caravelas', '若泽·若阿金·卡内罗·德坎波斯（卡拉韦拉斯侯爵）', 1831, 1831, CT, 'Member of the provisional triune regency, 7 April – 17 June 1831',
         '临时三人摄政成员，1831年4月7日—6月17日', {}),
        ('Nicolau Pereira de Campos Vergueiro', '尼古拉·佩雷拉·德坎波斯·韦尔盖罗', 1831, 1831, CT, 'Moderate Liberal; member of the provisional triune regency, 7 April – 17 June 1831 (its president, '
         'WorldStatesmen)', '温和自由派；临时三人摄政成员，1831年4月7日—6月17日（WorldStatesmen称其为主席）', {}),
        ('José da Costa Carvalho', '若泽·达科斯塔·卡瓦略', 1831, 1835, CT, 'Moderate Liberal; member of the permanent triune regency 1831–1835 (later Marquis of Monte Alegre and president '
         'of the Council 1849–1852)', '温和自由派；常设三人摄政成员，1831—1835年（后为蒙蒂阿雷格里侯爵，1849—1852年任部长会议主席）', {}),
        ('João Bráulio Muniz', '若昂·布拉乌利奥·穆尼斯', 1831, 1835, CT, 'Moderate Liberal; member of the permanent triune regency from 17/18 June 1831 to his death (20 September 1835)',
         '温和自由派；常设三人摄政成员，自1831年6月17/18日至其去世（1835年9月20日）', {}),
        ('Diogo Antônio Feijó', '迪奥戈·安东尼奥·费若', 1835, 1837, CT, 'Liberal priest; sole regent elected under the Additional Act, 12 October 1835 – resigned 18/19 September 1837',
         '自由派神父；依补充法案选出之单一摄政，1835年10月12日—1837年9月18/19日辞职', {}),
        ('Pedro de Araújo Lima', '佩德罗·德阿劳若·利马', 1837, 1840, CT, 'Conservative; regent 19 September 1837 (interim to 7 October 1838, then elected) – 23 July 1840 (later Marquis of '
         'Olinda, four times president of the Council)', '保守派；摄政，1837年9月19日（至1838年10月7日为暂代，其后当选）—1840年7月23日（后为奥林达侯爵，四度任部长会议主席）', {}),
        ('Isabel, Princess Imperial of Brazil', '巴西皇储伊莎贝尔公主', 1871, 1872, CT, 'Regent while Pedro II was abroad, 25 May 1871 – 30 March 1872 (first time; signed the Law of Free '
         'Birth)', '佩德罗二世出国期间摄政，1871年5月25日—1872年3月30日（第一次；签署《自由腹法》）', {}),
        ('Isabel, Princess Imperial of Brazil', '巴西皇储伊莎贝尔公主', 1876, 1877, CT, 'Regent while Pedro II was abroad, 26 March 1876 – 26 September 1877 (second time)',
         '佩德罗二世出国期间摄政，1876年3月26日—1877年9月26日（第二次）', {}),
        ('Isabel, Princess Imperial of Brazil', '巴西皇储伊莎贝尔公主', 1887, 1888, CT, 'Regent while Pedro II was abroad, 30 June 1887 – 22 August 1888 (third time; signed the Golden Law, 13 '
         'May 1888)', '佩德罗二世出国期间摄政，1887年6月30日—1888年8月22日（第三次；签署《黄金法》，1888年5月13日）', {})]:
    add(EMP, en, zh, s, e, cert, nen, nzh, REG_T, role=RGT, **ext)
for no, (en, zh, s, e, party, nen_x) in enumerate([
        ('Manuel Alves Branco', '曼努埃尔·阿尔维斯·布兰科', 1847, 1848, 'Liberal', '20 July 1847 – 8 March 1848; WorldStatesmen begins with Paula Sousa (20 July – 28 August 1847), Alves Branco and Vergueiro'),
        ('José Carlos Pereira de Almeida Torres, Viscount of Macaé', '若泽·卡洛斯·佩雷拉·德阿尔梅达·托雷斯（马卡埃子爵）', 1848, 1848, 'Liberal', '8 March – 31 May 1848'),
        ('Francisco de Paula Sousa e Melo', '弗朗西斯科·德保拉·索萨—梅洛', 1848, 1848, 'Liberal', '31 May – 28/29 September 1848 (WorldStatesmen: to 18 August, then Sousa Franco)'),
        ('Pedro de Araújo Lima, Viscount of Olinda', '佩德罗·德阿劳若·利马（奥林达子爵）', 1848, 1849, 'Conservative', '29 September 1848 – 8 October 1849 (first time)'),
        ('José da Costa Carvalho, Marquis of Monte Alegre', '若泽·达科斯塔·卡瓦略（蒙蒂阿雷格里侯爵）', 1849, 1852, 'Conservative', '8 October 1849 – 11 May 1852'),
        ('Joaquim José Rodrigues Torres, Viscount of Itaboraí', '若阿金·若泽·罗德里格斯·托雷斯（伊塔博拉伊子爵）', 1852, 1853, 'Conservative', '11 May 1852 – 6 September 1853 (first time)'),
        ('Honório Hermeto Carneiro Leão, Marquis of Paraná', '奥诺里奥·埃尔梅托·卡内罗·莱昂（巴拉那侯爵）', 1853, 1856, 'Conservative', '6 September 1853 – his death, 3 September 1856 (the Conciliation)'),
        ('Luís Alves de Lima e Silva, Marquis of Caxias', '路易斯·阿尔维斯·德利马—席尔瓦（卡希亚斯侯爵）', 1856, 1857, 'Conservative', '3 September 1856 – 4 May 1857 (first time)'),
        ('Pedro de Araújo Lima, Marquis of Olinda', '佩德罗·德阿劳若·利马（奥林达侯爵）', 1857, 1858, 'Conservative', '4 May 1857 – 12 December 1858 (second time)'),
        ('Antônio Paulino Limpo de Abreu, Viscount of Abaeté', '安东尼奥·保利诺·林波·德阿布雷乌（阿巴埃特子爵）', 1858, 1859, 'Conservative', '12 December 1858 – 10 August 1859'),
        ('Ângelo Moniz da Silva Ferraz', '安热洛·莫尼斯·达席尔瓦·费拉斯', 1859, 1861, 'Conservative', '10 August 1859 – 2 March 1861'),
        ('Luís Alves de Lima e Silva, Marquis of Caxias', '路易斯·阿尔维斯·德利马—席尔瓦（卡希亚斯侯爵）', 1861, 1862, 'Conservative', '2 March 1861 – 24 May 1862 (second time)'),
        ('Zacarias de Góis e Vasconcelos', '扎卡里亚斯·德戈伊斯—瓦斯孔塞洛斯', 1862, 1862, 'Progressive League', '24–30 May 1862 (six days, the shortest; first time)'),
        ('Pedro de Araújo Lima, Marquis of Olinda', '佩德罗·德阿劳若·利马（奥林达侯爵）', 1862, 1864, 'Progressive League', '30 May 1862 – 15 January 1864 (third time)'),
        ('Zacarias de Góis e Vasconcelos', '扎卡里亚斯·德戈伊斯—瓦斯孔塞洛斯', 1864, 1864, 'Progressive League', '15 January – 31 August 1864 (second time)'),
        ('Francisco José Furtado', '弗朗西斯科·若泽·富尔塔多', 1864, 1865, 'Liberal', '31 August 1864 – 12 May 1865'),
        ('Pedro de Araújo Lima, Marquis of Olinda', '佩德罗·德阿劳若·利马（奥林达侯爵）', 1865, 1866, 'Liberal', '12 May 1865 – 3 August 1866 (fourth time)'),
        ('Zacarias de Góis e Vasconcelos', '扎卡里亚斯·德戈伊斯—瓦斯孔塞洛斯', 1866, 1868, 'Liberal', '3 August 1866 – 16 July 1868 (third time)'),
        ('Joaquim José Rodrigues Torres, Viscount of Itaboraí', '若阿金·若泽·罗德里格斯·托雷斯（伊塔博拉伊子爵）', 1868, 1870, 'Conservative', '16 July 1868 – 29 September 1870 (second time)'),
        ('José Antônio Pimenta Bueno, Viscount of São Vicente', '若泽·安东尼奥·皮门塔·布埃诺（圣维森特子爵）', 1870, 1871, 'Conservative', '29 September 1870 – 7 March 1871'),
        ('José Paranhos, Viscount of Rio Branco', '若泽·帕拉尼奥斯（里约布朗库子爵）', 1871, 1875, 'Conservative', '7 March 1871 – 25 June 1875, the longest continuous ministry (the Law of Free Birth)'),
        ('Luís Alves de Lima e Silva, Duke of Caxias', '路易斯·阿尔维斯·德利马—席尔瓦（卡希亚斯公爵）', 1875, 1878, 'Conservative', '25 June 1875 – 5 January 1878 (third time)'),
        ('João Lins Vieira Cansanção de Sinimbu', '若昂·林斯·维埃拉·坎桑桑·德西宁布', 1878, 1880, 'Liberal', '5 January 1878 – 28 March 1880'),
        ('José Antônio Saraiva', '若泽·安东尼奥·萨拉伊瓦', 1880, 1882, 'Liberal', '28 March 1880 – 21 January 1882 (first time; the electoral law of 1881)'),
        ('Martinho Campos', '马蒂尼奥·坎波斯', 1882, 1882, 'Liberal', '21 January – 3 July 1882'),
        ('João Lustosa da Cunha Paranaguá, Viscount of Paranaguá', '若昂·卢斯托萨·达库尼亚·巴拉那瓜（巴拉那瓜子爵）', 1882, 1883, 'Liberal', '3 July 1882 – 24 May 1883'),
        ('Lafayette Rodrigues Pereira', '拉斐特·罗德里格斯·佩雷拉', 1883, 1884, 'Liberal', '24 May 1883 – 6 June 1884'),
        ('Manuel Pinto de Sousa Dantas', '曼努埃尔·平托·德索萨·丹塔斯', 1884, 1885, 'Liberal', '6 June 1884 – 6 May 1885'),
        ('José Antônio Saraiva', '若泽·安东尼奥·萨拉伊瓦', 1885, 1885, 'Liberal', '6 May – 20 August 1885 (second time)'),
        ('João Maurício Wanderley, Baron of Cotegipe', '若昂·毛里西奥·万德利（科特日皮男爵）', 1885, 1888, 'Conservative', '20 August 1885 – 10 March 1888'),
        ('João Alfredo Correia de Oliveira', '若昂·阿尔弗雷多·科雷亚·德奥利维拉', 1888, 1889, 'Conservative', '10 March 1888 – 7 June 1889 (the Golden Law)'),
        ('Afonso Celso de Assis Figueiredo, Viscount of Ouro Preto', '阿方索·塞尔索·德阿西斯·菲格雷多（欧鲁普雷图子爵）', 1889, 1889, 'Liberal', '7 June – 15 November 1889, removed by the coup')], 1):
    pzh = {'Liberal': '自由党', 'Conservative': '保守党', 'Progressive League': '进步联盟'}[party]
    add(EMP, en, zh, s, e, PB if s < 1849 else CT, f'{party}; president of the Council of Ministers no. {no}, {nen_x} (D1 a)',
        f'{pzh}；第{no}任部长会议主席，{nen_x}（D1 a）', PCM, role=HG)

# --- the republic: presidents (enwiki "List of presidents of Brazil" against WorldStatesmen), the 1969 junta (D5 a), the prime ministers of 1961–1963 (D4 a)
for rid, s, e, act, nen, nzh, ext in [
        ('R019324', 1889, 1891, F, 'Military; chief of the Provisional Government from the coup (15 November 1889), elected president by the Constituent Congress (25 February 1891), '
         'resigned 23 November 1891', '军人；自政变（1889年11月15日）起任临时政府首脑，由制宪议会选为总统（1891年2月25日），1891年11月23日辞职', dict(alt_name_en='Manuel Deodoro da Fonseca', alt_name_zh='曼努埃尔·德奥多罗·达丰塞卡')),
        ('R019325', 1891, 1894, F, 'Military; vice-president, president 23 November 1891 – 15 November 1894 without the new election the constitution required (WorldStatesmen: acting)',
         '军人；副总统，1891年11月23日—1894年11月15日任总统，未按宪法要求重新选举（WorldStatesmen作代理）', dict(alt_name_en='Floriano Vieira Peixoto', alt_name_zh='弗洛里亚诺·维埃拉·佩肖托')),
        ('R019326', 1894, 1898, F, 'PRF; 15 November 1894 – 15 November 1898, the first civilian president; Manuel Vitorino acted for him 10 November 1896 – 4 March 1897',
         '联邦共和党；1894年11月15日—1898年11月15日，首位文人总统；曼努埃尔·维托里诺于1896年11月10日—1897年3月4日代理', dict(alt_name_en='Prudente José de Morais Barros', alt_name_zh='普鲁登特·若泽·德莫赖斯·巴罗斯')),
        ('R019327', 1898, 1902, F, 'PRP; 15 November 1898 – 15 November 1902', '圣保罗共和党；1898年11月15日—1902年11月15日', dict(alt_name_en='Manuel Ferraz de Campos Sales', alt_name_zh='曼努埃尔·费拉斯·德坎波斯·萨莱斯')),
        ('R019328', 1902, 1906, F, 'PRP; 15 November 1902 – 15 November 1906; elected again in 1918, died before taking office (16 January 1919)',
         '圣保罗共和党；1902年11月15日—1906年11月15日；1918年再度当选，未就职即去世（1919年1月16日）', dict(alt_name_en='Francisco de Paula Rodrigues Alves', alt_name_zh='弗朗西斯科·德保拉·罗德里格斯·阿尔维斯')),
        ('R019329', 1906, 1909, F, 'PRM; 15 November 1906 – his death, 14 June 1909', '米纳斯共和党；1906年11月15日—其去世，1909年6月14日', dict(alt_name_en='Afonso Augusto Moreira Pena', alt_name_zh='阿方索·奥古斯托·莫雷拉·佩纳')),
        ('R019330', 1909, 1910, F, 'PRF; vice-president, president 14 June 1909 – 15 November 1910', '联邦共和党；副总统，1909年6月14日—1910年11月15日任总统', dict(alt_name_en='Nilo Procópio Peçanha', alt_name_zh='尼洛·普罗科皮奥·佩萨尼亚')),
        ('R019331', 1910, 1914, F, 'Military (PRC); 15 November 1910 – 15 November 1914', '军人（保守共和党）；1910年11月15日—1914年11月15日', dict(alt_name_en='Hermes Rodrigues da Fonseca', alt_name_zh='埃梅斯·罗德里格斯·达丰塞卡')),
        ('R019332', 1914, 1918, F, 'PRM; 15 November 1914 – 15 November 1918', '米纳斯共和党；1914年11月15日—1918年11月15日', dict(alt_name_en='Venceslau Brás Pereira Gomes', alt_name_zh='文塞斯劳·布拉斯·佩雷拉·戈梅斯')),
        ('R019333', 1918, 1919, F, 'PRM; vice-president, president 15 November 1918 – 28 July 1919 for the president-elect Rodrigues Alves, who died, until the new election (WorldStatesmen: acting)',
         '米纳斯共和党；副总统，1918年11月15日—1919年7月28日代当选总统罗德里格斯·阿尔维斯（后去世）任总统至重新选举（WorldStatesmen作代理）', dict(alt_name_en='Delfim Moreira da Costa Ribeiro', alt_name_zh='德尔芬·莫雷拉·达科斯塔·里贝罗')),
        ('R019334', 1919, 1922, F, 'PRM; 28 July 1919 – 15 November 1922', '米纳斯共和党；1919年7月28日—1922年11月15日', dict(alt_name_en='Epitácio Lindolfo da Silva Pessoa', alt_name_zh='埃皮塔西奥·林多尔福·达席尔瓦·佩索阿')),
        ('R019335', 1922, 1926, F, 'PRM; 15 November 1922 – 15 November 1926, under a state of siege for most of the term', '米纳斯共和党；1922年11月15日—1926年11月15日，任期大部处于戒严',
         dict(alt_name_en='Artur da Silva Bernardes', alt_name_zh='阿图尔·达席尔瓦·贝尔纳德斯')),
        ('R019336', 1926, 1930, F, 'PRP; 15 November 1926 – deposed 24 October 1930; the junta of Tasso Fragoso (24 October – 3 November 1930, 10 days) not entered',
         '圣保罗共和党；1926年11月15日—1930年10月24日被推翻；塔索·弗拉戈索之军政府（1930年10月24日—11月3日，10日）不录', dict(alt_name_en='Washington Luís Pereira de Sousa', alt_name_zh='华盛顿·路易斯·佩雷拉·德索萨')),
        ('R019337', 1930, 1945, F, 'Head of the Provisional Government 3 November 1930 – 20 July 1934, president elected by the Constituent Assembly, dictator from the self-coup of 10 '
         'November 1937, deposed 29 October 1945', '1930年11月3日—1934年7月20日任临时政府首脑，由制宪议会选为总统，1937年11月10日自我政变后为独裁者，1945年10月29日被推翻',
         dict(alt_name_en='Getúlio Dornelles Vargas', alt_name_zh='热图利奥·多内莱斯·瓦加斯')),
        ('R019338', 1945, 1946, T, 'President of the Supreme Federal Court, acting president 29 October 1945 – 31 January 1946 (94 days)', '联邦最高法院院长，1945年10月29日—1946年1月31日代理总统（94日）', {}),
        ('R019339', 1946, 1951, F, 'Military (PSD); 31 January 1946 – 31 January 1951', '军人（社会民主党）；1946年1月31日—1951年1月31日', dict(alt_name_en='Eurico Gaspar Dutra', alt_name_zh='欧里科·加斯帕尔·杜特拉')),
        ('R019340', 1951, 1954, F, 'PTB; elected, 31 January 1951 – his suicide, 24 August 1954', '巴西工党；民选，1951年1月31日—其自杀，1954年8月24日', dict(alt_name_en='Getúlio Dornelles Vargas', alt_name_zh='热图利奥·多内莱斯·瓦加斯')),
        ('R019341', 1954, 1955, F, 'PSP; vice-president, president 24 August 1954 – 8 November 1955 (on sick leave; barred from returning after the coup of 11 November); Carlos Luz acted three '
         'days', '社会进步党；副总统，1954年8月24日—1955年11月8日任总统（病假；11月11日政变后被阻复职）；卡洛斯·卢斯代理三日', dict(alt_name_en='João Fernandes Campos Café Filho', alt_name_zh='若昂·费尔南德斯·坎波斯·咖啡菲略')),
        ('R019342', 1955, 1956, T, 'PSD; vice-president of the Senate, acting president after the "preventive coup", 11 November 1955 – 31 January 1956 (81 days)',
         '社会民主党；参议院副议长，“预防性政变”后代理总统，1955年11月11日—1956年1月31日（81日）', dict(alt_name_en='Nereu de Oliveira Ramos', alt_name_zh='内雷乌·德奥利维拉·拉莫斯')),
        ('R019343', 1956, 1961, F, 'PSD; 31 January 1956 – 31 January 1961', '社会民主党；1956年1月31日—1961年1月31日', dict(alt_name_en='Juscelino Kubitschek de Oliveira', alt_name_zh='儒塞利诺·库比契克·德奥利维拉')),
        ('R019344', 1961, 1961, F, 'PTN; 31 January – resigned 25 August 1961; Ranieri Mazzilli acted 13 days (not entered)', '全国劳工党；1961年1月31日—8月25日辞职；拉涅里·马齐利代理13日（不录）',
         dict(alt_name_en='Jânio da Silva Quadros', alt_name_zh='雅尼奥·达席尔瓦·夸德罗斯')),
        ('R019345', 1961, 1964, F, 'PTB; vice-president, president 7 September 1961 under the parliamentary system (D4 a), with full powers from 23 January 1963, deposed by the coup (2 '
         'April 1964); Mazzilli acted 2–15 April 1964 (13 days, not entered)', '巴西工党；副总统，1961年9月7日在议会制下任总统（D4 a），1963年1月23日起拥有完整权力，被政变推翻（1964年4月2日）；马齐利于1964年4月2—15日代理（13日，不录）',
         dict(alt_name_en='João Belchior Marques Goulart', alt_name_zh='若昂·贝尔基奥尔·马克斯·古拉特')),
        ('R019346', 1964, 1967, F, 'Military; elected by Congress, 15 April 1964 – 15 March 1967', '军人；由国会选出，1964年4月15日—1967年3月15日', dict(alt_name_en='Humberto de Alencar Castelo Branco', alt_name_zh='温贝托·德阿伦卡尔·卡斯特洛·布朗库')),
        ('R019347', 1967, 1969, F, 'Military (ARENA); 15 March 1967 – incapacitated by a stroke 31 August 1969 (formally to 14 October 1969); the junta governed (D5 a)',
         '军人（国家革新联盟）；1967年3月15日—1969年8月31日因中风失能（形式上至1969年10月14日）；由军政府治理（D5 a）', dict(alt_name_en='Artur da Costa e Silva', alt_name_zh='阿图尔·达科斯塔—席尔瓦')),
        ('R019348', 1969, 1974, F, 'Military (ARENA); chosen by the high command and Congress, 30 October 1969 – 15 March 1974', '军人（国家革新联盟）；由最高司令部与国会选定，1969年10月30日—1974年3月15日',
         dict(alt_name_en='Emílio Garrastazu Médici', alt_name_zh='埃米利奥·加拉斯塔苏·梅迪西')),
        ('R019349', 1974, 1979, F, 'Military (ARENA); 15 March 1974 – 15 March 1979', '军人（国家革新联盟）；1974年3月15日—1979年3月15日', dict(alt_name_en='Ernesto Beckmann Geisel', alt_name_zh='埃内斯托·贝克曼·盖泽尔')),
        ('R019350', 1979, 1985, F, 'Military (ARENA, PDS); 15 March 1979 – 15 March 1985; Aureliano Chaves acted twice during his illness (1981, 1983)',
         '军人（国家革新联盟、社会民主党）；1979年3月15日—1985年3月15日；其患病期间奥雷利亚诺·沙维斯两度代理（1981、1983年）', dict(alt_name_en='João Baptista de Oliveira Figueiredo', alt_name_zh='若昂·巴蒂斯塔·德奥利维拉·菲格雷多')),
        ('R019351', 1985, 1990, F, 'PMDB; vice-president-elect, acting for the dying Tancredo Neves 15 March – 21 April 1985, then president to 15 March 1990',
         '巴西民主运动党；当选副总统，1985年3月15日—4月21日代临终之坦克雷多·内维斯行使职权，其后任总统至1990年3月15日', dict(alt_name_en='José Sarney de Araújo Costa', alt_name_zh='若泽·萨尔内·德阿劳若·科斯塔')),
        ('R019352', 1990, 1992, F, 'PRN; 15 March 1990 – suspended by the impeachment 2 October 1992, resigned 29 December 1992', '国家重建党；1990年3月15日—1992年10月2日因弹劾停职，1992年12月29日辞职',
         dict(alt_name_en='Fernando Affonso Collor de Mello', alt_name_zh='费尔南多·阿方索·科洛尔·德梅洛')),
        ('R019353', 1992, 1995, F, 'Vice-president, acting from 2 October 1992, president 29 December 1992 – 1 January 1995', '副总统，1992年10月2日起代理，1992年12月29日—1995年1月1日任总统',
         dict(alt_name_en='Itamar Augusto Cautiero Franco', alt_name_zh='伊塔马尔·奥古斯托·考蒂埃罗·佛朗哥')),
        ('R019354', 1995, 2003, F, 'PSDB; 1 January 1995 – 1 January 2003 (re-elected 1998)', '巴西社会民主党；1995年1月1日—2003年1月1日（1998年连任）', dict(alt_name_en='Fernando Henrique Cardoso', alt_name_zh='费尔南多·恩里克·卡多佐')),
        ('R019355', 2003, 2011, F, 'PT; 1 January 2003 – 1 January 2011 (re-elected 2006)', '劳工党；2003年1月1日—2011年1月1日（2006年连任）', {}),
        ('R019356', 2011, 2016, F, 'PT; 1 January 2011 – suspended 12 May 2016, removed by the Senate 31 August 2016', '劳工党；2011年1月1日—2016年5月12日停职，2016年8月31日被参议院罢免',
         dict(alt_name_en='Dilma Vana Rousseff', alt_name_zh='迪尔玛·瓦娜·罗塞夫')),
        ('R019357', 2016, 2019, F, 'PMDB/MDB; vice-president, acting from 12 May 2016, president 31 August 2016 – 1 January 2019', '巴西民主运动党/巴西民主运动；副总统，2016年5月12日起代理，2016年8月31日—2019年1月1日任总统',
         dict(alt_name_en='Michel Miguel Elias Temer Lulia', alt_name_zh='米歇尔·米格尔·埃利亚斯·特梅尔·卢利亚')),
        ('R019358', 2019, 2023, F, 'PSL, then PL; 1 January 2019 – 1 January 2023', '社会自由党，后为自由党；2019年1月1日—2023年1月1日', dict(alt_name_en='Jair Messias Bolsonaro', alt_name_zh='雅伊尔·梅西亚斯·博索纳罗')),
        ('R019359', 2023, EP, F, 'PT; from 1 January 2023 (third term), re-elected in the run-off of 25 October 2026 for a fourth term from 1 January 2027; in office in November 2026 (news '
         'searches)', '劳工党；2023年1月1日起（第三任期），2026年10月25日决选中再度当选，第四任期自2027年1月1日起；2026年11月仍在任（新闻检索）', {})]:
    chk(REP, rid, s, e, CT, nen, nzh, PRES, acting=act, **ext)
for en, zh, s, e, nen, nzh in [
        ('Manuel Vitorino Pereira', '曼努埃尔·维托里诺·佩雷拉', 1896, 1897, 'PRF; vice-president, acting for the ill Prudente de Morais 10 November 1896 – 4 March 1897 (WorldStatesmen)',
         '联邦共和党；副总统，1896年11月10日—1897年3月4日代患病之普鲁登特·德莫赖斯行使职权（WorldStatesmen）'),
        ('Aureliano Chaves', '奥雷利亚诺·沙维斯', 1981, 1981, 'PDS; vice-president, acting for Figueiredo after his heart attack, 23 September – 12 November 1981 (WorldStatesmen)',
         '社会民主党；副总统，菲格雷多心脏病发后代理，1981年9月23日—11月12日（WorldStatesmen）'),
        ('Aureliano Chaves', '奥雷利亚诺·沙维斯', 1983, 1983, 'PDS; vice-president, acting for Figueiredo during his surgery, 14 July – 26 August 1983 (WorldStatesmen)',
         '社会民主党；副总统，菲格雷多手术期间代理，1983年7月14日—8月26日（WorldStatesmen）')]:
    add(REP, en, zh, s, e, CT, nen, nzh, PRES, acting=T)
for en, zh, nen, nzh in [
        ('Aurélio de Lira Tavares', '奥雷利奥·德利拉·塔瓦雷斯', 'Army minister', '陆军部长'),
        ('Augusto Rademaker', '奥古斯托·拉德马克', 'Navy minister', '海军部长'),
        ('Márcio de Sousa e Mello', '马尔西奥·德索萨—梅洛', 'Air minister', '空军部长')]:
    add(REP, en, zh, 1969, 1969, CT, f'{nen}; member of the junta of the three service ministers that governed for the incapacitated Costa e Silva and barred the vice-president '
        'Pedro Aleixo, 31 August – 30 October 1969 (60 days; D5 a)', f'{nzh}；三军部长组成之军政府成员，代失能之科斯塔—席尔瓦执政并阻止副总统佩德罗·阿莱绍就职，1969年8月31日—10月30日（60日；D5 a）',
        'title.member_of_the_military_junta', acting=T)
for en, zh, s, e, nen, nzh in [
        ('Tancredo Neves', '坦克雷多·内维斯', 1961, 1962, 'PSD; president of the Council of Ministers 8 September 1961 – 12 July 1962 (D4 a)', '社会民主党；部长会议主席，1961年9月8日—1962年7月12日（D4 a）'),
        ('Francisco de Paula Brochado da Rocha', '弗朗西斯科·德保拉·布罗沙多·达罗沙', 1962, 1962, 'PSD; president of the Council of Ministers 12 July – 18 September 1962 (68 days; Moura '
         'Andrade\'s nomination of 3–10 July 1962 not entered)', '社会民主党；部长会议主席，1962年7月12日—9月18日（68日；莫拉·安德拉德1962年7月3—10日之提名不录）'),
        ('Hermes Lima', '埃尔梅斯·利马', 1962, 1963, 'PTB (WorldStatesmen: PSB); president of the Council of Ministers 18 September 1962 – 23 January 1963, until the presidential system '
         'was restored', '巴西工党（WorldStatesmen作社会党）；部长会议主席，1962年9月18日—1963年1月23日，至恢复总统制')]:
    add(REP, en, zh, s, e, CT, nen, nzh, PCM, role=HG)

# --- Guyana, the realm (gov.mon.realm: the Queen, the governors-general, the prime minister)
chk(GUR, 'R021856', 1966, 1970, CT, 'Queen of Guyana 26 May 1966 – 23 February 1970', '圭亚那女王，1966年5月26日—1970年2月23日', Q, role=MON)
chk(GUR, 'R021854', 1966, 1966, CT, 'Governor-general 26 May – 16 December 1966, the last colonial governor; Kenneth Stoby acted for him 1 November – 15 December 1966',
    '总督，1966年5月26日—12月16日，即末任殖民地总督；肯尼思·斯托比于1966年11月1日—12月15日代理', GG, role=GGR, alt_name_en='Sir Richard Edmonds Luyt', alt_name_zh='理查德·埃德蒙兹·吕伊特爵士')
add(GUR, 'Kenneth Stoby', '肯尼思·斯托比', 1966, 1966, CT, 'Chancellor of the Judiciary, acting governor-general for Luyt 1 November – 15 December 1966 (WorldStatesmen)',
    '司法总监，1966年11月1日—12月15日代吕伊特任署理总督（WorldStatesmen）', GG, role=GGR, acting=T, alt_name_en='Sir Kenneth Sievewright Stoby', alt_name_zh='肯尼思·西夫赖特·斯托比爵士')
chk(GUR, 'R021855', 1966, 1969, CT, 'Governor-general 16 December 1966 – his death in London, 10 November 1969, the first Guyanese in the office', '总督，1966年12月16日—1969年11月10日卒于伦敦，首位出任此职之圭亚那人',
    GG, role=GGR, alt_name_en='Sir David James Gardiner Rose', alt_name_zh='戴维·詹姆斯·加德纳·罗斯爵士')
chk(GUR, 'R021858', 1969, 1970, CT, 'Chief justice, acting governor-general 10 November 1969 – 23 February 1970, then acting president of the republic (23 February – 17 March 1970, 22 days)',
    '首席大法官，1969年11月10日—1970年2月23日署理总督，其后署理共和国总统（1970年2月23日—3月17日，22日）', GG, role=GGR, acting=T, alt_name_en='Sir Edward Victor Luckhoo', alt_name_zh='爱德华·维克托·勒克胡爵士')
chk(GUR, 'R021857', 1966, 1970, CT, 'PNC; prime minister from 12 December 1964, at independence (26 May 1966) and to the republic (continued in P01229)',
    '人民全国大会党；1964年12月12日起任总理，独立（1966年5月26日）时在任，至共和（续见P01229）', PM, role=HG, alt_name_en='Linden Forbes Sampson Burnham', alt_name_zh='林登·福布斯·桑普森·伯纳姆')

# --- the Co-operative Republic of Guyana (parliamentary 1970–1980; presidential, president only, S309 D1)
for rid, s, e, nen, nzh, ext in [
        ('R022027', 1970, 1980, 'Non-party; ceremonial president elected by the National Assembly, 17 March 1970 – 6 October 1980 (Luckhoo acted 23 February – 17 March 1970, 22 days, not entered)',
         '无党派；由国民议会选出之礼仪性总统，1970年3月17日—1980年10月6日（勒克胡于1970年2月23日—3月17日代理22日，不录）', dict(alt_name_en='Raymond Arthur Chung', alt_name_zh='雷蒙德·阿瑟·钟')),
        ('R022029', 1980, 1985, 'PNC; executive president under the constitution of 1980, 6 October 1980 – his death, 6 August 1985', '人民全国大会党；依1980年宪法之行政总统，1980年10月6日—其去世，1985年8月6日',
         dict(alt_name_en='Linden Forbes Sampson Burnham', alt_name_zh='林登·福布斯·桑普森·伯纳姆')),
        ('R022030', 1985, 1992, 'PNC; first vice-president and prime minister, president 6 August 1985 – 9 October 1992', '人民全国大会党；第一副总统兼总理，1985年8月6日—1992年10月9日任总统',
         dict(alt_name_en='Hugh Desmond Hoyte', alt_name_zh='休·德斯蒙德·霍伊特')),
        ('R022031', 1992, 1997, 'PPP/C; 9 October 1992 – his death, 6 March 1997', '人民进步党/公民；1992年10月9日—其去世，1997年3月6日', dict(alt_name_en='Cheddi Berret Jagan', alt_name_zh='切迪·贝雷特·贾根')),
        ('R022032', 1997, 1997, 'PPP/C; prime minister, president 6 March – 19 December 1997', '人民进步党/公民；总理，1997年3月6日—12月19日任总统', dict(alt_name_en='Samuel Archibald Anthony Hinds', alt_name_zh='塞缪尔·阿奇博尔德·安东尼·欣兹')),
        ('R022033', 1997, 1999, 'PPP/C; elected, 19 December 1997 – resigned 11 August 1999', '人民进步党/公民；民选，1997年12月19日—1999年8月11日辞职', dict(alt_name_en='Janet Rosalie Jagan', alt_name_zh='珍妮特·罗莎莉·贾根')),
        ('R022034', 1999, 2011, 'PPP/C; 11 August 1999 – 3 December 2011 (elected 2001, 2006)', '人民进步党/公民；1999年8月11日—2011年12月3日（2001、2006年当选）', {}),
        ('R022035', 2011, 2015, 'PPP/C; 3 December 2011 – 16 May 2015', '人民进步党/公民；2011年12月3日—2015年5月16日', {}),
        ('R022036', 2015, 2020, 'PNCR (APNU–AFC); 16 May 2015 – 2 August 2020', '人民全国大会党—改革（团结与变革联盟）；2015年5月16日—2020年8月2日', dict(alt_name_en='David Arthur Granger', alt_name_zh='戴维·阿瑟·格兰杰')),
        ('R022037', 2020, EP, 'PPP/C; from 2 August 2020, re-elected 1 September 2025; in office in November 2026', '人民进步党/公民；2020年8月2日起，2025年9月1日连任；2026年11月仍在任',
         dict(alt_name_en='Mohamed Irfaan Ali', alt_name_zh='穆罕默德·伊尔凡·阿里'))]:
    chk(GUY, rid, s, e, CT, nen, nzh, PRES, **ext)
chk(GUY, 'R022028', 1970, 1980, CT, 'PNC; prime minister and head of government under the ceremonial presidency, 23 February 1970 – 6 October 1980 (continued from P01208); the prime '
    'ministers appointed by the executive presidents from 1980 are not entered (S309 D1)', '人民全国大会党；礼仪性总统下之总理与政府首脑，1970年2月23日—1980年10月6日（续自P01208）；1980年起由行政总统任命之总理不录（S309 D1）',
    PM, role=HG, alt_name_en='Linden Forbes Sampson Burnham', alt_name_zh='林登·福布斯·桑普森·伯纳姆')

# --- Suriname (parliamentary 1975–1980; military 1980–1988 and 1990–1991; presidential from 1988, president only)
for rid, s, e, act, nen, nzh, ext, title, role in [
        ('R022344', 1975, 1980, F, 'NPS; ceremonial president 25 November 1975 – 13 August 1980, kept by the military council after the coup and then removed', '苏里南民族党；礼仪性总统，1975年11月25日—1980年8月13日，政变后为军事委员会留任，其后被免',
         dict(alt_name_en='Johan Henri Eliza Ferrier', alt_name_zh='约翰·亨利·埃利扎·费里埃'), PRES, None),
        ('R022345', 1975, 1980, F, 'NPS; prime minister from 24 December 1973, at independence and to the coup of 25 February 1980', '苏里南民族党；1973年12月24日起任总理，独立时在任，至1980年2月25日政变',
         dict(alt_name_en='Henck Alphonsus Eugène Arron', alt_name_zh='亨克·阿方苏斯·欧仁·阿伦'), PM, HG),
        ('R022346', 1980, 1982, F, 'PNR; president 13/15 August 1980 – 4 February 1982, appointed by the military council', '民族主义共和党；总统，1980年8月13/15日—1982年2月4日，由军事委员会任命', {}, PRES, None),
        ('R022347', 1980, 1982, F, 'PNR; prime minister appointed by the military council, 15 March 1980 – 4 February 1982', '民族主义共和党；由军事委员会任命之总理，1980年3月15日—1982年2月4日', {}, PM, HG),
        ('R022348', 1982, 1982, F, 'Non-party; prime minister 31 March – 9 December 1982, resigned after the December murders', '无党派；总理，1982年3月31日—12月9日，“十二月谋杀”后辞职',
         dict(alt_name_en='Henry Roëll Neijhorst', alt_name_zh='亨利·罗尔·奈霍斯特'), PM, HG),
        ('R022349', 1982, 1988, T, 'Non-party; acting president installed by the army, 8 February 1982 – 25 January 1988 (WorldStatesmen: acting; Bouterse held the office 4–7 February 1982)',
         '无党派；军队所立之代理总统，1982年2月8日—1988年1月25日（WorldStatesmen作代理；鲍特瑟于1982年2月4—7日暂掌此职）', dict(alt_name_en='Lachmipersad Frederik Ramdat Misier', alt_name_zh='拉赫米佩萨德·弗雷德里克·拉姆达特·米西尔'), PRES, None),
        ('R022350', 1983, 1984, F, 'PALU; prime minister 26 February 1983 – 8 January 1984', '进步工农联盟；总理，1983年2月26日—1984年1月8日', dict(alt_name_en='Liakat Ali Errol Alibux', alt_name_zh='利亚卡特·阿里·埃罗尔·阿利布克斯'), PM, HG),
        ('R022351', 1984, 1986, F, 'Non-party; prime minister 3 February 1984 – 17 July 1986', '无党派；总理，1984年2月3日—1986年7月17日', dict(alt_name_en='Willem Alfred Udenhout', alt_name_zh='威廉·阿尔弗雷德·乌登豪特'), PM, HG),
        ('R022352', 1986, 1987, F, 'VHP; prime minister 17 July 1986 – 7 April 1987', '进步改革党；总理，1986年7月17日—1987年4月7日', {}, PM, HG),
        ('R022353', 1987, 1988, F, 'NDP; prime minister 7 April 1987 – 26 January 1988, the last before the office became the vice-presidency', '民族民主党；总理，1987年4月7日—1988年1月26日，该职改为副总统前之末任',
         dict(alt_name_en='Jules Albert Wijdenbosch', alt_name_zh='朱尔斯·阿尔贝特·韦登博斯'), PM, HG),
        ('R022354', 1988, 1990, F, 'VHP (FDO); elected by the National Assembly, 25 January 1988 – removed by the telephone coup, 24 December 1990; the vice-presidents chairing the Council of '
         'Ministers are not entered (S309 D1)', '进步改革党（民主与发展阵线）；由国民议会选出，1988年1月25日—1990年12月24日为“电话政变”所罢；主持部长会议之副总统不录（S309 D1）', {}, PRES, None),
        ('R022355', 1990, 1991, F, 'NPS; installed after the coup and elected by the Assembly, 29 December 1990 – 16 September 1991 (Ivan Graanoogst acted 24–29 December 1990, not entered)',
         '苏里南民族党；政变后被立并由议会选出，1990年12月29日—1991年9月16日（伊万·格兰奥格斯特于1990年12月24—29日代理，不录）', dict(alt_name_en='Johannes Samuel Petrus Kraag', alt_name_zh='约翰内斯·塞缪尔·彼得鲁斯·克拉格'), PRES, None),
        ('R022356', 1991, 1996, F, 'NPS (New Front); 16 September 1991 – 15 September 1996', '苏里南民族党（新阵线）；1991年9月16日—1996年9月15日', dict(alt_name_en='Runaldo Ronald Venetiaan', alt_name_zh='鲁纳尔多·罗纳德·韦内蒂安'), PRES, None),
        ('R022357', 1996, 2000, F, 'NDP; 15 September 1996 – 12 August 2000', '民族民主党；1996年9月15日—2000年8月12日', dict(alt_name_en='Jules Albert Wijdenbosch', alt_name_zh='朱尔斯·阿尔贝特·韦登博斯'), PRES, None),
        ('R022358', 2000, 2010, F, 'NPS (New Front); 12 August 2000 – 12 August 2010', '苏里南民族党（新阵线）；2000年8月12日—2010年8月12日', dict(alt_name_en='Runaldo Ronald Venetiaan', alt_name_zh='鲁纳尔多·罗纳德·韦内蒂安'), PRES, None),
        ('R022359', 2010, 2020, F, 'NDP; elected by the Assembly, 12 August 2010 – 16 July 2020; died 24 December 2024', '民族民主党；由议会选出，2010年8月12日—2020年7月16日；2024年12月24日去世',
         dict(alt_name_en='Désiré Delano Bouterse', alt_name_zh='德西雷·德拉诺·鲍特瑟'), PRES, None),
        ('R022360', 2020, 2025, F, 'VHP; 16 July 2020 – 16 July 2025; died 30 March 2026 (news searches)', '进步改革党；2020年7月16日—2025年7月16日；2026年3月30日去世（新闻检索）',
         dict(alt_name_en='Chandrikapersad Santokhi', alt_name_zh='钱德里卡佩萨德·桑托希'), PRES, None),
        ('R022361', 2025, EP, F, 'NDP; elected by acclamation 6 July 2025, from 16 July 2025; in office in November 2026', '民族民主党；2025年7月6日以鼓掌方式当选，2025年7月16日起；2026年11月仍在任', {}, PRES, None)]:
    chk(SUR, rid, s, e, CT, nen, nzh, title, acting=act, role=role, **ext)
add(SUR, 'Dési Bouterse', '德西·鲍特瑟', 1980, 1988, PB, 'Commander of the army and chairman of the National Military Council, the de facto leader from the coup of 25 February 1980 to 25 January 1988 '
    '(WorldStatesmen; enwiki: Sital chaired the council at first, Bouterse "soon emerged as the strongman"; D7 a); army commander again 1990–1992 (not entered)',
    '陆军司令兼国家军事委员会主席，自1980年2月25日政变至1988年1月25日为实际领导人（WorldStatesmen；英文维基：西塔尔初任委员会主席，鲍特瑟“很快成为强人”；D7 a）；1990—1992年再任陆军司令（不录）',
    'title.chairman_of_the_military_council', role=EFF, alt_name_en='Désiré Delano Bouterse', alt_name_zh='德西雷·德拉诺·鲍特瑟')

# --- the Riograndense Republic (D9 a)
add(RGR, 'José Gomes de Vasconcelos Jardim', '若泽·戈梅斯·德瓦斯孔塞洛斯·雅尔丁', 1836, 1837, CT, 'Vice-president, acting president 6 November 1836 – 16 December 1837 while Bento Gonçalves was '
    'a prisoner of the Empire (captured at Fanfa, October 1836; escaped 1837) (WorldStatesmen; D9 a)', '副总统，1836年11月6日—1837年12月16日本托·贡萨尔维斯为帝国所俘期间代理总统（1836年10月于范法被俘，1837年脱逃）（WorldStatesmen；D9 a）',
    PRES, acting=T)
add(RGR, 'Bento Gonçalves da Silva', '本托·贡萨尔维斯·达席尔瓦', 1837, 1843, CT, 'President elected by the assembly of Piratini (6 November 1836), in office from his return (16 December 1837) '
    'to his resignation (4 August 1843); commander of the republican army', '由皮拉蒂尼议会选为总统（1836年11月6日），自其归来（1837年12月16日）至辞职（1843年8月4日）在任；共和军统帅', PRES)
add(RGR, 'José Gomes de Vasconcelos Jardim', '若泽·戈梅斯·德瓦斯孔塞洛斯·雅尔丁', 1843, 1845, CT, 'President 4 August 1843 – the Ponche Verde Treaty (28 February / 1 March 1845) (second time)',
    '总统，1843年8月4日—蓬切维尔德条约（1845年2月28日/3月1日）（第二次）', PRES)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, sp=YR, ep=YR):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {EMP: (1822, 1889, XA, XA), REP: (1889, '', XA, ''), GUR: (1966, 1970, XA, XA), GUY: (1970, '', XA, ''), SUR: (1975, '', XA, ''), RGR: (1836, 1845, XA, XA)}
def AS(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None):
    s0, e0, sp0, ep0 = SPANS[pid_]
    s1 = s0 if s is None else s
    e1 = e0 if e is None else e
    A(pid_, attr, val, role, s1, e1, nen, nzh, cert=cert, sp=sp0 if str(s1) == str(s0) else '', ep=ep0 if str(e1) == str(e0) else '')
def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        AS(pid_, 'government_type', g_, '', nen, nzh, cert, s=s_, e=e_)
# the Empire
AS(EMP, 'language', 'lang.portuguese', 'official', 'Portuguese, the language of the state', '葡萄牙语，国家之语言', CT)
AS(EMP, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the Empire under article 5 of the constitution of 1824, other cults tolerated in private',
   '天主教，依1824年宪法第5条为帝国之宗教，其他宗教准于私下奉行', CT)
AS(EMP, 'ethnic_group', 'eth.pardo', 'major', 'Pardos 38.3% in the census of 1872 (prevalence only, S70 D9)', '1872年人口普查帕尔多人38.3%（仅为占比，S70 D9）', CT)
AS(EMP, 'ethnic_group', 'eth.branco', 'major', 'Brancos 38.1% in the census of 1872', '1872年人口普查白人38.1%', CT)
AS(EMP, 'ethnic_group', 'eth.preto', 'minor', 'Pretos 19.7% in the census of 1872, about a third of them enslaved', '1872年人口普查黑人19.7%，其中约三分之一为奴隶', CT)
AS(EMP, 'capital', 'place.rio_de_janeiro', 'seat', 'Rio de Janeiro (the Neutral Municipality)', '里约热内卢（中立市）', CT)
GT(EMP, [(1822, 1889, 'gov.mon.constitutional', CT, 'The constitutional emperor with the Moderating Power under the charter of 1824, a General Assembly and from 1847 a president of the '
          'Council of Ministers (D1 a)', '依1824年宪章握有调节权之立宪皇帝，设大议会，1847年起设部长会议主席（D1 a）')])
# the republic
AS(REP, 'language', 'lang.portuguese', 'official', 'Portuguese, official (the constitution of 1988, article 13)', '葡萄牙语，官方语言（1988年宪法第13条）', CT)
AS(REP, 'religion', 'rel.catholicism', 'predominant', 'Catholics over four-fifths in the censuses to 1991; the state secular from 1890', '至1991年人口普查天主教徒逾五分之四；1890年起国家世俗化', PB, e=2000)
AS(REP, 'religion', 'rel.catholicism', 'majority', 'Catholics 64.6% (2010) and 56.8% (2022 census)', '天主教徒64.6%（2010年）与56.8%（2022年人口普查）', CT, s=2000)
AS(REP, 'religion', 'rel.protestantism', 'minor', 'Protestants, mostly evangelical, between a tenth and a fifth in the 2000s', '新教徒，多为福音派，21世纪最初十年介于十分之一与五分之一之间', PB, s=2000, e=2010)
AS(REP, 'religion', 'rel.protestantism', 'major', 'Protestants 22.2% (2010) and 26.9% (2022 census)', '新教徒22.2%（2010年）与26.9%（2022年人口普查）', CT, s=2010)
AS(REP, 'ethnic_group', 'eth.pardo', 'major', 'Pardos 32.4% (1890), 21.2% (1940), 38.5% (2000), 45.3% (2022 census; prevalence only)', '帕尔多人32.4%（1890年）、21.2%（1940年）、38.5%（2000年）、45.3%（2022年人口普查；仅为占比）', CT)
AS(REP, 'ethnic_group', 'eth.branco', 'major', 'Brancos 44.0% in the census of 1890', '1890年人口普查白人44.0%', CT, e=1940)
AS(REP, 'ethnic_group', 'eth.branco', 'majority', 'Brancos 63.5% (1940) to 53.7% (2000) in the censuses', '历次人口普查白人自63.5%（1940年）至53.7%（2000年）', CT, s=1940, e=2010)
AS(REP, 'ethnic_group', 'eth.branco', 'major', 'Brancos 47.7% (2010) and 43.5% (2022 census)', '白人47.7%（2010年）与43.5%（2022年人口普查）', CT, s=2010)
AS(REP, 'ethnic_group', 'eth.preto', 'minor', 'Pretos 14.6% in the censuses of 1890 and 1940', '1890与1940年人口普查黑人14.6%', CT, e=1950)
AS(REP, 'ethnic_group', 'eth.preto', 'small', 'Pretos 11.0% (1950) falling to 5.0% (1991), 7.6% (2010)', '黑人自11.0%（1950年）降至5.0%（1991年），7.6%（2010年）', PB, s=1950, e=2022)
AS(REP, 'ethnic_group', 'eth.preto', 'minor', 'Pretos 10.2% in the census of 2022', '2022年人口普查黑人10.2%', CT, s=2022)
A(REP, 'capital', 'place.rio_de_janeiro', 'seat', 1889, 1960, 'Rio de Janeiro, the Federal District to 21 April 1960', '里约热内卢，至1960年4月21日为联邦区', cert=CT, sp=XA, ep=XA)
A(REP, 'capital', 'place.brasilia', 'seat', 1960, '', 'Brasília, inaugurated 21 April 1960', '巴西利亚，1960年4月21日落成', cert=CT, sp=XA)
GT(REP, [(1889, 1891, 'gov.provisional', CT, 'Deodoro\'s Provisional Government, ruling by decree to the constitution of 24 February 1891 (D2 a)', '德奥多罗之临时政府，以法令统治至1891年2月24日宪法（D2 a）'),
         (1891, 1930, 'gov.rep.presidential', CT, 'The federal presidential republic of the constitution of 1891, with a restricted, oligarchic franchise', '1891年宪法之联邦总统共和国，选举权受限且由寡头操纵'),
         (1930, 1934, 'gov.provisional', CT, 'Vargas\'s Provisional Government, ruling by decree after the Revolution of 1930', '1930年革命后瓦加斯之临时政府，以法令统治'),
         (1934, 1937, 'gov.rep.presidential', CT, 'The constitution of 16 July 1934, with Vargas elected by the Constituent Assembly', '1934年7月16日宪法，瓦加斯由制宪议会选出'),
         (1937, 1945, 'gov.personalist', CT, 'The Estado Novo: Vargas ruled by decree under the charter of 1937, Congress closed and parties banned (D3 a)', '“新国家”：瓦加斯依1937年宪章以法令统治，国会关闭，政党取缔（D3 a）'),
         (1945, 1961, 'gov.rep.presidential', CT, 'The caretaker presidency of 1945–1946 and the constitution of 18 September 1946', '1945—1946年之看守总统与1946年9月18日宪法'),
         (1961, 1963, 'gov.rep.parliamentary', CT, 'The Additional Act of 1961: a Council of Ministers responsible to the Chamber, its president countersigning the president\'s acts (D4 a)',
          '1961年补充法案：对众议院负责之部长会议，其主席副署总统之法令（D4 a）'),
         (1963, 1964, 'gov.rep.presidential', CT, 'The presidential system restored by the plebiscite of 6 January 1963', '1963年1月6日公投恢复之总统制'),
         (1964, 1985, 'gov.military', CT, 'The armed forces chose the presidents, confirmed by Congress, and ruled by Institutional Acts, with ARENA and the MDB as the only parties 1965–1979',
          '军队选定总统，经国会确认，以诸制度法令统治，1965—1979年仅准国家革新联盟与巴西民主运动两党'),
         (1985, '', 'gov.rep.presidential', CT, 'The New Republic: civilian presidents, directly elected from 1989 under the constitution of 1988', '新共和国：文人总统，依1988年宪法自1989年起直选')])
# Guyana
for pid_ in (GUR, GUY):
    AS(pid_, 'language', 'lang.english', 'official', 'English, the official language', '英语，官方语言', CT)
    AS(pid_, 'language', 'lang.guyanese_creole', 'predominant', 'Guyanese Creole, the vernacular of nearly all Guyanese', '圭亚那克里奥尔语，几乎所有圭亚那人之日常语言', PB)
    AS(pid_, 'religion', 'rel.christianity', 'majority', 'Christians about three-fifths (61% in 2012: Pentecostals 22.8%, Catholics 7.1%, Anglicans 5.2%)', '基督徒约五分之三（2012年61%：五旬节派22.8%、天主教徒7.1%、圣公会5.2%）', PB)
    AS(pid_, 'religion', 'rel.hinduism', 'major', 'Hindus about a quarter', '印度教徒约四分之一', PB)
    AS(pid_, 'religion', 'rel.islam', 'small', 'Muslims about 7%', '穆斯林约7%', PB)
    AS(pid_, 'capital', 'place.georgetown', 'seat', 'Georgetown', '乔治敦', CT)
AS(GUR, 'ethnic_group', 'eth.indo_guyanese', 'major', 'Indians 47.8% in the census of 1960', '1960年人口普查印度裔47.8%', CT)
AS(GUR, 'ethnic_group', 'eth.afro_guyanese', 'major', 'Blacks 32.8% in the census of 1960; the PNC\'s base', '1960年人口普查黑人32.8%；人民全国大会党之基本盘', CT)
AS(GUY, 'ethnic_group', 'eth.indo_guyanese', 'majority', 'Indians 51.9% in the census of 1980', '1980年人口普查印度裔51.9%', CT, e=1991)
AS(GUY, 'ethnic_group', 'eth.indo_guyanese', 'major', 'Indians 48.6% (1991) to 39.8% (2012 census); the PPP/C\'s base', '印度裔48.6%（1991年）至39.8%（2012年人口普查）；人民进步党/公民之基本盘', CT, s=1991)
AS(GUY, 'ethnic_group', 'eth.afro_guyanese', 'major', 'Blacks 30.8% (1980) and 29.3% (2012 census); the PNC\'s base', '黑人30.8%（1980年）与29.3%（2012年人口普查）；人民全国大会党之基本盘', CT)
GT(GUR, [(1966, 1970, 'gov.mon.realm', CT, 'The Queen, a governor-general and a prime minister answerable to the National Assembly', '女王、总督与对国民议会负责之总理')])
GT(GUY, [(1970, 1980, 'gov.rep.parliamentary', CT, 'A ceremonial president elected by the Assembly and a prime minister answerable to it', '由议会选出之礼仪性总统与对议会负责之总理'),
         (1980, '', 'gov.rep.presidential', CT, 'The constitution of 1980: the executive president, head of state and government, the leader of the winning list; the prime minister his '
          'first vice-president (A.3 president only; S309 D1)', '1980年宪法：行政总统兼国家元首与政府首脑，为获胜名单之首；总理为其第一副总统（A.3仅录总统；S309 D1）')])
# Suriname
AS(SUR, 'language', 'lang.dutch', 'official', 'Dutch, the official language', '荷兰语，官方语言', CT)
AS(SUR, 'language', 'lang.sranan_tongo', 'majority', 'Sranan Tongo, the lingua franca spoken by most Surinamese', '苏里南汤加语，多数苏里南人使用之通用语', PB)
AS(SUR, 'language', 'lang.caribbean_hindustani', 'minor', 'Sarnami Hindustani, the language of the Indian Surinamese', '萨尔纳米印度斯坦语，印度裔苏里南人之语言', PB)
AS(SUR, 'ethnic_group', 'eth.indo_surinamese', 'major', 'Hindustanis 37.6% (1972) and 27.4% (2012 census)', '印度斯坦人37.6%（1972年）与27.4%（2012年人口普查）', CT)
AS(SUR, 'ethnic_group', 'eth.surinamese_creole', 'major', 'Creoles 31.4% in the census of 1972', '1972年人口普查克里奥尔人31.4%', CT, e=2004)
AS(SUR, 'ethnic_group', 'eth.surinamese_creole', 'minor', 'Creoles 17.7% (2004) and 15.7% (2012 census)', '克里奥尔人17.7%（2004年）与15.7%（2012年人口普查）', CT, s=2004)
AS(SUR, 'ethnic_group', 'eth.surinamese_maroons', 'small', 'Maroons 9.4% in the census of 1972', '1972年人口普查逃奴后裔9.4%', CT, e=2004)
AS(SUR, 'ethnic_group', 'eth.surinamese_maroons', 'minor', 'Maroons 14.7% in the census of 2004', '2004年人口普查逃奴后裔14.7%', CT, s=2004, e=2012)
AS(SUR, 'ethnic_group', 'eth.surinamese_maroons', 'major', 'Maroons 21.7% in the census of 2012', '2012年人口普查逃奴后裔21.7%', CT, s=2012)
AS(SUR, 'ethnic_group', 'eth.javanese', 'minor', 'Javanese 15.2% (1972) and 13.7% (2012 census)', '爪哇人15.2%（1972年）与13.7%（2012年人口普查）', CT)
AS(SUR, 'religion', 'rel.christianity', 'major', 'Christians 40.7% (2004) and 48.4% (2012 census; Catholics 21.6%, Protestants about 27%)', '基督徒40.7%（2004年）与48.4%（2012年人口普查；天主教徒21.6%，新教徒约27%）', CT)
AS(SUR, 'religion', 'rel.hinduism', 'major', 'Hindus 19.9% (2004) and 22.3% (2012 census)', '印度教徒19.9%（2004年）与22.3%（2012年人口普查）', CT)
AS(SUR, 'religion', 'rel.islam', 'minor', 'Muslims 13.5% (2004) and 13.9% (2012 census)', '穆斯林13.5%（2004年）与13.9%（2012年人口普查）', CT)
AS(SUR, 'capital', 'place.paramaribo', 'seat', 'Paramaribo', '帕拉马里博', CT)
GT(SUR, [(1975, 1980, 'gov.rep.parliamentary', CT, 'A ceremonial president and a prime minister answerable to the Staten', '礼仪性总统与对议会负责之总理'),
         (1980, 1988, 'gov.military', CT, 'The National Military Council and the army under Bouterse behind appointed presidents and prime ministers (D7 a)', '国家军事委员会与鲍特瑟之军队，其前设任命之总统与总理（D7 a）'),
         (1988, 1990, 'gov.rep.presidential', CT, 'The constitution of 1987: a president elected by the National Assembly, head of state and government, not removable by it; the '
          'vice-president chairs the Council of Ministers (A.3 president only; S309 D1)', '1987年宪法：由国民议会选出之总统兼国家元首与政府首脑，议会不得罢免；副总统主持部长会议（A.3仅录总统；S309 D1）'),
         (1990, 1991, 'gov.military', PB, 'The telephone coup: the army dismissed the government and dissolved the Assembly, installed Kraag and held elections (D6 a)', '“电话政变”：军队罢免政府、解散议会，立克拉格并举行选举（D6 a）'),
         (1991, '', 'gov.rep.presidential', CT, 'The constitution of 1987 restored: presidents elected by the National Assembly', '恢复1987年宪法：总统由国民议会选出')])
# the Riograndense Republic
AS(RGR, 'language', 'lang.portuguese', 'official', 'Portuguese', '葡萄牙语', CT)
AS(RGR, 'religion', 'rel.catholicism', 'official', 'Catholicism, with its own apostolic vicar from 22 June 1838 in schism from the bishop of Rio de Janeiro', '天主教，1838年6月22日起自设宗座代牧，与里约热内卢主教分立', CT)
A(RGR, 'capital', 'place.piratini', 'seat', 1836, 1839, 'Piratini, 1836–1839 (WorldStatesmen)', '皮拉蒂尼，1836—1839年（WorldStatesmen）', cert=CT, sp=XA)
A(RGR, 'capital', 'place.cacapava_do_sul', 'seat', 1839, 1841, 'Caçapava do Sul, 1839–1841', '卡萨帕瓦杜苏尔，1839—1841年', cert=CT)
A(RGR, 'capital', 'place.sao_gabriel_rs', 'seat', 1841, 1842, 'São Gabriel, 1841–1842', '圣加布里埃尔，1841—1842年', cert=PB)
A(RGR, 'capital', 'place.alegrete', 'seat', 1842, 1845, 'Alegrete, 1842–1845', '阿雷格里蒂，1842—1845年', cert=CT, ep=XA)
GT(RGR, [(1836, 1845, 'gov.rep.presidential', CT, 'A president with ministers and vice-presidents, a constituent assembly and the constitution of 1843', '设部长与副总统之总统，制宪议会与1843年宪法')])

# ------------------------------------------------------------------ 6. names and relations
for pid_, typ, en, zh, s, e, nen, nzh in [
        (EMP, 'official', 'Empire of Brazil', '巴西帝国', 1822, 1889, 'Império do Brasil', '葡萄牙语作Império do Brasil'),
        (GUR, 'official', 'Guyana', '圭亚那', 1966, 1970, 'The dominion\'s name (WorldStatesmen)', '自治领之名（WorldStatesmen）'),
        (GUY, 'official', 'Republic of Guyana', '圭亚那共和国', 1970, 1980, '"Co-operative Republic" in occasional official use (WorldStatesmen)', '“合作共和国”偶用于官方（WorldStatesmen）'),
        (GUY, 'official', 'Co-operative Republic of Guyana', '圭亚那合作共和国', 1980, '', 'The constitutional name from 6 October 1980', '1980年10月6日起之宪法国名'),
        (SUR, 'official', 'Republic of Suriname', '苏里南共和国', 1975, '', 'Republiek Suriname; spelled Surinam until 23 January 1978', '荷兰语作Republiek Suriname；1978年1月23日前拼作Surinam'),
        (RGR, 'official', 'Riograndense Republic', '南里奥格兰德共和国', 1836, 1845, 'República Rio-Grandense', '葡萄牙语作República Rio-Grandense'),
        (RGR, 'alternative', 'Piratini Republic', '皮拉蒂尼共和国', 1836, 1845, 'After its first capital', '因其首都而得名'),
        (RGR, 'historiographic', 'Farroupilha Republic', '法鲁皮利亚共和国', 1836, 1845, 'After the Farroupilha (Ragamuffin) revolution', '因法鲁皮利亚（破衫汉）革命而得名')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)
d.add_relation(RGR, EMP, 'split_from', start=1836, certainty=CT, source=RGSRC, note_en='Seceded from the province of Rio Grande do Sul', note_zh='自南里奥格兰德省分离')
d.add_relation(RGR, EMP, 'merged_into', start=1845, certainty=CT, source=RGSRC, note_en='Reincorporated by the Ponche Verde Treaty', note_zh='依蓬切维尔德条约重归帝国')
d.add_relation(GUR, UK, 'split_from', start=1966, certainty=CT, source=SRC[GUR], note_en='Independence of British Guiana', note_zh='英属圭亚那独立')
d.add_relation(SUR, NLD, 'split_from', start=1975, certainty=CT, source=SRC[SUR], note_en='Independence from the Kingdom of the Netherlands', note_zh='脱离荷兰王国独立')

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
def M(a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh):
    return (a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh)
BA = ('enwiki "Empire of Brazil": 8,337,218 km² in 1889, without Cisplatina', '英文维基“Empire of Brazil”：1889年8,337,218平方公里，不含西斯普拉丁')
BR = ('enwiki "Brazil": 8,515,767 km², with Acre from 1904; Cliopatria\'s Brazilian layers 8,530.6', '英文维基“Brazil”：8,515,767平方公里，1904年起含阿克里；Cliopatria巴西诸图层为8,530.6')
GA = ('enwiki "Guyana": 214,969 km²; Cliopatria\'s "Guyana" 212.4', '英文维基“Guyana”：214,969平方公里；Cliopatria“Guyana”为212.4')
SA = ('enwiki "Suriname": 163,820 km² (districts); Cliopatria\'s "Republic of Suriname" 147.0', '英文维基“Suriname”：163,820平方公里（各区合计）；Cliopatria“Republic of Suriname”为147.0')
CEN = lambda y, n, art: (f'census of {y}, {n} (enwiki "{art}")', f'{y}年人口普查，{n}（英文维基“{art}”）')
UN = lambda y, n, art: (f'UN estimate for {y}, {n} (enwiki "{art}")', f'联合国{y}年估计，{n}（英文维基“{art}”）')
GM = lambda y, n: (f'Gapminder/UN series via Statista for {y}, {n} million', f'Statista所载Gapminder/联合国序列{y}年数据，{n}百万')
MEAS = {
    EMP: [M(8506, 1825, 'gis', PB, 'Cliopatria\'s "Empire of Brazil" peak 8,506,136 km², with Cisplatina to 1828', 'Cliopatria“Empire of Brazil”峰值8,506,136平方公里，含至1828年之西斯普拉丁',
            4.0, 1823, 'published', PB, 'the government estimate of 1823 (enwiki); 4–5 million at independence (Bethell)', '1823年政府估计（英文维基）；独立时四至五百万（贝瑟尔）'),
          M(8337, 1835, 'published', CT, *BA, 5.74, 1835, 'estimate', PB, *GM(1835, '5.74')),
          M(8337, 1845, 'published', CT, *BA, 7.256, 1850, 'published', PB, 'the estimate for 1850 in enwiki "Demographics of Brazil"; "a little over seven and a half million" in the '
            'early 1850s (Bethell)', '英文维基“Demographics of Brazil”所载1850年估计；19世纪50年代初“略逾七百五十万”（贝瑟尔）'),
          M(8337, 1860, 'published', CT, *BA, 7.0007, 1854, 'published', PB, 'the government estimate of 1854, 7,000,700 (enwiki), below the series for the 1850s',
            '1854年政府估计，7,000,700（英文维基），低于19世纪50年代之序列'),
          M(8337, 1889, 'published', CT, *BA, 9.93, 1872, 'census', CT, *CEN(1872, '9,930,478', 'Empire of Brazil'))],
    REP: [M(8337, 1890, 'published', CT, *BA, 14.334, 1890, 'census', CT, *CEN(1890, '14,333,915', 'Demographics of Brazil')),
          M(8515.767, 1920, 'published', CT, *BR, 30.636, 1920, 'census', CT, *CEN(1920, '30,635,605', 'Demographics of Brazil')),
          M(8515.767, 1932, 'published', CT, *BR, 35.3, 1932, 'estimate', PB, *GM(1932, '35.3')),
          M(8515.767, 1935, 'published', CT, *BR, 37.5, 1935, 'estimate', PB, *GM(1935, '37.5')),
          M(8515.767, 1940, 'published', CT, *BR, 41.236, 1940, 'census', CT, *CEN(1940, '41,236,315', 'Demographics of Brazil')),
          M(8515.767, 1950, 'published', CT, *BR, 51.944, 1950, 'census', CT, *CEN(1950, '51,944,397', 'Demographics of Brazil')),
          M(8515.767, 1962, 'published', CT, *BR, 76.51, 1962, 'estimate', PB, *GM(1962, '76.51')),
          M(8515.767, 1963, 'published', CT, *BR, 78.77, 1963, 'estimate', PB, *GM(1963, '78.77')),
          M(8515.767, 1970, 'published', CT, *BR, 94.509, 1970, 'census', CT, *CEN(1970, '94,508,583', 'Demographics of Brazil')),
          M(8515.767, 1980, 'published', CT, *BR, 121.151, 1980, 'census', CT, *CEN(1980, '121,150,573', 'Demographics of Brazil')),
          M(8515.767, 1991, 'published', CT, *BR, 146.917, 1991, 'census', CT, *CEN(1991, '146,917,459', 'Demographics of Brazil')),
          M(8515.767, 2000, 'published', CT, *BR, 169.873, 2000, 'census', CT, *CEN(2000, '169,872,856', 'Demographics of Brazil')),
          M(8515.767, 2010, 'published', CT, *BR, 190.756, 2010, 'census', CT, *CEN(2010, '190,755,799', 'Demographics of Brazil')),
          M(8515.767, 2022, 'published', CT, *BR, 203.081, 2022, 'census', CT, *CEN(2022, '203,080,756', 'Demographics of Brazil'))],
    GUR: [M(214.969, 1968, 'published', CT, *GA, 0.702, 1970, 'census', CT, *CEN(1970, '701,718', 'Demographics of Guyana'))],
    GUY: [M(214.969, 1975, 'published', CT, *GA, 0.76, 1980, 'census', CT, *CEN(1980, '759,567', 'Demographics of Guyana')),
          M(214.969, 1983, 'published', CT, *GA, 0.752, 1985, 'published', PB, *UN(1985, '752,000', 'Demographics of Guyana')),
          M(214.969, 1990, 'published', CT, *GA, 0.724, 1991, 'census', CT, *CEN(1991, '723,673', 'Demographics of Guyana')),
          M(214.969, 2002, 'published', CT, *GA, 0.751, 2002, 'census', CT, *CEN(2002, '751,223', 'Demographics of Guyana')),
          M(214.969, 2018, 'published', CT, *GA, 0.75, 2020, 'published', PB, *UN(2020, '750,000', 'Demographics of Guyana')),
          M(214.969, 2022, 'published', CT, *GA, 0.879, 2022, 'census', CT, *CEN(2022, '878,674', 'Demographics of Guyana'))],
    SUR: [M(163.82, 1977, 'published', CT, *SA, 0.364, 1975, 'published', PB, *UN(1975, '364,000', 'Demographics of Suriname')),
          M(163.82, 1984, 'published', CT, *SA, 0.355, 1980, 'census', CT, *CEN(1980, '354,860', 'Demographics of Suriname')),
          M(163.82, 1989, 'published', CT, *SA, 0.407, 1990, 'published', PB, *UN(1990, '407,000', 'Demographics of Suriname')),
          M(163.82, 1991, 'published', CT, *SA, 0.407, 1990, 'published', PB, *UN(1990, '407,000', 'Demographics of Suriname')),
          M(163.82, 2004, 'published', CT, *SA, 0.492, 2004, 'census', CT, *CEN(2004, '492,464', 'Demographics of Suriname')),
          M(163.82, 2012, 'published', CT, *SA, 0.542, 2012, 'census', CT, *CEN(2012, '541,638', 'Demographics of Suriname')),
          M(163.82, 2022, 'published', CT, *SA, 0.633, 2022, 'published', PB, 'the estimate for 2022, 632,638 (enwiki "Demographics of Suriname")', '2022年估计，632,638（英文维基“Demographics of Suriname”）')],
    RGR: [M(288, 1840, 'gis', DP, 'Cliopatria\'s "Riograndense Republic" 1836–1845, peak 287,825 km² (the whole province; the Empire held Porto Alegre, Rio Grande and the lagoon)',
            'Cliopatria“Riograndense Republic”1836—1845年，峰值287,825平方公里（全省；帝国据阿雷格里港、里奥格兰德与潟湖）', 0.2, 1840, 'estimate', DP,
            'rough estimate: WorldStatesmen gives 260,000 for the whole province in 1851, of whom the republic held the interior', '粗略估计：WorldStatesmen载全省1851年二十六万人，共和国据其内地')]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), (a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh) in zip(rows_, MEAS[pid_]):
        assert s <= ay <= e, (sid, s, e, ay)
        assert s <= py <= e or (sid == rows_[0][0] and pid_ == EMP), (sid, s, e, py)
        asrc = X2(SRC[pid_], CLIO) if am == 'gis' else SRC[pid_]
        psrc = X2(SRC[pid_], BRX) if pm == 'estimate' and pid_ in (EMP, REP) else SRC[pid_]
        MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh)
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
    kw.setdefault('certainty', CT)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
    return EV_IDS[-1]
d.link_event('E05489', EMP, 'party', ST_, source=SRC[EMP])
d.link_event('E04589', SUR, 'party', ST_, source=SRC[SUR])
# the Empire
ev('Constitution of the Empire of Brazil', '巴西帝国宪法', 'evt.constitution', 1824, 1824, [(EMP, 'party', '')],
   'After dissolving the Constituent Assembly (12 November 1823), Pedro I granted the constitution of 25 March 1824, with the Moderating Power, a General Assembly and Catholicism as the state religion; it lasted to 1889.',
   '佩德罗一世解散制宪会议（1823年11月12日）后，于1824年3月25日钦定宪法，设调节权与大议会，以天主教为国教；行至1889年。', SRC[EMP])
ev('Cisplatine War', '西斯普拉丁战争', 'evt.war', 1825, 1828, [(EMP, 'party', '')],
   'The war with the United Provinces of the Río de la Plata over the Cisplatine Province (1825–1828) ended with the Treaty of Montevideo and the independence of Uruguay.',
   '与拉普拉塔联合省争夺西斯普拉丁省之战争（1825—1828年），以《蒙得维的亚条约》与乌拉圭独立告终。', SRC[EMP])
ev('Abdication of Pedro I', '佩德罗一世退位', 'evt.succession', 1831, 1831, [(EMP, 'party', PH_)],
   'Pedro I abdicated for his five-year-old son on 7 April 1831 and sailed for Europe; the General Assembly elected a provisional triune regency the same day.',
   '佩德罗一世于1831年4月7日为其五岁之子退位并航赴欧洲；大议会同日选出临时三人摄政。', SRC[EMP])
ev('Additional Act of 1834', '1834年补充法案', 'evt.constitution', 1834, 1834, [(EMP, 'party', '')],
   'The amendment of 12 August 1834 created provincial assemblies and a single elected regent, and abolished the Council of State.',
   '1834年8月12日之修正案设省议会与单一民选摄政，并废除国务会议。', SRC[EMP])
ev('Cabanagem', '卡巴纳任起义', 'evt.revolt', 1835, 1840, [(EMP, 'party', '')],
   'The cabanos of Grão-Pará took Belém (6–7 January 1835) and installed their own provincial presidents (Malcher, Vinagre, Angelim) until the fleet retook the city (May 1836); resistance in the interior lasted to 1840; some 30–40% of the population died (X1538).',
   '格朗帕拉之卡巴诺斯攻占贝伦（1835年1月6—7日），自立省长（马尔谢尔、维纳格雷、安热林），至舰队收复该城（1836年5月）；内地之抵抗延至1840年；约百分之三十至四十人口死亡（X1538）。', X2(SRC[EMP], RGW))
ev('Ragamuffin War', '破衫汉战争', 'evt.civil_war', 1835, 1845, [(EMP, 'party', ''), (RGR, 'party', '')],
   'The Farroupilha rising in Rio Grande do Sul began with the taking of Porto Alegre (20 September 1835) and became the war of the Riograndense Republic against the Empire, ended by the Ponche Verde Treaty (1 March 1845).',
   '南里奥格兰德之法鲁皮利亚起事始于攻占阿雷格里港（1835年9月20日），演变为南里奥格兰德共和国对帝国之战争，以蓬切维尔德条约（1845年3月1日）告终。', RGSRC)
ev('Proclamation of the Riograndense Republic', '南里奥格兰德共和国之宣告', 'evt.independence', 1836, 1836, [(RGR, 'party', ST_), (EMP, 'affected', '')],
   'After the victory at Seival, Antônio de Sousa Neto proclaimed the republic at Campo dos Menezes (11 September 1836); the assembly of Piratini elected Bento Gonçalves president (6 November 1836).',
   '塞瓦尔大捷后，安东尼奥·德索萨·内托于梅内塞斯营地宣布成立共和国（1836年9月11日）；皮拉蒂尼议会选本托·贡萨尔维斯为总统（1836年11月6日）。', RGSRC)
ev('Declaration of the majority of Pedro II', '宣布佩德罗二世成年', 'evt.succession', 1840, 1840, [(EMP, 'party', PH_)],
   'The General Assembly declared the fourteen-year-old Pedro II of age on 23 July 1840, ending the Regency; he was crowned on 18 July 1841.',
   '大议会于1840年7月23日宣布十四岁之佩德罗二世成年，摄政时期结束；1841年7月18日加冕。', SRC[EMP])
ev('Ponche Verde Treaty', '蓬切维尔德条约', 'evt.treaty', 1845, 1845, [(RGR, 'party', EN_), (EMP, 'party', '')],
   'Caxias and the republicans signed the peace at Ponche Verde (1 March 1845): amnesty, the republican officers taken into the imperial army, the freedom of the slaves who had fought for the republic, and the province reincorporated.',
   '卡希亚斯与共和派于蓬切维尔德签订和约（1845年3月1日）：大赦，共和军军官编入帝国军队，为共和国作战之奴隶获自由，该省重归帝国。', RGSRC)
ev('Eusébio de Queirós Law', '欧塞比奥·德凯罗斯法', 'evt.reform', 1850, 1850, [(EMP, 'party', PH_)],
   'The law of 4 September 1850 gave the government the means to suppress the Atlantic slave trade, which ended by 1852 under British pressure.',
   '1850年9月4日之法律授权政府取缔大西洋奴隶贸易，在英国压力下于1852年前终止。', SRC[EMP])
ev('Paraguayan War', '巴拉圭战争', 'evt.war', 1864, 1870, [(EMP, 'party', '')],
   'After Paraguay seized a Brazilian steamer and invaded Mato Grosso (1864), Brazil, Argentina and Uruguay fought the Triple Alliance war until Francisco Solano López was killed (1 March 1870).',
   '巴拉圭扣押巴西汽船并入侵马托格罗索（1864年）后，巴西、阿根廷与乌拉圭进行三国同盟战争，至弗朗西斯科·索拉诺·洛佩斯被杀（1870年3月1日）止。', SRC[EMP])
ev('Law of Free Birth', '自由腹法', 'evt.reform', 1871, 1871, [(EMP, 'party', PH_)],
   'The Rio Branco Law of 28 September 1871, signed by Princess Isabel as regent, freed the children born to enslaved women from that date.',
   '1871年9月28日之里约布朗库法由摄政伊莎贝尔公主签署，此后奴隶妇女所生子女皆为自由人。', SRC[EMP])
ev('Golden Law', '黄金法', 'evt.reform', 1888, 1888, [(EMP, 'party', '')],
   'Signed by Princess Isabel on 13 May 1888, the law abolished slavery in Brazil without compensation, the last abolition in the Americas.',
   '伊莎贝尔公主于1888年5月13日签署，无偿废除巴西奴隶制，为美洲最后之废奴。', SRC[EMP])
ev('Proclamation of the Republic of Brazil', '巴西共和国之宣告', 'evt.coup', 1889, 1889, [(EMP, 'party', EN_), (REP, 'party', ST_)],
   'A military coup led by Marshal Deodoro da Fonseca removed the Ouro Preto cabinet and proclaimed the republic on 15 November 1889; the imperial family left for exile on 17 November.',
   '德奥多罗·达丰塞卡元帅领导之军事政变推翻欧鲁普雷图内阁，于1889年11月15日宣布共和；皇室于11月17日流亡。', SRC[REP])
# the republic
ev('Constitution of Brazil of 1891', '1891年巴西宪法', 'evt.constitution', 1891, 1891, [(REP, 'party', PH_)],
   'The Constituent Congress adopted the federal presidential constitution on 24 February 1891 and elected Deodoro president the next day.',
   '制宪议会于1891年2月24日通过联邦总统制宪法，次日选德奥多罗为总统。', SRC[REP])
ev('Revolution of 1930', '1930年革命', 'evt.coup', 1930, 1930, [(REP, 'party', PH_)],
   'After the disputed election of Júlio Prestes, the Liberal Alliance rose in October 1930; the generals deposed Washington Luís (24 October) and handed power to Getúlio Vargas (3 November 1930).',
   '儒利奥·普雷斯特斯有争议之当选后，自由联盟于1930年10月起事；将领推翻华盛顿·路易斯（10月24日），将权力交予热图利奥·瓦加斯（1930年11月3日）。', SRC[REP])
ev('Constitutionalist Revolution', '护宪革命', 'evt.revolt', 1932, 1932, [(REP, 'party', '')],
   'São Paulo rose against Vargas\'s provisional government for a constitution (9 July – 2 October 1932) and was defeated.', '圣保罗为争取宪法起兵反对瓦加斯之临时政府（1932年7月9日—10月2日），兵败。', SRC[REP])
ev('Constitution of Brazil of 1934', '1934年巴西宪法', 'evt.constitution', 1934, 1934, [(REP, 'party', PH_)],
   'The Constituent Assembly adopted the constitution of 16 July 1934 and elected Vargas president for four years.', '制宪议会通过1934年7月16日宪法，并选瓦加斯为任期四年之总统。', SRC[REP])
ev('Estado Novo coup', '“新国家”政变', 'evt.coup', 1937, 1937, [(REP, 'party', PH_)],
   'On 10 November 1937 Vargas closed Congress and imposed a new charter before the election due in 1938; parties were banned on 2 December 1937.',
   '1937年11月10日瓦加斯于1938年应举行之选举前关闭国会，颁行新宪章；政党于1937年12月2日被取缔。', SRC[REP])
ev('Deposition of Getúlio Vargas (1945)', '热图利奥·瓦加斯被推翻（1945年）', 'evt.coup', 1945, 1945, [(REP, 'party', PH_)],
   'The army under Góis Monteiro and Dutra deposed Vargas on 29 October 1945 and handed the presidency to the chief justice José Linhares until the elections of 2 December 1945.',
   '戈伊斯·蒙特罗与杜特拉率领之军队于1945年10月29日推翻瓦加斯，将总统职交予首席大法官若泽·利尼亚雷斯，至1945年12月2日选举。', SRC[REP])
ev('Parliamentary amendment of 1961', '1961年议会制修正案', 'evt.constitution', 1961, 1961, [(REP, 'party', PH_)],
   'After Quadros resigned, Congress adopted the Additional Act (2 September, in force 8 September 1961) creating a Council of Ministers responsible to the Chamber, as the condition for Goulart\'s accession.',
   '夸德罗斯辞职后，国会通过补充法案（9月2日通过，1961年9月8日生效），设对众议院负责之部长会议，作为古拉特就任之条件。', SRC[REP])
ev('Brazilian presidential system referendum of 1963', '1963年巴西总统制公投', 'evt.election', 1963, 1963, [(REP, 'party', PH_)],
   'In the plebiscite of 6 January 1963 voters chose the presidential system by about four to one; it was restored on 23 January 1963.', '1963年1月6日公投中选民以约四比一选择总统制，于1963年1月23日恢复。', SRC[REP])
ev('1964 Brazilian coup d\'état', '1964年巴西政变', 'evt.coup', 1964, 1964, [(REP, 'party', PH_)],
   'The armed forces, backed by governors and the United States, deposed Goulart (31 March – 2 April 1964); Congress elected Castelo Branco president on 11 April.',
   '军队在州长与美国支持下推翻古拉特（1964年3月31日—4月2日）；国会于4月11日选卡斯特洛·布朗库为总统。', SRC[REP])
ev('Institutional Act Number Five', '第五号制度法令', 'evt.constitution', 1968, 1968, [(REP, 'party', '')],
   'AI-5 (13 December 1968) closed Congress, suspended habeas corpus for political crimes and opened the harshest years of the regime; it was revoked on 1 January 1979.',
   '第五号制度法令（1968年12月13日）关闭国会，暂停政治罪之人身保护令，开启政权最严酷之年代；1979年1月1日撤销。', SRC[REP])
ev('Distensão', '缓和', 'evt.reform', 1974, 1979, [(REP, 'party', PH_)],
   'From his inauguration (15 March 1974) Geisel began a "slow, gradual and safe" political opening, continued by Figueiredo\'s abertura and the amnesty of 1979.',
   '盖泽尔自就职（1974年3月15日）起开始“缓慢、渐进、稳妥”之政治开放，菲格雷多之开放与1979年大赦继之。', SRC[REP])
ev('Brazilian presidential election of 1985', '1985年巴西总统选举', 'evt.election', 1985, 1985, [(REP, 'party', PH_)],
   'The electoral college chose Tancredo Neves over Paulo Maluf (15 January 1985), ending military rule; Tancredo fell ill and died, and Sarney took office (15 March 1985).',
   '选举人团选坦克雷多·内维斯而弃保罗·马卢夫（1985年1月15日），军人统治结束；坦克雷多病倒去世，萨尔内就职（1985年3月15日）。', SRC[REP])
ev('Constitution of Brazil of 1988', '1988年巴西宪法', 'evt.constitution', 1988, 1988, [(REP, 'party', '')],
   'The "Citizen Constitution" promulgated on 5 October 1988 restored direct presidential elections and extended social rights.', '1988年10月5日颁布之“公民宪法”恢复总统直选并扩大社会权利。', SRC[REP])
ev('Impeachment of Fernando Collor', '费尔南多·科洛尔遭弹劾', 'evt.constitution', 1992, 1992, [(REP, 'party', '')],
   'The Chamber voted to impeach Collor for corruption (29 September 1992); suspended on 2 October, he resigned as the Senate convicted him (29 December 1992).',
   '众议院以腐败为由表决弹劾科洛尔（1992年9月29日）；10月2日停职，参议院定罪之际辞职（1992年12月29日）。', SRC[REP])
ev('Brazilian general election of 1994', '1994年巴西大选', 'evt.election', 1994, 1995, [(REP, 'party', PH_)],
   'Fernando Henrique Cardoso, architect of the Real Plan, won in the first round (3 October 1994) and took office on 1 January 1995.', '雷亚尔计划之设计者费尔南多·恩里克·卡多佐于首轮获胜（1994年10月3日），1995年1月1日就职。', SRC[REP])
ev('Brazilian general election of 2002', '2002年巴西大选', 'evt.election', 2002, 2003, [(REP, 'party', PH_)],
   'Luiz Inácio Lula da Silva of the Workers\' Party won the run-off of 27 October 2002 and took office on 1 January 2003.', '劳工党之路易斯·伊纳西奥·卢拉·达席尔瓦赢得2002年10月27日决选，2003年1月1日就职。', SRC[REP])
ev('Impeachment of Dilma Rousseff', '迪尔玛·罗塞夫遭弹劾', 'evt.constitution', 2016, 2016, [(REP, 'party', PH_)],
   'The Senate suspended Rousseff on 12 May 2016 over budget manoeuvres and removed her on 31 August 2016; Michel Temer became president.', '参议院因预算操作于2016年5月12日将罗塞夫停职，8月31日罢免；米歇尔·特梅尔成为总统。', SRC[REP])
ev('Brazilian general election of 2026', '2026年巴西大选', 'evt.election', 2026, 2026, [(REP, 'party', '')],
   'Lula trailed Flávio Bolsonaro in the first round (4 October 2026) and won the run-off of 25 October 2026 for a fourth term; Bolsonaro\'s side sought to annul the result.',
   '卢拉于首轮（2026年10月4日）落后于弗拉维奥·博索纳罗，于2026年10月25日决选中胜出，获第四任期；博索纳罗一方寻求宣布结果无效。', X2(SRC[REP], BRX))
# Guyana
ev('Independence of Guyana', '圭亚那独立', 'evt.independence', 1966, 1966, [(GUR, 'party', ST_), (UK, 'party', '')],
   'British Guiana became independent as Guyana on 26 May 1966, a Commonwealth realm under Forbes Burnham\'s coalition government.', '英属圭亚那于1966年5月26日以圭亚那之名独立，为英联邦王国，福布斯·伯纳姆之联合政府执政。', SRC[GUR])
ev('Rupununi uprising', '鲁普努尼起事', 'evt.revolt', 1969, 1969, [(GUR, 'party', '')],
   'Ranchers in the Rupununi savannas, with Venezuelan support, rose on 2 January 1969 and declared a secession; the Guyana Defence Force put the rising down within days.',
   '鲁普努尼草原之牧场主在委内瑞拉支持下于1969年1月2日起事并宣布分离；圭亚那国防军数日内平定之。', SRC[GUR])
ev('Proclamation of the Co-operative Republic of Guyana', '圭亚那合作共和国之宣告', 'evt.constitution', 1970, 1970, [(GUR, 'party', EN_), (GUY, 'party', ST_)],
   'Guyana became a republic within the Commonwealth on 23 February 1970, the anniversary of the Berbice rising, styled the Co-operative Republic.', '圭亚那于1970年2月23日（伯比斯起义纪念日）成为英联邦内之共和国，称合作共和国。', SRC[GUY])
ev('Constitution of Guyana of 1980', '1980年圭亚那宪法', 'evt.constitution', 1980, 1980, [(GUY, 'party', PH_)],
   'The constitution of 6 October 1980 created an executive presidency, which Burnham assumed, and declared the Co-operative Republic in transition to socialism.', '1980年10月6日宪法设行政总统制，由伯纳姆出任，并宣布合作共和国向社会主义过渡。', SRC[GUY])
ev('Death of Forbes Burnham', '福布斯·伯纳姆去世', 'evt.succession', 1985, 1985, [(GUY, 'party', PH_)],
   'Burnham died during throat surgery on 6 August 1985; the first vice-president Desmond Hoyte succeeded him.', '伯纳姆于1985年8月6日喉部手术中去世；第一副总统德斯蒙德·霍伊特继任。', SRC[GUY])
ev('Guyanese general election of 1992', '1992年圭亚那大选', 'evt.election', 1992, 1992, [(GUY, 'party', PH_)],
   'The first free elections since independence (5 October 1992), observed by the Carter Center, brought Cheddi Jagan\'s PPP/C to power (inaugurated 9 October).', '独立以来首次自由选举（1992年10月5日），由卡特中心观察，切迪·贾根之人民进步党/公民上台（10月9日就职）。', SRC[GUY])
ev('Guyanese general election of 2015', '2015年圭亚那大选', 'evt.election', 2015, 2015, [(GUY, 'party', PH_)],
   'David Granger\'s APNU–AFC coalition won the election of 11 May 2015 by a single seat, ending 23 years of PPP/C government.', '戴维·格兰杰之团结与变革联盟于2015年5月11日选举中以一席之差获胜，结束人民进步党/公民二十三年之执政。', SRC[GUY])
ev('Guyanese general election of 2020', '2020年圭亚那大选', 'evt.election', 2020, 2020, [(GUY, 'party', PH_)],
   'The election of 2 March 2020 was followed by five months of disputed tabulation and a national recount; Irfaan Ali was declared the winner and sworn in on 2 August 2020.',
   '2020年3月2日选举后有五个月之计票争议与全国重新计票；伊尔凡·阿里被宣布获胜，于2020年8月2日宣誓就职。', SRC[GUY])
# Suriname
ev('1980 Surinamese coup d\'état', '1980年苏里南政变', 'evt.coup', 1980, 1980, [(SUR, 'party', PH_)],
   'Sixteen sergeants led by Dési Bouterse overthrew Arron\'s government on 25 February 1980 (the Sergeants\' Coup); the National Military Council took power.', '德西·鲍特瑟率领之十六名中士于1980年2月25日推翻阿伦政府（“中士政变”）；国家军事委员会掌权。', SRC[SUR])
ev('December murders', '十二月谋杀', 'evt.mass_atrocity', 1982, 1982, [(SUR, 'party', '')],
   'Soldiers under Bouterse seized and killed fifteen prominent critics of the regime at Fort Zeelandia on 8 December 1982; the Netherlands suspended its aid.', '鲍特瑟麾下士兵于1982年12月8日在泽兰迪亚堡逮捕并杀害十五名批评政权之知名人士；荷兰暂停援助。', SRC[SUR])
ev('Surinamese Interior War', '苏里南内战', 'evt.civil_war', 1986, 1992, [(SUR, 'party', '')],
   'Ronnie Brunswijk\'s Jungle Commando fought the army in the east (from July 1986); the Moiwana massacre (29 November 1986); ended by the peace accord of 1992.', '罗尼·布伦斯韦克之丛林突击队在东部与军队作战（1986年7月起）；莫伊瓦纳屠杀（1986年11月29日）；以1992年和平协议告终。', SRC[SUR])
ev('Surinamese general election of 1987', '1987年苏里南大选', 'evt.election', 1987, 1988, [(SUR, 'party', PH_)],
   'After the constitution was approved by referendum (30 September 1987), the Front for Democracy and Development won 40 of 51 seats (25 November 1987); the Assembly elected Shankar president (inaugurated 25 January 1988).',
   '宪法经公投通过（1987年9月30日）后，民主与发展阵线赢得51席中之40席（1987年11月25日）；议会选尚卡尔为总统（1988年1月25日就职）。', SRC[SUR])
ev('1990 Surinamese coup d\'état', '1990年苏里南政变', 'evt.coup', 1990, 1990, [(SUR, 'party', PH_)],
   'Two days after Bouterse resigned as commander, the acting commander Graanoogst told President Shankar by telephone that he was deposed (24 December 1990); the army installed Johan Kraag.',
   '鲍特瑟辞去司令职两日后，代理司令格兰奥格斯特以电话通知尚卡尔总统已被罢免（1990年12月24日）；军队立约翰·克拉格。', SRC[SUR])
ev('Surinamese general election of 1991', '1991年苏里南大选', 'evt.election', 1991, 1991, [(SUR, 'party', PH_)],
   'Under international observation the New Front won the election of 25 May 1991; the United People\'s Assembly elected Ronald Venetiaan president (inaugurated 16 September 1991).', '在国际观察下新阵线赢得1991年5月25日选举；人民联合大会选罗纳德·韦内蒂安为总统（1991年9月16日就职）。', SRC[SUR])
ev('Surinamese general election of 2010', '2010年苏里南大选', 'evt.election', 2010, 2010, [(SUR, 'party', PH_)],
   'Bouterse\'s Mega Combination won the most seats on 25 May 2010; the Assembly elected him president on 19 July and he took office on 12 August 2010.', '鲍特瑟之大联合于2010年5月25日赢得最多席位；议会于7月19日选其为总统，8月12日就职。', SRC[SUR])
ev('Surinamese general election of 2020', '2020年苏里南大选', 'evt.election', 2020, 2020, [(SUR, 'party', PH_)],
   'The VHP won the election of 25 May 2020 and Chan Santokhi was elected president unopposed (13 July), taking office on 16 July 2020.', '进步改革党赢得2020年5月25日选举，钱·桑托希无对手当选总统（7月13日），7月16日就职。', SRC[SUR])

# ------------------------------------------------------------------ 9. records (exclusions.csv): D8
XS = []
XS.append(d.add_exclusion(name_en='Cabanagem government of Grão-Pará (January 1835 – May 1836)', name_zh='格朗帕拉之卡巴纳任政府（1835年1月—1836年5月）', start=1835, end=1836,
    start_precision=XA, end_precision=XA, region_id=REG, outcome='i3', related_polity_id=EMP, source=X2(W, RGW, WSB, BRX),
    reason_en='Tested under I3 and S322 R5 a (S345 C042; S347 D8 a). The cabanos took Belém (6–7 January 1835), killed the provincial president and installed Malcher, then '
              'Francisco Vinagre and, after retaking the city (14–23 August 1835), Eduardo Angelim as presidents of the province, until the imperial squadron forced them out (May '
              '1836); the interior held out to 1840. They "sent a message to the imperial court in Rio de Janeiro, telling the government to send no more governors to Pará" '
              '(Encyclopedia of Latin American History), declaring that no president sent by the Court would be accepted "until the majority of D. Pedro II" (Raiol, via ANPUH); '
              'Malcher sought to keep the province in the Empire, and WorldStatesmen notes that "the record does not suggest that the intent was to have Pará secede". A '
              'government claiming the province of the Empire, with no state proclaimed, is not a polity (S322 R5 a; I3). Under D8 b it would be added for January 1835 – May '
              '1836 (S347)',
    reason_zh='依I3与S322 R5 a检验（S345 C042；S347 D8 a）。卡巴诺斯攻占贝伦（1835年1月6—7日），杀省长，先后立马尔谢尔、弗朗西斯科·维纳格雷，并于收复该城（1835年8月14—23日）后立爱德华多·安热林为省长，'
              '至帝国舰队将其逐出（1836年5月）；内地坚持至1840年。其“致信里约热内卢宫廷，要求政府勿再向帕拉派遣总督”（《拉丁美洲历史百科全书》），宣称宫廷所派之省长“至佩德罗二世成年前”皆不予接受'
              '（拉约尔，转引自ANPUH）；马尔谢尔欲使该省留在帝国内，WorldStatesmen亦称“记载未表明有使帕拉脱离帝国之意图”。自称治理帝国一省而未宣布建国之政府非政体（S322 R5 a；I3）。依D8 b，'
              '将作为1835年1月—1836年5月之政体新增（S347）'))

# ------------------------------------------------------------------ 10. administrations (W10; S345 C013, C041; D10 a: the federal territories not entered)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA)
    AD.append(d.add_administration(**k))
FRANCE = ';'.join([FRA_K, FRA_R1, FRA_E1, FRA_K2, FRA_K3, FRA_R2, FRA_E2, FRA_R3])
ADM(name_en='France Antarctique (1555–1567)', name_zh='南极法兰西（1555—1567年）', type='colony', start=1555, end=1567, admin_polity_ids=FRA_K, native_polity_id='',
    present_day_codes='BRA', wikidata='Q1353951', source=X2(W, COW, WSB),
    note_en='W10 (S347; S345 X1523): Villegaignon\'s French colony on Guanabara Bay (Fort Coligny, from 10 November 1555), a refuge for Huguenots, holding the coast from Rio de Janeiro '
            'to Cabo Frio with Tupinambá allies; the fort fell to Mem de Sá in March 1560 and the last French were driven out in 1567 (enwiki; WorldStatesmen 1555–1560).',
    note_zh='W10（S347；S345 X1523）：维勒盖尼翁于瓜纳巴拉湾之法国殖民地（科利尼堡，1555年11月10日起），为胡格诺派避难所，偕图皮南巴盟友据自里约热内卢至卡布弗里乌之海岸；该堡于1560年3月为'
            '梅姆·德萨所破，1567年最后之法国人被逐（英文维基；WorldStatesmen作1555—1560年）。')
ADM(name_en='Equinoctial France (1612–1615)', name_zh='赤道法兰西（1612—1615年）', type='colony', start=1612, end=1615, admin_polity_ids=FRA_K, native_polity_id='',
    present_day_codes='BRA', wikidata='Q1440788', source=X2(W, COW),
    note_en='W10 (S347; S345 X1523): the French colony founded by La Ravardière at Saint-Louis (São Luís do Maranhão, 8 September 1612), taken by the Portuguese after Guaxenduba (1614) '
            'and the capitulation of November 1615; later Maranhão was part of Portuguese Brazil (A0808).',
    note_zh='W10（S347；S345 X1523）：拉拉瓦尔迪耶尔于圣路易（马拉尼昂之圣路易斯，1612年9月8日）所建之法国殖民地，瓜申杜巴之战（1614年）与1615年11月投降后为葡萄牙人所取；其后马拉尼昂属葡属巴西（A0808）。')
ADM(name_en='Dutch Essequibo and Demerara (1616–1803)', name_zh='荷属埃塞奎博与德梅拉拉（1616—1803年）', type='colony', start=1616, end=1803, admin_polity_ids=f'{DUT};{BAT}', native_polity_id='',
    present_day_codes='GUY', wikidata='Q1368792', source=X2(W, COW, WSG),
    note_en='W10 (S347; S345 X1523): the Dutch West India Company\'s colony of Essequibo from Fort Kyk-Over-Al (1616), with Pomeroon, and Demerara as a separate colony from 18 October '
            '1745 under the directors-general of Essequibo; a state colony from 1792; British occupation 1781–1782, French 1782–1784, British again 1796–1802, until the British '
            'took the colonies for good (20 September 1803; A0814). Counted with the Dutch Republic and the Batavian Republic.',
    note_zh='W10（S347；S345 X1523）：荷兰西印度公司以基克奥弗阿尔堡（1616年）为中心之埃塞奎博殖民地，含波默伦，及1745年10月18日起由埃塞奎博总督辖下另立之德梅拉拉殖民地；1792年起为国家殖民地；'
            '1781—1782年英国占领，1782—1784年法国占领，1796—1802年英国再占，至英国最终取得诸殖民地（1803年9月20日；A0814）。计入荷兰共和国与巴达维亚共和国。')
ADM(name_en='Dutch Berbice (1627–1803)', name_zh='荷属伯比斯（1627—1803年）', type='colony', start=1627, end=1803, admin_polity_ids=f'{DUT};{BAT}', native_polity_id='',
    present_day_codes='GUY', wikidata='Q675322', source=X2(W, COW, WSG),
    note_en='W10 (S347; S345 X1523): settled by Abraham van Peere under the West India Company (1627), the Van Peere family\'s fief to 1714, then the Society of Berbice; the slave '
            'rising of 1763–1764 is the rebel government of Berbice (P02417); British and French occupations 1781–1784 and 1796–1802; a state colony from 1792; taken by the '
            'British on 23 September 1803.',
    note_zh='W10（S347；S345 X1523）：亚伯拉罕·范皮尔于西印度公司下拓殖（1627年），至1714年为范皮尔家族之采邑，其后归伯比斯公司；1763—1764年奴隶起义即伯比斯起义政府（P02417）；1781—1784年与1796—1802年'
            '英法占领；1792年起为国家殖民地；1803年9月23日为英国所取。')
ADM(name_en='British Demerara-Essequibo and Berbice (1803–1831)', name_zh='英属德梅拉拉—埃塞奎博与伯比斯（1803—1831年）', type='colony', start=1803, end=1831, admin_polity_ids=UK,
    native_polity_id='', present_day_codes='GUY', wikidata='', source=X2(W, COW, WSG),
    note_en='W10 (S347): the Dutch colonies under British occupation from September 1803, British colonies from 13 August 1814 and ceded by the Netherlands on 20 November 1815; Demerara '
            'and Essequibo combined on 28 April 1812; the Demerara rebellion of 1823; until united as British Guiana (21 July 1831).',
    note_zh='W10（S347）：1803年9月起英国占领之荷兰殖民地，1814年8月13日成为英国殖民地，1815年11月20日由荷兰割让；德梅拉拉与埃塞奎博于1812年4月28日合并；1823年德梅拉拉起义；至合并为英属圭亚那（1831年7月21日）。')
ADM(name_en='British Guiana (1831–1966)', name_zh='英属圭亚那（1831—1966年）', type='colony', start=1831, end=1966, admin_polity_ids=UK, native_polity_id='',
    present_day_codes='GUY', wikidata='Q918126', source=X2(W, COW, WSG),
    note_en='W10 (S347; S345 C041): the colonies united on 21 July 1831 under a governor and the Court of Policy; emancipation (1834–1838) and Indian indenture (1838–1917); the Crown '
            'colony constitution of 1928; the PPP government of 1953 removed and the constitution suspended (9 October 1953); internal self-government from the election of 21 August '
            '1961 under Cheddi Jagan, then Forbes Burnham (December 1964), with defence and foreign affairs kept by Britain (I2 T1); until independence as Guyana (26 May 1966, P01208).',
    note_zh='W10（S347；S345 C041）：1831年7月21日合并之殖民地，设总督与政务院；解放奴隶（1834—1838年）与印度契约劳工（1838—1917年）；1928年王室殖民地宪法；1953年人民进步党政府被罢、宪法暂停（1953年10月9日）；'
            '1961年8月21日选举后内部自治，先由切迪·贾根、后由福布斯·伯纳姆（1964年12月）主政，英国保留国防与外交（I2 T1）；至以圭亚那之名独立（1966年5月26日，P01208）。')
ADM(name_en='English Surinam (Willoughbyland, 1650–1667)', name_zh='英属苏里南（威洛比兰，1650—1667年）', type='colony', start=1650, end=1667, admin_polity_ids=f'{CWE};{ENG}', native_polity_id='',
    present_day_codes='SUR', wikidata='Q55637776', source=X2(W, COW, WSS),
    note_en='W10 (S347; S345 X1523): the colony founded by Anthony Rowse for Lord Willoughby, the Royalist governor of Barbados (1650), around Fort Willoughby on the Suriname river, '
            'governed by William Byam from 1657; taken by Crijnssen\'s Zeeland fleet (26 February – 6 March 1667) and confirmed to the Dutch by the Treaty of Breda (31 July 1667). '
            'Counted with the Commonwealth and the Kingdom of England.',
    note_zh='W10（S347；S345 X1523）：安东尼·劳斯为巴巴多斯保王派总督威洛比勋爵所建之殖民地（1650年），以苏里南河上之威洛比堡为中心，1657年起由威廉·拜厄姆治理；1667年2月26日—3月6日为克赖恩森之泽兰舰队所取，'
            '《布雷达条约》（1667年7月31日）确认归荷兰。计入英格兰共和国与英格兰王国。')
ADM(name_en='Dutch Surinam (1667–1954)', name_zh='荷属苏里南（1667—1954年）', type='colony', start=1667, end=1954, admin_polity_ids=f'{DUT};{BAT};{NLD}', native_polity_id='',
    present_day_codes='SUR', wikidata='Q7646305', source=X2(W, COW, WSS),
    note_en='W10 (S347; S345 X1523, C041): the colony from Crijnssen\'s conquest (1667), governed by the Society of Suriname (1683–1795) and then by the Dutch state; the maroon wars '
            'and the treaties of 1760–1767 (X1535); British occupations 1799–1802 and 1804–1816; part of the Dutch West Indies 1828–1845; slavery abolished 1863, Indian and '
            'Javanese indenture; the constitution of 1936 (in force 1937); US troops 1941–1943; until the Charter of the Kingdom (15 December 1954).',
    note_zh='W10（S347；S345 X1523、C041）：自克赖恩森之征服（1667年）起之殖民地，由苏里南公司（1683—1795年）治理，其后归荷兰国家；逃奴战争与1760—1767年诸和约（X1535）；1799—1802年与1804—1816年英国占领；'
            '1828—1845年属荷属西印度；1863年废奴，印度与爪哇契约劳工；1936年宪法（1937年施行）；1941—1943年美军驻扎；至《王国宪章》（1954年12月15日）止。')
ADM(name_en='Suriname, country of the Kingdom of the Netherlands (1954–1975)', name_zh='荷兰王国之苏里南国（1954—1975年）', type='colony', start=1954, end=1975, admin_polity_ids=NLD,
    native_polity_id='', present_day_codes='SUR', wikidata='', source=X2(W, COW, WSS),
    note_en='W10 (S347; S345 X1524, C041): the autonomous country under the Charter of the Kingdom of the Netherlands (15 December 1954), with its own prime ministers and Staten but '
            'defence and foreign affairs left to the Kingdom (I1, I2 T1); until independence (25 November 1975, P01260).',
    note_zh='W10（S347；S345 X1524、C041）：依《荷兰王国宪章》（1954年12月15日）之自治国，自有总理与议会，然国防与外交归王国（I1、I2 T1）；至独立（1975年11月25日，P01260）。')
ADM(name_en='French Guiana (colony, 1643–1946)', name_zh='法属圭亚那（殖民地，1643—1946年）', type='colony', start=1643, end=1946, admin_polity_ids=FRANCE + ';' + FRA_R4, native_polity_id='',
    present_day_codes='FRA', wikidata='', certainty=PB, source=X2(W, COW),
    note_en='W10 (S347): the French colony from the founding of Cayenne (1643; enwiki "France did not establish a durable presence until" then), with Dutch interludes in the 17th '
            'century, the Kourou expedition (1763–1765), the deportations of the Revolution and the penal colony of 1852–1953 (Devil\'s Island); the Anglo-Portuguese occupation of '
            '1809–1817 is the next record; the interior separated as Inini (1930–1946); until it became a department (19 March 1946). Counted with the French monarchies, '
            'republics and empires in turn.',
    note_zh='W10（S347）：自建卡宴（1643年；英文维基“法国至此方建立持久存在”）起之法国殖民地，17世纪间有荷兰占据之插曲，库鲁远征（1763—1765年），大革命之流放与1852—1953年之苦役殖民地（魔鬼岛）；'
            '1809—1817年英葡占领见下条；内地另立为伊尼尼（1930—1946年）；至成为省（1946年3月19日）止。依次计入法国之君主国、共和国与帝国。')
ADM(name_en='Portuguese French Guiana (1809–1817)', name_zh='葡占法属圭亚那（1809—1817年）', type='military_occupation', start=1809, end=1817, admin_polity_ids=POR, native_polity_id='',
    present_day_codes='FRA', wikidata='Q3286965', source=X2(W, COW),
    note_en='W10 (S347; S345 C013): Cayenne taken by an Anglo-Portuguese force from Pará in January 1809 at Britain\'s request and governed from Rio de Janeiro by the court of the Prince '
            'Regent João; returned to France after the Congress of Vienna, the Portuguese garrison leaving in 1817. Counted with the Kingdom of Portugal.',
    note_zh='W10（S347；S345 C013）：1809年1月应英国之请，英葡军自帕拉攻取卡宴，由摄政王若昂之里约热内卢宫廷治理；维也纳会议后归还法国，葡萄牙驻军于1817年撤离。计入葡萄牙王国。')
ADM(name_en='Inini (1930–1946)', name_zh='伊尼尼（1930—1946年）', type='colony', start=1930, end=1946, admin_polity_ids=f'{FRA_R3};{FRA_R4}', native_polity_id='',
    present_day_codes='FRA', wikidata='Q1663537', source=X2(W, COW),
    note_en='W10 (S347; S345 C041): the interior of French Guiana administered separately from 6 June 1930, ruled by decree by the governor, with Annamite convict labour (1931), until '
            'the department of 19 March 1946 (it remained a special district to 1969).',
    note_zh='W10（S347；S345 C041）：自1930年6月6日起单独治理之法属圭亚那内地，由总督以法令统治，役使安南囚工（1931年），至1946年3月19日设省（其后仍为特别区至1969年）。')
ADM(name_en='French Guiana (overseas department, 1946–)', name_zh='法属圭亚那（海外省，1946年—）', type='colony', start=1946, end='', admin_polity_ids=f'{FRA_R4};{FRA_R5}', native_polity_id='',
    present_day_codes='FRA', wikidata='Q3769', source=X2(W, COW),
    note_en='W10 (S347; S345 C041): a department of France from 19 March 1946, a region from 1982 and a single territorial collectivity from December 2015, part of the European Union; '
            'the Guiana Space Centre at Kourou from 1968.',
    note_zh='W10（S347；S345 C041）：1946年3月19日起为法国之省，1982年起为大区，2015年12月起为单一领土集体，属欧洲联盟；1968年起设库鲁圭亚那航天中心。', end_precision='')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21; the A7 screen, S345)
for pid_, name, rel_, q, nen, nzh in [
        (EMP, 'Empire of Brazil', 'same', 'Q217230', 'Layer 1822–1889, peak 8,506.1 with Cisplatina', '图层1822—1889年，峰值8,506.1，含西斯普拉丁'),
        (REP, 'Brazilian Republic', 'part', 'Q155', 'Layer 1890–1966 (8,531.0); the data has 1889– (date_check: start +1)', '图层1890—1966年（8,531.0）；本数据自1889年起（date_check：起始+1）'),
        (REP, 'Unitary State of Brazil', 'part', 'Q155', 'Layer 1932–1945 (8,530.6), the Vargas years; the phases are 1930–1945', '图层1932—1945年（8,530.6），即瓦加斯时期；本数据阶段为1930—1945年'),
        (REP, 'Federated Republic of Brazil', 'part', 'Q155', 'Layer 1967–1986 (8,530.6), the military regime\'s constitution of 1967 and after', '图层1967—1986年（8,530.6），即军政权1967年宪法及其后'),
        (REP, 'Republic of Brazil', 'part', 'Q155', 'Layer 1987–2024 (8,530.6), the New Republic', '图层1987—2024年（8,530.6），即新共和国'),
        (RGR, 'Riograndense Republic', 'same', 'Q162192', 'Layer 1836–1845, peak 287.8 (the whole province)', '图层1836—1845年，峰值287.8（全省）'),
        (GUR, 'Guyana', 'part', 'Q734', 'The layer 1967–2024 (212.4) covers the realm and the republic (P01229); this polity is 1966–1970 (date_check: start +1)',
         '图层1967—2024年（212.4）涵盖王国与共和国（P01229）；本政体为1966—1970年（date_check：起始+1）'),
        (GUY, 'Guyana', 'part', 'Q734', 'The layer 1967–2024 includes the realm\'s years (P01208); this polity is from 1970', '图层1967—2024年含王国之年份（P01208）；本政体自1970年起'),
        (SUR, 'Republic of Suriname', 'same', 'Q730', 'Layer 1976–2024 (147.0); the data has 1975– (date_check: start +1)', '图层1976—2024年（147.0）；本数据自1975年起（date_check：起始+1）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. flags (§7c): the national flags (Commons files checked through the Commons API)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (EMP, 1822, 1853, 'Flag of Brazil (1822–1853).svg', 'Flag of the Empire of Brazil', '巴西帝国国旗', CT, 'Green with the yellow lozenge and the imperial arms, adopted 18 September / 1 December 1822, '
         'with nineteen stars', '绿底黄菱形饰帝国纹章，1822年9月18日/12月1日采用，十九颗星'),
        (EMP, 1853, 1889, 'Flag of Brazil (1853-1889).svg', 'Flag of the Empire of Brazil', '巴西帝国国旗', CT, 'The same design with twenty stars after the creation of Amazonas province (1850–1853)',
         '同一图案，设亚马孙省（1850—1853年）后增为二十颗星'),
        (REP, 1889, 1960, 'Flag of Brazil (1889–1960).svg', 'Flag of Brazil', '巴西国旗', CT, 'The blue celestial globe with "Ordem e Progresso" and 21 stars, from 19 November 1889 (the provisional '
         'striped flag of 15–19 November 1889 not entered)', '饰“秩序与进步”与二十一颗星之蓝色天球，1889年11月19日起（1889年11月15—19日之临时条纹旗不录）'),
        (REP, 1960, 1968, 'Flag of Brazil (1960–1968).svg', 'Flag of Brazil', '巴西国旗', CT, '22 stars from 16 April 1960 (WorldStatesmen)', '1960年4月16日起二十二颗星（WorldStatesmen）'),
        (REP, 1968, 1992, 'Flag of Brazil (1968–1992).svg', 'Flag of Brazil', '巴西国旗', CT, '23 stars from 28 May 1968', '1968年5月28日起二十三颗星'),
        (REP, 1992, '', 'Flag of Brazil.svg', 'Flag of Brazil', '巴西国旗', CT, '27 stars from 11 May 1992', '1992年5月11日起二十七颗星'),
        (RGR, 1836, 1845, 'Flag of Piratini Republic.svg', 'Flag of the Riograndense Republic', '南里奥格兰德共和国国旗', PB, 'Green and yellow with a diagonal red band; the arms were added later for '
         'the state flag of Rio Grande do Sul', '绿黄两色饰红色斜带；纹章为后来南里奥格兰德州旗所加'),
        (GUR, 1966, 1970, 'Flag of Guyana.svg', 'Flag of Guyana', '圭亚那国旗', CT, 'The Golden Arrowhead, adopted at independence (26 May 1966)', '“金箭头”，独立时采用（1966年5月26日）'),
        (GUY, 1970, '', 'Flag of Guyana.svg', 'Flag of Guyana', '圭亚那国旗', CT, 'The Golden Arrowhead of 1966, kept by the republic', '1966年之“金箭头”，共和国沿用'),
        (SUR, 1975, '', 'Flag of Suriname.svg', 'Flag of Suriname', '苏里南国旗', CT, 'Green, white and red with the yellow star, adopted at independence (25 November 1975)', '绿白红三色饰黄星，独立时采用（1975年11月25日）')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
SLV = g('D', 'A slave society.', '奴隶社会。')
SMALL = g('C', 'Small forces for the region.', '在本地区属较小之军力。')
BMIL = g('B', 'The largest armed forces in South America.', '南美最大之军队。')
INEQ = g('C', 'Deep inequality; social programmes.', '深度不平等；社会计划。')
RT = {
  EMP: [CC(g('C', 'Sugar and cotton exports, war debts.', '蔗糖与棉花出口，战争债务。'), g('C', 'Lost the Cisplatine War.', '输掉西斯普拉丁战争。'), OR, OR,
           g('C', 'Charter monarchy with a strong emperor.', '强势皇帝下之钦定君主制。'), SLV),
        CC(g('C', 'Coffee rising amid disorder.', '动荡中咖啡兴起。'), g('C', 'Provincial revolts suppressed slowly.', '诸省叛乱镇压迟缓。'), OR, OR,
           g('D', 'Weak regency; provincial revolts.', '摄政软弱；诸省叛乱。'), SLV),
        CC(g('B', 'The coffee boom in the Paraíba valley.', '帕拉伊巴河谷之咖啡繁荣。'), g('C', 'Ended the provincial revolts.', '平定诸省叛乱。'), OR, OR,
           g('B', 'Stable constitutional monarchy.', '稳定之君主立宪。'), SLV),
        CC(g('B', 'Coffee, railways and the first industry.', '咖啡、铁路与最早之工业。'), g('A', 'Won the Platine and Paraguayan wars.', '赢得普拉塔与巴拉圭战争。'),
           g('B', 'Romantic literature and the imperial institutes.', '浪漫主义文学与帝国学会。'), g('B', 'Railways, telegraph and steamships.', '铁路、电报与轮船。'),
           g('B', 'Parliamentary monarchy, civil liberties.', '议会君主制，公民自由。'), SLV),
        CC(g('B', 'Coffee exports and immigration.', '咖啡出口与移民。'), g('C', 'Army politicised after the war.', '战后军队政治化。'), g('B', 'Machado de Assis and the Golden Law debates.', '马沙多·德阿西斯与黄金法之辩。'),
           g('B', 'Railways and telegraph cables.', '铁路与电报电缆。'), g('B', 'Parliamentary monarchy; electoral reform.', '议会君主制；选举改革。'), g('C', 'Gradual then total abolition.', '渐进至全面废奴。'))],
  REP: [CC(g('D', 'The Encilhamento bubble and crash.', '“上鞍”泡沫与崩盘。'), g('C', 'Army in power.', '军队掌权。'), OR, OR, g('D', 'Military provisional rule by decree.', '军人临时政府以法令统治。'), g('C', 'Freedmen without land or schooling.', '获释者无地无学。')),
        CC(g('B', 'Coffee and rubber booms; São Paulo industry.', '咖啡与橡胶繁荣；圣保罗工业。'), g('B', 'Large army; Acre and border treaties.', '庞大军队；阿克里与边界条约。'),
           g('B', 'Modernist art and literature (1922).', '现代主义艺术与文学（1922年）。'), g('C', 'Railways and electrification in the south-east.', '东南部之铁路与电气化。'),
           g('C', 'Oligarchic republic, rigged elections.', '寡头共和，选举舞弊。'), g('C', 'Mass immigration; rural poverty.', '大规模移民；农村贫困。')),
        CC(g('C', 'Coffee collapse in the Depression.', '大萧条中咖啡崩溃。'), BMIL, OR, OR, g('C', 'Provisional rule by decree.', '临时政府以法令统治。'), g('C', 'Labour laws begin.', '劳工立法开始。')),
        CC(g('C', 'Recovery and state industry.', '复苏与国营工业。'), BMIL, OR, OR, g('C', 'Constitutional, then state of siege.', '立宪，继而戒严。'), g('C', 'Labour laws and women\'s vote.', '劳工法与妇女投票权。')),
        CC(g('B', 'State-led industry; Volta Redonda steel.', '国家主导之工业；沃尔塔雷东达钢铁。'), g('B', 'Expeditionary force in Italy.', '远征意大利之部队。'), g('B', 'Modernist architecture and culture policy.', '现代主义建筑与文化政策。'),
           OR, g('D', 'Dictatorship, censorship, no parties.', '独裁，审查，无政党。'), g('C', 'Labour code and social security.', '劳动法典与社会保障。')),
        CC(g('B', 'Developmentalism and the car industry.', '发展主义与汽车工业。'), BMIL, g('A', 'Bossa nova, Brasília and modernism.', '波萨诺瓦、巴西利亚与现代主义。'),
           g('B', 'Petrobras, steel and hydropower.', '巴西石油、钢铁与水电。'), g('B', 'Competitive democracy, coup threats.', '竞争性民主，政变威胁。'), g('C', 'Urbanisation; rural poverty.', '城市化；农村贫困。')),
        CC(g('C', 'Inflation and slowing growth.', '通胀与增长放缓。'), BMIL, OR, OR, g('C', 'Parliamentary experiment.', '议会制实验。'), g('C', 'Land reform debates.', '土地改革之争。')),
        CC(g('D', 'Inflation and stagnation.', '通胀与停滞。'), BMIL, OR, OR, g('D', 'Polarisation ending in a coup.', '两极化，以政变告终。'), g('C', 'Strikes and reform demands.', '罢工与改革诉求。')),
        CC(g('A', 'The economic miracle.', '经济奇迹。'), BMIL, g('B', 'Tropicália despite censorship.', '审查下之热带主义。'), g('B', 'Embraer, hydropower and highways.', '巴西航空工业、水电与公路。'),
           g('D', 'Military dictatorship, torture.', '军事独裁，酷刑。'), g('D', 'Growth with rising inequality.', '增长伴随不平等加剧。')),
        CC(g('C', 'Debt-led growth then crisis.', '举债增长后陷危机。'), BMIL, OR, g('B', 'Itaipu, ethanol and nuclear plants.', '伊泰普、乙醇与核电站。'), g('D', 'Military rule, gradual opening.', '军人统治，渐进开放。'), g('D', 'Inequality and urban poverty.', '不平等与城市贫困。')),
        CC(g('D', 'Hyperinflation until the Real.', '雷亚尔之前之恶性通胀。'), BMIL, OR, OR, g('C', 'New democracy; an impeachment.', '新民主；一次弹劾。'), g('C', 'Citizen Constitution rights.', '“公民宪法”之权利。')),
        CC(g('B', 'Stabilisation and privatisation.', '稳定与私有化。'), BMIL, OR, OR, g('B', 'Consolidated democracy.', '巩固之民主。'), INEQ),
        CC(g('A', 'Commodity boom; a top-ten economy.', '大宗商品繁荣；跻身十大经济体。'), BMIL, g('B', 'Global culture; World Cup and Olympics.', '全球文化；世界杯与奥运。'), g('B', 'Deep-sea oil and agribusiness.', '深海石油与农业综合企业。'),
           g('B', 'Democracy marred by scandals.', '为丑闻所累之民主。'), g('B', 'Bolsa Família cut extreme poverty.', '家庭补助金削减赤贫。')),
        CC(g('C', 'Recession, slow recovery.', '衰退，缓慢复苏。'), BMIL, OR, g('B', 'Agribusiness and digital payments (Pix).', '农业综合企业与数字支付（Pix）。'),
           g('C', 'Polarised democracy; coup plot tried.', '两极化之民主；政变阴谋受审。'), INEQ)],
  GUR: [CC(g('C', 'Sugar and bauxite exports.', '蔗糖与铝土矿出口。'), SMALL, OR, OR, g('C', 'Elected coalition, disputed 1968 vote.', '民选联合政府，1968年选举有争议。'), g('C', 'Ethnic division of politics.', '政治之族群分裂。'))],
  GUY: [CC(g('C', 'Nationalised sugar and bauxite.', '国有化之蔗糖与铝土矿。'), SMALL, OR, OR, g('D', 'Party paramountcy, rigged elections.', '党之至高地位，选举舞弊。'), g('C', 'Free education; emigration.', '免费教育；移民外流。')),
        CC(g('D', 'Collapse, shortages and debt.', '崩溃、短缺与债务。'), SMALL, OR, OR, g('D', 'Authoritarian executive presidency.', '威权之行政总统制。'), g('D', 'Shortages and mass emigration.', '短缺与大规模外移。')),
        CC(g('D', 'IMF recovery programme.', '国际货币基金组织复苏计划。'), SMALL, OR, OR, g('C', 'Liberalising one-party dominance.', '趋于自由化之一党独大。'), g('D', 'Poverty and emigration.', '贫困与外移。')),
        CC(g('C', 'Growth from sugar, gold and rice.', '蔗糖、黄金与稻米带动增长。'), SMALL, OR, OR, g('C', 'Elected, ethnically divided politics.', '民选，族群分裂之政治。'), g('C', 'Crime and emigration.', '犯罪与外移。')),
        CC(g('C', 'Oil discovered, not yet produced.', '发现石油，尚未投产。'), SMALL, OR, OR, g('C', 'Coalition; disputed 2020 count.', '联合政府；2020年计票争议。'), OR),
        CC(g('A', 'Oil boom; the fastest growth worldwide.', '石油繁荣；全球增长最快。'), SMALL, OR, OR, g('C', 'Elected government; Essequibo dispute.', '民选政府；埃塞奎博争端。'), g('C', 'Oil wealth unevenly shared.', '石油财富分配不均。'))],
  SUR: [CC(g('C', 'Bauxite and Dutch aid.', '铝土矿与荷兰援助。'), SMALL, OR, OR, g('C', 'Parliamentary democracy.', '议会民主。'), g('C', 'A third emigrated to the Netherlands.', '三分之一移居荷兰。')),
        CC(g('D', 'Aid cut off; decline.', '援助中断；衰退。'), SMALL, OR, OR, g('D', 'Military rule; the December murders.', '军人统治；“十二月谋杀”。'), g('D', 'Repression and interior war.', '镇压与内战。')),
        CC(g('D', 'Shortages and inflation.', '短缺与通胀。'), SMALL, OR, OR, g('C', 'Elected government under army pressure.', '军队压力下之民选政府。'), g('D', 'Interior war refugees.', '内战难民。')),
        CC(g('D', 'Crisis and Dutch aid frozen.', '危机与荷兰援助冻结。'), SMALL, OR, OR, g('D', 'Army-installed interim government.', '军队所立之过渡政府。'), g('D', 'Interior war refugees.', '内战难民。')),
        CC(g('C', 'Gold, oil and bauxite; crises.', '黄金、石油与铝土矿；危机。'), SMALL, OR, OR, g('C', 'Coalition democracy.', '联合政府式民主。'), OR),
        CC(g('D', 'Debt crisis and devaluation.', '债务危机与货币贬值。'), SMALL, OR, OR, g('C', 'Elected ex-dictator; amnesty law.', '民选之前独裁者；大赦法。'), OR),
        CC(g('C', 'IMF programme; offshore oil.', '国际货币基金组织计划；海上石油。'), SMALL, OR, OR, g('C', 'Peaceful changes of government.', '和平之政府更迭。'), OR)],
  RGR: [CC(g('C', 'Cattle and jerky, cut off from the ports.', '牛与牛肉干，与港口隔绝。'), g('B', 'Held the Empire off for nine years.', '抵御帝国九年。'), OR, OR,
           g('C', 'Republican assembly and constitution.', '共和议会与宪法。'), g('C', 'Freed slaves in its army.', '其军中之奴隶获自由。'))]}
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
d.delete_rating(RGR, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=RGSRC)

# ------------------------------------------------------------------ 14. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))
assert RGR == 'P02418', RGR
assert XS == ['X1538'], XS
assert AD == ['A0810', 'A0811', 'A0812', 'A0813', 'A0814', 'A0815', 'A0816', 'A0817', 'A0818', 'A0819', 'A0820', 'A0821', 'A0822'], AD

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: (int(q['start']), int(q['end'] or 2026)))],
          'labels:', [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(pid_)])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
