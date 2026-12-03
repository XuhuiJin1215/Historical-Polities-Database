"""S334 — S3-G15-B11: modern Malawi, Mozambique, the Comoros, Mauritius and the Seychelles; the State of Anjouan added and Mohéli recorded;
the Mascarene and Seychelles administrations (W10); the G15 close. Malawi as a realm (P01198) and as a republic (P01214), the People's Republic
of Mozambique (P01252) and the Republic of Mozambique (P01301), the Union of the Comoros (P01249), Mauritius as a realm (P01216) and as a
republic (P01333) and the Republic of Seychelles (P01262) re-phased by government type and their ruler lists checked; the State of Anjouan
(1997–2002; S322 C078) tested and added; Mohéli's secession (1997–1998) recorded; Dutch Mauritius, the Isle de France, British Mauritius and
British Seychelles as administrations (W10; S322 C064).
Standards v1.62 (S309 D1: prime ministers by the dismissal test pending the Stage 3 close; the v1.57 I3 note on proclaimed governments; the S328
labels: every span note states its start and end status in both languages).
Every ruler row checked against the English Wikipedia (the articles named in the sources below) and an independent list: WorldStatesmen
"Malawi", "Mozambique", "Comoros" (with Anjouan and Mohéli), "Mauritius" and "Seychelles", read 2026-11-30; office changes after June 2026
checked by web search.
PROPOSED 2026-11-30 (S334). Report notes/sessions/2026-11-30-S334-G15-B11.md. Templates: changes/S333_G15_B10b.py, changes/S332_G15_B10a.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Prime ministers whom the president appoints and dismisses (the Comoros 1978–1982 and 1990–1999, Mozambique from 1990, Seychelles
     1976–1977): 'a' president only (A.3 executive presidential / president-parliamentary; the S309 D1 dismissal test): Mozambique typed
     gov.rep.semi_presidential (president-parliamentary; enwiki "semi-presidential ... the President ... is head of state and head of government"),
     the Comoros and Seychelles 1976–1977 typed as below; René's legacy prime-minister row (1976–1977) deleted | 'b' the prime ministers entered as
     heads of government: +1 kept (René), +7 (Mozambique 1990–), +1 (Salim ben Ali), +10 (the Comoros 1993–1999).
  D2 One-party states: 'a' Malawi gov.party 1966–1993 (the constitution of 1966: the MCP "the only legal political party"; to the referendum of 14
     June 1993); the Comoros gov.party 1982–1990 (Udzima "only legal party 8 Feb 1982–91", WorldStatesmen; to Djohar's election of March 1990);
     Seychelles gov.party 1979–1991 (the constitution of March 1979 to the amendment of 27 December 1991); Mozambique gov.party 1975–1977 and
     gov.party.communist from the Third Congress (February 1977) | 'b' Mozambique gov.party.communist from independence (−1 phase: 1975–1977
     merged into 1977–1986).
  D3 The Comoros 1975–1978: 'a' gov.personalist with Ali Soilih entered as effective ruler beside Said Mohamed Jaffar (3 August 1975 – 3 January 1976;
     Soilih led the coup and the revolutionary council, Jaffar its figurehead) | 'b' no effective-ruler row (−1 row), the period typed gov.provisional
     to January 1976 (+1 phase).
  D4 The State of Anjouan (S322 C078): 'a' added 1997–2002 (tier A; two phases): the island under its own government from the declaration of 3
     August 1997 to Bacar's presidency under the island constitution within the Union (14 April 2002); Bacar's defiance of 2007–2008 inside the
     Union is not a second span | 'b' a second span 14 June 2007 – 25 March 2008 (+1 span, +1 phase, +1 row).
  D5 Mohéli (11 August 1997 – 1998): 'a' recorded `i3` (under a year) | 'b' `defer` to the Stage 3 close with the insurgent re-check.
Run from the repo root:  python changes/S334_G15_B11.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S334')
DATE = '2026-11-30'
W = 'enwiki'
MWR, MWI, PRM, MOZ, COM, MUR, MUS, SYC = 'P01198', 'P01214', 'P01252', 'P01301', 'P01249', 'P01216', 'P01333', 'P01262'
UK, POR, NLD, FR0, FR1, FR2 = 'P00859', 'P01059', 'P00812', 'P00339', 'P00904', 'P00920'
TAG = ('S3-G15-B11 (S334): ', 'S3-G15-B11（S334）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    MWW=('enwiki_malawi_g15b11', 'English Wikipedia, "Malawi", "History of Malawi", "Politics of Malawi", "Hastings Banda", "Malawi Congress Party", "Bingu wa '
         'Mutharika", "Joyce Banda", "2014 Malawian general election", "2019 Malawian general election", "2025 Malawian general election", "List of heads of state of '
         'Malawi", "Queen of Malawi", "Demographics of Malawi" (UN table), "Flag of Malawi" (built-in browser, through the API, S334)', 'https://en.wikipedia.org/wiki/Malawi',
         'Independence 6 July 1964 as a realm, Banda prime minister; "In 1966, two years after the independence, Malawi adopted a republican constitution and became a '
         'one-party state with Hastings Banda as its first president"; "In 1970, Hastings Banda was declared President for life of the MCP, and in 1971 ... president for '
         'life of Malawi itself"; "On 14 June 1993, the people of Malawi voted overwhelmingly in favour of multi-party democracy. Free and fair national elections were held '
         'on 17 May 1994 under a provisional constitution, which took full effect the following year"; Muluzi 21 May 1994 – May 2004; Bingu wa Mutharika died in April 2012, '
         'succeeded by Vice-President Joyce Banda; the election of 2019 annulled by the Constitutional Court (February 2020, upheld May 2020); under the constitution of 1995 '
         '"the president, who is both chief of state and head of the government"; area 118,484 km²; the flag of 6 July 1964, changed on 29 July 2010, restored in 2012.'),
    WSM=('worldstatesmen_malawi_g15b11', 'WorldStatesmen, "Malawi" (Malawi.htm), read 2026-11-30 (S334)', 'https://www.worldstatesmen.org/Malawi.htm',
         '6 Jul 1964 independence; 6 Jul 1966 Republic of Malawi; the Queen 6 Jul 1964 – 5 Jul 1966 (Queen of Malawi from 31 Jul 1964); Governor-General Sir Glyn Smallwood '
         'Jones 6 Jul 1964 – 5 Jul 1966; prime minister Banda 1 Feb 1963 – 6 Jul 1966; presidents Banda 6 Jul 1966 – 21 May 1994, Muluzi 21 May 1994 – 24 May 2004, Bingu wa '
         'Mutharika 24 May 2004 – 5 Apr 2012, vacant 5–7 Apr 2012, Joyce Banda 7 Apr 2012 – 31 May 2014, Peter Mutharika 31 May 2014 – 28 Jun 2020, Chakwera 28 Jun 2020 – 4 '
         'Oct 2025, Peter Mutharika from 4 Oct 2025; "MCP = Malawi Congress Party (nationalist, authoritarian, 1966–1993 only legal party, est.1959)".'),
    MWX=('malawi_independent_g15b11', 'Malawi independent sources: University of Central Arkansas, Dynamic Analysis of Dispute Management project, "Malawi '
         '(1964–present)"; Britannica, "Malawi: Government and society" and "History"; UNHCR Refworld, "Malawi: Between the Referendum and the Elections"; news of '
         '2026 (AllAfrica, The Nation, Rio Times) (search extracts, 2026-11-30)', 'https://uca.edu/politicalscience/dadm-project/sub-saharan-africa-region/malawi-1964-present',
         '"Prime Minister Hastings Kazumu Banda was elected president by the National Assembly on May 20, 1966, and the Republic of Malawi was proclaimed on July 6, 1966. '
         'The constitution established a one-party political system, with the MCP as the only legal political party in the country" (UCA); "The 1966 constitution was '
         'amended in 1993 to allow for a multiparty political system" (Britannica); Mutharika, president from 4 October 2025, in office in November 2026 (his absences abroad '
         'questioned in October 2026; no change of office).'),
    MZW=('enwiki_mozambique_g15b11', 'English Wikipedia, "Mozambique", "History of Mozambique", "People\'s Republic of Mozambique", "Politics of Mozambique", "Constitution '
         'of Mozambique", "FRELIMO", "Mozambican Civil War", "Rome General Peace Accords", "Insurgency in Cabo Delgado", "2024 Mozambican general election", "Daniel Chapo", '
         '"Demographics of Mozambique" (UN table), "Flag of Mozambique" (built-in browser, through the API, S334)', 'https://en.wikipedia.org/wiki/Mozambique',
         'The People\'s Republic "established a socialist state" under FRELIMO from 25 June 1975 to 1990; FRELIMO "formally became a political party during its 3rd Party '
         'Congress in February 1977, and adopted Marxism–Leninism"; the civil war 1977–1992 with RENAMO; "the 1990 constitution ... established a multi-party government with '
         'free elections and a market economy", succeeded by the constitution of 2004 (in force 21 January 2005); "a semi-presidential representative democratic republic, '
         'whereby the President of Mozambique is head of state and head of government"; "The Prime Minister is appointed by the President"; area 801,537 km²; the flag of 25 '
         'June 1975, the present design adopted on 1 May 1983.'),
    WSZ=('worldstatesmen_mozambique_g15b11', 'WorldStatesmen, "Mozambique" (Mozambique.htm), read 2026-11-30 (S334)', 'https://www.worldstatesmen.org/Mozambique.htm',
         'Presidents Machel 25 Jun 1975 – 19 Oct 1986, the Political Bureau of FRELIMO (acting) 19 Oct – 6 Nov 1986, Chissano 6 Nov 1986 – 2 Feb 2005, Guebuza 2 Feb 2005 – 15 '
         'Jan 2015, Nyusi 15 Jan 2015 – 15 Jan 2025, Chapo from 15 Jan 2025; prime ministers: post abolished 25 Jun 1975 – 12 Jul 1986, Machungo 17 Jul 1986 – 16 Dec 1994, '
         'Mocumbi to 17 Feb 2004, Diogo to 16 Jan 2010, Ali to 8 Oct 2012, Vaquina to 19 Jan 2015, do Rosário to 3 Mar 2022, Maleiane to 17 Jan 2025, Levi from 17 Jan 2025; '
         'FRELIMO "formerly Marxist-Leninist Communist" to July 1989; RENAMO from 1977, truce 7 Aug 1992, accord 9 Oct 1992.'),
    MZX=('mozambique_independent_g15b11', 'Mozambique independent sources: University of Central Arkansas, Dynamic Analysis of Dispute Management project, "Mozambique '
         '(1975–present)"; Open Edition, on Frelimo\'s Marxist-Leninist years (1977–1989); news of 2026 (AllAfrica, Club of Mozambique, Rio Times, Joseph Hanlon\'s '
         'Mozambique News Reports) (search extracts, 2026-11-30)', 'https://uca.edu/politicalscience/dadm-project/sub-saharan-africa-region/mozambique-1975-present',
         '"After FRELIMO declared itself to be a Marxist-Leninist party, the Mozambique National Resistance ... began a rebellion against the government on May 30, 1977" '
         '(UCA); "1977, the year in which Frelimo declared itself a Marxist-Leninist vanguard party" (Open Edition); President Chapo in office in November 2026 (named '
         'Frelimo\'s candidate for 2029; Prime Minister Maria Benvinda Levi "runs the day-to-day work of the government under the president"); Venâncio Mondlane on trial '
         'before the Supreme Court from 17 November 2026.'),
    KMW=('enwiki_comoros_g15b11', 'English Wikipedia, "Comoros", "History of the Comoros", "History of the Comoros (1978–2001)", "Politics of the Comoros", "Constitution of '
         'the Comoros", "State of the Comoros", "Ali Soilih", "Ahmed Abdallah", "Said Mohamed Djohar", "Bob Denard", "Comorian Union for Progress", "1999 Comorian coup '
         'd\'état", "2008 invasion of Anjouan", "Mohamed Bacar", "Mohéli", "Demographics of the Comoros", "Flag of the Comoros" (built-in browser, through the API, S334)',
         'https://en.wikipedia.org/wiki/Comoros',
         '"On August 3, 1975, less than a month after Comoros gained independence from France, Soilih overthrew President Ahmed Abdallah and became head of a revolutionary '
         'council ... He officially became President of the revolutionary council in January 1976 replacing Said Mohamed Jaffar"; Abdallah\'s constitutional changes '
         '"abolishing the position of prime minister"; Djohar\'s presidency, the coup attempt of 1992, Denard\'s coup of 28 September 1995, "Prime minister Caambi '
         'El-Yachourtu became acting president until Djohar returned from exile in January, 1996"; Taki elected March 1996, died 6 November 1998; "Colonel Azali Assoumani '
         'seized power in a bloodless coup in April 1999 ... In May 1999, Azali decreed a constitution that gave him both executive and legislative powers"; the Union '
         'constitution approved on 23 December 2001; Azali elected 2002, 2016, 2019 and 2024 (63%); the referendum of 2018; censuses 1980 335,150, 1991 446,817, 2003 575,660, '
         '2017 758,316, official estimate 2020 897,219; area 1,659 km²; the flags of 1975, 1978, 1992, 1996 and 23 December 2001.'),
    WSK=('worldstatesmen_comoros_g15b11', 'WorldStatesmen, "Comoros" (Comoros.html; with Anjouan and Mohéli), read 2026-11-30 (S334)', 'https://www.worldstatesmen.org/Comoros.html',
         '6 Jul 1975 independence; 13 May 1977 Comorian Republic; 13 May 1978 Denard\'s coup; 23 May 1978 Federal Islamic Republic; 28 Sep 1995 Denard\'s second coup; 3 Aug '
         '1997 – 14 Apr 2002 secession of Anjouan; 11 Aug 1997 – 1998 secession of Mohéli; 21 Jan 2002 Union of Comoros; heads of state Abdallah 6 Jul – 3 Aug 1975, Jaffar 4 '
         'Aug 1975 – 2 Jan 1976 (president of the National Council of the Revolution, then of the National Executive Council), Ali Soilihi 3 Jan 1976 – 13 May 1978 (head of '
         'state, president from Oct 1977), the Political-Military Directory (13–23 May 1978), Abdallah and Mohamed Ahmed 23 May – 25 Oct 1978 (Ahmed to 3 Oct), Abdallah 25 '
         'Oct 1978 – 26 Nov 1989, Chebani (interim) 26–27 Nov 1989, Djohar 27 Nov 1989 – 28 Sep 1995 (interim to 20 Mar 1990), Combo Ayouba 28 Sep – 2 Oct 1995, Taki and Kemal 2–5 '
         'Oct 1995, Caabi El-Yachroutu (acting) 5 Oct 1995 – 26 Jan 1996, Djohar 26 Jan – 25 Mar 1996, Taki 25 Mar 1996 – 6 Nov 1998, Massoundi (interim) 6 Nov 1998 – 30 Apr '
         '1999, Azali 30 Apr 1999 – 21 Jan 2002, Hamada Madi (acting) 21 Jan – 26 May 2002, Azali 26 May 2002 – 26 May 2006, Sambi to 26 May 2011, Dhoinine to 26 May 2016, '
         'Azali from 26 May 2016 (Moustadroine Abdou acting 13 Feb – 2 Apr 2019); prime ministers Abdillahi Mohamed 1976–1978, Salim ben Ali 22 Dec 1978 – 8 Feb 1982, Ali '
         'Mroudjae 8 Feb 1982 – 31 Dec 1984, post abolished to 1 Jan 1993, ten holders 1993–2002, post abolished 21 Jan 2002; "Political parties banned 8 Feb 1982 – 3 Aug '
         '1991", UCP "Udzima" "only legal party 8 Feb 1982–91"; RND "de facto state party Oct 1996 – Nov 1998". Anjouan: "3 Aug 1997 Secession from Comoros (State of Anjouan)", '
         '"26 Oct 1997 Referendum endorses independence with 99.47%", constitution 25 Feb 1998, "10 Mar 2002 New constitution approved by referendum, establishing Anjouan as" '
         'an autonomous island; Abdallah Ibrahim 5 Aug 1997 – 3 Aug 1999, Saïd Abeid Abderemane 3 Aug 1999 – 9 Aug 2001 (Mil; National Coordinator to 25 Nov 1999), the '
         'Presidium of the Politico-Military Committee 10–24 Aug 2001, Mohamed Bacar 24 Aug 2001 – 14 Apr 2002 (Mil), Bacar island president 14 Apr 2002 – 28 Apr 2007 and 14 '
         'Jun 2007 – 25 Mar 2008; Mohéli: "11 Aug 1997 – 1998 Secession from Comoros (Democratic Republic of Mwali)", Saïd Mohamed Soefou, prime minister Soidri Ahmed.'),
    KMX=('comoros_independent_g15b11', 'Comoros independent sources: University of Central Arkansas, Dynamic Analysis of Dispute Management project, "Comoros '
         '(1975–present)"; IPS, "Maverick Island Votes For Independence" (28 October 1997); US Department of State, Country Report on Human Rights Practices 1997 – Comoros; '
         'Political Handbook of the World 2015; news of 2026 (Reuters via ThePrint and MyJoyOnline, CIA World Leaders, French Foreign Ministry, World Bank, Rio Times) '
         '(search extracts, 2026-11-30)', 'https://uca.edu/politicalscience/dadm-project/sub-saharan-africa-region/comoros-1975-present',
         '"President Abdallah banned all existing political parties and established the Comorian Union for Progress ... in February 1982"; "A new constitution was approved in '
         'a referendum on June 7, 1992"; "President Djohar was deposed in a rebellion led by Robert Denard on September 28, 1995" (UCA); "Taki suffered a humiliating setback '
         'when a special force of 300 soldiers he had despatched to crush the secession bid was repulsed by the Anjouanese separatists on Sep. 3" (IPS); "Government troops '
         'attempted to put down the movement in September but were defeated" (State Department); Azali "Chef de l\'État et du gouvernement ... depuis le 26 mai 2016, réélu le '
         '27 mars 2019 puis le 14 janvier 2024" (French Foreign Ministry); his son Nour El Fath, secretary-general of the government, given sweeping powers over the cabinet; '
         'Azali in office in November 2026.'),
    MUW=('enwiki_mauritius_g15b11', 'English Wikipedia, "Mauritius", "Mauritius (1968–1992)", "History of Mauritius", "Politics of Mauritius", "Prime Minister of Mauritius", '
         '"President of Mauritius", "Queen of Mauritius", "British Mauritius", "Dutch Mauritius", "Isle de France (Mauritius)", "2024 Mauritian general election", '
         '"Chagos Archipelago sovereignty dispute", "Demographics of Mauritius" (table), "Flag of Mauritius" (built-in browser, through the API, S334)',
         'https://en.wikipedia.org/wiki/Mauritius',
         'Independence on 12 March 1968 with the Queen as head of state, represented by the governor-general (Rennie to 27 August 1968); "Until 1982, Sir Seewoosagur Ramgoolam '
         'was prime minister ... In 1982, the coalition of Mouvement Militant Mauricien/Parti Socialiste Mauricien (MMM-PSM) came to power in a landslide electoral victory, with '
         'Sir Anerood Jugnauth QC as prime minister"; the republic from 12 March 1992; the Chagos Archipelago separated in 1965 for the BIOT and "a 2025 bilateral agreement on '
         'the recognition of its sovereignty on the islands, signed in May 2025"; "Dutch colonization started in 1638 and ended in 1710, with a brief interruption between 1658 '
         'and 1666"; the Isle de France "a French colony in the Indian Ocean from 1715 to 1810"; area 2,040 km².'),
    WSU=('worldstatesmen_mauritius_g15b11', 'WorldStatesmen, "Mauritius" (Mauritius.htm), read 2026-11-30 (S334)', 'https://www.worldstatesmen.org/Mauritius.htm',
         '7 May 1638 Dutch colony; 17 Feb 1710 abandoned by the Dutch; 27 Aug 1715 claimed for France (Île de France), under the Compagnie des Indes to 14 Jul 1767, then a crown '
         'colony; 3 Dec 1810 Port Louis surrenders, 31 Dec 1810 British colony; 12 Mar 1968 independence; 12 Mar 1992 Republic of Mauritius; the Queen 12 Mar 1968 – 11 Mar '
         '1992; governors-general Rennie 12 Mar – 27 Aug 1968, Williams 3 Sep 1968 – 27 Dec 1972, Osman 24 Dec 1972 – 31 Oct 1977, Garrioch (acting) 1 Nov 1977 – 23 Mar 1978, '
         'Burrenchobay 23 Mar 1978 – 28 Dec 1983, Ramgoolam 28 Dec 1983 – 15 Dec 1985, Moollan (acting) 15 Dec 1985 – 17 Jan 1986, Ringadoo 17 Jan 1986 – 11 Mar 1992; '
         'presidents Ringadoo 12 Mar – 1 Jul 1992, Uteem to 15 Feb 2002, Offmann 25 Feb 2002 – 1 Oct 2003, Jugnauth 7 Oct 2003 – 31 Mar 2012, Ohsan Bellepeau (acting) 31 Mar – '
         '21 Jul 2012, Purryag to 29 May 2015, Gurib-Fakim 5 Jun 2015 – 23 Mar 2018, Vyapoory (acting) 23 Mar 2018 – 26 Nov 2019, Roopun 2 Dec 2019 – 7 Dec 2024, Gokhool from 7 '
         'Dec 2024; prime ministers Ramgoolam 12 Mar 1968 – 16 Jun 1982, Jugnauth 16 Jun 1982 – 27 Dec 1995, N. Ramgoolam to 17 Sep 2000, Jugnauth to 30 Sep 2003, Bérenger to 5 '
         'Jul 2005, N. Ramgoolam to 17 Dec 2014, A. Jugnauth to 23 Jan 2017, P. Jugnauth to 13 Nov 2024, N. Ramgoolam from 13 Nov 2024.'),
    MUX=('mauritius_independent_g15b11', 'Mauritius independent sources: Reuters via ThePrint (November 2024); Prime Minister\'s Office of India (February and June 2026); '
         'Embassy of Japan, SHIMA monthly digests (January and March 2026); Chatham House (January 2026), Stratfor (14 April 2026) and the Spectator (11 April 2026) on the '
         'Chagos treaty; Rio Times (November 2026) (search extracts, 2026-11-30)', 'https://worldview.stratfor.com/situation-report/mauritius-uk-minister-confirms-treaty-ratification-chagos-islands-handover-shelved',
         'Ramgoolam appointed prime minister after the election of 10 November 2024 ("a fourth stint as prime minister"), in office in November 2026; Bérenger resigned as '
         'deputy prime minister (March 2026); the treaty of May 2025 transferring the Chagos Archipelago to Mauritius signed but its ratification "indefinitely shelved" '
         '(April 2026); riots and a curfew in October 2026.'),
    SYW=('enwiki_seychelles_g15b11', 'English Wikipedia, "Seychelles", "History of Seychelles", "Politics of Seychelles", "France-Albert René", "1977 Seychelles coup '
         'd\'état", "One-party rule in Seychelles", "United Seychelles", "2025 Seychellois general election", "Patrick Herminie", "Demographics of Seychelles" (table), "Flag of '
         'Seychelles" (built-in browser, through the API, S334)', 'https://en.wikipedia.org/wiki/Seychelles',
         'Independence on 29 June 1976 as a republic, "Sir James Mancham was sworn in as the first President, with René as Prime Minister"; the coup of 4–5 June 1977, "A '
         'Proclamation by the coup leaders on 13 June 1977, suspended the Constitution and gave the power to make laws by decree to René. Another Proclamation on 28 June 1977, '
         'revoked the Constitution"; "The 1979 constitution declared a socialist one-party state, which lasted until 1991"; "On 27 December 1991, the Constitution of Seychelles '
         'was amended to allow for the registration of political parties"; the constitution approved in June 1993 and the elections of 23–26 July 1993; the islands of '
         'Aldabra, Farquhar and Desroches returned from the BIOT at independence; "The islands were claimed by France in 1756 ... first settlers ... 27 August 1770"; Captain '
         'Beaver "took possession of Seychelles as a permanent colony of Britain" on 23 April 1811; area 457 km²; flags 1976, 1977 and 8 January 1996.'),
    WSY=('worldstatesmen_seychelles_g15b11', 'WorldStatesmen, "Seychelles" (Seychelles.html), read 2026-11-30 (S334)', 'https://www.worldstatesmen.org/Seychelles.html',
         '1 Nov 1756 annexed by France; 27 Aug 1770 first settlers; commandants subordinated to Île de France; 2 Jun 1811 British possession (part of Mauritius); 15 Oct 1814 '
         'Treaty of Paris; 9 Nov 1903 Colony of Seychelles (separation from Mauritius); 8 Nov 1965 – 28 Jun 1976 Aldabra, Farquhar and Desroches in the BIOT; 29 Jun 1976 '
         'independence (Republic of Seychelles); presidents Mancham 29 Jun 1976 – 5 Jun 1977 (SDP), René 5 Jun 1977 – 14 Apr 2004 (SPUP; 1978 SPPF), Michel 14 Apr 2004 – 16 '
         'Oct 2016, Faure 16 Oct 2016 – 26 Oct 2020, Ramkalawan 26 Oct 2020 – 26 Oct 2025, Herminie from 26 Oct 2025 (US); prime minister René 29 Jun 1976 – 5 Jun 1977, then '
         '"Post abolished"; SPPF "26 Mar 1979 – 30 Dec 1991 only legal party".'),
    SYX=('seychelles_independent_g15b11', 'Seychelles independent sources: University of Central Arkansas, Dynamic Analysis of Dispute Management project, "Seychelles '
         '(1976–present)"; Encyclopaedia Universalis, "Seychelles: la république socialiste (1977–1993)"; Commonwealth Secretariat observer reports; Electoral Commission of '
         'Seychelles history; ACE project; State House, Seychelles (2026) (search extracts, 2026-11-30)', 'https://uca.edu/politicalscience/dadm-project/sub-saharan-africa-region/seychelles-1976-present',
         '"President James Mancham and Prime Minister France-Albert René formed a coalition government"; "A new constitution was approved in a referendum on March 26, 1979, and '
         'the constitution went into effect on June 5, 1979 ... France-Albert René of the SPPF was elected president without opposition" (UCA); "La Constitution du 29 juin '
         '1976 instaure une république de type semi-présidentiel" (Universalis); "In March 1979, a new Constitution was promulgated and Seychelles officially became a '
         'one-party state" (Electoral Commission); President Herminie in office in November 2026.'),
    ANW=('enwiki_anjouan_g15b11', 'English Wikipedia, "State of Anjouan", "Anjouan", "1997 Anjouan independence referendum", "Mohamed Bacar", "Mohéli" (built-in browser, '
         'through the API, S334)', 'https://en.wikipedia.org/wiki/State_of_Anjouan',
         '"On 3 August 1997, separatist leaders on Anjouan unilaterally declared the island\'s independence as the State of Anjouan. Foundi Abdallah Ibrahim became president, and '
         'a provisional government was established"; the referendum of 26 October 1997; "Anjouan adopted its own constitution in February 1998, established executive and '
         'legislative bodies, and maintained local security forces"; Abeid\'s seizure of power (1999), Bacar\'s coup of 9 August 2001, "on 14 April 2002, he officially became '
         'the president of Anjouan"; "Anjouan formally rejoined the Comoros in 2002 under this arrangement, electing its own island president"; after 2007 Bacar "refused to '
         'step down at the end of his term ... organized an unsanctioned election and asserted independence"; the African Union\'s invasion of 25 March 2008; "On 11 August '
         '1997, Mohéli seceded ... Mohéli rejoined Comoros in 1998"; area of Anjouan 424 km², population about 277,500 (2006).'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
CLIO = 'cliopatria'

# ------------------------------------------------------------------ vocabulary terms (6 Wikidata requests)
d.add_term('languages', source=MZW, id='lang.makhuwa', en='Makhuwa', zh='马库阿语', parent='lang.bantu', note_en='The Bantu language of northern Mozambique, the largest first language of the country',
           note_zh='莫桑比克北部之班图语言，该国第一语言人数最多者', level='language', iso639_3='vmw')
d.request_wikidata('languages', 'lang.makhuwa', 'Makhuwa language')
d.add_term('languages', source=MUW, id='lang.mauritian_creole', en='Mauritian Creole', zh='毛里求斯克里奥尔语', parent='lang.romance', note_en='The French-based creole (Kreol Morisien), the lingua franca of Mauritius',
           note_zh='以法语为基础之克里奥尔语（Kreol Morisien），毛里求斯之通用语', level='language', iso639_3='mfe')
d.request_wikidata('languages', 'lang.mauritian_creole', 'Mauritian Creole')
d.add_term('ethnic_groups', source=MWW, id='eth.lomwe', en='Lomwe', zh='洛姆韦', parent='eth.bantu', note_en='The Lomwe of southern Malawi and the Mozambican border, the largest group in Malawi\'s south', note_zh='马拉维南部及莫桑比克边境之洛姆韦人', level='people')
d.request_wikidata('ethnic_groups', 'eth.lomwe', 'Lomwe people')
d.add_term('ethnic_groups', source=MWW, id='eth.yao_east_africa', en='Yao', zh='尧', parent='eth.bantu', note_en='The Yao (Wayao) of southern Malawi, northern Mozambique and southern Tanzania, mostly Muslim', note_zh='马拉维南部、莫桑比克北部与坦桑尼亚南部之尧人，多为穆斯林', level='people')
d.request_wikidata('ethnic_groups', 'eth.yao_east_africa', 'Yao people (East Africa)')
d.add_term('ethnic_groups', source=MUW, id='eth.mauritian_creole', en='Mauritian Creoles', zh='毛里求斯克里奥尔人', parent='eth.romance_peoples', note_en='Mauritians of African and Malagasy descent (the "general population" with the Franco-Mauritians)',
           note_zh='非洲与马达加斯加裔毛里求斯人（与法裔毛里求斯人同属“一般人口”）', level='people')
d.request_wikidata('ethnic_groups', 'eth.mauritian_creole', 'Mauritian Creoles')
d.add_term('places', source=MWW, id='place.zomba', en='Zomba', zh='松巴', note_en='The capital of Nyasaland and of Malawi to 1975', note_zh='尼亚萨兰与马拉维至1975年之首都', modern_en='Zomba', modern_zh='松巴', country='MWI')
d.request_wikidata('places', 'place.zomba', 'Zomba, Malawi')

SRC = {MWR: X2(W, MWW, WSM, MWX), MWI: X2(W, MWW, WSM, MWX), PRM: X2(W, MZW, WSZ, MZX), MOZ: X2(W, MZW, WSZ, MZX), COM: X2(W, KMW, WSK, KMX),
       MUR: X2(W, MUW, WSU, MUX), MUS: X2(W, MUW, WSU, MUX), SYC: X2(W, SYW, WSY, SYX)}
ANSRC = X2(W, ANW, WSK, KMX)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [MWR, MWI, PRM, MOZ, COM, MUR, MUS, SYC]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)

d.set_polity(MWR, source=SRC[MWR], enwiki='', wikidata='')
SP(MWR, 1, 1964, 1966, XA, XA, CT,
   'Malawi as a Commonwealth realm, from independence (6 July 1964), when the Nyasaland Protectorate ended (A0753), to the republic (6 July 1966, R1): the Queen as head '
   'of state (Queen of Malawi from 31 July 1964), represented by Governor-General Sir Glyn Jones, with Hastings Banda as prime minister and the Malawi Congress Party '
   'holding all but three seats. The stored start is independence (no other start is claimed). The cabinet crisis of August–September 1964 and Chipembere\'s rising '
   '(1965). Ends with the republican constitution; the realm did not continue, so no later end is recorded. The article "Malawi" covers the whole state and is set on the '
   'republic only (S312a).',
   '马拉维作为英联邦王国，自独立（1964年7月6日）尼亚萨兰保护地结束（A0753）起，至共和（1966年7月6日，R1）：女王为国家元首（1964年7月31日起称马拉维女王），由总督格林·琼斯爵士代表，'
   '海斯廷斯·班达任总理，马拉维大会党囊括除三席外之全部议席。所存起始即独立（未有其他起始）。1964年8—9月之内阁危机与奇彭贝雷起事（1965年）。止于共和宪法；王国未延续，故不另记其后之终止。'
   '英文维基“Malawi”条目涵盖整个国家，仅设于共和国（S312a）。')
d.set_polity(MWI, source=SRC[MWI], enwiki='Malawi', wikidata='Q1020')
SP(MWI, 1, 1966, '', XA, '', CT,
   'The Republic of Malawi proclaimed on 6 July 1966 (R1), Banda its president under a constitution that made the Malawi Congress Party the only legal party. The stored '
   'start is the republic (no earlier start is claimed). Phases follow the government type and the presidencies (A.3; D2 a): Banda\'s one-party state (president for life '
   'from 1971); the transition after the referendum of 14 June 1993; Muluzi\'s presidency under the provisional constitution of 1994 and the constitution of 1995; the '
   'presidencies of Bingu wa Mutharika and Joyce Banda; Peter Mutharika\'s first term; Chakwera\'s presidency after the annulled election of 2019; and Mutharika\'s return in '
   'October 2025. The state continues, so no end is recorded.',
   '马拉维共和国于1966年7月6日宣布成立（R1），班达依以马拉维大会党为唯一合法政党之宪法任总统。所存起始即共和（未有更早之起始）。阶段依政体与总统任期划分（A.3；D2 a）：班达之一党制国家'
   '（1971年起为终身总统）；1993年6月14日公投后之过渡；穆卢齐依1994年临时宪法与1995年宪法之总统任期；宾古·瓦·穆塔里卡与乔伊丝·班达之总统任期；彼得·穆塔里卡之首个任期；2019年选举被'
   '宣告无效后查克维拉之总统任期；以及穆塔里卡于2025年10月复任。国家延续，故未记终止。')
d.set_polity(PRM, source=SRC[PRM], enwiki='People\'s Republic of Mozambique', wikidata='Q617078')
SP(PRM, 1, 1975, 1990, XA, XA, CT,
   'The People\'s Republic of Mozambique from independence (25 June 1975), when Portuguese rule ended (A0747), under FRELIMO and Samora Machel. The stored start is '
   'independence (no other start is claimed: the transitional government of September 1974 – June 1975 was Portuguese). Phases (D2 a): the FRELIMO one-party state of '
   'independence; the Marxist-Leninist vanguard party from the Third Congress (February 1977) and the civil war with RENAMO; Chissano\'s reforms after Machel\'s death '
   '(1986). Ends with the constitution of 30 November 1990, which made the state a multiparty Republic of Mozambique under the same FRELIMO government (P01301, v1.14); the '
   'People\'s Republic did not continue, so no later end is recorded.',
   '莫桑比克人民共和国，自独立（1975年6月25日）葡萄牙统治结束（A0747）起，由莫桑比克解放阵线与萨莫拉·马谢尔治理。所存起始即独立（未有其他起始：1974年9月—1975年6月之过渡政府属葡萄牙）。'
   '阶段（D2 a）：独立时之莫解阵一党制国家；自第三次代表大会（1977年2月）起之马克思列宁主义先锋党与对莫抵运之内战；马谢尔卒（1986年）后希萨诺之改革。止于1990年11月30日宪法，该宪法使国家成为'
   '同一莫解阵政府下之多党制莫桑比克共和国（P01301，v1.14）；人民共和国未延续，故不另记其后之终止。')
d.set_polity(MOZ, source=SRC[MOZ], enwiki='Mozambique', wikidata='Q1029')
SP(MOZ, 1, 1990, '', XA, '', CT,
   'The Republic of Mozambique under the multiparty constitution of 30 November 1990 (v1.14), Joaquim Chissano president. The stored start is the constitution (no earlier '
   'start is claimed). Phases follow the presidencies under a president who heads the government and appoints the prime minister (D1 a): Chissano\'s years with the Rome '
   'peace accords of 4 October 1992, ONUMOZ and the elections of 1994 and 1999; Guebuza\'s presidency and the RENAMO insurgency of 2013–2014; Nyusi\'s presidency and the '
   'Islamist insurgency in Cabo Delgado from 2017; Chapo\'s presidency after the disputed election and the protests of 2024–2025. The state continues, so no end is recorded.',
   '依1990年11月30日多党宪法之莫桑比克共和国（v1.14），若阿金·希萨诺任总统。所存起始即该宪法（未有更早之起始）。阶段依总统任期划分，总统领导政府并任命总理（D1 a）：希萨诺时期之1992年10月4日'
   '罗马和平协议、联合国莫桑比克行动及1994与1999年选举；格布扎之总统任期与2013—2014年莫抵运叛乱；纽西之总统任期与2017年起德尔加杜角省之伊斯兰叛乱；2024—2025年有争议之选举与抗议后'
   '查波之总统任期。国家延续，故未记终止。')
d.set_polity(COM, source=SRC[COM], enwiki='Comoros', wikidata='Q970')
SP(COM, 1, 1975, '', XA, '', CT,
   'The Comoros from the unilateral declaration of independence by the Chamber of Deputies (6 July 1975), when French rule over Grande Comore, Anjouan and Mohéli ended '
   '(A0749); Mayotte stayed French and is claimed. The stored start is the declaration (no other start is claimed). Phases follow the regimes (A.3; D1 a, D2 a, D3 a): '
   'Abdallah\'s government of independence; Ali Soilih\'s revolution after the coup of 3 August 1975; the Politico-Military Directorate after Denard\'s coup of 13 May 1978; '
   'the Federal Islamic Republic under Abdallah; the Udzima one-party state from February 1982; Djohar\'s presidency and the constitution of 1992; Denard\'s second coup and '
   'the interim (1995–1996); Taki\'s presidency and the secessions of Anjouan and Mohéli (1997); Azali\'s military government from 30 April 1999 and the Fomboni '
   'agreement; and the Union of the Comoros under the constitution of 2001: Azali\'s first Union presidency, the rotating presidencies of Sambi and Dhoinine with the '
   'invasion of Anjouan (2008), and Azali\'s return in 2016. The State of Anjouan (1997–2002) is P02370 (D4 a). The state continues, so no end is recorded.',
   '科摩罗，自众议院单方面宣布独立（1975年7月6日）法国对大科摩罗、昂儒昂与莫埃利之统治结束（A0749）起；马约特仍属法国，为科摩罗所主张。所存起始即独立宣言（未有其他起始）。阶段依政权划分'
   '（A.3；D1 a、D2 a、D3 a）：阿卜杜拉之独立政府；1975年8月3日政变后阿里·苏瓦利赫之革命；1978年5月13日德纳尔政变后之政治军事督政府；阿卜杜拉治下之伊斯兰联邦共和国；1982年2月起之“团结”'
   '一党制国家；乔哈尔之总统任期与1992年宪法；德纳尔第二次政变与过渡（1995—1996年）；塔基之总统任期与昂儒昂、莫埃利之分离（1997年）；1999年4月30日起阿扎利之军政府与丰博尼协议；以及依2001年'
   '宪法之科摩罗联盟：阿扎利首个联盟总统任期，桑比与杜瓦尼内之轮任总统任期及入侵昂儒昂（2008年），阿扎利于2016年复任。昂儒昂国（1997—2002年）为P02370（D4 a）。国家延续，故未记终止。')
d.set_polity(MUR, source=SRC[MUR], enwiki='Mauritius (1968–1992)', wikidata='Q14759030')
SP(MUR, 1, 1968, 1992, XA, XA, CT,
   'Mauritius as a Commonwealth realm, from independence (12 March 1968), when British Mauritius ended (A0774), to the republic (12 March 1992, R1): the Queen as head of '
   'state, represented by the governor-general, with Sir Seewoosagur Ramgoolam and then Anerood Jugnauth as prime minister, Rodrigues and the outer islands included and '
   'the Chagos Archipelago claimed. The stored start is independence (no other start is claimed). Ends with the republic; the realm did not continue, so no later end is recorded.',
   '毛里求斯作为英联邦王国，自独立（1968年3月12日）英属毛里求斯结束（A0774）起，至共和（1992年3月12日，R1）：女王为国家元首，由总督代表，西沃萨古尔·拉姆古兰爵士及其后阿内罗德·贾格纳特'
   '任总理，含罗德里格斯与外岛，并主张查戈斯群岛。所存起始即独立（未有其他起始）。止于共和；王国未延续，故不另记其后之终止。')
d.set_polity(MUS, source=SRC[MUS], enwiki='Mauritius', wikidata='Q1027')
SP(MUS, 1, 1992, '', XA, '', CT,
   'The Republic of Mauritius from 12 March 1992 (R1), a parliamentary republic with a president elected by the National Assembly and a prime minister responsible to it. '
   'The stored start is the republic (no earlier start is claimed). Phases follow the governing alliances (A.3): the alternations of 1992–2005 (Jugnauth, Navin Ramgoolam, '
   'Jugnauth and Bérenger); Ramgoolam\'s Labour governments of 2005–2014; the MSM governments of the two Jugnauths (2014–2024); and Ramgoolam\'s Alliance du Changement from '
   'November 2024, with the treaty on the Chagos Archipelago signed in May 2025 and its ratification by Britain shelved in 2026. The state continues, so no end is recorded.',
   '毛里求斯共和国，自1992年3月12日起（R1），为议会共和国，总统由国民议会选举，总理对其负责。所存起始即共和（未有更早之起始）。阶段依执政联盟划分（A.3）：1992—2005年之轮替（贾格纳特、'
   '纳文·拉姆古兰、贾格纳特与贝朗热）；2005—2014年拉姆古兰之工党政府；2014—2024年两位贾格纳特之社会主义战斗运动政府；以及2024年11月起拉姆古兰之“变革联盟”，查戈斯群岛条约于2025年5月签署，'
   '英国于2026年搁置批准。国家延续，故未记终止。')
d.set_polity(SYC, source=SRC[SYC], enwiki='Seychelles', wikidata='Q1042')
SP(SYC, 1, 1976, '', XA, '', CT,
   'The Republic of Seychelles from independence (29 June 1976), when British rule ended (A0775), with Aldabra, Farquhar and Desroches returned from the British Indian '
   'Ocean Territory. The stored start is independence (no other start is claimed). Phases follow the government type (A.3; D1 a, D2 a): Mancham\'s coalition with René as '
   'prime minister; René\'s rule by decree after the coup of 5 June 1977; the SPPF one-party state under the constitution of March 1979; the multiparty republic from the '
   'amendment of 27 December 1991 and the constitution of 1993 under the SPPF and its successors (René, Michel, Faure); Ramkalawan\'s presidency after the first opposition '
   'victory (2020); and Herminie\'s from October 2025. The state continues, so no end is recorded.',
   '塞舌尔共和国，自独立（1976年6月29日）英国统治结束（A0775）起，阿尔达布拉、法夸尔与德罗什群岛自英属印度洋领地归还。所存起始即独立（未有其他起始）。阶段依政体划分（A.3；D1 a、D2 a）：'
   '曼卡姆与勒内（任总理）之联合政府；1977年6月5日政变后勒内之法令统治；1979年3月宪法下之塞舌尔人民进步阵线一党制国家；自1991年12月27日修宪与1993年宪法起，人民进步阵线及其后继者'
   '（勒内、米歇尔、富尔）治下之多党共和国；反对派首次获胜（2020年）后拉姆卡拉旺之总统任期；以及2025年10月起埃尔米尼之总统任期。国家延续，故未记终止。')

PH = {}
PH[MWR] = d.rephase(MWR, [
    P(1964, 1966, 'Banda\'s realm', '班达之王国时期',
      'From independence (6 July 1964): Banda\'s government with the MCP dominant, the cabinet crisis in which Banda dismissed Chiume, Chirwa and other ministers (September '
      '1964), Chipembere\'s failed rising (February 1965), until the republic (6 July 1966).', '自独立（1964年7月6日）起：马拉维大会党居主导之班达政府，班达罢免奇乌梅、奇尔瓦等部长之内阁危机'
      '（1964年9月），奇彭贝雷起事失败（1965年2月），至共和（1966年7月6日）止。', short=('the two years of the realm', '王国之两年'))],
    source=SRC[MWR], reason='S334: one phase (the realm)')
PH[MWI] = d.rephase(MWI, [
    P(1966, 1993, 'Banda\'s one-party state', '班达之一党制国家',
      'From the republic (6 July 1966), the MCP the only legal party (D2 a): Chisiza\'s raid (1967), Banda president for life (1971), the Young Pioneers and the detentions, '
      'the move of the capital from Zomba to Lilongwe (1975), relations with South Africa, the Mwanza killings of 1983, the Catholic bishops\' letter (March 1992) and the '
      'donors\' aid freeze, until the referendum on multiparty democracy (14 June 1993).', '自共和（1966年7月6日）起，马拉维大会党为唯一合法政党（D2 a）：奇西扎之袭击（1967年），班达为终身'
      '总统（1971年），青年先锋队与拘押，首都自松巴迁至利隆圭（1975年），与南非之关系，1983年姆万扎杀戮，天主教主教牧函（1992年3月）与捐助国冻结援助，至多党民主公投（1993年6月14日）止。'),
    P(1993, 1994, 'The transition to multiparty rule', '向多党制过渡',
      'From the referendum of 14 June 1993, in which 63% voted for multiparty democracy: the constitution amended to allow parties, the National Consultative Council, '
      'Banda\'s illness and the Presidential Council (October–December 1993), the disarming of the Young Pioneers by the army (December 1993), until Muluzi\'s inauguration '
      'after the elections of 17 May 1994 (21 May 1994).', '自1993年6月14日公投（63%赞成多党民主）起：修宪允许政党，全国协商委员会，班达患病与总统委员会（1993年10—12月），军队解除青年先锋队'
      '武装（1993年12月），至1994年5月17日选举后穆卢齐就职（1994年5月21日）止。', short=('the year of the transition', '过渡之一年')),
    P(1994, 2004, 'Muluzi\'s presidency', '穆卢齐之总统任期',
      'From the inauguration of Bakili Muluzi of the UDF (21 May 1994) under the provisional constitution, in force as the constitution of 1995: Banda\'s trial and '
      'acquittal (1995), the re-election of 1999, the failed third-term bill (2002) and the famine of 2002, until the inauguration of his chosen successor (24 May 2004).',
      '自联合民主阵线之巴基利·穆卢齐依临时宪法就职（1994年5月21日）起，该宪法于1995年作为正式宪法施行：班达受审获释（1995年），1999年连任，第三任期法案失败（2002年）与2002年饥荒，至其钦定'
      '继任者就职（2004年5月24日）止。'),
    P(2004, 2014, 'Bingu wa Mutharika and Joyce Banda', '宾古·瓦·穆塔里卡与乔伊丝·班达',
      'From the inauguration of Bingu wa Mutharika (24 May 2004): his break with the UDF and the founding of the DPP (2005), the fertiliser subsidy and the harvests, the '
      're-election of 2009, the protests of July 2011, his death (5 April 2012) and the succession of Vice-President Joyce Banda of the People\'s Party (7 April 2012), the '
      '"Cashgate" scandal (2013), until Peter Mutharika\'s inauguration (31 May 2014).', '自宾古·瓦·穆塔里卡就职（2004年5月24日）起：与联合民主阵线决裂并创立民主进步党（2005年），化肥补贴与丰收，'
      '2009年连任，2011年7月抗议，其卒（2012年4月5日）与人民党之副总统乔伊丝·班达继任（2012年4月7日），“现金门”丑闻（2013年），至彼得·穆塔里卡就职（2014年5月31日）止。'),
    P(2014, 2020, 'Peter Mutharika\'s first presidency', '彼得·穆塔里卡之首个总统任期',
      'From the inauguration of Peter Mutharika of the DPP (31 May 2014): the floods of 2015, the disputed election of May 2019 and the protests against it, the annulment by '
      'the Constitutional Court (3 February 2020, upheld 8 May 2020), until his defeat in the re-run (23 June 2020) and Chakwera\'s inauguration (28 June 2020).',
      '自民主进步党之彼得·穆塔里卡就职（2014年5月31日）起：2015年洪灾，2019年5月有争议之选举及其抗议，宪法法院宣告其无效（2020年2月3日，5月8日维持），至其于重选中落败（2020年6月23日）'
      '与查克维拉就职（2020年6月28日）止。', short=('six years of the first DPP term', '民主进步党首个任期之六年')),
    P(2020, 2025, 'Chakwera\'s presidency', '查克维拉之总统任期',
      'From the inauguration of Lazarus Chakwera of the MCP and the Tonse Alliance (28 June 2020): the cholera epidemic (2022–2023), Cyclone Freddy (2023), the death of '
      'Vice-President Chilima in an air crash (June 2024), inflation and fuel shortages, until his defeat in the election of 16 September 2025 and Mutharika\'s inauguration '
      '(4 October 2025).', '自马拉维大会党与“通塞联盟”之拉扎勒斯·查克维拉就职（2020年6月28日）起：霍乱疫情（2022—2023年），气旋“弗雷迪”（2023年），副总统奇利马空难身亡（2024年6月），通胀与燃油短缺，'
      '至其于2025年9月16日选举中落败与穆塔里卡就职（2025年10月4日）止。', short=('five years of the MCP\'s return', '马拉维大会党重新执政之五年')),
    P(2025, '', 'Peter Mutharika\'s second presidency', '彼得·穆塔里卡之第二个总统任期',
      'From Peter Mutharika\'s return to office at 85 (4 October 2025): the economic crisis, the fuel price rises of 2026 and the talks with the IMF, the questions over his '
      'absences abroad (2026).', '自彼得·穆塔里卡以85岁复任（2025年10月4日）起：经济危机，2026年燃油涨价与国际货币基金组织谈判，对其长期出国之质疑（2026年）。',
      short=('the present presidency', '现任总统任期'))],
    source=SRC[MWI], reason='S334: re-cut by government type and presidencies (A.3; D2 a)')
PH[PRM] = d.rephase(PRM, [
    P(1975, 1977, 'The FRELIMO state of independence', '独立时之莫解阵国家',
      'From independence (25 June 1975), FRELIMO the only legal party under the constitution of 1975 (D2 a): the nationalisations of land, housing and schools (July 1975), the '
      'flight of most of the Portuguese settlers, the closing of the border with Rhodesia (March 1976) and the Rhodesian raids, until the Third Congress made FRELIMO a '
      'Marxist-Leninist vanguard party (3–7 February 1977).', '自独立（1975年6月25日）起，依1975年宪法莫解阵为唯一合法政党（D2 a）：土地、住房与学校国有化（1975年7月），葡萄牙定居者大多出逃，'
      '关闭与罗得西亚边界（1976年3月）及罗得西亚之袭击，至第三次代表大会使莫解阵成为马克思列宁主义先锋党（1977年2月3—7日）止。', short=('the first two years before the vanguard party', '先锋党前之两年')),
    P(1977, 1986, 'Machel\'s people\'s republic and the war', '马谢尔之人民共和国与战争',
      'From the Third Congress (February 1977) (D2 a): state farms and communal villages, the "re-education" camps, Operation Production (1983), RENAMO\'s war backed by '
      'Rhodesia and then South Africa from 1977, the drought and famine of 1983–1984, the Nkomati Accord with South Africa (16 March 1984), until Machel\'s death in the air '
      'crash at Mbuzini (19 October 1986).', '自第三次代表大会（1977年2月）起（D2 a）：国营农场与集体村，“再教育”营，“生产行动”（1983年），莫抵运于1977年起先后在罗得西亚与南非支持下之战争，'
      '1983—1984年旱灾与饥荒，与南非之《恩科马蒂协议》（1984年3月16日），至马谢尔于姆布齐尼空难身亡（1986年10月19日）止。', short=('nine years of the Marxist-Leninist state at war', '交战中之马克思列宁主义国家之九年')),
    P(1986, 1990, 'Chissano\'s reforms', '希萨诺之改革',
      'From Machel\'s death (19 October 1986) and Chissano\'s election by the Central Committee (6 November): Machungo\'s government (July 1986), the economic rehabilitation '
      'programme with the IMF (1987), the Gersony report on RENAMO\'s violence (1988), Marxism-Leninism dropped by the Fifth Congress (July 1989), the first contacts with '
      'RENAMO in Rome, until the multiparty constitution (30 November 1990).', '自马谢尔卒（1986年10月19日）与中央委员会选举希萨诺（11月6日）起：马雄戈政府（1986年7月），与国际货币基金组织之经济复兴'
      '计划（1987年），关于莫抵运暴行之格森尼报告（1988年），第五次代表大会放弃马克思列宁主义（1989年7月），与莫抵运于罗马之首次接触，至多党宪法（1990年11月30日）止。',
      short=('four years of reform before the multiparty constitution', '多党宪法前之四年改革'))],
    source=SRC[PRM], reason='S334: re-cut by government type (A.3; D2 a)')
PH[MOZ] = d.rephase(MOZ, [
    P(1990, 2005, 'Chissano\'s republic, the peace and the elections', '希萨诺之共和国、和平与选举',
      'From the constitution of 30 November 1990 (D1 a): the Rome General Peace Accords (4 October 1992), ONUMOZ and the demobilisation, the first multiparty elections '
      '(27–29 October 1994) and those of 1999 won by Chissano and FRELIMO against Dhlakama\'s RENAMO, the floods of 2000, the constitution of 2004, until Guebuza\'s '
      'inauguration (2 February 2005).', '自1990年11月30日宪法起（D1 a）：罗马全面和平协议（1992年10月4日），联合国莫桑比克行动与复员，首次多党选举（1994年10月27—29日）及1999年选举，希萨诺与'
      '莫解阵均胜德拉卡马之莫抵运，2000年洪灾，2004年宪法，至格布扎就职（2005年2月2日）止。'),
    P(2005, 2015, 'Guebuza\'s presidency', '格布扎之总统任期',
      'From Armando Guebuza\'s inauguration under the constitution of 2004 (2 February 2005): the bread riots of 2010, the gas discoveries in the Rovuma basin (2010–2011), '
      'RENAMO\'s return to arms (2013–2014) and the hidden-debt loans, until Nyusi\'s inauguration (15 January 2015).', '自阿曼多·格布扎依2004年宪法就职（2005年2月2日）起：2010年面包骚乱，'
      '鲁伍马盆地天然气发现（2010—2011年），莫抵运重拾武器（2013—2014年）与“隐性债务”贷款，至纽西就职（2015年1月15日）止。'),
    P(2015, 2025, 'Nyusi\'s presidency', '纽西之总统任期',
      'From Filipe Nyusi\'s inauguration (15 January 2015): the hidden-debt scandal (2016) and the IMF suspension, Cyclone Idai (2019), the Maputo peace accord with RENAMO '
      '(August 2019), the Islamist insurgency in Cabo Delgado from October 2017 and the Rwandan and SADC troops (2021), the disputed election of 9 October 2024 and the '
      'protests, until Chapo\'s inauguration (15 January 2025).', '自菲利佩·纽西就职（2015年1月15日）起：隐性债务丑闻（2016年）与国际货币基金组织暂停援助，气旋“伊代”（2019年），与莫抵运之马普托'
      '和平协议（2019年8月），2017年10月起德尔加杜角省之伊斯兰叛乱与卢旺达及南共体部队（2021年），2024年10月9日有争议之选举与抗议，至查波就职（2025年1月15日）止。'),
    P(2025, '', 'Chapo\'s presidency', '查波之总统任期',
      'From Daniel Chapo\'s inauguration amid the post-election protests (15 January 2025): his dialogue with Venâncio Mondlane, the restart of the gas project in Cabo '
      'Delgado (2026), the continuing insurgency, Mondlane\'s trial (from November 2026).', '自丹尼尔·查波于选后抗议中就职（2025年1月15日）起：与韦南西奥·蒙德拉内之对话，德尔加杜角天然气项目重启'
      '（2026年），叛乱持续，蒙德拉内受审（2026年11月起）。', short=('the present presidency', '现任总统任期'))],
    source=SRC[MOZ], reason='S334: re-cut by presidencies (the government type unchanged; D1 a)')
PH[COM] = d.rephase(COM, [
    P(1975, 1975, 'Abdallah\'s government of independence', '阿卜杜拉之独立政府',
      'From the declaration of independence (6 July 1975): Ahmed Abdallah president of the government council and head of state of the Comorian State, Mayotte refusing to '
      'follow, until the coup of 3 August 1975.', '自宣布独立（1975年7月6日）起：艾哈迈德·阿卜杜拉任政府委员会主席与科摩罗国元首，马约特拒绝追随，至1975年8月3日政变止。',
      short=('the four weeks before the coup', '政变前之四周')),
    P(1975, 1978, 'Ali Soilih\'s revolution', '阿里·苏瓦利赫之革命',
      'From the coup of 3 August 1975 by Ali Soilih with Bob Denard\'s mercenaries: the National Council of the Revolution under Said Mohamed Jaffar with Soilih as its effective '
      'ruler (D3 a), Soilih head of state from 3 January 1976, the failed landing on Mayotte, the youth militia (Moissy) and the campaign against custom and the notables, the '
      'Comorian Republic of 1977 and the referendum on his rule, until Denard\'s coup (13 May 1978).', '自阿里·苏瓦利赫借鲍勃·德纳尔之雇佣兵发动1975年8月3日政变起：赛义德·穆罕默德·贾法尔主持之全国'
      '革命委员会，苏瓦利赫为实际统治者（D3 a），1976年1月3日起苏瓦利赫任国家元首，登陆马约特失败，青年民兵（莫伊西）与反传统、反显贵运动，1977年之科摩罗共和国与对其统治之公投，至德纳尔政变（1978年5月13日）止。',
      short=('three years of the revolutionary regime', '革命政权之三年')),
    P(1978, 1978, 'The Politico-Military Directorate', '政治军事督政府',
      'From Denard\'s coup of 13 May 1978 and Soilih\'s killing (29 May): the directorate of Ahmed Abdallah and Mohamed Ahmed as co-presidents (23 May), with Denard\'s '
      'Presidential Guard, until the constitution of the Federal Islamic Republic approved by referendum (1 October 1978) and Abdallah\'s election as president (25 October 1978).',
      '自1978年5月13日德纳尔政变与苏瓦利赫遇害（5月29日）起：艾哈迈德·阿卜杜拉与穆罕默德·艾哈迈德为联合总统之督政府（5月23日），德纳尔之总统卫队，至公投通过伊斯兰联邦共和国宪法（1978年10月1日）'
      '与阿卜杜拉当选总统（1978年10月25日）止。', short=('the five months of the directorate', '督政府之五个月')),
    P(1978, 1982, 'The Federal Islamic Republic', '伊斯兰联邦共和国',
      'From the constitution of 1978 and Abdallah\'s election (25 October 1978), a president with a prime minister he appointed (Salim ben Ali; D1 a): Denard\'s guard and the '
      'South African link, the islands\' governors, until the parties were banned and Udzima founded (8 February 1982).', '自1978年宪法与阿卜杜拉当选（1978年10月25日）起，总统与其任命之总理'
      '（萨利姆·本·阿里；D1 a）：德纳尔之卫队与南非之联系，诸岛总督，至禁止政党并成立“团结”党（1982年2月8日）止。', short=('four years before the one-party state', '一党制前之四年')),
    P(1982, 1990, 'The Udzima one-party state', '“团结”一党制国家',
      'From the ban on parties and the founding of the Comorian Union for Progress (Udzima) as the only legal party (8 February 1982; D2 a): Ali Mroudjaé\'s government to '
      'the abolition of the premiership (December 1984), Abdallah\'s re-election unopposed (1984), the coup attempts of 1985 and 1987, Abdallah\'s assassination (26 November '
      '1989) and Djohar\'s interim presidency, until Djohar\'s election in the contested poll of March 1990 (20 March 1990).', '自禁止政党与成立科摩罗进步联盟（“团结”）为唯一合法政党'
      '（1982年2月8日；D2 a）起：阿里·姆鲁贾埃政府至废除总理职（1984年12月），阿卜杜拉无对手连任（1984年），1985与1987年政变未遂，阿卜杜拉遇刺（1989年11月26日）与乔哈尔之临时总统任期，'
      '至乔哈尔于1990年3月有竞争之选举中当选（1990年3月20日）止。', short=('eight years of single-party rule', '八年一党统治')),
    P(1990, 1995, 'Djohar\'s presidency', '乔哈尔之总统任期',
      'From Said Mohamed Djohar\'s election (20 March 1990): the parties legal again (1991), the impeachment attempt (1991), the constitution of 7 June 1992 restoring a '
      'prime minister appointed by the president (D1 a), the coup attempt of September 1992, a succession of governments, until Denard\'s coup (28 September 1995).',
      '自赛义德·穆罕默德·乔哈尔当选（1990年3月20日）起：政党重新合法（1991年），弹劾企图（1991年），1992年6月7日宪法恢复由总统任命之总理（D1 a），1992年9月政变未遂，政府更迭频仍，'
      '至德纳尔政变（1995年9月28日）止。', short=('five years of a contested presidency', '受争议之总统任期之五年')),
    P(1995, 1996, 'Denard\'s coup and the interim', '德纳尔政变与过渡',
      'From Denard\'s coup of 28 September 1995 and the Transitional Military Committee: the French intervention (Operation Azalée, 4 October 1995), Djohar taken to Réunion, '
      'Caabi El-Yachroutu acting president, Djohar\'s return with reduced powers (26 January 1996), until Taki\'s inauguration after the elections of March 1996 (25 March 1996).',
      '自1995年9月28日德纳尔政变与过渡军事委员会起：法国干预（“杜鹃花行动”，1995年10月4日），乔哈尔被送往留尼汪，卡阿比·埃尔—亚赫鲁图代理总统，乔哈尔以受限之权力返国（1996年1月26日），'
      '至1996年3月选举后塔基就职（1996年3月25日）止。', short=('the six months of the interim', '过渡之六个月')),
    P(1996, 1999, 'Taki\'s presidency and the secessions', '塔基之总统任期与分离',
      'From Mohamed Taki Abdoulkarim\'s inauguration (25 March 1996): the constitution of October 1996 with the RND as the state party, the hijacked airliner\'s crash at '
      'Grande Comore (November 1996), the secessions of Anjouan (3 August 1997; P02370) and Mohéli (11 August 1997), the failed landing on Anjouan (3 September 1997), Taki\'s '
      'death (6 November 1998) and Massounde\'s interim, until Azali\'s coup (30 April 1999).', '自穆罕默德·塔基·阿卜杜勒卡里姆就职（1996年3月25日）起：1996年10月宪法与以全国发展联盟为国家党，'
      '被劫客机坠毁于大科摩罗（1996年11月），昂儒昂（1997年8月3日；P02370）与莫埃利（1997年8月11日）分离，登陆昂儒昂失败（1997年9月3日），塔基卒（1998年11月6日）与马松德之临时任期，'
      '至阿扎利政变（1999年4月30日）止。', short=('three years of the secession crisis', '分离危机之三年')),
    P(1999, 2002, 'Azali\'s military government', '阿扎利之军政府',
      'From Colonel Azali Assoumani\'s coup (30 April 1999), the constitution suspended and Azali holding executive and legislative power by decree, Grande Comore and (from '
      '1998) Mohéli under the central government: civilian prime ministers (Tarmidi, Madi) under him, the Fomboni agreement with Anjouan (17 February 2001), the Union '
      'constitution approved by referendum (23 December 2001), until Azali resigned to stand for election and the Union took effect (21 January 2002).',
      '自阿扎利·阿苏马尼上校政变（1999年4月30日）起，宪法中止，阿扎利以法令兼掌行政与立法权，中央政府辖大科摩罗及（1998年起）莫埃利：其下之文官总理（塔尔米迪、马迪），与昂儒昂之丰博尼协议'
      '（2001年2月17日），联盟宪法经公投通过（2001年12月23日），至阿扎利为参选辞职、联盟生效（2002年1月21日）止。', short=('the three years of the junta', '军政府之三年')),
    P(2002, 2006, 'Azali\'s first Union presidency', '阿扎利之首个联盟总统任期',
      'From the Union of the Comoros (21 January 2002), Hamada Madi acting until Azali\'s election and inauguration (26 May 2002): the autonomous island presidents (Bacar on '
      'Anjouan from April 2002), the disputes between the Union and the islands over the forces and revenue, the agreement of Beit Salam (December 2003), until the first '
      'rotation of the presidency to Anjouan (26 May 2006).', '自科摩罗联盟（2002年1月21日）起，哈马达·马迪代理至阿扎利当选并就职（2002年5月26日）：自治岛总统（巴卡尔于2002年4月起治昂儒昂），'
      '联盟与诸岛围绕军队与财政之争执，贝特萨拉姆协议（2003年12月），至总统职首次轮至昂儒昂（2006年5月26日）止。', short=('four years of the first Union presidency', '首个联盟总统任期之四年')),
    P(2006, 2016, 'The rotating presidencies of Sambi and Dhoinine', '桑比与杜瓦尼内之轮任总统任期',
      'From the inauguration of Ahmed Abdallah Mohamed Sambi of Anjouan (26 May 2006): Bacar\'s defiance on Anjouan and the African Union\'s invasion (25 March 2008), the '
      'referendum of 2009, Ikililou Dhoinine of Mohéli from 26 May 2011, the passport sales, until Azali\'s return as the candidate of Grande Comore (26 May 2016).',
      '自昂儒昂之艾哈迈德·阿卜杜拉·穆罕默德·桑比就职（2006年5月26日）起：巴卡尔于昂儒昂抗命与非洲联盟入侵（2008年3月25日），2009年公投，2011年5月26日起莫埃利之伊基利卢·杜瓦尼内，护照出售，'
      '至阿扎利作为大科摩罗候选人复任（2016年5月26日）止。'),
    P(2016, '', 'Azali\'s return', '阿扎利之复任',
      'From Azali\'s inauguration (26 May 2016): the referendum of 30 July 2018 that extended the presidency to two five-year terms and ended the rotation, the early election '
      'of 24 March 2019 and Sambi\'s imprisonment, the chairmanship of the African Union (2023–2024), the disputed re-election of 14 January 2024, the elections of 2025 swept by '
      'the CRC, and the powers given to his son Nour El Fath as secretary-general of the government.', '自阿扎利就职（2016年5月26日）起：2018年7月30日公投将总统任期延为两届五年并终止轮任，'
      '2019年3月24日提前选举与桑比入狱，任非洲联盟轮值主席（2023—2024年），2024年1月14日有争议之连任，2025年复兴科摩罗大会党包揽选举，以及赋予其子努尔·埃尔·法特（政府秘书长）之权力。')],
    source=SRC[COM], reason='S334: re-cut by government type and regimes (A.3; D1 a, D2 a, D3 a)')
PH[MUR] = d.rephase(MUR, [
    P(1968, 1982, 'Ramgoolam\'s governments', '拉姆古兰之政府',
      'From independence (12 March 1968): Ramgoolam\'s Labour Party in coalition with the PMSD from 1969, the rise of the MMM and the state of emergency of 1971 with the '
      'elections postponed to 1976, the export processing zone (1970) and the sugar boom, until the MMM–PSM landslide of 11 June 1982 and Jugnauth\'s government (16 June 1982).',
      '自独立（1968年3月12日）起：拉姆古兰之工党自1969年与毛里求斯社会民主党联合执政，毛里求斯战斗党兴起与1971年紧急状态（选举推迟至1976年），出口加工区（1970年）与糖业繁荣，'
      '至1982年6月11日毛里求斯战斗党—毛里求斯社会党大胜与贾格纳特组阁（1982年6月16日）止。'),
    P(1982, 1992, 'Jugnauth\'s governments', '贾格纳特之政府',
      'From Anerood Jugnauth\'s government (16 June 1982): the split of the MMM and the founding of the MSM (1983), the textile-led growth of the "Mauritian miracle", the '
      'alliances of 1983, 1987 and 1991, until the republic (12 March 1992).', '自阿内罗德·贾格纳特组阁（1982年6月16日）起：毛里求斯战斗党分裂与社会主义战斗运动成立（1983年），纺织业带动之'
      '“毛里求斯奇迹”增长，1983、1987与1991年之联盟，至共和（1992年3月12日）止。')],
    source=SRC[MUR], reason='S334: two phases (the governments of the realm)')
PH[MUS] = d.rephase(MUS, [
    P(1992, 2005, 'The alternating governments', '轮替之政府',
      'From the republic (12 March 1992), Veerasamy Ringadoo and then Cassam Uteem president: Jugnauth\'s MSM–MMM government, Navin Ramgoolam\'s Labour–MMM victory of '
      'December 1995, the Kaya riots (February 1999), the MSM–MMM return of September 2000 with the premiership passed from Jugnauth to Paul Bérenger (30 September 2003), '
      'until Labour\'s victory of 3 July 2005.', '自共和（1992年3月12日）起，维拉萨米·林加杜及其后卡萨姆·乌提姆任总统：贾格纳特之社会主义战斗运动—战斗党政府，1995年12月纳文·拉姆古兰之工党—战斗党'
      '胜选，卡亚骚乱（1999年2月），2000年9月社会主义战斗运动—战斗党重新执政，总理职由贾格纳特移交保罗·贝朗热（2003年9月30日），至2005年7月3日工党胜选止。'),
    P(2005, 2014, 'Ramgoolam\'s Labour governments', '拉姆古兰之工党政府',
      'From Navin Ramgoolam\'s second government (5 July 2005): the end of the sugar protocol and the textile quotas, the diversification into finance and tourism, the '
      'Chagos case at the UN Law of the Sea tribunal (2010–2015), the president\'s resignation (Jugnauth, March 2012), until the MSM-led alliance\'s victory of 10 December 2014.',
      '自纳文·拉姆古兰第二届政府（2005年7月5日）起：糖议定书与纺织配额终结，向金融与旅游业多元化，查戈斯案提交国际海洋法法庭（2010—2015年），总统辞职（贾格纳特，2012年3月），'
      '至2014年12月10日社会主义战斗运动所领联盟胜选止。', short=('nine years of Labour government', '工党执政之九年')),
    P(2014, 2024, 'The Jugnauths\' MSM governments', '两位贾格纳特之社会主义战斗运动政府',
      'From Anerood Jugnauth\'s third government (17 December 2014) and his son Pravind\'s succession (23 January 2017): the ICJ\'s advisory opinion on the Chagos (25 February '
      '2019), the re-election of November 2019, the Wakashio oil spill (2020) and COVID-19, until the Alliance du Changement\'s landslide of 10 November 2024.',
      '自阿内罗德·贾格纳特第三届政府（2014年12月17日）及其子普拉温德继任（2017年1月23日）起：国际法院关于查戈斯之咨询意见（2019年2月25日），2019年11月连任，“若潮”号漏油（2020年）与'
      '新冠疫情，至2024年11月10日“变革联盟”大胜止。'),
    P(2024, '', 'Ramgoolam\'s Alliance du Changement', '拉姆古兰之“变革联盟”',
      'From Navin Ramgoolam\'s fourth government (13 November 2024), the alliance holding 60 of the 62 elected seats, President Gokhool from December 2024: the audit of the '
      'public finances, the Chagos treaty signed with Britain (22 May 2025) and its ratification shelved (April 2026), Bérenger\'s resignation as deputy prime minister (March '
      '2026), the riots and curfew of October 2026.', '自纳文·拉姆古兰第四届政府（2024年11月13日）起，联盟占62个民选议席中之60席，2024年12月起戈库尔任总统：公共财政审计，与英国签署查戈斯条约'
      '（2025年5月22日）及其批准遭搁置（2026年4月），贝朗热辞去副总理（2026年3月），2026年10月之骚乱与宵禁。', short=('the present government', '现政府'))],
    source=SRC[MUS], reason='S334: re-cut by governing alliances (the government type unchanged)')
PH[SYC] = d.rephase(SYC, [
    P(1976, 1977, 'Mancham\'s coalition', '曼卡姆之联合政府',
      'From independence (29 June 1976): the coalition of Mancham\'s SDP and René\'s SPUP under a constitution with an executive president and a prime minister he appointed '
      '(D1 a), the tourist boom, until the coup of 4–5 June 1977 while Mancham was in London.', '自独立（1976年6月29日）起：曼卡姆之塞舌尔民主党与勒内之塞舌尔人民联合党依宪法组成联合政府，'
      '行政总统任命总理（D1 a），旅游业繁荣，至曼卡姆在伦敦期间之1977年6月4—5日政变止。', short=('the year of the coalition', '联合政府之一年')),
    P(1977, 1979, 'René\'s rule by decree', '勒内之法令统治',
      'From the coup of 5 June 1977 that made René president: the constitution suspended (13 June) and revoked (28 June 1977), the assembly abolished and laws made by decree, '
      'the SPUP renamed the SPPF (1978), until the one-party constitution approved by referendum (26 March 1979).', '自1977年6月5日政变勒内任总统起：宪法中止（6月13日）并废除（1977年6月28日），'
      '议会废除，以法令立法，塞舌尔人民联合党改称人民进步阵线（1978年），至公投通过一党制宪法（1979年3月26日）止。', short=('two years of rule by decree', '两年法令统治')),
    P(1979, 1991, 'The SPPF one-party state', '人民进步阵线一党制国家',
      'From the constitution approved on 26 March 1979, the SPPF the only legal party (D2 a): René elected unopposed in 1979, 1984 and 1989, the student protests and the '
      'Tanzanian troops (1979), the mercenary coup attempt of Mike Hoare (November 1981), the army mutiny (1982), the Berlouis plot (1986), until the amendment allowing '
      'parties (27 December 1991).', '自1979年3月26日通过之宪法起，人民进步阵线为唯一合法政党（D2 a）：勒内于1979、1984与1989年无对手当选，学生抗议与坦桑尼亚部队（1979年），迈克·霍尔之雇佣兵'
      '政变未遂（1981年11月），军队兵变（1982年），贝尔卢伊斯密谋（1986年），至允许政党之修宪（1991年12月27日）止。'),
    P(1991, 2020, 'The multiparty republic under the SPPF', '人民进步阵线治下之多党共和国',
      'From the amendment of 27 December 1991: Mancham\'s return (1992), the constitution approved by referendum (June 1993) and René\'s election (July 1993), the new flag '
      '(1996), René\'s handover to James Michel (14 April 2004), the party renamed Parti Lepep (2009) and United Seychelles (2018), the debt crisis and the IMF programme '
      '(2008), Danny Faure\'s presidency facing the opposition majority of 2016, until Ramkalawan\'s victory (26 October 2020).', '自1991年12月27日修宪起：曼卡姆回国（1992年），宪法经公投通过'
      '（1993年6月）与勒内当选（1993年7月），新国旗（1996年），勒内移交詹姆斯·米歇尔（2004年4月14日），该党改称人民党（2009年）与联合塞舌尔（2018年），债务危机与国际货币基金组织计划（2008年），'
      '丹尼·富尔面对2016年反对派多数之总统任期，至拉姆卡拉旺胜选（2020年10月26日）止。'),
    P(2020, 2025, 'Ramkalawan\'s presidency', '拉姆卡拉旺之总统任期',
      'From the inauguration of Wavel Ramkalawan of the LDS (26 October 2020), the first opposition victory since independence: COVID-19 and the tourism slump, the trials '
      'over the coup of 1977, until his defeat in the run-off of October 2025 and Herminie\'s inauguration (26 October 2025).', '自塞舌尔民主联盟之瓦维尔·拉姆卡拉旺就职（2020年10月26日）起，'
      '独立以来反对派首次胜选：新冠疫情与旅游业萧条，有关1977年政变之审判，至其于2025年10月决选中落败与埃尔米尼就职（2025年10月26日）止。', short=('five years of the first opposition presidency', '首个反对派总统任期之五年')),
    P(2025, '', 'Herminie\'s presidency', '埃尔米尼之总统任期',
      'From the inauguration of Patrick Herminie of United Seychelles (26 October 2025): the fiftieth anniversary of independence (29 June 2026) and the housing and land '
      'reclamation programmes.', '自联合塞舌尔之帕特里克·埃尔米尼就职（2025年10月26日）起：独立五十周年（2026年6月29日）与住房及填海计划。', short=('the present presidency', '现任总统任期'))],
    source=SRC[SYC], reason='S334: re-cut by government type and presidencies (A.3; D1 a, D2 a)')

# --- the State of Anjouan (D4 a; S322 C078): added
ANJ = d.add_polity(fields=dict(region_id='reg.east_africa', evidence_tier='A', name_en='State of Anjouan', name_zh='昂儒昂国',
                               founder_en='Foundi Abdallah Ibrahim', founder_zh='丰迪·阿卜杜拉·易卜拉欣', present_day_codes='COM', enwiki='State of Anjouan', wikidata='Q134103536'),
    spans=[dict(start=1997, end=2002, start_precision=XA, end_precision=XA, certainty=PB, source=ANSRC, note_en=TAG[0] +
        'The State of Anjouan (État d\'Anjouan, Ndzwani), tested under the v1.57 I3 note (S322 C078; D4 a). The Anjouan People\'s Movement took over the island after '
        'riots at Mutsamudu and declared it independent of the Comoros (3 August 1997), with Foundi Abdallah Ibrahim as president of a provisional government; its forces '
        'repulsed a landing of some 300 Comorian soldiers (3 September 1997), a referendum endorsed independence (26 October 1997, 99%), and a constitution of 25 February '
        '1998 set up its executive, assembly and security forces, which governed the whole island as a state behind a frontier the central government could not cross for '
        'more than four years (I3: a defined territory under its own administration; not recognised, and a request to rejoin France was refused). The stored start is the '
        'declaration (no earlier start is claimed). Colonel Said Abeid took power as national coordinator (August 1999), and Mohamed Bacar\'s officers overthrew him (9 '
        'August 2001). Ends when Anjouan rejoined the Comoros under the Fomboni agreement (17 February 2001) and the Union constitution, approved by referendum (23 December '
        '2001; the island constitution of 10 March 2002), Bacar becoming president of the autonomous island within the Union (14 April 2002). The state did not live on: '
        'Bacar\'s refusal to leave office and his unsanctioned election of 2007, ended by the African Union\'s invasion of 25 March 2008, were a rebellion inside the Union, '
        'not a second span (D4 a). Evidence tier A (I4 v1.24): contemporary records throughout.',
        note_zh=TAG[1] +
        '昂儒昂国（État d\'Anjouan，恩祖瓦尼），依v1.57之I3说明检验（S322 C078；D4 a）。穆察穆杜骚乱后，昂儒昂人民运动控制全岛并宣布脱离科摩罗独立（1997年8月3日），以丰迪·阿卜杜拉·易卜拉欣为'
        '临时政府总统；其武装击退约三百名科摩罗士兵之登陆（1997年9月3日），公投支持独立（1997年10月26日，99%），1998年2月25日宪法设立行政、议会与安全部队，于中央政府无法逾越之边界后'
        '以国家之身份治理全岛逾四年（I3：自己行政治理之明确领土；未获承认，其重归法国之请求亦遭拒绝）。所存起始即独立宣言（未有更早之起始）。赛义德·阿比德上校以全国协调人身份掌权（1999年8月），'
        '穆罕默德·巴卡尔之军官推翻之（2001年8月9日）。止于昂儒昂依丰博尼协议（2001年2月17日）与经公投通过之联盟宪法（2001年12月23日；2002年3月10日岛宪法）重归科摩罗，巴卡尔成为联盟内自治岛'
        '总统（2002年4月14日）。该国未延续：巴卡尔2007年拒不卸任并自行选举，至2008年3月25日非洲联盟入侵而告终，系联盟内部之叛乱，而非第二时段（D4 a）。证据等级A（I4 v1.24）：全程有同时代记载。')],
    phases=[P(1997, 1999, 'Abdallah Ibrahim\'s separatist state', '阿卜杜拉·易卜拉欣之分离国家',
              'From the declaration of independence (3 August 1997): the repulse of the Comorian landing (3 September 1997), the referendum (26 October 1997), the request '
              'to rejoin France, the constitution of February 1998 and the island\'s governments, the factional fighting of 1998–1999 and the rejection of the Antananarivo '
              'agreement (April 1999), until the aged president handed power to Said Abeid (August 1999).', '自宣布独立（1997年8月3日）起：击退科摩罗之登陆（1997年9月3日），公投'
              '（1997年10月26日），请求重归法国，1998年2月宪法与岛政府，1998—1999年之派系战斗与拒绝塔那那利佛协议（1999年4月），至年迈总统移交权力予赛义德·阿比德（1999年8月）止。',
              short=('the two years of the first separatist government', '首届分离政府之两年')),
            P(1999, 2002, 'The officers\' rule', '军官统治',
              'From Colonel Said Abeid\'s assumption of power as national coordinator (August 1999): the embargo of the OAU, the Fomboni agreement (17 February 2001), the '
              'coup of Mohamed Bacar\'s officers (9 August 2001) and his junta, the Union constitution and the island constitution (10 March 2002), until Bacar became '
              'president of the autonomous island within the Union (14 April 2002).', '自赛义德·阿比德上校以全国协调人身份掌权（1999年8月）起：非统组织之禁运，丰博尼协议（2001年2月17日），'
              '穆罕默德·巴卡尔之军官政变（2001年8月9日）及其军政府，联盟宪法与岛宪法（2002年3月10日），至巴卡尔成为联盟内自治岛总统（2002年4月14日）止。',
              short=('the three years of military rule', '军人统治之三年'))],
    ratings={}, source=ANSRC, reason_en='S322 C078 tested (S334 D4 a): the State of Anjouan, 1997–2002')
NEWP = [ANJ]
SRC[ANJ] = ANSRC
d.add_relation(ANJ, COM, 'split_from', start='1997', certainty=CT, source=ANSRC,
               note_en='Declared independent of the Comoros (3 August 1997); rejoined under the Union constitution (2002)', note_zh='宣布脱离科摩罗独立（1997年8月3日）；依联盟宪法重归（2002年）')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added and deleted (a source on every row)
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
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def dele(rid, reason, src):
    global N_DEL
    d.delete_ruler(rid, reason=reason, source=src)
    N_DEL += 1
PRES, PM, GG, Q = 'title.president', 'title.prime_minister', 'title.governor_general', 'title.queen'
HG, EF, PL, GGR = 'head_of_government', 'effective_ruler', 'party_leader', 'governor_general'

# --- Malawi as a realm (A.3 Commonwealth realm: monarch + governor-general + prime minister)
chk(MWR, 'R021792', 1964, 1966, CT, 'Queen of Malawi from 31 July 1964 (styled Queen of the United Kingdom and her other realms from independence, WorldStatesmen), to the republic (6 July 1966)',
    '1964年7月31日起称马拉维女王（独立时称联合王国及其他领地女王，WorldStatesmen），至共和（1966年7月6日）', Q, role='monarch')
chk(MWR, 'R021793', 1964, 1966, CT, 'Governor of Nyasaland from 10 April 1961, governor-general from independence (6 July 1964) to the republic (5 July 1966)',
    '1961年4月10日起任尼亚萨兰总督，自独立（1964年7月6日）至共和（1966年7月5日）任总督', GG, role=GGR, alt_name_en='Sir Glyn Smallwood Jones', alt_name_zh='格林·斯莫尔伍德·琼斯爵士')
chk(MWR, 'R021794', 1964, 1966, CT, 'MCP; prime minister of Nyasaland from 1 February 1963, of Malawi from independence to the republic (6 July 1966), then president (P01214)',
    '马拉维大会党；1963年2月1日起任尼亚萨兰总理，自独立至共和（1966年7月6日）任马拉维总理，此后任总统（P01214）', PM, role=HG, alt_name_en='Hastings Kamuzu Banda', alt_name_zh='海斯廷斯·卡穆祖·班达')
# --- the Republic of Malawi (A.3 one-party state, then presidential: president)
chk(MWI, 'R021923', 1966, 1994, CT, 'MCP; elected by the National Assembly (20 May 1966), president from the republic (6 July 1966), president for life from 1971, to his defeat in the '
    'election of 1994 (WorldStatesmen to 21 May 1994); as president of the only legal party (1966–1993) he was its leader, so no separate party-leader or head-of-government row '
    '(A.3; D2 a); the Presidential Council during his illness (October–December 1993) acted collectively and is not entered', '马拉维大会党；国民议会选举（1966年5月20日），自共和（1966年7月6日）起任总统，'
    '1971年起为终身总统，至1994年选举落败（WorldStatesmen至1994年5月21日）；作为唯一合法政党（1966—1993年）之主席即其领导人，故不另列党领导人或政府首脑（A.3；D2 a）；其患病期间之总统委员会'
    '（1993年10—12月）为集体代行，不录', PRES, alt_name_en='Hastings Kamuzu Banda', alt_name_zh='海斯廷斯·卡穆祖·班达')
for rid, s, e, nen, nzh, ext in [
        ('R021924', 1994, 2004, 'UDF; president 21 May 1994 – 24 May 2004, re-elected 1999', '联合民主阵线；总统，1994年5月21日—2004年5月24日，1999年连任', dict(alt_name_en='Elson Bakili Muluzi', alt_name_zh='埃尔森·巴基利·穆卢齐')),
        ('R021925', 2004, 2012, 'UDF, DPP from 2005; president 24 May 2004 – 5 April 2012, re-elected 2009, died in office', '联合民主阵线，2005年起民主进步党；总统，2004年5月24日—2012年4月5日，2009年连任，卒于任上', {}),
        ('R021926', 2012, 2014, 'People\'s Party; vice-president, president 7 April 2012 – 31 May 2014 (the office vacant 5–7 April 2012, WorldStatesmen)', '人民党；副总统，2012年4月7日—2014年5月31日任总统（2012年4月5—7日空缺，WorldStatesmen）',
         dict(alt_name_en='Joyce Hilda Banda', alt_name_zh='乔伊丝·希尔达·班达')),
        ('R021927', 2014, 2020, 'DPP; president 31 May 2014 – 28 June 2020; his re-election of 2019 annulled by the Constitutional Court (2020), defeated in the re-run (first time)',
         '民主进步党；总统，2014年5月31日—2020年6月28日；其2019年连任为宪法法院宣告无效（2020年），于重选中落败（第一次）', dict(alt_name_en='Arthur Peter Mutharika', alt_name_zh='阿瑟·彼得·穆塔里卡')),
        ('R021928', 2020, 2025, 'MCP (Tonse Alliance); president 28 June 2020 – 4 October 2025, defeated in the election of 16 September 2025', '马拉维大会党（通塞联盟）；总统，2020年6月28日—2025年10月4日，于2025年9月16日选举中落败',
         dict(alt_name_en='Lazarus McCarthy Chakwera', alt_name_zh='拉扎勒斯·麦卡锡·查克维拉')),
        ('R021929', 2025, '', 'DPP; president from 4 October 2025 (second time), elected with 56.8%; in office in November 2026', '民主进步党；2025年10月4日起任总统（第二次），以56.8%得票当选；2026年11月在任',
         dict(alt_name_en='Arthur Peter Mutharika', alt_name_zh='阿瑟·彼得·穆塔里卡'))]:
    chk(MWI, rid, s, e, CT, nen, nzh, PRES, ep=XA if e else YR, **ext)
# --- the People's Republic of Mozambique (A.3 one-party / communist: party leader + head of state + head of government; the S332 Tanzania practice)
OPL = ('party leader of the one-party and communist state (A.3; D2 a), as the legacy row and the S332 practice for Tanzania; the same person as the president',
       '一党制与共产主义国家之党领导人（A.3；D2 a），依旧行与S332坦桑尼亚之做法；与总统为同一人')
chk(PRM, 'R022267', 1975, 1986, CT, 'President of FRELIMO from May 1970 (the row from independence) to his death (19 October 1986): ' + OPL[0], '1970年5月起任莫解阵主席（本行自独立起）至其卒（1986年10月19日）：' + OPL[1],
    'title.president_of_frelimo', role=PL, alt_name_en='Samora Moisés Machel', alt_name_zh='萨莫拉·莫伊塞斯·马谢尔')
chk(PRM, 'R022268', 1975, 1986, CT, 'FRELIMO; president from independence (25 June 1975) to his death in the air crash at Mbuzini (19 October 1986); the Political Bureau acted collectively to 6 November 1986 (under a month, not entered)',
    '莫解阵；自独立（1975年6月25日）起任总统，至于姆布齐尼空难身亡（1986年10月19日）；政治局集体代行至1986年11月6日（不足一月，不录）', PRES, alt_name_en='Samora Moisés Machel', alt_name_zh='萨莫拉·莫伊塞斯·马谢尔')
chk(PRM, 'R022269', 1986, 1990, CT, 'President of FRELIMO from 6 November 1986 (to 2005), the row to the multiparty constitution (30 November 1990): ' + OPL[0], '1986年11月6日起任莫解阵主席（至2005年），本行至多党宪法（1990年11月30日）：' + OPL[1],
    'title.president_of_frelimo', role=PL, alt_name_en='Joaquim Alberto Chissano', alt_name_zh='若阿金·阿尔贝托·希萨诺')
chk(PRM, 'R022270', 1986, 1990, CT, 'FRELIMO; president from 6 November 1986, the row to the multiparty constitution (30 November 1990; continued in P01301)', '莫解阵；1986年11月6日起任总统，本行至多党宪法（1990年11月30日；续见P01301）',
    PRES, alt_name_en='Joaquim Alberto Chissano', alt_name_zh='若阿金·阿尔贝托·希萨诺')
add(PRM, 'Mário Machungo', '马里奥·马雄戈', 1986, 1990, CT, 'FRELIMO; prime minister from 17 July 1986 (the office restored; to 16 December 1994), the row to the multiparty constitution (30 November 1990): '
    'head of government of the communist state (A.3); under the constitution of 1990 the prime minister is not entered (D1 a)', '莫解阵；1986年7月17日起任总理（此职恢复；至1994年12月16日），本行至多党宪法（1990年11月30日）：'
    '共产主义国家之政府首脑（A.3）；1990年宪法下总理不录（D1 a）', PM, role=HG, alt_name_en='Mário Fernandes da Graça Machungo', alt_name_zh='马里奥·费尔南德斯·达格拉萨·马雄戈')
# --- the Republic of Mozambique (A.3 president-parliamentary: president only; D1 a)
for rid, s, e, nen, nzh, ext in [
        ('R022880', 1990, 2005, 'FRELIMO; president from 6 November 1986, the row from the constitution of 1990 to 2 February 2005, elected 1994 and 1999; appointed the prime ministers Machungo and Mocumbi, not entered (D1 a)',
         '莫解阵；1986年11月6日起任总统，本行自1990年宪法至2005年2月2日，1994与1999年当选；任命总理马雄戈与莫昆比，总理不录（D1 a）', dict(alt_name_en='Joaquim Alberto Chissano', alt_name_zh='若阿金·阿尔贝托·希萨诺')),
        ('R022882', 2005, 2015, 'FRELIMO; president 2 February 2005 – 15 January 2015', '莫解阵；总统，2005年2月2日—2015年1月15日', dict(alt_name_en='Armando Emílio Guebuza', alt_name_zh='阿曼多·埃米利奥·格布扎')),
        ('R022884', 2015, 2025, 'FRELIMO; president 15 January 2015 – 15 January 2025', '莫解阵；总统，2015年1月15日—2025年1月15日', dict(alt_name_en='Filipe Jacinto Nyusi', alt_name_zh='菲利佩·雅辛托·纽西')),
        ('R022886', 2025, '', 'FRELIMO; president from 15 January 2025 after the disputed election of 9 October 2024; in office in November 2026 (Prime Minister Maria Benvinda Levi, not entered: D1 a)',
         '莫解阵；2024年10月9日有争议之选举后，2025年1月15日起任总统；2026年11月在任（总理玛丽亚·本温达·莱维不录：D1 a）', dict(alt_name_en='Daniel Francisco Chapo', alt_name_zh='丹尼尔·弗朗西斯科·查波'))]:
    chk(MOZ, rid, s, e, CT, nen, nzh, PRES, ep=XA if e else YR, **ext)
for rid in ('R022879', 'R022881', 'R022883', 'R022885'):
    dele(rid, 'FRELIMO party-leader row in the multiparty republic: A.3 (presidential / president-parliamentary) records the president only; the party office is in the president\'s note', SRC[MOZ])
# --- the Comoros (A.3 by government type; D1 a, D2 a, D3 a)
chk(COM, 'R022260', 1975, 1975, CT, 'UDC; president of the government council, head of state of the Comorian State from 6/9 July to the coup of 3 August 1975 (first time)',
    '科摩罗民主联盟；政府委员会主席，1975年7月6/9日至8月3日政变为科摩罗国元首（第一次）', 'title.head_of_state', alt_name_en='Ahmed Abdallah Abderemane', alt_name_zh='艾哈迈德·阿卜杜拉·阿卜杜勒拉曼')
chk(COM, 'R022261', 1975, 1976, CT, 'FNU; president of the National Council of the Revolution from 4 August 1975, of the National Executive Council and head of state from 10 August 1975 to 2 '
    'January 1976 (WorldStatesmen), a figurehead beside Soilih (D3 a)', '全国统一阵线；1975年8月4日起任全国革命委员会主席，1975年8月10日至1976年1月2日任全国执行委员会主席与国家元首（WorldStatesmen），'
    '为苏瓦利赫之傀儡（D3 a）', 'title.head_of_state', alt_name_en='Said Mohamed Jaffar El Amdjade', alt_name_zh='赛义德·穆罕默德·贾法尔·埃尔·阿姆贾德')
add(COM, 'Ali Soilih', '阿里·苏瓦利赫', 1975, 1976, PB, 'Leader of the coup of 3 August 1975 and of its revolutionary council, minister of defence under Jaffar; entered as effective ruler from the coup to '
    'his own accession as head of state (3 January 1976) (A.3 personalist / any type; D3 a)', '1975年8月3日政变及其革命委员会之领袖，贾法尔政府之国防部长；自政变至本人就任国家元首（1976年1月3日）'
    '作为实际统治者录入（A.3个人独裁／任何政体；D3 a）', 'title.head_of_state', role=EF, alt_name_en='Ali Soilihi Mtsashiwa', alt_name_zh='阿里·苏瓦利赫·姆察希瓦')
chk(COM, 'R022262', 1976, 1978, CT, 'Head of state from 3 January 1976, president from October 1977 after the referendum on his rule (WorldStatesmen), deposed by Denard\'s coup (13 May 1978) and killed (29 May 1978)',
    '1976年1月3日起任国家元首，1977年10月对其统治公投后任总统（WorldStatesmen），为德纳尔政变所废（1978年5月13日）并遇害（1978年5月29日）', PRES, alt_name_en='Ali Soilihi Mtsashiwa', alt_name_zh='阿里·苏瓦利赫·姆察希瓦')
chk(COM, 'R022447', 1978, 1978, CT, 'UDC; co-president of the Politico-Military Directorate from 23 May 1978, of the Directorate from 22 July, to his election as president (25 October 1978)',
    '科摩罗民主联盟；1978年5月23日起任政治军事督政府联合总统，7月22日起任督政府联合总统，至当选总统（1978年10月25日）', 'title.co_president', alt_name_en='Ahmed Abdallah Abderemane', alt_name_zh='艾哈迈德·阿卜杜拉·阿卜杜勒拉曼')
chk(COM, 'R022448', 1978, 1978, CT, 'UDC; co-president with Abdallah, 23 May – 3 October 1978 (WorldStatesmen)', '科摩罗民主联盟；与阿卜杜拉同任联合总统，1978年5月23日—10月3日（WorldStatesmen）', 'title.co_president')
chk(COM, 'R022449', 1978, 1989, CT, 'UDC, Udzima (UCP) from 1982; president from 25 October 1978 to his assassination (26 November 1989); as founder of the only legal party (1982–1990) its leader, so no separate '
    'party-leader row (A.3; D2 a); the prime ministers of 1978–1982 not entered (D1 a)', '科摩罗民主联盟，1982年起“团结”党；1978年10月25日起任总统至遇刺（1989年11月26日）；作为唯一合法政党（1982—1990年）'
    '之创立者即其领导人，故不另列党领导人（A.3；D2 a）；1978—1982年之总理不录（D1 a）', PRES, alt_name_en='Ahmed Abdallah Abderemane', alt_name_zh='艾哈迈德·阿卜杜拉·阿卜杜勒拉曼')
add(COM, 'Ali Mroudjaé', '阿里·姆鲁贾埃', 1982, 1984, CT, 'Udzima; prime minister 8 February 1982 – 31 December 1984, when Abdallah abolished the post: head of government of the one-party state (A.3; D2 a)',
    '“团结”党；总理，1982年2月8日—1984年12月31日，是日阿卜杜拉废除此职：一党制国家之政府首脑（A.3；D2 a）', PM, role=HG)
chk(COM, 'R022450', 1989, 1995, CT, 'President of the Supreme Court; interim president from 27 November 1989 (Haribon Chebani for one day before him, not entered), elected on 11 March 1990 and president '
    'from 20 March 1990 to Denard\'s coup (28 September 1995) (first time); the prime ministers of 1993–1995 not entered (D1 a)', '最高法院院长；1989年11月27日起任临时总统（其前哈里本·谢巴尼一日，不录），'
    '1990年3月11日当选，3月20日起任总统至德纳尔政变（1995年9月28日）（第一次）；1993—1995年之总理不录（D1 a）', PRES, alt_name_en='Said Mohamed Djohar', alt_name_zh='赛义德·穆罕默德·乔哈尔')
chk(COM, 'R022451', 1995, 1996, CT, 'RDR; prime minister, acting president 5 October 1995 – 26 January 1996 after the French intervention (the Transitional Military Committee of Combo Ayouba, 28 '
    'September – 2 October, and Taki with Kemal, 2–5 October 1995, under a month, not entered) (gov.provisional)', '重建民主与复兴联盟；总理，法国干预后于1995年10月5日—1996年1月26日代理总统'
    '（孔博·阿尤巴之过渡军事委员会，9月28日—10月2日，及塔基与凯末尔，1995年10月2—5日，均不足一月，不录）（gov.provisional）', PRES, acting=T, alt_name_en='Mohamed Caabi El-Yachroutu', alt_name_zh='穆罕默德·卡阿比·埃尔—亚赫鲁图')
chk(COM, 'R022452', 1996, 1996, CT, 'RDR; president again 26 January – 25 March 1996 with reduced powers, to Taki\'s inauguration (second time)', '重建民主与复兴联盟；1996年1月26日—3月25日以受限之权力复任总统，至塔基就职（第二次）',
    PRES, alt_name_en='Said Mohamed Djohar', alt_name_zh='赛义德·穆罕默德·乔哈尔')
chk(COM, 'R022453', 1996, 1998, CT, 'UNDC, RND from October 1996; president 25 March 1996 to his death (6 November 1998); the prime ministers not entered (D1 a)', '全国民主联盟，1996年10月起全国发展联盟；'
    '总统，1996年3月25日至其卒（1998年11月6日）；总理不录（D1 a）', PRES, alt_name_en='Mohamed Taki Abdoulkarim', alt_name_zh='穆罕默德·塔基·阿卜杜勒卡里姆')
chk(COM, 'R022454', 1998, 1999, CT, 'President of the High Council of the Republic; interim president 6 November 1998 to Azali\'s coup (30 April 1999)', '共和国高级委员会主席；临时总统，1998年11月6日至阿扎利政变（1999年4月30日）',
    'title.interim_president', alt_name_en='Tadjidine Ben Said Massounde', alt_name_zh='塔吉丁·本·赛义德·马松德')
chk(COM, 'R022455', 1999, 2002, CT, 'Colonel, chief of staff of the army; head of state from the coup of 30 April 1999 (formally from 6 May 1999) to his resignation to stand for the Union presidency '
    '(21 January 2002) (first time) (gov.military, A.3 junta chief); the civilian prime ministers Tarmidi and Madi not entered; the legacy row split at 2001 merged here', '上校，陆军参谋长；'
    '自1999年4月30日政变（1999年5月6日正式）起任国家元首，至为参选联盟总统辞职（2002年1月21日）（第一次）（gov.military，A.3军政府首脑）；文官总理塔尔米迪与马迪不录；旧表于2001年分割之行并入本行',
    'title.president_of_the_council_of_state', alt_name_en='Azali Assoumani', alt_name_zh='阿扎利·阿苏马尼')
dele('R023375', 'the same tenure as R022455 (Azali, head of state 1999–2002), split at 2001 in the legacy list; merged', SRC[COM])
chk(COM, 'R023376', 2002, 2002, CT, 'PRC; prime minister, acting president of the Union 21 January – 26 May 2002', '共和党；总理，2002年1月21日—5月26日代理联盟总统', PRES, acting=T, alt_name_en='Hamada Madi Boléro', alt_name_zh='哈马达·马迪·博莱罗')
for rid, s, e, nen, nzh, ext, act in [
        ('R023377', 2002, 2006, 'CRC; president of the Union 26 May 2002 – 26 May 2006 (second time)', '复兴科摩罗大会党；联盟总统，2002年5月26日—2006年5月26日（第二次）', dict(alt_name_en='Azali Assoumani', alt_name_zh='阿扎利·阿苏马尼'), F),
        ('R023378', 2006, 2011, 'Baobab coalition; president of the Union 26 May 2006 – 26 May 2011, the rotation\'s candidate from Anjouan', '猴面包树联盟；联盟总统，2006年5月26日—2011年5月26日，轮任之昂儒昂候选人', {}, F),
        ('R023379', 2011, 2016, 'Baobab coalition; president of the Union 26 May 2011 – 26 May 2016, the rotation\'s candidate from Mohéli', '猴面包树联盟；联盟总统，2011年5月26日—2016年5月26日，轮任之莫埃利候选人', {}, F),
        ('R023380', 2016, 2019, 'CRC; president from 26 May 2016 (third time) to his resignation to stand in the early election (13 February 2019)', '复兴科摩罗大会党；2016年5月26日起任总统（第三次），至为提前选举辞职（2019年2月13日）',
         dict(alt_name_en='Azali Assoumani', alt_name_zh='阿扎利·阿苏马尼'), F),
        ('R023381', 2019, 2019, 'CRC; acting president 13 February – 2 April 2019 for Azali during the election campaign (WorldStatesmen)', '复兴科摩罗大会党；2019年2月13日—4月2日于竞选期间代阿扎利任总统（WorldStatesmen）', {}, T),
        ('R023382', 2019, '', 'CRC; president again from 2 April 2019 (elected 24 March 2019, re-elected 14 January 2024); in office in November 2026', '复兴科摩罗大会党；2019年4月2日起复任总统（2019年3月24日当选，2024年1月14日连任）；2026年11月在任',
         dict(alt_name_en='Azali Assoumani', alt_name_zh='阿扎利·阿苏马尼'), F)]:
    chk(COM, rid, s, e, CT, nen, nzh, PRES, ep=XA if e else YR, acting=act, **ext)
# --- Mauritius as a realm (A.3 Commonwealth realm)
chk(MUR, 'R021943', 1968, 1992, CT, 'Queen of Mauritius from independence (12 March 1968) to the republic (12 March 1992)', '自独立（1968年3月12日）至共和（1992年3月12日）为毛里求斯女王', Q, role='monarch')
for rid, s, e, nen, nzh, act, ext in [
        ('R021940', 1968, 1968, 'Governor from 1962, governor-general 12 March – 27 August 1968', '1962年起任总督（殖民地），1968年3月12日—8月27日任总督', F, dict(alt_name_en='Sir John Shaw Rennie', alt_name_zh='约翰·肖·伦尼爵士')),
        ('R021941', 1968, 1972, 'Governor-general 3 September 1968 to his death (27 December 1972) (Rivalland acting 27 August – 3 September 1968, under a month, not entered)',
         '总督，1968年9月3日至其卒（1972年12月27日）（里瓦朗于1968年8月27日—9月3日代理，不足一月，不录）', F, dict(alt_name_en='Sir Arthur Leonard Williams', alt_name_zh='阿瑟·伦纳德·威廉斯爵士')),
        ('R021944', 1972, 1977, 'Acting from 24 December 1972, governor-general from 30 January 1973 to 31 October 1977', '1972年12月24日起代理，1973年1月30日至1977年10月31日任总督', F,
         dict(alt_name_en='Sir Abdool Raman Mahomed Osman', alt_name_zh='阿卜杜勒·拉曼·穆罕默德·奥斯曼爵士')),
        ('R021945', 1977, 1978, 'Acting governor-general 1 November 1977 – 23 March 1978 (WorldStatesmen; legacy 1977–1979)', '代理总督，1977年11月1日—1978年3月23日（WorldStatesmen；旧表作1977—1979年）', T,
         dict(alt_name_en='Sir William Henry Garrioch', alt_name_zh='威廉·亨利·加里奥克爵士')),
        ('R021946', 1978, 1983, 'Governor-general 23 March 1978 (acting to October 1979) – 28 December 1983 (WorldStatesmen; legacy from 1979)', '总督，1978年3月23日（至1979年10月为代理）—1983年12月28日（WorldStatesmen；旧表作1979年起）', F,
         dict(alt_name_en='Sir Dayendranath Burrenchobay', alt_name_zh='达延德拉纳特·布伦乔拜爵士')),
        ('R021948', 1983, 1985, 'Governor-general 28 December 1983 to his death (15 December 1985), the former prime minister', '总督，1983年12月28日至其卒（1985年12月15日），前总理', F, dict(alt_name_en='Sir Seewoosagur Ramgoolam', alt_name_zh='西沃萨古尔·拉姆古兰爵士')),
        ('R021949', 1985, 1986, 'Acting governor-general 15 December 1985 – 17 January 1986 (just over a month)', '代理总督，1985年12月15日—1986年1月17日（略逾一月）', T, dict(alt_name_en='Sir Cassam Ismael Moollan', alt_name_zh='卡萨姆·伊斯梅尔·穆兰爵士')),
        ('R021950', 1986, 1992, 'Governor-general 17 January 1986 to the republic (11 March 1992), then president (P01333)', '总督，1986年1月17日至共和（1992年3月11日），此后任总统（P01333）', F, dict(alt_name_en='Sir Veerasamy Ringadoo', alt_name_zh='维拉萨米·林加杜爵士'))]:
    chk(MUR, rid, s, e, CT, nen, nzh, GG, role=GGR, acting=act, **ext)
chk(MUR, 'R021942', 1968, 1982, CT, 'Labour; chief minister from 1961, premier from 1967, prime minister 12 March 1968 – 16 June 1982', '工党；1961年起任首席部长，1967年起任总理（自治），1968年3月12日—1982年6月16日任总理',
    PM, role=HG, alt_name_en='Sir Seewoosagur Ramgoolam', alt_name_zh='西沃萨古尔·拉姆古兰爵士')
chk(MUR, 'R021947', 1982, 1992, CT, 'MMM, MSM from 1983; prime minister from 16 June 1982, the row to the republic (12 March 1992; continued in P01333)', '毛里求斯战斗党，1983年起社会主义战斗运动；1982年6月16日起任总理，'
    '本行至共和（1992年3月12日；续见P01333）', PM, role=HG, alt_name_en='Sir Anerood Jugnauth', alt_name_zh='阿内罗德·贾格纳特爵士')
# --- the Republic of Mauritius (A.3 parliamentary republic: head of state + head of government)
for rid, s, e, nen, nzh, act, ext in [
        ('R023238', 1992, 1992, 'Non-party; the last governor-general, president 12 March – 1 July 1992', '无党派；末任总督，1992年3月12日—7月1日任总统', F, dict(alt_name_en='Sir Veerasamy Ringadoo', alt_name_zh='维拉萨米·林加杜爵士')),
        ('R023240', 1992, 2002, 'MMM; president 1 July 1992 – 15 February 2002 (resigned rather than sign the anti-terrorism bill; two acting presidents for ten days after him, not entered)',
         '毛里求斯战斗党；总统，1992年7月1日—2002年2月15日（因拒签反恐法案辞职；其后两位代理总统共十日，不录）', F, {}),
        ('R023243', 2002, 2003, 'MSM; president 25 February 2002 – 1 October 2003', '社会主义战斗运动；总统，2002年2月25日—2003年10月1日', F, dict(alt_name_en='Karl Auguste Offmann', alt_name_zh='卡尔·奥古斯特·奥夫曼')),
        ('R023245', 2003, 2012, 'MSM; president 7 October 2003 – 31 March 2012 (resigned)', '社会主义战斗运动；总统，2003年10月7日—2012年3月31日（辞职）', F, dict(alt_name_en='Sir Anerood Jugnauth', alt_name_zh='阿内罗德·贾格纳特爵士')),
        ('R023247', 2012, 2012, 'Labour; vice-president, acting president 31 March – 21 July 2012 (again for a week in 2015, not entered)', '工党；副总统，2012年3月31日—7月21日代理总统（2015年再代理一周，不录）', T, {}),
        ('R023248', 2012, 2015, 'Labour; president 21 July 2012 – 29 May 2015', '工党；总统，2012年7月21日—2015年5月29日', F, dict(alt_name_en='Rajkeswur Purryag', alt_name_zh='拉杰凯斯瓦尔·普里亚格')),
        ('R023250', 2015, 2018, 'Non-party; president 5 June 2015 – 23 March 2018 (resigned)', '无党派；总统，2015年6月5日—2018年3月23日（辞职）', F, dict(alt_name_en='Bibi Ameenah Firdaus Gurib-Fakim', alt_name_zh='比比·阿米娜·菲尔道斯·古里布—法基姆')),
        ('R023252', 2018, 2019, 'MSM; vice-president, acting president 23 March 2018 – 26 November 2019 (Balancy acting for six days after him, not entered)', '社会主义战斗运动；副总统，2018年3月23日—2019年11月26日代理总统（其后巴朗西代理六日，不录）', T,
         dict(alt_name_en='Paramasivum Pillay Vyapoory', alt_name_zh='帕拉马西文·皮莱·维亚波里')),
        ('R023253', 2019, 2024, 'MSM; president 2 December 2019 – 7 December 2024', '社会主义战斗运动；总统，2019年12月2日—2024年12月7日', F, {}),
        ('R023254', 2024, '', 'Labour; president from 7 December 2024; in office in November 2026', '工党；2024年12月7日起任总统；2026年11月在任', F, {})]:
    chk(MUS, rid, s, e, CT, nen, nzh, PRES, ep=XA if e else YR, acting=act, **ext)
for rid, s, e, nen, nzh, ext in [
        ('R023239', 1992, 1995, 'MSM; prime minister from 16 June 1982, the row from the republic to 27 December 1995 (first tenure)', '社会主义战斗运动；1982年6月16日起任总理，本行自共和至1995年12月27日（第一任）', dict(alt_name_en='Sir Anerood Jugnauth', alt_name_zh='阿内罗德·贾格纳特爵士')),
        ('R023241', 1995, 2000, 'Labour; prime minister 27 December 1995 – 17 September 2000 (first time)', '工党；总理，1995年12月27日—2000年9月17日（第一次）', dict(alt_name_en='Navinchandra Ramgoolam', alt_name_zh='纳文钱德拉·拉姆古兰')),
        ('R023242', 2000, 2003, 'MSM; prime minister 17 September 2000 – 30 September 2003 (second tenure), then president', '社会主义战斗运动；总理，2000年9月17日—2003年9月30日（第二任），此后任总统', dict(alt_name_en='Sir Anerood Jugnauth', alt_name_zh='阿内罗德·贾格纳特爵士')),
        ('R023244', 2003, 2005, 'MMM; prime minister 30 September 2003 – 5 July 2005, the first not of Indian descent', '毛里求斯战斗党；总理，2003年9月30日—2005年7月5日，首位非印度裔总理', dict(alt_name_en='Paul Raymond Bérenger', alt_name_zh='保罗·雷蒙·贝朗热')),
        ('R023246', 2005, 2014, 'Labour; prime minister 5 July 2005 – 17 December 2014 (second time)', '工党；总理，2005年7月5日—2014年12月17日（第二次）', dict(alt_name_en='Navinchandra Ramgoolam', alt_name_zh='纳文钱德拉·拉姆古兰')),
        ('R023249', 2014, 2017, 'MSM; prime minister 17 December 2014 – 23 January 2017 (third tenure), resigned in favour of his son', '社会主义战斗运动；总理，2014年12月17日—2017年1月23日（第三任），让位于其子', dict(alt_name_en='Sir Anerood Jugnauth', alt_name_zh='阿内罗德·贾格纳特爵士')),
        ('R023251', 2017, 2024, 'MSM; prime minister 23 January 2017 – 13 November 2024', '社会主义战斗运动；总理，2017年1月23日—2024年11月13日', dict(alt_name_en='Pravind Kumar Jugnauth', alt_name_zh='普拉温德·库马尔·贾格纳特')),
        ('R023255', 2024, '', 'Labour (Alliance du Changement); prime minister from 13 November 2024 (third time); in office in November 2026', '工党（变革联盟）；2024年11月13日起任总理（第三次）；2026年11月在任', dict(alt_name_en='Navinchandra Ramgoolam', alt_name_zh='纳文钱德拉·拉姆古兰'))]:
    chk(MUS, rid, s, e, CT, nen, nzh, PM, ep=XA if e else YR, role=HG, **ext)
# --- the Republic of Seychelles (A.3 by government type; D1 a, D2 a)
chk(SYC, 'R022363', 1976, 1977, CT, 'SDP; prime minister from 1 October 1975, president from independence (29 June 1976) to the coup of 5 June 1977; the prime minister René is not entered (president-parliamentary; D1 a)',
    '塞舌尔民主党；1975年10月1日起任总理，自独立（1976年6月29日）起任总统至1977年6月5日政变；总理勒内不录（总统—议会制；D1 a）', PRES, alt_name_en='Sir James Richard Marie Mancham', alt_name_zh='詹姆斯·理查德·玛丽·曼卡姆爵士')
dele('R022364', 'prime minister under the president of 1976–1977, appointed by him (A.3 president-parliamentary: president only; D1 a); René\'s premiership is in the note of his presidency', SRC[SYC])
chk(SYC, 'R022365', 1977, 2004, CT, 'SPUP, SPPF from 1978; prime minister 29 June 1976 – 5 June 1977, president from the coup of 5 June 1977 to 14 April 2004 (elected unopposed 1979, 1984, 1989; in multiparty '
    'elections 1993, 1998, 2001); as leader of the only legal party (1979–1991) no separate party-leader row (A.3; D2 a)', '塞舌尔人民联合党，1978年起人民进步阵线；1976年6月29日—1977年6月5日任总理，'
    '自1977年6月5日政变起任总统至2004年4月14日（1979、1984、1989年无对手当选；1993、1998、2001年多党选举当选）；作为唯一合法政党（1979—1991年）领导人，不另列党领导人（A.3；D2 a）', PRES)
for rid, s, e, nen, nzh, ext in [
        ('R022366', 2004, 2016, 'SPPF, Parti Lepep from 2009; vice-president, president 14 April 2004 – 16 October 2016 (resigned)', '人民进步阵线，2009年起人民党；副总统，2004年4月14日—2016年10月16日任总统（辞职）', dict(alt_name_en='James Alix Michel', alt_name_zh='詹姆斯·阿利克斯·米歇尔')),
        ('R022367', 2016, 2020, 'Parti Lepep, United Seychelles from 2018; vice-president, president 16 October 2016 – 26 October 2020', '人民党，2018年起联合塞舌尔；副总统，2016年10月16日—2020年10月26日任总统', dict(alt_name_en='Danny Antoine Rollen Faure', alt_name_zh='丹尼·安托万·罗伦·富尔')),
        ('R022368', 2020, 2025, 'LDS; president 26 October 2020 – 26 October 2025', '塞舌尔民主联盟；总统，2020年10月26日—2025年10月26日', dict(alt_name_en='Wavel John Charles Ramkalawan', alt_name_zh='瓦维尔·约翰·查尔斯·拉姆卡拉旺')),
        ('R022369', 2025, '', 'United Seychelles; president from 26 October 2025, elected in the run-off; in office in November 2026', '联合塞舌尔；2025年10月26日起任总统，于决选中当选；2026年11月在任', {})]:
    chk(SYC, rid, s, e, CT, nen, nzh, PRES, ep=XA if e else YR, **ext)
# --- the State of Anjouan: WorldStatesmen ("Anjouan") against enwiki (D4 a)
add(ANJ, 'Foundi Abdallah Ibrahim', '丰迪·阿卜杜拉·易卜拉欣', 1997, 1999, CT, 'MPA; president of the provisional government from 5 August 1997 (released from prison after the declaration), president under the '
    'constitution of 1998, handed power to Said Abeid in August 1999 (WorldStatesmen to 3 August; enwiki: resigned 1 August 1999)', '昂儒昂人民运动；独立宣言后获释，1997年8月5日起任临时政府总统，依1998年宪法任总统，'
    '1999年8月将权力交予赛义德·阿比德（WorldStatesmen作8月3日；英文维基：1999年8月1日辞职）', PRES, alt_name_en='Abdallah Ibrahim', alt_name_zh='阿卜杜拉·易卜拉欣')
add(ANJ, 'Said Abeid Abdérémane', '赛义德·阿比德·阿卜杜勒拉曼', 1999, 2001, CT, 'Colonel; national coordinator from August 1999 (to 25 November 1999), then head of state, overthrown by the officers\' coup of 9 August 2001 (gov.military; '
    'the Presidium of the Politico-Military Committee for two weeks after him, collective and under a month, not entered)', '上校；1999年8月起任全国协调人（至1999年11月25日），继任国家元首，为2001年8月9日军官政变所推翻'
    '（gov.military；其后政治军事委员会主席团两周，为集体且不足一月，不录）', 'title.head_of_state', alt_name_en='Said Abeid', alt_name_zh='赛义德·阿比德')
add(ANJ, 'Mohamed Bacar', '穆罕默德·巴卡尔', 2001, 2002, CT, 'Colonel, commander of the gendarmerie; head of the junta from 24 August 2001 to his inauguration as president of the autonomous island within the Union (14 April '
    '2002), the span end (A.3 junta chief); island president to 2008 (P01249)', '上校，宪兵司令；2001年8月24日起任军政府首脑，至就任联盟内自治岛总统（2002年4月14日），即时段终点（A.3军政府首脑）；'
    '至2008年为岛总统（P01249）', 'title.head_of_state')

# ------------------------------------------------------------------ 4. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {MWR: (1964, 1966, XA, XA), MWI: (1966, '', XA, ''), PRM: (1975, 1990, XA, XA), MOZ: (1990, '', XA, ''), COM: (1975, '', XA, ''),
         MUR: (1968, 1992, XA, XA), MUS: (1992, '', XA, ''), SYC: (1976, '', XA, ''), ANJ: (1997, 2002, XA, XA)}
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    s, e, sp, ep = SPANS[pid_]
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        sp = SPANS[pid_][2] if str(s_) == str(SPANS[pid_][0]) else ''
        ep = SPANS[pid_][3] if str(e_) == str(SPANS[pid_][1]) else ''
        A(pid_, 'government_type', g_, '', s_, e_, nen, nzh, cert=cert, sp=sp, ep=ep)
# Malawi
for pid_ in (MWR, MWI):
    AS(pid_, 'language', 'lang.english', 'official', 'English, official', '英语，官方语言', CT)
    AS(pid_, 'language', 'lang.chewa', 'predominant', 'Chichewa (Chewa), the national language under Banda and the most widely spoken', '奇切瓦语（切瓦语），班达时期之国语，使用最广', CT)
    AS(pid_, 'ethnic_group', 'eth.chewa', 'major', 'Chewa, about a third, the largest group', '切瓦人，约三分之一，最大族群', PB)
    AS(pid_, 'ethnic_group', 'eth.lomwe', 'minor', 'Lomwe, about a fifth, in the south', '洛姆韦人，约五分之一，居南部', PB)
    AS(pid_, 'ethnic_group', 'eth.yao_east_africa', 'minor', 'Yao, about a tenth, in the south (mostly Muslim)', '尧人，约十分之一，居南部（多为穆斯林）', PB)
    AS(pid_, 'ethnic_group', 'eth.tumbuka', 'minor', 'Tumbuka, in the north', '通布卡人，居北部', PB)
    AS(pid_, 'religion', 'rel.christianity', 'predominant', 'Christians, about 80% (Protestant and Catholic)', '基督徒，约80%（新教与天主教）', PB)
    AS(pid_, 'religion', 'rel.sunni_islam', 'minor', 'Sunni Muslims, about 13% (the Yao)', '逊尼派穆斯林，约13%（尧人）', PB)
A(MWR, 'capital', 'place.zomba', 'seat', 1964, 1966, 'Zomba, the seat of government', '松巴，政府驻地', cert=CT, sp=XA, ep=XA)
A(MWI, 'capital', 'place.zomba', 'seat', 1966, 1975, 'Zomba, the capital to the move to Lilongwe (1975)', '松巴，至迁往利隆圭（1975年）前为首都', cert=CT, sp=XA)
A(MWI, 'capital', 'place.lilongwe', 'seat', 1975, '', 'Lilongwe, the capital from 1975', '利隆圭，1975年起为首都', cert=CT)
GT(MWR, [(1964, 1966, 'gov.mon.realm', CT, 'The Queen, the governor-general and Banda\'s MCP government (the opposition reduced to three seats)', '女王、总督与班达之马拉维大会党政府（反对派仅三席）')])
GT(MWI, [(1966, 1993, 'gov.party', CT, 'The MCP the only legal party under the constitution of 1966 (D2 a), Banda president for life from 1971', '依1966年宪法马拉维大会党为唯一合法政党（D2 a），1971年起班达为终身总统'),
         (1993, '', 'gov.rep.presidential', CT, 'Parties legal from the amendment after the referendum of 1993; the constitutions of 1994–1995: the president head of state and government', '1993年公投后修宪使政党合法；1994—1995年宪法：总统兼国家元首与政府首脑')])
# Mozambique
for pid_ in (PRM, MOZ):
    AS(pid_, 'language', 'lang.portuguese', 'official', 'Portuguese, the official language', '葡萄牙语，官方语言', CT)
    AS(pid_, 'language', 'lang.makhuwa', 'major', 'Makhuwa, the largest first language (about a quarter)', '马库阿语，第一语言人数最多（约四分之一）', PB)
    AS(pid_, 'ethnic_group', 'eth.makua', 'major', 'Makua (Makhuwa), the largest group, in the north', '马库阿人，最大族群，居北部', PB)
    AS(pid_, 'ethnic_group', 'eth.tsonga', 'minor', 'Tsonga (Changana, Ronga, Tswa), in the south', '聪加人（尚加纳、龙加、茨瓦），居南部', PB)
    AS(pid_, 'religion', 'rel.catholicism', 'major', 'Catholics, about 30% (state atheism under the People\'s Republic)', '天主教徒，约30%（人民共和国时期奉行国家无神论）', PB)
    AS(pid_, 'religion', 'rel.sunni_islam', 'minor', 'Sunni Muslims, about a fifth, in the north and on the coast', '逊尼派穆斯林，约五分之一，居北部与沿海', PB)
    AS(pid_, 'capital', 'place.maputo', 'seat', 'Maputo (Lourenço Marques to 1976)', '马普托（1976年前称洛伦索—马贵斯）', CT)
GT(PRM, [(1975, 1977, 'gov.party', CT, 'FRELIMO the only legal party under the constitution of 1975, a liberation front (D2 a)', '依1975年宪法莫解阵为唯一合法政党，为解放阵线（D2 a）'),
         (1977, 1990, 'gov.party.communist', CT, 'FRELIMO a Marxist-Leninist vanguard party from the Third Congress of February 1977 (dropped Marxism-Leninism in July 1989)', '自1977年2月第三次代表大会起莫解阵为马克思列宁主义先锋党（1989年7月放弃马克思列宁主义）')])
GT(MOZ, [(1990, '', 'gov.rep.semi_presidential', PB, 'President-parliamentary under the constitutions of 1990 and 2004: the president is head of state and of government and appoints the prime minister (enwiki: '
          '"semi-presidential ... head of state and head of government"); A.3 president only (S309 D1; D1 a); FRELIMO dominant', '1990与2004年宪法下之总统—议会制：总统兼国家元首与政府首脑并任命总理（英文维基：'
          '“半总统制……国家元首兼政府首脑”）；A.3仅录总统（S309 D1；D1 a）；莫解阵居主导')])
# Comoros
AS(COM, 'language', 'lang.comorian', 'predominant', 'Comorian (Shikomori), the first language of almost everyone', '科摩罗语，几乎全体人口之第一语言', CT)
AS(COM, 'language', 'lang.french', 'official', 'French, official', '法语，官方语言', CT)
AS(COM, 'language', 'lang.arabic', 'official', 'Arabic, official', '阿拉伯语，官方语言', CT)
AS(COM, 'ethnic_group', 'eth.comorian', 'predominant', 'Comorians, about 97% (WorldStatesmen)', '科摩罗人，约97%（WorldStatesmen）', PB)
AS(COM, 'religion', 'rel.sunni_islam', 'predominant', 'Sunni Muslims, about 98%; Islam the state religion (secularism under Soilih)', '逊尼派穆斯林，约98%；伊斯兰教为国教（苏瓦利赫时期世俗化）', CT)
AS(COM, 'capital', 'place.moroni', 'seat', 'Moroni', '莫罗尼', CT)
GT(COM, [(1975, 1975, 'gov.provisional', PB, 'Abdallah\'s government council and head of state pending a constitution', '阿卜杜拉之政府委员会与国家元首，待定宪法'),
         (1975, 1978, 'gov.personalist', PB, 'Ali Soilih\'s revolutionary regime resting on his person, the mercenaries and the youth militia (D3 a)', '依靠其个人、雇佣兵与青年民兵之阿里·苏瓦利赫革命政权（D3 a）'),
         (1978, 1978, 'gov.provisional', CT, 'The Politico-Military Directorate pending the constitution of 1978', '待定1978年宪法之政治军事督政府'),
         (1978, 1982, 'gov.rep.presidential', CT, 'The constitution of 1978: an elected president with a prime minister he appointed (A.3 president only; D1 a)', '1978年宪法：民选总统与其任命之总理（A.3仅录总统；D1 a）'),
         (1982, 1990, 'gov.party', CT, 'Udzima the only legal party from 8 February 1982 (D2 a; WorldStatesmen: parties banned to 1991)', '1982年2月8日起“团结”党为唯一合法政党（D2 a；WorldStatesmen：政党禁令至1991年）'),
         (1990, 1995, 'gov.rep.presidential', PB, 'Multiparty presidency; the constitution of 1992 restored a prime minister appointed and dismissed by the president (A.3 president only; D1 a)', '多党制总统；1992年宪法恢复由总统任免之总理（A.3仅录总统；D1 a）'),
         (1995, 1996, 'gov.provisional', CT, 'The Transitional Military Committee and the acting government after Denard\'s coup', '德纳尔政变后之过渡军事委员会与代理政府'),
         (1996, 1999, 'gov.rep.presidential', PB, 'The constitution of 1996, the RND the de facto state party, the prime ministers appointed by the president (D1 a)', '1996年宪法，全国发展联盟为事实上之国家党，总理由总统任命（D1 a）'),
         (1999, 2002, 'gov.military', CT, 'Azali\'s army government ruling by decree (the charter of May 1999)', '阿扎利之军政府以法令统治（1999年5月宪章）'),
         (2002, '', 'gov.rep.presidential', CT, 'The Union constitution of 2001 (amended 2009 and 2018): the president head of state and government, the islands autonomous', '2001年联盟宪法（2009与2018年修订）：总统兼国家元首与政府首脑，诸岛自治')])
# Mauritius
for pid_ in (MUR, MUS):
    AS(pid_, 'language', 'lang.english', 'official', 'English, the language of the assembly and the law', '英语，议会与法律之语言', CT)
    AS(pid_, 'language', 'lang.mauritian_creole', 'predominant', 'Mauritian Creole, the lingua franca', '毛里求斯克里奥尔语，通用语', CT)
    AS(pid_, 'language', 'lang.french', 'major', 'French, of the press and much of public life', '法语，报刊与公共生活多用', PB)
    AS(pid_, 'ethnic_group', 'eth.indian', 'majority', 'Indo-Mauritians, about two thirds (the 1972 census was the last to count communities)', '印度裔毛里求斯人，约三分之二（1972年人口普查为最后一次统计族群）', PB)
    AS(pid_, 'ethnic_group', 'eth.mauritian_creole', 'major', 'Creoles, about a quarter', '克里奥尔人，约四分之一', PB)
    AS(pid_, 'religion', 'rel.hinduism', 'majority', 'Hindus, about half', '印度教徒，约一半', PB)
    AS(pid_, 'religion', 'rel.catholicism', 'major', 'Catholics, about a quarter', '天主教徒，约四分之一', PB)
    AS(pid_, 'religion', 'rel.sunni_islam', 'minor', 'Muslims, about 17%', '穆斯林，约17%', PB)
    AS(pid_, 'capital', 'place.port_louis', 'seat', 'Port Louis', '路易港', CT)
GT(MUR, [(1968, 1992, 'gov.mon.realm', CT, 'The Queen, the governor-general and a prime minister responsible to the Legislative Assembly', '女王、总督与对立法议会负责之总理')])
GT(MUS, [(1992, '', 'gov.rep.parliamentary', CT, 'A president elected by the National Assembly and a prime minister responsible to it', '国民议会选举之总统与对其负责之总理')])
# Seychelles
AS(SYC, 'language', 'lang.seychellois_creole', 'predominant', 'Seychellois Creole (Kreol), national language from 1981, official from 1993', '塞舌尔克里奥尔语，1981年起为国语，1993年起为官方语言', CT)
AS(SYC, 'language', 'lang.english', 'official', 'English, official', '英语，官方语言', CT)
AS(SYC, 'language', 'lang.french', 'official', 'French, official', '法语，官方语言', CT)
AS(SYC, 'ethnic_group', 'eth.seychellois_creole', 'predominant', 'Seychellois Creoles, the great majority', '塞舌尔克里奥尔人，绝大多数', PB)
AS(SYC, 'religion', 'rel.catholicism', 'predominant', 'Catholics, about three quarters', '天主教徒，约四分之三', PB)
AS(SYC, 'religion', 'rel.anglicanism', 'minor', 'Anglicans, about 6%', '圣公会信徒，约6%', PB)
AS(SYC, 'capital', 'place.victoria', 'seat', 'Victoria, on Mahé', '维多利亚，位于马埃岛', CT)
GT(SYC, [(1976, 1977, 'gov.rep.semi_presidential', PB, 'The constitution of 1976: an executive president with a prime minister he appointed in the coalition (Universalis: "semi-présidentiel"; ICLA: "a presidential '
          'democracy"); A.3 president only (D1 a)', '1976年宪法：行政总统与联合政府中其任命之总理（Universalis：“半总统制”；ICLA：“总统制民主”）；A.3仅录总统（D1 a）'),
         (1977, 1979, 'gov.provisional', CT, 'René\'s rule by decree after the coup, the constitution revoked (28 June 1977), elections promised', '政变后勒内以法令统治，宪法废除（1977年6月28日），允诺选举'),
         (1979, 1991, 'gov.party', CT, 'The SPPF the only legal party under the constitution of 1979 (D2 a)', '依1979年宪法人民进步阵线为唯一合法政党（D2 a）'),
         (1991, '', 'gov.rep.presidential', CT, 'Parties legal from 27 December 1991; the constitution of 1993: the president head of state and government', '1991年12月27日起政党合法；1993年宪法：总统兼国家元首与政府首脑')])
# Anjouan
AS(ANJ, 'language', 'lang.comorian', 'predominant', 'Comorian (Shindzuani)', '科摩罗语（恩祖瓦尼方言）', CT)
AS(ANJ, 'language', 'lang.french', 'official', 'French', '法语', PB)
AS(ANJ, 'ethnic_group', 'eth.comorian', 'predominant', 'Comorians of Anjouan', '昂儒昂之科摩罗人', CT)
AS(ANJ, 'religion', 'rel.sunni_islam', 'predominant', 'Sunni Muslims', '逊尼派穆斯林', CT)
AS(ANJ, 'capital', 'place.mutsamudu', 'seat', 'Mutsamudu', '穆察穆杜', CT)
GT(ANJ, [(1997, 1999, 'gov.rep.presidential', PB, 'The provisional government of August 1997 and the constitution of 25 February 1998: a president with a prime minister', '1997年8月之临时政府与1998年2月25日宪法：总统与总理'),
         (1999, 2002, 'gov.military', CT, 'Abeid\'s national coordination and Bacar\'s junta of officers', '阿比德之全国协调与巴卡尔之军官军政府')])

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (MWR, 'official', 'Malawi', '马拉维', 1964, 1966, 'The state\'s name at independence', '独立时之国名'),
        (MWI, 'official', 'Republic of Malawi', '马拉维共和国', 1966, '', 'Dziko la Malaŵi in Chichewa', '奇切瓦语Dziko la Malaŵi'),
        (PRM, 'official', 'República Popular de Moçambique', '莫桑比克人民共和国（葡萄牙语）', 1975, 1990, 'The Portuguese official name', '葡萄牙语正式名称'),
        (MOZ, 'official', 'República de Moçambique', '莫桑比克共和国（葡萄牙语）', 1990, '', 'The Portuguese official name', '葡萄牙语正式名称'),
        (COM, 'official', 'Comorian Republic', '科摩罗共和国（1977—1978年称号）', 1977, 1978, 'République comorienne, from 13 May 1977 (WorldStatesmen)', 'République comorienne，1977年5月13日起（WorldStatesmen）'),
        (MUR, 'official', 'Mauritius', '毛里求斯', 1968, 1992, 'The state\'s name as a realm', '王国时期之国名'),
        (MUS, 'official', 'Republic of Mauritius', '毛里求斯共和国', 1992, '', 'République de Maurice; Repiblik Moris in Creole', 'République de Maurice；克里奥尔语Repiblik Moris'),
        (SYC, 'official', 'Republic of Seychelles', '塞舌尔共和国', 1976, '', 'Repiblik Sesel in Creole', '克里奥尔语Repiblik Sesel'),
        (ANJ, 'official', 'État d\'Anjouan', '昂儒昂国（法语）', 1997, 2002, 'The French official name (also Ndzuwani, Nzwani)', '法语正式名称（亦称恩祖瓦尼）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
UNP = lambda c, y: (f'UN estimate for {y} (enwiki "Demographics of {c}")', f'联合国{y}年估计（英文维基“{c}人口”）')
def M(a, ay, aen, azh, ac, p, py, pen, pzh, pm='published', pc=PB, am=None):
    return (a, ay, aen, azh, ac, p, py, pen, pzh, pm, pc, am)
MA = ('enwiki "Malawi": 118,484 km², with Lake Malawi\'s waters; Cliopatria\'s "Malawi" 92.8 (land)', '英文维基“Malawi”：118,484平方公里，含马拉维湖水域；Cliopatria“Malawi”为92.8（陆地）')
ZA = ('enwiki "Mozambique": 801,537 km²; Cliopatria\'s "Mozambique" 784.0', '英文维基“Mozambique”：801,537平方公里；Cliopatria“Mozambique”为784.0')
KA = ('enwiki "Comoros": 1,659 km² for Grande Comore, Anjouan and Mohéli (Mayotte excluded); no Cliopatria layer', '英文维基“Comoros”：大科摩罗、昂儒昂与莫埃利共1,659平方公里（不含马约特）；Cliopatria无图层')
KB = ('1,659 km² less Anjouan\'s 424 km² (enwiki "Anjouan"), held by the State of Anjouan (P02370)', '1,659平方公里减昂儒昂424平方公里（英文维基“Anjouan”），后者为昂儒昂国所据（P02370）')
UA = ('enwiki "Mauritius": 2,040 km² with Rodrigues and the outer islands; Cliopatria\'s "Mauritius" 2.4', '英文维基“Mauritius”：含罗德里格斯与外岛2,040平方公里；Cliopatria“Mauritius”为2.4')
YA = ('enwiki "Seychelles": 457 km²; Cliopatria\'s "Seychelles" 0.26', '英文维基“Seychelles”：457平方公里；Cliopatria“Seychelles”为0.26')
AA = ('enwiki "Anjouan": 424 km²', '英文维基“Anjouan”：424平方公里')
CEN = lambda y, n: (f'census of {y}: {n} (enwiki "Demographics of the Comoros")', f'{y}年人口普查：{n}（英文维基“科摩罗人口”）')
DER = lambda txt, ztxt: (txt, ztxt)
MEAS = {
    MWR: [M(118.484, 1965, *MA, CT, 4.089, 1965, *UNP('Malawi', 1965))],
    MWI: [M(118.484, 1980, *MA, CT, 6.267, 1980, *UNP('Malawi', 1980)), M(118.484, 1993, *MA, CT, 10.257, 1993, *UNP('Malawi', 1993)),
          M(118.484, 2000, *MA, CT, 11.229, 2000, *UNP('Malawi', 2000)), M(118.484, 2010, *MA, CT, 14.718, 2010, *UNP('Malawi', 2010)),
          M(118.484, 2018, *MA, CT, 18.368, 2018, *UNP('Malawi', 2018)),
          M(118.484, 2022, *MA, CT, 20.794, 2022, 'estimate for 2022 in enwiki "Demographics of Malawi" (infobox)', '英文维基“马拉维人口”信息框2022年估计'),
          M(118.484, 2025, *MA, CT, 22.224, 2025, 'estimate for July 2025 in enwiki "Malawi"', '英文维基“Malawi”2025年7月估计')],
    PRM: [M(801.537, 1976, *ZA, CT, 10.019, 1976, *UNP('Mozambique', 1976)), M(801.537, 1980, *ZA, CT, 11.414, 1980, *UNP('Mozambique', 1980)),
          M(801.537, 1988, *ZA, CT, 12.957, 1988, *UNP('Mozambique', 1988))],
    MOZ: [M(801.537, 1997, *ZA, CT, 16.522, 1997, *UNP('Mozambique', 1997)), M(801.537, 2010, *ZA, CT, 23.074, 2010, *UNP('Mozambique', 2010)),
          M(801.537, 2020, *ZA, CT, 30.784, 2020, *UNP('Mozambique', 2020)),
          M(801.537, 2025, *ZA, CT, 35.5, 2025, 'derived for 2025 from the UN estimate for 2023 (33.635 million) at about 2.8% a year', '据联合国2023年估计（33.635百万）按年增约2.8%推算至2025年', 'derived', PB)],
    COM: [M(1.659, 1975, *KA, CT, 0.295, 1975, 'derived for 1975 from the census of 1980 (335,150) at about 2.6% a year', '据1980年人口普查（335,150）按年增约2.6%回推至1975年', 'derived', PB),
          M(1.659, 1977, *KA, CT, 0.31, 1977, 'derived for 1977 from the census of 1980 (335,150) at about 2.6% a year', '据1980年人口普查（335,150）按年增约2.6%回推至1977年', 'derived', PB),
          M(1.659, 1978, *KA, CT, 0.318, 1978, 'derived for 1978 from the census of 1980 (335,150) at about 2.6% a year', '据1980年人口普查（335,150）按年增约2.6%回推至1978年', 'derived', PB),
          M(1.659, 1980, *KA, CT, 0.335, 1980, *CEN(1980, '335,150'), 'census', CT),
          M(1.659, 1985, *KA, CT, 0.382, 1985, 'interpolated for 1985 between the censuses of 1980 and 1991', '据1980与1991年人口普查插值至1985年', 'derived', PB),
          M(1.659, 1991, *KA, CT, 0.447, 1991, *CEN(1991, '446,817'), 'census', CT),
          M(1.659, 1995, *KA, CT, 0.486, 1995, 'interpolated for 1995 between the censuses of 1991 and 2003', '据1991与2003年人口普查插值至1995年', 'derived', PB),
          M(1.659, 1996, *KA, CT, 0.496, 1996, 'interpolated for 1996 between the censuses of 1991 and 2003, before the secessions', '据1991与2003年人口普查插值至1996年，分离之前', 'derived', PB),
          M(1.235, 2000, *KB, PB, 0.31, 2000, 'derived for 2000: the interpolated total (0.55 million) less Anjouan (about 0.24 million)', '推算之2000年：插值总数（0.55百万）减昂儒昂（约0.24百万）', 'derived', DP),
          M(1.659, 2003, *KA, CT, 0.576, 2003, *CEN(2003, '575,660'), 'census', CT),
          M(1.659, 2010, *KA, CT, 0.735, 2010, 'estimate for 2010 in enwiki "Demographics of the Comoros" (734,750)', '英文维基“科摩罗人口”2010年估计（734,750）'),
          M(1.659, 2020, *KA, CT, 0.897, 2020, 'official estimate for 1 July 2020 (897,219; enwiki "Demographics of the Comoros")', '2020年7月1日官方估计（897,219；英文维基“科摩罗人口”）')],
    MUR: [M(2.04, 1975, *UA, CT, 0.892, 1975, 'average population for 1975 in enwiki "Demographics of Mauritius" (892,045)', '英文维基“毛里求斯人口”1975年平均人口（892,045）'),
          M(2.04, 1987, *UA, CT, 1.036, 1987, 'average population for 1987 in enwiki "Demographics of Mauritius" (1,036,082)', '英文维基“毛里求斯人口”1987年平均人口（1,036,082）')],
    MUS: [M(2.04, 2000, *UA, CT, 1.187, 2000, 'average population for 2000 in enwiki "Demographics of Mauritius" (1,186,873)', '英文维基“毛里求斯人口”2000年平均人口（1,186,873）'),
          M(2.04, 2010, *UA, CT, 1.25, 2010, 'average population for 2010 in enwiki "Demographics of Mauritius" (1,250,400)', '英文维基“毛里求斯人口”2010年平均人口（1,250,400）'),
          M(2.04, 2018, *UA, CT, 1.257, 2018, 'average population for 2018 in enwiki "Demographics of Mauritius" (1,256,843)', '英文维基“毛里求斯人口”2018年平均人口（1,256,843）'),
          M(2.04, 2025, *UA, CT, 1.244, 2025, 'average population for 2025 in enwiki "Demographics of Mauritius" (1,243,741)', '英文维基“毛里求斯人口”2025年平均人口（1,243,741）')],
    SYC: [M(0.457, 1976, *YA, CT, 0.061, 1976, 'population for 1976 in enwiki "Demographics of Seychelles" (60,504)', '英文维基“塞舌尔人口”1976年人口（60,504）'),
          M(0.457, 1978, *YA, CT, 0.062, 1978, 'population for 1978 in enwiki "Demographics of Seychelles" (62,150)', '英文维基“塞舌尔人口”1978年人口（62,150）'),
          M(0.457, 1985, *YA, CT, 0.065, 1985, 'population for 1985 in enwiki "Demographics of Seychelles" (65,244)', '英文维基“塞舌尔人口”1985年人口（65,244）'),
          M(0.457, 2005, *YA, CT, 0.083, 2005, 'population for 2005 in enwiki "Demographics of Seychelles" (82,858)', '英文维基“塞舌尔人口”2005年人口（82,858）'),
          M(0.457, 2023, *YA, CT, 0.12, 2023, 'population for 2023 in enwiki "Demographics of Seychelles" (119,773, with resident foreign workers)', '英文维基“塞舌尔人口”2023年人口（119,773，含常住外籍劳工）'),
          M(0.457, 2025, *YA, CT, 0.122, 2025, 'derived for 2025 from the figure for 2024 (121,354) at about 0.6% a year', '据2024年数字（121,354）按年增约0.6%推算至2025年', 'derived', PB)],
    ANJ: [M(0.424, 1998, *AA, CT, 0.227, 1998, 'derived for 1998 from enwiki\'s "around 277,500" for 2006 at about 2.5% a year', '据英文维基2006年“约277,500”按年增约2.5%回推至1998年', 'derived', PB),
          M(0.424, 2001, *AA, CT, 0.245, 2001, 'derived for 2001 from enwiki\'s "around 277,500" for 2006 at about 2.5% a year', '据英文维基2006年“约277,500”按年增约2.5%回推至2001年', 'derived', PB)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
ALL = OLD + NEWP
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), (a, ay, aen, azh, ac, p, py, pen, pzh, pm, pc, am) in zip(rows_, MEAS[pid_]):
        assert s <= ay <= e and s <= py <= e, (sid, s, e, ay, py)
        MS(sid, a, ay, am or 'published', SRC[pid_], ac, aen, azh, p, py, pm, SRC[pid_], pc, pen, pzh)
        OURS.add(sid)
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
    kw.setdefault('certainty', CT)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
    return EV_IDS[-1]
# Malawi
ev('Independence of Malawi', '马拉维独立', 'evt.independence', 1964, 1964, [(MWR, 'party', ST_), (UK, 'party', '')],
   'Nyasaland became independent as Malawi on 6 July 1964, a Commonwealth realm with Hastings Banda as prime minister, after the dissolution of the Federation of Rhodesia and Nyasaland (31 December 1963).',
   '罗得西亚与尼亚萨兰联邦解散（1963年12月31日）后，尼亚萨兰于1964年7月6日以马拉维之名独立，为英联邦王国，海斯廷斯·班达任总理。', SRC[MWR])
ev('Malawi cabinet crisis of 1964', '1964年马拉维内阁危机', 'evt.revolt', 1964, 1965, [(MWR, 'party', PH_)],
   'Ministers who opposed Banda\'s autocracy confronted him (26 August 1964) and were dismissed or resigned (September 1964); Henry Chipembere\'s armed rising failed (February 1965).',
   '反对班达专断之部长与其对峙（1964年8月26日），遭罢免或辞职（1964年9月）；亨利·奇彭贝雷之武装起事失败（1965年2月）。', SRC[MWR])
ev('Proclamation of the Republic of Malawi', '马拉维共和国宣告成立', 'evt.constitution', 1966, 1966, [(MWR, 'party', EN_), (MWI, 'party', ST_)],
   'The republican constitution took effect on 6 July 1966: Banda became president and the Malawi Congress Party the only legal party.', '共和宪法于1966年7月6日生效：班达任总统，马拉维大会党为唯一合法政党。', SRC[MWI])
ev('Banda made president for life', '班达成为终身总统', 'evt.reform', 1971, 1971, [(MWI, 'party', '')],
   'After the MCP declared him its life president (1970), a constitutional amendment made Banda president of Malawi for life (1971).', '马拉维大会党宣布其为终身主席（1970年）后，宪法修正案使班达成为马拉维终身总统（1971年）。', SRC[MWI])
ev('Malawian multiparty referendum of 1993', '1993年马拉维多党制公投', 'evt.election', 1993, 1993, [(MWI, 'party', PH_)],
   'On 14 June 1993 about 63% voted for multiparty democracy; the constitution was amended to allow parties, opening the way to the elections of 1994.', '1993年6月14日约63%选民赞成多党民主；修宪允许政党，为1994年选举铺路。', SRC[MWI])
ev('Malawian general election of 1994', '1994年马拉维大选', 'evt.election', 1994, 1994, [(MWI, 'party', PH_)],
   'The first multiparty elections (17 May 1994) were won by Bakili Muluzi of the UDF, who took office on 21 May 1994; Banda conceded.', '首次多党选举（1994年5月17日）由联合民主阵线之巴基利·穆卢齐获胜，其于1994年5月21日就职；班达承认落败。', SRC[MWI])
ev('Annulment of the Malawian presidential election of 2019', '2019年马拉维总统选举被宣告无效', 'evt.election', 2020, 2020, [(MWI, 'party', PH_)],
   'The Constitutional Court annulled Mutharika\'s re-election of May 2019 for irregularities (3 February 2020), the Supreme Court upheld it (8 May 2020), and Lazarus Chakwera won the re-run of 23 June 2020.',
   '宪法法院以舞弊为由宣告穆塔里卡2019年5月连任无效（2020年2月3日），最高法院维持（2020年5月8日），拉扎勒斯·查克维拉赢得2020年6月23日之重选。', SRC[MWI])
ev('Malawian general election of 2025', '2025年马拉维大选', 'evt.election', 2025, 2025, [(MWI, 'party', PH_)],
   'Peter Mutharika won the election of 16 September 2025 with 56.8% against President Chakwera, who conceded on 24 September; Mutharika took office on 4 October 2025.',
   '彼得·穆塔里卡以56.8%得票赢得2025年9月16日选举，查克维拉总统于9月24日承认落败；穆塔里卡于2025年10月4日就职。', SRC[MWI])
# Mozambique
ev('Independence of Mozambique', '莫桑比克独立', 'evt.independence', 1975, 1975, [(PRM, 'party', ST_), (POR, 'party', '')],
   'Under the Lusaka Accord (7 September 1974) Portugal handed power to FRELIMO; the People\'s Republic of Mozambique was proclaimed on 25 June 1975 with Samora Machel as president.',
   '依《卢萨卡协议》（1974年9月7日），葡萄牙将权力移交莫解阵；1975年6月25日莫桑比克人民共和国宣告成立，萨莫拉·马谢尔任总统。', SRC[PRM])
ev('Third Congress of FRELIMO', '莫解阵第三次代表大会', 'evt.congress', 1977, 1977, [(PRM, 'party', PH_)],
   'The Third Congress at Maputo (3–7 February 1977) turned the liberation front into the FRELIMO Party, a Marxist-Leninist vanguard party.', '马普托之第三次代表大会（1977年2月3—7日）将解放阵线改组为莫解阵党，即马克思列宁主义先锋党。', SRC[PRM])
ev('Mozambican Civil War', '莫桑比克内战', 'evt.civil_war', 1977, 1992, [(PRM, 'party', ''), (MOZ, 'party', '')],
   'RENAMO, created with Rhodesian and later South African backing, fought the FRELIMO government from 1977 until the Rome accords of 4 October 1992; about a million people died.',
   '在罗得西亚及其后南非支持下组建之莫抵运自1977年起与莫解阵政府作战，至1992年10月4日罗马协议止；约百万人死亡。', SRC[PRM], start_precision=CA)
ev('Nkomati Accord', '恩科马蒂协议', 'evt.treaty', 1984, 1984, [(PRM, 'party', '')],
   'Machel and P. W. Botha signed a non-aggression pact at Komatipoort (16 March 1984): Mozambique would expel the ANC and South Africa stop aiding RENAMO.', '马谢尔与P·W·博塔于科马蒂普特签署互不侵犯条约（1984年3月16日）：莫桑比克驱逐非国大，南非停止援助莫抵运。', SRC[PRM])
ev('Constitution of Mozambique of 1990', '1990年莫桑比克宪法', 'evt.constitution', 1990, 1990, [(PRM, 'party', EN_), (MOZ, 'party', ST_)],
   'The constitution of 30 November 1990 introduced multiparty democracy and a market economy and renamed the state the Republic of Mozambique.', '1990年11月30日宪法实行多党民主与市场经济，并改国号为莫桑比克共和国。', SRC[MOZ])
ev('Rome General Peace Accords', '罗马全面和平协议', 'evt.treaty', 1992, 1992, [(MOZ, 'party', '')],
   'Chissano and Afonso Dhlakama signed the peace accords in Rome on 4 October 1992, mediated by the Community of Sant\'Egidio; ONUMOZ supervised the demobilisation and the elections of 1994.',
   '希萨诺与阿丰索·德拉卡马于1992年10月4日在圣艾智德团体斡旋下于罗马签署和平协议；联合国莫桑比克行动监督复员与1994年选举。', SRC[MOZ])
ev('Insurgency in Cabo Delgado', '德尔加杜角省叛乱', 'evt.revolt', 2017, '', [(MOZ, 'affected', PH_)],
   'An Islamist insurgency linked to the Islamic State began with the attack on Mocímboa da Praia (5 October 2017), drove out the gas project (2021) and brought Rwandan and SADC troops.',
   '与“伊斯兰国”有关之伊斯兰叛乱始于袭击莫辛布瓦—达普拉亚（2017年10月5日），迫使天然气项目撤离（2021年），引来卢旺达与南共体部队。', SRC[MOZ], end_precision='')
ev('Mozambican post-election protests of 2024–2025', '2024—2025年莫桑比克选后抗议', 'evt.revolt', 2024, 2025, [(MOZ, 'party', PH_)],
   'Venâncio Mondlane\'s supporters protested against the official results of the election of 9 October 2024; some 300–400 people were killed before and after Chapo\'s inauguration (15 January 2025).',
   '韦南西奥·蒙德拉内之支持者抗议2024年10月9日选举之官方结果；查波就职（2025年1月15日）前后约三四百人死亡。', SRC[MOZ], certainty=PB)
# Comoros
ev('Comorian declaration of independence', '科摩罗宣布独立', 'evt.independence', 1975, 1975, [(COM, 'party', ST_), ('P01157', 'party', '')],
   'The Chamber of Deputies declared the Comoros independent on 6 July 1975 after France proposed that each island decide; Mayotte, which had voted against, stayed French.',
   '法国提议各岛自决后，众议院于1975年7月6日宣布科摩罗独立；曾投票反对之马约特仍属法国。', SRC[COM])
ev('Comorian coup of 1975', '1975年科摩罗政变', 'evt.coup', 1975, 1975, [(COM, 'party', PH_)],
   'Ali Soilih, with Bob Denard\'s mercenaries, overthrew Ahmed Abdallah on 3 August 1975; a National Council of the Revolution under Said Mohamed Jaffar took power.', '阿里·苏瓦利赫借鲍勃·德纳尔之雇佣兵于1975年8月3日推翻艾哈迈德·阿卜杜拉；赛义德·穆罕默德·贾法尔主持之全国革命委员会掌权。', SRC[COM])
ev('Comorian coup of 1978', '1978年科摩罗政变', 'evt.coup', 1978, 1978, [(COM, 'party', PH_)],
   'Denard\'s mercenaries landed at Itsandra and overthrew Ali Soilih (13 May 1978), who was killed on 29 May; Ahmed Abdallah and Mohamed Ahmed became co-presidents.', '德纳尔之雇佣兵于伊赞德拉登陆，推翻阿里·苏瓦利赫（1978年5月13日），后者于5月29日遇害；艾哈迈德·阿卜杜拉与穆罕默德·艾哈迈德任联合总统。', SRC[COM])
ev('Constitution of the Federal Islamic Republic of the Comoros', '科摩罗伊斯兰联邦共和国宪法', 'evt.constitution', 1978, 1978, [(COM, 'party', PH_)],
   'A referendum approved the constitution of the Federal Islamic Republic (1 October 1978), and Abdallah was elected president unopposed (25 October 1978).', '公投通过伊斯兰联邦共和国宪法（1978年10月1日），阿卜杜拉无对手当选总统（1978年10月25日）。', SRC[COM])
ev('Comorian one-party state of 1982', '1982年科摩罗一党制', 'evt.reform', 1982, 1982, [(COM, 'party', PH_)],
   'Abdallah banned all parties and founded the Comorian Union for Progress (Udzima) as the only legal party (8 February 1982).', '阿卜杜拉禁止一切政党，并成立科摩罗进步联盟（“团结”）为唯一合法政党（1982年2月8日）。', SRC[COM])
ev('Assassination of Ahmed Abdallah', '艾哈迈德·阿卜杜拉遇刺', 'evt.assassination', 1989, 1989, [(COM, 'party', '')],
   'President Abdallah was shot dead in his residence on 26 November 1989, probably by Denard\'s guards; Said Mohamed Djohar became interim president and France and South Africa forced Denard out.',
   '阿卜杜拉总统于1989年11月26日在官邸遭枪杀，凶手或为德纳尔之卫兵；赛义德·穆罕默德·乔哈尔任临时总统，法国与南非迫使德纳尔离开。', SRC[COM])
ev('Comorian presidential election of 1990', '1990年科摩罗总统选举', 'evt.election', 1990, 1990, [(COM, 'party', PH_)],
   'Djohar won the contested presidential election of March 1990 against Mohamed Taki and took office on 20 March 1990.', '乔哈尔于1990年3月有竞争之总统选举中击败穆罕默德·塔基，于1990年3月20日就职。', SRC[COM])
ev('Comorian coup of 1995', '1995年科摩罗政变', 'evt.coup', 1995, 1995, [(COM, 'party', PH_)],
   'Denard\'s mercenaries seized Moroni and deposed Djohar (28 September 1995); French troops ended the coup in Operation Azalée (4–5 October 1995) and took Denard to France.', '德纳尔之雇佣兵攻占莫罗尼并废黜乔哈尔（1995年9月28日）；法军以“杜鹃花行动”平定政变（1995年10月4—5日）并将德纳尔押往法国。', SRC[COM])
ev('Comorian presidential election of 1996', '1996年科摩罗总统选举', 'evt.election', 1996, 1996, [(COM, 'party', PH_)],
   'Mohamed Taki Abdoulkarim won the elections of March 1996 and took office on 25 March 1996.', '穆罕默德·塔基·阿卜杜勒卡里姆赢得1996年3月选举，于1996年3月25日就职。', SRC[COM])
ev('Secession of Anjouan and Mohéli', '昂儒昂与莫埃利之分离', 'evt.revolt', 1997, 1997, [(COM, 'party', ''), (ANJ, 'party', ST_)],
   'Anjouan declared independence on 3 August 1997 and Mohéli on 11 August; a Comorian landing on Anjouan was repulsed (3 September 1997), and Anjouan voted for independence (26 October 1997).',
   '昂儒昂于1997年8月3日、莫埃利于8月11日宣布独立；科摩罗于昂儒昂之登陆被击退（1997年9月3日），昂儒昂公投支持独立（1997年10月26日）。', X2(SRC[COM], ANSRC))
ev('Comorian coup of 1999', '1999年科摩罗政变', 'evt.coup', 1999, 1999, [(COM, 'party', PH_)],
   'Colonel Azali Assoumani overthrew the interim president Massounde in a bloodless coup (30 April 1999), after riots against Anjouanese residents of Grande Comore.', '阿扎利·阿苏马尼上校于针对大科摩罗之昂儒昂居民之骚乱后，以不流血政变推翻临时总统马松德（1999年4月30日）。', SRC[COM])
ev('Fomboni Agreement', '丰博尼协议', 'evt.treaty', 2001, 2001, [(COM, 'party', ''), (ANJ, 'party', '')],
   'Azali\'s government and the Anjouan authorities signed the framework agreement at Fomboni (17 February 2001) for a new union with autonomous islands, approved in the referendum of 23 December 2001.',
   '阿扎利政府与昂儒昂当局于丰博尼签署框架协议（2001年2月17日），建立诸岛自治之新联盟，2001年12月23日公投通过。', X2(SRC[COM], ANSRC))
ev('Union of the Comoros', '科摩罗联盟成立', 'evt.constitution', 2002, 2002, [(COM, 'party', PH_), (ANJ, 'party', EN_)],
   'The Union constitution took effect (21 January 2002); the islands adopted their own constitutions (March–April 2002), Anjouan rejoined, and Azali was elected Union president (inaugurated 26 May 2002).',
   '联盟宪法生效（2002年1月21日）；诸岛通过各自宪法（2002年3—4月），昂儒昂重归，阿扎利当选联盟总统（2002年5月26日就职）。', X2(SRC[COM], ANSRC))
ev('Invasion of Anjouan', '入侵昂儒昂', 'evt.invasion', 2008, 2008, [(COM, 'party', '')],
   'Comorian and African Union troops landed on Anjouan (25 March 2008) and ended Mohamed Bacar\'s defiance of the Union; Bacar fled to Mayotte.', '科摩罗与非洲联盟部队登陆昂儒昂（2008年3月25日），结束穆罕默德·巴卡尔对联盟之抗命；巴卡尔逃往马约特。', SRC[COM])
ev('Comorian constitutional referendum of 2018', '2018年科摩罗修宪公投', 'evt.election', 2018, 2018, [(COM, 'party', '')],
   'The referendum of 30 July 2018, boycotted by the opposition, allowed two consecutive five-year presidential terms and ended the rotation among the islands.', '2018年7月30日公投（反对派抵制）允许总统连任两届五年并终止诸岛轮任。', SRC[COM])
# Mauritius
ev('Independence of Mauritius', '毛里求斯独立', 'evt.independence', 1968, 1968, [(MUR, 'party', ST_), (UK, 'party', '')],
   'Mauritius became independent as a Commonwealth realm on 12 March 1968 under Sir Seewoosagur Ramgoolam, after the communal riots of 1965–1968; the Chagos had been detached in 1965.',
   '1965—1968年族群骚乱后，毛里求斯于1968年3月12日在西沃萨古尔·拉姆古兰爵士领导下以英联邦王国独立；查戈斯群岛已于1965年被分离。', SRC[MUR])
ev('Mauritian general election of 1982', '1982年毛里求斯大选', 'evt.election', 1982, 1982, [(MUR, 'party', PH_)],
   'The MMM–PSM alliance won all 60 elected seats on the island (11 June 1982), and Anerood Jugnauth became prime minister.', '毛里求斯战斗党—毛里求斯社会党联盟赢得本岛全部60个民选议席（1982年6月11日），阿内罗德·贾格纳特任总理。', SRC[MUR])
ev('Mauritius becomes a republic', '毛里求斯改行共和', 'evt.constitution', 1992, 1992, [(MUR, 'party', EN_), (MUS, 'party', ST_)],
   'A constitutional amendment made Mauritius a republic within the Commonwealth on 12 March 1992; the last governor-general, Sir Veerasamy Ringadoo, became its first president.', '修宪使毛里求斯于1992年3月12日成为英联邦内共和国；末任总督维拉萨米·林加杜爵士成为首任总统。', SRC[MUS])
ev('Mauritian general election of 2005', '2005年毛里求斯大选', 'evt.election', 2005, 2005, [(MUS, 'party', PH_)],
   'Navin Ramgoolam\'s Alliance Sociale won the election of 3 July 2005, and he became prime minister again (5 July 2005).', '纳文·拉姆古兰之社会联盟赢得2005年7月3日选举，其再任总理（2005年7月5日）。', SRC[MUS])
ev('Mauritian general election of 2014', '2014年毛里求斯大选', 'evt.election', 2014, 2014, [(MUS, 'party', PH_)],
   'The MSM-led Alliance Lepep defeated the Labour–MMM alliance (10 December 2014), and Sir Anerood Jugnauth became prime minister.', '社会主义战斗运动领导之人民联盟击败工党—战斗党联盟（2014年12月10日），阿内罗德·贾格纳特爵士任总理。', SRC[MUS])
ev('Mauritian general election of 2024', '2024年毛里求斯大选', 'evt.election', 2024, 2024, [(MUS, 'party', PH_)],
   'The Alliance du Changement won 60 of the 62 elected seats (10 November 2024), and Navin Ramgoolam became prime minister for the fourth time (13 November 2024).', '变革联盟赢得62个民选议席中之60席（2024年11月10日），纳文·拉姆古兰第四次任总理（2024年11月13日）。', SRC[MUS])
ev('Chagos Archipelago agreement', '查戈斯群岛协定', 'evt.treaty', 2025, 2025, [(MUS, 'party', ''), (UK, 'party', '')],
   'Britain and Mauritius signed a treaty (22 May 2025) recognising Mauritian sovereignty over the Chagos Archipelago with a 99-year lease of Diego Garcia; Britain shelved its ratification in April 2026.',
   '英国与毛里求斯签署条约（2025年5月22日），承认毛里求斯对查戈斯群岛之主权并租借迪戈加西亚99年；英国于2026年4月搁置批准。', SRC[MUS])
# Seychelles
ev('Independence of Seychelles', '塞舌尔独立', 'evt.independence', 1976, 1976, [(SYC, 'party', ST_), (UK, 'party', '')],
   'Seychelles became an independent republic within the Commonwealth on 29 June 1976, with James Mancham as president and France-Albert René as prime minister.', '塞舌尔于1976年6月29日成为英联邦内独立共和国，詹姆斯·曼卡姆任总统，弗朗斯—阿尔贝·勒内任总理。', SRC[SYC])
ev('1977 Seychelles coup d\'état', '1977年塞舌尔政变', 'evt.coup', 1977, 1977, [(SYC, 'party', PH_)],
   'SPUP supporters trained in Tanzania overthrew Mancham while he was in London (4–5 June 1977); René was sworn in as president and ruled by decree.', '在坦桑尼亚受训之塞舌尔人民联合党支持者趁曼卡姆在伦敦推翻之（1977年6月4—5日）；勒内宣誓就任总统并以法令统治。', SRC[SYC])
ev('Constitution of Seychelles of 1979', '1979年塞舌尔宪法', 'evt.constitution', 1979, 1979, [(SYC, 'party', PH_)],
   'The constitution approved on 26 March 1979 made the SPPF the only party; René was elected president unopposed in June 1979.', '1979年3月26日通过之宪法使人民进步阵线为唯一政党；勒内于1979年6月无对手当选总统。', SRC[SYC])
ev('1981 Seychelles coup attempt', '1981年塞舌尔政变未遂', 'evt.coup', 1981, 1981, [(SYC, 'party', '')],
   'Mike Hoare\'s South African-backed mercenaries, posing as a rugby club, were discovered at the airport (25 November 1981) and escaped in a hijacked Air India airliner.', '迈克·霍尔领导、南非支持之雇佣兵伪装成橄榄球俱乐部，于机场被识破（1981年11月25日），劫持印度航空客机逃离。', SRC[SYC])
ev('Restoration of multiparty politics in Seychelles', '塞舌尔恢复多党政治', 'evt.reform', 1991, 1993, [(SYC, 'party', PH_)],
   'René announced a return to multiparty politics (4 December 1991); the constitution was amended to register parties (27 December 1991), and a new constitution was approved in June 1993.',
   '勒内宣布恢复多党政治（1991年12月4日）；修宪允许政党登记（1991年12月27日），1993年6月通过新宪法。', SRC[SYC])
ev('Seychellois presidential election of 2020', '2020年塞舌尔总统选举', 'evt.election', 2020, 2020, [(SYC, 'party', PH_)],
   'Wavel Ramkalawan of the LDS defeated President Faure (22–24 October 2020), the first opposition victory since independence.', '塞舌尔民主联盟之瓦维尔·拉姆卡拉旺击败富尔总统（2020年10月22—24日），为独立以来反对派首次胜选。', SRC[SYC])
ev('Seychellois presidential election of 2025', '2025年塞舌尔总统选举', 'evt.election', 2025, 2025, [(SYC, 'party', PH_)],
   'Patrick Herminie of United Seychelles defeated President Ramkalawan in the run-off of October 2025 and took office on 26 October 2025.', '联合塞舌尔之帕特里克·埃尔米尼于2025年10月决选中击败拉姆卡拉旺总统，于2025年10月26日就职。', SRC[SYC])
# Anjouan
ev('Anjouanese coup of 2001', '2001年昂儒昂政变', 'evt.coup', 2001, 2001, [(ANJ, 'party', '')],
   'Army and gendarmerie officers overthrew Said Abeid (9 August 2001); Mohamed Bacar emerged as head of the junta (24 August) and negotiated Anjouan\'s return under the Fomboni framework.',
   '军队与宪兵军官推翻赛义德·阿比德（2001年8月9日）；穆罕默德·巴卡尔成为军政府首脑（8月24日），依丰博尼框架谈判昂儒昂之重归。', ANSRC)

# ------------------------------------------------------------------ 8. records (exclusions.csv): Mohéli (D5 a)
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh, region='reg.east_africa'):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=region, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S334)', reason_zh=rzh + '（S334）'))
X('Democratic Republic of Mwali (Mohéli\'s secession, 1997–1998)', '姆瓦利民主共和国（莫埃利分离，1997—1998年）', 1997, 1998, XA, CA, 'i3', COM, ANSRC,
  'Tested on I3 under the v1.57 note (S322 C078; S334 D5 a). Mohéli declared its independence on 11 August 1997, a week after Anjouan, with Said Mohamed Soefou as president and '
  'Soidri Ahmed as prime minister (WorldStatesmen: "Democratic Republic of Mwali"), but rejoined the Comoros in 1998 (WorldStatesmen, enwiki "Mohéli"), within about a year and '
  'without a constitution or a defended frontier of its own: under the year I3 asks. Under b it would be deferred to the Stage 3 close with the insurgent re-check',
  '依v1.57说明检验I3（S322 C078；S334 D5 a）。莫埃利于1997年8月11日即昂儒昂之后一周宣布独立，以赛义德·穆罕默德·苏福为总统、索伊德里·艾哈迈德为总理（WorldStatesmen：“姆瓦利民主共和国”），'
  '然于1998年重归科摩罗（WorldStatesmen；英文维基“Mohéli”），约一年之内，且无自己之宪法与守御之边界：不及I3所要求之一年。依b，将随叛乱运动复核暂缓至第三阶段收尾')

# ------------------------------------------------------------------ 9. relations: the successions are in the data (P01198 → P01214, P01252 → P01301, P01216 → P01333); Anjouan above

# ------------------------------------------------------------------ 10. administrations (W10; S322 C064)
AD = []
AD.append(d.add_administration(name_en='Dutch Mauritius (1638–1710)', name_zh='荷属毛里求斯（1638—1710年）', type='colony', start=1638, end=1710, start_precision=XA, end_precision=XA,
    admin_polity_ids=NLD, native_polity_id='', present_day_codes='MUS', wikidata='Q5245668', certainty=CT, source=X2(W, MUW, WSU),
    note_en='W10 (S334; S322 C064): the Dutch East India Company\'s settlement at Grand Port under Cornelius Gooyer (7 May 1638), subordinate to the Cape from 1664, abandoned in '
            '1658–1664 and finally on 17 February 1710, after the ebony trade, the escape of slaves and the cyclones; the dodo died out in its time.',
    note_zh='W10（S334；S322 C064）：荷兰东印度公司于大港之定居点，由科内利斯·胡耶尔建立（1638年5月7日），1664年起隶属开普，1658—1664年一度放弃，1710年2月17日最终放弃，乌木贸易、奴隶逃亡与气旋'
            '为其背景；渡渡鸟于此期间灭绝。'))
AD.append(d.add_administration(name_en='Isle de France (1715–1810)', name_zh='法兰西岛（1715—1810年）', type='colony', start=1715, end=1810, start_precision=XA, end_precision=XA,
    admin_polity_ids=X2(FR0, FR1, FR2), native_polity_id='', present_day_codes='MUS;SYC', wikidata='Q12060804', certainty=CT, source=X2(W, MUW, WSU, SYW, WSY),
    note_en='W10 (S334; S322 C064): Mauritius claimed for France (27 August 1715) and settled from 1721 under the Compagnie des Indes, governed by Mahé de La Bourdonnais (1735–1746), '
            'a crown colony from 14 July 1767 with Bourbon (Réunion), its dependencies including Rodrigues and the Seychelles (claimed 1756, settled from 1770); the colonial '
            'assembly ignored the abolition of slavery (1794–1803); the privateers\' base until the British conquest (Port Louis surrendered 3 December 1810).',
    note_zh='W10（S334；S322 C064）：毛里求斯为法国所宣布占有（1715年8月27日），1721年起由印度公司开发，马埃·德·拉布尔多内治理（1735—1746年），1767年7月14日起与波旁岛（留尼汪）同为王室殖民地，'
            '属地含罗德里格斯与塞舌尔（1756年宣布占有，1770年起定居）；殖民地议会无视废奴令（1794—1803年）；为私掠船基地，至英国征服（路易港于1810年12月3日投降）。'))
AD.append(d.add_administration(name_en='British Mauritius (1810–1968)', name_zh='英属毛里求斯（1810—1968年）', type='colony', start=1810, end=1968, start_precision=XA, end_precision=XA,
    admin_polity_ids=UK, native_polity_id='', present_day_codes='MUS;SYC', wikidata='Q12053604', certainty=CT, source=X2(W, MUW, WSU),
    note_en='W10 (S334; S322 C064): the British colony from the conquest (3 December 1810; ceded by the Treaty of Paris, 1814) with Rodrigues, Agaléga, St Brandon, the Chagos '
            'Archipelago and the Seychelles (to 1903), slavery abolished (1835) and indentured Indian labour for the sugar estates, the constitutions of 1885 and 1947, the Chagos '
            'detached for the British Indian Ocean Territory (8 November 1965), until independence (12 March 1968).',
    note_zh='W10（S334；S322 C064）：自征服（1810年12月3日；1814年《巴黎条约》割让）起之英国殖民地，含罗德里格斯、阿加莱加、圣布兰登、查戈斯群岛与塞舌尔（至1903年），废除奴隶制（1835年）与'
            '甘蔗种植园之印度契约劳工，1885与1947年宪法，查戈斯群岛被分出以建英属印度洋领地（1965年11月8日），至独立（1968年3月12日）。'))
AD.append(d.add_administration(name_en='British Seychelles (1811–1976)', name_zh='英属塞舌尔（1811—1976年）', type='colony', start=1811, end=1976, start_precision=XA, end_precision=XA,
    admin_polity_ids=UK, native_polity_id='', present_day_codes='SYC', wikidata='', certainty=CT, source=X2(W, SYW, WSY),
    note_en='W10 (S334; S322 C064): the Seychelles taken by Captain Beaver (23 April 1811) under the terms agreed with Quéau de Quinssy, governed as a dependency of Mauritius by '
            'commandants, agents and civil commissioners (ceded 1814), a separate crown colony from 9 November 1903, Aldabra, Farquhar and Desroches detached for the British '
            'Indian Ocean Territory (1965–1976), the autonomy of 1970 and full internal self-government (1 October 1975), until independence (29 June 1976).',
    note_zh='W10（S334；S322 C064）：比弗上校依与凯奥·德·坎西议定之条件占领塞舌尔（1811年4月23日），作为毛里求斯之属地由司令、代理人与民政专员治理（1814年割让），1903年11月9日起为单独之'
            '王室殖民地，阿尔达布拉、法夸尔与德罗什群岛被分出归英属印度洋领地（1965—1976年），1970年自治与完全内部自治（1975年10月1日），至独立（1976年6月29日）。'))

# ------------------------------------------------------------------ 10b. Cliopatria crosswalk (v0.21, cloned 2026-11-30)
for pid_, name, rel_, q, nen, nzh in [
        (MWI, 'Malawi', 'same', 'Q1020', 'Snapshots 1967–1975 and 1976–2024 (92.7–92.8 thousand km², land); the data has 1966– (date_check: start +1); the realm of 1964–1966 has no snapshot', '快照1967—1975与1976—2024年（92.7—92.8千平方公里，陆地）；本数据自1966年起（date_check：起始+1）；1964—1966年之王国无快照'),
        (PRM, 'Mozambique', 'part', 'Q1029', 'The single snapshot 1976–2024 (784.0) covers the People\'s Republic and the Republic; this polity is 1975–1990 (date_check: start +1)', '单一快照1976—2024年（784.0）涵盖人民共和国与共和国；本政体为1975—1990年（date_check：起始+1）'),
        (MOZ, 'Mozambique', 'part', 'Q1029', 'The snapshot 1976–2024 (784.0) includes the People\'s Republic\'s years; this polity is from 1990', '快照1976—2024年（784.0）含人民共和国之年份；本政体自1990年起'),
        (MUR, 'Mauritius', 'same', 'Q14759030', 'Snapshot 1969–1995 (2.4) linked to "Mauritius (1968–1992)"; the data has 1968–1992 (date_check: start +1, end +3)', '快照1969—1995年（2.4），链接“Mauritius (1968–1992)”；本数据为1968—1992年（date_check：起始+1，终止+3）'),
        (MUS, 'Mauritius', 'same', 'Q1027', 'Snapshot 1996–2024 (2.4); the data has 1992– (date_check: start +4)', '快照1996—2024年（2.4）；本数据自1992年起（date_check：起始+4）'),
        (SYC, 'Seychelles', 'same', 'Q1042', 'Snapshot 1976–2024 (0.26)', '快照1976—2024年（0.26）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10c. flags (§7c): the national flags (Commons files checked through the Commons API)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (MWR, 1964, 1966, 'Flag of Malawi (1964–2010).svg', 'Flag of Malawi', '马拉维国旗', CT, 'Black, red and green with a rising red sun, adopted on 6 July 1964 (enwiki)', '黑、红、绿三色加升起之红日，1964年7月6日采用（英文维基）'),
        (MWI, 1966, 2010, 'Flag of Malawi (1964–2010).svg', 'Flag of Malawi', '马拉维国旗', CT, 'The flag of 1964, kept by the republic to 29 July 2010 (enwiki)', '1964年之国旗，共和国沿用至2010年7月29日（英文维基）'),
        (MWI, 2010, 2012, 'Flag of Malawi (2010–2012).svg', 'Flag of Malawi', '马拉维国旗', CT, 'The DPP government\'s flag with a full white sun, 29 July 2010 – 2012 (enwiki)', '民主进步党政府之国旗，饰完整白日，2010年7月29日—2012年（英文维基）'),
        (MWI, 2012, '', 'Flag of Malawi.svg', 'Flag of Malawi', '马拉维国旗', CT, 'The flag of 1964 restored in 2012 (enwiki)', '2012年恢复之1964年国旗（英文维基）'),
        (PRM, 1975, 1983, 'Flag of Mozambique (1975–1983).svg', 'Flag of Mozambique', '莫桑比克国旗', CT, 'The flag of the People\'s Republic defined in article 68 of the constitution of 1975 (enwiki)', '1975年宪法第68条规定之人民共和国国旗（英文维基）'),
        (PRM, 1983, 1990, 'Flag of Mozambique.svg', 'Flag of Mozambique', '莫桑比克国旗', CT, 'The flag adopted on 1 May 1983, with the AK-47, hoe and book on a yellow star (enwiki)', '1983年5月1日采用之国旗，黄星上饰AK-47、锄与书（英文维基）'),
        (MOZ, 1990, '', 'Flag of Mozambique.svg', 'Flag of Mozambique', '莫桑比克国旗', CT, 'The flag of 1983, kept by the republic and defined in the constitution (enwiki)', '1983年之国旗，共和国沿用并载于宪法（英文维基）'),
        (COM, 1975, 1978, 'Flag of the Comoros (1975–1978).svg', 'Flag of the Comoros', '科摩罗国旗', CT, 'Soilih\'s red and green flag with the crescent and four stars (WorldStatesmen from 12 November 1975); the flag of 1963 flew to then', '苏瓦利赫之红绿旗，饰新月与四星（WorldStatesmen作1975年11月12日起）；此前沿用1963年旗'),
        (COM, 1978, 1992, 'Flag of the Comoros (1978–1992).svg', 'Flag of the Comoros', '科摩罗国旗', CT, 'The green flag of the Federal Islamic Republic (24 May 1978 – 7 June 1992, WorldStatesmen)', '伊斯兰联邦共和国之绿旗（1978年5月24日—1992年6月7日，WorldStatesmen）'),
        (COM, 1992, 1996, 'Flag of the Comoros (1992–1996).svg', 'Flag of the Comoros', '科摩罗国旗', CT, 'The crescent and stars rotated upward with the constitution of 1992 (enwiki)', '1992年宪法时新月与星转向上方（英文维基）'),
        (COM, 1996, 2002, 'Flag of the Comoros (1996–2001).svg', 'Flag of the Comoros', '科摩罗国旗', CT, 'The flag of the constitution of 1996 with the inscriptions (3 October 1996 – 21 January 2002, WorldStatesmen)', '1996年宪法之国旗，带铭文（1996年10月3日—2002年1月21日，WorldStatesmen）'),
        (COM, 2002, '', 'Flag of the Comoros.svg', 'Flag of the Comoros', '科摩罗国旗', CT, 'The Union\'s flag of four stripes, adopted on 23 December 2001 and in use from 21 January 2002 (enwiki; WorldStatesmen)', '联盟之四条纹国旗，2001年12月23日采用，2002年1月21日起使用（英文维基；WorldStatesmen）'),
        (MUR, 1968, 1992, 'Flag of Mauritius.svg', 'Flag of Mauritius', '毛里求斯国旗', CT, 'Red, blue, yellow and green stripes, adopted at independence (12 March 1968)', '红、蓝、黄、绿四色条纹，独立时采用（1968年3月12日）'),
        (MUS, 1992, '', 'Flag of Mauritius.svg', 'Flag of Mauritius', '毛里求斯国旗', CT, 'The flag of 1968, kept by the republic', '1968年之国旗，共和国沿用'),
        (SYC, 1976, 1977, 'Flag of Seychelles (1976–1977).svg', 'Flag of Seychelles', '塞舌尔国旗', CT, 'The independence flag of blue and red triangles (29 June 1976 – 1977, enwiki)', '蓝红三角之独立国旗（1976年6月29日—1977年，英文维基）'),
        (SYC, 1977, 1996, 'Flag of Seychelles (1977–1996).svg', 'Flag of Seychelles', '塞舌尔国旗', CT, 'René\'s red, white and green flag after the coup of 1977 (enwiki)', '1977年政变后勒内之红、白、绿旗（英文维基）'),
        (SYC, 1996, '', 'Flag of Seychelles.svg', 'Flag of Seychelles', '塞舌尔国旗', CT, 'The five oblique bands adopted on 8 January 1996 (enwiki)', '1996年1月8日采用之五道斜带（英文维基）')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
POOR = g('D', 'Widespread poverty.', '普遍贫困。')
SMIL = g('D', 'Small army.', '小规模军队。')
TINY = g('D', 'No real armed force.', '几无武装力量。')
FARM = g('D', 'Poor farming economy; tobacco.', '贫穷之农业经济；烟草。')
WAR = g('D', 'Civil war.', '内战。')
RT = {
  MWR: [CC(FARM, SMIL, OR, OR, g('C', 'Realm with a dominant party.', '一党独大之王国。'), POOR)],
  MWI: [CC(g('C', 'Estate agriculture grew.', '种植园农业增长。'), SMIL, OR, OR, g('D', 'Totalitarian one-party rule.', '极权一党统治。'), g('D', 'Detentions and fear.', '拘押与恐惧。')),
        CC(FARM, SMIL, OR, OR, g('C', 'Peaceful transition.', '和平过渡。'), POOR),
        CC(g('D', 'Famine and aid dependence.', '饥荒与依赖援助。'), SMIL, OR, OR, g('C', 'Elected but corrupt.', '民选而腐败。'), POOR),
        CC(g('C', 'Subsidy-led harvests.', '补贴带动丰收。'), SMIL, OR, OR, g('C', 'Elected; constitutional succession.', '民选；依宪继任。'), POOR),
        CC(FARM, SMIL, OR, OR, g('C', 'Courts annulled a rigged poll.', '法院宣告舞弊选举无效。'), POOR),
        CC(g('D', 'Inflation and fuel shortages.', '通胀与燃油短缺。'), SMIL, OR, OR, g('C', 'Elected coalition government.', '民选联合政府。'), g('D', 'Cholera and cyclones.', '霍乱与气旋。')),
        CC(g('D', 'Economic crisis.', '经济危机。'), SMIL, OR, OR, g('C', 'Elected government.', '民选政府。'), POOR)],
  PRM: [CC(g('D', 'Settler flight; collapse.', '定居者出逃；崩溃。'), g('C', 'Liberation army.', '解放军。'), OR, OR, g('D', 'One-party front.', '一党阵线。'), POOR),
        CC(g('D', 'Failed collectivisation; famine.', '集体化失败；饥荒。'), g('D', 'Lost ground to RENAMO.', '对莫抵运节节失利。'), OR, OR, g('D', 'Marxist-Leninist one-party rule.', '马克思列宁主义一党统治。'), WAR),
        CC(g('D', 'War-ruined economy.', '战乱摧残之经济。'), g('D', 'Stalemate with RENAMO.', '与莫抵运僵持。'), OR, OR, g('D', 'One-party rule reforming.', '改革中之一党统治。'), WAR)],
  MOZ: [CC(g('C', 'Post-war recovery.', '战后复苏。'), SMIL, OR, OR, g('C', 'Multiparty, FRELIMO-dominated.', '多党制，莫解阵主导。'), POOR),
        CC(g('C', 'Growth; gas discoveries.', '增长；天然气发现。'), SMIL, OR, OR, g('C', 'Dominant party; renewed insurgency.', '一党独大；叛乱复燃。'), POOR),
        CC(g('D', 'Hidden-debt crisis.', '隐性债务危机。'), g('D', 'Needed foreign troops.', '依赖外国部队。'), OR, OR, g('D', 'Rigged elections.', '舞弊选举。'), g('D', 'Insurgency and displacement.', '叛乱与流离。')),
        CC(g('D', 'Debt and unrest.', '债务与动荡。'), g('D', 'Insurgency continues.', '叛乱持续。'), OR, OR, g('D', 'Disputed mandate.', '受争议之授权。'), POOR)],
  COM: [CC(POOR, TINY, OR, OR, g('D', 'Unilateral independence; split.', '单方面独立；分裂。'), POOR),
        CC(g('D', 'Revolutionary disruption.', '革命造成混乱。'), TINY, g('D', 'Assault on custom and religion.', '冲击习俗与宗教。'), OR, g('D', 'Personal revolutionary rule.', '个人革命统治。'), g('D', 'Militia terror.', '民兵恐怖。')),
        CC(POOR, g('D', 'Mercenary guard.', '雇佣兵卫队。'), OR, OR, g('D', 'Mercenary-installed directorate.', '雇佣兵扶植之督政府。'), POOR),
        CC(POOR, g('D', 'Mercenary guard.', '雇佣兵卫队。'), OR, OR, g('D', 'Mercenary-backed presidency.', '雇佣兵支持之总统。'), POOR),
        CC(POOR, g('D', 'Mercenary guard.', '雇佣兵卫队。'), OR, OR, g('D', 'One-party rule.', '一党统治。'), POOR),
        CC(POOR, TINY, OR, OR, g('D', 'Unstable governments.', '政府不稳。'), POOR),
        CC(POOR, TINY, OR, OR, g('D', 'Mercenary coup; French rescue.', '雇佣兵政变；法国干预。'), POOR),
        CC(POOR, g('D', 'Failed to retake Anjouan.', '未能收复昂儒昂。'), OR, OR, g('D', 'State broke apart.', '国家分裂。'), POOR),
        CC(POOR, TINY, OR, OR, g('D', 'Military rule by decree.', '军人以法令统治。'), POOR),
        CC(POOR, TINY, OR, OR, g('C', 'Federal compromise.', '联邦妥协。'), POOR),
        CC(POOR, g('D', 'Needed AU troops for Anjouan.', '收复昂儒昂需非盟部队。'), OR, OR, g('C', 'Rotating elected presidency.', '轮任民选总统。'), POOR),
        CC(POOR, TINY, OR, OR, g('D', 'Personalised rule; rigged votes.', '个人化统治；舞弊选举。'), POOR)],
  MUR: [CC(g('C', 'Sugar and the export zone.', '糖业与出口加工区。'), TINY, OR, OR, g('C', 'Parliamentary; emergency 1971–1976.', '议会制；1971—1976年紧急状态。'), g('C', 'Welfare state begins.', '福利国家起步。')),
        CC(g('B', 'The "Mauritian miracle".', '“毛里求斯奇迹”。'), TINY, OR, OR, g('B', 'Stable parliamentary democracy.', '稳定之议会民主。'), g('B', 'Free health and schooling.', '免费医疗与教育。'))],
  MUS: [CC(g('B', 'Textiles and tourism boom.', '纺织与旅游繁荣。'), TINY, OR, OR, g('B', 'Stable parliamentary democracy.', '稳定之议会民主。'), g('B', 'High human development.', '人类发展水平高。')),
        CC(g('B', 'Diversified into finance.', '向金融多元化。'), TINY, OR, OR, g('B', 'Stable parliamentary democracy.', '稳定之议会民主。'), g('B', 'High human development.', '人类发展水平高。')),
        CC(g('B', 'Upper-middle-income economy.', '中高收入经济。'), TINY, OR, OR, g('C', 'Dynastic, but democratic.', '世袭色彩，然属民主。'), g('B', 'High human development.', '人类发展水平高。')),
        CC(g('C', 'Fiscal strains.', '财政紧张。'), TINY, OR, OR, g('C', 'Supermajority government.', '绝对多数政府。'), g('C', 'Riots of 2026.', '2026年骚乱。'))],
  SYC: [CC(g('C', 'Tourism boom.', '旅游繁荣。'), TINY, OR, OR, g('C', 'Short-lived coalition.', '短命之联合政府。'), OR),
        CC(g('C', 'Tourism economy.', '旅游经济。'), TINY, OR, OR, g('D', 'Rule by decree.', '法令统治。'), g('D', 'Exiles and confiscations.', '流亡与没收。')),
        CC(g('C', 'Welfare from tourism.', '旅游支撑之福利。'), SMIL, OR, OR, g('D', 'One-party socialist state.', '一党制社会主义国家。'), g('C', 'Free health and schooling.', '免费医疗与教育。')),
        CC(g('B', 'High-income tourism economy.', '高收入旅游经济。'), TINY, OR, OR, g('C', 'Multiparty, one party dominant.', '多党制，一党独大。'), g('B', 'High human development.', '人类发展水平高。')),
        CC(g('C', 'COVID tourism slump.', '新冠旅游萧条。'), TINY, OR, OR, g('B', 'Peaceful alternation of power.', '和平之政权轮替。'), g('B', 'High human development.', '人类发展水平高。')),
        CC(g('B', 'High-income tourism economy.', '高收入旅游经济。'), TINY, OR, OR, g('B', 'Peaceful alternation of power.', '和平之政权轮替。'), g('B', 'High human development.', '人类发展水平高。'))],
  ANJ: [CC(POOR, g('C', 'Repulsed the Comorian landing.', '击退科摩罗之登陆。'), OR, OR, g('D', 'Factional separatist government.', '派系林立之分离政府。'), POOR),
        CC(g('D', 'Embargo and poverty.', '禁运与贫困。'), SMIL, OR, OR, g('D', 'Military junta.', '军政府。'), POOR)]}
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
d.delete_rating(ANJ, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=ANSRC)

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: (int(q['start']), int(q['end'] or 2026)))],
          'labels:', [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(pid_)])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
